"""Foley bank, synthesized (royalty-free): whoosh, whoosh_soft, paper_slide, shutter, ui_pop, marker, tick,
tick_low, bass_hit. Written to motion/public/sfx/*.wav once; Remotion's timeline.ts places them."""

from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 48000


def _write(path: Path, sig: np.ndarray) -> None:
    sig = sig / (np.abs(sig).max() + 1e-9) * 0.9
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((sig * 32767).astype("<i2").tobytes())


def _band(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.clip((f - lo / 2) / (lo / 2), 0, 1) * np.clip((hi * 2 - f) / hi, 0, 1)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def _t(sec: float) -> np.ndarray:
    return np.arange(int(sec * SR)) / SR


def _noise(n: int, seed: int) -> np.ndarray:
    return np.random.default_rng(seed).normal(0, 1, n)


def whoosh(soft: bool = False) -> np.ndarray:
    d = 0.55 if soft else 0.45
    t = _t(d)
    env = np.sin(np.pi * t / d) ** (3 if soft else 2)
    lo, hi = _band(_noise(len(t), 1), 200, 1500), _band(_noise(len(t), 2), 1500, 6000)
    sweep = np.sin(np.pi * t / d)
    return (lo * (1 - sweep) + hi * sweep * (0.6 if soft else 1.0)) * env * (0.5 if soft else 1)


def paper_slide() -> np.ndarray:
    t = _t(0.5)
    grain = _band(_noise(len(t), 3), 1200, 9000)
    flutter = 0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 23 * t))
    return grain * flutter * np.exp(-t / 0.25) * np.minimum(1, t / 0.02)


def shutter() -> np.ndarray:
    out = np.zeros(int(0.25 * SR))
    for at, amp in ((0.0, 1.0), (0.07, 0.7)):
        n = int(0.03 * SR)
        click = _band(_noise(n, int(at * 100) + 4), 800, 7000) * np.exp(-np.arange(n) / (0.006 * SR))
        s = int(at * SR)
        out[s:s + n] += click * amp
    return out


def ui_pop() -> np.ndarray:
    t = _t(0.18)
    f = 900 + 600 * np.exp(-t / 0.02)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.05)


def marker() -> np.ndarray:
    t = _t(0.42)
    squeak = _band(_noise(len(t), 6), 2500, 7000) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t))
    return squeak * np.sin(np.pi * t / 0.42) * 0.6


def tick(low: bool = False) -> np.ndarray:
    t = _t(0.12)
    body = np.sin(2 * np.pi * (520 if low else 1250) * t) * np.exp(-t / 0.025)
    return body + _band(_noise(len(t), 7), 2000, 8000) * np.exp(-t / 0.004) * 0.4


def bass_hit() -> np.ndarray:
    t = _t(1.6)
    f = 36 + 70 * np.exp(-t / 0.045)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.5) + _noise(len(t), 8) * np.exp(-t / 0.005) * 0.2


def riser() -> np.ndarray:
    """1.6 s tension swell into a reveal: filtered noise opening up + a rising sine, cut dead at the end
    (the reveal's bass hit lands right there)."""
    t = _t(1.6)
    prog = t / 1.6
    noise = _noise(len(t), 9)
    dark, bright = _band(noise, 200, 900), _band(noise, 900, 6000)
    swell = (dark * (1 - prog) + bright * prog) * prog ** 2.2
    tone = np.sin(2 * np.pi * np.cumsum(110 * 2 ** (prog * 1.5)) / SR) * prog ** 3 * 0.5
    sig = swell / (np.abs(swell).max() + 1e-9) * 0.8 + tone
    sig[-int(0.015 * SR):] *= np.linspace(1, 0, int(0.015 * SR))
    return sig / np.abs(sig).max() * 0.7


BANK = {"riser": riser, "whoosh": lambda: whoosh(), "whoosh_soft": lambda: whoosh(True), "paper_slide": paper_slide, "shutter": shutter,
        "ui_pop": ui_pop, "marker": marker, "tick": lambda: tick(), "tick_low": lambda: tick(True), "bass_hit": bass_hit}


def ensure(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, fn in BANK.items():
        p = out_dir / f"{name}.wav"
        if not p.exists():
            _write(p, fn())


if __name__ == "__main__":
    ensure(Path(__file__).resolve().parent.parent / "public" / "sfx")
    print("sfx bank ready")
