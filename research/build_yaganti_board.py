"""Builds boards/queue/yaganti.json: does the Yaganti Nandi really grow? What the stones themselves say.

Queued script (queue writer, 2026-12-23; LOCAL TELUGU PLACES #2 in research/TOPIC_IDEAS.md; "yaganti temple mystery
in telugu" is in data/promote.json search_ideas). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "yaganti").
    python3.13 research/build_yaganti_board.py [queue_order]
    python3.13 -m ytauto.cta boards/queue/yaganti.json      # the mid-video request, after every rebuild

ANGLE: Telugu papers write that the stone Nandi (Basavanna) of Yaganti grows "one inch every 20 years" by an
archaeology-department estimate (Sakshi 2019) or that the ASI "confirmed" it (Andhra Jyothi 2025). We looked for that
measurement in every ASI / Parliament / epigraphy record we could open and found none, so the growth is told as a
BELIEF (legend), with Brahmam's Kalagnanam prophecy, the pillar story, Agastya, the crows and Chitteppa all hedged.
The proven story is older and bigger: a Western Chalukya Kannada inscription of 1111-12 AD (gift to god Indresvara,
"probably the present Yagantisvara temple"), Telugu inscriptions of the 14th-15th centuries and a 15th-century
Vijayanagara gopura (T. N. Ramachandran 1950-51), a 16th-century record of land given to the masons and cartmen who
built the temple, a Kiratarjuniya frieze like Lepakshi's, eight rock-art sites in the Yaganti valley (Man in India
2011), the 1886 Kurnool Manual's spring, Parliament's 1953 vote that made the temple a monument of national
importance, and the 2021 cracked beam over the Nandi (weathering vs blasting, disputed).

PROOF FIRST, every source opened in the writing session (2026-12-23):
- ASI, List of Centrally Protected Monuments (asi.nic.in/pdf/CPM_List.pdf): "105. Old Cave Temple Yaganti Kurnool";
  "106. Uma-Mahesvaraswami Temple Yaganti Kurnool".
- Lok Sabha Debates, 3 Dec 1953 (archive.org eparlib.nic.in.55629): the Ancient and Historical Monuments ...
  (Declaration of National Importance) Amendment Bill; amendment inserting "ANDHRA STATE District Kurnool 1.
  Umamahesvaraswami Temple .. Yaganti 2. Old Cave Temple Yaganti ..."; "The motion was adopted."
- Lok Sabha written answer, 15 Jul 1991 (archive.org eparlib.nic.in.12977): "45. Yaganti ... Old cave temple 1954
  46. Do. ... Umamahesvaraswami temple 1954" (centrally protected temples and the year).
- Rajya Sabha written answers: 6 May 2008 (rsdebate.nic.in.105322, "Chemical Preservation to Sri Uma Maheswara Swamy
  temple, Yaganti, Distt. Kurnool"); 7 Mar 2006 (rsdebate.nic.in.51568, ASI expenditure at "Sri Umamaheswara Swamy
  Temple at Yaganti").
- ASI, South Indian Inscriptions Vol. XXVII, No. 20 (A.R. No. 21 of 1941-42), archive.org and the DHARMA edition
  (dharmalekha.info): "Slab set up in the orchard called Sasanamgunti-tota. Tribhuvanamalla, 1111-12 A.D. This broken
  record seems to register a gift of land to god Indresvara by Ketamalla-nayaka ..."
- Annual Report on Indian Epigraphy 1939-40 to 1942-43 (archive.org): Yaganti in "Banganapalle State"; No. 21 "comes
  from Yaganti ... grant of land to the temple of Indresvara which is probably the present Yagantisvara temple which,
  as an important pilgrimage centre in this State, attracts large crowds during some festivals"; App. B: a record
  that "Refers to gifts of land made to certain artisans such as masons, cartmen, etc., who served in the
  construction of the temple. In characters of the 16th century A.D."
- T. N. Ramachandran, "The Kiratarjuniyam or 'Arjuna's Penance' in Indian Art", Journal of the Indian Society of
  Oriental Art XVIII (1950-51), archive.org dli.ministry.15542: Yaganti 8 miles west of Banganapalli; temple of Siva as
  Ardhanarisvara with a stone-built tank and mandapa; Kiratarjuniya frieze; Sivaratri festival; "Telugu inscriptions
  of the 14th and 15th centuries A.D., while its main Gopura is in the characteristic Vijayanagara style of the 15th
  century A.D."; "Lepaksi is 116 miles south south-west of Yaganti. Like the Lepaksi carvings the frieze of Yaganti
  may date from the 16th century A.D."
- N. Boivin, J. Blinkhorn, J. Hampson, R. Korisettar, M. Petraglia, "New methodological approaches to Indian rock
  art: preliminary report from the Kurnool District Archaeological Project", Man in India 91(2) 2011, 235-257
  (archive.org dli.calcutta.06868): eight sites in the Yaganti valley, red/white/black paintings; white symbols still
  made today; the temple "apparently built in the 15th century", spring and limestone caves; pilgrims walk from
  Maddileti.
- A Manual of the Kurnool District (1886), archive.org in.ernet.dli.2015.279408: "Yaganti spring, which supplies
  water to several gardens and orchards belonging to the Nabob of Banganapalle"; the festival at the temple "where a
  permanent spring rushes from the hills irrigating a fine garden of mango, cocoanut, and other fruit trees".
- Nandyal district, Govt. of AP (nandyal.ap.gov.in/temple-tourism): Yaganti 11 km from Banganapally, 58 km from
  Nandyal; "The presiding deity is Uma Maheswara Swamy ... This deity is in the form of Statue"; "huge Nandi";
  Mahasivaratri.
- News (dated, opened): Deccan Chronicle 14 Feb 2018 (crows legend, caves), 27 Jan 2021 (cracked beam over the Nandi,
  Brahmam's forecast, "as per the archaeological evidence ... Harihara Bukka Rayulu"), 29 Jan 2021 (inquiry: not
  blasts; sedimentary beam weathering / settlement; an activist disputes it); Sakshi 27 Aug 2019 (the "one inch every
  20 years" estimate, the pradakshina memory, Agastya, Kakasura, Shani); Andhra Jyothi 6 Nov 2025 (archive.org e-paper:
  Kalagnanam line, "ASI confirmed", Chitteppa "ne kanti", Agastya pushkarini through a small Nandi's mouth); The Hindu
  6 Mar 2016 (Maha Sivaratri festivities at Yaganti: Nandikola Utsavam, Rathotsavam); Alayalu Devalayalu (Madhunapantula
  Satyanarayana Sastri & Mallampalli Sarabheswara Sarma, archive.org: Agastya and the Pandavas at Yaganti, beliefs).
- NOT used: the 2021 crack has only Deccan Chronicle reports (the claim pairs them with the ASI list for the
  protected status, and is marked disputed). The 2026 archive.org devotee booklet on Yaganti credits "Google Gemini"
  and is not cited. Wikipedia, temple blogs: leads only. Commons/Openverse answered HTTP 429 all session: real-photo
  shots carry `search` only (no `pick`); enhance.py tops them up at render time; thumbnail photo titles ("Yaganti 7",
  "Yaganti 8") were read in the Wikipedia article's file list. No real person appears; the 1941 epigraphist, the
  priests and the devotees are roles, seen from behind. Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 9

# ---------------------------------------------------------------- shared look
TEMPLE = ("an old Vijayanagara-style Shiva temple complex at the foot of steep red rocky hills in Rayalaseema, Andhra "
          "Pradesh: a tall stepped granite gopuram, pillared mandapas, a stone tank, cliffs with cave mouths behind")
NANDI = ("an open pillared stone mandapa of an old Andhra Shiva temple: a huge seated stone Nandi bull of dark "
         "grey stone fills it, square granite pillars stand very close around the bull")
TANK = ("a square stone temple tank of an old Andhra temple with steps on all sides and a pillared stone colonnade "
        "around it, clear green water, a small carved stone Nandi head spout in the wall")
CAVE = ("a natural limestone cave high in red rocky hills above an old Andhra temple, a narrow steep stone stairway "
        "cut into the rock, a small dim shrine inside the cave")
SANCTUM = ("a dim granite sanctum of an old Andhra Shiva temple: a single black stone image of Shiva and Parvati "
           "seated side by side, brass oil lamps, marigold garlands, a carved stone doorway")
HILLS = ("the Erramala hills of Rayalaseema, Andhra Pradesh: red and grey rock cliffs, dry scrub forest, a narrow "
         "green valley with mango and coconut trees at its foot")
MYTH = ("a mythic forest valley in red rocky hills of the epic age: a cave mouth, a still spring pool, huge old "
        "trees, mist")
ORCHARD = ("a shady mango orchard at the foot of red hills in Rayalaseema: an old broken stone slab with carved "
           "letters standing upright in the grass")
DESK = ("a 1940s archaeology field office in a South Indian village: a wooden table with paper estampages of "
        "inscriptions, ink, a brass lamp, a canvas tent wall")
FRIEZE = ("the inner wall of a stone colonnade around a temple tank: a long weathered relief frieze of carved "
          "figures, hunters, a boar and dogs, worn grey granite")
ROCKART = ("a dry valley of quartzite boulders above a limestone slope in Andhra Pradesh: faded red ochre paintings "
           "of stick figures and animals under a rock overhang")
OFFICE = ("a 1950s Indian government records room: old printed parliamentary volumes, files tied with red tape, a "
          "wooden desk, a ceiling fan")

NOBODY = "no people visible"
PRIEST = ("an elderly Andhra temple priest in a white dhoti and angavastram, bare-chested, sacred thread, vibhuti "
          "lines on the forehead, seen from behind or at a distance")
DEVOTEES = ("Andhra village devotees: men in white dhotis and shirts, women in cotton sarees with jasmine in their "
            "hair, seen from behind")
SAGE = ("an ancient sage of the epic age seen from behind (a role, never a portrait): long matted grey hair tied in "
        "a knot, saffron cloth, rudraksha beads, a wooden staff")
EPIG = ("a 1940s Indian epigraphist seen from behind: white shirt and dhoti, a cloth cap, a notebook, a soft brush "
        "and a roll of paper for an estampage")
EPIC = ("figures of the epic age (roles, faces turned away or in shadow): a young archer with long unbraided hair "
        "and a bow, a hunter with a feather headdress and a bow")
WORKERS = ("16th-century South Indian stone masons and cartmen seen from behind: bare-chested, white dhotis, cloth "
           "turbans, chisels, a bullock cart")

HOT = "hot dry Rayalaseema air, a little haze"
STILL = "still air, calm"
DUSK = "warm still evening air, a few birds far away"
INDOOR = "still air inside, dust in the light"
MONSOON = "grey monsoon clouds over the hills, wet rocks"

GOLDEN = "low golden-hour sun, long shadows"
DAY = "clear hard daylight"
LAMP = "warm flickering oil-lamp light, deep shadows"
DAWN = "soft blue dawn light, mist in the valley"
SHADE = "soft green shade, dappled sunlight"

G_DOC = "warm earth tones, gentle contrast, natural documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_ARCH = "slightly faded 1940s colour film look, warm and grainy"
G_EPIC = "painterly epic realism, deep blue and gold, cinematic haze"

AVOID = ("English text, readable signs, North Indian or Mughal domes, Thai or Chinese temples, modern phones, "
         "plastic, cartoon style, skulls, gore")

PRE = {
    "temple": dict(P=NOBODY, S=TEMPLE, W=HOT, L=GOLDEN, G=G_DOC),
    "nandi": dict(P=NOBODY, S=NANDI, W=STILL, L=DAWN, G=G_MYST),
    "tank": dict(P=NOBODY, S=TANK, W=STILL, L=DAY, G=G_DOC),
    "cave": dict(P=NOBODY, S=CAVE, W=HOT, L=GOLDEN, G=G_MYST),
    "sanc": dict(P=PRIEST, S=SANCTUM, W=INDOOR, L=LAMP, G=G_MYST),
    "hills": dict(P=NOBODY, S=HILLS, W=HOT, L=GOLDEN, G=G_DOC),
    "myth": dict(P=SAGE, S=MYTH, W=STILL, L=DAWN, G=G_EPIC),
    "orchard": dict(P=NOBODY, S=ORCHARD, W=STILL, L=SHADE, G=G_ARCH),
    "desk": dict(P=EPIG, S=DESK, W=INDOOR, L=LAMP, G=G_ARCH),
    "frieze": dict(P=NOBODY, S=FRIEZE, W=STILL, L=GOLDEN, G=G_DOC),
    "rock": dict(P=NOBODY, S=ROCKART, W=HOT, L=GOLDEN, G=G_DOC),
    "office": dict(P=NOBODY, S=OFFICE, W=INDOOR, L=DAY, G=G_ARCH),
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


def B(te, ro, ch, shots=None, scene=None, reveal=False, search="Yaganti temple", tag=None,
      callout="", sub=""):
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
ASI_CPM = "https://asi.nic.in/pdf/CPM_List.pdf"
LS53 = "https://archive.org/details/eparlib.nic.in.55629"
LS91 = "https://archive.org/details/eparlib.nic.in.12977"
RS08 = "https://archive.org/details/rsdebate.nic.in.105322"
RS06 = "https://archive.org/details/rsdebate.nic.in.51568"
SII27 = "https://archive.org/details/south-indian-inscriptions-vol-27"
DHARMA = "https://dharmalekha.info/south-indian-inscriptions/27"
ARIE = "https://archive.org/details/annual-report-on-indian-epigraphy-1939-1944"
JISOA = "https://archive.org/details/dli.ministry.15542"
MII = "https://archive.org/details/dli.calcutta.06868"
KMAN = "https://archive.org/details/in.ernet.dli.2015.279408"
NANDYAL = "https://nandyal.ap.gov.in/temple-tourism/"
ALAYA = "https://archive.org/details/alayalu-devalayalu-madhunapantula-satyanarayana-mallampalli-sarabhayya"
AJ25 = "https://archive.org/details/andhra-jyothi-main-november-6-2025"
SAK19 = "https://www.sakshi.com/news/andhra-pradesh/yaganti-uma-maheswara-temple-kurnool-1219072"
DC18 = ("https://www.deccanchronicle.com/nation/in-other-news/140218/"
        "at-yaganti-temple-in-kurnool-district-crows-fear-to-caw.html")
DC21A = ("https://www.deccanchronicle.com/nation/in-other-news/260121/"
         "blasting-damages-centuries-old-yaganti-temple.html")
DC21B = ("https://www.deccanchronicle.com/nation/in-other-news/290121/"
         "mining-blasts-did-not-damage-yaganti-temple-says-report.html")
TH16 = "https://www.thehindu.com/news/cities/Vijayawada/pilgrim-rush-peaks-in-major-temples/article8319171.ece"

YAG, BANAG, NANDYAL_LL = [78.1394, 15.3508], [78.225, 15.3206], [78.4807, 15.4736]
KURNOOL, LEPAKSHI, HYD = [78.0425, 15.8309], [77.6097, 13.8032], [78.4741, 17.3606]

T_TEMPLE = "Yaganti temple"
T_NANDI = "Yaganti Nandi"
T_TANK = "Yaganti pushkarini"
T_CAVE = "Yaganti cave"
T_GOP = "Yaganti gopuram"
T_HILLS = "Erramala hills"
T_LEP = "Lepakshi Veerabhadra temple"

# ================================================================ 0 HOOK
B("నంద్యాల జిల్లా, యాగంటి... ఈ రాతి నంది పెరుగుతోందని భక్తుల నమ్మకం.",
  "Nandhyaala jillaa, Yaaganti... ee raathi Nandhi peruguthondhani bhakthula nammakam.", 0, [
    S("nandi", "a huge seated stone Nandi bull filling an open pillared mandapa, pillars pressed close to its sides",
      "the bull seems too big for its own mandapa, its back almost touching the pillars",
      "dark polished stone, a carved bell garland on the neck, oil stains, a marigold garland on the hump",
      "slow low push towards the bull's face, 35 mm lens, bull on the left third", label="GROWING NANDI?",
      label_te="పెరిగే నంది?", hero=True, frm="still", v=(
          "dawn light slides across the dark stone back of a huge seated Nandi between close pillars.",
          "a thin line of dust drifts down through the light beside the bull's horns.",
          "the camera settles near the bull's calm face; a lamp flame flickers at its feet.",
          "slow push in, steady, low angle", "drifting dust, flickering flame, the stone does not move",
          "soft temple bell far away, morning birds"))], tag="grow_belief", search=T_NANDI)
B("ఒకప్పుడు దీని చుట్టూ ప్రదక్షిణ చేసేవాళ్ళని చెప్తారు. ఇప్పుడు స్తంభానికి నందికి మధ్య దారే లేదు.",
  "Okappudu dheeni chuttoo pradhakshina chesevaallani chepthaaru. Ippudu sthambhaaniki Nandhiki madhya dhaare ledhu.", 0, [
    S("nandi", "a narrow gap between a granite pillar and the flank of a huge stone Nandi",
      "the gap is too narrow for a person to walk through",
      "worn pillar base, the bull's carved flank, a few flower petals on the floor", "close-up, 50 mm lens"),
    P(T_NANDI)], tag="pillar", search=T_NANDI)
B("రెండు వేల పందొమ్మిదిలో ఒక తెలుగు పేపర్ ఇలా రాసింది. ఒక లెక్క కూడా ఇచ్చింది.",
  "Rendu vela pandhommidhilo oka Telugu paper ilaa raasindhi. Oka lekka kuudaa ichindhi.", 0,
  scene=DOC("రోజురోజుకు పెరిగే యాగంటి బసవయ్య", SAK19, "ONE INCH IN 20 YEARS?",
            ["తొంభై ఏళ్ల క్రితం ఈ నంది చుట్టూ ప్రదక్షిణలు చేసే వీలు ఉండేదనీ, ఇప్పుడు నంది పెరగడంతో మంటపం "
             "స్తంభాలకూ నందికీ మధ్య ఉన్న స్థలం పూర్తిగా తగ్గిపోవడం గమనించవచ్చు.",
             "పురావస్తుశాఖ అంచనా ప్రకారం ఈ నంది ప్రతి 20 సంవత్సరాలకు అంగుళం మేర పెరుగుతోంది."],
            "పురావస్తుశాఖ అంచనా ప్రకారం ఈ నంది ప్రతి 20 సంవత్సరాలకు అంగుళం మేర పెరుగుతోంది.",
            style="news", outlet="Sakshi", date="27 Aug 2019"),
  tag=["asi_claim", "pillar"], search=T_NANDI)
B("పురావస్తు శాఖ అంచనా ప్రకారం, ఇరవై ఏళ్ళకి ఒక అంగుళం పెరుగుతోందట.",
  "Puraavasthu shaakha anchanaa prakaaram, iravai ellaki oka angulam peruguthondhata.", 0, [
    S("nandi", "a worn cloth measuring tape laid along the stone back of a huge Nandi bull",
      "someone has tried to measure the bull", "the tape's faded numbers, dust, the bull's carved hump",
      "macro close-up, 85 mm lens", label="1 INCH / 20 YEARS")], tag="asi_claim", search=T_NANDI)
B("అంతేకాదు, కలియుగం చివర్లో ఈ బసవయ్య లేచి రంకె వేస్తాడని కాలజ్ఞానం చెప్తుందంటారు.",
  "Anthekaadhu, Kaliyugam chivarlo ee Basavayya lechi ranke vesthaadani Kaalagnaanam chepthundhantaaru.", 0, [
    S("nandi", "the huge stone Nandi under a dark stormy sky, lightning far behind the temple tower",
      "an eerie end-of-the-age mood around the motionless stone bull",
      "rain-dark stone, a lamp blown sideways, storm clouds", "wide low-angle shot, 24 mm lens", motion="zoom_out")],
  tag="kali", search=T_NANDI)
B("రాయి పెరగడం ఏంటి? ఆ పురావస్తు రిపోర్టు నిజంగా ఉందా?",
  "Raayi peragadam enti? Aa puraavasthu reportu nijangaa undhaa?", 0, [
    P(T_NANDI), P(T_TEMPLE, "pan_left")], tag="asi_claim", search=T_TEMPLE)
B("అదే వెతకడానికి బయలుదేరాం. ఏ ఎస్ ఐ లిస్టులు, పార్లమెంట్ రికార్డులు, పాత శాసనాలు తిరగేశాం.",
  "Adhe vethakadaaniki bayaludheraam. A S I listulu, Parliament recordulu, paatha shaasanaalu thiragesaam.", 0, [
    S("office", "stacks of old printed parliamentary debate volumes and archaeology reports on a wooden desk",
      "a search through old records", "cloth-bound volumes, page markers, a magnifying glass, red tape",
      "medium shot, 50 mm lens")], tag="search", search=T_TEMPLE)
B("ఆ వెతుకులాటలో దొరికింది మాత్రం... నందికంటే పెద్ద కథ.",
  "Aa vethukulaatalo dhorikindhi maathram... Nandhikante peddha katha.", 0, [
    P(T_GOP, "zoom_out")], search=T_GOP)
B("ఈ గుడి దగ్గర ఒక రాతి పలక ఉంది. దాని మీద తొమ్మిది వందల ఏళ్ళ నాటి కన్నడ అక్షరాలు.",
  "Ee gudi dhaggara oka raathi palaka undhi. Dhaani meedha thommidhi vandhala ella naati Kannada aksharaalu.", 0, [
    S("orchard", "an old broken stone slab with rows of carved Kannada letters, standing in an orchard",
      "the first glimpse of the 900-year-old record", "worn letters, lichen, fallen mango leaves",
      "close-up, 50 mm lens", label="1111 AD", cue="పలక")], tag="inscr", search=T_TEMPLE)
B("చుట్టూ కొండ బండల మీద, ఎర్రటి రంగుతో గీసిన పాత బొమ్మలు కూడా ఉన్నాయి.",
  "Chuttoo konda bandala meedha, errati rangutho geesina paatha bommalu kuudaa unnaayi.", 0, [
    S("rock", "faded red ochre stick figures painted under a quartzite rock overhang",
      "old paintings on the rock above the valley", "red pigment, cracked rock varnish, lichen",
      "medium close-up, 35 mm lens")], tag="rock_tease", search=T_HILLS)
B("ఇంకో విషయం. నైంటీన్ ఫిఫ్టీ త్రీలో, ఈ గుడి పేరు లోక్‌సభలో ఓటింగ్‌కి వచ్చింది.",
  "Inko vishayam. Nineteen fifty threelo, ee gudi peru Lok Sabhalo votingki vachindhi.", 0, [
    S("office", "an old printed parliamentary debates volume open on a desk under a ceiling fan",
      "a page listing temples, 1953", "yellowed pages, a pencil tick in the margin, a brass paperweight",
      "top-down shot, 35 mm lens", label="LOK SABHA 1953", label_te="లోక్‌సభ")], tag="y1953", search=T_TEMPLE)
B("ఇది ఊహించి చెప్పే కథ కాదు. ప్రతి మాటకి ఆధారం స్క్రీన్ మీదే చూపిస్తా.",
  "Idhi oohinchi cheppe katha kaadhu. Prathi maataki aadhaaram screen meedhe choopisthaa.", 0, [
    P(T_TEMPLE, "pan_right")], search=T_TEMPLE)
B("యాగంటి ఎక్కడుందంటే... బనగానపల్లెకి దగ్గర్లో, ఎర్రమల కొండల మధ్యలో.",
  "Yaaganti ekkadundhante... Banaganapalleki dhaggarlo, Erramala kondala madhyalo.", 0,
  scene=MAP([(HYD, "HYDERABAD", 0.3), (KURNOOL, "KURNOOL", 1.0), (NANDYAL_LL, "NANDYAL", 1.7),
             (BANAG, "BANAGANAPALLE", 2.4), (YAG, "YAGANTI", 3.1)], [[77.7, 15.0], [78.9, 17.6]]),
  tag="place", search=T_HILLS)
B("నంది పెరుగుతుందా లేదా? ఆధారాలతో జవాబు, ఈ వీడియో చివర్లో చెప్తా.",
  "Nandhi peruguthundhaa ledhaa? Aadhaaraalatho javaabu, ee video chivarlo cheppthaa.", 0, [
    P(T_NANDI, "pan_right")], search=T_NANDI)

# ================================================================ 1 ERRAMALA
B("ముందు ఈ చోటు చూద్దాం. ఎర్రమల కొండల్లో, రాతి గోడల మధ్య ఒక పచ్చని లోయ.",
  "Mundhu ee chotu chooddhaam. Erramala kondallo, raathi godala madhya oka pachani loya.", 1, [
    F("andhra pradesh hills", T_HILLS), P(T_HILLS, "pan_left")], tag="place", search=T_HILLS)
B("ఆ లోయ చివర, ఎత్తైన గాలిగోపురంతో యాగంటి ఉమామహేశ్వర స్వామి గుడి.",
  "Aa loya chivara, etthaina gaaligopuramtho Yaaganti Umaamaheshwara Swaami gudi.", 1, [
    P(T_GOP), S("temple", "a tall stepped granite gopuram rising in front of red cliffs at golden hour",
               "the first full view of the temple in its valley", "pigeons on the tower ledges, a stone path",
               "wide shot, 24 mm lens", motion="zoom_out", cue="గుడి")], tag="place", search=T_GOP)
B("ఇక్కడ దేవుడు మామూలు లింగం రూపంలో కనిపించడు.",
  "Ikkada dhevudu maamoolu lingam roopamlo kanipinchadu.", 1, [
    S("sanc", "a dim sanctum doorway with lamps, an image of a seated divine couple glimpsed inside",
      "a first look into the sanctum", "brass lamps, carved door frame, flower garlands",
      "medium shot through the doorway, 50 mm lens", P=NOBODY)], tag="deity", search=T_TEMPLE)
B("శివుడు, పార్వతి కలిసి ఉన్న విగ్రహ రూపంలోనే పూజలు అందుకుంటారు.",
  "Shivudu, Paarvathi kalisi unna vigraha roopamlone poojalu andhukuntaaru.", 1, [
    S("sanc", "a single black stone image of Shiva and Parvati seated side by side, garlanded, lamps before it",
      "the morning aarti before the divine couple", "brass lamps, jasmine garlands, vibhuti, a bell",
      "medium close-up, 50 mm lens", label="UMA MAHESWARA", label_te="శివ పార్వతులు")], tag="deity",
  search=T_TEMPLE)
B("ఆర్కియాలజిస్టులు ఈ రూపాన్ని అర్ధనారీశ్వర రూపం అని రాశారు. శివుడు, శక్తి ఒకటే అనే భావన.",
  "Archaeologistulu ee roopaanni Ardhanaareeshwara roopam ani raasaaru. Shivudu, Shakthi okate ane bhaavana.", 1, [
    S("sanc", "an old carved stone panel of a divine figure, half male and half female, in a temple niche",
      "the idea of Shiva and Shakti as one", "lamp light, worn granite, a flower at the base",
      "close-up, 85 mm lens", P=NOBODY)], tag="deity", search=T_TEMPLE)
B("గుడి వెనక కొండల్లో, సహజంగా ఏర్పడిన సున్నపురాతి గుహలు ఉన్నాయి.",
  "Gudi venaka kondallo, sahajangaa erpadina sunnapuraathi guhalu unnaayi.", 1, [
    S("cave", "dark natural cave mouths high in a red rock cliff behind a temple", "the caves above the temple",
      "a steep stone stairway, a small white-washed shrine front, scrub on the ledges",
      "wide telephoto shot, 85 mm lens"), P(T_CAVE)], tag="caves", search=T_CAVE)
B("అగస్త్య గుహ, వెంకటేశ్వర గుహ, వీరబ్రహ్మం గుహ... ఇవీ వాటి పేర్లు.",
  "Agasthya guha, Venkateshwara guha, Veerabrahmam guha... ivee vaati perlu.", 1,
  scene=CHECK("యాగంటి గుహలు", [("అగస్త్య గుహ", True, 0.4), ("వెంకటేశ్వర గుహ", True, 1.4),
                               ("వీరబ్రహ్మం గుహ", True, 2.6)]), tag="caves", search=T_CAVE)
B("ఈ గుహలు కూడా గుడి ప్రాంగణంలో భాగమే అని ఆర్కియాలజిస్టులు రాశారు.",
  "Ee guhalu kuudaa gudi praanganamlo bhaagame ani archaeologistulu raasaaru.", 1, [
    P(T_CAVE), S("cave", "a narrow steep stone stairway cut into a red cliff",
      "a devotee climbing towards the cave", "worn steps, an iron hand rail, scrub", "low-angle shot, 24 mm lens",
      P=DEVOTEES, cue="ప్రాంగణంలో")], tag="caves", search=T_CAVE)
B("ఇక్కడ ఇంకో స్పెషల్ ఉంది. కొండ లోపలి నుంచి ఊట నీళ్ళు వస్తాయి.",
  "Ikkada inko special undhi. Konda lopali nunchi oota neellu vasthaayi.", 1, [
    S("tank", "clear spring water pouring from a small carved stone Nandi head into a temple tank",
      "the spring flowing all day into the tank", "sunlit droplets, green water, moss on the old stone",
      "close-up, 85 mm lens", label="SPRING", label_te="ఊట నీరు", frm="still", v=(
          "a thin stream of clear water pours from the mouth of a small stone Nandi head into a green tank.",
          "ripples spread across the still water; sunlight glints on the falling stream.",
          "the camera eases closer to the carved stone face; droplets sparkle.",
          "slow push in, steady", "falling water, spreading ripples, the stone stays still",
          "running water, birds"))], tag="tank", search=T_TANK)
B("ఆ నీళ్ళు ఒక చిన్న రాతి నంది నోట్లో నుంచి, కోనేరులోకి పడతాయి.",
  "Aa neellu oka chinna raathi Nandhi notlo nunchi, koneruloki padathaayi.", 1, [
    P(T_TANK), F("water stream rocks india", T_TANK, "pan_right")], tag="tank", search=T_TANK)
B("ఏ ఎండాకాలంలో అయినా, ఆ కోనేట్లో నీళ్ళు ఒకే మట్టంలో ఉంటాయని భక్తులు చెప్తారు.",
  "E endaakaalamlo ainaa, aa konetlo neellu oke mattamlo untaayani bhakthulu chepthaaru.", 1, [
    S("tank", "the square stone tank brimming with green water under a harsh summer sun",
      "full water in the dry season", "dry hills beyond, shimmering heat, the colonnade's shadow",
      "wide shot, 24 mm lens", P=DEVOTEES)], tag="level", search=T_TANK)
B("ఈ ఊట కొత్తది కాదు. పద్దెనిమిది వందల ఎనభై ఆరు నాటి కర్నూలు మాన్యువల్‌లోనే ఉంది.",
  "Ee oota kotthadhi kaadhu. Paddhenimidhi vandhala enabhai aaru naati Kurnool Manual lone undhi.", 1,
  scene=DOC("A Manual of the Kurnool District in the Presidency of Madras (1886)", KMAN, "YAGANTI SPRING",
            ["Yaganti spring, which supplies water to several gardens and orchards belonging to the Nabob of "
             "Banganapalle,",
             "where a permanent spring rushes from the hills irrigating a fine garden of mango, cocoanut, and "
             "other fruit trees."],
            "Yaganti spring, which supplies water to several gardens and orchards belonging to the Nabob of "
            "Banganapalle,"), tag=["spring", "banag"], search=T_TANK)
B("అప్పుడు ఈ ప్రాంతం బనగానపల్లె నవాబు జాగీరు. ఆయన తోటలకి ఇవే నీళ్ళు.",
  "Appudu ee praantham Banaganapalle Navaabu jaageeru. Aayana thotalaki ive neellu.", 1, [
    F("mango orchard india", T_HILLS), P(T_HILLS, "pan_right")], tag="banag", search=T_HILLS)
B("మామిడి, కొబ్బరి తోటల్ని తడిపే ఊటగా, బ్రిటిష్ రికార్డు దీన్ని రాసింది.",
  "Maamidi, kobbari thotalni thadipe ootagaa, British recordu dheenni raasindhi.", 1, [
    S("hills", "a green mango and coconut garden watered by a stone channel at the foot of red hills",
      "spring water running through the garden channels", "a narrow stone channel, coconut palms, fallen leaves",
      "wide shot, 35 mm lens", motion="pan_left")], tag="spring", search=T_HILLS)
B("బనగానపల్లె జాగీరులో చెప్పుకోదగ్గ పండుగల్లో, యాగంటి జాతర ఒకటని కూడా అదే మాన్యువల్ రాసింది.",
  "Banaganapalle jaageerulo cheppukodhagga pandugallo, Yaaganti jaathara okatani kuudaa adhe Manual raasindhi.", 1, [
    S("temple", "an 1880s village festival at the foot of red hills: bullock carts, stalls, a temple tower",
      "the old Yaganti festival", "carts, cloth awnings, dust, palm trees", "wide shot, 28 mm lens",
      P=DEVOTEES)], tag="festival", search=T_TEMPLE)
B("మహాశివరాత్రికి ఇక్కడ పెద్ద జాతర. నంది కోలా ఉత్సవం, రథోత్సవం కూడా జరుగుతాయి.",
  "Mahaa Shivaraathriki ikkada peddha jaathara. Nandhi kolaa uthsavam, rathothsavam kuudaa jaruguthaayi.", 1, [
    P(T_TEMPLE), S("temple", "a crowded temple courtyard on Shivaratri night",
      "devotees with lamps around a decorated wooden chariot", "oil lamps, flowers, a drum, the lit gopuram",
      "wide shot, 24 mm lens", P=DEVOTEES, cue="రథోత్సవం")], tag="festival", search=T_TEMPLE)
B("ఇక ఆ నంది. గుడి ముందు మండపంలో, భారీ రాతి బసవయ్య కూర్చుని ఉంటాడు.",
  "Ika aa Nandhi. Gudi mundhu mandapamlo, bhaaree raathi Basavayya koorchuni untaadu.", 1, [
    P(T_NANDI), S("nandi", "the huge seated stone Nandi seen from the side, pillars close around it",
                  "the bull's full length inside the mandapa", "the carved bell garland, a small lamp",
                  "wide eye-level shot, 28 mm lens", motion="zoom_out", cue="బసవయ్య")], tag="nandi", search=T_NANDI)
B("జిల్లా గవర్నమెంట్ సైట్ కూడా, ఇక్కడ అందరినీ ఆకట్టుకునేది ఈ భారీ నందే అని రాసింది.",
  "Jillaa Government site kuudaa, ikkada andharinee aakattukunedhi ee bhaaree Nandhe ani raasindhi.", 1,
  scene=DOC("Nandyal District, Govt. of Andhra Pradesh: Temple Tourism", NANDYAL, "YAGANTI",
            ["The presiding deity is Uma Maheswara Swamy popularly known as Yaganti Swamy.",
             "This deity is in the form of Statue and its tower posses beautiful sculptures.",
             "The most striking scenic at this temple is huge Nandi of size of 15x10x8."],
            "The most striking scenic at this temple is huge Nandi of size of 15x10x8."),
  tag=["nandi", "deity", "proof_gov"], search=T_NANDI)
B("సరే, ఇంతకీ దేవుడు ఇక్కడికి ఎలా వచ్చాడు? భక్తులు చెప్పే కథలు మూడు.",
  "Sare, inthakee dhevudu ikkadiki elaa vachaadu? Bhakthulu cheppe kathalu moodu.", 1, [
    S("myth", "a cave mouth in red rock at dawn with mist in the valley below", "the start of the old story",
      "a still spring pool, a huge banyan, birds", "wide shot, 24 mm lens", P=NOBODY)], search=T_CAVE)

# ================================================================ 2 THREE STORIES
B("మొదటి కథ ప్రకారం, అగస్త్య మహాముని ఇక్కడ వెంకటేశ్వర స్వామి గుడి కట్టాలనుకున్నాడు.",
  "Modhati katha prakaaram, Agasthya Mahaamuni ikkada Venkateshwara Swaami gudi kattaalanukunnaadu.", 2, [
    S("myth", "an ancient sage standing before a cave in red hills, looking down at the valley",
      "the sage chooses the place for a temple", "a wooden staff, rudraksha beads, a spring pool below",
      "wide shot from behind the sage, 28 mm lens", label="AGASTYA", label_te="అగస్త్య ముని")],
  tag="agastya", search=T_CAVE)
B("విగ్రహం రెడీ అయ్యింది. కానీ ప్రతిష్ఠకి ముందే, కాలి బొటనవేలి గోరు విరిగింది.",
  "Vigraham ready ayyindhi. Kaani prathishtaki mundhe, kaali botanaveli goru virigindhi.", 2, [
    S("cave", "the stone foot of a standing Vishnu idol with a broken toenail, close-up",
      "the small crack that stopped everything", "chipped stone, dust, a dim cave light", "macro shot, 100 mm lens",
      P=NOBODY)], tag="agastya", search=T_CAVE)
B("పక్కా ప్లాన్... ఒక్క గోరు దగ్గర ఆగిపోయింది.",
  "Pakkaa plan... okka goru dhaggara aagipoyindhi.", 2, [
    S("myth", "the sage sitting alone at the cave mouth at dusk, head bowed", "the sage's disappointment",
      "the unused idol in shadow behind him, a small fire", "wide shot, 35 mm lens", motion="zoom_out")],
  tag="agastya", search=T_CAVE)
B("బాధపడ్డ ముని, శివుడి కోసం ఘోర తపస్సు చేశాడని కథనం.",
  "Baadhapadda muni, Shivudi kosam ghora thapassu chesaadani kathanam.", 2, [
    F("diya lamp", T_CAVE), S("myth", "the sage in deep meditation in a cave, a single lamp before him",
                              "long tapas in the cave", "rock walls, a lamp, smoke curling",
                              "medium shot from behind, 35 mm lens", cue="తపస్సు")], tag="agastya", search=T_CAVE)
B("శివుడు ప్రత్యక్షమై, ఈ చోటు కైలాసం లాంటిది, నాకే సరిపోతుంది అన్నాడట.",
  "Shivudu prathyakshamai, ee chotu Kailaasam laantidhi, naake saripothundhi annaadata.", 2, [
    S("myth", "a blaze of soft golden light filling the cave mouth before the kneeling sage",
      "the god appears in light", "light rays through mist, the sage's raised hands",
      "wide shot, 24 mm lens", label="KAILASA", label_te="కైలాసం")], tag="agastya", search=T_CAVE)
B("అలా ఉమామహేశ్వరులు ఒకే రాతిలో ఇక్కడ వెలిశారని భక్తుల నమ్మకం.",
  "Alaa Umaamaheshwarulu oke raathilo ikkada velisaarani bhakthula nammakam.", 2,
  scene=CHECK("కథ ప్రకారం", [("వెంకటేశ్వర విగ్రహం, విరిగింది", False, 0.4), ("ముని తపస్సు", True, 1.4),
                              ("ఒకే రాతిలో ఉమామహేశ్వరులు", True, 2.4)]), tag="agastya", search=T_TEMPLE)
B("ఆ విరిగిన వెంకటేశ్వర విగ్రహం, ఇప్పటికీ కొండ మీద గుహలోనే ఉందంటారు.",
  "Aa virigina Venkateshwara vigraham, ippatikee konda meedha guhalone undhantaaru.", 2, [
    P(T_CAVE), S("cave", "a stone image of Vishnu standing in a small cave shrine, lit by one lamp",
                 "the old idol in its cave", "oil lamp, a cloth drape, rough rock walls",
                 "medium shot, 50 mm lens", P=NOBODY, cue="గుహలోనే")], tag="agastya", search=T_CAVE)
B("యాగంటిలో కాకులు ఎందుకు కనిపించవు? దానికీ ఒక కథ ఉంది.",
  "Yaagantilo kaakulu endhuku kanipinchavu? Dhaanikee oka katha undhi.", 2, [
    F("crows", T_HILLS), P(T_HILLS, "pan_left")], tag="crows", search=T_HILLS)
B("అగస్త్యుడు తపస్సులో ఉండగా, కాకుల గుంపు వచ్చి గోల గోల చేసిందట.",
  "Agasthyudu thapassulo undagaa, kaakula gumpu vachi gola gola chesindhata.", 2, [
    S("myth", "a flock of black crows wheeling over red cliffs above a cave at dusk",
      "the crows disturb the sage's meditation", "dark wings against an orange sky, the cave mouth below",
      "wide shot, 24 mm lens", P=NOBODY, label="CROWS", label_te="కాకులు", v=(
          "a flock of black crows circles in the dusk sky above red cliffs and a cave.",
          "the birds wheel slowly together, wings beating, against an orange sky.",
          "the flock drifts across the frame; the cliff stays still below.",
          "static wide shot, slight tilt up", "flapping wings, circling birds", "loud cawing, wind"))],
  tag="crows", search=T_HILLS)
B("కొన్ని కథల్లో, కాకాసురుడు అనే కాకుల రాజు వేల కాకుల్ని పంపాడు.",
  "Konni kathallo, Kaakaasurudu ane kaakula raaju vela kaakulni pampaadu.", 2, [
    S("myth", "a huge dark crow perched on a dead tree on a cliff, hundreds of crows behind it",
      "the king of crows and his army", "black feathers, a red evening sky, twisted branches",
      "low-angle shot, 35 mm lens", P=NOBODY)], tag="crows", search=T_HILLS)
B("ఆ అరుపులకి, ఏళ్ళ తపస్సు మధ్యలోనే చెదిరిపోయిందట.",
  "Aa arupulaki, ella thapassu madhyalone chedhiripoyindhata.", 2, [
    S("myth", "the meditating sage's lamp blown out by wing-beats, feathers drifting in the cave mouth",
      "the meditation broken", "black feathers, smoke from the dead lamp, rock walls", "medium shot, 35 mm lens",
      P=NOBODY)], tag="crows", search=T_CAVE)
B("కోపంతో ముని శపించాడు. ఈ చోట కాకులు తిరగకూడదు అని.",
  "Kopamtho muni shapinchaadu. Ee chota kaakulu thiragakoodadhu ani.", 2, [
    S("myth", "the sage standing with one raised hand at the cave mouth, crows scattering away",
      "the curse", "the staff, wind in his hair, birds flying off", "medium shot from behind, 35 mm lens",
      motion="zoom_out")], tag="crows", search=T_CAVE)
B("అందుకే యాగంటిలో కాకులు కనిపించవని, ఇప్పటికీ స్థానికులు గట్టిగా చెప్తారు.",
  "Andhuke Yaagantilo kaakulu kanipinchavani, ippatikee sthaanikulu gattigaa chepthaaru.", 2,
  scene=DOC("At Yaganti temple in Kurnool district, crows fear to caw", DC18, "NO CROWS?",
            ["Kurnool: The otherwise-ubiquitous crows are conspicuous by their absence at the Sri Uma Maheswara "
             "Temple at Yaganti in Kurnool district.",
             "Legend has it that a sage cursed the species after being disturbed while in deep meditation."],
            "Legend has it that a sage cursed the species after being disturbed while in deep meditation.",
            style="news", outlet="Deccan Chronicle", date="14 Feb 2018"), tag="crows", search=T_TEMPLE)
B("కాకి శనిదేవుడి వాహనం కదా. అందుకే ఇక్కడ శని ప్రభావం ఉండదని ఇంకో నమ్మకం.",
  "Kaaki Shanidhevudi vaahanam kadhaa. Andhuke ikkada Shani prabhaavam undadhani inko nammakam.", 2, [
    S("temple", "an empty temple courtyard at noon, no birds on the gopuram ledges",
      "a strangely quiet courtyard", "clear sky, sun-bleached stone, a single bell", "wide shot, 24 mm lens")],
  tag="crows", search=T_TEMPLE)
B("మరి నిజంగానే అక్కడ కాకులు లేవా? దీని మీద ఎవరైనా లెక్కపెట్టారా?",
  "Mari nijangaane akkada kaakulu levaa? Dheeni meedha evarainaa lekkapettaaraa?", 2, [
    P(T_GOP, "zoom_out")], tag="crows", search=T_GOP)
B("మూడో కథ, ఈ ఊరి పేరు గురించి. చిట్టెప్ప అనే శివభక్తుడి కథ.",
  "Moodo katha, ee oori peru gurinchi. Chitteppa ane Shivabhakthudi katha.", 2, [
    S("myth", "a village devotee of old times in a white dhoti walking alone into a forest valley",
      "the devotee searching for his god", "a cloth bag, bare feet, tall trees", "wide shot from behind, 28 mm lens",
      P="a poor Andhra village devotee of old times in a white dhoti, seen from behind")], tag="chitteppa",
  search=T_HILLS)
B("అతనికి శివుడు పులి రూపంలో కనిపించాడట.",
  "Athaniki Shivudu puli roopamlo kanipinchaadata.", 2, [
    S("myth", "a tiger standing calmly on a rock in a misty forest, glowing softly",
      "the god appears as a tiger", "mist, ferns, golden light on the tiger's coat", "medium shot, 85 mm lens",
      P=NOBODY, label="TIGER", label_te="పులి")], tag="chitteppa", search=T_HILLS)
B("భయపడకుండా, నే కంటి, నే కంటి అంటూ ఆనందంతో డాన్స్ చేశాడు.",
  "Bhayapadakundaa, ne kanti, ne kanti antoo aanandhamtho dance chesaadu.", 2, [
    S("myth", "the devotee dancing with raised arms in a forest clearing, seen from behind",
      "pure joy at seeing his god", "flying dust, the tiger far in the mist", "wide shot, 24 mm lens",
      P="a poor Andhra village devotee of old times in a white dhoti, seen from behind")], tag="chitteppa",
  search=T_HILLS)
B("నే కంటి అంటే, నేను చూశాను. ఆ మాటే యాగంటిగా మారిందని చెబుతారు.",
  "Ne kanti ante, nenu choosaanu. Aa maate Yaagantigaa maarindhani chebuthaaru.", 2, [
    F("village andhra pradesh", T_HILLS), P(T_TEMPLE, "pan_left")], tag="chitteppa", search=T_TEMPLE)
B("ఇంకో విషయం. కాలజ్ఞానం రాసిన పోతులూరి వీరబ్రహ్మం గారు కూడా ఇక్కడ ఉన్నారంటారు.",
  "Inko vishayam. Kaalagnaanam raasina Pothuluri Veerabrahmam gaaru kuudaa ikkada unnaarantaaru.", 2, [
    S("cave", "a very low narrow cave entrance in the rock, a palm-leaf manuscript bundle on a stone ledge",
      "the cave linked to the prophecies", "palm-leaf pages tied with string, a lamp, rough rock",
      "low-angle medium shot, 35 mm lens", P=NOBODY, label="KALAGNANAM", label_te="కాలజ్ఞానం")],
  tag="brahmam", search=T_CAVE)
B("ఒక చిన్న గుహలో కూర్చుని, కాలజ్ఞానంలో కొంత భాగం రాశారని భక్తుల నమ్మకం.",
  "Oka chinna guhalo koorchuni, Kaalagnaanamlo kontha bhaagam raasaarani bhakthula nammakam.", 2, [
    P(T_CAVE)], tag="brahmam", search=T_CAVE)
B("అందులోనే, యాగంటి బసవయ్య అంతకంతకూ పెరిగేను అనే మాట ఉందని చెప్తారు.",
  "Andhulone, Yaaganti Basavayya anthakanthakoo perigenu ane maata undhani chepthaaru.", 2,
  scene=DOC("Blasting damages centuries’ old Yaganti temple", DC21A, "THE PROPHECY",
            ["It is said the latest incident finds mention in Sidda Yogi Pothuluri Veerabrahmam forecast that "
             "Basavanna at Yaganti will grow and scream at the end of Kaliyuga."],
            "It is said the latest incident finds mention in Sidda Yogi Pothuluri Veerabrahmam forecast that "
            "Basavanna at Yaganti will grow and scream at the end of Kaliyuga.",
            style="news", outlet="Deccan Chronicle", date="27 Jan 2021"), tag="kali", search=T_NANDI)
B("కలియుగం చివర్లో, ఆ బసవయ్య ప్రాణంతో లేచి రంకెలు వేస్తాడట.",
  "Kaliyugam chivarlo, aa Basavayya praanamtho lechi rankelu vesthaadata.", 2, [
    S("nandi", "the stone Nandi in a storm at night, lightning reflected on wet stone",
      "the end-of-the-age image of the prophecy", "rain streaks, wet pillars, a lamp blown out",
      "low-angle wide shot, 24 mm lens", motion="zoom_out")], tag="kali", search=T_NANDI)
B("ఇవన్నీ నమ్మకాలు. ఇప్పుడు రాళ్ళు ఏం చెప్తున్నాయో చూద్దాం.",
  "Ivannee nammakaalu. Ippudu raallu em chepthunnaayo chooddhaam.", 2,
  scene=CHECK("ఏది కథ, ఏది రికార్డు?", [("అగస్త్యుడి తపస్సు, కథ", False, 0.4), ("కాకుల శాపం, నమ్మకం", False, 1.3),
                                       ("రాతి శాసనాలు, రికార్డు", True, 2.3)]), tag="agastya", search=T_TEMPLE)

# ================================================================ 3 THE STONES SPEAK
B("చాలా సైట్లు, ఈ గుడిని హరిహర బుక్కరాయలు కట్టారని రాస్తాయి.",
  "Chaalaa saitlu, ee gudini Harihara Bukkaraayalu kattaarani raasthaayi.", 3, [
    P(T_GOP), S("temple", "the granite gopuram's carved lower storeys in hard sunlight", "the Vijayanagara tower",
                "carved gods, lions, pilasters, weathered stone", "medium shot, 50 mm lens", cue="హరిహర")],
  tag="vijay", search=T_GOP)
B("అంటే విజయనగర రాజులు. కానీ రికార్డులు చూస్తే, సీన్ రివర్స్ అయ్యింది.",
  "Ante Vijayanagara raajulu. Kaani recordulu chooste, scene reverse ayyindhi.", 3, [
    P(T_GOP, "pan_right")], tag="vijay", search=T_GOP)
B("నైంటీన్ ఫార్టీ వన్, ఫార్టీ టూ సీజన్లో, ఏ ఎస్ ఐ ఎపిగ్రఫీ టీమ్ యాగంటికి వచ్చింది.",
  "Nineteen forty one, forty two seasonlo, A S I epigraphy team Yaaganti ki vachindhi.", 3, [
    S("desk", "an epigraphist pressing wet paper onto a carved stone slab with a soft brush",
      "taking an estampage of an inscription, 1941", "wet paper, ink, the slab's carved letters, a notebook",
      "medium shot from behind, 35 mm lens", label="ASI 1941")], tag="arie", search=T_TEMPLE)
B("అప్పుడు ఈ ఊరు బనగానపల్లె స్టేట్‌లో ఉండేది. ఒక తోటలో ఒక పాత రాతి పలక కనిపించింది.",
  "Appudu ee ooru Banaganapalle State lo undedhi. Oka thotalo oka paatha raathi palaka kanipinchindhi.", 3, [
    S("orchard", "a broken carved stone slab standing in a mango orchard, light falling on its face",
      "the slab in the orchard", "lichen, worn letters, grass", "wide shot, 35 mm lens", motion="pan_right")],
  tag=["arie", "banag"], search=T_TEMPLE)
B("ఆ తోట పేరు శాసనంగుంటి తోట అని రికార్డులో ఉంది.",
  "Aa thota peru Shaasanamgunti thota ani recordulo undhi.", 3, [
    F("mango orchard india", T_HILLS)], tag="inscr", search=T_HILLS)
B("ఆ పలక మీద అక్షరాలు... తెలుగు కాదు, కన్నడ.",
  "Aa palaka meedha aksharaalu... Telugu kaadhu, Kannada.", 3, [
    S("orchard", "carved Old Kannada letters on a weathered stone slab", "the letters up close",
      "deep-cut curved letters, lichen, a crack across the slab", "macro shot, 100 mm lens",
      label="KANNADA", label_te="కన్నడ లిపి", hero=True, frm="still", v=(
          "late afternoon light slides slowly across rows of carved letters on a weathered stone slab.",
          "the deep-cut letters fill with shadow one after another as the light moves.",
          "the camera settles on one cracked line; a leaf shadow trembles on the stone.",
          "very slow lateral move, steady", "moving light and leaf shadow only, the stone does not change",
          "soft wind in leaves, a distant cowbell"))], tag="inscr", search=T_TEMPLE)
B("ఏ ఎస్ ఐ ప్రచురించిన సౌత్ ఇండియన్ ఇన్‌స్క్రిప్షన్స్ పుస్తకంలో, ఇది నంబర్ ట్వంటీ.",
  "A S I prachurinchina South Indian Inscriptions pusthakamlo, idhi number twenty.", 3,
  scene=DOC("South Indian Inscriptions, Vol. XXVII, No. 20 (A.R. No. 21 of 1941-42), ASI", DHARMA, "YAGANTI, 1111-12 A.D.",
            ["Slab set up in the orchard called Śāsanaṁgunṭi-tōṭa.",
             "This broken record seems to register a gift of land to god Indrēśvara by Kētamalla-nāyaka, bearing "
             "several epithets.",
             "It corresponds to 1111-12 A.D."],
            "It corresponds to 1111-12 A.D."), tag="inscr", search=T_TEMPLE, callout="1111-12 AD",
  sub="SII XXVII, No. 20")
B("దాని తేదీ... క్రీస్తు శకం వెయ్యి నూట పదకొండు. అంటే తొమ్మిది వందల ఏళ్ళ పైనే.",
  "Dhaani thedhee... Kreesthu shakam veyyi noota padhakondu. Ante thommidhi vandhala ella paine.", 3, [
    S("orchard", "the old slab alone in the orchard at sunset, long shadow on the grass",
      "nine centuries standing in one place", "warm sun, lichen, mango trees", "wide low shot, 24 mm lens",
      motion="zoom_out", label="900+ YEARS")], reveal=True, tag="inscr", search=T_TEMPLE)
B("అప్పుడు ఇక్కడ పాలించింది పశ్చిమ చాళుక్య రాజు త్రిభువనమల్ల, అంటే ఆరో విక్రమాదిత్యుడు.",
  "Appudu ikkada paalinchindhi Paschima Chaalukya raaju Tribhuvanamalla, ante aaro Vikramaadhithyudu.", 3, [
    S("myth", "a royal Chalukya-era court scene seen from far: a throne under a canopy, courtiers in silk",
      "the age of the Western Chalukyas", "brass lamps, silk dhotis, a carved stone hall",
      "wide shot, 28 mm lens", P="12th-century South Indian courtiers in silk dhotis and turbans, seen from far, "
      "faces not visible")], tag="inscr", search=T_TEMPLE)
B("ఆయన కింద పనిచేసిన కేతమల్ల నాయకుడు, ఇంద్రేశ్వర దేవుడికి భూమి దానం చేశాడు.",
  "Aayana kinda panichesina Kethamalla Naayakudu, Indhreshwara dhevudiki bhoomi dhaanam chesaadu.", 3, [
    S("orchard", "a 12th-century chieftain's men setting up a carved stone slab at the edge of a field",
      "the land grant being marked in stone", "ropes, a fresh slab, a green field, a small shrine",
      "wide shot, 35 mm lens", P="12th-century Deccan villagers in dhotis and turbans, seen from behind")],
  tag="inscr", search=T_TEMPLE)
B("ఆ ఇంద్రేశ్వర గుడే, ఈనాటి యాగంటీశ్వర గుడి కావచ్చని ఎపిగ్రఫీ రిపోర్ట్ రాసింది.",
  "Aa Indhreshwara gude, eenaati Yaaganteeshwara gudi kaavachani epigraphy report raasindhi.", 3, [
    P(T_TEMPLE), S("desk", "a 1940s printed annual epigraphy report open beside a paper estampage",
                   "the report's verdict", "printed columns, a pencil, an ink bottle", "top-down shot, 35 mm lens",
                   P=NOBODY, cue="ఎపిగ్రఫీ")], tag="indra", search=T_TEMPLE)
B("ఉత్సవాలకి జనం గుంపులుగా వచ్చే పుణ్యక్షేత్రం అని కూడా అందులో ఉంది.",
  "Uthsavaalaki janam gumpulugaa vache punyakshethram ani kuudaa andhulo undhi.", 3, [
    P(T_TEMPLE, "pan_left")], tag="indra", search=T_TEMPLE)
B("అంటే విజయనగర రాజుల కంటే చాలా ముందే, ఇక్కడ దేవుడికి పూజ జరుగుతోంది.",
  "Ante Vijayanagara raajula kante chaalaa mundhe, ikkada dhevudiki pooja jaruguthondhi.", 3, [
    S("temple", "a small old stone shrine at the foot of red cliffs in the 12th century, before any tall tower",
      "the place as it may have looked long before the gopuram", "a spring, a few trees, a lamp",
      "wide shot, 35 mm lens", P=PRIEST)], tag="indra", search=T_TEMPLE)
B("గుడిని ఒక్క రాజే కట్టాడు అనే లెక్క, ఇక్కడే తప్పింది.",
  "Gudini okka raaje kattaadu ane lekka, ikkade thappindhi.", 3, [P(T_GOP, "zoom_out")], tag="indra",
  search=T_GOP)
B("మరి విజయనగర రాజుల పాత్ర ఏంటి? దానికీ రాళ్ళలోనే జవాబు ఉంది.",
  "Mari Vijayanagara raajula paathra enti? Dhaanikee raallalone javaabu undhi.", 3, [
    S("temple", "the temple's tall gopuram seen through a stone doorway at golden hour",
      "the question of who built the tower", "carved door jambs, the tower framed inside",
      "medium shot, 35 mm lens")], tag="vijay", search=T_GOP)
B("నైంటీన్ ఫిఫ్టీలో, టి ఎన్ రామచంద్రన్ అనే ఆర్కియాలజిస్ట్ ఈ గుడి గురించి రాశారు.",
  "Nineteen fiftylo, T N Raamachandran ane archaeologist ee gudi gurinchi raasaaru.", 3, [
    S("office", "a 1950 art journal open on a desk with photographs of temple sculpture",
      "a scholar's article about the temple", "black-and-white plates, a fountain pen, a lamp",
      "top-down shot, 35 mm lens")], tag="jisoa", search=T_TEMPLE)
B("గుడిలో పద్నాలుగు, పదిహేను శతాబ్దాల తెలుగు శాసనాలు ఉన్నాయని ఆయన రాశారు.",
  "Gudilo padhnaalugu, padhihenu shathaabdhaala Telugu shaasanaalu unnaayani aayana raasaaru.", 3,
  scene=DOC("T. N. Ramachandran, 'The Kiratarjuniyam or Arjuna's Penance in Indian Art', Journal of the Indian "
            "Society of Oriental Art XVIII (1950-51)", JISOA, "YAGANTI",
            ["The local temple dedicated to Siva as Ardhanarisvara has an interesting stone-built tank with a "
             "mandapa all round.",
             "There are in the temple Telugu inscriptions of the 14th and 15th centuries A.D., while its main "
             "Gopura is in the characteristic Vijayanagara style of the 15th century A.D."],
            "There are in the temple Telugu inscriptions of the 14th and 15th centuries A.D., while its main "
            "Gopura is in the characteristic Vijayanagara style of the 15th century A.D."),
  tag=["vijay", "jisoa"], search=T_GOP)
B("ఇక పెద్ద గాలిగోపురం? అది పక్కా విజయనగర స్టైల్, పదిహేనో శతాబ్దం.",
  "Ika peddha gaaligopuram? Adhi pakkaa Vijayanagara style, padhiheno shathaabdham.", 3, [
    P(T_GOP), P(T_TEMPLE, "pan_right")], tag="vijay", search=T_GOP)
B("అంటే పాత పూజా స్థలం మీద, విజయనగర కాలంలో పెద్ద గుడి లేచింది.",
  "Ante paatha poojaa sthalam meedha, Vijayanagara kaalamlo peddha gudi lechindhi.", 3, [
    S("temple", "the temple complex seen from the hill above: old small shrines inside a big walled court",
      "layers of building from different ages", "the gopuram, mandapas, the tank, the cliffs",
      "high-angle wide shot, 24 mm lens", motion="zoom_out")], tag="vijay", search=T_TEMPLE)
B("అదే ఎపిగ్రఫీ లిస్టులో, ఇంకో విరిగిన శాసనం ఉంది. ఇది చాలా ఇంట్రెస్టింగ్.",
  "Adhe epigraphy listulo, inko virigina shaasanam undhi. Idhi chaalaa interesting.", 3, [
    S("orchard", "fragments of a broken inscribed slab lying together on temple flagstones",
      "the broken record in the temple yard", "carved letters on three pieces, moss, sunlight",
      "top-down shot, 35 mm lens")], tag="masons", search=T_TEMPLE)
B("గుడి కట్టడంలో పనిచేసిన మేస్త్రీలు, బండ్ల వాళ్ళకి భూములు ఇచ్చారని అది చెప్తుంది.",
  "Gudi kattadamlo panichesina mesthreelu, bandla vaallaki bhoomulu ichaarani adhi chepthundhi.", 3, [
    S("temple", "masons dressing granite blocks while a bullock cart brings more stone to a temple site",
      "the builders at work", "chisels, stone dust, a wooden scaffold, a half-built tower",
      "wide shot, 28 mm lens", P=WORKERS, label="MASONS & CARTMEN", label_te="మేస్త్రీలు, బండివాళ్ళు")],
  tag="masons", search=T_TEMPLE)
B("అక్షరాల స్టైల్‌ని బట్టి, అది పదహారో శతాబ్దం నాటిదని అంచనా.",
  "Aksharaala style ni batti, adhi padhahaaro shathaabdham naatidhani anchanaa.", 3,
  scene=DOC("Annual Report on Indian Epigraphy 1941-42, Appendix B (Yaganti, Banganapalle State)", ARIE,
            "THE BUILDERS' RECORD",
            ["Refers to gifts of land made to certain artisans such as masons, cartmen, etc., who served in the "
             "construction of the temple.", "In characters of the 16th century A.D."],
            "Refers to gifts of land made to certain artisans such as masons, cartmen, etc., who served in the "
            "construction of the temple."), tag="masons", search=T_TEMPLE)
B("ఒక్కసారి ఊహించండి. రాళ్ళు మోసిన బండివాళ్ళ కోసం కూడా ఒక శాసనం.",
  "Okkasaari oohinchandi. Raallu mosina bandivaalla kosam kuudaa oka shaasanam.", 3, [
    S("temple", "a bullock cart loaded with a carved granite block on a dusty track below red hills",
      "the forgotten workers of the temple", "two white bullocks, a wooden wheel, dust",
      "low-angle wide shot, 24 mm lens", P=WORKERS), F("bullock cart india", T_TEMPLE)], tag="masons", search=T_TEMPLE)
B("యాగంటి కోనేరు చుట్టూ ఉన్న రాతి మండపంలో, మహాభారతంలోని ఒక సీన్ చెక్కి ఉంది.",
  "Yaaganti koneru chuttoo unna raathi mandapamlo, Mahaabhaarathamloni oka scene chekki undhi.", 3, [
    P(T_TANK), S("frieze", "a long weathered relief frieze of small carved figures inside a tank colonnade",
                 "the carved story along the wall", "hunters, dogs, a boar, worn granite",
                 "slow side-on medium shot, 35 mm lens", motion="pan_left", cue="మహాభారతంలోని")],
  tag="frieze", search=T_TANK)
B("అడవిలో తపస్సు చేస్తున్న అర్జునుడు. వేటగాడి రూపంలో శివుడు.",
  "Adavilo thapassu chesthunna Arjunudu. Vetagaadi roopamlo Shivudu.", 3, [
    S("myth", "an archer with long unbraided hair and a hunter with a feather headdress facing each other in a "
      "forest", "the meeting of Arjuna and Shiva as the hunter", "bows, a dead tree, misty light",
      "wide shot, 28 mm lens", P=EPIC, label="KIRATARJUNIYA", label_te="కిరాతార్జునీయం")], tag="frieze",
  search=T_TANK)
B("ఒకే అడవి పంది కోసం, ఇద్దరూ బాణాలు ఎక్కుపెట్టారు.",
  "Oke adavi pandhi kosam, iddharoo baanaalu ekkupettaaru.", 3, [
    S("myth", "two archers in a forest with bows drawn towards a charging wild boar between them",
      "the moment before both arrows fly", "taut bowstrings, dust, ferns", "low wide shot, 24 mm lens",
      P=EPIC, v=("two archers stand in a misty forest with bows drawn; a wild boar is between them.",
                 "the bowstrings tremble; wind moves their hair and cloth; leaves drift down.",
                 "the camera slowly pushes in between them; mist curls along the ground.",
                 "slow push in at ground level", "moving cloth, hair, drifting leaves and mist",
                 "wind, a low growl, creaking bows"))], tag="frieze", search=T_TANK)
B("గొడవ కుస్తీ దాకా వెళ్ళింది. చివర్లో శివుడు పాశుపతాస్త్రం ఇచ్చి ఆశీర్వదించాడు.",
  "Godava kusthee dhaakaa vellindhi. Chivarlo Shivudu Paashupathaasthram ichi aasheervadhinchaadu.", 3, [
    S("frieze", "a carved relief panel of a seated divine couple on a bull blessing a kneeling archer",
      "the end of the carved story", "worn granite, fine carving, sunlight raking across",
      "close-up, 85 mm lens")], tag="frieze", search=T_TANK)
B("ఈ చెక్కడాలు, లేపాక్షిలోని అర్జునుడి తపస్సు శిల్పాల లాగే ఉన్నాయని ఆయన పోల్చారు.",
  "Ee chekkadaalu, Lepaakshiloni Arjunudi thapassu shilpaala laage unnaayani aayana polchaaru.", 3, [
    P(T_LEP), S("frieze", "two carved relief panels side by side, the same hunting scene in a similar style",
                "the comparison of two temples' carvings", "worn granite, matching figures",
                "medium shot, 50 mm lens", cue="లేపాక్షిలోని")], tag="frieze", search=T_LEP)
B("లేపాక్షి ఇక్కడి నుంచి నూట పదహారు మైళ్ళు. రెండూ పదహారో శతాబ్దం కావచ్చని అంచనా.",
  "Lepaakshi ikkadi nunchi noota padhahaaru mailu. Rendoo padhahaaro shathaabdham kaavachani anchanaa.", 3,
  scene=MAP([(YAG, "YAGANTI", 0.3), (LEPAKSHI, "LEPAKSHI", 1.6)], [[77.2, 13.5], [78.6, 15.6]],
            routes=[(YAG, LEPAKSHI, 1.0)]), tag="frieze", search=T_LEP)
B("సో, ఈ గుడి ఒక్క రాజు కట్టింది కాదు. వందల ఏళ్ళ పొరలు.",
  "So, ee gudi okka raaju kattindhi kaadhu. Vandhala ella poralu.", 3, [
    P(T_TEMPLE, "zoom_out")], tag="vijay", search=T_TEMPLE)
B("ఇది ఇక్కడితో ఆగలేదు. ఈ కొండల్లో, గుడి కంటే పాత గుర్తులు ఉండొచ్చు.",
  "Idhi ikkaditho aagaledhu. Ee kondallo, gudi kante paatha gurthulu undochu.", 3, [
    F("india rock cave", T_HILLS)], tag="rock", search=T_HILLS)
B("రెండు వేల మూడులో, కర్నూలు జిల్లాలో ఆర్కియాలజిస్టుల టీమ్ ఒకటి సర్వే మొదలుపెట్టింది.",
  "Rendu vela moodulo, Karnoolu jillaalo archaeologistula team okati survey modhalupettindhi.", 3, [
    S("rock", "an archaeology survey team walking a valley slope among quartzite boulders",
      "the survey of 2003", "measuring poles, notebooks, hats, scrub", "wide shot, 24 mm lens",
      P="a small team of archaeologists in field clothes and sun hats, seen from behind, far away")],
  tag="rock", search=T_HILLS)
B("యాగంటి లోయలోనే, ఎనిమిది రాక్ ఆర్ట్ సైట్లు దొరికాయి.",
  "Yaaganti loyalone, enimidhi rock art saitlu dhorikaayi.", 3, [
    S("rock", "a red ochre painting of animals and stick figures on a boulder high above a temple valley",
      "one of the painted rocks above the temple", "red pigment, white marks, black lines, rock varnish",
      "medium shot, 35 mm lens", label="8 ROCK ART SITES", frm="still", v=(
          "afternoon light slowly shifts across faded red paintings under a rock overhang.",
          "the shadow of the overhang creeps along the painted figures; a dry leaf drifts past.",
          "the camera eases back to show the boulder and the valley far below.",
          "very slow pull back", "moving light and shadow, a drifting leaf only", "dry wind, insects"))],
  reveal=True, tag="rock", search=T_HILLS)
B("బండల మీద ఎరుపు, తెలుపు, నలుపు రంగుల్లో బొమ్మలు.",
  "Bandala meedha erupu, thelupu, nalupu rangullo bommalu.", 3, [
    S("rock", "close-up of painted figures in red, white and black on pale quartzite", "the three colours",
      "flaking pigment, mineral crust", "macro shot, 100 mm lens", cue="ఎరుపు")], tag="rock", search=T_HILLS)
B("ఆ రిపోర్ట్, మాన్ ఇన్ ఇండియా అనే జర్నల్‌లో వచ్చింది.",
  "Aa report, Man in India ane journal lo vachindhi.", 3,
  scene=DOC("Boivin, Blinkhorn, Hampson, Korisettar & Petraglia, Man in India 91 (2), 2011", MII,
            "THE YAGANTI VALLEY",
            ["All but one of eight sites are located on quartzite boulders relatively high up on the valley's "
             "eastern limestone slopes overlooking the Yaganti Hindu temple to the west.",
             "Most paintings are in red, but some are also in white and black."],
            "Most paintings are in red, but some are also in white and black."), tag="rock", search=T_HILLS)
B("తెల్ల బొమ్మలు కొన్ని, ఈ రోజుకీ యాత్రికులు వేసేవే అని వాళ్ళే రాశారు.",
  "Thella bommalu konni, ee rojukee yaathrikulu vesevee ani vaalle raasaaru.", 3, [
    S("rock", "fresh white lime symbols painted on a boulder beside a dirt road", "today's pilgrim marks",
      "V-shaped white marks, a footpath, scrub", "medium shot, 35 mm lens")], tag="rock", search=T_HILLS)
B("కానీ కొన్ని ఎర్రటి బొమ్మలు చాలా పాతవి కావచ్చు. వాటి వయసు ఇంకా తేలలేదు.",
  "Kaani konni errati bommalu chaalaa paathavi kaavachu. Vaati vayasu inkaa thelaledhu.", 3, [
    P(T_HILLS, "pan_left")], tag="rock", search=T_HILLS)
B("ఆ టీమ్ ఇంకో విషయం గమనించింది. మద్దిలేటి నరసింహస్వామి గుడి నుంచి యాత్రికులు, ఈ లోయల గుండా నడిచి వస్తారు.",
  "Aa team inko vishayam gamaninchindhi. Maddhileti Narasimhaswaami gudi nunchi yaathrikulu, ee loyala gundaa nadichi vasthaaru.", 3, [
    S("rock", "pilgrims walking a dirt track through a valley of quartzite boulders towards a temple",
      "the old pilgrim path", "white marks on boulders, scrub, a distant tower", "wide shot, 24 mm lens",
      P=DEVOTEES, motion="pan_right")], tag="rock", search=T_HILLS)
B("ఈ గుడిలో శైవ, వైష్ణవ బొమ్మలు రెండూ కనిపిస్తాయని కూడా వాళ్ళు రాశారు.",
  "Ee gudilo Shaiva, Vaishnava bommalu rendoo kanipisthaayani kuudaa vaallu raasaaru.", 3, [
    P(T_TEMPLE, "zoom_in")], tag="rock", search=T_TEMPLE)
B("గుహలు, ఊట ఉన్న ఈ చోటు, గుడి కంటే ముందే పవిత్రమై ఉండొచ్చని వాళ్ళ అంచనా.",
  "Guhalu, oota unna ee chotu, gudi kante mundhe pavithramai undochani vaalla anchanaa.", 3, [
    S("hills", "the valley at dawn: cliffs with caves, a spring pool, no buildings yet", "the place before the temple",
      "mist, a few trees, birds", "wide shot, 24 mm lens", motion="zoom_out")], tag="rock", search=T_HILLS)

# ================================================================ 4 THE NANDI CASE
B("ఇంత చరిత్ర ఉన్న గుడిని, దేశం ఎప్పుడు గుర్తించింది?",
  "Intha charithra unna gudini, dhesham eppudu gurthinchindhi?", 4, [
    P(T_GOP)], tag="protected", search=T_GOP)
B("డిసెంబర్ మూడు, నైంటీన్ ఫిఫ్టీ త్రీ. లోక్‌సభలో ఒక బిల్లు మీద చర్చ జరుగుతోంది.",
  "December moodu, nineteen fifty three. Lok Sabhalo oka billu meedha charcha jaruguthondhi.", 4, [
    S("office", "a 1953 parliament debate record volume open at a page of amendments",
      "the day of the vote", "printed columns, a ribbon marker, a ceiling fan's shadow", "top-down shot, 35 mm lens",
      label="3 DEC 1953")], tag="y1953", search=T_TEMPLE)
B("జాతీయ ప్రాముఖ్యత ఉన్న కట్టడాల లిస్టులో, ఆంధ్రా కర్నూలు జిల్లా పేరుతో రెండు ఎంట్రీలు చేర్చారు.",
  "Jaatheeya praamukhyatha unna kattadaala listulo, Andhra Karnoolu jillaa perutho rendu entreelu cherchaaru.", 4,
  scene=DOC("Lok Sabha Debates, 3 December 1953 (Ancient and Historical Monuments ... Amendment Bill)", LS53,
            "DISTRICT KURNOOL",
            ["“ANDHRA STATE District Kurnool",
             "1. Umamahesvaraswami Temple .. Yaganti",
             "2. Old Cave Temple Yaganti"],
            "1. Umamahesvaraswami Temple .. Yaganti"), tag=["y1953", "protected"], search=T_TEMPLE)
B("ఒకటి ఉమామహేశ్వర స్వామి గుడి, రెండోది పాత గుహాలయం. సభ ఆమోదించింది.",
  "Okati Umaamaheshwara Swaami gudi, rendodhi paatha guhaalayam. Sabha aamodhinchindhi.", 4, [
    P(T_CAVE), P(T_TEMPLE, "pan_right")], tag="y1953", search=T_TEMPLE)
B("అప్పటి నుంచి ఇది ఏ ఎస్ ఐ కాపాడే, సెంట్రల్లీ ప్రొటెక్టెడ్ మాన్యుమెంట్.",
  "Appati nunchi idhi A S I kaapaade, centrally protected monument.", 4, [
    S("temple", "a blue protected-monument notice board on a post near an old temple wall, blank face",
      "the monument under national protection", "a stone wall, the gopuram behind, a path",
      "medium shot, 50 mm lens", label="NATIONAL MONUMENT", label_te="జాతీయ కట్టడం")], tag="protected",
  search=T_TEMPLE)
B("ఏ ఎస్ ఐ లేటెస్ట్ లిస్టులో కూడా, ఈ రెండూ యాగంటి, కర్నూలు పేరుతోనే ఉన్నాయి.",
  "A S I latest listulo kuudaa, ee rendoo Yaaganti, Karnoolu peruthone unnaayi.", 4,
  scene=DOC("Archaeological Survey of India: List of Centrally Protected Monuments", ASI_CPM, "ANDHRA PRADESH",
            ["105. Old Cave Temple Yaganti Kurnool", "106. Uma-Mahesvaraswami Temple Yaganti Kurnool"],
            "106. Uma-Mahesvaraswami Temple Yaganti Kurnool"), tag="protected", search=T_TEMPLE)
B("నైంటీన్ నైంటీ వన్ లోక్‌సభ జవాబు చూస్తే, ఆ రక్షణ మొదలైంది నైంటీన్ ఫిఫ్టీ ఫోర్‌లో.",
  "Nineteen ninety one Lok Sabha javaabu chooste, aa rakshana modhalaindhi nineteen fifty four lo.", 4, [
    P(T_CAVE, "pan_left")], tag="protected", search=T_TEMPLE)
B("రెండు వేల ఆరులో కేంద్రం చెప్పింది. ఆంధ్రాలో ఏ ఎస్ ఐ కాపాడే ముప్పై ఏడు కట్టడాల్లో ఇదొకటి.",
  "Rendu vela aarulo Kendhram cheppindhi. Aandhraalo A S I kaapaade muppai edu kattadaallo idhokati.", 4, [
    S("office", "a 2006 parliament written-answer page with a long typed table of monuments and rupee figures",
      "the official list", "typed columns, a rubber stamp, a pen", "top-down shot, 35 mm lens",
      label="37 MONUMENTS", label_te="37 కట్టడాలు")], tag="protected37", search=T_TEMPLE)
B("రెండు వేల ఎనిమిదిలో రాజ్యసభ జవాబులో, ఈ గుడికి కెమికల్ ప్రిజర్వేషన్ పని లిస్టులో ఉంది.",
  "Rendu vela enimidhilo Raajyasabha javaabulo, ee gudiki chemical preservation pani listulo undhi.", 4, [
    S("temple", "conservators cleaning a carved temple pillar with soft brushes and cotton swabs",
      "careful chemical cleaning of old stone", "brushes, small bottles, a ladder, dust sheets",
      "medium shot, 50 mm lens", P="Indian conservation workers in plain shirts and masks, seen from behind")],
  tag="chem", search=T_TEMPLE)
B("యాగంటి నంది పెరుగుతుందని, ఏ ఎస్ ఐ నిజంగా చెప్పిందా?",
  "Yaaganti Nandhi peruguthundhani, A S I nijangaa cheppindhaa?", 4, [
    P(T_NANDI, "zoom_in")], tag="asi_claim", search=T_NANDI)
B("రెండు వేల పందొమ్మిదిలో సాక్షి, ఇది పురావస్తు శాఖ అంచనా అని రాసింది.",
  "Rendu vela pandhommidhilo Saakshi, idhi puraavasthu shaakha anchanaa ani raasindhi.", 4, [
    S("office", "a folded Telugu newspaper on a table beside a cup of tea", "the 2019 report",
      "blurred unreadable print, a steel tumbler, morning light", "top-down shot, 50 mm lens")],
  tag="asi_claim", search=T_NANDI)
B("రెండు వేల ఇరవై ఐదు నవంబర్‌లో ఆంధ్రజ్యోతి, ఏ ఎస్ ఐ నిర్ధారించిందని రాసింది.",
  "Rendu vela iravai aidhu Novemberlo Aandhrajyothi, A S I nirdhaarinchindhani raasindhi.", 4, [
    S("office", "a second Telugu newspaper page with a photo of a stone bull, print blurred",
      "the 2025 report", "a pair of reading glasses, blurred columns", "top-down shot, 50 mm lens")],
  tag="asi_claim", search=T_NANDI)
B("కానీ ఏ రిపోర్ట్, ఏ సంవత్సరం, ఎవరు కొలిచారు అనేది మాత్రం ఎక్కడా లేదు.",
  "Kaani e report, e samvathsaram, evaru kolichaaru anedhi maathram ekkadaa ledhu.", 4, [
    P(T_NANDI, "pan_left")], tag="search", search=T_NANDI)
B("ఏ ఎస్ ఐ లిస్టులు, పార్లమెంట్ జవాబులు, శాసన పుస్తకాలు అన్నీ తెరిచాం. ఆ కొలత ఎక్కడా లేదు.",
  "A S I listulu, Parliament javaabulu, shaasana pusthakaalu annee therichaam. Aa kolatha ekkadaa ledhu.", 4,
  scene=CHECK("నంది కొలత దొరికిందా?", [("ఏ ఎస్ ఐ మాన్యుమెంట్ లిస్ట్", False, 0.6), ("పార్లమెంట్ జవాబులు", False, 1.8),
                                     ("ఎపిగ్రఫీ రిపోర్టులు", False, 3.0)]), tag="search", search=T_NANDI)
B("అంటే ఇరవై ఏళ్ళకి అంగుళం అనే లెక్కకి, ప్రచురించిన ఆధారం మాకు దొరకలేదు.",
  "Ante iravai ellaki angulam ane lekkaki, prachurinchina aadhaaram maaku dhorakaledhu.", 4, [
    S("nandi", "the stone Nandi alone in its mandapa in flat grey light, no lamps", "the plain fact",
      "bare stone, a swept floor, the pillars close by", "wide eye-level shot, 35 mm lens", motion="zoom_out",
      label="NO REPORT FOUND", label_te="రిపోర్ట్ దొరకలేదు")], reveal=True, tag="search", search=T_NANDI)
B("ఇంకా షాకింగ్ విషయం ఏంటో తెలుసా? రెండు వేల ఇరవై ఒకటిలో, ఇక్కడ ఒక రాతి దూలం పగిలింది.",
  "Inkaa shocking vishayam ento thelusaa? Rendu vela iravai okatilo, ikkada oka raathi dhoolam pagilindhi.", 4, [
    S("nandi", "a long stone beam over the Nandi mandapa with a fresh crack running across it",
      "the cracked beam above the bull", "a jagged crack, fine stone dust, temporary wooden props",
      "low-angle close-up, 35 mm lens", label="2021 CRACK", hero=True, frm="still", v=(
          "a long granite beam spans the mandapa above a stone bull; a dark crack runs across it.",
          "a few grains of stone dust fall slowly from the crack through a shaft of light.",
          "the camera tilts slowly down from the crack to the calm stone bull below.",
          "slow tilt down, steady", "falling dust in a light beam only, nothing breaks or moves",
          "a low hum, distant bell"))], tag="crack", search=T_NANDI)
B("ఆ దూలం సరిగ్గా బసవయ్య పైనే ఉందని, డెక్కన్ క్రానికల్ రిపోర్ట్ చేసింది.",
  "Aa dhoolam sarigaa Basavayya paine undhani, Deccan Chronicle report chesindhi.", 4,
  scene=DOC("Blasting damages centuries’ old Yaganti temple", DC21A, "THE BEAM OVER THE NANDI",
            ["KURNOOL: The centuries’ old stone beam of Yaganti Temple has developed cracks due to blasts being "
             "carried by those undertaking mining operations in the area.",
             "The statue of Nandi (Basavanna) is directly under the stone pillar, which has now got damaged."],
            "The statue of Nandi (Basavanna) is directly under the stone pillar, which has now got damaged.",
            style="news", outlet="Deccan Chronicle", date="27 Jan 2021"), tag="crack", search=T_NANDI)
B("ఆర్కియాలజీ ఆఫీసర్లు దూలానికి టెంపరరీ సపోర్టులు పెట్టారు. రిపేర్లు అయ్యేదాకా భక్తుల్ని రావద్దన్నారు.",
  "Archaeology officerlu dhoolaaniki temporary supportlu pettaaru. Repairlu ayyedhaakaa bhakthulni raavaddhannaaru.", 4, [
    S("nandi", "wooden props and steel jacks holding up a cracked stone beam over a mandapa, a rope barrier",
      "the temporary supports", "timber props, a rope, an empty floor", "medium low-angle shot, 35 mm lens")],
  tag="crack", search=T_NANDI)
B("చుట్టుపక్కల మైనింగ్ బ్లాస్టింగ్ వల్లే పగిలిందని, అప్పుడు ఆరోపణలు వచ్చాయి.",
  "Chuttupakkala mining blasting valle pagilindhani, appudu aaropanalu vachaayi.", 4, [
    F("stone quarry india", T_HILLS)], tag="crack", search=T_HILLS)
B("రెండు రోజుల్లోనే, లోకల్ ఆఫీసర్ల టీమ్ ఒక ప్రిలిమినరీ రిపోర్ట్ ఇచ్చింది.",
  "Rendu rojullone, local officerla team oka preliminary report ichindhi.", 4, [
    S("office", "a typed preliminary report with several signatures on a government desk", "the quick report",
      "carbon copy, rubber stamps, a pen", "top-down shot, 50 mm lens")], tag="crack", search=T_NANDI)
B("బ్లాస్టింగ్ కారణం కాదు అని తేల్చి చెప్పారు.",
  "Blasting kaaranam kaadhu ani thelchi cheppaaru.", 4,
  scene=DOC("Mining blasts did not damage Yaganti temple, says report", DC21B, "NOT THE BLASTS?",
            ["As there is no damage to the nearby constructions, it can be ‘concluded’ that the aforesaid incident "
             "could not have occurred due to the blasts.",
             "It further said the material used as a beam for the mandapam is a sedimentary rock, which can be "
             "subject to weathering and lead to cracks."],
            "As there is no damage to the nearby constructions, it can be ‘concluded’ that the aforesaid incident "
            "could not have occurred due to the blasts.",
            style="news", outlet="Deccan Chronicle", date="29 Jan 2021"), tag="crack", search=T_NANDI)
B("ఆ దూలం సెడిమెంటరీ రాయి. కాలంతో అరిగిపోయి పగుళ్ళు రావచ్చని రాశారు.",
  "Aa dhoolam sedimentary raayi. Kaalamtho arigipoyi pagullu raavachani raasaaru.", 4, [
    S("nandi", "a weathered layered stone beam end, flaking in thin layers", "stone wearing away with time",
      "thin flaking layers, fine cracks, dust", "macro shot, 100 mm lens", label="WEATHERING",
      label_te="రాయి అరుగుదల")], tag="crack", search=T_NANDI)
B("లేదా పునాది కుంగడం, చుట్టూ వైబ్రేషన్లు కూడా కారణం కావచ్చని చెప్పారు.",
  "Ledhaa punaadhi kungadam, chuttoo vibrations kuudaa kaaranam kaavachani cheppaaru.", 4, [
    S("temple", "the base of an old mandapa pillar where the paving has sunk slightly", "a settling foundation",
      "uneven flagstones, a hairline gap, dust", "low close-up, 35 mm lens")], tag="crack", search=T_TEMPLE)
B("కానీ ఆ టీమ్‌కి టెక్నికల్ అర్హత లేదని ఒక కన్జర్వేషన్ యాక్టివిస్ట్ వాదించారు. గొడవ తేలలేదు.",
  "Kaani aa team ki technical arhatha ledhani oka conservation activist vaadhinchaaru. Godava thelaledhu.", 4, [
    S("office", "two piles of papers on opposite sides of a desk, an open question", "the dispute",
      "a red file and a blue file, a pen between them", "top-down shot, 35 mm lens")], tag="crack",
  search=T_NANDI)
B("ఆ వార్తల్లో అధికారులు మాట్లాడింది రాయి అరగడం గురించి. పెరగడం గురించి కాదు.",
  "Aa vaarthallo adhikaarulu maatlaadindhi raayi aragadam gurinchi. Peragadam gurinchi kaadhu.", 4, [
    P(T_NANDI, "pan_right")], tag="crack", search=T_NANDI)
B("మరి స్తంభం తీసేశారన్న మాట? అది పాత భక్తులు చెప్పే జ్ఞాపకం.",
  "Mari sthambham theesesaaranna maata? Adhi paatha bhakthulu cheppe gnaapakam.", 4, [
    S("nandi", "an empty square socket in the stone floor of a mandapa next to the bull", "where a pillar once stood?",
      "worn stone, a flower, the bull's shadow", "top-down close-up, 50 mm lens")], tag="pillar", search=T_NANDI)
B("తొంభై ఏళ్ళ క్రితం ప్రదక్షిణ చేసేవాళ్ళం అనే మాట, కొలత కాదు. జ్ఞాపకం.",
  "Thombhai ella kritham pradhakshina chesevaallam ane maata, kolatha kaadhu. Gnaapakam.", 4,
  scene=CHECK("ఆధారం ఉందా?", [("ఇరవై ఏళ్ళకి అంగుళం", False, 0.4), ("స్తంభం తీసేశారు", False, 1.6),
                               ("దూలం పగుళ్ళు, న్యూస్ రిపోర్ట్", True, 2.8)]), tag="pillar", search=T_NANDI)

# ================================================================ 5 THE ANSWER
B("సో, యాగంటి నంది నిజంగా పెరుగుతుందా?",
  "So, Yaaganti Nandhi nijangaa peruguthundhaa?", 5, [P(T_NANDI)], tag="answer", search=T_NANDI)
B("ఒక్క మాటలో చెప్పాలంటే... దానికి ప్రూఫ్ ఇంకా ఎవరూ పబ్లిక్‌గా చూపించలేదు.",
  "Okka maatalo cheppaalante... dhaaniki proof inkaa evaroo publicgaa choopinchaledhu.", 5, [
    S("nandi", "the stone Nandi seen straight on, calm, in soft morning light", "the honest answer",
      "the bell garland, a fresh flower, quiet stone", "medium eye-level shot, 50 mm lens")], reveal=True,
  tag="answer", search=T_NANDI)
B("ఏ ఎస్ ఐ కొలత నిజంగా ఉంటే, ఆ రిపోర్ట్ నంబర్ బయటికి రావాలి.",
  "A S I kolatha nijangaa unte, aa report number bayatiki raavaali.", 5, [
    F("old documents archive", T_TEMPLE)], tag="answer", search=T_TEMPLE)
B("దీన్ని తేల్చడం చాలా సింపుల్. నంది కొలతలు ఈ రోజు రాసి, కొన్నేళ్ళ తర్వాత మళ్ళీ కొలవాలి.",
  "Dheenni thelchadam chaalaa simple. Nandhi kolathalu ee roju raasi, konnella tharvaatha mallee kolavaali.", 5, [
    S("nandi", "a steel measuring tape held against the side of a huge stone bull, a notebook beside it",
      "how to settle the question", "tape numbers blurred, a pencil, the stone flank", "close-up, 50 mm lens",
      P="a young Indian surveyor's hands only, plain shirt cuffs")], tag="answer", search=T_NANDI)
B("అప్పటిదాకా, పెరిగే బసవయ్య ఒక నమ్మకం. రికార్డు కాదు.",
  "Appatidhaakaa, perige Basavayya oka nammakam. Recordu kaadhu.", 5,
  scene=SPLIT(T_NANDI, "నమ్మకం", "Yaganti temple inscription", "రికార్డు"), tag="grow_belief", search=T_NANDI)
B("కానీ ఆ నమ్మకం వెనక ఉన్న యాగంటి మాత్రం, పక్కా రికార్డుల్లో ఉంది.",
  "Kaani aa nammakam venaka unna Yaaganti maathram, pakkaa recordullo undhi.", 5, [
    P(T_GOP), F("sunset hills india", T_HILLS, "pan_left")], tag="summary", search=T_GOP)
B("తొమ్మిది వందల ఏళ్ళ కన్నడ శాసనం. విజయనగర గోపురం. మహాభారతం చెక్కడాలు.",
  "Thommidhi vandhala ella Kannada shaasanam. Vijayanagara gopuram. Mahaabhaaratham chekkadaalu.", 5,
  scene=CHECK("యాగంటి రికార్డుల్లో", [("1111 కన్నడ శాసనం", True, 0.5), ("15వ శతాబ్దం గోపురం", True, 1.6),
                                    ("కిరాతార్జునీయ శిల్పాలు", True, 2.8)]), tag="summary", search=T_TEMPLE)
B("కొండల మీద ఎర్రటి బొమ్మలు, ఇంకా వయసు తేలనివి.",
  "Kondala meedha errati bommalu, inkaa vayasu thelanivi.", 5, [P(T_HILLS, "pan_right")], tag="rock",
  search=T_HILLS)
B("ఇంకో ప్రశ్న మాత్రం మిగిలే ఉంది. యాగంటిలో కాకులు నిజంగా కనిపించవా?",
  "Inko prashna maathram migile undhi. Yaagantilo kaakulu nijangaa kanipinchavaa?", 5, [
    F("india monsoon hills", T_HILLS)], tag="crows", search=T_HILLS)
B("దాన్ని ఎవరూ లెక్కపెట్టి సర్వే చేసినట్టు, మాకు ఏ రికార్డూ దొరకలేదు.",
  "Dhaanni evaroo lekkapetti survey chesinattu, maaku e recordoo dhorakaledhu.", 5, [
    S("hills", "an empty evening sky over the temple valley, a single distant bird far away over the hills",
      "the open question of the crows", "orange sky, the gopuram silhouette, the cliffs",
      "wide shot, 24 mm lens", motion="zoom_out")], tag="crows", search=T_HILLS)
B("మీరు యాగంటి వెళ్ళి ఉంటే, అక్కడ కాకుల్ని చూశారా? కామెంట్‌లో చెప్పండి.",
  "Meeru Yaaganti velli unte, akkada kaakulni choosaaraa? Comment lo cheppandi.", 5, [
    P(T_TEMPLE)], search=T_TEMPLE)
B("ఆ ఏ ఎస్ ఐ కొలత రిపోర్ట్ మీ దగ్గర ఉంటే, అది కూడా పంపండి. పిన్ కామెంట్‌లో కరెక్ట్ చేస్తాం.",
  "Aa A S I kolatha report mee dhaggara unte, adhi kuudaa pampandi. Pin comment lo correct chesthaam.", 5, [
    P(T_NANDI, "pan_left")], search=T_NANDI)
B("రాయి పెరుగుతుందో లేదో తెలీదు. కానీ దాని కథ మాత్రం తరతరాలుగా పెరుగుతూనే ఉంది.",
  "Raayi peruguthundho ledho theleedhu. Kaani dhaani katha maathram tharatharaalugaa peruguthoone undhi.", 5, [
    S("temple", "the tall stepped granite gopuram in front of red cliffs at dusk, a few lamps at the gate",
      "the temple at the end of the day", "the gopuram, cliffs, lamps, a quiet stone path",
      "wide shot, 24 mm lens", motion="zoom_out", hero=True, frm="still", v=(
          "the stone gopuram stands still against the evening sky in front of red cliffs.",
          "clouds drift slowly behind the tower; the lamps at the gate flicker.",
          "the camera pulls back very slowly; the tower and cliffs stay still.",
          "very slow pull back", "drifting clouds, flickering lamps, changing light only",
          "evening birds, a distant temple bell"))], tag="end", search=T_GOP)
B("నమ్మకాన్ని గౌరవిస్తూ, ఆధారాల్ని వెతికే ఇలాంటి అసలు కథల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Nammakaanni gauravisthoo, aadhaaraalni vethike ilaanti asalu kathala kosam... subscribe chesukondi.", 5, [
    P(T_TEMPLE, "zoom_out")], search=T_TEMPLE)


# ================================================================ PROOF TABLE
def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("Belief, not a measurement: devotees believe the stone Nandi (Basavanna) of Yaganti keeps growing; Telugu papers "
      "repeat it (Sakshi 2019: 'one inch every 20 years' by an archaeology-department estimate; Andhra Jyothi 2025: "
      "'confirmed by the ASI').", ["grow_belief"], "legend", [AJ25, SAK19, DC21A],
      "పురావస్తుశాఖ అంచనా ప్రకారం ఈ నంది ప్రతి 20 సంవత్సరాలకు అంగుళం మేర పెరుగుతోంది."),
    C("Belief/memory: people say pradakshina around the Nandi was possible about ninety years ago and that a pillar "
      "was removed as it grew; no measurement backs it.", ["pillar"], "legend", [SAK19, AJ25],
      "తొంభై ఏళ్ల క్రితం ఈ నంది చుట్టూ ప్రదక్షిణలు చేసే వీలు ఉండేదనీ, ఇప్పుడు నంది పెరగడంతో మంటపం స్తంభాలకూ "
      "నందికీ మధ్య ఉన్న స్థలం పూర్తిగా తగ్గిపోవడం గమనించవచ్చు."),
    C("Belief: Potuluri Veerabrahmam's Kalagnanam is said to foretell that the Yaganti Basavanna will grow and come "
      "alive and roar at the end of the Kali Yuga.", ["kali"], "legend", [AJ25, DC21A, SAK19],
      "It is said the latest incident finds mention in Sidda Yogi Pothuluri Veerabrahmam forecast that Basavanna "
      "at Yaganti will grow and scream at the end of Kaliyuga."),
    C("Sakshi (27 Aug 2019) wrote that the Nandi grows one inch every 20 years by an archaeology-department "
      "estimate; Andhra Jyothi (6 Nov 2025) wrote that the Archaeological Survey of India confirmed it.",
      ["asi_claim"], "fact", [SAK19, AJ25],
      "ప్రతి 20 సంవత్సరాలకు ఒక అంగుళం మేర విగ్రహం పెరుగుతోందని భారత పురావస్తు సర్వే సంస్థ కూడా నిర్ధారించింది."),
    C("Disputed: the 'ASI confirmed' growth figure comes with no report number, year or measurer, and none of the "
      "ASI / Parliament / epigraphy records opened for this video (ASI protected list, Lok Sabha 1953 and 1991, "
      "Rajya Sabha 2006 and 2008, South Indian Inscriptions XXVII, ARIE 1939-43) contains a measurement of the "
      "Nandi.", ["search", "answer"], "disputed", [ASI_CPM, LS53, RS08, SII27, SAK19, AJ25],
      "106. Uma-Mahesvaraswami Temple Yaganti Kurnool"),
    C("Yaganti is in Nandyal district (formerly Kurnool), in the Erramala hills near Banaganapalle (11 km by the "
      "district site; 8 miles west by Ramachandran; 14 km by Andhra Jyothi).", ["place"], "fact",
      [NANDYAL, JISOA, AJ25, KMAN],
      "Yaganti lies at a distance of 11 Kms. From Banganapally and 58 Kms from Nandyal situated admists natural "
      "scenery with caves and water falls around."),
    C("The presiding deity, Uma Maheswara (Shiva with Parvati, Ardhanarisvara), is worshipped as an image ('in the "
      "form of Statue'), not as a usual linga.", ["deity"], "fact", [NANDYAL, JISOA, AJ25, DC18],
      "The presiding deity is Uma Maheswara Swamy popularly known as Yaganti Swamy. This deity is in the form of "
      "Statue and its tower posses beautiful sculptures."),
    C("Natural limestone caves are part of the temple complex: the Agastya cave, the Venkateswara cave and the "
      "Veera Brahmam cave.", ["caves"], "fact", [MII, DC18, NANDYAL],
      "There are several cave temples adjacent to the main temple in Yaganti. The Agastya Cave is believed to be "
      "the place where Agastya performed penance to receive Lord Shiva's blessings."),
    C("Spring water from the hill flows through the mouth of a small stone Nandi into the temple's pushkarini, a "
      "stone-built tank with a mandapa all round.", ["tank"], "fact", [AJ25, JISOA, SAK19],
      "The local temple dedicated to Siva as Ardhanarisvara has an interesting stone-built tank with a mandapa all "
      "round."),
    C("Belief: devotees say the tank's water stays at the same level all year.", ["level"], "legend", [AJ25, SAK19],
      "ఏడాది పొడవునా.. మండే ఎండలో అయినా, ముంచెత్తే వర్షంలోనైనా ఈ కోనేరులో నీరు ఒకే మట్టంలో ఉండటం ప్రత్యేకత."),
    C("The Kurnool District Manual (1886) records the Yaganti spring watering gardens and orchards of the Nabob of "
      "Banganapalle, a permanent spring irrigating mango, coconut and fruit trees.", ["spring"], "fact",
      [KMAN, NANDYAL, MII],
      "Yaganti spring, which supplies water to several gardens and orchards belonging to the Nabob of "
      "Banganapalle,"),
    C("Yaganti lay in the Banganapalle jagir (1886 Manual) / Banganapalle State (epigraphy report of 1941-42).",
      ["banag"], "fact", [KMAN, ARIE, NANDYAL],
      "The earliest of these (No. 21) comes from Yaganti in the Banganapalle State"),
    C("Maha Sivaratri is Yaganti's big festival, with Nandikola Utsavam and Rathotsavam.", ["festival"], "fact",
      [TH16, NANDYAL, JISOA, KMAN],
      "The festivities would commence with Dhwajarohanam on Sunday, Kalyanotsavam on March 7, Nandikola Utsavam on "
      "March 8, Rathotsavam on March 9"),
    C("A huge stone Nandi sits in the mandapa in front of the temple; the district site calls it the most striking "
      "sight.", ["nandi", "proof_gov"], "fact", [NANDYAL, DC21A, AJ25],
      "The most striking scenic at this temple is huge Nandi of size of 15x10x8."),
    C("Legend (sthala purana): Agastya wanted a Venkateswara temple here, the idol's toenail broke, he did penance "
      "and Shiva appeared as Uma Maheswara in one stone; the damaged idol is said to be in the Venkateswara cave.",
      ["agastya"], "legend", [AJ25, DC18, SAK19, ALAYA],
      "It is said that Agastya wanted to build a temple for Lord Venkateswara at this site. However, the statue "
      "that was made for the temple could not be installed as the idol's toenail broke."),
    C("Legend: crows disturbed Agastya's penance (in some tellings sent by Kakasura) and he cursed them; locals say "
      "no crows come to Yaganti and, the crow being Shani's mount, that Shani has no power here. No count or "
      "survey of crows was found.", ["crows"], "legend", [AJ25, DC18, SAK19],
      "Legend has it that a sage cursed the species after being disturbed while in deep meditation."),
    C("Legend: Shiva appeared as a tiger to the devotee Chitteppa, who cried 'ne kanti' (I saw); the name Yaganti "
      "is said to come from it.", ["chitteppa"], "legend", [AJ25],
      "అప్పుడు చిట్టెప్ప ఆనందంతో 'పులి రూపంలో ఉన్న శివుని నే కంటి” (నేను చూశాను) అని అరుస్తూ నృత్యం చేశాడు."),
    C("Belief: Potuluri Veerabrahmam stayed in a cave at Yaganti and wrote part of the Kalagnanam there.",
      ["brahmam"], "legend", [DC18, AJ25, DC21A],
      "The Veera Brahman Cave is the believed to be the place where Potuluri Veera Brahmam, popularly known as "
      "India's Nostradamus, wrote some chapters of his book of prophecies – the Kalagnanam."),
    C("A broken Kannada inscription on a slab in the orchard called Sasanamgunti-tota at Yaganti, of the Western "
      "Chalukya king Tribhuvanamalla (Vikramaditya VI), year 36 = 1111-12 AD, records a gift of land to god "
      "Indresvara by Ketamalla-nayaka; it was copied in 1941-42 (A.R. No. 21 of 1941-42) and published as SII "
      "XXVII No. 20.", ["inscr", "arie"], "fact", [SII27, DHARMA, ARIE],
      "This broken record seems to register a gift of land to god Indrēśvara by Kētamalla-nāyaka, bearing several "
      "epithets. The grant was entrusted into the hands of Mādhavajiyya. The record is dated the Chāḷukya Vikrama "
      "year 36, Khara, the other details being lost. It corresponds to 1111-12 A.D."),
    C("The epigraphy report says Indresvara is probably the present Yagantisvara temple, a pilgrimage centre that "
      "draws large crowds at festivals: worship here is older than the Vijayanagara empire.", ["indra"], "fact",
      [ARIE, DHARMA],
      "grant of land to the temple of Indresvara which is probably the present Yagantisvara temple which, as an "
      "important pilgrimage centre in this State, attracts large crowds during some festivals."),
    C("The present temple is mostly of the Vijayanagara age (popularly credited to Harihara and Bukka): Telugu "
      "inscriptions of the 14th-15th centuries and a main gopura in 15th-century Vijayanagara style (T. N. "
      "Ramachandran, JISOA 1950-51); a record in 16th-century characters refers to gifts of land to the masons, "
      "cartmen and others who served in building the temple (ARIE 1941-42); the tank mandapa's frieze carves the "
      "Kiratarjuniya (Arjuna and Shiva as a hunter, the boar, the wrestling, the Pasupata gift), compared with "
      "Lepakshi, 116 miles away, and possibly 16th century.",
      ["vijay", "jisoa", "masons", "frieze", "summary"], "fact", [JISOA, ARIE, MII, DC21A, AJ25],
      "There are in the temple Telugu inscriptions of the 14th and 15th centuries A.D., while its main Gopura is in "
      "the characteristic Vijayanagara style of the 15th century A.D."),
    C("The hills around hold an ASI-protected 'Old Cave Temple' and, per the Kurnool District Archaeological "
      "Project (survey from 2003), eight painted rock-art sites in the Yaganti valley in red, white and black; some "
      "white symbols are still made by pilgrims, the red ones are undated; the spring and caves suggest the place "
      "was sacred before the temple.", ["rock", "rock_tease"], "fact", [MII, ASI_CPM],
      "All but one of eight sites are located on quartzite boulders relatively high up on the valley's eastern "
      "limestone slopes overlooking the Yaganti Hindu temple to the west. Most paintings are in red, but some are "
      "also in white and black."),
    C("On 3 December 1953 the Lok Sabha adopted an amendment adding 'Umamahesvaraswami Temple, Yaganti' and 'Old "
      "Cave Temple, Yaganti' (Andhra State, District Kurnool) to the monuments of national importance; both are on "
      "the ASI's list of centrally protected monuments (protected since 1954).", ["y1953", "protected"], "fact",
      [LS53, LS91, ASI_CPM, RS06],
      "1. Umamahesvaraswami Temple .. Yaganti 2. Old Cave Temple Yaganti"),
    C("In March 2006 the Ministry told the Rajya Sabha that the ASI maintains 37 centrally protected monuments/sites "
      "in (undivided) Andhra Pradesh, with expenditure at Sri Umamaheswara Swamy Temple, Yaganti, in its list.",
      ["protected37"], "fact", [RS06, ASI_CPM],
      "Archaeological Survey of india maintains 37 centrally protected monuments/sites in the State of Andhra "
      "Pradesh."),
    C("The ASI listed chemical preservation of the Sri Uma Maheswara Swamy temple, Yaganti, in its answer to the "
      "Rajya Sabha (6 May 2008).", ["chem"], "fact", [RS08, RS06, ASI_CPM],
      "Chemical Preservation to Sri Uma Maheswara Swamy temple, Yaganti, Distt. Kurnool"),
    C("Disputed cause: in January 2021 the centuries-old stone beam over the Nandi cracked; blasting at nearby "
      "mines was blamed, a local team's preliminary report said it was not blasting but weathering of the "
      "sedimentary beam or settlement/vibration, and a conservation activist disputed the team's competence "
      "(Deccan Chronicle 27 and 29 Jan 2021; the temple is an ASI-protected monument).", ["crack"], "disputed",
      [DC21A, DC21B, ASI_CPM],
      "It further said the material used as a beam for the mandapam is a sedimentary rock, which can be subject "
      "to weathering and lead to cracks."),
]

# ================================================================ BOARD
board = {
    "topic": "Yaganti: does the Nandi really grow? The 1111 AD inscription, the Vijayanagara temple and the records",
    "category": "temple",
    "angle": "the 'growing' Yaganti Nandi tested against the records: the ASI growth figure the papers quote was not "
             "found in any ASI/Parliament/epigraphy record we opened (told as a belief, like Agastya, the crows and "
             "the Kalagnanam), while the stones prove an older story: a 1111-12 AD Chalukya inscription, a "
             "Vijayanagara gopura and builders' record, a Kiratarjuniya frieze, rock art in the valley, the 1953 "
             "national-monument vote and the disputed 2021 beam crack",
    "title": "యాగంటి నంది నిజంగా పెరుగుతుందా? | Yaganti Nandi Mystery Telugu",
    "title_b": "900 ఏళ్ళ శాసనం చెప్పిన నిజం! | Yaganti Temple History Telugu",
    "search_te": "యాగంటి నంది, యాగంటి ఆలయ రహస్యం",
    "thumbnail_text": "యాగంటి నంది|పెరుగుతుందా?",
    "thumbnail_visual": "a huge dark stone Nandi bull seated in a cramped pillared mandapa, its flanks almost touching "
                        "the granite pillars, a long crack running across the stone beam above it; one clear "
                        "mystery detail: a measuring tape stretched along the bull's back; dawn light, dust in the "
                        "air, saturated amber and teal, eerie",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "900 ఏళ్ళ|శాసనం!",
         "visual": "a weathered stone slab with deep-cut old Kannada letters standing in a mango orchard at "
                   "sunset, a temple tower far behind"},
        {"text": "కాకులు|రావా?!",
         "visual": "a temple courtyard with a tall gopuram under an empty sky while a huge flock of crows circles "
                   "outside the hills around it"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of the head and hump of a huge ancient dark grey stone Nandi bull, polished "
                   "stone, a carved bell garland on its neck, a marigold garland, one warm lamp glow from the side, "
                   "whole inside the frame with empty space above and on both sides, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of a tall stepped granite Vijayanagara gopuram in front of red rocky cliffs in "
                 "Andhra Pradesh at golden hour, wide angle, calm open sky on the right",
        "big": [["YAGANTI", "yellow"], [" NANDI", "white"]],
        "label": "నంది నిజంగా పెరుగుతుందా?",
        "tag": "NANDYAL | ANDHRA PRADESH",
        "chips": [["1111 AD", "STONE RECORD"], ["1953", "NATIONAL MONUMENT"]],
        "glow": [230, 170, 90],
        "photos": [{"search": "Yaganti Nandi", "title_has": "Yaganti 8", "caption": "YAGANTI NANDI"},
                   {"search": "Yaganti temple", "title_has": "Yaganti 7", "caption": "YAGANTI GOPURAM"}],
    },
    "description": [
        "యాగంటి బసవయ్య ఇరవై ఏళ్ళకి ఒక అంగుళం పెరుగుతున్నాడని, అది పురావస్తు శాఖ లెక్క అని పేపర్లు రాశాయి. ఆ కొలత "
        "కోసం ఏ ఎస్ ఐ లిస్టులు, పార్లమెంట్ జవాబులు, శాసన పుస్తకాలు వెతికాం. ఆ రిపోర్ట్ మాకు దొరకలేదు. అందుకే పెరిగే "
        "నంది, అగస్త్యుడి కథ, కాకుల శాపం, కాలజ్ఞానం... ఇవన్నీ నమ్మకాలుగానే చెప్పాం.",
        "రికార్డుల్లో ఉన్న యాగంటి మాత్రం ఇంకా పాతది: వెయ్యి నూట పదకొండు నాటి చాళుక్య కన్నడ శాసనం, విజయనగర గోపురం, "
        "గుడి కట్టిన మేస్త్రీలు బండివాళ్ళ శాసనం, కిరాతార్జునీయం శిల్పాలు, లోయలో రాక్ ఆర్ట్, నైంటీన్ ఫిఫ్టీ త్రీ లోక్‌సభ "
        "ఓటు, రెండు వేల ఇరవై ఒకటి దూలం పగుళ్ళ వివాదం.",
        "Does the Yaganti Nandi (Nandyal district, Andhra Pradesh) really grow? Newspapers quote an ASI figure of one "
        "inch every 20 years; we found no such measurement in the ASI and Parliament records we opened, so the "
        "growing Nandi, Agastya, the crows and the Kalagnanam are told as beliefs. The records show an older temple: "
        "a 1111-12 AD Western Chalukya inscription to god Indresvara, 14th-15th-century Telugu inscriptions and a "
        "Vijayanagara gopura, a Kiratarjuniya frieze, rock art in the Yaganti valley, and national-monument status "
        "since 1953. Strongest sources: ASI, South Indian Inscriptions Vol. XXVII and Annual Report on Indian "
        "Epigraphy 1939-43; ASI List of Centrally Protected Monuments; Lok Sabha Debates, 3 Dec 1953; T. N. "
        "Ramachandran, Journal of the Indian Society of Oriental Art XVIII (1950-51); Boivin et al., Man in India "
        "91(2), 2011.",
    ],
    "tags": ["Yaganti temple", "Yaganti Nandi", "Yaganti temple mystery in Telugu", "Yaganti Nandi growing",
             "Yaganti Uma Maheswara temple", "Yaganti history", "Nandyal temples", "Banaganapalle",
             "Andhra Pradesh temples", "temple mystery Telugu", "Kalagnanam Yaganti Basavanna",
             "ancient inscriptions Andhra", "Telugu documentary", "Telugu facts", "Indian temple mysteries"],
    "chapters": ["పెరిగే నంది?", "ఎర్రమల కొండల్లో", "మూడు కథలు", "రాళ్ళు చెప్పిన చరిత్ర", "నంది కేసు", "జవాబు"],
    "sources": [
        {"title": "ASI, South Indian Inscriptions Vol. XXVII, No. 20 (A.R. No. 21 of 1941-42), Yaganti", "url": SII27},
        {"title": "DHARMA edition of SII XXVII (dharmalekha.info)", "url": DHARMA},
        {"title": "ASI, Annual Report on Indian Epigraphy 1939-40 to 1942-43", "url": ARIE},
        {"title": "ASI, List of Centrally Protected Monuments (Andhra Pradesh, nos. 105-106)", "url": ASI_CPM},
        {"title": "Lok Sabha Debates, 3 December 1953", "url": LS53},
        {"title": "Lok Sabha written answer, 15 July 1991 (centrally protected temples)", "url": LS91},
        {"title": "Rajya Sabha written answer, 6 May 2008 (chemical preservation)", "url": RS08},
        {"title": "T. N. Ramachandran, The Kiratarjuniyam in Indian Art, JISOA XVIII (1950-51)", "url": JISOA},
        {"title": "Boivin et al., Kurnool District Archaeological Project, Man in India 91(2), 2011", "url": MII},
        {"title": "A Manual of the Kurnool District (1886)", "url": KMAN},
        {"title": "Nandyal District, Govt. of Andhra Pradesh: Temple Tourism", "url": NANDYAL},
        {"title": "Deccan Chronicle, 27 and 29 Jan 2021 (the cracked beam)", "url": DC21A},
        {"title": "Sakshi, 27 Aug 2019: రోజురోజుకు పెరిగే యాగంటి బసవయ్య", "url": SAK19},
    ],
    "comment": "మీరు యాగంటి వెళ్ళినప్పుడు కాకుల్ని చూశారా? నంది పెరుగుతుందని నమ్ముతారా? కామెంట్‌లో చెప్పండి.",
    "clip_board": "yaganti",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("యాగంటిలో కాకులు ఎందుకు"), "to": at("మరి నిజంగానే అక్కడ కాకులు"),
     "title": "కాకులు రాని గుడి?! | Yaganti Crows Mystery Telugu",
     "comment": "మీ ఊరి గుడి దగ్గర ఇలాంటి వింత నమ్మకం ఏదైనా ఉందా?"},
    {"from": at("నైంటీన్ ఫార్టీ వన్, ఫార్టీ టూ"), "to": at("అప్పుడు ఇక్కడ పాలించింది"),
     "title": "తోటలో 900 ఏళ్ళ శాసనం! | Yaganti 1111 AD Inscription Telugu",
     "comment": "ఈ గుడిని అసలు ఎవరు కట్టారని మీరు అనుకుంటారు?"},
    {"from": at("యాగంటి నంది పెరుగుతుందని"), "to": at("ఇంకా షాకింగ్ విషయం"),
     "title": "నంది పెరుగుతోందని ASI చెప్పిందా? | Yaganti Nandi Growing Telugu",
     "comment": "రాయి పెరుగుతుందని మీరు నమ్ముతారా?"},
    {"from": at("మొదటి కథ ప్రకారం"), "to": at("యాగంటిలో కాకులు ఎందుకు"),
     "title": "విరిగిన గోరు, మారిన గుడి! | Yaganti Agastya Story Telugu",
     "comment": "ఈ కథ మీరు ఇంతకుముందు విన్నారా?"},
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
