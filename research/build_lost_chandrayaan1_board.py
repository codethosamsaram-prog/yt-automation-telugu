"""Builds boards/queue/lost-chandrayaan-1.json (space category, ISRO FIRST lead 1, 2026-12-29).

    python research/build_lost_chandrayaan1_board.py [queue_order]

ANGLE: India's first Moon craft went silent at 1:30 am on 29 August 2009 and was written off as lost. In July 2016 a
NASA radar in a California desert caught its echo, about 380,000 km away, half an orbit from where everyone thought it
was. Misconception vs reality (technique from research/DAILY_FINDS.md 2026-12-28): "Chandrayaan-1 failed" against what
it really did (312 days, 3,400+ orbits, ~95% of its goals, the water discovery).
Every source below was opened on 2026-12-29. Left out: the tricolour on the impact probe (no strong page opened says it;
the ISRO release survives only on ScienceDaily), the name of ISRO's project director, the number of countries "on the
Moon" (sources count differently), any claim about where the craft is TODAY (no report after 2017 was found; the script
says so). No AI likeness of any real person: engineers only from behind.
"""
import sys

from board_dsl import Board, doc, check, geomap, split

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="astronauts, faces, flames or smoke in vacuum, readable text, logos, flags, cartoon look, famous faces, magic glow, "
                "light beams, sparks, Buddha statues, aliens, extra solar panels")
S, B, C = b.ai, b.beat, b.claim


def P(name, cue=""):
    """One exact, looked-at Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, n, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": n, "pick": 1}


def PC(name, subject, moment, setting, light, clip, hero=False, cue=""):
    """A clip made from a REAL photo of a place or object (never a person)."""
    s = {"search": "File:" + name, "pick": 1, "sources": ["wikimedia"], "motion": b._move(),
         "still": {"subject": subject, "moment": moment, "people": "no people visible", "setting": setting,
                   "weather": "clear dry air", "light": light, "camera": "wide shot, 24 mm lens", "grade": "natural colours, realistic documentary photograph",
                   "details": "the real structure exactly as in the photo", "avoid": "moving or bending dish, extra dishes, beams of light, text, people, cartoon look"},
         "clip": dict(zip(("t0", "t1", "t2", "camera", "physics", "sound"), clip)), "clip_from": "photo"}
    if hero:
        s["hero"] = True
    if cue:
        s["cue"] = cue
    return s


CRAFT = ("a small cube-shaped lunar orbiter wrapped in crinkled gold foil, one flat dark-blue solar panel on a short arm, "
         "one small round dish antenna on a thin boom")
SPACE = dict(setting="black space close above the grey cratered Moon, the curved lunar horizon below", weather="no air, perfectly still vacuum",
             light="hard white sunlight from one side, deep black shadows, the light stays steady", grade="cold greys and blacks with warm gold highlights, realistic space documentary look",
             people="no people visible")
ROOM = dict(setting="a small Indian satellite control room at night in 2009: rows of desks, old square monitors with plain green curves, a big dark wall screen",
            weather="still air indoors", light="blue monitor glow and small warm desk lamps", grade="teal shadows, warm highlights, tense documentary look",
            people="Indian engineers in their 30s-50s in cotton shirts, seen only from behind, faces not visible")
DESERT = dict(setting="the Mojave desert in California: dry brown hills, low creosote bushes, one huge white radio dish on a steel mount",
              weather="dry clear night air", light="cold starlight and one small warm lamp at the dish base", grade="deep blue night, natural look, fine grain",
              people="no people visible")
LAB = dict(setting="a bright Indian spacecraft clean room in 2008: white walls, a steel stand, cables on the floor", weather="still filtered air",
           light="even white overhead light", grade="clean whites with gold foil highlights, realistic documentary look",
           people="engineers in white clean-room suits and caps, seen from behind, faces not visible")
NIGHT = dict(setting="a quiet Telugu town terrace at night, a water tank, a coconut tree, tiled roofs around", weather="warm clear night",
             light="moonlight and one small yellow bulb", grade="deep blue night with warm yellow lamp light, natural look",
             people="no people visible")

ISRO = "https://www.isro.gov.in/Chandrayaan_1.html"
ISROS = "https://www.isro.gov.in/Chandrayaan-1_science.html"
NASA = "https://science.nasa.gov/mission/chandrayaan-1/"
JPL = "https://www.jpl.nasa.gov/news/new-nasa-radar-technique-finds-lost-lunar-spacecraft/"
SMITH = "https://www.smithsonianmag.com/smart-news/nasa-finally-found-lost-lunar-orbiter-180962521/"
SPC = "https://www.space.com/35999-lost-indian-moon-probe-found-radar.html"
ESA = "https://esa.int/Science_Exploration/Space_Science/Chandrayaan-1_loses_radio_contact"
AP = "https://abcnews.go.com/Technology/story?id=8457652"
W09 = "https://www.jpl.nasa.gov/news/nasa-instruments-reveal-water-molecules-on-lunar-surface/"
BROWN = "https://archive2.news.brown.edu/2007-2015/articles/2009/09/moonwater.html"
ICE18 = "https://www.jpl.nasa.gov/news/ice-confirmed-at-the-moons-poles/"
HAWAII = "https://manoa.hawaii.edu/news/article.php?aId=9457"
SD17 = "https://www.sciencedaily.com/releases/2017/03/170312102758.htm"   # JPL release, reprinted
SAR = "https://science.nasa.gov/missions/mini-rf/nasa-radar-finds-ice-deposits-at-moons-north-pole/"
SMITH10 = "https://www.smithsonianmag.com/daily-planet/ice-at-the-north-pole-of-the-moon-154952473/"
SD08 = "https://sciencedaily.com/releases/2008/11/081117132956.htm"   # ISRO's own release, reprinted
PLAN08 = "https://www.planetary.org/articles/1740"

# ================================================================ 0 HOOK
b.look(search="File:Chandrayaan-1-01.jpg", **SPACE)
B("silent", "చంద్రుడి చుట్టూ తిరుగుతున్న మన మొదటి స్పేస్‌క్రాఫ్ట్... ఒక రాత్రి సడన్‌గా మూగబోయింది.",
  "Chandrudi chuttoo thiruguthunna mana modhati spacecraft... oka raathri sudden gaa moogaboyindhi.", 0, [
    S(CRAFT + ", drifting alone in the dark above the Moon", "the craft goes quiet over the Moon", "crinkled gold foil catching one edge of sunlight, tiny craters far below",
      "medium wide shot, 35 mm lens, craft on the left third", label="SILENT", te="మౌనం", hero=True, frm="still", clip=(
          "the gold craft hangs still above the grey Moon, stars behind it.",
          "a soft line of sunlight slides slowly across the gold foil.",
          "the camera moves a little closer, the light stays steady to the end.",
          "very slow push in", "vacuum: nothing drifts, the craft stays rigid", "a low quiet hum"))])
B("byalalu", "బెంగళూరు దగ్గర ఉన్న మన పెద్ద యాంటెన్నాకి, దాని నుంచి ఒక్క సిగ్నల్ కూడా రాలేదు.",
  "Bengaluru dhaggara unna mana pedda antenna ki, dhaani nunchi okka signal koodaa raaledhu.", 0, [
    S("one huge round radio dish antenna on a grassy hill under the night sky, pointed up at a bright Moon", "the dish waits for a voice",
      "steel lattice under the dish, a small guard cabin with one lamp", "wide low shot, 24 mm lens", **{**NIGHT, "setting": "a rocky hill near Bengaluru with scrub and boulders"}),
    S("an old square monitor in a dark room showing one flat green line", "the line stays flat", "dust on the screen, a cold cup of tea, a pen",
      "tight close-up, 85 mm lens", cue="సిగ్నల్", **{**ROOM, "people": "no people visible"})])
B("proof", "ఇస్రో వెబ్‌సైట్‌లోనే ఉంది చూడండి. కమ్యూనికేషన్ పోయింది, మిషన్ అక్కడితో ముగిసింది.",
  "ISRO website lone undhi choodandi. Communication poyindhi, mission akkaditho mugisindhi.", 0,
  scene=doc("Chandrayaan-1", "ISRO: " + ISRO, "CONTACT LOST",
            ["The satellite made more than 3400 orbits around the moon and the mission was concluded when the communication with the spacecraft was lost on August 29, 2009."],
            "the mission was concluded when the communication with the spacecraft was lost on August 29, 2009."),
  search="File:Chandrayaan-1-01.jpg", reveal=True)
B("name", "దాని పేరు చంద్రయాన్ వన్. అది ఎక్కడ ఉందో, ఎవరికీ తెలియదు.",
  "Dhaani peru Chandrayaan one. Adhi ekkada undho, evarikee theliyadhu.", 0, [
    P("Chandrayaan-1-01.jpg"), P("Chandrayaan-1-03.jpg#10", cue="ఎవరికీ")])
B("seven", "ఏడేళ్లు గడిచాయి. అప్పుడు అమెరికాలోని ఒక ఎడారిలో, ఒక పెద్ద డిష్ చంద్రుడి వైపు తిరిగింది.",
  "Edellu gadichaayi. Appudu Americaloni oka edaarilo, oka pedda dish chandrudi vaipu thirigindhi.", 0, [
    PC("Goldstone DSN antenna.jpg", "a giant radio dish antenna in silhouette against an orange evening sky over desert hills", "the dish faces the sky at dusk",
       "the Goldstone desert in California, dark hills on the horizon", "low orange evening sun behind clouds, the light stays steady",
       ("the giant dish stands dark against the glowing evening clouds.", "the clouds drift slowly behind the dish.", "the camera moves a little closer to the dish, the light stays steady to the end.",
        "very slow push in", "the dish and its mount stay completely still, only the clouds move", "soft desert wind"), hero=True)])
B("echo", "అది పంపిన తరంగాలు, చీకట్లో తిరుగుతున్న ఏదో ఒక చిన్న వస్తువుకి తగిలి వెనక్కి వచ్చాయి.",
  "Adhi pampina tharangaalu, cheekatlo thiruguthunna edho oka chinna vasthuvuki thagili venakki vachchaayi.", 0, [
    S(CRAFT + ", very small against the huge grey Moon below it", "something small is out there", "the craft only a few pixels of gold over the dark limb",
      "very wide shot, 24 mm lens"), P("Goldstone Antenna (radar-goldstone-16a070).jpg", cue="వెనక్కి")], reveal=True)
B("nasaq", "నాసా తర్వాత ఇలా చెప్పింది. దాన్ని వెతకడానికి, కొంచెం డిటెక్టివ్ పని చేయాల్సి వచ్చిందట.",
  "NASA tharvaatha ilaa cheppindhi. Dhaanni vethakadaaniki, konchem detective pani cheyaalsi vachchindhatta.", 0,
  scene=doc("New NASA Radar Technique Finds Lost Lunar Spacecraft", JPL, "A LITTLE DETECTIVE WORK",
            ["Finding India's Chandrayaan-1 required a bit more detective work because the last contact with the spacecraft was in August of 2009."],
            "Finding India's Chandrayaan-1 required a bit more detective work", style="news", outlet="NASA JPL", date="9 Mar 2017"),
  search="File:Goldstone DSN antenna.jpg")
B("humble", "నిజం చెప్పాలంటే, ఈ కథ మొదటిసారి చదివినప్పుడు నేనే నమ్మలేదు. రండి, కలిసి చూద్దాం.",
  "Nijam cheppaalante, ee katha modhatisaari chadhivinappudu nene nammaledhu. Randi, kalisi choodhdhaam.", 0, [
    S("a phone screen glowing on a terrace wall at night, a bright full Moon above the water tank", "someone looks up at the Moon",
      "a steel tea glass beside the phone, a moth near the bulb", "medium shot, 35 mm lens", **NIGHT)])
B("promise", "చనిపోయిందనుకున్న ఒక మెషిన్‌ని, చంద్రుడి దగ్గర ఎలా పట్టుకున్నారు? అదే ఈ కథ.",
  "Chanipoyindhanukunna oka machine ni, chandrudi dhaggara elaa pattukunnaaru? Adhe ee katha.", 0, [
    F("moon", 1, "FullMoon2010.jpg#15"), P("FullMoon2010.jpg#35", cue="పట్టుకున్నారు")])
B("gift", "దాన్ని కోల్పోయే ముందు, అది మనకి ఒక పెద్ద గిఫ్ట్ కూడా ఇచ్చి వెళ్ళింది. అదీ చెప్తాను.",
  "Dhaanni kolpoye mundhu, adhi manaki oka pedda gift koodaa ichchi vellindhi. Adhee cheppthaanu.", 0, [
    S("a single small drop of water resting on grey lunar dust in deep shadow", "a gift from the Moon", "fine grey grains, a tiny reflection of starlight in the drop",
      "macro close-up, 100 mm lens", label="A GIFT", te="ఒక బహుమతి", **SPACE)])

# ================================================================ 1 FAILED?
b.look(search="File:PSLV-C11 launch2.jpg")
B("myth", "చాలా మంది అనుకునేది ఒక్కటే. చంద్రయాన్ వన్ ఫెయిల్ అయింది అని.",
  "Chaalaa mandhi anukunedhi okkate. Chandrayaan one fail ayindhi ani.", 1, [
    S("an old 2009 newspaper lying folded on a wooden table under a lamp, headline turned away from the camera", "everyone heard the same thing",
      "a cup of filter coffee, reading glasses, soft dust", "high three-quarter angle, 28 mm lens", label="FAILED?", te="ఫెయిల్ అయిందా?",
      **{**ROOM, "setting": "a small middle-class Indian living room in 2009", "people": "no people visible"})])
B("other", "కానీ లెక్క వేరే ఉంది. ఆ లెక్క చూస్తే, మీరే ఆశ్చర్యపోతారు.",
  "Kaani lekka vere undhi. Aa lekka chooste, meere aashcharyapothaaru.", 1, [P("Chandrayaan-1-02.jpg")])
B("ask", "చంద్రుడి దగ్గర ఒక మెషిన్ ఎలా తప్పిపోతుంది? దానికి మూడు కారణాలు ఉన్నాయి.",
  "Chandrudi dhaggara oka machine elaa thappipothundhi? Dhaaniki moodu kaaranaalu unnaayi.", 1, [
    S(CRAFT + " seen from far away, a tiny speck of gold next to the bright Moon", "how can it get lost", "the craft almost lost in the glare of the Moon",
      "very wide shot, 24 mm lens", **SPACE)])
B("glare", "మొదటి కారణం, చంద్రుడి వెలుగే. ఆ మెరుపులో ఒక చిన్న పెట్టె, టెలిస్కోప్‌కి కనిపించదు.",
  "Modhati kaaranam, chandrudi veluge. Aa merupulo oka chinna petti, telescope ki kanipinchadhu.", 1,
  scene=split("File:FullMoon2010.jpg#50", "THE MOON'S GLARE", "File:Chandrayaan-1-01.jpg#60", "A 1.5 M CRAFT"), search="File:FullMoon2010.jpg#50")
B("lumps", "రెండో కారణం ఇంకా గమ్మత్తు. చంద్రుడి గ్రావిటీ, అన్ని చోట్లా ఒకేలా ఉండదు.",
  "Rendo kaaranam inkaa gammaththu. Chandrudi gravity, anni chotlaa okelaa undadhu.", 1, [
    S("the grey cratered Moon seen from orbit with a few wide dark round lava plains", "the Moon pulls unevenly", "dark round plains, bright young craters",
      "wide high angle, 35 mm lens", label="MASCONS", **SPACE)])
B("mascon", "లోపల కొన్ని బరువైన ముద్దలు ఉంటాయి. అవి దగ్గరగా వెళ్ళే దేన్నైనా, కొంచెం కొంచెం లాగుతాయి.",
  "Lopala konni baruvaina muddhalu untaayi. Avi dhaggaragaa velle dhennainaa, konchem konchem laaguthaayi.", 1, [
    S("a cut-away view of the Moon's grey crust showing one dense dark lump of rock deep under a round crater", "a heavy lump under the crust",
      "layered grey rock, the round crater above, no labels", "side view, 50 mm lens", **SPACE)])
B("crash", "కొన్నేళ్ళకి ఆ లాగుడు వల్ల, ఆ మెషిన్ దారి మారొచ్చు. చంద్రుడి మీద కూలిపోవచ్చు కూడా.",
  "Konnellaki aa laagudu valla, aa machine dhaari maarochchu. Chandrudi meedha koolipovachchu koodaa.", 1, [
    S("a long thin trail of grey dust rising slowly from a fresh small crater on the Moon", "it could even fall", "fine dust hanging in the airless dark, sharp shadows",
      "wide shot, 35 mm lens", **SPACE)])
B("silent2", "మూడో కారణం సింపుల్. అది ఇక మాట్లాడదు. తను ఎక్కడ ఉందో, తనే చెప్పలేదు.",
  "Moodo kaaranam simple. Adhi ika maatlaadadhu. Thanu ekkada undho, thane cheppaledhu.", 1,
  scene=check("WHY IT GETS LOST", ("చంద్రుడి మెరుపు", True, 0.5), ("గ్రావిటీ ముద్దలు", True, 1.5), ("సిగ్నల్ లేదు", True, 2.5)), search="File:Chandrayaan-1.jpg")
B("so", "అందుకే దాన్ని లాస్ట్ అని రాసేశారు. మరి ఏడేళ్ళ తర్వాత, అది ఎలా దొరికింది?",
  "Andhuke dhaanni lost ani raasesaaru. Mari edella tharvaatha, adhi elaa dhorikindhi?", 1, [
    S("an empty desk chair in front of a dark monitor, a desk lamp switched off", "the file is closed", "a closed paper folder on the desk, cable on the floor",
      "medium shot, 35 mm lens", **{**ROOM, "people": "no people visible"})])
B("start", "అది తెలియాలంటే, దాని కథ మొదటి రోజు నుంచి చెప్పాలి.",
  "Adhi theliyaalante, dhaani katha modhati roju nunchi cheppaali.", 1, [P("PSLV-C11 launch1.jpg#10")])
B("launch", "టూ థౌజండ్ ఎయిట్, అక్టోబర్ ఇరవై రెండు. శ్రీహరికోట నుంచి, పీ ఎస్ ఎల్ వీ రాకెట్ పైకి లేచింది.",
  "Two thousand eight, October iravai rendu. Sriharikota nunchi, PSLV rocket paiki lechindhi.", 1, [
    F("rocket launch", 1, "PSLV-C11 launch2.jpg"), P("PSLV-C11 launch2.jpg", cue="రాకెట్")], reveal=True)
B("first", "ఇండియా నుంచి భూమి కక్ష్య దాటి, చంద్రుడి దాకా వెళ్ళిన మొదటి మిషన్ ఇదే.",
  "India nunchi bhoomi kakshya dhaati, chandrudi dhaakaa vellina modhati mission idhe.", 1, [
    P("PSLV-C11 launch1.jpg"), F("earth from space", 1, "Looking Homeward (3003323872).jpg", cue="చంద్రుడి")])
B("pad", "లాంచ్‌కి ముందు రాత్రి, లైట్ల మధ్య ఆ రాకెట్ ఇలా నిలబడి ఉంది.",
  "Launch ki mundhu raathri, lightla madhya aa rocket ilaa nilabadi undhi.", 1, [P("PSLV-C11 SLP.jpg")])
B("map0", "బంగాళాఖాతం ఒడ్డున శ్రీహరికోట. పైకి వెళ్ళాక ఆ స్పేస్‌క్రాఫ్ట్‌ని నడిపింది, బెంగళూరు దగ్గర టీమ్.",
  "Bangaalaakhaatham odduna Sriharikota. Paiki vellaaka aa spacecraft ni nadipindhi, Bengaluru dhaggara team.", 1,
  scene=geomap([([80.2304, 13.7199], "SRIHARIKOTA", 0.5), ([77.3686, 12.9025], "BYALALU", 1.8), ([77.5946, 12.9716], "BENGALURU", 2.6)]),
  search="File:PSLV-C11 SLP.jpg")
B("eleven", "దాని లోపల పదకొండు సైన్స్ పరికరాలు. ఇండియావి ఐదు, మిగతావి వేరే దేశాలవి.",
  "Dhaani lopala padhakondu science parikaraalu. Indiavi aidhu, migathaavi vere dheshaalavi.", 1, [
    P("Chandrayaan-1-01.jpg#8"), P("Moon Mineralogy Mapper left.jpg", cue="వేరే")], callout="11", callout_sub="పరికరాలు")
B("six", "అమెరికా, బ్రిటన్, జర్మనీ, స్వీడన్, బల్గేరియా. అందరూ మన రాకెట్ మీద నమ్మకం పెట్టారు.",
  "America, Britain, Germany, Sweden, Bulgaria. Andharoo mana rocket meedha nammakam pettaaru.", 1,
  scene=check("11 INSTRUMENTS", ("ఇండియా: 5", True, 0.4), ("అమెరికా, బ్రిటన్", True, 1.2), ("జర్మనీ, స్వీడన్", True, 2.0), ("బల్గేరియా", True, 2.8)),
  search="File:Chandrayaan-1-01.jpg")
B("world", "అంటే మొదటి మూన్ మిషన్‌కే, ప్రపంచం మనతో కలిసి చంద్రుడి వైపు చూసింది.",
  "Ante modhati Moon mission ke, prapancham manatho kalisi chandrudi vaipu choosindhi.", 1, [
    F("night sky stars", 2, "FullMoon2010.jpg#25"), P("Chandryaan1modelatNSPD24TVM2.jpg", cue="ప్రపంచం")])
B("mass", "మొత్తం బరువు వెయ్యి మూడు వందల ఎనభై కిలోలు. అంటే, దాదాపు ఒక మామూలు కారు అంత.",
  "Mottham baruvu veyyi moodu vandhala enabhai kilolu. Ante, dhaadhaapu oka maamoolu car antha.", 1, [
    P("Chandrayaan-1-03.jpg"), S("a plain white family sedan car parked on a quiet Hyderabad street in the evening", "about as heavy as a family car",
                                 "wet road, a tea stall light far behind", "medium shot, 35 mm lens", cue="కారు",
                                 **{**NIGHT, "setting": "a quiet Hyderabad street with low shops"})], callout="1,380", callout_sub="కిలోలు")

# ================================================================ 2 THE BOX THAT FELL
b.look(search="File:Chandrayaan-1-MIP1.jpg", **SPACE)
B("climb", "అది ఒక్కసారిగా చంద్రుడి దగ్గరికి వెళ్ళలేదు. భూమి చుట్టూ తిరుగుతూ, దారిని పెంచుకుంటూ వెళ్ళింది.",
  "Adhi okkasaarigaa chandrudi dhaggariki vellaledhu. Bhoomi chuttoo thiruguthoo, dhaarini penchukuntoo vellindhi.", 2, [
    S(CRAFT + " with the blue Earth large behind it", "it climbs away from home", "the thin blue edge of the atmosphere, clouds over the ocean",
      "medium wide shot, 35 mm lens", setting="black space above the blue Earth", light="bright sunlight from one side, the light stays steady"),
    F("satellite orbit", 1, "Looking Homeward (3003323872).jpg", cue="దారిని")])
B("loops", "ప్రతిసారి ఇంజిన్ కొంచెం మండించారు. అలా మెట్టు మెట్టుగా, ఆ దారిని చంద్రుడి దాకా సాగదీశారు.",
  "Prathisaari engine konchem mandinchaaru. Alaa mettu mettugaa, aa dhaarini chandrudi dhaakaa saagadheesaaru.", 2, [
    S(CRAFT + " far out in space, a long thin curved path of tiny dots behind it back towards the blue Earth", "step by step towards the Moon",
      "the Earth small behind, the Moon bright ahead", "very wide shot, 24 mm lens", setting="black space between the Earth and the Moon",
      light="bright sunlight from one side, the light stays steady")])
B("lunarorb", "నవంబర్ ఎనిమిదిన, చంద్రుడు దాన్ని పట్టుకున్నాడు. అది చంద్రుడి ఆర్బిట్‌లోకి చేరింది.",
  "November enimidhina, chandrudu dhaanni pattukunnaadu. Adhi chandrudi orbit loki cherindhi.", 2, [
    S(CRAFT + " sliding into the shadow side of the Moon", "the Moon catches it", "the dark lunar limb, a thin bright crescent edge",
      "medium shot, 50 mm lens", label="NOV 8, 2008")])
B("100km", "తర్వాత నెమ్మదిగా కిందికి దిగి, చంద్రుడి నేల నుంచి వంద కిలోమీటర్ల ఎత్తులో సెటిల్ అయింది.",
  "Tharvaatha nemmadhigaa kindhiki dhigi, chandrudi nela nunchi vandha kilometerla etthulo settle ayindhi.", 2, [
    P("On the Way Down (3036669129).jpg"), F("moon surface", 1, "FullMoon2010.jpg", cue="వంద")], callout="100 KM", callout_sub="ఎత్తు")
B("hyd", "అంటే, హైదరాబాద్ నుంచి నల్గొండ దాకా ఉన్నంత దూరం. చంద్రుడికి అంత దగ్గరగా.",
  "Ante, Hyderabad nunchi Nalgonda dhaakaa unnantha dhooram. Chandrudiki antha dhaggaragaa.", 2, [
    S("a long empty highway at dawn through dry Telangana fields with rocky hills ahead", "that is how close it flew", "palm trees, white road markings, mist low on the fields",
      "wide shot, 24 mm lens", **{**NIGHT, "setting": "a highway in Telangana", "light": "soft blue dawn light"})])
B("box", "మన చంద్రయాన్ నుంచి ఒక చిన్న పెట్టె విడిపోయింది. నవంబర్ పధ్నాలుగున. దాని పేరు, మూన్ ఇంపాక్ట్ ప్రోబ్.",
  "Mana Chandrayaan nunchi oka chinna petti vidipoyindhi. November padhnaalugunaa. Dhaani peru, Moon Impact Probe.", 2, [
    P("Chandrayaan-1-MIP2.jpg"), P("Chandrayaan-1-MIP1.jpg", cue="ఇంపాక్ట్")], reveal=True)
B("three", "ఆ పెట్టెలో మూడు పరికరాలు. ఒక వీడియో కెమెరా, ఒక రాడార్ ఆల్టిమీటర్, ఒక మాస్ స్పెక్ట్రోమీటర్.",
  "Aa pettelo moodu parikaraalu. Oka video camera, oka radar altimeter, oka mass spectrometer.", 2,
  scene=check("MOON IMPACT PROBE", ("వీడియో కెమెరా: ఫోటోలు", True, 0.6), ("రాడార్ ఆల్టిమీటర్: ఎత్తు", True, 1.6), ("మాస్ స్పెక్ట్రోమీటర్: గాలి", True, 2.6)),
  search="File:Chandrayaan-1-MIP1.jpg")
B("fall", "దాని పని ఒక్కటే. చంద్రుడి మీద పడిపోవడం. కానీ పడుతూ పడుతూ, ఫోటోలు తీయడం.",
  "Dhaani pani okkate. Chandrudi meedha padipovadam. Kaani paduthoo paduthoo, photos theeyadam.", 2, [
    S("a small box-shaped probe with gold foil seen from above, far over a wide field of grey craters", "the probe falls towards the Moon",
      "the box small against the grey ground, long crater shadows", "high angle looking down, 35 mm lens", frm="still", clip=(
          "the small box hangs high above the grey craters.",
          "the craters below come a little closer as the camera sinks slowly.",
          "the box stays in the centre, the light stays steady to the end.",
          "slow downward drift", "the box does not spin, no dust, no flame", "silence"))])
B("25min", "ఇరవై అయిదు నిమిషాలు అది పడుతూనే ఉంది. ఎత్తు కొలుస్తూ, గాలిని చెక్ చేస్తూ.",
  "Iravai aidhu nimishaalu adhi paduthoone undhi. Etthu kolusthoo, gaalini check chesthoo.", 2, [
    P("On the Way Down (3036669129).jpg#40")], callout="25", callout_sub="నిమిషాలు")
B("lesson1", "ఆ ఆల్టిమీటర్‌తో, తర్వాత చంద్రుడి మీద మెల్లగా దిగే టెక్నాలజీ టెస్ట్ చేశారు.",
  "Aa altimeter tho, tharvaatha chandrudi meedha mellagaa dhige technology test chesaaru.", 2, [
    P("Chandrayaan-1-MIP1.jpg#30")])
B("hit", "రాత్రి ఎనిమిదిన్నర దాటాక, అది దక్షిణ ధ్రువం దగ్గర షాకిల్టన్ క్రేటర్ పక్కన పడింది.",
  "Raathri enimidhinnara dhaataaka, adhi dhakshina dhruvam dhaggara Shackleton crater pakkana padindhi.", 2, [
    S("the rim of a deep round crater at the lunar south pole, its floor in total black shadow", "it lands by the dark crater",
      "a faint fresh mark on the rim, low sun on the far wall", "wide low angle, 24 mm lens", label="SHACKLETON CRATER")])
B("touch", "మన దేశంలో తయారైన ఒక వస్తువు, మొదటిసారి చంద్రుడిని తాకింది.",
  "Mana dheshamlo thayaaraina oka vasthuvu, modhatisaari chandrudini thaakindhi.", 2, [P("Chandrayaan-1-MIP2.jpg#20")])
B("hint", "పడుతూ అది పంపిన డేటాలో, ఒక చిన్న హింట్ ఉంది. అక్కడ నీటి ఆనవాళ్ళు!",
  "Paduthoo adhi pampina data lo, oka chinna hint undhi. Akkada neeti aanavaallu!", 2,
  scene=doc("Chandrayaan-1 Science", "ISRO: " + ISROS, "A FIRST HINT OF WATER",
            ["Direct’ evidence for water (H2O) in the sunlit ambience from CHACE on MIP of Chandrayaan-I."],
            "evidence for water (H2O) in the sunlit ambience"), search="File:Chandrayaan-1-MIP2.jpg#40")
B("hintq", "ఆ హింట్ నిజమేనా? దానికి జవాబు, ఆ పెట్టె కాదు. పైన తిరుగుతున్న ఆ మెషిన్ ఇవ్వాలి.",
  "Aa hint nijamenaa? Dhaaniki javaabu, aa petti kaadhu. Paina thiruguthunna aa machine ivvaali.", 2, [
    S(CRAFT + " passing high over the south pole", "the orbiter must answer", "long shadows across the polar craters below", "high angle, 35 mm lens")])

# ================================================================ 3 HEAT, THEN DARK
b.look(search="File:Chandrayaan-1.jpg", **SPACE)
B("trouble", "చంద్రుడి దగ్గరే, కథ అడ్డం తిరిగింది. నవంబర్ చివర నుంచి, దాని లోపల వేడి పెరిగిపోయింది.",
  "Chandrudi dhaggare, katha addam thirigindhi. November chivara nunchi, dhaani lopala vedi perigipoyindhi.", 3, [
    S(CRAFT + " in harsh full sunlight, the gold foil glaring", "it gets too hot", "heat shimmer on nothing, hard white light on one side, black on the other",
      "medium shot, 50 mm lens", label="TOO HOT", te="విపరీతమైన వేడి")], reveal=True)
B("onebyone", "ఒక టైమ్‌లో ఒకే ఒక్క పరికరం నడపాల్సి వచ్చింది. మిగతావి ఆపేసి.",
  "Oka time lo oke okka parikaram nadapaalsi vachchindhi. Migathaavi aapesi.", 3, [
    S("a row of small switches on an old control panel, all down except one", "only one at a time", "worn steel switches, one small green lamp lit",
      "tight close-up, 85 mm lens", **{**ROOM, "people": "no people visible"})])
B("200km", "టూ థౌజండ్ నైన్ మేలో, దాని ఎత్తు వంద నుంచి రెండు వందల కిలోమీటర్లకి పెంచారు.",
  "Two thousand nine May lo, dhaani etthu vandha nunchi rendu vandhala kilometerlaki penchaaru.", 3, [
    S(CRAFT + " higher above the Moon, the whole curved limb visible below", "they lift it higher", "more of the Moon visible below, calm dark sky",
      "wide shot, 35 mm lens"), P("Chandrayaan-1-02.jpg#40", cue="పెంచారు")], callout="200 KM", callout_sub="కొత్త ఎత్తు")
B("why200", "కారణం, వేడిని తట్టుకోవడానికే అని నాసా అంచనా. కానీ ఇంకో పెద్ద దెబ్బ వచ్చింది.",
  "Kaaranam, vedini thattukovadaanike ani NASA anchanaa. Kaani inko pedda dhebba vachchindhi.", 3, [P("Chandrayaan-1-03.jpg#30")])
B("stars", "అది దారి తెలుసుకునేది నక్షత్రాలని చూసి. అందుకు స్టార్ సెన్సర్ అనే కళ్ళు ఉన్నాయి.",
  "Adhi dhaari thelusukunedhi nakshathraalani choosi. Andhuku star sensor ane kallu unnaayi.", 3, [
    F("stars night sky", 1, "FullMoon2010.jpg#45"), P("Chandrayaan-1.jpg", cue="స్టార్")])
B("blind", "తొమ్మిది నెలలకి ఆ సెన్సర్ పోయింది. బ్యాకప్ సెన్సర్ కూడా, ఆ తర్వాత కొన్నాళ్ళకే పోయింది.",
  "Thommidhi nelalaki aa sensor poyindhi. Backup sensor koodaa, aa tharvaatha konnaallake poyindhi.", 3,
  scene=check("ITS EYES", ("స్టార్ సెన్సర్", False, 0.6), ("బ్యాకప్ సెన్సర్", False, 1.8), ("గైరోస్కోప్‌లు", True, 3.0)), search="File:Chandrayaan-1.jpg#20", reveal=True)
B("gyro", "మన టీమ్ తల పట్టుకుంది, కానీ వదల్లేదు. గైరోస్కోప్‌లతో దాన్ని పట్టి ఉంచారు. కానీ ఎన్ని రోజులు?",
  "Mana team thala pattukundhi, kaani vadhalledhu. Gyroscope latho dhaanni patti unchaaru. Kaani enni rojulu?", 3, [
    S("engineers leaning over a desk full of printed orbit charts under a lamp", "they keep it pointing the right way", "pencils, a calculator, a steel tea glass",
      "over-the-shoulder shot, 35 mm lens", **ROOM)])
B("night", "చంద్రయాన్ ఆఖరి రాత్రి. ఆగస్ట్ ఇరవై ఎనిమిది, ముందు ఆర్బిట్ దాకా డేటా బాగానే వచ్చింది.",
  "Chandrayaan aakhari raathri. August iravai enimidhi, mundhu orbit dhaakaa data baagaane vachchindhi.", 3, [
    S("a monitor showing steady green data lines in a dark control room", "the data still comes in", "a wall clock in the dark, desk lamps",
      "medium shot, 35 mm lens", **ROOM)])
B("130", "తర్వాత ఒంటిగంటన్నరకి... అంతా ఆగిపోయింది. పంపిన కమాండ్స్ కూడా అది తీసుకోలేదు.",
  "Tharvaatha ontigantannaraki... anthaa aagipoyindhi. Pampina commands koodaa adhi theesukoledhu.", 3, [
    S("rows of engineers seen from behind, all looking up at a big wall screen with one flat line", "everything stops at 1:30", "hands on heads, a phone on the desk",
      "wide shot from the back of the room, 24 mm lens", frm="still", clip=(
          "the engineers sit still before the wall screen with its flat line.",
          "one desk lamp flickers once, softly.",
          "the camera moves slowly closer to the screen, the light stays steady to the end.",
          "very slow push in", "no person moves suddenly, faces never turn to the camera", "a low air-conditioner hum"), **ROOM)], reveal=True)
B("esa", "ఆ సమయం యూరప్ స్పేస్ ఏజెన్సీ కూడా రాసి పెట్టింది. ఇదిగో వాళ్ళ మాటల్లోనే.",
  "Aa samayam Europe Space Agency koodaa raasi pettindhi. Idhigo vaalla maatallone.", 3,
  scene=doc("Chandrayaan-1 loses radio contact", ESA, "1:30 AM, 29 AUGUST",
            ["Radio contact with Chandrayaan-1 was lost at 22:00 CEST on 28 August (1:30 local time on 29 August)."],
            "1:30 local time on 29 August", style="news", outlet="ESA", date="1 Sep 2009"),
  search="File:Chandrayaan-1-01.jpg")
B("cause", "అసలు ఏమైంది? ఇస్రో డేటా చెక్ చేసింది. వేడి వల్ల పవర్ సప్లై పోయి ఉండొచ్చు అని నాసా అంచనా.",
  "Asalu emaindhi? ISRO data check chesindhi. Vedi valla power supply poyi undochchu ani NASA anchanaa.", 3,
  scene=doc("Chandrayaan-1 / Moon Impact Probe", "NASA Science: " + NASA, "MOST LIKELY CAUSE",
            ["The most likely cause of the end of the mission was the failure of the power supply due to overheating."],
            "failure of the power supply due to overheating"), search="File:Chandrayaan-1.jpg")
B("nobody", "ఇది ఎవరినో తప్పు పట్టే కథ కాదు. మొదటిసారి చంద్రుడి దగ్గరికి వెళ్ళిన మెషిన్‌కి, ప్రతి రోజూ ఒక కొత్త పరీక్షే.",
  "Idhi evarino thappu patte katha kaadhu. Modhatisaari chandrudi dhaggariki vellina machine ki, prathi rojoo oka kottha pareekshe.", 3, [
    S(CRAFT + " alone in sunlight above the bright Moon", "a first time is always hard", "hard light, soft reflection of the Moon on the foil",
      "medium wide shot, 35 mm lens")])
B("real", "ఇప్పుడు ఆ లెక్క చూద్దాం. ఫెయిల్ అయిందా? లేదా?",
  "Ippudu aa lekka choodhdhaam. Fail ayindhaa? Ledhaa?", 3,
  scene=check("FAILED? THE REAL COUNT", ("312 రోజులు చంద్రుడి దగ్గర", True, 0.5), ("3,400+ చుట్టలు", True, 1.3), ("దాదాపు 95% పనులు పూర్తి", True, 2.1), ("అనుకున్న 2 ఏళ్ళు", False, 2.9)),
  search="File:Chandrayaan-1-01.jpg")
B("312", "మూడు వందల పన్నెండు రోజులు. చంద్రుడి చుట్టూ మూడు వేల నాలుగు వందలకి పైగా చుట్టలు.",
  "Moodu vandhala pannendu rojulu. Chandrudi chuttoo moodu vela naalugu vandhalaki paigaa chuttalu.", 3, [
    F("moon", 2, "FullMoon2010.jpg#55"), P("Chandrayaan-1-01.jpg#20", cue="చుట్టలు")], callout="3,400+", callout_sub="చుట్టలు")
B("95", "అనుకున్నది రెండేళ్ళు. కానీ దాదాపు తొంభై అయిదు శాతం పనులు, అప్పటికే అయిపోయాయి.",
  "Anukunnadhi rendellu. Kaani dhaadhaapu thombhai aidhu shaatham panulu, appatike ayipoyaayi.", 3, [
    S("a paper checklist on a clipboard with almost every line ticked, one pen resting on it", "almost every job done", "blue ink ticks, a paper clip, a steel desk",
      "top-down, 50 mm lens", **{**ROOM, "people": "no people visible"})], callout="95%", callout_sub="పనులు పూర్తి")
B("notfail", "ఒక్క మాటలో, అది ఫెయిల్ కాదు. పని చేసి అలసిపోయిన మెషిన్. మరి అది ఇచ్చిన గిఫ్ట్ ఏంటి?",
  "Okka maatalo, adhi fail kaadhu. Pani chesi alasipoyina machine. Mari adhi ichchina gift enti?", 3, [P("Chandryaan1modelatNSPD24TVM.jpg")])

# ================================================================ 4 WATER
b.look(search="File:Chandrayaan1 Spacecraft Discovery Moon Water.jpg", **SPACE)
B("sep", "సెప్టెంబర్ టూ థౌజండ్ నైన్. అది మూగబోయిన నెల రోజులకి, ఒక వార్త ప్రపంచాన్నే కుదిపేసింది.",
  "September two thousand nine. Adhi moogaboyina nela rojulaki, oka vaartha prapanchaanne kudhipesindhi.", 4,
  scene=doc("Brown Scientists Announce Finding of Water on the Moon", BROWN, "WATER ON THE MOON",
            ["Brown University scientists have made a major discovery: The moon has distinct signatures of water."],
            "The moon has distinct signatures of water.", style="news", outlet="Brown University", date="23 Sep 2009"),
  search="File:Chandrayaan1 Spacecraft Discovery Moon Water.jpg")
B("m3", "దానిపై ఉన్న నాసా పరికరం, ఎం త్రీ. చంద్రుడి నేల మీద నీటి గుర్తులు చూసింది.",
  "Dhaanipai unna NASA parikaram, M three. Chandrudi nela meedha neeti gurthulu choosindhi.", 4, [
    P("Moon Mineralogy Mapper left.jpg#30"), P("Chandrayaan1 Spacecraft Discovery Moon Water.jpg#30", cue="నీటి")], reveal=True)
B("map", "ఈ నీలం రంగు చూడండి. అక్కడే నీటి సంకేతం ఎక్కువ. ధ్రువాల వైపు ఇంకా ఎక్కువ.",
  "Ee neelam rangu choodandi. Akkade neeti sankethm ekkuva. Dhruvaala vaipu inkaa ekkuva.", 4, [
    P("Water Detected at High Latitudes on the Moon.jpg"), P("Chandrayaan1 Spacecraft Discovery Moon Water.jpg#5", cue="ధ్రువాల")])
B("grail", "చంద్రుడి మీద నీళ్ళు... ఇది సైంటిస్ట్స్‌కి ఎన్నో ఏళ్ళ కల. అందుకే అంత పెద్ద వార్త.",
  "Chandrudi meedha neellu... idhi scientists ki enno ella kala. Andhuke antha pedda vaartha.", 4, [
    P("Cassini and Chandrayaan-1 Agree.jpg"), P("More Moon Maps (3119163164).jpg", cue="కల")])
B("two", "ఇంకో రెండు నాసా స్పేస్‌క్రాఫ్ట్‌ల డేటా కూడా, అదే మాట చెప్పింది. కాసినీ, ఎపోక్సీ.",
  "Inko rendu NASA spacecraft la data koodaa, adhe maata cheppindhi. Cassini, EPOXI.", 4, [
    S("a dark grey spacecraft with a big round dish and a long boom passing far from a bright Moon", "a second witness", "the Moon small and bright, stars sharp",
      "wide shot, 35 mm lens")])
B("nolake", "చంద్రుడి మీద చెరువులు ఉన్నాయా? లేదు. సముద్రాలు కూడా లేవు. నాసానే క్లియర్‌గా చెప్పింది.",
  "Chandrudi meedha cheruvulu unnaayaa? Ledhu. Samudhraalu koodaa levu. NASA ne clear gaa cheppindhi.", 4,
  scene=doc("NASA Instruments Reveal Water Molecules on Lunar Surface", W09, "NOT LAKES, NOT PUDDLES",
            ["When we say 'water on the moon,' we are not talking about lakes, oceans or even puddles."],
            "we are not talking about lakes, oceans or even puddles.", style="news", outlet="NASA JPL", date="24 Sep 2009"),
  search="File:Water Detected at High Latitudes on the Moon.jpg")
B("dust", "ఆ నీళ్ళు, మట్టిలో రాళ్ళతో కలిసి ఉన్న అణువులు. పై నేలలో, కొన్ని మిల్లీమీటర్ల లోతులోనే.",
  "Aa neellu, mattilo raallatho kalisi unna anuvulu. Pai nelalo, konni millimeterla lothulone.", 4, [
    S("a close view of grey lunar soil grains with a faint wet sheen on a few of them", "water inside the dust", "tiny glassy beads, sharp grains, no puddles",
      "macro close-up, 100 mm lens", label="IN THE DUST", te="మట్టిలోనే")])
B("ton", "ఒక టన్ను పై మట్టి తవ్వండి. దాదాపు ఒక లీటర్ బాటిల్ నీళ్ళు రావచ్చు, సైంటిస్ట్స్ అంచనా.",
  "Oka tonnu pai matti thavvandi. Dhaadhaapu oka litre bottle neellu raavachchu, scientists anchanaa.", 4, [
    S("one steel water bottle standing on a heap of grey lunar dust", "a ton of soil, one bottle of water", "fine grey dust on the bottle, hard sunlight",
      "medium shot, 50 mm lens"), P("Cassini and Chandrayaan-1 Agree.jpg#40", cue="సైంటిస్ట్స్")], callout="~1 L", callout_sub="టన్ను మట్టికి")
B("ante", "అంటే, ఒక ఎడ్ల బండి నిండా మట్టి జల్లిస్తే, ఒక బాటిల్ మాత్రమే. కానీ అది కూడా పెద్ద విషయమే.",
  "Ante, oka edla bandi nindaa matti jallisthe, oka bottle maathrame. Kaani adhi koodaa pedda vishayame.", 4, [
    S("a wooden bullock cart full of dry grey soil standing in an Andhra village field, the bullocks resting", "a cartload of soil for one bottle", "a neem tree, dry furrows, a steel water bottle on the cart",
      "wide shot, 35 mm lens", **{**NIGHT, "setting": "a village field in coastal Andhra", "light": "soft evening sun", "grade": "warm natural colours"})])
B("why", "ఎందుకంటే చంద్రుడి మీద మనుషులు ఉండాలంటే, భూమి నుంచి నీళ్ళు మోసుకెళ్ళడం చాలా ఖర్చు. మరి మంచు?",
  "Endhukante chandrudi meedha manushulu undaalante, bhoomi nunchi neellu mosukelladam chaalaa kharchu. Mari manchu?", 4, [
    F("rocket launch", 2, "PSLV-C11 launch1.jpg")])
B("ice", "చంద్రయాన్ మీద ఇంకో నాసా రాడార్ కూడా ఉంది. దాని పేరు మినీ శార్.",
  "Chandrayaan meedha inko NASA radar koodaa undhi. Dhaani peru Mini SAR.", 4, [P("Chandrayaan-1-01.jpg#35")])
B("40", "ఉత్తర ధ్రువం దగ్గర, నలభైకి పైగా చిన్న క్రేటర్లలో అది మంచు గుర్తులు చూసింది.",
  "Utthara dhruvam dhaggara, nalabhaiki paigaa chinna craterlalo adhi manchu gurthulu choosindhi.", 4, [
    S("many small round craters near the lunar north pole, their floors in permanent black shadow", "ice in forty small craters", "low grazing sunlight on the rims only",
      "high angle, 35 mm lens", label="40+ CRATERS")], callout="40+", callout_sub="క్రేటర్లు")
B("cold", "ఆ క్రేటర్ల లోపల ఎండ ఎప్పుడూ పడదు. అందుకే ఆ మంచు, కరగకుండా అలాగే ఉండిపోయింది.",
  "Aa craterla lopala enda eppudoo padadhu. Andhuke aa manchu, karagakundaa alaage undipoyindhi.", 4, [
    S("the inside of a deep polar crater on the Moon in total darkness, only the far rim touched by low sunlight", "a place the Sun never reaches",
      "a thin bright line on the rim, black floor below", "wide low angle, 24 mm lens", label="NO SUNLIGHT", te="ఎండ పడదు")])
B("600", "అందులో మంచు దాదాపు అరవై కోట్ల టన్నులు ఉండొచ్చని అంచనా. మంచు ఎంత మందమో బట్టి.",
  "Andhulo manchu dhaadhaapu aravai kotla tonnulu undochchani anchanaa. Manchu entha mandhamo batti.", 4, [
    S("the shadowed floor of a lunar crater with a pale sheet of ice mixed into grey soil", "a huge store of ice", "frost on boulders, total darkness beyond the rim",
      "wide low angle, 24 mm lens", frm="still", clip=(
          "the dark crater floor lies still, a pale sheet of ice in the grey soil.",
          "a thin line of light from the far rim moves very slowly along the ice.",
          "the camera stays still, the light stays steady to the end.",
          "locked camera", "no dust, no water flowing, nothing melts", "silence"))], callout="60 కోట్ల", callout_sub="టన్నులు (అంచనా)")
B("2018", "తొమ్మిదేళ్ళ తర్వాత, ట్వంటీ ఎయిటీన్‌లో, అదే ఎం త్రీ డేటాతో పక్కా ప్రూఫ్ వచ్చింది.",
  "Thommidhella tharvaatha, twenty eighteen lo, adhe M three data tho pakkaa proof vachchindhi.", 4, [
    S("a dark polar crater floor on the Moon with scattered bright patches of frost", "the proof comes nine years later", "pale blue-white frost on grey rock",
      "high angle, 35 mm lens"), P("Water Detected at High Latitudes on the Moon.jpg#20", cue="ప్రూఫ్")])
B("icedoc", "చంద్రుడి ధ్రువాల మీద, నేల పైనే మంచు ఉంది. ఆ టీమ్ మాటల్లోనే.",
  "Chandrudi dhruvaala meedha, nela paine manchu undhi. Aa team maatallone.", 4,
  scene=doc("Direct evidence of ice on Moon surface discovered", HAWAII, "ICE AT THE SURFACE",
            ["A team of scientists led by researchers from the University of Hawai‘i at Mānoa School of Ocean and Earth Science and Technology (SOEST) found the first direct evidence for the surface exposed water ice in permanently shaded regions (PSRs) of the Moon."],
            "found the first direct evidence for the surface exposed water ice in permanently shaded regions (PSRs) of the Moon.", style="news", outlet="University of Hawaii", date="22 Aug 2018"),
  search="File:Water Detected at High Latitudes on the Moon.jpg")
B("gift2", "ఇదే ఆ మెషిన్ మనకి ఇచ్చిన గిఫ్ట్. ఈరోజు చాలా దేశాల మిషన్లు, చంద్రుడి సౌత్ పోల్ వైపే చూస్తున్నాయి.",
  "Idhe aa machine manaki ichchina gift. Eeroju chaalaa dheshaala missions, chandrudi south pole vaipe choosthunnaayi.", 4, [
    F("moon", 3, "FullMoon2010.jpg#65"), P("Water Detected at High Latitudes on the Moon.jpg#40", cue="సౌత్")])
B("butlost", "కానీ ఇంత ఇచ్చిన ఆ మెషిన్ ఎక్కడుంది? ఏడేళ్ళు, ఎవరికీ తెలియదు.",
  "Kaani intha ichchina aa machine ekkadundhi? Edellu, evarikee theliyadhu.", 4, [
    S(CRAFT + " lost in a field of black space, far from the Moon's edge", "seven years in the dark", "the craft tiny, half in shadow",
      "very wide shot, 24 mm lens")])

# ================================================================ 5 A RADAR IN THE DESERT
b.look(search="File:Goldstone DSN antenna.jpg", **DESERT)
B("jpl", "ట్వంటీ సిక్స్‌టీన్‌లో, కాలిఫోర్నియాలో ఉన్న నాసా జే పీ ఎల్ టీమ్‌కి ఒక ఐడియా వచ్చింది.",
  "Twenty sixteen lo, California lo unna NASA JPL team ki oka idea vachchindhi.", 5, [
    P("Dawn in the Apollo Valley, Goldstone Deep Space Communications Complex.jpg"),
    S("engineers seen from behind around a table with a printed map of the Moon's poles", "an idea in a quiet room", "a mug, a laptop with plain curves, pencils",
      "over-the-shoulder shot, 35 mm lens", cue="ఐడియా", **{**ROOM, "setting": "a small American science office in 2016, whiteboard with plain curves",
                                                            "people": "engineers in their 30s-50s in casual shirts, seen only from behind, faces not visible"})])
B("test", "చంద్రుడి చుట్టూ తిరిగే చిన్న మెషిన్లని, భూమి మీద నుంచే రాడార్‌తో పట్టుకోగలమా?",
  "Chandrudi chuttoo thirige chinna machine lani, bhoomi meedha nunche radar tho pattukogalamaa?", 5, [P("Goldstone Antenna (radar-goldstone-16a070).jpg#45")])
B("lro", "ముందు వాళ్ళ సొంత మెషిన్ ఎల్ ఆర్ ఓ తో ట్రై చేశారు. అది ఎక్కడుందో వాళ్ళకి తెలుసు. ఈజీ.",
  "Mundhu vaalla sontha machine L R O tho try chesaaru. Adhi ekkadundho vaallaki thelusu. Easy.", 5, [
    S("a dark-grey boxy lunar orbiter with one solar panel wing passing over grey highlands", "the easy test first", "sharp shadows on the box, craters below",
      "medium shot, 50 mm lens", **SPACE)])
B("hard", "కానీ అసలు పరీక్ష మన చంద్రయాన్. ఏడేళ్ళుగా ఎవరూ దాన్ని ట్రాక్ చేయలేదు.",
  "Kaani asalu pareeksha mana Chandrayaan. Edellugaa evaroo dhaanni track cheyaledhu.", 5, [P("Chandrayaan-1-02.jpg#15")])
B("small", "మన చంద్రయాన్ చాలా చిన్నది. ఒక్కో వైపు ఒకటిన్నర మీటర్ల క్యూబ్. ఒక ఫ్రిజ్ అంత!",
  "Mana Chandrayaan chaalaa chinnadhi. Okko vaipu okatinnara meterla cube. Oka fridge antha!", 5, [
    P("Chandrayaan-1-03.jpg#50"), S("a plain steel refrigerator standing in an Indian kitchen next to a gas stove", "as big as a fridge", "steel vessels, a calendar on the wall",
                                    "medium shot, 35 mm lens", cue="ఫ్రిజ్", **{**NIGHT, "setting": "a small Indian kitchen", "light": "one tube light"})],
  callout="1.5 M", callout_sub="క్యూబ్")
B("far", "అది ఉన్నది మూడు లక్షల ఎనభై వేల కిలోమీటర్ల దూరంలో. చీకట్లో ఒక ఫ్రిజ్‌ని వెతకడం!",
  "Adhi unnadhi moodu lakshala enabhai vela kilometerla dhooramlo. Cheekatlo oka fridge ni vethakadam!", 5, [
    F("earth moon space", 1, "On the Way Down (3036669129).jpg#20"), P("Looking Homeward (3003323872).jpg#30", cue="చీకట్లో")], callout="3,80,000 KM", callout_sub="దూరం")
B("police", "ఊహించండి. పోలీస్ స్పీడ్ గన్ రాడార్ దాదాపు ఒకటిన్నర కిలోమీటర్ల దాకానే చూస్తుంది.",
  "Oohinchandi. Police speed gun radar dhaadhaapu okatinnara kilometerla dhaakaane choosthundhi.", 5,
  scene=check("RADAR RANGE", ("పోలీస్ గన్: ~1.5 కి.మీ.", True, 0.6), ("ఎయిర్‌పోర్ట్: ~100 కి.మీ.", True, 1.8), ("చంద్రయాన్: 3,80,000 కి.మీ.", True, 3.0)), search="File:Goldstone DSN antenna.jpg")
B("atc", "ఎయిర్‌పోర్ట్ రాడార్ దాదాపు వంద కిలోమీటర్లు. మరి ఇక్కడ? వాటికి వేల రెట్లు ఎక్కువ.",
  "Airport radar dhaadhaapu vandha kilometerlu. Mari ikkada? Vaatiki vela retlu ekkuva.", 5, [
    F("airport radar", 1, "Goldstone Deep Space Communications Complex 25.06.2013.jpg")])
B("ds70", "అందుకే గోల్డ్‌స్టోన్‌లోని డెబ్భై మీటర్ల డిష్ వాడారు. ఒక పెద్ద రాడార్ గన్ లాగా. మరి ఎకోని ఎవరు విన్నారు?",
  "Andhuke Goldstone loni debbhai meterla dish vaadaaru. Oka pedda radar gun laagaa. Mari echo ni evaru vinnaaru?", 5, [
    P("Goldstone DSN antenna.jpg"), P("Goldstone Antenna (radar-goldstone-16a070).jpg#20", cue="రాడార్")], callout="70 M", callout_sub="డిష్")
B("gbt", "తిరిగొచ్చిన ఎకోని పట్టుకుంది, వెస్ట్ వర్జీనియాలో ఉన్న వంద మీటర్ల గ్రీన్ బ్యాంక్ టెలిస్కోప్.",
  "Thirigochchina echo ni pattukundhi, West Virginia lo unna vandha meterla Green Bank telescope.", 5,
  scene=split("File:Goldstone Antenna (radar-goldstone-16a070).jpg#30", "GOLDSTONE 70 M: SENDS", "File:Green Bank Telescope.jpg", "GREEN BANK 100 M: LISTENS"),
  search="File:Green Bank Telescope NRAO.jpg")
B("usmap", "ఒక డిష్ అరుస్తుంది, ఇంకో డిష్ వింటుంది. మధ్యలో మూడు వేల కిలోమీటర్లకి పైగా దూరం.",
  "Oka dish aruusthundhi, inko dish vintundhi. Madhyalo moodu vela kilometerlaki paigaa dhooram.", 5,
  scene=geomap([([-116.89, 35.4267], "GOLDSTONE", 0.5), ([-79.8398, 38.4331], "GREEN BANK", 1.6), ([-66.7528, 18.3442], "ARECIBO", 2.8)],
               [([-116.89, 35.4267], [-79.8398, 38.4331], 1.2)]), search="File:Green Bank Telescope NRAO.jpg")
B("where", "తప్పిపోయిన చంద్రయాన్‌ని ఎక్కడ వెతకాలి? రాడార్ బీమ్‌ని ఎటు తిప్పాలి?",
  "Thappipoyina Chandrayaan ni ekkada vethakaali? Radar beam ni etu thippaali?", 5, [
    S("the full dark Moon in the night sky above a silent radio dish", "where do you point it", "stars around the Moon, the dish small below",
      "low angle, 24 mm lens")])
B("trick", "ఇక్కడే వాళ్ళ తెలివి చూడండి. చంద్రయాన్ ఒక పోలార్ ఆర్బిట్‌లో తిరుగుతుంది.",
  "Ikkade vaalla thelivi choodandi. Chandrayaan oka polar orbit lo thiruguthundhi.", 5, [
    S(CRAFT + " crossing high above the Moon's north pole", "it always passes over the pole", "the pole region in long shadow below",
      "high angle, 35 mm lens", label="POLAR ORBIT", te="ధ్రువాల మీదుగా", **SPACE)])
B("gate", "అంటే ప్రతి చుట్టులో, అది ఉత్తర ధ్రువం పై నుంచి కచ్చితంగా వెళ్ళాలి. బస్ స్టాప్ లాగా!",
  "Ante prathi chuttulo, adhi utthara dhruvam pai nunchi kachchithangaa vellaali. Bus stop laagaa!", 5, [
    S("an empty bus stop shelter on a quiet Hyderabad road at night under one streetlight", "wait at the stop and it must come", "a timetable board turned away, a stray dog asleep",
      "medium shot, 35 mm lens", **{**NIGHT, "setting": "a quiet Hyderabad road"})])
B("wait", "జూలై రెండు, ట్వంటీ సిక్స్‌టీన్. ధ్రువం పైన నూట అరవై కిలోమీటర్ల దగ్గర బీమ్ పెట్టి, ఎదురు చూశారు.",
  "July rendu, twenty sixteen. Dhruvam paina noota aravai kilometerla dhaggara beam petti, edhuru choosaaru.", 5, [
    PC("Green Bank Telescope NRAO.jpg", "a giant white radio telescope dish on a tall steel frame in a green valley", "the dish listens to the sky",
       "a green valley in West Virginia with low wooded hills", "clear blue sky, bright daylight, the light stays steady",
       ("the huge white dish stands still against the blue sky.", "a few small clouds drift slowly behind it.", "the camera moves a little closer to the dish, the light stays steady to the end.",
        "very slow push in", "the dish and frame stay completely still, only the clouds move", "soft wind in the grass"), cue="బీమ్")])
B("beam", "చంద్రుడి దాకా వెళ్ళేసరికి, ఆ బీమ్ దాదాపు రెండు వందల కిలోమీటర్ల వెడల్పు అయిపోయింది.",
  "Chandrudi dhaakaa vellesariki, aa beam dhaadhaapu rendu vandhala kilometerla vedalpu ayipoyindhi.", 5, [
    S("the grey north pole region of the Moon seen from high above, a faint thin circle drawn on it in pale purple", "a wide invisible net", "the circle faint, craters inside it",
      "top-down, 35 mm lens", **SPACE)], callout="200 KM", callout_sub="బీమ్ వెడల్పు")
B("blip", "నాలుగు గంటల్లో, ఏదో చిన్న వస్తువు ఆ బీమ్‌ని రెండుసార్లు దాటింది.",
  "Naalugu gantallo, edho chinna vasthuvu aa beam ni rendusaarlu dhaatindhi.", 5, [
    S("an old radar screen showing one bright small dot inside a dark circle", "something crosses the beam", "a fine green grid, faint noise speckles",
      "tight close-up, 85 mm lens", label="ECHO", te="ప్రతిధ్వని", **{**ROOM, "people": "no people visible"})], reveal=True)
B("flat", "ఆ ఎకో ఒకసారి బలంగా, ఒకసారి బలహీనంగా వచ్చింది. దాని చదునైన మెటల్ గోడల వల్ల.",
  "Aa echo okasaari balangaa, okasaari balaheenangaa vachchindhi. Dhaani chadhunaina metal godala valla.", 5, [
    S(CRAFT + " turning one flat gold side towards the viewer", "flat metal walls flash the echo", "one flat side bright, the next side dark",
      "medium shot, 50 mm lens", **SPACE)])
B("208", "రెండు సార్ల మధ్య టైమ్, రెండు గంటల ఎనిమిది నిమిషాలు. అదే చంద్రయాన్ ఒక చుట్టు టైమ్!",
  "Rendu saarla madhya time, rendu gantala enimidhi nimishaalu. Adhe Chandrayaan oka chuttu time!", 5,
  scene=check("TWO ECHOES", ("ఎకో 1", True, 0.5), ("ఎకో 2", True, 1.5), ("మధ్య టైమ్: 2 గం 8 ని", True, 2.6)), search="File:Goldstone DSN antenna.jpg")
B("found", "చుక్కలు చూపించిన వేట అయిపోయింది. మన చంద్రయాన్ దొరికింది! కానీ ఎక్కడ?",
  "Chukkalu choopinchina veta ayipoyindhi. Mana Chandrayaan dhorikindhi! Kaani ekkada?", 5, [
    S(CRAFT + " lit by the Sun above the Moon's north pole, clearly seen at last", "the lost craft is found at last", "every fold of gold foil sharp, the panel catching light",
      "medium shot, 50 mm lens", label="FOUND", te="దొరికింది", hero=True, frm="still", clip=(
          "the gold craft sits still above the Moon's pole, sharp and clear.",
          "sunlight slowly brightens across the solar panel.",
          "the camera moves a little closer, the light stays steady to the end.",
          "very slow push in", "the craft does not spin or move", "a soft low tone"), **SPACE)])
B("speed", "నాసా టీమ్ ఆ ఎకో నుంచి వేగం, దూరం కొలిచింది. కొత్త ఆర్బిట్ లెక్క వేసింది.",
  "NASA team aa echo nunchi vegam, dhooram kolichindhi. Kottha orbit lekka vesindhi.", 5, [
    S("engineers seen from behind at a desk, one pointing at a printed curve on a sheet of paper", "a new orbit from one echo", "a calculator, a pencil, a cold coffee",
      "over-the-shoulder shot, 35 mm lens", **{**ROOM, "setting": "a small American science office in 2016", "people": "engineers in casual shirts, seen only from behind, faces not visible"})])
B("twist", "అసలు ట్విస్ట్ ఇది. పాత లెక్క తప్పింది. అది అందరూ అనుకున్న చోట లేదు.",
  "Asalu twist idhi. Paatha lekka thappindhi. Adhi andharoo anukunna chota ledhu.", 5, [P("Chandrayaan-1-01.jpg#50")], reveal=True)
B("180", "పాత లెక్కల నుంచి, దాన్ని దాదాపు నూట ఎనభై డిగ్రీలు జరపాల్సి వచ్చింది. అంటే సగం చుట్టు వెనక!",
  "Paatha lekkala nunchi, dhaanni dhaadhaapu noota enabhai degreelu jarapaalsi vachchindhi. Ante sagam chuttu venaka!", 5,
  scene=doc("New NASA Radar Technique Finds Lost Lunar Spacecraft", JPL, "HALF A CYCLE OFF",
            ["It turns out that we needed to shift the location of Chandrayaan-1 by about 180 degrees, or half a cycle from the old orbital estimates from 2009"],
            "shift the location of Chandrayaan-1 by about 180 degrees", style="news", outlet="NASA JPL", date="9 Mar 2017"),
  search="File:Goldstone DSN antenna.jpg", reveal=True)
B("track", "అంటే, ఒక గ్రౌండ్ చుట్టూ నడిచే మనిషి కోసం, మీరు అవతలి వైపు ఎదురు చూస్తున్నట్టు.",
  "Ante, oka ground chuttoo nadiche manishi kosam, meeru avathali vaipu edhuru choosthunnattu.", 5, [
    S("an empty red running track around a school ground in a Telugu town at dawn", "waiting on the wrong side of the track", "a lone pair of slippers on the grass, mist",
      "high wide shot, 24 mm lens", **{**NIGHT, "setting": "a school ground in a Telugu town", "light": "soft blue dawn light"})])
B("shape", "మిగతాదంతా సేమ్. అదే ఆకారం, అదే దారి. మరి ఇది దేనికి పనికొస్తుంది?",
  "Migathaadhanthaa same. Adhe aakaaram, adhe dhaari. Mari idhi dheniki panikosthundhi?", 5, [P("Chandrayaan-1.jpg#10")])
B("seven2", "తర్వాత మూడు నెలల్లో, ఇంకో ఏడుసార్లు దాని ఎకో వచ్చింది. కొత్త లెక్కతో పక్కాగా.",
  "Tharvaatha moodu nelallo, inko edusaarlu dhaani echo vachchindhi. Kottha lekkatho pakkaagaa.", 5, [
    P("Arecibo Observatory Aerial View.jpg"), P("Arecibo Radio Telescope Arecibo Observatory Deep space radar.jpg", cue="ఎకో")], callout="7", callout_sub="ఇంకో ఎకోలు")
B("arecibo", "కొన్ని సార్లు ప్యూర్టో రికోలోని ఆరెసిబో డిష్ కూడా సాయం చేసింది. ఆ రోజుల్లో అదే అతి పవర్‌ఫుల్ రాడార్.",
  "Konni saarlu Puerto Rico loni Arecibo dish koodaa saayam chesindhi. Aa rojullo adhe athi powerful radar.", 5, [P("Arecibo Observatory Aerial View.jpg#30")])
B("announce", "మార్చ్ తొమ్మిది, ట్వంటీ సెవెన్టీన్. నాసా ఈ వార్త ప్రపంచానికి చెప్పింది.",
  "March thommidhi, twenty seventeen. NASA ee vaartha prapanchaaniki cheppindhi.", 5,
  scene=doc("New NASA Radar Technique Finds Lost Lunar Spacecraft", JPL, "ONE ACTIVE, ONE DORMANT", ["A new technological application of interplanetary radar pioneered by JPL scientists has successfully located spacecraft orbiting the moon -- one active, and one dormant."], "one active, and one dormant.", style="news", outlet="NASA JPL", date="9 Mar 2017"), search="File:Goldstone DSN antenna.jpg")
B("matter", "ఇది మనకి ఎందుకు ముఖ్యం? చంద్రుడి చుట్టూ ఇప్పుడు చాలా మెషిన్లు తిరుగుతున్నాయి.",
  "Idhi manaki endhuku mukhyam? Chandrudi chuttoo ippudu chaalaa machine lu thiruguthunnaayi.", 6, [
    S("three small spacecraft at different heights above the grey Moon, far apart", "the Moon is getting crowded", "each craft a small bright point with a solar panel",
      "very wide shot, 24 mm lens")])
B("safe", "ఏదైనా మెషిన్ మాట్లాడకపోతే, భూమి మీద నుంచే దాన్ని వెతకొచ్చు. ఢీకొట్టకుండా జాగ్రత్త పడొచ్చు.",
  "Edhainaa machine maatlaadakapothe, bhoomi meedha nunche dhaanni vethakochchu. Dheekottakundaa jaagraththa padochchu.", 6,
  scene=doc("New NASA Radar Technique Finds Lost Lunar Spacecraft", JPL, "A SAFETY NET FOR THE MOON", ["Ground-based radars could possibly play a part in future robotic and human missions to the moon, both for a collisional hazard assessment tool and as a safety mechanism for spacecraft that encounter navigation or communication issues."], "as a safety mechanism for spacecraft that encounter navigation or communication issues."), search="File:Goldstone Deep Space Communications Complex 25.06.2013.jpg")
B("first2", "అంటే మన చంద్రయాన్, మౌనంగా ఉండి కూడా ఒక కొత్త టెక్నాలజీకి మొదటి పరీక్ష అయింది.",
  "Ante mana Chandrayaan, mounangaa undi koodaa oka kottha technology ki modhati pareeksha ayindhi.", 6, [
    S(CRAFT + " above the Moon with the small blue Earth rising behind the lunar horizon", "silent, yet useful again", "the thin blue Earth, gold light on the foil",
      "medium wide shot, 35 mm lens", label="STILL USEFUL", te="ఇప్పటికీ ఉపయోగం")])
B("home", "మన ఇంటి నుంచి ఎంత దూరం వెళ్ళినా, ఎంత కాలం మౌనంగా ఉన్నా, ఆ మెషిన్ మనదే.",
  "Mana inti nunchi entha dhooram vellinaa, entha kaalam mounangaa unnaa, aa machine manadhe.", 6, [P("Looking Homeward (3003323872).jpg")])
B("today", "చంద్రయాన్ వన్ ఈరోజు ఎక్కడుంది? ట్వంటీ సెవెన్టీన్ తర్వాత కొత్త చెక్ రిపోర్ట్, నాకు దొరకలేదు.",
  "Chandrayaan one eeroju ekkadundhi? Twenty seventeen tharvaatha kottha check report, naaku dhorakaledhu.", 6, [
    S(CRAFT + " half in shadow above the Moon, only its gold edge lit", "nobody has checked again", "the panel dark, a faint rim of light on the foil",
      "medium shot, 50 mm lens")])
B("mystery", "ఆ బరువైన ముద్దలు దాన్ని కిందికి లాగేశాయా? లేక ఇంకా తిరుగుతోందా? అది ఇంకా ఓపెన్ ప్రశ్నే.",
  "Aa baruvaina muddhalu dhaanni kindhiki laagesaayaa? Leka inkaa thiruguthondhaa? Adhi inkaa open prashne.", 6, [
    S("a long faint orbit line drawn as a thin curve of light dots around the grey Moon, one dot of gold on it", "still up there, or not", "no labels, the curve fading into shadow",
      "very wide shot, 24 mm lens")])
B("lesson", "కానీ ఒక్కటి మాత్రం పక్కా. ఆ మొదటి అడుగు లేకపోతే, తర్వాత వచ్చిన విక్రమ్ కథ లేదు.",
  "Kaani okkati maathram pakkaa. Aa modhati adugu lekapothe, tharvaatha vachchina Vikram katha ledhu.", 6, [
    P("Chandryaan1modelatNSPD24TVM.jpg#40"), F("moon surface", 2, "On the Way Down (3036669129).jpg#60", cue="విక్రమ్")])
B("steps", "ఆ తర్వాత చంద్రయాన్ టూ, చంద్రయాన్ త్రీ. ప్రతి అడుగు, ఈ మొదటి మెషిన్ నేర్పిన పాఠాల మీదే.",
  "Aa tharvaatha Chandrayaan two, Chandrayaan three. Prathi adugu, ee modhati machine nerpina paataala meedhe.", 6, [
    F("rocket launch", 3, "PSLV-C11 launch1.jpg")])
B("terrace", "ఈ రాత్రి మీ డాబా మీద నుంచి చంద్రుడిని చూడండి. ఆ వెలుగులో ఎక్కడో, మన మొదటి మెషిన్ ఉంది.",
  "Ee raathri mee daabaa meedha nunchi chandrudini choodandi. Aa velugulo ekkado, mana modhati machine undhi.", 6, [
    S("a bright full Moon over a quiet Telugu town terrace, a plastic chair facing the sky", "look up tonight", "a clothes line, a tulsi pot, the water tank",
      "low angle, 24 mm lens", frm="still", hero=True, clip=(
          "the full Moon shines over the quiet terrace, the chair empty.",
          "a thin cloud drifts slowly past the Moon.",
          "the camera stays still, the light stays steady to the end.",
          "locked camera", "only the cloud moves, nothing else", "night crickets"), **NIGHT)])
B("think", "పని పూర్తి చేసి, ఎవరికీ చెప్పకుండా మౌనంగా తిరుగుతున్న ఒక మిత్రుడు లాగా. కదా?",
  "Pani poorthi chesi, evarikee cheppakundaa mounangaa thiruguthunna oka mithrudu laagaa. Kadhaa?", 6, [
    S(CRAFT + " small and calm above the bright curved horizon of the Moon", "a quiet friend in orbit", "soft light on the foil, the Earth a small blue dot far away",
      "wide shot, 35 mm lens")])
B("sub", "మన ఇస్రో అసలు కథల్ని మనమే తెలుసుకోవాలి అనుకుంటే, ఈ ఛానెల్‌ని సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana ISRO asalu kathalni maname thelusukovaali anukunte, ee channel ni subscribe chesukondi.", 6, [P("PSLV-C11 launch2.jpg#20")])

# ---------------------------------------------------------------- the proof table
claims = [
    C("Chandrayaan-1, India's first mission to the Moon, was launched on 22 October 2008 from Sriharikota on PSLV-C11.", "launch first pad", "fact", [ISRO, NASA],
      "Chandrayaan-1, India's first mission to Moon, was launched successfully on October 22, 2008 from SDSC SHAR, Sriharikota."),
    C("It was India's first deep space mission, the first to go beyond Earth's orbit.", "first", "fact", [NASA, ESA],
      "This was India's first deep space mission (and first trip to the Moon)."),
    C("Communication with the spacecraft was lost on 29 August 2009, at 1:30 am local time, and the mission was concluded.", "silent proof 130 esa night", "fact", [ISRO, ESA, AP],
      "the mission was concluded when the communication with the spacecraft was lost on August 29, 2009."),
    C("ISRO's ground station near Bengaluru (Byalalu) no longer received data and the craft no longer took commands; data came in on the orbit before.", "byalalu night 130 map0", "fact", [ESA, AP, ISRO, SD08],
      "The Indian Space Research Organisation’s (ISRO) Deep Space Network at Byalalu near Bangalore, India, received data from Chandrayaan-1 during its previous orbit until 20:55 CEST."),
    C("It carried 11 scientific instruments built in India, USA, UK, Germany, Sweden and Bulgaria; five were Indian.", "eleven six", "fact", [ISRO, NASA],
      "The spacecraft carried 11 scientific instruments built in India, USA, UK, Germany, Sweden and Bulgaria."),
    C("Its mass at lift-off was 1,380 kg.", "mass", "fact", [ISRO, NASA], "Weight 1380 kg (Mass at lift off)"),
    C("The orbit was raised in steps by firing its engine again and again; it entered lunar orbit on 8 November 2008.", "climb loops lunarorb", "fact", [NASA, SD08],
      "After Chandrayaan-1’s entry into its planned lunar orbit on November 8, 2008, the orbital height was reduced in steps to its intended operational altitude of 100 km from the lunar surface."),
    C("The impact probe carried a video imaging system, a radar altimeter (also to qualify technology for future landings) and a mass spectrometer for the thin lunar atmosphere.", "three lesson1", "fact", [ISROS, NASA, SD08],
      "Radar Altimeter – for measurement of altitude of the Moon Impact Probe and for qualifying technologies for future landing missions"),
    C("Two more NASA craft, Cassini and EPOXI, confirmed the M3 water finding.", "two", "fact", [W09, BROWN, NASA],
      "the Visual and Infrared Mapping Spectrometer (VIMS) on the Cassini spacecraft and the High-Resolution Infrared Imaging Spectrometer on the EPOXI spacecraft"),
    C("The ice lies in polar craters whose floors never get sunlight.", "cold", "fact", [ICE18, SAR, SMITH10],
      "Their interiors are also in permanent sun shadow."),
    C("The orbiter's beam was about 200 km wide at the Moon, and the echo flashed strong and weak from the craft's flat metal sides.", "beam flat", "fact", [JPL, SPC],
      "The 124-mile (200 kilometers) wide purple circle represents the width of the Goldstone radar beam at lunar distance."),
    C("From the echoes the team estimated its speed and distance and updated its orbit.", "speed", "fact", [JPL, SD17],
      "The team used data from the return signal to estimate its velocity and the distance to the target."),
    C("It orbited about 100 km above the lunar surface (about Hyderabad to Nalgonda by road: our comparison).", "100km hyd", "fact", [ISRO, NASA], "The spacecraft was orbiting around the Moon at a height of 100 km from the lunar surface"),
    C("On 14 November 2008 the Moon Impact Probe separated; during a 25-minute descent it took pictures and measurements and hit near Shackleton crater at the south pole at 20:31 IST; it was the first Indian-built object to reach the Moon.",
      "box fall 25min hit touch", "fact", [NASA, SD08, PLAN08],
      "until it crashed onto the lunar surface at 15:01 UT near the Shackleton Crater at the lunar south pole"),
    C("ISRO lists water found in the lunar exosphere by CHACE on the impact probe; NASA calls those descent data a suggestion that is not yet conclusive.", "hint hintq", "disputed", [ISROS, NASA],
      "suggested the existence of water in the lunar atmosphere, although the data remains inconclusive absent further verification"),
    C("Abnormally high temperatures began in late November 2008; for a time only one instrument could run at a time.", "trouble onebyone", "fact", [NASA, AP],
      "Chandrayaan-1 experienced abnormally high temperatures beginning late November 2008 and for a time, it could only run one scientific instrument at a time."),
    C("In May 2009 the orbit was raised from 100 km to 200 km, apparently to keep temperatures tolerable (NASA's reading).", "200km why200", "fact", [ISRO, NASA],
      "In May 2009, the spacecraft was delivered to a higher 120-mile (200-kilometer) orbit, apparently in an attempt to keep the temperatures aboard the satellite to tolerable levels."),
    C("After nine months the star sensor failed and the backup soon after; controllers used gyroscopes to hold its attitude.", "stars blind gyro", "fact", [NASA, AP],
      "Chandrayaan-1 also suffered a star sensor failure after nine months of operation in lunar orbit. A backup sensor also failed soon after"),
    C("ISRO studied the telemetry; NASA calls a power-supply failure due to overheating the most likely cause.", "cause why200", "fact", [NASA, ESA, AP],
      "The most likely cause of the end of the mission was the failure of the power supply due to overheating."),
    C("It had completed 312 days in orbit and more than 3,400 orbits; the mission was planned for two years; about 95% of its objectives were done.", "real 312 95 notfail", "fact", [ESA, NASA, AP, ISRO],
      "The satellite had completed 312 days in orbit, totalling more than 3400 orbits around the Moon"),
    C("In September 2009 NASA's M3 instrument on Chandrayaan-1 found signs of water molecules and hydroxyl on the Moon's surface, stronger at high latitudes.", "sep m3 map", "fact", [W09, BROWN, NASA],
      "The discovery came from a paper published in Science detailing findings from the Moon Mineralogy Mapper (M3), a NASA instrument aboard the Indian spacecraft Chandrayaan-1."),
    C("It is not lakes or puddles: molecules bound with rock and dust in the top millimetres of the surface.", "nolake dust", "fact", [W09, BROWN],
      "When we say 'water on the moon,' we are not talking about lakes, oceans or even puddles."),
    C("Scientists estimate one ton of the top soil could give as much as 32 ounces of water, about one litre (our conversion).", "ton ante", "fact", [W09, BROWN],
      "harvesting one ton of the top layer of the moon’s surface would yield as much as 32 ounces of water"),
    C("NASA's Mini-SAR radar on Chandrayaan-1 found more than 40 small craters near the north pole with water ice, estimated at 600 million metric tons depending on thickness.", "ice 40 600", "fact", [SAR, SMITH10],
      "it's estimated there could be at least 1.3 trillion pounds (600 million metric tons) of water ice"),
    C("In 2018 M3 data gave definitive evidence of water ice at the surface in the darkest, coldest polar regions.", "2018 icedoc", "fact", [ICE18, HAWAII],
      "found the first direct evidence for the surface exposed water ice in permanently shaded regions (PSRs) of the Moon"),
    C("Optical telescopes cannot find small objects in the Moon's glare; mascons (heavier lumps) can change an orbit over time and even make a craft crash.", "glare lumps mascon crash mystery", "fact", [JPL, SMITH, SD17],
      "the moon is riddled with mascons (regions with higher-than-average gravitational pull) that can dramatically affect a spacecraft's orbit over time, and even cause it to have crashed into the moon"),
    C("NASA JPL's radar test found both NASA's LRO and Chandrayaan-1; LRO was easy because its orbit was known, Chandrayaan-1 needed 'a bit more detective work'.", "echo nasaq jpl test lro hard", "fact", [JPL, SPC, SMITH, SD17],
      "Finding India's Chandrayaan-1 required a bit more detective work because the last contact with the spacecraft was in August of 2009."),
    C("Chandrayaan-1 is a cube about 1.5 m on each side (refrigerator-sized).", "small", "fact", [JPL, SMITH, SPC, SD17], "a cube about five feet (1.5 meters) on each side"),
    C("It is about 380,000 km away; a police radar gun reaches about a mile, air traffic control radar about 60 miles.", "far police atc", "fact", [JPL, SD17],
      "The average police radar gun has an operational range of about one mile, while air traffic control radar goes to about 60 miles."),
    C("The 70 m Goldstone antenna sent the microwaves, the 100 m Green Bank Telescope in West Virginia received the echoes.", "ds70 gbt usmap seven", "fact", [JPL, SPC, SMITH, SD17],
      "JPL's team used NASA's 70-meter (230-foot) antenna at NASA's Goldstone Deep Space Communications Complex in California"),
    C("Because it is in a polar orbit, on 2 July 2016 the team aimed about 160 km above the north pole and waited.", "trick gate wait where", "fact", [JPL, SMITH, SD17],
      "on July 2, 2016, the team pointed Goldstone and Green Bank at a location about 100 miles (160 kilometers) above the moon's north pole"),
    C("Something crossed the beam twice in four hours, matching its predicted orbit of 2 hours 8 minutes.", "blip 208 found", "fact", [JPL, SD17],
      "Chandrayaan-1 was predicted to complete one orbit around the moon every two hours and 8 minutes."),
    C("Its position had to be shifted by about 180 degrees, half a cycle, from the 2009 estimates; the orbit's shape was as expected.", "twist 180 track shape", "fact", [JPL, SPC, SMITH, SD17],
      "It turns out that we needed to shift the location of Chandrayaan-1 by about 180 degrees, or half a cycle from the old orbital estimates from 2009"),
    C("Echoes came seven more times over three months, some with the Arecibo Observatory, then the most powerful astronomical radar.", "seven2 arecibo", "fact", [JPL, SMITH, SPC, SD17],
      "Radar echoes from the spacecraft were obtained seven more times over three months"),
    C("NASA JPL announced the find in March 2017 (its release is dated 9 March 2017).", "announce", "fact", [JPL, SPC, SD17], "Published 10 March 2017"),
    C("Such radars could help future Moon missions as a collision-hazard tool and to find craft with navigation or communication trouble.", "matter safe first2", "fact", [JPL, SD17],
      "Ground-based radars could possibly play a part in future robotic and human missions to the moon, both for a collisional hazard assessment tool and as a safety mechanism"),
]
K = b.keys
b.write("lost-chandrayaan-1", {
    "topic": "Lost Chandrayaan-1: India's first Moon craft went silent in 2009 and a NASA radar found it in 2016",
    "category": "space", "focus": "hit",
    "angle": "India's first Moon craft fell silent at 1:30 am on 29 Aug 2009 and was written off; a radar in a desert caught its echo in July 2016, half an orbit from where everyone thought it was; "
             "what it gave before it was lost (the Moon's water)",
    "title": "తప్పిపోయిన చంద్రయాన్ ఎలా దొరికింది?! | Lost Chandrayaan-1 Found by NASA Telugu",
    "title_b": "ఏడేళ్ళు మౌనంగా తిరిగిన మన చంద్రయాన్! | Chandrayaan-1 Story in Telugu",
    "search_te": "చంద్రయాన్ 1 ఎలా దొరికింది, నాసా రాడార్ తెలుగు",
    "thumbnail_text": "తప్పిపోయిన|చంద్రయాన్ దొరికింది?!",
    "thumbnail_visual": "a small gold-foil cube spacecraft with one blue solar panel alone above the grey Moon in black space; one clear detail: a tiny bright echo point on the gold foil",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "7 ఏళ్ళు|ఎక్కడుంది?", "visual": "a giant radio dish in a desert at dusk pointed at a bright Moon"},
        {"text": "180 డిగ్రీలు|తప్పు లెక్క!", "visual": "a small gold spacecraft on the far side of the Moon's north pole, the Moon's edge glowing"}],
    "thumbnail_design": {
        "subject": "close-up photograph of a small cube-shaped lunar orbiter wrapped in crinkled gold foil with one flat dark-blue solar panel on a short arm and one small round dish antenna, "
                   "the whole craft inside the frame with space around it, facing the camera at a slight angle, ordinary hard white sunlight from one side, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of one huge white radio dish antenna on a steel mount in a dry brown desert valley at evening, low hills behind, the light of a calm evening sky, "
                 "wide angle, an empty open sky on the right",
        "big": [["CHANDRAYAAN", "white"], ["-1", "yellow"]],
        "label": "LOST SATELLITE ఎలా దొరికింది?",
        "tag": "ISRO  |  NASA RADAR",
        "chips": [["2009", "LOST"], ["2016", "FOUND"]],
        "photos": [{"search": "File:Chandrayaan-1-01.jpg", "title_has": "Chandrayaan-1-01", "caption": "REAL: CHANDRAYAAN-1"},
                   {"search": "File:Goldstone DSN antenna.jpg", "title_has": "Goldstone DSN antenna", "caption": "REAL: GOLDSTONE DISH"}]},
    "description": [
        "చంద్రుడి చుట్టూ తిరుగుతున్న మన మొదటి స్పేస్‌క్రాఫ్ట్ చంద్రయాన్ వన్, టూ థౌజండ్ నైన్ ఆగస్ట్ ఇరవై తొమ్మిది అర్ధరాత్రి మూగబోయింది. ఏడేళ్ళ తర్వాత అమెరికా ఎడారిలో ఉన్న ఒక రాడార్ దాన్ని "
        "ఎలా పట్టుకుంది, పాత లెక్కల కంటే సగం చుట్టు వెనక అది ఎందుకు దొరికిందో ఈ వీడియోలో చూడండి.",
        "చంద్రయాన్ వన్ నిజంగా ఫెయిల్ అయిందా? మూడు వందల పన్నెండు రోజులు, మూడు వేల నాలుగు వందల చుట్టలు, చంద్రుడి మీద నీళ్ళు, ధ్రువాల్లో మంచు: మన మొదటి మూన్ మిషన్ ఇచ్చిన గిఫ్ట్, అన్నీ ఇస్రో, నాసా ఆధారాలతో.",
        "The story of Chandrayaan-1 in Telugu: India's first Moon mission, launched from Sriharikota on 22 October 2008, lost contact at 1:30 am on 29 August 2009 after 312 days and more than "
        "3,400 orbits. Its Moon Impact Probe, the overheating and the failed star sensors, NASA's M3 discovery of water on the Moon and Mini-SAR's polar ice, and how NASA JPL's Goldstone radar and "
        "the Green Bank Telescope found the silent craft in July 2016, about 180 degrees from where it was expected. Main sources: ISRO; NASA Science; NASA JPL news (2009, 2017, 2018); ESA; "
        "Brown University; Smithsonian Magazine."],
    "tags": ["Chandrayaan-1", "Chandrayaan 1 Telugu", "Lost Chandrayaan-1", "ISRO Telugu", "Chandrayaan Telugu", "NASA radar", "Goldstone radar", "water on the Moon",
             "Moon Impact Probe", "Moon Mineralogy Mapper", "Indian space mission", "Moon mission Telugu", "Space Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["మౌనం", "ఫెయిల్ అయిందా?", "పడిపోయిన పెట్టె", "వేడి, ఆపై చీకటి", "చంద్రుడి మీద నీళ్ళు", "ఎడారిలో రాడార్", "ఇంకా తిరుగుతోందా?"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Chandrayaan-1 - ISRO", ISRO), ("Chandrayaan-1 science - ISRO", ISROS), ("Chandrayaan-1 / Moon Impact Probe - NASA Science", NASA),
        ("New NASA radar technique finds lost lunar spacecraft - NASA JPL (2017)", JPL), ("Chandrayaan-1 loses radio contact - ESA (2009)", ESA),
        ("NASA instruments reveal water molecules on lunar surface - NASA JPL (2009)", W09), ("Ice confirmed at the Moon's poles - NASA JPL (2018)", ICE18),
        ("NASA radar finds ice deposits at Moon's north pole - NASA (2010)", SAR), ("Brown scientists announce finding of water on the Moon - Brown University", BROWN),
        ("NASA spots India's long-lost lunar orbiter - Smithsonian Magazine", SMITH)]],
    "comment": "ఏడేళ్ళు మౌనంగా ఉన్న మన చంద్రయాన్ ఇంకా తిరుగుతోందా? మీరేమనుకుంటున్నారు?",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["ask"], "to": K["so"], "title": "చంద్రుడి దగ్గర మెషిన్ ఎలా తప్పిపోతుంది? | Chandrayaan-1 Telugu",
         "comment": "చంద్రుడి గ్రావిటీ అన్ని చోట్లా ఒకేలా ఉండదని మీకు ముందే తెలుసా?"},
        {"from": K["where"], "to": K["found"], "title": "ఏడేళ్ళ తర్వాత చంద్రయాన్ దొరికింది! | Lost Chandrayaan-1 Found",
         "comment": "రెండు గంటల ఎనిమిది నిమిషాల క్లూతో దొరికింది. మీరైతే ఎలా వెతికేవాళ్ళు?"},
        {"from": K["nolake"], "to": K["why"], "title": "చంద్రుడి మట్టిలో నీళ్ళు ఎంత? | Chandrayaan-1 Water Telugu",
         "comment": "ఒక టన్ను మట్టికి ఒక బాటిల్ నీళ్ళు. ఇది తక్కువా, ఎక్కువా?"},
        {"from": K["night"], "to": K["notfail"], "title": "చంద్రయాన్ వన్ ఫెయిల్ అయిందా? | Chandrayaan-1 Truth Telugu",
         "comment": "తొంభై అయిదు శాతం పని చేసిన మెషిన్‌ని ఫెయిల్ అనొచ్చా?"}],
    "more_shorts": [
        {"from": K["box"], "to": K["hintq"], "title": "చంద్రుడి మీద పడిపోయిన మన పెట్టె! | Moon Impact Probe Telugu",
         "comment": "ఇండియాలో తయారైన ఒక వస్తువు మొదటిసారి చంద్రుడిని తాకింది. మీకు ఆ రోజు గుర్తుందా?"},
        {"from": K["trouble"], "to": K["gyro"], "title": "చంద్రయాన్‌కి కళ్ళు పోయాయి! | Chandrayaan-1 Star Sensor Telugu",
         "comment": "కళ్ళు పోయినా మన టీమ్ వదల్లేదు. మీరైతే ఏం చేసేవాళ్ళు?"},
        {"from": K["small"], "to": K["ds70"], "title": "చీకట్లో ఒక ఫ్రిజ్‌ని ఎలా వెతికారు? | NASA Radar Telugu",
         "comment": "మూడు లక్షల ఎనభై వేల కిలోమీటర్లు! ఇంత దూరం రాడార్ చూస్తుందని ఊహించారా?"},
        {"from": K["ice"], "to": K["butlost"], "title": "చంద్రుడి ధ్రువాల్లో మంచు! | Chandrayaan-1 Ice Telugu",
         "comment": "చంద్రుడి మీద మంచు ఉంటే, అక్కడ ఇల్లు కట్టుకుంటారా?"},
        {"from": K["speed"], "to": K["shape"], "title": "సగం చుట్టు వెనక దొరికిన చంద్రయాన్! | Chandrayaan-1 Found Telugu",
         "comment": "పాత లెక్క నూట ఎనభై డిగ్రీలు తప్పింది. ఇలాంటి డిటెక్టివ్ కథలు మీకు ఇష్టమా?"},
        {"from": K["today"], "to": K["think"], "title": "మన మొదటి మెషిన్ ఇంకా తిరుగుతోందా? | Chandrayaan-1 Telugu",
         "comment": "ఈ రాత్రి చంద్రుడిని చూస్తే, చంద్రయాన్ గుర్తొస్తుందా?"}],
})
