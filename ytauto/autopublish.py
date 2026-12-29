"""Publishing without the owner (owner 2026-12-24: "from tomorrow don't ask my permission to publish, you only publish").

    python -m ytauto.autopublish check --art DIR [--dry]   # publish.yml, after every render: check the video, then schedule it
    python -m ytauto.autopublish fill                      # promote.yml, hourly: today has no video -> the next finished one moves to today
    python -m ytauto.autopublish after                     # promote.yml, hourly: question comment + "published" mail
    python -m ytauto.autopublish connect [ID ...]          # public Shorts still to connect in Studio; with ids: these are connected now
    python -m ytauto.autopublish status                    # what is planned, public, failed

The full video goes public at 18:00 IST (best hour measured on 450 videos of 14 Telugu channels, 2026-12-24), its Shorts
at 19:30, 21:00 and the next day 13:00, 16:00. YouTube's own scheduler (publishAt) keeps the times, so nothing of ours has
to run at that moment. A video with a failed check is NOT scheduled: it stays private, data/autopublish.json says why, the
14:00 / 22:00 IST routine repairs it and renders it again, up to REPAIRS times; after that the owner gets a mail.
Off switch: repo variable AUTO_PUBLISH=false (the review email with "Yes, publish" comes back).
"""

from __future__ import annotations

import argparse
import difflib
import html
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import settings

STATE = settings.ROOT / "data" / "autopublish.json"
FULL_AT = (18, 0)            # learn.next_hour() tries 19:30 too after 6 videos
SHORTS_AT = [(0, 19, 30), (0, 21, 0), (1, 13, 0), (1, 16, 0)]   # (days after the full video, hour, minute) IST
MIN_SCORE = 70
REPAIRS = 3                                         # owner 2026-12-25: 3 tries to repair a failed video (was 1)
CONNECTED = settings.ROOT / "data" / "connected.json"   # Shorts whose Related video is set (Claude in his Chrome, daily)
SHORTS = 4                                          # owner 2026-12-25: one full video and 4 Shorts, every day
GUARD = settings.ROOT / "data" / "daily_guard.json"  # days he was told that no video is ready
MAX_WRONG = 1            # confirmed wrong pictures allowed in ~60 looked at
LOOK_AT, BATCH = 60, 12
FORBIDDEN = re.compile(r"n[ai]{1,2}za+m|నిజాం|నిజాము|నైజాం", re.I)   # owner 2026-12-21, as in writer.py


def load() -> dict:
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


def save(st: dict) -> None:
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------- times ----------

def plan(n: int, taken: list[datetime], now: datetime | None = None, hour: tuple[int, int] = FULL_AT,
         fulls: list[datetime] | None = None) -> tuple[datetime, list[datetime]]:
    """(full video, its n Shorts) in IST: the first 18:00 no other video has, then the Shorts' own free times."""
    now = (now or datetime.now(settings.TZ)).astimezone(settings.TZ)
    used = {t.astimezone(settings.TZ).replace(second=0, microsecond=0) for t in taken}
    full_days = {t.astimezone(settings.TZ).replace(second=0, microsecond=0) for t in (taken if fulls is None else fulls)}
    day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    at = lambda d, h, m: d.replace(hour=h, minute=m)  # noqa: E731
    # one full video a day: no other video may sit on ANY of the hours on trial that day
    while at(day, *hour) < now + timedelta(minutes=20) or any(at(day, *h) in full_days for h in ((18, 0), (19, 30))):
        day += timedelta(days=1)
    used.add(at(day, *hour))
    out, k = [], 0
    while len(out) < n:
        d, h, m = SHORTS_AT[k % len(SHORTS_AT)]
        t = at(day + timedelta(days=d + k // len(SHORTS_AT)), h, m)
        if t not in used and t not in out:
            out.append(t)
        k += 1
    return at(day, *hour), out


# ---------- checks ----------

_C = dict(zip("కఖగఘఙచఛజఝఞటఠడఢణతథదధనపఫబభమయరఱలళవశషసహం", "kkggnccjjnttddnttddnppbbmyrrllvssshn"))


def _te(s: str) -> str:
    return re.sub(r"(.)\1+", r"\1", "".join(_C.get(c, "") for c in s)).replace("m", "n")


def _ro(s: str) -> str:
    s = s.lower()
    if s.startswith("archaeolog"):          # said "aarkiyaalaji"
        s = "arkyaloj" + s[10:]
    for a, b in (("ce", "se"), ("ci", "si"), ("cy", "si"), ("sh", "s"), ("ch", "c"), ("ph", "p"), ("f", "p"), ("w", "v"), ("q", "k"), ("x", "ks"), ("z", "j"),
                 ("th", "t"), ("dh", "d"), ("kh", "k"), ("gh", "g"), ("bh", "b"), ("jh", "j")):
        s = s.replace(a, b)
    return re.sub(r"(.)\1+", r"\1", re.sub(r"[^kgcjtdnpbmyrlvsh]", "", s)).replace("m", "n")


def stale_captions(beats: list[dict]) -> list[str]:
    """Lines on screen that are no longer what the voice says (Kailasa 2026-12-24: a name cut from the narration was
    still in the caption). Compares consonants, so spelling differences don't matter."""
    out = []
    for i, b in enumerate(beats):
        rom = b.get("narration_roman")
        if not rom:
            continue
        words = [_te(w) for w in re.findall(r"[\u0c00-\u0c7f]+", b["narration"])]
        whole = "".join(words)
        if difflib.SequenceMatcher(None, whole, _ro(rom), autojunk=False).ratio() < 0.7:
            out.append(f"beat {i}: the caption is another sentence than the voice")
            continue
        for w in re.findall(r"[A-Za-z]+", rom):
            k = _ro(w)
            if len(k) >= 5 and k not in whole and \
                    max((difflib.SequenceMatcher(None, k, t).ratio() for t in words), default=0) < 0.45:
                out.append(f"beat {i}: caption word {w!r} is not spoken")
    return out


def number_clashes(beats: list[dict]) -> list[str]:
    """A badge and the list under it with different figures on one screen."""
    nums = lambda t: [float(n) for n in re.findall(r"\d+(?:\.\d+)?", str(t).replace(",", ""))]  # noqa: E731
    out = []
    for i, b in enumerate(beats):
        card = ((b.get("scene") or {}).get("checklist") or {})
        big, items = nums(b.get("callout") or ""), [n for it in card.get("items", []) for n in nums(it["text"])]
        if big and items and not set(big) & {*items, sum(items), len(card["items"])}:
            out.append(f"beat {i}: badge {b['callout']!r} and its list show different numbers")
    return out


def _grab(video: Path, sec: float, out: Path, width: int = 640) -> bool:
    subprocess.run([settings.binary("ffmpeg"), "-v", "error", "-y", "-ss", f"{sec:.2f}", "-i", str(video), "-frames:v", "1",
                    "-vf", f"scale={width}:-2", "-q:v", "4", str(out)], check=False)
    return out.exists()


ASK = ("You check a finished Telugu documentary video before it is published. Topic: {topic}. Frames, in order:\n{notes}\n\n"
       "Flag a frame ONLY for a clear mistake a normal viewer would notice at once:\n"
       "- unrelated: a stock picture with nothing to do with this story or this line (a foreign city, another religion's "
       "building shown as this place, an office, a random animal)\n"
       "- broken: melted faces or bodies, garbled fake writing, black or empty frame, a watermark\n"
       "- cut: on-screen text or a card that runs off the edge or is unreadable\n"
       "- unfit: nudity or gore\n"
       "Mood pictures, symbolic pictures, imperfect likeness, maps, cards and a style you would not choose are fine: do NOT "
       "flag them. Reply ONLY JSON: {{\"wrong\": [{{\"frame\": n, \"kind\": \"...\", \"why\": \"...\"}}]}} (empty list = all fine)")


def look(video: Path, frames: list[tuple[float, str]], topic: str, work: Path) -> list[dict] | None:
    """Wrong pictures, each confirmed by a second, larger look. None = the checker never answered."""
    from . import critic
    work.mkdir(parents=True, exist_ok=True)
    wrong = []
    for k in range(0, len(frames), BATCH):
        part, notes, kept = [], [], []
        for sec, note in frames[k:k + BATCH]:
            f = work / f"{video.stem}_{sec:.1f}.jpg"
            if not _grab(video, sec, f):
                wrong.append({"file": video.name, "sec": round(sec, 1), "kind": "broken", "why": "no picture at this moment"})
                continue
            notes.append(f"frame {len(kept)}: {note}")
            part.append(critic._img(f))
            kept.append((sec, note))
        if not kept:
            continue
        res = critic._json_block(critic._gemini(part, ASK.format(topic=topic, notes="\n".join(notes))))
        if res is None:
            return None
        flagged = sorted({w["frame"] for w in res.get("wrong") or [] if isinstance(w.get("frame"), int) and 0 <= w["frame"] < len(kept)})
        if not flagged:
            continue
        again = []                                   # one second look at all flagged frames of this batch, larger
        for n in flagged:
            big = work / f"{video.stem}_{kept[n][0]:.1f}_big.jpg"
            _grab(video, kept[n][0], big, 1280)
            again.append(critic._img(big))
        res = critic._json_block(critic._gemini(again, ASK.format(topic=topic, notes="\n".join(
            f"frame {i}: {kept[n][1]}" for i, n in enumerate(flagged)))))
        if res is None:
            return None
        for w in res.get("wrong") or []:
            i = w.get("frame")
            if isinstance(i, int) and 0 <= i < len(flagged):
                sec, note = kept[flagged[i]]
                wrong.append({"file": video.name, "sec": round(sec, 1), "line": note[:140], "kind": w.get("kind"), "why": str(w.get("why"))[:200]})
    return wrong


def video_frames(props: dict, board: dict) -> list[tuple[float, str]]:
    from .motion_engine import _scene_starts
    starts, fps, out = _scene_starts({"transitionFrames": 0, **props}), props.get("fps", 30), []
    for s, a in zip(props["scenes"], starts):
        if s["type"] == "chapter":
            continue
        b = board["beats"][s["beat"]] if isinstance(s.get("beat"), int) and s["beat"] < len(board["beats"]) else {}
        note = f"{s['type']} scene, narration \"{(b.get('narration_roman') or b.get('narration') or '')[:150]}\""
        cuts = [sh.get("from", 0) for sh in s.get("shots") or []] or [0]
        ends = cuts[1:] + [s["durationInFrames"]]
        real = [((c + e) / 2, sh) for c, e, sh in zip(cuts, ends, s.get("shots") or [{}])
                if (sh.get("photo") or {}).get("realVideo")]
        out += [((a + mid) / fps, note + " (stock film)", 0) for mid, _ in real]      # always looked at: v1 of Kailasa failed here
        out.append(((a + s["durationInFrames"] * 0.55) / fps, note, 1))
    must, rest = [x for x in out if not x[2]], [x for x in out if x[2]]
    room = max(LOOK_AT - len(must), 20)
    if len(rest) > room:
        rest = [rest[round(k * (len(rest) - 1) / (room - 1))] for k in range(room)]
    return [(s, n) for s, n, _ in sorted(must + rest)]


def _seconds(p: Path) -> float:
    r = subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


FEW = "only {} of 4 Shorts were uploaded"


def problems(art: Path, run_id: str, pub: dict, title: str, vids: list[dict]) -> tuple[list[str], bool, dict]:
    """(what is wrong, could every check run?, details). An empty list + True = publish."""
    out, sure = [], True
    o = art / "output"
    board = json.loads((o / "storyboard.built.json").read_text(encoding="utf-8"))
    props = json.loads((o / "motion.props.json").read_text(encoding="utf-8"))
    qa = json.loads((o / "qa" / "report.json").read_text(encoding="utf-8"))
    if not qa.get("passed"):
        out.append("the sound and picture check (QA) did not pass")
    f = art / "logs" / "critic" / "latest.json"
    crit = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    score = crit.get("score") if str(crit.get("run")) == str(run_id) else None
    if score is None:
        out.append("the critic gave this render no score")
    elif score < MIN_SCORE:
        out.append(f"critic score {score:.0f}, the minimum is {MIN_SCORE}: " + "; ".join(g["gap"][:120] for g in crit.get("gaps", [])[:3]))
    text = json.dumps({k: board.get(k) for k in board if k not in ("sources", "claims")}, ensure_ascii=False)
    me = next((v for v in vids if v["id"] == pub["video_id"]), None)
    for where, t in (("the script", text), ("the title or description", json.dumps((me or {}).get("snippet", {}), ensure_ascii=False)),
                     *((f"Short {k}", json.dumps(next((v["snippet"] for v in vids if v["id"] == s["video_id"]), {}), ensure_ascii=False))
                       for k, s in enumerate(pub.get("shorts") or [], 1))):
        if hit := FORBIDDEN.search(t):
            out.append(f"the forbidden name is in {where} ({hit[0]})")
    out += stale_captions(board["beats"]) + number_clashes(board["beats"])
    if me is None:
        out.append("the uploaded video was not found on the channel")
    elif me["public"]:
        out.append("already public")
    if twin := next((v for v in vids if v["public"] and not v["short"] and v["id"] != pub["video_id"]
                     and v["title"].split("|")[0].strip() == title.split("|")[0].strip()), None):
        out.append(f"this story is already public (youtu.be/{twin['id']}): a second copy would compete with it")
    if twin := next((v for v, r in load().items() if v != pub["video_id"] and r["status"] == "scheduled"
                     and r["title"].split("|")[0].strip() == title.split("|")[0].strip()), None):
        out.append(f"another copy of this story is already scheduled ({twin})")
    if not pub.get("thumbnail_set"):
        out.append("the thumbnail was not set")
    if (n := len(pub.get("shorts") or [])) < SHORTS:
        out.append(FEW.format(n))
    topic, work = str(board.get("topic") or title), art / "look"
    wrong = look(o / "final_video.mp4", video_frames(props, board), topic, work)
    for s in sorted(o.glob("short_*.mp4")):
        if wrong is None:
            break
        n = _seconds(s)
        k = int(re.search(r"(\d+)", s.stem)[1]) - 1
        name = (pub["shorts"][k]["title"] if k < len(pub.get("shorts") or []) else "")
        got = look(s, [(n * q, f"a vertical Short that tells ONE episode of this video, called {name!r}; a red banner stands on top and its own title below it: both belong there") for q in (.03, .2, .4, .6, .8, .95)], topic, work)
        wrong = None if got is None else wrong + got
    if wrong is None:
        sure = False
        out.append("the pictures could not be checked (Gemini did not answer)")
    elif len(wrong) > MAX_WRONG:
        out += [f"wrong picture in {w['file']} at {w['sec']} s ({w['kind']}): {w['why']}" for w in wrong]
    return out, sure, {"score": score, "wrong_pictures": wrong, "topic": topic, "comment": pub.get("comment") or ""}


# ---------- doing it ----------

def _board_of(topic: str) -> str:
    """The script's file, for whoever has to repair it."""
    for f in sorted((settings.ROOT / "boards").glob("20*.json"), reverse=True):
        try:
            if json.loads(f.read_text(encoding="utf-8")).get("topic") == topic:
                return f"boards/{f.name}"
        except (ValueError, AttributeError):
            continue
    return ""


def _utc(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _schedule(yt, vid: str, at: datetime) -> None:
    cur = yt.videos().list(part="status", id=vid).execute()["items"][0]["status"]
    if cur["privacyStatus"] == "public":
        return
    keep = {k: cur[k] for k in ("embeddable", "license", "selfDeclaredMadeForKids", "containsSyntheticMedia") if k in cur}
    yt.videos().update(part="status", body={"id": vid, "status": {**keep, "privacyStatus": "private", "publishAt": _utc(at)}}).execute()


def playlist_later(yt, art: Path, pub: dict, vid: str) -> str | None:
    """The playlist that the render could not reach (YouTube's daily allowance was used up, Barbarika 27 Dec 2026). Never stops a publish."""
    if pub.get("playlist"):
        return pub["playlist"]
    from types import SimpleNamespace
    from . import growth
    try:
        board = json.loads(next(art.rglob("storyboard.built.json")).read_text(encoding="utf-8"))
        return growth.add_to_playlist(yt, vid, board, SimpleNamespace(event=lambda step, msg, **k: print(f"[{step}] {msg}")))
    except Exception as exc:  # noqa: BLE001
        print(f"[publish] playlist skipped: {str(exc)[:160]}")
        return None


def _taken(yt, vids: list[dict]) -> dict[str, datetime]:
    out, ids = {}, [v["id"] for v in vids if not v["public"]]
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="status", id=",".join(ids[k:k + 50])).execute()["items"]:
            if v["status"].get("publishAt"):
                out[v["id"]] = datetime.fromisoformat(v["status"]["publishAt"].replace("Z", "+00:00"))
    return out


def check(art: Path, run_id: str, number: str, dry: bool = False, send=None) -> int:
    from . import promote, uploader
    runs = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((art / "logs").glob("run_*.json"))]
    runs = [r for r in runs if (r.get("youtube") or {}).get("video_id")]
    if not runs:
        print("[publish] this render uploaded nothing")
        return 0
    run = max(runs, key=lambda r: r.get("started", ""))
    pub, title = run["youtube"], run.get("title", "")
    vid, st = pub["video_id"], load()
    if st.get(vid, {}).get("status") in ("scheduled", "published", "rejected") and not dry:
        print(f"[publish] {vid} is already {st[vid]['status']}")
        return 0
    yt = uploader.service()
    vids = promote.channel(yt)[1]
    bad, sure, info = problems(art, run_id, pub, title, vids)
    yt = uploader.service()   # a new connection: the look at the pictures can take 35 minutes, the old one is dead by then (Matsya 6000, 26 Dec)
    print(f"[publish] {title}\n[publish] score {info['score']}, wrong pictures: {json.dumps(info['wrong_pictures'], ensure_ascii=False)}")
    few = FEW.format(len(pub.get("shorts") or []))
    if bad == [few] and pub.get("shorts") and any(r["topic"] == info["topic"] and r["status"] == "failed" for v, r in st.items() if v != vid):
        print(f"[publish] {few} again: the full video is fine, so the day is not left empty for a Short")
        bad = []
    for b in bad:
        print(f"[publish] PROBLEM: {b}")
    shorts = [s["video_id"] for s in pub.get("shorts") or []]
    taken = _taken(yt, vids)
    others = {v: t for v, t in taken.items() if v != vid and v not in shorts}
    from . import learn
    is_short = {v["id"]: v["short"] for v in vids}
    full, times = plan(len(shorts), list(others.values()), hour=learn.next_hour(st), fulls=[t for v, t in others.items() if not is_short.get(v)])
    if dry:
        print(f"[publish] DRY: {'would stay private' if bad else 'would go public'} {full:%a %d %b %H:%M} IST, Shorts "
              + ", ".join(f"{t:%d %b %H:%M}" for t in times))
        return 0
    rec = {**st.get(vid, {}), "title": title, "topic": info["topic"], "board": _board_of(info["topic"]), "run": run_id, "number": number, "shorts": shorts,
           "comment": info["comment"], "score": info["score"], "wrong_pictures": info["wrong_pictures"],
           "checked": datetime.now(settings.TZ).isoformat(timespec="minutes")}
    if bad:
        # an older copy made public by hand (Kailasa, 25 Dec): nothing is wrong with THIS video, so no repair render; look again later
        only_unsure = len(bad) == 1 and (not sure or bad[0].startswith("this story is already public"))
        rec.update(status="unchecked" if only_unsure else "failed", problems=bad, looks=rec.get("looks", 0) + 1)
        st[vid] = rec
        tries = sum(r["topic"] == rec["topic"] and r["status"] == "failed" for r in st.values())
        save(st)
        if (tries > REPAIRS or (only_unsure and rec["looks"] >= 6)) and not rec.get("mailed"):
            _mail_failed(rec, vid, send)
            rec["mailed"] = True
            save(st)
        return 0
    # Shorts first: if one of these calls fails, the full video is not yet scheduled and the next run starts again
    for s, t in zip(shorts, times):
        _schedule(yt, s, t)
    _schedule(yt, vid, full)
    rec.update(status="scheduled", problems=[], publish_at=full.isoformat(), shorts_at=[t.isoformat() for t in times])
    st[vid] = rec
    save(st)
    playlist_later(yt, art, pub, vid)      # after the date is saved: a missing playlist never costs the day
    if _timely(rec["board"]) and (other := jump(st, vid, datetime.now(settings.TZ))):
        for v in (other, vid):
            for s, t in zip(st[v]["shorts"], st[v]["shorts_at"]):
                _schedule(yt, s, datetime.fromisoformat(t))
            _schedule(yt, v, datetime.fromisoformat(st[v]["publish_at"]))
        save(st)
        full, times = datetime.fromisoformat(rec["publish_at"]), [datetime.fromisoformat(t) for t in rec["shorts_at"]]
        print(f"[publish] timely: it goes before {other}")
    print(f"[publish] SCHEDULED {full:%a %d %b %H:%M} IST, Shorts " + ", ".join(f"{t:%d %b %H:%M}" for t in times))
    return 0


def jump(st: dict, vid: str, now: datetime) -> str | None:
    """A timely story takes the hours of the next video that is waiting; that one gets the timely one's hours. Returns the other id."""
    mine = st[vid]
    first = min((v for v, r in st.items() if v != vid and r["status"] == "scheduled" and len(r["shorts"]) == len(mine["shorts"])
                 and now + timedelta(hours=1) < datetime.fromisoformat(r["publish_at"]) < datetime.fromisoformat(mine["publish_at"])),
                key=lambda v: st[v]["publish_at"], default=None)
    if first:
        for k in ("publish_at", "shorts_at"):
            st[vid][k], st[first][k] = st[first][k], st[vid][k]
    return first


def _timely(board: str | None) -> bool:
    from . import manager
    try:
        slug = json.loads((settings.ROOT / board).read_text(encoding="utf-8")).get("clip_board") if board else None
    except (OSError, ValueError):
        return False
    return bool(slug) and slug in manager.timely_slugs()


def _mail_failed(rec: dict, vid: str, send=None) -> None:
    from . import notify
    if send is None:
        from .notify import send
    send(f"⚠️ Not published: {notify.name(rec['title'])[:60]}",
         f"<h2>{html.escape(rec['title'])}</h2><p>This video did not pass my checks, so it stays <b>private</b>. "
         f"The channel goes on with the next one.</p><ul>" + "".join(f"<li>{html.escape(p)}</li>" for p in rec["problems"][:8])
         + f'</ul><p><a href="https://youtu.be/{vid}">Watch it (private)</a></p>')


def next_up(st: dict, now: datetime) -> str | None:
    """The finished, checked video that would go public next after today."""
    later = {v: datetime.fromisoformat(r["publish_at"]) for v, r in st.items() if r["status"] == "scheduled"}
    later = {v: t for v, t in later.items() if t.astimezone(settings.TZ).date() > now.date()}
    return min(later, key=later.get) if later else None


def fill(send=None, now: datetime | None = None) -> int:
    """No full video today (its checks failed): the next finished one moves to today's hour. It passed every check already.
    Nothing finished either: one mail, once a day."""
    from . import promote, uploader
    now = (now or datetime.now(settings.TZ)).astimezone(settings.TZ)
    if not 12 <= now.hour < 18 or (now.hour, now.minute) > (17, 35):
        print("[publish] fill: only between 12:00 and 17:35 IST")
        return 0
    st = load()
    if any(r.get("publish_at") and r["status"] in ("scheduled", "published") and datetime.fromisoformat(r["publish_at"]).date() == now.date()
           for r in st.values()):
        print("[publish] fill: today has its video")
        return 0
    yt = uploader.service()
    vids = promote.channel(yt)[1]
    short = {v["id"]: v["short"] for v in vids}
    taken = _taken(yt, vids)
    day = lambda t: t.astimezone(settings.TZ).date()  # noqa: E731
    if any(not short[v] and day(t) == now.date() for v, t in taken.items()) or any(
            v["public"] and not v["short"] and day(datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))) == now.date() for v in vids):
        print("[publish] fill: today has its video (set by hand)")
        return 0
    vid = next_up(st, now)
    if vid and vid in taken:
        r = st[vid]
        others = {v: t for v, t in taken.items() if v != vid and v not in r["shorts"]}
        full, times = plan(len(r["shorts"]), list(others.values()), now, fulls=[t for v, t in others.items() if not short.get(v)])
        if full.date() == now.date():
            for s, t in zip(r["shorts"], times):
                _schedule(yt, s, t)
            _schedule(yt, vid, full)
            r.update(publish_at=full.isoformat(), shorts_at=[t.isoformat() for t in times], moved=now.isoformat(timespec="minutes"))
            save(st)
            print(f"[publish] fill: {vid} moved to today {full:%H:%M} IST")
            return 0
    told = json.loads(GUARD.read_text(encoding="utf-8")) if GUARD.exists() else []
    if str(now.date()) not in told:
        if send is None:
            from .notify import send
        send("⚠️ No video is ready for today", "<p>Today's video did not pass its checks and no finished spare is waiting. The robot keeps "
             "trying until 17:35 IST. I do not publish a video with a known mistake.</p>")
        GUARD.write_text(json.dumps((told + [str(now.date())])[-60:]) + "\n", encoding="utf-8")
    print("[publish] fill: nothing finished to move to today")
    return 0


def connect_html(vid: str, r: dict, names: dict[str, str]) -> str:
    """The full video's link and, for every Short, the page where it is connected to it (YouTube has no API for that)."""
    from . import notify
    full = html.escape(notify.name(r["title"]))
    rows = "".join(
        f"<li><b>{html.escape(notify.name(names.get(s, '')) or f'Short {k}')}</b> ({datetime.fromisoformat(t):%d %b, %H:%M} IST)<br>"
        f'<a href="https://studio.youtube.com/video/{s}/edit">Connect it to the full video</a> &nbsp;|&nbsp; '
        f'<a href="https://youtube.com/shorts/{s}">Watch it</a></li>' for k, (s, t) in enumerate(zip(r["shorts"], r["shorts_at"]), 1))
    return (f'<h3>Full video</h3><p><a href="https://youtu.be/{vid}">{full}</a><br>https://youtu.be/{vid}</p>'
            f"<h3>Its {len(r['shorts'])} Shorts</h3><ol>{rows}</ol>"
            f"<p><b>To connect a Short:</b> open its link with the channel's account, find <b>Related video</b>, choose <b>{full}</b>, press "
            "<b>Save</b>. If a Short is not public yet and the choice is missing, do it after its time above.</p>")


def end_screen_html(vid: str) -> str:
    """YouTube has no API for end screens, and every new full video needs one (research/search_visibility.md)."""
    return ("<p><b>Add its subscribe button (1 minute, on a computer):</b> "
            f'<a href="https://studio.youtube.com/video/{vid}/edit">open the video in Studio</a>, choose <b>End screen</b>, pick '
            "<b>1 video, 1 subscribe</b>, set it in the last 20 seconds, press <b>Save</b>.</p>")


def _names(yt, ids: list[str]) -> dict[str, tuple[str, bool]]:
    return {v["id"]: (v["snippet"]["title"], v["status"]["privacyStatus"] == "public")
            for v in yt.videos().list(part="snippet,status", id=",".join(ids)).execute()["items"]} if ids else {}


def connected() -> list[str]:
    return json.loads(CONNECTED.read_text(encoding="utf-8")) if CONNECTED.exists() else []


def to_connect(st: dict, done: list[str], now: datetime) -> list[tuple[str, str]]:
    """(Short, full video) for every Short that is public by now and not connected yet."""
    from . import extra
    return [(s, vid) for vid, r in st.items() if r["status"] in ("scheduled", "published") and r.get("publish_at") and r.get("shorts_at")
            and datetime.fromisoformat(r["publish_at"]) <= now
            for s, t in zip(r["shorts"], r["shorts_at"]) if datetime.fromisoformat(t) <= now and s not in done] \
        + [(s, vid) for s, vid, t in extra.pairs() if datetime.fromisoformat(t) <= now and s not in done]


def connect(ids: list[str]) -> int:
    done, st = connected(), load()
    if ids:
        from . import extra
        known = {s for r in st.values() for s in r.get("shorts") or []} | {s for s, _, _ in extra.pairs()}
        if bad := [i for i in ids if i not in known]:
            print(f"[connect] not one of our Shorts: {bad}")
            return 1
        CONNECTED.write_text(json.dumps(done + [i for i in ids if i not in done]) + "\n", encoding="utf-8")
        print(f"[connect] saved: {ids}")
        return 0
    todo = to_connect(st, done, datetime.now(settings.TZ))
    for s, vid in todo:
        print(f"https://studio.youtube.com/video/{s}/edit  ->  {vid}  {st.get(vid, {}).get('title', '')}")
    print(f"[connect] {len(todo)} to connect")
    return 0


def remind(yt, st: dict, send, now: datetime) -> None:
    """The evening after the last Short: one mail when some are still not connected (the daily 21:30 job had its chance)."""
    for vid, r in st.items():
        if r["status"] != "published" or r.get("shorts_mailed") or not r.get("shorts_at"):
            continue
        last = max(datetime.fromisoformat(t) for t in r["shorts_at"])
        if not last + timedelta(hours=6, minutes=30) <= now <= last + timedelta(days=2):
            continue
        if set(r["shorts"]) <= set(connected()):
            r["shorts_mailed"] = True
            save(st)
            continue
        got = _names(yt, r["shorts"])
        pairs = [(s, t) for s, t in zip(r["shorts"], r["shorts_at"]) if s not in connected()]
        left = {"shorts": [s for s, _ in pairs], "shorts_at": [t for _, t in pairs]}
        r["shorts_mailed"] = True
        save(st)
        send(f"🔗 {len(pairs)} Shorts still to connect to the full video",
             "<p>These were not connected automatically. If you did it yourself, there is nothing to do.</p>"
             + connect_html(vid, {**r, **left}, {k: t for k, (t, _) in got.items()}))


def after(send=None) -> int:
    """Once a scheduled video is public: the question comment under it, then the mail with every link; a second mail after its last Short."""
    from . import notify, uploader
    st = load()
    due = {v: r for v, r in st.items() if r["status"] == "scheduled" and datetime.fromisoformat(r["publish_at"]) <= datetime.now(settings.TZ)}
    if send is None:
        from .notify import send
    yt = uploader.service()
    remind(yt, st, send, datetime.now(settings.TZ))
    if not due:
        print("[publish] nothing newly public")
        return 0
    now = {v["id"]: v for v in yt.videos().list(part="status", id=",".join(due)).execute()["items"]}
    me = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    for vid, r in due.items():
        if vid not in now or now[vid]["status"]["privacyStatus"] != "public":
            print(f"[publish] {vid} should be public since {r['publish_at']} but is not")
            continue
        if r["comment"] and not r.get("commented"):
            try:
                from . import promote
                have = yt.commentThreads().list(part="snippet", videoId=vid, maxResults=50).execute()["items"]
                if not any(c["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == me for c in have):
                    yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid, "topLevelComment": {
                        "snippet": {"textOriginal": promote.both(r["comment"])}}}}).execute()
                r["commented"] = True
            except Exception as exc:  # noqa: BLE001 - the comment is a bonus
                print(f"[publish] comment not posted: {str(exc)[:160]}")
        r["status"] = "published"
        save(st)          # before the mail: a mail error must not send it again every hour
        send(f"✅ Published: {notify.name(r['title'])[:70]}",
             "<p>Your new video is public. It passed every check. Its Shorts go public by themselves at the times below. "
             "Claude connects them in your Chrome in the evening when your laptop is on; a mail comes if any is missing.</p>"
             + connect_html(vid, r, {k: t for k, (t, _) in _names(yt, r["shorts"]).items()})
             + end_screen_html(vid))
    return 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check", "fill", "after", "status", "connect"])
    ap.add_argument("ids", nargs="*", help="connect: Shorts that are connected now")
    ap.add_argument("--art", type=Path, default=Path("art"))
    ap.add_argument("--run", default=os.getenv("RUN", ""))
    ap.add_argument("--number", default=os.getenv("NUM", ""))
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    if a.cmd == "check":
        return check(a.art, a.run, a.number, a.dry)
    if a.cmd == "connect":
        return connect(a.ids)
    if a.cmd == "fill":
        return fill()
    if a.cmd == "after":
        return after()
    for v, r in load().items():
        print(v, r["status"], r.get("publish_at", ""), r["title"][:60], r.get("problems") or "")
    return 0


if __name__ == "__main__":
    sys.exit(main())
