"""Real pictures of the Amaravati marbles for boards/queue/amaravati-marbles.json (2026-12-25), each one looked at.
Run once: python research/amaravati_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/amaravati-marbles.json")
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (5, 0): "Stonework from the stupa of Amaravati, British Museum 03.jpg#8",
    (7, 0): "Stupas Hall at ASI Museum, Amaravathi.jpg",
    (13, 0): "Amaravati Marbles.png#24",                       # Tripe's 1858 photograph of a carved stupa
    (15, 0): "British Museum (50) - geograph.org.uk - 7413957.jpg#18",
    (17, 0): "Model of Amaravathi Stupa at ASI Museum, Amaravathi.jpg",
    (19, 0): "Stonework from the stupa of Amaravati, British Museum 07.jpg#38",
    (33, 0): "Vasireddy Venkatadri Nayudu Statue.jpg#10",      # the raja himself, his statue at Amaravati
    (84, 0): "Central Museum Madras- Group 27 MET DP300689.jpg#40",   # a stone lion among the marbles, 1858
    (85, 0): "Photographs of the Elliot Marbles; and other subjects; in the Central Museum Madras.png#12",
    (95, 0): "045 Asokan Pillar Fragment.jpg#45",
    (96, 0): "046 Donation Pillar.jpg#45",
    (98, 0): "Elliott Marbles or Amaravati Marbles.png#12",
    (127, 0): "Railing pillar from Amaravati, British Museum.jpg#30",
    (128, 0): "011 First Gallery.jpg#22",
    (146, 0): "Dome slab from Amaravati, British Museum 01.jpg#22"}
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
