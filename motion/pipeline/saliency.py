"""Where the eye goes in a still: the point a push-in should move toward.

Basis: automatic Ken Burns systems aim the virtual camera at the salient subject (Niklaus, Mai, Yang & Liu 2019,
"3D Ken Burns Effect from a Single Image", ACM TOG 38(6)). Our push-ins scaled around the frame centre, so a subject
off-centre drifted toward the edge as the camera "moved in". Now the zoom's origin is the subject.

Subject = U^2-Net-p salient-object mask (Qin et al. 2020, Pattern Recognition 106; via rembg, already used for the
thumbnail cut-out; 4.6 MB, ~0.25 s a still on CPU). Tested 2026-12-20 against spectral-residual saliency
(Hou & Zhang 2007), which locked onto pillar texture instead of the people. The point is the mask's weighted
centre across, and 40 % down from its top (heads and the top of an object draw the eye, not a body's middle).

    python -m pipeline.saliency photo.jpg      # prints the focus point (0..1, 0..1)
"""
from __future__ import annotations

import sys
from pathlib import Path

CLAMP = (0.3, 0.7)    # keeps >= 3.6 % overscan on every side at our 1.12 base scale (no edge ever shows)
_SESSION = None


def focus(path: str | Path, aspect: float = 16 / 9) -> list[float] | None:
    """(x, y) in 0..1 of the frame the image is cover-cropped into; None without a clear subject (or rembg)."""
    global _SESSION
    try:
        import numpy as np
        from PIL import Image
        from rembg import new_session, remove
        if _SESSION is None:
            _SESSION = new_session("u2netp")
        im = Image.open(path).convert("RGB")
    except Exception:  # noqa: BLE001 - no rembg / model download failed / unreadable: plain centre zoom
        return None
    w, h = im.size
    if w / h > aspect:                     # same centred crop as CSS object-fit: cover
        cw = int(h * aspect)
        im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
    else:
        ch = int(w / aspect)
        im = im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))
    im.thumbnail((640, 640))
    try:
        m = np.asarray(remove(im, session=_SESSION, only_mask=True), dtype=np.float32) / 255
    except Exception:  # noqa: BLE001
        return None
    cover = float((m > 0.5).mean())
    if not 0.03 <= cover <= 0.7:           # nothing, or the whole frame (a landscape): no single subject
        return None
    ys, xs = np.nonzero(m > 0.5)
    wts = m[ys, xs]
    fx = float((xs * wts).sum() / wts.sum()) / m.shape[1]
    top, bot = np.quantile(ys, [0.05, 0.95]) / m.shape[0]
    fy = float(top + 0.4 * (bot - top))
    c = lambda v: round(min(CLAMP[1], max(CLAMP[0], v)), 3)   # noqa: E731
    return [c(fx), c(fy)]


if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(f, focus(f))
