"""Start the Kaggle clip worker (owner 2026-12-15: Kaggle T4 x2 replaces the lost college GPU).

Pushes gpu_worker/kaggle_kernel.py as a PRIVATE Kaggle GPU kernel. It pulls the clip queue (web/api/clips.js), makes
the clips with Wan 2.1 VACE from each shot's still and uploads them, then ends by itself when the queue is empty or
its hour budget is used. Kaggle gives 30 GPU hours a week and stops a session at 12 h; one session makes ~40 clips.

Starts nothing when the queue has no pending clips, or when the worker is already queued/running.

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

from . import gpu_pull, kaggle_vc, settings

SLUG = "ytauto-clip-worker"          # must differ from every dataset slug (Kaggle 409s otherwise)
KERNEL = settings.ROOT / "gpu_worker" / "kaggle_kernel.py"


def _kid() -> str:
    return f"{settings.env('KAGGLE_USERNAME')}/{SLUG}"


def pending() -> int:
    r = requests.get(f"{gpu_pull._site()}/api/clips", headers={"x-gpu-key": gpu_pull._key()}, timeout=60)
    r.raise_for_status()
    n = 0
    for q in r.json().get("queue") or []:
        done = q.get("done") or {}
        n += sum(1 for j in q.get("jobs") or [] if j["id"] not in done and j.get("image"))   # the worker skips the rest
    return n


def state() -> str:
    r = kaggle_vc._kaggle("kernels", "status", _kid(), check=False)
    return (r.stdout + r.stderr).strip()


def start(hours: float, force: bool = False) -> int:
    if not gpu_pull._key():
        print("[kaggle-clips] GPU_SECRET is not set")
        return 1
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
    src = (KERNEL.read_text(encoding="utf-8").replace("__SITE__", gpu_pull._site())
           .replace("__KEY__", gpu_pull._key()).replace("__HOURS__", str(hours)))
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
    if r.returncode != 0 or "error" in out.lower():
        print("[kaggle-clips] Kaggle refused the session (weekly GPU quota used up?)")
        return 1
    print(f"[kaggle-clips] started {_kid()} for {n} pending clips, budget {hours} h")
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
