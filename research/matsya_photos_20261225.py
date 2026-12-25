"""Real pictures for boards/2026-12-23.json (Matsya 6000), each one looked at. Fewer free AI pictures are needed for its second try.
Run once: python research/matsya_photos_20261225.py"""
import json
import sys
from pathlib import Path

P = Path("boards/2026-12-23.json")
SWAP = {   # (beat, shot): file. Replaces a plain AI still.
    (6, 1): "Nodules polymétalliques observés lors de la campagne Nodinaut (Ifremer 00424-53575 - 34761).jpg#12",
    (13, 0): "Anim1753 - Flickr - NOAA Photo Library.jpg#6",                      # a sperm whale from the air
    (27, 0): "Coast Guard HC-130 and L’Atalante searching for Titan.jpg#20",      # the real search
    (31, 0): "Titan carbon fiber hull sits in storage (9057367).jpg",             # a piece of Titan's first hull
    (35, 0): "Forward dome salvage operation (Videoframe 93431).png",             # Titan's front dome on the seabed
    (38, 0): "Subject matter experts testify at U S Coast Guard Marine Board of Investigation Titan submersible hearing (8655026).jpg#8",
    (53, 0): "Cologne Germany Examination-of-fitting-xray-01.jpg#8",              # reading an X-ray film of a metal part
    (72, 0): "Campagne GHASS2 - Manoeuvre de mise à l'eau et de récupération du Nautile (Ifremer 00740-85213 - 41860).jpg#5",
    (74, 0): "Bras articulé du Nautile (Ifremer 00551-66328 - 51105).jpg#8",      # the Nautile's own arm
    (79, 0): "Nodules polymétalliques observés lors de la campagne Nodinaut (Ifremer 00424-53575 - 34750).jpg#12",
    (81, 1): "Nodules polymétalliques (Ifremer 00968-108015 - 57008).jpg#18",
    (85, 0): "Coupe transversale d'un nodule polymétallique (Ifremer 00562-67399).jpg",   # its growth rings
    (88, 0): "2015-04-14 18-20-14 Sonne SO239 157ROV11 Logo original.jpg",
    (99, 0): "Blacksmoker in Atlantic Ocean.jpg#22",
    (101, 0): "Bacterial mat.jpg",
    (109, 0): "Syntacticfoam.JPG"}                                              # that kind of foam under a microscope
raw = P.read_text(encoding="utf-8")
b = json.loads(raw)
for (i, k), f in SWAP.items():
    if f.split("#")[0] in raw:
        sys.exit(f"already used: {f}")
    s = b["beats"][i]["shots"][k]
    if s.get("search") or s.get("clip") or s.get("video_prompt") or not (s.get("still") or s.get("prompt")):
        sys.exit(f"beat {i} shot {k}: not a plain still: {list(s)}")
    b["beats"][i]["shots"][k] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in",
                                 **{x: s[x] for x in ("motion", "label", "label_te", "cue") if x in s}}
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
