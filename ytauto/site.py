"""The channel's public website (owner 2026-12-23: "promoting outside youtube", 24/7, free, anonymous).

`build()` turns every PUBLIC full video into an article (our own Telugu script, chapters, sources) in data/site.json;
the site (site/api/page.js on Vercel) reads that file, so a new video gets its page without a deploy. New pages are
announced to Bing, Yandex and others through IndexNow (free, no account). Google finds them by the sitemap.
Called by promote.daily(). Private videos never get in: only what YouTube already shows to everybody.
"""

from __future__ import annotations

import json
import re
import urllib.request

from . import settings

OUT = settings.ROOT / "data" / "site.json"
HOST = "telugu-hidden-knowledge.vercel.app"
KEY = "b7c1e64f0a9d4c2e8f35a1d27c90be46"      # IndexNow: public by design, served as /<KEY>.txt


def slug(title: str, vid: str) -> str:
    en = title.split("|")[-1]
    s = re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", en.lower().replace("'s", "s").replace("’s", "s"))).strip("-")
    return s[:70].strip("-") or vid.lower()


def _boards() -> dict[str, dict]:
    """topic -> newest dated board."""
    out = {}
    for f in sorted((settings.ROOT / "boards").glob("20*.json")):
        try:
            b = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if isinstance(b, dict) and b.get("beats") and b.get("topic"):
            out[b["topic"]] = b
    return out


def article(board: dict) -> list[dict]:
    """Chapters with readable paragraphs; the like/subscribe lines of the video are left out."""
    out = []
    for k, title in enumerate(board.get("chapters", [])):
        lines = [b["narration"].strip() for b in board["beats"]
                 if b.get("chapter") == k and not b.get("cta") and "సబ్" not in b["narration"]]
        paras = [" ".join(lines[i:i + 4]) for i in range(0, len(lines), 4)]
        if paras:
            out.append({"title": title, "paras": paras})
    return out


def pages(videos: list[dict], old: dict | None = None) -> list[dict]:
    from .promote import scrub
    from .runlog import history
    topics = {h.get("video_id"): h.get("topic") for h in history() if h.get("video_id")}
    f = settings.ROOT / "data" / "search_te.json"      # boards written before the field existed
    names = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    boards, keep = _boards(), {p["id"]: p["slug"] for p in (old or {}).get("pages", [])}
    out, used = [], set(keep.values())
    for v in sorted(videos, key=lambda v: v["age_h"]):
        if not v["public"] or v["short"]:
            continue
        b = boards.get(topics.get(v["id"]) or "") or {}
        s = keep.get(v["id"]) or slug(v["title"], v["id"])
        if v["id"] not in keep and s in used:
            s = f"{s}-{v['id'].lower().strip('-_')}"
        used.add(s)
        paras = [p for p in v["snippet"]["description"].split("\n\n") if p and p[0] not in "⏱📚📷▶🔔#•"]
        out.append({"id": v["id"], "slug": s, "title": v["title"], "published": v["snippet"]["publishedAt"],
                    "seconds": v.get("seconds", 0), "category": b.get("category", ""),
                    "search": b.get("search_te") or names.get(b.get("topic"), ""),
                    "intro": [scrub(p) for p in paras[1:3]], "english": scrub(paras[3]) if len(paras) > 3 else "",
                    "chapters": [{"title": c["title"], "paras": [scrub(p) for p in c["paras"]]} for c in article(b)],
                    "sources": [{"title": x["title"], "url": x["url"]} for x in b.get("sources", [])
                                if str(x.get("url", "")).startswith("http")]})
    return out


def links() -> dict[str, str]:
    """video id -> its story page, for pages that are already online."""
    if not OUT.exists():
        return {}
    d = json.loads(OUT.read_text(encoding="utf-8"))
    return {p["id"]: f"https://{HOST}/{p['slug']}" for p in d.get("pages", []) if p["slug"] in d.get("announced", [])}


def announce(slugs: list[str]) -> None:
    urls = [f"https://{HOST}/", *(f"https://{HOST}/{s}" for s in slugs)]
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=20) as r:
        print(f"[site] told the search engines about {len(urls)} pages ({r.status})")


def build(videos: list[dict]) -> int:
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    pp = pages(videos, old)
    shorts = [{"id": v["id"], "title": v["title"].replace("#Shorts", "").strip()}
              for v in sorted(videos, key=lambda v: v["age_h"]) if v["public"] and v["short"]][:24]
    data = {"pages": pp, "shorts": shorts, "announced": old.get("announced", [])}
    new = [p["slug"] for p in pp if p["slug"] not in data["announced"]]
    if new:
        try:
            announce(new)
            data["announced"] = [p["slug"] for p in pp]
        except Exception as exc:  # noqa: BLE001 - tried again on the next run
            print(f"[site] search engines not told yet: {str(exc)[:160]}")
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[site] {len(pp)} story pages, {len(new)} new")
    return len(new)
