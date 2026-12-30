"""Pull-mode college GPU (owner 2026-11-30; the college network blocks Cloudflare tunnels).

The render posts the video's clip jobs (detailed motion prompts) to the recorder site (web/api/clips.js). The college
GPU (gpu_worker/pull.py) polls the site, makes each clip with Wan 2.2 TI2V-5B and uploads the mp4 back. The
render keeps making the voice and stills meanwhile, then waits for the clips and edits them in (Remotion).

A shot's `clip_from` (owner 2026-12-13) picks the mode: "text" = text-to-video; "still" = image+text from the shot's AI
still (made here first); "photo" = image+text from the shot's real archive photo (search + pick). The first-frame image
is uploaded next to the job (1280x704 jpg) and the job gets its URL.

    python -m ytauto.gpu_pull status <board_id>      # what the GPU has finished
"""

from __future__ import annotations

import hashlib
import re
import json
import subprocess
import sys
import time
from pathlib import Path

import requests

from . import settings
from .clips import NEGATIVE, SECONDS
from . import clipstore, scenes
from .scenes import expand

CACHE = settings.ROOT / "cache" / "pulled"
# owner 2026-12-16: clips are BEST EFFORT, the video never waits long for them (shots without a clip stay parallax
# stills); the board still asks for 25-32 clips so the GPU makes as many as it can, ahead of time for queued scripts.
WAIT_MIN = float(__import__("os").getenv("CLIP_WAIT_MIN", "45"))    # max wait for the GPU worker, minutes
# owner 2026-12-16: clips are made AHEAD (queued scripts), so the render only waits while clips are really coming:
# worker not running (queued/stuck/none) -> give up after IDLE_WAIT_MIN; running but no new clip of THIS video for
# STALL_WAIT_MIN -> give up. Saves GitHub minutes; clips that arrive later are used on the next render.
IDLE_WAIT_MIN = float(__import__("os").getenv("CLIP_IDLE_WAIT_MIN", "10"))
STALL_WAIT_MIN = float(__import__("os").getenv("CLIP_STALL_WAIT_MIN", "45"))
# owner 2026-12-15: the Kaggle worker (Wan 2.1 VACE) animates a still, so "text" clips get their AI still as the first
# frame too (job ids unchanged, so clips already made stay valid). CLIP_FIRST_FRAME=text restores pure text jobs.
TEXT_STILL = __import__("os").getenv("CLIP_FIRST_FRAME", "still") != "text"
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


W, H = 1280, 704                    # the clip size on the college GPU (Wan 2.2 TI2V-5B)


def job_id(video_prompt: str, seed: int, mode: str = "text", source: str = "") -> str:
    """Text jobs keep their old ids (clips already made stay valid); image jobs also hash their mode + source."""
    extra = "" if mode == "text" else f"|{mode}|{source}"
    return hashlib.sha1(f"{video_prompt}|{seed}{extra}".encode()).hexdigest()[:16]


def _source(sh: dict) -> str:
    if sh.get("clip_from") == "photo":
        return f"{sh.get('search', '')}#{sh.get('pick') or 1}"
    if sh.get("clip_from") == "still":
        # 2026-12-30: space pictures lost the temple words, and with them the made clips of two videos their ids
        from . import prompts
        p = sh.get("prompt", "")
        return p.replace(f" {prompts.ONLY_SPACE}", "").replace(f"AVOID: {prompts.AVOID_SPACE}", f"AVOID: {prompts.AVOID}") if prompts.ONLY_SPACE in p else p
    return ""


def _raw_job_id(sh: dict, seed: int) -> str:
    return job_id((sh.get("video_prompt") or "").strip(), seed, sh.get("clip_from") or "text", _source(sh))


def shot_job_id(sh: dict, seed: int) -> str:
    """The clip's id, hashed with the original shared STYLE/AVOID text (prompts.*_ID) in place of the current one, so
    a later edit of that shared text keeps every made clip valid. The worker still gets the current prompt."""
    from . import prompts
    vp = (sh.get("video_prompt") or "").strip()
    vp = vp.replace(prompts.STYLE_VID, prompts.STYLE_VID_ID).replace(prompts.AVOID, prompts.AVOID_ID)
    return job_id(vp, seed, sh.get("clip_from") or "text", _source(sh))


def made_url(done: dict, job: dict) -> str | None:
    """The made clip of a job, by its id or (clips made 2026-12-19 06:31-today under the edited AVOID) its raw id."""
    return done.get(job["id"]) or (done.get(job["alt"]) if job.get("alt") else None)


def seed_beat(b: dict, i: int) -> int:
    """The beat number a shot's seed (and so its clip id) comes from: ytauto.cta inserts beats without changing it."""
    return i if b.get("seed_beat") is None else b["seed_beat"]


def _clip_shots(board: dict):
    for i, b in enumerate(board["beats"]):
        for k, sh in enumerate(b.get("shots") or []):
            if sh.get("video") and (sh.get("video_prompt") or "").strip():
                yield i, k, sh, 1000 + seed_beat(b, i) * 10 + k


SETTING_MAX = 190


def _short_setting(prompt: str) -> str:
    """Cut a long SETTING line at a comma. 2026-12-23 Kailasa: only the clips whose prompt carried the 490-letter list of
    repeated carvings came out with a grid pattern (4 pictures, 5 seeds); a short line gave a clean clip. The first
    picture already shows the place. Ids are hashed from the full prompt, so they don't change."""
    def cut(m: re.Match) -> str:
        s = m.group(2)
        if len(s) <= SETTING_MAX:
            return m.group(0)
        head = s[:SETTING_MAX]
        k = max(head.rfind(c) for c in ",;")
        return m.group(1) + head[:k if k > 60 else head.rfind(" ")].rstrip(" ,;:") + "."
    return re.sub(r"(?m)^(SETTING: )(.*)$", cut, prompt)


def jobs_for(board: dict) -> list[dict]:
    chars = board.get("characters") or {}
    out = []
    for i, k, sh, seed in _clip_shots(board):
        vp = sh["video_prompt"].strip()
        neg = ", ".join(x for x in (NEGATIVE, sh.get("negative") or "") if x)
        jid, raw = shot_job_id(sh, seed), _raw_job_id(sh, seed)
        out.append({"id": jid, "prompt": _short_setting(expand(vp, chars)[0]), "negative": neg,
                    "seconds": SECONDS, "seed": seed, "hero": bool(sh.get("hero")), "beat": i,
                    "mode": sh.get("clip_from") or "text", **({"alt": raw} if raw != jid else {})})
    out.sort(key=lambda j: (not j["hero"], j["beat"]))   # hero clips first
    return out


def archive_photo(search: str, pick: int | None) -> tuple[Path, dict] | None:
    """The full-size archive photo the writer picked on the contact sheet, with its credit data."""
    sys.path.insert(0, str(settings.ROOT / "motion"))
    from pipeline import archive  # noqa: PLC0415
    cands = archive.search(search)
    c = next((c for c in cands if c["n"] == (pick or 1)), None)
    if not c or not archive.full(c):
        return None
    return settings.ROOT / c["file"], c


def _frame(src: Path) -> bytes:
    """Cover-crop to the clip size: the GPU starts the clip on exactly this picture."""
    import io
    from PIL import Image, ImageOps
    im = ImageOps.fit(Image.open(src).convert("RGB"), (W, H), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    return buf.getvalue()


def _first_image(sh: dict, seed: int, chars: dict, errors: list[str]) -> Path | None:
    if sh.get("clip_from") == "photo":
        got = archive_photo(sh["search"], sh.get("pick"))
        return got[0] if got else None
    got = scenes.shot(sh["prompt"], chars, seed=seed, errors=errors)   # cached ("still" and "text" clips)
    return Path(got["file"]) if got else None


def attach_images(board: dict, board_id: str, jobs: list[dict], log=None) -> None:
    """Make + upload the first frame of every image+text job that isn't made yet. A job whose image can't be made
    stays without one, and the GPU makes it from text (so the video still gets its clip)."""
    want = {j["id"]: j for j in jobs if j["mode"] != "text" or TEXT_STILL}
    if not want:
        return
    try:
        done = status(board_id).get("done") or {}
    except Exception:  # noqa: BLE001 - nothing known yet: make them all
        done = {}
    try:
        have = clipstore.images(board_id)
    except Exception:  # noqa: BLE001
        have = {}
    chars = board.get("characters") or {}
    made, failed = 0, []
    for i, k, sh, seed in _clip_shots(board):
        j = want.get(shot_job_id(sh, seed))
        if not j or made_url(done, j):
            continue
        # 2026-12-26: every run drew the waiting pictures again: one that had been looked at and was right came back wrong
        # (Bhima became a bundle of cloth), and it used up the free quota. The id holds the picture's description, so the
        # same id = the same wish: keep the stored picture. (A "text" clip's id does not hold it: drawn again as before.)
        if j["mode"] != "text" and j["id"] in have:
            j["image"] = have[j["id"]]
            continue
        errors: list[str] = []
        try:
            src = _first_image(sh, seed, chars, errors)
            if not src:
                raise RuntimeError("; ".join(errors) or "no image")
            j["image"] = clipstore.put_image(board_id, j["id"], _frame(src))
            made += 1
        except Exception as exc:  # noqa: BLE001
            failed.append(f"beat {i}: {exc}"[:120])
    if log:
        log.event("clips", f"uploaded {made} first-frame images for image+text clips"
                           + (f"; {len(failed)} fall back to text: {failed[:3]}" if failed else ""))


def publish(board: dict, board_id: str, log=None) -> int:
    """Post this video's clip jobs; the college GPU picks them up within ~2 minutes."""
    if not clipstore.token():
        return 0
    jobs = jobs_for(board)
    from . import runlog
    if runlog.already_made(board.get("topic")):
        # owner 2026-12-18: an already-made video reuses its clips, never new ones: post only the made jobs, so no
        # worker (Modal/Kaggle) ever sees a missing clip of this video as work
        done = clipstore.state(board_id).get("done") or {}
        jobs = [j for j in jobs if made_url(done, j)]
        if log:
            log.event("clips", f"already-made video: reusing its {len(jobs)} made clips, no new clips (owner rule)")
        if not jobs:
            return 0
    attach_images(board, board_id, jobs, log)
    try:
        clipstore.post(board_id, [{k: v for k, v in j.items() if k != "alt"} for j in jobs])
    except Exception as exc:  # noqa: BLE001 - the render still works with the free cloud GPUs
        if log:
            log.event("clips", f"could not post clip jobs: {exc}")
        return 0
    if log:
        log.event("clips", f"posted {len(jobs)} clip jobs for the college GPU (board {board_id})")
    return len(jobs)


def status(board_id: str) -> dict:
    return clipstore.state(board_id)


def wait(board: dict, board_id: str, log=None) -> int:
    """Block until every posted clip is back (or WAIT_MIN passed), download them. Returns how many arrived."""
    jobs = jobs_for(board)
    want = {j["id"] for j in jobs}
    if not want or not clipstore.token():
        return 0
    CACHE.mkdir(parents=True, exist_ok=True)
    t0, last = time.time(), -1
    progress_at, checked, worker = t0, 0.0, "unknown"
    while True:
        try:
            done = status(board_id).get("done") or {}
        except Exception as exc:  # noqa: BLE001
            done = {}
            if log:
                log.event("clips", f"clip status failed: {exc}")
        for j in jobs:
            jid, url = j["id"], made_url(done, j)
            if url and jid not in _got:
                dst = CACHE / f"{jid}.mp4"
                if not dst.exists():
                    dst.write_bytes(requests.get(url, timeout=120).content)
                _got[jid] = str(dst)
        have = len(want & set(_got))
        if have != last and log:
            log.event("clips", f"college GPU: {have}/{len(want)} clips ready after {(time.time() - t0) / 60:.0f} min")
        if have != last:
            progress_at = time.time()
        last = have
        if have == len(want) or time.time() - t0 > WAIT_MIN * 60:
            return have
        if time.time() - checked > 300:          # ask Kaggle at most every 5 min
            checked, worker = time.time(), _worker_state()
        waited = (time.time() - t0) / 60
        if worker in ("queued", "none") and waited > IDLE_WAIT_MIN:
            if log:
                log.event("clips", f"GPU worker is {worker}, not making clips: stop waiting after {waited:.0f} min "
                                   f"({have}/{len(want)} ready; the rest stay AI stills this time)")
            return have
        if worker == "running" and (time.time() - progress_at) / 60 > STALL_WAIT_MIN:
            if log:
                log.event("clips", f"no new clip for {STALL_WAIT_MIN:.0f} min: stop waiting ({have}/{len(want)} ready)")
            return have
        time.sleep(60)


def _worker_state() -> str:
    """running / queued / none / unknown for the Kaggle clip worker (unknown = can't tell: keep the old wait)."""
    import os
    if not os.getenv("KAGGLE_USERNAME"):
        return "unknown"
    try:
        from . import kaggle_clips
        st = kaggle_clips.state().lower()
    except Exception:  # noqa: BLE001
        return "unknown"
    for k in ("running", "queued"):
        if f"kernelworkerstatus.{k}" in st:
            return k
    if "kernelworkerstatus." in st or "not found" in st or "404" in st:
        return "none"
    return "unknown"


def pulled(sh: dict, seed: int) -> str | None:
    return _got.get(shot_job_id(sh, seed))


def first_frame(mp4: str) -> str:
    """The clip's first frame as a jpg (the still the scene shows before/after the clip; costs no image quota)."""
    dst = Path(mp4).with_suffix(".jpg")
    if not dst.exists():
        subprocess.run([settings.binary("ffmpeg"), "-y", "-v", "error", "-i", mp4, "-frames:v", "1", "-q:v", "2",
                        str(dst)], check=True)
    return str(dst)


class _Print:
    def event(self, kind: str, msg: str) -> None:
        print(f"[{kind}] {msg}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["publish"]:   # render.yml's first step: python -m ytauto.gpu_pull publish boards/X.json
        from . import writer
        bp = Path(sys.argv[2])
        print(publish(writer.load(bp, None, check_history=False), board_id(bp), _Print()), "clip jobs posted for",
              board_id(bp))
    elif sys.argv[1:2] == ["status"]:
        s = status(sys.argv[2])
        print(f"{s['board']}: {len(s['done'])}/{len(s['jobs'])} clips done")
    else:
        print(__doc__)
