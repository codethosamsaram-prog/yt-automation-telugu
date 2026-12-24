"""Builds boards/queue/ramappa.json: Ramappa (Kakatiya Rudreshwara) Temple, the floating bricks. REMAKE (owner 2026-12-25).

The first Ramappa video stayed private; the owner said yes to "take Lepakshi and Ramappa off hold and remake them with
the new voice". This builder writes the script again to today's rules:
    python3.13 research/build_ramappa_board.py [queue_order]      # writes boards/queue/ramappa.json
It already inserts the mid-video request (ytauto.cta) in the place of two beats, so running
`python3.13 -m ytauto.cta boards/queue/ramappa.json` afterwards changes nothing.

THE 10 MADE AI CLIPS ARE REUSED (CLAUDE.md, REMAKES). A clip's id = its beat number + its prompt, so the 10 clip shots
are loaded unchanged from research/audits/ramappa_clip_shots.json (copied from the old board) and put back in the SAME
beat numbers 0, 4, 29, 40, 42, 76, 91, 95, 101, 109 as shot 0; `characters` stays empty. Only the on-screen label of
beat 109 changed ("BHOOKAMPAM" in Latin letters -> "EARTHQUAKE" + label_te; the label is not part of the clip prompt).
`python3.13 -m ytauto.clip_status report` must show 10/10.

PROOF, every source opened in the writing session (2026-12-25) and its text kept for the quote check:
- ASI / Government of India, "Rudreshwara (Ramappa) Temple, Palampet, India: Nomination Dossier" (archive.org full
  text): the floating bricks (density 0.85-0.90 g/cc, strength over 30 kg/cm2 against ~20, 14" x 6" x 4", almost 3 kg,
  the hollow spire, the presumed recipe: tank-bed clay, gum karaya, jute, rice husk, resins burnt away leaving closed
  holes "like the pumice"); the sand-box (pit 2-3 m, dry-stone walls, ~6 m of sand, floor slabs laid with no mortar,
  foundations not on hard strata); iron dowels; the floor beams heaved 10-20 cm "and yet, the entire structure is
  intact"; the 201-line pillar inscription of Recharla Rudra, Saka 1135 (1213 AD), the tank, the town Akunuru, the
  two villages, Katesvara and Kamesvara; "remembered by the name of its sculptor"; the madanikas (Nagini, huntress,
  Jayassi pose "as described by Jaya senapati"), Yazdani's caryatid line, the "Nartaki in high heels" caption; dolerite
  "mirror like polish"; the Nandi (veins, looks at the on-looker from every angle, its mandapa roof fallen); Ganapatideva
  unites the Telugu region; Telangana falls to the Delhi Sultanate in 1323.
- V. Raghavan (ed.), Nrttaratnavali of Jaya Senapati (University of Madras; archive.org): Jaya, commander of King
  Ganapati's elephant forces, wrote it in AD 1253-4; and his verdict that the idea that the Palampet dance sculptures
  illustrate Jaya's text "lacks foundation" (the twist of chapter 3).
- Hyderabad Archaeological Series 3, Inscriptions at Palampet and Uparpalli (1919; archive.org): Yazdani's ink
  estampages of December 1916 and L. D. Barnett.
- PIB (25 July 2021): 1213, Recharla Rudra, Ganapati Deva, the sculptor who worked 40 years, the 44th session, the only
  nomination for 2019, 21 members with China in the chair, online meetings after COVID, the 6-foot star platform,
  "one such traveler" and the "brightest star" line. Incredible India (Ministry of Tourism): floating bricks "help
  alleviate the load", ~40 years, Ramappa Cheruvu, and the Marco Polo legend (and that its namesake is "its sculptor
  Recherla Rudra": a mix-up shown as such). Live History India: Yazdani as the author of "the brightest star" line,
  the Perini revival, the lake still irrigating fields, the plunder in the Sultanate wars. Telangana Today (2 reports):
  Prof. M. Panduranga Rao's 1984 ASI project, the 500-page report of 1987, 0.85-0.9 vs 2.2 g/cc, the Kakatiya Heritage
  Trust of 2009, the tentative list of 2014, the ICOMOS visit of 25-26 Sept 2019, the "nail-biting" online session, the
  39th site, the thread through the pillar holes, the Godavari seismic belt. Drishti IAS: the sand-lime, jaggery and
  karakkaya fill, vibrations "lose their strength while passing through the sand". BBC: the older temple on the site,
  the dance revival. Haig, Historic Landmarks of the Deccan (Wikisource): Prataparudra sent prisoner to Delhi.
  indian-heritage.org: Nataraja Ramakrishna revived Perini.
- NOT used any more: ThePrint and Deccan Herald (they refuse programs, so no quote can be checked), the 17th/18th
  century earthquake story and the Paris demonstration (ThePrint only), Norway's objection (ThePrint only), the
  acacia/chaff/myrobalan recipe (replaced by the dossier's own wording).
No real person's likeness: the general, the sculptor, the engineers are roles, never a portrait; no living politician.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ytauto import cta  # noqa: E402

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 12
CLIPS = json.loads((ROOT / "research" / "audits" / "ramappa_clip_shots.json").read_text(encoding="utf-8"))
CLIP_BEATS = sorted(int(k) for k in CLIPS)

# ---------------------------------------------------------------- shared look
TEMPLE = ("Ramappa (Rudreshwara) Temple, Palampet, Telangana: a 13th-century Kakatiya temple of pink-red sandstone on a "
          "tall star-shaped plinth, a stepped pyramidal brick tower over the sanctum, black dolerite bracket figures "
          "under sloping stone eaves, green lawns and trees around it")
HALL = ("inside the Ramappa temple hall: glossy black dolerite pillars carved with rows of dancers, a carved stone "
        "ceiling, a worn stone floor, light coming in from the open porches")
EAVE = ("the outer porch of the Ramappa temple: black polished dolerite bracket figures of dancing women under the "
        "sloping stone eave, pink sandstone walls")
PIT = ("an open 13th-century foundation pit in red earth beside the Ramappa temple site, its walls of rough dry stone, "
       "the pit being filled with pale sand")
KILN = "a 13th-century village brick kiln of mud and stacked bricks beside a lake in the Deccan countryside"
LAKE = ("Ramappa lake in Telangana: a wide calm lake ringed by low wooded hills, an earthen bund, green paddy fields "
        "below it")
COURT = ("a 13th-century Kakatiya royal court at Orugallu (Warangal): carved stone pillars, silk canopies, brass oil "
         "lamps, a raised throne platform")
COLLEGE = ("a 1980s Indian engineering college laboratory: steel tables, a balance scale, soil samples in jars, a "
           "blackboard with sums, a ceiling fan")
OFFICE = ("a 1980s Indian government office: steel cupboards, files tied with red tape, a typewriter, a ceiling fan")
SCREEN = "a dark room lit by a laptop screen showing an online video meeting, many small video windows"
WORKSHOP = "a 13th-century sculptors' yard beside the temple: blocks of black dolerite and pink sandstone, chips on the ground"

ENGINEERS = ("four Indian civil engineering professors of the 1980s seen from behind or far away (roles, never "
             "portraits): half-sleeve shirts, trousers, one with a measuring tape, one with a notebook")
WORKERS = ("13th-century Telugu workers seen from behind or far away: lean men in knee-length off-white dhotis and "
           "cloth turbans, women in cotton sarees carrying baskets")
SCULPTOR = ("a 13th-century Telugu sculptor seen from behind or in shadow (a role, never a portrait): off-white dhoti, "
            "cloth turban, an iron chisel and a wooden mallet")
GENERAL = ("a 13th-century Kakatiya army general seen from behind or in silhouette (a role, never a portrait): "
           "red-and-gold turban, a sword at his side, a white angavastram")
KING = ("a 13th-century Kakatiya king seen from behind or in silhouette (a role, never a portrait): tall gold crown, "
        "pearl necklaces, silk dhoti")
SOLDIERS = "13th-century soldiers seen far away in dust: horsemen with spears and banners, no faces"
NOBODY = "no people visible"

CLEAR = "clear weather, deep blue sky, a few white clouds"
MONSOON = "monsoon clouds, soft rain, wet stone"
STILLAIR = "still air indoors, dust in the light"
DUSK = "dusk, the sky fading from orange to indigo"

SUN = "warm late-afternoon sunlight, crisp long shadows"
SHAFT = "a single shaft of daylight through the open porch, deep shadows, dust in the beam"
LAMP = "warm golden oil-lamp light only, deep shadows"
GOLD = "golden-hour light, long shadows, glowing rim light"
TUBE = "flat white tube-light glow mixed with daylight from a window"
FIRE = "orange firelight from the kiln, deep night shadows"

G_WARM = "warm ochre, rose sandstone and dolerite-black tones, gentle contrast"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_ARCH = "slightly desaturated period tones, soft film grain"
G_CLEAN = "clean neutral documentary colour, natural contrast"

AVOID = ("tall painted modern gopuram, North Indian shikhara, marble, tiles, plastic, tourists' phones, English text, "
         "readable signs, a real person's face, gore")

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
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": "Ramappa temple", "visual_type": "ai_image",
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
DOS = "https://archive.org/details/kakatiya-rudreshwara-temple"
DOS_T = "ASI, Rudreshwara (Ramappa) Temple: Nomination Dossier"
NRT = "https://archive.org/details/nrttaratnavaliofjayasenapatiraghavanv.universityofmadras"
HAS = "https://archive.org/details/dli.csl.8681"
PIB = "https://pib.gov.in/PressReleasePage.aspx?PRID=1738864"
INC = "https://www.incredibleindia.gov.in/en/telangana/warangal/ramappa-temple"
LHI = "https://livehistoryindia.com/story/monuments/ramappa-temple-legacy-of-the-kakatiyas"
TT1 = "https://telanganatoday.com/floating-bricks-sandbox-technology-bag-unesco-tag-for-ramappa-temple"
TT2 = "https://telanganatoday.com/the-crusaders-behind-ramappa-temple-unesco-tag"
DRI = ("https://www.drishtiias.com/daily-updates/daily-news-analysis/india-s-39th-world-heritage-site-ramappa-temple/"
       "print_manually")
BBC = "https://www.bbc.com/news/world-asia-india-58255574"
HAIG = "https://en.wikisource.org/wiki/Historic_Landmarks_of_the_Deccan/Chapter_4"
IHO = "https://indian-heritage.org/snippets/dance/andhranatyam_perini.html"

TEMPLE_LL, LAKE_LL, FORT_LL = [79.9433, 18.2592], [79.9394, 18.2340], [79.6154, 17.9565]
HYD_LL, DELHI_LL = [78.4741, 17.3606], [77.2170, 28.6665]

# ---------------------------------------------------------------- photos (Commons, looked at on contact sheets)
PH = json.loads((ROOT / "research" / "audits" / "ramappa_photos.json").read_text(encoding="utf-8"))
globals().update(PH)        # TOWER, FRONT, NANDI, ... = exact Commons file names (see that file)


# ================================================================ 0 HOOK: a brick that floats
CUR.update(S=TEMPLE, W=CLEAR, L=GOLD, G=G_MYST, P=NOBODY)
B("ఒక పాత ఇటుకను నీళ్లలో వేశారు. అది మునగలేదు... పైకి తేలింది.",
  "Oka paatha itukanu neellalo vesaaru. Adhi munagaledhu... paiki thelindhi.", 0, [CLIP(0)], tag=["hook", "float"])
B("మన ఇంటి గోడ ఇటుక అయితే, నీళ్లలో రాయిలా అడుగుకు వెళ్లిపోతుంది కదా?",
  "Mana inti goda itukaa aithe, neellalo raayilaa aduguku vellipothundhi kadhaa?", 0, [
    S("an ordinary red clay brick sinking to the bottom of a glass tank of water", "the brick hits the bottom in a puff of bubbles",
      "bubbles rising, a modern red brick, a plain grey background", "side-on close-up, 50 mm lens", Sx="a plain studio table",
      L="soft studio light", G=G_CLEAN, label="NORMAL BRICK", label_te="మామూలు ఇటుక"),
    F("brick wall construction india", TOWER, "pan_right")], tag="normal")
B("కానీ యునెస్కోకి పంపిన మన ప్రభుత్వ ఫైల్‌లోనే, ఈ ఇటుకలు తేలుతాయని రాసి ఉంది.",
  "Kaani UNESCO ki pampina mana prabhuthva failloney, ee itukalu theluthaayani raasi undhi.", 0,
  scene=DOC(DOS_T + ", p. 41", DOS, "THESE BRICKS FLOAT",
            ["These bricks float on water with a density ranging from 0.85gm./cc to 0.90gm/cc"],
            "These bricks float on water"), tag=["float", "density"])
B("ఆ ఇటుకలతో కట్టిన గోపురం, ఎనిమిది వందల ఏళ్లుగా ఒక గుడి మీద నిలబడి ఉంది.",
  "Aa itukalatho kattina gopuram, enimidhi vandala ellugaa oka gudi meedha nilabadi undhi.", 0, [
    P(TOWER, "zoom_in"), P(FRONT, "zoom_out", cue="గుడి")], tag=["tower", "age"])
B("ఇంకా షాకింగ్ ఏంటంటే... ఆ గుడి కింద గట్టి రాయి లేదు. ఇసుక ఉంది.",
  "Inkaa shaaking entante... aa gudi kinda gatti raayi ledhu. Isuka undhi.", 0, [CLIP(4)], reveal=True,
  tag="sand_tease")
B("భక్తుల నమ్మకాన్ని గౌరవిస్తూనే, ఒక ఇంజనీర్ కళ్లతో ఈ గుడిని చూద్దాం. నేనూ మీతో పాటే నేర్చుకుంటున్నా.",
  "Bhakthula nammakaanni gauravisthuuney, oka engineer kallatho ee gudini chuudhaam. Nenuu meetho paate nerchukuntunnaa.",
  0, [P(LAWN, "zoom_in")])
B("ఇటుక ఎలా తేలుతుంది? ఇసుక ఒక గుడిని ఎలా కాపాడుతుంది? రెండిటికీ జవాబు ఉంది.",
  "Ituka elaa theluthundhi? Isuka oka gudini elaa kaapaaduthundhi? Rendintikii javaabu undhi.", 0, [
    P(SIDE, "pan_left"), P(PLINTH, "zoom_in", cue="ఇసుక")])
B("ఇంకో విచిత్రం. ఈ గుడికి దేవుడి పేరు రాలేదు, ఒక శిల్పి పేరు వచ్చింది.",
  "Inko vichithram. Ee gudiki dhevudi peru raaledhu, oka shilpi peru vachchindhi.", 0, [
    P(EAVES, "zoom_in"),
    S("the silhouette of a 13th-century sculptor resting his chisel against a black stone figure at dusk",
      "he steps back to look at his work", "stone chips, a mallet on the ground, a half-carved bracket figure",
      "wide silhouette shot, 35 mm lens", P=SCULPTOR, Sx=WORKSHOP, W=DUSK, L=GOLD, cue="శిల్పి")], tag="name_tease")
B("కానీ ఆ శిల్పి ఎవరో... ఇప్పటికీ ఎవరూ పక్కాగా చెప్పలేరు.",
  "Kaani aa shilpi evaro... ippatikii evaruu pakkaagaa cheppaleru.", 0, [P(MAD1, "zoom_in")], tag="name_tease")
B("ఈ మూడు ప్రశ్నలకీ మొదటి క్లూ దొరికింది, ఒక ఇంజనీరింగ్ కాలేజీలో.",
  "Ee muudu prashnalakii modhati cluu dhorikindhi, oka engineering kaalejeelo.", 0,
  scene=CHECK("3 QUESTIONS", [("BRICKS THAT FLOAT?", False, 0.6), ("A TEMPLE ON SAND?", False, 1.6),
                              ("WHO WAS RAMAPPA?", False, 2.6)]))

# ================================================================ 1 1984: THE ENGINEERS' TEST
CUR.update(S=COLLEGE, W=STILLAIR, L=TUBE, G=G_ARCH, P=ENGINEERS)
B("నైంటీన్ ఎయిటీ ఫోర్. వరంగల్ రీజనల్ ఇంజనీరింగ్ కాలేజీకి ఒక అనుకోని పని వచ్చింది.",
  "Nineteen eighty four. Warangal Regional Engineering College ki oka anukoni pani vachchindhi.", 1, [
    S("a typed government letter lying on a 1980s college desk beside a cup of tea", "a hand picks the letter up",
      "a steel desk, a fountain pen, a glass of tea, a calendar on the wall", "top-down close-up, 50 mm lens",
      Sx=OFFICE, P="one hand only, no face", label="1984")], tag="project1984")
B("ఆర్కియాలజికల్ సర్వే అడిగింది... ఆ పాత గుడి నేల కింద ఏముందో పరీక్షించండి అని.",
  "Archaeological Survey adigindhi... aa paatha gudi nela kinda emundho pariikshinchandi ani.", 1, [
    P(OLD1917, "zoom_in"),
    S("four engineers walking toward an old sandstone temple with notebooks and a measuring tape",
      "they stop at the foot of the star-shaped plinth and look up", "a measuring tape, a soil auger, a canvas bag",
      "wide shot from behind, 35 mm lens", Sx=TEMPLE, W=CLEAR, L=SUN, G=G_WARM, cue="గుడి")], tag="project1984")
B("సివిల్ ఇంజనీరింగ్ డిపార్ట్‌మెంట్ ప్రొఫెసర్ల టీమ్ ఒకటి ఆ పనికి దిగింది.",
  "Civil engineering department professorla team okati aa paniki dhigindhi.", 1, [
    S("four engineers crouching at the edge of the temple plinth, measuring the joints of the stones",
      "one holds the tape against the stone while another writes", "red earth, a notebook, a plumb line",
      "medium shot from behind, 50 mm lens", Sx=TEMPLE, W=CLEAR, L=SUN, G=G_WARM),
    P(PLINTH2, "zoom_in")], tag="project1984")
B("వాళ్ల ప్రశ్నలు సింపుల్. పునాది ఎంత లోతు? దాని కింద ఏం ఉంది?",
  "Vaalla prashnalu simple. Punaadhi entha lothu? Dhaani kinda em undhi?", 1, [
    P(LAYERS, "zoom_in"),
    S("a cut-away drawing of a temple plinth with a big question mark in the dark earth below it",
      "pencil lines stop where the earth begins", "graph paper, a pencil, an eraser", "top-down close-up, 50 mm lens",
      Sx=COLLEGE, P=NOBODY, label="FOUNDATION?", label_te="పునాది ఎంత లోతు?", cue="కింద")])
B("జవాబు చూసి వాళ్ల లెక్క తప్పింది. కింద గట్టి రాయి లేదు.",
  "Javaabu chuusi vaalla lekka thappindhi. Kinda gatti raayi ledhu.", 1, [
    S("an engineer kneeling in a shallow test pit, pale sand running through his fingers", "the sand pours out of his hand",
      "a trowel, a soil jar, the edge of a sandstone slab above", "close-up on the hands, 85 mm lens",
      Sx=PIT, W=CLEAR, L=SUN, G=G_WARM, P="one engineer's hands and forearms only")], tag="no_rock")
B("గుడి మొత్తం... ఒక పెద్ద ఇసుక పెట్టె మీద కూర్చుని ఉంది.",
  "Gudi mottham... oka pedda isuka pette meedha kuurchuni undhi.", 1, [
    P(SIDE2, "zoom_out")], reveal=True, tag="sandbox")
B("తర్వాత గోపురం ఇటుకలు చూశారు. చూడటానికి మామూలు ఇటుక కంటే పెద్దగా ఉన్నాయి.",
  "Tharvaatha gopuram itukalu chuushaaru. Chuudataaniki maamuulu ituka kante peddhagaa unnaayi.", 1, [
    P(TOWER2, "zoom_in"),
    S("a big pale brown porous brick held in two hands, next to a small modern red brick on a lab table",
      "the old brick is clearly bigger", "tiny holes all over the old brick, a steel ruler", "close-up, 50 mm lens",
      P="two hands only", cue="పెద్దగా")], tag="size")
B("కానీ చేతిలోకి తీసుకుంటే, బరువు మాత్రం చాలా తక్కువ.",
  "Kaani chethiloki theesukunte, baruvu maathram chaalaa thakkuva.", 1, [
    S("a pale porous brick resting on an old brass balance scale that tips the wrong way", "the pan with the big brick rises",
      "a brass balance, a small dense red brick on the other pan", "close-up, 85 mm lens", P=NOBODY)], tag="light")
B("ఆ టీమ్ ఐదు వందల పేజీల రిపోర్ట్ రాసి, ఆర్కియాలజికల్ సర్వేకి ఇచ్చింది.",
  "Aa team aidu vandala pejeela report raasi, Archaeological Survey ki ichchindhi.", 1,
  scene=CHECK("THE 1984 TEST", [("1984: ASI ASKS REC WARANGAL", True, 0.5), ("NO HARD ROCK BELOW", True, 1.6),
                                ("BRICKS LIGHTER THAN WATER", True, 2.6), ("500-PAGE REPORT FOR ASI", True, 3.6)]),
  tag="report")
B("ఈ కథ ఆ టీమ్‌కి కోఆర్డినేటర్‌గా ఉన్న ప్రొఫెసర్ పాండురంగారావు మాటల్లో రికార్డ్ అయింది.",
  "Ee katha aa team ki coordinatorgaa unna professor Pandurangaraavu maatallo record ayindhi.", 1, [
    P(INFO, "zoom_in")], tag="project1984")
B("మరి ఇంత తెలివి ఎనిమిది వందల ఏళ్ల క్రితం ఎవరిది? వెనక్కి వెళ్దాం.",
  "Mari intha thelivi enimidhi vandala ella kritham evaridhi? Venakki veldhaam.", 1, [
    P(SUNSET, "zoom_out")])

# ================================================================ 2 1213: THE GENERAL'S TEMPLE, AND A NAME
CUR.update(S=COURT, W=STILLAIR, L=LAMP, G=G_WARM, P=KING)
B("పన్నెండు వందల పదమూడు. ఓరుగల్లు, అంటే ఇప్పటి వరంగల్‌ను, గణపతిదేవుడు పాలిస్తున్నాడు.",
  "Pannendu vandala padhamuudu. Orugallu, ante ippati Warangalnu, Ganapathidhevudu paalisthunnaadu.", 2, [
    S("a 13th-century king seen from behind on a stone throne, courtiers bowing before him", "lamps flicker as a messenger kneels",
      "silk canopies, brass lamps, carved pillars", "wide shot from behind the throne, 35 mm lens",
      label="KAKATIYA KINGDOM", label_te="కాకతీయ రాజ్యం"),
    S("the massive stone walls and a carved stone gateway of the Kakatiya fort of Orugallu (Warangal) in the 13th century", "guards walk along the wall at dawn", "dressed granite blocks, banners, a moat", "wide shot, 28 mm lens", P=SOLDIERS, Sx="the 13th-century Kakatiya fort of Orugallu (Warangal): huge dressed-granite walls and carved stone gateways", W=CLEAR, L=GOLD, G=G_WARM, cue="వరంగల్‌ను")], tag=["y1213", "ganapati"])
B("ఆయన కాలంలోనే మొదటిసారి, తెలుగు మాట్లాడే నేల అంతా ఒకే పాలన కిందకు వచ్చింది.",
  "Aayana kaalamloney modhatisaari, Telugu maatlaade nela anthaa okey paalana kindaku vachchindhi.", 2, [
    S("a map-like aerial painting of the Telugu lands in the 13th century: rivers, hills, a walled capital", "light spreads from the capital across the land", "the Godavari and Krishna rivers, forts, temple towers", "high aerial view, 24 mm lens", Sx="the Deccan plateau and the Telugu coast in the 13th century", W=CLEAR, L=GOLD, G=G_WARM, P=NOBODY, label="ONE TELUGU LAND", label_te="ఒకే తెలుగు నేల")], tag="united")
B("ఆ రాజధాని నుంచి దాదాపు డెబ్భై ఏడు కిలోమీటర్ల దూరంలో, పాలంపేట అనే చిన్న ఊరు.",
  "Aa raajadhaani nunchi dhaadhaapu debbhai edu kilometerla dhuuramlo, Paalampeta ane chinna uuru.", 2,
  scene=MAP([(FORT_LL, "WARANGAL FORT", 0.6), (TEMPLE_LL, "PALAMPET", 2.0), (HYD_LL, "HYDERABAD", 3.4)],
            [[78.2, 17.1], [80.3, 18.6]], [(FORT_LL, TEMPLE_LL, 1.4)]), tag="place")
B("అక్కడ రాజు దగ్గరి సేనాని ఒకరు, శివుడికి గుడి కట్టించాడు. ఆయన పేరు రేచర్ల రుద్రుడు.",
  "Akkada raaju dhaggari senaani okaru, Shivudiki gudi kattinchaadu. Aayana peru Recherla Rudrudu.", 2, [
    S("a 13th-century army general in silhouette standing on an empty plain at dawn, pointing at the ground",
      "workers behind him drive the first wooden stake", "a banner with a boar emblem, red earth, wooden stakes",
      "wide silhouette shot, 28 mm lens", P=GENERAL, Sx=LAKE, W=CLEAR, L=GOLD, label="RECHERLA RUDRA")],
  tag=["y1213", "rudra"])
B("గుడి పేరు రుద్రేశ్వరాలయం. ఇప్పుడు లోపల కొలువైన దేవుడు, రామలింగేశ్వర స్వామి.",
  "Gudi peru Rudhreshwaraalayam. Ippudu lopala koluvaina dhevudu, Raamalingeshwara swaami.", 2, [
    P(SANCTUM, "zoom_in"), P(DOOR, "zoom_in", cue="దేవుడు")], tag="deity")
B("అక్కడ అంతకు ముందే ఒక పాత గుడి ఉండేదని, అది శిథిలమైందని చరిత్రకారుల నమ్మకం.",
  "Akkada anthaku mundhe oka paatha gudi undedhani, adhi shithilamaindhani charithrakaarula nammakam.", 2, [
    P(RUINS, "pan_right")], tag="older")
B("రుద్రుడు గుడి ఒక్కటే కట్టలేదు. పక్కనే ఒక పెద్ద చెరువు కూడా తవ్వించాడు.",
  "Rudrudu gudi okkate kattaledhu. Pakkane oka pedda cheruvu kuudaa thavvinchaadu.", 2, [
    F("lake india hills", LAWN, "pan_left")], tag="tank")
B("ఆ చెరువు కట్ట మీద, ఆకునూరు అనే ఒక ఊరు కూడా కట్టించాడు.",
  "Aa cheruvu katta meedha, Aakunuuru ane oka uuru kuudaa kattinchaadu.", 2, [
    S("a 13th-century Telugu town of tiled houses and a market on the bund of a large lake", "people carry water pots along the bund",
      "bullock carts, palm trees, smoke from kitchens", "wide high-angle shot, 28 mm lens", P=WORKERS, Sx=LAKE, W=CLEAR,
      L=SUN)], tag="tank")
B("ఎంతో మంది పనివాళ్లు... దాదాపు నలభై ఏళ్లు ఇక్కడ రాళ్లు మోశారని లెక్క.",
  "Entho mandhi panivaallu... dhaadhaapu nalabhai ellu ikkada raallu moshaarani lekka.", 2, [CLIP(29)],
  tag="forty")
B("ఆ చెరువే ఇప్పటి రామప్ప చెరువు. ఈ రోజుకీ చుట్టూ పొలాలకు నీళ్లు ఇస్తోంది.",
  "Aa cheruvey ippati Raamappa cheruvu. Ee rojukii chuttuu polaalaku neellu isthondhi.", 2, [
    S("a wide calm lake ringed by wooded hills, green paddy fields below its earthen bund", "a farmer opens a small sluice and water runs into the field", "an earthen bund, a stone sluice, egrets", "wide shot, 28 mm lens", Sx=LAKE, W=CLEAR, L=GOLD, G=G_WARM, P="one farmer far away"), F("rice paddy field india", AERIAL, "pan_right")], tag="lake")
B("గుడికి రెండు పక్కలా, కాటేశ్వర, కామేశ్వర అనే మరో రెండు గుడులు కూడా కట్టించాడు.",
  "Gudiki rendu pakkalaa, Kaateshwara, Kaameshwara ane maro rendu gudulu kuudaa kattinchaadu.", 2, [
    P(KATE, "zoom_in")], tag="kate")
B("ఇవన్నీ మనకెలా తెలుసు? ఒక నల్లరాతి స్తంభం మీద చెక్కి ఉన్నాయి.",
  "Ivanni manakelaa thelusu? Oka nallaraathi sthambham meedha chekki unnaayi.", 2, [
    P(INSCR, "zoom_in")], tag="pillar")
B("ఆ స్తంభం నాలుగు వైపులా, దాదాపు రెండు వందల లైన్ల శాసనం ఉంది.",
  "Aa sthambham naalugu vaipulaa, dhaadhaapu rendu vandala lainla shaasanam undhi.", 2,
  scene=DOC(DOS_T + ", p. 37", DOS, "201 LINES ON ONE PILLAR",
            ["A small Mandapa having four pillars supporting its flat roof houses a dolerite pillar on which is "
             "engraved 201 line inscription of the famous Recharla Rudra."],
            "engraved 201 line inscription of the famous Recharla Rudra"), tag="pillar", callout="201 LINES",
  sub="ONE PILLAR")
B("తేదీ కూడా అందులోనే. శక సంవత్సరం వెయ్యి నూట ముప్పై ఐదు... అంటే పన్నెండు వందల పదమూడు.",
  "Thedhii kuudaa andhuloney. Shaka samvathsaram veyyi nuuta muppai aidu... ante pannendu vandala padhamuudu.", 2, [
    P(INSCR2, "zoom_in"), S("a close-up of old Telugu-Kannada letters cut into a polished black stone pillar",
                             "a beam of light moves across the letters", "carved rounded letters, lichen, dust",
                             "macro close-up, 100 mm lens", Sx=TEMPLE, L=GOLD, G=G_MYST, label="SAKA 1135",
                             label_te="శక 1135", cue="శక")], tag="y1213")
B("నైంటీన్ సిక్స్టీన్‌లో యజ్దానీ అనే పండితుడు అక్కడికి వచ్చాడు. ఆ అక్షరాల్ని సిరాతో కాగితం మీదకు ఎత్తాడని పాత రిపోర్ట్ అంటుంది.",
  "Nineteen sixteenlo Yazdani ane pandithudu akkadiki vachchaadu. Aa aksharaalni siraatho kaagitham meedhaku "
  "etthaadani paatha report antundhi.", 2, [
    S("a scholar of 1916 seen from behind pressing wet paper against an inscribed stone pillar and dabbing it with ink",
      "the black letters appear white on the inked sheet", "a pith helmet on the ground, an ink pad, rolled sheets",
      "medium shot from behind, 50 mm lens", P="a scholar in a 1910s suit seen from behind (a role, never a portrait)",
      Sx=TEMPLE, L=SUN, G=G_ARCH, label="1916")], tag="estampage")
B("ఇప్పుడు అసలు ట్విస్ట్. ఈ గుడిని ఎవరూ రుద్రేశ్వరాలయం అని పిలవరు.",
  "Ippudu asalu twist. Ee gudini evaruu Rudhreshwaraalayam ani pilavaru.", 2, [
    P(GATE, "zoom_in")])
B("అందరికీ ఇది రామప్ప గుడి. ఆ పేరు దీన్ని చెక్కిన శిల్పిదని, ప్రభుత్వ ప్రెస్ నోట్ చెబుతోంది.",
  "Andharikii idhi Raamappa gudi. Aa peru dheenni chekkina shilpidhani, prabhuthva press note chebuthondhi.", 2, [
    P(FRONT2, "zoom_out")], tag="named")
B("దేవుడి పేరుతో కాకుండా శిల్పి పేరుతో గుర్తుండిపోయిన గుడి, చరిత్రలో ఇదే మొదటిదని మన డాసియర్ రాసింది.",
  "Dhevudi perutho kaakunda shilpi perutho gurthundipoyina gudi, charithralo idhe modhatidhani mana dossier "
  "raasindhi.", 2, [P(EAVES2, "pan_left")], tag="first_name")
B("కానీ శాసనం పొగిడేది సేనాని రుద్రుడినే. ఒక టూరిజం సైట్ అయితే, ఆ శిల్పి రుద్రుడే అని రాసేసింది!",
  "Kaani shaasanam pogidedhi senaani Rudrudiney. Oka tourism site aithe, aa shilpi Rudrudey ani raasesindhi!", 2,
  scene=CHECK("WHO IS RAMAPPA?", [("INSCRIPTION: GENERAL RUDRA BUILT IT", True, 0.6),
                                  ("PIB: NAMED AFTER ITS SCULPTOR", True, 1.8),
                                  ("TOURISM SITE: 'SCULPTOR RECHERLA RUDRA'", False, 3.0)]), tag=["mixup", "rudra"])
B("మరి రామప్ప ఎవరు? నిజమైన శిల్పా, లేక ప్రజల కథల్లో పుట్టిన పేరా? ఎవరికీ తెలియదు.",
  "Mari Raamappa evaru? Nijamaina shilpaa, leka prajala kathallo puttina peraa? Evarikii theliyadhu.", 2,
  [CLIP(40)], tag="who")
B("అయినా ఎనిమిది వందల ఏళ్లుగా, ఈ ఊరు ఆ పేరునే ప్రేమగా పిలుస్తోంది.",
  "Ayinaa enimidhi vandala ellugaa, ee uuru aa peruney premagaa pilusthondhi.", 2, [
    P(PILGRIM, "zoom_in")])

# ================================================================ 3 BLACK STONE DANCERS
CUR.update(S=EAVE, W=CLEAR, L=SUN, G=G_WARM, P=NOBODY)
B("ఆ శిల్పి ఎవరైనా సరే... ఆయన చేతి పని చూస్తే నోరెళ్లబెట్టాల్సిందే.",
  "Aa shilpi evarainaa sare... aayana chethi pani chuusthe norellabettaalsindhey.", 3, [CLIP(42)], tag="dancers")
B("గుడి బయట వాలు అంచుల కింద, నల్లరాతి అమ్మాయిల బొమ్మలు నిలబడి ఉన్నాయి. వాటి పేరు మదనికలు.",
  "Gudi bayata vaalu anchula kinda, nallaraathi ammaayila bommalu nilabadi unnaayi. Vaati peru madhanikalu.", 3, [
    P(EAVES3, "zoom_in"), P(MAD2, "zoom_in", cue="మదనికలు")], tag="madanika")
B("అవి అందం కోసమే కాదు. బయటికి వచ్చిన రాతి చూరును మోసే దిమ్మెలు అవి.",
  "Avi andham kosamey kaadhu. Bayatiki vachchina raathi chuurunu mose dhimmelu avi.", 3, [
    P(BRACKETS, "zoom_out")], tag="brackets")
B("దాదాపు మనిషి ఎత్తు ఉంటాయి. ఒకామె విల్లు, బాణం పట్టుకున్న వేటగత్తె.",
  "Dhaadhaapu manishi etthu untaayi. Okaame villu, baanam pattukunna vetagatthe.", 3, [
    P(MAD1, "zoom_in"), P(MAD3, "zoom_in", cue="వేటగత్తె")], tag=["lifesize", "huntress"])
B("ఇంకొకామె రెండు చేతుల్లో పాముల్ని పైకెత్తి పట్టుకుంది. ఆమె పేరు నాగిని.",
  "Inkokaame rendu chethullo paamulni paikethi pattukundhi. Aame peru Naagini.", 3, [
    P(NAGINI, "zoom_in"),
    S("a black polished dolerite bracket figure of a woman holding a snake above her head", "a shaft of light falls on the snake",
      "deep undercut carving, a snake coiled at her feet, glossy stone", "low-angle close-up, 85 mm lens", L=SHAFT,
      G=G_MYST, label="NAGINI", cue="నాగిని")], tag="huntress")
B("ఇంకో బొమ్మ కాళ్లకు ఎత్తు చెప్పులు ఉన్నాయి. ప్రభుత్వ ఫైల్ దాన్ని హై హీల్స్ నర్తకి అంటుంది!",
  "Inko bomma kaallaku etthu cheppulu unnaayi. Prabhuthva fail dhaanni high heels narthaki antundhi!", 3, [
    P(MAD4, "zoom_in")], tag="heels")
B("యజ్దానీ అయితే, గ్రీసు గుడిలోని రాతి కన్యల కంటే, పాలంపేట బొమ్మలకే ప్రత్యేక స్థానం ఇచ్చాడు.",
  "Yazdani aithe, Greece gudiloni raathi kanyala kante, Paalampeta bommalake prathyeka sthaanam ichchaadu.", 3,
  scene=DOC(DOS_T + ", p. 57", DOS, "BETTER THAN GREECE?",
            ["Greece may rightly be proud of the sober dignity of the caryatids of the Erectheum, but as art must "
             "represent human thought and life in all its phases, the figure brackets at Palampeta occupy a distinct "
             "position among the sculptures of their kind"],
            "the figure brackets at Palampeta occupy a distinct position"), tag="heels")
B("ఈ నల్లరాయి పేరు డోలరైట్. చెక్కడానికి శిల్పులకు చుక్కలు చూపించే గట్టి రాయి.",
  "Ee nallaraayi peru dolerite. Chekkadaaniki shilpulaku chukkalu chuupinche gatti raayi.", 3, [
    P(PILLAR1, "zoom_in"),
    S("a 13th-century sculptor's hands striking a chisel into black stone, sparks of grit flying", "the chisel bites a thin line",
      "black stone chips, a wooden mallet, a half-carved dancer", "macro close-up, 85 mm lens", P="hands only",
      Sx=WORKSHOP, L=SUN, cue="గట్టి")], tag="dolerite")
B("కానీ చెక్కి రుద్దితే అద్దంలా మెరుస్తుంది. ఎనిమిది శతాబ్దాలైనా ఆ మెరుపు పోలేదు.",
  "Kaani chekki rudhdhithe addhamlaa merusthundhi. Enimidhi shathaabdhaalainaa aa merupu poledhu.", 3, [
    P(PILLAR2, "zoom_in"), P(PILLAR3, "pan_right", cue="మెరుపు")], tag="dolerite")
B("ఈ బొమ్మల ఒంటి మీద ఆనాటి నగలు, చెప్పులు, డప్పులు కూడా కనిపిస్తాయి.",
  "Ee bommala onti meedha aanaati nagalu, cheppulu, dappulu kuudaa kanipisthaayi.", 3, [
    P(PILLAR4, "zoom_in")], tag="culture")
B("మండపం లోపల పెద్ద స్తంభాల నిండా, నాట్యం చేసే బొమ్మలే.",
  "Mandapam lopala pedda sthambhaala nindaa, naatyam chese bommaley.", 3, [
    P(DANCE1, "zoom_in"), P(DANCE2, "pan_left")], tag="dance_carv")
B("ఒక సేనాని నాట్య పుస్తకం రాశాడు! పేరు జాయప, గణపతిదేవుడి ఏనుగుల దళం అధిపతి.",
  "Oka senaani naatya pusthakam raashaadu! Peru Jaayapa, Ganapathidhevudi enugula dhalam adhipathi.", 3, [
    S("a 13th-century court scholar-general seen from behind writing on palm leaves by lamplight", "his stylus scratches a new line",
      "a bundle of palm leaves, a brass lamp, an elephant goad hanging on the wall", "medium shot from behind, 50 mm lens",
      P=GENERAL, Sx=COURT, L=LAMP, label="JAYAPA", label_te="జాయప సేనాని")], tag="jaya")
B("దాని పేరు నృత్త రత్నావళి. రాసింది పన్నెండు వందల యాభై మూడు ప్రాంతంలో.",
  "Dhaani peru Nrutha Rathnaavali. Raasindhi pannendu vandala yaabhai muudu praanthamlo.", 3, [
    P(DANCE3, "zoom_in")], tag="jaya")
B("ఒక మదనిక భంగిమ, సరిగ్గా జాయప పుస్తకంలోదే అని ప్రభుత్వ ఫైల్ అంటుంది.",
  "Oka madhanika bhangima, sariggaa Jaayapa pusthakamlodhe ani prabhuthva fail antundhi.", 3,
  scene=DOC(DOS_T + ", p. 77", DOS, "A POSE FROM JAYA'S BOOK?",
            ["This Madanika is dancing in a pose as described by Jaya senapati in this book Nritta Ratnavali"],
            "dancing in a pose as described by Jaya senapati"), tag="pose_claim")
B("కానీ కథ అడ్డం తిరిగింది. ఆ పుస్తకాన్ని ఎడిట్ చేసిన పండితుడు రాఘవన్, స్వయంగా పాలంపేట వెళ్లాడు.",
  "Kaani katha addam thirigindhi. Aa pusthakaanni edit chesina pandithudu Raaghavan, svayamgaa Paalampeta vellaadu.",
  3, [P(MAD5, "zoom_in")], tag="raghavan")
B("ఆయన తీర్పు సూటిగా ఉంది. ఆ బొమ్మలు ఆ పుస్తకానికి బొమ్మలు అనడానికి ఆధారం లేదు.",
  "Aayana theerpu suutigaa undhi. Aa bommalu aa pusthakaaniki bommalu anadaaniki aadhaaram ledhu.", 3,
  scene=DOC("V. Raghavan (ed.), Nrttaratnavali of Jaya Senapati (University of Madras), p. 115", NRT, "LACKS FOUNDATION",
            ["The supposition by historical scholars or some of the more enthusiastic writers on cultural subjects "
             "that the Palampet dance-sculptures illustrate Jaya's Nrttaratnavali lacks foundation."],
            "lacks foundation"), reveal=True, tag="raghavan")
B("ఎవరి మాట నిజం? రెండు వైపుల మాటలూ మీ ముందు పెట్టాను. మీరైతే ఏమంటారు?",
  "Evari maata nijam? Rendu vaipula maataluu mee mundhu pettaanu. Meeraithe emantaaru?", 3, [
    P(DANCE4, "zoom_out")])
B("ఒకటి మాత్రం పక్కా. ఈ బొమ్మలే పేరిణి నాట్యానికి మళ్లీ ప్రాణం పోశాయని నమ్మకం.",
  "Okati maathram pakkaa. Ee bommaley Perini naatyaaniki malli praanam poshaayani nammakam.", 3, [
    P(TRIBAL, "zoom_in"), F("indian classical dance performance", DANCE1, "pan_right")], tag="perini")
B("గుడి ఎదురుగా, పైకప్పు కూలిపోయిన మండపంలో ఒక నంది కూర్చుని ఉంది.",
  "Gudi edhurugaa, paikappu kuulipoyina mandapamlo oka Nandhi kuurchuni undhi.", 3, [
    P(NANDI1, "zoom_in"), P(NANDI2, "zoom_out", cue="నంది")], tag="nandi")
B("ఒకే నల్లరాతి బండ నుంచి చెక్కారు. చర్మం కింద నరాలు కూడా కనిపిస్తాయి.",
  "Okey nallaraathi banda nunchi chekkaaru. Charmam kinda naraalu kuudaa kanipisthaayi.", 3, [
    P(NANDI3, "zoom_in")], tag="nandi_veins")
B("ఏ వైపు నుంచి చూసినా, ఆ నంది మనవైపే చూస్తున్నట్టు ఉంటుందని భక్తుల నమ్మకం.",
  "E vaipu nunchi chuusinaa, aa Nandhi manavaipey chuusthunnattu untundhani bhakthula nammakam.", 3, [
    P(NANDI4, "pan_left")], tag="nandi_veins")
B("ఇవన్నీ కంటికి కనిపించే అందాలు. అసలు తెలివి మాత్రం నేల కింద దాగి ఉంది.",
  "Ivanni kantiki kanipinche andhaalu. Asalu thelivi maathram nela kinda dhaagi undhi.", 3, [
    P(LAYERS2, "zoom_in")])
CTA_AT = len(beats)     # the mid-video request goes here (after the dancers, before the sand box)

# ================================================================ 4 THE SAND BOX
CUR.update(S=PIT, W=CLEAR, L=SUN, G=G_WARM, P=WORKERS)
B("పెద్ద గుడుల్ని మామూలుగా గట్టి రాతి నేల మీద కడతారు. బరువంతా రాయి మోస్తుంది.",
  "Pedda gudulni maamuulugaa gatti raathi nela meedha kadathaaru. Baruvanthaa raayi mosthundhi.", 4,
  scene=CHECK("WHERE DOES THE WEIGHT GO?", [("USUAL TEMPLE: ON HARD ROCK", True, 0.8), ("RAMAPPA: ON SAND?", False, 2.4)]))
B("కానీ కాకతీయ బిల్డర్లు రివర్స్ చేశారు. ముందు నేలలో ఒక పెద్ద గొయ్యి తవ్వారు.",
  "Kaani Kaakathiiya builderlu reverse chesaaru. Mundhu nelalo oka pedda goyyi thavvaaru.", 4, [
    S("13th-century workers digging a huge square foundation pit in red earth with iron hoes and baskets",
      "a line of women carries baskets of earth up a wooden ramp", "iron hoes, bamboo baskets, a wooden ramp, red dust",
      "wide high-angle shot, 24 mm lens", label="THE PIT", label_te="పునాది గొయ్యి")], tag="pit")
B("లోతు రెండు నుంచి మూడు మీటర్లు. ఆ గోతిని రాళ్లతో కాదు... ఇసుకతో నింపారు.",
  "Lothu rendu nunchi muudu meetarlu. Aa gothini raallatho kaadhu... isukatho nimpaaru.", 4,
  scene=DOC(DOS_T + ", p. 93", DOS, "A SAND CUSHION",
            ["The method of construction of Kakatiya Temples was to excavate a wide foundation pit 2m to 3m deep below "
             "ground level and fill it with sand which acts as a \u201csand cushion\u201d under the foundation"],
            "fill it with sand which acts as a \u201csand cushion\u201d"), reveal=True, tag="pit", callout="2-3 M",
  sub="DEEP PIT")
B("ఆ ఇసుకలో సున్నం, బెల్లం, కరక్కాయ కలిపారని ప్రొఫెసర్ రావు చెబుతారు.",
  "Aa isukalo sunnam, bellam, karakkaaya kalipaarani professor Raavu chebuthaaru.", 4, [
    S("hands mixing pale sand with lime powder, lumps of dark jaggery and dried black myrobalan fruits in a wide pan",
      "the mixture is turned with a wooden paddle", "a clay pot of water, jaggery lumps, dried fruits, lime powder",
      "top-down close-up, 50 mm lens", P="hands only", label="SAND + LIME + JAGGERY", label_te="ఇసుక, సున్నం, బెల్లం"),
    F("sand pouring close up", LAYERS, "zoom_in")], tag="mix")
B("తర్వాత చుట్టూ, సున్నం లేకుండా రాళ్లు పేర్చి ఒక గోడ కట్టారు.",
  "Tharvaatha chuttuu, sunnam lekundaa raallu perchi oka goda kattaaru.", 4, [
    S("workers stacking rough stone blocks without mortar around the edge of the sand-filled pit",
      "a block is lowered into place on the dry-stone wall", "rough stones, no mortar, pale sand inside the wall",
      "medium shot, 35 mm lens"), P(PLINTH, "zoom_in", cue="గోడ")], tag="walls")
B("ఆ గోడ లోపల ఇంకా ఇసుక. పైన ఇంకో చిన్న గోడ, మళ్లీ ఇసుక.",
  "Aa goda lopala inkaa isuka. Paina inko chinna goda, malli isuka.", 4, [
    S("a cut-away illustration of a temple foundation: layers of pale sand boxed in by stepped dry-stone walls",
      "a second, smaller stone wall rises on top and more sand is poured in", "labelled sand layers, stone courses, red earth around",
      "side cut-away view, technical illustration, 35 mm", Sx="a clean cut-away diagram of a temple foundation",
      P=NOBODY, L="even soft light", G=G_CLEAN)], tag="walls")
B("అడుగు నుంచి పైదాకా ఇసుక మందం... దాదాపు ఆరు మీటర్లు! అంటే రెండంతస్తుల ఇల్లంత ఎత్తు.",
  "Adugu nunchi paidhaakaa isuka mandham... dhaadhaapu aaru meetarlu! Ante rendanthasthula illantha etthu.", 4,
  scene=CHECK("THE SAND BOX", [("PIT 2-3 M DEEP", True, 0.6), ("DRY-STONE WALLS, NO MORTAR", True, 1.6),
                               ("ABOUT 6 M OF SAND", True, 2.6)]), tag=["six", "walls"], callout="6 M", sub="OF SAND")
B("ఆ ఇసుక మీద పెద్ద ఇసుకరాతి పలకలు పరిచారు. వాటి మధ్య సిమెంట్ లాంటిదేమీ లేదు.",
  "Aa isuka meedha pedda isukaraathi palakalu parichaaru. Vaati madhya cement laantidhemii ledhu.", 4, [
    P(FLOOR, "zoom_in")], tag="slabs")
B("ఆ నేల మీదే స్తంభాలు, గోడలు, గోపురం. గుడి బరువంతా ఇసుకే మోస్తోంది.",
  "Aa nela meedhey sthambhaalu, godalu, gopuram. Gudi baruvanthaa isukey mosthondhi.", 4, [
    P(SIDE3, "zoom_out")], tag="slabs")
B("మామూలుగా అయితే ఇది పెద్ద రిస్క్. మరి ఇసుక మీద ఇంత బరువు ఎందుకు పెట్టారు?",
  "Maamuulugaa aithe idhi pedda risk. Mari isuka meedha intha baruvu endhuku pettaaru?", 4, [
    S("a heavy stepped temple tower drawn over a box of loose sand, cracks of doubt in the drawing", "a pencil hesitates over the sand",
      "graph paper, an eraser, a red question mark", "top-down close-up, 50 mm lens", Sx=COLLEGE, P=NOBODY, L=TUBE,
      G=G_CLEAN, label="WHY SAND?", label_te="ఇసుక ఎందుకు?")])
B("జవాబు భూకంపం. భూమి కదిలితే, ఆ ప్రకంపనలు ముందు ఈ ఇసుకనే తాకుతాయి.",
  "Javaabu bhuukampam. Bhuumi kadhilithe, aa prakampanalu mundhu ee isukaney thaakuthaayi.", 4, [CLIP(76)],
  tag="quake")
B("ఇసుక రేణువులు కదులుతూ, ఆ కుదుపుల బలాన్ని చాలా వరకు మింగేస్తాయి.",
  "Isuka renuvulu kadhuluthuu, aa kudhupula balaanni chaalaa varaku mingesthaayi.", 4, [
    S("a macro view of sand grains shifting and rolling against each other", "the grains ripple like water and settle",
      "tiny quartz grains, a faint wave passing through them", "macro shot, 100 mm lens", Sx="a cut-away of sand under a stone slab",
      P=NOBODY, L="soft side light", G=G_CLEAN, label="SAND ABSORBS", label_te="ఇసుక మింగేస్తుంది")], tag="quake")
B("పై దాకా చేరేసరికి ఆ దెబ్బ బాగా తగ్గిపోతుంది. ఒక్క మాటలో... ఇసుక ఒక కుషన్.",
  "Pai dhaakaa cheresariki aa dhebba baagaa thaggipothundhi. Okka maatalo... isuka oka cushion.", 4, [
    P(FRONT3, "zoom_out")], tag="quake")
B("ఈ నేల గోదావరి భూకంప జోన్‌లో ఉంది. అందుకే ఈ ప్లాన్.",
  "Ee nela Godhaavari bhuukampa jonelo undhi. Andhuke ee plan.", 4,
  scene=MAP([(TEMPLE_LL, "RAMAPPA", 0.6), (FORT_LL, "WARANGAL", 1.6)], [[79.0, 17.4], [81.2, 18.9]]), tag="mix")
B("ఇంకో తెలివి. రాతి ముక్కల్ని ఇనుప కడ్డీలతో ఒకదానికొకటి బిగించారు.",
  "Inko thelivi. Raathi mukkalni inupa kaddeelatho okadhaanikokati biginchaaru.", 4, [
    S("an iron dowel being hammered into a slot between two carved sandstone beams", "the dowel sinks into the stone",
      "a hammer, an iron dowel, chisel marks", "macro close-up, 85 mm lens", P="hands only", Sx=WORKSHOP,
      label="IRON DOWELS", label_te="ఇనుప కడ్డీలు")], tag="dowels")
B("అందుకే భూమి ఊగితే గుడి మొత్తం ఒకే బండలా కదులుతుందని ఆ ఫైల్ అంటుంది.",
  "Andhuke bhuumi uugithe gudi mottham okey bandalaa kadhuluthundhani aa fail antundhi.", 4, [
    P(SIDE4, "zoom_in")], tag="dowels")
B("రాళ్లు జారకుండా, ఒకదాంట్లో ఒకటి దూరేలా చెక్కారని కూడా అదే ఫైల్ అంటుంది.",
  "Raallu jaarakundaa, okadhaantlo okati dhuurelaa chekkaarani kuudaa adhe fail antundhi.", 4, [
    P(JOINTS, "zoom_in")], tag="interlock")
B("ఒక్కసారి లెక్క చూద్దాం. గొయ్యి, ఇసుక, సున్నం లేని గోడలు, ఇనుప కడ్డీలు.",
  "Okkasaari lekka chuudhaam. Goyyi, isuka, sunnam leni godalu, inupa kaddeelu.", 4,
  scene=CHECK("BUILT FOR EARTHQUAKES", [("SAND BOX UNDER THE FLOOR", True, 0.5), ("DRY-STONE WALLS", True, 1.4),
                                        ("IRON DOWELS", True, 2.3), ("INTERLOCKED STONES", True, 3.2)]),
  tag=["dowels", "interlock"])
B("ఈ డిజైన్ పని చేసిందా? దానికీ ఒక సాక్ష్యం గుడిలోనే ఉంది.",
  "Ee design pani chesindhaa? Dhaanikii oka saakshyam gudiloney undhi.", 4, [
    S("an engineer's torch beam moving along a cracked stone floor slab inside a dim temple hall", "the beam stops on a raised edge",
      "a raised floor slab, dust, carved pillar bases", "low-angle close-up, 35 mm lens", Sx=HALL, L=SHAFT, G=G_MYST,
      P="one hand with a torch only")])
B("కాలక్రమంలో నేల కింది రాతి దూలాలు పగిలి, పది నుంచి ఇరవై సెంటీమీటర్లు పైకి లేచాయి.",
  "Kaalakramamlo nela kindhi raathi dhuulaalu pagili, padhi nunchi iravai centimeterlu paiki lechaayi.", 4, [
    P(FLOOR2, "zoom_in")], tag="beams")
B("అయినా గుడి మొత్తం చెక్కుచెదరలేదని ఆ ఫైల్ అంటుంది. కానీ ఇసుక ఒక్కటే చాలదు.",
  "Ayinaa gudi mottham chekkuchedharaledhani aa fail antundhi. Kaani isuka okkate chaaladhu.", 4, [
    P(SIDE5, "zoom_out"), S("a stone temple standing calm while dust drifts off its plinth after a tremor",
      "the dust settles and the temple stands unchanged", "fallen dust, the stepped plinth, a crack in the floor",
      "wide shot, 28 mm lens", L=GOLD, cue="ఇసుక")], tag="beams")

# ================================================================ 5 THE FLOATING BRICKS
CUR.update(S=KILN, W=CLEAR, L=FIRE, G=G_MYST, P=WORKERS)
B("పైన గోపురం బరువు కూడా తగ్గాలి. అక్కడే ఆ తేలే ఇటుకలు రంగంలోకి దిగాయి.",
  "Paina gopuram baruvu kuudaa thaggaali. Akkadey aa thele itukalu rangamloki dhigaayi.", 5, [
    P(TOWER, "zoom_in")], tag="tower")
B("గర్భగుడి మీది గోపురం ఇటుకలు తేలికైనవి. బరువు తగ్గించడానికే అలా కట్టారు.",
  "Garbhagudi meedhi gopuram itukalu thelikainavi. Baruvu thagginchadaanikey alaa kattaaru.", 5, [
    P(TOWER4, "zoom_in"), P(TOWER2, "zoom_out", cue="ఇటుకలు")], tag="tower")
B("అవి ఎలా చేశారో పక్కా రికార్డ్ ఏదీ లేదు. నిపుణుల అంచనా మాత్రం ఉంది.",
  "Avi elaa chesaaro pakkaa record edhii ledhu. Nipunula anchanaa maathram undhi.", 5, [
    P(TOWER5, "zoom_in")], tag="recipe")
B("చెరువు అడుగు బంకమట్టికి, అడవిలో దొరికే జిగురు, జనపనార, వరి పొట్టు కలిపి ఉంటారని డాసియర్ అంటుంది.",
  "Cheruvu adugu bankamattiki, adavilo dhorike jiguru, janapanaara, vari pottu kalipi untaarani dossier antundhi.", 5, [
    S("hands kneading grey clay with rice husk, jute fibre and lumps of tree gum on a wooden board beside a lake",
      "rice husk is pressed into the clay", "a pile of rice husk, a bundle of jute, amber tree-gum lumps, wet clay",
      "top-down close-up, 50 mm lens", P="hands only", Sx=LAKE, L=SUN, label="CLAY + HUSK + GUM",
      label_te="మట్టి, పొట్టు, జిగురు"),
    F("clay brick making india", TOWER5, "pan_right")], tag="recipe")
B("ప్రత్యేకమైన బట్టీల్లో కాల్చినప్పుడు, ఆ జిగురు, పొట్టు కాలి ఆవిరైపోయాయి.",
  "Prathyekamaina batteello kaalchinappudu, aa jiguru, pottu kaali aaviraipoyaayi.", 5, [CLIP(91)], tag="recipe")
B("వాటి స్థానంలో ఇటుక లోపల చిన్న చిన్న గాలి గదులు మిగిలాయి.",
  "Vaati sthaanamlo ituka lopala chinna chinna gaali gadhulu migilaayi.", 5, [
    S("a broken pale brick showing hundreds of tiny closed air pockets inside, like a sponge", "light catches the pores",
      "a cut face of the brick, tiny round holes, brown clay", "macro close-up, 100 mm lens", Sx="a dark studio table",
      P=NOBODY, L="soft side light", G=G_CLEAN, label="AIR POCKETS", label_te="గాలి గదులు")], tag="pores")
B("ఆ గదులు ఒకదానికొకటి కలవవు. అగ్నిపర్వతం రాయి ప్యూమిస్ లాగా.",
  "Aa gadhulu okadhaanikokati kalavavu. Agniparvatham raayi pumice laagaa.", 5,
  scene=DOC(DOS_T + ", p. 41", DOS, "LIKE PUMICE",
            ["The organic resins at higher temperatures got volatilized leaving behind holes which are not "
             "interconnected like the pumice in volcanic eruptions."],
            "holes which are not interconnected like the pumice"), tag="pores")
B("అందుకే నీళ్లు లోపలికి ఇంకవు. ఇటుక లోపల గాలి అలాగే ఉండిపోతుంది.",
  "Andhuke neellu lopaliki inkavu. Ituka lopala gaali alaage undipothundhi.", 5, [
    S("water beading on the smooth surface of a pale brick without soaking in", "a drop rolls off the edge",
      "round water drops, a smooth brown surface", "macro close-up, 100 mm lens", Sx="a dark studio table", P=NOBODY,
      L="soft side light", G=G_CLEAN)], tag="pores")
B("గాలి నిండిన ఇటుక నీటి కంటే తేలిక. అందుకే... అది మునగదు, తేలుతుంది!",
  "Gaali nindina ituka neeti kante thelika. Andhuke... adhi munagadhu, theluthundhi!", 5, [CLIP(95)], reveal=True,
  tag=["float", "density"])
B("మామూలు ఇటుక సాంద్రత దాదాపు టూ పాయింట్ టూ. నీళ్లది వన్.",
  "Maamuulu ituka saandhratha dhaadhaapu two point two. Neelladhi one.", 5, [
    S("a modern red brick and a pale ancient brick side by side on a laboratory balance", "the red brick's pan sinks low",
      "a brass balance, a steel ruler, a jar of water", "medium close-up, 50 mm lens", Sx=COLLEGE, P=NOBODY, L=TUBE,
      G=G_CLEAN, label="2.2 vs 1.0", label_te="మామూలు ఇటుక, నీళ్లు")], tag="density")
B("రామప్ప ఇటుకది మాత్రం, జీరో పాయింట్ ఎయిటీ ఫైవ్ నుంచి జీరో పాయింట్ నైంటీ.",
  "Raamappa itukadhi maathram, zero point eighty five nunchi zero point ninety.", 5,
  scene=CHECK("DENSITY (G/CC)", [("NORMAL BRICK: 2.2", False, 0.5), ("WATER: 1.0", True, 1.5),
                                 ("RAMAPPA BRICK: 0.85-0.90", True, 2.7)]), tag="density", callout="0.85-0.90",
  sub="G/CC")
B("అంటే అదే సైజు మామూలు ఇటుకలో, సగం బరువు కూడా ఉండదు.",
  "Ante adhe saizu maamuulu itukalo, sagam baruvu kuudaa undadhu.", 5, [
    P(TOWER6, "zoom_in"), S("two bricks of the same size on two kitchen scales: a red one heavy, a pale porous one less than half",
      "the needle of the second scale stops low", "two kitchen scales, two bricks, a white table", "medium close-up, 50 mm lens",
      Sx=COLLEGE, P=NOBODY, L=TUBE, G=G_CLEAN, cue="సగం")], tag="density")
B("ఒక్కో ఇటుక దాదాపు పద్నాలుగు అంగుళాల పొడవు. బరువు దాదాపు మూడు కిలోలే అని ఆ ఫైల్ అంటుంది.",
  "Okko ituka dhaadhaapu padhnaalugu angulaala podavu. Baruvu dhaadhaapu muudu kiloley ani aa fail antundhi.", 5, [
    S("a big pale brown porous brick next to a 30 cm steel ruler and a kitchen scale", "the scale shows almost three kilos",
      "tiny holes on the brick, a steel ruler, a kitchen scale", "top-down close-up, 50 mm lens", Sx=COLLEGE,
      P=NOBODY, L=TUBE, G=G_CLEAN, label="14 INCH, ~3 KG", label_te="పెద్ద ఇటుక, తక్కువ బరువు")], tag="bricksize")
B("తేలిక అంటే బలహీనం కాదు. మామూలు ఇటుక కంటే ఎక్కువ బలం మోస్తాయని కూడా అదే ఫైల్ రాసింది.",
  "Thelika ante balaheenam kaadhu. Maamuulu ituka kante ekkuva balam mosthaayani kuudaa adhe fail raasindhi.", 5, [
    P(TOWER7, "zoom_in")], tag="bricksize")
B("ఆ ఇటుకల్ని పేర్చి, మెట్లు మెట్లుగా గోపురం పైకి లేపారు.",
  "Aa itukalni perchi, metlu metlugaa gopuram paiki lepaaru.", 5, [CLIP(101)], tag="tower")
B("ఇంకో తెలివి... ఆ గోపురం లోపల బోలుగా, ఖాళీగా కట్టారని ఆ ఫైల్ అంటుంది.",
  "Inko thelivi... aa gopuram lopala bolugaa, khaaliigaa kattaarani aa fail antundhi.", 5, [
    P(TOWER8, "zoom_in")], tag="hollow")
B("పైన బరువు తక్కువ, కింద ఇసుక కుషన్. ఈ జంటే ఈ గుడి బలం.",
  "Paina baruvu thakkuva, kinda isuka cushion. Ee jantey ee gudi balam.", 5,
  scene=SPLIT(TOWER2, "LIGHT TOWER", LAYERS, "SAND BELOW"))
B("మధ్యయుగంలో ఇలాంటి మెటీరియల్ ప్రపంచంలో ఎక్కడా కనిపించలేదని, ఆ డాసియర్ గట్టిగా రాసింది.",
  "Madhyayugamlo ilaanti material prapanchamlo ekkadaa kanipinchaledhani, aa dossier gattigaa raasindhi.", 5, [
    P(TOWER9, "zoom_out")], tag="bricksize")
B("ఈ డిజైన్‌కి అసలు పరీక్ష తర్వాత వచ్చింది. ఈసారి భూకంపం కాదు, యుద్ధం.",
  "Ee designki asalu pariiksha tharvaatha vachchindhi. Eesaari bhuukampam kaadhu, yuddham.", 5, [
    S("a dust storm raised by a distant army of horsemen approaching a Deccan city wall", "banners appear through the dust",
      "spears, banners, a stone city wall, dry fields", "wide shot, 35 mm lens", P=SOLDIERS,
      Sx="the stone walls of Orugallu (Warangal) fort in the 14th century, dry Deccan plain", W=CLEAR, L=SUN,
      G=G_ARCH)])
B("ఢిల్లీ సుల్తానుల సైన్యాలు, ఓరుగల్లు మీదకు మళ్లీ మళ్లీ దండెత్తాయి.",
  "Dhilli sulthaanula sainyaalu, Orugallu meedhaku malli malli dhandetthaayi.", 5,
  scene=MAP([(DELHI_LL, "DELHI", 0.6), (FORT_LL, "WARANGAL", 2.2)], [[76.0, 16.8], [81.0, 29.2]],
            [(DELHI_LL, FORT_LL, 1.2)]), tag="sultans")
B("పదమూడు వందల ఇరవై మూడులో ఓరుగల్లు పడిపోయింది. రాజు ప్రతాపరుద్రుడు బందీగా ఢిల్లీ వెళ్లాడు.",
  "Padhamuudu vandala iravai muudulo Orugallu padipoyindhi. Raaju Prathaaparudhrudu bandheegaa Dhilli vellaadu.", 5, [
    S("the massive stone walls and a carved stone gateway of the Kakatiya fort of Orugallu (Warangal) in the 13th century", "smoke rises over the broken gateway", "dressed granite blocks, banners, a moat", "wide shot, 28 mm lens", P=SOLDIERS, Sx="the 13th-century Kakatiya fort of Orugallu (Warangal): huge dressed-granite walls and carved stone gateways", W=CLEAR, L=SUN, G=G_WARM, label="1323"), P(WALLFRONT, "zoom_out", cue="ప్రతాపరుద్రుడు")], tag="y1323")
B("ఆ యుద్ధాల్లో పెద్ద గుడులు ధ్వంసమయ్యాయి. రామప్ప గుడి కూడా దోపిడీకి గురైంది.",
  "Aa yuddhaallo pedda gudulu dhvamsamayyaayi. Raamappa gudi kuudaa dhopidiiki guraindhi.", 5, [
    P(RUINS2, "pan_left")], tag="plunder")
B("అయినా ఎనిమిది వందల ఏళ్ల ఎండలు, వానలు, కుదుపులు దాటి... గుడి నిలబడే ఉంది.",
  "Ayinaa enimidhi vandala ella endalu, vaanalu, kudhupulu dhaati... gudi nilabade undhi.", 5,
  [CLIP(109, label="EARTHQUAKE", label_te="భూకంపం")], tag="age")
B("ఆ ఇసుక పెట్టె, తేలే ఇటుకలే ఈ గుడికి ప్రపంచ గుర్తింపు తెచ్చాయి.",
  "Aa isuka pette, thele itukaley ee gudiki prapancha gurthimpu thechchaayi.", 5, [
    P(UNESCO, "zoom_in")], tag="tag_reason")

# ================================================================ 6 THE LONG WAIT, AND THE ANSWER
CUR.update(S=OFFICE, W=STILLAIR, L=TUBE, G=G_ARCH, P=NOBODY)
B("కానీ ఆ గుర్తింపు అంత ఈజీగా రాలేదు. దానికి దశాబ్దాల పోరాటం పట్టింది.",
  "Kaani aa gurthimpu antha easygaa raaledhu. Dhaaniki dhashaabdhaala poraatam pattindhi.", 6, [
    P(OLD1917, "zoom_out")], tag="struggle")
B("రెండు వేల తొమ్మిదిలో ఇద్దరు కలిశారు. ప్రొఫెసర్ రావు, రిటైర్డ్ ఐ ఏ ఎస్ అధికారి పాపారావు ఒక ట్రస్ట్ పెట్టారని పత్రికల కథనం.",
  "Rendu vela thommidhilo iddharu kalishaaru. Professor Raavu, retired I A S adhikaari Paapaaraavu oka trust "
  "pettaarani patrikala kathanam.", 6, [
    S("two older men seen from behind walking through the temple lawns with a folder of papers", "they stop and look at the tower",
      "a cloth bag, a folder of papers, green lawns", "wide shot from behind, 35 mm lens",
      P="two older Indian men in shirts and trousers seen from behind (roles, never portraits)", Sx=TEMPLE, W=CLEAR,
      L=GOLD, G=G_WARM, label="2009")], tag="trust")
B("దాని పేరు కాకతీయ హెరిటేజ్ ట్రస్ట్. లక్ష్యం ఒక్కటే... యునెస్కో గుర్తింపు.",
  "Dhaani peru Kaakathiiya Heritage Trust. Lakshyam okkatey... UNESCO gurthimpu.", 6, [
    P(INFO, "zoom_in")], tag="trust")
B("రెండు వేల పద్నాలుగులో, ఈ గుడి పేరు యునెస్కో తాత్కాలిక జాబితా కోసం పారిస్ చేరింది.",
  "Rendu vela padhnaalugulo, ee gudi peru UNESCO thaathkaalika jaabithaa kosam Paris cherindhi.", 6,
  scene=DOC(DOS_T + ", p. 45", DOS, "TENTATIVE LIST, 2014",
            ["Rudreshwara (Ramappa) Temple, Palampet was enlisted in the tentative list by the UNESCO, World Heritage "
             "Centre on 15/04/2014 under the title The Glorious Kakatiya Temples and Gateways"],
            "enlisted in the tentative list"), tag="tentative")
B("మొదట వేయి స్తంభాల గుడి, వరంగల్ కోట గుడితో కలిపి పంపారు. చివరికి రామప్ప ఒక్కటే మిగిలింది.",
  "Modhata veyyi sthambhaala gudi, Warangal kota gudhitho kalipi pampaaru. Chivariki Raamappa okkatey migilindhi.", 6, [
    P(FRONT4, "zoom_in")], tag="serial")
B("రెండు వేల పందొమ్మిదిలో, మన దేశం యునెస్కోకి పంపిన ఒకే ఒక్క నామినేషన్ ఇదే.",
  "Rendu vela pandhommidhilo, mana dhesham UNESCO ki pampina okey okka nomination idhey.", 6, [
    S("three foreign heritage experts seen from behind examining the carved plinth of a sandstone temple with a torch",
      "one of them runs a hand along a stone joint", "a torch, a clipboard, a camera on a strap", "medium shot from behind, 35 mm lens",
      P="three heritage experts in casual shirts seen from behind (roles, never portraits)", Sx=TEMPLE, W=CLEAR, L=SUN,
      G=G_WARM, label="2019")], tag="only")
B("అందరి ఆశ ఒక్కటే. తేలే ఇటుకలు, ఇసుక పెట్టె ప్రపంచానికి అర్థం కావాలి.",
  "Andhari aasha okkatey. Thele itukalu, isuka pette prapanchaaniki artham kaavaali.", 6, [
    P(TOWER10, "zoom_in")])
B("తర్వాత కోవిడ్ వచ్చింది. రెండు వేల ఇరవైలో ఆ కమిటీ సమావేశమే జరగలేదు.",
  "Tharvaatha Covid vachchindhi. Rendu vela iravailo aa committee samaaveshamey jaragaledhu.", 6, [
    S("an empty conference hall with rows of chairs and country name plates, lights dimmed", "dust drifts in a beam of light",
      "empty chairs, folded flags, name plates", "wide shot, 24 mm lens", Sx="an empty international conference hall",
      L="dim light through tall windows", G=G_ARCH)], tag="covid")
B("చివరికి రెండు వేల ఇరవై ఒకటి, జులై ఇరవై ఐదు, ఆదివారం. సమావేశం ఆన్‌లైన్‌లో.",
  "Chivariki rendu vela iravai okati, July iravai aidu, aadhivaaram. Samaavesham onlinelo.", 6, [
    S("a laptop screen in a dark room showing a grid of video windows of a committee meeting", "a new agenda item appears on the screen",
      "a cup of tea, a notebook, a phone face down", "over-the-shoulder close-up, 35 mm lens", Sx=SCREEN,
      L="cold screen light", G=G_MYST, label="25 JULY 2021")], tag="covid")
B("చైనా అధ్యక్షతన, ఇరవై ఒక్క దేశాల కమిటీ ముందుకు మన గుడి పేరు వచ్చింది.",
  "China adhyakshathana, iravai okka dheshaala committee mundhuku mana gudi peru vachchindhi.", 6,
  scene=CHECK("44TH SESSION, ONLINE", [("21 COMMITTEE MEMBERS", True, 0.6), ("CHINA IN THE CHAIR", True, 1.6),
                                       ("RAMAPPA ON THE AGENDA", True, 2.6)]), tag="committee")
B("మన టీమ్ ఊపిరి బిగబట్టి చూసింది. గోళ్లు కొరుక్కునే టెన్షన్ అని ప్రొఫెసర్ రావు చెబుతారు.",
  "Mana team uupiri bigabatti chuusindhi. Gollu korukkune tension ani professor Raavu chebuthaaru.", 6, [
    S("a small group of people seen from behind watching a laptop in a dim room, one gripping a pen tightly",
      "everyone leans toward the screen", "cups of tea, a notebook, a framed temple photo on the wall",
      "medium shot from behind, 35 mm lens", P="four Indian men and women seen from behind (roles, never portraits)",
      Sx=SCREEN, L="cold screen light", G=G_MYST)], tag="nailbiting")
B("ఆ రోజు ప్రకటన వచ్చింది. రామప్ప గుడి... ప్రపంచ వారసత్వ ప్రదేశం!",
  "Aa roju prakatana vachchindhi. Raamappa gudi... prapancha vaarasathva pradhesham!", 6,
  scene=DOC("Rudreswara Temple (Ramappa Temple) at Palampet, Warangal, Telangana inscribed on UNESCO's World Heritage List",
            PIB, "INSCRIBED",
            ["In yet another landmark achievement, India's nomination of Rudreswara Temple, (also known as the Ramappa "
             "Temple) at Palampet, Mulugu district, near Warangal in the state of Telangana has been inscribed on "
             "UNESCO's World Heritage list."],
            "has been inscribed on UNESCO's World Heritage list", style="news", outlet="PIB", date="25 Jul 2021"),
  reveal=True, tag="inscribed")
B("యునెస్కో ఒక్క మాటలో ట్వీట్ చేసింది... బ్రావో!",
  "UNESCO okka maatalo tweet chesindhi... Bravo!", 6, [
    S("a phone screen in a dark room showing a short social-media post with the single word Bravo and a temple photo",
      "a thumb hovers over the screen", "a cup of tea, a notebook, the glow of the phone", "close-up, 50 mm lens", Sx=SCREEN,
      P="one hand only", L="cold screen light", G=G_MYST)], tag="tweet")
B("యునెస్కో లిస్ట్‌లో పేరు కాకతీయ రుద్రేశ్వర ఆలయం. రామప్ప పేరు బ్రాకెట్‌లో ఉంటుంది.",
  "UNESCO listlo peru Kaakathiiya Rudhreshwara aalayam. Raamappa peru brackettlo untundhi.", 6, [
    P(UNESCO2, "zoom_in")], tag="listname")
B("ఇంకో విషయం. మార్కో పోలో ఈ గుడిని పొగిడాడని, ఒక కథ బాగా తిరుగుతోంది.",
  "Inko vishayam. Marco Polo ee gudini pogidaadani, oka katha baagaa thiruguthondhi.", 6, [
    S("an old leather travel journal open on a table with a quill and a map of medieval India", "a page turns in the wind",
      "a quill, an ink pot, a faded map, a compass", "top-down close-up, 50 mm lens", Sx="a 13th-century traveller's tent",
      L=LAMP, G=G_ARCH, label="MARCO POLO?")], tag="polo")
B("దేవాలయాల గెలాక్సీలో అత్యంత ప్రకాశవంతమైన నక్షత్రం, అని ఆయన అన్నాడని ఆ కథ.",
  "Dhevaalayaala galaxylo athyantha prakaashavanthamaina nakshathram, ani aayana annaadani aa katha.", 6, [
    P(NIGHT, "zoom_out")], tag="polo")
B("కానీ ఆ మాట పండితుడు యజ్దానీదని, లైవ్ హిస్టరీ ఇండియా రాసింది.",
  "Kaani aa maata pandithudu Yazdani dhani, Live History India raasindhi.", 6,
  scene=DOC("Live History India: Ramappa Temple, Legacy of the Kakatiyas", LHI, "WHO SAID IT?",
            ["According to G Yazdani, a scholar in Deccan history, it is \u201cthe brightest star in the galaxy of Deccan "
             "temples\u201d."],
            "According to G Yazdani"), tag="yazdani_star")
B("ప్రభుత్వ ప్రెస్ నోట్ అయితే, ఎవరో ఒక యాత్రికుడు అన్నాడని మాత్రమే చెప్పింది.",
  "Prabhuthva press note aithe, evaro oka yaathrikudu annaadani maathrame cheppindhi.", 6, [
    P(FRONT6, "zoom_in")], tag="traveller")
B("మార్కో పోలో పేరుకి గట్టి ఆధారం నాకు దొరకలేదు. అందుకే దాన్ని కథగానే చెప్పాను.",
  "Marco Polo peruki gatti aadhaaram naaku dhorakaledhu. Andhuke dhaanni kathagaane cheppaanu.", 6, [
    S("an old travel journal closed on a table, a magnifying glass resting on it, a question mark scratched in the dust",
      "the lamp flame dips", "a quill, an ink pot, dust", "top-down close-up, 50 mm lens", Sx="a scholar's desk",
      L=LAMP, G=G_ARCH, label="NO PROOF", label_te="ఆధారం లేదు")], tag="polo")
B("ఇక మన మొదటి ప్రశ్నకు వద్దాం. ఆ ఇటుక ఎందుకు తేలింది?",
  "Ika mana modhati prashnaku vaddhaam. Aa ituka endhuku thelindhi?", 6, [
    P(TOWER, "zoom_in")])
B("లోపల కలవని గాలి గదులు. నీటి కంటే తక్కువ సాంద్రత. అంతే, మ్యాజిక్ లేదు.",
  "Lopala kalavani gaali gadhulu. Neeti kante thakkuva saandhratha. Anthe, magic ledhu.", 6,
  scene=CHECK("THE ANSWER", [("CLOSED AIR POCKETS INSIDE", True, 0.6), ("LIGHTER THAN WATER: 0.85-0.90", True, 1.8),
                             ("SAND SOAKS UP THE SHAKING", True, 3.0)]), tag=["pores", "density"])
B("ఇసుక భూకంపం దెబ్బని మింగేసింది. పైన తేలిక గోపురం, బరువు తక్కువ.",
  "Isuka bhuukampam dhebbani mingesindhi. Paina thelika gopuram, baruvu thakkuva.", 6, [
    P(SIDE6, "zoom_out")], tag="quake")
B("కానీ ఒక ప్రశ్న మాత్రం ఇంకా తేలలేదు. ఈ ఆలోచన అసలు ఎవరిది?",
  "Kaani oka prashna maathram inkaa thelaledhu. Ee aalochana asalu evaridhi?", 6, [
    P(MAD1, "zoom_in")])
B("సేనాని రుద్రుడిదా? రామప్ప అనే శిల్పిదా? లేక పేరు తెలియని ఎంతో మంది పనివాళ్లదా?",
  "Senaani Rudrudidhaa? Raamappa ane shilpidhaa? Leka peru theliyani entho mandhi panivaalladhaa?", 6, [
    P(EAVES, "pan_left")], tag="who")
B("వాళ్ల పేర్లు కాలంలో మునిగిపోయాయి. వాళ్ల ఇటుకలు మాత్రం ఇంకా తేలుతూనే ఉన్నాయి.",
  "Vaalla perlu kaalamlo munigipoyaayi. Vaalla itukalu maathram inkaa theluthuuney unnaayi.", 6, [
    P(SUNSET, "zoom_out")])
B("మీరు రామప్ప వెళ్లారా? ఆ ఇటుకను చేతిలో పట్టుకుని చూశారా? కామెంట్‌లో చెప్పండి.",
  "Meeru Raamappa vellaaraa? Aa itukanu chethilo pattukuni chuushaaraa? Commentlo cheppandi.", 6, [
    P(PILGRIM, "zoom_in")])
B("మన తెలుగు నేల కట్టిన ఇలాంటి కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana Telugu nela kattina ilaanti kathala kosam, subscribe chesukondi.", 6, [
    P(AERIAL, "zoom_out")])


# ================================================================ PROOF TABLE
def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("The bricks of the tower float on water: density 0.85-0.90 g/cc (water 1 g/cc).", ["hook", "float", "density"],
      "fact", [DOS, TT1, TT2],
      "These bricks float on water with a density ranging from 0.85gm./cc to 0.90gm/cc, which are highly porous and "
      "with very low permeability"),
    C("A normal brick has a density of about 2.2 g/cc and sinks.", ["normal", "density"], "fact", [DOS, TT1],
      "The bricks used nowadays measure 2.2 gms/cc in density"),
    C("The tower (vimana) is built of lightweight porous 'floating bricks' to reduce the load on the roof.",
      ["tower"], "fact", [INC, DOS, DRI],
      "This tower is made of lightweight porous bricks known as \u2018floating bricks\u2019, which help alleviate the load "
      "on the roof structures."),
    C("The Rudreswara temple was built in 1213 AD by Recharla Rudra, a general of Kakatiya king Ganapati Deva (about "
      "800 years ago).", ["age", "y1213", "ganapati", "rudra"], "fact", [PIB, LHI, DRI],
      "The Rudreswara temple was constructed in 1213 AD during the reign of the Kakatiya Empire by RecharlaRudra, a "
      "general of Kakatiya king Ganapati Deva."),
    C("The temple stands on a sand-box: even the load-bearing parts do not rest on hard rock.",
      ["sand_tease", "no_rock", "sandbox", "slabs"], "fact", [DOS, DRI],
      "It has been confirmed that even for the load bearing elements; the foundations have not been taken on the hard "
      "strata."),
    C("The temple is known by the name of its sculptor, Ramappa, who worked on it for 40 years.",
      ["name_tease", "named"], "fact", [PIB, LHI, DRI],
      "It is also knownas the Ramappa temple, after the sculptor who executed the work in the temple for 40 years."),
    C("Who Ramappa was is known only from tradition: the inscription credits the general Recharla Rudra.", ["who"],
      "legend", [LHI, PIB],
      "But who exactly built the Ramappa Temple? An inscription on the shrine dates it to 1213 CE and attributes its "
      "construction to Recharla Rudra, a general under Ganapathi Deva."),
    C("The civil engineering department of REC (now NIT) Warangal made a geotechnical study of the temple for the "
      "ASI; Prof. Panduranga Rao says it began in 1984 and their report ran to 500 pages.",
      ["project1984", "no_rock", "size", "light", "report"], "fact", [DOS, TT2, TT1],
      "ASI got a research report prepared by the Department of Civil Engineering, Regional Engineering College, "
      "Warangal on the \u2018Geotechnical Appraisal and Evaluation of Kakatiya Monuments\u2019"),
    C("The floating bricks are unusually big (14 x 6 x 4 inches) yet weigh only about 3 kg, and are stronger than a "
      "normal brick (over 30 against about 20 kg/cm2), per the ASI dossier; it says no such material is known "
      "elsewhere in the medieval world.", ["size", "light", "bricksize"], "legend", [DOS],
      "These light and spongy bricks are brown in colour and unusually big in size"),
    C("Under Ganapatideva (1199-1261) the Telugu-speaking region was united under one rule for the first time.",
      ["united"], "fact", [DOS, LHI],
      "During Ganapatideva\u2019s reign (1199-1261 CE.), for the first time the Telugu speaking region got united under "
      "one unified rule."),
    C("The temple is at Palampet, about 77 km from Warangal.", ["place"], "fact", [PIB, LHI],
      "Located 77 km from Warangal and 157 km from Hyderabad"),
    C("The presiding deity is Ramalingeswara Swamy.", ["deity"], "fact", [PIB, DRI],
      "The presiding deity here is RamalingeswaraSwamy."),
    C("Historians believe it was built on the site of an older, dilapidated temple.", ["older"], "legend", [BBC],
      "Historians believe that it was built on the site of an older temple that had since become dilapidated."),
    C("Rudra built a big tank and the town of Akunuru on its bund, and the Katesvara and Kamesvara temples on either "
      "side.", ["tank", "kate"], "fact", [DOS, HAS, INC],
      "Recharla Rudra constructed a big tank and a town named Akunuru on the tank bund and the Temple of Rudreshwara "
      "in the town."),
    C("Building it took around 40 years.", ["forty"], "fact", [DOS, INC, PIB],
      "The construction of this sandstone temple commenced in 1213 CE and is estimated to have taken around 40 years "
      "to complete."),
    C("Ramappa lake is a Kakatiya reservoir and still irrigates the farmers' fields.", ["lake"], "fact", [INC, LHI],
      "They built the reservoir by excavating an area ringed by a semicircular chain of hills."),
    C("A dolerite pillar in a small four-pillared mandapa carries Recharla Rudra's 201-line inscription, dated Saka "
      "1135 (1213 AD).", ["pillar", "y1213"], "fact", [DOS, HAS, LHI],
      "A small Mandapa having four pillars supporting its flat roof houses a dolerite pillar on which is engraved 201 "
      "line inscription of the famous Recharla Rudra."),
    C("In December 1916 G. Yazdani took ink estampages of the Palampet inscriptions (a 1919 report).", ["estampage"],
      "legend", [HAS],
      "In December 1916, Mr. G. Yazdani visited the temples at Palampet and Uparpalli and obtained ink estampages of "
      "all the inscriptions there"),
    C("The dossier says it is the first temple in history remembered by its sculptor's name rather than its god's.",
      ["first_name"], "fact", [DOS, LHI],
      "For the first time in the history, a temple is popularly remembered by the name of its sculptor rather than "
      "the deity residing in the temple."),
    C("The tourism ministry's page mixes up the two men: it calls the namesake 'its sculptor Recherla Rudra'.",
      ["mixup"], "fact", [INC, LHI],
      "its namesake is its sculptor Recherla Rudra"),
    C("Almost life-size black dolerite maiden figures (madanikas) are bracket figures that hold up the overhanging "
      "eaves; among them a huntress with a bow and a Nagini holding snakes.",
      ["dancers", "madanika", "brackets", "lifesize", "huntress"], "fact", [DOS, LHI],
      "Other than the dancing girls, there are four distinctive illustrations, three of them portraying real-life "
      "scenes and the fourth a mythical Nagini with snakes."),
    C("The ASI dossier captions one figure 'Nartaki in high heels' and quotes Yazdani comparing the brackets favourably "
      "with the caryatids of the Erechtheum.", ["heels"], "legend", [DOS],
      "the figure brackets at Palampeta occupy a distinct position among the sculptures of their kind, showing "
      "elegance combined with a joyful mood."),
    C("Dolerite is very hard to carve but takes a mirror-like polish and lasts.", ["dolerite"], "fact", [DOS, INC],
      "Dolerite is an extremely tough stone to carve, but once cut and polished, endures for all time"),
    C("The sculptures show the dance customs and culture of the Kakatiya period, with dancing figures on the pillars.",
      ["culture", "dance_carv"], "fact", [INC, LHI, DOS],
      "The sculptures within the temple, showcasing regional dance customs and Kakatiyan culture, are of exceptional "
      "artistic quality."),
    C("Jaya (Jayapa), commander of King Ganapati's elephant forces, wrote the Nrttaratnavali in AD 1253-4.", ["jaya"],
      "fact", [NRT, IHO],
      "From history and epigraphy, we know that Ganapati is the Kakatiya ruler of that name and the author Jaya, the "
      "commander of his elephant-forces"),
    C("Disputed: the ASI dossier says one madanika dances in a pose from Jaya's book; V. Raghavan, the book's editor, "
      "says the idea that the Palampet sculptures illustrate it 'lacks foundation'.", ["pose_claim", "raghavan"],
      "legend", [NRT, DOS],
      "The supposition by historical scholars or some of the more enthusiastic writers on cultural subjects that the "
      "Palampet dance-sculptures illustrate Jaya's Nrttaratnavali lacks foundation."),
    C("The sculptures are believed to have inspired the revival of the Perini dance (Nataraja Ramakrishna).",
      ["perini"], "legend", [BBC, LHI, IHO],
      "Its sculptures celebrate dance and they are believed to have inspired a famed male dance teacher at the time "
      "to revive a warrior dance performed by men."),
    C("The Nandi in front sits in a mandapa whose roof and pillars have fallen.", ["nandi"], "fact", [DOS, LHI],
      "Behind the temple is a roofless stone structure where Lord Shiva\u2019s vahan or \u2018vehicle\u2019 \u2013 the seated "
      "Nandi (the bull) \u2013 is kept"),
    C("The Nandi is cut from one dolerite monolith with veins shown under the skin and seems to look at you from "
      "every angle (ASI dossier).", ["nandi_veins"], "legend", [DOS],
      "A unique feature of this Nandi is that from which every angle you look at its face; it appears to be looking "
      "at the on-looker."),
    C("Kakatiya builders dug a wide pit 2-3 m deep and filled it with sand as a 'sand cushion'.", ["pit"], "fact",
      [DOS, DRI],
      "excavate a wide foundation pit 2m to 3m deep below ground level and fill it with sand which acts as a "
      "\u201csand cushion\u201d under the foundation"),
    C("Prof. Rao: the pit was filled with sand-lime, jaggery and karakkaya to absorb earthquake waves, the site lying "
      "in the seismic zone of the Godavari belt.", ["mix"], "legend", [TT2, DRI, DOS],
      "with a mixture of sand-lime, jaggery (for binding) and Karakkaya (black myrobalan fruit), as foundations before "
      "the stronger structures were constructed on these \u2018sandboxes\u2019 to absorb the waves of the earthquake as "
      "the site located under a seismic zone of the Godavari belt"),
    C("Dry-stone retaining walls without mortar were built round it and filled with sand, then a second wall; about "
      "6 m of sand in all.", ["walls", "six"], "fact", [DOS, DRI],
      "Thus the total sand thickness from the bottom of the foundation pit to the top of the second retaining wall was "
      "about 6.00 m."),
    C("Earthquake vibrations lose their strength in the sand before they reach the building.", ["quake"], "fact",
      [DRI, DOS],
      "Most of the vibrations caused by earthquakes lose their strength while passing through the sand by the time "
      "they reach the actual foundation of the building."),
    C("Iron dowels tie the stones so the temple moves as one monolithic unit in an earthquake.", ["dowels"],
      "legend", [DOS],
      "the Kakatiya engineers had integrated all the rock elements with iron dowels, thus creating stability even "
      "during earthquakes of moderate intensity."),
    C("The stones are interlocked without any binding material.", ["interlock"], "legend", [DOS],
      "The stone components in the construction were joined together without the use of any binding material."),
    C("Floor beams have failed and heaved 10-20 cm, yet the whole structure is intact.", ["beams"], "legend", [DOS],
      "the floor beams have failed viloently creating upheavels to the tune of 10cm to 20cm have created differential "
      "settements in the structure and yet, the entire structure is intact."),
    C("Presumed recipe: tank-bed clay mixed with gum karaya, jute and rice husk, fired in special kilns; the burnt-out "
      "resins left closed holes like pumice.", ["recipe", "pores"], "legend", [DOS],
      "The organic resins at higher temperatures got volatilized leaving behind holes which are not interconnected "
      "like the pumice in volcanic eruptions."),
    C("The spire is hollow inside, reducing the load on the columns.", ["hollow"], "legend", [DOS],
      "The spire itself was hollow inside resulting in a reduction of load on the supporting columns."),
    C("Delhi Sultanate armies attacked Warangal; in 1323 it fell and Prataparudra was sent prisoner to Delhi.",
      ["sultans", "y1323"], "fact", [DOS, HAIG, LHI],
      "Later in the same year or, according to another account, in 1323, Muhammad bin Tughlaq returned to Warangal, "
      "on which occasion the city was captured and Prataparudradeva II was sent as a prisoner to Delhi"),
    C("Major Kakatiya temples were destroyed; the Ramappa temple too was plundered.", ["plunder"], "fact",
      [DOS, LHI],
      "During these conquests, many structures were plundered including the Ramappa Temple."),
    C("The sand-box and the floating bricks won the temple its World Heritage status.", ["tag_reason"], "fact",
      [INC, TT1],
      "Ramappa Temple earned worldwide acclaim when it was inscribed onto UNESCO's World Heritage list due to its "
      "remarkable construction technique."),
    C("Prof. Rao and retired IAS officer B. V. Papa Rao set up the Kakatiya Heritage Trust in 2009 for the heritage tag "
      "(the ASI dossier cites the trust's publications); the campaign took decades.", ["struggle", "trust"],
      "legend", [TT2, DOS],
      "We floated the Kakatiya Heritage Trust (KHT) in 2009 for the purpose"),
    C("On 15/04/2014 the temple entered UNESCO's tentative list in a serial nomination with the Thousand Pillar "
      "temple and the Swayambhu temple of Warangal fort; later only Ramappa was nominated.", ["tentative", "serial"],
      "fact", [DOS, TT2],
      "was enlisted in the tentative list by the UNESCO, World Heritage Centre on 15/04/2014 under the title The "
      "Glorious Kakatiya Temples and Gateways"),
    C("Ramappa was India's only nomination for 2019.", ["only"], "fact", [PIB, DRI],
      "was proposed by the government as its only nomination for the UNESCO World Heritage site tag for the year "
      "2019."),
    C("COVID stopped the 2020 meeting; the discussion was held online on Sunday 25 July 2021 before a 21-member "
      "committee chaired by China.", ["covid", "committee"], "fact", [PIB, TT1],
      "owing to the COVID-19 pandemic, the meeting of the World Heritage Committee(WHC) of UNESCO could not be "
      "conducted in 2020"),
    C("Prof. Rao called watching the session 'a nail-biting experience' (Telangana Today); PIB records the session.",
      ["nailbiting"], "legend", [TT2, PIB],
      "It was a nail-biting experience for the team from India including me, which witnessed the proceedings of the "
      "meeting"),
    C("The temple was inscribed on the World Heritage list at the 44th session on 25 July 2021; UNESCO tweeted "
      "'Bravo!'.", ["inscribed", "tweet"], "fact", [PIB, TT1],
      "The decision was taken at the 44th session of the World Heritage Committee of UNESCO today."),
    C("UNESCO lists it as 'Kakatiya Rudreshwara (Ramappa) Temple, Telangana'.", ["listname"], "fact", [PIB, TT2],
      "Just inscribed as @UNESCO #WorldHeritage site: Kakatiya Rudreshwara (Ramappa) Temple, Telangana"),
    C("Disputed: the 'brightest star in the galaxy of temples' line is told as Marco Polo's (Incredible India, 'legend "
      "has it'), as Yazdani's (Live History India), and as an unnamed traveller's (PIB).",
      ["polo", "yazdani_star", "traveller"], "disputed", [INC, LHI, PIB],
      "Legend has it that when Marco Polo was touring the Southern region, he called the Ramappa Temple \u2018the "
      "brightest star in the galaxy of temples\u2019"),
]

# ================================================================ BOARD
board = {
    "topic": "Ramappa Temple: the floating bricks and sandbox foundation",
    "category": "temple",
    "remake": True,
    "angle": "A brick that floats, a temple on six metres of sand: the 1984 engineers' study of the Ramappa (Kakatiya "
             "Rudreshwara) temple, the general Recharla Rudra and his 201-line pillar of 1213, the sculptor nobody can "
             "name (even the tourism ministry mixes the two up), the black dolerite dancers and the scholars who "
             "disagree about Jaya's dance book, the sand-box foundation, how the floating bricks were made and why "
             "they float, the 1323 fall of Warangal, the long road to UNESCO in 2021, and the Marco Polo quote that "
             "may not be his",
    "title": "ఈ గుడి ఇటుకలు నీటిలో తేలుతాయా?! | Ramappa Temple Floating Bricks Telugu",
    "title_b": "ఇసుక మీద 800 ఏళ్ల గుడి! | Ramappa Temple Mystery Telugu",
    "search_te": "రామప్ప గుడి తేలే ఇటుకలు రహస్యం",
    "thumbnail_text": "రామప్ప గుడిలో|తేలే ఇటుక?!",
    "thumbnail_visual": "a pale porous ancient brick floating on dark water in a copper vessel, the glowing stepped "
                        "brick tower of a Kakatiya temple looming behind in the dusk; one clear mystery detail: the "
                        "brick riding on the water surface; saturated amber and teal",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "6 మీటర్ల|ఇసుక మీద గుడి?!",
         "visual": "a cut-away of a sandstone temple standing on a deep box of glowing sand under the ground"},
        {"text": "శిల్పి పేరుతో|గుడి ఎందుకు?",
         "visual": "a black stone dancer bracket figure under a temple eave, a sculptor's silhouette in mist behind"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of a pale brown porous ancient brick floating on the surface of dark water in "
                   "a copper vessel, tiny holes all over it, ripples around it, whole inside the frame with empty "
                   "space above and on both sides, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of an old pink-red sandstone Kakatiya temple with a stepped pyramidal tower on a "
                 "star-shaped plinth, green lawns, wide angle, a calm open sky on the right",
        "big": [["RAMAPPA ", "white"], ["BRICKS", "yellow"]],
        "label": "BRICKS నీటిలో తేలతాయా?",
        "tag": "TELANGANA | 1213",
        "chips": [["0.9", "DENSITY (WATER 1.0)"], ["6 M", "OF SAND BELOW"]],
        "glow": [235, 160, 80],
        "photos": [{"search": "File:" + TOWER, "title_has": "Ramappa", "caption": "BRICK TOWER"},
                   {"search": "File:" + NANDI1, "title_has": NANDI1[:12], "caption": "RAMAPPA NANDI"}],
    },
    "description": [
        "రామప్ప గుడి గోపురం ఇటుకలు నిజంగా నీటిలో తేలుతాయా? ఆ గుడి గట్టి రాయి మీద కాకుండా ఆరు మీటర్ల ఇసుక మీద ఎలా "
        "నిలబడింది? నైంటీన్ ఎయిటీస్‌లో వరంగల్ ఇంజనీర్ల స్టడీ నుంచి యునెస్కోకి పంపిన ప్రభుత్వ డాసియర్ దాకా, ప్రతి మాటకీ "
        "ఆధారంతో ఈ వీడియో.",
        "సేనాని రేచర్ల రుద్రుడి శాసనం, ఎవరికీ తెలియని శిల్పి రామప్ప, నల్లరాతి మదనికలు, జాయప నాట్య పుస్తకం మీద "
        "పండితుల గొడవ, ఇసుక పెట్టె పునాది, తేలే ఇటుకల తయారీ, ఓరుగల్లు పతనం, రెండు వేల ఇరవై ఒకటి యునెస్కో గుర్తింపు. "
        "మార్కో పోలో మాట నిజమేనా అనేదీ చూశాం.",
        "Do the bricks of the Ramappa Temple in Telangana really float? This Telugu documentary follows the floating "
        "bricks (density 0.85-0.90 g/cc) and the sand-box foundation of the 13th-century Kakatiya Rudreshwara "
        "(Ramappa) Temple at Palampet, built in 1213 by Recharla Rudra, general of Ganapati Deva: the 201-line "
        "pillar inscription, the sculptor Ramappa whom nobody can identify, the dolerite madanika dancers and the "
        "dispute over Jaya's Nrttaratnavali, the fall of Warangal in 1323, the UNESCO World Heritage inscription of "
        "25 July 2021 and the Marco Polo quote. Strongest sources: ASI, Rudreshwara (Ramappa) Temple Nomination "
        "Dossier; PIB, 25 July 2021; Incredible India (Ministry of Tourism); V. Raghavan (ed.), Nrttaratnavali of "
        "Jaya Senapati; Telangana Today.",
    ],
    "tags": ["Ramappa temple", "Ramappa temple floating bricks telugu", "Ramappa temple mystery", "floating bricks",
             "sandbox technology", "Kakatiya", "Rudreshwara temple", "Palampet", "Warangal", "Telangana temples",
             "UNESCO World Heritage", "Madanika", "temple mystery telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["తేలే ఇటుక", "ఇంజనీర్ల టెస్ట్", "సేనాని గుడి, శిల్పి పేరు", "నల్లరాతి నర్తకులు", "ఇసుక పెట్టె",
                 "తేలే ఇటుకల రహస్యం", "యునెస్కో, జవాబు"],
    "sources": [
        {"title": "ASI / Government of India: Rudreshwara (Ramappa) Temple, Palampet, Nomination Dossier (archive.org)",
         "url": DOS},
        {"title": "PIB (25 July 2021): Rudreswara (Ramappa) Temple inscribed on UNESCO's World Heritage List", "url": PIB},
        {"title": "Incredible India (Ministry of Tourism): Ramappa Temple", "url": INC},
        {"title": "V. Raghavan (ed.), Nrttaratnavali of Jaya Senapati, University of Madras (archive.org)", "url": NRT},
        {"title": "Hyderabad Archaeological Series 3: Inscriptions at Palampet and Uparpalli (1919, archive.org)",
         "url": HAS},
        {"title": "Live History India: Ramappa Temple, Legacy of the Kakatiyas", "url": LHI},
        {"title": "Telangana Today: Floating bricks, sandbox technology bag UNESCO tag for Ramappa temple", "url": TT1},
        {"title": "Telangana Today: The crusaders behind Ramappa temple UNESCO tag", "url": TT2},
        {"title": "Drishti IAS (26 Jul 2021): India's 39th World Heritage Site: Ramappa Temple", "url": DRI},
        {"title": "BBC: Ramappa temple, the Indian shrine that is now a World Heritage site", "url": BBC},
        {"title": "Haig, Historic Landmarks of the Deccan (1907), ch. 4 (Wikisource)", "url": HAIG},
        {"title": "Indian Heritage: Andhra Natyam and Perini", "url": IHO},
    ],
    "comment": "రామప్ప వెళ్లారా? ఆ తేలే ఇటుకను చూశారా? కామెంట్‌లో చెప్పండి.",
    "characters": {},
    "clip_board": "ramappa",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# clip shots must be back in their old beat numbers once the mid-video request is in
assert len(beats) == 136, len(beats)
cta.insert(board, before=CTA_AT)                     # two beats at CTA_AT, CTA_AT + 1
for b in beats:
    b.pop("seed_beat", None)                         # every clip beat now sits at its old number: no seed shift needed
for i in CLIP_BEATS:
    s0 = beats[i]["shots"][0]
    assert s0.get("clip") == CLIPS[str(i)]["clip"] and s0.get("still") == CLIPS[str(i)]["still"], \
        f"clip shot of beat {i} moved"


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("ఆర్కియాలజికల్ సర్వే అడిగింది"), "to": at("కానీ చేతిలోకి"),
     "title": "గుడి కింద ఇసుక పెట్టె! | Ramappa Temple Secret Telugu",
     "comment": "రాయి లేని చోట ఇంత పెద్ద గుడి! మీ ఊళ్లో ఇలాంటి పాత గుడి ఉందా?"},
    {"from": at("అందరికీ ఇది రామప్ప"), "to": at("అయినా ఎనిమిది వందల ఏళ్లుగా, ఈ ఊరు"),
     "title": "రామప్ప అసలు ఎవరు? | Ramappa Temple Name Mystery Telugu",
     "comment": "రామప్ప నిజమైన శిల్పి అని మీరు నమ్ముతారా?"},
    {"from": at("ఒక సేనాని నాట్య"), "to": at("ఎవరి మాట నిజం"),
     "title": "నాట్య పుస్తకంలో బొమ్మలా? | Ramappa Madanika Telugu",
     "comment": "ఆ బొమ్మలు జాయప పుస్తకంలోవేనా? మీరేమంటారు?"},
    {"from": at("గర్భగుడి మీది గోపురం"), "to": at("గాలి నిండిన ఇటుక"),
     "title": "నీటిలో తేలే ఇటుక ఎలా? | Ramappa Floating Bricks Telugu",
     "comment": "నీటిలో తేలే ఇటుకతో ఇల్లు కడితే ఎలా ఉంటుంది?"},
]

out = ROOT / "boards" / "queue" / "ramappa.json"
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
