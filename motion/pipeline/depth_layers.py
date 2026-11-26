"""True 2.5D: cut a photo into far / mid / near planes from a monocular depth map.

Depth comes from Depth-Anything-V2-Small (transformers, CPU, ~1-3 s per image). The far plane is the full
image with the foreground inpainted away (OpenCV Telea), so when the near planes slide nothing is torn;
mid and near are RGBA cut-outs with feathered alpha. Without torch/transformers it falls back to a
centre-weighted pseudo-depth, so the pipeline still renders (just with softer parallax).

    python -m pipeline.depth_layers photo.jpg out_dir/
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image

_pipe = None
MODEL = "depth-anything/Depth-Anything-V2-Small-hf"


def depth_map(img: Image.Image) -> tuple[np.ndarray, str]:
    """Normalized depth, 1 = nearest."""
    global _pipe
    try:
        if _pipe is None:
            from transformers import pipeline
            _pipe = pipeline("depth-estimation", model=MODEL, device=-1)
        d = np.asarray(_pipe(img)["depth"].resize(img.size), np.float32)
        src = "depth-anything-v2-small"
    except Exception as exc:  # noqa: BLE001 - no torch: soft pseudo-depth (bottom/centre nearer)
        print(f"depth model unavailable ({type(exc).__name__}); using pseudo-depth", file=sys.stderr)
        h, w = img.height, img.width
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        d = 0.6 * (y / h) + 0.4 * (1 - np.hypot((x - w / 2) / w, (y - h * 0.6) / h) * 1.6)
        src = "pseudo"
    d = (d - d.min()) / (np.ptp(d) + 1e-6)
    return d, src


def _feather(mask: np.ndarray, px: int) -> np.ndarray:
    import cv2
    k = px * 2 + 1
    return cv2.GaussianBlur(mask.astype(np.float32), (k, k), px / 2)


def make_planes(src: Path, out_dir: Path, max_side: int = 2400) -> dict:
    import cv2

    out_dir.mkdir(parents=True, exist_ok=True)
    img = Image.open(src).convert("RGB")
    if max(img.size) > max_side:
        img.thumbnail((max_side, max_side), Image.LANCZOS)
    d, how = depth_map(img)
    rgb = np.asarray(img)
    # thresholds from the depth distribution: nearest ~22 % = near plane, next ~28 % = mid
    t_near, t_mid = np.quantile(d, 0.78), np.quantile(d, 0.50)
    near = (d >= t_near).astype(np.uint8)
    mid = ((d >= t_mid) & (d < t_near)).astype(np.uint8)
    # clean speckle so planes are coherent shapes, not confetti
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    near = cv2.morphologyEx(cv2.morphologyEx(near, cv2.MORPH_OPEN, kernel), cv2.MORPH_CLOSE, kernel)
    mid = cv2.morphologyEx(mid, cv2.MORPH_OPEN, kernel) * (1 - near)  # exclusive: no ghost of the near plane
    feather = max(4, img.width // 300)

    # far plane: inpaint everything in front so moving near/mid planes reveal plausible background
    hole = cv2.dilate(((mid > 0) | (near > 0)).astype(np.uint8) * 255, kernel, iterations=2)
    small = cv2.resize(rgb, None, fx=0.5, fy=0.5)
    small_hole = cv2.resize(hole, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
    far_small = cv2.inpaint(small, small_hole, 7, cv2.INPAINT_TELEA)
    far = rgb.copy()
    far_up = cv2.resize(far_small, (rgb.shape[1], rgb.shape[0]), interpolation=cv2.INTER_CUBIC)
    far[hole > 0] = far_up[hole > 0]

    names = {}
    Image.fromarray(far).save(out_dir / f"{src.stem}_far.jpg", quality=92)
    names["far"] = f"{src.stem}_far.jpg"
    for name, m in (("mid", mid), ("near", near)):
        a = (_feather(m, feather) * 255).clip(0, 255).astype(np.uint8)
        Image.fromarray(np.dstack([rgb, a])).save(out_dir / f"{src.stem}_{name}.png", optimize=True)
        names[name] = f"{src.stem}_{name}.png"
    return {"planes": [names["far"], names["mid"], names["near"]], "depth": how}


if __name__ == "__main__":
    print(make_planes(Path(sys.argv[1]), Path(sys.argv[2])))
