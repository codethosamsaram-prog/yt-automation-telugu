"""Make the channel's target voice (owner 2026-12-17: "I don't like the voice, also the pronunciation"; "you only make
one voice which is more addictive and more listenable").

Why: the old target (assets/vc_target/target.mp3) was 3 s long, too little for Seed-VC to learn a voice, so the
converted narration sounded off and Telugu consonants blurred. The new target is ~25 s of clean, expressive Telugu
storytelling from AI4Bharat Indic Parler-TTS (Apache-2.0; synthetic, nobody's real voice), speaker "Prakash" (the
model's recommended Telugu male voice), steered by a description. Seed-VC copies its timbre; the owner's takes still
give every word, the pitch movement and the emotion (pick C settings unchanged).

On a GitHub runner (.github/workflows/voicegen.yml), never the laptop:
    python -m ytauto.voicegen make --board boards/2026-12-14.json --out work/voice      # candidates + target.wav
    python -m ytauto.voicegen test --takes-url URL --targets old.wav new.wav --out work/voice   # Seed-VC A/B
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import subprocess
import sys
import time
import zipfile
from pathlib import Path

import numpy as np

MODEL = "ai4bharat/indic-parler-tts"
SR_OUT = 44100
# Two deliveries of the same narrator; the one that scores best becomes THE voice (owner: one voice, chosen by me).
DESCRIPTIONS = {
    "deep_storyteller": ("Prakash speaks in a deep, low-pitched and warm voice at a slightly slow pace, like a calm "
                         "storyteller, with expressive emotion. The recording is very clear audio, close-sounding, "
                         "with no background noise."),
    "engaging_narrator": ("Prakash speaks with a moderately low pitch and an engaging, highly expressive storytelling "
                          "tone at a moderate pace. Very clear audio, a close-up studio recording with no background "
                          "noise."),
}


def _lines(board: dict, n: int = 9) -> list[str]:
    """Real storytelling lines (questions, pauses, reveals) from a board, 6-16 words each."""
    out = []
    for b in board["beats"]:
        t = re.sub(r"\s+", " ", b["narration"]).strip()
        if 6 <= len(t.split()) <= 16 and not re.search(r"[A-Za-z0-9]", t):
            out.append(t)
        if len(out) >= n:
            break
    return out


def _metrics(y: np.ndarray, sr: int, text: str) -> dict:
    import librosa
    y = y.astype(np.float32)
    f0 = librosa.yin(y, fmin=60, fmax=300, sr=sr, frame_length=2048)
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
    n = min(len(f0), len(rms))
    voiced = f0[:n][rms[:n] > np.percentile(rms[:n], 40)]
    med = float(np.median(voiced)) if len(voiced) else 0.0
    semis = 12 * np.log2(voiced / med) if med else np.zeros(1)
    S = np.abs(librosa.stft(y, n_fft=2048)) ** 2
    freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
    hiss = float(S[freqs > 9000].sum() / max(S.sum(), 1e-9))
    secs = len(y) / sr
    return {"f0": round(med, 1), "expr": round(float(np.std(semis)), 2), "hiss": round(hiss, 4),
            "secs": round(secs, 2), "spc": round(secs / max(len(text), 1), 3)}


def _score(m: dict) -> float:
    """Deep but not booming (~110-125 Hz), lively pitch (expressive = more listenable), clean, natural pace."""
    s = -abs(m["f0"] - 118) / 12 + min(m["expr"], 4.0) * 0.8 - m["hiss"] * 40
    if not 0.045 <= m["spc"] <= 0.13:      # garbled, cut off or dragged: Parler sometimes hallucinates
        s -= 10
    return round(s, 2)


def make(board_path: Path, out: Path) -> Path:
    import soundfile as sf
    import torch
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer
    torch.set_num_threads(os.cpu_count() or 2)
    out.mkdir(parents=True, exist_ok=True)
    board = json.loads(board_path.read_text(encoding="utf-8"))
    lines = _lines(board)
    model = ParlerTTSForConditionalGeneration.from_pretrained(MODEL).eval()
    tok = AutoTokenizer.from_pretrained(MODEL)
    dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
    sr = model.config.sampling_rate
    report = {}
    for name, desc in DESCRIPTIONS.items():
        d = dtok(desc, return_tensors="pt")
        clips, ms = [], []
        for k, text in enumerate(lines):
            p = tok(text, return_tensors="pt")
            t0 = time.time()
            torch.manual_seed(7 + k)
            with torch.inference_mode():
                g = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                                   prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
            y = g.cpu().numpy().squeeze().astype(np.float32)
            m = _metrics(y, sr, text)
            m["score"] = _score(m)
            print(f"[voicegen] {name} line {k}: {m} ({time.time() - t0:.0f}s)", flush=True)
            sf.write(out / f"{name}_{k}.wav", y, sr)
            clips.append((m["score"], y))
            ms.append(m)
        good = [y for s, y in clips if s > -5]                      # drop broken lines
        report[name] = {"score": round(float(np.mean([m["score"] for m in ms])), 2), "lines": ms, "usable": len(good)}
        gap = np.zeros(int(0.35 * sr), np.float32)
        joined = np.concatenate([np.concatenate([y, gap]) for y in good]) if good else np.zeros(1, np.float32)
        sf.write(out / f"{name}_joined.wav", joined[: 25 * sr], sr)
    best = max(report, key=lambda k: (report[k]["usable"] >= 4, report[k]["score"]))
    target = out / "target.wav"
    # loudness -20 LUFS, 44.1 kHz mono: what Seed-VC's reference loader expects
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out / f"{best}_joined.wav"), "-af",
                    "loudnorm=I=-20:TP=-2:LRA=7", "-ar", str(SR_OUT), "-ac", "1", str(target)], check=True)
    report["picked"] = best
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[voicegen] picked {best}: {report[best]['score']} ({report[best]['usable']} usable lines)", flush=True)
    return target


def test(takes_url: str, targets: list[Path], out: Path, n: int = 3) -> None:
    """Seed-VC (pick C, CPU) on n phone takes with each target -> out/<target-stem>_beat_XX.wav + an A/B mp3."""
    import requests
    from . import kaggle_vc as kv
    svc = Path(os.getenv("SEEDVC_DIR", "/tmp/svc"))
    out = out.resolve()                      # inference.py runs with cwd=svc: relative paths would miss
    targets = [t.resolve() for t in targets]
    out.mkdir(parents=True, exist_ok=True)
    z = zipfile.ZipFile(io.BytesIO(requests.get(takes_url, timeout=300).content))
    names = [x for x in sorted(z.namelist()) if re.search(r"beat_0[1-9]\.", x)][:n]
    for x in names:
        raw = out / Path(x).name
        raw.write_bytes(z.read(x))
        (out / "src").mkdir(exist_ok=True)
        wav = out / "src" / (Path(x).stem + ".wav")
        trim = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.08:detection=rms"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af",
                        f"highpass=f=70,afftdn=nf=-28,{trim},areverse,{trim},areverse",
                        "-ac", "1", "-ar", "44100", str(wav)], check=True)
    runner = Path(__file__).with_name("seedvc_batch.py")
    for tgt in targets:
        t0 = time.time()
        conv = out / f"vc_{tgt.stem}"
        subprocess.run([sys.executable, str(runner), "--svc", str(svc), "--target", str(tgt), "--src-dir",
                        str(out / "src"), "--out-dir", str(conv), "--fp16", "False", "--steps", str(kv.STEPS)], check=True)
        for f in conv.glob("*.wav"):
            f.rename(out / f"{tgt.stem}_{f.stem}.wav")
        print(f"[voicegen] {tgt.stem}: {time.time() - t0:.0f}s", flush=True)
    # one listening file per target: the n lines with a natural 0.45 s pause (room tone, not digital silence)
    import soundfile as sf
    from .seedvc_batch import room_tone
    for tgt in targets:
        parts = sorted(out.glob(f"{tgt.stem}_beat_*.wav"))
        ys, sr = [], 44100
        for p in parts:
            y, sr = sf.read(str(p), dtype="float32")
            ys += [y, room_tone(int(0.45 * sr), sr, seed=len(ys))]
        joined = out / f"{tgt.stem}_joined.wav"
        sf.write(str(joined), np.concatenate(ys), sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(joined), "-c:a", "libmp3lame", "-q:a", "3",
                        str(out / f"sample_{tgt.stem}.mp3")], check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("--board", type=Path, required=True)
    m.add_argument("--out", type=Path, required=True)
    t = sub.add_parser("test")
    t.add_argument("--takes-url", required=True)
    t.add_argument("--targets", type=Path, nargs="+", required=True)
    t.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if a.cmd == "make":
        make(a.board, a.out)
    else:
        test(a.takes_url, a.targets, a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
