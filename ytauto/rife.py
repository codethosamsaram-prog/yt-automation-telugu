"""RIFE frame interpolation (owner 2026-12-16: "do all of them"): the Wan clips come at 16 fps, and the plain
fps=30 resample in clips._normalize repeats frames (visible judder on slow camera moves). RIFE v4 draws a real
in-between frame for every pair: 16 fps -> 32 fps of true motion, then _normalize resamples 32 -> 30 smoothly.

Model: RIFE v4 IFNet (hzwer/ECCV2022-RIFE, MIT, (c) Megvii), weights re-hosted as safetensors at
TensorForger/RIFE-safetensors (MIT). The network below is that repo's interpolation_model.py (reviewed 2026-12-16),
made device/dtype-agnostic so it runs in float32 on the GitHub CPU runner (~0.3-0.6 s a frame at 832x480).

    python -m ytauto.rife in.mp4 out.mp4      # doubles the frame rate
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

from . import rife_net, settings

MAX_FPS = 24.0                 # only clips below this are interpolated (AI clips: 16 fps; stock/real video: no)
# CPU fallback only (the Kaggle worker already smooths its clips on the GPU, so they arrive at 32 fps and are skipped):
# flow at half resolution (measured 2026-12-16: full quality = 150 s per 5 s clip on the runner), and a time budget
# per render, so RIFE can never stretch a render; clips past the budget get the old plain resample.
SCALES = (8, 4, 2) if os.getenv("RIFE_QUALITY", "fast") == "fast" else (4, 2, 1)
BUDGET_S = float(os.getenv("RIFE_BUDGET_S", "1200"))
_spent = 0.0
_model = None


def model():
    global _model
    if _model is None:
        import torch
        torch.set_num_threads(os.cpu_count() or 2)
        _model = rife_net.load("cpu")
    return _model


def probe(src: str | Path) -> tuple[int, int, float]:
    out = subprocess.run([settings.binary("ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate", "-of", "json", str(src)],
                         capture_output=True, text=True, check=True)
    s = json.loads(out.stdout)["streams"][0]
    num, den = (s["r_frame_rate"].split("/") + ["1"])[:2]
    return int(s["width"]), int(s["height"]), float(num) / float(den or 1)


def interpolate(src: str | Path, dst: str | Path) -> float:
    """src -> dst at twice the frame rate (every in-between frame drawn by RIFE). Returns the new fps."""
    import numpy as np
    import torch
    import torch.nn.functional as F
    w, h, fps = probe(src)
    ff = settings.binary("ffmpeg")
    raw = subprocess.run([ff, "-loglevel", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    ph, pw = (32 - h % 32) % 32, (32 - w % 32) % 32           # IFNet needs sides divisible by 32
    net = model()
    enc = subprocess.Popen([ff, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
                            "-r", str(fps * 2), "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                            "-pix_fmt", "yuv420p", str(dst)], stdin=subprocess.PIPE)

    def tens(f):
        t = torch.from_numpy(np.ascontiguousarray(f)).permute(2, 0, 1)[None].float() / 255.0
        return F.pad(t, (0, pw, 0, ph), mode="replicate")

    t0, prev = time.time(), tens(frames[0])
    with torch.inference_mode():
        for k in range(len(frames)):
            enc.stdin.write(frames[k].tobytes())
            if k + 1 == len(frames):
                break
            nxt = tens(frames[k + 1])
            mid = net(torch.cat([prev, nxt], 1), SCALES)[0, :, :h, :w]
            enc.stdin.write((mid.clamp(0, 1) * 255).round().byte().permute(1, 2, 0).numpy().tobytes())
            prev = nxt
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError("ffmpeg failed writing the interpolated clip")
    global _spent
    _spent += time.time() - t0
    print(f"[rife] {Path(src).name}: {len(frames)} -> {2 * len(frames) - 1} frames, {fps:g} -> {2 * fps:g} fps, "
          f"{time.time() - t0:.0f}s", flush=True)
    return fps * 2


def smooth(src: str | Path, dst: str | Path) -> str:
    """The clip to normalize: an interpolated copy when src is a low-fps AI clip, else src itself.
    Never raises: any failure keeps the old behaviour (ffmpeg's plain resample)."""
    if os.getenv("RIFE", "on") == "off":
        return str(src)
    try:
        d = Path(dst)
        if d.exists() and d.stat().st_size > 10_000 and d.stat().st_mtime >= Path(src).stat().st_mtime:
            return str(d)                       # made on an earlier render (cache/ is kept between runs)
        if probe(src)[2] >= MAX_FPS:
            return str(src)
        if _spent > BUDGET_S:
            print(f"[rife] budget of {BUDGET_S:.0f}s used: {Path(src).name} keeps the plain resample", flush=True)
            return str(src)
        interpolate(src, dst)
        return str(dst)
    except Exception as exc:  # noqa: BLE001
        print(f"[rife] skipped {Path(src).name}: {type(exc).__name__}: {exc}", flush=True)
        return str(src)


if __name__ == "__main__":
    interpolate(sys.argv[1], sys.argv[2])
