"""Stage 1 helpers for Claude (no LLM calls here): what's working on the reference channels, what we've
already covered, and source facts from Wikipedia.

    python -m ytauto.research                    # refresh data/research.json, print the brief + covered topics
    python -m ytauto.research facts "Title" ...  # print plain-text Wikipedia articles (the fact base)

Channel lists come from yt-dlp; transcripts of the top outliers from yt-dlp auto captions. When
YouTube blocks the sandbox IP, the last good data/research.json is reused.
"""

from __future__ import annotations

import json
import re
import statistics
import subprocess
import sys
from typing import Any

import requests

from . import runlog, settings

CACHE = settings.DATA / "research.json"


class _Print:
    def event(self, step: str, msg: str, **_: Any) -> None:
        print(f"[{step}] {msg}", file=sys.stderr, flush=True)


def _ytdlp(*args: str, timeout: int = 180) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "yt_dlp", "--no-warnings", *args],
                          capture_output=True, text=True, encoding="utf-8", timeout=timeout)


def channel_videos(channel_id: str, limit: int) -> list[dict[str, Any]]:
    res = _ytdlp("--flat-playlist", "-J", "--playlist-end", str(limit), f"https://www.youtube.com/channel/{channel_id}/videos")
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip()[-300:])
    return [{"id": e["id"], "title": e.get("title", ""), "views": int(e.get("view_count") or 0),
             "duration": int(e.get("duration") or 0)} for e in json.loads(res.stdout).get("entries", []) if e.get("id")]


def transcript(video_id: str) -> str:
    work = settings.WORK / "subs"
    work.mkdir(parents=True, exist_ok=True)
    for f in work.glob(f"{video_id}*"):
        f.unlink()
    lang = "te-orig,te" if settings.LANG == "te" else f"{settings.LANG}.*"
    _ytdlp("--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", lang, "--sub-format", "json3",
           "-o", str(work / "%(id)s.%(ext)s"), f"https://www.youtube.com/watch?v={video_id}", timeout=120)
    files = sorted(work.glob(f"{video_id}*.json3"), key=lambda p: ("orig" not in p.name, p.name))
    if not files:  # a 429 on one language still leaves the other usable
        return ""
    data = json.loads(files[0].read_text(encoding="utf-8"))
    text = "".join(seg.get("utf8", "") for ev in data.get("events", []) for seg in ev.get("segs") or [])
    return re.sub(r"\s+", " ", text).strip()


def run(log=None) -> dict[str, Any]:
    log = log or _Print()
    refs = settings.CFG["reference_channels"]
    channels = [{**refs["primary"], "primary": True}] + [{**c, "primary": False} for c in refs.get("comparable", [])]
    cached = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    result: dict[str, Any] = {"date": settings.today(), "channels": [], "outliers": [], "transcripts": []}
    for ch in channels:
        try:
            vids = channel_videos(ch["id"], refs.get("videos_per_channel", 20))
        except Exception as exc:  # noqa: BLE001
            old = next((c for c in cached.get("channels", []) if c["id"] == ch["id"]), None)
            log.event("research", f"{ch['name']}: fetch failed, {'using cache' if old else 'skipped'} ({str(exc)[:100]})")
            if old:
                result["channels"].append(old)
            continue
        long_form = [v for v in vids if v["duration"] == 0 or v["duration"] >= 180] or vids
        median = statistics.median([v["views"] for v in long_form]) if long_form else 0
        for v in long_form:
            v["outlier"] = round(v["views"] / median, 2) if median else 0
        result["channels"].append({"id": ch["id"], "name": ch["name"], "primary": ch["primary"],
                                   "median_views": median, "videos": long_form})
        log.event("research", f"{ch['name']}: {len(long_form)} videos, median {int(median):,} views")
    for c in result["channels"]:
        result["outliers"] += [{**v, "channel": c["name"], "primary": c["primary"]} for v in c["videos"]]
    result["outliers"].sort(key=lambda v: (not v["primary"], -v["outlier"]))
    result["outliers"] = result["outliers"][:40]
    for v in [v for v in result["outliers"] if v["primary"]][: refs.get("transcripts_from_top", 4)]:
        text = transcript(v["id"])
        if text:
            words = len(text.split())
            result["transcripts"].append({"id": v["id"], "title": v["title"], "words": words,
                                          "words_per_sec": round(words / v["duration"], 2) if v.get("duration") else None,
                                          "hook": " ".join(text.split()[:90])})
    if not result["transcripts"]:
        result["transcripts"] = cached.get("transcripts", [])
    if not result["channels"]:
        return cached
    CACHE.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    return result


def brief(research: dict[str, Any]) -> str:
    lines = ["TOP OUTLIER VIDEOS (views, x channel median, length, title):"]
    for v in research.get("outliers", [])[:30]:
        lines.append(f"- {v['views']:,} views, {v['outlier']}x, {v.get('duration', 0) // 60}m, [{v['channel']}] {v['title']}")
    for t in research.get("transcripts", [])[:4]:
        lines.append(f"\nSTRUCTURE REFERENCE (never copy wording) - '{t['title']}' ({t['words']} words, "
                     f"{t['words_per_sec']} words/s). Opening:\n{t['hook']}")
    done = [f"{h.get('date')}: {h.get('topic')} [{h.get('status')}]" for h in runlog.history()]
    lines.append("\nALREADY COVERED (logs/history.json) - never repeat:\n" + ("\n".join(done) or "(none yet)"))
    return "\n".join(lines)


def wikipedia(title: str) -> dict[str, str] | None:
    resp = requests.get("https://en.wikipedia.org/w/api.php", timeout=30, headers={"User-Agent": settings.USER_AGENT},
                        params={"action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1,
                                "titles": title, "format": "json"})
    resp.raise_for_status()
    page = next(iter(resp.json()["query"]["pages"].values()))
    text = page.get("extract") or ""
    if len(text) < 300:
        return None
    text = re.split(r"\n== (See also|References|External links|Further reading|Notes) ==", text)[0]
    return {"title": page["title"], "url": "https://en.wikipedia.org/wiki/" + page["title"].replace(" ", "_"), "text": text}


if __name__ == "__main__":
    if sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["facts"]:
        for t in sys.argv[2:]:
            art = wikipedia(t)
            print(f"\n### {t}: no article\n" if not art else f"\n### SOURCE: {art['title']} ({art['url']})\n{art['text'][:20000]}")
    else:
        print(brief(run()))
