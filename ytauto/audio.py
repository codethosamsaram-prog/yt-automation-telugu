"""Audio: Telugu TTS normalization, narration (zero-shot cloned voice via IndicF5 / F5-TTS ZeroGPU when a consented
reference exists, else edge-tts with sentence-level prosody), studio vocal master, generated piano beds + SFX.

Numbers, years, decimals and acronyms are rewritten into the spoken Telugu/English phonetics Telugu
YouTubers actually use (1960 -> నైంటీన్ సిక్స్టీ, SR-71 -> ఎస్ ఆర్ సెవెంటీ వన్, Mach 3.2 -> మాక్ త్రీ పాయింట్ టూ)
before synthesis, so edge-tts never reads them digit by digit. Captions keep the script's own
tokens; their timing comes from edge-tts word boundaries (exact) or, optionally, faster-whisper.
"""

from __future__ import annotations

import asyncio
import difflib
import json
import re
import subprocess
import time
import wave
from pathlib import Path
from typing import Any

import numpy as np

from . import settings

SR = 44100
SFX_DIR = settings.ASSETS / "sfx"
SFX_DIR.mkdir(parents=True, exist_ok=True)
A = settings.CFG["audio"]

# ---------- Telugu TTS normalization ----------

_EN = {0: "జీరో", 1: "వన్", 2: "టూ", 3: "త్రీ", 4: "ఫోర్", 5: "ఫైవ్", 6: "సిక్స్", 7: "సెవెన్", 8: "ఎయిట్", 9: "నైన్",
       10: "టెన్", 11: "ఎలెవెన్", 12: "ట్వెల్వ్", 13: "థర్టీన్", 14: "ఫోర్టీన్", 15: "ఫిఫ్టీన్", 16: "సిక్స్టీన్",
       17: "సెవెంటీన్", 18: "ఎయిటీన్", 19: "నైంటీన్", 20: "ట్వంటీ", 30: "థర్టీ", 40: "ఫార్టీ", 50: "ఫిఫ్టీ",
       60: "సిక్స్టీ", 70: "సెవెంటీ", 80: "ఎయిటీ", 90: "నైంటీ"}
HUNDRED, THOUSAND, LAKH, CRORE, POINT = "హండ్రెడ్", "థౌజండ్", "లాఖ్", "క్రోర్", "పాయింట్"
LETTERS = {"A": "ఏ", "B": "బీ", "C": "సీ", "D": "డీ", "E": "ఈ", "F": "ఎఫ్", "G": "జీ", "H": "హెచ్", "I": "ఐ",
           "J": "జే", "K": "కే", "L": "ఎల్", "M": "ఎమ్", "N": "ఎన్", "O": "ఓ", "P": "పీ", "Q": "క్యూ", "R": "ఆర్",
           "S": "ఎస్", "T": "టీ", "U": "యూ", "V": "వీ", "W": "డబ్ల్యూ", "X": "ఎక్స్", "Y": "వై", "Z": "జెడ్"}
# acronyms said as words, and common English words that appear in Latin script
WORDS = {"NASA": "నాసా", "ISRO": "ఇస్రో", "DRDO": "డీ ఆర్ డీ ఓ", "UNESCO": "యునెస్కో", "NATO": "నాటో",
         "MACH": "మాక్", "RADAR": "రాడార్", "LASER": "లేజర్", "SONAR": "సోనార్", "COVID": "కోవిడ్",
         "KM": "కిలోమీటర్లు", "VS": "వర్సెస్", "KG": "కిలోలు", "FT": "అడుగులు", "MPH": "మైల్స్ పర్ అవర్", "KMPH": "కిలోమీటర్స్ పర్ అవర్"}


def _under_100(n: int) -> str:
    if n < 20 or n % 10 == 0:
        return _EN[n]
    return f"{_EN[n - n % 10]} {_EN[n % 10]}"


def number_words(n: int) -> str:
    """Indian grouping, English words in Telugu script: 85000 -> ఎయిటీ ఫైవ్ థౌజండ్."""
    if n < 100:
        return _under_100(n)
    parts = []
    for size, name in ((10_000_000, CRORE), (100_000, LAKH), (1000, THOUSAND), (100, HUNDRED)):
        if n >= size:
            parts.append(f"{number_words(n // size)} {name}")
            n %= size
    if n:
        parts.append(_under_100(n))
    return " ".join(parts)


def year_words(y: int) -> str:
    """1960 -> నైంటీన్ సిక్స్టీ, 1905 -> నైంటీన్ ఓ ఫైవ్, 2005 -> టూ థౌజండ్ ఫైవ్, 2026 -> ట్వంటీ ట్వంటీ సిక్స్."""
    hi, lo = divmod(y, 100)
    if 2000 <= y <= 2009:
        return f"{_EN[2]} {THOUSAND}" + (f" {_EN[lo]}" if lo else "")
    if lo == 0:
        return f"{_under_100(hi)} {HUNDRED}"
    if lo < 10:
        return f"{_under_100(hi)} ఓ {_EN[lo]}"
    return f"{_under_100(hi)} {_under_100(lo)}"


def _num(text: str, year_ok: bool) -> str:
    raw = text.replace(",", "")
    if "." in raw:
        whole, frac = raw.split(".", 1)
        return f"{number_words(int(whole or 0))} {POINT} " + " ".join(_EN[int(d)] for d in frac)
    n = int(raw)
    if year_ok and "," not in text and len(raw) == 4 and 1100 <= n <= 2099:
        return year_words(n)
    if len(raw) > 9:  # phone-number-like: digit by digit is right
        return " ".join(_EN[int(d)] for d in raw)
    return number_words(n)


def _acronym(word: str) -> str:
    up = word.upper()
    if up in WORDS:
        return WORDS[up]
    if word.isupper() and len(word) >= 2 or len(word) == 1 and word.isupper():
        return " ".join(LETTERS[c] for c in word)
    return word  # ordinary English word: leave it to the voice


def normalize(text: str) -> str:
    """Rewrite digits / years / decimals / Latin acronyms into spoken Telugu phonetics."""
    text = re.sub(r"₹\s*([\d,]+(?:\.\d+)?)", r"\1 రూపాయలు", text)
    text = text.replace("%", " పర్సెంట్").replace("&", " అండ్ ")
    # letters glued to digits (SR-71, U-2, F16): split into tokens first
    text = re.sub(r"(?<=[A-Za-z])-(?=\d)", " ", text)
    text = re.sub(r"(?<=[A-Za-z])(?=\d)", " ", text)
    text = re.sub(r"[A-Za-z]+", lambda m: _acronym(m.group(0)), text)

    def num(m: re.Match) -> str:
        if m.group(0) == "1" and re.match(r"\s+[\u0C00-\u0C7F]", m.string[m.end():]):
            return "ఒక"  # "1 గంట" is said "ఒక గంట"
        spoken = _num(m.group(0), year_ok=True)
        # a Telugu suffix glued to the number (1999లో) stays glued, with a ZWNJ so the letters don't fuse
        nxt = m.string[m.end():m.end() + 1]
        return spoken + "\u200c" if re.match(r"[\u0C00-\u0C7F]", nxt) else spoken
    text = re.sub(r"\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+(?:\.\d+)?", num, text)
    return re.sub(r"\s+", " ", text).strip()


def normalize_tokens(tokens: list[str]) -> list[str]:
    """Per-token normalize (captions keep the original tokens) with the context rules that need a neighbour."""
    out = []
    for i, t in enumerate(tokens):
        nxt = tokens[i + 1] if i + 1 < len(tokens) else ""
        if t == "1" and re.match("[ఀ-౿]", nxt):
            out.append("ఒక")  # "1 గంట" is said "ఒక గంట"
        else:
            out.append(normalize(t) or t)
    return out


def normalize_telugu_tts(text: str) -> str:
    """normalize() plus a hard guarantee: no ASCII digit and no Latin acronym ever reaches a TTS engine."""
    out = normalize(text)
    out = re.sub(r"\d", lambda m: _EN[int(m.group(0))] + " ", out)
    out = re.sub(r"\b[A-Z]{2,}\b", lambda m: " ".join(LETTERS[c] for c in m.group(0)), out)
    return re.sub(r"\s+", " ", out).strip()


# ---------- TTS engines ----------

def ffprobe_duration(path: Path) -> float:
    res = subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(path)], capture_output=True, text=True, check=True)
    return float(res.stdout.strip())


async def _edge(text: str, voice: str, rate: str, pitch: str, out: Path) -> list[dict[str, Any]]:
    import edge_tts

    comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    words = []
    with out.open("wb") as fh:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                fh.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append({"w": chunk["text"], "t": chunk["offset"] / 1e7, "e": (chunk["offset"] + chunk["duration"]) / 1e7})
    if out.stat().st_size < 1000:
        raise RuntimeError("edge-tts returned no audio")
    return words


def speak(text: str, out: Path, pitch: str = "+0Hz") -> list[dict[str, Any]]:
    voice = settings.CFG["voice"] if settings.LANG != "en" else settings.CFG.get("voice_en", "en-IN-PrabhatNeural")
    for attempt in range(4):
        try:
            return asyncio.run(asyncio.wait_for(_edge(text, voice, settings.CFG.get("voice_rate", "+5%"), pitch, out), 90))
        except Exception:  # noqa: BLE001 - edge's websocket drops now and then
            if attempt == 3:
                raise
            time.sleep(3 * 2 ** attempt)
    return []


def _sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?…])\s+", text) if s.strip()]


def _pitch(sentence: str, reveal: bool, after_pause: bool) -> str:
    """Prosody routing: lift curiosity questions, drop dramatic reveals."""
    if sentence.rstrip().endswith("?"):
        return A.get("question_pitch", "+2Hz")
    if reveal or after_pause:
        return A.get("reveal_pitch", "-3Hz")
    return "+0Hz"


def edge_beat(spoken: str, reveal: bool, out_wav: Path, work: Path, tag: str) -> list[dict[str, Any]]:
    """One beat as per-sentence edge-tts takes (each with its own pitch), joined; word times stay exact."""
    pcm, words, clock = [], [], 0.0
    prev = ""
    for k, sent in enumerate(_sentences(spoken)):
        mp3 = work / f"{tag}_s{k}.mp3"
        got = speak(sent, mp3, _pitch(sent, reveal, prev.rstrip().endswith("…") or prev.rstrip().endswith("...")))
        wav = work / f"{tag}_s{k}.wav"
        cut = _trim(mp3, wav, keep_tail=0.06)
        data = _read(wav)
        words += [{**w, "t": clock + max(0.0, w["t"] - cut), "e": clock + max(0.0, w["e"] - cut)} for w in got]
        pcm.append(data)
        clock += len(data) / SR
        prev = sent
    _write_wav(out_wav, np.concatenate(pcm))
    return words


class CloneUnavailable(RuntimeError):
    pass


def _clone_once(space: str, text: str, ref: Path, ref_text: str) -> str:
    from gradio_client import Client, handle_file

    client = Client(space, token=settings.HF_TOKEN or None, verbose=False)
    if "IndicF5" in space:
        job = client.submit(text=text, ref_audio=handle_file(str(ref)), ref_text=ref_text, api_name="/synthesize_speech")
    else:  # F5-TTS family
        job = client.submit(ref_audio=handle_file(str(ref)), ref_text=ref_text, gen_text=text, remove_silence=True,
                            api_name="/predict")
    result = job.result(timeout=A.get("clone_timeout_seconds", 120))
    m = re.search(r'([^"\']+\.(?:wav|mp3|flac))', json.dumps(result, default=str))
    if not m or not Path(m.group(1)).exists():
        raise RuntimeError(f"no audio in {str(result)[:120]}")
    return m.group(1)


def clone_beat(spoken: str, out_wav: Path, spaces: list[str]) -> str:
    from . import voice_cloner

    ref, ref_text = voice_cloner.reference()
    errors = []
    for space in spaces:
        for attempt in range(2):
            try:
                src = _clone_once(space, spoken, ref, ref_text)
                subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", src, "-ar", str(SR), "-ac", "1",
                                str(out_wav)], check=True)
                return space
            except Exception as exc:  # noqa: BLE001 - busy / quota / down: retry once, then the next Space
                errors.append(f"{space}: {type(exc).__name__} {str(exc)[:80]}")
                if "ZeroGPU" in str(exc) and "limit" in str(exc):
                    raise CloneUnavailable("HF ZeroGPU daily quota used up (it is shared by every Space)") from exc
                time.sleep(4 * (attempt + 1))
    raise CloneUnavailable("; ".join(errors[-3:]))


def _warp(words: list[dict[str, Any]], src_dur: float, dst_dur: float) -> list[dict[str, Any]]:
    """Cloned audio has no word timestamps: stretch the edge-tts timing template onto it."""
    k = dst_dur / max(src_dur, 1e-3)
    return [{**w, "t": w["t"] * k, "e": w["e"] * k} for w in words]


# ---------- narration ----------

def _key(w: str) -> str:
    return re.sub(r"[\W_]", "", w.lower())


def token_times(tokens: list[str], spoken: list[str], heard: list[dict[str, Any]], dur: float) -> list[tuple[float, float]]:
    """Time each ORIGINAL script token from the boundaries of its spoken expansion."""
    flat = [(i, w) for i, s in enumerate(spoken) for w in s.split()]
    a, b = [_key(w) for _, w in flat], [_key(h["w"]) for h in heard]
    times: list[tuple[float, float] | None] = [None] * len(flat)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (heard[blk.b + k]["t"], heard[blk.b + k]["e"])
    i = 0
    while i < len(times):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(times) and times[j] is None:
            j += 1
        left = times[i - 1][1] if i > 0 else 0.0
        right = times[j][0] if j < len(times) else dur
        step = max(0.04, (right - left) / (j - i))
        for k in range(i, j):
            times[k] = (left + step * (k - i), left + step * (k - i + 1))
        i = j
    out = []
    for ti in range(len(tokens)):
        span = [times[k] for k, (i2, _) in enumerate(flat) if i2 == ti]
        out.append((min(s[0] for s in span), max(s[1] for s in span)) if span else (out[-1][1] if out else 0.0,) * 2)
    return out


def _read(wav: Path) -> np.ndarray:
    with wave.open(str(wav)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768


def _trim(src: Path, dst: Path, keep_tail: float = 0.05) -> float:
    """silenceremove at both ends; returns how much was cut from the start (to shift word times)."""
    ff = settings.binary("ffmpeg")
    head = dst.with_suffix(".head.wav")
    subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(src), "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03", "-ar", str(SR), "-ac", "1",
                    str(head)], check=True)
    cut = max(0.0, ffprobe_duration(src) - ffprobe_duration(head))
    subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(head), "-af",
                    f"areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence={keep_tail},areverse",
                    "-ar", str(SR), "-ac", "1", str(dst)], check=True)
    head.unlink(missing_ok=True)
    return cut


def _takes(board: dict[str, Any], work: Path, log, clone: bool) -> list[tuple[np.ndarray, list[dict], str]]:
    """(audio, word times, engine) per beat. Cloning is all-or-nothing: one narrator for the whole video."""
    spaces = A.get("clone_spaces", ["ai4bharat/IndicF5", "mrfakename/E2-F5-TTS"])
    takes = []
    for i, beat in enumerate(board["beats"]):
        tmpl = work / f"beat{i:03d}_edge.wav"
        words = edge_beat(beat["spoken"], beat.get("reveal", False), tmpl, work, f"b{i:03d}")
        if not clone:
            takes.append((_read(tmpl), words, "edge-tts"))
            continue
        raw = work / f"beat{i:03d}_clone_raw.wav"
        engine = clone_beat(beat["spoken"], raw, spaces)  # CloneUnavailable propagates
        wav = work / f"beat{i:03d}_clone.wav"
        _trim(raw, wav)
        data = _read(wav)
        takes.append((data, _warp(words, len(_read(tmpl)) / SR, len(data) / SR), engine))
    return takes


def narrate(board: dict[str, Any], work: Path, log) -> dict[str, Any]:
    """voice.wav + captions.json; adds start/end to every beat. Captions show the script's tokens."""
    from . import voice_cloner

    beat_gap, chapter_gap = A.get("beat_pause", 0.2), A.get("chapter_pause", 0.55)
    beats = board["beats"]
    for beat in beats:
        tokens = beat["narration"].split()
        beat["spoken_tokens"] = [normalize_telugu_tts(t) if t != "ఒక" else t for t in normalize_tokens(tokens)]
        beat["spoken"] = " ".join(beat["spoken_tokens"])
    takes = None
    # cloning costs ~20 s of shared ZeroGPU per beat: opt-in, so the free quota stays for the Wan hero clips
    if settings.env("USE_VOICE_CLONE").lower() in ("1", "true", "yes") and voice_cloner.available():
        try:
            takes = _takes(board, work, log, clone=True)
        except CloneUnavailable as exc:
            log.event("voice", f"voice cloning unavailable ({exc}); narrating the whole video with edge-tts instead")
    if takes is None:
        takes = _takes(board, work, log, clone=False)
    engines = sorted({t[2] for t in takes})
    pcm, captions, clock = [], [], 0.0
    for i, (beat, (data, words, _)) in enumerate(zip(beats, takes)):
        dur = len(data) / SR
        gap = 0.0 if i == len(beats) - 1 else (chapter_gap if beats[i + 1]["chapter"] != beat["chapter"] else beat_gap)
        beat["start"], beat["end"] = round(clock, 3), round(clock + dur + gap, 3)
        tokens = beat["narration"].split()
        for tok, (t, e) in zip(tokens, token_times(tokens, beat["spoken_tokens"], words, dur)):
            captions.append({"w": tok, "t": round(clock + t, 3), "e": round(clock + min(e, dur), 3), "beat": i})
        pcm += [data, np.zeros(int(round(gap * SR)), np.float32)]
        clock += dur + gap
    raw = work / "voice_raw.wav"
    _write_wav(raw, np.concatenate(pcm))
    voice = work / "voice.wav"
    subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", str(raw), "-af", A["voice_master"],
                    "-ar", str(SR), str(voice)], check=True)
    total = ffprobe_duration(voice)
    beats[-1]["end"] = round(total, 3)
    board["voice_engines"] = engines
    (work / "captions.json").write_text(json.dumps(captions, ensure_ascii=False), encoding="utf-8")
    log.event("voice", f"{len(beats)} beats via {engines}, {total:.1f}s, {len(captions)} caption words "
                       f"(pauses {beat_gap}s / chapter {chapter_gap}s)")
    return {"wav": voice, "duration": total, "captions": captions}


# ---------- generated music + SFX (royalty-free because they're synthesized here) ----------

def _write_wav(path: Path, sig: np.ndarray) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(sig, -1, 1) * 32767).astype("<i2").tobytes())


def _lowpass(x: np.ndarray, k: int) -> np.ndarray:
    return np.convolve(x, np.ones(k) / k, mode="same")


def _reverb(x: np.ndarray, seconds: float = 2.2, wet: float = 0.35, seed: int = 1) -> np.ndarray:
    n = int(seconds * SR)
    ir = np.random.default_rng(seed).normal(0, 1, n) * np.exp(-np.arange(n) / (0.35 * SR))
    ir = _lowpass(ir, 6)
    ir /= np.abs(ir).sum() ** 0.5 * 12
    y = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n))[: len(x)]
    return x * (1 - wet) + y * wet / (np.abs(y).max() + 1e-9) * np.abs(x).max()


def _piano(freq: float, seconds: float, vel: float) -> np.ndarray:
    """Soft felt-piano note: inharmonic partials, fast hammer attack, two-stage decay."""
    t = np.arange(int(seconds * SR)) / SR
    note = np.zeros_like(t)
    for h, amp in ((1, 1.0), (2, 0.45), (3, 0.2), (4, 0.1), (5, 0.05)):
        f = freq * h * (1 + 0.0004 * h * h)
        note += amp * np.sin(2 * np.pi * f * t) * np.exp(-t * (1.2 + 0.9 * h))
    env = np.minimum(1, t / 0.006) * (0.6 * np.exp(-t / 0.35) + 0.4 * np.exp(-t / 2.4))
    return _lowpass(note * env * vel, 3)


def _pad(freqs: list[float], seconds: float) -> np.ndarray:
    t = np.arange(int(seconds * SR)) / SR
    sig = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.2 * t) * 0.3) for f in freqs)
    swell = np.sin(np.pi * np.clip(t / seconds, 0, 1)) ** 1.5
    return sig * swell / len(freqs)


def _hz(note: int) -> float:
    return 440.0 * 2 ** ((note - 69) / 12)


def piano_track(path: Path, chords: list[list[int]], bar: float, pattern: list[int], seed: int, seconds: float = 96) -> Path:
    """Arpeggiated felt piano over a soft pad, with reverb; loops seamlessly."""
    rng = np.random.default_rng(seed)
    n = int(seconds * SR)
    out = np.zeros(n + SR * 5)
    step = bar / len(pattern)
    t = 0.0
    k = 0
    while t < seconds:
        chord = chords[k % len(chords)]
        pad = _pad([_hz(m - 12) for m in chord[:3]], bar + 1.5) * 0.18
        s = int(t * SR)
        out[s:s + len(pad)] += pad
        for j, idx in enumerate(pattern):
            note = chord[idx % len(chord)] + (12 if idx >= len(chord) else 0)
            vel = 0.32 + 0.12 * rng.random() - (0.08 if j % 2 else 0)
            p = _piano(_hz(note), 3.5, vel)
            s = int((t + j * step + rng.normal(0, 0.008)) * SR)
            out[max(0, s):max(0, s) + len(p)] += p[: len(out) - max(0, s)]
        bass = _piano(_hz(chord[0] - 24), 4.0, 0.35)
        s = int(t * SR)
        out[s:s + len(bass)] += bass
        t += bar
        k += 1
    out = _reverb(out, wet=0.4, seed=seed)
    tail = SR * 4
    ramp = np.linspace(0, 1, tail)
    out[:tail] = out[:tail] * ramp + out[n:n + tail] * (1 - ramp)
    out = out[:n]
    _write_wav(path, out / np.abs(out).max() * 0.85)
    return path


def soft_whoosh(path: Path) -> Path:
    """Airy band-passed sweep (~300 Hz -> 4 kHz -> 300 Hz), no top-end hiss: QA's spectrogram caught the old
    broadband version smearing noise up to 19 kHz."""
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    noise = np.random.default_rng(3).normal(0, 1, n)
    env = np.sin(np.pi * np.clip(t / 0.6, 0, 1)) ** 3
    sweep = np.sin(np.pi * t / 0.6)  # 0 -> 1 -> 0: how bright the band is
    dark, bright = _lowpass(noise, 70), _lowpass(noise, 6) - _lowpass(noise, 70)
    sig = (dark * (1 - sweep) * 3 + bright * sweep * 1.2) * env
    sig = _band(_reverb(sig / np.abs(sig).max(), 1.0, 0.25, 4), 150, 5000)
    _write_wav(path, sig / np.abs(sig).max() * 0.5)
    return path


def _band(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    """Zero-phase FFT band-pass with smooth (raised-cosine, one octave) skirts."""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    g[f < lo / 2] = 0
    up = (f >= lo / 2) & (f < lo)
    g[up] = 0.5 - 0.5 * np.cos(np.pi * (f[up] - lo / 2) / (lo / 2))
    down = (f > hi) & (f < hi * 2)
    g[down] = 0.5 + 0.5 * np.cos(np.pi * (f[down] - hi) / hi)
    g[f >= hi * 2] = 0
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def bass_swell(path: Path) -> Path:
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / 2.2, 0, 1)) ** 2
    sig = (np.sin(2 * np.pi * 46 * t) + 0.4 * np.sin(2 * np.pi * 69 * t)) * env
    _write_wav(path, sig * 0.75)
    return path


# ---------- devotional bed: bansuri over tanpura (our own composition, Content-ID safe) ----------

def _tanpura(sa: float, seconds: float, seed: int) -> np.ndarray:
    """Pa-Sa'-Sa'-Sa pluck cycle with a buzzing (jawari) bright tail, the drone under every raga."""
    rng = np.random.default_rng(seed)
    out = np.zeros(int((seconds + 6) * SR))
    t_note = np.arange(int(5.5 * SR)) / SR
    cycle = [sa * 1.5 / 2, sa, sa, sa / 2]  # Pa (lower), Sa', Sa', Sa (lower)
    t, k = 0.0, 0
    while t < seconds:
        f = cycle[k % 4]
        note = np.zeros_like(t_note)
        for h in range(1, 14):  # many harmonics, the higher ones bloom late = the jawari shimmer
            bloom = np.minimum(1, t_note / (0.15 + 0.05 * h))
            note += (1 / h ** 0.9) * bloom * np.sin(2 * np.pi * f * h * (1 + 0.0002 * h) * t_note + rng.random() * 6)
        note *= np.minimum(1, t_note / 0.01) * np.exp(-t_note / 2.6)
        s = int(t * SR)
        out[s:s + len(note)] += note * (0.9 + 0.1 * rng.random())
        t += 1.05
        k += 1
    return out


def _bansuri(phrase: list[tuple[float, float]], sa: float, rng) -> np.ndarray:
    """One breath of bansuri: (semitones above Sa, beats) notes joined by meend glides, breathy tone, late vibrato."""
    beat = 0.62
    total = sum(d for _, d in phrase) * beat
    n = int((total + 0.6) * SR)
    t = np.arange(n) / SR
    target = np.zeros(n)
    pos = 0
    for semi, d in phrase:
        m = int(d * beat * SR)
        target[pos:pos + m] = sa * 2 ** (semi / 12)
        pos += m
    target[pos:] = target[pos - 1] if pos else sa
    glide = int(0.07 * SR)  # meend: smooth slide between notes
    f = np.convolve(np.pad(target, glide, mode="edge"), np.ones(glide) / glide, mode="same")[glide:-glide]
    vib_depth = np.zeros(n)  # vibrato grows inside each long note
    pos = 0
    for _, d in phrase:
        m = int(d * beat * SR)
        if d >= 1.5:
            ramp = np.clip((np.arange(m) / SR - 0.35) / 0.5, 0, 1)
            vib_depth[pos:pos + m] = ramp * 0.006
        pos += m
    f = f * (1 + vib_depth * np.sin(2 * np.pi * 5.2 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.07 * np.sin(3 * ph)
    breath = _band(rng.normal(0, 1, n), 600, 4500) * 0.12  # air through the bamboo
    env = np.minimum(1, t / 0.12) * np.clip((total + 0.5 - t) / 0.45, 0, 1)
    return _lowpass((tone + breath * (0.5 + 0.5 * np.abs(np.sin(ph / 2)))) * env, 2)


def _bell(freq: float, seconds: float = 4.0) -> np.ndarray:
    t = np.arange(int(seconds * SR)) / SR
    sig = sum(a * np.sin(2 * np.pi * freq * r * t) * np.exp(-t * dcy)
              for r, a, dcy in ((1, 1, 0.9), (2.76, 0.5, 1.6), (5.4, 0.25, 2.6), (8.9, 0.12, 4)))
    return sig * np.minimum(1, t / 0.002)


def krishna_flute(path: Path, seconds: float = 120, seed: int = 8) -> Path:
    """Devotional bed for temple / Hindu stories: raga Bhupali (S R G P D) on bansuri over tanpura, soft temple bells."""
    rng = np.random.default_rng(seed)
    sa = _hz(62)  # D4: a medium bansuri
    S, R, G, P, D, S2 = 0, 2, 4, 7, 9, 12
    phrases = [  # (swara, beats); calm aalap-like phrases, each one breath long
        [(G, 1), (R, 0.5), (S, 2.5)], [(S, 0.5), (R, 0.5), (G, 1), (P, 2), (G, 1.5)],
        [(D, 1), (P, 0.5), (G, 1), (R, 0.5), (G, 2.5)], [(P, 1), (D, 1), (S2, 2.5), (D, 1), (P, 2)],
        [(G, 0.5), (P, 0.5), (D, 1), (P, 1), (G, 1), (R, 1), (S, 3)], [(S2, 1.5), (D, 0.5), (P, 1), (G, 3)],
        [(R, 0.5), (G, 0.5), (P, 1), (G, 0.5), (R, 0.5), (S, 1), (D - 12, 1), (S, 3)],
    ]
    n = int(seconds * SR)
    out = np.zeros(n + SR * 8)
    drone = _tanpura(sa / 2, seconds, seed)[: len(out)]
    out[: len(drone)] += drone * 0.11
    t, k = 2.0, 0
    while t < seconds - 6:
        ph = phrases[(k * 3 + int(rng.integers(0, 2))) % len(phrases)]
        sig = _bansuri(ph, sa, rng)
        s = int(t * SR)
        out[s:s + len(sig)] += sig[: len(out) - s] * 0.42
        t += len(sig) / SR + 1.4 + rng.random() * 1.2  # breathe between phrases
        k += 1
    for bt in np.arange(5.0, seconds - 4, 16.0):  # an occasional distant temple bell
        b = _bell(sa * 4 * 1.5) * 0.06
        s = int(bt * SR)
        out[s:s + len(b)] += b[: len(out) - s]
    out = _band(_reverb(out, seconds=3.0, wet=0.45, seed=seed), 90, 9000)  # leave the voice's low end to the voice
    tail = SR * 4
    ramp = np.linspace(0, 1, tail)
    out[:tail] = out[:tail] * ramp + out[n:n + tail] * (1 - ramp)
    out = out[:n]
    _write_wav(path, out / np.abs(out).max() * 0.85)
    return path


MOODS = {  # storyboard "music" -> (track, musicVolume in pauses, duck multiplier under the voice)
    "krishna_flute": ("krishna_flute", 0.19, 0.5),  # swells in the pauses, steps back under the voice (0.24 sat too close to the human voice)
    "pleasant_storytelling": ("pleasant_storytelling", 0.14, 0.45),
    "warm_mystery_piano": ("warm_mystery_piano", 0.14, 0.45),
}
DEVOTIONAL = re.compile(r"temple|krishna|shiva|vishnu|rama|ramayan|mahabharat|hanuman|ganesh|devi|durga|bhagavad|"
                        r"purana|veda|kedarnath|tirupati|balaji|konark|hindu|mythology|yuga|ఆలయం|దేవాలయం|కృష్ణ|శివ", re.I)


def music_mood(board: dict) -> str:
    """'auto' picks the flute for temple / Hindu stories, otherwise the day's piano bed."""
    m = board.get("music") or "auto"
    if m != "auto":
        return m
    text = " ".join([board.get("topic", ""), board.get("title", ""), " ".join(board.get("tags", []))])
    return "krishna_flute" if DEVOTIONAL.search(text) else pick_music().stem


def ensure_assets() -> dict[str, Path]:
    m = settings.MUSIC
    gen = {
        # C major / A minor, calm and curious (LifeOrama-style storytelling bed)
        "pleasant_storytelling": lambda p: piano_track(p, [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 67]],
                                                       3.6, [0, 2, 1, 3, 2, 4], seed=21),
        # D minor with a suspended colour: intrigue without menace
        "warm_mystery_piano": lambda p: piano_track(p, [[62, 65, 69, 72], [58, 62, 65, 69], [60, 64, 67, 70], [57, 62, 64, 69]],
                                                    4.2, [0, 1, 2, 4, 2, 1], seed=33),
        "krishna_flute": krishna_flute,
    }
    out = {}
    for name, fn in gen.items():
        p = m / f"{name}.wav"
        if not p.exists():
            fn(p)
        out[name] = p
    for name, fn in (("soft_whoosh", soft_whoosh), ("bass_swell", bass_swell)):
        p = SFX_DIR / f"{name}.wav"
        if not p.exists():
            fn(p)
        out[name] = p
    return out


def pick_music() -> Path:
    assets = ensure_assets()
    names = A.get("music_tracks", ["pleasant_storytelling", "warm_mystery_piano"])
    pool = [settings.MUSIC / f"{n}.wav" if (settings.MUSIC / f"{n}.wav").exists() else settings.MUSIC / n for n in names]
    pool = [p for p in pool if p.exists()] or [assets["pleasant_storytelling"]]
    return pool[int(settings.today()) % len(pool)]


def sfx_track(board: dict[str, Any], total: float, work: Path) -> Path:
    """Soft whoosh + bass swell into each chapter card, a swell under reveals, a light whoosh on callouts."""
    assets = ensure_assets()
    clips = {k: _read(assets[k]) for k in ("soft_whoosh", "bass_swell")}
    track = np.zeros(int((total + 3) * SR), np.float32)
    cues = []

    def put(name: str, at: float, gain: float) -> None:
        s = max(0, int(at * SR))
        clip = clips[name][: len(track) - s] * gain
        track[s:s + len(clip)] += clip
        cues.append((round(at, 2), name))

    beats = board["beats"]
    for i, b in enumerate(beats):
        if i and b["chapter"] != beats[i - 1]["chapter"]:
            card = b["start"] - A.get("chapter_pause", 0.55)
            put("soft_whoosh", card - 0.45, 0.6)
            put("bass_swell", card - 0.9, 0.7)
        elif b.get("reveal"):
            put("bass_swell", b["start"] - 0.6, 0.5)
        if b.get("callout"):
            put("soft_whoosh", b["start"] - 0.2, 0.28)
    out = work / "sfx.wav"
    _write_wav(out, track[: int(total * SR)])
    board["sfx_cues"] = cues
    return out
