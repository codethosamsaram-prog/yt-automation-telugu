"""Thumbnail study (owner 2026-12-18: "keep more shocking thumbnails, check top thumbnails and learn from them").

For each reference channel: the latest N long videos with their views (yt-dlp, flat), each video's views as a multiple
of the channel median, then contact sheets of the top and bottom thumbnails (small mqdefault images, analysis only:
we LEARN the patterns, we never reuse another channel's image). Writes research/thumbs/<name>_top.jpg / _bottom.jpg
and research/thumbs/study.json.

    python research/thumb_study.py                # default channels
    python research/thumb_study.py @SomeChannel   # extra handles
"""
from __future__ import annotations

import io
import json
import statistics
import subprocess
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent / "thumbs"
CHANNELS = {"vrrajafacts": "https://www.youtube.com/@VRRajaFacts/videos", "thinkdeep": "https://www.youtube.com/channel/UCfPUSRpnCWPgWv3CEIoYf4A/videos",
            "lifeorama": "https://www.youtube.com/@LifeOrama/videos"}
N, TOP = 150, 24


def videos(url: str) -> list[dict]:
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--playlist-end", str(N), "-J", url],
                       capture_output=True, text=True, encoding="utf-8", timeout=300)
    out = []
    for e in (json.loads(r.stdout or "null") or {}).get("entries") or []:
        if e.get("view_count") and (e.get("duration") or 0) >= 240:
            out.append({"id": e["id"], "title": e.get("title", ""), "views": e["view_count"]})
    return out


def sheet(rows: list[dict], path: Path) -> None:
    w, h, cols = 320, 180, 4
    im = Image.new("RGB", (w * cols, h * ((len(rows) + cols - 1) // cols)), "black")
    d = ImageDraw.Draw(im)
    for i, v in enumerate(rows):
        try:
            data = urllib.request.urlopen(f"https://i.ytimg.com/vi/{v['id']}/mqdefault.jpg", timeout=30).read()
            t = Image.open(io.BytesIO(data)).convert("RGB").resize((w, h))
        except Exception:  # noqa: BLE001
            continue
        x, y = (i % cols) * w, (i // cols) * h
        im.paste(t, (x, y))
        d.rectangle([x, y, x + 92, y + 14], fill="black")
        d.text((x + 2, y + 1), f"{v['views'] // 1000}k {v['x']:.1f}x", fill="yellow")
    im.save(path, quality=88)


def main(extra: list[str]) -> None:
    chans = dict(CHANNELS)
    for h in extra:
        chans[h.lstrip("@").lower()] = f"https://www.youtube.com/{h}/videos"
    study = {}
    for name, url in chans.items():
        vs = videos(url)
        if len(vs) < 10:
            print(f"{name}: only {len(vs)} videos, skipped")
            continue
        med = statistics.median(v["views"] for v in vs)
        for v in vs:
            v["x"] = v["views"] / med
        vs.sort(key=lambda v: -v["x"])
        sheet(vs[:TOP], OUT / f"{name}_top.jpg")
        sheet(vs[-12:], OUT / f"{name}_bottom.jpg")
        study[name] = {"median": med, "n": len(vs), "top": vs[:TOP], "bottom": vs[-12:]}
        print(f"{name}: {len(vs)} videos, median {med:,.0f}; top {vs[0]['x']:.1f}x '{vs[0]['title'][:60]}'")
    (OUT / "study.json").write_text(json.dumps(study, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
