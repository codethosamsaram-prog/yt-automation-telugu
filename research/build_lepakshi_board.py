"""Builds boards/queue/lepakshi.json: Lepakshi Veerabhadra Temple, the hanging pillar. REMAKE (owner 2026-12-25).

The first Lepakshi video (boards/2026-12-14.json) stayed private; the owner said yes to "take Lepakshi and Ramappa off
hold and remake them with the new voice". This builder writes the script again to today's rules:
    python3.13 research/build_lepakshi_board.py [queue_order]      # writes boards/queue/lepakshi.json
It already inserts the mid-video request (ytauto.cta) in the place of two old beats, so running
`python3.13 -m ytauto.cta boards/queue/lepakshi.json` afterwards changes nothing.

THE 10 MADE AI CLIPS ARE REUSED (CLAUDE.md, REMAKES). A clip's id = its beat number + shot number + its prompt, so the
10 clip shots are loaded unchanged from research/audits/lepakshi_clip_shots.json (copied from the old board) and put
back in the SAME beat numbers 0, 13, 18, 41, 69, 78, 88, 97, 126, 136 as shot 0; the board keeps 141 beats and the
same (empty) `characters`. Only two on-screen labels of those shots changed (Telugu script -> English + label_te: the
label is not part of the clip prompt). `python3.13 -m ytauto.clip_status report` must show 10/10.

PROOF, every source opened in the writing session (2026-12-25):
- W. Francis, Madras District Gazetteers: Anantapur (1905), Lepakshi entry pp. 172-174 (archive.org full text): the
  1538 inscription and "shroff" Virupanna; the treasurer story, the order to tear out his eyes, the two dark stains
  "declared to have sweated blood"; the unfinished kalyana-mantapam; sixty-six pillars, life-size musicians and
  dancers; "Two of the pillars in this mantapam have only one corner resting on the ground"; the attendants who
  "were wont to pretend to pass a cloth beneath them"; the European engineer story; the roof paintings and the face
  that looks at you from everywhere; the Kuruba mediator; the split base of the nagalingam and the mother's praise;
  Durga's footprint and Madakasira; the inscriptions; the bull "about fifteen feet high, some twenty-seven in length";
  the village houses built from the stone of the old mantapams.
- UNESCO World Heritage Centre, Tentative List ref. 6607 (submitted 17/02/2022): "Lepa + Akshi - an embalmed eye or a
  painted eye", "difficult to understand its origin"; the "Le Pakshi" belief; Kurmasaila, the tortoise-shaped hill;
  the trikuta (Veerabhadra, Papanaseswara, Raghunatha); the natya-mandapa "the most ornate structure", its roof murals;
  fresco-secco "painting in lime medium on plaster"; the murals show Kiratarjuniyam, Parvati's marriage "and Virupanna
  and his brothers worshipping Veerabhadra"; "the only surviving fresco paintings of mid Vijayanagara Period"; about
  20 inscriptions, most from Achyutaraya's reign; the Nandi faces west towards the Naga-linga; the seven-hooded Naga;
  the monolithic Ganesa; the coordinates of the temple and of the Nandi (map).
- Incredible India (Ministry of Tourism): the temple page and the rural-tourism page. The Tribune (excerpt of "A Dozen
  and a Half Stories"): 1530-1545, the brothers, the Kalyana Mandapam, the cloth and paper under the pillar, the engineer
  and "ten more pillars". The Hans India (30 March 2022): the tentative list, Kurmasailam, the two brothers, 70 pillars.
  Outlook Traveller (24 Nov 2026): the cloth demonstration, Sita's footprint.
- NOT used: Incredible India's "70-foot-tall" Nandi and "earliest one dating back to 1583 AD" (both clash with the
  gazetteer and UNESCO); the Tribune's pillar height (one source); Tipu's 1786 camp (one source, off the story).
- Wikimedia Commons' search API answered 429 (rate limit) to this session; the photos were found on the Commons
  category pages of the temple and looked at as thumbnails before they were named (exact File: names, pick 1).
No real person's likeness: Virupanna, the king, the engineer are roles, never a portrait.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ytauto import cta  # noqa: E402

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 10
CLIPS = json.loads((ROOT / "research" / "audits" / "lepakshi_clip_shots.json").read_text(encoding="utf-8"))
CLIP_BEATS = sorted(int(k) for k in CLIPS)

# ---------------------------------------------------------------- shared look
TEMPLE = ("Lepakshi Veerabhadra Temple, Andhra Pradesh: a 16th-century Vijayanagara-style granite temple on a low bare "
          "grey granite hill shaped like a tortoise back, plain grey stone walls with carved bands, outer stone wall")
HALL = ("inside the open natya mandapa of Lepakshi temple: rows of richly carved grey granite pillars, a flat stone "
        "ceiling covered in faded 16th-century Vijayanagara murals in ochre, red, black and white, worn stone floor")
PILLAR = ("the hanging pillar of Lepakshi: one carved grey granite pillar at the edge of the hall whose base seems not "
          "to touch the floor, a thin dark gap under it, the other pillars standing firmly on the floor")
NANDI = ("the giant monolithic Lepakshi Nandi: a seated stone bull carved from one grey granite boulder on open ground "
         "beside a village road, a garden around it")
NAGA = ("the Lepakshi Naga Linga: a dark stone Shivalinga under a giant seven-hooded cobra carved from the face of a "
        "granite boulder, in an open stone courtyard on the hill")
KALYANA = ("the unfinished Kalyana mandapa of Lepakshi: an open-air platform of tall, finely carved granite pillars "
           "with NO roof, open sky above them")
ROAD = ("the dry Rayalaseema countryside, Andhra Pradesh: red soil, scattered grey granite boulder hills, palmyra "
        "palms, groundnut fields, a narrow village road")
COURT = ("a 16th-century Vijayanagara royal court: carved granite pillars, silk canopies, brass oil lamps, a raised "
         "throne platform")
SKY = ("the sky over the granite hills of ancient Andhra in the Ramayana age: dry scrub forest, boulder hills, no "
       "buildings")
WALL = "a dim stone wall of the Lepakshi temple near the kalyana mandapa, old grey granite with two faint dark stains"
ARCHIVE = ("a dusty colonial archive table: an old leather-bound district gazetteer open at a printed page, a brass "
           "magnifying glass, an oil lamp")
TREASURY = ("a 16th-century Vijayanagara treasury room: iron-bound wooden chests, heaps of gold coins, palm-leaf "
            "account bundles, brass lamps")

PILGRIMS = ("Telugu pilgrims: men in white dhoti and shirt with vibhuti and kumkum on the forehead, women in cotton "
            "sarees with jasmine in their hair, seen from behind or far away")
SCULPTORS = ("16th-century Telugu stonemasons: lean bare-chested men in knee-length off-white dhotis and cloth turbans, "
             "iron chisels and wooden mallets, seen from behind or far away")
OFFICIAL = ("a 16th-century Vijayanagara treasury official seen from behind or in shadow (a role, never a portrait): "
            "tall red-and-gold turban, white angavastram over a silk dhoti")
KING = ("a 16th-century Vijayanagara king seen from behind or in silhouette (a role, never a portrait): tall gold "
        "crown-cap, pearl necklaces, rich silk dhoti")
JATAYU = ("Jatayu, an enormous ancient eagle-vulture with dark bronze and white feathers, wings about 10 m wide, wise "
          "old eyes")
RAVANA = ("a towering demon king in gold armour seen far away in a flying golden chariot, a woman in a yellow saree "
          "beside him")
ENGINEER = ("a British colonial engineer of the early 1900s seen from behind, khaki suit and sola topi, with two Indian "
            "assistants in white dhotis and turbans")
NOBODY = "no people visible"

CLEAR = "clear dry weather, deep blue sky, a few white clouds"
STILLAIR = "still air indoors, dust in the light"
STORM = "dark storm clouds, wind, dust"
DUSK = "dusk, the sky fading from orange to indigo"

SUN = "warm late-afternoon sunlight, crisp long shadows"
SHAFT = "a single shaft of daylight through the open side of the hall, deep shadows, dust in the beam"
LAMP = "warm golden oil-lamp light only, deep shadows"
GOLD = "golden-hour light, long shadows, glowing rim light"
DRAMA = "harsh dramatic side light, high contrast"

G_WARM = "warm ochre, saffron and stone-grey tones, gentle contrast"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_MYTH = "painterly epic realism, warm amber against deep blue, mythic haze"
G_ARCH = "slightly desaturated period tones, soft film grain"

AVOID = ("tall painted modern gopuram, North Indian shikhara, marble, tiles, tube lights, plastic, tourists' phones, "
         "English text, readable signs, a real person's face, gore")

CUR = dict(P=NOBODY, S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)   # chapter defaults, changed as the story moves


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, motion="zoom_in", label="",
      label_te="", cue=""):
    """One structured AI still."""
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": AVOID}, "motion": motion}
    if label:
        s["label"] = label
    if label_te:
        s["label_te"] = label_te
    if cue:
        s["cue"] = cue
    return s


def P(name, motion="zoom_in", cue=""):
    """A real Commons photo of THIS temple, named exactly (looked at first). No label (rule 5)."""
    s = {"search": "File:" + name, "pick": 1, "motion": motion}
    if cue:
        s["cue"] = cue
    return s


def F(query, photo, motion="zoom_in"):
    """Real free-licensed footage; `photo` (an exact Commons file) is its fallback."""
    return {"footage": query, "search": "File:" + photo, "pick": 1, "motion": motion}


def CLIP(i, label=None, label_te=None):
    s = json.loads(json.dumps(CLIPS[str(i)]))
    if label:                    # English on screen, the Telugu meaning small under it (not part of the clip prompt)
        s["label"] = label
    if label_te:
        s["label_te"] = label_te
    return s


beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, tag=None, callout="", sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": "Lepakshi temple", "visual_type": "ai_image",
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
    fact = {"title": title, "source": source, "headline": headline, "paragraphs": paragraphs, "highlight": [highlight]}
    fact.update(news)
    return {"type": "document", "fact": fact}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def MAP(pins, focus, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": lb, "at": at} for ll, lb, at in pins],
                                   "routes": [{"from": a, "to": b, "at": at, "color": "#F59E0B", "dashed": True}
                                              for a, b, at in routes], "focus": focus}}


def SPLIT(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": "File:" + lq, "pick": 1, "label": ll},
                                       "right": {"search": "File:" + rq, "pick": 1, "label": rl}}}


# ---------------------------------------------------------------- sources
GAZ = "https://archive.org/stream/anantapurvolume00frangoog/anantapurvolume00frangoog_djvu.txt"
UNE = "https://whc.unesco.org/en/tentativelists/6607/"
INC = "https://www.incredibleindia.gov.in/en/andhra-pradesh/anantapur/lepakshi-temple"
INC2 = "https://www.incredibleindia.gov.in/en/rural-tourism/lepakshi"
TRI = "https://www.tribuneindia.com/news/schools/the-hanging-pillar-of%C2%A0-veerabhadra-temple-114744"
HAN = "https://www.thehansindia.com/news/cities/vijayawada/lepakshi-on-tentative-list-of-unesco-world-heritage-735679"
OUT = ("https://www.outlooktraveller.com/destinations/india/"
       "exploring-lepakshi-the-temple-town-famous-for-its-hanging-pillar-and-stunning-murals")
LHI = "https://livehistoryindia.com/story/monuments/the-painted-wonders-of-lepakshi"
IIACD = ("https://www.iiacd.org/South-Indian-Murals/Lepakshi/Veerabhadraswamy-temple/Natyamandapa/Ceiling/"
         "history.html")
GAZ_T = "Madras District Gazetteers: Anantapur (W. Francis, 1905), p. 173"

TEMPLE_LL, NANDI_LL = [77.6094, 13.8018], [77.6124, 13.8032]        # UNESCO 6607's own coordinates
MADAKASIRA, HINDUPUR = [77.2726, 13.9405], [77.4910, 13.8290]

# ---------------------------------------------------------------- photos (Commons, looked at on the category pages)
HANG = "The Famous Hanging Pillar , Veerabhadra Temple, Lepakshi 06.jpg"
NATYA_CEIL = "Natya Mandap , Veerabhadra Temple, Lepakshi.jpg"
CORRIDOR = "VEERABHADRA TEMPLE INSIDE PILLARS.jpg"
COURTYARD = "Lepakshi Temple inside.jpg"
INSIDE = "Inside View, Lepakshi.jpg"
TREEWALK = "Lepakshi temple corridor.jpg"
KAL1 = "Incomplete Marriage Hall at Veerabhadra temple, Lepakashi.jpg"
KAL2 = "Our answer to the Parthenon Kalyana Mandapam at the Veerabhadra Temple, Lepakshi.jpg"
KAL3 = "Like the Parthenon Veerabhadra Temple, Lepakshi.jpg"
KAL4 = "Kalyan Mantap Lepakshi.JPG"
AERIAL = "Aerial view of the main temple complex.jpg"
OLD1951 = "Lepakshi and Veerabhadra Temple 1951.jpg"
FRONT = "Front side of Veerabhadra Temple, Lepakshi.jpg"
TOWER = "Veerabhadra Temple Tower.JPG"
SITA = "Lepakshi Temple - Sita's footprint.jpg"
DURGA = "Durga-padam.jpg"
JAT = "LPK23 Lepakshi - Jatayu sculpture overlooking village.jpg"
NANDI1 = "LPK19-82-Lepakshi-Monolithic Nandi statue 0730.jpg"
NANDI2 = "Front view of Nandi, at Lepakshi.jpg"
NANDI3 = "Head of Nandi.jpg"
NANDI4 = "Side view of Basavanna at Lepakshi.jpg"
NAGA1 = "Lepakshi Nagalinga 9108.jpg"
NAGA2 = "The Seven Headed Snake Guarding the Shiva Linga Veerabhadra Temple, Lepakshi.jpg"
NAGA3 = "Nagalinga Closeup, Lepakshi.jpg"
KALA = "Lepakshi (kalahasthi mahatyam).jpg"
GANESHA = "Lepakshi Ganesha Monolith.jpg"
CEIL1 = "Ceiling painting 1, Lepakshi.JPG"
CEIL2 = "Ceiling paint showing stories on Lepakshi temple ceiling.JPG"
WEDDING = "Shiva Parvati wedding mural Veerabhadra Temple Lepakshi Andhra Pradesh.jpg"
KIRATA = "A mural of Kiraathaarjuneeya.jpg"
KRISHNA = "Krishna or Vishnu mural Lepakshi temple Vijayanagara painting.jpg"
MUR1949 = "Murals in the Veerabhadra Temple 1949.jpg"
ATTEND = "Attendants mural Lepakshi Veerabhadra Temple Vijayanagara painting.jpg"
DANCER = "Celestial Dancer , Veerabhadra Temple, Lepakshi.jpg"
REMAINS = "Remains of a temple on the back side.jpg"
DHWAJA = "Sri Veerabhadra swamy temple dhwaja stambham at Lepakshi.jpg"
CEIL3 = "Lepakshi Temple Ceiling.jpg"
SCULPT = "Virabhadra temple sculpture.JPG"
CEIL4 = "One of the hundred paintings on the ceiling.jpg"

# ================================================================ 0 HOOK: the hanging pillar
CUR.update(S=HALL, W=STILLAIR, L=SHAFT, G=G_MYST, P=NOBODY)
B("ఐదు వందల ఏళ్ల గుడిలో ఒక రాతి స్తంభం, నేలను తాకకుండా వేలాడుతోంది అంటారు.",
  "Aidu vandala ella gudilo oka raathi sthambham, nelanu thaakakunda velaaduthondi antaaru.", 0,
  [CLIP(0)], tag=["hook", "age"])
B("రోజూ భక్తులు దాని కింద నుంచి, ఒక గుడ్డను అటు నుంచి ఇటు లాగుతారు.",
  "Rojuu bhakthulu daani kinda nunchi, oka guddanu atu nunchi itu laaguthaaru.", 0, [
    P(HANG, "zoom_in"),
    S("a hand pulling a red cotton cloth out from under the base of a carved granite pillar",
      "the cloth slides out of the thin dark gap under the pillar", "worn stone floor, a brass pooja plate, jasmine",
      "floor-level close-up, 50 mm lens", P="one pilgrim's hand only, no face", Sx=PILLAR, cue="గుడ్డను")],
  tag="cloth")
B("పంతొమ్మిది వందల ఐదులో, ఒక బ్రిటిష్ గెజిటీర్ కూడా ఈ స్తంభం గురించి రాసింది.",
  "Panthommidhi vandala aidulo, oka British gazetteer kuudaa ee sthambham gurinchi raasindhi.", 0,
  scene=DOC(GAZ_T, GAZ, "SUSPENDED FROM THE ROOF?",
            ["The temple attendants used formerly to declare that they did not touch the ground at all, but were "
             "suspended from the roof"],
            "they did not touch the ground at all, but were suspended from the roof"), tag="gaz_claim")
B("కానీ అదే పేజీలో తర్వాతి లైన్లు ఇంకా షాకింగ్‌గా ఉన్నాయి... అవి చివర్లో చూద్దాం.",
  "Kaani adhe pejeelo tharvaathi lainlu inkaa shaakinggaa unnaayi... avi chivarlo chuudhaam.", 0, [
    S("an old printed gazetteer page under a brass magnifying glass, one paragraph hidden in shadow",
      "a hand turns the lamp toward the page, the next lines still dark", "yellowed paper, a pencil tick, dust",
      "macro top-down shot, 85 mm lens", Sx=ARCHIVE, L=LAMP, G=G_ARCH, label="1905")])
B("నిజం చెప్పాలంటే, నేను కూడా మొదట ఆ గుడ్డ ట్రిక్ నమ్మేశాను. రండి, కలిసి చూద్దాం.",
  "Nijam cheppaalante, nenu kuudaa modhata aa gudda trick nammesaanu. Randi, kalisi chuudhaam.", 0, [
    P(INSIDE, "pan_right")])
B("అక్కడ వింత స్తంభం ఒక్కటే కాదు. గోడ మీద రెండు ముదురు మరకలు కూడా ఉన్నాయి.",
  "Akkada vintha sthambham okkate kaadhu. Goda meedha rendu mudhuru marakalu kuudaa unnaayi.", 0, [
    S("two faint dark stains on an old grey granite temple wall, lit by one oil lamp",
      "the lamp flame flickers and the stains seem to darken", "rough granite, cobwebs, a crack in the stone",
      "medium close-up, 50 mm lens", Sx=WALL, L=LAMP, label="TWO STAINS", label_te="రెండు మరకలు"),
    P(KAL1, "zoom_out")], tag="stains_tease")
B("అవి ఒక మనిషి తన కళ్లను తానే పీకేసిన మరకలని, ఊరి నమ్మకం.",
  "Avi oka manishi thana kallanu thaane peekesina marakalani, oori nammakam.", 0, [
    S("the silhouette of a 16th-century official standing before a temple wall at night",
      "he turns his face away from the lamp, his hands raised to his eyes", "a fallen turban cloth, a flickering lamp",
      "silhouette shot, 35 mm lens", P=OFFICIAL, Sx=WALL, L=LAMP, G=G_MYST)], tag="stains_tease")
B("ఆ మనిషి ఎవరు? ఈ గుడి కోసం అతను ఏం చేశాడు? అదే మన కథ.",
  "Aa manishi evaru? Ee gudi kosam athanu em chesaadu? Adhe mana katha.", 0,
  scene=MAP([(TEMPLE_LL, "LEPAKSHI", 0.8), (HINDUPUR, "HINDUPUR", 2.2), (MADAKASIRA, "MADAKASIRA", 3.4)],
            [[77.1, 13.6], [77.9, 14.1]]))

# ================================================================ 1 "LE PAKSHI": the bird that fell here
CUR.update(S=SKY, W=STORM, L=DRAMA, G=G_MYTH, P=NOBODY)
B("రామాయణంలో ఒక రోజు, ఆకాశంలో ఒక భయంకరమైన అరుపు వినిపించిందని కథ.",
  "Raamaayanamlo oka roju, aakaasamlo oka bhayankaramaina arupu vinipinchindhani katha.", 1, [
    S("storm clouds splitting over granite hills, a flash of gold high in the sky", "a scream echoes over the hills",
      "dark clouds, dust rising from the scrub, a few birds scattering", "wide low-angle shot, 24 mm lens")],
  tag="jatayu")
B("సీతమ్మ అరుపు అది. రావణుడు ఆమెను బలవంతంగా లంకకు తీసుకెళ్తున్నాడు.",
  "Seethamma arupu adhi. Raavanudu aamenu balavanthamgaa lankaku theesukelthunnaadu.", 1, [
    S("a golden flying chariot far away in a stormy sky, a yellow saree fluttering from it",
      "the chariot races south above the hills", "lightning, torn clouds, a trail of golden light",
      "wide shot, 35 mm lens", P=RAVANA, label="RAVANA", label_te="రావణుడు")], tag="jatayu")
B("ఒక ముసలి పక్షి ఆ అరుపు విని రెక్కలు విప్పింది. దాని పేరు జటాయువు.",
  "Oka musali pakshi aa arupu vini rekkalu vippindhi. Daani peru Jataayuvu.", 1, [
    S("an enormous old eagle-vulture spreading its wings on a granite peak", "the bird opens its wings to fly",
      "wind in the feathers, dust from the rock, storm light", "low-angle wide shot, 28 mm lens", P=JATAYU,
      label="JATAYU"),
    P(JAT, "zoom_out", cue="జటాయువు")], tag="jatayu")
B("వయసు మీద పడినా, ఒక్క క్షణం కూడా ఆలోచించలేదు. నేరుగా రావణుడికి ఎదురెళ్లింది.",
  "Vayasu meedha padinaa, okka kshanam kuudaa aalochinchaledhu. Neruga Raavanudiki edhurellindhi.", 1, [
    S("a giant eagle-vulture diving at a flying golden chariot through the clouds", "the bird strikes the chariot",
      "feathers flying, sparks of gold, torn cloud", "dynamic wide shot, 35 mm lens", P=JATAYU)], tag="jatayu")
B("ముక్కుతో, గోళ్లతో దాడి చేసి, ఆ రాక్షస రాజుకి చుక్కలు చూపించింది.",
  "Mukkutho, gollatho dhaadi chesi, aa raakshasa raajuki chukkalu chuupinchindhi.", 1, [
    S("the talons of a giant bird tearing at golden armour in the sky", "claws and beak strike the demon king's shield",
      "flying gold scales, feathers, storm wind", "close-up, 50 mm lens", P=JATAYU, G=G_MYTH)], tag="jatayu")
B("కానీ రావణుడి పుష్పక విమానం ఆగలేదు. మబ్బుల్ని చీల్చుకుంటూ దక్షిణం వైపు దూసుకెళ్లింది.",
  "Kaani Raavanudi Pushpaka vimaanam aagaledhu. Mabbulni cheelchukuntuu dhakshinam vaipu dhuusukellindhi.", 1,
  [CLIP(13)], tag="jatayu")
B("చివరికి రావణుడు కత్తి దూసి, జటాయువు రెక్కను నరికేశాడు.",
  "Chivariki Raavanudu katthi dhuusi, Jataayuvu rekkanu narikesaadu.", 1, [
    S("a giant bird falling out of the stormy sky, one wing broken", "the bird tumbles toward the granite hills",
      "falling feathers, rain beginning, a flash of a sword far above", "wide shot, 28 mm lens", P=JATAYU,
      label="WING CUT", label_te="రెక్క తెగింది")], tag="jatayu")
B("గాయపడిన ఆ పక్షి, ఒక రాతి కొండ మీద కుప్పకూలిపోయింది.",
  "Gaayapadina aa pakshi, oka raathi konda meedha kuppakuulipoyindhi.", 1, [
    S("a huge wounded eagle-vulture lying on a bare granite hilltop", "the bird lies still, one wing spread on the rock",
      "scattered feathers, rain on the rock, dark sky clearing", "high wide shot, 35 mm lens", P=JATAYU, L=DRAMA)],
  tag="jatayu")
B("ఆ కొండ ఇదే అని, ఇక్కడి వాళ్ల నమ్మకం.",
  "Aa konda idhe ani, ikkadi vaalla nammakam.", 1,
  scene=SPLIT(JAT, "JATAYU", AERIAL, "LEPAKSHI"), tag="jatayu")
B("కొన్ని రోజులకు సీతను వెతుకుతూ రాముడు అక్కడికి వచ్చాడు. రక్తంలో పక్షిని చూశాడు.",
  "Konni rojulaku Seethanu vethukuthuu Raamudu akkadiki vacchaadu. Rakthamlo pakshini chuusaadu.", 1, [
    S("a young prince with a bow walking up a granite hill toward a fallen giant bird", "he sees the bird and stops",
      "dry grass, a bow across his shoulder, his brother behind him", "wide shot from behind, 35 mm lens",
      P="a young prince in a yellow silk dhoti seen from behind with a bow, his brother in saffron behind him",
      W=CLEAR, L=GOLD)], tag="jatayu")
B("మోకాళ్ల మీద కూర్చుని, ప్రేమగా పిలిచాడట... 'లే, పక్షీ!'",
  "Mokaalla meedha kuurchuni, premagaa pilichaadata... 'Le, pakshee!'", 1,
  [CLIP(18, "LE PAKSHI!", "లే, పక్షీ!")], tag=["jatayu", "lepakshi_word"])
B("ఆ 'లే పక్షి' అనే మాటే, మెల్లగా లేపాక్షి అయిందని కథ.",
  "Aa 'Le pakshi' ane maate, mellagaa Lepaakshi ayindhani katha.", 1, [
    P(JAT, "pan_left"), P(AERIAL, "zoom_in", cue="లేపాక్షి")], tag=["jatayu", "lepakshi_word"])
B("ఆ ఊళ్లోనే ఒక గుడిలో, నేల తాకని స్తంభం ఉందంటారు. అది ఎలా సాధ్యం?",
  "Aa oollone oka gudilo, nela thaakani sthambham undhantaaru. Adhi elaa saadhyam?", 1, [
    P(HANG, "zoom_in")], tag="hook")
CUR.update(S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)
B("గుడి నేల మీద ఒక పెద్ద పాదముద్ర ఉంది, సీతమ్మదే అని భక్తుల నమ్మకం.",
  "Gudi nela meedha oka peddha paadhamudhra undhi, Seethammadhe ani bhakthula nammakam.", 1, [
    P(SITA, "zoom_in")], tag="sita")
B("దాని బొటనవేలులో నీళ్లు ఎప్పుడూ ఆరవని, ఇంకో నమ్మకం.",
  "Daani botanavelulo neellu eppuduu aaravani, inko nammakam.", 1, [
    P(SITA, "zoom_out"),
    S("a little water shining in the big toe of a huge footprint carved in grey granite", "a drop of water glints",
      "a few marigold petals, wet stone, morning light", "macro top-down shot, 85 mm lens", L=GOLD, cue="నీళ్లు")],
  tag="sita_toe")
B("ఇంకో రాతి గుర్తు దుర్గమ్మ పాదమని, రెండో పాదం మడకశిర దగ్గర ఉందని కథ.",
  "Inko raathi gurthu Dhurgamma paadhamani, rendo paadham Madakasira dhaggara undhani katha.", 1,
  scene=MAP([(TEMPLE_LL, "LEPAKSHI", 0.8), (MADAKASIRA, "MADAKASIRA", 2.8)], [[77.1, 13.65], [77.8, 14.1]],
            [(TEMPLE_LL, MADAKASIRA, 3.2)]), tag="durga")
B("కానీ ఈ గుడిని కట్టిన మనిషి కథ వింటే... ఒళ్లు జలదరిస్తుంది.",
  "Kaani ee gudini kattina manishi katha vinte... ollu jaladharisthundhi.", 1, [
    P(DURGA, "zoom_in"),
    S("a half-carved granite pillar on a hill at dusk, a lone figure in a red turban standing before it",
      "the figure looks up at the unfinished work", "chisels left on the rock, lamp smoke", "wide silhouette, 35 mm lens",
      P=OFFICIAL, L=GOLD, G=G_MYST)])

# ================================================================ 2 THE TREASURER'S DREAM
CUR.update(S=COURT, W=STILLAIR, L=LAMP, G=G_ARCH, P=NOBODY)
B("ఇప్పుడు పదహారో శతాబ్దానికి వెళ్దాం. దక్షిణ భారతాన్ని విజయనగర సామ్రాజ్యం ఏలుతోంది.",
  "Ippudu padhahaaro sathaabdhaaniki veldhaam. Dhakshina Bhaaraathaanni Vijayanagara saamraajyam eluthondhi.", 2, [
    S("a grand 16th-century Vijayanagara court hall with carved granite pillars and silk canopies",
      "courtiers bow as the court opens", "brass lamps, silk banners, a raised throne platform far away",
      "wide symmetrical shot, 24 mm lens", P="courtiers in turbans far away, no faces", label="VIJAYANAGARA")],
  tag="vijay")
B("సింహాసనం మీద అప్పుడు, అచ్యుత దేవ రాయలు ఉన్నాడు.",
  "Simhaasanam meedha appudu, Achyutha Dheva Raayalu unnaadu.", 2, [
    S("a gold throne seen from behind, a king in a tall gold crown-cap seated on it", "the king raises his hand",
      "pearl strings, a silk canopy, brass lamps", "from behind the throne, 35 mm lens", P=KING,
      label="ACHYUTA DEVA RAYA")], tag="achyuta")
B("రాజు దగ్గర, విరుపణ్ణ అనే ఒక అధికారి ఉండేవాడు.",
  "Raaju dhaggara, Virupanna ane oka adhikaari undevaadu.", 2, [
    S("a Vijayanagara official in a red-and-gold turban seen from behind, bowing before a throne",
      "he bows with palm-leaf ledgers under his arm", "palm-leaf bundles, a brass lamp", "medium shot from behind, 50 mm",
      P=OFFICIAL, label="VIRUPANNA")], tag="brothers")
B("పెనుకొండ ఖజానాకి అతనే కోశాధికారి అని కథ. అంటే రాజు డబ్బు తాళం అతని చేతిలో.",
  "Penukonda khajaanaaki athane koshaadhikaari ani katha. Ante raaju dabbu thaalam athani chethilo.", 2, [
    S("iron-bound treasure chests in a dim treasury, a heavy key ring on a ledger", "a hand lifts the key ring",
      "gold coins, palm-leaf accounts, a brass lamp", "close-up, 50 mm lens", Sx=TREASURY, P="a hand only, no face",
      label="TREASURER", label_te="కోశాధికారి")], tag="treasurer")
B("అతనికి ఒక తమ్ముడు, వీరణ్ణ. ఇద్దరూ కలిసి ఒక పెద్ద కల కన్నారు.",
  "Athaniki oka thammudu, Veeranna. Iddharuu kalisi oka peddha kala kannaaru.", 2, [
    S("two brothers in turbans seen from behind on a rocky hill, looking at a plan scratched on a palm leaf",
      "they point at the bare hilltop", "a palm leaf with lines, wind in their clothes", "wide shot from behind, 35 mm",
      P="two 16th-century Telugu officials seen from behind in turbans and white angavastrams", Sx=ROAD, W=CLEAR,
      L=GOLD, G=G_WARM)], tag="brothers")
B("కుల దైవం వీరభద్రుడికి, ఎవరూ మర్చిపోలేని ఒక గుడి కట్టాలి.",
  "Kula dhaivam Veerabhadhrudiki, evaruu marchipoleni oka gudi kattaali.", 2, [
    P(FRONT, "zoom_in")], tag="brothers")
B("గోడ మీద ఒక శాసనం ఉంది. పదిహేను వందల ముప్పై ఎనిమిదిలో, విరుపణ్ణ ఈ గుడి కట్టాడని.",
  "Goda meedha oka saasanam undhi. Padhihenu vandala muppai enimidhilo, Virupanna ee gudi kattaadani.", 2,
  scene=DOC(GAZ_T, GAZ, "BUILT IN AD 1538",
            ["An inscription on the inside of the outer wall to the left of the main entrance records that it was "
             "constructed in A. D. 1538 by a \"shroff\" named Virupanna."],
            "constructed in A. D. 1538"), tag="y1538", callout="AD 1538", sub="INSCRIPTION")
B("అంటే దాదాపు ఐదు వందల ఏళ్ల కిందటి మాట. మన తాతల తాతల కాలం కంటే ఎంతో ముందు.",
  "Ante dhaadhaapu aidu vandala ella kindhati maata. Mana thaathala thaathala kaalam kante entho mundhu.", 2, [
    P(OLD1951, "zoom_in")], tag=["y1538", "age"])
B("పురాణాల ప్రకారం ఈ గుడిని అగస్త్య మహర్షి కట్టాడని కూడా ఒక కథ ఉంది.",
  "Puraanaala prakaaram ee gudini Agasthya maharshi kattaadani kuudaa oka katha undhi.", 2, [
    S("an old sage with matted grey hair meditating on a granite boulder at dawn", "mist around the sage",
      "a water pot, rudraksha beads, dry grass", "wide shot, 35 mm lens",
      P="an elderly sage with matted hair and a white beard in saffron cloth, eyes closed, seen from the side",
      Sx=ROAD, W=CLEAR, L=GOLD, G=G_MYTH)], tag="agastya")
B("కానీ గోడల మీది ఆధారాలు మాత్రం, ఆ అన్నదమ్ముల వైపే చూపిస్తాయి.",
  "Kaani godala meedhi aadhaaraalu maathram, aa annadhammula vaipe chuupisthaayi.", 2, [
    P(CORRIDOR, "pan_right")], tag="agastya")
CUR.update(S=ROAD, W=CLEAR, L=SUN, G=G_WARM)
B("వాళ్లు ఎంచుకున్న చోటు, ఒక వింత ఆకారంలో ఉన్న గ్రానైట్ కొండ.",
  "Vaallu enchukunna chotu, oka vintha aakaaramlo unna granite konda.", 2, [
    P(AERIAL, "zoom_out")], tag="kurma")
B("పైనుంచి చూస్తే అది తాబేలులా కనిపిస్తుంది. అందుకే దాని పేరు కూర్మశైలం.",
  "Painunchi chuusthe adhi thaabelulaa kanipisthundhi. Andhuke daani peru Kuurmashailam.", 2, [
    S("a low bare grey granite hill shaped like the back of a tortoise, a stone temple on top",
      "the hill seen from high above at sunset", "red soil fields around, boulders, palmyra palms",
      "aerial wide shot, 24 mm lens", Sx=TEMPLE, L=GOLD, label="TORTOISE HILL", label_te="కూర్మశైలం")],
  tag="kurma")
B("ఆ కొండనే ఎందుకు? దానికీ ఒక కథ ఉంది.",
  "Aa kondane endhuku? Daanikii oka katha undhi.", 2, [
    P(TOWER, "zoom_in")], tag="image_found")
B("వీరభద్రుడి విగ్రహం ఒకటి ఆ కొండ మీదే దొరికిందట. అందుకే అక్కడే గుడి.",
  "Veerabhadhrudi vigraham okati aa konda meedhe dhorikindhata. Andhuke akkade gudi.", 2, [
    S("an old stone image of a fierce armed god half-buried among granite rocks on a hill",
      "a shaft of morning light falls on the image", "dry grass, a broken lamp, flowers left by a cowherd",
      "close-up, 50 mm lens", L=GOLD, G=G_MYST)], tag="image_found")
B("వీరభద్రుడు అంటే, శివుడి ఉగ్ర రూపం. చేతుల్లో ఆయుధాలు, మెడలో పుర్రెల మాల.",
  "Veerabhadhrudu ante, Shivudi ugra ruupam. Chethullo aayudhaalu, medalo purrela maala.", 2,
  scene=CHECK("VEERABHADRA", [("శివుడి ఉగ్ర రూపం", True, 0.8), ("చేతుల్లో ఆయుధాలు", True, 2.6),
                              ("మెడలో పుర్రెల మాల", True, 4.0)]), tag="veerabhadra")
B("అలాంటి దేవుడికి గుడి అంటే, మామూలు విషయం కాదు.",
  "Alaanti dhevudiki gudi ante, maamuulu vishayam kaadhu.", 2, [
    P(SCULPT, "zoom_in")])
B("ఎంతో మంది శిల్పులు ఉలి, సుత్తి పట్టారు. కొండరాయి మీద టక్ టక్ మోత మొదలైంది.",
  "Entho mandhi shilpulu uli, sutthi pattaaru. Kondaraayi meedha tak tak motha modhalaindhi.", 2,
  [CLIP(41)])
B("రాయికి ప్రాణం పోశారు. స్తంభాలు, మండపాలు, బొమ్మలు... ఒక్కొక్కటిగా లేచాయి.",
  "Raayiki praanam poshaaru. Sthambhaalu, mandapaalu, bommalu... okkokkatigaa lechaayi.", 2, [
    P(SCULPT, "zoom_in"), P(CORRIDOR, "zoom_out", cue="మండపాలు")])
B("కానీ అసలు మాయ బయట కాదు. ఆ మండపం లోపల ఉంది.",
  "Kaani asalu maaya bayata kaadhu. Aa mandapam lopala undhi.", 2, [
    P(COURTYARD, "pan_left")])

# ================================================================ 3 THE PAINTED ROOF
CUR.update(S=HALL, W=STILLAIR, L=SHAFT, G=G_WARM, P=NOBODY)
B("సరే, ఇప్పుడు మనం కూడా ఆ గుడి లోపలికి అడుగుపెడదాం.",
  "Sare, ippudu manam kuudaa aa gudi lopaliki adugupedadhaam.", 3, [
    F("indian temple corridor stone pillars", TREEWALK)])
B("లోపల ఉన్నది ఒక్క గుడి కాదు. వీరభద్రుడు, పాపనాశేశ్వరుడు, రఘునాథుడు.",
  "Lopala unnadhi okka gudi kaadhu. Veerabhadhrudu, Paapanaasheshwarudu, Raghunaathudu.", 3,
  scene=DOC("Incredible India (Ministry of Tourism): Lepakshi Temple", INC, "MANY SHRINES",
            ["the temple complex has shrines dedicated to Papanasesvara, Raghunatha, Parvati, Ramalinga, and "
             "Hanumalinga, in addition to Veerabhadra."],
            "in addition to Veerabhadra"), tag="shrines")
B("ఇంకా పార్వతి, రామలింగ, హనుమలింగ సన్నిధులు కూడా. ఇది ఒక చిన్న గుడుల ఊరే.",
  "Inkaa Paarvathi, Raamalinga, Hanumalinga sannidhulu kuudaa. Idhi oka chinna gudula oore.", 3, [
    P(DHWAJA, "zoom_in"), P(REMAINS, "pan_right", cue="గుడుల")], tag="shrines")
B("ముందు వచ్చేది నాట్య మండపం. గుడి మొత్తంలో ఎక్కువ అలంకరణ ఉన్నది ఇదే.",
  "Mundhu vacchedhi naatya mandapam. Gudi motthamlo ekkuva alankarana unnadhi idhe.", 3, [
    P(NATYA_CEIL, "zoom_in"),
    S("rows of richly carved granite pillars in an open dance hall", "daylight slides across the pillar carvings",
      "dancers and musicians carved on the pillars, a painted ceiling above", "wide shot, 24 mm lens",
      label="NATYA MANDAPA", label_te="నాట్య మండపం", cue="నాట్య")], tag="natya")
B("అరవైకి పైగా రాతి స్తంభాలు, వరుసలు వరుసలుగా నిలబడి ఉంటాయి.",
  "Aravaiki paigaa raathi sthambhaalu, varusalu varusalugaa nilabadi untaayi.", 3, [
    P(CORRIDOR, "zoom_in")], tag="pillars")
B("ఒక్కో స్తంభం మీద ఒక్కో కథ. ఎక్కడ చూసినా శిల్పాలే.",
  "Okko sthambham meedha okko katha. Ekkada chuusinaa shilpaale.", 3, [
    P(SCULPT, "pan_left"), P(DANCER, "zoom_in", cue="శిల్పాలే")])
B("మధ్య స్తంభాల మీద, దాదాపు మనిషంత ఎత్తు సంగీతకారులు, నాట్యకారులు.",
  "Madhya sthambhaala meedha, dhaadhaapu manishantha etthu sangeethakaarulu, naatyakaarulu.", 3,
  scene=SPLIT(DANCER, "DANCERS", SCULPT, "CARVED PILLARS"), tag="musicians")
B("డప్పు కొడుతూ, నాట్యం చేస్తూ, రాయిలోనే ఊపిరి పీల్చుకుంటున్నట్టు ఉంటారు.",
  "Dappu koduthuu, naatyam chesthuu, raayilone oopiri peelchukuntunnattu untaaru.", 3, [
    P(DANCER, "zoom_in"),
    S("a life-size granite carving of a drummer and a dancer on a temple pillar", "a slow light sweep over the carving",
      "fine chisel marks, worn red colour wash, dust", "close-up, 85 mm lens", cue="నాట్యం")], tag="musicians")
B("ఇప్పుడు ఒక్కసారి తల పైకెత్తి చూడండి.",
  "Ippudu okkasaari thala paiketthi chuudandi.", 3, [
    P(CEIL3, "zoom_in")])
B("పైకప్పు మొత్తం రంగుల బొమ్మలే. రామాయణం, మహాభారతం, పురాణాల కథలు.",
  "Paikappu mottham rangula bommale. Raamaayanam, Mahaabhaaratham, puraanaala kathalu.", 3, [
    P(CEIL2, "pan_right"), P(CEIL1, "zoom_in", cue="మహాభారతం")], tag="murals")
B("సున్నం కలిపిన ప్లాస్టర్ పూర్తిగా ఆరాకే, దాని మీద రంగులు వేశారు.",
  "Sunnam kalipina plaster puurthigaa aaraake, daani meedha rangulu vesaaru.", 3, [
    P(CEIL2, "zoom_in"),
    S("a painter's hand with a fine brush adding ochre colour to a lime-plastered ceiling",
      "the brush draws the line of an eye", "lime plaster, pots of red and ochre colour, a lamp",
      "macro close-up, 85 mm lens", P="a painter's hand only, no face", L=LAMP, G=G_ARCH, label="FRESCO SECCO",
      cue="రంగులు")], tag="fresco")
B("టూరిజం మినిస్ట్రీ ప్రకారం, ఆ కాలం నాటి ఫ్రెస్కోల్లో ఇప్పుడు మిగిలినవి ఇవే.",
  "Tourism ministry prakaaram, aa kaalam naati frescollo ippudu migilinavi ive.", 3,
  scene=DOC("Incredible India (Ministry of Tourism): Lepakshi Temple", INC, "THE ONLY ONES LEFT",
            ["Remarkably, the temple houses the only surviving fresco paintings from this era, making it a true gem "
             "for art enthusiasts."],
            "the only surviving fresco paintings from this era"), tag="only_fresco")
B("శివపార్వతుల పెళ్లి, అర్జునుడు శివుడితోనే తలపడిన కిరాతార్జునీయం, చిన్ని కృష్ణుడు.",
  "Shivapaarvathula pelli, Arjunudu Shivudithone thalapadina Kiraathaarjuneeyam, chinni Krishnudu.", 3,
  scene=CHECK("ON THE CEILING", [("శివపార్వతుల పెళ్లి", True, 0.8), ("కిరాతార్జునీయం", True, 2.6),
                                 ("చిన్ని కృష్ణుడు", True, 4.6)]), tag="scenes")
B("కాలి బొటనవేలు నోట్లో పెట్టుకున్న ఆ చిన్ని కృష్ణుడిని చూస్తే, నవ్వొస్తుంది.",
  "Kaali botanavelu notlo pettukunna aa chinni Krishnudini chuusthe, navvosthundhi.", 3, [
    P(KRISHNA, "zoom_in"), P(WEDDING, "pan_left")], tag="scenes")
B("కానీ ఈ బొమ్మల్లో ఒకటి చూస్తే, కాసేపు మాట రాదు.",
  "Kaani ee bommallo okati chuusthe, kaasepu maata raadhu.", 3, [
    P(MUR1949, "zoom_in")])
B("భారీ వీరభద్రుడి బొమ్మ పక్కనే, గుడి కట్టించిన విరుపణ్ణ కూడా కనిపిస్తాడు!",
  "Bhaaree Veerabhadhrudi bomma pakkane, gudi kattinchina Virupanna kuudaa kanipisthaadu!", 3, [
    P(ATTEND, "zoom_in"),
    S("a faded 16th-century ceiling mural of a man in a tall turban with folded hands beside a colossal fierce god",
      "light falls on the painted figures", "ochre, red and black lime colours, cracked plaster",
      "close-up looking up, 50 mm lens", label="VIRUPANNA ON THE ROOF", label_te="పైకప్పు మీద విరుపణ్ణ",
      cue="విరుపణ్ణ")], reveal=True, tag="self_portrait")
B("అంటే గుడి కట్టిన మనిషి, ఇప్పటికీ ఆ పైకప్పు మీదే ఉన్నాడు.",
  "Ante gudi kattina manishi, ippatikii aa paikappu meedhe unnaadu.", 3, [
    P(CEIL4, "zoom_out")], tag="self_portrait")
B("ఇంకో బొమ్మ ముఖం గురించి, ఒక వింత మాట ఉంది.",
  "Inko bomma mukham gurinchi, oka vintha maata undhi.", 3, [
    P(CEIL1, "pan_right")], tag="face")
B("హాల్లో ఎక్కడ నిలబడినా, ఆ ముఖం మిమ్మల్నే చూస్తుందని ఆ పాత బ్రిటిష్ పుస్తకం అంటుంది.",
  "Haallo ekkada nilabadinaa, aa mukham mimmalne chuusthundhani aa paatha British pusthakam antundhi.", 3,
  scene=DOC(GAZ_T, GAZ, "THE FACE THAT WATCHES",
            ["One of the faces possesses the unusual characteristic of appearing to look full at the spectator from "
             "whatever point it is viewed."],
            "appearing to look full at the spectator from whatever point it is viewed"), tag="face")
B("ఇంకో శిల్పం చూడండి. గడ్డం కింద చేతులు పెట్టుకుని కూర్చున్న ఒక మనిషి.",
  "Inko shilpam chuudandi. Gaddam kindha chethulu pettukuni kuurchunna oka manishi.", 3, [
    S("a granite carving of a seated man resting his chin on his hands, on a temple pillar",
      "lamp light moves across the carved face", "oil stains on the stone, a marigold, worn edges",
      "close-up, 85 mm lens", L=LAMP, G=G_MYST)], tag="kuruba")
B("కూలీల జీతాల గొడవ వచ్చినప్పుడు, మధ్యలో నిలబడి తీర్చిన కురుబ పెద్ద ఇతనే అని కథ.",
  "Kuuleela jeethaala godava vacchinappudu, madhyalo nilabadi theerchina Kuruba peddha ithane ani katha.", 3, [
    S("16th-century stone workers arguing in a temple courtyard, an elderly shepherd raising his hand to calm them",
      "the old man speaks and the crowd falls quiet", "chisels on the ground, a wage basket of coins, dust",
      "wide shot, 35 mm lens", P=SCULPTORS + "; an elderly shepherd with a blanket on his shoulder in the middle",
      W=CLEAR, L=SUN, G=G_ARCH, label="KURUBA ELDER", label_te="కురుబ పెద్ద")], tag="kuruba")
B("అందుకే వందేళ్ల కిందట కూడా, ఇక్కడి కురుబలు ఆ విగ్రహానికి నూనె పోసి పూజించేవారు.",
  "Andhuke vandhella kindhata kuudaa, ikkadi Kurubalu aa vigrahaaniki nuune posi puujinchevaaru.", 3, [
    S("oil being poured over an old granite carving of a seated man, a brass lamp beside it",
      "a thin stream of oil runs down the carving", "a brass pot, flowers, glistening stone",
      "close-up, 50 mm lens", P="a hand with a brass pot only, no face", L=LAMP, G=G_WARM)], tag="kuruba")
B("అర్ధ మండపం దాటితే గర్భగుడి. లోపల వీరభద్ర స్వామి.",
  "Ardha mandapam dhaatithe garbhagudi. Lopala Veerabhadhra swaami.", 3, [
    P(INSIDE, "zoom_in"),
    S("a dark temple sanctum doorway with oil lamps glowing deep inside", "the lamps flicker at the far end",
      "carved door frame, brass bells, flowers", "symmetrical shot, 35 mm lens", L=LAMP, G=G_MYST, cue="గర్భగుడి")])
B("ఇంత అందమైన మండపం. కానీ ఇక్కడే, ఒక స్తంభం మిగతా వాటిలా ఉండదు.",
  "Intha andhamaina mandapam. Kaani ikkade, oka sthambham migathaa vaatilaa undadhu.", 3, [
    P(CORRIDOR, "pan_right")])
B("ఆ స్తంభం దగ్గర నిలబడితే, మన లెక్క తప్పుతుంది.",
  "Aa sthambham dhaggara nilabadithe, mana lekka thapputhundhi.", 3, [
    P(HANG, "zoom_in")])

# ================================================================ 4 TESTING THE PILLAR
CUR.update(S=PILLAR, W=STILLAIR, L=SHAFT, G=G_MYST, P=NOBODY)
B("అదే ఆ వేలాడే స్తంభం. పైకప్పును మోస్తోంది, కానీ నేలను తాకుతున్నట్టు కనిపించదు.",
  "Adhe aa velaade sthambham. Paikappunu mosthondhi, kaani nelanu thaakuthunnattu kanipinchadhu.", 4,
  [CLIP(69)], reveal=True, tag="hang_claim")
B("దాని అడుగుకి, నేలకి మధ్య ఒక సన్నని ఖాళీ కనిపిస్తుంది.",
  "Daani aduguki, nelaki madhya oka sannani khaalii kanipisthundhi.", 4, [
    P(HANG, "zoom_in"),
    S("the base of a carved granite pillar a finger's width above a worn stone floor", "light shows through the gap",
      "dust on the floor, the carved base edge", "floor-level macro, 85 mm lens", label="THE GAP", label_te="ఖాళీ",
      cue="ఖాళీ")], tag="hang_claim")
B("ఆ ఖాళీలోంచి ఒక పేపర్ కానీ, గుడ్డ కానీ అటు నుంచి ఇటు దూర్చొచ్చు.",
  "Aa khaaleelonchi oka paper kaani, gudda kaani atu nunchi itu dhuurchocchu.", 4,
  scene=CHECK("THE CLOTH TEST", [("పేపర్", True, 1.2), ("గుడ్డ", True, 2.6), ("అటు నుంచి ఇటు", True, 3.8)]),
  tag="cloth")
B("అక్కడ ఎప్పుడూ ఒక చిన్న క్యూ. ప్రతి ఒక్కరూ ఆ టెస్ట్ చేసి చూస్తారు.",
  "Akkada eppuduu oka chinna queue. Prathi okkaruu aa test chesi chuusthaaru.", 4, [
    S("a short line of pilgrims waiting by a carved pillar, one kneeling with a cloth", "the kneeling one slides the cloth",
      "sandals left by the wall, a brass bell, a child pointing", "medium wide shot from behind, 35 mm lens",
      P=PILGRIMS), F("temple india devotees", COURTYARD)], tag="cloth")
B("నిజంగా ఇది ఎలా సాధ్యం? ఒక్కసారి ఆలోచించండి.",
  "Nijamgaa idhi elaa saadhyam? Okkasaari aalochinchandi.", 4, [
    P(CORRIDOR, "zoom_in")])
B("బరువైన గ్రానైట్ స్తంభం. పైన రాతి దూలాలు. కింద... ఏ ఆధారమూ లేదా?",
  "Baruvaina granite sthambham. Paina raathi dhuulaalu. Kindha... e aadhaaramuu ledhaa?", 4,
  scene=SPLIT(NATYA_CEIL, "THE ROOF", HANG, "THE FLOOR?"))
B("ఒక్క అంగుళం కదిలినా, పైన ఉన్న రాతి దూలాలు జారిపోవాలి కదా?",
  "Okka angulam kadhilinaa, paina unna raathi dhuulaalu jaaripovaali kadhaa?", 4, [
    S("heavy carved granite beams resting on pillar tops, seen from below", "dust drifts down in a light beam",
      "the joints between the stone beams, old paint on the ceiling", "low-angle shot, 24 mm lens", Sx=HALL)])
B("మరి వందల ఏళ్లుగా ఆ పైకప్పు ఎందుకు కూలలేదు?",
  "Mari vandhala ellugaa aa paikappu endhuku kuulaledhu?", 4, [
    P(NATYA_CEIL, "zoom_out")])
B("ఒక బ్రిటిష్ ఇంజనీర్ ఈ స్తంభాన్ని కదిపాడట. లేపాక్షిలో వినిపించే వింత కథ ఇది.",
  "Oka British engineer ee sthambhaanni kadhipaadata. Lepaakshilo vinipinche vintha katha idhi.", 4, [
    S("an old sepia-toned photograph style scene of a colonial engineer with a theodolite outside a stone temple",
      "the engineer sets up his instrument", "a tripod, a leather notebook, a sola topi", "wide shot, 35 mm lens",
      P=ENGINEER, Sx=TEMPLE, W=CLEAR, L=SUN, G=G_ARCH)], tag="engineer")
B("ఆ ఇంజనీర్, ఈ స్తంభం సీక్రెట్ కనిపెట్టాలని కొలతలు తీశాడట.",
  "Aa engineer, ee sthambham secret kanipettaalani kolathalu theesaadata.", 4, [CLIP(78)], tag="engineer")
B("ఆ ప్రయత్నంలో స్తంభం కాస్త జరిగిపోయిందని, అందుకే ఇప్పుడు ఇలా ఉందని కథ.",
  "Aa prayathnamlo sthambham kaastha jarigipoyindhani, andhuke ippudu ilaa undhani katha.", 4, [
    S("a carved granite pillar shifting a little on its base, dust falling from the joint above",
      "the pillar base slides a few millimetres", "a crowbar on the floor, falling dust", "low close-up, 50 mm lens",
      P="the engineer's boots and hands only, no face", label="MOVED?", label_te="జరిగిందా?")], reveal=True,
  tag="engineer")
B("ఇంకో కథ ఇంకా షాక్. ఆ దెబ్బకి ఇంకో పది స్తంభాలు కూడా కదిలాయట!",
  "Inko katha inkaa shock. Aa dhebbaki inko padhi sthambhaalu kuudaa kadhilaayata!", 4, [
    S("a row of carved granite pillars with dust falling from their tops", "dust shakes loose all along the row",
      "falling dust in a light beam, cracked plaster", "wide shot, 24 mm lens", Sx=HALL, label="10 MORE PILLARS")],
  tag="ten")
B("అప్పుడే అతనికి అర్థమైందట. ప్రతి స్తంభం, మొత్తం బరువును బ్యాలెన్స్ చేస్తోందని.",
  "Appude athaniki arthamaindhata. Prathi sthambham, mottham baruvunu balance chesthondhani.", 4, [
    S("a hand-drawn engineering sketch of pillars and beams with arrows of weight", "a pencil traces the load lines",
      "graph paper, a ruler, an oil lamp", "top-down shot, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_ARCH,
      label="BALANCE")], tag="ten")
B("కానీ ఆగండి. ఈ ఇంజనీర్ కథకి, పేరు గానీ తేదీ గానీ ఎక్కడా లేదు.",
  "Kaani aagandi. Ee engineer kathaki, peru gaanii thedhii gaanii ekkadaa ledhu.", 4,
  scene=CHECK("ENGINEER STORY: PROOF?", [("ఇంజనీర్ పేరు", False, 1.4), ("తేదీ", False, 2.6),
                                         ("రిపోర్ట్", False, 3.6)]), tag="engineer")
B("ఇది గుడిలో వినిపించే కథ మాత్రమే. దానికి ఒక్క ఆధారమూ దొరకలేదు.",
  "Idhi gudilo vinipinche katha maathrame. Daaniki okka aadhaaramuu dhorakaledhu.", 4, [
    P(KAL3, "zoom_in")], tag="engineer")
B("అదే పాత బ్రిటిష్ పుస్తకంలో, ఈ స్తంభం గురించి ఇంకో లైన్ ఉంది. అది ఏంటి?",
  "Adhe paatha British pusthakamlo, ee sthambham gurinchi inko line undhi. Adhi enti?", 4, [
    S("an old district gazetteer open on a desk, one line under a magnifying glass still in shadow",
      "a lamp is moved closer", "yellowed paper, a ribbon bookmark", "macro shot, 85 mm lens", Sx=ARCHIVE, L=LAMP,
      G=G_ARCH)])
B("ఈ వీడియో చివర్లో ఆ లైన్ చూపిస్తాను. అప్పటిదాకా మీరూ ఒక గెస్ చేయండి.",
  "Ee video chivarlo aa line chuupisthaanu. Appatidhaakaa meeruu oka guess cheyandi.", 4, [
    P(HANG, "zoom_out")])
CTA_AT = len(beats)     # the mid-video request goes here (end of chapter 4, before the Nandi chapter)

# ================================================================ 5 ONE STONE
CUR.update(S=NANDI, W=CLEAR, L=GOLD, G=G_WARM, P=NOBODY)
B("గుడి నుంచి కొంచెం దూరం వెళ్తే, రోడ్డు పక్కనే ఒక భారీ నంది కూర్చుని ఉంటుంది.",
  "Gudi nunchi konchem dhuuram velthe, roddu pakkane oka bhaaree Nandhi kuurchuni untundhi.", 5,
  [CLIP(88)], tag="nandi")
B("ఎత్తు దాదాపు పదిహేను అడుగులు. పొడవు దాదాపు ఇరవై ఏడు అడుగులు.",
  "Etthu dhaadhaapu padhihenu adugulu. Podavu dhaadhaapu iravai edu adugulu.", 5,
  scene=DOC(GAZ_T, GAZ, "15 FEET HIGH, 27 LONG",
            ["It is a remarkable piece of work, being about fifteen feet high, some twenty-seven in length and "
             "finished with great care."],
            "about fifteen feet high, some twenty-seven in length"), tag="nandi_size", callout="27 FT",
  sub="ONE STONE")
B("అంటే మామూలు మనిషి ఎత్తుకి దాదాపు మూడు రెట్లు.",
  "Ante maamuulu manishi etthuki dhaadhaapu muudu retlu.", 5, [
    P(NANDI1, "zoom_out")], tag="nandi_size")
B("ఇంత పెద్ద నందిని, ఒకే ఒక్క రాయి నుంచి చెక్కారు.",
  "Intha peddha Nandhini, oke okka raayi nunchi chekkaaru.", 5, [
    P(NANDI2, "zoom_in"), F("lepakshi nandi", NANDI4)], tag="nandi")
B("మన దేశంలో ఏకశిలా నందుల్లో, అతి పెద్దవాటిలో ఇది ఒకటి.",
  "Mana dheshamlo ekashilaa Nandhullo, athi peddhavaatilo idhi okati.", 5, [
    P(NANDI4, "pan_right")], tag="largest")
B("మెడలో గంటల దండ, హారాలు... ఒక్కో గీతా ఎంతో జాగ్రత్తగా చెక్కారు.",
  "Medalo gantala dhanda, haaraalu... okko geethaa entho jaagratthagaa chekkaaru.", 5, [
    P(NANDI3, "zoom_in"),
    S("close-up of a carved bell garland and necklace on the neck of a giant granite bull",
      "sunlight slides over the carved bells", "fine chisel lines, lichen, warm stone", "macro, 85 mm lens",
      cue="హారాలు")], tag="bells")
B("ఇంకో విషయం, ఈ నంది పడమర వైపు చూస్తోంది. గుడిలోని నాగలింగం వైపు.",
  "Inko vishayam, ee Nandhi padamara vaipu chuusthondhi. Gudiloni Naagalingam vaipu.", 5,
  scene=MAP([(NANDI_LL, "NANDI", 0.8), (TEMPLE_LL, "NAGA LINGA", 2.6)], [[77.605, 13.799], [77.616, 13.806]],
            [(NANDI_LL, TEMPLE_LL, 3.0)]), tag="faces_west")
B("ఇంత పనిని, భోజనం కోసం ఎదురుచూస్తూ ఖాళీ టైమ్‌లో చెక్కేశారని కథ!",
  "Intha panini, bhojanam kosam edhuruchuusthuu khaalii timelo chekkesaarani katha!", 5, [
    S("16th-century stonemasons resting in the shade of a half-carved giant stone bull, waiting for food",
      "one of them taps the stone idly while the others watch the road", "clay water pots, chisels, a banana leaf",
      "wide shot, 35 mm lens", P=SCULPTORS, L=SUN, G=G_ARCH)], tag="nandi_meal")
B("నంది ఎదురుచూస్తున్న ఆ నాగలింగం దగ్గరికి, ఇప్పుడు మనమూ వెళ్దాం.",
  "Nandhi edhuruchuusthunna aa Naagalingam dhaggariki, ippudu manamuu veldhaam.", 5, [
    P(NAGA1, "zoom_in")])
CUR.update(S=NAGA, W=CLEAR, L=SUN, G=G_MYST)
B("ఒక పెద్ద శివలింగం. దాని మీద గొడుగులా ఏడు పడగల నాగుపాము.",
  "Oka peddha Shivalingam. Daani meedha godugulaa edu padagala naagupaamu.", 5,
  [CLIP(97, "7 HOODS", "ఏడు పడగలు")], tag="naga")
B("నల్లటి రాతి లింగం, దాని మీద ఒకే బండ నుంచి చెక్కిన పాము పడగలు.",
  "Nallati raathi lingam, daani meedha oke banda nunchi chekkina paamu padagalu.", 5, [
    P(NAGA2, "zoom_in"), P(NAGA3, "pan_left", cue="పడగలు")], tag="naga")
B("లేపాక్షి నాగలింగం వెనుక ఒక సరదా కథ ఉంది. ఒక శిల్పి భోజనం కోసం ఎదురుచూస్తున్నాడట.",
  "Lepaakshi Naagalingam venuka oka saradhaa katha undhi. Oka shilpi bhojanam kosam edhuruchuusthunnaadata.", 5, [
    S("a young 16th-century stonemason sitting by a granite boulder, hungry, looking toward a village hut",
      "he picks up his chisel while he waits", "a chisel and mallet, an empty banana leaf, smoke from a hut",
      "medium shot from the side, 50 mm lens", P="a young stonemason seen from the side, face turned away",
      L=SUN, G=G_ARCH)], tag="naga_meal")
B("వాళ్ల అమ్మ వంట పూర్తిచేసేలోపే, ఈ నాగుపామును చెక్కేశాడట.",
  "Vaalla amma vanta puurthichesele, ee naagupaamunu chekkesaadata.", 5, [
    S("seven cobra hoods emerging from a granite boulder under a chisel", "chips fly as the last hood takes shape",
      "stone chips, a mallet, afternoon light", "close-up, 50 mm lens", P="a stonemason's hands only, no face",
      label="ONE MEAL", label_te="ఒక్క భోజనం")], tag="naga_meal")
B("అమ్మ భోజనం తెచ్చింది. ఆ శిల్పం చూసి నోరెళ్లబెట్టింది.",
  "Amma bhojanam tecchindhi. Aa shilpam chuusi norellabettindhi.", 5, [
    S("an elderly village woman in a cotton saree carrying a food pot, stopped before a carved seven-hooded cobra",
      "she stops, amazed, the pot in her hands", "a brass food pot, a banana leaf, the carved hoods",
      "wide shot from behind, 35 mm lens", P="an elderly Telugu woman in a cotton saree seen from behind",
      L=GOLD, G=G_WARM)], tag="naga_meal")
B("ఆ పొగడ్తకే దిష్టి తగిలి, కింద ఉన్న రాతి పీఠం పగిలిపోయిందట.",
  "Aa pogadthake dhishti thagili, kindha unna raathi peetham pagilipoyindhata.", 5, [
    S("a crack splitting a massive granite base under a carved cobra and linga", "a thin crack runs across the base",
      "falling grit, a dark line in the stone", "low close-up, 50 mm lens", label="SPLIT", label_te="పగులు")],
  tag="naga_meal")
B("కథ నిజమో కాదో తెలియదు. కానీ ఆ పీఠంలో పగులు మాత్రం నిజంగానే ఉంది.",
  "Katha nijamo kaadho theliyadhu. Kaani aa peethamlo pagulu maathram nijamgaane undhi.", 5,
  scene=DOC(GAZ_T, GAZ, "THE BASE IS SPLIT",
            ["To the south of the main shrine is a huge nagalingam shrouded by a great seven-headed cobra cut out of "
             "the rock and standing on a massive granite base.", "The base is split"],
            "The base is split"), tag=["naga", "split"])
B("ఒక్క భోజనం టైమ్‌లో ఏడు పడగలా? మీరైతే నమ్ముతారా?",
  "Okka bhojanam timelo edu padagalaa? Meeraithe nammuthaaraa?", 5, [
    P(NAGA3, "zoom_in")], tag="naga_meal")
CUR.update(S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)
B("దగ్గర్లోనే ఇంకో బండ మీద, ఒక పెద్ద వినాయకుడిని కూడా చెక్కారు.",
  "Dhaggarlone inko banda meedha, oka peddha Vinaayakudini kuudaa chekkaaru.", 5, [
    P(GANESHA, "zoom_in")], tag="ganesha")
B("గోడ మీద ఇంకో వింత. ఒక సాలీడు, ఒక పాము, ఒక ఏనుగు.",
  "Goda meedha inko vintha. Oka saaleedu, oka paamu, oka enugu.", 5, [
    P(KALA, "zoom_in")], tag="kalahasti")
B("మూడూ కలిసి, ఒకే శివలింగాన్ని పూజిస్తున్నాయి.",
  "Muuduu kalisi, oke Shivalingaanni puujisthunnaayi.", 5, [
    P(KALA, "pan_right"),
    S("a granite relief of a spider, a cobra and an elephant worshipping a Shiva linga", "light sweeps over the relief",
      "worn carving, lichen, a flower offering", "close-up, 50 mm lens", cue="శివలింగాన్ని")], tag="kalahasti")
B("ఇది మన శ్రీకాళహస్తి పురాణ కథను గుర్తుచేస్తుంది.",
  "Idhi mana Shreekaalahasthi puraana kathanu gurthuchesthundhi.", 5, [
    F("andhra pradesh temple town", KALA)], tag="kalahasti")
B("దాదాపు ఇరవై శాసనాలు. ఎక్కువగా తెలుగు అక్షరాల్లో, కన్నడవి కూడా ఉన్నాయి.",
  "Dhaadhaapu iravai shaasanaalu. Ekkuvagaa Telugu aksharaallo, Kannadavi kuudaa unnaayi.", 5,
  scene=CHECK("ABOUT 20 INSCRIPTIONS", [("తెలుగు అక్షరాలు", True, 1.6), ("కన్నడ శాసనాలు", True, 3.0),
                                        ("దానాల వివరాలు", True, 4.2)]), tag=["inscr", "inscr20"])
B("గుడికి ఎవరెవరు ఏమేం దానాలు ఇచ్చారో, ఆ రాతలే చెబుతాయి.",
  "Gudiki evarevaru emem dhaanaalu icchaaro, aa raathale chebuthaayi.", 5, [
    S("long lines of old Telugu-Kannada letters carved on the outer granite wall of a temple",
      "low sunlight rakes across the carved letters", "worn edges, lichen, a few flowers at the foot of the wall",
      "close-up along the wall, 50 mm lens", label="INSCRIPTIONS", label_te="శాసనాలు")], tag="inscr20")
B("గుడి గోడల మీద ఆ రాతలు ఇప్పటికీ చదవొచ్చు.",
  "Gudi godala meedha aa raathalu ippatikii chadhavocchu.", 5, [
    P(FRONT, "pan_left")], tag="inscr")
B("కానీ ఈ అందమైన గుడి వెనుక, ఒక రక్తపు కథ దాగి ఉంది.",
  "Kaani ee andhamaina gudi venuka, oka rakthapu katha dhaagi undhi.", 5, [
    S("a dark temple wall at night with two faint stains, a single lamp below", "the lamp gutters",
      "cobwebs, a cracked stone, smoke", "slow push-in, 50 mm lens", Sx=WALL, L=LAMP, G=G_MYST)])

# ================================================================ 6 THE EYES, AND THE ANSWER
CUR.update(S=WALL, W=STILLAIR, L=LAMP, G=G_MYST, P=NOBODY)
B("గుర్తుందా? మొదట్లో గోడ మీద రెండు మరకల గురించి చెప్పాను.",
  "Gurthundhaa? Modhatlo goda meedha rendu marakala gurinchi cheppaanu.", 6, [
    P(KAL1, "zoom_in")])
B("ఒక కోశాధికారి రాజు ఖజానా ఖాళీ చేశాడు. ఆ డబ్బుతో, రాజు లేనప్పుడు గుడి కట్టాడని కథ.",
  "Oka koshaadhikaari raaju khajaanaa khaalii chesaadu. Aa dabbutho, raaju lenappudu gudi kattaadani katha.", 6, [
    S("a treasury official seen from behind handing a bag of gold coins to a master builder at night",
      "coins spill from the bag in lamp light", "a ledger, iron chests, a lamp", "medium shot, 50 mm lens",
      P=OFFICIAL, Sx=TREASURY, label="TREASURY MONEY", label_te="ఖజానా డబ్బు")], tag="eyes")
B("అతని పేరు విరుపణ్ణ. గుడి దాదాపు పూర్తయింది, కళ్యాణ మండపం పని మాత్రమే మిగిలింది.",
  "Athani peru Virupanna. Gudi dhaadhaapu puurthayindhi, kalyaana mandapam pani maathrame migilindhi.", 6, [
    P(KAL2, "zoom_in")], tag="eyes")
B("రాజు తిరిగొచ్చాడు. ఖజానా ఖాళీ. సీన్ రివర్స్ అయ్యింది.",
  "Raaju thirigocchaadu. Khajaanaa khaalii. Seen reverse ayyindhi.", 6, [
    S("empty iron-bound treasure chests standing open in a dim treasury", "a king's shadow falls across the chests",
      "a few scattered coins, a toppled lamp", "low-angle wide shot, 24 mm lens", P=KING, Sx=TREASURY,
      label="EMPTY", label_te="ఖాళీ")], tag="eyes")
B("కోపంతో రాజు ఆజ్ఞ వేశాడు... విరుపణ్ణ కళ్లు పీకేయాలి! ఎవరూ ఊహించని శిక్ష.",
  "Kopamtho raaju aajna vesaadu... Virupanna kallu peekeyaali! Evaruu uuhinchani shiksha.", 6, [
    S("a king's raised hand in silhouette against a lamp-lit court", "the order is given",
      "a fallen palm-leaf, guards' spears in shadow", "silhouette close-up, 50 mm lens", P=KING, Sx=COURT,
      G=G_MYST)], tag="eyes")
B("ఆ ఆజ్ఞ విన్న వెంటనే, విరుపణ్ణ తన కళ్లను తానే పీకి, గోడకేసి కొట్టాడని కథ.",
  "Aa aajna vinna ventane, Virupanna thana kallanu thaane peeki, godakesi kottaadani katha.", 6, [
    S("the shadow of a man on a temple wall, his hands thrown toward the stone", "the shadow strikes the wall",
      "a lamp, the edge of the unfinished hall, falling dust", "wide shot, 35 mm lens", P=OFFICIAL, G=G_MYST)],
  reveal=True, tag="eyes")
B("ఆ గోడ మీది రెండు మరకలు అవే అని, ఊరంతా నమ్ముతుంది.",
  "Aa goda meedhi rendu marakalu ave ani, oorantha nammuthundhi.", 6,
  scene=DOC(GAZ_T, GAZ, "THEY SWEATED BLOOD?",
            ["These stains are declared to have sweated blood in former times."],
            "sweated blood in former times"), tag="eyes")
B("ఒకప్పుడు వాటి నుంచి రక్తం కారేదట. ఆ మరకలు నిజంగా కళ్లవేనా, లేక ఇంకేదైనా?",
  "Okappudu vaati nunchi raktham kaaredhata. Aa marakalu nijamgaa kallavenaa, leka inkedhainaa?", 6, [
    S("two dark stains on a granite wall glistening in lamp light", "the lamp flame bends and the stains shine",
      "rough stone, a faint red tint, smoke", "close-up, 85 mm lens", label="BLOOD?", label_te="రక్తమా?")],
  tag="eyes")
B("కళ్లు పోయాక విరుపణ్ణ ఎక్కువ కాలం బతకలేదని, లేపాక్షిలోనే చనిపోయాడని అదే కథ.",
  "Kallu poyaaka Virupanna ekkuva kaalam bathakaledhani, Lepaakshilone chanipoyaadani adhe katha.", 6, [
    P(KAL4, "zoom_out")], tag="died")
B("అందుకే కొందరు, లేప అక్షి అంటే పూత పూసిన కన్ను అని కూడా అంటారు.",
  "Andhuke kondharu, Lepa Akshi ante puutha puusina kannu ani kuudaa antaaru.", 6, [
    S("a single painted eye on an old lime-plastered wall, ochre and black", "lamp light passes over the eye",
      "cracked plaster, faded colour", "macro close-up, 85 mm lens", G=G_ARCH, label="LEPA AKSHI",
      label_te="పూసిన కన్ను")], tag="lepa_akshi")
B("కానీ ఒక్క మాటలో చెప్పాలంటే, పేరు వెనుక ఒక్క కథ కాదు, రెండు. ఏది నిజమో ఎవరూ పక్కాగా చెప్పలేరు.",
  "Kaani okka maatalo cheppaalante, peru venuka okka katha kaadhu, rendu. Edhi nijamo evaruu pakkaagaa cheppaleru.", 6, [
    P(OLD1951, "pan_right")], tag="lepa_akshi")
B("కళ్ల కథకి చరిత్రలో ఆధారం లేదు. కానీ ఒక్కటి పక్కా, కళ్యాణ మండపం పూర్తి కాలేదు.",
  "Kalla kathaki charithralo aadhaaram ledhu. Kaani okkati pakkaa, kalyaana mandapam puurthi kaaledhu.", 6,
  scene=CHECK("THE EYES STORY", [("చరిత్రలో ఆధారం", False, 1.4), ("కళ్యాణ మండపం పూర్తి", False, 3.6)]),
  tag=["eyes", "unfinished"])
B("శివపార్వతుల పెళ్లి కోసమే ఈ మండపం అని, భక్తుల నమ్మకం.",
  "Shivapaarvathula pelli kosame ee mandapam ani, bhakthula nammakam.", 6, [
    P(KAL3, "zoom_in"), P(WEDDING, "pan_left", cue="పెళ్లి")], tag="wedding_hall")
CUR.update(S=KALYANA, W=CLEAR, L=GOLD, G=G_WARM)
B("ఎత్తైన చెక్కిన స్తంభాలు నిలబెట్టారు. కానీ వాటి మీద పైకప్పు ఎప్పుడూ రాలేదు.",
  "Etthaina chekkina sthambhaalu nilabettaaru. Kaani vaati meedha paikappu eppuduu raaledhu.", 6,
  [CLIP(126)], tag="unfinished")
B("ఐదు వందల ఏళ్లుగా, ఆ స్తంభాలకు ఆకాశమే కప్పు.",
  "Aidu vandala ellugaa, aa sthambhaalaku aakaashame kappu.", 6, [
    P(KAL2, "zoom_out"), F("blue sky clouds timelapse", KAL4)], tag="unfinished")
B("పని ఎందుకు ఆగిపోయింది? ఆ శిక్ష వల్లేనా? ఎవరికీ పక్కాగా తెలియదు.",
  "Pani endhuku aagipoyindhi? Aa shiksha valle naa? Evarikii pakkaagaa theliyadhu.", 6, [
    P(KAL1, "pan_right")], tag="unfinished")
B("ఒకప్పుడు గుడి చుట్టూ ఇంకెన్నో మండపాలు ఉండేవి.",
  "Okappudu gudi chuttuu inkenno mandapaalu undevi.", 6, [
    P(REMAINS, "zoom_in")], tag="mantapams")
B("వాటి రాళ్లతోనే, పక్కనే ఉన్న ఊరి ఇళ్లు కట్టారని ఇంకో కథ.",
  "Vaati raallathone, pakkane unna oori illu kattaarani inko katha.", 6, [
    F("andhra pradesh village houses", AERIAL),
    S("old village houses with walls of reused carved granite blocks", "a carved stone shows in a house wall",
      "red soil lane, a cow, a palm tree", "medium shot, 35 mm lens", Sx=ROAD, cue="ఇళ్లు")], tag="mantapams")
B("ఇంత జరిగినా, ఈ గుడిని ప్రపంచం మర్చిపోలేదు.",
  "Intha jariginaa, ee gudini prapancham marchipoledhu.", 6, [
    P(AERIAL, "zoom_out")])
B("రెండు వేల ఇరవై రెండులో, యునెస్కో టెంటేటివ్ లిస్ట్‌లో లేపాక్షి చోటు దక్కించుకుంది.",
  "Rendu vela iravai rendulo, UNESCO tentative listlo Lepaakshi chotu dhakkinchukundhi.", 6,
  scene=DOC("Lepakshi on tentative list of UNESCO World Heritage", HAN, "UNESCO TENTATIVE LIST",
            ["This is one of the three included in the tentative list of the World Heritage Structures of the "
             "UNESCO along with the geoglyphs of Konkan region and the Jingkieng jri Living Roots Bridge of "
             "Meghalaya."],
            "included in the tentative list of the World Heritage Structures of the UNESCO",
            style="news", outlet="The Hans India", date="30 Mar 2022"), tag="unesco", callout="2022",
  sub="UNESCO TENTATIVE LIST")
B("వీరభద్ర గుడి, ఏకశిలా నంది, రెండూ కలిపి. వరల్డ్ హెరిటేజ్ వైపు మొదటి అడుగు అది.",
  "Veerabhadhra gudi, ekashilaa Nandhi, renduu kalipi. World heritage vaipu modhati adugu adhi.", 6, [
    P(NANDI1, "zoom_in"), P(FRONT, "pan_right", cue="గుడి")], tag="unesco")
B("ఇక మనం మొదలుపెట్టిన ప్రశ్నకి వద్దాం. ఆ స్తంభం నిజంగా గాల్లో ఉందా?",
  "Ika manam modhalupettina prashnaki vaddhaam. Aa sthambham nijamgaa gaallo undhaa?", 6,
  scene=CHECK("THE QUESTION", [("నేలను తాకుతోందా?", False, 2.8)]))
B("పంతొమ్మిది వందల ఐదు నాటి ఆ పుస్తకం, తర్వాతి లైన్‌లో ఇలా రాసింది.",
  "Panthommidhi vandala aidu naati aa pusthakam, tharvaathi lainlo ilaa raasindhi.", 6,
  scene=DOC(GAZ_T, GAZ, "ONE CORNER ON THE GROUND",
            ["Two of the pillars in this mantapam have only one corner resting on the ground.",
             "they were wont to pretend to pass a cloth beneath them, managing the matter so adroitly that the "
             "cloth seemed really to pass right under the whole of the pillars."],
            "Two of the pillars in this mantapam have only one corner resting on the ground."),
  tag=["answer", "trick"])
B("ఆ రికార్డు ప్రకారం, స్తంభం ఒక మూల నేలను తాకుతూనే ఉంది... అసలు నిజం అదే.",
  "Aa record prakaaram, sthambham oka muula nelanu thaakuthune undhi... asalu nijam adhe.", 6,
  [CLIP(136)], reveal=True, tag="answer")
B("ఇంకో షాక్. ఆ పుస్తకం లెక్క ప్రకారం, అలాంటి స్తంభాలు ఒకటి కాదు, రెండు.",
  "Inko shock. Aa pusthakam lekka prakaaram, alaanti sthambhaalu okati kaadhu, rendu.", 6, [
    P(CORRIDOR, "zoom_in"), P(HANG, "zoom_in", cue="రెండు")], tag="answer")
B("ఒకప్పుడు గుడి సిబ్బంది, గుడ్డ మొత్తం కింద నుంచి వెళ్లినట్టు నేర్పుగా చూపించేవారట.",
  "Okappudu gudi sibbandhi, gudda mottham kindha nunchi vellinattu nerpugaa chuupinchevaarata.", 6, [
    S("a temple attendant of the early 1900s kneeling at a pillar, sliding a cloth with a quick flourish",
      "the cloth whips through at an angle", "a lamp, a brass plate, onlookers' feet", "low medium shot, 50 mm lens",
      P="a temple attendant in a white dhoti seen from behind, onlookers' feet only", Sx=PILLAR, L=SHAFT,
      G=G_ARCH, label="THE TRICK", label_te="ట్రిక్")], tag="trick")
B("అయినా ఒక మూల మీద అంత బరువు, ఐదు వందల ఏళ్లు. ఇది శిల్పుల తెలివా, లక్కా? కామెంట్‌లో చెప్పండి.",
  "Ayinaa oka muula meedha antha baruvu, aidu vandala ellu. Idhi shilpula thelivaa, lakkaa? Commentlo cheppandi.",
  6, [P(HANG, "zoom_out"), P(NATYA_CEIL, "zoom_in", cue="శిల్పుల")])
B("మన నేల దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana nela dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 6, [
    P(AERIAL, "zoom_out")])


# ================================================================ PROOF TABLE
def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("The Veerabhadra temple and the monolithic Nandi of Lepakshi were put on UNESCO's World Heritage Tentative List "
      "(submitted 17/02/2022; reported on 30 March 2022).", ["unesco"], "fact", [UNE, HAN],
      "This is one of the three included in the tentative list of the World Heritage Structures of the UNESCO"),
    C("An inscription records that the temple was built in AD 1538 by Virupanna, so it is close to 500 years old; the "
      "Tribune gives 1530-1545.", ["y1538", "age"], "fact", [GAZ, TRI],
      "records that it was constructed in A. D. 1538 by a"),
    C("The temple was built by two brothers, Virupanna and Veeranna.", ["brothers"], "fact", [INC, TRI, HAN],
      "built by Virupanna and Veerana, two brothers who were governors under the Vijayanagara Empire"),
    C("The builders served under the Vijayanagara king Achyuta Deva Raya (Achyutaraya, 1529-42).", ["achyuta"],
      "fact", [INC, TRI, UNE],
      "Records indicate that Virupanna, an officer serving King Achyuta Raya, and his brother Veeranna, were most "
      "likely responsible for the temple"),
    C("Story: Virupanna was treasurer at Penukonda.", ["treasurer"], "legend", [GAZ, TRI],
      "The story goes that this Virupanna was treasurer at Penukonda"),
    C("Lepakshi lay in the Vijayanagara empire and the temple is in the Vijayanagara style.", ["vijay"], "fact",
      [GAZ, UNE, INC], "Lepakshi Temple is a masterpiece of Vijayanagara architecture."),
    C("The temple stands on a tortoise-shaped granite hill called Kurmasaila (Kurmasailam).", ["kurma"], "fact",
      [UNE, HAN, TRI], "Built on a tortoise shaped rocky hill called Kurmasailam"),
    C("The temple is dedicated to Veerabhadra, a fierce form of Shiva, shown armed and with a garland of skulls.",
      ["veerabhadra"], "fact", [INC, TRI, UNE],
      "Dedicated to Lord Veerabhadra, a fierce form of Lord Shiva, this 16th-century marvel flourished under the "
      "reign of the Vijayanagara kings."),
    C("The temple is in trikuta style: Veerabhadra, Papanaseswara and Raghunatha shrines on one platform; the complex "
      "also has shrines to Parvati, Ramalinga and Hanumalinga.", ["shrines"], "fact", [UNE, INC],
      "the temple complex has shrines dedicated to Papanasesvara, Raghunatha, Parvati, Ramalinga, and Hanumalinga, "
      "in addition to Veerabhadra"),
    C("The natya mandapa (dance hall) is the most ornate structure of the temple.", ["natya"], "fact", [UNE, INC],
      "Prepare to be dazzled by the Natya Mandapa (dance pavilion), the most ornate structure within the temple "
      "complex."),
    C("The hall stands on more than sixty carved pillars (66 by the 1905 gazetteer, 69 by the Tribune, 70 by the Hans "
      "India).", ["pillars"], "fact", [GAZ, TRI, HAN], "Actually, sixty-nine pillars support the ceiling."),
    C("The central pillars of the hall bear almost life-size carvings of musicians and dancers.", ["musicians"],
      "fact", [GAZ, UNE],
      "the central series bear almost life-size representations of musicians and dancers"),
    C("The hall's roof is covered with paintings of scenes from the Ramayana, the Mahabharata and the Puranas.",
      ["murals"], "fact", [UNE, INC, GAZ],
      "Its ceilings are adorned with breathtaking murals depicting scenes from the Mahabharata, Ramayana, and Puranas."),
    C("The murals are fresco-secco: the colours went on after the lime plaster had fully dried.", ["fresco"], "fact",
      [LHI, UNE], "This means that the paintings cannot be considered true frescoes, since the pigments were only "
                  "added after the plaster base had fully dried."),
    C("The temple holds the only surviving fresco paintings of the mid-Vijayanagara period.", ["only_fresco"], "fact",
      [UNE, INC], "Remarkably, the temple houses the only surviving fresco paintings from this era"),
    C("The murals include Shiva and Parvati's wedding, the Kiratarjuniya (Arjuna fighting Shiva) and infant Krishna "
      "sucking his toe.", ["scenes"], "fact", [UNE, INC],
      "Here you can witness Lord Krishna as an infant playfully sucking his toe"),
    C("The ceiling murals show the donor Virupanna beside Veerabhadra (Dallapiccola: the colossal Virabhadra flanked by "
      "the donor and his wife; UNESCO: Virupanna and his brothers worshipping Veerabhadra).", ["self_portrait"],
      "fact", [LHI, UNE],
      "This depicts the colossal figure of Virabhadra flanked by the temple donor, identified as Virapanna, and his "
      "wife"),
    C("One painted face in the roof murals is said to look at the viewer from wherever it is seen.", ["face"],
      "legend", [GAZ, UNE],
      "One of the faces possesses the unusual characteristic of appearing to look full at the spectator from "
      "whatever point it is viewed."),
    C("A carved man resting his chin on his hands is said to be a Kuruba who mediated a wage dispute; in 1905 the "
      "local Kurubas still bathed it in oil and worshipped it.", ["kuruba"], "legend", [GAZ, UNE],
      "which is said to represent a Kuruba who once acted as a mediator between the builder of the temple and his"),
    C("Devotees slide a cloth or paper through the small gap under the hanging pillar.", ["cloth"], "fact",
      [TRI, GAZ, OUT, HAN],
      "it is possible to pass thin objects such as a sheet of paper or a piece of cloth from one side to the other"),
    C("Popular claim: the pillar does not touch the floor at all. The 1905 gazetteer records that the attendants used "
      "to say so and to fake the cloth trick, and that two pillars of the hall have one corner resting on the "
      "ground.", ["hook", "gaz_claim", "hang_claim", "answer", "trick"], "debunked", [GAZ, HAN, TRI],
      "Two of the pillars in this mantapam have only one corner resting on the ground."),
    C("Story: a British (European) engineer is said to have moved the pillar while trying to find out how it hung.",
      ["engineer"], "legend", [GAZ, INC, TRI],
      "Legend whispers of a British engineer who attempted to unravel the secret behind this feat, accidentally "
      "dislodging the pillar slightly from its original position."),
    C("Another version: ten more pillars moved, and the engineer saw that the pillars balance the whole structure.",
      ["ten"], "legend", [TRI, GAZ],
      "Anyway, during the attempt, ten more pillars also moved!"),
    C("Belief: the name comes from Rama telling the wounded Jatayu 'Le Pakshi' (rise, bird).",
      ["jatayu", "lepakshi_word"], "legend", [UNE, INC, TRI],
      "Upon reaching the site, Rama, filled with compassion, uttered the words"),
    C("Belief: a large footprint on the temple floor is Sita's, and its big toe is always wet.", ["sita", "sita_toe"],
      "legend", [INC, UNE, OUT],
      "Then, keep an eye out for a giant footprint engraved in the stone, believed to belong to Sita, consort of "
      "Lord Rama."),
    C("Legend: a mark on the rock is Durga's footprint; her other foot is said to be near Madakasira.", ["durga"],
      "legend", [GAZ, TRI],
      "the other foot is said to have been planted some forty miles away near Madakasira."),
    C("Puranic legend credits sage Agastya; the historical evidence points to Virupanna and Veeranna.", ["agastya"],
      "legend", [INC, TRI],
      "While Puranic legends attribute the temple's creation to the mythical Sage Agastya, historical evidence "
      "points towards a more recent origin."),
    C("Story: Virupanna built here because an image of Veerabhadra, his patron god, had been found on the hill.",
      ["image_found"], "legend", [GAZ, TRI],
      "because an image of Virabhadra, who was his patron god, had been found on the hill."),
    C("The monolithic Nandi is about 15 ft high and 27 ft long, carved from one stone, a short way from the temple.",
      ["nandi", "nandi_size"], "fact", [GAZ, UNE, INC2],
      "It is a remarkable piece of work, being about fifteen feet high, some twenty-seven in length and finished "
      "with great care."),
    C("The Lepakshi Nandi is one of the largest monolithic Nandis in India.", ["largest"], "fact", [INC, HAN],
      "The main attraction of Lepakshi is Basavanna which is the largest monolithic sculpture of a Nandi (bull)."),
    C("The Nandi wears a carved necklace and a garland of bells.", ["bells"], "fact", [INC, GAZ],
      "Adorned with an intricate necklace and a garland of bells, the Nandi statue exudes an aura of grandeur."),
    C("The Nandi faces west, towards the Naga-linga in the temple.", ["faces_west"], "fact", [UNE, IIACD, INC, TRI],
      "The huge west facing Nandi on the entrance of the village is looking towards this Nagalinga"),
    C("Legend: the great Nandi was carved by workmen in an off hour while waiting for their meals.", ["nandi_meal"],
      "legend", [GAZ, INC],
      "it is said to have been casually carved by a party of workmen in an off hour while waiting for their meals."),
    C("A huge naga-linga sheltered by a seven-headed cobra, cut from the rock, stands south of the main shrine on a "
      "massive granite base, and the base is split.", ["naga", "split"], "fact", [GAZ, UNE, IIACD, INC],
      "the most remarkable monolithic seven hooded Naga with three coils, inside which a basaltic Linga is enshrined"),
    C("Legend: the naga-linga was carved while the sculptor's mother cooked his meal, and the base split when she "
      "praised it.", ["naga_meal"], "legend", [GAZ, INC],
      "Legend has it that the sculptors, waiting for their lunch, created this magnificent snake to pass the time!"),
    C("The complex has big Ganesha sculptures; UNESCO lists a monolithic Ganesa.", ["ganesha"], "fact", [INC, UNE],
      "You'll also encounter captivating sculptures of Ganesha"),
    C("A carving shows a spider, a snake and an elephant worshipping a linga, the Sri Kalahasti story.",
      ["kalahasti"], "fact", [INC, UNE],
      "a scene with a snake, spider, and elephant worshipping a linga"),
    C("The temple has about 20 inscriptions, mostly in Telugu characters, with Kannada ones too; they record the "
      "donations to the temple.", ["inscr", "inscr20"], "fact", [INC, UNE, GAZ],
      "This conclusion is supported by the presence of around 20 inscriptions found within the temple complex"),
    C("Legend: Virupanna was ordered blinded for spending treasury money; two dark stains on the wall are said to be "
      "from his eyes and once 'sweated blood'.", ["stains_tease", "eyes"], "legend", [GAZ, INC, TRI],
      "These stains are declared to have sweated blood in former times."),
    C("Story: Virupanna did not long survive the loss of his eyes and died at Lepakshi.", ["died"], "legend",
      [GAZ, TRI], "The builder of the temple did not long survive the loss of his eyes and died at Lepakshi"),
    C("Another story derives the name from 'lepa akshi' (embalmed / painted eye).", ["lepa_akshi"], "legend",
      [UNE, INC], "Another story suggests the name originates from 'lepa akshi,' which translates to 'embalmed eye' "
                  "in Telugu."),
    C("The kalyana mandapa was never finished and has no roof.", ["unfinished"], "fact", [GAZ, TRI, INC],
      "But you will notice that the Kalyana Mandapam has been left unfinished."),
    C("Belief: the unfinished kalyana mandapa was meant for the wedding of Shiva and Parvati.", ["wedding_hall"],
      "legend", [INC, TRI],
      "A veil of mystery surrounds the unfinished Kalyana Mandapa, believed to be the celestial wedding venue of "
      "Shiva and Parvati."),
    C("Many mandapas once surrounded the temple; village houses are said to be built largely from their stone.",
      ["mantapams"], "legend", [GAZ, UNE],
      "constructed largely out of the stone of the many mantapams which formerly surrounded the temple."),
]

# ================================================================ BOARD
board = {
    "topic": "Lepakshi Veerabhadra Temple: the hanging pillar",
    "category": "temple",
    "remake": True,
    "angle": "The 'hanging pillar' of Lepakshi tested against the 1905 Anantapur gazetteer: the attendants once swore "
             "it touched nothing and faked the cloth trick, while one corner rests on the floor; on the way the "
             "Jatayu and 'lepa akshi' name stories (UNESCO: the origin is uncertain), the treasurer Virupanna who is "
             "painted on the roof he paid for, the only surviving mid-Vijayanagara frescoes, the Nandi that looks at "
             "the Naga Linga, the naga carved before lunch, and the blood-stain legend of the unfinished wedding hall",
    "title": "ఈ స్తంభం గాల్లో ఎలా వేలాడుతోంది?! | Lepakshi Hanging Pillar Mystery Telugu",
    "title_b": "లేపాక్షి గుడి రహస్యం: ఆ గుడ్డ ట్రిక్ నిజమేనా? | Lepakshi Temple Mystery Telugu",
    "search_te": "లేపాక్షి వేలాడే స్తంభం రహస్యం",
    "thumbnail_text": "లేపాక్షి గుడిలో|గాల్లో స్తంభం?!",
    "thumbnail_visual": "a carved grey granite temple pillar in a dark pillared hall, its base lifted a finger's width "
                        "above the stone floor with bright light glowing through the gap, a red cloth halfway "
                        "through; one clear mystery detail: the glowing gap under the pillar; saturated amber and teal",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "70 స్తంభాల్లో|ఒక్కటి నేల తాకదు?!",
         "visual": "rows of carved temple pillars, one of them lifted off the floor with light under it"},
        {"text": "గోడపై|కళ్ల మరకలు?",
         "visual": "a dark temple wall with two faint dark stains lit by an oil lamp, eerie and high contrast"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of the carved base of an old grey granite temple pillar, a thin glowing gap of "
                   "light between the base and the dark stone floor, a red cloth sliding through the gap, whole inside "
                   "the frame with empty space above and on both sides, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of the rows of carved granite pillars of an old South Indian temple hall in warm "
                 "evening light, wide angle, a calm open area on the right",
        "big": [["LEPAKSHI ", "white"], ["PILLAR", "yellow"]],
        "label": "PILLAR గాల్లో ఉందా?",
        "tag": "ANDHRA PRADESH | 1538",
        "chips": [["1538", "BUILT"], ["27 FT", "ONE-STONE NANDI"]],
        "glow": [235, 160, 80],
        "photos": [{"search": "File:" + HANG, "title_has": "Hanging Pillar", "caption": "HANGING PILLAR"},
                   {"search": "File:" + NANDI2, "title_has": "Nandi", "caption": "LEPAKSHI NANDI"}],
    },
    "description": [
        "లేపాక్షి వీరభద్ర గుడిలో నేల తాకని స్తంభం నిజంగా గాల్లో వేలాడుతోందా? పంతొమ్మిది వందల ఐదు నాటి అనంతపురం "
        "గెజిటీర్ ఆ స్తంభం గురించి ఏం రాసిందో, గుడ్డ ట్రిక్ వెనుక నిజం ఏంటో ఈ వీడియోలో చూడండి. జటాయువు, సీతమ్మ "
        "పాదం, విరుపణ్ణ కళ్ల మరకల కథలను కథలుగానే చెప్పాం.",
        "పైకప్పు మీద తానే కనిపించే గుడి కట్టిన మనిషి, విజయనగర కాలంలో మిగిలిన ఫ్రెస్కోలు, నాగలింగం వైపు చూసే "
        "ఏకశిలా నంది, భోజనం టైమ్‌లో చెక్కిన ఏడు పడగల పాము, పూర్తి కాని కళ్యాణ మండపం. ప్రతి మాటకీ ఆధారం "
        "డిస్క్రిప్షన్‌లో ఉంది.",
        "Does the hanging pillar of the Lepakshi Veerabhadra Temple in Andhra Pradesh really float? This Telugu "
        "documentary checks the famous cloth trick against the 1905 Anantapur District Gazetteer, and tells the "
        "Jatayu 'Le Pakshi' and 'Lepa Akshi' name stories, Virupanna painted on the ceiling he paid for, the only "
        "surviving mid-Vijayanagara fresco paintings, the monolithic Nandi facing the seven-hooded Naga Linga, the "
        "Kalyana Mandapa that was never finished and the UNESCO tentative list. Strongest sources: UNESCO World "
        "Heritage Centre, Tentative List 6607; W. Francis, Madras District Gazetteers: Anantapur (1905); Incredible "
        "India (Ministry of Tourism); The Tribune; The Hans India.",
    ],
    "tags": ["Lepakshi", "Lepakshi temple mystery in Telugu", "Lepakshi hanging pillar", "Veerabhadra temple",
             "Lepakshi Nandi", "Lepakshi Naga Linga", "temple mystery telugu", "Andhra Pradesh temples",
             "Vijayanagara", "Lepakshi murals", "Jatayu", "Virupanna", "UNESCO tentative list", "Telugu documentary",
             "Telugu facts"],
    "chapters": ["వేలాడే స్తంభం", "లే పక్షి", "కోశాధికారి కల", "రంగుల పైకప్పు", "స్తంభం టెస్ట్", "ఒకే రాయి",
                 "కళ్ల మరకలు, జవాబు"],
    "sources": [
        {"title": "UNESCO World Heritage Centre, Tentative List 6607: Sri Veerabhadra Temple and Monolithic Bull (Nandi), "
                  "Lepakshi", "url": UNE},
        {"title": "W. Francis, Madras District Gazetteers: Anantapur (1905), Lepakshi, pp. 172-174 (archive.org)",
         "url": GAZ},
        {"title": "Incredible India (Ministry of Tourism): Lepakshi Temple", "url": INC},
        {"title": "Incredible India: Lepakshi (rural tourism)", "url": INC2},
        {"title": "The Tribune: The Hanging Pillar of Veerabhadra Temple", "url": TRI},
        {"title": "The Hans India (30 March 2022): Lepakshi on tentative list of UNESCO World Heritage", "url": HAN},
        {"title": "Outlook Traveller: Exploring Lepakshi", "url": OUT},
        {"title": "A. L. Dallapiccola, 'The Painted Wonders of Lepakshi' (from 'Lepakshi: Architecture, Sculpture and "
                  "Painting', Niyogi Books), Live History India", "url": LHI},
        {"title": "IIACD Vijayanagara Murals project (supported by DST, GOI): Lepakshi history", "url": IIACD},
    ],
    "comment": "లేపాక్షి వెళ్లారా? ఆ స్తంభం కింద గుడ్డ లాగి చూశారా? కామెంట్‌లో చెప్పండి.",
    "characters": {},
    "clip_board": "lepakshi",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# clip shots must be back in their old beat numbers, before the mid-video request is put in
assert len(beats) == 139, len(beats)
cta.insert(board, before=CTA_AT)                     # two beats at CTA_AT, CTA_AT + 1 (they replace two old beats)
for b in beats:
    b.pop("seed_beat", None)                         # every beat now sits at its old number: no seed shift needed
for i in CLIP_BEATS:
    assert any(s == CLIPS[str(i)] or (s.get("clip") == CLIPS[str(i)]["clip"] and s.get("still") == CLIPS[str(i)]["still"])
               for s in beats[i]["shots"][:1]), f"clip shot of beat {i} moved"


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("ఒక ముసలి పక్షి"), "to": at("ఆ ఊళ్లోనే ఒక గుడిలో"),
     "title": "లే, పక్షీ! లేపాక్షి పేరు కథ | Lepakshi Jatayu Story Telugu",
     "comment": "రెక్క తెగిన జటాయువు పడింది ఇక్కడేనా? మీ ఊళ్లో ఇలాంటి కథ ఉందా?"},
    {"from": at("ఒక బ్రిటిష్ ఇంజనీర్"), "to": at("అదే పాత బ్రిటిష్ పుస్తకంలో"),
     "title": "స్తంభం కదిపిన ఇంజనీర్? | Lepakshi Hanging Pillar Telugu",
     "comment": "ఆ ఇంజనీర్ కథ నిజమని మీకు అనిపిస్తుందా?"},
    {"from": at("ఒక పెద్ద శివలింగం"), "to": at("ఒక్క భోజనం టైమ్‌లో"),
     "title": "ఒక్క భోజనం టైమ్‌లో ఏడు పడగలు! | Lepakshi Naga Linga Telugu",
     "comment": "ఒక్క భోజనం టైమ్‌లో ఏడు పడగల పాము, మీరైతే నమ్ముతారా?"},
    {"from": at("ఒక కోశాధికారి"), "to": at("ఒకప్పుడు వాటి నుంచి"),
     "title": "గోడ మీద కళ్ల మరకలు? | Lepakshi Temple Mystery Telugu",
     "comment": "ఆ రెండు మరకలు నిజంగా కళ్లవేనా? మీరేమనుకుంటున్నారు?"},
]

out = ROOT / "boards" / "queue" / "lepakshi.json"
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
real = sum(1 for s in shots if (s.get("search") or s.get("footage")) and not s.get("still"))
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots ({real} real = {100 * real / len(shots):.0f}%, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {sum(1 for s in shots if s.get('clip'))} clips, "
      f"{len(claims)} claims")
for k, sp in enumerate(board["shorts"]):
    n = sum(len(b["narration"].split()) for b in beats[sp["from"]:sp["to"] + 1])
    print(f"  short {k}: beats {sp['from']}-{sp['to']}, {n} words")
