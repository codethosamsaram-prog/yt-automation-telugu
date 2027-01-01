"""Which real photos will a board get? Picks them exactly like the render, but from small previews only: no render, no
AI pictures, no free quota. Found 2027-01-01: 20 ISRO photos of the robot video were refused and two renders died on it.

    python tools/photo_check.py boards/2026-12-29.json boards/queue/*.json
    python tools/photo_check.py --sheet out boards/2026-12-29.json      # also out/<board>.jpg: every photo, to look at

MISSING = a named Commons file that gives no picture. SWAPPED = the shot shows another photo than the one named.
Exit code 1 when a board would stop the render.
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from motion.pipeline import build  # noqa: E402
from ytauto import motion_engine as me  # noqa: E402

archive = build.archive


def _preview_only(c: dict) -> str | None:
    """Instead of the full photo: its preview. The size is known from Commons, so a too small photo is still refused."""
    c["file"] = c.get("preview_file")
    return c["file"]


def shots(board: dict) -> list[tuple[int, dict]]:
    """(beat, photo spec) in the order the render asks for them, like motion_engine.to_script and build.build."""
    me.PHOTOS_SHOWN.clear()
    more, out = me._more_searches(board), []
    for i, b in enumerate(board["beats"]):
        scene = b.get("scene") or {}
        if b.get("shots") and not scene:
            taken = 0
            for k, sh in enumerate(b["shots"]):
                photo = sh.get("search") and not sh.get("video") and not sh.get("footage")
                if photo and me._shown_before(sh) and (taken or k + 1 < len(b["shots"])):
                    continue
                taken += 1
                if photo:
                    out.append((i, {"search": sh["search"], "pick": sh.get("pick"), "sources": sh.get("sources"),
                                    "fallback_search": b.get("search") or board["topic"], "fallback_more": more}))
                if (sh.get("inset") or {}).get("search"):
                    out.append((i, {**sh["inset"], "bonus": True}))
        for side in ("left", "right"):
            spec = (scene.get("split") or {}).get(side) or scene.get(side) or {}
            if isinstance(spec, dict) and spec.get("search"):
                out.append((i, spec))
    return out


def _sheet(shown: list[tuple[int, str]], out: Path) -> None:
    from PIL import Image, ImageDraw
    cols, w, h = 6, 320, 200
    im = Image.new("RGB", (cols * w, -(-len(shown) // cols) * h))
    for n, (i, f) in enumerate(shown):
        with Image.open(f) as p:
            p.thumbnail((w - 4, h - 20))
            im.paste(p, (n % cols * w, n // cols * h + 18))
        ImageDraw.Draw(im).text((n % cols * w + 4, n // cols * h + 3), f"beat {i}", fill="yellow")
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, quality=85)


def check(path: str, sheet: Path | None = None) -> dict:
    board = json.loads(Path(path).read_text(encoding="utf-8"))
    specs = shots(board)
    build.FALLBACKS[:] = list(dict.fromkeys(s["search"] for _, s in specs))
    with contextlib.redirect_stdout(io.StringIO()), ThreadPoolExecutor(6) as ex:   # previews first, side by side
        list(ex.map(lambda q: archive.search(q[0], sources=q[1]),
                    {s["search"]: (s["search"], s.get("sources")) for _, s in specs}.values()))
    used: set[str] = set()
    missing, swapped, dead, shown = {}, [], [], []
    for i, spec in specs:
        q, credits = spec["search"], []
        if archive.exact(q) and q not in missing and not archive.search(q):
            missing[q] = i
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                f = build._photo_file({k: v for k, v in spec.items() if v is not None}, ROOT, used, credits)
        except LookupError:
            if not spec.get("bonus"):
                dead.append((i, q))
            continue
        shown.append((i, f))
        got = credits[-1]["title"] if credits else ""
        if archive.exact(q) and got.replace("_", " ").lower() != q[5:].split("#")[0].replace("_", " ").strip().lower():
            swapped.append((i, q, got))
    if sheet:
        _sheet(shown, sheet / f"{Path(path).stem}.jpg")
    return {"photos": len(specs), "missing": missing, "swapped": swapped, "dead": dead}


def main() -> int:
    archive.full = _preview_only
    real, asked = archive.search, {}

    def once(query, n=8, sources=None):   # a missing photo is asked for once, not by every shot that looks for a fallback
        k = (query, n, tuple(sources or ()))
        if k not in asked:
            asked[k] = real(query, n, sources=sources)
        return [dict(c) for c in asked[k]]
    archive.search = once
    args, sheet, bad = sys.argv[1:], None, 0
    if args[:1] == ["--sheet"]:
        sheet, args = Path(args[1]), args[2:]
    for path in args:
        r = check(path, sheet)
        bad += bool(r["dead"])
        print(f"{'STOPS' if r['dead'] else 'ok   '} {path}: {r['photos']} photos, {len(r['missing'])} missing, "
              f"{len(r['swapped'])} swapped, {len(r['dead'])} without any picture", flush=True)
        for q, i in r["missing"].items():
            print(f"   MISSING beat {i}: {q[:110]}")
        for i, q, got in r["swapped"]:
            print(f"   SWAPPED beat {i}: {q[:80]} -> {got[:70]}")
        for i, q in r["dead"]:
            print(f"   NO PICTURE beat {i}: {q[:110]}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
