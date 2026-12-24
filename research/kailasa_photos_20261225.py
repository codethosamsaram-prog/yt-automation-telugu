"""Kailasa, after render 48 (critic 59): one exact, looked-at photo per line instead of vague searches (a Versailles staircase and a
"Grotesques" tapestry had come from an art museum), the wrong year on James Wales's line, the scribe's shirt, more keyword labels."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "boards" / "2026-12-21.json"
V = "Ellora caves - Kailasa Temple (cave 16) vrvbajel0924 ({}).jpg"
A = "Aurangabad - Ellora - Kailashnath Temple - 3.jpg"
FIRST = {21: A, 22: "Ellora Caves, India, Dashavatara Temple, Cave 15.jpg", 23: V.format(157),
         25: "Ellora Caves, India, Religious shrines in Kailash-Kailasa Temple.jpg",
         27: "A closeup of Vimana Sikhara Spire above Garbha Griya on Hindu temple Cave 16 Ellora India.jpg",
         32: "Sri Kailash Temple, Side View, Ellora caves.jpg", 33: "Ellora , Kailas mandir from top ,Aurangabad,India.jpg",
         34: "Ellora caves by Dinesh Valke (50757848182).jpg", 35: "Cave temple 2.JPG", 36: "Apex of Ellora cave Temple.jpg",
         38: V.format(686), 39: V.format(597), 66: "Gajalakshmi, Cave No. 16 (Kailasa Temple), Ellora Caves.jpg",
         68: "Ellora Cave F.JPG", 71: "Basement of Elephants Kailasa Cave 16.jpg",
         76: "Ellora, tempio kailasanatha (grotta 16), 750-775 dc ca., Gajasurasamhara 01.jpg",
         93: "Ellora caves by Dinesh Valke (50757849387).jpg", 96: "Ellora caves by Dinesh Valke (50757848182).jpg#40",
         105: "Ellora Caves - panoramio (118).jpg"}
# plain AI pictures of the temple -> the temple itself
REAL = {9: "Aurangabad caves25.jpg", 54: V.format(1), 67: "Gajalakshmi, Cave No. 16 (Kailasa Temple), Ellora Caves.jpg#15",
        70: "Ellora Caves - panoramio (51).jpg", 73: "Ellora Caves 177.jpg", 79: V.format(504),
        80: "1 Ganga Yamuna Saraswati at Ellora cave Hindu India.jpg", 81: V.format(309), 98: "Corridor at Cave 16, Ellora.jpg",
        101: "Ellora Caves - Cave 16 - Inside 4.JPG", 104: "Ellora Caves 0445.jpg",
        109: "1996 -210-27A (Dec95) Aurangabad Ellora Caves (2234166290).jpg", 122: "Cave temple 1.JPG", 124: "Ellora Cave A.jpg",
        128: "Antique ellora cave.jpg", 139: "Ellora Caves - panoramio (108).jpg"}
LABEL = {7: "THE TWIST", 30: "VICTORY TEMPLE", 47: "NO SCAFFOLDING", 83: "YAJNASHALA", 85: "KALA", 87: "BLOOD DEMON",
         95: "GODS WATCHING", 100: "THE 10TH HEAD", 129: "BAHMANI SULTANS", 132: "1790s", 135: "WORLD HERITAGE"}

b = json.loads(P.read_text(encoding="utf-8"))
B = b["beats"]
photo = lambda f, m: {"search": f"File:{f}", "pick": 1, "motion": m}  # noqa: E731
for i, f in FIRST.items():
    s = B[i]["shots"][0]
    assert s.get("search") and not s.get("clip"), i
    B[i]["shots"][0] = photo(f, s.get("motion", "zoom_in"))
for i, f in REAL.items():
    s = B[i]["shots"]
    assert len(s) == 1 and s[0].get("still") and not any(s[0].get(k) for k in ("clip", "hero", "label", "inset", "video")), (i, s[0].keys())
    B[i]["shots"] = [photo(f, s[0].get("motion", "zoom_in"))]
assert len(B[76]["shots"]) == 2 and not B[76]["shots"][1].get("clip")
B[76]["shots"][1] = photo("Ellora138.jpg", "zoom_in")
B[84]["shots"] = [s for s in B[84]["shots"] if s.get("still")]
for i, t in LABEL.items():
    s = B[i]["shots"][0]
    assert s.get("still") and (i == 132 or not s.get("label")), i
    s["label"] = t
st = B[114]["shots"][0]["still"]
st["people"] = ("a bare-chested 8th-century court scribe, a white cotton uttariya cloth over one shoulder, a white dhoti, sacred thread, grey topknot; "
                "a Rashtrakuta king in a gold crown behind")
st["avoid"] = "stitched shirt, sleeves, collar, modern haircut, brick or cement building, marble, tube lights, plastic, phones, Egyptian or Greek style, English text"
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("ok", sum(1 for x in B for s in x.get("shots") or [] if s.get("search")), "photos")
