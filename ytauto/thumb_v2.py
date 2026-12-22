"""Thumbnail v2 (owner 2026-12-22: "text is boring and hides the images; if we talk about aliens, SHOW aliens; mix
English text; learn from famous channels like VR Raja Facts and ThinkDeep").

Learned from research/thumbs/vrrajafacts_top.jpg + thinkdeep_top.jpg (top 24 of each, 2026-12-22):
  * text FRAMES the subject: a short line at the TOP, the big payoff at the BOTTOM, the middle stays free;
    no black boxes. Thick black outline + a hard 3D drop (extruded) shadow, a white inner rim, slight tilt.
  * English + Telugu mixed: a short English line in caps (place, number, date) and an English KEYWORD in the payoff
    in yellow ("ALIENS"), the rest in Telugu (VR Raja: "WORLD END?", "LODGE MU*DER", "... ALIENS కట్టారా?").
  * the theory is SHOWN in the picture (UFOs and alien beings over Kailasa), plus one real "proof" photo, a red ring
    on the key detail and an arrow from the proof to it.
  * Questions, not claims: the thumbnail asks the wild theory, the video answers it honestly (PROOF RULES).
Fonts: Anton (English, OFL) + Ramabhadra (Telugu, OFL) in assets/fonts; libass renders (Pillow can't shape Telugu).

    python -m ytauto.thumb_v2 samples --out thumbs_v2      # the owner's 3 samples (cloud only)
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps, ImageStat

from . import settings

W, H = 1280, 720
FONTS = settings.ROOT / "assets" / "fonts"
EN_FONT, TE_FONT = "Anton", "Ramabhadra"
ASS_COL = {"white": "&HFFFFFF&", "yellow": "&H00D4FF&", "red": "&H1409E5&", "cyan": "&HFFE000&", "black": "&H000000&"}
RED = (229, 9, 20)


# ---------- picture ----------

def _open(p: Path) -> Image.Image:
    return ImageOps.exif_transpose(Image.open(p)).convert("RGB")


def _grade(im: Image.Image) -> Image.Image:
    lum = ImageStat.Stat(im.convert("L")).mean[0]
    if lum < 110:
        im = ImageEnhance.Brightness(im).enhance(min(1.5, 110 / max(lum, 40)))
    im = ImageEnhance.Contrast(im).enhance(1.18)
    im = ImageEnhance.Color(im).enhance(1.35)
    return ImageEnhance.Sharpness(im).enhance(1.5)


def _vignette(im: Image.Image, strength: float = 0.45) -> Image.Image:
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-W * 0.15, -H * 0.25, W * 1.15, H * 1.25], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(120))
    dark = ImageEnhance.Brightness(im).enhance(1 - strength)
    return Image.composite(im, dark, mask)


def _proof(photo: Path, r: int) -> Image.Image:
    """A real photo in a round 'proof' frame: white + red rings, soft shadow (RGBA)."""
    pic = _grade(ImageOps.fit(_open(photo), (2 * r, 2 * r), Image.LANCZOS))
    m = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    pad = 34
    out = Image.new("RGBA", (2 * r + 2 * pad, 2 * r + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([pad + 8, pad + 12, pad + 2 * r + 8, pad + 2 * r + 12], fill=(0, 0, 0, 180))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    out.paste(pic, (pad, pad), m)
    d = ImageDraw.Draw(out)
    d.ellipse([pad - 4, pad - 4, pad + 2 * r + 4, pad + 2 * r + 4], outline="white", width=12)
    d.ellipse([pad - 12, pad - 12, pad + 2 * r + 12, pad + 2 * r + 12], outline=RED, width=8)
    return out


def _arrow(d: ImageDraw.ImageDraw, a, b, bend: float = 0.25) -> None:
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    nx, ny = -(b[1] - a[1]) * bend, (b[0] - a[0]) * bend
    pts = [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * (mx + nx) + t * t * b[0],
            (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * (my + ny) + t * t * b[1]) for t in [i / 30 for i in range(31)]]
    for width, col in ((22, "white"), (12, RED)):
        d.line(pts, fill=col, width=width, joint="curve")
    (x1, y1), (x2, y2) = pts[-4], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    head = [(x2 + 12 * math.cos(ang), y2 + 12 * math.sin(ang)),
            (x2 - 48 * math.cos(ang - 0.55), y2 - 48 * math.sin(ang - 0.55)),
            (x2 - 48 * math.cos(ang + 0.55), y2 - 48 * math.sin(ang + 0.55))]
    d.polygon(head, fill=RED, outline="white", width=4)


def plate(hero: Path, proof: Path | None, ring: dict | None, proof_side: str, out: Path) -> Path:
    """hero scene + round real-photo proof on one side + a red ring on the key detail + an arrow proof -> ring."""
    im = _vignette(_grade(ImageOps.fit(_open(hero), (W, H), Image.LANCZOS))).convert("RGBA")
    d = ImageDraw.Draw(im)
    if ring:
        cx, cy, r = ring["x"] * W, ring["y"] * H, max(ring.get("r", 0.08), 0.06) * H
        for width, col in ((16, "white"), (9, RED)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=width)
    if proof:
        p = _proof(proof, 118)
        x = W - p.width - 6 if proof_side == "right" else 6
        y = int(H * 0.42 - p.height / 2)
        im.alpha_composite(p, (x, y))
        if ring:
            sx = x + (34 if proof_side == "right" else p.width - 34)
            sy = y + p.height * 0.35
            tx = cx + (r + 14) * (1 if proof_side == "right" else -1)
            _arrow(ImageDraw.Draw(im), (sx, sy), (tx, cy), bend=0.28 if proof_side == "right" else -0.28)
    im.convert("RGB").save(out, quality=95)
    return out


# ---------- text (libass) ----------

def _segs(parts: list[tuple[str, str]]) -> str:
    """[(text, colour)] -> ASS runs; Latin runs in Anton, Telugu runs in Ramabhadra."""
    out = []
    for text, col in parts:
        for run in re.findall(r"[A-Za-z0-9 .,:!?*'\-₹%]+|[^A-Za-z0-9 .,:!?*'\-₹%]+", text):
            font = EN_FONT if re.match(r"[A-Za-z0-9]", run.strip() or "x") else TE_FONT
            out.append(f"{{\\fn{font}\\c{ASS_COL[col]}}}{run}")
    return "".join(out)


def _ass(events: list[str], work: Path) -> Path:
    p = work / "v2.ass"
    p.write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Ramabhadra,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(events) + "\n", encoding="utf-8")
    return p


def _render(base: Path, events: list[str], work: Path, dst: Path, q: int = 2) -> None:
    from .editor import _ff_path
    _ass(events, work)
    subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", str(base.resolve()), "-vf",
                    f"ass=v2.ass:fontsdir='{_ff_path(FONTS.resolve())}'", "-frames:v", "1", "-q:v", str(q),
                    str(dst.resolve())], cwd=work, check=True)


def _ink(base: Path, body: str, size: int, work: Path) -> tuple[int, int, int, int]:
    """bbox of the text's ink at the frame centre (Telugu line boxes are far taller than the ink)."""
    probe = work / "probe.png"
    flat = re.sub(r"\\c&H[0-9A-F]+&", r"\\c&H00FF00&", body)
    _render(base, [f"Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{{\\an5\\pos(640,360)\\fs{size}\\bord0\\shad0}}{flat}"],
            work, probe)
    # compare with the SAME ffmpeg path and no text: decoding the jpg in Pillow instead differs by >60 on saturated
    # neon areas (cyan beam, red ring) and the whole area counted as "ink" -> tiny text (samples 2+3, 2026-12-22)
    blank = work / f"blank_{base.stem}.png"
    if not blank.exists() or blank.stat().st_mtime < base.stat().st_mtime:
        _render(base, [], work, blank)
    diff = ImageChops.difference(Image.open(probe).convert("RGB"), Image.open(blank).convert("RGB")).convert("L")
    box = diff.point(lambda v: 255 if v > 60 else 0).getbbox()
    return box or (640, 360, 640, 360)


def _line(body: str, size: int, cx: float, cy: float, tilt: float, bord: int, depth: int, glow: str | None) -> list[str]:
    """One line: glow, 3D extrusion, black outline, white inner rim, fill. (cx, cy) = centre of its ink."""
    head = lambda x, y, extra: (f"{{\\an5\\pos({x:.0f},{y:.0f})\\org({cx:.0f},{cy:.0f})\\frz{tilt}\\fs{size}"  # noqa: E731
                                f"\\shad0{extra}}}")
    plain = re.sub(r"\\c&H[0-9A-F]+&", "", body)
    ev = []
    if glow:
        ev.append(f"Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{head(cx, cy, f'\\bord{bord + 14}\\blur18\\3c{ASS_COL[glow]}\\1a&HFF&\\3a&H70&')}{plain}")
    for k in range(depth, 0, -1):                       # extruded block shadow down-right
        ev.append(f"Dialogue: 1,0:00:00.00,0:00:05.00,T,,0,0,0,,{head(cx + k * 1.6, cy + k * 1.9, f'\\bord{bord}\\c&H000000&\\3c&H000000&')}{plain}")
    ev.append(f"Dialogue: 2,0:00:00.00,0:00:05.00,T,,0,0,0,,{head(cx, cy, f'\\bord{bord}\\3c&H000000&')}{body}")
    return ev


def render(base_plate: Path, top: list[tuple[str, str]], bottom: list[tuple[str, str]], work: Path, out: Path,
           banner: bool = False, flip: bool = False) -> Path:
    """top = small line framing the subject from above, bottom = the big payoff; both as [(text, colour)].
    flip=True (the key subject sits low in the picture): the big payoff goes to the TOP, the small line to the bottom."""
    work.mkdir(parents=True, exist_ok=True)
    tb, bb = _segs(top), _segs(bottom)
    # fit: bottom ink <= 1190 px wide and <= 150 px tall; top <= 1000 wide and <= 78 tall
    x0, y0, x1, y1 = _ink(base_plate, bb, 100, work)
    bsize = int(100 * min(1190 / max(x1 - x0, 1), 150 / max(y1 - y0, 1)))
    bx0, by0, bx1, by1 = _ink(base_plate, bb, bsize, work)
    x0, y0, x1, y1 = _ink(base_plate, tb, 100, work)
    tsize = int(100 * min(1000 / max(x1 - x0, 1), 78 / max(y1 - y0, 1)))
    tx0, ty0, tx1, ty1 = _ink(base_plate, tb, tsize, work)
    # the probe drew each line with \\an5 at (640, 360): its ink centre is off that point (Telugu line boxes), so
    # place lines by where their INK should be: top ink starts 30 px from the top, bottom ink ends 34 px above the edge
    tcy = 30 + (ty1 - ty0) / 2                           # wanted ink centres
    bcy = H - 34 - (by1 - by0) / 2
    if flip:
        bcy = 28 + (by1 - by0) / 2
        tcy = H - 32 - (ty1 - ty0) / 2
    t_off = ((tx0 + tx1) / 2 - 640, (ty0 + ty1) / 2 - 360)
    b_off = ((bx0 + bx1) / 2 - 640, (by0 + by1) / 2 - 360)
    ev = []
    base = base_plate
    if banner:                                          # ThinkDeep's red banner under the small line (tilted)
        pl = Image.open(base_plate).convert("RGB")
        bw, bh = (tx1 - tx0) + 60, (ty1 - ty0) + 34
        ban = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        ImageDraw.Draw(ban).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=16, fill=(*RED, 255), outline="white", width=5)
        ban = ban.rotate(-2, resample=Image.BICUBIC, expand=True)   # same tilt as the text (\\frz-2)
        pl.paste(ban, (int(640 - ban.width / 2), int(tcy - ban.height / 2)), ban)
        base = work / "banner_plate.jpg"
        pl.save(base, quality=95)
        ev += _line(tb, tsize, 640 - t_off[0], tcy - t_off[1], -2, 6, 0, None)
    else:
        ev += _line(tb, tsize, 640 - t_off[0], tcy - t_off[1], -2, 9, 5, None)
    ev += _line(bb, bsize, 640 - b_off[0], bcy - b_off[1], 2, 15, 9, "yellow")
    for q in (2, 4, 7):
        _render(base, ev, work, out, q)
        if out.stat().st_size < 2_000_000:
            break
    return out


# ---------- the owner's 3 samples (2026-12-22) ----------

SAMPLES = [
    {"name": "1_kailasa_aliens",
     "top": [("ONE ROCK. 2 LAKH TONS.", "white")],
     "bottom": [("ALIENS", "yellow"), (" చెక్కారా?", "white")],
     "visual": "the giant Kailasa temple of Ellora carved out of one black basalt cliff, in the centre of the frame, "
               "seen from above at dusk; a colossal alien mothership with glowing blue rings hovering in the sky above, "
               "two smaller silver flying saucers, three tall thin grey alien beings with big black almond eyes "
               "standing on the cliff edge beside the temple looking down at it, a green beam from the mothership "
               "cutting the rock with bright sparks and dust, dramatic purple and orange sky",
     "ring_hint": "the grey alien beings standing on the cliff", "proof": "Ellora Cave 16 Kailasa", "side": "right",
     "banner": False},
    {"name": "2_aliens_visiting",
     "top": [("మనకు తెలియకుండా", "white")],
     "bottom": [("ALIENS", "yellow"), (" వస్తున్నారా?", "white")],
     "visual": "night over a sleeping Indian village with paddy fields, coconut palms, tiled-roof houses with every light "
               "off and a small white temple, a huge black triangular UFO with three bright white lights hovering low "
               "above the fields, a blue light beam from it onto the paddy, one tall thin grey alien being with big "
               "black eyes standing in the flooded field lit by the beam, cows asleep, milky way overhead",
     "ring_hint": "the grey alien being standing in the field", "proof": "Giant Metrewave Radio Telescope",
     "side": "left", "banner": True},
    {"name": "3_roopkund_sky",
     "top": [("300 SKELETONS", "white")],
     "bottom": [("ఆకాశం నుంచి ", "white"), ("మరణం", "yellow"), ("?", "white")],
     "visual": "a small frozen Himalayan lake high among snowy peaks, hundreds of ancient bones and skulls under clear "
               "blue ice and scattered on the rocky shore, a violent storm above with huge round hailstones the size of "
               "cricket balls falling and smashing on the rocks, lightning in dark clouds, eerie cold blue light",
     "ring_hint": "a skull under the ice", "proof": "Human Skeletons in Roopkund Lake", "side": "right",
     "banner": False},
]


def samples(out: Path) -> None:
    from . import editor
    from . import scenes as ai_scenes
    from .thumb_collage import _photos
    out.mkdir(parents=True, exist_ok=True)
    work = out / "work"
    work.mkdir(exist_ok=True)
    made = []
    for i, s in enumerate(SAMPLES):
        errs: list[str] = []
        got = ai_scenes.shot(s["visual"], {}, seed=1200 + i, errors=errs, style=ai_scenes.THUMB_STYLE.replace(
            "NO people, no faces, no human figures, no characters, no avatars", "no humans, no human faces"))
        if not got:
            print(f"[v2] {s['name']}: no AI image ({'; '.join(errs)[:200]})", flush=True)
            continue
        hero = Path(got["file"])
        ring = None
        try:
            ring = editor._auto_pointer(_grade(ImageOps.fit(_open(hero), (W, H), Image.LANCZOS)), s["ring_hint"])
        except Exception as exc:  # noqa: BLE001
            print(f"[v2] ring finder failed: {exc}", flush=True)
        flip = bool(ring and ring["y"] > 0.58)              # subject low -> big text on top, it stays visible
        if ring and (ring["y"] < 0.16 or ring["y"] > 0.86):   # inside a text band either way: no ring
            ring = None
        print(f"[v2] {s['name']}: ring {ring} flip {flip}", flush=True)
        proofs = _photos([s["proof"]])
        pl = plate(hero, proofs[0] if proofs else None, ring, s["side"], work / f"{s['name']}_plate.jpg")
        dst = out / f"{s['name']}.jpg"
        render(pl, s["top"], s["bottom"], work, dst, banner=s["banner"], flip=flip)
        made.append(dst.name)
        print(f"[v2] {dst.name} {dst.stat().st_size // 1024} KB", flush=True)
    (out / "made.json").write_text(json.dumps(made, indent=1), encoding="utf-8")


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["samples"])
    ap.add_argument("--out", type=Path, default=Path("thumbs_v2"))
    a = ap.parse_args()
    samples(a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
