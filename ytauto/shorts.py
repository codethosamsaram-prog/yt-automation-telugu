"""Shorts from the finished long video (owner-approved 2026-11-28): the storyboard's "shorts" ranges
[{"from": beat, "to": beat, "title": ...}] are cut out of output/final_video.mp4 and re-framed to 9:16:
drawn again full-screen (owner 2026-12-23): Remotion's ShortView renders the same scenes natively at 1080x1920, each
picture centred on its subject, then ffmpeg adds the Telugu hook, the captions and the finished video's own sound.
If that render fails, the old cut (16:9 picture over a blurred background) is used, so a Short is never lost.

    python -m ytauto.shorts output/storyboard.built.json      # after a render: writes output/short_1.mp4, short_2.mp4

Uploaded PRIVATE next to the long video (review mode); the review email carries a "Publish" button per Short and
each Short's description links the full video.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from . import settings

MAX_S = 59.0  # stay a classic Short (< 60 s) everywhere
# A story a few seconds over MAX_S is played a little faster instead of losing its last line, which is the payoff or the
# open question that sends people to the full video (2026-12-29: a 109-word Short could end before its question)
MAX_SPEED = 1.1


WANT = 4   # 4 Shorts per video (YouTube quota: 5 uploads/day incl. the long one); the publish button spreads them over
# the next free 8 AM / 1 PM / 6 PM / 9 PM slots (owner 2026-12-23, web/api/publish.js)


# A map or document draws itself in, so its first frame is almost empty: a Short that starts on one shows the next picture
# for this long first (2026-12-24: about 44% swipe away at once; 9 queued Shorts start on a graphic)
TEASE_S = 1.3


def _tease(props: dict, idx: list[int], starts: list[int], a: float, b: float) -> float | None:
    """Seconds into the Short where its first real picture starts, when the Short opens on a graphic; else None."""
    sc, fps, T = props["scenes"], props["fps"], props["transitionFrames"]
    if sc[idx[0]].get("type") in ("story", "photo", None):
        return None
    for n in idx[1:]:
        at = (starts[n] + T) / fps + 0.1 - a
        if sc[n].get("type") in ("story", "photo") and TEASE_S < at < b - a - TEASE_S:
            return round(at, 2)
    return None


def _auto(board: dict) -> list[dict]:
    """Extra Shorts when the board names fewer than WANT: the build-up to each reveal beat (6 beats ending on it),
    not overlapping the board's own Shorts or each other."""
    used = {b for sp in board.get("shorts") or [] for b in range(sp["from"], sp["to"] + 1)}
    hook = board["title"].split("|")[0].strip()
    out = []
    beats = board["beats"]
    cands = [i for i, b in enumerate(beats) if b.get("reveal")] + [i for i, b in enumerate(beats) if b.get("callout")]
    for i in cands:
        a = max(1, i - 5)
        span = set(range(a, i + 1))
        if i < 6 or span & used:
            continue
        used |= span
        out.append({"from": a, "to": i, "title": hook, "auto": True})
        if len(board.get("shorts") or []) + len(out) >= WANT:
            break
    return out


def ranges(board: dict, props: dict) -> list[dict]:
    """Seconds (start, end) in the final video for each storyboard Short, from the scenes' beat tags."""
    from .motion_engine import _scene_starts
    starts, fps, T = _scene_starts(props), props["fps"], props["transitionFrames"]
    out = []
    logo = props.get("intro") or {}
    l0, l1 = int(logo.get("at") or 0) / fps, (int(logo.get("at") or 0) + int(logo.get("frames") or 0)) / fps
    specs = list(board.get("shorts") or [])[:WANT]
    specs += _auto(board) if len(specs) < WANT else []
    for k, sp in enumerate(specs):
        idx = [n for n, s in enumerate(props["scenes"]) if sp["from"] <= s.get("beat", -1) <= sp["to"]]
        if not idx:
            continue
        # where its voice starts: after the incoming transition, AT ONCE after a plain cut (2026-12-31: a fixed 0.3 s
        # offset shaved the first word off every Short that began on a cut, most of them)
        a = (starts[idx[0]] + (T if idx[0] and props["scenes"][idx[0]].get("transitionIn") != "cut" else 0)) / fps
        b = (starts[idx[-1]] + props["scenes"][idx[-1]]["durationInFrames"] - T) / fps
        if a < l1 and b > l0:                                      # never the channel logo inside a Short
            a = l1
        if b - a > MAX_S * MAX_SPEED:      # still too long: stop after the last whole line that fits (a hard cut lost the payoff: Roopkund, 2026-12-23)
            sc = props["scenes"]
            ends = [(starts[n] + sc[n]["durationInFrames"] - T) / fps for n, m in zip(idx, idx[1:])
                    if sc[n].get("beat") != sc[m].get("beat")]
            b = max((e for e in ends if a + 15 <= e <= a + MAX_S * MAX_SPEED), default=a + MAX_S * MAX_SPEED)
        if b - a >= 15:
            out.append({"n": k + 1, "start": round(a, 2), "end": round(b, 2), "title": sp["title"],
                        "tease": _tease(props, idx, starts, a, b), "speed": round(max(1.0, (b - a) / MAX_S), 4)})
    return out


# last 3 s: the cliffhanger points to the full video + a small subscribe request (Shorts bring the strangers; 2026-12-23)
# the same request once more, small, just past the middle: many viewers leave before the end card (2026-12-24: 11
# subscribers from 11,900 Shorts views)
END_Y = 880   # the end card's middle: under the hook title, clear of the captions at the bottom
MID_TEXT = "ఇలాంటి కథలు ఇంకా కావాలా? SUBSCRIBE చేయండి"
END_TEXT = r"పూర్తి కథ ఛానెల్‌లో...\N{\fs78\c&H00E5FF&}ఇలాంటి కథల కోసం SUBSCRIBE చేయండి"


# At the top of every Short; small, above the hook, gone when the end card starts. Until 2026-12-29 it said "watch the full video"
# (owner 2026-12-24): 1 recorded tap from 18,457 Shorts views. The owner's goal is followers now, so it says what they get and asks for
# that. The end card still names the full video.
TOP_TEXT = "రోజుకో నిజమైన కథ... SUBSCRIBE చేయండి"


def end_text(full: str = "") -> str:
    """The ending card names the full video (2026-12-24: Shorts got ~1,200 views each, the full videos 28-200, and the
    card only said "full story on the channel"). No title = the old card."""
    full = re.sub(r"[{}\\]", "", full.split("|")[0]).strip()
    if not full:
        return END_TEXT
    return (r"ఛానెల్‌లో పూర్తి వీడియో:\N{\fs92\c&H00E5FF&}" + full
            + r"\N{\fs66\c&HFFFFFF&}ఇలాంటి కథల కోసం SUBSCRIBE చేయండి")


def words_in(props: dict, start: float, end: float) -> list[tuple[float, float, str]]:
    """(t, e, word) in seconds from the Short's start, for every spoken word between start and end."""
    from .motion_engine import _scene_starts
    starts, fps = _scene_starts(props), props["fps"]
    out = []
    for i, sc in enumerate(props["scenes"]):
        for w in sc.get("words") or []:        # word times already count from the scene's start (motion/pipeline/build.py)
            t, e = starts[i] / fps + float(w["t"]), starts[i] / fps + float(w["e"])
            if t >= start - 0.05 and e <= end:          # "start" is rounded to 0.01 s
                out.append((max(0.0, t - start), e - start, str(w["w"])))
    return out


def _captions(words: list[tuple[float, float, str]], group: int = 3) -> list[str]:
    """Owner 2026-12-19 "new techniques": Shorts are watched muted, so the narration is on screen: 3-word groups,
    the spoken word yellow, the group pops in (the standard Shorts look)."""
    ev = []
    clean = lambda x: re.sub(r"[{}\\]", "", x)          # noqa: E731
    for g in range(0, len(words), group):
        chunk = words[g:g + group]
        end_g = (words[g + group][0] if g + group < len(words) else chunk[-1][1] + 0.4)
        for k, (t, e, _) in enumerate(chunk):
            nxt = chunk[k + 1][0] if k + 1 < len(chunk) else end_g
            txt = " ".join((r"{\c&H0000E5FF&}" + clean(w) + r"{\c&HFFFFFF&}") if j == k else clean(w)
                           for j, (_, _, w) in enumerate(chunk))
            pop = r"{\fscx112\fscy112\t(0,90,\fscx100\fscy100)}" if k == 0 else ""
            ev.append(f"Dialogue: 1,{_t(t)},{_t(max(nxt, t + 0.05))},Cap,,0,0,0,,{pop}{txt}")
    return ev


def _ask_at(props: dict, start: float, end: float) -> float:
    """When the subscribe strip shows (3 s): just past the middle, moved to the nearest moment without a document, map or
    list on screen, because it lay over a document's words (2026-12-26, Matsya's 4th Short)."""
    from .motion_engine import _scene_starts
    sc, fps, dur = props["scenes"], props["fps"], end - start
    edges = [x / fps - start for x in _scene_starts(props)] + [dur]
    busy = [(edges[n], edges[n + 1]) for n, s in enumerate(sc) if s.get("type") not in ("story", "photo", "chapter", None)]
    best = dur * 0.55
    free = [t for t in (best + k * 0.5 for k in range(-40, 41)) if dur * 0.35 <= t <= dur - 7
            and not any(a < t + 3.2 and b > t - 0.2 for a, b in busy)]
    return round(min(free, key=lambda t: abs(t - best)), 2) if free else best


def _ends_on_card(props: dict, start: float, end: float) -> bool:
    """Is a list, map or document on screen while the end card shows (the last 3 s)?"""
    from .motion_engine import _scene_starts
    sc, fps = props["scenes"], props["fps"]
    edges = [x / fps for x in _scene_starts(props)] + [10 ** 9]
    return any(s.get("type") not in ("story", "photo", "chapter", None) and edges[n] < end and edges[n + 1] > end - 2.8 for n, s in enumerate(sc))


def _ass(title: str, path: Path, dur: float = 600.0, caps: list[str] | None = None, full: str = "",
         mid: float | None = None, cover: bool = False) -> None:
    hook = title.split("|")[0].strip()
    hook = re.sub(r"[{}\\]", "", hook)
    mid = dur * 0.55 if mid is None else mid
    ask = (f"Dialogue: 2,{_t(mid)},{_t(mid + 3.0)},Mid,,0,0,0,,{{\\pos(540,1130)\\fad(200,200)}}{MID_TEXT}\n"
           if 20 <= dur < 600 else "")
    # the Short ends on a list, map or document: its text would shine through the end card (2026-12-27, Barbarika's 1st Short)
    dark = (f"Dialogue: 0,{_t(max(0.0, dur - 3.0))},{_t(dur)},Hook,,0,0,0,,{{\\an7\\pos(0,0)\\fad(150,0)\\bord0\\shad0"
            f"\\1c&H000000&\\1a&H0C&\\p1}}m 0 420 l 1080 420 1080 1390 0 1390{{\\p0}}\n" if cover else "")
    path.write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Ramabhadra,142,&H0000E5FF,&H000000FF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,9,4,8,60,60,250,1
Style: Top,Ramabhadra,68,&H00FFFFFF,&H000000FF,&H002020C8,&H002020C8,0,0,0,0,100,100,0,0,3,14,0,8,60,60,140,1
Style: Mid,Ramabhadra,64,&H00101010,&H000000FF,&H0000E5FF,&H0000E5FF,0,0,0,0,100,100,0,0,3,14,0,5,60,60,0,1
Style: End,Ramabhadra,104,&H00FFFFFF,&H000000FF,&H00000000,&HAA000000,0,0,0,0,100,100,0,0,3,18,0,5,70,70,0,1
Style: Cap,Ramabhadra,136,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,8,4,2,60,60,390,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:10:00.00,Hook,,0,0,0,,{hook}
Dialogue: 0,0:00:00.00,{_t(max(0.0, dur - 3.0))},Top,,0,0,0,,{TOP_TEXT}
{dark}Dialogue: 1,{_t(max(0.0, dur - 3.0))},{_t(dur)},End,,0,0,0,,{{\\pos(540,{END_Y})\\fad(250,0)}}{end_text(full)}
{ask}""" + "\n".join(caps or []) + "\n", encoding="utf-8")


def for_page(text: str) -> str:
    """The same words for a Facebook Reel. 2 Jan 2027: 116,000 Reel views, 167 followers, and every Reel asked to SUBSCRIBE, a button Facebook does not have."""
    return text.replace("SUBSCRIBE చేయండి", "FOLLOW చేయండి").replace("ఛానెల్‌లో పూర్తి వీడియో:", "YouTube లో పూర్తి వీడియో:")


def page_copy(made: Path, *args, **kw) -> Path | None:
    """fb_<name>: the Facebook copy beside a finished Short. A bonus: without it facebook.py posts the YouTube one."""
    out = made.with_name(f"fb_{made.name}")
    try:
        return cut(args[0], args[1], out, *args[2:], page=True, **kw)
    except (subprocess.SubprocessError, OSError) as exc:
        out.unlink(missing_ok=True)         # never a half-written file
        print(f"[shorts] no Facebook copy of {made.name}: {type(exc).__name__}")
        return None


def _t(x: float) -> str:
    return f"{int(x // 3600)}:{int(x // 60 % 60):02d}:{x % 60:05.2f}"


def _vertical(r: dict, work: Path, props: dict) -> Path:
    """The Short's picture drawn natively at 1080x1920 (motion/src/Documentary.tsx ShortView), silent, no text."""
    fps, logo = props["fps"], props.get("intro") or {}
    f0, at, n = round(r["start"] * fps), int(logo.get("at") or 0), int(logo.get("frames") or 0)
    f0 -= n if f0 >= at + n else 0                                 # file time -> the story's own timeline
    pj = work / f"short_{r['n']}.props.json"
    pj.write_text(json.dumps({**props, "short": {"from": f0, "len": round((r["end"] - r["start"]) * fps)}},
                             ensure_ascii=False), encoding="utf-8")
    out = work / f"short_{r['n']}.tall.mp4"
    npx = shutil.which("npx") or shutil.which("npx.cmd")
    subprocess.run([npx, "remotion", "render", "src/index.ts", "ShortView", str(out.resolve()), f"--props={pj.resolve()}",
                    "--concurrency=50%", "--crf=18", "--muted", "--log=warn"], cwd=settings.ROOT / "motion", check=True,
                   timeout=1500)
    return out


def cut(final: Path, r: dict, out: Path, work: Path, props: dict | None = None, tall: Path | None = None,
        full: str = "", page: bool = False) -> Path:
    ass = work / f"short_{r['n']}.ass"
    dur = r["end"] - r["start"]
    # captions run to the very last word: the end card sits above them (2026-12-25: they stopped 3 s early, so a muted
    # viewer never read the last line, which is each Short's payoff or open question)
    caps = _captions(words_in(props, r["start"], r["end"])) if props else []
    _ass(r["title"], ass, dur, caps, full, _ask_at(props, r["start"], r["end"]) if props else None,
         bool(props) and _ends_on_card(props, r["start"], r["end"]))
    if page:
        ass.write_text(for_page(ass.read_text(encoding="utf-8")), encoding="utf-8")
    # Ramabhadra from assets/fonts, like the thumbnails: with the runner's Noto Sans Telugu every joined letter fell
    # apart in all Shorts until 2026-12-23
    esc = lambda x: str(x).replace("\\", "/").replace(":", "\\:")          # noqa: E731
    text = f"ass='{esc(ass)}':fontsdir='{esc((settings.ROOT / 'assets' / 'fonts').resolve())}'"
    # no fade from black: the first frame is what stops the thumb (47% swiped away, 2026-12-23)
    k = float(r.get("speed") or 1.0)          # picture and voice together, captions and cards already burnt in
    quick = f",setpts=PTS/{k}" if k > 1 else ""
    sound = ["-af", f"afade=t=in:st=0:d=0.05,afade=t=out:st={dur - 0.3:.2f}:d=0.3" + (f",atempo={k}" if k > 1 else ""), "-c:v", "libx264", "-preset", "medium",
             "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "160k"]
    if tall:
        tease = r.get("tease")
        extra = ["-ss", f"{tease:.2f}", "-t", f"{TEASE_S}", "-i", str(tall)] if tease else []
        pic = f"[2:v]setpts=PTS-STARTPTS[t];[0:v][t]overlay=eof_action=pass,{text}" if tease else f"[0:v]{text}"
        subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", str(tall), "-ss", f"{r['start']:.2f}",
                        "-t", f"{dur:.2f}", "-i", str(final), *extra, "-filter_complex",
                        f"{pic},fade=t=out:st={dur - 0.3:.2f}:d=0.3{quick},format=yuv420p[v]",
                        "-map", "[v]", "-map", "1:a", "-t", f"{dur:.2f}", *sound, str(out)], check=True)
        return out
    vf = ("[0:v]split[a][b];"
          "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:4,eq=brightness=-0.12[bg];"
          # the picture 1.4x with a centre crop: it fills ~44% of the phone screen instead of a thin 16:9 strip
          "[b]scale=1512:-2,crop=1080:ih[fg];[bg][fg]overlay=0:(H-h)/2,"
          f"{text},fade=t=out:st={dur - 0.3:.2f}:d=0.3{quick},format=yuv420p[v]")
    subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-ss", f"{r['start']:.2f}", "-t", f"{dur:.2f}",
                    "-i", str(final), "-filter_complex", vf, "-map", "[v]", "-map", "0:a", *sound, str(out)], check=True)
    return out


def make(board: dict, props: dict, final: Path, work: Path) -> list[dict]:
    made = []
    for r in ranges(board, props):
        out = settings.OUTPUT / f"short_{r['n']}.mp4"
        try:
            tall = None
            try:
                tall = _vertical(r, work, props)
            except Exception as exc:  # noqa: BLE001 - old layout instead
                print(f"[shorts] short_{r['n']}: full-screen render failed ({str(exc)[:200]}), using the old layout")
            cut(final, r, out, work, props, tall, str(board.get("title") or ""))
            page_copy(out, final, r, work, props, tall, str(board.get("title") or ""))
            made.append({**r, "file": str(out)})
            print(f"[shorts] short_{r['n']}: {r['end'] - r['start']:.1f}s from {r['start']:.1f}s, "
                  f"{'full screen' if tall else 'old layout'}")
        except subprocess.CalledProcessError as exc:  # a Short is a bonus: never fail the long video
            print(f"[shorts] short_{r['n']} failed: {exc}")
    return made


def upload_title(r: dict, board: dict) -> str:
    """"<Telugu hook> | <English>, <subject> Telugu #Shorts": people type "<name> telugu" into the search (measured
    2026-12-23), and our Shorts had neither the word nor, often, the name. Never over YouTube's 100 letters."""
    te, _, en = (x.strip() for x in r["title"].partition("|"))
    subject = (board.get("tags") or [""])[0].replace("Telugu", "").strip()
    known = {w for w in re.findall(r"[a-z0-9]{4,}", en.lower())}
    names = [w for w in re.findall(r"[a-z0-9]{4,}", subject.lower()) if w not in ("temple", "museum", "story")]
    if subject == subject.lower():  # a search phrase as first tag ("what happens after ...") reads as a title
        subject = " ".join(w[:1].upper() + w[1:] for w in subject.split())
    parts = [en] if en else []
    squash = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())  # "K2-18b" has no word of four letters  # noqa: E731
    if subject and squash(subject) not in squash(en) and not any(n[:5] == k[:5] for n in names for k in known):
        parts.append(subject)
    for body in (", ".join(parts), en, ""):
        body = body if "telugu" in body.lower() else f"{body} Telugu".strip()
        title = f"{te} | {body} #Shorts"
        if len(title) <= 100:
            return title
    return f"{te[:91]} #Shorts"


def description(r: dict, board: dict, main_url: str | None) -> str:
    full = f"పూర్తి కథ ఇక్కడ చూడండి 👉 {main_url}\nFull story: {main_url}\n\n" if main_url else ""
    tag = re.sub(r"[^A-Za-z0-9]", "", (board.get("tags") or [""])[0].title())
    words = f"\n{board['search_te']}" if board.get("search_te") else ""
    return f"{full}{board['title']}{words}\n\n#Shorts #Telugu {'#' + tag + ' ' if tag else ''}#TeluguFacts" \
        + (f"\n\n{board['music_credit']}" if board.get("music_credit") else "")


def main() -> int:
    board = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    props = json.loads((settings.ROOT / "motion" / "public" / "run" / "props.json").read_text(encoding="utf-8"))
    work = settings.WORK / "shorts"
    work.mkdir(parents=True, exist_ok=True)
    print(json.dumps(make(board, props, settings.OUTPUT / "final_video.mp4", work), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
