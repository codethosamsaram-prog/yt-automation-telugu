"""Does a clip carry the video model's 16-pixel grid pattern? Numpy only: also copied into the Modal worker.

Wan VACE sometimes covers a clip with a checked pattern (Kailasa, 2026-12-23) although its first picture is clean.
The pattern repeats every 16 px at 832x480, so brightness jumps at the same place in every 16-px cell. On 45 clips the
value was 2.0-4.0 for the 5 clips with a visible grid and 0-1 for all others.
"""
from __future__ import annotations

import subprocess

import numpy as np

LIMIT = 1.5


def strength(gray) -> float:
    """Grid strength of 832x480 grey frames (n, 480, 832), 0-255."""
    best = 0.0
    for a in np.round(np.asarray(gray, dtype=float)):
        for ax in (0, 1):
            d = np.median(np.abs(np.diff(a, axis=ax)), axis=1 - ax)
            cell = np.median(d[:len(d) // 16 * 16].reshape(-1, 16), axis=0)
            best = max(best, float(cell.max() - np.median(cell)))
    return best


def of_file(mp4: str, ffmpeg: str = "ffmpeg") -> float:
    raw = subprocess.run([ffmpeg, "-v", "error", "-i", mp4, "-vf", "fps=1.3,scale=832:480", "-f", "rawvideo",
                          "-pix_fmt", "gray", "-"], capture_output=True, check=True, timeout=120).stdout
    return strength(np.frombuffer(raw, np.uint8).reshape(-1, 480, 832))
