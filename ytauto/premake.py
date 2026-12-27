"""Make the AI stills of the videos that wait for their render ahead of time, with whatever free quota is left (2026-12-27).
A picture is cached by its prompt and seed, so the render finds it and spends nothing. Cloudflare's free pictures come back about 24 h after they
were used: quota that lies unused at night is lost, and a render that gets too few pictures is held for a day (Matsya 6000, 25 December).

    python -m ytauto.premake next               # the waiting board that renders soonest (nothing printed = none waits)
    python -m ytauto.premake make <board.json>  # its missing stills -> cache/scenes (premake.yml keeps that folder for render.yml)
"""

from __future__ import annotations

import json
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


def make(path: Path) -> int:
    from . import scenes, writer
    board = writer.load(path)
    chars, todo, t0, misses = board.get("characters") or {}, stills(board), time.time(), 0
    errors: list[str] = []
    for n, (prompt, seed) in enumerate(todo):
        if time.time() - t0 > LIMIT_S:
            print("[premake] time is up, the next run goes on", flush=True)
            break
        misses = 0 if scenes.shot(prompt, chars, seed=seed, errors=errors) else misses + 1
        if misses >= 5:          # the free quota is out: asking 80 more times changes nothing
            print("[premake] five refusals in a row: the free pictures are used up for now", flush=True)
            break
    st = scenes.stats
    print(f"[premake] {path.name}: {st['generated']} new, {st['cached']} were there already, {len(todo)} needed; {st['providers']}", flush=True)
    for e in dict.fromkeys(errors):
        print(f"[premake] refused: {e[:200]}", flush=True)
    return 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "next":
        print("\n".join(waiting()[:1]))
        return 0
    return make(Path(sys.argv[2]))


if __name__ == "__main__":
    sys.exit(main())
