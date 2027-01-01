"""The owner picks the topic (2026-12-26: "from tomorrow send me a mail for selecting topics; I will pick one or enter a small title, you work on that").

    python -m ytauto.picks prepare     # picks.yml, every day from 11:30 IST: choose today's topics -> data/picks/<date>.topics.json
    python -m ytauto.picks mail        # after that file is on GitHub: send the mail, once
    python -m ytauto.picks open        # for the script writer: his choices that have no script yet, oldest first

The mail's button opens web/public/pick.html; his tap (or his own title) becomes data/picks/<date>.choice.json. The script for it is
boards/queue/<slug>.json with "pick_of": "<date>:<id>" and is released before every other one. No choice = the channel goes on by itself."""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from datetime import datetime

from . import settings

DIR = settings.ROOT / "data" / "picks"
POOL = DIR / "pool.json"
CLICKS = {"body": 2, "person": 2, "animal": 2, "mystery": 2}   # above normal on 80 Telugu channels (27 Dec); owner 27 Dec and again 1 Jan: "send more topics like this"
A_DAY, LOW, SIMILAR = 12, 27, 3               # topics per mail; the pool is low under this many new ones OF THE CLICKS KINDS (1 Jan: 30 new ones were left, 13 of them what-ifs and no mystery)


def _read(p, default=None):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def _write(p, d) -> None:
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def choose(topics: list[dict], taken: set[str], n: int = A_DAY, taste: dict[str, int] | None = None, score: dict[str, int] | None = None, more: set[str] | None = None, extra: dict[str, int] | None = None) -> list[dict]:
    """Only topics he has NEVER seen (owner 2026-12-27), in the pool's order. First up to half a mail of stories written to be like the ones he marked "More like
    this" (`like` = that topic's id), then a mix of kinds; a kind he wants more of gets up to 2 extra places, and `extra` (CLICKS) comes on top. Within a kind the learned score (ytauto/topic_model.py) goes first, when there is one."""
    left = [t for t in sorted(topics, key=lambda t: -(score or {}).get(t["id"], 50)) if t["id"] not in taken and not t["offered"]]
    out = [t for t in left if t.get("like") in (more or ())][:n // 2]
    left = [t for t in left if t not in out]
    while left and len(out) < n:
        t = min(left, key=lambda t: sum(o.get("kind") == t.get("kind") for o in out) - max(-2, min(2, (taste or {}).get(t.get("kind"), 0))) - (extra or {}).get(t.get("kind"), 0))
        out.append(t)
        left.remove(t)
    return out


def choices() -> dict[str, dict]:
    return {f.name[:10]: _read(f) for f in sorted(DIR.glob("20??-??-??.choice.json"))}


def boards() -> dict[str, str]:
    """his pick ("<day>:<id>") -> its script, wherever that is now"""
    out = {}
    for f in [*(settings.ROOT / "boards").glob("20??-??-??.json"), *(settings.ROOT / "boards" / "queue").glob("*.json")]:
        try:
            if d := json.loads(f.read_text(encoding="utf-8")).get("pick_of"):
                out[d] = f.relative_to(settings.ROOT).as_posix()
        except (ValueError, AttributeError):
            continue
    return out


def learned() -> dict[str, int]:
    """Scores 0-100 of our topics from the cloud training; empty when its own test was not good enough."""
    f = settings.DATA / "topic_model.json"
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
        return d.get("scores", {}) if d.get("use") else {}
    except (OSError, ValueError, AttributeError):
        return {}


def made() -> set[str]:
    """Pool topics that have a script already, also one the writer chose by itself: its slug (file name or clip_board) is the topic's id."""
    out = set()
    for f in [*(settings.ROOT / "boards").glob("20??-??-??.json"), *(settings.ROOT / "boards" / "queue").glob("*.json")]:
        try:
            out |= {f.stem, str(json.loads(f.read_text(encoding="utf-8")).get("clip_board") or "")}
        except (ValueError, AttributeError):
            continue
    return out


def items() -> dict[str, dict]:
    """Every video he asked for, in his order: "<day>:<topic id>", or "<day>:own-<code>" for his own title."""
    out = {}
    for d, c in choices().items():
        for t in c.get("picks") or []:
            out[f"{d}:{t['id']}"] = {"topic": t, "notes": " ".join(x for x in (t.get("notes"), c.get("notes")) if x)}
        # 2026-12-30: "aliens planet that scientists identified" typed into the notes box, with no topic ticked, was dropped without a word
        own, notes = (c["custom"], c.get("notes", "")) if c.get("custom") else ("" if c.get("picks") else (c.get("notes") or "").strip(), "")
        if own:
            out[f"{d}:own-{hashlib.sha1(own.encode()).hexdigest()[:8]}"] = {"custom": own, "notes": " ".join(x for x in (notes, c.get("own_notes")) if x)}
    return out


def waiting() -> dict[str, dict]:
    done, no = boards(), {k for c in choices().values() for k in c.get("cannot") or {}}
    return {k: v for k, v in items().items() if k not in done and k not in no}


def liked() -> tuple[list[dict], list[dict]]:
    """The topics he marked "more like this" and "less like this", newest last."""
    cs = choices().values()
    return [t for c in cs for t in c.get("more") or []], [t for c in cs for t in c.get("less") or []]


def similar_wanted(pool: list[dict]) -> list[str]:
    """Topics he marked "More like this" that have fewer than SIMILAR new stories of their kind of feeling in the pool so far."""
    return [f"{t['id']} ({t['title_en']})" for t in {t["id"]: t for t in liked()[0]}.values() if sum(p.get("like") == t["id"] for p in pool) < SIMILAR]


def taste() -> dict[str, int]:
    more, less = liked()
    out: dict[str, int] = {}
    for t, v in [(t, 1) for t in more] + [(t, -1) for t in less]:
        out[t.get("kind", "")] = out.get(t.get("kind", ""), 0) + v
    return out


def slugs() -> list[str]:
    """His queued scripts, oldest day first and in his own order: released before everything else."""
    at = {k: n for n, k in enumerate(items())}
    return [re.sub(r".*/|\.json$", "", p) for k, p in sorted(boards().items(), key=lambda x: (x[0][:10], at.get(x[0], 99))) if "/queue/" in p]


def prepare(now: datetime) -> bool:
    f = DIR / f"{now:%Y-%m-%d}.topics.json"
    if f.exists():
        print("[picks] today's topics are there already")
        return False
    pool = _read(POOL)
    got = choose(pool["topics"], made() | {t["id"] for c in choices().values() for t in (c.get("picks") or []) + (c.get("less") or [])}, taste=taste(), extra=CLICKS, score=learned(), more={t["id"] for t in liked()[0]})
    if not got:
        raise RuntimeError("no topic left to offer")
    for t in got:
        t["offered"] = (t["offered"] + [f"{now:%Y-%m-%d}"])[-5:]
    _write(POOL, pool)
    _write(f, {"date": f"{now:%Y-%m-%d}", "mailed": "", "topics": [{k: t[k] for k in ("id", "kind", "title_en", "title_te", "why", "found")} for t in got]})
    print(f"[picks] {len(got)} topics, {sum(not t['offered'] for t in pool['topics'])} new ones left")
    return True


def mail_html(d: dict, link: str, mine: list[str]) -> str:
    rows = "".join(f"<li style='margin-bottom:14px'><b style='font-size:17px'>{html.escape(t['title_en'])}</b><br>{html.escape(t['why'])}"
                   f"<br><span style='color:#777;font-size:13px'>On YouTube: {html.escape(t['found'])}</span></li>" for t in d["topics"])
    going = f"<p style='color:#555;font-size:14px'><b>Your earlier picks being made:</b> {html.escape('; '.join(mine))}</p>" if mine else ""
    from .notify import _button
    return (f"<h2>Which videos should we make?</h2><p>{_button(link, 'Choose the videos, or type your own', '#30A46C')}</p>"
            f"<ol style='padding-left:20px'>{rows}</ol><p>{_button(link, 'Choose the videos, or type your own', '#30A46C')}</p>{going}"
            "<p style='color:#777;font-size:13px'>Pick one or more: they are written next, one after the other, in your order. Tap More like this on a topic "
            "and the next mails bring new, similar stories. No topic comes twice. Videos that are already waiting go out first. "
            "If you pick nothing, the channel goes on by itself.</p>")


def mail(now: datetime) -> bool:
    f = DIR / f"{now:%Y-%m-%d}.topics.json"
    d = _read(f)
    if not d or d.get("mailed"):
        print("[picks] nothing to mail")
        return False
    from . import notify
    link = f"{notify._base()}/pick.html?d={d['date']}&k={notify.sign('pick:' + d['date'])}"
    notify.send(f"Pick the next videos: {len(d['topics'])} topics, or type your own", mail_html(d, link, [title(c) for c in waiting().values()]))
    d["mailed"] = now.isoformat(timespec="minutes")
    _write(f, d)
    return True


def title(c: dict) -> str:
    return c.get("custom") or (c.get("topic") or {}).get("title_en", "")


def due(now: datetime) -> bool:
    """Today's mail has not gone out by 11:45 IST (the watchdog asks)."""
    return (now.hour, now.minute) >= (11, 45) and now.hour < 22 and not (_read(DIR / f"{now:%Y-%m-%d}.topics.json") or {}).get("mailed")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    cmd, now = (sys.argv + [""])[1], datetime.now(settings.TZ)
    if cmd == "prepare":
        prepare(now)
    elif cmd == "mail":
        mail(now)
    elif cmd == "open":
        for d, c in waiting().items():
            print(f"{d}: {title(c)}" + (f" | {c['topic']['title_te']}" if c.get("topic") else " (his own title)") + (f" | notes: {c['notes']}" if c.get("notes") else ""))
        more, less = liked()
        pool = _read(POOL)["topics"]
        print("he wants MORE like: " + ("; ".join(t["title_en"] for t in more[-12:]) or "nothing marked yet"))
        if less:
            print("he wants LESS like: " + "; ".join(t["title_en"] for t in less[-12:]))
        for t in similar_wanted(pool):
            print(f"ADD SIMILAR: {SIMILAR} new stories like {t}")
        new = [t for t in pool if not t["offered"]]
        good = sum(t.get("kind") in CLICKS for t in new)
        print(f"new topics in the pool: {len(new)}, {good} of them {', '.join(CLICKS)}" + (" (LOW: add 12, at least 9 of these kinds)" if good < LOW else ""))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
