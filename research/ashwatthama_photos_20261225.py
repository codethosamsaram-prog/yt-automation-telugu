"""Real pictures for boards/queue/ashwatthama.json (2026-12-25), each one looked at: old paintings of the same scenes, the old English
Mahabharata's title page, and Asirgarh fort itself. Run once: python research/ashwatthama_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/ashwatthama.json")
MET = "'Asvatthama Fires the Narayana Weapon (Cosmic Fire) at the Pandavas', Folio from a Razmnama, ca. 1616-17, The Metropolitan Museum of Art 1.jpg"
SWAP = {   # beat: file. Replaces the beat's only plain AI still.
    31: "The Pandava and Kaurava armies face each other.JPG",            # rows of war elephants
    47: MET + "#40",                                                     # close-up: the fire reaching the Pandavas
    96: "Krishna's Karma sermon to Arjun, circa 1800-1810 CE, Kangra School of Art, National Museum, New Delhi.jpg",
    130: "A Vyasa, or public reader, reciting the Mahabharata.jpg",
    131: "Cover page of The Mahabharata translated by K.M. Ganguli (1883).jpg",
    137: "Aseer garh Fort - photo by Ashesh Shah (1).jpg",
    138: "Arjuna BattlesWith the Kauravas At Kuruksheta Bhagavad Gita.jpg",
    142: "AsirgarhFort.jpg"}
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in SWAP.items():
    if f'"File:{f}"' in raw:
        sys.exit(f"already used: {f}")
    shots = b["beats"][i]["shots"]
    k = [n for n, s in enumerate(shots) if s.get("still") and not s.get("clip")]
    assert len(k) == 1, i
    shots[k[0]] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in",
                   **{x: shots[k[0]][x] for x in ("motion", "label", "label_te", "cue") if x in shots[k[0]]}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
