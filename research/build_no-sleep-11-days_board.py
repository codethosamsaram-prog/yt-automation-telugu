"""Builds boards/queue/no-sleep-11-days.json: the channel's FIRST `whatif` script (CLAUDE.md WHAT IF RULES, owner 2026-12-26).

    python research/build_no-sleep-11-days_board.py [queue_order]
    python3.13 -m ytauto.cta boards/queue/no-sleep-11-days.json --before 68   # after every rebuild: the mid-video request

QUESTION: what if you did not sleep for 11 days? PULL: my own body (everyone knows one sleepless night) + a true person +
an ending nobody expects. Told as a clock (night 1, day 3, day 4, day 11, the long sleep, decades later) around one real
teenager, Randy Gardner (San Diego, 28 Dec 1963 - 8 Jan 1964), the best-documented case.
Brief: research/briefs/no-sleep-11-days.md (leads only). YouTube 26 Dec: Guinness's own English video 1.16 million, a teen-story video 435,082; in Telugu only general health talks ('what happens if you don't sleep', up to 20 lakh) and two Randy Gardner videos under 200 views: so ours is the 11-day human story, not a list of effects. Every page below was opened on 2026-12-26.
Left out (no strong or no second source, or sources disagree): the street-sign hallucination, the exact recovery minutes,
the later record holders and their hours, the year Guinness stopped (said as "1996 or 1997"), the six-hours-now detail.
His late insomnia is HIS OWN ACCOUNT (NPR, BBC, Guinness): told as his words, and the video says nobody proved the cause.
He is a private person: only what he said in public; AI stills never show his face (seen from behind or as a silhouette).
Safety (brief + CLAUDE.md): said early and again near the end, never try this; weeks of bad sleep = see a doctor.
npr.org refuses this session, so the 2024 NPR story is cited from its public-radio copy on KPBS (same text, "Copyright 2024 NPR").
"""
import sys

from board_dsl import Board, check, doc, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 2
b = Board(avoid="the face of a real person, a recognisable face, smartphones, modern cars, LED screens, text, logos, watermark, "
                "cartoon look, gore, blood, pills, syringes, horror monster")
S, P, F, B = b.ai, b.photo, b.film, b.beat

BOY = "a 17-year-old American boy in 1963 with short dark hair, plain grey sweater and jeans, seen from behind, face not visible"
FRIENDS = "two American teenage boys in 1963 sweaters, seen from behind, faces not visible"
NOBODY = "no people visible"
HOME = dict(setting="a small 1960s American family house in San Diego, wooden furniture, a desk with school books, a wall clock",
            weather="still night air indoors", light="one warm yellow desk lamp, deep shadows", grade="warm amber and deep blue, "
            "realistic 1960s documentary look, fine film grain", people=BOY, search="File:OBnightimecliffs.jpg")
TOWN = dict(setting="a quiet 1960s San Diego street near the Pacific, low houses, palm trees, old round-fendered cars",
            weather="cool clear winter air", light="soft late-afternoon sun", grade="faded warm 1960s colour film", people=NOBODY)
LAB = dict(setting="a 1960s US Navy hospital room, white walls, a metal hospital bed, a big grey brain-wave machine with paper chart",
           weather="still air indoors", light="cool white ceiling light and a pale window", grade="cool greens and whites, 1960s "
           "medical film look", people=NOBODY)
BRAIN = dict(setting="a dark scientific space", weather="no weather", light="soft blue glow from within", grade="deep blue and "
             "teal with warm highlights, clean science-documentary look", people=NOBODY)

GUIN = "https://www.guinnessworldrecords.com/news/2023/1/whats-the-limit-to-how-long-a-human-can-stay-awake-733188"
KPBS = ("https://www.kpbs.org/news/science-technology/2024/01/28/lessons-from-sleeplessness-the-60th-anniversary-of-randy-gardners-"
        "world-record")
WFAE = "https://www.wfae.org/2024-01-28/lessons-from-sleeplessness-the-60th-anniversary-of-randy-gardners-world-record"
BBC = "https://www.bbc.com/future/article/20180118-the-boy-who-stayed-awake-for-11-days"
NTIS = "https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD645678.xhtml"
UCLA = "https://teams.semel.ucla.edu/sites/default/files/sleep/pdf/Background.pdf"
GUL = "https://pubmed.ncbi.nlm.nih.gov/5939071/"
GULDOI = "https://doi.org/10.1001/archpsyc.1966.01730130031005"
ROSS = "https://pubmed.ncbi.nlm.nih.gov/14264871/"
STAN = "https://med.stanford.edu/news/all-news/2020/06/william-dement-giant-in-field-of-sleep-medicine-dies-at-91.html"
ALC = "https://pubmed.ncbi.nlm.nih.gov/10984335/"
ALCDOI = "https://doi.org/10.1136/oem.57.10.649"
ALCTXT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10984335&rettype=abstract&retmode=text"
RAT = "https://pubmed.ncbi.nlm.nih.gov/2928622/"
RATDOI = "https://doi.org/10.1093/sleep/12.1.13"
RATTXT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2928622&rettype=abstract&retmode=text"
RAT83 = "https://doi.org/10.1126/science.6857280"
GLY = "https://pubmed.ncbi.nlm.nih.gov/24136970/"
GLYDOI = "https://doi.org/10.1126/science.1241224"
GLYTXT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24136970&rettype=abstract&retmode=text"
HEALTH = "https://www.nhlbi.nih.gov/health/sleep-deprivation/health-effects"
HOWMUCH = "https://www.nhlbi.nih.gov/health/sleep/how-much-sleep"
DEBT = "https://www.nhlbi.nih.gov/health/sleep-deprivation/how-much-sleep"
PARU = "https://doi.org/10.5664/jcsm.5866"
WATSON = "https://doi.org/10.5664/jcsm.4758"
SPIEGEL = "https://doi.org/10.7326/0003-4819-141-11-200412070-00008"
VD = "https://doi.org/10.1093/sleep/26.2.117"
SF = "https://www.sleepfoundation.org/how-sleep-works/sleep-debt-and-catch-up-sleep"
OLD = "https://pubmed.ncbi.nlm.nih.gov/29852897/"
OLDDOI = "https://doi.org/10.5664/jcsm.7172"
OLDTXT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29852897&rettype=abstract&retmode=text"

SD, HNL, STF = [-117.16, 32.72], [-157.86, 21.31], [-122.17, 37.43]

# ================================================================ 0 HOOK: NIGHT ELEVEN
b.look(**HOME)
B("night", "పదకొండో రాత్రి. ఒక పదిహేడేళ్ల అబ్బాయి, ఇంకా కళ్ళు మూయలేదు.",
  "Padakondo raathri. Oka padhihedella abbaayi, inkaa kallu mooyaledhu.", 0, [
    S("an empty 1960s teenage bedroom at night, the bed still neatly made and untouched, a desk lamp glowing, a window with thin curtains",
      "nobody has slept in this bed for eleven nights", "smooth unwrinkled blanket, school books on the desk, the curtain moving slightly",
      "wide shot, 28 mm lens, eye level", people=NOBODY, label="NIGHT 11", te="పదకొండో రాత్రి", hero=True, frm="still", clip=(
          "an empty 1960s bedroom at night, the bed neatly made, a desk lamp glowing warm.",
          "the thin curtain at the window moves gently in a small breeze, the lamp light stays steady.",
          "the curtain settles, the room stays still and empty, the light stays steady to the end.",
          "locked camera, very slow push in", "only the curtain moves, everything else still", "a clock ticking, faint night wind"))])
B("264", "రెండు వందల అరవై నాలుగు గంటలు... ఒక్క నిమిషం కూడా నిద్ర లేదు.",
  "Rendu vandhala aravai naalugu gantalu... okka nimisham kooda nidhra ledhu.", 0, [
    S("a round 1960s wall clock in a dark room, its hands just past three", "time passing with no sleep", "cream clock face, thin black hands, "
      "lamp light on the glass", "tight close-up, 85 mm lens", people=NOBODY, label="264 HOURS", te="నిద్ర లేని గంటలు")])
B("proof", "డాక్టర్లు అతని మెదడుని దగ్గరుండి గమనించి, ఒక మెడికల్ పేపర్ రాశారు.",
  "Doctorlu athani medhaduni dhaggarundi gamaninchi, oka medical paper raasaaru.", 0,
  scene=doc("Psychiatric and EEG Observations on a Case of Prolonged (264 Hours) Wakefulness", "NTIS, US Government: " + NTIS,
            "264 HOURS AWAKE", ["The study reports psychiatric and sleep EEG observations after 264 hours of sleep deprivation in a normal, "
                                "17-year-old, white boy."], "after 264 hours of sleep deprivation"))
B("pinball", "వింత ఏంటంటే, ఆఖరి రోజుల్లో కూడా, ఒక సైంటిస్ట్‌తో పిన్‌బాల్ ఆడి, ప్రతి గేమ్ గెలిచాడు!",
  "Vintha entante, aakhari rojullo kooda, oka scientist tho pinball aadi, prathi game gelichaadu!", 0, [
    P("File:20080405-Vegas004-PinballHOF02.jpg")], reveal=True)
B("you", "మనం ఒక్క రాత్రి సరిగ్గా పడుకోకపోతేనే, మర్నాడు తల పట్టుకుంటాం.",
  "Manam okka raathri sariggaa padukokapothene, marnaadu thala pattukuntaam.", 0, [
    S("a young Indian student asleep with his head on an open textbook at a small desk at dawn, seen from behind", "after one sleepless night",
      "a steel tea glass, a table lamp still on, pale dawn at the window", setting="a small Hyderabad apartment room, a ceiling fan",
      people="an Indian college student in a cotton shirt, seen from behind, face not visible", light="grey dawn light and a yellow lamp")])
B("whatif", "మరి పదకొండు రోజులు నిద్ర లేకపోతే, మన ఒంటికి ఏమవుతుంది?",
  "Mari padakondu rojulu nidhra lekapothe, mana ontiki emavuthundhi?", 0, [
    S(BOY + ", sitting on the edge of a bed in a dark room, shoulders slumped", "the question of eleven days",
      "a lamp beside him, his shadow long on the wall", "medium shot from behind, 35 mm lens")])
B("imagine", "ఇది ఊహించుకుంటే భయమేస్తుంది. కానీ ఒక అబ్బాయి, నిజంగానే చేసి చూపించాడు.",
  "Idhi oohinchukunte bhayamesthundhi. Kaani oka abbaayi, nijangaane chesi choopinchaadu.", 0, [
    P("File:2010-07-20 Black windup alarm clock face.jpg")])
B("humble", "నేను డాక్టర్‌ని కాదు. అందుకే ఆ టైమ్‌లో రాసిన పేపర్లు, అతని సొంత మాటలతో, మీతో కలిసి తెలుసుకుంటాను.",
  "Nenu doctor ni kaadhu. Andhuke aa time lo raasina paperlu, athani sontha maatalatho, meetho kalisi thelusukuntaanu.", 0, [
    S("an old stack of 1960s medical journals and typed papers on a wooden desk under a lamp", "old papers, his own words",
      "yellowed pages, a pair of reading glasses, a pencil", "high three-quarter angle, 35 mm lens", people=NOBODY)])
B("warn", "ఒక్క మాట ముందే. ఇది ఎవరూ ట్రై చేయకూడని పని. ప్రాణానికే ప్రమాదం.",
  "Okka maata mundhe. Idhi evaroo try cheyakoodani pani. Praanaanike pramaadham.", 0, [
    S("a single unlit bedside lamp beside a neat pillow in soft darkness", "a calm warning", "white pillow, a folded blanket",
      people=NOBODY, light="very soft blue moonlight")])
B("end", "చివర్లో అతను నిద్రపోయాక జరిగింది వింతే. కానీ దశాబ్దాల తర్వాత జరిగింది, అంతకంటే షాకింగ్.",
  "Chivarlo athanu nidhrapoyaaka jarigindhi vinthe. Kaani dhashaabdhaala tharvaatha jarigindhi, anthakante shocking.", 0, [
    S(BOY.replace("17-year-old", "older").replace("in 1963 ", "") + ", an old man's silhouette at a dark window at night", "decades later",
      "a quiet bedroom, the window glowing blue", "medium shot from behind, 50 mm lens", people="an elderly man seen from behind as a dark "
      "silhouette, face not visible")])

# ================================================================ 1 THE COIN TOSS
b.look(**TOWN)
B("family", "రాండీ గార్డ్‌నర్. పదిహేడేళ్ల స్కూల్ స్టూడెంట్. మిలిటరీ కుటుంబం, ప్రతి రెండేళ్లకీ ఊరు మారాల్సిందే.",
  "Randy Gardner. Padhihedella school student. Military kutumbam, prathi rendellakee ooru maaraalsindhe.", 1, [
    S("a 1960s family car loaded with boxes parked outside a small new house with a palm tree", "a family that moves every two years",
      "cardboard boxes, a station wagon, a front lawn"), F("san diego beach", "File:The big wave.jpg", cue="ఊరు")])
B("sd", "ఆ చలికాలం వాళ్ళు దిగింది, సముద్రం ఒడ్డున ఉన్న శాన్ డియాగోలో.",
  "Aa chalikaalam vaallu dhigindhi, samudhram odduna unna San Diego lo.", 1, [P("File:Cabrillo Monument 04.JPG")])
B("fair", "ఏ ఊరు వెళ్ళినా, అక్కడి సైన్స్ ఫెయిర్‌లో పాల్గొనడం అతని అలవాటు.",
  "E ooru vellinaa, akkadi science fair lo paalgonadam athani alavaatu.", 1,
  scene=doc("Lessons from sleeplessness: The 60th anniversary of Randy Gardner's world record", "NPR, 28 January 2024: " + KPBS,
            "EVERY TOWN, A SCIENCE FAIR", ["His family had moved every two years, and in every town they lived in, Gardner made sure to enter "
                                          "the science fair."], "Gardner made sure to enter the science fair", style="news", outlet="NPR",
            date="28 Jan 2024"))
B("splash", "ఈసారి జరిగేది పదో గ్రేటర్ శాన్ డియాగో సైన్స్ ఫెయిర్. అందరూ మాట్లాడుకునేలా ఏదైనా చేయాలనుకున్నాడు.",
  "Eesaari jarigedhi padho Greater San Diego science fair. Andharoo maatlaadukunelaa edhainaa cheyaalanukunnaadu.", 1, [
    S("a hand-painted 1960s banner for a city science fair hanging over a school entrance", "the big science fair",
      "bright paint letters, palm trees, parked cars", "wide shot, 24 mm lens")])
B("nerd", "తనని తానే సైన్స్ నర్డ్ అని చెప్పుకునేవాడు. ఒకసారి పట్టుదల వస్తే, జవాబు దొరికేదాకా వదలడు.",
  "Thanani thaane science nerd ani cheppukunevaadu. Okasaari pattudhala vasthe, javaabu dhorikedhaakaa vadhaladu.", 1, [
    S(BOY + ", bent over a desk full of notebooks and a microscope at night", "a boy who never lets go", "notebooks, a small microscope, "
      "a lamp", "medium shot from behind, 35 mm lens", **HOME)])
B("dj", "అప్పుడే ఒక వార్త కంట పడింది. హవాయిలో ఒక రేడియో డీజే, రెండు వందల అరవై గంటలు నిద్రపోలేదు.",
  "Appude oka vaartha kanta padindhi. Hawaii lo oka radio DJ, rendu vandhala aravai gantalu nidhrapoledhu.", 1,
  scene=geomap([(HNL, "HONOLULU: 260 HOURS", 0.6), (SD, "SAN DIEGO", 2.4)], [(HNL, SD, 3.0)]))
B("beat", "రాండీ, బ్రూస్, జో. ముగ్గురు ఫ్రెండ్స్, ఆ రికార్డుని బద్దలు కొడదాం అనుకున్నారు.",
  "Randy, Bruce, Joe. Mugguru friends, aa recordni baddhalu kodadhaam anukunnaaru.", 1, [
    S("three teenage boys in 1960s clothes leaning over a notebook on a kitchen table, seen from behind", "the plan is made",
      "a notebook with a hand-drawn table, a pencil, glasses of milk", setting="a 1960s American kitchen", light="warm kitchen light at "
      "night", people="three American teenage boys in 1963 sweaters, seen from behind, faces not visible", label="3 FRIENDS")])
B("psychic", "మొదట వాళ్ళ ఐడియా వేరే. నిద్ర లేకపోతే అతీంద్రియ శక్తులు వస్తాయేమో అని టెస్ట్ చేద్దామనుకున్నారు!",
  "Modhata vaalla idea vere. Nidhra lekapothe atheendhriya shakthulu vasthaayemo ani test chesdhaamanukunnaaru!", 1, [
    S("a deck of 1960s cards with simple shapes (circle, star, wavy lines) spread on a kitchen table", "the first, wild idea",
      "plain white cards with black shapes, a pencil", "top-down view, 35 mm lens", setting="a 1960s American kitchen", light="one warm lamp",
      weather="still air indoors")])
B("real", "కానీ అది కొలవడం కుదరదని తెలిసింది. చివరికి మెదడు పనితీరు, ఆటలో స్పీడ్ మీదే ఫిక్స్ అయ్యారు.",
  "Kaani adhi kolavadam kudharadhani thelisindhi. Chivariki medhadu panitheeru, aatalo speed meedhe fix ayyaaru.", 1, [
    S("a 1960s notebook page with a hand-drawn table: hours awake, reaction time, memory test", "the real test plan",
      "neat pencil columns, a ruler", "top-down view, 35 mm lens", setting="a 1960s American kitchen", light="one warm lamp",
      weather="still air indoors")])
B("coin", "కానీ ఎవరు మేల్కొని ఉండాలి? ఒక కాయిన్ గాల్లోకి ఎగిరింది...",
  "Kaani evaru melkoni undaali? Oka coin gaalloki egirindhi...", 1, [
    S("a silver 1960s US quarter coin in mid-air above a kitchen table", "the coin toss that decides everything", "the coin catching "
      "the light, a blurred hand below", "extreme close-up, 100 mm lens", setting="a 1960s American kitchen", light="one warm lamp",
      weather="still air indoors")])
B("lost", "రాండీ ఓడిపోయాడు. ఓడినవాడే నిద్ర మానేయాలి.", "Randy odipoyaadu. Odinavaade nidhra maaneyaali.", 1, [
    S("a coin lying heads-up on a wooden table, a boy's hand resting beside it", "Randy lost", "scratched wood, soft shadow",
      "macro close-up, 85 mm lens", setting="a 1960s American kitchen", light="one warm lamp", weather="still air indoors")], reveal=True)
B("friends", "మిగతా ఇద్దరూ షిఫ్టులు వేసుకుని కాపలా కాశారు. అతని రియాక్షన్ టైమ్ కూడా రాసుకున్నారు.",
  "Migathaa iddharoo shiftulu vesukuni kaapalaa kaashaaru. Athani reaction time kooda raasukunnaaru.", 1, [
    S("a teenage boy with a stopwatch and a clipboard watching another boy at a table, both seen from behind", "keeping watch",
      "a 1960s stopwatch, pencil marks on a sheet", setting="a 1960s American living room", light="warm lamp light at night",
      weather="still air indoors", people=FRIENDS, cue="రియాక్షన్")])
B("rules", "నిద్ర రాకుండా మందులేమీ లేవు. అప్పుడప్పుడు ఒక కోక్, పెద్ద సౌండ్‌లో మ్యూజిక్, చల్లటి నీళ్ళ స్నానం. అంతే.",
  "Nidhra raakundaa mandhulemee levu. Appudappudu oka Coke, peddha sound lo music, challati neella snaanam. Anthe.", 1,
  scene=check("THE ONLY HELP", ("No pills", True, 0.8), ("A Coke now and then", True, 2.2), ("Loud music", True, 3.4),
              ("Cold showers", True, 4.6)))
B("start", "స్కూల్ సెలవుల్లో ఒక రోజు, ఆట మొదలైంది. ఆ కాయిన్ టాస్ ఏం చేయబోతోందో, ఎవరికి తెలుసు?",
  "School selavullo oka roju, aata modalaindhi. Aa coin toss em cheyabothondho, evariki thelusu?", 1, [
    S("a 1960s calendar on a kitchen wall with a date circled in pencil, morning light", "day one begins", "paper calendar, a pencil "
      "circle, a wall clock beside it", setting="a 1960s American kitchen", light="soft morning light", weather="still air indoors")])
B("day1", "మొదటి రోజు. అంతా మామూలే. మనం పరీక్షల ముందు రాత్రంతా చదివినట్టే.",
  "Modhati roju. Anthaa maamoole. Manam pareekshala mundhu raathranthaa chadhivinatte.", 1, [
    S("a pile of Indian exam textbooks, a steel tumbler of tea and a table lamp at 2 a.m.", "the all-nighter we all know",
      "highlighter pens, a wall clock at two", setting="a small Indian student room with a ceiling fan", light="one yellow table lamp",
      weather="warm still night", people=NOBODY, label="DAY 1")])
B("17h", "కానీ పదిహేడు గంటలు మేల్కొంటే చాలు, మెదడు స్పీడ్ తగ్గిపోతుంది.",
  "Kaani padhihedu gantalu melkonte chaalu, medhadu speed thaggipothundhi.", 1, [
    S("a glowing human brain made of soft light, its glow dimming on one side", "the brain slows down", "fine light threads, a few "
      "going dark", "medium shot, 50 mm lens", **BRAIN)])
B("drunk", "ఆస్ట్రేలియాలో ఒక స్టడీ చూసింది. పదిహేడు నుంచి పంతొమ్మిది గంటల తర్వాత, కొన్ని టెస్టుల్లో మెదడు తాగినవాళ్ళంత స్లో.",
  "Australia lo oka study choosindhi. Padhihedu nunchi panthommidhi gantala tharvaatha, konni testullo medhadu thaaginavaallantha slow.", 1,
  scene=doc("Moderate sleep deprivation produces impairments in cognitive and motor performance equivalent to legally prescribed levels of "
            "alcohol intoxication", "Occupational and Environmental Medicine (2000): " + ALC, "LIKE ALCOHOL",
            ["After 17-19 hours without sleep, corresponding to 2230 and 0100, performance on some tests was equivalent or worse than that "
             "at a BAC of 0.05%."], "performance on some tests was equivalent or worse"))
B("drunk2", "అంటే, ఒక్క రాత్రి నిద్ర మానేసి బస్సు నడిపే డ్రైవర్, కొంచెం మందు తాగి నడిపినట్టే.",
  "Ante, okka raathri nidhra maanesi bus nadipe driver, konchem mandhu thaagi nadipinatte.", 1, [
    S("an empty city bus at night on a wet Indian road, its headlights blurring", "a tired driver", "rain streaks, orange street lights",
      "wide shot, 35 mm lens", setting="a wet Hyderabad road at night", light="orange street lights and headlights", weather="light rain",
      people=NOBODY)])
B("day2", "రాండీకి మొదటి రెండు రోజులు పెద్ద ఇబ్బంది లేదు. ఆట సరదాగానే సాగింది.",
  "Randy ki modhati rendu rojulu peddha ibbandhi ledhu. Aata saradhaagaane saagindhi.", 1, [
    F("san diego ocean", "File:Torrey Pines cliffs.jpg")])

# ================================================================ 2 DAY THREE TO DAY FOUR
b.look(**HOME)
B("day3", "మూడో రోజు. కథ అడ్డం తిరిగింది. కడుపులో వికారం మొదలైంది.",
  "Moodo roju. Katha addam thirigindhi. Kadupulo vikaaram modalaindhi.", 2, [
    S(BOY + ", bent forward on a chair with one hand on his stomach", "nausea begins", "a glass of water on the table, pale light",
      "medium shot from behind, 35 mm lens", label="DAY 3")])
B("yourday3", "మనకైతే, ఈ పాటికి చిన్న పనికే ఎక్కువ టైమ్ పడుతుంది. రియాక్షన్ స్లో, తప్పులు ఎక్కువ.",
  "Manakaithe, ee paatiki chinna panike ekkuva time paduthundhi. Reaction slow, thappulu ekkuva.", 2, [
    S("a cup of tea knocked over on an office desk, papers wet, a tired hand reaching too late", "small mistakes pile up",
      "spilled tea, scattered papers", "tight close-up, 85 mm lens", setting="a small Indian office desk", light="flat tube light",
      grade="cool grey", weather="still air indoors", people="a tired man's hand only")])
B("allway", "తర్వాత అతనే చెప్పాడు. ఆ వికారం, ఎక్స్‌పెరిమెంట్ అయిపోయేదాకా వదల్లేదు.",
  "Tharvaatha athane cheppaadu. Aa vikaaram, experiment ayipoyedhaakaa vadhalledhu.", 2, [
    S("a half-empty glass of water and an untouched plate of food on a 1960s kitchen table", "he cannot eat", "cold toast, a fork, "
      "lamp light", "tight close-up, 85 mm lens", people=NOBODY)])
B("memory", "చిన్న చిన్న విషయాలు కూడా గుర్తుండటం లేదు. ఫ్రెండ్స్ చేసే మెమరీ టెస్టులు కష్టమైపోతున్నాయి.", "Chinna chinna vishayaalu kooda gurthundatam ledhu. Friends chese memory testulu kashtamaipothunnaayi.", 2, [
    S("ordinary household objects laid out on a bed: a comb, a key, a cup, a pencil, a spoon", "can he name them?", "a plain bedspread",
      "top-down view, 35 mm lens", people=NOBODY)])
B("alz", "తన మాటల్లో చెప్పాలంటే, చిన్న వయసులోనే మతిమరుపు జబ్బు వచ్చినట్టు అనిపించింది.",
  "Thana maatallo cheppaalante, chinna vayasulone mathimarupu jabbu vachinattu anipinchindhi.", 2, [
    S(BOY + ", holding his head in both hands at a desk", "his memory slips", "scattered papers, a lamp", "medium shot from behind")])
B("smell", "ఏదైనా వాసన దగ్గరికి తెస్తే వెనక్కి జరిగేవాడు. నేను భరించలేను అనేవాడు.",
  "Edhainaa vaasana dhaggariki thesthe venakki jarigevaadu. Nenu bharinchalenu anevaadu.", 2, [
    S("a small glass bottle held out towards a boy who leans away, both seen from the side, faces in shadow", "even smells are too much",
      "a lamp, a dark room", "medium shot, 50 mm lens", people=FRIENDS)])
B("debt", "డాక్టర్లు దీనికి ఒక పేరు పెట్టారు. స్లీప్ డెట్. అంటే నిద్ర అప్పు.",
  "Doctorlu dheeniki oka peru pettaaru. Sleep debt. Ante nidhra appu.", 2, [
    S("a glowing hourglass on a dark table, its sand running low", "the debt grows", "fine falling sand, soft blue rim light",
      "tight close-up, 85 mm lens", **BRAIN, label="SLEEP DEBT", te="నిద్ర అప్పు")])
B("debt2", "రోజుకి రెండు గంటలు తక్కువ పడుకుంటే, వారం తిరిగేసరికి పద్నాలుగు గంటల అప్పు.",
  "Rojuki rendu gantalu thakkuva padukunte, vaaram thirigesariki padhnaalugu gantala appu.", 2,
  scene=doc("How Much Sleep Is Enough?", "National Heart, Lung, and Blood Institute (NIH): " + DEBT, "14 HOURS IN A WEEK",
            ["For example, if you lose 2 hours of sleep each night, you'll have a sleep debt of 14 hours after a week."],
            "you'll have a sleep debt of 14 hours after a week"))
B("fewhours", "రోజుకి ఒకటి రెండు గంటలు తక్కువైనా చాలు. కొన్ని రాత్రుల తర్వాత, ఒకటి రెండు రోజులు అస్సలు పడుకోనంత దెబ్బ.",
  "Rojuki okati rendu gantalu thakkuvainaa chaalu. Konni raathrula tharvaatha, okati rendu rojulu assalu padukonantha dhebba.", 2, [
    S("a phone-free 1960s bedside table with a wind-up clock showing 2 a.m. and a half-read book", "a little sleep lost each night",
      "an open book face down, a clock", "tight close-up, 85 mm lens", people=NOBODY)])
B("debt3", "టీనేజ్ పిల్లలకి రోజూ ఎనిమిది నుంచి పది గంటల నిద్ర కావాలి. రాండీ అప్పు, రోజూ అంత పెరుగుతోంది.",
  "Teenage pillalaki rojoo enimidhi nunchi padhi gantala nidhra kaavaali. Randy appu, rojoo antha peruguthondhi.", 2, [
    S("a row of eleven empty pillows on a long white bed, fading into darkness", "the debt piles up night after night",
      "clean white pillows, soft shadows", "low wide shot, 24 mm lens", people=NOBODY, light="cold blue moonlight")])
B("micro", "ఇంకో ప్రమాదం కూడా ఉంది. మైక్రోస్లీప్. కళ్ళు తెరిచే ఉంటాయి, కానీ మెదడు కొన్ని సెకన్లు నిద్రపోతుంది.",
  "Inko pramaadham kooda undhi. Microsleep. Kallu therichi untaayi, kaani medhadu konni secondlu nidhrapothundhi.", 2,
  scene=doc("How Sleep Affects Your Health", "National Heart, Lung, and Blood Institute (NIH): " + HEALTH, "MICROSLEEP",
            ["Microsleep refers to brief moments of sleep that happen when you're normally awake.",
             "You can't control microsleep, and you might not be aware of it."], "You can't control microsleep"))
B("micro2", "బండి నడుపుతూ, దారిలో కొంత భాగం అసలు గుర్తు లేదా? అది మైక్రోస్లీప్ అయ్యుండొచ్చు.",
  "Bandi naduputhoo, dhaarilo kontha bhaagam asalu gurthu ledhaa? Adhi microsleep ayyundochu.", 2, [
    F("night highway", "File:Sandiego gaslampquarter (cropped).JPG")])
B("day4", "నాలుగో రోజు. పరిస్థితి ఇంకా దిగజారింది.", "Naalugo roju. Paristhithi inkaa dhigajaarindhi.", 2, [
    S(BOY + ", standing alone in a dim hallway, one hand on the wall", "the fourth sleepless day", "a long dark hallway, one ceiling bulb",
      "wide shot from behind, 28 mm lens", label="DAY 4")])
B("ross", "అతన్ని గమనిస్తున్న నేవీ డాక్టర్ జాన్ రాస్, ఒక షాకింగ్ విషయం రాశారు.",
  "Athanni gamanisthunna Navy doctor John Ross, oka shocking vishayam raashaaru.", 2, [
    S("a 1960s US Navy doctor's hands writing notes on a clipboard, a white coat sleeve, a stethoscope on the desk", "the doctor's notes",
      "neat handwriting, a fountain pen, a desk lamp", "tight close-up, 85 mm lens", people="a man's hands only, white coat sleeve")])
B("halluc", "రాండీకి లేనివి కనిపిస్తున్నాయి. లేనిది నిజమని నమ్ముతున్నాడు. ఏ విషయం మీదా మనసు నిలవడం లేదు.",
  "Randy ki lenivi kanipisthunnaayi. Lenidhi nijamani nammuthunnaadu. E vishayam meedhaa manasu nilavadam ledhu.", 2, [
    S("a dark 1960s living room where the shadow of a coat stand on the wall looks almost like a standing man", "seeing what is not there",
      "a coat stand, a lamp, a long strange shadow", "medium shot, 35 mm lens", people=NOBODY), ], reveal=True)
B("twist", "కానీ తర్వాత వచ్చిన ఇంకో సైంటిస్ట్, అంత పెద్ద సమస్యలేవీ చూడలేదు. రెండు రిపోర్టులు, రెండు కథలు.",
  "Kaani tharvaatha vachina inko scientist, antha peddha samasyalevee choodaledhu. Rendu reportlu, rendu kathalu.", 2, [
    S("two old typed medical reports side by side on a desk, one with heavy red pencil marks, one almost clean", "two reports disagree",
      "paper clips, a lamp, a pencil", "top-down view, 35 mm lens", people=NOBODY)])
B("who", "ఆ సైంటిస్ట్ ఎవరు? అంత దూరం నుంచి ఎందుకు కారులో వచ్చారు?",
  "Aa scientist evaru? Antha dhooram nunchi endhuku kaarulo vachaaru?", 2, [
    S("a 1960s sedan on an empty California coast highway at dusk, headlights on", "someone is coming",
      "the Pacific on one side, hills on the other", "wide shot, 24 mm lens", setting="an empty two-lane California coast road",
      light="orange dusk light", grade="faded warm 1960s colour film", weather="clear evening", people=NOBODY)])

# ================================================================ 3 THE SLEEP SCIENTIST
b.look(**TOWN)
B("papers", "రాండీ కథ లోకల్ పేపర్లలో వచ్చింది. రిపోర్టర్లు ఇంటి ముందు క్యూ కట్టారు.",
  "Randy katha local paperlalo vachindhi. Reporterlu inti mundhu queue kattaaru.", 3, [
    S("a 1960s newspaper lying folded on a front porch beside a milk bottle", "the story is out", "a rolled newspaper, a doormat",
      "low angle, 35 mm lens", light="soft morning sun")])
B("cameras", "అతనికి అదే మంచిదైంది. కెమెరాలు, ప్రశ్నలు... అవే నిద్ర రాకుండా ఆపాయట.",
  "Athaniki adhe manchidhaindhi. Cameralu, prashnalu... ave nidhra raakundaa aapaayata.", 3, [
    S("old 1960s press cameras with big flash bulbs on a front lawn at dusk, held by men seen from behind", "the reporters",
      "flash bulbs, notebooks, a crowd's backs", people="a few 1960s reporters in hats and suits seen from behind, faces not visible")])
B("stanford", "ఆ వార్త, చాలా దూరంలో ఉన్న స్టాన్‌ఫర్డ్ యూనివర్సిటీ దాకా వెళ్ళింది.",
  "Aa vaartha, chaalaa dhooramlo unna Stanford University dhaakaa vellindhi.", 3,
  scene=geomap([(SD, "SAN DIEGO", 0.5), (STF, "STANFORD", 2.0)], [(STF, SD, 2.6)]))
B("dement", "అక్కడ విలియం డిమెంట్ అనే యంగ్ సైంటిస్ట్ ఉన్నారు. నిద్ర మీద రీసెర్చ్ చేసేవారు.",
  "Akkada William Dement ane young scientist unnaaru. Nidhra meedha research chesevaaru.", 3, [
    P("File:Stanford Memorial Church (2025)-L1007381.jpg")])
B("father", "తర్వాత ఈ ప్రపంచం ఆయన్ని, ఫాదర్ ఆఫ్ స్లీప్ మెడిసిన్ అని పిలిచింది.",
  "Tharvaatha ee prapancham aayanni, Father of Sleep Medicine ani pilichindhi.", 3, [
    P("File:Stanford Memorial Church May 2011 HDR 1.jpg")])
B("rem", "మనం కలలు కనే నిద్రకి, ఆర్ ఈ ఎమ్ అనే పేరు పెట్టింది ఆయనే.",
  "Manam kalalu kane nidhraki, R E M ane peru pettindhi aayane.", 3, [
    S("closed human eyelids in the dark with the eyes moving beneath them, a faint blue glow", "the dreaming sleep",
      "soft skin, eyelashes, blue light", "extreme close-up, 100 mm lens", **BRAIN, label="REM SLEEP", te="కలల నిద్ర")])
B("only", "ఆయనే తర్వాత ఒక మాట అన్నారు. అప్పట్లో నిద్ర మీద రీసెర్చ్ చేసిన మనిషి, బహుశా నేనొక్కడినే.",
  "Aayane tharvaatha oka maata annaaru. Appatlo nidhra meedha research chesina manishi, bahushaa nenokkadine.", 3,
  scene=doc("The boy who stayed awake for 11 days", "BBC Future, 18 January 2018: " + BBC, "THE ONLY ONE",
            ["I was probably the only person on the planet at the time who had actually done sleep research"],
            "the only person on the planet"))
B("parents", "రాండీ అమ్మానాన్నలు భయపడిపోయారు. అప్పటికి ఎవరికీ జవాబు తెలియని ప్రశ్న ఒకటి ఉంది.",
  "Randy ammaanaannalu bhayapadipoyaaru. Appatiki evarikee javaabu theliyani prashna okati undhi.", 3, [
    S("a worried 1960s mother and father standing at a kitchen doorway at night, seen from behind as dark shapes", "the parents' fear",
      "a light on in the kitchen, a dark hallway", people="a 1960s American couple seen from behind, faces not visible",
      setting="a 1960s American house at night", light="one kitchen light")])
B("die", "చాలా రోజులు నిద్రపోకపోతే... మనిషి చనిపోతాడా?", "Chaalaa rojulu nidhrapokapothe... manishi chanipothaadaa?", 3, [
    S("an empty hospital chair beside a dark window, a single clock on the wall", "the question nobody could answer",
      "a cold window, a clock, long shadows", "wide shot, 28 mm lens", **LAB, label="WILL HE DIE?", te="చనిపోతాడా?")], reveal=True)
B("relief", "సైంటిస్ట్ వస్తున్నాడని తెలిసి, అమ్మానాన్నల గుండె కొంచెం కుదుటపడింది.",
  "Scientist vasthunnaadani thelisi, ammaanaannala gunde konchem kudhutapadindhi.", 3, [
    S("a warm kitchen at night with two coffee cups on the table and a telephone just put down", "the parents breathe again",
      "a rotary phone, two cups, a lamp", "medium shot, 35 mm lens", setting="a 1960s American kitchen at night", light="warm kitchen light",
      weather="still air indoors")])
B("drive", "డిమెంట్ కారు వేసుకుని శాన్ డియాగో వచ్చారు. రాండీకి తోడుగా నిలిచారు.",
  "Dement kaaru vesukuni San Diego vachaaru. Randy ki thodugaa nilichaaru.", 3, [
    F("san diego street", "File:OBnightimecliffs.jpg")])
B("prank", "కొన్ని పేపర్లు దీన్ని పిల్లల చిలిపి పనిలా రాశాయి. ఆ ముగ్గురు మాత్రం చాలా సీరియస్‌గా తీసుకున్నారు.",
  "Konni paperlu dheenni pillala chilipi panilaa raashaayi. Aa mugguru maathram chaalaa serious gaa theesukunnaaru.", 3, [
    S("a 1960s newspaper page folded on a table beside a teenager's notebook full of careful notes", "a prank to some, science to them",
      "newsprint, a notebook, a pencil", "top-down view, 35 mm lens", setting="a 1960s American kitchen", light="morning light",
      weather="still air indoors")])
B("nights", "పగలు ఎలాగోలా గడిచేది. రాత్రే అసలు యుద్ధం. చేయడానికి ఏ పనీ ఉండదు.",
  "Pagalu elaagolaa gadichedhi. Raathre asalu yuddham. Cheyadaaniki e panee undadhu.", 3, [
    S("a dark quiet 1960s suburban street at 3 a.m., one porch light on", "the long nights", "palm trees, parked cars, a lone street lamp",
      "wide shot, 24 mm lens", light="a single street lamp and a porch light", weather="cold still night"), P("File:OBnightimecliffs.jpg", cue="యుద్ధం")])
B("close", "కళ్ళు మూసిన మరుక్షణం, రాండీ నిద్రలోకి జారిపోయేవాడు. అందుకే ఒక్క క్షణం కూడా ఒంటరిగా వదల్లేదు.",
  "Kallu moosina marukshanam, Randy nidhraloki jaaripoyevaadu. Andhuke okka kshanam kooda ontarigaa vadhalledhu.", 3,
  scene=doc("The boy who stayed awake for 11 days", "BBC Future, 18 January 2018: " + BBC, "ONE BLINK",
            ["If he closed his eyes he would be immediately asleep."], "immediately asleep"))
B("court", "ఒంట్లో ఫిట్‌గా ఉండేవాడు. అందుకే అర్ధరాత్రి బాస్కెట్‌బాల్ కోర్టుకి తీసుకెళ్ళేవారు. బౌలింగ్‌కి కూడా.",
  "Ontlo fit gaa undevaadu. Andhuke ardharaathri basketball courtki theesukellevaaru. Bowling ki kooda.", 3, [
    S("an empty outdoor basketball court at midnight under one tall floodlight, a ball resting near the hoop", "basketball at midnight",
      "chain-link fence, moths around the light, the painted lines", "wide shot, 28 mm lens", light="one hard white floodlight",
      weather="cold still night", hero=False, frm="still", clip=(
          "an empty basketball court at night under one tall floodlight, a ball resting near the hoop.",
          "small moths circle slowly in the floodlight, the net sways a little.",
          "the court stays empty and still, the light stays steady to the end.",
          "locked wide camera, very slow push in", "only the moths and the net move", "night insects, a distant car"))])
B("better", "షాకింగ్ ఏంటంటే, రోజులు గడిచే కొద్దీ అతని బాస్కెట్‌బాల్ ఆట ఇంకా బాగైంది.",
  "Shocking entante, rojulu gadiche koddhee athani basketball aata inkaa baagaindhi.", 3, [
    S(BOY + ", a dark silhouette jumping towards a hoop under a floodlight", "he plays better", "the ball in the air, the net",
      "low wide shot from behind, 24 mm lens", light="one hard white floodlight", weather="cold night")])
B("maybe", "బహుశా రోజూ అంతగా ఆడటం వల్లనేమో. కానీ ఎవరూ ఊహించని విషయం అది.",
  "Bahushaa rojoo anthagaa aadatam vallanemo. Kaani evaroo oohinchani vishayam adhi.", 3, [
    F("basketball", "File:University of Maryland Pinball.jpg")])
B("arcade", "ఇంకో రాత్రి, పిన్‌బాల్ షాపుకి వెళ్ళారు. సైంటిస్ట్ వర్సెస్ నిద్రపోని అబ్బాయి.",
  "Inko raathri, pinball shopki vellaaru. Scientist versus nidhraponi abbaayi.", 3, [
    S("a single 1960s pinball machine glowing in a dark empty arcade, its lights blinking", "the pinball duel", "chrome legs, a lit "
      "backglass with abstract shapes, coloured bulbs", "medium shot, 35 mm lens", setting="a small dark 1960s amusement arcade",
      light="coloured lights from the machine only", weather="still air indoors", people=NOBODY, hero=True, frm="still", clip=(
          "a 1960s pinball machine glowing in a dark empty arcade.",
          "its small coloured bulbs blink on and off in a slow pattern, the glass shines.",
          "the bulbs keep blinking softly, the camera settles, the light stays steady to the end.",
          "slow push in", "only the bulbs blink", "electric hum, soft bell dings"))])
B("win", "ఎన్ని గేమ్స్ ఆడినా, గెలిచింది రాండీనే. ప్రతిసారీ!", "Enni games aadinaa, gelichindhi Randy ne. Prathisaaree!", 3, [
    P("File:Pinball - Flipperspel - In Malmö 1989.jpg")], reveal=True)
B("modest", "తర్వాత అడిగితే, రాండీ మామూలుగా అన్నాడు. చాలాసార్లు నేనే గెలిచాననుకుంటా అని.",
  "Tharvaatha adigithe, Randy maamoolugaa annaadu. Chaalaasaarlu nene gelichaananukuntaa ani.", 3,
  scene=doc("Lessons from sleeplessness: The 60th anniversary of Randy Gardner's world record", "NPR, 28 January 2024: " + KPBS,
            "\"I DID GOOD\"", ["\"I did good. I think I beat him most of the time.\""], "I think I beat him most of the time.",
            style="news", outlet="NPR", date="28 Jan 2024"))
B("sharp", "పదిరోజులు నిద్రపోని మెదడు, ఇంత షార్ప్‌గా ఎలా ఉంది? డిమెంట్‌కి అదే పెద్ద ప్రశ్న.",
  "Padhirojulu nidhraponi medhadu, intha sharp gaa elaa undhi? Dement ki adhe peddha prashna.", 3, [
    S("a glowing human brain made of light in darkness, some regions dim and others bright", "how is it still so sharp?",
      "light threads, dark patches, bright patches", "medium shot, 50 mm lens", **BRAIN)])
B("catnap", "ఒక జవాబు తర్వాత వచ్చింది. అతని మెదడు, కొంచెం కొంచెంగా కునుకు తీస్తూ ఉండేదని ఫ్రెండ్ బ్రూస్ చెప్తారు.",
  "Oka javaabu tharvaatha vachindhi. Athani medhadu, konchem konchemgaa kunuku theesthoo undedhani friend Bruce chepthaaru.", 3, [
    S("a glowing brain made of soft light where small patches switch off and on", "parts of the brain napping",
      "tiny lights going dark and bright", "high three-quarter angle, 28 mm lens", **BRAIN, label="CATNAPS", te="చిన్న కునుకులు")])

# ================================================================ 4 DAY ELEVEN AND THE LONG SLEEP
b.look(**HOME)
B("late", "చివరి రోజులకి వచ్చేసరికి, ఆలోచన, జ్ఞాపకం, ఉత్సాహం, చేతుల కంట్రోల్... అన్నీ దెబ్బతిన్నాయి.",
  "Chivari rojulaki vachesariki, aalochana, gnaapakam, uthsaaham, chethula control... anni dhebbathinnaayi.", 4, [
    S(BOY + ", fumbling to button his sweater with clumsy fingers", "even small tasks are hard", "a loose button, a dim room",
      "tight close-up from behind his shoulder, 85 mm lens")])
B("body", "కానీ ఒక వింత. ఒంట్లో బలం తగ్గలేదు. దెబ్బ తిన్నది మనసే.",
  "Kaani oka vintha. Ontlo balam thaggaledhu. Dhebba thinnadhi manase.", 4,
  scene=check("WHAT 11 DAYS DID", ("Body: fine", True, 0.6), ("Memory", False, 1.6), ("Mood", False, 2.4), ("Focus", False, 3.2)))
B("cross", "ఎంత ఎక్కువసేపు మేల్కొంటే, అంత చిరాకు పెరిగింది అని తనే ఒప్పుకున్నాడు.",
  "Entha ekkuvasepu melkonte, antha chiraaku perigindhi ani thane oppukunnaadu.", 4, [
    S(BOY + ", sitting hunched at a table, one fist clenched", "temper rising", "a slammed book, a lamp", "medium shot from behind")])
B("jan8", "పదకొండో రోజు. జనవరి ఎనిమిది, నైంటీన్ సిక్స్టీ ఫోర్. అతనికి కోపం ముక్కు మీదే ఉంది.",
  "Padakondo roju. January enimidhi, nineteen sixty four. Athaniki kopam mukku meedhe undhi.", 4, [
    S("a 1964 wall calendar with January 8 circled hard in red pencil", "the last day", "paper calendar, red circle, a clock beside it",
      "tight close-up, 85 mm lens", people=NOBODY, label="JAN 8, 1964")])
B("snap", "ఒకే ప్రశ్న మళ్ళీ మళ్ళీ అడిగిన రిపోర్టర్ల మీద విసుక్కున్నాడు.",
  "Oke prashna malli malli adigina reporterla meedha visukkunnaadu.", 4,
  scene=doc("Lessons from sleeplessness: The 60th anniversary of Randy Gardner's world record", "NPR, 28 January 2024: " + KPBS,
            "DAY 11", ["\"I had a very short fuse on day 11. I remember snapping at reporters.\""], "I remember snapping at reporters.",
            style="news", outlet="NPR", date="28 Jan 2024"))
B("brat", "తర్వాత తనే నవ్వుతూ చెప్పాడు. ఆ రోజు నేను ఒక పొగరుబోతు పిల్లాడిలా ఉన్నాను అని.",
  "Tharvaatha thane navvuthoo cheppaadu. Aa roju nenu oka pogaruboathu pillaadilaa unnaanu ani.", 4, [
    S("a 1960s microphone on a stand on a porch, a crowd blurred behind", "the press conference", "chrome microphone, cables",
      "tight close-up, 85 mm lens", setting="the front porch of a small 1960s San Diego house", light="evening light", people=NOBODY)])
B("record", "రెండు వందల అరవై నాలుగు గంటలు పూర్తి. డీజే రికార్డు బద్దలైంది.",
  "Rendu vandhala aravai naalugu gantalu poorthi. DJ record baddhalaindhi.", 4, [
    S("a 1960s stopwatch in a teenager's hand held up high against a night sky", "the record is broken", "the needle at the top",
      "low angle, 50 mm lens", people="a teenager's hand only", light="porch light and dark sky", label="NEW RECORD")], reveal=True)
B("crowd", "ఇంటి బయట పెద్ద గుంపు. ముగ్గురు టీనేజ్ పిల్లలు, ప్రెస్ మీట్‌లో ప్రశ్నలకి జవాబులు చెప్పారు.",
  "Inti bayata peddha gumpu. Mugguru teenage pillalu, press meet lo prashnalaki javaabulu cheppaaru.", 4, [
    S("a crowd of 1960s people on a suburban lawn at night facing a lit front porch, seen from behind", "the crowd outside",
      "hats, coats, a lit porch", "wide shot from behind, 24 mm lens", setting="a 1960s San Diego street at night",
      people="a 1960s crowd seen from behind, faces not visible", light="porch lights and street lamps")])
B("hosp", "రాండీని నేరుగా నేవీ హాస్పిటల్‌కి తీసుకెళ్ళారు. పదకొండు రోజులు మేల్కొన్నాక, ఇంటికి కాదు.",
  "Randy ni neragaa Navy hospital ki theesukellaaru. Padakondu rojulu melkonnaaka, intiki kaadhu.", 4, [
    P("File:San Diego, CA Old Naval Hospital aerial, 1950s.jpg")])
B("eeg", "తలకి వైర్లు తగిలించారు. మెదడు తరంగాల్ని ఒక మెషీన్ కాగితం మీద గీస్తోంది.",
  "Thalaki wirelu thagilinchaaru. Medhadu tharangaalni oka machine kaagitham meedha geesthondhi.", 4, [
    S("a 1960s brain-wave machine drawing wavy ink lines on a moving paper roll", "watching his brain", "six thin pens, wavy black lines",
      "tight close-up, 85 mm lens", **LAB), P("File:EEG Experiment.jpg", cue="వైర్లు")])
B("how", "అందరి మనసులో ఒకటే ప్రశ్న. పదకొండు రోజుల నిద్ర బాకీ ఉంది. ఇప్పుడు ఎన్ని రోజులు పడుకుంటాడు?",
  "Andhari manasulo okate prashna. Padakondu rojula nidhra baakee undhi. Ippudu enni rojulu padukuntaadu?", 4, [
    P("File:San Diego, CA Old Naval Hospital Administration Building 1955.jpg")])
B("guess", "రెండు రోజులా? మూడు రోజులా? లేక వారం మొత్తం లేవడా?",
  "Rendu rojulaa? Moodu rojulaa? Leka vaaram motham levadaa?", 4, [
    S("a white hospital bed by a window at night, the sheets turned down and waiting", "how long will he sleep?",
      "crisp white sheets, a metal frame", "wide shot, 28 mm lens", **LAB)])
B("14", "లెక్క తప్పింది. రాండీ పడుకుంది, పద్నాలుగు గంటలే!",
  "Lekka thappindhi. Randy padukundhi, padhnaalugu gantale!", 4,
  scene=doc("Lessons from sleeplessness: The 60th anniversary of Randy Gardner's world record", "NPR, 28 January 2024: " + KPBS,
            "ONLY 14 HOURS", ["So, at the naval hospital, Gardner slept for 14 hours."], "Gardner slept for 14 hours",
            style="news", outlet="NPR", date="28 Jan 2024"), reveal=True, callout="14 h")
B("bath", "అది కూడా, బాత్రూమ్‌కి వెళ్ళాల్సి వచ్చి లేచాడట. లేకపోతే ఇంకా పడుకునేవాడేమో.", "Adhi kooda, bathroom ki vellaalsi vachi lechaadata. Lekapothe inkaa padukunevaademo.", 4, [
    S("morning light falling across an empty, rumpled hospital bed", "he wakes up", "dust in the light, a rumpled sheet",
      "wide shot, 28 mm lens", **{**LAB, "light": "warm morning sun through the window"}, frm="still", clip=(
          "an empty rumpled hospital bed in a quiet room, morning sun through a window.",
          "fine dust drifts slowly through the beam of sunlight, the curtain stirs.",
          "the sunlight stays warm and steady to the end, the room stays still.",
          "locked camera, very slow push in", "only dust and the curtain move", "birds outside, a soft hum"))])
B("groggy", "లేచాక ఎలా ఉంది అంటే, కొంచెం మత్తుగా... మామూలుగా నిద్ర లేచిన మనిషి కంటే ఎక్కువేమీ కాదు అన్నాడు.",
  "Lechaaka elaa undhi ante, konchem matthugaa... maamoolugaa nidhra lechina manishi kante ekkuvemee kaadhu annaadu.", 4, [
    P("File:Polysomnography tester.jpg")])
B("remup", "ఆ మొదటి రాత్రి, కలలు వచ్చే ఆర్ ఈ ఎమ్ నిద్ర ఒక్కసారిగా పెరిగిపోయింది.",
  "Aa modhati raathri, kalalu vache R E M nidhra okkasaarigaa perigipoyindhi.", 4, [
    S("a paper brain-wave chart with fast, dense, tall zigzag lines filling a whole section", "a flood of dream sleep",
      "black ink zigzags, a red pencil mark", "top-down view, 35 mm lens", **LAB, label="REM SURGE", te="కలల నిద్ర పెరిగింది")])
B("remback", "మిస్ అయిన కలల్ని మెదడు ముందు తీర్చుకున్నట్టు. రోజులు గడిచేసరికి అంతా మామూలైంది.",
  "Miss ayina kalalni medhadu mundhu theerchukunnattu. Rojulu gadichesariki anthaa maamoolaindhi.", 4, [
    S("a soft dream-like scene of a calm moonlit sea under stars, gentle and peaceful", "the brain catches up on dreams",
      "silver moon path on water, stars", "wide shot, 24 mm lens", setting="a calm open sea at night", light="silver moonlight",
      grade="soft blue and silver", weather="calm clear night", people=NOBODY)])
B("school", "ఆ తర్వాత ఏం చేశాడో తెలుసా? లేచి, సరాసరి స్కూల్‌కి వెళ్ళిపోయాడు!",
  "Aa tharvaatha em chesaado thelusaa? Lechi, saraasari school ki vellipoyaadu!", 4, [
    S(BOY + ", walking away down a sunny 1960s school path with books under his arm", "back to school", "palm trees, a low school "
      "building, morning sun", "wide shot from behind, 28 mm lens", **TOWN | {"people": BOY})])
B("nopsy", "డిమెంట్ టీమ్ పేపర్ తేల్చి చెప్పింది. అతనికి పిచ్చి లాంటిదేమీ రాలేదు.",
  "Dement team paper thelchi cheppindhi. Athaniki picchi laantidhemee raaledhu.", 4,
  scene=doc("Psychiatric and EEG Observations on a Case of Prolonged (264 Hours) Wakefulness", "NTIS, US Government: " + NTIS,
            "NO PSYCHOSIS", ["Our subject developed some behavioral changes frequently reported as characteristic of sleep deprivation, but "
                             "the so-called psychosis of sleep deprivation did not develop."], "did not develop"))
B("prize", "సైన్స్ ఫెయిర్‌లో ఆ ముగ్గురికీ ఫస్ట్ ప్రైజ్ వచ్చింది. కాయిన్ టాస్ ఓడినవాడు, ఫెయిర్ గెలిచాడు.", "Science fair lo aa mugguriki first prize vachindhi. Coin toss odinavaadu, fair gelichaadu.", 4, [
    S("a blue first-place ribbon pinned to a 1960s science-fair poster about sleep", "the science-fair first prize", "a hand-drawn chart, a blue ribbon",
      "tight close-up, 85 mm lens", setting="a 1960s American high-school gym", light="bright gym lights", weather="still air indoors",
      people=NOBODY, label="1ST PRIZE")])
B("happy", "హ్యాపీ ఎండింగ్ లా ఉంది కదా? ఆగండి. కథ ఇక్కడితో ఆగలేదు.",
  "Happy ending laa undhi kadhaa? Aagandi. Katha ikkaditho aagaledhu.", 4, [
    S(BOY.replace("17-year-old", "older").replace("in 1963 ", "") + ", a man's silhouette in a dark doorway", "the story is not over",
      "a dark hall, a thin line of light", "medium shot from behind, 50 mm lens", people="a man seen from behind as a dark silhouette, "
      "face not visible")])

# ================================================================ 5 WHY WE MUST SLEEP
b.look(**BRAIN)
B("tried", "తర్వాత చాలామంది ఈ రికార్డు కోసం పోటీ పడ్డారు. కొంతమంది రాకింగ్ చెయిర్లలో ఊగుతూ రోజుల తరబడి మేల్కొన్నారు.", "Tharvaatha chaalaamandhi ee record kosam poti paddaaru. Konthamandhi rocking chairlalo ooguthoo rojula tharabadi melkonnaaru.", 5, [
    S("a row of empty wooden rocking chairs in a dim restaurant window at night", "the race to stay awake", "a neon glow outside, "
      "rocking chairs", "wide shot, 28 mm lens", setting="a 1970s small-town restaurant window", light="dim neon and a street lamp",
      grade="faded warm film", weather="still night", people=NOBODY)])
B("guinness", "కానీ తర్వాత, గిన్నిస్ వాళ్ళే ఈ రికార్డుని లెక్కపెట్టడం ఆపేశారు. ఆరోగ్యానికి ప్రమాదం అని వాళ్ళే చెప్తారు.",
  "Kaani tharvaatha, Guinness vaalle ee recordni lekkapettadam aapeshaaru. Aarogyaaniki pramaadham ani vaalle chepthaaru.", 5, [
    S("an old thick record book closed on a desk with a pen laid across it", "this record is closed", "worn leather cover, a pen",
      "tight close-up, 85 mm lens", setting="a quiet office desk", light="one desk lamp", grade="warm sepia", weather="still air indoors",
      label="RECORD CLOSED", te="రికార్డు మూసేశారు")])
B("year", "ఏ సంవత్సరం ఆపారో కూడా క్లారిటీ లేదు. నైంటీన్ నైంటీ సిక్స్ అని ఒకచోట, నైంటీ సెవెన్ అని ఇంకోచోట.",
  "E samvathsaram aapaaro kooda clarity ledhu. Nineteen ninety six ani okachota, ninety seven ani inkochota.", 5, [
    S("two old calendars side by side, one for 1996 and one for 1997, on a cork board", "two different years in the sources", "pins, paper, soft shadow",
      "medium shot, 35 mm lens", setting="an office cork board", light="soft daylight", grade="neutral", weather="still air indoors")])
B("why", "ఇప్పుడు పెద్ద ప్రశ్న. నిద్ర ఎందుకు ఇంత ముఖ్యం? మొదటి జవాబు ఎలుకల నుంచి వచ్చింది.",
  "Ippudu peddha prashna. Nidhra endhuku intha mukhyam? Modhati javaabu elukala nunchi vachindhi.", 5, [
    P("File:Wistar rat.jpg")])
B("rats", "షికాగో యూనివర్సిటీలో, సైంటిస్టులు ఒక తిరిగే డిస్క్ మీద పది ఎలుకల్ని అస్సలు నిద్రపోనివ్వలేదు.",
  "Chicago University lo, scientistlu oka thirige disk meedha padhi elukalni assalu nidhraponivvaledhu.", 5, [
    S("a clean 1980s university animal lab with small cages under soft light, empty corridor", "the rat study", "steel shelves, "
      "small cages, a clipboard", "wide shot, 28 mm lens", setting="a 1980s American university laboratory", light="soft white lab light",
      grade="cool clinical whites", weather="still air indoors")])
B("ratsdie", "పదకొండు నుంచి ముప్పై రెండు రోజుల్లో... అన్నీ చనిపోయాయి, లేదా చావు అంచుకి వచ్చాయి.",
  "Padakondu nunchi muppai rendu rojullo... anni chanipoyaayi, ledhaa chaavu anchuki vachaayi.", 5,
  scene=doc("Sleep deprivation in the rat: III. Total sleep deprivation", "Sleep (1989), University of Chicago: " + RAT, "11-32 DAYS",
            ["All TSD rats died or were sacrificed when death seemed imminent within 11-32 days."], "within 11-32 days"),
  reveal=True, callout="11-32 days")
B("control", "పక్కనే, అదే సెటప్‌లో ఉన్నా నిద్రపోనిచ్చిన ఎలుకలు మాత్రం ఆరోగ్యంగానే ఉన్నాయి.",
  "Pakkane, adhe setup lo unnaa nidhraponichina elukalu maathram aarogyamgaane unnaayi.", 5, [
    S("a quiet lab cage with a small white rat curled up asleep in soft bedding", "the rats that could sleep", "wood shavings, "
      "a water bottle", "tight close-up, 85 mm lens", setting="a 1980s university laboratory", light="soft white lab light",
      grade="cool clinical whites")])
B("nocause", "షాకింగ్ ఏంటంటే, చావుకి ఒక స్పష్టమైన కారణం, శరీరంలో ఎక్కడా దొరకలేదు.",
  "Shocking entante, chaavuki oka spashtamaina kaaranam, shareeramlo ekkadaa dhorakaledhu.", 5, [
    S("an empty lab bench with a microscope and closed notebooks under one lamp at night", "no clear cause", "a microscope, "
      "folded notes", "medium shot, 50 mm lens", setting="a 1980s university laboratory", light="one desk lamp", grade="cool whites")])
B("ate", "అవి మామూలు కంటే ఎక్కువే తిన్నాయి. అయినా బరువు తగ్గిపోయాయి.", "Avi maamoolu kante ekkuve thinnaayi. Ayinaa baruvu thaggipoyaayi.", 5, [
    S("a small steel food bowl full of pellets beside an empty cage, soft light", "eating more, weighing less", "food pellets, steel bowl",
      "tight close-up, 85 mm lens", setting="a 1980s university laboratory", light="soft white lab light", grade="cool whites")])
B("energy", "ఒంట్లో శక్తి, మామూలు కంటే రెండింతలకి పైగా ఖర్చయిపోయింది. ఇంజన్ ఆపకుండా తిప్పుతున్న బండిలా.",
  "Ontlo shakthi, maamoolu kante rendinthalaki paigaa kharchayipoyindhi. Engine aapakundaa thipputhunna bandilaa.", 5, [
    S("a glowing body-shaped outline made of light burning bright orange, like an engine running hot", "energy burning away",
      "sparks of orange light, dark background", "medium shot, 50 mm lens")])
B("nohuman", "మనుషుల మీద ఇలాంటి టెస్ట్ ఎవరూ చేయరు. చేయకూడదు కూడా.", "Manushula meedha ilaanti test evaroo cheyaru. Cheyakoodadhu kooda.", 5, [
    S("an empty hospital room door left closed, a red light above it switched off", "never on people", "a closed door, a quiet corridor",
      "wide shot, 28 mm lens", **LAB)])
B("clean", "మరి నిద్రలో మెదడు ఏం చేస్తుంది? రెండు వేల పదమూడులో ఒక మంచి క్లూ దొరికింది.",
  "Mari nidhralo medhadu em chesthundhi? Rendu vela padhamoodulo oka manchi clue dhorikindhi.", 5, [
    P("File:Astrocytes.jpg")])
B("gap", "ఎలుకల మెదడుని లైవ్‌గా చూశారు. నిద్రలో, మెదడు కణాల మధ్య ఖాళీ అరవై శాతం పెరిగింది.",
  "Elukala medhaduni live gaa choosaaru. Nidhralo, medhadu kanaala madhya khaalee aravai shaatham perigindhi.", 5,
  scene=doc("Sleep drives metabolite clearance from the adult brain", "Science (2013): " + GLY, "+60% SPACE",
            ["we show that natural sleep or anesthesia are associated with a 60% increase in the interstitial space"],
            "a 60% increase in the interstitial space"), callout="+60%")
B("wash", "ఆ ఖాళీలోంచి ద్రవం పారుతూ, పగలంతా పోగైన చెత్తని కడిగేస్తుంది.",
  "Aa khaaleelonchi dhravam paaruthoo, pagalanthaa pogaina chetthani kadigesthundhi.", 5, [
    S("clear glowing fluid flowing gently between soft brain cells, carrying tiny dark specks away", "the night wash",
      "soft cells, glowing streams, drifting specks", "macro view, 100 mm lens", frm="still", clip=(
          "soft glowing brain cells with thin channels of clear fluid between them.",
          "the clear fluid flows slowly through the channels, carrying tiny dark specks away.",
          "the flow continues gently, the blue glow stays steady to the end.",
          "slow drift forward", "slow smooth liquid flow, specks drift with it", "a soft low whoosh"))])
B("broom", "అంటే మనం పడుకున్నప్పుడు, మెదడు ఇల్లు ఊడ్చుకుంటుంది. రోజూ రాత్రి.",
  "Ante manam padukunnappudu, medhadu illu oodchukuntundhi. Rojoo raathri.", 5, [
    S("an old Indian broom resting against a clean swept courtyard floor at night, a lamp in a niche", "the brain sweeps its house",
      "a coconut-leaf broom, swept red floor, a small oil lamp", "medium shot, 35 mm lens", setting="a traditional Andhra house courtyard",
      light="one small oil lamp", grade="warm amber and deep blue", weather="warm still night")])
B("amyloid", "కడిగేసే చెత్తలో ఒకటి, బీటా అమైలాయిడ్ అనే ప్రొటీన్. మెదడుకి హాని చేయగల చెత్త అది.",
  "Kadigese chetthalo okati, beta amyloid ane protein. Medhaduki haani cheyagala chettha adhi.", 5, [
    S("tiny dark clumps of protein drifting among glowing brain cells", "the waste that sleep washes out", "dark specks, blue glowing cells",
      "macro view, 100 mm lens", label="BETA-AMYLOID")])
B("hunger", "నిద్ర తక్కువైతే, ఆకలి హార్మోన్ పెరుగుతుంది. కడుపు నిండింది అనే సిగ్నల్ తగ్గుతుంది.",
  "Nidhra thakkuvaithe, aakali hormone peruguthundhi. Kadupu nindindhi ane signal thagguthundhi.", 5, [
    S("a late-night plate of fried snacks and a sweet on a kitchen counter under a fridge light", "night hunger", "samosas, a jalebi, "
      "a fridge door open", "medium shot, 35 mm lens", setting="a small Indian kitchen at night", light="cold fridge light",
      grade="cool blue with warm food", weather="still night")])
B("sugar", "బ్లడ్ షుగర్ పెరుగుతుంది, డయాబెటిస్ రిస్క్ పెరగొచ్చు. ఇన్ఫెక్షన్లతో పోరాడే శక్తి తగ్గుతుంది.",
  "Blood sugar peruguthundhi, diabetes risk peragochu. Infectionlatho poraade shakthi thagguthundhi.", 5, [
    S("a glowing shield made of tiny white cells around a body outline, the shield thinning", "the body's defence weakens",
      "white cells, thin gaps", "medium shot, 50 mm lens")])
B("crash", "నిద్రమత్తులో బండి నడపడం, తాగి నడిపినంత ప్రమాదం. ఇంకా ఎక్కువే కావచ్చు. అమెరికా ప్రభుత్వ హెల్త్ ఇన్‌స్టిట్యూట్ హెచ్చరిక ఇది.",
  "Nidhramatthulo bandi nadapadam, thaagi nadipinantha pramaadham. Inkaa ekkuve kaavachu. America prabhuthva health institute hecharika idhi.", 5,
  scene=doc("How Sleep Affects Your Health", "National Heart, Lung, and Blood Institute (NIH): " + HEALTH, "AS BAD AS DRUNK",
            ["Yet studies show that sleep deficiency harms your driving ability as much or more than being drunk."],
            "as much or more than being drunk"))
B("randy?", "మరి రాండీ సంగతేంటి? అతనికి నిజంగా ఏమీ కాలేదా? ఇక్కడే అసలు ట్విస్ట్.",
  "Mari Randy sangathenti? Athaniki nijangaa emee kaaledhaa? Ikkade asalu twist.", 5, [
    S(BOY.replace("17-year-old", "grown").replace("in 1963 ", "") + ", a man's silhouette at a window at night", "what happened to Randy?",
      "a dark room, blue night outside", "medium shot from behind, 50 mm lens", setting="a quiet bedroom at night",
      light="blue window light", grade="deep blue", weather="still night", people="a man seen from behind as a dark silhouette, "
      "face not visible")])

# ================================================================ 6 DECADES LATER
b.look(**HOME | dict(people="an elderly man seen from behind as a dark silhouette, face not visible"))
B("life", "రాండీ జీవితం మళ్ళీ మామూలుగా సాగింది. పదకొండు రోజులు నిద్రపోని ఆ అబ్బాయి, పెద్దవాడయ్యాడు.",
  "Randy jeevitham malli maamoolugaa saagindhi. Padakondu rojulu nidhraponi aa abbaayi, peddhavaadayyaadu.", 6, [
    F("calm ocean sunset", "File:Domenico Fetti - Sleeping Girl - WGA7863.jpg")])
B("sixties", "కానీ అరవైల వయసులో... నిద్ర అతన్ని వదిలేసింది.", "Kaani aravaila vayasulo... nidhra athanni vadhilesindhi.", 6, [
    S("an elderly man lying awake in bed in the dark, seen from behind, a bedside clock glowing", "sleep leaves him",
      "a glowing clock, a crumpled pillow", "medium shot from behind, 35 mm lens", light="dim blue and a clock glow", hero=True, frm="still",
      clip=("an elderly man lies awake in a dark bedroom, seen from behind, a small bedside clock glowing.",
            "the curtain at the window moves slightly, the clock glow stays steady.",
            "he stays still, the dim blue light stays steady to the end.",
            "locked camera, very slow push in", "only the curtain moves", "a clock ticking, silence"))], reveal=True)
B("radio", "రెండు వేల పదిహేడులో, ఒక రేడియో ఇంటర్వ్యూలో అతనే చెప్పారు.",
  "Rendu vela padhihedulo, oka radio interview lo athane cheppaaru.", 6, [
    S("an old studio microphone in a dark radio booth with a red ON AIR light glowing", "his own words", "a foam windscreen, headphones",
      "tight close-up, 85 mm lens", setting="a small radio studio", light="a red on-air glow", grade="deep red and black", people=NOBODY)])
B("15min", "మంచం మీద అయిదారు గంటలు పడుకున్నా, నిద్ర పట్టేది పదిహేను నిమిషాలే.",
  "Mancham meedha ayidhaaru gantalu padukunnaa, nidhra pattedhi padhihenu nimishaale.", 6,
  scene=doc("Lessons from sleeplessness: The 60th anniversary of Randy Gardner's world record", "NPR, 28 January 2024: " + KPBS,
            "15 MINUTES", ["I would lay in bed for five, six hours, sleep maybe 15 minutes and wake up again."],
            "sleep maybe 15 minutes and wake up again", style="news", outlet="NPR", date="28 Jan 2024"))
B("basket", "మళ్ళీ మెలకువ. అప్పుడు తను పూర్తిగా డీలా పడిపోయానని ఒప్పుకున్నారు.",
  "Malli melakuva. Appudu thanu poorthigaa deelaa padipoyaanani oppukunnaaru.", 6, [
    S("an unmade bed at grey dawn with the blanket thrown aside, an empty chair by the window", "another night lost", "grey light, "
      "a thrown blanket", "wide shot, 28 mm lens", people=NOBODY, light="cold grey dawn")])
B("yrs", "ఆ బాధ ఒకటి రెండు రాత్రులు కాదు, ఏళ్ళ తరబడి సాగిందని తనే చెప్తారు.", "Aa baadha okati rendu raathrulu kaadhu, ella tharabadi saagindhani thane chepthaaru.", 6, [
    S("a row of old desk calendars, one for each year, standing on a shelf in shadow", "years without proper sleep", "dusty calendars, a lamp",
      "medium shot, 50 mm lens", people=NOBODY)])
B("karma", "కారణం ఏంటి? రాండీ మాటల్లో... అది ఆ పదకొండు రోజులకి కర్మ ఫలం.",
  "Kaaranam enti? Randy maatallo... adhi aa padakondu rojulaki karma phalam.", 6, [
    S("an old silver coin lying alone on a dark wooden table in a pool of light", "the coin toss, decades later", "worn metal, "
      "deep shadow", "macro close-up, 100 mm lens", people=NOBODY, label="KARMA?", te="కర్మ ఫలమా?")], reveal=True)
B("honest", "కానీ ఒక్క విషయం నిజాయితీగా చెప్పాలి. దానికి కారణం ఆ ఎక్స్‌పెరిమెంటే అని ఎవరూ నిరూపించలేదు.",
  "Kaani okka vishayam nijaayitheegaa cheppaali. Dhaaniki kaaranam aa experimente ani evaroo niroopinchaledhu.", 6, [
    S("an open old notebook with a big question mark drawn in pencil, under a lamp", "nobody proved the cause", "pencil lines, a lamp",
      "top-down view, 35 mm lens", people=NOBODY)])
B("old", "వయసు పెరిగే కొద్దీ, చాలామందికి నిద్ర సమస్యలు వస్తాయి. అది కూడా ఒక కారణం కావచ్చు.",
  "Vayasu perige koddhee, chaalaamandhiki nidhra samasyalu vasthaayi. Adhi kooda oka kaaranam kaavachu.", 6, [
    S("an elderly Indian grandfather sitting awake on a cot on a moonlit terrace, seen from behind", "sleep changes with age",
      "a steel water pot, a cotton blanket, moonlight", "wide shot from behind, 28 mm lens", setting="a flat terrace of an Andhra village house",
      light="silver moonlight", grade="soft blue", weather="cool still night", people="an elderly Indian man in a white dhoti, seen from "
      "behind, face not visible")])
B("so", "సో, పదకొండు రోజులు నిద్రపోకపోతే ఏమవుతుంది?", "So, padakondu rojulu nidhrapokapothe emavuthundhi?", 6,
  scene=check("11 DAYS AWAKE", ("Nausea", False, 0.6), ("Memory slips", False, 1.4), ("Temper", False, 2.2),
              ("Seeing things", False, 3.0)))
B("list", "వికారం, మతిమరుపు, చిరాకు, లేనివి కనిపించడం. కళ్ళు తెరిచే కునుకులు.",
  "Vikaaram, mathimarupu, chiraaku, lenivi kanipinchadam. Kallu therichi kunukulu.", 6, [
    S("a pair of wide-open tired eyes reflected in a dark window at night, the reflection faint", "everything eleven days took",
      "a dark window, faint street lights behind", "tight close-up, 85 mm lens", people="only a faint reflection, no clear face",
      light="faint street light", grade="deep blue")])
B("price", "రాండీ బతికి బయటపడ్డాడు. కానీ దాని ధర ఏంటో, ఇప్పటికీ ఎవరికీ పక్కాగా తెలియదు.",
  "Randy bathiki bayatapaddaadu. Kaani dhaani dhara ento, ippatikee evarikee pakkaagaa theliyadhu.", 6, [
    P("File:Memchu altar pulpit.jpg")])
B("mystery", "పదకొండు రోజులు అతని మెదడు ఎలా తట్టుకుంది? ముక్కలు ముక్కలుగా కునుకు తీసిందా? ఇంకా పూర్తిగా తేలని ప్రశ్న.",
  "Padakondu rojulu athani medhadu elaa thattukundhi? Mukkalu mukkalugaa kunuku theesindhaa? Inkaa poorthigaa thelani prashna.", 6, [
    S("a glowing brain made of light floating in darkness, a few lights blinking off and on", "the open question",
      "light threads, blinking spots", "medium shot, 50 mm lens", **BRAIN)])
B("again", "ఇంకోసారి చెప్తున్నా. దయచేసి ఎవరూ దీన్ని ఛాలెంజ్‌లా ట్రై చేయొద్దు.",
  "Inkosaari chepthunnaa. Dhayachesi evaroo dheenni challenge laa try cheyoddhu.", 6, [
    S("a soft bed with a folded blanket and a glass of water by a dim lamp, inviting rest", "please rest", "clean sheets, warm light",
      "medium shot, 35 mm lens", people=NOBODY, light="warm dim lamp")])
B("hours", "పెద్దవాళ్ళకి రాత్రికి ఏడు నుంచి తొమ్మిది గంటల నిద్ర కావాలి. టీనేజ్ పిల్లలకి ఇంకా ఎక్కువ.",
  "Peddhavaallaki raathriki edu nunchi thommidhi gantala nidhra kaavaali. Teenage pillalaki inkaa ekkuva.", 6, [
    S("a peaceful Indian family home at night, all lights off but one small night lamp in the hallway", "a house asleep",
      "slippers by the door, a night lamp", "wide shot, 28 mm lens", setting="a small Indian apartment at night", light="one small night lamp",
      grade="soft warm amber and blue", weather="still night", people=NOBODY, label="7-9 HOURS", te="పెద్దవాళ్ళకి నిద్ర")])
B("doctor", "వారాల తరబడి నిద్ర పట్టకపోతే, మొహమాటం లేకుండా డాక్టర్‌ని కలవండి.",
  "Vaaraala tharabadi nidhra pattakapothe, mohamaatam lekundaa doctor ni kalavandi.", 6, [
    S("a calm doctor's desk with a stethoscope and a notepad, a window with morning light", "talk to a doctor", "a stethoscope, "
      "a pen, a plant", "medium shot, 35 mm lens", setting="a small clinic room", light="soft morning light", grade="calm warm whites",
      people=NOBODY)])
B("lesson", "ఒక పదిహేడేళ్ల అబ్బాయి కాయిన్ టాస్ ఓడిపోయాడు. ఆ ఓటమి, సైన్స్‌కి ఒక పెద్ద పాఠం నేర్పింది.",
  "Oka padhihedella abbaayi coin toss odipoyaadu. Aa otami, science ki oka peddha paatam nerpindhi.", 6, [
    S("a silver coin spinning on a wooden table in warm lamp light", "the toss that taught science", "a blur of silver, soft shadow",
      "macro close-up, 100 mm lens", people=NOBODY)])
B("tonight", "ఈ రాత్రి మీరు దిండు మీద తల పెట్టగానే, మీ మెదడు తన పని మొదలుపెడుతుంది. దానికి ఆ టైమ్ ఇవ్వండి.",
  "Ee raathri meeru dhindu meedha thala pettagaane, mee medhadu thana pani modhalupeduthundhi. Dhaaniki aa time ivvandi.", 6, [
    S("a quiet Indian bedroom at night, a soft pillow, a window open to a starry sky, a ceiling fan turning slowly", "time to sleep",
      "a cotton bedsheet, stars outside", "wide shot, 28 mm lens", setting="a small Indian bedroom", light="soft moonlight",
      grade="soft blue and warm", weather="cool still night", people=NOBODY, hero=True, frm="still", clip=(
          "a quiet Indian bedroom at night, a soft pillow, a window open to a starry sky.",
          "the ceiling fan turns slowly, the curtain moves gently in the breeze.",
          "the room stays calm, the moonlight stays steady to the end.",
          "locked camera, very slow push in", "only the fan and the curtain move", "crickets, a soft fan hum"))])
B("sub", "మన ఒంట్లో, మన చుట్టూ దాగున్న ఇలాంటి నిజమైన కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana ontlo, mana chuttoo dhaagunna ilaanti nijamaina kathala kosam, subscribe chesukondi.", 6, [
    F("night sky stars", "File:Stanford Memorial Church October 2019 HDR.jpg")])

C = b.claim
claims = [
    C("Randy Gardner, a 17-year-old San Diego high-school senior, stayed awake 264 hours (11 days) as a science-fair project; "
      "a medical paper reports the case.", "night 264 proof imagine family whatif lesson", "fact", [NTIS, UCLA, GUL, KPBS],
      "In 1963, Randy Gardner, a 17 year old High School senior in San Diego, decided to deprive himself of sleep for 11 days as a Science Fair project."),
    C("Gardner won every game of pinball against Dement at the arcade.", "pinball arcade win modest", "fact", [GUIN, KPBS, UCLA],
      "Despite his lack of sleep, Gardner won every game of pinball at the arcade."),
    C("His was a military family that moved every two years; he entered the science fair in every town.", "family fair splash nerd", "fact",
      [KPBS, WFAE, UCLA], "His family had moved every two years, and in every town they lived in, Gardner made sure to enter the science fair."),
    C("The record to beat was a Honolulu radio DJ's 260 hours.", "dj beat record", "fact", [KPBS, BBC, GUIN, UCLA],
      "beat the world record for staying awake – which at the time was held by a DJ in Honolulu, who'd managed 260 hours"),
    C("Three friends (Randy, Bruce McAllister, Joe Marciano); a coin toss chose Randy; the two others took turns monitoring him and his reaction times.", "beat psychic real coin lost friends",
      "fact", [KPBS, BBC, UCLA], "His two friends would take turns monitoring his mental and physical reaction times as well as making sure Gardner didn't fall asleep."),
    C("No stimulants except Coca-Cola, loud music and cold showers.", "rules", "fact", [GUIN, BBC, NTIS],
      "Without any stimulants except Coca-Cola, loud music, and cold showers, Gardner managed to break the record after staying awake for 264 hours (11 days)."),
    C("The experiment began on 28 December 1963, during the school's winter break.", "start sd", "fact", [KPBS, WFAE, UCLA],
      "The experiment began during their school's winter break on Dec. 28, 1963."),
    C("After 17-19 hours without sleep, performance on some tests equalled or was worse than at 0.05% blood alcohol (Australian study).",
      "17h drunk drunk2", "fact", [ALCTXT, ALC, ALCDOI],
      "After 17-19 hours without sleep, corresponding to 2230 and 0100, performance on some tests was equivalent or worse than that at a BAC of 0.05%."),
    C("From day three he had nausea that lasted almost to the end, and trouble remembering things, 'like an early Alzheimer's thing' (his words).",
      "day3 allway memory alz day2", "fact", [KPBS, WFAE, GUIN, UCLA],
      "It was almost like an early Alzheimer's thing brought on by lack of sleep."),
    C("He complained about smells ('I can't stand the smell').", "smell", "fact", [BBC, KPBS, UCLA],
      "Don’t make me smell that, I can’t stand the smell."),
    C("Sleep debt: losing 2 hours a night gives a 14-hour debt after a week; teens need 8-10 hours, adults 7-9.", "debt debt2 debt3 hours",
      "fact", [DEBT, HOWMUCH, PARU, WATSON, SF], "For example, if you lose 2 hours of sleep each night, you'll have a sleep debt of 14 hours after a week."),
    C("Microsleep: brief moments of sleep while awake, which you can't control and might not notice (e.g. not remembering part of a drive).",
      "micro micro2", "fact", [HEALTH, GUIN], "You can't control microsleep, and you might not be aware of it."),
    C("Navy doctor Lt. Cmdr. John J. Ross, who observed him before Dement, reported hallucinations, delusions and a very short attention span "
      "by day four; Dement's account was milder.", "day4 ross halluc twist", "fact", [ROSS, GUIN, KPBS],
      "He reported that by day four, Gardner suffered from hallucinations, delusions, and an extremely short attention span."),
    C("Local reporters covered it, which he said helped keep him awake; Stanford's William Dement read about it and drove to San Diego.",
      "papers cameras stanford drive who relief prank", "fact", [KPBS, BBC, UCLA],
      "He had read about the experiment in a San Diego newspaper and immediately wanted to get involved"),
    C("Dement was a young Stanford sleep researcher, later known as the father of sleep medicine, who coined the term REM.",
      "dement father rem", "fact", [STAN, KPBS, UCLA], "William Dement, MD, PhD, known as the father of sleep medicine, died June 17"),
    C("Dement: 'I was probably the only person on the planet at the time who had actually done sleep research'; the parents feared it could "
      "kill him because the question was still open.", "only parents die", "fact", [BBC, STAN, UCLA],
      "Because the question was still unresolved on whether or not if you go without sleep long enough you will die."),
    C("Nights were hardest; if he closed his eyes he fell asleep at once; they kept him going with basketball and bowling, and his basketball "
      "got better, maybe from playing so much.", "nights close court better maybe", "fact", [BBC, KPBS, UCLA],
      "So we could always get him going by playing basketball or going bowling, things like that. If he closed his eyes he would be immediately asleep."),
    C("His friend Bruce McAllister says the results showed his brain had been 'catnapping'; Dement later accepted he probably had "
      "microsleeps. Not settled.", "sharp catnap mystery", "legend", [BBC, GUIN],
      "his brain had been catnapping the entire time… parts of it would be asleep parts of it would be awake."),
    C("Analytical abilities, perception, motivation, memory and motor control were affected; physically he had no problems; he grew more "
      "irritable.", "late body cross", "fact", [GUIN, KPBS, NTIS],
      "Dement noted that Gardner’s analytical abilities, perception, motivation, memory, and motor control were all affected to varying degrees."),
    C("On 8 January 1964, day 11, he had a short fuse and snapped at reporters ('I was a brat'); 264 hours broke the 260-hour record; "
      "a press conference was held outside his parents' home.", "jan8 snap brat record crowd", "fact", [KPBS, BBC, NTIS],
      "On Jan. 8, 1964, Gardner reached the last day of the experiment. He had been awake for 11 days straight — 264 hours —"),
    C("He was taken to a naval hospital, his brain waves recorded by EEG; he slept about 14 hours, woke to go to the bathroom and felt only "
      "as groggy as a normal person.", "hosp eeg how guess 14 bath groggy", "fact", [KPBS, BBC, NTIS],
      "So, at the naval hospital, Gardner slept for 14 hours."),
    C("REM sleep rose sharply in the recovery nights and returned to normal days later; then he went back to school.",
      "remup remback school", "fact", [NTIS, BBC], "There was a marked increase in REM sleep during the recovery nights"),
    C("The so-called psychosis of sleep deprivation did not develop.", "nopsy", "fact", [NTIS, GUL, GUIN],
      "Our subject developed some behavioral changes frequently reported as characteristic of sleep deprivation, but the so-called psychosis of sleep deprivation did not develop."),
    C("Gardner and his friends won first place at the science fair.", "prize", "fact", [UCLA, KPBS],
      "Randy won first place in the Science Fair."),
    C("Others tried to beat the record; Guinness later stopped monitoring it because of the dangers (1997 says Guinness, 1996 says NPR).",
      "tried guinness year", "legend", [GUIN, BBC, KPBS],
      "In 1997, we stopped monitoring the record for the longest time to stay awake."),
    C("Rats kept totally awake (University of Chicago) all died or were near death within 11-32 days, with no anatomical cause found, "
      "eating more yet losing weight, energy use over twice baseline.", "why rats ratsdie nocause ate energy", "fact", [RATTXT, RAT, RATDOI, RAT83],
      "All TSD rats died or were sacrificed when death seemed imminent within 11-32 days."),
    C("In live mice, sleep enlarges the space between brain cells by 60%, and fluid flow clears beta-amyloid and other potentially "
      "neurotoxic waste (2013).", "clean gap wash broom amyloid", "fact", [GLYTXT, GLY, GLYDOI],
      "we show that natural sleep or anesthesia are associated with a 60% increase in the interstitial space"),
    C("Too little sleep raises the hunger hormone ghrelin, lowers leptin, raises blood sugar and weakens the fight against infections.",
      "hunger sugar", "fact", [HEALTH, SPIEGEL], "When you don't get enough sleep, your level of ghrelin goes up and your level of leptin goes down."),
    C("Sleep deficiency harms driving as much as or more than being drunk (NHLBI).", "crash", "fact", [HEALTH, ALCDOI, ALCTXT],
      "Yet studies show that sleep deficiency harms your driving ability as much or more than being drunk."),
    C("Sleep loss makes tasks take longer, slows reactions and adds mistakes; losing 1-2 hours a night for several nights hurts like a day or "
      "two with no sleep.", "yourday3 fewhours", "fact", [HEALTH, VD],
      "After several nights of losing sleep — even a loss of just 1 to 2 hours per night — your ability to function suffers as if you haven't slept at all for a day or two."),
    C("Rats that could sleep in the same apparatus stayed healthy.", "control", "fact", [RATTXT, RATDOI],
      "Their yoked control (TSC) rats remained healthy."),
    C("HIS OWN ACCOUNT: decades later, in his sixties, he developed insomnia (2017 radio interview: in bed five, six hours, sleeping maybe "
      "15 minutes), years of it; he calls it karmic payback; the cause is not known.", "randy? life sixties radio 15min basket yrs karma honest price",
      "legend", [BBC, KPBS, GUIN],
      "Randy seemed to show no ill effects from his 11 days awake – although he later reported suffering from years of unbearable insomnia."),
    C("Insomnia is one of the most common sleep disorders in older people.", "old", "fact", [OLDTXT, OLD, OLDDOI],
      "Insomnia remains one of the most common sleep disorders encountered in the geriatric clinic population"),
]

K = b.keys
b.write("no-sleep-11-days", {
    "topic": "What if you did not sleep for 11 days? Randy Gardner's 264 hours awake (1963-64) and what science learned",
    "category": "whatif",
    "angle": "A what-if told as a clock around the best-documented real case: a San Diego teenager loses a coin toss and stays awake 264 hours "
             "for a science fair; day by day what happens to his body and mind (his own words, the Navy doctor, Stanford's Dement and the "
             "1966 paper), the 14-hour sleep, what rats and mice later showed about why we sleep, and the late twist: decades later he could "
             "not sleep, and nobody proved why. Never a challenge: told with two safety lines.",
    "title": "11 రోజులు నిద్రపోకపోతే ఏమవుతుంది?! | 11 Days Without Sleep Telugu",
    "title_b": "264 గంటలు నిద్ర లేకుండా... తర్వాత ఏమైంది? | Randy Gardner Story Telugu",
    "search_te": "నిద్ర లేకపోతే ఏమవుతుంది, 11 రోజులు నిద్ర లేకుండా",
    "thumbnail_text": "11 రోజులు|నిద్ర లేకపోతే?!",
    "thumbnail_visual": "a teenage boy seen from behind sitting on the edge of a bed in a dark 1960s room at night, an old twin-bell alarm clock "
                        "glowing on the bedside table showing three o'clock; one clear mystery detail: the clock; deep blue and warm amber",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "264 గంటలు|ఒక్క నిద్ర లేదు!", "visual": "a 1960s wall clock with its hands spinning in a dark room, a boy's silhouette below it"},
        {"text": "పదకొండు రోజుల తర్వాత|ఏమైంది?!", "visual": "an empty white hospital bed under a 1960s brain-wave machine drawing wavy lines"}],
    "thumbnail_design": {
        "subject": "close-up photograph of an old black twin-bell wind-up alarm clock with a cream face, the hands at three o'clock, small "
                   "scratches on the metal, a faint cold glow on the glass, the whole clock inside the frame with empty space on every side, "
                   "plain dark background with nothing else in it",
        "subject_style": "photo",
        "scene": "real photograph of a quiet 1960s American suburban street at night with low houses and palm trees, one window lit warm "
                 "yellow, a calm deep blue night sky with stars on the right, wide angle, low camera",
        "big": [["264", "yellow"], [" HOURS", "white"]], "label": "11 రోజులు నిద్ర లేకపోతే?", "tag": "SAN DIEGO  |  1964",
        "chips": [["264", "HOURS AWAKE"], ["14", "HOURS OF SLEEP AFTER"]], "glow": [90, 140, 220],
        "photos": [{"search": "File:San Diego, CA Old Naval Hospital aerial, 1950s.jpg", "title_has": "Old Naval Hospital aerial",
                    "caption": "REAL: THE NAVY HOSPITAL"},
                   {"search": "File:Polysomnography tester.jpg", "title_has": "Polysomnography tester", "caption": "REAL: A SLEEP TEST TODAY"}]},
    "description": [
        "పదకొండు రోజులు నిద్రపోకపోతే మన ఒంటికి ఏమవుతుంది? నైంటీన్ సిక్స్టీ త్రీలో శాన్ డియాగోలో ఒక పదిహేడేళ్ల అబ్బాయి, సైన్స్ ఫెయిర్ కోసం రెండు వందల అరవై నాలుగు గంటలు "
        "మేల్కొని ఉన్నాడు. రోజు రోజుకీ అతనికి ఏమైంది, నేవీ డాక్టర్ ఏం రాశారు, స్టాన్‌ఫర్డ్ సైంటిస్ట్ డిమెంట్ ఏం చూశారు అనేది ఈ వీడియోలో.",
        "పద్నాలుగు గంటల నిద్ర, ఎలుకల మీద జరిగిన స్టడీ, నిద్రలో మెదడు చెత్తని ఎలా కడుగుతుంది, దశాబ్దాల తర్వాత అతనికి వచ్చిన నిద్రలేమి: అన్నీ ఆధారాలతో. "
        "దయచేసి ఎవరూ ఇది ట్రై చేయొద్దు. వారాల తరబడి నిద్ర పట్టకపోతే డాక్టర్‌ని కలవండి.",
        "What happens if you don't sleep for 11 days? This Telugu documentary follows the real 1963-64 case of Randy Gardner, the San Diego "
        "student who stayed awake 264 hours for a science fair: the coin toss, nausea and memory loss, the Navy doctor's notes, Stanford's "
        "William Dement, the pinball games, the 14-hour sleep at the naval hospital, what rat and mouse studies later showed about why we "
        "sleep, and his insomnia decades later. Please never try this. Main sources: Gulevich, Dement and Johnson (1966) via NTIS; UCLA "
        "sleep research archive; NHLBI (NIH); Science (2013); Sleep (1989); NPR and BBC Future."],
    "tags": ["11 days without sleep", "what if you don't sleep", "Randy Gardner", "Randy Gardner Telugu", "sleep deprivation Telugu",
             "nidra lekapothe", "what if Telugu", "264 hours awake", "William Dement", "microsleep", "sleep debt", "why we sleep",
             "brain science Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["పదకొండో రాత్రి", "ఒక కాయిన్ టాస్", "మూడో రోజు నుంచి", "నిద్ర సైంటిస్ట్ వచ్చాడు", "పదకొండో రోజు", "నిద్ర ఎందుకు?",
                 "దశాబ్దాల తర్వాత"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Gulevich, Dement & Johnson: Psychiatric and EEG Observations on a Case of Prolonged (264 Hours) Wakefulness - NTIS", NTIS),
        ("Human sleep deprivation: the Science Fair project of Randy Gardner - UCLA (J. M. Siegel)", UCLA),
        ("Lessons from sleeplessness: the 60th anniversary of Randy Gardner's record - NPR (via KPBS)", KPBS),
        ("The boy who stayed awake for 11 days - BBC Future", BBC), ("How long can a human stay awake? - Guinness World Records", GUIN),
        ("William Dement, giant in sleep medicine, dies at 91 - Stanford Medicine", STAN),
        ("Sleep deprivation in the rat: III. Total sleep deprivation - Sleep (1989)", RAT),
        ("Sleep drives metabolite clearance from the adult brain - Science (2013)", GLY),
        ("Sleep deprivation and alcohol - Occupational and Environmental Medicine (2000)", ALC),
        ("How sleep affects your health - NHLBI, NIH", HEALTH)]],
    "comment": "పరీక్షల ముందు రాత్రంతా మేల్కొన్న మర్నాడు మీకు ఎలా అనిపించింది? కామెంట్‌లో చెప్పండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["beat"], "to": K["start"], "title": "కాయిన్ టాస్ ఓడిపోయాడు... 11 రోజులు నిద్ర లేదు! | Randy Gardner Telugu",
         "comment": "ఆ కాయిన్ టాస్ మీరు ఓడిపోయి ఉంటే, ఎన్ని గంటలు తట్టుకునేవాళ్ళు అనుకుంటున్నారు?"},
        {"from": K["drive"], "to": K["sharp"], "title": "నిద్రపోని అబ్బాయి vs సైంటిస్ట్! | Sleep Experiment Telugu",
         "comment": "పది రోజులు నిద్ర లేకుండా పిన్‌బాల్‌లో గెలవడం, ఎలా సాధ్యం అనుకుంటున్నారు?"},
        {"from": K["hosp"], "to": K["guess"], "title": "11 రోజుల తర్వాత ఎంత నిద్రపోయాడు? | 11 Days Awake Telugu",
         "comment": "పదకొండు రోజుల తర్వాత అతను ఎన్ని గంటలు పడుకున్నాడని మీ గెస్?"},
        {"from": K["life"], "to": K["karma"], "title": "దశాబ్దాల తర్వాత నిద్ర పోయింది! | Randy Gardner Insomnia Telugu",
         "comment": "ఆ నిద్రలేమికి కారణం ఆ పదకొండు రోజులేనా? మీరేమనుకుంటున్నారు?"}],
})
