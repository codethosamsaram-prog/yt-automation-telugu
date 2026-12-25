"""Real photos for boards/queue/khasi.json (2026-12-25), each one looked at. NOT usable: "Group photograph of Khasi teenagers in Meghalaya
in 1865.jpg" (its own description says Bhutias of Sikkim and Darjeeling). No real person stands in for the story's characters.
Run once: python research/khasi_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/khasi.json")
SWAP = {   # beat: file. Replaces the beat's only plain AI still.
    8: "The Living Root Bridge.jpg",
    22: "A living root bridge in Meghalaya.jpg#50",                        # the wild river to cross
    46: "Tree root bridge 1.jpg",
    52: "Living Root Bridge, Mawlynnong.jpg",
    60: "Henry Yule - Lombardi & Co. - btv1b84509899 (1 of 2).jpg#18",     # the real Henry Yule, in later life
    61: "Cherrapunjee Rain Forests (7158995367).jpg",
    64: "A Rootbridge in Meghalaya.JPG",
    74: "Ancient Root Bridge, Mawlynnong, Meghalaya, India.jpg",
    80: "Nature's bridge.jpg",
    82: "Single Decor Living root bridge.jpg",
    116: "Megaliths are spread across the length and breadth of the Khasi hills.jpg",
    136: "27 Padu 3.JPG",
    137: "Shad Suk Mynsiem 02.jpg",
    141: "Root bridge live.jpg"}
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in SWAP.items():
    if '"File:' + f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    shots = b["beats"][i]["shots"]
    k = [n for n, s in enumerate(shots) if s.get("still") and not s.get("clip")]
    assert len(k) == 1, i
    shots[k[0]] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in",
                   **{x: shots[k[0]][x] for x in ("motion", "label", "label_te", "cue") if x in shots[k[0]]}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
