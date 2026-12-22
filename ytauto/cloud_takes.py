"""Cloud step: fetch the owner's phone recordings into voice_takes/<topic>/ before the render.

The phone recorder uploads one file per line; the render job is started with a URL to a zip of them
(beat_00.webm/.m4a/.wav ...). Each file goes through human_voice.save_take(), exactly like a take recorded
with the desktop recorder, so the line hashes, durations and the radio-storyteller chain all apply.

    python -m ytauto.cloud_takes --storyboard output/storyboard.json --zip-url "https://.../takes.zip"
    python -m ytauto.cloud_takes --storyboard output/storyboard.json --zip local_takes.zip
    ... --voice-change      # first turn the owner's voice into the assets/vc_target voice (Kaggle GPU)
    python -m ytauto.cloud_takes --storyboard boards/X.json --tts   # no recording: OmniVoice reads the lines (Kaggle GPU)
"""

from __future__ import annotations

import argparse
import os
import io
import json
import re
import sys
import tempfile
import time
import zipfile
from pathlib import Path

import requests

from . import denoise, human_voice, settings


def clean_zip(data: bytes) -> bytes:
    """Denoise + trim every phone take BEFORE the voice change (a cleaner input converts better, and the converted
    audio must not be denoised afterwards)."""
    buf, used = io.BytesIO(), {}
    with zipfile.ZipFile(io.BytesIO(data)) as z, tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(buf, "w") as out:
        for name in sorted(z.namelist()):
            m = re.search(r"(beat_\d+)\.(webm|m4a|mp4|wav|ogg|mp3|aac)$", name, re.I)
            if not m:
                continue
            src, dst = Path(tmp) / Path(name).name, Path(tmp) / f"{m.group(1)}.clean.wav"
            src.write_bytes(z.read(name))
            dn = Path(tmp) / f"{m.group(1)}.dn.wav"
            how = denoise.clean(src, dn)              # DeepFilterNet (afftdn if it fails), then trim
            human_voice.process(dn, dst, denoise=False)
            used[how] = used.get(how, 0) + 1
            out.write(dst, f"{m.group(1)}.wav")
    print(f"[takes] denoised before the voice change: {used}")
    return buf.getvalue()


def install(board: dict, data: bytes, converted: bool = False, tts: bool = False) -> list[int]:
    """Unpack a zip of beat_NN.* files into the topic's takes folder; returns the beat indexes installed."""
    done = []
    with zipfile.ZipFile(io.BytesIO(data)) as z, tempfile.TemporaryDirectory() as tmp:
        for name in sorted(z.namelist()):
            m = re.search(r"beat_(\d+)\.(webm|m4a|mp4|wav|ogg|mp3|aac)$", name, re.I)
            if not m:
                continue
            i = int(m.group(1))
            if i >= len(board["beats"]):
                print(f"[takes] skip {name}: the storyboard has only {len(board['beats'])} lines")
                continue
            src = Path(tmp) / Path(name).name
            src.write_bytes(z.read(name))
            dur = human_voice.save_take(board, i, src, converted=converted, tts=tts)
            done.append(i)
            print(f"[takes] line {i + 1}: {dur:.1f}s")
    return done


VOICE_HELD = 75     # exit code: Charon isn't available now, the board is held (render.yml stops without a failure)


def hold_for_voice(storyboard: Path, exc: Exception) -> int:
    """No other narrator ever stands in for Charon (owner 2026-12-22, after Roopkund came out in the Kiran voice):
    data/pending_clips/<board> makes pending-render.yml try again after the free quota resets, or in an hour."""
    from . import gemini_tts
    daily = "daily quota" in str(exc)
    at = gemini_tts.next_reset() if daily else time.time() + 3600
    hold = settings.ROOT / "data" / "pending_clips" / Path(storyboard).name
    hold.parent.mkdir(parents=True, exist_ok=True)
    rec = {"storyboard": f"boards/{Path(storyboard).name}" if Path(storyboard).is_absolute() else Path(storyboard).as_posix(),
           "since": time.time() - 49 * 3600,            # its clips already passed the clips-first gate: don't wait again
           "not_before": at, "why": f"waiting for the Charon voice: {str(exc)[:200]}"}
    if os.getenv("RERENDER") == "1" or os.getenv("FORCE") == "true":
        rec["rerender"] = True
    hold.write_text(json.dumps(rec) + "\n", encoding="utf-8")
    print(f"::warning::Charon voice not available ({str(exc)[:200]}); the video waits until "
          f"{time.strftime('%d %b %H:%M', time.gmtime(at + 19800))} IST, no other voice is used", flush=True)
    return VOICE_HELD


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--storyboard", type=Path, default=settings.OUTPUT / "storyboard.json")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--zip-url")
    src.add_argument("--zip", type=Path)
    src.add_argument("--tts", action="store_true", help="no takes: AI narration in the target voice (ytauto.kaggle_tts)")
    ap.add_argument("--voice-change", action="store_true",
                    help="convert the takes to the assets/vc_target voice on Kaggle's GPU first (ytauto.kaggle_vc)")
    a = ap.parse_args()
    board = json.loads(a.storyboard.read_text(encoding="utf-8"))
    if a.tts:
        engine = os.getenv("TTS_ENGINE") or "gemini"     # owner 2026-12-22: "use the deep Charon voice everywhere"
        data = None
        if engine == "gemini":
            from . import gemini_tts
            try:
                data = gemini_tts.synthesize_zip(board)
            except Exception as exc:  # noqa: BLE001 - owner 2026-12-22: one voice on every video, never another one
                return hold_for_voice(a.storyboard, exc)
        elif engine == "parler":   # owner 2026-12-17: fully synthetic, none of his voice
            from . import parler_tts
            data = parler_tts.synthesize_zip(board)
        else:
            from . import kaggle_tts
            data = kaggle_tts.synthesize_zip(board)
    elif a.zip_url:
        resp = requests.get(a.zip_url, timeout=300)
        resp.raise_for_status()
        data = resp.content
    else:
        data = a.zip.read_bytes()
    if a.voice_change:
        from . import kaggle_vc
        data = kaggle_vc.convert_zip(clean_zip(data))
    done = install(board, data, converted=a.voice_change or a.tts, tts=a.tts)
    st = human_voice.status(board)
    missing = [i + 1 for i, s in enumerate(st) if s != "ok"]
    print(f"[takes] installed {len(done)} files; {st.count('ok')}/{len(st)} lines ready"
          + (f"; missing/stale lines: {missing}" if missing else ""))
    return 0 if not missing else 3


if __name__ == "__main__":
    sys.exit(main())
