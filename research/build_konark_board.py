"""Builds boards/queue/konark.json: Konark Sun Temple, Odisha: the stone chariot, the sundial wheels, the magnet legend.

Queued script (owner 2026-11-30): the college GPU makes its clips in the weekly session; the evening Phase 0 releases
it as boards/<date>.json (it keeps "clip_board": "konark").
    python3.13 research/build_konark_board.py [queue_order]
    python3.13 research/audits/audit_konark.py      # proof table (2026-12-17)
    python3.13 research/audits/extend_konark.py     # +34 beats to 1,393 words for the Kiran voice (2026-12-18)
A rebuild must run all three in this order: the audit and the extension edit the built board in place.

Facts: Wikipedia, whc.unesco.org, the photo archives (Wikimedia, Met, AIC, Openverse) and OpenStreetMap were
unreachable from the writing session (2026-12-01), so every fact comes from web-search results (UNESCO WHC 246 via
search snippets, Wikipedia via search snippets, Britannica, World History Encyclopedia, Sahapedia, Odiapedia,
OrissaPOST, ThePrint, Drishti IAS, RBI, Daily Pioneer; listed in the board). Legends are told as legends: the magnet
(lodestone) story is said to have no historical record; Dharmapada has no known reference before the 19th century;
the Samba story is said by scholars to have moved here from a north-western sun temple; the sundial reading of the
wheels is told as "they say". Dates that sources disagree on are given as the commonly cited ones (tower largely
fallen by 1837, last part 1848; Kalapahad c. 1568 "it is said"). Map coordinates are the well-known town positions
(Nominatim blocked). No real photos were picked (archives blocked): every shot is a detailed AI still; the beat-level
`search` stays as the render-time fallback.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 3

# ---------------------------------------------------------------- shared look
TEMPLE = ("the Konark Sun Temple, Odisha: a colossal 13th-century Kalinga-style temple of dark weathered khondalite "
          "stone shaped as a giant chariot, the surviving pyramidal jagamohana (porch hall) with three tiers of "
          "horizontal roof slabs, a high carved plinth lined with huge stone wheels, stone horses at the front, the "
          "ruined base of the fallen main tower behind, green lawns, casuarina trees, the Bay of Bengal nearby")
WHEEL = ("one of the great carved stone chariot wheels on the plinth of the Konark Sun Temple: about 12 feet tall, "
         "eight thick spokes and eight thin spokes, a round carved hub with an axle, every surface covered in fine "
         "carvings of vines, leaves, animals and tiny human figures, dark weathered khondalite stone")
HORSE = ("a giant carved stone horse at the Konark Sun Temple: muscular, rearing, decorated harness and jewellery "
         "carved in stone, weathered dark stone, part of the chariot's team")
SHORE = ("the Odisha coast near Konark in the 13th century: a wide golden beach, rolling waves of the Bay of Bengal, "
         "casuarina and palm trees, the dark temple rising behind the dunes")
SEA_NIGHT = ("the Bay of Bengal at night off the Konark coast: heavy dark waves, wooden sailing ships with square "
             "sails, a black temple silhouette on the shore")
SITE = ("a 13th-century temple construction site on the Odisha coast: huge cut stone blocks, earthen ramps, timber "
        "scaffolds, ropes, elephants hauling stone, the half-built stone chariot temple rising")
COURT = ("a 13th-century Eastern Ganga royal court in Odisha: carved sandstone pillars, silk canopies, brass oil "
         "lamps, a raised throne platform")
SANCTUM = ("the inner shrine of the Konark Sun Temple: a carved stone niche with a tall green-black chlorite image of "
           "Surya standing, holding lotus flowers, wearing tall boots, a carved halo behind")
FOREST = ("a sacred grove (Mitravana) on the banks of the Chandrabhaga river near the sea in ancient Odisha: banyan "
          "trees, river sand, morning mist")
HALL = ("inside the sealed jagamohana hall of the Konark Sun Temple: a vast dark stone chamber, carved walls, "
        "huge stone beams, a slope of pale river sand filling the room")
COLONIAL = ("the Konark temple ruins in about 1900: the stump of the fallen tower, heaps of fallen carved stones, "
            "wooden scaffolding on the jagamohana, sand dunes, a British-era survey tent")
MODERN = "the Konark Sun Temple today with visitors on the lawns, safety barricades and a steel scaffold platform"

KING = ("a 13th-century Eastern Ganga king of Odisha in his 40s: tall gold crown, pearl and ruby necklaces, rich silk "
        "dhoti and angavastram, vertical sandal tilak, sword at his side, courtiers in turbans")
ARTISANS = ("13th-century Odia stone carvers: lean bare-chested men in knee-length off-white dhotis, cloth "
            "headbands, iron chisels and wooden mallets, women carrying head-baskets in plain cotton sarees")
MASTER = ("a 13th-century master architect in his 50s: grey beard, white cloth turban, plain off-white dhoti, a "
          "sacred thread, a palm-leaf plan and a measuring cord in his hands")
BOY = ("a thin 12-year-old Odia boy in a small off-white dhoti, bare-chested, short tied hair, bright determined "
       "eyes, a small chisel in his hand")
SAILORS = ("17th-century European sailors seen from behind: rough linen shirts, wool caps, rope in hand, on the deck "
           "of a wooden ship; no faces in close-up")
PRINCE = ("a young ancient Indian prince in his 20s, pale and weak, in a simple saffron cloth, rudraksha beads, "
          "sitting in meditation")
OFFICIAL = ("a 1900s colonial engineer seen from behind: white cotton suit and pith helmet, with Odia workers in "
            "dhotis and turbans carrying baskets")
DEVOTEES = ("Odia visitors and devotees: men in white dhoti and shirt, women in cotton sarees with sindoor, "
            "children, an elderly couple")
WORKERS = "ASI conservation workers in hard hats and reflective vests, seen from behind or at a distance"
NOBODY = "no people visible"

CLEAR = "clear weather, deep blue sky, a few white clouds"
SEAAIR = "humid sea breeze, light haze over the water"
STILLAIR = "still air indoors"
STORM = "a sea storm: dark clouds, strong wind, rain"
DAWNMIST = "light morning mist"

SUN = "warm late-morning sunlight, crisp shadows"
DAWN = "the first golden light of sunrise over the sea, long low shadows"
GOLD = "golden-hour light, long shadows, glowing rim light"
LAMP = "warm golden oil-lamp light only, deep shadows"
MOON = "cold moonlight with a faint eerie glow, deep blue-black shadows"
DRAMA = "harsh dramatic side light, high contrast"

G_WARM = "warm ochre and dark stone tones, gentle contrast"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"
G_ARCH = "slightly desaturated period tones, soft film grain"

TEMPLE_AVOID = ("South Indian gopuram, white-washed or painted temple, marble, tiles, tube lights, plastic, phones, "
                "pagoda roof, English text")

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


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Konark Sun Temple"):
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


KON, PURI, BBSR = [86.0945, 19.8876], [85.8312, 19.8135], [85.8245, 20.2961]

# ================================================================ 0 HOOK
CUR.update(S=SEA_NIGHT, W=STORM, L=MOON, G=G_MYST)
B("సముద్రంలో వెళ్తున్న ఓడలు... ఒడ్డున ఉన్న ఒక గుడి వైపు లాగబడ్డాయా?",
  "Samudramlo velthunna odalu... odduna unna oka gudi vaipu laagabaddaayaa?", 0, [
    S("wooden sailing ships at night being dragged toward a black temple on the shore",
      "the ships tilting toward the coast as if pulled by an invisible force, a faint glow on the temple top",
      "square sails straining, foam, lanterns swinging, the dark chariot-shaped temple silhouette on the beach",
      "wide shot from the sea, 28 mm lens, ships in the foreground, temple on the horizon",
      label="ఓడల్ని లాగిందా?", hero=True, v=(
        "two wooden ships ride the dark waves; a faint glow pulses on top of the temple on the shore.",
        "both ships slowly turn and drift toward the shore, sails straining against the wind.",
        "the glow brightens for a moment as the ships slide closer to the beach.",
        "slow push in toward the temple over the water",
        "real wave and ship physics; the temple stays solid; only the glow and the ships move",
        "storm wind, creaking wood, an eerie low drone")),
], search="Konark Sun Temple sea")
B("ఆ గుడి శిఖరం మీద... ఒక పెద్ద అయస్కాంతం ఉండేదని ఒక కథ ఉంది.",
  "Aa gudi shikharam meedha... oka pedda ayaskaantham undedhani oka katha undhi.", 0, [
    S("a huge dark lodestone on the top of a tall stone temple tower, glowing faintly",
      "a legendary magnet stone crowning the tower against storm clouds",
      "the rough black magnetic stone, iron filings standing on end around it, carved tower tiers below",
      "low-angle close-up, 50 mm lens, the stone against the sky",
      Sx="the top of the original tall Konark temple tower in legend, carved stone tiers", L=DRAMA,
      label="అయస్కాంతం?", v=(
        "the camera rises up the carved stone tiers of the tower.",
        "a dark rough stone at the very top comes into view, pulsing with a faint blue glow.",
        "lightning flashes behind it; the glow fades back.",
        "slow tilt up, then hold",
        "the tower stays solid; only light and clouds move",
        "thunder, a deep magnetic hum")),
])
B("నావికుల దిక్సూచీలు గిర్రున తిరిగేవట. ఓడలు ఒడ్డుకు కొట్టుకుని ముక్కలయ్యేవట!",
  "Naavikula dhiksoocheelu girruna thirigevata. Odalu odduku kottukuni mukkalayyevata!", 0, [
    S("an old brass ship's compass with its needle spinning wildly", "the needle spinning out of control",
      "a brass compass on a wet wooden deck, rope, a lantern, rain drops on the glass",
      "extreme close-up, 85 mm lens", P="a sailor's rough hand gripping the compass, no face visible",
      Sx="the deck of a 17th-century wooden ship at night", L=LAMP, v=(
        "the compass needle points north, steady.",
        "suddenly it starts to swing, then spins faster and faster.",
        "a sailor's hand grips the compass as the deck tilts.",
        "static extreme close-up, slight shake",
        "the needle spins, rain drops slide on the glass; nothing else changes shape",
        "rain, creaking wood, a ticking spin")),
])
B("ఆ గుడి పేరు కోణార్క్. దూరం నుంచి నల్లగా కనిపించే ఆ గుడిని... బ్లాక్ పగోడా అన్నారు.",
  "Aa gudi peru Konark. Dhooram nunchi nallagaa kanipinche aa gudini... Black Pagoda annaaru.", 0, [
    S("the Konark Sun Temple seen from the sea, dark and imposing against a grey dawn sky",
      "the dark temple rising over the dunes, seen from a ship", "waves in the foreground, the dark jagamohana and the "
      "tall ruined tower behind, birds", "long lens from the sea, 200 mm, low horizon",
      Sx=SHORE, W=SEAAIR, L="grey dawn light", label="BLACK PAGODA", motion="pan_right"),
])
B("కానీ నిజంగా ఒక రాయి ఓడల్ని లాగిందా? లేక ఇది కేవలం కట్టుకథా?",
  "Kaani nijamgaa oka raayi odalni laagindhaa? Leka idhi kevalam kattukathaa?", 0, [
    S("a shipwreck on the beach below a dark temple at dawn", "the morning after a wreck, broken planks on the sand",
      "a broken wooden hull, torn sail, rope, waves washing in, the temple silent behind",
      "wide shot, 28 mm lens", Sx=SHORE, W=SEAAIR, L="grey dawn light", motion="zoom_out"),
])
B("ఆ ప్రశ్నకు అసలు సమాధానం... ఈ వీడియో చివర్లో మీకే తెలుస్తుంది.",
  "Aa prashnaku asalu samaadhaanam... ee video chivarlo meeke thelusthundhi.", 0, [
    S("the Konark temple at dusk with a faint glow around its top", "an eerie silent moment",
      "the stone wheels in shadow, stars appearing, the sea glinting behind",
      "drone slowly circling at 60 m, 24 mm lens", Sx=TEMPLE, W=CLEAR, L="dusk, orange to indigo sky",
      motion="pan_left", v=(
        "the drone circles the temple slowly at dusk.",
        "a soft glow seems to rise along the top of the jagamohana.",
        "the first stars appear over the sea.",
        "slow orbit to the left",
        "only the light and the sky change; the temple stays solid",
        "waves, a low flute, crickets")),
])
B("ఎందుకంటే ఈ గుడిలో అయస్కాంతం కంటే పెద్ద రహస్యం... ఇంకొకటి దాగి ఉంది.",
  "Endhukante ee gudilo ayaskaantham kante pedda rahasyam... inkokati dhaagi undhi.", 0, [
    S("a sealed stone doorway of the Konark jagamohana, blocked with stone", "a closed door hiding something",
      "carved door frame with nine planet figures above, stone blocks filling the opening, cracks of light",
      "medium shot, 35 mm lens", Sx=TEMPLE, L=DRAMA, G=G_MYST, motion="zoom_in"),
])
B("నూట ఇరవై ఏళ్లకు పైగా ఈ గుడి లోపలి హాలు... పూర్తిగా ఇసుకతో నిండి ఉంది!",
  "Noota iravai ellaku paigaa ee gudi lopali haalu... poorthigaa isukatho nindi undhi!", 0, [
    S("a cut-away view of the Konark jagamohana showing its inside filled to the roof with sand",
      "the secret revealed: the great hall is packed with sand", "the stepped roof outside, golden sand inside up to "
      "the ceiling, the stone walls in section", "side cross-section view, 35 mm lens", Sx=HALL, L=DRAMA, G=G_MYST,
      label="ఇసుక లోపల?", hero=True, v=(
        "the camera faces the outer wall of the hall.",
        "the wall seems to become transparent, showing the room packed with sand to the roof.",
        "a few grains trickle down inside as the camera pushes closer.",
        "slow push in",
        "the stone stays solid; only the sand grains move",
        "a deep rumble, a soft hiss of sand")),
], reveal=True)
B("ఇది కట్టుకథ కాదు. యునెస్కో రికార్డు ప్రకారమే ఈ గుడి... సూర్యుడి రథం.",
  "Idhi kattukatha kaadhu. UNESCO record prakaarame ee gudi... Suryudi ratham.", 0,
  scene={"type": "document", "fact": {
      "title": "Sun Temple, Konârak", "source": "UNESCO World Heritage Centre, property 246",
      "headline": "THE SUN GOD'S CHARIOT",
      "paragraphs": [
          "The thirteenth-century Sun Temple (also known as the Black Pagoda), built in Orissa red sandstone "
          "(Khandolite) and black granite by King Narasimhadeva I",
          "a chariot of the Sun God, with twelve pairs of wheels drawn by seven horses evoking its movement across "
          "the heavens"],
      "highlight": ["twelve pairs of wheels drawn by seven horses"]}},
  visual="document: UNESCO description of the Konark Sun Temple chariot", search="Konark Sun Temple wheel")
B("ఈ గుడి ఉన్నది ఒడిశాలో... పూరీకి దగ్గర్లో, బంగాళాఖాతం సముద్రం ఒడ్డున.",
  "Ee gudi unnadhi Odisha lo... Puri ki dhaggarlo, Bangaalaakhaatham samudram odduna.", 0,
  scene={"type": "map", "map": {"pins": [{"lonlat": KON, "label": "కోణార్క్", "at": 1.5},
                                         {"lonlat": PURI, "label": "పూరీ", "at": 3.0},
                                         {"lonlat": BBSR, "label": "భువనేశ్వర్", "at": 4.5}],
                                "routes": [{"from": PURI, "to": KON, "at": 5.0, "color": "#38BDF8", "dashed": True}],
                                "focus": [[85.55, 19.65], [86.35, 20.45]]}},
  visual="map: Konark on the Odisha coast near Puri and Bhubaneswar")

# ================================================================ 1 THE KING AND THE SUN
CUR.update(P=KING, S=COURT, W=STILLAIR, L=LAMP, G=G_EPIC)
B("కానీ ఈ కథ మొదలయ్యేది... దాదాపు పన్నెండు వందల యాభైలో, ఒడిశా రాజాస్థానంలో.",
  "Kaani ee katha modhalayyedhi... dhaadhaapu pannendu vandala yaabhailo, Odisha raajaasthaanamlo.", 1, [
    S("a grand Eastern Ganga royal court in Odisha around the year 1250", "the king listening as ministers bow",
      "brass lamps, silk canopies, carved pillars, palm-leaf manuscripts on a low table",
      "wide symmetrical shot, 28 mm lens", label="1250", G=G_ARCH),
], search="Eastern Ganga dynasty")
B("అప్పుడు ఒడిశాను తూర్పు గంగ వంశం అనే రాజవంశం... పాలిస్తూ ఉండేది.",
  "Appudu Odisha nu Thoorpu Ganga vamsham ane raajavamsham... paalisthoo undedhi.", 1, [
    S("a royal procession of the Eastern Ganga dynasty with elephants and banners", "the king's power on display",
      "decorated elephants, parasols, drummers, banners, a stone temple town behind", "wide shot, 24 mm lens",
      P="the king on a decorated elephant, soldiers in turbans with spears, drummers in dhotis",
      Sx="a 13th-century Odisha temple town street of sandstone houses and temples", W=CLEAR, L=GOLD,
      motion="pan_right", v=(
        "decorated elephants walk forward in a slow procession.",
        "drummers beat drums and parasols sway above the king.",
        "dust rises golden in the evening light as the line moves past.",
        "slow tracking pan right",
        "natural walking motion of elephants and people",
        "drums, elephant bells, crowd murmur")),
], search="Eastern Ganga dynasty")
B("ఆ వంశంలో ఒక గొప్ప రాజు ఉండేవాడు... ఆయనే మొదటి నరసింహ దేవుడు.",
  "Aa vamshamlo oka goppa raaju undevaadu... aayane modhati Narasimha Dhevudu.", 1, [
    S("an Eastern Ganga king seated on a stone throne, a strong calm face", "a moment of royal authority",
      "gold crown, pearl necklaces, a sword across his lap, courtiers bowing", "medium low-angle shot, 50 mm lens",
      label="నరసింహ దేవుడు"),
], search="Narasimhadeva I")
B("ఆయన పన్నెండు వందల ముప్పై ఎనిమిది నుంచి... పన్నెండు వందల అరవై నాలుగు వరకు పాలించాడు.",
  "Aayana pannendu vandala muppai enimidhi nunchi... pannendu vandala aravai naalugu varaku paalinchaadu.", 1, [
    S("the king studying a palm-leaf map of his kingdom by lamp light", "a ruler planning",
      "palm-leaf manuscripts, a brass lamp, a map drawn on cloth, a seal ring", "close-up over the shoulder, 50 mm",
      motion="pan_left"),
], search="Narasimhadeva I")
B("ఆ రాజు సూర్య భగవానుడి కోసం... ఒక అద్భుతమైన గుడి కట్టాలని నిర్ణయించాడు.",
  "Aa raaju Surya Bhagavaanudi kosam... oka adbhuthamaina gudi kattaalani nirnayinchaadu.", 1, [
    S("the king standing on the beach at sunrise, palms joined toward the rising sun", "a royal vow to Surya",
      "the red sun on the sea horizon, waves at his feet, priests with brass vessels behind",
      "wide shot from behind, 35 mm lens", Sx=SHORE, W=DAWNMIST, L=DAWN, v=(
        "the king stands on the sand with his back to us, the sun at the horizon.",
        "he raises his joined palms toward the rising sun.",
        "a priest beside him pours water from a brass vessel as an offering into the sea.",
        "slow push in from behind",
        "real waves and pouring water; the sun rises slowly",
        "waves, a conch, a soft chant")),
], search="Konark sunrise")
B("కానీ ఎందుకు సూర్యుడు? ఎందుకు ఈ తీరమే? దీని వెనక... ఒక పురాణ కథ ఉంది.",
  "Kaani endhuku Suryudu? Endhuku ee theerame? Dheeni venaka... oka puraana katha undhi.", 1, [
    S("an ancient palm-leaf manuscript opening by lamp light, painted figures of the sun god", "a story beginning",
      "palm-leaf pages tied with string, Odia script, a painted Surya on a chariot", "top-down close-up, 50 mm",
      P=NOBODY, Sx="a temple library room in old Odisha", G=G_MYST),
], search="Surya painting")
B("శ్రీకృష్ణుడి కొడుకు సాంబుడికి... కుష్టు వ్యాధి వచ్చిందని సాంబ పురాణం చెబుతుంది.",
  "Shree Krishnudi koduku Saambudiki... kushtu vyaadhi vachchindhani Saamba Puraanam chebuthundhi.", 1, [
    S("a young prince sitting alone, unwell and sad, wrapped in a plain cloth", "a moment of suffering",
      "a simple cloth, a water pot, an empty palace corridor behind", "medium shot, 50 mm lens",
      P=PRINCE, Sx="an ancient palace corridor with carved pillars", L="soft cold window light", G=G_MYST,
      avoid=TEMPLE_AVOID + ", visible sores, wounds, disease close-up"),
], search="Surya painting")
B("చంద్రభాగ నది ఒడ్డున మిత్రవనంలో... సాంబుడు పన్నెండేళ్లు తపస్సు చేశాడట.",
  "Chandhrabhaaga nadhi odduna Mithravanamlo... Saambudu pannendellu thapassu chesaadata.", 1, [
    S("the prince meditating under a banyan tree by a river at dawn", "years of devotion",
      "river sand, a small fire, a rudraksha mala, mist on the water", "wide shot, 35 mm lens",
      P=PRINCE, Sx=FOREST, W=DAWNMIST, L=DAWN, v=(
        "the prince sits still in meditation under the banyan tree.",
        "mist drifts across the river as the first sunlight appears.",
        "a golden ray of sunlight falls on his face.",
        "slow push in",
        "only mist, light and leaves move",
        "river water, birds, a soft drone")),
], search="Chandrabhaga beach")
B("చర్మ వ్యాధుల్ని తగ్గించే దేవుడు సూర్యుడు... ఆయనే సాంబుడిని నయం చేశాడని కథ.",
  "Charma vyaadhulni thagginche dhevudu Suryudu... aayane Saambudini nayam chesaadani katha.", 1, [
    S("brilliant sunlight pouring down on the meditating prince, his face healthy and glowing", "the moment of the cure",
      "rays of gold through the banyan leaves, the river shining", "low-angle medium shot, 35 mm lens",
      P=PRINCE.replace("pale and weak", "now healthy and glowing"), Sx=FOREST, W=CLEAR, L=GOLD),
], search="Surya")
B("అర్క అంటే సూర్యుడు. అందుకే కోణార్క్ అనే పేరులోనే... సూర్యుడు దాగి ఉన్నాడు.",
  "Arka ante Suryudu. Andhuke Konark ane perulone... Suryudu dhaagi unnaadu.", 1, [
    S("the sun rising exactly behind the dark Konark temple seen from the beach", "the name made visible",
      "the sun disc behind the jagamohana, rays fanning out, silhouettes of the stone wheels",
      "long lens, 200 mm, low angle", P=NOBODY, Sx=TEMPLE, W=DAWNMIST, L=DAWN, G=G_WARM, label="ARKA = SUN"),
])
B("కానీ చరిత్రకారులు ఒక మాట అంటారు... ఈ కథ మొదట ఇంకో ప్రాంతంలోని సూర్య దేవాలయానిది.",
  "Kaani charithrakaarulu oka maata antaaru... ee katha modhata inko praanthamloni Surya dhevaalayaanidhi.", 1, [
    S("an elderly Indian historian comparing old manuscripts at a wooden desk", "a scholarly doubt",
      "piles of books, a magnifying glass, a map of India pinned on the wall", "medium shot from the side, 50 mm",
      P="an elderly Indian historian in a white kurta and spectacles, seen in profile",
      Sx="a book-lined study in an old Indian university", L="soft window light", G=G_ARCH, motion="pan_right"),
], search="Konark Sun Temple")
B("రాజు ఆజ్ఞతో... వందలాది మంది శిల్పులు ఈ సముద్రం ఒడ్డుకు చేరుకున్నారు.",
  "Raaju aagnatho... vandhalaadhi mandhi shilpulu ee samudram odduku cherukunnaaru.", 1, [
    S("a long line of stone carvers arriving at the coast with tools and bundles", "the great work begins",
      "bundles on heads, chisels, bullock carts of tools, palm trees, the sea behind", "wide shot, 24 mm lens",
      P=ARTISANS, Sx=SHORE, W=CLEAR, L=SUN, G=G_WARM, motion="pan_left", v=(
        "a long line of carvers walks along the beach carrying bundles.",
        "bullock carts creak forward behind them in the sand.",
        "the leaders stop and look at the empty dunes where the temple will rise.",
        "slow pan left following the line",
        "natural walking motion, sand kicked up by feet and wheels",
        "waves, cart wheels, footsteps")),
], search="Konark Sun Temple")
B("కానీ వాళ్లు కట్టబోయేది మామూలు గుడి కాదు... ఒక పెద్ద రాతి రథం!",
  "Kaani vaallu kattaboyedhi maamoolu gudi kaadhu... oka pedda raathi ratham!", 1, [
    S("the full Konark temple imagined as new: a gigantic stone chariot with wheels and seven horses",
      "the grand design revealed", "the tall original tower, the jagamohana, 24 huge wheels, seven stone horses at the "
      "front, all freshly carved", "wide aerial shot, 24 mm lens", P=NOBODY,
      Sx="the newly completed Konark Sun Temple in the 13th century on the Odisha coast", W=CLEAR, L=GOLD, G=G_EPIC,
      label="STONE CHARIOT", hero=True, v=(
        "the drone rises over the dunes toward the new temple.",
        "the whole stone chariot comes into view: wheels, horses and the tall tower.",
        "the sun flashes behind the tower top as the drone pulls back.",
        "smooth drone rise and pull back",
        "nothing changes shape; only the camera and the light move",
        "a conch, rising drums")),
], reveal=True)

# ================================================================ 2 THE STONE CHARIOT
CUR.update(P=NOBODY, S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)
B("అసలు ట్విస్ట్ ఇక్కడే మొదలవుతుంది... ఈ గుడి మొత్తం ఒక రథం ఆకారంలో ఉంటుంది.",
  "Asalu twist ikkade modhalavuthundhi... ee gudi motham oka ratham aakaaramlo untundhi.", 2, [
    S("the side of the Konark temple plinth showing a row of huge carved wheels", "the chariot shape clear",
      "wheels evenly spaced along the high carved plinth, the stepped jagamohana above", "wide side shot, 35 mm lens",
      motion="pan_right"),
])
B("సూర్యుడు ఆకాశంలో... ఏడు గుర్రాల రథం మీద ప్రయాణిస్తాడని మన నమ్మకం.",
  "Suryudu aakaashamlo... edu gurraala ratham meedha prayaanisthaadani mana nammakam.", 2, [
    S("the sun god Surya riding a golden chariot pulled by seven horses across the sky", "a divine journey",
      "seven white horses galloping on clouds, the charioteer Aruna holding the reins, a blazing sun disc",
      "wide epic shot, 24 mm lens", P="the Hindu sun god Surya in golden armour and crown, holding two lotuses",
      Sx="a sky of golden clouds at sunrise", L=DAWN, G=G_EPIC, avoid="cartoon look, modern clothes, text", v=(
        "seven horses gallop across golden clouds.",
        "the golden chariot rolls forward, its wheels spinning.",
        "the sun disc behind it blazes brighter.",
        "tracking shot alongside",
        "natural galloping motion, clouds streaming past",
        "thunderous hooves, a choir")),
], search="Surya")
B("అదే రథాన్ని... రాతితో భూమి మీదకు దించారు ఆ శిల్పులు.",
  "Adhe rathaanni... raathitho bhoomi meedhaku dhinchaaru aa shilpulu.", 2, [
    S("carvers chiselling a giant stone wheel on the temple plinth", "the wheel taking shape",
      "chips of stone flying, a half-carved spoke, mallets raised", "medium shot, 35 mm lens",
      P=ARTISANS, Sx=SITE, v=(
        "a carver lifts his mallet over a chisel on the stone wheel.",
        "he strikes; stone chips fly and dust rises.",
        "another carver blows the dust off a fresh carved leaf.",
        "static medium shot, slight push in",
        "real stone dust and chips; the wheel stays solid",
        "chisel strikes, wind")),
], search="Konark wheel")
B("ఈ రథానికి మొత్తం ఇరవై నాలుగు చక్రాలు ఉన్నాయి... అంటే పన్నెండు జతలు.",
  "Ee rathaaniki motham iravai naalugu chakraalu unnaayi... ante pannendu jathalu.", 2, [
    S("a row of twelve stone wheels along one side of the Konark plinth", "the wheels counted",
      "wheels in perspective, carved elephants along the base below them", "low wide shot along the wall, 24 mm",
      Sx=TEMPLE, label="24 WHEELS", motion="pan_left"),
], search="Konark wheel")
B("పన్నెండు జతలు అంటే... సంవత్సరంలోని పన్నెండు నెలలు అని చాలా మంది చెబుతారు.",
  "Pannendu jathalu ante... samvathsaramloni pannendu nelalu ani chaalaa mandhi chebuthaaru.", 2, [
    S("the wheels of the temple with the seasons changing around them", "time passing",
      "monsoon rain, summer sun and winter mist painted across the same row of wheels", "wide shot, 35 mm lens",
      W="the sky changing from monsoon cloud to bright sun", L=GOLD),
], search="Konark wheel")
B("ఒక్కో చక్రం దాదాపు పన్నెండు అడుగుల ఎత్తు... ఒక మనిషి కంటే రెండింతలు!",
  "Okko chakram dhaadhaapu pannendu adugula ettu... oka manishi kante rendinthalu!", 2, [
    S("a visitor standing beside a giant Konark stone wheel, the wheel twice his height", "the scale shown",
      "the wheel towering over him, his hand on the rim, fine carvings", "low wide shot, 24 mm lens",
      P="an Odia man in his 30s in a white shirt and dhoti, seen from the side", Sx=WHEEL, label="12 FEET"),
], search="Konark wheel")
B("ముందు ఏడు రాతి గుర్రాలు... ఈ రథాన్ని లాగుతున్నట్టు చెక్కారు.",
  "Mundhu edu raathi gurraalu... ee rathaanni laaguthunnattu chekkaaru.", 2, [
    S("seven stone horses straining at the front of the chariot temple, imagined new", "the team pulling",
      "muscles carved in stone, harness and bells, the front stairs between them", "low-angle wide shot, 24 mm",
      Sx=HORSE, L=GOLD, v=(
        "the camera starts low on the carved hooves of the stone horses.",
        "it rises along their straining legs and decorated harness.",
        "it reveals the whole team with the temple behind, glowing in the sun.",
        "slow crane up",
        "the stone horses do not move; only the camera and dust in the air",
        "wind, distant hooves")),
], search="Konark horse")
B("కానీ ఇప్పుడు ఆ ఏడింటిలో... ఒక్క గుర్రమే బాగా మిగిలి ఉంది.",
  "Kaani ippudu aa edintilo... okka gurrame baagaa migili undhi.", 2, [
    S("one surviving weathered stone horse at Konark, the others broken stumps", "loss over time",
      "a broken leg, chipped stone, grass around the base, the temple wall behind", "medium shot, 50 mm lens",
      Sx=HORSE, G=G_MYST, motion="zoom_out"),
], search="Konark horse")
B("ఇప్పుడు ఈ చక్రాల్లో ఉన్న... అసలు మ్యాజిక్ ఏంటో చూడండి.",
  "Ippudu ee chakraallo unna... asalu magic ento choodandi.", 2, [
    S("a single Konark wheel lit by a beam of sunlight, everything else dark", "a showcase reveal",
      "the carved hub, the spokes casting sharp shadows, dust in the beam", "frontal close shot, 50 mm lens",
      Sx=WHEEL, L=DRAMA, G=G_MYST),
], search="Konark wheel")
B("ఈ చక్రాలు గుడికి ఉత్తరం వైపు, దక్షిణం వైపు... వరుసగా చెక్కి ఉంటాయి.",
  "Ee chakraalu gudiki uttharam vaipu, dhakshinam vaipu... varusagaa chekki untaayi.", 2, [
    S("an aerial top view of the Konark temple showing wheels lined along its north and south sides",
      "the chariot seen from above", "the jagamohana roof in the centre, wheels like a chariot's sides, lawns around",
      "top-down drone shot, 24 mm lens", L=SUN, motion="zoom_out"),
], search="Konark Sun Temple aerial")
B("ప్రతి చక్రంలో ఎనిమిది పెద్ద స్పోక్స్... వాటి మధ్యలో ఎనిమిది సన్నని స్పోక్స్.",
  "Prathi chakramlo enimidhi pedda spokes... vaati madhyalo enimidhi sannani spokes.", 2, [
    S("a Konark wheel with its eight thick and eight thin spokes highlighted", "the spokes counted",
      "thick spokes glowing faintly gold, thin spokes silver, the hub in the centre", "frontal shot, 50 mm lens",
      Sx=WHEEL, L=SUN, label="8 + 8"),
], search="Konark wheel")
B("రెండు పెద్ద స్పోక్స్ మధ్య ఉన్న భాగం... మూడు గంటలు అని చెబుతారు.",
  "Rendu pedda spokes madhya unna bhaagam... moodu gantalu ani chebuthaaru.", 2, [
    S("close view of the section between two thick spokes of a Konark wheel", "one section examined",
      "rows of carved beads along the rim, a thin spoke in the middle", "close-up, 85 mm lens", Sx=WHEEL),
], search="Konark wheel")
B("ఇరుసు నీడ ఏ స్పోక్ మీద పడుతుందో చూసి... సమయం చెప్పొచ్చట!",
  "Irusu needa e spoke meedha paduthundho choosi... samayam cheppochchata!", 2, [
    S("the shadow of the axle moving across a Konark stone wheel like a clock hand", "the sundial at work",
      "a sharp shadow line on the carved spokes, sunlight from the side", "frontal shot, 50 mm lens",
      Sx=WHEEL, L=SUN, hero=True, v=(
        "the shadow of the axle lies on one thick spoke of the wheel.",
        "time speeds up: the shadow sweeps slowly across to the next spokes.",
        "it stops on a new spoke as the sunlight turns golden.",
        "static locked-off shot, time-lapse",
        "only the shadow and the light move; the stone stays still",
        "a ticking clock, wind")),
], reveal=True, search="Konark wheel")
B("ఎనిమిది పెద్ద స్పోక్స్, ఒక్కోటి మూడు గంటలు... మొత్తం ఇరవై నాలుగు గంటలు!",
  "Enimidhi pedda spokes, okkoti moodu gantalu... motham iravai naalugu gantalu!", 2,
  scene=CHECK("చక్రం = గడియారం?", [("24 చక్రాలు", True, 0.6), ("8 పెద్ద స్పోక్స్", True, 2.0),
                                     ("ఒక్కోటి 3 గంటలు", True, 3.4), ("= 24 గంటలు", True, 4.8)]),
  visual="checklist: 8 spokes x 3 hours = 24 hours")
B("అంటే ఈ చక్రాలు... రాతితో చేసిన సూర్య గడియారాలు అన్నమాట!",
  "Ante ee chakraalu... raathitho chesina Surya gadiyaaraalu annamaata!", 2, [
    S("a guide pointing at the shadow on a Konark wheel while visitors watch amazed", "the moment of wonder",
      "a finger pointing at the hub shadow, faces lit by sun, carved wheel", "medium shot, 35 mm lens",
      P=DEVOTEES + "; a local guide in a white shirt pointing", Sx=WHEEL, label="SUNDIAL"),
], search="Konark wheel")
B("ఆ చక్రాల మీద తీగలు, జంతువులు, మనుషుల జీవితం... అంతా చిన్న చిన్న బొమ్మలుగా చెక్కారు.",
  "Aa chakraala meedha theegalu, janthuvulu, manushula jeevitham... anthaa chinna chinna bommalugaa chekkaaru.", 2, [
    S("macro view of tiny carvings on a Konark wheel: vines, birds, deer and little human figures", "fine detail",
      "each figure no bigger than a hand, worn smooth by centuries of sea wind", "macro close-up, 100 mm lens",
      Sx=WHEEL, motion="pan_right"),
], search="Konark carving")
B("ఈ గుడిని ఎర్రని ఖోండలైట్ రాయి, నల్లని గ్రానైట్‌తో కట్టారని యునెస్కో చెబుతుంది.",
  "Ee gudini errani Khondalite raayi, nallani granite tho kattaarani UNESCO chebuthundhi.", 2, [
    S("two stones side by side: a block of reddish khondalite and a block of polished black granite", "the materials",
      "rough grain of the red stone, the black granite glossy, temple wall behind", "close-up, 50 mm lens",
      Sx=TEMPLE, L=SUN),
], search="Konark Sun Temple stone")
B("లోపల సూర్యుడి మూడు విగ్రహాలు... ఉదయం, మధ్యాహ్నం, సాయంత్రం ఎండ పడేలా పెట్టారు.",
  "Lopala Suryudi moodu vigrahaalu... udhayam, madhyaahnam, saayanthram enda padelaa pettaaru.", 2, [
    S("a tall green-black chlorite statue of Surya catching a ray of morning sun", "sunlight touching the god",
      "the carved halo, lotus flowers in his hands, tall boots, a ray of light on the face", "low-angle shot, 50 mm",
      Sx=SANCTUM, L="a single ray of sunrise light", G=G_MYST, v=(
        "the Surya statue stands in darkness.",
        "a ray of sunrise light creeps across the floor and climbs the statue.",
        "the light reaches the face; the stone glows green-gold.",
        "static low-angle shot",
        "only the light moves; the statue stays still",
        "a temple bell, a soft drone")),
], search="Konark Surya statue")
B("మెట్ల దగ్గర రెండు గజసింహాలు... ఏనుగును అణచేస్తున్న సింహం, ఏనుగు తొండంలో ఒక మనిషి.",
  "Metla dhaggara rendu Gajasimhaalu... enugunu anachesthunna simham, enugu thondamlo oka manishi.", 2, [
    S("the gajasimha sculpture at Konark: a huge stone lion standing on an elephant that holds a man in its trunk",
      "frozen power at the top of the eastern stairs", "the lion's mane, the elephant's trunk curling round a small "
      "man, carved stone platform", "low-angle wide shot, 28 mm lens", L=GOLD, label="GAJASIMHA"),
], search="Konark gajasimha")
B("గుడి ముందు నృత్యం కోసం... ఒక ప్రత్యేక నాట్య మండపం కూడా కట్టారు.",
  "Gudi mundhu nruthyam kosam... oka prathyeka naatya mandapam kooda kattaaru.", 2, [
    S("an Odissi dancer performing on the stone natya mandapa at Konark at night", "music in stone",
      "carved pillars of dancers and musicians around her, oil lamps", "wide shot, 35 mm lens",
      P="an Odissi dancer in a silk saree with silver jewellery and a white flower crown",
      Sx="the stone natmandapa (dance hall) of the Konark temple", L=LAMP, G=G_EPIC, v=(
        "the dancer stands still in a pose among the carved pillars.",
        "she turns and strikes her foot; anklet bells flash in the lamp light.",
        "she ends in a sculpture-like pose matching the carvings behind her.",
        "slow dolly in",
        "natural dance motion, the silk swirls",
        "mardala drum, anklet bells")),
], search="Konark natya mandapa")

# ================================================================ 3 DHARMAPADA
CUR.update(P=ARTISANS, S=SITE, W=CLEAR, L=SUN, G=G_EPIC)
B("కానీ ఈ రథాన్ని కట్టడం... అంత సులువైన పని కాదు.",
  "Kaani ee rathaanni kattadam... antha suluvaina pani kaadhu.", 3, [
    S("elephants and men hauling a huge stone block up an earthen ramp", "back-breaking work",
      "ropes taut, rollers under the block, dust, the half-built temple behind", "wide shot, 24 mm lens",
      P=ARTISANS + "; working elephants with mahouts", v=(
        "men and elephants strain at thick ropes.",
        "the huge block slides up the ramp on wooden rollers.",
        "dust rises as the block reaches the top.",
        "slow tracking shot",
        "real weight and friction; ropes stretch, rollers turn",
        "grunts, creaking ropes, elephant trumpet")),
], search="Konark Sun Temple")
B("ప్రధాన శిల్పి పేరు బిసు మహారాణా అని... ఒడిశా కథలు చెబుతాయి.",
  "Pradhaana shilpi peru Bisu Mahaaraanaa ani... Odisha kathalu chebuthaayi.", 3, [
    S("the master architect studying a palm-leaf plan in front of the rising temple", "the mind behind the chariot",
      "a measuring cord, palm-leaf drawings, carvers around him", "medium shot, 50 mm lens", P=MASTER,
      label="బిసు మహారాణా"),
])
B("ఆయన కింద దాదాపు పన్నెండు వందల మంది శిల్పులు... పన్నెండేళ్లు పని చేశారట.",
  "Aayana kinda dhaadhaapu pannendu vandala mandhi shilpulu... pannendellu pani chesaarata.", 3, [
    S("hundreds of carvers working across the vast temple site", "a city of craftsmen",
      "scaffolds full of men, stone chips, smoke from forges, the plinth and wheels taking shape",
      "high wide shot, 24 mm lens", label="1200 శిల్పులు", motion="pan_left", v=(
        "the camera looks down on hundreds of carvers at work.",
        "mallets rise and fall all across the site; dust drifts in the sun.",
        "the camera glides over the half-built stone wheels.",
        "slow aerial glide",
        "many small natural working motions; the stone stays solid",
        "a chorus of chisels, wind")),
])
B("పని చివరికి వచ్చింది. కానీ ఒక్క సమస్య... శిఖరం మీద చివరి రాయి కుదరలేదు.",
  "Pani chivariki vachchindhi. Kaani okka samasya... shikharam meedha chivari raayi kudharaledhu.", 3, [
    S("the crowning stone hanging from ropes above the tall tower top, not fitting", "the impossible last step",
      "a round crown stone swinging, workers on the scaffold shouting, the sky darkening",
      "low-angle shot, 35 mm lens", L=DRAMA, G=G_MYST),
])
B("కోపంతో రాజు ఆజ్ఞ వేశాడట... మూడు రోజుల్లో ఈ గుడి పూర్తి కావాలి.",
  "Kopamtho raaju aagna veshaadata... moodu rojullo ee gudi poorthi kaavaali.", 3, [
    S("the angry king pointing at the unfinished tower, his guards beside him", "a cruel deadline",
      "the king's raised hand, an hourglass of sand, nervous carvers kneeling", "medium shot, 50 mm lens",
      P=KING, L=DRAMA, label="3 రోజులు"),
])
B("లేకపోతే... పన్నెండు వందల మంది శిల్పుల ప్రాణాలు పోతాయి!",
  "Lekapothe... pannendu vandala mandhi shilpula praanaalu pothaayi!", 3, [
    S("rows of frightened carvers kneeling in the evening light, heads bowed", "fear and silence",
      "tools laid on the ground, oil lamps, the dark tower above", "wide shot, 28 mm lens", L=LAMP, G=G_MYST),
], reveal=True)
B("అప్పుడే అక్కడికి ఒక పన్నెండేళ్ల అబ్బాయి వచ్చాడు... బిసు కొడుకు ధర్మపదుడు.",
  "Appude akkadiki oka pannendella abbaayi vachchaadu... Bisu koduku Dharmapadhudu.", 3, [
    S("a 12-year-old boy walking alone into the torch-lit construction site", "a stranger arrives",
      "his small figure among the giant stones, torches, carvers turning to look", "wide shot, 35 mm lens",
      P=BOY, L=LAMP, label="ధర్మపదుడు", v=(
        "a small boy walks into the torch-lit site between giant stones.",
        "carvers turn to watch him as he passes.",
        "he stops and looks up at the unfinished tower.",
        "slow tracking shot behind the boy",
        "natural walking, torch flames flicker",
        "crackling torches, distant waves")),
])
B("పెద్దవాళ్లంతా తల పట్టుకున్న ఆ సమస్యకు... ఆ చిన్న పిల్లాడు దారి చూపించాడు.",
  "Peddhavaallanthaa thala pattukunna aa samasyaku... aa chinna pillaadu dhaari choopinchaadu.", 3, [
    S("the boy drawing a solution in the sand while the old master watches surprised", "a child's idea",
      "a stick drawing in the sand, torch light, the master's astonished face", "medium shot, 50 mm lens",
      P=BOY + "; " + MASTER, L=LAMP),
])
B("అర్ధరాత్రికల్లా ఆ చివరి రాయి... శిఖరం మీద కూర్చుంది. గుడి పూర్తయింది!",
  "Ardharaathrikallaa aa chivari raayi... shikharam meedha koorchundhi. Gudi poorthayindhi!", 3, [
    S("the crown stone settling onto the top of the tall tower at midnight", "the temple complete",
      "ropes slackening, torches below, a full moon behind the tower", "low-angle shot, 35 mm lens",
      P=NOBODY, L=MOON, G=G_EPIC, hero=True, v=(
        "the round crown stone hangs on ropes above the tower top.",
        "it is lowered slowly and settles exactly into place.",
        "torches below rise in celebration against the full moon.",
        "slow tilt up, then hold",
        "real rope and stone weight; the tower stays solid",
        "a deep thud, then cheering and conches")),
], reveal=True)
B("కానీ ఆ తర్వాత జరిగింది... గుండెను పిండేసే విషయం.",
  "Kaani aa tharvaatha jarigindhi... gundenu pindese vishayam.", 3, [
    S("the boy standing alone at the edge of the beach at night, looking at the sea", "a heavy silence",
      "moonlit waves, his small silhouette, the temple dark behind", "wide shot from behind, 35 mm lens",
      P=BOY, Sx=SHORE, L=MOON, G=G_MYST, motion="zoom_out"),
], search="Konark beach")
B("పని పూర్తయిన వెంటనే... ధర్మపదుడు సముద్రంలోకి దూకేశాడని కథ చెబుతుంది.",
  "Pani poorthayina ventane... Dharmapadhudu samudramloki dhookeshaadani katha chebuthundhi.", 3, [
    S("an empty moonlit beach with small footprints leading into the waves", "the boy is gone",
      "the footprints being washed away by a wave, the temple far behind", "low wide shot, 24 mm lens",
      P=NOBODY, Sx=SHORE, L=MOON, G=G_MYST, v=(
        "small footprints lead across the moonlit sand into the sea.",
        "a wave rolls in over them.",
        "it pulls back and the footprints are gone.",
        "static low shot",
        "real wave physics on sand",
        "waves, a single sad flute note")),
], search="Konark beach")
B("అయితే చరిత్రకారులు ఏమంటారంటే... పంతొమ్మిదో శతాబ్దానికి ముందు ఈ కథకు ఎక్కడా రికార్డు లేదు.",
  "Ayithe charithrakaarulu emantaarante... panthommidho shathaabdhaaniki mundhu ee kathaku ekkadaa record ledhu.", 3, [
    S("an archive table with old palm-leaf records and a blank page", "no record found",
      "a magnifying glass over empty palm leaves, an oil lamp", "top-down close-up, 50 mm lens",
      P=NOBODY, Sx="an old manuscript archive room", L=LAMP, G=G_ARCH),
])
B("రెండు వేల పద్నాలుగులో ఒక సీ బీ ఎస్ ఈ పుస్తకం ధర్మపదుడి వయసు... ఇరవై రెండు అని రాసింది.",
  "Rendu vela padhnaalugulo oka C B S E pusthakam Dharmapadhudi vayasu... iravai rendu ani raasindhi.", 3, [
    S("a school textbook open on a classroom desk with a drawing of a temple and a boy", "a textbook error",
      "a pencil, a page with an illustration of a stone chariot temple, a red pen mark",
      "top-down close-up, 50 mm lens", P=NOBODY, Sx="an Indian school classroom with wooden desks",
      L="soft window light", G=G_WARM),
])
B("ఒడిశాలో విమర్శలు వచ్చాయి... కథలో ధర్మపదుడు పన్నెండేళ్ల పిల్లాడేనని.",
  "Odisha lo vimarshalu vachchaayi... kathalo Dharmapadhudu pannendella pillaadenani.", 3, [
    S("a statue-like silhouette of a young boy holding a chisel against the Konark temple at sunset",
      "the boy of the legend remembered", "the boy's small figure, the temple glowing behind, birds",
      "wide shot from behind, 35 mm lens", P=BOY, Sx=TEMPLE, L=GOLD, G=G_WARM),
])
B("గోపబంధు దాస్ రాసిన కవితతోనే... ధర్మపదుడి కథ ఒడిశా అంతటా ఫేమస్ అయింది.",
  "Gopabandhu Dhaas raasina kavithathone... Dharmapadhudi katha Odisha anthataa famous ayindhi.", 3, [
    S("an old printed book of Odia poetry open on a desk by a window", "a story made immortal",
      "Odia script on yellowed pages, a fountain pen, flowers", "close-up, 50 mm lens",
      P=NOBODY, Sx="a 1900s writer's room in Odisha", L="soft window light", G=G_ARCH),
])

# ================================================================ 4 BLACK PAGODA AND THE MAGNET
CUR.update(P=SAILORS, S=SEA_NIGHT, W=SEAAIR, L=MOON, G=G_MYST)
B("ఇప్పుడు మొదట్లో చెప్పిన... అయస్కాంతం కథ దగ్గరికి వద్దాం.",
  "Ippudu modhatlo cheppina... ayaskaantham katha dhaggariki vaddhaam.", 4, [
    S("a dark temple silhouette on the shore with a faint glow on top, seen through ship rigging",
      "the legend returns", "ropes and a wooden mast in the foreground, the glow in the distance",
      "long lens, 135 mm", label="MAGNET?"),
], search="Konark Sun Temple")
B("పదహారు వందల డెబ్బై ఆరు నాటికే యూరప్ నావికులు... దీన్ని బ్లాక్ పగోడా అని పిలిచారు.",
  "Padhahaaru vandala debbai aaru naatike Europe naavikulu... dheenni Black Pagoda ani pilichaaru.", 4, [
    S("European sailors on a ship's deck looking at the dark temple on the Odisha coast", "naming the temple",
      "a telescope, a logbook, the black temple far away on the shore", "over-the-shoulder shot, 50 mm lens",
      W=CLEAR, L="grey morning light", label="1676", v=(
        "a sailor lifts a brass telescope to his eye.",
        "through it, the dark temple appears over the dunes.",
        "he lowers the telescope and writes in a logbook.",
        "over-the-shoulder, slow push",
        "natural motion, the ship rocks gently",
        "waves, gulls, creaking wood")),
])
B("సముద్రం మీద నుంచి చూస్తే... ఈ గుడి నల్లగా, భయంకరంగా కనిపించేది.",
  "Samudram meedha nunchi choosthe... ee gudi nallagaa, bhayankaramgaa kanipinchedhi.", 4, [
    S("the Konark temple seen from far out at sea, a black mass against the dawn sky", "dark and menacing",
      "tall dark shape on the dunes, grey waves", "long lens from the sea, 200 mm", P=NOBODY, Sx=SHORE,
      L="grey dawn light", motion="pan_left"),
])
B("కథ ప్రకారం గుడి పై భాగంలో... ఒక పెద్ద లోడ్‌స్టోన్, అంటే సహజ అయస్కాంతం ఉండేది.",
  "Katha prakaaram gudi pai bhaagamlo... oka pedda lodestone, ante sahaja ayaskaantham undedhi.", 4, [
    S("a rough black lodestone with iron nails clinging to it", "a natural magnet",
      "iron nails standing on end, a dark stone surface, a wooden table", "macro close-up, 100 mm lens",
      P=NOBODY, Sx="a dim old stone room with a wooden table", L=DRAMA, label="LODESTONE", v=(
        "a few iron nails lie on a table near a black stone.",
        "they twitch, then slide across the table toward it.",
        "they snap onto the stone and stand on end.",
        "static macro shot",
        "real magnetic pull, nails slide and click",
        "metal clicks, a low hum")),
])
B("దాని దెబ్బకి దగ్గరగా వెళ్లే ఓడలు... ఒడ్డు వైపు లాగబడి దెబ్బతినేవట.",
  "Dhaani dhebbaki dhaggaragaa velle odalu... oddu vaipu laagabadi dhebbathinevata.", 4, [
    S("a wooden ship crashing onto rocks near the shore in a storm", "the legend's wreck",
      "the hull splitting, waves bursting, the temple silhouette on the shore", "wide shot, 24 mm lens",
      W=STORM, hero=True, v=(
        "a wooden ship is pushed by huge waves toward the shore.",
        "it slams into rocks; the mast tilts and the sail tears.",
        "lightning reveals the temple standing silent on the shore.",
        "handheld wide shot",
        "real wave and wood physics, spray, rain",
        "storm, a crash of timber, thunder")),
], search="Konark Sun Temple")
B("ఇంకో కథ ప్రకారం... ఓడల్లోని దిక్సూచీలే పని చేసేవి కావు.",
  "Inko katha prakaaram... odallon dhiksoocheele pani chesevi kaavu.", 4, [
    S("a worried ship captain staring at a compass whose needle points at the shore", "confusion at sea",
      "a brass compass, a map on the table, a lantern swinging", "close-up, 50 mm lens",
      P="a 17th-century European ship captain seen from behind and the side, wool coat, no face close-up",
      Sx="a ship's cabin at night", L=LAMP),
])
B("చివరికి పోర్చుగీస్ వాళ్లు ఆ రాయిని తీసుకెళ్లారట... అప్పుడే గుడి గోడలు కూలాయని కథ.",
  "Chivariki Portuguese vaallu aa raayini theesukellaarata... appude gudi godalu koolaayani katha.", 4, [
    S("sailors lowering a huge dark stone from the temple top with ropes at night", "the legendary theft",
      "ropes, pulleys, torches, stones cracking below", "low-angle wide shot, 28 mm lens",
      Sx="the top of the Konark temple tower at night in legend", L=MOON, v=(
        "sailors on the tower lower a huge dark stone on ropes.",
        "the stone swings free; cracks run down the tower wall.",
        "loose stones begin to fall in the moonlight.",
        "slow tilt down",
        "real rope tension; small stones fall, the tower cracks but does not morph",
        "creaking ropes, cracking stone")),
])
B("కథ వింటే గూస్‌బంప్స్ వస్తాయి కదా? కానీ ఇప్పుడు అసలు నిజం చూద్దాం.",
  "Katha vinte goosebumps vasthaayi kadhaa? Kaani ippudu asalu nijam choodhaam.", 4, [
    S("the Konark temple in clear bright daylight, calm and solid", "from legend to fact",
      "visitors on the lawns, clear blue sky, the wheels in sharp light", "wide shot, 28 mm lens",
      P=DEVOTEES, Sx=TEMPLE, W=CLEAR, L=SUN, G=G_WARM, motion="zoom_out"),
])
B("ఏ చారిత్రక రికార్డులోనూ... ఇలాంటి ఓడ ప్రమాదాల గురించి ఒక్క మాట లేదు.",
  "E chaarithraka recordlonoo... ilaanti oda pramaadhaala gurinchi okka maata ledhu.", 4,
  scene=CHECK("అయస్కాంతం కథ: నిజమా?", [("ఓడ ప్రమాదాల రికార్డు", False, 0.8),
                                      ("అంత పెద్ద అయస్కాంతం ఆధారం", False, 2.4),
                                      ("నావికులు పెట్టిన 'బ్లాక్ పగోడా' పేరు", True, 4.0)]),
  visual="checklist: magnet legend facts vs record")
B("అంత శక్తివంతమైన అయస్కాంతం కోణార్క్‌లో ఉన్నట్టు... ఒక్క ఆధారం కూడా లేదు.",
  "Antha shakthivanthamaina ayaskaantham Konark lo unnattu... okka aadhaaram kooda ledhu.", 4, [
    S("an empty pedestal-like ruin at the top of the old tower base, overgrown", "nothing there",
      "broken stones, grass, the sea far behind, nothing glowing", "medium shot, 35 mm lens",
      P=NOBODY, Sx=TEMPLE, W=CLEAR, L=SUN, G=G_WARM),
])
B("అంటే అయస్కాంతం ఒక జానపద కథ మాత్రమే. కానీ అసలు ప్రశ్న అలాగే మిగిలింది...",
  "Ante ayaskaantham oka jaanapadha katha maathrame. Kaani asalu prashna alaage migilindhi...", 4, [
    S("an old storyteller by a fire telling the magnet tale to village children", "folklore alive",
      "a small fire, children listening wide-eyed, the temple far behind in the dark", "medium shot, 35 mm lens",
      P="an elderly Odia storyteller in a white dhoti and shawl, village children in simple clothes",
      Sx="a coastal Odisha village at night, thatched huts", L=LAMP, G=G_EPIC),
])
B("మరి ఈ గుడి పెద్ద శిఖరం... నిజంగా ఎలా కూలిపోయింది?",
  "Mari ee gudi pedda shikharam... nijamgaa elaa koolipoyindhi?", 4, [
    S("the ruined base of the fallen main tower at Konark behind the standing jagamohana", "the missing tower",
      "a broken stump of stone, fallen carved blocks, an outline of the lost tower in faint mist",
      "wide shot, 24 mm lens", P=NOBODY, Sx=TEMPLE, W=DAWNMIST, L=DAWN, G=G_MYST, label="ఎలా కూలింది?"),
], reveal=True)

# ================================================================ 5 THE FALL AND 1903
CUR.update(P=NOBODY, S=TEMPLE, W=CLEAR, L=SUN, G=G_MYST)
B("ఒకప్పుడు ఈ గుడి ప్రధాన శిఖరం... దాదాపు రెండు వందల ఇరవై తొమ్మిది అడుగులు ఉండేదని అంచనా.",
  "Okappudu ee gudi pradhaana shikharam... dhaadhaapu rendu vandala iravai thommidhi adugulu undedhani anchanaa.", 5, [
    S("the original Konark temple tower reconstructed, soaring high above the jagamohana", "the lost giant",
      "a tall curved tower of carved stone, the chariot wheels below, the sea behind",
      "low-angle wide shot, 20 mm lens", Sx="the Konark Sun Temple as it may have looked in the 13th century",
      L=GOLD, G=G_EPIC, label="229 FEET", v=(
        "the camera starts at the stone wheels at the base.",
        "it tilts up the soaring carved tower.",
        "it reaches the top far above, against the sky.",
        "slow tilt up",
        "nothing moves except the camera and birds",
        "wind, a rising drone")),
])
B("అంటే దాదాపు ఇరవై అంతస్తుల బిల్డింగ్ అంత ఎత్తు... అది కూడా సముద్రం ఒడ్డున!",
  "Ante dhaadhaapu iravai anthasthula building antha ettu... adhi kooda samudram odduna!", 5, [
    S("a side-by-side scale: the old Konark tower next to a 20-storey building outline", "the height shown",
      "a faint line drawing of a modern building beside the tower, the beach below", "wide shot, 24 mm lens",
      Sx=SHORE, L=SUN, G=G_WARM),
])
B("దాని ముందు ఉన్న జగమోహనం అనే హాలు ఎత్తు... నూట ఇరవై ఎనిమిది అడుగులు.",
  "Dhaani mundhu unna Jagamohanam ane haalu ettu... noota iravai enimidhi adugulu.", 5, [
    S("the surviving jagamohana of Konark, a pyramid of stepped stone roofs", "the hall that still stands",
      "three tiers of roof slabs, carved figures on each tier, the lawn in front", "wide frontal shot, 24 mm lens",
      G=G_WARM, label="128 FEET"),
])
B("పదహారో శతాబ్దంలో అక్బర్ కాలం నాటి ఐన్ ఎ అక్బరీ కూడా... ఈ గుడి గొప్పదనాన్ని రాసింది.",
  "Padhahaaro shathaabdhamlo Akbar kaalam naati Ain-e-Akbari kooda... ee gudi goppadhanaanni raasindhi.", 5, [
    S("a Mughal-era manuscript being written with a reed pen, a miniature of a temple on the page",
      "the temple in imperial records", "Persian script, a painted margin, an ink pot", "top-down close-up, 50 mm",
      P="a Mughal court scribe's hands, white sleeves, no face", Sx="a 16th-century Mughal scriptorium",
      L="soft window light", G=G_ARCH),
], search="Ain-i-Akbari")
B("కానీ ఆ తర్వాత... ఈ గుడి మీద దాడులు జరిగాయని చరిత్రకారులు చెబుతారు.",
  "Kaani aa tharvaatha... ee gudi meedha dhaadulu jarigaayani charithrakaarulu chebuthaaru.", 5, [
    S("smoke rising over the Konark temple from a distance, soldiers on the dunes", "a time of attacks",
      "smoke, broken banners, a silhouette of horsemen, no gore", "wide shot, 28 mm lens",
      P="16th-century horsemen in silhouette, no faces", W="smoky haze", L=DRAMA, G=G_ARCH),
])
B("పదిహేను వందల అరవై ఎనిమిదిలో కాలాపహాడ్ ఈ ప్రాంతం మీద దాడి చేశాడని చెబుతారు.",
  "Padhihenu vandala aravai enimidhilo Kaalaapahaad ee praantham meedha dhaadi chesaadani chebuthaaru.", 5, [
    S("horsemen riding along the beach toward the temple at dusk", "a raid approaching",
      "dust and spray kicked up, the temple dark against a red sky, no violence shown", "wide tracking shot, 35 mm",
      P="16th-century cavalry in silhouette, no faces", Sx=SHORE, L=GOLD, G=G_ARCH, label="1568", v=(
        "horsemen gallop along the wet sand toward the temple.",
        "spray and sand fly from the hooves.",
        "the dark temple grows larger against the red sky.",
        "tracking shot alongside",
        "natural galloping motion, spray",
        "hooves, war drums")),
])
B("కొందరు చరిత్రకారులు ఇంకో మాట అంటారు... ఆ శిఖరం మొదటి నుంచీ బలహీనంగానే ఉండేది.",
  "Kondharu charithrakaarulu inko maata antaaru... aa shikharam modhati nunchee balaheenamgaane undedhi.", 5, [
    S("a deep crack running through the stone blocks of a tall temple tower", "a hidden weakness",
      "a thin crack zig-zagging down the joints, dust trickling", "close-up, 85 mm lens", L=DRAMA, v=(
        "a thin crack appears between two stone blocks.",
        "it creeps slowly down through the joints.",
        "a little dust trickles out of it.",
        "static close-up, slight push",
        "the crack grows slowly; the stones stay in shape",
        "a faint creak, a low drone")),
])
B("ఇంకో లెక్క ప్రకారం... పదహారో శతాబ్దం నుంచి పంతొమ్మిదో శతాబ్దం వరకు, శిఖరం కొద్ది కొద్దిగా కూలింది.",
  "Inko lekka prakaaram... padhahaaro shathaabdham nunchi panthommidho shathaabdham varaku, shikharam koddhi koddhigaa koolindhi.", 5, [
    S("the old tower losing stones over centuries, shown as layers of time", "a slow decline",
      "a few blocks fallen at each stage, grass growing on the ruins, the jagamohana unchanged",
      "wide shot, 28 mm lens", L="soft grey light", G=G_ARCH, motion="pan_left"),
])
B("అసలు అది పూర్తిగా కట్టబడిందో లేదో కూడా... ఇప్పటికీ ఖచ్చితంగా ఎవరికీ తెలియదు.",
  "Asalu adhi poorthigaa kattabadindho ledho kooda... ippatikee khachchithamgaa evarikee theliyadhu.", 5, [
    S("an unfinished temple tower with scaffolding left at the top, mist around it", "an open question",
      "empty scaffolds, ropes hanging, no workers, mist", "wide shot, 28 mm lens", W=DAWNMIST, L="soft grey light"),
])
B("ఏమైనా... పద్దెనిమిది వందల ముప్పై ఏడు నాటికి ఆ శిఖరం చాలా వరకు కూలిపోయింది.",
  "Emainaa... paddhenimidhi vandala muppai edu naatiki aa shikharam chaalaa varaku koolipoyindhi.", 5, [
    S("the great Konark tower collapsing in a storm of dust", "the moment of the fall",
      "huge blocks falling, dust clouds rising, the jagamohana standing firm in front", "wide shot, 24 mm lens",
      W=STORM, L=DRAMA, label="1837", hero=True, v=(
        "the tall tower stands against a stormy sky.",
        "its upper tiers break and slide down in a roar of dust.",
        "the dust settles; the jagamohana still stands in front.",
        "static wide shot, slight shake",
        "real falling stone and dust; the front hall stays whole",
        "a thunderous rumble, then wind")),
], reveal=True)
B("పద్దెనిమిది వందల నలభై ఎనిమిదిలో... మిగిలిన చివరి ముక్క కూడా పడిపోయింది.",
  "Paddhenimidhi vandala nalabhai enimidhilo... migilina chivari mukka kooda padipoyindhi.", 5, [
    S("the last fragment of the tower stump crumbling, viewed through settling dust", "nothing left",
      "a broken wall section falling, carved blocks on the ground", "medium wide shot, 35 mm lens", Sx=COLONIAL,
      L="grey overcast light", G=G_ARCH),
])
B("ఇప్పుడు మిగిలింది జగమోహనం ఒక్కటే. అది కూడా పగుళ్లతో ప్రమాదంలో ఉంది.",
  "Ippudu migilindhi Jagamohanam okkate. Adhi kooda pagullatho pramaadhamlo undhi.", 5, [
    S("the lonely jagamohana among heaps of fallen stone around 1900", "the last survivor",
      "cracks in the walls, fallen blocks everywhere, sand drifting", "wide shot, 24 mm lens", Sx=COLONIAL, G=G_ARCH),
])
B("అప్పుడు బ్రిటిష్ ప్రభుత్వం... ఎవరూ ఊహించని ఒక పని చేసింది.",
  "Appudu British prabhuthvam... evaroo oohinchani oka pani chesindhi.", 5, [
    S("colonial officials and an engineer inspecting the cracked jagamohana", "a decision being made",
      "plans spread on a wooden table, a theodolite, Odia workers waiting", "medium wide shot, 35 mm lens",
      P=OFFICIAL, Sx=COLONIAL, G=G_ARCH, motion="pan_right"),
])
B("బిషన్ స్వరూప్ అనే ఇంజనీర్ ఇచ్చిన రిపోర్టు... ఈ ప్లాన్‌కు దారి తీసింది.",
  "Bishan Swaroop ane engineer ichchina report... ee plan ku dhaari theesindhi.", 5, [
    S("a handwritten 1900s engineering report and drawings of the temple hall", "the engineer's report on the desk",
      "ink cross-sections of the jagamohana, a brass inkwell, a pith helmet on the desk",
      "top-down close-up, 50 mm lens", P=NOBODY, Sx="a colonial office tent at Konark", L="soft lamp light",
      G=G_ARCH),
])
B("పంతొమ్మిది వందల మూడులో... బెంగాల్ లెఫ్టినెంట్ గవర్నర్ బోర్డిలాన్ ఆదేశం ఇచ్చారు.",
  "Panthommidhi vandala moodulo... Bengal Lieutenant Governor Bourdillon aadhesham ichchaaru.", 5, [
    S("an official order being stamped with a wax seal on a desk", "the official order of 1903",
      "a red wax seal, an official letter, a quill pen", "extreme close-up, 85 mm lens",
      P="a colonial official's hand in a white sleeve, no face", Sx="a colonial office", L="soft window light",
      G=G_ARCH, label="1903"),
])
B("జగమోహనం తలుపులన్నీ మూసేసి... లోపలంతా ఇసుకతో నింపేయండి!",
  "Jagamohanam thalupulanni moosesi... lopalanthaa isukatho nimpeyandi!", 5, [
    S("workers pouring baskets of river sand into the great hall through an opening in the roof",
      "the hall being filled", "streams of sand pouring down inside, dust, a ladder, ropes", "high-angle shot, 28 mm",
      P="Odia labourers in dhotis and turbans pouring head-baskets of sand", Sx=HALL, L=DRAMA, G=G_ARCH,
      hero=True, v=(
        "workers on the roof tip baskets of sand into a dark opening.",
        "streams of sand pour down into the vast hall below.",
        "the sand rises into a slope against the carved walls.",
        "high-angle shot looking down",
        "real falling sand and dust; the walls stay solid",
        "hissing sand, voices, wind")),
], reveal=True)
B("గోడలు కూలకుండా... లోపలి ఇసుక ఒక పెద్ద సపోర్ట్‌లా ఆపుతుందని వాళ్ల ఆలోచన.",
  "Godalu koolakundaa... lopali isuka oka pedda support laa aaputhundhani vaalla aalochana.", 5, [
    S("a cross-section diagram-like view of the hall: sand inside pushing out against the walls", "the engineers' idea made visible",
      "arrows of force drawn in light, walls held up by the sand", "side cross-section, 35 mm lens",
      Sx=HALL, L=DRAMA, motion="zoom_out"),
])
B("ఆ రోజు మూసిన తలుపులు... వందేళ్లకు పైగా అలాగే మూతబడి ఉన్నాయి.",
  "Aa roju moosina thalupulu... vandhellaku paigaa alaage moothabadi unnaayi.", 5, [
    S("a sealed carved doorway of the jagamohana over the decades, moss and time passing", "a century sealed",
      "stone blocks in the doorway, moss growing, seasons changing", "medium shot, 35 mm lens",
      W="seasons changing from monsoon to dry", L=SUN, v=(
        "the sealed doorway stands in bright sun.",
        "time speeds up: clouds race, rain falls, moss creeps across the stones.",
        "it returns to sun, older and darker.",
        "static locked-off shot, time-lapse",
        "only light, rain and moss change; the stones stay in shape",
        "a ticking clock, rain, wind")),
])

# ================================================================ 6 TODAY AND THE ANSWER
CUR.update(P=WORKERS, S=MODERN, W=CLEAR, L=SUN, G=G_WARM)
B("వందేళ్లకు పైగా గడిచాక... ఆ ఇసుకను తీసేయాలని ఏ ఎస్ ఐ నిర్ణయించింది.",
  "Vandhellaku paigaa gadichaaka... aa isukanu theeseyaalani A S I nirnayinchindhi.", 6, [
    S("conservation experts studying the jagamohana with modern instruments", "a new chapter",
      "a laser scanner on a tripod, laptops, a steel scaffold platform against the stone", "medium shot, 35 mm lens",
      label="ASI"),
])
B("రెండు వేల ఇరవై రెండు సెప్టెంబర్‌లో... ఇసుకను బయటికి తీయడం మొదలుపెట్టారు.",
  "Rendu vela iravai rendu September lo... isukanu bayatiki theeyadam modhalupettaaru.", 6, [
    S("workers removing sand from inside the hall through a small opening, with a trolley", "the sand coming out",
      "a narrow tunnel opening, a small rail trolley full of sand, lamps", "medium shot, 35 mm lens",
      Sx="the sealed hall of the Konark temple with a narrow work opening and a steel platform", L=DRAMA,
      label="2022", v=(
        "a small trolley of sand rolls out of a narrow opening in the stone.",
        "a worker in a hard hat tips it onto a pile.",
        "the empty trolley rolls back into the dark opening.",
        "static medium shot",
        "real sand and trolley motion; the stone stays solid",
        "rolling wheels, sand pouring")),
])
B("ఐ ఐ టీ మద్రాస్ ఆ ఇసుకను పరీక్షించి... తీయడం సురక్షితమే అని చెప్పిందట.",
  "I I T Madras aa isukanu pareekshinchi... theeyadam surakshithame ani cheppindhata.", 6, [
    S("a scientist examining sand samples in glass jars in a laboratory", "testing the sand",
      "labelled sample jars, a microscope, a sieve", "close-up, 50 mm lens",
      P="an Indian scientist in a white lab coat, seen from the side", Sx="a modern university laboratory",
      L="clean white lab light"),
])
B("మొత్తం ఇసుక బయటికి తీయడానికి... దాదాపు మూడేళ్లు పడుతుందని ఒక అంచనా.",
  "Motham isuka bayatiki theeyadaaniki... dhaadhaapu moodellu paduthundhani oka anchanaa.", 6, [
    S("a growing pile of pale sand beside the temple with a small conveyor belt", "slow patient work",
      "the conveyor carrying sand out, workers with shovels, the stone wall beside", "wide shot, 28 mm lens",
      label="3 YEARS?", motion="pan_right"),
])
B("కానీ కొందరు నిపుణులు మాత్రం... ఈ పని ప్రమాదకరం అని హెచ్చరిస్తున్నారు.",
  "Kaani kondharu nipunulu maathram... ee pani pramaadhakaram ani heccharisthunnaaru.", 6, [
    S("a crack in the jagamohana wall with a crack-monitoring gauge fixed across it", "a warning sign of danger",
      "a small steel gauge over the crack, weathered carved stone", "extreme close-up, 85 mm lens",
      P=NOBODY, Sx=TEMPLE, G=G_MYST),
])
B("ఆ ఇసుక వెనక లోపల ఏముందో... ప్రపంచం మొత్తం ఎదురుచూస్తోంది.",
  "Aa isuka venaka lopala emundho... prapancham motham edhurucchoosthondhi.", 6, [
    S("a torch beam moving through the dark sand-filled hall, revealing a carved wall above the sand",
      "a first glimpse inside", "a beam of light on carvings untouched for a century, dust floating",
      "slow push in, 35 mm lens", P=NOBODY, Sx=HALL, L="a single torch beam in darkness", G=G_MYST,
      hero=True, v=(
        "darkness; a torch beam switches on inside the sand-filled hall.",
        "the beam sweeps across the sand slope and up the wall.",
        "it stops on a carved figure hidden for over a hundred years.",
        "slow push in",
        "only the light beam and floating dust move",
        "breathing, an eerie drone")),
], reveal=True)
B("పంతొమ్మిది వందల ఎనభై నాలుగులో... యునెస్కో దీన్ని ప్రపంచ వారసత్వ సంపదగా ప్రకటించింది.",
  "Panthommidhi vandala enabhai naalugulo... UNESCO dheenni prapancha vaarasathva sampadhagaa prakatinchindhi.", 6, [
    S("the Konark temple at golden hour with visitors on the lawn", "a world treasure",
      "the jagamohana glowing, wheels in warm light, families walking", "wide shot, 24 mm lens",
      P=DEVOTEES, Sx=TEMPLE, L=GOLD, label="UNESCO 1984", motion="pan_right"),
])
B("మీ జేబులోని పది రూపాయల నోటు వెనక చూడండి... అక్కడ ఉన్నది ఈ కోణార్క్ గుడే!",
  "Mee jebuloni padhi roopaayala notu venaka choodandi... akkada unnadhi ee Konark gude!", 6, [
    S("a hand holding an Indian banknote with a carving of a sun temple chariot printed on it", "a link to today",
      "a chocolate-brown note, a stylised temple chariot print, blurred market behind", "close-up, 50 mm lens",
      P="an Indian man's hand, no face", Sx="a busy Indian market street", L=SUN,
      avoid="readable text, numbers, RBI logo, portrait of any person"),
], search="Konark Sun Temple")
B("రెండు వేల ఇరవై మూడు జీ ట్వంటీ సదస్సులో... ప్రపంచ నాయకుల వెనక నిలిచింది ఈ చక్రమే.",
  "Rendu vela iravai moodu G Twenty sadhassulo... prapancha naayakula venaka nilichindhi ee chakrame.", 6, [
    S("a giant replica of the Konark wheel as a backdrop in a grand modern conference hall", "a global stage",
      "the wheel glowing on a stage, a red carpet, empty chairs, soft spotlights", "wide shot, 24 mm lens",
      P=NOBODY, Sx="a grand modern convention centre hall in New Delhi", L="soft stage spotlights",
      avoid="any recognisable person, flags with text, logos, readable text", label="G20"),
], search="Konark wheel")
B("ఇప్పుడు మొదటి ప్రశ్నకు సమాధానం... నిజంగా అయస్కాంతం ఓడల్ని లాగిందా?",
  "Ippudu modhati prashnaku samaadhaanam... nijamgaa ayaskaantham odalni laagindhaa?", 6, [
    S("a ship sailing calmly past the Konark coast at sunrise", "the question again",
      "calm sea, a wooden ship with sails, the temple on the shore", "wide shot, 35 mm lens",
      P=NOBODY, Sx=SHORE, W=SEAAIR, L=DAWN),
])
B("లేదు. దానికి ఒక్క రుజువు కూడా లేదు. అది నావికుల జానపద కథ మాత్రమే.",
  "Ledhu. Dhaaniki okka rujuvu kooda ledhu. Adhi naavikula jaanapadha katha maathrame.", 6, [
    S("the compass on a ship's deck pointing steadily north, calm sea beyond", "the calm answer revealed",
      "a brass compass needle still, sunlight on the glass", "close-up, 50 mm lens",
      P=NOBODY, Sx="the deck of a wooden ship off the Odisha coast", L=SUN),
])
B("కానీ అసలు అద్భుతం ఇదే... ఎనిమిది వందల ఏళ్ల క్రితం రాతితో సమయం చెప్పిన చక్రాలు.",
  "Kaani asalu adbhutham idhe... enimidhi vandala ella kritham raathitho samayam cheppina chakraalu.", 6, [
    S("a Konark wheel at sunset, the axle shadow falling on a spoke", "the true wonder",
      "golden light, the shadow line sharp, carvings glowing", "frontal shot, 50 mm lens",
      P=NOBODY, Sx=WHEEL, L=GOLD, v=(
        "the shadow of the axle lies on a spoke in golden light.",
        "it slides slowly to the next spoke as the sun sets.",
        "the light fades to a deep orange glow on the stone.",
        "static, slow push in",
        "only light and shadow move",
        "evening birds, a soft flute")),
])
B("ఒక్క ప్రశ్న మాత్రం మిగిలే ఉంది... ఆ పెద్ద శిఖరం అసలు ఎప్పుడైనా పూర్తయిందా?",
  "Okka prashna maathram migile undhi... aa pedda shikharam asalu eppudainaa poorthayindhaa?", 6, [
    S("a faint ghostly outline of the lost tower rising above the real temple at dusk", "an open mystery",
      "the outline drawn in mist and light, the real jagamohana solid below", "wide shot, 24 mm lens",
      P=NOBODY, Sx=TEMPLE, W=DAWNMIST, L="dusk, violet sky", G=G_MYST, hero=True, v=(
        "the temple stands at dusk with mist around it.",
        "a ghostly outline of the tall tower slowly forms above it in the mist.",
        "it fades away again, leaving only the real temple.",
        "slow drone pull back",
        "the real temple stays solid; only mist and light change",
        "wind, a haunting choir")),
])
B("మీరేమంటారు? ఆ శిఖరం ఎందుకు కూలింది? మీ ఆలోచన కామెంట్‌లో చెప్పండి.",
  "Meeremantaaru? Aa shikharam endhuku koolindhi? Mee aalochana comment lo cheppandi.", 6, [
    S("an elderly priest sitting quietly on the temple steps at dusk, lamp beside him", "a calm moment of thought",
      "a brass lamp, the stone wheel behind him, the sea glinting far away", "wide shot, 35 mm lens",
      P="an elderly Odia priest in a white dhoti with sandal tilak and a shawl", Sx=TEMPLE, L=GOLD,
      motion="zoom_out"),
])
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("the Konark temple at night under the Milky Way, oil lamps glowing along the plinth", "a closing image",
      "stars over the jagamohana, lamp glow on the stone wheels", "static wide shot, 20 mm lens",
      P=NOBODY, Sx=TEMPLE, W="clear night", L="starlight and warm lamp glow", G="deep blue night with warm lights",
      motion="zoom_out"),
])

board = {
    "topic": "Konark Sun Temple: stone chariot, sundial wheels and the magnet legend",
    "angle": "the 1250 stone chariot of the Sun: did a magnet pull ships, why did the tower fall, why is it full of sand",
    "title": "ఈ గుడి ఓడల్ని లాగేసిందా?! | Konark Sun Temple's Magnet Mystery",
    "thumbnail_text": "ఓడల్ని లాగిన గుడి?!",
    "thumbnail_visual": "the dark Konark Sun Temple on a stormy shore at night, a faint blue glow pulsing on its top, "
                        "a wooden sailing ship tilting toward the beach in the foreground, a red arrow from the glow "
                        "to the ship, eerie and suspicious mood",
    "thumbnail_variants": [
        {"text": "ఈ చక్రం టైమ్ చెబుతుందా?",
         "visual": "a giant carved Konark stone wheel lit by a hard sunbeam, the axle's shadow falling on a spoke like "
                   "a clock hand, a red circle on the shadow"},
        {"text": "120 ఏళ్లుగా లోపల ఇసుక!",
         "visual": "a cut-away of the Konark jagamohana packed with glowing golden sand, a torch beam hitting a hidden "
                   "carving inside, a red arrow pointing at the sand"},
    ],
    "description": [
        "ఒడిశాలోని కోణార్క్ సూర్య దేవాలయం గురించి ఒక కథ ఉంది: దాని శిఖరం మీద ఉన్న అయస్కాంతం సముద్రంలో ఓడల్ని "
        "లాగేదట! పన్నెండు వందల యాభై ప్రాంతంలో తూర్పు గంగ రాజు మొదటి నరసింహ దేవుడు కట్టించిన ఈ రాతి రథం, "
        "ఇరవై నాలుగు చక్రాలు, ఏడు గుర్రాలు, సూర్య గడియారాల్లాంటి చక్రాల అసలు కథ ఈ వీడియోలో.",
        "సాంబుడి పురాణ కథ, ధర్మపదుడి త్యాగం, బ్లాక్ పగోడా పేరు, కూలిన శిఖరం, పంతొమ్మిది వందల మూడులో బ్రిటిష్ వాళ్లు "
        "జగమోహనాన్ని ఇసుకతో నింపిన రహస్యం, ఈనాటి ఏ ఎస్ ఐ పని వరకు పూర్తి వివరాలు.",
        "The Konark Sun Temple in Odisha, built around 1250 CE by King Narasimhadeva I of the Eastern Ganga dynasty, "
        "is a giant stone chariot of the Sun god with 24 carved wheels and seven horses. We separate legend from "
        "fact: the lodestone that supposedly pulled ships (no historical record), the Dharmapada story, the "
        "sundial-like wheels, the 'Black Pagoda' name used by European sailors by 1676, the collapse of the "
        "estimated 229-foot tower, the 1903 sand filling of the jagamohana and the ASI's sand removal that began in "
        "2022. A UNESCO World Heritage Site since 1984.",
    ],
    "tags": ["Konark Sun Temple", "Konark", "Konark temple mystery", "Konark wheel", "Black Pagoda", "Sun temple",
             "Odisha temples", "Narasimhadeva", "Konark magnet", "Dharmapada", "UNESCO World Heritage",
             "Telugu facts", "Telugu mystery", "Telugu documentary", "Indian temple architecture"],
    "chapters": ["ఓడల్ని లాగిన గుడి?", "సూర్యుడి కోసం ఒక రాజు", "రాతి రథం, సూర్య గడియారం", "ధర్మపదుడి కథ",
                 "బ్లాక్ పగోడా, అయస్కాంతం", "కూలిన శిఖరం, 1903", "ఇసుక రహస్యం, సమాధానం"],
    "sources": [
        {"title": "UNESCO World Heritage List 246: Sun Temple, Konârak", "url": "https://whc.unesco.org/en/list/246/"},
        {"title": "Konark Sun Temple - Wikipedia", "url": "https://en.wikipedia.org/wiki/Konark_Sun_Temple"},
        {"title": "Jagamohana - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jagamohana"},
        {"title": "Dharmapada (person) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Dharmapada_(person)"},
        {"title": "Sun Temple (Surya Deula) - Britannica", "url": "https://www.britannica.com/place/Surya-Deula"},
        {"title": "Konark Sun Temple - World History Encyclopedia", "url": "https://www.worldhistory.org/Konark_Sun_Temple"},
        {"title": "Wheel, Konarak Sun Temple - World History Encyclopedia", "url": "https://worldhistory.org/image/5270"},
        {"title": "Konark Sun Temple: A Unique Marriage of Form and Concept - Sahapedia",
         "url": "https://sahapedia.org/konark-sun-temple-unique-marriage-of-form-and-concept"},
        {"title": "Konark Sun Temple, Puri - Odiapedia", "url": "https://odiapedia.com/temples/konark-sun-temple"},
        {"title": "This sea-side Indian temple could pull ships towards its shores - OrissaPOST",
         "url": "https://www.orissapost.com/this-sea-side-indian-temple-could-pull-ships-towards-its-shores"},
        {"title": "ASI starts removing sand from Konark temple's Jagamohana - ThePrint",
         "url": "https://theprint.in/india/asi-starts-removing-sand-from-konark-temples-jagamohana-for-better-"
                "conservation/1121476"},
        {"title": "Konark Wheel shines at G-20 Summit venue - Drishti IAS",
         "url": "https://www.drishtiias.com/daily-updates/daily-news-analysis/konark-wheel-shines-at-g-20-summit-venue"},
        {"title": "Rupees ten - RBI", "url": "https://paisaboltahai.rbi.org.in/rupees-ten.aspx"},
        {"title": "Wrong information on Konark legend in CBSE book flayed - Daily Pioneer",
         "url": "https://www.dailypioneer.com/2014/india/wrong-information-on-konark--legend-in-cbse-book-flayed.html"},
    ],
    "music_mood": "temple",
    "characters": {},
    "clip_board": "konark",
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

# shorts: the magnet legend and the Dharmapada legend, each 35-50 s
mg = next(i for i, b in enumerate(beats) if b["narration"].startswith("కథ ప్రకారం గుడి"))
dp = next(i for i, b in enumerate(beats) if b["narration"].startswith("పని చివరికి"))
board["shorts"] = [
    {"from": mg, "to": mg + 6, "title": "ఓడల్ని లాగిన గుడి?! | Konark's magnet legend"},
    {"from": dp, "to": dp + 7, "title": "12 ఏళ్ల పిల్లాడు పూర్తి చేసిన గుడి! | The Dharmapada legend"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "konark.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words (~{words / 1.56 / 60:.1f} min), {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero)")
