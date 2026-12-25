"""Real paintings and photos of the Barbarika story for boards/2026-12-24.json (2026-12-25), each one looked at.
Run once: python research/barbarika_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/2026-12-24.json")
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (130, 0): "KRISHNA BREAKS HIS VOW.jpg",
    (8, 0): "Night View of the Sarovar.jpg#25",                # Kurukshetra today, Brahma Sarovar
    (14, 0): "2009 Shri Shyam Bhajan Amritvarsha Hyderabad1.JPG#15",
    (19, 0): "Panda and Kaurava armise face each other.jpg",
    (46, 0): "A royal couple in a pavilion with attendants.jpg",
    (104, 0): "Arjuna BattlesWith the Kauravas At Kuruksheta Bhagavad Gita.jpg#45",
    (110, 0): "The Battle of Kurukshetra.jpg",
    (131, 0): "DASWANTH Birth of Brhma and madhu-kaitabha kill by vishnu.jpg",
    (135, 0): "9th day War Kurukshetra.JPG"}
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
