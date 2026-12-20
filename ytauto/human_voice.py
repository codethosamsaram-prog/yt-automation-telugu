"""The narrator's own recorded takes, one per beat (recorded with `python -m ytauto.recorder`).

voice_takes/<topic-slug>/beat_07.wav + meta.json {"7": {"hash": <hash of the narration line>, "dur": 6.1}}
A take is used only while its line is unchanged: edit the line and the old take is "stale" and ignored.

Captions: there are no word timings for a human take (faster-whisper can't do Telugu), so words are
laid out on the *speech* time axis (pauses detected from energy and skipped) by character length.
That keeps every phrase on screen while it's being said, which is what captions need.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

import numpy as np

from . import audio, settings

TAKES = settings.ROOT / "voice_takes"


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "untitled"


def folder(board: dict) -> Path:
    return TAKES / _slug(board["topic"])


def line_hash(narration: str) -> str:
    return hashlib.sha1(re.sub(r"\s+", " ", narration).strip().encode("utf-8")).hexdigest()[:12]


def _meta(board: dict) -> dict:
    p = folder(board) / "meta.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def status(board: dict) -> list[str]:
    """Per beat: 'ok' (take matches the line), 'stale' (the line changed since recording) or 'missing'."""
    meta, out = _meta(board), []
    for i, b in enumerate(board["beats"]):
        m = meta.get(str(i))
        wav = folder(board) / f"beat_{i:02d}.wav"
        if not m or not wav.exists():
            out.append("missing")
        else:
            out.append("ok" if m["hash"] == line_hash(b["narration"]) else "stale")
    return out


def take_for(board: dict, i: int) -> Path | None:
    return folder(board) / f"beat_{i:02d}.wav" if status(board)[i] == "ok" else None


def process(raw: Path, out: Path, denoise: bool = True, pad: float = 0.12) -> float:
    """Browser recording -> clean mono WAV: rumble cut, light denoise, silence trimmed at both ends
    (keeping a short natural tail). Returns the duration in seconds.
    denoise=False for voice-changed takes: they're already clean, and afftdn strips the target voice's airy top
    (measured 2026-11-27: brightness 2317 -> 1236 Hz, the converted voice drifted back toward the owner's)."""
    trim = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.08:detection=rms"
    dn = "afftdn=nf=-28," if denoise else ""
    chain = f"highpass=f=70,{dn}{trim},areverse,{trim},areverse" + (f",apad=pad_dur={pad}" if pad > 0 else "")
    subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", str(raw), "-af", chain,
                    "-ar", str(audio.SR), "-ac", "1", str(out)], check=True)
    return len(audio._read(out)) / audio.SR


def save_take(board: dict, i: int, raw: Path, converted: bool = False, tts: bool = False) -> float:
    """converted=True: the take came out of the voice changer (no denoise here, none in the build chain either).
    tts=True: a synthetic line (ytauto.parler_tts): no padding, and the video joins these lines with a short
    continuous gap instead of a recorded-take breath (owner 2026-12-18: "continuous like famous YouTubers")."""
    d = folder(board)
    d.mkdir(parents=True, exist_ok=True)
    dur = process(raw, d / f"beat_{i:02d}.wav", denoise=not converted, pad=0.0 if tts else 0.12)
    meta = _meta(board)
    meta[str(i)] = {"hash": line_hash(board["beats"][i]["narration"]), "dur": round(dur, 2), "vc": converted or tts, "tts": tts}
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return dur


def _take_meta(take: str | Path) -> dict:
    p = Path(take)
    m = re.search(r"beat_(\d+)", p.stem)
    meta = p.parent / "meta.json"
    if not m or not meta.exists():
        return {}
    return json.loads(meta.read_text(encoding="utf-8")).get(str(int(m.group(1))), {})


def is_tts(take: str | Path) -> bool:
    """True when the take is a synthetic line (meta.json "tts")."""
    return bool(_take_meta(take).get("tts"))


def is_converted(take: str | Path) -> bool:
    """True when voice_takes/<topic>/beat_NN.wav was produced by the voice changer (meta.json "vc")."""
    p = Path(take)
    m = re.search(r"beat_(\d+)", p.stem)
    meta = p.parent / "meta.json"
    if not m or not meta.exists():
        return False
    return bool(json.loads(meta.read_text(encoding="utf-8")).get(str(int(m.group(1))), {}).get("vc"))


def speech_segments(wav: Path, min_pause: float = 0.16) -> list[tuple[float, float]]:
    """Speech regions from 20 ms RMS frames; a pause is >= min_pause below (peak - 30 dB)."""
    x = audio._read(wav)
    hop = int(audio.SR * 0.02)
    n = max(1, len(x) // hop)
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    voiced = db > max(db.max() - 30, -55)
    segs, start, quiet = [], None, 0
    for k, v in enumerate(voiced):
        if v:
            if start is None:
                start = k
            quiet = 0
        elif start is not None:
            quiet += 1
            if quiet * 0.02 >= min_pause:
                segs.append((start * 0.02, (k - quiet + 1) * 0.02))
                start, quiet = None, 0
    if start is not None:
        segs.append((start * 0.02, n * 0.02))
    return segs or [(0.0, len(x) / audio.SR)]


def word_times(tokens: list[str], wav: Path) -> list[tuple[float, float]]:
    """Measured word times by forced alignment (ytauto/align.py, MMS aligner) when it works; otherwise each token
    gets a slice of the speech-only time axis proportional to its length, mapped back to real time."""
    from . import align
    got = align.align(wav, tokens)
    if got:
        return got
    segs = speech_segments(wav)
    total = sum(e - s for s, e in segs)
    weights = [len(re.sub(r"[^\w]", "", t)) + 1 for t in tokens]
    scale = total / max(1, sum(weights))

    def real(t: float) -> float:  # speech-axis time -> wall-clock time
        for s, e in segs:
            if t <= e - s:
                return s + t
            t -= e - s
        return segs[-1][1]

    out, clock = [], 0.0
    for w in weights:
        a, b = clock, clock + w * scale
        out.append((round(real(a), 3), round(real(b - 1e-6), 3)))
        clock = b
    return out
