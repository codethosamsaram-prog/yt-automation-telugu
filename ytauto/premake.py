"""Make the AI stills of the videos that wait for their render ahead of time, with whatever free quota is left (2026-12-27).
A picture is cached by its prompt and seed, so the render finds it and spends nothing. Cloudflare's free pictures come back about 24 h after they
were used: quota that lies unused at night is lost, and a render that gets too few pictures is held for a day (Matsya 6000, 25 December).

    python -m ytauto.premake next                  # the waiting boards, the one that renders first at the front
    python -m ytauto.premake make <board.json> ... # their missing stills -> cache/scenes (premake.yml keeps that folder for render.yml)
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

from . import settings

LIMIT_S = 40 * 60


def waiting() -> list[str]:
    """Held boards, the one that renders first at the front (the order of pending-render: the date in the name)."""
    held = [json.loads(f.read_text(encoding="utf-8"))["storyboard"] for f in sorted((settings.ROOT / "data" / "pending_clips").glob("*.json"))]
    return [b for b in held if (settings.ROOT / b).exists()]


def stills(board: dict) -> list[tuple[str, int]]:
    """(prompt, seed) of every still the render will ask for: the same rule as motion_engine.to_script. First shots of a beat come first,
    because ytauto/enhance.py may still replace a second one by a real photo."""
    from . import gpu_pull
    out = []
    for i, b in enumerate(board["beats"]):
        if b.get("scene"):
            continue
        for k, sh in enumerate(b.get("shots") or []):
            if not sh.get("search") and not (sh.get("video") and sh.get("video_prompt")):
                out.append((k, i, sh["prompt"], 1000 + gpu_pull.seed_beat(b, i) * 10 + k))
    return [(p, s) for _, _, p, s in sorted(out, key=lambda x: x[:2])]


def tidy(days: int = 10) -> None:
    """Pictures of videos made long ago leave the kept folder."""
    from . import scenes
    if not os.environ.get("GITHUB_ACTIONS"):      # never empties the picture folder of the owner's computer
        return
    for f in scenes.CACHE.glob("*.*"):
        if time.time() - f.stat().st_mtime > days * 86400:
            f.unlink()


def sheets(stem: str, made: list[tuple[int, str]], out: Path) -> int:
    """Small overview pictures (30 stills each, with the number of the beat), so wrong ones are seen BEFORE the render."""
    from PIL import Image, ImageDraw
    out.mkdir(parents=True, exist_ok=True)
    made = sorted(made)
    for n in range(0, len(made), 30):
        page = Image.new("RGB", (5 * 384, 6 * 236), "white")
        d = ImageDraw.Draw(page)
        for j, (seed, f) in enumerate(made[n:n + 30]):
            x, y = j % 5 * 384, j // 5 * 236
            im = Image.open(f).convert("RGB")
            im.thumbnail((380, 214))
            page.paste(im, (x, y + 18))
            d.text((x + 4, y + 3), f"beat {(seed - 1000) // 10}  picture {(seed - 1000) % 10 + 1}", fill="black")
        page.save(out / f"{stem}_{n // 30 + 1}.jpg", quality=82)
    return len(made)


def make(path: Path, t0: float) -> bool:
    """True = every picture of this board is there, so the next board may use what is left."""
    from . import scenes, thumb_v3, writer
    board = writer.load(path, check_history=False)      # a video that is made again after a failed check is in the history already
    chars, todo, misses, there = board.get("characters") or {}, stills(board), 0, 0
    before = dict(scenes.stats)
    errors: list[str] = []
    made: list[tuple[int, str]] = []
    for n, (prompt, seed) in enumerate(todo):
        if time.time() - t0 > LIMIT_S:
            print("[premake] time is up, the next run goes on", flush=True)
            break
        ok = scenes.shot(prompt, chars, seed=seed, errors=errors)
        misses, there = (0, there + 1) if ok else (misses + 1, there)
        if ok:
            made.append((seed, ok["file"]))
        if misses >= 5:          # the free quota is out: asking 80 more times changes nothing
            print("[premake] five refusals in a row: the free pictures are used up for now", flush=True)
            break
    design = board.get("thumbnail_design")
    if design and there == len(todo):        # the two pictures of the thumbnail, asked for as thumb_v3.make does
        scenes.shot(design["scene"], {}, seed=design.get("scene_seed", 1700), errors=errors, style=thumb_v3.PHOTO_STYLE)
        design.get("scene_only") or scenes.shot(design["subject"], {}, seed=1800, errors=errors, style=thumb_v3.STYLES[design.get("subject_style", "photo")])
    st = {k: scenes.stats[k] - before[k] for k in ("generated", "cached")}
    print(f"[premake] {path.name}: {st['generated']} new, {st['cached']} were there already, {there} of {len(todo)} stills ready; so far {scenes.stats['providers']}", flush=True)
    try:
        sheets(path.stem, made, settings.ROOT / "output" / "premake")
    except Exception as exc:  # noqa: BLE001 - only an overview: the pictures themselves are safe
        print(f"[premake] no overview sheet: {exc}", flush=True)
    for e in dict.fromkeys(errors):
        print(f"[premake] refused: {e[:200]}", flush=True)
    return there == len(todo)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "next":
        print(" ".join(waiting()))
        return 0
    t0 = time.time()
    tidy()
    for b in sys.argv[2:]:
        if not make(Path(b), t0):
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
