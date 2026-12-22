"""Step 4: 3.5-5.5 s Ken Burns / b-roll shots -> dissolves -> vignette -> kinetic callouts, chapter cards and
word captions -> mastered voice over a ducked dark bed + SFX -> final MP4 (H.264 1080p30, AAC 192k), thumbnail,
ffprobe checks.
"""

from __future__ import annotations

import json
import math
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from . import settings

V = settings.CFG["visuals"]
FPS = settings.FPS
W, H = settings.W, settings.H


def _run(args: list[str], cwd: Path | None = None) -> None:
    res = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"{args[0]} failed: {res.stderr.strip()[-1200:]}")


# ---------- shots + motion ----------

OPPOSITE = {"zoom_in": "zoom_out", "zoom_out": "zoom_in", "pan_left": "pan_right", "pan_right": "pan_left"}


def _zoompan(motion: str, frames: int, zmax: float | None = None, base: float = 1.0) -> str:
    """Ken Burns with smoothstep easing. `base` > 1 punches in (a tighter second framing of the same image)."""
    zmax = zmax or V.get("zoom_max", 1.14)
    p = f"(on/{max(frames - 1, 1)})"
    e = f"({p}*{p}*(3-2*{p}))"
    cx, cy = "(iw-iw/zoom)/2", "(ih-ih/zoom)/2"
    pan_z = f"{base * (1 + (zmax - 1) * 0.85):.3f}"
    expr = {
        "zoom_in": (f"{base:.3f}*(1+{zmax - 1:.3f}*{e})", cx, cy),
        "zoom_out": (f"{base:.3f}*({zmax:.3f}-{zmax - 1:.3f}*{e})", cx, cy),
        "pan_left": (pan_z, f"(iw-iw/zoom)*(1-{e})", cy),
        "pan_right": (pan_z, f"(iw-iw/zoom)*{e}", cy),
    }[motion if motion in OPPOSITE else "zoom_in"]
    z, x, y = expr
    # 2x supersampling: zoompan snaps x/y to whole input pixels, so a bigger source = smoother drift
    return (f"scale={W * 2}:{H * 2}:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={W}x{H}:fps={FPS},"
            f"setsar=1,format=yuv420p")


def _video_filter(frames: int, ai: bool) -> str:
    """Moving footage: cover-crop to the frame; AI clips (short, ~480p) also get a slow push-in."""
    vf = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
    if ai:
        vf += f",zoompan=z='1+0.06*in/{max(frames - 1, 1)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS}"
    return vf + ",setsar=1,format=yuv420p"


def shot_count(dur: float, lo: float, hi: float) -> int:
    """Number of shots whose length strays least outside [lo, hi] (6.7 s -> 2 x 3.35 s, not 1 x 6.7 s)."""
    def miss(n: int) -> float:
        d = dur / n
        return max(0.0, lo - d) + max(0.0, d - hi)
    return min(range(1, max(2, math.ceil(dur / lo)) + 1), key=lambda n: (miss(n), n))


def plan_shots(board: dict[str, Any]) -> list[dict[str, Any]]:
    """Every beat becomes 1-3 shots of 3.5-5.5 s (ThinkDeep cuts every few seconds)."""
    lo, hi = V.get("shot_seconds", [3.5, 5.5])
    shots = []
    for i, b in enumerate(board["beats"]):
        dur = b["end"] - b["start"]
        n = shot_count(dur, lo, hi)
        m, alts = b["media"], b.get("media_alt") or []
        for k in range(n):
            shot = {"beat": i, "start": b["start"] + dur * k / n, "dur": dur / n, "motion": b["motion"], "media": m,
                    "seek": 0.0, "base": 1.0}
            if k:
                shot["motion"] = OPPOSITE.get(b["motion"], "zoom_in") if k % 2 else b["motion"]
                if m["kind"] == "video" and not m.get("ai"):
                    shot["seek"] = dur * k / n  # keep rolling the same b-roll
                elif k - 1 < len(alts):
                    shot["media"] = alts[k - 1]  # a second AI framing of the same moment
                elif m["kind"] == "video":  # short AI clip: cut to its keyframe
                    shot["media"] = {**m, "kind": "image", "file": m.get("keyframe", m["file"])}
                    shot["base"] = 1.15
                else:
                    shot["base"] = 1.0 + 0.2 * k  # punch-in on the same image
            shots.append(shot)
    return shots


def _transition(shots: list[dict], j: int) -> float:
    """Dissolve length into the next shot: a soft one between beats, a near-cut inside a beat."""
    if j >= len(shots) - 1:
        return 0.0
    return V.get("crossfade", 0.35) if shots[j + 1]["beat"] != shots[j]["beat"] else 0.15


def segments(board: dict[str, Any], work: Path, log) -> list[Path]:
    """One moving segment per shot: no frame is ever static."""
    shots = plan_shots(board)
    board["shots"] = shots
    ffmpeg = settings.binary("ffmpeg")
    jobs = []
    for j, sh in enumerate(shots):
        frames = max(2, math.ceil((sh["dur"] + _transition(shots, j)) * FPS))
        out = work / f"seg{j:03d}.mp4"
        m = sh["media"]
        if m["kind"] == "video":
            src = ["-stream_loop", "-1", "-ss", f"{sh['seek']:.2f}", "-i", m["file"]]
            vf = _video_filter(frames, m.get("ai", False))
        else:
            src = ["-i", m["file"]]
            vf = _zoompan(sh["motion"], frames, m.get("zoom"), sh["base"])
        jobs.append(([ffmpeg, "-loglevel", "error", "-y", *src, "-vf", vf, "-an", "-frames:v", str(frames),
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-r", str(FPS), out.name], out))
    threads = max(1, min(4, (os.cpu_count() or 2) // 2))
    with ThreadPoolExecutor(threads) as pool:
        list(pool.map(lambda jb: _run(jb[0], cwd=work), jobs))
    log.event("render", f"{len(jobs)} shots from {len(board['beats'])} beats "
                        f"({min(s['dur'] for s in shots):.1f}-{max(s['dur'] for s in shots):.1f}s each)")
    return [jb[1] for jb in jobs]


# ---------- captions ----------

def _ass_time(t: float) -> str:
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def captions_ass(captions: list[dict], out: Path) -> None:
    size = round(H * (0.058 if W > H else 0.045))
    margin = round(H * 0.075)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{settings.CAPTION_FONT},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,{max(3, size // 14)},2,2,80,80,{margin},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    clean = [dict(c, w=re.sub(r"[{}\\]", "", c["w"])) for c in captions if c["w"].strip()]
    chunks: list[list[dict]] = []
    for c in clean:  # <= 3 words / 26 chars per caption, never across a beat
        cur = chunks[-1] if chunks else None
        if cur and cur[-1]["beat"] == c["beat"] and len(cur) < 3 and len(" ".join(x["w"] for x in cur + [c])) <= 26 \
                and c["t"] - cur[-1]["e"] < 0.6:
            cur.append(c)
        else:
            chunks.append([c])
    lines = []
    for n, ch in enumerate(chunks):
        nxt = chunks[n + 1][0]["t"] if n + 1 < len(chunks) else ch[-1]["e"] + 0.5
        end = min(ch[-1]["e"] + 0.3, nxt)
        for k, word in enumerate(ch):
            start = word["t"]
            stop = ch[k + 1]["t"] if k + 1 < len(ch) else end
            if stop <= start:
                continue
            text = " ".join((r"{\c&H00D7FF&}" + x["w"] + r"{\c&HFFFFFF&}") if j == k else x["w"] for j, x in enumerate(ch))
            pop = r"{\fscx104\fscy104\t(0,90,\fscx100\fscy100)}" if k == 0 else ""
            lines.append(f"Dialogue: 0,{_ass_time(start)},{_ass_time(stop)},Cap,,0,0,0,,{pop}{text}")
    out.write_text(head + "\n".join(lines) + "\n", encoding="utf-8")


# ---------- kinetic callouts + chapter cards (drawn by libass: it shapes Telugu, Pillow here can't) ----------

def _esc(t: str) -> str:
    return re.sub(r"[{}\\]", "", t)


def overlays_ass(board: dict[str, Any], out: Path) -> None:
    cs = round(H * 0.062)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Call,{settings.CAPTION_FONT},{cs},&H0000E5FF,&H00FFFFFF,&H46000000,&H00000000,1,0,0,0,100,100,0,0,3,22,0,4,0,0,0,1
Style: Draw,Arial,10,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: CardT,{settings.CAPTION_FONT},{round(H * 0.085)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,0,6,5,0,0,0,1
Style: CardK,{settings.CAPTION_FONT},{round(H * 0.032)},&H003C3CE6,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    beats = board["beats"]
    pause = settings.CFG["audio"].get("chapter_pause", 0.55)
    cards = []
    for i, b in enumerate(beats):
        if i and b["chapter"] != beats[i - 1]["chapter"]:
            s0 = max(0.0, b["start"] - pause)
            s1 = s0 + V.get("chapter_card_seconds", 1.0)
            cards.append((s0, s1))
            t0, t1 = _ass_time(s0), _ass_time(s1)
            title = _esc(board["chapters"][b["chapter"]])
            ev.append(f"Dialogue: 5,{t0},{t1},Draw,,0,0,0,,{{\\fad(120,180)\\an7\\pos(0,0)\\p1\\c&H000000&\\alpha&H28&}}"
                      f"m 0 0 l {W} 0 {W} {H} 0 {H}{{\\p0}}")
            ev.append(f"Dialogue: 6,{t0},{t1},Draw,,0,0,0,,{{\\fad(120,180)\\an7\\pos({W // 2 - 60},{H // 2 + 70})"
                      f"\\p1\\c&H3C3CE6&}}m 0 0 l 120 0 120 6 0 6{{\\p0}}")
            ev.append(f"Dialogue: 7,{t0},{t1},CardK,,0,0,0,,{{\\fad(120,180)\\pos({W // 2},{H // 2 - 80})}}"
                      f"అధ్యాయం {b['chapter']}")
            ev.append(f"Dialogue: 7,{t0},{t1},CardT,,0,0,0,,{{\\fad(120,180)\\pos({W // 2},{H // 2})"
                      f"\\fscx96\\fscy96\\t(0,1000,\\fscx100\\fscy100)}}{title}")
    for b in beats:
        if not b.get("callout"):
            continue
        s0 = b["start"] + 0.15
        s1 = min(b["end"] - 0.15, s0 + V.get("callout_seconds", 3.2))
        if any(c0 - 0.2 < s0 < c1 for c0, c1 in cards) or s1 - s0 < 1.0:
            continue
        t0, t1 = _ass_time(s0), _ass_time(s1)
        x, y = round(W * 0.085), round(H * 0.2)
        sub = _esc(b.get("callout_sub", ""))
        bar_h = round(cs * (1.25 + (0.75 if sub else 0))) + 44
        text = _esc(b["callout"]) + (f"\\N{{\\fs{round(cs * 0.55)}\\c&HFFFFFF&}}{sub}" if sub else "")
        # glowing accent bar (gold for numbers/stats, red for hooks) on the left of a dark translucent pill
        colour = "&H2FB8F5&" if re.search(r"\d", b["callout"]) else "&H3C3CE6&"
        mv = f"\\move({x - 72},{y - bar_h // 2},{x - 32},{y - bar_h // 2},0,220)"
        bar = f"m 0 0 l 10 0 10 {bar_h} 0 {bar_h}{{\\p0}}"
        ev.append(f"Dialogue: 7,{t0},{t1},Draw,,0,0,0,,{{\\fad(160,200)\\an7{mv}\\p1\\c{colour}\\alpha&H60&"
                  f"\\bord6\\3c{colour}\\blur10}}{bar}")
        ev.append(f"Dialogue: 8,{t0},{t1},Draw,,0,0,0,,{{\\fad(160,200)\\an7{mv}\\p1\\c{colour}}}{bar}")
        ev.append(f"Dialogue: 9,{t0},{t1},Call,,0,0,0,,{{\\fad(160,200)\\move({x - 40},{y},{x},{y},0,220)}}{text}")
    out.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


# ---------- assembly ----------

def assemble(board: dict[str, Any], segs: list[Path], voice: Path, captions: list[dict], work: Path, out: Path, log) -> Path:
    from . import audio

    shots = board["shots"]
    captions_ass(captions, work / "captions.ass")
    overlays_ass(board, work / "overlays.ass")
    total = board["beats"][-1]["end"]
    music = audio.pick_music()
    sfx = audio.sfx_track(board, total, work)
    args = [settings.binary("ffmpeg"), "-loglevel", "error", "-y"]
    for s in segs:
        args += ["-i", s.name]
    args += ["-i", str(voice.resolve()), "-stream_loop", "-1", "-i", str(music.resolve()), "-i", str(sfx.resolve())]
    n = len(segs)
    parts, last = [], "[0:v]"
    for k in range(1, n):
        d = _transition(shots, k - 1)
        parts.append(f"{last}[{k}:v]xfade=transition=fade:duration={d:.2f}:offset={shots[k]['start']:.3f}[x{k}]")
        last = f"[x{k}]"
    fonts = settings.FONTS.resolve()
    fontsdir = f":fontsdir='{_ff_path(fonts)}'" if any(fonts.iterdir()) else ""
    parts.append(f"{last}vignette=angle=PI/4.2,eq=contrast=1.05:saturation=0.92,"
                 f"ass=overlays.ass{fontsdir},ass=captions.ass{fontsdir},format=yuv420p[vout]")
    a = settings.CFG["audio"]
    music_db, duck_db, fade = a.get("music_db", -21), a.get("music_duck_db", -30), a.get("music_fade", 2.5)
    vi, mi, si = n, n + 1, n + 2
    parts.append(f"[{vi}:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[vo][vsc]")
    # the bed sits at music_db in pauses and the voice ducks it to duck_db: with ratio 4 the reduction is
    # 3/4 of the overshoot, so the threshold sits (music_db - duck_db) * 4/3 dB under the voice's ~-20 dB RMS
    thr = 10 ** ((-20 - (music_db - duck_db) * 4 / 3) / 20)
    # every bed is first levelled to -14 LUFS (a commercial-track level) so music_db / duck_db mean the same
    # thing whatever track plays
    parts.append(f"[{mi}:a]aformat=sample_rates=44100:channel_layouts=stereo,loudnorm=I=-14:TP=-2:LRA=11,"
                 f"aformat=sample_rates=44100:channel_layouts=stereo,volume={music_db}dB,"
                 f"afade=t=in:d={fade},afade=t=out:st={max(0, total - fade):.2f}:d={fade}[bed]")
    parts.append(f"[bed][vsc]sidechaincompress=threshold={thr:.4f}:ratio=4:attack=80:release=450:makeup=1[ducked]")
    parts.append(f"[{si}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={a.get('sfx_db', -6)}dB[fx]")
    parts.append(f"[vo][ducked][fx]amix=inputs=3:duration=first:normalize=0,"
                 f"afade=t=out:st={max(0, total - fade):.2f}:d={fade},alimiter=limit=0.89:level=disabled:latency=true[aout]")
    graph = ";".join(parts)
    (work / "graph.txt").write_text(graph, encoding="utf-8")  # kept for debugging
    # inline: ffmpeg 7.1+ dropped -filter_complex_script; Ubuntu's ffmpeg 6 lacks its -/filter_complex successor
    args += ["-filter_complex", graph, "-map", "[vout]", "-map", "[aout]",
             "-c:v", "libx264", "-preset", settings.env("X264_PRESET", "medium"), "-crf", "19", "-profile:v", "high",
             "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
             "-t", f"{total:.3f}", "-movflags", "+faststart", str(out.resolve())]
    _run(args, cwd=work)
    log.event("render", f"final video {out.name}: {out.stat().st_size / 1e6:.1f} MB, music={music.name}, "
                        f"sfx cues={len(board.get('sfx_cues', []))}")
    return out


def _ff_path(p: Path) -> str:
    """Path for inside an ffmpeg filter argument (Windows drive colon must be escaped)."""
    return str(p).replace("\\", "/").replace(":", "\\:")


# ---------- thumbnail ----------

def _cover(im: Image.Image, w: int = 1280, h: int = 720) -> Image.Image:
    sc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))


def _cutout_plate(src: Image.Image) -> Image.Image | None:
    """Subject cut out with rembg (u2net, CPU), white sticker outline + shadow, over a blurred dark copy of
    the photo with a warm glow behind it. None if rembg is missing or the mask doesn't look like one subject."""
    try:
        from rembg import new_session, remove
    except ImportError:
        return None
    rgba = remove(src, session=new_session("u2net"))
    alpha = rgba.getchannel("A")
    box = alpha.point(lambda v: 255 if v > 128 else 0).getbbox()
    area = sum(alpha.point(lambda v: 1 if v > 128 else 0).getdata()) / (src.width * src.height)
    if not box or not 0.04 <= area <= 0.7:
        return None
    subj = rgba.crop(box)
    sc = min(660 / subj.height, 820 / subj.width)
    subj = subj.resize((max(1, round(subj.width * sc)), max(1, round(subj.height * sc))), Image.LANCZOS)
    subj = ImageEnhance.Contrast(ImageEnhance.Sharpness(subj).enhance(1.5)).enhance(1.15)
    bg = _cover(src).filter(ImageFilter.GaussianBlur(16))
    bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.6)).enhance(0.38)
    x, y = 1280 - subj.width - 30, (720 - subj.height) // 2 + 20
    glow = Image.new("L", (1280, 720), 0)
    ImageDraw.Draw(glow).ellipse([x - 60, y - 40, x + subj.width + 60, y + subj.height + 40], fill=150)
    bg = Image.composite(Image.new("RGB", bg.size, (250, 190, 40)), bg, glow.filter(ImageFilter.GaussianBlur(90)))
    a = subj.getchannel("A")
    plate = bg.convert("RGBA")
    shadow = Image.new("RGBA", subj.size, (0, 0, 0, 200))
    shadow.putalpha(a.filter(ImageFilter.GaussianBlur(14)))
    plate.alpha_composite(shadow, (x + 14, y + 18))
    outline = Image.new("RGBA", subj.size, (255, 255, 255, 255))
    outline.putalpha(a.filter(ImageFilter.MaxFilter(11)))
    plate.alpha_composite(outline, (x, y))
    plate.alpha_composite(subj, (x, y))
    return plate.convert("RGB")


THUMB_FONT = "Ramabhadra"   # heavy display Telugu (OFL, assets/fonts); libass falls back to CAPTION_FONT without it
_COLORS = {"red": "&H1409E5&", "yellow": "&H00D4FF&"}   # ASS = BGR of #E50914 / #FFD400


def split_thumb_text(text: str) -> tuple[str, str]:
    """'setup|payoff' as written, else the last word(s) are the big payoff line, the rest the small setup line."""
    if "|" in text:
        a, b = text.split("|", 1)
        return a.strip(), b.strip()
    w = text.split()
    if len(w) <= 1:
        return "", text.strip()
    k = 1 if len(w) <= 3 else 2
    return " ".join(w[:-k]), " ".join(w[-k:])


def _fit_size(line: str, want: int, max_w: int = 1180) -> int:
    """Shrink the font until the line fits the width (estimated with the font file; Pillow's width is close enough)."""
    from PIL import ImageFont
    ttf = settings.FONTS / f"{THUMB_FONT}-Regular.ttf"
    if not line or not ttf.exists():
        return want if len(line) <= 9 else int(want * 9 / max(9, len(line)))
    size = want
    while size > 60:
        if ImageFont.truetype(str(ttf), size).getlength(line) * 1.08 <= max_w:
            break
        size -= 6
    return size


def _auto_pointer(img: Image.Image, hint: str) -> dict | None:
    """Owner 2026-12-19 "make everybody feel suspicious": where is the mystery detail in this picture? Gemini vision
    (free key, same as the critic) answers with a circle; None when there's no key or no single clear detail."""
    import base64
    import io
    import os
    key = os.getenv("GEMINI_API_KEY")
    if not key or not hint:
        return None
    import requests
    from .council import GEMINI_MODELS
    buf = io.BytesIO()
    img.convert("RGB").resize((640, 360)).save(buf, "JPEG", quality=85)
    prompt = ("This is a YouTube thumbnail picture. The story's mystery is: " + hint[:600] + "\n"
              "Find the ONE small detail a curious viewer should stare at (the mysterious object, mark, face or "
              "thing). Reply ONLY JSON {\"x\": 0-1, \"y\": 0-1, \"r\": 0.05-0.16, \"sure\": true/false}: x,y = its "
              "centre as fractions of width/height, r = radius as a fraction of the height. sure=false if no single "
              "detail clearly matches.")
    for model in GEMINI_MODELS:
        try:
            r = requests.post("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", timeout=90,
                              headers={"Authorization": f"Bearer {key}"},
                              json={"model": model, "temperature": 0, "messages": [{"role": "user", "content": [
                                  {"type": "text", "text": prompt},
                                  {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," +
                                                                      base64.b64encode(buf.getvalue()).decode()}}]}]})
            if r.status_code != 200:
                continue
            m = re.search(r"\{.*\}", r.json()["choices"][0]["message"]["content"], re.S)
            j = json.loads(m.group(0)) if m else {}
            x, y, rad = float(j.get("x", -1)), float(j.get("y", -1)), float(j.get("r", 0.09))
            if j.get("sure") and 0.08 < x < 0.92 and 0.08 < y < 0.92:
                return {"x": x, "y": y, "r": max(0.06, min(0.15, rad))}
            return None
        except Exception:  # noqa: BLE001 - the thumbnail never fails on this
            continue
    return None


def _spotlight(im: Image.Image, cx: float, cy: float) -> Image.Image:
    """Edges darker, light on the detail: the 'someone is hiding something' look (owner 2026-12-19)."""
    mask = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(mask)
    for k in range(40, 0, -1):                                    # radial falloff, 0 at the detail, 150 at the edge
        rr = 900 * k / 40
        d.ellipse([cx - rr, cy - rr * 0.75, cx + rr, cy + rr * 0.75], fill=int(150 * (k / 40) ** 1.6))
    return Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, mask.filter(ImageFilter.GaussianBlur(30)))


def _magnifier(im: Image.Image, cx: float, cy: float, r: float, text_top: bool) -> Image.Image:
    """A 2.2x close-up of the circled detail in a ringed lens on the open side, joined to the circle by a line."""
    z = 1.8
    rad = int(min(165, max(110, r * 1.8)))
    src_r = rad / z
    crop = im.crop((int(cx - src_r), int(cy - src_r), int(cx + src_r), int(cy + src_r))).resize((2 * rad, 2 * rad),
                                                                                             Image.LANCZOS)
    crop = ImageEnhance.Contrast(crop).enhance(1.15)
    lx = 1280 - rad - 46 if cx < 640 else rad + 46
    ly = (720 - rad - 60) if text_top else (rad + 40)
    if abs(lx - cx) < rad + r + 40:                              # would cover the detail itself: skip the lens
        return im
    out = im.copy()
    d = ImageDraw.Draw(out)
    for w, col in ((16, "white"), (8, (229, 9, 20))):
        d.line([(cx, cy), (lx, ly)], fill=col, width=w)
    m = Image.new("L", (2 * rad, 2 * rad), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 2 * rad - 1, 2 * rad - 1], fill=255)
    out.paste(crop, (lx - rad, ly - rad), m)
    for w, col in ((16, "white"), (9, (229, 9, 20))):
        d.ellipse([lx - rad, ly - rad, lx + rad, ly + rad], outline=col, width=w)
    return out


def thumbnail(base: Path, text: str, work: Path, out: Path, log, cutout: bool = False, *,
              color: str = "red", pos: str = "bottom", pointer: dict | None = None, badge: str = "",
              hint: str = "", enhance: bool = True, text_h: int = 190, setup_ratio: float = 0.66) -> Path:
    """enhance=False: the plate is already graded (a collage from ytauto/thumb_collage.py). text_h = max ink height of
    the payoff line in px, setup_ratio = setup line height / payoff height (collages use smaller text so the
    mystery in the picture stays visible, owner sample review 2026-12-22).
    Owner 2026-12-18 "more shocking thumbnails", learned from the top Telugu deep-dive channels
    (research/thumbs/FINDINGS.md, research/thumb_study.py): the WHOLE bright story scene (no cut-out, no dark side),
    a small white setup line + a HUGE red/yellow payoff line with a white and a black outline, an optional red circle
    + arrow on the detail (`pointer`: {"x", "y", "r"} as 0-1 fractions of the frame) and a small badge."""
    src = Image.open(base).convert("RGB")
    im = None
    if cutout:
        try:
            im = _cutout_plate(src)
        except Exception as exc:  # noqa: BLE001
            log.event("thumbnail", f"cut-out failed ({type(exc).__name__}); full scene")
    if im is None and not enhance:
        from PIL import ImageOps
        im = ImageOps.fit(src, (1280, 720), Image.LANCZOS)
    if im is None:
        from PIL import ImageOps, ImageStat
        im = ImageOps.fit(src, (1280, 720), Image.LANCZOS)          # cover-crop, never stretch
        lum = ImageStat.Stat(im.convert("L")).mean[0]
        if lum < 115:                                                # the top thumbnails are never dark
            im = ImageEnhance.Brightness(im).enhance(min(1.6, 115 / max(lum, 40)))
        im = ImageEnhance.Contrast(im).enhance(1.2)
        im = ImageEnhance.Color(im).enhance(1.45)
        im = ImageEnhance.Sharpness(im).enhance(1.5)
    if not pointer and hint:
        pointer = _auto_pointer(im, hint)
        if pointer:
            log.event("thumbnail", f"mystery detail found at {pointer['x']:.2f},{pointer['y']:.2f}: circled")
    if pointer:
        im = _spotlight(im, pointer["x"] * 1280, pointer["y"] * 720)
        # the text goes on the other half from the detail: the circled thing must never sit under the words
        pos = "bottom" if pointer["y"] < 0.5 else "top"
    # a dark band only behind the text, so the scene stays bright
    shade = Image.new("L", (1280, 720), 0)
    d = ImageDraw.Draw(shade)
    for y in range(720):
        t = (y - 400) / 320 if pos == "bottom" else (320 - y) / 320
        d.line([(0, y), (1280, y)], fill=int(max(0.0, min(1.0, t)) * 190))
    im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, shade.filter(ImageFilter.GaussianBlur(12)))
    if pointer:
        cx, cy, r = pointer["x"] * 1280, pointer["y"] * 720, pointer.get("r", 0.09) * 720
        lensed = _magnifier(im, cx, cy, r, text_top=(pos == "top"))
        has_lens = lensed is not im
        im = lensed
        d = ImageDraw.Draw(im)
        for width, col in ((18, "white"), (10, (229, 9, 20))):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=width)
        if not has_lens:                                            # the lens's line already points at it
            ax = cx + (r + 150) * (1 if cx < 640 else -1)            # arrow comes in from the open side
            ay = cy - 110
            ex, ey = cx + (r + 8) * (1 if cx < 640 else -1) * 0.7, cy - r * 0.7
            for width, col in ((22, "white"), (12, (229, 9, 20))):
                d.line([(ax, ay), (ex, ey)], fill=col, width=width)
            ang = math.atan2(ey - ay, ex - ax)
            head = [(ex, ey), (ex - 46 * math.cos(ang - 0.5), ey - 46 * math.sin(ang - 0.5)),
                    (ex - 46 * math.cos(ang + 0.5), ey - 46 * math.sin(ang + 0.5))]
            d.polygon(head, fill=(229, 9, 20), outline="white")
    plate = work / "thumb_plate.png"
    im.save(plate)

    setup, payoff = split_thumb_text(text)
    clean = lambda x: re.sub(r"[{}\\\\]", "", x)                     # noqa: E731
    fill = _COLORS.get(color, _COLORS["red"])
    an = 2 if pos == "bottom" else 8                                 # bottom-centre / top-centre
    font = THUMB_FONT if (settings.FONTS / f"{THUMB_FONT}-Regular.ttf").exists() else settings.CAPTION_FONT
    fonts = settings.FONTS.resolve()
    fontsdir = f":fontsdir='{_ff_path(fonts)}'" if fonts.exists() and any(fonts.iterdir()) else ""

    def render(ev: list[str], dst: Path, q: int = 2) -> None:
        (work / "thumb.ass").write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,{font},100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,0,0,0,0,100,100,0,0,1,9,6,2,40,40,30,1
Style: B,{font},44,&H00FFFFFF,&H00FFFFFF,&H001409E5,&H001409E5,0,0,0,0,100,100,0,0,3,10,0,7,20,20,20,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n", encoding="utf-8")
        _run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", plate.name, "-vf", f"ass=thumb.ass{fontsdir}",
              "-frames:v", "1", "-q:v", str(q), str(dst.resolve())], cwd=work)

    def line(txt: str, size: int, y: int, col: str, outer: int, inner: int) -> list[str]:
        head = f"{{\\an{an}\\pos(640,{y})\\fs{size}"
        ev = [f"Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{head}\\bord{outer}\\shad{outer // 2}\\c{col}\\3c&H000000&}}{clean(txt)}"]
        if inner:
            ev.append(f"Dialogue: 1,0:00:00.00,0:00:05.00,T,,0,0,0,,{head}\\bord{inner}\\shad0\\c{col}\\3c&HFFFFFF&}}{clean(txt)}")
        return ev

    def measure(txt: str, size: int) -> tuple[int, int]:
        """(width, height) in px of the text as libass really draws it (Telugu fonts' tall line boxes make the font
        size alone useless): render it alone at the centre and diff against the plate."""
        from PIL import ImageChops
        probe = work / "thumb_probe.png"
        render([f"Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{{\\an5\\pos(640,360)\\fs{size}\\bord0\\shad0"
                f"\\c&H00FF00&}}{clean(txt)}"], probe)
        diff = ImageChops.difference(Image.open(probe).convert("RGB"), Image.open(plate).convert("RGB")).convert("L")
        box = diff.point(lambda v: 255 if v > 60 else 0).getbbox()
        return (box[2] - box[0], box[3] - box[1]) if box else (0, 0)

    # payoff: as wide as fits (<= 92% of the frame) but at most ~30% of the height; setup ~45% of that height
    w0, h0 = measure(payoff, 100)
    big = int(100 * min(1180 / max(w0, 1), text_h / max(h0, 1))) if w0 else 150
    small = 0
    if setup:
        w1, h1 = measure(setup, 100)
        # owner 2026-12-19 "text visible to all": the setup line is ~2/3 of the payoff's height (was 1/2), on a
        # solid black strip, so it reads at phone size (a thumbnail shows ~250 px wide) over any picture
        small = int(100 * min(1060 / max(w1, 1), setup_ratio * h0 * big / 100 / max(h1, 1))) if w1 else 80
    hb = h0 * big / 100

    def ink(txt: str, size: int, y: int) -> tuple[int, int]:
        """(top, bottom) px of the text's ink when anchored like the real line (\\an at y). Telugu fonts' line boxes
        are far taller than the ink, so stacking by font size put the payoff over the setup (Ramappa test, 2026-12-19)."""
        from PIL import ImageChops
        probe = work / "thumb_probe.png"
        render([f"Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{{\\an{an}\\pos(640,{y})\\fs{size}\\bord0\\shad0"
                f"\\c&H00FF00&}}{clean(txt)}"], probe)
        diff = ImageChops.difference(Image.open(probe).convert("RGB"), Image.open(plate).convert("RGB")).convert("L")
        box = diff.point(lambda v: 255 if v > 60 else 0).getbbox()
        ink.box = box
        return (box[1], box[3]) if box else (y, y)

    def place(big: int, small: int) -> tuple[int, int]:
        hb = h0 * big / 100
        if pos == "bottom":
            y_pay = 700
            y_set = int(y_pay - hb - 22)
            if setup:
                top_pay = ink(payoff, big, y_pay)[0] - 24 - 11           # payoff ink top, minus its outlines
                _, bot_set = ink(setup, small, y_set)
                y_set -= max(0, bot_set + 10 + 16 - top_pay)            # setup ink + its outline end 16 px above it
            # the payoff's INK ends far above its anchor (descender space): drop the block so the ink ends ~44 px above
            # the bottom edge and the subject keeps the top two thirds of the frame
            drop = max(0, 720 - 44 - (ink(payoff, big, y_pay)[1] + 24))
            y_pay += drop
            y_set += drop
        else:
            y_set = 26
            y_pay = int(26 + (h1 * small / 100 + 26 if setup else 0))
            # same ink-based stacking as "bottom": the first line's ink starts ~34 px from the top edge, the payoff's
            # outline starts 16 px below the setup's
            first = setup or payoff
            lift = ink(first, small if setup else big, y_set)[0] - (10 if setup else 35) - 34
            y_set -= lift
            y_pay -= lift
            if setup:
                bot_set = ink(setup, small, y_set)[1] + 10
                top_pay = ink(payoff, big, y_pay)[0] - 35
                y_pay += bot_set + 16 - top_pay
        return y_set, y_pay

    y_set, y_pay = place(big, small)
    if pointer:
        # the circled detail stays clear of the words (2026-12-19 test: the payoff covered the circle's top):
        # shrink both lines up to 45 % until the block ends 20 px before the ring
        ring_top = pointer["y"] * 720 - pointer.get("r", 0.09) * 720 - 20 - 18
        ring_bot = pointer["y"] * 720 + pointer.get("r", 0.09) * 720 + 20 + 18
        for _ in range(6):
            if pos == "top":
                clash = ink(payoff, big, y_pay)[1] + 35 > ring_top
            else:
                clash = (ink(setup, small, y_set)[0] - 16 if setup else ink(payoff, big, y_pay)[0] - 35) < ring_bot
            if not clash:
                break
            big, small = int(big * 0.9), int(small * 0.9)
            y_set, y_pay = place(big, small)
    if setup:
        ink(setup, small, y_set)
        if getattr(ink, "box", None):                       # the black strip behind the setup line
            x0, y0, x1, y1 = ink.box
            pl = Image.open(plate).convert("RGB")
            dd = ImageDraw.Draw(pl)
            dd.rounded_rectangle([x0 - 26, y0 - 16, x1 + 26, y1 + 16], radius=14, fill=(8, 8, 10))
            pl.save(plate)
    ev = (line(setup, small, y_set, "&HFFFFFF&", 6, 0) if setup else []) + line(payoff, big, y_pay, fill, 24, 11)
    if badge:
        ev += [f"Dialogue: 2,0:00:00.00,0:00:05.00,B,,0,0,0,,{{\\an7\\pos(28,24)}}{clean(badge)}"]
    for q in (2, 4, 7):
        render(ev, out, q)
        if out.stat().st_size < 2_000_000:
            break
    log.event("thumbnail", f"{out.name} {out.stat().st_size // 1024} KB, text '{setup} / {payoff}' ({color}, {pos})")
    return out


# ---------- checks ----------

def verify(path: Path, expected: float, min_s: float = 45) -> dict[str, Any]:
    """Refuses to pass a file that is empty, silent, short, wrong size, or has undecodable frames."""
    if not path.exists() or path.stat().st_size == 0:
        raise RuntimeError("output missing or 0 bytes")
    res = subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries",
                          "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,bit_rate,sample_rate",
                          "-of", "json", str(path)], capture_output=True, text=True, check=True)
    info = json.loads(res.stdout)
    streams = info.get("streams", [])
    v = next((s for s in streams if s["codec_type"] == "video"), None)
    a = next((s for s in streams if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    problems = []
    if not a:
        problems.append("no audio stream")
    if not v or v.get("codec_name") != "h264" or (v.get("width"), v.get("height")) != (W, H):
        problems.append(f"bad video stream {v}")
    if v and v.get("r_frame_rate") not in (f"{FPS}/1",):
        problems.append(f"frame rate {v.get('r_frame_rate')}")
    if dur < min_s:
        problems.append(f"duration {dur:.1f}s < {min_s:.0f}s")
    if abs(dur - expected) > 2:
        problems.append(f"duration {dur:.1f}s != narration {expected:.1f}s")
    dec = subprocess.run([settings.binary("ffmpeg"), "-v", "error", "-i", str(path), "-f", "null", "-"], capture_output=True, text=True)
    if dec.returncode != 0 or dec.stderr.strip():
        problems.append(f"decode errors: {dec.stderr.strip()[:300]}")
    vol = subprocess.run([settings.binary("ffmpeg"), "-i", str(path), "-vn", "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True, errors="replace").stderr
    mean = re.search(r"mean_volume: (-?[\d.]+) dB", vol)
    if mean and float(mean.group(1)) < -45:
        problems.append(f"audio near silent ({mean.group(1)} dB)")
    report = {"duration": round(dur, 2), "size_mb": round(path.stat().st_size / 1e6, 1), "video": v, "audio": a,
              "mean_volume_db": float(mean.group(1)) if mean else None, "problems": problems}
    if problems:
        raise RuntimeError("ffprobe checks failed: " + "; ".join(problems))
    return report
