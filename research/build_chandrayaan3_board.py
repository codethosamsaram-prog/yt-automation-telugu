"""Builds boards/queue/chandrayaan3.json (owner 2026-12-22: add a SPACE script near the front of the queue).

    python research/build_chandrayaan3_board.py [queue_order]

ANGLE: Chandrayaan-2 went silent 2 km above the Moon; four days before India's second try Russia's Luna 25 crashed.
Vikram landed because ISRO planned for FAILURE. Then the parts few people know: Namakkal's Moon soil, the hop, the dead
lander that still answers NASA's laser, and Chandrayaan-4, which must bring Moon soil home.
Every source below was opened on 2026-12-22. Dropped for lack of proof: ISRO's moonquake, the ejecta-halo tonnage.
Real people (S. Somanath, Shanmuga Subramanian) are only named: no AI likeness, no photo shot of them.
"""
import sys

from board_dsl import Board, check, doc, geomap, split

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 3
b = Board(avoid="astronauts, humans on the Moon, clouds or blue sky on the Moon, flames or smoke trails in vacuum, stars "
                "in daylight, text, logos, flags of other countries, cartoon look, famous faces")
S, P, F, B = b.ai, b.photo, b.film, b.beat

MOON = ("the grey dusty highlands near the Moon's south pole: rounded hills, countless craters and small boulders, a black "
        "airless sky, the sun very low on the horizon")
LANDER = ("the Vikram lunar lander: a boxy four-legged Indian spacecraft wrapped in crinkled gold foil, dark solar panels "
          "on its sides, four engine nozzles underneath")
ROVER = "the small six-wheeled Pragyan lunar rover with one upright solar panel and gold foil sides"
ROOM = "an Indian space mission control room at night: rows of desks, computer monitors, large wall screens with curves"
LAB = "a large Indian spacecraft test hall: white walls, yellow cranes, gold-foil spacecraft, engineers in white coats"
VILLAGE = "a dry rocky village edge in Namakkal district, Tamil Nadu: whitish rock outcrops, palmyra palms, red soil"
CREW = "Indian engineers, men and women in their 30s-50s, shirts, sarees and ID cards, seen from behind, faces not visible"
NOBODY = "no people visible"

VAC = dict(setting=MOON, weather="no air, no weather, perfectly still vacuum", light="hard low sunlight, long razor-sharp black shadows",
           grade="neutral greys with gold highlights, deep blacks, realistic space documentary look", people=NOBODY)
NIGHT = dict(setting=ROOM, weather="still air indoors", light="blue monitor glow with small warm desk lamps",
             grade="teal shadows, warm highlights, tense documentary look", people=CREW)
HALL = dict(setting=LAB, weather="still air indoors", light="bright white hall lights, soft reflections on gold foil",
            grade="clean neutral whites with gold accents, documentary look", people=CREW)
FIELD = dict(setting=VILLAGE, weather="hot clear day, light dust", light="strong morning sunlight, crisp shadows",
             grade="warm earth tones, natural contrast", people="Tamil village quarry workers in shirts and lungis, seen from behind")

ISRO = "https://www.isro.gov.in/Chandrayaan3_Details.html"
ISROLOG = "https://www.isro.gov.in/Chandrayaan3.html"
LIBS = "https://www.isro.gov.in/LIBSResults.html"
PM = "https://www.isro.gov.in/Ch3_Propulsion_Module_moved_from_Lunar_orbit_to_Earth_orbit.html"
LRA = "https://www.isro.gov.in/Chandrayaan-3_lander_Instrument.html"
APXS = "https://www.isro.gov.in/media_isro/pdf/APXS_CH3.pdf"
NATURE = "https://www.nature.com/articles/s41586-024-07870-7"
CHASTE = "https://www.nature.com/articles/s43247-025-02114-6"
LUNA = "https://www.nasa.gov/missions/lro/nasas-lro-observes-crater-likely-from-luna-25-impact/"
LUNA2 = "https://www.lroc.asu.edu/images/1311"
VIKRAM2 = "https://www.lroc.asu.edu/images/1131"
PLANET = "https://www.planetary.org/articles/vikram-apparently-crash-lands"
SCIAM = "https://www.scientificamerican.com/article/chandrayaan-3-makes-historic-touchdown-on-the-moon/"
NYU = ("https://engineering.nyu.edu/news/when-all-windows-align-former-isro-chairman-shares-how-india-engineered-its-"
       "successful-moon")
DH = ("https://www.deccanherald.com/science/with-more-fuel-fail-safe-measures-for-smooth-touchdown-chandrayaan-3-to-leap-"
      "towards-moon-on-july-14-1235691.html")
LASER = "https://science.nasa.gov/missions/lro/laser-instrument-on-nasas-lro-successfully-pings-indian-moon-lander/"
AIR = ("https://www.newsonair.gov.in/vikram-lander-of-chandrayan-3-put-into-sleep-mode-hopes-for-its-awakening-on-22nd-"
       "september-isro")
SCROLL = "https://scroll.in/latest/1055384/chandrayaan-3-lander-makes-another-soft-landing-on-lunar-surface"
BBC = "https://www.bbc.com/news/world-asia-india-66594520"
COST = "https://pib.gov.in/PressReleasePage.aspx?PRID=1952448"
CH4 = "https://pib.gov.in/PressReleasePage.aspx?PRID=2055983"
IDN = "https://www.indiandefensenews.in/2026/12/isro-showcases-chandrayaan-4-lunar.html"
SIM = "https://doi.org/10.1016/j.icarus.2021.114511"
SIMDC = "https://www.deccanchronicle.com/nation/current-affairs/150719/anorthosite-rocks-from-namakkal-sent-for-isro-tests.html"
SIMET = ("https://www.etvbharat.com/english/national/state/tamil-nadu/lunar-soil-from-tn-used-to-test-chandrayan-2-lander/"
         "na20190714071558135")
SHAN = "https://www.nasa.gov/image-article/vikram-lander-found/"
NOSIG = "https://www.deccanherald.com/science/space/no-signal-yet-from-vikram-pragyan-isro-2697635"
NOSIG2 = ("https://www.tribuneindia.com/news/india/isro-makes-attempt-to-wake-up-chandrayaan-3s-lander-rover-no-signals-from-"
          "them-so-far-546808")
ISPACE = "https://spacenews.com/software-problem-blamed-for-ispace-lunar-lander-crash/"
COST2 = "https://www.globalsecurity.org/space/library/news/2023/space-230826-india-pib01.htm"
MOONF = "https://science.nasa.gov/moon/facts/"

# ================================================================ 0 HOOK
b.look(search="Chandrayaan-3 lander", **VAC)
B("silent", "చంద్రుడి నేలకి ఇంకా రెండు కిలోమీటర్లు. అంతే... విక్రమ్ మౌనంగా మారిపోయింది.",
  "Chandrudi nelaki inkaa rendu kilometerlu. Anthe... Vikram mounamgaa maaripoyindhi.", 0, [
    S(LANDER + ", tilting as it falls towards the cratered Moon", "the lander loses control just above the surface",
      "the grey ground rushing closer, gold foil catching the hard sun, one side in black shadow",
      "low angle looking up, 24 mm lens", label="2 KM TO GO", te="ఇంకా రెండు కిలోమీటర్లే", hero=True, clip=(
          "the gold-foil lander descends steadily above grey craters in hard sunlight.",
          "it begins to tilt and swing sideways as the cratered ground rises quickly towards it.",
          "it turns past the horizontal and drops out of the bottom of the frame towards a dark crater.",
          "camera falls with the lander, slight shake", "vacuum: no smoke, no flame trails; a heavy craft rotating slowly",
          "a low rumble that suddenly cuts to silence"))])
B("2019", "అది ట్వంటీ నైన్టీన్, సెప్టెంబర్ ఏడు అర్ధరాత్రి. బెంగళూరు కంట్రోల్ రూమ్ గడ్డకట్టింది.",
  "Adhi twenty nineteen, September edu ardharaathri. Bengaluru control room gaddakattindhi.", 0, [
    S("rows of Indian space engineers staring at a wall screen where a green line has stopped", "the signal line freezes",
      "a green dotted curve that ends in mid-air, hands on heads, cold tea cups", **NIGHT)])
B("luna", "నాలుగేళ్ల తర్వాత మళ్ళీ బయల్దేరాం. దిగడానికి నాలుగు రోజుల ముందు, రష్యా ల్యాండర్ కూలిపోయింది!",
  "Naalugella tharvaatha malli bayaldheraam. Dhigadaaniki naalugu rojula mundhu, Russia lander koolipoyindhi!", 0,
  scene=doc("NASA's LRO Observes Crater Likely from Luna 25 Impact", "NASA: " + LUNA, "LUNA 25 CRASHES",
            ["During its descent, Luna 25 experienced an anomaly that caused it to impact the surface of the Moon on Aug. 19.",
             "The new crater is about 10 meters in diameter."],
            "During its descent, Luna 25 experienced an anomaly that caused it to impact the surface of the Moon on Aug. 19.",
            style="news", outlet="NASA", date="31 Aug 2023"), search="Full moon")
B("howwe", "అంత అనుభవం ఉన్న రష్యానే ఫెయిలైంది. మరి మనం ఎలా దిగాం?",
  "Antha anubhavam unna Russia ne fail ayindhi. Mari manam elaa dhigaam?", 0, [
    S("a fresh small crater on the grey Moon with torn silver metal scraps around it", "what is left of Luna 25", "scattered foil and struts, streaks of dark dust, long shadows"), S(LANDER + " standing safely on the Moon", "the lander that made it",
                                "dust settled around four feet, a long black shadow, hills behind", cue="మనం")])
B("failplan", "దీని వెనక ఒక వింత ప్లాన్ ఉంది. గెలవడం ఎలా అని కాదు, మనం ఎన్ని రకాలుగా ఓడిపోవచ్చు అని వేసిన ప్లాన్.",
  "Dheeni venaka oka vintha plan undhi. Gelavadam elaa ani kaadhu, manam enni rakaalugaa odipovachu ani vesina plan.", 0, [
    S("an engineering whiteboard covered with failure trees and crossed-out boxes beside a small lander model",
      "a plan built around failure", "red marker crosses, arrows, sticky notes, one gold foil model", label="PLAN: FAILURE",
      te="ఓటమికే ప్లాన్", **HALL)], reveal=True)
B("teaseA", "ఇంకో విషయం, ఇప్పుడు విక్రమ్ చనిపోయింది. అయినా నాసా పిలిస్తే, ఇంకా జవాబిస్తోంది!",
  "Inko vishayam, ippudu Vikram chanipoyindhi. Ayinaa NASA pilisthe, inkaa javaabisthondhi!", 0, [
    S(LANDER + " dark and frozen in the lunar night, a thin green laser beam from the sky touching a tiny dome on its top",
      "a dead lander answers a laser", "frost-cold metal, one bright green glint, black hills",
      light="almost total darkness, one thin green beam", label="IT STILL ANSWERS")], reveal=True)
B("news", "ఈ డిసెంబర్‌లోనే ఇస్రో, చంద్రుడి మట్టిని తెచ్చే రోబో చేతిని చూపించింది.",
  "Ee December lone ISRO, chandrudi mattini theche robo chethini choopinchindhi.", 0,
  scene=doc("ISRO Showcases Chandrayaan-4 Lunar Sample Collection And Transfer Technology", IDN, "CHANDRAYAAN-4 ARM",
            ["During the demonstration, the system successfully dug into a simulated lunar surface, gathered material and "
             "deposited it into a dedicated storage container before preparing it for transfer to another module."],
            "the system successfully dug into a simulated lunar surface", style="news", outlet="Indian Defence News",
            date="9 Dec 2026"))
B("promise", "ఆ చేతికి దారి చూపింది చంద్రయాన్ త్రీ. ఆ పద్నాలుగు రోజుల కథ, ఇస్రో రికార్డులతో చూద్దాం.",
  "Aa chethiki dhaari choopindhi Chandrayaan three. Aa padhnaalugu rojula katha, ISRO recordulatho choodhdhaam.", 0, [
    P("LVM3 M4 Chandrayaan-3")])

# ================================================================ 1 THE CRASH
b.look(search="Chandrayaan-2 launch GSLV")
B("back", "ముందు ఆ ఓటమి రాత్రికి వెళ్దాం. అసలు ఏం తప్పు జరిగింది?",
  "Mundhu aa otami raathriki veldhaam. Asalu em thappu jarigindhi?", 1, [
    P("GSLV Mk III M1, Chandrayaan-2 Lifting off")])
B("1km", "స్క్రీన్ మీద చివరి లెక్క, కిందికి సెకనుకి దాదాపు అరవై మీటర్ల వేగం.",
  "Screen meedha chivari lekka, kindhiki second ki dhaadhaapu aravai meterla vegam.", 1, [
    S("a close view of a control screen with a falling curve reflected in a pair of spectacles", "the last numbers arrive",
      "reflected green line, sweat, dark room", label="60 M/S", **NIGHT)], callout="60 m/s")
B("lost", "అంటే హైవే మీద కారు కంటే రెండు రెట్లు స్పీడ్‌గా, నేల వైపు దూసుకెళ్తోంది.",
  "Ante highway meedha car kante rendu retlu speed gaa, nela vaipu dhoosukelthondhi.", 1, [
    S(LANDER + " streaking low over a field of craters", "the lander falls far too fast", "blurred craters below, tilted horizon")])
B("search", "తర్వాతి వారాల్లో నాసా ఫోటోలు తీసింది. కానీ విక్రమ్ ఎక్కడ పడిందో తెలియలేదు.",
  "Tharvaathi vaaraallo NASA photolu theesindhi. Kaani Vikram ekkada padindho theliyaledhu.", 1, [
    P("Lunar Reconnaissance Orbiter 001")])
B("shan", "ఆ ఫోటోలని పబ్లిక్‌లో పెడితే, షణ్ముగ సుబ్రమణ్యన్ అనే ఆయన ఒక్కో చుక్కా వెతికారు.",
  "Aa photolani public lo pedithe, Shanmuga Subramanian ane aayana okko chukkaa vethikaaru.", 1, [
    S("a small Indian bedroom desk at midnight, a laptop showing a grey cratered map being zoomed in", "one man searches the Moon",
      "a steel coffee tumbler, a notebook full of coordinates, a ceiling fan", people="one Indian man seen only from behind, face not visible",
      setting="a modest Indian apartment room at night", weather="warm still night", light="laptop glow only")])
B("pixel", "ఆయనకి దొరికింది ఒకే ఒక్క తెల్ల పిక్సెల్. అదే విక్రమ్ ముక్క!",
  "Aayanaki dhorikindhi oke okka thella pixel. Adhe Vikram mukka!", 1,
  scene=doc("Vikram Lander Found", "LROC, Arizona State University: " + VIKRAM2, "ONE BRIGHT PIXEL",
            ["Shanmuga Subramanian contacted the LRO project with a positive identification of debris.",
             "The debris first located by Shanmuga is about 750 meters northwest of the main crash site and was a single bright "
             "pixel identification in that first mosaic."],
            "Shanmuga Subramanian contacted the LRO project with a positive identification of debris."),
  search="Chandrayaan-2 Vikram lander Impact", reveal=True)
B("nasaok", "నాసా కూడా చెక్ చేసి, అవును ఇదే అని తేల్చి చెప్పింది.",
  "NASA kooda check chesi, avunu idhe ani thelchi cheppindhi.", 1, [P("Lunar Reconnaissance Orbiter INTEGRATION GODDARD")])
B("engines", "ఇప్పుడు అసలు కారణం. కిందికి దిగేటప్పుడు ఇంజన్లు అనుకున్నదాని కంటే కాస్త ఎక్కువ బలం ఇచ్చాయి.",
  "Ippudu asalu kaaranam. Kindhiki dhigetappudu enginelu anukunnadhaani kante kaastha ekkuva balam ichaayi.", 1, [
    S("the underside of a gold-foil lunar lander with its engine nozzles glowing faint orange", "the engines push a little too hard",
      "metal nozzles, faint glow, grey Moon far below", "extreme close-up from below, 35 mm lens")])
B("errors", "ఆ చిన్న తేడా సెకను సెకనుకీ పెరిగింది. కంప్యూటర్ దాన్ని వెంటనే సరిచేయలేదు.",
  "Aa chinna thedaa second second kee perigindhi. Computer dhaanni ventane saricheyaledhu.", 1, [
    S("two glowing flight paths over the Moon, a planned one and a real one drifting apart", "a tiny error keeps growing",
      "thin blue and red lines separating over the craters")])
B("turn", "తప్పు తెలిసి విక్రమ్ వేగంగా తిరగబోయింది. సాఫ్ట్‌వేర్ మాత్రం అంత వేగానికి ఒప్పుకోలేదు.",
  "Thappu thelisi Vikram vegamgaa thiragaboyindhi. Software maathram antha vegaaniki oppukoledhu.", 1, [
    S(LANDER + " trying to swing upright, small side thrusters firing", "it turns, but not fast enough",
      "tiny white puffs from side thrusters, tilted horizon", cue="తిరగబోయింది")])
B("spot", "పైగా దిగాల్సిన చోటు కూడా చిన్నదే, అర కిలోమీటర్ పొడవు, అర కిలోమీటర్ వెడల్పు.",
  "Paigaa dhigaalsina chotu kooda chinnadhe, ara kilometer podavu, ara kilometer vedalpu.", 1,
  scene=check("CHANDRAYAAN-2: WHAT WENT WRONG", ("Extra engine thrust", False, 0.5), ("Errors piled up", False, 2.0),
              ("Turn speed limit", False, 3.5), ("500 m x 500 m target", False, 5.0)))
B("windows", "అప్పటి ఇస్రో చీఫ్ సోమనాథ్ దీన్ని కిటికీలతో పోల్చారు. అన్ని కిటికీలూ ఒకే లైన్‌లోకి వచ్చాయి.",
  "Appati ISRO chief Somanath dheenni kitikeelatho polchaaru. Anni kitikeeloo oke line loki vachaayi.", 1, [
    S("a row of old Indian rooms seen straight through, every window open and lined up to a point of light", "all the windows line up",
      "wooden shutters, dust in the light beam", setting="a long corridor of old Indian rooms, wooden windows", weather="still dusty air",
      light="one beam of sunlight through all the windows", people=NOBODY)])
B("alone", "ఒక్కో తప్పు విడిగా ఉంటే ఏం కాదు. అన్నీ ఒకే రాత్రి, ఒకే నిమిషంలో కలిశాయి, విక్రమ్ కుప్పకూలింది.",
  "Okko thappu vidigaa unte em kaadhu. Anni oke raathri, oke nimishamlo kalisaayi, Vikram kuppakoolindhi.", 1, [
    S("a fresh small impact scar on the grey Moon with scattered gold foil fragments", "the crash site in silence",
      "tiny shining fragments, streaks of disturbed dust")])

# ================================================================ 2 PLAN FOR FAILURE
b.look(search="Chandrayaan-3 lander clean room", **HALL)
B("fbd", "అప్పుడే కథ అడ్డం తిరిగింది. ఇస్రో తన ఆలోచననే తలకిందులు చేసింది.",
  "Appude katha addam thirigindhi. ISRO thana aalochanane thalakindhulu chesindhi.", 2, [
    P("Chandrayaan-3 lander in clean-room")])
B("quote", "ఏది గెలిపిస్తుంది అని కాదు, ఏవేవి ఫెయిల్ కావచ్చు అని లిస్ట్ రాశారు.",
  "Edhi gelipisthundhi ani kaadhu, evevi fail kaavachu ani list raasaaru.", 2,
  scene=doc("With more fuel, fail-safe measures for smooth touchdown, Chandrayaan-3 to leap towards moon on July 14",
            "Deccan Herald: " + DH, "FAILURE-BASED DESIGN",
            ["“Instead of doing a success-based design like the Chandrayaan-2, we opted for a failure-based design in "
             "Chandrayaan-3. We extensively looked at the things that can fail and how to protect them,” Isro Chairman Somanath said."],
            "We extensively looked at the things that can fail and how to protect them"), search="Chandrayaan-3 lander")
B("21", "ల్యాండర్‌లో ఏకంగా ఇరవై ఒక్క సిస్టమ్స్‌ని మెరుగుపరిచారు.",
  "Lander lo ekamgaa iravai okka systems ni meruguparichaaru.", 2, [
    S("engineers in white coats fitting sensors to a gold-foil lander on a stand", "every system is reworked",
      "cables, torque tools, gold foil, a red warning tag", label="21 UPGRADES", te="ఇరవై ఒక్క మార్పులు")], callout="21")
B("area", "దిగే చోటు నలభై రెట్లు పెద్దది చేశారు. అంటే గల్లీ క్రికెట్ నుంచి పెద్ద స్టేడియంకి మారినట్టు.",
  "Dhige chotu nalabhai retlu peddhadhi chesaaru. Ante galli cricket nunchi peddha stadium ki maarinattu.", 2, [
    S("a glowing rectangle far larger than a small square drawn on grey lunar highlands", "the landing zone grows forty times",
      "two outlines over craters, one tiny and one huge", "top-down aerial view, 50 mm lens", **VAC)])
B("fuel", "ఇంధనం పెంచారు. దిగబోయే చోటు బాగోలేదనిపిస్తే, తొందరపడకుండా పక్కకి వెళ్ళి ఇంకో చోటు వెతుక్కోవచ్చు.",
  "Indhanam penchaaru. Dhigaboye chotu baagoledhanipisthe, thondharapadakundaa pakkaki velli inko chotu vethukkovachu.", 2, [
    S(LANDER + " hovering and sliding sideways above a boulder field", "it moves to a safer spot",
      "boulders below, a smooth patch ahead", **VAC)])
B("legs", "కాళ్ళని ఇంకా గట్టిగా చేశారు. సెకనుకి మూడు మీటర్ల వేగంతో గుద్దినా తట్టుకోవాలి.",
  "Kaallani inkaa gattigaa chesaaru. Second ki moodu meterla vegamtho guddhinaa thattukovaali.", 2, [
    S("the shock-absorbing metal leg of a lunar lander slamming into a bed of grey powder in a test hall", "the leg takes the hit",
      "powder spraying, hydraulic strut compressing", clip=(
          "a gold-foil lander leg hangs above a deep bed of grey powder in a white test hall.",
          "it drops and hits the powder hard, the metal strut compresses and grey powder bursts outwards.",
          "the leg settles, still upright, while powder falls back around the round foot.",
          "locked low close-up, slight shake on impact", "heavy metal weight, powder falling with Earth gravity",
          "a heavy metal thud, falling grit"))])
B("ldv", "నేలతో పోలిస్తే ఎంత వేగంలో ఉన్నామో నేరుగా చెప్పే కొత్త లేజర్ పెట్టారు.",
  "Nelatho polisthe entha vegamlo unnaamo nerugaa cheppe kottha laser pettaaru.", 2, [
    S(LANDER + " sending four thin laser beams down to the surface", "a laser measures the speed", "four thin red beams on grey dust",
      **VAC)])
B("tests", "హెలికాప్టర్‌కి కట్టి ఎగరేశారు. క్రేన్‌కి వేలాడదీసి ఇంజన్లు మండించారు.",
  "Helicopter ki katti egaresaaru. Crane ki velaadadheesi enginelu mandinchaaru.", 2,
  scene=check("CHANDRAYAAN-3: PLAN FOR FAILURE", ("40x bigger landing zone", True, 0.5), ("More fuel", True, 1.8),
              ("Stronger legs", True, 3.0), ("Helicopter + crane tests", True, 4.2)))
b.look(search="Lunar anorthosite", **FIELD)
B("soilq", "సరే, కానీ చంద్రుడి మట్టి మీద టెస్ట్ చేయాలి కదా. ఆ మట్టి ఎక్కడి నుంచి తేవాలి?",
  "Sare, kaani chandrudi matti meedha test cheyaali kadhaa. Aa matti ekkadi nunchi thevaali?", 2, [
    P("Lunar anorthosite descartes highlands")])
B("price", "అమెరికా నుంచి కొంటే కిలోకి దాదాపు పదివేల రూపాయలు. కావాల్సింది అరవై, డెబ్బై టన్నులు!",
  "America nunchi konte kilo ki dhaadhaapu padhivela roopaayalu. Kaavaalsindhi aravai, debbai tonnulu!", 2, [
    S("a glass jar of fine grey simulated Moon dust on a weighing scale beside bundles of rupee notes", "Moon dust at a shocking price",
      "grey powder, brass weights, Indian rupee bundles", people=NOBODY, setting="a laboratory table with a dark background",
      weather="still air", light="one spotlight", label="Rs 10,000 / KG")])
B("namakkal", "జవాబు మన పక్క రాష్ట్రంలోనే ఉంది. తమిళనాడు నామక్కల్ జిల్లా, సీతంపూండి, కున్నమలై ఊళ్ళు.",
  "Javaabu mana pakka raashtramlone undhi. Tamil Nadu Namakkal jilla, Sittampundi, Kunnamalai oollu.", 2,
  scene=geomap([([78.17, 11.22], "Namakkal", 0.6), ([77.59, 12.97], "Bengaluru", 3.0)], [([78.17, 11.22], [77.59, 12.97], 3.2)]))
B("rock", "అక్కడి తెల్ల రాయి పేరు అనార్థోసైట్. చంద్రుడి ఎత్తైన ప్రాంతాల్లో ఉండే రాయి కూడా అదే రకం.",
  "Akkadi thella raayi peru anorthosite. Chandrudi eththaina praanthaallo unde raayi kooda adhe rakam.", 2, [
    S("a quarry worker's hands holding a broken whitish crystalline rock against a full Moon in the evening sky", "the same rock as the Moon",
      "white crystals, dust on fingers, a pale Moon", clip=(
          "dusty hands lift a freshly broken whitish rock in an Indian village quarry at dusk.",
          "the hands slowly raise the rock until it sits beside the pale full Moon in the sky.",
          "the rock and the Moon glow with the same soft white as dust drifts past.",
          "slow tilt up following the hands", "real hand weight, light dust drifting in a breeze", "quiet wind, a distant hammer"),
      frm="still")], reveal=True)
B("50t", "దాదాపు యాభై టన్నుల రాయిని పొడి చేసి బెంగళూరు పంపారు. దాని మీదే విక్రమ్ అడుగులు నేర్చుకుంది.",
  "Dhaadhaapu yaabhai tonnula raayini podi chesi Bengaluru pampaaru. Dhaani meedhe Vikram adugulu nerchukundhi.", 2, [
    S("a hall floor covered with grey-white powder shaped into craters, a lander model standing on it", "a small Moon built on Earth",
      "sculpted craters, black curtains, one hard lamp", **HALL), P("Pragyan rover mounted on the ramp", cue="విక్రమ్")])

# ================================================================ 3 19 MINUTES
b.look(search="LVM3 M4 Chandrayaan-3", **VAC)
B("launch", "ట్వంటీ ట్వంటీ త్రీ, జూలై పద్నాలుగు. మన ఆంధ్రా శ్రీహరికోట నుంచి రాకెట్ లేచింది.",
  "Twenty twenty three, July padhnaalugu. Mana Andhra Sriharikota nunchi rocket lechindhi.", 3,
  scene=geomap([([80.2304, 13.7199], "Sriharikota", 0.8), ([77.59, 12.97], "ISRO, Bengaluru", 3.2)]))
B("40d", "భూమి చుట్టూ తిరుగుతూ, చంద్రుడి చుట్టూ తిరుగుతూ, నలభై రోజుల ప్రయాణం.",
  "Bhoomi chuttoo thiruguthoo, chandrudi chuttoo thiruguthoo, nalabhai rojula prayaanam.", 3, [
    F("earth from space", "The Earth from the Moon LROC192"), P("Full moon", cue="చంద్రుడి")])
B("lunaagain", "ఇంతలో ఆగస్టు పంతొమ్మిదిన ఆ వార్త వచ్చింది. రష్యా లూనా ట్వంటీ ఫైవ్ నేలని గుద్దేసింది.",
  "Inthalo August panthommidhina aa vaartha vachindhi. Russia Luna twenty five nelani guddhesindhi.", 3, [
    S("an unmanned four-legged silver lander hitting the steep inner slope of a lunar crater, dust thrown up in a clean fan",
      "Luna 25 strikes the crater wall", "a sharp fan of grey dust, black sky", label="19 AUG 2023", clip=(
          "a silver unmanned lander dives low over the rim of a grey lunar crater.",
          "it strikes the steep inner slope and a clean fan of grey dust and rock shoots outwards.",
          "the dust falls straight back down in long arcs, leaving a small dark new crater.",
          "wide locked shot, slow push in", "vacuum: dust flies in perfect arcs, no smoke, no fire, no clouds",
          "silence, then one deep bass hit"))])
B("400km", "దిగాల్సిన చోటుకి నాలుగు వందల కిలోమీటర్ల ముందే పడింది. పది మీటర్ల గొయ్యి మిగిలింది.",
  "Dhigaalsina chotuki naalugu vandhala kilometerla mundhe padindhi. Padhi meterla goyyi migilindhi.", 3, [
    S("a ten-metre-wide fresh crater seen from above on the grey Moon with torn silver metal scraps around it", "what is left of Luna 25", "scattered foil and struts, streaks of dark dust, long shadows")])
B("lunaT", "లెక్క తప్పింది. ఇక ప్రపంచం మొత్తం మన వైపే చూస్తోంది.",
  "Lekka thappindhi. Ika prapancham motham mana vaipe choosthondhi.", 3, [
    S("crowds in an Indian city square at dusk watching a huge outdoor screen that shows the Moon", "a whole country watches",
      "phones raised, children on shoulders, tricolour ribbons", people="a large Indian crowd of all ages seen from behind",
      setting="an Indian city square at dusk", weather="warm humid evening", light="screen glow and street lamps")])
B("23", "ఆగస్టు ఇరవై మూడు, సాయంత్రం. ఇక పంతొమ్మిది నిమిషాల అగ్ని పరీక్ష.",
  "August iravai moodu, saayanthram. Ika panthommidhi nimishaala agni pareeksha.", 3, [
    S("an Indian mission control room from behind the desks, a giant Moon image on the wall screen", "the descent is about to begin",
      "a countdown glow, folded hands, headsets", label="19 MINUTES", te="పంతొమ్మిది నిమిషాలు", **NIGHT)])
B("auto", "భూమికి సిగ్నల్ వెళ్ళి రావడానికి మూడు సెకన్లు. అందుకే ఇక్కడి నుంచి నడపడం కుదరదు.",
  "Bhoomiki signal velli raavadaaniki moodu secondlu. Andhuke ikkadi nunchi nadapadam kudharadhu.", 3,
  scene=doc("Chandrayaan-3 Makes Historic Touchdown on the Moon", "Scientific American: " + SCIAM, "FULLY AUTONOMOUS",
            ["Chandrayaan-3's entire lunar descent had to be fully autonomous. During this crucial stage of the mission, signals "
             "take about three seconds to go from the lander to Earth and back again."],
            "Chandrayaan-3's entire lunar descent had to be fully autonomous."), search="Chandrayaan-3 Mission Profile")
B("own", "ఇక్కడ మీరైతే ఏం చేస్తారు? విక్రమ్ ఒంటరి. ప్రతి నిర్ణయం తనదే.", "Ikkada meeraithe em chesthaaru? Vikram ontari. Prathi nirnayam thanadhe.", 3, [
    S(LANDER + " alone above the curved grey Moon, Earth tiny and blue far away", "alone, deciding for itself",
      "a small blue Earth, black sky, long shadows below", "very wide shot, 24 mm lens")])
B("speed", "ముప్పై కిలోమీటర్ల ఎత్తు. సెకనుకి ఒకటిన్నర కిలోమీటర్‌ పైనే వేగం.",
  "Muppai kilometerla eththu. Second ki okatinnara kilometer paine vegam.", 3, [
    S(LANDER + " flying sideways at great speed high above the lunar highlands, engines firing", "the braking begins",
      "craters streaking below, faint engine glow", label="1.7 KM/S")], callout="1.7 km/s")
B("hydvij", "అంటే హైదరాబాద్ నుంచి విజయవాడకి మూడు నిమిషాల లోపే చేరిపోయే స్పీడ్!",
  "Ante Hyderabad nunchi Vijayawada ki moodu nimishaala lope cheripoye speed!", 3,
  scene=geomap([([78.4867, 17.385], "Hyderabad", 0.4), ([80.648, 16.5062], "Vijayawada", 2.0)],
               [([78.4867, 17.385], [80.648, 16.5062], 1.0)]))
B("brake", "నాలుగు ఇంజన్లూ పన్నెండు నిమిషాలు మండాయి. వేగంలో దాదాపు ఎనభై శాతం తగ్గిపోయింది.",
  "Naalugu engineloo pannendu nimishaalu mandaayi. Vegamlo dhaadhaapu enabhai saatham thaggipoyindhi.", 3, [
    S("four engine nozzles under a gold-foil lander glowing in the dark, the Moon curving below", "four engines burn together",
      "heat glow on metal, gold foil trembling", "extreme close-up from below, 35 mm lens", cue="ఇంజన్లూ")])
B("hold", "ఎత్తు ఏడు కిలోమీటర్లు. ఇప్పుడు పది సెకన్ల స్టేజ్... పోయినసారి విక్రమ్ దారి తప్పింది ఇక్కడే.",
  "Eththu edu kilometerlu. Ippudu padhi secondla stage... poyinasaari Vikram dhaari thappindhi ikkade.", 3, [
    S(LANDER + " holding perfectly steady, small thrusters puffing", "the ten seconds that killed the last mission",
      "tiny white puffs, a level horizon", label="10 SECONDS", te="గతంలో ఓడిన క్షణం")], reveal=True)
B("breath", "కంట్రోల్ రూమ్‌లో ఊపిరి బిగబట్టారు. ముచ్చెమటలు పడుతున్నాయి. ఒక్కరూ మాట్లాడట్లేదు.",
  "Control room lo oopiri bigabattaaru. Muchematalu paduthunnaayi. Okkaroo maatlaadatledhu.", 3, [
    S("clenched hands resting on a desk beside a headset in a dark control room", "nobody dares to breathe",
      "white knuckles, a glowing button, a rudraksha bracelet", **NIGHT)])
B("passed", "ఈసారి గ్రాఫ్ లైన్ పక్కాగా గీత మీదే వెళ్తోంది. ఆ స్టేజ్ దాటేసింది!", "Eesaari graph line pakkaagaa geetha meedhe velthondhi. Aa stage dhaatesindhi!", 3, [
    S("a wall screen where a green flight line keeps moving exactly along its planned curve", "the line stays on the curve",
      "a green line, dark heads in front", **NIGHT)])
B("hover", "కిందికి చూసింది. బండలున్నాయా, గోతులున్నాయా అని తనే వెతుక్కుంది.",
  "Kindhiki choosindhi. Bandalunnaayaa, gothulunnaayaa ani thane vethukkundhi.", 3, [
    S("a view straight down from a lunar lander: boulders, pits, and one smooth safe patch", "it picks a safe patch",
      "shadows of boulders, the lander's own shadow", "top-down, 35 mm lens")])
B("touch", "సాయంత్రం ఆరు గంటల నాలుగు నిమిషాలు... విక్రమ్ నేలని తాకింది!",
  "Saayanthram aaru gantala naalugu nimishaalu... Vikram nelani thaakindhi!", 3, [
    S(LANDER + " touching down on the Moon, a thin sheet of dust racing outward", "the four feet touch the Moon",
      "dust spreading flat in all directions, long shadow", label="6:04 PM", hero=True, clip=(
          "the gold-foil lander hangs a few metres above grey dust, engines glowing faintly.",
          "it sinks gently, a thin flat sheet of grey dust races outward in every direction.",
          "all four feet press into the soil, the engines go dark and the dust drops at once.",
          "low locked shot near the ground, slow push in", "vacuum: dust moves in flat straight lines and never billows",
          "a low engine hum that stops, then deep silence"), frm="still")], reveal=True)
B("cheer", "ఇస్రోలో కేకలు, కన్నీళ్ళు. ఇళ్ళల్లో, టీ కొట్టుల్లో టపాసులు.",
  "ISRO lo kekalu, kanneellu. Illallo, tea kottullo tapaasulu.", 3, [
    S("a small Indian tea stall at dusk erupting in joy around an old television", "a tea stall celebrates",
      "raised glasses of tea, firecracker light, a TV glow", people="Telugu men and women of all ages cheering, seen from behind",
      setting="a roadside tea stall in a small Andhra town", weather="warm evening", light="tube light and firecracker flashes")])
B("first", "చంద్రుడి మీద దిగిన నాలుగో దేశం మనం. సౌత్ పోల్ దగ్గర దిగిన మొట్టమొదటి దేశం.",
  "Chandrudi meedha dhigina naalugo dhesam manam. South pole dhaggara dhigina mottamodhati dhesam.", 3,
  scene=doc("1st National Space Day", "Press Information Bureau, Government of India: https://pib.gov.in/PressReleasePage.aspx?PRID=2047363",
            "FIRST NEAR THE SOUTH POLE",
            ["India became the fourth country to land on the moon and the first to reach its southern polar region on August 23, "
             "2023."],
            "the first to reach its southern polar region"), search="Chandrayaan-3 Vikram lander on lunar surface", reveal=True)

# ================================================================ 4 FOURTEEN DAYS
b.look(search="Pragyan rover", **VAC)
B("clock", "కానీ అసలు రేస్ ఇప్పుడే మొదలైంది. విక్రమ్ బ్యాటరీకి టైమ్ ఒక్క చంద్రుడి పగలు మాత్రమే.",
  "Kaani asalu race ippude modhalaindhi. Vikram battery ki time okka chandrudi pagalu maathrame.", 4, [
    P("Vikram lander on lunar surface taken by Pragyan rover")])
B("14", "అంటే మనకి దాదాపు పద్నాలుగు రోజులు. ఆ తర్వాత వచ్చేది ఇంకో పద్నాలుగు రోజుల గడ్డకట్టే రాత్రి.",
  "Ante manaki dhaadhaapu padhnaalugu rojulu. Aa tharvaatha vachedhi inko padhnaalugu rojula gaddakatte raathri.", 4, [
    S("the edge of night creeping across grey lunar hills towards a small gold lander", "the long night approaches",
      "a hard line between light and black", label="14 DAYS")])
B("ramp", "ర్యాంప్ మీదుగా ప్రజ్ఞాన్ కిందికి దిగింది. బరువు ఇరవై ఆరు కిలోలు, ఒక బియ్యం బస్తా అంత.",
  "Ramp meedhugaa Pragyan kindhiki dhigindhi. Baruvu iravai aaru kilolu, oka biyyam basthaa antha.", 4, [
    P("Pragyan rover rolling out of Vikram lander via ramp")])
B("walk", "పది రోజుల్లో నడిచింది నూట మూడు మీటర్లు. దూరం చిన్నదే, పని మామూలు విషయం కాదు.",
  "Padhi rojullo nadichindhi noota moodu meterlu. Dhooram chinnadhe, pani maamoolu vishayam kaadhu.", 4, [
    S(ROVER + " rolling slowly across grey dust, leaving two neat tracks", "the first Indian tracks near the pole",
      "crisp wheel tracks, small stones, the lander far behind", clip=(
          "a small six-wheeled gold rover stands on untouched grey lunar dust, a lander far behind it.",
          "it rolls slowly forward, wheels turning, pressing two crisp tracks into the soft dust.",
          "it stops beside a small rock, its tracks stretching back to the distant lander.",
          "low side tracking shot", "slow heavy wheels, dust drops instantly without floating", "a soft electric motor hum"))])
B("sulphur", "లేజర్‌తో మట్టిని కొట్టి చూసింది. దొరికింది సల్ఫర్, అంటే మన గంధకం!",
  "Laser tho mattini kotti choosindhi. Dhorikindhi sulphur, ante mana gandhakam!", 4,
  scene=doc("LIBS confirms the presence of Sulphur (S) on the lunar surface", "ISRO: " + LIBS, "SULPHUR FOUND",
            ["These in-situ measurements confirm the presence of Sulphur (S) in the region unambiguously, something that was not "
             "feasible by the instruments onboard the orbiters."],
            "These in-situ measurements confirm the presence of Sulphur (S) in the region unambiguously"), reveal=True)
B("sulph2", "పైనుంచి తిరిగే శాటిలైట్స్ దీన్ని అంత స్పష్టంగా చెప్పలేకపోయాయి. నేల మీద దిగితేనే తెలిసింది.",
  "Painunchi thirige satellites dheenni antha spashtamgaa cheppalekapoyaayi. Nela meedha dhigithene thelisindhi.", 4, [
    S(ROVER + " firing a tiny bright laser flash at the soil in front of it", "a laser spark on Moon soil",
      "a pin-sharp white spark, glowing dust", cue="నేల")])
B("23sp", "తర్వాత ఇరవై మూడు చోట్ల మట్టిని పరీక్షించింది. వింత ఏంటంటే, అన్ని చోట్లా దొరికింది దాదాపు ఒకే రకం రాయి.",
  "Tharvaatha iravai moodu chotla mattini pareekshinchindhi. Vintha entante, anni chotlaa dhorikindhi dhaadhaapu oke rakam raayi.", 4, [
    P("Pragyan rover")], callout="23", callout_sub="మట్టి పరీక్షలు")
B("samerock", "ఆ రాయి ఏంటో గుర్తుపట్టారా? అనార్థోసైట్. నమ్మలేకపోతున్నారా? నామక్కల్ ఊళ్ళో మనం చూసిన అదే రాయి కుటుంబం.",
  "Aa raayi ento gurthupattaaraa? Anorthosite. Nammalekapothunnaaraa? Namakkal oollo manam choosina adhe raayi kutumbam.", 4,
  scene=split("The Closest Apollo 16 Moon Rock Match Gadamis 004", "MOON ROCK", "Anorthosite rock", "EARTH ROCK"))
B("float", "ఈ రాయి తేలికది. కరిగిన లావా మీద మీగడలా పైకి తేలుతుంది.",
  "Ee raayi thelikadhi. Karigina lava meedha meegadalaa paiki theluthundhi.", 4, [
    S("pale crystals floating up through glowing orange molten rock and gathering as a white crust", "light crystals rise like cream",
      "glowing cracks between white plates", setting="the surface of the newborn Moon, an endless sea of glowing molten rock under a black sky",
      light="orange glow from below", grade="fiery orange against black")])
B("magma", "అంటే ఒకప్పుడు చంద్రుడి మీద నీళ్ళ సముద్రం కాదు... నిప్పుల సముద్రం ఉండేది!",
  "Ante okappudu chandrudi meedha neella samudhram kaadhu... nippula samudhram undedhi!", 4, [
    S("the young Moon covered from edge to edge by a glowing ocean of molten rock", "the Moon's ocean of fire",
      "cracked dark crust drifting on orange lava", "wide shot from orbit, 24 mm lens", label="MAGMA OCEAN", te="నిప్పుల సముద్రం",
      setting="the newborn Moon seen from space, the whole surface molten", light="fierce orange glow", grade="fiery orange against black",
      hero=True, clip=(
          "the whole surface of a young Moon glows orange, covered by a slow sea of molten rock.",
          "dark crust plates drift and crack while pale rock rises and spreads between them.",
          "a white crust slowly closes over the glowing sea as sparks fade.",
          "slow orbit around the curved horizon", "thick heavy lava moving slowly, no smoke", "a deep burning rumble"))], reveal=True)
B("nature", "ఈ ఐడియా అపోలో కాలం నుంచి ఉంది. సౌత్ పోల్ వైపు నేల మీద ప్రూఫ్ ఇచ్చింది మాత్రం ప్రజ్ఞాన్.",
  "Ee idea Apollo kaalam nunchi undhi. South pole vaipu nela meedha proof ichindhi maathram Pragyan.", 4,
  scene=doc("Chandrayaan-3 APXS elemental abundance measurements at lunar high latitude", "Nature (2024): " + NATURE, "PUBLISHED IN NATURE",
            ["The 23 measurements in the vicinity of the Chandrayaan-3 landing site show that the local lunar terrain in this region "
             "is fairly uniform and primarily composed of ferroan anorthosite (FAN), a product of the lunar magma ocean (LMO) "
             "crystallization."],
            "a product of the lunar magma ocean (LMO) crystallization"))
B("temp", "విక్రమ్ ఇంకో పని చేసింది. నేలలోకి పది సెంటీమీటర్లు ఒక థర్మామీటర్ దింపింది.",
  "Vikram inko pani chesindhi. Nelaloki padhi centimeterlu oka thermometer dhimpindhi.", 4, [
    S("a thin metal probe under a gold-foil lander pushing into soft grey lunar soil", "a thermometer enters the Moon",
      "the probe's rings, a small collar of raised dust", "extreme close-up at ground level, 85 mm lens")])
B("82", "పైన వేడి ఎనభై రెండు డిగ్రీలు. సైంటిస్ట్స్ అనుకున్నది యాభై ఏడు మాత్రమే.",
  "Paina vedi enabhai rendu degreelu. Scientists anukunnadhi yaabhai edu maathrame.", 4, [
    S("the sunlit side of a small lunar slope shimmering bright beside a black shadow", "hotter than anyone expected",
      "bright dust, a lander leg, a razor-sharp shadow edge", label="82°C")], callout="82°C")
B("slope", "ఒక్క మాటలో కారణం చెప్పాలంటే, వాలు. విక్రమ్ దిగిన చోటు సూర్యుడి వైపు ఆరు డిగ్రీలు వంగి ఉంది.",
  "Okka maatalo kaaranam cheppaalante, vaalu. Vikram dhigina chotu sooryudi vaipu aaru degreelu vangi undhi.", 4, [
    S(LANDER + " standing on a gentle slope that tilts towards a low Sun", "the slope decides the heat",
      "a slightly tilted horizon, long shadows falling away from the Sun")])
B("ice", "అదే పెద్ద క్లూ అయ్యింది. ధ్రువం వైపు వంగిన వాలుల్లో, మట్టి కింద మంచు దాగి ఉండొచ్చట.",
  "Adhe peddha clue ayyindhi. Dhruvam vaipu vangina vaalullo, matti kindha manchu dhaagi undochata.", 4, [
    S("a cutaway of a shaded lunar slope with pale blue ice hidden a little below the grey dust", "ice may hide in the shade",
      "thin blue ice layers, grey dust above, a black shadow", label="HIDDEN ICE?", te="దాగి ఉన్న మంచు?")])
B("ice2", "నీళ్ళుంటే తాగొచ్చు, ఇంధనం చేసుకోవచ్చు. రేపటి మనుషుల స్థావరానికి అదే ప్రాణం.",
  "Neellunte thaagochu, indhanam chesukovachu. Repati manushula sthaavaraaniki adhe praanam.", 4,
  scene=check("WHAT INDIA FOUND", ("Sulphur near the south pole", True, 0.5), ("Proof of a magma ocean", True, 2.2),
              ("Hotter ground: 82°C", True, 3.8), ("Places ice can hide", True, 5.2)))

# ================================================================ 5 THE HOP + THE LASER
b.look(search="Chandrayaan-3 Vikram lander on lunar surface", **VAC)
B("done", "సెప్టెంబర్ మొదటి వారం. అనుకున్న పని అంతా అయిపోయింది, రాత్రి దగ్గరపడింది.",
  "September modhati vaaram. Anukunna pani anthaa ayipoyindhi, raathri dhaggarapadindhi.", 5, [
    S(LANDER + " with a very long shadow as the sun touches the horizon", "the last light on the lander",
      "shadows stretching for hundreds of metres")])
B("crazy", "అప్పుడు ఇస్రో ఒక పిచ్చి సాహసం చేసింది. దిగిన ల్యాండర్‌ని మళ్ళీ పైకి లేపింది!",
  "Appudu ISRO oka pichi saahasam chesindhi. Dhigina lander ni malli paiki lepindhi!", 5, [
    S(LANDER + " lifting a little off the ground, feet just clear of the dust", "the lander jumps",
      "dust racing outward under it, foot marks left behind", label="THE HOP", te="ఎగిరిన విక్రమ్", hero=True, clip=(
          "the gold-foil lander stands still on the grey Moon in very low sunlight.",
          "its engines glow and it rises less than half a metre as flat dust streaks away beneath it.",
          "it slides slightly sideways and settles again, four feet pressing fresh marks.",
          "low locked shot at foot level", "a small controlled hop, vacuum dust in straight lines, no smoke",
          "a short engine hum, then silence"), frm="still")], reveal=True)
B("40", "లేచింది నలభై సెంటీమీటర్లే, అంటే ఒక కుర్చీ ఎత్తు. దిగింది కాస్త పక్కన.",
  "Lechindhi nalabhai centimeterle, ante oka kurchee eththu. Dhigindhi kaastha pakkana.", 5,
  scene=doc("Vikram lander of Chandrayan-3 put into 'sleep mode'", "News On AIR (Government of India): " + AIR, "40 CM HOP",
            ["The ISRO said, on command, Vikram Lander fired the engines, elevated itself by about 40 cm as expected, and landed "
             "safely at a distance of 30- 40 cm away."],
            "elevated itself by about 40 cm as expected"))
B("why", "ఇంత చిన్న జంప్ ఎందుకు? చంద్రుడి మీద నుంచి తిరిగి లేవగలమా అని చూడటానికి.",
  "Intha chinna jump endhuku? Chandrudi meedha nunchi thirigi levagalamaa ani choodataaniki.", 5, [
    S("footprints of a lander's four round feet beside the lander's new position", "two sets of marks, side by side",
      "four round dents in the dust, the lander just beside them", "high angle, 35 mm lens")])
B("sleep", "సెప్టెంబర్ నాలుగున విక్రమ్‌ని నిద్రపుచ్చారు. ఇరవై రెండున సూర్యుడు మళ్ళీ వచ్చాడు.",
  "September naalugunaa Vikram ni nidhrapuchaaru. Iravai rendunaa sooryudu malli vachaadu.", 5, [
    S(LANDER + " standing dark in the lunar night under a sky full of stars", "the lander sleeps",
      "starlight on cold foil, black hills", light="faint starlight only"), F("moon", "Full moon", cue="సూర్యుడు")])
B("noreply", "ఇస్రో పిలిచింది. మళ్ళీ పిలిచింది. ఆ రోజు ఏ జవాబూ రాలేదు.",
  "ISRO pilichindhi. Malli pilichindhi. Aa roju e javaaboo raaledhu.", 5, [
    S("a giant white dish antenna pointing at a pale Moon at dawn", "a call with no answer", "dew on the steel, birds on the rim",
      setting="an Indian deep space antenna station near Bengaluru, scrubland", weather="cool misty dawn", light="blue dawn light")])
B("isitover", "అందరూ ఇక కథ అయిపోయిందనుకున్నారు. కానీ ఇది ఇక్కడితో ఆగలేదు.",
  "Andharoo ika katha ayipoyindhanukunnaaru. Kaani idhi ikkaditho aagaledhu.", 5, [
    S(LANDER + " standing dark and silent in the freezing lunar night", "everyone thought the story was over",
      "only a thin rim of starlight on the gold foil, black sky full of stars")])
B("lra", "విక్రమ్ పైన ఒక చిన్న వస్తువు ఉంది. అయిదు సెంటీమీటర్లే, ఒక బిస్కెట్ అంత.",
  "Vikram paina oka chinna vasthuvu undhi. Ayidhu centimeterle, oka biscuit antha.", 5, [
    S("a tiny dome-shaped aluminium device with eight small glass prisms fixed on gold foil", "the biscuit-sized mirror",
      "eight glass prisms sparkling, gold foil around", "macro close-up, 100 mm lens", label="5 CM")])
B("mirror", "నాసా ఇచ్చిన అద్దాల పెట్టె అది. బ్యాటరీ అక్కర్లేదు, కరెంట్ అక్కర్లేదు.",
  "NASA ichina addhaala pette adhi. Battery akkarledhu, current akkarledhu.", 5, [P("Laser Ranging Retro-Reflector Apollo")])
B("dec12", "డిసెంబర్ పన్నెండున, వంద కిలోమీటర్ల పైనుంచి నాసా ఒక లేజర్ కొట్టింది.",
  "December pannenduna, vandha kilometerla painunchi NASA oka laser kottindhi.", 5, [
    S("a spacecraft high above the dark Moon sending a thin green beam down to the night side", "a laser searches the dark",
      "solar panel glinting, a hair-thin green beam", light="faint starlight and one green beam", clip=(
          "a spacecraft glides high above the dark night side of the Moon.",
          "it sends a thin green laser beam down into the darkness, sweeping over black hills.",
          "a tiny green spark flashes back from one point on the ground.",
          "slow drift alongside the spacecraft", "smooth orbital motion, no shake", "a faint electronic pulse"))])
B("8try", "అంత పైనుంచి ఒక బిస్కెట్‌ని కొట్టాలి. ఒకసారి కాదు, రెండుసార్లు కాదు, ఏడు సార్లు గురి తప్పింది.",
  "Antha painunchi oka biscuit ni kottaali. Okasaari kaadhu, rendusaarlu kaadhu, edu saarlu guri thappindhi.", 5, [P("Lunar Reconnaissance Orbiter spacecraft model 1")])
B("ping", "ఎనిమిదోసారి... చీకట్లోంచి ఒక మెరుపు వచ్చింది. విక్రమ్ జవాబిచ్చింది!",
  "Enimidhosaari... cheekatlonchi oka merupu vachindhi. Vikram javaabichindhi!", 5,
  scene=doc("Laser Instrument on NASA's LRO Successfully 'Pings' Indian Moon Lander", "NASA: " + LASER, "VIKRAM ANSWERS",
            ["For the first time at the Moon, a laser beam was transmitted and reflected between an orbiting NASA spacecraft and an "
             "Oreo-sized device on ISRO's (Indian Space Research Organisation) Vikram lander on the lunar surface."],
            "a laser beam was transmitted and reflected"), reveal=True)
B("decades", "ఈ అద్దం దశాబ్దాల పాటు పనిచేస్తుంది. వచ్చే స్పేస్‌క్రాఫ్ట్‌లకి విక్రమ్ ఇప్పుడు ఒక లైట్‌హౌస్.",
  "Ee addham dhasaabdhaala paatu panichesthundhi. Vache spacecraft laki Vikram ippudu oka lighthouse.", 5, [
    S(LANDER + " as a small glint of light on a vast dark lunar plain, a new spacecraft passing overhead", "a lighthouse on the Moon",
      "one bright glint, far hills, a moving star above", label="MOON LIGHTHOUSE", te="చంద్రుడి మీద లైట్‌హౌస్")])
B("pm", "ఇంకో సర్‌ప్రైజ్ కూడా ఉంది. విక్రమ్‌ని మోసుకెళ్ళిన వాహనాన్ని ఇస్రో తిరిగి భూమి వైపు తెచ్చింది.",
  "Inko surprise kooda undhi. Vikram ni mosukellina vaahanaanni ISRO thirigi bhoomi vaipu thechindhi.", 5, [
    S("a gold boxy carrier spacecraft with one solar wing firing a small engine above the grey Moon", "the carrier turns back for home",
      "a thin blue-white flame, craters far below, a small blue Earth in the distance")])
B("both", "ఎగరడం ఒకటి, తిరిగి రావడం మరొకటి. రెండూ ఒకే మిషన్‌లో ట్రై చేసేశారు.",
  "Egaradam okati, thirigi raavadam marokati. Rendoo oke mission lo try chesesaaru.", 5,
  scene=doc("Returns to home Earth: Chandrayaan-3 Propulsion Module moved from Lunar orbit to Earth's orbit", "ISRO: " + PM,
            "BACK TO EARTH ORBIT",
            ["In another unique experiment, like the hop experiment on the Vikram Lander, the Propulsion Module (PM) of Chandrayaan-3 "
             "was moved from an orbit around Moon to an orbit around Earth."],
            "was moved from an orbit around Moon to an orbit around Earth"))

# ================================================================ 6 WHAT NEXT
b.look(search="Chandrayaan-3 lander clean room", **HALL)
B("puzzle", "ఇప్పుడు ముక్కలన్నీ కలపండి. దిగాం, లేచాం, తిరిగొచ్చాం. తర్వాత ఏంటి?",
  "Ippudu mukkalanni kalapandi. Dhigaam, lechaam, thirigochaam. Tharvaatha enti?", 6, [
    P("LVM3 M4 Chandrayaan-3")])
B("ch4", "చంద్రయాన్ ఫోర్. చంద్రుడి మట్టిని తవ్వి, డబ్బాలో పెట్టి, భూమికి తేవాలి.",
  "Chandrayaan four. Chandrudi mattini thavvi, dabbaalo petti, bhoomiki thevaali.", 6, [
    S("a robotic arm on a gold-foil lander scooping grey lunar soil into a small steel container", "digging up the Moon",
      "a metal scoop, soil trickling, a steel canister", label="CHANDRAYAAN-4", **VAC)])
B("half", "తెచ్చేది అర లీటర్ మట్టి. ఒక చిన్న వాటర్ బాటిల్ అంత!",
  "Thechedhi ara litre matti. Oka chinna water bottle antha!", 6, [
    S("a clear half-litre bottle filled with grey Moon-like dust under a spotlight", "half a litre of the Moon",
      "fine grey dust, glass reflections", people=NOBODY, setting="a dark laboratory table", label="500 ML")])
B("2104", "దానికి కేబినెట్ ఇచ్చింది రెండు వేల నూట నాలుగు కోట్లు.",
  "Dhaaniki cabinet ichindhi rendu vela noota naalugu kotlu.", 6,
  scene=doc("Cabinet gave approval for CHANDRAYAAN-4 Mission", "Press Information Bureau, Government of India: " + CH4, "Rs 2,104 CRORE",
            ["The total fund requirement for the technology demonstration mission \"Chandrayaan-4\" is Rs. 2104.06 Crore."],
            "Rs. 2104.06 Crore"))
B("2040", "అసలు టార్గెట్ ఇంకా పెద్దది. ట్వంటీ ఫార్టీ కల్లా ఒక ఇండియన్ చంద్రుడి మీద నడవాలి.",
  "Asalu target inkaa peddhadhi. Twenty forty kallaa oka Indian chandrudi meedha nadavaali.", 6, [
    S("a single fresh boot print in grey lunar dust beside a lander's foot", "the footprint still to come",
      "sharp ridges of a boot sole, long shadow", label="2040", **VAC)], reveal=True)
B("cost", "మంత్రి చెప్పిన లెక్క ప్రకారం, రష్యా మిషన్ ఖర్చు పదహారు వేల కోట్లు. మనది దాదాపు ఆరు వందల కోట్లు.",
  "Manthri cheppina lekka prakaaram, Russia mission kharchu padhahaaru vela kotlu. Manadhi dhaadhaapu aaru vandhala kotlu.", 6,
  scene=check("THE MINISTER'S FIGURES", ("Russia: Rs 16,000 crore", False, 1.2), ("India: about Rs 600 crore", True, 4.4)),
  search="Chandrayaan-3 lander")
B("answer", "మరి మనం ఎలా దిగాం? డబ్బుతో కాదు. ఓటమిని దాచకుండా, దాన్నే పాఠంగా మార్చుకుని.",
  "Mari manam elaa dhigaam? Dabbutho kaadhu. Otamini dhaachakundaa, dhaanne paatamgaa maarchukuni.", 6, [
    S("an engineer's hand placing a small burnt piece of gold foil beside a new lander model", "the lesson kept on the desk",
      "crumpled foil, a shining model, handwritten notes")])
B("open", "ఒక్క ప్రశ్న మాత్రం మిగిలింది. విక్రమ్ కాళ్ళ దగ్గర్లో ఎక్కడో మంచు నిజంగా ఉందా?",
  "Okka prashna maathram migilindhi. Vikram kaalla dhaggarlo ekkado manchu nijamgaa undhaa?", 6, [
    S(LANDER + " beside a black shadowed crater, a faint blue shimmer deep inside", "the question left behind",
      "blue glint in the dark, a long shadow", **VAC)])
B("night", "ఈ రాత్రి చంద్రుడిని చూడండి. అక్కడ చీకట్లో మన విక్రమ్ నిలబడే ఉంది.",
  "Ee raathri chandrudini choodandi. Akkada cheekatlo mana Vikram nilabade undhi.", 6, [
    S("a grandfather and a child on a village terrace looking up at a bright full Moon", "looking up at Vikram's home",
      "a cot, a steel tumbler, palm trees", people="a Telugu grandfather in a white dhoti and a small girl, seen from behind",
      setting="a flat terrace of a village house in Andhra", weather="clear calm night", light="bright moonlight",
      grade="deep blue night with silver moonlight", clip=(
          "a grandfather and a small girl sit on a village terrace under a bright full Moon.",
          "the girl slowly raises her hand and points at the Moon as a light breeze moves the palms.",
          "the camera rises past them until the Moon fills the sky.",
          "slow crane up", "gentle natural movement, light breeze", "crickets, a soft flute note"))])
B("sub", "ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 6, [F("moon", "Full moon")])

# ================================================================ more beats, placed after an existing one
I = b.insert
b.look(search="Chandrayaan-3 lander", **VAC)
I("howwe", "sixfour", "అప్పటికి అయిదేళ్లలో ఆరు దేశాల ల్యాండర్లు ట్రై చేస్తే, నాలుగు నేలకి గుద్దుకున్నాయి.".replace("ఆరు దేశాల ల్యాండర్లు ట్రై చేస్తే", "ఆరు ల్యాండర్లు ట్రై చేస్తే"),
  "Appatiki ayidhellalo aaru landerlu try chesthe, naalugu nelaki guddhukunnaayi.", [
    F("moon", "Full moon")])
I("back", "c2go", "చంద్రయాన్ టూ బాగానే వెళ్ళింది. ముప్పై కిలోమీటర్ల నుంచి రెండు కిలోమీటర్ల దాకా అంతా ఓకే.",
  "Chandrayaan two baagaane vellindhi. Muppai kilometerla nunchi rendu kilometerla dhaakaa anthaa okay.", [
    P("GSLV Mk III M1 vehicle at the Second Launch Pad")])
I("engines", "valve", "ఒక చిన్న వాల్వ్ సరిగ్గా పనిచేయలేదు. లెక్క తప్పింది.",
  "Oka chinna valve sariggaa panicheyaledhu. Lekka thappindhi.", [
    S("a small metal fuel valve with thin pipes under a gold-foil spacecraft, one drop of frost on it", "one small valve misbehaves",
      "steel pipes, tiny bolts, gold foil", "macro close-up, 100 mm lens")])
I("errors", "waitcode", "దాన్ని ఆ స్టేజ్ అయ్యాకే సరిచేయాలని కోడ్‌లో రాసి ఉంది. అప్పటికే ఆలస్యం అయిపోయింది.",
  "Dhaanni aa stage ayyaake saricheyaalani code lo raasi undhi. Appatike aalasyam ayipoyindhi.", [
    P("GSLV Mk III M1, Chandrayaan-2 Pragyan rover mounted on the ramp of Vikram lander")])
I("alone", "sims", "ఇస్రో ఈ నిజాలని చంద్రుడి మీదకి వెళ్ళి తెలుసుకోలేదు. ఏళ్ళ తరబడి కంప్యూటర్‌లో మళ్ళీ మళ్ళీ కూల్చి చూసింది.",
  "ISRO ee nijaalani chandrudi meedhaki velli thelusukoledhu. Ella tharabadi computer lo malli malli koolchi choosindhi.", [
    S("a wall of old computer monitors each showing the same lander crashing in a different way", "the crash is replayed again and again",
      "blue screens, a tired engineer's shoulder, tea cups", **NIGHT)])
I("fbd", "enemy", "ఓడిపోయిన టీమే మళ్ళీ కూర్చుంది. ఈసారి తమ డిజైన్‌కి తామే శత్రువులయ్యారు.",
  "Odipoyina teame malli koorchundhi. Eesaari thama design ki thaame sathruvulayyaaru.", [
    S("a long meeting table seen from above, engineers leaning over a big lander drawing with red pens", "the team attacks its own design",
      "red circles on paper, coffee stains, rolled drawings", "top-down, 35 mm lens", **HALL)])
I("area", "3900", "ఆ స్థలాన్ని మూడు వేల తొమ్మిది వందల గళ్ళుగా కోశారు. ఒక్కో గడి ఎంత సేఫో ముందే లెక్కేశారు.",
  "Aa sthalaanni moodu vela thommidhi vandhala gallugaa kosaaru. Okko gadi entha safe o mundhe lekkesaaru.", [
    S("a chessboard-like glowing grid laid over grey lunar craters, some squares green and some red", "the landing zone becomes a grid",
      "thin light lines, green and red squares, craters", "top-down aerial view, 50 mm lens")], callout="3,900", callout_sub="గళ్ళు")
I("ldv", "alt2", "ఎత్తు కొలవడానికి ఒకటి కాదు, రెండు యంత్రాలు. ఒకటి లేజర్, ఇంకోటి మైక్రోవేవ్.",
  "Eththu kolavadaaniki okati kaadhu, rendu yanthraalu. Okati laser, inkoti microwave.", [
    P("Chandrayaan-3 lander in clean-room")])
I("alt2", "japan", "ఇది ఎంత ముఖ్యమో జపాన్ ల్యాండర్‌ని అడగండి. అదే ఏడాది ఏప్రిల్‌లో దానికి చుక్కలు కనిపించాయి.",
  "Idhi entha mukhyamo Japan lander ni adagandi. Adhe edaadhi April lo dhaaniki chukkalu kanipinchaayi.", [
    S("a small white private lunar lander crossing over the sharp rim of a huge deep crater", "the ground suddenly drops away",
      "a sheer crater wall, black depth, tiny white craft")])
I("japan", "japan2", "ఒక గోతి అంచు దాటగానే ఎత్తు మూడు కిలోమీటర్లు పెరిగింది. కంప్యూటర్ అది నమ్మలేదు.",
  "Oka gothi anchu dhaatagaane eththu moodu kilometerlu perigindhi. Computer adhi nammaledhu.", 
  scene=doc("Software problem blamed for ispace lunar lander crash", "SpaceNews: " + ISPACE, "FOOLED BY A CRATER RIM",
            ["the onboard computer disregarded altitude information from a laser rangefinder on the lander as it passed over a crater rim, "
             "leading the lander to conclude it was on the surface when it was still five kilometers above it."],
            "it was still five kilometers above it"), search="Hakuto-R lunar lander")
I("japan2", "japan3", "నేల దగ్గరే ఉందనుకుని నెమ్మదిగా దిగింది. కానీ నేల ఇంకా అయిదు కిలోమీటర్ల కింద ఉంది. ఇంధనం అయిపోయింది, కుప్పకూలింది.",
  "Nela dhaggare undhanukuni nemmadhigaa dhigindhi. Kaani nela inkaa ayidhu kilometerla kindha undhi. Indhanam ayipoyindhi, kuppakoolindhi.", [
    S("a small white lunar lander hanging high above a crater floor, its engines going dark", "the fuel runs out",
      "engine glow fading, the crater floor far below")])
I("50t", "ready", "ఇలా నాలుగేళ్లు. ఒక్క ల్యాండింగ్ కోసం వెయ్యి రకాల ఓటముల్ని ముందే చూసేశారు.".replace("వెయ్యి రకాల ఓటముల్ని", "ఎన్నో రకాల ఓటముల్ని"),
  "Ilaa naalugellu. Okka landing kosam enno rakaala otamulni mundhe choosesaaru.", [P("Chandrayaan-3 Integrated Module going through Dynamic Testing")])
I("launch", "slingq", "మన రాకెట్ చిన్నది. నేరుగా చంద్రుడి దాకా విసిరేంత బలం దానికి లేదు.",
  "Mana rocket chinnadhi. Nerugaa chandrudi dhaakaa visirentha balam dhaaniki ledhu.", [
    F("rocket launch", "LVM3 M4 Chandrayaan-3 Launch vehicle at the Second Launch Pad")])
I("slingq", "sling", "అందుకే ఒడిసెలలా తిప్పారు. ప్రతి చుట్టుకీ కాస్త కాస్త ఎత్తు పెంచుతూ, చివరికి చంద్రుడి వైపు విసిరారు.",
  "Andhuke odiselalaa thippaaru. Prathi chuttuki kaastha kaastha eththu penchuthoo, chivariki chandrudi vaipu visiraaru.", [
    P("Chandrayaan-3 Integrated Module"), F("satellite orbit", "The Earth from the Moon LROC192", cue="చుట్టుకీ")])
I("passed", "2eng", "తర్వాత మూడు నిమిషాలు రెండు ఇంజన్లే. ఎనిమిది వందల యాభై మీటర్ల దగ్గర గాల్లో ఆగింది.".replace("గాల్లో ఆగింది", "అలా నిలబడింది"),
  "Tharvaatha moodu nimishaalu rendu enginele. Enimidhi vandhala yaabhai meterla dhaggara alaa nilabadindhi.", [
    S(LANDER + " hovering upright high over a wide plain of craters", "the lander stops in mid-descent",
      "two engines faintly glowing, long shadows on hills")])
I("2eng", "compare", "కెమెరాతో ఫోటోలు తీసి, తన దగ్గరున్న మ్యాప్‌తో పోల్చుకుంది. కరెక్ట్ చోటుకే వచ్చిందా అని!",
  "Camera tho photolu theesi, thana dhaggarunna map tho polchukundhi. Correct chotuke vachindhaa ani!", None,
  check("VIKRAM ASKS ITSELF", ("Right place?", True, 0.8), ("Matches my map?", True, 2.4), ("Safe to land?", False, 4.2)),
  search="Chandrayaan-3 lunar surface lander camera")
I("hover", "150", "నూట యాభై మీటర్లు. కింద చోటు బాగోలేదని విక్రమ్‌కి అర్థమైంది.",
  "Noota yaabhai meterlu. Kindha chotu baagoledhani Vikram ki arthamaindhi.", [
    S("a lander's-eye view of a rough patch of Moon with boulders and a pit straight below", "not safe to land here",
      "red-lit boulders, a deep pit, the lander's shadow", "top-down, 35 mm lens", label="NOT SAFE", te="ఇక్కడ దిగకూడదు")], reveal=True)
I("150", "shift", "ఎవ్వరూ చెప్పలేదు. తనంతట తనే పక్కకి జరిగింది.", "Evvaroo cheppaledhu. Thananthata thane pakkaki jarigindhi.", [
    S(LANDER + " sliding sideways low over boulders towards a smooth patch", "it moves aside by itself",
      "side thrusters puffing, smooth grey patch ahead")])
I("touch", "soft", "కాళ్ళు నేలని తాకగానే ఇంజన్లు ఆగిపోయాయి. వేగం సెకనుకి రెండు మీటర్ల కంటే తక్కువే.",
  "Kaallu nelani thaakagaane enginelu aagipoyaayi. Vegam second ki rendu meterla kante thakkuve.", [
    P("Vikram lander stereo")])
I("soft", "softcmp", "అంటే మీరు మెట్ల మీద నుంచి దిగినంత మెత్తగా!".replace("మెట్ల మీద నుంచి", "ఒక మెట్టు"),
  "Ante meeru oka mettu dhiginantha meththagaa!", [
    S("a round lander foot resting in soft grey dust with only a shallow print", "a perfectly gentle landing",
      "a thin ring of dust, crinkled gold foil", "extreme close-up at ground level, 85 mm lens")])
I("clock", "sun", "అందుకే సూర్యుడు ఉదయించగానే దిగింది. ఒక్క గంట పగలు కూడా వేస్ట్ కాకూడదని.",
  "Andhuke sooryudu udhayinchagaane dhigindhi. Okka ganta pagalu kooda waste kaakoodadhani.", [
    S("the first sunlight touching the solar panels of a gold-foil lander on the Moon", "sunrise on the lander",
      "glittering panel cells, a long shadow"), F("moon surface", "Moon south pole", cue="పగలు")])
I("ramp", "rwatch", "ప్రజ్ఞాన్ నేరుగా భూమితో మాట్లాడలేదు. విక్రమ్‌కి చెప్తే, విక్రమ్ మనకి చెప్తుంది.",
  "Pragyan nerugaa bhoomitho maatlaadaledhu. Vikram ki chepthe, Vikram manaki chepthundhi.", [
    S(ROVER + " facing the tall gold lander across a few metres of grey dust", "the rover talks only to the lander",
      "small antennas on both, long black shadows, black sky")])
I("rwatch", "c2link", "ఓడిపోయిన చంద్రయాన్ టూ గుర్తుందా? దాని ఆర్బిటర్ మాత్రం బతికే ఉంది. అదే ఇప్పుడు పైనుంచి తమ్ముడికి బ్యాకప్ లింక్!",
  "Odipoyina Chandrayaan two gurthundhaa? Dhaani orbiter maathram bathike undhi. Adhe ippudu painunchi thammudiki backup link!", [
    S("a box-shaped gold orbiter with one solar wing gliding over the Moon, a small lander glinting far below",
      "the old mission helps the new one", "solar wing, gold foil, a tiny glint on the surface")])
I("23sp", "sun31", "ఒక్కో చోట ఇరవై నిమిషాల నుంచి మూడు గంటల దాకా. మొత్తం ముప్పై ఒక్క గంటల టెస్ట్.",
  "Okko chota iravai nimishaala nunchi moodu gantala dhaakaa. Motham muppai okka gantala test.", [
    S(ROVER + " stopped with its nose close to a grey boulder", "a slow test, up to three hours at one spot",
      "wheel tracks behind it, fine dust on gold foil, long shadow")])
I("magma", "magma2", "అది చల్లారేటప్పుడు తేలికైన తెల్ల రాయి పైకి వచ్చి గడ్డకట్టింది. అదే ఇప్పుడు మనం చూసే తెల్ల చంద్రుడు.",
  "Adhi challaaretappudu thelikaina thella raayi paiki vachi gaddakattindhi. Adhe ippudu manam choose thella chandrudu.", [
    F("moon", "Full moon"), S("the young Moon half covered by a pale solid crust over a glowing orange ocean of melted rock", "white rock floats up and hardens",
      "cracks of orange light between pale plates, steam-free black space", cue="రాయి")])
I("82", "1m", "ఇంకా వింత ఏంటంటే, ఒక్క మీటర్ పక్కకి జరిగితే ఇరవై మూడు డిగ్రీలు చల్లగా ఉంటుంది.",
  "Inkaa vintha entante, okka meter pakkaki jarigithe iravai moodu degreelu challagaa untundhi.", [
    S("a patch of grey Moon soil, one side in hard sunlight and one metre away in deep black shadow", "warm here, cold one step away",
      "a sharp straight line between light and shadow, tiny stones, fine dust")])
I("ice", "icemodel", "ఇది ఇంకా లెక్క మాత్రమే, ఎవరూ మంచుని చూడలేదు. కానీ వెతకాల్సిన చోటు తెలిసింది.",
  "Idhi inkaa lekka maathrame, evaroo manchuni choodaledhu. Kaani vethakaalsina chotu thelisindhi.", [
    P("Moon south pole Lunar Reconnaissance Orbiter")])
I("why", "sample", "ఎందుకంటే మట్టి తీసుకుని ఇంటికి రావాలంటే, ముందు అక్కడి నుంచి లేవడం రావాలి.",
  "Endhukante matti theesukuni intiki raavaalante, mundhu akkadi nunchi levadam raavaali.", [
    S("a small ascent rocket stage rising from a lander on the Moon towards a tiny blue Earth", "the way back home",
      "a faint engine glow, blue Earth, black sky")])
I("8try", "8cmp", "అంటే హైదరాబాద్‌లో నిలబడి, వరంగల్ దారిలో వంద కిలోమీటర్ల అవతల ఉన్న బిస్కెట్‌ని టార్చ్‌తో వెతికినట్టు.",
  "Ante Hyderabad lo nilabadi, Warangal dhaarilo vandha kilometerla avathala unna biscuit ni torch tho vethikinattu.",
  scene=geomap([([78.4867, 17.385], "Hyderabad", 0.4), ([79.5941, 17.9689], "Warangal", 2.2)],
               [([78.4867, 17.385], [79.5941, 17.9689], 1.2)]))
I("pm", "pm100", "దాంట్లో వంద కిలోలకి పైగా ఇంధనం మిగిలిపోయింది. వేస్ట్ చేయకుండా ఒక కొత్త ఎక్స్‌పెరిమెంట్ చేశారు.",
  "Dhaantlo vandha kilolaki paigaa indhanam migilipoyindhi. Waste cheyakundaa oka kottha experiment chesaaru.", [
    F("satellite orbit", "The Earth from the Moon LROC192"), P("Chandrayaan-3 lander in clean-room 04", cue="ఎక్స్‌పెరిమెంట్")])
I("pm100", "pmfly", "నాలుగు సార్లు చంద్రుడి పక్కనుంచి దూసుకెళ్ళి, నవంబర్‌లో భూమి దగ్గరికి చేరింది.",
  "Naalugu saarlu chandrudi pakkanunchi dhoosukelli, November lo bhoomi dhaggariki cherindhi.", [
    F("earth from space", "The Earth from the Moon LROC192"), S("a gold boxy spacecraft with one solar wing flying from the Moon towards a blue Earth",
      "the carrier comes home", "blue Earth growing, solar wing glinting", cue="భూమి")])
I("ch4", "arm", "అందుకే ఆ రోబో చేయి. తవ్వడం, మూత పెట్టడం, అందించడం... అన్నీ ఒకే మోటార్‌తో.",
  "Andhuke aa robo cheyi. Thavvadam, mootha pettadam, andhinchadam... anni oke motor tho.", [
    S("a jointed metal robot arm with a scoop closing the lid of a small steel container on a test bed", "one motor does every job",
      "silver joints, white silica beads, a steel lid", **HALL)])
I("2040", "boy", "ఆ ఇండియన్ ఇప్పుడు ఏ స్కూల్లోనో, ఏ బెంచీ మీదో కూర్చుని ఉండొచ్చు.",
  "Aa Indian ippudu e school lono, e benchee meedho koorchuni undochu.", [
    S("a small Indian girl in a school uniform drawing a rocket on a slate at a wooden bench", "the one who may walk there", "chalk dust, a steel lunch box, plaits with ribbons",
      people="one Indian schoolgirl about ten, seen from behind", setting="a simple village school classroom in Andhra", weather="warm morning", light="soft window light")])
I("answer", "answer2", "గెలుపు గురించి కాదు, తప్పుల గురించి ఆలోచించిన వాళ్ళే చంద్రుడిని గెలిచారు.",
  "Gelupu gurinchi kaadhu, thappula gurinchi aalochinchina vaalle chandrudini gelichaaru.", [P("Chandrayaan-3, LVM3 M4 lifting off")])
b.add("slingq", P("Chandrayaan-3, LVM3 M4 lifting off"))
b.add("2019", P("Chandrayaan-2 Vikram lander"))
b.add("23", P("Chandrayaan-3 Lander"))
b.add("sleep", P("Moon south pole"))
b.add("legs", P("Chandrayaan-3 lander in clean-room"))
b.add("isitover", F("stars night sky", "Full moon"))
b.add("lunaT", F("india crowd city", "Crowd of people on Bandra station platforms"))
b.add("cheer", F("fireworks india", "Diwali fireworks India"))
b.add("noreply", F("moon", "Full moon"))

C = b.claim
claims = [
    C("Chandrayaan-2's Vikram was nominal down to 2.1 km altitude, then contact was lost (7 September 2019 IST).", "silent 2019 lost back c2go", "fact",
      [PLANET, VIKRAM2], "Vikram's descent was nominal until an altitude of 2.1 kilometers, and communications were lost shortly thereafter."),
    C("Last telemetry: about 60 m/s vertical speed about 1 km from the site.", "1km lost", "fact", [PLANET, SCIAM, NYU],
      "a horizontal speed of about 48 meters per second and a vertical speed of about 60 meters per second, just over 1 kilometer from the landing site"),
    C("Luna 25 hit the Moon on 19 August 2023, about 400 km short of its target, leaving a crater about 10 m wide.",
      "luna howwe sixfour lunaagain 400km lunaT", "fact", [LUNA, LUNA2, SCIAM],
      "The new crater is about 10 meters in diameter ... about 400 kilometers short of Luna 25's intended landing point"),
    C("ISRO chose a failure-based design for Chandrayaan-3.", "failplan fbd enemy quote ready answer answer2", "fact", [DH, NYU, SCIAM],
      "Instead of doing a success-based design like the Chandrayaan-2, we opted for a failure-based design in Chandrayaan-3."),
    C("Shanmuga Subramanian spotted Vikram's debris as a single bright pixel; the LROC team confirmed it.", "search shan pixel nasaok", "fact",
      [VIKRAM2, SHAN], "Shanmuga Subramanian contacted the LRO project with a positive identification of debris."),
    C("Chandrayaan-2's engines gave slightly more thrust than expected, errors piled up, and software limited how fast it could turn.",
      "engines valve errors waitcode turn spot windows alone sims hold", "fact", [NYU, SCIAM, DH],
      "software constraints on rotation rates, stepper motors that couldn't respond quickly enough to commands, and differential thrust between multiple engines"),
    C("21 subsystems were improved, with helicopter and crane tests, a laser Doppler velocimeter, more fuel and legs for 3 m/s.",
      "21 fuel legs ldv tests", "fact", [SCIAM, ISRO, DH], "There were improvements to 21 subsystems for Chandrayaan-3."),
    C("The landing zone was 4 km x 2.5 km, 40 times larger than Chandrayaan-2's 500 m x 500 m.", "area 3900 spot", "fact", [DH, SCIAM, NYU, ISRO],
      "Feeding the coordinates of an area that is 40 times larger than the landing zone of Chandrayaan-2"),
    C("ISRO's highland soil simulant was made from anorthosite of the Sittampundi complex, Namakkal; about 50 tonnes were powdered and sent.",
      "soilq namakkal rock 50t samerock", "fact", [SIM, SIMDC, SIMET],
      "about 50 tonnes of 'Anorthosite' rock mined from Sitthampoondi-Kunnamalai village in Namakkal district"),
    C("Simulant from the US cost about 150 USD (about Rs 10,000 in 2019) a kilo; the test facility needed at least 60-70 tonnes.", "price", "fact",
      [SIMET, SIM], "the simulated Lunar Terrain Test Facility (LTTF) required at least 60-70 tonnes"),
    C("Launched 14 July 2023 on LVM3 from Sriharikota; landed 40 days later, 23 August.", "launch 40d 23", "fact", [ISROLOG, PM, SCIAM],
      "The launch is scheduled for July 14, 2023, at 14:35 Hrs. IST from the Second Launch Pad, SDSC-SHAR, Sriharikota."),
    C("The descent took about 19 minutes and was fully autonomous; signals take about three seconds to go and return.", "23 auto own hover compare 150 shift", "fact",
      [SCIAM, ISRO], "Chandrayaan-3's entire lunar descent had to be fully autonomous."),
    C("Braking began at 30 km at about 1.7 km/s; four engines burned about 12 minutes and cut some 80% of the speed by 7 km; then a 10-second "
      "attitude hold, the phase where Chandrayaan-2 faltered.", "speed hydvij brake hold passed 2eng", "fact", [SCIAM, ISRO, BBC],
      "It was during the attitude hold phase that Chandrayaan-2 faltered."),
    C("Vikram landed at 18:04 IST on 23 August 2023; India is the fourth country to land and the first near the south pole.", "touch first cheer", "fact",
      [APXS, "https://pib.gov.in/PressReleasePage.aspx?PRID=2047363", BBC], "India became the fourth country to land on the moon and the first to reach its southern polar region"),
    C("Vikram and Pragyan were built to work for one lunar day (about 14 Earth days).", "promise clock sun 14 done", "fact", [PM, SCIAM],
      "The scientific instruments in Lander and Rover were operated continuously for 1 lunar day as per the defined mission life."),
    C("The 26 kg Pragyan rover travelled about 103 metres in ten days.", "ramp walk", "fact", [APXS, ISRO, BBC],
      "explored the near-by area by traversing about 103 meters over the next ten days"),
    C("LIBS confirmed sulphur near the south pole, which orbiters could not do.", "sulphur sulph2", "fact", [LIBS, NATURE],
      "These in-situ measurements confirm the presence of Sulphur (S) in the region unambiguously"),
    C("23 APXS measurements show uniform ferroan anorthosite, supporting the lunar magma ocean hypothesis.",
      "23sp sun31 magma2 samerock float magma nature ice2", "fact", [NATURE, APXS, MOONF],
      "primarily composed of ferroan anorthosite (FAN), a product of the lunar magma ocean (LMO) crystallization"),
    C("ChaSTE measured a peak surface temperature of 355 K (82 C) against an expected 330 K (57 C), because of a 6 degree sunward slope.",
      "temp 82 1m slope ice2", "fact", [CHASTE, ISRO], "The surface peak temperature of 355 K from ChaSTE is higher than expected(330 K) owing to its "
      "deployment on a sunward illuminated local slope region of 6°."),
    C("Poleward slopes steeper than about 14 degrees could harbour water ice (a model result, not a discovery).", "ice icemodel open", "fact", [CHASTE, MOONF],
      "larger poleward facing slopes(>14°) at high latitudes can harbour water-ice"),
    C("The hop: Vikram rose about 40 cm and landed 30-40 cm away; put to sleep on 4 September 2023.", "crazy 40 why sample sleep", "fact", [AIR, SCROLL, NYU],
      "Vikram Lander fired the engines, elevated itself by about 40 cm as expected, and landed safely at a distance of 30- 40 cm away."),
    C("ISRO tried to contact the lander and rover from 22 September 2023; no signal came.", "noreply isitover", "fact", [ISROLOG, NOSIG, NOSIG2],
      "As of now, no signals have been received from them. Efforts to establish contact will continue"),
    C("On 12 December 2023 NASA's LRO, 100 km away, got a laser return from the 5 cm retroreflector on Vikram, on the eighth try; it needs no power "
      "and can last for decades.", "teaseA lra mirror dec12 8try 8cmp ping decades", "fact", [LASER, LRA],
      "It took the altimeter eight tries to contact Vikram's retroreflector."),
    C("The propulsion module was moved from lunar orbit to Earth orbit.", "pm pm100 pmfly both puzzle", "fact", [PM, SCIAM],
      "was moved from an orbit around Moon to an orbit around Earth"),
    C("On 9 December 2026 ISRO's Chandrayaan-4 sample arm demonstration was reported; about 500-600 cubic centimetres of soil are planned; the "
      "Cabinet approved Rs 2,104.06 crore and an Indian Moon landing is planned by 2040.", "news ch4 arm half 2104 2040", "fact", [CH4, IDN],
      "The total fund requirement for the technology demonstration mission \"Chandrayaan-4\" is Rs. 2104.06 Crore."),
    C("Chandrayaan-3 used a laser and a microwave altimeter; ispace's lander rejected a correct 3 km altitude jump in April 2023, ran out of fuel "
      "and crashed.", "ldv alt2 japan japan2 japan3", "fact", [SCIAM, ISPACE, ISRO],
      "Chandrayaan-3 relied on two altimeters, one using lasers and the other using microwaves."),
    C("The legs' sensors shut the engines; touchdown was below 2 m/s.", "soft softcmp", "fact", [SCIAM, ISRO],
      "The touchdown was smooth; the vertical velocity was notably less than even the nominal upper bound of 2 meters per second"),
    C("The rover talks only to the lander; the Chandrayaan-2 orbiter is a contingency link.", "rwatch c2link", "fact", [ISRO, BBC],
      "Rover: Communicates only with Lander. ... Chandrayaan-2 Orbiter is also planned for contingency link."),
    C("ISRO raises the orbit in steps on an existing rocket instead of building a more powerful one.", "slingq sling", "fact", [NYU, PM],
      "using existing rockets with efficient orbital maneuvering rather than building more powerful launch vehicles"),
    C("The minister's figures: Russia's mission Rs 16,000 crore, Chandrayaan-3 about Rs 600 crore.", "cost", "fact", [COST, COST2],
      "The Russian moon mission, that was unsuccessful, cost Rs.16,000 crore, and our (Chandrayaan-3) mission cost just around Rs.600 crore."),
]
K = b.keys
b.write("chandrayaan3", {
    "topic": "Chandrayaan-3: the plan for failure, the hop and the lander that still answers",
    "category": "space",
    "angle": "India landed four days after Russia crashed because ISRO designed for failure; Namakkal's Moon soil, the ocean of fire, the secret "
             "hop, and a dead lander that still answers NASA's laser",
    "title": "రష్యా కూలిపోయింది... మనం ఎలా దిగాం?! | Chandrayaan-3 Untold Story",
    "thumbnail_text": "రష్యా కూలింది|మనం దిగాం!",
    "thumbnail_visual": "a gold-foil Indian lunar lander standing proudly on the grey Moon in hard sunlight, behind it a fresh smoking-hot crater with "
                        "scattered silver wreckage, a small blue Earth in the black sky, one thin green laser beam from space touching the lander",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "చనిపోయినా|జవాబిస్తోంది!", "visual": "a dark frozen gold-foil lander in the lunar night, a brilliant green laser beam from space hitting "
                                             "a tiny mirror on its top and bouncing back, black hills"},
        {"text": "చంద్రుడి మీద|నిప్పుల సముద్రం!", "visual": "the young Moon covered by a glowing orange ocean of molten rock, white crust plates floating, "
                                                  "a tiny gold rover silhouette on the edge"}],
    "thumbnail_design": {
        "subject": "close-up photograph of an Indian lunar lander, a boxy four-legged spacecraft wrapped in crinkled bright gold foil with dark solar panels "
                   "on its sides, four landing legs with round feet, engine nozzles underneath, one hard white sunlight from the left, sharp foil texture, "
                   "the whole lander inside the frame with empty space on every side, plain smooth black background with nothing else in it",
        "scene": "real wide-angle photograph of the grey cratered surface of the Moon near the south pole under a black sky, in the middle a fresh dark "
                 "crater with scattered torn silver metal wreckage of a crashed spacecraft, long razor-sharp shadows, a small bright blue Earth high in the "
                 "sky at the centre, low rounded hills, empty black sky at the upper right, low camera, deep focus",
        "big": [["CHANDRAYAAN", "white"], [" 3", "yellow"]], "label": "రష్యా FAIL! మనం ఎలా దిగాం?", "tag": "ISRO  |  23 AUG 2023",
        "chips": [["19", "MINUTES OF TERROR"], ["4", "DAYS AFTER RUSSIA"]], "glow": [230, 190, 110],
        "photos": [{"search": "Vikram lander on lunar surface taken by Pragyan rover", "title_has": "Image of Vikram lander on lunar surface", "caption": "REAL: VIKRAM ON MOON"},
                   {"search": "LVM3 M4 Chandrayaan-3", "title_has": "lifting off from SDSC SHAR", "caption": "REAL: 14 JULY 2023"}]},
    "description": [
        "చంద్రయాన్ టూ కూలిపోయిన రాత్రి నుంచి చంద్రయాన్ త్రీ దిగిన సాయంత్రం దాకా: ఇస్రో ఓటమికే ప్లాన్ ఎందుకు వేసింది, రష్యా లూనా ట్వంటీ ఫైవ్ నాలుగు రోజుల "
        "ముందే ఎలా కూలిపోయింది, తమిళనాడు నామక్కల్ రాయి చంద్రుడి మట్టిగా ఎలా మారింది.",
        "ప్రజ్ఞాన్ కనిపెట్టిన సల్ఫర్, చంద్రుడి మీద ఒకప్పటి నిప్పుల సముద్రానికి ప్రూఫ్, విక్రమ్ చేసిన చిన్న జంప్, నిద్రపోయిన విక్రమ్ నాసా లేజర్‌కి ఇచ్చిన జవాబు, "
        "చంద్రయాన్ ఫోర్ ప్లాన్: అన్నీ ఇస్రో, నాసా, నేచర్ జర్నల్ ఆధారాలతో.",
        "How Chandrayaan-3 landed near the Moon's south pole on 23 August 2023, four days after Russia's Luna 25 crashed: ISRO's failure-based design, the "
        "Namakkal anorthosite Moon soil, the 19-minute autonomous descent, sulphur and the lunar magma ocean, the 40 cm hop, NASA's laser ping of the "
        "silent Vikram lander, and Chandrayaan-4's plan to bring lunar soil home. Main sources: ISRO; NASA LRO; Nature (2024) APXS paper; Communications "
        "Earth & Environment (2025) ChaSTE paper; Scientific American; Press Information Bureau."],
    "tags": ["Chandrayaan 3", "Chandrayaan-3 Telugu", "ISRO Telugu", "Vikram lander", "Pragyan rover", "Luna 25 crash", "Chandrayaan 2 failure",
             "Chandrayaan 4", "Moon south pole", "Lunar magma ocean", "Vikram hop experiment", "NASA laser Vikram", "Space Telugu", "Telugu documentary",
             "Telugu facts"],
    "chapters": ["చివరి రెండు కిలోమీటర్లు", "ఓటమి రాత్రి", "ఓటమికే ప్లాన్", "పంతొమ్మిది నిమిషాలు", "పద్నాలుగు రోజుల రేస్", "చనిపోయాక వచ్చిన జవాబు", "తర్వాత ఏంటి?"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Chandrayaan-3 details - ISRO", ISRO), ("Laser instrument on LRO pings Indian Moon lander - NASA", LASER),
        ("Luna 25 impact crater - NASA", LUNA), ("Vikram impact site - LROC, Arizona State University", VIKRAM2),
        ("APXS elemental abundance at lunar high latitude - Nature (2024)", NATURE), ("ChaSTE temperatures - Communications Earth & Environment", CHASTE),
        ("Chandrayaan-3 makes historic touchdown - Scientific American", SCIAM), ("Failure lessons, S. Somanath - NYU Tandon", NYU),
        ("Failure-based design - Deccan Herald", DH), ("LSS-ISAC-1 lunar soil simulant - Icarus (2021)", SIM),
        ("Propulsion Module returns - ISRO", PM), ("Cabinet approves Chandrayaan-4 - PIB", CH4)]],
    "comment": "చంద్రుడి సౌత్ పోల్ దగ్గర మంచు నిజంగా ఉందని మీరు నమ్ముతున్నారా? కామెంట్‌లో చెప్పండి.",
    "music": "warm_mystery_piano", "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["search"], "to": K["errors"], "title": "ఒక్క పిక్సెల్‌తో విక్రమ్ దొరికింది! | The Man Who Found Vikram"},
        {"from": K["soilq"], "to": K["50t"], "title": "చంద్రుడి మట్టి తమిళనాడులో?! | Moon Soil from Namakkal"},
        {"from": K["float"], "to": K["slope"], "title": "చంద్రుడి మీద నిప్పుల సముద్రం! | Moon's Magma Ocean"},
        {"from": K["noreply"], "to": K["decades"], "title": "చనిపోయిన విక్రమ్ జవాబిచ్చింది! | NASA Pings Vikram"}],
})
