"""Builds boards/queue/khasi.json: Meghalaya's Khasi people, the living root bridges and the mother's clan name.

Queued script (queue writer, 2026-12-19). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "khasi").
    python3.13 research/build_khasi_board.py [queue_order]

ANGLE: a bridge nobody built, only grew, that gets stronger every year (Lt. Henry Yule's 1844 eyewitness account),
the world's wettest 12 months that made it necessary, how the roots are trained and fuse (inosculation), and the same
people's matrilineal family: children take the mother's clan, the husband moves into the wife's house, the youngest
daughter (Ka Khadduh) keeps the ancestral home, a chief's heir is his sister's son; plus the Sohpet Byneng legend
and the sacred groves. Respectful throughout: no mocking, no living person's likeness.

PROOF FIRST, every source opened in the writing session (2026-12-19):
- UNESCO World Heritage Centre, Tentative List ref. 6606, "Jingkieng jri: Living Root Bridge Cultural Landscapes"
  (submitted 17/02/2022 by India): Ficus-based, grown by Khasi communities, 75+ villages, early-19th-century accounts,
  latex for waterproofing, sacred groves, "God, nature and humans are an indivisible whole".
- Ludwig, Middleton, Gallenmueller, Rogers & Speck, "Living bridges using aerial roots of Ficus elastica - an
  interdisciplinary perspective", Scientific Reports 9:12226 (2019), nature.com: 2-52.7 m, several hundred years,
  bamboo framework, implant/shorten/thicken, inosculation, generations of builders, bridge #50 still not fully
  functional after 66 years, residents' ~200-year estimate for a Nongriat bridge, cites Yule 1844.
- TUM press release 18 Nov 2019 (Ludwig): 74 bridges analysed, more than 50 m, several hundred years, decades if not
  centuries, inosculation like wound healing, knowledge hardly ever written down, Baubotanik, living buildings cool
  cities.
- Lt. H. Yule, "Notes on the Kasia Hills, and People", Journal of the Asiatic Society of Bengal vol. 13 no. 152
  (1844) pp. 612-625, full scan on archive.org: the Ringhot bridge (above 80 ft, ~20 ft above water, "made by their
  grandfathers", "living bridge of great, and yearly increasing strength"), half a dozen near Cherra, one 90 ft
  span, two opposite trees planted for the purpose, caoutchouc for smearing honey baskets, husband enters his
  bride's household, the sister's son inherits.
- P. R. T. Gurdon, The Khasis (1914 ed., Cornell scan on archive.org): "long jaid na ka kynthei", descent counted
  from the mother only, the husband a stranger in his wife's home with no part in her family rites, the youngest
  daughter holds the religion and the largest share, Siemship to the eldest sister's sons, sacred groves taboo,
  the Sohpet Byneng legend, Nongjri named after a large rubber tree.
- Gazette of Meghalaya, 11 Nov 2024 (megpns.gov.in), Khyrim Syiemship Act, 2024: the Deputy Syiem is "the maternal
  nephew of the Syiem or son of the eldest sister of the Syiemsad". (khadc.nic.in did not answer from this session.)
- Khasi Hills Autonomous District (Khasi Social Custom of Lineage) Act, 1997, Gazette of Meghalaya 25 Feb 2005
  (meghalaya.gov.in PDF): "shall be a Khasi of the Kur, Jait or Clan of the mother".
- NLIU Law Review vol. XIII issue 2 (nliu.ac.in): children take the mother's clan, the youngest daughter inherits,
  "mischaracterized as matriarchal".
- JSTOR Daily (Gershon 2020, on Banerjee): the Khadduh, men marry into their wives' clans, men lead councils.
- WMO Weather & Climate Extremes archive (wmo.int) + Australian Bureau of Meteorology + US NWS HDSC tables: Cherrapunji
  26,461 mm (26.47 m), Aug 1860 - Jul 1861; 9,300 mm in July 1861.
- National Geographic (Salopek 2019), CNN (2019), Deccan Herald (30 Mar 2022), The Wire (17 May 2023), Al Jazeera
  (2013), incredibleindia.gov.in ("abode of clouds").
- Britannica refused connections from this session (HTTP 403) and is not cited. Wikimedia Commons answered direct API
  calls but the archive picker returned nothing usable, so real-photo shots carry `search` only (no `pick`);
  enhance.py tops them up at render time. Never a photo of a real person in a clip.
Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 9

# ---------------------------------------------------------------- shared look
ELDER = "@elder"
GIRL = "@daughter"
OFF = "@officer"
GORGE = ("a deep rainforest gorge in the Khasi Hills of Meghalaya: a boulder-strewn river, giant mossy rocks, ferns, "
         "betel-nut palms and huge Indian rubber trees (Ficus elastica) on both banks, waterfalls in the mist")
BRIDGE = ("a centuries-old living root bridge in a Meghalaya rainforest gorge: thick grey-brown aerial roots of an "
          "Indian rubber tree woven into a walkway and handrails across a clear turquoise stream, moss and ferns "
          "growing on the roots, flat stones laid in the walkway")
VILLAGE = ("a traditional Khasi hill village in Meghalaya: small houses of stone, wood and thatch on terraced green "
           "slopes, betel-nut palms, bamboo fences, mist drifting through pine and broadleaf trees")
HOME = ("the inside of a traditional Khasi family house in Meghalaya: a wooden-walled room around a clay hearth, "
        "woven cane baskets, a carved wooden chest, smoke rising to a dark thatched roof, a small window")
PLATEAU = ("the high grassy Cherrapunji plateau in Meghalaya at the edge of a huge sandstone escarpment: deep "
           "forested valleys below, many waterfalls pouring off the cliffs, clouds flowing over the edge")
GROVE = ("an ancient sacred forest grove in the Khasi Hills: huge moss-covered oak and rubber trees, roots over "
         "standing memorial stones, ferns, orchids, a cathedral of green, no paths cut")
CAMP = ("an 1840s British survey camp in the Khasi Hills: a canvas tent, a folding desk with a brass telescope and "
        "a leather sketchbook, porters' cane baskets, misty hills")
SKY = ("a mythic landscape of the Khasi Hills at the beginning of time: a rounded green hill rising out of the "
       "clouds, the sky hanging very low and close over the land")
CITY = ("a modern Indian city street of the near future: buildings covered in living trees and climbing figs, "
        "a footbridge made of trained living roots between two towers, cool green shade")

NOBODY = "no people visible"
VILLAGERS = ("Khasi villagers of all ages: women in checked maroon or blue jainsem cloths knotted at the shoulders "
             "with woollen shawls, men in shirts with sleeveless jackets and cloth turbans, children, seen at a "
             "respectful distance")
FAMILY = ("a Khasi family of three generations: a grandmother in a dark jainsem and shawl, her daughters, a quiet "
          "son-in-law in a sleeveless jacket, small children, warm and dignified")
BUILDERS = ("two Khasi men in their 40s in work shirts, cloth turbans and rubber boots, a cane basket on one back, "
            "hands on the roots, seen from the side")

RAIN = "heavy monsoon rain, low clouds, water streaming everywhere"
MIST = "after the rain: thick drifting mist, dripping leaves"
CLEAR = "a clear bright day after rain, deep blue sky with white clouds"
STILL = "still air indoors"

SOFT = "soft diffused light through the forest canopy, green bounce light"
GOLD = "golden-hour light, warm rim light through the mist"
STORM = "dark storm light, flashes of lightning in the clouds"
FIRE = "warm firelight from a clay hearth, deep shadows"
DIVINE = "radiant pale-gold light from the clouds, glowing haze"

G_GREEN = "lush emerald greens and wet stone greys, soft contrast, natural documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_WARM = "warm earth tones and soft greens, gentle contrast"
G_EPIC = "painterly epic realism, deep blue and gold, cinematic haze"

AVOID = ("concrete or steel bridges, cars, phones, plastic, English text, Chinese or Japanese style, African or "
         "Native American tribal dress, feathers, war paint, spears, mocking or exotic poses, gore")

CUR = dict(P=NOBODY, S=BRIDGE, W=MIST, L=SOFT, G=G_GREEN)


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=AVOID,
      motion="zoom_in", label="", v=None, hero=False, frm=None):
    if len(moment) < 10:
        moment = f"the moment of {moment}"
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": avoid}, "motion": motion}
    if label:
        s["label"] = label
    if v:
        t0, t1, t2, cam, physics, sound = v
        s["clip"] = {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}
        s["clip_from"] = frm or "text"
        if hero:
            s["hero"] = True
    return s


def P(q, motion="zoom_in"):
    """A real archive photo shot (no label, rule 5)."""
    return {"search": q, "motion": motion}


beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="living root bridge Meghalaya",
      tag=None, callout="", sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": visual or (shots[0].get("still", {}).get("subject", shots[0].get("search", ""))[:120] if shots
                              else f"{scene['type']} graphic")}
    if reveal:
        b["reveal"] = True
    if shots:
        b["shots"] = shots
    if scene:
        b["scene"] = scene
    if callout:
        b["callout"] = callout
        if sub:
            b["callout_sub"] = sub
    beats.append(b)
    for t in ([tag] if isinstance(tag, str) else tag or []):
        TAGS.setdefault(t, []).append(len(beats) - 1)


def DOC(title, source, headline, paragraphs, highlight):
    return {"type": "document", "fact": {"title": title, "source": source, "headline": headline,
                                         "paragraphs": paragraphs, "highlight": [highlight]}}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def MAP(pins, focus, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": lb, "at": at} for ll, lb, at in pins],
                                   "routes": [{"from": a, "to": b, "at": at, "color": "#22C55E", "dashed": True}
                                              for a, b, at in routes],
                                   "focus": focus}}


def SPLIT(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": lq, "label": ll}, "right": {"search": rq, "label": rl}}}


YULE_SRC = "Lt. H. Yule, 'Notes on the Kasia Hills, and People', J. Asiatic Soc. Bengal 13 (1844), p. 613"
GURDON_SRC = "P. R. T. Gurdon, The Khasis (Govt. of Eastern Bengal and Assam; 1914 ed.)"
HYD, SOHRA, SHILLONG = [78.4867, 17.385], [91.7292, 25.2777], [91.8828, 25.576]
NONGRIAT, MAWSYNRAM, UMSNING, GUWAHATI = [91.6714, 25.251], [91.5825, 25.2988], [91.8873, 25.7455], [91.7539, 26.1806]
# from the UNESCO tentative-list table (25 deg 12' N, 91 deg 40' E etc.)
NONGJRI = [91.8, 25.1833]
SIEJ, MAWLYNNONG, RIWAI, NONGBAREH = [91.6667, 25.2], [91.9, 25.1833], [91.8833, 25.2], [92.0, 25.2167]

# ================================================================ 0 HOOK
CUR.update(P=NOBODY, S=BRIDGE, W=MIST, L=SOFT, G=G_GREEN)
B("ఈ వంతెనను ఎవరూ కట్టలేదు... ఇది పెరిగింది! ప్రతి ఏడాదీ ఇంకా బలంగా!",
  "Ee vanthenanu evaroo kattaledhu... idhi perigindhi! Prathi edaadee inkaa balangaa!", 0, [
    S("thick living tree roots stretching out across a misty jungle river and knitting together into a bridge",
      "the impossible moment: the roots crawl across the water and fuse into a walkway",
      "glistening wet bark, moss, small ferns sprouting on the roots, mist over turquoise water, a waterfall behind",
      "low wide angle from the riverbank, 24 mm lens", label="పెరిగిన వంతెన", hero=True, v=(
          "a few thin aerial roots hang from a huge rubber tree over a misty river; water flows below.",
          "in time-lapse the roots stretch across the river, twist around each other and thicken.",
          "the roots fuse into a solid living bridge with handrails; mist rolls over it.",
          "slow push in from the bank, slight rise",
          "realistic time-lapse plant growth, bark texture, flowing water; no people",
          "rushing river, dripping water, a deep organic creak")),
], tag=["grow", "stronger"])
B("ఇలాంటి వంతెన మొదలుపెడితే... సిక్స్టీ సిక్స్ ఏళ్ళైనా పూర్తి కాకపోవచ్చు! దాటేది మీ మనవళ్ళే!",
  "Ilaanti vanthena modhalupedithe... sixty six ellainaa poorthi kaakapovachhu! Dhaatedhi mee manavallee!", 0, [
    S("the end of a living root bridge where the thick roots dive into the soil of the far bank",
      "the roots gripping the earth like fingers", "wet black soil, stones clasped by roots, ferns, drops of water",
      "close-up at ground level, 35 mm lens", motion="pan_left"),
    P("Living root bridge Meghalaya"),
], tag=["grow", "decades"])
B("ఇది కట్టుకథ కాదు. ఎయిటీన్ ఫార్టీ ఫోర్‌లో ఒక బ్రిటిష్ ఇంజనీర్ ఇలా రాశాడు.",
  "Idhi kattukatha kaadhu. Eighteen forty fourlo oka British engineer ilaa raashaadu.", 0,
  scene=DOC("Notes on the Kasia Hills, and People", YULE_SRC, "A LIVING BRIDGE",
            ["On the top of a huge boulder by the river side, grows a large India rubber tree, clasping the stone "
             "in its multitude of roots.",
             "There they have struck firmly into the earth, and now form a living bridge of great, and yearly "
             "increasing strength."],
            "now form a living bridge of great, and yearly increasing strength"),
  callout="1844", sub="లెఫ్టినెంట్ హెన్రీ యూల్", tag=["yule", "stronger"])
B("కానీ ఈ వంతెనలు పెంచిన ప్రజల కథ... ఇంకా షాకింగ్.",
  "Kaani ee vanthenalu penchina prajala katha... inkaa shocking.", 0, [
    S("a Khasi hill village seen across a misty valley, smoke rising from the roofs", "the people behind the bridges",
      "terraced slopes, betel-nut palms, a footpath winding down into the gorge", "wide establishing shot, 35 mm",
      P=VILLAGERS, Sx=VILLAGE, W=MIST, L=GOLD, G=G_WARM),
    P("Khasi village Meghalaya"),
])
B("అక్కడ పిల్లలకు తండ్రి ఇంటి పేరు కాదు... తల్లి వంశం పేరే వస్తుంది!",
  "Akkada pillalaku thandri inti peru kaadhu... thalli vamsham peree vasthundhi!", 0, [
    S(f"{GIRL} holding a small child's hand at the doorway of her family house", "a child of the mother's clan",
      "a carved wooden door, a cane basket, marigolds in a tin can, soft mist", "medium shot, 50 mm lens",
      P=f"{GIRL} and a small Khasi child in a wool cap", Sx=VILLAGE, W=MIST, L=GOLD, G=G_WARM,
      label="తల్లి పేరు!"),
], tag="mothername")
B("పెళ్ళయ్యాక అమ్మాయి అత్తారింటికి వెళ్ళదు... అబ్బాయే భార్య ఇంటికి వెళ్తాడు!",
  "Pellayyaaka ammaayi atthaarintiki velladhu... abbaayee bhaarya intiki velthaadu!", 0, [
    S("a young Khasi groom carrying a small cloth bundle walking up the steps to his bride's family house",
      "he moves into her home", "the bride's family waiting at the door, smiles, a bamboo fence, wet stone steps",
      "medium wide from behind the groom, 35 mm lens", P=FAMILY, Sx=VILLAGE, W=CLEAR, L=GOLD, G=G_WARM),
    P("Khasi house Meghalaya"),
], reveal=True, tag="husband")
B("పూర్వీకుల ఇల్లు, ఆస్తి... ఇంట్లో అందరికంటే చిన్న కూతురికే దక్కుతాయి, కొడుకులకు కాదు.",
  "Poorveekula illu, aasthi... intlo andharikante chinna koothurikee dhakkuthaayi, kodukulaku kaadhu.", 0, [
    S(f"{GIRL} standing at the hearth of an old family house, holding a brass key on a cord", "the keeper of the home",
      "smoke curling to the thatch, cane baskets, an old wooden chest", "medium close-up, 50 mm lens",
      P=GIRL, Sx=HOME, W=STILL, L=FIRE, G=G_MYST),
], tag="khadduh")
B("ఇది ఏ విదేశంలోనో కాదు... మన దేశంలోనే, మేఘాలయ కొండల్లో!",
  "Idhi e videshamlono kaadhu... mana dheshamlone, Meghaalaya kondallo!", 0,
  scene=MAP([(HYD, "హైదరాబాద్", 0.4), (SHILLONG, "షిల్లాంగ్", 2.0), (SOHRA, "చిరపుంజి", 2.6)],
            [[76.5, 15.5], [94.0, 27.5]], [(HYD, SOHRA, 1.0)]))
B("ఖాసీలు వేర్లతో వంతెనలు ఎలా పెంచారు? వంశానికి తల్లి పేరే ఎందుకు?",
  "Khaaseelu verlatho vanthenalu elaa penchaaru? Vamshaaniki thalli peree endhuku?", 0, [
    S("a living root bridge glowing in a shaft of light, a Khasi elder's hand resting on the root railing",
      "two mysteries in one frame", "moss, drops of water, the elder's weathered knuckles", "close-up, 85 mm lens",
      P=ELDER, label="రెండు రహస్యాలు"),
])
B("ఈ రెండు రహస్యాలు... చివరికి ఒకే చోట కలుస్తాయి. చివరి వరకూ చూడండి.",
  "Ee rendu rahasyaalu... chivariki oke chota kalusthaayi. Chivari varakoo choodandi.", 0, [
    S(f"{ELDER} and {GIRL} walking across a living root bridge into the mist, seen from behind",
      "the journey begins", "roots, stones, mist swallowing the far bank", "wide shot from behind, 35 mm lens",
      P=f"{ELDER} and {GIRL}"),
    P("Meghalaya root bridge mist"),
])

# ================================================================ 1 THE WETTEST PLACE
CUR.update(P=NOBODY, S=PLATEAU, W=RAIN, L=STORM, G=G_MYST)
B("ముందు... ఈ వంతెనలు అసలు ఎందుకు అవసరం అయ్యాయో చూద్దాం.",
  "Mundhu... ee vanthenalu asalu endhuku avasaram ayyaayo chooddhaam.", 1, [
    S("dark monsoon clouds pouring over the edge of a high plateau into deep green valleys", "the rain arrives",
      "dozens of waterfalls, wet grass bending in the wind", "aerial wide shot, 24 mm lens", motion="pan_right"),
    P("Cherrapunji monsoon clouds"),
])
B("మేఘాలయ అనే పేరుకు సంస్కృతంలో... మేఘాలకు నిలయం, అంటే మేఘాల ఇల్లు అని అర్థం.",
  "Meghaalaya ane peruku samskruthamlo... meghaalaku nilayam, ante meghaala illu ani artham.", 1, [
    S("clouds resting on green hilltops like a white sea, a lone village on a ridge", "the abode of clouds",
      "rolling clouds, pine trees poking through, soft morning sun", "aerial wide shot, 35 mm lens",
      W=MIST, L=GOLD, G=G_GREEN, label="మేఘాలయ"),
    P("Meghalaya clouds hills"),
], tag="abode")
B("ఇక్కడ మేఘాలు నిజంగానే... కొండల మధ్యలో, ఊళ్ళ మీదే తేలుతుంటాయి.",
  "Ikkada meghaalu nijangaane... kondala madhyalo, oolla meedhe thelunttaayi.", 1, [
    S("a cloud flowing slowly through a Khasi village street between houses", "walking inside a cloud",
      "wet stone path, tin roofs dripping, a dog on a step", "eye-level wide shot, 28 mm lens", P=VILLAGERS,
      Sx=VILLAGE, W=MIST, L=SOFT, G=G_GREEN),
    P("Sohra Meghalaya village"),
])
B("ఖాసీ కొండల్లో ఒక చిన్న ఊరు ఉంది... దాని పేరు చిరపుంజి.",
  "Khaasee kondallo oka chinna ooru undhi... dhaani peru Chirapunji.", 1,
 [
    S("the small hill town of Cherrapunji on the edge of the plateau, wrapped in rain clouds", "Cherrapunji",
      "tin roofs, a church spire, green slopes, clouds pouring over the cliff", "aerial wide shot, 24 mm lens",
      P=NOBODY, Sx=PLATEAU, W=RAIN, L=STORM, G=G_MYST, label="చిరపుంజి"),
    P("Cherrapunji town"),
])
B("ఎయిటీన్ సిక్స్టీ ఆగస్టు నుంచి... ఎయిటీన్ సిక్స్టీ వన్ జులై వరకూ...",
  "Eighteen sixty August nunchi... eighteen sixty one July varakoo...", 1, [
    S("an old 19th-century brass rain gauge on a wooden post overflowing in a downpour", "the record year begins",
      "a hand-written ledger under a dripping wooden shelter, an inkwell", "close-up, 50 mm lens", W=RAIN,
      L=STORM, G=G_MYST),
], tag="rain")
B("ఆ పన్నెండు నెలల్లో అక్కడ కురిసిన వర్షం... ఇరవై ఆరు మీటర్లకు పైగా!",
  "Aa pannendu nelallo akkada kurisina varsham... iravai aaru meetarlaku paigaa!", 1, [
    S("a tall measuring pole in a valley with water marks rising past the height of an eight-storey building",
      "the scale of the rain made visible", "rain sheets, a tiny human-sized marker at the bottom for scale",
      "low angle looking up, 24 mm lens", label="26 మీటర్లు"),
], reveal=True, tag="rain")
B("ఒక్క ఏడాదిలో ఇంత వర్షం... ప్రపంచంలో ఇంకెక్కడా నమోదు కాలేదు.",
  "Okka edaadhilo intha varsham... prapanchamlo inkekkadaa namodhu kaaledhu.", 1,
  scene=DOC("Greatest 12-Month Rainfall", "World Meteorological Organization, Weather & Climate Extremes Archive",
            "WORLD RECORD", ["Greatest 12-Month Rainfall 26.47 m (1042.0\"; 86.8')",
                             "Record date/period 08 Aug 1860 – 07 Jul 1861", "Cherrapunji India"],
            "Greatest 12-Month Rainfall 26.47 m (1042.0\"; 86.8')"),
  callout="26,461 మి.మీ.", sub="ఆగ 1860 - జులై 1861", tag="rain")
B("ఈ రికార్డు ఈ రోజుకీ... ప్రపంచ వాతావరణ సంస్థ జాబితాలో అలాగే ఉంది.",
  "Ee record ee rojukee... prapancha vaathaavarana samstha jaabithaalo alaage undhi.", 1, [
    S("an old leather-bound weather ledger open on a desk beside a 19th-century rain gauge, rain at the window",
      "the record stands", "faded ink columns, a brass gauge, a candle", "close-up, 50 mm lens", W=RAIN, L=STORM,
      G=G_MYST, avoid="readable words, English text, phones, gore"),
], tag="rain")
B("అంటే ఒక ఎనిమిది అంతస్తుల భవనం... నిలువునా పూర్తిగా మునిగేంత నీళ్ళు!",
  "Ante oka enimidhi anthasthula bhavanam... niluvunaa poorthigaa munigeintha neellu!", 1, [
    S("a translucent column of rainwater as tall as an eight-storey building standing on the plateau",
      "a surreal measure of one year of rain", "clouds above, a lone tree for scale, sheets of rain",
      "wide low angle, 24 mm lens"),
], tag="rain")
B("ఒక్క ఎయిటీన్ సిక్స్టీ వన్ జులై నెలలోనే... తొమ్మిది మీటర్లకు పైగా పడింది.",
  "Okka eighteen sixty one July nelalone... thommidhi meetarlaku paigaa padindhi.", 1, [
    S("a flooded rainforest valley in a monsoon cloudburst, waterfalls everywhere", "July 1861",
      "trees bending, white water, lightning far away", "aerial wide shot, 24 mm lens", Sx=GORGE),
    P("Nohkalikai Falls Cherrapunji"),
], tag="july")
B("ఈ వర్షం అంతా... కొండల మీద నుంచి లోయల్లోకి దూకుతుంది.",
  "Ee varsham anthaa... kondala meedha nunchi loyalloki dhookuthundhi.", 1, [
    S("water pouring off a sandstone cliff edge in a dozen white ribbons into a gorge", "the hills empty into the valleys",
      "spray, rainbows in the mist, wet green ledges", "wide shot, 35 mm lens", motion="pan_left"),
    P("Seven Sisters Falls Meghalaya"),
])
B("కొండల మీద చిన్న చిన్న వాగులు... ఒక్క రాత్రిలో ఉగ్రమైన నదులుగా మారిపోతాయి.",
  "Kondala meedha chinna chinna vaagulu... okka raathrilo ugramaina nadhulugaa maaripothaayi.", 1, [
    S("a calm jungle stream turning into a roaring brown torrent in a gorge", "the flash flood",
      "boulders, uprooted bamboo tumbling, spray", "low wide angle at the water, 24 mm lens", Sx=GORGE, W=RAIN,
      L=STORM, G=G_MYST, v=(
          "a small clear stream trickles between mossy boulders in heavy rain.",
          "brown flood water surges round the bend and swallows the stones.",
          "the torrent roars past, carrying broken bamboo poles downstream.",
          "static low camera, slight shake",
          "realistic water physics, spray and foam; no people",
          "rain, a rising roar of water, knocking stones")),
], tag="monsoon")
B("అవతలి ఒడ్డున పొలం, మార్కెట్, బంధువుల ఊరు... కానీ దాటేదెలా?",
  "Avathali odduna polam, market, bandhuvula ooru... kaani dhaatedhelaa?", 1, [
    S("a Khasi farmer with a cane basket on his back standing at the edge of a flooded river, looking across",
      "no way across", "fields and a village visible on the far bank through rain", "over-the-shoulder, 50 mm lens",
      P="a Khasi farmer in his 40s in a shirt, sleeveless jacket and cloth turban, a cane basket on his back",
      Sx=GORGE, W=RAIN, L=STORM, G=G_MYST),
], tag="monsoon")
B("ఈ కొండల లోతైన లోయలన్నీ... కిందికి బంగ్లాదేశ్ మైదానాల వైపు దిగుతాయి.",
  "Ee kondala lothaina loyalannee... kindhiki Bangladesh maidhaanaala vaipu dhiguthaayi.", 1, [
    S("deep forested ravines falling from the Meghalaya plateau towards flat green plains far below", "down to the plains",
      "rivers glinting in the valleys, clouds below the ridges", "aerial wide shot, 24 mm lens", Sx=PLATEAU,
      W=MIST, L=GOLD, G=G_GREEN),
    P("Meghalaya plateau Bangladesh plains view"),
], tag="monsoon")
B("చెక్క వంతెన ఈ తేమకు కుళ్ళిపోతుంది. వెదురు వంతెన వరదలో కొట్టుకుపోతుంది.",
  "Chekka vanthena ee themaku kullipothundhi. Vedhuru vanthena varadhalo kottukupothundhi.", 1,
  scene=CHECK("వంతెన ఏది?", [("చెక్క: కుళ్ళిపోతుంది", False, 0.6), ("వెదురు: కొట్టుకుపోతుంది", False, 2.2),
                             ("ఇనుము: తుప్పు పడుతుంది", False, 3.6)]), tag="rot")
B("ఇనుము, సిమెంట్ ఖరీదు... పైగా ఈ తేమలో త్వరగా తుప్పు పడుతుంది.",
  "Inumu, cement khareedhu... paigaa ee themalo thvaragaa thuppu paduthundhi.", 1, [
    S("a rusted, broken iron footbridge hanging over a jungle river, vines growing over it", "steel loses here",
      "orange rust flakes, a snapped cable, moss", "medium shot, 50 mm lens", Sx=GORGE, W=MIST, L=SOFT,
      G=G_GREEN, avoid="people, cars, English text, gore"),
], tag="rot")
B("అప్పుడు ఖాసీ పూర్వీకులు... ప్రకృతినే చూసి, ఒక అద్భుతమైన ఆలోచన చేశారు.",
  "Appudu Khaasee poorveekulu... prakruthine choosi, oka adhbhuthamaina aalochana chesaaru.", 1, [
    S("Khasi ancestors of long ago studying a giant rubber tree whose roots grip a boulder by a river",
      "the idea is born", "firelight on faces, the river glinting, roots like ropes", "medium wide, 35 mm lens",
      P="three Khasi men and a woman of long ago in plain hand-woven cloths and shawls", Sx=GORGE, W=MIST, L=GOLD,
      G=G_EPIC),
    P("Ficus elastica aerial roots"),
])
B("బతికున్న చెట్టు వేర్లతోనే ఒక వంతెన పెంచితే? చనిపోయిన చెక్కతో కాదు!",
  "Brathikunna chettu verlathone oka vanthena penchithe? Chanipoyina chekkatho kaadhu!", 1, [
    S("a huge living rubber tree on a riverbank, its long aerial roots dangling over the water", "the living idea",
      "sunlight through the leaves, glossy dark-green Ficus leaves, roots swaying", "low angle, 24 mm lens",
      Sx=GORGE, W=MIST, L=GOLD, G=G_GREEN, label="బతికున్న వంతెన"),
], reveal=True, tag="grow")
B("ఆ చెట్టు ఏంటి? దాని వేర్లను నది మీదుగా ఎలా వంచారు?",
  "Aa chettu enti? Dhaani verlanu nadhi meedhugaa elaa vanchaaru?", 1, [
    S("close-up of a dangling aerial root tip swinging over rushing water", "the question",
      "drops falling from the root tip, white water below", "macro shot, 100 mm lens", Sx=GORGE, W=MIST, L=SOFT),
    P("rubber tree roots river Meghalaya"),
])

# ================================================================ 2 HOW A BRIDGE IS GROWN
CUR.update(P=NOBODY, S=GORGE, W=MIST, L=SOFT, G=G_GREEN)
B("ఆ చెట్టు పేరు... ఫైకస్ ఎలాస్టికా. మనం రబ్బర్ చెట్టు అంటాం.",
  "Aa chettu peru... Ficus Elastica. Manam rubber chettu antaam.", 2, [
    S("a giant Indian rubber tree (Ficus elastica) with glossy leaves and a curtain of aerial roots", "the tree",
      "big oval leathery leaves, grey bark, buttress roots", "wide low angle, 24 mm lens", label="ఫైకస్ ఎలాస్టికా"),
    P("Ficus elastica tree"),
], tag="ficus")
B("ఈ చెట్టు కొమ్మల నుంచి... గాల్లోకి వేర్లు వేలాడుతూ పెరుగుతాయి.",
  "Ee chettu kommala nunchi... gaalloki verlu velaaduthoo peruguthaayi.", 2, [
    S("dozens of thin aerial roots hanging from the branches of a rubber tree like curtains", "roots in the air",
      "root tips not yet touching the ground, mist, light shafts", "medium shot, 50 mm lens", motion="pan_right"),
    P("aerial roots Ficus"),
], tag="ficus")
B("వాటిని ఏరియల్ రూట్స్ అంటారు. అవి తాళ్ళలా బలంగా ఉంటాయి.",
  "Vaatini aerial roots antaaru. Avi thaallalaa balangaa untaayi.", 2, [
    S("a strong rope-like aerial root being gripped and tugged by a man's hands", "strong as rope",
      "fibres of the root, rain drops, the hand's calluses", "close-up, 85 mm lens", P=BUILDERS),
], tag="ficus")
B("మామూలుగా ఈ వేర్లు... నిలువుగా కిందికి, నేల వైపే దిగుతాయి.",
  "Maamoolugaa ee verlu... niluvugaa kindhiki, nela vaipe dhiguthaayi.", 2,
  scene=SPLIT("Ficus aerial roots hanging", "నిలువుగా", "Living root bridge Meghalaya", "అడ్డంగా"), tag="train")
B("ఖాసీలు ఏం చేశారంటే... వాటిని అడ్డంగా, నది మీదుగా తిప్పారు.",
  "Khaaseelu em chesaarante... vaatini addangaa, nadhi meedhugaa thippaaru.", 2, [
    S("two Khasi builders guiding a long young root horizontally over a stream along a bamboo pole",
      "turning a root sideways", "lashings of cane, mist, the stream below", "medium wide, 35 mm lens", P=BUILDERS),
], tag="train")
B("ముందు నది ఒడ్డున... ఒక రబ్బర్ చెట్టు మొక్కను నాటుతారు.",
  "Mundhu nadhi odduna... oka rubber chettu mokkanu naatuthaaru.", 2, [
    S(f"{ELDER} pressing a young rubber-tree cutting into the soil beside a river", "the first step",
      "muddy hands, a small sapling with three leaves, river stones", "close-up, 50 mm lens", P=ELDER),
    P("Ficus elastica sapling"),
], tag="train")
B("వేర్లకు దారి చూపడానికి... వెదురు బొంగులతో ఒక చట్రం కడతారు.",
  "Verlaku dhaari choopadaaniki... vedhuru bongulatho oka chattram kadathaaru.", 2, [
    S("a bamboo scaffold stretched across a gorge from a young rubber tree, thin roots tied along it",
      "the guide frame", "cane lashings, green bamboo poles, mist", "wide shot, 35 mm lens", P=BUILDERS),
], tag="train")
B("కొన్ని చోట్ల... లోపల తొలిచిన పోక చెట్టు కాండాల మీదుగా వేర్లను నడిపిస్తారు.",
  "Konni chotla... lopala tholichina poka chettu kaandaala meedhugaa verlanu nadipisthaaru.", 2, [
    S("a hollowed-out betel-nut palm trunk laid across a stream like a pipe, a young root running along it",
      "the betel-nut guide", "split palm trunk, the root's pale tip, moss", "close-up, 50 mm lens"),
], tag="train")
B("చిన్న వేరు నెమ్మదిగా... ఆ దారిలోనే అవతలి ఒడ్డుకు పాకుతుంది.",
  "Chinna veru nemmadhigaa... aa dhaarilone avathali odduku paakuthundhi.", 2, [
    S("a pale young root tip creeping along a bamboo guide towards the far bank", "slowly, year by year",
      "dew on the root tip, the far bank blurred", "macro tracking shot, 100 mm lens", motion="pan_left"),
])
B("కొన్నేళ్ళకు అవతలి ఒడ్డు చేరగానే... ఆ వేరు చివరను మట్టిలోకి గట్టిగా నాటేస్తారు.",
  "Konnellaku avathali oddu cheragaane... aa veru chivaranu mattiloki gattigaa naatesthaaru.", 2, [
    S("a Khasi builder pushing the end of a long root into the soil of the far bank", "planting the root",
      "wet earth, stones placed around the root, a cane basket nearby", "close-up, 35 mm lens", P=BUILDERS),
], tag="train")
B("అప్పుడే... ప్రకృతి తనంతట తానే చేసే అసలు మ్యాజిక్ మొదలవుతుంది.",
  "Appude... prakruthi thanantha thaane chese asalu magic modhalavuthundhi.", 2, [
    S("a young root bridge glowing faintly in a shaft of sunlight in the mist", "the magic starts",
      "light rays, floating spores, dew", "wide shot, 35 mm lens", L=GOLD, G=G_EPIC),
    P("Meghalaya root bridge"),
])
B("నేలలో పట్టుకున్న వేరు... బిగుసుకుని, లావెక్కి, కొత్త వేర్లు పుట్టిస్తుంది.",
  "Nelalo pattukunna veru... bigusukuni, laavekki, kottha verlu puttisthundhi.", 2, [
    S("a root anchored in the ground pulling taut and thick, small daughter roots sprouting from it", "tightening",
      "fresh pale root branches, bark texture", "close-up, 85 mm lens"),
], tag="inosc")
B("టూ థౌజండ్ నైంటీన్‌లో సైంటిస్టులు ఇలా రాశారు... వేర్లు కుంచించుకుపోయి, లావెక్కుతాయి.",
  "Two thousand nineteenlo scientistulu ilaa raashaaru... verlu kunchinchukupoyi, laavekkuthaayi.", 2,
  scene=DOC("Living bridges using aerial roots of Ficus elastica", "Scientific Reports 9:12226 (2019)",
            "ROOTS THAT TIGHTEN",
            ["When they reach the opposite bank, the roots are implanted.",
             "They then shorten, start to thicken and produce daughter roots, which are trained (wound and "
             "directed) similarly."],
            "They then shorten, start to thicken and produce daughter roots"), tag="inosc")
B("టెన్షన్ వుడ్ అనే గట్టి కలప... పక్క వేర్లను ఒకదానికొకటి బలంగా నొక్కి ఉంచుతుంది.",
  "Tension wood ane gatti kalapa... pakka verlanu okadhaanikokati balangaa nokki unchuthundhi.", 2, [
    S("two parallel roots pressed tightly together along their length, bark squeezed at the contact line",
      "the squeeze", "bark ridges, moss, droplets, a cane tie", "macro shot, 100 mm lens", Sx=BRIDGE),
], tag="inosc")
B("రెండు వేర్లను కలిపి ముడేస్తే... కొన్నేళ్ళకు అవి ఒక్కటిగా అతుక్కుపోతాయి!",
  "Rendu verlanu kalipi mudesthe... konnellaku avi okkatigaa athukkupothaayi!", 2, [
    S("two living roots twisted into a knot slowly fusing into one smooth joint", "two become one",
      "bark merging, a seam disappearing, moss, drops of water", "macro shot, 100 mm lens", label="అతుక్కున్న వేర్లు",
      v=("two separate roots are twisted around each other in a loose knot.",
         "in time-lapse the roots swell and press together; the bark around the knot smooths.",
         "the knot becomes one seamless joint as if it had always been one root.",
         "slow macro push in",
         "realistic time-lapse bark growth; no hands, no people",
         "a soft creak of wood, forest ambience"), frm="still"),
], reveal=True, tag="inosc")
B("దీన్ని సైన్స్‌లో ఇనాస్క్యులేషన్ అంటారు... అంటే చెట్లలో సహజంగా జరిగే అంటుకట్టు.",
  "Dheenni sciencelo inosculation antaaru... ante chetlalo sahajangaa jarige antukattu.", 2, [
    S("a fully fused node where four roots grew into one solid knot on a root bridge", "natural grafting",
      "smooth bark, moss rings, the river below", "close-up, 50 mm lens", Sx=BRIDGE),
    P("inosculation roots"),
], tag="inosc")
B("చెట్టుకు గాయం మానినట్టే... రెండు వేర్ల మధ్య అడ్డు కరిగిపోతుంది.",
  "Chettuku gaayam maaninatte... rendu verla madhya addu karigipothundhi.", 2, [
    S("a healed scar on a root where two roots met, the bark grown over like a healed wound", "the wound heals",
      "callus ridges, wet bark, a beetle", "macro shot, 100 mm lens", Sx=BRIDGE),
], tag="inosc")
B("కొన్నాళ్ళకు ఏ వేరు ఎక్కడ మొదలైందో... సైంటిస్టులు కూడా కనిపెట్టలేనంతగా కలిసిపోతాయి.",
  "Konnaallaku e veru ekkada modhalaindho... scientistulu koodaa kanipettalenanthagaa kalisipothaayi.", 2, [
    S("a dense lattice of fused roots under a bridge's walkway, impossible to tell one root from another",
      "one living web", "light through the gaps, mosses, ferns", "low angle from below the bridge, 24 mm lens",
      Sx=BRIDGE),
], tag="inosc")
B("అలా అల్లుకున్న వేర్లు... ఒక వల లాంటి బలమైన చట్రంగా మారతాయి.",
  "Alaa allukunna verlu... oka vala laanti balamaina chattrangaa maarathaayi.", 2, [
    S("a whole living root bridge seen from the side: a net-like truss of roots spanning a stream", "the frame",
      "stones laid into the deck, roots as handrails", "wide side view, 35 mm lens", Sx=BRIDGE),
    P("living root bridge Nongriat"),
], tag="inosc")
B("నడిచేటప్పుడు చేతితో పట్టుకునే రెయిలింగ్ కూడా... అదే వేర్లతోనే పెంచుతారు.",
  "Nadichetappudu chethitho pattukune railing koodaa... adhe verlathone penchuthaaru.", 2, [
    S("a hand sliding along a smooth living-root handrail on a bridge", "the living railing",
      "polished bark where hands touch, moss elsewhere", "close-up tracking, 50 mm lens", Sx=BRIDGE,
      P="a Khasi woman's hand with a silver ring, a shawl sleeve", motion="pan_right"),
], tag="rail")
B("ఊరివాళ్ళు వంతెన మీద నాచు, పరాన్న మొక్కలు తీసేసి... కొత్త వేర్లు కడుతుంటారు.",
  "Oorivaallu vanthena meedha naachu, paraanna mokkalu theesesi... kottha verlu kaduthuntaaru.", 2, [
    S("Khasi villagers scraping moss off a root bridge and tying a young root onto the railing", "maintenance day",
      "cane ties, a small knife, a basket of moss, stones laid on the path", "medium shot, 50 mm lens",
      P=BUILDERS, Sx=BRIDGE),
], tag="maint")
B("కొన్నిసార్లు రెండు ఊళ్ళ ప్రజలంతా కలిసి... ఒకే వంతెనను కాపాడుకుంటారు.",
  "Konnisaarlu rendu oolla prajalanthaa kalisi... oke vanthenanu kaapaadukuntaaru.", 2, [
    S("villagers from both banks meeting in the middle of a root bridge carrying stones and cane", "two villages, one bridge",
      "smiles, baskets, mist over the river", "wide shot, 35 mm lens", P=VILLAGERS, Sx=BRIDGE),
    P("Khasi villagers root bridge"),
], tag="maint")
B("కానీ ఒక్క విషయం... ఇది ఒక్క ఏడాదిలో అయ్యే పని కాదు.",
  "Kaani okka vishayam... idhi okka edaadhilo ayye pani kaadhu.", 2,
  scene=CHECK("ఒక వంతెన పెంచాలంటే", [("మొక్క నాటాలి", True, 0.5), ("వేర్లకు దారి చూపాలి", True, 1.6),
                                    ("పదుల ఏళ్ళు ఓపిక", True, 2.8)]), tag="decades")
B("ఒక వంతెన పూర్తి కావడానికి... పదుల ఏళ్ళు, కొన్నిసార్లు వందల ఏళ్ళు!",
  "Oka vanthena poorthi kaavadaaniki... padhula ellu, konnisaarlu vandhala ellu!", 2, [
    S("a time-lapse-like collage feeling: the same river crossing with a thin root, then a thick root bridge",
      "decades in one frame", "seasons changing in the trees, mist", "wide static shot, 35 mm lens", Sx=BRIDGE),
], tag="decades")
B("సైంటిస్టులు చూసిన ఒక వంతెన... సిక్స్టీ సిక్స్ ఏళ్ళ తర్వాత కూడా పూర్తి కాలేదు!",
  "Scientistulu choosina oka vanthena... sixty six ella tharvaatha koodaa poorthi kaaledhu!", 2, [
    S("an unfinished living root bridge: thick roots reaching only two thirds across a stream", "still growing",
      "bamboo supports still in place, mist", "wide shot, 35 mm lens", Sx=GORGE, label="66 ఏళ్ళు"),
], reveal=True, tag="decades")
B("అంటే ఒక వంతెన మొదలుపెట్టిన తాత... బహుశా దాని మీద ఎప్పుడూ నడవకపోవచ్చు.",
  "Ante oka vanthena modhalupettina thaatha... bahushaa dhaani meedha eppudoo nadavakapovachhu.", 2, [
    S(f"{ELDER} sitting on a rock beside a half-grown root bridge, looking at it quietly", "he may never cross it",
      "his walking stick, mist, the roots reaching out", "medium shot, 50 mm lens", P=ELDER, L=GOLD, G=G_WARM),
], tag="gen")
B("అతని మనవళ్ళు నడుస్తారు. ఎన్నో తరాలు కలిసి... ఒకే వంతెన పెంచుతాయి.",
  "Athani manavallu nadusthaaru. Enno tharaalu kalisi... oke vanthena penchuthaayi.", 2, [
    S("three generations of a Khasi family tending roots on a bridge together", "generations at work",
      "a boy tying a root, a man guiding it, the elder pointing", "medium wide, 35 mm lens",
      P=f"{ELDER}, a man in his 40s and a boy of 10", Sx=BRIDGE),
    P("Khasi root bridge"),
], tag="gen")
B("ఇంకో విచిత్రం... ఈ వంతెనలు పాతబడే కొద్దీ బలం పెరుగుతుంది!",
  "Inko vichithram... ee vanthenalu paathabade koddhee balam peruguthundhi!", 2, [
    S("an ancient, massive root bridge with roots as thick as tree trunks", "older means stronger",
      "deep moss, ferns, roots like stone pillars", "low wide angle, 24 mm lens", Sx=BRIDGE, label="ఇంకా బలంగా"),
], tag="stronger")
B("ఇనుప వంతెన ఏళ్ళు గడిచే కొద్దీ బలహీనం అవుతుంది... ఇది మాత్రం రివర్స్.",
  "Inupa vanthena ellu gadiche koddhee balaheenam avuthundhi... idhi maathram reverse.", 2,
  scene=SPLIT("rusted iron bridge", "ఇనుము", "living root bridge Meghalaya", "వేర్లు"), tag="stronger")
B("మరి ఈ వంతెనల గురించి ప్రపంచానికి... మొదట రాసి చెప్పిన వ్యక్తి ఎవరు?",
  "Mari ee vanthenala gurinchi prapanchaaniki... modhata raasi cheppina vyakthi evaru?", 2, [
    S("an old leather notebook lying open on a mossy root, a pencil sketch of a root bridge on the page",
      "the first record", "ink, rain drops on paper, a brass compass", "close-up, 50 mm lens", Sx=BRIDGE),
])

# ================================================================ 3 1844: THE ENGINEER'S NOTEBOOK
CUR.update(P=OFF, S=GORGE, W=MIST, L=SOFT, G=G_WARM)
B("ఎయిటీన్ ఫార్టీ ఫోర్... ఒక యువ బ్రిటిష్ ఆర్మీ ఇంజనీర్ ఖాసీ కొండలకు వచ్చాడు.",
  "Eighteen forty four... oka yuva British army engineer Khaasee kondalaku vachhaadu.", 3, [
    S(f"{OFF} walking down a steep forest path with Khasi porters carrying cane baskets", "arriving in the hills",
      "1840s kit, a walking stick, mist, ferns", "wide shot, 35 mm lens",
      P=f"{OFF} and two Khasi porters in hand-woven cloths"),
    P("Henry Yule"),
], tag="yule")
B("అతని పేరు హెన్రీ యూల్. బెంగాల్ ఇంజనీర్స్‌లో ఒక యువ లెఫ్టినెంట్.",
  "Athani peru Henry Yule. Bengal Engineerslo oka yuva Lieutenant.", 3, [
    S(f"{OFF} writing in a leather notebook at a folding desk in a canvas tent", "the engineer's notes",
      "a brass telescope, an oil lamp, a map of the hills", "medium shot, 50 mm lens", Sx=CAMP, L=FIRE),
], tag="yule")
B("చిరపుంజి కింద లోయలో, హెన్రీ యూల్ ఒక నదిని దాటాల్సి వచ్చింది.",
  "Chirapunji kindha loyalo, Henry Yule oka nadhini dhaataalsi vachhindhi.", 3, [
    S(f"{OFF} standing on a riverbank in a deep valley, orange and citron trees around, looking at the water",
      "a river to cross", "betel palms, a huge rubber tree upstream, mist", "wide shot from behind, 35 mm lens"),
], tag="yule")
B("ఒడ్డున ఒక పెద్ద బండరాయి మీద... ఒక భారీ రబ్బర్ చెట్టు పెరుగుతోంది.",
  "Odduna oka peddha bandaraayi meedha... oka bhaaree rubber chettu perugutthondhi.", 3, [
    S("a giant rubber tree growing on top of a huge riverside boulder", "the tree on the rock",
      "roots pouring over the boulder like a waterfall of wood", "low wide angle, 24 mm lens", P=NOBODY),
    P("Ficus roots boulder"),
], tag="yule")
B("దాని వేర్లు ఆ రాయిని... వందల చేతులతో పట్టుకున్నట్టు చుట్టేశాయి.",
  "Dhaani verlu aa raayini... vandhala chethulatho pattukunnattu chuttesaayi.", 3, [
    S(f"{OFF} staring up at a rubber tree whose roots clasp a giant boulder, roots reaching out over the river",
      "the officer's astonishment", "his hand on the roots, sunlight in the leaves", "low angle, 35 mm lens",
      v=("the officer stands at the foot of the boulder looking up; leaves move in the breeze.",
         "the camera rises past the roots clasping the stone up to the tree's crown.",
         "it reveals the long roots stretching out across the river like a bridge.",
         "slow crane up and tilt",
         "realistic leaves and mist; the man moves only slightly; the tree does not move",
         "river, birds, wind in leaves"), frm="still"),
], tag="yule")
B("ఆ వేర్లు నది మీదుగా సాగి... అవతలి ఒడ్డులో లోతుగా పాతుకుపోయాయి.",
  "Aa verlu nadhi meedhugaa saagi... avathali odduloo lothugaa paathukupoyaayi.", 3, [
    S("long roots spanning a river and plunging into the far bank", "anchored", "stones, mud, ferns, river",
      "wide side view, 35 mm lens", P=NOBODY, Sx=BRIDGE),
], tag="yule")
B("ఒక వేరు పైన చేతి పట్టు... ఇంకో వేరు కింద నడిచే దారి!",
  "Oka veru paina chethi pattu... inko veru kindha nadiche dhaari!", 3,
  scene=DOC("Notes on the Kasia Hills, and People", YULE_SRC, "RAIL AND FOOTWAY",
            ["Two great roots run directly one over the other, and the secondary shoots from the upper have been "
             "bound round, and grown into the lower, so that the former affords at once a hand-rail and suspending "
             "chain, the latter a footway."],
            "the former affords at once a hand-rail and suspending chain, the latter a footway"), tag="yule")
B("వంతెన పొడవు ఎయిటీ అడుగులకు పైనే. నీళ్ళ నుంచి ఇరవై అడుగుల ఎత్తు.",
  "Vanthena podavu eighty adugulaku paine. Neella nunchi iravai adugula etthu.", 3, [
    S(f"{OFF} measuring a living root bridge with a long cloth tape, a porter holding the other end",
      "measuring the bridge", "the tape across the walkway, river twenty feet below", "wide shot, 35 mm lens",
      P=f"{OFF} and a Khasi porter", Sx=BRIDGE, label="80 అడుగులు"),
], tag="yule")
B("ఈ వంతెన ఎవరు కట్టారని అడిగితే... ఊరి వాళ్ళు ఒకటే మాట చెప్పారు.",
  "Ee vanthena evaru kattaarani adigithe... oori vaallu okate maata cheppaaru.", 3, [
    S(f"{OFF} asking a group of Khasi villagers at the bridge, an interpreter between them", "the question",
      "cane baskets, betel leaves, the bridge behind", "medium wide, 35 mm lens",
      P=f"{OFF}, {ELDER} and villagers", Sx=BRIDGE),
], tag="yule")
B("ఈ వంతెనను మా తాతలు పెంచారు... అని ఆ ఊరి వాళ్ళు అంటారు!",
  "Ee vanthenanu maa thaathalu penchaaru... ani aa oori vaallu antaaru!", 3, [
    S(f"{ELDER} smiling and pointing back at the old root bridge with pride", "our grandfathers made it",
      "the bridge glowing in the light, children peeking", "medium close-up, 50 mm lens", P=ELDER, L=GOLD,
      label="తాతల వంతెన", v=(
          "the old man listens, then smiles slowly.",
          "he turns and points at the root bridge behind him.",
          "the camera follows his hand to the bridge in golden mist.",
          "gentle pan from face to bridge",
          "natural face and hand motion, the bridge stays still",
          "river, a soft laugh, birds"), frm="still"),
], reveal=True, tag="grand")
B("యూల్ మొదట... ఇలాంటి వంతెన ఇదొక్కటే, అనుకోకుండా జరిగింది అనుకున్నాడు.",
  "Yule modhata... ilaanti vanthena idhokkate, anukokundaa jarigindhi anukunnaadu.", 3, [
    S(f"{OFF} sketching the bridge in his notebook by lamplight, frowning in thought", "just an accident?",
      "the sketch, a pencil, rain on the tent", "close-up, 50 mm lens", Sx=CAMP, L=FIRE),
], tag="yule3")
B("కానీ తర్వాత... చిరపుంజి చుట్టూ ఇలాంటి వంతెనలు ఎన్నో కనిపించాయి.",
  "Kaani tharvaatha... Chirapunji chuttoo ilaanti vanthenalu enno kanipinchaayi.", 3, [
    S(f"{OFF} on a ridge looking down at several root bridges across different streams in the valley",
      "a regular practice", "mist layers, waterfalls, tiny bridges", "aerial wide shot, 24 mm lens", Sx=PLATEAU),
    P("root bridges Cherrapunji"),
], tag="yule3")
B("ఒకటి... తొంభై అడుగుల పొడవు! రెండు చెట్లను ఎదురెదురుగా కావాలనే నాటారు.",
  "Okati... thombhai adugula podavu! Rendu chetlanu edhurrdhurugaa kaavaalane naataaru.", 3,
  scene=CHECK("యూల్ నోట్‌బుక్, 1844", [("80 అడుగులకు పైగా వంతెన", True, 0.5), ("చిరపుంజి దగ్గర ఆరు వంతెనలు", True, 1.8),
                                    ("90 అడుగుల స్పాన్", True, 3.0)]),
  callout="90 అడుగులు", tag="yule3")
B("ఇంకో విషయం యూల్ రాశాడు... ఖాసీలు ఈ చెట్టు పాలతో రబ్బర్ చేసేవారు.",
  "Inko vishayam Yule raashaadu... Khaaseelu ee chettu paalatho rubber chesevaaru.", 3, [
    S("white latex dripping from a cut in rubber-tree bark into a bamboo cup", "the tree's milk",
      "sticky white drops, bark, leaves", "macro shot, 100 mm lens", P=NOBODY),
    P("rubber latex tapping"),
], tag="latex")
B("ఆ రబ్బర్‌తో... తేనె బుట్టలకు పూత పూసేవారు, నీళ్ళు కారకుండా!",
  "Aa rubbertho... thene buttalaku pootha poosevaaru, neellu kaarakundaa!", 3, [
    S("a Khasi woman smearing latex over a woven cane honey basket", "waterproofing", "honeycomb, cane weave",
      "close-up, 50 mm lens", P="a Khasi woman in her 50s in a jainsem and shawl", Sx=HOME, W=STILL, L=FIRE),
], tag="latex")
B("అందుకే ఈ జీవ వంతెనలకు ఖాసీ భాషలో పేరు... జింగ్‌కియెంగ్ జ్రి.",
  "Andhuke ee jeeva vanthenalaku Khaasee bhaashalo peru... Jingkieng Jri.", 3, [
    S("a living root bridge at dawn with mist rising, the full span visible", "Jingkieng Jri",
      "the stream, stones, ferns", "wide shot, 35 mm lens", P=NOBODY, Sx=BRIDGE, label="జింగ్‌కియెంగ్ జ్రి"),
], tag="name")
B("రబ్బర్ చెట్టు పేరు మీదే... నోంగ్‌జ్రి అనే ఒక ఊరే ఉంది.",
  "Rubber chettu peru meedhe... Nongjri ane oka oore undhi.", 3, [
    S("a giant rubber tree at the centre of a Khasi village, stones beneath its roots", "a village named after a tree",
      "houses around, children playing at a distance", "wide shot, 35 mm lens", P=VILLAGERS, Sx=VILLAGE),
], tag="name")
B("ఇప్పుడు లెక్కపెడితే... సెవెంటీ ఫైవ్ కంటే ఎక్కువ ఊళ్ళలో ఈ వంతెనలు ఉన్నాయి.",
  "Ippudu lekkapedithe... seventy five kante ekkuva oollalo ee vanthenalu unnaayi.", 3,
  scene=MAP([(NONGRIAT, "నోంగ్రియాట్", 0.5), (SIEJ, "సియెజ్", 1.2), (RIWAI, "రివాయ్", 1.9),
             (MAWLYNNONG, "మాలిన్‌నోంగ్", 2.5), (NONGBAREH, "నోంగ్‌బరే", 3.1)], [[91.5, 25.05], [92.15, 25.4]]),
  callout="75+ ఊళ్ళు", tag="villages")
B("జర్మనీ సైంటిస్టులు మూడు ఏళ్ళు తిరిగి... సెవెంటీ ఫోర్ వంతెనలు పరిశీలించారు.",
  "Germany scientistulu moodu ellu thirigi... seventy four vanthenalu parisheelinchaaru.", 3, [
    S("researchers in rain jackets measuring a root bridge with a tape and a laser meter", "the study",
      "notebooks, a camera on a tripod, a Khasi guide", "medium wide, 35 mm lens",
      P="two researchers in rain jackets and a Khasi guide in a turban, faces not in focus", Sx=BRIDGE),
], tag="study")
B("వాళ్ళు గుర్తించిన సెవెంటీ వన్ వంతెనల్లో సిక్స్టీ ఎయిట్... వర్షారణ్య లోయల్లోనే ఉన్నాయి.",
  "Vaallu gurthinchina seventy one vanthenallo sixty eight... varshaaranya loyallone unnaayi.", 3, [
    S("a deep rainforest valley with several root bridges visible along a river far below", "the valleys",
      "layers of mist, waterfalls, dense canopy", "aerial wide shot, 24 mm lens", P=NOBODY, Sx=GORGE),
], tag="study")
B("పొడవు రెండు మీటర్ల నుంచి... దాదాపు ఫిఫ్టీ త్రీ మీటర్ల వరకూ!",
  "Podavu rendu meetarla nunchi... dhaadhaapu fifty three meetarla varakoo!", 3, [
    S("an extremely long living root bridge spanning a wide river gorge", "the longest bridges",
      "the far end lost in mist, waterfalls", "aerial wide shot, 24 mm lens", P=NOBODY, label="53 మీటర్లు"),
    P("long root bridge Meghalaya"),
], tag="length")
B("సైంటిస్టుల అంచనా ప్రకారం... కొన్ని వంతెనల వయసు వందల ఏళ్ళు ఉంటుంది.",
  "Scientistula anchanaa prakaaram... konni vanthenala vayasu vandhala ellu untundhi.", 3, [
    S("an ancient root bridge with roots as thick as pillars, covered in moss and ferns", "centuries old",
      "fallen leaves, mist", "low wide angle, 24 mm lens", P=NOBODY, Sx=BRIDGE),
], tag="hundreds")
B("నోంగ్రియాట్ ఊరి ఒక వంతెన... దాదాపు రెండు వందల ఏళ్ళ నాటిదని ఊరివాళ్ళు చెప్తారు.",
  "Nongriat oori oka vanthena... dhaadhaapu rendu vandhala ella naatidhani oorivaallu chepthaaru.", 3, [
    S("a two-level living root bridge in a jungle valley with a turquoise pool below", "Nongriat",
      "stone steps, roots, pool, mist", "wide shot, 35 mm lens", P=NOBODY, Sx=BRIDGE),
    P("Nongriat double decker root bridge"),
], tag="nongriat")
B("ఎయిటీన్ ఫార్టీ ఫోర్‌లోనే అవి తాతల కాలం నాటివి... మరి మొదటి వంతెన ఎప్పటిది?",
  "Eighteen forty fourlone avi thaathala kaalam naativi... mari modhati vanthena eppatidhi?", 3, [
    S("a root bridge disappearing into thick mist, the far end invisible", "the first bridge?",
      "dark roots, white mist, dripping", "wide static shot, 35 mm lens", P=NOBODY, Sx=BRIDGE, G=G_MYST),
], tag="grand")

# ================================================================ 4 THE MOTHER'S NAME
CUR.update(P=FAMILY, S=VILLAGE, W=CLEAR, L=GOLD, G=G_WARM)
B("ఇప్పుడు ఈ వంతెనల్ని పెంచిన ప్రజల ఇంటికి వెళ్దాం... ఖాసీల ఇంటికి.",
  "Ippudu ee vanthenalni penchina prajala intiki veldhaam... Khaaseela intiki.", 4, [
    S("a Khasi family house on a hillside at golden hour, smoke from the roof, a garden of oranges",
      "entering the home", "wooden walls, a tin roof, flowers in tins", "wide shot, 35 mm lens"),
    P("Khasi traditional house"),
])
B("ఖాసీలకు ఒక పాత సామెత ఉంది... లాంగ్ జైద్ నా కా కింథెయి.",
  "Khaaseelaku oka paatha saametha undhi... Long jaid na ka kynthei.", 4, [
    S(f"a Khasi grandmother telling something to {GIRL} by the hearth", "the old saying",
      "firelight, a cup of tea, woven baskets", "medium close-up, 50 mm lens",
      P=f"a Khasi grandmother in her 70s in a dark jainsem and shawl, and {GIRL}", Sx=HOME, W=STILL, L=FIRE),
], tag="clan")
B("అంటే అర్థం... స్త్రీ నుంచే వంశం పుట్టింది. ఆమే మూలం.",
  "Ante artham... sthree nunche vamsham puttindhi. Aame moolam.", 4, [
    S("a family tree drawn as roots growing from a single woman at the base", "from the woman, the clan",
      "the roots spreading into many branches of children and grandchildren, painted style", "wide, 35 mm lens",
      P=NOBODY, Sx=HOME, L=FIRE, G=G_EPIC, label="స్త్రీ నుంచే వంశం"),
], tag="clan")
B("వంద ఏళ్ళ క్రితం ఒక బ్రిటిష్ అధికారి... తన పుస్తకంలో ఇలా రాశాడు.",
  "Vandha ella kritham oka British adhikaari... thana pusthakamlo ilaa raashaadu.", 4,
  scene=DOC("The Khasis", GURDON_SRC + ", ch. III", "FROM THE MOTHER ONLY",
            ["The Khasi saying is, \" long jaid na ka kynthei \" (from the woman sprang the clan).",
             "The Khasis, when reckoning descent, count from the mother only."],
            "The Khasis, when reckoning descent, count from the mother only."), tag="clan")
B("ఖాసీలు తమ వంశాన్ని... తండ్రి వైపు నుంచి కాదు, తల్లి వైపు నుంచి మాత్రమే లెక్కపెడతారు.",
  "Khaaseelu thama vamshaanni... thandri vaipu nunchi kaadhu, thalli vaipu nunchi maathrame lekkapedathaaru.", 4,
  scene=SPLIT("Telugu family portrait", "మన దగ్గర: తండ్రి వంశం", "Khasi women Meghalaya", "ఖాసీలు: తల్లి వంశం"),
  tag="clan")
B("ఒకే ముత్తవ్వ సంతానం అంతా... ఒకే గర్భం అని పిలుచుకుంటారు.",
  "Oke mutthavva santhaanam anthaa... oke garbham ani piluchukuntaaru.", 4, [
    S("a big Khasi clan gathering of many relatives around an old grandmother in a village courtyard",
      "one womb", "food on banana leaves, children, a stone courtyard", "wide shot, 35 mm lens", P=VILLAGERS),
], tag="clan")
B("పిల్లలకు తండ్రి ఇంటి పేరు కాదు... తల్లి వంశం పేరే వస్తుంది.",
  "Pillalaku thandri inti peru kaadhu... thalli vamsham peree vasthundhi.", 4, [
    S(f"{GIRL} writing a clan name in a school notebook for a small child", "the mother's name",
      "a wooden table, a pencil, the child watching", "close-up, 50 mm lens",
      P=f"{GIRL} and a small Khasi child", Sx=HOME, W=STILL, L=SOFT, avoid="concrete, cars, phones, English text, readable words, Chinese or Japanese style, gore"),
], tag="mothername")
B("ఇది కేవలం ఒక పాత ఆచారం మాత్రమే కాదు... ఒక చట్టం కూడా!",
  "Idhi kevalam oka paatha aachaaram maathrame kaadhu... oka chattam koodaa!", 4,
  scene=DOC("Khasi Social Custom of Lineage Act, 1997", "Gazette of Meghalaya, 25 February 2005",
            "CLAN OF THE MOTHER",
            ["every person born of a legal marriage – (a) whose parents are or were both Khasi, shall be a Khasi "
             "of the Kur, Jait or Clan of the mother"],
            "shall be a Khasi of the Kur, Jait or Clan of the mother"),
  callout="1997 చట్టం", tag="act")
B("నైంటీన్ నైంటీ సెవెన్ ఖాసీ హిల్స్ కౌన్సిల్ చట్టం... తల్లి వంశమే బిడ్డ వంశం అంటుంది.",
  "Nineteen ninety seven Khaasee Hills Council chattam... thalli vamshame bidda vamsham antundhi.", 4, [
    S("an old Indian government gazette lying on a wooden table beside a cup of tea", "the law",
      "paper texture, a seal, soft window light", "close-up, 50 mm lens", P=NOBODY, Sx=HOME, W=STILL, L=SOFT,
      avoid="concrete, cars, phones, English text, readable words, Chinese or Japanese style, gore"),
], tag="act")
B("మరి పెళ్ళి సంగతి ఏంటి? ఇక్కడే అసలు ట్విస్ట్ ఉంది.",
  "Mari pelli sangathi enti? Ikkade asalu twist undhi.", 4, [
    S("a Khasi wedding procession on a hill path, families in their best clothes", "the wedding",
      "silver and gold ornaments, flowers, a drum", "wide shot, 35 mm lens", P=VILLAGERS),
    P("Khasi wedding"),
])
B("మన తెలుగు ఇళ్ళలో పెళ్ళయ్యాక కొత్త కోడలు... అత్తారింటికి వెళ్తుంది కదా?",
  "Mana Telugu illalo pellayyaaka kottha kodalu... atthaarintiki velthundhi kadhaa?", 4, [
    S("a Telugu bride in a silk saree with jasmine stepping into her in-laws' house over a rice pot",
      "our custom", "a kalasham of rice at the threshold, turmeric on the steps, relatives", "medium shot, 50 mm",
      P="a Telugu bride in a red silk saree, jasmine in her hair, relatives in sarees and dhotis",
      Sx="a South Indian house threshold with a carved wooden door, rangoli, mango leaves", W=STILL, L=GOLD),
])
B("కానీ ఖాసీల్లో... కొత్త అల్లుడే తన సామాను సర్దుకుని భార్య ఇంటికి వెళ్తాడు!",
  "Kaani Khaaseello... kottha alludee thana saamaanu sardhukuni bhaarya intiki velthaadu!", 4, [
    S("a young Khasi groom being welcomed into his bride's family house by her mother and grandmother",
      "the groom moves in", "a doorway, warm faces, his small bundle of belongings", "medium wide, 35 mm lens",
      label="అల్లుడే వస్తాడు", v=(
          "a young man with a cloth bundle stands at the gate of a hillside house.",
          "the bride's mother opens the door and gestures him in with a smile.",
          "he steps inside; the family gathers around him.",
          "slow push in from the gate",
          "natural walking and gestures; faces stay consistent",
          "birds, soft voices, a door creak"), frm="still"),
], reveal=True, tag="husband")
B("యూల్ కూడా ఎయిటీన్ ఫార్టీ ఫోర్‌లోనే రాశాడు... భర్త భార్య ఇంట్లోకే చేరతాడని.",
  "Yule koodaa eighteen forty fourlone raashaadu... bhartha bhaarya intlooke cherathaadani.", 4, [
    S("an 1840s notebook page with a pencil sketch of a Khasi house, lamplight", "Yule's note",
      "the notebook, a pencil, rain on canvas", "close-up, 50 mm lens", P=NOBODY, Sx=CAMP, W=STILL, L=FIRE),
], tag="husband")
B("గర్డన్ రాశాడు... కనీసం సిద్ధాంతంలో, భార్య ఇంట్లో భర్త ఒక పరాయివాడు.",
  "Gurdon raashaadu... kaneesam siddhaanthamlo, bhaarya intlo bhartha oka paraayivaadu.", 4, [
    S("a Khasi husband sitting a little apart at the edge of a family gathering in his wife's house",
      "the outsider", "the family around the hearth, his quiet smile", "medium wide, 35 mm lens", Sx=HOME,
      W=STILL, L=FIRE),
], tag="husband")
B("భార్య కుటుంబం చేసే పూజల్లో కూడా... అతనికి ఎలాంటి పాత్ర ఉండదు అని రాశాడు.",
  "Bhaarya kutumbam chese poojallo koodaa... athaniki elaanti paathra undadhu ani raashaadu.", 4, [
    S("women of a Khasi family performing a small household rite with rice and a rooster feather",
      "the women's rites", "a woven tray, rice grains, betel leaves", "close-up, 50 mm lens",
      P="Khasi women of a family in jainsem cloths", Sx=HOME, W=STILL, L=FIRE, G=G_MYST),
], tag="husband")
B("మరి ఇంటి ఆస్తి ఎవరికి దక్కుతుంది? పెద్ద కొడుకుకా? కాదు.",
  "Mari inti aasthi evariki dhakkuthundhi? Peddha kodukukaa? Kaadhu.", 4, [
    S("an old wooden family chest and a hillside house seen through a window", "who inherits?",
      "the chest's brass lock, sunlight", "close-up, 50 mm lens", P=NOBODY, Sx=HOME, W=STILL, L=SOFT),
])
B("ఇంట్లో అందరికంటే చిన్న కూతురికి... కా ఖాద్దుహ్ అని పేరు.",
  "Intlo andharikante chinna koothuriki... Ka Khadduh ani peru.", 4, [
    S(f"{GIRL} standing proudly in the doorway of her family house", "Ka Khadduh",
      "the house behind her, a shawl over her shoulders, mist below", "medium shot, 50 mm lens", P=GIRL,
      label="కా ఖాద్దుహ్"),
], tag="khadduh")
B("పూర్వీకుల ఇల్లు, కుటుంబ ఆస్తిలో అందరికంటే పెద్ద భాగం... ఆమెకే!",
  "Poorveekula illu, kutumba aasthilo andharikante peddha bhaagam... aamekee!", 4,
  scene=CHECK("ఖాసీ కుటుంబం", [("పిల్లలకు తల్లి వంశం", True, 0.4), ("భర్త భార్య ఇంటికి", True, 1.4),
                               ("చిన్న కూతురికి ఇల్లు", True, 2.4)]), tag=["khadduh", "mothername", "husband"])
B("కానీ అది కేవలం సుఖం కాదు... దానితో పాటు ఒక పెద్ద బాధ్యత.",
  "Kaani adhi kevalam sukham kaadhu... dhaanitho paatu oka peddha baadhyatha.", 4, [
    S(f"{GIRL} carrying firewood and a water pot up the steps of her house", "the weight of duty",
      "steep stone steps, mist, a basket", "medium wide, 35 mm lens", P=GIRL),
])
B("ఆమె ముసలి తల్లిదండ్రుల్ని చూసుకోవాలి. పెళ్ళికాని అన్నదమ్ములు, అక్కచెల్లెళ్ళకు ఆశ్రయం ఇవ్వాలి.",
  "Aame musali thallidhandrulni choosukovaali. Pellikaani annadhammulu, akkachellellaku aashrayam ivvaali.", 4, [
    S(f"{GIRL} serving food to her elderly parents and an unmarried brother at the hearth", "caring for all",
      "rice, a pot of stew, steam, smiles", "medium shot, 50 mm lens",
      P=f"{GIRL}, her parents in their 70s and a brother of 30", Sx=HOME, W=STILL, L=FIRE),
], tag="khadduh")
B("కుటుంబ పూజలు, ఆచారాలు... ఆమె ఇంట్లోనే, ఆమె చేతుల మీదుగా.",
  "Kutumba poojalu, aachaaraalu... aame intlone, aame chethula meedhugaa.", 4, [
    S(f"{GIRL} performing the family rite at home while relatives watch", "she holds the religion",
      "a woven tray, rice, an oil lamp", "medium close-up, 50 mm lens", P=f"{GIRL} and relatives", Sx=HOME,
      W=STILL, L=FIRE, G=G_MYST),
], tag="khadduh")
B("గర్డన్ రాశాడు... కుటుంబ పూజలు చేసే బాధ్యత ఆమెదే, అందుకే ఆస్తిలో పెద్ద వాటా.",
  "Gurdon raashaadu... kutumba poojalu chese baadhyatha aamedhe, andhuke aasthilo peddha vaataa.", 4, [
    S(f"{GIRL} lighting an oil lamp in the family house as relatives gather", "the duty and the share",
      "brass lamp, woven tray, warm faces", "medium close-up, 50 mm lens", P=f"{GIRL} and relatives", Sx=HOME,
      W=STILL, L=FIRE, G=G_MYST),
], tag="khadduh")
B("ఎవరికి కష్టం వచ్చినా... కుటుంబం మొత్తం పరిగెత్తేది ఖాద్దుహ్ ఇంటికే.",
  "Evariki kashtam vachhinaa... kutumbam mottham parigetthedhi Khadduh intike.", 4, [
    S("relatives arriving in the rain at a lit Khasi house, the youngest daughter opening the door",
      "the family's shelter", "umbrellas, lantern light, a warm doorway", "wide shot, 35 mm lens",
      P=f"{GIRL} and relatives", W=RAIN, L=FIRE, G=G_MYST),
], tag="khadduh")
B("ఇంకా షాకింగ్ విషయం ఒకటి ఉంది... అది రాజుల వారసత్వం!",
  "Inkaa shocking vishayam okati undhi... adhi raajula vaarasathvam!", 4, [
    S("an old Khasi chief's ceremonial gathering with a silver-ornamented headdress on a wooden seat",
      "the chief's seat", "drums, a stone platform, elders", "wide shot, 35 mm lens",
      P="Khasi elders of long ago in ceremonial turbans and silk cloths", Sx=VILLAGE, G=G_EPIC),
    P("Khasi Siem ceremony"),
])
B("ఖాసీ రాజును సియెమ్ అంటారు. రాజు కొడుకు... రాజు కాలేడు!",
  "Khaasee raajunu Syiem antaaru. Raaju koduku... raaju kaaledu!", 4, [
    S("a young Khasi man of long ago in plain work clothes walking past the chief's ceremony",
      "the chief's own son", "a cane basket on his back, the ceremony behind him", "medium shot, 50 mm lens",
      P="a Khasi man of 25 of long ago in a plain cloth and turban", Sx=VILLAGE, G=G_EPIC, label="సియెమ్"),
], tag="sister")
B("ఆ సింహాసనం... రాజు సోదరి కొడుకుకు, అంటే మేనల్లుడికి వెళ్తుంది!",
  "Aa simhaasanam... raaju sodhari kodukuku, ante menalludiki velthundhi!", 4, [
    S("a young Khasi nephew being given the ceremonial turban by elders while his mother watches",
      "the sister's son becomes chief", "drums, a silver ornament, the crowd", "medium wide, 35 mm lens",
      P="Khasi elders of long ago, a young man and his mother in silk cloths", Sx=VILLAGE, G=G_EPIC),
], reveal=True, tag="sister")
B("యూల్ రాశాడు... రాజు కొడుకు కూలీగా బతకొచ్చు, మేనల్లుడు రాజవుతాడు.",
  "Yule raashaadu... raaju koduku kooleegaa brathakochhu, menalludu raajavuthaadu.", 4,
  scene=DOC("Notes on the Kasia Hills, and People", "Lt. H. Yule, J. Asiatic Soc. Bengal 13 (1844), p. 625",
            "THE SISTER'S SON",
            ["The son has no claim to succeed his father, whether it be in the chiefship or in private property.",
             "The sister's son has the inheritance."],
            "The sister's son has the inheritance."), tag="sister")
B("అయితే ఖాసీలది స్త్రీలు పాలించే సమాజమా? కాదు... ఇక్కడే ట్విస్ట్.",
  "Ayithe Khaaseeladhi sthreelu paalinche samaajamaa? Kaadhu... ikkade twist.", 4, [
    S("a traditional Khasi village council meeting of men under a big tree on a stone platform",
      "who decides?", "elders seated on stones, a speaker standing", "wide shot, 35 mm lens",
      P="Khasi village elders, men in their 50s-70s in shirts, jackets and cloth turbans"),
    P("Khasi dorbar"),
], tag="notmatri")
B("ఊరి సంప్రదాయ సభల్లో, కౌన్సిల్స్‌లో... ఈ రోజుకీ పురుషులే నాయకులు.",
  "Oori sampradhaaya sabhallo, councilslo... ee rojukee purushule naayakulu.", 4, [
    S("close-up of an elder speaking at the village council, other men listening", "men lead the councils",
      "hands gesturing, a walking stick, mist", "close-up, 85 mm lens",
      P="Khasi village elders, men in their 50s-70s in cloth turbans"),
], tag="notmatri")
B("అందుకే నిపుణులు అంటారు... ఖాసీ సమాజం మాతృస్వామ్యం కాదు, మాతృవంశం.",
  "Andhuke nipunulu antaaru... Khaasee samaajam maathrusvaamyam kaadhu, maathruvamsham.", 4,
  scene=SPLIT("Khasi woman Meghalaya market", "వంశం: తల్లిది", "Khasi village council", "సభ: పురుషులది"),
  tag="notmatri")
B("ప్రపంచంలో ఇంకా మిగిలి ఉన్న... అతి కొద్ది మాతృవంశ సమాజాల్లో ఖాసీలు ఒకరు.",
  "Prapanchamlo inkaa migili unna... athi koddhi maathruvamsha samaajaallo Khaaseelu okaru.", 4, [
    S("a Khasi market street with women running the stalls, baskets of oranges and betel leaves", "a rare society",
      "colourful jainsem cloths, cane baskets, mist on the hills", "wide shot, 35 mm lens", P=VILLAGERS,
      Sx=VILLAGE),
    P("Khasi market women Meghalaya"),
], tag="last")
B("వంశం తల్లిది... మరి ఈ నమ్మకాలు ఎక్కడి నుంచి వచ్చాయి?",
  "Vamsham thallidhi... mari ee nammakaalu ekkadi nunchi vachhaayi?", 4, [
    S("a misty hilltop at dusk with a lone standing stone", "where did it begin?", "clouds, the last light",
      "wide shot, 24 mm lens", P=NOBODY, Sx=SKY, W=MIST, L=GOLD, G=G_MYST),
])

# ================================================================ 5 HEAVEN'S NAVEL AND THE SACRED FORESTS
CUR.update(P=NOBODY, S=SKY, W=MIST, L=DIVINE, G=G_EPIC)
B("ఖాసీల పాత జానపద కథల్లో... ఆకాశం గురించి ఒక వింత కథ ఉంది.",
  "Khaaseela paatha jaanapadha kathallo... aakaasham gurinchi oka vintha katha undhi.", 5, [
    S(f"{ELDER} telling a story to children around a fire at night", "the old story",
      "sparks rising, wide-eyed children, a dog", "medium wide, 35 mm lens",
      P=f"{ELDER} and Khasi children", Sx=HOME, W=STILL, L=FIRE, G=G_MYST),
], tag="sohpet")
B("కథ ప్రకారం... ఒకప్పుడు ఆకాశం, భూమి చాలా దగ్గరగా ఉండేవి.",
  "Katha prakaaram... okappudu aakaasham, bhoomi chaalaa dhaggaragaa undevi.", 5, [
    S("the sky hanging just above the green hills, so low that clouds touch the treetops", "heaven was near",
      "glowing clouds, tiny villages, birds", "aerial wide shot, 24 mm lens"),
], tag="sohpet")
B("ఆకాశానికి ఒక బొడ్డుతాడు ఉండేదట... అది ఒక కొండకు అతుక్కుని ఉండేది.",
  "Aakaashaaniki oka boddutthaadu undedhata... adhi oka kondaku athukkuni undedhi.", 5, [
    S("a glowing living cord linking the top of a green hill to the sky", "the navel-string of heaven",
      "the cord pulsing with soft light, clouds swirling round it", "wide low angle, 24 mm lens",
      label="స్వర్గపు బొడ్డుతాడు", v=(
          "a glowing cord stretches from a hilltop up into low clouds.",
          "light pulses slowly along the cord; clouds swirl around it.",
          "the camera rises along the cord into the glowing sky.",
          "slow crane up along the cord",
          "soft volumetric light, flowing clouds; no people",
          "a deep hum, wind")),
], tag="sohpet")
B("ఆ కొండ పేరు... ఊ సోపెట్ బ్నెంగ్. అంటే స్వర్గపు బొడ్డు.",
  "Aa konda peru... U Sohpet Byneng. Ante svargapu boddu.", 5, [
    S("a rounded green hill in mist at sunrise", "Sohpet Byneng", "pine trees on its slope, clouds",
      "wide shot, 35 mm lens", W=MIST, L=GOLD, G=G_GREEN),
    P("Sohpetbneng peak"),
], tag="sohpet")
B("షిల్లాంగ్ నుంచి గువాహాటి వెళ్ళే దారిలో... ఉమ్స్నింగ్ దగ్గర ఉంటుంది ఆ కొండ.",
  "Shillong nunchi Guwahati velle dhaarilo... Umsning dhaggara untundhi aa konda.", 5,
  scene=MAP([(SHILLONG, "షిల్లాంగ్", 0.4), (UMSNING, "ఉమ్స్నింగ్", 1.6), (GUWAHATI, "గువాహాటి", 2.8)],
            [[91.4, 25.4], [92.2, 26.35]], [(SHILLONG, GUWAHATI, 1.0)]), tag="sohpet")
B("కథ ప్రకారం... ఒక రోజు రాజ్యంలోని ప్రజలంతా కలిసి ఆ తాడును తెంపేశారు.",
  "Katha prakaaram... oka roju raajyamloni prajalanthaa kalisi aa thaadunu thempesaaru.", 5, [
    S("ancient Khasi people on a hilltop cutting the glowing cord with a blade", "the cord is cut",
      "sparks of light, wind, cloaks flying", "medium wide, 35 mm lens",
      P="Khasi people of the mythic past in hand-woven cloths and shawls, seen from behind"),
], tag="sohpet")
B("తాడు తెగగానే... ఆకాశం పైకి, చాలా దూరం వెళ్ళిపోయింది అంటారు!",
  "Thaadu thegagaane... aakaasham paiki, chaalaa dhooram vellipoyindhi antaaru!", 5, [
    S("the sky lifting far away from the earth after the cord snaps, the hills left under a vast high sky",
      "heaven rises", "the cut cord falling, clouds racing upward, golden light", "aerial wide shot, 24 mm lens",
      hero=True, v=(
          "the glowing cord snaps in a burst of light at the hilltop.",
          "the low sky lifts away upward fast; clouds stream up with it.",
          "the hills are left under a vast high blue sky; birds scatter.",
          "wide static, slight tilt up",
          "epic volumetric clouds and light; no people in close-up",
          "a snap, a deep rushing wind, then silence")),
], reveal=True, tag="sohpet")
B("ఖాసీల నమ్మకం ప్రకారం... దేవుడు, ప్రకృతి, మనిషి వేరు కాదు, ఒక్కటే.",
  "Khaaseela nammakam prakaaram... dhevudu, prakruthi, manishi veru kaadhu, okkate.", 5,
  scene=DOC("Jingkieng jri: Living Root Bridge Cultural Landscapes", "UNESCO World Heritage Centre, Tentative List "
            "ref. 6606 (2022)", "ONE WHOLE",
            ["Various indigenous stories, songs and practices celebrate a unified vision of reality -where God, "
             "nature and humans are an indivisible whole."],
            "where God, nature and humans are an indivisible whole"), tag="oneness")
B("అందుకే ఖాసీ ఊళ్ళ దగ్గర, కొండ అంచుల కింద... పవిత్ర అడవులు ఉంటాయి.",
  "Andhuke Khaasee oolla dhaggara, konda anchula kindha... pavithra adavulu untaayi.", 5,
  scene=SPLIT("Mawphlang sacred forest", "పవిత్ర అడవి", "deforested hill slope", "నరికిన కొండ"),
  tag="grove")
B("ఆ పవిత్ర అడవిలో ఒక్క చెట్టును కూడా నరకడం... పూర్తిగా నిషిద్ధం.",
  "Aa pavithra adavilo okka chettunu koodaa narakadam... poorthigaa nishiddham.", 5, [
    S("an axe left untouched, leaning against a stone at the edge of a sacred grove", "forbidden",
      "moss on the stone, dark trees beyond, a shaft of light", "close-up, 50 mm lens", Sx=GROVE, W=MIST,
      L=SOFT, G=G_MYST, label="నిషిద్ధం"),
], tag="grove")
B("అంత్యక్రియలకు తప్ప... అక్కడ చెట్టు నరకడం నేరం అని గర్డన్ రాశాడు.",
  "Anthyakriyalaku thappa... akkada chettu narakadam neram ani Gurdon raashaadu.", 5,
  scene=DOC("The Khasis", GURDON_SRC + ", ch. II", "THE SACRED GROVES",
            ["In the vicinity of the Khasi village, often just below the brow of the hill to the leeward side, are "
             "to be seen dark woods of oak and other trees.",
             "These groves are taboo, and it is an offence to cut trees therein for any purpose other than for "
             "performing funeral obsequies."],
            "it is an offence to cut trees therein for any purpose other than for performing funeral obsequies"),
  tag="grove")
B("ఊరిని కాపాడే దేవత అక్కడే ఉంటాడని... వాళ్ళ గట్టి నమ్మకం.",
  "Oorini kaapaade dhevatha akkade untaadani... vaalla gatti nammakam.", 5, [
    S("deep inside a sacred grove: an old stone slab under giant roots, a few flower offerings", "the village deity",
      "orchids, moss, a beam of light", "medium shot, 50 mm lens", Sx=GROVE, W=MIST, L=DIVINE, G=G_MYST),
], tag="grove")
B("గర్డన్ ప్రకారం ఆ అడవులు... ఊరి నుంచి కొన్ని వందల గజాల దూరంలోనే ఉంటాయి.",
  "Gurdon prakaaram aa adavulu... oori nunchi konni vandhala gajaala dhooramlone untaayi.", 5, [
    S("a Khasi village on a ridge with a dark sacred grove just below it", "the grove beside the village",
      "houses, smoke, the dark wood, terraces", "wide shot, 35 mm lens", P=NOBODY, Sx=VILLAGE, W=MIST, L=SOFT,
      G=G_GREEN),
], tag="grove")
B("ఆ అడవుల్లో ఎక్కువగా... ఓక్, రోడోడెండ్రాన్ లాంటి పెద్ద చెట్లు ఉంటాయి.",
  "Aa adavullo ekkuvagaa... oak, rhododendron laanti peddha chetlu untaayi.", 5, [
    S("red rhododendron flowers and old oak trunks inside a misty sacred grove", "oak and rhododendron",
      "red blossoms, mossy bark, ferns", "medium shot, 50 mm lens", P=NOBODY, Sx=GROVE, W=MIST, L=SOFT, G=G_GREEN),
    P("Mawphlang sacred grove trees"),
], tag="grove")
B("నోంగ్‌జ్రి ఊళ్ళో అయితే... పెద్ద రబ్బర్ చెట్టు వేర్ల కిందే ఊరి పూజ!",
  "Nongjri oollo ayithe... peddha rubber chettu verla kindhe oori pooja!", 5,
  scene=MAP([(SOHRA, "చిరపుంజి", 0.4), (NONGJRI, "నోంగ్‌జ్రి", 1.6)], [[91.55, 25.05], [92.0, 25.4]]),
  tag="name")
B("చెట్టును దేవుడిలా గౌరవించే వాళ్ళే... అదే చెట్టుతో వంతెన పెంచగలరు.",
  "Chettunu dhevudilaa gouravinche vaalle... adhe chettutho vanthena penchagalaru.", 5, [
    S(f"{ELDER} touching the trunk of a rubber tree with his forehead, a root bridge behind", "respect",
      "eyes closed, moss, the river glinting", "medium close-up, 50 mm lens", P=ELDER, Sx=BRIDGE, W=MIST,
      L=GOLD, G=G_WARM),
])
B("కానీ ఇప్పుడు ఈ వంతెనలకు... ఒక కొత్త గుర్తింపు వచ్చింది.",
  "Kaani ippudu ee vanthenalaku... oka kottha gurthimpu vachhindhi.", 5, [
    S("a living root bridge in morning light with a few visitors in raincoats admiring it", "a new chapter",
      "phones not visible, cameras in hands, mist", "wide shot, 35 mm lens",
      P="a few Indian visitors in raincoats, seen from behind", Sx=BRIDGE, W=MIST, L=GOLD, G=G_GREEN),
    P("living root bridge tourists"),
])

# ================================================================ 6 THE FIRST BRIDGE
CUR.update(P=NOBODY, S=BRIDGE, W=MIST, L=GOLD, G=G_GREEN)
B("టూ థౌజండ్ ట్వంటీ టూలో... యునెస్కో టెంటేటివ్ లిస్టులో ఈ వంతెనలు చేరాయి.",
  "Two thousand twenty twolo... UNESCO tentative listlo ee vanthenalu cheraayi.", 6, [
    S("an aerial view of a root bridge in a vast green valley", "world attention", "the river, waterfalls, mist",
      "aerial wide shot, 24 mm lens"),
    P("Meghalaya valley aerial"),
], tag="unesco")
B("యునెస్కో పేజీ ఇలా చెప్తుంది... శతాబ్దాలుగా ఈ వంతెనలు నిలబడ్డాయి.",
  "UNESCO page ilaa chepthundhi... shathaabdhaalugaa ee vanthenalu nilabaddaayi.", 6,
  scene=DOC("Jingkieng jri: Living Root Bridge Cultural Landscapes", "UNESCO World Heritage Centre, Tentative List "
            "ref. 6606 (submitted 17/02/2022)", "FOR CENTURIES",
            ["Grown by indigenous Khasi tribal communities, these structural ecosystems have performed in extreme "
             "climatic conditions for centuries.",
             "Facilitating connectivity and disaster resilience in more than 75 remote villages in and near the "
             "wettest region on Earth."],
            "these structural ecosystems have performed in extreme climatic conditions for centuries"),
  callout="2022", sub="యునెస్కో టెంటేటివ్ లిస్ట్", tag=["unesco", "villages"])
B("ప్రపంచ వారసత్వ హోదా వైపు... ఇది ఒక ముఖ్యమైన మొదటి అడుగు.",
  "Prapancha vaarasathva hodhaa vaipu... idhi oka mukhyamaina modhati adugu.", 6, [
    S("a single footstep on the stones of a root bridge walkway, mist ahead", "the first step",
      "moss, wet stones, roots", "close-up, 35 mm lens", P="a Khasi girl's bare feet, no face"),
], tag="unesco")
B("మేఘాలయ ఈ గుర్తింపు కోసం... చాలా కాలంగా ఎదురుచూస్తోంది.",
  "Meghaalaya ee gurthimpu kosam... chaalaa kaalangaa edhuruchoosthondhi.", 6, [
    S("a Khasi family standing on a hillside looking at a root bridge valley at sunrise", "a long wait",
      "mist, golden light, shawls", "wide shot from behind, 35 mm lens", P=FAMILY, Sx=PLATEAU, W=MIST, L=GOLD),
], tag="unesco")
B("జర్మనీ ఆర్కిటెక్ట్ ఫెర్డినాండ్ లుడ్విగ్... ఈ టెక్నిక్‌ను నగరాల్లో వాడాలంటున్నారు.",
  "Germany architect Ferdinand Ludwig... ee techniquenu nagaraallo vaadaalantunnaaru.", 6, [
    S("a future city building wrapped in living trees, roots trained into its balconies", "living architecture",
      "green walls, shade, people small at street level", "wide shot, 24 mm lens", Sx=CITY, W=CLEAR, L=GOLD,
      P="pedestrians far away, no faces"),
], tag="cities")
B("చెట్లతో పెరిగే భవనాలు... నగరాల వేడిని తగ్గిస్తాయి అని ఆయన ఆలోచన.",
  "Chetlatho perige bhavanaalu... nagaraala vedini thaggisthaayi ani aayana aalochana.", 6,
  scene=SPLIT("living root bridge Meghalaya", "ఖాసీ వంతెన", "vertical forest building", "రేపటి నగరం"),
  tag="cities")
B("లుడ్విగ్ మాటల్లో... ఈ సమస్యల్ని మనం ఖాసీల్లాగే ఆలోచించి ఎదుర్కోవాలి.",
  "Ludwig maatallo... ee samasyalni manam Khaaseellaage aalochinchi edhurkovaali.", 6, [
    S("a young tree sapling being planted at the foot of a city building with a living root bridge above",
      "learning from the Khasi", "soil, a small fence, green shade", "medium shot, 50 mm lens", Sx=CITY, W=CLEAR,
      L=GOLD, P="a gardener's hands only, no face"),
], tag="cities")
B("కానీ ఈ కథలో అసలు ప్రశ్న... ఇంకా జవాబు లేకుండా మిగిలే ఉంది.",
  "Kaani ee kathalo asalu prashna... inkaa javaabu lekundaa migile undhi.", 6, [
    S("a single old root bridge in deep fog, its far end lost", "the open question",
      "dark roots, white fog, silence", "wide static shot, 35 mm lens", G=G_MYST, W=MIST, L=SOFT),
])
B("మొదటి వంతెనను ఎవరు పెంచారు? ఎప్పుడు? ఈ రోజుకీ ఎవరికీ తెలియదు.",
  "Modhati vanthenanu evaru penchaaru? Eppudu? Ee rojukee evarikee theliyadhu.", 6, [
    S("an ancient root bridge glowing faintly in fog, roots older than memory", "nobody knows",
      "lichen, fog, a single drop falling", "close-up, 85 mm lens", G=G_MYST, label="ఎవరు?"),
], tag="written")
B("ఖాసీల జ్ఞానం... కాగితాల మీద కాదు, తరతరాల మాటల్లో బతికింది.",
  "Khaaseela gnaanam... kaagithaala meedha kaadhu, tharatharaala maatallo brathikindhi.", 6, [
    S(f"{ELDER} teaching a boy to twist two roots together on a bridge", "knowledge passed by hand",
      "the boy's small hands, the elder's guiding hands", "close-up, 50 mm lens",
      P=f"{ELDER} and a Khasi boy of 10"),
    P("root bridge Khasi building"),
], tag="written")
B("ఎయిటీన్ ఫార్టీ ఫోర్‌లోనే తాతల నాటివి అంటే... ఇంకెంత పాతవో?",
  "Eighteen forty fourlone thaathala naativi ante... inkentha paathavo?", 6,
  scene=CHECK("మొదటి వంతెన", [("1844: అప్పటికే తాతల నాటిది", True, 0.6), ("ఎవరు పెంచారు?", False, 2.0), ("ఎప్పుడు?", False, 3.0)]),
  tag="grand")
B("ఒక్కటి మాత్రం నిజం... ఈ వంతెనలు ఇంకా పెరుగుతూనే ఉన్నాయి.",
  "Okkati maathram nijam... ee vanthenalu inkaa peruguthoone unnaayi.", 6, [
    S("a fresh pale root tip being tied onto an old root bridge, new leaves above", "still growing",
      "dew, moss, cane tie", "macro shot, 100 mm lens", P=BUILDERS),
], tag="gen")
B("ఈ రోజు నాటిన వేరు మీద... రేపు మీ మనవళ్ళు నడుస్తారు.",
  "Ee roju naatina veru meedha... repu mee manavallu nadusthaaru.", 6, [
    S(f"a Khasi child running across a mature root bridge while {ELDER} watches from the bank smiling",
      "the promise kept", "sunlight through mist, the river sparkling", "wide shot, 35 mm lens",
      P=f"a Khasi child of 8 in a wool sweater and {ELDER}", L=GOLD, G=G_WARM, hero=True, v=(
          "the old man stands on the bank leaning on his stick, smiling.",
          "a child runs across the living root bridge, arms out for balance.",
          "the child reaches the far side and waves back; mist glows gold.",
          "slow lateral track along the bank",
          "natural running motion; the bridge does not sway unnaturally",
          "a child's laugh, the river, birds"), frm="still"),
], tag="gen")
B("ఖాసీల పాఠం ఇదే... మన కోసం కాదు, రాబోయే తరాల కోసం కట్టాలి.",
  "Khaaseela paatam idhe... mana kosam kaadhu, raaboye tharaala kosam kattaali.", 6, [
    S("a root bridge at golden hour with three generations walking across it", "the lesson",
      "long shadows, mist, warm light", "wide shot, 35 mm lens", P=FAMILY, L=GOLD, G=G_WARM, label="తరాల కోసం"),
])
B("మీ ఊళ్ళో కూడా తరతరాల నాటి చెట్టు ఉందా? కామెంట్‌లో రాయండి.",
  "Mee oollo koodaa tharatharaala naati chettu undhaa? Commentlo raayandi.", 6, [
    S("a giant old banyan tree in a South Indian village square at sunset", "your village's tree",
      "a stone platform, village houses, birds", "wide shot, 35 mm lens", P="villagers far away, no faces",
      Sx="a Telugu village square with a stone platform around an old banyan tree, tiled houses", W=CLEAR, L=GOLD,
      G=G_WARM),
])
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("a living root bridge fading into mist at dusk, fireflies over the stream", "the end",
      "glowing fireflies, dark roots, soft mist", "wide static shot, 35 mm lens", G=G_MYST, L=SOFT),
])

# ================================================================ PROOF TABLE
UNESCO = "https://whc.unesco.org/en/tentativelists/6606/"
SCIREP = "https://www.nature.com/articles/s41598-019-48652-w"
TUM = "https://www.tum.de/en/news-and-events/all-news/press-releases/details/35782"
NATGEO = "https://www.nationalgeographic.com/history/article/india-living-tree-bridges-stand-hundreds-years"
CNN = "https://amp.cnn.com/cnn/style/article/living-bridges-india-scn/index.html"
YULE = "https://archive.org/details/journalofasiati1315asia_1"
GURDON = "https://archive.org/details/cu31924024052874"
ACT = "https://www.meghalaya.gov.in/sites/default/files/acts/Khasi_Lineage_Act_1997.pdf"
NLIU = "https://nliulawreview.nliu.ac.in/wp-content/uploads/2024/06/NLIU-Law-Review_Volume-XIII-Issue-2-108-126.pdf"
JSTOR = "https://daily.jstor.org/what-does-it-mean-to-be-a-matriarchy/"
WIRE = ("https://m.thewire.in/article/rights/dispute-in-meghalaya-over-whether-st-status-should-only-go-to-those-"
        "who-keep-mothers-surname/amp")
AJ = "https://www.aljazeera.com/news/2013/10/16/meghalaya-where-women-call-the-shots"
WMO = "https://wmo.int/asu-map?map=Rain_043"
BOM = "https://www.bom.gov.au/water/designRainfalls/rainfallEvents/worldRecRainfall.shtml"
NWS = "https://www.weather.gov/owp/hdsc_world_record"
INDIA = "https://incredibleindia.gov.in/en/meghalaya"
GAZ = "https://megpns.gov.in/gazette/2024/11/11-11-24-X.pdf"   # Khyrim Syiemship Act, 2024
DH = ("https://www.deccanherald.com/india/the-living-root-bridge-of-meghalaya-in-unescos-tentative-list-for-world-"
      "heritage-site-1096176.html")


def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("The Khasi living root bridges are grown from the living aerial roots of the Indian rubber tree, Ficus "
      "elastica.", ["grow", "ficus"], "fact", [SCIREP, UNESCO, TUM],
      "Locals use these aerial roots to build living bridges, which strengthen themselves over time due to adaptive "
      "secondary growth and their capacity to form a mechanically stable structure via inosculations."),
    C("The bridges grow stronger as they age (Yule 1844: 'yearly increasing strength').", ["stronger"], "fact",
      [YULE, SCIREP, NATGEO],
      "There they have struck firmly into the earth, and now form a living bridge of great, and yearly increasing "
      "strength."),
    C("In 1844 Lt. Henry Yule of the Bengal Engineers described a living root-bridge near Cherra: a large India "
      "rubber tree on a riverside boulder, roots stretched across the stream and rooted on the other bank, one root "
      "a hand-rail and the other a footway, above eighty feet long and about twenty feet above the water.",
      ["yule"], "fact", [YULE, SCIREP],
      "The length of the bridge is above eighty feet, and its height about twenty above the water in the dry "
      "season."),
    C("Yule first thought the bridge unique, then found it a regular practice: half a dozen near Cherra, one with a "
      "ninety-foot clear span, generally made of the roots of two opposite trees apparently planted for the purpose.",
      ["yule3"], "fact", [YULE, SCIREP],
      "One I measured ninety feet in clear span. They were generally composed of the roots of two opposite trees, "
      "(apparently planted for the pur- pose), bound together in the middle."),
    C("The villagers told Yule in 1844 that the bridge had been made by their grandfathers (an oral account).",
      ["grand"], "legend", [YULE],
      "This bridge was constructed by the people of the village of Ringhot, and forms their communication with "
      "Cherra during the rains; the present generation say, it was made by their grandfathers."),
    C("Meghalaya means 'abode of clouds' (Sanskrit megha + alaya).", ["abode"], "fact", [INDIA, NATGEO],
      "The name \"Meghalaya\" is derived from the Sanskrit words 'alaya,' meaning 'abode,' and 'megha,' meaning "
      "'clouds,' signifying the state as the 'abode of clouds.'"),
    C("Cherrapunji holds the world record for 12-month rainfall: 26,461 mm (26.47 m), August 1860 to July 1861.",
      ["rain"], "fact", [BOM, NWS, WMO],
      "12 26,461 Cherrapunji, India Aug 1860 - Jul 1861"),
    C("In July 1861 alone Cherrapunji recorded 9,300 mm of rain (the one-month world record).", ["july"], "fact",
      [BOM, NWS], "31 9,300 Cherrapunji, India 1-31 Jul 1861"),
    C("In the monsoon the mountain streams swell into torrential rivers; the valleys lead down from the plateau to "
      "the plains of Bangladesh; the bridges link villages, croplands and markets.", ["monsoon"], "fact",
      [SCIREP, TUM],
      "All bridges documented here were grown as part of a river crossing path between villages or from a village "
      "to cropland or to markets."),
    C("Wood and bamboo bridges rot or are swept away; steel and concrete are expensive and rust quickly in this "
      "climate.", ["rot"], "fact", [SCIREP, TUM],
      "Where bridges made from bamboo or wood would rot and be easily swept away, and structures made from steel or "
      "concrete would be expensive, requiring outside investment and maintenance while also rusting quickly and "
      "being easily damaged"),
    C("Aerial roots grow down from the branches through the air; they are strong and rope-like.", ["ficus"], "fact",
      [SCIREP, NATGEO],
      "The locally abundant Indian rubber tree, Ficus elastica, produces strong, rope-like aerial roots"),
    C("Builders plant a Ficus elastica at the crossing and train its roots horizontally across the river along a "
      "deadwood framework (mainly bamboo) or hollowed-out betel-nut trunks, then implant them on the far bank.",
      ["train"], "fact", [SCIREP, NATGEO],
      "when lashed onto a scaffold of hollowed-out betel nut trunks, or tied to bamboo stalks, can be trained "
      "patiently over decades to grow horizontally across steep ravines and riverbanks"),
    C("Implanted roots shorten, thicken and produce daughter roots; roots pressed together fuse (inosculation), a "
      "process like wound healing, until the original roots can no longer be told apart.", ["inosc"], "fact",
      [SCIREP, TUM, CNN],
      "They then shorten, start to thicken and produce daughter roots, which are trained (wound and directed) "
      "similarly."),
    C("Handrails and railings are also made from the aerial roots.", ["rail"], "fact", [TUM, YULE],
      "Many are secured by railings and handrails also made from the aerial roots."),
    C("A living bridge takes decades if not centuries to complete; one studied bridge (#50, Siej) was still not "
      "fully functional after 66 years of growth.", ["decades"], "fact", [SCIREP, TUM, CNN],
      "The example of still not fully functional bridge number #50 with its growth time of already 66 years gives "
      "a first idea"),
    C("Many generations are involved in growing one bridge.", ["gen"], "fact", [SCIREP, TUM, UNESCO],
      "Generations of builders contribute over decades or centuries to bridge structures, rarely with a clear or "
      "consistent plan."),
    C("Yule recorded that the Khasis made a small quantity of caoutchouc (rubber), used mainly for smearing honey "
      "baskets; UNESCO notes the latex was used for waterproofing.", ["latex"], "fact", [YULE, UNESCO],
      "They manufac- ture a small quantity of caoutchouc, which they use principally for smearing baskets in which "
      "to keep honey"),
    C("The bridges are locally called Jingkieng Jri; the village of Nongjri takes its name from a large rubber tree "
      "under whose roots the village deity is worshipped.", ["name"], "fact", [UNESCO, GURDON],
      "The WArs of Nongjri worship \"u'lei lyngdoh,\" the tutelary deity of the village, under the spreading roots "
      "of a large rubber tree which gives its name to this village Nongjri."),
    C("Living root bridges serve more than 75 villages; the UNESCO tentative list was submitted in 2022.",
      ["villages", "unesco"], "fact", [UNESCO, DH],
      "Facilitating connectivity and disaster resilience in more than 75 remote villages in and near the wettest "
      "region on Earth"),
    C("A TUM-led team analysed 74 living root bridges in three expeditions (2015-2017); 68 of the 71 geo-located "
      "bridges are in the rainforest valleys.", ["study"], "fact",
      [TUM, SCIREP, CNN],
      "He analyzed 74 such living bridges together with Thomas Speck, Professor for Botanics at the University of "
      "Freiburg."),
    C("Documented bridges range from 2 m to 52.7 m in length (more than 50 m).", ["length"], "fact", [SCIREP, TUM],
      "They cover an altitude range of 57–1211 m a.m.s.l. and display a length of 2 to 52.7 m."),
    C("Maintenance means removing mosses and epiphytes and pruning and tying roots; bridges are kept by individuals, "
      "families, a village, or several communities together.", ["maint"], "fact", [SCIREP, TUM, CNN],
      "Maintenance consists of a variety of techniques: removal of mosses and epiphytes, pruning and tying of roots, "
      "laying of material (stones, soil) on the path, clearing of the associated path."),
    C("The Khasi are one of the last matrilineal societies in the world.", ["last"], "fact", [NLIU, JSTOR],
      "The Khasis and the Garos of Meghalaya are some of the last existing matrilineal societies in the world."),
    C("Some bridges are several hundred years old.", ["hundreds"], "fact", [SCIREP, TUM],
      "Stable bridges like these made of closely intertwined roots can reach more than 50 meters in length and "
      "exist for several hundreds of years"),
    C("Residents estimate a bridge in Nongriat village to be about 200 years old (an oral estimate).", ["nongriat"],
      "legend", [SCIREP],
      "According to the statement of residents/users involved in the maintenance the bridge in Nongriat village "
      "(#6) is estimated to be ca. 200 years old"),
    C("Khasi saying 'long jaid na ka kynthei' (from the woman sprang the clan); descent is counted from the mother "
      "only; clans trace their origin to a female ancestor.", ["clan"], "fact", [GURDON, JSTOR, NLIU],
      "The Khasis, when reckoning descent, count from the mother only"),
    C("Khasi children take their mother's clan name.", ["mothername"], "fact", [NLIU, ACT, WIRE, AJ],
      "In these societies, children assume the mother's last name/clan identity, and the youngest daughters inherit "
      "the ancestral property."),
    C("The Khasi Social Custom of Lineage Act, 1997 says a child of two Khasi parents is a Khasi of the clan of the "
      "mother.", ["act"], "fact", [ACT, WIRE],
      "every person born of a legal marriage – (a) whose parents are or were both Khasi, shall be a Khasi of the "
      "Kur, Jait or Clan of the mother"),
    C("The husband moves into his wife's household; in theory he is a stranger there and takes no part in her "
      "family's rites.", ["husband"], "fact", [YULE, GURDON, JSTOR, WIRE],
      "The husband does not take his bride to his own home, but enters her household"),
    C("The youngest daughter (Ka Khadduh) inherits the ancestral home and the largest share, performs the family "
      "rites, and looks after parents and unmarried siblings.", ["khadduh"], "fact", [GURDON, JSTOR, NLIU, AJ],
      "The youngest daughter in a family, the Khadduh, inherits the largest share of family property and the "
      "ancestral home, which she uses to support her parents, her sisters, and their families."),
    C("A Khasi chief's (Siem's) son does not succeed him; the succession goes to his sister's son (the Khyrim "
      "Syiemship Act, 2024 still names the Syiem's maternal nephew as Deputy Syiem).", ["sister"],
      "fact", [YULE, GURDON, GAZ],
      "The son has no claim to succeed his father, whether it be in the chief- ship or in private property. The "
      "sister's son has the inheritance."),
    C("Khasi society is matrilineal, not matriarchal: men lead the traditional councils.", ["notmatri"], "fact",
      [JSTOR, NLIU],
      "That's because, at the level of states and villages, men lead Khasi political institutions such as the "
      "court system, and only men are allowed in local councils."),
    C("Khasi legend: heaven and earth were once close, linked by the navel-string of heaven to the hill U Sohpet "
      "Byneng near Sumer/Umsning on the Gauhati-Shillong road; when people cut it, heaven rose high.", ["sohpet"],
      "legend", [GURDON],
      "This navel - string of heaven, re- sembling flesh, linked a hill near Sumer with heaven. ... After they had "
      "cut it, the navel-string became short; and, as soon as it short- ened, heaven then ascended high."),
    C("Khasi belief celebrates a vision in which God, nature and humans are an indivisible whole.", ["oneness"],
      "legend", [UNESCO],
      "Various indigenous stories, songs and practices celebrate a unified vision of reality -where God, nature and "
      "humans are an indivisible whole."),
    C("Khasi villages keep sacred groves, generally a few hundred yards from the village, mainly of oak and "
      "rhododendron; cutting trees in them is an offence except for funeral rites; the village deity is worshipped "
      "there.", ["grove"], "fact", [GURDON, UNESCO],
      "These groves are taboo, and it is an offence to cut trees therein for any purpose other than for performing "
      "funeral obsequies."),
    C("Ferdinand Ludwig (TUM) proposes using the technique in modern architecture; living buildings can cool "
      "cities.", ["cities"], "fact", [TUM, SCIREP],
      "Prof. Ferdinand Ludwig of the Technical University of Munich (TUM) has investigated these special structures "
      "and proposes integrating this extraordinary building technique in modern architecture."),
    C("Khasi bridge-building knowledge was hardly ever written down; the bridges were only fragmentarily documented.",
      ["written"], "fact", [TUM, SCIREP],
      "Knowledge about the traditional Khasi building techniques has hardly ever been put down in writing in the "
      "past"),
]

board = {
    "topic": "Khasi people of Meghalaya: living root bridges and the matrilineal family",
    "category": "culture",
    "angle": "a bridge nobody built, only grew, that gets stronger every year (Lt. Henry Yule's 1844 account), the "
             "world's wettest 12 months that made it necessary, how roots are trained and fuse, and the same "
             "people's matrilineal family: the mother's clan name, the husband who moves in, the youngest daughter "
             "who keeps the home, the chief's sister's son; plus the Sohpet Byneng legend and the sacred groves",
    "title": "ఈ వంతెనను ఎవరూ కట్టలేదు... పెరిగింది?! | Meghalaya's Living Root Bridges & the Khasi",
    "thumbnail_text": "కట్టలేదు|పెంచారు?!",
    "thumbnail_visual": "a huge ancient living root bridge over a glowing turquoise jungle river in heavy mist, "
                        "giant twisted tree roots forming the walkway and handrails; one clear mystery detail: two "
                        "thick roots visibly fused into one knot in the middle of the bridge; a tiny human figure "
                        "on the bridge for scale; saturated emerald, turquoise and gold, eerie and awe-inspiring",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "తల్లి పేరే|ఇంటి పేరు!",
         "visual": "a Khasi grandmother, mother and daughter in maroon jainsem cloths standing in a misty doorway, "
                   "a root bridge glowing in the valley behind them, warm gold light"},
        {"text": "26 మీటర్ల|వర్షం?!",
         "visual": "a monsoon cloudburst over a jungle gorge, dozens of waterfalls, a living root bridge still "
                   "standing above a raging brown river, lightning"},
    ],
    "description": [
        "ఈ వంతెనను ఎవరూ కట్టలేదు... పెంచారు! మేఘాలయ ఖాసీ కొండల్లో రబ్బర్ చెట్టు వేర్లతో పెరిగే జీవ వంతెనలు, "
        "ప్రతి ఏడాదీ ఇంకా బలంగా. ఎయిటీన్ ఫార్టీ ఫోర్‌లో ఒక బ్రిటిష్ ఇంజనీర్ చూసిన మొదటి వంతెన నుంచి, "
        "ప్రపంచ రికార్డు వర్షం పడిన చిరపుంజి వరకూ, వేర్లు ఎలా అతుక్కుపోతాయో సైన్స్‌తో సహా.",
        "అదే ఖాసీ ప్రజల కుటుంబం: పిల్లలకు తల్లి వంశం పేరు, భార్య ఇంటికి వెళ్ళే భర్త, ఇంటిని కాపాడే చిన్న కూతురు "
        "కా ఖాద్దుహ్, రాజు కొడుకు కాదు మేనల్లుడికి సింహాసనం, స్వర్గపు బొడ్డుతాడు కథ, పవిత్ర అడవులు... అన్నీ "
        "ఆధారాలతో.",
        "Meghalaya's living root bridges (Jingkieng Jri) are grown by the Khasi from the aerial roots of the Indian "
        "rubber tree, Ficus elastica, trained across rivers until they fuse by inosculation, and they grow stronger "
        "with age. We follow Lt. Henry Yule's 1844 account, Cherrapunji's world-record 26,461 mm year (1860-61), "
        "the 2019 Scientific Reports study of 74 bridges, the 2022 UNESCO tentative listing, and the Khasi "
        "matrilineal family: the mother's clan name, the Ka Khadduh, and the sister's son as heir. Strongest "
        "sources: UNESCO tentative list 6606; Ludwig et al., Scientific Reports 9:12226 (2019); Yule, J. Asiatic "
        "Soc. Bengal 13 (1844); Gurdon, The Khasis; Khasi Social Custom of Lineage Act, 1997.",
    ],
    "tags": ["living root bridges", "Meghalaya", "Khasi tribe", "Jingkieng Jri", "Cherrapunji", "Nongriat",
             "matrilineal society", "Khasi culture Telugu", "Ficus elastica", "root bridge Telugu",
             "Northeast India", "Telugu documentary", "Telugu facts", "hidden cultures of India", "Ka Khadduh"],
    "chapters": ["పెరిగిన వంతెన", "ప్రపంచంలోనే తడి నేల", "వేర్లతో వంతెన ఎలా?", "ఎయిటీన్ ఫార్టీ ఫోర్: ఇంజనీర్ నోట్‌బుక్",
                 "తల్లి పేరు, తల్లి ఇల్లు", "స్వర్గపు బొడ్డుతాడు", "మొదటి వంతెన ఎవరిది?"],
    "sources": [
        {"title": "UNESCO Tentative List 6606: Jingkieng jri, Living Root Bridge Cultural Landscapes", "url": UNESCO},
        {"title": "Ludwig et al., Living bridges using aerial roots of Ficus elastica, Scientific Reports (2019)",
         "url": SCIREP},
        {"title": "TUM press release: Living bridges (2019)", "url": TUM},
        {"title": "Yule, Notes on the Kasia Hills, and People, J. Asiatic Soc. Bengal 13 (1844) - archive.org",
         "url": YULE},
        {"title": "Gurdon, The Khasis - archive.org", "url": GURDON},
        {"title": "Khasi Social Custom of Lineage Act, 1997 - Govt. of Meghalaya", "url": ACT},
        {"title": "NLIU Law Review XIII(2): Khasi and Garo matrilineal inheritance", "url": NLIU},
        {"title": "JSTOR Daily: What does it mean to be a matriarchy?", "url": JSTOR},
        {"title": "WMO Weather & Climate Extremes: greatest 12-month rainfall", "url": WMO},
        {"title": "Bureau of Meteorology: world record rainfall table", "url": BOM},
        {"title": "National Geographic: living tree bridges stand for hundreds of years", "url": NATGEO},
    ],
    "comment": "మీ ఊళ్ళో కూడా తరతరాల నాటి చెట్టు ఉందా? దాని కథ ఏంటి?",
    "music": "warm_mystery_piano",
    "characters": {
        "elder": "a Khasi grandfather in his 70s from Meghalaya: lean, weathered light-brown face with soft East "
                 "Asian-Indian features, short grey hair, a kind smile, a white cloth turban, a sleeveless "
                 "hand-woven jacket over a plain shirt, a bamboo walking stick",
        "daughter": "a Khasi young woman of 22 from Meghalaya, the youngest daughter: round face, warm dark eyes, "
                    "black hair tied back, a maroon checked jainsem cloth knotted at both shoulders over a blouse, "
                    "a cream woollen shawl, small gold earrings",
        "officer": "a young British army engineer officer of the 1840s, about 24: clean-shaven, sunburnt, dark wavy "
                   "hair, a dark blue frock coat with brass buttons, a forage cap, a leather satchel and notebook",
    },
    "clip_board": "khasi",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# shorts: the bridge that grows, Yule's notebook, the mother's name, the sky that rose
gr, yu, mn, sk = TAGS["ficus"][0], TAGS["yule"][3], TAGS["act"][0] - 5, TAGS["sohpet"][0]
board["shorts"] = [
    {"from": gr, "to": gr + 8, "title": "చెట్టు వేర్లతో వంతెన ఎలా పెంచుతారు? | How a living bridge is grown"},
    {"from": yu, "to": yu + 7, "title": "1844లో ఇంజనీర్ చూసిన వింత! | The bridge Yule found"},
    {"from": mn, "to": mn + 8, "title": "పిల్లలకు తల్లి పేరు! | The Khasi mother's clan"},
    {"from": sk, "to": sk + 7, "title": "ఆకాశం ఎందుకు దూరం అయింది? | Heaven's navel-string"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "khasi.json"
out.parent.mkdir(parents=True, exist_ok=True)
if out.exists():
    raise SystemExit("The queue JSON was edited by hand after this builder ran (2026-12-24); edit the JSON instead.")
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
