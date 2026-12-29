"""Extra Shorts: strong moments of full videos that are already public and were never cut (owner 2026-12-29: "goal is 2k followers").

    python -m ytauto.extra cut <folder of the artifact video-N> <N>   # extrashorts.yml, on GitHub: writes output/extra/*.mp4 + list.json
    python -m ytauto.extra post                                       # promote.yml, hourly: uploads the next one that was looked at

Why: ISRO and space Shorts brought 12 subscribers from 8,400 views, the most watched temple ones 5 from 6,600 (29 Dec 2026).
The list is data/extra_shorts.json. "ok": true = its pictures were looked at; nothing goes up without it. At most PER_DAY a day, at
hours the daily video's own Shorts never use, never the same title twice.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

from . import settings, shorts

LIST = settings.ROOT / "data" / "extra_shorts.json"
SLOTS = [(8, 30), (10, 30)]          # IST; the daily ones are 13:00, 16:00, 19:30, 21:00 (autopublish.SHORTS_AT)
PER_DAY = 2
hook = lambda t: t.split("|")[0].replace("#Shorts", "").strip()  # noqa: E731


def load() -> list[dict]:
    return json.loads(LIST.read_text(encoding="utf-8")) if LIST.exists() else []


def save(items: list[dict]) -> None:
    LIST.write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def spec(item: dict, beats: list[dict]) -> dict:
    """Its lines in THIS render (found by their words: a line added later moves the numbers)."""
    at = lambda s: next(i for i, b in enumerate(beats) if b["narration"].strip() == s.strip())  # noqa: E731
    a, b = at(item["first"]), at(item["last"])
    if not 0 <= b - a <= 12:
        raise ValueError(f"wrong lines for {item['title']}")
    return {"from": a, "to": b, "title": item["title"]}


def free_slot(items: list[dict], now: datetime) -> datetime | None:
    """The next free hour from an hour on, or None when PER_DAY are waiting for that day already."""
    taken = {datetime.fromisoformat(i["publish_at"]) for i in items if i.get("publish_at")}
    for d in range(3):
        day = (now + timedelta(days=d)).replace(minute=0, second=0, microsecond=0)
        for h, m in SLOTS[:PER_DAY]:
            t = day.replace(hour=h, minute=m)
            if t >= now + timedelta(hours=1) and t not in taken:
                return t
    return None


def pairs() -> list[tuple[str, str, str]]:
    """(Short, its full video, time) for every extra one that was uploaded: autopublish.to_connect."""
    return [(i["video_id"], i["full"], i["publish_at"]) for i in load() if i.get("video_id")]


def cut(folder: str, number: str) -> int:
    src = Path(folder)
    final = next(src.rglob("final_video.mp4"))
    board = json.loads(next(src.rglob("storyboard.built.json")).read_text(encoding="utf-8"))
    props = json.loads(next(src.rglob("motion.props.json")).read_text(encoding="utf-8"))
    out, work = settings.ROOT / "output" / "extra", settings.WORK / "extra"
    out.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)
    made = []
    for k, item in enumerate(load(), 1):
        if item["number"] != number:
            continue
        got = shorts.ranges({**board, "shorts": [spec(item, board["beats"])] * shorts.WANT}, props)   # full list: no automatic ones added
        if not got:
            print(f"[extra] too short: {item['title']}")
            continue
        r = {**got[0], "n": k}
        f = shorts.cut(final, r, out / f"extra_{k}.mp4", work, props, None, str(board.get("title") or ""))
        made.append({"hook": hook(item["title"]), "file": f.name, "seconds": round(r["end"] - r["start"], 1),
                     "title": shorts.upload_title(r, board), "description": shorts.description(r, board, f"https://youtu.be/{item['full']}"),
                     "tags": board.get("tags") or []})
        print(made[-1]["file"], made[-1]["seconds"], made[-1]["title"])
    (out / "list.json").write_text(json.dumps(made, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if made else 1


def post() -> int:
    from . import autopublish, promote, uploader
    items, now = load(), datetime.now(settings.TZ)
    item = next((i for i in items if i.get("ok") and i.get("cut_run") and not i.get("video_id")), None)
    today = sum(1 for i in items if str(i.get("uploaded", "")).startswith(str(now.date())))
    at = free_slot(items, now)
    if not item or today >= PER_DAY or not at or at > now + timedelta(hours=40):
        print("[extra] nothing to upload now")
        return 0
    yt = uploader.service()
    twin = next((v for v in promote.channel(yt)[1] if v["short"] and hook(v["snippet"]["title"]) == hook(item["title"])), None)
    if twin:                         # an upload whose note was lost: never a second copy
        vid = twin["id"]
    else:
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["gh", "run", "download", str(item["cut_run"]), "-n", f"extra-{item['number']}", "-D", d], check=True, timeout=240)
            m = next(x for x in json.loads((Path(d) / "list.json").read_text(encoding="utf-8")) if x["hook"] == hook(item["title"]))

            class Log:
                event = staticmethod(lambda step, msg, **k: print(f"[{step}] {msg}"))
            vid = uploader.upload(Path(d) / m["file"], None, title=item.get("upload_title") or m["title"], description=m["description"], tags=m["tags"], synthetic=True, log=Log)["video_id"]
    item.update(video_id=vid, uploaded=now.isoformat(timespec="minutes"), publish_at=at.isoformat())
    save(items)
    autopublish._schedule(yt, vid, at)
    print(f"[extra] {vid} goes public {at:%a %d %b %H:%M} IST")
    return 0


if __name__ == "__main__":
    raise SystemExit(cut(*sys.argv[2:4]) if sys.argv[1:2] == ["cut"] else post())
