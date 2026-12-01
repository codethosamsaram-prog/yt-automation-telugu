"""Builds boards/queue/lepakshi.json: Lepakshi Veerabhadra Temple, the hanging pillar (owner-approved queue topic).

Queued script (owner 2026-11-30): the college GPU makes its clips in the weekly session; the evening Phase 0 releases
it as boards/<date>.json (it keeps "clip_board": "lepakshi").
    python3.13 research/build_lepakshi_board.py [queue_order]

Facts: Wikipedia, the photo archives and OpenStreetMap were unreachable from the writing session (2026-12-01), so
every fact comes from web-search results (sources listed in the board). Disputed details are left out or told as
legend (Jatayu "le pakshi", Virupanna's eyes, the British engineer, the naga carved before lunch). Map coordinates
are the well-known positions of the towns (Nominatim blocked). No real photos were picked (archives blocked):
every shot is a detailed AI still; the beat-level `search` stays as the render-time fallback photo.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1

# ---------------------------------------------------------------- shared look
TEMPLE = ("Lepakshi Veerabhadra Temple, Andhra Pradesh: a 16th-century Vijayanagara-style granite temple on a low bare "
          "grey granite hill shaped like a tortoise back; plain grey stone walls with carved bands, a modest stepped "
          "stone vimana over the sanctum, a wide open pillared hall with a flat stone-slab roof, outer stone wall")
HALL = ("inside the open natya mandapa of Lepakshi temple: rows of richly carved grey granite pillars, a flat stone "
        "ceiling covered in faded 16th-century Vijayanagara murals in ochre, red, black and white, worn stone floor")
PILLAR = ("the hanging pillar of Lepakshi: one carved grey granite pillar at the edge of the hall whose base does not "
          "touch the floor, a thin dark gap under it, the other pillars standing firmly on the floor")
NANDI = ("the giant monolithic Lepakshi Nandi: a seated stone bull carved from one grey granite boulder, about 4.5 m "
         "high and 8 m long, on open ground beside a village road, facing the temple hill")
NAGA = ("the Lepakshi Naga Linga: a huge dark granite Shivalinga under a giant seven-hooded cobra whose body coils three "
        "times around it, all carved from one rock, in an open stone courtyard on the hill")
KALYANA = ("the unfinished Kalyana mandapa of Lepakshi: an open-air platform of tall, finely carved granite pillars "
           "with NO roof, open sky above them")
ROAD = ("the dry Rayalaseema countryside of Sri Sathya Sai district, Andhra Pradesh: red soil, scattered grey granite "
        "boulder hills, palmyra palms, groundnut fields, a narrow village road")
COURT = ("a 16th-century Vijayanagara royal court: carved granite pillars, silk canopies, brass oil lamps, a raised "
         "throne platform")
SKY = ("the sky over the granite hills of ancient Andhra in the Ramayana age: dry scrub forest, boulder hills, no "
       "buildings")
WALL = "a dim stone corridor wall of the Lepakshi temple, old grey granite with faint reddish-brown stains"

PILGRIMS = ("Telugu pilgrims: men in white dhoti and shirt with vibhuti and kumkum on the forehead, women in cotton "
            "sarees with jasmine in their hair, children, an elderly couple")
SCULPTORS = ("16th-century Telugu stonemasons: lean bare-chested men in knee-length off-white dhotis and cloth turbans, "
             "iron chisels and wooden mallets")
VIRUPANNA = ("Virupanna, a dignified 16th-century Vijayanagara official in his 40s: thin moustache, tall red-and-gold "
             "turban, white angavastram over a silk dhoti, gold earrings, three white vibhuti stripes on the forehead")
KING = ("a 16th-century Vijayanagara king in his 40s: tall gold crown-cap, pearl necklaces, rich silk dhoti, seated on "
        "a throne, courtiers in turbans around him")
JATAYU = ("Jatayu, an enormous ancient eagle-vulture with dark bronze and white feathers, wings about 10 m wide, wise "
          "old eyes")
RAMA = ("Rama: a calm young prince with dusky skin, long dark hair tied in a knot, yellow silk dhoti, a bow across his "
        "shoulder, with his brother Lakshmana in saffron behind him")
RAVANA = ("Ravana: a towering ten-headed demon king in gold armour and crown, in a flying golden chariot (Pushpaka), "
          "Sita in a yellow saree struggling beside him")
ENGINEER = ("a British colonial engineer of the early 1900s in a khaki suit and sola topi, with two Indian assistants "
            "in white dhotis and turbans")
NOBODY = "no people visible"

CLEAR = "clear dry weather, deep blue sky, a few white clouds"
HAZE = "hot dry haze, pale sky"
STILLAIR = "still air indoors"
STORM = "dark storm clouds, wind, dust"
DUSK = "dusk, the sky fading from orange to indigo"

SUN = "warm late-afternoon sunlight, crisp long shadows"
SHAFT = "a single shaft of daylight through the open side of the hall, deep shadows, dust in the beam"
LAMP = "warm golden oil-lamp light only, deep shadows"
GOLD = "golden-hour light, long shadows, glowing rim light"
NIGHT = "night: warm torch and lamp light against deep blue-black"
DRAMA = "harsh dramatic side light, high contrast"

G_WARM = "warm ochre, saffron and stone-grey tones, gentle contrast"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_MYTH = "painterly epic realism, warm amber against deep blue, mythic haze"
G_ARCH = "slightly desaturated period tones, soft film grain"

TEMPLE_AVOID = "tall painted modern gopuram, North Indian shikhara, marble, tiles, tube lights, plastic, tourists' phones"

CUR = dict(P=NOBODY, S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)   # chapter defaults, changed as the story moves


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=TEMPLE_AVOID,
      motion="zoom_in", label="", v=None, hero=False):
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": avoid}, "motion": motion}
    if label:
        s["label"] = label
    if v:
        t0, t1, t2, cam, physics, sound = v
        s["clip"] = {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}
        if hero:
            s["hero"] = True
    return s


beats = []


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Lepakshi temple"):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": visual or (shots[0]["still"]["subject"][:120] if shots else f"{scene['type']} graphic")}
    if reveal:
        b["reveal"] = True
    if shots:
        b["shots"] = shots
    if scene:
        b["scene"] = scene
    beats.append(b)


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


LEP, HINDU, BLR, HAMPI = [77.6097, 13.8037], [77.4910, 13.8290], [77.5946, 12.9716], [76.4600, 15.3350]

# ================================================================ 0 HOOK
CUR.update(S=HALL, W=STILLAIR, L=SHAFT, G=G_MYST)
B("ఒక రాతి స్తంభం... పైకప్పు నుంచి వేలాడుతోంది. కింద నేలను అసలు తాకడం లేదు!",
  "Oka raathi sthambham... paikappu nunchi velaaduthondi. Kinda nelanu asalu thaakadam ledu!", 0, [
    S("a carved granite pillar hanging from the stone ceiling, a glowing thin gap between its base and the floor",
      "a cotton cloth sliding slowly through the gap under the pillar, held by an unseen hand",
      "the carved base of the pillar a finger's width above the worn floor, light passing under it, dust in the air",
      "low floor-level close-up, 35 mm lens, the gap in the centre of frame", Sx=PILLAR, label="HANGING PILLAR",
      hero=True, v=(
        "the camera glides along the floor toward the pillar's base; light glows in the thin gap underneath.",
        "a white cotton cloth slides into the gap from the left and moves smoothly under the pillar.",
        "the cloth comes out on the right side; the pillar stays perfectly still above it.",
        "slow dolly in at floor level, then hold",
        "the pillar never moves; only the cloth moves and the dust drifts in the light beam",
        "a low eerie drone, the soft rustle of cloth")),
])
B("భక్తులు దాని కింద నుంచి ఒక బట్టను... అటు నుంచి ఇటు లాగుతారు.",
  "Bhakthulu daani kinda nunchi oka battanu... atu nunchi itu laaguthaaru.", 0, [
    S("two Telugu pilgrims kneeling at the base of the hanging pillar pulling a cloth through the gap",
      "a woman pulls a red cloth out from under the pillar, her husband watching amazed",
      "a red cotton cloth, jasmine in her hair, a brass pooja plate on the floor beside them",
      "medium shot from the side, 50 mm lens", P=PILGRIMS, Sx=PILLAR, motion="pan_right", v=(
        "a woman in a green saree pushes one end of a red cloth under the pillar.",
        "on the other side her husband takes the end and pulls it through slowly.",
        "both look up at the pillar, then at each other, amazed.",
        "static medium shot, slight push in",
        "the cloth slides freely under the pillar; the pillar does not move",
        "soft temple bells, murmurs")),
])
B("దాదాపు ఐదు వందల ఏళ్లుగా... ఆ స్తంభం అలాగే ఉంది. ఎలా సాధ్యం?",
  "Daadaapu aidu vandala ellugaa... aa sthambham alaage undi. Ela saadhyam?", 0, [
    S("the long pillared hall of Lepakshi with one pillar slightly apart from the others",
      "silent and timeless, a shaft of light falling exactly on the hanging pillar",
      "rows of carved pillars, faded murals on the ceiling, the one pillar's dark gap visible at its foot",
      "wide symmetrical shot down the hall, 24 mm lens", motion="zoom_in"),
])
B("అసలు ఈ స్తంభం గాల్లో ఎలా వేలాడుతోంది? దీన్ని ఎవరు, ఎందుకు ఇలా కట్టారు?",
  "Asalu ee sthambham gaallo ela velaaduthondi? Deenni evaru, enduku ilaa kattaaru?", 0, [
    S("extreme close-up of the gap under the pillar with a dark shadow of a tall robed figure falling across it",
      "an eerie moment: a long shadow stretches over the floor toward the pillar",
      "carved lotus petals on the pillar's base, the shadow's edge, motes of dust",
      "macro lens at floor level, shallow depth of field", label="ఎలా?", motion="zoom_in"),
])
B("ఆ రహస్యం ఏంటో... ఈ వీడియో చివరి వరకు చూస్తే మీకే అర్థమవుతుంది.",
  "Aa rahasyam ento... ee video chivari varaku choosthe meeke ardhamavuthundi.", 0, [
    S("Lepakshi temple on its grey granite hill seen from afar at sunset", "the whole temple glowing, mysterious",
      "the tortoise-shaped hill, the stone wall, palmyra palms around, birds flying home",
      "drone at 80 m slowly circling, 24 mm lens", Sx=TEMPLE, W=CLEAR, L=GOLD, G=G_WARM, motion="pan_left", v=(
        "the drone circles slowly; the grey temple glows orange on its rounded granite hill.",
        "birds cross the frame; the long shadows of the pillars stretch across the hill.",
        "the sun touches the horizon behind the temple.",
        "slow orbit to the left, steady",
        "only light, birds and shadows move; the temple stays solid",
        "evening birds, a soft flute")),
])
B("ఇది కట్టుకథ కాదు. యునెస్కో కూడా ఈ ఆలయాన్ని... తన టెంటేటివ్ లిస్ట్‌లో చేర్చింది.",
  "Idi kattukatha kaadu. UNESCO kooda ee aalayaanni... thana tentative list lo cherchindi.", 0,
  scene={"type": "document", "fact": {
      "title": "UNESCO World Heritage Centre: Tentative Lists", "source": "UNESCO World Heritage Centre, Tentative List "
      "entry 6607", "headline": "ON UNESCO'S LIST",
      "paragraphs": [
          "Sri Veerabhadra Temple and Monolithic Bull (Nandi), Lepakshi (The Vijayanagara Sculpture and Painting Art "
          "Tradition)",
          "Added to Tentative List: 2022"],
      "highlight": ["Sri Veerabhadra Temple and Monolithic Bull (Nandi), Lepakshi (The Vijayanagara Sculpture and "
                    "Painting Art Tradition)"]}},
  visual="document: UNESCO tentative list entry for the Lepakshi Veerabhadra temple and Nandi")
B("కానీ ఈ గుడిలో రహస్యం ఆ స్తంభం ఒక్కటే కాదు... ఒక గోడ మీద ఎర్రటి మరకలు కూడా ఉన్నాయి.",
  "Kaani ee gudilo rahasyam aa sthambham okkate kaadu... oka goda meeda errati marakalu kooda unnaayi.", 0, [
    S("a dim stone wall with faint reddish-brown stains lit by a single flickering oil lamp",
      "the lamp flame bends and the stains seem to darken", "rough granite, two round reddish marks, soot above the lamp",
      "slow close-up, 50 mm lens", Sx=WALL, L=LAMP, avoid=TEMPLE_AVOID + ", blood, gore, eyes", v=(
        "a single oil lamp flickers at the bottom of the frame; the wall is mostly dark.",
        "the flame grows and light crawls up the wall, revealing two faint reddish marks.",
        "the flame bends in a draught and the marks fall back into shadow.",
        "very slow push in toward the marks",
        "only the flame and the light move; the wall is solid stone",
        "a low heartbeat drone, a distant bell")),
])
B("ఈ ఆలయం ఉన్నది మన ఆంధ్రప్రదేశ్‌లోనే... శ్రీ సత్యసాయి జిల్లా, లేపాక్షి గ్రామంలో.",
  "Ee aalayam unnadi mana Andhra Pradesh lone... Sri Sathya Sai jilla, Lepakshi graamamlo.", 0,
  scene={"type": "map", "map": {"pins": [{"lonlat": LEP, "label": "లేపాక్షి", "at": 1.5},
                                         {"lonlat": HINDU, "label": "హిందూపురం", "at": 3.0},
                                         {"lonlat": BLR, "label": "బెంగళూరు", "at": 4.5}],
                                "routes": [{"from": BLR, "to": LEP, "at": 5.0, "color": "#38BDF8", "dashed": True}],
                                "focus": [[77.30, 12.80], [77.90, 14.00]]}},
  visual="map: Lepakshi near Hindupur, about 120 km north of Bengaluru")

# ================================================================ 1 THE NAME
CUR.update(P=NOBODY, S=ROAD, W=HAZE, L=SUN, G=G_WARM)
B("బెంగళూరు నుంచి దాదాపు నూట ఇరవై కిలోమీటర్లు, హిందూపురానికి పదిహేను కిలోమీటర్ల దూరంలో ఉంటుంది.",
  "Bengaluru nunchi daadaapu noota iravai kilometerlu, Hindupuraaniki padihenu kilometerla dooramlo untundi.", 1, [
    S("a narrow village road winding through red-soil fields toward a low grey granite hill with a temple on it",
      "a quiet afternoon, a bullock cart on the road", "groundnut fields, palmyra palms, boulder hills on the horizon",
      "high wide shot, 35 mm lens", motion="pan_right"),
])
B("చుట్టూ ఎర్రటి నేల, పెద్ద పెద్ద బండరాళ్ల కొండలు... మధ్యలో ఒక చిన్న పల్లెటూరు.",
  "Chuttoo errati nela, pedda pedda bandaraalla kondalu... madhyalo oka chinna palletooru.", 1, [
    S("Lepakshi village among red fields and grey boulder hills at golden hour", "a calm village evening",
      "tiled-roof houses, a temple wall on the hill, cattle returning home, smoke from kitchens",
      "drone at 100 m drifting forward, 24 mm lens", P="villagers and cattle far below", L=GOLD, motion="zoom_in"),
])
B("అసలు ఈ ఊరికి... లేపాక్షి అనే వింత పేరు ఎలా వచ్చింది?",
  "Asalu ee ooriki... Lepakshi ane vintha peru ela vachchindi?", 1, [
    S("an old village elder sitting on a stone platform under a banyan tree in Lepakshi village, looking at the hill",
      "he points toward the temple hill as if starting a story", "a walking stick, a white towel on his shoulder, "
      "children sitting around him", "medium shot, 50 mm lens",
      P="a Telugu village elder in his 70s with a white moustache, white dhoti and shirt, vibhuti on his forehead",
      motion="zoom_in"),
])
B("ఈ ప్రశ్నకు ఇక్కడి పెద్దలు రెండు కథలు చెబుతారు. మొదటిది... ఒక పక్షి కథ.",
  "Ee prashnaku ikkadi peddalu rendu kathalu chebuthaaru. Modatidi... oka pakshi katha.", 1, [
    S("a giant eagle-like bird's shadow sweeping over the granite boulders of Lepakshi", "a hint of the legend",
      "the dark winged shadow on red soil and rock, a dry wind", "high wide shot, 35 mm lens", W=HAZE,
      motion="pan_left", label="2 కథలు"),
])
B("దానికి సమాధానం రామాయణంలో ఉందని... ఇక్కడి ప్రజలు నమ్ముతారు.",
  "Daaniki samaadhaanam Raamaayanamlo undani... ikkadi prajalu nammuthaaru.", 1, [
    S("a palm-leaf Ramayana manuscript opened on a wooden stand beside a brass oil lamp",
      "the lamp flickers over the ancient leaves", "inked Telugu letters on palm leaves, a string through the "
      "bundle, marigold petals", "close-up, 85 mm lens", Sx="a village house's prayer corner, mud wall",
      L=LAMP, avoid="readable modern text, printed books", motion="zoom_in"),
])
CUR.update(S=SKY, W=STORM, L=DRAMA, G=G_MYTH)
B("రావణుడు సీతమ్మను... పుష్పక విమానంలో లంకకు ఎత్తుకుపోతున్నాడు.",
  "Raavanudu Seethammanu... Pushpaka vimaanamlo Lankaku etthukupothunnaadu.", 1, [
    S("Ravana's golden flying chariot racing south across a stormy sky with Sita inside",
      "Sita stretches her arm out, her jewellery falling toward the hills below", "glowing gold chariot, "
      "flying silk, storm clouds, granite hills far below", "wide low-angle shot, 24 mm lens", P=RAVANA,
      avoid="aeroplane, spaceship", hero=True, v=(
        "the golden chariot bursts out of the clouds from the left, flying fast.",
        "it races across the sky; Sita reaches out, her yellow saree whipping in the wind.",
        "a few gold ornaments fall from her hand toward the hills below.",
        "tracking pan following the chariot",
        "the chariot flies smoothly, cloth and hair blow backwards in the wind",
        "wind, a woman's cry, thunder")),
])
B("అప్పుడు జటాయువు అనే పెద్ద పక్షి... రావణుడిని అడ్డుకుంది.",
  "Appudu Jataayuvu ane pedda pakshi... Raavanudini addukundi.", 1, [
    S("the giant bird Jatayu diving at Ravana's flying chariot", "the bird's talons open, wings spread wide",
      "storm light on bronze feathers, the chariot's gold glare", "dynamic low angle, 24 mm lens", P=JATAYU,
      motion="zoom_in", v=(
        "Jatayu appears high above, folds its huge wings and dives.",
        "it slams into the side of the chariot, wings beating, talons striking.",
        "the chariot lurches; feathers scatter in the wind.",
        "fast tilt down following the dive, slight shake",
        "the bird's wings beat with real weight; feathers drift in the wind",
        "a piercing bird cry, wing beats, thunder")),
])
B("ఆకాశంలో భయంకరమైన యుద్ధం... చివరికి రావణుడు జటాయువు రెక్కను నరికేశాడు.",
  "Aakaashamlo bhayankaramaina yuddham... chivariki Raavanudu Jataayuvu rekkanu narikeshaadu.", 1, [
    S("Ravana raising a curved sword against Jatayu in mid-air", "the instant before the blow, lightning behind",
      "flash of the blade, the bird's wing spread wide, clouds torn", "medium shot, 35 mm lens",
      P=RAVANA + "; " + JATAYU, avoid="blood, gore", motion="zoom_out", label="JATAYU"),
])
CUR.update(S=("a bare grey granite hilltop shaped like a tortoise back in ancient Andhra, dry scrub around it"),
           W=DUSK, L=GOLD)
B("గాయపడిన ఆ పక్షి... సరిగ్గా ఈ కొండ మీదే కూలిపోయిందని కథ.",
  "Gaayapadina aa pakshi... sarigga ee konda meede koolipoyindani katha.", 1, [
    S("the wounded giant bird Jatayu falling and landing heavily on a bare granite hilltop", "dust rising as it lands",
      "torn feathers drifting, the bird's head lowered, the sky orange", "wide shot, 35 mm lens", P=JATAYU,
      avoid="blood, gore", motion="zoom_in", v=(
        "the huge bird glides down unsteadily from the sky, one wing hanging.",
        "it lands hard on the granite hilltop, dust bursting around it.",
        "its head sinks down onto the rock; feathers float down slowly.",
        "static wide shot, slight push in",
        "the bird lands with real weight; dust spreads and settles",
        "a heavy thud, wind, a sad flute")),
])
B("సీతను వెతుకుతూ వచ్చిన శ్రీరాముడు... ఆ పక్షిని చూసి చలించిపోయాడు.",
  "Seethanu vethukuthoo vachchina Sreeraamudu... aa pakshini choosi chalinchipoyaadu.", 1, [
    S("Rama kneeling beside the fallen bird Jatayu on the granite hill, his hand on its feathers",
      "deep compassion on Rama's face", "the bow laid on the rock, Lakshmana standing behind, the sunset sky",
      "medium shot, 50 mm lens", P=RAMA + "; " + JATAYU, motion="zoom_in"),
])
B("అప్పుడు రాముడు ప్రేమగా అన్నాడట... 'లే, పక్షీ!' అంటే లేవు, పక్షీ అని.",
  "Appudu Raamudu premagaa annaadata... 'Le, pakshee!' ante levu, pakshee ani.", 1, [
    S("close-up of Rama's face speaking gently to the bird, the bird's eye opening", "the words 'rise, bird'",
      "soft golden light on both faces, a feather in Rama's hand", "close two-shot, 85 mm lens",
      P=RAMA + "; " + JATAYU, motion="zoom_in", label="లే పక్షి!", v=(
        "Rama leans close to the bird and speaks softly.",
        "the bird's old eye slowly opens and looks at him.",
        "Rama strokes its head gently; a soft glow surrounds them.",
        "very slow push in",
        "small natural movements only: lips, eye, hand",
        "a soft voice, a flute, wind")),
])
B("ఆ 'లే పక్షి' అనే మాటే... కాలక్రమంలో లేపాక్షిగా మారిందని నమ్మకం.",
  "Aa 'le pakshi' ane maate... kaalakramamlo Lepakshigaa maarindani nammakam.", 1, [
    S("the same tortoise-shaped granite hill centuries later with the Lepakshi temple standing on it",
      "a time-jump image: the legend's hill and the real temple", "the grey stone hall, palmyra palms, a kite bird "
      "circling above", "wide shot, 35 mm lens", Sx=TEMPLE, W=CLEAR, L=GOLD, G=G_WARM, motion="zoom_out"),
])
B("ఇక్కడ రాతి మీద ఉన్న ఒక పెద్ద పాదముద్రను... సీతమ్మ పాదం అని భక్తులు చూపిస్తారు.",
  "Ikkada raathi meeda unna oka pedda paadamudranu... Seethamma paadam ani bhakthulu choopisthaaru.", 1, [
    S("a large footprint-shaped hollow in the granite rock of the temple, smeared with turmeric and kumkum",
      "a pilgrim's hand placing a marigold in it", "yellow turmeric, red kumkum, marigold petals, worn granite",
      "top-down close-up, 50 mm lens", P="a Telugu woman's hand with glass bangles", Sx=TEMPLE, W=CLEAR, L=SUN,
      G=G_WARM, motion="zoom_in"),
])
B("కానీ ఈ పేరు వెనుక ఇంకో కథ కూడా ఉంది... అది ఇంకా భయంకరమైనది.",
  "Kaani ee peru venuka inko katha kooda undi... adi inka bhayankaramainadi.", 1, [
    S("the dark corridor wall of the temple at night, an oil lamp, a shadow of a turbaned man on the wall",
      "an ominous moment", "the faint reddish marks on the stone, the long shadow", "medium shot, 35 mm lens",
      Sx=WALL, W=STILLAIR, L=LAMP, G=G_MYST, avoid=TEMPLE_AVOID + ", blood, gore", motion="pan_left"),
])

# ================================================================ 2 THE BUILDERS
CUR.update(P=NOBODY, S=COURT, W=CLEAR, L=SUN, G=G_ARCH)
B("ఆ కథ తెలియాలంటే... మనం ఐదు వందల ఏళ్లు వెనక్కి వెళ్లాలి.",
  "Aa katha theliyaalante... manam aidu vandala ellu venakki vellaali.", 2, [
    S("a dusty 16th-century Deccan road with a royal procession of elephants approaching a stone city gate",
      "the past coming alive", "decorated elephants, banners, horsemen, granite boulders around the gate",
      "wide shot, 35 mm lens", P="Vijayanagara soldiers in turbans and short dhotis with spears, mahouts",
      Sx="a Vijayanagara-era fortified stone gateway among boulder hills", motion="zoom_in"),
])
B("పదహారో శతాబ్దం... దక్షిణ భారతాన్ని విజయనగర సామ్రాజ్యం పాలిస్తోంది.",
  "Padahaaro shathaabdam... dakshina Bhaarathaanni Vijayanagara saamraajyam paalisthondi.", 2, [
    S("a grand Vijayanagara bazaar street full of life in the 16th century", "a busy morning of trade",
      "stone pavilions, horses, heaps of spices and cloth, temple towers in the distance, boulder hills",
      "high wide crane shot, 24 mm lens",
      P="16th-century Telugu and Kannada traders, women in silk sarees, soldiers in turbans",
      Sx="the capital of the Vijayanagara empire: granite pavilions, boulder hills, a wide market street",
      label="VIJAYANAGARA", v=(
        "the camera rises over a busy stone market street; people and horses move below.",
        "traders lift bales of cloth; a line of soldiers marches through the crowd.",
        "the view opens to show granite temples and boulder hills beyond.",
        "slow crane up and forward",
        "natural crowd movement, no one floats, cloth moves in the breeze",
        "crowd murmur, hooves, a temple bell")),
])
B("ఆ సామ్రాజ్యం శిల్పకళకు, చిత్రకళకు... పెట్టింది పేరు.",
  "Aa saamraajyam shilpakalaku, chithrakalaku... pettindi peru.", 2, [
    S("a 16th-century painter applying ochre pigment to a temple wall while a sculptor carves nearby",
      "art being made in the Vijayanagara age", "clay pigment bowls, a fine brush, a half-painted figure, stone dust",
      "medium shot, 50 mm lens", P=SCULPTORS + "; a painter in his 30s in a white dhoti with a cloth headband",
      Sx="a half-finished Vijayanagara temple hall", motion="pan_right"),
])
B("అప్పట్లో ఈ ప్రాంతం మొత్తం... విజయనగర రాజ్యంలో ఒక భాగం.",
  "Appatlo ee praantham mottham... Vijayanagara raajyamlo oka bhaagam.", 2, [
    S("a Vijayanagara horseman with a royal banner riding past granite boulder hills of Rayalaseema",
      "a messenger of the empire crossing the land", "a saffron banner, dust behind the horse, palmyra palms",
      "wide tracking shot, 35 mm lens", P="a Vijayanagara cavalryman in a turban and quilted tunic",
      Sx=ROAD, W=HAZE, motion="pan_right"),
])
B("అప్పుడు సింహాసనం మీద ఉన్న రాజు... అచ్యుత దేవ రాయలు.",
  "Appudu simhaasanam meeda unna raaju... Achyutha Deva Raayalu.", 2, [
    S("a Vijayanagara king on his throne in a pillared court, courtiers bowing", "a formal audience",
      "brass lamps, silk canopy, carved pillars, a fly-whisk bearer", "eye-level medium-wide shot, 35 mm lens",
      P=KING, motion="zoom_in"),
])
B("ఆయన దగ్గర విరుపణ్ణ, వీరణ్ణ అనే... ఇద్దరు అన్నదమ్ములు పనిచేసేవారు.",
  "Aayana daggara Virupanna, Veeranna ane... iddaru annadammulu panichesevaaru.", 2, [
    S("two brothers, Vijayanagara officials, standing side by side and bowing before the throne",
      "they wait for the king's word", "palm-leaf records in their hands, gold earrings, silk angavastrams",
      "medium shot, 50 mm lens",
      P=VIRUPANNA + "; his younger brother Veeranna in his 30s, clean-shaven, similar turban in blue and gold",
      motion="pan_right"),
])
B("విరుపణ్ణ ఈ ప్రాంతానికి అధికారి. రాజ ఖజానా లెక్కలు చూసే కోశాధికారి అని కూడా చెబుతారు.",
  "Virupanna ee praanthaaniki adhikaari. Raaja khajaanaa lekkalu choose koshaadhikaari ani kooda chebuthaaru.", 2, [
    S("Virupanna counting gold coins and checking palm-leaf accounts in a treasury room", "careful, serious work",
      "heaps of gold coins, brass scales, iron-bound wooden chests, oil lamp", "close-medium shot, 50 mm lens",
      P=VIRUPANNA, Sx="a 16th-century stone treasury room", L=LAMP, motion="zoom_in", v=(
        "Virupanna lets a stream of gold coins pour from his hand onto a heap.",
        "he places coins on a brass scale and reads a palm leaf.",
        "he looks up, thinking, the lamp light on his face.",
        "slow push in",
        "coins fall and bounce with real weight; the scale tips gently",
        "clinking coins, a quiet room")),
])
B("ఈ అన్నదమ్ములే... లేపాక్షి వీరభద్ర ఆలయాన్ని కట్టించారు.",
  "Ee annadammule... Lepakshi Veerabhadra aalayaanni kattinchaaru.", 2, [
    S("the two brothers on the granite hill looking at a palm-leaf temple plan spread on a rock",
      "the decision to build", "a palm-leaf drawing of a pillared hall, the bare hill, workmen waiting below",
      "medium-wide shot, 35 mm lens", P=VIRUPANNA + "; his brother Veeranna in a blue and gold turban",
      Sx="a bare grey granite hill shaped like a tortoise back, dry scrub land around", W=HAZE,
      avoid="modern paper, readable text", motion="zoom_in"),
])
B("అది దాదాపు పదిహేను వందల ముప్పైల కాలం. విజయనగర శైలిలో ఈ గుడి రూపుదిద్దుకుంది.",
  "Adi daadaapu padihenu vandala muppaila kaalam. Vijayanagara shaililo ee gudi roopudiddukundi.", 2,
  scene=CHECK("లేపాక్షి ఆలయం", [("1530ల నాటి నిర్మాణం", True, 1.0), ("విజయనగర శైలి", True, 3.5),
                               ("విరుపణ్ణ, వీరణ్ణ కట్టించారు", True, 5.5)]),
  visual="checklist: built in the 1530s, Vijayanagara style, by the brothers Virupanna and Veeranna")
CUR.update(S="a bare grey granite hill shaped like a tortoise back, dry scrub land around", W=HAZE, G=G_WARM)
B("వాళ్లు ఎంచుకున్నది... తాబేలు ఆకారంలో ఉన్న ఒక గ్రానైట్ కొండ.",
  "Vaallu enchukunnadi... thaabelu aakaaramlo unna oka granite konda.", 2, [
    S("aerial view of a low rounded granite hill whose outline looks like a tortoise shell", "dawn over the plain",
      "smooth grey rock domes, cracks like shell plates, red soil fields around", "top-down drone at 200 m, 24 mm lens",
      L=GOLD, avoid=TEMPLE_AVOID + ", buildings", v=(
        "the drone looks straight down at the rounded grey hill in early light.",
        "it rises and the shape of a tortoise shell becomes clear.",
        "the first sunlight slides across the rock domes.",
        "slow vertical rise",
        "only light and the camera move",
        "morning birds, wind")),
])
B("అందుకే ఆ కొండను కూర్మ శైలం అంటారు... అంటే తాబేలు కొండ.",
  "Anduke aa kondanu Koorma Shailam antaaru... ante thaabelu konda.", 2, [
    S("a carved stone tortoise relief on a granite slab at the foot of the hill", "a symbol of the hill's name",
      "weathered carving, lichen, a marigold placed on it", "close-up, 85 mm lens", L=SUN, label="కూర్మ శైలం",
      motion="zoom_in"),
])
B("ఎంతో మంది శిల్పులు ఉలి, సుత్తి పట్టుకుని... ఆ కొండరాతిని చెక్కడం మొదలుపెట్టారు.",
  "Entho mandi shilpulu uli, sutthi pattukuni... aa kondaraathini chekkadam modalupettaaru.", 2, [
    S("16th-century sculptors carving granite blocks and a half-finished pillar on the hill",
      "chips of stone flying under the chisels", "half-shaped pillars lying on wooden rollers, ropes, bamboo "
      "scaffolding, stone dust", "medium-wide shot, 35 mm lens", P=SCULPTORS, avoid=TEMPLE_AVOID + ", power tools",
      v=(
        "a sculptor raises his wooden mallet and strikes an iron chisel into the granite.",
        "stone chips fly; beside him two others carve a dancer on a half-finished pillar.",
        "dust drifts in the sunlight over the busy hill.",
        "slow pan right across the workers",
        "mallets strike with real force; chips and dust fall downward",
        "rhythmic chisel clinks, workers' voices")),
])
CUR.update(S=TEMPLE, W=CLEAR)
B("ఈ ఆలయం శివుడి ఉగ్ర రూపమైన... వీరభద్రుడికి అంకితం.",
  "Ee aalayam Shivudi ugra roopamaina... Veerabhadrudiki ankitham.", 2, [
    S("a fierce stone image of Veerabhadra in a dark sanctum, lit by oil lamps", "a powerful, awe-inspiring presence",
      "many arms holding weapons, a garland of skulls carved in stone, flowers and lamps at the feet",
      "low angle, 35 mm lens", Sx="the dark garbhagriha of the Lepakshi temple", W=STILLAIR, L=LAMP, G=G_MYST,
      avoid=TEMPLE_AVOID + ", gore, cartoon", motion="zoom_in"),
])
B("ఇక్కడ ఆయన ఆయుధాలు పట్టుకుని... కపాలమాలలు ధరించిన రూపంలో దర్శనమిస్తాడు.",
  "Ikkada aayana aayudhaalu pattukuni... kapaalamaalalu dharinchina roopamlo darshanamisthaadu.", 2, [
    S("a priest lifting a camphor flame in front of the fierce Veerabhadra image", "the arathi moment",
      "the flame reflecting on the dark stone, bells, flowers", "medium shot over the priest's shoulder, 50 mm lens",
      P="a Telugu temple priest in his 50s, bare-chested, white dhoti, sacred thread, vibhuti stripes",
      Sx="the dark garbhagriha of the Lepakshi temple", W=STILLAIR, L=LAMP, G=G_MYST,
      avoid=TEMPLE_AVOID + ", gore", motion="zoom_in"),
])

# ================================================================ 3 THE TEMPLE
CUR.update(P=NOBODY, S=HALL, W=STILLAIR, L=SHAFT, G=G_WARM)
B("సరే, ఇప్పుడు ఆ ఆలయం లోపలికి... మనం కూడా ఒకసారి అడుగుపెడదాం.",
  "Sare, ippudu aa aalayam lopaliki... manam kooda okasaari adugupedadaam.", 3, [
    S("the stone gateway of the Lepakshi temple compound, seen from inside the outer courtyard", "stepping through the gateway into the courtyard",
      "a worn granite threshold, a carved door frame, sunlit courtyard beyond", "eye-level walking shot, 24 mm lens",
      Sx=TEMPLE, W=CLEAR, L=SUN, v=(
        "the camera walks up worn granite steps toward the stone gateway.",
        "it passes through the carved door frame into the courtyard.",
        "the pillared hall appears ahead in sunlight.",
        "smooth steadicam walk forward",
        "steady natural movement, the stone does not change",
        "footsteps on stone, distant bells")),
])
B("ప్రధాన ఆలయానికి మూడు భాగాలు... ముఖ మండపం, అర్ధ మండపం, గర్భగుడి.",
  "Pradhaana aalayaaniki moodu bhaagaalu... mukha mandapam, ardha mandapam, garbhagudi.", 3, [
    S("a cut-away style view down the axis of the temple: open hall, narrower antechamber, dark sanctum",
      "the three spaces lined up", "pillars of the hall in front, a smaller doorway, a lamp glowing deep inside",
      "symmetrical one-point perspective, 24 mm lens", motion="zoom_in"),
])
B("ముందుగా వచ్చేది నాట్య మండపం. దీన్నే రంగ మండపం అని కూడా అంటారు.",
  "Mundugaa vachchedi naatya mandapam. Deenne ranga mandapam ani kooda antaaru.", 3, [
    S("a classical dancer performing in the pillared natya mandapa in the 16th century", "a dance offering to the god",
      "anklets, flowing silk, musicians with mridangam and veena seated by the pillars",
      "wide shot between two pillars, 35 mm lens",
      P="a young Telugu temple dancer in a red-and-gold silk costume with temple jewellery; musicians in dhotis",
      L=LAMP, motion="pan_left", v=(
        "the dancer spins, her silk skirt opening like a fan.",
        "she stops in a pose, hands in a mudra, anklets shaking.",
        "the musicians play on as lamp light flickers on the pillars.",
        "slow arc around the dancer",
        "natural dance movement, cloth follows the body",
        "mridangam, veena, anklet bells")),
])
B("అక్కడ దాదాపు డెబ్బై రాతి స్తంభాలు... వరుసలు వరుసలుగా నిలబడి ఉంటాయి.",
  "Akkada daadaapu debbai raathi sthambhaalu... varusalu varusalugaa nilabadi untaayi.", 3, [
    S("a forest of carved granite pillars in the natya mandapa", "quiet early morning",
      "pillar after pillar receding in rows, carved figures on every face, light between them",
      "slow lateral shot, 35 mm lens", label="70 స్తంభాలు", motion="pan_right", v=(
        "the camera slides sideways past the first row of pillars.",
        "row after row of carved pillars passes, light flickering between them.",
        "the camera stops on a view deep into the hall.",
        "slow lateral dolly right",
        "parallax only; the pillars are solid and do not change",
        "an echoing hall, soft wind")),
])
B("ప్రతి స్తంభం మీద... కళ్లు తిప్పుకోలేనంత అద్భుతమైన శిల్పాలు చెక్కి ఉన్నాయి.",
  "Prathi sthambham meeda... kallu thippukolenantha adbhuthamaina shilpaalu chekki unnaayi.", 3, [
    S("close-up of richly carved figures on a granite pillar of Lepakshi", "light grazing the carving",
      "dancers and divine figures in deep relief, worn edges, tiny details of jewellery in stone",
      "macro close-up, 100 mm lens", motion="zoom_in"),
])
B("ఇప్పుడు తల పైకెత్తి చూడండి... పైకప్పు మొత్తం రంగుల చిత్రాలే!",
  "Ippudu thala paiketthi choodandi... paikappu mottham rangula chithraale!", 3, [
    S("the painted ceiling of the Lepakshi hall seen looking straight up", "the murals revealed",
      "faded Vijayanagara murals in ochre, red, black and white: gods, sages and processions in long panels",
      "camera tilting up from the pillars to the ceiling, 20 mm lens", hero=False, v=(
        "the camera looks at the tops of the carved pillars.",
        "it tilts up slowly; the painted ceiling fills the frame.",
        "it settles on long panels of figures painted in ochre and red.",
        "slow tilt up",
        "only the camera moves; the paint stays fixed",
        "a soft choir-like drone")),
])
B("ఇవి విజయనగర కాలంలో మిగిలిన... అత్యుత్తమ కుడ్యచిత్రాలు అని చెబుతారు.",
  "Ivi Vijayanagara kaalamlo migilina... athyutthama kudyachithraalu ani chebuthaaru.", 3, [
    S("a close view of a faded 16th-century Vijayanagara mural on the temple ceiling",
      "a painted procession of figures with large eyes in profile", "natural pigments, cracked plaster, black outlines",
      "close-up, 50 mm lens", motion="pan_left"),
])
B("అనంతశయనుడు, దత్తాత్రేయుడు, చతుర్ముఖ బ్రహ్మ, నారదుడు, తుంబురుడు, రంభ...",
  "Ananthashayanudu, Dattaathreyudu, Chathurmukha Brahma, Naaradudu, Thumburudu, Rambha...", 3, [
    S("a mural of Vishnu reclining on the serpent Ananta painted in Vijayanagara style on a stone ceiling",
      "a sacred painted scene", "earthy red, ochre and black, decorative borders, faded white highlights",
      "close-up, 50 mm lens", motion="pan_right"),
])
B("ఈ చిత్రాలు నాట్య మండపంలో, కళ్యాణ మండపంలో... ఇప్పటికీ కనిపిస్తాయి.",
  "Ee chithraalu naatya mandapamlo, kalyaana mandapamlo... ippatikee kanipisthaayi.", 3, [
    S("a mural panel of musicians and sages painted on the hall ceiling", "a painted heavenly gathering",
      "figures with veena and tambura in profile, red background, black outlines", "close-up, 50 mm lens",
      motion="pan_left"),
])
B("ఐదు వందల ఏళ్లు గడిచినా... ఆ రంగులు ఇంకా కనిపిస్తూనే ఉన్నాయి.",
  "Aidu vandala ellu gadichinaa... aa rangulu inkaa kanipisthoone unnaayi.", 3, [
    S("a visitor shining a soft torch beam on the painted ceiling", "colours glowing under the light",
      "the torch beam, faded red and ochre figures, cracks", "low angle, 35 mm lens",
      P="a young Telugu man in a cotton shirt and trousers", L="dim hall, a soft warm torch beam", motion="zoom_in"),
])
B("అర్ధ మండపం దాటి ఇంకా లోపలికి వెళ్తే... గర్భగుడి.",
  "Ardha mandapam daati inkaa lopaliki velthe... garbhagudi.", 3, [
    S("a dark stone doorway into the sanctum with lamps glowing deep inside", "the threshold of the holy room",
      "carved door guardians, brass lamps, smoke of incense", "eye-level shot, 35 mm lens", L=LAMP, G=G_MYST,
      motion="zoom_in"),
])
B("అక్కడ వీరభద్ర స్వామి... ఉగ్ర రూపంలో భక్తులకు దర్శనమిస్తాడు.",
  "Akkada Veerabhadra Swaami... ugra roopamlo bhakthulaku darshanamisthaadu.", 3, [
    S("pilgrims with folded hands in front of the lamp-lit Veerabhadra sanctum", "a moment of devotion",
      "brass lamps, flower garlands, the fierce image in shadow, smoke", "over-the-shoulder shot, 50 mm lens",
      P=PILGRIMS, L=LAMP, G=G_MYST, avoid=TEMPLE_AVOID + ", gore", motion="zoom_in", v=(
        "pilgrims stand with folded hands; lamp flames flicker before the dark image.",
        "a priest waves a camphor flame in circles; faces glow.",
        "everyone bows as the bell rings.",
        "slow push in over the shoulders",
        "small natural movements; flames flicker",
        "a ringing bell, chanting")),
])
B("ఇంత అందమైన ఆలయం. కానీ ఈ మండపంలోనే... ఒక స్తంభం మాత్రం మిగతా వాటిలా లేదు.",
  "Intha andamaina aalayam. Kaani ee mandapamlone... oka sthambham maatram migathaa vaatilaa ledu.", 3, [
    S("the pillared hall with one pillar picked out by a beam of light, the others in shadow",
      "something is different", "the dark line of a gap at the foot of the lit pillar", "wide shot, 35 mm lens",
      G=G_MYST, motion="zoom_in"),
])

# ================================================================ 4 THE HANGING PILLAR
CUR.update(P=NOBODY, S=PILLAR, W=STILLAIR, L=SHAFT, G=G_MYST)
B("డెబ్బై స్తంభాల్లో ఒక్కటి మాత్రం... నేలను తాకకుండా వేలాడుతూ ఉంటుంది.",
  "Debbai sthambhaallo okkati maatram... nelanu thaakakundaa velaaduthoo untundi.", 4, [
    S("the hanging pillar of Lepakshi, full height, from floor to ceiling", "the mystery fully in view",
      "carved figures up its shaft, the dark gap at its foot, the painted ceiling above", "low wide shot, 24 mm lens",
      hero=True, v=(
        "the camera starts at the painted ceiling where the pillar meets the roof.",
        "it tilts down the carved shaft of the pillar.",
        "it stops at the base: a thin line of light shows under the pillar.",
        "slow tilt down from ceiling to floor",
        "the pillar is completely still; only the camera moves",
        "a deep rising drone")),
], reveal=True)
B("దాని అడుగుకి, నేలకి మధ్య... ఒక సన్నని ఖాళీ ఉంది.",
  "Daani aduguki, nelaki madhya... oka sannani khaalee undi.", 4, [
    S("macro view of the gap between the pillar's base and the stone floor", "light passing through the gap",
      "the worn floor, the carved base edge, a sliver of light", "macro lens at floor level", label="GAP",
      motion="zoom_in"),
])
B("ఆ ఖాళీలోంచి ఒక పేపర్ కాదు... ఒక బట్టే అటు నుంచి ఇటు వెళ్లిపోతుంది.",
  "Aa khaaleelonchi oka paper kaadu... oka batte atu nunchi itu vellipothundi.", 4, [
    S("a saffron cloth passing under the hanging pillar", "the cloth halfway through the gap",
      "saffron cotton, the carved base above it, light on the floor", "floor-level side shot, 50 mm lens",
      motion="pan_right", v=(
        "a saffron cloth enters the gap from the left.",
        "it slides smoothly under the pillar without catching.",
        "it comes out on the right and is lifted away.",
        "static floor-level shot",
        "the cloth moves freely, the pillar never moves",
        "rustle of cloth, a gasp")),
])
B("రోజూ ఎంతో మంది భక్తులు... ఇలా బట్టను దూర్చి చూస్తారు.",
  "Rojoo entho mandi bhakthulu... ilaa battanu doorchi choosthaaru.", 4, [
    S("a queue of pilgrims around the hanging pillar, one family kneeling to pass a cloth under it",
      "a busy temple morning", "children peering under the pillar, a grandmother smiling, cloths in hands",
      "wide shot, 35 mm lens", P=PILGRIMS, L=SUN, G=G_WARM, motion="zoom_out", v=(
        "a family kneels at the pillar while others wait around it.",
        "a boy passes a cloth under the pillar to his sister.",
        "they laugh in surprise; the grandmother folds her hands.",
        "static wide shot, slight drift",
        "natural crowd movement",
        "chatter, laughter, bells")),
])
B("చూసిన ప్రతి ఒక్కరి నోటా ఒకటే ప్రశ్న... ఇదెలా సాధ్యం?",
  "Choosina prathi okkari notaa okate prashna... idelaa saadhyam?", 4, [
    S("close-up of a young Telugu girl's amazed face looking at the pillar", "wide eyes, open mouth",
      "the pillar blurred behind her, the shaft of light", "close-up, 85 mm lens",
      P="a Telugu girl about 10 years old in a pavadai skirt and blouse, jasmine in her braid", motion="zoom_in"),
])
B("బరువైన రాతి స్తంభం. పైన రాతి పైకప్పు. కింద ఏ ఆధారమూ లేదు.",
  "Baruvaina raathi sthambham. Paina raathi paikappu. Kinda e aadhaaramoo ledu.", 4, [
    S("the hanging pillar seen from a low angle with the heavy stone ceiling slabs above it", "a sense of weight",
      "massive granite beams and slabs overhead, the pillar's top locked into the beam", "very low angle, 20 mm lens",
      motion="zoom_out"),
])
B("ఒక్క అంగుళం కదిలినా... పైన ఉన్న రాతి దూలాలు కదిలిపోవాలి కదా?",
  "Okka angulam kadilinaa... paina unna raathi doolaalu kadilipovaali kadaa?", 4, [
    S("the heavy granite beams above the hanging pillar, seen in raking light", "tension in the stone",
      "huge cut beams resting on capitals, painted plaster, cracks", "low angle, 35 mm lens", motion="pan_left"),
])
B("మరి ఆ స్తంభం ఎందుకు పడిపోవడం లేదు? ఆ పైకప్పు ఎందుకు కూలడం లేదు?",
  "Mari aa sthambham enduku padipovadam ledu? Aa paikappu enduku kooladam ledu?", 4, [
    S("the top of the hanging pillar where it meets the ceiling beam, cracks in old paint",
      "an uneasy question", "the joint between pillar and beam, painted figures around it", "close-up, 85 mm lens",
      motion="zoom_in", label="ఎందుకు?"),
])
CUR.update(P=ENGINEER, G=G_ARCH)
B("ఇక్కడే ఒక వింత కథ వినిపిస్తుంది... అది బ్రిటిష్ కాలం నాటిది.",
  "Ikkade oka vintha katha vinipisthundi... adi British kaalam naatidi.", 4, [
    S("an old sepia-toned scene: a horse carriage arriving at the Lepakshi temple hill in colonial times",
      "the arrival of strangers", "a carriage, a dusty road, the temple wall, villagers watching",
      "wide shot, 35 mm lens", Sx=TEMPLE, W=HAZE, L=SUN, motion="zoom_in"),
])
B("ఒక బ్రిటిష్ ఇంజనీర్... ఈ స్తంభం రహస్యం కనిపెట్టాలని అనుకున్నాడట.",
  "Oka British engineer... ee sthambham rahasyam kanipettaalani anukunnaadata.", 4, [
    S("a British colonial engineer crouching at the hanging pillar with a measuring tape and notebook",
      "studying the gap closely", "brass measuring instruments, a notebook, a lantern, assistants holding a rope",
      "medium shot, 50 mm lens", motion="pan_left", v=(
        "the engineer crouches and runs a measuring tape along the pillar's base.",
        "he writes in his notebook, frowning, and taps the pillar with his knuckle.",
        "he signals his assistants, who bring a crowbar and rope.",
        "slow push in",
        "natural movement; the pillar does not move yet",
        "a ticking clock, murmurs")),
])
B("ఆ ప్రయత్నంలో... స్తంభం తన చోటు నుంచి కొంచెం కదిలిపోయిందని చెబుతారు.",
  "Aa prayathnamlo... sthambham thana chotu nunchi konchem kadilipoyindani chebuthaaru.", 4, [
    S("assistants straining at a crowbar under the hanging pillar while the engineer watches", "the pillar shifts",
      "a crowbar, ropes, dust falling from the ceiling, shocked faces", "low wide shot, 35 mm lens",
      hero=True, v=(
        "two assistants push a crowbar under the pillar's base and heave.",
        "the pillar grinds and shifts slightly sideways; dust falls from the ceiling.",
        "everyone freezes and steps back, staring up at the roof.",
        "static low shot with a small jolt",
        "the pillar moves only a little, with real weight; dust falls downward",
        "a stone grinding sound, a gasp, silence")),
], reveal=True)
B("అందుకే ఇప్పుడది కొంచెం పక్కకు జరిగినట్టు కనిపిస్తుందని కథ.",
  "Anduke ippudadi konchem pakkaku jariginattu kanipisthundani katha.", 4, [
    S("the hanging pillar today seen straight on, slightly askew compared to its neighbours", "a subtle tilt",
      "the pillar's base a little out of line with the others", "symmetrical frontal shot, 50 mm lens",
      P=NOBODY, G=G_MYST, motion="zoom_in"),
])
B("కానీ గుర్తుంచుకోండి... దీనికి ఏ రాతపూర్వక ఆధారమూ దొరకలేదు. ఇది ఒక జానపద కథ మాత్రమే.",
  "Kaani gurthunchukondi... deeniki e raathapoorvaka aadhaaramoo dorakaledu. Idi oka jaanapada katha maatrame.", 4, [
    S("an empty colonial-era notebook lying open on the temple floor beside the pillar", "no record, only a story",
      "blank yellowed pages, a fountain pen, dust", "top-down close-up, 50 mm lens", P=NOBODY,
      avoid=TEMPLE_AVOID + ", readable text", motion="zoom_out"),
])
B("మరి నిజం ఏంటి? దీనిపై రకరకాల సిద్ధాంతాలు ఉన్నాయి.",
  "Mari nijam enti? Deenipai rakarakaala siddhaanthaalu unnaayi.", 4,
  scene=CHECK("ఎందుకు వేలాడుతోంది?", [("బ్రిటిష్ ఇంజనీర్ కథ: ఆధారం లేదు", False, 1.0),
                                       ("భూమి కదలికలతో జరిగిందా?", True, 3.0),
                                       ("కట్టేటప్పుడే ఇలా చేశారా?", True, 4.5)]),
  visual="checklist: theories about the hanging pillar")
CUR.update(P=NOBODY, G=G_MYST)
B("కొందరు... భూమి కదలికల వల్ల ఆ స్తంభం జరిగి ఉండొచ్చు అంటారు.",
  "Kondaru... bhoomi kadalikala valla aa sthambham jarigi undochchu antaaru.", 4, [
    S("the temple hall with fine dust trembling on the floor near the hanging pillar", "a faint tremor imagined",
      "dust dancing on the stone, a thin crack line in the floor", "floor-level close-up, 35 mm lens",
      motion="zoom_in"),
])
B("మరికొందరు... కట్టేటప్పుడే అలా ఉండేలా చేశారని అంటారు.",
  "Marikondaru... kattetappude alaa undelaa chesaarani antaaru.", 4, [
    S("16th-century sculptors lowering a carved pillar into place with ropes and a wooden frame",
      "the pillar hanging from the beam during construction", "ropes, wooden pulley, bamboo frame, men guiding it",
      "medium-wide shot, 35 mm lens", P=SCULPTORS, Sx=HALL, L=SUN, G=G_WARM,
      avoid=TEMPLE_AVOID + ", cranes, steel", motion="pan_right"),
])
B("ఏది నిజమైనా... ఈ రోజు వరకు దీనికి ఖచ్చితమైన సమాధానం లేదు.",
  "Edi nijamainaa... ee roju varaku deeniki khachchithamaina samaadhaanam ledu.", 4, [
    S("the hanging pillar alone at night in the empty hall, a single lamp on the floor", "the mystery unsolved",
      "the lamp's glow under the gap, deep shadows", "wide shot, 35 mm lens", L=NIGHT, motion="zoom_out"),
])
B("ఎన్ని వందల ఏళ్లు గడిచినా... ఆ స్తంభం ఇప్పటికీ అలాగే వేలాడుతూనే ఉంది.",
  "Enni vandala ellu gadichinaa... aa sthambham ippatikee alaage velaaduthoone undi.", 4, [
    S("time-lapse style image of light moving across the hanging pillar from morning to evening",
      "centuries passing over the same pillar", "shadows of the pillars sweeping across the floor, the gap glowing",
      "static wide shot, 35 mm lens", motion="zoom_in"),
])
B("కానీ లేపాక్షిలో ఇంకా పెద్ద అద్భుతం ఉంది... ఒకే రాతితో చెక్కిన భారీ నంది!",
  "Kaani Lepakshilo inkaa pedda adbhutham undi... oke raathitho chekkina bhaaree Nandi!", 4, [
    S("the silhouette of a giant stone bull against a dawn sky", "a teaser of the next wonder",
      "only the outline of the hump and horns, the sky glowing behind", "low wide shot, 35 mm lens", Sx=NANDI,
      W=CLEAR, L=GOLD, motion="zoom_in"),
])

# ================================================================ 5 THE MONOLITHS
CUR.update(P=NOBODY, S=NANDI, W=CLEAR, L=GOLD, G=G_WARM)
B("గుడికి కొంత దూరంలో, రోడ్డు పక్కనే... ఒక భారీ నంది కూర్చుని ఉంటుంది.",
  "Gudiki kontha dooramlo, roddu pakkane... oka bhaaree Nandi koorchuni untundi.", 5, [
    S("the giant monolithic Nandi of Lepakshi at sunrise", "the bull revealed in full",
      "smooth grey granite, a lawn around it, the temple hill in the distance, a few people tiny beside it",
      "drone pull back from 5 m to 60 m, 24 mm lens", P="a few Telugu visitors, tiny beside the bull", hero=True,
      v=(
        "the camera starts close on the bull's carved face and horns.",
        "it pulls back and up, revealing the huge seated body.",
        "tiny people beside it show the scale; the temple hill appears behind.",
        "smooth drone pull back and rise",
        "the statue is solid stone; only people and light move",
        "a deep bell, rising music")),
])
B("దాని ఎత్తు దాదాపు పదిహేను అడుగులు... పొడవు ఇరవై ఏడు అడుగులు!",
  "Daani etthu daadaapu padihenu adugulu... podavu iravai edu adugulu!", 5, [
    S("the Lepakshi Nandi from the side, its full length", "showing its size", "the long body, the hump, "
      "the folded legs, a man standing by its knee", "side-on wide shot, 35 mm lens",
      P="one Telugu man in a white shirt and dhoti for scale", L=SUN, label="15 x 27 FT", motion="pan_right"),
])
B("అంటే మామూలు మనిషి కంటే... దాదాపు మూడు రెట్లు ఎత్తు ఉంటుంది!",
  "Ante maamoolu manishi kante... daadaapu moodu retlu etthu untundi!", 5, [
    S("a boy looking up at the towering head of the stone Nandi", "the boy gazing up in awe", "the boy small at the bottom, the bull's "
      "head and horns high above", "very low angle, 24 mm lens",
      P="a Telugu boy about 8 years old in shorts and a T-shirt", L=SUN, motion="zoom_out"),
])
B("ఇంత పెద్ద నందిని... ఒకే ఒక్క రాయి నుంచి చెక్కారు!",
  "Intha pedda Nandini... oke okka raayi nunchi chekkaaru!", 5, [
    S("16th-century sculptors carving a giant bull out of a single granite boulder", "the shape half emerged",
      "the head finished, the back still rough boulder, chips everywhere, scaffolds", "wide shot, 35 mm lens",
      P=SCULPTORS, L=SUN, avoid=TEMPLE_AVOID + ", power tools", v=(
        "sculptors on bamboo scaffolds chisel the rough back of a huge boulder.",
        "chips fall; the curve of the bull's hump appears under their tools.",
        "the camera shows the finished head beside the rough stone.",
        "slow pan left along the boulder",
        "chisels strike with weight; chips fall down",
        "many chisels ringing, voices")),
])
B("భారతదేశంలోని అతి పెద్ద ఏకశిలా నందుల్లో... ఇది ఒకటి.",
  "Bhaarathadeshamloni athi pedda ekashilaa Nandullo... idi okati.", 5, [
    S("the Nandi garlanded with marigolds in morning light", "a proud monument", "marigold garlands on the neck, "
      "kumkum on the forehead, pigeons on the hump", "medium shot, 50 mm lens", L=SUN, motion="zoom_in"),
])
B("అంత పెద్ద బండరాయిని ఎక్కడా విరగకుండా చెక్కడం... ఎంత కష్టమో ఆలోచించండి.",
  "Antha pedda bandaraayini ekkadaa viragakundaa chekkadam... entha kashtamo aalochinchandi.", 5, [
    S("a sculptor's hands holding an iron chisel against the curve of the giant stone bull's hump", "careful precision",
      "rough and smooth granite side by side, stone dust on his fingers", "macro close-up, 100 mm lens",
      P="the hands and forearms of a 16th-century Telugu stonemason", L=SUN, motion="zoom_in"),
])
B("ఇంకో విషయం గమనించారా? ఆ నంది చూపు ఎటువైపు ఉందో?",
  "Inko vishayam gamaninchaaraa? Aa Nandi choopu etuvaipu undo?", 5, [
    S("close-up of the stone Nandi's eye and face, looking into the distance", "a curious detail",
      "the carved eye, the smooth granite, light catching the brow", "extreme close-up, 100 mm lens", L=GOLD,
      motion="zoom_in"),
])
B("ఆ చూపు... కొండ మీద ఉన్న ఒక భారీ నాగలింగం వైపే ఉంటుంది.",
  "Aa choopu... konda meeda unna oka bhaaree Naagalingam vaipe untundi.", 5, [
    S("view from behind the Nandi's head toward the temple hill", "following the bull's gaze",
      "the horns in the foreground, the hill and the temple wall far ahead", "over-the-shoulder shot, 35 mm lens",
      L=SUN, motion="zoom_in"),
])
CUR.update(S=NAGA, L=SUN)
B("ఒక పెద్ద శివలింగం. దాని మీద... ఏడు పడగల నాగుపాము.",
  "Oka pedda Shivalingam. Daani meeda... edu padagala naaguppaamu.", 5, [
    S("the Naga Linga of Lepakshi: seven cobra hoods spread over a black Shivalinga", "the shrine revealed",
      "the seven hoods fanned like an umbrella, flowers on the linga, vibhuti stripes", "low frontal shot, 35 mm lens",
      label="7 పడగలు", hero=True, v=(
        "the camera rises from the base of the linga, covered in flowers.",
        "it climbs past the coils of the stone serpent.",
        "the seven carved hoods spread wide above, sunlight on them.",
        "slow crane up",
        "the stone never moves; flowers and light move slightly",
        "a conch, a deep drone")),
])
B("ఆ పాము శరీరం మూడు చుట్లుగా చుట్టుకుని... పడగలను గొడుగులా విప్పింది.",
  "Aa paamu shareeram moodu chuttlugaa chuttukuni... padagalanu godugulaa vippindi.", 5, [
    S("close-up of the three coils of the stone serpent around the linga", "texture and form",
      "carved scales, the coils stacked, a garland across them", "close-up orbit, 50 mm lens", motion="pan_left", v=(
        "the camera circles slowly around the stone coils.",
        "light slides across the carved scales.",
        "it rises to the hoods above.",
        "slow orbit left and up",
        "the stone is solid; only light and camera move",
        "temple bells")),
])
B("ఇది కూడా ఎక్కడా అతుకులు లేకుండా... ఒకే రాతితో చెక్కిన శిల్పమే.",
  "Idi kooda ekkadaa athukulu lekundaa... oke raathitho chekkina shilpame.", 5, [
    S("the Naga Linga and the granite rock it grows out of, seen from the side", "the whole sculpture shown as one single stone",
      "no joints anywhere, the serpent's body flowing into the rock", "side wide shot, 35 mm lens", motion="zoom_out"),
])
B("దీని వెనుక ఒక సరదా కథ ఉంది. ఒకరోజు శిల్పులు భోజనం కోసం ఎదురుచూస్తున్నారట.",
  "Deeni venuka oka saradaa katha undi. Okaroju shilpulu bhojanam kosam eduruchoosthunnaarata.", 5, [
    S("16th-century sculptors resting on the hill while their mother cooks on a wood fire nearby", "a lunch break",
      "a clay pot on a three-stone hearth, smoke, leaf plates, chisels laid down",
      "medium-wide shot, 35 mm lens",
      P=SCULPTORS + "; their mother, a Telugu woman in her 50s in a simple cotton saree", Sx="a granite hilltop in "
      "16th-century Andhra beside a big rock", avoid=TEMPLE_AVOID + ", steel vessels", v=(
        "the mother stirs a clay pot over the fire; smoke rises.",
        "the sculptors glance at the pot, then at a big rock, and pick up their chisels.",
        "they start carving the rock quickly, smiling.",
        "slow push in",
        "smoke rises upward, natural movement",
        "crackling fire, chisels, laughter")),
])
B("వాళ్ల అమ్మ వంట పూర్తి చేసేలోపే... ఈ నాగుపామును చెక్కేశారని కథ!",
  "Vaalla amma vanta poorthi cheselope... ee naaguppaamunu chekkeshaarani katha!", 5, [
    S("the mother turning from the cooking fire, surprised to see a giant carved cobra on the rock", "the surprise",
      "the finished seven hoods, the sons grinning with chisels, the steaming pot", "wide shot, 35 mm lens",
      P=SCULPTORS + "; their mother in a cotton saree", motion="zoom_out"),
])
B("ఒక్క భోజనం సమయంలో ఏడు పడగల పాము? నిజమో కాదో తెలియదు... కానీ ఆ నైపుణ్యం మాత్రం నిజం.",
  "Okka bhojanam samayamlo edu padagala paamu? Nijamo kaado theliyadu... kaani aa naipunyam maatram nijam.", 5, [
    S("the carved hoods of the Naga Linga in golden light, macro detail", "craft that speaks for itself",
      "fine scale patterns, the curve of each hood", "macro, 100 mm lens", L=GOLD, motion="pan_right"),
])
B("కానీ ఈ అందమైన ఆలయం వెనుక... ఒక రక్తపు కథ దాగి ఉంది.",
  "Kaani ee andamaina aalayam venuka... oka rakthapu katha daagi undi.", 5, [
    S("the temple wall at dusk, a red sky, a single crow on the wall", "a sinister turn", "dark stones, red light",
      "wide shot, 35 mm lens", Sx=TEMPLE, W=DUSK, L=DRAMA, G=G_MYST, motion="zoom_in"),
])

# ================================================================ 6 THE EYES, THE UNFINISHED HALL, THE ANSWER
CUR.update(P=VIRUPANNA, S=COURT, W=STILLAIR, L=LAMP, G=G_ARCH)
B("గుర్తుందా? ఈ ఊరి పేరుకు ఇంకో కథ ఉందని చెప్పాను.",
  "Gurthundaa? Ee oori peruku inko katha undani cheppaanu.", 6, [
    S("the village elder under the banyan tree, now serious, looking at the camera", "the darker story begins",
      "evening light, children leaning in", "close-up, 85 mm lens",
      P="a Telugu village elder in his 70s with a white moustache, white dhoti and shirt",
      Sx="Lepakshi village square under a banyan tree", L=DUSK, G=G_MYST, motion="zoom_in"),
])
B("విరుపణ్ణ రాజ ఖజానా డబ్బుతో... ఈ ఆలయం కట్టిస్తున్నాడని కథ.",
  "Virupanna raaja khajaanaa dabbutho... ee aalayam kattisthunnaadani katha.", 6, [
    S("Virupanna paying gold coins to sculptors from a chest on the temple hill", "money flowing into the temple",
      "an open chest of gold, palm-leaf accounts, sculptors bowing", "medium shot, 50 mm lens",
      P=VIRUPANNA + "; " + SCULPTORS, Sx="the temple hill under construction, half-built pillars", L=SUN,
      motion="pan_right"),
])
B("కానీ రాజుకు ఒక ఫిర్యాదు వెళ్లింది... ఖజానా డబ్బు దుర్వినియోగం అవుతోందని.",
  "Kaani raajuku oka firyaadu vellindi... khajaanaa dabbu durviniyogam avuthondani.", 6, [
    S("a courtier whispering into the king's ear in the royal court, the king frowning", "a dangerous accusation",
      "the king's hand tightening on the throne, lamps flickering", "medium close-up, 50 mm lens", P=KING, v=(
        "a courtier leans in and whispers into the king's ear.",
        "the king's face hardens; his hand grips the arm of the throne.",
        "he stares ahead in anger as lamps flicker.",
        "slow push in on the king",
        "small natural movements",
        "a whisper, a low drum")),
])
B("కోపంతో రాజు శిక్ష వేశాడట... విరుపణ్ణ కళ్లు తీసేయాలని.",
  "Kopamtho raaju shiksha veshaadata... Virupanna kallu theeseyaalani.", 6, [
    S("the king pointing in anger from his throne while soldiers seize Virupanna by the arms", "the sentence",
      "soldiers' spears, the king's raised hand, Virupanna calm", "wide shot, 35 mm lens",
      P=KING + "; " + VIRUPANNA + "; soldiers in turbans with spears", avoid=TEMPLE_AVOID + ", blood, gore",
      motion="zoom_in", v=(
        "the king rises and points sharply.",
        "two soldiers step forward and grip Virupanna's arms.",
        "Virupanna lowers his head calmly; the court is silent.",
        "static wide, slight push in",
        "natural movement, no violence shown",
        "a drum hit, silence")),
])
CUR.update(S=WALL, G=G_MYST)
B("రాజాజ్ఞ అమలు కాకముందే... విరుపణ్ణ తన కళ్లను తానే తీసి గోడకేసి కొట్టాడని కథ.",
  "Raajaagnya amalu kaakamunde... Virupanna thana kallanu thaane theesi godakesi kottaadani katha.", 6, [
    S("the silhouette of Virupanna standing before the temple wall with his face hidden in his hands",
      "the legend's terrible moment, shown only as a shadow", "his shadow huge on the wall, a single lamp, no blood "
      "visible", "wide shot from behind, 35 mm lens", avoid=TEMPLE_AVOID + ", blood, gore, eyes, wounds",
      motion="zoom_in"),
], reveal=True)
B("ఇప్పటికీ ఒక గోడ మీద ఉన్న ఎర్రటి మరకలను... ఆ కళ్ల మరకలు అని స్థానికులు చూపిస్తారు.",
  "Ippatikee oka goda meeda unna errati marakalanu... aa kalla marakalu ani sthaanikulu choopisthaaru.", 6, [
    S("a local guide pointing at two faint reddish marks on an old temple wall, visitors listening",
      "the legend shown to visitors today", "the faint marks, the guide's finger, sunlight in the corridor",
      "medium shot, 50 mm lens",
      P="a Telugu temple guide in his 60s in a white shirt and dhoti; Telugu visitors listening", L=SHAFT,
      avoid=TEMPLE_AVOID + ", blood, gore", v=(
        "the guide walks along the corridor and stops at the wall.",
        "he points to two faint reddish marks; the visitors lean closer.",
        "a woman covers her mouth; the light falls on the marks.",
        "slow push in toward the wall",
        "natural movement; the stains do not change",
        "a quiet voice, echo")),
])
B("లేపాక్షి అంటే 'గుడ్డి కన్ను' అనే అర్థం కూడా వస్తుందని... కొందరు అంటారు.",
  "Lepakshi ante 'guddi kannu' ane ardham kooda vasthundani... kondaru antaaru.", 6, [
    S("an extreme close-up of the faint reddish marks on the granite, lamp light", "the second meaning of the name",
      "the stone grain, two dark-red blotches, soot", "macro, 100 mm lens", L=LAMP,
      avoid=TEMPLE_AVOID + ", blood, gore, eyes", label="లేపాక్షి", motion="zoom_in"),
])
B("మరి ఇది నిజంగా జరిగిందా? చరిత్రలో దీనికి ఆధారం లేదు. ఇదీ ఒక జానపద కథే.",
  "Mari idi nijamgaa jarigindaa? Charithralo deeniki aadhaaram ledu. Idee oka jaanapada kathe.", 6, [
    S("a bundle of old palm-leaf records lying closed under a lamp", "history silent", "dusty palm leaves, string, "
      "a brass lamp", "close-up, 85 mm lens", P=NOBODY, Sx="a dim stone archive room", avoid="readable text",
      motion="zoom_out"),
])
CUR.update(P=NOBODY, S=KALYANA, W=CLEAR, L=GOLD, G=G_WARM)
B("కానీ ఒక విషయం మాత్రం నిజం... ఆలయంలో ఒక భాగం ఇప్పటికీ పూర్తి కాలేదు.",
  "Kaani oka vishayam maatram nijam... aalayamlo oka bhaagam ippatikee poorthi kaaledu.", 6, [
    S("the edge of the unfinished hall seen from a distance, pillars standing against the sky", "an incomplete dream",
      "rows of pillars with nothing on top, the temple behind", "wide shot, 35 mm lens", motion="zoom_in"),
])
B("దాని పేరే కళ్యాణ మండపం... తెలుగులో చెప్పాలంటే పెళ్లి మండపం.",
  "Daani pere kalyaana mandapam... Telugulo cheppaalante pelli mandapam.", 6, [
    S("the Kalyana mandapa pillars with carved figures, seen at eye level", "the wedding hall",
      "finely carved pillar faces, mango-leaf garland, a lamp on the platform", "medium shot, 50 mm lens",
      motion="pan_left"),
])
B("ఎత్తైన, అందంగా చెక్కిన స్తంభాలు నిలబెట్టారు... కానీ పైకప్పు మాత్రం ఎప్పుడూ వేయలేదు.",
  "Etthaina, andamgaa chekkina sthambhaalu nilabettaaru... kaani paikappu maatram eppudoo veyaledu.", 6, [
    S("the roofless Kalyana mandapa of Lepakshi from above at sunset", "pillars open to the sky",
      "long shadows of the pillars, the open sky where a roof should be", "drone descending through the open "
      "roof space, 24 mm lens", hero=True, v=(
        "the drone hovers high above the roofless hall.",
        "it descends slowly between the tall pillars where the roof should be.",
        "it stops among the pillars, the open sky above.",
        "slow descent",
        "only the camera and light move",
        "wind, a lone flute")),
])
B("ఐదు వందల ఏళ్లుగా ఆ స్తంభాల పైన... కేవలం ఆకాశమే కప్పు.",
  "Aidu vandala ellugaa aa sthambhaala paina... kevalam aakaashame kappu.", 6, [
    S("looking straight up between the pillars of the unfinished hall at a starry sky", "night over the ruins",
      "pillar tops framing the stars, the Milky Way", "upward shot, 14 mm lens", W="clear night", L="starlight",
      G="deep blue night", motion="zoom_out"),
])
B("ఎందుకు ఆగిపోయింది? విరుపణ్ణ శిక్ష వల్లనా? ఎవరికీ ఖచ్చితంగా తెలియదు.",
  "Enduku aagipoyindi? Virupanna shiksha vallanaa? Evarikee khachchithamgaa theliyadu.", 6, [
    S("a half-finished pillar lying abandoned in the grass near the hall", "work stopped forever",
      "chisel marks, cracks, grass growing around it", "close-medium shot, 35 mm lens", L=SUN, motion="pan_right"),
])
B("ఐదు వందల ఏళ్ల తర్వాత, ఈ రోజు... ఆ అద్భుతాన్ని ప్రపంచం మొత్తం గుర్తిస్తోంది.",
  "Aidu vandala ella tharvaatha, ee roju... aa adbhuthaanni prapancham mottham gurthisthondi.", 6, [
    S("visitors from across India walking through the Lepakshi hall, looking up at the ceiling", "admiration",
      "families, students with notebooks, the painted ceiling", "wide shot, 35 mm lens", P=PILGRIMS, Sx=HALL,
      L=SHAFT, motion="zoom_out"),
])
B("రెండు వేల ఇరవై రెండులో యునెస్కో... వీరభద్ర ఆలయాన్ని, ఏకశిలా నందిని తన టెంటేటివ్ లిస్ట్‌లో చేర్చింది.",
  "Rendu vela iravai rendulo UNESCO... Veerabhadra aalayaanni, ekashilaa Nandini thana tentative list lo cherchindi.",
  6, scene=CHECK("యునెస్కో టెంటేటివ్ లిస్ట్, 2022", [("వీరభద్ర ఆలయం", True, 2.0), ("ఏకశిలా నంది", True, 4.0)]),
  visual="checklist: UNESCO tentative list 2022, temple and Nandi")
CUR.update(S=PILLAR, W=STILLAIR, L=SHAFT, G=G_MYST)
B("ప్రపంచ వారసత్వ జాబితాలోకి వెళ్లడానికి... ఇది మొదటి అడుగు.",
  "Prapancha vaarasathva jaabithaaloki velladaaniki... idi modati adugu.", 6, [
    S("the Lepakshi Nandi and the temple hill at golden hour with families visiting", "a proud heritage moment",
      "children running on the lawn, a tricolour on a far pole, the temple on the hill", "wide shot, 35 mm lens",
      P=PILGRIMS, Sx=NANDI, W=CLEAR, L=GOLD, G=G_WARM, motion="zoom_out"),
])
B("ఇక మన మొదటి ప్రశ్నకు వద్దాం... ఆ స్తంభం గాల్లో ఎలా వేలాడుతోంది?",
  "Ika mana modati prashnaku vaddaam... aa sthambham gaallo ela velaaduthondi?", 6, [
    S("the hanging pillar again, the cloth lying under it", "back to the first question",
      "the gap, the cloth, the beam of light", "low wide shot, 24 mm lens", motion="zoom_in"),
])
B("పైకప్పు బరువు ఆ ఒక్క స్తంభం మీద లేదు... మిగతా స్తంభాలే ఆ బరువును మోస్తున్నాయి.",
  "Paikappu baruvu aa okka sthambham meeda ledu... migathaa sthambhaale aa baruvunu mosthunnaayi.", 6, [
    S("wide view of the hall showing many pillars holding the stone beams, the hanging pillar among them",
      "the answer seen in the structure", "beams resting on the standing pillars, the one pillar's gap at the floor",
      "high wide shot, 20 mm lens", motion="zoom_out", v=(
        "the camera rises above the floor of the hall.",
        "it shows rows of pillars carrying the heavy stone beams.",
        "it settles on the one hanging pillar among them, its gap glowing.",
        "slow crane up and back",
        "nothing moves except the camera",
        "a soft resolving chord")),
], reveal=True)
B("కానీ అది అలా ఎందుకు ఉంది? శిల్పుల తెలివా, భూమి కదలికా, లేక ఆ ఇంజనీర్ కథా?",
  "Kaani adi alaa enduku undi? Shilpula thelivaa, bhoomi kadalikaa, leka aa engineer kathaa?", 6, [
    S("three faint ghostly figures around the pillar: a 16th-century sculptor, a colonial engineer, an old priest",
      "three possible answers", "each figure translucent, the pillar solid in the centre", "wide shot, 35 mm lens",
      P=SCULPTORS + "; " + ENGINEER, motion="zoom_in"),
])
B("ఆ సమాధానం... ఐదు వందల ఏళ్లుగా ఆ రాతిలోనే దాగి ఉంది.",
  "Aa samaadhaanam... aidu vandala ellugaa aa raathilone daagi undi.", 6, [
    S("Lepakshi temple on its hill at sunrise, the Nandi in the foreground far below", "the timeless final image",
      "golden light on the granite, birds, palmyra palms", "drone rising from 10 m to 150 m, 24 mm lens",
      Sx=TEMPLE, W=CLEAR, L=GOLD, G=G_WARM, hero=True, v=(
        "sunrise light hits the top of the granite hill and the temple.",
        "the drone rises; the Nandi appears in the foreground below.",
        "the whole landscape glows as birds fly across.",
        "smooth drone rise and pull back",
        "the light moves naturally, nothing changes shape",
        "a conch, temple bells, rising music")),
])
B("మీరేమంటారు? అది శిల్పుల అద్భుతమా, లేక ఏదైనా దైవ రహస్యమా? కామెంట్‌లో చెప్పండి.",
  "Meeremantaaru? Adi shilpula adbhuthamaa, leka edainaa daiva rahasyamaa? Comment lo cheppandi.", 6, [
    S("an elderly sadhu sitting quietly beside the hanging pillar, eyes closed", "a calm moment of thought",
      "a rudraksha mala in his hands, the beam of light", "wide shot, 35 mm lens",
      P="an elderly Telugu sadhu in saffron with a white beard and rudraksha mala", G=G_WARM, motion="zoom_out"),
])
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham daachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("Lepakshi temple at night under the Milky Way, oil lamps glowing in the hall", "a closing image",
      "stars above the hill, lamp glow between the pillars", "static wide shot, 20 mm lens", Sx=TEMPLE,
      W="clear night", L="starlight and warm lamp glow", G="deep blue night with warm lights", motion="zoom_out"),
])

board = {
    "topic": "Lepakshi Veerabhadra Temple: the hanging pillar",
    "angle": "the pillar that doesn't touch the floor, with the Jatayu and Virupanna legends, the Nandi and Naga Linga",
    "title": "ఈ స్తంభం గాల్లో ఎలా వేలాడుతోంది?! | Lepakshi's Hanging Pillar Mystery",
    "thumbnail_text": "గాల్లో స్తంభం?!",
    "thumbnail_visual": "a carved granite temple pillar hanging from a stone ceiling with a glowing gap under its base "
                        "and a cloth passing beneath it, a faint shadow of a fierce many-armed figure on the wall "
                        "behind, a red circle on the gap, eerie golden light, mysterious and suspicious mood",
    "thumbnail_variants": [
        {"text": "70లో ఒక్కటి నేలను తాకదు!",
         "visual": "rows of carved temple pillars, one of them lifted a finger's width off the floor with light under "
                   "it, a red arrow pointing at the gap, moody shaft of light"},
        {"text": "గోడపై కళ్ల మరకలు?",
         "visual": "a dark temple wall with two faint reddish marks lit by an oil lamp, the silhouette of a turbaned "
                   "man in shadow, eerie and suspicious"},
    ],
    "description": [
        "ఆంధ్రప్రదేశ్ శ్రీ సత్యసాయి జిల్లాలోని లేపాక్షి వీరభద్ర ఆలయంలో ఒక రాతి స్తంభం నేలను తాకకుండా వేలాడుతోంది. "
        "విజయనగర కాలంలో విరుపణ్ణ, వీరణ్ణ అన్నదమ్ములు కట్టించిన ఈ ఆలయం రహస్యాలు ఈ వీడియోలో చూడండి.",
        "జటాయువు 'లే పక్షి' కథ, ఏకశిలా నంది, ఏడు పడగల నాగలింగం, విరుపణ్ణ కళ్ల కథ, పూర్తి కాని కళ్యాణ మండపం, "
        "యునెస్కో టెంటేటివ్ లిస్ట్ వరకు పూర్తి కథ తెలుసుకోండి.",
        "The Veerabhadra Temple at Lepakshi, Andhra Pradesh, was built in the 1530s in the Vijayanagara style by the "
        "brothers Virupanna and Veeranna under King Achyuta Deva Raya. One of about 70 pillars in its hall hangs "
        "without touching the floor. We explore the hanging pillar, the Jatayu legend behind the name, the monolithic "
        "Nandi, the seven-hooded Naga Linga, the ceiling murals, the unfinished Kalyana mandapa and its 2022 UNESCO "
        "tentative listing. Legends are told as legends.",
    ],
    "tags": ["Lepakshi", "Lepakshi temple", "hanging pillar", "Veerabhadra temple", "Lepakshi Nandi",
             "Andhra Pradesh temples", "Vijayanagara", "Telugu facts", "Telugu mystery", "temple mystery",
             "Jatayu", "Naga Linga", "Telugu documentary", "Indian temple architecture", "UNESCO tentative list"],
    "chapters": ["వేలాడే స్తంభం", "లేపాక్షి పేరు కథ", "ఇద్దరు అన్నదమ్ములు", "డెబ్బై స్తంభాల మండపం",
                 "స్తంభం రహస్యం", "ఏకశిలా అద్భుతాలు", "కళ్ల మరకలు, సమాధానం"],
    "sources": [
        {"title": "UNESCO Tentative List 6607: Sri Veerabhadra Temple and Monolithic Bull (Nandi), Lepakshi",
         "url": "https://whc.unesco.org/en/tentativelists/6607"},
        {"title": "Veerabhadra Temple, Lepakshi - Wikipedia",
         "url": "https://en.wikipedia.org/wiki/Veerabhadra_Temple,_Lepakshi"},
        {"title": "Lepakshi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lepakshi"},
        {"title": "Lepakshi Temple - Incredible India",
         "url": "https://www.incredibleindia.gov.in/en/andhra-pradesh/anantapur/lepakshi-temple"},
        {"title": "Lepakshi temple among India's nominations for UNESCO tag - Deccan Herald",
         "url": "https://www.deccanherald.com/india/lepakshi-temple-among-indias-nominations-for-unescos-world-"
                "heritage-tag-1095955.html"},
        {"title": "The Hanging Pillar of Veerabhadra Temple - The Tribune",
         "url": "https://www.tribuneindia.com/news/schools/the-hanging-pillar-of%C2%A0-veerabhadra-temple-114744"},
        {"title": "Lepakshi temple: where Jatayu lay wounded - Oneindia",
         "url": "https://www.oneindia.com/india/lepakshi-temple-where-jatayu-fell-and-was-risen-to-moksha-by-lord-"
                "rama-who-said-le-pakshi-3478305.html"},
    ],
    "music_mood": "temple",
    "characters": {},
    "clip_board": "lepakshi",
    "queue_order": ORDER,
    "beats": beats,
}
# ---------------------------------------------------------------- owner 2026-11-30: 20-25 clips per video, 6-8 hero
_all = [sh for b in beats for sh in b.get("shots", []) if sh.get("clip")]
_hero = [sh for sh in _all if sh.get("hero")][:8]
for sh in _all:
    if sh.get("hero") and sh not in _hero:
        del sh["hero"]
_rest = [sh for sh in _all if sh not in _hero]
_n = min(15, len(_rest))
_keep = {id(sh) for sh in _hero} | {id(_rest[round(i * (len(_rest) - 1) / (_n - 1))]) for i in range(_n)}
for sh in _all:
    if id(sh) not in _keep:
        del sh["clip"]          # stays a detailed AI still

# shorts: the Jatayu legend and the hanging-pillar engineer story, each 35-50 s
jat = next(i for i, b in enumerate(beats) if b["narration"].startswith("రావణుడు సీతమ్మను"))
eng = next(i for i, b in enumerate(beats) if b["narration"].startswith("బరువైన రాతి స్తంభం"))
board["shorts"] = [
    {"from": jat, "to": jat + 6, "title": "లే పక్షి! లేపాక్షి పేరు కథ | How Lepakshi got its name"},
    {"from": eng, "to": eng + 5, "title": "ఈ స్తంభం ఎందుకు పడదు? | The hanging pillar & the British engineer"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "lepakshi.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words (~{words / 1.56 / 60:.1f} min), {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero)")
