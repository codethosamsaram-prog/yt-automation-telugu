"""Start the Kaggle clip worker (owner 2026-12-15: Kaggle T4 x2 replaces the lost college GPU).

Pushes gpu_worker/kaggle_kernel.py as a PRIVATE Kaggle GPU kernel. It pulls the clip queue (web/api/clips.js), makes
the clips with Wan 2.1 VACE from each shot's still and uploads them, then ends by itself when the queue is empty or
its hour budget is used. Kaggle gives 30 GPU hours a week and stops a session at 12 h; one session makes ~40 clips.

Starts nothing when the queue has no pending clips, or when the worker is already queued/running.

GPU reserve (owner 2026-12-16, after the Lepakshi voice change got stuck behind an exhausted week): every finished
session's real hours go into data/gpu_ledger.json; a new session's budget is capped at what is left of 30 h in the
last 7 days MINUS a reserve (GPU_RESERVE_H, 3 h) kept for the voice change / TTS. Under 1 h left = no session (the
render then uses the AI stills for clips that weren't made).

    python -m ytauto.kaggle_clips start [--hours 11.3]   # (kaggleclips.yml runs this daily)
    python -m ytauto.kaggle_clips status                 # kernel state + the tail of its log
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

import requests

import csv
import io
import os
from datetime import datetime, timedelta, timezone

from . import gpu_pull, kaggle_vc, settings

SLUG = "ytauto-clip-worker"          # must differ from every dataset slug (Kaggle 409s otherwise)
KERNEL = settings.ROOT / "gpu_worker" / "kaggle_kernel.py"
LEDGER = settings.ROOT / "data" / "gpu_ledger.json"
WEEKLY_H = float(os.getenv("KAGGLE_WEEKLY_H", "30"))
RESERVE_H = float(os.getenv("GPU_RESERVE_H", "3"))      # always left for voice change + TTS (~10 min per video)
MIN_SESSION_H = 1.0


def _ledger() -> list[dict]:
    try:
        return json.loads(LEDGER.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return []


def _last_run() -> str | None:
    """lastRunTime of the clip worker (identifies the session) from `kernels list --mine`."""
    r = kaggle_vc._kaggle("kernels", "list", "--mine", "-v", "--page-size", "50", check=False)
    for row in csv.DictReader(io.StringIO(r.stdout)):
        if row.get("ref", "").endswith("/" + SLUG):
            return row.get("lastRunTime")
    return None


def record_finished() -> None:
    """Add the last finished session's real hours to the ledger (once per session)."""
    st = state().lower()
    if any(f"kernelworkerstatus.{k}" in st for k in ("running", "queued")) or "complete" not in st and "error" not in st:
        return
    run = _last_run()
    led = _ledger()
    if not run or any(e.get("run") == run for e in led):
        return
    hours = None
    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        kaggle_vc._kaggle("kernels", "output", _kid(), "-p", ".", "--file-pattern", r".*\.log$", check=False)
        for f in Path(work).glob("*.log"):
            txt = f.read_text(errors="ignore")
            m = [l for l in txt.replace("\\n", "\n").splitlines() if "SESSION_DONE" in l]
            if m:
                try:
                    hours = float(m[-1].split("hours")[-1].strip(" \"',]}"))
                except ValueError:
                    pass
    if hours is None:      # killed / crashed without the final line: count the worst case
        hours = 12.0
    led.append({"kind": "clips", "run": run, "hours": round(hours + 0.15, 2)})   # + install/download time
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(led, indent=1), encoding="utf-8")
    print(f"[kaggle-clips] ledger: session {run} used {hours:.2f} h")


def used_7d() -> float:
    cut = datetime.now(timezone.utc) - timedelta(days=7)
    tot = 0.0
    for e in _ledger():
        try:
            t = datetime.fromisoformat(e["run"].replace(" ", "T")).replace(tzinfo=timezone.utc)
        except Exception:  # noqa: BLE001
            continue
        if t >= cut:
            tot += float(e.get("hours", 0))
    return tot


def allowed_hours(requested: float) -> float:
    return round(max(0.0, min(requested, WEEKLY_H - RESERVE_H - used_7d())), 2)


def _kid() -> str:
    return f"{settings.env('KAGGLE_USERNAME')}/{SLUG}"


def pending() -> int:
    from . import clipstore
    n = 0
    for q in clipstore.queue().get("queue") or []:
        done = q.get("done") or {}
        n += sum(1 for j in q.get("jobs") or [] if j["id"] not in done and j.get("image"))   # the worker skips the rest
    return n


def state() -> str:
    r = kaggle_vc._kaggle("kernels", "status", _kid(), check=False)
    return (r.stdout + r.stderr).strip()


def _worker_token() -> str:
    """Optional repo token baked into the Kaggle kernel so it uploads each clip at once (secret KAGGLE_CLIP_TOKEN).
    Empty (the default since 2026-12-18) = NO credential on Kaggle: the kernel reads the public clip queue and saves
    clips to its own output; sync() below uploads them from GitHub Actions after the session ends."""
    import os
    return (os.getenv("KAGGLE_CLIP_TOKEN") or settings.env("KAGGLE_CLIP_TOKEN") or "").strip()


SYNC = settings.ROOT / "data" / "clip_sync.json"


def sync() -> int:
    """Upload the clips a FINISHED no-token session left in its output to the clip store (once per session).
    Returns how many were uploaded (0 while a session is queued/running: its output can't be read yet)."""
    from . import clipstore
    st = state().lower()
    if any(f"kernelworkerstatus.{k}" in st for k in ("running", "queued")):
        return 0
    if "complete" not in st and "error" not in st and "cancel" not in st:
        return 0
    run = _last_run()
    done_runs = json.loads(SYNC.read_text(encoding="utf-8")).get("runs", []) if SYNC.exists() else []
    if not run or run in done_runs:
        return 0
    n = skipped = 0
    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        kaggle_vc._kaggle("kernels", "output", _kid(), "-p", ".", "--file-pattern", r".*clips/.*\.mp4$", check=False)
        for f in sorted(Path(work).rglob("*.mp4")):
            board, jid = f.parent.name, f.stem
            try:
                url = clipstore.put_clip(board, jid, f.read_bytes())
            except Exception as exc:  # noqa: BLE001 - keep going, the next sync retries this session
                print(f"[kaggle-clips] sync: {board}/{jid} failed: {exc}")
                return n
            if url:
                n += 1
            else:
                skipped += 1
    SYNC.parent.mkdir(parents=True, exist_ok=True)
    SYNC.write_text(json.dumps({"runs": (done_runs + [run])[-50:]}, indent=1), encoding="utf-8")
    print(f"[kaggle-clips] sync: session {run}: uploaded {n} clips ({skipped} were already in the store)")
    return n


OUTCOME = "not-started"   # what the last start() did: started / rate-limited / not-started (the doctor logs it)


def start(hours: float, force: bool = False) -> int:
    global OUTCOME
    OUTCOME = "not-started"
    try:
        sync()                      # clips of the last finished session first, so they don't count as pending
    except Exception as exc:  # noqa: BLE001
        print(f"[kaggle-clips] sync failed: {exc}")
    if not _worker_token():
        print("[kaggle-clips] no-token mode: the kernel reads the public queue and leaves clips in its output")
    n = pending()
    if not n:
        print("[kaggle-clips] no pending clips with a first-frame image: not starting a session")
        return 0
    st = state().lower()
    if "sslerror" in st or "max retries" in st:          # flaky network: ask once more before pushing
        st = state().lower()
    if not force and any(f"kernelworkerstatus.{k}" in st for k in ("running", "queued")):
        print(f"[kaggle-clips] worker already busy ({st[-60:]}); {n} clips pending")
        return 0
    try:
        record_finished()
    except Exception as exc:  # noqa: BLE001 - the ledger must never block the worker... but see allowed_hours
        print(f"[kaggle-clips] ledger update failed: {exc}")
    want, hours = hours, allowed_hours(hours)
    print(f"[kaggle-clips] GPU used in the last 7 days {used_7d():.1f} h of {WEEKLY_H:.0f}; reserve {RESERVE_H} h "
          f"for voice change; session budget {hours} h (asked {want})")
    if hours < MIN_SESSION_H:
        print("[kaggle-clips] not starting: the rest of the week's GPU is kept for the voice change")
        return 0
    from . import clipstore
    src = (KERNEL.read_text(encoding="utf-8").replace("__REPO__", clipstore.repo())
           .replace("__KEY__", _worker_token()).replace("__HOURS__", str(hours))
           .replace("__RIFE_NET__", repr((settings.ROOT / "ytauto" / "rife_net.py").read_text(encoding="utf-8")))
           .replace("__ESRGAN_NET__", repr((settings.ROOT / "ytauto" / "esrgan_net.py").read_text(encoding="utf-8"))))
    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        kn = Path(work, "kn")
        kn.mkdir()
        (kn / "run.py").write_text(src, encoding="utf-8")
        (kn / "kernel-metadata.json").write_text(json.dumps({
            "id": _kid(), "title": SLUG, "code_file": "run.py", "language": "python", "kernel_type": "script",
            "is_private": True, "enable_gpu": True, "enable_internet": True,
            "dataset_sources": [], "competition_sources": [], "kernel_sources": []}))
        # no --accelerator: forcing NvidiaTeslaT4 sat QUEUED for hours (2026-12-14); the default GPU is T4 x2
        r = kaggle_vc._kaggle("kernels", "push", "-p", "kn", check=False)
    out = (r.stdout + r.stderr).strip()
    print(out[-400:])
    if "429" in out or "too many requests" in out.lower():
        # Kaggle API rate limit (2026-12-22): the doctor/next run retries; not worth a failure email
        print("::warning::Kaggle rate-limited the push (429); the next scheduled run retries")
        OUTCOME = "rate-limited"
        return 0
    if r.returncode != 0 or "error" in out.lower():
        print("[kaggle-clips] Kaggle refused the session (weekly GPU quota used up?)")
        return 1
    print(f"[kaggle-clips] started {_kid()} for {n} pending clips, budget {hours} h")
    OUTCOME = "started"
    return 0


def status() -> int:
    print(state())
    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        kaggle_vc._kaggle("kernels", "output", _kid(), "-p", ".", "--file-pattern", r".*\.(log|json)$", check=False)
        for f in Path(work).glob("*.log"):
            txt = f.read_text(errors="ignore").replace("\\n", "\n")
            keys = ("GPUS", "batch", "encoded", "CLIP", "FAILED", "Error", "Traceback", "SESSION_DONE", "queue empty")
            print("\n".join(l for l in txt.splitlines() if any(k in l for k in keys))[-3000:])
        for f in Path(work).glob("summary.json"):
            print(f.read_text())
    return 0


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["start", "status"])
    ap.add_argument("--hours", type=float, default=11.3)
    ap.add_argument("--force", action="store_true", help="push a new version even if one is queued (e.g. after a key change)")
    a = ap.parse_args()
    sys.exit(start(a.hours, a.force) if a.cmd == "start" else status())
