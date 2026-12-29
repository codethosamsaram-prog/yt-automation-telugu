"""The 6-hour mail (owner 2026-12-24: "send report what changes made likes and subscribers every 6 hours by mail").

    python -m ytauto.report            # sends when a slot (03, 09, 15, 21 IST) has passed and was not sent yet (promote.yml, ~hourly)
    python -m ytauto.report --now      # send at once
    python -m ytauto.report --dry      # print it, send and save nothing

What it can know: likes and views per video (live), subscribers of the channel (live), subscribers per video (YouTube gives
those about 2 days late, data/analytics.json). What a change did is only claimed when learn.lessons() calls it sure.
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta

from . import settings

STATE = settings.ROOT / "data" / "report_state.json"
SLOTS = (3, 9, 15, 21)
KEEP = 124                                   # a month of snapshots


def last_slot(now: datetime) -> datetime:
    """The newest report time that has already passed."""
    for day in (now, now - timedelta(days=1)):
        for h in reversed(SLOTS):
            t = day.replace(hour=h, minute=0, second=0, microsecond=0)
            if t <= now:
                return t
    raise AssertionError


def due(state: list[dict], now: datetime) -> bool:
    return not state or datetime.fromisoformat(state[-1]["at"]) < last_slot(now)


def snapshot(stats: dict, vids: list[dict], ana: dict, now: datetime) -> dict:
    return {"at": now.isoformat(timespec="minutes"), "subs": int(stats.get("subscriberCount", 0)),
            "videos": {v["id"]: {"views": v["views"], "likes": v["likes"], "subs": ana.get(v["id"], {}).get("subscribersGained")}
                       for v in vids if v["public"]}}


def last_known(state: list[dict]) -> dict | None:
    """The last snapshot, plus the last numbers of every video YouTube left out of it. On 29 Dec 2026 its list missed
    three public videos once: the next mail would have counted all their old views as new."""
    if not state:
        return None
    videos: dict = {}
    for s in state:
        videos |= s["videos"]
    return state[-1] | {"videos": videos}


def moved(old: dict, new: dict) -> list[dict]:
    """What every public video gained between two snapshots; a video that was not there before starts at zero.
    YouTube's view counter can step back a little between two readings: that is not a loss."""
    out = []
    for vid, n in new["videos"].items():
        o = old["videos"].get(vid) or {"views": 0, "likes": 0, "subs": 0}
        late = (n["subs"] or 0) - (o["subs"] or 0) if n["subs"] is not None else 0
        out.append({"id": vid, "views": max(0, n["views"] - o["views"]), "likes": n["likes"] - o["likes"], "subs": late, "new": vid not in old["videos"]})
    return out


def changes(since: datetime, now: datetime, vids: list[dict]) -> tuple[list[str], list[str]]:
    """(what viewers could already see, what only the next videos will have)"""
    from .notify import name
    seen, later = [], []
    for v in vids:
        t = datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
        if v["public"] and since <= t <= now:
            seen.append(f"New {'Short' if v['short'] else 'full video'} public: {name(v['title'])}")
    f = settings.ROOT / "data" / "thumb_swaps.json"
    names = {v["id"]: name(v["title"]) for v in vids}
    for vid, s in (json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}).items():
        for h in s.get("history", []):
            if since <= datetime.fromisoformat(h["at"]) <= now and vid in names:
                seen.append(f"New thumbnail on: {names[vid]}")
    try:
        out = subprocess.run(["gh", "api", f"repos/{{owner}}/{{repo}}/commits?per_page=60&since={since.astimezone().isoformat()}".replace("+", "%2B"),
                              "-q", '.[].commit.message|split("\\n")[0]'], capture_output=True, text=True, encoding="utf-8",
                             timeout=60, check=True, cwd=settings.ROOT).stdout
        for line in out.splitlines():
            if not re.match(r"chore|clips-first|one a day|Merge", line):
                later.append(re.sub(r"^(\w+)\(([^)]*)\): ", "", line))
    except (OSError, subprocess.SubprocessError) as exc:
        print(f"[report] change list skipped: {str(exc)[:150]}")
    return list(dict.fromkeys(seen)), list(dict.fromkeys(later))[:8]


def for_owner(log: str, told: list[str]) -> list[str]:
    """Ideas from the growth worker (research/GROWTH_LOG.md) that need the owner's hands and were not mailed yet."""
    got = re.findall(r"(?m)^[\s\-*]*[`*]*For the owner[`*]*:[`*]*\s*(.+)$", log)
    return [x.strip()[:300] for x in dict.fromkeys(got) if x.strip()[:300] not in told]


def why(rows: list[dict]) -> list[str]:
    """Which choices go with more likes or subscribers, per 1,000 views, in plain words."""
    from . import learn
    out = []
    for key, word in (("likes", "likes"), ("subs", "new subscribers")):
        for short, kind in ((True, "Shorts"), (False, "Full videos")):
            part = [r | {"rate": 1000 * r[key] / r["views"]} for r in rows
                    if r["short"] == short and r["views"] >= 100 and r.get(key) is not None]
            for x in learn.lessons(part, "rate")[:3]:
                more = x["ratio"] > 1
                times = x["ratio"] if more else round(1 / max(x["ratio"], .01), 1)
                size = f"{times} times {'more' if more else 'fewer'}" if times < 20 else ("many more" if more else "almost no")
                out.append(f"<b>{'Sure' if x['sure'] else 'Maybe'}:</b> {kind} with {html.escape(x['what'])} = {html.escape(str(x['value']))} "
                           f"got {size} {word} per 1,000 views ({x['n']} against {x['others']} videos)")
    return sorted(out, key=lambda s: "Sure" not in s)


def write(old: dict | None, new: dict, vids: list[dict], rows: list[dict], seen: list[str], later: list[str],
          finds: list[str] | None = None, yours: list[str] | None = None) -> tuple[str, str]:
    """(subject, html)"""
    from .notify import name
    names = {v["id"]: (name(v["title"]), v["short"]) for v in vids}
    e, ul = html.escape, lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    likes = sum(v["likes"] for v in new["videos"].values())
    if not old:
        subject = f"📊 Your channel: {new['subs']} subscribers, {likes} likes"
        body = "<p>This is the first report. From the next one on, it says what changed in the last 6 hours.</p>"
        best = sorted(new["videos"].items(), key=lambda x: -x[1]["likes"])[:6]
        body += "<h3>Most liked so far</h3>" + ul(f"{e(names[k][0])} ({'Short' if names[k][1] else 'full video'}): <b>{v['likes']}</b> likes, "
                                                  f"{v['views']} views" + (f", {v['subs']} new subscribers" if v["subs"] else "") for k, v in best)
    else:
        move = moved(old, new)
        ds, dl, dv = new["subs"] - old["subs"], sum(m["likes"] for m in move), sum(m["views"] for m in move)
        hours = (datetime.fromisoformat(new["at"]) - datetime.fromisoformat(old["at"])).total_seconds() / 3600
        subject = f"📊 Last {hours:.0f} hours: {ds:+d} subscribers, {dl:+d} likes"
        body = (f"<h2>Last {hours:.0f} hours</h2><p>Subscribers: <b>{ds:+d}</b> (now {new['subs']})<br>Likes: <b>{dl:+d}</b> (now {likes})<br>"
                f"Views: <b>{dv:+d}</b></p>")
        top = [m for m in sorted(move, key=lambda m: (-m["likes"], -m["views"])) if m["likes"] > 0][:5]
        body += "<h3>Where the likes came from</h3>" + (ul(
            f"{e(names[m['id']][0])} ({'Short' if names[m['id']][1] else 'full video'}{', new' if m['new'] else ''}): "
            f"<b>{m['likes']:+d}</b> likes from {m['views']:+d} views" for m in top) if top else "<p>No new likes this time.</p>")
        subs = [m for m in sorted(move, key=lambda m: -m["subs"]) if m["subs"] > 0][:5]
        body += "<h3>Where subscribers came from</h3>" + (ul(
            f"{e(names[m['id']][0])}: <b>{m['subs']:+d}</b>" for m in subs) if subs else "<p>YouTube has no new numbers per video yet.</p>")
        body += "<p style='color:#666;font-size:13px'>YouTube tells this per video about 2 days late, so it is not only the last hours.</p>"
    body += "<h3>What we changed that viewers could see</h3>" + (ul(map(e, seen)) if seen else "<p>Nothing new was public.</p>")
    if later:
        body += "<h3>Changes for the next videos</h3>" + ul(map(e, later)) + "<p style='color:#666;font-size:13px'>These cannot have brought likes yet.</p>"
    if yours:
        body += "<h3>Ideas only you can do (if you want)</h3>" + ul(map(e, yours))
    if finds:
        body += "<h3>Learned from other channels and new free tools</h3>" + ul(map(e, finds)) + "<p style='color:#666;font-size:13px'>Tools are only suggestions: nothing is installed without your yes.</p>"
    w = why(rows)
    body += "<h3>What seems to bring likes and subscribers</h3>" + (ul(w[:8]) if w else "<p>No clear difference yet: too few videos.</p>")
    if w:
        body += "<p style='color:#666;font-size:13px'>“Maybe” = few videos, can be luck. “Sure” = enough videos show the same.</p>"
    return subject, body


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    dry, now = "--dry" in sys.argv, datetime.now(settings.TZ)
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else []
    if not (dry or "--now" in sys.argv or due(state, now)):
        print("[report] not due yet")
        return 0
    from . import learn, notify, promote, study, uploader
    stats, vids = promote.channel(uploader.service())
    f = settings.ROOT / "data" / "analytics.json"
    ana = {v["video"]: v for v in (json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}).get("videos", [])}
    old, new = last_known(state), snapshot(stats, vids, ana, now)
    since = datetime.fromisoformat(old["at"]) if old else now - timedelta(hours=24)
    log, told = settings.ROOT / "research" / "GROWTH_LOG.md", [x for s in state for x in s.get("told", [])]
    yours = for_owner(log.read_text(encoding="utf-8") if log.exists() else "", told)[:3]
    new["told"] = (told + yours)[-60:]
    subject, body = write(old, new, vids, learn.rows(vids), *changes(since, now, vids), study.for_mail(since), yours)
    if dry:
        subject, body = notify.english(subject), notify.english(body)
        print(subject, re.sub(r"<(?:/p|/li|/h\d|br)>", "\n", body), sep="\n")
        return 0
    notify.send(subject, body)
    STATE.write_text(json.dumps((state + [new])[-KEEP:], indent=0) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
