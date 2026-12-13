"""College GPU, weekly PULL session (owner 2026-11-30).

The college network blocks tunnels, so nothing connects IN. This asks the recorder site for the queued videos' clip
jobs (detailed motion prompts), makes each clip with Wan 2.2 TI2V-5B and uploads it back. ONLY video clips run
here: no images, no voice. A job with "image" (a URL, owner 2026-12-13) is IMAGE+TEXT-to-video: the clip starts on that
picture (an AI still or a real archive photo); without it, TEXT-to-video. If image mode fails, the job is made from
text instead, so the video still gets its clip.

Owner's rules for the shared lab PC:
  * STOP_AT (default 08:30, this PC's clock): it stops by itself before then, even with clips still pending
    (they carry over to next week). A clip is only started if it can finish in time.
  * Each clip should take 2-3 minutes: it times every clip and lowers the step count if clips run slow
    (CLIP_TARGET_S, default 150 s; never below MIN_STEPS).
  * On exit it deletes its temporary files and worker.env (the key), so nothing of ours stays on the shared PC.
    The models stay (they take hours to download).

    python pull.py            # run until STOP_AT or Ctrl+C (start_pull_windows.bat)
    python pull.py once       # one pass, then exit (test)
"""

from __future__ import annotations

import atexit
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
POLL_S = 120
TMP = Path(tempfile.gettempdir()) / "yt_gpu_pull"


def load_env() -> None:
    f = HERE / "worker.env"
    if not f.exists():
        sys.exit("worker.env is missing: start with start_pull_windows.bat (it asks for the key)")
    for line in f.read_text(encoding="utf-8-sig").splitlines():   # -sig: ignore a Windows BOM
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            k = k.strip().lstrip("﻿")
            if k == "GPU_SECRET" or k not in os.environ:      # worker.env always wins for the key
                os.environ[k] = v.strip().strip('"').strip("'").strip()
    key = os.environ.get("GPU_SECRET", "")
    if not key:
        sys.exit("worker.env has no GPU_SECRET")
    import hashlib
    print(f"[pull] key: {len(key)} chars, fingerprint {hashlib.sha256(key.encode()).hexdigest()[:12]}", flush=True)


# ---------- the 08:30 deadline + cleanup ----------

def deadline() -> dt.datetime:
    hh, mm = (int(x) for x in os.environ.get("STOP_AT", "08:30").split(":"))
    now = dt.datetime.now()
    d = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
    if d <= now:
        d += dt.timedelta(days=1)          # started after 08:30 -> stop at 08:30 tomorrow
    return d - dt.timedelta(minutes=int(os.environ.get("STOP_MARGIN_MIN", "5")))   # leave time to clean up


def cleanup() -> None:
    shutil.rmtree(TMP, ignore_errors=True)
    shutil.rmtree(HERE / "__pycache__", ignore_errors=True)
    if os.environ.get("KEEP_KEY") != "1":
        try:
            (HERE / "worker.env").unlink(missing_ok=True)
        except OSError:
            pass
    print("[pull] cleaned up: temporary files and worker.env (the key) deleted; models kept", flush=True)


def watchdog(stop: dt.datetime) -> None:
    """Hard stop: if a clip is still running at the deadline, kill everything and clean up."""
    while dt.datetime.now() < stop + dt.timedelta(minutes=3):
        time.sleep(20)
    print("[pull] deadline reached during a clip: hard stop", flush=True)
    cleanup()
    os._exit(0)


# ---------- talking to the site ----------

def site() -> str:
    return os.environ.get("RECORDER_URL", "https://yt-recorder.vercel.app").rstrip("/")


def call(method: str, path: str, data: bytes | None = None, ctype: str = "application/json") -> dict:
    req = urllib.request.Request(site() + path, data=data, method=method,
                                 headers={"x-gpu-key": os.environ["GPU_SECRET"], "Content-Type": ctype,
                                          "User-Agent": "college-gpu-worker"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())


# ---------- the model ----------

_pipe = None
steps = {"now": int(os.environ.get("WAN_STEPS", "24"))}
MIN_STEPS = int(os.environ.get("MIN_STEPS", "14"))
TARGET_S = float(os.environ.get("CLIP_TARGET_S", "150"))
times: list[float] = []


def pipe():
    global _pipe
    if _pipe is None:
        import torch
        from diffusers import AutoencoderKLWan, WanPipeline
        model = os.environ.get("WAN_MODEL", "Wan-AI/Wan2.2-TI2V-5B-Diffusers")
        vae = AutoencoderKLWan.from_pretrained(model, subfolder="vae", torch_dtype=torch.float32)
        _pipe = WanPipeline.from_pretrained(model, vae=vae, torch_dtype=torch.bfloat16)
        if "A14B" in model:
            _pipe.enable_model_cpu_offload()
        else:
            _pipe.to("cuda")
        print(f"[pull] loaded {model}", flush=True)
    return _pipe


_ipipe = None
_ifail = {"n": 0}


def ipipe():
    """The same model in image+text mode. Shares the loaded weights with pipe() (no second copy in VRAM)."""
    global _ipipe
    if _ipipe is None:
        from diffusers import WanImageToVideoPipeline
        _ipipe = WanImageToVideoPipeline.from_pipe(pipe())
        print("[pull] image+text mode ready", flush=True)
    return _ipipe


def first_frame(url: str, w: int, h: int):
    from PIL import Image, ImageOps
    req = urllib.request.Request(url, headers={"User-Agent": "college-gpu-worker"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    import io
    return ImageOps.fit(Image.open(io.BytesIO(data)).convert("RGB"), (w, h), Image.LANCZOS)


def make_clip(job: dict, out: Path) -> Path:
    """Text-to-video (or image+text-to-video when the job has "image") from the detailed prompt -> small H.264 mp4
    (< 4 MB, so it fits the upload limit)."""
    import imageio_ffmpeg
    import torch
    from diffusers.utils import export_to_video
    w, h, fps = 1280, 704, 24
    frames = int(float(job.get("seconds", 3.5)) * fps)
    frames = frames - (frames - 1) % 4                       # Wan needs 4k+1 frames
    args = dict(prompt=job["prompt"][:2000], negative_prompt=job.get("negative", "")[:1000],
                height=h, width=w, num_frames=frames, num_inference_steps=steps["now"], guidance_scale=5.0)
    gen = lambda: torch.Generator("cuda").manual_seed(int(job.get("seed", 7)))  # noqa: E731
    video = None
    if job.get("image") and _ifail["n"] < 3:     # image mode broke 3 times this session: text only from then on
        try:
            video = ipipe()(image=first_frame(job["image"], w, h), generator=gen(), **args).frames[0]
            print(f"[pull] {job['id']}: image+text ({job.get('mode', 'still')})", flush=True)
        except Exception:  # noqa: BLE001
            _ifail["n"] += 1
            traceback.print_exc()
            print(f"[pull] {job['id']}: image+text failed ({_ifail['n']}/3), making it from text", flush=True)
            torch.cuda.empty_cache()
    if video is None:
        video = pipe()(generator=gen(), **args).frames[0]
    raw = out / "raw.mp4"
    export_to_video(video, str(raw), fps=fps)
    small = out / "clip.mp4"
    for crf in (22, 26, 30):
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", str(raw), "-an",
                        "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p", str(small)],
                       check=True)
        if small.stat().st_size < 4_000_000:
            break
    return small


def tune(seconds: float) -> None:
    """Keep clips at 2-3 minutes: if the last 3 ran slow, take steps off (time scales ~linearly with steps)."""
    times.append(seconds)
    recent = times[-3:]
    avg = sum(recent) / len(recent)
    if len(recent) == 3 and avg > TARGET_S * 1.1 and steps["now"] > MIN_STEPS:
        new = max(MIN_STEPS, int(steps["now"] * TARGET_S / avg))
        if new < steps["now"]:
            print(f"[pull] clips average {avg:.0f}s (target {TARGET_S:.0f}s): steps {steps['now']} -> {new}", flush=True)
            steps["now"] = new
            times.clear()


# ---------- the loop ----------

def one_pass(failed: dict[str, int], stop: dt.datetime) -> tuple[int, bool]:
    """Work through every queued video, oldest first. Returns (clips made, deadline hit)."""
    st = call("GET", "/api/clips")
    queue = st.get("queue") or ([st] if st.get("board") else [])
    made = 0
    for q in queue:
        board, jobs, done = q.get("board"), q.get("jobs") or [], q.get("done") or {}
        todo = [j for j in jobs if j["id"] not in done and failed.get(j["id"], 0) < 2]
        if not todo:
            continue
        print(f"[pull] video {board}: {len(done)}/{len(jobs)} clips done, making {len(todo)}", flush=True)
        for j in todo:
            est = (sum(times[-3:]) / len(times[-3:])) if times else TARGET_S * 1.5
            if dt.datetime.now() + dt.timedelta(seconds=est) > stop:
                print(f"[pull] not enough time before {stop:%H:%M} for another clip: stopping "
                      "(the rest carry over to next week)", flush=True)
                return made, True
            t0 = time.time()
            try:
                TMP.mkdir(parents=True, exist_ok=True)
                with tempfile.TemporaryDirectory(dir=TMP) as tmp:
                    mp4 = make_clip(j, Path(tmp))
                    try:
                        call("PUT", f"/api/clips?board={board}&id={j['id']}", mp4.read_bytes(), "video/mp4")
                    except urllib.error.HTTPError as e:
                        if e.code != 409:          # 409 = already made (another session): fine
                            raise
                made += 1
                secs = time.time() - t0
                tune(secs)
                print(f"[pull] {board} {j['id']} beat {j.get('beat')} {'HERO ' if j.get('hero') else ''}"
                      f"done in {secs:.0f}s ({steps['now']} steps)", flush=True)
            except Exception:  # noqa: BLE001 - try it again next pass (max 2 tries)
                failed[j["id"]] = failed.get(j["id"], 0) + 1
                traceback.print_exc()
        print(f"[pull] video {board}: finished its clips, moving to the next video", flush=True)
    return made, False


def main() -> None:
    load_env()
    atexit.register(cleanup)
    stop = deadline()
    threading.Thread(target=watchdog, args=(stop,), daemon=True).start()
    print(f"[pull] asking {site()} for clip jobs; will stop by {stop:%a %H:%M} and clean up", flush=True)
    failed: dict[str, int] = {}
    while dt.datetime.now() < stop:
        try:
            _, hit = one_pass(failed, stop)
            if hit:
                break
        except Exception as exc:  # noqa: BLE001 - network hiccup: keep going
            print(f"[pull] {type(exc).__name__}: {exc}", flush=True)
        if sys.argv[1:] == ["once"]:
            break
        time.sleep(POLL_S)          # nothing left right now: check again in 2 minutes
    print("[pull] session over", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("[pull] stopped by hand", flush=True)
