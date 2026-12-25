"""Gemini TTS narrator, voice "Charon" (owner 2026-12-22: "use the deep Charon voice everywhere").

Why: the owner found Indic Parler-TTS (kiran_young) "not native". The 2026-12-21 A/B samples (Achird vs Charon,
gemini-2.5-flash-preview-tts, chai-storyteller style prompt) -> he picked Charon (B). It is a prebuilt Google voice,
not a clone of any real person.

Free tier is small (about 3 requests/min and ~10 requests/day PER MODEL), so:
  * the opening is one request, the rest is packed up to PASSAGE_CHARS characters (2026-12-25; it was one per chapter, 6-8 a
    video, so no spare video fitted in a day): ~5 requests per 12-min video, so two videos a day fit,
  * every passage is cached in cache/gemini_tts/ by (model, voice, style, text) -> a re-render costs no quota,
  * one fixed model (MODELS); when it can't finish, cloud_takes holds the board and the next try reuses the cache.
The passage is cut back into beat_NN.wav with the MMS forced aligner (ytauto.align); if alignment fails, at the
pauses nearest the character-proportional boundaries.

    python -m ytauto.gemini_tts sample --board boards/queue/kailasa.json --out voice
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import os
import re
import sys
import time
import wave
import zipfile
from pathlib import Path

import numpy as np

from . import settings

VOICE = os.getenv("GEMINI_TTS_VOICE") or "Charon"
# owner 2026-12-22: "for every video keep same voice as Konark". The public Konark (Vv2Vh7ycSKE) was read start to end by
# this model; the other Gemini models read "Charon" differently, so there is NO second model: no audio = the video waits.
MODELS = [m.strip() for m in (os.getenv("GEMINI_TTS_MODELS") or "gemini-3.8-flash-tts").split(",") if m.strip()]
SR = 24000
PASSAGE_CHARS = int(os.getenv("GEMINI_TTS_PASSAGE_CHARS", "2600"))
MIN_GAP_S = 21.0                     # 3 requests/min on the free tier
CACHE = settings.ROOT / "cache" / "gemini_tts"
# The style the owner approved in the 2026-12-21 sample (B). 2026-12-22 Konark: written as one plain paragraph before
# the text, Gemini READ IT ALOUD at the start of every passage (+25 s of English per chapter; QA b_motion caught it).
# Now in Google's director's-notes layout, the transcript clearly marked, and check_pieces() rejects any passage
# whose lines run far longer than their text.
STYLE = ("Speak ONLY the Telugu lines under TRANSCRIPT. Never read these notes or the headings aloud.\n"
         "### DIRECTOR'S NOTES\n"
         "Voice: a 28-year-old guy from Hyderabad telling his friend an amazing true story over chai.\n"
         "Style: casual, warm, natural everyday spoken Telugu, real thinking pauses, a little smile in the voice, "
         "a curious lowered voice on the twist. Not a news reader, not an announcer, not dramatic.\n"
         "Pronunciation: English words said the way Telugu people say them.\n"
         "Pacing: a short breath-pause at the end of every line.\n"
         "#### TRANSCRIPT")
# owner 2026-12-24: the start should sound humble and warm. Only the first passage gets this extra note.
STYLE_OPENING = STYLE.replace("Pronunciation:", "Opening: this is the start of the story. Speak softly and humbly, close to the listener, "
                              "like sharing something precious with a friend; let the strange fact do the work.\nPronunciation:")
REF_S_PER_CHAR = 0.085               # Charon, measured 2026-12-22 (Konark lines ~5 s for ~60 characters)


class BadAudio(RuntimeError):
    pass


def check_pieces(pieces: list[np.ndarray], texts: list[str]) -> None:
    """Raise BadAudio when a line is far longer than its text (the notes read aloud, a repeat, a long hum)."""
    rates = [len(p) / SR / max(len(t), 1) for p, t in zip(pieces, texts)]
    ref = float(np.median(rates)) if len(rates) >= 3 else REF_S_PER_CHAR
    ref = min(max(ref, 0.05), 0.12)
    for k, (p, t) in enumerate(zip(pieces, texts)):
        want = ref * max(len(t), 1)
        dur = len(p) / SR
        if dur > 2.2 * want + 3.0:
            raise BadAudio(f"line {k + 1} of the passage is {dur:.1f} s for {len(t)} chars (expected ~{want:.1f} s)")


_last_call = 0.0
_dead: set[str] = set()              # models whose daily quota is used up in this run


class QuotaGone(RuntimeError):
    pass


def next_reset(now: float | None = None) -> float:
    """Epoch of the next free-quota reset (midnight Pacific = 13:30 IST in winter, 12:30 in summer) + 10 min."""
    from datetime import datetime, timedelta
    from zoneinfo import ZoneInfo
    tz = ZoneInfo("America/Los_Angeles")
    day = datetime.fromtimestamp(now or time.time(), tz).date() + timedelta(days=1)
    return datetime(day.year, day.month, day.day, 0, 10, tzinfo=tz).timestamp()


def passages(board: dict, packed: bool = True) -> list[list[tuple[str, str]]]:
    """Consecutive lines, <= PASSAGE_CHARS characters: [[(beat_NN, text), ...], ...]. The first chapter stays alone (it has its own
    style note); packed=False also breaks at every other chapter (the layout before 2026-12-25, may still be in the cache)."""
    out: list[list[tuple[str, str]]] = []
    prev = object()
    for i, b in enumerate(board["beats"]):
        text = re.sub(r"\s+", " ", b["narration"]).strip()
        cur = out[-1] if out else None
        if cur is None or (b.get("chapter") != prev and (not packed or len(out) == 1)) or sum(len(t) for _, t in cur) + len(text) > PASSAGE_CHARS:
            out.append([])
        out[-1].append((f"beat_{i:02d}", text))
        prev = b.get("chapter")
    return out


def _key() -> str:
    k = os.getenv("GEMINI_API_KEY", "").strip()
    if not k:
        env = settings.ROOT / ".env"
        m = re.search(r"^GEMINI_API_KEY=(.+)$", env.read_text(encoding="utf-8"), re.M) if env.exists() else None
        k = m.group(1).strip().strip('"') if m else ""
    if not k:
        raise QuotaGone("GEMINI_API_KEY is not set")
    return k


def _call(model: str, text: str, style: str = STYLE) -> np.ndarray:
    import requests
    global _last_call
    wait = MIN_GAP_S - (time.time() - _last_call)
    if wait > 0:
        time.sleep(wait)
    body = {"contents": [{"parts": [{"text": style + "\n" + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    for attempt in range(4):
        _last_call = time.time()
        try:
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                              json=body, headers={"x-goog-api-key": _key()}, timeout=300)
        except requests.RequestException as exc:          # network hiccup on the runner
            print(f"[gemini-tts] {model}: {type(exc).__name__}, retry", flush=True)
            time.sleep(30)
            continue
        if r.status_code == 429:
            msg = r.text
            if "PerDay" in msg or "per day" in msg.lower() or "daily" in msg.lower():
                raise QuotaGone(f"{model}: daily quota used up")
            m = re.search(r'"retryDelay":\s*"(\d+)', msg)
            delay = int(m.group(1)) + 2 if m else 65
            print(f"[gemini-tts] {model}: 429 per-minute, waiting {delay} s", flush=True)
            time.sleep(delay)
            continue
        if r.status_code in (404, 400) and "not found" in r.text.lower():
            raise QuotaGone(f"{model}: not available ({r.status_code})")
        if r.status_code >= 500:
            print(f"[gemini-tts] {model}: {r.status_code}, retry", flush=True)
            time.sleep(20)
            continue
        r.raise_for_status()
        try:
            data = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
        except (KeyError, IndexError) as exc:              # blocked / empty answer: try again once more
            print(f"[gemini-tts] {model}: no audio in the answer ({exc}), retry", flush=True)
            continue
        return np.frombuffer(base64.b64decode(data), dtype="<i2").astype(np.float32) / 32768.0
    raise RuntimeError(f"{model}: no audio after 4 tries")


def _cache_path(model: str, text: str, style: str = STYLE) -> Path:
    h = hashlib.sha1(f"{model}|{VOICE}|{style}|{text}".encode("utf-8")).hexdigest()[:20]
    return CACHE / f"{h}.npy"


def pieces_with(model: str, texts: list[str], style: str = STYLE) -> list[np.ndarray]:
    """One passage from this model only, cut into its lines and checked (cache first; only good audio is cached).
    QuotaGone = switch the whole video to another model."""
    text = "\n".join(texts)
    p = _cache_path(model, text, style)
    if p.exists():
        y = np.load(p)
        try:
            pieces = split(y, texts)
            check_pieces(pieces, texts)
            return pieces
        except BadAudio as exc:
            print(f"[gemini-tts] cached audio rejected ({exc}); asking again", flush=True)
            p.unlink()
    for _ in range(3):
        y = _call(model, text, style)
        pieces = split(y, texts)
        try:
            check_pieces(pieces, texts)
        except BadAudio as exc:
            print(f"[gemini-tts] {model}: {exc}; asking again", flush=True)
            continue
        CACHE.mkdir(parents=True, exist_ok=True)
        np.save(p, y)
        return pieces
    raise QuotaGone(f"{model}: bad audio three times")


def speak(texts: list[str], style: str = STYLE) -> tuple[list[np.ndarray], str]:
    """One passage, cut and checked, from the first model that works (used by sample())."""
    for model in MODELS:
        if model in _dead:
            continue
        try:
            return pieces_with(model, texts, style), model
        except QuotaGone as exc:
            print(f"[gemini-tts] {exc}; next model", flush=True)
            _dead.add(model)
    raise QuotaGone("every Gemini TTS model failed or is out of quota for today")


def _trim(y: np.ndarray, keep_s: float = 0.06, below: float = 40.0) -> np.ndarray:
    h = int(0.01 * SR)
    n = len(y) // h
    if n < 3:
        return y
    db = 20 * np.log10(np.sqrt((y[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    loud = np.where(db > db.max() - below)[0]
    if not len(loud):
        return y
    a = max(0, loud[0] * h - int(keep_s * SR))
    b = min(len(y), (loud[-1] + 1) * h + int(keep_s * SR))
    return y[a:b]


def _cuts_by_align(y: np.ndarray, texts: list[str]) -> list[int] | None:
    import tempfile
    import soundfile as sf
    from . import align
    words, owner = [], []
    for k, t in enumerate(texts):
        for w in t.split():
            words.append(w)
            owner.append(k)
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp, "p.wav")
        sf.write(wav, y, SR)
        spans = align.align(wav, words)
    if not spans:
        return None
    shift = align.SHIFT                 # align() moved times earlier by SHIFT; undo it for the end of a word
    cuts = []
    for k in range(len(texts) - 1):
        last = max(i for i, o in enumerate(owner) if o == k)
        end, start = spans[last][1] + shift, spans[last + 1][0] + shift * 0.5
        cuts.append(int(SR * (end + max(0.0, start - end) / 2)))
    if any(b <= a for a, b in zip([0] + cuts, cuts + [len(y)])):
        return None
    return cuts


def _cuts_by_pause(y: np.ndarray, texts: list[str]) -> list[int]:
    """Sequential: the expected end of each line is re-estimated from what is left, then moved to the longest quiet
    stretch within 1.5 s."""
    h = int(0.01 * SR)
    n = len(y) // h
    db = 20 * np.log10(np.sqrt((y[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    quiet = db < db.max() - 35
    cuts, last = [], 0
    for k in range(len(texts) - 1):
        rest = sum(len(t) for t in texts[k:])
        want = last + int((n - last) * len(texts[k]) / rest)
        lo, hi = max(last + 5, want - 150), min(n - 5, want + 150)
        best, i = None, lo
        while i < hi:
            if quiet[i]:
                j = i
                while j < n and quiet[j]:
                    j += 1
                score = (j - i) - abs((i + j) // 2 - want) / 15
                if j - i >= 5 and (best is None or score > best[0]):
                    best = (score, (i + j) // 2)
                i = j
            else:
                i += 1
        last = best[1] if best else want
        cuts.append(last * h)
    return cuts


def split(y: np.ndarray, texts: list[str]) -> list[np.ndarray]:
    if len(texts) == 1:
        return [_trim(y)]
    cuts = _cuts_by_align(y, texts)
    how = "aligner"
    if cuts is None:
        cuts, how = _cuts_by_pause(y, texts), "pauses"
    pieces = [_trim(y[a:b]) for a, b in zip([0] + cuts, cuts + [len(y)])]
    print(f"[gemini-tts] split {len(texts)} lines by {how}: " + ", ".join(f"{len(p) / SR:.1f}" for p in pieces), flush=True)
    return pieces


def _wav(y: np.ndarray) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    return buf.getvalue()


def layout(board: dict, model: str) -> list[list[tuple[str, str]]]:
    """The packing that needs the fewest new requests: a video begun with the old one may be cheaper to finish that way."""
    def new(ps):
        return sum(not _cache_path(model, "\n".join(t for _, t in p), STYLE if k else STYLE_OPENING).exists() for k, p in enumerate(ps))
    return min((passages(board), passages(board, packed=False)), key=new)


def synthesize_zip(board: dict) -> bytes:
    """beat_NN.wav for every narration line (the same zip the other TTS engines hand to cloud_takes.install).
    ONE model per video (owner 2026-12-22: one voice everywhere): if a model runs out partway, the whole video starts
    again on the next model (its own cache entries are reused)."""
    todo, why = layout(board, MODELS[0]), []
    print(f"[gemini-tts] {sum(len(p) for p in todo)} lines in {len(todo)} passages, voice {VOICE}", flush=True)
    for model in MODELS:
        if model in _dead:
            continue
        try:
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w") as z:
                for k, ps in enumerate(todo):
                    t0 = time.time()
                    texts = [t for _, t in ps]
                    pieces = pieces_with(model, texts, STYLE if k else STYLE_OPENING)
                    for (name, _), piece in zip(ps, pieces):
                        z.writestr(f"{name}.wav", _wav(piece))
                    print(f"[gemini-tts] {ps[0][0]}..{ps[-1][0]} ({model}, {sum(len(x) for x in pieces) / SR:.0f} s audio, "
                          f"{time.time() - t0:.0f} s)", flush=True)
            return buf.getvalue()
        except QuotaGone as exc:
            print(f"[gemini-tts] {exc}", flush=True)
            why.append(str(exc))
            _dead.add(model)
        except Exception as exc:  # noqa: BLE001 - 2026-12-22 Roopkund: model 3 gave no audio 4 times and the video fell
            # back to Kiran without ever trying model 4; any model failure now moves on to the next Charon model
            print(f"[gemini-tts] {type(exc).__name__}: {exc}", flush=True)
            why.append(f"{type(exc).__name__}: {exc}")
            _dead.add(model)
    raise QuotaGone("; ".join(why) or "no Gemini TTS model left")


def sample(board_path: Path, out: Path, n: int = 1) -> None:
    """The board's first n passages, joined with 0.36 s gaps -> out/sample_gemini_<voice>.wav."""
    out.mkdir(parents=True, exist_ok=True)
    gap = np.zeros(int(0.36 * SR), dtype=np.float32)
    parts = []
    for k, ps in enumerate(passages(json.loads(board_path.read_text(encoding="utf-8")))[:n]):
        texts = [t for _, t in ps]
        pieces, _ = speak(texts, STYLE if k else STYLE_OPENING)
        for piece in pieces:
            parts += [piece, gap]
    dst = out / f"sample_gemini_{VOICE}.wav"
    dst.write_bytes(_wav(np.concatenate(parts)))
    print(f"[gemini-tts] wrote {dst}")


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sample", "zip"])
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("voice"))
    ap.add_argument("--n", type=int, default=1)
    a = ap.parse_args()
    if a.cmd == "sample":
        sample(a.board, a.out, a.n)
    else:
        a.out.mkdir(parents=True, exist_ok=True)
        (a.out / "takes.zip").write_bytes(synthesize_zip(json.loads(a.board.read_text(encoding="utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
