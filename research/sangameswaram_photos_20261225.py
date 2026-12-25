"""Real photos for boards/queue/sangameswaram.json (2026-12-25). Every file was looked at on a picture sheet; each one shows the thing
the line talks about (the moved temple itself, the Papanasi board, the Srisailam reservoir, coins of the same two emperors).
Run once: python research/sangameswaram_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/queue/sangameswaram.json")
T = "7th century Sangameshwara Temple, Alampur, Telangana India - {}.jpg"
SWAP = {   # beat: file. Replaces the beat's last AI still, never a clip.
    5: T.format(52), 9: T.format(3), 11: "Gold Solidus of Constantius II, Antioch.jpg", 33: "Srisailam dam backwaters of Krishna river.jpg",
    42: T.format(8), 48: T.format(51), 51: "Gold Solidus of Anastasius I.jpg", 57: "Constantius II holed solidus.jpg", 60: T.format(57),
    70: T.format(65), 76: "Highway and rural road to Navabrahma temples group, Alampur, Telangana India - 1.jpg",
    85: "9th to 11th century Alampur Papanasi Temples, Telangana India - 1.jpg", 89: T.format(56), 92: T.format(58),
    98: "Srisailam-dam-with-gates-open-2.jpg", 114: T.format(4), 115: T.format(61), 119: T.format(64), 130: T.format(25),
    131: "Back Water View.jpg"}
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for i, f in SWAP.items():
    shots = b["beats"][i]["shots"]
    if "File:" + f in raw:
        sys.exit(f"already used: {f}")
    k = [n for n, s in enumerate(shots) if s.get("still") and not s.get("video") and not s.get("clip_from") and not s.get("video_prompt")]
    if not k:
        print(f"beat {i}: no plain still, skipped", [sorted(s) for s in shots])
        continue
    old = shots[k[-1]]
    shots[k[-1]] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": old.get("motion", "zoom_in"),
                    **{x: old[x] for x in ("label", "label_te", "cue") if x in old}}
    print(i, b["beats"][i]["narration"][:50], "->", f[-45:], old.get("label") or "")
b["beats"][57]["shots"][-1].update(label="A SIMILAR COIN", label_te="ఇలాంటి నాణెం")
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
