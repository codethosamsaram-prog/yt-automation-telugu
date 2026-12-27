"""Pictures made ahead were looked at on 27 December 2026 before the render; these came out wrong and get a clearer description. python research/stills_repair_20261227.py"""
import json
from pathlib import Path
NOBUDDHA = "Buddha, seated monk, bald head, bare human bodies, people, English text, Thai or Chinese temples, plastic, cartoon style"
FIX = {"2026-12-26": {
    4: {"subject": "one smooth solid upright dark wooden pillar with straight sides and a rounded dome top, on a low round stone base, standing alone under still green water in a small stone room",
        "moment": "the flooded room, nothing moves", "setting": "a small dim granite room with bare block walls, an empty stone doorway behind the pillar, nothing else in the room",
        "details": "silt drifting, a few marigold petals floating, faint shafts of light from above", "avoid": "statues, figures, faces, Buddha, pots, jars, lids, a second pillar, English text, plastic, cartoon style, skulls"},
    75: {"subject": "a small old village house taken apart on open ground: the bare mud walls still stand, the wooden beams, the door and the roof tiles lie in neat rows beside it",
         "moment": "a home in pieces, ready to be moved", "details": "small chalk marks on the beams, stacked red tiles, a door lying flat on the grass",
         "avoid": "anything floating in the air, English text, readable signs, domes, modern phones, plastic, cartoon style"},
    121: {"subject": "three rolled black paper rubbings tied with string beside a rough broken granite slab, seen from the side", "moment": "the evidence comes to the office",
          "setting": "a 1980 Indian government office: a large wooden table, files tied with red tape, a brass lamp, a plain wall", "details": "an ink pad, a soft brush, black dust on the wood",
          "avoid": "writing, letters, drawings of buildings, pagoda roofs, English text, modern phones, plastic, cartoon style"}},
 "2026-12-27": {
    48: {"subject": "four small worn black granite statues of standing Hindu gods with tall pointed crowns and four arms, half buried in river sand", "people": "no people visible",
         "setting": "a dry sandy river bank in Rayalaseema, Andhra Pradesh, low rocky hills behind", "details": "wind-blown sand on the stone, one brass lamp and marigold flowers beside them", "avoid": NOBUDDHA},
    88: {"subject": "a large striped commander's tent pitched on the summit of a rocky hill beside a rock-cut road", "people": "two far-away Deccan guards with turbans, long cotton coats and spears at the entrance",
         "avoid": "European clothes, hats, modern coats, uniforms, modern flags, English text, European castles, modern vehicles, plastic, cartoon style, a real person's face"},
    89: {"subject": "four large pear-shaped pearls on dark red velvet in a small open leather case, very close", "moment": "the pearls revealed", "people": "no people visible",
         "avoid": "people, hats, modern coats, English text, plastic, cartoon style"},
    109: {"subject": "six large dark copper statues of crowned four-armed Hindu gods in a row in a dim granite hall, oil lamps before them", "people": "one elderly priest in a white dhoti, small, seen from behind",
          "setting": "the pillared inner hall of a Vijayanagara-style granite temple in Andhra Pradesh", "avoid": NOBUDDHA.replace("people, ", "")},
    110: {"subject": "one ten-foot-tall dark copper statue of a crowned four-armed Hindu god with a flower garland, towering beside a small granite doorway", "moment": "its height against the doorway",
          "setting": "the dim pillared inner hall of a Vijayanagara-style granite temple in Andhra Pradesh", "avoid": NOBUDDHA},
    131: {"subject": "an old rusted cannon on a rock ledge, a bright paraglider with a curved cloth wing small in the sky far above the gorge", "setting": "the red rock gorge of Gandikota in Andhra Pradesh today, a ruined fort wall on the edge",
          "avoid": "aeroplanes, biplanes, metal barrels, smoke, English text, readable signs, European castles, plastic, cartoon style"}}}
for day, fixes in FIX.items():
    p = Path(f"boards/{day}.json")
    raw = p.read_text(encoding="utf-8")
    b = json.loads(raw)
    for i, new in fixes.items():
        s = next(s for s in b["beats"][i]["shots"] if s.get("still"))
        assert not s.get("clip"), (day, i)
        s["still"].update(new)
    p.write_text(json.dumps(b, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8", newline="\n")
