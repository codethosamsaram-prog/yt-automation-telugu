"""Collage thumbnails (owner 2026-12-22): "very high quality thumbnails with lots of images merged", a curiosity
QUESTION at the end of the text (e.g. "ఈ గుడిని ఏలియన్స్ కట్టారా?"), and no shocking avatars/faces.

Two layouts, both leaving the bottom third free for editor.thumbnail()'s 2-line text:
  * "evidence": the bright AI mystery scene full-frame + 2 real archive photos pinned on top like evidence prints
    (white border, slight tilt, drop shadow) + a red arrow from a print to the mystery.
  * "triptych": 3 panels with slanted white dividers: real photo | AI mystery scene (widest) | real photo.

The question text teases the wild theory; the video must answer it honestly (CLAUDE.md PROOF RULES: a debunked or
legend claim is said to be one). Never write a false claim as a statement on a thumbnail.

    python -m ytauto.thumb_collage samples --out thumbs_sample      # the owner's sample sheet (cloud only)
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps, ImageStat

from . import settings

W, H = 1280, 720
RED = (229, 9, 20)


def _open(p: Path) -> Image.Image:
    """Photo upright (phone/camera EXIF rotation applied: a Lepakshi print came out sideways, 2026-12-22)."""
    return ImageOps.exif_transpose(Image.open(p)).convert("RGB")


def _grade(im: Image.Image, colour: float = 1.4) -> Image.Image:
    lum = ImageStat.Stat(im.convert("L")).mean[0]
    if lum < 115:
        im = ImageEnhance.Brightness(im).enhance(min(1.6, 115 / max(lum, 40)))
    im = ImageEnhance.Contrast(im).enhance(1.2)
    im = ImageEnhance.Color(im).enhance(colour)
    return ImageEnhance.Sharpness(im).enhance(1.4)


def _print(photo: Image.Image, w: int, h: int, angle: float) -> Image.Image:
    """An evidence print: cover-cropped photo, white border, tilted, with a soft shadow (RGBA)."""
    pic = _grade(ImageOps.fit(photo, (w, h), Image.LANCZOS), 1.15)
    b = 10
    card = Image.new("RGB", (w + 2 * b, h + 2 * b), "white")
    card.paste(pic, (b, b))
    card = card.convert("RGBA").rotate(angle, resample=Image.BICUBIC, expand=True)
    pad = 30
    out = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), (0, 0, 0, 0))
    shadow = Image.new("RGBA", card.size, (0, 0, 0, 170))
    shadow.putalpha(card.getchannel("A").point(lambda a: 170 if a else 0))
    out.alpha_composite(shadow, (pad + 10, pad + 14))
    out = out.filter(ImageFilter.GaussianBlur(9))
    out.alpha_composite(card, (pad, pad))
    return out


def _arrow(d: ImageDraw.ImageDraw, a: tuple[float, float], b: tuple[float, float], bend: float = 0.25) -> None:
    """A curved red arrow with a white outline from a to b."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    nx, ny = -(b[1] - a[1]) * bend, (b[0] - a[0]) * bend
    pts = [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * (mx + nx) + t * t * b[0],
            (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * (my + ny) + t * t * b[1]) for t in [i / 24 for i in range(25)]]
    for width, col in ((20, "white"), (11, RED)):
        d.line(pts, fill=col, width=width, joint="curve")
    (x1, y1), (x2, y2) = pts[-3], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    head = [(x2 + 10 * math.cos(ang), y2 + 10 * math.sin(ang)),
            (x2 - 44 * math.cos(ang - 0.55), y2 - 44 * math.sin(ang - 0.55)),
            (x2 - 44 * math.cos(ang + 0.55), y2 - 44 * math.sin(ang + 0.55))]
    d.polygon(head, fill=RED, outline="white", width=4)


def evidence(hero: Path, photos: list[Path], out: Path) -> Path:
    bg = _grade(ImageOps.fit(_open(hero), (W, H), Image.LANCZOS)).convert("RGBA")
    spots = [((28, 26), -5.0), ((W - 400, 40), 4.0)]          # top-left and top-right; the text keeps the bottom
    targets = []
    for (xy, ang), ph in zip(spots, photos[:2]):
        card = _print(_open(ph), 330, 220, ang)
        bg.alpha_composite(card, xy)
        targets.append((xy[0] + card.width / 2, xy[1] + card.height - 40))
    d = ImageDraw.Draw(bg)
    if targets:                                                # from the first print toward the mystery in the middle
        sx, sy = targets[0]
        _arrow(d, (sx + 40, sy - 20), (W * 0.45, H * 0.24), bend=-0.3)
    bg.convert("RGB").save(out, quality=95)
    return out


def triptych(hero: Path, photos: list[Path], out: Path) -> Path:
    if len(photos) < 2:
        return evidence(hero, photos, out)
    canvas = Image.new("RGB", (W, H), "black")
    # panel x-ranges at the top and the bottom edge (slanted dividers)
    left = [(0, 0), (370, 0), (300, H), (0, H)]
    mid = [(370, 0), (930, 0), (1000, H), (300, H)]
    right = [(930, 0), (W, 0), (W, H), (1000, H)]
    for poly, src, colour, box in ((left, photos[0], 1.15, (0, 0, 370, H)), (right, photos[1], 1.15, (930, 0, W, H)),
                                   (mid, hero, 1.4, (300, 0, 1000, H))):
        bw, bh = box[2] - box[0], box[3] - box[1]
        pic = _grade(ImageOps.fit(_open(src), (bw, bh), Image.LANCZOS), colour)
        layer = Image.new("RGB", (W, H))
        layer.paste(pic, box[:2])
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).polygon(poly, fill=255)
        canvas = Image.composite(layer, canvas, mask)
    d = ImageDraw.Draw(canvas)
    for a, b in (((370, 0), (300, H)), ((930, 0), (1000, H))):
        d.line([a, b], fill="white", width=12)
    canvas.save(out, quality=95)
    return out


# ---------- the owner's sample sheet (2026-12-22) ----------

SAMPLES = [
    {"name": "kailasa_aliens", "text": "ఈ గుడిని|ఏలియన్స్ కట్టారా?",
     "visual": "the giant Kailasa temple of Ellora carved out of one black basalt cliff, seen from high above at golden "
               "hour, a huge silent glowing disc-shaped craft hovering in the sky above it, a bright beam of light from "
               "the craft onto the temple tower, dust glowing in the beam",
     "photos": ["Kailasa temple Ellora", "Ellora Cave 16 Kailasa"]},
    {"name": "aliens_visiting", "text": "ఏలియన్స్ మన మధ్యే|తిరుగుతున్నారా?",
     "visual": "night sky over a quiet Indian village with paddy fields, palm trees and a small white temple, three "
               "bright glowing orbs in a perfect triangle hovering low above the fields, their light reflecting in the "
               "flooded paddy, milky way behind",
     "photos": ["Giant Metrewave Radio Telescope", "Hubble Ultra Deep Field"]},
    {"name": "konark_magnet", "text": "ఈ గుడి అయస్కాంతం|ఓడల్ని లాగిందా?",
     "visual": "the Konark Sun Temple stone chariot by a stormy sea, a giant glowing magnet stone on top of its tower "
               "pulling an old wooden sailing ship toward the shore, visible blue magnetic field lines in the air",
     "photos": ["Konark Sun Temple wheel", "Konark Sun Temple"]},
    {"name": "roopkund_lake", "text": "ఈ సరస్సులో 300 మంది|ఎలా చనిపోయారు?",
     "visual": "a small frozen Himalayan lake high among snowy peaks, hundreds of ancient bones and skulls visible "
               "under clear blue ice and scattered on the rocky shore, eerie cold light, storm clouds above",
     "photos": ["Roopkund lake", "Roopkund skeletons"]},
    {"name": "lepakshi_pillar", "text": "ఈ స్తంభం|గాల్లో వేలాడుతుందా?",
     "visual": "inside the carved stone hall of the Lepakshi temple, one ornate Vijayanagara granite pillar hanging "
               "in the air with a clear gap under its base, a thin cloth floating through the gap, golden light "
               "glowing under the pillar",
     "photos": ["Lepakshi hanging pillar", "Lepakshi temple"]},
]


def _photos(queries: list[str]) -> list[Path]:
    sys.path.insert(0, str(settings.ROOT / "motion"))
    from pipeline import archive  # noqa: E402
    got, seen = [], set()
    for q in queries:
        try:
            for c in archive.search(q, n=8)[:6]:
                if archive.key(c) in seen or c.get("title") in seen:
                    continue
                f = archive.full(c)
                if f:
                    seen |= {archive.key(c), c.get("title")}
                    got.append(Path(f) if Path(f).is_absolute() else settings.ROOT / f)
                    print(f"[collage] '{q}' -> {c.get('title', '')[:70]}", flush=True)
                    break
        except Exception as exc:  # noqa: BLE001
            print(f"[collage] '{q}' failed: {exc}", flush=True)
    return got


def samples(out: Path) -> None:
    from . import editor
    from . import scenes as ai_scenes
    out.mkdir(parents=True, exist_ok=True)
    work = out / "work"
    work.mkdir(exist_ok=True)
    class _Log:
        def event(self, step, msg):
            print(f"[{step}] {msg}", flush=True)
    log = _Log()
    made = []
    for i, s in enumerate(SAMPLES):
        errs: list[str] = []
        got = ai_scenes.shot(s["visual"], {}, seed=900 + i, errors=errs, style=ai_scenes.THUMB_STYLE)
        if not got:
            print(f"[collage] {s['name']}: no AI image ({'; '.join(errs)[:200]})", flush=True)
            continue
        hero = Path(got["file"])
        photos = _photos(s["photos"])
        for layout, fn in (("A_evidence", evidence), ("B_triptych", triptych)):
            plate = work / f"{s['name']}_{layout}_plate.jpg"
            fn(hero, photos, plate)
            dst = out / f"{s['name']}_{layout}.jpg"
            editor.thumbnail(plate, s["text"], work, dst, log, color=("red", "yellow")[i % 2], enhance=False,
                             text_h=135, setup_ratio=0.55)
            made.append(dst.name)
    (out / "made.json").write_text(json.dumps(made, indent=1), encoding="utf-8")
    print(f"[collage] {len(made)} thumbnails in {out}", flush=True)


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["samples"])
    ap.add_argument("--out", type=Path, default=Path("thumbs_sample"))
    a = ap.parse_args()
    samples(a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
