"""The morning mail (owner 2027-01-02: "send youtube numbers also one mail daily at morning"): the last day on YouTube and Facebook.

    python -m ytauto.daily          # promote.yml, hourly: sends once a day, the first run from 07:00 IST on, never after noon
    python -m ytauto.daily --dry    # print it, send and save nothing

The 6-hour mail (report.py) stays as it is. Subscribers, views and likes are live; watch hours come from YouTube about 2 days late.
data/daily_mail.json keeps one row a day, with the views of every Facebook Reel, so hours and topics can be compared later.
"""

from __future__ import annotations

import html
import json
import os
import re
import sys
from datetime import datetime, timedelta

from . import settings

STATE = settings.ROOT / "data" / "daily_mail.json"
HOUR, LAST = 7, 12   # not at noon or later: a late "good morning" says nothing new
GOALS = (100, 500, 1000, 2000, 5000, 10000, 50000)   # 500 = fan funding, 1,000 + 8,000 watch hours = ads (from 1 Feb 2027)
HOURS_FOR_ADS = 8000


def due(days: dict, now: datetime) -> bool:
    return HOUR <= now.hour < LAST and now.strftime("%Y-%m-%d") not in days


def day_before(state: list[dict], now: datetime) -> dict | None:
    """The 6-hour snapshot closest to 24 hours ago, with the last known numbers of videos YouTube left out of it."""
    from . import report
    old = [s for s in state if datetime.fromisoformat(s["at"]) <= now - timedelta(hours=12)]
    if not old:
        return None
    k = min(range(len(old)), key=lambda i: abs(now - timedelta(hours=24) - datetime.fromisoformat(old[i]["at"])))
    return report.last_known(old[:k + 1])


def goal(now: int, gained: int, steps: tuple = GOALS) -> str:
    """"50 of 100, 50 to go" and, when the last week moved, how long that takes at the same pace. No promise."""
    g = next((x for x in steps if x > now), None)
    if g is None:
        return f"{now:,}"
    left = f"{now:,} of {g:,}, {g - now:,} to go"
    return left + (f" (about {round((g - now) / gained * 7):,} days at last week's pace)" if gained > 0 else "")


def watch_hours() -> float | None:
    """Hours watched on full videos in the last 365 days: what the ads rule counts (Shorts do not)."""
    from . import analytics
    try:
        now = datetime.now(settings.TZ).date()
        rows = analytics._svc("youtubeAnalytics", "v2").reports().query(
            ids="channel==MINE", startDate=str(now - timedelta(days=365)), endDate=str(now), metrics="estimatedMinutesWatched",
            dimensions="creatorContentType").execute().get("rows") or []
        return round(sum(m for kind, m in rows if kind == "videoOnDemand") / 60, 1)
    except Exception as exc:  # noqa: BLE001 - one missing line never stops the mail
        print(f"[daily] no watch hours: {type(exc).__name__}")
        return None


def write(now: datetime, new: dict, old: dict | None, vids: list[dict], days: dict, hours: float | None, fb: dict | None,
          reel_of: dict[str, str]) -> tuple[str, str]:
    """(subject, html). `reel_of`: {Facebook Reel: YouTube Short}."""
    from . import report
    from .notify import name
    e, ul = html.escape, lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    info = {v["id"]: v for v in vids}
    rows = [days[d] for d in sorted(days)]
    week = rows[-7:][0] if rows else None
    total, likes = (sum(v[k] for v in new["videos"].values()) for k in ("views", "likes"))
    body, head = "", f"{new['subs']} subscribers"
    move = report.moved(old, new) if old else []
    if old:
        h = (now - datetime.fromisoformat(old["at"])).total_seconds() / 3600
        ds, dv, dl = new["subs"] - old["subs"], sum(m["views"] for m in move), sum(m["likes"] for m in move)
        head += f" ({ds:+d})"
        body += (f"<h2>YouTube, last {h:.0f} hours</h2><p>Subscribers: <b>{new['subs']:,}</b> ({ds:+d})<br>Views: <b>{dv:+,}</b> (all together {total:,})<br>"
                 f"Likes: <b>{dl:+,}</b> (all together {likes:,})</p>")
    else:
        body += f"<h2>YouTube</h2><p>Subscribers: <b>{new['subs']:,}</b><br>Views: <b>{total:,}</b><br>Likes: <b>{likes:,}</b></p>"
    body += f"<p>Next goal: {goal(new['subs'], new['subs'] - week['subs'] if week else 0)}"
    if hours is not None:
        body += f"<br>Hours watched on full videos: {hours:,.0f} of the {HOURS_FOR_ADS:,} that ads need (YouTube counts this about 2 days late)"
    body += "</p>"
    line = lambda m: (f"{e(name(info[m['id']]['title']))} ({'Short' if info[m['id']]['short'] else 'full video'}{', new' if m['new'] else ''}): "  # noqa: E731
                      f"<b>{m['views']:+,}</b> views, {m['likes']:+d} likes")
    for short, title in ((False, "Full videos"), (True, "Shorts")):
        best = [m for m in sorted(move, key=lambda m: -m["views"]) if m["views"] > 0 and m["id"] in info and info[m["id"]]["short"] == short][:5]
        if best:
            body += f"<h3>{title} watched most</h3>" + ul(map(line, best))
    if fb:
        last = next((r["fb"] for r in reversed(rows) if r.get("fb")), None)
        df = f" ({fb['followers'] - last['followers']:+d} since the last morning mail)" if last else ""
        head += f", Facebook {fb['followers']:,}"
        body += f"<h2>Facebook Page</h2><p>Followers: <b>{fb['followers']:,}</b>{df}<br>Reel views, all together: {sum(fb['reels'].values()):,}</p>"
        got = {r: v - (last["reels"].get(r, 0) if last else 0) for r, v in fb["reels"].items()}
        best = [(r, n) for r, n in sorted(got.items(), key=lambda x: -x[1]) if n > 0 and reel_of.get(r) in info][:5]
        body += f"<h3>Reels watched most{'' if last else ', since the start'}</h3>" + ul(
            f"{e(name(info[reel_of[r]]['title']))}: <b>{n:,}</b> views" for r, n in best) if best else ""
    if rows:
        body += "<h3>The last days</h3>" + ul(f"{d}: {days[d]['subs']:,} subscribers" + (f", {days[d]['fb']['followers']:,} on Facebook" if days[d].get("fb") else "")
                                             for d in sorted(days)[-7:])
    return f"☀️ Good morning: {head}", body


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    dry, now = "--dry" in sys.argv, datetime.now(settings.TZ)
    days = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    if not dry and not due(days, now):
        print("[daily] not due yet")
        return 0
    from . import facebook, notify, promote, report, uploader
    stats, vids = promote.channel(uploader.service())
    snaps = json.loads(report.STATE.read_text(encoding="utf-8")) if report.STATE.exists() else []
    new = report.snapshot(stats, vids, {}, now)
    try:
        fb = facebook.numbers() if os.getenv("FB_PAGE_TOKEN") else None
    except RuntimeError as exc:
        print(f"[daily] no Facebook numbers: {exc}")
        fb = None
    posted = json.loads(facebook.STATE.read_text(encoding="utf-8")).get("posted", {}) if facebook.STATE.exists() else {}
    subject, body = write(now, new, day_before(snaps, now), vids, days, watch_hours(), fb, {p["reel"]: v for v, p in posted.items()})
    if dry:
        print(notify.english(subject), re.sub(r"<(?:/p|/li|/h\d|br)>", "\n", notify.english(body)), sep="\n")
        return 0
    notify.send(subject, body)
    days[now.strftime("%Y-%m-%d")] = {"subs": new["subs"], "views": sum(v["views"] for v in new["videos"].values()), **({"fb": fb} if fb else {})}
    STATE.write_text(json.dumps(dict(sorted(days.items())[-120:]), indent=0) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
