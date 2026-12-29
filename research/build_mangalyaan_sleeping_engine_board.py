"""Builds boards/queue/mangalyaan-sleeping-engine.json (space category, CLAUDE.md ISRO FIRST lead 2, 2026-12-29).

    python research/build_mangalyaan_sleeping_engine_board.py [queue_order]

ANGLE: one machine in trouble. Mangalyaan's main engine pushed it out of Earth's grip on 1 December 2013 and then
stayed switched off for about 300 days. Mars gives one chance: if that engine does not wake up, the craft flies past
the planet for ever (Japan's Nozomi, 2003). The question of the video: will a sleeping engine wake up? The test burn
of four seconds on 22 September 2014 (answer 1), then the real burn of 24 minutes, behind Mars, with nobody able to
help (answer 2, the big reveal at about 75%). Then: six months planned, about eight years lived.
Searched on YouTube (Telugu and English, 29 Dec 2026): Telugu videos tell Mangalyaan as "first try" or "cheaper than a
Hollywood film" (the most watched: 143K and 630K views); none follows the sleeping engine as the main story.
Every source below was opened on 2026-12-29. Left out because no STRONG page was found: the 11 Nov 2013 engine
shut-off during orbit raising (only news and blogs), the "Plan B" with the eight small thrusters, the exact length of
the 1 Dec 2013 burn, the battery and eclipse numbers of 2022 (unnamed sources), the Hollywood-film comparison (a
politician's line). No AI likeness of any real person: engineers only from behind, small, faces not visible.
After this script: `python -m ytauto.cta boards/queue/mangalyaan-sleeping-engine.json`, then move every `more_shorts`
entry that starts at or after the inserted ask by the number of inserted beats (ytauto/cta.py moves `shorts` and
`claims`, not `more_shorts`; done by hand on 2026-12-29: +3 from beat 58).
"""
import sys

from board_dsl import Board, doc, check, geomap, split

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="astronauts, faces, fire in space, smoke in vacuum, readable text, logos, flags, cartoon look, magic glow, light beams, sparks, aliens, extra solar panels")
S, B, C = b.ai, b.beat, b.claim


def P(name, cue=""):
    """One exact, looked-at Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, n, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": n, "pick": 1}


CRAFT = ("a small box-shaped spacecraft wrapped in crinkled gold foil, one long flat dark-blue solar panel wing on one side, "
         "one large round white dish antenna on top")
SPACE = dict(setting="black empty space, a few faint stars far away", weather="no air, perfectly still vacuum",
             light="hard white sunlight from one side, deep black shadows, the light stays steady", grade="cold blacks with warm gold highlights, realistic space documentary look",
             people="no people visible", search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
MARS = dict(setting="black space close above the huge curved rust-red planet Mars, thin pale haze on its edge", weather="no air, perfectly still vacuum",
            light="hard sunlight from one side, the night side of Mars dark, the light stays steady", grade="rust reds and deep blacks, gold highlights, realistic space documentary look",
            people="no people visible")
ROOM = dict(setting="a large Indian mission control room in Bengaluru in 2014: rows of desks with flat monitors, a big front wall screen with plain curves and dots",
            weather="still air indoors", light="cool monitor glow and soft white ceiling lights", grade="teal shadows, warm highlights, tense documentary look",
            people="Indian engineers in their 30s-50s in cotton shirts and sarees, seen only from behind, faces not visible")
CLEAN = dict(setting="a bright Indian spacecraft clean room in 2013: white walls, a steel stand, cables on the floor", weather="still filtered air",
             light="even white overhead light", grade="clean whites with gold foil highlights, realistic documentary look",
             people="engineers in white clean-room suits and caps, seen from behind, faces not visible")
TERRACE = dict(setting="a quiet Telugu town terrace at night, a water tank, a coconut tree, tiled roofs around", weather="warm clear night",
               light="starlight and one small yellow bulb", grade="deep blue night with warm yellow lamp light, natural look",
               people="no people visible")

NATIND = "https://www.nature.com/articles/nindia.2014.127"
NAT14 = "https://www.nature.com/articles/nature.2014.15997"
NAT13 = "https://www.nature.com/articles/nature.2013.14110"
NG13 = "https://www.nationalgeographic.com/science/article/131106-india-mars-probe-science-planet-space"
PRES = "https://presidentofindia.nic.in/shri-pranab-mukherjee/press_releases/president-india-congratulates-isro-successful-orbit-insertion"
PMO = "https://www.pmindia.gov.in/en/news_updates/pm-witnesses-historic-successful-insertion-of-mars-orbiter-mission-into-martian-orbit/"
EMB = "https://indianembassyberlin.gov.in/pdf/Mars-Orbiter-Mission-250116.pdf"   # Government of India note on MOM, Jan 2016
UNOOSA = "https://www.unoosa.org/pdf/pres/stsc2015/tech-03E.pdf"   # ISRO (NRSC director) to the UN space committee, Feb 2015
ISROMOM = "https://www.isro.gov.in/MOM.html"
ISROPRO = "https://www.isro.gov.in/mission_mars_orbiter_mission_profile.html"
ISROOBJ = "https://www.isro.gov.in/mission_objective_C25.html"
ISROC25 = "https://www.isro.gov.in/mission_PSLV_C25.html"
ISROGS = "https://www.isro.gov.in/mission_groundsegment.html"
ISRO1Y = "https://www.isro.gov.in/mission_celebrating_one_year_of_mars_orbiter.html"
ISROEND = "https://www.isro.gov.in/MOM_NationalMeet_2022SEP.html"
ISROBOOK = "https://www.isro.gov.in/media_isro/pdf/Missions/PSLVC25/Illustrated_Book_on_Mars_Orbiter_Mission.pdf"
NOZ = "https://science.nasa.gov/mission/nozomi/"
SD24 = "https://sciencedaily.com/releases/2014/09/140924102520.htm"   # ISRO's own release of 24 Sep 2014, reprinted
PLAN04 = "https://www.planetary.org/articles/09041052-mom-maven-update"
PLAN22 = "https://www.planetary.org/articles/0922-laxman-mars-orbiter-mission-test"
PLANGO = "https://www.planetary.org/articles/congratulations-due-to-india"
PLAN11 = "https://www.planetary.org/articles/11200849-first-images-from-mars-orbiter-mission"
UT22 = "https://www.universetoday.com/articles/2-days-out-from-the-red-planet-indias-mom-probe-test-fires-main-engine-for-mars-orbit-insertion"
DC22 = "https://www.deccanchronicle.com/140922/nation-current-affairs/article/mom-enters-martian-gravitational-sphere-influence"
DH14 = "https://www.deccanherald.com/india/mars-orbiter-completes-90-percent-2216633"
DH22 = "https://www.deccanherald.com/science/isro-officially-confirms-end-of-mars-mission-after-eight-years-in-orbit-1150581.html"
SPC14 = "https://www.space.com/27242-india-mars-mission-arrival.html"
SPC22 = "https://www.space.com/india-mars-orbiter-mission-loses-contact"
CS14 = "https://www.collectspace.com/news/news-092414b-india-mangalyaan-mars-orbit.html"
FG = "https://www.flightglobal.com/space/2013/11/indian-mars-mission-still-on-track-despite-rocket-glitch/"
SCIAM = "https://www.scientificamerican.com/article/india-spacecraft-successfully-arrives-at-mars/"

# ================================================================ 0 HOOK
b.look(**SPACE)
B("dark", "చీకట్లో ఒక బంగారు పెట్టె నిద్రపోతోంది. మన భూమికి కోట్ల కిలోమీటర్ల దూరంలో.",
  "Cheekatlo oka bangaaru petti nidhrapothondhi. Mana bhoomiki kotla kilometers dhooramlo.", 0, [
    S(CRAFT + ", drifting alone and still in black space", "a quiet machine far from home", "crinkled gold foil catching one edge of sunlight, no lights on it",
      "medium wide shot, 35 mm lens, craft on the left third", label="300 DAYS ASLEEP", te="మూడు వందల రోజుల నిద్ర", hero=True, frm="still", clip=(
          "the gold craft hangs still in black space, faint stars behind it.",
          "a soft line of sunlight slides slowly across the gold foil.",
          "the camera moves a little closer, the light stays steady to the end.",
          "very slow push in", "vacuum: nothing drifts, the craft stays rigid", "a low quiet hum"))])
B("engine", "దాని మెయిన్ ఇంజన్, తొమ్మిది నెలలకు పైగా ఒక్కసారి కూడా మండలేదు. పూర్తిగా ఆఫ్.",
  "Dhaani main engine, thommidhi nelalaku paigaa okkasaari koodaa mandaledhu. Poorthigaa off.", 0, [
    S("the round bell-shaped nozzle of a small rocket engine under gold foil, cold and dark, seen from below", "the engine has been off for months",
      "a thin frost-free metal rim, foil folds around it, black space behind", "tight close-up, 85 mm lens"),
    P("Mars Orbiter Mission in cleanroom (2).jpg", cue="ఒక్కసారి")])
B("proof", "ఆ ప్రశ్న అప్పుడు నేచర్ జర్నల్‌లోనే రాశారు. ఈ ఇంజన్ మళ్ళీ స్టార్ట్ అవుతుందా?",
  "Aa prashna appudu Nature journal lone raasaaru. Ee engine malli start avuthundhaa?", 0,
  scene=doc("Mangalyaan enters Mars orbit", "Nature India: " + NATIND, "WILL IT RESTART?",
            ["However, there was still a question whether MOM's main engine — that had remained idle for nearly 10 months — would re-start to perform the crucial manoeuvre and slow down the spacecraft enough to be captured into Mars orbit."],
            "whether MOM's main engine — that had remained idle for nearly 10 months — would re-start"),
  search="File:Mars Orbiter Mission in cleanroom (2).jpg", reveal=True)
B("stake", "ఇప్పుడు అది మేలుకోకపోతే, మెషిన్ మార్స్ పక్క నుంచి దూసుకెళ్ళిపోతుంది. మళ్ళీ తిరిగి రాదు.",
  "Ippudu adhi melukokapothe, machine Mars pakka nunchi dhoosukellipothundhi. Malli thirigi raadhu.", 0, [
    S(CRAFT + ", small, passing the edge of the huge red planet Mars and moving away from it", "missing Mars for ever", "the red curve of Mars on the right, the craft heading into black",
      "very wide shot, 24 mm lens", **MARS)])
B("name", "ఆ పెట్టె పేరు మంగళయాన్. మన ఇస్రో మొదటిసారి వేరే గ్రహానికి పంపిన మెషిన్.",
  "Aa petti peru Mangalyaan. Mana ISRO modhatisaari vere grahaaniki pampina machine.", 0, [
    P("Mars Orbiter Mission Over Mars (15237158879).jpg"), P("MOM-2.jpg", cue="ఇస్రో")])
B("humble", "నేను కూడా ఈ కథ చదువుతుంటే టెన్షన్ పడ్డాను. రండి, ఆ రోజుల్లోకి కలిసి వెళ్దాం.",
  "Nenu koodaa ee katha chadhuvuthunte tension paddaanu. Randi, aa rojulloki kalisi veldhaam.", 0, [
    F("milky way stars", 1, "PIA17461 Heading toward Gliese 445.jpg")])
B("promise", "ఆ రోజు బెంగళూరులో ఏం జరిగిందో చివర్లో చెప్తాను. కానీ ముందు... ఆ ఇంజన్ లేచిందా?",
  "Aa roju Bengaluru lo em jarigindho chivarlo chepthaanu. Kaani mundhu... aa engine lechindhaa?", 0, [
    S("a big dark mission control wall screen with one plain curve and one dot on it, rows of desks in front", "everyone waits for one signal",
      "monitor glow on empty chairs, a steel water bottle on a desk", "wide shot from the back of the room, 28 mm lens", **ROOM)])

# ================================================================ 1 THE PUSH AND THE SLEEP
b.look(**CLEAN, search="File:MOM-2.jpg")
B("q1", "కానీ ఒక ఇంజన్ ఇన్ని రోజులు ఎందుకు నిద్రపోవాలి? అది తెలియాలంటే, మొదటి రోజుకి వెళ్ళాలి.",
  "Kaani oka engine inni rojulu endhuku nidhrapovaali? Adhi theliyaalante, modhati rojuki vellaali.", 1, [
    F("ocean waves sunrise", 1, "Pulicat Lake.jpg")])
B("launch", "నవంబర్ ఐదు, టూ థౌజండ్ థర్టీన్. మధ్యాహ్నం రెండు గంటల ముప్పై ఎనిమిది నిమిషాలు.",
  "November aidhu, two thousand thirteen. Madhyaahnam rendu gantala muppai enimidhi nimishaalu.", 1, [
    {**P("Mars Orbitor Mission Launch.jpg"), "still": {"subject": "a white rocket lifting off between two red-and-white lattice towers in a huge cloud of orange smoke",
        "moment": "the rocket lifts off the pad", "people": "no people visible", "setting": "the Sriharikota launch pad on the Andhra coast", "weather": "humid afternoon, low clouds",
        "light": "bright afternoon light, the light stays steady", "camera": "wide shot, 35 mm lens", "grade": "natural colours, realistic documentary photograph",
        "details": "the real rocket and towers exactly as in the photo", "avoid": "a second rocket, bending towers, text, people, cartoon look"},
     "clip": {"t0": "the rocket rises slowly above the towers in its smoke cloud.", "t1": "the smoke cloud rolls and spreads slowly at the bottom.",
              "t2": "the camera tilts up a little with the rocket, the light stays steady to the end.", "camera": "slow tilt up",
              "physics": "the towers stay completely still, only the smoke rolls", "sound": "a deep rocket rumble"},
     "clip_from": "photo", "label": "5 NOV 2013"}])
B("shar", "మన శ్రీహరికోట నుంచి, పీ ఎస్ ఎల్ వీ రాకెట్ మీద మంగళయాన్ ఆకాశంలోకి లేచింది.",
  "Mana Sriharikota nunchi, PSLV rocket meedha Mangalyaan aakaashamloki lechindhi.", 1,
  scene=geomap([([80.23, 13.72], "SRIHARIKOTA", 0.5), ([78.49, 17.39], "HYDERABAD", 1.8)]),
  search="File:Mars Orbitor Mission Launch.jpg")
B("weak", "కానీ ఒక చిక్కు. ఈ రాకెట్ దాన్ని నేరుగా మార్స్ వైపు విసిరేయలేదు.",
  "Kaani oka chikku. Ee rocket dhaanni neruga Mars vaipu visireyaledhu.", 1, [
    S("a long thin oval orbit drawn as a faint dotted line of light around the blue Earth, one gold dot on it", "first it only circles the Earth",
      "the Earth glowing blue, the line fading into black", "very wide shot, 24 mm lens", **SPACE)])
B("oval", "ముందు అది భూమి చుట్టూనే, ఒక పొడవాటి గుడ్డు ఆకారంలో తిరగడం మొదలుపెట్టింది.",
  "Mundhu adhi bhoomi chuttoone, oka podavaati guddu aakaaramlo thiragadam modhalupettindhi.", 1, [
    F("earth from space", 1, "Looking Homeward (3003323872).jpg")])
B("plan", "ఇక్కడే ఇస్రో పక్కా ప్లాన్. ఆరుసార్లు దాని సొంత ఇంజన్ మండించి, గుడ్డుని పెద్దది చేశారు.",
  "Ikkade ISRO pakkaa plan. Aarusaarlu dhaani sontha engine mandinchi, gudduni peddhadhi chesaaru.", 1,
  scene=check("LEAVING EARTH", ("6 ENGINE BURNS", True, 0.8), ("ORBIT GROWS BIGGER", True, 2.2), ("1 DEC 2013: GOODBYE EARTH", True, 3.6)),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("swing", "మన ఊళ్ళో ఊయల ఊపినట్టు. ప్రతి ఊపుకి, భూమి నుంచి ఇంకొంచెం దూరం వెళ్తుంది.",
  "Mana oollo ooyala oopinattu. Prathi oopuki, bhoomi nunchi inkonchem dhooram velthundhi.", 1, [
    S("a wooden swing hanging from a mango tree branch in a Telugu village courtyard, moving high at the top of its arc", "each push sends it higher",
      "a rope swing, red earth below, a whitewashed wall behind", "medium shot, 35 mm lens", setting="a Telugu village courtyard with a big mango tree",
      weather="warm still afternoon", light="soft afternoon sunlight through leaves", grade="warm natural colours", people="no people visible")])
B("dec1", "టూ థౌజండ్ థర్టీన్, డిసెంబర్ ఒకటి అర్ధరాత్రి. ఇంజన్ చివరిసారి చాలాసేపు మండింది.",
  "Two thousand thirteen, December okati ardharaathri. Engine chivarisaari chaalaasepu mandindhi.", 1, [
    S("the gold craft high above the blue Earth at night side, its small engine pointing back at Earth", "the last long push away from home",
      "Earth's night side with city lights of India far below, the craft small in the corner", "wide shot, 24 mm lens", **SPACE)])
B("free", "ఆ ఒక్క తోపుతో, మంగళయాన్ భూమి పట్టు వదిలించుకుని సూర్యుడి చుట్టూ దారిలో పడింది.",
  "Aa okka thoputho, Mangalyaan bhoomi pattu vadhilinchukuni sooryudi chuttoo dhaarilo padindhi.", 1, [
    S(CRAFT + " moving away from a small blue Earth into deep black space", "free of Earth's grip", "the Earth a small blue disc behind, the craft in front",
      "wide shot, 35 mm lens")], reveal=True)
B("first", "మన దేశం నుంచి భూమి గ్రావిటీని దాటి వెళ్ళిన మొదటి స్పేస్‌క్రాఫ్ట్ అదే.",
  "Mana dhesham nunchi bhoomi gravity ni dhaati vellina modhati spacecraft adhe.", 1,
  scene=doc("Mars Orbiter Mission", "Government of India, Embassy note (2016): " + EMB, "FIRST TO LEAVE EARTH", ["First Indian spacecraft to escape the Sphere Of Influence of Earth and orbit Sun."], "First Indian spacecraft to escape the Sphere Of Influence of Earth and orbit Sun."),
  search="File:The Earth seen from Apollo 17.jpg")

B("then", "ఆ తర్వాత ఏమైంది? ఇంజన్‌ని ఆపేశారు. పెద్ద ఇంజన్‌కి ఇక పని లేదు.",
  "Aa tharvaatha emaindhi? Engine ni aapesaaru. Peddha engine ki ika pani ledhu.", 1, [
    S("the cold dark nozzle of the small rocket engine on the gold craft, a tiny frost-free metal ring, black space", "switched off for the long trip",
      "foil folds around the nozzle, no glow", "tight close-up, 85 mm lens", label="ENGINE OFF", te="ఇంజన్ ఆఫ్")])
B("road", "ఇక ముందు ముందు మార్స్ వరకూ, దాదాపు అరవై ఎనిమిది కోట్ల కిలోమీటర్ల దారి.",
  "Ika mundhu mundhu Mars varakoo, dhaadhaapu aravai enimidhi kotla kilometers dhaari.", 1,
  scene=split("File:Looking Homeward (3003323872).jpg", "EARTH", "File:Mars Orbiter Mission Over Mars (15237158879).jpg#40", "MARS"),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg", callout="68 కోట్ల కి.మీ.", callout_sub="మార్స్ వరకూ దారి")
B("ante", "అంటే మన హైదరాబాద్ నుంచి విజయవాడకి, పది లక్షల సార్లు వెళ్ళి వచ్చినంత.",
  "Ante mana Hyderabad nunchi Vijayawada ki, padhi lakshala saarlu velli vachchinantha.", 1, [
    S("a long empty highway between green paddy fields in Andhra at dawn, one red state bus far away", "a road that never seems to end",
      "white road markings, a milestone stone, mist over the fields", "wide shot, 24 mm lens", setting="a highway through paddy fields in Andhra Pradesh",
      weather="morning mist", light="soft dawn light", grade="natural greens and warm dawn colours", people="no people visible")])
B("days", "మార్స్ వెళ్ళే దారిలో దాదాపు మూడు వందల రోజులు, మంగళయాన్ మెయిన్ ఇంజన్ మౌనంగా ఉండిపోయింది.",
  "Mars velle dhaarilo dhaadhaapu moodu vandhala rojulu, Mangalyaan main engine mounangaa undipoyindhi.", 1, [
    S(CRAFT + ", tiny in the middle of endless black space between a small blue dot and a small red dot", "a long silent cruise",
      "the blue dot far left, the red dot far right, nothing in between", "very wide shot, 24 mm lens", label="300 DAYS", te="మూడు వందల రోజులు")])
B("challenge", "ఇస్రో తమ లిస్ట్‌లోనే ఇది పెద్ద ఛాలెంజ్ అని రాసింది. చూడండి.",
  "ISRO thama list lone idhi peddha challenge ani raasindhi. Choodandi.", 1,
  scene=doc("India's Mars Orbiter Mission in Orbit", "ISRO at the UN space committee, Vienna, Feb 2015: " + UNOOSA, "300 DAYS OF DORMANCY",
            ["Restart of 440N engine after 300 days of dormancy."], "Restart of 440N engine after 300 days of dormancy."),
  search="File:Mars Orbiter Mission in cleanroom (2).jpg")
B("bike", "ఇంట్లో బైక్‌ని పది నెలలు తీయకుండా ఉంచి, ఒక్క కిక్‌తో స్టార్ట్ చేయగలరా?",
  "Intlo bike ni padhi nelalu theeyakundaa unchi, okka kick tho start cheyagalaraa?", 1, [
    S("an old motorbike covered with a dusty cloth in a corner of a Telugu house verandah", "parked for months, never started",
      "dust on the seat, a dry leaf on the tank, a steel bucket nearby", "medium shot, 35 mm lens", setting="a Telugu house verandah with a red oxide floor",
      weather="warm still afternoon", light="soft side light from the open door", grade="warm natural colours", people="no people visible")])
B("space", "అది కూడా ఇంట్లో కాదు. మైనస్ డిగ్రీల చలి, రేడియేషన్ ఉన్న చోట.",
  "Adhi koodaa intlo kaadhu. Minus degrees chali, radiation unna chota.", 1, [
    F("milky way stars", 2, "PIA17461 Heading toward Gliese 445.jpg")])
B("fuel", "లోపల ఇంధనం నిండిన పెద్ద ట్యాంక్. ఎనిమిది వందల యాభై కిలోల ఫ్యూయెల్.",
  "Lopala indhanam nindina peddha tank. Enimidhi vandhala yaabhai kilola fuel.", 1, [
    P("Mars Orbiter Mission in cleanroom (1).jpg"), P("Mars Orbiter Mission Spacecraft.jpg", cue="ఫ్యూయెల్")])
B("redund", "అందుకే మన ఇంజనీర్లు ముందే జాగ్రత్త పడ్డారు. చలి, వేడి, రేడియేషన్ తట్టుకునే రక్షణ పెట్టారు.",
  "Andhuke mana engineers mundhe jaagrattha paddaaru. Chali, vedi, radiation thattukune rakshana pettaaru.", 1, [
    S("thick layers of crinkled gold foil blanket wrapped neatly over a spacecraft box, a gloved hand smoothing one fold", "a warm coat for the long cold trip",
      "the foil shining, small white tape strips at the edges", "tight close-up, 85 mm lens", **CLEAN)])
B("worry", "అయినా ఎవరూ పూర్తిగా హామీ ఇవ్వలేరు. పది నెలల నిద్ర అంటే మామూలు విషయం కాదు.",
  "Ayinaa evaroo poorthigaa haamee ivvaleru. Padhi nelala nidhra ante maamoolu vishayam kaadhu.", 1, [
    S(CRAFT + " half in shadow, only one edge lit", "nobody can be sure", "the panel dark, a faint rim of light on the foil",
      "medium shot, 50 mm lens", **SPACE)])

# ================================================================ 2 ONE CHANCE
b.look(**MARS, search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("q2", "మరి ఆ ఇంజన్ మీద ఇంత భయం ఎందుకు? ఎందుకంటే, మార్స్ ఒక్కటే ఛాన్స్ ఇస్తుంది.",
  "Mari aa engine meedha intha bhayam endhuku? Endhukante, Mars okkate chance isthundhi.", 2, [
    S("the huge rust-red planet Mars hanging in black space, half in sunlight", "one planet, one chance", "thin white clouds over the poles, dark craters",
      "wide shot, 35 mm lens", label="ONE CHANCE", te="ఒక్కటే ఛాన్స్")])
B("speed", "మంగళయాన్ మార్స్ దగ్గరికి చాలా వేగంగా దూసుకొస్తుంది. బ్రేక్ వేయకపోతే, పట్టు దొరకదు.",
  "Mangalyaan Mars dhaggariki chaalaa vegangaa dhoosukosthundhi. Break veyakapothe, pattu dhorakadhu.", 2, [
    S(CRAFT + " approaching the huge red planet Mars fast, Mars filling the right side", "coming in too fast to stay",
      "the red curve of Mars, the craft's dish pointing back", "wide shot, 24 mm lens")])
B("brake", "ఆ బ్రేక్ ఏంటి? అదే, మూడు వందల రోజులు నిద్రపోయిన ఆ మెయిన్ ఇంజన్.",
  "Aa break enti? Adhe, moodu vandhala rojulu nidhrapoyina aa main engine.", 2, [
    P("MOM-2.jpg#10")])
B("history", "ఇంకో విషయం. మార్స్ వైపు వెళ్ళిన మిషన్లలో, సగానికి పైగా ఫెయిల్ అయ్యాయి.",
  "Inko vishayam. Mars vaipu vellina missions lo, sagaaniki paigaa fail ayyaayi.", 2,
  scene=check("MISSIONS TO MARS", ("40 SPACECRAFT SENT", True, 0.6), ("23 LOST", False, 2.0), ("FIRST TRY: NOBODY YET", False, 3.4)),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("ng", "అప్పటివరకూ మార్స్ వైపు వెళ్ళిన నలభై మెషిన్లలో, ఇరవై మూడు దారిలోనే పోయాయి.",
  "Appativarakoo Mars vaipu vellina nalabhai machines lo, iravai moodu dhaarilone poyaayi.", 2, [
    S("a dark empty field of space with the red planet Mars small in the distance and faint grey debris of an old probe drifting", "many never made it",
      "a broken dish and a bent panel tumbling slowly, far away", "wide shot, 35 mm lens")])
B("firsttry", "ఇంకా షాకింగ్ ఏంటంటే, మొదటి ప్రయత్నంలోనే మార్స్‌ని పట్టుకున్న దేశం, అప్పటికి ఒక్కటీ లేదు.",
  "Inkaa shocking entante, modhati prayathnamlone Mars ni pattukunna dhesham, appatiki okkatee ledhu.", 2, [
    F("night sky stars", 1, "Image of the Soyuz MS-10 launch as seen from the International Space Station.jpg")], search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("japan", "మన పక్క దేశం జపాన్ కూడా ఒక మెషిన్ పంపింది. పేరు నోజోమి.",
  "Mana pakka dhesham Japan koodaa oka machine pampindhi. Peru Nozomi.", 2, [
    S("a small silver Japanese space probe with a dish and two panels drifting in black space, sunlight on one side", "another country's try",
      "a thin silver body, a white dish, no markings", "medium shot, 50 mm lens", **SPACE)])
B("noz1", "దారిలో ఒక వాల్వ్ పాడైంది, ఇంధనం గడ్డకట్టింది. అయినా జపాన్ టీమ్ వదల్లేదు.",
  "Dhaarilo oka valve paadaindhi, indhanam gaddakattindhi. Ayinaa Japan team vadhalledhu.", 2, [
    S("a small metal valve with a thin layer of white frost on it inside a dark spacecraft", "the fuel froze in the cold", "frost crystals on a copper pipe, darkness around",
      "tight close-up, 85 mm lens", **SPACE)])
B("noz2", "ఐదేళ్ళు ఓపిక పట్టి, టూ థౌజండ్ త్రీలో ఎలాగోలా మార్స్ దగ్గరికి తెచ్చారు.",
  "Aidhellu opika patti, two thousand three lo elaagolaa Mars dhaggariki thechchaaru.", 2, [
    F("milky way stars", 3, "PIA17461 Heading toward Gliese 445.jpg")])
B("noz3", "కానీ కథ అడ్డం తిరిగింది. ఎంటర్ అవ్వడానికి అయిదు రోజుల ముందు, మెయిన్ ఇంజన్ ఫెయిల్.",
  "Kaani katha addam thirigindhi. Enter avvadaaniki aidhu rojula mundhu, main engine fail.", 2, [
    S("the small silver probe tumbling slightly with its engine nozzle dark, the red planet Mars close behind it", "the engine does not answer",
      "the dish turned away, Mars filling the background", "medium wide shot, 35 mm lens")], reveal=True)
B("noz4", "నోజోమి మార్స్‌కి వెయ్యి కిలోమీటర్ల దూరం నుంచి దాటిపోయింది. ఇప్పటికీ సూర్యుడి చుట్టూ తిరుగుతోంది.",
  "Nozomi Mars ki veyyi kilometers dhooram nunchi dhaatipoyindhi. Ippatikee sooryudi chuttoo thiruguthondhi.", 2,
  scene=doc("Nozomi", "NASA Science: " + NOZ, "IT FLEW PAST MARS",
            ["On Dec. 9, 2003, in anticipation of the Mars orbit insertion planned for five days later, the main thruster failed, essentially ending the mission.",
             "The spacecraft passed by Mars at a range of about 620 miles (1,000 kilometers) and remains in heliocentric orbit."],
            "the main thruster failed, essentially ending the mission."),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("ourfear", "అంటే మంగళయాన్ టీమ్ భయం ఊహ కాదు. మన ఇంజన్ కూడా అలాగే మోసం చేస్తుందా?",
  "Ante Mangalyaan team bhayam ooha kaadhu. Mana engine koodaa alaage mosam chesthundhaa?", 2, [
    S(CRAFT + " small against the huge red curve of Mars, dark shadow on the planet", "the same danger waits", "the craft lit on one side only",
      "wide shot, 28 mm lens")])
B("far", "ఇంకో చిక్కు దూరం. మార్స్ దగ్గర ఉన్నప్పుడు, మెసేజ్ వెళ్ళి జవాబు రావడానికి ఇరవై నిమిషాలకు పైగా.",
  "Inko chikku dhooram. Mars dhaggara unnappudu, message velli javaabu raavadaaniki iravai nimishaalaku paigaa.", 2, [
    P("Goldstone DSN antenna.jpg"), F("radio telescope night", 1, "Dawn in the Apollo Valley, Goldstone Deep Space Communications Complex.jpg", cue="జవాబు")])
B("alone", "ఏదైనా తప్పు జరిగితే, బెంగళూరు నుంచి వెంటనే కాపాడలేరు. మెషిన్ తనంతట తనే నిర్ణయించుకోవాలి.",
  "Edhainaa thappu jarigithe, Bengaluru nunchi ventane kaapaadaleru. Machine thanantha thane nirnayinchukovaali.", 2, [
    S(CRAFT + " alone in black space with the small red planet ahead, its dish pointing back to a tiny blue dot", "too far for help",
      "the blue dot tiny behind, the red planet ahead", "very wide shot, 24 mm lens", **SPACE)])
B("auto", "అందుకే మంగళయాన్ లోపల, తనే ఆలోచించే ఒక సొంత సాఫ్ట్‌వేర్ బ్రెయిన్ పెట్టారు.",
  "Andhuke Mangalyaan lopala, thane aalochinche oka sontha software brain pettaaru.", 2, [
    S("a small green electronics board with chips and thin gold wires inside an open grey spacecraft box", "the craft's own brain", "tidy cables, a white label without text",
      "tight close-up, 85 mm lens", label="AUTONOMY", te="తనంతట తనే", **CLEAN)])
B("embdoc", "భారత ప్రభుత్వం నోట్‌లో, నలభై నిమిషాల ఆలస్యాన్ని కూడా తట్టుకునేలా కట్టాం అని రాశారు.",
  "Bhaaratha prabhuthvam note lo, nalabhai nimishaala aalasyaanni koodaa thattukunelaa kattaam ani raasaaru.", 2,
  scene=doc("Mars Orbiter Mission", "Government of India, Embassy note (2016): " + EMB, "40 MINUTES OF DELAY",
            ["To build high level of onboard autonomy within the Orbiter to deal with communication delay of the order of 40 minutes."],
            "communication delay of the order of 40 minutes."),
  search="File:Goldstone DSN antenna.jpg")
B("nasa", "అమెరికాలో నాసా పెద్ద డిష్‌లు కూడా, మంగళయాన్ గొంతు వినడానికి సాయం చేశాయి.",
  "America lo NASA peddha dishes koodaa, Mangalyaan gonthu vinadaaniki saayam chesaayi.", 2,
  scene=geomap([([77.37, 12.90], "BYALALU, INDIA", 0.5), ([-116.89, 35.43], "GOLDSTONE, USA", 1.8)]),
  search="File:Goldstone DSN antenna.jpg#30")

# ================================================================ 3 FOUR SECONDS
b.look(**ROOM, search="File:MOM-2.jpg")
B("q3", "ఇక పరీక్ష టైమ్. కానీ అసలు ఇంజన్ పని చేస్తుందో లేదో, ముందే ఎలా తెలుస్తుంది?",
  "Ika pareeksha time. Kaani asalu engine pani chesthundho ledho, mundhe elaa thelusthundhi?", 3, [
    S("rows of desks in a mission control room at night, one big wall screen showing a plain curve", "the night before the test",
      "a printed sheet on a desk, a steel tiffin box, monitor glow", "wide shot from the back, 28 mm lens")])
B("idea", "ఇస్రో ఒక ఆలోచన చేసింది. అసలు రోజుకి రెండు రోజుల ముందే, ఒక చిన్న టెస్ట్.",
  "ISRO oka aalochana chesindhi. Asalu rojuki rendu rojula mundhe, oka chinna test.", 3,
  scene=check("THE PLAN", ("22 SEP: A 4-SECOND TEST", True, 0.8), ("24 SEP: THE BIG BURN", True, 2.6)),
  search="File:MOM-2.jpg#10")

B("sep22", "సెప్టెంబర్ ఇరవై రెండు, టూ థౌజండ్ ఫోర్టీన్. మధ్యాహ్నం సరిగ్గా రెండున్నర గంటలు.",
  "September iravai rendu, two thousand fourteen. Madhyaahnam sariggaa rendunnara gantalu.", 3, [
    S("one engineer seen from behind sitting very still before three monitors, a wall clock above the big screen", "the minutes before the test",
      "the room silent, a pen held in one hand", "medium shot from behind, 50 mm lens", label="22 SEP 2014", frm="still", clip=(
          "the engineer sits still before the glowing monitors, seen from behind.",
          "the monitor light flickers softly on the desk.",
          "the camera moves slowly closer to the screens, the light stays steady to the end.",
          "very slow push in", "the person stays almost still, only the screen light changes", "a quiet room hum"))])
B("order", "కమాండ్ ముందే పంపేశారు. ఆ ఇంజన్ కేవలం నాలుగు సెకన్లు మండాలి, అంతే.",
  "Command mundhe pampesaaru. Aa engine kevalam naalugu secondlu mandaali, anthe.", 3, [
    F("airport radar", 1, "Goldstone Deep Space Communications Complex 25.06.2013.jpg")])
B("why4", "నాలుగే ఎందుకు? ఫ్యూయెల్ సరిగ్గా వెళ్తోందా, తోపు సరిగ్గా వస్తోందా అని చూడటానికి చాలు.",
  "Naaluge endhuku? Fuel sariggaa velthondhaa, thopu sariggaa vasthondhaa ani choodataaniki chaalu.", 3, [
    S("a single gauge needle on an old style dial at zero, beside a small green indicator lamp that is off", "waiting for a sign",
      "brushed steel panel, no readable numbers", "tight close-up, 85 mm lens", **{**ROOM, "people": "no people visible"})])
B("mavensame", "అదే రోజు, అమెరికా నాసా పంపిన మావెన్ కూడా మార్స్ చుట్టూ చేరింది.",
  "Adhe roju, America NASA pampina MAVEN koodaa Mars chuttoo cherindhi.", 3,
  scene=doc("MOM enters Mars orbit", "Nature India: " + NATIND, "TWO VISITORS", ["MOM is the second visitor to the planet in three days this week."], "MOM is the second visitor to the planet in three days this week."),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")

B("wait", "కానీ మన మంగళయాన్ నుంచి జవాబు రావాలి. గదిలో అందరూ స్క్రీన్ వైపే చూస్తున్నారు.",
  "Kaani mana Mangalyaan nunchi javaabu raavaali. Gadhilo andharoo screen vaipe choosthunnaaru.", 3, [
    S("a row of engineers seen from behind, small, all looking up at one big wall screen with one flat line", "everyone looks at one line",
      "silhouettes against the bright screen, chairs pushed back", "wide shot from behind, 28 mm lens")])
B("imagine", "ఒక్కసారి ఊహించండి. పది నెలలుగా పడుకున్న ఇంజన్, కోట్ల కిలోమీటర్ల అవతల.",
  "Okkasaari oohinchandi. Padhi nelalugaa padukunna engine, kotla kilometers avathala.", 3, [
    S(CRAFT + " in black space, the red planet Mars now big in the background", "the moment of the test", "the cold nozzle pointing forward",
      "medium wide shot, 35 mm lens", **{**MARS, "people": "no people visible"})])
B("line", "కొన్ని నిమిషాల తర్వాత, అప్పుడు స్క్రీన్ మీద ఆ గీత కదిలింది.",
  "Konni nimishaala tharvaatha, appudu screen meedha aa geetha kadhilindhi.", 3, [
    S("a big wall screen in a dark control room where one plain line suddenly bends upward", "the line moves", "the glow of the screen on the first row of desks",
      "medium shot, 50 mm lens", **{**ROOM, "people": "no people visible"})], reveal=True)
B("woke", "ఇంజన్ లేచింది. నాలుగు సెకన్లు, ప్రోగ్రామ్ చేసినట్టే, ఎగ్జాక్ట్‌గా మండి ఆగింది.",
  "Engine lechindhi. Naalugu secondlu, program chesinatte, exact gaa mandi aagindhi.", 3,
  scene=check("TEST FIRE, 22 SEP 2014", ("ENGINE STARTS", True, 0.6), ("4 SECONDS, AS PLANNED", True, 1.8), ("PATH CORRECTED", True, 3.0)),
  search="File:MOM-2.jpg")

B("post", "ఇస్రో అప్పుడు పెట్టిన మెసేజ్ ఇది. పర్ఫెక్ట్ బర్న్ అని రాసింది.",
  "ISRO appudu pettina message idhi. Perfect burn ani raasindhi.", 3,
  scene=doc("Mars Orbiter Mission test firing successful", "ISRO's post, as reported by The Planetary Society: " + PLAN22, "A PERFECT BURN",
            ["\"Test firing successful. We had a perfect burn for four seconds as programmed. The trajectory has been corrected. MOM will now go ahead with the nominal plan for the Mars orbit insertion.\""],
            "We had a perfect burn for four seconds as programmed.", style="news", outlet="The Planetary Society", date="22 Sep 2014"),
  search="File:MOM-2.jpg")
B("clap", "గదిలో చప్పట్లు. కానీ ఇది టెస్ట్ మాత్రమే. అసలు రోజు కూడా ఇలాగే లేస్తుందా?",
  "Gadhilo chappatlu. Kaani idhi test maathrame. Asalu roju koodaa ilaage lesthundhaa?", 3, [
    S("rows of empty office chairs turned toward a big bright screen after the room has stood up, papers on desks", "joy, but only half way",
      "a few hands blurred at the edge, faces never visible", "wide shot from behind, 28 mm lens")])
B("bonus", "ఆ నాలుగు సెకన్లతోనే, దారిని కూడా కొంచెం సరిచేశారు. ఒక్క దెబ్బతో రెండు పనులు.",
  "Aa naalugu secondlathone, dhaarini koodaa konchem sarichesaaru. Okka dhebbatho rendu panulu.", 3, [
    S("a faint dotted curve of light bending slightly to meet the edge of a red planet in black space", "the path is fixed too",
      "two dotted lines, the new one landing on Mars, no text", "wide shot, 28 mm lens", **{**MARS, "people": "no people visible"})])
B("butbig", "ఇప్పుడు అసలు పరీక్ష. నాలుగు సెకన్లు కాదు, ఇరవై నాలుగు నిమిషాలు.",
  "Ippudu asalu pareeksha. Naalugu secondlu kaadhu, iravai naalugu nimishaalu.", 3, [
    S("the red planet Mars huge and close, filling most of the frame, its night side black", "the real test is two days away",
      "dust haze on the edge, dark craters", "wide shot, 24 mm lens", label="24 MINUTES", te="ఇరవై నాలుగు నిమిషాలు", **MARS)])

# ================================================================ 4 BEHIND MARS
b.look(**MARS, search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("q4", "కానీ ఈసారి ఇంకో సమస్య. ఇంజన్ మండే టైమ్‌కి, మంగళయాన్ మనకి కనిపించదు.",
  "Kaani eesaari inko samasya. Engine mande time ki, Mangalyaan manaki kanipinchadhu.", 4, [
    S(CRAFT + " sliding toward the dark night side of Mars", "going out of sight", "the dark edge of Mars cutting across the frame",
      "medium wide shot, 35 mm lens")])
B("behind", "బర్న్ టైమ్‌కి అది మార్స్ వెనక వైపుకి వెళ్తుంది. మధ్యలో గ్రహమే అడ్డం.",
  "Burn time ki adhi Mars venaka vaipuki velthundhi. Madhyalo grahame addam.", 4, [
    S("the red planet Mars in black space, a tiny gold dot disappearing behind its dark edge", "Mars blocks the view", "a thin bright rim of sunlight on Mars",
      "very wide shot, 24 mm lens")])
B("blind", "అంటే బెంగళూరులో ఉన్నవాళ్ళకి, ఆ టైమ్‌లో ఒక్క సిగ్నల్ కూడా రాదు.",
  "Ante Bengaluru lo unnavaallaki, aa time lo okka signal koodaa raadhu.", 4,
  scene=check("BENGALURU, DURING THE BURN", ("SIGNAL FROM MANGALYAAN", False, 0.8), ("HELP FROM EARTH", False, 2.0)),
  search="File:Goldstone DSN antenna.jpg")

B("sep24", "దేశం మొత్తం టీవీల ముందు కూర్చుంది. సెప్టెంబర్ ఇరవై నాలుగు, తెల్లవారుజాము.",
  "Dhesham mottham TVs mundhu koorchundhi. September iravai naalugu, thellavaarujaamu.", 4, [
    S("an old television on a wooden stand in a Telugu home at dawn, a steel tumbler of filter coffee beside it, the screen glowing blue", "the country wakes up to watch",
      "a calendar on the wall, a window with grey dawn light", "medium shot, 35 mm lens", setting="a small Telugu home living room at dawn",
      weather="cool early morning", light="grey dawn light and the blue glow of the screen", grade="soft natural colours", people="no people visible")])
B("start", "ఉదయం ఏడు గంటల పదిహేడు నిమిషాలు. ఇంజన్ మళ్ళీ మండడం మొదలైంది.",
  "Udhayam edu gantala padhihedu nimishaalu. Engine malli mandadam modhalaindhi.", 4, [
    S("the gold craft close above the dark curve of Mars, a faint pale heat shimmer at its engine nozzle, no fire", "the big burn begins",
      "sunlight on the foil, Mars's night side below", "medium shot, 50 mm lens", label="07:17 AM", hero=True, frm="still", clip=(
          "the gold craft hangs above the dark curve of Mars.",
          "a faint pale shimmer trembles at the engine nozzle.",
          "the camera stays still as the craft slides slowly forward, the light stays steady to the end.",
          "locked camera", "the craft stays rigid, only the faint shimmer moves", "a deep low hum"))])
B("eight", "మెయిన్ ఇంజన్‌తో పాటు, ఎనిమిది చిన్న ఇంజన్లు కూడా కలిసి మండాయి.",
  "Main engine tho paatu, enimidhi chinna engines koodaa kalisi mandaayi.", 4, [
    S("the underside of the gold craft with one main nozzle in the middle and eight tiny thruster nozzles around it", "all nine together",
      "tiny nozzles, foil folds, black space", "tight close-up, 85 mm lens")])
B("slow", "వాటి పని ఒక్కటే. ఈ వేగాన్ని తగ్గించాలి, మార్స్ పట్టుకునేంత వరకూ.",
  "Vaati pani okkate. Ee vegaanni thagginchaali, Mars pattukunentha varakoo.", 4, [
    F("milky way stars", 6, "PIA17461 Heading toward Gliese 445.jpg")])
B("eclipse", "ఆ టైమ్‌లో మంగళయాన్ మార్స్ నీడలోకి వెళ్ళింది. సోలార్ ప్యానెల్‌కి ఎండ లేదు.",
  "Aa time lo Mangalyaan Mars needaloki vellindhi. Solar panel ki enda ledhu.", 4, [
    S(CRAFT + " inside the black shadow of Mars, only a faint red rim of the planet visible", "in the shadow of Mars",
      "the solar panel dark, no sunlight on it", "medium wide shot, 35 mm lens")])
B("own", "ఎవరూ చెప్పకుండానే, ఆ సాఫ్ట్‌వేర్ బ్రెయిన్ ఒక్కో స్టెప్ తనే చేసుకుంటూ వెళ్ళింది.",
  "Evaroo cheppakundaane, aa software brain okko step thane chesukuntu vellindhi.", 4,
  scene=doc("2 Days Out from the Red Planet, India's MOM Probe Test Fires Main Engine for Mars Orbit Insertion", UT22, "ON ITS OWN", ["The MOI braking burn will be carried out fully autonomously since MOM will be eclipsed by Mars due to the Sun-Earth-Mars geometry about five minutes prior to initiation of the engine firing."], "The MOI braking burn will be carried out fully autonomously", style="news", outlet="Universe Today", date="22 Sep 2014"),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")

B("room2", "మంగళయాన్ మార్స్ వెనక బ్రేక్ వేస్తోంది. బెంగళూరు కంట్రోల్ రూమ్‌లో అందరికీ ముచ్చెమటలు.",
  "Mangalyaan Mars venaka break vesthondhi. Bengaluru control room lo andharikee muchchematalu.", 4, [
    S("a row of engineers seen from behind, sitting very still in front of screens with flat lines", "a silent room",
      "a folded handkerchief on a desk, a wall clock", "medium shot from behind, 50 mm lens", **ROOM)])
B("minutes", "ఒక నిమిషం, రెండు, పది, ఇరవై... లోపల ఏం జరుగుతోందో ఏమీ తెలియదు.",
  "Oka nimisham, rendu, padhi, iravai... lopala em jaruguthondho emee theliyadhu.", 4, [
    S("a simple round wall clock above a big dark screen, its second hand moving", "minutes crawl", "the clock face plain, no logo",
      "tight close-up, 85 mm lens", **{**ROOM, "people": "no people visible"})])
B("burnfacts", "ఇంజన్ మొత్తం వెయ్యి మూడు వందల ఎనభై ఎనిమిది సెకన్లు మండింది. అంటే దాదాపు ఇరవై మూడు నిమిషాలు.",
  "Engine mottham veyyi moodu vandhala enabhai enimidhi secondlu mandindhi. Ante dhaadhaapu iravai moodu nimishaalu.", 4,
  scene=doc("India's Mars Orbiter Spacecraft successfully inserted into orbit around Red Planet", "ISRO release, 24 Sep 2014 (reprinted by ScienceDaily): " + SD24, "1388.67 SECONDS",
            ["The liquid engines firing operation, which began at 07:17:32 Hrs IST, lasted for 1388.67 seconds and changed the velocity of the spacecraft by 1099 metres/sec."],
            "lasted for 1388.67 seconds"),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("cricket", "ఒక టీ ట్వంటీ మ్యాచ్‌లో మూడు ఓవర్లు అయ్యేంత టైమ్, దూరంలో ఒంటరిగా.",
  "Oka T twenty match lo moodu overs ayyentha time, dhooramlo ontarigaa.", 4, [
    S("an empty village cricket pitch at dawn with three wooden stumps and a red ball on the grass", "the length of a few overs",
      "dew on the grass, a coconut tree at the edge", "low angle, 24 mm lens", setting="a village cricket ground in Andhra at dawn",
      weather="cool dawn mist", light="soft dawn light", grade="natural greens and warm dawn colours", people="no people visible")])
B("out", "బర్న్ అయిపోయాక, మంగళయాన్ మెల్లగా మార్స్ వెనక నుంచి బయటికి వచ్చింది.",
  "Burn ayipoyaaka, Mangalyaan mellagaa Mars venaka nunchi bayatiki vachchindhi.", 4, [
    S("a tiny gold dot coming out from behind the bright edge of the red planet Mars", "back in sight", "sunlight on the thin haze of Mars",
      "very wide shot, 24 mm lens")])
B("signal", "ఇప్పుడు దాని సిగ్నల్ భూమికి చేరాలి. ఆ సిగ్నల్ వస్తుందా, రాదా?",
  "Ippudu dhaani signal bhoomiki cheraali. Aa signal vasthundhaa, raadhaa?", 4, [
    F("radio telescope night", 1, "Dawn in the Apollo Valley, Goldstone Deep Space Communications Complex.jpg"), P("Goldstone DSN antenna.jpg#15", cue="భూమికి")])
B("yes", "అప్పుడు వచ్చింది ఆ సిగ్నల్. మంగళయాన్ ఇప్పుడు మార్స్ చుట్టూ తిరుగుతోంది.",
  "Appudu vachchindhi aa signal. Mangalyaan ippudu Mars chuttoo thiruguthondhi.", 4, [
    S(CRAFT + " in orbit above the bright sunlit face of Mars, its dish turned toward a tiny blue dot", "captured by Mars",
      "the red planet huge below, the craft small and steady", "wide shot, 35 mm lens", label="IN ORBIT", te="మార్స్ చుట్టూ", frm="still", clip=(
          "the gold craft hangs steady above the sunlit red planet.",
          "the thin haze line on the edge of Mars glows softly.",
          "the camera moves slowly to the side, the light stays steady to the end.",
          "slow pan right", "the craft stays rigid, only the camera moves", "a soft rising hum"))], reveal=True)
B("joy", "ఒక్కసారిగా గదిలో చప్పట్లు, కౌగిలింతలు, స్వీట్లు. ఉదయం ఎనిమిదికి ఇస్రో అధికారికంగా ప్రకటించింది.",
  "Okkasaarigaa gadhilo chappatlu, kougilinthalu, sweets. Udhayam enimidhiki ISRO adhikaarikangaa prakatinchindhi.", 4, [
    S("a plate of laddus on a desk in front of bright monitors, a few hands reaching for them at the edge", "sweets in the control room",
      "the laddus golden, a steel plate, papers on the desk", "tight close-up, 50 mm lens", **{**ROOM, "people": "hands only at the edge of the frame, no faces"})])
B("record", "మొదటి ప్రయత్నంలోనే మార్స్ చేరిన మొదటి దేశం మనదే. రికార్డులన్నీ బద్దలు.",
  "Modhati prayathnamlone Mars cherina modhati dhesham manadhe. Recordlanni baddhalu.", 4,
  scene=doc("President of India Congratulates ISRO", "Rashtrapati Bhavan, 24.09.2014: " + PRES, "FIRST IN THE MAIDEN ATTEMPT",
            ["The success has made India the first Asian country and ISRO the fourth space agency to send a satellite to the red planet.",
             "ISRO is also the first to enter the Martian Orbit in it’s maiden attempt."],
            "ISRO is also the first to enter the Martian Orbit in it’s maiden attempt."),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg", reveal=True)
B("asia", "ఆసియాలో మొదటి దేశం. ప్రపంచంలో మార్స్ చేరిన నాలుగో స్పేస్ ఏజెన్సీ.",
  "Asia lo modhati dhesham. Prapanchamlo Mars cherina naalugo space agency.", 4, [
    P("Mars Orbiter Mission Over Mars (15237158879).jpg#20")])
B("japanback", "జపాన్‌కి దక్కని ఆ ఒక్క ఛాన్స్, మన నిద్రపోయిన ఇంజన్ దక్కించుకుంది.",
  "Japan ki dhakkani aa okka chance, mana nidhrapoyina engine dhakkinchukundhi.", 4, [
    S("the small silver probe far away drifting in the dark on the left, the gold craft circling Mars on the right", "one missed, one made it",
      "two small craft, the red planet between them", "very wide shot, 24 mm lens")])
B("orbit", "ఇప్పుడు అది మూడు రోజులకు ఒకసారి, మార్స్ చుట్టూ ఒక పెద్ద చుట్టు తిరుగుతుంది.",
  "Ippudu adhi moodu rojulaku okasaari, Mars chuttoo oka peddha chuttu thiruguthundhi.", 4, [
    S("a long thin oval orbit drawn as a faint dotted line of light around the red planet Mars, one gold dot on it", "one round every three days",
      "the oval stretching far out into black space", "very wide shot, 24 mm lens", label="72 HOURS", te="ఒక చుట్టు")])

# ================================================================ 5 SIX MONTHS? NO, EIGHT YEARS
b.look(**MARS, search="File:Mars - Valles Marineris - December 5 2014 (23606822658).jpg")
B("q5", "ఇక్కడితో ఆగలేదు. ఆరు నెలల కోసం కట్టిన మెషిన్, ఎంత కాలం బతికిందో తెలుసా?",
  "Ikkaditho aagaledhu. Aaru nelala kosam kattina machine, entha kaalam bathikindho thelusaa?", 5, [
    P("Mars - Valles Marineris - December 5 2014 (23606822658).jpg")])
B("eyes", "మంగళయాన్ మార్స్‌ని తన కలర్ కెమెరాతో చూడటం మొదలుపెట్టింది. మొదటి ఫోటోలు రాగానే, మళ్ళీ ఆనందం.",
  "Mangalyaan Mars ni thana colour camera tho choodatam modhalupettindhi. Modhati photos raagaane, malli aanandham.", 5, [
    S("a small square camera lens on the side of the gold craft pointing down at the red surface of Mars", "the camera opens its eye",
      "the lens ring reflecting red light, foil around it", "tight close-up, 85 mm lens")])
B("full", "పొడవాటి చుట్టు వల్ల, మార్స్ మొత్తం గుండ్రంగా ఒకే ఫ్రేమ్‌లో వచ్చే ఫోటోలు తీసింది.",
  "Podavaati chuttu valla, Mars mottham gundrangaa oke frame lo vachche photos theesindhi.", 5, [
    S("the whole round red planet Mars seen from far away in one frame, white clouds near the top, dark lines across the middle", "the whole planet in one picture",
      "the thin haze line around the disc", "wide shot, 50 mm lens", label="FULL DISC", te="మొత్తం గ్రహం")])
B("deimos", "మార్స్ చిన్న చంద్రుడు డైమోస్ వెనక వైపుని, మొదటిసారి ఫోటో తీసింది కూడా మనదే.",
  "Mars chinna chandhrudu Deimos venaka vaipuni, modhatisaari photo theesindhi koodaa manadhe.", 5,
  scene=doc("Update on the Mars Orbiter Mission (MOM)", "ISRO, 3 Oct 2022: " + ISROEND, "THE FAR SIDE OF DEIMOS", ["The MOM spacecraft photographed, for the first time, the far side of Deimos, one of the natural satellites of Mars."], "photographed, for the first time, the far side of Deimos"),
  search="File:Mars - Valles Marineris - December 5 2014 (23606822658).jpg")

B("science", "మార్స్ వాతావరణంలో వాయువులు, దుమ్ము తుఫాను, ధ్రువాల మంచు... ఎన్నో కొలతలు.",
  "Mars vaathaavaranamlo vaayuvulu, dhummu thuphaanu, dhruvaala manchu... enno kolathalu.", 5, [
    P("Mars - Valles Marineris - December 5 2014 (23606822658).jpg#30"), F("earth moon space", 1, "On the Way Down (3036669129).jpg#20", cue="ధ్రువాల")])
B("ateyears", "ఆరు నెలల కోసం కట్టిన మెషిన్, దాదాపు ఎనిమిదేళ్ళు మార్స్ చుట్టూ తిరిగింది.",
  "Aaru nelala kosam kattina machine, dhaadhaapu enimidhellu Mars chuttoo thirigindhi.", 5,
  scene=check("MANGALYAAN", ("PLANNED: 6 MONTHS", True, 0.6), ("LIVED: ABOUT 8 YEARS", True, 2.0)),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg", reveal=True)
B("endnight", "టూ థౌజండ్ ట్వంటీ టూ ఏప్రిల్‌లో, ఒక చాలా పొడవైన గ్రహణం వచ్చింది.",
  "Two thousand twenty two April lo, oka chaalaa podavaina grahanam vachchindhi.", 5, [
    S(CRAFT + " in the long black shadow of Mars, the solar panel completely dark", "a very long night", "only the faint red rim of the planet",
      "medium wide shot, 35 mm lens")])
B("lost", "ఆ తర్వాత భూమితో కనెక్షన్ పోయింది. ఇంధనం కూడా అయిపోయి ఉంటుందని ఇస్రో తేల్చి చెప్పింది.",
  "Aa tharvaatha bhoomitho connection poyindhi. Indhanam koodaa ayipoyi untundhani ISRO thelchi cheppindhi.", 5,
  scene=doc("Update on the Mars Orbiter Mission (MOM)", "ISRO, 3 Oct 2022: " + ISROEND, "END OF LIFE",
            ["It was declared that the spacecraft is non-recoverable, and attained its end-of-life."],
            "It was declared that the spacecraft is non-recoverable, and attained its end-of-life."),
  search="File:Mars Orbiter Mission Over Mars (15237158879).jpg")
B("still", "ఈరోజు కూడా అది మౌనంగా మార్స్ చుట్టూనే ఉందని నమ్మకం. కానీ ఎవరూ మళ్ళీ చెక్ చేయలేదు.",
  "Eeroju koodaa adhi mounangaa Mars chuttoone undhani nammakam. Kaani evaroo malli check cheyaledhu.", 5, [
    S(CRAFT + " half in shadow above the red planet, its dish turned away from Earth", "silent, still circling", "a faint rim of light on the foil",
      "medium shot, 50 mm lens")])
B("cost", "ఇంకో లెక్క. ఈ మొత్తం మిషన్ ఖర్చు దాదాపు నాలుగు వందల యాభై కోట్ల రూపాయలు అని ఇస్రో అంచనా.",
  "Inko lekka. Ee mottham mission kharchu dhaadhaapu naalugu vandhala yaabhai kotla roopaayalu ani ISRO anchanaa.", 5,
  scene=doc("Illustrated Book on Mars Orbiter Mission", "ISRO: " + ISROBOOK, "ABOUT 450 CRORE", ["The cost of Mars Orbiter Mission was estimated to be about 450 crore Indian Rupees (about 80 million American Dollars)."], "estimated to be about 450 crore Indian Rupees"),
  search="File:MOM-2.jpg")

B("costante", "మనలో ప్రతి ఒక్కరికీ, నాలుగు రూపాయల కంటే తక్కువ. ఒక టీ ధర కూడా కాదు.",
  "Manalo prathi okkarikee, naalugu roopaayala kante thakkuva. Oka tea dhara koodaa kaadhu.", 5, [
    S("a small glass of hot tea on a wooden bench at a roadside tea stall, a few coins beside it", "less than a cup of tea each",
      "steam rising softly, an aluminium kettle behind", "tight close-up, 85 mm lens", setting="a roadside tea stall in a Telugu town",
      weather="cool evening", light="warm bulb light", grade="warm natural colours", people="no people visible")])
B("team", "ఈ మెషిన్‌ని డిజైన్ చేసి, కట్టి, పంపడానికి ఇస్రోకి పట్టిన టైమ్ రెండేళ్ళ కంటే తక్కువ.",
  "Ee machine ni design chesi, katti, pampadaaniki ISRO ki pattina time rendella kante thakkuva.", 5, [
    P("MOM-2.jpg#50"), P("Mars Orbiter Mission in cleanroom (2).jpg#20", cue="రెండేళ్ళ")])
B("lesson", "ఒక్క మాటలో చెప్పాలంటే, ఆ ఇంజన్ కథ ఓపిక కథ. పడుకున్నా, సమయానికి లేవాలి.",
  "Okka maatalo cheppaalante, aa engine katha opika katha. Padukunnaa, samayaaniki levaali.", 5, [
    S(CRAFT + " small and steady above the sunlit curve of Mars", "patience, then the moment", "soft light on the foil, Mars huge below",
      "wide shot, 35 mm lens")])
B("you", "మనలో కూడా ఎన్నో ఆశలు అలా పడుకుని ఉంటాయి. ఒక్క కిక్ కోసం ఎదురుచూస్తూ.",
  "Manalo koodaa enno aashalu alaa padukuni untaayi. Okka kick kosam edhuruchoosthoo.", 5, [
    F("night sky stars", 2, "FullMoon2010.jpg#25")])
B("terrace", "ఈ రాత్రి మీ డాబా మీద నుంచి ఆ ఎర్రటి చుక్కని వెతకండి. అక్కడే మన మంగళయాన్.",
  "Ee raathri mee daabaa meedha nunchi aa errati chukkani vethakandi. Akkade mana Mangalyaan.", 5, [
    S("a quiet Telugu town terrace at night with a plastic chair facing a sky full of stars, one small reddish star bright above the coconut tree", "look up tonight",
      "a clothes line, a tulsi pot, the water tank", "low angle, 24 mm lens", frm="still", hero=True, clip=(
          "the stars shine over the quiet terrace, the chair empty.",
          "the coconut leaves move softly in the night breeze.",
          "the camera stays still, the light stays steady to the end.",
          "locked camera", "only the leaves move, nothing else", "night crickets"), **TERRACE)])
B("sub", "మన ఇస్రో నిజమైన కథల కోసం, ఈ ఛానెల్‌ని సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana ISRO nijamaina kathala kosam, ee channel ni subscribe chesukondi.", 5, [P("Mars Orbitor Mission Launch.jpg#20")])


# ---------------------------------------------------------------- more beats, each from the sources below
I = b.insert
I("stake", "stake2", "ఒక్క పొరపాటు జరిగితే, వేల మంది రెండేళ్ళ కష్టం చీకట్లో కలిసిపోతుంది.",
  "Okka porapaatu jarigithe, vela mandhi rendella kashtam cheekatlo kalisipothundhi.", [
    P("Mars Orbiter Mission in cleanroom (1).jpg#15")])
I("launch", "nameq", "మంగళయాన్ అంటే మార్స్‌కి వెళ్ళే బండి అని అర్థం. పేరులోనే గమ్యం ఉంది.",
  "Mangalyaan ante Mars ki velle bandi ani artham. Perulone gamyam undhi.", [
    F("rocket launch", 2, "PSLV-C11 launch1.jpg")])
I("shar", "whypslv", "పెద్ద రాకెట్ జీ ఎస్ ఎల్ వీ అప్పట్లో వరుసగా ఫెయిల్ అవుతోంది. అందుకే నమ్మకమైన పీ ఎస్ ఎల్ వీ.",
  "Peddha rocket GSLV appatlo varusagaa fail avuthondhi. Andhuke nammakamaina PSLV.", [
    P("02 GSLV Mk III D2 with GSAT-29 on Second Launch Pad of Satish Dhawan Space Centre, Sriharikota (SDSC SHAR).jpg#30")], search="File:Mars Orbitor Mission Launch.jpg")
I("swing", "hohmann", "దీని వెనక ఒక లెక్క ఉంది. చాలా తక్కువ ఇంధనంతో మార్స్ చేరే దారి అది.",
  "Dheeni venaka oka lekka undhi. Chaalaa thakkuva indhanamtho Mars chere dhaari adhi.", [
    S("a faint dotted half-oval path of light around a small bright Sun, a blue dot at one end and a red dot at the other", "half an oval around the Sun",
      "no labels, the curve fading softly into black", "very wide shot, 24 mm lens", **SPACE)])
I("hohmann", "hohmann2", "సూర్యుడి చుట్టూ సగం గుడ్డు లాంటి దారి. మార్స్ అక్కడికి వచ్చే టైమ్‌కే మనమూ చేరాలి.",
  "Sooryudi chuttoo sagam guddu laanti dhaari. Mars akkadiki vachche time ke manamoo cheraali.", [
    F("milky way stars", 1, "PIA17461 Heading toward Gliese 445.jpg")])
I("first", "bus", "దాని బాడీ కొత్తది కాదు. చంద్రయాన్ వన్‌కి వాడిన అదే డిజైన్‌ని కొంచెం మార్చి వాడారు.",
  "Dhaani body kotthadhi kaadhu. Chandrayaan one ki vaadina adhe design ni konchem maarchi vaadaaru.", [
    P("MOM-2.jpg#20")])
I("bus", "five", "లోపల ఐదు చిన్న సైన్స్ పరికరాలు. అందులో ఒకటి, మార్స్ మీద మీథేన్ గ్యాస్‌ని వెతుకుతుంది.",
  "Lopala aidhu chinna science parikaraalu. Andhulo okati, Mars meedha methane gas ni vethukuthundhi.", [
    P("Mars Orbiter Mission in cleanroom (2).jpg#40")])
I("five", "methane", "భూమి మీద మీథేన్ ప్రాణుల నుంచి వస్తుంది, రాళ్ళ లోపలి నుంచి కూడా వస్తుంది. అదే క్లూ.",
  "Bhoomi meedha methane praanula nunchi vasthundhi, raalla lopali nunchi koodaa vasthundhi. Adhe clue.", [
    S("cows grazing in a wet green paddy field in Andhra at morning, mist over the field", "life makes this gas on Earth",
      "a few cows, a palm tree, water in the field", "wide shot, 35 mm lens", setting="paddy fields in coastal Andhra", weather="morning mist",
      light="soft morning light", grade="natural greens", people="no people visible")])
I("space", "space2", "అంత చలిలో ఇంధనం గడ్డకడుతుందా, వాల్వ్ పట్టేస్తుందా... ఎవరికీ తెలియదు.",
  "Antha chalilo indhanam gaddakaduthundhaa, valve pattesthundhaa... evarikee theliyadhu.", [
    S("a small metal valve and thin pipe on the gold craft in deep cold darkness, a faint blue rim light", "will the cold win",
      "tiny bolts, foil folds, no frost", "tight close-up, 85 mm lens", **SPACE)])
I("firsttry", "china", "టూ థౌజండ్ లెవెన్‌లో చైనా పంపిన యింగ్‌హువో వన్ కూడా, మార్స్ దాకా చేరలేదు.",
  "Two thousand eleven lo China pampina Yinghuo one koodaa, Mars dhaakaa cheraledhu.", [
    F("night sky stars", 2, "FullMoon2010.jpg#25")])
I("auto", "auto2", "తప్పు కనిపిస్తే గుర్తించి, ఆ భాగాన్ని పక్కకు పెట్టి, బ్యాకప్‌కి మారే లాజిక్ అది.",
  "Thappu kanipisthe gurthinchi, aa bhaagaanni pakkaku petti, backup ki maare logic adhi.", [
    S("two identical small grey electronic boxes side by side inside the craft, one with a tiny green light on and one with an amber light", "a backup ready to take over",
      "neat cables, gold foil edges", "tight close-up, 85 mm lens", **CLEAN)])
I("nasa", "idsn", "మనకి సొంత పెద్ద డిష్ కూడా ఉంది. బెంగళూరు బయట, ముప్పై రెండు మీటర్ల యాంటెన్నా.",
  "Manaki sontha peddha dish koodaa undhi. Bengaluru bayata, muppai rendu meters antenna.", [
    S("one huge white round radio dish antenna on a rocky hill near Bengaluru, scrub and boulders around, pointed up at the evening sky", "India's own deep space ear",
      "steel lattice under the dish, a small guard cabin with one lamp", "wide low shot, 24 mm lens", setting="a rocky hill with scrub and boulders near Bengaluru",
      weather="clear dry evening", light="soft evening light", grade="natural colours, realistic documentary look", people="no people visible")])
I("idsn", "idsnante", "అంటే దాదాపు పది అంతస్తుల బిల్డింగ్ అంత ఎత్తు ఉండే డిష్.",
  "Ante dhaadhaapu padhi anthasthula building antha etthu unde dish.", [
    F("radio telescope night", 1, "Dawn in the Apollo Valley, Goldstone Deep Space Communications Complex.jpg")])
I("idea", "near", "సెప్టెంబర్ ఇరవై రెండుకి, షెడ్యూల్ ప్రకారమే మంగళయాన్ మార్స్ దగ్గరికి చేరుకుంది.",
  "September iravai renduki, schedule prakaarame Mangalyaan Mars dhaggariki cherukundhi.", [
    S(CRAFT + " with the red planet Mars now large ahead of it, sunlight on the foil", "Mars is close now",
      "the haze edge of Mars, a few faint stars", "wide shot, 35 mm lens", **{**MARS, "people": "no people visible"})])
I("why4", "delay", "కానీ ఆ జవాబు భూమికి చేరడానికే, పది నిమిషాలకు పైగా పడుతుంది.",
  "Kaani aa javaabu bhoomiki cheradaanike, padhi nimishaalaku paigaa paduthundhi.", [
    P("Goldstone DSN antenna.jpg#10")])
I("woke", "relief", "తొమ్మిది నెలల కుంభకర్ణ నిద్ర తర్వాత కూడా, ఆ ఇంజన్ చక్కగా లేచింది.",
  "Thommidhi nelala Kumbhakarna nidhra tharvaatha koodaa, aa engine chakkagaa lechindhi.", [
    P("Mars Orbiter Mission Over Mars (15237158879).jpg#10")])
I("sep24", "dd", "దూరదర్శన్ లైవ్ చూపిస్తోంది. ఇస్రో కంట్రోల్ సెంటర్ బెంగళూరు దగ్గర పీణ్యాలో.",
  "Doordarshan live choopisthondhi. ISRO control center Bengaluru dhaggara Peenya lo.", [
    S("rows of desks with glowing monitors in a big control centre at dawn, a big front screen with one plain curve", "the whole room ready",
      "a printed timeline on a desk, a steel water bottle", "wide shot from the back, 28 mm lens", **ROOM)])
I("own", "own2", "ఎప్పుడు మొదలు పెట్టాలి, ఎప్పుడు ఆపాలి... అన్నీ ముందే అప్‌లోడ్ చేసిన కమాండ్స్.",
  "Eppudu modhalu pettaali, eppudu aapaali... annee mundhe upload chesina commands.", [
    S("a long list of plain glowing lines on a dark monitor, no readable text, one line highlighted", "the plan sent days earlier",
      "a cursor blinking, the screen edge dusty", "tight close-up, 85 mm lens", **{**ROOM, "people": "no people visible"})])
I("minutes", "twenty", "ఆ ఇరవై నిమిషాలు, ఆ గదిలో ఉన్నవాళ్ళకి ఇరవై గంటల్లా అనిపించి ఉంటాయి.",
  "Aa iravai nimishaalu, aa gadhilo unnavaallaki iravai gantallaa anipinchi untaayi.", [
    S("one engineer seen from behind with both hands folded under the chin, looking at a dark screen", "the longest minutes",
      "a wristwatch on the wrist, the screen glow", "medium shot from behind, 50 mm lens", **ROOM)])
I("costante", "maven", "అదే టైమ్‌లో వెళ్ళిన నాసా మావెన్ ఖర్చు, మనదానికి దాదాపు పది రెట్లు.",
  "Adhe time lo vellina NASA MAVEN kharchu, manadhaaniki dhaadhaapu padhi retlu.", [
    F("satellite orbit", 1, "Looking Homeward (3003323872).jpg")])
I("ateyears", "award", "అమెరికా నేషనల్ స్పేస్ సొసైటీ, ఈ టీమ్‌కి స్పేస్ పయనీర్ అవార్డ్ ఇచ్చింది.",
  "America National Space Society, ee team ki Space Pioneer award ichchindhi.", [
    P("MOM-2.jpg#40")])
I("deimos", "atlas", "ఆ ఫోటోలన్నీ కలిపి, ఇస్రో సైంటిస్ట్స్ ఒక మార్స్ అట్లాస్ కూడా తయారు చేశారు.",
  "Aa photolanni kalipi, ISRO scientists oka Mars atlas koodaa thayaaru chesaaru.", [
    P("Mars - Valles Marineris - December 5 2014 (23606822658).jpg#60")])
I("noz4", "noz5", "అంత కష్టపడి తెచ్చిన మెషిన్, చివరి అడుగులో జారిపోయింది. ఆ టీమ్ బాధ ఊహించండి.",
  "Antha kashtapadi thechchina machine, chivari adugulo jaaripoyindhi. Aa team baadha oohinchandi.", [
    F("milky way stars", 2, "PIA17461 Heading toward Gliese 445.jpg")])
I("lesson", "lesson2", "ఎంత దూరం వెళ్ళినా, ఎంత నిశ్శబ్దంగా ఉన్నా, సరైన క్షణంలో పని చేయడమే గొప్ప.",
  "Entha dhooram vellinaa, entha nishshabdhangaa unnaa, saraina kshanamlo pani cheyadame goppa.", [
    F("earth from space", 1, "Looking Homeward (3003323872).jpg")])

# ---------------------------------------------------------------- the proof table
claims = [
    C("Mangalyaan (Mars Orbiter Mission) is India's first interplanetary mission; it was launched on 5 November 2013 at 2:38 pm by PSLV-C25 from Sriharikota.",
      "name launch shar", "fact", [EMB, ISROC25, NAT13, NG13],
      "India's first interplanetary spacecraft “Mars Orbiter” was successfully launched on November 05, 2013 at 2:38 pm by India's Polar Satellite Launch Vehicle PSLV-C25 from Satish Dhawan Space Centre."),
    C("The rocket first put it into a long elliptical orbit around Earth (about 250 km x 23,500 km).", "weak oval", "fact", [ISROC25, EMB, NG13],
      "a highly elliptical Earth orbit with a perigee (nearest point to Earth) of 250 km and an apogee (farthest point to Earth) of 23,500 km"),
    C("Six main engine burns raised the orbit; the Trans-Mars Injection on 1 December 2013 sent it out of Earth's sphere of influence on a path around the Sun.", "plan dec1 free", "fact",
      [ISROPRO, EMB, SD24, PLANGO],
      "With six main engine burns, the spacecraft is gradually maneuvered into a departure hyperbolic trajectory with which it escapes from the Earth’s Sphere of Influence (SOI)"),
    C("It was the first Indian spacecraft to escape Earth's sphere of influence and orbit the Sun.", "first", "fact", [EMB, NATIND, PRES],
      "First Indian spacecraft to escape the Sphere Of Influence of Earth and orbit Sun."),
    C("The helio-centric path to Mars was about 680 million km.", "road ante", "fact", [EMB, NATIND],
      "the Spacecraft was placed on course to the Red Planet along a helio-centric path of 680 million km."),
    C("The main engine (440 N liquid engine) was not fired again for about 300 days, until the test on 22 September 2014; ISRO listed its restart after 300 days of dormancy as a mission challenge.",
      "engine proof then days challenge brake relief space2", "fact", [UNOOSA, EMB, NATIND, PLAN04, DH14],
      "Restart of 440N engine after 300 days of dormancy."),
    C("Nature India asked at the time whether the main engine, idle for nearly 10 months, would restart.", "proof worry", "fact", [NATIND, PLAN04, DH14],
      "there was still a question whether MOM's main engine — that had remained idle for nearly 10 months — would re-start"),
    C("Without a working engine at Mars the craft cannot slow down enough to be captured into Mars orbit.", "stake speed", "fact", [NATIND, PLANGO, DC22],
      "would re-start to perform the crucial manoeuvre and slow down the spacecraft enough to be captured into Mars orbit"),
    C("The craft carries 850 kg of fuel.", "fuel", "fact", [ISROMOM, UT22], "the MOM spacecraft carries 850 kg of fuel and 5 science payloads"),
    C("It was built to survive a wide range of temperatures and harsh radiation (thermal control, radiation shielding), with redundancy built into the design.", "redund", "fact", [EMB, UNOOSA, DH14],
      "To provide robust thermal environment and augmented radiation shielding to the spacecraft & payloads to cope with a wide range of thermal environment"),
    C("More than half of all spacecraft sent to Mars had been lost (23 of 40); nobody had succeeded on a first attempt.", "history ng firsttry", "fact", [NG13, NAT13],
      "more than half of all missions sent there—23 of 40 spacecraft—have been lost"),
    C("Japan's Nozomi: a faulty valve lost propellant; later its fuel froze; on 9 Dec 2003, five days before the planned Mars orbit insertion, its main thruster failed and it passed Mars at about 1,000 km and remains in orbit around the Sun.",
      "japan noz1 noz2 noz3 noz4 noz5 japanback", "fact", [NOZ, PLANGO, NAT14],
      "On Dec. 9, 2003, in anticipation of the Mars orbit insertion planned for five days later, the main thruster failed, essentially ending the mission."),
    C("Near Mars a radio signal took over 20 minutes for the round trip (about 21 minutes in September 2014); the craft was built with onboard autonomy for delays of the order of 40 minutes.",
      "far alone auto embdoc delay", "fact", [EMB, UT22, ISROOBJ, ISROMOM],
      "To build high level of onboard autonomy within the Orbiter to deal with communication delay of the order of 40 minutes."),
    C("NASA JPL's Deep Space Network supported tracking of the craft along with ISRO's own stations.", "nasa", "fact", [ISROGS, NG13, UNOOSA],
      "supplemented by Alcantara and Cuiaba TTC stations of INPE, Brazil, Hartebeestoek TTC station of SANSA and the DSN network of JPL, NASA."),
    C("On 22 September 2014 at about 2:30 pm IST the main engine was test-fired for about four seconds (3.968 s); ISRO called it a perfect burn and said the trajectory was corrected.",
      "idea sep22 order line woke post bonus", "fact", [NATIND, PLAN22, UT22, DC22],
      "This question was answered much to the to the relief of ISRO in the afternoon of September 22 by a four-second \"test firing\" which confirmed that the engine was alive and kicking."),
    C("ISRO's chairman said four seconds were enough to see that the fuel flow was proper and to measure the acceleration.", "why4", "fact", [PLAN22, NATIND],
      "four seconds are good enough to get at least three or four good points to know that the fluid flow is proper and also to measure the acceleration imparted correctly."),
    C("NASA's MAVEN entered Mars orbit on 22 September 2014, two days before MOM.", "mavensame", "fact", [NATIND, PLAN22, SPC14],
      "The US space agency NASA's Mars Atmosphere and Volatile Evolution mission (MAVEN) probe that was launched 18 November 2013 entered into Martian orbit two days ago on September 22."),
    C("The orbit insertion burn of about 24 minutes began at 07:17:32 IST on 24 September 2014 using the 440 N engine and eight smaller liquid engines; it lasted 1388.67 s.",
      "butbig start eight slow burnfacts cricket", "fact", [EMB, NATIND, SD24, SPC14],
      "India's Mars Orbiter Spacecraft successfully entered into an elliptical orbit around planet Mars by firing its 440 Newton Liquid Apogee Motor along with eight smaller liquid engines."),
    C("During the burn the craft was hidden behind Mars, so the burn ran autonomously; confirmation came only after it came out from behind Mars.", "q4 behind blind own out signal", "fact",
      [EMB, UT22, CS14],
      "Autonomy logics manage the spacecraft when communication interruptions occur when – (i) the spacecraft is occulted by planet Mars"),
    C("The burn took place while the craft was eclipsed by Mars.", "eclipse", "fact", [UT22, EMB, CS14],
      "The MOI braking burn will be carried out fully autonomously since MOM will be eclipsed by Mars due to the Sun-Earth-Mars geometry about five minutes prior to initiation of the engine firing."),
    C("The insertion was watched from the control centre at Peenya near Bangalore and telecast live by Doordarshan; ISRO confirmed the successful burn and orbit insertion at 8 a.m.; the control room erupted in applause, with hugs and sweets.",
      "sep24 dd yes joy", "fact", [NATIND, NAT14, SCIAM],
      "ISRO confirmed the successful burn and orbit insertion at 8 a.m."),
    C("India became the first Asian country and ISRO the fourth space agency to reach Mars, and the first to enter Mars orbit on the maiden attempt.", "record asia", "fact",
      [PRES, NAT14, EMB, PMO],
      "The success has made India the first Asian country and ISRO the fourth space agency to send a satellite to the red planet."),
    C("Its orbit around Mars took 72 hours 51 minutes 51 seconds (about 3.2 days).", "orbit", "fact", [NATIND, SD24, CS14],
      "the spacecraft will establish itself into a highly elliptical orbit of 423 km x 80,000 km, with a period of 3.2 days."),
    C("Its Mars Colour Camera sent pictures of Mars; ISRO later made an atlas of Mars from them.", "eyes atlas", "fact", [ISROEND, ISRO1Y, UNOOSA, DH22],
      "it also generated an atlas of Mars with the help of the colour camera onboard the mission."),
    C("Because of its elliptical orbit it took full-disc images of Mars, photographed the far side of Deimos for the first time, and gave results on the atmosphere, dust storms and polar ice caps.",
      "full deimos science", "fact", [ISROEND, UNOOSA, DH22],
      "The MOM spacecraft photographed, for the first time, the far side of Deimos, one of the natural satellites of Mars."),
    C("Designed for six months as a technology demonstrator, it lived about eight years in Mars orbit.", "q5 ateyears", "fact", [ISROEND, DH22, SPC22, ISROMOM],
      "despite being designed for a life-span of six months as a technology demonstrator, the MOM has lived for about eight years in the Martian orbit"),
    C("It lost communication after a long eclipse in April 2022; ISRO concluded the propellant must have been exhausted and declared it non-recoverable (statement of October 2022).",
      "endnight lost", "fact", [ISROEND, DH22, SPC22],
      "before losing communication with the ground station, as a result of a long eclipse in April 2022"),
    C("No report since ISRO's 2022 statement says where it is now; that it still circles Mars is an assumption.", "still", "legend", [ISROEND, SPC22],
      "It was declared that the spacecraft is non-recoverable, and attained its end-of-life."),
    C("ISRO estimated the mission cost at about 450 crore rupees (about Rs 3.2 per person for about 140 crore Indians: our arithmetic).", "cost costante", "fact", [ISROBOOK, DH14, CS14],
      "The cost of Mars Orbiter Mission was estimated to be about 450 crore Indian Rupees"),
    C("The spacecraft was designed, built and launched in less than two years.", "team", "fact", [ISRO1Y, NAT13, NATIND],
      "The MOM spacecraft was designed, built and launched in record period of less than two years."),
    C("Mangalyaan (Hindi) means 'Mars craft'.", "nameq", "fact", [NG13, NATIND, SPC14], "Mangalayan, which means \"Mars craft\" in Hindi"),
    C("ISRO used the proven PSLV rather than the more powerful GSLV, which had suffered repeated failures since 2001.", "whypslv", "fact", [NAT13, ISROMOM],
      "ISRO used its Polar Satellite Launch Vehicle C-25, a proven workhorse, rather than its more powerful Geosynchronous Satellite Launch Vehicle, which has suffered repeated failures since 2001."),
    C("The route is a Hohmann (minimum energy) transfer, roughly half an ellipse around the Sun, meeting Mars when Mars is there too.", "hohmann hohmann2", "fact", [ISROPRO, EMB, FG],
      "The flight path is roughly one half of an ellipse around sun. Eventually it will intersect the orbit of Mars at the exact moment when Mars is there too."),
    C("The craft is based on ISRO's I-1K bus, proven in Chandrayaan-1.", "bus", "fact", [ISROMOM, UNOOSA],
      "Based on the I-1-K satellite bus of ISRO that has proved its reliability over the years in Chandrayaan-1"),
    C("It carries five Indian science instruments, one of them a methane sensor.", "five", "fact", [ISROMOM, NAT13, NG13, EMB],
      "the MOM spacecraft carries 850 kg of fuel and 5 science payloads."),
    C("On Earth methane is produced both by living creatures and by geological processes.", "methane", "fact", [NG13, CS14],
      "On Earth, methane is produced both by living creatures and by geological processes."),
    C("China's Yinghuo-1 (2011) was an ill-fated attempt to reach Mars.", "china", "fact", [NAT14, NG13],
      "China and Japan have previously made ill-fated attempts to reach Mars, with the Yinghuo-1 and Nozomi probes respectively."),
    C("Onboard autonomy works through Fault Detection and Isolation logic.", "auto2", "fact", [UNOOSA, EMB],
      "Full scale on- board autonomy thro Fault Detection and Isolation Logic."),
    C("ISRO's Indian Deep Space Network outside Bengaluru has 32 m and 18 m antennas; IDSN-32 was the prime station for MOM (32 m is about ten floors: our comparison).",
      "idsn idsnante", "fact", [ISROMOM, UNOOSA], "IDSN's 32 m and 18 m diameter antennas are being complemented by NASA - JPL's Deep Space Network."),
    C("Mangalyaan arrived near Mars on 22 September 2014 as scheduled.", "near", "fact", [NATIND, PLAN22, DC22],
      "Mangalyaan arrived near the Red planet on 22 September as scheduled to carry out the final operation that would put it in an orbit around Mars."),
    C("Commands for the orbit insertion had been uploaded in advance so the craft could enter orbit automatically.", "own2", "fact", [EMB, DC22, UT22],
      "ISRO has already uploaded commands to help the spacecraft automatically enter the orbit."),
    C("MOM cost $69 million against MAVEN's $671 million.", "maven", "fact", [NATIND, UT22],
      "MOM created history by being the first interplanetary mission at a low cost — $69 million against MAVEN's $671million"),
    C("The MOM team won the US National Space Society's Space Pioneer Award (science and engineering, 2015).", "award", "fact", [EMB, UNOOSA],
      "team won the US based National Space Society’s ”Space Pioneer Award” for science and engineering category for the year 2015."),
    C("Mangalyaan was assembled by several thousand people over about two years.", "stake2", "fact", [NAT13, ISRO1Y],
      "a mostly home-grown effort assembled by several thousand personnel over two years"),
]
K = b.keys
b.write("mangalyaan-sleeping-engine", {
    "topic": "Mangalyaan's sleeping engine: India's Mars craft had to restart its main engine after about 300 days to be caught by Mars (2014)",
    "category": "space", "focus": "hit",
    "angle": "One machine in trouble: the main engine slept for about 300 days, Mars gives one chance (Japan's Nozomi missed it), "
             "a four-second test, then 24 minutes of burning behind Mars with nobody able to help; then six months planned, eight years lived",
    "title": "300 రోజులు నిద్రపోయిన ఇంజన్ లేచిందా?! | Mangalyaan Mars Mission Telugu",
    "title_b": "మార్స్ వెనక చీకట్లో ఆ 24 నిమిషాలు! | Mangalyaan Story in Telugu",
    "search_te": "మంగళయాన్ కథ, మార్స్ ఆర్బిటర్ మిషన్ తెలుగు",
    "thumbnail_text": "300 రోజుల నిద్ర|ఇంజన్ లేచిందా?!",
    "thumbnail_visual": "a small gold-foil box spacecraft with one long blue solar panel and a white dish antenna close above the huge rust-red planet Mars; one clear detail: the dark cold engine nozzle under it",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "ఒక్కటే|ఛాన్స్!", "visual": "a small gold spacecraft passing the edge of the red planet Mars in black space"},
        {"text": "4 సెకన్లు|అంతే!", "visual": "a mission control wall screen in a dark room with one line suddenly bending up"}],
    "thumbnail_design": {
        "subject": "close-up photograph of a small box-shaped spacecraft wrapped in crinkled gold foil with one long flat dark-blue solar panel wing and one large round white dish antenna, "
                   "the whole craft inside the frame with space around it, facing the camera at a slight angle, ordinary hard white sunlight from one side, plain dark background",
        "subject_style": "photo",
        "scene": "realistic photograph of the planet Mars seen from space, a huge rust-red curve with thin pale haze on its edge, natural colours, black space, an empty calm dark sky on the right",
        "big": [["MANGAL", "white"], ["YAAN", "yellow"]],
        "label": "300 DAYS నిద్ర... ఇంజన్ లేచిందా?",
        "tag": "ISRO  |  2014",
        "chips": [["300", "DAYS ASLEEP"], ["4", "SECONDS"]],
        "photos": [{"search": "File:MOM-2.jpg", "title_has": "MOM-2", "caption": "REAL: MANGALYAAN"},
                   {"search": "File:Mars Orbitor Mission Launch.jpg", "title_has": "Mars Orbitor Mission Launch", "caption": "REAL: LAUNCH 2013"}]},
    "description": [
        "మంగళయాన్ మెయిన్ ఇంజన్ టూ థౌజండ్ థర్టీన్ డిసెంబర్ ఒకటిన భూమి నుంచి తోసి, తర్వాత దాదాపు మూడు వందల రోజులు మౌనంగా ఉండిపోయింది. మార్స్ ఇచ్చే ఒక్క ఛాన్స్‌లో అది లేవకపోతే, మెషిన్ "
        "గ్రహం పక్క నుంచి దాటిపోతుంది. నాలుగు సెకన్ల టెస్ట్, మార్స్ వెనక చీకట్లో ఇరవై నాలుగు నిమిషాల బర్న్... ఆ రోజుల కథ ఈ వీడియోలో.",
        "జపాన్ నోజోమి ఎందుకు మార్స్‌ని దాటిపోయింది, మంగళయాన్ తనంతట తనే ఎలా నిర్ణయాలు తీసుకుంది, ఆరు నెలల కోసం కట్టిన మెషిన్ ఎనిమిదేళ్ళు ఎలా బతికింది: అన్నీ ఇస్రో, నాసా, నేచర్ ఆధారాలతో.",
        "The story of Mangalyaan (Mars Orbiter Mission) in Telugu: launched by PSLV-C25 from Sriharikota on 5 November 2013, pushed out of Earth's grip on 1 December 2013, its 440 N main engine then "
        "stayed off for about 300 days. ISRO test-fired it for four seconds on 22 September 2014 and on 24 September 2014 it burned for 1,388.67 seconds while the craft was hidden behind Mars, "
        "making India the first to reach Mars orbit on the first attempt. Japan's Nozomi, the onboard autonomy, the first images and the end of the mission in 2022. Main sources: ISRO; "
        "Nature and Nature India; Rashtrapati Bhavan; NASA Science (Nozomi); ISRO's 2015 UN presentation; National Geographic."],
    "tags": ["Mangalyaan", "Mangalyaan Telugu", "Mars Orbiter Mission", "Mars Orbiter Mission Telugu", "ISRO Telugu", "ISRO Mars mission", "Mars mission Telugu", "MOM ISRO",
             "PSLV-C25", "Nozomi", "Mars orbit insertion", "Indian space mission", "Space Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["నిద్రపోయిన ఇంజన్", "మూడు వందల రోజుల నిద్ర", "ఒక్కటే ఛాన్స్", "నాలుగు సెకన్లు", "మార్స్ వెనక చీకట్లో", "ఆరు నెలలు కాదు, ఎనిమిదేళ్ళు"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("India's Mars Orbiter Mission in Orbit - ISRO at UNCOPUOS (2015)", UNOOSA), ("Mars Orbiter Mission - Government of India note (2016)", EMB),
        ("MOM enters Mars orbit - Nature India (2014)", NATIND), ("India joins elite Mars club - Nature (2014)", NAT14), ("India launches Mars-bound probe - Nature (2013)", NAT13),
        ("President of India congratulates ISRO - Rashtrapati Bhavan (2014)", PRES), ("Update on the Mars Orbiter Mission - ISRO (2022)", ISROEND),
        ("Nozomi - NASA Science", NOZ), ("PSLV-C25 - ISRO", ISROC25), ("Mars Orbiter Mission profile - ISRO", ISROPRO), ("India shoots for Mars - National Geographic (2013)", NG13),
        ("Mars Orbiter Mission test firing successful - The Planetary Society (2014)", PLAN22)]],
    "comment": "పది నెలలు నిద్రపోయిన ఇంజన్ ఒక్క ఛాన్స్‌లో లేచింది. మీరైతే ఆ రోజు టెన్షన్ తట్టుకునేవాళ్ళా?",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["dark"], "to": K["promise"], "title": "300 రోజులు నిద్రపోయిన ఇంజన్! | Mangalyaan Telugu",
         "comment": "తొమ్మిది నెలలు ఆఫ్‌లో ఉన్న ఇంజన్ మళ్ళీ స్టార్ట్ అవుతుందని మీరు నమ్మేవాళ్ళా?"},
        {"from": K["japan"], "to": K["ourfear"], "title": "మార్స్‌ని దాటిపోయిన జపాన్ మెషిన్! | Nozomi Mars Telugu",
         "comment": "అయిదు రోజుల ముందు ఇంజన్ ఫెయిల్. ఆ టీమ్ బాధ ఊహించగలరా?"},
        {"from": K["imagine"], "to": K["clap"], "title": "ఆ నాలుగు సెకన్లు! | Mangalyaan Engine Test Telugu",
         "comment": "నాలుగు సెకన్ల టెస్ట్ కోసం రెండు రోజుల ముందే రిస్క్. ఇది సరైన నిర్ణయమేనా?"},
        {"from": K["room2"], "to": K["signal"], "title": "మార్స్ వెనక చీకట్లో 24 నిమిషాలు! | Mangalyaan Mars Orbit Telugu",
         "comment": "సిగ్నల్ రాని ఆ ఇరవై నిమిషాలు మీరు ఆ గదిలో ఉంటే ఏం చేసేవాళ్ళు?"}],
    "more_shorts": [
        {"from": K["q1"], "to": K["free"], "title": "ఊయల ఊపినట్టు మార్స్‌కి! | Mangalyaan Launch Telugu",
         "comment": "ఆరుసార్లు ఊపి, ఏడోసారి విసిరేశారు. ఈ ప్లాన్ మీకు ముందే తెలుసా?"},
        {"from": K["days"], "to": K["redund"], "title": "పది నెలలు తీయని బైక్ స్టార్ట్ అవుతుందా? | Mangalyaan Telugu",
         "comment": "మీ బైక్ ఎన్ని రోజులు తీయకపోతే స్టార్ట్ అవ్వదు?"},
        {"from": K["far"], "to": K["nasa"], "title": "తనంతట తనే ఆలోచించే మెషిన్! | Mangalyaan Autonomy Telugu",
         "comment": "నలభై నిమిషాల ఆలస్యం! అంత దూరం నుంచి మెషిన్‌ని ఎలా నడుపుతారు?"},
        {"from": K["record"], "to": K["orbit"], "title": "మొదటి ప్రయత్నంలోనే మార్స్! | India First Mars Telugu",
         "comment": "జపాన్‌కి దక్కనిది మనకి దక్కింది. ఈ రోజు మీకు గుర్తుందా?"},
        {"from": K["eyes"], "to": K["science"], "title": "మార్స్ చిన్న చంద్రుడి వెనక వైపు! | Mangalyaan Photos Telugu",
         "comment": "డైమోస్ వెనక వైపుని మొదట చూసింది మన కెమెరానే. ఇది మీకు తెలుసా?"},
        {"from": K["ateyears"], "to": K["still"], "title": "ఆరు నెలలకి కట్టారు, ఎనిమిదేళ్ళు బతికింది! | Mangalyaan Telugu",
         "comment": "ఆరు నెలల మెషిన్ ఎనిమిదేళ్ళు పని చేసింది. దీని సీక్రెట్ ఏంటని మీ అభిప్రాయం?"}],
})
