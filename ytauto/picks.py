"""The owner picks the topic (2026-12-26: "from tomorrow send me a mail for selecting topics; I will pick one or enter a small title, you work on that").

    python -m ytauto.picks prepare     # picks.yml, every day from 11:30 IST: choose today's topics -> data/picks/<date>.topics.json
    python -m ytauto.picks mail        # after that file is on GitHub: send the mail, once
    python -m ytauto.picks open        # for the script writer: his choices that have no script yet, oldest first

The mail's button opens web/public/pick.html; his tap (or his own title) becomes data/picks/<date>.choice.json. The script for it is
boards/queue/<slug>.json with "pick_of": "<date>" and is released before every other one. No choice = the channel goes on by itself."""

from __future__ import annotations

import html
import json
import re
import sys
from datetime import datetime

from . import settings

DIR = settings.ROOT / "data" / "picks"
POOL = DIR / "pool.json"
A_DAY, LOW = 8, 24                # topics per mail; the pool is low under this many new ones


def _read(p, default=None):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def _write(p, d) -> None:
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def choose(topics: list[dict], taken: set[str], n: int = A_DAY) -> list[dict]:
    """New ones first in the pool's order, then the ones offered longest ago (so no mail is ever empty); never one he already took."""
    left = sorted((t for t in topics if t["id"] not in taken), key=lambda t: t["offered"][-1] if t["offered"] else "")
    out: list[dict] = []
    while left and len(out) < n:          # a mix in every mail (owner, same day): the kind this mail has least of, among equally fresh ones
        age = left[0]["offered"][-1:]
        same = [t for t in left if t["offered"][-1:] == age]
        t = min(same, key=lambda t: sum(o.get("kind") == t.get("kind") for o in out))
        out.append(t)
        left.remove(t)
    return out


def choices() -> dict[str, dict]:
    return {f.name[:10]: _read(f) for f in sorted(DIR.glob("20??-??-??.choice.json"))}


def boards() -> dict[str, str]:
    """day of the choice -> its script, wherever that is now"""
    out = {}
    for f in [*(settings.ROOT / "boards").glob("20??-??-??.json"), *(settings.ROOT / "boards" / "queue").glob("*.json")]:
        try:
            if d := json.loads(f.read_text(encoding="utf-8")).get("pick_of"):
                out[d] = f.relative_to(settings.ROOT).as_posix()
        except (ValueError, AttributeError):
            continue
    return out


def made() -> set[str]:
    """Pool topics that have a script already, also one the writer chose by itself: its slug (file name or clip_board) is the topic's id."""
    out = set()
    for f in [*(settings.ROOT / "boards").glob("20??-??-??.json"), *(settings.ROOT / "boards" / "queue").glob("*.json")]:
        try:
            out |= {f.stem, str(json.loads(f.read_text(encoding="utf-8")).get("clip_board") or "")}
        except (ValueError, AttributeError):
            continue
    return out


def waiting() -> dict[str, dict]:
    done = boards()
    return {d: c for d, c in choices().items() if d not in done and not c.get("cannot")}


def slugs() -> list[str]:
    """His queued scripts, oldest choice first: released before everything else."""
    return [re.sub(r".*/|\.json$", "", p) for _, p in sorted(boards().items()) if "/queue/" in p]


def prepare(now: datetime) -> bool:
    f = DIR / f"{now:%Y-%m-%d}.topics.json"
    if f.exists():
        print("[picks] today's topics are there already")
        return False
    pool = _read(POOL)
    got = choose(pool["topics"], made() | {(c.get("topic") or {}).get("id", "") for c in choices().values()})
    if not got:
        raise RuntimeError("no topic left to offer")
    for t in got:
        t["offered"] = (t["offered"] + [f"{now:%Y-%m-%d}"])[-5:]
    _write(POOL, pool)
    _write(f, {"date": f"{now:%Y-%m-%d}", "mailed": "", "topics": [{k: t[k] for k in ("id", "title_en", "title_te", "why", "found")} for t in got]})
    print(f"[picks] {len(got)} topics, {sum(not t['offered'] for t in pool['topics'])} new ones left")
    return True


def mail_html(d: dict, link: str, mine: list[str]) -> str:
    rows = "".join(f"<li style='margin-bottom:14px'><b style='font-size:17px'>{html.escape(t['title_en'])}</b><br>{html.escape(t['why'])}"
                   f"<br><span style='color:#777;font-size:13px'>On YouTube: {html.escape(t['found'])}</span></li>" for t in d["topics"])
    going = f"<p style='color:#555;font-size:14px'><b>Your earlier picks being made:</b> {html.escape('; '.join(mine))}</p>" if mine else ""
    from .notify import _button
    return (f"<h2>Which video should we make?</h2><p>{_button(link, 'Pick a topic, or type your own', '#30A46C')}</p>"
            f"<ol style='padding-left:20px'>{rows}</ol><p>{_button(link, 'Pick a topic, or type your own', '#30A46C')}</p>{going}"
            "<p style='color:#777;font-size:13px'>Your pick is written next. A new script needs a few hours, and videos that are already waiting go out before it. "
            "If you pick nothing, the channel goes on by itself.</p>")


def mail(now: datetime) -> bool:
    f = DIR / f"{now:%Y-%m-%d}.topics.json"
    d = _read(f)
    if not d or d.get("mailed"):
        print("[picks] nothing to mail")
        return False
    from . import notify
    link = f"{notify._base()}/pick.html?d={d['date']}&k={notify.sign('pick:' + d['date'])}"
    notify.send(f"Pick the next video: {len(d['topics'])} topics, or type your own", mail_html(d, link, [title(c) for c in waiting().values()]))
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
        new = sum(not t["offered"] for t in _read(POOL)["topics"])
        print(f"new topics in the pool: {new}" + (" (LOW: add 8)" if new < LOW else ""))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
