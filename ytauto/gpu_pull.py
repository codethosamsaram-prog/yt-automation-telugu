"""Pull-mode college GPU (owner 2026-11-30; the college network blocks Cloudflare tunnels).

The render posts the video's clip jobs (detailed motion prompts) to the recorder site (web/api/clips.js). The college
GPU (gpu_worker/pull.py) polls the site, makes each clip with Wan 2.2 TEXT-to-video and uploads the mp4 back. The
render keeps making the voice and stills meanwhile, then waits for the clips and edits them in (Remotion).

    python -m ytauto.gpu_pull status <board_id>      # what the GPU has finished
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import requests

from . import settings
from .clips import NEGATIVE, SECONDS
from .scenes import expand

CACHE = settings.ROOT / "cache" / "pulled"
WAIT_MIN = float(__import__("os").getenv("CLIP_WAIT_MIN", "150"))   # max wait for the college GPU, minutes
_got: dict[str, str] = {}           # job id -> local mp4 (filled by wait())


def _site() -> str:
    return (settings.env("RECORDER_URL") or "https://yt-recorder.vercel.app").rstrip("/")


def _key() -> str:
    return (settings.env("GPU_SECRET") or "").strip()


def board_id(path) -> str:
    """The clip-queue name of a board file: its "clip_board" field (kept when a queued script is promoted to
    boards/<date>.json, so its already-made clips are found), else the file name."""
    p = Path(path)
    try:
        return json.loads(p.read_text(encoding="utf-8")).get("clip_board") or p.stem
    except Exception:  # noqa: BLE001
        return p.stem


def job_id(video_prompt: str, seed: int) -> str:
    return hashlib.sha1(f"{video_prompt}|{seed}".encode()).hexdigest()[:16]


def jobs_for(board: dict) -> list[dict]:
    chars = board.get("characters") or {}
    out = []
    for i, b in enumerate(board["beats"]):
        for k, sh in enumerate(b.get("shots") or []):
            vp = (sh.get("video_prompt") or "").strip()
            if not (sh.get("video") and vp):
                continue
            seed = 1000 + i * 10 + k
            neg = ", ".join(x for x in (NEGATIVE, sh.get("negative") or "") if x)
            out.append({"id": job_id(vp, seed), "prompt": expand(vp, chars)[0], "negative": neg,
                        "seconds": SECONDS, "seed": seed, "hero": bool(sh.get("hero")), "beat": i})
    out.sort(key=lambda j: (not j["hero"], j["beat"]))   # hero clips first
    return out


def publish(board: dict, board_id: str, log=None) -> int:
    """Post this video's clip jobs; the college GPU picks them up within ~2 minutes."""
    if not _key():
        return 0
    jobs = jobs_for(board)
    try:
        r = requests.post(f"{_site()}/api/clips", headers={"x-gpu-key": _key()},
                          data=json.dumps({"board": board_id, "jobs": jobs}), timeout=30)
        r.raise_for_status()
    except Exception as exc:  # noqa: BLE001 - the render still works with the free cloud GPUs
        if log:
            log.event("clips", f"could not post clip jobs: {exc}")
        return 0
    if log:
        log.event("clips", f"posted {len(jobs)} clip jobs for the college GPU (board {board_id})")
    return len(jobs)


def status(board_id: str) -> dict:
    r = requests.get(f"{_site()}/api/clips", params={"board": board_id}, headers={"x-gpu-key": _key()}, timeout=30)
    r.raise_for_status()
    return r.json()


def wait(board: dict, board_id: str, log=None) -> int:
    """Block until every posted clip is back (or WAIT_MIN passed), download them. Returns how many arrived."""
    want = {j["id"] for j in jobs_for(board)}
    if not want or not _key():
        return 0
    CACHE.mkdir(parents=True, exist_ok=True)
    t0, last = time.time(), -1
    while True:
        try:
            done = status(board_id).get("done") or {}
        except Exception as exc:  # noqa: BLE001
            done = {}
            if log:
                log.event("clips", f"clip status failed: {exc}")
        for jid, url in done.items():
            if jid in want and jid not in _got:
                dst = CACHE / f"{jid}.mp4"
                if not dst.exists():
                    dst.write_bytes(requests.get(url, timeout=120).content)
                _got[jid] = str(dst)
        have = len(want & set(_got))
        if have != last and log:
            log.event("clips", f"college GPU: {have}/{len(want)} clips ready after {(time.time() - t0) / 60:.0f} min")
        last = have
        if have == len(want) or time.time() - t0 > WAIT_MIN * 60:
            return have
        time.sleep(60)


def pulled(video_prompt: str, seed: int) -> str | None:
    return _got.get(job_id(video_prompt, seed))


def first_frame(mp4: str) -> str:
    """The clip's first frame as a jpg (the still the scene shows before/after the clip; costs no image quota)."""
    dst = Path(mp4).with_suffix(".jpg")
    if not dst.exists():
        subprocess.run([settings.binary("ffmpeg"), "-y", "-v", "error", "-i", mp4, "-frames:v", "1", "-q:v", "2",
                        str(dst)], check=True)
    return str(dst)


if __name__ == "__main__":
    if sys.argv[1:2] == ["publish"]:   # render.yml's first step: python -m ytauto.gpu_pull publish boards/X.json
        from . import writer
        bp = Path(sys.argv[2])
        print(publish(writer.load(bp, None, check_history=False), board_id(bp)), "clip jobs posted for", board_id(bp))
    elif sys.argv[1:2] == ["status"]:
        s = status(sys.argv[2])
        print(f"{s['board']}: {len(s['done'])}/{len(s['jobs'])} clips done")
    else:
        print(__doc__)
