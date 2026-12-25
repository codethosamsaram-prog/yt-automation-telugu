"""Real pictures for boards/queue/gandikota.json (2026-12-25), each one looked at: the fort, the gorge, Tavernier and his book.
Run once: python research/gandikota_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/gandikota.json")
SWAP = {   # beat: file. Replaces the beat's only plain AI still.
    6: "Hill fort and a large wall 02.jpg#10",
    11: "A ruined temple in Gandikota.jpg#14",                                   # the gopuram whose top has fallen
    16: "Gandikota Hills.jpg#8",
    22: "Gandikota river view.jpg#8",
    32: "Entrance to the fort of Gandikota.jpg#8",
    45: "Gandikota Fort (29267).jpg#15",
    56: "VEmana.jpg#5",                                                          # the poet's statue on Tank Bund
    63: "Title page - Tavernier Jean Baptiste - 1677.jpg",                       # part two of his book: India
    86: "Jacob d' Agar - Jean Baptiste Tavernier - KMSsp705 - Statens Museum for Kunst.jpg#14",
    92: "Diamond (48723573768).jpg#8",                                           # small uncut diamonds
    103: "The city and castle of Batavia 1655 to 1657.jpg#1",
    122: "Cornwallis's army marching towards Malwakul.jpg"}                      # the same war, 1791
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in SWAP.items():
    if '"File:' + f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    shots = b["beats"][i]["shots"]
    if len(shots) != 1 or not shots[0].get("still") or shots[0].get("clip"):
        sys.exit(f"beat {i}: not one plain still")
    shots[0] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in",
                **{x: shots[0][x] for x in ("motion", "label", "label_te", "cue") if x in shots[0]}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
