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


def thumbnail(base: Path, text: str, work: Path, out: Path, log, cutout: bool = True) -> Path:
    """cutout=False keeps the whole scene (variants: the cut-out dropped the story, e.g. a boulder without its temple)."""
    src = Image.open(base).convert("RGB")
    im = None
    try:
        im = _cutout_plate(src) if cutout else None
    except Exception as exc:  # noqa: BLE001 - the classic plate below is always available
        log.event("thumbnail", f"cut-out failed ({type(exc).__name__}); classic plate")
    style = "cut-out" if im is not None else "classic"
    if im is None:
        im = src.resize((1280, 720), Image.LANCZOS)
        im = ImageEnhance.Contrast(im).enhance(1.35)
        im = ImageEnhance.Color(im).enhance(1.3)
        im = ImageEnhance.Sharpness(im).enhance(1.6)
    shade = Image.new("L", (1280, 720), 0)
    d = ImageDraw.Draw(shade)
    for x in range(1280):  # dark left side for the text, subject stays bright on the right
        d.line([(x, 0), (x, 720)], fill=int(max(0, 200 - x * 0.28)))
    im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, shade.filter(ImageFilter.GaussianBlur(20)))
    plate = work / "thumb_plate.png"
    im.save(plate)
    words = text.split()
    line1, line2 = (" ".join(words[:1]), " ".join(words[1:])) if len(words) > 1 else (text, "")
    size = 150 if max(len(line1), len(line2)) <= 8 else 118
    ass = work / "thumb.ass"
    body = r"{\c&H00E5FF&}" + re.sub(r"[{}\\]", "", line1) + (r"\N{\c&HFFFFFF&}" + re.sub(r"[{}\\]", "", line2) if line2 else "")
    ass.write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,{settings.CAPTION_FONT},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&HAA000000,1,0,0,0,100,100,0,0,1,9,6,1,55,40,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{body}
""", encoding="utf-8")
    fonts = settings.FONTS.resolve()
    fontsdir = f":fontsdir='{_ff_path(fonts)}'" if any(fonts.iterdir()) else ""
    for q in (2, 4, 7):
        _run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", plate.name, "-vf", f"ass=thumb.ass{fontsdir}",
              "-frames:v", "1", "-q:v", str(q), str(out.resolve())], cwd=work)
        if out.stat().st_size < 2_000_000:
            break
    log.event("thumbnail", f"{out.name} {out.stat().st_size // 1024} KB, {style}, text '{text}'")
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
