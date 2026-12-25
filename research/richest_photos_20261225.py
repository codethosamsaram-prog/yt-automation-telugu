"""Real pictures for boards/queue/richest.json (2026-12-25), each one looked at: the richest people themselves, as painted, carved or
photographed. "J.D. Rockefeller (New York)" on Commons looks like his son, so the 1917 portrait is used.
Run once: python research/richest_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/richest.json")
SWAP = {   # beat: file. Replaces the beat's only plain AI still.
    8: "Statue-Augustus-Prima-Porta-thumb.jpg",
    18: "Marathon museum - BE 11 - Herodes Atticus.jpg",
    35: "Fa Hsien at the ruins of Asoka's palace.jpg",
    44: "Seal of Harshavardhana found in Nalanda.jpg",
    45: "098 Xuanzang.jpg#22",                                             # stone relief at Buddhavanam, Telangana
    55: "Harun al-Rashid receives envoys from Charlemagne.jpg",
    57: "Jacob Jordaens - Tribute of the Caliph Harun al-Rashid to Charlemagne.jpg",
    62: "Rajaraja mural-2.jpg#8",                                          # the king in his own temple's wall painting
    63: "Tanjore Brihadeeshwar temple.jpg",
    75: "Kublai Khan square.jpg",
    76: "Liu-Kuan-Tao-Jagd.JPG",
    82: "Catalan Atlas BNF Sheet 6 Mansa Musa.jpg",                        # the 1375 map: Musa holding a gold coin
    110: "Portrait of Shah Jahan on the Peacock Throne MET DP322116.jpg#30",
    113: "Nadir Shah on the Peacock Throne after his defeat of Muhammad Shah. ca. 1850, San Diego MOA.jpg",
    114: "Bazaar at Murshidabad, West Bengal. Etching by James Moffat, Wellcome V0050451.jpg",
    120: "Cornelius Vanderbilt Daguerrotype.jpg#14",
    123: "Acción de la Standard Oil.jpg",
    124: "John D. Rockefeller 1917 painting.jpg"}
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in SWAP.items():
    if "File:" + f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    shots = b["beats"][i]["shots"]
    k = [n for n, s in enumerate(shots) if s.get("still") and not s.get("clip")]
    assert len(k) == 1, i
    shots[k[0]] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in",
                   **{x: shots[k[0]][x] for x in ("motion", "label", "label_te", "cue") if x in shots[k[0]]}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
