"""Typeset a real source excerpt as a document page, and return exact highlight boxes for chosen sentences.

Used when no scan of a real document is available: it's honest (the text is quoted from the cited source
and the source is printed on the page), and the marker sweeps land exactly on the sentence.

    python -m pipeline.fact_sheet  # writes examples/assets/fact_sheet.jpg + prints highlight boxes
"""

from __future__ import annotations

import json
import platform
import textwrap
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


def make(title: str, source: str, paragraphs: list[str], highlight: list[str], out: Path,
         size: tuple[int, int] = (1240, 1180)) -> list[dict]:
    W, H = size
    img = Image.new("RGB", size, (243, 238, 226))
    d = ImageDraw.Draw(img)
    body, head, small = _font(30), _font(40, True), _font(22)
    m, y = 90, 90
    d.text((m, y), title.upper(), font=head, fill=(25, 25, 25))
    y += 70
    d.line([(m, y), (W - m, y)], fill=(40, 40, 40), width=3)
    y += 40
    boxes = []
    line_h = 46
    for para in paragraphs:
        for line in textwrap.wrap(para, width=58):
            d.text((m, y), line, font=body, fill=(30, 30, 30))
            for h in highlight:  # mark lines that belong to a highlighted sentence
                if line.strip() and line.strip() in h:
                    x1 = d.textlength(line, font=body)
                    boxes.append({"x": (m - 8) / W, "y": (y + 2) / H, "w": (x1 + 16) / W, "h": (line_h - 4) / H})
            y += line_h
        y += 26
    # Right under the text, not at the page foot: the bottom ~20% of the frame is the caption band.
    d.text((m, min(y + 10, H - 80)), f"Source: {source}", font=small, fill=(90, 90, 90))
    # a little paper texture
    noise = Image.effect_noise(size, 18).convert("L").filter(ImageFilter.GaussianBlur(0.6))
    img = Image.composite(img, Image.new("RGB", size, (228, 221, 205)), noise.point(lambda v: 255 - v // 6))
    img.save(out, quality=92)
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
