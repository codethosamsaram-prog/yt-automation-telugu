"""Shorts from the finished long video (owner-approved 2026-11-28): the storyboard's "shorts" ranges
[{"from": beat, "to": beat, "title": ...}] are cut out of output/final_video.mp4 and re-framed to 9:16:
blurred full-bleed background, the 16:9 picture in the middle, the Short's Telugu hook title on top. No re-render.

    python -m ytauto.shorts output/storyboard.built.json      # after a render: writes output/short_1.mp4, short_2.mp4

Uploaded PRIVATE next to the long video (review mode); the review email carries a "Publish" button per Short and
each Short's description links the full video.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from . import settings

MAX_S = 59.0  # stay a classic Short (< 60 s) everywhere


WANT = 4   # owner 2026-12-16: 4 Shorts per video, released one a day (YouTube quota: 5 uploads/day incl. the long one)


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
    specs = list(board.get("shorts") or [])[:WANT]
    specs += _auto(board) if len(specs) < WANT else []
    for k, sp in enumerate(specs):
        idx = [n for n, s in enumerate(props["scenes"]) if sp["from"] <= s.get("beat", -1) <= sp["to"]]
        if not idx:
            continue
        a = (starts[idx[0]] + (T if idx[0] else 0)) / fps          # after the incoming transition
        b = (starts[idx[-1]] + props["scenes"][idx[-1]]["durationInFrames"] - T) / fps
        b = min(b, a + MAX_S)
        if b - a >= 15:
            out.append({"n": k + 1, "start": round(a, 2), "end": round(b, 2), "title": sp["title"]})
    return out


END_TEXT = "పూర్తి కథ ఛానెల్‌లో..."   # last 3 s: the cliffhanger points to the full video


def words_in(props: dict, start: float, end: float) -> list[tuple[float, float, str]]:
    """(t, e, word) in seconds from the Short's start, for every spoken word between start and end."""
    from .motion_engine import _scene_starts
    starts, fps, T = _scene_starts(props), props["fps"], props["transitionFrames"]
    out = []
    for i, sc in enumerate(props["scenes"]):
        v0 = (starts[i] + (0 if i == 0 or sc.get("transitionIn") == "cut" else T)) / fps   # where its voice starts
        for w in sc.get("words") or []:
            t, e = v0 + float(w["t"]), v0 + float(w["e"])
            if t >= start and e <= end:
                out.append((t - start, e - start, str(w["w"])))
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


def _ass(title: str, path: Path, dur: float = 600.0, caps: list[str] | None = None) -> None:
    hook = title.split("|")[0].strip()
    hook = re.sub(r"[{}\\]", "", hook)
    path.write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Noto Sans Telugu,86,&H0000E5FF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,7,3,8,70,70,250,1
Style: End,Noto Sans Telugu,72,&H00FFFFFF,&H000000FF,&H00000000,&HAA000000,-1,0,0,0,100,100,0,0,3,18,0,2,70,70,330,1
Style: Cap,Noto Sans Telugu,92,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,8,4,2,60,60,390,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:10:00.00,Hook,,0,0,0,,{hook}
Dialogue: 0,{_t(max(0.0, dur - 3.0))},{_t(dur)},End,,0,0,0,,{{\\fad(250,0)}}{END_TEXT}
""" + "\n".join(caps or []) + "\n", encoding="utf-8")


def _t(x: float) -> str:
    return f"{int(x // 3600)}:{int(x // 60 % 60):02d}:{x % 60:05.2f}"


def cut(final: Path, r: dict, out: Path, work: Path, props: dict | None = None) -> Path:
    ass = work / f"short_{r['n']}.ass"
    dur = r["end"] - r["start"]
    # captions stop where the end card starts (last 3 s)
    caps = _captions([w for w in words_in(props, r["start"], r["end"]) if w[1] <= dur - 3.0]) if props else []
    _ass(r["title"], ass, dur, caps)
    sub = str(ass).replace("\\", "/").replace(":", "\\:")
    vf = ("[0:v]split[a][b];"
          "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:4,eq=brightness=-0.12[bg];"
          # the picture 1.4x with a centre crop: it fills ~44% of the phone screen instead of a thin 16:9 strip
          "[b]scale=1512:-2,crop=1080:ih[fg];[bg][fg]overlay=0:(H-h)/2,"
          f"subtitles='{sub}',fade=t=in:st=0:d=0.25,fade=t=out:st={dur - 0.3:.2f}:d=0.3,format=yuv420p[v]")
    subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-ss", f"{r['start']:.2f}", "-t", f"{dur:.2f}",
                    "-i", str(final), "-filter_complex", vf, "-map", "[v]", "-map", "0:a",
                    "-af", f"afade=t=in:st=0:d=0.2,afade=t=out:st={dur - 0.3:.2f}:d=0.3",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "160k",
                    str(out)], check=True)
    return out


def make(board: dict, props: dict, final: Path, work: Path) -> list[dict]:
    made = []
    for r in ranges(board, props):
        out = settings.OUTPUT / f"short_{r['n']}.mp4"
        try:
            cut(final, r, out, work, props)
            made.append({**r, "file": str(out)})
            print(f"[shorts] short_{r['n']}: {r['end'] - r['start']:.1f}s from {r['start']:.1f}s")
        except subprocess.CalledProcessError as exc:  # a Short is a bonus: never fail the long video
            print(f"[shorts] short_{r['n']} failed: {exc}")
    return made


def description(r: dict, board: dict, main_url: str | None) -> str:
    full = f"పూర్తి కథ ఇక్కడ చూడండి 👉 {main_url}\nFull story: {main_url}\n\n" if main_url else ""
    return f"{full}{board['title']}\n\n#Shorts #Telugu #TeluguFacts"


def main() -> int:
    board = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    props = json.loads((settings.ROOT / "motion" / "public" / "run" / "props.json").read_text(encoding="utf-8"))
    work = settings.WORK / "shorts"
    work.mkdir(parents=True, exist_ok=True)
    print(json.dumps(make(board, props, settings.OUTPUT / "final_video.mp4", work), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
