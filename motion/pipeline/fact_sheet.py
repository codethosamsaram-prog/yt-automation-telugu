"""Typeset a real source excerpt as a document page, and return exact highlight boxes for chosen sentences.

Used when no scan of a real document is available: it's honest (the text is quoted from the cited source
and the source is printed on the page), and the marker sweeps land exactly on the sentence.

    python -m pipeline.fact_sheet  # writes examples/assets/fact_sheet.jpg + prints highlight boxes
"""

from __future__ import annotations

import json
import platform
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    cands = (["C:/Windows/Fonts/courbd.ttf" if bold else "C:/Windows/Fonts/cour.ttf"] if platform.system() == "Windows"
             else ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold
                   else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"])
    for c in cands:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default(size)


def _serif(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    cands = (["C:/Windows/Fonts/georgiab.ttf" if bold else "C:/Windows/Fonts/georgia.ttf"] if platform.system() == "Windows"
             else ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold
                   else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"])
    for c in cands:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return _font(size, bold)


def _wrap(d: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, width: float) -> list[str]:
    """Wrap by the real width of the letters; a word wider than the line (a long URL) is cut."""
    lines, cur = [], ""
    for word in text.split():
        while d.textlength(word, font=font) > width:
            if cur:
                lines.append(cur)
                cur = ""
            k = len(word)
            while k > 1 and d.textlength(word[:k], font=font) > width:
                k -= 1
            lines.append(word[:k])
            word = word[k:]
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + ([cur] if cur else [])


def _marks(lines: list[str], highlight: list[str]) -> list[tuple[int, int] | None]:
    """Per line, the letters (from, to) that belong to a highlighted sentence. 2026-12-24: only lines lying WHOLLY inside the
    sentence were marked, so 25 of 164 cards had no marker at all and many a half one."""
    text = " ".join(lines)
    spans = []
    for h in (" ".join(h.split()) for h in highlight):
        k = text.find(h)
        if h and k >= 0:
            spans.append((k, k + len(h)))
        elif text and text in h:
            spans.append((0, len(text)))
    out, pos = [], 0
    for line in lines:
        hit = [(max(a, pos) - pos, min(b, pos + len(line)) - pos) for a, b in spans if min(b, pos + len(line)) - max(a, pos) > 1]
        out.append((min(a for a, _ in hit), max(b for _, b in hit)) if hit else None)
        pos += len(line) + 1
    return out


def _box(d, line, mark, font, x, y, h, W, H) -> dict:
    a, b = d.textlength(line[:mark[0]], font=font), d.textlength(line[:mark[1]], font=font)
    return {"x": (x + a - 8) / W, "y": y / H, "w": (b - a + 16) / W, "h": h / H}


def news(title: str, source: str, paragraphs: list[str], highlight: list[str], out: Path, outlet: str, date: str = "",
         size: tuple[int, int] = (1240, 1180)) -> list[dict]:
    """A real news report as a clipping (James Jani's "internet sequences": the article on screen, the key line
    highlighted). Plain typeset text, never the outlet's logo or design: the outlet's NAME, the date, the headline and
    lead quoted verbatim, the source printed under it (the same honesty rule as the fact sheet)."""
    W, H = size
    img = Image.new("RGB", size, (250, 249, 245))
    d = ImageDraw.Draw(img)
    m, y = 80, 70
    d.text((m, y), outlet.upper(), font=_serif(34, True), fill=(20, 20, 20))
    if date:
        dw = d.textlength(date, font=_serif(24))
        d.text((W - m - dw, y + 8), date, font=_serif(24), fill=(110, 110, 110))
    y += 60
    d.line([(m, y), (W - m, y)], fill=(20, 20, 20), width=3)
    d.line([(m, y + 7), (W - m, y + 7)], fill=(20, 20, 20), width=1)
    y += 40
    hf, line_h = _serif(54, True), 64
    boxes: list[dict] = []
    lines = _wrap(d, title, hf, W - 2 * m)
    for line, mark in zip(lines, _marks(lines, highlight)):
        d.text((m, y), line, font=hf, fill=(15, 15, 15))
        if mark:
            boxes.append(_box(d, line, mark, hf, m, y + 4, line_h - 2, W, H))
        y += line_h
    y += 30
    for size_b in range(46, 27, -2):      # the biggest letters that fit (phones: 78% of the watch time)
        bf, line_h = _serif(size_b), round(size_b * 1.5)
        if y + sum(len(_wrap(d, p, bf, W - 2 * m)) * line_h + 22 for p in paragraphs) <= H - 90:
            break
    for para in paragraphs:
        lines = _wrap(d, para, bf, W - 2 * m)
        for line, mark in zip(lines, _marks(lines, highlight)):
            d.text((m, y), line, font=bf, fill=(45, 45, 45))
            if mark:
                boxes.append(_box(d, line, mark, bf, m, y + 2, line_h - 4, W, H))
            y += line_h
        y += 22
    for line in _wrap(d, f"Source: {source}", _font(22), W - 2 * m)[:2]:
        d.text((m, min(y + 10, H - 40)), line, font=_font(22), fill=(100, 100, 100))
        y += 30
    y -= 30
    hc = min(H, max(620, y + 90))                     # a clipping is as tall as its text, not a blank page
    for b in boxes:
        b["y"], b["h"] = b["y"] * H / hc, b["h"] * H / hc
    img.crop((0, 0, W, hc)).save(out, quality=92)
    return boxes


def make(title: str, source: str, paragraphs: list[str], highlight: list[str], out: Path,
         size: tuple[int, int] = (1240, 1180)) -> list[dict]:
    """The words fill the page (2026-12-24): fixed 30 px letters left two thirds of the paper blank and could not be read on
    a phone, and a title over 44 letters ran off the edge. Now the biggest letters that fit; long titles wrap."""
    W, H = size
    img = Image.new("RGB", size, (243, 238, 226))
    d = ImageDraw.Draw(img)
    m, top = 80, 96
    width = W - 2 * m
    for body_px in range(64, 27, -2):
        body, head, small = _font(body_px), _font(min(48, body_px), True), _font(28)
        line_h, head_h = round(body_px * 1.42), round(min(48, body_px) * 1.25)
        titles = _wrap(d, title.upper(), head, width)
        paras = [_wrap(d, p, body, width) for p in paragraphs]
        src = _wrap(d, f"Source: {source}", small, width)[:2]
        need = top + len(titles) * head_h + 54 + sum(len(p) * line_h + 26 for p in paras) + 10 + len(src) * 38 + 50
        if need <= H and len(titles) <= 3:
            break
    y = top
    for line in titles:
        d.text((m, y), line, font=head, fill=(25, 25, 25))
        y += head_h
    y += 14
    d.line([(m, y), (W - m, y)], fill=(40, 40, 40), width=3)
    y += 40
    boxes = []
    for lines in paras:
        for line, mark in zip(lines, _marks(lines, highlight)):
            d.text((m, y), line, font=body, fill=(30, 30, 30))
            if mark:
                boxes.append(_box(d, line, mark, body, m, y - 2, line_h - 4, W, H))
            y += line_h
        y += 26
    # Right under the text, not at the page foot: the bottom ~20% of the frame is the caption band.
    y += 10
    for line in src:
        d.text((m, min(y, H - 44)), line, font=small, fill=(90, 90, 90))
        y += 38
    # a little paper texture
    noise = Image.effect_noise(size, 18).convert("L").filter(ImageFilter.GaussianBlur(0.6))
    img = Image.composite(img, Image.new("RGB", size, (228, 221, 205)), noise.point(lambda v: 255 - v // 6))
    hc = min(H, max(1030, y + 50))        # never flatter than this: a wider card would be cut at the sides of a Short
    for b in boxes:
        b["y"], b["h"] = b["y"] * H / hc, b["h"] * H / hc
    img.crop((0, 0, W, hc)).save(out, quality=92)
    return boxes


if __name__ == "__main__":
    here = Path(__file__).resolve().parent.parent / "examples" / "assets"
    paras = [
        "The Lockheed SR-71 Blackbird is a retired long-range, high-altitude, Mach 3+ strategic reconnaissance aircraft "
        "developed by Lockheed's Skunk Works division.",
        "During missions, the SR-71 operated at high speeds and altitudes (Mach 3.2 at 85,000 ft), allowing it to evade "
        "or outrace threats.",
        "If a surface-to-air missile launch was detected, the standard evasive action was to accelerate and outpace the missile.",
        "A total of 32 aircraft were built; 12 were lost in accidents, none to enemy action.",
    ]
    hl = [paras[2], paras[3]]
    boxes = make("Lockheed SR-71 Blackbird", "Wikipedia, 'Lockheed SR-71 Blackbird' (CC BY-SA 4.0)", paras, hl,
                 here / "fact_sheet.jpg")
    print(json.dumps(boxes))
