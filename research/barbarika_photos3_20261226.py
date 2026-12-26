"""Six more real pictures for Barbarika (boards/2026-12-24.json, 2026-12-26), each one looked at. Fewer free AI pictures needed.
Run once: python research/barbarika_photos3_20261226.py"""
import json
import sys
from pathlib import Path

P = Path("boards/2026-12-24.json")
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (11, 0): "Agni god of fire.jpg",
    (18, 0): "Ganesa writing the Mahabharat.jpeg",
    (39, 0): "Panthera leo persica(Asiatic Lion) Gir.jpg",
    (47, 0): "Aashaye.jpg",                                    # sunrise: "a son, bright as the rising sun"
    (70, 0): "2014041 465556 21255545 161244.jpg",             # light through clouds: the gods speak
    (150, 0): "Array of hope.jpg"}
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
