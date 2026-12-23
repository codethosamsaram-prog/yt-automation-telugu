"""Builds boards/queue/ashwatthama.json: Ashwatthama, the curse to wander, text vs legend.

Queued script (queue writer, 2026-12-21). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "ashwatthama").
    python3.13 research/build_ashwatthama_board.py [queue_order]

ANGLE: everyone "knows" Ashwatthama is immortal and still walks the earth (Asirgarh fort, the Kalki film). What does
Vyasa's text actually say? The boy who drank rice-water for milk, his father killed through a half-truth, the owl
night, the blade of grass that became the Brahmashira, and Krishna's curse: "For 3,000 years" (not "forever").
PROOF FIRST, every source opened in the writing session (2026-12-21):
- The Mahabharata, tr. K. M. Ganguli: archive.org full texts read (mahabharata-book-1, mahabharata-book-seven,
  mahabharata-books-eight-eleven) and the same translation on wisdomlib.org, section pages listed in WM_* below,
  each key sentence matched on both. Adi Parva CXXXI (birth, the neigh), CXXXIII (milk / rice-water); Drona Parva
  CXCI and CXCIV (the elephant, the half-truth, the chariot, Drona's death); Shalya Parva LXV (made commander);
  Sauptika Parva I-XVI (owl, Kripa's warning, the gate, Dhrishtadyumna, the fire, the seven survivors, the river
  bank, the blade of grass, the drought of twelve years, the gem, the curse, the gem on Yudhishthira's head).
- Legend: Burhanpur district (Government of Madhya Pradesh, burhanpur.nic.in): "It is believed that Ashwatthama ...
  came here to worship Lord Shiva" (status legend). Kalki 2898 AD: Scroll.in review (status legend, the film's
  telling; "begins with the fate of the warrior Ashwatthama", "the promise ... of Part Two").
- sacred-texts.com (Cloudflare challenge) and britannica.com (403) refused this session: not cited. The
  chiranjeevi verse ("Ashvatthama Balir Vyaso...") had no strong or news source that this session could open, so the
  script does not quote it; it only says people believe he still lives (district site + Scroll).
Map coordinates: python -m ytauto.geo (OpenStreetMap). Real photos: shot `search` only (contact sheets were not
checked in this session), never of a real person; footage queries are nature / lamps / forest b-roll only.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 11

# ---------------------------------------------------------------- shared look
ASH = "@ashwatthama"
DRO = "@drona"
FIELD = ("the plain of Kurukshetra during the great war: ancient Indian armies, war chariots with tall flags, "
         "armoured elephants, dust, broken arrows on the ground")
HUT = ("a poor ancient Indian Brahmin hermitage: a mud-walled hut with a thatched roof, a clay stove, a tulsi plant, "
       "a small courtyard of beaten earth, a village of rich houses beyond")
FOREST = ("a dense ancient Indian forest at night: a gigantic banyan tree with thousands of hanging roots and "
          "branches, dark undergrowth, three war chariots resting with unyoked horses")
CAMP = ("the Pandava war camp at night: rows of large cloth tents and pavilions with banners, a wooden gate and "
        "palisade, chariots parked, embers of camp fires")
TENT = ("inside a royal Indian war tent at night: a costly bed with a silk sheet and flower garlands, brass lamps, "
        "incense smoke, weapons on stands")
RIVER = ("the bank of the Ganga at dawn: wide grey water, sand, kusha grass, a group of ancient sages sitting on "
         "deer skins near the water's edge, a small fire")
SKY = "the sky over the Ganga bank: two blazing celestial weapons of fire meeting in the air above the river"
WILD = "an empty wilderness of dry moors and dark forests stretching to the horizon, no village anywhere"
FORT = ("Asirgarh hill fort in Madhya Pradesh: massive ancient stone ramparts on a hilltop, a small old stone Shiva "
        "temple inside the walls, a lingam with fresh white flowers")
TEXT = ("an old palm-leaf and paper manuscript library: stacks of Sanskrit manuscripts tied with cloth, brass "
        "lamps, a carved wooden reading stand")

NOBODY = "no people visible"
KINGS = ("ancient Indian warriors in their 30s-60s: gold crowns or Brahmin top-knots, silk dhotis, angavastrams, "
         "armour plates, tilak on foreheads, beards")
SOLDIERS = "ancient Indian soldiers in dhotis and leather armour with bows and spears, seen from behind"
VILLAGE = ("ancient Indian village children of 5-8 in small cotton dhotis, and grown-ups in simple dhotis and "
           "sarees, seen from the side, plain faces")
SAGES = ("ancient Indian sages in their 60s-80s: long white beards, matted hair in top-knots, saffron and white "
         "cloth, rudraksha beads, calm faces")
PANDAVAS = ("ancient Indian princes in armour with bows, seen from behind or far away, no clear faces")

CLEAR = "clear weather, deep blue sky"
DUST = "dry wind, golden dust hanging in the air"
NIGHT = "clear night, stars"
STILL = "still air indoors"
MIST = "dawn mist over the water"

SUN = "hard midday sunlight, crisp shadows"
DAWN = "first golden light of sunrise, long shadows"
GOLD = "golden-hour light, warm rim light, long shadows"
LAMP = "warm golden oil-lamp light only, deep shadows"
MOON = "cold moonlight, deep blue shadows, a faint eerie glow"
FIRE = "orange firelight from burning tents, flickering, smoke"
DRAMA = "harsh dramatic side light, high contrast"

G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_WARM = "warm saffron and earth tones, gentle contrast"
G_RED = "deep crimson and black with gold highlights, tense and dramatic"

AVOID = ("modern buildings, cars, phones, plastic, cement, tube lights, Western medieval armour, Chinese or Japanese "
         "style, English text, gore, blood pools, dead bodies shown graphically, severed body parts")

CUR = dict(P=KINGS, S=FIELD, W=CLEAR, L=SUN, G=G_EPIC)


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=AVOID,
      motion="zoom_in", label="", te="", v=None, hero=False, frm=None, cue=""):
    if len(moment) < 10:
        moment = f"the moment of {moment}"
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": avoid}, "motion": motion}
    if label:
        s["label"] = label
        if te:
            s["label_te"] = te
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


def F(q, fallback, motion="zoom_in"):
    """Real free-licensed footage (b-roll of nature / lamps only), with a fallback photo."""
    return {"footage": q, "search": fallback, "motion": motion}


beats = []
K = {}


def B(key, te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Mahabharata painting",
      callout="", callout_sub=""):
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
        if callout_sub:
            b["callout_sub"] = callout_sub
    assert key not in K, key
    K[key] = len(beats)
    beats.append(b)


def DOC(title, source, headline, paragraphs, highlight, **extra):
    fact = {"title": title, "source": source, "headline": headline, "paragraphs": paragraphs,
            "highlight": [highlight]}
    fact.update(extra)
    return {"type": "document", "fact": fact}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def MAP(pins, focus, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": lb, "at": at} for ll, lb, at in pins],
                                   "routes": [{"from": a, "to": b, "at": at, "color": "#F59E0B", "dashed": True}
                                              for a, b, at in routes],
                                   "focus": focus}}


GAN = "The Mahabharata, tr. K. M. Ganguli"
BURHANPUR = "https://burhanpur.nic.in/en/tourist-place/asirgarh/"

KURU, ASIR, HAST, DEL, BHOP = ([76.8483, 29.9694], [76.2939, 21.4706], [78.0063, 29.1667], [77.2198, 28.6328],
                               [77.4126, 23.2599])

# ================================================================ 0 HOOK
CUR.update(S=FORT, W=NIGHT, L=MOON, G=G_MYST, P=NOBODY)
B("fort", "మధ్యప్రదేశ్‌లోని అసీర్‌గఢ్ కోట శివాలయం చుట్టూ ఒక వింత నమ్మకం ఉంది.",
  "Madhyapradesh loni Aseergarh kota Shivaalayam chuttoo oka vintha nammakam undhi.", 0, [
    S("a tall cloaked figure walking alone through the dark stone gateway of a ruined hill fort towards a small "
      "lamp-lit Shiva shrine, a glowing blue-white light on his forehead", "the unseen visitor arriving before dawn",
      "massive stone ramparts, an oil lamp at the shrine door, fresh white flowers in his hand, his face hidden in "
      "shadow", "low wide angle from behind, 24 mm lens", P="one tall man in a dark shawl, seen only from behind",
      label="ASIRGARH", hero=True, v=(
          "a dark stone gateway of an old hill fort at night, mist drifting, a lamp glowing far inside.",
          "a tall cloaked figure steps through the gateway and walks towards the small lamp-lit shrine.",
          "a faint blue-white glow flickers on his forehead as he disappears into the shrine door.",
          "slow push in from behind, slightly low",
          "realistic mist, cloth and lamp flame; the figure never shows his face",
          "wind, crickets, a far temple bell")),
], search="Asirgarh fort")
B("belief", "తెల్లవారకముందే ఎవరో వచ్చి శివుడికి పూలు పెట్టి వెళ్తారట.",
  "Thellavaarakamundhe evaro vachchi Shivudiki poolu petti velthaarata.", 0, [
    S("a black stone Shiva lingam in a tiny ancient shrine with fresh white flowers on it, no one around",
      "the flowers found at dawn", "a cold stone floor, a brass lamp just lit, a bell, dew on the petals",
      "close-up, 85 mm lens", L=DAWN, G=G_MYST, cue="పూలు"),
    F("diya lamp", "Shiva lingam flowers temple", "zoom_out"),
], search="Shiva lingam flowers temple")
B("name", "వచ్చేది ఎవరో తెలుసా... అశ్వత్థామ! కురుక్షేత్రంలో పోరాడిన ద్రోణాచార్యుడి కొడుకు.",
  "Vachchedhi evaro thelusaa... Ashwatthaama! Kurukshethramlo poraadina Dhronaachaaryudi koduku.", 0, [
    S(f"{ASH} standing still in a dark forest, the jewel on his forehead glowing blue-white", "the name revealed",
      "mist between the trees, his eyes sharp and tired, a long sword at his waist", "medium close-up, 50 mm lens",
      P="one ancient Indian warrior", Sx=WILD, W="night mist", L=MOON, label="ASHWATTHAMA", te="ద్రోణుడి కొడుకు"),
], reveal=True, search="Ashwatthama painting")
B("govsite", "ఇది నేను అల్లిన కథ కాదు. బుర్హాన్‌పూర్ జిల్లా ప్రభుత్వ సైట్‌లోనే ఈ నమ్మకం రాసి ఉంది.",
  "Idhi nenu allina katha kaadhu. Burhanpur jilla prabhuthva site lone ee nammakam raasi undhi.", 0,
  scene=DOC("Asirgarh - Mystery, thrill and deceit", "Burhanpur district, Govt. of Madhya Pradesh: " + BURHANPUR,
            "IT IS BELIEVED",
            ["However, legends associated with the Shiva temple located here link the fort to the period of the epic "
             "Mahabharata.",
             "It is believed that Ashwatthama (a character mentioned in the Mahabharata) came here to worship Lord "
             "Shiva."],
            "It is believed that Ashwatthama (a character mentioned in the Mahabharata) came here to worship Lord "
            "Shiva."),
  visual="document: Burhanpur district page on the Asirgarh legend", search="Asirgarh fort")
B("cursed", "కృష్ణుడి శాపం వల్ల అతను ఇప్పటికీ భూమి మీద తిరుగుతున్నాడని చాలామంది నమ్మకం.",
  "Krishnudi shaapam valla athanu ippatikee bhoomi meedha thiruguthunnaadani chaalaamandhi nammakam.", 0, [
    S(f"{ASH} walking alone along a dusty empty road at dusk, wrapped in a torn shawl", "the endless walk",
      "a long empty landscape, a single dead tree, his shadow stretching far", "wide shot from the side, 35 mm lens",
      P="one ancient Indian warrior", Sx=WILD, W=DUST, L=GOLD, G=G_WARM, motion="pan_left"),
    P("Krishna painting Metropolitan Museum", "zoom_out"),
], search="Krishna painting Metropolitan Museum")
B("kalki", "కల్కి సినిమా కూడా అశ్వత్థామ కథతోనే మొదలవుతుంది. దాని రెండో పార్ట్ రాబోతోంది.",
  "Kalki cinema kooda Ashwatthaama kathathone modhalavuthundhi. Dhaani rendo part raabothondhi.", 0, [
    S("a dark cinema hall seen from the last row, an empty glowing screen, silhouettes of an audience",
      "a story the whole country is talking about again", "projector beam through dust, red seats",
      "wide shot from behind the audience, 24 mm lens", P="an Indian cinema audience seen from behind, no faces",
      Sx="a big Indian single-screen cinema hall", W=STILL, L="projector light only, dark hall",
      G="deep blue with a warm projector beam",
      avoid="any film poster, any actor's face, logos, English text, modern brand names"),
], search="Indian cinema hall")
B("text_q", "కానీ ఒక్క నిమిషం. వ్యాసుడు రాసిన మహాభారతం ఈ శాపం గురించి ఏం చెబుతుంది?",
  "Kaani okka nimisham. Vyaasudu raasina Mahaabhaaratham ee shaapam gurinchi em chebuthundhi?", 0,
  scene={"type": "split", "split": {"left": {"search": "Asirgarh fort", "label": "BELIEF: FOREVER"},
                                    "right": {"search": "Mahabharata manuscript", "label": "VYASA'S TEXT: ?"}}},
  visual="split: the belief vs Vyasa's text", search="Mahabharata manuscript")
B("number", "అక్కడ ఒక సంఖ్య ఉంది. ఆ ఒక్క సంఖ్య మనం విన్న కథనే మార్చేస్తుంది.",
  "Akkada oka sankhya undhi. Aa okka sankhya manam vinna kathane maarchesthundhi.", 0, [
    S("a single palm-leaf page under a magnifying lens, one line of Sanskrit glowing gold", "the number hidden in "
      "the curse", "dust in the lamp beam, the rest of the page in shadow", "macro close-up, 100 mm lens",
      P=NOBODY, Sx=TEXT, W=STILL, L=LAMP, G=G_MYST, label="ONE NUMBER", te="ఒక్క సంఖ్య"),
], search="palm leaf manuscript")
B("promise", "అది ఏ సంఖ్యో, ఎవరి నోట వచ్చిందో... ఈ వీడియో చివర్లో తెలుస్తుంది.",
  "Adhi e sankhyo, evari nota vachchindho... ee video chivarlo thelusthundhi.", 0, [
    P("Kurukshetra Jyotisar", "zoom_out"),
], search="Kurukshetra Jyotisar")
B("why", "అంతకంటే ముందు, గురువు కొడుకు అంత ఘోరానికి ఎందుకు దిగాడో తెలియాలి.",
  "Anthakante mundhu, guruvu koduku antha ghoraaniki endhuku dhigaado theliyaali.", 0, [
    S(f"{ASH} in a burning camp at night holding a sword, his face lit orange, eyes full of rage",
      "the night that made him a legend", "smoke, flying sparks, torn tent cloth, no bodies shown",
      "low angle medium shot, 35 mm lens", P="one ancient Indian warrior", Sx=CAMP, W=NIGHT, L=FIRE, G=G_RED),
], search="Mahabharata battle painting")
B("milk_hook", "ఈ కథంతా ఒక గ్లాసు పాలతో మొదలవుతుంది. నమ్మలేకపోతున్నారా? కానీ ఇదే నిజం.",
  "Ee kathanthaa oka glaasu paalatho modhalavuthundhi. Nammalekapothunnaaraa? Kaani idhe nijam.", 0, [
    S("a small clay cup of milky white liquid on a mud floor in a poor hut", "a cup of 'milk'",
      "cracked clay, a beam of light through a thatched roof, flies of dust", "close-up, 85 mm lens",
      P=NOBODY, Sx=HUT, W=STILL, L="a single beam of morning light", G=G_WARM, label="MILK?", te="పాలు?"),
], search="Indian clay cup")

# ================================================================ 1 THE BOY
CUR.update(S=HUT, W=CLEAR, L=DAWN, G=G_WARM, P=VILLAGE)
B("parents", "అశ్వత్థామ తండ్రి ద్రోణుడు, తల్లి కృపి. ఇద్దరూ ఒక చిన్న ఆశ్రమంలో ఉండేవాళ్ళు.",
  "Ashwatthaama thandri Dhronudu, thalli Krupi. Iddharoo oka chinna aashramamlo undevaallu.", 1, [
    S(f"{DRO} as a young man in his 30s with a black beard sitting outside a mud hut beside his wife",
      "a poor hermitage family", "a clay stove, a tulsi plant, a bow hanging on the wall", "wide shot, 35 mm lens",
      P="a young Brahmin couple: the man in a white dhoti and sacred thread, the woman in a plain cotton saree with "
        "short hair, seen from the side", label="DRONA & KRIPI"),
    P("Indian ashram hut painting", "pan_left"),
], search="Indian ashram painting")
B("neigh", "పుట్టిన వెంటనే ఆ బిడ్డ మామూలుగా ఏడవలేదు. గుర్రంలా సకిలించాడు!",
  "Puttina ventane aa bidda maamoolugaa edavaledhu. Gurramlaa sakilinchaadu!", 1, [
    S("a newborn baby in the arms of a midwife in a lamp-lit hut, the baby's cry shown as a ripple of light "
      "through the room", "the first cry that sounded like a horse", "a clay lamp, a cloth cradle, startled faces",
      "medium shot, 50 mm lens", P="an old village midwife in a plain saree holding a newborn, no clear face",
      W=STILL, L=LAMP, G=G_EPIC, label="THE NEIGH", te="గుర్రం అరుపు"),
], reveal=True, search="Indian miniature painting birth")
B("uchchai", "దేవతల తెల్ల గుర్రం ఉచ్చైశ్రవం లాగా... ఆ అరుపు నలువైపులా వినిపించింది.",
  "Dhevathala thella gurram Uchchaishravam laagaa... aa arupu naluvaipulaa vinipinchindhi.", 1, [
    S("a shining divine white horse with seven heads rising from a churning ocean of milk under a golden sky",
      "the celestial horse Uchchaihshravas", "white foam, light rays, clouds parting", "wide low angle, 24 mm lens",
      P=NOBODY, Sx="a cosmic ocean of milk under golden clouds", W="swirling clouds", L="radiant divine light",
      G=G_EPIC, cue="ఉచ్చైశ్రవం"),
    P("Uchchaihshravas horse painting", "zoom_out"),
], search="Uchchaihshravas painting")
B("voice", "ఆకాశం నుంచి ఒక స్వరం వినిపించింది. ఈ బిడ్డ పేరు అశ్వత్థామ.",
  "Aakaasham nunchi oka swaram vinipinchindhi. Ee bidda peru Ashwatthaama.", 1, [
    S("a beam of golden light falling from the sky onto a small mud hut at dawn", "the voice from the sky",
      "birds lifting off the thatched roof, a village still asleep", "wide shot, 24 mm lens", P=NOBODY,
      L=DAWN, G=G_EPIC, motion="zoom_out"),
], search="Indian village dawn painting")
B("meaning", "అశ్వం అంటే గుర్రం. గుర్రం గొంతు ఉన్నవాడు అని ఆ పేరుకు అర్థం.",
  "Ashwam ante gurram. Gurram gonthu unnavaadu ani aa peruku artham.", 1,
  scene=DOC("Adi Parva, Section CXXXI", GAN + " (archive.org, wisdomlib)", "THE HORSE-VOICED",
            ["And as soon as Aswatthaman was born, he neighed like the (celestial) steed Ucchaihsravas.",
             "The child shall, therefore, be known by the name of Aswatthaman, (the horse-voiced)."],
            "The child shall, therefore, be known by the name of Aswatthaman, (the horse-voiced)."),
  visual="document: Adi Parva on Ashwatthama's birth and name", search="Mahabharata manuscript")
B("poor", "పుట్టగానే పేరు దొరికింది. కానీ ఇంట్లో పిల్లాడికి సరిపడా తిండి లేదు.",
  "Puttagaane peru dhorikindhi. Kaani intlo pillaadiki saripadaa thindi ledhu.", 1, [
    S("an almost empty clay pot and a few grains of rice on a mud floor", "an empty kitchen",
      "a cold stove, a wooden ladle, a mouse in the corner", "top-down close-up, 50 mm lens", P=NOBODY,
      W=STILL, L="a thin beam of daylight", G=G_WARM, motion="zoom_out"),
], search="Indian clay pot kitchen")
B("richkids", "ఒక రోజు చిన్నారి అశ్వత్థామ, ధనవంతుల పిల్లలు పాలు తాగడం చూశాడు.",
  "Oka roju chinnaari Ashwatthaama, dhanavanthula pillalu paalu thaagadam choosaadu.", 1, [
    S("a thin Brahmin boy of about 6 with a small tuft of hair peeping from behind a mud wall at rich children "
      "drinking milk from shining brass tumblers", "the boy watching", "a courtyard of a rich house, brass "
      "vessels, a cow tied nearby, silk clothes on the rich kids", "over-the-shoulder shot, 50 mm lens",
      Sx="a rich ancient Indian village house courtyard", L=SUN, cue="పిల్లలు"),
], search="Indian village children painting")
B("cried", "తనకూ పాలు కావాలని ఏడ్చాడు. కానీ ఇంట్లో పాలిచ్చే ఆవే లేదు.",
  "Thanakoo paalu kaavaalani edchaadu. Kaani intlo paalichche aave ledhu.", 1, [
    S("the thin boy crying and tugging at his father's white dhoti outside the mud hut", "a child's cry for milk",
      "an empty cow peg with a loose rope, the father's hand on the boy's head", "medium shot, 50 mm lens",
      P="a Brahmin father in his 30s with a black beard and a crying boy of about 6", L=GOLD),
], search="Indian village cow painting")
B("wander", "ద్రోణుడు ఆవు కోసం ఊరూరా తిరిగాడు. చివరికి ఉత్త చేతులతో తిరిగొచ్చాడు.",
  "Dhronudu aavu kosam ooroora thirigaadu. Chivariki uththa chethulatho thirigochchaadu.", 1, [
    S(f"{DRO} as a young man walking alone on a dusty village road with an empty rope in his hand",
      "returning empty-handed", "village after village behind him, heat haze, a bow on his back",
      "wide shot, 35 mm lens", P="a young Brahmin man in his 30s with a black beard", W=DUST, L=GOLD,
      motion="pan_right", label="NO COW", te="ఆవు దొరకలేదు"),
    F("india village road", "Indian village road dust", "pan_left"),
], search="Indian village road")
B("ricewater", "అప్పుడు అశ్వత్థామ స్నేహితులు బియ్యప్పిండి నీళ్ళలో కలిపి ఇచ్చారు. ఇవే పాలన్నారు.",
  "Appudu Ashwatthaama snehithulu biyyappindi neellalo kalipi ichchaaru. Ive paalannaaru.", 1, [
    S("village boys mixing white rice flour into a clay cup of water and handing it to a thin boy",
      "the trick with rice-water", "a sack of rice flour, white powder in the air, grinning faces",
      "medium close-up, 50 mm lens", L=SUN, cue="బియ్యప్పిండి"),
], search="rice flour India")
B("dance", "పిల్లాడు గటగటా తాగేసి... నేను పాలు తాగాను అని ఎగిరి గంతులేశాడు!",
  "Pillaadu gatagataa thaagesi... nenu paalu thaagaanu ani egiri ganthulesaadu!", 1, [
    S("a thin Brahmin boy of 6 dancing with joy in a dusty courtyard holding an empty clay cup up high",
      "the boy who thought it was milk", "white rice-water on his lips, other boys laughing around him",
      "low angle medium shot, 35 mm lens", L=SUN, G=G_WARM, label="I DRANK MILK!", v=(
          "a thin boy lifts a clay cup and drinks the white rice-water in one go.",
          "he lowers the cup, beams, and starts dancing in circles in the dusty courtyard.",
          "the other boys burst out laughing while he keeps dancing, holding the cup high.",
          "slow orbit around the boy, low angle",
          "real dust, cloth and hair movement; the boy's face stays the same",
          "children's laughter, bare feet on dust, a crow"), frm="still"),
], reveal=True, search="Indian children playing village")
B("mocked", "చుట్టూ ఉన్నవాళ్ళు నవ్వారు. పేద ద్రోణుడి కొడుకు పిండినీళ్ళకే మురిసిపోతున్నాడని ఎగతాళి చేశారు.",
  "Chuttoo unnavaallu navvaaru. Pedha Dhronudi koduku pindineellake murisipothunnaadani egathaali chesaaru.", 1, [
    S("village grown-ups pointing and laughing at a poor Brahmin and his son by a well", "the mocking",
      "a village well, brass water pots, gossiping faces", "medium wide shot, 35 mm lens", L=GOLD),
    P("Indian village well painting", "pan_left"),
], search="Indian village well")
B("droname", "ఈ మాటలు ద్రోణుడే స్వయంగా భీష్ముడికి చెప్పాడు. ఆదిపర్వంలో ఇలా ఉంది.",
  "Ee maatalu Dhronude swayamgaa Bheeshmudiki cheppaadu. Aadhiparvamlo ilaa undhi.", 1,
  scene=DOC("Adi Parva, Section CXXXIII (Drona to Bhishma)", GAN + " (archive.org, wisdomlib)", "RICE-WATER, NOT MILK",
            ["And it so happened that one day the child Aswatthaman observing some rich men's sons drink milk, began "
             "to cry.",
             "Some of my son's playmates gave him water mixed with powdered rice. Drinking this, the poor boy, was "
             "deceived into the belief that he had taken milk, and began to dance in joy"],
            "Some of my son's playmates gave him water mixed with powdered rice."),
  visual="document: Adi Parva, Drona's own account of the rice-water", search="Mahabharata manuscript")
B("vow", "అదే రోజు ద్రోణుడు ఒక ఒట్టు పెట్టుకున్నాడు. డబ్బు కోసం ఎవరికీ దాసుడిని కాను అని.",
  "Adhe roju Dhronudu oka ottu pettukunnaadu. Dabbu kosam evarikee dhaasudini kaanu ani.", 1, [
    S(f"{DRO} as a young man standing alone at night, gripping his bow, jaw set, the hut behind him",
      "a father's resolve", "stars, a cold wind, his son asleep inside on a mat", "medium shot, 50 mm lens",
      P="a young Brahmin man in his 30s with a black beard", W=NIGHT, L=MOON, G=G_MYST),
], search="Drona painting")
B("weapons", "తర్వాత తనకు తెలిసిన దివ్యాస్త్రాలన్నీ కొడుకుకు నేర్పాడు. కొడుకే ద్రోణుడి ప్రాణం.",
  "Tharvaatha thanaku thelisina dhivyaasthraalannee kodukuku nerpaadu. Koduke Dhronudi praanam.", 1, [
    S(f"{DRO} as an old teacher guiding the arms of {ASH} as a young man drawing a bow at an archery ground",
      "the father teaching every celestial weapon", "a target of straw far away, arrows in the grass, sunrise",
      "medium wide shot, 35 mm lens", P="an old Brahmin teacher and his young son", Sx="an ancient Indian "
      "archery ground by a river", L=DAWN, G=G_EPIC, label="CELESTIAL WEAPONS", te="దివ్యాస్త్రాలు"),
    P("Drona Arjuna archery painting", "zoom_out"),
], search="Drona archery painting")
B("love_end", "కానీ కొడుకు మీద అదే ప్రేమ... కురుక్షేత్రంలో ద్రోణుడి ప్రాణం తీసే ఆయుధమైంది.",
  "Kaani koduku meedha adhe prema... Kurukshethramlo Dhronudi praanam theese aayudhamaindhi.", 1, [
    S("an old warrior's bow lying alone on a dusty battlefield at sunset", "the love that became a weapon",
      "broken chariot wheels and banners far away, dust in the red light", "low close-up, 35 mm lens",
      P=NOBODY, Sx=FIELD, W=DUST, L=GOLD, G=G_RED),
], reveal=True, search="Kurukshetra battle painting")

# ================================================================ 2 THE HALF-TRUTH
CUR.update(S=FIELD, W=DUST, L=SUN, G=G_EPIC, P=SOLDIERS)
B("war", "కురుక్షేత్ర యుద్ధంలో కౌరవుల సేనాపతి ద్రోణుడు. పాండవ సైన్యానికి చుక్కలు చూపిస్తున్నాడు.",
  "Kurukshethra yuddhamlo Kauravula senaapathi Dhronudu. Paandava sainyaaniki chukkalu choopisthunnaadu.", 2, [
    S(f"{DRO} as an old white-bearded warrior on a war chariot, releasing a volley of glowing arrows",
      "the old teacher no one could stop", "soldiers falling back, banners torn, dust", "low angle, 24 mm lens",
      P=KINGS, label="KURUKSHETRA", v=(
          "an old white-bearded archer stands on a chariot as dust swirls across the plain.",
          "he draws and releases a volley of glowing arrows that arc over the battlefield.",
          "the line of soldiers ahead breaks and falls back in the dust.",
          "slow push in, low angle",
          "realistic dust, cloth and banners; his face and bow stay the same",
          "war drums, arrows whistling, horses"), frm="still"),
    F("dust storm", "Kurukshetra battle painting", "pan_left"),
], search="Kurukshetra battle painting")
B("map_kuru", "కురుక్షేత్ర మైదానంలో ద్రోణుడిని ఆపడానికి, కృష్ణుడు ఒక ప్లాన్ వేశాడు.",
  "Kurukshethra maidhaanamlo Dhronudini aapadaaniki, Krishnudu oka plan vesaadu.", 2,
  scene=MAP([(KURU, "Kurukshetra", 0.4), (DEL, "Delhi", 1.4)], [[75.8, 28.3], [78.0, 30.6]],
            [(DEL, KURU, 2.2)]),
  visual="map: Kurukshetra and Delhi", search="Kurukshetra map")
B("plan", "కొడుకు చనిపోయాడని తెలిస్తే ద్రోణుడు ఆయుధం పట్టడు. అదే ఆ ప్లాన్.",
  "Koduku chanipoyaadani thelisthe Dhronudu aayudham pattadu. Adhe aa plan.", 2, [
    S("a dark-skinned divine charioteer in yellow silk with a peacock feather crown whispering to a giant "
      "warrior with a mace beside a chariot", "the plan is made", "dust, a white horse, the battle behind",
      "over-the-shoulder shot, 50 mm lens", P="two ancient Indian warriors seen from behind, no clear faces",
      L=GOLD, cue="ప్లాన్"),
], search="Krishna Arjuna chariot painting")
B("elephant", "భీముడు మాలవ రాజు ఇంద్రవర్మ ఏనుగును చంపాడు. ఆ ఏనుగు పేరు కూడా అశ్వత్థామ!",
  "Bheemudu Maalava raaju Indhravarma enugunu champaadu. Aa enugu peru kooda Ashwatthaama!", 2, [
    S("a giant armoured war elephant collapsing on the battlefield, a huge warrior with a raised mace beside it",
      "the elephant named Ashwatthama falls", "dust exploding, a golden howdah tilting, banners falling, no blood",
      "wide low angle, 24 mm lens", P="a massive Indian warrior with a mace, seen from behind", label="ELEPHANT",
      te="ఏనుగు పేరు అశ్వత్థామ", hero=True, v=(
          "a huge armoured war elephant stands on the battlefield, trumpeting, dust around its legs.",
          "a giant warrior swings a mace and the elephant staggers and drops to its knees.",
          "the elephant crashes onto its side and a cloud of dust rolls over the field.",
          "static wide shot, slight shake on the impact",
          "heavy realistic weight, dust and armour plates; no blood",
          "an elephant's trumpet, a huge thud, rolling dust")),
], reveal=True, search="war elephant Mughal painting")
B("hill", "కొండంత ఏనుగు నేల కూలింది. ఇప్పుడు ఈ పేరు ద్రోణుడి చెవిలో పడాలి.",
  "Kondantha enugu nela koolindhi. Ippudu ee peru Dhronudi chevilo padaali.", 2, [
    P("war elephant painting museum"),
    S(f"{DRO} as an old warrior turning his head sharply on his chariot as a word reaches him",
      "the word reaches the father", "dust between the chariots, a messenger running", "medium shot, 50 mm lens",
      P=KINGS, cue="ద్రోణుడి"),
], search="war elephant painting")
B("asked", "కానీ ద్రోణుడు ఎవరి మాటా నమ్మలేదు. ధర్మరాజును మాత్రమే అడిగాడు.",
  "Kaani Dhronudu evari maataa nammaledhu. Dharmaraajunu maathrame adigaadu.", 2, [
    S(f"{DRO} as an old warrior lowering his bow and staring across the field at a calm king on a chariot",
      "a father asking the one man who never lies", "two chariots facing, dust, banners still", "wide shot, "
      "35 mm lens", P=KINGS, L=GOLD, G=G_MYST),
], search="Yudhishthira painting")
B("truthful", "ఎందుకంటే ధర్మరాజు అబద్ధం చెప్పడని మూడు లోకాలకూ తెలుసు.",
  "Endhukante Dharmaraaju abaddham cheppadani moodu lokaalakoo thelusu.", 2, [
    S("a calm ancient Indian king in white and gold standing on a chariot that floats a little above the ground",
      "the truthful king", "a glowing gap under the wheels, dust settling", "low angle, 35 mm lens",
      P="an ancient Indian king in his 40s with a calm bearded face, seen from the side", L=DAWN,
      label="NEVER LIES", te="అబద్ధం చెప్పడు"),
], search="Yudhishthira painting museum")
B("halflie", "ధర్మరాజు గట్టిగా అన్నాడు... అశ్వత్థామ చనిపోయాడు. తర్వాత చిన్నగా అన్నాడు, ఏనుగు.",
  "Dharmaraaju gattigaa annaadu... Ashwatthaama chanipoyaadu. Tharvaatha chinnagaa annaadu, enugu.", 2, [
    S("a king on a chariot speaking loudly with one hand raised, his lips barely moving on a last whispered word",
      "the half-truth", "dust, a dead elephant in the far background, the old teacher listening", "close-up, "
      "85 mm lens", P="an ancient Indian king in his 40s with a beard, seen in profile", L=DRAMA, G=G_RED,
      label="ASHWATTHAMA... ELEPHANT"),
], reveal=True, search="Yudhishthira painting")
B("doc_lie", "ద్రోణ పర్వంలో ఆ క్షణం ఇలా రాసి ఉంది. ఒక్క చిన్న పదం యుద్ధాన్నే మార్చేసింది.",
  "Dhrona parvamlo aa kshanam ilaa raasi undhi. Okka chinna padham yuddhaanne maarchesindhi.", 2,
  scene=DOC("Drona Parva, Section CXCI", GAN + " (archive.org, wisdomlib)", "ONE WHISPERED WORD",
            ["Fearing to utter an untruth, but earnestly desirous of victory, Yudhishthira distinctly said that "
             "Aswatthaman was dead, adding indistinctly the word elephant (after the name).",
             "Before this, Yudhishthira's car had stayed at a height of four fingers' breadth from the surface of "
             "the earth; after, however, he had said that untruth, his (vehicle and) animals touched the earth."],
            "Yudhishthira distinctly said that Aswatthaman was dead, adding indistinctly the word elephant"),
  visual="document: Drona Parva CXCI, the half-truth", search="Mahabharata manuscript")
B("fingers", "అప్పటిదాకా ధర్మరాజు రథం నేలకు నాలుగు వేళ్ళ ఎత్తులో నడిచేది.",
  "Appatidhaakaa Dharmaraaju ratham nelaku naalugu vella eththulo nadichedhi.", 2, [
    S("the wheel of an ancient chariot floating four finger-widths above the dusty ground, a thin glow beneath it",
      "the chariot that never touched the earth", "dust hanging under the wheel, spokes carved with lotus",
      "macro side shot at ground level, 50 mm lens", P=NOBODY, L=GOLD, G=G_EPIC, label="4 FINGERS",
      te="నాలుగు వేళ్ళు"),
], search="chariot wheel Konark")
B("touched", "ఆ ఒక్క అబద్ధం తర్వాత... రథం చక్రాలు నేలను తాకాయి.",
  "Aa okka abaddham tharvaatha... ratham chakraalu nelanu thaakaayi.", 2, [
    S("the chariot wheel dropping and hitting the dust, a small cloud rising", "the wheels touch the earth",
      "dust bursting outwards, the glow under the wheel gone", "macro side shot at ground level, 50 mm lens",
      P=NOBODY, L=DRAMA, G=G_RED, v=(
          "a carved chariot wheel hangs four finger-widths above the dust, a thin glow under it.",
          "the glow fades and the wheel drops straight down onto the ground.",
          "a small cloud of dust bursts outwards as the wheel settles heavily in the dirt.",
          "static ground-level shot",
          "realistic dust and weight; the wheel keeps its exact carved shape",
          "a deep thud, wind, a far conch")),
], reveal=True, search="chariot wheel")
B("laiddown", "కొడుకు పోయాడని విన్న ద్రోణుడు, ఆయుధాలన్నీ వదిలేసి యుద్ధభూమిలోనే కూర్చుండిపోయాడు.",
  "Koduku poyaadani vinna Dhronudu, aayudhaalannee vadhilesi yuddhabhoomilone koorchundipoyaadu.", 2, [
    S(f"{DRO} as an old white-bearded warrior sitting cross-legged on his chariot floor, bow and arrows laid down",
      "a father giving up", "his eyes closed, dust settling, the battle blurred behind", "medium shot, 50 mm lens",
      P=KINGS, L=GOLD, G=G_MYST, motion="zoom_out"),
], search="Drona painting")
B("seized", "అప్పుడే ధృష్టద్యుమ్నుడు పరిగెత్తుకొచ్చి, ఎడమ చేత్తో ద్రోణుడి తలను పట్టుకున్నాడు.",
  "Appude Dhrushtadhyumnudu parigeththukochchi, edama cheththo Dhronudi thalanu pattukunnaadu.", 2, [
    S("a young warrior prince with a raised sword rushing onto an old teacher's chariot", "the attack on the "
      "sitting teacher", "dust, a torn banner, other warriors shouting from far away, no blood",
      "dramatic low angle, 35 mm lens", P="a young ancient Indian prince in armour, face hidden by motion",
      L=DRAMA, G=G_RED),
], search="Mahabharata battle painting")
B("arjuna", "అర్జునుడు రథం దిగి పరిగెత్తాడు. గురువును చంపకు, ప్రాణాలతో తీసుకురా అని అరిచాడు.",
  "Arjunudu ratham dhigi parigeththaadu. Guruvunu champaku, praanaalatho theesukuraa ani arichaadu.", 2,
  scene=DOC("Drona Parva, Section CXCIV", GAN + " (archive.org, wisdomlib)", "BRING HIM ALIVE",
            ["Then Prishata's son, seizing Drona's head with his left hand and disregarding the loud admonitions of "
             "all the heroes, cut off that head.",
             "Arjuna also, jumping down from his car, quickly ran towards Prishata's son, with arms upraised and "
             "repeatedly saying, 'O thou that art acquainted with the ways of morality, do not slay the preceptor "
             "but bring him alive.'"],
            "do not slay the preceptor but bring him alive."),
  visual="document: Drona Parva CXCIV, Arjuna's cry", search="Arjuna painting")
B("beheaded", "ఎవరి మాటా వినలేదు. ధృష్టద్యుమ్నుడు ఆ గురువు తల నరికేశాడు.",
  "Evari maataa vinaledhu. Dhrushtadhyumnudu aa guruvu thala narikeshaadu.", 2, [
    S("a sword raised against the sun above a chariot, seen only as a silhouette", "the moment before the blow",
      "dust and sun glare, no blood, nothing graphic", "low silhouette shot, 35 mm lens",
      P="silhouettes only", L="blinding sun behind the sword", G=G_RED),
], reveal=True, search="Drona death painting")
B("redeyes", "ఈ వార్త అశ్వత్థామకు చేరింది. అతని కళ్ళు రక్తంలా ఎర్రబడ్డాయి.",
  "Ee vaartha Ashwatthaamaku cherindhi. Athani kallu rakthamlaa errabaddaayi.", 2, [
    S(f"extreme close-up of {ASH}'s eyes turning red with rage, the forehead jewel glowing", "the son hears",
      "sweat, dust on his skin, firelight in his eyes", "extreme close-up, 100 mm lens",
      P="one ancient Indian warrior", L=DRAMA, G=G_RED),
], search="Ashwatthama painting")
B("snake", "పాములా బుసలు కొడుతూ పళ్ళు కొరికాడు. ఇక్కడే అసలు కథ మొదలైంది.",
  "Paamulaa busalu koduthoo pallu korikaadu. Ikkade asalu katha modhalaindhi.", 2, [
    S(f"{ASH} gripping his sword hilt so hard his knuckles go white, breathing hard, dust swirling around him",
      "rage like a snake", "a cobra shadow cast on the ground beside him", "low angle, 35 mm lens",
      P="one ancient Indian warrior", L=GOLD, G=G_RED, motion="zoom_out"),
], search="Ashwatthama painting")

B("narayana", "రగిలిపోయిన అశ్వత్థామ తండ్రి నేర్పిన నారాయణాస్త్రం వదిలాడు. ఆకాశం నిండా మండే బాణాలు.",
  "Ragilipoyina Ashwatthaama thandri nerpina Naaraayanaasthram vadhilaadu. Aakaasham nindaa mande baanaalu.", 2, [
    S(f"{ASH} on a chariot raising his bow to the sky as thousands of burning arrows pour down over an army",
      "the Narayana weapon is released", "the sky turning orange, soldiers looking up in fear, smoke",
      "low wide angle, 24 mm lens", P=SOLDIERS, L=FIRE, G=G_RED, label="NARAYANASTRA", te="నారాయణాస్త్రం"),
    P("Mahabharata battle painting museum", "pan_left"),
], search="Mahabharata battle painting")
B("laydown", "కృష్ణుడు గట్టిగా అరిచాడు. అందరూ ఆయుధాలు కింద పడేయండి, వాహనాలు దిగండి.",
  "Krishnudu gattigaa arichaadu. Andharoo aayudhaalu kindha padeyandi, vaahanaalu dhigandi.", 2, [
    S("a whole army of ancient Indian soldiers dropping bows and swords and climbing down from elephants and "
      "chariots", "the army lays down its weapons", "weapons falling in the dust, fire in the sky above",
      "wide high shot, 24 mm lens", P=SOLDIERS, L=FIRE, G=G_RED, cue="ఆయుధాలు"),
], search="Kurukshetra battle painting")
B("weaponless", "ఆయుధం లేకుండా నేల మీద నిలబడితే, ఈ అస్త్రం మిమ్మల్ని ఏమీ చేయదు అన్నాడు.",
  "Aayudham lekundaa nela meedha nilabadithe, ee asthram mimmalni emee cheyadhu annaadu.", 2,
  scene=DOC("Drona Parva, Section CC (Krishna)", GAN + " (archive.org, wisdomlib)", "STAND WEAPONLESS",
            ["Speedily lay down your weapons, all of you, and alight from your vehicles.",
             "If you stand weaponless on the earth, this weapon will not slay you."],
            "If you stand weaponless on the earth, this weapon will not slay you."),
  visual="document: Drona Parva CC, how to stop the Narayana weapon", search="Mahabharata manuscript")
B("bhima_no", "భీముడు ఒక్కడే ఒప్పుకోలేదు. ఆ అస్త్రం మంటలు అతని రథాన్ని చుట్టేశాయి.",
  "Bheemudu okkade oppukoledhu. Aa asthram mantalu athani rathaanni chuttesaayi.", 2, [
    S("a giant warrior with a mace standing defiant on his chariot inside a whirlwind of fire", "Bhima refuses",
      "flames wrapping the chariot, horses rearing, everyone else on the ground", "low angle, 35 mm lens",
      P="a massive ancient Indian warrior with a beard", L=FIRE, G=G_RED),
], search="Bhima painting")
B("dragged", "కృష్ణార్జునులు పరిగెత్తి భీముడిని రథం మీంచి కిందకు లాగారు. అంతే, అస్త్రం చల్లారిపోయింది.",
  "Krishnaarjunulu parigeththi Bheemudini ratham meenchi kindhaku laagaaru. Anthe, asthram challaaripoyindhi.", 2, [
    S("two men pulling a roaring giant warrior down from a burning chariot as the fire around them dies away",
      "the fire goes out", "smoke clearing, birds returning, a calm sky", "medium wide shot, 35 mm lens",
      P="three ancient Indian warriors seen from the side, faces in smoke", L=GOLD, G=G_EPIC, motion="zoom_out"),
], search="Mahabharata painting")
B("failed1", "అశ్వత్థామ మొదటి ప్రతీకారం అలా విఫలమైంది. కానీ ఆ కోపం మాత్రం చల్లారలేదు.",
  "Ashwatthaama modhati pratheekaaram alaa viphalamaindhi. Kaani aa kopam maathram challaaraledhu.", 2, [
    S(f"{ASH} lowering his bow on an empty smoking battlefield, jaw clenched", "the failed revenge",
      "smoke, dropped weapons everywhere, dusk", "medium shot, 50 mm lens", P="one ancient Indian warrior",
      L=GOLD, G=G_MYST),
], search="Ashwatthama painting")
# ================================================================ 3 THE OWL NIGHT
CUR.update(S=FOREST, W=NIGHT, L=MOON, G=G_MYST, P=KINGS)
B("thighs", "యుద్ధం చివరికొచ్చింది. భీముడి గద దెబ్బకు దుర్యోధనుడి తొడలు విరిగాయి.",
  "Yuddham chivarikochchindhi. Bheemudi gadha debbaku Dhuryodhanudi thodalu virigaayi.", 3, [
    S("a fallen king in a gold crown lying on the dusty ground by a lake at dusk, a broken mace beside him",
      "the fallen Kaurava king", "his face turned away, torn silk, dust, no wounds shown", "high angle, 35 mm lens",
      P="one ancient Indian king seen from behind", Sx="a lakeside on the edge of the battlefield", W=DUST,
      L=GOLD, G=G_RED),
], search="Duryodhana painting")
B("three", "కౌరవుల వైపు ప్రాణాలతో మిగిలింది ముగ్గురే. అశ్వత్థామ, కృపాచార్యుడు, కృతవర్మ.",
  "Kauravula vaipu praanaalatho migilindhi mugguré. Ashwatthaama, Krupaachaaryudu, Kruthavarma.", 3, [
    S(f"{ASH} standing with two older warriors beside a fallen king at dusk, all three silhouetted",
      "the last three", "two chariots, a dying fire, crows in the sky", "wide shot, 24 mm lens",
      Sx="a lakeside on the edge of the battlefield", W=DUST, L=GOLD, G=G_RED, label="ONLY 3", te="ముగ్గురే"),
], search="Mahabharata painting")
B("east", "పాండవులు వెంటపడతారేమోనని భయపడి, ముగ్గురూ తూర్పు వైపు పారిపోయారు.",
  "Paandavulu ventapadathaaremonani bhayapadi, mugguroo thoorpu vaipu paaripoyaaru.", 3, [
    S("three war chariots racing away across a dusky plain towards a dark forest", "the last three flee",
      "dust trails, tired horses, the sun setting behind them", "wide tracking shot, 24 mm lens",
      P="three ancient Indian warriors seen from behind", Sx="an open plain at dusk", W=DUST, L=GOLD, G=G_EPIC,
      motion="pan_right"),
    F("forest sunset", "forest sunset India", "zoom_out"),
], search="forest sunset India")
B("commander", "చావు బతుకుల్లో ఉన్న దుర్యోధనుడు, అశ్వత్థామను సేనాపతిని చేయమని కృపుడికి చెప్పాడు.",
  "Chaavu bathukullo unna Dhuryodhanudu, Ashwatthaamanu senaapathini cheyamani Krupudiki cheppaadu.", 3, [
    S("an old Brahmin warrior pouring water from a clay pot over the head of a kneeling young warrior beside a "
      "fallen king", "the commander of an army that no longer exists", "dusk, a fallen crown, the lake behind",
      "medium shot, 50 mm lens", Sx="a lakeside on the edge of the battlefield", W=DUST, L=GOLD, G=G_EPIC),
], search="Mahabharata painting")
B("noarmy", "నీళ్ళ కుండతోనే అభిషేకం. సైన్యమే లేని సేనాపతి... అశ్వత్థామ.",
  "Neella kundathone abhishekam. Sainyame leni senaapathi... Ashwatthaama.", 3,
  scene=DOC("Shalya Parva, Section LXV", GAN + " (archive.org, wisdomlib)", "A COMMANDER OF NO ARMY",
            ["At these words of the king, that foremost of Brahmanas soon brought a vessel full of water and "
             "approached the king.",
             "Kripa, the son of Saradwat, installed Drona's son as generalissimo, at the king's command!"],
            "Kripa, the son of Saradwat, installed Drona's son as generalissimo, at the king's command!"),
  visual="document: Shalya Parva LXV, Ashwatthama made commander", search="Mahabharata manuscript")
B("banyan", "ముగ్గురూ అడవిలోకి వెళ్ళి, ఒక పెద్ద మర్రిచెట్టు కింద రాత్రి ఆగారు.",
  "Mugguroo adaviloki velli, oka peddha marrichettu kindha raathri aagaaru.", 3, [
    S("a gigantic banyan tree with thousands of branches in a dark forest, three chariots resting below",
      "the night camp under the banyan", "unyoked horses drinking at a pool, stars through the leaves",
      "wide low angle, 20 mm lens", P="three tiny figures far away", motion="zoom_out", cue="మర్రిచెట్టు"),
    F("banyan tree", "banyan tree India night", "pan_left"),
], search="banyan tree India")
B("nosleep", "మిగతా ఇద్దరూ నేల మీదే నిద్రపోయారు. కోపంతో అశ్వత్థామకు కంటి మీద కునుకు లేదు.",
  "Migathaa iddharoo nela meedhe nidhrapoyaaru. Kopamtho Ashwatthaamaku kanti meedha kunuku ledhu.", 3, [
    S(f"{ASH} sitting awake with his back against the banyan trunk, eyes open, two older warriors asleep on the "
      "bare ground", "the one who could not sleep", "moonlight in patches, a sword across his knees",
      "medium shot, 35 mm lens"),
], search="banyan tree night")
B("crows", "అశ్వత్థామ పైకి చూశాడు. చెట్టు కొమ్మల మీద వేల కాకులు హాయిగా నిద్రపోతున్నాయి.",
  "Ashwatthaama paiki choosaadu. Chettu kommala meedha vela kaakulu haayigaa nidhrapothunnaayi.", 3, [
    S("thousands of crows sleeping on the branches of a giant banyan in moonlight", "a tree full of sleeping crows",
      "black feathers, still leaves, hanging roots", "low angle looking up, 24 mm lens", P=NOBODY,
      label="1000s OF CROWS", te="వేల కాకులు"),
], search="crows banyan tree")
B("owl", "అప్పుడే పచ్చని కళ్ళున్న ఒక పెద్ద గుడ్లగూబ, చప్పుడు లేకుండా వచ్చి కొమ్మ మీద వాలింది.",
  "Appude pachchani kallunna oka peddha gudlagooba, chappudu lekundaa vachchi komma meedha vaalindhi.", 3, [
    S("a gigantic tawny owl with glowing green eyes and long talons landing silently on a banyan branch among "
      "sleeping crows", "the hunter arrives", "spread wings, moonlight on feathers, crows still asleep",
      "medium shot, 85 mm lens", P=NOBODY, label="THE OWL", te="గుడ్లగూబ", v=(
          "a huge tawny owl with green eyes glides silently between the banyan branches in the moonlight.",
          "it lands on a branch among rows of sleeping crows and folds its wings.",
          "it turns its head slowly towards the crows, eyes glowing green.",
          "slow push in on the owl",
          "realistic feathers and wing motion; no blood shown",
          "a soft wing whoosh, crickets, silence")),
], reveal=True, search="owl night India")
B("garuda", "గరుడుడి వేగంతో వచ్చింది. పొడవాటి గోళ్ళు, పెద్ద ముక్కు, భయంకరమైన అరుపు.",
  "Garududi vegamtho vachchindhi. Podavaati gollu, peddha mukku, bhayankaramaina arupu.", 3, [
    S("close-up of a giant owl's long curved talons gripping a banyan branch, green eyes above", "the hunter's "
      "talons", "bark, moonlight, a sleeping crow just beyond", "macro close-up, 100 mm lens", P=NOBODY,
      cue="గోళ్ళు"),
    P("owl painting museum", "zoom_out"),
], search="owl painting")
B("killed", "నిద్రపోతున్న కాకులను ఒక్కొక్కటిగా చంపేసింది. ఒక్కటీ తప్పించుకోలేదు.",
  "Nidhrapothunna kaakulanu okkokkatigaa champesindhi. Okkatee thappinchukoledhu.", 3, [
    S("black feathers falling like rain under a banyan tree in moonlight", "the owl's slaughter, shown only as "
      "falling feathers", "the owl's shadow on the branch above, nothing graphic", "low angle, 35 mm lens",
      P=NOBODY, G=G_RED),
], search="black feathers")
B("lesson", "అశ్వత్థామ మనసులో అనుకున్నాడు... ఈ గుడ్లగూబ నాకు యుద్ధ పాఠం నేర్పింది.",
  "Ashwatthaama manasulo anukunnaadu... ee gudlagooba naaku yuddha paatam nerpindhi.", 3,
  scene=DOC("Sauptika Parva, Section I", GAN + " (archive.org, wisdomlib)", "THE OWL'S LESSON",
            ["As, however, those birds were sleeping securely on every side, Ashvatthama beheld an owl of terrible "
             "aspect suddenly make its appearance there.",
             "He said unto himself, \"This owl teaches me a lesson in battle.\""],
            "This owl teaches me a lesson in battle."),
  reveal=True, visual="document: Sauptika Parva I, the owl's lesson", search="owl painting")
B("sleeping", "ఎదురుగా పోరాడితే పాండవులను గెలవలేను. నిద్రలో ఉన్నప్పుడే కొట్టాలి.",
  "Edhurugaa poraadithe Paandavulanu gelavalenu. Nidhralo unnappude kottaali.", 3, [
    S(f"close-up of {ASH} in the dark, half his face lit by moonlight, a cold decision in his eyes",
      "the decision", "the owl visible on a branch behind him, out of focus", "close-up, 85 mm lens",
      P="one ancient Indian warrior", G=G_RED),
], search="Ashwatthama painting")
B("kripa", "కృపుడిని లేపి తన ప్లాన్ చెప్పాడు. విన్న కృపుడు నోరెళ్లబెట్టాడు.",
  "Krupudini lepi thana plan cheppaadu. Vinna Krupudu norellabettaadu.", 3, [
    S("an old white-bearded Brahmin warrior sitting up from the ground in shock, a young warrior kneeling beside "
      "him whispering", "the uncle hears the plan", "moonlight, the banyan roots", "medium shot, 50 mm lens",
      P="an old Brahmin warrior in his 60s with a white beard and a young warrior, faces in half shadow"),
], search="Mahabharata painting")
B("dharma", "నిద్రపోతున్నవాళ్ళను, ఆయుధం వదిలినవాళ్ళను చంపడం ధర్మం కాదని కృపుడు గట్టిగా చెప్పాడు.",
  "Nidhrapothunnavaallanu, aayudham vadhilinavaallanu champadam dharmam kaadhani Krupudu gattigaa cheppaadu.", 3, [
    S("an old Brahmin warrior raising a warning finger, speaking firmly under the banyan", "the warning",
      "a lamp of fireflies, the young warrior turning away", "medium close-up, 50 mm lens",
      P="an old Brahmin warrior in his 60s with a white beard", label="NOT DHARMA", te="ధర్మం కాదు"),
], search="Kripacharya painting")
B("redspot", "తెల్ల బట్ట మీద ఎర్ర మచ్చలా, ఈ పని నీకు జీవితాంతం మిగిలిపోతుందని హెచ్చరించాడు.",
  "Thella batta meedha erra machchalaa, ee pani neeku jeevithaantham migilipothundhani hechcharinchaadu.", 3,
  scene=DOC("Sauptika Parva, Section V (Kripa)", GAN + " (archive.org, wisdomlib)", "A RED SPOT",
            ["All the Pancalas will sleep tonight, O lord, divesting themselves of armour.",
             "This censurable deed, so impossible in one like thee, will look like a red spot on a white sheet."],
            "This censurable deed, so impossible in one like thee, will look like a red spot on a white sheet."),
  visual="document: Sauptika Parva V, Kripa's warning", search="Mahabharata manuscript")
B("bridge", "అశ్వత్థామ ఒప్పుకోలేదు. పాండవులు ఎప్పుడో ధర్మం అనే వంతెనను తెంపేశారు అన్నాడు.",
  "Ashwatthaama oppukoledhu. Paandavulu eppudo dharmam ane vanthenanu thempesaaru annaadu.", 3, [
    S(f"{ASH} turning his back on the older warriors and yoking his horses to his chariot in the dark",
      "the refusal", "the horses stamping, the banyan behind, a cold wind", "wide shot, 35 mm lens"),
], search="Mahabharata chariot painting")
B("morning", "కృపుడు ఇంకోసారి అడిగాడు. ఈ రాత్రి విశ్రాంతి తీసుకో, తెల్లారాక మేమూ నీతో వస్తాం.",
  "Krupudu inkosaari adigaadu. Ee raathri vishraanthi theesuko, thellaaraaka memoo neetho vasthaam.", 3, [
    S("an old Brahmin warrior holding a young warrior's arm, pleading, beside a chariot under the banyan",
      "one more plea", "the horses already yoked, moonlight", "medium shot, 50 mm lens",
      P="an old Brahmin warrior with a white beard and a young warrior, faces half in shadow"),
], search="Kripacharya painting")
B("howsleep", "ఇంత కోపం మనసులో పెట్టుకుని, నాకు నిద్ర, సుఖం ఎలా వస్తాయి అన్నాడు అశ్వత్థామ.",
  "Intha kopam manasulo pettukuni, naaku nidhra, sukham elaa vasthaayi annaadu Ashwatthaama.", 3, [
    S(f"{ASH} climbing onto his chariot and taking the reins, not looking back", "no sleep for him",
      "dust rising from the wheels, the banyan behind, stars", "low angle, 35 mm lens", P="one ancient Indian "
      "warrior", motion="pan_left"),
], search="chariot night")
B("gate", "అర్ధరాత్రి ముగ్గురూ పాండవుల శిబిరం గేటు దగ్గరకు చేరుకున్నారు.",
  "Ardharaathri mugguroo Paandavula shibiram gaetu dhaggaraku cherukunnaaru.", 3, [
    S("three war chariots stopping in the dark outside the wooden gate of a sleeping war camp", "the gate at midnight",
      "a single torch at the gate, rows of silent tents beyond", "wide shot, 24 mm lens",
      P="three ancient Indian warriors seen from behind", Sx=CAMP, motion="zoom_out"),
    F("night forest", "war camp night painting", "pan_right"),
], search="ancient camp night")
B("guardian", "గేటు దగ్గర భయంకరమైన ఒక భారీ రూపం కాపలా ఉంది. నడుముకు పులిచర్మం, మెడలో పాము.",
  "Gaetu dhaggara bhayankaramaina oka bhaaree roopam kaapalaa undhi. Nadumuku pulicharmam, medalo paamu.", 3, [
    S("a gigantic glowing guardian figure at a camp gate, a tiger skin round the waist, a black deer skin on the "
      "shoulders, a large snake as a sacred thread, many raised weapons", "the guardian at the gate",
      "light pouring from the figure like the moon, the tiny warrior below", "extreme low angle, 20 mm lens",
      P="a giant divine figure, face lost in light", Sx=CAMP, L="a cold silver-white glow from the figure",
      G=G_MYST, cue="పులిచర్మం"),
], search="Shiva painting museum")
B("mahadeva", "ఆ రూపం ఎవరు? అశ్వత్థామ మహాదేవుడి సాయం తీసుకున్నాడని, తర్వాత కృష్ణుడే ధర్మరాజుకు చెప్పాడు.",
  "Aa roopam evaru? Ashwatthaama Mahaadhevudi saayam theesukunnaadani, tharvaatha Krishnude Dharmaraajuku cheppaadu.",
  3, [
    P("Shiva Nataraja Chola bronze"),
    S("an ancient fire altar blazing at a camp gate at night, a warrior kneeling before it with folded hands",
      "seeking Mahadeva's help", "sparks rising, a trident shape in the flames", "medium shot, 50 mm lens",
      P="one ancient Indian warrior seen from behind", Sx=CAMP, L=FIRE, G=G_EPIC, cue="మహాదేవుడి"),
], search="Shiva Nataraja bronze")
B("inside", "కృపుడు, కృతవర్మ గేటు దగ్గరే ఆగారు. అశ్వత్థామ తలుపు లేని చోటు నుంచి లోపలికి దూరాడు.",
  "Krupudu, Kruthavarma gaetu dhaggare aagaaru. Ashwatthaama thalupu leni chotu nunchi lopaliki dhooraadu.", 3, [
    S(f"{ASH} slipping silently through a gap in a wooden palisade into a sleeping camp", "entering where "
      "there was no door", "rows of tents, sleeping guards, a torch burning low", "medium wide shot, 35 mm lens",
      P="one ancient Indian warrior", Sx=CAMP),
], search="ancient camp night")
B("tent", "నేరుగా ధృష్టద్యుమ్నుడి గుడారానికి వెళ్ళాడు. పట్టు పరుపు మీద అతను గాఢ నిద్రలో ఉన్నాడు.",
  "Neraugaa Dhrushtadhyumnudi gudaaraaniki vellaadu. Pattu parupu meedha athanu gaadda nidhralo unnaadu.", 3, [
    S("a young prince asleep on a costly bed with a silk sheet and flower garlands, a dark figure in the tent door",
      "the killer at the door", "brass lamps, incense smoke, flowers on the bed", "wide shot, 24 mm lens",
      P="a sleeping young prince, face turned away, and a dark silhouette", Sx=TENT, W=STILL, L=LAMP, G=G_RED),
], search="Mahabharata painting tent")
B("kick", "కాలితో తన్ని లేపాడు. జుట్టు పట్టుకుని నేల మీదకు ఈడ్చాడు.",
  "Kaalitho thanni lepaadu. Juttu pattukuni nela meedhaku eedchaadu.", 3, [
    S("a struggle in a lamp-lit tent shown only as two shadows on the tent cloth, a lamp falling",
      "the attack in shadows", "a toppled brass lamp, flower petals flying, nothing graphic",
      "wide shot of the tent wall, 35 mm lens", P="two shadows only", Sx=TENT, W=STILL, L=LAMP, G=G_RED),
], search="shadow tent lamp")
B("plea", "ధృష్టద్యుమ్నుడు వేడుకున్నాడు... గురుపుత్రా, కనీసం ఆయుధంతో చంపు.",
  "Dhrushtadhyumnudu vedukunnaadu... Guruputhraa, kaneesam aayudhamtho champu.", 3,
  scene=DOC("Sauptika Parva, Section VIII", GAN + " (archive.org, wisdomlib)", "SLAY ME WITH A WEAPON",
            ["Ashvatthama, O king, awoke with a kick the high-souled prince sleeping trustfully and fearlessly on "
             "his bed.",
             "\"O preceptor's son, slay me with a weapon, do not tarry!\""],
            "O preceptor's son, slay me with a weapon, do not tarry!"),
  reveal=True, visual="document: Sauptika Parva VIII, Dhrishtadyumna's plea", search="Mahabharata manuscript")
B("noweapon", "గురువును చంపినవాడికి ఆయుధం చావు దక్కదని... కాళ్ళతోనే తొక్కి చంపాడు.",
  "Guruvunu champinavaadiki aayudham chaavu dhakkadhani... kaallathone thokki champaadu.", 3, [
    S("an overturned brass lamp on a tent floor, its flame going out, petals scattered", "the end in the tent",
      "smoke curling, a silk sheet on the floor, no body shown", "low close-up, 50 mm lens", P=NOBODY, Sx=TENT,
      W=STILL, L="a dying lamp flame", G=G_RED, motion="zoom_out"),
], search="oil lamp smoke")
B("woke", "అరుపులకు శిబిరం మొత్తం ఉలిక్కిపడి లేచింది. కానీ అప్పటికే లెక్క తప్పింది.",
  "Arupulaku shibiram moththam ulikkipadi lechindhi. Kaani appatike lekka thappindhi.", 3, [
    S("men stumbling out of tents in the dark, half asleep, grabbing for weapons", "the camp wakes too late",
      "torches lit in panic, tent flaps flying", "wide handheld shot, 24 mm lens", P=SOLDIERS, Sx=CAMP),
], search="ancient camp night")
B("sons", "ద్రౌపది ఐదుగురు కొడుకులు బాణాలతో ఎదురు తిరిగారు. అశ్వత్థామ ఒక్కొక్కరినీ చంపేశాడు.",
  "Dhraupadhi aidhuguru kodukulu baanaalatho edhuru thirigaaru. Ashwatthaama okkokkarinee champesaadu.", 3, [
    S("five young archers in a row firing arrows into the dark at a single warrior with a sword and shield",
      "Draupadi's five sons fight back", "arrows streaking, a burning tent behind, no blood",
      "wide shot, 24 mm lens", P="five young ancient Indian princes seen from behind", Sx=CAMP, L=FIRE, G=G_RED,
      label="5 SONS", te="ఐదుగురు కొడుకులు"),
], search="Draupadi painting")
B("gatekill", "బయటికి పారిపోయినవాళ్ళను గేటు దగ్గర కృపుడు, కృతవర్మ ఆపి చంపేశారు.",
  "Bayatiki paaripoyinavaallanu gaetu dhaggara Krupudu, Kruthavarma aapi champesaaru.", 3, [
    S("two chariots blocking a camp gate at night, silhouettes of running men stopping before them",
      "no way out", "torches, smoke, the palisade", "wide shot, 35 mm lens", P="silhouettes only", Sx=CAMP,
      L=FIRE, G=G_RED),
], search="ancient fort gate night")
B("fire", "తర్వాత వాళ్ళిద్దరూ శిబిరానికి మూడు చోట్ల నిప్పు పెట్టారు.",
  "Tharvaatha vaalliddharoo shibiraaniki moodu chotla nippu pettaaru.", 3, [
    S("a whole war camp of cloth tents catching fire in three places at night", "the camp burns",
      "flames racing along tent lines, sparks, black smoke against the stars", "wide high shot, 24 mm lens",
      P="no people visible, only burning tents", Sx=CAMP, L=FIRE, G=G_RED, label="FIRE", v=(
          "a dark sleeping war camp of cloth tents lies under the stars.",
          "fire bursts up in three places at once and races along the lines of tents.",
          "the whole camp glows orange as sparks and black smoke rise into the night sky.",
          "slow aerial drift forward",
          "realistic fire, smoke and cloth; no people visible",
          "roaring fire, crackling, distant shouts")),
    F("fire flames night", "fire night", "zoom_out"),
], search="fire night")
B("yama", "మంటల వెలుగులో, కత్తి పట్టుకుని అశ్వత్థామ యముడిలా తిరిగాడు.",
  "Mantala velugulo, kaththi pattukuni Ashwatthaama yamudilaa thirigaadu.", 3, [
    S(f"{ASH} walking through burning tents with a long sword, his shadow huge on the smoke", "like Yama himself",
      "embers falling, his jewel glowing, nothing graphic", "low angle, 24 mm lens", P="one ancient Indian warrior",
      Sx=CAMP, L=FIRE, G=G_RED, cue="యముడిలా"),
], search="Yama painting")
B("seven", "తెల్లారేసరికి పాండవుల వైపు ఏడుగురే మిగిలారు. ఐదుగురు అన్నదమ్ములు, కృష్ణుడు, సాత్యకి.",
  "Thellaaresariki Paandavula vaipu edugure migilaaru. Aidhuguru annadhammulu, Krishnudu, Saathyaki.", 3,
  scene=CHECK("ఆ రాత్రి తర్వాత", [("ఐదుగురు పాండవులు", True, 2.0), ("కృష్ణుడు, సాత్యకి", True, 3.4),
                                 ("ద్రౌపది కొడుకులు", False, 4.6), ("ధృష్టద్యుమ్నుడు", False, 5.4)]),
  callout="7 vs 3", callout_sub="మిగిలింది ఇంతమందే",
  visual="checklist: seven left alive on the Pandava side", search="Kurukshetra")
B("bus", "అంటే ఒక్క ఆర్టీసీ బస్సులో సగం సీట్లు కూడా నిండనంత మంది.",
  "Ante okka RTC bassulo sagam seetlu kooda nindanantha mandhi.", 3, [
    S("an empty red Indian state transport bus seat row in dim light, only a few seats taken by shadows",
      "how few were left", "worn seats, a dusty window, evening light", "medium shot down the aisle, 35 mm lens",
      P="no clear people, only a few dark shapes", Sx="inside an old Indian state transport bus", W=STILL,
      L="dim evening light through dusty windows", G=G_MYST,
      avoid="logos, readable text, modern faces, English text"),
], search="APSRTC bus")
B("duryo", "ఈ వార్త విన్న దుర్యోధనుడు సంతోషంగా అన్నాడు... స్వర్గంలో కలుద్దాం. అంతే, ప్రాణం వదిలాడు.",
  "Ee vaartha vinna Dhuryodhanudu santhoshamgaa annaadu... swargamlo kaluddhaam. Anthe, praanam vadhilaadu.", 3, [
    S("three warriors kneeling around a fallen king at dawn by a lake, one of them bowing his head",
      "the king dies happy", "first light, a fallen crown, mist on the lake", "wide shot, 35 mm lens",
      Sx="a lakeside on the edge of the battlefield", W=MIST, L=DAWN, G=G_MYST, motion="zoom_out"),
], search="Duryodhana death painting")
B("grass_tease", "కానీ కథ ఇక్కడితో ఆగలేదు. తర్వాతి యుద్ధంలో ఆయుధం... ఒక గడ్డిపరక!",
  "Kaani katha ikkadithho aagaledhu. Tharvaathi yuddhamlo aayudham... oka gaddiparaka!", 3, [
    S("a single blade of kusha grass on wet river sand at dawn, a faint spark at its tip", "the next weapon",
      "dew drops, the river behind out of focus", "macro close-up, 100 mm lens", P=NOBODY, Sx=RIVER, W=MIST,
      L=DAWN, G=G_MYST, label="A BLADE OF GRASS", te="గడ్డిపరక"),
], reveal=True, search="kusha grass")

# ================================================================ 4 THE BLADE OF GRASS
CUR.update(S=RIVER, W=MIST, L=DAWN, G=G_EPIC, P=SAGES)
B("draupadi", "కొడుకుల చావు విని ద్రౌపది ఆమరణ దీక్షకు కూర్చుంది. అశ్వత్థామ తల మీది మణి కావాలంది.",
  "Kodukula chaavu vini Dhraupadhi aamarana dheekshaku koorchundhi. Ashwatthaama thala meedhi mani kaavaalandhi.", 4, [
    S("a grieving queen in a dark red saree sitting still on the ground with her eyes closed, a fast vow",
      "Draupadi's vow", "her hair loose, a cold lamp, five empty bows on a stand behind her", "medium shot, 50 mm lens",
      P="an ancient Indian queen in her 40s seen in profile, face half in shadow", Sx=TENT, W=STILL, L=LAMP,
      G=G_MYST, cue="మణి"),
], search="Draupadi painting")
B("bhima", "భీముడు రథం ఎక్కి బయలుదేరాడు. నకులుడు సారథి. వెనకే కృష్ణుడి రథం వచ్చింది.",
  "Bheemudu ratham ekki bayaludheraadu. Nakuludu saarathi. Venake Krishnudi ratham vachchindhi.", 4, [
    S("two chariots racing across a plain at dawn, the first with a giant warrior aiming a bow", "the chase",
      "dust trails, galloping white horses, a Garuda banner on the second chariot", "wide tracking shot, 24 mm lens",
      P=PANDAVAS, Sx="an open plain at sunrise", W=DUST, L=DAWN, motion="pan_left"),
    F("horses running", "horses galloping India", "pan_right"),
], search="Mahabharata chariot painting")
B("map_ganga", "వాళ్ళు గంగ ఒడ్డుకు చేరుకున్నారు. అక్కడ ఋషుల మధ్య వ్యాసుడు కూర్చుని ఉన్నాడు.",
  "Vaallu Ganga odduku cherukunnaaru. Akkada rushula madhya Vyaasudu koorchuni unnaadu.", 4,
  scene=MAP([(KURU, "Kurukshetra", 0.4), (HAST, "Ganga", 1.4)], [[76.2, 28.6], [78.6, 30.5]],
            [(KURU, HAST, 2.2)]),
  visual="map: Kurukshetra to the Ganga plain", search="Ganga river")
B("ghee", "ఆ ఋషుల పక్కనే, ఒంటికి నెయ్యి పూసుకుని, దర్భ బట్ట కట్టుకుని అశ్వత్థామ కూర్చున్నాడు.",
  "Aa rushula pakkane, ontiki neyyi poosukuni, dharbha batta kattukuni Ashwatthaama koorchunnaadu.", 4, [
    S(f"{ASH} sitting covered in dust among sages on a river bank, wearing a cloth of kusha grass, skin shining "
      "with ghee", "the hunted man among the sages", "a small fire, deer skins, the wide river in mist",
      "medium shot, 50 mm lens", P="ancient Indian sages and one tired warrior", cue="నెయ్యి"),
    F("ganges river morning", "Ganga river dawn", "pan_left"),
], search="Ganga river dawn")
B("wait", "భీముడు బాణం ఎక్కుపెట్టి పరిగెత్తుకొచ్చాడు. ఆగు, ఆగు అని అరిచాడు.",
  "Bheemudu baanam ekkupetti parigeththukochchaadu. Aagu, aagu ani arichaadu.", 4, [
    S("a giant warrior running along a river bank with a drawn bow, sages turning in alarm", "Bhima arrives",
      "wet sand flying, mist, the fire scattering", "low tracking shot, 35 mm lens",
      P="a massive ancient Indian warrior with a beard, seen from the side", label="WAIT!", te="ఆగు!"),
], search="Bhima painting")
B("blade", "చావు దగ్గరపడిందనుకున్న అశ్వత్థామ, ఎడమ చేత్తో ఒక గడ్డిపరక తీసుకున్నాడు.",
  "Chaavu dhaggarapadindhanukunna Ashwatthaama, edama cheththo oka gaddiparaka theesukunnaadu.", 4, [
    S(f"close-up of {ASH}'s left hand picking a single blade of grass from the sand", "the blade of grass",
      "his fingers dusty, the grass trembling, a faint spark beginning", "macro close-up, 100 mm lens",
      P="one ancient Indian warrior's hand", cue="గడ్డిపరక"),
], search="kusha grass")
B("brahmashira", "మంత్రం చదివి దాన్ని బ్రహ్మశిర అస్త్రంగా మార్చాడు. పాండవుల నాశనం కోసం అని వదిలాడు!",
  "Manthram chadhivi dhaanni Brahmashira asthramgaa maarchaadu. Paandavula naasanam kosam ani vadhilaadu!", 4, [
    S(f"{ASH} on the river bank holding up a blade of grass that bursts into a blazing celestial fire",
      "the Brahmashira is born", "fire spiralling up into the sky, sages shielding their faces, the river glowing",
      "low angle, 24 mm lens", P="one ancient Indian warrior and frightened sages", L=DRAMA, G=G_RED,
      label="BRAHMASHIRA", te="బ్రహ్మశిర అస్త్రం", hero=True, v=(
          "a warrior on a misty river bank holds a single blade of grass up in his left hand.",
          "the grass ignites and a column of blazing fire spirals up from it into the sky.",
          "the fire roars outward over the river as sages shield their faces and the water glows orange.",
          "slow push in from a low angle",
          "realistic fire, heat shimmer and mist; the warrior's face and the jewel stay the same",
          "a rising roar, crackling fire, a deep rumble"), frm="still"),
], reveal=True, search="fire sky")
B("threeworlds", "ఆ గడ్డిపరకలోంచి మూడు లోకాలనూ కాల్చేంత మంట పుట్టింది.",
  "Aa gaddiparakalonchi moodu lokaalanoo kaalchentha manta puttindhi.", 4, [
    S("a wall of fire rising from a river bank into the clouds at dawn, the whole sky turning red",
      "fire that could burn three worlds", "birds fleeing, the river boiling with light", "extreme wide shot, 20 mm "
      "lens", P=NOBODY, L=FIRE, G=G_RED, motion="zoom_out"),
], search="fire sky")
B("counter", "కృష్ణుడు వెంటనే అర్జునుడికి చెప్పాడు. ద్రోణుడు నేర్పిన అస్త్రం ఇప్పుడే వేయి.",
  "Krishnudu ventane Arjunudiki cheppaadu. Dhronudu nerpina asthram ippude veyi.", 4, [
    S("a dark-skinned divine charioteer in yellow silk pointing at the fire as an archer prince jumps down from "
      "the chariot with his bow", "use the weapon now", "dust, the red sky, a Garuda banner",
      "medium wide shot, 35 mm lens", P=PANDAVAS, L=FIRE, G=G_RED),
], search="Krishna Arjuna chariot painting")
B("bless", "అస్త్రం వదిలే ముందు అర్జునుడు, గురువు కొడుకుకు కూడా మంచి జరగాలని మనసులో కోరుకున్నాడు.",
  "Asthram vadhile mundhu Arjunudu, guruvu kodukuku kooda manchi jaragaalani manasulo korukunnaadu.", 4, [
    S("an archer prince with his eyes closed, bow lowered, whispering a prayer before he shoots", "Arjuna's blessing",
      "the fire in the sky reflected on his armour, the river mist", "close-up, 85 mm lens",
      P="an ancient Indian archer prince seen in profile, face calm", L=FIRE, G=G_EPIC, label="A BLESSING",
      te="మంచి జరగాలి"),
], search="Arjuna painting")
B("clash", "అర్జునుడు కూడా అదే అస్త్రం వదిలాడు. రెండు మహా అస్త్రాలు గాల్లో ఎదురెదురుగా!",
  "Arjunudu kooda adhe asthram vadhilaadu. Rendu mahaa asthraalu gaallo edhuredhurugaa!", 4, [
    S("two colossal blazing weapons of fire rushing at each other in the sky over a river", "two Brahmashiras meet",
      "shock waves in the clouds, the river below lit gold and red", "extreme wide shot, 20 mm lens", P=NOBODY,
      Sx=SKY, W="burning clouds", L=FIRE, G=G_RED, label="2 WEAPONS", te="రెండు అస్త్రాలు", v=(
          "two columns of celestial fire rise from opposite banks of a misty river.",
          "they rush towards each other across the sky, trailing sparks and smoke.",
          "they stop just short of each other, blazing, as a shock wave ripples through the clouds.",
          "slow wide pan across the sky",
          "realistic fire, smoke and cloud motion",
          "two roars meeting, thunder, wind")),
], search="fire sky clouds")
B("sages", "అప్పుడే వ్యాసుడు, నారదుడు ఆ రెండు అస్త్రాల మధ్యలో నిలబడ్డారు.",
  "Appude Vyaasudu, Naaradhudu aa rendu asthraala madhyalo nilabaddaaru.", 4, [
    S("two ancient sages standing calmly in the air between two walls of fire, hands raised", "the sages step in",
      "their robes blowing, the fire held back by their light", "wide low angle, 24 mm lens",
      P="two ancient Indian sages in their 70s, white and saffron cloth, long beards", Sx=SKY, L=FIRE,
      G=G_EPIC, cue="వ్యాసుడు"),
], search="Narada painting")
B("drought", "వ్యాసుడు ఒక భయంకర నిజం చెప్పాడు. ఈ అస్త్రాలు ఢీకొన్న చోట పన్నెండేళ్ళు వాన పడదు.",
  "Vyaasudu oka bhayankara nijam cheppaadu. Ee asthraalu dheekonna chota pannendellu vaana padadhu.", 4,
  scene=DOC("Sauptika Parva, Section XV", GAN + " (archive.org, wisdomlib)", "TWELVE YEARS, NO RAIN",
            ["That region where the weapon called brahmashira is baffled by another high weapon suffers a drought "
             "for twelve years, for the clouds do not pour a drop of water there for this period."],
            "suffers a drought for twelve years"),
  reveal=True, callout="12 ఏళ్ళు", callout_sub="వాన పడదు",
  visual="document: Sauptika Parva XV, the twelve-year drought", search="drought India")
B("monsoon", "అంటే పన్నెండు వర్షాకాలాలు. పొలాల మీద ఒక్క చుక్క కూడా పడదు.",
  "Ante pannendu varshaakaalaalu. Polaala meedha okka chukka kooda padadhu.", 4, [
    S("cracked dry paddy fields stretching to the horizon under a white sky, a lone farmer looking up",
      "twelve monsoons without rain", "dead stalks, a dry well, a thin cow", "wide shot, 24 mm lens",
      P="an Indian farmer in a dhoti and turban seen from behind", Sx="dry paddy fields of the Indian plains",
      W="hot haze, no clouds", L=SUN, G=G_WARM, label="12 YEARS", te="పన్నెండేళ్ళు"),
    F("dry land drought", "drought India fields", "pan_left"),
], search="drought India fields")
B("withdrew", "అర్జునుడు తన అస్త్రాన్ని వెనక్కి తీసుకున్నాడు. బ్రహ్మచర్యం పాటించేవాడికే అది సాధ్యం.",
  "Arjunudu thana asthraanni venakki theesukunnaadu. Brahmacharyam paatinchevaadike adhi saadhyam.", 4, [
    S("an archer prince lowering his bow as a column of fire shrinks back into the sky and fades",
      "Arjuna takes his weapon back", "calm returning, the sages watching, mist", "medium wide shot, 35 mm lens",
      P=PANDAVAS, L=DAWN, G=G_EPIC, motion="zoom_out"),
], search="Arjuna painting")
B("rule", "బ్రహ్మచర్యం లేనివాడు దాన్ని వెనక్కి లాగబోతే, ఆ అస్త్రం వాడి తలనే నరికేస్తుంది.",
  "Brahmacharyam lenivaadu dhaanni venakki laagabothe, aa asthram vaadi thalane narikesthundhi.", 4, [
    S("a column of fire turning back in the sky like a striking snake", "the rule of the weapon",
      "sparks, the river, a dark silhouette below", "wide low angle, 24 mm lens", P="one silhouette", Sx=SKY,
      L=FIRE, G=G_RED),
], search="fire sky")
B("split", "కానీ అశ్వత్థామ తన అస్త్రాన్ని వెనక్కి తీసుకోలేకపోయాడు. అదే అతని జీవితాన్ని మార్చేసింది.",
  "Kaani Ashwatthaama thana asthraanni venakki theesukolekapoyaadu. Adhe athani jeevithaanni maarchesindhi.", 4,
  scene={"type": "split", "split": {"left": {"search": "Arjuna painting", "label": "ARJUNA: WITHDREW"},
                                    "right": {"search": "Ashwatthama painting", "label": "ASHWATTHAMA: COULD NOT"}}},
  reveal=True, visual="split: Arjuna withdrew, Ashwatthama could not", search="Arjuna painting")
B("excuse", "అశ్వత్థామ చెప్పిన కారణం ఏంటంటే, భీముడి భయంతోనే ఈ అస్త్రం వదిలాను అని.",
  "Ashwatthaama cheppina kaaranam entante, Bheemudi bhayamthone ee asthram vadhilaanu ani.", 4, [
    S(f"{ASH} on his knees in the sand speaking up to a calm sage, sweat and dust on his face", "the excuse",
      "the fire still burning in the sky behind him", "low angle, 50 mm lens", P="one warrior and a sage"),
], search="Vyasa painting")
B("gem_ask", "వ్యాసుడు అడిగాడు. నీ తల మీద ఉన్న మణిని ఇచ్చేయి, ప్రాణం దక్కుతుంది.",
  "Vyaasudu adigaadu. Nee thala meedha unna manini ichcheyi, praanam dhakkuthundhi.", 4, [
    S(f"close-up of the glowing blue-white jewel set in the middle of {ASH}'s forehead", "the gem on his head",
      "dust on his skin, the jewel's light on his eyebrows, the sage's hand pointing", "extreme close-up, 100 mm lens",
      P="one ancient Indian warrior", label="THE GEM", te="మణి"),
], search="gem jewel")
B("gem_worth", "ఈ మణి పాండవుల, కౌరవుల సంపద మొత్తం కంటే విలువైనదని అశ్వత్థామే చెప్పాడు.",
  "Ee mani Paandavula, Kauravula sampadha moththam kante viluvainadhani Ashwatthaame cheppaadu.", 4, [
    S("a glowing gem floating above two huge heaps of gold coins and jewels", "worth more than both kingdoms",
      "gold coins spilling, crowns, pearls, dark background", "medium shot, 50 mm lens", P=NOBODY,
      Sx="a dark treasure vault", W=STILL, L="a glow from the gem only", G=G_EPIC),
], search="gold coins treasure")
B("gem_power", "అది తల మీద ఉంటే ఆయుధాలు, రోగాలు, ఆకలి... ఏదీ దగ్గరికి రాదు.",
  "Adhi thala meedha unte aayudhaalu, rogaalu, aakali... edhee dhaggariki raadhu.", 4,
  scene=CHECK("మణి ఉంటే భయం లేదు", [("ఆయుధాలు", True, 1.0), ("రోగాలు", True, 2.0), ("ఆకలి", True, 2.8)]),
  visual="checklist: what the gem protects from", search="gem jewel")
B("wombs", "మణి ఇస్తాను. కానీ ఈ అస్త్రం మాత్రం పాండవ స్త్రీల గర్భాల మీద పడుతుంది అన్నాడు.",
  "Mani isthaanu. Kaani ee asthram maathram Paandava sthreela garbhaala meedha paduthundhi annaadu.", 4, [
    S(f"{ASH} turning the column of fire away from the warriors and towards a distant city on the horizon",
      "the weapon turned on the unborn", "the fire bending in the sky, sages crying out", "wide low angle, 24 mm lens",
      P="one ancient Indian warrior and sages", L=FIRE, G=G_RED),
], reveal=True, search="fire sky")
B("uttara", "అర్జునుడి కోడలు ఉత్తర గర్భంలోని బిడ్డ మీదకు ఆ అస్త్రం దూసుకెళ్ళింది.",
  "Arjunudi kodalu Uththara garbhamloni bidda meedhaku aa asthram dhoosukellindhi.", 4, [
    S("a young pregnant princess in a palace room clutching her belly as a red glow fills the window",
      "the weapon reaches the unborn child", "silk curtains blowing, lamps flickering, nothing graphic",
      "medium shot, 50 mm lens", P="a young ancient Indian princess in a gold-bordered saree, seen in profile",
      Sx="a palace chamber in ancient Hastinapura", W=STILL, L=FIRE, G=G_RED, cue="ఉత్తర"),
], search="Indian princess painting")
B("nomercy", "ఇప్పుడు కృష్ణుడు మాట్లాడాడు. ఈసారి అతని గొంతులో జాలి లేదు.",
  "Ippudu Krishnudu maatlaadaadu. Eesaari athani gonthulo jaali ledhu.", 4, [
    S("a dark-skinned divine figure in yellow silk with a peacock feather crown standing tall on a river bank, "
      "seen from behind, facing a kneeling warrior", "Krishna turns", "the dying fire in the sky, mist, sages "
      "silent", "over-the-shoulder wide shot, 35 mm lens", P="a divine figure seen only from behind, no face",
      L=DRAMA, G=G_MYST),
    P("Krishna painting Cleveland Museum", "zoom_out"),
], search="Krishna painting Cleveland Museum")

# ================================================================ 5 THE CURSE
CUR.update(S=RIVER, W=MIST, L=DRAMA, G=G_MYST, P=SAGES)
B("revive", "ఆ బిడ్డ చనిపోతాడు. కానీ నేను మళ్ళీ బతికిస్తాను. అతనే పరీక్షిత్తు.",
  "Aa bidda chanipothaadu. Kaani nenu mallee bathikisthaanu. Athane Pareekshiththu.", 5, [
    S("a newborn baby glowing softly in a cradle as golden light pours in through a palace window",
      "the child who will live again", "lamps relit, flower petals, a peacock feather on the cradle",
      "medium close-up, 50 mm lens", P=NOBODY, Sx="a palace chamber in ancient Hastinapura", W=STILL,
      L="soft golden divine light", G=G_WARM, label="PARIKSHIT"),
], search="baby cradle India")
B("sixty", "అరవై ఏళ్ళు ఈ భూమిని ఏలుతాడు... నీ కళ్ళ ముందే.",
  "Aravai ellu ee bhoomini eluthaadu... nee kalla mundhe.", 5, [
    S("an ancient Indian king on a lion throne in a great court, seen from far away", "sixty years of rule",
      "courtiers bowing, banners, sunlight through pillars", "wide shot, 24 mm lens",
      P="an ancient Indian king and courtiers, no clear faces", Sx="a great royal court of ancient Hastinapura",
      W=STILL, L=GOLD, G=G_WARM, label="60 YEARS", te="అరవై ఏళ్ళు"),
], search="Indian king court painting")
B("eyes", "అంటే శత్రువుల వంశం మళ్ళీ పెరగడం, అశ్వత్థామ కళ్ళారా చూస్తూ బతకాలి.",
  "Ante shathruvula vamsham mallee peragadam, Ashwatthaama kallaaraa choosthoo bathakaali.", 5, [
    S(f"{ASH} as a ragged wanderer watching from a far hilltop as a royal procession with banners passes below",
      "watching his enemies' line grow", "dust, elephants with parasols, music far away", "wide shot from behind "
      "him, 35 mm lens", P="one ragged wanderer seen from behind", Sx="a hill above an ancient royal road",
      W=DUST, L=GOLD, G=G_MYST),
], search="Indian royal procession painting")
B("sin", "తర్వాత ఆ శాపం వచ్చింది. పిల్లల్ని చంపినవాడా, నీ పాపం ఫలితం నువ్వే అనుభవించాలి.",
  "Tharvaatha aa shaapam vachchindhi. Pillalni champinavaadaa, nee paapam phalitham nuvve anubhavinchaali.", 5, [
    S(f"{ASH} kneeling on wet sand, head bowed, as a shadow of a tall divine figure falls over him",
      "the curse begins", "mist, the jewel on his forehead dimming", "high angle, 35 mm lens",
      P="one ancient Indian warrior", G=G_RED),
], search="Ashwatthama painting")
B("curse3000", "అశ్వత్థామకి కృష్ణుడి శాపం ఇదే. మూడు వేల సంవత్సరాలు, నువ్వు ఈ భూమి మీద తిరుగుతూనే ఉంటావు.",
  "Ashwatthaamaki Krishnudi shaapam idhe. Moodu vela samvathsaraalu, nuvvu ee bhoomi meedha thiruguthoone untaavu.", 5,
  scene=DOC("Sauptika Parva, Section XVI (Krishna)", GAN + " (archive.org, wisdomlib)", "FOR 3,000 YEARS",
            ["For 3,000 years thou shalt wander over this earth, without a companion and without being able to talk "
             "with anyone.",
             "The stench of pus and blood shall emanate from thee, and inaccessible forests and dreary moors shall "
             "be thy abode!"],
            "For 3,000 years thou shalt wander over this earth"),
  reveal=True, callout="3,000 ఏళ్ళు", callout_sub="కృష్ణుడి శాపం, సౌప్తిక పర్వం",
  visual="document: Sauptika Parva XVI, the curse", search="Mahabharata manuscript")
B("alone", "తోడుగా ఎవరూ ఉండరు. ఎవరితోనూ మాట్లాడలేవు. మనుషుల మధ్య నీకు చోటు ఉండదు.",
  "Thodugaa evaroo undaru. Evarithonoo maatlaadalevu. Manushula madhya neeku chotu undadhu.", 5, [
    S(f"{ASH} standing at the edge of a village at night, villagers' doors closing one by one",
      "no place among men", "lamps going out in windows, a dog barking, empty lane", "wide shot, 35 mm lens",
      P="one lonely warrior and closing doors", Sx="an ancient Indian village lane at night", W=NIGHT, L=MOON,
      G=G_MYST, label="ALONE", te="ఒంటరి"),
], search="Indian village night")
B("stench", "నీ ఒంటి నుంచి చీము, రక్తం కంపు వస్తుంది. రోగాలన్నీ నీ మీదే.",
  "Nee onti nunchi cheemu, raktham kampu vasthundhi. Rogaalannee nee meedhe.", 5, [
    S(f"{ASH} as a ragged wanderer wrapping a cloth around his forehead where the jewel was, flies in the air",
      "the body that carries every disease", "torn bandages, a dark forest, no wounds shown in detail",
      "medium shot, 50 mm lens", P="one ragged ancient Indian wanderer, face half hidden", Sx=WILD, W="humid haze",
      L=MOON, G=G_MYST),
], search="forest night India")
B("forests", "దట్టమైన అడవులు, బీడు నేలలే నీ ఇల్లు అని కృష్ణుడు తేల్చి చెప్పాడు.",
  "Dhattamaina adavulu, beedu nelale nee illu ani Krishnudu thelchi cheppaadu.", 5, [
    F("forest fog", "dark forest India", "pan_left"),
    S("an endless dark forest under a grey sky, a single figure tiny among the trees", "a home of forests and moors",
      "fog, dead trees, a dry moor beyond", "extreme wide shot, 20 mm lens", P="one tiny distant figure", Sx=WILD,
      W="thick fog", L=MOON, G=G_MYST, motion="zoom_out"),
], search="dark forest India")
B("generations", "మూడు వేల ఏళ్ళు అంటే... దాదాపు వంద తరాలు పుట్టి గిట్టేంత కాలం.",
  "Moodu vela ellu ante... dhaadhaapu vandha tharaalu putti gittentha kaalam.", 5, [
    S("a long line of oil lamps in the dark, each one a generation, stretching to the horizon", "a hundred "
      "generations", "the lamps fading far away, a lone shadow walking past them", "low wide shot, 24 mm lens",
      P="one tiny figure walking", Sx="a dark plain at night", W=NIGHT, L="only lamp light", G=G_WARM,
      label="100 GENERATIONS", te="వంద తరాలు"),
], search="diya lamps row")
B("vyasa_ok", "వ్యాసుడు కూడా ఈ శాపానికి ఒప్పుకున్నాడు. కృష్ణుడి మాట పక్కాగా జరుగుతుందన్నాడు.",
  "Vyaasudu kooda ee shaapaaniki oppukunnaadu. Krishnudi maata pakkaagaa jaruguthundhannaadu.", 5,
  scene=DOC("Sauptika Parva, Section XVI (Vyasa)", GAN + " (archive.org, wisdomlib)", "VYASA AGREES",
            ["Since, disregarding us, thou hast perpetrated this exceedingly cruel act ... those excellent words "
             "that Devaki's son has said, will, without doubt, be realised in thy case"],
            "those excellent words that Devaki's son has said, will, without doubt, be realised in thy case"),
  visual="document: Sauptika Parva XVI, Vyasa confirms the curse", search="Vyasa painting")
B("reply", "అశ్వత్థామ ఒక్కటే అన్నాడు. మహర్షీ, మనుషుల్లో నీతోనే నేను బతుకుతాను.",
  "Ashwatthaama okkate annaadu. Maharshee, manushullo neethone nenu bathukuthaanu.", 5, [
    S(f"{ASH} bowing his head before an old sage on the river bank, his hand on the jewel", "his last words there",
      "mist, the sage's hand raised, others watching", "medium close-up, 50 mm lens", P="one warrior and a sage"),
], search="Vyasa painting")
B("walk", "అశ్వత్థామ మణిని ఇచ్చేసి, అందరి కళ్ళ ముందే ఒంటరిగా అడవిలోకి నడిచి వెళ్ళిపోయాడు.",
  "Ashwatthaama manini ichchesi, andhari kalla mundhe ontarigaa adaviloki nadichi vellipoyaadu.", 5, [
    S(f"{ASH} walking away alone into a dark forest from a misty river bank, without the jewel on his forehead",
      "the walk into the curse", "sages and warriors watching from behind, mist swallowing him", "wide shot from "
      "behind the watchers, 35 mm lens", P="one warrior walking away, others seen from behind", L=DAWN, G=G_MYST,
      hero=True, v=(
          "a warrior hands a glowing jewel to a sage on a misty river bank and turns away.",
          "he walks alone towards a dark forest as the others watch in silence.",
          "the mist closes around him and he disappears between the trees.",
          "slow pull back from behind the watchers",
          "realistic mist, cloth and footsteps on sand; his figure stays the same",
          "wind, river water, a single crow"), frm="still"),
], reveal=True, search="forest mist")
B("toDraupadi", "భీముడు ఆ మణిని ద్రౌపదికి ఇచ్చాడు. హంతకుడు ఓడిపోయాడు, లేచి నిలబడు అన్నాడు.",
  "Bheemudu aa manini Dhraupadhiki ichchaadu. Hanthakudu odipoyaadu, lechi nilabadu annaadu.", 5, [
    S("a giant warrior holding out a glowing jewel to a grieving queen seated on the ground", "the gem reaches "
      "Draupadi", "a tent with lamps, warriors around in silence", "medium shot, 50 mm lens",
      P="an ancient Indian queen in a red saree and a massive bearded warrior, faces in soft shadow", Sx=TENT,
      W=STILL, L=LAMP, G=G_WARM),
], search="Draupadi painting")
B("fame", "భీముడు అన్నాడు... అతని కీర్తి పోయింది. మిగిలింది శరీరం ఒక్కటే.",
  "Bheemudu annaadu... athani keerthi poyindhi. Migilindhi shareeram okkate.", 5, [
    S("an empty sword belt and a broken bow lying on river sand", "only the body remains",
      "footprints leading away into mist", "top-down shot, 35 mm lens", P=NOBODY, Sx=RIVER, L=DAWN, G=G_MYST),
], search="broken bow")
B("respect", "కానీ ద్రౌపది అంది... గురువు కొడుకు గురువుతో సమానం. ఈ మణి రాజు తల మీద ఉండాలి.",
  "Kaani Dhraupadhi andhi... guruvu koduku guruvutho samaanam. Ee mani raaju thala meedha undaali.", 5, [
    S("a queen gently pushing a glowing jewel back towards a calm king", "the gem as a gift from the teacher",
      "lamps, a crown on a stand, folded hands", "close-up on hands and the jewel, 85 mm lens",
      P="an ancient Indian queen and king, faces out of frame", Sx=TENT, W=STILL, L=LAMP, G=G_WARM),
], search="jewel painting")
B("yudhi_gem", "ఆమె కోరిక మేరకు ధర్మరాజు ఆ మణిని తన తల మీద పెట్టుకున్నాడు.",
  "Aame korika meraku Dharmaraaju aa manini thana thala meedha pettukunnaadu.", 5,
  scene=DOC("Sauptika Parva, Section XVI", GAN + " (archive.org, wisdomlib)", "THE GEM ON THE KING",
            ["The preceptor's son is worthy of my reverence as the preceptor himself. Let the king bind this gem on "
             "his head, O Bharata!",
             "The king then, taking that gem, placed it on his head, at the desire of Draupadi and regarding it as a "
             "gift from the preceptor."],
            "The king then, taking that gem, placed it on his head"),
  visual="document: Sauptika Parva XVI, the gem on Yudhishthira's head", search="Mahabharata manuscript")
B("owl_end", "ఒక్క మాటలో చెప్పాలంటే, గుడ్లగూబ పాఠం గెలుపు ఇవ్వలేదు. శాపం ఇచ్చింది.",
  "Okka maatalo cheppaalante, gudlagooba paatam gelupu ivvaledhu. Shaapam ichchindhi.", 5, [
    S("an owl on a bare branch at dawn, a single black feather falling below it", "the owl's lesson ends",
      "mist, the empty banyan, first light", "medium shot, 85 mm lens", P=NOBODY, Sx=FOREST, W=MIST, L=DAWN,
      G=G_MYST, motion="zoom_out"),
], search="owl dawn")

# ================================================================ 6 IS HE STILL ALIVE?
CUR.update(S=FORT, W=CLEAR, L=GOLD, G=G_MYST, P=NOBODY)
B("back", "ఇప్పుడు మొదట్లో చెప్పిన సంఖ్యకు వద్దాం. మూడు వేలు.",
  "Ippudu modhatlo cheppina sankhyaku vaddhaam. Moodu velu.", 6, [
    S("the number of the curse glowing gold on an old palm leaf, everything else dark", "the number again",
      "lamp light, dust in the air", "macro close-up, 100 mm lens", Sx=TEXT, W=STILL, L=LAMP, label="3000"),
], search="palm leaf manuscript")
B("not_forever", "వ్యాసుడి గ్రంథంలో కృష్ణుడు చెప్పింది మూడు వేల సంవత్సరాలు. ఎప్పటికీ కాదు.",
  "Vyaasudi granthamlo Krishnudu cheppindhi moodu vela samvathsaraalu. Eppatikee kaadhu.", 6, [
    S("an hourglass of golden sand standing on an old manuscript, the sand running out", "not forever",
      "lamp light, a palm leaf with one glowing line", "close-up, 85 mm lens", Sx=TEXT, W=STILL, L=LAMP,
      label="NOT FOREVER", te="ఎప్పటికీ కాదు"),
], reveal=True, search="palm leaf manuscript")
B("kaliyuga", "కలియుగం అంతం దాకా బతికే ఉంటాడనే మాట... ఆ శాపం వాక్యాల్లో లేదు.",
  "Kaliyugam antham dhaakaa bathike untaadane maata... aa shaapam vaakyaallo ledhu.", 6, [
    S("a scholar's finger running down an old printed translation page by lamp light, stopping at a blank margin",
      "checking the text", "an old printed English book, a brass lamp, reading glasses", "top-down close-up, 50 mm "
      "lens", P="only an old scholar's hand", Sx=TEXT, W=STILL, L=LAMP),
], search="old book reading lamp")
B("witness", "ఇంకో విషయం, శాపం ఇచ్చింది కృష్ణుడు, సాక్షి వ్యాసుడు. ఇద్దరి లెక్కా మూడు వేలే.",
  "Inko vishayam, shaapam ichchindhi Krishnudu, saakshi Vyaasudu. Iddhari lekkaa moodu vele.", 6, [
    S("two old palm leaves side by side under a lamp, the same number glowing gold on both", "two voices, one "
      "number", "a brass lamp, dust in the beam", "top-down close-up, 50 mm lens", P=NOBODY, Sx=TEXT, W=STILL,
      L=LAMP, G=G_MYST),
], search="palm leaf manuscript")
B("belief_vs", "ఇంకా బతికే ఉన్నాడనేది ప్రజల నమ్మకం. గ్రంథంలోని ఆ శ్లోకం చెప్పిన మాట కాదు.",
  "Inkaa bathike unnaadanedhi prajala nammakam. Granthamloni aa shlokam cheppina maata kaadhu.", 6,
  scene={"type": "split", "split": {"left": {"search": "Asirgarh fort", "label": "BELIEF"},
                                    "right": {"search": "Mahabharata manuscript", "label": "THE TEXT: 3,000 YEARS"}}},
  visual="split: the belief vs the text", search="Asirgarh fort")
B("map_asir", "అందుకే మనం మొదలుపెట్టిన అసీర్‌గఢ్ కోట దగ్గరకు మళ్ళీ వెళ్దాం.",
  "Andhuke manam modhalupettina Aseergarh kota dhaggaraku mallee veldhaam.", 6,
  scene=MAP([(KURU, "Kurukshetra", 0.4), (BHOP, "Bhopal", 1.2), (ASIR, "Asirgarh", 2.0)],
            [[74.5, 20.5], [79.5, 30.8]], [(KURU, ASIR, 2.6)]),
  visual="map: Kurukshetra to Asirgarh", search="Asirgarh fort")
B("asir_temple", "కోటలోని శివాలయానికి అశ్వత్థామ పూజకు వస్తాడని అక్కడి వాళ్ళ నమ్మకం.",
  "Kotaloni Shivaalayaaniki Ashwatthaama poojaku vasthaadani akkadi vaalla nammakam.", 6, [
    P("Asirgarh fort"),
    S("a small old stone Shiva temple inside massive fort walls at golden hour, a lingam with white flowers seen "
      "through the door", "the temple of the legend", "pigeons on the walls, a bell, worn stone steps",
      "wide shot, 24 mm lens", cue="శివాలయానికి"),
], search="Asirgarh fort")
B("kalki2", "కల్కి సినిమాలో ఎనిమిది అడుగుల అశ్వత్థామ కూడా ఆ నమ్మకం నుంచే పుట్టాడు.",
  "Kalki cinemalo enimidhi adugula Ashwatthaama kooda aa nammakam nunche puttaadu.", 6, [
    S("a giant hooded figure eight feet tall standing in a ruined futuristic desert city, seen from far behind",
      "an old belief in a new story", "sand storms, broken towers, a glowing staff, no face visible",
      "extreme wide shot from behind, 24 mm lens", P="one giant hooded figure seen only from behind, no face",
      Sx="a ruined desert city of the far future", W=DUST, L=GOLD, G=G_WARM,
      avoid="any actor's face, film costumes copied from a film, logos, English text"),
], search="desert ruins")
B("noproof", "కానీ నిజం చెప్పాలంటే, ఆ పూలు పెట్టేది అశ్వత్థామే అని చూపే ఒక్క ప్రూఫ్ కూడా లేదు.",
  "Kaani nijam cheppaalante, aa poolu pettedhi Ashwatthaame ani choope okka proof kooda ledhu.", 6, [
    S("fresh white flowers on a black stone lingam in an empty shrine at dawn, a bell rope still swinging",
      "flowers with no visible hand", "dew, a lamp, footprints on the dusty floor that fade out",
      "close-up, 85 mm lens", L=DAWN, cue="ప్రూఫ్"),
], search="Shiva lingam flowers")
B("two_warriors", "ఇప్పుడు ఒక్కసారి ఊహించండి. ఒకే రోజు, ఇద్దరు యోధులు, ఒకే అస్త్రం వదిలారు.",
  "Ippudu okkasaari oohinchandi. Oke roju, iddharu yodhulu, oke asthram vadhilaaru.", 6, [
    S("two archers on opposite river banks in silhouette, two weapons of fire in the sky between them",
      "two warriors, one weapon", "mist, the sages tiny in the middle", "extreme wide shot, 20 mm lens",
      P="two silhouettes", Sx=RIVER, W=MIST, L=FIRE, G=G_EPIC),
], search="river silhouette dawn")
B("pair", "ఒకరు లోకం కోసం దాన్ని వెనక్కి తీసుకున్నారు. మరొకరు పుట్టని బిడ్డ మీదకు తిప్పారు.",
  "Okaru lokam kosam dhaanni venakki theesukunnaaru. Marokaru puttani bidda meedhaku thippaaru.", 6, [
    S("one column of fire fading into calm blue sky on the left, another bending away red on the right",
      "two choices", "the river dividing the frame", "wide symmetrical shot, 24 mm lens", Sx=SKY, W=MIST,
      L=FIRE, G=G_EPIC),
], search="sky fire clouds")
B("difference", "తేడా బలం కాదు. తేడా... కోపాన్ని ఆపుకోగలగడం.",
  "Thedaa balam kaadhu. Thedaa... kopaanni aapukogalagadam.", 6, [
    S("a bow laid down on river sand at sunrise, its string loose", "the moral", "calm water, mist lifting, a "
      "single lotus floating", "low close-up, 35 mm lens", Sx=RIVER, W=MIST, L=DAWN, G=G_WARM,
      label="CONTROL", te="కోపం ఆపుకో"),
], reveal=True, search="bow arrow river")
B("callback", "పిండినీళ్ళకే మురిసిపోయిన ఆ చిన్న పిల్లాడు... చివరికి ఒంటరి శాపంగా మిగిలిపోయాడు.",
  "Pindineellake murisipoyina aa chinna pillaadu... chivariki ontari shaapamgaa migilipoyaadu.", 6, [
    S("a small clay cup lying on its side in the dust where a child once danced, the empty courtyard at dusk",
      "the boy and the cup, at the end", "long shadows, a forgotten toy cart, wind", "low close-up, 50 mm lens",
      Sx=HUT, W=DUST, L=GOLD, G=G_WARM, motion="zoom_out"),
    F("sunset india village", "Indian village sunset", "zoom_out"),
], search="Indian village sunset")
B("question", "మీరైతే ఏం చేసేవాళ్ళు? మూడు వేల ఏళ్ళ శాపం న్యాయమేనా? కామెంట్‌లో చెప్పండి.",
  "Meeraithe em chesevaallu? Moodu vela ella shaapam nyaayamenaa? Comment lo cheppandi.", 6, [
    S("the ruined hill fort at night under the Milky Way, a single lamp burning at the small temple door",
      "the open question", "stars, the dark walls, the lamp glow", "static wide shot, 20 mm lens", W=NIGHT,
      L="starlight and warm lamp glow", G="deep blue night with warm lights", motion="zoom_out"),
], search="Asirgarh fort")
B("subscribe", "పురాణాలు దాచిన ఇలాంటి అసలు కథల కోసం సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Puraanaalu dhaachina ilaanti asalu kathala kosam subscribe chesukondi.", 6, [
    S("a cloaked figure seen far away on a hilltop at dawn, walking on alone towards the sunrise", "the wanderer "
      "walks on", "mist in the valleys, birds, golden light", "extreme wide shot, 20 mm lens",
      P="one tiny figure seen from behind", Sx=WILD, W=MIST, L=DAWN, G=G_WARM, motion="zoom_out"),
], search="sunrise hills India")

# more real archive photos (owner 2026-12-18: ~40% real): a second, real shot on AI-only beats (never a real person)
PHOTO2 = {
    "name": "Ashwatthama sculpture", "number": "palm leaf manuscript Sanskrit", "why": "Mahabharata painting museum",
    "milk_hook": "Indian village hut", "neigh": "Indian miniature painting horse", "voice": "Indian village dawn",
    "poor": "Indian clay pots", "richkids": "Indian village painting cows", "cried": "Indian cow calf village",
    "ricewater": "rice flour", "dance": "Indian village children", "vow": "Drona painting", "love_end":
    "Kurukshetra Jyotisar", "plan": "Krishna Arjuna chariot painting", "asked": "Mahabharata painting Met Museum",
    "truthful": "Yudhishthira painting", "fingers": "Konark chariot wheel", "laiddown": "Mahabharata manuscript "
    "illustration", "seized": "Mahabharata battle painting", "beheaded": "Mahabharata painting British Museum",
    "redeyes": "Mahabharata warrior painting", "laydown": "Mahabharata army painting", "bhima_no": "Bhima painting",
    "thighs": "Duryodhana Bhima painting", "commander": "kalash water pot", "nosleep": "banyan tree night",
    "crows": "crows tree India", "killed": "owl Indian painting", "sleeping": "night forest India", "kripa":
    "Kripacharya", "dharma": "Mahabharata painting court", "bridge": "Mahabharata chariot painting", "morning":
    "Mahabharata painting night", "gate": "ancient Indian fort gate", "inside": "army camp tents painting",
    "tent": "Indian tent miniature painting", "kick": "oil lamp", "sons": "Draupadi painting", "gatekill":
    "ancient fort gate India", "yama": "Yama painting museum", "duryo": "Duryodhana painting", "grass_tease":
    "kusha grass", "draupadi": "Draupadi painting museum", "wait": "Ganga river bank", "blade": "darbha grass",
    "threeworlds": "Ganga sunrise", "counter": "Krishna Arjuna painting", "bless": "Arjuna painting museum",
    "clash": "Mahabharata painting Brahmastra", "sages": "Narada painting", "withdrew": "Arjuna bow painting",
    "rule": "Mahabharata painting", "excuse": "Vyasa painting", "gem_ask": "gemstone", "gem_worth": "gold coins",
    "wombs": "Mahabharata painting fire", "uttara": "Indian princess miniature painting", "revive":
    "Parikshit painting", "sixty": "Indian king court miniature painting", "sin": "Krishna painting", "alone":
    "Indian village night", "stench": "dark forest", "generations": "diya lamps", "vyasa_ok": "Vyasa painting",
    "reply": "Vyasa Ganesha painting", "fame": "Bhima painting", "respect": "Draupadi painting", "owl_end":
    "owl India", "back": "palm leaf manuscript", "not_forever": "hourglass", "kaliyuga": "old book",
    "kalki2": "desert ruins India", "noproof": "Shiva lingam flowers", "two_warriors": "Ganga river dawn",
    "pair": "sky clouds sunset", "difference": "bow arrow", "question": "Asirgarh fort", "subscribe":
    "sunrise hills India",
}
for key, q in PHOTO2.items():
    b = beats[K[key]]
    if b.get("shots") and len(b["shots"]) < 2:
        b["shots"].append(P(q, "pan_left"))

# ---------------------------------------------------------------- proof table
AR1 = "https://archive.org/details/mahabharata-book-1"
AR7 = "https://archive.org/details/mahabharata-book-seven"
AR8 = "https://archive.org/details/mahabharata-books-eight-eleven"
WM = "https://www.wisdomlib.org/hinduism/book/the-mahabharata-mohan/d/doc{}.html"
WM_ADI131, WM_ADI133 = WM.format(4124), WM.format(4126)
WM_DR191, WM_DR194, WM_DR197 = WM.format(493179), WM.format(493182), WM.format(493185)
WM_SH65 = WM.format(825901)
WM_S = {n: WM.format(825906 + n) for n in range(1, 19)}   # Sauptika Parva sections 1-18
SCROLL = "https://scroll.in/reel/1069700/kalki-2898-ad-review-low-returns-from-a-derivative-futuristic-film"


def C(claim, keys, status, sources, quote):
    return {"claim": claim, "beats": [K[k] for k in keys], "status": status, "sources": sources, "quote": quote}


claims = [
    C("Local legend: Ashwatthama comes to worship Shiva at the temple in Asirgarh fort (Burhanpur, Madhya Pradesh).",
      ["fort", "belief", "name", "govsite", "asir_temple", "noproof", "map_asir"], "legend", [BURHANPUR],
      "However, legends associated with the Shiva temple located here link the fort to the period of the epic "
      "Mahabharata. It is believed that Ashwatthama (a character mentioned in the Mahabharata) came here to worship "
      "Lord Shiva."),
    C("Popular belief that Ashwatthama still wanders the earth; the film Kalki 2898 AD begins with his fate, shows an "
      "eight-foot Ashwatthama, and promises a Part Two.",
      ["cursed", "kalki", "belief_vs", "kalki2"], "legend", [SCROLL, BURHANPUR],
      "Kalki 2898 AD begins with the fate of the warrior Ashwatthama from the Mahabharata. ... The eight foot-high "
      "Ashwatthama towers over Bhairava ... the promise (or threat?) of Part Two."),
    C("Ashwatthama is the son of Drona and Kripi; at birth he neighed like the celestial horse Uchchaihshravas and a "
      "voice from the sky named him Ashwatthama, 'the horse-voiced'.",
      ["parents", "neigh", "uchchai", "voice", "meaning"], "fact", [AR1, WM_ADI131, WM_DR197],
      "And as soon as Aswatthaman was born, he neighed like the (celestial) steed Ucchaihsravas. ... The child "
      "shall, therefore, be known by the name of Aswatthaman, (the horse-voiced)."),
    C("Drona tells Bhishma that the boy Ashwatthama cried on seeing rich men's sons drink milk; Drona wandered for a "
      "milch cow and failed; playmates gave the boy water mixed with powdered rice, he danced believing it was milk, "
      "and people mocked the 'indigent Drona'; Drona resolved never to be anyone's servant for wealth.",
      ["milk_hook", "poor", "richkids", "cried", "wander", "ricewater", "dance", "mocked", "droname", "vow",
       "callback"], "fact", [AR1, WM_ADI133],
      "Some of my son's playmates gave him water mixed with powdered rice. Drinking this, the poor boy, was deceived "
      "into the belief that he had taken milk, and began to dance in joy, saying, 'O, I have taken milk.'"),
    C("Drona imparted all the celestial weapons to his son Ashwatthama.", ["weapons"], "fact", [AR7, WM.format(493183)],
      "The high-souled Drona, having obtained the science of weapons from Rama have imparted (a knowledge of) all "
      "the celestial weapons unto his son"),
    C("Drona Parva: on Krishna's counsel, after Bhima killed an elephant named Ashwatthama belonging to the Malava "
      "chief Indravarman, Drona asked Yudhishthira (reputed truthful in the three worlds), who said distinctly that "
      "Ashwatthama was dead and added 'elephant' indistinctly; his chariot, which had stayed four fingers above the "
      "earth, touched the ground.",
      ["plan", "elephant", "hill", "asked", "truthful", "halflie", "doc_lie", "fingers", "touched", "love_end"],
      "fact", [AR7, WM_DR191, WM_DR194],
      "Yudhishthira distinctly said that Asvatthaman was dead, adding indistinctly the world elephant (after the "
      "name), Before this, Yudhishthira's car had stayed at a height of four fingers' breadth from the surface of "
      "the earth"),
    C("Drona abandoned his weapons and sat in praya; Dhrishtadyumna seized his head with his left hand and cut it "
      "off while Arjuna ran shouting not to slay the preceptor but bring him alive.",
      ["laiddown", "seized", "arjuna", "beheaded"], "fact", [AR7, WM_DR194],
      "Drona ... abandoned all his celestial weapons and sat in Praya on the field of battle. Then Prishata's son, "
      "seizing Drona's head with his left hand ... cut off that head. ... 'O thou that art acquainted with the ways "
      "of morality, do not slay the preceptor but bring him alive.'"),
    C("Hearing of his father's unrighteous slaying, Ashwatthama blazed with wrath, ground his teeth, breathed like a "
      "snake, and his eyes became red as blood.", ["redeyes", "snake"], "fact", [AR7, WM_DR194],
      "As he squeezed his hands and ground his teeth, and breathed like a snake, his eyes became red as blood."),
    C("After Drona's death Ashwatthama released the Narayana weapon; Krishna told the troops to lay down their "
      "weapons and alight, since it would not slay the weaponless; Bhima refused until Krishna and Arjuna dragged "
      "him down, and the weapon was pacified.", ["narayana", "laydown", "weaponless", "bhima_no", "dragged",
                                                 "failed1"], "fact", [AR7, WM.format(493188), WM.format(493189)],
      "Speedily lay down your weapons, all of you, and alight from your vehicles. ... If you stand weaponless on the "
      "earth, this weapon will not slay you. ... When, however, he was dragged down from his car and made to lay "
      "aside his weapons, the Narayana weapon ... became pacified."),
    C("Duryodhana, lying with broken thighs, had Kripa install Ashwatthama as commander with a vessel of water; on the "
      "Kaurava side only three were left: Ashwatthama, Kripa and Kritavarma.",
      ["war", "thighs", "three", "commander", "noarmy"], "fact", [AR8, WM_SH65, WM_S[9]],
      "Kripa, the son of Saradwat, installed Drona's son as generalissimo, at the king's command! ... on our side, "
      "we three are myself and Kripa and Kritavarma!"),
    C("Sauptika Parva I: under a giant banyan, while the others slept, Ashwatthama watched an owl with green eyes "
      "kill the sleeping crows and said, 'This owl teaches me a lesson in battle.'",
      ["east", "banyan", "nosleep", "crows", "owl", "garuda", "killed", "lesson", "sleeping", "owl_end"], "fact",
      [AR8, WM_S[1]],
      "As, however, those birds were sleeping securely on every side, Ashvatthama beheld an owl of terrible aspect "
      "... He said unto himself, \"This owl teaches me a lesson in battle.\""),
    C("Kripa warned that killing sleeping men would look like a red spot on a white sheet; Ashwatthama replied that "
      "the Pandavas had already broken the bridge of righteousness.",
      ["kripa", "dharma", "redspot", "bridge", "morning", "howsleep"], "fact",
      [AR8, WM_S[4], WM_S[5]],
      "This censurable deed, so impossible in one like you, will look like a red spot on a white sheet. ... The "
      "Pandavas, however, have before this broken the bridge of righteousness"),
    C("At the camp gate a gigantic being in a tiger skin with a snake for a sacred thread stood guard; Krishna later "
      "told Yudhishthira that Ashwatthama had sought the aid of Mahadeva.",
      ["gate", "guardian", "mahadeva"], "fact", [AR8, WM_S[6], WM_S[17]],
      "Round his loins was a tiger-skin dripping with blood ... He had for his sacred thread a large snake. ... "
      "Verily, Drona's son had sought the aid of that highest of all the gods, the eternal Mahadeva."),
    C("Kripa and Kritavarma waited at the gate; Ashwatthama entered where there was no door, woke the sleeping "
      "Dhrishtadyumna with a kick, dragged him by the hair, refused his plea to be slain with a weapon and killed him "
      "with kicks.", ["inside", "tent", "kick", "plea", "noweapon"], "fact", [AR8, WM_S[8]],
      "\"O preceptor's son, slay me with a weapon, do not tarry!\" ... \"there is no region for those that slay "
      "their preceptors. For this ... thou deservest not to be slain with any weapon!\""),
    C("Draupadi's sons fought back and were slain; those who fled were killed by Kripa and Kritavarma at the gate, "
      "who set fire to the camp in three places; Ashwatthama roamed the camp like Yama.",
      ["woke", "sons", "gatekill", "fire", "yama", "why"], "fact", [AR8, WM_S[8]],
      "Those men that sought to fly away from their camp for saving their lives, were slain by Kritavarma and Kripa "
      "at the gate. ... those two set fire to the Pandava camp in three places."),
    C("Afterwards only seven were alive on the Pandava side (the five brothers, Krishna and Satyaki); Duryodhana, "
      "hearing it, said they would meet in heaven and gave up his life.", ["seven", "bus", "duryo"], "fact", [AR8, WM_S[9]],
      "On the side of the Pandavas, only seven are alive, and among the Dhartarashtras, only we three! The seven on "
      "their side are the five brothers and Vasudeva and Satyaki"),
    C("Draupadi sat in praya and asked for the gem born with Ashwatthama; Bhima set out with Nakula as charioteer, "
      "Krishna followed with Arjuna and Yudhishthira, and they found Ashwatthama with Vyasa by the river brought down "
      "by Bhagiratha (the Ganga), covered in dust, in kusha-grass cloth, smeared with ghee.",
      ["draupadi", "bhima", "map_ganga", "ghee", "wait"], "fact", [AR8, WM_S[11], WM_S[13]],
      "He beheld the high-souled and illustrious and dark-complexioned and island-born Vyasa sitting near the edge "
      "of the water ... And he also saw Drona's son ... attired in a piece of cloth made of kusha grass, and smeared "
      "all over with clarified butter."),
    C("Ashwatthama took up a blade of grass in his left hand, turned it into the Brahmashira weapon 'for the "
      "destruction of the Pandavas', and fire capable of consuming the three worlds was born; Arjuna answered with "
      "his own weapon on Krishna's word, and the Rishis (Vyasa and Narada) stood between the two weapons.",
      ["grass_tease", "blade", "brahmashira", "threeworlds", "counter", "bless", "clash", "sages", "two_warriors"], "fact",
      [AR8, WM_S[13], WM_S[14]],
      "He then took up a blade of grass with his left hand. ... he uttered in wrath these terrible words: 'For the "
      "destruction of the Pandavas.' ... A fire then was born in that blade of grass, which seemed capable of "
      "consuming the three worlds"),
    C("Vyasa: a region where the Brahmashira is baffled by another high weapon suffers a drought for twelve years.",
      ["drought", "monsoon"], "fact", [AR8, WM_S[15]],
      "That region where the weapon called brahmashira is baffled by another high weapon suffers a drought for "
      "twelve years, for the clouds do not pour a drop of water there for this period."),
    C("Arjuna, a brahmachari, withdrew his weapon; Ashwatthama could not withdraw his.",
      ["withdrew", "rule", "split", "excuse", "pair", "difference"], "fact", [AR8, WM_S[15]],
      "Only one that leads the life of a brahmacari can do it. ... Drona's son ... could not by his energy withdraw "
      "his own terrible weapon."),
    C("Vyasa asked for the gem on Ashwatthama's head; Ashwatthama said it was worth more than all the wealth of the "
      "Pandavas and Kauravas and protects its wearer from weapons, disease and hunger; he gave it but sent the weapon "
      "into the wombs of the Pandava women, onto the foetus in the womb of Virata's daughter (Uttara), Arjuna's "
      "daughter-in-law.", ["gem_ask", "gem_worth", "gem_power", "wombs", "uttara"], "fact",
      [AR8, WM_S[15], WM_S[16]],
      "This my gem is more valuable than all the wealth that has ever been earned by the Pandavas and the Kauravas. "
      "If this gem is worn, the wearer ceases to have any fear from weapons or disease or hunger!"),
    C("Krishna: the foetus will die but he will revive it; Parikshit will rule the earth for sixty years before "
      "Ashwatthama's eyes.", ["nomercy", "revive", "sixty", "eyes"], "fact", [AR8, WM_S[16]],
      "The foetus will die. But being dead, it will live again and have a long life! ... that righteous-souled king "
      "shall rule the earth for sixty years."),
    C("Krishna's curse: for 3,000 years Ashwatthama shall wander the earth without a companion, unable to talk with "
      "anyone, with no place among men, smelling of pus and blood, with forests and moors for abode and the weight "
      "of all diseases; Vyasa confirms Krishna's words.",
      ["number", "promise", "text_q", "sin", "curse3000", "alone", "stench", "forests", "generations", "vyasa_ok",
       "back", "not_forever", "witness", "question"], "fact", [AR8, WM_S[16]],
      "For 3,000 years thou shalt wander over this earth, without a companion and without being able to talk with "
      "anyone."),
    C("The curse passage gives 3,000 years and says nothing of living until the end of the Kali Yuga; belief that he "
      "still lives is popular tradition.", ["kaliyuga", "not_forever", "belief_vs"], "fact", [AR8, WM_S[16]],
      "For 3,000 years thou shalt wander over this earth ... Thou shalt wander over the Earth, O thou of sinful soul, "
      "with the weight of all diseases on thee."),
    C("Ashwatthama gave his gem and went to the forest; Bhima gave the gem to Draupadi; she said the preceptor's son "
      "deserved reverence and asked that the king wear it, and Yudhishthira placed it on his head.",
      ["reply", "walk", "toDraupadi", "fame", "respect", "yudhi_gem"], "fact", [AR8, WM_S[16]],
      "The king then, taking that gem, placed it on his head, at the desire of Draupadi and regarding it as a gift "
      "from the preceptor."),
]

board = {
    "topic": "Ashwatthama: the curse to wander, what the Mahabharata text says vs the legend",
    "category": "mahabharata",
    "angle": "the boy who drank rice-water for milk, the half-truth that killed his father, the owl night, the "
             "blade of grass that became the Brahmashira, and Krishna's curse: the text says 3,000 years, the "
             "legend says forever (Asirgarh, Kalki)",
    "title": "అశ్వత్థామ ఇంకా బతికే ఉన్నాడా?! | Ashwatthama's Curse: Text vs Legend",
    "thumbnail_text": "అశ్వత్థామ|ఇంకా బతికే ఉన్నాడా?!",
    "thumbnail_visual": "a tall cloaked warrior seen in a ruined stone fort doorway at night, his face hidden in "
                        "shadow, a blazing blue-white jewel-wound glowing on his forehead, fresh white flowers on a "
                        "black Shiva lingam in front of him, moonlit mist, saturated deep blue and gold, eerie",
    "thumbnail_badge": "నిజమైన గ్రంథం",
    "thumbnail_variants": [
        {"text": "3000 ఏళ్ళ|శాపం!",
         "visual": "a lonely warrior walking into a dark forest under a giant glowing number 3000 in the night sky, "
                   "mist, a red glow on his forehead"},
        {"text": "ఒక్క గడ్డిపరక|బ్రహ్మాస్త్రమైంది!",
         "visual": "a warrior holding up a single blade of grass that explodes into a huge column of fire over a "
                   "river, sages shielding their faces"},
    ],
    "description": [
        "అసీర్‌గఢ్ కోటలో ఇప్పటికీ శివుడికి పూలు పెట్టేది అశ్వత్థామేనా? కృష్ణుడి శాపంతో అతను ఇంకా భూమి మీద తిరుగుతున్నాడా? "
        "పిండినీళ్ళను పాలనుకున్న పేద పిల్లాడు, తండ్రిని చంపిన ఒక్క అర్ధసత్యం, గుడ్లగూబ రాత్రి, గడ్డిపరక బ్రహ్మశిర అస్త్రం.",
        "వ్యాసుడి మహాభారతం (కె. ఎం. గంగూలీ అనువాదం) ఆదిపర్వం, ద్రోణపర్వం, శల్యపర్వం, సౌప్తికపర్వం నుంచి నేరుగా: "
        "కృష్ణుడి శాపంలో ఉన్న ఆ సంఖ్య మూడు వేల సంవత్సరాలు. ప్రజల నమ్మకానికి, గ్రంథానికి తేడా ఏంటో ఆధారాలతో.",
        "Is Ashwatthama still alive? The local legend of Asirgarh fort and the Kalki 2898 AD film say he still "
        "wanders. Vyasa's Mahabharata tells his whole story: the boy who drank rice-water thinking it was milk, the "
        "elephant named Ashwatthama and Yudhishthira's half-truth, Drona's death, the owl that taught him to strike "
        "sleeping men, the night massacre, the blade of grass turned into the Brahmashira, the gem, and Krishna's "
        "curse, which in the text is for 3,000 years. Sources: The Mahabharata tr. K. M. Ganguli (archive.org, "
        "wisdomlib), Adi Parva CXXXI/CXXXIII, Drona Parva CXCI/CXCIV, Sauptika Parva I-XVI; Burhanpur district "
        "(burhanpur.nic.in) on the Asirgarh belief.",
    ],
    "tags": ["Ashwatthama", "Ashwatthama curse", "Ashwatthama alive", "Mahabharata untold stories",
             "Sauptika Parva", "Asirgarh fort", "Kalki Ashwatthama", "Drona", "Brahmastra", "Krishna curse",
             "Telugu Mahabharata", "Telugu mythology", "Ashwatthama story Telugu", "Telugu facts",
             "Telugu documentary"],
    "chapters": ["అతను ఇంకా బతికే ఉన్నాడా?", "పిండినీళ్ళ పాలు", "ఒక్క పదం, ఒక చావు", "గుడ్లగూబ రాత్రి",
                 "గడ్డిపరక బ్రహ్మాస్త్రం", "కృష్ణుడి శాపం", "గ్రంథం vs నమ్మకం"],
    "sources": [
        {"title": "The Mahabharata Books VIII-XI (Sauptika Parva), tr. K. M. Ganguli - archive.org", "url": AR8},
        {"title": "The Mahabharata Book VII (Drona Parva), tr. K. M. Ganguli - archive.org", "url": AR7},
        {"title": "The Mahabharata Book I (Adi Parva), tr. K. M. Ganguli - archive.org", "url": AR1},
        {"title": "Sauptika Parva, Section 16 (the curse) - wisdomlib", "url": WM_S[16]},
        {"title": "Sauptika Parva, Section 1 (the owl) - wisdomlib", "url": WM_S[1]},
        {"title": "Drona Parva, Section CXCI (the half-truth) - wisdomlib", "url": WM_DR191},
        {"title": "Adi Parva, Section CXXXIII (rice-water) - wisdomlib", "url": WM_ADI133},
        {"title": "Asirgarh - Burhanpur district, Govt. of Madhya Pradesh", "url": BURHANPUR},
        {"title": "Kalki 2898 AD review - Scroll.in", "url": SCROLL},
    ],
    "comment": "కృష్ణుడు ఇచ్చిన మూడు వేల ఏళ్ళ శాపం న్యాయమేనా? అశ్వత్థామ ఇంకా బతికే ఉన్నాడని మీరు నమ్ముతారా?",
    "music": "warm_mystery_piano",
    "characters": {
        "ashwatthama": "a tall lean Indian Brahmin warrior in his 30s: brown skin, sharp dark eyes, a clean-shaven "
                       "face, shaven head with a long tuft (shikha), a glowing blue-white jewel set in the middle of "
                       "his forehead, sacred thread across his bare chest, white dhoti with a red border, leather arm "
                       "guards, a long sword and a bow",
        "drona": "an Indian Brahmin teacher-warrior: lean and strong, a long beard (black when young, white when "
                 "old), hair in a top-knot, sacred thread, plain white dhoti and shawl, a great bow",
    },
    "clip_board": "ashwatthama",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

board["shorts"] = [
    {"from": K["poor"], "to": K["droname"],
     "title": "పిండినీళ్ళనే పాలనుకున్న పిల్లాడు! | Ashwatthama's childhood"},
    {"from": K["plan"], "to": K["touched"], "title": "ఒక్క అర్ధసత్యం... ఏనుగు పేరు! | Ashwatthama is dead?"},
    {"from": K["nosleep"], "to": K["redspot"], "title": "గుడ్లగూబ నేర్పిన భయంకర పాఠం | The owl's lesson"},
    {"from": K["curse3000"], "to": K["walk"], "title": "3000 ఏళ్ళ శాపం! | Krishna's curse on Ashwatthama"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "ashwatthama.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search') and not s.get('footage'))} real photos, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
