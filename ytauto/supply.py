"""Always enough videos on the way (owner 2026-12-25: "figure out a way for daily uploading 1 + 4 shorts").

    python -m ytauto.supply need     # exit 0 = a script must be released (only the standard library + requests needed)
    python -m ytauto.supply line     # the queued scripts, in the order they will be released
    python -m ytauto.supply run      # release it / render again what lost Shorts to the upload limit (watchdog.yml, hourly)

One full video goes public a day. This keeps AHEAD of them scheduled, being made or waiting, whatever the nightly writer does: it
moves the best queued script to the first free boards/<date>.json and gives it a slot in data/pending_clips/. The nightly writer
finds its date taken and stops. The date in the name is only a name: publishing takes the next free 18:00.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path

from . import autopublish, manager, picks, settings

ROOT = settings.ROOT
STATE = ROOT / "data" / "supply.json"      # {"released": {board: day it was released}, "again": [video ids rendered again]}
AHEAD, MAX_NAMES = 3, 4
RETRY_S = 6 * 3600                         # the upload limit is a rolling one


def _load(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _holds() -> list[dict]:
    return [_load(f, {}) for f in sorted((ROOT / "data" / "pending_clips").glob("20??-??-??.json"))]


def running() -> int:
    """1 while a video is being made or checked."""
    for w in ("render.yml", "publish.yml"):
        r = subprocess.run(["gh", "run", "list", "-w", w, "-L", "10", "--json", "status"], capture_output=True, text=True, encoding="utf-8",
                           timeout=60, cwd=ROOT)
        if any(x["status"] != "completed" for x in json.loads(r.stdout or "[]")):
            return 1
    return 0


def ahead(state: dict, holds: list[dict], busy: int, now: datetime) -> int:
    return busy + len(holds) + sum(r["status"] == "scheduled" and datetime.fromisoformat(r["publish_at"]) > now for r in state.values())


def free_name(now: datetime, taken: set[str]) -> str | None:
    """The first free day name, from the running evening cycle on (CLAUDE.md: it starts at 14:00 for this formula)."""
    day = (now - timedelta(hours=14)).date()
    return next((str(day + timedelta(days=k)) for k in range(MAX_NAMES) if str(day + timedelta(days=k)) not in taken), None)


def wishes(today: date, w: dict | None = None) -> tuple[list[str], set[str], bool]:
    """data/owner_order.json, what the owner said yes to on 2026-12-29: (first of all, held back today, two of three videos are space)."""
    w = _load(ROOT / "data" / "owner_order.json", {}) if w is None else w
    return (list(w.get("first") or []), {s for s, until in (w.get("hold") or {}).items() if str(today) < until},
            str(today) < str(w.get("space_two_of_three_until") or ""))


def last_of(cats: list[str], two: bool) -> str:
    """The category the next video should not have. Two of three = one space video may follow another, never a third."""
    last = cats[-1] if cats else ""
    return "" if two and last == "space" and cats[-2:-1] != ["space"] else last


def lead(first: list[str], queue: dict[str, dict], cats: list[str], two: bool, picked: set[str]) -> list[str]:
    """2026-12-30: eight picks of the owner at once would push out his "two of three videos are space". Until that day ends the waiting space
    scripts go before his picks, except after two space videos in a row. No space script waiting = his picks come at once."""
    i = next((n for n, s in enumerate(first) if s in picked), None)
    if not two or i is None or cats[-2:] == ["space", "space"]:
        return list(first)
    space = [Path(k).stem for k, b in sorted(queue.items(), key=lambda x: x[1].get("queue_order", 99)) if b.get("category") == "space"]
    return first[:i] + [s for s in space if s not in first[:i]] + [s for s in first[i:] if s not in space]


def _cats() -> list[str]:
    """Categories of the last two released scripts."""
    return [_load(f, {}).get("category", "") for f in sorted((ROOT / "boards").glob("20??-??-??.json"))[-2:]]


def order(queue: dict[str, dict], clips: dict[str, dict], last_category: str, first: list[str] = ()) -> list[str]:
    """The growth manager's picks, then scripts whose clips are ready, then the FOCUS stories ("focus" in the board, owner 2026-12-29),
    then another category than the last video, then queue_order. Ready comes first so that no day stays empty.
    Half-made clips do not count (2026-12-25: they put a far-away topic before the local places, which get the most views)."""
    def key(rel: str):
        b, c = queue[rel], clips.get(rel, {})
        slug = Path(rel).stem
        # 2026-12-29: a remake of an old video has its clips by nature; "ready first" put Lepakshi and Ramappa before every new true and ISRO
        # story, the ones that bring followers. A released story still gets its clips (due boards first), and 3 videos are on the way meanwhile.
        ready = c.get("ready") and not b.get("remake")
        return (first.index(slug) if slug in first else len(first), not ready, not b.get("focus"), b.get("category") == last_category, b.get("queue_order", 99))
    return sorted(queue, key=key)


def line() -> list[str]:
    """Every queued script in the order it will be released. The first pictures and the paid clips follow it too (2026-12-25: they went by
    alphabet and by queue_order, so Voyager and Sangameswaram, next in line, had no clip at all)."""
    boards = ROOT / "boards"
    queue = {f.relative_to(ROOT).as_posix(): _load(f, {}) for f in (boards / "queue").glob("*.json")}
    clips = _load(ROOT / "data" / "clip_status.json", {}).get("boards", {})
    _, held, two = wishes(datetime.now(settings.TZ).date())
    cats, out = _cats(), []
    first, picked = manager.first_slugs(), set(picks.slugs())
    while queue:
        free = {k: b for k, b in queue.items() if Path(k).stem not in held} or queue      # held ones stand at the very end
        rel = order(free, clips, last_of(cats, two), lead(first, free, cats, two, picked))[0]
        cats.append(queue.pop(rel).get("category", ""))
        out.append(rel)
    return out


def _head(title: str) -> str:
    return title.split("|")[0].strip()


def release(now: datetime) -> str | None:
    boards = ROOT / "boards"
    days = sorted(f.stem for f in boards.glob("20??-??-??.json"))
    name = free_name(now, set(days))
    if not name:
        print("[supply] enough names are taken already")
        return None
    done = {_head(r["title"]) for r in autopublish.load().values() if r["status"] in ("scheduled", "published")}
    done |= {_head(_load(ROOT / h.get("storyboard", ""), {}).get("title", "")) for h in _holds()}
    queue = {f.relative_to(ROOT).as_posix(): _load(f, {}) for f in (boards / "queue").glob("*.json")}
    queue = {k: b for k, b in queue.items() if b and _head(b.get("title", "")) not in done and len(b.get("claims") or []) >= 15}
    _, held, two = wishes(now.date())
    queue = {k: b for k, b in queue.items() if Path(k).stem not in held}
    last = last_of(_cats(), two)
    first = lead(manager.first_slugs(), queue, _cats(), two, set(picks.slugs()))
    for rel in order(queue, _load(ROOT / "data" / "clip_status.json", {}).get("boards", {}), last, first):
        r = subprocess.run([sys.executable, "-m", "ytauto.writer", rel], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        if r.returncode or not r.stdout.startswith("OK"):
            print(f"[supply] {rel} is not ready: {(r.stdout or r.stderr).strip()[:200]}")
            continue
        new = f"boards/{name}.json"
        (ROOT / rel).rename(ROOT / new)
        from . import clip_status
        slots = [float(h.get("not_before") or 0) for h in _holds()]
        at = max(now.timestamp(), max(slots, default=0) + clip_status.GAP_S if slots else 0)
        if Path(rel).stem in manager.timely_slugs():
            at = now.timestamp()        # a timely story is made next
        clip_status._hold_file(new).write_text(json.dumps({
            "storyboard": new, "since": now.timestamp(), "not_before": at, "why": "released by the supply keeper"}) + "\n", encoding="utf-8")
        st = _load(STATE, {})
        st.setdefault("released", {})[new] = f"{now:%Y%m%d}"
        STATE.write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")
        print(f"[supply] released {rel} as {new}")
        return new
    print("[supply] no queued script can be released")
    return None


def lost_shorts(state: dict, again: list[str]) -> list[str]:
    """Videos that failed ONLY because fewer than 4 Shorts were uploaded: nothing in the script needs a repair."""
    few = {autopublish.FEW.format(n) for n in range(autopublish.SHORTS)}
    return [v for v, r in state.items() if r["status"] == "failed" and r.get("board") and v not in again and len(r.get("problems") or []) == 1
            and r["problems"][0] in few]


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["line"]:
        print("\n".join(line()))
        return 0
    now, state, st = datetime.now(settings.TZ), autopublish.load(), _load(STATE, {})
    if os.getenv("AUTO_PUBLISH") == "false":
        print("[supply] publishing is switched off")
        return 1
    n, lost = ahead(state, _holds(), running(), now), lost_shorts(state, st.get("again", []))
    print(f"[supply] {n} videos on the way, {AHEAD} wanted" + (f"; Shorts missing: {lost}" if lost else ""))
    if sys.argv[1:] == ["need"]:
        return 0 if n < AHEAD or lost else 1
    from . import clip_status
    for v in lost:
        clip_status._hold_file(state[v]["board"]).write_text(json.dumps({
            "storyboard": state[v]["board"], "since": time.time(), "not_before": time.time() + RETRY_S, "rerender": True,
            "why": "fewer than 4 Shorts were uploaded"}) + "\n", encoding="utf-8")
        st.setdefault("again", []).append(v)
        STATE.write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")
    if n + len(lost) < AHEAD:
        release(now)              # one an hour is enough
    return 0


if __name__ == "__main__":
    sys.exit(main())
