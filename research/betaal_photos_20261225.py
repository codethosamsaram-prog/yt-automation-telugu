"""Real pictures for boards/queue/betaal-heads.json (2026-12-25), each one looked at: drawings from the old books of these very tales
(Burton 1870), the Chandamama team in 1952, a medieval Vetal statue from Goa. Not used: the 1913 Telugu
Vikramarka Charitramu title page (a different set of tales) and Ryder 1917
page060f (a woman beside a hanging rope: YouTube may restrict the video). Run once: python research/betaal_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/betaal-heads.json")
B = "Vikram & Vampire (1870, p {}).jpg"
SWAP = {   # beat: file. Replaces the beat's only plain AI still.
    13: "Chandamama Magazine team.png",
    16: "Katha Sarita Sagarah.JPG",
    17: "Folio from Kathasaritsagara.JPG#12",
    38: "Vetal, epoca medievale, da sarzora, goa.jpg#14",
    93: "Edwards Richard Burton 1864 slnsw.jpg#42",
    95: B.format("226") + "#30",
    96: B.format("010"),
    120: B.format("260") + "#8",
    131: B.format("247")}
ADD = {134: "Vikramaditya (king).jpg#8"}   # after the clip: the king's statue at Ujjain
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
