"""Subtitle tracks + translated titles on every upload (owner 2026-12-16: "do all of them").

Nothing is burned into the picture (config captions.burn_in stays false). Instead YouTube gets:
  * a Telugu subtitle track (te) timed from the render's own word timings (motion.props.json scene words),
  * English (en) and Hindi (hi) subtitle tracks translated by IndicTrans2 (ytauto.translate), one cue per spoken line,
  * localized title + description: hi only (IndicTrans2). NEVER en (found 2026-12-23): most Telugu viewers keep the phone
    in English, so an "en" title replaced our Telugu hook with "Chandrayaan-3 Untold Story" for them, and its description
    missed the watch-next + website links. Without it they get the full "<Telugu hook> | <English>" title.
Search indexes the caption text. Every step is optional: a failure is logged and never touches the upload itself.

    python -m ytauto.captions srt output/motion.props.json te   # print the Telugu SRT (no upload)
"""

from __future__ import annotations

import io
import re
import sys
from pathlib import Path

PUNCT = re.compile(r"[.?!…,।]+$")
MAX_WORDS, MAX_SECS = 7, 3.2


def _starts(props: dict) -> list[float]:
    from .motion_engine import _scene_starts
    return [f / props["fps"] for f in _scene_starts(props)]


def lines(props: dict) -> list[dict]:
    """One entry per spoken scene: {"t", "e", "words": [{"w","t","e"} absolute seconds], "text"}."""
    out = []
    for t0, s in zip(_starts(props), props["scenes"]):
        ws = [{"w": w["w"], "t": t0 + w["t"], "e": t0 + w["e"]} for w in s.get("words") or [] if w["w"].strip()]
        if ws:
            out.append({"t": ws[0]["t"], "e": ws[-1]["e"], "words": ws, "text": " ".join(w["w"] for w in ws)})
    return out


def telugu_cues(spoken: list[dict]) -> list[tuple[float, float, str]]:
    cues = []
    for ln in spoken:
        cur: list[dict] = []
        for w in ln["words"]:
            cur.append(w)
            dur = cur[-1]["e"] - cur[0]["t"]
            if len(cur) >= MAX_WORDS or dur >= MAX_SECS or (PUNCT.search(w["w"]) and len(cur) >= 3):
                cues.append((cur[0]["t"], cur[-1]["e"], " ".join(x["w"] for x in cur)))
                cur = []
        if cur:
            cues.append((cur[0]["t"], cur[-1]["e"], " ".join(x["w"] for x in cur)))
    return cues


def translated_cues(spoken: list[dict], texts: list[str]) -> list[tuple[float, float, str]]:
    """A translated line spans its spoken line; long ones are split in two by word share."""
    cues = []
    for ln, tr in zip(spoken, texts):
        words = tr.split()
        if not words:
            continue
        if len(words) <= 12:
            cues.append((ln["t"], ln["e"], tr))
            continue
        half = len(words) // 2
        mid = ln["t"] + (ln["e"] - ln["t"]) * half / len(words)
        cues += [(ln["t"], mid, " ".join(words[:half])), (mid, ln["e"], " ".join(words[half:]))]
    return cues


def srt(cues: list[tuple[float, float, str]]) -> str:
    def ts(x: float) -> str:
        ms = int(round(max(0.0, x) * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = []
    for k, (a, b, text) in enumerate(cues):
        nxt = cues[k + 1][0] if k + 1 < len(cues) else b + 1.0
        end = max(b, a + 1.0)                      # never flash: at least 1 s ...
        if nxt > a:
            end = min(end, nxt)                    # ... but never over the next cue
        rows.append(f"{k + 1}\n{ts(a)} --> {ts(end)}\n{text}\n")
    return "\n".join(rows)


def localizations(board: dict, desc: str) -> dict:
    """Hindi only; an English entry would hide the Telugu title from Telugu people with an English phone (see top)."""
    from . import translate
    paras = desc.split("\n\n")
    tel, eng, rest = paras[:2], paras[2] if len(paras) > 2 else "", paras[3:]
    hi = translate.batch([board["title"].partition("|")[0].strip(), *tel], "hi")
    if not hi:
        return {}
    return {"hi": {"title": hi[0][:100], "description": "\n\n".join([*hi[1:], eng, *rest])[:4900]}}


def publish(video_id: str, board: dict, props: dict, desc: str, log) -> dict:
    """Upload the te/en/hi subtitle tracks and the hi title + description. Never raises."""
    from googleapiclient.http import MediaIoBaseUpload
    from . import translate, uploader
    done: dict = {"tracks": [], "localized": []}
    try:
        yt = uploader.service()
        spoken = lines(props)
        tracks = {"te": ("తెలుగు", telugu_cues(spoken))}
        for lang, name in (("en", "English"), ("hi", "हिन्दी")):
            tr = translate.batch([ln["text"] for ln in spoken], lang, beams=1, size=16)   # greedy: ~4x faster, fine for subtitles
            if tr:
                tracks[lang] = (name, translated_cues(spoken, tr))
        for lang, (name, cues) in tracks.items():
            try:
                body = {"snippet": {"videoId": video_id, "language": lang, "name": name, "isDraft": False}}
                media = MediaIoBaseUpload(io.BytesIO(srt(cues).encode("utf-8")), mimetype="application/octet-stream")
                yt.captions().insert(part="snippet", body=body, media_body=media).execute()
                done["tracks"].append(lang)
            except Exception as exc:  # noqa: BLE001
                log.event("captions", f"{lang} track not uploaded: {str(exc)[:200]}")
        loc = localizations(board, desc)
        if loc:
            yt.videos().update(part="localizations", body={"id": video_id, "localizations": loc}).execute()
            done["localized"] = sorted(loc)
    except Exception as exc:  # noqa: BLE001
        log.event("captions", f"skipped: {type(exc).__name__}: {str(exc)[:200]}")
    log.event("captions", f"subtitle tracks {done['tracks'] or 'none'}; localized title/description {done['localized'] or 'none'}")
    return done


if __name__ == "__main__":
    import json
    p = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    sp = lines(p)
    if sys.argv[3] == "te":
        print(srt(telugu_cues(sp)))
    else:
        from . import translate
        print(srt(translated_cues(sp, translate.batch([x["text"] for x in sp], sys.argv[3]) or [])))
