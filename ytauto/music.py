"""Different background music for every video (owner 2026-12-24: "why are you using the same music every time").

The library is assets/music/library.json (tools/musiclib.py: free Creative Commons BY tracks, levelled, kept in the GitHub
release `music-v1`). Every video gets three tracks: a home theme for its kind of story, one for the investigation, one for
the climax. A track used in one of the last KEEP_AWAY videos (logs/history.json, "music") is not used again.
No network or no library = the older generated beds, so music never stops a render.
Each track must be credited: credit() goes into the video's and the Shorts' description.
"""

from __future__ import annotations

import json
import subprocess
import urllib.request
import zlib
from pathlib import Path

from . import runlog, settings

LIB = settings.MUSIC / "library.json"
CACHE = settings.ROOT / "cache" / "music"
URL = "https://github.com/codethosamsaram-prog/yt-automation-telugu/releases/download/music-v1/{}.mp3"
KEEP_AWAY = 5
VOLUME, DUCK = 0.15, 0.45
KIND = {"temple": "sacred", "mahabharata": "sacred", "moral": "sacred", "culture": "sacred", "space": "space", "news": "space"}


def library() -> dict[str, dict]:
    return json.loads(LIB.read_text(encoding="utf-8")) if LIB.exists() else {}


def choose(board: dict, lib: dict | None = None, past: list[dict] | None = None) -> dict[str, str]:
    """{"base", "mystery", "tension"} -> track ids. The one not heard for longest wins; the topic breaks ties."""
    lib = library() if lib is None else lib
    past = runlog.history() if past is None else past
    topic = board.get("topic") or board.get("title") or ""
    heard = [h["music"] for h in past if h.get("music") and h.get("topic") != topic]   # a re-render keeps its own music
    last = {t: k for k, ts in enumerate(heard) for t in ts}
    kind, out = KIND.get(board.get("category") or "", "story"), {}
    if (board.get("music") or "") in lib:                      # the writer named one
        out["base"] = board["music"]
    for role in ("base", "mystery", "tension"):
        if role in out:
            continue
        pool = [t for t, v in lib.items() if role in v["roles"] and t not in out.values()]
        recent = {x for ts in heard[-KEEP_AWAY:] for x in ts}
        mine = [t for t in pool if kind in lib[t]["for"]]
        # this kind of story, not heard lately > another kind, not heard lately > anything
        fresh = [t for t in mine if t not in recent] or [t for t in pool if t not in recent] or mine or pool
        if not fresh:
            return {}
        out[role] = min(fresh, key=lambda t: (last.get(t, -1), zlib.crc32(f"{topic}|{t}".encode())))
    return out


def fetch(track: str) -> Path:
    """The track as the 44.1 kHz mono wav the engine works with."""
    wav = CACHE / f"{track}.wav"
    if wav.exists():
        return wav
    CACHE.mkdir(parents=True, exist_ok=True)
    mp3 = CACHE / f"{track}.mp3"
    for k in range(3):
        try:
            mp3.write_bytes(urllib.request.urlopen(URL.format(track), timeout=60).read())
            break
        except OSError:
            if k == 2:
                raise
    subprocess.run([settings.binary("ffmpeg"), "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le",
                    str(wav)], check=True)
    mp3.unlink()
    return wav


def for_video(board: dict, log) -> dict[str, Path] | None:
    """The three wavs, or None = use the older beds. Sets board["music_credit"] and board["music_ids"]."""
    try:
        ids = choose(board)
        if not ids:
            return None
        files = {r: fetch(t) for r, t in ids.items()}
    except Exception as exc:  # noqa: BLE001 - music never stops a render
        log.event("music", f"library not available ({str(exc)[:160]}): the older beds")
        return None
    board["music_ids"], board["music_credit"] = list(ids.values()), credit(list(ids.values()))
    return files


def credit(ids: list[str], lib: dict | None = None) -> str:
    lib = library() if lib is None else lib
    names = ", ".join(f'"{lib[t]["title"]}"' for t in dict.fromkeys(ids))
    return f"🎵 Music: {names} by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0: https://creativecommons.org/licenses/by/4.0/"
