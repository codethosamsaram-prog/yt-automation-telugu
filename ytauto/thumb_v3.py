"""Thumbnail v3 (owner 2026-12-22: "study the latest research, internet, GitHub and the top channels getting millions
of views, and do it properly"). Evidence (research/thumbs/FINDINGS.md "v3"):

* vidIQ Research, 500 breakout thumbnails (June 2026): a face in 69% (80% of the top 50) but an EXAGGERATED face in
  only 5%; most use 3 words or fewer; the most common top-50 layout = one subject filling ~1/3 of the frame + a short
  bold hook; avoid YouTube's own red/white/black as the main colours; bright subject on a darker background.
* YTShorts-92K (arXiv 2611.13002): thumbnail features correlate only weakly with views: topic/title decide, the
  thumbnail must just be clear.
* Top-16 sheets of Dhruv Rathee (median 13M), Nitish Rajput (8M), Johnny Harris (3.6M), MagnatesMedia (0.76M),
  ThinkDeep, VR Raja Facts (research/thumbs/*_top.jpg): 1-3 BIG English words + a small coloured label box
  (Dhruv: "NORTH KOREA" + red "EXPOSED"); ONE huge close-up subject on one side (his alien video = a giant calm alien
  face); a red circle + arrow on a tiny detail; small year/number tags (Nitish: "1528 | 2024").

So: background story scene (full frame) + a BIG close-up subject cut out (rembg) on the LEFT with a rim glow (a calm
alien face, a skull: our "face" without a human avatar) + on the RIGHT 1-3 huge English words, a red label box with
the Telugu question, an optional yellow tag; a red ring + arrow on the detail in the scene.

APPROVED by the owner 2026-12-22 ("from future create this kind of interesting thumbnails"): main.py makes every video's
thumbnail here from the board's `thumbnail_design` (schema: writer.ThumbDesign).

    python -m ytauto.thumb_v3 samples --boards boards/queue/barbarika.json --out thumbs_v3      # cloud only
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from .thumb_v2 import ASS_COL, FONTS, H, RED, W, _arrow, _ink, _open, _render, _segs, _vignette


ROOT = Path(__file__).resolve().parents[1]


def cutout(src: Path) -> Image.Image | None:
    """The close-up subject without its background (RGBA, cropped to the subject); None if the mask looks wrong."""
    from rembg import new_session, remove
    im = _open(src)
    rgba = remove(im, session=new_session("isnet-general-use"))
    # faint leftovers of the background (alpha < 70) showed as ghost smears beside the subject (Konark sample 2026-12-22)
    a = rgba.getchannel("A").point(lambda v: 0 if v < 70 else min(255, (v - 70) * 255 // 150))
    rgba.putalpha(a)
    box = a.point(lambda v: 255 if v > 100 else 0).getbbox()
    area = sum(a.point(lambda v: 1 if v > 100 else 0).getdata()) / (im.width * im.height)
    print(f"[v3] cut-out area {area:.2f}", flush=True)
    if not box or not 0.06 <= area <= 0.85:
        return None
    return rgba.crop(box)


def _grade(im: Image.Image) -> Image.Image:
    """Light grade only: realistic photos must stay real (v2's +35% colour made everything look painted)."""
    from PIL import ImageStat
    lum = ImageStat.Stat(im.convert("L")).mean[0]
    if lum < 95:
        im = ImageEnhance.Brightness(im).enhance(min(1.3, 95 / max(lum, 40)))
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = ImageEnhance.Color(im).enhance(1.06)
    return ImageEnhance.Sharpness(im).enhance(1.2)


def _soft_edges(a: Image.Image, fade: int = 70) -> Image.Image:
    """Where the subject was cut by its own image frame (a straight edge of solid alpha), fade it out instead of a
    hard square edge (v3 samples 1-2, 2026-12-22). The bottom edge stays: the subject stands on the frame there."""
    import numpy as np
    m = np.asarray(a, dtype=np.float32)
    h, w = m.shape
    for side in ("top", "left", "right"):
        edge = {"top": m[0, :], "left": m[:, 0], "right": m[:, -1]}[side]
        if (edge > 128).mean() < 0.15:
            continue
        ramp = np.clip(np.arange(fade, dtype=np.float32) / fade, 0, 1)
        if side == "top":
            m[:fade, :] *= ramp[:, None][: min(fade, h)]
        elif side == "left":
            m[:, :fade] *= ramp[None, :][:, : min(fade, w)]
        else:
            m[:, -fade:] *= ramp[::-1][None, :][:, : min(fade, w)]
    return Image.fromarray(m.astype("uint8"), "L")


def _font(size: int):
    from PIL import ImageFont
    return ImageFont.truetype(str(FONTS / "Anton-Regular.ttf"), size)


def _card(photo: Path, w: int, h: int, caption: str, angle: float) -> Image.Image:
    """A real photo as a pinned evidence print: white border, English caption strip, slight tilt, drop shadow
    (owner 2026-12-22 "more info and more images in the thumbnail"; Johnny Harris / MagnatesMedia evidence prints)."""
    ph = ImageOps.fit(_open(photo), (w, h), Image.LANCZOS)
    ph = ImageEnhance.Contrast(ph).enhance(1.06)
    b, cap = 9, 40
    card = Image.new("RGBA", (w + 2 * b, h + b + cap), (250, 250, 246, 255))
    card.paste(ph, (b, b))
    d = ImageDraw.Draw(card)
    f = _font(28)
    tw = d.textlength(caption, font=f)
    while tw > w and f.size > 16:
        f = _font(f.size - 2)
        tw = d.textlength(caption, font=f)
    d.text(((card.width - tw) / 2, h + b + 3), caption, font=f, fill=(20, 20, 20))
    card = card.rotate(angle, resample=Image.BICUBIC, expand=True)
    out = Image.new("RGBA", (card.width + 24, card.height + 24), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 170))
    sh.putalpha(card.getchannel("A").point(lambda v: v * 0.65).filter(ImageFilter.GaussianBlur(8)))
    out.alpha_composite(sh, (14, 16))
    out.alpha_composite(card, (4, 4))
    return out


def _chip(im: Image.Image, xy: tuple[int, int], text: str, num: str = "") -> None:
    """A small black info pill: yellow number + white words ("2,00,000 TONS  ONE ROCK")."""
    d = ImageDraw.Draw(im)
    f = _font(34)
    nw = d.textlength(num + "  ", font=f) if num else 0
    tw = d.textlength(text, font=f)
    x, y = xy
    d.rounded_rectangle([x, y, x + nw + tw + 36, y + 54], radius=14, fill=(10, 10, 10, 235), outline=(255, 212, 0, 255), width=3)
    if num:
        d.text((x + 18, y + 4), num, font=f, fill=(255, 212, 0))
    d.text((x + 18 + nw, y + 4), text, font=f, fill=(255, 255, 255))


def plate(bg: Path, subject: Image.Image | None, glow: tuple[int, int, int], ring: dict | None, out: Path,
          cards: list[tuple[Path, str]] | None = None, chips: list[tuple[str, str]] | None = None,
          story: bool = False) -> Path:
    im = _vignette(_grade(ImageOps.fit(_open(bg), (W, H), Image.LANCZOS)), 0.25)
    # the text side (right) a little darker so the words pop; the scene stays visible
    shade = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shade).rectangle([int(W * 0.5), 0, W, H], fill=70)
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, shade.filter(ImageFilter.GaussianBlur(120)))
    im = im.convert("RGBA")
    sub_box = None
    if subject is not None:
        sc = min(H * (0.86 if cards else 0.98) / subject.height, W * (0.44 if cards else 0.50) / subject.width)
        sub = subject.resize((max(1, round(subject.width * sc)), max(1, round(subject.height * sc))), Image.LANCZOS)
        sub = ImageEnhance.Contrast(ImageEnhance.Sharpness(sub).enhance(1.15)).enhance(1.05)
        a = _soft_edges(sub.getchannel("A"))
        sub.putalpha(a)
        pad = 50                                       # room for the glow, so it is never cut square
        big = Image.new("L", (sub.width + 2 * pad, sub.height + 2 * pad), 0)
        big.paste(a, (pad, pad))
        x, y = 10, H - sub.height
        sub_box = (x, y, x + sub.width, H)
        halo = Image.new("RGBA", big.size, (*glow, 255))
        halo.putalpha(big.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(30)).point(lambda v: v * 0.55))
        im.alpha_composite(halo, (x - pad, y - pad)) if x - pad >= 0 else im.paste(halo, (x - pad, y - pad), halo)
        rim = Image.new("RGBA", sub.size, (255, 255, 255, 255))
        rim.putalpha(_soft_edges(a.filter(ImageFilter.MaxFilter(3))).point(lambda v: v * 0.5))
        im.alpha_composite(rim, (x, y))
        im.alpha_composite(sub, (x, y))
    if ring:                                           # the ring must sit on open scene: not on the subject or words
        cx, cy, r = ring["x"] * W, ring["y"] * H, max(ring.get("r", 0.07), 0.055) * H
        hits_sub = sub_box and cx + r > sub_box[0] and cx - r < sub_box[2] + 20 and cy + r > sub_box[1]
        hits_text = cx + r > W * 0.5 and cy - r < H * 0.62
        if hits_sub or hits_text or cy + r > H - 8:
            print(f"[v3] ring {ring} would be hidden, dropped", flush=True)
            ring = None
    if ring:
        d = ImageDraw.Draw(im)
        for width, col in ((15, "white"), (9, RED)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=width)
        sx = cx + 230 if cx + 230 < W - 30 else cx - 230          # always a long, visible arrow from open sky
        sy = max(cy - 190, H * 0.64)
        tip = (cx + r * 0.8 if sx > cx else cx - r * 0.8, cy - r * 0.6)
        _arrow(ImageDraw.Draw(im), (sx, sy), tip, bend=0.3)
    if cards:                                          # 2 real evidence prints, bottom right, tilted apart
        ring = None
        slots = [(640, 440, -4.0), (955, 452, 3.5)] if len(cards) > 1 else [(560, 470, -3.0) if story else (800, 440, -3.0)]
        for (photo, cap), (x, y, ang) in zip(cards, slots):
            c = _card(photo, 270, 172, cap, ang)
            im.alpha_composite(c, (x, y))
    if chips:                                          # info pills, top left over the sky
        for k, (num, text) in enumerate(chips[:2]):
            _chip(im, (22, 22 + k * 66), text, num)
    im.convert("RGB").save(out, quality=95)
    return out


def _box(base: Path, xywh: tuple[float, float, float, float], fill, out: Path, angle: float = 0) -> Path:
    pl = Image.open(base).convert("RGB")
    x, y, w, h = xywh
    b = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle([0, 0, int(w) - 1, int(h) - 1], radius=12, fill=(*fill, 255))
    if angle:
        b = b.rotate(angle, resample=Image.BICUBIC, expand=True)
    pl.paste(b, (int(x + w / 2 - b.width / 2), int(y + h / 2 - b.height / 2)), b)
    pl.save(out, quality=95)
    return out


def _ev(body: str, size: int, cx: float, cy: float, bord: int, shadow: int, tilt: float = 0) -> list[str]:
    h = lambda x, y, extra: f"{{\\an5\\pos({x:.0f},{y:.0f})\\org({cx:.0f},{cy:.0f})\\frz{tilt}\\fs{size}\\shad0{extra}}}"  # noqa: E731
    import re
    plain = re.sub(r"\\c&H[0-9A-F]+&", "", body)
    ev = []
    if shadow:
        ev.append(f"Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{h(cx + shadow, cy + shadow, f'\\bord{bord}\\blur3\\c&H000000&\\3c&H000000&\\1a&H40&\\3a&H40&')}{plain}")
    ev.append(f"Dialogue: 1,0:00:00.00,0:00:05.00,T,,0,0,0,,{h(cx, cy, f'\\bord{bord}\\3c&H000000&')}{body}")
    return ev


def _label_lines(base: Path, label: str, work: Path, max_w: float, max_h: float, wrap: bool) -> tuple[list[str], int]:
    """(lines, size) of the red box question: two lines when that makes the letters clearly bigger. On one line a long
    question shrank until nobody could read it on a phone (2026-12-24: 1.4% clicked, 78% of watch time is on phones)."""
    def fit(body: str) -> int:
        x0, y0, x1, y1 = _ink(base, body, 100, work)
        return int(100 * min(max_w / max(x1 - x0, 1), max_h / max(y1 - y0, 1)))
    best = [_segs([(label, "white")])]
    size = fit(best[0])
    words = label.split()
    if wrap and len(words) > 1:
        k = min(range(1, len(words)), key=lambda k: abs(len(" ".join(words[:k])) - len(" ".join(words[k:]))))
        two = [_segs([(" ".join(w), "white")]) for w in (words[:k], words[k:])]
        s2 = min(fit(x) for x in two)
        if s2 >= size * 1.25:
            best, size = two, s2
    return best, size


def render(base: Path, big: list[tuple[str, str]], label: str, tag: str, work: Path, out: Path,
           compact: bool = False, story: bool = False, wide: bool = False) -> Path:
    """Right side: the 1-3 BIG words (top), a red label box with the Telugu question under them, a yellow tag."""
    work.mkdir(parents=True, exist_ok=True)
    side_cx = W * 0.745                                # centre of the right half (the subject has the left)
    bb = _segs(big)
    x0, y0, x1, y1 = _ink(base, bb, 100, work)
    bsize = int(100 * min((500 if story and not wide else 590) / max(x1 - x0, 1), (150 if compact else 210) / max(y1 - y0, 1)))
    bx0, by0, bx1, by1 = _ink(base, bb, bsize, work)
    lines, lsize = _label_lines(base, label, work, 580 if story else 540, 88 if story else 78 if compact else 88,
                                wrap=story or not compact)
    inks = [_ink(base, x, lsize, work) for x in lines]
    b_off = ((bx0 + bx1) / 2 - 640, (by0 + by1) / 2 - 360)
    gap = 20
    bh, lh = by1 - by0, sum(i[3] - i[1] for i in inks) + gap * (len(inks) - 1)
    top = (40 if not tag else 112) - (12 if compact else 0)
    bcy = top + bh / 2
    lcy = top + bh + 34 + lh / 2 + 16
    # red label box behind the Telugu line (Dhruv's "EXPOSED" box)
    lw = max(i[2] - i[0] for i in inks)
    pl = _box(base, (side_cx - lw / 2 - 26, lcy - lh / 2 - 18, lw + 52, lh + 36), RED, work / "v3_label.jpg", angle=-2)
    ev = []
    if tag:
        tb = _segs([(tag, "black")])
        x0, y0, x1, y1 = _ink(pl, tb, 100, work)
        tsize = int(100 * min(360 / max(x1 - x0, 1), 40 / max(y1 - y0, 1)))
        tx0, ty0, tx1, ty1 = _ink(pl, tb, tsize, work)
        tw, th = tx1 - tx0, ty1 - ty0
        pl = _box(pl, (side_cx - tw / 2 - 16, 40, tw + 32, th + 24), (255, 212, 0), work / "v3_tag.jpg")
        t_off = ((tx0 + tx1) / 2 - 640, (ty0 + ty1) / 2 - 360)
        ev += [f"Dialogue: 2,0:00:00.00,0:00:05.00,T,,0,0,0,,{{\\an5\\pos({side_cx - t_off[0]:.0f},{40 + 12 + th / 2 - t_off[1]:.0f})"
               f"\\fs{tsize}\\bord0\\shad0}}{tb}"]
    ev += _ev(bb, bsize, side_cx - b_off[0], bcy - b_off[1], 10, 8, tilt=-2)
    y = lcy - lh / 2
    for body, (x0, y0, x1, y1) in zip(lines, inks):
        ev += _ev(body, lsize, side_cx - ((x0 + x1) / 2 - 640), y + (y1 - y0) / 2 - ((y0 + y1) / 2 - 360), 0, 0, tilt=-2)
        y += y1 - y0 + gap
    for q in (2, 4, 7):
        _render(pl, ev, work, out, q)
        if out.stat().st_size < 2_000_000:
            break
    return out


# owner 2026-12-22: sent a stock picture as the alien look he wants (bony cracked skull, glowing blue eyes, tendons).
# Our own generated alien in that mood; the stock picture itself is never used (watermarked, not licensed).
ALIEN_STYLE = ("dark cinematic science-fiction creature portrait, highly detailed realistic skin and bone texture, "
               "film still, moody teal and amber light, sharp focus on the eyes, no text, no letters, no watermark, 16:9")

PHOTO_STYLE = (  # owner 2026-12-22 "create more realistic thumbnails": a real PHOTOGRAPH look, not digital art / CGI
    "RAW photograph, shot on a full-frame camera with a 35mm lens at f/2.8, real location, natural light with "
    "one strong real light source, true-to-life colours, realistic textures and imperfections, fine film "
    "grain, documentary news photo, National Geographic style, NOT digital art, NOT illustration, NOT CGI, "
    "NOT 3D render, NOT painting, no cartoon look, no oversaturation, no humans, no text, no letters, "
    "no watermark, 16:9")
FIGURE_STYLE = ("dark cinematic film still, one mythic figure, face hidden in deep shadow, realistic cloth, metal and skin "
                "texture, moody teal and amber light, sharp focus, no text, no letters, no watermark, 16:9")
STYLES = {"photo": PHOTO_STYLE, "creature": ALIEN_STYLE, "figure": FIGURE_STYLE}


def _evidence(photos: list[dict]) -> tuple[list[tuple[Path, str]], list[dict]]:
    """[{"search", "title_has", "caption"}] -> ([(file, caption)], credits). `title_has` names the exact photo: the
    search order changes when a source is busy, and a caption on the wrong photo is a false claim. No match = no card."""
    from . import settings
    sys.path.insert(0, str(settings.ROOT / "motion"))
    from pipeline import archive
    cards, credits = [], []
    for ph in photos[:2]:
        try:
            want = (ph.get("title_has") or "").lower()
            found = archive.search(ph["search"], n=8)
            for wait in (15, 40):                       # Commons answers "too busy" at times and the miss gets cached
                if any(want in (c.get("title") or "").lower() for c in found):
                    break
                shutil.rmtree(archive.CACHE / archive._slug(ph["search"], "+".join(archive.SOURCES)), ignore_errors=True)
                time.sleep(wait)
                found = archive.search(ph["search"], n=8)
            for c in found:
                if want not in (c.get("title") or "").lower():
                    continue
                f = archive.full(c)
                if not f:
                    continue
                cards.append((Path(f) if Path(f).is_absolute() else settings.ROOT / f, ph["caption"]))
                credits.append({"provider": c["provider"], "ai": False, "file": c["title"], "license": c["license"],
                                "author": c["author"], "source": c["source_url"]})
                print(f"[v3] card '{ph['caption']}' <- {c['title'][:80]}", flush=True)
                break
            else:
                print(f"[v3] no photo matching {want!r} for '{ph['search']}': card skipped", flush=True)
        except Exception as exc:  # noqa: BLE001 - a card is a bonus
            print(f"[v3] card '{ph.get('search')}' failed: {exc}", flush=True)
    return cards, credits


def _real_scene(ph: dict, out: Path) -> tuple[Path, list[dict]] | None:
    """`scene_photo` {search, title_has, caption, crop: [x, y, width] as shares of the photo} -> (16:9 picture, credits); None = not found,
    the AI `scene` is used. 2026-12-31: no AI picture showed Lepakshi's hanging pillar right, a free real photo did."""
    cards, credits = _evidence([ph])
    if not cards:
        return None
    im = _open(cards[0][0]).convert("RGB")
    x, y, w = ph.get("crop") or (0, 0, 1)
    pw = min(w * im.width, im.width * (1 - x), im.height * (1 - y) * W / H)
    im.crop((round(x * im.width), round(y * im.height), round(x * im.width + pw), round(y * im.height + pw * H / W))).resize((W, H), Image.LANCZOS).save(out, quality=95)
    return out, credits


def clean(design: dict) -> dict:
    """The same design without the small print (chips, tag, photo cards) and with the bigger question: the swap candidate
    that is really different. Konark's full design got 1.2% of 7,200 impressions (2026-12-24): most people see a
    thumbnail about 170 px wide, where eight small items are noise and the ship, the actual hook, disappears."""
    return {**design, "chips": [], "tag": "", "photos": [], "layout": "story"}


# 2026-12-31: one picture that could not be cut out (Yaganti's Nandi, fine the day before) meant the old thumbnail style for the whole video
SUBJECT_SEEDS = (1800, 1801, 1802)


def lean(design: dict) -> dict:
    """`"few_words": true` (temple videos, owner's yes 2026-12-31): the hook, the red box and ONE real photo, no chips, no tag.
    Seven separate texts stood on each temple sample; many pieces of text go with fewer views (CLAUDE.md rule 7, LEARNED)."""
    if not design.get("few_words"):
        return design
    return {**design, "chips": [], "tag": "", "photos": (design.get("photos") or [])[:1], "layout": "story"}


TEST_FROM, WINNER = "2026-12-23", ROOT / "data" / "thumb_test.json"


def first_style(day: str) -> str:
    """Owner 2026-12-25, yes to "test a simpler thumbnail against the current style": dated boards take turns, one starts with the
    clean picture, the next with the full design. learn.py names the winner once it is sure; then every video starts with that."""
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", day) or day < TEST_FROM:
        return "full"
    if WINNER.exists():
        return json.loads(WINNER.read_text(encoding="utf-8"))["winner"]
    days = sorted({f.stem for f in (ROOT / "boards").glob("20??-??-??.json") if f.stem >= TEST_FROM} | {day})
    return ("simple", "full")[days.index(day) % 2]


def make(design: dict, work: Path, out: Path, labels: list[tuple[str, Path]] = (), scene_seed: int | None = None) -> list[dict]:
    """A board's `thumbnail_design` -> the approved thumbnail at `out`; returns the real photos' credits.
    labels = [(other question, other file)]: the 48 h swap candidates, same pictures with another question.
    Optional design["layout"] = "story" (Konark, owner 2026-12-22): bigger question, smaller name, one card beside the
    subject so the scene on the right stays open; design["scene_seed"] picks the scene.
    design["scene_only"] = true: no cut-out, the scene itself shows the mystery on its left half (a shadow, a gap under a pillar).
    Raises RuntimeError when no AI image is available (the caller falls back to editor.thumbnail)."""
    from . import scenes as ai_scenes
    design = lean(design)
    work.mkdir(parents=True, exist_ok=True)
    errs: list[str] = []
    real = _real_scene(design["scene_photo"], work / "v3_scene.jpg") if design.get("scene_photo") else None
    if real:                                           # the real thing fills the picture: no AI, no cut-out, no card
        design = {**design, "scene_only": True, "photos": []}
    bg = {"file": real[0]} if real else ai_scenes.shot(design["scene"], {}, seed=scene_seed or design.get("scene_seed", 1700), errors=errs, style=PHOTO_STYLE)
    subject = None
    for seed in () if design.get("scene_only") else SUBJECT_SEEDS:
        sub = ai_scenes.shot(design["subject"], {}, seed=seed, errors=errs, style=STYLES[design.get("subject_style", "photo")])
        subject = cutout(Path(sub["file"])) if sub else None
        if subject is not None:
            break
        print(f"[v3] subject picture {seed} is no use, trying another", flush=True)
    if not bg:
        raise RuntimeError(f"no AI image for the thumbnail ({'; '.join(errs)[:200]})")
    if subject is None and not design.get("scene_only"):
        raise RuntimeError(f"no subject could be cut out ({'; '.join(errs)[:200]})")
    story, few = design.get("layout") == "story", bool(design.get("few_words"))
    cards, credits = _evidence(design.get("photos") or [])
    credits += real[1] if real else []
    pl = plate(Path(bg["file"]), subject, tuple(design.get("glow") or (130, 180, 215)), None, work / "v3_plate.jpg",
               cards=cards or None, chips=[tuple(c) for c in design.get("chips") or []], story=story and not few)   # few words: the photo goes under them
    big = [tuple(x) for x in design["big"]]
    for label, dst in [(design["label"], out), *labels]:
        render(pl, big, label, design.get("tag", ""), work, dst, compact=bool(cards) and not few, story=story, wide=few)
    print(f"[v3] {out.name}: {len(cards)} real photos, {out.stat().st_size // 1024} KB", flush=True)
    return credits


def samples(out: Path, boards: list[Path], seeds: list[int] = (), only_clean: bool = False) -> None:
    """Try the thumbnails of real boards without rendering a video (cloud only)."""
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for b in boards:
        board = json.loads(b.read_text(encoding="utf-8"))
        if not board.get("thumbnail_design"):
            print(f"[v3] {b.name}: no thumbnail_design", flush=True)
            continue
        design = clean(board["thumbnail_design"]) if only_clean else board["thumbnail_design"]
        for seed in seeds or [None]:                   # --seeds: the same design over several scenes, to pick from
            name = f"{b.stem}_s{seed}" if seed else b.stem
            try:
                make(design, out / "work" / name, out / f"{name}.jpg", scene_seed=seed)
                made.append(f"{name}.jpg")
            except Exception as exc:  # noqa: BLE001
                print(f"[v3] {name} FAILED: {exc}", flush=True)
    (out / "made.json").write_text(json.dumps(made, indent=1), encoding="utf-8")
    if not made:
        raise SystemExit("no thumbnail was made")


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["samples"])
    ap.add_argument("--boards", nargs="+", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("thumbs_v3"))
    ap.add_argument("--seeds", nargs="*", type=int, default=[])
    ap.add_argument("--clean", action="store_true", help="without chips, tag and photo cards")
    a = ap.parse_args()
    samples(a.out, a.boards, a.seeds, a.clean)
    return 0


if __name__ == "__main__":
    sys.exit(main())
