"""Real pictures for the FIRST MINUTE of three queued scripts (2026-12-25), where most viewers leave. Each one looked at.
Run once: python research/opening_photos_20261225.py"""
import json
import sys
from pathlib import Path

SWAP = {   # script: {beat: file}. Replaces the beat's only plain AI still.
    "richest": {
        5: "Budhagupta gold coin , 477-487 CE , India.jpg",                             # India is on the list: the Guptas
        7: "Monumentum Ancyranum Res Gestae Divi Augusti Part 1.jpg#4",                 # what they wrote themselves
        10: "Photographs of the Mausoleum of Augustus 24 (cropped).jpg",                # the bronze pillars stood here
        12: "Aureus, Auguste, Lyon, btv1b104440369.jpg",
        13: "Relief of Soldiers of the Praetorian Guard 04 (51220287572).jpg#6",
        14: "Temple of Saturn, Roman Forum (32525595638).jpg"},                         # Rome's state treasury was in it
    "lepakshi": {
        12: "LEPAKSHI EAGLE ROCK.jpg",
        14: "Ravi Varma-Ravana Sita Jathayu.jpg#3",                                     # this exact moment, painted
        15: "Jatayu Bird Lepakshi.jpg#20"},                                             # the rock he fell on
    "sangameswaram": {3: "An Island in Neelam Sanjeeva Reddy Sagar behind Srisailam Project.jpg#8"}}   # the Srisailam backwater
for slug, swaps in SWAP.items():
    p = Path(f"boards/queue/{slug}.json")
    raw = p.read_text(encoding="utf-8")
    b = json.loads(raw)
    for i, f in swaps.items():
        if '"File:' + f.split("#")[0] in raw:
            sys.exit(f"already used: {f}")
        shots = b["beats"][i]["shots"]
        k = [n for n, s in enumerate(shots) if s.get("still") and not s.get("clip")]
        if len(k) != 1:
            sys.exit(f"{slug} beat {i}: {len(k)} plain stills")
        shots[k[0]] = {"search": "File:" + f, "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in",
                       **{x: shots[k[0]][x] for x in ("motion", "label", "label_te", "cue") if x in shots[k[0]]}}
    p.write_text(json.dumps(b, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
