"""Side-by-side scenes: exact Commons files (each looked at on 27 December 2026) in place of loose searches. python research/split_photos_20261227.py"""
import json
from pathlib import Path
Y = "File:15th century Yaganti Umamahesvara temple, Andhra Pradesh India - %s.jpg"
AIHOLE = "File:6th century Ravanaphadi cave temple, Ardhanarishvara (half Shiva, half Parvati), Aihole Hindu monuments Karnataka.jpg"
NEW = {("ashwatthama", 6, "right"): ("File:Brooklyn Museum - Krishna Counsels the Pandava Leaders Page from a Mahabharata series.jpg", "THE MAHABHARATA: ?"),
       ("ashwatthama", 134, "right"): ("File:Tamilnadu Govt-Oriental Manuscripts Library And Research Center-Mahabharata with drawing-Sanskrit-2025-Sep-11.jpg#25", None),
       ("yaganti", 35, "left"): (Y % 186, None), ("yaganti", 35, "right"): ("File:Hampi - Vittala Temple - Entrance Gopuram Top.jpg", None),
       # no free photo of Yaganti's own idol: the picture is from Aihole, so the label says what it shows, not "THE IDOL"
       ("yaganti", 55, "left"): (Y % 63, None), ("yaganti", 55, "right"): (AIHOLE, "HALF SHIVA, HALF PARVATI"),
       ("yaganti", 135, "left"): ("File:Yaganti Basavanna.jpg#15", None), ("yaganti", 135, "right"): (Y % 199, None),
       ("betaal-heads", 98, "right"): ("File:Vedas palm leaf manuscript, Tamil Grantha Script, Sanskrit, Tamil Nadu.jpg", None),
       ("betaal-heads", 98, "left"): ("File:5th to 6th century Bower manuscript, Sanskrit, early Gupta script, Kucha Xinjiang China, 4 folio pages.jpg", None),
       ("padmanabhaswamy", 119, "right"): ("File:Light Bulb 3.jpg", None),
       ("padmanabhaswamy", 85, "right"): ("File:Medieval Venetian ducat (FindID 805820).jpg", None)}
for slug in sorted({k[0] for k in NEW}):
    p = Path("boards/queue") / f"{slug}.json"
    raw = p.read_text(encoding="utf-8")
    b = json.loads(raw)
    text = json.dumps(b, ensure_ascii=False)
    for (s, i, side), (f, label) in NEW.items():
        if s != slug:
            continue
        x = b["beats"][i]["scene"]["split"][side]
        if json.dumps(f, ensure_ascii=False)[1:-1] in text and x.get("search") != f:
            print("ALREADY USED, skipped:", s, i, side, f)
            continue
        x["search"], x["pick"] = f, 1
        if label:
            x["label"] = label
    ind = 1 if raw.startswith('{\n "') else 2
    p.write_text(json.dumps(b, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
