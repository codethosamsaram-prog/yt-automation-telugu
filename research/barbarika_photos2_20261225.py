"""More real paintings, manuscripts and photos of the Barbarika story for boards/2026-12-24.json (2026-12-25), each one looked at.
Run once: python research/barbarika_photos2_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/2026-12-24.json")
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (5, 0): "Khatu Shyam Ji Entrance Gate.jpg#22",             # the real town gate
    (103, 0): "Brooklyn Museum - Krishna Counsels the Pandava Leaders Page from a Mahabharata series.jpg",
    (109, 0): "Arjuna chooses Krishna.jpg",
    (121, 0): "Krishna talking with Yudhishthira and his brothers.jpg",
    (127, 0): "Brahma on hamsa.jpg"}
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for (i, k), f in SWAP.items():
    if '"File:' + f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    s = b["beats"][i]["shots"][k]
    if s.get("search") or s.get("footage") or s.get("clip") or not s.get("still"):
        sys.exit(f"beat {i} shot {k}: not a plain still: {list(s)}")
    b["beats"][i]["shots"][k] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in",
                                 **{x: s[x] for x in ("motion", "label", "label_te", "cue") if x in s}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
