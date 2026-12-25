"""Ten more real photos of the rebuilt Alampur temple for boards/queue/sangameswaram.json (2026-12-25), each one looked at.
Run once: python research/sangameswaram_photos2_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/sangameswaram.json")
T = "7th century Sangameshwara Temple, Alampur, Telangana India - "   # the temple that was moved, CC0
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (58, 0): T + "18.jpg#30",      # guardian in a niche: this is what was at stake
    (64, 0): T + "36.jpg#5",       # the tower, stone upon stone
    (66, 1): T + "40.jpg#32",      # the dancing figure
    (69, 0): T + "46.jpg#42",      # bare wall blocks and their joints
    (85, 1): T + "31.jpg#12",
    (88, 0): T + "7.jpg#25",       # pillar with carving and old writing
    (94, 0): T + "14.jpg#5",
    (95, 0): T + "27.jpg#30",
    (116, 0): T + "34.jpg#10",
    (124, 0): T + "44.jpg#22"}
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
