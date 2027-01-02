"""Extra Shorts: strong moments of full videos that are already public and were never cut (owner 2026-12-29: "goal is 2k followers").

    python -m ytauto.extra cut <folder of the artifact video-N> <N>   # extrashorts.yml, on GitHub: writes output/extra/*.mp4 + list.json
    python -m ytauto.extra post                                       # promote.yml, hourly: uploads the next one that was looked at

Why: ISRO and space Shorts brought 12 subscribers from 8,400 views, the most watched temple ones 5 from 6,600 (29 Dec 2026).
The list is data/extra_shorts.json. "ok": true = its pictures were looked at by a person; without it the cutting job's own look must have found
nothing wrong. At most PER_DAY a day, at hours the daily video's own Shorts never use, never the same title twice.
Owner 2026-12-29: "do more than 8 and post on both facebook and youtube": 6 extra + the daily 4 = 10 a day, all on the Page too (facebook.py).
New videos bring their own: `more_shorts` in the board (same form as `shorts`) joins the list by itself once the full video is public.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

from . import settings, shorts

LIST = settings.ROOT / "data" / "extra_shorts.json"
# IST; the daily ones are 13:00, 16:00, 19:30, 21:00 (autopublish.SHORTS_AT). No morning hours since 2027-01-02: of the 12 extra Shorts at 07:00, 08:30
# and 10:30 one passed 100 views in its first day (middle one 38), of the 12 from 11:45 on ten did (middle one 423). Same pool of videos.
SLOTS = [(11, 45), (12, 30), (14, 30), (15, 15), (17, 0), (20, 15)]
PER_DAY = 6
# A cut made by a GitHub run older than this is made again before it is uploaded (run numbers only grow): until
# 2026-12-31 the cut shaved the first word off a Short that began on a plain cut.
# 2027-01-02: raised again, so that every waiting Short gets its Facebook copy (FOLLOW instead of SUBSCRIBE).
RECUT_FROM = 53312504449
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
        if item["number"] != number or item.get("cut_run") or item.get("video_id"):
            continue
        got = shorts.ranges({**board, "shorts": [spec(item, board["beats"])] * shorts.WANT}, props)   # full list: no automatic ones added
        if not got:
            print(f"[extra] too short: {item['title']}")
            made.append({"hook": hook(item["title"]), "wrong": [{"why": "shorter than 15 seconds"}]})      # said once, never cut again
            continue
        r = {**got[0], "n": k}
        f = shorts.cut(final, r, out / f"extra_{k}.mp4", work, props, None, str(board.get("title") or ""))
        shorts.page_copy(f, final, r, work, props, None, str(board.get("title") or ""))
        made.append({"hook": hook(item["title"]), "file": f.name, "seconds": round(r["end"] - r["start"], 1),
                     "title": shorts.upload_title(r, board), "description": shorts.description(r, board, f"https://youtu.be/{item['full']}"),
                     "tags": board.get("tags") or []})
        if not item.get("ok"):
            s = spec(item, board["beats"])
            said = " ".join(b.get("narration_roman") or b["narration"] for b in board["beats"][s["from"]:s["to"] + 1])
            made[-1]["wrong"] = _wrong(f, made[-1], str(board.get("topic") or ""), said, work)
        print(made[-1]["file"], made[-1]["seconds"], made[-1]["title"])
    (out / "list.json").write_text(json.dumps(made, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if made else 1


def _wrong(f: Path, m: dict, topic: str, said: str, work: Path) -> list[dict]:
    """The publisher's own look, a picture every 5 seconds. No answer = nothing found: every picture of the full video was checked before.
    It gets the spoken words (2026-12-29: with the title alone it refused the mangoes of "a season, like mangoes")."""
    from . import autopublish
    try:
        return autopublish.look(f, [(s + 0.5, f"about {s} s into a {m['seconds']:.0f} s Short that says: \"{said[:900]}\"")
                                       for s in range(0, int(m["seconds"]) - 1, 5)], topic, work) or []
    except Exception as exc:  # noqa: BLE001
        print(f"[extra] no look: {type(exc).__name__}")
        return []


def new_items(items: list[dict], videos: dict[str, dict], boards: dict[str, dict]) -> list[dict]:
    """`more_shorts` of public full videos that are not in the list yet."""
    have, out = {hook(i["title"]) for i in items}, []
    for vid, r in videos.items():
        b = boards.get(r.get("board") or "") or {}
        if r["status"] != "published" or not r.get("run"):
            continue
        for s in b.get("more_shorts") or []:
            # more than half of it is already a daily Short of this video: the same scene twice (lost-chandrayaan-1, 30 Dec 2026)
            if any(2 * (min(s["to"], x["to"]) - max(s["from"], x["from"]) + 1) > s["to"] - s["from"] + 1 for x in b.get("shorts") or []):
                continue
            if hook(s["title"]) in have or not 0 <= s["from"] <= s["to"] < len(b["beats"]) or s["to"] - s["from"] > 12:
                continue
            have.add(hook(s["title"]))
            out.append({"title": s["title"], "number": str(r["number"]), "run": str(r["run"]), "full": vid, "comment": s.get("comment", ""),
                        "first": b["beats"][s["from"]]["narration"].strip(), "last": b["beats"][s["to"]]["narration"].strip()})
    return out


def record(videos: list[dict]) -> dict[str, int]:
    """Per full video: 1 = its Shorts die, -1 = they do well, nothing = not known. 2 Jan 2027: 12 of the 13 Shorts with 0-22 views came from three
    stories (Nagarwala, Barbarika, Gandikota), while all six of Sangameswaram got 428-1,160 on the same days and hours (shuffled 20,000 times: p = 0.00005).
    One hit saves a story: the same evening Gandikota had 5, 6, 16, 19 and then 1,218 views (its canyon)."""
    seen: dict[str, list[int]] = {}
    for v in videos:
        full = re.search(r"youtu\.be/([\w-]{11})", v["snippet"].get("description", ""))
        at = datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00")).astimezone(settings.TZ)
        if full and v["public"] and v["short"] and v["age_h"] >= 6 and (at.hour, at.minute) >= (11, 45):   # mornings are weak for every story
            seen.setdefault(full[1], []).append(v["views"])
    out = {}
    for full, n in seen.items():
        alive = sum(x >= 100 for x in n) / len(n)
        if len(n) >= 3 and not (alive <= 0.25 and max(n) >= 1000) and (alive <= 0.25 or alive >= 0.8 and sorted(n)[len(n) // 2] >= 400):
            out[full] = 1 if alive <= 0.25 else -1
    return out


def mix(items: list[dict], known: dict[str, int] | None = None) -> list[dict]:
    """The waiting ones take turns between the full videos, the newest video first: never six of one story on one day.
    `known` (see record): a story whose Shorts die waits behind all others, a proven one moves up one rank."""
    known = known or {}
    done, wait = [i for i in items if i.get("video_id")], [i for i in items if not i.get("video_id")]
    turn, keyed = {}, []
    for i in wait:
        turn[i["full"]] = turn.get(i["full"], -1) + 1
        keyed.append((turn[i["full"]], -int(i["number"]), i))
    # "rank" 0 = a rescue, a loss, a person; 2 = an explanation or a description (legends 900-1,300 views, a "how it works" one 98); none = 1
    return done + [i for _, _, i in sorted(keyed, key=lambda k: (known.get(k[2]["full"]) == 1, max(0, k[2].get("rank", 1) + min(0, known.get(k[2]["full"], 0))), *k[:2]))]


def _gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, encoding="utf-8", timeout=240).stdout


def _files(run: str, number: str) -> list[dict]:
    with tempfile.TemporaryDirectory() as d:
        _gh("run", "download", str(run), "-n", f"extra-{number}", "-D", d)
        return json.loads((Path(d) / "list.json").read_text(encoding="utf-8"))


def refill(items: list[dict], now: datetime) -> list[dict]:
    """New moments join the list, uncut ones are sent to extrashorts.yml, finished cuts are found again."""
    from . import autopublish
    st = autopublish.load()
    boards = {r["board"]: json.loads((settings.ROOT / r["board"]).read_text(encoding="utf-8")) for r in st.values()
              if r.get("board") and (settings.ROOT / r["board"]).exists()}
    if new := new_items(items, st, boards):
        items = mix(items + new)
        print(f"[extra] {len(new)} new moments from {len({i['full'] for i in new})} videos")
    for i in items:
        if not i.get("video_id") and i.get("ok") and int(i.get("cut_run") or RECUT_FROM) < RECUT_FROM:
            for k in ("cut_run", "asked", "tries", "file"):
                i.pop(k, None)
    for number in {i["number"] for i in items if not i.get("cut_run") and not i.get("video_id") and i.get("ok") is not False}:
        mine = [i for i in items if i["number"] == number and not i.get("cut_run") and not i.get("video_id") and i.get("ok") is not False]
        arts = [a for a in json.loads(_gh("api", f"repos/{{owner}}/{{repo}}/actions/artifacts?name=extra-{number}&per_page=5"))["artifacts"] if not a["expired"] and a["workflow_run"]["id"] >= RECUT_FROM]
        if arts:
            run = max(arts, key=lambda a: a["created_at"])["workflow_run"]["id"]
            made = {m["hook"]: m for m in _files(run, number)}
            for i in mine:
                if m := made.get(hook(i["title"])):
                    i["cut_run"] = str(run)
                    if not i.get("ok"):
                        i["ok"] = not m.get("wrong")
                        if m.get("wrong"):
                            i["why"] = str(m["wrong"][0].get("why"))[:200]
                            print(f"[extra] stays back: {i['title']}: {i['why']}")
        left = [i for i in mine if not i.get("cut_run")]
        asked = max((i.get("asked", "") for i in left), default="")
        if left and (not asked or now - datetime.fromisoformat(asked) > timedelta(hours=6)) and max(i.get("tries", 0) for i in left) < 3:
            _gh("workflow", "run", "extrashorts.yml", "-f", f"number={number}", "-f", f"run={left[0]['run']}")
            for i in left:
                i.update(asked=now.isoformat(timespec="minutes"), tries=i.get("tries", 0) + 1)
            print(f"[extra] cutting {len(left)} moments of video {number}")
    return items


def post() -> int:
    from . import autopublish, promote, uploader
    items, now = load(), datetime.now(settings.TZ)
    try:
        items = refill(items, now)
    except (subprocess.SubprocessError, OSError, ValueError, KeyError) as exc:   # GitHub did not answer: post what is ready, look again in an hour
        print(f"[extra] refill later: {type(exc).__name__}")
    yt = uploader.service()
    videos = promote.channel(yt)[1]
    items = mix(items, record(videos))
    save(items)
    item = next((i for i in items if i.get("ok") and i.get("cut_run") and not i.get("video_id")), None)
    today = sum(1 for i in items if str(i.get("uploaded", "")).startswith(str(now.date())))
    at = free_slot(items, now)
    if not item or today >= PER_DAY or not at or at > now + timedelta(hours=40):
        print("[extra] nothing to upload now")
        return 0
    twin = next((v for v in videos if v["short"] and hook(v["snippet"]["title"]) == hook(item["title"])), None)
    if twin:                         # an upload whose note was lost: never a second copy
        vid = twin["id"]
    else:
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["gh", "run", "download", str(item["cut_run"]), "-n", f"extra-{item['number']}", "-D", d], check=True, timeout=240)
            m = next(x for x in json.loads((Path(d) / "list.json").read_text(encoding="utf-8")) if x["hook"] == hook(item["title"]))

            class Log:
                event = staticmethod(lambda step, msg, **k: print(f"[{step}] {msg}"))
            vid = uploader.upload(Path(d) / m["file"], None, title=item.get("upload_title") or m["title"], description=m["description"], tags=m["tags"], synthetic=True, log=Log, notify=False)["video_id"]
            item["file"] = m["file"]
    item.update(video_id=vid, uploaded=now.isoformat(timespec="minutes"), publish_at=at.isoformat())
    save(items)
    autopublish._schedule(yt, vid, at)
    print(f"[extra] {vid} goes public {at:%a %d %b %H:%M} IST")
    return 0


if __name__ == "__main__":
    raise SystemExit(cut(*sys.argv[2:4]) if sys.argv[1:2] == ["cut"] else post())
