"""Swap our synthesized foley (motion/pipeline/sfx_bank.py) for real recorded sounds from wyzowl/sfx-kit (CC0-1.0,
https://github.com/wyzowl/sfx-kit), owner 2026-12-22. Same file names, so timeline.ts places them exactly as before.

Each sound is trimmed so its sync point (sounds.json "sync.at") lands where our cue frame expects it, then scaled to
the RMS loudness of the file it replaces (the mix volumes in timeline.ts were tuned to those), written 48 kHz mono 16-bit.

    python research/sfx_kit_import.py            # downloads 10 wavs, overwrites motion/public/sfx/<name>.wav
"""
import io, json, sys, urllib.request
from pathlib import Path
import numpy as np
import soundfile as sf

RAW = "https://raw.githubusercontent.com/wyzowl/sfx-kit/main/"
OUT = Path(__file__).resolve().parent.parent / "motion" / "public" / "sfx"
SR = 48000
# our name: (kit id, seconds of the kit sound BEFORE its sync point to keep; None = keep from the start)
MAP = {
    "whoosh":      ("whoosh-medium-soft", 0.133),   # cue 4 frames before the cut; the swell's peak lands on the cut
    "whoosh_soft": ("whoosh-slow-soft", None),      # map routes / split: the long soft breath follows the move
    "bass_hit":    ("boom-hit-medium", 0.0),        # chapter + reveal hits: the boom starts on the frame
    "riser":       ("riser-2s-soft", 1.6),          # cue 1.6 s before the reveal: the rise peaks ON the reveal
    "ui_pop":      ("pop-small-in", 0.0),           # labels, pins, badges
    "paper_slide": ("foley-paper-slide", 0.0),      # insets, document headlines
    "marker":      ("writing-highlighter", None),   # highlighter sweep on document lines
    "tick":        ("writing-pen-tick", 0.03),      # checklist OK
    "tick_low":    ("notification-failure-knock", 0.0),  # checklist cross
    "shutter":     ("mechanical-shutter-heavy", 0.0),    # archival photos
}


def rms(y):
    y = y[np.abs(y) > np.abs(y).max() * 0.05] if len(y) else y
    return float(np.sqrt((y ** 2).mean())) if len(y) else 1e-9


def main():
    sounds = {s["id"]: s for s in json.load(urllib.request.urlopen(RAW + "sounds.json"))["sounds"]}
    for name, (kid, lead) in MAP.items():
        s = sounds[kid]
        y, sr = sf.read(io.BytesIO(urllib.request.urlopen(RAW + s["file"]).read()), dtype="float32", always_2d=True)
        y = y.mean(axis=1)
        if sr != SR:
            idx = np.arange(0, len(y), sr / SR)
            y = np.interp(idx, np.arange(len(y)), y).astype(np.float32)
        if lead is not None:
            start = max(0.0, s["sync"]["at"] - lead)
            y = y[int(start * SR):]
        n = int(0.004 * SR)                       # 4 ms fades: no click where we trimmed
        y[:n] *= np.linspace(0, 1, n)
        y[-n:] *= np.linspace(1, 0, n)
        dst = OUT / f"{name}.wav"
        old, _ = sf.read(dst, dtype="float32") if dst.exists() else (None, None)
        gain = rms(old) / rms(y) if old is not None else 0.5 / np.abs(y).max()
        y = y * gain
        if np.abs(y).max() > 0.95:                # never clip
            y *= 0.95 / np.abs(y).max()
        sf.write(dst, y, SR, subtype="PCM_16")
        print(f"{name:12s} <- {kid:28s} {len(y) / SR:.2f} s, gain {20 * np.log10(gain):+.1f} dB")


if __name__ == "__main__":
    sys.exit(main())
