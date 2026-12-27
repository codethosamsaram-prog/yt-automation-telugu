"""Builds boards/queue/chaya-someswara.json: whose shadow sits on the wall behind the linga at Panagal all day?

Queued script (queue writer, 2026-12-27; LOCAL TELUGU PLACES #4 "Next" in research/TOPIC_IDEAS.md and the growth
manager's note_writer of 2026-12-26, category `temple`). The evening routine releases it as boards/<date>.json
(keeps "clip_board": "chaya-someswara").
    python3.13 research/build_chaya-someswara_board.py [queue_order]
    python3.13 -m ytauto.cta boards/queue/chaya-someswara.json      # after every rebuild: the mid-video request

ANGLE: Chaya Someswara temple at Panagal, 4 km from Nalgonda. In the western shrine a dark band of shadow stands on
the wall behind the linga all through the day. Told as a walk into the temple (three shrines, one hall, epic
carvings, the Ashta-Dikpala ceiling), then who built it and when (Dhaky: Telugu Codas of Kandurunadu, ceiling =
"late in the sixties of the 11th" century; others: 12th; the 1981 Census Handbook: the Kakatiyas), then the shadow
test, then the answer the district and the 2021 paper give (not one pillar: the joined shadow of four pillars) and
the honest part: the exact physics is not agreed (reflection, scattering, layout; "theories"). Then Pachala
Someswara, the museum with lingas from drowned Yelleswaram, the tank, the Pushkaralu repairs and Shivaratri.

PROOF FIRST, every source opened in the writing session (2026-12-27):
- Nalgonda district, Govt. of Telangana (nalgonda.telangana.gov.in/tourist-place/chaya-someshwaralayam): distances;
  name; three deities (Brahma, Vishnu, Shiva); the western shrine facing east; "But it is not actually the shadow of
  any pillar"; "consolidated shadow of those four pillars"; epic reliefs; museum in the Pachala compound; Yelleswaram
  lingas (submerged); Pachala 1.2 km.
- M. A. Dhaky, Encyclopaedia of Indian Temple Architecture, South India, Upper Dravidadesa, Later Phase (AIIS 1996;
  archive.org zqpz_...): Telugu Codas of Kandurunadu; Eruva Bhima "Panugallu-puradhipa"; the Panugallu inscription of
  A.D. 1124; trikuta with a common hall; Asta-Dikpala ceiling with Natesa; "for the last time met with here"; "late
  in the sixties of the 11th rather than the 12th"; Paccala Somesvara: four shrines, c. second quarter of the 11th c.
- G. Gowda and G. Lenin Babu, "Chaya Someshwara Temple: The Magnificent Architectural Engineering and Art Grandeur",
  IJIEMR 10(9), 2021, doi 10.48047/IJIEMR/V10/I09/21 (PDF opened): "A square beam of shadow above the Linga on the
  wall is observed throughout the year"; "consolidated shadow of all the four pillars"; one's own shadow divided in
  two (told as what is said); low wall for light; "scatters light"; six subsidiary shrines; Prataparudra inscription.
  NOT used from it: its "CV Raman Effect" line (the brief: blog-level; we do not repeat it).
- Census of India 1981, District Census Handbook Nalgonda (archive.org): Panugal, Kakatiya temples, "Chhaya
  Someswaraswamy", Sivaratri attracts thousands.
- Telangana G.O. (MA&UD) Rt. 485 of 14 July 2016 (archive.org): Krishna Pushkaralu 2016, Rs 16 lakh water supply.
- The Hans India 28 Apr 2018, 28 Dec 2019, 19 Sept 2021; Organiser 27 Nov 2017; Deccan Chronicle (Udhaya Samudram
  balancing reservoir at Panagal); MCR HRD Institute (gov) course PDF listing Udayasamudram as a reservoir.
- NOT used: the 2010 physics lecturer (The Hindu, 3 June 2010) the growth manager wished for: web.archive.org was
  unreachable from this session and The Hindu's own site has no copy, so the article could not be opened; the
  full-moon-night shadow (only The Hans India, which the writer does not count as a news source); the water in the
  sanctum and the empty side sanctums (one source each); the Udayasamudram's builder and year (no strong source).
- Photos: Commons category "Sri Chaya Someswara Temple", all 89 files looked at on contact sheets; the shadow itself
  is "Chayasomeshwara Temple 01.jpg" (looked at full size). Museum photos from category "Panagal".
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 9

# ---------------------------------------------------------------- shared look
LINGA = ("one smooth solid upright black stone pillar with straight sides and a rounded dome top, on a low round "
         "stone base with a spout")
SANCTUM = ("a small dark 11th-century stone sanctum in Telangana: plain grey stone walls, a carved dark doorframe, "
           "a dark vertical band of shadow on the pale back wall above " + LINGA)
HALL = ("the pillared hall of an 11th-century Telangana temple: four tall dark polished granite pillars with "
        "lathe-turned rings and carved bands, a low stone bench round the edge, light coming in from the open sides")
OUTSIDE = ("an 11th-century trikuta temple in Telangana: three plain cube shrines with stepped pyramid towers of "
           "stone layers, a flat-roofed hall between them, an open stone courtyard, a low compound wall")
FIELDS = ("green paddy fields around a small old stone temple near Nalgonda, Telangana: palm trees, a low hill on the "
          "horizon, a mud path")
TANK = ("a large old irrigation tank beside a village temple in Telangana: stone steps down to calm water, palm "
        "trees on the far bank")
MUSEUM = ("a small open-air sculpture museum in a temple compound in Telangana: old carved stone deities, hero "
          "stones and broken temple parts on low platforms, trees")
STUDY = ("a researcher's desk: a printed journal paper, a large old encyclopaedia of temple architecture open at a "
         "temple plan, a pencil, a brass lamp")
MODEL = ("a simple study table: four small grey stone pillars standing in a row on a white sheet, a bright lamp on "
         "one side, their joined dark shadow on a small card wall")
VILLAGE = ("an old Telangana town of the 11th century: stone houses, a temple tower, a big tank, carts on a mud "
           "road")
LAMPS = "a row of small clay oil lamps on the stone steps of an old temple tank in Telangana at dusk"

NOBODY = "no people visible"
DEVOTEES = "a few Telugu devotees far away, seen from behind: sarees, dhotis, a child holding a mother's hand"
PRIEST = "an elderly Telugu temple priest seen from behind: white dhoti, angavastram, sacred thread"
SCULPTORS = "11th-century Telugu stone carvers seen from behind or far away: dhotis, head cloths, chisels"
VISITOR = "one young Telugu man seen from behind: plain shirt, dhoti, standing still in the doorway"

INDOOR = "still air inside, dust floating in the light"
DRY = "dry clear air, a little haze"
MIST = "thin morning mist over the fields"

DAWN = "soft early morning light"
NOON = "hard midday sun, short shadows outside"
DUSK = "warm low evening sun, long shadows"
LAMP = "warm oil-lamp glow, deep shadows"
DIM = "dim light from one doorway, deep shadows"

G_DOC = "warm earth tones, gentle contrast, natural documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_ARCH = "slightly faded colour film look, warm and grainy"

AVOID = ("English text, readable signs, pots, jars, lids, a face on the linga, standing Nandi, walking statues, "
         "curved North Indian towers, modern vehicles, plastic, cartoon style, real faces")

PRE = {
    "sanctum": dict(P=NOBODY, S=SANCTUM, W=INDOOR, L=LAMP, G=G_MYST),
    "hall": dict(P=NOBODY, S=HALL, W=INDOOR, L=DIM, G=G_MYST),
    "outside": dict(P=NOBODY, S=OUTSIDE, W=DRY, L=DUSK, G=G_DOC),
    "fields": dict(P=NOBODY, S=FIELDS, W=MIST, L=DAWN, G=G_DOC),
    "tank": dict(P=NOBODY, S=TANK, W=DRY, L=DUSK, G=G_DOC),
    "museum": dict(P=NOBODY, S=MUSEUM, W=DRY, L=NOON, G=G_DOC),
    "study": dict(P=NOBODY, S=STUDY, W=INDOOR, L=LAMP, G=G_ARCH),
    "model": dict(P=NOBODY, S=MODEL, W=INDOOR, L=DIM, G=G_MYST),
    "village": dict(P=NOBODY, S=VILLAGE, W=DRY, L=DUSK, G=G_ARCH),
    "lamps": dict(P=NOBODY, S=LAMPS, W=DRY, L=LAMP, G=G_DOC),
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
        s["clip_from"] = frm or "still"
        if hero:
            s["hero"] = True
    return s


def P(f, motion="zoom_in"):
    """A real Commons photo of THIS temple, named by its exact file (looked at on the contact sheet)."""
    return {"search": f, "pick": 1, "motion": motion}


def F(q, photo, motion="zoom_in"):
    """A real free-licensed footage shot with its fallback photo."""
    return {"footage": q, "search": photo, "pick": 1, "motion": motion}


beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, search=None, tag=None, callout="", sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search or T_FRONT, "visual_type": "ai_image",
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
    return {"type": "split", "split": {"left": {"search": lq, "pick": 1, "label": ll},
                                       "right": {"search": rq, "pick": 1, "label": rl}}}


# ---------------------------------------------------------------- sources
NLG = "https://nalgonda.telangana.gov.in/tourist-place/chaya-someshwaralayam/"
IJ = "https://doi.org/10.48047/IJIEMR/V10/I09/21"
DHAKY = ("https://archive.org/details/"
         "zqpz_encyclopaedia-of-indian-temple-architecture-south-india-upper-dravidadesa-l_202511")
CEN81 = "https://archive.org/details/CensusOfIndia1981DistrictCensusHandbookNalgonda"
GO16 = ("https://archive.org/details/"
        "in.gov.telangana.goir.2016-07-14.municipal-administration-and-urban-development-routine-485")
H18 = "https://www.thehansindia.com/posts/index/Sunday-Hans/2018-04-28/Glimpse-into-age-of-miracles/377426"
H19 = ("https://www.thehansindia.com/featured/sunday-hans/"
       "chaya-someswaralayam-in-nalgonda-gets-its-name-from-the-shadow-covering-the-main-deity-593408")
H21 = "https://www.thehansindia.com/telangana/temple-of-spirituality-and-architectural-marvel-707057"
ORG = "https://organiser.org/2017/11/27/119737/bharat/cover-story-chaya-someswara-swamy-temple/amp/"
DC = ("https://www.deccanchronicle.com/amp/southern-states/telangana/"
      "water-pumped-to-fill-brahman-vellamla-reservoir-2013002")
MCR = "https://mcrhrdi.gov.in/group1-2019/week1/Utilisation_of_Godavari_Krishna_Water%20and%20Kaleshwaram.pdf"

TEMPLE_LL, NALGONDA, HYD = [79.2953, 17.0775], [79.2669, 17.0504], [78.4741, 17.3606]

# exact Commons files (looked at on the contact sheets, 2026-12-27)
C = "File:11th 12th century Chaya Someshwara Temple, Panagal Telangana India - {}.jpg"
T_FRONT = C.format(46)          # the hall front between two towers
SHADOW = "File:Chayasomeshwara Temple 01.jpg"   # the shadow band behind the linga
SHADOW2 = "File:Chayasomeshwara Temple 02.jpg"
SHADOW3 = "File:Chayasomeshwara Temple 03.jpg"
SHADOW4 = "File:Chayasomeshwara Temple 04.jpg"
THREE = C.format(18)            # three towers in a row
THREE2 = C.format(38)
THREE3 = C.format(68)
SIDE = C.format(21)             # the hall and two towers from the side
FIELD = "File:Chaya Someswara Temple.jpg"       # the temple far away across paddy fields
PILLAR = C.format(14)           # one hall pillar
PILLAR2 = C.format(70)
PILLAR3 = C.format(11)
CAPITAL = C.format(12)
EPIC = C.format(35)             # carved bands on a pillar
EPIC2 = C.format(69)
EPIC3 = "File:Chayasomeshwara Temple 05.jpg"
EPIC4 = C.format(8)
CEIL = C.format(47)             # the ceiling with the central panel
CEIL2 = C.format(3)
DOOR = C.format(62)             # a lit sanctum door
DOOR2 = C.format(75)            # an entrance with carved pillars
TANKP = C.format(13)            # the temple tank and its steps
TANKP2 = C.format(33)
NANDIS = C.format(10)           # old broken Nandis gathered in a row
SUB = C.format(77)              # a subsidiary shrine on its platform
GATE = C.format(24)             # the arch on the road
TOWER = "File:Sri Chaya Someswara Temple Gopuram(dome).JPG"
OLDBOOK = "File:Sangraha Andhra Vijnana Kosham Volume Three (page 856 crop).jpg"
M_VISHNU = "File:10th century Vishnu with Dasa Avatara arching around crown, Panagal Group of Temples Telangana.jpg"
M_GANESHA = "File:12th century Ganesha ruin, Panagal Group of Temples, Telangana India.jpg"
M_YALI = "File:Decorative Yali sculpture at Panagal Museum.jpg"
M_HERO = "File:Viragal Hero stone with inscriptions on two faces, Panagal Telangana.jpg"
M_SURYA = "File:11th 12th century Surya pitha ruin, Aruna with few horses.jpg"

# ================================================================ 0 HOOK
B("మన నల్గొండ పక్కనే ఒక శివాలయం. లింగం వెనక గోడ మీద, ఒక నల్లని నీడ.",
  "Mana Nalgonda pakkane oka Shivaalayam. Lingam venaka goda meedha, oka nallani needa.", 0, [
    S("sanctum", "a dark vertical band of shadow on the pale back wall of a small stone sanctum, the linga below it",
      "the shadow standing still while an oil lamp flickers", "a brass lamp, flowers, a sacred thread on the base",
      "slow push through the carved doorway, 35 mm lens, shadow in the centre", label="CHAYA SOMESWARA",
      label_te="ఛాయా సోమేశ్వరాలయం", hero=True, v=(
          "a small oil lamp flickers at the foot of a dark stone linga inside a dim sanctum.",
          "the flame sways gently; the dark vertical shadow on the wall behind stays exactly where it is.",
          "the camera eases slowly closer through the doorway; the light stays steady to the end.",
          "slow push in, steady", "only the flame moves, the shadow and the stone never move",
          "a soft temple bell far away, quiet"))], tag=["hook", "allday"], search=SHADOW)
B("పొద్దున్న చూసినా, మధ్యాహ్నం చూసినా, సాయంత్రం చూసినా... ఆ నీడ అక్కడే.",
  "Podhdhunna choosinaa, madhyaahnam choosinaa, saayanthram choosinaa... aa needa akkade.", 0, [
    P(SHADOW), P(SHADOW2, "zoom_out")], tag=["hook", "allday"], search=SHADOW)
B("రెండు వేల ఇరవై ఒకటిలో, ఒక రీసెర్చ్ పేపర్ కూడా ఇదే రాసింది.",
  "Rendu vela iravai okatilo, oka research paper kuudaa idhe raasindhi.", 0,
  scene=DOC("Chaya Someshwara Temple: The Magnificent Architectural Engineering and Art Grandeur (IJIEMR, 2021)",
            IJ, "THROUGHOUT THE YEAR",
            ["In the garbhagriha of the western shrine there is a deep pit filled with water and the linga of "
             "Someshwara is installed on a vedi.",
             "A square beam of shadow above the Linga on the wall is observed throughout the year."],
            "A square beam of shadow above the Linga on the wall is observed throughout the year."),
  tag=["hook", "allday", "paper"], search=SHADOW)
B("సూర్యుడు ఆకాశంలో కదులుతాడు. కానీ ఈ నీడ మాత్రం కదలదు.",
  "Sooryudu aakaashamlo kadhuluthaadu. Kaani ee needa maathram kadhaladhu.", 0, [
    F("sun sky clouds", THREE, "pan_right"), P(SHADOW3)], tag=["hook", "sunpos"], search=THREE)
B("చూస్తే ముందున్న ఒక స్తంభం నీడలా ఉంటుంది. కానీ అది ఏ ఒక్క స్తంభం నీడా కాదు.",
  "Choosthe mundhunna oka sthambham needalaa untundhi. Kaani adhi e okka sthambham needaa kaadhu.", 0, [
    P(PILLAR), S("hall", "a dark carved pillar in a dim hall, the sanctum door far behind it",
                 "the pillar between the light and the sanctum", "worn carvings, a flower on the base",
                 "low shot from behind the pillar, 35 mm lens", cue="కాదు")],
  reveal=True, tag=["hook", "notone"], search=PILLAR)
B("మరి ఆ నీడ ఎవరిది? వందల ఏళ్ళుగా ఒకే చోట ఎలా నిలబడింది?",
  "Mari aa needa evaridhi? Vandala ellugaa oke chota elaa nilabadindhi?", 0, [
    P(DOOR), S("sanctum", "the shadow band on the sanctum wall seen from the hall, a lamp below", "the question hanging",
               "smoke from the lamp, a bell rope", "long lens from the hall, 85 mm")], search=DOOR)
B("నిజం చెప్పాలంటే, ఇది మొదటిసారి చదివినప్పుడు నేనూ నమ్మలేదు. రండి, కలిసి చూద్దాం.",
  "Nijam cheppaalante, idhi modhatisaari chadhivinappudu nenuu nammaledhu. Randi, kalisi chooddhaam.", 0, [
    F("india temple", FIELD, "zoom_out")], search=FIELD)
B("ఈ వీడియో చివరికి, ఆ నీడ ఎవరిదో మీకే క్లియర్‌గా అర్థమవుతుంది.",
  "Ee video chivariki, aa needa evaridho meeke clear gaa arthamavuthundhi.", 0, [
    S("hall", "sunlight entering a dark pillared hall from the open side, pillars in a row",
      "light and shade striping the floor", "dust in the light, a broom against the bench",
      "wide shot, 24 mm lens", motion="pan_left")], search=PILLAR2)
B("దారిలో ఇంకో చిక్కు ఉంది. ఈ గుడి ఎప్పుడు కట్టారో కూడా, సరిగ్గా ఎవరికీ తెలీదు.",
  "Dhaarilo inko chikku undhi. Ee gudi eppudu kattaaro kuudaa, sariggaa evarikee theleedhu.", 0,
  scene=CHECK("మూడు ప్రశ్నలు", [("ఆ నీడ ఎవరిది?", False, 0.5), ("గుడి ఎప్పుడు కట్టారు?", False, 1.6),
                              ("మీ నీడ రెండుగా?", False, 2.7)]), tag="datedispute", search=THREE2)
B("ఇంకా, ఆ గర్భగుడి ముందు నిలబడితే, మీ నీడే రెండుగా చీలిపోతుందని అంటారు.",
  "Inkaa, aa garbhagudi mundhu nilabadithe, mee neede rendugaa cheelipothundhani antaaru.", 0, [
    S("sanctum", "a man's own shadow on a sanctum wall, split into two dark halves", "the split shadow",
      "a lamp low on one side, the stone floor", "from behind the man, 35 mm lens", P=VISITOR)],
  tag="split", search=DOOR)
B("ఇదంతా జరిగేది ఒక చిన్న ఊరిలో, వరి పొలాల మధ్య.",
  "Idhantaa jarigedhi oka chinna oorilo, vari polaala madhya.", 0, [
    S("fields", "green paddy fields with a small stone temple and its stepped towers far away", "wind moving the rice",
      "palm trees, a mud path, a white egret", "wide low shot across the rice, 35 mm lens", v=(
          "green rice plants sway gently in a light breeze across a wide paddy field.",
          "a thin morning mist drifts slowly; a small stone temple stands far away.",
          "the camera glides slowly forward just above the rice.",
          "slow forward glide at the same height", "rice swaying, mist drifting, the temple never moves",
          "wind in the rice, birds")), P(FIELD)], search=FIELD)
B("ఆ ఊరి పేరు పానగల్. దాని పాత పేరులోనే, ఒక పెద్ద క్లూ దాగి ఉంది.",
  "Aa oori peru Paanagal. Dhaani paatha perulone, oka peddha clue dhaagi undhi.", 0, [
    P(GATE), S("study", "an old stone inscription rubbing on paper with one word circled", "the old name found",
               "charcoal rubbing, a pencil circle", "macro shot, 85 mm lens", label="PANUGALLU")],
  tag="panugallu", search=GATE)

# ================================================================ 1 INSIDE
B("గేటు దాటగానే, మూడు రాతి గోపురాలు ఒకే వరుసలో ఎదురవుతాయి.",
  "Gaetu dhaataganee, moodu raathi gopuraalu oke varusalo edhuravuthaayi.", 1, [
    P(THREE), P(THREE3, "zoom_out")], tag="trikuta", search=THREE)
B("మూడు గర్భగుడులు, మధ్యలో ఒకే ఒక మండపం. దీన్ని త్రికూటాలయం అంటారు.",
  "Moodu garbhagudulu, madhyalo oke oka mandapam. Dheenni thrikootaalayam antaaru.", 1, [
    S("outside", "three plain cube shrines with stepped stone towers joined by one flat-roofed hall",
      "the three towers in a row against the sky", "stone layers like steps, a small finial on each top",
      "wide frontal shot, 24 mm lens", label="3 SHRINES", label_te="మూడు గర్భగుడులు"), P(SIDE)],
  tag="trikuta", search=SIDE)
B("ఆ గోపురాలు చూడండి. పైకి వెళ్ళే కొద్దీ చిన్నవయ్యే రాతి వరుసలు, మెట్లలా.",
  "Aa gopuraalu choodandi. Paiki velle koddhee chinnavayye raathi varusalu, metlalaa.", 1, [
    P(TOWER), F("temple tower stone", THREE2)], search=TOWER)
B("గోడలు మాత్రం సింపుల్. బయట పెద్దగా బొమ్మలు లేవు.",
  "Godalu maathram simple. Bayata peddhagaa bommalu levu.", 1, [
    S("outside", "the plain smooth stone wall of a cube shrine under a stepped tower", "midday sun on bare stone",
      "big neat blocks, a thin line of moss", "close medium shot, 50 mm lens"), P(THREE3)], search=THREE3)
B("ఈ బాక్స్ లాంటి సింపుల్ గర్భగుడి ఆకారం, నిజానికి చాలా చాలా పాతది.",
  "Ee box laanti simple garbhagudi aakaaram, nijaaniki chaalaa chaalaa paathadhi.", 1, [
    S("outside", "a plain stone cube shrine with a stepped tower, seen square-on like a box", "the plain cube in sun",
      "neat big blocks, no carvings, a shadow line at the base", "frontal shot, 50 mm lens"), P(THREE2)],
  tag="dolmen", search=THREE2)
B("గుడుల మీద పెద్ద ఎన్‌సైక్లోపీడియా రాసిన ఎం. ఏ. ఢాకీ, దీని మూలం డోల్మెన్స్ అన్నారు.",
  "Gudula meedha peddha encyclopaedia raasina M. A. Dhaky, dheeni moolam dolmens annaaru.", 1,
  scene=DOC("Encyclopaedia of Indian Temple Architecture, Upper Dravidadesa, Later Phase (AIIS, 1996), p. 447",
            DHAKY, "FROM THE DOLMENS",
            ["The plain cubi-form vimana, as at Chayasomesvara temple at Panagal, has its origin in the indigenous "
             "dolmen tradition of the pre-and proto-historical times and will be frequently encountered in the "
             "buildings of Telingana."],
            "has its origin in the indigenous dolmen tradition"), tag=["dolmen", "dhaky"], search=THREE2)
B("డోల్మెన్ అంటే, చరిత్రకి ముందు కాలంలో పెద్ద బండరాళ్ళతో కట్టిన రాతి గదులు.",
  "Dolmen ante, charithraki mundhu kaalamlo peddha bandaraallatho kattina raathi gadhulu.", 1, [
    S("fields", "an ancient dolmen of huge rough stone slabs, a flat capstone on upright slabs, in dry scrub",
      "the dolmen at dawn", "lichen, thorn bushes, a rocky hill behind", "low wide shot, 24 mm lens",
      label="DOLMEN", label_te="పురాతన రాతి గది")], tag="dolmen", search=THREE2)
B("అంటే వేల ఏళ్ళ నాటి ఆ రాతి గది ఆకారమే, ఈ గుడిలో మళ్ళీ నిలబడింది.",
  "Ante vela ella naati aa raathi gadhi aakaarame, ee gudilo malli nilabadindhi.", 1, [
    P(THREE3), S("fields", "a rough ancient stone chamber and a neat stone temple cube side by side in one field",
                 "old and new shapes together", "the same box shape, morning light", "wide shot, 35 mm lens",
                 cue="గుడిలో")], tag="dolmen", search=THREE3)
B("మండపం బయటి అంచు మీద, ఏనుగుల వరుస నడుస్తున్నట్టు చెక్కారు.",
  "Mandapam bayati anchu meedha, enugula varusa nadusthunnattu chekkaaru.", 1, [
    P(C.format(55)), P(C.format(39), "pan_right")], tag="gaja", search=C.format(55))
B("ఈ డిజైన్‌ని గజపట్టి అంటారు. అప్పటి తెలంగాణ గుడుల్లో అది కొత్తగా వచ్చిన స్టైల్.",
  "Ee design ni gajapatti antaaru. Appati Telangana gudullo adhi kotthagaa vacchina style.", 1, [
    S("outside", "a long carved stone band of small elephants walking in a line along a temple base",
      "the elephants in file", "worn trunks and legs, warm sun", "close side shot, 85 mm lens",
      label="GAJAPATTI", label_te="ఏనుగుల వరుస")], tag="gaja", search=C.format(55))
B("దాని పైన చిన్న చిన్న భూతగణాలు, ఆడుకుంటున్నట్టు ఉంటాయి.",
  "Dhaani paina chinna chinna bhoothaganaalu, aadukuntunnattu untaayi.", 1, [
    P(C.format(37)), P(C.format(27), "zoom_out")], tag="gaja", search=C.format(37))
B("బయట గోడలు సింపుల్. కానీ లోపలికి అడుగుపెడితే, సీన్ రివర్స్.",
  "Bayata godalu simple. Kaani lopaliki adugupedithe, scene reverse.", 1, [
    P(DOOR2), S("hall", "a dim hall opening up behind a carved doorway, polished pillars shining",
                "the first step inside", "a worn threshold, a brass bell", "wide shot from the door, 24 mm lens",
                cue="లోపలికి")], search=DOOR2)
B("ప్రతీ గర్భగుడి ద్వారం పైన, గజలక్ష్మి బొమ్మ. కింద రెండు వైపులా ద్వారపాలకులు.",
  "Prathee garbhagudi dhvaaram paina, Gajalakshmi bomma. Kindha rendu vaipulaa dhvaarapaalakulu.", 1, [
    P(C.format(19)), P(C.format(41), "zoom_out")], tag="door", search=C.format(19))
B("మండపం మధ్యలో, నాలుగు నల్లని రాతి స్తంభాలు. బాగా పాలిష్ చేసినట్టు మెరుస్తాయి.",
  "Mandapam madhyalo, naalugu nallani raathi sthambhaalu. Baagaa polish chesinattu merusthaayi.", 1, [
    P(PILLAR2), P(CAPITAL, "zoom_out")], tag="fourpillars", search=PILLAR2)
B("ఆ స్తంభాల మీద, రామాయణం, మహాభారతం కథలు చిన్న చిన్న బొమ్మలుగా చెక్కారు.",
  "Aa sthambhaala meedha, Raamaayanam, Mahaabhaaratham kathalu chinna chinna bommalugaa chekkaaru.", 1,
  scene=DOC("Chaya Someshwaralayam, Nalgonda District, Govt. of Telangana", NLG, "EPICS IN STONE",
            ["The pillars of the temple are decorated in great detail with relief sculpture of episodes from "
             "Ramayana and Mahabharata."],
            "relief sculpture of episodes from Ramayana and Mahabharata"), tag="epics", search=EPIC)
B("ఒక వరుసలో యుద్ధం, ఇంకో వరుసలో గుర్రాలు, ఏనుగుల మీద వీరులు.",
  "Oka varusalo yuddham, inko varusalo gurraalu, enugula meedha veerulu.", 1, [
    P(EPIC2), P(EPIC4, "zoom_out")], tag="epics", search=EPIC2)
B("ఒక్కో బొమ్మ, మన అరచేయి కంటే చిన్నది. అయినా ముఖాలు, ఆయుధాలు కనిపిస్తాయి.",
  "Okko bomma, mana arachei kante chinnadhi. Ainaa mukhaalu, aayudhaalu kanipisthaayi.", 1, [
    S("hall", "a palm-sized carved panel of a warrior on a pillar band, worn but sharp", "a tiny carved battle",
      "chisel marks, a crack, dark polish", "macro shot, 100 mm lens"), P(EPIC)], search=EPIC)
B("కానీ ఢాకీ మాత్రం, ఈ స్తంభాలకి ఫుల్ మార్కులు ఇవ్వలేదు.",
  "Kaani Dhaky maathram, ee sthambhaalaki full maarkulu ivvaledhu.", 1, [P(PILLAR3)], tag="draft", search=PILLAR3)
B("మధ్యలో క్యూబ్ భాగం మరీ పెద్దది, దాని పైభాగం మరీ సన్నగా ఉంది అని రాశారు.",
  "Madhyalo cube bhaagam maree peddhadhi, dhaani paibhaagam maree sannagaa undhi ani raasaaru.", 1, [
    P(C.format(15)), S("hall", "a dark granite pillar with a big plain cube in the middle and a thin neck above it",
                       "the cube and the thin neck", "chisel marks, polish, a crack", "close low shot, 50 mm lens",
                       cue="సన్నగా")], tag="draft", search=C.format(15))
B("ఈ రకం స్తంభం పర్ఫెక్ట్ అయ్యింది, ఆ తర్వాత వంద ఏళ్ళకి పైగా గడిచాక. కాకతీయుల కాలంలో.",
  "Ee rakam sthambham perfect ayyindhi, aa tharvaatha vandha ellaki paigaa gadichaaka. Kaakatheeyula kaalamlo.", 1, [
    S("hall", "an elegant slender black polished pillar with sharp lathe-turned rings in a Kakatiya temple hall",
      "the finished form", "mirror-like polish, a lamp reflection", "low shot, 35 mm lens", label="KAKATIYA PILLARS")],
  tag="draft", search=PILLAR3)
B("ఒక రకంగా చూస్తే, రామప్ప లాంటి గుడుల స్తంభాలకి ఇది తొలి ప్రాక్టీస్ లాంటిది.",
  "Oka rakangaa choosthe, Raamappa laanti gudula sthambhaalaki idhi tholi practice laantidhi.", 1,
  scene=SPLIT(PILLAR2 + "#20", "PANAGAL, 11TH C.", "File:Ramappa Temple- Every Pillar carved.jpg", "RAMAPPA, 13TH C."),
  tag="draft", search=PILLAR2)
B("ఇక పైకప్పు చూడండి. మధ్యలో నాట్యం చేసే శివుడు, నటరాజు.",
  "Ika paikappu choodandi. Madhyalo naatyam chese Shivudu, Nataraaju.", 1, [
    P(CEIL), S("hall", "a carved stone ceiling panel with a dancing figure in the centre and eight figures around",
               "looking straight up at the ceiling", "square frames, lotus borders, soot from old lamps",
               "straight-up shot, 24 mm lens", label="NATARAJA")], tag="ceiling", search=CEIL)
B("చుట్టూ ఎనిమిది దిక్కుల దేవతలు, అష్టదిక్పాలకులు. ఈ పైకప్పు గుర్తుపెట్టుకోండి, తర్వాత పనికొస్తుంది.",
  "Chuttuu enimidhi dhikkula dhevathalu, Ashtadhikpaalakulu. Ee paikappu gurthupettukondi, tharvaatha panikosthundhi.",
  1, [P(CEIL2), P(CEIL, "zoom_out")], tag="ceiling", search=CEIL2)
B("గుడి లోపల ఇంకో ఆరు చిన్న ఉపాలయాలు కూడా ఉన్నాయి.",
  "Gudi lopala inko aaru chinna upaalayaalu kuudaa unnaayi.", 1, [
    P(SUB), S("outside", "a small plain stone subsidiary shrine on a low platform inside a temple courtyard",
              "an empty shrine in the afternoon", "a broken step, grass in the joints", "medium wide shot, 35 mm lens",
              label="6 SHRINES", label_te="ఆరు ఉపాలయాలు")], tag="six", search=SUB)
B("అన్నిటి చుట్టూ, పెద్ద రాళ్ళతో కట్టిన ప్రాకారం. అది ఇప్పటికీ చాలా వరకు నిలబడి ఉంది.",
  "Annitii chuttuu, peddha raallatho kattina praakaaram. Adhi ippatikee chaalaa varaku nilabadi undhi.", 1, [
    P(C.format(72)), S("outside", "a compound wall of huge rough stone blocks round an old temple courtyard",
                       "the wall in long evening light", "blocks the size of a cot, grass at the foot",
                       "long side shot, 50 mm lens")], tag="prakara", search=C.format(72))
B("ఇప్పుడు అసలు చోటు. పడమటి వైపు గర్భగుడి, తూర్పు వైపు చూస్తుంది.",
  "Ippudu asalu chotu. Padamati vaipu garbhagudi, thoorpu vaipu choosthundhi.", 1,
  scene=CHECK("ఎక్కడ ఆ నీడ?", [("పడమటి గర్భగుడి", True, 0.5), ("తూర్పు వైపు ముఖం", True, 1.4),
                               ("లోపల సోమేశ్వర లింగం", True, 2.3)]), tag=["west"], search=DOOR)
B("అక్కడే సోమేశ్వరుడు, లింగ రూపంలో ఉన్నాడు.",
  "Akkade Someshwarudu, linga roopamlo unnaadu.", 1, [
    P(DOOR), S("sanctum", "a dark stone linga on its base in a small sanctum, flowers and a lamp", "the lamp lit",
               "red kumkum, white flowers, a brass plate", "medium shot through the doorway, 50 mm lens",
               P=PRIEST)], tag="west", search=DOOR)
B("ఆ లింగం వెనక గోడ మీద, నిలువుగా ఒక నల్లని పట్టీ. అదే ఛాయ.",
  "Aa lingam venaka goda meedha, niluvugaa oka nallani pattee. Adhe chhaaya.", 1, [
    P(SHADOW), P(SHADOW4, "zoom_out")], reveal=True, tag=["allday", "name"], search=SHADOW)
B("ఛాయ అంటే నీడ. ఆ నీడ వల్లే, ఈ గుడికి ఛాయా సోమేశ్వరాలయం అని పేరు.",
  "Chhaaya ante needa. Aa needa valle, ee gudiki Chhaayaa Someshwaraalayam ani peru.", 1, [
    S("sanctum", "a dark shadow band on a pale wall above a linga, a single lamp at the base",
      "the shadow seen straight on", "old soot marks, a garland on the base", "frontal shot, 50 mm lens",
      label="CHAYA = SHADOW", label_te="ఛాయ అంటే నీడ"), P(SHADOW2)], tag="name", search=SHADOW2)
B("ఆ పట్టీ ఎంత నల్లగా ఉంటుందంటే, ఎవరో పెయింట్ వేశారేమో అనిపిస్తుంది.",
  "Aa pattee entha nallagaa untundhante, evaro paint vesaaremo anipisthundhi.", 1, [
    P(SHADOW3), S("sanctum", "a finger pointing at a dark shadow band on a pale stone wall without touching it",
                  "the visitor checking the wall", "the shadow falls over the hand too", "close-up, 50 mm lens",
                  P="one Telugu hand seen from behind, a red thread on the wrist")], search=SHADOW3)
B("కానీ చెయ్యి అడ్డం పెడితే, ఆ నీడ చేతి మీదకి కూడా పడుతుంది.",
  "Kaani cheyyi addam pedithe, aa needa chethi meedhaki kuudaa padutundhi.", 1, [
    S("sanctum", "a hand held in front of a sanctum wall with a dark shadow band falling across the palm",
      "the shadow on the hand", "fingers spread, lamp glow at the edge", "close-up, 85 mm lens",
      P="one Telugu hand, a red thread on the wrist")], tag="realshadow", search=SHADOW)
B("అంటే అది రంగు కాదు, నిజంగా వెలుగు అడ్డుపడటం వల్ల వచ్చిన నీడే.",
  "Ante adhi rangu kaadhu, nijangaa velugu addupadatam valla vacchina neede.", 1, [
    P(SHADOW4), F("diya lamp", SHADOW, "zoom_out")], tag="realshadow", search=SHADOW4)
B("ఇంకో విచిత్రం అంటారు. లింగం ముందు నిలబడితే, వెనక గోడ మీద మీ నీడ రెండు ముక్కలవుతుందట.",
  "Inko vichithram antaaru. Lingam mundhu nilabadithe, venaka goda meedha mee needa rendu mukkalavuthundhata.", 1, [
    S("sanctum", "a person's shadow on a sanctum wall split into two dark parts by a bright gap",
      "the shadow dividing", "lamp glow, carved doorframe edges", "from behind the person, 35 mm lens",
      P=VISITOR, label="2 SHADOWS", label_te="రెండు నీడలు")], tag="split", search=DOOR)
B("ఈ రెండు నీడల లెక్క తెలియాలంటే, ముందు ఈ గుడి కథ తెలియాలి.",
  "Ee rendu needala lekka theliyaalante, mundhu ee gudi katha theliyaali.", 1, [
    P(T_FRONT, "zoom_out")], search=T_FRONT)

# ================================================================ 2 WHO BUILT IT, AND WHEN
B("సరే, ఇంత తెలివిగా ఈ గుడిని ఎవరు కట్టారు? ఇక్కడే కథ అడ్డం తిరిగింది.",
  "Sare, intha thelivigaa ee gudini evaru kattaaru? Ikkade katha addam thirigindhi.", 2, [
    S("study", "a huge old encyclopaedia of temple architecture open at a temple plan with three shrines",
      "the plan under a lamp", "a ruler, notes in pencil, a bookmark", "top-down shot, 35 mm lens"), P(THREE)],
  search=THREE)
B("ముందు ఈ ఊరు ఎక్కడుందో చూద్దాం. నల్గొండ నుంచి నాలుగు, హైదరాబాద్ నుంచి నూట నాలుగు కిలోమీటర్లు.",
  "Mundhu ee ooru ekkadundho chooddhaam. Nalgonda nunchi naalugu, Hyderabad nunchi noota naalugu kilometerlu.", 2,
  scene=MAP([(HYD, "HYDERABAD", 0.3), (NALGONDA, "NALGONDA", 1.4), (TEMPLE_LL, "PANAGAL", 2.2)],
            [[78.3, 16.9], [79.5, 17.5]], [(HYD, TEMPLE_LL, 2.6)]), tag="place", search=FIELD)
B("ఈ పానగల్‌ని పాత శాసనాల్లో, పానుగల్లు అని రాశారు.",
  "Ee Paanagal ni paatha shaasanaallo, Paanugallu ani raasaaru.", 2, [
    S("study", "an old stone inscription with Telugu letters lit from the side", "the name in stone",
      "lichen, cracks, chalk on the letters", "raking light close-up, 85 mm lens"), P(M_HERO)],
  tag="panugallu", search=M_HERO)
B("పదకొండో శతాబ్దంలో, అది ఒక రాజవంశానికి కేంద్రం. కందూరు నాడు తెలుగు చోడులు.",
  "Padhakondo shathaabdhamlo, adhi oka raajavamshaaniki kendhram. Kandhooru naadu Telugu Chodulu.", 2, [
    S("village", "an 11th-century Telangana capital town with a temple tower and a big tank", "the town at dusk",
      "stone houses, banners, ox carts", "very wide shot, 24 mm lens",
      P="11th-century Telugu townspeople far away: dhotis, sarees, turbans"),
    P(OLDBOOK)], tag=["codas", "panugallu"], search=THREE)
B("ఆ వంశం మొదటి రాజు ఎరువ భీముడు. ఆయన బిరుదు, పానుగల్లు పురాధీశుడు.",
  "Aa vamsham modhati raaju Eruva Bheemudu. Aayana birudhu, Paanugallu puraadheeshudu.", 2, [
    S("village", "a royal seal and a palm-leaf grant on a carved wooden stand", "the title written down",
      "wax, a silk cord, a brass lamp", "close-up, 50 mm lens", label="LORD OF PANUGALLU",
      label_te="పానుగల్లు పురాధీశుడు")], tag="codas", search=THREE)
B("అంటే పానుగల్లుకి అధిపతి అని అర్థం. ఊరి పేరే ఆయన గర్వం.",
  "Ante Paanugalluki adhipathi ani artham. Oori pere aayana garvam.", 2, [
    P(GATE, "zoom_out")], tag="codas", search=GATE)
B("పదకొండు వందల ఇరవై నాలుగు నాటి, పానుగల్లు శాసనం కూడా ఉంది.",
  "Padhakondu vandala iravai naalugu naati, Paanugallu shaasanam kuudaa undhi.", 2,
  scene=DOC("Encyclopaedia of Indian Temple Architecture, South India, Upper Dravidadesa, Later Phase (AIIS, 1996)",
            DHAKY, "PANUGALLU",
            ["The dynasty's early history has been worked out from the Ollala inscription of Mallikarjuna Coda "
             "(A.D. 1098), the Panugallu inscription of A.D. 1124, and the Mamillapalli epigraph of A.D. 1178."],
            "the Panugallu inscription of A.D. 1124"), tag="codas", search=OLDBOOK)
B("ఒక గుడి వయసుని, దాని పైకప్పు చెప్పగలదా? పానగల్‌లో అదే జరిగింది.",
  "Oka gudi vayasuni, dhaani paikappu cheppagaladhaa? Paanagal lo adhe jarigindhi.", 2, [P(CEIL)], tag="ceiling",
  search=CEIL)
B("ఆ అష్టదిక్పాలకుల పైకప్పులోనే, ఢాకీ ఒక పెద్ద క్లూ పట్టుకున్నారు.",
  "Aa Ashtadhikpaalakula paikappulone, Dhaky oka peddha clue pattukunnaaru.", 2, [
    S("study", "a thick old book on temple architecture open at a ceiling drawing, a magnifying glass on it",
      "the clue found", "pencil notes in the margin", "top-down shot, 50 mm lens")], tag="dhaky", search=CEIL2)
B("తెలంగాణలో అలాంటి పైకప్పు, చివరిసారి కనిపించేది ఇక్కడే అని ఆయన తేల్చి చెప్పారు.",
  "Telanganalo alaanti paikappu, chivarisaari kanipinchedhi ikkade ani aayana thelchi cheppaaru.", 2,
  scene=DOC("Encyclopaedia of Indian Temple Architecture, Upper Dravidadesa, Later Phase (AIIS, 1996), p. 458",
            DHAKY, "THE CEILING CLUE",
            ["The Asta-Dikpala ceiling is for the last time met with here as far as Telingana is concerned and is "
             "evidence of its early date, at least late in the sixties of the 11th rather than the 12th as had "
             "been surmised by some scholars."],
            "late in the sixties of the 11th rather than the 12th"), tag=["dhaky", "datedispute"], search=CEIL)
B("ఆయన లెక్క ప్రకారం, గుడి దాదాపు పది అరవైల నాటిది. అంటే తొమ్మిది వందల ఏళ్ళ పైనే. మరి ఆ నీడ ఇన్నేళ్ళు ఎలా నిలిచింది?",
  "Aayana lekka prakaaram, gudi dhaadhaapu padhi aravaila naatidhi. Ante thommidhi vandala ella paine. Mari aa needa innellu elaa nilichindhi?", 2, [
    S("study", "an old timeline drawn on paper with a mark near the 1060s", "the date marked",
      "a pencil, an eraser, a calendar page", "top-down shot, 50 mm lens", label="c. 1060s")],
  tag=["dhaky", "datedispute"], search=CEIL)
B("కానీ కొందరు పన్నెండో శతాబ్దం అంటారు. జిల్లా సైట్ పదకొండు, పన్నెండు శతాబ్దాలు అంటుంది.",
  "Kaani kondharu pannendo shathaabdham antaaru. Jillaa site padhakondu, pannendu shathaabdhaalu antundhi.", 2,
  scene=CHECK("ఎప్పుడు కట్టారు?", [("ఢాకీ: పదకొండో శతాబ్దం", True, 0.5), ("కొందరు: పన్నెండో శతాబ్దం", True, 1.5),
                                    ("శాసనం: ఇంకా దొరకలేదు", False, 2.5)]), tag="datedispute", search=THREE)
B("ఇంకో రికార్డు, పందొమ్మిది వందల ఎనభై ఒక్క సెన్సస్ హ్యాండ్‌బుక్, మాట మార్చింది.",
  "Inko recordu, pandhommidhi vandala enabhai okka census handbook, maata maarchindhi.", 2, [
    S("study", "a thick government census handbook open at a page about temples", "the page found",
      "a stamp, a paper clip, a pencil", "top-down shot, 35 mm lens"), P(THREE2)], tag="census", search=THREE2)
B("దాని ప్రకారం, ఇక్కడ గుడులు కట్టింది కాకతీయులు.",
  "Dhaani prakaaram, ikkada gudulu kattindhi Kaakatheeyulu.", 2, [
    S("outside", "an old Telangana temple courtyard in late sun with stepped towers", "the courtyard quiet",
      "carved bands, a broken Nandi far away", "wide shot, 24 mm lens", label="KAKATIYAS?"), P(SIDE)],
  tag="census", search=SIDE)
B("పానగల్‌లో దొరికిన ఒక శాసనంలో, కాకతీయ రాజు ప్రతాపరుద్రుడి పేరు కూడా ఉంది.",
  "Paanagal lo dhorikina oka shaasanamlo, Kaakatheeya raaju Prathaaparudhrudi peru kuudaa undhi.", 2, [
    S("study", "an old Telugu stone inscription slab in a temple courtyard, one name lit by the sun",
      "the name catching the light", "lichen, chalk on the letters, a flower", "close-up, 50 mm lens",
      label="PRATAPARUDRA")], tag="prataparudra", search=M_HERO)
B("బహుశా చోడులు కట్టారు, తర్వాతి రాజులు దాన్ని ఇంకా తీర్చిదిద్దారు. ఒక్క మాటలో చెప్పాలంటే, రెండూ నిజం కావచ్చు.",
  "Bahushaa Chodulu kattaaru, tharvaathi raajulu dhaanni inkaa theerchidhiddhaaru. Okka maatalo cheppaalante, renduu nijam kaavacchu.",
  2, [P(THREE3), F("ancient temple india", THREE)], tag=["builders"], search=THREE3)
B("ఇంకో చిక్కు. మిగతా రెండు గర్భగుడులు ఎవరివి?",
  "Inko chikku. Migathaa rendu garbhagudulu evarivi?", 2, [P(DOOR2)], tag="deities", search=DOOR2)
B("జిల్లా సైట్ బ్రహ్మ, విష్ణు అంటుంది. ఇంకో రిపోర్ట్ విష్ణు, సూర్యుడు అంటుంది.",
  "Jillaa site Brahma, Vishnu antundhi. Inko report Vishnu, Sooryudu antundhi.", 2,
  scene=SPLIT(M_VISHNU + "#20", "VISHNU", M_SURYA + "#20", "SURYA?"), tag="deities", search=M_YALI)
B("ఏది ఏమైనా, అసలు స్టార్ మాత్రం పడమటి గుడిలోని ఆ నీడే.",
  "Edhi emainaa, asalu star maathram padamati gudiloni aa neede.", 2, [P(SHADOW)], search=SHADOW)

# ================================================================ 3 THE SHADOW TEST
B("ఒక్కసారి ఊహించండి. ఎండలో ఒక కర్ర పాతితే, దాని నీడ ఏం చేస్తుంది?",
  "Okkasaari oohinchandi. Endalo oka karra paathithe, dhaani needa em chesthundhi?", 3, [
    S("fields", "a wooden stick planted in dry ground with its long shadow on the soil", "the morning shadow long",
      "pebbles, dry grass, a stone marking the shadow tip", "low shot, 35 mm lens")], search=FIELD)
B("పొద్దున్న పడమటికి పొడుగ్గా పడుతుంది. మధ్యాహ్నం పొట్టిగా అవుతుంది.",
  "Podhdhunna padamatiki podugga padutundhi. Madhyaahnam pottigaa avuthundhi.", 3, [
    S("fields", "the same stick at midday with a tiny shadow at its foot", "the noon shadow short",
      "the morning stone mark far from the shadow now", "low shot, 35 mm lens", v=(
          "a wooden stick stands in dry open ground under the sun.",
          "its shadow on the soil slowly grows shorter as the light rises.",
          "the camera stays fixed; dust drifts lightly across the ground.",
          "locked-off camera", "only the shadow length and the dust change, the stick never moves",
          "wind, insects")), F("shadow sun", FIELD)], tag="normal", search=FIELD)
B("సాయంత్రం మళ్ళీ తూర్పు వైపు పొడుగవుతుంది. నీడ కదలడం, మామూలు విషయం.",
  "Saayanthram malli thoorpu vaipu podugavuthundhi. Needa kadhaladam, maamuulu vishayam.", 3, [
    S("fields", "the stick in evening light with a long shadow pointing the other way", "the evening shadow long",
      "orange light, the two morning and evening marks", "low shot, 35 mm lens"),
    F("sunset field india", FIELD)], tag="normal", search=FIELD)
B("కానీ ఈ గుడిలో ఆ రూల్ పనిచేయదు. నీడ ఎండ దిక్కుని పట్టించుకోదు.",
  "Kaani ee gudilo aa rule panicheyadhu. Needa enda dhikkuni pattinchukodhu.", 3, [
    P(SHADOW2), S("sanctum", "the dark shadow band on the sanctum wall in the same place as before",
                  "the shadow unchanged at noon", "a fresh flower, the lamp", "frontal shot, 50 mm lens")],
  tag="sunpos", search=SHADOW2)
B("సూర్యుడు ఎక్కడ ఉన్నా, అదే నీడ, అదే చోట. రోజంతా. ఇది ఎలా సాధ్యం?",
  "Sooryudu ekkada unnaa, adhe needa, adhe chota. Rojanthaa. Idhi elaa saadhyam?", 3,
  scene=DOC("Temple of spirituality and architectural marvel (The Hans India, 19 Sept 2021)", H21, "ALL DAY",
            ["The Pillars of Ardhamandapa and open spaces near the central Shiva temple were designed in such a way "
             "as to cast a unified Shadow (Chaya) constantly on the lingam throughout the day, irrespective of "
             "position of the sun."],
            "irrespective of position of the sun", style="news", outlet="The Hans India", date="19 Sept 2021"),
  tag=["sunpos", "allday"], search=SHADOW)
B("అందుకే ఏళ్ళ తరబడి, జనం దీన్ని ఒక మిరాకిల్‌లా చూశారు.",
  "Andhuke ella tharabadi, janam dheenni oka miracle laa choosaaru.", 3, [
    S("sanctum", "devotees standing quietly at a sanctum doorway, the shadow on the wall beyond them",
      "the crowd looking in", "folded hands, flowers, a bell", "from behind the devotees, 35 mm lens", P=DEVOTEES),
    F("temple bell", DOOR)], search=DOOR)
B("భక్తులకి అది శివుడి మహిమ. ఆ నమ్మకానికి మన గౌరవం ఉంటుంది.",
  "Bhakthulaki adhi Shivudi mahima. Aa nammakaaniki mana gouravam untundhi.", 3, [
    S("lamps", "small clay oil lamps burning on old stone steps at dusk", "the lamps lit one by one",
      "marigold petals, turmeric, a calm tank behind", "low wide shot, 35 mm lens", v=(
          "a row of small clay oil lamps burns on old stone steps at dusk.",
          "the flames sway gently in a light breeze; the water behind is calm.",
          "the camera slides slowly along the row; the light stays steady.",
          "slow lateral slide", "only the flames move, the steps never move", "soft wind, distant bell"))],
  search=TANKP)
B("కానీ చాలామంది తల పట్టుకున్నారు. మ్యాథ్స్, ఫిజిక్స్ లెక్కలు వేశారు.",
  "Kaani chaalaamandhi thala pattukunnaaru. Maaths, phijiks lekkalu vesaaru.", 3, [
    S("study", "a notebook full of sun-angle sketches and lines drawn between four squares", "the sums on paper",
      "a protractor, a pencil, an eraser", "top-down shot, 50 mm lens")], tag="theories", search=SHADOW)
B("రెండు వేల పద్దెనిమిదిలో ఒక పత్రిక రాసింది: ఈ నీడ మూలం, ఇంకా తేలని చిక్కుముడి అని.",
  "Rendu vela paddhenimidhilo oka pathrika raasindhi: ee needa moolam, inkaa theleni chikkumudi ani.", 3,
  scene=DOC("Glimpse into age of miracles (The Hans India, 29 April 2018)", H18, "UNRESOLVED",
            ["The origin of this chaya or shadow is an unresolved conundrum and over the years many have speculated "
             "over what could be the science behind this.",
             "These theories have remained as just that, theories and the mystery of the shadow continues to be."],
            "The origin of this chaya or shadow is an unresolved conundrum", style="news", outlet="The Hans India",
            date="29 April 2018"), tag="theories", search=SHADOW)
B("అయితే గుడి ప్లాన్ ఒక్కసారి చూడండి. అక్కడే మొదటి ఆధారం ఉంది.",
  "Aithe gudi plan okkasaari choodandi. Akkade modhati aadhaaram undhi.", 3, [
    S("study", "a temple floor plan drawn on paper: three shrines around one square hall with four pillar dots",
      "the plan with four dots circled", "a pencil, a compass, a ruler", "top-down shot, 35 mm lens",
      label="TEMPLE PLAN")], tag="fourpillars", search=THREE)
B("గర్భగుడి ఒక చీకటి గది లాంటిది. వెలుతురు వచ్చేది, ముందున్న ఒకే ద్వారం నుంచి.",
  "Garbhagudi oka cheekati gadhi laantidhi. Veluthuru vacchedhi, mundhunna oke dhvaaram nunchi.", 3, [
    S("sanctum", "a dark stone chamber lit only through one narrow doorway, a pale patch of light on the floor",
      "the single doorway glowing", "a lamp unlit, the wall dim", "from inside looking out, 24 mm lens")],
  search=DOOR)
B("పడమటి గర్భగుడికీ, మండపానికీ మధ్య, ఒక చిన్న దారి. దాన్ని అంతరాళం అంటారు.",
  "Padamati garbhagudikee, mandapaanikee madhya, oka chinna dhaari. Dhaanni antharaalam antaaru.", 3, [
    P(DOOR), S("hall", "a narrow vestibule between a pillared hall and a dark sanctum, two thin pillars at its sides",
               "looking down the vestibule", "worn floor, a lamp far inside", "long lens, 85 mm")],
  tag="antarala", search=DOOR)
B("ఆ దారికి రెండు వైపులా, రెండు సన్నని స్తంభాలు. ముందు మండపంలో నాలుగు పెద్ద స్తంభాలు.",
  "Aa dhaariki rendu vaipulaa, rendu sannani sthambhaalu. Mundhu mandapamlo naalugu peddha sthambhaalu.", 3, [
    P(PILLAR3), P(PILLAR, "zoom_out")], tag=["antarala", "fourpillars"], search=PILLAR3)
B("ఇంకో విషయం. గుడి చుట్టూ గోడ, కావాలనే తక్కువ ఎత్తులో కట్టారు.",
  "Inko vishayam. Gudi chuttuu goda, kaavaalane thakkuva etthulo kattaaru.", 3, [
    S("outside", "a low stone compound wall round an old temple, open sky and fields beyond", "light pouring in",
      "big blocks, a gap with steps, palms", "wide shot, 24 mm lens", label="LOW WALL",
      label_te="తక్కువ ఎత్తు గోడ"), P(T_FRONT)], tag="lowwall", search=T_FRONT)
B("ఎందుకు? వెలుతురు అడ్డు లేకుండా లోపలికి రావాలని.",
  "Endhuku? Veluthuru addu lekundaa lopaliki raavaalani.", 3, [
    S("hall", "daylight flooding into a pillared hall over a low wall, pillars throwing soft shadows",
      "the light coming in", "dust in the air, the sanctum dark beyond", "wide shot, 24 mm lens", v=(
          "soft daylight streams into a dim pillared stone hall from the open side.",
          "fine dust drifts slowly through the light between the pillars.",
          "the camera pushes in slowly towards the dark sanctum door; the light stays steady.",
          "slow push in", "only the dust and light move, the pillars never move", "quiet, distant birds"))],
  tag="lowwall", search=PILLAR2)

# ================================================================ 4 THE ANSWER
B("నల్గొండ గుడిలో రోజంతా కదలని ఆ నీడ ఎవరిది? ఇక్కడే అసలు కథ మొదలైంది.",
  "Nalgonda gudilo rojanthaa kadhalani aa needa evaridhi? Ikkade asalu katha modhalaindhi.", 4, [
    S("study", "a government web page printed on paper with one paragraph highlighted in yellow",
      "the paragraph found", "a highlighter, a cup of chai", "top-down shot, 50 mm lens")], search=SHADOW)
B("జిల్లా ప్రభుత్వం సైట్ ప్రకారం, ఆ నీడ ఏ ఒక్క స్తంభానిదీ కాదు. నాలుగు స్తంభాల నీడలు కలిసి, ఒకే నీడ అయ్యాయి.",
  "Jillaa prabhuthvam site prakaaram, aa needa e okka sthambhaanidhee kaadhu. Naalugu sthambhaala needalu kalisi, oke needa ayyaayi.", 4,
  scene=DOC("Chaya Someshwaralayam, Nalgonda District, Govt. of Telangana", NLG, "FOUR PILLARS",
            ["The chaya that falls on the deity looks like a shadow of one of the pillars carved in front of the "
             "sacred chamber. But it is not actually the shadow of any pillar.",
             "The dark area is formed by the reflection of light through multiple pillars placed in front of "
             "garbhagriha and the shadow is a consolidated shadow of those four pillars."],
            "the shadow is a consolidated shadow of those four pillars"),
  reveal=True, tag=["notone", "fourpillars", "theories"], search=SHADOW, callout="4 → 1", sub="FOUR PILLARS, ONE SHADOW")
B("అదే మాట, ఆ రీసెర్చ్ పేపర్ కూడా తేల్చి చెప్పింది. నాలుగూ కలిపిన నీడ.",
  "Adhe maata, aa research paper kuudaa thelchi cheppindhi. Naaluguu kalipina needa.", 4, [
    S("model", "four small grey stone pillars in a row on a white sheet, one joined dark shadow on a card wall",
      "the four shadows merging into one", "a bright lamp to one side, a ruler", "low side shot, 50 mm lens",
      label="4 PILLARS", label_te="నాలుగు స్తంభాలు")], tag=["fourpillars", "paper"], search=PILLAR)
B("ఎలా? ఒక్కో స్తంభం నీడ వేరే వేరే దిక్కుకి పడుతుంది.",
  "Elaa? Okko sthambham needa vere vere dhikkuki padutundhi.", 4, [
    S("model", "four small pillars each throwing a thin shadow in a slightly different direction",
      "four thin shadows fanning out", "lamps at two angles, a white sheet", "top-down shot, 35 mm lens")],
  tag="howjoin", search=PILLAR)
B("కానీ అన్నీ ఒక చోట మాత్రం, ఒకదాని మీద ఒకటి పడతాయి.",
  "Kaani annee oka chota maathram, okadhaani meedha okati padathaayi.", 4, [
    S("model", "four thin shadows crossing and overlapping in one dark band on a small card wall",
      "the overlap turning dark", "the rest of the card pale", "close-up, 85 mm lens")], tag="howjoin",
  search=PILLAR)
B("ఆ ఒక్క చోటే, లింగం వెనక గోడ. అందుకే అక్కడ నీడ చిక్కగా ఉంటుంది. మరి సూర్యుడు కదిలితే?",
  "Aa okka chote, lingam venaka goda. Andhuke akkada needa chikkagaa untundhi. Mari sooryudu kadhilithe?", 4, [
    P(SHADOW), P(SHADOW3, "zoom_out")], reveal=True, tag="howjoin", search=SHADOW)
B("అంటే నాలుగు టార్చ్‌లైట్లు నాలుగు వైపుల నుంచి వేసినా, మధ్యలో ఒకే చీకటి మిగిలినట్టు.",
  "Ante naalugu torchlightlu naalugu vaipula nunchi vesinaa, madhyalo oke cheekati migilinattu.", 4, [
    S("model", "four small torches shining from different sides at a row of pillars, one dark band left in the middle",
      "the one dark band that stays", "a dark room, a white card", "wide top shot, 35 mm lens")], tag="howjoin",
  search=PILLAR)
B("ఇంకా సింపుల్‌గా, నలుగురు ఫ్రెండ్స్ ఒక లైట్ ముందు వరుసగా నిలబడ్డారనుకోండి.",
  "Inkaa simple gaa, naluguru friends oka light mundhu varusagaa nilabaddaaranukondi.", 4, [
    S("model", "four small wooden figures standing in a row before a lamp, their shadows on a white card",
      "the shadows lined up", "a dark table, a pencil", "low side shot, 50 mm lens")], tag="howjoin", search=PILLAR)
B("లైట్ కొంచెం జరిపితే, ఒక్కొక్కరి నీడ పక్కకి జరుగుతుంది. కానీ నలుగురి నీడలు కలిసే చోటు, చీకటిగానే ఉంటుంది.",
  "Light konchem jaripithe, okkokkari needa pakkaki jaruguthundhi. Kaani naluguri needalu kalise chotu, cheekatigaane "
  "untundhi.", 4,
  scene=CHECK("లైట్ జరిపితే?", [("ఒక్కొక్కరి నీడ పక్కకి జరుగుతుంది", True, 0.8),
                               ("నలుగురి నీడలు కలిసే చోటు: చీకటి", True, 2.6)]), tag="howjoin", search=PILLAR)
B("సూర్యుడు కదిలితే, ఒక్కో నీడ కొంచెం కదులుతుంది. కానీ కలిసే చోటు మాత్రం దాదాపు అదే. ఎందుకు?",
  "Sooryudu kadhilithe, okko needa konchem kadhuluthundhi. Kaani kalise chotu maathram dhaadhaapu adhe. Endhuku?", 4, [
    S("model", "the four thin shadows shifted a little, their dark overlap still in the same place",
      "the overlap holding", "lamp moved, a pencil mark on the card", "top-down shot, 35 mm lens", v=(
          "four small stone pillars stand in a row on a white sheet, a joined dark shadow on a card behind.",
          "the light dims and brightens softly; the thin shadows shift a little at the edges.",
          "the dark band in the middle stays in the same place; the camera holds still.",
          "locked-off camera", "only the edges of the shadows shift, the pillars never move", "quiet room hum"))],
  tag="howjoin", search=PILLAR)
B("ఎందుకంటే గర్భగుడిలోకి ఎండ నేరుగా రాదు. మండపం నుంచి వచ్చే వెలుతురే వస్తుంది.",
  "Endhukante garbhagudiloki enda neruga raadhu. Mandapam nunchi vacche veluthure vasthundhi.", 4, [
    S("hall", "soft bounced light in a stone hall reaching a dark sanctum door, no direct sunbeam inside",
      "the soft light at the door", "pale floor, dark doorway", "long lens, 85 mm"), P(PILLAR2)],
  tag=["theories"], search=PILLAR2)
B("ఆ వెలుతురు స్తంభాల మధ్య నుంచి దారి వెతుక్కుంటుంది. జిల్లా సైట్ దాన్ని రిఫ్లెక్షన్ అంది.",
  "Aa veluthuru sthambhaala madhya nunchi dhaari vethukkuntundhi. Jillaa site dhaanni reflection andhi.", 4, [
    S("hall", "light bouncing off a polished floor between dark pillars toward a sanctum",
      "the bounced light", "reflections on the polished pillars", "low shot, 35 mm lens")],
  tag="theories", search=PILLAR3)
B("రీసెర్చ్ పేపర్ ఏమో, స్తంభాలు వెలుతురుని చెదరగొడతాయి అంది. స్కాటరింగ్.",
  "Research paper emo, sthambhaalu veluthuruni chedharagodathaayi andhi. Scattering.", 4, [
    S("hall", "a soft beam of light breaking into a faint glow around a carved pillar edge", "the light spreading",
      "dust in the glow, a dark pillar", "close-up, 85 mm lens", label="SCATTERING")], tag="theories",
  search=PILLAR3)
B("అసలు ట్విస్ట్ ఇక్కడే ఉంది. ఈ రెండూ ఒకటి కాదు, సైంటిస్ట్స్ ఇంకా ఒకే మాట మీద లేరు.",
  "Asalu twist ikkade undhi. Ee renduu okati kaadhu, scientists inkaa oke maata meedha leru.", 4,
  scene=CHECK("ఈ నీడ వెనక లెక్క?", [("నాలుగు స్తంభాలు కలిపిన నీడ", True, 0.5),
                                    ("ఎండ నేరుగా రాదు", True, 1.4), ("ఏ ఫిజిక్స్ అనేది: ఇంకా చర్చ", False, 2.4)]),
  tag="theories", search=SHADOW)
B("ఒక్కటి మాత్రం పక్కా. ఇది మ్యాజిక్ కాదు, పక్కా ప్లాన్‌తో పెట్టిన స్తంభాలు.",
  "Okkati maathram pakkaa. Idhi magic kaadhu, pakkaa plan tho pettina sthambhaalu.", 4, [
    P(PILLAR2), P(CAPITAL, "zoom_out")], tag=["fourpillars", "planned"], search=PILLAR2)
B("జిల్లా సైట్ మాటల్లో, ఎండ ఒకే చోట పడేలా స్తంభాలని లెక్కతో పెట్టారు.",
  "Jillaa site maatallo, enda oke chota padelaa sthambhaalani lekkatho pettaaru.", 4, [
    S("village", "11th-century stone carvers setting a tall pillar upright with ropes and a wooden frame",
      "the pillar lowered into place", "a plumb line, chisels, a stone base", "medium wide shot, 35 mm lens",
      P=SCULPTORS)], tag="planned", search=PILLAR)
B("మరి తొమ్మిది వందల ఏళ్ళ కిందట, కంప్యూటర్ లేకుండా ఈ లెక్క ఎలా వేశారు?",
  "Mari thommidhi vandala ella kindhata, computer lekundaa ee lekka elaa vesaaru?", 4, [
    S("village", "a master builder drawing lines with a cord and charcoal on a stone floor at dawn",
      "the lines being drawn", "a cord, pegs, a charcoal stick, a small lamp", "top-down shot, 35 mm lens",
      P="an 11th-century Telugu master builder seen from behind, white dhoti, head cloth")], search=T_FRONT)
B("దీనికి ఏ శాసనమూ జవాబు చెప్పలేదు. అదే ఈ గుడి మిగిల్చిన పెద్ద ప్రశ్న.",
  "Dheeniki e shaasanamuu javaabu cheppaledhu. Adhe ee gudi migilchina peddha prashna.", 4, [
    P(THREE, "zoom_out")], search=THREE)
B("ఇక ఆ రెండు ముక్కల నీడ సంగతి? అదే స్తంభాల ఆట అని పేపర్ అంటుంది.",
  "Ika aa rendu mukkala needa sangathi? Adhe sthambhaala aata ani paper antundhi.", 4, [
    S("sanctum", "a person's shadow on a pale wall with a bright vertical gap cutting it in two",
      "the gap in the shadow", "a lamp, the carved doorframe", "from behind, 35 mm lens", P=VISITOR)],
  tag="split", search=DOOR)
B("నిజానికి ఆ పేపర్ కూడా, దాన్ని ఒక చెప్పుకునే వింతగానే రాసింది.",
  "Nijaaniki aa paper kuudaa, dhaanni oka cheppukune vinthagaane raasindhi.", 4,
  scene=DOC("Chaya Someshwara Temple: The Magnificent Architectural Engineering and Art Grandeur (IJIEMR, 2021)",
            IJ, "TWO SHADOWS",
            ["Another architectural wonder apart from the shadow that falls on the deity, if one stands in front of "
             "the Shiva Linga in the inner sanctum, they will find their own shadow divided into two parts behind "
             "the wall of the deity."],
            "they will find their own shadow divided into two parts behind the wall of the deity"),
  tag="split", search=DOOR)
B("మీరు పానగల్ వెళ్తే, ఆ రెండు నీడలు చెక్ చేసి కామెంట్‌లో చెప్పండి.",
  "Meeru Paanagal velthe, aa rendu needalu check chesi commentlo cheppandi.", 4, [
    F("india temple", FIELD), P(DOOR2)], search=DOOR2)

# ================================================================ 5 AROUND THE TEMPLE, TODAY
B("ఇది ఇక్కడితో ఆగలేదు. ఒక కిలోమీటర్ దూరంలో, ఇంకో పాత శివాలయం ఉంది.",
  "Idhi ikkaditho aagaledhu. Oka kilometer dhooramlo, inko paatha Shivaalayam undhi.", 5, [
    S("outside", "another old stone temple with carved walls among trees a short distance away", "the second temple",
      "a dusty road, palm trees", "wide shot, 35 mm lens"), F("india village road", FIELD)],
  tag="pachala", search=FIELD)
B("దాని పేరు పచ్చల సోమేశ్వరాలయం. నాలుగు గర్భగుడులు, ఒకే మండపం.",
  "Dhaani peru Pacchala Someshwaraalayam. Naalugu garbhagudulu, oke mandapam.", 5, [
    S("outside", "an 11th-century temple with four shrines around one long pillared hall, carved outer walls",
      "the long hall seen from the side", "carved bands, a broken roof edge", "wide shot, 24 mm lens",
      label="4 SHRINES", label_te="నాలుగు గర్భగుడులు")], tag="pachala", search=FIELD)
B("ఢాకీ లెక్కలో అది ఇంకా పాతది. దాదాపు పదకొండో శతాబ్దం మొదటి సగం.",
  "Dhaky lekkalo adhi inkaa paathadhi. Dhaadhaapu padhakondo shathaabdham modhati sagam.", 5, [
    S("study", "the same thick architecture book open at a four-shrine temple plan", "the older plan",
      "a pencil mark, a bookmark", "top-down shot, 50 mm lens", label="c. 1025-1050")], tag="pachala",
  search=OLDBOOK)
B("పానగల్‌లో గుడులు ఈ రెండే కాదు. సెన్సస్ హ్యాండ్‌బుక్ చెన్నకేశవస్వామి గుడి పేరు కూడా రాసింది.",
  "Paanagal lo gudulu ee rende kaadhu. Census handbook Chennakeshavaswaami gudi peru kuudaa raasindhi.", 5, [
    P(M_VISHNU), S("village", "small old stone temples scattered among fields and palms around a big tank",
                   "temples dotting the landscape", "evening haze, a cart track", "very wide shot, 24 mm lens")],
  tag="moretemples", search=M_YALI)
B("ఢాకీ పుస్తకంలో అక్కడి వేంకటేశ్వర గుడి కూడా ఉంది. అదీ అదే చోడుల స్టైల్.",
  "Dhaky pusthakamlo akkadi Venkateshwara gudi kuudaa undhi. Adhee adhe Chodula style.", 5, [
    S("study", "an architecture book open at a photo plate of a small plain old temple", "the plate found",
      "a bookmark, pencil notes", "top-down shot, 50 mm lens")], tag="moretemples", search=OLDBOOK)
B("అంటే ఒకప్పుడు పానగల్, గుడులతో నిండిన ఒక రాజధాని. ఈరోజు అది నల్గొండ పక్కన ఒక చిన్న ఏరియా.",
  "Ante okappudu Paanagal, gudulatho nindina oka raajadhaani. Eeroju adhi Nalgonda pakkana oka chinna area.", 5, [
    S("village", "an 11th-century temple town at dusk with many stone towers and a big tank", "the old capital",
      "lamps on the towers, carts", "very wide shot, 24 mm lens"), P(GATE)], tag=["moretemples", "codas"],
  search=GATE)
B("ఆ గుడి ఆవరణలో ఒక చిన్న మ్యూజియం. పాత విగ్రహాలు, వీరగల్లులు అక్కడ ఉన్నాయి.",
  "Aa gudi aavaranalo oka chinna museum. Paatha vigrahaalu, veeragallulu akkada unnaayi.", 5,
  scene=DOC("Chaya Someshwaralayam, Nalgonda District, Govt. of Telangana", NLG, "THE MUSEUM",
            ["Several sculptures collected from this area are preserved at the museum constructed in the compound "
             "of Pachala Someswara Swamy temple."],
            "preserved at the museum constructed in the compound of Pachala Someswara Swamy temple"),
  tag="museum", search=M_YALI)
B("వీరగల్లు అంటే, ఊరి కోసం పోరాడి చనిపోయిన వీరుడి గుర్తుగా నిలబెట్టే రాయి.",
  "Veeragallu ante, oori kosam poraadi chanipoyina veerudi gurthugaa nilabette raayi.", 5, [
    P(M_HERO), P("File:Hero stone, Viragal Panagal, Telangana India 2.jpg", "zoom_out")], search=M_HERO)
B("అక్కడ కొన్ని శివలింగాలు, ఏలేశ్వరం అనే ఊరి నుంచి తెచ్చారు.",
  "Akkada konni Shivalingaalu, Eleshwaram ane oori nunchi thecchaaru.", 5, [
    S("museum", "old stone lingas on low platforms in an open-air temple museum", "the lingas in a row",
      "fallen leaves, a small label plate without text", "medium shot, 50 mm lens"), P(M_GANESHA)],
  tag="yelleswaram", search=M_GANESHA)
B("కానీ ఆ ఊరు ఇప్పుడు లేదు. నాగార్జునసాగర్ డ్యామ్ కట్టినప్పుడు, అది నీళ్ళలో మునిగిపోయింది.",
  "Kaani aa ooru ippudu ledhu. Naagaarjunasaagar dam kattinappudu, adhi neellalo munigipoyindhi.", 5, [
    S("tank", "a wide calm reservoir at dusk where a village once stood, a few treetops near the shore",
      "the water over the lost village", "still water, birds low over it", "very wide shot, 24 mm lens", v=(
          "a wide calm reservoir lies still at dusk under a soft orange sky.",
          "gentle ripples move across the water; a few birds fly low.",
          "the camera drifts slowly forward over the water; the light stays steady.",
          "slow forward drift", "gentle ripples and birds, the shore never moves", "water lapping, birds")),
    F("dam reservoir india", FIELD)], reveal=True, tag="yelleswaram", search=FIELD)
B("ఆ మునిగిన ఊరి దేవుళ్ళు, ఇప్పుడు పానగల్‌లో ఉన్నారు. పక్కనే ఉన్న గుడిలో, నీడ ఎందుకు కదలదు?",
  "Aa munigina oori dhevullu, ippudu Paanagal lo unnaaru. Pakkane unna gudilo, needa endhuku kadhaladhu?", 5, [P(M_HERO), P(M_SURYA)],
  tag="yelleswaram", search=M_HERO)
B("ఛాయా సోమేశ్వరాలయం పక్కనే, ఉదయసముద్రం అనే పెద్ద చెరువు ఉంది.",
  "Chhaayaa Someshwaraalayam pakkane, Udhayasamudhram ane peddha cheruvu undhi.", 5, [
    S("tank", "a huge old tank beside a temple, stone steps in front, water to the horizon", "the evening calm",
      "palm trees, a small boat far away", "wide shot, 24 mm lens"), F("lake sunrise india", TANKP)],
  tag="tank", search=TANKP)
B("ఈ రోజుకీ ఆ చెరువు నుంచి, చుట్టుపక్కల ఊళ్ళకి నీళ్ళు పంపిస్తున్నారు.",
  "Ee rojukee aa cheruvu nunchi, chuttupakkala oollaki neellu pampisthunnaaru.", 5, [
    P(TANKP2), S("tank", "an irrigation canal leaving a big tank into green fields", "water flowing out",
                 "a sluice gate, green rice, a footpath", "wide shot, 35 mm lens")], tag="tank", search=TANKP2)
B("గుడి కోనేరులో కూడా స్టెప్స్ ఉన్నాయి. పండగల్లో అక్కడ దీపాలు వెలుగుతాయి.",
  "Gudi konerulo kuudaa steps unnaayi. Pandagallo akkada dheepaalu veluguthaayi.", 5, [
    P(TANKP), F("diya lamp", TANKP, "zoom_out")], tag="shivaratri", search=TANKP)
B("రెండు వేల పదహారు కృష్ణా పుష్కరాలకి, గుడికి నీళ్ళ పైప్‌లైన్ కోసం పదహారు లక్షలు ఇచ్చారు.",
  "Rendu vela padhahaaru Krishnaa Pushkaraalaki, gudiki neella pipeline kosam padhahaaru lakshalu icchaaru.", 5,
  scene=DOC("G.O. Rt. No. 485, MA&UD (C) Dept., Govt. of Telangana, 14 July 2016", GO16, "KRISHNA PUSHKARALU 2016",
            ["MA&UD Dept. - Krishna Pushkaralu, 2016 - Administrative sanction for an amount of Rs. 16.00 lakhs for "
             "providing water supply arrangements at Chaya Someswara Swamy temple, Nalgonda - Accorded - Orders - "
             "Issued."],
            "Rs. 16.00 lakhs"), tag="pushkar", search=TANKP, callout="₹16 LAKH", sub="KRISHNA PUSHKARALU 2016")
B("అప్పుడే కోనేరు, పార్కింగ్ కూడా శుభ్రం చేశారని రిపోర్టులు చెప్తున్నాయి.",
  "Appude koneru, parking kuudaa shubhram chesaarani reportulu chepthunnaayi.", 5, [
    P(TANKP2, "zoom_out")], tag="pushkar", search=TANKP2)
B("శివరాత్రికి వేల మంది భక్తులు ఇక్కడికి వస్తారు, అని సెన్సస్ హ్యాండ్‌బుక్ కూడా రాసింది.",
  "Shivaraathriki vela mandhi bhakthulu ikkadiki vasthaaru, ani census handbook kuudaa raasindhi.", 5, [
    S("outside", "an old three-towered temple courtyard full of devotees on a festival night, lamps everywhere",
      "the festival crowd", "flower garlands, lamps, a decorated doorway", "wide high shot, 24 mm lens",
      P=DEVOTEES, label="SHIVARATRI", label_te="శివరాత్రి"), F("temple festival india", T_FRONT)],
  tag="shivaratri", search=T_FRONT)
B("కార్తీక పౌర్ణమికి కూడా, ఇక్కడ జనం కిటకిటలాడుతారు.",
  "Kaarthika pournamiki kuudaa, ikkada janam kitakitalaaduthaaru.", 5, [
    S("lamps", "many small oil lamps glowing on temple tank steps on a full-moon night", "the lamps and the moon",
      "a round moon over the water, petals", "wide low shot, 24 mm lens", P=DEVOTEES)], tag="shivaratri",
  search=TANKP)
B("మీరు నల్గొండ వెళ్తే, ఈ రెండు గుడులూ ఒకే రోజు చూడొచ్చు. మధ్యలో దూరం కిలోమీటర్ పైనే.",
  "Meeru Nalgonda velthe, ee rendu guduluu oke roju choodocchu. Madhyalo dhooram kilometer paine.", 5, [
    F("india village road", FIELD), P(SIDE)], tag="pachala", search=SIDE)
B("ఇప్పుడు మొదటి ప్రశ్నకి వద్దాం. ఆ నీడ ఎవరిది?",
  "Ippudu modhati prashnaki vaddhaam. Aa needa evaridhi?", 5,
  scene=CHECK("మూడు ప్రశ్నలు: జవాబులు", [("నీడ: నాలుగు స్తంభాలు కలిపి", True, 0.5),
                                          ("కట్టింది: పదకొండో శతాబ్దం? ఇంకా చర్చ", False, 1.6),
                                          ("రెండు నీడలు: చెప్పుకునే వింత", False, 2.7)]),
  tag=["fourpillars", "datedispute", "split"], search=SHADOW)
B("అది ఏ మాయా కాదు. నాలుగు స్తంభాల నీడలు కలిసిన, ఒకే నీడ.",
  "Adhi e maayaa kaadhu. Naalugu sthambhaala needalu kalisina, oke needa.", 5, [
    P(PILLAR), P(PILLAR3, "zoom_out")], tag="fourpillars", search=PILLAR)
B("కానీ అది అంత అందంగా, అంత ఎగ్జాక్ట్‌గా పడటమే అసలు అద్భుతం.",
  "Kaani adhi antha andhangaa, antha exact gaa padatame asalu adbhutham.", 5, [
    P(SHADOW2), P(CEIL, "zoom_out")], search=SHADOW2)
B("ఆ శిల్పులు కావాలనే ప్లాన్ చేశారా? లేక, అదృష్టం కొద్దీ అలా కుదిరిందా?",
  "Aa shilpulu kaavaalane plan chesaaraa? Leka, adhrushtam koddhee alaa kudhirindhaa?", 5, [
    S("village", "stone carvers resting at dusk beside a finished temple hall, seen from far behind",
      "the work finished", "chisels laid down, a lamp lit", "wide shot from behind, 35 mm lens", P=SCULPTORS)],
  search=T_FRONT)
B("మీకు ఏమనిపిస్తోంది? కామెంట్‌లో రాయండి. నేను ప్రతీ కామెంట్ చదువుతాను.",
  "Meeku emanipisthondhi? Commentlo raayandi. Nenu prathee comment chadhuvuthaanu.", 5, [P(SIDE)], search=SIDE)
B("తొమ్మిది వందల ఏళ్ళు దాటినా, సూర్యుడు రోజూ కదులుతూనే ఉన్నాడు. ఆ నీడ మాత్రం అక్కడే.",
  "Thommidhi vandala ellu dhaatinaa, Sooryudu rojuu kadhuluthune unnaadu. Aa needa maathram akkade.", 5, [
    S("outside", "three stepped stone temple towers against a fading orange sky, birds crossing",
      "the last light on the towers", "palm silhouettes, first stars", "wide low shot, 24 mm lens", hero=True,
      frm="photo", v=(
          "the last orange light of evening glows on three stepped stone temple towers.",
          "a few birds cross the sky slowly; thin clouds drift behind the towers.",
          "the camera pulls back slowly; the light fades gently but stays visible to the end.",
          "slow pull back", "only clouds, birds and light move, the towers never move", "evening birds, wind"))],
  search=THREE)
B("ఇది కేవలం పాత రాళ్ళ కథ కాదు. మన తెలుగు నేల మీద జరిగిన ఇంజనీరింగ్ కథ.",
  "Idhi kevalam paatha raalla katha kaadhu. Mana Telugu nela meedha jarigina engineering katha.", 5, [
    P(SHADOW), P(THREE, "zoom_out")], search=SHADOW)
B("మన నేల దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana nela dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 5, [
    P(FIELD, "zoom_out")], search=FIELD)

# the last clip starts on a real photo (clip_from "photo"): give it the photo it starts on
for _b in beats:
    for _s in _b.get("shots") or []:
        if _s.get("clip_from") == "photo":
            _s["search"], _s["pick"] = THREE, 1


# chapter 1 is too long (critic T10): the sanctum and the shadow become a chapter of their own
_cut = next(i for i, b in enumerate(beats) if b["narration"].startswith("ఇప్పుడు అసలు చోటు"))
for _b in beats[_cut:]:
    _b["chapter"] += 1

# A photo used again shows another close-up of itself ("File:X.jpg#NN" = a wide cut starting NN% down), so no
# frame repeats (writer warning); the first use shows it whole.
_seen = {}
_CUTS = (35, 15, 55, 25, 45, 5, 65)
for _b in beats:
    for _s in _b.get("shots") or []:
        _f = _s.get("search", "")
        if _f.startswith("File:") and "still" not in _s:
            _k = _seen.get(_f, 0)
            _seen[_f] = _k + 1
            if _k:
                _s["search"] = f"{_f}#{_CUTS[(_k - 1) % len(_CUTS)]}"


# ================================================================ PROOF TABLE
def CL(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS.get(t, [])})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    CL("In the western shrine of the Chaya Someswara temple a shadow stands on the wall behind the linga all through "
       "the day; the 2021 IJIEMR paper says a square beam of shadow above the linga is observed throughout the year.",
       ["allday", "paper"], "fact", [NLG, IJ, H21],
       "One of the garbhagrihas situated in the west and facing east contains a continuing shadow of a pillar "
       "throughout the day."),
    CL("The shadow falls on the linga irrespective of the position of the sun.", ["sunpos"], "fact", [H21, NLG, H18],
       "The pillars in the temple are strategically placed so that the light falls at the same place throughout "
       "the day."),
    CL("The temple is named after the shadow: chaya means shadow in Telugu.", ["name"], "fact", [NLG, IJ, H19],
       "The temple got the name as it is believed that the formation of relentless shadow (Chaya in Telugu) of a "
       "pillar falls over the main deity of Shivalingam throughout the day."),
    CL("It looks like the shadow of one pillar but is not the shadow of any single pillar; it is the consolidated "
       "shadow of the four pillars in front of the sanctum.", ["notone", "fourpillars", "howjoin"], "fact",
       [NLG, IJ, H19],
       "But it is not actually the shadow of any pillar."),
    CL("How exactly the light makes the joined shadow is not agreed: the district page speaks of reflection of light "
       "through multiple pillars, the 2021 paper of pillars that scatter light, a 2018 report calls the origin an "
       "unresolved conundrum and the explanations theories.", ["theories"], "disputed", [NLG, IJ, H18],
       "The dark area is formed by the reflection of light through multiple pillars placed in front of garbhagriha"),
    CL("The pillars were placed on purpose so that the light falls at the same place; the temple's low surrounding "
       "wall lets light in unhindered.", ["planned", "lowwall"], "fact", [NLG, IJ],
       "The temple has a low surrounding wall to allow unhindered inflow of light."),
    CL("The temple is at Panagal, about 4 km from Nalgonda and about 104 km from Hyderabad.", ["place"], "fact",
       [NLG, H21, H19],
       "4 km from Nalgonda Bus Station and 104 km from Hyderabad"),
    CL("It is a trikuta: three shrines sharing one common hall.", ["trikuta"], "fact", [DHAKY, NLG, IJ],
       "The Chayasomeshwara is a Trikuta, situated inside the compound built of large blocks of stones."),
    CL("The hall's pillars carry relief sculpture of episodes from the Ramayana and the Mahabharata.", ["epics"],
       "fact", [NLG, IJ, H21],
       "The pillars of the temple are decorated in great detail with relief sculpture of episodes from Ramayana and "
       "Mahabharata."),
    CL("The hall's ceiling is an Ashta-Dikpala ceiling with Nataraja (Natesa) in the centre.", ["ceiling"], "fact",
       [DHAKY, IJ, H21],
       "An Asta-Dikpala ceiling with Natesa in the center covers the nave of the hall."),
    CL("Besides the main temple there are six subsidiary shrines inside the compound wall.", ["six"], "fact",
       [IJ, H21],
       "Other than the main temple, there are six subsidiary shrines within the Prakara walls."),
    CL("Dhaky: the plain cube-form shrine of the Chaya Someswara temple has its origin in the indigenous dolmen "
       "tradition of pre- and proto-historic times.", ["dolmen"], "fact", [DHAKY, IJ],
       "has its origin in the indigenous dolmen tradition"),
    CL("The hall's base carries a gajapatti, a band of elephants moving in file, a new element in that period, with "
       "frolicking bhutas above.", ["gaja"], "fact", [DHAKY, IJ],
       "realistically rendered elephants moving in file"),
    CL("The sanctum doorways have dvarapalas on the jambs and Gajalakshmi on the lintel.", ["door"], "fact",
       [IJ, DHAKY],
       "the lintel with the figure of Gajalakshmi"),
    CL("Dhaky finds the hall's pillars 'still far away from perfection' (the cube part too large, the part above too "
       "narrow); the perfect form of this pillar came in the late 12th and early 13th centuries, in the Kakatiya "
       "period.", ["draft"], "fact", [DHAKY, IJ],
       "still far away from perfection"),
    CL("The complex is enclosed by a prakara of large blocks, virtually intact (Dhaky), partly ruined (2021 paper).",
       ["prakara"], "fact", [DHAKY, IJ],
       "The whole complex is surrounded by a prakara-wall of large blocks, now partly ruined."),
    CL("Panagal has more old temples: the 1981 Census Handbook names Chennakesavaswamy besides the two Someswara "
       "shrines, and Dhaky describes a Venkatesvara temple there in the Telugu Codas' style.", ["moretemples"], "fact",
       [CEN81, DHAKY, NLG],
       "Chhaya Someswaraswamy and Chennakesavaswamy are the most important"),
    CL("The other two shrines are named differently: Brahma and Vishnu (district page) or Vishnu and Surya (The Hans "
       "India, 2021).", ["deities"], "disputed", [NLG, H21],
       "The complex houses three deities \u2013 Brahma, Vishnu and Shiva facing three different directions connected "
       "by common mahamandapa."),
    CL("Panagal is the ancient Panugallu; Eruva Bhima, apparently the founder of the Telugu Codas of Kandurunadu, was "
       "called 'Panugallu-puradhipa', lord of Panugallu, and Panagal was the Kunduru Chodas' capital.",
       ["panugallu", "codas"], "fact", [DHAKY, H19],
       "took pride in calling themselves"),
    CL("There is a Panugallu inscription of A.D. 1124 among the records of this dynasty.", ["codas"], "fact",
       [DHAKY, H19],
       "the Panugallu inscription of A.D. 1124"),
    CL("Dhaky (AIIS Encyclopaedia, 1996) dates the temple to the Telugu Codas, mid 11th century: its Ashta-Dikpala "
       "ceiling, the last one in Telangana, points to 'late in the sixties of the 11th rather than the 12th'; others "
       "date it to the 12th century; the district page says 11th-12th centuries.", ["dhaky", "datedispute"],
       "disputed", [DHAKY, NLG, H18],
       "late in the sixties of the 11th rather than the 12th"),
    CL("The 1981 District Census Handbook says the Kakatiyas built many temples at Panugal, Chhaya Someswaraswamy "
       "among the most important; the 2021 paper too ties Panagal's temples to the Kakatiya period.", ["census"],
       "disputed", [CEN81, IJ],
       "The Kakatiyas constructed here many temples"),
    CL("An inscription at Panagal names the Kakatiya king Prataparudra.", ["prataparudra"], "fact", [IJ, H19],
       "An inscription mentioning Pratap Rudra the greatest Kakatiyaking on PachalaSomeswara temple"),
    CL("Built by the Kunduru Chodas and embellished by later dynasties of Telangana (the two views can both hold).",
       ["builders"], "fact", [NLG, H21, DHAKY],
       "This amazing temple, engineered by the Kunduru, testifies the fantastic creative thinking and scientific "
       "knowledge of its architects."),
    CL("Said to happen: standing before the linga, one's own shadow appears divided into two parts on the wall.",
       ["split"], "legend", [IJ],
       "they will find their own shadow divided into two parts behind the wall of the deity"),
    CL("Pachala Someswara temple stands about 1.2 km away; it has four shrines sharing one hall and Dhaky dates it to "
       "about the second quarter of the 11th century.", ["pachala"], "fact", [DHAKY, NLG, H18],
       "is c. second quarter of the 11 century"),
    CL("Sculptures from the area are kept in the museum in the Pachala Someswara compound; some lingas there came "
       "from Yelleswaram, a village submerged when the Nagarjuna Sagar dam was built.", ["museum", "yelleswaram"],
       "fact", [NLG, ORG],
       "Some of the ancient shivalingas preserved in the museum were collected from a village called Yelleswaram, "
       "which was submerged during the construction of"),
    CL("The Udayasamudram beside the temple is today a balancing reservoir at Panagal that supplies water to the "
       "area.", ["tank"], "fact", [H18, DC, MCR],
       "The Panagal Tank, also known as Udaysamudram, is a balancing reservoir that today meets the irrigation and "
       "drinking water needs of over five hundred villages near here."),
    CL("For the Krishna Pushkaralu 2016 the Telangana government sanctioned Rs 16 lakh for water supply at the "
       "temple, and the temple was cleaned up for the occasion.", ["pushkar"], "fact", [GO16, H19],
       "Administrative sanction for an amount of Rs. 16.00 lakhs for providing water supply arrangements at Chaya "
       "Someswara Swamy temple"),
    CL("Sivaratri at Panagal attracts thousands of devotees; crowds also come on Karthika Pournami.", ["shivaratri"],
       "fact", [CEN81, H21],
       "Devotees in and around the Nalgonda visit the temple on Shiva Ratri and Karthika Pournami"),
]

# ================================================================ BOARD
board = {
    "topic": "Chaya Someswara temple, Panagal: the shadow behind the linga that stays all day",
    "category": "temple",
    "angle": "At Panagal near Nalgonda a dark band of shadow stands on the wall behind the linga all day while the "
             "sun moves. A walk in (three shrines, one hall, epic carvings, the Ashta-Dikpala ceiling), who built it "
             "and when (Dhaky's ceiling clue: the 1060s; others: 12th century; the census: the Kakatiyas), the "
             "shadow test, the answer the district and a 2021 paper give (not one pillar: four pillars' joined "
             "shadow) and what is still argued (reflection or scattering); then Pachala Someswara, the lingas of "
             "drowned Yelleswaram, the tank, the 2016 Pushkaralu and Shivaratri",
    "title": "ఈ నీడ ఎవరిది? రోజంతా కదలని నీడ! | Chaya Someswara Temple Mystery Telugu",
    "title_b": "నల్గొండ గుడిలో కదలని నీడ! | Panagal Chaya Someswara Shadow Telugu",
    "search_te": "ఛాయా సోమేశ్వర ఆలయం, పానగల్ నీడ రహస్యం",
    "thumbnail_text": "ఈ నీడ|ఎవరిది?",
    "thumbnail_visual": "inside a dark old stone sanctum, a black Shiva linga with an oil lamp, and on the pale wall "
                        "behind it one sharp dark vertical band of shadow with no object in front; one clear mystery "
                        "detail: the shadow band, lit at its edges by warm lamp light; saturated amber and teal",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "4 స్తంభాలు|ఒకే నీడ?!",
         "visual": "four dark carved temple pillars in a row and one dark shadow band on a sanctum wall beyond them"},
        {"text": "సూర్యుడు కదిలినా|నీడ కదలదు!",
         "visual": "a dark shadow band on a temple wall with the sun shown in three positions in the sky outside"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of a dark smooth stone Shiva linga, one solid upright pillar with straight "
                   "sides and a rounded dome top on a low round base, white flowers and one small oil lamp at its "
                   "foot, a sharp dark vertical shadow band on the pale wall behind it, whole inside the frame with "
                   "empty space above and on both sides, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of an old stone temple with three stepped pyramid towers among green paddy fields "
                 "near Nalgonda at sunset, wide angle, a calm open sky on the right",
        "big": [["CHAYA ", "white"], ["SOMESWARA", "yellow"]],
        "label": "SHADOW ఎవరిది?",
        "tag": "NALGONDA | 11TH CENTURY",
        "chips": [["4 PILLARS", "ONE SHADOW"], ["3 SHRINES", "ONE HALL"]],
        "glow": [230, 160, 80],
        "photos": [{"search": SHADOW, "title_has": "Chayasomeshwara Temple 01", "caption": "THE SHADOW"},
                   {"search": THREE, "title_has": "India - 18.jpg", "caption": "CHAYA SOMESWARA TEMPLE"}],
    },
    "description": [
        "నల్గొండ పక్కనే పానగల్‌లో ఉన్న ఛాయా సోమేశ్వరాలయం. పడమటి గర్భగుడిలో లింగం వెనక గోడ మీద, రోజంతా ఒకే చోట "
        "ఒక నల్లని నీడ నిలబడి ఉంటుంది. సూర్యుడు కదిలినా అది కదలదు. ఆ నీడ ఎవరిది? ఈ గుడి ఎవరు, ఎప్పుడు కట్టారు?",
        "జిల్లా ప్రభుత్వం, రెండు వేల ఇరవై ఒకటి రీసెర్చ్ పేపర్ ఏం చెప్పాయో, ఇంకా ఏ విషయంలో ఒకే మాట లేదో చూపించాం. "
        "పచ్చల సోమేశ్వరాలయం, మునిగిపోయిన ఏలేశ్వరం లింగాలు, ఉదయసముద్రం చెరువు కూడా ఈ వీడియోలో ఉన్నాయి.",
        "Why does a shadow stay on the wall behind the linga all day at the Chaya Someswara temple in Panagal, "
        "Nalgonda, Telangana? A walk through this 11th-century trikuta temple (three shrines, one hall, Ramayana and "
        "Mahabharata carvings, the Ashta-Dikpala ceiling), the dating debate (M. A. Dhaky's ceiling clue for the "
        "1060s against the 12th century), and the answer: not one pillar's shadow but the joined shadow of four "
        "pillars, with the exact physics still argued. Also Pachala Someswara, the Panagal museum and the lingas of "
        "drowned Yelleswaram. Strongest sources: Nalgonda District, Govt. of Telangana; M. A. Dhaky, Encyclopaedia "
        "of Indian Temple Architecture, Upper Dravidadesa, Later Phase (AIIS, 1996); Gowda and Lenin Babu, IJIEMR "
        "10(9), 2021; Census of India 1981, District Census Handbook Nalgonda; Telangana G.O. Rt. 485 (2016).",
    ],
    "tags": ["Chaya Someswara Temple", "Chaya Someswara temple mystery Telugu", "Panagal temple",
             "Chaya Someshwaralayam", "Nalgonda temples", "shadow temple Telangana", "Pachala Someswara temple",
             "Panagal museum", "Telangana temples history", "Kunduru Chodas", "Kakatiya temples",
             "temple mystery Telugu", "Telugu documentary", "Telugu facts", "Indian temple architecture"],
    "chapters": ["కదలని నీడ", "గుడి లోపల", "లింగం వెనక నీడ", "ఎవరు కట్టారు? ఎప్పుడు?", "నీడ పరీక్ష", "అసలు నిజం", "చుట్టూ, ఈరోజు"],
    "sources": [
        {"title": "Nalgonda District, Govt. of Telangana: Chaya Someshwaralayam", "url": NLG},
        {"title": "M. A. Dhaky, Encyclopaedia of Indian Temple Architecture, South India, Upper Dravidadesa, Later "
                  "Phase (AIIS, 1996), pp. 456-459", "url": DHAKY},
        {"title": "G. Gowda, G. Lenin Babu, Chaya Someshwara Temple: The Magnificent Architectural Engineering and "
                  "Art Grandeur, IJIEMR 10(9), 2021", "url": IJ},
        {"title": "Census of India 1981, District Census Handbook, Nalgonda", "url": CEN81},
        {"title": "Govt. of Telangana, G.O. Rt. No. 485, MA&UD (C), 14 July 2016 (Krishna Pushkaralu)", "url": GO16},
        {"title": "The Hans India, 29 April 2018: Glimpse into age of miracles", "url": H18},
        {"title": "The Hans India, 19 Sept 2021: Temple of spirituality and architectural marvel", "url": H21},
    ],
    "comment": "ఛాయా సోమేశ్వరాలయం మీరు చూశారా? ఆ నీడని శిల్పులు కావాలనే ప్లాన్ చేశారంటారా? కామెంట్‌లో చెప్పండి.",
    "clip_board": "chaya-someswara",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("ఒక్కసారి ఊహించండి"), "to": at("సూర్యుడు ఎక్కడ ఉన్నా"),
     "title": "సూర్యుడు కదిలినా నీడ కదలదు! | Chaya Someswara Shadow Telugu",
     "comment": "కర్ర నీడ కదులుతుంది, ఈ గుడి నీడ ఎందుకు కదలదు అనిపిస్తోంది?"},
    {"from": at("నల్గొండ గుడిలో రోజంతా"), "to": at("ఆ ఒక్క చోటే"),
     "title": "నాలుగు స్తంభాలు, ఒకే నీడ! | Panagal Temple Shadow Secret Telugu",
     "comment": "నాలుగు స్తంభాల నీడ ఒకే చోట, ఇది ప్లానా అదృష్టమా?"},
    {"from": at("ఒక గుడి వయసుని"), "to": at("ఆయన లెక్క ప్రకారం"),
     "title": "ఒక పైకప్పు గుడి వయసు చెప్పింది! | Chaya Someswara History Telugu",
     "comment": "ఒక పైకప్పు వయసు చెప్పగలదా? మీకేమనిపిస్తోంది?"},
    {"from": at("అక్కడ కొన్ని శివలింగాలు"), "to": at("ఆ మునిగిన ఊరి"),
     "title": "మునిగిపోయిన ఊరి లింగాలు! | Yelleswaram Lingas Panagal Telugu",
     "comment": "నీళ్ళలో మునిగిన ఊళ్ళ దేవుళ్ళ కథలు మీకు తెలుసా?"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "chaya-someswara.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search') and not s.get('still'))} real photos/footage, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
