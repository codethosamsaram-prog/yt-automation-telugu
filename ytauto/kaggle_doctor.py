"""Kaggle doctor (owner 2026-12-16: "check kaggle every time, use the GPU whenever it is available, and if a job gets
stuck remove it automatically"). Runs every 30 min from .github/workflows/kaggledoctor.yml:

1. Clip worker QUEUED longer than STUCK_QUEUE_MIN -> delete it and push a fresh one.
2. Clip worker RUNNING but no new clip delivered for STALL_MIN while clips are pending (stuck in a loop) -> delete,
   push a fresh one.
3. Voice-change kernels (GPU / CPU) still queued or running after the render that pushed them gave up on them
   (VC_STALE_MIN, or no render running at all) -> delete (they are re-created on every render).
4. Other ytauto-* test kernels queued longer than 60 min -> delete.
5. Clips pending and no clip worker queued/running -> start one (kaggle_clips.start keeps the GPU reserve).

Every action goes to logs/kaggle_doctor.jsonl; progress memory in data/kaggle_doctor.json.

    python -m ytauto.kaggle_doctor            # one check (what the workflow runs)
    python -m ytauto.kaggle_doctor --dry-run  # only say what it would do
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

import requests

from . import gpu_pull, kaggle_clips, kaggle_vc, settings

STUCK_QUEUE_MIN = float(os.getenv("KAGGLE_STUCK_QUEUE_MIN", "720"))   # 2026-12-23: 180 min was tried once and the job never left the queue; a restart loses our place, so wait 12 h
STALL_MIN = float(os.getenv("KAGGLE_STALL_MIN", "90"))
VC_STALE_MIN = float(os.getenv("KAGGLE_VC_STALE_MIN", "25"))
STATE = settings.ROOT / "data" / "kaggle_doctor.json"
LOG = settings.ROOT / "logs" / "kaggle_doctor.jsonl"
CLIP_SLUG = kaggle_clips.SLUG


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _log(action: str, kernel: str, why: str) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"t": _now().isoformat(timespec="seconds"), "action": action, "kernel": kernel,
                            "why": why}) + "\n")
    print(f"[doctor] {action} {kernel}: {why}")


def _kernels() -> dict[str, datetime]:
    """slug -> lastRunTime (UTC, = when it was last pushed) for our own kernels."""
    r = kaggle_vc._kaggle("kernels", "list", "--mine", "-v", "--page-size", "100", check=False)
    out = {}
    for row in csv.DictReader(io.StringIO(r.stdout)):
        ref, t = row.get("ref", ""), row.get("lastRunTime", "")
        if "/" in ref and t:
            try:
                out[ref.split("/", 1)[1]] = datetime.fromisoformat(t.split(".")[0]).replace(tzinfo=timezone.utc)
            except ValueError:
                pass
    return out


def _status(slug: str) -> str:
    user = settings.env("KAGGLE_USERNAME")
    s = kaggle_vc._kaggle("kernels", "status", f"{user}/{slug}", check=False)
    txt = (s.stdout + s.stderr).lower()
    for k in ("running", "queued", "complete", "error", "cancel"):
        if f"kernelworkerstatus.{k}" in txt:
            return k
    return "unknown"


def _delete(slug: str, why: str, dry: bool) -> None:
    if dry:
        print(f"[doctor] would delete {slug}: {why}")
        return
    user = settings.env("KAGGLE_USERNAME")
    r = kaggle_vc._kaggle("kernels", "delete", "-y", f"{user}/{slug}", check=False)
    ok = r.returncode == 0 and "deleted" in (r.stdout + r.stderr).lower()
    _log("deleted" if ok else "delete-failed", slug, why + ("" if ok else f" ({(r.stdout + r.stderr).strip()[-160:]})"))


def _render_active() -> bool:
    """A render (or its GitHub voice-change fallback) is running right now: its own VC kernels are not stale yet."""
    if os.getenv("GITHUB_ACTIONS") != "true":
        return False
    for wf in ("render.yml",):
        r = subprocess.run(["gh", "run", "list", "-w", wf, "-s", "in_progress", "-L", "1", "--json", "databaseId"],
                           capture_output=True, text=True)
        if r.returncode == 0 and json.loads(r.stdout or "[]"):
            return True
    return False


def _done_total() -> int | None:
    try:
        from . import clipstore
        return sum(len(q.get("done") or {}) for q in clipstore.queue().get("queue") or [])
    except Exception as exc:  # noqa: BLE001
        print(f"[doctor] clip queue unreachable: {exc}")
        return None


def check(dry: bool = False) -> int:
    now = _now()
    kernels = _kernels()
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    render_on = _render_active()
    from . import clipstore
    try:
        n = kaggle_clips.sync()     # a finished no-token session's clips -> clip store
        if n:
            _log("synced", CLIP_SLUG, f"uploaded {n} clips from the last session's output")
    except Exception as exc:  # noqa: BLE001
        print(f"[doctor] clip sync failed: {exc}")
    pending = kaggle_clips.pending() if clipstore.token() else 0
    print(f"[doctor] {now:%Y-%m-%d %H:%M} UTC; {len(kernels)} kernels; {pending} clips pending; render running: {render_on}")

    restart_clips = False
    for slug, pushed in sorted(kernels.items()):
        if not slug.startswith("ytauto-"):
            continue
        age = (now - pushed).total_seconds() / 60
        st = _status(slug)
        if st not in ("queued", "running"):
            continue
        print(f"[doctor] {slug}: {st}, pushed {age:.0f} min ago")
        if slug == CLIP_SLUG:
            if st == "queued" and age > STUCK_QUEUE_MIN:
                _delete(slug, f"queued {age:.0f} min (> {STUCK_QUEUE_MIN:.0f}) - pushing a fresh one", dry)
                restart_clips = True
            elif st == "running" and not kaggle_clips._worker_token():
                pass    # no-token mode: clips reach the store only after the session, so progress can't be seen here
            elif st == "running":
                done = _done_total()
                if done is not None:
                    last = state.get("clips_done")
                    if last != done or "progress_at" not in state:
                        state.update(clips_done=done, progress_at=now.isoformat())
                    stalled = (now - datetime.fromisoformat(state["progress_at"])).total_seconds() / 60
                    if pending and age > STALL_MIN and stalled > STALL_MIN:
                        _delete(slug, f"running but no new clip for {stalled:.0f} min with {pending} pending (stuck)", dry)
                        restart_clips = True
                        state.pop("progress_at", None)
        elif slug.startswith("ytauto-voice-change"):
            if (not render_on and age > 5) or (st == "queued" and age > VC_STALE_MIN) or age > 4 * 60 + 30:
                _delete(slug, f"{st} {age:.0f} min; the render has moved on (render running: {render_on})", dry)
        elif st == "queued" and age > 60:
            _delete(slug, f"test kernel queued {age:.0f} min", dry)

    state["pending"] = pending   # kaggledoctor.yml chains the next run while clips wait (GitHub's cron runs every 3-5 h)
    if not dry:
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(state, indent=1))
    clip_busy = (not restart_clips) and _status(CLIP_SLUG) in ("queued", "running") if CLIP_SLUG in kernels else False
    if pending and not clip_busy:
        if dry:
            print(f"[doctor] would start the clip worker for {pending} pending clips")
            return 0
        time.sleep(5 if restart_clips else 0)
        rc = kaggle_clips.start(11.3, force=restart_clips)
        _log("start-failed" if rc else kaggle_clips.OUTCOME, CLIP_SLUG, f"{pending} clips pending")
    return 0


def watch(minutes: float, every_s: int = 60) -> int:
    """Owner 2026-12-18: keep an eye on the clip worker between the 30-min doctor runs. Every minute: if it has been
    QUEUED longer than STUCK_QUEUE_MIN, run check() (deletes it and pushes a fresh one). Stops once it is running,
    finished, or nothing is waiting. Only Kaggle status calls in the loop (cheap); the full check runs on a restart."""
    check()
    end = time.time() + minutes * 60
    while time.time() < end:
        time.sleep(every_s)
        st = _status(CLIP_SLUG)
        if st != "queued":
            print(f"[doctor] watch: clip worker is {st}: done watching")
            return 0
        pushed = _kernels().get(CLIP_SLUG)
        age = (_now() - pushed).total_seconds() / 60 if pushed else 0
        print(f"[doctor] watch: clip worker queued {age:.0f} min")
        if age > STUCK_QUEUE_MIN:
            check()
    return 0


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--watch", type=float, default=0, help="minutes to keep checking the queued clip worker")
    a = ap.parse_args()
    sys.exit(watch(a.watch) if a.watch and not a.dry_run else check(a.dry_run))
