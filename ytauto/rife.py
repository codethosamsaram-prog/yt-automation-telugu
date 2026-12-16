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

from . import settings

REPO = "TensorForger/RIFE-safetensors"
MAX_FPS = 24.0                 # only clips below this are interpolated (AI clips: 16 fps; stock/real video: no)
_model = None


def _net():
    import torch
    import torch.nn as nn
    import torch.nn.functional as F

    def conv(i, o, k=3, s=1, p=1, d=1):
        return nn.Sequential(nn.Conv2d(i, o, k, s, p, d, bias=True), nn.PReLU(o))

    def up(x, s):
        return F.interpolate(x, scale_factor=s, mode="bilinear", align_corners=False, recompute_scale_factor=False)

    def warp(img, flow):
        n, _, h, w = flow.shape
        gx = torch.linspace(-1.0, 1.0, w, device=flow.device, dtype=flow.dtype).view(1, 1, 1, w).expand(n, -1, h, -1)
        gy = torch.linspace(-1.0, 1.0, h, device=flow.device, dtype=flow.dtype).view(1, 1, h, 1).expand(n, -1, -1, w)
        flow = torch.cat([flow[:, 0:1] / ((img.shape[3] - 1.0) / 2.0), flow[:, 1:2] / ((img.shape[2] - 1.0) / 2.0)], 1)
        g = (torch.cat([gx, gy], 1) + flow).permute(0, 2, 3, 1)
        return F.grid_sample(img, g, mode="bilinear", padding_mode="border", align_corners=True)

    class IFBlock(nn.Module):
        def __init__(self, cin, c=64):
            super().__init__()
            self.conv0 = nn.Sequential(conv(cin, c // 2, 3, 2, 1), conv(c // 2, c, 3, 2, 1))
            self.convblock0 = nn.Sequential(conv(c, c), conv(c, c))
            self.convblock1 = nn.Sequential(conv(c, c), conv(c, c))
            self.convblock2 = nn.Sequential(conv(c, c), conv(c, c))
            self.convblock3 = nn.Sequential(conv(c, c), conv(c, c))
            self.conv1 = nn.Sequential(nn.ConvTranspose2d(c, c // 2, 4, 2, 1), nn.PReLU(c // 2),
                                       nn.ConvTranspose2d(c // 2, 4, 4, 2, 1))
            self.conv2 = nn.Sequential(nn.ConvTranspose2d(c, c // 2, 4, 2, 1), nn.PReLU(c // 2),
                                       nn.ConvTranspose2d(c // 2, 1, 4, 2, 1))

        def forward(self, x, flow, scale=1):
            x = up(x, 1.0 / scale)
            flow = up(flow, 1.0 / scale) / scale
            feat = self.conv0(torch.cat((x, flow), 1))
            feat = self.convblock0(feat) + feat
            feat = self.convblock1(feat) + feat
            feat = self.convblock2(feat) + feat
            feat = self.convblock3(feat) + feat
            return up(self.conv1(feat), scale) * scale, up(self.conv2(feat), scale)

    class IFNet(nn.Module):
        def __init__(self):
            super().__init__()
            self.block0 = IFBlock(7 + 4, c=90)
            self.block1 = IFBlock(7 + 4, c=90)
            self.block2 = IFBlock(7 + 4, c=90)
            self.block_tea = IFBlock(10 + 4, c=90)   # training-only teacher; kept so the weights load strictly

        def forward(self, x):
            img0, img1 = x[:, :3], x[:, 3:]
            flow = x[:, :4] * 0
            mask = x[:, :1] * 0
            w0, w1 = img0, img1
            for blk, scale in zip((self.block0, self.block1, self.block2), (4, 2, 1)):
                f0, m0 = blk(torch.cat((w0, w1, mask), 1), flow, scale=scale)
                f1, m1 = blk(torch.cat((w1, w0, -mask), 1), torch.cat((flow[:, 2:4], flow[:, :2]), 1), scale=scale)
                flow = flow + (f0 + torch.cat((f1[:, 2:4], f1[:, :2]), 1)) / 2
                mask = mask + (m0 - m1) / 2
                w0, w1 = warp(img0, flow[:, :2]), warp(img1, flow[:, 2:4])
            m = torch.sigmoid(mask)
            return w0 * m + w1 * (1 - m)

    return IFNet()


def model():
    global _model
    if _model is None:
        import torch
        from huggingface_hub import hf_hub_download
        from safetensors.torch import load_file
        torch.set_num_threads(os.cpu_count() or 2)
        net = _net()
        net.load_state_dict(load_file(hf_hub_download(REPO, "flownet.safetensors")))
        _model = net.eval()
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
            mid = net(torch.cat([prev, nxt], 1))[0, :, :h, :w]
            enc.stdin.write((mid.clamp(0, 1) * 255).round().byte().permute(1, 2, 0).numpy().tobytes())
            prev = nxt
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError("ffmpeg failed writing the interpolated clip")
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
        interpolate(src, dst)
        return str(dst)
    except Exception as exc:  # noqa: BLE001
        print(f"[rife] skipped {Path(src).name}: {type(exc).__name__}: {exc}", flush=True)
        return str(src)


if __name__ == "__main__":
    interpolate(sys.argv[1], sys.argv[2])
