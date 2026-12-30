"""Builds boards/queue/alien-planet-k2-18b.json (owner's own topic, pick 2026-12-30:own-5d986cc8; space).

    python research/build_alien-planet-k2-18b_board.py [queue_order]

ANGLE: a detective story about one gas that smells of the sea, and a lead scientist who asks everybody to doubt his own result.
It never says that life was found. Every source below was opened on 2026-12-30. Left out: "life confirmed in Sept 2026" (one weak site only),
seabirds that smell the gas (the pages could not be opened), Chicago as the team of the joint study (page gone).
Real people are only named: no AI likeness.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, doc, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="text, letters, numbers, logos, flags, watermarks, cartoon look, neon glow, light beams, famous faces, extra moons, spaceships with windows")
S, B, C = b.ai, b.beat, b.claim


def P(name, cue=""):
    """One exact, looked-at Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, n, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": n, "pick": 1}


def clip(t0, t1, t2, cam, phys, snd):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm="still")


# ---- photos (all looked at, 2026-12-30)
IMP, ILL, SYS, SPEC = "Esa-hubble-k2-18a impression.jpg", "Exoplanet K2-18 b (Illustration).jpg", "K2-18 system.jpg", "K2-18 b Mid-Infrared Transmission Spectrum.png"
W6, WARR, WSTR, WBLOOM, WBLUE, WGOLD = ("Six of the 18 James Webb Space Telescope mirror segments.jpg", "Final James Webb Space Telescope Mirrors Arrive at NASA.jpg",
    "James Webb Space Telescope Structure Poised for Mirror Assembly (23096804146).jpg", "James Webb Space Telescope Mirror Seen in Full Bloom (33433274343).jpg",
    "James Webb Space Telescope Mirror37.jpg", "James Webb Primary Mirror.jpg")
KFIELD, KNGC, KBACK, KCOMET = "20090408 Kepler mission.jpg", "329161main fullFFIHot300.png", "Backside of the Kepler space telescope.jpg", "Comet Siding Spring Passes Through K2's Field-of-View.jpg"
LEO = "2012-03-24 21-15-43-lion-5fov-9f-5s-iso640-72d-27o.jpg"
BALTIC, SWIRL, CHANNEL, BLACKSEA = ("Baltic blooms ESA21514635.jpeg", "A Swirl of a Day for Phytoplankton (154086).jpg", "Phytoplankton bloom in the English Channel.jpg",
    "2002 satellite picture of Phytoplankton bloom in the Black Sea.jpg")
SEA1, SEA2, DIAT, CELLS, FLASK = "001220-Gurdim-IMG 1100-2.jpg", "991119-Phytoplankton-IMG 6606.jpg", "Attheya longicornis.jpg", "CSIRO ScienceImage 4905 diatom.jpg", "Ballons de culture de phytoplancton (Ifremer 00576-68797 - 27517).jpg"
C67, C67T, C67E, C67J = ("Comet 67P on 19 September 2014 NavCam mosaic.jpg", "Comet 67P True color.jpg", "Rosetta view of comet 67P-Churyumov–Gerasimenko (eso2001c).jpg",
    "Rosetta NAVCAM comet 67P Site-J 20140921.jpg")
VZ1, VZ2, VZ4, VZ5, VZ7 = "Silver Gray-Vizag beach- India.jpg", "Vizag beach from Kailash giri.jpg", "Beaches of Vizag 14.jpg", "Beaches of Vizag 04.jpg", "Beaches of Vizag 05.jpg"
BELL, FIELD, ARRAY = "Susan Jocelyn Bell (Burnell), 1967.jpg", "Mullard Radio Astronomy Observatory - geograph.org.uk - 4991327.jpg", "The 4C Array at the Mullard Radio Astronomy Observatory - geograph.org.uk - 7189005.jpg"
EARTH, NEPT = "The Earth seen from Apollo 17.jpg", "Neptune Full.jpg"

# ---- sources
CAM, NASA23, CAT = "https://www.cam.ac.uk/stories/strongest-hints-of-biological-activity", "https://science.nasa.gov/missions/webb/webb-discovers-methane-carbon-dioxide-in-atmosphere-of-k2-18-b/", "https://science.nasa.gov/exoplanet-catalog/k2-18-b/"
BBC, NPR1, NPR2 = "https://www.bbc.com/news/articles/c39jj9vkr34o", "https://www.npr.org/2025/04/16/nx-s1-5364805/signs-life-alien-planet-biosignatures-exoplanet", "https://www.npr.org/2025/04/25/g-s1-62610/alien-life-astronomers-evidence-k2-18b"
PLAN, ASTRON, SCIAM = "https://www.planetary.org/articles/possible-sign-of-life-k2-18-b", "https://www.astronomy.com/science/k2-18-b-could-have-dimethyl-sulfide-in-its-air-but-is-it-a-sign-of-life/", "https://www.scientificamerican.com/article/what-is-dimethyl-sulfide-the-chemical-found-on-exoplanet-k2-18-b/"
WHEEL, SUN3, RETIRE = "https://www.nasa.gov/news-release/nasa-ends-attempts-to-fully-recover-kepler-spacecraft-potential-new-missions-considered/", "https://www.nasa.gov/image-article/keplers-second-light-how-k2-will-work/", "https://www.nasa.gov/news-release/nasa-retires-kepler-space-telescope-passes-planet-hunting-torch/"
K2PAPER, FOUND = "https://doi.org/10.48550/arXiv.1402.5163", "https://doi.org/10.48550/arXiv.1503.07866"
WFACT, WORB, ESAW, EXO, LY, LD = ("https://science.nasa.gov/mission/webb/fact-sheet/", "https://science.nasa.gov/mission/webb/orbit/", "https://esawebb.org/about/general/fact-sheet/",
    "https://science.nasa.gov/exoplanets/facts/", "https://science.nasa.gov/exoplanets/what-is-a-light-year/", "https://www.jpl.nasa.gov/news/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/")
MIT, UTM, PHYTO, TERR = ("https://news.mit.edu/2020/ocean-microbes-role-climate-effects-0423", "https://utmsi.utexas.edu/science-and-the-sea/radio-program/smelly-seas/",
    "https://earthobservatory.nasa.gov/features/Phytoplankton", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12449544/")
IOA, DH = "https://www.ast.cam.ac.uk/people/nikku.madhusudhan", "https://www.deccanherald.com/amp/story/science%2Fspace%2Fnasa-james-webb-space-telescope-extraterrestrial-life-planet-k218b-space-science-news-astronomy-news-2684535"
WELB, LUQ, SCHM, TAYL, PICA, HU = ("https://www.nature.com/articles/s41550-025-02730-4", "https://doi.org/10.48550/arXiv.2505.13407", "https://doi.org/10.48550/arXiv.2501.18477",
    "https://doi.org/10.48550/arXiv.2504.15916", "https://doi.org/10.48550/arXiv.2505.10539", "https://doi.org/10.48550/arXiv.2507.12622")
DTE = "https://www.downtoearth.org.in/science-technology/scientists-found-a-potential-sign-of-life-on-a-distant-planet-an-astronomer-explains-why-many-are-still-skeptical"
ESAF = "https://www.esa.int/Science_Exploration/Space_Science/Webb/Webb_factsheet"
PNAS, WATER, COMET, ISM, REED, MAGMA = ("https://pmc.ncbi.nlm.nih.gov/articles/PMC12501172/", "https://doi.org/10.48550/arXiv.1909.04642", "https://doi.org/10.48550/arXiv.2410.08724",
    "https://doi.org/10.3847/2041-8213/adafa7", "https://doi.org/10.3847/2041-8213/ad74da", "https://doi.org/10.48550/arXiv.2401.05864")
PULS, SMITH, NOBEL = "https://www.cam.ac.uk/stories/journeysofdiscovery-pulsars", "https://www.smithsonianmag.com/smithsonian-institution/fifty-years-ago-grad-students-discovery-changed-course-astrophysics-180968288/", "https://www.nobelprize.org/prizes/physics/1974/press-release/"

# ---- looks
SPACE = dict(setting="deep space beside a small dim red star, black sky with fine sharp stars", weather="no air, still vacuum",
             light="soft dim reddish light from one side, steady to the end, deep shadows", grade="muted blue, grey and rust, realistic space documentary look", people="no people visible")
OCEAN = dict(setting="an endless grey-blue ocean under a thick pale hazy sky, no land anywhere", weather="slow mist, long heavy swell",
             light="dim reddish daylight through haze, steady to the end", grade="muted teal and rust, natural realistic look", people="no people visible")
WEBB = dict(setting="black space, the telescope alone, small sharp stars", weather="no air, still vacuum", light="hard white sunlight from below, steady to the end",
            grade="natural gold and silver on black, realistic space photo look", people="no people visible")
DESK = dict(setting="a small university office at night, wooden desk, bookshelves, one computer screen with a plain wavy curve", weather="rain on the window",
            light="one warm desk lamp and soft screen light", grade="warm amber and deep blue, quiet documentary look", people="one adult scientist in a sweater seen only from behind, face not visible")
BEACH = dict(setting="a wide sandy beach on the Andhra coast at dawn, small fishing boats, low green hills", weather="warm sea breeze, light mist", light="soft early sun",
             grade="natural blue and gold, real photo look", people="one Telugu fisherman in a lungi seen from behind, small in the frame")
LAB = dict(setting="a clean chemistry laboratory, steel bench, glass tubes and one sealed round glass flask", weather="still air indoors", light="cool white lamps and a small violet lamp",
           grade="clean white, steel and soft violet, realistic look", people="one gloved hand only, no face")
F67 = dict(setting="a flat green English field in 1967 with rows of wooden posts and long thin wires, low hedges", weather="cold grey morning, light mist", light="flat soft daylight",
           grade="faded 1960s colour film, soft grain", people="one young woman in a 1960s coat seen from behind, face not visible")
HOME = dict(setting="a flat house terrace in a Telugu town at night, water tank, clothes line, coconut trees", weather="clear warm night", light="starlight and one small yellow bulb",
            grade="deep blue night with warm yellow light, natural look", people="a Telugu father and child in simple cotton clothes seen from behind, faces not visible")
PLANET = "a large blue-grey planet with soft smooth hazy cloud bands"
SCOPE = "the Kepler space telescope: a plain silver-grey tube with one flat dark solar panel wrapped along its side and a round open front"
WEB = "the James Webb telescope: a wide honeycomb mirror of eighteen gold hexagons standing on a long silver kite-shaped sunshield"

# ================================================================ 0 the smell
b.look(search="File:" + VZ1, **BEACH)
B("smell", "మన విశాఖ బీచ్‌లో వచ్చే సముద్రం వాసన... వేరే గ్రహం మీద కూడా ఉందా?", "Mana Visakha beach lo vache samudram vaasana... vere graham meeda kooda undha?", 0, [
    S("a dark ocean of long heavy waves under a huge dim red sun low in a hazy sky", "waves of another world", "long smooth swell, mist over the water, no land, no birds",
      "low wide shot just above the water, 24 mm lens", hero=True, label="ANOTHER WORLD?",
      **clip("long slow waves lie under a dim red sun.", "one heavy wave rises and rolls gently past.", "mist drifts across the low red sun.", "very slow push forward", "heavy slow water, soft mist", "deep slow surf"), **OCEAN),
    P(VZ1, cue="వేరే")])
B("gas", "ఆ వాసన వెనక ఒక గ్యాస్ ఉంది. భూమి మీద దాన్ని తయారు చేసేది, ప్రాణం ఉన్నవే.", "Aa vaasana venaka oka gas undi. Bhoomi meeda daanni thayaaru chesedi, praanam unnave.", 0, [
    F("sea waves", 1, VZ7), P(CELLS, cue="ప్రాణం")])
B("proof", "కేంబ్రిడ్జ్ టీమ్ చెప్పిన మాట మీరే చూడండి. ఆ గ్యాస్ గుర్తులు, సౌర కుటుంబం బయట కనిపించాయి!", "Cambridge team cheppina maata meere choodandi. Aa gas gurthulu, soura kutumbam bayata kanipinchaayi!", 0,
  scene=doc("Strongest hints yet of biological activity outside the solar system", CAM, "UNIVERSITY OF CAMBRIDGE",
            ["Astronomers have detected the most promising signs yet of a possible biosignature outside the solar system, although they remain cautious."],
            "a possible biosignature outside the solar system"), search="File:" + ILL, reveal=True)
B("who", "ఆ టీమ్ లీడర్ నిక్కు మధుసూదన్. మన వారణాసిలో ఇంజనీరింగ్ చదువుకున్న మనిషి.", "Aa team leader Nikku Madhusudhan. Mana Varanasi lo engineering chaduvukunna manishi.", 0, [
    S("a scientist sitting alone before a computer screen with one wavy curve", "one curve that could change everything", "notebooks, cold tea, rain drops on the glass", "medium shot from behind, 35 mm lens", **DESK)])
B("doubt0", "వింత ఏంటంటే, నా రిజల్ట్‌ని గట్టిగా అనుమానించాలి అన్నది కూడా ఆయనే.", "Vintha entante, naa result ni gattigaa anumaaninchaali annadi kooda aayane.", 0, [P(SPEC)])
B("warm", "నిజమైన జవాబు నాకూ తెలియదు. రండి, క్లూలు ఒక్కొక్కటిగా కలిసి వెతుకుదాం.", "Nijamaina javaabu naakoo theliyadu. Randi, cluelu okkokkatigaa kalisi vethukudaam.", 0, [
    F("stars night sky", 1, LEO)])
B("quest", "అక్కడ నిజంగా ప్రాణం ఉందా? లేక ఆ గ్యాస్ మనల్ని మోసం చేస్తోందా?", "Akkada nijangaa praanam undaa? Leka aa gas manalni mosam chesthondaa?", 0, [P(ILL)], reveal=True)

# ================================================================ 1 the broken telescope
b.look(search="File:" + KBACK, **SPACE)
B("broken", "ఒక విరిగిన టెలిస్కోప్ ఈ గ్రహాన్ని పట్టుకుంది. దాని పేరు కెప్లర్.", "Oka virigina telescope ee grahaanni pattukundi. Daani peru Kepler.", 1, [
    P(KBACK), S(SCOPE + ", tilted and drifting alone", "a crippled telescope drifts", "dull silver tube, dark panel, hard shadow", "wide shot, 35 mm lens", cue="కెప్లర్", label="KEPLER")])
B("stare", "దాని పని ఒక్కటే. వేల నక్షత్రాలని, కన్ను ఆర్పకుండా చూస్తూ ఉండటం.", "Daani pani okkate. Vela nakshatraalani, kannu aarpakundaa choosthoo undatam.", 1, [P(KFIELD)])
B("dip", "నక్షత్రం ముందు నుంచి గ్రహం వెళ్తే, వెలుగు కొంచెం తగ్గుతుంది. అంతే, దొరికిపోయినట్టే!", "Nakshatram mundu nunchi graham velthe, velugu konchem thagguthundi. Anthe, dorikipoyinatte!", 1, [
    S("a small black round planet crossing in front of a big dim orange-red star", "a tiny shadow gives the planet away", "soft textured star surface, one sharp black dot", "straight on, 85 mm lens",
      **clip("a small black disc sits at the left part of the red star.", "the black disc slides slowly toward the middle.", "the disc stays sharp and dark on the red surface.", "locked camera", "slow even movement, star stays the same size", "low steady hum"))])
B("mosq", "వీధి లైట్ ముందు ఒక దోమ ఎగిరినట్టు. ఆ చిన్న నీడని పట్టుకోవాలి.", "Veedhi light mundu oka doma egirinattu. Aa chinna needani pattukovaali.", 1, [
    S("one small insect flying in front of an old yellow street lamp on a village road", "a tiny shadow on a big light", "rusty pole, warm bulb, dark sky", "close-up from below, 85 mm lens",
      setting="a quiet Telugu village street at night", weather="warm still night", light="one yellow street lamp", grade="warm yellow and deep blue, real photo look")])
B("fail", "అంతలో లెక్క తప్పింది. టెలిస్కోప్‌ని కదలకుండా పట్టుకునే చక్రాలు ఆగిపోయాయి.", "Anthalo lekka thappindi. Telescope ni kadalakundaa pattukune chakraalu aagipoyaayi.", 1, [
    S("a heavy polished metal spinning wheel inside a round steel housing, standing still", "the wheel that kept it steady has stopped", "machined steel, small bolts, fine dust", "macro close-up, 100 mm lens", label="WHEEL FAILED")])
B("wheels", "నాలుగు చక్రాల్లో రెండు పాడయ్యాయి. గురి పెట్టడానికి కనీసం మూడు కావాలి.", "Naalugu chakraallo rendu paadayyaayi. Guri pettadaaniki kaneesam moodu kaavaali.", 1, None,
  check("KEPLER: 4 WHEELS", ("WHEEL 1", True, 0.3), ("WHEEL 2", False, 0.9), ("WHEEL 3", True, 1.5), ("WHEEL 4", False, 2.1)), search="File:" + KBACK)
B("far", "రిపేర్‌కి ఎవరూ వెళ్ళలేరు. ఇంజనీర్లు తల పట్టుకున్నారు.", "Repair ki evaroo vellaleru. Engineers thala pattukunnaaru.", 1, [
    S("three tired engineers bent over a desk covered with papers, one holding their head", "nobody can go and fix it", "coffee cups, plain drawings, dim monitors", "medium shot from behind, 35 mm lens",
      setting="a small spacecraft control office at night", weather="still air indoors", light="one ceiling lamp and dim monitors", grade="teal shadows, warm skin tones", people="three adult engineers in shirts seen from behind, faces not visible")])
B("idea", "అప్పుడు ఒక వింత ఐడియా వచ్చింది. మూడో చక్రంగా... సూర్యుడినే వాడితే?", "Appudu oka vintha idea vachindi. Moodo chakramgaa... sooryudine vaadithe?", 1, [
    S(SCOPE + ", turned sideways to a small bright distant sun", "sunlight becomes the third wheel", "sunlight falling evenly on the dark panel", "wide shot, 28 mm lens", light="hard white sunlight from the right, steady to the end")], reveal=True)
B("push", "సూర్యుడి వెలుగు ఏ వస్తువునైనా చాలా మెల్లగా తోస్తుంది. ఆ తోపునే బ్యాలెన్స్‌గా మార్చారు.", "Sooryudi velugu e vasthuvunainaa chaalaa mellagaa thosthundi. Aa thopune balance gaa maarchaaru.", 1,
  scene=doc("Kepler's Second Light: How K2 Will Work", SUN3, "THE SUN AS THE THIRD WHEEL", ["This technique of using the sun as the \"third wheel\" could have Kepler on the hunt for planets again, soon."],
            "using the sun as the \"third wheel\""), search="File:" + KFIELD)
B("cycle", "ఈదురుగాలిలో సైకిల్ పడిపోకుండా, గాలి వైపే వంగి తొక్కినట్టు.", "Eedurugaalilo cycle padipokundaa, gaali vaipe vangi thokkinattu.", 1, [
    S("a man riding an old black bicycle, leaning sideways into a strong wind on a raised field road", "leaning into the wind to stay up", "flapping cotton shirt, bent paddy, dust", "side view, 50 mm lens",
      setting="a raised mud road between green paddy fields in coastal Andhra", weather="strong side wind before rain", light="soft grey daylight", grade="natural green and grey", people="one Telugu farmer in a lungi and shirt, seen from the side at a distance")])
B("k2", "చచ్చిపోయిందనుకున్న టెలిస్కోప్ మళ్ళీ లేచింది. ఆ కొత్త మిషన్ పేరే, కే టూ.", "Chachipoyindanukunna telescope mallee lechindi. Aa kottha mission pere, K two.", 1, [P(KCOMET), F("milky way stars", 2, LEO, cue="కొత్త")])
B("red", "టూ థౌజండ్ ఫిఫ్టీన్‌లో, సింహ రాశిలో ఒక చిన్న ఎర్ర నక్షత్రం కొంచెం మసకబారింది.", "Two thousand fifteen lo, Simha raasilo oka chinna erra nakshatram konchem masakabaarindi.", 1, [P(LEO + "#40")])
B("33", "ముప్పై మూడు రోజులకి మళ్ళీ అదే జరిగింది. అంటే దాని చుట్టూ ఏదో తిరుగుతోంది!", "Muppai moodu rojulaki mallee ade jarigindi. Ante daani chuttoo edo thiruguthondi!", 1, [P(SYS)], callout="33", callout_sub="రోజులు")
B("name", "అదే కే టూ ఎయిటీన్ బీ. అక్కడ ఒక ఏడాది అంటే, మనకి ఒక నెల.", "Ade K two eighteen B. Akkada oka edaadi ante, manaki oka nela.", 1, [
    S(PLANET + " hanging in front of a small red star", "a new world has a name", "smooth haze at the edge, thin crescent of light", "wide shot, 35 mm lens, planet on the right third", label="K2-18b")], reveal=True)
B("size", "మన భూమి కంటే రెండున్నర రెట్లు పెద్దది. బరువు మాత్రం ఎనిమిదిన్నర రెట్లు.", "Mana bhoomi kante rendunnara retlu peddadi. Baruvu maathram enimidinnara retlu.", 1, [
    P(EARTH), P(IMP, cue="బరువు")], callout="8.6x", callout_sub="భూమి కంటే బరువు")
B("none", "మన సూర్యుడి చుట్టూ ఇలాంటి గ్రహం ఒక్కటి కూడా లేదు. బయట మాత్రం ఇవే ఎక్కువ.", "Mana sooryudi chuttoo ilaanti graham okkati kooda ledu. Bayata maathram ive ekkuva.", 1, None,
  check("మన దగ్గర ఉన్నాయా?", ("భూమి లాంటి రాతి గ్రహం", True, 0.3), ("నెప్ట్యూన్ లాంటి గ్యాస్ గ్రహం", True, 1.0), ("రెండిటి మధ్య సైజు", False, 1.8)), search="File:" + NEPT)
B("zone", "మరీ వేడి కాదు, మరీ చలి కాదు. నీళ్లు పారే అవకాశం ఉన్న దూరంలో తిరుగుతోంది.", "Maree vedi kaadu, maree chali kaadu. Neellu paare avakaasam unna dooramlo thiruguthondi.", 1, [
    S("a calm wide blue-grey ocean seen from high above through thin haze, curved horizon", "the right distance for water", "soft cloud shadows on water, no land", "high wide view, 24 mm lens", **OCEAN)])
B("dist", "దూరం నూట ఇరవై నాలుగు లైట్ ఇయర్స్. కళ్లు తిరిగే లెక్క ఇది.", "Dooram noota iravai naalugu light years. Kallu thirige lekka idi.", 1, [F("milky way stars", 3, LEO)], callout="124", callout_sub="లైట్ ఇయర్స్")
B("great", "అంటే ఈ రోజు మనకి చేరే ఆ వెలుగు, మన ముత్తాతల కాలంలో బయలుదేరింది.", "Ante ee roju manaki chere aa velugu, mana mutthaathala kaalamlo bayaluderindi.", 1, [
    S("an old bullock cart standing by a thatched village house under a sky full of stars", "light that left in our great-grandfathers' time", "oil lamp at the door, wooden wheels, dust",
      "low wide shot, 24 mm lens", setting="a Telugu village around 1902", weather="clear cool night", light="starlight and one small oil lamp", grade="deep blue with one warm point of light")])
B("voy", "వాయేజర్ స్పీడ్‌లో వెళ్ళినా, అక్కడికి చేరడానికి ఇరవై లక్షల ఏళ్లు పడుతుంది.", "Voyager speed lo vellinaa, akkadiki cheradaaniki iravai lakshala ellu paduthundi.", 1, [
    P("Voyager spacecraft model.png")])
B("how", "మరి ఎవరూ వెళ్ళని చోట, గాలిలో ఏముందో ఎలా తెలిసింది?", "Mari evaroo vellani chota, gaalilo emundo elaa thelisindi?", 1, [P(IMP + "#20")])

# ================================================================ 2 reading the air
b.look(search="File:" + WGOLD, **WEBB)
B("gold", "ఆ పని చేసింది ఒక బంగారు అద్దం. జేమ్స్ వెబ్ టెలిస్కోప్.", "Aa pani chesindi oka bangaaru addam. James Webb telescope.", 2, [P(WGOLD), P(WBLOOM, cue="జేమ్స్")])
B("wide", "వెడల్పు ఆరున్నర మీటర్లు. అంటే రెండంతస్తుల ఇల్లంత అద్దం, దాని మీద బంగారు పూత.", "Vedalpu aarunnara meterlu. Ante rendanthasthula illantha addam, daani meeda bangaaru pootha.", 2, [P(W6), P(WBLUE, cue="బంగారు")], callout="6.5 M")
B("l2", "భూమికి పదిహేను లక్షల కిలోమీటర్ల దూరంలో, చల్లని చీకట్లో నిలబడి చూస్తుంది.", "Bhoomiki padihenu lakshala kilometerla dooramlo, challani cheekatlo nilabadi choosthundi.", 2, [
    S(WEB, "a golden eye in the dark", "gold hexagons reflecting stars, silver sheets", "three-quarter view, 35 mm lens", hero=True,
      **clip("the golden mirror stands still in the dark.", "a soft reflection slides slowly across the gold hexagons.", "the camera comes a little closer to the mirror.", "very slow push in", "rigid craft, only light moves", "deep quiet hum"))])
B("filter", "గ్రహం నక్షత్రం ముందుకి రాగానే, కొంచెం వెలుగు దాని గాలిలోంచి దూరి వస్తుంది.", "Graham nakshatram mundhuki raagaane, konchem velugu daani gaalilonchi doori vasthundi.", 2, [
    S("the dark night side of a planet with a very thin soft ring of lit air around its edge, a red star just behind it", "starlight filters through the thin air", "fine hazy ring, dark disc", "straight on, 85 mm lens", label="THE THIN AIR", **SPACE)])
B("print", "ఒక్కో గ్యాస్, ఆ వెలుగులో ఒక్కో ముక్కని మింగేస్తుంది. తన వేలిముద్ర వదిలేస్తుంది!", "Okko gas, aa velugulo okko mukkani mingesthundi. Thana velimudra vadilesthundi!", 2, [
    F("laboratory microscope", 1, SPEC), P(WSTR, cue="వేలిముద్ర")], reveal=True)
B("glass", "రంగు గాజు గ్లాసులోంచి ఎండ పడినట్టు. గోడ మీద రంగు చూసి, గ్లాసులో ఏముందో చెప్పొచ్చు.", "Rangu gaaju glass lonchi enda padinattu. Goda meeda rangu choosi, glass lo emundo cheppochu.", 2, [
    S("a glass of red sherbet on a window sill, sunlight passing through it and leaving a soft red patch on a white wall", "colour on the wall tells what is in the glass", "water drops on glass, plain wall", "close-up, 50 mm lens",
      setting="a simple Telugu home with a white lime-washed wall", weather="clear morning", light="low morning sun through a window", grade="natural warm colours")])
B("first", "అలా టూ థౌజండ్ ట్వంటీ త్రీలో, మొదటి వేలిముద్రలు దొరికాయి. మీథేన్, కార్బన్ డయాక్సైడ్.", "Alaa two thousand twenty three lo, modati velimudralu dorikaayi. Methane, carbon dioxide.", 2,
  scene=doc("Webb Discovers Methane, Carbon Dioxide in Atmosphere of K2-18 b", NASA23, "NASA, 2023",
            ["The abundance of methane and carbon dioxide, and shortage of ammonia, support the hypothesis that there may be a water ocean underneath a hydrogen-rich atmosphere in K2-18 b."],
            "there may be a water ocean"), search="File:" + ILL)
B("carbon", "నీళ్లు ఉండగలిగే దూరంలో, గ్రహం గాలిలో కార్బన్ గ్యాస్‌లు దొరకడం అదే మొదటిసారి.", "Neellu undagalige dooramlo, graham gaalilo carbon gas lu dorakadam ade modatisaari.", 2, [P(WARR)])
B("whatif", "మధుసూదన్ టీమ్ ఒక పెద్ద మాట అంది. ఇది మొత్తం సముద్రమే ఉన్న గ్రహం కావచ్చు.", "Madhusudhan team oka pedda maata andi. Idi mottham samudrame unna graham kaavachu.", 2, [
    S("endless deep ocean under thick pale clouds, a heavy wave rising in front", "a whole planet of water", "no shore, no birds, wet mist", "low angle at the water, 24 mm lens", label="ONLY OCEAN?", te="మొత్తం సముద్రమేనా?",
      **clip("a heavy grey wave lifts slowly in front.", "the wave rolls on and its crest softens.", "mist drifts over the dark water.", "locked camera, slight sway", "heavy slow water", "deep surf"), **OCEAN)])
B("nosh", "ఎటు చూసినా నీళ్లే. పైన హైడ్రోజన్ గాలి. ఒక్క ఒడ్డు కూడా కనిపించదు.", "Etu choosinaa neelle. Paina hydrogen gaali. Okka oddu kooda kanipinchadu.", 2, [F("ocean waves", 1, SEA2)])
B("hycean", "హైడ్రోజన్‌ని, ఓషన్‌ని కలిపి వీటికి ఒక పేరు పెట్టారు. హైసియన్ గ్రహాలు.", "Hydrogen ni, ocean ni kalipi veetiki oka peru pettaaru. Hycean grahaalu.", 2, None,
  check("HYCEAN", ("HYDROGEN గాలి", True, 0.4), ("OCEAN కింద", True, 1.2)), search="File:" + IMP)
B("faint", "అవే లెక్కల్లో ఇంకో చిన్న గుర్తు కూడా ఉంది. చాలా బలహీనంగా, ఉందా లేదా అన్నట్టు.", "Ave lekkallo inko chinna gurthu kooda undi. Chaalaa balaheenangaa, undaa ledaa annattu.", 2, [
    S("a computer screen in a dark office showing one plain wavy line with a small bump", "a small bump nobody expected", "soft screen light on papers, a pencil", "over the shoulder close-up, 85 mm lens", **DESK)])
B("dms", "ఆ గుర్తు పేరు డీ ఎమ్ ఎస్. ఇక్కడే అసలు కథ మొదలైంది.", "Aa gurthu peru D M S. Ikkade asalu katha modalaindi.", 2, [P(SPEC + "#30")], reveal=True)

# ================================================================ 3 the smell of the sea
b.look(search="File:" + SEA1, **BEACH)
B("full", "పూర్తి పేరు డైమిథైల్ సల్ఫైడ్. పేరు కొత్తగా ఉన్నా, వాసన మనకి బాగా తెలిసిందే.", "Poorthi peru dimethyl sulfide. Peru kotthagaa unnaa, vaasana manaki baagaa thelisinde.", 3, [P(VZ7), P(VZ4, cue="వాసన")])
B("mit", "దీని మీద పని చేసిన ఒక ఎమ్ ఐ టీ సైంటిస్ట్‌కి, ల్యాబ్‌లోనే సముద్రం వాసన వచ్చిందట.", "Deeni meeda pani chesina oka M I T scientist ki, lab lone samudram vaasana vachindata.", 3,
  scene=doc("Researchers explore ocean microbes' role in climate effects", MIT, "MIT NEWS, 2020", ["the compound that’s responsible for the smell of the sea. I actually smelled the ocean a lot in the lab when I was experimenting."],
            "responsible for the smell of the sea"), search="File:" + FLASK)
B("tiny", "దీన్ని తయారు చేసేది, కంటికి కనిపించనంత చిన్న సముద్రపు జీవులు. ప్లాంక్టన్.", "Deenni thayaaru chesedi, kantiki kanipinchanantha chinna samudrapu jeevulu. Plankton.", 3, [P(DIAT), F("laboratory microscope", 3, CELLS, cue="ప్లాంక్టన్")])
B("space", "కొన్నిసార్లు ఇవి ఎంతగా పెరుగుతాయంటే, అంతరిక్షం నుంచి కూడా కనిపిస్తాయి.", "Konnisaarlu ivi enthagaa peruguthaayante, anthariksham nunchi kooda kanipisthaayi.", 3, [P(CHANNEL), P(BALTIC + "#15", cue="అంతరిక్షం")])
B("paint", "ఆ ఆకుపచ్చ, నీలం రంగులు ఎవరూ వేసినవి కాదు. అన్నీ బతికున్న ప్రాణాలే.", "Aa aakupacha, neelam rangulu evaroo vesinavi kaadu. Annee bathikunna praanaale.", 3, [P(SWIRL), P(BLACKSEA, cue="ప్రాణాలే")])
B("sign", "మన భూమి మీద లెక్క సింపుల్. గాలిలో డీ ఎమ్ ఎస్ ఉందంటే, ఎక్కడో ప్రాణం ఉన్నట్టే.", "Mana bhoomi meeda lekka simple. Gaalilo D M S undante, ekkado praanam unnatte.", 3, [P(SEA1)], reveal=True)
B("again", "కానీ మొదటి గుర్తు చాలా బలహీనం. అందుకే ఆ టీమ్ మళ్ళీ చూడాలనుకుంది.", "Kaanee modati gurthu chaalaa balaheenam. Anduke aa team mallee choodaalanukundi.", 3, [F("radio telescope night", 1, WBLOOM)])
B("miri", "ఈసారి వేరే పరికరం, వేరే రకం వెలుగు. పాత లెక్కతో సంబంధమే లేదు.", "Eesaari vere parikaram, vere rakam velugu. Paatha lekkatho sambandhame ledu.", 3, [P(WBLOOM + "#35")])
B("path", "ఈ వేట వెనక ఒక ప్రయాణం ఉంది. వారణాసిలో ఇంజనీరింగ్, అమెరికాలో పీ హెచ్ డీ, ఇప్పుడు కేంబ్రిడ్జ్.", "Ee veta venaka oka prayaanam undi. Varanasi lo engineering, America lo P H D, ippudu Cambridge.", 3,
  scene=geomap([([82.9913, 25.2623], "Varanasi", 0.8), ([-71.0921, 42.3601], "MIT", 2.4), ([0.0947, 52.2137], "Cambridge", 4.0)],
               [([82.9913, 25.2623], [-71.0921, 42.3601], 1.4), ([-71.0921, 42.3601], [0.0947, 52.2137], 3.0)]))
B("result", "ట్వంటీ ట్వంటీ ఫైవ్ ఏప్రిల్. రిజల్ట్ వచ్చింది. ఆ గుర్తు ఇంకా అక్కడే ఉంది!", "Twenty twenty five April. Result vachindi. Aa gurthu inkaa akkade undi!", 3, [
    S("a scientist standing up slowly from a chair in front of a bright curve on a screen", "the signal is still there", "chair pushed back, papers on the floor", "medium wide from behind, 35 mm lens", label="STILL THERE",
      **clip("a person in a sweater stands before a glowing screen.", "the shoulders rise with one slow breath.", "rain runs softly down the window beside them.", "very slow push in", "small natural movement only", "soft rain on glass"), **DESK)])
B("rid", "సిగ్నల్ పోతుందేమో అని నెలల తరబడి పరీక్షించారు. అది పోలేదు.", "Signal pothundemo ani nelala tharabadi pareekshinchaaru. Adi poledu.", 3, [P(W6 + "#30")])
B("x1000", "పైగా మన భూమి గాలిలో ఉన్నదానికంటే, వేల రెట్లు ఎక్కువ!", "Paigaa mana bhoomi gaalilo unnadaanikante, vela retlu ekkuva!", 3, [
    S("thick rolling sea mist rising from dark water toward a pale sky", "far more of this gas than on Earth", "dense low mist, wet air", "wide low shot, 28 mm lens", label="1000s OF TIMES", te="వేల రెట్లు", **OCEAN)])
B("shock", "ఆ క్షణం ఒక పెద్ద షాక్ అన్నారు మధుసూదన్. తేరుకోవడానికి చాలా టైమ్ పట్టిందట.", "Aa kshanam oka pedda shock annaaru Madhusudhan. Therukovadaaniki chaalaa time pattindata.", 3,
  scene=doc("Are there signs of life on alien planet K2-18b, or is it just a lot of hot air?", NPR1, "NIKKU MADHUSUDHAN TO NPR", ["it is a shock to the system. And it takes a while to recover from that, from the enormity of it."],
            "it is a shock to the system"), search="File:" + SPEC)
B("news", "వార్త ప్రపంచమంతా పాకింది. చాలా హెడ్‌లైన్స్‌లో ఒకటే మాట... ప్రాణం!", "Vaartha prapanchamanthaa paakindi. Chaalaa headlines lo okate maata... praanam!", 3, [
    S("a busy Indian tea stall at morning, several people looking at their phones, surprised", "the news travels everywhere", "steam from tea glasses, steel kettle, phones held low", "medium wide, 35 mm lens",
      setting="a roadside tea stall in a Telugu town", weather="cool bright morning", light="soft morning sun", grade="natural warm colours", people="four Telugu men and women in everyday clothes seen from behind and the side, faces not clear")])
B("num", "కానీ అదే రిపోర్ట్‌లో ఒక చిన్న నంబర్ దాగి ఉంది. అసలు ట్విస్ట్ అక్కడే ఉంది.", "Kaanee ade report lo oka chinna number daagi undi. Asalu twist akkade undi.", 3, [P(SPEC + "#8")])

# ================================================================ 4 the doubt
b.look(search="File:" + SPEC, **DESK)
B("sig3", "ఆ నంబర్, మూడు సిగ్మా. అంటే ఇది ఉత్త లక్ అయ్యే ఛాన్స్, వెయ్యిలో మూడు.", "Aa number, moodu sigma. Ante idi uttha luck ayye chance, veyyilo moodu.", 4, [
    S("three red beads lying among many plain white beads on a dark wooden table", "three in a thousand", "small glass beads, soft shadows", "close-up from above, 85 mm lens", people="no people visible", weather="still air indoors",
      setting="a dark wooden table")], callout="0.3%", callout_sub="లక్ అయ్యే ఛాన్స్")
B("small", "వినడానికి చాలా తక్కువే కదా. కానీ సైన్స్‌కి ఇది సరిపోదు.", "Vinadaaniki chaalaa thakkuve kadaa. Kaanee science ki idi saripodu.", 4, [F("laboratory microscope", 5, FLASK)])
B("sig5", "డిస్కవరీ అనాలంటే అయిదు సిగ్మా కావాలి. అంటే తప్పు ఛాన్స్, పది లక్షల్లో ఒకటి కంటే తక్కువ.", "Discovery anaalante ayidu sigma kaavaali. Ante thappu chance, padi lakshallo okati kante thakkuva.", 4, None,
  check("DISCOVERY?", ("3 SIGMA: గుర్తు ఉంది", True, 0.4), ("5 SIGMA: డిస్కవరీ", False, 1.6)), search="File:" + SPEC)
B("notyet", "మధుసూదన్ కూడా దాచలేదు. ఇది ప్రాణం వల్లే అని మేము ఇప్పుడే అనడం లేదు అన్నారు.", "Madhusudhan kooda daachaledu. Idi praanam valle ani memu ippude anadam ledu annaaru.", 4, [P(ILL + "#25")])
B("week", "వారం తిరిగేలోపే, కథ అడ్డం తిరిగింది.", "Vaaram thirigelope, katha addam thirigindi.", 4, [F("night clouds", 1, SEA2)], reveal=True)
B("taylor", "ఆక్స్‌ఫర్డ్ సైంటిస్ట్ జేక్ టేలర్, అవే నంబర్లు తీసుకుని మళ్ళీ లెక్క వేశారు.", "Oxford scientist Jake Taylor, ave numbers theesukuni mallee lekka veshaaru.", 4, [
    S("hands writing a column of plain pencil strokes on squared paper beside a laptop", "someone checks the sum again", "pencil, eraser dust, mug", "close-up over the shoulder, 85 mm lens", people="two adult hands only, no face")])
B("flat", "కనిపించింది ఏంటో తెలుసా? ఒక తిన్నని గీత. అంటే, అక్కడ గుర్తే లేదేమో!", "Kanipinchindi ento thelusaa? Oka thinnani geetha. Ante, akkada gurthe ledemo!", 4,
  scene=doc("New analysis casts doubt on 'biosignatures' found on planet K2-18b", NPR2, "JAKE TAYLOR, OXFORD", ["Rather than seeing a bump or a wiggle that indicated a signal, \"the data is consistent with a flat line,\" says Taylor"],
            "the data is consistent with a flat line", style="news", outlet="NPR", date="Apr 2025"), search="File:" + SPEC, reveal=True)
B("wind", "గాలి హోరులో ఎవరో పిలిచినట్టు అనిపిస్తుంది కదా. కొన్నిసార్లు అది ఉత్త గాలే.", "Gaali horulo evaro pilichinattu anipisthundi kadaa. Konnisaarlu adi uttha gaale.", 4, [
    S("a lone person stopping on a windy palm-lined beach road and turning an ear to the dark", "was that a voice or only the wind", "bent palms, blowing sand, one far light", "wide shot, 35 mm lens",
      setting="an empty coastal road in Andhra at dusk", weather="strong wind", light="last blue light and one far lamp", grade="deep blue, natural", people="one Telugu person in cotton clothes seen from behind, small in the frame")])
B("joint", "తర్వాత ఇంకో టీమ్, పాత కొత్త లెక్కలన్నీ కలిపి చూసింది. ఆధారం సరిపోదని తేల్చి చెప్పింది.", "Tharvaatha inko team, paatha kottha lekkalannee kalipi choosindi. Aadhaaram saripodani thelchi cheppindi.", 4, [P(WSTR + "#40")], search="File:" + SPEC)
B("ethane", "ఈథేన్ లాంటి మామూలు గ్యాస్ ఉన్నా, అదే గీత వస్తుందట.", "Ethane laanti maamoolu gas unnaa, ade geetha vasthundata.", 4, [F("laboratory microscope", 7, FLASK)])
B("many", "వేలిముద్ర ఒకటే... కానీ సరిపోయే వేళ్లు చాలా ఉన్నాయి!", "Velimudra okate... kaanee saripoye vellu chaalaa unnaayi!", 4, [
    S("one dark ink fingerprint on a white card with several different hands waiting around it on a table", "one print, many fingers", "ink pad, plain card, soft shadows", "top view, 50 mm lens", label="WHICH GAS?", te="ఏ గ్యాస్?",
      people="five adult hands of different ages, no faces")])
B("before", "ఈ గ్రహం ఇంతకు ముందు కూడా ఒకసారి మోసం చేసింది.", "Ee graham inthaku mundu kooda okasaari mosam chesindi.", 4, [P(IMP + "#45")])
B("vapour", "హబుల్ టెలిస్కోప్ చూసినప్పుడు, అక్కడ నీటి ఆవిరి ఉందన్నారు. అందరికీ ఆశ పుట్టింది.", "Hubble telescope choosinappudu, akkada neeti aaviri undannaaru. Andarikee aasha puttindi.", 4, [
    S(PLANET + " with soft white clouds lit by a small red star", "hope of water", "layered cloud tops, thin haze", "wide shot, 50 mm lens", **SPACE)])
B("methane", "తర్వాత వెబ్ చూస్తే, అది నీళ్లు కాదు, మీథేన్. సీన్ రివర్స్ అయ్యింది.", "Tharvaatha Webb choosthe, adi neellu kaadu, methane. Scene reverse ayyindi.", 4,
  scene=doc("A possible sign of life on K2-18b?", PLAN, "THE PLANETARY SOCIETY", ["Yet it later turned out that those signals were actually caused by methane."],
            "actually caused by methane"), search="File:" + ILL)
B("calm", "మరి మధుసూదన్ భయపడ్డారా? లేదు. ఆ లెక్కలో నాకు కంగారు పెట్టేది ఏదీ లేదన్నారు.", "Mari Madhusudhan bhayapaddaaraa? Ledu. Aa lekkalo naaku kangaaru pettedi edee ledannaaru.", 4, [
    S("a scientist calmly pouring tea beside a pile of marked papers", "not worried", "steam from a cup, red pencil marks without letters", "medium shot from behind, 50 mm lens")])
B("661", "ఆయన టీమ్ ఏకంగా ఆరు వందల అరవై ఒక్క గ్యాస్‌లని పరీక్షించింది. మామూలు విషయం కాదు.", "Aayana team ekangaa aaru vandala aravai okka gas lani pareekshinchindi. Maamoolu vishayam kaadu.", 4, [
    S("long shelves with hundreds of small sealed clear glass bottles, one bottle standing a little forward", "six hundred suspects", "plain glass, dust, soft reflections", "wide low shot, 28 mm lens", **LAB)], callout="661", callout_sub="గ్యాస్‌లు")
B("only", "అన్ని చోట్లా నిలబడింది డీ ఎమ్ ఎస్ ఒక్కటే అని వాళ్ల మాట. ఇంకా చూడాలి అని కూడా వాళ్లే రాశారు.", "Anni chotlaa nilabadindi D M S okkate ani vaalla maata. Inkaa choodaali ani kooda vaalle raashaaru.", 4, [P(WGOLD + "#20")])
B("two", "ఇద్దరూ చూసేది ఒకే వెలుగు. కానీ కథలు రెండు.", "Iddaroo choosedi oke velugu. Kaanee kathalu rendu.", 4, None,
  check("ఒకే DATA, రెండు జవాబులు", ("CAMBRIDGE: గుర్తు ఉంది", True, 0.3), ("OTHERS: ఆధారం సరిపోదు", False, 1.2)), search="File:" + SPEC)
B("suppose", "సరే, ఆ గ్యాస్ నిజంగానే ఉందనుకుందాం. అప్పుడు ప్రాణం ఉన్నట్టేనా?", "Sare, aa gas nijangaane undanukundaam. Appudu praanam unnattenaa?", 4, [P(SEA2)], reveal=True)

# ================================================================ 5 without life
b.look(search="File:" + C67, **SPACE)
B("rock", "దీనికి జవాబు, ఒక మంచు రాయి మీద దొరికింది.", "Deeniki javaabu, oka manchu raayi meeda dorikindi.", 5, [P(C67), P(C67E, cue="మంచు")])
B("67p", "ఒక తోకచుక్క. దాని దగ్గరికి రోసెట్టా అనే స్పేస్‌క్రాఫ్ట్ వెళ్ళి, చుట్టూ ఉన్న గ్యాస్‌లని పసిగట్టింది.", "Oka thokachukka. Daani daggariki Rosetta ane spacecraft velli, chuttoo unna gas lani pasigattindi.", 5, [
    P(C67T), S("a small box-shaped spacecraft with two very long flat solar wings beside a rough dark grey icy rock", "a small craft sniffs a comet", "dust grains, thin pale haze over the rock", "wide shot, 35 mm lens", cue="రోసెట్టా",
               light="hard white sunlight from the left, steady to the end")])
B("there", "చీకటి, మంచు, దుమ్ము. ప్రాణానికి చోటే లేదు. అయినా అక్కడ డీ ఎమ్ ఎస్ ఉంది!", "Cheekati, manchu, dummu. Praanaaniki chote ledu. Ayinaa akkada D M S undi!", 5, [
    S("the rough dark surface of a comet with cliffs and ice patches, thin dust rising", "no life, but the same gas", "grey boulders, fine dust, black sky", "low wide shot, 24 mm lens", label="NO LIFE HERE", hero=True,
      light="hard white sunlight from the left, steady to the end",
      **clip("dark icy cliffs stand under a black sky.", "a thin veil of dust rises slowly from the ground.", "the dust drifts gently to the right.", "very slow push forward", "almost no gravity, dust floats", "faint low rumble"))], reveal=True)
B("cproof", "ప్రాణం లేకుండానే ఇది తయారవుతుందని, అది మొదటి ఆధారం.", "Praanam lekundaane idi thayaaravuthundani, adi modati aadhaaram.", 5,
  scene=doc("Evidence for Abiotic Dimethyl Sulfide in Cometary Matter", COMET, "COMET 67P", ["Our results provide the first evidence for the existence of an abiotic synthetic pathway to DMS in pristine cometary matter"],
            "first evidence for the existence of an abiotic synthetic pathway to DMS"), search="File:" + C67J)
B("cloud", "ఇది ఇక్కడితో ఆగలేదు. నక్షత్రాల మధ్య ఉన్న ఒక గ్యాస్ మబ్బులో కూడా అదే దొరికింది.", "Idi ikkaditho aagaledu. Nakshatraala madhya unna oka gas mabbulo kooda ade dorikindi.", 5, [F("milky way stars", 6, LEO)])
B("lab", "ఇంకా షాకింగ్ ఏంటంటే, అమెరికాలో ఒక ల్యాబ్ దీన్ని స్వయంగా తయారు చేసి చూపించింది.", "Inkaa shocking entante, America lo oka lab deenni swayangaa thayaaru chesi choopinchindi.", 5, [F("laboratory microscope", 4, FLASK)])
B("uv", "వేరే గ్రహాల గాలి లాంటి గ్యాస్‌ల మీద వెలుగు వేశారు. ఒక్క జీవి కూడా లేదు.", "Vere grahaala gaali laanti gas la meeda velugu veshaaru. Okka jeevi kooda ledu.", 5, [
    S("a sealed round glass flask with thin pale haze inside, lit by a small violet lamp", "light alone makes the gas", "steel clamps, clear glass, thin haze", "close-up, 85 mm lens",
      **clip("a sealed glass flask with pale haze stands under a violet lamp.", "the thin haze turns slowly inside the glass.", "a gloved hand rests beside the flask.", "locked camera", "slow soft haze, glass stays rigid", "quiet lab hum"), **LAB)])
B("made", "అయినా డీ ఎమ్ ఎస్ పుట్టింది. కేవలం వెలుగు, గ్యాస్... అంతే!", "Ayinaa D M S puttindi. Kevalam velugu, gas... anthe!", 5, [P(FLASK)])
B("reply", "మధుసూదన్ టీమ్ దీనికి కూడా జవాబు చెప్పింది. అలా తయారయ్యేది చాలా కొంచెమే.", "Madhusudhan team deeniki kooda javaabu cheppindi. Alaa thayaarayyedi chaalaa konchame.", 5, [
    S("a single drop falling from a glass dropper toward a wide steel bowl of water", "a drop against a sea", "round ripples, steel rim", "macro close-up, 100 mm lens", **LAB)])
B("whomade", "అక్కడ ఉందంటున్న గ్యాస్ వేల రెట్లు ఎక్కువ. అంత గ్యాస్‌ని ఎవరు తయారు చేస్తున్నారు?", "Akkada undantunna gas vela retlu ekkuva. Antha gas ni evaru thayaaru chesthunnaaru?", 5, [P(ILL + "#5")])
B("sea", "అసలు అక్కడ నిజంగా సముద్రం ఉందా? అది కూడా ఇంకా తేలలేదు.", "Asalu akkada nijangaa samudram undaa? Adi kooda inkaa thelaledu.", 5, [F("ocean waves sunrise", 1, VZ5)])
B("lava", "కొందరి లెక్కలో, కింద ఉన్నది నీళ్లు కాదు. కరిగిన రాయి! లావా సముద్రం.", "Kondari lekkalo, kinda unnadi neellu kaadu. Karigina raayi! Lava samudram.", 5, [
    S("a dark sea of slow molten rock with a cracked black crust and dull red lines under a thick brown sky", "an ocean of melted rock", "cracked crust, dull red seams, heavy smoke haze", "low wide shot, 24 mm lens", label="LAVA OCEAN?",
      setting="an endless flat molten rock surface, no land", weather="thick hot haze", light="dull red light from below, steady to the end", grade="dark brown, black and dull red, natural",
      **clip("a dark crust floats on slow molten rock.", "a dull red crack widens a little.", "thick haze drifts across the surface.", "very slow push forward", "thick heavy flow, very slow", "deep low rumble"))], reveal=True)
B("nofloor", "ఇంకొందరి లెక్కలో అసలు నేలే లేదు. లోపలికి వెళ్ళే కొద్దీ చిక్కటి గ్యాస్, అంతే.", "Inkondari lekkalo asalu nele ledu. Lopaliki velle koddee chikkati gas, anthe.", 5, [P(NEPT)])
B("three", "గ్రహం ఒకటే, కథలు మూడు. ఏది నిజమో ఇప్పటికీ ఎవరికీ తెలియదు.", "Graham okate, kathalu moodu. Edi nijamo ippatikee evarikee theliyadu.", 5, None,
  check("K2-18b మీద ఏముంది?", ("నీళ్ల సముద్రం?", True, 0.3), ("లావా సముద్రం?", True, 1.1), ("నేల లేని గ్యాస్?", True, 1.9)), search="File:" + IMP)
B("four", "వెబ్ మళ్ళీ నాలుగుసార్లు చూసింది. నీళ్లు ఎక్కువగా ఉన్న గ్రహమే అని ఆ టీమ్ చెప్పింది.", "Webb mallee naalugusaarlu choosindi. Neellu ekkuvagaa unna grahame ani aa team cheppindi.", 5, [P(WBLUE + "#10")])
B("steam", "కానీ అవి సముద్రంగా ఉన్నాయా, గాలిలో ఆవిరిగా ఉన్నాయా? అది తెలియదు.", "Kaanee avi samudramgaa unnaayaa, gaalilo aavirigaa unnaayaa? Adi theliyadu.", 5, [
    S("thick white steam rising over dark water until sea and sky cannot be told apart", "sea or steam", "dense vapour, faint dark water", "wide shot, 35 mm lens", **OCEAN)])
B("nostrong", "ఇక మన డీ ఎమ్ ఎస్‌కి? బలమైన ఆధారం దొరకలేదు.", "Ika mana D M S ki? Balamaina aadhaaram dorakaledu.", 5,
  scene=doc("A water-rich interior in the temperate sub-Neptune K2-18 b revealed by JWST", HU, "FOUR NEW WEBB LOOKS",
            ["The expanded dataset, when allowing offsets between all detectors, does not provide strong evidence for complex molecules (e.g., DMS), with only weak hints found in some retrievals."],
            "does not provide strong evidence for complex molecules (e.g., DMS)"), search="File:" + WGOLD, reveal=True)

# ================================================================ 6 are we alone
b.look(search="File:" + FIELD, **F67)
B("green", "వింత సిగ్నల్, ఏలియన్స్ అనే మాట... ఇది కూడా కేంబ్రిడ్జ్‌కి కొత్త కాదు.", "Vintha signal, aliens ane maata... idi kooda Cambridge ki kottha kaadu.", 6, [P(FIELD), P(ARRAY, cue="కేంబ్రిడ్జ్")])
B("bell", "నైంటీన్ సిక్స్టీ సెవెన్. ఇరవై నాలుగేళ్ల జోసెలిన్ బెల్, పొలంలో కట్టిన యాంటెన్నా సిగ్నల్స్ చూస్తున్నారు.", "Nineteen sixty seven. Iravai naalugella Jocelyn Bell, polamlo kattina antenna signals choosthunnaaru.", 6, [
    P(BELL), S("a young woman walking between long rows of posts and wires in a misty field", "a field that listens to the sky", "wet grass, thin wires, wooden posts", "wide shot, 28 mm lens", cue="పొలంలో")])
B("pulse", "పేపర్ మీద ఒక చిన్న గీత. గడియారంలా, మళ్ళీ మళ్ళీ అదే టైమ్‌కి కొట్టుకుంటోంది.", "Paper meeda oka chinna geetha. Gadiyaaramlaa, mallee mallee ade time ki kottukuntondi.", 6, [
    S("a pen recorder drawing small even bumps on a long moving strip of chart", "the same beat, again and again", "metal pen, plain ruled strip, wooden table", "macro close-up, 100 mm lens", setting="a small 1967 wooden hut with old radio equipment",
      weather="cold indoors", light="one desk lamp", people="no people visible", label="AGAIN. AGAIN.")])
B("lgm", "సరదాగా దానికి ఒక పేరు పెట్టారు. లిటిల్ గ్రీన్ మెన్... చిన్న ఆకుపచ్చ మనుషులు!", "Saradaagaa daaniki oka peru pettaaru. Little green men... chinna aakupacha manushulu!", 6,
  scene=doc("Journeys of discovery: Jocelyn Bell Burnell and pulsars", PULS, "JOCELYN BELL, IN HER OWN WORDS",
            ["Occasionally there would be something I didn’t recognise and I’d record it with a question mark or, as a joke, LGM for Little Green Men."], "LGM for Little Green Men"), search="File:" + BELL, reveal=True)
B("star", "అది ఏలియన్స్ కాదు. చనిపోయిన నక్షత్రం మిగిల్చిన గుండె, పల్సర్.", "Adi aliens kaadu. Chanipoyina nakshatram migilchina gunde, pulsar.", 6, [
    S("a very small bright white star core inside a wide thin cloud of old star dust", "the beating heart of a dead star", "fine dust threads, tiny white point", "wide shot, 50 mm lens", **{**SPACE, "light": "small cold white point of light, steady to the end"})])
B("nobel", "కానీ ఆ చిన్న గీత నోబెల్ ప్రైజ్ దాకా వెళ్ళింది. ప్రైజ్ మాత్రం బెల్‌కి ఇవ్వలేదు.", "Kaanee aa chinna geetha Nobel Prize daakaa vellindi. Prize maathram Bell ki ivvaledu.", 6, [P(BELL + "#5")])
B("same", "మన గ్రహం కథ కూడా ఇలాగే ముగియొచ్చు. ఏలియన్స్ కాకపోయినా, కొత్త నిజం ఒకటి దొరుకుతుంది.", "Mana graham katha kooda ilaage mugiyochu. Aliens kaakapoyinaa, kottha nijam okati dorukuthundi.", 6, [P(IMP + "#10")])
B("hours", "తేల్చడానికి ఎంత టైమ్ కావాలి? ఆ టీమ్ లెక్కలో, వెబ్‌తో ఇంకో పదహారు నుంచి ఇరవై నాలుగు గంటలు.", "Thelchadaaniki entha time kaavaali? Aa team lekkalo, Webb tho inko padahaaru nunchi iravai naalugu gantalu.", 6, [
    F("night sky stars", 1, LEO)], callout="16-24", callout_sub="గంటలు")
B("day", "వేల ఏళ్ల ప్రశ్న. ఒక్క రోజు చూపు దానికి దారి చూపించొచ్చు.", "Vela ella prasna. Okka roju choopu daaniki daari choopinchochu.", 6, [
    S(WEB + ", seen from behind facing a field of stars", "one day of looking", "silver sheets, tiny stars", "wide shot, 28 mm lens", **WEBB)])
B("origin", "కానీ గ్యాస్ ఉందని తేలినా, దాన్ని తయారు చేసింది ప్రాణమేనా అన్నది ఇంకా పెద్ద ప్రశ్న.", "Kaanee gas undani thelinaa, daanni thayaaru chesindi praanamenaa annadi inkaa pedda prasna.", 6, [P(CELLS + "#20")])
B("scep", "అందుకే మధుసూదన్ మాట గుర్తుంచుకోండి. మా రిజల్ట్‌ని మేమే గట్టిగా అనుమానించాలి.", "Anduke Madhusudhan maata gurthunchukondi. Maa result ni meme gattigaa anumaaninchaali.", 6,
  scene=doc("Strongest hints yet of biological activity outside the solar system", CAM, "NIKKU MADHUSUDHAN",
            ["It’s important that we’re deeply sceptical of our own results, because it’s only by testing and testing again that we will be able to reach the point where we’re confident in them"],
            "deeply sceptical of our own results"), search="File:" + SPEC, reveal=True)
B("lesson", "ఫోన్‌లో చూసిందల్లా నమ్మేసే ఈ రోజుల్లో, ఏలియన్స్ కంటే పెద్ద పాఠం ఇదేనేమో.", "Phone lo choosindallaa nammese ee rojullo, aliens kante pedda paatam idenemo.", 6, [
    S("a person putting a phone face down on a wooden table and looking out at the evening sky", "stop and think", "steel tumbler, window bars, evening light", "medium shot from behind, 50 mm lens",
      **{**HOME, "setting": "a simple Telugu home with a barred window", "people": "one adult in cotton clothes seen from behind, face not visible"})])
B("back", "మళ్ళీ మన విశాఖ బీచ్‌కి వద్దాం. అలలు, గాలి, ఆ ఉప్పు వాసన.", "Mallee mana Visakha beach ki vaddaam. Alalu, gaali, aa uppu vaasana.", 6, [P(VZ5), P(VZ2, cue="గాలి")])
B("crores", "ఆ వాసన వెనక, కంటికి కనిపించని ఎన్నో ప్రాణాలు ఉన్నాయి. మనం ఎప్పుడూ పట్టించుకోలేదు.", "Aa vaasana venaka, kantiki kanipinchani enno praanaalu unnaayi. Manam eppudoo pattinchukoledu.", 6, [F("sea waves coast", 1, VZ7), P(DIAT + "#25", cue="ప్రాణాలు")])
B("maybe", "ఎక్కడో దూరంగా, ఒడ్డే లేని ఇంకో సముద్రం ఉండొచ్చు. లేకపోవచ్చు కూడా.", "Ekkado dooramgaa, odde leni inko samudram undochu. Lekapovachu kooda.", 6, [
    S("a calm endless ocean at dusk under a dim red sun touching the horizon", "maybe a sea, maybe not", "smooth water, thin mist", "wide symmetrical shot, 35 mm lens", **OCEAN)])
B("leo", "ఈ రాత్రి సింహ రాశి వైపు చూడండి. ఆ ఎర్ర నక్షత్రం కంటికి కనిపించదు, కానీ అక్కడే ఉంది.", "Ee raathri Simha raasi vaipu choodandi. Aa erra nakshatram kantiki kanipinchadu, kaanee akkade undi.", 6, [
    S("a father pointing up at a sky full of stars while a small child looks up", "look toward the Lion", "terrace wall, clothes line, still coconut leaves", "wide low shot from behind, 24 mm lens", hero=True,
      **clip("a father and a child stand on a terrace under the stars.", "the father's arm points slowly upward.", "coconut leaves move softly in the breeze.", "very slow tilt up", "small natural movement only", "night insects, soft breeze"), **HOME)])
B("they", "అక్కడ ఎవరైనా ఉంటే... వాళ్లు కూడా ఇప్పుడు మన గాలినే చదువుతున్నారేమో?", "Akkada evarainaa unte... vaallu kooda ippudu mana gaaline chaduvuthunnaaremo?", 6, [F("earth from space", 1, EARTH)], reveal=True)
B("sub", "మనిషి ఇంకా వెతుకుతున్న ఇలాంటి నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.", "Manishi inkaa vethukuthunna ilaanti nijaala kosam, subscribe chesukondi.", 6, [F("stars night sky", 2, LEO)])

# ================================================================ extra lines (placed after the main ones were written)
I = b.insert
b.look(search="File:" + KFIELD, **SPACE)
I("stare", "outnum", "కెప్లర్ వల్లే ఒక నిజం తెలిసింది. ఆకాశంలో నక్షత్రాల కంటే గ్రహాలే ఎక్కువ!", "Kepler valle oka nijam thelisindi. Aakaashamlo nakshatraala kante grahaale ekkuva!",
  scene=doc("NASA Retires Kepler Space Telescope, Passes Planet-Hunting Torch", RETIRE, "NASA, 2018", ["our sky to be filled with billions of hidden planets – more planets even than stars"],
            "more planets even than stars"), search="File:" + KNGC)
I("size", "light", "అంటే ఇది గట్టి రాతి బంతి కాదు. నీళ్లో, మందమైన గాలో చాలా ఉండాలి.", "Ante idi gatti raathi banthi kaadu. Neello, mandamaina gaalo chaalaa undaali.", [
    S(PLANET + " seen close, its thick hazy air fading softly into black", "more air or water than rock", "deep soft haze layers at the edge", "close view of the edge, 85 mm lens")])
I("dist", "km", "కిలోమీటర్లలో చెప్తే, వెయ్యి లక్షల కోట్లకి పైనే. నోరు కూడా తిరగదు.", "Kilometerlalo chepthe, veyyi lakshala kotlaki paine. Noru kooda thiragadu.", [F("milky way stars", 1, LEO)])
b.look(search="File:" + WBLOOM, **WEBB)
I("wide", "fold", "పద్దెనిమిది బంగారు ముక్కలు. మడత పెట్టి, రాకెట్‌లో పంపి, అక్కడ విప్పారు.", "Paddenimidi bangaaru mukkalu. Madatha petti, rocket lo pampi, akkada vippaaru.",
  scene=doc("James Webb Space Telescope: Fact Sheet", ESAW, "ESA: WEBB'S MIRROR", ["18 mirror segments of gold-coated beryllium"], "18 mirror segments"), search="File:" + WBLOOM)
I("l2", "umb", "సూర్యుడి వేడి తగలకుండా, టెన్నిస్ కోర్ట్ అంత పెద్ద గొడుగు కూడా ఉంది.", "Sooryudi vedi thagalakundaa, tennis court antha pedda godugu kooda undi.", [
    S("a very large flat kite-shaped silver sheet with five thin layers, bright sun on one side and dark on the other", "a sunshade as big as a tennis court", "thin crinkled silver film, tight edges", "low wide shot, 28 mm lens")])
I("print", "hard", "ఆ క్లూ ఎంత చిన్నదంటే, ఇది పిచ్చి కష్టమైన కొలత అన్నారు ఒక సైంటిస్ట్.", "Aa clue entha chinnadante, idi pichi kashtamaina kolatha annaaru oka scientist.", [P(W6 + "#8")])
b.look(search="File:" + SEA2, **OCEAN)
I("nosh", "boat", "పడవ వేసుకుని నెలల తరబడి వెళ్ళినా ఒడ్డు రాదు. ఇది ఇంకా ఒక ఊహే, గుర్తుంచుకోండి.", "Padava vesukuni nelala tharabadi vellinaa oddu raadu. Idi inkaa oka oohe, gurthunchukondi.", [
    S("a tiny empty wooden boat alone in the middle of an endless grey ocean", "no shore ever", "long swell, thin mist, plain old boat", "very wide high shot, 24 mm lens")])
b.look(search="File:" + SEA1, **BEACH)
I("mit", "breath", "బీచ్‌లో గట్టిగా ఊపిరి పీల్చి, ఆహా అంటాం కదా. అందులో ఇది కూడా ఉంది.", "Beach lo gattigaa oopiri peelchi, aahaa antaam kadaa. Andulo idi kooda undi.", [
    S("a woman standing at the edge of the waves, taking a deep breath with arms a little open", "breathing in the sea", "wet sand, small foam, cotton saree moving in the breeze", "medium wide from behind, 50 mm lens",
      people="one Telugu woman in a cotton saree seen from behind, face not visible")])
I("tiny", "bucket", "ఒక్క బకెట్ సముద్రం నీళ్లలో ఇవి ఎన్నో ఉంటాయి. మన కంటికి మాత్రం ఉత్త నీళ్లే.", "Okka bucket samudram neellalo ivi enno untaayi. Mana kantiki maathram uttha neelle.", [
    S("a steel bucket of clear sea water standing on wet sand", "it looks like plain water", "small ripples, wet handle, foam behind", "close-up, 50 mm lens", people="no people visible")])
I("sign", "foot", "అందుకే దీన్ని, ప్రాణం వదిలి వెళ్ళిన అడుగు జాడ లాంటిది అనుకున్నారు.", "Anduke deenni, praanam vadili vellina adugu jaada laantidi anukunnaaru.", [
    S("a single line of bare human footprints on smooth wet sand leading away toward the sea", "somebody was here", "water filling the prints, soft shadows", "low close shot, 35 mm lens", people="no people visible", label="A FOOTPRINT")])
b.look(search="File:" + SPEC, **DESK)
I("sig5", "medal", "పరీక్ష పాస్ అయ్యింది. కానీ మెడల్‌కి ఇంకా చాలా మార్కులు కావాలి.", "Pareeksha pass ayyindi. Kaanee medal ki inkaa chaalaa maarkulu kaavaali.", [
    S("a student's hand holding a plain folded exam sheet on a wooden school bench", "passed, but no medal yet", "ink stains, old bench, window light", "close-up, 50 mm lens", setting="an old Telugu school classroom", weather="warm afternoon",
      light="soft window light", grade="natural warm colours", people="one student hand and arm only, no face")])
I("calm", "good", "రెండు వైపులా ఉన్నది మంచి సైంటిస్ట్సే. గొడవ మనుషుల మధ్య కాదు, లెక్కల మధ్య.", "Rendu vaipulaa unnadi manchi scientistse. Godava manushula madhya kaadu, lekkala madhya.", [
    S("two scientists sitting across one table full of papers, both leaning over the same sheet", "one sheet, two readings", "two cups, one lamp, pencils", "medium wide side view, 35 mm lens", people="two adults in plain clothes seen as dark shapes from the side, faces in shadow")])
I("three", "honest", "తెలియదు అని ఒప్పుకోవడం ఓటమి కాదు. సైన్స్ మొదలయ్యేది అక్కడి నుంచే.", "Theliyadu ani oppukovadam otami kaadu. Science modalayyedi akkadi nunche.", [P(KNGC)])
b.look(search="File:" + FIELD, **F67)
I("pulse", "beat", "ఒక్కో దెబ్బకి మధ్య సెకనున్నర కూడా లేదు. ప్రకృతిలో ఇంత పక్కా టైమింగ్ ఎలా?", "Okko debbaki madhya sekanunnara kooda ledu. Prakruthilo intha pakkaa timing elaa?", [P(ARRAY + "#25")], search="File:" + FIELD)
I("star", "lamp", "సముద్రం ఒడ్డున లైట్‌హౌస్ తిరిగినట్టు, అది రేడియో సిగ్నల్స్‌ని తిప్పుతూ ఉంటుంది.", "Samudram odduna lighthouse thiriginattu, adi radio signals ni thipputhoo untundi.", [
    S("an old white stone lighthouse on a rocky shore at dusk, its lamp lit", "a lighthouse in the sky", "wet rocks, small waves, one warm lamp", "wide shot, 35 mm lens", setting="a rocky coast in Andhra", weather="calm evening", light="last blue light and one warm lamp",
      grade="deep blue and warm yellow, natural", people="no people visible")])
b.look(search="File:" + IMP, **SPACE)
I("lesson", "say", "అందుకే మనం కూడా దొరికింది అనడం లేదు. ఇంకా వెతుకుతున్నారు అంటున్నాం.", "Anduke manam kooda dorikindi anadam ledu. Inkaa vethukuthunnaaru antunnaam.", [P(WARR + "#30")])

K = b.keys
claims = [
    C("In April 2025 a Cambridge-led team reported chemical fingerprints of DMS and/or DMDS in the air of K2-18b, a possible biosignature, and stayed cautious.", "proof result", "fact", [CAM, BBC],
      "Astronomers have detected the most promising signs yet of a possible biosignature outside the solar system, although they remain cautious."),
    C("On Earth DMS is made only by life, mainly tiny sea organisms.", "gas sign tiny crores", "fact", [CAM, NPR1, SCIAM], "On Earth, DMS and DMDS are only produced by life, primarily microbial life such as marine phytoplankton."),
    C("DMS is the compound responsible for the smell of the sea; an MIT researcher smelled the ocean in the lab.", "smell gas full mit back", "fact", [MIT, UTM], "I actually smelled the ocean a lot in the lab when I was experimenting."),
    C("Team leader Nikku Madhusudhan did a B.Tech at IIT-BHU Varanasi and a PhD at MIT, and is a professor at Cambridge.", "who path", "fact", [IOA, DH], "PhD (MIT, USA, 2009), MS (MIT, USA, 2004), B. Tech (IIT-BHU, India, 2002)"),
    C("Madhusudhan says the team must be deeply sceptical of its own results and keep testing.", "doubt0 scep", "fact", [CAM, BBC], "It’s important that we’re deeply sceptical of our own results"),
    C("Kepler watched thousands of stars and found planets by the small drop in a star's light when a planet passes in front.", "stare dip mosq", "fact", [EXO, CAM], "When a planet passes directly between an observer and the star it orbits, it blocks some of that starlight."),
    C("Two of Kepler's four reaction wheels failed (July 2012, May 2013); it needs three for precise pointing.", "broken fail wheels", "fact", [WHEEL, K2PAPER], "the spacecraft needs three functioning wheels to continue its search for Earth-sized exoplanets"),
    C("Engineers used the pressure of sunlight as the third wheel; the new mission was called K2.", "idea push k2", "fact", [SUN3, K2PAPER], "This technique of using the sun as the \"third wheel\" could have Kepler on the hunt for planets again, soon."),
    C("K2-18b was found in 2015 in K2 data, orbits a cool red dwarf in Leo about every 33 days.", "red 33 name", "fact", [FOUND, CAT, NPR1], "an orbital period of 33 days"),
    C("K2-18b is 8.6 times as massive and 2.6 times as large as Earth, 124 light years away in Leo.", "size dist great", "fact", [CAM, BBC], "which is 8.6 times as massive and 2.6 times as large as Earth, and lies 124 light years away in the constellation of Leo"),
    C("Planets between Earth and Neptune in size do not exist in our solar system but are the most common type known.", "none", "fact", [NASA23, SCHM], "sub-Neptunes are the most common type of planet known so far in the galaxy"),
    C("It orbits in the habitable zone, where liquid water is possible.", "zone carbon", "fact", [NASA23, NPR1], "K2-18 b orbits the cool dwarf star K2-18 in the habitable zone"),
    C("At Voyager 1's 61,155 km/h, 124 light years (9.46 trillion km each) would take about 2.2 million years (our arithmetic).", "voy km", "fact", [LY, LD, BBC], "5.88 trillion miles (9.46 trillion kilometers) per year"),
    C("Webb's gold-coated mirror is 6.5 metres across and the telescope works about 1.5 million km from Earth.", "gold wide l2", "fact", [WFACT, WORB, ESAW], "6.5 m (21.3 ft) approximately"),
    C("Starlight that passes through the planet's air carries the imprint of its gases.", "filter print how", "fact", [CAM, PLAN], "The absorption of some of the starlight in the planet’s atmosphere leaves imprints in the stellar spectrum"),
    C("In 2023 Webb found methane and carbon dioxide there, the first carbon-based molecules in a habitable-zone exoplanet's air; a weaker hint of DMS was in the same data.", "first carbon faint dms again", "fact", [NASA23, CAM, NPR1],
      "The abundance of methane and carbon dioxide, and shortage of ammonia, support the hypothesis that there may be a water ocean underneath a hydrogen-rich atmosphere in K2-18 b."),
    C("The team proposes a Hycean world: an ocean-covered planet under hydrogen-rich air (hydrogen + ocean).", "whatif nosh hycean", "disputed", [CAM, PLAN], "a habitable ocean-covered world underneath a hydrogen-rich atmosphere"),
    C("Phytoplankton blooms grow so large that satellites see them.", "space paint", "fact", [PHYTO, "https://www.nesdis.noaa.gov/news/phytoplankton-bloom-the-barents-sea"], "phytoplankton populations can grow explosively, a phenomenon known as a bloom"),
    C("The 2025 result used a different Webb instrument (MIRI) and a different range of light with no overlap.", "miri", "fact", [CAM, NPR1], "using a different instrument than we did before and a different wavelength range of light, where there is no overlap with the previous observations"),
    C("The team spent months trying to get rid of the signal, and Madhusudhan called the moment a shock to the system.", "rid shock", "fact", [NPR1, CAM], "it is a shock to the system. And it takes a while to recover from that, from the enormity of it."),
    C("The claimed amount is thousands of times higher than in Earth's air.", "x1000 whomade", "disputed", [CAM, BBC, PLAN], "On K2-18b, they are estimated to be thousands of times stronger - over ten parts per million."),
    C("The result is three-sigma: a 0.3% probability of chance; a discovery needs five-sigma, below 0.00006%.", "num sig3 small sig5", "fact", [CAM, BBC], "meaning there is a 0.3% probability that they occurred by chance"),
    C("Madhusudhan said they are not currently claiming the signal is due to life.", "notyet news", "fact", [NPR1, CAM], "we're not currently claiming that it is due to life."),
    C("Within a week Jake Taylor (Oxford) re-analysed the same data and found it consistent with a flat line.", "week taylor flat", "fact", [TAYL, NPR2], "I conclude no strong statistical evidence for spectral features."),
    C("A joint analysis of all Webb data found insufficient evidence for DMS/DMDS; other molecules such as ethane fit equally well.", "joint ethane many two", "fact", [LUQ, WELB], "Furthermore, other molecules containing methyl functional groups (e.g., ethane) with absorption bands similar to DMS/DMDS provide an equally good fit to the data."),
    C("Hubble data had suggested water vapour in 2019; Webb later showed it was methane.", "before vapour methane", "debunked", [PNAS, WATER, PLAN], "Yet it later turned out that those signals were actually caused by methane."),
    C("Madhusudhan said nothing in Taylor's paper worried him.", "calm", "fact", [NPR2, PICA], "there is nothing in this paper that worries me or seems relevant to the discussion about our result."),
    C("The team then searched 661 molecules; only DMS stayed preferred across the datasets, and they ask for more observations.", "661 only", "disputed", [PICA, CAM], "Our exploration includes 661 molecules, spanning a wide range of trace gases"),
    C("DMS was found at comet 67P in Rosetta data: first evidence that it forms without life.", "rock 67p there cproof", "fact", [COMET, SCIAM, ASTRON], "Our results provide the first evidence for the existence of an abiotic synthetic pathway to DMS in pristine cometary matter"),
    C("DMS was also detected in a gas cloud between the stars.", "cloud", "fact", [ISM, "https://arxiv.org/abs/2501.08892", ASTRON], "we report the first detection of this organosulfur species in the interstellar medium"),
    C("A laboratory in Colorado made DMS with light and gases only, without living things.", "lab uv made", "fact", [REED, "https://api.crossref.org/works/10.3847/2041-8213/ad74da", SCIAM], "Through laboratory photochemical experiments, we show the abiotic production of organosulfur gases, including DMS"),
    C("The Cambridge team argues such reactions and comets cannot supply the amount it reports.", "reply", "disputed", [CAM, ASTRON], "While an unknown chemical process may be the source of these molecules in K2-18b’s atmosphere"),
    C("The structure is disputed: water ocean, magma ocean, or a mini-Neptune without a surface.", "sea lava nofloor three", "disputed", [MAGMA, BBC, SCHM], "this is as credible an explanation for current observations as the planet hosting a liquid water ocean"),
    C("Four newer Webb observations show a water-rich planet but no strong evidence for DMS.", "four steam nostrong", "fact", [HU, NPR2, WELB], "does not provide strong evidence for complex molecules (e.g., DMS), with only weak hints found in some retrievals"),
    C("In 1967 PhD student Jocelyn Bell, 24, found regular pulses with a field antenna near Cambridge, jokingly labelled 'little green men'.", "green bell pulse beat lgm", "fact", [PULS, SMITH], "On 28 November 1967, it came again, a string of pulses one-and-a third seconds apart."),
    C("They were pulsars, remains of exploded stars; the 1974 Nobel Prize for the discovery went to Antony Hewish, not to Bell.", "star lamp nobel", "fact", [PULS, NOBEL, SMITH], "The Nobel Prize for Physics was awarded for the discovery of pulsars to Antony Hewish and Martin Ryle in 1974."),
    C("16 to 24 more hours of Webb time may bring the five-sigma level.", "hours day", "fact", [CAM, "https://www.npr.org/2025/04/16/nx-s1-5364805/signs-life-alien-planet-biosignatures-exoplanet"], "between 16 and 24 hours of follow-up observation time with JWST may help them reach the all-important five-sigma significance"),
    C("Kepler showed that planets are more common than stars.", "outnum", "fact", [RETIRE, NPR1], "billions of hidden planets"),
    C("K2-18b is much less dense than rock, so it must hold much water or a very big atmosphere.", "light", "fact", [NASA23, DTE], "The planet's large size"),
    C("Webb's mirror has 18 gold-coated segments; the telescope flew folded; its sunshield is about the size of a tennis court.", "fold umb", "fact", [WFACT, ESAF, ESAW], "this is about the size of a tennis court"),
    C("Reading such faint starlight is extremely hard; Laura Kreidberg called it an insanely difficult measurement.", "hard", "fact", [NPR1, CAM, BBC], "this is an insanely difficult measurement"),
    C("Even a certain detection would not prove that the gas comes from living things.", "origin same maybe", "fact", [BBC, WELB, REED], "Even with that certainty, there is still the question of what is the origin of this gas"),
]
b.write("alien-planet-k2-18b", {
    "topic": "K2-18b: the planet that may smell of the sea (dimethyl sulfide, JWST, signs of life disputed)",
    "category": "space", "pick_of": "2026-12-30:own-5d986cc8",
    "angle": "A detective story about one gas that smells of the sea: found by a broken telescope, read by a golden mirror, claimed by a scientist who asks everyone to doubt it; nobody knows yet",
    "title": "ఆ గ్రహం మీద సముద్రం వాసన... ఏలియన్స్ ఉన్నారా?! | K2-18b Planet Telugu",
    "title_b": "124 లైట్ ఇయర్స్ దూరంలో ప్రాణం ఉందా? | K2-18b James Webb Story in Telugu",
    "search_te": "కే2-18బీ గ్రహం, ఏలియన్స్ తెలుగు",
    "thumbnail_text": "సముద్రం వాసన|ఏలియన్స్?!",
    "thumbnail_visual": "a dark alien ocean under a huge dim red sun with a tall thin alien silhouette standing in the shallow water; one clear detail: its long wet hand touching the wave",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [{"text": "విరిగిన టెలిస్కోప్|ఏం చూసింది?", "visual": "a dull silver space telescope tube tilted alone in black space near a small red star"},
                           {"text": "661 గ్యాస్‌లు|దొంగ ఎవరు?", "visual": "long shelves of small sealed glass bottles in a dim laboratory, one bottle standing forward"}],
    "thumbnail_design": {
        "subject": "an ancient alien being rising from dark sea water, tall elongated bald skull with cracked bony plates, huge slanted glossy black eyes, tiny nose, thin closed mouth, long sinewy neck, "
                   "wet weathered grey-green skin with water drops, head and shoulders portrait facing the camera straight on, whole head inside the frame with empty space above and on both sides, "
                   "ordinary soft daylight from the left, plain dark background",
        "subject_style": "creature",
        "scene": "realistic photograph of a wide grey-blue ocean with long heavy waves under a pale hazy sky, one dim red sun low near the horizon on the left, natural muted colours, no land, "
                 "empty calm sky on the right, deep focus",
        "big": [["PLANET ", "white"], ["K2-18b", "yellow"]], "label": "ఆ సముద్రంలో ALIENS ఉన్నారా?", "tag": "NASA WEBB  |  LEO", "chips": [["124", "LIGHT YEARS"], ["8.6x", "EARTH'S MASS"]],
        "photos": [{"search": "File:" + WGOLD, "title_has": "James Webb Primary Mirror", "caption": "REAL: WEBB MIRROR"},
                   {"search": "File:" + KBACK, "title_has": "Backside of the Kepler", "caption": "REAL: KEPLER"}]},
    "description": [
        "మన సముద్రం వాసనకి కారణమైన ఒక గ్యాస్, నూట ఇరవై నాలుగు లైట్ ఇయర్స్ దూరంలో ఉన్న కే టూ ఎయిటీన్ బీ గ్రహం గాలిలో కనిపించిందా? విరిగిన కెప్లర్ టెలిస్కోప్ ఆ గ్రహాన్ని ఎలా పట్టుకుంది, జేమ్స్ వెబ్ దాని గాలిని ఎలా చదివింది... ఈ వీడియోలో చూడండి.",
        "కేంబ్రిడ్జ్ టీమ్ ఏం చెప్పింది, మిగతా సైంటిస్ట్స్ ఎందుకు ఒప్పుకోలేదు, ప్రాణం లేకుండానే ఆ గ్యాస్ ఎక్కడెక్కడ దొరికింది: అన్నీ ఆధారాలతో. ప్రాణం దొరికిందని ఇప్పటికి ఎవరూ నిరూపించలేదు.",
        "K2-18b in Telugu: a planet 124 light years away in Leo, 8.6 times the mass of Earth, found in 2015 by Kepler's K2 mission after two of its wheels had failed. In 2023 and 2025 a Cambridge-led team using the James Webb "
        "Space Telescope reported methane, carbon dioxide and hints of dimethyl sulfide (DMS), the gas behind the smell of the sea. Independent teams find the evidence insufficient, and DMS has been found without life on comet 67P, "
        "between the stars and in the laboratory. Life has not been confirmed. Main sources: University of Cambridge; NASA; Nature Astronomy; PNAS; The Astrophysical Journal Letters; BBC; NPR."],
    "tags": ["K2-18b", "K2-18b Telugu", "K2-18b planet", "alien planet Telugu", "aliens Telugu", "James Webb Telugu", "James Webb telescope", "Nikku Madhusudhan", "signs of life", "dimethyl sulfide", "exoplanet Telugu",
             "Hycean planet", "Space Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["సముద్రం వాసన", "విరిగిన టెలిస్కోప్", "గాలిని చదివిన అద్దం", "ప్రాణం వదిలే గ్యాస్", "కథ అడ్డం తిరిగింది", "ప్రాణం లేని చోట", "మనం ఒంటరివాళ్లమా?"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Strongest hints of biological activity - University of Cambridge (2025)", CAM), ("Methane and carbon dioxide on K2-18 b - NASA (2023)", NASA23), ("K2-18 b - NASA Exoplanet Catalog", CAT),
        ("Gas detections and model choice - Nature Astronomy (2025)", WELB), ("Insufficient evidence for DMS and DMDS (2025)", LUQ), ("Water-rich interior of K2-18 b (2025)", HU), ("661 molecules searched (2025)", PICA),
        ("Signs of life in the JWST era - PNAS (2025)", PNAS), ("DMS in a comet (2024)", COMET), ("DMS between the stars - ApJL (2025)", ISM), ("DMS made in the laboratory - ApJL (2024)", REED),
        ("Kepler's wheels - NASA (2013)", WHEEL), ("The smell of the sea - MIT News (2020)", MIT), ("Jocelyn Bell Burnell and pulsars - University of Cambridge", PULS), ("K2-18b - BBC News (2025)", BBC)]],
    "comment": "ఆ గ్రహం మీద ప్రాణం ఉందని మీకు అనిపిస్తోందా? ఉంది, లేదు, ఇంకా తెలియదు... మీ మాట రాయండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["smell"], "to": K["quest"], "title": "వేరే గ్రహం మీద సముద్రం వాసన?! | K2-18b Telugu", "comment": "అక్కడ ప్రాణం ఉందని మీరు నమ్ముతున్నారా?"},
        {"from": K["broken"], "to": K["idea"], "title": "విరిగిన టెలిస్కోప్‌ని కాపాడిన సూర్యుడు! | Kepler Telugu", "comment": "ఇలాంటి ఐడియా మీకు వచ్చేదా?"},
        {"from": K["rock"], "to": K["whomade"], "title": "ప్రాణం లేని చోట అదే గ్యాస్! | Comet 67P Telugu", "comment": "అంత గ్యాస్‌ని ఎవరు తయారు చేస్తున్నారని మీ గెస్?"},
        {"from": K["sea"], "to": K["steam"], "title": "అక్కడ ఉన్నది నీళ్లా, లావానా? | K2-18b Telugu", "comment": "నీళ్లా, లావానా, గ్యాసా? మీ ఓటు దేనికి?"}],
    "more_shorts": [
        {"from": K["name"], "to": K["how"], "title": "మన ముత్తాతల కాలపు వెలుగు! | K2-18b Distance Telugu", "comment": "ఇంత దూరం మనిషి ఎప్పటికైనా వెళ్ళగలడా?"},
        {"from": K["gold"], "to": K["first"], "title": "గ్రహం గాలిని చదివే బంగారు అద్దం! | James Webb Telugu", "comment": "ఈ బంగారు అద్దం గురించి మీకు ముందే తెలుసా?"},
        {"from": K["full"], "to": K["sign"], "title": "సముద్రం వాసన వెనక ఎవరున్నారు? | Telugu Science", "comment": "బీచ్ వాసన మీకు ఏం గుర్తు చేస్తుంది?"},
        {"from": K["taylor"], "to": K["many"], "title": "ఏలియన్స్ గుర్తు ఒక తిన్నని గీతా? | K2-18b Telugu", "comment": "ఇద్దరిలో మీరు ఎవరి మాట నమ్ముతారు?"},
        {"from": K["before"], "to": K["only"], "title": "ఒకసారి మోసం చేసిన గ్రహం! | K2-18b Telugu", "comment": "మళ్ళీ మోసం చేస్తోందని మీకు అనిపిస్తోందా?"},
        {"from": K["green"], "to": K["nobel"], "title": "చిన్న ఆకుపచ్చ మనుషుల సిగ్నల్! | Little Green Men Telugu", "comment": "ఆ ప్రైజ్ జోసెలిన్ బెల్‌కి రావాల్సిందేనా?"}],
})
