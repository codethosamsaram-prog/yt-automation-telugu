"""Real pictures for boards/2026-12-24.json (Barbarika), 2026-12-25, each one looked at: the Kurukshetra war carved at Angkor Wat,
the Krishna-Arjuna chariot at Kurukshetra, a Ravi Varma print of Bhima and Hidimbi, two old Mahabharata paintings.
Run once: python research/barbarika_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/2026-12-24.json")
A = "Angkor Wat-West-Galerie-Kurukshetra-{}-2007-gje.jpg"
SWAP = {   # beat: file. Replaces the beat's only plain AI still.
    94: "Mahabharata001.jpg#5",                                # the armies march
    98: "Kurukshetra AngkorWat0708.jpg#12",                    # a Kaurava general in his chariot
    101: "Bhima and aswathama, razmnama. 1598 mughal.jpg",  # Ashwatthama
    104: "Shri Krishna Arjun chariot.jpg#14",
    135: "Bhima kill kalinga prince on elephant.jpg#8",        # Bhima in the war
    136: A.format("34")}                                       # chariots and fighters
ADD = {28: "Bhima and Hedemba.jpeg"}                        # Ghatotkacha's father and mother
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in {**SWAP, **ADD}.items():
    if '"File:' + f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    shots, new = b["beats"][i]["shots"], {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in"}
    if i in ADD:
        shots.append(new)
        continue
    k = [n for n, s in enumerate(shots) if s.get("still") and not s.get("clip")]
    if len(k) != 1:
        sys.exit(f"beat {i}: {len(k)} plain stills")
    shots[k[0]] = {**new, **{x: shots[k[0]][x] for x in ("motion", "label", "label_te", "cue") if x in shots[k[0]]}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
