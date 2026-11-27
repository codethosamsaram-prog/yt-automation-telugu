"""What Indian / Telugu audiences are talking about TODAY, for Phase A topic picking (owner's request 2026-11-28:
"include topics trending on social media like Twitter, Instagram and more").

    python -m ytauto.trends            # writes data/trends.json + prints a digest for the routine

Free sources that allow automated reading (checked 2026-11-28):
  google_trends  Google Trends daily trending searches, India (RSS)
  news_te        Google News top stories in Telugu (RSS)
  youtube_in     YouTube's "most popular" chart for India (YouTube Data API, 1 quota unit, our OAuth)
  wiki_te        most-read Telugu Wikipedia pages yesterday (Wikimedia pageviews API)
  wiki_in        most-read Wikipedia pages from India yesterday
Not here, on purpose: X/Twitter and Instagram have no free official trends API; trends24.in's robots.txt forbids AI
readers (ClaudeBot disallowed, ai-input not granted); Reddit's JSON now needs OAuth (403). For X/Instagram, the
routine uses its own web search ("trending in India today", "Telugu viral this week") and cites what it finds.

A trend is a TOPIC LEAD, not a fact source: the story itself must still be documented (CLAUDE.md step 2), and
breaking news about living people or ongoing cases is avoided (facts change; defamation risk).
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
import xml.etree.ElementTree as ET

import requests

from . import settings

OUT = settings.ROOT / "data" / "trends.json"
UA = {"User-Agent": settings.USER_AGENT}
SKIP = re.compile(r"^(Main_Page|Special:|File:|Wikipedia:|Portal:|Help:|Category:|-$)|^(మొదటి_పేజీ|ప్రత్యేక:|వర్గం:|వికీపీడియా:)|\.xxx|^XXX|porn|sex", re.I)


def _rss(url: str, n: int) -> list[dict]:
    r = requests.get(url, timeout=30, headers=UA)
    r.raise_for_status()
    root = ET.fromstring(r.content)
    ns = {"ht": "https://trends.google.com/trending/rss"}
    out = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        traffic = item.findtext("ht:approx_traffic", default="", namespaces=ns)
        news = [t.text for t in item.findall("ht:news_item/ht:news_item_title", ns) if t.text][:2]
        out.append({"title": title, "traffic": traffic, "context": news})
        if len(out) >= n:
            break
    return out


def google_trends(n: int = 20) -> list[dict]:
    return _rss("https://trends.google.com/trending/rss?geo=IN", n)


def news_te(n: int = 20) -> list[dict]:
    return _rss("https://news.google.com/rss?hl=te&gl=IN&ceid=IN:te", n)


def _wiki(url: str, key: str, n: int) -> list[dict]:
    r = requests.get(url, timeout=30, headers=UA)
    r.raise_for_status()
    items = r.json()["items"][0][key]
    out = []
    for a in items:
        name = a["article"]
        if SKIP.search(name):
            continue
        out.append({"title": name.replace("_", " "), "views": a.get("views") or a.get("views_ceil")})
        if len(out) >= n:
            break
    return out


def _yesterday() -> str:
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)).strftime("%Y/%m/%d")


def wiki_te(n: int = 20) -> list[dict]:
    return _wiki(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top/te.wikipedia/all-access/{_yesterday()}",
                 "articles", n)


def wiki_in(n: int = 25) -> list[dict]:
    return _wiki(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top-per-country/IN/all-access/{_yesterday()}",
                 "articles", n)


def youtube_in(n: int = 25) -> list[dict]:
    from . import uploader
    yt = uploader.service()
    res = yt.videos().list(part="snippet,statistics", chart="mostPopular", regionCode="IN", maxResults=n).execute()
    return [{"title": v["snippet"]["title"], "channel": v["snippet"]["channelTitle"],
             "views": int(v["statistics"].get("viewCount", 0))} for v in res.get("items", [])]


SOURCES = {"google_trends": google_trends, "news_te": news_te, "youtube_in": youtube_in,
           "wiki_te": wiki_te, "wiki_in": wiki_in}


def collect() -> dict:
    data = {"date": dt.date.today().isoformat(), "sources": {}, "errors": {}}
    for name, fn in SOURCES.items():
        try:
            data["sources"][name] = fn()
        except Exception as exc:  # noqa: BLE001 - one dead source never blocks topic picking
            data["errors"][name] = f"{type(exc).__name__}: {str(exc)[:150]}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return data


def digest(data: dict) -> str:
    lines = [f"TRENDS {data['date']} (topic leads only; verify facts in sources)"]
    for name, items in data["sources"].items():
        lines.append(f"\n[{name}]")
        for it in items[:15]:
            extra = it.get("traffic") or it.get("views") or it.get("channel") or ""
            ctx = f" | {'; '.join(it['context'])}" if it.get("context") else ""
            lines.append(f"- {it['title']}" + (f" ({extra})" if extra else "") + ctx[:160])
    for name, err in data["errors"].items():
        lines.append(f"\n[{name}] unavailable: {err}")
    return "\n".join(lines)


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    print(digest(collect()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
