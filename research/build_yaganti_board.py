"""Builds boards/queue/yaganti.json: does the Yaganti Nandi really grow? What the records say.

Queued script (queue writer, 2026-12-24; LOCAL TELUGU PLACES #2 in research/TOPIC_IDEAS.md; "yaganti temple mystery in
telugu" is in data/promote.json search_ideas). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "yaganti").
    python3.13 research/build_yaganti_board.py [queue_order]
    python3.13 -m ytauto.cta boards/queue/yaganti.json --before <index of "మరి స్తంభం తీసేసిన">   # after every
    rebuild: the mid-video request goes after chapter 3's payoff (its default spot is inside the January 2021 scene)

ANGLE: the Nandi of the Yaganti Uma Maheswara temple (Banaganapalle mandal, Nandyal district) is "growing", says every
website; the growth and the Kali-Yuga prophecy are told as BELIEFS. What the records really hold: the district lists the
Nandi as 15' x 10' x 8' with no date, no ASI growth report could be found, and the one recorded event above the Nandi
is a stone beam that broke in January 2021, which ASI officials blamed on illegal blasting nearby (the mines department
said no mining was going on: told as a dispute). The temple's age is DISPUTED (5th-6th century on Incredible India,
15th century per the ASI official and a journal paper). The ending: the valley is older than the temple, rock paintings
above it, and Jwalapuram, a few km south, where stone tools sit below and above the ash of the Toba eruption of 74,000
years ago (Science, 2007).

PROOF FIRST, every source opened in the writing session (2026-12-24):
- Nandyal district, Govt. of AP, "Places of Interest" + "Temple Tourism": 11 km from Banganapalle, caves and waterfalls,
  presiding deity Uma Maheswara "in the form of Statue", "huge Nandi of size of 15' X 10' X 8'"; Veera Bramham "lived in
  this area written Kalagnanam on palm leaves", Garimireddy Achamma sheltered him, he worked as a Gopala in her house.
- Hand Book of Statistics, Nandyal District 2019-20 (Chief Planning Officer; archive.org): the same Yaganti text and size.
- Incredible India (Ministry of Tourism): single-stone Ardhanareeswara of Shiva and Parvathi, worship of an idol and not
  a linga, "origins back to the 5th and 6th centuries", Agastya Pushkarni with a continuous flow from the hill all year.
- Rajya Sabha answers (archive.org rsdebate): 27 Feb 2007, the "Old Cave Temple" and the "Uma-Mahesvaraswami Temple",
  Yaganti, among the 37 centrally protected monuments of AP; 6 May 2008, ASI Science Branch chemical preservation at the
  Yaganti temple and its mandapas (2004-07).
- A Manual of the Kurnool District (1886; archive.org): the Hindu festival "at Yaganti temple at the foot of the Erramala
  Hills, where a permanent spring rushes from the hills irrigating a fine garden of mango, cocoanut, and other fruit
  trees" (OCR "Tiganti"; the spring list on p. 12 spells it Yaganti).
- Boivin, Blinkhorn, Hampson, Korisettar & Petraglia, "New methodological approaches to Indian rock art", Man in India
  91 (2011), archive.org: eight rock-art sites in the Yaganti valley on quartzite boulders above the temple, red, white
  and black; the temple "apparently built in the 15th century", with a natural spring and limestone caves, "the locality
  likely had some sort of sacred significance prior to the building of the current temple"; the new road as a threat.
  Antiquity (Cambridge) abstract: Kurnool paintings "from the Palaeolithic to the present day".
- Petraglia et al., Science 317:114-116 (2007), doi + PubMed abstract: the Youngest Toba Tuff eruption, Indonesia,
  74,000 years ago, "one of Earth's largest known volcanic events"; assemblages at Jwalapuram in the Jurreru valley;
  continuity of Middle Paleolithic technology across it. Read as the NCBI efetch abstract and the Crossref record
  (pubmed.ncbi.nlm.nih.gov and science.org refuse scripts).
- The Hindu (27 Jan 2021): the beam of the mandapam housing the Nandi broke, ASI propped it with metal pipes, ASI's
  Kurnool in-charge on illegal blasts and "the 15th century structure", 12 leases cancelled, pushkarni wall caved in.
  The New Indian Express (27 Jan 2021): Nandi "directly under the damaged stone beam", Harihara and Bukka, mines
  department "no mining going in that area". Deccan Chronicle (26 Jan 2021): the Basavanna prophecy as recorded belief.
- Veerabrahmendra, The Precursor of Kalki (S. Ayalasomayajula, 2010; archive.org): Veerappayacharya takes Achchamma to
  the Yaganti temple; prophecy no. 40, the stone Nandiswara moving with a sound and pawing the earth.
- Business Today (30 Apr 2025): "said to be growing inch by inch", a pillar removed, the roar at Kali Yuga's end (belief).
- NOT used: the crow curse and the Agastya/Venkateswara-idol stories (only a single news report; cut); the "one inch in
  twenty years, measured by the ASI" figure (blogs only; no ASI report found; the script says so without the number).
- Not reachable from this session: web.archive.org, tourism.ap.gov.in and aptemples.ap.gov.in (timeouts), Wikimedia
  Commons search ("too busy" all session): real-photo shots carry `search` only (no `pick`); enhance.py tops them up.
  No real person appears; priests, pilgrims, ASI staff and the saint are roles, seen from behind.
Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 9

# ---------------------------------------------------------------- shared look
HILLS = ("the rocky Erramala hills of Rayalaseema, Andhra Pradesh: layered grey-brown limestone cliffs, dry scrub "
         "forest, boulders, a small Vijayanagara-style stone temple complex at the foot of the cliffs")
TEMPLE = ("a Vijayanagara-style granite temple complex in a narrow valley under limestone cliffs, Andhra Pradesh: a "
          "carved stone gopuram tower, pillared mandapas, stone steps, a square stepped pond")
NANDI = ("a pillared Vijayanagara stone mandapam in an Andhra temple: one enormous dark stone Nandi bull lying down, "
         "its back almost touching the stone ceiling beams, granite pillars close on every side")
SANCTUM = ("a small dim granite sanctum of an Andhra temple: one stone idol of Shiva and Parvati carved together from a "
           "single rock, brass oil lamps, flowers, silk cloth")
POND = ("a square stepped stone pond in an Andhra temple under limestone cliffs: clear green water, a stone Nandi head "
        "spout pouring a thin stream of spring water into it")
CAVE = ("a natural limestone cave high in a cliff above an Andhra temple: steep rock-cut steps, a low dark opening, "
        "a small lamp inside")
VALLEY = ("a narrow upland valley of quartzite boulders and limestone slopes in Kurnool district, Andhra Pradesh: dry "
          "grass, a dirt road, rock overhangs")
SAINT = ("a 17th-century Andhra village at the edge of the Erramala hills: mud-walled houses, cattle, a stone well, "
         "palm-leaf manuscripts")
ASHFIELD = ("an ancient river valley in the Deccan 74,000 years ago: a grey layer of volcanic ash settling over the "
            "ground, quartzite boulders, a dimmed sun")
DIG = ("an archaeological trench cut into a river bank in the Deccan: a clean white-grey ash layer in the wall of the "
       "trench, string lines, trowels, sieves")
OFFICE = ("a dusty government archive room: tall steel almirahs, old files tied with red tape, a desk lamp, a ruler "
          "and a measuring tape on the desk")

NOBODY = "no people visible"
PRIEST = ("an elderly Andhra temple priest in a white dhoti and angavastram, bare-chested, sacred thread, vibhuti lines on "
          "the forehead, seen from behind or at a distance")
PILGRIMS = ("Andhra village pilgrims: men in white dhotis and shirts, women in cotton sarees with jasmine in their hair, "
            "seen from behind")
ASI = ("Indian heritage department staff seen from behind: men in plain shirts and trousers, helmets, a measuring tape "
       "and a clipboard")
SAGE = ("a wandering Telugu saint-poet of the 17th century seen from behind or in silhouette (a role, never a portrait): "
        "simple saffron cloth, a cloth bag of palm-leaf books, a walking staff")
EARLY = ("early humans of 74,000 years ago in South India seen from far away in silhouette: hide wraps, carrying "
         "stone tools")

DRY = "hot dry air, a little haze"
STILL = "still air, calm water"
MONSOON = "monsoon clouds, light rain on the rocks"
INDOOR = "still air inside, dust in the light"
ASH = "grey ash falling slowly through the air"

GOLDEN = "low golden-hour sun, long shadows"
DAY = "clear hard daylight"
LAMP = "warm flickering oil-lamp light, deep shadows"
DAWN = "soft blue dawn light, mist in the valley"
GREY = "dim grey light, the sun a pale disc behind ash"

G_DOC = "warm earth tones, gentle contrast, natural documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_ARCH = "slightly faded colour film look, warm and grainy"
G_EPIC = "painterly epic realism, muted grey and amber, cinematic haze"

AVOID = ("English text, readable signs, North Indian or Mughal domes, Thai or Chinese temples, modern phones, "
         "plastic, cartoon style, skulls, gore, a real person's face")

PRE = {
    "hills": dict(P=NOBODY, S=HILLS, W=DRY, L=GOLDEN, G=G_DOC),
    "temple": dict(P=PILGRIMS, S=TEMPLE, W=DRY, L=DAY, G=G_DOC),
    "nandi": dict(P=NOBODY, S=NANDI, W=INDOOR, L=LAMP, G=G_MYST),
    "sanc": dict(P=PRIEST, S=SANCTUM, W=INDOOR, L=LAMP, G=G_MYST),
    "pond": dict(P=NOBODY, S=POND, W=STILL, L=DAWN, G=G_DOC),
    "cave": dict(P=NOBODY, S=CAVE, W=DRY, L=GOLDEN, G=G_MYST),
    "valley": dict(P=NOBODY, S=VALLEY, W=DRY, L=GOLDEN, G=G_DOC),
    "saint": dict(P=SAGE, S=SAINT, W=DRY, L=DAWN, G=G_ARCH),
    "ash": dict(P=EARLY, S=ASHFIELD, W=ASH, L=GREY, G=G_EPIC),
    "dig": dict(P=NOBODY, S=DIG, W=DRY, L=DAY, G=G_DOC),
    "office": dict(P=NOBODY, S=OFFICE, W=INDOOR, L=LAMP, G=G_ARCH),
}


def S(pre, subject, moment, details, camera, motion="zoom_in", label="", label_te="", v=None, hero=False,
      frm=None, P=None, cue=""):
    """One structured AI shot; `pre` names the look preset above."""
    p = PRE[pre]
    if len(moment) < 10:
        moment = f"the moment of {moment}"
    s = {"still": {"subject": subject, "moment": moment, "people": P or p["P"], "setting": p["S"], "weather": p["W"],
                   "light": p["L"], "camera": camera, "grade": p["G"], "details": details, "avoid": AVOID},
         "motion": motion}
    if label:
        s["label"] = label
    if label_te:
        s["label_te"] = label_te
    if cue:
        s["cue"] = cue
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


def F(q, photo, motion="zoom_in"):
    """A real free-licensed footage shot with its fallback photo."""
    return {"footage": q, "search": photo, "motion": motion}


beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, search="Yaganti temple", tag=None, callout="", sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": (shots[0].get("still", {}).get("subject", shots[0].get("search", ""))[:120] if shots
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


def DOC(title, source, headline, paragraphs, highlight, **news):
    fact = {"title": title, "source": source, "headline": headline, "paragraphs": paragraphs,
            "highlight": [highlight]}
    fact.update(news)
    return {"type": "document", "fact": fact}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def MAP(pins, focus, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": lb, "at": at} for ll, lb, at in pins],
                                   "routes": [{"from": a, "to": b, "at": at, "color": "#38BDF8", "dashed": True}
                                              for a, b, at in routes],
                                   "focus": focus}}


def SPLIT(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": lq, "label": ll}, "right": {"search": rq, "label": rl}}}


# ---------------------------------------------------------------- sources
NANDYAL = "https://nandyal.ap.gov.in/places-of-interest"
NANDYAL_T = "https://nandyal.ap.gov.in/temple-tourism/"
HBS = "https://archive.org/details/district-handbook-of-statistics"
II = "https://www.incredibleindia.gov.in/en/andhra-pradesh/kurnool/a-journey-through-kurnools-spiritual-sites"
RS07 = "https://archive.org/details/rsdebate.nic.in.35430"
RS08 = "https://archive.org/details/rsdebate.nic.in.105322"
MANUAL = "https://archive.org/details/in.ernet.dli.2015.279408"
MII = "https://archive.org/details/dli.calcutta.06868"
ANT = ("https://www.cambridge.org/core/journals/antiquity/article/"
       "new-rock-art-discoveries-in-the-kurnool-district-andhra-pradesh-india/B87D46A6052224E923FCEBC4341A660E")
SCI = "https://doi.org/10.1126/science.1141564"
PUBMED = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17615356&retmode=text&rettype=abstract"
HINDU21 = "https://www.thehindu.com/news/national/andhra-pradesh/yaganti-temple-mandapam-beam-breaks/article33670664.ece"
NIE21 = ("https://www.newindianexpress.com/states/andhra-pradesh/2021/Jan/27/"
         "cracks-appear-on-stone-pillar-beam-of-yaganti-umamaheswara-swamy-templein-kurnool-district-2255557.html")
DC21 = "https://www.deccanchronicle.com/nation/in-other-news/260121/blasting-damages-centuries-old-yaganti-temple.html"
VBOOK = ("https://archive.org/stream/Sanari-visweswara-swamy-Kalagnam/"
         "Veerabrahmendra-the-Precursor-of-Kalki%20%281%29_djvu.txt")
HINDU26 = ("https://www.thehindu.com/news/national/andhra-pradesh/"
           "janardhan-reddy-performs-bhumi-puja-for-508-crore-pilgrim-facilities-at-yaganti-temple/article70853762.ece")
HINDU16 = "https://www.thehindu.com/news/cities/Vijayawada/pilgrim-rush-peaks-in-major-temples/article8319171.ece"
BT = ("https://www.businesstoday.in/visualstories/news/"
      "yerramalas-biggest-mystery-this-nandi-idol-in-ap-temple-is-growing-and-no-one-knows-how-229622-30-04-2025")

YAG, JWALA, BANAGA = [78.1413, 15.3503], [78.1395, 15.3208], [78.225, 15.3206]
NANDYAL_LL, KURNOOL, MADDILETI = [78.4807, 15.4736], [78.0425, 15.8309], [78.0864, 15.3759]
BELUM, TOBA = [78.1117, 15.1022], [98.9023, 2.6109]

T_TEMPLE = "Uma-Maheswaraswami Temple Yaganti"
T_NANDI = "Yaganti Nandi"
T_POND = "Yaganti pushkarini"
T_HILLS = "Erramala hills Kurnool"

# ================================================================ 0 HOOK
B("ఒక రాతి నంది... ఏడాదికేడాది పెరుగుతోందట. మన నంద్యాల జిల్లాలోనే.",
  "Oka raathi Nandi... edaadhikedaadhi perugutondhata. Mana Nandhyaala jillaalone.", 0, [
    S("nandi", "an enormous dark stone Nandi bull lying in a pillared mandapam, its hump almost touching the ceiling",
      "the eerie moment: lamp light slides over the stone bull that fills the whole mandapam",
      "smooth black stone polished by hands, a brass bell on its neck, marigold garlands, oil stains on the floor",
      "slow low push towards the bull's head, 35 mm lens, bull on the left third", label="GROWING NANDI",
      label_te="పెరిగే నంది", hero=True, v=(
          "lamp light flickers over a huge stone Nandi bull filling a pillared stone hall.",
          "a small oil-lamp flame sways; shadows of the pillars move slowly across the bull's back.",
          "the camera settles close to the stone bull's face; smoke from the lamp drifts past.",
          "slow push in at bull-eye level, steady", "flickering flame, drifting lamp smoke, the stone never moves",
          "temple bell far away, low hum"))], tag="hook", search=T_NANDI)
B("భక్తుల నమ్మకం ప్రకారం, దాని కోసం స్తంభాన్నే తీసేశారట.",
  "Bhakthula nammakam prakaaram, dhaani kosam sthambhaanne theeseshaarata.", 0, [
    S("nandi", "a gap in a row of granite pillars beside a huge stone Nandi", "the empty place where a pillar once stood",
      "a square socket mark on the stone floor, worn edges, a lamp", "wide shot, 24 mm lens"),
    P(T_NANDI)], tag="belief", search=T_NANDI)
B("కానీ రెండు వేల ఇరవై ఒకటిలో... నంది మీద దూలం విరిగింది!",
  "Kaani rendu vela iravai okatilo... Nandi meedha dhoolam virigindhi!", 0, [
    S("nandi", "a cracked granite ceiling beam right above a huge stone Nandi", "the beam hanging broken above the bull",
      "a jagged crack through the beam, dust on the bull's back, a steel pipe prop", "low-angle shot, 28 mm lens",
      label="2021", cue="దూలం")], reveal=True, tag=["beam_hook"], search=T_NANDI)
B("ఇది యూట్యూబ్ పుకారు కాదు. ది హిందూ పేపర్‌లో వచ్చిన రిపోర్ట్ ఇది.",
  "Idhi YouTube pukaaru kaadhu. The Hindu paper lo vacchina report idhi.", 0,
  scene=DOC("Yaganti temple mandapam beam breaks", HINDU21, "BEAM BREAKS",
            ["A stone beam of the mandapam that houses the Nandi idol at the Sri Yaganti Uma Maheswara temple in "
             "the district broke on Monday afternoon allegedly due to the blasts done at illegal mining sites within "
             "a 5 km radius of the temple, Archaeological Survey of India and Endowments Department officials have "
             "said."],
            "A stone beam of the mandapam that houses the Nandi idol at the Sri Yaganti Uma Maheswara temple in "
            "the district broke on Monday afternoon",
            style="news", outlet="The Hindu", date="27 Jan 2021"), tag=["beam_hook", "beam"], search=T_NANDI)
B("అంటే... నంది పెరిగి దూలాన్ని నెట్టేసిందా? లేక వేరే ఏదైనా జరిగిందా?",
  "Ante... Nandi perigi dhoolaanni nettesindhaa? Leka vere edhainaa jarigindhaa?", 0, [
    S("nandi", "the stone bull's huge head and horns under a cracked beam", "the question hanging in the dark hall",
      "lamp smoke, a crack line, flower petals on the floor", "close-up from below, 50 mm lens", motion="zoom_out")],
  tag="beam_hook", search=T_NANDI)
B("ఈ వీడియోలో ఒక్క పుకారు కూడా నమ్మకుండా, రికార్డులే చూద్దాం.",
  "Ee videolo okka pukaaru kuudaa nammakundaa, recordule chooddhaam.", 0, [
    S("office", "old government files and a steel measuring tape on a desk", "the evidence laid out under a lamp",
      "red tape, a file marked with a stamp, a magnifying glass", "top-down shot, 35 mm lens")], search=T_TEMPLE)
B("గవర్నమెంట్ రికార్డులు, సైన్స్ జర్నల్స్, పేపర్ రిపోర్టులు. ఒక్కొక్కటీ తెర మీద చూపిస్తా.",
  "Government recordulu, science journals, paper reportlu. Okkokkatee thera meedha choopisthaa.", 0, [
    S("office", "government files, a science journal and a newspaper laid side by side under a lamp",
      "the three kinds of proof", "a stamp, a journal cover without readable text, newsprint", "top-down shot, 35 mm lens")],
  search=T_TEMPLE)
B("ఎర్రమల కొండల మధ్య, బనగానపల్లెకి దగ్గర్లో ఉంది ఈ యాగంటి.",
  "Erramala kondala madhya, Banaganapalleki dhaggarlo undhi ee Yaganti.", 0,
  scene=MAP([(KURNOOL, "KURNOOL", 0.3), (NANDYAL_LL, "NANDYAL", 1.0), (BANAGA, "BANAGANAPALLE", 1.8),
             (YAG, "YAGANTI", 2.6)], [[77.9, 15.1], [78.7, 15.9]]), tag="place", search=T_HILLS)
B("గుడిలో శివుడు లింగం కాదు, పార్వతితో కలిసి ఒకే రాతి విగ్రహం.",
  "Gudilo Shivudu lingam kaadhu, Paarvathitho kalisi oke raathi vigraham.", 0, [
    S("sanc", "one stone idol of Shiva and Parvati carved together from a single rock, lit by brass lamps",
      "the lamps rise during arati and the idol glows", "silk cloth, flowers, a silver crown, smoke",
      "medium close-up, 50 mm lens")], tag="idol", search=T_TEMPLE)
B("కొండ నుంచి ఏడాది పొడవునా నీళ్ళు ఆగకుండా వస్తూనే ఉంటాయి.",
  "Konda nunchi edaadhi podavunaa neellu aagakundaa vasthune untaayi.", 0, [
    S("pond", "a stone Nandi-head spout pouring spring water into a stepped temple pond", "the thin stream never stops",
      "ripples, moss on the steps, a copper pot on the edge", "medium shot, 50 mm lens"),
    F("temple pond india", T_POND)], tag="pond", search=T_POND)
B("గుడి వెనక కొండ మీద, వేల ఏళ్ళ నాటి బొమ్మలు కూడా ఉన్నాయి.",
  "Gudi venaka konda meedha, vela ella naati bommalu kuudaa unnaayi.", 0, [
    S("valley", "faded red ochre paintings of animals on a quartzite boulder overhang", "the old paintings in late sun",
      "red deer-like shapes, white later marks, lichen", "close-up, 85 mm lens", label="ROCK ART",
      label_te="రాతి బొమ్మలు")], tag="art_tease", search=T_HILLS)
B("ఇంకా వెనక్కి వెళ్తే, ఆకాశం నుంచి బూడిద కురిసిన రోజు కూడా ఇక్కడ రాసి ఉంది.",
  "Inkaa venakki velthe, aakaasham nunchi boodidha kurisina roju kuudaa ikkada raasi undhi.", 0, [
    S("ash", "grey volcanic ash falling over an ancient valley of boulders", "the day the sky rained ash",
      "a pale sun, ash settling on rocks and dry grass", "wide shot, 24 mm lens", P=NOBODY)], tag="toba_tease",
  search=T_HILLS)
B("నంది నిజంగా పెరుగుతోందా? చివరికి రికార్డులు ఒక షాకింగ్ ఆన్సర్ ఇస్తాయి.",
  "Nandi nijamgaa perugutondhaa? Chivariki recordulu oka shocking answer isthaayi.", 0, [
    F("andhra pradesh hills", T_HILLS, "pan_right")], search=T_HILLS)

# ================================================================ 1 THE VALLEY
B("సరే, ముందు ఆ ప్రదేశాన్ని చూద్దాం. బనగానపల్లె నుంచి పదకొండు కిలోమీటర్లు.",
  "Sare, mundhu aa pradheshaanni chooddhaam. Banaganapalle nunchi padhakondu kilometerlu.", 1, [
    S("hills", "a narrow road winding into rocky hills towards a temple tower at the foot of a cliff",
      "the first view of the valley from the road", "an RTC bus far away, scrub trees, a stone arch",
      "wide high shot, 35 mm lens"),
    P(T_HILLS)], tag="place", search=T_HILLS)
B("గవర్నమెంట్ సైట్ చెప్పేది ఇదే: చుట్టూ గుహలు, జలపాతాలు, ప్రకృతి.",
  "Government site cheppedhi idhe: chuttoo guhalu, jalapaathaalu, prakruthi.", 1, [
    F("waterfall india rocks", T_HILLS), S("cave", "a dark cave mouth in a limestone cliff above a temple",
                                           "the caves watching over the valley", "steep steps, a lamp, birds",
                                           "telephoto shot, 85 mm lens", cue="గుహలు")], tag="place", search=T_HILLS)
B("గుడి ఆ కొండ కింద, ఒక చిన్న లోయలో ఇరుక్కుపోయినట్టు ఉంటుంది.",
  "Gudi aa konda kindha, oka chinna loyalo irukkupoyinattu untundhi.", 1, [
    S("temple", "a stone temple complex squeezed into a narrow valley under tall layered cliffs",
      "the temple tucked under the rock wall", "a gopuram, mandapas, the cliff face above", "wide shot, 24 mm lens",
      motion="pan_left", v=(
          "early light falls on a stone temple tower under tall layered cliffs.",
          "thin mist slides slowly along the cliff face behind the tower.",
          "a few birds cross the sky above the gopuram; the light warms.",
          "slow pan left, steady", "mist drifting, birds far away, buildings still", "wind, birds"),
      frm="text")], search=T_TEMPLE)
B("దాదాపు నూట నలభై ఏళ్ళ క్రితం, ఒక బ్రిటిష్ మాన్యువల్ ఈ గుడి గురించి రాసింది.",
  "Dhaadhaapu noota nalabhai ella kritham, oka British manual ee gudi gurinchi raasindhi.", 1, [
    S("office", "an old leather-bound district manual of 1886 open on a desk", "the old book open on the right page",
      "yellowed paper, small print, a brass lamp", "top-down shot, 50 mm lens")], tag="manual", search=T_TEMPLE)
B("ఎర్రమల కొండల కింద గుడి, అక్కడ ఎప్పుడూ ఆగని ఊట...",
  "Erramala kondala kindha gudi, akkada eppudoo aagani oota...", 1,
  scene=DOC("A Manual of the Kurnool District in the Presidency of Madras (1886)", MANUAL, "A PERMANENT SPRING",
            ["... that of the Hindu festival at Yaganti temple at the foot of the Erramala Hills, where a permanent "
             "spring rushes from the hills irrigating a fine garden of mango, cocoanut, and other fruit trees."],
            "where a permanent spring rushes from the hills irrigating a fine garden of mango, cocoanut, and other "
            "fruit trees."), tag="manual", search=T_HILLS)
B("ఆ నీళ్ళతో మామిడి, కొబ్బరి తోటలు పండేవని, అప్పుడే రాశారు.",
  "Aa neellatho maamidi, kobbari thotalu pandevani, appude raashaaru.", 1, [
    F("mango orchard india", T_HILLS), S("hills", "mango and coconut groves below rocky hills, a stone channel",
                                         "the spring water running through the garden",
                                         "a narrow stone channel, green leaves, ripe mangoes",
                                         "medium wide shot, 35 mm lens", cue="మామిడి")], tag="manual",
  search=T_HILLS)
B("అదే పుస్తకంలో, ఊటల లిస్ట్‌లో యాగంటి ఊట పేరు విడిగా ఉంది.",
  "Adhe pusthakamlo, ootala list lo Yaganti oota peru vidigaa undhi.", 1, [
    S("office", "a page of an 1886 manual listing springs, one entry underlined in pencil", "the spring in the list",
      "small old print, a pencil line, a brass paperweight", "macro shot, 100 mm lens")], tag="manual2",
  search=T_HILLS)
B("చుట్టుపక్కల ఎన్నో తోటలకి, ఆ ఒక్క ఊటే నీళ్ళిచ్చేదని రాశారు.",
  "Chuttupakkala enno thotalaki, aa okka oote neellicchedhani raashaaru.", 1, [
    F("india village farm irrigation", T_HILLS, "pan_right")], tag="manual2", search=T_HILLS)
B("ఆ ఊటే ఇప్పుడు అగస్త్య పుష్కరిణి. టూరిజం మినిస్ట్రీ రాసింది ఇదే.",
  "Aa oote ippudu Agasthya Pushkarini. Tourism ministry raasindhi idhe.", 1, [
    S("pond", "a square stepped stone pond under a cliff with clear green water", "dawn over the still pond",
      "carved steps, a small shrine at the corner, reflections", "wide shot, 24 mm lens", motion="zoom_out"),
    P(T_POND)], tag="pond", search=T_POND)
B("కొండ అడుగు నుంచి, ఏడాది అంతా, ఆగకుండా నీళ్ళు వస్తూనే ఉంటాయి.",
  "Konda adugu nunchi, edaadhi anthaa, aagakundaa neellu vasthune untaayi.", 1, [
    S("pond", "spring water pouring from the mouth of a carved stone Nandi head into a pond",
      "the stream catching the morning light",
      "wet stone, green moss, a ring of ripples", "close-up, 85 mm lens", v=(
          "water pours steadily from a carved stone bull's mouth into a green pond.",
          "the stream glints in the light; ripples spread across the water.",
          "a fallen leaf drifts slowly through the ripples.",
          "locked-off close shot, very slow push", "steady stream, spreading ripples", "running water"),
      frm="text", cue="నీళ్ళు")], tag="pond", search=T_POND)
B("ఎండాకాలంలో రాయలసీమ బోర్లు ఎండిపోతాయి. కానీ ఈ ధార మాత్రం ఆగదు.",
  "Endaakaalamlo Raayalaseema borlu endipothaayi. Kaani ee dhaara maathram aagadhu.", 1, [
    S("hills", "cracked dry fields under a white summer sky near rocky hills", "a dry Rayalaseema summer",
      "a dry borewell pipe, cracked earth, a lone neem tree", "wide shot, 28 mm lens"),
    S("pond", "the stone spout still pouring water into the pond", "water running in the middle of summer",
      "bright light, a full pond", "medium shot, 50 mm lens", cue="ధార")], tag="pond", search=T_POND)
B("లెక్క చూస్తే, ఈ నీళ్ళు ఎక్కడి నుంచి వస్తాయో... ఎవరూ పక్కాగా కొలవలేదు.",
  "Lekka chusthe, ee neellu ekkadi nunchi vasthaayo... evaroo pakkaagaa kolavaledhu.", 1, [
    S("cave", "a dark crack in the limestone above the pond, water stains on the rock",
      "the hidden source somewhere inside the hill", "wet streaks, ferns, a dark opening",
      "slow tilt up, 35 mm lens", motion="zoom_out")], search=T_POND)
B("ఇది ఒక్క గుడి కాదు. ఏ ఎస్ ఐ రక్షణలో ఇక్కడ రెండు కట్టడాలు ఉన్నాయి.",
  "Idhi okka gudi kaadhu. A S I rakshanalo ikkada rendu kattadaalu unnaayi.", 1,
  scene=CHECK("YAGANTI: CENTRALLY PROTECTED (ASI)", [("ఉమామహేశ్వర స్వామి గుడి", True, 1.0),
                                                     ("పాత గుహాలయం", True, 2.2)]), tag="asi", search=T_TEMPLE)
B("రెండు వేల ఏడులో రాజ్యసభలో, మంత్రి ఇచ్చిన లిస్ట్‌లో ఈ రెండూ ఉన్నాయి.",
  "Rendu vela edulo Rajyasabhalo, manthri icchina list lo ee rendoo unnaayi.", 1, [
    S("office", "a printed parliamentary answer page with a list of monuments, a pen beside it",
      "the list under a desk lamp", "a numbered table, a stamp, a green cover file", "top-down shot, 50 mm lens")],
  tag="asi", search=T_TEMPLE)
B("ఒకటి ఉమామహేశ్వర గుడి. ఇంకోటి, కొండలో ఉన్న పాత గుహాలయం.",
  "Okati Umaamaheshwara gudi. Inkoti, kondalo unna paatha guhaalayam.", 1, [
    P(T_TEMPLE), S("cave", "an old cave shrine cut into a limestone cliff, a small stone doorway",
                   "the old cave temple in afternoon light", "worn steps, a lamp niche, dry scrub",
                   "medium shot, 35 mm lens", cue="గుహాలయం")], tag="asi", search=T_TEMPLE)
B("ఈ కొండలు సున్నపురాయి కొండలు. అందుకే ఇక్కడ ఇన్ని గుహలు.",
  "Ee kondalu sunnapuraayi kondalu. Andhuke ikkada inni guhalu.", 1, [
    S("cave", "layered pale limestone cliffs full of small caves and hollows", "the cave-riddled cliff face",
      "grey and cream layers, dark holes, a hawk", "telephoto shot, 135 mm lens", P=NOBODY)], tag="lime",
  search=T_HILLS)
B("ఇక్కడి నుంచి దక్షిణాన, బెలూం గుహలు కూడా ఈ నేలలోనే ఉన్నాయి.",
  "Ikkadi nunchi dhakshinaana, Beloom guhalu kuudaa ee nelalone unnaayi.", 1,
  scene=MAP([(YAG, "YAGANTI", 0.3), (BELUM, "BELUM CAVES", 1.4), (BANAGA, "BANAGANAPALLE", 2.4)],
            [[77.95, 15.0], [78.35, 15.45]]), tag="belum", search="Belum Caves")
B("మూడు వేల రెండు వందల ఇరవై తొమ్మిది మీటర్ల పొడవు. ఇండియాలో రెండో పెద్ద సహజ గుహలు అని జిల్లా సైట్ చెప్తుంది.",
  "Moodu vela rendu vandhala iravai thommidhi meetarla podavu. Indialo rendo peddha sahaja guhalu ani jillaa site chepthundhi.", 1, [
    P("Belum Caves", "zoom_in"), F("cave india", "Belum Caves")], tag="belum", search="Belum Caves",
  callout="3,229 m", sub="బెలూం గుహలు")
B("అవి బయటి ప్రపంచానికి తెలిసింది, పంతొమ్మిది వందల ఎనభై రెండులోనే.",
  "Avi bayati prapanchaaniki thelisindhi, panthommidhi vandhala enabhai rendulone.", 1, [
    S("cave", "a wide underground limestone cave passage lit by a few lamps", "deep inside the cave",
      "stalactites, a wet floor, a narrow path", "wide shot, 16 mm lens")], tag="belum", search="Belum Caves")
B("మొదటి ప్లేస్ మేఘాలయ గుహలది. రెండో ప్లేస్ మన బెలూం గుహలది.",
  "Modhati place Meghaalaya guhaladhi. Rendo place mana Beloom guhaladhi.", 1, [
    P("Belum Caves", "pan_right")], tag="belum", search="Belum Caves")
B("ఇక్కడే మొదటి ప్రశ్న వస్తుంది. ఈ గుడి అసలు ఎంత పాతది?",
  "Ikkade modhati prashna vasthundhi. Ee gudi asalu entha paathadhi?", 1, [
    S("temple", "the carved stone gopuram of the temple against a blue sky", "the tower that hides its age",
      "weathered carvings, small plants in the cracks, pigeons", "low-angle shot, 24 mm lens")], tag="age",
  search=T_TEMPLE)
B("టూరిజం మినిస్ట్రీ సైట్ ఏమో, ఐదు ఆరు శతాబ్దాల నాటిదని రాసింది.",
  "Tourism ministry site emo, aidhu aaru shathaabdhaala naatidhani raasindhi.", 1, [
    P(T_TEMPLE, "pan_right")], tag="age", search=T_TEMPLE)
B("కానీ ఏ ఎస్ ఐ అధికారి మాత్రం, పదిహేనో శతాబ్దం కట్టడం అన్నారు.",
  "Kaani A S I adhikaari maathram, padhihēno shathaabdham kattadam annaaru.", 1,
  scene=SPLIT(T_TEMPLE, "5TH-6TH CENTURY?", "Vijayanagara temple gopuram", "15TH CENTURY?"), tag="age",
  search=T_TEMPLE)
B("రాక్ ఆర్ట్ మీద రాసిన ఒక జర్నల్ పేపర్ కూడా పదిహేనో శతాబ్దమనే అంటోంది.",
  "Rock art meedha raasina oka journal paper kuudaa padhihēno shathaabdhamane antondhi.", 1, [
    S("office", "an anthropology journal open at a page with a map of three valleys", "the paper open on a desk",
      "a printed map, a pencil, field notes", "top-down shot, 50 mm lens")], tag="age", search=T_TEMPLE)
B("విజయనగర రాజులు హరిహర బుక్కరాయల కాలంలో కట్టారని, పేపర్లు రాస్తాయి.",
  "Vijayanagara raajulu Harihara Bukkaraayala kaalamlo kattaarani, paperlu raasthaayi.", 1, [
    S("temple", "a Vijayanagara-style carved pillar with a rearing yali and riders", "the carved pillar in side light",
      "granite carvings, worn edges, a hanging brass lamp", "close-up, 85 mm lens"),
    P("Vijayanagara temple pillar", "pan_left")], tag="age", search=T_TEMPLE)
B("ఒకే గుడికి, వెయ్యి ఏళ్ళ తేడాతో రెండు వయసులు. ఎవరు కరెక్ట్?",
  "Oke gudiki, veyyi ella thedaatho rendu vayasulu. Evaru correct?", 1, [
    S("temple", "the temple tower at dusk, half in shadow", "the old tower going dark",
      "orange sky, bats, a lamp lit at the gate", "wide shot, 35 mm lens", motion="zoom_out")], tag="age",
  search=T_TEMPLE)

# ================================================================ 2 ONE STONE, TWO GODS
B("ఇప్పుడు గర్భగుడిలోకి వెళ్దాం. ఇక్కడే మొదటి షాక్ ఉంది.",
  "Ippudu garbhagudiloki veldhaam. Ikkade modhati shock undhi.", 2, [
    S("temple", "a dark stone corridor leading to a lit sanctum doorway", "walking towards the glowing doorway",
      "pillars on both sides, oil lamps, a brass bell", "slow forward shot, 24 mm lens", P=PILGRIMS)], search=T_TEMPLE)
B("దాదాపు ప్రతీ శివాలయంలో, మనం లింగాన్నే చూస్తాం. ఇక్కడ అలా కాదు.",
  "Dhaadhaapu prathee Shivaalayamlo, manam lingaanne choosthaam. Ikkada alaa kaadhu.", 2, [
    S("sanc", "a classic black stone Shiva linga in another sanctum, for comparison", "the usual sight in a Shiva temple",
      "bilva leaves, a copper pot dripping water, lamps", "medium shot, 50 mm lens", P=NOBODY)], tag="idol",
  search=T_TEMPLE)
B("శివుడు, పార్వతి, ఇద్దరూ కలిసి ఒకే రాతిలో చెక్కిన విగ్రహం.",
  "Shivudu, Paarvathi, iddharoo kalisi oke raathilo chekkina vigraham.", 2, [
    S("sanc", "a single stone idol of Shiva and Parvati together, decorated with flowers", "the arati lamp lifts",
      "silk cloth, jasmine, a silver crown, smoke from camphor", "medium close-up, 50 mm lens", v=(
          "a priest's hand slowly raises a camphor lamp before a stone idol of Shiva and Parvati.",
          "the flame sways and its light moves gently over the carved stone faces.",
          "smoke curls upward; the lamp comes to rest in front of the idol.",
          "locked-off shot, very slow push", "one flame, rising smoke, the idol does not move",
          "bell ringing, chanting far away"), frm="text", cue="విగ్రహం")],
  tag="idol", search=T_TEMPLE)
B("టూరిజం మినిస్ట్రీ దీన్ని అర్ధనారీశ్వర రూపం అంటోంది. అరుదైన పూజ.",
  "Tourism ministry dheenni Ardhanaareeshwara roopam antondhi. Arudhaina pooja.", 2,
  scene=DOC("Incredible India (Ministry of Tourism): A journey through Kurnool's spiritual sites", II,
            "ONE STONE, TWO FORMS",
            ["At its heart lies the Ardhanareeswara, an extraordinary idol depicting the fusion of Shiva and "
             "Parvathi, intricately carved from a single stone, a captivating sight for worshippers and tourists "
             "alike.",
             "Notably, it holds the distinction of being one of the rare temples dedicated to Lord Shiva where "
             "worship is conducted in the form of an idol rather than the traditional Shiva Linga."],
            "worship is conducted in the form of an idol rather than the traditional Shiva Linga."),
  tag="idol", search=T_TEMPLE)
B("అందుకే ఈ స్వామి పేరు, ఉమామహేశ్వరుడు. ఊరి వాళ్ళకి మాత్రం యాగంటి స్వామి.",
  "Andhuke ee swaami peru, Umaamaheshwarudu. Oori vaallaki maathram Yaganti swaami.", 2, [
    S("temple", "pilgrims climbing worn stone steps to a temple gate at sunrise", "the morning crowd arriving",
      "jasmine in hair, coconuts in hand, a stone arch", "medium wide shot, 35 mm lens"),
    F("hindu temple devotees india", T_TEMPLE)], tag="idol", search=T_TEMPLE)
B("ఇక్కడ మహాశివరాత్రికి, చుట్టుపక్కల జిల్లాల నుంచి జనం పోటెత్తుతారు.",
  "Ikkada Mahaashivaraathriki, chuttupakkala jillaala nunchi janam potetthuthaaru.", 2, [
    F("maha shivaratri temple crowd", T_TEMPLE), P(T_TEMPLE, "pan_left")], tag="idol", search=T_TEMPLE)
B("రెండు వేల పదహారు శివరాత్రికి, ఐదు రోజుల ఉత్సవాల లిస్ట్ ది హిందూలో వచ్చింది.",
  "Rendu vela padhahaaru Shivaraathriki, aidhu rojula uthsavaala list The Hindu lo vacchindhi.", 2,
  scene=CHECK("MAHA SIVARATRI 2016, YAGANTI", [("ధ్వజారోహణం", True, 0.6), ("కళ్యాణోత్సవం", True, 1.5),
                                               ("నందికోల ఉత్సవం", True, 2.4), ("రథోత్సవం", True, 3.3)]),
  tag="festival", search=T_TEMPLE)
B("అందులో ఒక రోజు పేరే నందికోల ఉత్సవం. ఈ ఊరి కథ మొత్తం నంది చుట్టూనే.",
  "Andhulo oka roju pere Nandikola uthsavam. Ee oori katha mottham Nandi chuttoone.", 2, [
    F("temple festival chariot india", T_TEMPLE), S("temple", "a decorated temple chariot pulled by a crowd at dusk",
                                                     "the festival night", "ropes, flowers, lamps, drums",
                                                     "wide shot, 28 mm lens", cue="నంది")], tag="festival",
  search=T_TEMPLE)
B("ఈ గుడి కథలో ఇంకో పెద్ద పేరు ఉంది. పోతులూరి వీరబ్రహ్మేంద్రస్వామి.",
  "Ee gudi kathalo inko peddha peru undhi. Pothuluri Veerabrahmendraswaami.", 2, [
    S("saint", "a wandering saint seen from behind walking on a dusty village road at dawn, a cloth bag of palm leaves",
      "the saint walking towards the hills", "a staff, bare feet, cattle by the road, mist",
      "wide shot from behind, 35 mm lens", label="VEERABRAHMAM", label_te="వీరబ్రహ్మం")], tag="saint",
  search="Veerabrahmendra Swamy Banaganapalle")
B("కాలజ్ఞానం రాసిన ఆయన, ఈ ప్రాంతంలోనే తిరిగారని జిల్లా సైట్ చెప్తోంది.",
  "Kaalagnaanam raasina aayana, ee praanthamlone thirigaarani jillaa site chepthondhi.", 2,
  scene=DOC("Nandyal District, Govt. of Andhra Pradesh: Places of Interest", NANDYAL, "BRAMHAM GARI MATAM",
            ["Veera Bramham is well known saint.in this region. He lived in this area written \u201cKalagnanam\u201d "
             "on palm leaves.",
             "Garimireddy Achamma has provided shelter to Veera Bramham and became his disciple. He worked as a "
             "Gopala in her house."],
            "He lived in this area written \u201cKalagnanam\u201d on palm leaves."), tag="saint",
  search="Veerabrahmendra Swamy Banaganapalle")
B("కాలజ్ఞానం అంటే, రాబోయే కాలంలో ఏం జరుగుతుందో చెప్పిన జోస్యాల పుస్తకం.",
  "Kaalagnaanam ante, raaboye kaalamlo em jaruguthundho cheppina josyaala pusthakam.", 2, [
    S("saint", "a bundle of palm-leaf manuscripts tied between two wooden boards", "the book of things to come",
      "a red thread, worn wood, an oil lamp", "close-up, 85 mm lens", P=NOBODY)], tag="saint",
  search="palm leaf manuscript")
B("తాటాకుల మీద రాశారు. బనగానపల్లెలో అచ్చమ్మ ఇంట్లో, ఆవులు కాసే పనిలో ఉండేవారట.",
  "Thaataakula meedha raashaaru. Banaganapallelo Acchamma intlo, aavulu kaase panilo undevaarata.", 2, [
    S("saint", "palm-leaf manuscripts tied with string beside an iron stylus on a mat", "the leaves being written",
      "an oil lamp, a cow tied in the courtyard, a clay pot", "close-up, 85 mm lens"),
    S("saint", "a young cowherd seen from behind leading cows towards rocky hills", "cattle walking at sunrise",
      "dust, a bamboo staff, the hills ahead", "wide shot, 35 mm lens", cue="ఆవులు")], tag="saint",
  search="Veerabrahmendra Swamy Banaganapalle")
B("ఆయన జీవిత కథ ప్రకారం, ఒకరోజు అచ్చమ్మని యాగంటి గుడికి తీసుకెళ్ళారు.",
  "Aayana jeevitha katha prakaaram, okaroju Acchammani Yaganti gudiki theesukellaaru.", 2, [
    S("saint", "a saint and an elderly village woman in a cotton saree walking towards a temple under cliffs, "
               "seen from behind", "the two walking to the temple at dawn", "a dirt path, a stone gate, mist",
      "wide shot from behind, 35 mm lens", P=SAGE + "; with an elderly Andhra woman in a cotton saree, seen from "
                                                  "behind")], tag="saint_y", search=T_TEMPLE)
B("అక్కడ ఒక రాయి మీద కూర్చుని, ఆమెకు జ్ఞానం బోధించారని ఆ కథ చెప్తుంది.",
  "Akkada oka raayi meedha koorchuni, aameku gnaanam bodhinchaarani aa katha chepthundhi.", 2, [
    S("hills", "a flat rock under a tree near a temple, two figures sitting far away in silhouette",
      "the quiet lesson by the hill", "morning light, a neem tree, birds", "very wide shot, 24 mm lens")],
  tag="saint_y", search=T_TEMPLE)
B("ఆమె అడిగిన ప్రశ్న సింపుల్. దేవుడు ఆడా, మగా?",
  "Aame adigina prashna simple. Dhevudu aadaa, magaa?", 2, [
    S("saint", "an elderly woman in a cotton saree with folded hands, seen from behind, before a seated saint",
      "the question asked with folded hands", "a flat rock, a neem tree, morning light", "medium shot from behind, "
      "50 mm lens", P=SAGE + "; with an elderly Andhra woman in a cotton saree, seen from behind")],
  tag="saint_y", search=T_TEMPLE)
B("ఆయన ఆన్సర్: ఆ దేవుడికి రూపమూ లేదు, ఆడా మగా తేడా లేదు. అంతటా ఉన్నది ఒక్కడే.",
  "Aayana answer: aa dhevudiki roopamoo ledhu, aadaa magaa thedaa ledhu. Anthataa unnadhi okkade.", 2, [
    S("hills", "morning light spreading over the whole valley from the rock where they sit", "light filling the valley",
      "the temple below, the hills, mist", "very wide shot, 24 mm lens")], tag="saint_y", search=T_TEMPLE)
B("ఆ మాట చెప్పిన చోటే, సగం శివుడు, సగం పార్వతి ఉన్న విగ్రహం. యాదృచ్ఛికమా?",
  "Aa maata cheppina chote, sagam Shivudu, sagam Paarvathi unna vigraham. Yaadhruchhikamaa?", 2,
  scene=SPLIT(T_TEMPLE, "THE QUESTION", "Ardhanarishvara sculpture", "THE IDOL"), tag=["saint_y", "idol"],
  search=T_TEMPLE)
B("ఆ కాలజ్ఞానంలోనే ఒక లైన్, ఇప్పటికీ జనాన్ని భయపెడుతుంది.",
  "Aa kaalagnaanamlone oka line, ippatikee janaanni bhayapeduthundhi.", 2, [
    S("saint", "an old palm-leaf page under lamp light, one line of letters shining", "the line that frightens people",
      "dark edges, an iron stylus, smoke", "macro shot, 100 mm lens", P=NOBODY)], tag="prophecy",
  search="palm leaf manuscript")
B("కలియుగం చివర్లో, రాతి నంది కదిలి, రంకె వేసి కాలు దువ్వుతుందట.",
  "Kaliyugam chivarlo, raathi Nandi kadhili, ranke vesi kaalu dhuvvuthundhata.", 2, [
    S("nandi", "the huge stone Nandi in near darkness, one lamp flickering at its front hoof",
      "the moment of dread before the prophecy", "a red tilak on the forehead, smoke, deep shadows",
      "low close-up on the hoof and head, 50 mm lens", label="KALI YUGA", label_te="కలియుగం చివర")],
  tag="prophecy", search=T_NANDI)
B("ఆ రాతి నంది యాగంటి బసవన్నే అని, చాలామంది భక్తుల నమ్మకం.",
  "Aa raathi Nandi Yaganti Basavanne ani, chaalaamandhi bhakthula nammakam.", 2, [
    P(T_NANDI), S("temple", "pilgrims bowing before the huge stone Nandi in its mandapam", "touching the bull's hoof",
                  "flowers, coins, a brass lamp, worn stone", "medium shot, 35 mm lens", cue="బసవన్నే")],
  tag="prophecy", search=T_NANDI)
B("అందుకే, నంది పెరుగుతోందన్న మాట వింటే, చాలామందికి ముచ్చెమటలు పడతాయి.",
  "Andhuke, Nandi perugutondhanna maata vinte, chaalaamandhiki mucchematalu padathaayi.", 2, [
    S("nandi", "the stone bull filling the mandapam, pillars pressing on both sides", "the hall feels too small",
      "tight space, a narrow path around the bull, lamp light", "wide shot, 20 mm lens", motion="zoom_out")],
  tag="belief", search=T_NANDI)

# ================================================================ 3 MEASURING THE NANDI
B("ఇక్కడే అసలు కథ మొదలైంది. ఈ నంది సైజ్ ఎంత?",
  "Ikkade asalu katha modhalaindhi. Ee Nandi size entha?", 3, [
    S("nandi", "a steel measuring tape stretched along the side of a huge stone Nandi", "the tape pulled tight",
      "the tape's metal tip on the stone, lamp light", "close-up, 50 mm lens", P=ASI, label="SIZE?",
      label_te="ఎంత పెద్దది?")], tag="size", search=T_NANDI)
B("నంద్యాల జిల్లా సైట్‌లో, ఒక్క లైన్‌లో కొలతలు ఉన్నాయి.",
  "Nandhyaala jillaa site lo, okka line lo kolathalu unnaayi.", 3,
  scene=DOC("Nandyal District, Govt. of Andhra Pradesh: Places of Interest", NANDYAL, "THE HUGE NANDI",
            ["The presiding deity is Uma Maheswara Swamy popularly known as Yaganti Swamy.This deity is in the "
             "form of Statue and its tower posses beautiful sculptures.",
             "The most striking scenic at this temple is huge Nandi of size of 15\u2019 X 10\u2019 X 8\u2019."],
            "The most striking scenic at this temple is huge Nandi of size of 15\u2019 X 10\u2019 X 8\u2019."),
  tag="size", search=T_NANDI)
B("పదిహేను అడుగులు, పది అడుగులు, ఎనిమిది అడుగులు.",
  "Padhihēnu adugulu, padhi adugulu, enimidhi adugulu.", 3, [
    S("nandi", "the huge stone Nandi seen whole from the mandapam entrance", "the bull filling the frame",
      "pillars, lamps, a small child-sized figure standing near it for scale, seen from behind",
      "wide eye-level shot, 24 mm lens", P=PILGRIMS)], tag="size", search=T_NANDI, callout="15 x 10 x 8",
  sub="అడుగులు")
B("పదిహేను అడుగులు అంటే, రెండు ఆటోలు వరసగా పెట్టినంత పొడవు.",
  "Padhihēnu adugulu ante, rendu autolu varasagaa pettinantha podavu.", 3, [
    S("hills", "two yellow-and-black auto rickshaws parked one behind the other on a village road",
      "a size you know", "a temple wall behind, a tea stall, dust", "side-on wide shot, 35 mm lens", P=NOBODY)],
  tag="size", search=T_NANDI)
B("ఇదే లైన్, జిల్లా స్టాటిస్టిక్స్ హ్యాండ్‌బుక్‌లో కూడా అలాగే ఉంది.",
  "Idhe line, jillaa statistics handbook lo kuudaa alaage undhi.", 3, [
    S("office", "a printed district statistics handbook open at a page about temples", "the same line, printed",
      "tables, a government seal, a pencil mark", "top-down shot, 50 mm lens")], tag="size", search=T_NANDI)
B("ఇంకో చిన్న విషయం. ఒక పేజీ నంద్యాల నుంచి యాభై ఎనిమిది కిలోమీటర్లు అంటుంది.",
  "Inko chinna vishayam. Oka page Nandhyaala nunchi yaabhai enimidhi kilometerlu antundhi.", 3, [
    S("office", "two printed pages side by side with the same paragraph, one number circled on each",
      "two numbers that should match", "red circles, a ruler, a pencil", "top-down shot, 50 mm lens")],
  tag="dist", search=T_TEMPLE)
B("ఇంకో పేజీ డెబ్బై నాలుగు అంటుంది. రెండూ గవర్నమెంట్ పేజీలే.",
  "Inko page debbai naalugu antundhi. Rendoo Government pagele.", 3,
  scene=CHECK("SAME DISTRICT, TWO NUMBERS", [("నంద్యాల నుంచి యాభై ఎనిమిది కిలోమీటర్లు", True, 0.8),
                                             ("నంద్యాల నుంచి డెబ్బై నాలుగు కిలోమీటర్లు", True, 2.0)]),
  tag="dist", search=T_TEMPLE)
B("ఒకే పేరాని కాపీ చేసి, నంబర్లు మాత్రం మారుస్తూ వచ్చారు. కొలతలు కూడా అలాగే వచ్చి ఉండొచ్చు.",
  "Oke paraani copy chesi, numberlu maathram maarusthoo vacchaaru. Kolathalu kuudaa alaage vacchi undocchu.", 3, [
    S("office", "a stack of photocopies of the same page, slightly different each time", "copies of copies",
      "a photocopier glow, warm paper, a stapler", "medium shot, 50 mm lens")], tag="dist", search=T_TEMPLE)
B("కానీ ఒక్క విషయం గమనించండి. ఆ కొలత ఎప్పుడు తీశారో, తేదీ లేదు.",
  "Kaani okka vishayam gamaninchandi. Aa kolatha eppudu theeshaaro, thedhee ledhu.", 3, [
    S("office", "a measurement note on old paper with an empty space where the date should be",
      "the missing date", "a blank line, a rubber stamp mark, a ruler", "macro shot, 100 mm lens")], reveal=True,
  tag="size", search=T_NANDI)
B("తేదీ లేని కొలతతో, పెరుగుదల ఎలా లెక్కపెడతారు?",
  "Thedhee leni kolathatho, perugudhala elaa lekkapedathaaru?", 3, [
    S("nandi", "the stone bull under a single hanging lamp", "the riddle in the dark",
      "lamp chain, smoke, the tape lying on the floor", "medium shot, 35 mm lens", motion="zoom_out")],
  search=T_NANDI)
B("ఇంటర్నెట్ నిండా ఒక మాట తిరుగుతుంది. ఏ ఎస్ ఐ కొలిచి, పెరుగుతోందని తేల్చిందట.",
  "Internet nindaa oka maata thiruguthundhi. A S I kolichi, perugutondhani thelchindhata.", 3, [
    S("office", "a phone-sized glowing screen of identical blog headlines in a dark room, text blurred",
      "the same claim copied again and again", "blurred lines, a cursor, a cup of tea", "close-up, 50 mm lens"),
    P(T_NANDI)], tag="belief", search=T_NANDI)
B("ఆ ఏ ఎస్ ఐ రిపోర్ట్ కోసం, మేం వెతికాం. ఎక్కడా దొరకలేదు.",
  "Aa A S I report kosam, mem vethikaam. Ekkadaa dhorakaledhu.", 3, [
    S("office", "an empty steel archive drawer pulled open, a few dusty folders", "the drawer with nothing in it",
      "dust, a torch beam, red tape", "medium shot, 35 mm lens")], tag="norep", search=T_NANDI)
B("రాజ్యసభ జవాబులు, జర్నల్ పేపర్లు, జిల్లా హ్యాండ్‌బుక్... అన్నీ తిరగేశాం.",
  "Rajyasabha javaabulu, journal paperlu, jillaa handbook... annee thiragesham.", 3, [
    S("office", "a desk piled with open reports and journals, a hand turning pages fast", "searching every record",
      "sticky notes, a lamp, a cold cup of tea", "top-down shot, 35 mm lens")], tag="norep", search=T_NANDI)
B("అసలు రికార్డుల్లో ఏ ఎస్ ఐ ఏం చేసిందో, అదైతే దొరికింది.",
  "Asalu recordullo A S I em chesindho, adhaithe dhorikindhi.", 3,
  scene=CHECK("WHAT THE RECORDS SHOW", [("సెంట్రల్ ప్రొటెక్షన్: రెండు కట్టడాలు", True, 0.8),
                                        ("కెమికల్ ప్రిజర్వేషన్: మండపాలు", True, 2.0),
                                        ("నంది పెరుగుదల కొలత", False, 3.2)]), tag=["asi", "pres", "norep"],
  search=T_TEMPLE)
B("రెండు వేల నాలుగు నుంచి ఏడు మధ్య, గుడికి, మండపాలకి కెమికల్ ప్రిజర్వేషన్ చేశారు.",
  "Rendu vela naalugu nunchi edu madhya, gudiki, mandapaalaki chemical preservation chesaaru.", 3, [
    S("temple", "a conservator's gloved hand cleaning carved stone with a soft brush", "careful cleaning of old stone",
      "a bowl of solution, cotton swabs, a carved pillar", "close-up, 85 mm lens", P=ASI)], tag="pres",
  search=T_TEMPLE)
B("రాతిని శుభ్రం చేసి, పాడవకుండా కాపాడే పని అది. కొలతల ప్రస్తావన లేదు.",
  "Raathini shubhram chesi, paadavakundaa kaapaade pani adhi. Kolathala prasthaavana ledhu.", 3, [
    S("temple", "a clean carved granite pillar beside an uncleaned dark one", "before and after cleaning",
      "a sharp line between grime and clean stone", "medium shot, 50 mm lens", P=NOBODY)], tag="pres",
  search=T_TEMPLE)
B("ఒక్క మాటలో చెప్పాలంటే, పెరుగుదల ఒక నమ్మకం. కొలత మాత్రం ఎక్కడా లేదు.",
  "Okka maatalo cheppaalante, perugudhala oka nammakam. Kolatha maathram ekkadaa ledhu.", 3, [
    S("nandi", "the stone Nandi's profile against a lit doorway", "the bull in silhouette",
      "a halo of light, dust in the air", "side profile shot, 85 mm lens")], tag=["belief", "norep"],
  search=T_NANDI)
B("మరి స్తంభం తీసేసిన కథ? అది కూడా భక్తులు, పేపర్లు చెప్పే మాటే.",
  "Mari sthambham theesesina katha? Adhi kuudaa bhakthulu, paperlu cheppe maate.", 3, [
    S("nandi", "a row of granite pillars beside the bull, one place empty", "looking for the missing pillar",
      "a worn floor socket, lamp light", "slow pan, 35 mm lens", motion="pan_right")], tag="belief",
  search=T_NANDI)
B("ఆ స్తంభం ఎప్పుడు, ఎవరు తీశారో... ఏ రికార్డూ చెప్పడం లేదు.",
  "Aa sthambham eppudu, evaru theeshaaro... e recordoo cheppadam ledhu.", 3, [
    S("office", "a thick register open at a blank page", "nothing written where an answer should be",
      "faded ruled lines, a dry ink pot", "top-down shot, 50 mm lens")], tag="norep", search=T_NANDI)
B("కానీ కథ అడ్డం తిరిగింది. రికార్డుల్లోకి ఎక్కిన ఒకే ఒక్క సంఘటన వేరు.",
  "Kaani katha addam thirigindhi. Recordulloki ekkina oke okka sanghatana veru.", 3, [
    S("nandi", "a cracked stone beam above the bull, a steel pipe propping it", "the one recorded event",
      "fresh dust, a crack line, a temporary prop", "low-angle shot, 28 mm lens", label="THE BEAM",
      label_te="దూలం")], tag="beam", search=T_NANDI)
B("అది నంది పెరగడం కాదు. నంది నెత్తి మీద, దూలం విరగడం.",
  "Adhi Nandi peragadam kaadhu. Nandi netthi meedha, dhoolam viragadam.", 3, [
    S("nandi", "the broken end of a granite beam hanging over the bull's hump", "the beam hanging by one end",
      "a jagged break, dust drifting down", "close-up from below, 35 mm lens")], tag="beam", search=T_NANDI)

# ================================================================ 4 THE BEAM THAT BROKE
B("రెండు వేల ఇరవై ఒకటి, జనవరి. ఒక సోమవారం మధ్యాహ్నం.",
  "Rendu vela iravai okati, January. Oka Somavaaram madhyaahnam.", 4,
  scene=CHECK("YAGANTI, JANUARY 2021", [("నంది మండపం దూలం విరిగింది", True, 0.6),
                                       ("దూలం కింద పడింది", False, 1.8), ("ఎవరికైనా గాయాలు", False, 3.0)]),
  tag="beam", search=T_NANDI)
B("ఈ ఓ రొటీన్‌గా చెక్ చేస్తుంటే, నంది మండపం దూలం విరిగి వేలాడుతోంది.",
  "E O routine gaa check chesthunte, Nandi mandapam dhoolam virigi velaadutondhi.", 4, [
    S("nandi", "a man in a white shirt seen from behind looking up at a broken beam over the stone bull",
      "the moment he sees it", "a torch in his hand, dust, the beam hanging", "low wide shot from behind, 24 mm lens",
      P="a temple officer in a white shirt and trousers, seen from behind", v=(
          "a man seen from behind stands still, looking up at a cracked stone beam above a huge stone bull.",
          "a little dust drifts down slowly through a shaft of light near the crack.",
          "he lowers his torch; the dust settles on the bull's back.",
          "static wide shot, slight push", "only dust falling, the beam does not move", "silence, distant crows"),
      hero=True, frm="text")], reveal=True, tag="beam", search=T_NANDI)
B("అదృష్టం ఏంటంటే, దూలం కింద పడలేదు. ఒక చివర పట్టుకుని నిలిచింది.",
  "Adhrushtam entante, dhoolam kindha padaledhu. Oka chivara pattukuni nilichindhi.", 4, [
    S("nandi", "a stone beam broken in the middle but still held at one end over the bull", "the beam holding on",
      "the crack, the stone bull below, a lamp", "medium shot, 35 mm lens")], tag="beam", search=T_NANDI)
B("ఎవరికీ ఏమీ కాలేదు. ఒక్కరికీ దెబ్బ తగల్లేదు.",
  "Evarikee emee kaaledhu. Okkarikee dhebba thagalledhu.", 4, [
    S("nandi", "the stone bull and the empty mandapam floor after the beam cracked, nobody inside", "the empty hall",
      "dust on the floor, a dropped flower garland, lamp light", "wide shot, 24 mm lens"), P(T_NANDI)],
  tag="beam", search=T_NANDI)
B("ఏ ఎస్ ఐ అధికారులు వెంటనే, ఇనప పైపులతో దూలానికి సపోర్ట్ పెట్టారు.",
  "A S I adhikaarulu ventane, inapa paipulatho dhoolaaniki support pettaaru.", 4, [
    S("nandi", "steel pipes wedged under a cracked stone beam as a temporary prop", "the pipes going in",
      "rope, a hammer, bricks under the pipes", "medium low shot, 35 mm lens", P=ASI)], tag="beam",
  search=T_NANDI)
B("స్ట్రక్చర్ కూలే ప్రమాదం వెంటనే లేదని, ఈ ఓ ది హిందూకి చెప్పారు.",
  "Structure koole pramaadham ventane ledhani, E O The Hindu ki cheppaaru.", 4, [
    S("nandi", "a steel pipe prop wedged firmly under the cracked beam, a hand testing it", "checking the prop",
      "a hand on the pipe, dust on the stone, lamp light", "close-up, 50 mm lens", P=ASI)], tag="beam2",
  search=T_NANDI)
B("నంది సరిగ్గా ఆ దూలానికి కిందే ఉంది. అందుకే భక్తుల్ని రావద్దన్నారు.",
  "Nandi sariggaa aa dhoolaaniki kindhe undhi. Andhuke bhakthulni raavaddhannaaru.", 4, [
    S("temple", "a rope barrier across a temple mandapam entrance, the stone bull visible behind",
      "the hall closed to pilgrims", "a hand-written board without readable text, flowers left at the rope",
      "medium shot, 35 mm lens", P=NOBODY), P(T_NANDI)], tag="beam", search=T_NANDI)
B("మరి దూలం ఎందుకు విరిగింది? అధికారులు చెప్పిన కారణం... వేరే దిక్కు నుంచి వచ్చింది.",
  "Mari dhoolam endhuku virigindhi? Adhikaarulu cheppina kaaranam... vere dhikku nunchi vacchindhi.", 4, [
    S("hills", "a quarry scar cut into a limestone hill beyond the temple valley", "the hills beyond the temple",
      "broken rock faces, a dirt track, dust in the air", "telephoto shot, 135 mm lens")], tag="cause",
  search=T_HILLS)
B("గుడికి ఐదు కిలోమీటర్ల లోపు, అక్రమ మైనింగ్ కోసం బ్లాస్టింగ్‌లు చేస్తున్నారని.",
  "Gudiki aidhu kilometerla lopu, akrama mining kosam blasting lu chesthunnaarani.", 4,
  scene=MAP([(YAG, "YAGANTI TEMPLE", 0.3), (BANAGA, "BANAGANAPALLE", 1.4)], [[78.05, 15.27], [78.3, 15.42]]),
  tag="cause", search=T_HILLS)
B("ఐదు కిలోమీటర్లు అంటే, మామూలుగా నడిస్తే దాదాపు గంట దూరం. అంత దగ్గర్లో.",
  "Aidhu kilometerlu ante, maamoolugaa nadisthe dhaadhaapu ganta dhooram. Antha dhaggarlo.", 4, [
    F("india village road walking", T_HILLS), F("india quarry stone", T_HILLS, "pan_left")], tag="cause",
  search=T_HILLS)
B("ఏ ఎస్ ఐ కర్నూలు ఇంచార్జ్ మాట ఇదే: రెండేళ్ళ క్రితమే మైన్లన్నీ మూసేశాం.",
  "A S I Kurnool incharge maata idhe: rendella krithame mainlanni moosesham.", 4,
  scene=DOC("Yaganti temple mandapam beam breaks", HINDU21, "MINES CLOSED, BLASTS GO ON",
            ["ASI Kurnool district in-charge Y. Dhaka Reddy said all the mines were closed up to Basvannakatta near "
             "the Yaganti temple two years ago, but some miscreants kept conducting blasts for illegal mining which "
             "was impacting the 15th century structure."],
            "some miscreants kept conducting blasts for illegal mining which was impacting the 15th century "
            "structure.", style="news", outlet="The Hindu", date="27 Jan 2021"), tag="cause", search=T_HILLS)
B("అయినా కొంతమంది, అక్రమంగా బ్లాస్టింగ్‌లు చేస్తూనే ఉన్నారని ఆయన చెప్పారు.",
  "Ayinaa konthamandhi, akramamgaa blasting lu chesthune unnaarani aayana cheppaaru.", 4, [
    S("hills", "a distant puff of dust rising behind a limestone ridge", "a far blast seen from the temple",
      "a dust cloud, birds lifting off, the temple tower in front", "telephoto shot, 200 mm lens", v=(
          "a small cloud of dust rises slowly behind a distant rocky ridge.",
          "the dust spreads and drifts sideways in the wind.",
          "birds lift off the cliff and circle; the dust thins out.",
          "locked-off telephoto shot", "slow drifting dust, small birds", "a dull far thud, wind"), frm="text")],
  tag="cause", search=T_HILLS)
B("రంగు రాళ్ళు, మొజాయిక్ చిప్స్ కోసం ఇచ్చిన పన్నెండు లీజులు రద్దు చేశారు కూడా.",
  "Rangu raallu, mosaic chips kosam icchina pannendu leejulu radhdhu chesaaru kuudaa.", 4, [
    S("hills", "heaps of coloured stone chips beside an abandoned quarry pit", "the quarry left behind",
      "green, red and white chips, a broken crusher, weeds", "wide shot, 28 mm lens"),
    F("stone quarry", T_HILLS)], tag="cause", search=T_HILLS, callout="12", sub="లీజులు రద్దు")
B("చుట్టూ నాలుగు ఊళ్ళ జనమే ఈ బ్లాస్టింగ్‌ని ఆపాలని, ఏ ఎస్ ఐ అధికారి కోరారు.",
  "Chuttoo naalugu oolla janame ee blasting ni aapaalani, A S I adhikaari koraaru.", 4, [
    S("hills", "a small Rayalaseema village near rocky hills, people seen from far away at a tea stall",
      "the villages around the temple", "tiled roofs, a neem tree, a tractor", "wide shot, 35 mm lens",
      P=PILGRIMS)], tag="villages", search=T_HILLS)
B("లేకపోతే, మన వారసత్వ కట్టడాన్ని కోల్పోతాం అని హెచ్చరించారు.",
  "Lekapothe, mana vaarasathva kattadaanni kolpothaam ani hecchharinchaaru.", 4, [
    S("temple", "the temple tower seen through a haze of quarry dust", "the temple fading in dust",
      "grey air, the tower outline, a dry tree", "wide telephoto shot, 135 mm lens", P=NOBODY)],
  tag="villages", search=T_TEMPLE)
B("ఇక్కడే ఇంకో ట్విస్ట్. మైన్స్ డిపార్ట్‌మెంట్ అధికారి వేరే మాట చెప్పారు.",
  "Ikkade inko twist. Mines department adhikaari vere maata cheppaaru.", 4, [
    S("office", "two government files with different stamps lying side by side on a desk", "two versions on one desk",
      "two seals, a pen between them", "top-down shot, 50 mm lens")], tag="dispute", search=T_TEMPLE)
B("ఆ ఏరియాలో మైనింగే జరగట్లేదని, న్యూ ఇండియన్ ఎక్స్‌ప్రెస్ రాసింది.",
  "Aa area lo mininge jaragatledhani, New Indian Express raasindhi.", 4,
  scene=DOC("Cracks appear on stone pillar beam of Yaganti Umamaheswara Swamy temple in Kurnool district", NIE21,
            "TWO VERSIONS",
            ["Archaeological Survey of India Kurnool district in-charge Dhaka Reddy said that though all the mines "
             "were closed two years ago, some miscreants are still conducting blasts for illegal mining.",
             "However, deputy director of mines and geology department Rajasekhar said that there was no mining "
             "going in that area."],
            "However, deputy director of mines and geology department Rajasekhar said that there was no mining "
            "going in that area.", style="news", outlet="The New Indian Express", date="27 Jan 2021"),
  tag="dispute", search=T_TEMPLE)
B("ఒకే దూలం, రెండు డిపార్ట్‌మెంట్లు, రెండు మాటలు.",
  "Oke dhoolam, rendu departmentlu, rendu maatalu.", 4, [
    S("nandi", "the propped-up cracked beam above the bull, two shadows of officials on the wall",
      "the beam between two stories", "steel pipes, lamp light, long shadows", "wide shot, 24 mm lens")],
  tag="dispute", search=T_NANDI)
B("అదే రిపోర్ట్‌లో ఇంకో లైన్. పుష్కరిణి గోడ కూడా కొంత కూలిపోయిందట.",
  "Adhe report lo inko line. Pushkarini godaa kuudaa kontha koolipoyindhata.", 4, [
    S("pond", "a section of the stone pond wall slumped inward, stones lying on the steps", "the damaged pond wall",
      "fallen blocks, green water, cracks in the steps", "medium shot, 35 mm lens")], tag="pond_wall",
  search=T_POND)
B("దూలం విరిగిన వార్త రాగానే, ఊళ్ళో పాత జోస్యం మళ్ళీ గుర్తొచ్చింది.",
  "Dhoolam virigina vaartha raagaane, oollo paatha josyam malli gurthocchindhi.", 4, [
    S("temple", "village elders talking under a tree near the temple gate, seen from far", "the old prophecy returns",
      "a tea glass, a newspaper, the gopuram behind", "wide shot, 35 mm lens", P=PILGRIMS)], tag="prophecy2",
  search=T_TEMPLE)
B("యాగంటి బసవన్న పెరిగి, కలియుగం చివర్లో అరుస్తుందట. దానికి ఇదే గుర్తు అన్నారని, డెక్కన్ క్రానికల్ రాసింది.",
  "Yaganti Basavanna perigi, Kaliyugam chivarlo arusthundhata. Dhaaniki idhe gurthu annaarani, Deccan Chronicle raasindhi.", 4,
  scene=DOC("Blasting damages centuries' old Yaganti temple", DC21, "THE OLD FORECAST",
            ["It is said the latest incident finds mention in Sidda Yogi Pothuluri Veerabrahmam forecast that "
             "Basavanna at Yaganti will grow and scream at the end of Kaliyuga."],
            "Basavanna at Yaganti will grow and scream at the end of Kaliyuga.", style="news",
            outlet="Deccan Chronicle", date="26 Jan 2021"), tag="prophecy2", search=T_NANDI)
B("ఇప్పుడు ఆలోచించండి. ఏ ఎస్ ఐ అధికారే దీన్ని పదిహేనో శతాబ్దం కట్టడం అన్నారు.",
  "Ippudu aalochinchandi. A S I adhikaare dheenni padhihēno shathaabdham kattadam annaaru.", 4, [
    S("temple", "the old temple tower under a stormy sky, cracks visible in the stone", "the old structure in danger",
      "dark clouds, a crack line, pigeons taking off", "low-angle shot, 24 mm lens", P=NOBODY)], tag="age",
  search=T_TEMPLE)
B("ఐదు వందల ఏళ్ళు నిలబడిన దూలం. ఒక్క దెబ్బతో పగిలింది.",
  "Aidhu vandhala ellu nilabadina dhoolam. Okka dhebbatho pagilindhi.", 4, [
    S("nandi", "a close view of the fresh crack running through an ancient granite beam", "the fresh break",
      "sharp grey edges inside old dark stone", "macro shot, 100 mm lens", label="500 YEARS",
      label_te="ఐదు వందల ఏళ్ళు")], tag=["age", "beam"], search=T_NANDI)
B("మనం నంది పెరుగుతుందా అని భయపడుతున్నాం. కానీ రికార్డుల్లో ఉన్న ప్రమాదం వేరే.",
  "Manam Nandi peruguthundhaa ani bhayapaduthunnaam. Kaani recordullo unna pramaadham vere.", 4, [
    S("nandi", "the stone bull calm under the propped beam, lamps lit again", "the calm bull, the real danger above",
      "steel pipes, flowers, soft lamp light", "wide shot, 28 mm lens", motion="zoom_out")], reveal=True,
  tag=["beam", "norep"], search=T_NANDI)
B("అది లోపల రాయిలో కాదు. బయట కొండల్లో పేలుతున్న మందుగుండులో ఉంది.",
  "Adhi lopala raayilo kaadhu. Bayata kondallo pelutunna mandhugundulo undhi.", 4, [
    S("hills", "a dust cloud hanging over a quarry beyond the temple at dusk", "dust over the hills at sunset",
      "orange sky, the temple tower small in front", "wide telephoto shot, 135 mm lens")], tag="cause",
  search=T_HILLS)

# ================================================================ 5 OLDER THAN THE TEMPLE
B("కానీ ఇది ఇక్కడితో ఆగలేదు. ఈ లోయ, గుడి కంటే చాలా పాతది.",
  "Kaani idhi ikkaditho aagaledhu. Ee loya, gudi kante chaalaa paathadhi.", 5, [
    S("valley", "a quiet upland valley of quartzite boulders above a temple at sunrise", "the valley waking up",
      "dew on grass, a dirt road, boulders glowing", "wide high shot, 24 mm lens", v=(
          "soft sunrise light spreads across a valley of boulders above a temple.",
          "long shadows of the boulders shorten slowly; mist lifts off the grass.",
          "a few birds fly low across the valley.",
          "slow push forward, steady", "mist lifting, birds, rocks still", "birdsong, wind"), frm="text")],
  tag="art", search=T_HILLS)
B("రెండు వేల మూడులో, కర్నూలు జిల్లాలో ఒక ఆర్కియాలజీ టీమ్ సర్వే మొదలుపెట్టింది.",
  "Rendu vela moodulo, Karnool jillaalo oka archaeology team survey modhalupettindhi.", 5, [
    S("valley", "archaeologists seen from behind walking between boulders with notebooks and a GPS pole",
      "the survey team on foot", "hats, backpacks, a measuring staff", "wide shot from behind, 35 mm lens",
      P="field archaeologists seen from behind: wide hats, khaki shirts, backpacks")], tag="art", search=T_HILLS)
B("యాగంటి లోయలో, గుడికి ఎదురుగా ఉన్న బండరాళ్ళ మీద, ఎనిమిది చోట్ల బొమ్మలు దొరికాయి.",
  "Yaganti loyalo, gudiki edhurugaa unna bandaraalla meedha, enimidhi chotla bommalu dhorikaayi.", 5,
  scene=DOC("Boivin et al., New methodological approaches to Indian rock art, Man in India 91 (2011)", MII,
            "EIGHT SITES",
            ["All but one of eight sites are located on quartzite boulders relatively high up on the valley\u2019s "
             "eastern limestone slopes overlooking the Yaganti Hindu temple to the west.",
             "Most paintings are in red, but some are also in white and black."],
            "Most paintings are in red, but some are also in white and black."), tag="art", search=T_HILLS)
B("ఎక్కువగా ఎరుపు రంగు. కొన్ని తెలుపు, కొన్ని నలుపు.",
  "Ekkuvagaa erupu rangu. Konni thelupu, konni nalupu.", 5, [
    S("valley", "red ochre animal paintings and white hand-like marks under a quartzite overhang",
      "the paintings in raking light", "faded red figures, lichen, a cracked rock face", "close-up, 85 mm lens",
      v=("warm light slowly creeps across red ochre paintings under a rock overhang.",
         "the shadow of the overhang shortens; dust drifts in the light.",
         "the camera eases closer to one red animal figure.",
         "very slow push in", "light moving, dust floating, the rock does not change", "wind in grass"),
      frm="still", cue="ఎరుపు")], tag="art", search=T_HILLS)
B("ఇదే సర్వే బొమ్మల గురించి, కేంబ్రిడ్జ్ జర్నల్ యాంటిక్విటీ ఒక పెద్ద మాట రాసింది.",
  "Idhe survey bommala gurinchi, Cambridge journal Antiquity oka peddha maata raasindhi.", 5, [
    S("office", "an archaeology journal open at photos of red rock paintings", "the journal page",
      "a printed photo of a painted deer, a scale bar", "top-down shot, 50 mm lens")], tag="antiq",
  search=T_HILLS)
B("పాత రాతి యుగం నుంచి ఇప్పటి దాకా... ప్రపంచంలోనే పొడవైన వరసల్లో ఒకటి అని.",
  "Paatha raathi yugam nunchi ippati dhaakaa... prapanchamlone podavaina varasallo okati ani.", 5, [
    S("valley", "layers of rock paintings of different ages on one boulder, red under white",
      "old art under newer art", "red deer, white symbols on top, a pilgrim's handprint",
      "close-up, 85 mm lens")], tag="antiq", search=T_HILLS)
B("మొదట వేటగాళ్ళు గీసిన పెద్ద జింకల బొమ్మలు. తర్వాత ఇనుప యుగపు మనిషి బొమ్మలు.",
  "Modhata vetagaallu geesina peddha jinkala bommalu. Tharvaatha inupa yugapu manishi bommalu.", 5, [
    S("valley", "large realistic red deer paintings on a rock wall, faded with age", "the oldest images",
      "red ochre, cracks, lichen", "close-up, 85 mm lens", cue="జింకల"),
    S("valley", "small symbolic human stick figures in red paint on a boulder", "the later human figures",
      "simple lines, a painted circle, weathered rock", "close-up, 85 mm lens", cue="మనిషి")], tag="antiq2",
  search=T_HILLS)
B("ఇటీవలి భక్తుల చేతి ముద్రలు కూడా. ఒకే రాయి మీద, వేల ఏళ్ళ కథ.",
  "Iteevali bhakthula chethi mudhralu kuudaa. Oke raayi meedha, vela ella katha.", 5, [
    S("valley", "white handprints of recent pilgrims next to faded red ancient figures on one rock",
      "old and new side by side", "white lime handprints, red ochre underneath", "medium close-up, 50 mm lens")],
  tag="antiq2", search=T_HILLS)
B("ఇప్పటికీ, యాగంటికి దిగే రోడ్డు పక్కన బండల మీద, తెల్లటి వైష్ణవ గుర్తులు వేస్తూనే ఉన్నారు.",
  "Ippatikee, Yagantiki dhige roddu pakkana bandala meedha, thellati Vaishnava gurthulu vesthune unnaaru.", 5, [
    S("valley", "big boulders by a road covered in many white V-shaped painted marks", "the pilgrims' marks",
      "white lime paint, layers of marks, a road below", "medium wide shot, 35 mm lens")], tag="white",
  search=T_HILLS)
B("అంటే, ఈ కొండల మీద మనుషులు బొమ్మలు గీయడం, గుడి కంటే ముందే మొదలైంది.",
  "Ante, ee kondala meedha manushulu bommalu geeyadam, gudi kante mundhe modhalaindhi.", 5, [
    S("ash", "an early human hand pressing red ochre onto a rock, seen from behind in silhouette",
      "the first painting being made", "a fire glow, a stone bowl of ochre", "close-up from behind, 50 mm lens")],
  tag="antiq", search=T_HILLS)
B("ఇంకా వెనక్కి వెళ్దాం. యాగంటికి దాదాపు మూడు కిలోమీటర్ల దక్షిణాన, జ్వాలాపురం.",
  "Inkaa venakki veldhaam. Yagantiki dhaadhaapu moodu kilometerla dhakshinaana, Jwaalaapuram.", 5,
  scene=MAP([(YAG, "YAGANTI", 0.3), (JWALA, "JWALAPURAM", 1.5), (BANAGA, "BANAGANAPALLE", 2.6)],
            [[78.08, 15.28], [78.27, 15.39]]), tag="jwala", search=T_HILLS)
B("అక్కడి నేలలో, ఒక బూడిద పొర ఉంది. అది ఇండోనేషియా నుంచి వచ్చింది.",
  "Akkadi nelalo, oka boodidha pora undhi. Adhi Indonesia nunchi vacchindhi.", 5, [
    S("dig", "a clean white-grey ash layer running through the wall of an excavation trench", "the ash band revealed",
      "a trowel beside it, string lines, soil above and below", "medium close-up, 50 mm lens", label="TOBA ASH",
      label_te="టోబా బూడిద")], tag=["jwala", "toba"], search=T_HILLS)
B("డెబ్బై నాలుగు వేల ఏళ్ళ క్రితం, టోబా అనే అగ్నిపర్వతం పేలింది.",
  "Debbai naalugu vela ella kritham, Toba ane agniparvatham pelindhi.", 5,
  scene=MAP([(TOBA, "TOBA, INDONESIA", 0.4), (YAG, "YAGANTI", 2.0)], [[70.0, -5.0], [105.0, 25.0]],
            routes=[(TOBA, YAG, 1.2)]), tag="toba", search=T_HILLS, callout="74,000", sub="ఏళ్ళ క్రితం")
B("భూమి మీద తెలిసిన అతి పెద్ద అగ్నిపర్వత పేలుళ్ళలో అది ఒకటి.",
  "Bhoomi meedha thelisina athi peddha agniparvatha pelullalo adhi okati.", 5, [
    S("ash", "a gigantic volcanic ash column rising into the sky over a tropical island", "the eruption seen from far",
      "lightning in the cloud, a dark sea, a red glow", "very wide shot, 16 mm lens", P=NOBODY)], tag="toba",
  search=T_HILLS)
B("అది మనుషుల మీద ఎంత దెబ్బ కొట్టిందో... సైంటిస్ట్స్ మధ్య ఇప్పటికీ చర్చే.",
  "Adhi manushula meedha entha dhebba kottindho... scientists madhya ippatikee charche.", 5, [
    S("ash", "a dark sky over a forest after an eruption, the sun a pale disc", "the world under a dim sun",
      "grey haze, still trees, no birds", "wide shot, 24 mm lens", P=NOBODY)], tag="debate", search=T_HILLS)
B("ఆ బూడిద సముద్రం దాటి, మన రాయలసీమ నేల మీద కూడా పడింది.",
  "Aa boodidha samudhram dhaati, mana Raayalaseema nela meedha kuudaa padindhi.", 5, [
    S("ash", "grey ash settling on boulders and dry grass in a South Indian valley", "ash covering the valley",
      "a dimmed sun, ash on leaves, silent air", "wide shot, 24 mm lens", P=NOBODY, v=(
          "fine grey ash falls slowly over a valley of boulders under a dim sun.",
          "the ash settles gently on rocks and dry grass, turning them grey.",
          "the light dims a little more; the ash keeps drifting down.",
          "slow sideways drift, steady", "fine ash falling softly, no fire", "low wind"), hero=True,
      frm="text")], reveal=True, tag="toba", search=T_HILLS)
B("ఆ బూడిద కింద, మనుషులు వాడిన రాతి పనిముట్లు దొరికాయి. బూడిద పైన కూడా.",
  "Aa boodidha kindha, manushulu vaadina raathi panimuttlu dhorikaayi. Boodidha paina kuudaa.", 5,
  scene=DOC("Petraglia et al., Science 317:114-116 (2007)", PUBMED, "BEFORE AND AFTER TOBA",
            ["The Youngest Toba Tuff (YTT) eruption, which occurred in Indonesia 74,000 years ago, is one of "
             "Earth's largest known volcanic events.",
             "Here we associate the YTT with archaeological assemblages at Jwalapuram, in the Jurreru River valley "
             "of southern India."],
            "Here we associate the YTT with archaeological assemblages at Jwalapuram, in the Jurreru River valley "
            "of southern India."), tag=["jwala", "toba", "tools"], search=T_HILLS)
B("సైన్స్ జర్నల్ తేల్చి చెప్పింది: ఆ పేలుడు తర్వాత కూడా, అదే పనిముట్ల పద్ధతి కొనసాగింది.",
  "Science journal thelchi cheppindhi: aa peludu tharvaatha kuudaa, adhe panimuttla paddhathi konasaagindhi.", 5, [
    S("dig", "stone flakes and a stone tool laid out on a tray beside labels", "tools from below and above the ash",
      "a scale bar, number tags without readable text, brushes", "top-down shot, 50 mm lens")], tag="tools",
  search=T_HILLS)
B("ఆ తవ్వకాలు జరిగింది జుర్రేరు నది లోయలో. మన యాగంటికి పక్కనే.",
  "Aa thavvakaalu jarigindhi Jurreru nadhi loyalo. Mana Yagantiki pakkane.", 5, [
    F("india river valley rocks", T_HILLS, "pan_left")], tag="jwala", search=T_HILLS)
B("అంటే ఆకాశం బూడిద కురిపించినా, ఈ ప్రాంత మనుషులు బతికి నిలబడ్డారు.",
  "Ante aakaasham boodidha kuripinchinaa, ee praantha manushulu bathiki nilabaddaaru.", 5, [
    S("ash", "early humans in silhouette walking out of a grey valley towards a brighter horizon",
      "people walking on after the ash", "stone tools in hand, ash on the ground, light breaking through",
      "wide shot from behind, 35 mm lens")], tag="tools", search=T_HILLS)
B("ఇప్పుడు ఆలోచించండి. ఊట, గుహలు, బొమ్మలు, బూడిద... తర్వాతే వచ్చింది మన గుడి.",
  "Ippudu aalochinchandi. Oota, guhalu, bommalu, boodidha... tharvaathe vacchindhi mana gudi.", 5,
  scene=CHECK("YAGANTI, OLDEST FIRST", [("టోబా బూడిద: డెబ్బై నాలుగు వేల ఏళ్ళు", True, 0.8),
                                       ("రాతి బొమ్మలు: పాత రాతి యుగం నుంచి", True, 2.0),
                                       ("గుడి: పదిహేనో శతాబ్దం?", True, 3.2)]), tag=["toba", "antiq", "age"],
  search=T_TEMPLE)
B("కొత్త రోడ్ వల్ల జనం పెరిగి, ఆ బొమ్మలకీ ప్రమాదం ఉందని ఆ పేపర్ హెచ్చరించింది.",
  "Kottha road valla janam perigi, aa bommalakee pramaadham undhani aa paper hecchharinchindhi.", 5, [
    S("valley", "a new tarred road cutting through a valley of painted boulders, a bus passing far away",
      "the road and the old rocks side by side", "fresh tar, dust, a painted boulder at the roadside",
      "wide shot, 28 mm lens")], tag="road", search=T_HILLS)
B("ఒకే రోడ్డు భక్తుల్ని తెచ్చింది. అదే రోడ్డు, పాత బొమ్మల్ని రిస్క్‌లో పెట్టింది.",
  "Oke roddu bhakthulni tecchindhi. Adhe roddu, paatha bommalni risk lo pettindhi.", 5, [
    F("india road hills bus", T_HILLS)], tag="road", search=T_HILLS)
B("మళ్ళీ మొదటి ప్రశ్నకి వద్దాం. నంది నిజంగా పెరుగుతోందా?",
  "Malli modhati prashnaki vaddhaam. Nandi nijamgaa perugutondhaa?", 5, [
    S("nandi", "the huge stone Nandi at night, one lamp lit before it", "back where we began",
      "a single flame, quiet, flowers", "slow push in, 35 mm lens")], tag="belief", search=T_NANDI)
B("నిజం చెప్పాలంటే, ఇప్పటి దాకా ఎవరూ తేదీలతో కొలిచి పబ్లిష్ చేయలేదు.",
  "Nijam cheppaalante, ippati dhaakaa evaroo thedheelatho kolichi publish cheyaledhu.", 5, [
    S("office", "a measuring tape and a blank notebook beside a calendar", "the measurement nobody wrote down",
      "an empty table of dates, a pencil", "top-down shot, 50 mm lens")], tag="norep", search=T_NANDI)
B("ఒక సింపుల్ పని చాలు. ఒకే చోట, ప్రతీ ఏడాది, ఒకే టేప్‌తో కొలవడం.",
  "Oka simple pani chaalu. Oke chota, prathee edaadhi, oke tape tho kolavadam.", 5, [
    S("nandi", "a heritage officer seen from behind measuring the stone Nandi with a tape, writing in a log",
      "the simple test that would settle it", "a logbook, a date column, lamp light",
      "medium shot from behind, 35 mm lens", P=ASI)], search=T_NANDI)
B("అది జరిగే దాకా, పెరుగుదల ఒక నమ్మకమే. విరిగిన దూలం మాత్రం నిజం.",
  "Adhi jarige dhaakaa, perugudhala oka nammakame. Virigina dhoolam maathram nijam.", 5,
  scene=SPLIT(T_NANDI, "BELIEF: IT GROWS", "Yaganti temple mandapam", "RECORD: THE BEAM BROKE"),
  tag=["belief", "beam"], search=T_NANDI)
B("గుడి కంటే పాత లోయ, లోయ కంటే పాత బూడిద. ఆ మధ్యలో మనం, మన నమ్మకాలు.",
  "Gudi kante paatha loya, loya kante paatha boodidha. Aa madhyalo manam, mana nammakaalu.", 5, [
    S("valley", "the temple, the painted boulders and the hills in one wide view at dusk", "all the ages in one frame",
      "lamps in the temple, dark boulders, a purple sky", "very wide shot, 20 mm lens")], search=T_HILLS)
B("ఆ దూలాన్ని నిలబెట్టే బాధ్యత మనది. నమ్మకాన్ని కాపాడాలంటే, ముందు గుడి నిలవాలి.",
  "Aa dhoolaanni nilabette baadhyatha manadhi. Nammakaanni kaapaadaalante, mundhu gudi nilavaali.", 5, [
    S("temple", "the temple and its valley at golden hour, pilgrims walking to the gate", "the temple still standing",
      "lamps lit at the gate, the cliffs glowing", "wide shot, 24 mm lens", v=(
          "golden evening light falls on a stone temple under tall cliffs; pilgrims walk slowly to the gate.",
          "lamps flicker at the gate; a light breeze moves the flags.",
          "the camera rises slowly; the cliffs glow orange behind the tower.",
          "slow crane up, steady", "small flames, cloth moving in breeze", "bells, evening birds"),
      hero=True, frm="text")], search=T_TEMPLE)
B("మీరు యాగంటి వెళ్ళారా? ఆ నందిని దగ్గరగా చూశారా? కామెంట్‌లో చెప్పండి.",
  "Meeru Yaganti vellaaraa? Aa Nandini dhaggaragaa choosaaraa? Comment lo cheppandi.", 5, [
    F("diya lamp temple", T_TEMPLE), P(T_NANDI, "zoom_out")], search=T_NANDI)
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 5, [
    S("valley", "the valley and temple from high above at dusk, the first stars", "the valley at nightfall",
      "a few lamps in the temple, dark boulders, a deep blue sky", "very wide high shot, 24 mm lens")],
  search=T_HILLS)


# Real photos (~40%, rule 4): a second real-photo shot of THIS place on every other single-shot AI beat about the
# temple, the Nandi or the pond (no `pick`: Commons search was down this session; enhance.py checks them at render).
_n = 0
for _b in beats:
    _sh = _b.get("shots") or []
    if len(_sh) == 1 and "clip" not in _sh[0] and _b["search"] in (T_TEMPLE, T_NANDI, T_POND):
        _n += 1
        if _n % 2:
            _sh.append(P(_b["search"], "zoom_out"))

# ================================================================ PROOF TABLE
def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("The Yaganti Uma Maheswara temple is in Banaganapalle mandal, Nandyal district, about 11 km from "
      "Banaganapalle, amid caves and waterfalls in the Erramala hills.", ["place"], "fact",
      [NANDYAL, HBS, HINDU26, MANUAL],
      "Yaganti lies at a distance of 11 Kms from Banganapally and 74 Kms from Nandyal situated admists natural "
      "scenery with caves and water falls around."),
    C("The presiding deity, Uma Maheswara, is a single-stone idol of Shiva and Parvati together, worshipped as an "
      "idol rather than a linga.", ["idol"], "fact", [II, NANDYAL, MII],
      "worship is conducted in the form of an idol rather than the traditional Shiva Linga."),
    C("The Agastya Pushkarini receives a continuous flow of water from the base of the hill all year.", ["pond"],
      "fact", [II, MANUAL],
      "a reservoir receiving a continuous flow of water from the hill's base throughout the year."),
    C("The 1886 Kurnool District Manual records the festival at Yaganti temple at the foot of the Erramala hills, a "
      "permanent spring irrigating mango and coconut gardens, and lists the Yaganti spring among the springs that "
      "water gardens and orchards.", ["manual", "manual2"], "fact", [MANUAL, NANDYAL, II],
      "where a permanent spring rushes from the hills irrigating a fine garden of mango, cocoanut, and other fruit "
      "trees."),
    C("The Uma-Mahesvaraswami temple and the old cave temple at Yaganti are centrally protected monuments (Rajya "
      "Sabha, 27 Feb 2007); the ASI's Science Branch did chemical preservation of the temple and its mandapas in "
      "2004-07; ASI officials look after the structure.", ["asi", "pres"], "fact", [RS07, RS08, HINDU21],
      "Old Cave Temple Yaganti"),
    C("The temple's age is disputed: Incredible India says its origins go back to the 5th-6th centuries; the ASI's "
      "Kurnool in-charge called it a 15th-century structure, a journal paper says 'apparently built in the 15th "
      "century', and the press credits the Vijayanagara rulers Harihara and Bukka.", ["age"], "disputed",
      [II, MII, HINDU21, NIE21],
      "some miscreants kept conducting blasts for illegal mining which was impacting the 15th century structure."),
    C("The hills around Yaganti are limestone with natural caves; the Belum Caves in the same district were made "
      "known in 1982, are 3,229 m long and are called the second largest natural caves of the subcontinent by the "
      "district.", ["lime", "belum"], "fact", [NANDYAL, HBS, MII],
      "Belum Caves made known in 1982 and which are the second largest natural caves in Indian Sub Continent after "
      "Meghalaya Caves."),
    C("Tradition, recorded by the district: Veera Brahmam lived in this area, wrote the Kalagnanam on palm leaves, "
      "was sheltered by Garimireddy Achamma and worked as a cowherd in her house.", ["saint"], "legend",
      [NANDYAL, VBOOK, HBS],
      "He lived in this area written \u201cKalagnanam\u201d on palm leaves."),
    C("In his traditional life story, Veerabrahmendra took Achchamma to the Yaganti temple and, asked whether the "
      "Supreme is female or male, answered that it is beyond form and gender.", ["saint_y"], "legend",
      [VBOOK, NANDYAL],
      "In Yaganti village they entered the temple of Lord \u2018Sri Yaganteswara\u2019 and worshiped him for a while."),
    C("Belief: Yaganti's Nandi grows (a pillar is said to have been removed for it) and, by the Kalagnanam prophecy "
      "as devotees read it, the stone Nandi will move and bellow at the end of Kali Yuga; after the 2021 beam "
      "break some linked it to that forecast.", ["hook", "belief", "prophecy", "prophecy2"], "legend",
      [VBOOK, DC21, BT],
      "And stone idol of Nandi would move, making a sound ' Katakata'"),
    C("The district lists the Nandi as 15' x 10' x 8' (feet) with no date of measurement.", ["size"], "fact",
      [NANDYAL, HBS],
      "The most striking scenic at this temple is huge Nandi of size of 15\u2019 X 10\u2019 X 8\u2019."),
    C("The two district texts give different distances from Nandyal: 58 km (temple tourism page, statistics "
      "handbook) and 74 km (places of interest page).", ["dist"], "fact", [NANDYAL, NANDYAL_T, HBS],
      "Yaganti lies at a distance of 11 Kms. From Banganapally and 58 Kms from Nandyal"),
    C("No published ASI measurement of the Nandi's growth was found; the ASI work on record is protection and "
      "chemical preservation.", ["norep"], "fact", [RS08, RS07, HINDU21],
      "Science Branch of Archaeological Survey of India undertakes chemical preservation werk for protected ancient "
      "monuments and temples."),
    C("On a Monday in January 2021 a stone beam of the mandapam that houses the Nandi broke but stayed held at one "
      "end; the Nandi is directly under it; ASI officials propped it with metal pipes, the EO said there was no "
      "immediate danger, and pilgrims were asked to stay away.", ["beam_hook", "beam", "beam2"], "fact",
      [HINDU21, NIE21, DC21, RS07],
      "A stone beam of the mandapam that houses the Nandi idol at the Sri Yaganti Uma Maheswara temple in the "
      "district broke on Monday afternoon"),
    C("ASI and Endowments officials blamed blasts at illegal mining sites within 5 km; the ASI's Kurnool in-charge "
      "said the mines were closed two years earlier but blasting went on; 12 leases for mosaic chips and colour "
      "stones had been cancelled; he urged the four surrounding villages to stop it.", ["cause", "villages"], "fact",
      [HINDU21, NIE21, DC21, RS07],
      "Mining and Geology Assistant Director Venugopal expressed concern at the illegal mining activity continuing "
      "though 12 of the leases for mosaic chips/ colour stones, were cancelled."),
    C("The cause is disputed between departments: the mines and geology deputy director said no mining was going on "
      "in that area.", ["dispute"], "disputed", [NIE21, HINDU21, RS07],
      "However, deputy director of mines and geology department Rajasekhar said that there was no mining going in "
      "that area."),
    C("The same report says the wall of the pushkarni in the central prakara had partly caved in.", ["pond_wall"],
      "fact", [HINDU21, II],
      "The wall of the pushkarni in the central prakara of the temple has also partially caved in"),
    C("Maha Sivaratri at Yaganti in 2016 ran from March 6 to 10 with Dhwajarohanam, Kalyanotsavam, Nandikola "
      "Utsavam and Rathotsavam; the festival draws large crowds.", ["festival", "idol"], "fact", [HINDU16, NANDYAL],
      "Maha Sivaratri festivities will be held at Sri Uma Maheswara Swamy temple at Yaganti in Kurnool district from "
      "March 6 to 10."),
    C("The Kurnool District Archaeological Project (survey from 2003) recorded eight rock-art sites in the Yaganti "
      "valley on quartzite boulders above the temple, mostly red, some white and black; the new road brings more "
      "traffic and threatens them.", ["art_tease", "art", "road"], "fact", [MII, ANT],
      "Most paintings are in red, but some are also in white and black."),
    C("The Kurnool paintings run from the Palaeolithic to the present: large deer by hunter-gatherers, symbolic "
      "humans of the Iron Age, hand-prints of recent pilgrims; one of the world's longest rock-art sequences.",
      ["antiq", "antiq2"], "fact", [ANT, MII],
      "from the realistic drawings of large deer by hunter-gatherers, through the symbolic humans of the Iron Age to "
      "the hand-prints of more recent pilgrims"),
    C("White V-shaped symbols are still painted by pilgrims on boulders by the road down to Yaganti.", ["white"],
      "fact", [MII, ANT],
      "These mark several large boulders next to the side of the road, just before it descends from the upland "
      "valley to the Yaganti temple."),
    C("The Youngest Toba Tuff eruption in Indonesia, 74,000 years ago, is one of Earth's largest known volcanic "
      "events; its ash is found with stone-tool assemblages at Jwalapuram in the Jurreru valley, a few km south of "
      "Yaganti.", ["toba_tease", "jwala", "toba"], "fact", [SCI, PUBMED],
      "The Youngest Toba Tuff (YTT) eruption, which occurred in Indonesia 74,000 years ago, is one of Earth's largest "
      "known volcanic events."),
    C("Its effect on humans is debated; at Jwalapuram the same Middle Paleolithic technology continues across the "
      "ash, suggesting people persisted in the region.", ["debate", "tools"], "fact", [PUBMED, SCI],
      "Broad continuity of Middle Paleolithic technology across the YTT event suggests that hominins persisted "
      "regionally across this major eruptive event."),
]

# ================================================================ BOARD
board = {
    "topic": "Yaganti: does the Nandi really grow? The records, the broken beam and the valley older than the temple",
    "category": "temple",
    "angle": "the 'growing' Nandi of Yaganti (Nandyal district) told as a belief, checked against the records: an "
             "undated 15' x 10' x 8' in the district texts and no ASI growth report; the one recorded event above "
             "the Nandi is the stone beam that broke in January 2021, blamed by ASI officials on illegal blasting "
             "(disputed by the mines department); the disputed age of the temple; and the valley's rock art and "
             "the Toba ash of 74,000 years ago at Jwalapuram nearby",
    "title": "యాగంటి నంది నిజంగా పెరుగుతోందా? | Yaganti Nandi Mystery Telugu",
    "title_b": "యాగంటి నంది మీద విరిగిన దూలం! | Yaganti Temple Mystery Telugu",
    "search_te": "యాగంటి నంది రహస్యం, యాగంటి గుడి చరిత్ర",
    "thumbnail_text": "యాగంటి నంది|పెరుగుతోందా?",
    "thumbnail_visual": "an enormous dark stone Nandi bull filling a dim pillared stone hall, its hump almost touching "
                        "a cracked granite ceiling beam held up by steel pipes; one clear mystery detail: the crack "
                        "in the beam right above the bull's head, lit by a single oil lamp; saturated amber and "
                        "teal, eerie",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "నంది మీద|దూలం విరిగింది!",
         "visual": "a cracked stone beam hanging over a huge stone Nandi bull, dust falling, steel pipe props"},
        {"text": "కలియుగం చివర|నంది లేస్తుందా?",
         "visual": "a huge stone Nandi in darkness with one eye catching lamp light, palm-leaf manuscripts in front"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of the head of an enormous dark stone Nandi bull with short horns, smooth "
                   "polished black stone, a red tilak on the forehead and a marigold garland, one warm oil-lamp glow "
                   "from the side, whole inside the frame with empty space above and on both sides, plain dark "
                   "background",
        "subject_style": "photo",
        "scene": "real photograph of a carved stone gopuram of an old South Indian temple at the foot of tall "
                 "layered limestone cliffs in dry rocky hills at sunrise, wide angle, calm open sky on the right",
        "big": [["YAGANTI ", "white"], ["NANDI", "yellow"]],
        "label": "NANDI పెరుగుతోందా?",
        "tag": "NANDYAL | ANDHRA PRADESH",
        "chips": [["15 FT", "NANDI LENGTH"], ["2021", "BEAM BROKE"]],
        "glow": [230, 170, 90],
        "photos": [{"search": "Uma-Maheswaraswami Temple Yaganti", "title_has": "Uma-Maheswaraswami Temple",
                    "caption": "YAGANTI TEMPLE"},
                   {"search": "Yaganti Nandi", "title_has": "Yaganti 8", "caption": "YAGANTI NANDI"}],
    },
    "description": [
        "నంద్యాల జిల్లా యాగంటి ఉమామహేశ్వర స్వామి గుడిలోని నంది పెరుగుతోందని భక్తుల నమ్మకం. కలియుగం చివర్లో రాతి "
        "నంది కదులుతుందన్న కాలజ్ఞానం జోస్యం కూడా ఉంది. ఈ నమ్మకాలని నమ్మకాలుగానే చెప్పాం, రికార్డుల్లో ఏముందో "
        "చూపించాం.",
        "రెండు వేల ఇరవై ఒకటిలో నంది మండపం దూలం విరిగింది, అక్రమ బ్లాస్టింగ్‌లే కారణమని ఏ ఎస్ ఐ అధికారులు అన్నారు. "
        "గుడి వయసు మీద భిన్నాభిప్రాయాలు, లోయలోని రాతి బొమ్మలు, పక్కనే జ్వాలాపురంలో డెబ్బై నాలుగు వేల ఏళ్ళ నాటి "
        "టోబా బూడిద కథ కూడా ఈ వీడియోలో.",
        "Does the Nandi of the Yaganti Uma Maheswara temple (Banaganapalle, Nandyal district, Andhra Pradesh) really "
        "grow? We tell the growth and the Kalagnanam prophecy as beliefs and check the records: the district's "
        "undated size, no published ASI growth measurement, the stone beam above the Nandi that broke in January "
        "2021, the disputed age of the temple, the Yaganti valley rock art and the Toba super-eruption ash at "
        "Jwalapuram. Strongest sources: Rajya Sabha answers on centrally protected monuments (2007, 2008); Nandyal "
        "district, Govt. of AP; A Manual of the Kurnool District (1886); Boivin et al., Man in India 91 (2011); "
        "Petraglia et al., Science 317 (2007); The Hindu (27 Jan 2021).",
    ],
    "tags": ["Yaganti temple", "Yaganti temple mystery in Telugu", "Yaganti Nandi", "growing Nandi",
             "Yaganti Uma Maheswara temple", "Banaganapalle", "Nandyal temples", "Andhra Pradesh temples",
             "Kalagnanam", "Veerabrahmendra Swamy", "Jwalapuram Toba", "Indian temple mysteries",
             "Telugu documentary", "Telugu facts", "Belum caves"],
    "chapters": ["పెరిగే నంది?", "ఎర్రమల లోయ", "ఒకే రాతిలో ఇద్దరు", "నంది కొలతలు", "విరిగిన దూలం",
                 "గుడి కంటే పాతది"],
    "sources": [
        {"title": "Nandyal District, Govt. of Andhra Pradesh: Places of Interest", "url": NANDYAL},
        {"title": "Hand Book of Statistics, Nandyal District 2019-20 (Chief Planning Officer)", "url": HBS},
        {"title": "Incredible India (Ministry of Tourism): A journey through Kurnool's spiritual sites", "url": II},
        {"title": "Rajya Sabha, 27 Feb 2007: Centrally protected monuments in Andhra Pradesh", "url": RS07},
        {"title": "Rajya Sabha, 6 May 2008: Chemical preservation works of ancient monuments", "url": RS08},
        {"title": "A Manual of the Kurnool District in the Presidency of Madras (1886)", "url": MANUAL},
        {"title": "Boivin et al., New methodological approaches to Indian rock art, Man in India 91 (2011)",
         "url": MII},
        {"title": "Petraglia et al., Science 317:114-116 (2007), Middle Paleolithic assemblages before and after "
                  "the Toba super-eruption", "url": SCI},
        {"title": "The Hindu (27 Jan 2021): Yaganti temple mandapam beam breaks", "url": HINDU21},
        {"title": "The New Indian Express (27 Jan 2021): Cracks appear on stone pillar beam of Yaganti temple",
         "url": NIE21},
    ],
    "comment": "నంది పెరుగుతోందని మీరు నమ్ముతారా? లేక ఎవరైనా ప్రతీ ఏడాది కొలవాలా? కామెంట్‌లో చెప్పండి.",
    "clip_board": "yaganti",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("రెండు వేల ఇరవై ఒకటి, జనవరి"), "to": at("మరి దూలం ఎందుకు విరిగింది"),
     "title": "నంది మీద దూలం విరిగింది! | Yaganti Nandi Beam Telugu",
     "comment": "ఆ దూలం ఎందుకు విరిగిందని మీకు అనిపిస్తోంది? కామెంట్‌లో చెప్పండి."},
    {"from": at("నంద్యాల జిల్లా సైట్‌లో"), "to": at("తేదీ లేని కొలతతో"),
     "title": "యాగంటి నంది కొలతలు ఇవే?! | Yaganti Nandi Size Telugu",
     "comment": "తేదీ లేని కొలతతో పెరుగుదల ఎలా తేలుస్తారు? మీ ఆన్సర్ చెప్పండి."},
    {"from": at("కాలజ్ఞానం రాసిన ఆయన"), "to": at("ఆ మాట చెప్పిన చోటే"),
     "title": "దేవుడు ఆడా, మగా? | Veerabrahmendra Yaganti Story Telugu",
     "comment": "వీరబ్రహ్మేంద్రస్వామి ఆన్సర్ మీకు ఎలా అనిపించింది?"},
    {"from": at("డెబ్బై నాలుగు వేల ఏళ్ళ క్రితం"), "to": at("అంటే ఆకాశం బూడిద"),
     "title": "రాయలసీమ మీద అగ్నిపర్వత బూడిద! | Jwalapuram Toba Ash Telugu",
     "comment": "డెబ్బై నాలుగు వేల ఏళ్ళ క్రితం మన నేల మీద బూడిద పడిందని మీకు తెలుసా?"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "yaganti.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos/footage, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
