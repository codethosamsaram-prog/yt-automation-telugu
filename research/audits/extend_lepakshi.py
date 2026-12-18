"""Lengthen boards/2026-12-14.json (Lepakshi) to 10+ min for the Kiran voice (owner 2026-12-18).

The Kiran AI voice reads ~1.95 words/s incl. cards: 969 words rendered 8.3 min (render 15). This adds 36 beats
(~290 words) built ONLY from opened sources:
  - W. Francis, Anantapur District Gazetteer (1905) pp.172-174, archive.org djvu text (STRONG; quotes verbatim below)
  - incredibleindia.gov.in Lepakshi temple page (STRONG, .gov.in)
  - Outlook Traveller + The Tribune (MEDIUM: second sources / legend records)
Facts get 2+ independent non-weak sources; everything only the gazetteer reports as "said"/"story" is a LEGEND and is
narrated with అంటారు / చెబుతారు / కథ. Dropped on purpose: "two pillars rest on one corner" (gazetteer only),
gopuram collapse 1903 (gazetteer only), the Durga foot's "forty miles" (the map shows ~39 km straight).
Also turns beats 54 and 69 into checklist graphics (critic T8: 35 beats without a graphic) when they carry no clip.

Indices of claims and shorts are remapped. Clip job ids change for shifted beats (seed = beat index): re-post after.
    python research/audits/extend_lepakshi.py && python -m ytauto.writer boards/2026-12-14.json
"""

import copy
import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "boards" / "2026-12-14.json"
GAZ = "https://archive.org/stream/anantapurvolume00frangoog/anantapurvolume00frangoog_djvu.txt"
INC = "https://www.incredibleindia.gov.in/en/andhra-pradesh/anantapur/lepakshi-temple"
OUT = "https://www.outlooktraveller.com/destinations/india/exploring-lepakshi-the-temple-town-famous-for-its-hanging-pillar-and-stunning-murals"
TRI = "https://www.tribuneindia.com/news/schools/the-hanging-pillar-of%C2%A0-veerabhadra-temple-114744"

b = json.loads(P.read_text(encoding="utf-8"))
assert len(b["beats"]) == 105, "already extended?"
beats = b["beats"]
HILL = beats[20]["shots"][0]["still"]
HALL = beats[40]["shots"][0]["still"]
AVOID = HILL["avoid"]
GRADE = HILL["grade"]


def shot(base: dict, subject, moment, people, camera, details, motion="zoom_in", light=None, setting=None,
         avoid_extra=""):
    s = copy.deepcopy(base)
    s.update({"subject": subject, "moment": moment, "people": people, "camera": camera, "details": details})
    if light:
        s["light"] = light
    if setting:
        s["setting"] = setting
    if avoid_extra:
        s["avoid"] = AVOID + ", " + avoid_extra
    return {"still": s, "motion": motion}


def beat(te, roman, ch, visual, shots=None, scene=None):
    x = {"narration": te, "narration_roman": roman, "chapter": ch, "search": "Lepakshi temple",
         "visual_type": "ai_image", "visual": visual}
    if scene:
        x["scene"] = scene
    else:
        x["shots"] = shots
    return x


PEOPLE_PILGRIMS = "Telugu pilgrims: a woman in her 40s in a cotton saree with sindoor and glass bangles, an old man in a white dhoti and shoulder towel"
OLD_MASONS = ("16th-century Telugu stonemasons: lean bare-chested men in knee-length off-white dhotis and cloth turbans, "
              "iron chisels and wooden mallets")

# new beats, keyed by the ORIGINAL index they follow; each entry: (beat dict, claim tag)
ADD = {
    20: [
        (beat("ఆ పాదం బొటనవేలు దగ్గర... ఎప్పుడూ నీళ్లు ఊరుతూనే ఉంటాయని భక్తులు చెబుతారు.",
              "Aa paadam botanavelu daggara... eppudoo neellu ooruthoone untaayani bhakthulu chebuthaaru.", 1,
              "the big toe of the footprint in the rock, glistening wet",
              [shot(HILL, "the big-toe hollow of a huge footprint carved in the granite floor, a film of water glistening in it",
                    "a drop of water catching the light", "no people visible", "macro close-up, 100 mm lens",
                    "wet glistening stone, turmeric and kumkum smears, a few marigold petals floating")]), "toe"),
        (beat("ఇంకో పాదముద్ర కూడా ఉంది... అది దుర్గమ్మ పాదం అని నమ్మకం.",
              "Inko paadamudra kooda undi... adi Durgamma paadam ani nammakam.", 1,
              "a second footprint mark on the rock west of the unfinished hall",
              [shot(HILL, "a second, larger footprint-shaped mark on the bare granite rock beside the temple wall",
                    "a woman bowing to touch it with folded hands", PEOPLE_PILGRIMS,
                    "low-angle wide shot, 28 mm lens", "kumkum dots around the mark, a small oil lamp, worn rock",
                    motion="pan_right")]), "durga"),
        (beat("ఆమె రెండో పాదం... దూరంగా ఉన్న మడకశిర దగ్గర పడిందని కథ.",
              "Aame rendo paadam... dooramgaa unna Madakasira daggara padindani katha.", 1,
              "map: Lepakshi and Madakasira",
              scene={"type": "map", "map": {
                  "pins": [{"lonlat": [77.6097, 13.8032], "label": "లేపాక్షి", "at": 0.8},
                           {"lonlat": [77.2726, 13.9405], "label": "మడకశిర", "at": 2.6}],
                  "routes": [{"from": [77.6097, 13.8032], "to": [77.2726, 13.9405], "at": 3.0,
                              "color": "#F59E0B", "dashed": True}],
                  "focus": [[77.1, 13.65], [77.8, 14.1]]}}), "durga"),
    ],
    32: [
        (beat("అసలు విరుపణ్ణ ఈ కొండనే ఎందుకు ఎంచుకున్నాడు? దాని వెనుకా ఒక కథ ఉంది.",
              "Asalu Virupanna ee kondane enduku enchukunnaadu? Daani venukaa oka katha undi.", 2,
              "Virupanna standing on the bare tortoise-shaped rock, thinking",
              [shot(HILL, "a 16th-century Vijayanagara official standing alone on the bare tortoise-back granite hill, looking over it",
                    "he studies the empty rock where a temple will rise",
                    "Virupanna: a Telugu official in his 40s, white cotton turban, long white angi coat, gold ear studs, a cloth waistband",
                    "wide shot from behind him, 35 mm lens", "bare granite, scattered thorn bushes, red earth below",
                    motion="pan_left", setting="a bare grey granite hill shaped like a tortoise back in 16th-century Andhra, no buildings yet")]), "image"),
        (beat("ఆయన ఇష్టదైవం వీరభద్రుడి విగ్రహం... ఈ కొండ మీదే దొరికిందని చెబుతారు.",
              "Aayana ishtadaivam Veerabhadrudi vigraham... ee konda meede dorikindani chebuthaaru.", 2,
              "a small stone image of Veerabhadra found among the rocks",
              [shot(HILL, "a small weathered stone image of the fierce god Veerabhadra half-buried among granite boulders",
                    "hands brushing the dust off it", "the hands of a Telugu man in his 40s with a gold ring and a white sleeve",
                    "close-up, 50 mm lens", "dust, lichen, the carved fierce face and many arms of the image, red earth",
                    setting="a bare granite hilltop in 16th-century Andhra")]), "image"),
        (beat("అందుకే సరిగ్గా అక్కడే ఆ దేవుడికి గుడి కట్టాలని... ఆయన నిర్ణయించుకున్నాడని కథ.",
              "Anduke sariggaa akkade aa devudiki gudi kattaalani... aayana nirnayinchukunnaadani katha.", 2,
              "Virupanna marking the ground for the temple",
              [shot(HILL, "a Vijayanagara official pointing at the granite while masons mark lines on the rock with lime",
                    "the first lines of the temple being drawn on the bare hill",
                    "Virupanna (white turban, long white angi coat) with " + OLD_MASONS,
                    "medium-wide shot, 35 mm lens", "white lime lines on grey granite, a measuring cord, chisels on the ground",
                    setting="a bare granite hilltop in 16th-century Andhra, no buildings yet")]), "image"),
    ],
    29: [
        (beat("పురాణ కథల ప్రకారం ఈ గుడిని... అగస్త్య మహర్షి కట్టించాడని కూడా అంటారు.",
              "Puraana kathala prakaaram ee gudini... Agasthya maharshi kattinchaadani kooda antaaru.", 2,
              "sage Agastya meditating on the rock",
              [shot(HILL, "an ancient sage with long white hair and beard meditating on the bare tortoise-shaped granite hill",
                    "a timeless, mythic moment", "sage Agastya: an old Indian rishi in saffron cloth, rudraksha beads, matted hair",
                    "wide shot, 35 mm lens", "a kamandalu water pot, a deer-skin mat, morning mist",
                    light="soft golden sunrise, mist", setting="a bare grey granite hill shaped like a tortoise back in ancient Andhra")]), "agastya"),
        (beat("కానీ చరిత్ర చెప్పే సాక్ష్యాలు మాత్రం... విరుపణ్ణ, వీరణ్ణ వైపే చూపిస్తాయి.",
              "Kaani charithra cheppe saakshyaalu maathram... Virupanna, Veeranna vaipe choopisthaayi.", 2,
              "the two brothers before the half-built temple",
              [shot(HILL, "two Vijayanagara brothers in white turbans standing before a half-built granite temple",
                    "they look up at their work", "Virupanna and Veeranna: Telugu officials in their 40s and 30s, white turbans, long white angi coats",
                    "medium-wide shot, 35 mm lens", "scaffolding of wood poles, carved pillars rising, stone dust",
                    setting="a 16th-century temple construction site on a granite hill in Andhra")]), "agastya"),
    ],
    37: [
        (beat("ఇక్కడ వీరభద్రుడితో పాటు... పాపనాశేశ్వర, రఘునాథ, పార్వతి సన్నిధులు కూడా ఉన్నాయి.",
              "Ikkada Veerabhadruditho paatu... Paapanaasheshwara, Raghunaatha, Paarvathi sannidhulu kooda unnaayi.", 3,
              "small shrines inside the temple courtyard",
              [shot(HALL, "a row of small granite shrines with dark doorways inside a 16th-century temple courtyard",
                    "oil lamps glowing in each doorway", "a priest in a white dhoti with vibhuti stripes carrying a lamp",
                    "wide shot, 28 mm lens", "small stone vimanas, brass lamps, flower garlands",
                    setting="the inner courtyard of Lepakshi temple: grey granite shrines, a pillared cloister around it")]), "shrines"),
        (beat("రామలింగ, హనుమలింగ ఆలయాలతో కలిపి... ఇది ఒక చిన్న ఆలయ నగరమే.",
              "Raamalinga, Hanumalinga aalayaalatho kalipi... idi oka chinna aalaya nagarame.", 3,
              "the whole temple complex from above",
              [shot(HILL, "a high view of the whole Lepakshi temple complex on its rock: the main shrine, small shrines and the pillared cloister",
                    "the complex revealed", "no people visible", "high aerial wide shot, 24 mm lens",
                    "granite courtyards, flat stone roofs, the open unfinished hall", motion="zoom_out")]), "shrines"),
    ],
    44: [
        (beat("శివపార్వతుల కళ్యాణం, కాలి బొటనవేలు చప్పరిస్తున్న చిన్నారి కృష్ణుడు... ఇలాంటి దృశ్యాలెన్నో!",
              "Shivapaarvathula kalyaanam, kaali botanavelu chapparisthunna chinnaari Krishnudu... ilaanti drushyaalenno!", 3,
              "mural: baby Krishna sucking his toe",
              [shot(HALL, "a faded Vijayanagara ceiling mural of baby Krishna lying on a leaf sucking his toe",
                    "the painted scene in a beam of light", "no people visible (painted figures only)",
                    "looking straight up, 50 mm lens",
                    "Vijayanagara mural style: bold black outlines, ochre, red and white, flat colours, peeling plaster")]), "murals"),
        (beat("అర్జునుడు శివుడితోనే యుద్ధం చేసిన కిరాతార్జునీయం కథ కూడా... ఈ పైకప్పు మీద ఉంది.",
              "Arjunudu Shivudithone yuddham chesina Kiraathaarjuneeyam katha kooda... ee paikappu meeda undi.", 3,
              "mural: Arjuna fighting Shiva the hunter",
              [shot(HALL, "a faded Vijayanagara ceiling mural of Arjuna with his bow fighting Shiva disguised as a hunter",
                    "two archers facing each other in the painting", "no people visible (painted figures only)",
                    "looking straight up, 35 mm lens",
                    "Vijayanagara mural style: bold outlines, ochre and red, a boar between them, peeling plaster",
                    motion="pan_right")]), "murals"),
    ],
    92: [
        (beat("ఈ మండపం శివపార్వతుల కళ్యాణం కోసమే కట్టారని... భక్తుల నమ్మకం.",
              "Ee mandapam Shivapaarvathula kalyaanam kosame kattaarani... bhakthula nammakam.", 6,
              "the open kalyana mandapa imagined decorated for a divine wedding",
              [shot(HILL, "the open roofless kalyana mandapa of carved granite pillars imagined with wedding garlands and lamps",
                    "a divine wedding that never happened", "no people visible",
                    "wide low-angle shot, 24 mm lens", "mango-leaf torans, marigold garlands, rows of oil lamps between the pillars",
                    light="warm dusk light, lamp glow")]), "wedding"),
    ],
    40: [
        (beat("పంతొమ్మిది వందల ఐదు నాటి బ్రిటిష్ గెజెటీర్... ఈ స్తంభాలు అద్భుతంగా చెక్కినవని రాసింది.",
              "Pandommidi vandala aidu naati British gazetteer... ee sthambhaalu adbhuthamgaa chekkinavani raasindi.", 3,
              "document: Anantapur gazetteer 1905 on the 66 pillars",
              scene={"type": "document", "fact": {
                  "title": "Madras District Gazetteers: Anantapur (1905)",
                  "source": "W. Francis, Anantapur District Gazetteer, 1905, p. 173 (archive.org)",
                  "headline": "66 CARVED PILLARS",
                  "paragraphs": ["It is supported on sixty-six excellently sculptured pillars, of which the central series "
                                 "bear almost life-size representations of musicians and dancers, carved with much spirit "
                                 "and freedom, and the outer rows are ornamented with equally well executed, though smaller, figures."],
                  "highlight": ["the central series bear almost life-size representations of musicians and dancers"]}}), "dancers"),
        (beat("మధ్య వరుస స్తంభాల మీద... దాదాపు మనిషంత ఎత్తున్న సంగీతకారులు, నర్తకులు!",
              "Madhya varusa sthambhaala meeda... daadaapu manishantha etthunna sangeethakaarulu, narthakulu!", 3,
              "life-size carved musicians and dancers on the central pillars",
              [shot(HALL, "almost life-size stone figures of dancers and musicians carved on the central granite pillars of the hall",
                    "a dancer frozen mid-step, a drummer beside her", "no people visible (only the carved stone figures)",
                    "medium shot along the row of pillars, 50 mm lens",
                    "deep relief, flowing stone garments, anklets and jewellery in stone, worn edges", motion="pan_right")]), "dancers"),
        (beat("వాయిద్యాలు వాయిస్తూ, నాట్యం చేస్తూ... రాయిలోనే ప్రాణం పోసుకున్నట్టు కనిపిస్తారు.",
              "Vaayidyaalu vaayisthoo, naatyam chesthoo... raayilone praanam posukunnattu kanipisthaaru.", 3,
              "close-up of a carved dancer's face and hands",
              [shot(HALL, "close-up of a carved stone dancer's face and raised hands on a granite pillar",
                    "light sliding across the stone face", "no people visible (carved figure only)", "macro close-up, 100 mm lens",
                    "graceful mudra hands, carved earrings, chisel marks, centuries of wear")]), "dancers"),
    ],
    45: [
        (beat("ఈ చిత్రాల్లో ఒక ముఖం గురించి... ఒక వింత మాట వినిపిస్తుంది.",
              "Ee chithraallo oka mukham gurinchi... oka vintha maata vinipisthundi.", 3,
              "a painted face on the ceiling mural",
              [shot(HALL, "a single large painted face in the faded ceiling mural, eyes looking straight down",
                    "the face seen from directly below", "no people visible", "looking straight up, 35 mm lens",
                    "Vijayanagara mural style: bold black outlines, ochre and red, large almond eyes")]), "face"),
        (beat("మీరు హాల్లో ఎక్కడ నిలబడినా... ఆ ముఖం మిమ్మల్నే చూస్తున్నట్టు ఉంటుందని చెబుతారు!",
              "Meeru haallo ekkada nilabadinaa... aa mukham mimmalne choosthunnattu untundani chebuthaaru!", 3,
              "a visitor walking across the hall, the painted eyes seem to follow",
              [shot(HALL, "a pilgrim walking slowly across the pillared hall, glancing up at a painted face on the ceiling",
                    "she stops, feeling watched", PEOPLE_PILGRIMS, "wide low-angle shot, 24 mm lens",
                    "the mural face above, long shadows of pillars, worn floor", motion="pan_left")]), "face"),
        (beat("ఇంకో శిల్పం చూడండి... గడ్డం కింద చేతులు పెట్టుకుని కూర్చున్న ఒక మనిషి.",
              "Inko shilpam choodandi... gaddam kinda chethulu pettukuni koorchunna oka manishi.", 3,
              "a carved figure of a man resting his chin on his hands",
              [shot(HALL, "a carved stone figure of a seated man resting his chin on his hands, on a pillar of the hall",
                    "the thoughtful figure in a shaft of light", "no people visible (carved figure only)",
                    "medium close-up, 85 mm lens", "the figure glossy and dark from oil, chin on both palms, simple dhoti in stone")]), "kuruba"),
        (beat("గుడి కట్టేటప్పుడు కూలీల జీతాల గొడవను... తీర్చిన కురుబ పెద్ద ఇతనే అని కథ.",
              "Gudi kattetappudu kooleela jeethaala godavanu... theerchina Kuruba pedda ithane ani katha.", 3,
              "masons arguing with a supervisor, a shepherd elder settling it",
              [shot(HILL, "angry stonemasons facing a temple supervisor while a calm shepherd elder stands between them, palms raised",
                    "the elder settles the quarrel over wages",
                    OLD_MASONS + "; a Kuruba shepherd elder in his 60s with a black wool kambali blanket on his shoulder and a staff",
                    "medium-wide shot, 35 mm lens", "half-built granite pillars, a pile of chisels, coins on a cloth",
                    setting="a 16th-century temple construction site on a granite hill in Andhra")]), "kuruba"),
        (beat("పంతొమ్మిది వందల ఐదు నాటికి కూడా... కురుబలు ఆ విగ్రహానికి నూనెతో అభిషేకం చేసి పూజించేవారని ఆ గెజెటీర్ అంటుంది.",
              "Pandommidi vandala aidu naatiki kooda... Kurubalu aa vigrahaaniki noonetho abhishekam chesi poojinchevaarani aa gazetteer antundi.", 3,
              "villagers pouring oil over the carved figure",
              [shot(HALL, "village men pouring sesame oil over the small carved seated figure on the pillar",
                    "oil running down the stone", "Kuruba shepherd men of 1905 Andhra in white dhotis and black wool kambalis",
                    "close-up, 50 mm lens", "a brass oil pot, glistening dark stone, marigolds",
                    light="warm oil-lamp light inside the hall")]), "kuruba"),
    ],
    73: [
        (beat("ఆశ్చర్యం ఏంటంటే... పనివాళ్లు భోజనం కోసం ఎదురుచూస్తూ ఖాళీ సమయంలో దీన్ని చెక్కారని కథ!",
              "Aashcharyam entante... panivaallu bhojanam kosam eduruchoosthoo khaalee samayamlo deenni chekkaarani katha!", 5,
              "workmen idly carving the giant bull while waiting for their meal",
              [shot(HILL, "a group of stonemasons casually chiselling a giant granite bull while leaning back and laughing",
                    "an off hour, waiting for lunch", OLD_MASONS, "wide shot, 28 mm lens",
                    "the half-finished head of a huge stone bull, chips of granite, a water pot",
                    setting="a granite boulder field near a 16th-century Andhra temple")]), "nandi_meal"),
    ],
    81: [
        (beat("కానీ ఈ కథకు ఒక చిన్న చేదు ముగింపు కూడా ఉందని చెబుతారు...",
              "Kaani ee kathaku oka chinna chedu mugimpu kooda undani chebuthaaru...", 5,
              "the mother arriving with the meal",
              [shot(HILL, "a Telugu mother arriving at the hilltop carrying a covered clay pot of food on her head",
                    "she sees the finished seven-hooded stone cobra for the first time",
                    "a Telugu woman in her 50s in a simple cotton saree, silver toe rings", "medium shot, 50 mm lens",
                    "a covered clay pot, leaf bundle, the stone cobra behind her",
                    setting="a granite hilltop in 16th-century Andhra beside a big rock")]), "split"),
        (beat("భోజనం తెచ్చిన తల్లి... ఆ శిల్పాన్ని చూసి ఆశ్చర్యంతో పొగిడిందట.",
              "Bhojanam thechchina thalli... aa shilpaanni choosi aashcharyamtho pogidindata.", 5,
              "the mother amazed, hand on her cheek",
              [shot(HILL, "close-up of a Telugu mother's amazed face, one hand on her cheek, looking up at a carved stone cobra",
                    "pure wonder", "a Telugu woman in her 50s in a simple cotton saree", "close-up, 85 mm lens",
                    "wide eyes, sunlit face, the stone hoods out of focus behind")]), "split"),
        (beat("ఆ పొగడ్తకే దిష్టి తగిలి... కింద ఉన్న రాతి పీఠం పగిలిపోయిందని కథ!",
              "Aa pogadthake dishti thagili... kinda unna raathi peetham pagilipoyindani katha!", 5,
              "a crack splitting the granite base",
              [shot(HILL, "a dark crack running through the massive granite base of a naga-linga sculpture",
                    "the moment the crack opens, dust puffing out", "no people visible", "low close-up, 35 mm lens",
                    "a jagged split in the stone base, granite dust, the coiled stone snake above",
                    avoid_extra="explosion, fire")]), "split"),
        (beat("ఆ పీఠంలో పగులు నిజంగానే ఉందని... పాత గెజెటీర్ కూడా అంటుంది.",
              "Aa peethamlo pagulu nijamgaane undani... paatha gazetteer kooda antundi.", 5,
              "document: gazetteer on the split base",
              scene={"type": "document", "fact": {
                  "title": "Madras District Gazetteers: Anantapur (1905)",
                  "source": "W. Francis, Anantapur District Gazetteer, 1905, p. 173 (archive.org)",
                  "headline": "THE BASE IS SPLIT",
                  "paragraphs": ["To the south of the main shrine is a huge nagalingam shrouded by a great seven-headed cobra "
                                 "cut out of the rock and standing on a massive granite base. The base is split, and the "
                                 "local legend says that the lingam, base and all, was cut out by a workman while his mother "
                                 "was making his meals ready."],
                  "highlight": ["The base is split"]}}), "split"),
        (beat("గుడి గోడల మీద ఇంకో అపురూపమైన శిల్పం ఉంది... సాలీడు, పాము, ఏనుగు!",
              "Gudi godala meeda inko apuroopamaina shilpam undi... saaleedu, paamu, enugu!", 5,
              "carving of a spider, a snake and an elephant around a linga",
              [shot(HALL, "a stone relief on a temple wall: a spider, a cobra and an elephant around a Shiva linga",
                    "light revealing the three creatures one by one", "no people visible", "medium close-up, 50 mm lens",
                    "a spider and its web, a hooded snake, an elephant with its trunk raised, all in grey granite relief",
                    motion="pan_right")]), "kalahasti"),
        (beat("ఆ మూడు జీవులూ కలిసి... ఒకే శివలింగాన్ని భక్తితో పూజిస్తున్నట్టు చెక్కారు.",
              "Aa moodu jeevuloo kalisi... oke Shivalingaanni bhakthitho poojisthunnattu chekkaaru.", 5,
              "close-up on the elephant pouring water on the linga in the relief",
              [shot(HALL, "close-up of the granite relief: an elephant pouring water from its trunk over a Shiva linga",
                    "the carved trunk curving over the linga", "no people visible", "macro close-up, 100 mm lens",
                    "carved water lines, a tiny spider above, worn granite, a smear of vibhuti")]), "kalahasti"),
        (beat("ఇది మన శ్రీకాళహస్తి పేరు వెనుక ఉన్న... ప్రసిద్ధ పురాణ కథను గుర్తుచేస్తుంది.",
              "Idi mana Srikaalahasthi peru venuka unna... prasiddha puraana kathanu gurthuchesthundi.", 5,
              "the three creatures worshipping Shiva, as in the Srikalahasti story",
              [shot(HALL, "a softly lit stone relief of a spider, a snake and an elephant worshipping a Shiva linga, seen whole",
                    "a lamp flame flickering in front of it", "no people visible", "medium shot, 50 mm lens",
                    "a small brass oil lamp, vibhuti and kumkum on the linga carving",
                    light="warm oil-lamp light, deep shadows")]), "kalahasti"),
        (beat("గోడల మీద పొడవైన శాసనాలు ఉన్నాయి... ఎక్కువగా తెలుగు లిపిలో, కన్నడ శాసనాలు కూడా!",
              "Godala meeda podavaina shaasanaalu unnaayi... ekkuvagaa Telugu lipilo, Kannada shaasanaalu kooda!", 5,
              "long inscriptions carved on the temple wall",
              [shot(HILL, "long lines of old Telugu-Kannada script carved into the granite of the temple's outer wall",
                    "a hand tracing the letters", "a Telugu scholar's hand, a white sleeve", "close-up, 50 mm lens",
                    "rows of carved letters, worn edges, lichen, a palm-leaf notebook", motion="pan_left",
                    avoid_extra="English letters, Devanagari, readable modern text")]), "inscriptions"),
        (beat("ఆ శాసనాలు ఆలయానికి ఇచ్చిన పాత దానాల గురించి చెబుతాయని అంటారు.",
              "Aa shaasanaalu aalayaaniki ichchina paatha daanaala gurinchi chebuthaayani antaaru.", 5,
              "a 16th-century donor giving land to the temple",
              [shot(HILL, "a 16th-century donor in a turban handing a copper-plate grant to temple priests at the gate",
                    "the gift being made", "a Vijayanagara noble in a white turban and angi coat; two priests with vibhuti and sacred threads",
                    "medium shot, 50 mm lens", "a copper plate, a coconut, flowers, granite temple gate",
                    setting="the gate of a 16th-century Vijayanagara granite temple in Andhra")]), "endow"),
    ],
    89: [
        (beat("ఈ కళ్ల కథకూ, ఊరి పేరుకూ కూడా సంబంధం ఉందని... కొందరు చెబుతారు.",
              "Ee kalla kathakoo, oori perukoo kooda sambandham undani... kondaru chebuthaaru.", 6,
              "the two dark stains on the wall",
              [shot(HILL, "two dark rust-red stains on a grey granite temple wall",
                    "the stains seen in a slow push", "no people visible", "medium close-up, 50 mm lens",
                    "rust-red marks, rough granite, a faint crack", light="cold blue dusk light")]), "lepa"),
        (beat("లేప అక్షి... అంటే పూత పూసిన కన్ను. అదే లేపాక్షి అయిందని ఇంకో కథ.",
              "Lepa akshi... ante pootha poosina kannu. Ade Lepakshi ayindani inko katha.", 6,
              "a painted eye on the wall",
              [shot(HILL, "a single large eye painted in old red pigment on a granite wall, half faded",
                    "the eye emerging from the shadow", "no people visible", "close-up, 85 mm lens",
                    "cracked pigment, granite grain", light="cold blue dusk light, one warm lamp")]), "lepa"),
    ],
    95: [
        (beat("ఆ కథ ప్రకారం... కళ్లు పోయాక విరుపణ్ణ ఎక్కువ కాలం బతకలేదు, లేపాక్షిలోనే చనిపోయాడు.",
              "Aa katha prakaaram... kallu poyaaka Virupanna ekkuva kaalam bathakaledu, Lepakshilone chanipoyaadu.", 6,
              "an oil lamp going out in the unfinished hall",
              [shot(HILL, "a single oil lamp flickering out on a stone ledge in the unroofed kalyana mandapa at night",
                    "the flame dying", "no people visible", "close-up, 50 mm lens",
                    "smoke curling, roofless pillars against stars", light="night, a single lamp, deep blue sky")]), "death"),
        (beat("ఒకప్పుడు ఈ గుడి చుట్టూ ఇంకా ఎన్నో మండపాలు ఉండేవని చెబుతారు.",
              "Okappudu ee gudi chuttoo inkaa enno mandapaalu undevani chebuthaaru.", 6,
              "many pillared halls around the temple long ago",
              [shot(HILL, "an aerial view of a 16th-century granite temple on a rock surrounded by many small pillared stone halls",
                    "a busy temple town of the past", "tiny figures of Telugu pilgrims in dhotis and sarees",
                    "high aerial wide shot, 24 mm lens", "flat-roofed stone mandapas, paths, palm trees",
                    motion="zoom_out")]), "stones"),
        (beat("ఆ మండపాల రాళ్లతోనే... ఇప్పటి ఊరిలో చాలా ఇళ్లు కట్టారని కథ.",
              "Aa mandapaala raallathone... ippati oorilo chaalaa illu kattaarani katha.", 6,
              "village houses built with carved temple stones",
              [shot(HILL, "a village house wall in Andhra built of old dressed granite blocks, one with a carved lotus",
                    "a child running past the wall", "a Telugu boy of 8 in shorts and a vest",
                    "medium shot, 35 mm lens", "mixed old carved blocks and plain stones, a tiled roof, a buffalo",
                    setting="a small village street in Lepakshi, Andhra Pradesh")]), "stones"),
    ],
}

NEW_CLAIMS = {
    "toe": {"claim": "Local belief: the big toe of the footprint called Sita's is always filled with water.", "status": "legend",
            "sources": [INC, OUT], "quote": "The intriguing detail – the big toe is perpetually filled with water!"},
    "agastya": {"claim": "Puranic legend credits sage Agastya; historical evidence points to Virupanna and Veeranna.", "status": "legend",
                "sources": [INC, TRI],
                "quote": "While Puranic legends attribute the temple's creation to the mythical Sage Agastya, historical evidence points towards a more recent origin."},
    "shrines": {"claim": "Besides Veerabhadra, the complex has shrines to Papanasesvara, Raghunatha, Parvati, Ramalinga and Hanumalinga.",
                "status": "fact", "sources": [INC, OUT],
                "quote": "the temple complex has shrines dedicated to Papanasesvara, Raghunatha, Parvati, Ramalinga, and Hanumalinga, in addition to Veerabhadra."},
    "murals": {"claim": "The ceiling murals include Shiva and Parvati's wedding, infant Krishna sucking his toe, and the Kiratarjuniya (Arjuna fighting Shiva).",
               "status": "fact", "sources": [INC, OUT],
               "quote": "Here you can witness Lord Krishna as an infant playfully sucking his toe or marvel at the divine union of Goddess Parvati and Lord Shiva, blessed by Brahma himself or be vowed by Kiratarjuniyam (combat between Arjun and Lord Shiva)."},
    "wedding": {"claim": "The unfinished kalyana mandapa is believed to have been meant for the wedding of Shiva and Parvati.", "status": "legend",
                "sources": [INC, TRI, OUT],
                "quote": "A veil of mystery surrounds the unfinished Kalyana Mandapa, believed to be the celestial wedding venue of Shiva and Parvati."},
    "durga": {"claim": "Legend: a mark on the rock west of the kalyana mandapa is Durga's footprint; her other foot is said to be near Madakasira.",
              "status": "legend", "sources": [GAZ, TRI],
              "quote": "To the west of the kalyana-mantapam is a mark on the rock which is said to be the footprint of the goddess Durga: the other foot is said to have been planted some forty miles away near Madakasira."},
    "image": {"claim": "Story: Virupanna built here because an image of Veerabhadra, his patron god, had been found on the hill.",
              "status": "legend", "sources": [GAZ],
              "quote": "he formed the design of erecting a temple here because an image of Virabhadra, who was his patron god, had been found on the hill."},
    "dancers": {"claim": "The central pillars of the hall bear almost life-size carvings of musicians and dancers.", "status": "fact",
                "sources": [GAZ, TRI],
                "quote": "the central series bear almost life-size representations of musicians and dancers, carved with much spirit and freedom"},
    "face": {"claim": "One painted face in the ceiling murals is said to look at the viewer from wherever it is seen.", "status": "legend",
             "sources": [GAZ],
             "quote": "One of the faces possesses the unusual characteristic of appearing to look full at the spectator from whatever point it is viewed."},
    "kuruba": {"claim": "A carved man resting his chin on his hands is said to be a Kuruba who mediated a wage dispute; local Kurubas bathed it in oil and worshipped it (1905).",
               "status": "legend", "sources": [GAZ],
               "quote": "the sculptured figure of a man leaning his chin upon his hands, which is said to represent a Kuruba who once acted as a mediator between the builder of the temple and his workmen in a dispute about wages. The image is still bathed in oil and worshipped by the local Kurubas"},
    "nandi_meal": {"claim": "Legend: the great Nandi was carved by workmen in an off hour while waiting for their meals.", "status": "legend",
                   "sources": [GAZ, INC],
                   "quote": "it is said to have been casually carved by a party of workmen in an off hour while waiting for their meals."},
    "split": {"claim": "The naga-linga's granite base is split; legend says it split when the sculptor's mother praised the work.",
              "status": "legend", "sources": [GAZ],
              "quote": "The base is split ... On arriving with his meals, his mother expressed her not unnatural surprise and admiration; whereupon the stone base immediately fell asunder under the evil influence of the unlucky words of praise."},
    "kalahasti": {"claim": "The temple has a carving of a spider, a serpent and an elephant worshipping a Shiva linga, recalling the Sri Kalahasti legend.",
                  "status": "fact", "sources": [INC, OUT],
                  "quote": "captivating sculptures of Ganesha, a scene with a snake, spider, and elephant worshipping a linga"},
    "inscriptions": {"claim": "The temple walls carry long inscriptions, mostly in Telugu characters, with Kannada inscriptions too.",
                     "status": "fact", "sources": [GAZ, INC, OUT],
                     "quote": "The outsides of the north and east walls of the inner enclosure of the temple bear several lengthy inscriptions ... they are mostly in Telugu characters but the languages employed are various."},
    "endow": {"claim": "The inscriptions are said to describe the temple's old endowments.", "status": "legend", "sources": [GAZ],
              "quote": "These are said to describe the ancient endowments of the temple"},
    "lepa": {"claim": "Another story derives the name from 'lepa akshi' (embalmed eye), linked to the eye legend.", "status": "legend",
             "sources": [INC], "quote": "Another story suggests the name originates from 'lepa akshi,' which translates to 'embalmed eye' in Telugu."},
    "death": {"claim": "Story: Virupanna did not long survive the loss of his eyes and died at Lepakshi.", "status": "legend",
              "sources": [GAZ], "quote": "The builder of the temple did not long survive the loss of his eyes and died at Lepakshi"},
    "stones": {"claim": "Many mandapas once surrounded the temple; village houses are said to be built largely from their stone.",
               "status": "legend", "sources": [GAZ],
               "quote": "These latter are said to have been constructed largely out of the stone of the many mantapams which formerly surrounded the temple."},
}

# checklist graphics on two existing beats (critic T8), only when they carry no clip
CHECK = {
    37: {"title": "ప్రధాన ఆలయం", "items": [{"text": "నాట్య మండపం", "ok": True, "at": 2.2},
                                        {"text": "అర్ధ మండపం", "ok": True, "at": 3.4},
                                        {"text": "గర్భగుడి", "ok": True, "at": 4.6}]},
    93: {"title": "కళ్యాణ మండపం", "items": [{"text": "చెక్కిన స్తంభాలు", "ok": True, "at": 1.5},
                                          {"text": "పైకప్పు", "ok": False, "at": 4.5}]},
    54: {"title": "వేలాడే స్తంభం", "items": [{"text": "బరువైన రాతి స్తంభం", "ok": True, "at": 0.8},
                                         {"text": "పైన రాతి పైకప్పు", "ok": True, "at": 2.6},
                                         {"text": "కింద ఆధారం?", "ok": False, "at": 4.4}]},
    69: {"title": "ఏకశిలా నంది", "items": [{"text": "15 అడుగుల ఎత్తు", "ok": True, "at": 1.5},
                                       {"text": "27 అడుగుల పొడవు", "ok": True, "at": 4.0},
                                       {"text": "ఒకే రాయి", "ok": True, "at": 5.5}]},
}
for i, cl in CHECK.items():
    bt = beats[i]
    if any(sh.get("clip") or sh.get("video") for sh in bt.get("shots") or []):
        print(f"beat {i} has a clip: kept as is")
        continue
    bt.pop("shots", None)
    bt["scene"] = {"type": "checklist", "checklist": cl}
    bt["visual"] = "checklist: " + cl["title"]

# build the new beat list + old->new index map
new_beats, remap, tags = [], {}, {}
for i, bt in enumerate(beats):
    remap[i] = len(new_beats)
    new_beats.append(bt)
    for nb, tag in ADD.get(i, []):
        tags.setdefault(tag, []).append(len(new_beats))
        new_beats.append(nb)

for c in b["claims"]:
    c["beats"] = [remap[x] for x in c["beats"]]
for tag, idx in tags.items():
    b["claims"].append({**NEW_CLAIMS[tag], "beats": idx})
for s in b.get("shorts") or []:
    s["from"], s["to"] = remap[s["from"]], remap[s["to"]]
b["beats"] = new_beats
for src in ({"title": "Incredible India: Lepakshi Temple", "url": INC},):
    if not any(x.get("url") == src["url"] for x in b["sources"]):
        b["sources"].append(src)

P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
words = sum(len(x["narration"].split()) for x in new_beats)
print(f"{len(beats) + sum(len(v) for v in ADD.values())} -> {len(new_beats)} beats, {words} words, {len(b['claims'])} claims")
