"""Real pictures of Yaganti for boards/queue/yaganti.json (2026-12-25), each one looked at.
Run once: python research/yaganti_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/yaganti.json")
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (4, 0): "Growing Nandi.jpg#8",
    (9, 0): "Nandi(bull) through which Water flows into the pushkarini at Yaganti.jpg#30",
    (14, 1): "Yaganti cave.jpg#5",
    (21, 0): "Yaganti templepool.jpg",
    (23, 1): "Agastya Pushkarini at Uma Maheswara Temple Yaganti Andhra Pradesh.jpg#50",
    (27, 1): "Old Venkateshwara temple entrance.jpg#40",
    (28, 0): "Yaganti venkateswara cave.jpg#10",
    (33, 0): "Yaganti 3.jpg#22",
    (38, 0): "Yaganti 2.jpg#52",
    (43, 0): "Yaganti 7.jpg#40",
    (58, 1): "Yaganti 8.jpg#22",
    (59, 0): "Yaganti .jpg#14",
    (76, 0): "Yaganti nandi charitra.jpg",             # the temple's own board with the story of the growing Nandi
    (98, 0): "Bird view of Yaganti temple.jpg#4",
    (105, 0): "View of Rock formations and Yaganti cave Temple Gopuram.jpg#10",
    (136, 0): "Yaganti -Kurnool -Andhra Pradesh-N-AP-104.jpg#10",
    (139, 0): "Yaganti 4.jpg#12"}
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
