"""The channel's own cold-open + sting music (owner 2026-12-20 "channel intro with strong BGM"). Original, synthesised
from scratch (no samples, no one else's track), on the SAME beat grid as build.GLIMPSE_GRID so every cut has a hit:

  montage  low D-minor drone swelling, a staccato 8th-note string ostinato that doubles to 16ths, a tom/boom on every
           cut (bigger on the bar), a noise + sine riser across the last 2.5 s
  drop     0.27 s of near silence with a reversed-cymbal suck into ...
  sting    the BRAAM (detuned distorted saws D1-D2-A2-D3-F3) + sub boom as the logo lands, a shimmer on top, long tail

python -m pipeline.intro_bgm  -> public/brand/intro_bgm.wav (44.1 kHz stereo, peak -3 dBFS). Deterministic.
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

from .build import GLIMPSE_DROP, GLIMPSE_GRID, PUBLIC, STING_FRAMES

SR = 44100
FPS = 30
rng = np.random.default_rng(7)


def _t(n: int) -> np.ndarray:
    return np.arange(n) / SR


def _saw(f: float | np.ndarray, n: int, harm: int = 12) -> np.ndarray:
    t, out = _t(n), np.zeros(n)
    ph = 2 * np.pi * (np.cumsum(np.broadcast_to(f, (n,))) / SR)
    for k in range(1, harm + 1):
        out += np.sin(k * ph) / k
    return out * 0.6


def _boom(n: int, f0: float = 95, f1: float = 42, dec: float = 0.28) -> np.ndarray:
    t = _t(n)
    f = f1 + (f0 - f1) * np.exp(-t / 0.05)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / dec)
    snap = rng.standard_normal(n) * np.exp(-t / 0.012) * 0.35
    return body + snap


def _add(buf: np.ndarray, sig: np.ndarray, at: int, g: float = 1.0) -> None:
    end = min(len(buf), at + len(sig))
    if at < end:
        buf[at:end] += sig[: end - at] * g


def make(out: Path) -> Path:
    cuts = np.cumsum([0] + GLIMPSE_GRID)                  # frame of every cut
    g_end = int(cuts[-1])
    drop = g_end + GLIMPSE_DROP
    total_f = drop + STING_FRAMES + 45                    # a little tail past the sting
    n = int(total_f / FPS * SR)
    L = np.zeros(n)
    s = lambda fr: int(fr / FPS * SR)                     # noqa: E731
    gN, dN = s(g_end), s(drop)

    # 1. drone: D2 + A2 + D3, swelling 0.12 -> 0.4 over the montage, slow tremolo that speeds up
    t = _t(gN)
    sw = 0.12 + 0.28 * (t / t[-1]) ** 1.5
    trem = 0.8 + 0.2 * np.sin(2 * np.pi * (2 + 6 * t / t[-1]) * t)
    drone = (_saw(73.42, gN, 8) + 0.7 * _saw(110.0, gN, 6) + 0.5 * _saw(146.83, gN, 5)) * sw * trem
    _add(L, drone, 0, 0.55)

    # 2. staccato ostinato: 8ths (D3 D3 F3 D3 | A3 ...), 16ths for the last third
    notes = [146.83, 146.83, 174.61, 146.83, 220.0, 146.83, 174.61, 196.0]
    step8, k, fr = 7.5, 0, 0.0
    while fr < g_end:
        f = notes[k % len(notes)]
        ln = s(3)
        env = np.exp(-_t(ln) / 0.05)
        _add(L, _saw(f, ln, 10) * env, s(fr), 0.32 + 0.25 * fr / g_end)
        fr += step8 if fr < g_end * 0.62 else step8 / 2
        k += 1

    # 3. a hit on every cut: big booms on the beat cuts, tighter toms as the cuts shorten
    for i, c in enumerate(cuts[:-1]):
        ln = GLIMPSE_GRID[i]
        big = ln >= 15 or i in (4, 8, 12, 16, 20)
        _add(L, _boom(s(20), 95 if big else 160, 42 if big else 80, 0.3 if big else 0.08), s(c), 0.9 if big else 0.45)

    # 4. riser over the last 2.5 s of the montage, cut dead at the drop
    rN = s(75)
    t = _t(rN)
    x = t / t[-1]
    glide = np.sin(2 * np.pi * np.cumsum(220 * 8 ** x) / SR)
    noise = np.convolve(rng.standard_normal(rN), np.ones(6) / 6, "same")
    _add(L, (glide * 0.35 + noise * 0.5) * x ** 2, gN - rN, 0.55)

    # 5. the drop: near silence + a reversed cymbal sucking into the BRAAM
    cN = dN - gN
    cym = rng.standard_normal(cN) * (np.linspace(0, 1, cN) ** 3)
    _add(L, np.diff(np.concatenate([[0], cym])), gN, 0.35)

    # 6. BRAAM + sub boom + shimmer as the logo lands
    bN = n - dN
    t = _t(bN)
    env = np.minimum(1, t / 0.02) * np.exp(-t / 1.6)
    braam = sum(_saw(f * (1 + d), bN, 14) for f, d in
                [(36.71, 0), (73.42, 0.004), (73.42, -0.004), (110.0, 0.003), (146.83, 0), (174.61, -0.002)])
    braam = np.tanh(braam * 1.8) * env
    _add(L, braam, dN, 0.75)
    _add(L, _boom(s(40), 70, 30, 0.9), dN, 1.0)
    sh = sum(np.sin(2 * np.pi * f * t) for f in (587.33, 880.0, 1174.66, 1760.0)) / 4
    sh *= np.minimum(1, np.maximum(0, (t - 0.25) / 0.6)) * np.exp(-np.maximum(0, t - 0.85) / 1.2)
    sh *= 0.7 + 0.3 * np.sin(2 * np.pi * 6 * t)
    _add(L, sh, dN, 0.22)

    # stereo: a few ms of delay on the right widens it; peak -3 dBFS; 30 ms fade at the very end
    R = np.concatenate([np.zeros(s(0.4)), L[: n - s(0.4)]]) * 0.9 + L * 0.1
    st = np.stack([L, R], 1)
    st /= np.abs(st).max() / 0.707
    st[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))[:, None]
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    return out


if __name__ == "__main__":
    print(make(PUBLIC / "brand" / "intro_bgm.wav"))
