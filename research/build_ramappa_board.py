"""Builds boards/queue/ramappa.json: Ramappa (Kakatiya Rudreshwara) Temple, Telangana: the floating bricks.

Queued script (owner 2026-11-30): the college GPU makes its clips in the weekly session; the evening Phase 0 releases
it as boards/<date>.json (it keeps "clip_board": "ramappa").
    python3.13 research/build_ramappa_board.py [queue_order]
    python3.13 research/audits/audit_ramappa.py      # proof table (2026-12-17)
    python3.13 research/audits/extend_ramappa.py     # +41 beats to 1,406 words for the Kiran voice (2026-12-18)
A rebuild must run all three in this order: the audit and the extension edit the built board in place.

Facts: Wikipedia, the photo archives (Wikimedia, Met, AIC) and OpenStreetMap were unreachable from the writing session
(2026-12-01), so every fact comes from web-search results (UNESCO WHC 1570, indianculture.gov.in, Telangana Tourism,
Telangana Today, ThePrint, Drishti IAS, Triveni Journal, Wikipedia via search snippets; listed in the board).
Disputed points are told as disputed: the sculptor Ramappa is NOT named in the 1213 inscription; the Marco Polo
"brightest star" line is told as an unproven popular claim; the sandbox fill recipe varies by source (said as
"sources say"). Map coordinates are the well-known town positions (Nominatim blocked). No real photos were picked
(archives blocked): every shot is a detailed AI still; the beat-level `search` stays as the render-time fallback.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1

# ---------------------------------------------------------------- shared look
TEMPLE = ("the Ramappa (Rudreshwara) Temple at Palampet, Telangana: a 13th-century Kakatiya-style Shiva temple of "
          "reddish-brown sandstone on a raised star-shaped platform, a stepped pyramidal brick vimana (tower) above "
          "the sanctum, a pillared mandapa with a sloping stone eave, black basalt bracket figures under the eave, "
          "green lawns and an outer compound, low wooded hills behind")
HALL = ("inside the mandapa of the Ramappa temple: black basalt pillars polished to a mirror shine, lathe-turned "
        "rings and dense carved friezes of dancers and musicians, a carved stone ceiling, dim and cool")
VIMANA = ("the stepped pyramidal vimana of the Ramappa temple: horizontal tiers of pale, porous, lightweight brick "
          "rising over the stone sanctum, small carved niches on each tier")
BRACKET = ("the eave of the Ramappa temple: slender black basalt bracket figures (madanikas) leaning out from the "
           "pillar tops under the sloping stone eave, each a dancer or musician, glossy dark stone")
FOUND = ("a 13th-century temple construction site on the Deccan plateau: a deep rectangular foundation pit, earthen "
         "ramps, baskets of sand, stacked sandstone blocks, wooden scaffolds and a timber crane")
KILN = ("a 13th-century Telangana brick kiln yard: open clay pits, heaps of chaff and wood shavings, rows of drying "
        "mud bricks, a smoking domed brick kiln, palm trees")
LAKE = ("Ramappa Lake: a wide calm man-made lake ringed by green wooded hills and an earthen bund, near Palampet, "
        "Mulugu district, Telangana")
COURT = ("the 13th-century Kakatiya royal court at Warangal: carved stone pillars, silk canopies, brass oil lamps, "
         "a raised throne platform, a great stone gateway (torana) visible outside")
FORT = ("the walled Kakatiya city of Warangal in the 14th century: circular stone and earthen walls, a moat, "
        "carved stone gateways (Kakatiya kala thoranam), smoke from siege fires")
LAB = "a simple 20th-century government laboratory in Hyderabad: wooden benches, glass beakers, a brass balance"
MEET = "a large modern international conference hall with delegates' desks and a big video screen, 2021"

DEVOTEES = ("Telugu devotees: men in white dhoti and shirt with vibhuti and kumkum, women in cotton sarees with "
            "jasmine in their hair, children, an elderly couple")
MASONS = ("13th-century Telugu stonemasons and labourers: lean bare-chested men in knee-length off-white dhotis and "
          "cloth turbans, iron chisels, wooden mallets, women carrying head-baskets of sand in plain cotton sarees")
SCULPTOR = ("a 13th-century master sculptor in his 50s: grey beard, white cloth turban, plain off-white dhoti, "
            "a sacred thread, calloused hands holding a fine chisel")
GENERAL = ("a 13th-century Kakatiya army general in his 40s: thick moustache, red cloth turban with a gold band, "
           "quilted cotton armour over a silk dhoti, a long sword, gold earrings, vibhuti on the forehead")
KING = ("a 13th-century Kakatiya king in his 40s: tall gold crown-cap, pearl necklaces, rich silk dhoti and "
        "angavastram, seated on a stone throne, courtiers in turbans around him")
DANCER = ("a 13th-century Telangana dancer: dark-skinned young woman in a short silk dhoti and jewelled bodice, "
          "anklets, armlets, a tall jewelled hair-knot, poised in a dance pose")
PERINI = ("male Perini dancers: muscular men bare-chested in white dhotis tied high, red sashes, ankle bells, "
          "vibhuti and kumkum, dancing to drums")
SOLDIERS = ("14th-century soldiers of the Kakatiya army: quilted cotton armour, cloth turbans, spears, shields "
            "and bows; no faces in close-up")
SCHOLAR = ("an elderly Indian scholar in a white kurta and spectacles with a cloth bag of files, beside a younger "
           "colleague in a checked shirt, both seen from behind or in profile")
NOBODY = "no people visible"

CLEAR = "clear weather, deep blue sky, a few white clouds"
HAZE = "hot dry haze, pale sky"
STILLAIR = "still air indoors"
STORM = "dark storm clouds, wind, dust"
MONSOON = "monsoon clouds, a light drizzle, wet stone"

SUN = "warm late-afternoon sunlight, crisp long shadows"
SHAFT = "a single shaft of daylight from the open side of the mandapa, deep shadows, dust in the beam"
LAMP = "warm golden oil-lamp light only, deep shadows"
GOLD = "golden-hour light, long shadows, glowing rim light"
NIGHT = "night: warm torch and lamp light against deep blue-black"
DRAMA = "harsh dramatic side light, high contrast"

G_WARM = "warm ochre, terracotta and stone tones, gentle contrast"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"
G_ARCH = "slightly desaturated period tones, soft film grain"

TEMPLE_AVOID = ("tall painted modern gopuram, white-washed tower, marble, tiles, tube lights, plastic, phones, "
                "North Indian shikhara, English text")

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


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Ramappa temple"):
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


RAM, MUL, WGL, HYD, DEL = [79.9430, 18.2593], [79.9390, 18.1920], [79.5941, 17.9689], [78.4867, 17.3850], \
    [77.2090, 28.6139]

BRICK_FLOAT = ("a single pale porous brick floating on the surface of clear water in a large copper vessel, tiny "
               "air pores visible all over the brick, gentle ripples around it")

# ================================================================ 0 HOOK
CUR.update(S=TEMPLE, W=STILLAIR, L=SHAFT, G=G_MYST)
B("ఒక ఇటుకను నీళ్లలో వేశారు... అది మునగలేదు. తేలుతూనే ఉంది!",
  "Oka itukanu neellalo veshaaru... adi munagaledu. Theluthoone undi!", 0, [
    S("a pale porous temple brick dropped into a copper vessel of water, refusing to sink",
      "the brick bobbing back up to the surface after the splash, water drops in the air",
      "tiny air pores on the brick, ripples spreading, a dark stone temple wall blurred behind",
      "low close-up at water level, 50 mm lens, the brick in the centre of frame",
      Sx="a dim stone courtyard of an ancient Telangana temple, a big copper water vessel on the floor",
      label="FLOATING BRICK", hero=True, v=(
        "a pale brick falls from the top of the frame into the copper vessel with a splash.",
        "it dips under for a moment, then rises back up to the surface.",
        "it floats calmly, turning slowly as the ripples spread to the edges.",
        "static low close-up, slight push in",
        "real water physics: splash, ripples, the brick floats high on the surface like a sponge",
        "a splash, then an eerie low drone")),
])
B("అలాంటి వేలాది ఇటుకలతో... ఎనిమిది వందల ఏళ్ల క్రితం ఒక గుడి గోపురం కట్టారు.",
  "Alaanti velaadi itukalatho... enimidi vandala ella kritham oka gudi gopuram kattaaru.", 0, [
    S("the stepped brick vimana of the Ramappa temple rising against the sky",
      "the tower glowing, its pale porous bricks catching the light",
      "horizontal tiers of brick, small niches, the sandstone sanctum below",
      "low-angle wide shot, 24 mm lens", Sx=VIMANA, W=CLEAR, L=GOLD, G=G_WARM, v=(
        "the camera starts at the stone base of the sanctum.",
        "it tilts slowly up the tiers of pale brick of the tower.",
        "it reaches the top of the tower against a glowing sky.",
        "slow tilt up from base to top",
        "nothing moves except the camera and a few birds",
        "evening birds, a low drone")),
])
B("ఆ గోపురం బరువెంత? దాని కింద ఉన్నది మామూలు నేల కాదు... ఇసుక!",
  "Aa gopuram baruventha? Daani kinda unnadi maamoolu nela kaadu... isuka!", 0, [
    S("a cut-away view of a temple standing on a deep box of packed sand under the ground",
      "a mysterious reveal of what lies beneath the temple",
      "layers of soil, a deep rectangle of golden sand, the temple's stone base resting on it",
      "side cross-section view, 35 mm lens, temple above and sand box below", Sx=FOUND, G=G_MYST,
      label="ఇసుక పునాది?", motion="zoom_out"),
])
B("ఇసుక మీద గుడి కడితే కూలిపోదా? కానీ ఇది ఎనిమిది వందల ఏళ్లుగా నిలబడే ఉంది.",
  "Isuka meedha gudi kadithe koolipodhaa? Kaani idhi enimidhi vandala ellugaa nilabade undhi.", 0, [
    S("a child's sandcastle crumbling beside the solid ancient Ramappa temple platform", "a striking contrast",
      "a sandcastle collapsing in the foreground, the stone platform sharp behind it", "low close-up, 35 mm lens",
      P=NOBODY, Sx=TEMPLE, W=CLEAR, L=SUN, G=G_WARM, motion="zoom_out"),
])
B("భూకంపాలు, యుద్ధాలు వచ్చాయి... అయినా ఈ గుడి ఇంకా ఎలా నిలబడి ఉంది?",
  "Bhookampaalu, yuddhaalu vachchaayi... ainaa ee gudi inkaa ela nilabadi undi?", 0, [
    S("the Ramappa temple standing firm while the ground cracks around it in an earthquake",
      "dust rising from cracks in the earth, the temple unmoved", "cracks in the lawn, dust clouds, falling leaves",
      "wide shot, 28 mm lens", W=STORM, L=DRAMA, G=G_MYST, hero=True, v=(
        "the ground in front of the temple starts to shake; dust rises.",
        "a crack runs across the earth toward the temple platform.",
        "the dust settles and the temple stands perfectly whole.",
        "handheld shake, then steady",
        "the ground and dust move; the temple itself stays solid and unbroken",
        "a deep rumble, then silence")),
])
B("ఈ ఇటుకలు ఎలా తేలుతున్నాయి? ఆ రహస్యం... ఈ వీడియో చివర్లో మీకే తెలుస్తుంది.",
  "Ee itukalu ela theluthunnaayi? Aa rahasyam... ee video chivarlo meeke thelusthundi.", 0, [
    S("the Ramappa temple at dusk with a faint golden glow around its brick tower",
      "an eerie moment: the tower seems to glow from inside", "the star-shaped platform, lawns, low hills",
      "drone slowly circling at 60 m, 24 mm lens", W=CLEAR, L="dusk, the sky fading from orange to indigo",
      motion="pan_left", v=(
        "the drone circles the temple slowly at dusk.",
        "a soft golden light seems to rise along the brick tower.",
        "the first stars appear above the hills.",
        "slow orbit to the left",
        "only the light and the sky change; the temple stays solid",
        "a soft flute, crickets")),
])
B("ఇది కట్టుకథ కాదు. యునెస్కో రికార్డులోనే... ఈ తేలే ఇటుకల గురించి రాసి ఉంది.",
  "Idi kattukatha kaadu. UNESCO recordlone... ee thele itukala gurinchi raasi undi.", 0,
  scene={"type": "document", "fact": {
      "title": "Kakatiya Rudreshwara (Ramappa) Temple, Telangana", "source": "UNESCO World Heritage Centre, "
      "property 1570", "headline": "'FLOATING BRICKS'",
      "paragraphs": [
          "Kakatiya Rudreshwara (Ramappa) Temple, Telangana",
          "a pyramidal Vimana (horizontally stepped tower) made of lightweight porous bricks, so-called 'floating "
          "bricks', which reduced the weight of the roof structures"],
      "highlight": ["lightweight porous bricks, so-called 'floating bricks'"]}},
  visual="document: UNESCO description of Ramappa's floating bricks", search="Ramappa temple vimana")
B("ఈ గుడి ఉన్నది మన తెలంగాణలోనే... ములుగు జిల్లా, పాలంపేట గ్రామంలో.",
  "Ee gudi unnadi mana Telangana lone... Mulugu jilla, Paalampeta graamamlo.", 0,
  scene={"type": "map", "map": {"pins": [{"lonlat": RAM, "label": "రామప్ప", "at": 1.5},
                                         {"lonlat": WGL, "label": "వరంగల్", "at": 3.0},
                                         {"lonlat": HYD, "label": "హైదరాబాద్", "at": 4.5}],
                                "routes": [{"from": HYD, "to": RAM, "at": 5.0, "color": "#38BDF8", "dashed": True}],
                                "focus": [[78.20, 17.10], [80.30, 18.60]]}},
  visual="map: Ramappa at Palampet near Mulugu, about 66 km from Warangal")
B("వరంగల్ నుంచి దాదాపు అరవై ఆరు కిలోమీటర్లు... పచ్చని కొండల మధ్య.",
  "Warangal nunchi daadaapu aravai aaru kilometerlu... pachchani kondala madhya.", 0, [
    S("a country road through green wooded hills and paddy fields leading to Palampet",
      "a calm morning arrival, the temple's tower peeking above trees in the distance",
      "palm trees, paddy fields, a bullock cart, red-earth road", "wide aerial shot, 24 mm lens",
      Sx="the green Mulugu countryside of Telangana: paddy fields, palms, low forested hills, a red-earth road",
      P="a farmer in a white dhoti and turban walking with a bullock cart", L=SUN, G=G_WARM, motion="pan_right"),
])

# ================================================================ 1 THE KAKATIYAS
CUR.update(P=KING, S=COURT, W=STILLAIR, L=LAMP, G=G_EPIC)
B("కానీ ఈ కథ మొదలయ్యేది... పన్నెండు వందల పదమూడులో, కాకతీయుల రాజ్యంలో.",
  "Kaani ee katha modalayyedi... pannendu vandala padamoodulo, Kaakatheeyula raajyamlo.", 1, [
    S("a grand Kakatiya royal court in Warangal in the year 1213", "the king listening as a general bows",
      "brass lamps, silk canopies, carved pillars, the stone gateway seen through the door",
      "wide symmetrical shot, 28 mm lens", label="1213", G=G_ARCH, motion="zoom_in"),
], search="Kakatiya dynasty")
B("అప్పుడు ఓరుగల్లు, అంటే వరంగల్‌ను... గణపతి దేవుడు అనే రాజు పాలిస్తున్నాడు.",
  "Appudu Orugallu, ante Warangal nu... Ganapathi Devudu ane raaju paalisthunnaadu.", 1, [
    S("a Kakatiya king seated on a stone throne, a strong calm face", "a moment of royal authority",
      "gold crown-cap, pearl necklaces, a sword across his lap, courtiers bowing",
      "medium low-angle shot, 50 mm lens", motion="zoom_in"),
], search="Kakatiya dynasty")
B("ఈ గణపతి దేవుడి కూతురే... తర్వాత రాజ్యాన్ని ఏలిన వీరనారి రుద్రమదేవి.",
  "Ee Ganapathi Devudi koothure... tharvaatha raajyaanni elina veeranaari Rudhramadhevi.", 1, [
    S("a young Kakatiya princess in armour on horseback at the stone gateway of Warangal", "a proud ride out",
      "a silk saree tied for riding, a sword, gold jewellery, the stone torana behind", "medium wide shot, 35 mm lens",
      P="a young Telugu queen in her 20s in a silk saree tied for riding, gold jewellery, a sword, armour over her chest",
      Sx=FORT.replace("in the 14th century", "in the 13th century").replace(", smoke from siege fires", ""),
      W=CLEAR, L=GOLD, motion="pan_right"),
], search="Kakatiya kala thoranam")
B("ఆయన దగ్గర ఒక సేనాని ఉండేవాడు... పేరు రేచర్ల రుద్రుడు.",
  "Aayana daggara oka senaani undevaadu... peru Recherla Rudrudu.", 1, [
    S("a Kakatiya army general standing proudly in the court, hand on his sword", "introduced before the king",
      "red turban with gold band, quilted armour, a war banner behind him", "medium shot, 50 mm lens",
      P=GENERAL, label="రేచర్ల రుద్రుడు", motion="pan_left"),
], search="Kakatiya dynasty")
B("యుద్ధాల్లో గెలిచిన ఆ సేనాని... శివుడికి ఒక గొప్ప గుడి కట్టాలనుకున్నాడు.",
  "Yuddhaallo gelichina aa senaani... Shivudiki oka goppa gudi kattaalanukunnaadu.", 1, [
    S("the general kneeling before a small Shivalinga at night, making a vow", "a quiet solemn vow",
      "an oil lamp, flowers, bilva leaves, his sword laid on the ground", "medium close-up, 50 mm lens",
      P=GENERAL, Sx="a small rock-cut Shiva shrine at night in the Deccan", L=LAMP, v=(
        "the general kneels and lays his sword on the ground before the linga.",
        "he places bilva leaves on the linga and joins his palms.",
        "the lamp flame rises steadily as he bows his head.",
        "slow push in",
        "only the general's hands, the leaves and the flame move",
        "a temple bell, a low chant")),
], search="Shiva linga")
B("ఆ గుడి అసలు పేరు రుద్రేశ్వరాలయం. అంటే... రుద్రుడైన శివుడి గుడి అని అర్థం.",
  "Aa gudi asalu peru Rudreshwaraalayam. Ante... Rudrudaina Shivudi gudi ani artham.", 1, [
    S("a Shivalinga in a dark stone sanctum lit by one oil lamp", "a sacred quiet moment",
      "a black stone linga, a brass nagabharanam, flowers, a lamp", "close-up, 50 mm lens",
      P=NOBODY, Sx="the stone garbhagriha of the Ramappa temple", L=LAMP, G=G_MYST, label="RUDRESHWARA",
      motion="zoom_in"),
])
B("ఆ ఏడాదిని ఒక రాతి స్తంభం మీద... శాసనంగా చెక్కించారు.",
  "Aa edaadini oka raathi sthambham meeda... shaasanamgaa chekkinchaaru.", 1, [
    S("a dark basalt pillar covered in carved old Telugu-Kannada script", "the inscription freshly carved",
      "deep chiselled letters, a sculptor's hand and chisel at the edge of frame", "close-up, 85 mm lens",
      P=SCULPTOR, Sx="a stone courtyard near the Ramappa temple", L=SUN, G=G_WARM, motion="pan_right"),
], search="Ramappa temple inscription")
B("ఆ శాసనం చెక్కిన రాతి స్తంభం... గుడికి దగ్గర్లోని ఒక ప్రాంగణంలో దొరికింది.",
  "Aa shaasanam chekkina raathi sthambham... gudiki daggarloni oka praanganamlo dhorikindhi.", 1, [
    S("the old inscribed basalt pillar standing in a quiet stone courtyard near the temple", "found and standing again",
      "weathered letters, grass between the paving stones, the temple's tower beyond the wall",
      "medium shot, 50 mm lens", P=NOBODY, Sx="a stone courtyard near the Ramappa temple", L=SUN, G=G_WARM,
      motion="zoom_in"),
], search="Ramappa temple inscription")
B("ఆ శాసనం ప్రకారం... గుడి పని మొదలైంది పన్నెండు వందల పదమూడులో.",
  "Aa shaasanam prakaaram... gudi pani modalaindi pannendu vandala padamoodulo.", 1,
  scene=CHECK("శాసనం చెప్పేది", [("సంవత్సరం: 1213", True, 1.0), ("కట్టించింది: రేచర్ల రుద్రుడు", True, 2.6),
                                 ("రాజు: గణపతి దేవుడు", True, 4.2)]),
  visual="checklist: what the 1213 inscription records")
CUR.update(P=MASONS, S=FOUND, W=HAZE, L=SUN, G=G_WARM)
B("వందల మంది శిల్పులు, కూలీలు... దాదాపు నలభై ఏళ్లు ఇక్కడ పని చేశారని చెబుతారు.",
  "Vandala mandi shilpulu, kooleelu... daadaapu nalabhai ellu ikkada pani chesaarani chebuthaaru.", 1, [
    S("hundreds of 13th-century workers building a temple: hauling stone, carving, carrying sand",
      "a busy wide panorama of the construction", "ropes, wooden rollers, bullocks dragging stone blocks, scaffolds",
      "wide high-angle shot, 24 mm lens", label="40 YEARS?", v=(
        "bullocks drag a huge stone block on wooden rollers toward the site.",
        "workers pull ropes; a timber crane lifts a block onto the platform.",
        "women with head-baskets of sand walk in a line past the camera.",
        "slow crane shot rising over the site",
        "realistic weight: ropes stretch, rollers turn, dust rises",
        "chisels clinking, men calling, bullock bells")),
])
B("పక్కనే ఒక పెద్ద చెరువును కూడా తవ్వించాడు... అదే ఈనాటి రామప్ప సరస్సు.",
  "Pakkane oka pedda cheruvunu kooda thavvinchaadu... adhe eenaati Raamappa sarassu.", 1, [
    S("the wide calm Ramappa Lake among green hills", "early morning mist lifting off the water",
      "a fisherman's small boat, herons, the earthen bund, reflections of the hills",
      "drone wide shot gliding over the water, 24 mm lens", P="a lone fisherman in a small round coracle",
      Sx=LAKE, W=CLEAR, L=GOLD, motion="pan_left", v=(
        "the drone glides low over the calm lake at sunrise.",
        "mist drifts off the water; herons take off.",
        "a coracle slides slowly across the reflection of the hills.",
        "smooth forward drone glide",
        "natural water ripples and drifting mist",
        "birds, gentle water lapping")),
], search="Ramappa Lake")
B("ఆ సరస్సు నీళ్లు... ఈనాటికీ చుట్టూ ఉన్న పొలాలకు అందుతున్నాయి.",
  "Aa sarassu neellu... eenaatikee chuttoo unna polaalaku andhuthunnaayi.", 1, [
    S("green paddy fields watered by a channel from Ramappa Lake", "farmers working in the fields",
      "a narrow water channel, egrets, young rice plants", "wide shot, 35 mm lens",
      P="Telugu farmers in dhotis and sarees planting rice", Sx=LAKE, motion="zoom_out"),
], search="Ramappa Lake")
B("కానీ ఈ గుడికి... కట్టించిన సేనాని పేరు రాలేదు. ఒక శిల్పి పేరు వచ్చింది!",
  "Kaani ee gudiki... kattinchina senaani peru raaledu. Oka shilpi peru vachchindi!", 1, [
    S("a master sculptor standing alone before the finished temple, chisel in hand", "a quiet proud moment",
      "the temple behind him, his shadow long on the platform", "wide shot from behind, 35 mm lens",
      P=SCULPTOR, Sx=TEMPLE, L=GOLD, label="రామప్ప", motion="zoom_in"),
])

# ================================================================ 2 THE SCULPTOR'S NAME
CUR.update(P=SCULPTOR, S=TEMPLE, W=CLEAR, L=GOLD, G=G_WARM)
B("అసలు ఈ గుడిని అందరూ రామప్ప గుడి అని ఎందుకు పిలుస్తారు?",
  "Asalu ee gudini andharoo Raamappa gudi ani enduku pilusthaaru?", 2, [
    S("the front of the Ramappa temple with devotees walking toward it", "a curious, inviting view",
      "the star-shaped platform steps, the brick tower, flowers in hands", "wide shot, 28 mm lens",
      P=DEVOTEES, motion="pan_right"),
])
B("ప్రచారంలో ఉన్న కథ ప్రకారం... ఈ గుడిని మలిచిన ముఖ్య శిల్పి పేరు రామప్ప.",
  "Prachaaramlo unna katha prakaaram... ee gudini malichina mukhya shilpi peru Raamappa.", 2, [
    S("a master sculptor carving a dancer figure out of black stone", "deep concentration, chips flying",
      "fine chisel, a wooden mallet, a half-finished dancer emerging from basalt", "close-up, 50 mm lens",
      Sx="a sculptor's open-air workshop beside the temple", L=SUN, v=(
        "the sculptor taps the chisel; small stone chips fly off.",
        "he blows dust from the carving, revealing a dancer's face.",
        "he steps back and looks at the figure with a slight smile.",
        "slow push in to the carving",
        "realistic chisel strikes, flying chips, drifting dust",
        "chisel taps, a breath")),
], search="Ramappa temple sculpture")
B("తన శిల్పి పేరు మీద పిలిచే గుడి... అరుదైనదని ప్రభుత్వ వెబ్‌సైట్ కూడా చెబుతోంది.",
  "Thana shilpi peru meedha piliche gudi... arudainadani prabhuthva website kooda chebuthondi.", 2,
  scene={"type": "document", "fact": {
      "title": "Kakatiya Rudreshwara (Ramappa) Temple, Telangana", "source": "Indian Culture portal, Ministry of "
      "Culture (indianculture.gov.in)", "headline": "NAMED AFTER ITS CREATOR",
      "paragraphs": ["one of those rare monuments in the world that is named after its creator Ramappa, who was a "
                     "great planner and sculptor"],
      "highlight": ["named after its creator Ramappa"]}},
  visual="document: Indian Culture portal on the temple named after its sculptor")
B("కానీ ఇక్కడ ఒక ట్విస్ట్ ఉంది... ఆ పన్నెండు వందల పదమూడు శాసనంలో రామప్ప పేరే లేదు!",
  "Kaani ikkada oka twist undi... aa pannendu vandala padamoodu shaasanamlo Raamappa pere ledu!", 2, [
    S("the carved inscription pillar with a torchlight beam moving across the letters", "searching for a name",
      "deep old letters, moss, the torch beam stopping on a blank spot", "macro close-up, 85 mm lens",
      P=NOBODY, Sx="a stone courtyard near the Ramappa temple at night", L=NIGHT, G=G_MYST, label="పేరు లేదు?",
      motion="pan_left"),
], reveal=True, search="Ramappa temple inscription")
B("శాసనంలో ఉన్నది... కట్టించిన సేనాని రుద్రుడి పేరు, రాజు పేరు మాత్రమే.",
  "Shaasanamlo unnadi... kattinchina senaani Rudrudi peru, raaju peru maathrame.", 2, [
    S("a split image: the Kakatiya general on the left and the king on the right, the inscription between them",
      "the two names carved in stone", "lamplight, the basalt pillar in the centre", "wide shot, 35 mm lens",
      P=GENERAL + "; " + KING, Sx=COURT, L=LAMP, G=G_ARCH, motion="zoom_out"),
], search="Kakatiya dynasty")
B("అందుకే కొందరు చరిత్రకారులు... ఈ శిల్పి కథకు గట్టి ఆధారం లేదంటారు.",
  "Andhuke kondaru charithrakaarulu... ee shilpi kathaku gatti aadhaaram ledantaaru.", 2, [
    S("an elderly historian reading old palm-leaf manuscripts and books by lamplight", "doubt on his face",
      "palm-leaf bundles, a magnifying glass, a notebook", "medium shot, 50 mm lens", P=SCHOLAR,
      Sx="a cluttered study with old books", L=LAMP, G=G_ARCH, motion="pan_right"),
], search="palm leaf manuscript")
B("ఇంకో వాదన ఉంది... రుద్రేశ్వర అనే పేరులో, ఆ సేనాని రుద్రుడి పేరు కూడా దాగి ఉంది.",
  "Inko vaadana undi... Rudreshwara ane perulo, aa senaani Rudrudi peru kooda daagi undi.", 2, [
    S("the word 'Rudra' glowing faintly in carved stone, a general's shadow falling across it", "a hidden link",
      "the carved letters, a shadow of a turbaned man", "close-up, 50 mm lens", P=NOBODY,
      Sx="a stone wall of the Ramappa temple", L=DRAMA, G=G_MYST, motion="zoom_in"),
])
B("మరి రామప్ప ఎవరు? నిజమైన శిల్పా... లేక ప్రజలు ఇచ్చిన పేరా? ఇప్పటికీ ఎవరికీ తెలియదు.",
  "Mari Raamappa evaru? Nijamaina shilpaa... leka prajalu ichchina peraa? Ippatikee evarikee theliyadu.", 2, [
    S("the silhouette of a sculptor fading into mist in front of the temple at dawn", "a mystery unsolved",
      "mist, the tower outline, a chisel left on the step", "wide shot, 35 mm lens", W=MONSOON,
      L="cool blue dawn light", G=G_MYST, hero=True, v=(
        "a sculptor's silhouette stands on the temple steps in the mist.",
        "he turns and walks slowly into the mist.",
        "only his chisel is left on the step as the mist thickens.",
        "static wide shot, slow push in",
        "soft drifting mist; the figure fades naturally, no magic effects",
        "wind, a distant bell")),
])
B("ఏదేమైనా... ఎనిమిది వందల ఏళ్లుగా ప్రజలు ఆ పేరునే ప్రేమగా పిలుస్తున్నారు.",
  "Edhemainaa... enimidi vandala ellugaa prajalu aa perune premagaa pilusthunnaaru.", 2, [
    S("village families visiting the temple on a festival day", "happy devotees with flowers and coconuts",
      "jasmine, coconuts, children running on the lawn, a priest at the door", "wide shot, 28 mm lens",
      P=DEVOTEES, L=SUN, motion="pan_left"),
])

# ================================================================ 3 BLACK STONE DANCERS
CUR.update(P=NOBODY, S=BRACKET, W=CLEAR, L=SUN, G=G_WARM)
B("కానీ శిల్పి ఎవరైనా సరే... ఆయన చేతి పనిని చూస్తే మాటలు రావు.",
  "Kaani shilpi evarainaa sare... aayana chethi panini choosthe maatalu raavu.", 3, [
    S("the sloping eave of the temple with a row of black stone dancer figures under it",
      "afternoon light sliding across the glossy figures", "glossy black basalt, slender bodies, the pale sandstone eave",
      "low-angle wide shot, 35 mm lens", motion="pan_right", v=(
        "the camera slides along the eave from left to right.",
        "one black stone dancer after another passes under the eave.",
        "it stops on the most graceful figure as the sun glints on it.",
        "slow lateral dolly",
        "nothing moves except the camera and the light",
        "soft veena, birds")),
])
B("గుడి పైకప్పు అంచుల కింద... నల్లరాతి నృత్యకారిణుల బొమ్మలు ఉన్నాయి. వాటిని మదనికలు అంటారు.",
  "Gudi paikappu anchula kinda... nallaraathi nruthyakaarinula bommalu unnaayi. Vaatini madanikalu antaaru.", 3, [
    S("close-up of a single black basalt madanika bracket figure of a dancer", "frozen mid-dance",
      "jewellery carved fine as thread, a tall hair-knot, anklets, a polished shine", "close-up, 85 mm lens",
      label="MADANIKA", motion="zoom_in"),
], search="Ramappa temple madanika")
B("ఒక నాగిని... రెండు చేతుల్లో పాములు పట్టుకుని ఉంటుంది. ఇంకొకరు వేటగత్తె, ఇంకొకరు డప్పు వాయిస్తారు.",
  "Oka naagini... rendu chethullo paamulu pattukuni untundi. Inkokaru vetagatthe, inkokaru dappu vaayisthaaru.", 3, [
    S("a black stone bracket figure of a nagini holding serpents in both hands", "eerie and graceful",
      "snakes coiling around her arms, carved scales, glossy stone", "close-up, 85 mm lens",
      L=DRAMA, G=G_MYST, motion="zoom_in"),
    S("a black stone bracket figure of a woman drummer", "caught in the middle of a beat",
      "a carved drum, raised hand, jewellery", "close-up, 85 mm lens", motion="pan_left"),
], search="Ramappa temple nagini")
B("ఎనిమిది వందల ఏళ్లు గడిచినా... ఆ రాతి మెరుపు ఇంకా తగ్గలేదు.",
  "Enimidi vandala ellu gadichinaa... aa raathi merupu inkaa thaggaledu.", 3, [
    S("the glossy surface of a black basalt figure reflecting sunlight like glass", "a gleam of light runs across it",
      "a mirror-like polish, a reflection of the sky in the stone", "macro shot, 100 mm lens", L=GOLD,
      v=("a dark stone surface fills the frame.",
         "a band of sunlight slides slowly across it like on glass.",
         "the reflection of the sky and a tree appears in the stone.",
         "slow slide along the surface",
         "only the reflection and light move; the stone is still",
         "a soft shimmer sound")),
])
CUR.update(S=HALL, W=STILLAIR, L=SHAFT, G=G_MYST)
B("మండపం లోపల ఉన్న నల్లరాతి స్తంభాలను... అద్దంలా మెరిసేలా నున్నగా చెక్కారు.",
  "Mandapam lopala nallaraathi sthambhaalu... addamlaa merisela nunnagaa chekkaaru.", 3, [
    S("rows of black basalt pillars inside the mandapa shining like dark mirrors", "light reflecting from pillar to pillar",
      "lathe-turned rings, carved friezes, reflections of the doorway", "wide shot down the hall, 24 mm lens",
      motion="zoom_in"),
], search="Ramappa temple pillars")
B("ద్వారపాలకుల రాతి మీద... ముఖం కనిపించేంత మెరుపు ఉందని ఏ ఎస్ ఐ కూడా చెబుతోంది.",
  "Dwaarapaalakula raathi meedha... mukham kanipinchentha merupu undani A S I kooda chebuthondi.", 3, [
    S("a young Telugu woman seeing her faint reflection in a polished black stone door guardian",
      "wonder on her face", "the carved guardian figure, her jasmine flowers reflected in the stone",
      "medium close-up, 50 mm lens", P="a young Telugu woman in a cotton saree with jasmine in her hair",
      label="MIRROR STONE", motion="pan_right"),
])
B("ఈ స్తంభాల మీద... ఆనాటి నాట్యం, సంగీతం, పల్లె జీవితం అంతా చెక్కి ఉంది.",
  "Ee sthambhaala meedha... aanaati naatyam, sangeetham, palle jeevitham anthaa chekki undi.", 3, [
    S("a carved frieze on a pillar showing dancers, drummers and village life", "a lively frozen procession",
      "tiny carved figures dancing, playing drums and flutes, elephants", "close-up, 85 mm lens",
      motion="pan_left"),
], search="Ramappa temple carvings")
B("ఆ కాలంలోనే గణపతి దేవుడి సేనాని జాయప... నృత్త రత్నావళి అనే నాట్య గ్రంథం రాశాడు.",
  "Aa kaalamlone Ganapathi Devudi senaani Jaayapa... Nruttha Rathnaavali ane naatya grantham raashaadu.", 3, [
    S("a 13th-century warrior-scholar writing on palm leaves by lamplight", "composing a book on dance",
      "a stylus, palm-leaf bundles, a sword resting nearby, a dancer's anklets on the table",
      "medium shot, 50 mm lens", P=GENERAL.replace("in his 40s", "in his 50s"), Sx=COURT, L=LAMP, G=G_EPIC,
      label="నృత్త రత్నావళి", motion="zoom_in"),
], search="palm leaf manuscript")
B("ఆ గ్రంథంలో ఉన్న పేరిణి నాట్యం... ఈ గుడి శిల్పాల్లో కూడా కనిపిస్తుంది.",
  "Aa granthamlo unna Perini naatyam... ee gudi shilpaallo kooda kanipisthundi.", 3, [
    S("a black stone dancer carving and, in the same pose, a living dancer in front of it",
      "the stone and the living pose match", "the carving behind, the dancer's ankle bells",
      "medium shot, 50 mm lens", P=DANCER, Sx=BRACKET, L=GOLD, G=G_WARM, motion="zoom_out"),
])
B("శతాబ్దాల తర్వాత... డాక్టర్ నటరాజ రామకృష్ణ ఈ శిల్పాలను చూసి, పేరిణిని మళ్లీ బతికించారు.",
  "Shathaabdhaala tharvaatha... Doctor Nataraaja Raamakrishna ee shilpaalanu choosi, Perinini malli bathikinchaaru.",
  3, [
    S("male Perini dancers performing in front of the Ramappa temple at dusk", "a powerful leaping dance",
      "drums, ankle bells, dust rising from their feet, lamps on the platform", "wide shot, 28 mm lens",
      P=PERINI, Sx=TEMPLE, W=CLEAR, L=GOLD, G=G_WARM, label="PERINI", v=(
        "a line of Perini dancers stamps their feet together in front of the temple.",
        "they leap and spin as the drummers strike harder.",
        "they freeze in a fierce pose, arms raised, like the stone figures behind them.",
        "slow arc around the dancers",
        "realistic body motion, dust from feet, sashes swinging",
        "thunderous drums, ankle bells")),
], reveal=True, search="Perini Sivatandavam")
B("గుడికి ఎదురుగా ఉన్న మండపంలో... ఒకే రాతితో చెక్కిన పెద్ద నంది కూర్చుని ఉంది.",
  "Gudiki edhurugaa unna mandapamlo... oke raathitho chekkina pedda Nandhi koorchuni undhi.", 3, [
    S("the monolithic stone Nandi in its open pillared mandapa facing the Ramappa temple", "calm and watchful",
      "a carved bell necklace and garlands on the Nandi, pillars around it, the temple door ahead",
      "medium wide shot, 35 mm lens", P=NOBODY, Sx=TEMPLE, W=CLEAR, L=GOLD, G=G_WARM, label="NANDI",
      motion="zoom_in"),
], search="Ramappa temple Nandi")
B("ప్రధాన గుడికి రెండు వైపులా... రెండు చిన్న శివాలయాలు కూడా ఉన్నాయి.",
  "Pradhaana gudiki rendu vaipulaa... rendu chinna Shivaalayaalu kooda unnaayi.", 3, [
    S("two small stone Shiva shrines on either side of the main Ramappa temple", "a balanced, peaceful view",
      "lawns, the main temple's brick tower in the centre, small shrines left and right", "wide shot, 24 mm lens",
      P=NOBODY, Sx=TEMPLE, W=CLEAR, L=SUN, G=G_WARM, motion="pan_left"),
])
B("ఈ రోజు ఆ పేరిణి నాట్యం... మళ్లీ తెలంగాణ వేదికల మీద ఆడుతోంది.",
  "Ee roju aa Perini naatyam... malli Telangana vedhikala meedha aaduthondhi.", 3, [
    S("Perini dancers on an open-air stage lit by lamps, an audience of villagers watching", "a living tradition",
      "drums, ankle bells, lamps along the stage edge, children in front", "wide shot, 28 mm lens", P=PERINI,
      Sx="an open-air festival stage in a Telangana village", W=CLEAR, L=NIGHT, G=G_WARM, motion="pan_right"),
], search="Perini Sivatandavam")
B("కానీ అసలు అద్భుతం... కంటికి కనిపించే ఈ శిల్పాల్లో లేదు. నేల కింద దాగి ఉంది.",
  "Kaani asalu adbhutham... kantiki kanipinche ee shilpaallo ledu. Nela kinda daagi undi.", 3, [
    S("the camera sinking from the temple floor down into the dark earth below", "a mysterious descent",
      "the stone floor above, soil layers, a faint golden glow of sand far below", "vertical cross-section, 35 mm lens",
      P=NOBODY, Sx=FOUND, L=DRAMA, G=G_MYST, motion="zoom_in"),
])

# ================================================================ 4 THE SANDBOX
CUR.update(P=MASONS, S=FOUND, W=HAZE, L=SUN, G=G_WARM)
B("మామూలుగా పెద్ద గుడులను... గట్టి రాతి నేల మీద కడతారు.",
  "Maamoolugaa pedda gudulanu... gatti raathi nela meedha kadathaaru.", 4, [
    S("a large stone temple foundation laid directly on bare bedrock", "masons setting a block on rock",
      "solid grey bedrock, a stone block, ropes", "medium shot, 35 mm lens", G=G_ARCH, motion="pan_right"),
], search="temple foundation")
B("కానీ కాకతీయ శిల్పులు... ముందు నేలలో ఒక లోతైన గొయ్యి తవ్వారు.",
  "Kaani Kaakatheeya shilpulu... mundhu nelalo oka lothaina goyyi thavvaaru.", 4, [
    S("hundreds of workers digging a huge rectangular pit in the earth", "the pit getting deeper",
      "baskets of earth carried up ramps, iron spades, a foreman with a measuring rope",
      "high wide shot, 24 mm lens", v=(
        "workers swing spades in the deep rectangular pit.",
        "baskets of earth pass hand to hand up a ramp.",
        "the camera rises to show how deep and wide the pit is.",
        "slow crane up",
        "realistic digging, falling soil, dust",
        "spades, voices, a work song")),
], search="temple foundation")
B("ఆ గోతి లోతు దాదాపు మూడు మీటర్లు అని... కొన్ని ఆధారాలు చెబుతున్నాయి.",
  "Aa gothi lothu daadaapu moodu meetarlu ani... konni aadhaaraalu chebuthunnaayi.", 4, [
    S("a worker standing at the bottom of the deep pit next to a tall measuring pole", "showing its depth",
      "a bamboo pole marked in lengths, the pit walls, a man looking up", "low-angle shot from the pit floor, 24 mm lens",
      label="3 METRES", motion="zoom_out"),
])
B("ఆ పెద్ద గోతిని వాళ్లు రాళ్లతో నింపలేదు... ఇసుకతో నింపారు!",
  "Aa pedda gothini vaallu raallatho nimpaledhu... isukatho nimpaaru!", 4, [
    S("lines of women pouring baskets of golden sand into the giant pit", "sand streaming down in the light",
      "golden sand clouds, head-baskets, the pit filling", "wide shot, 28 mm lens", L=GOLD, hero=True, v=(
        "women at the edge tip their baskets; golden sand pours into the pit.",
        "more and more sand streams down from all sides.",
        "the pit floor disappears under a smooth bed of sand.",
        "slow push in from the pit edge",
        "realistic falling sand, dust in the sunlight",
        "sand hissing, voices")),
], reveal=True, search="temple foundation")
B("ఆ ఇసుకలో సున్నం, బెల్లం, కరక్కాయ కలిపారని... కొన్ని ఆధారాలు చెబుతున్నాయి.",
  "Aa isukalo sunnam, bellam, karakkaaya kalipaarani... konni aadhaaraalu chebuthunnaayi.", 4,
  scene=CHECK("ఇసుక పెట్టెలో?", [("ఇసుక", True, 0.8), ("సున్నం", True, 2.0), ("బెల్లం", True, 3.2),
                                 ("కరక్కాయ", True, 4.4)]),
  visual="checklist: what the sandbox fill held, per sources")
B("ఆ మిశ్రమాన్ని బాగా నొక్కి గట్టిపరిచారు... దాని మీదే గుడి పునాది వేశారు.",
  "Aa mishramaanni baagaa nokki gattiparichaaru... daani meedhe gudi punaadhi veshaaru.", 4, [
    S("workers pressing down the sand bed with heavy wooden rammers, then setting the first stone",
      "the first foundation stone lowered onto sand", "wooden rammers, a priest with a kalasham blessing the stone",
      "medium wide shot, 35 mm lens", P=MASONS + "; a priest in a white dhoti with a kalasham",
      motion="zoom_in", v=(
        "workers lift heavy wooden rammers and pound the sand bed together.",
        "a big stone block is lowered by ropes onto the flat sand.",
        "a priest pours water from a kalasham over the stone.",
        "static medium shot, slight push in",
        "realistic weight, rope tension, sand compacting",
        "thuds of rammers, a conch")),
], search="temple foundation")
B("దీన్నే సాండ్ బాక్స్ టెక్నిక్ అంటారు. మరి ఇసుక మీద గుడి ఎందుకు కట్టారు?",
  "Deenne sand box technique antaaru. Mari isuka meedha gudi enduku kattaaru?", 4, [
    S("a cross-section model of a temple sitting on a box of sand", "a clear scientific view",
      "labelled layers: stone temple, sand box, earth", "side view, 50 mm lens", P=NOBODY, L=DRAMA, G=G_MYST,
      label="SANDBOX", motion="zoom_out"),
])
B("ఎందుకంటే భూకంపం వస్తే... దాని ప్రకంపనలు ముందు ఆ ఇసుకను తాకుతాయి.",
  "Endukante bhookampam vasthe... daani prakampanalu mundhu aa isukanu thaakuthaayi.", 4, [
    S("a cross-section: earthquake waves travelling through the earth toward the sand box under the temple",
      "the waves reaching the sand", "glowing wave lines in the soil, sand grains shifting",
      "side cross-section, 35 mm lens", P=NOBODY, L=DRAMA, G=G_MYST, hero=True, v=(
        "bright wave lines travel through the dark earth from the left.",
        "they hit the sand box; the sand grains shimmer and shift.",
        "above, the temple stays still as the waves fade out.",
        "static cross-section view",
        "the wave lines fade inside the sand; the temple does not shake",
        "a deep rumble fading to silence")),
], search="earthquake")
B("ఇసుక రేణువులు కదులుతూ... ఆ కుదుపుల బలాన్ని చాలా వరకు పీల్చేసుకుంటాయి.",
  "Isuka renuvulu kadhuluthoo... aa kudhupula balaanni chaalaa varaku peelchesukuntaayi.", 4, [
    S("macro view of sand grains shifting and rolling against each other", "absorbing a shock",
      "golden grains, tiny gaps, a faint shock ripple", "macro lens, shallow depth of field", P=NOBODY,
      L=DRAMA, G=G_MYST, motion="zoom_in"),
], search="sand grains")
B("అందుకే పై భాగంలో ఉన్న గుడికి... ఆ కుదుపు పూర్తిగా చేరదు.",
  "Andhuke pai bhaagamlo unna gudiki... aa kudhupu poorthigaa cheradu.", 4, [
    S("the Ramappa temple standing calm while trees around it sway", "an earthquake that the temple barely feels",
      "swaying palms, birds taking off, the temple still", "wide shot, 28 mm lens", P=NOBODY, Sx=TEMPLE,
      W=STORM, L=DRAMA, G=G_MYST, motion="zoom_out"),
])
B("ఇప్పటి ఇంజనీర్లు వాడే బేస్ ఐసోలేషన్ ఆలోచన... దాదాపు ఇలాంటిదే!",
  "Ippati engineerlu vaade base isolation aalochana... daadaapu ilaantidhe!", 4,
  scene={"type": "split", "split": {"left": {"search": "Ramappa temple", "label": "1213: ఇసుక పెట్టె"},
                                     "right": {"search": "base isolation building", "label": "నేడు: బేస్ ఐసోలేషన్"}}},
  visual="split: 13th-century sandbox vs modern base isolation")
B("ఈ రోజు మనం పుస్తకాల్లో చదివే ఆలోచనను... వాళ్లు ఎనిమిది వందల ఏళ్ల క్రితమే నేల మీద చేసి చూపించారు.",
  "Ee roju manam pusthakaallo chadhive aalochananu... vaallu enimidhi vandala ella krithame nela meedha chesi choopinchaaru.",
  4, [
    S("an old master builder drawing a temple plan with a stick in the sand, apprentices watching", "teaching the idea",
      "lines in the sand, a sand-box sketch under a temple shape, palm shade", "medium shot, 35 mm lens",
      P=SCULPTOR + "; two young apprentices in dhotis", Sx=FOUND, L=SUN, G=G_WARM, motion="zoom_in"),
])
B("కానీ నేల కింద ఇసుక ఉంటే సరిపోదు... పైన గోపురం బరువు కూడా తగ్గాలి.",
  "Kaani nela kinda isuka unte saripodhu... paina gopuram baruvu kooda thaggaali.", 4, [
    S("the heavy brick tower of a temple pressing down, glowing stress lines running to the foundation",
      "the weight problem made visible", "red stress lines in the walls, the sand box below",
      "side view, 35 mm lens", P=NOBODY, Sx=VIMANA, L=DRAMA, G=G_MYST, label="WEIGHT", motion="zoom_in"),
])

# ================================================================ 5 THE FLOATING BRICKS
CUR.update(P=MASONS, S=KILN, W=HAZE, L=SUN, G=G_WARM)
B("అక్కడే కాకతీయ శిల్పులు... ఆ రోజుల్లో ఎవరూ ఊహించని ఒక తెలివైన పని చేశారు.",
  "Akkade Kaakatheeya shilpulu... aa rojullo evaroo oohinchani oka thelivaina pani chesaaru.", 5, [
    S("a 13th-century kiln yard at dawn, smoke rising from a domed kiln", "a secret process beginning",
      "clay pits, heaps of chaff, rows of drying bricks", "wide shot, 28 mm lens", L=GOLD, motion="pan_right"),
], search="brick kiln")
B("బంకమట్టిలో తుమ్మ చెక్క, ఊక, కరక్కాయ, వట్టివేళ్లు... కలిపి ఇటుకలు చేశారని చెబుతారు.",
  "Bankamattilo thumma chekka, ooka, karakkaaya, vattivellu... kalipi itukalu chesaarani chebuthaaru.", 5, [
    S("workers mixing clay with wood shavings, chaff and roots in a pit with their feet", "kneading the mix",
      "acacia wood shavings, rice husk, dried roots, wet red clay", "medium shot, 35 mm lens", v=(
        "a worker throws handfuls of wood shavings and husk into the wet clay pit.",
        "two men knead the mix with their feet, clay squelching.",
        "a woman presses the mix into a wooden brick mould and lifts it.",
        "slow push in",
        "realistic wet clay, fibres mixing in",
        "squelching clay, a work song")),
], search="brick making")
B("బట్టీలో కాల్చినప్పుడు... ఆ చెక్క, ఊక కాలిపోయి, ఇటుక లోపల చిన్న చిన్న రంధ్రాలు మిగిలాయి.",
  "Batteelo kaalchinappudu... aa chekka, ooka kaalipoyi, ituka lopala chinna chinna randhraalu migilaayi.", 5, [
    S("a cut-away brick glowing inside a kiln, its fibres burning away and leaving tiny pores",
      "the pores forming in the fire", "glowing orange clay, burning fibres turning to tiny holes",
      "macro cross-section, 100 mm lens", P=NOBODY, L="orange kiln fire glow", G=G_MYST, hero=True, v=(
        "a brick sits in the glowing kiln, little fibres visible inside it.",
        "the fibres glow and burn away one by one.",
        "tiny empty pores are left all through the brick like a sponge.",
        "static macro view",
        "realistic fire glow; the brick keeps its shape, only the fibres vanish",
        "fire crackling")),
], search="brick kiln")
B("చూడటానికి ఆ ఇటుకలు మామూలుగానే ఉంటాయి... కానీ చేతిలోకి తీసుకుంటే చాలా తేలిగ్గా ఉంటాయి.",
  "Choodataaniki aa itukalu maamoolugaane untaayi... kaani chethiloki theesukunte chaalaa theliggaa untaayi.", 5, [
    S("a mason's hand lifting a pale porous brick with two fingers, surprised", "feeling how light it is",
      "the brick between finger and thumb, clay dust on the hand", "close-up, 85 mm lens", Sx=KILN, motion="zoom_in"),
], search="Ramappa temple bricks")
B("అలా ఆ ఇటుక... లోపల గాలితో నిండిన స్పాంజిలా మారింది.",
  "Alaa aa ituka... lopala gaalitho nindina spongelaa maarindhi.", 5, [
    S("a broken porous temple brick showing a sponge-like inside full of tiny holes", "seen up close",
      "hundreds of small pores, pale clay", "macro close-up, 100 mm lens", P=NOBODY,
      Sx="a workbench beside the Ramappa temple", L=SHAFT, G=G_MYST, label="SPONGE BRICK", motion="zoom_in"),
], search="Ramappa temple bricks")
B("ఒక ల్యాబ్ పరీక్షలో... ఈ ఇటుకల బరువు మామూలు ఇటుకల్లో మూడో వంతు, నాలుగో వంతే అని తేలింది.",
  "Oka lab pareekshalo... ee itukala baruvu maamoolu itukallo moodo vanthu, naalugo vanthe ani thelindhi.", 5, [
    S("a brass balance in an old laboratory with an ordinary brick on one side and a porous brick on the other",
      "the scale tipping heavily toward the ordinary brick", "brass pans, glass beakers, handwritten notes",
      "medium close-up, 50 mm lens", P="a chemist in a white coat, seen from behind", Sx=LAB, L=SHAFT,
      G=G_ARCH, label="1/3 WEIGHT", v=(
        "a chemist places an ordinary red brick on the left pan of a brass balance.",
        "he places the pale temple brick of the same size on the right pan.",
        "the balance tips heavily down on the side of the ordinary brick.",
        "static medium close-up",
        "realistic balance motion, pans swinging then settling",
        "a soft clink, a ticking clock")),
], search="Ramappa temple bricks")
B("వాటి సాంద్రత నీటి కంటే తక్కువ. అందుకే... ఆ ఇటుకలు నీటిలో తేలుతాయి!",
  "Vaati saandratha neeti kante thakkuva. Andhuke... aa itukalu neetilo thelathaayi!", 5, [
    S(BRICK_FLOAT, "the answer: the brick floats", "air pores, ripples, the copper vessel's rim",
      "close-up at water level, 50 mm lens", P=NOBODY,
      Sx="a dim stone courtyard of the Ramappa temple, a big copper water vessel", L=SHAFT, G=G_MYST,
      label="FLOATS!", hero=True, v=(
        "a hand gently lets go of a pale brick above the water.",
        "it splashes in, dips, and pops back up to the surface.",
        "it floats steadily, the pores glistening with water.",
        "static close-up, slight push in",
        "real buoyancy: the brick floats high, ripples spread out",
        "a splash, a rising musical sting")),
], reveal=True, search="Ramappa temple bricks")
B("ఒక్కసారి ఆలోచించండి... నీటిలో తేలే ఇటుకలతో కట్టిన గోపురం! అదీ ఎనిమిది వందల ఏళ్ల క్రితం!",
  "Okkasaari aalochinchandi... neetilo thele itukalatho kattina gopuram! Adhee enimidhi vandala ella kritham!", 5, [
    S("the brick tower of the Ramappa temple reflected in a still pool of water after rain", "a poetic image",
      "the tower upside down in the water, a single floating leaf", "low wide shot at water level, 24 mm lens",
      P=NOBODY, Sx=VIMANA, W=MONSOON, L=GOLD, G=G_WARM, motion="zoom_out"),
], search="Ramappa temple vimana")
B("కాకతీయ వారసత్వ ట్రస్ట్ ప్రొఫెసర్ పాండురంగారావు లెక్కల ప్రకారం... వాటి సాంద్రత జీరో పాయింట్ ఎయిటీ ఫైవ్ నుంచి జీరో పాయింట్ నైన్.",
  "Kaakatheeya vaarasathva trust professor Paandurangaa Rao lekkala prakaaram... vaati saandratha zero point eighty "
  "five nunchi zero point nine.", 5,
  scene=CHECK("సాంద్రత (గ్రా/సీసీ)", [("నీరు: 1.0", True, 1.5), ("రామప్ప ఇటుక: 0.85-0.9", True, 3.5),
                                      ("మునుగుతుందా?", False, 5.5)]),
  visual="checklist: brick density vs water")
CUR.update(P=MASONS, S=VIMANA, W=CLEAR, L=GOLD, G=G_WARM)
B("ఆ తేలికపాటి ఇటుకలతోనే... గర్భగుడి మీద ఉన్న గోపురాన్ని కట్టారు.",
  "Aa thelikapaati itukalathone... garbhagudi meedha unna gopuraanni kattaaru.", 5, [
    S("13th-century masons laying pale porous bricks on the rising tiers of the temple tower",
      "a mason lifting a brick easily with one hand", "bamboo scaffolds, lime mortar, the tiers growing",
      "medium wide shot, 35 mm lens", v=(
        "a mason on the scaffold lifts a pale brick easily with one hand.",
        "he sets it into lime mortar on the top tier.",
        "the camera pulls back to show the whole tower rising tier by tier.",
        "pull back and slight rise",
        "realistic scaffolds and mortar; the brick looks light",
        "trowel scraping, voices")),
], search="Ramappa temple vimana")
B("పైన బరువు తక్కువ, కింద ఇసుక పెట్టె... ఇదే ఈ గుడి అసలు బలం.",
  "Paina baruvu thakkuva, kinda isuka pette... idhe ee gudi asalu balam.", 5, [
    S("a cross-section of the whole temple: light brick tower on top, stone body, sand box below",
      "the full secret revealed at once", "glowing outline of the light tower, golden sand box under the ground",
      "side cross-section, 35 mm lens", P=NOBODY, L=DRAMA, G=G_MYST, label="THE SECRET", hero=True, v=(
        "the temple stands in a dark cross-section view.",
        "the brick tower on top glows pale; the label of lightness appears as a soft light.",
        "the sand box under the ground glows gold beneath it.",
        "slow pull back to show the whole cross-section",
        "only light changes; the structure is still",
        "a resolving low chord")),
], reveal=True)
B("యునెస్కో కూడా... ఈ ఇసుక పునాది, తేలే ఇటుకలే గుడిని భూకంపాల నుంచి కాపాడాయని చెబుతోంది.",
  "UNESCO kooda... ee isuka punaadhi, thele itukale gudini bhookampaala nunchi kaapaadaayani chebuthondhi.", 5, [
    S("the Ramappa temple seen through a heat shimmer, its brick tower and sandstone body sharp and whole",
      "strength confirmed", "the star-shaped platform, the black eave figures, a clear sky", "wide shot, 28 mm lens",
      P=NOBODY, Sx=TEMPLE, W=CLEAR, L=SUN, G=G_WARM, motion="pan_right"),
])
B("ఈ డిజైన్‌ను ఎనిమిది వందల ఏళ్లలో... ఎన్నో పెద్ద పరీక్షలు పరీక్షించాయి.",
  "Ee design nu enimidi vandala ellalo... enno pedda pareekshalu pareekshinchaayi.", 5, [
    S("the Ramappa temple under a dark gathering storm", "the calm before a long story of trials",
      "dark clouds, wind in the palms, the tower against the sky", "wide shot, 24 mm lens", P=NOBODY, Sx=TEMPLE,
      W=STORM, L=DRAMA, G=G_MYST, motion="zoom_in"),
])
CUR.update(P=SOLDIERS, S=FORT, W=STORM, L=NIGHT, G=G_EPIC)
B("పదమూడు వందల పది, పదమూడు వందల పద్దెనిమిదిలో... ఢిల్లీ సుల్తానుల సైన్యాలు ఓరుగల్లు మీద దండెత్తాయి.",
  "Padhamoodu vandala padhi, padhamoodu vandala padhdhenimidilo... Delhi Sulthaanula sainyaalu Orugallu meedha "
  "dandetthaayi.", 5,
  scene={"type": "map", "map": {"pins": [{"lonlat": DEL, "label": "ఢిల్లీ", "at": 1.0},
                                         {"lonlat": WGL, "label": "ఓరుగల్లు", "at": 3.0},
                                         {"lonlat": RAM, "label": "రామప్ప", "at": 5.0}],
                                "routes": [{"from": DEL, "to": WGL, "at": 2.0, "color": "#EF4444", "dashed": False}],
                                "focus": [[74.00, 16.50], [82.00, 29.50]]}},
  visual="map: Delhi Sultanate armies marching on Warangal, 1310 and 1318", search="Warangal fort")
B("పదమూడు వందల ఇరవై మూడులో... ఉలుఘ్ ఖాన్ సైన్యం ఓరుగల్లు కోటను పట్టుకుంది.",
  "Padhamoodu vandala iravai moodulo... Ulugh Khan sainyam Orugallu kotanu pattukundhi.", 5, [
    S("the walled city of Warangal under siege at night, fires burning outside the stone walls",
      "the moment the defences break", "siege fires, torches on the walls, smoke over the stone gateways",
      "wide high shot, 24 mm lens", label="1323", hero=True, v=(
        "torches move along the round stone walls of Warangal at night.",
        "fires flare up outside the walls; smoke rolls across the gateways.",
        "the great gate swings open as torchlight floods through it.",
        "slow aerial push toward the gate",
        "realistic fire and smoke; soldiers small in the distance, no faces",
        "war drums, distant shouts, crackling fire")),
], search="Warangal fort")
B("రాజు ప్రతాపరుద్రుడు బందీ అయ్యాడు... కాకతీయ రాజ్యం అక్కడితో ముగిసిపోయింది.",
  "Raaju Prathaaparudhrudu bandhee ayyaadu... Kaakatheeya raajyam akkadithoo mugisipoyindhi.", 5, [
    S("a fallen Kakatiya royal banner lying in the ash at a broken stone gateway at dawn", "the end of a kingdom",
      "a torn banner, ash, an abandoned sword, the stone torana still standing", "low close-up, 35 mm lens",
      P=NOBODY, W="smoke-filled dawn", L="cold grey dawn light", motion="zoom_out"),
], search="Kakatiya kala thoranam")
B("ఓరుగల్లు కోట పడిపోయింది. కానీ అన్ని యుద్ధాల తర్వాత కూడా... ఈ గుడి నిలబడే ఉంది.",
  "Orugallu kota padipoyindhi. Kaani anni yuddhaala tharvaatha kooda... ee gudi nilabade undhi.", 5, [
    S("the Ramappa temple standing alone in the forest after the wars, smoke drifting far away",
      "silent survival", "overgrown grass, a broken cart, distant smoke on the horizon", "wide shot, 28 mm lens",
      P=NOBODY, Sx=TEMPLE, W=HAZE, L="pale morning light", G=G_ARCH, motion="pan_left"),
])
CUR.update(P=NOBODY, S=TEMPLE, W=STORM, L=DRAMA, G=G_MYST)
B("తర్వాత పదిహేడో శతాబ్దంలో... ఒక పెద్ద భూకంపం వచ్చిందని చెబుతారు.",
  "Tharvaatha padhihedho shathaabdhamlo... oka pedda bhookampam vachchindhani chebuthaaru.", 5, [
    S("the Ramappa temple in a 17th-century earthquake at night, dust and lightning", "the ground heaving",
      "dust clouds, lightning, falling leaves, cracks in the lawn", "wide shot, 24 mm lens", L=NIGHT,
      label="BHOOKAMPAM", v=(
        "lightning flashes over the temple; the ground starts to shake.",
        "dust rises from the platform; small stones roll off the steps.",
        "the shaking stops; the tower is still standing against the sky.",
        "handheld shake, then steady",
        "the ground, dust and small stones move; the main temple stays standing",
        "a deep rumble, thunder, then silence")),
], search="earthquake")
B("కొంత దెబ్బ తగిలింది... కానీ ఆ ఇసుక పునాది, తేలే గోపురం గుడిని కాపాడాయి.",
  "Kontha debba thagilindhi... kaani aa isuka punaadhi, thele gopuram gudini kaapaadaayi.", 5, [
    S("morning after the earthquake: the temple whole, a few fallen stones around the platform",
      "survival revealed in the first light", "fallen stones, dust settling, the tower intact",
      "wide shot, 28 mm lens", W=CLEAR, L=GOLD, G=G_WARM, motion="zoom_out"),
], reveal=True)

# ================================================================ 6 UNESCO AND THE ENDING
CUR.update(P=SCHOLAR, S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)
B("కానీ కాలం గడిచే కొద్దీ... ఈ అద్భుతాన్ని ప్రపంచం దాదాపు మర్చిపోయింది.",
  "Kaani kaalam gadiche koddhee... ee adbhuthaanni prapancham daadaapu marchipoyindhi.", 6, [
    S("the Ramappa temple half-hidden by overgrown trees and grass, no visitors", "a forgotten monument",
      "creepers, tall grass, birds nesting under the eave", "wide shot, 28 mm lens", P=NOBODY, G=G_ARCH,
      motion="pan_right"),
])
B("మన తెలుగు వాళ్లలోనే చాలామందికి... ఈ గుడి పేరు కూడా తెలియని రోజులు వచ్చాయి.",
  "Mana Telugu vaallalone chaalaamandhiki... ee gudi peru kooda theliyani rojulu vachchaayi.", 6, [
    S("a quiet forest path leading to the temple, empty except for a single goatherd", "silence and neglect",
      "a goatherd with goats, dappled light", "wide shot, 35 mm lens",
      P="an old goatherd in a dhoti and turban with a few goats", G=G_ARCH, motion="zoom_in"),
])
B("దాదాపు ఎనభైల నుంచి... పాండురంగారావు, పాపారావు లాంటి వారు దీనికోసం పోరాడారు.",
  "Daadaapu enabhaila nunchi... Paandurangaa Rao, Paapaa Rao laanti vaaru deenikosam poraadaaru.", 6, [
    S("two scholars measuring and photographing the temple with old film cameras", "years of patient work",
      "a measuring tape, a notebook, a film camera on a tripod", "medium shot from behind, 35 mm lens",
      G=G_ARCH, motion="pan_left"),
], search="Ramappa temple")
B("పోయిన తేలే ఇటుకల్ని... అదే పాత పద్ధతిలో మళ్లీ తయారు చేశారు.",
  "Poyina thele itukalni... adhe paatha paddhathilo malli thayaaru chesaaru.", 6, [
    S("modern craftsmen making porous bricks by hand in the old method next to the temple",
      "a new brick lifted from a wooden mould", "a wooden mould, a clay-and-husk mix, rows of new bricks",
      "medium shot, 50 mm lens", P="Telugu craftsmen in vests and lungis, hands covered in clay",
      Sx="a restoration workyard beside the Ramappa temple", v=(
        "a craftsman presses clay mixed with husk into a wooden mould.",
        "he lifts the mould; a fresh brick stays on the ground.",
        "he places it beside rows of drying bricks in the sun.",
        "static medium shot, slight push in",
        "realistic clay, mould and hands",
        "birds, the slap of clay")),
], search="Ramappa temple bricks")
B("కానీ ఈ గుర్తింపు అంత సులభంగా రాలేదు... ముందు దీని పరిశీలనను వాయిదా వేశారు.",
  "Kaani ee gurthimpu antha sulabhamgaa raaledhu... mundhu dheeni pariisheelananu vaayidhaa veshaaru.", 6, [
    S("a thick nomination file stamped and set aside on a long table", "a setback for the nomination",
      "a dossier with a temple photo on the cover, a pen, a cup of tea going cold", "close-up, 50 mm lens",
      P=NOBODY, Sx=MEET, L="cool office light", G="clean neutral tones", motion="zoom_in"),
], search="UNESCO World Heritage Committee")
B("చివరి సమావేశంలో నార్వే వ్యతిరేకించిందని, రష్యా మద్దతు ఇచ్చిందని... వార్తలు వచ్చాయి.",
  "Chivari samaaveshamlo Norway vyathirekinchindhani, Russia maddhathu ichchindhani... vaarthalu vachchaayi.", 6, [
    S("delegates debating in a large conference hall, hands raised, a temple on the big screen", "a tense debate in the hall",
      "microphones, name plates with no readable text, a temple image on the screen", "wide shot, 28 mm lens",
      P="international delegates in formal clothes, seen from behind, no recognisable faces", Sx=MEET,
      L="cool conference-hall light", G="clean neutral tones", motion="pan_left"),
], search="UNESCO World Heritage Committee")
B("చివరికి రెండు వేల ఇరవై ఒకటి, జులై ఇరవై ఐదున... ఆ రోజు వచ్చింది.",
  "Chivariki rendu vela iravai okati, July iravai aiduna... aa roju vachchindhi.", 6, [
    S("a large international conference hall in 2021 with a screen showing a stone temple", "the decision moment",
      "delegates' name plates, laptops, a gavel on the chair's desk", "wide shot, 28 mm lens",
      P="international delegates in formal clothes, seen from behind, no recognisable faces", Sx=MEET,
      L="cool conference-hall light", G="clean neutral tones", label="25.07.2021", motion="zoom_in"),
], search="UNESCO World Heritage Committee")
B("యునెస్కో ఈ గుడిని... ప్రపంచ వారసత్వ ప్రదేశంగా ప్రకటించింది!",
  "UNESCO ee gudini... prapancha vaarasathva pradheshamgaa prakatinchindhi!", 6,
  scene={"type": "document", "fact": {
      "title": "World Heritage List: 44th session (Fuzhou / online), 2021", "source": "UNESCO World Heritage Centre",
      "headline": "WORLD HERITAGE",
      "paragraphs": ["Kakatiya Rudreshwara (Ramappa) Temple, Telangana (India)", "Inscribed: 25 July 2021"],
      "highlight": ["Kakatiya Rudreshwara (Ramappa) Temple, Telangana (India)"]}},
  reveal=True, visual="document: UNESCO World Heritage inscription, 2021")
B("ఇది భారతదేశంలో ముప్పై తొమ్మిదో వారసత్వ ప్రదేశం... తెలంగాణలో మొదటిది.",
  "Idhi Bhaaratha dheshamlo muppai thommidho vaarasathva pradhesham... Telangana lo modhatidhi.", 6, [
    S("villagers celebrating in front of the Ramappa temple with drums and lamps", "joyful celebration",
      "dappu drums, oil lamps, flower garlands, children cheering", "wide shot, 28 mm lens", P=DEVOTEES,
      L=GOLD, label="39th", v=(
        "villagers beat dappu drums in front of the temple.",
        "women light rows of oil lamps along the platform steps.",
        "children run across the lawn waving their hands.",
        "slow arc around the crowd",
        "realistic crowd movement and flickering flames",
        "dappu drums, cheering")),
])
B("ఇంకో విషయం... మార్కో పోలో ఈ గుడిని పొగిడాడని ఒక ప్రచారం ఉంది.",
  "Inko vishayam... Marco Polo ee gudini pogidaadani oka prachaaram undhi.", 6, [
    S("a 13th-century Venetian traveller in a long robe gazing at a South Indian temple from a distance",
      "a legend, shown hazy like a memory", "a travelling cloak, a walking staff, a dusty road",
      "wide shot from behind, 35 mm lens",
      P="a European traveller of the 1200s in a long brown robe and hat, seen from behind, no face",
      G=G_ARCH, motion="pan_right"),
], search="Marco Polo")
B("కానీ దానికి గట్టి ఆధారం లేదు. అది కథగానే మిగిలిపోయింది.",
  "Kaani dhaaniki gatti aadhaaram ledhu. Adhi kathagaane migilipoyindhi.", 6, [
    S("the hazy traveller figure dissolving into dust in the wind", "a legend fading",
      "dust carried away by wind, the temple in the far background", "wide shot, 35 mm lens",
      P="a faint, translucent robed traveller seen from behind", G=G_ARCH, motion="zoom_out"),
], search="Marco Polo")
B("ఇక మన మొదటి ప్రశ్నకు వద్దాం... ఆ ఇటుకలు ఎలా తేలుతున్నాయి?",
  "Ika mana modhati prashnaku vaddhaam... aa itukalu ela theluthunnaayi?", 6, [
    S(BRICK_FLOAT, "back to the first image", "air pores, ripples, temple wall behind",
      "close-up at water level, 50 mm lens", P=NOBODY,
      Sx="a dim stone courtyard of the Ramappa temple, a big copper water vessel", L=SHAFT, G=G_MYST,
      motion="zoom_in"),
])
B("లోపల గాలి రంధ్రాలు ఉన్న ఇటుక... నీటి కంటే తేలిక. అదే రహస్యం.",
  "Lopala gaali randhraalu unna ituka... neeti kante thelika. Adhe rahasyam.", 6, [
    S("a cut-away porous brick floating, its inside full of air pores, lit like a diagram", "the answer made clear",
      "pores glowing, the waterline across the brick", "side cross-section, 50 mm lens", P=NOBODY,
      L=DRAMA, G=G_MYST, motion="zoom_out"),
])
B("కానీ ఒక ప్రశ్న మాత్రం మిగిలే ఉంది... అసలు ఈ ఆలోచన ఎవరిది?",
  "Kaani oka prashna maathram migile undhi... asalu ee aalochana evaridhi?", 6, [
    S("an old sculptor's silhouette against the glowing brick tower at dusk", "an open mystery",
      "the tower behind, a chisel in his hand, birds flying home", "wide shot from behind, 35 mm lens",
      P=SCULPTOR, L=GOLD, motion="zoom_in"),
])
B("రామప్ప అనే శిల్పిదా, సేనాని రుద్రుడిదా... లేక పేరు తెలియని వందల మంది కూలీలదా?",
  "Raamappa ane shilpidhaa, senaani Rudrudidhaa... leka peru theliyani vandala mandi kooleeladhaa?", 6, [
    S("three faint figures at the temple: a sculptor, a general and a line of labourers", "three possible answers",
      "each figure translucent, the temple solid in the centre", "wide shot, 35 mm lens",
      P="a grey-bearded 13th-century sculptor in a turban, a Kakatiya general in a red turban and armour, and a line of bare-chested labourers in dhotis", L=GOLD, motion="pan_left"),
])
B("ఆ పేరు... ఆ ఇటుకల్లాగే కాలం మీద తేలుతూనే ఉంది.",
  "Aa peru... aa itukallaage kaalam meedha theluthoone undhi.", 6, [
    S("the Ramappa temple and its lake at sunrise seen from a drone", "the timeless final image",
      "the lake shining, the brick tower glowing, mist over the hills", "drone rising from 10 m to 150 m, 24 mm lens",
      P=NOBODY, L=GOLD, hero=True, v=(
        "sunrise light hits the brick tower of the temple.",
        "the drone rises; the lake appears shining beyond the trees.",
        "mist drifts over the green hills as birds fly across.",
        "smooth drone rise and pull back",
        "the light and mist move naturally; nothing changes shape",
        "a conch, temple bells, rising music")),
])
B("మీరేమంటారు? ఈ ఆలోచన ఎవరిదై ఉంటుంది? కామెంట్‌లో చెప్పండి.",
  "Meeremantaaru? Ee aalochana evaridhai untundhi? Comment lo cheppandi.", 6, [
    S("an elderly priest sitting quietly on the temple steps at dusk, lamp beside him", "a calm moment of thought",
      "a brass lamp, a rudraksha mala, the carved door behind", "wide shot, 35 mm lens",
      P="an elderly Telugu priest in a white dhoti with vibhuti and a rudraksha mala", L=GOLD, motion="zoom_out"),
])
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("the Ramappa temple at night under the Milky Way, oil lamps glowing on the platform", "a closing image",
      "stars above the brick tower, lamp glow on the black bracket figures", "static wide shot, 20 mm lens",
      P=NOBODY, W="clear night", L="starlight and warm lamp glow", G="deep blue night with warm lights",
      motion="zoom_out"),
])

board = {
    "topic": "Ramappa Temple: the floating bricks and sandbox foundation",
    "angle": "a 1213 Kakatiya temple whose tower is built of bricks that float, standing on a box of sand",
    "title": "ఈ గుడి ఇటుకలు నీటిలో తేలుతాయా?! | Ramappa Temple's Floating Bricks",
    "thumbnail_text": "నీటిలో తేలే ఇటుక?!",
    "thumbnail_visual": "a pale porous ancient brick floating on dark water in a copper vessel, the glowing stepped "
                        "brick tower of a Kakatiya temple looming behind in the dusk, a faint golden glow rising "
                        "from the tower, a red circle on the floating brick, eerie and suspicious mood",
    "thumbnail_variants": [
        {"text": "800 ఏళ్లుగా ఇసుక మీద గుడి!",
         "visual": "a cut-away of an ancient stone temple standing on a glowing box of golden sand underground, "
                   "cracks of an earthquake around it, a red arrow pointing at the sand"},
        {"text": "శిల్పి పేరుతో గుడి... ఎవరు ఆయన?",
         "visual": "the silhouette of an old sculptor with a chisel fading into mist before a glowing temple tower, "
                   "black stone dancer figures under the eave, mysterious"},
    ],
    "description": [
        "తెలంగాణ ములుగు జిల్లా పాలంపేటలోని రామప్ప (రుద్రేశ్వర) ఆలయ గోపురం నీటిలో తేలే ఇటుకలతో కట్టారు. "
        "పన్నెండు వందల పదమూడులో కాకతీయ సేనాని రేచర్ల రుద్రుడు కట్టించిన ఈ గుడి ఇసుక పెట్టె పునాది మీద నిలబడి ఉంది.",
        "శిల్పి రామప్ప పేరు రహస్యం, నల్లరాతి మదనికలు, పేరిణి నాట్యం, భూకంపాలు, యుద్ధాలు, యునెస్కో ప్రపంచ వారసత్వ "
        "గుర్తింపు వరకు పూర్తి కథ ఈ వీడియోలో.",
        "The Ramappa (Kakatiya Rudreshwara) Temple at Palampet, Telangana, was commissioned in 1213 CE by Recherla "
        "Rudra, a general of the Kakatiya king Ganapati Deva. Its stepped tower is made of lightweight porous "
        "'floating bricks' and the temple rests on a sandbox foundation that helped it survive earthquakes. We "
        "explore the sculptor legend, the black basalt bracket figures, the Perini dance revival, the fall of the "
        "Kakatiyas in 1323 and its inscription as India's 39th UNESCO World Heritage Site on 25 July 2021.",
    ],
    "tags": ["Ramappa temple", "Ramappa", "floating bricks", "Rudreshwara temple", "Kakatiya", "sandbox technique",
             "Telangana temples", "Palampet", "Warangal", "UNESCO World Heritage", "Telugu facts", "Telugu mystery",
             "temple mystery", "Telugu documentary", "Indian temple architecture"],
    "chapters": ["తేలే ఇటుకలు", "కాకతీయుల కాలం", "శిల్పి పేరు రహస్యం", "నల్లరాతి నర్తకులు", "ఇసుక పెట్టె పునాది",
                 "తేలే ఇటుకల రహస్యం", "యునెస్కో, సమాధానం"],
    "sources": [
        {"title": "UNESCO World Heritage List 1570: Kakatiya Rudreshwara (Ramappa) Temple, Telangana",
         "url": "https://whc.unesco.org/en/list/1570"},
        {"title": "Kakatiya Rudreshwara (Ramappa) Temple, Telangana - Indian Culture portal",
         "url": "https://indianculture.gov.in/unesco/heritage-sites/kakatiya-rudreshwara-ramappa-temple-telangana"},
        {"title": "Ramappa Temple - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ramappa_Temple"},
        {"title": "Siege of Warangal (1323) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Warangal_(1323)"},
        {"title": "Perini Sivatandavam - Wikipedia", "url": "https://en.wikipedia.org/wiki/Perini_Sivatandavam"},
        {"title": "Floating bricks, sandbox technology bag UNESCO tag for Ramappa temple - Telangana Today",
         "url": "https://telanganatoday.com/floating-bricks-sandbox-technology-bag-unesco-tag-for-ramappa-temple"},
        {"title": "The crusaders behind Ramappa temple UNESCO tag - Telangana Today",
         "url": "https://telanganatoday.com/the-crusaders-behind-ramappa-temple-unesco-tag"},
        {"title": "Floating bricks, sandbox tech: engineering skill behind 13th-c Telangana temple's UNESCO tag - ThePrint",
         "url": "https://theprint.in/india/floating-bricks-sandbox-tech-engineering-skill-behind-13th-c-telangana-"
                "temples-unesco-tag/706524"},
        {"title": "India's 39th World Heritage Site: Ramappa Temple - Drishti IAS",
         "url": "https://www.drishtiias.com/daily-updates/daily-news-analysis/india-s-39th-world-heritage-site-"
                "ramappa-temple/print_manually"},
        {"title": "Ramappa Temple - Telangana Tourism",
         "url": "https://telanganatourism.gov.in/partials/destinations/divine-destinations/warangal/ramappa-temple.html"},
        {"title": "Triveni Journal: the Ramappa temple bracket figures",
         "url": "https://de.wisdomlib.org/history/compilation/triveni-journal/d/doc72803.html"},
    ],
    "music_mood": "temple",
    "characters": {},
    "clip_board": "ramappa",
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

# shorts: the floating-brick recipe and the sandbox foundation, each 35-50 s
fb = next(i for i, b in enumerate(beats) if b["narration"].startswith("బంకమట్టిలో"))
sb = next(i for i, b in enumerate(beats) if b["narration"].startswith("కానీ కాకతీయ శిల్పులు"))
board["shorts"] = [
    {"from": fb, "to": fb + 5, "title": "నీటిలో తేలే ఇటుకలు! | Ramappa's floating bricks explained"},
    {"from": sb, "to": sb + 6, "title": "ఇసుక మీద 800 ఏళ్ల గుడి! | Ramappa's sandbox foundation"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "ramappa.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words (~{words / 1.56 / 60:.1f} min), {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero)")
