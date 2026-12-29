"""Owner's pick 2026-12-29 (key 2026-12-29:british-never-came): "What if the British had never come to India?"

Our own angle: one rainy afternoon at Plassey (23 June 1757) as the hinge, an imagined Bengal weaver family as the clock
(1757 -> 1765 -> 1770 -> 1853 -> 1901 -> 1947), and at every step: what really happened (proved) and what is only a guess
(said so on screen), with more than one historian's view (Naoroji's drain; Maddison's estimates and his own two-sided
counterfactual; Broadberry, Custodis and Gupta's finding that the fall began earlier). Japan's 1872 railway is the
comparison. Ends on a true twist: the Company's name was bought by an India-born businessman.

    python3.13 research/build_british-never-came_board.py          # writes boards/queue/british-never-came.json
    python3.13 -m ytauto.cta boards/queue/british-never-came.json
    python3.13 research/build_british-never-came_board.py --more   # adds more_shorts at the final beat numbers

Every source below was opened with Python requests (Mozilla UA) on 2026-12-30; Britannica, worldhistory.org, the Guardian
and gov-online.go.jp refuse this session (403), so they are not cited.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "boards" / "queue" / "british-never-came.json"

# ---------------------------------------------------------------- sources
NAM_PLASSEY = "https://www.nam.ac.uk/explore/battle-plassey"
NAM_CLIVE = "https://www.nam.ac.uk/explore/robert-clive"
NAM_1857 = "https://www.nam.ac.uk/explore/decisive-events-indian-mutiny"
EBSCO = "https://www.ebsco.com/research-starters/military-history-and-science/battle-plassey"
MADD_AO = "https://archive.org/details/maddison-the-world-economy-a-millennial"
MADD_EDU = "https://www.stat.berkeley.edu/~aldous/157/Papers/world_economy.pdf"
IITK = "https://cse.iitk.ac.in/users/amit/books/maddison-2001-world-economy-millennial.html"
IIMA = "https://archives.iima.ac.in/public/snippets/Monthly_Snippet_July_2024.pdf"
HISTORY = "https://www.history.com/this-day-in-history/december-31/charter-granted-to-the-east-india-company"
ENVSOC = "https://www.environmentandsociety.org/tools/keywords/bengal-famine-1770"
CAMB_FAM = ("https://www.cambridge.org/core/books/abs/land-and-local-kingship-in-eighteenthcentury-bengal/"
            "famine-of-1770/932B785B5186FD79ADB4EC5FF5127F85")
NASA = "https://www.grc.nasa.gov/www/k-12/TRC/Rockets/history_of_rockets.html"
LHI = "https://www.livehistoryindia.com/story/art-history/mysore-the-worlds-first-rockets"
AIR = ("https://www.newsonair.gov.in/railway-minister-ashwini-vaishnaw-commemorates-173rd-anniversary-of-indias-first-"
       "passenger-train/")
TRIB = "https://www.tribuneindia.com/news/haryana/first-train-in-india-mumbai-to-thane"
NIPPON = "https://www.nippon.com/en/japan-topics/b06911"
NAOROJI = "https://archive.org/details/povertyunbritish00naoruoft"
CAMB_DRAIN = ("https://www.cambridge.org/core/books/uncivil-liberalism/conceptualizing-the-drain-theory/"
              "BBB49A4B5C2D2BE72EA99F931DDB6827")
LSE = "https://researchonline.lse.ac.uk/id/eprint/56838"
WARWICK = "https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/07.2010_broadberry.pdf"
ARAB = "https://www.arabnews.com/node/1730776"

# ---------------------------------------------------------------- shot helpers
AVOID = "real person's face, text, logos, watermark, cartoon look, gore, blood, modern buildings, cars, phones, wires"
GRADE = "natural muted documentary colours, soft film grain, realistic photograph"
BENGAL = "eighteenth-century Bengal countryside by a wide slow river, flat green paddy fields, mud-and-thatch huts, palm trees"


def ai(subject, moment, setting=BENGAL, people="no people visible", weather="humid monsoon air", light="soft grey daylight",
       camera="wide shot, 35 mm lens, eye level", details="", avoid="", motion="zoom_in", label=None, label_te=None,
       clip=None, hero=False, cue=None):
    s = {"still": {"subject": subject, "moment": moment, "people": people, "setting": setting, "weather": weather,
                   "light": light, "camera": camera, "grade": GRADE, "details": details or subject,
                   "avoid": AVOID + (", " + avoid if avoid else "")}, "motion": motion}
    if label:
        s["label"] = label
    if label_te:
        s["label_te"] = label_te
    if clip:
        s["clip"] = {"t0": clip[0], "t1": clip[1], "t2": clip[2], "camera": clip[3], "physics": clip[4], "sound": clip[5]}
        s["clip_from"] = "still"
    if hero:
        s["hero"] = True
    if cue:
        s["cue"] = cue
    return s


USED: set[str] = set()


def ph(name, motion="zoom_in", cue=None):
    base, _, crop = name.partition("#")
    n = int(crop or 0)
    while f"{base}#{n}" in USED:
        n += 13 if n < 60 else -47
    USED.add(f"{base}#{n}")
    name = f"{base}#{n}" if n else base
    s = {"search": "File:" + name, "pick": 1, "sources": ["wikimedia"], "motion": motion}
    if cue:
        s["cue"] = cue
    return s


BEATS: list[dict] = []
CH = [0]


def B(te, ro, *shots, scene=None, reveal=False, callout=None, search=None):
    b = {"narration": te, "narration_roman": ro, "chapter": CH[0], "visual_type": "ai_image"}
    first = next((s for s in shots if s.get("search")), None)
    b["search"] = search or (first["search"] if first and len(first["search"]) <= 80 else "File:Plassey Monument.jpg")
    if scene:
        b["scene"] = scene
        b["visual"] = f"{scene['type']} graphic scene"
    else:
        b["shots"] = list(shots)
        s0 = shots[0]
        b["visual"] = s0["still"]["subject"] if "still" in s0 else f"real archive picture: {s0['search']}"
    if reveal:
        b["reveal"] = True
    if callout:
        b["callout"] = callout
    BEATS.append(b)
    return len(BEATS) - 1


def doc(title, source, headline, paras, hi, **kw):
    f = {"title": title, "source": source, "headline": headline, "paragraphs": paras, "highlight": [hi]}
    f.update(kw)
    return {"type": "document", "fact": f}


def checklist(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [{"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


IDX: dict[str, int] = {}   # named beats for claims and shorts

# ================================================================ chapter 0: the hook
IDX["rain"] = B("ఒక్కసారిగా కుండపోత వర్షం మొదలైంది. బెంగాల్‌లో, ప్లాసీ అనే చోట, రెండు సైన్యాల మధ్య.",
                "Okkasaariga kundapotha varsham modalaindhi. Bengal lo, Plassey ane chota, rendu sainyaala madhya.",
                ai("heavy monsoon rain falling on a wide flat green field beside a mango grove, rows of old bronze cannons on "
                   "wooden carriages in the distance", "the first minute of a sudden downpour over a battlefield",
                   people="no people visible", weather="sudden heavy monsoon rain, dark low clouds",
                   light="dim grey storm light", camera="wide shot, 28 mm lens, low angle",
                   details="rain streaks, puddles forming on the grass, dark mango trees, wet bronze barrels",
                   avoid="soldiers' faces, fire, explosions, modern guns", motion="zoom_in",
                   label="PLASSEY, 1757", clip=("heavy rain falls on a wide green field, old bronze cannons stand in a row.",
                                                "the rain grows heavier, puddles spread between the wheels.",
                                                "the rain keeps falling, nothing else moves, the light stays steady to the end.",
                                                "locked wide camera, very slow push in", "only the rain and the water move",
                                                "heavy rain, distant thunder"), hero=True))
B("ఒక వైపు యాభై వేల మంది. ఇంకో వైపు, కేవలం మూడు వేల మంది.",
  "Oka vaipu yaabhai vela mandhi. Inko vaipu, kevalam moodu vela mandhi.",
  ai("a vast army camp seen from far away, hundreds of tents and banners across a plain beside a river",
     "the huge army waiting before the battle", people="tiny distant figures only, no faces",
     setting="flat river plain in Bengal with mango groves, 1757", light="flat grey monsoon light",
     camera="very wide aerial view, 24 mm lens", details="tents, war elephants far away, banners hanging wet",
     motion="pan_right", label="50,000 vs 3,000"),
  ph("Plassey1757max.jpg", "zoom_in", cue="మూడు"), callout="50,000 vs 3,000")
IDX["doc_rain"] = B("చిన్న సైన్యం, తమ ఫిరంగుల్ని, మందుగుండుని, టార్పాలిన్లతో కప్పేసింది. పెద్ద సైన్యం కప్పలేదు.",
                    "Chinna sainyam, thama phirangulni, mandhugundu ni, tarpaulin latho kappesindhi. Pedda sainyam kappaledhu.",
                    scene=doc("Battle of Plassey", "National Army Museum, London: " + NAM_PLASSEY, "THE RAIN AT PLASSEY",
                              ["A heavy downpour of rain then interrupted proceedings.",
                               "The British artillerymen quickly covered their cannon and ammunition with tarpaulins. "
                               "The enemy failed to do the same and their artillery was put out of action."],
                              "The enemy failed to do the same and their artillery was put out of action."),
                    search="File:The Nawab's artillery at Plassey.jpg")
B("తడిసిన మందుగుండు పేలలేదు... ఆ ఫిరంగులు మూగబోయాయి.",
  "Thadisina mandhugundu pelaledhu... aa phirangulu moogaboyaayi.",
  ph("The Nawab's artillery at Plassey.jpg", "zoom_in"),
  ai("a wet old bronze cannon on a wooden carriage, rain water dripping from its mouth, a soaked cloth powder bag beside the wheel",
     "the cannon that will not fire", camera="close-up, 85 mm lens, low angle",
     weather="steady rain", light="dim grey storm light", details="drops running down the bronze, mud on the wheel",
     avoid="fire, smoke, explosions", motion="zoom_in", cue="మూగబోయాయి",
     clip=("a wet bronze cannon stands in the rain, water drips from its mouth.",
           "rain drops keep falling on the barrel and run down slowly.",
           "the cannon stays silent and still, the light stays steady to the end.",
           "locked close camera, very slow push in", "only the water moves", "rain on metal, a distant shout")),
  reveal=True)
B("అదే రోజు, పెద్ద సైన్యంలోని ఒక సేనాని, తన గుర్రపు దళంతో కదలకుండా నిలబడిపోయాడు.",
  "Adhe roju, pedda sainyamloni oka senaani, thana gurrapu dhalamtho kadhalakundaa nilabadipoyaadu.",
  ai("a long line of horse riders in Mughal-era armour standing perfectly still at the edge of a battlefield, seen from behind",
     "a commander and his cavalry who refuse to move", people="riders seen from behind as dark shapes, no faces",
     setting="flat green plain near a river in Bengal, 1757", light="grey light after rain",
     camera="wide shot from behind the riders, 35 mm lens", details="wet banners, steam rising from the horses",
     avoid="faces, weapons raised, fighting", motion="pan_left", label="HE DID NOT MOVE", label_te="కదల్లేదు"))
B("సాయంత్రానికి లెక్క తప్పింది. నమ్మడం కష్టమే, కానీ మూడు వేల మందే గెలిచారు.",
  "Saayanthraaniki lekka thappindhi. Nammadam kashtame, kaani moodu vela mandhe gelichaaru.",
  ph("The battle of Plassey, June 23, 1757.jpg", "pan_right"), reveal=True)
B("ఆ ఒక్క గెలుపు నుంచే, ఒక వ్యాపార కంపెనీ, మెల్లగా ఒక ఉపఖండాన్నే చేతిలోకి తీసుకుంది.",
  "Aa okka gelupu nunche, oka vyaapaara company, mellagaa oka upakhandaanne chethiloki theesukundhi.",
  ph("Lord Clive meeting with Mir Jafar after the Battle of Plassey.jpg", "zoom_in"),
  ph("East India House by Thomas Malton the Younger.jpg", "pan_left", cue="కంపెనీ"))
IDX["whatif"] = B("ఒక్క క్షణం ఆలోచించండి. ఆ రోజు వర్షం పడకపోతే? ఆ సేనాని యుద్ధం చేసుంటే?",
                  "Okka kshanam aalochinchandi. Aa roju varsham padakapothe? Aa senaani yuddham chesunte?",
                  ai("a quiet green field beside a mango grove under clearing grey clouds after rain, wet grass shining",
                     "the same field, calm, the battle not yet decided", light="soft light breaking through clouds",
                     camera="wide shot, 28 mm lens", details="drops on grass, a single bird flying", motion="zoom_out"))
B("బ్రిటిష్ వాళ్ళు అసలు ఇండియాకి రాకపోతే, ఇవాళ మనం ఎలా ఉండేవాళ్ళం?",
  "British vaallu asalu Indiaki raakapothe, ivaala manam elaa undevaallam?",
  ph("Taj Mahal (Edited).jpeg", "zoom_out"),
  ph("Chatrapati Shivaji Terminus (Victoria Terminus Station).jpg", "pan_right", cue="ఇవాళ"))
B("ఇది ఊహించిన ప్రశ్న మాత్రమే. కానీ దానికి జవాబు వెతకడానికి, మన దగ్గర నిజమైన లెక్కలు ఉన్నాయి.",
  "Idhi oohinchina prashna maathrame. Kaani dhaaniki javaabu vethakadaaniki, mana dhaggara nijamaina lekkalu unnaayi.",
  scene=checklist("WHAT WE WILL SEE", [("జరిగిన చరిత్ర: పక్కా ఆధారాలు", True, 0.6), ("ఊహ: ఊహ అనే చెప్తాను", True, 2.2),
                                        ("ఒక్కటే జవాబు? లేదు", False, 3.6)]),
  search="File:Plassey Monument.jpg")
B("రండి, మీతో కలిసి నేనూ ఆలోచిస్తాను. ఏది జరిగిందో, ఏది ఊహో, విడివిడిగా చెప్తాను.",
  "Randi, meetho kalisi nenuu aalochisthaanu. Edhi jarigindho, edhi ooho, vidividigaa cheppthaanu.",
  ph("Plassey Monument.jpg", "zoom_in"))
B("చివర్లో ఒక చిన్న ట్విస్ట్ ఉంది. అది విన్నాక, మీరే నవ్వుకుంటారు.",
  "Chivarlo oka chinna twist undhi. Adhi vinnaaka, meere navvukuntaaru.",
  ai("an old wooden shop shelf with a row of closed tea tins in warm lamp light, one tin turned slightly",
     "a small hint of the ending", setting="a quiet old shop interior, dark wood shelves", weather="still indoor air",
     light="one warm lamp, deep shadows", camera="close-up, 50 mm lens", details="brass lids, paper labels without letters",
     motion="zoom_in"))

# ================================================================ chapter 1: a quarter of the world
CH[0] = 1
IDX["weaver"] = B("గంగ ఒడ్డున ఒక చిన్న ఇల్లు. అక్కడ మీనా అనే అమ్మాయి, మగ్గం దగ్గర కూర్చుంది.",
                  "Ganga odduna oka chinna illu. Akkada Meena ane ammaayi, maggam dhaggara koorchundhi.",
                  ai("a wooden hand loom inside a mud-walled Bengal hut, a young woman in a plain cotton saree seen from behind "
                     "working the threads", "a weaver at work in the morning",
                     people="one young Bengali woman, plain white cotton saree with a thin red border, seen from behind, face not visible",
                     setting="a mud-and-thatch weaver's hut in eighteenth-century Bengal, open doorway to the river",
                     weather="calm morning", light="soft morning light through the doorway",
                     camera="medium shot from behind, 35 mm lens", details="fine white threads, wooden shuttle, bamboo beams",
                     avoid="face, sewing machine, modern clothes", motion="zoom_in", label="IMAGINED FAMILY",
                     label_te="ఊహించిన కుటుంబం",
                     clip=("a young woman seen from behind works a wooden hand loom in a hut.",
                           "her hands pass the shuttle slowly, the fine threads move a little.",
                           "the loom settles, morning light stays steady to the end.",
                           "locked camera from behind, very slow push in", "only the hands, the shuttle and the threads move",
                           "wooden loom clicks, birds outside")))
B("మీనా మనం ఊహించుకున్న మనిషి. కానీ ఆమె నేసే బట్ట మాత్రం, నిజమైనదే.",
  "Meena manam oohinchukunna manishi. Kaani aame nese batta maathram, nijamainadhe.",
  ph("Moslin 1.jpg", "zoom_in"),
  ph("Moslin 1.jpg#30", "pan_right", cue="బట్ట"))
B("బెంగాల్ నేసిన సన్నటి బట్ట కోసం, యూరప్ వ్యాపార కంపెనీలు పోటీ పడేవి.",
  "Bengal nesina sannati batta kosam, Europe vyaapaara companylu poti padevi.",
  ph("Woman spinning, Jaura, India.jpg", "zoom_in"),
  ph("Hindoo Spinning-Wheel (September 1852, p.108, IX) - Copy.jpg", "pan_left", cue="యూరప్"))
IDX["vocs"] = B("డచ్ కంపెనీ ఓడల్లో, యాభై ఏళ్ళకి పైగా, అన్నిటికంటే ఎక్కువ వెళ్ళింది బెంగాల్ బట్టలే.",
                "Dutch company odallo, yaabhai ellaki paigaa, annitikante ekkuva vellindhi Bengal battale.",
                ph("Indiaman Royal George.jpg", "pan_right"),
                ai("bales of white cotton cloth wrapped in jute being stacked on a wooden river jetty beside a tall sailing ship",
                   "cloth leaving Bengal for Europe", people="small distant porters in dhotis, no faces",
                   setting="an eighteenth-century river port in Bengal, wooden jetty, tall-masted ships",
                   light="hazy afternoon sun", camera="wide shot, 35 mm lens", details="ropes, jute bales, ship hull",
                   motion="zoom_in", cue="బెంగాల్"))
B("అంటే... ఇవాళ మన ఫోన్లు ఎక్కడి నుంచో వస్తున్నట్టు, అప్పుడు యూరప్ బట్టలు బెంగాల్ నుంచి వెళ్ళేవి.",
  "Ante... ivaala mana phonelu ekkadi nuncho vasthunnattu, appudu Europe battalu Bengal nunchi vellevi.",
  ph("Bhagirathi River Behind Hazarduari Palace Murshidabad.JPG", "pan_left"))
B("ఇంకో లెక్క చూడండి. ఆంగస్ మ్యాడిసన్ అనే ఎకానమిస్ట్, ప్రపంచ సంపదని వెయ్యేళ్ళ వెనక్కి లెక్కేశాడు.",
  "Inko lekka choodandi. Angus Maddison ane economist, prapancha sampadhani veyyella venakki lekkeshaadu.",
  ai("an old leather-bound ledger open on a wooden desk with handwritten columns of numbers, a brass oil lamp beside it",
     "an economist counting the wealth of centuries", setting="a quiet study room with bookshelves",
     weather="still indoor air", light="warm lamp light", camera="close-up, 50 mm lens",
     details="ink columns without readable words, a quill, old maps rolled up", avoid="readable text", motion="zoom_in"))
IDX["quarter"] = B("అతని అంచనాలో, సెవెంటీన్ హండ్రెడ్‌లో, ప్రపంచం మొత్తం ఉత్పత్తిలో దాదాపు నాలుగో వంతు ఇండియాదే.",
                   "Athani anchanaalo, seventeen hundred lo, prapancham motham uthpatthilo dhaadhaapu naalugo vanthu Indiadhe.",
                   scene=checklist("WORLD GDP, YEAR 1700 (MADDISON'S ESTIMATE)",
                                   [("ఇండియా: దాదాపు నాలుగో వంతు", True, 1.0), ("ఒక్క మనిషి అంచనా, పక్కా లెక్క కాదు", True, 3.0)]),
                   search="File:India in 1700.png", callout="~1/4")
B("అంటే, ప్రపంచంలో తయారైన ప్రతి నాలుగు రూపాయల సరుకులో, ఒక రూపాయి మనదే.",
  "Ante, prapanchamlo thayaaraina prathi naalugu roopaayala sarukulo, oka roopaayi manadhe.",
  ai("four old silver rupee coins on a dark wooden table, one of them pushed forward into a beam of light",
     "one coin in four", setting="a dark wooden table top", weather="still indoor air",
     light="one soft side light", camera="macro close-up, 100 mm lens", details="worn silver, small scratches",
     avoid="readable inscriptions, modern coins", motion="zoom_in"),
  ph("East India Company Silver Half Rupee 1787 Bengal Presidency Murshidabad Mint in the name of Shah Alam II Mughal Emperor.jpg",
     "zoom_in", cue="రూపాయి"))
B("కానీ ఇది ఒక మనిషి అంచనా. పక్కా లెక్క కాదు, అది గుర్తుపెట్టుకోండి.",
  "Kaani idhi oka manishi anchanaa. Pakkaa lekka kaadhu, adhi gurthupettukondi.",
  ph("India in 1700.png", "zoom_out"))
B("ఇంత సంపద ఉన్న దేశంలో, సమస్య ఎక్కడ మొదలైంది?",
  "Intha sampadha unna dheshamlo, samasya ekkada modalaindhi?",
  ph("Hazarduari Palace.jpg#20", "zoom_in"))
IDX["mughal"] = B("ఢిల్లీలోని మొఘల్ సామ్రాజ్యం, అప్పటికే ముక్కలవుతోంది.",
                  "Dhillii loni Mughal saamraajyam, appatike mukkalavuthondhi.",
                  ph("Shah 'Alam conveying the grant of the Diwani to Lord Clive.jpg#40", "pan_right"))
IDX["nadir"] = B("సెవెంటీన్ థర్టీ నైన్‌లో, ఒక పర్షియన్ రాజు ఢిల్లీని దోచుకుని, నెమలి సింహాసనం, కోహినూర్ కూడా ఎత్తుకెళ్ళాడు.",
                 "Seventeen thirty nine lo, oka Persian raaju Dhillii ni dhochukuni, nemali simhaasanam, Kohinoor kooda etthukellaadu.",
                 ai("an empty ornate golden throne platform in a marble hall, the throne itself gone, only its marks left on the floor",
                    "the morning after the treasure was taken", setting="a white marble Mughal audience hall with carved arches",
                    weather="dusty still air", light="pale light through arches", camera="wide shot, 28 mm lens, eye level",
                    details="dust, scattered cushions, empty pedestal", avoid="people, blood, fire", motion="zoom_in",
                    label="1739", ), reveal=True)
B("పంజాబ్‌లో సిక్కులు, ఇటు బెంగాల్, మైసూరు, అవధ్... ఒక్కొక్కరూ సొంత బలం పెంచుకున్నారు.",
  "Punjab lo Sikkulu, itu Bengal, Mysuru, Avadh... okkokkaruu sontha balam penchukunnaaru.",
  ph("India in 1700.png#20", "zoom_in"))
B("ఆ గొడవల మధ్యలోకి, సముద్రం దాటి, యూరప్ వ్యాపారులు వచ్చారు.",
  "Aa godavala madhyaloki, samudhram dhaati, Europe vyaapaarulu vachaaru.",
  ph("Indiaman Royal George.jpg#20", "pan_left"))
IDX["charter"] = B("సిక్స్టీన్ హండ్రెడ్‌లో, ఇంగ్లాండ్ రాణి లండన్ వ్యాపారులకి ఒక చార్టర్ ఇచ్చింది.",
                   "Sixteen hundred lo, England raani London vyaapaarulaki oka charter ichindhi.",
                   scene=doc("Charter granted to the East India Company", "HISTORY.com: " + HISTORY, "THE CHARTER, 1600",
                             ["Queen Elizabeth I of England grants a formal charter to the London merchants trading to the "
                              "East Indies, hoping to break the Dutch monopoly of the spice trade in what is now Indonesia."],
                             "hoping to break the Dutch monopoly of the spice trade"),
                   search="File:East India House by Thomas Malton the Younger.jpg")
B("వాళ్ళ కోరిక సింపుల్. మిరియాలు, సుగంధ ద్రవ్యాలు. డచ్ వాళ్ళ కంటే ఎక్కువ లాభం.",
  "Vaalla koorika simple. Miriyaalu, sugandha dhravyaalu. Dutch vaalla kante ekkuva laabham.",
  ai("heaps of black pepper, cinnamon sticks and cloves in open jute sacks on a wooden floor of an old warehouse",
     "the spices everyone wanted", setting="an old waterfront warehouse with wooden beams", weather="dry dusty air",
     light="shafts of light from a high window", camera="close-up, 50 mm lens", details="pepper corns, cloves, rough sacks",
     motion="zoom_in", label="SPICE TRADE", label_te="మసాలా వ్యాపారం"))
B("వాళ్ళు వచ్చింది రాజ్యం కోసం కాదు, వ్యాపారం కోసం. కనీసం మొదట్లో.",
  "Vaallu vachindhi raajyam kosam kaadhu, vyaapaaram kosam. Kaneesam modhatlo.",
  ph("Microcosm of London Plate 045 - India House, the Sale Room.jpg", "zoom_in"))
B("ఫ్రెంచ్ కంపెనీ కూడా అదే ఆటలో ఉంది. ఇండియా ఒక పెద్ద చదరంగం బోర్డు అయిపోయింది.",
  "French company kooda adhe aatalo undhi. India oka pedda chadharangam board aipoyindhi.",
  ai("an old wooden chess board on a table with a hand-drawn map of the Indian coast spread beneath it, a few pieces moved",
     "two trading powers playing for India", setting="a candle-lit office of a trading company, 1750s",
     weather="still indoor air", light="warm candle light", camera="close-up, 50 mm lens, high angle",
     details="ink map lines without readable words, ivory chess pieces", avoid="readable text, faces", motion="zoom_in"),
  ph("Fort St. George, Chennai.jpg", "pan_right", cue="ఇండియా"))

# ================================================================ chapter 2: the company's kingdom
CH[0] = 2
B("ఆ వర్షం రోజుకి మళ్ళీ వెళ్దాం. ప్లాసీలో అసలు ఏం జరిగింది?",
  "Aa varsham rojuki mallii veldhaam. Plassey lo asalu em jarigindhi?",
  ph("Plassey1757max.jpg#15", "zoom_in"))
IDX["siraj"] = B("బెంగాల్ నవాబు సిరాజ్ ఉద్-దౌలా, కంపెనీతో అప్పటికే గొడవ పడుతున్నాడు.",
                 "Bengal navaabu Siraj ud-Daulah, company tho appatike godava paduthunnaadu.",
                 ph("Hazarduari Palace.jpg", "zoom_in"),
                 ph("Company rule calcutta from ftwilliam.jpg", "pan_left", cue="కంపెనీతో"))
IDX["deal"] = B("కంపెనీ ఒక సీక్రెట్ ప్లాన్ వేసింది. నవాబు సేనాని మీర్ జాఫర్‌కి ఒక ఆఫర్.",
                "Company oka secret plan vesindhi. Navaabu senaani Mir Jafar ki oka offer.",
                ai("two hands passing a folded letter sealed with red wax across a low wooden table under lamp light",
                   "a secret offer in the night", people="only two hands, Indian silk sleeve and a European coat cuff, no faces",
                   setting="a dim room in an eighteenth-century Bengal mansion", weather="still night air",
                   light="one oil lamp, deep shadows", camera="close-up, 85 mm lens", details="red wax seal, brass lamp",
                   avoid="faces, readable writing", motion="zoom_in", label="SECRET DEAL", label_te="రహస్య ఒప్పందం"))
B("యుద్ధంలో సిరాజ్ ఓడిపోతే, నువ్వే కొత్త నవాబువి.",
  "Yuddhamlo Siraj odipothe, nuvve kotha navaabuvi.",
  ph("Lord Clive meeting with Mir Jafar after the Battle of Plassey.jpg#10", "zoom_in"))
IDX["seths"] = B("బెంగాల్‌లో అతి పెద్ద బ్యాంకర్ల కుటుంబం, జగత్ సేఠ్‌లు కూడా, ఆ ప్లాన్‌లో ఉన్నారు.",
                 "Bengal lo athi pedda bankerla kutumbam, Jagat Seth lu kooda, aa plan lo unnaaru.",
                 scene={"type": "map", "map": {"pins": [{"lonlat": [88.27, 24.18], "label": "Murshidabad", "at": 0.4},
                                                        {"lonlat": [88.25, 23.80], "label": "Plassey", "at": 1.4},
                                                        {"lonlat": [88.36, 22.57], "label": "Calcutta", "at": 2.4}],
                                               "routes": [{"from": [88.36, 22.57], "to": [88.25, 23.80], "at": 2.8,
                                                           "color": "#F59E0B", "dashed": True}],
                                               "focus": [[87.4, 22.2], [89.2, 24.6]]}},
                 search="File:Hazarduari Palace.jpg")
IDX["clive"] = B("ఇటు, రాబర్ట్ క్లైవ్. ఒకప్పుడు కంపెనీలో ఒక క్లర్క్. ఇప్పుడు సైన్యానికి నాయకుడు.",
                 "Itu, Robert Clive. Okappudu company lo oka clerk. Ippudu sainyaaniki naayakudu.",
                 ph("Lord Clive meeting with Mir Jafar after the Battle of Plassey.jpg#40", "pan_right"),
                 ai("a quill pen and a clerk's account book on a wooden desk beside a soldier's red coat hanging on a chair",
                    "a clerk who became a commander", setting="an eighteenth-century company office in Madras",
                    weather="still indoor air", light="warm window light", camera="close-up, 50 mm lens",
                    details="red wool coat with brass buttons, ink pot", avoid="faces, readable text", motion="zoom_in",
                    cue="క్లర్క్"))
B("వర్షం ఆగాక, నవాబు సైనికులు ముందుకు దూకారు. క్లైవ్ ఫిరంగులు కూడా తడిసిపోయాయనుకున్నారు.",
  "Varsham aagaaka, navaabu sainikulu mundhuku dhookaaru. Clive phirangulu kooda thadisipoyaayanukunnaaru.",
  ai("horse riders and foot soldiers in Mughal-era dress charging across a wet green field, seen from far behind",
     "the charge after the rain", people="many small distant riders seen from behind, no faces",
     setting="flat green plain by a mango grove in Bengal, 1757", weather="wet ground, clearing sky",
     light="grey light after rain", camera="wide shot, 35 mm lens", details="splashing mud, banners",
     avoid="faces, blood, weapons hitting anyone", motion="pan_right"))
B("కానీ ఎదురుగా వచ్చింది, తుపాకీ గుళ్ళ వర్షం.",
  "Kaani edhurugaa vachindhi, thupaakii gulla varsham.",
  ph("The battle of Plassey, June 23, 1757.jpg#25", "zoom_in"), reveal=True)
IDX["night"] = B("చీకటి పడే సరికి, నవాబు సైన్యం చెదిరిపోయింది. కంపెనీ వైపు చనిపోయింది ఇరవై రెండు మందే.",
                 "Cheekati pade sariki, navaabu sainyam chedhiripoyindhi. Company vaipu chanipoyindhi iravai rendu mandhe.",
                 ai("an empty battlefield at dusk, abandoned tents and a broken wooden cart, a mango grove dark against the sky",
                    "the end of the day at Plassey", weather="calm evening after rain", light="last orange light at dusk",
                    camera="wide shot, 28 mm lens", details="wet ground, an abandoned banner", avoid="bodies, blood, fire",
                    motion="zoom_out"), callout="22")
B("మీర్ జాఫర్ కొత్త నవాబు అయ్యాడు. కానీ పేరుకే నవాబు. తాళం చెవి కంపెనీ చేతిలో.",
  "Mir Jafar kotha navaabu ayyaadu. Kaani perukee navaabu. Thaalam chevi company chethilo.",
  ph("Lord Clive meeting with Mir Jafar after the Battle of Plassey.jpg", "zoom_out"),
  ai("a heavy old iron key lying on a red velvet cushion beside a small gold crown", "a crown without power",
     setting="a palace room in Bengal", weather="still indoor air", light="soft window light", camera="close-up, 85 mm lens",
     details="worn velvet, dull gold", motion="zoom_in", cue="తాళం"))
B("ఎనిమిదేళ్ళ తర్వాత, సెవెంటీన్ సిక్స్టీ ఫైవ్‌లో, ఇంకా పెద్ద మలుపు.",
  "Enimidhella tharvaatha, seventeen sixty five lo, inkaa pedda malupu.",
  ph("Shah 'Alam conveying the grant of the Diwani to Lord Clive.jpg", "zoom_in"))
IDX["diwani"] = B("మొఘల్ చక్రవర్తి, కంపెనీకి దివానీ ఇచ్చాడు. అంటే, బెంగాల్ పన్నులు వసూలు చేసే హక్కు.",
                  "Mughal chakravarthi, company ki dhiwani ichaadu. Ante, Bengal pannulu vasoolu chese hakku.",
                  scene=doc("Battle of Plassey", "National Army Museum, London: " + NAM_PLASSEY, "THE DIWANI, 1765",
                            ["In 1765 he secured the ‘diwani’, the right to collect the tax and customs revenue of Bengal, "
                             "from Emperor Shah Alam II for the Company."],
                            "the right to collect the tax and customs revenue of Bengal"),
                  search="File:Shah 'Alam conveying the grant of the Diwani to Lord Clive.jpg")
B("ఒక్క మాటలో, వ్యాపారి ఇప్పుడు టాక్స్ కలెక్టర్ అయ్యాడు.",
  "Okka maatalo, vyaapaari ippudu tax collector ayyaadu.",
  ph("Shah 'Alam conveying the grant of the Diwani to Lord Clive.jpg#20", "pan_left"))
IDX["taxbuy"] = B("ఇక అసలు ట్విస్ట్. బెంగాల్ పన్నుల డబ్బుతోనే, బెంగాల్ సరుకులు కొని, బ్రిటన్‌కి పంపారు.",
                  "Ika asalu twist. Bengal pannula dabbuthone, Bengal sarukulu koni, Britain ki pampaaru.",
                  ai("a wooden counting table with stacks of silver coins on one side and folded white cloth bales on the other",
                     "tax money turning into cloth for export", setting="a company counting house in Calcutta, 1760s",
                     weather="still indoor air", light="warm window light", camera="medium close-up, 50 mm lens, high angle",
                     details="silver coins, a brass scale, jute-wrapped bales", avoid="faces, readable text",
                     motion="zoom_in", label="TAX → EXPORT", label_te="పన్ను డబ్బుతో సరుకు"), reveal=True)
B("మీనా లాంటి నేతగాళ్ళకి, వాళ్ళ డబ్బుతోనే వాళ్ళ బట్ట కొన్నట్టు అయింది.",
  "Meena laanti nethagaallaki, vaalla dabbuthone vaalla batta konnattu ayindhi.",
  ph("Bhagirathi River Behind Hazarduari Palace Murshidabad.JPG#30", "pan_right"))
IDX["famine"] = B("ఐదేళ్ళ లోపే, బెంగాల్ మీద ఒక భయంకరమైన కరువు పడింది.",
                  "Aidhella lope, Bengal meedha oka bhayankaramaina karuvu padindhi.",
                  ai("cracked dry earth of an empty paddy field under a hard white sky, a dry well and a leafless tree",
                     "the year the rains failed", setting=BENGAL, weather="dry heat, no clouds",
                     light="hard white sunlight", camera="wide shot, 24 mm lens, low angle",
                     details="deep cracks in the mud, dry rice stalks", avoid="people, bodies, skeletons, animals",
                     motion="zoom_in", label="1770"))
B("కొన్ని అంచనాల ప్రకారం, కోటి మంది దాకా చనిపోయారు. అంటే జనాభాలో మూడో వంతు.",
  "Konni anchanaala prakaaram, koti mandhi dhaakaa chanipoyaaru. Ante janaabhaalo moodo vanthu.",
  scene=doc("Bengal Famine of 1770", "Environment & Society Portal (Rachel Carson Center, LMU Munich): " + ENVSOC,
            "AN ESTIMATE, NOT A COUNT",
            ["As many as ten million people, a third of the entire population, died as a consequence.",
             "Drought, bad harvests and British economic and administrative policies all contributed to its catastrophic proportions."],
            "Drought, bad harvests and British economic and administrative policies all contributed"),
  search="File:Scarcity in India RMG PZ4974 (cropped).jpg", callout="1/3?")
B("ఆ సంఖ్య మీద ఇంకా చర్చ ఉంది. కానీ బెంగాల్ చరిత్రలోనే, అది అతి పెద్ద విపత్తుల్లో ఒకటి.",
  "Aa sankhya meedha inkaa charcha undhi. Kaani Bengal charithralone, adhi athi pedda vipatthullo okati.",
  ph("Scarcity in India RMG PZ4974 (cropped).jpg", "zoom_in"))
B("కరువు ప్రకృతిది. కానీ ఆ కరువులో కూడా, కంపెనీ పన్ను డిమాండ్ తగ్గించలేదు.",
  "Karuvu prakruthidhi. Kaani aa karuvulo kooda, company pannu demand thagginchaledhu.",
  ph("Golghar ४.jpg", "zoom_out"))
IDX["europe"] = B("ఈ కరువు వార్తలు యూరప్ దాకా వెళ్ళాయి. బ్రిటిష్ పాలన సరైనదేనా అని, అక్కడే వాదనలు మొదలయ్యాయి.",
                  "Ee karuvu vaarthalu Europe dhaakaa vellaayi. British paalana saraina dhenaa ani, akkade vaadhanalu modalayyaayi.",
                  ph("Microcosm of London Plate 045 - India House, the Sale Room.jpg#40", "zoom_in"))

# ================================================================ chapter 3: road one - one India or many?
CH[0] = 3
B("ఇప్పుడు మన ప్రశ్నకి వద్దాం. బ్రిటిష్ వాళ్ళు రాకపోతే, ఇండియా మ్యాప్ ఎలా ఉండేది?",
  "Ippudu mana prashnaki vaddhaam. British vaallu raakapothe, India map elaa undedhi?",
  ph("India in 1700.png#40", "zoom_out"))
B("జరిగిన నిజం ఇది. కంపెనీ మెల్లగా ఒక్కో ముక్క తీసుకుంది.",
  "Jarigina nijam idhi. Company mellagaa okko mukka theesukundhi.",
  ph("Fort St. George, Chennai.jpg#40", "zoom_in"))
IDX["conquest"] = B("సెవెంటీన్ ఫిఫ్టీ సెవెన్‌లో బెంగాల్. ఎయిటీన్ ఓ త్రీ నాటికి మద్రాస్, బొంబాయి. ఎయిటీన్ ఫార్టీ ఎయిట్‌లో పంజాబ్.",
                    "Seventeen fifty seven lo Bengal. Eighteen o three naatiki Madras, Bombay. Eighteen forty eight lo Punjab.",
                    scene={"type": "map", "map": {"pins": [{"lonlat": [88.36, 22.57], "label": "BENGAL 1757", "at": 0.5},
                                                           {"lonlat": [80.27, 13.08], "label": "MADRAS 1803", "at": 2.4},
                                                           {"lonlat": [72.83, 18.94], "label": "BOMBAY 1803", "at": 3.4},
                                                           {"lonlat": [75.85, 30.90], "label": "PUNJAB 1848", "at": 5.0}],
                                                  "focus": [[68.0, 8.0], [92.0, 33.0]]}},
                    search="File:Fort St. George, Chennai.jpg")
B("దాదాపు తొంభై ఏళ్ళలో, ఒక వ్యాపార కంపెనీ, ఉపఖండాన్నే మింగేసింది.",
  "Dhaadhaapu thombhai ellalo, oka vyaapaara company, upakhandaanne mingesindhi.",
  ph("East India House by Thomas Malton the Younger.jpg#20", "zoom_in"), reveal=True)
B("ఇక్కడి నుంచి నేను చెప్పేది ఊహ మాత్రమే. జరిగింది కాదు, గుర్తుపెట్టుకోండి.",
  "Ikkadi nunchi nenu cheppedhi ooha maathrame. Jarigindhi kaadhu, gurthupettukondi.",
  ai("an old brass oil lamp on an empty wooden desk, its light falling on half of the desk, the other half in deep shadow",
     "the line between history and a guess", setting="an old wooden study desk by a window", weather="still indoor air",
     light="one lamp lighting half the map", camera="high angle close-up, 50 mm lens",
     details="worn wood grain, a closed ink pot", avoid="readable text, maps, globes", motion="zoom_in",
     label="A GUESS", label_te="ఇది ఊహ"))
B("కంపెనీ రాకపోతే, పంజాబ్, మైసూరు, బెంగాల్... ఇవి వేర్వేరు దేశాలుగా మిగిలేవేమో.",
  "Company raakapothe, Punjab, Mysuru, Bengal... ivi veru veru dheshaalugaa migilevemo.",
  ph("Maratha darbar.jpg#40", "pan_right"))
B("ఇవాళ్టి యూరప్ లాగా. ఫ్రాన్స్, జర్మనీ, ఇటలీ... పక్కపక్కనే, వేర్వేరు భాషలు, వేర్వేరు డబ్బులు.",
  "Ivaalti Europe laagaa. France, Germany, Italy... pakkapakkane, veru veru bhaashalu, veru veru dabbulu.",
  ai("a row of old coins from different kingdoms laid out on dark cloth, each a different metal and shape",
     "many lands, many currencies", setting="a dark cloth on a table", weather="still indoor air",
     light="soft side light", camera="macro, 100 mm lens, high angle", details="copper, silver, square and round coins",
     avoid="readable inscriptions, modern coins", motion="pan_left"))
B("అప్పుడు ఒక రాష్ట్రం దాటాలంటే ఒక బోర్డర్, ఒక చెక్‌పోస్ట్. బహుశా ఒక వీసా కూడా.",
  "Appudu oka raashtram dhaataalante oka border, oka checkpost. Bahushaa oka visa kooda.",
  ai("an empty old stone border post with a wooden barrier across a dusty country road, hills behind",
     "an imagined border inside India", setting="a dry Deccan country road with low hills, an imagined scene",
     weather="dry clear afternoon", light="warm afternoon sun", camera="wide shot, 35 mm lens, eye level",
     details="striped wooden barrier, empty guard hut, no flags", avoid="flags, people, uniforms, readable signs",
     motion="zoom_in", label="IMAGINED", label_te="ఊహ మాత్రమే"))
B("లేదా, వాళ్ళలో ఒకరు అందరినీ గెలిచి, ఒకే పెద్ద రాజ్యం కట్టేవాళ్ళేమో. పక్కాగా ఎవరికీ తెలీదు.",
  "Ledhaa, vaallalo okaru andharinii gelichi, oke pedda raajyam kattevaallemo. Pakkaagaa evarikii theliidhu.",
  ph("Maratha darbar.jpg", "zoom_in"))
B("ఇంకో దారి కూడా ఉంది. బ్రిటిష్ రాకపోతే, ఫ్రెంచ్ కంపెనీ వచ్చేదేమో.",
  "Inko dhaari kooda undhi. British raakapothe, French company vachedhemo.",
  ph("Fort St. George, Chennai.jpg#20", "pan_left"))
IDX["french"] = B("మ్యాడిసన్ కూడా తన పుస్తకంలో, బ్రిటిష్ లేదా వాళ్ళ ఫ్రెంచ్ ప్రత్యర్థులు అని ఇద్దరినీ రాశాడు.",
                  "Maddison kooda thana pusthakamlo, British ledhaa vaalla French prathyarthulu ani iddharinii raashaadu.",
                  scene=doc("The World Economy: A Millennial Perspective (OECD, 2001)",
                            "Angus Maddison, OECD 2001, p. 112 (archive.org): " + MADD_AO, "BRITISH ... OR FRENCH",
                            ["However, if the British (or their French rivals) had not ruled India from the mid-eighteenth "
                             "to late nineteenth century, it seems unlikely that a modernising elite or the legal and "
                             "institutional framework for its operation would have emerged from the ruins of the Moghul Empire."],
                            "if the British (or their French rivals) had not ruled India"),
                  search="File:Fort St. George, Chennai.jpg")
B("కానీ ఒక విషయం పక్కా. మన రాజ్యాలు అప్పట్లో ఖాళీగా కూర్చోలేదు.",
  "Kaani oka vishayam pakkaa. Mana raajyaalu appatlo khaaliigaa koorcholedhu.",
  ph("Mysore rocket man, by Robert Home (watercolour).jpg", "zoom_in"))
IDX["rocket"] = B("మైసూరు సైన్యం యుద్ధంలో రాకెట్లు వాడింది. వాటి గొట్టాలు ఇనుముతో చేసినవి.",
                  "Mysuru sainyam yuddhamlo rocketlu vaadindhi. Vaati gottaalu inumutho chesinavi.",
                  ai("a dark night sky over a stone fort wall, a single thin bright trail of a rocket climbing in a long arc, "
                     "smoke behind it", "a rocket rising at night", people="no people visible",
                     setting="a granite fort wall in Mysore, eighteenth century", weather="clear night, light smoke",
                     light="dark blue night, a small bright point of the rocket", camera="wide shot, 35 mm lens, low angle",
                     details="stone wall, a thin smoke trail", avoid="explosions, fire balls, people, modern rockets",
                     motion="zoom_in", label="IRON ROCKETS", label_te="ఇనుప రాకెట్లు",
                     clip=("a dark night sky above a stone fort wall, a thin bright trail rises.",
                           "the small bright point climbs slowly in an arc, a thin smoke line stays behind it.",
                           "the trail fades into the dark sky, the light stays steady to the end.",
                           "locked wide camera, very slow tilt up", "only the bright point and its smoke move",
                           "a long hiss, then quiet night"), hero=True),
                  ph("Rocket warfare.jpg", "zoom_in", cue="ఇనుముతో"))
B("సెవెంటీన్ నైంటీ టూలో, మళ్ళీ సెవెంటీన్ నైంటీ నైన్‌లో, ఆ రాకెట్లు బ్రిటిష్ సైన్యానికి చుక్కలు చూపించాయి.",
  "Seventeen ninety two lo, mallii seventeen ninety nine lo, aa rocketlu British sainyaaniki chukkalu choopinchaayi.",
  ph("Mysore rocket man, by Robert Home (watercolour).jpg#20", "pan_right"))
IDX["congreve"] = B("అది చూసి, విలియం కాంగ్రీవ్ అనే బ్రిటిష్ ఆర్టిలరీ ఎక్స్‌పర్ట్, సొంతంగా రాకెట్లు డిజైన్ చేశాడు.",
                    "Adhi choosi, William Congreve ane British artillery expert, sonthangaa rocketlu design chesaadu.",
                    scene=doc("A Brief History of Rockets", "NASA Glenn Research Center: " + NASA, "FROM MYSORE TO ENGLAND",
                              ["The success of Indian rocket barrages against the British in 1792 and again in 1799 caught "
                               "the interest of an artillery expert, Colonel William Congreve.",
                               "Congreve set out to design rockets for use by the British military."],
                              "The success of Indian rocket barrages against the British"),
                    search="File:Congreve rocket img 2950.jpg")
B("అంటే... రాకెట్ టెక్నాలజీలో ఒక పాఠం, ఇండియా నుంచి ఇంగ్లాండ్ వెళ్ళింది.",
  "Ante... rocket technology lo oka paatam, India nunchi England vellindhi.",
  ph("Congreve rocket img 2950.jpg", "zoom_in"))
B("ఇలాంటి రాజ్యాలు సొంతంగా ఎదిగుంటే ఏమయ్యేది? ఆసక్తికరమైన ఊహ. కానీ రుజువు లేని ఊహ.",
  "Ilaanti raajyaalu sonthangaa edhigunte emayyedhi? Aasakthikaramaina ooha. Kaani rujuvu leni ooha.",
  ph("Mysore rocket man, by Robert Home (watercolour).jpg", "zoom_out"))
B("ఇక్కడే కథ అడ్డం తిరుగుతుంది. ఎందుకంటే, ఇంకో దేశం ఈ ప్రశ్నకి నిజంగా జవాబు చెప్పింది.",
  "Ikkade katha addam thiruguthundhi. Endhukante, inko dhesham ee prashnaki nijamgaa javaabu cheppindhi.",
  ai("a quiet old Japanese harbour at dawn with wooden boats and a tiled-roof warehouse, mist on the water",
     "a different country, far to the east", setting="a nineteenth-century Japanese harbour town, wooden houses, tiled roofs",
     weather="light morning mist", light="pale dawn light", camera="wide shot, 35 mm lens", details="wooden boats, calm water",
     avoid="modern ships, neon, people's faces", motion="pan_right"))
B("ఆ దేశం పేరు, జపాన్.",
  "Aa dhesham peru, Japan.",
  ph("The New fighting the Old in early Meiji Japan circa 1870.jpg", "zoom_in"), reveal=True)

# ================================================================ chapter 4: trains, and a comparison
CH[0] = 4
B("చాలామంది ఒక మాట అంటారు. బ్రిటిష్ రాకపోతే, మనకి రైళ్ళే వచ్చేవి కావు అని.",
  "Chaalaamandhi oka maata antaaru. British raakapothe, manaki raille vachevi kaavu ani.",
  ph("Dapoorie viaduct, Poona, 1858.jpg", "zoom_in"))
B("మొదట జరిగింది చూద్దాం. ఎయిటీన్ ఫిఫ్టీ త్రీ, ఏప్రిల్ పదహారు.",
  "Modhata jarigindhi choodhaam. Eighteen fifty three, April padhahaaru.",
  ph("VictoriaTerminus1910.jpg", "zoom_in"))
IDX["train"] = B("బొంబాయిలోని బోరి బందర్ నుంచి థానే దాకా, ఇండియాలో మొదటి ప్యాసింజర్ రైలు నడిచింది.",
                 "Bombay loni Bori Bunder nunchi Thane dhaakaa, India lo modhati passenger railu nadichindhi.",
                 scene={"type": "map", "map": {"pins": [{"lonlat": [72.835, 18.94], "label": "Bori Bunder", "at": 0.5},
                                                        {"lonlat": [72.97, 19.19], "label": "Thane", "at": 2.0}],
                                               "routes": [{"from": [72.835, 18.94], "to": [72.97, 19.19], "at": 2.4,
                                                           "color": "#F59E0B"}],
                                               "focus": [[72.6, 18.8], [73.2, 19.35]]}},
                 search="File:VictoriaTerminus1910.jpg", callout="34 km")
B("దూరం ముప్పై నాలుగు కిలోమీటర్లు. ఇవాళ ఒక లోకల్ ట్రైన్ ఎక్కితే, చిన్న ప్రయాణం.",
  "Dhooram muppai naalugu kilometerlu. Ivaala oka local train ekkithe, chinna prayaanam.",
  ai("mist over an old railway line running across a low stone bridge over a creek at dawn, no train in sight",
     "the first line, quiet before the train", setting="a creek near Bombay in the 1850s, mangroves, a stone bridge",
     weather="morning mist", light="soft dawn light", camera="wide shot, 35 mm lens", details="iron rails, wooden sleepers",
     avoid="modern trains, overhead wires, people", motion="pan_right"))
B("తర్వాత ట్రాక్‌లు దేశమంతా పాకాయి. కానీ ఎవరి కోసం?",
  "Tharvaatha tracklu dheshamanthaa paakaayi. Kaani evari kosam?",
  ph("Dapoorie viaduct, Poona, 1858.jpg#10", "zoom_in"))
B("ఈ పాత బొమ్మ చూడండి. బొంబాయి స్టేషన్‌లో, ఇంగ్లాండ్‌కి పంపడానికి పేర్చిన పత్తి బేళ్ళు.",
  "Ee paatha bomma choodandi. Bombay station lo, England ki pampadaaniki perchina patthi bellu.",
  ph("Cotton bales lying at the Bombay Terminus of the Great Indian Peninsular Railway ready for shipment to England.jpg", "zoom_in"))
IDX["meiji"] = B("జపాన్‌లో ఒక కొత్త ప్రభుత్వం వచ్చింది. పేరు మెయిజీ, సంవత్సరం ఎయిటీన్ సిక్స్టీ ఎయిట్.",
                 "Japan lo oka kotha prabhuthvam vachindhi. Peru Meiji, samvathsaram eighteen sixty eight.",
                 ph("The New fighting the Old in early Meiji Japan circa 1870.jpg#20", "pan_left"))
B("వాళ్ళ టార్గెట్ ఒక్కటే. పశ్చిమ దేశాలని పట్టుకోవాలి, అదీ త్వరగా.",
  "Vaalla target okkate. Pashchima dheshaalani pattukovaali, adhii thvaragaa.",
  ai("a wooden Japanese workshop with a European steam engine part on a bench and Japanese tools around it",
     "learning a new machine", people="two workers seen from behind in simple kimono, no faces",
     setting="a nineteenth-century Japanese workshop with wooden beams", weather="still indoor air",
     light="soft light through paper screens", camera="medium shot, 35 mm lens", details="brass gears, wooden tools",
     avoid="faces, modern machines", motion="zoom_in"))
IDX["japtrain"] = B("ఎయిటీన్ సెవెంటీ టూ, అక్టోబర్ పద్నాలుగు. టోక్యో నుంచి యోకోహామాకి, జపాన్ మొదటి రైలు.",
                    "Eighteen seventy two, October padhnaalugu. Tokyo nunchi Yokohama ki, Japan modhati railu.",
                    ai("a small dark green steam locomotive of the 1870s with a tall funnel at a simple wooden station platform with a "
                       "Japanese tiled roof, steam drifting", "the first train in Japan, 1872",
                       people="a few small distant figures in kimono seen from behind, no faces",
                       setting="a simple 1870s railway platform in Tokyo with wooden posts and a tiled roof",
                       weather="clear autumn day", light="soft morning light", camera="wide shot, 35 mm lens",
                       details="brass fittings, wooden carriages, light steam", avoid="modern trains, wires, faces",
                       motion="zoom_in", label="1872"))
B("షాకింగ్ విషయం ఏంటంటే, దాని నిర్మాణం చూసింది బ్రిటిష్ ఇంజనీర్. ఇంజన్లు బ్రిటన్‌వి, అప్పు కూడా బ్రిటన్‌దే.",
  "Shocking vishayam entante, dhaani nirmaanam choosindhi British engineer. Enginlu Britain vi, appu kooda Britain dhe.",
  ai("wooden crates and iron locomotive parts being unloaded from a tall sailing ship onto a stone quay at a Japanese harbour",
     "British-made engines arriving in Japan", people="small distant dock workers seen from behind, no faces",
     setting="a nineteenth-century harbour in Yokohama with wooden warehouses", weather="calm grey day",
     light="soft overcast light", camera="wide shot, 35 mm lens", details="ropes, iron wheels, crates", avoid="modern ships, faces",
     motion="pan_right"))
IDX["japdoc"] = B("కానీ ఒక్క తేడా. సాయం బ్రిటిష్‌ది. రైల్వేని నడిపింది మాత్రం జపాన్ ప్రభుత్వమే.",
                  "Kaani okka thedaa. Saayam British dhi. Railway ni nadipindhi maathram Japan prabhuthvame.",
                  scene=doc("Express Train to Industrialization: Japan's First Railway Line", "Nippon.com: " + NIPPON,
                            "HELP, BUT NOT RULE",
                            ["At the urging of Harry Parkes, the British consul general to Japan, the Meiji government "
                             "decided that while it would turn to the British for help, it would run the railway independently."],
                            "it would run the railway independently"),
                  search="File:The New fighting the Old in early Meiji Japan circa 1870.jpg", reveal=True)
B("జపాన్ చూపించిన దారి ఇదే. టెక్నాలజీ తెచ్చుకుంది, పగ్గాలు మాత్రం తన చేతిలోనే ఉంచుకుంది.",
  "Japan choopinchina dhaari idhe. Technology thechukundhi, paggaalu maathram thana chethilone unchukundhi.",
  ai("a pair of leather horse reins held firmly in one hand in the foreground, an old steam engine blurred far behind",
     "holding the reins", people="only one hand in a dark sleeve, no face", setting="a railway yard of the 1870s",
     weather="light steam in the air", light="soft overcast light", camera="close-up, 85 mm lens, shallow focus",
     details="worn leather, brass fittings", avoid="faces, modern trains", motion="zoom_in"))
B("మరి ఇండియా కూడా అలా చేసేదా? జపాన్ అప్పుడు ఒకే దేశం. మన దగ్గర ఎన్నో రాజ్యాలు.",
  "Mari India kooda alaa chesedhaa? Japan appudu oke dhesham. Mana dhaggara enno raajyaalu.",
  ph("Dapoorie viaduct, Poona, 1858.jpg#40", "zoom_in"))
B("అందుకే ఈ పోలిక సగమే సరిపోతుంది. ఒక దేశాన్ని ఇంకో దేశంతో పోల్చడం ఈజీ కాదు, అది కూడా నిజాయితీగా చెప్పాలి.",
  "Andhuke ee polika sagame saripothundhi. Oka dheshaanni inko dheshamtho polchadam easy kaadhu, adhi kooda nijaayitheegaa cheppaali.",
  ph("Chatrapati Shivaji Terminus (Victoria Terminus Station).jpg#20", "pan_left"))
B("రైళ్ళు సరే. మరి డబ్బు? దాని లెక్క ఒక ఇండియనే వేశాడు.",
  "Raillu sare. Mari dabbu? Dhaani lekka oka Indiane veshaadu.",
  ph("Dadabhai Naoroji 1889.jpg", "zoom_in"))
IDX["naoroji"] = B("దాదాభాయ్ నౌరోజీ. నైంటీన్ ఓ వన్‌లో, ఇంగ్లాండ్‌లోనే, ఒక పుస్తకం ప్రింట్ అయింది.",
                   "Dadabhai Naoroji. Nineteen o one lo, England lone, oka pusthakam print ayindhi.",
                   ai("an old cloth-bound book lying open on a wooden table, a pair of round spectacles on its pages",
                      "the book that counted the money", setting="a London study room around 1900", weather="still indoor air",
                      light="grey window light", camera="close-up, 50 mm lens", details="yellowed pages without readable text",
                      avoid="readable text, faces", motion="zoom_in"),
                   ph("Dadabhai Naoroji 1889.jpg", "zoom_out", cue="పుస్తకం"))
IDX["drain"] = B("అందులో ఆయన లెక్క. ఇండియా నుంచి ఏటా ముప్పై మిలియన్ పౌండ్ల దాకా, సంపద బయటకి పోతోంది.",
                 "Andhulo aayana lekka. India nunchi eta muppai million poundla dhaakaa, sampadha bayataki pothondhi.",
                 scene=doc("Poverty and Un-British Rule in India (1901)", "Dadabhai Naoroji, 1901 (archive.org): " + NAOROJI,
                           "THE DRAIN",
                           ["the \" bleeding \" and impoverishing drain by the foreign dominion nearly or above "
                            "£30,000,000 a year in a variety of subtle ways and shapes"],
                           "nearly or above £30,000,000 a year"),
                 search="File:Dadabhai Naoroji 1889.jpg", callout="£30 million/yr")
B("దానికి ఆయన పెట్టిన పేరు, డ్రెయిన్. కుండకి కన్నం పడి, నీళ్ళు కారిపోయినట్టు.",
  "Dhaaniki aayana pettina peru, drain. Kundaki kannam padi, neellu kaaripoyinattu.",
  ai("a clay water pot with a small crack near the bottom, a thin stream of water running out onto dry ground",
     "wealth leaking away", setting="the courtyard of a village house in Bengal", weather="dry afternoon",
     light="warm afternoon sun", camera="close-up, 85 mm lens, low angle", details="red clay, wet dark patch on the earth",
     motion="zoom_in", label="DRAIN", label_te="సంపద కారిపోవడం",
     clip=("a clay pot stands on dry ground, a thin stream of water runs from a crack.",
           "the water keeps running slowly, the wet patch on the earth grows.",
           "the stream thins, the pot stays still, the light stays steady to the end.",
           "locked close camera, very slow push in", "only the water moves", "soft trickle of water")))
B("ఇండియన్ నేషనలిస్టులకి, ఈ డ్రెయిన్ మాటే పెద్ద ఆయుధం అయింది.",
  "Indian nationalistlaki, ee drain maate pedda aayudham ayindhi.",
  ph("Dadabhai Naoroji 1889.jpg#15", "pan_right"))
B("మీనా మనవరాలి కాలానికి, ఆ ఊళ్ళో మగ్గాల చప్పుడు బాగా తగ్గిపోయింది.",
  "Meena manavaraali kaalaaniki, aa oollo maggaala chappudu baagaa thaggipoyindhi.",
  ai("an empty wooden hand loom covered in a thin layer of dust in a quiet mud hut, loose threads hanging",
     "a loom that has stopped", setting="the same weaver's hut in Bengal, years later", weather="still dusty air",
     light="thin light through a doorway", camera="medium shot, 35 mm lens", details="dust on the beams, a spider thread",
     avoid="people, faces", motion="zoom_in",
     clip=("an empty dusty hand loom stands in a quiet hut, loose threads hang.",
           "dust floats slowly in the thin light from the doorway.",
           "nothing moves except the dust, the light stays steady to the end.",
           "locked camera, very slow push in", "only floating dust and a loose thread move", "quiet, a distant crow")))
IDX["millcloth"] = B("ఎందుకంటే, ఇంగ్లాండ్ మిల్లుల బట్ట, ఏ పన్నూ లేకుండా ఇండియాకి వచ్చి పడింది.",
                     "Endhukante, England millula batta, e pannuu lekundaa Indiaki vachi padindhi.",
                     ai("rows of identical machine-made cloth bolts stacked high on a wooden dock beside a steamship",
                        "factory cloth arriving", setting="a nineteenth-century Indian port dock",
                        weather="humid haze", light="flat midday light", camera="wide shot, 35 mm lens",
                        details="paper labels without letters, iron hull", avoid="readable text, faces", motion="pan_left"),
                     reveal=True)
B("చేతి మగ్గం, మెషిన్‌తో పోటీ పడలేకపోయింది. మగ్గాలు ఒక్కొక్కటిగా ఆగిపోయాయి.",
  "Chethi maggam, machine tho poti padalekapoyindhi. Maggaalu okkokkatigaa aagipoyaayi.",
  ph("Hindoo Spinning-Wheel (September 1852, p.108, IX) - Copy.jpg#10", "zoom_out"))

# ================================================================ chapter 5: the historians disagree
CH[0] = 5
B("కానీ కథ ఇక్కడితో ఆగలేదు. ఈ ప్రశ్న మీద చరిత్రకారులు కూడా ఒక్కటిగా లేరు.",
  "Kaani katha ikkaditho aagaledhu. Ee prashna meedha charithrakaarulu kooda okkatigaa leru.",
  ai("two old leather books lying open face to face on a long table, one under warm light and one under cool light",
     "two views of the same history", setting="a quiet library reading room", weather="still indoor air",
     light="one warm and one cool lamp", camera="close-up, 50 mm lens", details="yellowed pages without readable words",
     avoid="readable text, faces", motion="zoom_in", label="TWO VIEWS", label_te="రెండు వాదనలు"))
B("మ్యాడిసన్ దగ్గరకి మళ్ళీ వెళ్దాం. ఆయన డ్రెయిన్‌ని కూడా లెక్కేశాడు.",
  "Maddison dhaggaraki mallii veldhaam. Aayana drain ni kooda lekkeshaadu.",
  ph("Indiaman Royal George.jpg#40", "pan_right"))
IDX["mdrain"] = B("ఆయన అంచనా ఇది. ఎయిటీన్ సిక్స్టీ ఎయిట్ నుంచి నైంటీన్ థర్టీల దాకా, ఏటా జాతీయ ఆదాయంలో ఒక శాతం చుట్టూ.",
                  "Aayana anchanaa idhi. Eighteen sixty eight nunchi nineteen thirtyl dhaakaa, eta jaatheeya aadhaayamlo oka shaatham chuttuu.",
                  scene=checklist("THE DRAIN, 1868-1930s (MADDISON'S ESTIMATE)",
                                  [("ఏటా: జాతీయ ఆదాయంలో 0.9 - 1.3%", True, 1.2), ("పొదుపులో: దాదాపు ఐదో వంతు", True, 3.4)]),
                  search="File:Indiaman Royal George.jpg", callout="0.9-1.3%")
B("చిన్నగా అనిపిస్తుందా? కానీ అది ఇండియా నికర పొదుపులో, దాదాపు ఐదో వంతు.",
  "Chinnagaa anipisthundhaa? Kaani adhi India nikara podhupulo, dhaadhaapu aidho vanthu.",
  ai("five small cloth money pouches on a wooden table, one of them being pulled away by a string toward the edge",
     "one in five of the savings", setting="a dark wooden table", weather="still indoor air", light="soft side light",
     camera="close-up, 50 mm lens, high angle", details="rough cloth, a few coins spilling", avoid="faces, hands, readable text",
     motion="zoom_in"))
B("అంటే, మనం దాచుకున్న ప్రతి ఐదు రూపాయల్లో, ఒక రూపాయి దేశం దాటి వెళ్ళిపోయింది.",
  "Ante, manam dhaachukunna prathi aidhu roopaayallo, oka roopaayi dhesham dhaati vellipoyindhi.",
  ph("East India Company Silver Half Rupee 1787 Bengal Presidency Murshidabad Mint in the name of Shah Alam II Mughal Emperor.jpg#20",
     "zoom_in"))
B("ఆ డబ్బుతో ఇండియా మెషిన్లు కొనుక్కోగలిగేది అని, ఆయనే రాశాడు.",
  "Aa dabbutho India machinelu konukkogaligedhi ani, aayane raashaadu.",
  ph("Dapoorie viaduct, Poona, 1858.jpg#20", "pan_left"))
IDX["mboth"] = B("ఇక్కడే షాకింగ్ పార్ట్. ఆంగస్ మ్యాడిసన్, తన ఊహని కూడా పుస్తకంలో రాశాడు.",
                 "Ikkade shocking part. Angus Maddison, thana oohani kooda pusthakamlo raashaadu.",
                 ai("an old typewriter on a desk with a half-typed sheet, a cup of tea going cold beside it",
                    "an economist writing his own guess", setting="a 1990s study room with bookshelves",
                    weather="still indoor air", light="warm desk lamp", camera="close-up, 50 mm lens",
                    details="paper without readable words, a pencil", avoid="readable text, faces", motion="zoom_in"))
B("బ్రిటిష్ వాళ్ళు యాభై ఏళ్ళు ముందే వెళ్ళిపోయుంటే? ఒక కొత్త ఇండియన్ వర్గం, దేశాన్ని ఇంకా బాగా నడిపేదేమో, అన్నాడు.",
  "British vaallu yaabhai ellu mundhe vellipoyunte? Oka kotha Indian vargam, dheshaanni inkaa baagaa nadipedhemo, annaadu.",
  ph("VictoriaTerminus1910.jpg#20", "zoom_in"))
IDX["mdoc"] = B("కానీ వెంటనే ఇంకో మాట. అసలు ఎవరూ రాకపోతే, మొఘల్ శిథిలాల నుంచి అలాంటి వర్గం పుట్టేది కాదేమో.",
                "Kaani ventane inko maata. Asalu evaruu raakapothe, Mughal shithilaala nunchi alaanti vargam puttedhi kaadhemo.",
                scene=doc("The World Economy: A Millennial Perspective (OECD, 2001)",
                          "Angus Maddison, OECD 2001 (copy at UC Berkeley): " + MADD_EDU, "HIS TWO GUESSES",
                          ["Most of this would have gone to an Indian elite if the British had left India 50 years earlier, "
                           "and a modernising Indian elite might well have pursued policies more conducive to Indian development."],
                          "if the British had left India 50 years earlier"),
                search="File:India in 1700.png", reveal=True)
B("ఆయన నిజాయితీగా ఒప్పుకున్నాడు కూడా. తన తీర్మానాల మీద వాదించొచ్చు అని.",
  "Aayana nijaayitheegaa oppukunnaadu kooda. Thana theermaanaala meedha vaadhinchochu ani.",
  ph("Microcosm of London Plate 045 - India House, the Sale Room.jpg#25", "pan_right"))
B("ఒకే మనిషి, రెండు వైపులా చూశాడు. తన లెక్క తనకే నచ్చకపోయినా, రాశాడు. అదే అసలైన చరిత్రకారుడి లక్షణం.",
  "Oke manishi, rendu vaipulaa choosaadu. Thana lekka thanake nachakapoyinaa, raashaadu. Adhe asalaina charithrakaarudi lakshanam.",
  ph("Plassey Monument.jpg#20", "zoom_out"))
IDX["broad"] = B("ఇంకో టీమ్ ఇంకోటి చెప్పింది. స్టీఫెన్ బ్రాడ్‌బెర్రీ, బిష్ణుప్రియా గుప్తా, వాళ్ళ కొలీగ్.",
                 "Inko team inkoti cheppindhi. Stephen Broadberry, Bishnupriya Gupta, vaalla colleague.",
                 ai("a modern university desk with printed graphs of two lines drifting apart, a pencil marking the gap",
                    "economists measuring a gap over centuries", setting="a quiet university office", weather="still indoor air",
                    light="soft daylight from a window", camera="close-up, 50 mm lens, high angle",
                    details="two curves on paper, no readable numbers", avoid="readable text, faces, logos", motion="zoom_in"))
B("వాళ్ళ లెక్కలో, సిక్స్టీన్ హండ్రెడ్‌లో ఒక ఇండియన్ సగటు ఆదాయం, బ్రిటిష్ వాడిలో అరవై శాతం పైనే.",
  "Vaalla lekkalo, sixteen hundred lo oka Indian sagatu aadhaayam, British vaadilo aravai shaatham paine.",
  scene=checklist("INDIA'S INCOME PER PERSON, AS A SHARE OF BRITAIN'S",
                  [("1600: 60% కంటే ఎక్కువ", True, 1.2), ("1871: 15% కంటే తక్కువ", False, 3.6)]),
  search="File:Woman spinning, Jaura, India.jpg", callout="60% → 15%")
IDX["fall"] = B("ఎయిటీన్ సెవెంటీ వన్ నాటికి, అది పదిహేను శాతం కంటే కిందకి పడిపోయింది.",
                "Eighteen seventy one naatiki, adhi padhihenu shaatham kante kindhaki padipoyindhi.",
                ph("Woman spinning, Jaura, India.jpg#30", "zoom_out"))
B("కానీ వాళ్ళ ట్విస్ట్ ఇది. ఈ పతనం, బ్రిటిష్ పాలన రాకముందే, సెవెంటీన్త్ సెంచరీలోనే మొదలైంది.",
  "Kaani vaalla twist idhi. Ee pathanam, British paalana raakamundhe, seventeenth century lone modalaindhi.",
  ph("Maratha darbar.jpg#20", "zoom_in"), reveal=True)
IDX["mfall"] = B("మ్యాడిసన్ కూడా అదే రాశాడు. మొఘల్ రాజ్యం కూలుతుండగానే, ఆదాయం పడిపోవడం మొదలైందని.",
                 "Maddison kooda adhe raashaadu. Mughal raajyam kooluthundagaane, aadhaayam padipovadam modalaindhani.",
                 ph("India in 1700.png#20", "pan_left"))
B("అంటే, ఒకే జవాబు లేదు. కొంత దెబ్బ ముందే తగిలింది. కొంత దెబ్బ కంపెనీ పాలన వేసింది.",
  "Ante, oke javaabu ledhu. Kontha dhebba mundhe thagilindhi. Kontha dhebba company paalana vesindhi.",
  ph("Bhagirathi River Behind Hazarduari Palace Murshidabad.JPG#50", "pan_right"))
B("మీరైతే ఏ వైపు ఉంటారు? కామెంట్‌లో చెప్పండి.",
  "Meeraithe e vaipu untaaru? Comment lo cheppandi.",
  ph("Company rule calcutta from ftwilliam.jpg#20", "zoom_in"))

# ================================================================ chapter 6: the last twist
CH[0] = 6
IDX["1857"] = B("ఎయిటీన్ ఫిఫ్టీ సెవెన్‌లో, ఇండియన్ సైనికులే కంపెనీ మీద తిరగబడ్డారు.",
                "Eighteen fifty seven lo, Indian sainikule company meedha thiragabaddaaru.",
                ph("1857 cashmeri gate delhi.jpg", "zoom_in"))
IDX["crown"] = B("ఆ తర్వాత, బ్రిటిష్ ప్రభుత్వమే నేరుగా పగ్గాలు తీసుకుంది. కంపెనీ రాజ్యం ముగిసింది.",
                 "Aa tharvaatha, British prabhuthvame neerugaa paggaalu theesukundhi. Company raajyam mugisindhi.",
                 scene=doc("The World Economy: A Millennial Perspective (OECD, 2001)",
                           "Angus Maddison, OECD 2001 (archive.org): " + MADD_AO, "1857",
                           ["The British government did not establish its own direct rule until after the Indian mutiny "
                            "in 1857 when the East India Company was dissolved."],
                           "The British government did not establish its own direct rule"),
                 search="File:1857 cashmeri gate delhi.jpg")
B("తర్వాతి తొంభై ఏళ్ళలో, సగటు ఆదాయం పెరిగింది. కానీ చాలా, చాలా మెల్లగా.",
  "Tharvaathi thombhai ellalo, sagatu aadhaayam perigindhi. Kaani chaalaa, chaalaa mellagaa.",
  ph("VictoriaTerminus1910.jpg#40", "pan_left"))
IDX["1947"] = B("నైంటీన్ ఫార్టీ సెవెన్‌లో, మనకి స్వతంత్రం వచ్చింది. అప్పటికి మ్యాడిసన్ లెక్కలో, సగటు ఇండియన్ ఆదాయం, సెవెంటీన్ హండ్రెడ్ నాటి కంటే కొంచెమే ఎక్కువ.",
                "Nineteen forty seven lo, manaki swathanthram vachindhi. Appatiki Maddison lekkalo, sagatu Indian aadhaayam, seventeen hundred naati kante konchame ekkuva.",
                ph("Chatrapati Shivaji Terminus (Victoria Terminus Station).jpg#40", "zoom_out"))
B("మరి మన ప్రశ్నకి జవాబు? నిజాయితీగా చెప్పాలంటే, పక్కా జవాబు ఎవరి దగ్గరా లేదు.",
  "Mari mana prashnaki javaabu? Nijaayitheegaa cheppaalante, pakkaa javaabu evari dhaggaraa ledhu.",
  ph("Taj Mahal (Edited).jpeg#20", "zoom_in"))
B("ఒకే ఇండియా ఉండేదా, ఎన్నో దేశాలా? జపాన్‌లా ఎదిగేవాళ్ళమా? ఇవన్నీ ఊహలే.",
  "Oke India undedhaa, enno dheshaalaa? Japan laa edhigevaallamaa? Ivannii oohale.",
  ph("Plassey1757max.jpg#30", "zoom_out"))
IDX["end_rain"] = B("కానీ ఒక్కటి మాత్రం నిజం. ఒక వర్షం మధ్యాహ్నం, ఒక సేనాని మౌనం, చరిత్రని ఒక వైపు తిప్పేశాయి.",
                    "Kaani okkati maathram nijam. Oka varsham madhyaahnam, oka senaani mounam, charithrani oka vaipu thippeshaayi.",
                    ai("monsoon rain falling on a wide calm river at dusk, a mango grove dark on the far bank",
                       "the same rain, centuries later", setting="the Bhagirathi river in Bengal, wide and slow",
                       weather="steady soft rain", light="last grey-blue dusk light", camera="wide shot, 28 mm lens, eye level",
                       details="rings of rain on the water, wet leaves", avoid="boats with motors, people", motion="zoom_out",
                       clip=("soft rain falls on a wide calm river at dusk, rings spread on the water.",
                             "the rain keeps falling, the far trees stay dark and still.",
                             "the rings slowly fade, the light stays steady to the end.",
                             "locked wide camera, very slow pull back", "only the rain and the rings on the water move",
                             "soft rain, a far rumble of thunder"), hero=True), reveal=True)
IDX["closed"] = B("ఈస్ట్ ఇండియా కంపెనీ ఎయిటీన్ సెవెంటీ ఫోర్‌లో అధికారికంగా మూతపడింది.",
                  "East India Company eighteen seventy four lo adhikaarikangaa moothapadindhi.",
                  ph("East India House by Thomas Malton the Younger.jpg", "zoom_in"))
B("కానీ దాని పేరు మాత్రం బతికే ఉంది. ఎవరో కొనుక్కునే దాకా.",
  "Kaani dhaani peru maathram bathike undhi. Evaro konukkune dhaakaa.",
  ph("East India House by Thomas Malton the Younger.jpg#30", "pan_left"))
IDX["mehta"] = B("ఆ పేరుని కొన్నది, ఇండియాలో పుట్టి, ముంబైలో చదువుకున్న వ్యాపారి. సంజీవ్ మెహతా.",
                 "Aa peruni konnadhi, India lo putti, Mumbai lo chadhuvukunna vyaapaari. Sanjiv Mehta.",
                 scene=doc("Monthly Snippet, July 2024", "IIM Ahmedabad Archives: " + IIMA, "THE NAME WAS BOUGHT",
                           ["Sanjiv Mehta is an India-born British businessman and owner of The East India Company."],
                           "India-born British businessman and owner of The East India Company"),
                 search="File:Chatrapati Shivaji Terminus (Victoria Terminus Station).jpg", reveal=True)
IDX["shop"] = B("ఆయన మాట ఇది. ఒకప్పుడు ఇండియాని సొంతం చేసుకున్న కంపెనీని, ఇప్పుడు ఒక ఇండియన్ సొంతం చేసుకున్నాడు.",
                "Aayana maata idhi. Okappudu India ni sontham chesukunna company ni, ippudu oka Indian sontham chesukunnaadu.",
                ai("a small elegant tea shop shelf in London with rows of tea tins and a jar of spices in warm light",
                   "the old name on a shop shelf", setting="a London shop interior, dark wood shelves, brass fittings",
                   weather="still indoor air", light="warm shop lights", camera="medium shot, 50 mm lens",
                   details="tea tins, spice jars, labels without readable letters", avoid="readable text, logos, faces",
                   motion="zoom_in",
                   clip=("a dark wooden shelf with rows of tea tins in warm shop light.",
                         "a thin curl of steam rises from a cup of tea on the counter in front.",
                         "the steam fades, the shelf stays still, the light stays steady to the end.",
                         "locked camera, very slow push in", "only the steam moves", "quiet shop, a soft clink of a cup")))
B("ట్వెంటీ టెన్‌లో, ఆ పేరుతో, లండన్‌లో టీ, కాఫీ, మసాలాల షాప్ తెరిచాడు.",
  "Twenty ten lo, aa perutho, London lo tea, coffee, masaalaala shop therichaadu.",
  ai("heaps of black pepper and cinnamon in small glass jars on a polished shop counter",
     "the spices are back where the story began", setting="a London shop counter", weather="still indoor air",
     light="warm light", camera="close-up, 85 mm lens", details="glass jars, brass scoop", avoid="readable text, logos",
     motion="zoom_in"))
IDX["twist_end"] = B("మిరియాల కోసం వచ్చిన పేరు, చివరికి మళ్ళీ టీ, మసాలా డబ్బాల మీదే మిగిలింది. ఎంత విచిత్రం కదా?",
                     "Miriyaala kosam vachina peru, chivariki mallii tea, masaalaa dabbaala meedhe migilindhi. Entha vichithram kadhaa?",
                     ph("Microcosm of London Plate 045 - India House, the Sale Room.jpg", "zoom_out"))
B("జరిగినదాన్ని మార్చలేం. కానీ నిజంగా ఏం జరిగిందో తెలుసుకోవడం, మన చేతుల్లోనే ఉంది.",
  "Jariginadhaanni maarchalem. Kaani nijamgaa em jarigindho thelusukovadam, mana chethullone undhi.",
  ph("Plassey Monument.jpg", "zoom_out"))
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.",
  ph("Taj Mahal (Edited).jpeg", "zoom_in"))


# ---------------------------------------------------------------- claims
def C(claim, beats, sources, quote, status="fact"):
    return {"claim": claim, "beats": sorted(set(beats)), "status": status, "sources": sources, "quote": quote}


I = IDX
CLAIMS = [
    C("Battle of Plassey, 23 June 1757: Clive's Company army of about 3,000 against Siraj-ud-Daulah's about 50,000; a heavy "
      "downpour; the British covered their guns and ammunition with tarpaulins, the Nawab's artillery was put out of action.",
      [I["rain"], I["rain"] + 1, I["doc_rain"], I["doc_rain"] + 1, I["rain"] + 5],
      [NAM_PLASSEY, EBSCO, NAM_CLIVE],
      "A heavy downpour of rain then interrupted proceedings. The British artillerymen quickly covered their cannon and "
      "ammunition with tarpaulins. The enemy failed to do the same and their artillery was put out of action."),
    C("Mir Jafar, commanding the Nawab's cavalry, refused to fight: Clive and the Jagat Seth bankers had secretly offered to "
      "make him Nawab if Siraj was defeated; afterwards he was Nawab in name, a puppet.",
      [I["rain"] + 4, I["deal"], I["deal"] + 1, I["seths"], I["night"] + 1],
      [NAM_CLIVE, NAM_PLASSEY, EBSCO],
      "Most importantly, Mir Jafar, who commanded the Nawab’s cavalry, refused to fight. Clive, and his Indian banker allies "
      "the Jagat Seths, had secretly offered to make him the new Nawab of Bengal, if Siraj was defeated."),
    C("Clive had been a writer (clerk) of the Company before switching to its military service; Company losses at Plassey "
      "were 22 killed; the Nawab's men charged believing Clive's cannon were also out of action.",
      [I["clive"], I["clive"] + 1, I["clive"] + 2, I["night"]],
      [NAM_PLASSEY, NAM_CLIVE, EBSCO],
      "By the end of the day Clive was in a position to rout the Nawab’s disheartened forces, inflicting over 500 casualties "
      "for the loss of only 22 men killed and 50 wounded."),
    C("Plassey led to the Company becoming the greatest economic and military power in India; the Company conquered Bengal "
      "in 1757, took Madras and Bombay by 1803 and the Punjab in 1848.",
      [I["rain"] + 6, I["conquest"], I["conquest"] - 1, I["conquest"] + 1],
      [MADD_EDU, MADD_AO, NAM_PLASSEY],
      "They conquered the Moghul province of Bengal in 1757, took over the provinces of Madras and Bombay in 1803, and seized "
      "the Punjab from the Sikhs in 1848."),
    C("On 31 December 1600 Queen Elizabeth I granted a charter to the London merchants trading to the East Indies, to break "
      "the Dutch monopoly of the spice trade; the Company was formed by royal charter in 1600.",
      [I["charter"], I["charter"] + 1, I["charter"] + 2],
      [IIMA, HISTORY],
      "Queen Elizabeth I of England grants a formal charter to the London merchants trading to the East Indies, hoping to "
      "break the Dutch monopoly of the spice trade in what is now Indonesia."),
    C("By the mid-18th century the Mughal Empire was collapsing while Indian and European states carved out their own power; "
      "the Company was also fighting the French for trade.",
      [I["mughal"], I["mughal"] + 2, I["mughal"] + 3, I["charter"] + 3],
      [NAM_PLASSEY, MADD_EDU],
      "By the mid-18th century, the Mughal Empire, which had once controlled most of the Indian subcontinent, was in a state "
      "of collapse as native Indian and European states attempted to carve out their own political and economic power bases."),
    C("In 1739 the Persian ruler Nadir Shah invaded India and carried off great booty from Delhi, including the peacock "
      "throne and the Kohinoor; the Punjab was later taken by the Sikhs; in Bengal, Mysore and Oudh the emperor's power declined.",
      [I["nadir"], I["nadir"] + 1],
      [MADD_EDU, MADD_AO],
      "He also annexed Punjab and set up an independent kingdom in Lahore. The Punjab was later captured by the Sikhs."),
    C("Between 1680 and 1740 textiles from Bengal were the largest component of Dutch East India Company (VOC) exports to the "
      "Netherlands; the British and French companies also bought Bengali textiles.",
      [I["vocs"], I["vocs"] - 1, I["vocs"] + 1],
      [MADD_AO, MADD_EDU],
      "Between 1680 and 1740, textiles from Bengal were the largest component of VOC exports to the Netherlands"),
    C("Angus Maddison's estimates give India slightly less than a quarter of world GDP between 1500 and 1700 (an estimate, "
      "not a count).",
      [I["quarter"], I["quarter"] - 1, I["quarter"] + 1, I["quarter"] + 2],
      [IITK, MADD_EDU, MADD_AO],
      "India's share of world GDP is given as slightly more than a quarter in the year 1000, and slightly less than a quarter "
      "between 1500 and 1700."),
    C("In 1765 the Company obtained the diwani, the right to collect the tax and customs revenue of Bengal, from Emperor Shah "
      "Alam II; Indian tax revenues were then used to buy Indian goods for export to Britain.",
      [I["diwani"], I["diwani"] - 1, I["diwani"] + 1, I["taxbuy"], I["taxbuy"] + 1],
      [NAM_PLASSEY, MADD_EDU],
      "Indian tax revenues were now used to buy Indian goods for export to Britain."),
    C("The Bengal famine of 1770 (1769-1773): as many as ten million people, a third of the population, are estimated to have "
      "died; the figure is debated; drought, bad harvests and British policies all contributed; the Company refused to lower "
      "its revenue demands; one of the greatest calamities in Bengal's history.",
      [I["famine"], I["famine"] + 1, I["famine"] + 2, I["famine"] + 3, I["europe"]],
      [ENVSOC, CAMB_FAM],
      "As in the subsequent famines, there was little violence, even when the East India Company refused to lower its "
      "revenue demands on the survivors.", status="disputed"),
    C("Indian (Mysorean) rocket barrages against the British in 1792 and 1799 interested the artillery expert William "
      "Congreve, who then designed rockets for the British military; the Mysore rockets used iron casings.",
      [I["rocket"], I["rocket"] + 1, I["congreve"], I["congreve"] + 1],
      [NASA, LHI],
      "The success of Indian rocket barrages against the British in 1792 and again in 1799 caught the interest of an "
      "artillery expert, Colonel William Congreve."),
    C("India's first passenger train ran between Bori Bunder in Bombay and Thane on 16 April 1853, about 34 km.",
      [I["train"], I["train"] - 1, I["train"] + 1],
      [AIR, TRIB],
      "The first passenger train in the country travelled between Bori Bunder in Mumbai and Thane on 16th of April in 1853."),
    C("The Meiji government (from 1868) set out to catch up with the West; Japan's first railway, Shinbashi (Tokyo) to "
      "Yokohama, began operating on 14 October 1872, built under a British engineer with British loans and British "
      "locomotives, but run by the Japanese government itself.",
      [I["meiji"], I["meiji"] + 1, I["japtrain"], I["japtrain"] + 1, I["japdoc"], I["japdoc"] + 1],
      [NIPPON, MADD_EDU],
      "At the urging of Harry Parkes, the British consul general to Japan, the Meiji government decided that while it would "
      "turn to the British for help, it would run the railway independently."),
    C("Dadabhai Naoroji's 'Poverty and Un-British Rule in India' (London, 1901) described a 'drain' of wealth from India of "
      "about £30 million a year.",
      [I["naoroji"], I["naoroji"] - 1, I["drain"], I["drain"] + 1],
      [NAOROJI, CAMB_DRAIN],
      "the \" bleeding \" and impoverishing drain by the foreign dominion nearly or above £30,000,000 a year in a variety of "
      "subtle ways and shapes"),
    C("Maddison estimated the drain at about 0.9 to 1.3 per cent of Indian national income from 1868 to the 1930s, about a "
      "fifth of India's net savings that could have imported capital goods; the drain was a major target of Indian "
      "nationalists' criticism.",
      [I["mdrain"], I["mdrain"] - 1, I["mdrain"] + 1, I["mdrain"] + 2, I["mdrain"] + 3, I["drain"] + 2],
      [MADD_EDU, MADD_AO],
      "This meant a transfer of about a fifth of India’s net savings which might otherwise have been used to import capital goods."),
    C("Maddison's counterfactual, both ways: an Indian elite might have done better had the British left 50 years earlier, "
      "but without British (or French) rule a modernising elite would probably not have emerged from the Mughal ruins; he "
      "calls his own conclusions contestable.",
      [I["french"], I["mboth"], I["mboth"] + 1, I["mdoc"], I["mdoc"] + 1, I["mdoc"] + 2],
      [MADD_EDU, MADD_AO],
      "Most of this would have gone to an Indian elite if the British had left India 50 years earlier, and a modernising "
      "Indian elite might well have pursued policies more conducive to Indian development."),
    C("Damage to India's textile industry was reinforced in the 19th century by duty-free imports of British cotton textiles; "
      "after 1801 the industry declined with growing British competition.",
      [I["millcloth"], I["millcloth"] - 1, I["millcloth"] + 1],
      [WARWICK, MADD_EDU, MADD_AO],
      "After 1801, however, the industry went into decline, particularly with the growing British competition after the end "
      "of the Napoleonic Wars"),
    C("Broadberry, Custodis and Gupta: Indian per capita GDP declined during the 17th and 18th centuries; in 1600 it was over "
      "60% of the British level, by 1871 less than 15%.",
      [I["broad"], I["broad"] + 1, I["fall"], I["fall"] + 1],
      [LSE, WARWICK, "https://econpapers.repec.org/RePEc:eee:exehis:v:55:y:2015:i:c:p:58-75"],
      "Whereas in 1600, Indian per capita GDP was over 60% of the British level, by 1871 it had fallen to less than 15%."),
    C("Maddison: the fall in Indian per capita income began at the start of the 18th century as the Mughal state "
      "disintegrated and continued in the first century of British rule; from 1857 to independence in 1947 per capita income "
      "rose slowly; his table gives India 550 dollars per head (1990 international dollars) in 1700 and 618 in 1947.",
      [I["mfall"], I["mfall"] + 1, I["crown"] + 1, I["1947"]],
      [MADD_EDU, MADD_AO],
      "From 1857 to independence in 1947, there was a slow rise in per capita income, and faster population growth."),
    C("Indian soldiers rose against their British commanders in 1857; afterwards the British government took direct rule and "
      "the East India Company was dissolved, formally in 1874.",
      [I["1857"], I["crown"], I["closed"]],
      [MADD_EDU, NAM_1857, IIMA],
      "The British government did not establish its own direct rule until after the Indian mutiny in 1857 when the East India "
      "Company was dissolved."),
    C("Sanjiv Mehta, an India-born businessman who studied in Mumbai, bought The East India Company name (2003-05) and opened "
      "its first shop in London's Mayfair in 2010 selling tea, coffee and food; he said a company which once owned India is "
      "now owned by an Indian.",
      [I["mehta"], I["mehta"] - 1, I["shop"], I["shop"] + 1, I["twist_end"]],
      [IIMA, ARAB],
      "Born in 1961 in a family of diamond traders, he graduated from Sydenham College in Mumbai and was part of the executive "
      "education programme at IIMA in 1984 on family businesses."),
]

SOURCES = [{"title": t, "url": u} for t, u in [
    ("National Army Museum: Battle of Plassey", NAM_PLASSEY), ("National Army Museum: Robert Clive", NAM_CLIVE),
    ("National Army Museum: Decisive events of the Indian Mutiny", NAM_1857),
    ("Angus Maddison, The World Economy: A Millennial Perspective (OECD 2001) - archive.org", MADD_AO),
    ("Angus Maddison, The World Economy (OECD) - copy at UC Berkeley", MADD_EDU),
    ("IIT Kanpur book excerpt: Maddison, The World Economy", IITK),
    ("IIM Ahmedabad Archives: interview with Sanjiv Mehta (July 2024)", IIMA),
    ("Dadabhai Naoroji, Poverty and Un-British Rule in India (1901) - archive.org", NAOROJI),
    ("Cambridge University Press: Conceptualizing the Drain Theory", CAMB_DRAIN),
    ("Cambridge University Press: The famine of 1770 (McLane)", CAMB_FAM),
    ("Environment & Society Portal: Bengal Famine of 1770", ENVSOC),
    ("Broadberry, Custodis & Gupta (2015), LSE Research Online", LSE),
    ("Broadberry & Gupta, Indian GDP 1600-1871 (University of Warwick)", WARWICK),
    ("NASA Glenn Research Center: A Brief History of Rockets", NASA),
    ("Live History India: Mysore and the world's first rockets", LHI),
    ("All India Radio News: 173rd anniversary of India's first passenger train", AIR),
    ("The Tribune: First train in India, Mumbai to Thane", TRIB),
    ("Nippon.com: Japan's First Railway Line", NIPPON),
    ("EBSCO Research Starters: Battle of Plassey", EBSCO),
    ("HISTORY.com: Charter granted to the East India Company", HISTORY),
    ("Arab News: East India Company which once owned India now owned by Indian", ARAB)]]

SHORTS = [
    {"from": I["rain"], "to": I["whatif"], "title": "ఒక్క వర్షం ఇండియా చరిత్ర మార్చేసిందా? | Battle of Plassey Telugu",
     "comment": "ఆ రోజు వర్షం పడకపోతే, ప్లాసీలో ఎవరు గెలిచేవాళ్ళు అనుకుంటున్నారు?"},
    {"from": I["rocket"], "to": I["rocket"] + 4, "title": "బ్రిటిష్‌కి చుక్కలు చూపించిన మైసూరు రాకెట్లు | Mysore Rockets Telugu",
     "comment": "మన రాకెట్ల కథ మీకు స్కూల్లో ఎవరైనా చెప్పారా?"},
    {"from": I["meiji"], "to": I["japdoc"] + 2, "title": "బ్రిటిష్ రైలు, జపాన్ పగ్గాలు! | Japan First Railway Telugu",
     "comment": "జపాన్‌లా మనం కూడా టెక్నాలజీ తెచ్చుకుని, పగ్గాలు మన దగ్గరే ఉంచుకోగలిగేవాళ్ళమా?"},
    {"from": I["closed"], "to": I["twist_end"], "title": "ఈస్ట్ ఇండియా కంపెనీని కొన్న ఇండియన్! | East India Company Telugu",
     "comment": "ఈ ట్విస్ట్ మీకు ముందే తెలుసా?"},
]

MORE = [   # (first beat key, last beat key offset from it, title, comment): placed at the final beat numbers by --more
    ("కంపెనీ ఒక సీక్రెట్ ప్లాన్ వేసింది", 7, "ప్లాసీ వెనక సీక్రెట్ డీల్ | Plassey Secret Deal Telugu",
     "ఒక్క సేనాని మారితే యుద్ధమే మారిపోయింది. మీరేమంటారు?"),
    ("మొఘల్ చక్రవర్తి, కంపెనీకి దివానీ ఇచ్చాడు", 3, "వ్యాపారి టాక్స్ కలెక్టర్ అయిన రోజు | Diwani 1765 Telugu",
     "పన్నుల డబ్బుతోనే సరుకు కొనడం, ఇది న్యాయమేనా?"),
    ("రైళ్ళు సరే. మరి డబ్బు?", 5, "ఏటా 30 మిలియన్ పౌండ్ల డ్రెయిన్? | Dadabhai Naoroji Drain Theory Telugu",
     "దాదాభాయ్ నౌరోజీ పేరు మీరు ఎక్కడ విన్నారు?"),
    ("ఇంకో టీమ్ ఇంకోటి చెప్పింది", 4, "బ్రిటిష్ రాకముందే పతనం మొదలైందా? | India Economy History Telugu",
     "ఈ కొత్త లెక్క మీకు ఆశ్చర్యంగా అనిపించిందా?"),
    ("మైసూరు సైన్యం యుద్ధంలో రాకెట్లు వాడింది", 3, "రాకెట్ టెక్నాలజీ ఇండియా నుంచి ఇంగ్లాండ్‌కి! | Mysore Rockets Telugu",
     "రాకెట్ల కథలో ఇండియా పేరు ఉందని మీకు తెలుసా?"),
]

BOARD = {
    "topic": "What if the British had never come to India? Plassey 1757, the Company's rule, Japan's 1872 railway and what historians estimate",
    "focus": "mystery",
    "category": "whatif",
    "pick_of": "2026-12-29:british-never-came",
    "angle": ("The owner's pick told as a what-if with a clock: one rainy afternoon at Plassey (23 June 1757) as the hinge, an "
              "imagined Bengal weaver family across the years, and at every turn what really happened (proved) beside what "
              "is only a guess (said so). Historians on both sides: Naoroji's drain, Maddison's estimates and his own "
              "two-sided counterfactual, Broadberry-Custodis-Gupta's finding that the fall began earlier. Japan's 1872 railway "
              "as the honest comparison. Ends on a true twist: an India-born businessman bought the Company's name."),
    "title": "బ్రిటిష్ వాళ్ళు ఇండియాకి రాకపోతే?! | What If British Never Came to India Telugu",
    "title_b": "ఒక్క వర్షం ఇండియా చరిత్ర మార్చేసిందా? | Battle of Plassey Story Telugu",
    "search_te": "బ్రిటిష్ వాళ్ళు రాకపోతే ఇండియా, ప్లాసీ యుద్ధం",
    "thumbnail_text": "బ్రిటిష్ రాకపోతే|ఇండియా ఎలా ఉండేది?",
    "thumbnail_visual": ("an old bronze cannon on a wooden carriage standing in heavy monsoon rain on a green field, water "
                         "pouring from its mouth; one clear mystery detail: the soaked powder bag beside the wheel; grey sky"),
    "thumbnail_badge": "నిజమైన చరిత్ర",
    "thumbnail_variants": [
        {"text": "ఒక్క వర్షం|చరిత్ర మార్చేసిందా?", "visual": "rain falling on rows of old cannons in a green field"},
        {"text": "3,000 మంది|50,000 మందిని ఓడించారా?", "visual": "a huge army camp on a plain and a small one far away"}],
    "thumbnail_design": {
        "subject": ("close-up photograph of an old eighteenth-century bronze cannon barrel on a wooden carriage, covered in "
                    "rain drops, water running from its mouth, the whole cannon inside the frame with empty space on every "
                    "side, plain dark grey background with nothing else in it, ordinary overcast daylight"),
        "subject_style": "photo",
        "scene": ("real photograph of a wide green field beside a mango grove in Bengal under a grey monsoon sky, a white "
                  "stone monument small in the distance, calm cloudy sky on the right, wide angle, low camera, daylight"),
        "big": [["NO", "yellow"], [" BRITISH?", "white"]],
        "label": "INDIA ఎలా ఉండేది?",
        "tag": "PLASSEY  |  1757",
        "chips": [["3,000", "BEAT 50,000"], ["1/4", "OF WORLD GDP, 1700"]],
        "photos": [
            {"search": "File:Lord Clive meeting with Mir Jafar after the Battle of Plassey.jpg",
             "title_has": "Lord Clive meeting with Mir Jafar", "caption": "REAL: 1760s PAINTING"},
            {"search": "File:Plassey Monument.jpg", "title_has": "Plassey Monument", "caption": "REAL: PLASSEY MONUMENT"}]},
    "description": [
        ("బ్రిటిష్ వాళ్ళు ఇండియాకి రాకపోతే మనం ఎలా ఉండేవాళ్ళం? సెవెంటీన్ ఫిఫ్టీ సెవెన్, ప్లాసీలో ఒక్క వర్షం, ఒక సేనాని మౌనం "
         "కథని ఎలా మార్చాయి, దివానీ, బెంగాల్ కరువు, మైసూరు రాకెట్లు, ఇండియా మొదటి రైలు, జపాన్ మొదటి రైలు: జరిగిన చరిత్ర, "
         "ఊహ వేర్వేరుగా."),
        ("దాదాభాయ్ నౌరోజీ డ్రెయిన్ లెక్క, ఆంగస్ మ్యాడిసన్ అంచనాలు, ఆయన సొంత రెండు వైపుల ఊహ, బ్రాడ్‌బెర్రీ, గుప్తా కొత్త లెక్క: "
         "ఒకటి కంటే ఎక్కువ చరిత్రకారుల మాటలతో. చివర్లో ఈస్ట్ ఇండియా కంపెనీ పేరుకి వచ్చిన ట్విస్ట్."),
        ("What if the British had never come to India? This Telugu documentary keeps proven history and guesses apart: the "
         "rain and the secret deal at Plassey (1757), the diwani of 1765, the Bengal famine of 1770, Mysore's iron rockets "
         "and Congreve, India's first train (1853) beside Japan's first railway (1872), Dadabhai Naoroji's drain, Angus "
         "Maddison's estimates and his own two-sided counterfactual, and Broadberry, Custodis and Gupta's finding that the "
         "decline began earlier. Main sources: National Army Museum; Maddison, The World Economy (OECD 2001); Naoroji (1901); "
         "Broadberry, Custodis & Gupta (2015); NASA; Nippon.com.")],
    "tags": ["what if british never came to india", "british never came to india telugu", "battle of plassey telugu",
             "east india company telugu", "plassey 1757", "indian history telugu", "what if telugu",
             "dadabhai naoroji drain theory", "angus maddison india gdp", "mysore rockets", "first train in india 1853",
             "japan first railway 1872", "bengal famine 1770", "telugu documentary", "telugu facts"],
    "chapters": ["ఒక వర్షం మధ్యాహ్నం", "ప్రపంచంలో నాలుగో వంతు", "కంపెనీ రాజ్యం", "మొదటి దారి: ఎన్ని దేశాలు?",
                 "రైళ్ళు, జపాన్, డ్రెయిన్", "చరిత్రకారుల రెండు వాదనలు", "ఆఖరి ట్విస్ట్"],
    "sources": SOURCES,
    "comment": "బ్రిటిష్ వాళ్ళు రాకపోతే ఇండియా ఒకే దేశంగా ఉండేదా, ఎన్నో దేశాలుగా ఉండేదా? మీ ఊహ కామెంట్‌లో రాయండి.",
    "queue_order": 1,
    "clip_board": "british-never-came",
    "claims": CLAIMS,
    "shorts": SHORTS,
    "beats": BEATS,
}


def more() -> None:
    b = json.loads(OUT.read_text(encoding="utf-8"))
    out = []
    for start, span, title, comment in MORE:
        i = next(k for k, x in enumerate(b["beats"]) if x["narration"].startswith(start))
        out.append({"from": i, "to": i + span, "title": title, "comment": comment})
    b["more_shorts"] = out
    OUT.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("more_shorts:", [(m["from"], m["to"]) for m in out])


if __name__ == "__main__":
    if "--more" in sys.argv:
        more()
    else:
        OUT.write_text(json.dumps(BOARD, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(len(BEATS), "beats,", sum(len(x["narration"].split()) for x in BEATS), "words ->", OUT)
