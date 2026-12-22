"""Builds boards/queue/kailasa.json: Kailasa temple, Ellora Cave 16: a whole temple carved top-down from one rock.

Queued script (owner 2026-11-30): the college GPU makes its clips in the weekly session; the evening Phase 0 releases
it as boards/<date>.json (it keeps "clip_board": "kailasa").
    python3.13 research/build_kailasa_board.py [queue_order]
    python3.13 research/audits/audit_kailasa.py      # proof table (2026-12-17)
    python3.13 research/audits/extend_kailasa.py     # +35 beats to 1,337 words for the Kiran voice (2026-12-18)
A rebuild must run all three in this order: the audit and the extension edit the built board in place.

Facts: Wikipedia, whc.unesco.org, the photo archives (Wikimedia, Met, AIC, Openverse) and OpenStreetMap were
unreachable from the writing session (2026-12-01), and WebFetch was blocked too, so every fact comes from web-search
result snippets (Wikipedia 'Kailasa temple, Ellora' and 'Ellora Caves', UNESCO WHC 243, Britannica, Sahapedia,
SCMP, Artnet, Google Arts & Culture, Getty Research Institute, Christie's, Epigraphia Indica / Indian Antiquary via
jainqq.org, Incredible India; listed in the board). Rules kept:
- Patron: "generally attributed" to the Rashtrakuta king Krishna I; newer scholarship says about two decades of work
  under Dantidurga and Krishna I. The temple has no dedicatory inscription.
- The queen's vow / Kokasa story is told as a legend (earliest extant text: Katha-Kalpataru, a medieval book).
- Rock removed: "about two lakh tonnes, some estimates more" (sources range 200,000-400,000+).
- Dhavalikar's 250 workers / 5.5 years is told as one scholar's estimate.
- The Baroda plate (Saka 734 = 812/813 CE) is linked to Kailasa by scholars (Bhandarkar); translations differ, so the
  architect's astonished question is told as "the plate says, in one translation".
- The Aurangzeb attempt is told as a popular story whose numbers vary (1,000-5,000 men).
- The white-plaster / Kailash-snow idea is told as a theory; three paint layers and Ahilyabai Holkar's last layer
  are from Google Arts & Culture / Wikipedia snippets.
Map coordinates are the well-known town positions (Nominatim blocked). No real photos were picked (archives blocked):
every shot is a detailed AI still; the beat-level `search` stays as the render-time fallback.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 4

# ---------------------------------------------------------------- shared look
TEMPLE = ("the Kailasa temple, Ellora Cave 16, Maharashtra: a colossal 8th-century Dravida-style Shiva temple carved "
          "out of one dark grey-brown basalt hillside, a pyramidal multi-tiered shikhara, a tall plinth lined with "
          "carved elephants and lions, a separate square Nandi pavilion joined by a rock bridge, two tall square "
          "carved pillars (dhvajastambhas), sheer carved cliff walls on three sides of a deep rock courtyard")
CLIFF = ("the uncut basalt hillside of the Charanandri hills at Ellora in the 8th century: a sloping dark rock scarp, "
         "dry golden grass, low thorny scrub and small leafy neem trees, the flat Deccan plateau beyond")
SITE = ("an 8th-century rock-cutting site at Ellora: three deep vertical trenches cut down into a basalt hill around "
        "a huge island of rock, wooden ladders, ropes, baskets of rock chips, iron chisels, rock dust")
COURT = ("an 8th-century Rashtrakuta royal court in the Deccan: carved basalt pillars, silk canopies, brass oil "
         "lamps, a raised throne platform, palm-leaf manuscripts")
GRISH = ("a small ancient stone Shiva shrine at Ghrishneshwar near Ellora: a black stone linga, oil lamps, bel "
         "leaves, flowers, a carved doorway")
GALLERY = ("the carved two-storey pillared galleries cut into the cliff around the Kailasa temple: rows of square "
           "pillars, carved panels of Shiva and Vishnu, deep shadows")
PANEL = ("the great relief panel of Ravana shaking Mount Kailasa at Ellora: many-armed Ravana straining inside a "
         "cave below, Shiva and Parvati seated calmly on the mountain above with attendants, all carved in basalt")
PAINTED = ("the Kailasa temple in the 8th century as it may have looked: every surface coated in white lime plaster "
           "with painted details, glowing like a snowy mountain")
PLATE = ("an ancient Rashtrakuta copper-plate grant: three thick copper sheets strung on a copper ring with a round "
         "seal, lines of old Sanskrit script engraved on them")
TRAVEL = ("Ellora in the 1790s: an artist's camp with a canvas tent, wooden easels, drawing boards and ink, the "
          "carved temple rising in its rock courtyard behind")
MODERN = "the Kailasa temple today: visitors on the courtyard floor, ASI railings, tourists looking up"
KAILASH = ("Mount Kailash in Tibet: a snow-covered pyramid-shaped peak under a deep blue sky, prayer flags far "
           "below, Himalayan ridges around it")

KING = ("an 8th-century Rashtrakuta king of the Deccan in his 40s: tall gold crown, heavy gold earrings and "
        "necklaces, rich silk dhoti and angavastram, Shaiva tripundra (three ash lines) on his forehead")
QUEEN = ("an 8th-century Deccan queen in her 30s: deep red silk saree, gold jewellery, sindoor and kumkum, hair in "
         "a bun with jasmine, a determined calm face")
ARCH = ("an 8th-century master sculptor-architect in his 50s: grey beard, white cloth turban, plain off-white dhoti, "
        "sacred thread, a palm-leaf plan and a measuring cord in his hands")
CARVERS = ("8th-century Deccan stone carvers: lean bare-chested men in knee-length off-white dhotis and cloth "
           "headbands, iron chisels and wooden mallets; women carrying head-baskets of rock chips in cotton sarees")
PRIEST = "an elderly Shaiva priest in a white dhoti, tripundra ash lines, rudraksha beads, a brass lamp in hand"
DEVOTEES = ("Maharashtrian visitors and devotees: men in white shirts, women in nauvari and cotton sarees with "
            "sindoor, children, an elderly couple")
SOLDIERS = ("17th-century Mughal army labourers seen from behind or far away: plain tunics, turbans, iron hammers "
            "and crowbars; no faces in close-up, no leader shown")
ARTIST = "a 1790s British artist seen from behind: long coat, wide hat, sketchbook, with Indian guides in turbans"
NOBODY = "no people visible"

CLEAR = "clear weather, deep blue sky, a few white clouds"
DUST = "dry air, fine rock dust hanging in the sunbeams"
STILLAIR = "still air indoors"
MONSOON = "monsoon clouds, light rain, wet shining rock"
HAZE = "hot afternoon haze"

SUN = "hard Deccan midday sunlight, crisp shadows"
DAWN = "the first golden light of sunrise, long low shadows"
GOLD = "golden-hour light, long shadows, warm glowing rim light"
LAMP = "warm golden oil-lamp light only, deep shadows"
MOON = "cold moonlight with a faint eerie glow, deep blue-black shadows"
DRAMA = "harsh dramatic side light, high contrast"

G_WARM = "warm ochre and dark basalt tones, gentle contrast"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"
G_ARCH = "slightly desaturated period tones, soft film grain"

AVOID = ("free-standing brick or cement building, white-washed modern temple, marble, tiles, tube lights, plastic, "
         "phones, pagoda roof, Egyptian or Greek style, English text")

CUR = dict(P=NOBODY, S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)   # chapter defaults, changed as the story moves


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=AVOID,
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


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Kailasa temple Ellora"):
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


ELL, SAMB, PAI, GHR = [75.1771, 20.0268], [75.3433, 19.8762], [75.3857, 19.4757], [75.1697, 20.0247]
BAR = [73.1812, 22.3072]

# ================================================================ 0 HOOK
CUR.update(S=TEMPLE, W=DUST, L=MOON, G=G_MYST)
B("ఈ గుడికి ఒక్క ఇటుక కూడా లేదు... ఒక్క రాయి కూడా పేర్చలేదు!",
  "Ee gudiki okka ituka kooda ledhu... okka raayi kooda perchaledhu!", 0, [
    S("a huge carved temple rising out of a solid rock hillside, seen from the cliff edge above",
      "the impossible view: a whole temple inside a hole cut into one rock, a faint glow on its top",
      "the dark shikhara glowing faintly, sheer cut cliff walls, chisel marks, no joints in the stone",
      "high-angle drone shot from the cliff edge, 24 mm lens, the temple centred in the rock pit",
      label="ఒకే రాయి?", hero=True, v=(
          "the camera floats over a plain rocky hilltop at night.",
          "it moves past the cliff edge and a deep rock pit opens below, a whole temple standing inside it.",
          "a faint glow pulses on the temple's top as the camera tilts down.",
          "slow drone push forward, then tilt down",
          "the rock and the temple stay solid; only the camera and the glow move",
          "wind, a deep low drone, a single temple bell")),
], search="Kailasa temple Ellora aerial")
B("ఒక కొండ మొత్తాన్ని... పైనుంచి కిందికి తొలిచి చెక్కిన గుడి ఇది.",
  "Oka konda motthaanni... painunchi kindiki tholichi chekkina gudi idhi.", 0, [
    S("a giant basalt hill being cut away from the top down, revealing the top of a temple",
      "the shikhara emerging from inside the rock as the hill is removed", "chisel marks, falling rock chips, "
      "the top tiers of the tower visible in the solid stone", "low side angle, 35 mm lens",
      Sx=SITE, L=DRAMA, v=(
          "a plain sloping basalt hill stands under a dark sky.",
          "layers of rock peel away from the top, and the carved top of a temple tower appears inside.",
          "more of the tower is revealed as rock dust drifts away.",
          "static wide, slight push in",
          "the rock is cut away layer by layer; the revealed carving stays solid",
          "chisel taps, falling gravel, a rising drone")),
])
B("మనుషులు... కేవలం ఉలి, సుత్తితో ఇది చేశారంటే నమ్మగలరా?",
  "Manushulu... kevalam uli, suththitho idhi chesaarante nammagalaraa?", 0, [
    S("an iron chisel and a wooden mallet lying on a ledge of carved basalt", "the only tools",
      "a worn iron chisel, a mallet with a split handle, rock chips, the carved temple far below",
      "extreme close-up, 85 mm lens, shallow depth of field", Sx=SITE, L=GOLD, motion="zoom_out"),
])
B("అసలు ఈ గుడిని ఎవరు చెక్కారు? ఆ కొండ రాయంతా ఎక్కడికి పోయింది?",
  "Asalu ee gudini evaru chekkaaru? Aa konda raayanthaa ekkadiki poyindhi?", 0, [
    S("the Kailasa temple at dusk with a silhouette of a robed figure on the cliff above it",
      "a mystery: who stands above the temple?", "the temple in its rock pit, the cliff rim, a lone silhouette "
      "against a violet sky, mist", "wide shot from the courtyard floor, 20 mm lens, looking up",
      L="dusk, violet sky", label="ఎవరు?", v=(
          "the temple stands at dusk in its rock courtyard.",
          "mist drifts over the cliff rim, and a dark human silhouette appears on top.",
          "the silhouette fades into the mist again.",
          "slow tilt up from the temple to the cliff rim",
          "the stone stays solid; only mist, light and the silhouette change",
          "wind, a low choir, distant birds")),
])
B("ఆ ప్రశ్నలకు అసలు సమాధానం... ఈ వీడియో చివర్లో మీకే తెలుస్తుంది.",
  "Aa prashnalaku asalu samaadhaanam... ee video chivarlo meeke thelusthundhi.", 0, [
    S("the shikhara of the Kailasa temple against a starry sky", "a quiet promise",
      "stars over the carved tiers, the dark cliff walls around", "low angle, 24 mm lens",
      W="clear night", L=MOON, motion="pan_left"),
])
B("ఇది కట్టుకథ కాదు. ఎల్లోరాలో పదహారో గుహ... ప్రపంచంలోనే పెద్ద ఏకశిలా తవ్వకం.",
  "Idhi kattukatha kaadhu. Ellora lo padhahaaro guha... prapanchamlone pedda ekashilaa thavvakam.", 0,
  scene={"type": "document", "fact": {
      "title": "Kailasa temple, Ellora", "source": "Wikipedia, 'Kailasa temple, Ellora' (CC BY-SA 4.0)",
      "headline": "ONE ROCK, ONE TEMPLE",
      "paragraphs": [
          "Cave 16 is the largest single monolithic rock excavation in the world.",
          "Kailasa temple lacks a dedicatory inscription, but there is no doubt that it was commissioned by a "
          "Rashtrakuta ruler."],
      "highlight": ["the largest single monolithic rock excavation in the world"]}},
  visual="document: Wikipedia on Cave 16 as the largest monolithic rock excavation", search="Kailasa temple Ellora")
B("ఈ గుడి ఉన్నది మహారాష్ట్రలో... ఛత్రపతి శంభాజీనగర్ దగ్గర, ఎల్లోరా కొండల్లో.",
  "Ee gudi unnadhi Maharashtra lo... Chhatrapati Shambhajinagar dhaggara, Ellora kondallo.", 0,
  scene={"type": "map", "map": {"pins": [{"lonlat": ELL, "label": "ఎల్లోరా", "at": 1.5},
                                         {"lonlat": SAMB, "label": "శంభాజీనగర్", "at": 3.5}],
                                "routes": [{"from": SAMB, "to": ELL, "at": 4.5, "color": "#38BDF8", "dashed": True}],
                                "focus": [[74.85, 19.65], [75.65, 20.25]]}},
  visual="map: Ellora near Chhatrapati Sambhajinagar, Maharashtra")
B("కానీ అసలు ట్విస్ట్ ఏంటంటే... ఆ శిల్పి కూడా దీన్ని చూసి ఆశ్చర్యపోయాడట!",
  "Kaani asalu twist entante... aa shilpi kooda dheenni choosi aashcharyapoyaadata!", 0, [
    S("an old master sculptor staring up at the finished temple in wonder", "the builder amazed by his own work",
      "his hand on his chest, palm-leaf plan dropping, the carved tower towering above",
      "low angle from behind his shoulder, 35 mm lens", P=ARCH, L=GOLD, G=G_EPIC),
], reveal=True)

# ================================================================ 1 ELLORA AND THE RASHTRAKUTAS
CUR.update(S=CLIFF, W=CLEAR, L=DAWN, G=G_WARM)
B("ముందు ఈ ప్రదేశం గురించి చూద్దాం. ఎల్లోరా... చరణాంద్రి కొండల వరుస.",
  "Mundhu ee pradhesham gurinchi choodhaam. Ellora... Charanaandri kondala varusa.", 1, [
    S("the long basalt cliff of the Charanandri hills at sunrise with cave openings along it",
      "the first light on the cliff", "a row of dark cave mouths, carved facades, green monsoon grass, a stream",
      "aerial wide shot, 24 mm lens", Sx="the Ellora cliff face today, a long curved basalt escarpment",
      motion="pan_right"),
], search="Ellora Caves")
B("ఈ కొండ నల్లటి బసాల్ట్ రాయి. ఇందులో వందల ఏళ్లపాటు గుహలు తొలిచారు.",
  "Ee konda nallati basalt raayi. Indhulo vandhala ellapaatu guhalu tholichaaru.", 1, [
    S("a close view of dark Deccan basalt rock with the first carved steps of a cave",
      "raw rock meeting carved stone", "grainy dark basalt, lichen, chisel lines, a carved doorway edge",
      "close-up, 50 mm lens", L=SUN),
])
B("ఇక్కడ ముప్పై నాలుగు గుహలు ఉన్నాయి... మూడు మతాలవి ఒకేచోట!",
  "Ikkada muppai naalugu guhalu unnaayi... moodu mathaalavi okechota!", 1,
  scene=CHECK("ఎల్లోరా గుహలు", [("12 బౌద్ధ గుహలు", True, 0.8), ("17 హిందూ గుహలు", True, 2.2),
                                 ("5 జైన గుహలు", True, 3.6)]),
  visual="checklist: Ellora's Buddhist, Hindu and Jain caves", search="Ellora Caves")
B("పన్నెండు బౌద్ధ గుహలు, పదిహేడు హిందూ గుహలు, ఐదు జైన గుహలు.",
  "Pannendu bauddha guhalu, padhihedu Hindu guhalu, aidhu Jaina guhalu.", 1, [
    S("monks, priests and Jain ascetics walking past different carved cave fronts along one cliff",
      "three faiths side by side", "a Buddhist chaitya arch, a Shiva cave pillar hall, a Jain shrine, all in "
      "the same dark rock", "wide tracking shot, 35 mm lens",
      P="Buddhist monks in ochre robes, a Shaiva priest in a white dhoti, Jain ascetics in white cloth, far away",
      Sx="the Ellora cliff in the 9th century, cave fronts carved side by side", L=GOLD, motion="pan_left"),
])
B("అందుకే యునెస్కో పంతొమ్మిది వందల ఎనభై మూడులో దీన్ని ప్రపంచ వారసత్వంగా ప్రకటించింది.",
  "Andhuke UNESCO panthommidhi vandhala enabhai moodulo dheenni prapancha vaarasathvamgaa prakatinchindhi.", 1, [
    S("the Ellora cliff and the Kailasa courtyard from a high viewpoint in the monsoon", "a world treasure",
      "green hills, a waterfall over the cliff, the Kailasa shikhara inside its pit", "aerial wide, 20 mm lens",
      Sx=TEMPLE, W=MONSOON, L="soft overcast light", label="UNESCO 1983", motion="zoom_out", v=(
          "monsoon clouds drift over the green Ellora hills.",
          "the camera glides forward and the Kailasa temple appears inside its rock pit.",
          "a thin waterfall pours over the cliff nearby, mist rising.",
          "slow aerial glide forward",
          "real water and cloud physics; the rock and temple stay solid",
          "rain, flowing water, a soft flute")),
], search="Ellora Caves")
B("ఇక్కడ బౌద్ధ, హిందూ, జైన శిల్పులు... ఒకే కొండను పంచుకున్నారు.",
  "Ikkada bauddha, Hindu, Jaina shilpulu... oke kondanu panchukunnaaru.", 1, [
    S("three groups of carvers working on neighbouring caves in the same cliff", "one hill, three faiths",
      "a stupa being shaped, a Shiva pillar hall, a Jain shrine, all side by side in one rock",
      "wide shot, 28 mm lens", P=CARVERS, Sx="the Ellora cliff in the 9th century", L=GOLD, motion="pan_right"),
], search="Ellora Caves")
B("కానీ అన్నిటికంటే ప్రత్యేకం... పదహారో నంబర్ గుహ. కైలాస దేవాలయం.",
  "Kaani annitikante prathyekam... padhahaaro number guha. Kailaasa dhevaalayam.", 1, [
    S("the Kailasa temple seen from the entrance gateway, the courtyard opening ahead", "the first full view",
      "the carved gateway in the foreground, the Nandi pavilion and the great shikhara beyond",
      "eye-level wide shot through the gateway, 24 mm lens", Sx=TEMPLE, L=SUN, label="CAVE 16"),
])
B("ఇది శివుడి గుడి. పేరు కైలాసం... శివుడి నివాసమైన కైలాస పర్వతం.",
  "Idhi Shivudi gudi. Peru Kailaasam... Shivudi nivaasamaina Kailaasa parvatham.", 1, [
    S("Mount Kailash, a snow-covered pyramid-shaped peak", "the sacred mountain the temple is named after",
      "snow ridges, clouds around the summit, prayer flags far below", "telephoto, 200 mm lens",
      Sx=KAILASH, W=CLEAR, L=DAWN, G=G_EPIC, motion="zoom_in",
      avoid="people climbing, tents, roads, English text, modern buildings"),
])
B("దీన్ని చెక్కించింది రాష్ట్రకూట రాజులు. దక్కన్‌ను ఏలిన శక్తివంతమైన వంశం.",
  "Dheenni chekkinchindhi Raashtrakoota raajulu. Deccan nu elina shakthivanthamaina vamsham.", 1, [
    S("a Rashtrakuta king on his throne receiving tribute", "royal power at its height",
      "gold crown, courtiers bowing, war elephants seen through the pillars", "medium-wide shot, 35 mm lens",
      P=KING, Sx=COURT, W=STILLAIR, L=LAMP, G=G_EPIC),
], search="Rashtrakuta dynasty")
B("చాలామంది చరిత్రకారులు... ఇది మొదటి కృష్ణరాజు కాలంలో చెక్కిందని చెబుతారు.",
  "Chaalaamandhi charithrakaarulu... idhi modhati Krishnaraaju kaalamlo chekkindhani chebuthaaru.", 1, [
    S("a Rashtrakuta king studying a palm-leaf temple plan with an architect", "the order to carve",
      "palm-leaf drawings, a small clay model of a temple, oil lamps", "over-the-shoulder shot, 50 mm lens",
      P=KING + "; with " + ARCH, Sx=COURT, W=STILLAIR, L=LAMP, G=G_EPIC, label="KRISHNA I"),
])
B("దాదాపు ఏడు వందల యాభైలు, అరవైల కాలం. అంటే పన్నెండు వందల ఏళ్ల క్రితం.",
  "Dhaadhaapu edu vandhala yaabhailu, aravaila kaalam. Ante pannendu vandhala ella kritham.", 1, [
    S("a timeline-like view: the bare hill in the 8th century under a big sun", "time rewinding",
      "the uncut hill, wild grass, a lone carver looking at it", "wide shot, 28 mm lens",
      P="a lone 8th-century carver in a dhoti, seen from behind", Sx=CLIFF, L=GOLD, G=G_ARCH, motion="zoom_out"),
])
B("కొత్త పరిశోధకులు ఇంకో మాట చెబుతారు... ఇది ఒక్క రాజు పని కాదు.",
  "Kottha parishodhakulu inko maata chebuthaaru... idhi okka raaju pani kaadhu.", 1, [
    S("two generations of kings: an older king handing a sword to a younger one in front of a rock face",
      "a project passed from one reign to the next", "the rock trench behind them, carvers at work",
      "medium shot, 35 mm lens", P="two 8th-century Rashtrakuta kings in gold crowns and silk dhotis",
      Sx=SITE, L=GOLD, G=G_EPIC),
])
B("దంతిదుర్గుడు, కృష్ణరాజు... ఇద్దరి కాలంలో దాదాపు ఇరవై ఏళ్ల పని అని.",
  "Dhanthidhurgudu, Krishnaraaju... iddhari kaalamlo dhaadhaapu iravai ella pani ani.", 1, [
    S("the half-carved temple with seasons changing over it", "two decades of work",
      "the tower half revealed, monsoon green turning to dry gold", "static wide shot, 24 mm lens",
      P=CARVERS, Sx=SITE, W=DUST, L=GOLD, v=(
          "the half-carved temple stands in a green monsoon landscape.",
          "the grass turns dry and gold as more of the tower appears in the rock.",
          "the light shifts to a new season, and the temple is nearly finished.",
          "static wide time-lapse",
          "only the season, light and the revealed rock change",
          "wind, chisel taps sped up, a soft drum")),
])
B("కానీ ప్రజల్లో మాత్రం... ఈ గుడి వెనక ఒక రాణి కథ ఉంది.",
  "Kaani prajallo maathram... ee gudi venaka oka raani katha undhi.", 1, [
    S("a queen in a red silk saree standing alone on a palace terrace at night", "the legend begins",
      "a brass lamp in her hands, the dark hills beyond", "medium shot from behind, 50 mm lens",
      P=QUEEN, Sx="an 8th-century Deccan palace terrace", W=STILLAIR, L=MOON, G=G_MYST),
])

# ================================================================ 2 THE QUEEN'S VOW
CUR.update(P=QUEEN, S=GRISH, W=STILLAIR, L=LAMP, G=G_EPIC)
B("కథ ప్రకారం... ఒక రాజుకు ఎవరూ తగ్గించలేని పెద్ద జబ్బు చేసింది.",
  "Katha prakaaram... oka raajuku evaroo thaggincheleni pedda jabbu chesindhi.", 2, [
    S("a king lying ill on a carved bed, a vaidya checking his pulse", "the king fighting a fever",
      "herbs in brass bowls, a wet cloth on his forehead, worried attendants", "medium shot, 35 mm lens",
      P=KING + ", pale and weak; with an old vaidya in a white dhoti", Sx="an 8th-century royal bedchamber",
      L=LAMP, label="కథ"),
], search="Grishneshwar temple")
B("రాణి... ఎల్లోరా దగ్గర ఉన్న ఘృష్ణేశ్వర శివుడిని వేడుకుంది.",
  "Raani... Ellora dhaggara unna Ghrushneshwara Shivudini vedukundhi.", 2, [
    S("a queen kneeling before a black stone Shiva linga with folded hands", "a desperate prayer",
      "oil lamps, bel leaves, flowers, tears on her cheeks", "medium close-up, 50 mm lens", v=(
          "the queen kneels with folded hands before the linga.",
          "she pours water over it from a small brass pot.",
          "the lamp flames flicker and lean toward her.",
          "slow push in",
          "real water flow and flame physics; her face stays the same",
          "a temple bell, chanting, flowing water")),
], search="Grishneshwar temple")
B("ఘృష్ణేశ్వరం ఈ రోజుకీ ఉంది. పన్నెండు జ్యోతిర్లింగాల్లో ఇది ఒకటి.",
  "Ghrushneshwaram ee rojukee undhi. Pannendu jyothirlingaallo idhi okati.", 2,
  scene={"type": "map", "map": {"pins": [{"lonlat": GHR, "label": "ఘృష్ణేశ్వరం", "at": 1.0},
                                         {"lonlat": ELL, "label": "కైలాసం", "at": 2.5}],
                                "focus": [[75.10, 19.98], [75.25, 20.07]]}},
  visual="map: Ghrishneshwar temple next to the Ellora caves", search="Grishneshwar temple")
B("రాణి మొక్కుకుంది: రాజు బతికితే... శివుడికి ఒక గొప్ప గుడి కట్టిస్తా.",
  "Raani mokkukundhi: raaju bathikithe... Shivudiki oka goppa gudi kattisthaa.", 2, [
    S("the queen raising a lamp toward the linga as she makes her vow", "the vow spoken",
      "the flame rising tall, ash and flowers on the linga", "low angle, 35 mm lens", L=LAMP),
])
B("ఇంకా... ఆ గుడి శిఖరం కళ్లతో చూసేవరకు ఉపవాసం ఉంటానని ప్రతిజ్ఞ చేసింది.",
  "Inkaa... aa gudi shikharam kallatho choosevaraku upavaasam untaanani prathignya chesindhi.", 2, [
    S("the queen sitting before an untouched plate of food, eyes closed", "the fast begins",
      "a silver plate of rice and fruit untouched, a lamp, a window to the dark hills",
      "medium shot, 50 mm lens", Sx="an 8th-century Deccan palace chamber", L=LAMP, G=G_MYST),
])
B("శివుడి దయతో రాజు నెమ్మదిగా కోలుకున్నాడు. కానీ ఇప్పుడు అసలు పెద్ద సమస్య మొదలైంది.",
  "Shivudi dhayatho raaju nemmadhigaa kolukunnaadu. Kaani ippudu asalu pedda samasya modhalaindhi.", 2, [
    S("the recovered king standing at a palace window at sunrise", "relief, then worry",
      "morning light, the queen thin and tired beside him", "medium-wide shot, 35 mm lens",
      P=KING + "; with " + QUEEN, Sx="an 8th-century Deccan palace", L=DAWN),
])
B("గుడి కట్టడానికి ఏళ్లు పడుతుంది. అప్పటిదాకా రాణి ఉపవాసం ఎలా?",
  "Gudi kattadaaniki ellu paduthundhi. Appatidhaakaa raani upavaasam elaa?", 2, [
    S("royal architects shaking their heads before the king", "no one can do it in time",
      "palm-leaf plans spread on the floor, worried faces", "wide shot, 28 mm lens",
      P="8th-century court architects in white turbans and dhotis, bowing", Sx=COURT, L=LAMP),
])
B("అప్పుడు గోదావరి ఒడ్డున ఉన్న పైఠాన్ నుంచి... కోకస అనే గొప్ప శిల్పి వచ్చాడట.",
  "Appudu Godhaavari odduna unna Paithan nunchi... Kokasa ane goppa shilpi vacchaadata.", 2, [
    S("a master sculptor walking into the royal court carrying a bundle of chisels", "the hero arrives",
      "dusty feet, a cloth bundle of iron tools on his shoulder, courtiers turning to look",
      "low angle tracking shot, 35 mm lens", P=ARCH, Sx=COURT, L=GOLD, label="కోకస", v=(
          "the court doors open and a grey-bearded sculptor steps in.",
          "he walks forward with a bundle of chisels on his shoulder; courtiers turn.",
          "he stops and bows before the throne.",
          "tracking shot backward in front of him",
          "real walking and cloth motion; faces stay the same",
          "footsteps on stone, murmurs, a drum beat")),
], search="Paithan")
B("ఆయన రాజుకు ఒక మాట ఇచ్చాడు... రాణి ఎక్కువ రోజులు ఆకలితో ఉండదు.",
  "Aayana raajuku oka maata icchaadu... raani ekkuva rojulu aakalitho undadhu.", 2, [
    S("the sculptor bowing with folded hands as he gives his promise to the king", "the sculptor promising the king a quick end to the fast",
      "the king leaning forward on his throne, the queen watching from behind a curtain",
      "medium shot, 50 mm lens", P=ARCH + "; with " + KING, Sx=COURT, L=LAMP),
])
B("ఆయన ఒక తెలివైన మాట చెప్పాడు: కిందనుంచి కాదు... పైనుంచి చెక్కుదాం!",
  "Aayana oka thelivaina maata cheppaadu: kindhanunchi kaadhu... painunchi chekkudhaam!", 2, [
    S("the sculptor pointing to the top of a rock hill while the king watches", "the top-down idea explained to the king",
      "his hand pointing up, the hill glowing at sunrise, the queen watching from a palanquin",
      "wide shot, 28 mm lens", P=ARCH + "; with " + KING, Sx=CLIFF, L=DAWN, G=G_EPIC),
], reveal=True)
B("అలా చేస్తే ముందు శిఖరమే బయటకు వస్తుంది. రాణి త్వరగా చూడొచ్చు.",
  "Alaa chesthe mundhu shikharame bayataku vasthundhi. Raani thvaragaa choodochu.", 2, [
    S("the carved top of a temple tower emerging first from the hilltop", "the shikhara appears first",
      "the finial and top tier carved, the rest still solid rock below", "medium-wide shot, 35 mm lens",
      Sx=SITE, L=DAWN, v=(
          "the plain hilltop is covered in chisel marks.",
          "rock is cleared away and a carved finial and the top tier of a tower appear.",
          "sunlight hits the newly carved top.",
          "slow crane down",
          "only rock is removed; the carving stays solid",
          "chisel taps, a temple bell")),
])
B("రాణి ఆ శిఖరాన్ని చూసింది... ఉపవాసం విరమించింది. ఇదే ఆ కథ.",
  "Raani aa shikharaanni choosindhi... upavaasam viraminchindhi. Idhe aa katha.", 2, [
    S("the queen with tears of joy looking at the carved shikhara on the hill", "the vow fulfilled",
      "folded hands, a lamp, the carved top glowing at dawn", "medium close-up from the side, 85 mm lens",
      Sx=CLIFF, L=DAWN),
])
B("అందుకే ఈ గుడిని కొన్ని పాత పుస్తకాల్లో... మాణికేశ్వరం అని కూడా పిలిచారు.",
  "Andhuke ee gudini konni paatha pusthakaallo... Maanikeshwaram ani kooda pilichaaru.", 2, [
    S("an old palm-leaf manuscript open on a wooden stand with a lamp", "an old name in old books",
      "handwritten script, a peacock feather, a brass lamp", "close-up, 50 mm lens", P=NOBODY,
      Sx="a medieval Deccan scholar's room", avoid=AVOID + ", readable text"),
])
B("రాణి పేరు మాణికావతి అని ఆ కథనాలు చెబుతాయి.",
  "Raani peru Maanikaavathi ani aa kathanaalu chebuthaayi.", 2, [
    S("a soft portrait of the legendary queen in profile, lamp light on her face", "a name remembered",
      "gold earrings, jasmine in her hair, a calm smile", "close-up, 85 mm lens", L=LAMP, motion="zoom_out"),
])
B("కానీ గుర్తుంచుకోండి... ఇది జానపద కథ. శాసనాల్లో ఈ రాణి పేరు లేదు.",
  "Kaani gurthunchukondi... idhi jaanapadha katha. Shaasanaallo ee raani peru ledhu.", 2,
  scene=CHECK("రాణి కథ: నిజమా?", [("పాత గ్రంథాల్లో కథ", True, 1.0), ("శాసనంలో రాణి పేరు", False, 3.0),
                                    ("గుడిపై దాన శాసనం", False, 4.5)]),
  visual="checklist: what is legend and what is record")

# ================================================================ 3 TOP DOWN
CUR.update(P=CARVERS, S=SITE, W=DUST, L=SUN, G=G_WARM)
B("కథ పక్కన పెడదాం. అసలు ఇంత పెద్ద గుడిని ఎలా చెక్కారు?",
  "Katha pakkana pedadhaam. Asalu intha pedda gudini elaa chekkaaru?", 3, [
    S("the full temple seen from the cliff top, tiny people in the courtyard for scale", "the scale question",
      "the deep pit, the temple, the cliff galleries, people like ants", "high-angle wide shot, 20 mm lens",
      P=DEVOTEES + ", very small", Sx=TEMPLE, W=CLEAR, label="ఎలా?", motion="zoom_out"),
])
B("ముందు కొండ పైభాగంలో... మూడు పెద్ద కందకాలు తవ్వారు.",
  "Mundhu konda paibhaagamlo... moodu pedda kandhakaalu thavvaaru.", 3, [
    S("carvers cutting the first long trench into the top of a basalt hill", "the first cut",
      "a straight line marked with red ochre, rows of men with chisels, dust", "high-angle shot, 28 mm lens",
      Sx=CLIFF, v=(
          "a red ochre line runs across the hilltop.",
          "rows of carvers strike along it; a straight trench begins to sink into the rock.",
          "dust rises in the sunbeams as baskets of chips are carried away.",
          "slow aerial pull back",
          "realistic chisel strikes and dust; the hill stays solid except the trench",
          "hundreds of chisel taps, workers' calls")),
], search="Kailasa temple Ellora trench")
B("ఆ మూడు కందకాలు ఒకదానికొకటి లంబంగా... నిలువుగా కిందికి వెళ్లాయి.",
  "Aa moodu kandhakaalu okadhaanikokati lambamgaa... niluvugaa kindhiki vellaayi.", 3, [
    S("a cut-away diagram-like view of a hill with three deep trenches forming a U around a rock block",
      "the plan revealed", "three vertical trench walls, the block in the middle, ropes and ladders",
      "isometric high angle, 35 mm lens", P="tiny carvers on ladders", G=G_ARCH, label="3 కందకాలు"),
])
B("మధ్యలో ఒక పెద్ద రాతి దీవి మిగిలింది. అదే తర్వాత గుడి అయింది.",
  "Madhyalo oka pedda raathi dheevi migilindhi. Adhe tharvaatha gudi ayindhi.", 3, [
    S("a gigantic island of solid rock standing alone inside the three trenches", "the block that will become a temple",
      "rough rock walls, ladders against it, a master marking lines on its face", "low angle wide, 24 mm lens",
      v=(
          "a huge plain rock block stands inside deep trenches.",
          "the outline of a temple glows faintly on its surface like a drawing.",
          "the glow fades, leaving chalk lines on the rock.",
          "slow orbit around the block",
          "the rock stays solid; only the faint drawn outline appears and fades",
          "wind in the trench, a low hum")),
], reveal=True)
B("ఆ రాతి దీవిని... పైనుంచి కిందికి, లోపలా బయటా చెక్కుకుంటూ వచ్చారు.",
  "Aa raathi dheevini... painunchi kindhiki, lopalaa bayataa chekkukuntu vacchaaru.", 3, [
    S("carvers on ropes shaping the upper tiers of the tower from the top", "carving downward",
      "men hanging on ropes, chisels in hand, rock chips falling", "medium-wide shot, 35 mm lens", L=GOLD),
])
B("ఒక ప్రభుత్వ కథనం ప్రకారం... ఉలి, సుత్తి తప్ప వేరే పనిముట్లు లేవు.",
  "Oka prabhuthva kathanam prakaaram... uli, suththi thappa vere panimutlu levu.", 3,
  scene=CHECK("పనిముట్లు", [("ఉలి", True, 0.8), ("సుత్తి", True, 1.8), ("సారం (scaffold)", False, 3.0),
                             ("తప్పు సరిచేసే అవకాశం", False, 4.5)]),
  visual="checklist: the tools they had and did not have")
B("సారం కట్టలేదు. పైనుంచి కిందికి వస్తే... దాని అవసరమే లేదు.",
  "Saaram kattaledhu. Painunchi kindhiki vasthe... dhaani avasarame ledhu.", 3, [
    S("carvers standing on the uncut rock below as they carve the tier above their heads",
      "the rock itself is the platform", "no scaffolding, each level stands on the next uncut level",
      "side view, 35 mm lens"),
])
B("ప్రతి అంతస్తు చెక్కిన తర్వాత... కింద ఉన్న రాయే వాళ్లకు నేలయింది.",
  "Prathi anthasthu chekkina tharvaatha... kindha unna raaye vaallaku nelayindhi.", 3, [
    S("carvers stepping down onto a fresh lower rock ledge after finishing a tier", "the rock is the floor",
      "the finished tier above, a new rough ledge under their feet, ropes", "side view, 35 mm lens", L=GOLD),
])
B("ఇంకో భయంకరమైన నిజం... ఒక్క దెబ్బ తప్పితే, సరిచేయడం అసాధ్యం.",
  "Inko bhayankaramaina nijam... okka dhebba thappithe, saricheyadam asaadhyam.", 3, [
    S("a chisel striking a delicate carved figure, a crack line in the stone", "the fear of one mistake",
      "a carver's hand, a mallet in mid-swing, a hairline crack", "extreme close-up, 100 mm macro",
      P="a carver's hands only, no face", L=DRAMA, G=G_MYST, label="ఒక్క తప్పు", v=(
          "a chisel rests on a half-carved stone face.",
          "the mallet strikes; a chip flies off.",
          "a thin crack line starts to spread, then stops.",
          "static macro",
          "realistic chip and dust; the crack is thin",
          "a sharp tap, a gasp, silence")),
])
B("రాయిని తీసేయడమే తప్ప... తిరిగి అతికించడం కుదరదు. అదే ఏకశిలా కళ.",
  "Raayini theeseyadame thappa... thirigi athikinchadam kudharadhu. Adhe ekashilaa kala.", 3, [
    S("a master carver checking a finished pillar with a plumb line", "perfection without a second chance",
      "a string plumb line, perfect straight edges, fine carving", "medium shot, 50 mm lens", P=ARCH, L=GOLD),
])
B("ఎంత రాయి తీశారు? దాదాపు రెండు లక్షల టన్నులు అని అంచనా.",
  "Entha raayi theesaaru? Dhaadhaapu rendu lakshala tannulu ani anchanaa.", 3, [
    S("an endless line of workers carrying baskets of rock out of the pit", "the mountain carried away",
      "head-baskets full of rock chips, a long human chain up a ramp, dust", "aerial wide shot, 24 mm lens",
      label="2 లక్షల టన్నులు", hero=True, v=(
          "a long chain of workers carries baskets up a ramp out of the rock pit.",
          "the camera rises, showing the chain stretching far across the hill.",
          "heaps of rock chips grow beside the path as the dust drifts.",
          "slow aerial rise",
          "realistic walking and dust; the rock and temple stay solid",
          "footsteps, chisels far away, a work song")),
], reveal=True, search="Kailasa temple Ellora")
B("కొన్ని అంచనాలు ఇంకా ఎక్కువ చెబుతాయి. కచ్చితమైన లెక్క ఎవరికీ తెలియదు.",
  "Konni anchanaalu inkaa ekkuva chebuthaayi. Kacchithamaina lekka evarikee theliyadhu.", 3, [
    S("a huge pile of broken basalt chips next to a carved cliff", "a number no one knows exactly",
      "heaps of rock, a broken basket, the sun behind clouds", "wide shot, 28 mm lens", P=NOBODY, L=HAZE),
])
B("గుడి ఉన్న ప్రాంగణం... ఎనభై రెండు మీటర్ల పొడవు, నలభై ఆరు మీటర్ల వెడల్పు.",
  "Gudi unna praanganam... enabhai rendu meetarla podavu, nalabhai aaru meetarla vedalpu.", 3, [
    S("a top-down view of the rock courtyard with the temple inside", "the measured space",
      "the rectangle of the pit, the temple's star-shaped plan, the Nandi pavilion",
      "straight top-down drone shot, 24 mm lens", P=NOBODY, Sx=TEMPLE, W=CLEAR, label="82m x 46m",
      motion="zoom_out", v=(
          "the camera looks straight down at the rock courtyard.",
          "it rises slowly, showing the whole rectangle cut into the hill.",
          "the shadow of the temple moves across the courtyard floor.",
          "slow vertical rise",
          "only the camera and shadows move",
          "wind, a hawk's cry")),
])
B("దాదాపు సగం ఫుట్‌బాల్ మైదానం అంత స్థలం... మొత్తం ఒకే రాయి లోంచి తొలిచారు!",
  "Dhaadhaapu sagam football maidhaanam antha sthalam... mottham oke raayi lonchi tholichaaru!", 3, [
    S("the vast rock courtyard seen from a corner, tiny visitors walking across it", "the size felt",
      "the flat cut floor, the cliff walls on three sides, the temple in the centre", "wide shot, 16 mm lens",
      P=DEVOTEES + ", very small", Sx=TEMPLE, W=CLEAR, motion="pan_left"),
])
B("గుడి ఎత్తు దాదాపు ముప్పై మీటర్లు. అంటే పది అంతస్తుల భవనం అంత!",
  "Gudi etthu dhaadhaapu muppai meetarlu. Ante padhi anthasthula bhavanam antha!", 3, [
    S("the shikhara towering over a tiny visitor at its base", "the height felt",
      "a single person at the foot of the tower, the carved tiers rising into the sky",
      "extreme low angle, 16 mm lens", P="one visitor in a white shirt, tiny, seen from behind", Sx=TEMPLE,
      W=CLEAR, label="30 మీటర్లు", motion="pan_right"),
])
B("ఇన్ని పనులు ఎంత కాలంలో చేశారు? ఒక పండితుడి లెక్క చూద్దాం.",
  "Inni panulu entha kaalamlo chesaaru? Oka pandithudi lekka choodhaam.", 3, [
    S("a scholar's desk with notebooks, a measuring tape and a photo of the temple", "doing the maths",
      "pencils, a slide rule, sketches of the temple plan", "top-down close-up, 50 mm lens", P=NOBODY,
      Sx="a 20th-century Indian archaeologist's study", L="warm desk lamp", G=G_ARCH,
      avoid=AVOID + ", readable text, numbers, any face"),
])
B("చరిత్రకారుడు ఎం కే ధవళీకర్ అంచనా... రెండు వందల యాభై మంది పనివాళ్లు.",
  "Charithrakaarudu M K Dhavaleekar anchanaa... rendu vandhala yaabhai mandhi panivaallu.", 3,
  scene=CHECK("ధవళీకర్ అంచనా", [("250 మంది పనివాళ్లు", True, 1.0), ("రోజుకు 4 ఘనపుటడుగులు", True, 2.6),
                                ("5.5 ఏళ్లలో పూర్తి", True, 4.4)]),
  visual="checklist: Dhavalikar's labour estimate")
B("ఒక్కొక్కరు రోజుకు నాలుగు ఘనపుటడుగుల రాయి తొలిస్తే... ఐదున్నర ఏళ్లు చాలు!",
  "Okkokkaru rojuku naalugu ghanaputadugula raayi tholisthe... aidhunnara ellu chaalu!", 3, [
    S("a carver chipping a cube-shaped block of rock beside a measuring rod", "one man's daily share",
      "a marked cube of rock, a bamboo measuring rod, sweat on his back", "medium close-up, 50 mm lens",
      L=GOLD, v=(
          "a carver faces a block of rock marked with a cube outline.",
          "he chips steadily; the marked cube shrinks.",
          "the sun moves and the cube is nearly gone.",
          "static medium shot, time-lapse",
          "realistic chipping; only the marked cube is removed",
          "steady chisel rhythm, sped up")),
], reveal=True)
B("కానీ అది కేవలం తవ్వకం లెక్క. ఆ శిల్పాలన్నీ చెక్కడానికి... ఇంకెంత కాలం?",
  "Kaani adhi kevalam thavvakam lekka. Aa shilpaalanni chekkadaaniki... inkentha kaalam?", 3, [
    S("rows of carvers finishing tiny details on a wall of sculptures by lamplight", "the hidden years",
      "fine chisels, lamps on ledges, half-finished faces of gods", "medium-wide shot, 35 mm lens",
      Sx=GALLERY, W=STILLAIR, L=LAMP, G=G_MYST),
])

# ================================================================ 4 KAILASA IN STONE
CUR.update(P=NOBODY, S=TEMPLE, W=CLEAR, L=GOLD, G=G_WARM)
B("ఇప్పుడు ఆ రాయి లోపల ఏం దాగుందో... ఒక్కొక్కటిగా చూద్దాం.",
  "Ippudu aa raayi lopala em dhaagundho... okkokkatigaa choodhaam.", 4, [
    S("walking through the rock-cut entrance gateway into the Kailasa courtyard", "stepping inside",
      "the carved gateway walls, the Nandi pavilion ahead, light pouring in", "first-person walking shot, 24 mm",
      label="లోపల", v=(
          "the camera stands in the shadow of the rock-cut gateway.",
          "it moves forward through the gate into the bright courtyard.",
          "the Nandi pavilion and the great tower come into full view.",
          "smooth forward walk",
          "only the camera moves; stone stays solid",
          "footsteps, echo, a temple bell")),
], search="Kailasa temple Ellora entrance")
B("గుడి కింద ఎత్తైన వేదిక. దాని చుట్టూ ఏనుగులు, సింహాలు చెక్కారు.",
  "Gudi kindha etthaina vedhika. Dhaani chuttoo enugulu, simhaalu chekkaaru.", 4, [
    S("the tall plinth of the temple lined with carved elephants and lions", "a temple carried by beasts",
      "rows of stone elephant heads and trunks, lions between them, weathered basalt",
      "low-angle tracking shot along the plinth, 35 mm lens", motion="pan_left", v=(
          "the camera faces a row of carved stone elephants under the plinth.",
          "it tracks sideways past elephant after elephant, lions between them.",
          "sunlight slides across the trunks and tusks.",
          "slow lateral dolly",
          "only the camera and light move",
          "soft wind, a distant trumpet-like horn")),
], search="Kailasa temple Ellora elephants")
B("అది చూస్తే... ఏనుగులే ఆ గుడిని భుజాల మీద మోస్తున్నట్టు ఉంటుంది.",
  "Adhi choosthe... enugule aa gudini bhujaala meedha mosthunnattu untundhi.", 4, [
    S("the temple seen as if resting on the backs of a herd of stone elephants", "an illusion of strength",
      "elephant heads emerging from the base, the tower rising above", "low angle, 24 mm lens", L=DAWN,
      G=G_EPIC),
])
B("ఈ గోడలపై జీవ పరిమాణంలో... నిజమైన సైజులో ఏనుగుల శిల్పాలు ఉన్నాయి.",
  "Ee godalapai jeeva parimaanamlo... nijamaina sizelo enugula shilpaalu unnaayi.", 4,
  scene={"type": "document", "fact": {
      "title": "Ellora Caves", "source": "Encyclopaedia Britannica, 'Ellora Caves'",
      "headline": "LIFE-SIZE ELEPHANTS",
      "paragraphs": ["Along the walls of the temple, at the second-story level, are life-size sculptures of "
                     "elephants and other animals."],
      "highlight": ["life-size sculptures of elephants"]}},
  visual="document: Britannica on the life-size elephants", search="Kailasa temple Ellora elephant")
B("గుడికి ఎదురుగా నంది మండపం. గుడికీ దానికీ మధ్య ఒక రాతి వంతెన కూడా చెక్కారు.",
  "Gudiki edhurugaa Nandi mandapam. Gudikee dhaanikee madhya oka raathi vanthena kooda chekkaaru.", 4, [
    S("the square Nandi pavilion facing the temple, joined by a rock bridge", "Shiva's bull waits",
      "a carved stone Nandi inside the pavilion, the bridge to the main hall", "three-quarter view, 35 mm lens",
      L=SUN),
], search="Kailasa temple Nandi mandapa")
B("రెండు వైపులా రెండు పొడవైన రాతి స్తంభాలు... ధ్వజస్తంభాలు.",
  "Rendu vaipulaa rendu podavaina raathi sthambhaalu... dhvajasthambhaalu.", 4, [
    S("two tall square carved stone pillars standing in the courtyard", "the twin pillars",
      "the pillars carved with bands of patterns, a stone elephant at their feet", "low angle, 28 mm lens",
      label="ధ్వజస్తంభం", motion="pan_right", v=(
          "the camera looks up at the base of a tall carved pillar.",
          "it tilts up along the carved bands toward the sky.",
          "a bird flies past the top of the pillar.",
          "slow tilt up",
          "only the camera and the bird move",
          "wind, a bird's wings")),
])
B("పక్కనే గంగ, యమున, సరస్వతి... మూడు నదీ దేవతల గుడి.",
  "Pakkane Ganga, Yamuna, Saraswathi... moodu nadhee dhevathala gudi.", 4, [
    S("three graceful river goddesses carved in a rock niche", "the three sacred rivers",
      "Ganga on a makara, Yamuna on a tortoise, Saraswati in the middle, soft curves in stone",
      "medium shot, 50 mm lens", Sx=GALLERY, L="soft reflected light", motion="pan_left"),
], search="Kailasa temple river goddesses")
B("కొండ గోడల్లో రెండు అంతస్తుల స్తంభాల గ్యాలరీలు కూడా చెక్కారు.",
  "Konda godallo rendu anthasthula sthambhaala galleryllu kooda chekkaaru.", 4, [
    S("the two-storey pillared galleries cut into the cliff around the temple", "halls inside the rock",
      "rows of square pillars, carved deity panels, deep shadows", "wide shot, 24 mm lens", Sx=GALLERY,
      L=SUN, motion="zoom_out"),
])
B("అందులో ఒకటి లంకేశ్వర హాలు. పదహారు స్తంభాలతో, పై అంతస్తులో ఉంటుంది.",
  "Andhulo okati Lankeshwara haalu. Padhahaaru sthambhaalatho, pai anthasthulo untundhi.", 4, [
    S("the dim Lankeshvara hall with sixteen massive carved pillars", "a hidden upper hall",
      "rows of pillars, a shaft of light, carved panels of Shiva", "wide interior shot, 20 mm lens",
      Sx=GALLERY, W=STILLAIR, L="a single shaft of daylight in darkness", G=G_MYST, v=(
          "the camera stands at the dark entrance of a pillared hall.",
          "it glides between the rows of massive pillars.",
          "a shaft of light falls across a carved Shiva panel at the far end.",
          "slow forward glide",
          "only the camera and dust in the light move",
          "echoing footsteps, a low chant")),
])
B("కానీ ఇక్కడ అన్నిటికంటే పెద్ద కథ చెప్పే శిల్పం ఒకటుంది.",
  "Kaani ikkada annitikante pedda katha cheppe shilpam okatundhi.", 4, [
    S("a carved panel in deep shadow, only the edge lit", "a promise of the great story",
      "carved arms and crowns emerging from darkness", "close-up, 50 mm lens", Sx=PANEL, W=STILLAIR, L=DRAMA,
      G=G_MYST),
])
B("రావణుడు... కైలాస పర్వతాన్నే ఎత్తి కుదిపేస్తున్న దృశ్యం!",
  "Raavanudu... Kailaasa parvathaanne etthi kudhipesthunna dhrushyam!", 4, [
    S("the Ravana shaking Mount Kailasa relief, Ravana's many arms pushing up the mountain",
      "the mountain trembling", "many arms and heads straining, cracks in the mountain, attendants falling",
      "low angle, 28 mm lens", Sx=PANEL, W=STILLAIR, L=DRAMA, G=G_EPIC, label="రావణుడు", hero=True, v=(
          "the carved relief of Ravana under the mountain is lit from below.",
          "dust falls from the mountain as if it trembles; Ravana's arms seem to strain.",
          "the light shifts up to Shiva and Parvati sitting calmly above.",
          "slow tilt up from Ravana to Shiva",
          "the stone stays solid; only dust and light move",
          "a deep rumble, then a calm temple bell")),
], reveal=True, search="Ravana shaking Mount Kailasa Ellora")
B("పైన శివపార్వతులు ప్రశాంతంగా కూర్చున్నారు. శివుడు కాలి వేలితో నొక్కితే చాలు.",
  "Paina Shivapaarvathulu prashaanthamgaa koorchunnaaru. Shivudu kaali velitho nokkithe chaalu.", 4, [
    S("Shiva seated calmly on the mountain pressing it down with his toe, Parvati beside him",
      "calm power over pride", "the carved toe pressing the rock, Parvati holding his arm, attendants",
      "medium close-up, 50 mm lens", Sx=PANEL, W=STILLAIR, L=GOLD),
])
B("గర్వంతో వచ్చిన రావణుడు... ఆ పర్వతం కిందే ఇరుక్కుపోయాడని పురాణం చెబుతుంది.",
  "Garvamtho vacchina Raavanudu... aa parvatham kindhe irukkupoyaadani puraanam chebuthundhi.", 4, [
    S("the carved Ravana trapped under the mountain, his many faces in pain", "pride crushed",
      "crowned heads, many arms pinned, cracks in the rock", "close-up, 50 mm lens", Sx=PANEL, W=STILLAIR,
      L=DRAMA, G=G_MYST),
], search="Ravana shaking Mount Kailasa Ellora")
B("ఈ శిల్పం... ప్రధాన గుడి తర్వాత చెక్కినట్టు ఉందని పరిశోధకులు అంటారు.",
  "Ee shilpam... pradhaana gudi tharvaatha chekkinattu undhani parishodhakulu antaaru.", 4, [
    S("carvers finishing the Ravana panel after the main temple is complete", "a later masterpiece",
      "the finished tower behind, scaffold-free rock ledges, chisels", "wide shot, 35 mm lens", P=CARVERS,
      Sx=PANEL, W=STILLAIR, L=LAMP),
])
B("ఇంకో ఆశ్చర్యం... ఈ గుడి ఒకప్పుడు ఇలా నల్లగా కనిపించేది కాదేమో.",
  "Inko aashcharyam... ee gudi okappudu ilaa nallagaa kanipinchedhi kaadhemo.", 4, [
    S("the dark grey Kailasa temple today, weathered and black", "the temple as we see it",
      "dark stains, weathered carvings", "wide shot, 28 mm lens", W=MONSOON, L="soft overcast light",
      motion="zoom_in"),
])
B("ఒక సిద్ధాంతం ప్రకారం... మొత్తం తెల్లటి సున్నం పూత ఉండేది. మంచు కైలాసంలా!",
  "Oka siddhaantham prakaaram... mottham thellati sunnam pootha undedhi. Manchu Kailaasamlaa!", 4, [
    S("the Kailasa temple coated in white lime plaster glowing like a snowy peak", "a white mountain of stone",
      "brilliant white surfaces, painted red and gold details, the dark cliff around", "wide shot, 24 mm lens",
      Sx=PAINTED, L=DAWN, G=G_EPIC, label="తెల్ల కైలాసం?", hero=True, v=(
          "the dark weathered temple stands in morning light.",
          "a wave of white plaster spreads over it from top to bottom, like snow falling on a peak.",
          "the white temple glows in the sunrise like Mount Kailash.",
          "slow push in",
          "the shape never changes; only the surface colour changes",
          "a soft wind, a rising choir")),
], reveal=True)
B("పండితుల మాట ప్రకారం... దీనికి రంగ్ మహల్, అంటే రంగుల మహల్ అనే పేరు కూడా ఉంది.",
  "Pandithula maata prakaaram... dheeniki Rang Mahal, ante rangula mahal ane peru kooda undhi.", 4, [
    S("the temple's carved hall imagined in full colour, red, gold and white", "the painted palace",
      "painted pillars, coloured gods, lamps glowing", "wide interior shot, 24 mm lens", Sx=PAINTED,
      W=STILLAIR, L=LAMP, G=G_EPIC, label="రంగ్ మహల్"),
])
B("గోడల మీద రంగుల చిత్రాలు ఉండేవి. ఈ రోజుకీ కొన్ని ముక్కలు మిగిలాయి.",
  "Godala meedha rangula chithraalu undevi. Ee rojukee konni mukkalu migilaayi.", 4, [
    S("faded fragments of ancient painting on a temple ceiling", "colour survives",
      "flying celestial figures, faded red and ochre, peeling plaster", "close-up looking up, 35 mm lens",
      Sx="a carved ceiling of the Kailasa temple with old painting fragments", W=STILLAIR,
      L="soft torch light", G=G_ARCH),
], search="Kailasa temple painting")
B("మూడు వేర్వేరు కాలాల పెయింటింగ్ పొరలు దొరికాయి. చివరిది అహల్యాబాయి హోల్కర్ కాలంది.",
  "Moodu vervaeru kaalaala painting poralu dhorikaayi. Chivaridhi Ahalyaabaayi Holkar kaalandhi.", 4, [
    S("an artist in the 1700s repainting a Gaja-Lakshmi figure on the temple wall", "the last layer",
      "a brush, pots of red and yellow paint, an oil lamp on a ledge", "medium shot, 50 mm lens",
      P="an 18th-century Maratha painter in a white dhoti and turban", Sx=GALLERY, W=STILLAIR, L=LAMP),
])

# ================================================================ 5 THE COPPER PLATE
CUR.update(P=NOBODY, S=PLATE, W=STILLAIR, L=LAMP, G=G_MYST)
B("ఇప్పుడు పెద్ద ప్రశ్న. గుడి మీద శాసనమే లేనప్పుడు... ఎవరు కట్టారో ఎలా తెలుసు?",
  "Ippudu pedda prashna. Gudi meedha shaasaname lenappudu... evaru kattaaro elaa thelusu?", 5, [
    S("a blank smooth rock wall in the temple where an inscription might be", "the missing signature",
      "a clean stone surface, a torch beam searching it", "close-up, 50 mm lens", Sx=TEMPLE, L=DRAMA,
      label="సాక్ష్యం?"),
])
B("సమాధానం... గుజరాత్‌లోని బరోడాలో, ఇంటి పునాది తవ్వుతుంటే దొరికింది!",
  "Samaadhaanam... Gujarat loni Baroda lo, inti punaadhi thavvuthunte dhorikindhi!", 5, [
    S("19th-century labourers digging a house foundation find green copper sheets in the soil",
      "a lucky find", "spades, a mud pit, the corroded copper plates on a ring half-buried",
      "high-angle medium shot, 35 mm lens",
      P="19th-century Gujarati labourers in dhotis and turbans", Sx="a house foundation pit in old Baroda",
      W=HAZE, L=SUN, G=G_ARCH, v=(
          "a spade cuts into the mud of a foundation pit.",
          "it strikes metal; a labourer brushes the soil away.",
          "green copper plates on a ring appear in the earth.",
          "static high angle, slight push in",
          "realistic soil and hand motion; the plates stay the same",
          "a spade scrape, a metal clink, surprised voices")),
], search="Rashtrakuta copper plate")
B("మూడు రాగి రేకులు. దాని మీద సంస్కృతంలో చెక్కిన దాన శాసనం.",
  "Moodu raagi rekulu. Dhaani meedha samskruthamlo chekkina dhaana shaasanam.", 5, [
    S("three copper plates on a ring with a royal seal, engraved with old script", "the evidence",
      "green patina, the round seal, deep engraved lines", "close-up, 85 mm lens", label="రాగి రేకులు",
      avoid=AVOID + ", readable modern letters"),
])
B("శక సంవత్సరం ఏడు వందల ముప్పై నాలుగు. అంటే ఎనిమిది వందల పన్నెండు ప్రాంతం.",
  "Shaka samvathsaram edu vandhala muppai naalugu. Ante enimidhi vandhala pannendu praantham.", 5,
  scene={"type": "map", "map": {"pins": [{"lonlat": BAR, "label": "బరోడా", "at": 1.0},
                                         {"lonlat": ELL, "label": "ఎల్లోరా", "at": 2.5}],
                                "routes": [{"from": BAR, "to": ELL, "at": 3.5, "color": "#F59E0B", "dashed": True}],
                                "focus": [[72.6, 19.6], [76.0, 22.7]]}},
  visual="map: the Baroda copper plate and Ellora", search="Rashtrakuta copper plate")
B("ఎనిమిది వందల పన్నెండు నాటి ఆ రాగి రేకులు... రాష్ట్రకూట శాఖ రాజు రెండో కర్కరాజువి.",
  "Enimidhi vandhala pannendu naati aa raagi rekulu... Raashtrakoota shaakha raaju rendo Karkaraajuvi.", 5, [
    S("a court scribe engraving a copper plate while a king watches", "the record made",
      "a stylus, a copper sheet on a wooden block, a lamp", "medium shot, 50 mm lens",
      P="an 8th-century court scribe in a white dhoti; a Rashtrakuta king in a gold crown behind",
      Sx=COURT, L=LAMP),
])
B("అందులో కృష్ణరాజు... ఏలాపురంలో కొండ మీద ఒక అద్భుత గుడి కట్టించాడని ఉంది.",
  "Andhulo Krishnaraaju... Elaapuramlo konda meedha oka adbhutha gudi kattinchaadani undhi.", 5, [
    S("a copper plate line glowing as if the words light up, with the temple appearing behind",
      "the words come alive", "the engraved line glowing gold, a ghostly image of the temple in the background",
      "close-up with rack focus, 85 mm lens", L=DRAMA, v=(
          "a line of engraved script on the copper plate sits in shadow.",
          "the letters glow gold one by one.",
          "behind the plate, a faint image of the carved temple appears.",
          "slow rack focus from plate to temple",
          "the copper stays solid; only the glow and the ghost image appear",
          "a soft metallic ring, a low choir")),
], reveal=True)
B("ఏలాపురం అంటే... ఇప్పుడు మనం పిలిచే ఎల్లోరా. సరిగ్గా అదే ఊరు!",
  "Elaapuram ante... ippudu manam piliche Ellora. Sariggaa adhe ooru!", 5, [
    S("the Ellora cliff with the Kailasa temple at sunset", "the name matches",
      "the cliff glowing orange, the shikhara in its pit", "wide aerial shot, 24 mm lens", Sx=TEMPLE, W=CLEAR,
      L=GOLD, G=G_WARM, label="ఏలాపురం = ఎల్లోరా"),
])
B("చరిత్రకారుడు ఆర్ జీ భండార్కర్... ఇది కైలాస దేవాలయమే అని గుర్తించాడు.",
  "Charithrakaarudu R G Bhandarkar... idhi Kailaasa dhevaalayame ani gurthinchaadu.", 5, [
    S("a 19th-century Indian scholar's desk with an epigraphy journal and a copper plate rubbing",
      "a match made by scholarship", "ink rubbings, an oil lamp, a magnifying glass",
      "top-down close-up, 50 mm lens", Sx="a 19th-century scholar's study in Bombay",
      avoid=AVOID + ", readable text, any face", G=G_ARCH),
])
B("కానీ ఆ రాగి రేకులో... ఇప్పుడు వస్తోంది అసలు షాకింగ్ భాగం.",
  "Kaani aa raagi rekulo... ippudu vasthondhi asalu shocking bhaagam.", 5, [
    S("the copper plate under a single beam of light in total darkness", "the moment before the reveal",
      "only the plate lit, dust in the beam", "close-up, 85 mm lens", L=DRAMA, motion="zoom_in"),
])
B("ఆకాశంలో వెళ్లే దేవతలు కూడా... ఆ గుడిని చూసి ఆశ్చర్యపోయారట.",
  "Aakaashamlo velle dhevathalu kooda... aa gudini choosi aashcharyapoyaarata.", 5, [
    S("celestial beings in flying chariots pausing in the clouds above the temple", "even the gods stop",
      "golden celestial vimanas, robed figures looking down, the temple glowing in its rock pit",
      "wide shot from above the clouds, 24 mm lens",
      P="celestial beings in classical Indian silk and gold jewellery, seen from a distance", Sx=TEMPLE,
      W="soft clouds", L=DAWN, G=G_EPIC, hero=True, v=(
          "golden flying chariots glide through soft clouds.",
          "they slow and pause above the rock pit.",
          "the temple below glows in the sunrise as they look down.",
          "slow drone push through the clouds",
          "smooth gliding; the temple stays solid",
          "a soft wind, a celestial choir")),
], reveal=True)
B("ఆ శిల్పే ఆశ్చర్యంతో అన్నాడట... ఇది నేనే కట్టానా? ఎలా కట్టాను?",
  "Aa shilpe aashcharyamtho annaadata... idhi nene kattaanaa? Elaa kattaanu?", 5, [
    S("the old master sculptor standing alone before the finished temple, his hand trembling",
      "the builder doubts his own hands", "his chisel slipping from his fingers, tears, the tower glowing",
      "close-up from the side, 85 mm lens", P=ARCH, Sx=TEMPLE, W=CLEAR, L=GOLD, G=G_EPIC,
      label="నేనే కట్టానా?", hero=True, v=(
          "the old sculptor stares up at the finished temple.",
          "his hand trembles and the chisel slips from his fingers.",
          "the chisel falls onto the stone floor as he folds his hands.",
          "slow push in on his face",
          "realistic hand and falling chisel; his face stays the same",
          "a chisel clinking on stone, a soft choir")),
], reveal=True)
B("ఇది ఒక అనువాదం ప్రకారం. అనువాదాల్లో మాటలు కొంచెం మారుతాయి.",
  "Idhi oka anuvaadham prakaaram. Anuvaadhaallo maatalu konchem maaruthaayi.", 5, [
    S("two old books open side by side with different handwritten translations", "words differ, the wonder stays",
      "two journals, a pencil, a lamp", "top-down close-up, 50 mm lens", Sx="a scholar's desk",
      avoid=AVOID + ", readable text", G=G_ARCH),
])
B("కానీ అర్థం ఒక్కటే. ఈ గుడి... మనుషులకే నమ్మశక్యం కాని పని.",
  "Kaani artham okkate. Ee gudi... manushulake nammashakyam kaani pani.", 5, [
    S("the Kailasa temple at sunrise with mist inside the rock pit", "the wonder confirmed",
      "the shikhara above the mist, the cliff walls glowing", "wide shot, 24 mm lens", Sx=TEMPLE,
      W="morning mist", L=DAWN, G=G_EPIC, motion="zoom_out"),
])

# ================================================================ 6 ATTACK, WORLD, ANSWER
CUR.update(P=NOBODY, S=TEMPLE, W=HAZE, L=SUN, G=G_WARM)
B("అంటే ఆ కాలంలోనే... ఈ గుడి ఒక అద్భుతంగా పేరుపొందింది.",
  "Ante aa kaalamlone... ee gudi oka adbhuthamgaa perupondhindhi.", 5, [
    S("pilgrims of the 9th century arriving at the temple with offerings", "famous in its own time",
      "flowers, brass pots, a crowd at the gateway, the tower glowing", "wide shot, 28 mm lens",
      P="9th-century Deccan pilgrims in dhotis and sarees, carrying flowers", Sx=TEMPLE, W=CLEAR, L=DAWN,
      G=G_WARM),
])
B("తర్వాత వందల ఏళ్లు గడిచాయి. ఈ గుడికి ఎన్నో పరీక్షలు వచ్చాయి.",
  "Tharvaatha vandhala ellu gadichaayi. Ee gudiki enno pareekshalu vacchaayi.", 6, [
    S("seasons and centuries passing over the temple, grass growing on the cliff", "time passing",
      "monsoon rains, dry summers, moss on the carvings", "static wide, 28 mm lens", W=MONSOON,
      L="changing light", motion="pan_left"),
])
B("ఒక ప్రచారంలో ఉన్న కథ... పదహారు వందల ఎనభై రెండులో ఔరంగజేబు దీన్ని కూల్చాలనుకున్నాడట.",
  "Oka prachaaramlo unna katha... padhahaaru vandhala enabhai rendulo Aurangazebu dheenni koolchaalanukunnaadata.",
  6, [
    S("17th-century labourers with hammers arriving at the temple courtyard, seen from behind",
      "the attempt begins", "iron hammers, crowbars, dust, the tall temple untouched",
      "wide shot from behind the crowd, 28 mm lens", P=SOLDIERS, L=DRAMA, G=G_MYST, v=(
          "a crowd of labourers with hammers walks into the courtyard, seen from behind.",
          "they swing at the base of the temple; dust flies.",
          "the camera tilts up: the huge temple stands unmoved.",
          "slow tilt up over the crowd",
          "realistic swings and dust; the temple stays solid",
          "hammer blows, shouts, echoes")),
])
B("వెయ్యి మందిని పంపాడని కొందరు, ఐదు వేల మంది అని కొందరు చెబుతారు.",
  "Veyyi mandhini pampaadani kondharu, aidhu vela mandhi ani kondharu chebuthaaru.", 6,
  scene=CHECK("ఔరంగజేబు కథ", [("1682 ప్రయత్నం (కథనం)", True, 1.0), ("1,000-5,000 మంది?", True, 2.6),
                                 ("గుడి కూలిందా?", False, 4.2)]),
  visual="checklist: the popular story of the 1682 attempt")
B("మూడేళ్లు ప్రయత్నించినా... కొన్ని శిల్పాలు మాత్రమే దెబ్బతిన్నాయని ఆ కథనాలు.",
  "Moodellu prayathninchinaa... konni shilpaalu maathrame dhebbathinnaayani aa kathanaalu.", 6, [
    S("a damaged stone sculpture with broken arms on the temple wall", "the scars that remain",
      "chipped faces, broken hands, the rest of the wall intact", "close-up, 50 mm lens", L=DRAMA, G=G_MYST),
], search="Kailasa temple Ellora damaged sculpture")
B("గుడి మాత్రం నిలిచింది. ఒకే రాయి కాబట్టి... కూల్చడానికి కీళ్లే లేవు!",
  "Gudi maathram nilichindhi. Oke raayi kaabatti... koolchadaaniki keelle levu!", 6, [
    S("the temple standing firm at sunset after the attackers have gone", "the rock wins",
      "dust settling, abandoned hammers on the floor, the tower glowing", "low angle, 24 mm lens", L=GOLD,
      G=G_EPIC, v=(
          "dust hangs in the courtyard; abandoned hammers lie on the floor.",
          "the dust slowly settles as the sun sets.",
          "the tower glows gold, whole and unbroken.",
          "slow push in",
          "only dust and light move; the temple stays solid",
          "silence, a single bell, wind")),
], reveal=True)
B("పదిహేడో శతాబ్దం నుంచి... యూరప్ యాత్రికులు ఈ అద్భుతం చూడటానికి రావడం మొదలైంది.",
  "Padhihedo shathaabdham nunchi... Europe yaathrikulu ee adbhutham choodataaniki raavadam modhalaindhi.", 6, [
    S("a European traveller on horseback arriving at the Ellora cliff with Indian guides", "the world arrives",
      "horses, a local guide pointing, the cliff with carved caves", "wide shot, 35 mm lens",
      P="a 1660s French traveller seen from behind in a long coat and hat; Deccan guides in turbans",
      Sx="Ellora in the 1660s", L=GOLD, G=G_ARCH),
])
B("ఫ్రెంచ్ యాత్రికుడు తెవెనో... పదహారు వందల అరవై ఆరులో ఇక్కడికి వచ్చాడు.",
  "French yaathrikudu Thevenot... padhahaaru vandhala aravai aarulo ikkadiki vacchaadu.", 6, [
    S("a traveller's journal open on a rock with a sketch of a cave temple", "the first notes",
      "a quill, an ink pot, a rough sketch", "close-up, 50 mm lens", P=NOBODY, Sx="the Ellora courtyard",
      avoid=AVOID + ", readable text", G=G_ARCH, label="1666"),
])
B("పదిహేడు వందల తొంభైల్లో చిత్రకారుడు జేమ్స్ వేల్స్ ఈ గుహల బొమ్మలు గీశాడు.",
  "Padhihedu vandhala thombhaillo chithrakaarudu James Wales ee guhala bommalu geeshaadu.", 6, [
    S("an artist sketching the temple at an easel in the rock courtyard", "drawing the wonder",
      "a large drawing board, ink, guides holding a parasol", "medium-wide shot, 35 mm lens", P=ARTIST,
      Sx=TRAVEL, L=GOLD, G=G_ARCH),
], search="Thomas Daniell Ellora")
B("తర్వాత థామస్ డానియల్ వాటిని పుస్తకంగా ప్రచురించాడు. ప్రపంచం నోరెళ్లబెట్టింది.",
  "Tharvaatha Thomas Daniell vaatini pusthakamgaa prachurinchaadu. Prapancham norellabettindhi.", 6,
  scene={"type": "split", "split": {"left": {"search": "Thomas Daniell Ellora Kailasa", "label": "1803"},
                                    "right": {"search": "Kailasa temple Ellora", "label": "ఈ రోజు"}}},
  visual="split: the 1803 engraving and the temple today", search="Thomas Daniell Ellora")
B("ఈ రోజు ప్రపంచం నలుమూలల నుంచి... ఈ ఒక్క రాయిని చూడటానికి జనం వస్తున్నారు.",
  "Ee roju prapancham nalumoolala nunchi... ee okka raayini choodataaniki janam vasthunnaaru.", 6, [
    S("crowds of visitors in the Kailasa courtyard looking up at the temple", "the wonder today",
      "people with cameras, a school group, guides pointing", "wide shot, 24 mm lens", P=DEVOTEES, Sx=MODERN,
      W=CLEAR, L=SUN, avoid=AVOID + ", logos, readable signs"),
])
B("ఇప్పుడు మొదటి ప్రశ్నకు సమాధానం... ఈ గుడిని ఎవరు చెక్కారు?",
  "Ippudu modhati prashnaku samaadhaanam... ee gudini evaru chekkaaru?", 6, [
    S("the silhouette on the cliff from the opening, now in daylight", "the question again",
      "the cliff rim, the temple below, morning light", "wide shot from the courtyard, 20 mm lens",
      P="a lone figure on the cliff rim, too far to see a face", W=CLEAR, L=DAWN),
])
B("దేవతలు కాదు, ఏలియన్లు కాదు. మన దక్కన్ శిల్పులే!",
  "Dhevathalu kaadhu, aliens kaadhu. Mana Deccan shilpule!", 6, [
    S("a group portrait of 8th-century carvers standing proudly in front of the finished temple",
      "the real builders", "chisels in hand, dust on their skin, smiles, the tower behind",
      "wide group shot, 28 mm lens", P=CARVERS, L=GOLD, G=G_EPIC, label="మన శిల్పులు", hero=True, v=(
          "dozens of carvers stand in the courtyard, dust on their skin.",
          "they raise their chisels and mallets proudly together.",
          "the camera rises above them, revealing the finished temple behind.",
          "slow crane up",
          "realistic people and dust; faces stay the same; the temple stays solid",
          "a rising drum, cheers, a temple bell")),
], reveal=True)
B("రాష్ట్రకూట రాజుల ఆజ్ఞతో... వందల మంది ఉలితో, ఓపికతో, లెక్కతో చేసిన పని.",
  "Raashtrakoota raajula aagnyatho... vandhala mandhi ulitho, opikatho, lekkatho chesina pani.", 6, [
    S("a master architect's hand drawing perfect lines with a cord on a rock face", "skill and patience",
      "a measuring cord, red ochre lines, a plumb bob", "close-up, 85 mm lens", P="an old craftsman's hands",
      Sx=SITE, L=GOLD),
])
B("కానీ ఇంత తెలిసినా... ఒక రహస్యం మాత్రం ఇంకా మిగిలే ఉంది.",
  "Kaani intha thelisinaa... oka rahasyam maathram inkaa migile undhi.", 6, [
    S("an empty rock-strewn plain near Ellora at dusk", "the open mystery",
      "scattered stones, dry grass, the cliff on the horizon", "wide shot, 24 mm lens", Sx=CLIFF,
      L="dusk, violet sky", G=G_MYST, motion="zoom_out"),
])
B("తీసిన లక్షల టన్నుల రాయి ఎక్కడికి పోయింది? దానికి స్పష్టమైన రికార్డు లేదు.",
  "Theesina lakshala tannula raayi ekkadiki poyindhi? Dhaaniki spashtamaina record ledhu.", 6, [
    S("a ghostly mountain of rock chips fading away beside the temple", "where did it go?",
      "a translucent heap of rubble dissolving into mist, the temple solid beside it",
      "wide shot, 24 mm lens", Sx=TEMPLE, W="evening mist", L=MOON, G=G_MYST, label="రాయి ఎక్కడ?", v=(
          "a huge heap of rock chips stands beside the temple at dusk.",
          "the heap slowly turns transparent and dissolves into the mist.",
          "only the temple remains, glowing faintly.",
          "slow orbit",
          "the temple stays solid; only the heap and mist change",
          "wind, a haunting hum")),
])
B("ఉలి, సుత్తి, ఓపిక ఉంటే... మనిషి కొండను కూడా గుడిగా మార్చగలడు.",
  "Uli, suththi, opika unte... manishi kondanu kooda gudigaa maarchagaladu.", 6, [
    S("a single chisel resting on the temple steps at sunset, the tower behind", "the closing thought",
      "the worn chisel, warm light, the carved elephants out of focus", "close-up, 85 mm lens", L=GOLD,
      motion="zoom_out"),
])
B("మీరేమంటారు? ఆ రాయి ఏమైంది? మీ ఆలోచన కామెంట్‌లో చెప్పండి.",
  "Meeremantaaru? Aa raayi emaindhi? Mee aalochana comment lo cheppandi.", 6, [
    S("an elderly priest sitting quietly on the temple steps at dusk, a lamp beside him", "a calm thought",
      "a brass lamp, the elephant plinth behind him", "wide shot, 35 mm lens", P=PRIEST, L=GOLD,
      motion="zoom_out"),
])
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("the Kailasa temple at night under the Milky Way, oil lamps along the plinth", "a closing image",
      "stars over the shikhara, lamp glow on the stone elephants", "static wide shot, 20 mm lens",
      W="clear night", L="starlight and warm lamp glow", G="deep blue night with warm lights", motion="zoom_out"),
])

board = {
    "topic": "Kailasa temple, Ellora Cave 16: a whole temple carved top-down from one rock",
    "angle": "who carved a whole temple out of one hill with chisels, top-down: the queen's vow legend, the method, "
             "the Baroda copper plate where even the architect is astonished, and where the rock went",
    "title": "ఈ గుడిని మనుషులే చెక్కారా?! | Kailasa Temple: Carved From One Rock",
    "thumbnail_text": "మనుషులే చెక్కారా?!",
    "thumbnail_visual": "the Kailasa temple seen from the cliff edge at night inside its rock pit, a faint golden "
                        "glow on its shikhara, a dark robed silhouette standing on the cliff rim above, a red arrow "
                        "to the silhouette, eerie and suspicious mood",
    "thumbnail_variants": [
        {"text": "2 లక్షల టన్నుల రాయి ఎక్కడ?",
         "visual": "a giant ghostly heap of rock chips dissolving into mist beside the carved temple, a red circle "
                   "on the empty space"},
        {"text": "శిల్పే ఆశ్చర్యపోయాడు!",
         "visual": "an old sculptor's shocked face lit gold, the chisel falling from his hand, the giant temple "
                   "towering behind him"},
    ],
    "description": [
        "మహారాష్ట్రలోని ఎల్లోరా పదహారో గుహ, కైలాస దేవాలయం: ఒక కొండ మొత్తాన్ని పైనుంచి కిందికి తొలిచి చెక్కిన "
        "శివుడి గుడి. ఒక్క ఇటుక లేదు, ఒక్క రాయి పేర్చలేదు. రాష్ట్రకూట రాజుల కాలంలో, దాదాపు రెండు లక్షల టన్నుల రాయి "
        "తీసి చెక్కిన ఈ ఏకశిలా అద్భుతం వెనక అసలు కథ ఈ వీడియోలో.",
        "రాణి మాణికావతి మొక్కు, శిల్పి కోకస కథ, మూడు కందకాల పద్ధతి, ఏనుగుల వేదిక, రావణుడు కైలాసాన్ని కుదిపే శిల్పం, "
        "తెల్లటి సున్నం పూత సిద్ధాంతం, బరోడా రాగి శాసనం, ఔరంగజేబు కథ వరకు పూర్తి వివరాలు.",
        "The Kailasa temple (Ellora Cave 16, Maharashtra) is the largest single monolithic rock excavation in the "
        "world: a Shiva temple carved top-down out of one basalt hill, generally attributed to the Rashtrakuta king "
        "Krishna I in the 8th century. We separate legend from record: the queen's vow and the architect Kokasa, the "
        "three-trench method, M. K. Dhavalikar's estimate of 250 workers over 5.5 years, the life-size elephants, "
        "the Ravana shaking Kailasa panel, the white-plaster theory, the Baroda copper plate of 812/813 CE that "
        "describes the astonished architect, and the popular story of the 1682 attempt to destroy it. UNESCO World "
        "Heritage Site since 1983.",
    ],
    "tags": ["Kailasa temple", "Ellora", "Kailasa temple Ellora", "Ellora caves", "Cave 16", "Kailasa temple mystery",
             "monolithic temple", "Rashtrakuta", "Krishna I", "rock cut temple", "Maharashtra temples",
             "Telugu facts", "Telugu mystery", "Telugu documentary", "Indian temple architecture"],
    "chapters": ["ఒకే రాయి గుడి?", "ఎల్లోరా, రాష్ట్రకూటులు", "రాణి మొక్కు", "పైనుంచి కిందికి", "రాతిలో కైలాసం",
                 "రాగి రేకు సాక్ష్యం", "దాడి, సమాధానం"],
    "sources": [
        {"title": "Kailasa temple, Ellora - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kailasa_temple,_Ellora"},
        {"title": "Ellora Caves - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ellora_Caves"},
        {"title": "UNESCO World Heritage List 243: Ellora Caves", "url": "https://whc.unesco.org/en/list/243/"},
        {"title": "Ellora Caves - Britannica", "url": "https://www.britannica.com/place/Ellora-Caves"},
        {"title": "Kailasa: majestic temple, Ellora - Indian Culture (Govt. of India)",
         "url": "https://indianculture.gov.in/stories/kailasa-majestic-temple-ellora"},
        {"title": "Manifestation of the Unmanifested: Shiva Sculptures of Kailash Temple, Ellora - Sahapedia",
         "url": "https://www.sahapedia.org/manifestation-unmanifested-shiva-sculptures-kailash-temple-ellora"},
        {"title": "Ellora and Ajanta: the history and mystery of India's ancient cave-temples - SCMP",
         "url": "https://www.scmp.com/postmag/travel/article/3372148/ellora-and-ajanta-history-and-mystery-indias-"
                "ancient-cave-temples"},
        {"title": "Huge! The Ancient Temple Carved Out of a Single Rock - Artnet",
         "url": "https://news.artnet.com/art-world/huge-kailasa-cave-rock-cut-temple-india-2526073"},
        {"title": "Kailasanatha temple, remnants of painting - Google Arts & Culture",
         "url": "https://artsandculture.google.com/asset/kailasanatha-temple-remnants-of-painting/NgG6tDKFymBR9g"},
        {"title": "Kailasanatha temple's rock-cut glory even attracted Aurangzeb - ThePrint (book excerpt)",
         "url": "https://theprint.in/pageturner/excerpt/kailasanatha-temples-rock-cut-glory-even-attracted-aurangzeb-"
                "gopurams-to-ravana-sculptures/1785402"},
        {"title": "Epigraphia Indica / Indian Antiquary on the Baroda plates (via jainqq.org)",
         "url": "https://jainqq.org/explore/032504/256"},
        {"title": "Thomas Daniell, Kailasa - Getty Research Institute",
         "url": "https://getty.edu/research/exhibitions_events/exhibitions/irresistible_decay/loss/daniell_kailasa.html"},
        {"title": "Hindoo Excavations in the Mountain of Ellora - Royal Academy",
         "url": "https://www.royalacademy.org.uk/art-artists/book/hindoo-excavations-in-the-mountain-of-ellora-near-"
                "aurungabad-in-the-decan-1"},
        {"title": "Grishneshwar Temple - Incredible India",
         "url": "https://www.incredibleindia.gov.in/en/maharashtra/chhatrapati-sambhaji-nagar/grishneshwar-temple"},
    ],
    "music_mood": "temple",
    "characters": {},
    "clip_board": "kailasa",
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

# shorts: the queen's vow legend and the copper-plate reveal, each 35-50 s
qv = next(i for i, b in enumerate(beats) if b["narration"].startswith("రాణి మొక్కుకుంది"))
cp = next(i for i, b in enumerate(beats) if b["narration"].startswith("ఎనిమిది వందల పన్నెండు నాటి"))
board["shorts"] = [
    {"from": qv, "to": qv + 6, "title": "రాణి మొక్కు కోసం కొండనే చెక్కారా?! | The Kailasa legend"},
    {"from": cp, "to": cp + 6, "title": "ఈ గుడిని చూసి శిల్పే ఆశ్చర్యపోయాడు! | Kailasa's copper plate"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "kailasa.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words (~{words / 1.56 / 60:.1f} min), {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero)")
