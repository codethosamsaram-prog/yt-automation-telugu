"""College GPU, PULL mode (owner 2026-11-30): the college network blocks Cloudflare tunnels, so nothing connects IN.

Every 2 minutes this asks the recorder site for the newest video's clip jobs (detailed motion prompts written from
the script), makes each missing clip with Wan 2.2 TEXT-to-video, and uploads the mp4 back. The cloud render waits
for them and edits them in. ONLY video clips run here: no images, no voice.

    python pull.py            # run forever (start_pull_windows.bat)
    python pull.py once       # one pass, then exit (test)
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import traceback
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
POLL_S = 120


def load_env() -> None:
    f = HERE / "worker.env"
    if not f.exists():
        sys.exit("worker.env is missing")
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
    print(f"[pull] key: {len(key)} chars, fingerprint {hashlib.sha256(key.encode()).hexdigest()[:12]} "
          "(the laptop's is 48 chars, 3fe8aa9cd1a1)", flush=True)


def site() -> str:
    return os.environ.get("RECORDER_URL", "https://yt-recorder.vercel.app").rstrip("/")


def call(method: str, path: str, data: bytes | None = None, ctype: str = "application/json") -> dict:
    req = urllib.request.Request(site() + path, data=data, method=method,
                                 headers={"x-gpu-key": os.environ["GPU_SECRET"], "Content-Type": ctype,
                                          "User-Agent": "college-gpu-worker"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())


_pipe = None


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


def make_clip(job: dict, out: Path) -> Path:
    """Text-to-video from the detailed prompt -> small H.264 mp4 (< 4 MB, so it fits the upload limit)."""
    import imageio_ffmpeg
    import torch
    from diffusers.utils import export_to_video
    p = pipe()
    w, h, fps = 1280, 704, 24
    frames = int(float(job.get("seconds", 3.5)) * fps)
    frames = frames - (frames - 1) % 4                       # Wan needs 4k+1 frames
    video = p(prompt=job["prompt"][:2000], negative_prompt=job.get("negative", "")[:1000],
              height=h, width=w, num_frames=frames, num_inference_steps=int(os.environ.get("WAN_STEPS", "30")),
              guidance_scale=5.0, generator=torch.Generator("cuda").manual_seed(int(job.get("seed", 7)))).frames[0]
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


def one_pass(failed: dict[str, int]) -> int:
    """Work through every queued video, oldest first; when one is finished, go straight to the next."""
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
            t0 = time.time()
            try:
                with tempfile.TemporaryDirectory() as tmp:
                    mp4 = make_clip(j, Path(tmp))
                    call("PUT", f"/api/clips?board={board}&id={j['id']}", mp4.read_bytes(), "video/mp4")
                made += 1
                print(f"[pull] {board} {j['id']} beat {j.get('beat')} {'HERO ' if j.get('hero') else ''}"
                      f"done in {time.time() - t0:.0f}s", flush=True)
            except Exception:  # noqa: BLE001 - try it again next pass (max 2 tries)
                failed[j["id"]] = failed.get(j["id"], 0) + 1
                traceback.print_exc()
        print(f"[pull] video {board}: finished its clips, moving to the next video", flush=True)
    return made


def main() -> None:
    load_env()
    print(f"[pull] asking {site()} for clip jobs every {POLL_S}s (Ctrl+C to stop)", flush=True)
    failed: dict[str, int] = {}
    while True:
        try:
            one_pass(failed)
        except Exception as exc:  # noqa: BLE001 - network hiccup: keep going
            print(f"[pull] {type(exc).__name__}: {exc}", flush=True)
        if sys.argv[1:] == ["once"]:
            return
        time.sleep(POLL_S)   # nothing left: check again in 2 minutes


if __name__ == "__main__":
    main()
