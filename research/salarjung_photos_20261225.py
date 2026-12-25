"""Real pictures of the Salar Jung Museum for boards/queue/salarjung.json (2026-12-25), each one looked at.
Run once: python research/salarjung_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/salarjung.json")
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (3, 0): "Hyderabad, salarjung museum, sala della ceramica orientale 01.jpg",
    (10, 0): "Panorama of Salar Jung Museum.jpg#32",
    (34, 0): "Hyderabad, salarjung museum, sala dei tappeti.jpg",
    (37, 0): "Hyderabad, salarjung museum, sala della ceramica orientale 02.jpg",
    (64, 0): "Salar Jung Museum - Musical Clock.jpg#10",
    (77, 0): "Antique metal clocks, India, 2018.jpg#12",
    (85, 0): "Medicine Cups - Jade 16th -19th century.jpg#45",
    (86, 0): "Archers ring jade and semi precious stones 1526-1857.jpg",
    (93, 0): "Palm Leaf Manuscript IMG 20250325 154029.jpg#25",
    (98, 0): "Khanda And Sheld IMG20241112121402.jpg",
    (103, 0): "Chair IMG20241112120148.jpg#30",
    (110, 0): "Hyderabad, salarjung museum, sala della ceramica occidentale.jpg",
    (121, 0): "Courtyard of the Salar Jung Museum.jpg#12",
    (123, 0): "Hyderabad, salarjung museum, esterno 01.jpg#18",
    (125, 0): "Hyderabad, salarjung museum, sala francese 02.jpg",
    (129, 0): "Hyderabad, salarjung museum, sala dell'arte giapponese 02.jpg",
    (133, 0): "Porcelain Vase - 19 Century.jpg#5"}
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
