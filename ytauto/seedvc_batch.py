"""Seed-VC on many takes, ONE take per conversion, model loaded once. Standalone (no ytauto imports) so the Kaggle
kernel can run it from its dataset, exactly like the GitHub runners and voicegen do.

Why (owner 2026-12-17: "the voice is breaking, incomplete words, and after a line complete silence"):
Seed-VC v1 (f0 model) has a 30 s context and the reference voice takes part of it: max_source_window = 30 s - ref.
  * The 25 s voicegen target left only ~5 s for the source, so every line was cut into ~5 s pieces converted
    independently and glued with a 0.19 s crossfade -> words broke at every join.
  * The old way joined ALL takes into one long file (one pass): chunk joins every ~27 s landed mid-word, and the cut
    points used to split it back drifted (the +-0.06 s seen in tests) -> clipped word starts/ends.
Now: the reference is trimmed to REF_S (10 s, ending in a pause), each take is converted on its own (a take longer
than the window is first split at its quietest pause), and a very quiet room tone fills the dead digital silence the
converter leaves between words, so pauses sound like a room, not like the audio dropped out.

    python seedvc_batch.py --svc /tmp/svc --target target.wav --src-dir takes/ --out-dir vc/ [--fp16 False]
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np

REF_S = float(os.getenv("VC_REF_S", "10"))        # reference length: leaves ~19 s of the 30 s context for the take
CONTEXT_S = 29.5                                   # Seed-VC f0 model: sr // hop * 30 frames (44100 // 512 * 30 = 29.95 s)
ROOM_DB = float(os.getenv("VC_ROOM_DB", "-62"))    # room tone level (dBFS RMS); 0 turns it off
FADE_S = 0.012


def _load(path: Path, sr: int) -> np.ndarray:
    import librosa
    return librosa.load(str(path), sr=sr, mono=True)[0].astype(np.float32)


def _frames_db(y: np.ndarray, sr: int, win: float = 0.03) -> np.ndarray:
    h = max(1, int(win * sr))
    n = len(y) // h
    if n == 0:
        return np.full(1, -120.0)
    return 20 * np.log10(np.sqrt((y[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)


def trim_reference(y: np.ndarray, sr: int, seconds: float = REF_S) -> np.ndarray:
    """The first <= `seconds` of the target, cut in the quietest spot of its last 3 s (never mid-word)."""
    if len(y) <= seconds * sr:
        return y
    h = int(0.03 * sr)
    db = _frames_db(y[: int(seconds * sr)], sr)
    lo = max(0, len(db) - int(3 / 0.03))
    tail = db[lo:]
    last = int(np.nonzero(tail <= tail.min() + 1.0)[0][-1])   # the LATEST quietest spot keeps the most voice
    cut = (lo + last) * h + h // 2
    return y[:cut]


def split_long(y: np.ndarray, sr: int, max_s: float) -> list[np.ndarray]:
    """Split a take longer than max_s at its quietest pause near the middle (recursively), so no part is chunked."""
    if len(y) <= max_s * sr:
        return [y]
    h = int(0.03 * sr)
    db = _frames_db(y, sr)
    n = len(db)
    lo, hi = int(n * 0.3), int(n * 0.7)
    cut = (lo + int(np.argmin(db[lo:hi]))) * h + h // 2
    return split_long(y[:cut], sr, max_s) + split_long(y[cut:], sr, max_s)


def _fade(y: np.ndarray, sr: int) -> np.ndarray:
    n = min(int(FADE_S * sr), len(y) // 2)
    if n > 1:
        y = y.copy()
        ramp = np.linspace(0, 1, n, dtype=np.float32)
        y[:n] *= ramp
        y[-n:] *= ramp[::-1]
    return y


def room_tone(n: int, sr: int, db: float = ROOM_DB, seed: int = 0) -> np.ndarray:
    """Soft, dark noise like a quiet room (white noise through a one-pole low-pass, ~-62 dBFS)."""
    if not db or n <= 0:
        return np.zeros(max(n, 0), np.float32)
    rng = np.random.default_rng(seed)
    w = rng.standard_normal(n).astype(np.float32)
    a = np.exp(-2 * np.pi * 1800 / sr)
    try:
        from scipy.signal import lfilter
        w = lfilter([1 - a], [1, -a], w).astype(np.float32)
    except ImportError:
        pass
    rms = float(np.sqrt((w ** 2).mean())) or 1.0
    return w * (10 ** (db / 20) / rms)


class Converter:
    """Seed-VC inference.main() with load_models memoised: one model load, then one call per take."""

    def __init__(self, svc: Path, fp16: bool, steps: int):
        self.svc, self.steps, self.fp16 = svc.resolve(), steps, fp16
        os.environ.update({"USE_TF": "0", "TRANSFORMERS_NO_TF": "1", "USE_FLAX": "0"})
        os.chdir(self.svc)                       # inference.py uses relative checkpoint/config paths
        sys.path.insert(0, str(self.svc))
        import inference                         # noqa: E402  (Seed-VC's own module)
        import soundfile as sf
        import torchaudio
        orig, cache = inference.load_models, {}

        def load_once(a):
            if "m" not in cache:
                cache["m"] = orig(a)
            return cache["m"]
        inference.load_models = load_once
        # inference.py saves with torchaudio (needs a backend the runners may lack): soundfile does the same job
        torchaudio.save = lambda p, w, sr, *a, **k: sf.write(p, w.cpu().squeeze(0).numpy(), sr)
        self.inference, self.sf = inference, sf

    def convert(self, src: Path, ref: Path, out_dir: Path) -> tuple[np.ndarray, int]:
        args = SimpleNamespace(source=str(src), target=str(ref), output=str(out_dir), diffusion_steps=self.steps,
                               length_adjust=1.0, inference_cfg_rate=0.7, f0_condition=True, auto_f0_adjust=True,
                               semi_tone_shift=0, checkpoint=None, config=None, fp16=self.fp16)
        for old in out_dir.glob("*.wav"):
            old.unlink()
        self.inference.main(args)
        y, sr = self.sf.read(str(next(out_dir.glob("*.wav"))), dtype="float32")
        return (y if y.ndim == 1 else y.mean(1)), sr


def run(svc: Path, target: Path, src_dir: Path, out_dir: Path, fp16: bool, steps: int) -> int:
    import soundfile as sf
    src_dir, out_dir, target = src_dir.resolve(), out_dir.resolve(), target.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    work = out_dir.parent / f".{out_dir.name}_work"
    work.mkdir(parents=True, exist_ok=True)
    srcs = sorted(p for p in src_dir.iterdir() if p.suffix.lower() in {".wav", ".flac", ".mp3", ".m4a", ".ogg", ".webm"})
    conv = Converter(svc, fp16, steps)
    sr_in = 44100
    ref_y = trim_reference(_load(target, sr_in), sr_in)
    ref = work / "ref.wav"
    sf.write(str(ref), ref_y, sr_in)
    max_s = CONTEXT_S - len(ref_y) / sr_in - 1.0
    print(f"[seedvc] {len(srcs)} takes, reference {len(ref_y) / sr_in:.1f} s -> up to {max_s:.1f} s per pass", flush=True)
    t_all = time.time()
    for k, src in enumerate(srcs):
        t0 = time.time()
        y = _load(src, sr_in)
        pieces = split_long(y, sr_in, max_s)
        outs, sr = [], sr_in
        for j, piece in enumerate(pieces):
            p = work / f"src_{j}.wav"
            sf.write(str(p), piece, sr_in)
            got, sr = conv.convert(p, ref, work / "out")
            outs.append(_fade(got, sr))
        out = np.concatenate(outs) if outs else np.zeros(1, np.float32)
        out = out + room_tone(len(out), sr, seed=k)
        sf.write(str(out_dir / f"{src.stem}.wav"), np.clip(out, -1, 1), sr)
        print(f"[seedvc] {k + 1}/{len(srcs)} {src.stem}: {len(y) / sr_in:.1f} s in {len(pieces)} pass(es), "
              f"{time.time() - t0:.0f} s", flush=True)
    print(f"[seedvc] done: {len(srcs)} takes in {time.time() - t_all:.0f} s", flush=True)
    return len(srcs)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--svc", type=Path, default=Path(os.getenv("SEEDVC_DIR", "/tmp/svc")))
    ap.add_argument("--target", type=Path, required=True)
    ap.add_argument("--src-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--fp16", default="False")
    ap.add_argument("--steps", type=int, default=int(os.getenv("VC_STEPS", "50")))
    a = ap.parse_args()
    run(a.svc, a.target, a.src_dir, a.out_dir, a.fp16.lower() in ("1", "true", "yes"), a.steps)
    return 0


if __name__ == "__main__":
    sys.exit(main())
