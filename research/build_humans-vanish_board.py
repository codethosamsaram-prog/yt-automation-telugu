"""Builds boards/queue/humans-vanish.json (the owner's pick of 29 Dec 2026, key 2026-12-29:humans-vanish; whatif).

    python research/build_humans-vanish_board.py [queue_order]

ANGLE (his note: "an Indian city and an Indian dam, hour by hour, then year by year"): one imagined clock in Hyderabad, seen
through Moti, a street dog at Tank Bund. Every consequence comes from a real place where people stopped or left: the
July 2012 grid collapse, the April 2020 lockdown air (NASA), Chernobyl and Pripyat since 1986 (wolves, horses, the dogs
of the pets left behind), concrete with steel inside (Imperial College), Hampi after 1565 (UNESCO), silt in Nagarjuna
Sagar (PIB, CWC as reported), CO2 that stays (NASA, USGS). The true surprise at the end: the man-made thing that lasts
longest is not on Earth but the Voyager record, and one of its greetings is Telugu. No country, no politics, no gore.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, doc, geomap, split

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="text, letters, numbers, logos, watermarks, cartoon look, neon glow, light beams, magic glow, fire, explosions, blood, dead bodies, famous faces, crowds, weapons, zombies")
S, C = b.ai, b.claim


def B(*a, search="", **k):
    first = next((s["search"] for s in (a[4] if len(a) > 4 else None) or [] if s.get("search")), "")
    pick = search or (first if first and len(first) <= 80 else b.cur["search"])
    b.beat(*a, search=pick if len(pick) <= 80 else "File:" + HYD_ROAD, **k)


def P(name, cue=""):
    """One exact, looked-at Commons file."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def clip(t0, t1, t2, cam, phys, snd):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm="still")


# ---- photos (contact sheets looked at, 2026-12-31)
PR_ROOF, PR_POOL, PR_WHEEL, PR_SHIP = ("View of Pripyat from the rooftop of a building 01.jpg", "Azure Swimming Pool in Pripyat, Ukraine.jpg",
                                       "Pripyats Ferris Wheel.jpg", "Abandoned ship in Pripyat.jpg")
PR_AIR, PR_VIEW, PR_HAMMER, PR_RIVER = ("Aerial view of Pripyat.jpg", "View of Chernobyl taken from Pripyat.JPG", "Hammer and sickle over Pripyat.jpg",
                                        "Pripyat River in Chernobyl 2019 G2.jpg")
HORSE1, HORSE2 = "Przewalski’s horse in Chernobyl.jpg", "Horses in Chernobyl, Ukraine.jpg"
HYD_FIN = "Financial District, Hyderabad - Skyline featuring Aparna Zenon and SAS iRA under construction.jpg"
HYD_NANA = "Nanakramguda, Hyderabad - Emerging high-rise skyline with construction cranes and IT corridor towers.jpg"
HYD_RAJA = "Rajapushpa Provincia and My Home Avatar complexes - High-rise residential skyline in Hyderabad.jpg"
HYD_ROAD, HYD_CLOUD = "Skyline of Hyderabad 11.jpg", "Skyline of Hyderabad 2.jpg"
REBAR = "Funchal Carbonatation Rebar.JPG"
HAMPI1, HAMPI2, HAMPI3, HAMPI4 = ("Hampi Bazaar.jpg", "East End of Hampi Bazaar.jpg", "Hampi Baazar overlooking Virupaksha Temple.jpg",
                                  "Hampi - Vittala Temple - Entrance Gopuram Top.jpg")
KRISHNA1, KRISHNA2 = "River Krishna at Srisailam Reservoir.jpg", "Afternoon in Nallamalla forest Krishna River.jpg"
REC_GOLD, REC_HOLD, REC_ON, VOY_ART = ("Voyager-golden-record-gold-plating-8-23-77 30217603524 o.jpg", "Voyager-golden-record-gold-plating-8-23-77 30217620534 o.jpg",
                                       "Record is attached to Voyager 1.jpg", "An artist’s concept of the Voyager spacecraft.jpg")
DOT = "Pale Blue Dot from Voyager 1 - PIA23645.png"

# ---- sources (all opened 2026-12-31)
UGA = "https://research.uga.edu/news/?p=16880"
SD = "https://www.sciencedaily.com/releases/2015/10/151005132553.htm"
NG16 = "https://www.nationalgeographic.com/animals/article/060418-chernobyl-wildlife-thirty-year-anniversary-science"
NGD = "https://www.nationalgeographic.com/premium/article/radioactive-dogs-chernobyl-strays-health-disease-mutation"
NBC = "https://www.nbcnews.com/science/science-news/can-dogs-chernobyl-teach-us-new-tricks-survival-rcna73382"
WIL = "https://digitalarchive.umd.edu/document/102673/download"
HIS = "https://www.history.com/articles/chernobyl-disaster-timeline"
BRU = "https://bura.brunel.ac.uk/bitstream/2438/22741/1/FullText.pdf"
PBS = "https://www.pbs.org/newshour/world/indian-power-being-restored-slowly-after-massive-grid-failures"
NASA_AIR = "https://earthobservatory.nasa.gov/images/146596/airborne-particle-levels-plummet-in-northern-india"
DTE = "https://www.downtoearth.org.in/news/air/aerosol-levels-at-20-year-low-in-north-india-nasa-satellite-data-70612"
IMP = "https://www.imperial.ac.uk/concrete-durability/research/reinforced-concrete/"
UNSW = "https://unsw.edu.au/newsroom/news/2016/06/the-problem-with-reinforced-concrete0"
HAMPI = "https://whc.unesco.org/en/list/241/"
PENN = "https://penn.museum/sites/VRP/html/Vijay_Hist.html"
NGH = "https://www.nationalgeographic.com/travel/article/pilgrimage-rock-hewn-temples-hampi-india"
VF = "https://science.nasa.gov/mission/voyager/voyager-1/"
PIB = "https://pib.gov.in/PressReleasePage.aspx?PRID=1914350"
DC = "https://www.deccanchronicle.com/nation/current-affairs/180618/nagarjunasagar-dam-loses-25-per-cent-storage.html"
NASA_CO2 = "https://science.nasa.gov/earth/climate-change/greenhouse-gases/the-atmosphere-getting-a-handle-on-carbon-dioxide/"
USGS = "https://www.usgs.gov/media/images/nasa-graph-atmospheric-carbon-dioxide-rise"
JOM = "https://home.iitk.ac.in/~bala/journalpaper/journal/journalpaper_8.pdf"
BOOK = "https://home.iitk.ac.in/~bala/journalpaper/books/book_1.pdf"
QUTB = "https://whc.unesco.org/en/list/233/"
JPL = "https://www.jpl.nasa.gov/news/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/"
SPC = "https://www.space.com/space-exploration/voyager/1-light-day-from-earth-nasas-voyager-1-probe-hits-huge-milestone-in-interstellar-space"
GREET = "https://science.nasa.gov/mission/voyager/golden-record-contents/greetings/"
USC = "https://scalar.usc.edu/works/hello-from-the-children-of-planet-earth/greetings-from-earth"
CARTER = "https://www.presidency.ucsb.edu/documents/voyager-spacecraft-statement-the-president"

# ---- looks
DOG = "one light brown Indian street dog with a white chest and one folded ear"
CITY = dict(setting="Tank Bund road beside a wide calm lake in Hyderabad, Telangana, a long stone embankment with old street lamps, modern tall buildings far behind",
            weather="still air, thin morning mist over the water", light="soft grey dawn light, steady to the end", grade="natural muted colours, realistic documentary photograph",
            people="no people visible")
NIGHT = dict(setting="a modern Indian city of tall apartment towers in Hyderabad, all windows dark, a wide empty road", weather="clear dry night air",
             light="no electric light anywhere, only faint starlight and a thin moon, steady to the end", grade="deep blue and black, natural night photograph", people="no people visible")
ZONE = dict(setting="an abandoned Soviet town of 1980s concrete apartment blocks in northern Ukraine, young birch and pine trees growing between the buildings",
            weather="cool cloudy day, light wind", light="flat soft grey daylight", grade="muted greens and greys, realistic documentary photograph", people="no people visible")
GREEN = dict(setting="an Indian city street in Hyderabad years after people left, cracked asphalt, shuttered shops with faded painted boards, young trees and grass in the cracks",
             weather="humid monsoon air after rain", light="soft green-grey daylight under cloud", grade="natural greens and greys, realistic photograph", people="no people visible")
DAM = dict(setting="a long grey stone dam with a row of steel spillway gates across a wide river among dry rocky hills in Telangana and Andhra Pradesh, a huge lake behind it",
           weather="heavy monsoon clouds, wet wind", light="grey overcast daylight", grade="natural muted colours, realistic documentary photograph", people="no people visible")
SPACE = dict(setting="deep space far beyond the planets, black sky full of small distant stars", weather="no air, still vacuum", light="faint distant starlight, steady to the end",
             grade="black and deep blue, realistic space photograph", people="no people visible")
DELHI = dict(setting="a stone courtyard of an old ruined mosque and temple complex in Delhi, carved grey stone pillars and arches, one tall dark iron pillar standing alone",
             weather="dry winter haze", light="soft low winter sun", grade="warm natural colours, realistic photograph", people="no people visible")

# ================================================================ 0 one morning
b.look(search="File:" + HYD_ROAD, **CITY)
B("dawn", "రేపు ఉదయం ఆరు గంటలు. హైదరాబాద్‌లో ఒక్క హారన్ లేదు.", "Repu udayam aaru gantalu. Hyderabad lo okka horn ledu.", 0, [
    S("an empty wide lakeside road at dawn with old street lamps still glowing and mist over the water", "a city road with nobody on it", "wet asphalt, a row of lamps, calm lake water, far towers in mist",
      "wide establishing shot, 24 mm lens, low angle", hero=True, label="NOBODY?",
      **clip("an empty lakeside road lies still at dawn, lamps glowing in mist.", "thin mist drifts slowly across the calm lake water.", "the mist keeps drifting, the road stays empty, the light stays steady to the end.",
             "locked wide camera, very slow push in", "only mist and water move", "soft wind, water lapping, no traffic")),
    P(HYD_ROAD, cue="హారన్")])
B("tea", "టీ బండి స్టవ్ ఆరిపోయింది. బస్సుల్లో... ఎవరూ లేరు.", "Tea bandi stove aaripoyindi. Bussullo... Evaroo leru.", 0, [
    S("a small roadside tea cart with steel kettles and glass cups left on a wooden counter, nobody near it", "the tea is still in the cups", "dented steel kettle, small glass cups, a folded newspaper",
      "medium shot, 35 mm lens, eye level"),
    S("an empty red city bus standing in the middle of a wide road with its doors open", "a bus with nobody inside", "open doors, empty seats seen through the windows, a dropped umbrella", "wide shot, 28 mm lens", cue="బస్సుల్లో")])
B("gone", "ఈ ఊహలో మనుషులంతా ఒక్క రాత్రిలో మాయం. జవాబులు మాత్రం సైన్స్‌వి.", "Ee oohalo manushulanthaa okka raathrilo maayam. Javaabulu maathram science vi.", 0, [P(HYD_NANA)])
B("proof", "మనుషులు వదిలేసిన ఒక నిజమైన చోటుని, సైంటిస్ట్స్ ఏళ్ళ తరబడి లెక్కపెట్టి చూశారు.", "Manushulu vadilesina oka nijamaina chotuni, scientists ella tharabadi lekkapetti choosaaru.", 0,
  scene=doc("Chernobyl: At site of world's worst nuclear disaster, the animals have returned", SD, "CURRENT BIOLOGY STUDY, 2015",
            ["Now, researchers reporting in the Cell Press journal Current Biology on October 5 have found that the Chernobyl site looks less like a disaster zone and more like a nature preserve, teeming with elk, roe deer, red deer, wild boar, and wolves."],
            "looks less like a disaster zone and more like a nature preserve"), search="File:" + PR_AIR, reveal=True)
B("humble", "నిజం చెప్పాలంటే, ఇవి చదివినప్పుడు నాకూ నమ్మబుద్ధి కాలేదు. మీతో పాటే నేనూ ఈ గడియారాన్ని ఫాలో అవుతాను.", "Nijam cheppaalante, ivi chadivinappudu naakoo nammabuddhi kaaledu. Meetho paate nenoo ee gadiyaaraanni follow avuthaanu.", 0, [P(PR_WHEEL)])
B("promise", "చివర్లో ఒక ప్రశ్నకి జవాబు దొరుకుతుంది. మనిషి చేసిన వాటిలో, అన్నిటికంటే ఎక్కువ కాలం ఏది బతుకుతుంది?", "Chivarlo oka prashnaki javaabu dorukuthundi. Manishi chesina vaatilo, annitikante ekkuva kaalam edi brathukuthundi?", 0, [
    S("a single small golden disc floating alone in black space among faint stars", "the last thing left", "soft reflections on the gold surface, tiny grooves", "tight close-up, 85 mm lens", **SPACE)])
B("telugu", "ఆ జవాబులో, మన తెలుగు భాష కూడా ఒక చిన్న పాత్ర పోషిస్తుంది.", "Aa javaabulo, mana Telugu bhaasha kooda oka chinna paathra poshisthundi.", 0, [P(REC_ON)])
B("moti", "ఈ కథలో మనతో ఉండేది ఒకే ఒక్క ప్రాణి. ట్యాంక్ బండ్ దగ్గర తిరిగే వీధి కుక్క, మోతీ.", "Ee kathalo manatho undedi oke okka praani. Tank Bund daggara thirige veedhi kukka, Moti.", 0, [
    S(DOG + " sitting alone on an empty stone embankment beside a calm lake at dawn", "Moti looks around for people", "the dog's ears up, wet stone, mist on the water", "medium shot, 50 mm lens, eye level of the dog")])

# ================================================================ 1 the first hours: the power
b.look(search="File:" + HYD_ROAD, **NIGHT)
B("lights", "మొదట మోతీకి ఏ తేడా తెలియలేదు. ఇదిగో చూడండి, స్ట్రీట్ లైట్లు ఇంకా వెలుగుతూనే ఉన్నాయి.", "Modata Moti ki e thedaa theliyaledu. Idigo choodandi, street lights inkaa veluguthoone unnaayi.", 1, [
    S("a row of street lamps still burning along an empty city road in early morning", "the lights do not know", "orange lamps, empty lanes, a closed petrol pump", "wide shot, 28 mm lens",
      **CITY), P(HYD_FIN, cue="లైట్లు")])
B("fans", "ఇళ్ళలో ఫ్యాన్లు తిరుగుతున్నాయి. ఫ్రిజ్‌లు నడుస్తున్నాయి. ఈ కరెంట్ ఎవరు పంపిస్తున్నారు?", "Illalo fanlu thiruguthunnaayi. Fridge lu naduusthunnaayi. Ee current evaru pampisthunnaaru?", 1, [
    S("a ceiling fan turning slowly in an empty Indian living room with a sofa and a calendar on the wall", "the fan still turns", "plastic chairs, a steel water bottle, morning light from a window", "medium shot, 35 mm lens",
      setting="a middle-class flat in Hyderabad", weather="still warm air", light="soft morning light through a window", grade="natural warm colours, realistic photograph",
      **clip("a ceiling fan turns slowly above an empty living room.", "the curtain moves a little in the fan's breeze.", "the fan keeps turning, the room stays empty, the light stays steady to the end.",
             "locked camera, very slow tilt down", "only the fan blades and the curtain move", "soft fan whirr, a far crow"))])
B("balance", "కరెంట్ ఎంత తయారవుతోంది, మనం ఎంత వాడుతున్నాం... ఈ రెండూ ప్రతి క్షణం సరిగ్గా సమానంగా ఉండాలి.", "Current entha thayaaravuthondi, manam entha vaaduthunnaam... Ee rendoo prathi kshanam sariggaa samaanamgaa undaali.", 1, [
    S("a large grid control room wall with a glowing map of power lines and rows of empty desks with screens", "nobody watches the screens", "blue screen light, empty office chairs, a headset left on a desk", "wide shot, 28 mm lens",
      setting="a big electricity grid control room in India", weather="cool air conditioned air", light="blue screen light in a dim room", grade="cool blue and grey, realistic photograph")])
B("people", "ఆ బ్యాలెన్స్‌ని రోజంతా చూసుకునేది మనుషులే. పవర్ స్టేషన్లలో, కంట్రోల్ రూముల్లో.", "Aa balance ni rojanthaa choosukunedi manushule. Power stationlalo, control roomullo.", 1, [
    S("a tall power line tower against a grey morning sky with cables stretching away", "the wires still hum", "steel lattice, insulators, birds on the cables", "low angle wide shot, 24 mm lens", **CITY)])
B("tilt", "కరెంట్ బ్యాలెన్స్ తప్పితే ఏమవుతుంది? మన దేశం దాన్ని ఒకసారి నిజంగానే చూసింది.", "Current balance thappithe emavuthundi? Mana desham daanni okasaari nijamgaane choosindi.", 1, [
    S("a dark Indian railway platform at night with a stopped electric train and no lights", "the day the grid fell", "dark signals, a stopped train, an empty platform", "wide shot, 28 mm lens",
      setting="a big Indian railway station in the north", weather="hot humid summer night", light="no electric light, only faint moonlight", grade="dark blue and grey, realistic photograph")])
B("blackout", "ఒక వేసవిలో, రెండు రోజుల్లో, ఒక్క దెబ్బతో మూడు రీజనల్ గ్రిడ్‌లు కుప్పకూలిపోయాయి.", "Oka vesavilo, rendu rojullo, okka debbatho moodu regional gridlu kuppakoolipoyaayi.", 1, None,
  check("WHEN THE GRID FELL", ("DAY 1: GRID DOWN", False, 0.6), ("DAY 2: THREE GRIDS DOWN", False, 1.8), ("HALF OF INDIA DARK", False, 3.0)), search="File:" + HYD_ROAD)
B("sixty", "కళ్లు తిరిగే నంబర్. అరవై కోట్ల మందికి పైగా కరెంట్ లేదు. అంటే, అప్పటి దేశంలో దాదాపు సగం మంది.", "Kallu thirige number. Aravai kotla mandiki paigaa current ledu. Ante, appati deshamlo daadaapu sagam mandi.", 1, [
    S("a dark Indian city street at night with shops shut and no lights in any window", "a city without power", "dark shop boards, a parked scooter, faint moonlight", "medium shot, 35 mm lens"), P(HYD_RAJA)], reveal=True)
B("paper", "అది జూలై, రెండు వేల పన్నెండు. రైళ్ళు ఆగిపోయాయి, ట్రాఫిక్ లైట్లు ఆరిపోయాయి.", "Adi July, rendu vela pannendu. Raillu aagipoyaayi, traffic lights aaripoyaayi.", 1,
  scene=doc("Investigation on July 2012 Indian Blackout", BRU, "BRUNEL UNIVERSITY LONDON", ["The power outage affected 620 million people in India."], "affected 620 million people"),
  search="File:" + HYD_RAJA)
B("worst", "అప్పట్లో పేపర్లు దాన్ని ప్రపంచంలోనే అతి పెద్ద బ్లాక్‌అవుట్ అన్నాయి.", "Appatlo paperlu daanni prapanchamlone athi pedda blackout annaayi.", 1, [
    S("a stack of old folded newspapers on a wooden bench beside a burnt-out candle", "the morning after", "faded paper, wax drops, a steel tumbler", "tight close-up, 85 mm lens",
      setting="a small Indian home in 2012", weather="still warm air", light="soft early daylight from a door", grade="natural muted colours, realistic photograph")])
B("engineers", "వేల మంది ఇంజనీర్లు పని చేస్తుండగానే, గ్రిడ్ రెండుసార్లు పడిపోయింది. మనుషులే లేకపోతే?", "Vela mandi engineerlu pani chesthundagaane, grid rendusaarlu padipoyindi. Manushule lekapothe?", 1, [
    S("an empty office chair in front of a dark control desk with a telephone off its hook", "nobody left to call", "a coiled phone cord, a cold cup of tea, papers", "medium close shot, 50 mm lens",
      setting="a grid control room in India", weather="still air", light="dim emergency light", grade="dark grey and green, realistic photograph")])
B("nobody", "అప్పుడు ఆ బ్యాలెన్స్‌ని ఎవరూ పట్టించుకోరు. ఏ స్విచ్ ఎవరూ నొక్కరు.", "Appudu aa balance ni evaroo pattinchukoru. E switch evaroo nokkaru.", 1, [P(HYD_NANA + "#10")])
B("dark", "ఊహించండి. అది ఎక్కువ రోజులు నిలవదు. ఒక రాత్రి... హైదరాబాద్ మొత్తం చీకటి.", "Oohinchandi. Adi ekkuva rojulu nilavadu. Oka raathri... Hyderabad mottham cheekati.", 1, [
    S("a city of tall apartment towers at night with every window dark under a starry sky", "the first night without power", "black window rows, a thin moon, the Milky Way faintly over the towers", "wide establishing shot, 24 mm lens",
      hero=True, label="LIGHTS OUT",
      **clip("dark apartment towers stand under a starry night sky.", "a few thin clouds drift slowly past the moon.", "the clouds keep drifting, the towers stay dark, the light stays steady to the end.",
             "locked wide camera, very slow tilt up", "only the clouds move", "crickets, a far dog barking"))], reveal=True)
B("stars", "ఆ రాత్రి మోతీ పైకి చూసింది. సిటీ మీద ఎప్పుడూ కనిపించనన్ని నక్షత్రాలు.", "Aa raathri Moti paiki choosindi. City meeda eppudoo kanipinchananni nakshathraalu.", 1, [
    S(DOG + " sitting on a dark empty road, its head raised to a sky full of stars", "Moti and the stars", "dark towers around, the dog small in the frame", "low wide shot, 28 mm lens")])
B("air", "కరెంట్ పోయింది. కానీ పెద్ద మార్పు, గాల్లో మొదలైంది.", "Current poyindi. Kaani pedda maarpu, gaallo modalaindi.", 1, [P(HYD_CLOUD)])

# ================================================================ 2 the first week: the air
b.look(search="File:" + HYD_CLOUD, **CITY)
B("clean", "వాహనాలు లేవు, ఫ్యాక్టరీల పొగ లేదు. గాలి ఎంత త్వరగా శుభ్రం అవుతుంది?", "Vaahanaalu levu, factory la poga ledu. Gaali entha thvaragaa shubhram avuthundi?", 2, [
    S("a wide empty flyover road in an Indian city under a very clear blue morning sky", "clear air over an empty road", "no vehicles, clean concrete, sharp far hills", "wide shot, 28 mm lens",
      light="bright clear morning light", grade="natural clear colours, realistic photograph")])
B("lockdown", "దీనికీ మన దేశంలోనే ఒక నిజమైన జవాబు ఉంది. లాక్‌డౌన్ గుర్తుందా?", "Deenikee mana deshamlone oka nijamaina javaabu undi. Lockdown gurthundaa?", 2, [
    S("a wide empty city road with closed shops and a single stray cow walking down the middle", "the year the roads went quiet", "shuttered shops, an empty bus stop, clear sky", "wide shot, 28 mm lens",
      light="soft clear daylight", grade="natural colours, realistic photograph")])
B("twenty", "మార్చి, రెండు వేల ఇరవై. దేశమంతా ఇళ్ళలోనే. రోడ్లు ఖాళీ, ఫ్యాక్టరీలు బంద్.", "March, rendu vela iravai. Deshamanthaa illalone. Roadlu khaali, factorylu bandh.", 2, None,
  check("INDIA, MARCH 2020", ("ROADS EMPTY", True, 0.8), ("FACTORIES SHUT", True, 2.2)), search="File:" + HYD_CLOUD)
B("nasa", "అప్పుడు నాసా శాటిలైట్లు ఉత్తర భారతం మీద గాల్లోని దుమ్ము, పొగ కణాల్ని కొలిచాయి.", "Appudu NASA satellites uttara bhaaratham meeda gaalloni dummu, poga kanaalni kolichaayi.", 2, [
    S("a satellite high above the Earth looking down at northern India with the Himalaya snow line and the plains below", "a satellite measures the haze", "solar panels, a thin blue atmosphere edge", "wide shot, 35 mm lens",
      setting="low Earth orbit above northern India", weather="no air, still vacuum", light="hard white sunlight from one side, steady to the end", grade="natural blue, white and black, realistic space photograph")])
B("week", "ఒక్క వారం. అంతే. ఆ కణాలు, ఇరవై ఏళ్ళలోనే అతి తక్కువ స్థాయికి పడిపోయాయి.", "Okka vaaram. Anthe. Aa kanaalu, iravai ellalone athi thakkuva sthaayiki padipoyaayi.", 2,
  scene=doc("Airborne Particle Levels Plummet in Northern India", NASA_AIR, "NASA EARTH OBSERVATORY, 2020",
            ["After just a week of reduced human activities, NASA satellite sensors observed aerosol levels at a 20-year low for this time of year in northern India."],
            "After just a week of reduced human activities"), search="File:" + HYD_CLOUD, reveal=True)
B("rain", "నిజాయితీగా చెప్పాలంటే, అదే వారం ఉత్తరాదిలో భారీ వర్షం కూడా పడింది. అదీ గాలిని కడిగేసింది.", "Nijaayitheegaa cheppaalante, ade vaaram uttaraadilo bhaaree varsham kooda padindi. Adee gaalini kadigesindi.", 2, [
    S("heavy rain falling on an empty wide road in a north Indian town with trees bending", "the rain helped", "puddles, falling drops, a closed tea stall", "medium shot, 35 mm lens",
      setting="a town in the plains of north India", weather="heavy rain", light="grey rainy daylight", grade="natural muted colours, realistic photograph")])
B("gupta", "వర్షం తర్వాత కూడా పొల్యూషన్ పెరగలేదు, అని నాసా సైంటిస్ట్ పవన్ గుప్తా చెప్పారు. మనం పూర్తిగా లేకపోతే?", "Varsham tharvaatha kooda pollution peragaledu, ani NASA scientist Pawan Gupta cheppaaru. Manam poorthigaa lekapothe?", 2, [
    S("a sharp clear view of snowy mountains far beyond green fields under a deep blue sky", "the air after the rain", "fields, a line of trees, sharp white peaks", "wide establishing shot, 24 mm lens",
      setting="green fields of Punjab with the Himalaya far behind", weather="very clear dry air", light="bright clear morning light", grade="natural clear colours, realistic photograph")])
B("half", "అది మనుషులు కొన్ని రోజులు ఆగితేనే. ఎప్పటికీ ఆగిపోతే, ఆ మార్పు ఇంకా పెద్దగా ఉంటుందని ఊహించొచ్చు.", "Adi manushulu konni rojulu aagithene. Eppatikee aagipothe, aa maarpu inkaa peddagaa untundani oohinchochu.", 2, [P(HYD_FIN + "#8")])
B("bins", "మోతీకి మాత్రం కొత్త కష్టం. చెత్త కుండీల్లో తిండి రోజురోజుకీ తగ్గిపోతోంది.", "Moti ki maathram kottha kashtam. Chettha kundeello thindi rojurojukee thaggipothondi.", 2, [
    S(DOG + " sniffing at an empty overturned plastic dustbin on a quiet street", "nothing left to eat", "an empty bin, dry leaves, a closed shop shutter", "medium shot, 35 mm lens, eye level of the dog", **GREEN)])
B("biryani", "బిర్యానీ హోటళ్ళ వెనక మిగిలే ఎముకలు లేవు. రోజూ అన్నం పెట్టే ఆంటీ లేదు.", "Biryani hotel la venaka migile emukalu levu. Roju annam pette aunty ledu.", 2, [
    S("the closed back door of a small restaurant kitchen with big empty cooking pots stacked outside", "the kitchen is cold", "dented aluminium pots, a dry drain, a folded tarp", "medium close shot, 50 mm lens", **GREEN)])
B("count", "లెక్క తప్పింది. మోతీ లాంటి కుక్కల తిండి, మనం మిగిల్చేదే.", "Lekka thappindi. Moti laanti kukkala thindi, manam migilchede.", 2, [
    S(DOG + " walking alone down the middle of an empty wide road, seen from behind", "Moti leaves the street", "long shadow, empty lanes, far towers", "slow tracking view, 50 mm lens, subject on the left third", **GREEN)])
B("chernobyl", "మోతీ బతుకుతుందా? దీనికి ఒక నిజమైన ఊరు జవాబు చెప్పింది. ఉక్రెయిన్‌లోని చెర్నోబిల్.", "Moti brathukuthundaa? Deeniki oka nijamaina ooru javaabu cheppindi. Ukraine loni Chernobyl.", 2, None,
  geomap([((30.05, 51.40), "PRIPYAT", 0.4), ((30.10, 51.27), "CHERNOBYL", 1.2), ((78.47, 17.39), "HYDERABAD", 2.4)], [((78.47, 17.39), (30.05, 51.40), 2.0)]), search="File:" + PR_AIR)

# ================================================================ 3 the town people left
b.look(search="File:" + PR_AIR, **ZONE)
B("blast", "ఏప్రిల్, నైన్టీన్ ఎయిటీ సిక్స్. చెర్నోబిల్ న్యూక్లియర్ ప్లాంట్‌లో పేలుడు, మంటలు.", "April, nineteen eighty six. Chernobyl nuclear plant lo peludu, mantalu.", 3, [P(PR_VIEW), P(PR_ROOF + "#5", cue="ప్లాంట్‌లో")])
B("buses", "మరుసటి రోజు మధ్యాహ్నం, వెయ్యికి పైగా బస్సులు పక్కనే ఉన్న ప్రిప్యాట్ ఊరికి వచ్చాయి.", "Marusati roju madhyaahnam, veyyiki paigaa bussulu pakkane unna Pripyat ooriki vachchaayi.", 3,
  scene=doc("Chernobyl Disaster: Timeline of Nuclear Accident", HIS, "HISTORY.COM",
            ["The evacuation of 47,000 inhabitants of Pripyat in over a thousand buses only took a few hours."], "in over a thousand buses only took a few hours"), search="File:" + PR_AIR)
B("hours", "కొన్ని గంటల్లోనే ఊరు మొత్తం ఖాళీ అయిపోయింది.", "Konni gantallone ooru mottham khaali aipoyindi.", 3, [
    S("a long line of 1980s yellow and white buses on a road between concrete apartment blocks", "the town leaves in one afternoon", "dusty road, birch trees, open bus doors", "wide shot, 28 mm lens",
      setting="a Soviet town of concrete apartment blocks in northern Ukraine in 1986", weather="warm spring afternoon", light="soft afternoon sun", grade="faded 1980s colour film, soft grain")])
B("toys", "ఇళ్ళు, స్కూళ్ళు, స్విమ్మింగ్ పూల్, పిల్లల జెయింట్ వీల్... అన్నీ అలాగే వదిలేశారు.", "Illu, schoollu, swimming pool, pillala giant wheel... Annee alaage vadilesaaru.", 3, [P(PR_POOL), P(PR_WHEEL + "#6", cue="జెయింట్")])
B("pets", "చాలా మంది తమ పెంపుడు కుక్కల్ని కూడా అక్కడే వదిలేయాల్సి వచ్చింది.", "Chaalaa mandi thama pempudu kukkalni kooda akkade vadileyaalsi vachchindi.", 3, [
    S("an empty Soviet apartment doorway with a dog lead hanging from a coat hook and a small food bowl on the floor", "what they could not take", "peeling paint, a dusty bowl, a wooden coat hook", "medium close shot, 50 mm lens")])
B("still", "ఈరోజుకీ ఆ జోన్‌లో వీధి కుక్కలు బతుకుతున్నాయి. సైంటిస్ట్స్ వాటి డీ ఎన్ ఏ పరిశీలించారు.", "Eerojukee aa zone lo veedhi kukkalu brathukuthunnaayi. Scientists vaati D N A parisheelinchaaru.", 3, [
    S("a scientist's gloved hands holding a small labelled blood sample tube in front of a blurred field station", "the dogs are tested", "white gloves, a small tube, a clipboard", "tight close-up, 85 mm lens",
      people="two adult hands in blue gloves only, no face")])
B("heirs", "వాటిలో చాలావరకు, ఆ రోజు వదిలేసిన పెంపుడు కుక్కల వారసులే. మరి మోతీ సంగతి?", "Vaatilo chaalaavaraku, aa roju vadilesina pempudu kukkala vaarasule. Mari Moti sangathi?", 3, [
    S("two light brown dogs resting on cracked concrete in front of an abandoned grey apartment block among trees", "the grandchildren of the pets", "weeds, broken windows behind, birch leaves", "wide shot, 35 mm lens"),
    P("Radioactive dog (38600487211).jpg", cue="వారసులే")], reveal=True)
B("chance", "మోతీ లాంటి కుక్కలకీ ఒక ఛాన్స్ ఉంది. కానీ సులువుగా మాత్రం కాదు.", "Moti laanti kukkalakee oka chance undi. Kaani suluvugaa maathram kaadu.", 3, [
    S(DOG + " drinking from a rain puddle in a cracked empty street with grass in the cracks", "Moti learns to live alone", "grass in the cracks, a faded shop sign, puddle reflections", "medium shot, 35 mm lens", **GREEN)])
B("twist", "చెర్నోబిల్ అడవుల్లో, మనుషులు లేని చోట, ఇంకేం పెరిగాయి? ఇక్కడే పెద్ద ట్విస్ట్.", "Chernobyl adavullo, manushulu leni chota, inkem perigaayi? Ikkade pedda twist.", 3, [P(PR_RIVER)])
B("census", "సైంటిస్ట్స్ హెలికాప్టర్ల నుంచి, చెట్లకి కట్టిన కెమెరాల నుంచి జంతువుల్ని లెక్కపెట్టారు.", "Scientists helicopterla nunchi, chetlaki kattina cameraala nunchi janthuvulni lekkapettaaru.", 3, [
    S("a small trail camera strapped to a birch tree trunk in a quiet forest clearing", "a camera that waits", "green moss, a strap, dry leaves on the ground", "tight close-up, 85 mm lens",
      **clip("a small trail camera hangs still on a birch trunk in a quiet forest.", "a few leaves fall slowly past the camera.", "the leaves keep falling, the camera stays still, the light stays steady to the end.",
             "locked camera, very slow push in", "only falling leaves move", "soft wind, birdsong"))])
B("deer", "ఎల్క్ దుప్పులు, జింకలు, అడవి పందులు... అన్నీ మామూలు అడవుల్లో ఉన్నంత సంఖ్యలో ఉన్నాయి.", "Elk duppulu, jinkalu, adavi pandulu... Annee maamoolu adavullo unnantha sankhyalo unnaayi.", 3, None,
  check("CHERNOBYL ZONE TODAY", ("ELK", True, 0.6), ("DEER", True, 1.4), ("WILD BOAR", True, 2.2)), search="File:" + PR_AIR)
B("wolves", "షాకింగ్ ఏంటంటే, తోడేళ్ళు. పక్కనే ఉన్న నేచర్ రిజర్వుల కంటే, ఏడు రెట్లు ఎక్కువ.", "Shocking entante, thodellu. Pakkane unna nature reservula kante, edu retlu ekkuva.", 3, [
    S("a grey wolf standing still on an empty cracked road between birch trees, seen from far away", "more wolves than anywhere near", "faded road lines, tall weeds, a rusty sign", "wide shot, 50 mm lens",
      label="7 TIMES MORE", te="ఏడు రెట్లు")], reveal=True)
B("how", "రేడియేషన్ ఉన్న చోటే! ఇదెలా సాధ్యం?", "Radiation unna chote! Idelaa saadhyam?", 3, [P(PR_AIR)])
B("smith", "ప్రొఫెసర్ జిమ్ స్మిత్ మాట ఇది. రేడియేషన్ జంతువులకి మంచిదని కాదు.", "Professor Jim Smith maata idi. Radiation janthuvulaki manchidani kaadu.", 3,
  scene=doc("Chernobyl: At site of world's worst nuclear disaster, the animals have returned", SD, "PROF. JIM SMITH, UNIVERSITY OF PORTSMOUTH",
            ["\"This doesn't mean radiation is good for wildlife, just that the effects of human habitation, including hunting, farming, and forestry, are a lot worse."],
            "the effects of human habitation, including hunting, farming, and forestry, are a lot worse"), search="File:" + PR_AIR)
B("worse", "వేట, వ్యవసాయం, చెట్లు నరకడం... మనుషులు చేసే ఆ నష్టం, రేడియేషన్ కంటే చాలా ఎక్కువ.", "Veta, vyavasaayam, chetlu narakadam... Manushulu chese aa nashtam, radiation kante chaalaa ekkuva.", 3, [
    S("a long row of freshly cut tree stumps at the edge of a forest with tractor tracks in the mud", "what people do to a forest", "fresh sawdust, deep tyre marks, a broken branch", "wide shot, 28 mm lens",
      setting="a farmed forest edge in eastern Europe", weather="cool cloudy day", light="flat grey daylight", grade="muted natural colours, realistic photograph")])
B("story", "కథ అడ్డం తిరిగింది. జంతువులకి పెద్ద ప్రమాదం ప్లాంట్ కాదు... మనమే. మరి అంతా బాగుందా?", "Katha addam thirigindi. Janthuvulaki pedda pramaadam plant kaadu... Maname. Mari anthaa baagundaa?", 3, [P(PR_HAMMER)], reveal=True)
B("doubt", "అయితే అన్నీ బాగున్నాయని కాదు. జంతువులు అక్కడ ఎంత బాగున్నాయో, సైంటిస్ట్స్ మధ్యే తేడాలు ఉన్నాయి.", "Aithe annee baagunnaayani kaadu. Janthuvulu akkada entha baagunnaayo, scientists madhye thedaalu unnaayi.", 3, [P(PR_SHIP)])
B("horses", "కథ ఇక్కడితో ఆగలేదు. అంతరించిపోతున్న ప్రెవాల్స్కీ అడవి గుర్రాల్ని, నైన్టీన్ నైన్టీ ఎయిట్‌లో ఆ జోన్‌లో వదిలారు.", "Katha ikkaditho aagaledu. Antharinchipothunna Przewalski adavi gurraalni, nineteen ninety eight lo aa zone lo vadilaaru.", 3, [P(HORSE1), P(HORSE2, cue="ఆ")])
B("lesson", "ఒక్క మాటలో చెప్పాలంటే, మనుషులు తప్పుకుంటే, అడవి చాలా త్వరగా తిరిగొస్తుంది.", "Okka maatalo cheppaalante, manushulu thappukunte, adavi chaalaa thvaragaa thirigosthundi.", 3, None,
  scene=split("File:" + PR_HAMMER + "#30", "1986: A TOWN", "File:" + PR_AIR + "#80", "NOW: A FOREST"), search="File:" + PR_AIR)

# ================================================================ 4 the concrete city
b.look(search="File:" + HYD_ROAD, **GREEN)
B("tenyears", "మళ్ళీ హైదరాబాద్. పదేళ్ళు గడిచాయి. మోతీ లేదు, కానీ దాని మనవళ్ళు తిరుగుతున్నాయి.", "Mallee Hyderabad. Padellu gadichaayi. Moti ledu, kaani daani manavallu thiruguthunnaayi.", 4, [
    S("three young light brown street dogs walking together down an overgrown city road with grass and young trees in the cracks", "Moti's grandchildren", "faded zebra crossing, a rusted car with weeds, shuttered shops", "wide shot, 28 mm lens",
      **clip("three dogs stand on an overgrown city road among weeds.", "the grass around them sways in a light wind.", "the grass keeps swaying, the dogs stay where they are, the light stays steady to the end.",
             "locked wide camera, very slow push in", "only grass and leaves move, the dogs barely move", "wind in grass, birds"))])
B("grass", "రోడ్ల పగుళ్ళలో గడ్డి. ఫుట్‌పాత్‌ల మీద చిన్న చెట్లు. బిల్డింగ్ గోడల మీద నాచు.", "Roadla pagullalo gaddi. Footpath la meeda chinna chetlu. Building godala meeda naachu.", 4, [
    S("green moss and small plants growing along a cracked grey concrete wall of an Indian apartment block", "the city turns green", "black water stains, a peepal sapling in a crack, a rusty pipe", "tight close-up, 85 mm lens"), P(PR_ROOF + "#40", cue="బిల్డింగ్")])
B("pripyatnow", "ఊహ కాదు, ప్రిప్యాట్ ఫోటోలు చూడండి. ఊరి మధ్యలో ఇప్పుడు అడవి పెరిగింది.", "Ooha kaadu, Pripyat photolu choodandi. Oori madhyalo ippudu adavi perigindi.", 4, [P(PR_AIR + "#55")])
B("towers", "హైదరాబాద్ టవర్లు మనుషులు లేకుండా ఎన్నాళ్ళు నిలుస్తాయి? జవాబు, లోపలి ఇనుప కడ్డీల్లో ఉంది.", "Hyderabad towerlu manushulu lekunda ennaallu nilusthaayi? Javaabu, lopali inupa kaddeello undi.", 4, [P(HYD_FIN + "#25")])
B("rcc", "మన బిల్డింగ్‌ల కాంక్రీట్ లోపల స్టీల్ కడ్డీలు ఉంటాయి. దీన్ని ఆర్ సీ సీ అని పిలుస్తారు.", "Mana building la concrete lopala steel kaddeelu untaayi. Deenni R C C ani pilusthaaru.", 4, None,
  check("INSIDE OUR BUILDINGS", ("CONCRETE", True, 0.6), ("STEEL BARS", True, 1.6), ("RAIN WATER", False, 3.0)), search="File:" + REBAR)
B("water", "వర్షం నీళ్ళు చిన్న చిన్న పగుళ్ళలోకి దిగుతాయి. లోపలి స్టీల్‌కి తుప్పు పడుతుంది.", "Varsham neellu chinna chinna pagullaloki digutaayi. Lopali steel ki thuppu paduthundi.", 4, [
    S("rain water running down a cracked grey concrete column with a brown rust stain leaking out of the crack", "water finds the steel", "drops on the crack, a rust streak, peeling paint", "tight close-up, 85 mm lens",
      weather="steady monsoon rain", **clip("rain water runs slowly down a cracked concrete column.", "a thin brown rust stain spreads slowly along the wet crack.", "the water keeps running, the column stays still, the light stays steady to the end.",
                                            "locked close-up camera", "only water drops run down", "steady rain, dripping"))])
B("push", "తుప్పు పెరిగేకొద్దీ, అది లోపల నుంచి కాంక్రీట్‌ని నెట్టేస్తుంది. పగుళ్ళు ఇంకా పెద్దవి అవుతాయి.", "Thuppu perigekoddee, adi lopala nunchi concrete ni nettesthundi. Pagullu inkaa peddavi avuthaayi.", 4, [P(REBAR + "#30")])
B("imperial", "లండన్ ఇంపీరియల్ కాలేజ్ ఇంజనీర్లు రాసింది ఇదే. చివరికి, బిల్డింగ్ కూలిపోవచ్చు.", "London Imperial College engineerlu raasindi ide. Chivariki, building koolipovachchu.", 4,
  scene=doc("Microstructure of corroded reinforced concrete", IMP, "IMPERIAL COLLEGE LONDON",
            ["Corrosion causes cracking and spalling of the concrete cover, loss of load bearing capacity and ultimately structural collapse."], "ultimately structural collapse"),
  search="File:" + REBAR)
B("paint", "మనం ఉన్నప్పుడు, ఎవరో ఒకరు పెయింట్ వేస్తారు, లీకులు ఆపుతారు. ఎవరూ లేకపోతే, ఆ పని ఆగిపోతుంది.", "Manam unnappudu, evaro okaru paint vesthaaru, leakulu aaputhaaru. Evaroo lekapothe, aa pani aagipothundi.", 4, [
    S("a dry paint roller and an empty paint bucket left on a balcony floor covered in dead leaves", "no one to fix it", "dry paint, leaves, a rusted railing", "medium close shot, 50 mm lens")])
B("decades", "సాదా కాంక్రీట్ వందల ఏళ్ళు నిలుస్తుంది. స్టీల్ ఉన్నది, తుప్పు పడితే దశాబ్దాల్లోనే పాడవ్వచ్చు. మరి మన టవర్లు?", "Saadaa concrete vandala ellu nilusthundi. Steel unnadi, thuppu padithe dashaabdaallone paadavvachchu. Mari mana towerlu?", 4,
  scene=split("File:" + HAMPI4 + "#45", "STONE: CENTURIES", "File:" + REBAR + "#50", "STEEL + CONCRETE: DECADES"), search="File:" + REBAR, reveal=True)
B("before", "అంటే, మన కళ్ళముందే కట్టిన ఈ కొత్త టవర్లు, పాత రాతి గుళ్ళ కంటే ముందే పడిపోవచ్చు.", "Ante, mana kallamunde kattina ee kottha towerlu, paatha raathi gulla kante munde padipovachchu.", 4, [P(HYD_RAJA + "#30")])
B("hampi", "నమ్మడం కష్టంగా ఉందా? మన దక్షిణాదిలోనే దీనికి ఒక పెద్ద రుజువు ఉంది. హంపి.", "Nammadam kashtamgaa undaa? Mana dakshinaadilone deeniki oka pedda rujuvu undi. Hampi.", 4, [P(HAMPI1)])
B("capital", "ఒకప్పుడు విజయనగర సామ్రాజ్యానికి చివరి రాజధాని. ప్రపంచ యాత్రికులు మెచ్చుకున్న నగరం.", "Okappudu Vijayanagara saamraajyaaniki chivari raajadhaani. Prapancha yaathrikulu mechchukunna nagaram.", 4, [P(HAMPI3)])
B("fifteen", "పదిహేను వందల అరవై ఐదులో యుద్ధం తర్వాత, నెలల తరబడి దోచుకున్నారు. తర్వాత నగరాన్ని వదిలేశారు.", "Padihenu vandala aravai aidulo yuddham tharvaatha, nelala tharabadi dochukunnaaru. Tharvaatha nagaraanni vadilesaaru.", 4,
  scene=doc("Photo story: a pilgrimage to the rock-hewn temples of Hampi, India", NGH, "NATIONAL GEOGRAPHIC",
            ["Conquered by a group of sultanates known as the Deccan Confederation in 1565, the city was plundered for months before being abandoned."], "the city was plundered for months before being abandoned"),
  search="File:" + HAMPI1)
B("stood", "నాలుగున్నర శతాబ్దాల తర్వాత కూడా, అక్కడ వెయ్యికి పైగా రాతి కట్టడాలు నిలబడి ఉన్నాయి. కొన్ని సగం కూలిపోయి.", "Naalugunnara shathaabdaala tharvaatha kooda, akkada veyyiki paigaa raathi kattadaalu nilabadi unnaayi. Konni sagam koolipoyi.", 4, [P(HAMPI2), P(HAMPI4, cue="కొన్ని")])
B("stone", "మనుషులు లేని నగరంలో, చివరిదాకా నిలిచేది రాయే. స్టీల్ కాదు.", "Manushulu leni nagaramlo, chivaridaakaa nilichedi raaye. Steel kaadu.", 4, [P(HAMPI3 + "#20")])

# ================================================================ 5 the dam on the Krishna
b.look(search="File:" + KRISHNA2, **DAM)
B("sagar", "కృష్ణా నది మీద నాగార్జున సాగర్ డ్యామ్. మనుషులు లేని రోజు, దీనికి ఏమవుతుంది?", "Krishnaa nadi meeda Naagaarjuna Saagar dam. Manushulu leni roju, deeniki emavuthundi?", 5, [
    S("a long grey stone dam with a row of steel spillway gates holding back a huge calm lake among dry hills", "the giant wall on the Krishna", "wet stone, closed steel gates, a road on top of the dam", "wide establishing shot, 24 mm lens",
      hero=True, label="NAGARJUNA SAGAR",
      **clip("a long stone dam holds back a calm lake under heavy clouds.", "low grey clouds drift slowly over the dam and the hills.", "the clouds keep drifting, the dam stays still, the light stays steady to the end.",
             "locked wide camera, very slow push in", "only the clouds and small ripples move", "wind, water lapping"))])
B("drink", "హైదరాబాద్ తాగే నీళ్ళలో ఎక్కువ భాగం కూడా ఈ సాగర్ నుంచే వస్తాయి.", "Hyderabad thaage neellalo ekkuva bhaagam kooda ee Saagar nunche vasthaayi.", 5, [
    S("a big steel water pipeline running across dry fields toward a city on the horizon", "the city's water line", "riveted steel, dry grass, a pump house far away", "wide shot, 28 mm lens",
      setting="dry fields of Telangana between a big reservoir and Hyderabad", weather="hot dry day", light="bright flat daylight", grade="natural warm colours, realistic photograph")])
B("flood", "వానాకాలం వచ్చింది. పైనుంచి వరద నీళ్ళు డ్యామ్ వైపు దూసుకొస్తున్నాయి.", "Vaanaakaalam vachchindi. Painunchi varada neellu dam vaipu doosukosthunnaayi.", 5, [
    S("a wide muddy brown river in full monsoon flood rushing between rocky hills", "the flood comes down", "brown water, foam, uprooted branches", "wide shot, 28 mm lens",
      **clip("a wide brown river flows fast between rocky hills.", "the brown water rolls and foams over hidden rocks.", "the water keeps rushing, the hills stay still, the light stays steady to the end.",
             "locked wide camera, slow pan right", "only the water moves fast", "roar of flood water")), P(KRISHNA2, cue="డ్యామ్")])
B("gates", "గేట్లు ఎవరు ఎత్తుతారు? కంట్రోల్ రూమ్‌లో ఒక్కరూ లేరు.", "Gaetlu evaru etthuthaaru? Control room lo okkaroo leru.", 5, [
    S("a row of closed steel spillway gates on a stone dam with water rising high behind them", "nobody to open them", "rust spots on steel, wet stone, rising water", "low angle medium shot, 35 mm lens")])
B("unknown", "ఆ రోజు ఏం జరుగుతుందో, పక్కాగా చెప్పడం కష్టం. ప్రతి డ్యామ్ డిజైన్, ప్రతి వరద వేరు.", "Aa roju em jaruguthundo, pakkaagaa cheppadam kashtam. Prathi dam design, prathi varada veru.", 5, [
    S("brown flood water pouring over the top of closed steel gates on a long stone dam under dark clouds", "nobody knows exactly", "white spray, wet stone, dark sky", "low angle wide shot, 24 mm lens")])
B("silt", "కానీ ఒక విషయం మాత్రం ఖాయం. నది నీళ్ళతో పాటు మట్టిని కూడా మోసుకొస్తుంది.", "Kaani oka vishayam maathram khaayam. Nadi neellatho paatu mattini kooda mosukosthundi.", 5, [
    S("muddy river water carrying fine brown silt into the calm edge of a reservoir, seen from above", "the river brings the soil", "swirls of brown silt meeting green water", "high three-quarter angle, 28 mm lens",
      weather="calm after rain")])
B("settle", "ఆ మట్టి డ్యామ్ వెనక అడుగున కూర్చుంటుంది. నీళ్ళు పట్టే చోటు తగ్గిపోతుంది.", "Aa matti dam venaka aduguna koorchuntundi. Neellu patte chotu thaggipothundi.", 5,
  scene=doc("Desilting of Rivers and Water Bodies", PIB, "PIB, MINISTRY OF JAL SHAKTI, 2023",
            ["However, the accumulation of silt in reservoirs / water bodies leads to reduction of their water storage capacity."], "leads to reduction of their water storage capacity"),
  search="File:" + KRISHNA2)
B("quarter", "రెండు వేల పద్దెనిమిది నాటి ఒక పేపర్ రిపోర్ట్ చూడండి. సాగర్ అప్పటికే నాలుగో వంతు చోటు మట్టికి కోల్పోయింది. అంటే ఎంత?", "Rendu vela paddhenimidi naati oka paper report choodandi. Saagar appatike naalugo vanthu chotu mattiki kolpoyindi. Ante entha?", 5,
  scene=doc("Nagarjunasagar dam loses 25 per cent storage", DC, "DECCAN CHRONICLE, 18 JUNE 2018",
            ["Hyderabad: The Nagarjunasagar dam has lost as much as 25 per cent of its storage capacity due to the accumulation of silt over the years."],
            "lost as much as 25 per cent of its storage capacity", style="news", outlet="Deccan Chronicle", date="18 Jun 2018"),
  search="File:" + KRISHNA2, reveal=True)
B("pots", "అంటే, నాలుగు బిందెలు పట్టే చోట, మూడే పడుతున్నాయి.", "Ante, naalugu bindelu patte chota, moode paduthunnaayi.", 5, [
    S("four brass water pots in a row on a stone floor, three full of water and one filled with brown mud", "one pot in four is mud", "shining brass, water reflections, wet mud", "medium close shot, 50 mm lens",
      setting="a village courtyard in Telangana", weather="dry warm air", light="soft morning sunlight", grade="warm natural colours, realistic photograph")])
B("owners", "ఆ మట్టిని తీసే బాధ్యత డ్యామ్ యజమానులదే అని, కేంద్ర ప్రభుత్వమే చెబుతోంది.", "Aa mattini theese baadhyatha dam yajamaanuladhe ani, kendra prabhuthvame chebuthondi.", 5, [P(KRISHNA2 + "#20")])
B("fill", "మనుషులు లేకపోతే, ఆ పని ఎవరూ చేయరు. ప్రతి వరదకీ, సరస్సు ఇంకొంచెం నిండుతుంది... మట్టితో.", "Manushulu lekapothe, aa pani evaroo cheyaru. Prathi varadakee, sarassu inkonchem ninduthundi... Mattitho.", 5, [
    S("a shallow muddy lake edge with new green reeds growing on wide mud banks in front of a distant stone dam", "the lake fills with soil", "cracked mud, young reeds, a water bird", "wide shot, 35 mm lens",
      weather="calm hazy day", light="soft hazy daylight")])
B("marsh", "మనం ఊహిస్తే, కొన్ని శతాబ్దాలకి ఆ సరస్సు చోట, ఒక చిత్తడి నేల కనిపించొచ్చు.", "Manam oohisthe, konni shathaabdaalaki aa sarassu chota, oka chiththadi nela kanipinchochu.", 5, [
    S("a wide green marsh with reeds and small pools in a valley, an old grey dam wall half hidden by trees at the far end", "a lake that became land", "reeds, small pools, birds, trees on the old wall", "wide establishing shot, 24 mm lens",
      weather="soft morning mist", light="soft early light")])
B("takes", "మనిషి కట్టిన అతి పెద్ద వాటిని కూడా, నది నెమ్మదిగా వెనక్కి తీసుకుంటుంది.", "Manishi kattina athi pedda vaatini kooda, nadi nemmadigaa venakki theesukuntundi.", 5, [P(KRISHNA2 + "#40")])
B("co2", "కానీ మనం వదిలిన ఒకటి మాత్రం, అంత తేలిగ్గా పోదు. గాల్లో కలిపిన కార్బన్ డయాక్సైడ్.", "Kaani manam vadilina okati maathram, antha theliggaa podu. Gaallo kalipina carbon dioxide.", 5, [
    S("a cold empty power station with tall chimneys and no smoke against a pale sky", "the chimneys are cold", "rust on pipes, birds on the chimney top, dry grass", "wide shot, 28 mm lens",
      setting="an old coal power station on flat land in India", weather="still hazy air", light="pale flat daylight", grade="muted grey and brown, realistic photograph")])
B("thousand", "నాసా లెక్క ప్రకారం, అది మూడు వందల నుంచి వెయ్యి ఏళ్ళ వరకు గాల్లోనే తిరుగుతుంది.", "NASA lekka prakaaram, adi moodu vandala nunchi veyyi ella varaku gaallone thiruguthundi.", 5,
  scene=doc("The Atmosphere: Getting a Handle on Carbon Dioxide", NASA_CO2, "NASA",
            ["Once it’s added to the atmosphere, it hangs around, for a long time: between 300 to 1,000 years."], "between 300 to 1,000 years"), search="File:" + DOT)
B("tens", "అంటే, మన తర్వాత పది తరాలు గడిచినా, మనం వదిలిన పొగ గాల్లోనే తిరుగుతూ ఉంటుంది.", "Ante, mana tharvaatha padi tharaalu gadichinaa, manam vadilina poga gaallone thiruguthoo untundi.", 5, [
    S("a calm wide blue sky over a green forest that has grown over an old city, seen from a hill", "the air still remembers us", "tree tops, a faint haze, old towers covered in green far away", "wide establishing shot, 24 mm lens", **GREEN)])

# ================================================================ 6 what lasts longest
b.look(search="File:" + REC_ON, **DELHI)
B("onek", "వెయ్యి ఏళ్ళు గడిచాయి. హైదరాబాద్ టవర్లు లేవు. రోడ్లు అడవిలో దాక్కున్నాయి.", "Veyyi ellu gadichaayi. Hyderabad towerlu levu. Roadlu adavilo daakkunnaayi.", 6, [
    S("a thick green forest on a hill beside a big lake, a few broken concrete stumps covered in vines among the trees", "a thousand years later", "vines, moss, a heron on the lake shore", "wide establishing shot, 24 mm lens",
      **GREEN, hero=True, **clip("a green forest stands on a hill beside a big calm lake.", "a light wind moves the tree tops and the vines.", "the leaves keep moving, the forest stays, the light stays steady to the end.",
                                  "locked wide camera, very slow push in", "only leaves and water ripple", "birdsong, wind in leaves"))])
B("question", "మరి మనిషి చేసిన వాటిలో, చివరిదాకా మిగిలేది ఏంటి? మొదట్లో అడిగిన ప్రశ్న ఇదే.", "Mari manishi chesina vaatilo, chivaridaakaa migiledi enti? Modatlo adigina prashna ide.", 6, [P(HAMPI4 + "#15")])
B("pillar", "భూమి మీద ఒక జవాబు, ఢిల్లీలో నిలబడి ఉంది. ఒక ఇనుప స్తంభం.", "Bhoomi meeda oka javaabu, Dhillilo nilabadi undi. Oka inupa sthambham.", 6, [
    S("one tall dark smooth iron pillar standing alone in an old stone courtyard, a plain bell-shaped top, carved stone arches behind", "the iron that does not rust", "smooth dark metal, old stone floor, soft shadows", "low angle wide shot, 24 mm lens", label="IRON PILLAR")])
B("rustnot", "ఇనుముకి తుప్పు పడుతుందని ఇప్పుడే చూశాం కదా. కానీ ఈ స్తంభం వేరు.", "Inumuki thuppu paduthundani ippude choosaam kadaa. Kaani ee sthambham veru.", 6, [
    S("a close view of the smooth dark grey iron surface of an ancient pillar with a faint old inscription band, no rust flakes", "smooth after centuries", "dark smooth metal, tiny pits, warm light", "tight close-up, 85 mm lens"), P(REBAR + "#60", cue="తుప్పు")])
B("age", "మామూలు విషయం కాదు. దాదాపు పదహారు వందల ఏళ్ళ పాతది, బరువు దాదాపు ఆరు టన్నులు.", "Maamoolu vishayam kaadu. Daadaapu padahaaru vandala ella paathadi, baruvu daadaapu aaru tannulu.", 6,
  scene=doc("The Decorative Bell Capital of the Delhi Iron Pillar", JOM, "R. BALASUBRAMANIAM, IIT KANPUR",
            ["The design and construction of the decorative bell capital of the 1,600 year old Delhi iron pillar attests to the high degree of skill of the ancient Indian blacksmiths in working iron."],
            "the 1,600 year old Delhi iron pillar"), search="File:" + HAMPI4, reveal=True)
B("bala", "ఐ ఐ టీ కాన్పూర్ ప్రొఫెసర్ ఆర్ బాలసుబ్రమణియం, దీని మీద ఏళ్ళ తరబడి రీసెర్చ్ చేశారు.", "I I T Kanpur professor R Balasubramaniam, deeni meeda ella tharabadi research chesaaru.", 6, [
    S("an old brown leather-bound book and a magnifying glass on a wooden desk beside a small piece of dark iron", "a lifetime of study", "worn pages, pencil notes, warm lamp light", "medium close shot, 50 mm lens",
      setting="a quiet university study room in India", weather="still air indoors", light="warm desk lamp light", grade="warm brown and cream, realistic photograph")])
B("film", "ఆయన ప్రకారం, ఆ ఇనుము మీద ఒక పలుచని పొర ఏర్పడి, దాన్ని కాపాడుతోంది.", "Aayana prakaaram, aa inumu meeda oka paluchani pora erpadi, daanni kaapaaduthondi.", 6, [
    S("an extreme close view of a thin smooth dark layer on old iron catching a little light", "a skin that protects", "fine texture, soft reflections", "tight close-up, 100 mm macro lens")])
B("dry", "ఢిల్లీ పొడి వాతావరణం కూడా కారణం అని ఇంకొందరి వాదన. మరి ఇది ఎన్నాళ్ళు నిలుస్తుంది?", "Dhilli podi vaathaavaranam kooda kaaranam ani inkondari vaadana. Mari idi ennaallu nilusthundi?", 6, [
    S("dry winter haze over an old stone courtyard with a tall iron pillar in the middle and bare trees", "dry air helps too", "dry leaves on stone, pale sky", "wide shot, 28 mm lens")])
B("longer", "మనుషులు లేకపోయినా, ఈ స్తంభం ఇంకా చాలా కాలం నిలబడొచ్చు. కానీ ఇదీ చివరిది కాదు.", "Manushulu lekapoyinaa, ee sthambham inkaa chaalaa kaalam nilabadochu. Kaani idee chivaridi kaadu.", 6, [P(HAMPI2 + "#20")])
B("notearth", "చివరిది భూమి మీదే లేదు... అది ఇప్పుడు ఎక్కడుందో తెలుసుకుంటే షాక్ అవుతారు.", "Chivaridi bhoomi meede ledu... Adi ippudu ekkadundo thelusukunte shock avuthaaru.", 6, [P(DOT)], reveal=True)
B("voyager", "రెండు చిన్న స్పేస్‌క్రాఫ్ట్‌లు భూమిని వదిలి వెళ్ళిపోయాయి. నైన్టీన్ సెవెంటీ సెవెన్‌లో నాసా పంపిన వాయేజర్లు.", "Rendu chinna spacecraft lu bhoomini vadili vellipoyaayi. Nineteen seventy seven lo NASA pampina Voyagerlu.", 6, [P(VOY_ART)])
B("beyond", "ఈరోజు అవి సూర్యుడి బుడగ దాటి, నక్షత్రాల మధ్య ఖాళీలోకి వెళ్ళిపోయాయి.", "Eeroju avi sooryudi budaga daati, nakshathraala madhya khaaleeloki vellipoyaayi.", 6, [
    S("a small spacecraft with a big white dish antenna drifting alone in black space among faint stars", "far beyond every planet", "thin antenna booms, a dish catching faint light", "wide shot, 35 mm lens", **SPACE,
      **clip("a small spacecraft with a white dish drifts in black space.", "the faint stars behind it stay still while it turns very slowly.", "it keeps turning slowly, the stars stay still, the light stays steady to the end.",
             "locked camera, very slow push in", "only a very slow turn", "silence, a faint low hum"))])
B("record", "రెండిట్లోనూ ఒక బంగారు రికార్డ్ ఉంది. భూమి శబ్దాలు, సంగీతం, యాభై ఐదు భాషల్లో పలకరింపులు.", "Renditlonoo oka bangaaru record undi. Bhoomi shabdaalu, sangeetham, yaabhai aidu bhaashallo palakarimpulu.", 6, [P(REC_GOLD), P(REC_HOLD, cue="యాభై")])
B("voice", "వాటిలో ఒక గొంతు... తెలుగులో మాట్లాడుతుంది.", "Vaatilo oka gonthu... Telugulo maatlaaduthundi.", 6, [P(REC_ON + "#10")], reveal=True)
B("greet", "నాసా పేజీలో దాని అర్థం ఇది. తెలుగు మాట్లాడే ప్రజల నుంచి, శుభాకాంక్షలు.", "NASA page lo daani artham idi. Telugu maatlaade prajala nunchi, shubhaakaankshalu.", 6,
  scene=doc("Golden Record Greetings", GREET, "NASA: THE GOLDEN RECORD", ["Telugu: “Greetings. Best wishes from Telugu-speaking people.”"], "Best wishes from Telugu-speaking people."),
  search="File:" + REC_ON)
B("carter", "ఆ రికార్డ్ గురించి అప్పటి అమెరికా ప్రెసిడెంట్ జిమ్మీ కార్టర్ ఒక మాట రాశారు.", "Aa record gurinchi appati America president Jimmy Carter oka maata raasaaru.", 6, [
    S("an old typewritten letter on a wooden desk beside a fountain pen, the words too small to read", "a message to the future", "cream paper, a pen, soft lamp light", "tight close-up, 85 mm lens",
      setting="a quiet office in the late 1970s", weather="still air indoors", light="warm lamp light", grade="faded 1970s colour film, cream and brown")])
B("billion", "అది వంద కోట్ల ఏళ్ళ వరకు నిలిచే అవకాశం ఉంది, అని.", "Adi vanda kotla ella varaku niliche avakaasham undi, ani.", 6,
  scene=doc("Voyager Spacecraft Statement by the President", CARTER, "THE AMERICAN PRESIDENCY PROJECT, 1977",
            ["It is likely to survive a billion years into our future, when our civilization is profoundly altered and the surface of the Earth may be vastly changed."],
            "It is likely to survive a billion years into our future"), search="File:" + REC_GOLD, reveal=True)
B("after", "అంటే, హైదరాబాద్ అడవి అయిపోయి, సాగర్ మట్టితో నిండి, ఢిల్లీ స్తంభం కూడా పోయిన తర్వాత కూడా...", "Ante, Hyderabad adavi aipoyi, Saagar mattitho nindi, Dhilli sthambham kooda poyina tharvaatha kooda...", 6, [P(PR_AIR + "#70")])
B("travel", "చీకటి అంతరిక్షంలో, ఒక చిన్న రికార్డ్ మీద, మన తెలుగు పలకరింపు ప్రయాణిస్తూనే ఉంటుంది. ఆ గొంతు ఎవరిది?", "Cheekati antharikshamlo, oka chinna record meeda, mana Telugu palakarimpu prayaanisthoone untundi. Aa gonthu evaridi?", 6, [
    S("a small golden disc fixed to the side of a small spacecraft drifting far away in black space", "a Telugu hello among the stars", "gold surface catching faint starlight, thin antenna booms", "tight close-up, 85 mm lens", **SPACE)])
B("forget", "మనుషులు మాయమైతే, భూమి మనల్ని త్వరగా మర్చిపోతుంది. గాలి, అడవి, జంతువులు... అన్నీ తిరిగొస్తాయి.", "Manushulu maayamaithe, bhoomi manalni thvaragaa marchipothundi. Gaali, adavi, janthuvulu... Annee thirigosthaayi.", 6, [P(HORSE1 + "#20")])
B("small", "చెర్నోబిల్ నేర్పిన పాఠం అదే. మనం కొంచెం తప్పుకుంటే చాలు, ప్రకృతి త్వరగా లేచి నిలబడుతుంది.", "Chernobyl nerpina paatham ade. Manam konchem thappukunte chaalu, prakruthi thvaragaa lechi nilabaduthundi.", 6, [P(PR_RIVER + "#20")])
B("open", "కానీ ఒక్క ప్రశ్నకి మాత్రం జవాబు లేదు. ఆ రికార్డ్‌ని ఎవరైనా, ఎప్పుడైనా వింటారా?", "Kaani okka prashnaki maathram javaabu ledu. Aa record ni evarainaa, eppudainaa vintaaraa?", 6, [
    S("the tiny dot of a spacecraft far away against a field of countless stars", "will anyone ever hear it?", "faint stars, deep black", "wide establishing shot, 24 mm lens", **SPACE)])
B("think", "మీరైతే, మన తర్వాత ఏ గుర్తు మిగలాలని కోరుకుంటారు? ఒక పలకరింపా, ఒక మట్టి కుప్పా?", "Meeraithe, mana tharvaatha e gurthu migalaalani korukuntaaru? Oka palakarimpaa, oka matti kuppaa?", 6, [P(HYD_ROAD + "#20")])
B("sub", "ఇలాంటి నిజాలను సైన్స్ లెక్కలతో తెలుసుకోవాలనుకునేవాళ్ళు, మన ఛానెల్‌కి సబ్‌స్క్రైబ్ చేసుకోండి.", "Ilaanti nijaalanu science lekkalatho thelusukovaalanukunevaallu, mana channel ki subscribe chesukondi.", 6, [
    S(DOG + " sitting on a quiet lake embankment at sunset, looking out at the water", "Moti's last evening", "calm water, warm sky, the dog small in the frame", "wide shot, 35 mm lens", **CITY)])

# ---- more story beats (length), each placed where the story goes on
I = b.insert
I("moti", "biscuit", "మోతీకి ఇవేమీ తెలియవు. దానికి తెలిసింది ఒక్కటే. ఈ ఉదయం ఎవరూ ఒక్క బిస్కెట్ కూడా వేయలేదు.", "Moti ki ivemee theliyavu. Daaniki thelisindi okkate. Ee udayam evaroo okka biscuit kooda veyaledu.", [
    S("a torn empty biscuit packet lying on a stone step beside a closed tea stall at dawn", "nobody fed Moti today", "a crumpled wrapper, dew on the stone, a shut steel shutter", "tight close-up, 85 mm lens", **CITY)])
I("fans", "pumps", "నీళ్ళ పంపులు కూడా కరెంట్ మీదే నడుస్తాయి. అవి ఆగితే, మేడ మీద ట్యాంకులు నిండవు.", "Neella pampulu kooda current meede nadusthaayi. Avi aagithe, meda meeda tankulu nindavu.", None,
  check("WHAT RUNS ON POWER", ("STREET LIGHTS", True, 0.5), ("WATER PUMPS", True, 1.5), ("ROOFTOP TANKS", False, 3.2)), search="File:" + HYD_ROAD)
I("stars", "fridge", "ఫ్రిజ్‌లో పాలు, కూరగాయలు... రెండు మూడు రోజుల్లో పాడవ్వడం మొదలవుతుంది. ఇళ్ళ నుంచి వాసన మొదలు.", "Fridge lo paalu, kooragaayalu... Rendu moodu rojullo paadavvadam modalavuthundi. Illa nunchi vaasana modalu.", [
    S("an open dark fridge in an empty Indian kitchen with a milk packet and wilted vegetables inside", "the food starts to spoil", "a dark bulb, steel vessels on the counter, a calendar", "medium shot, 35 mm lens",
      setting="a small kitchen in a Hyderabad flat", weather="warm still air", light="dim daylight from a small window", grade="natural muted colours, realistic photograph")])
I("count", "hunt", "మన ఊహలో, కొన్ని కుక్కలు ఊరి బయటి పొలాల వైపు వెళ్తాయి. ఎలుకలు, పిట్టల్ని పట్టుకోవడం నేర్చుకుంటాయి.", "Mana oohalo, konni kukkalu oori bayati polaala vaipu velthaayi. Elukalu, pittalni pattukovadam nerchukuntaayi.", [
    S(DOG + " trotting along a dusty path beside green paddy fields at the edge of a city", "Moti goes to the fields", "tall grass, a dry canal, far towers", "wide shot, 28 mm lens",
      setting="paddy fields at the edge of Hyderabad", weather="humid morning", light="soft morning sun", grade="natural greens, realistic photograph")])
I("hours", "never", "చాలామంది మళ్ళీ తిరిగి రానే లేదు. ఊరు అలాగే ఉండిపోయింది.", "Chaalaamandi mallee thirigi raane ledu. Ooru alaage undipoyindi.", [P(PR_ROOF + "#20")])
I("lesson", "city", "మరి మనం కట్టిన సిటీల సంగతేంటి? అడవి వాటినీ ఇలాగే మింగేస్తుందా?", "Mari manam kattina citeela sangathenti? Adavi vaatinee ilaage mingesthundaa?", [P(HYD_RAJA + "#35")], search="File:" + HYD_ROAD)
I("grass", "roots", "ప్రతి వర్షాకాలం, ఆ వేర్లు పగుళ్ళలోకి దిగుతాయి. పగుళ్ళు ఏటా కొంచెం కొంచెం పెద్దవవుతాయి.", "Prathi varshaakaalam, aa verlu pagullaloki digutaayi. Pagullu etaa konchem konchem peddavavuthaayi.", [
    S("the roots of a young peepal tree splitting a cracked concrete footpath beside a wall", "roots open the cracks", "broken concrete, wet soil, a fallen leaf", "tight close-up, 85 mm lens")])
I("gates", "rise", "వర్షం ఎక్కువైతే, నీళ్ళు గేట్ల దాకా లేస్తాయి. తక్కువైతే, ఎండకి సరస్సు తగ్గిపోతుంది.", "Varsham ekkuvaithe, neellu gaetla daakaa lesthaayi. Thakkuvaithe, endaki sarassu thaggipothundi.", [
    S("a wide reservoir with a long pale band of dry rock showing above the water line below dry hills", "the lake rises and falls", "a dry rock band, calm water, a far stone wall", "wide shot, 28 mm lens", weather="hot dry day", light="bright flat daylight")])
I("travel", "nobodyname", "ఆ తెలుగు గొంతు ఎవరిదో, నాసా పేజీ పేరు చెప్పదు. ఒక పలకరింపు, అంతే.", "Aa Telugu gonthu evarido, NASA page peru cheppadu. Oka palakarimpu, anthe.", [P(REC_HOLD + "#15")])
I("thousand", "slow", "చెట్లు, సముద్రం దాన్ని కొంచెం కొంచెం పీల్చుకుంటాయి. కానీ ఆ పని చాలా నెమ్మదిగా జరుగుతుంది.", "Chetlu, samudram daanni konchem konchem peelchukuntaayi. Kaani aa pani chaalaa nemmadigaa jaruguthundi.", [
    S("a calm wide sea under a pale sky with a green forested coast in the distance", "the sea and the trees drink slowly", "small waves, a line of trees, soft haze", "wide establishing shot, 24 mm lens",
      setting="a quiet coast of the Bay of Bengal with forest", weather="calm air", light="soft hazy daylight", grade="natural blues and greens, realistic photograph")])

K = b.keys
claims = [
    C("A 2015 Current Biology study found that the Chernobyl site, left by people, looks more like a nature preserve full of elk, deer, wild boar and wolves.", "proof", "fact", [SD, UGA],
      "the Chernobyl site looks less like a disaster zone and more like a nature preserve, teeming with elk, roe deer, red deer, wild boar, and wolves"),
    C("In July 2012 the Indian grid collapsed on two days; more than 600 million people (620 million by one count) lost power.", "blackout sixty paper engineers", "fact", [BRU, PBS], "The power outage affected 620 million people in India."),
    C("Three regional grids collapsed and more than half the country was blacked out; the press called it the world's worst blackout.", "blackout sixty worst", "fact", [PBS, BRU],
      "A massive power failure hit India for the second day running as three regional power grids collapsed, blacking out more than half the country in a crisis affecting more than 600 million people."),
    C("After about a week of lockdown in 2020, NASA satellites saw aerosol levels over northern India at a 20-year low for the time of year.", "twenty nasa week", "fact", [NASA_AIR, DTE],
      "After just a week of reduced human activities, NASA satellite sensors observed aerosol levels at a 20-year low for this time of year in northern India."),
    C("Heavy rain in late March 2020 also helped clear the air; NASA's Pawan Gupta said aerosol levels did not go up again after the rain.", "rain gupta", "fact", [NASA_AIR, DTE],
      "“After the rainfall, I was really impressed that aerosol levels didn’t go up and return to normal,” Gupta added."),
    C("The Chernobyl accident (explosion and fire) happened in April 1986.", "blast", "fact", [NGD, HIS, NBC], "The dogs were assumed to be descendants of those abandoned after the devastating April 26, 1986, explosions and fire at the plant"),
    C("The evacuation of Pripyat began at 13:30 on 27 April 1986 with a column of about 1,100 buses; it took only a few hours.", "buses hours", "fact", [WIL, HIS], "The evacuation of 47,000 inhabitants of Pripyat in over a thousand buses only took a few hours."),
    C("Many residents had to leave their pets behind.", "pets never", "fact", [NGD, NBC], "People were forced to leave their beloved pets behind and many never returned to the 1,000-square-mile Chernobyl Exclusion Zone."),
    C("Free-roaming dogs still live in the zone; a genetic study found they descend from the dogs there at the time of the accident (mostly the pets left behind).", "still heirs", "fact", [NGD, NBC],
      "The study revealed that the dogs are descendants of those present at the time of the accident."),
    C("Researchers counted animals with helicopter surveys and motion-activated cameras on trees.", "census", "fact", [UGA, SD], "Helicopter survey data also reveal rising trends in the abundance of elk, roe deer, and wild boar from 1 to 10 years after the accident."),
    C("Elk, roe deer, red deer and wild boar in the exclusion zone are about as abundant as in four uncontaminated nature reserves.", "deer lesson", "fact", [SD, UGA],
      "The relative abundance of elk, roe deer, red deer, and wild boar within the exclusion zone are now similar to those in four uncontaminated nature reserves in the region, the researchers report."),
    C("The wolf numbers in and around Chernobyl are more than seven times those in the nearby reserves.", "wolves how", "fact", [UGA, SD],
      "The number of wolves living in and around the Chernobyl site is more than seven times greater than can be found in those nature reserves."),
    C("Jim Smith (University of Portsmouth): radiation is not good for wildlife, but hunting, farming and forestry are a lot worse.", "smith worse story", "fact", [UGA, SD],
      "“This doesn’t mean radiation is good for wildlife, just that the effects of human habitation, including hunting, farming and forestry, are a lot worse,” said Jim Smith"),
    C("Endangered Przewalski's horses were introduced into the area around Chernobyl in 1998.", "horses", "fact", [NG16, UGA],
      "The Przewalski's horse nearly went extinct, but in an effort to save the species it was introduced into the area around Chernobyl in 1998 and to other reserves worldwide."),
    C("Scientists are divided on how well the animals are really doing in the zone.", "doubt", "disputed", [NG16, UGA],
      "So far, scientists are divided on how well the animals are really doing in the exclusion zone"),
    C("Rust of the steel in reinforced concrete builds expansive pressure that cracks the concrete; corrosion leads to spalling, loss of strength and finally collapse.", "water push imperial", "fact", [IMP, UNSW],
      "Corrosion causes cracking and spalling of the concrete cover, loss of load bearing capacity and ultimately structural collapse."),
    C("Plain concrete can last for centuries, but reinforced concrete can rust and deteriorate in decades.", "decades before", "fact", [UNSW, IMP],
      "But unlike plain concrete, which can last for centuries, reinforced concrete can succumb to rust, deteriorating in decades, writes Guy Keulemans."),
    C("Hampi was the last capital of the Vijayanagara empire; after its conquest in 1565 the city was plundered for months (six, says UNESCO) and abandoned; more than 1,000 standing or partly ruined structures remain.",
      "capital fifteen stood", "fact", [NGH, HAMPI, PENN],
      "Conquered by a group of sultanates known as the Deccan Confederation in 1565, the city was plundered for months before being abandoned."),
    C("Rivers carry silt; silt settling in reservoirs reduces their storage capacity; de-silting is mainly the job of the dam owners.", "silt settle owners fill", "fact", [PIB, DC],
      "However, the accumulation of silt in reservoirs / water bodies leads to reduction of their water storage capacity."),
    C("A 2018 Deccan Chronicle report, citing a Central Water Commission remote-sensing study, said Nagarjunasagar had lost as much as 25 per cent of its storage to silt; the dam also supplies drinking water to Hyderabad.",
      "quarter pots drink", "fact", [DC, PIB], "The Nagarjunasagar dam has lost as much as 25 per cent of its storage capacity due to the accumulation of silt over the years."),
    C("Carbon dioxide added to the atmosphere stays for a long time: 300 to 1,000 years (NASA); plants and the ocean absorb it only slowly.", "thousand slow tens", "fact", [NASA_CO2, USGS], "Once it’s added to the atmosphere, it hangs around, for a long time: between 300 to 1,000 years."),
    C("The Delhi iron pillar is about 1,600 years old, about 6 tons in weight, rising about 17 feet above the platform, and is famous for its corrosion resistance.", "pillar age rustnot", "fact", [JOM, QUTB, BOOK],
      "The design and construction of the decorative bell capital of the 1,600 year old Delhi iron pillar attests to the high degree of skill of the ancient Indian blacksmiths in working iron."),
    C("R. Balasubramaniam (IIT Kanpur) explained the pillar's corrosion resistance by a protective passive film; others credit Delhi's mild, dry climate.", "bala film dry", "disputed", [BOOK, JOM, QUTB],
      "the process of formation of the protective passive film (which is responsible for the superior corrosion resistance of the pillar) is explained"),
    C("NASA launched the two Voyager spacecraft in 1977; both are now in interstellar space.", "voyager beyond", "fact", [VF, SPC, JPL],
      "Launched in 1977 to fly by Jupiter and Saturn, Voyager 1 crossed into interstellar space in August 2012 and continues to collect data."),
    C("Each Voyager carries a golden record with sounds, music and greetings in 55 languages.", "record", "fact", [GREET, USC], "In addition to pictures and music and sounds from earth, greetings in 55 languages were included."),
    C("One greeting is in Telugu; NASA gives its meaning as 'Greetings. Best wishes from Telugu-speaking people.' The page names no speaker.", "voice greet travel nobodyname", "fact", [GREET, USC], "Best wishes from Telugu-speaking people."),
    C("President Jimmy Carter's message on the record says it is likely to survive a billion years.", "carter billion", "fact", [CARTER, USC], "It is likely to survive a billion years into our future"),
]
b.write("humans-vanish", {
    "topic": "What if all humans vanished tomorrow: Hyderabad hour by hour and year by year, the Nagarjuna Sagar dam, and what lasts longest (Chernobyl, 2012 blackout, Voyager record)",
    "category": "whatif", "focus": "mystery", "pick_of": "2026-12-29:humans-vanish",
    "angle": "The owner's pick, with his note: one Indian city (Hyderabad, seen through a street dog called Moti) and one Indian dam (Nagarjuna Sagar), first hour by hour, then year by year. Imagined, said early; every consequence comes from a real place where people stopped or left (the 2012 blackout, the 2020 lockdown air, Chernobyl, Hampi after 1565, silt in Sagar). The true surprise: the human thing that lasts longest is the Voyager record, and one of its voices speaks Telugu.",
    "title": "రేపు మనుషులంతా మాయమైపోతే?! | What If Humans Disappeared Telugu",
    "title_b": "మనిషి లేని హైదరాబాద్... వెయ్యి ఏళ్ళ తర్వాత? | Earth Without Humans Telugu",
    "search_te": "మనుషులు మాయమైతే ఏమవుతుంది, మనిషి లేని భూమి",
    "thumbnail_text": "మనుషులంతా|మాయమైతే?",
    "thumbnail_visual": "an empty lakeside city road in Hyderabad at dawn with young trees growing through the cracked asphalt; one clear detail: a lone street dog standing in the middle of the road",
    "thumbnail_badge": "సైన్స్ లెక్కలు",
    "thumbnail_variants": [{"text": "వెయ్యి ఏళ్ళ|తర్వాత ఏం మిగులుతుంది?", "visual": "a green forest covering old concrete towers beside a big lake"},
                           {"text": "చివరిగా మిగిలేది|తెలుగు మాట?", "visual": "a small golden record on a spacecraft in black space"}],
    "thumbnail_design": {
        "subject": "close-up photograph of one light brown Indian street dog with a white chest standing alert and looking at the camera, the whole dog inside the frame with empty space around it, ordinary soft morning daylight, plain dark grey background",
        "subject_style": "photo",
        "scene": "realistic photograph of a wide empty city road beside a calm lake in Hyderabad at dawn, grass and young trees growing through cracked asphalt, tall towers faint in mist far behind, calm pale sky on the right, natural muted colours, deep focus",
        "big": [["NO ", "white"], ["HUMANS", "yellow"]], "label": "మనుషులు మాయమైతే?", "tag": "HYDERABAD  |  WHAT IF", "chips": [["7x", "MORE WOLVES"], ["1,600", "YEAR IRON"]],
        "photos": [{"search": "File:" + PR_AIR, "title_has": "Aerial view of Pripyat", "caption": "REAL: PRIPYAT TODAY"},
                   {"search": "File:" + HORSE1, "title_has": "horse in Chernobyl", "caption": "REAL: CHERNOBYL HORSES"}]},
    "description": [
        "రేపు ఉదయం లేచేసరికి భూమి మీద మనుషులంతా మాయమైపోతే ఏమవుతుంది? ఇది ఒక ఊహ. హైదరాబాద్‌లో ఒక వీధి కుక్క మోతీ కళ్ళతో, మొదటి గంట నుంచి వెయ్యి ఏళ్ళ దాకా. కరెంట్, గాలి, బిల్డింగ్‌లు, నాగార్జున సాగర్ డ్యామ్ ఏమవుతాయి?",
        "జవాబులు ఊహలు కావు: రెండు వేల పన్నెండు బ్లాక్‌అవుట్, లాక్‌డౌన్‌లో నాసా కొలిచిన గాలి, చెర్నోబిల్‌లో తోడేళ్ళు, హంపి రాళ్ళు, సాగర్‌లో మట్టి, ఢిల్లీ ఇనుప స్తంభం, వాయేజర్ రికార్డ్‌లో తెలుగు పలకరింపు.",
        "What if all humans disappeared tomorrow? An imagined clock in Hyderabad, told in Telugu, where every consequence comes from a real case: the July 2012 Indian blackout (over 600 million people), NASA's 2020 lockdown aerosol data, "
        "wildlife and dogs in the Chernobyl exclusion zone since 1986 (University of Georgia census, National Geographic), rust in reinforced concrete (Imperial College London), Hampi abandoned after 1565 (UNESCO), silt in the Nagarjuna Sagar reservoir (PIB; CWC as reported), "
        "carbon dioxide that stays for centuries (NASA), the 1,600-year-old Delhi iron pillar (R. Balasubramaniam, IIT Kanpur) and the Voyager golden record with its Telugu greeting (NASA). "
        "Main sources: UGA Research News; NASA Earth Observatory; UNESCO World Heritage Centre; NASA Voyager Golden Record; The American Presidency Project."],
    "tags": ["what if humans disappeared", "what if humans disappeared telugu", "earth without humans", "world without humans telugu", "what if telugu", "hyderabad", "nagarjuna sagar", "chernobyl telugu",
             "pripyat", "voyager golden record", "delhi iron pillar", "hampi", "science telugu", "telugu documentary", "telugu facts"],
    "chapters": ["ఒక్క ఉదయం", "మొదటి రాత్రి: కరెంట్", "మొదటి వారం: గాలి", "మనుషులు వదిలిన ఊరు", "పదేళ్ళు: కాంక్రీట్ నగరం", "కృష్ణా మీద డ్యామ్", "చివరిదాకా మిగిలేది"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Life after Chernobyl - UGA Research News", UGA), ("Chernobyl wildlife census - ScienceDaily (Current Biology, 2015)", SD), ("Wildlife thirty years after Chernobyl - National Geographic", NG16),
        ("The dogs of Chernobyl - National Geographic", NGD), ("Volkov's report on the evacuation of Pripyat - Wilson Center Digital Archive", WIL), ("Investigation on July 2012 Indian Blackout - Brunel University", BRU),
        ("Airborne Particle Levels Plummet in Northern India - NASA Earth Observatory", NASA_AIR), ("Microstructure of corroded reinforced concrete - Imperial College London", IMP),
        ("The problem with reinforced concrete - UNSW", UNSW), ("Group of Monuments at Hampi - UNESCO", HAMPI), ("Desilting of rivers and water bodies - PIB", PIB),
        ("Nagarjunasagar dam loses 25 per cent storage - Deccan Chronicle", DC), ("The Atmosphere: Getting a Handle on Carbon Dioxide - NASA", NASA_CO2),
        ("The Decorative Bell Capital of the Delhi Iron Pillar - R. Balasubramaniam", JOM), ("Golden Record Greetings - NASA", GREET), ("Voyager Spacecraft Statement by the President - The American Presidency Project", CARTER)]],
    "comment": "మనుషులు మాయమైతే, మన ఊళ్ళో ఏది చివరిదాకా నిలుస్తుందని మీ ఊహ? కామెంట్‌లో రాయండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["chernobyl"], "to": K["heirs"], "title": "వదిలేసిన కుక్కల వారసులు ఇంకా అక్కడే! | Chernobyl Dogs Telugu", "comment": "మోతీ లాంటి మన వీధి కుక్కలు బతకగలవా?"},
        {"from": K["twist"], "to": K["story"], "title": "మనుషులు లేని చోట ఏడు రెట్లు తోడేళ్ళు! | Chernobyl Wolves Telugu", "comment": "జంతువులకి పెద్ద ప్రమాదం మనమేనా? మీ మాట?"},
        {"from": K["sagar"], "to": K["quarter"], "title": "గేట్లు ఎత్తేవాళ్ళు లేకపోతే సాగర్ ఏమవుతుంది? | Nagarjuna Sagar Telugu", "comment": "సాగర్ నీళ్ళు మీ ఊరికి వస్తాయా?"},
        {"from": K["voyager"], "to": K["travel"], "title": "అంతరిక్షంలో ఇంకా ప్రయాణిస్తున్న తెలుగు మాట! | Voyager Telugu Greeting", "comment": "ఆ రికార్డ్‌లో మీరైతే ఏం చెప్పేవాళ్ళు?"}],
    "more_shorts": [
        {"from": K["tilt"], "to": K["engineers"], "title": "అరవై కోట్ల మందికి ఒకేసారి కరెంట్ పోయిన రోజు! | 2012 India Blackout Telugu", "comment": "ఆ రోజు మీకు గుర్తుందా?"},
        {"from": K["lockdown"], "to": K["gupta"], "title": "ఒక్క వారంలో మారిపోయిన గాలి! | Lockdown NASA Telugu", "comment": "లాక్‌డౌన్‌లో మీ ఊరి ఆకాశం ఎలా ఉంది?"},
        {"from": K["towers"], "to": K["decades"], "title": "ఈ టవర్లు గుళ్ళ కంటే ముందే పడిపోతాయా? | Concrete Rust Telugu", "comment": "మీ ఇంటి గోడల్లో ఇలాంటి పగుళ్ళు చూశారా?"},
        {"from": K["pillar"], "to": K["dry"], "title": "పదహారు వందల ఏళ్ళుగా తుప్పు పట్టని ఇనుము! | Delhi Iron Pillar Telugu", "comment": "ఈ స్తంభాన్ని మీరు చూశారా?"}],
})
