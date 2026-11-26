"""Narrator reference for zero-shot voice cloning (IndicF5 / F5-TTS).

Only voices you have the right to use: your own recording, or a narrator who agreed. This tool will
not take a reference from someone else's channel; cloning a real person's voice without consent
copies their identity and can make viewers think they made the video.

    # from your own recording (any format; the best 10-15 s are cut and cleaned)
    python -m ytauto.voice_cloner prepare --source my_voice.m4a --transcript "exact words spoken in the clip" \
        --consent "My own voice, recorded 2026-11-25"
    # a video on YOUR channel, from second 42
    python -m ytauto.voice_cloner prepare --source https://youtu.be/<your video> --start 42 --transcript "..." \
        --consent "My channel's narrator (me)"
    python -m ytauto.voice_cloner status

Writes assets/voice_ref/narrator_ref.wav (24 kHz mono, dry), narrator_ref.txt (the exact transcript)
and consent.json. If narrator_ref.wav is missing, the pipeline uses edge-tts.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from . import settings

REF_DIR = settings.ASSETS / "voice_ref"
REF_WAV = REF_DIR / "narrator_ref.wav"
REF_TXT = REF_DIR / "narrator_ref.txt"
CONSENT = REF_DIR / "consent.json"


def available() -> bool:
    return REF_WAV.exists() and REF_TXT.exists() and CONSENT.exists() and REF_TXT.read_text(encoding="utf-8").strip() != ""


def reference() -> tuple[Path, str]:
    return REF_WAV, REF_TXT.read_text(encoding="utf-8").strip()


def _download(url: str, work: Path) -> Path:
    out = work / "ref_source.%(ext)s"
    subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "-f", "bestaudio", "-x", "--audio-format", "wav",
                    "-o", str(out), url], check=True)
    return next(work.glob("ref_source.*"))


def prepare(source: str, transcript: str, consent: str, start: float, duration: float) -> Path:
    if len(consent.strip()) < 10:
        sys.exit("--consent must say whose voice this is and that you may use it (e.g. 'My own voice, recorded today').")
    if not transcript.strip():
        sys.exit("--transcript must be the exact words spoken in the reference clip (IndicF5 needs it).")
    REF_DIR.mkdir(parents=True, exist_ok=True)
    work = settings.WORK / "voice_ref"
    work.mkdir(parents=True, exist_ok=True)
    src = _download(source, work) if source.startswith(("http://", "https://")) else Path(source)
    if not src.exists():
        sys.exit(f"source not found: {src}")
    ff = settings.binary("ffmpeg")
    # dry, clean voice: denoise, band-limit, drop silences, 24 kHz mono, 10-15 s
    subprocess.run([ff, "-loglevel", "error", "-y", "-ss", str(start), "-i", str(src), "-t", str(duration + 6),
                    "-af", "highpass=f=70,lowpass=f=11000,afftdn=nr=18:nf=-40,"
                           "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.35:"
                           "stop_threshold=-45dB,loudnorm=I=-18:TP=-2",
                    "-t", str(duration), "-ar", "24000", "-ac", "1", str(REF_WAV)], check=True)
    secs = float(subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", str(REF_WAV)], capture_output=True, text=True).stdout or 0)
    if secs < 6:
        sys.exit(f"only {secs:.1f}s of speech after cleaning; give a longer or cleaner source")
    REF_TXT.write_text(transcript.strip(), encoding="utf-8")
    CONSENT.write_text(json.dumps({"statement": consent.strip(), "source": source, "start": start,
                                   "seconds": round(secs, 1), "recorded": datetime.now().isoformat(timespec="seconds")},
                                  ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"reference ready: {REF_WAV} ({secs:.1f}s). Listen to it: it must be one voice, no music.")
    return REF_WAV


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--source", required=True)
    p.add_argument("--transcript", required=True)
    p.add_argument("--consent", required=True)
    p.add_argument("--start", type=float, default=0.0)
    p.add_argument("--duration", type=float, default=14.0)
    sub.add_parser("status")
    a = ap.parse_args()
    if a.cmd == "prepare":
        prepare(a.source, a.transcript, a.consent, a.start, min(15.0, max(10.0, a.duration)))
    else:
        print("cloning reference:", "ready" if available() else "not set (edge-tts will narrate)")
        if CONSENT.exists():
            print(CONSENT.read_text(encoding="utf-8"))
