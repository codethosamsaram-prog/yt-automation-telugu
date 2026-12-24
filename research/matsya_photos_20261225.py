"""Matsya 6000: every loose photo search -> the exact Commons file that was looked at (2026-12-25).
01 and 08 of the nodule set are crusts, and USN 1044872 shows other officers than the two men of the 1960 dive: not used."""
import json
from pathlib import Path
P = Path(__file__).resolve().parents[1] / "boards" / "2026-12-23.json"
N = "Manganese-nodule-{} hg.jpg"
F = {(5, 0): "Wreckage of Titan submersible aft section.png", (6, 0): N.format("05"), (13, 1): "Mother and baby sperm whale.jpg",
     (16, 0): "Hal - Melanocetus johnsonii - 4.jpg", (21, 0): "Expl1874 - Flickr - NOAA Photo Library.jpg",
     (21, 1): "Embarquement du Nautile sur le Pourquoi Pas ? (Ifremer 01010-112195 - 58965).jpg",
     (24, 0): "Titan submersible on the ocean floor.jpg", (26, 0): "Titanic wreck bow.jpg",
     (30, 0): "U.S. Coast Guard marine safety engineers conduct a survey of the aft titanium endcap from Titan - 231001-G-G0000-1001.jpg",
     (45, 0): "Chandrayaan-3, LVM3 M4 lifting off from SDSC SHAR.jpg",
     (68, 0): "Embarquement du Nautile sur le Pourquoi Pas ? (Ifremer 01010-112195 - 58956).jpg",
     (69, 0): "Embarquement du Nautile à bord du Pourquoi pas ? (Ifremer 01010-112198 - 58973).jpg",
     (74, 1): "Johnson-Sea-Link submersible.jpg", (78, 0): N.format("09"), (80, 0): N.format("06"), (81, 0): N.format("07"), (83, 0): N.format("03"), (85, 1): N.format("04"),
     (40, 1): "Bathyscaphe Trieste.jpg", (42, 0): "Bathyscaphe Trieste sphere.jpg",
     (68, 1): "Embarquement du Nautile à bord du Pourquoi pas ? (Ifremer 01010-112198 - 58966).jpg",
     (90, 0): "Indian research vessel Samudra Manthan at Port Blair.JPG", (94, 0): "Matsya Avatar, ca 1870.jpg",
     (94, 1): "Sculpture of Varaha Avatar @ Udaygiri Caves.JPG", (96, 1): "Dumbo-hires (cropped).jpg",
     (97, 0): "Alvin (DSV-2) and Atlantis II(2).jpg", (98, 0): "Expl1373 - Flickr - NOAA Photo Library.jpg",
     (100, 0): "MARUM Schwarzer Raucher.jpg", (104, 0): "Bathyscaphe Trieste Piccard-Walsh.jpg", (105, 0): "Bathyscaphe Trieste hoisted.jpg"}
if __name__ == "__main__":
    b = json.loads(P.read_text(encoding="utf-8"))
    for (i, k), f in F.items():
        s = b["beats"][i]["shots"][k]
        assert s["search"] and not s.get("clip")
        s["search"], s["pick"] = f"File:{f}", 1
    P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("ok", len(F))
