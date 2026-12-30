"""Learn from every published video (owner 2026-12-24: "analyse what is going wrong and what good and learn from mistakes").

    python -m ytauto.learn digest     # daily 11:30 IST (learn.yml), after `analytics report`: data/results.json -> research/LESSONS.md

* snap() runs with the hourly promoter and writes down views, likes and comments when a video is 24 h, 48 h and 7 days old,
  so videos are compared at the SAME age (data/results.json).
* digest() puts what each video used (kind of story, how it opened, publish hour, music, length) beside its result, plus
  YouTube's click and watch numbers (~2 days late), and writes the lessons in plain words. The script writer and the 12:00
  improver read research/LESSONS.md.
* next_hour() is the one choice made by code: mostly the best hour so far, sometimes the other one.
This is learning from results, not magic: a lesson needs MIN_N videos on both sides; before that it is called a hint.
"""

from __future__ import annotations

import json
import re
import statistics as stat
import sys
from datetime import datetime
from pathlib import Path

from . import settings

RESULTS = settings.ROOT / "data" / "results.json"
LESSONS = settings.ROOT / "research" / "LESSONS.md"
MARKS = {"24h": 24, "48h": 48, "7d": 168}
MIN_N, GAP = 3, 1.25                    # videos on each side, and how much better one side must be
HOURS = [(18, 0), (19, 30)]             # publish times on trial; 18:00 first (best on 450 videos of 14 Telugu channels)
FIRST = 6                               # videos at 18:00 before the other hour is tried
THUMB_N = 4                             # videos with each thumbnail before one can win
EXPLORE = 5                             # afterwards every 5th video tries the other hour


def _load(p: Path, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def snap(vids: list[dict]) -> int:
    """Write down each public video's numbers once at every mark. An old video seen late keeps its real age."""
    res, n = _load(RESULTS, {}), 0
    for v in vids:
        if not v["public"]:
            continue
        r = res.setdefault(v["id"], {"title": v["title"], "short": v["short"], "published": v["snippet"]["publishedAt"], "marks": {}})
        for name, h in MARKS.items():
            late = v["age_h"] - h
            if name in r["marks"] or late < 0 or (late > 12 and name != "7d" and v["age_h"] >= 168):
                continue
            r["marks"][name] = {"views": v["views"], "age_h": v["age_h"]}
            n += 1
    if n:
        RESULTS.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[learn] {n} new result(s) written down")
    return n


def _head(t: str) -> str:
    return t.split("|")[0].replace("#Shorts", "").strip()


def opening_kind(line: str) -> str:
    if "?" in line:
        return "question"
    if re.search(r"మీ |మీరు|చేయండి|కోండి|చూడండి", line):
        return "speaks to the viewer"
    return "strange event" if "!" in line or "..." in line else "plain statement"


def _boards() -> list[dict]:
    out = []
    for f in sorted((settings.ROOT / "boards").glob("20*.json"), reverse=True):
        try:
            b = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if b.get("beats"):
            b["_day"] = f.stem
            out.append(b)
    return out


def features(r: dict, boards: list[dict], history: list[dict]) -> dict:
    """What this video or Short was made of."""
    t = datetime.fromisoformat(r["published"].replace("Z", "+00:00")).astimezone(settings.TZ)
    out = {"publish hour": f"{t:%H}:{'30' if t.minute >= 30 else '00'}"}
    me = _head(r["title"])
    for b in boards:
        s = next((s for s in b.get("shorts") or [] if _head(s.get("title", "")) == me), None) if r["short"] else None
        if s or (not r["short"] and _head(b.get("title", "")) == me):
            i, j = (s["from"], s["to"]) if s else (0, len(b["beats"]) - 1)
            words = sum(len(x["narration"].split()) for x in b["beats"][i:j + 1])
            out |= {"kind of story": b.get("category") or "?", "opening": opening_kind(b["beats"][i]["narration"]),
                    "length": (("under 40 s" if words < 78 else "40 s or more") if s else ("under 1,380 words" if words < 1380 else "1,380 words or more"))}
            if not s and b.get("thumbnail_design"):
                from .thumb_v3 import TEST_FROM, first_style
                # the test compares the videos of the test only: older ones had other voices, openings and hours
                if b.get("_day", "") >= TEST_FROM and not b["thumbnail_design"].get("few_words"):   # that layout is outside the test
                    out["thumbnail"] = first_style(b["_day"])
            h = next((h for h in reversed(history) if h.get("topic") == b.get("topic") and h.get("music")), None)
            if h:
                out["home music"] = h["music"][0]
            break
    return out


def lessons(rows: list[dict], key: str = "views48") -> list[dict]:
    """Every feature value against all other videos of the same type: median result, ratio, and how sure it is."""
    out = []
    for name in sorted({k for r in rows for k in r["features"]}):
        for val in sorted({r["features"][name] for r in rows if name in r["features"]}):
            a = [r[key] for r in rows if r["features"].get(name) == val and r.get(key) is not None]
            b = [r[key] for r in rows if name in r["features"] and r["features"][name] != val and r.get(key) is not None]
            if min(len(a), len(b)) < 2:          # one video against one proves nothing
                continue
            ratio = stat.median(a) / max(stat.median(b), 1)
            if 1 / GAP < ratio < GAP:
                continue
            # sure = enough videos AND the two groups hardly overlap: a median alone is luck with so few videos
            better = sum(x > y for x in a for y in b) / (len(a) * len(b))
            out.append({"what": name, "value": val, "ratio": round(ratio, 2), "n": len(a), "others": len(b),
                        "sure": len(a) >= MIN_N and len(b) >= MIN_N and (better >= .8 or better <= .2)})
    return sorted(out, key=lambda x: (not x["sure"], -abs(x["ratio"] - 1)))


def first_ctr(ana: dict, swap: dict) -> float | None:
    """The click rate of the thumbnail a video STARTED with: once it was swapped, the number noted at the first swap."""
    h = swap.get("history") or []
    from .analytics import home_ctr   # home page only: the total depends on where YouTube tried the video, not on the picture
    return h[0].get("ctr") if h else home_ctr({k[6:]: v for k, v in ana.items() if k.startswith("thumb_")})


def thumb_test(done: list[dict]) -> list[str]:
    """Simple against full thumbnail (owner 2026-12-25), judged by clicks. A sure winner is written down and used from then on."""
    from .thumb_v3 import WINNER
    part = [r for r in done if not r["short"] and r.get("ctr1") is not None and "thumbnail" in r["features"]]
    n = {k: [r["ctr1"] for r in part if r["features"]["thumbnail"] == k] for k in ("simple", "full")}
    if WINNER.exists():
        return [f"- Finished: the {_load(WINNER, {})['winner']} thumbnail won and every video starts with it."]
    a, b = n["simple"], n["full"]
    line = "- Still testing: " + ", ".join(f"{k} {len(v)} videos" + (f", {stat.median(v):.1f}% clicked" if v else "") for k, v in n.items()) + "."
    if min(len(a), len(b)) < THUMB_N:
        return [line + f" {THUMB_N} of each are needed."]
    better = sum(x > y for x in a for y in b) / (len(a) * len(b))
    if better >= .8 or better <= .2:
        win = "simple" if better >= .8 else "full"
        WINNER.write_text(json.dumps({"winner": win, "simple": a, "full": b}) + "\n", encoding="utf-8")
        return [f"- **Sure:** the {win} thumbnail gets more clicks ({line[17:]}) Every video starts with it from now on."]
    return [line + " No clear winner yet, so both go on."]


def rows(videos: list[dict]) -> list[dict]:
    """Every public video: what it was made of and how it did."""
    from . import runlog
    vids = {v["id"]: v for v in videos}
    res, boards, hist = _load(RESULTS, {}), _boards(), runlog.history()
    ana = {v["video"]: v for v in _load(settings.ROOT / "data" / "analytics.json", {}).get("videos", [])}
    swaps = _load(settings.ROOT / "data" / "thumb_swaps.json", {})
    out = []
    for vid, r in res.items():
        if vid not in vids or not vids[vid]["public"]:
            continue
        a, m = ana.get(vid, {}), r["marks"]
        out.append({"id": vid, "title": _head(r["title"]), "short": r["short"], "features": features(r, boards, hist),
                    "views48": (m.get("48h") or {}).get("views"), "views": vids[vid]["views"], "ctr": a.get("thumb_ctr"), "home": a.get("thumb_home_ctr"),
                    "ctr1": first_ctr(a, swaps.get(vid, {})), "watched": a.get("averageViewPercentage"), "subs": a.get("subscribersGained"),
                    "likes": int(vids[vid].get("likes") or a.get("likes") or 0)})
    return out


def hits(done: list[dict]) -> list[dict]:
    """Videos strangers clearly wanted: twice the usual views of their type, or 3+ new subscribers at 1.2 or more per 1,000 views.
    The queue writer follows their PULL with another true story (CLAUDE.md FOLLOW THE HITS, 2026-12-29)."""
    out = []
    for short in (True, False):
        part = [r for r in done if r["short"] == short and r["views"]]
        if len(part) < 5:
            continue
        usual = stat.median(r["views"] for r in part)
        for r in part:
            per = 1000 * (r["subs"] or 0) / r["views"]
            if r["views"] >= 2 * usual or ((r["subs"] or 0) >= 3 and per >= 1.2):
                out.append(r | {"times": round(r["views"] / usual, 1), "per1000": round(per, 1)})
    return sorted(out, key=lambda r: (-(r["subs"] or 0), -r["times"]))


def digest() -> int:
    from . import promote, uploader
    videos = promote.channel(uploader.service())[1]
    snap(videos)
    done = rows(videos)
    chan = _load(settings.ROOT / "logs" / "critic" / "channel.json", {})
    out = ["# Lessons from our own videos", "",
           f"Written by `ytauto/learn.py` every day at 11:30 IST; last {datetime.now(settings.TZ):%d %b %Y, %H:%M}. Do not edit by hand.",
           "**Sure** = enough videos on both sides: follow it. **Hint** = few videos: use it only to choose between two equal ideas.",
           "About 1 video in 5 may try something new on purpose. Hard rules in CLAUDE.md always win.", ""]
    for kind, short in (("Full videos", False), ("Shorts", True)):
        part = [r for r in done if r["short"] == short]
        judged = [r for r in part if r["views48"] is not None]
        out += [f"## {kind} ({len(part)} public, {len(judged)} old enough to compare at 48 hours)", ""]
        got = lessons(judged)
        for x in got[:12]:
            verb = "more" if x["ratio"] > 1 else "fewer"
            times = x["ratio"] if x["ratio"] > 1 else round(1 / max(x["ratio"], .01), 2)
            out.append(f"- **{'Sure' if x['sure'] else 'Hint'}:** {x['what']} = {x['value']}: {times}x {verb} views after 48 h "
                       f"({x['n']} videos against {x['others']}).")
        if not got:
            out.append("- No clear difference yet.")
        out += ["", "| Video | 48 h views | now | clicked (all) | clicked on home page | watched | new subscribers |", "|---|---|---|---|---|---|---|"]
        for r in sorted(part, key=lambda r: -r["views"])[:25]:
            f = lambda x, u="": "-" if x is None else f"{x:.1f}{u}" if isinstance(x, float) else f"{x}{u}"  # noqa: E731
            out.append(f"| {r['title'].replace('|', ' ')} | {f(r['views48'])} | {r['views']} | {f(r['ctr'], '%')} | {f(r['home'], '%')} | {f(r['watched'], '%')} | {f(r['subs'])} |")
        out.append("")
    out += ["## Hits to follow (the same pull, another true story)", ""]
    out += [f"- {r['title']} ({'Short' if r['short'] else 'full video'}): {r['views']} views, {r['times']}x the usual, {r['subs'] or 0} new subscribers "
            f"({r['per1000']} per 1,000 views)" for r in hits(done)[:6]] or ["- None yet."]
    out += ["", "## Thumbnail test: simple (one picture, name, one question) against full", "", *thumb_test(done), ""]
    if chan.get("gaps"):
        out += ["## Going wrong now (against EXPECTED_OUTPUT.md)", ""] + [f"- {g['gap']}. Fix: {g['next_step']}" for g in chan["gaps"][:8]] + [""]
    LESSONS.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print("\n".join(out))
    return 0


def next_hour(state: dict | None = None, res: dict | None = None) -> tuple[int, int]:
    """The publish time of the next full video (epsilon-greedy on views after 48 h)."""
    if state is None:
        from . import autopublish
        state = autopublish.load()
    res = _load(RESULTS, {}) if res is None else res
    used = [datetime.fromisoformat(r["publish_at"]) for r in state.values() if r.get("publish_at") and r["status"] in ("scheduled", "published")]
    count = {h: sum((t.hour, t.minute) == h for t in used) for h in HOURS}
    if count[HOURS[0]] < FIRST:
        return HOURS[0]
    if count[HOURS[1]] < MIN_N:
        return HOURS[1] if len(used) % 2 == 0 else HOURS[0]
    got = {h: [res[v]["marks"]["48h"]["views"] for v, r in state.items() if r.get("publish_at") and "48h" in res.get(v, {}).get("marks", {})
               and (lambda t: (t.hour, t.minute))(datetime.fromisoformat(r["publish_at"])) == h] for h in HOURS}
    if min(map(len, got.values())) < MIN_N:
        return HOURS[0]
    best = max(HOURS, key=lambda h: stat.median(got[h]))
    return next(h for h in HOURS if h != best) if len(used) % EXPLORE == 0 else best


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    return digest()


if __name__ == "__main__":
    sys.exit(main())
