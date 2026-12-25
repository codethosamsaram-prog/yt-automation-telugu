"""Real photos for boards/queue/padmanabhaswamy.json (2026-12-25), each one looked at on a picture sheet. No real photo of the vaults or
their doors exists, so those stay AI pictures; a palace door must never stand in for the vault door.
Run once: python research/padmanabhaswamy_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/padmanabhaswamy.json")
SWAP = {   # beat: file. Replaces the beat's only plain AI still.
    3: "Old view of the Padmanabhaswamy Temple.png",                          # from the air, early 1900s
    17: "Old image of the Padmanabhaswamy Temple.png",
    35: "Marthanda Vurmah Maha Rajah.png",                                    # old drawing of the king
    41: "Marthanda Vurmah Maha Raja Performing Thulapurusha Danum.png",       # the king weighed for his gift
    44: "Interior of the Padmanabhaswamy Temple.png",
    52: "People outside the Padmanabhaswamy Temple.jpg",
    54: "Thiruvananthapuram Temple.jpg#2",                                    # crop cuts off the slide's caption
    60: "Seal of Ramavarma Travancore Thevally Palace.jpg",
    85: "Travancore Rupee - Reverse.jpg",                                     # the temple's conch on the state's coin
    92: "Chief Justice's Court.jpg",
    103: "Padmanabhaswamy Temple - East Nada.JPG#28",
    114: "Hon'ble Apex Court.jpg",
    132: "The temple tank - Padmatheertha kulam.JPG"}
ADD = {36: "Marthanda Vurmah Maha Rajah Making Over The Kingdom To Padmanabha Swamy.png"}   # after the clip: the same scene, drawn long ago
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in {**SWAP, **ADD}.items():
    if "File:" + f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    shots, new = b["beats"][i]["shots"], {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in"}
    if i in ADD:
        shots.append(new)
        continue
    k = [n for n, s in enumerate(shots) if s.get("still") and not s.get("clip")]
    assert len(k) == 1, i
    shots[k[0]] = {**new, **{x: shots[k[0]][x] for x in ("motion", "label", "label_te", "cue") if x in shots[k[0]]}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
