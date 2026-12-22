"""Foley bank. Since 2026-12-22 the 10 committed wavs in motion/public/sfx are REAL recordings from wyzowl/sfx-kit (CC0, research/sfx_kit_import.py); the synth functions below only fill in a missing file. Originally synthesized (royalty-free): whoosh, whoosh_soft, paper_slide, shutter, ui_pop, marker, tick,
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


# ---- ambience beds (owner 2026-12-19 "find new techniques"): place sound under the picture. 12 s seamless loops,
# chosen per scene by keywords in its shot description (build._ambience), played far under the voice.
AMB_S = 12.0


def _loop(sig: np.ndarray, fade: float = 1.5) -> np.ndarray:
    """Seamless loop: the tail is crossfaded into the head (equal power)."""
    n = int(fade * SR)
    head, tail = sig[:n], sig[-n:]
    w = np.linspace(0, 1, n)
    out = sig[n:].copy()
    out[-n:] = tail * np.cos(w * np.pi / 2) + head * np.sin(w * np.pi / 2)
    return out


def _slow(n: int, seed: int, rate: float) -> np.ndarray:
    """A smooth random 0-1 curve (gusts, swells) with ~rate changes per second."""
    rng = np.random.default_rng(seed)
    k = max(4, int(n / SR * rate))
    pts = rng.uniform(0, 1, k + 2)
    return np.interp(np.arange(n), np.linspace(0, n, k + 2), pts)


def amb_wind() -> np.ndarray:
    n = int((AMB_S + 1.5) * SR)
    x = _noise(n, 21)
    low, whistle = _band(x, 120, 700), _band(x, 700, 2200) * 0.25
    g = 0.35 + 0.65 * _slow(n, 22, 0.35) ** 1.5
    return _loop((low + whistle * g) * g)


def amb_water() -> np.ndarray:
    n = int((AMB_S + 1.5) * SR)
    x = _noise(n, 31)
    bubbles = _band(x, 300, 2500) * (0.55 + 0.45 * np.abs(np.sin(2 * np.pi * _slow(n, 32, 6) * 3)))
    return _loop(bubbles + _band(x, 60, 300) * 0.5)


def amb_rain() -> np.ndarray:
    n = int((AMB_S + 1.5) * SR)
    x = _noise(n, 41)
    hiss = _band(x, 2000, 9000) * 0.6
    drops = np.zeros(n)
    rng = np.random.default_rng(42)
    for at in rng.integers(0, n - 2000, 260):
        drops[at:at + 400] += rng.uniform(0.3, 1) * np.exp(-np.arange(400) / 60) * rng.choice([-1, 1])
    return _loop(hiss + _band(drops, 800, 6000) * 2.5)


def amb_fire() -> np.ndarray:
    n = int((AMB_S + 1.5) * SR)
    x = _noise(n, 51)
    roar = _band(x, 60, 400) * (0.6 + 0.4 * _slow(n, 52, 1.2))
    crack = np.zeros(n)
    rng = np.random.default_rng(53)
    for at in rng.integers(0, n - 800, 140):
        crack[at:at + 600] += rng.uniform(0.2, 1) * _noise(600, int(at)) * np.exp(-np.arange(600) / 70)
    return _loop(roar + _band(crack, 1500, 7000) * 1.6)


def amb_night() -> np.ndarray:
    n = int((AMB_S + 1.5) * SR)
    t = np.arange(n) / SR
    out = _band(_noise(n, 61), 100, 600) * 0.15                      # distant air
    for k, (f, rate, ph) in enumerate(((4300, 7.0, 0), (5100, 5.5, 0.3), (3900, 8.5, 0.6))):
        chirp = (np.sin(2 * np.pi * rate * t + ph * 6) > 0.6).astype(float)
        out += np.sin(2 * np.pi * f * t) * _band(chirp, 1, 60) * (0.25 + 0.2 * _slow(n, 62 + k, 0.2))
    return _loop(out)


def amb_temple() -> np.ndarray:
    n = int((AMB_S + 1.5) * SR)
    t = np.arange(n) / SR
    drone = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((110, 0.5), (165, 0.25), (220, 0.15)))
    drone = drone * (0.7 + 0.3 * _slow(n, 71, 0.15)) * 0.35 + _band(_noise(n, 72), 80, 500) * 0.15
    bell = np.zeros(n)
    for at_s in (1.2, 7.4):                                          # two distant bells per loop
        at = int(at_s * SR)
        m = n - at
        tt = np.arange(m) / SR
        strike = sum(np.sin(2 * np.pi * 620 * r * tt) * a * np.exp(-tt / d)
                     for r, a, d in ((1.0, 1, 2.6), (2.76, 0.5, 1.4), (5.4, 0.25, 0.7), (8.93, 0.12, 0.4)))
        bell[at:] += strike * 0.45
    return _loop(drone + _band(bell, 200, 7000))


AMBIENCE = {"wind": amb_wind, "water": amb_water, "rain": amb_rain, "fire": amb_fire, "night": amb_night,
            "temple": amb_temple}


BANK = {"riser": riser, "whoosh": lambda: whoosh(), "whoosh_soft": lambda: whoosh(True), "paper_slide": paper_slide, "shutter": shutter,
        "ui_pop": ui_pop, "marker": marker, "tick": lambda: tick(), "tick_low": lambda: tick(True), "bass_hit": bass_hit}


def ensure(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, fn in BANK.items():
        p = out_dir / f"{name}.wav"
        if not p.exists():
            _write(p, fn())
    for name, fn in AMBIENCE.items():
        p = out_dir / f"amb_{name}.wav"
        if not p.exists():
            _write(p, fn())


if __name__ == "__main__":
    ensure(Path(__file__).resolve().parent.parent / "public" / "sfx")
    print("sfx bank ready")
