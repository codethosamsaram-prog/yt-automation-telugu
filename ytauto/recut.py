"""Cut the Shorts of an old render again with today's letters, captions and end card (2026-12-29).

    python -m ytauto.recut <folder of the artifact video-N>      # recut.yml, on GitHub: never on the owner's laptop

Every Short made before 23 Dec 2026 19:46 has broken joined Telugu letters, and some of them are our most watched ones. The picture and the
voice come from the stored full video, the word times from its motion.props.json. Used for Facebook (data/facebook_best.json).
Writes output/recut/short_N.mp4 + list.json (which YouTube Short each one is).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from . import settings, shorts


def video_id(title: str, results: dict) -> str | None:
    """The public Short with the same Telugu hook."""
    hook = title.split("|")[0].strip()
    return next((k for k, v in results.items() if v["short"] and v["title"].split("|")[0].strip() == hook), None)


def main(folder: str) -> int:
    src = Path(folder)
    final = next(src.rglob("final_video.mp4"))
    board = json.loads(next(src.rglob("storyboard.built.json")).read_text(encoding="utf-8"))
    props = json.loads(next(src.rglob("motion.props.json")).read_text(encoding="utf-8"))
    results = json.loads((settings.ROOT / "data" / "results.json").read_text(encoding="utf-8"))
    out, work = settings.ROOT / "output" / "recut", settings.WORK / "recut"
    out.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)
    made = []
    for r in shorts.ranges(board, props):
        f = shorts.cut(final, r, out / f"short_{r['n']}.mp4", work, props, None, str(board.get("title") or ""))
        made.append({"video_id": video_id(r["title"], results), "title": r["title"], "file": f.name, "seconds": round(r["end"] - r["start"], 1)})
        print(made[-1])
    (out / "list.json").write_text(json.dumps(made, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if made else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
