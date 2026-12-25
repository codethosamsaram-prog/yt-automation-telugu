"""Real pictures for the first minute of boards/queue/ashwatthama.json (2026-12-25), each one looked at.
Run once: python research/ashwatthama_opening_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/ashwatthama.json")
ADD = {   # beat: file, after the beat's AI still
    5: "Arastthaman propitiates Śiva before making a night attack on the Pandava camp.jpg",   # what he really did
    7: "Tamilnadu Govt-Oriental Manuscripts Library And Research Center-Mahabharata with drawing-Sanskrit-2025-Sep-11.jpg#4",
    11: "Mahabharata bas relief Drona Angkor.jpg#6",
    13: "Churning of the ocean - Manthan.jpg#36"}   # the seven-headed horse, from an old copy of the Mahabharata
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in ADD.items():
    if '"File:' + f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    shots, new = b["beats"][i]["shots"], {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_out" if i == 13 else "zoom_in"}
    shots.append(new)
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
