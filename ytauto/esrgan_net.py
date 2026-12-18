"""Real-ESRGAN compact x4 (realesr-general-x4v3), standalone (only torch): shipped as-is into the Kaggle clip worker
(gpu_worker/kaggle_kernel.py), which sharpens every Wan clip on the GPU right after RIFE: 832x480 -> x4 -> area-resized
to 1872x1080, so the 1080p video gets real detail instead of a blurry bilinear upscale (owner 2026-12-18: "use more repos
from GitHub").

Network = SRVGGNetCompact from xinntao/Real-ESRGAN (BSD-3-Clause, (c) Xintao Wang), reviewed 2026-12-18.
Weights: the official GitHub release asset realesr-general-x4v3.pth (v0.2.5.0).
"""

URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth"


def load(device="cpu", half=False):
    import os
    import urllib.request
    import torch
    dst = os.path.join(os.path.expanduser("~"), ".cache", "realesr-general-x4v3.pth")
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        urllib.request.urlretrieve(URL, dst)
    sd = torch.load(dst, map_location="cpu", weights_only=True)
    sd = sd.get("params_ema") or sd.get("params") or sd
    net = build()
    net.load_state_dict(sd, strict=True)
    net = net.eval().to(device)
    return net.half() if half else net


def build(num_feat=64, num_conv=32, upscale=4):
    import torch.nn as nn
    import torch.nn.functional as F

    class SRVGGNetCompact(nn.Module):
        def __init__(self):
            super().__init__()
            self.upscale = upscale
            body = [nn.Conv2d(3, num_feat, 3, 1, 1), nn.PReLU(num_parameters=num_feat)]
            for _ in range(num_conv):
                body += [nn.Conv2d(num_feat, num_feat, 3, 1, 1), nn.PReLU(num_parameters=num_feat)]
            body.append(nn.Conv2d(num_feat, 3 * upscale * upscale, 3, 1, 1))
            self.body = nn.ModuleList(body)
            self.upsampler = nn.PixelShuffle(upscale)

        def forward(self, x):
            out = x
            for layer in self.body:
                out = layer(out)
            return self.upsampler(out) + F.interpolate(x, scale_factor=self.upscale, mode="nearest")

    return SRVGGNetCompact()


def upscale_frames(net, frames, out_h=1080, device="cuda", half=True):
    """frames: list of (h, w, 3) floats 0-1 (numpy) -> list of (out_h, ~w*out_h/h, 3) floats 0-1, one frame at a time."""
    import numpy as np
    import torch
    import torch.nn.functional as F
    out = []
    with torch.inference_mode():
        for f in frames:
            x = torch.from_numpy(np.ascontiguousarray(f)).permute(2, 0, 1)[None].to(device)
            x = x.half() if half else x.float()
            y = net(x).clamp(0, 1).float()
            h, w = f.shape[:2]
            ow = int(round(w * out_h / h / 2)) * 2
            y = F.interpolate(y, size=(out_h, ow), mode="area")
            out.append(y[0].permute(1, 2, 0).cpu().numpy())
    return out
