"""Builds boards/queue/voyager1.json (space category, 2026-12-24).

    python research/build_voyager1_board.py [queue_order]

ANGLE: the farthest thing humans ever made carries a greeting in TELUGU. It fell silent four days before its one-light-day
record (Nov 2026) and was saved by records from 1981. Every source below was opened on 2026-12-24.
Left out: why the Titan engine stopped (NASA's book and Space.com give different causes), the Telugu speaker's name (no open strong source shows it; NASA's page does not
give it, and the script says so). Real people (Carl Sagan, Bishun Khare, Kesarbai Kerkar) are only named: no AI likeness.
"""
import sys

from board_dsl import Board, doc, check, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 6
b = Board(avoid="astronauts, modern rockets, sound waves, flames or smoke in vacuum, text, letters, numbers, logos, flags, "
                "cartoon look, famous faces, extra antennas, wings")
S, B, C = b.ai, b.beat, b.claim


def P(name, cue=""):
    """One exact, looked-at Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, n, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": n, "pick": 1}


CRAFT = ("the Voyager 1 space probe: a big white round dish antenna, a dark ten-sided body under it, one long thin lattice boom, "
         "two thin whip antennas, a round gold disc on its side")
DISC = "a gold-plated record disc with fine engraved line drawings and a small centre hole"
SPACE = dict(setting="deep interstellar space, far from any planet, black sky with thousands of tiny sharp stars",
             weather="no air, perfectly still vacuum", light="one faint cold white light from a very distant sun, deep black shadows",
             grade="blacks and cold blue with small gold highlights, realistic space documentary look", people="no people visible")
ROOM = dict(setting="a NASA mission control room at night, rows of desks, monitors with plain curves, a big dark wall screen",
            weather="still air indoors", light="blue monitor glow and small warm desk lamps",
            grade="teal shadows, warm highlights, tense documentary look",
            people="engineers in their 30s-60s in shirts, seen only from behind, faces not visible")
PAD = dict(setting="a 1970s rocket launch site on the Florida coast, steel tower, flat green marsh, sea behind", weather="hot humid morning, light haze",
           light="hard morning sun", grade="faded 1970s film colours, warm grain", people="no people visible")
STUDIO = dict(setting="a small 1977 university recording room, wooden walls with foam panels, reel-to-reel tape recorder on a table",
              weather="still air indoors", light="one warm lamp and a small red recording light", grade="warm amber 1970s film look with soft grain",
              people="one Indian person seen only from behind in a cotton shirt, face not visible")
HOME = dict(setting="a quiet Telugu village street at night, tiled-roof houses, a neem tree, rope cot in the yard", weather="warm clear night",
            light="one small yellow bulb and starlight", grade="deep blue night with warm yellow lamp light, natural look",
            people="no people visible")

N = "https://science.nasa.gov/mission/voyager/"
JPL = "https://www.jpl.nasa.gov/news/"
LD = JPL + "nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/"
B1118 = "https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/"
B1210 = "https://science.nasa.gov/blogs/voyager/2026/12/10/nasas-voyager-1-sending-data-to-earth-again/"
B1222 = "https://science.nasa.gov/blogs/voyager/2026/12/22/nasas-voyager-1-returns-science-data-to-earth-again/"
FDS23 = JPL + "nasas-voyager-1-resumes-sending-engineering-updates-to-earth/"
THR = JPL + "nasas-voyager-1-revives-backup-thrusters-before-command-pause/"
LECP = JPL + "nasa-shuts-off-instrument-on-voyager-1-to-keep-spacecraft-operating/"
HIST = "https://www.nasa.gov/history/45-years-ago-voyager-1-begins-its-epic-journey-to-the-outer-planets-and-beyond/"
SAT = "https://www.nasa.gov/history/40-years-ago-voyager-1-explores-saturn"
FACT, FAQ, V1 = N + "fact-sheet/", N + "frequently-asked-questions/", N + "voyager-1/"
PBD, GREET = N + "voyager-1s-pale-blue-dot/", N + "golden-record-contents/greetings/"
CONT, SOUND, IMG = N + "golden-record-contents/", N + "golden-record-contents/sounds/", N + "golden-record-contents/images/"
COVER, MAKE = N + "golden-record-cover/", N + "making-of-the-golden-record/"
SPACE35 = "https://www.space.com/17466-voyager-1-spacecraft-solar-system-35th-anniversary.html"
SPACELD = "https://www.space.com/space-exploration/voyager/1-light-day-from-earth-nasas-voyager-1-probe-hits-huge-milestone-in-interstellar-space"
CNN = "https://www.accuweather.com/en/space-news/voyager-1-is-sending-data-again-but-its-troubles-are-not-over/1973035"
USC = "https://scalar.usc.edu/works/hello-from-the-children-of-planet-earth/greetings-from-earth"
FPJ = "https://www.freepressjournal.in/lifestyle/a-song-from-earth-bound-for-the-stars-kesarbai-kerkars-voice-on-nasas-voyager-1"
CENTAUR = "https://ntrs.nasa.gov/api/citations/20050070711/downloads/20050070711.pdf"   # NASA SP-4230, Taming Liquid Hydrogen (PDF p. 177)
NPR = "https://www.npr.org/2010/02/12/123534818/carl-sagan-and-ann-druyans-ultimate-mix-tape"
NATLOVE = "https://www.nationalgeographic.com/science/article/dear-voyager-how-your-billion-year-journey-carries-true-love"
NATDOT = "https://www.nationalgeographic.com/science/article/first-person-see-pale-blue-dot"
WEEK = "https://www.theweek.in/theweek/specials/2026/11/14/shrinivasa-upadhyaya-the-indian-who-whispered-to-the-stars.html"
SMITH = "https://www.smithsonianmag.com/smart-news/nasa-engineers-revive-long-dormant-thrusters-on-voyager-1-the-farthest-spacecraft-from-earth-in-a-miracle-save-180986649/"
SMITH2 = "https://www.smithsonianmag.com/smart-news/to-keep-the-voyager-1-spacecraft-on-its-interstellar-journey-nasa-turned-off-one-of-its-few-remaining-instruments-180988608/"
SKY = "https://www.skyatnightmagazine.com/news/nasa-voyager-1-light-day"
IFL = "https://www.iflscience.com/voyager-will-reach-a-theoretical-region-in-300-years-and-will-take-30000-years-to-go-through-it-80288"
GUIN = "https://www.guinnessworldrecords.com/world-records/114785-first-image-of-earth-and-the-moon-in-a-single-frame-from-space"
ESA = "https://www.esa.int/Science_Exploration/Space_Science/Cassini-Huygens/Facts_about_Titan"
OCT2 = "https://interestingengineering.com/space/nasas-voyager-1-briefly-went-silent"
LIVE = "https://www.livescience.com/space/space-exploration/voyager-1s-light-day-milestone-50-years-of-amazing-solar-system-discoveries-in-photos"
PLAN2 = "https://www.planetary.org/space-missions/voyager"
SKY2 = "https://www.skyatnightmagazine.com/space-missions/nasa-voyager-mission-full-story"
NYER = "https://www.newyorker.com/tech/annals-of-technology/voyager-golden-record-40th-anniversary-timothy-ferris"   # by the record's producer
BBC = "https://www.bbc.com/future/article/20170818-voyager-inside-the-worlds-greatest-space-mission"
SP1 = "https://www.space.com/17688-voyager-1.html"
HARF = "https://harfordastro.org/blog-4-1/the-grand-voyage"
PLAN = "https://www.planetary.org/articles/the-voyager-golden-records"

# ================================================================ 0 HOOK
b.look(search="File:Voyager spacecraft model.png", **SPACE)
B("voice", "మన భూమికి అన్నిటికంటే దూరంలో ఉన్న మెషిన్‌లో, ఒక తెలుగు గొంతు ఉంది.",
  "Mana bhoomiki annitikante dhooramlo unna machine lo, oka Telugu gonthu undhi.", 0, [
    S(CRAFT + ", drifting alone, the gold disc catching one glint of light", "the farthest machine from home carries a voice",
      "thin booms, dull white dish, gold disc glowing softly", "medium wide shot, 35 mm lens, craft on the left third", hero=True, frm="still",
      label="A TELUGU VOICE", clip=(
          "the probe hangs still in the dark, stars behind it.",
          "a soft glint of light slides slowly across the gold disc.",
          "the camera moves a little closer to the gold disc.",
          "very slow push in", "vacuum: nothing drifts, the craft stays rigid", "deep quiet hum")),
    P("The Sounds of Earth - GPN-2000-001976.jpg#22", cue="తెలుగు")])
B("aliens", "ఏలియన్స్ ఎప్పుడైనా వింటారేమో అని, నాసా పంపిన గొంతు అది.",
  "Aliens eppudainaa vintaaremo ani, NASA pampina gonthu adhi.", 0, [
    S("a tall thin alien silhouette holding up " + DISC, "somebody out there finds our record", "long thin fingers, gold light on its hands, face lost in shadow",
      "low angle, 35 mm lens", people="one alien figure in shadow, no human"), P("Mounting-the-golden-record 30269499363 o.jpg", cue="నాసా")])
B("proof", "నాసా వెబ్‌సైట్‌లోనే ఉంది చూడండి. తెలుగు మాట్లాడే వాళ్ల నుంచి శుభాకాంక్షలు!",
  "NASA website lone undhi choodandi. Telugu maatlaade vaalla nunchi shubhaakaankshalu!", 0,
  scene=doc("Greetings to the Universe in 55 Different Languages", "NASA: " + GREET, "TELUGU, ON NASA'S PAGE",
            ["Greetings. Best wishes from Telugu-speaking people."], "Greetings. Best wishes from Telugu-speaking people."),
  search="File:The Sounds of Earth Record Cover - GPN-2000-001978.jpg", reveal=True)
B("mute", "దాన్ని మోసుకెళ్తున్న వాయేజర్ వన్... ట్వంటీ ట్వంటీ సిక్స్ నవంబర్‌లో, సడన్‌గా మూగబోయింది.",
  "Dhaanni mosukelthunna Voyager one... twenty twenty six November lo, sudden gaa moogaboyindhi.", 0, [
    P("Voyager spacecraft model.png"), S("rows of engineers staring at a wall screen with one flat glowing line", "the data stops",
                                         "a flat line, cold coffee cups, hands on heads", cue="మూగబోయింది", **ROOM)])
B("4days", "ప్రపంచ రికార్డుకి ఇంకా నాలుగు రోజులే. సిగ్నల్ వస్తోంది, కానీ అందులో ఒక్క మాట లేదు.",
  "Prapancha recorduki inkaa naalugu rojule. Signal vasthondhi, kaani andhulo okka maata ledhu.", 0, [
    P("Deep Space Station 43 (DSS-43) Antenna.png"), P("Voyager 1 Radio Signal 21 Feb 2013.jpg", cue="సిగ్నల్")])
B("old", "దాన్ని మళ్ళీ మాట్లాడించింది కొత్త టెక్నాలజీ కాదు. నలభై అయిదేళ్ల కింద రాసి పెట్టిన ఒక నోట్!",
  "Dhaanni malli maatlaadinchindhi kottha technology kaadhu. Nalabhai ayidhella kindha raasi pettina oka note!", 0, [
    S("an old yellowed engineering folder being opened on a desk under a lamp", "an old record holds the answer",
      "typed pages turned away from the camera, paper clips, dust in the light", "close-up, 85 mm lens", label="A NOTE FROM 1981", **ROOM)], reveal=True)
B("promise", "ఆ తెలుగు గొంతు అక్కడికి ఎలా చేరింది? ఇప్పుడు ఎక్కడుంది? ఈ కథ చివర్లో తెలుస్తుంది.",
  "Aa Telugu gonthu akkadiki elaa cherindhi? Ippudu ekkadundhi? Ee katha chivarlo thelusthundhi.", 0, [
    P("The Sounds of Earth Record Cover - GPN-2000-001978.jpg#25"), F("milky way stars", 1, "PIA17461 Heading toward Gliese 445.jpg", cue="ఎక్కడుంది")])

# ================================================================ 1 ONE LIGHT-DAY
b.look(search="File:An artist’s concept of the Voyager spacecraft.jpg")
B("torch", "ముందు అది ఎంత దూరంలో ఉందో ఊహించండి. మీరు ఆకాశం వైపు ఒక టార్చ్ వేశారు అనుకుందాం.",
  "Mundhu adhi entha dhooramlo undho oohinchandi. Meeru aakaasham vaipu oka torch vesaaru anukundhaam.", 1, [
    S("a hand holding a steel torch pointed up at the night sky, its beam fading into the stars", "a torch is pointed at the sky",
      "dust in the beam, steel torch, tiled roofs below", "low angle, 24 mm lens", **{**HOME, "people": "one Indian hand and arm only, no face"}),
    F("stars night sky", 1, "PIA17461 Heading toward Gliese 445.jpg", cue="ఆకాశం")])
B("moon", "ఆ వెలుగు చంద్రుడిని ఒకటిన్నర సెకనులోపే చేరుతుంది. ఇదే అన్నిటికంటే వేగమైనది.",
  "Aa velugu chandrudini okatinnara second lope cheruthundhi. Idhe annitikante vegamainadhi.", 1, [
    P("FullMoon2010.jpg")])
B("nept", "సూర్యుడి వెలుగు మనల్ని దాటాక, ఆఖరి గ్రహం నెప్ట్యూన్‌ని చేరడానికి నాలుగు గంటలు పడుతుంది.",
  "Sooryudi velugu manalni dhaataaka, aakhari graham Neptune ni cheradaaniki naalugu gantalu paduthundhi.", 1, [
    P("Neptune Full.jpg")])
B("24h", "మరి వాయేజర్ వన్‌ని చేరడానికి? ఒక రోజు మొత్తం. ఇరవై నాలుగు గంటలు!",
  "Mari Voyager one ni cheradaaniki? Oka roju mottham. Iravai naalugu gantalu!", 1, [
    P("An artist’s concept of the Voyager spacecraft.jpg"), F("voyager 1", 8, "Voyager spacecraft model.png", cue="ఇరవై")], reveal=True, callout="24", callout_sub="గంటలు")
B("bus", "వంద స్పీడ్‌లో, ఆగకుండా కారు నడిపితే ఎన్నేళ్లు పడుతుందో తెలుసా? దాదాపు ముప్పై వేల ఏళ్లు.",
  "Vandha speed lo, aagakundaa car nadipithe ennellu paduthundho thelusaa? Dhaadhaapu muppai vela ellu.", 1, [
    F("hyderabad road", 1, "The Earth seen from Apollo 17.jpg"), S("a small old Indian car driving on an empty dark highway that runs straight up into the stars",
                                                   "a road trip of thirty thousand years", "red tail lights, white road lines, a sky full of stars", "wide low angle, 24 mm lens",
                                                   cue="ముప్పై", **{**HOME, "setting": "an endless empty highway in dry Telangana land at night"})])
B("news", "నవంబర్ పద్దెనిమిదిన, మనిషి చేసిన ఒక వస్తువు మొదటిసారి అంత దూరం చేరింది.",
  "November padhdhenimidhina, manishi chesina oka vasthuvu modhatisaari antha dhooram cherindhi.", 1,
  scene=doc("NASA’s Voyager 1 Makes History Reaching One Light-Day From Earth", LD, "ONE LIGHT-DAY",
            ["NASA’s Voyager 1 probe, humanity’s farthest-flying spacecraft, has reached one light-day from Earth, after more than 49 years of constant travel."],
            "has reached one light-day from Earth", style="news", outlet="NASA JPL", date="Nov 2026"))
B("2days", "అక్కడికి హలో అని పంపితే, జవాబు వినడానికి రెండు రోజులు ఆగాలి.",
  "Akkadiki hello ani pampithe, javaabu vinadaaniki rendu rojulu aagaali.", 1, [
    P("Goldstone DSN antenna.jpg#15"), F("radio telescope night", 1, "Dawn in the Apollo Valley, Goldstone Deep Space Communications Complex.jpg", cue="రెండు")])
B("speed", "ఇప్పటికీ అది ఆగలేదు. గంటకి అరవై ఒక్క వేల కిలోమీటర్ల స్పీడ్‌లో వెళ్తూనే ఉంది.",
  "Ippatikee adhi aagaledhu. Gantaki aravai okka vela kilometerla speed lo velthoone undhi.", 1, [
    S(CRAFT + ", seen from behind, heading away into the dark", "it never stopped", "long boom, faint light on the dish edge")],
  callout="61,000 KM/H")
B("wgl", "అంటే హైదరాబాద్ నుంచి వరంగల్‌కి... పది సెకన్లలోపే!",
  "Ante Hyderabad nunchi Warangal ki... padhi second la lope!", 1,
  scene=geomap([([78.4867, 17.385], "Hyderabad", 0.4), ([79.5941, 17.9689], "Warangal", 1.8)], [([78.4867, 17.385], [79.5941, 17.9689], 1.2)]))
B("crore", "మొత్తం దూరం దాదాపు రెండు వేల ఆరు వందల కోట్ల కిలోమీటర్లు. కళ్లు తిరిగే లెక్క.",
  "Mottham dhooram dhaadhaapu rendu vela aaru vandhala kotla kilometerlu. Kallu thirige lekka.", 1, [
    P("Voyager 1's view of Solar System (artist's impression).jpg")], callout="2,600 కోట్ల", callout_sub="కిలోమీటర్లు")
B("5yr", "ఇంత దూరం వెళ్తుందని, దాన్ని తయారుచేసిన వాళ్లే అనుకోలేదు. అయిదేళ్లు పనిచేస్తే చాలనుకున్నారు.",
  "Intha dhooram velthundhani, dhaanni thayaaruchesina vaalle anukoledhu. Ayidhellu panichesthe chaalanukunnaaru.", 1, [
    P("Voyager Proof Test Model and Cleanroom PIA21476.jpg"), P("Voyager 2 Flight Hardware PIA21478.jpg#8", cue="అయిదేళ్లు")])
B("luck", "నిజం చెప్పాలంటే, మొదటి రోజే దాని కథ ముగిసిపోయేది.",
  "Nijam cheppaalante, modhati roje dhaani katha mugisipoyedhi.", 1, [P("Voyager 1 reencapsulated.jpg#5")])

# ================================================================ 2 LAUNCH
b.look(search="File:Voyager 2 Encapsulation PIA21728.jpg", **PAD)
B("175", "సిక్స్టీస్‌లో నాసా ఇంజనీర్లు ఆకాశంలో ఒక వింత గమనించారు. నాలుగు పెద్ద గ్రహాలు, ఒకే వైపుకి వస్తున్నాయి.",
  "Sixties lo NASA engineers aakaashamlo oka vintha gamaninchaaru. Naalugu peddha grahaalu, oke vaipuki vasthunnaayi.", 2, [
    S("four giant planets lined up along one gentle curve in black space, Jupiter nearest, then Saturn, Uranus and Neptune", "four planets fall into line",
      "striped Jupiter, ringed Saturn, pale blue Uranus, deep blue Neptune", "wide shot, 35 mm lens", label="ONCE IN 175 YEARS", te="నూట డెబ్బై అయిదేళ్లకి ఒకసారి", **SPACE)])
B("once", "జూపిటర్, సాటర్న్, యురేనస్, నెప్ట్యూన్. ఇలా జరిగేది నూట డెబ్బై అయిదేళ్లకి ఒక్కసారే!",
  "Jupiter, Saturn, Uranus, Neptune. Ilaa jarigedhi noota debbai ayidhellaki okkasaare!", 2, None,
  check("175 ఏళ్లకి ఒకసారి", ("జూపిటర్", True, 0.3), ("సాటర్న్", True, 0.9), ("యురేనస్", True, 1.5), ("నెప్ట్యూన్", True, 2.1)),
  search="File:Voyager 1 Image of Jupiter with Io and Europa.jpg", reveal=True)
B("sling", "అప్పుడు ఒక గ్రహం బలంతో, ఇంకో గ్రహానికి దూకేయొచ్చు. ఒడిసెల నుంచి రాయి వదిలినట్టు.",
  "Appudu oka graham balamtho, inko grahaaniki dhookeyochu. Odisela nunchi raayi vadhilinattu.", 2, [
    S("an Indian farm boy's hand whirling a rope sling with a stone above a green millet field", "the stone is about to fly", "blurred rope circle, birds rising from the crop",
      people="one Indian boy seen from behind, face not visible", setting="a millet field in Andhra in the morning", weather="clear breezy morning", light="soft golden sun")])
B("12yr", "ముప్పై ఏళ్ల ప్రయాణం, పన్నెండేళ్లకి తగ్గిపోతుంది. మిస్ అయితే మళ్ళీ మన మునిమనవళ్ల కాలానికే.",
  "Muppai ella prayaanam, pannendellaki thaggipothundhi. Miss ayithe malli mana munimanavalla kaalaanike.", 2, [
    P("Voyager System Test Configuration PIA21729.jpg"), P("Voyager Antenna Dish Construction PIA21479.jpg", cue="మిస్")])
B("twins", "అందుకే ఒకటి కాదు, కవలల్ని తయారుచేశారు. వాయేజర్ టూ ముందు వెళ్ళింది, పదహారు రోజుల తర్వాత వాయేజర్ వన్.",
  "Andhuke okati kaadhu, kavalalni thayaaruchesaaru. Voyager two mundhu vellindhi, padhahaaru rojula tharvaatha Voyager one.", 2, [
    P("Voyager Testing 1976 PIA21732.jpg#5"), P("Voyager 2 Encapsulation PIA21728.jpg#10", cue="వాయేజర్")])
B("fail", "వాయేజర్ వన్ లాంచ్ దాదాపు ఫెయిలైంది. ఆ రోజు నైంటీన్ సెవెంటీ సెవెన్, సెప్టెంబర్ అయిదు.",
  "Voyager one launch dhaadhaapu fail ayindhi. Aa roju nineteen seventy seven, September ayidhu.", 2, [
    F("voyager 1", 1, "Voyager 1 reencapsulated.jpg"), F("voyager 1", 3, "Voyager 1 reencapsulated.jpg", cue="సెప్టెంబర్")])
B("mix", "రాకెట్ బాగానే లేచింది. కానీ పైకి వెళ్ళాక, లెక్క తప్పింది. ఒక ఇంజన్ ముందే ఆగిపోయింది.",
  "Rocket baagaane lechindhi. Kaani paiki vellaaka, lekka thappindhi. Oka engine mundhe aagipoyindhi.", 2, [
    S("a silver two-stage rocket high above the curve of the Earth, its engine flame going out too early", "one engine stops too soon",
      "thin blue air layer below, white frost on the metal", "medium wide, 35 mm lens", setting="the edge of space above the Atlantic Ocean, dark blue sky", weather="thin high air")])
B("slow", "రావాల్సిన వేగం రాలేదు. ఇక పైనున్న చిన్న రాకెట్, ఆ లోటంతా ఒంటరిగా పూడ్చాలి.",
  "Raavaalsina vegam raaledhu. Ika painunna chinna rocket, aa lotanthaa ontarigaa poodchaali.", 2, [
    S("a short silver upper rocket stage burning alone high above the dark Earth", "the last rocket must save the mission",
      "two bright engine nozzles, thin blue horizon, frost flakes", "three-quarter view, 50 mm lens", setting="low Earth orbit above the dark ocean", weather="vacuum")])
B("burn", "అది మండుతూనే ఉంది. అయిదు వందల కిలోలకి పైగా ఇంధనం, ఎక్స్‌ట్రాగా తాగేసింది.",
  "Adhi manduthoone undhi. Ayidhu vandhala kilolaki paigaa indhanam, extra gaa thaagesindhi.", 2, [
    S("a close view of a round fuel gauge with its needle almost at the empty end, dim red light", "the tank runs dry",
      "scratched glass, trembling needle, no writing", "macro close-up, 100 mm lens", **ROOM)], callout="500+ KG")
B("35s", "చివరికి వేగం అందింది. అప్పుడు ట్యాంకులో మిగిలింది, మూడున్నర సెకన్లకి సరిపడే ఇంధనం!",
  "Chivariki vegam andhindhi. Appudu tank lo migilindhi, moodunnara second laki saripade indhanam!", 2,
  scene=doc("Voyager 1 Probe's 35-Year Trek to Interstellar Space Almost Never Was", "Space.com: " + SPACE35, "3.5 SECONDS LEFT",
            ["there were only three and a half seconds of propellant left in the Centaur tanks"],
            "three and a half seconds of propellant left"), reveal=True)
B("breath", "మూడున్నర సెకన్లు. మీరు ఒక్కసారి ఊపిరి పీల్చి, వదిలేంత టైమ్.",
  "Moodunnara second lu. Meeru okkasaari oopiri peelchi, vadhilentha time.", 2, [
    S("a rocket's white trail curving over the Florida sea at morning", "it just made it", "calm sea, marsh birds, thin white trail", "wide shot, 24 mm lens")])
B("gift", "ఆ చిన్న అదృష్టమే లేకపోతే, మనిషి ఏం చూడలేకపోయేవాడో తెలుసా?",
  "Aa chinna adhrushtame lekapothe, manishi em choodalekapoyevaado thelusaa?", 2, [
    P("Jupiter and Io as seen by Voyager 1.jpg")])

# ================================================================ 3 PLANETS
b.look(search="File:Jupiter from Voyager 1.jpg", **SPACE)
B("jup", "ఏడాదిన్నర తర్వాత, దాని కెమెరా ముందుకి జూపిటర్ వచ్చింది.",
  "Edaadhinnara tharvaatha, dhaani camera mundhuki Jupiter vachindhi.", 3, [
    F("voyager 1", 5, "Voyager 1 Image of Jupiter with Io and Europa.jpg")])
B("spot", "భూమి మీద ఏ టెలిస్కోప్‌కీ అప్పటిదాకా దొరకనంత క్లియర్‌గా, మేఘాల సుడిగుండాలు కనిపించాయి.",
  "Bhoomi meedha e telescope ki appatidhaakaa dhorakanantha clear gaa, meghaala sudigundaalu kanipinchaayi.", 3, [
    P("Jupiter from Voyager 1.jpg"), P("Jupiter's Great Red Spot mosaic from Voyager 1.jpg#25", cue="సుడిగుండాలు")])
B("19k", "వేల కొద్దీ ఫోటోలు పంపింది. కానీ షాక్ ఇచ్చింది జూపిటర్ కాదు, దాని చుట్టూ తిరిగే ఒక చంద్రుడు.",
  "Vela koddhee photolu pampindhi. Kaani shock ichindhi Jupiter kaadhu, dhaani chuttoo thirige oka chandrudu.", 3, [
    P("Voyager 1 Image of Jupiter with Io and Europa.jpg"), P("PIA00023 Io - Full Disk.jpg", cue="చంద్రుడు")])
B("io", "పేరు ఐయో! పేరుకి తగ్గట్టే, దాన్ని చూసి అందరూ నోరెళ్లబెట్టారు.",
  "Peru Io! Peruki thaggatte, dhaanni choosi andharoo norellabettaaru.", 3, [P("PIA00023 Io - Full Disk.jpg")])
B("plume", "దాని అంచు మీద నీలం రంగు పొగ లేస్తోంది. అది మేఘం కాదు.",
  "Dhaani anchu meedha neelam rangu poga lesthondhi. Adhi megham kaadhu.", 3, [
    P("Io with Loki Plume on Bright Limb (cropped).jpg"),
    S("a yellow-orange moon with dark volcanic spots, a tall faint blue umbrella-shaped plume rising from its edge into black space",
      "a volcano on another world", "sulphur-yellow ground, black lava lakes, thin blue plume", "wide shot, 50 mm lens", cue="మేఘం", frm="still", clip=(
          "the yellow moon hangs still, a thin blue plume stands on its edge.",
          "the plume glows a little brighter and its fine dust spreads gently outward.",
          "dust falls slowly back in a wide soft arch.",
          "locked camera, tiny push in", "low gravity: dust moves slowly in smooth arcs", "very low rumble"))])
B("volc", "అగ్నిపర్వతం! భూమి బయట, మండుతున్న అగ్నిపర్వతాన్ని మనిషి చూడటం అదే మొదటిసారి.",
  "Agniparvatham! Bhoomi bayata, manduthunna agniparvathaanni manishi choodatam adhe modhatisaari.", 3,
  scene=doc("Voyager Fact Sheet", "NASA: " + FACT, "VOLCANOES ON IO",
            ["It was the first time active volcanoes had been seen on another body in the solar system."],
            "It was the first time active volcanoes had been seen on another body in the solar system."), reveal=True)
B("rings", "తర్వాత సాటర్న్. దాని రింగులు నాలుగో అయిదో కాదు, వందల సన్నని రింగులని తేలింది.",
  "Tharvaatha Saturn. Dhaani ringulu naalugo ayidho kaadhu, vandhala sannani ringulani thelindhi.", 3, [
    F("voyager 1", 4, "Crescent Saturn as seen from Voyager 1.jpg"), P("Saturn's ring system - Voyager 1.jpg", cue="వందల")])
B("titanq", "అక్కడే ఒక కష్టమైన నిర్ణయం. సాటర్న్ చంద్రుల్లో పెద్దదైన టైటాన్‌కి, దగ్గరగా వెళ్లాలా వద్దా?",
  "Akkade oka kashtamaina nirnayam. Saturn chandrullo peddhadhaina Titan ki, dhaggaragaa vellaalaa vaddhaa?", 3, [
    P("Titan's thick haze layer-picture from voyager1.jpg")])
B("price", "టైటాన్‌కి దట్టమైన గాలి ఉంది. కానీ అటు వెళ్తే దారి వంగిపోతుంది, ఇక ఏ గ్రహాన్నీ చూడలేదు.",
  "Titan ki dhattamaina gaali undhi. Kaani atu velthe dhaari vangipothundhi, ika e grahaanni choodaledhu.", 3, [
    P("Titan Haze.jpg"), S(CRAFT + " passing a huge hazy orange moon, its path bending upward away from ringed Saturn", "the path bends for ever",
                           "orange haze edge, distant rings", cue="వంగిపోతుంది")])
B("chose", "సైంటిస్ట్స్ టైటాన్‌నే ఎంచుకున్నారు. నారింజ రంగు పొగమంచు తప్ప, నేల కనిపించనే లేదు.",
  "Scientists Titan ne enchukunnaaru. Naarinja rangu pogamanchu thappa, nela kanipinchane ledhu.", 3, [
    P("Titan's thick haze layer-picture from voyager1.jpg")])
B("dark", "వాయేజర్ వన్ దారి పైకి వంగింది. గ్రహాలన్నీ కిందే ఉండిపోయాయి. ముందు ఉన్నది చీకటి మాత్రమే.",
  "Voyager one dhaari paiki vangindhi. Grahaalannee kindhe undipoyaayi. Mundhu unnadhi cheekati maathrame.", 3, [
    P("Crescent Saturn as seen from Voyager 1.jpg"), S(CRAFT + ", small, facing an empty black sky", "only darkness ahead", "tiny craft, vast black", "very wide shot, 24 mm lens", cue="చీకటి")])
B("sagan0", "అందరూ మిషన్ అయిపోయింది అనుకున్నారు. కానీ ఒక మనిషికి, ఇంకో ఫోటో కావాలి.",
  "Andharoo mission ayipoyindhi anukunnaaru. Kaani oka manishiki, inko photo kaavaali.", 3, [
    S("an old wooden desk with star photographs and a globe under a lamp, an empty chair", "one more photograph", "scattered prints of planets, a small blue globe", **{**ROOM, "people": "no people visible"})])

# ================================================================ 4 PALE BLUE DOT
b.look(search="File:Pale Blue Dot from Voyager 1 - PIA23645.png")
B("wish", "కార్ల్ సేగన్ ఒక వింత కోరిక కోరారు. కెమెరాని వెనక్కి తిప్పి, మన భూమిని ఫోటో తీద్దాం అని.",
  "Carl Sagan oka vintha korika koraaru. Camera ni venakki thippi, mana bhoomini photo theedhdhaam ani.", 4, [
    S(CRAFT + ", its small camera arm turning back towards a tiny distant sun", "it turns to look home", "camera lens glint, one bright star far away",
      frm="still", clip=("the probe is still, its camera arm points into the dark.", "the small camera arm turns slowly towards one bright distant star.",
                         "the lens catches a tiny point of light.", "locked camera", "vacuum, slow precise mechanical turn", "soft mechanical whirr"))])
B("small", "ఫోటోలో పెద్దగా ఏమీ కనిపించదని ఆయనకీ తెలుసు. అయినా, మనం ఎంత చిన్నవాళ్లమో అందరూ చూడాలన్నారు.",
  "Photolo peddhagaa emee kanipinchadhani aayanakee thelusu. Ayinaa, manam entha chinnavaallamo andharoo choodaalannaaru.", 4, [
    F("earth from space", 3, "The Earth seen from Apollo 17.jpg")])
B("1990", "తొమ్మిదేళ్లు ఆగాల్సి వచ్చింది. చివరికి నైంటీన్ నైంటీ, ఫిబ్రవరి పద్నాలుగున ఓకే అన్నారు.",
  "Thommidhellu aagaalsi vachindhi. Chivariki nineteen ninety, February padhnaaluguna okay annaaru.", 4, [
    P("Goldstone Deep Space Communication Complex - GPN-2000-000506.jpg")])
B("600", "అప్పటికి అది ఆరు వందల కోట్ల కిలోమీటర్ల దూరంలో ఉంది. అక్కడి నుంచి, ఇంటివైపు తిరిగింది.",
  "Appatiki adhi aaru vandhala kotla kilometerla dhooramlo undhi. Akkadi nunchi, intivaipu thirigindhi.", 4, [
    P("Voyager 1's view of Solar System (artist's impression).jpg#10")], callout="600 కోట్ల", callout_sub="కిలోమీటర్లు")
B("60", "వరసగా అరవై ఫోటోలు. భూమిని తీసిన ముప్పై నాలుగు నిమిషాలకే, కెమెరాలు శాశ్వతంగా ఆగిపోయాయి.",
  "Varasagaa aravai photolu. Bhoomini theesina muppai naalugu nimishaalake, cameralu shaashwathamgaa aagipoyaayi.", 4, [
    P("Pale Blue Dot from Voyager 1 - PIA23645.png#30"), S("the round glass lens of an old space camera going dark, the last reflection of a star fading", "its eyes close for ever",
                                           "dusty metal ring, one fading star reflection", "macro close-up, 100 mm lens", cue="శాశ్వతంగా")])
B("pixel", "ఆ ఫోటోలో మన భూమి ఎంత ఉందో తెలుసా? ఒకే ఒక్క పిక్సెల్ అంత!",
  "Aa photolo mana bhoomi entha undho thelusaa? Oke okka pixel antha!", 4, [
    P("Pale Blue Dot from Voyager 1 - PIA23645.png")], reveal=True)
B("us", "మన ఊళ్లు, మన గొడవలు, మనం ప్రేమించిన వాళ్లు... అన్నీ ఆ చుక్కలోనే.",
  "Mana oollu, mana godavalu, manam preminchina vaallu... annee aa chukkalone.", 4, [
    F("india crowd", 1, "The Earth seen from Apollo 17.jpg"), P("Pale Blue Dot from Voyager 1 - PIA23645.png#30", cue="చుక్కలోనే")])
B("wall", "నాసా ఆ ఫోటోని గోడకి పెడితే, జనం ఆ చుక్కని ముట్టుకోవడం ఆపలేదు. మళ్ళీ మళ్ళీ కొత్త ఫోటో పెట్టాల్సి వచ్చింది.",
  "NASA aa photoni godaki pedithe, janam aa chukkani muttukovadam aapaledhu. Malli malli kottha photo pettaalsi vachindhi.", 4, [
    S("a finger gently touching a tiny pale dot on a large dark photograph on a wall", "everyone wants to touch home", "worn spot on the print, soft reflections",
      "close-up, 85 mm lens", **{**ROOM, "setting": "a quiet museum hall with a very long dark photograph on the wall", "people": "one hand only, no face"})])
B("blind", "కళ్లు మూసుకున్న వాయేజర్, ఆ చీకట్లో ఇంకా ఎంత దూరం వెళ్లగలదు?",
  "Kallu moosukunna Voyager, aa cheekatlo inkaa entha dhooram vellagaladhu?", 4, [
    F("milky way stars", 3, "PIA17461 Heading toward Gliese 445.jpg")])
B("bubble", "సూర్యుడి చుట్టూ ఒక పెద్ద బుడగ ఉంటుంది. సూర్యుడి నుంచి వీచే గాలే ఆ బుడగని ఊదుతుంది.",
  "Sooryudi chuttoo oka peddha budaga untundhi. Sooryudi nunchi veeche gaale aa budagani oodhuthundhi.", 4, [
    F("heliosphere", 1, "PIA22566-VoyagerProgram&Heliosphere-Chart-20181003.jpg"), F("heliosphere", 2, "Voyager 1 entering heliosheath region.jpg", cue="గాలే")])
B("2012", "ట్వంటీ ట్వెల్వ్ ఆగస్టులో ఆ బుడగని దాటేసింది. నక్షత్రాల మధ్యలోకి అడుగుపెట్టిన మొదటి మెషిన్, మన వాయేజర్ వన్!".replace("మన వాయేజర్", "వాయేజర్"),
  "Twenty twelve August lo aa budagani dhaatesindhi. Nakshathraala madhyaloki adugupettina modhati machine, Voyager one!", 4, [
    P("PIA22566-VoyagerProgram&Heliosphere-Chart-20181003.jpg"), S(CRAFT + " crossing a faint glowing curved veil of light into darker space", "it leaves the Sun's bubble",
                                                                 "thin golden veil behind, cold stars ahead", cue="నక్షత్రాల", label="INTERSTELLAR", te="నక్షత్రాల మధ్య")], reveal=True)
B("alone", "అక్కడి నుంచి దాని కష్టాలు మొదలయ్యాయి. ముసలి మెషిన్, రిపేర్ చేసేవాళ్లు లేని చోటు.",
  "Akkadi nunchi dhaani kashtaalu modhalayyaayi. Musali machine, repair chesevaallu leni chotu.", 4, [P("Voyager Spacecraft During Vibration Testing - GPN-2003-000008.jpg#5")])

# ================================================================ 5 SILENCE
b.look(search="File:Deep Space Station 43 (DSS-43) Antenna.png", **ROOM)
B("nov14", "వాయేజర్ వన్ ఒకే తేదీన రెండుసార్లు మూగబోయింది. నవంబర్ పద్నాలుగు!",
  "Voyager one oke thedheena rendusaarlu moogaboyindhi. November padhnaalugu!", 5, [
    S("an old wall calendar page curling in the dark beside a silent radio set", "the same date, twice", "blank squares with no writing, one red circle, dust",
      "close-up, 85 mm lens", label="NOVEMBER 14", people="no people visible")], reveal=True)
B("2023", "మొదటిసారి ట్వంటీ ట్వంటీ త్రీలో. సిగ్నల్ వస్తోంది, కానీ అందులో అర్థమయ్యేది ఒక్కటీ లేదు.",
  "Modhatisaari twenty twenty three lo. Signal vasthondhi, kaani andhulo arthamayyedhi okkatee ledhu.", 5, [
    P("Dawn in the Apollo Valley, Goldstone Deep Space Communications Complex.jpg"), S("a green monitor full of broken jagged lines reflected in a pair of spectacles", "nothing makes sense", "jagged lines, tired hands", cue="అర్థమయ్యేది")])
B("chip", "నాలుగు నెలలు వెతికాక తెలిసింది. లోపల ఒకే ఒక్క చిన్న చిప్ చచ్చిపోయింది.",
  "Naalugu nelalu vethikaaka thelisindhi. Lopala oke okka chinna chip chachipoyindhi.", 5, [
    S("one small burnt chip among rows of healthy chips on an old green circuit board", "one chip is dead", "dull gold pins, solder, dust, one dark scorched square", "macro close-up, 100 mm lens", people="no people visible", setting="an old 1970s spacecraft computer on a dark lab bench")])
B("code", "వెళ్లి మార్చలేం కదా! అందుకే ఆ చిప్‌లోని కోడ్‌ని ముక్కలు చేసి, వేరే ఖాళీల్లో సర్దేశారు.",
  "Velli maarchalem kadhaa! Andhuke aa chip loni code ni mukkalu chesi, vere khaaleello sardhesaaru.", 5, [
    S("an old 1970s circuit board with rows of small chips, one chip burnt dark, tiny lights moving to the others", "the code finds a new home", "gold pins, green board, one black chip",
      "macro close-up, 100 mm lens", people="no people visible", frm="still", clip=(
          "a row of old chips lies still, one of them dark.", "small points of light glow softly on the chips around the dark one.", "the glow settles evenly.",
          "very slow slide to the right", "solid parts do not move, only light changes", "faint electric hum")), P("Voyager Testing 1976 PIA21732.jpg#45", cue="ఖాళీల్లో")])
B("68kb", "దాని కంప్యూటర్ల మెమరీ అంతా కలిపినా, అరవై ఎనిమిది కేబీ. మీ ఫోన్‌లో ఒక్క ఫోటో కూడా పట్టదు!",
  "Dhaani computerla memory anthaa kalipinaa, aravai enimidhi KB. Mee phone lo okka photo koodaa pattadhu!", 5, [
    P("Voyager 1 digital recorder.jpg")], callout="68 KB")
B("5mon", "అయిదు నెలల తర్వాత, అది మళ్ళీ మాట్లాడింది.",
  "Ayidhu nelala tharvaatha, adhi malli maatlaadindhi.", 5, [
    S("engineers around a meeting table raising their arms in joy", "it speaks again after five months", "paper cups, laptops, raised hands")])
B("thr", "ఇది ఇక్కడితో ఆగలేదు. యాంటెన్నాని భూమి వైపు తిప్పి ఉంచే చిన్న ఇంజన్లు, మూసుకుపోతున్నాయి.",
  "Idhi ikkadithoe aagaledhu. Antenna ni bhoomi vaipu thippi unche chinna enginelu, moosukupothunnaayi.".replace("ikkadithoe", "ikkaditho"), 5, [
    S("a tiny rocket thruster nozzle on the side of an old space probe, dark residue inside its mouth", "the small engines are clogging", "scratched metal, black crust, fine pipes",
      "macro close-up, 100 mm lens", **SPACE)])
B("dead", "పాత సెట్ ఇంకోటి ఉంది. కానీ అది రెండు వేల నాలుగులోనే చనిపోయిందని వదిలేశారు.",
  "Paatha set inkoti undhi. Kaani adhi rendu vela naalugulone chanipoyindhani vadhilesaaru.", 5, [
    P("Voyager Testing 1976 PIA21732.jpg#45")])
B("doubt", "ఒక ఇంజనీర్‌కి డౌట్ వచ్చింది. అది చనిపోలేదేమో... లోపల ఒక స్విచ్ తప్పుగా పడిందేమో?",
  "Oka engineer ki doubt vachindhi. Adhi chanipoledhemo... lopala oka switch thappugaa padindhemo?", 5, [
    S("an engineer's hands over an old hand-drawn circuit plan, one finger stopping at a small switch symbol", "one engineer has a doubt", "pencil marks, coffee ring, desk lamp",
      "over the shoulder, 50 mm lens")])
B("risk", "గురి తప్పితే చిన్న పేలుడు. అయినా కమాండ్ పంపి, జవాబు కోసం ఊపిరి బిగపట్టి కూర్చున్నారు.",
  "Guri thappithe chinna peludu. Ayinaa command pampi, javaabu kosam oopiri bigapatti koorchunnaaru.", 5, [
    P("Canberra Deep Space Communication Complex - general view (2174403243).jpg"), S("a silent row of engineers at their desks watching one dark screen, a wall clock above", "waiting for an answer", "clock without numbers, folded hands", cue="ఊపిరి")])
B("alive", "ఇరవై ఏళ్లుగా చచ్చిపోయిన ఆ ఇంజన్లు... వేడెక్కాయి! మళ్ళీ బతికాయి.",
  "Iravai ellugaa chachipoyina aa enginelu... vedekkaayi! Malli bathikaayi.", 5, [
    S(CRAFT + ", close on its side where a tiny thruster gives one faint white puff", "a dead engine wakes", "faint white puff, cold metal, stars", "close three-quarter view, 50 mm lens",
      frm="still", clip=("the thruster nozzle is dark and still.", "a very small faint white puff leaves the nozzle.", "the puff spreads and fades into the dark.",
                         "locked camera", "vacuum: the puff spreads evenly and vanishes", "one soft hiss"), **SPACE)], reveal=True)
B("2026", "వాయేజర్ వన్ మళ్ళీ మూగబోయింది. ట్వంటీ ట్వంటీ సిక్స్, అదే నవంబర్ పద్నాలుగు!",
  "Voyager one malli moogaboyindhi. Twenty twenty six, adhe November padhnaalugu!", 5, [
    P("Looking towards the Gallaxy Tinbinbilla-3 (26802050359).jpg")])
B("empty", "ఆస్ట్రేలియాలోని యాంటెన్నాకి సిగ్నల్ దొరికింది. కానీ లోపల ఖాళీ. ఫోన్ ఎత్తి, ఏమీ మాట్లాడనట్టు.",
  "Australia loni antenna ki signal dhorikindhi. Kaani lopala khaalee. Phone eththi, emee maatlaadanattu.", 5,
  scene=geomap([([148.98, -35.40], "Canberra", 0.5), ([-118.17, 34.20], "NASA JPL", 2.6)], [([148.98, -35.40], [-118.17, 34.20], 1.4)]))
B("nocel", "రికార్డు కొట్టిన రోజు కూడా, వాయేజర్ మౌనంగానే ఉంది. ఇంజనీర్లు తల పట్టుకున్నారు.",
  "Record kottina roju koodaa, Voyager mounamgaane undhi. Engineers thala pattukunnaaru.", 5, [
    S("tired engineers with heads in hands in front of a wall screen showing one flat line", "the record day is silent", "unopened cake on a desk, cold coffee, flat line")])
B("files", "అప్పుడు పాత ఫైళ్లు తిరగేశారు. ఇలాంటిదే నైంటీన్ ఎయిటీ వన్‌లో, ఒకసారి జరిగింది!",
  "Appudu paatha files thiragesaaru. Ilaantidhe nineteen eighty one lo, okasaari jarigindhi!", 5, [
    S("hands turning old yellowed typed pages in a long archive aisle", "they search the old records", "cardboard boxes, dust, a small torch", "medium shot, 35 mm lens", frm="still",
      setting="a narrow archive room with tall shelves of old paper folders", people="one engineer seen from behind, face not visible", light="one hanging lamp, dust in the light", clip=(
          "hands rest on an old open folder.", "one yellowed page is turned slowly.", "the hand stops and rests on the page.",
          "slow push in over the shoulder", "paper bends softly, dust floats in the light", "paper rustle"))], reveal=True)
B("doc81", "జవాబు అందులోనే దొరికింది. కంప్యూటర్‌లో కొన్ని సెట్టింగ్స్ తారుమారయ్యాయి, అంతే!",
  "Javaabu andhulone dhorikindhi. Computer lo konni settings thaarumaarayyaayi, anthe!", 5,
  scene=doc("NASA’s Voyager 1 Sending Data to Earth Again", "NASA: " + B1210, "THE 1981 RECORDS",
            ["were ultimately assisted by records from 1981 documenting how misconfigured state vectors had caused a communications interruption."],
            "assisted by records from 1981"))
B("dec", "ఇరవై నాలుగు రోజుల మౌనం తర్వాత, వాయేజర్ మళ్ళీ పలికింది. తర్వాత సైన్స్ డేటా కూడా వచ్చేసింది.",
  "Iravai naalugu rojula mounam tharvaatha, Voyager malli palikindhi. Tharvaatha science data koodaa vachesindhi.", 5, [
    P("Goldstone DSN antenna.jpg#30"), F("voyager 1", 6, "An artist’s concept of the Voyager spacecraft.jpg", cue="డేటా")])
B("why", "కానీ ఆ సెట్టింగ్స్ ఎలా మారిపోయాయి? అది నాసాకి కూడా ఇంకా తెలియదు.",
  "Kaani aa settings elaa maaripoyaayi? Adhi NASA ki koodaa inkaa theliyadhu.", 5, [
    S(CRAFT + " very small in a vast dark sky", "nobody knows what happened out there", "one tiny craft, endless stars", "very wide shot, 24 mm lens", **SPACE)])

# ================================================================ 6 GOLDEN RECORD
b.look(search="File:The Sounds of Earth - GPN-2000-001976.jpg", **STUDIO)
B("tel", "ఒక తెలుగు గొంతు, నక్షత్రాల వైపు వెళ్తోంది. వాయేజర్ పక్కనే బిగించిన, బంగారు పూత రికార్డులో.",
  "Oka Telugu gonthu, nakshathraala vaipu velthondhi. Voyager pakkane biginchina, bangaaru pootha recordulo.", 6, [
    P("Record is attached to Voyager 1.jpg#15"), P("Voyager-golden-record-gold-plating-8-23-77 30217620534 o.jpg#10", cue="బంగారు")])
B("lp", "మన తాతల కాలం గ్రామఫోన్ ప్లేట్ లాంటిదే. రాగి మీద బంగారు పూత, పన్నెండు అంగుళాల సైజు.",
  "Mana thaathala kaalam gramophone plate laantidhe. Raagi meedha bangaaru pootha, pannendu angulaala size.", 6, [
    F("gramophone", 3, "The Sounds of Earth - GPN-2000-001976.jpg"), P("Voyager-golden-record-gold-plating-8-23-77 30217603524 o.jpg#15", cue="బంగారు")])
B("who", "ఎప్పుడైనా ఏలియన్స్‌కి దొరికితే, మనం ఎవరో తెలియాలి కదా! అందుకే భూమిని అందులో దాచారు.",
  "Eppudainaa aliens ki dhorikithe, manam evaro theliyaali kadhaa! Andhuke bhoomini andhulo dhaachaaru.", 6, [
    P("Voyager-phonograph-record-5-10-1977 30217463364 o.jpg"), P("The Sounds of Earth Record Cover - GPN-2000-001978.jpg#30", cue="భూమిని")])
B("55", "అందులో యాభై అయిదు భాషల్లో పలకరింపులు ఉన్నాయి. మరి తెలుగు ఎలా చేరింది?",
  "Andhulo yaabhai ayidhu bhaashallo palakarimpulu unnaayi. Mari Telugu elaa cherindhi?", 6, [
    P("Voyager-golden-record-etching-7-28-77 30548567140 o.jpg#5")], callout="55", callout_sub="భాషలు")
B("khare", "అమెరికాలో కార్నెల్ యూనివర్సిటీ. బిషున్ ఖరే అనే సీనియర్ సైంటిస్ట్, ఈ పనిని భుజాన వేసుకున్నారు.",
  "America lo Cornell University. Bishun Khare ane senior scientist, ee panini bhujaana vesukunnaaru.", 6, [
    S("a 1977 office desk with a black rotary telephone and an open notebook of phone numbers", "the calls begin", "coiled phone cord, pencil, steel tumbler, blurred notebook lines", "close-up, 85 mm lens",
      people="no people visible"), P("Voyager-recording-session-6-29-77 30769269392 o.jpg#10", cue="పనిని")])
B("calls", "టైమ్ కొన్ని వారాలే. ఆయనే స్వయంగా ఇండియన్ ఫ్రెండ్స్‌కి ఫోన్లు చేసి, రికార్డింగ్‌కి ఒప్పించారు.",
  "Time konni vaaraale. Aayane swayamgaa Indian friends ki phonelu chesi, recording ki oppinchaaru.", 6,
  scene=doc("Greetings to the Universe in 55 Different Languages", "Linda Salzman Sagan, on NASA: " + GREET, "HE CALLED HIS FRIENDS",
            ["He personally called friends and member of the Cornell Indian community, explaining the undertaking to them and asked for and received their cooperation."],
            "He personally called friends"))
B("rule", "ఏం మాట్లాడాలో ఎవరూ చెప్పలేదు. చిన్నగా ఉండాలి, ఏలియన్స్‌కి పలకరింపులా ఉండాలి. అంతే రూల్.",
  "Em maatlaadaalo evaroo cheppaledhu. Chinnagaa undaali, aliens ki palakarimpulaa undaali. Anthe rule.", 6, [
    S("a chrome studio microphone on a small stand, a tape reel behind it", "the microphone waits", "chrome grille, slow brown tape, red light", "tight close-up, 85 mm lens",
      people="no people visible", frm="still", clip=("the microphone stands still under a warm lamp.", "the tape reel behind it turns slowly.", "the small red light glows steadily.",
                                                     "very slow push in", "reel turns at a steady slow speed", "soft tape hiss"))])
B("mic", "అప్పుడు ఒక తెలుగు మనిషి, మైక్ ముందుకి వచ్చారు. మాట్లాడింది కొన్ని సెకన్లే.",
  "Appudu oka Telugu manishi, mic mundhuki vachaaru. Maatlaadindhi konni second le.", 6, [
    S("a person leaning towards a chrome studio microphone, seen from behind", "a few seconds in Telugu", "warm rim light on the shoulder, tape reels, notes on the table", "medium shot from behind, 50 mm lens")])
B("namaste", "నమస్తే... తెలుగు మాట్లాడే జనం నుంచి, మా శుభాకాంక్షలు!",
  "Namaste... Telugu maatlaade janam nunchi, maa shubhaakaankshalu!", 6, [
    P("Voyager Sounds of Earth record - Udvar-Hazy Center.JPG"), S(DISC + " turning slowly in warm light", "the Telugu greeting", "light running along fine grooves", "tight close-up, 85 mm lens",
                                                                  people="no people visible", cue="శుభాకాంక్షలు", label="NAMASTE", hero=True, frm="still", clip=(
        "the gold disc lies still in warm light.", "it begins to turn slowly, light slides along the grooves.", "a bright glint passes over the engraved lines.",
        "locked close-up", "smooth steady rotation, the disc stays flat", "soft crackle of an old record"))], reveal=True)
B("heard", "ఆ మాటని, ఎప్పటికైనా ఎవరైనా వింటారా?",
  "Aa maatani, eppatikainaa evarainaa vintaaraa?", 6, [
    S("a huge dark unknown spaceship far away with one small light, a tiny white probe in front of it", "maybe somebody is there", "tiny probe, faint outline, stars", "very wide shot, 24 mm lens", **SPACE)])
B("noname", "ఆ గొంతు ఎవరిదో, నాసా పేజీలో పేరు లేదు. కానీ ఆ మాట, మనందరి తరఫున వెళ్ళింది.",
  "Aa gonthu evaridho, NASA page lo peru ledhu. Kaani aa maata, manandhari tharafuna vellindhi.", 6, [
    S("a quiet village yard with a rope cot under a sky full of stars", "a word sent for all of us", "neem leaves, tiled roof, one small lamp", "wide low angle, 24 mm lens", **HOME)])
B("sounds", "అలల శబ్దం, ఉరుము, పక్షుల పాటలు, తిమింగలం గొంతు. ఇంకా నూట పదిహేను ఫోటోలు.",
  "Alala shabdham, urumu, pakshula paatalu, thimingalam gonthu. Inkaa noota padhihenu photolu.", 6, [
    F("ocean waves", 1, "Pale Blue Dot from Voyager 1 - PIA23645.png"), F("lightning storm", 1, "The Sounds of Earth - GPN-2000-001976.jpg", cue="ఉరుము")])
B("taj", "ఆ ఫోటోల్లో మన తాజ్ మహల్ ఉంది. పాటల్లో, గోవాకి చెందిన కేసర్‌బాయ్ కేర్కర్ గొంతు ఉంది.",
  "Aa photollo mana Taj Mahal undhi. Paatallo, Goa ki chendhina Kesarbai Kerkar gonthu undhi.", 6, [
    F("taj mahal", 1, "Taj Mahal, Agra, India edit3.jpg"), S("an old Indian tanpura and a brass table microphone in a warm recording room", "a raga is sent to the stars",
                                                         "polished gourd, steel strings, a silk cloth", people="no people visible", cue="గొంతు")])
B("langs", "హిందీ, కన్నడ, మరాఠీ, బెంగాలీ, ఒడియా... మన పక్కింటి భాషలూ అక్కడే ఉన్నాయి.",
  "Hindi, Kannada, Marathi, Bengali, Odia... mana pakkinti bhaashaloo akkade unnaayi.", 6, [
    P("Voyager-golden-record-etching-7-28-77 30217512534 o.jpg#20")])
B("eat", "చైనాలోని ఒక భాషలో అయితే, భోజనం చేశారా, టైమ్ ఉంటే మా ఇంటికి రండి అన్నారు!",
  "China loni oka bhaashalo ayithe, bhojanam chesaaraa, time unte maa intiki randi annaaru!", 6,
  scene=doc("Greetings to the Universe in 55 Different Languages", "NASA: " + GREET, "HAVE YOU EATEN YET?",
            ["Friends from space, how are you all? Have you eaten yet? Come visit us if you have time."], "Have you eaten yet?"))
B("uran", "కవర్ మీద కొంచెం యురేనియం పూశారు. అది ఒక గడియారం. ఎన్నేళ్లయిందో ఏలియన్స్ లెక్కేసుకోవచ్చు.",
  "Cover meedha konchem uranium poosaaru. Adhi oka gadiyaaram. Ennellayindho aliens lekkesukovachu.", 6, [
    P("The Sounds of Earth Record Cover - GPN-2000-001978.jpg")])
B("watts", "వాయేజర్ పవర్ ఏటా నాలుగు వాట్లు తగ్గిపోతోంది. పది పరికరాల్లో, ఇప్పుడు పనిచేసేవి రెండే.",
  "Voyager power etaa naalugu wattlu thaggipothondhi. Padhi parikaraallo, ippudu panichesevi rende.", 6, [
    P("Voyager Program - RTG upclose.png"), P("Deployed magnetometer boom of one of NASA's Voyager PIA21738.jpg#25", cue="రెండే")], callout="-4 W", callout_sub="ప్రతి ఏడాది")
B("end1", "ఏదో ఒక రోజు, అది శాశ్వతంగా మౌనమైపోతుంది. కానీ ఆగిపోదు.",
  "Edho oka roju, adhi shaashwathamgaa mounamaipothundhi. Kaani aagipodhu.", 6, [
    S(CRAFT + ", all its lights off, still gliding", "silent but still moving", "cold white dish, no lights, thin starlight", **SPACE)])
B("40k", "ఇంకో నలభై వేల ఏళ్లకి, ఒక చిన్న నక్షత్రం పక్క నుంచి వెళ్తుంది.",
  "Inko nalabhai vela ellaki, oka chinna nakshathram pakka nunchi velthundhi.", 6, [
    P("PIA17461 Heading toward Gliese 445.jpg")], callout="40,000", callout_sub="ఏళ్లు")
B("billion", "ఆ రికార్డు, వంద కోట్ల ఏళ్లు నిలవొచ్చని అందులోని మెసేజ్‌లోనే రాశారు. అప్పటికి మన ఊళ్లు ఉంటాయో లేదో!",
  "Aa record, vandha kotla ellu nilavochani andhuloni message lone raasaaru. Appatiki mana oollu untaayo ledho!", 6, [
    P("The Earth seen from Apollo 17.jpg"), S("the Earth seen from far away with changed brown coastlines and quiet dark continents", "a billion years later", "thin clouds, no city lights", cue="అప్పటికి", **SPACE)])
B("gold", "కానీ ఆ చీకట్లో, ఒక బంగారు ప్లేట్ మీద, నమస్తే అనే మాట మాత్రం ఉంటుంది.",
  "Kaani aa cheekatlo, oka bangaaru plate meedha, namaste ane maata maathram untundhi.", 6, [
    S(CRAFT + ", close on the round gold disc on its side, a dim red star far behind", "the word outlives everything", "gold disc glow, engraved lines, one red star", "slow close shot, 50 mm lens",
      hero=True, frm="still", clip=("the gold disc shines faintly on the dark craft.", "a warm red starlight slides slowly over the disc.", "the glow softens and the craft falls into shadow.",
                                    "very slow pull back", "vacuum, rigid craft, only light moves", "deep quiet hum"), **SPACE)], reveal=True)
B("listen", "తెలియనిది ఒక్కటే. అవతల, వినడానికి ఎవరైనా ఉన్నారా?",
  "Theliyanidhi okkate. Avathala, vinadaaniki evarainaa unnaaraa?", 6, [
    F("stars night sky", 2, "PIA17461 Heading toward Gliese 445.jpg")])
B("sub", "ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 6, [P("The Sounds of Earth - GPN-2000-001976.jpg#30")])

# ================================================================ extra beats (placed after the main ones were written)
I = b.insert
b.look(search="File:Voyager Program - RTG upclose.png", **SPACE)
I("crore", "iron", "దాని పవర్ ఎంతో తెలుసా? లాంచ్ రోజు కూడా, మీ ఇంట్లో ఇస్త్రీ పెట్టె కంటే తక్కువ కరెంట్.",
  "Dhaani power entho thelusaa? Launch roju koodaa, mee intlo isthree pette kante thakkuva current.", [
    S("a plain steel electric clothes iron standing on a folded cotton shirt on a wooden table", "less power than an iron", "coiled cloth cord, steam-free, simple Indian room",
      "close-up, 85 mm lens", **{**HOME, "setting": "a simple Telugu home room with a wooden table"}), P("Voyager Program - RTG upclose.png", cue="కరెంట్")], callout="470 W")
I("iron", "talks", "అంత చిన్న పవర్‌తో, అంత దూరం నుంచి ఇంకా మాట్లాడుతోంది. మామూలు విషయం కాదు.",
  "Antha chinna power tho, antha dhooram nunchi inkaa maatlaaduthondhi. Maamoolu vishayam kaadhu.", [P("Voyager Antenna Dish Construction PIA21480.jpg#8")])
I("mix", "serious", "కంట్రోల్ రూమ్‌లో అందరికీ అప్పుడే అర్థమైంది. ఇది సీరియస్.",
  "Control room lo andharikee appude arthamaindhi. Idhi serious.", [
    S("a 1970s launch control room with rows of men and women leaning forward at bulky consoles", "everyone hears it stop too soon", "headsets, paper charts, ashtrays, green screens", **{**ROOM, "setting": "a 1977 rocket launch control room, bulky beige consoles, small round screens"})])
I("breath", "v2fail", "ఇదే తప్పు వాయేజర్ టూ రాకెట్‌లో జరిగి ఉంటే, ఆ మిషన్ అక్కడితో ముగిసిపోయేది.",
  "Idhe thappu Voyager two rocket lo jarigi unte, aa mission akkaditho mugisipoyedhi.", [F("voyager", 1, "Voyager 2 Encapsulation PIA21728.jpg")])
b.look(search="File:The Earth seen from Apollo 17.jpg")
I("gift", "emoon", "రెండు వారాలకే, వెనక్కి తిరిగి భూమినీ చంద్రుడినీ ఒకే ఫోటోలో తీసింది. మనిషికి అలాంటి ఫోటో అదే మొదటిది.",
  "Rendu vaaraalake, venakki thirigi bhoominee chandrudinee oke photolo theesindhi. Manishiki alaanti photo adhe modhatidhi.", [
    P("First Picture of the Earth and Moon in a Single Frame - GPN-2002-000202.jpg")])
b.beats[b.keys["emoon"]]["chapter"] = 3
b.look(search="File:Titan Haze.jpg")
I("price", "pluto", "కావాలంటే ప్లూటో వైపు కూడా పంపొచ్చు. రెండింటిలో ఒక్కటే... ఏది వదులుకోవాలి?",
  "Kaavaalante Pluto vaipu koodaa pampochu. Rendintilo okkate... edhi vadhulukovaali?", [
    S("two faint curved paths of light splitting in black space, one towards a hazy orange moon and one towards a tiny pale distant world", "one road must be given up", "orange moon left, tiny pale world far right")])
I("chose", "cold", "అక్కడ చలి దాదాపు మైనస్ నూట ఎనభై డిగ్రీలు. ఆ పొగమంచు కింద ఏముందో, అప్పటికి మిస్టరీనే.",
  "Akkada chali dhaadhaapu minus noota enabhai degreelu. Aa pogamanchu kindha emundho, appatiki mystery ne.", [P("Titan Haze.jpg#20")], callout="-180°C")
b.look(search="File:PIA22566-VoyagerProgram&Heliosphere-Chart-20181003.jpg")
I("2012", "oort", "అయినా మన సౌర కుటుంబం అక్కడితో అయిపోలేదు. పూర్తిగా దాటాలంటే, ఇంకా ముప్పై వేల ఏళ్లు పట్టొచ్చు!",
  "Ayinaa mana soura kutumbam akkaditho ayipoledhu. Poorthigaa dhaataalante, inkaa muppai vela ellu pattochu!", [
    S("a vast faint shell of countless icy comets around a tiny distant sun", "the real edge is still far away", "tiny ice grains, faint blue shell, one small sun", "very wide shot, 24 mm lens")], callout="30,000", callout_sub="ఏళ్లు")
b.look(search="File:Voyager 1 digital recorder.jpg", **ROOM)
I("dead", "only", "ఇంకో సమస్య. దానికి ఆర్డర్ పంపగల యాంటెన్నా ప్రపంచంలో ఒక్కటే. దాన్నీ రిపేర్ కోసం ఆపేయబోతున్నారు.",
  "Inko samasya. Dhaaniki order pampagala antenna prapanchamlo okkate. Dhaannee repair kosam aapeyabothunnaaru.", [
    P("NASA's Deep Space Antenna Upgrade to Affect Voyager.jpg")], callout="1", callout_sub="యాంటెన్నా")
I("alive", "oct", "అక్కడితో కష్టాలు అయిపోలేదు. ట్వంటీ ట్వంటీ సిక్స్ అక్టోబర్‌లో రెండు రోజులు పూర్తిగా మాయమై, తనంతట తానే తిరిగొచ్చింది.",
  "Akkaditho kashtaalu ayipoledhu. Twenty twenty six October lo rendu rojulu poorthigaa maayamai, thananthata thaane thirigochindhi.", [P("Goldstone DSN antenna.jpg#10")])
I("doc81", "diary", "తాత రాసిపెట్టిన డైరీ, మనవడి ప్రాణం కాపాడినట్టు.",
  "Thaatha raasipettina diary, manavadi praanam kaapaadinattu.", [
    S("an old cloth-bound diary and a pair of round spectacles on a wooden trunk", "an old diary saves a life", "worn pages, brass lock, dust", "close-up, 85 mm lens", **{**HOME, "setting": "the inside of an old Telugu house, wooden trunk by a window"})])
b.look(search="File:The Sounds of Earth - GPN-2000-001976.jpg", **STUDIO)
I("taj", "brain", "ఇంకో వింత కూడా ఉంది. యాన్ డ్రూయన్ అనే యువతి మెదడు తరంగాలు!",
  "Inko vintha koodaa undhi. Ann Druyan ane yuvathi medhadu tharangaalu!", [
    S("a 1970s brain-wave machine drawing thin wavy ink lines on moving paper", "her thoughts become lines", "ink pens, paper roll, small knobs, thin wires", "close-up, 85 mm lens", people="no people visible",
      setting="a quiet 1977 hospital test room")])
I("brain", "love", "కార్ల్ సేగన్‌తో ప్రేమలో పడిన కొన్ని రోజులకే, ఆమె మెదడుని రికార్డ్ చేశారు.",
  "Carl Sagan tho premalo padina konni rojulake, aame medhaduni record chesaaru.", [
    S("a turning tape reel beside coiled thin wires and a folded blanket on an empty hospital couch", "a mind is being recorded", "slow reel, small sensor pads, soft lamp", people="no people visible", setting="a quiet 1977 hospital test room")])
I("love", "lovestar", "అంటే ఒక ప్రేమ కథ కూడా, నక్షత్రాల మధ్య తిరుగుతోంది.",
  "Ante oka prema katha koodaa, nakshathraala madhya thiruguthondhi.", [F("milky way stars", 6, "PIA17461 Heading toward Gliese 445.jpg")])
I("langs", "kan1", "శ్రీనివాస ఉపాధ్యాయ, నాసా రికార్డులో కన్నడ గొంతు. ఉడుపి దగ్గర చిన్న ఊరి నుంచి, కార్నెల్‌కి చదువుకోవడానికి వెళ్ళారు.",
  "Shrinivasa Upadhyaya, NASA record lo Kannada gonthu. Udupi dhaggara chinna oori nunchi, Cornell ki chadhuvukovadaaniki vellaaru.", None,
  geomap([([74.7421, 13.3409], "Udupi", 0.8), ([-76.4735, 42.4534], "Cornell", 3.6)], [([74.7421, 13.3409], [-76.4735, 42.4534], 2.4)]))
I("kan1", "kan2", "మైక్ ముందు ఒక్క మాట మాట్లాడి వచ్చేశారు. చాలా ఏళ్లు, అది పెద్ద విషయమని ఆయనకే అనిపించలేదు.",
  "Mic mundhu okka maata maatlaadi vachesaaru. Chaalaa ellu, adhi peddha vishayamani aayanake anipinchaledhu.", [
    S("an empty chair in front of a chrome microphone in a small wooden recording room", "he spoke and went home", "tape reel at rest, one lamp, an old coat on the chair", people="no people visible")])
I("kan2", "kan3", "తర్వాత ఒక రోజు, ఆయన కొడుకు మ్యూజియంలో ఆ రికార్డు విన్నాడు. వెంటనే గుర్తుపట్టాడు... అది నాన్న గొంతు!",
  "Tharvaatha oka roju, aayana koduku museum lo aa record vinnaadu. Ventane gurthupattaadu... adhi naanna gonthu!", [
    S("a young man seen from behind standing still before a glowing gold disc in a dark museum hall", "he knows this voice", "glass case, soft gold light, headphones on a hook",
      people="one young Indian man seen only from behind", setting="a quiet dark science museum hall", light="gold light from the glass case"),
    P("Voyager Sounds of Earth record - Udvar-Hazy Center.JPG#10", cue="నాన్న")], reveal=True)
I("kan3", "kanq", "మరి మన తెలుగు గొంతుని, ఎవరైనా ఇలా గుర్తుపట్టారా?",
  "Mari mana Telugu gonthuni, evarainaa ilaa gurthupattaaraa?", [P("The Sounds of Earth - GPN-2000-001976.jpg#15")])
I("eat", "child", "ఇంకో పలకరింపు ఒక చిన్న పిల్లాడిది. భూమి పిల్లల నుంచి హలో!",
  "Inko palakarimpu oka chinna pillaadidhi. Bhoomi pillala nunchi hello!", [
    S("a small paper rocket and crayons on a wooden school desk by a window", "hello from the children", "crayon marks, paper folds, morning sun", people="no people visible", setting="a simple school classroom", light="soft window light")])
I("uran", "etch", "రికార్డు మీద చేత్తో ఒక లైన్ కూడా చెక్కారు. అన్ని లోకాల్లో, అన్ని కాలాల్లో పాటలు కట్టేవాళ్లకి అని!",
  "Record meedha chetho oka line koodaa chekkaaru. Anni lokaallo, anni kaalaallo paatalu kattevaallaki ani!", [P("Voyager-golden-record-etching-7-28-77 30548567140 o.jpg#12")])
I("etch", "reject", "ఆ ఒక్క లైన్ వల్ల, కథ అడ్డం తిరిగింది. నాసా ఈ రికార్డునే రిజెక్ట్ చేసింది! దాని బదులు ఖాళీ ప్లేట్లు రెడీ చేశారు.",
  "Aa okka line valla, katha addam thirigindhi. NASA ee recordne reject chesindhi! Dhaani badhulu khaalee plates ready chesaaru.", [
    S("a blank shining metal disc lying on a white cloth beside a closed grey metal case", "blank discs take its place", "screws, felt cloth, soft reflections", "close-up, 85 mm lens", **{**ROOM, "people": "no people visible"})], reveal=True)
I("reject", "waiver", "కార్ల్ సేగన్ వెళ్లి నాసా హెడ్‌ని ఒప్పించారు. లేకపోతే, ఆ తెలుగు గొంతు ఎగిరేదే కాదు!",
  "Carl Sagan velli NASA head ni oppinchaaru. Lekapothe, aa Telugu gonthu egiredhe kaadhu!", [P("Voyager golden record gold plating.jpg")])

I("2days", "slowfix", "ఒక ప్రశ్న, ఒక జవాబు... రెండు రోజులు. అందుకే చిన్న రిపేర్‌కి కూడా వారాలు పడుతుంది.",
  "Oka prashna, oka javaabu... rendu rojulu. Andhuke chinna repair ki koodaa vaaraalu paduthundhi.", [P("Deep Space Station 43 (DSS-43) Antenna.png")])
I("12yr", "paths", "పది వేలకి పైగా దారులు లెక్కేశారు. అందులో రెండే రెండు ఎంచుకున్నారు.",
  "Padhi velaki paigaa dhaarulu lekkesaaru. Andhulo rende rendu enchukunnaaru.", [
    S("a 1970s drafting table covered with hundreds of thin curved pencil lines between small circles", "ten thousand possible roads", "compass, slide rule, pencil shavings, no writing", "top-down, 35 mm lens", people="no people visible",
      setting="a 1970s engineering office", light="one desk lamp")], callout="10,000+", callout_sub="దారులు")
I("nocel", "hope", "కానీ ఒక ఆశ ఉంది. సిగ్నల్ వస్తోందంటే, దాని యాంటెన్నా ఇంకా మన వైపే చూస్తోంది.",
  "Kaani oka aasha undhi. Signal vasthondhante, dhaani antenna inkaa mana vaipe choosthondhi.", [
    S(CRAFT + " with its big dish facing one bright distant star", "it still looks towards us", "dish rim light, one warm far sun", **SPACE)])
I("sounds", "kiss", "రైలు చప్పుడు, ఒక ముద్దు శబ్దం కూడా పెట్టారు. మనిషంటే ఇవన్నీ కదా!",
  "Railu chappudu, oka muddhu shabdham koodaa pettaaru. Manishante ivannee kadhaa!", [F("india train", 2, "The Sounds of Earth - GPN-2000-001976.jpg")])
I("end1", "perday", "రోజుకి దాదాపు పదిహేను లక్షల కిలోమీటర్లు. ఎవరూ చూడకపోయినా, అలా వెళ్తూనే ఉంటుంది.",
  "Rojuki dhaadhaapu padhihenu lakshala kilometerlu. Evaroo choodakapoyinaa, alaa velthoone untundhi.", [F("milky way stars", 2, "PIA17461 Heading toward Gliese 445.jpg")])

claims = [
    C("NASA's own list of the Golden Record greetings has a Telugu one: 'Greetings. Best wishes from Telugu-speaking people.' The page names no speaker for it.",
      "voice aliens proof tel namaste noname", "fact", [GREET, USC], "Greetings. Best wishes from Telugu-speaking people."),
    C("Voyager 1 is the farthest human-made object; it reached one light-day (about 25.9 billion km, i.e. about 2,590 crore km) on 18 November 2026.",
      "voice 24h news crore bus", "fact", [LD, SPACELD], "NASA’s Voyager 1 probe, humanity’s farthest-flying spacecraft, has reached one light-day from Earth"),
    C("It stopped sending data on 14 November 2026, four days before the record, while the carrier signal went on.", "mute 4days 2026 empty nocel hope", "fact",
      [LD, B1118, CNN], "Even though the team has not received science and engineering data from Voyager 1 since Nov. 14, the spacecraft is sending what is called a carrier signal"),
    C("Light takes about 1.3 seconds to the Moon, about four hours from Earth to Neptune and another 20 hours to Voyager 1.", "moon nept 24h", "fact", [LD, SPACELD],
      "A ray of sunlight passing Earth takes about 1.3 seconds to reach the Moon, about four hours to reach Neptune, and another 20 hours to reach Voyager 1."),
    C("Driving 25.9 billion km at 100 km/h takes about 29,500 years (our arithmetic).", "bus", "fact", [LD, SPACELD], "equaling about 16.1 billion miles (25.9 billion kilometers)"),
    C("A command takes a full day to arrive and another full day for the answer.", "2days slowfix", "fact", [B1222, CNN],
      "the team must wait a full day for a command to arrive and another full day for the spacecraft’s response to reach Earth"),
    C("Voyager 1 travels at about 61,155 km/h (17 km/s), so Hyderabad-Warangal (about 145 km by road) would take under ten seconds; about 1.47 million km a day.", "speed wgl perday", "fact", [LD, PLAN],
      "Traveling about 38,000 mph (61,155 kph)"),
    C("The Voyagers were built to last five years.", "5yr", "fact", [FACT, CNN], "the spacecraft were built to last five years"),
    C("A line-up of the outer planets that happens about every 175 years allowed gravity-assist jumps; the flight to Neptune fell from 30 years to 12.",
      "175 once sling 12yr paths", "fact", [FACT, HIST, SKY2], "the flight time to Neptune was reduced from 30 years to 12"),
    C("Voyager 1 lifted off on 5 September 1977, 16 days after Voyager 2.", "twins fail", "fact", [HIST, SPACE35],
      "Voyager 1 lifted off on Sept. 5, 1977, 16 days after its twin left on a similar voyage."),
    C("The launch nearly failed: the Titan's last engine stopped too early, which made the Centaur burn over 500 kg extra; about three and a half seconds of burn time were left.",
      "luck fail mix serious slow burn 35s breath v2fail gift", "fact", [CENTAUR, SPACE35], "Centaur had saved the day with only 3.4 seconds of burn time remaining."),
    C("Voyager 1 passed Jupiter on 5 March 1979 and returned thousands of pictures, better than any taken from Earth.", "jup spot 19k", "fact", [HIST, FACT, PLAN2],
      "The spacecraft returned 19,000 images of the giant planet"),
    C("It showed the first active volcanoes seen on another body, on Jupiter's moon Io.", "io plume volc", "fact", [FACT, V1, LIVE],
      "It was the first time active volcanoes had been seen on another body in the solar system."),
    C("Saturn's broad rings turned out to be hundreds, even thousands, of thin ringlets.", "rings", "fact", [SAT, FACT, HARF], "were seen to be composed of thousands of smaller ringlets"),
    C("Planners chose a close pass of Titan, the moon with a dense atmosphere; that path bent north and ruled out any further planet. An orange haze hid the surface.",
      "titanq price pluto chose dark", "fact", [HIST, SAT, FAQ, SKY2], "precluded Voyager 1 from making any additional planetary encounters"),
    C("Carl Sagan had the idea in 1981 of turning a Voyager camera back to Earth; the pictures were taken on 14 February 1990 from about 6 billion km.",
      "sagan0 wish small 1990 600", "fact", [PBD, HIST, "https://www.planetary.org/worlds/pale-blue-dot"], "He had the original idea in 1981 to use the cameras on one of the two Voyager spacecraft to image Earth."),
    C("60 pictures were taken; the cameras were switched off for ever 34 minutes after the Earth images; Earth is about one pixel.", "60 pixel us blind", "fact",
      [PBD, HIST, NATDOT], "just 34 minutes before Voyager 1 powered off its cameras forever"),
    C("The Earth picture on JPL's wall had to be replaced often because so many people touched it.", "wall", "fact", [PBD, NATDOT],
      "the image of Earth on the wall had to be replaced often because so many people touched it"),
    C("On 25 August 2012 Voyager 1 left the Sun's bubble (heliosphere), the first spacecraft in interstellar space.", "bubble 2012 alone", "fact", [HIST, LD, CNN],
      "On Aug. 25, 2012, Voyager 1 passed beyond the heliopause"),
    C("On 14 November 2023 it also stopped sending readable data; one failed memory chip was the cause, engineers split the code into other places and it answered after five months.",
      "nov14 2023 chip code 5mon", "fact", [FDS23, SKY], "Voyager 1 stopped sending readable science and engineering data back to Earth on Nov. 14, 2023"),
    C("All its computers together hold about 68 KB.", "68kb", "fact", [FAQ, SKY], "that's a total of about 68KB"),
    C("Roll thrusters believed dead since 2004 were revived in March 2025, before the only dish able to send commands went offline; a wrong move could have caused a small explosion.", "thr dead only doubt risk alive", "fact",
      [THR, SMITH],
      "it could trigger a small explosion"),
    C("The 2026 fault was misconfigured settings (state vectors); records from a 1981 case, 45 years ago, led to the fix.", "old files doc81", "fact", [B1210, B1222, CNN],
      "were ultimately assisted by records from 1981 documenting how misconfigured state vectors had caused a communications interruption"),
    C("Engineering data came back on 8 December 2026 (24 days), science data on 19 December; why the settings changed is still being investigated.", "dec why", "fact",
      [B1222, B1210, CNN], "The mission team commanded the spacecraft to begin transmitting data from its science instruments on Dec. 17"),
    C("The Golden Record is a 12-inch gold-plated copper disc with sounds of surf, thunder, birds and whales, 115 images, music and greetings in 55 languages.",
      "tel lp who sounds kiss 55 langs child", "fact", [CONT, MAKE, GREET, PLAN], "The record is constructed of gold-plated copper and is 12 inches (30 cm) in diameter."),
    C("The Taj Mahal is among its images and Kesarbai Kerkar's 'Jaat Kahan Ho' among its music.", "taj", "fact", [IMG, SOUND, FPJ], "Taj Mahal, David Carroll"),
    C("Bishun Khare, a senior physicist at Cornell's Laboratory for Planetary Studies, phoned friends in the Cornell Indian community; the Indian speakers came from there.",
      "khare calls", "fact", [GREET, WEEK],
      "was responsible almost singlehandedly for the participation of the Indian speakers"),
    C("Speakers were only told that it must be a greeting to possible extraterrestrials and brief; everything had to be done within weeks.", "calls rule mic", "fact", [GREET, BBC],
      "They were given no instructions on what to say other than that it was to be a greeting to possible extraterrestrials and that it must be brief."),
    C("The Amoy (Min) greeting asks: 'Have you eaten yet? Come visit us if you have time.'", "eat", "fact", [GREET, USC], "Have you eaten yet? Come visit us if you have time."),
    C("A spot of uranium-238 on the cover works as a clock.", "uran", "fact", [COVER, MAKE, PLAN2], "The steady decay of the uranium source into its daughter isotopes makes it a kind of radioactive clock."),
    C("Power falls by about 4 watts a year; of ten instruments only two still work on Voyager 1.", "watts", "fact", [LD, LECP, SMITH2],
      "both Voyager probes lose about 4 watts of power each year"),
    C("In about 40,000 years Voyager 1 passes a small star at about 1.7 light-years.", "40k", "fact", [FAQ, CONT, SP1], "Voyager 1 will come within 1.7 light years of an obscure star"),
    C("President Carter's message on the record says it is likely to survive a billion years.", "billion gold", "fact", [USC, "https://www.presidency.ucsb.edu/documents/voyager-spacecraft-statement-the-president"],
      "It is likely to survive a billion years into our future"),
]
claims += [
    C("Two weeks after launch Voyager 1 took the first single-frame picture of the Earth and Moon together.", "emoon", "fact", [HIST, GUIN],
      "took the first single-frame image of the Earth-Moon system"),
    C("Titan's surface is about 94 kelvins, close to minus 180 C.", "cold", "fact", [FACT, SAT, ESA], "Titan's surface temperature and pressure are 94 kelvins (-292 Fahrenheit) and 1.5 atmospheres."),
    C("By the scientific definition Voyager 1 has not left the solar system: about 300 years to the inner edge of the Oort Cloud and possibly 30,000 years to pass it.", "oort", "fact", [FAQ, IFL],
      "it will take about 300 years for Voyager 1 to reach the inner edge of the Oort Cloud and possibly about 30,000 years to fly beyond it"),
    C("In October 2026 all contact was lost for about 48 hours and came back by itself.", "oct", "fact", [B1118, OCT2], "the mission lost all contact with the spacecraft for about 48 hours"),
    C("Three nuclear generators gave about 158 watts each at launch, about 470 watts together.", "iron", "fact", [V1, "https://www.pbs.org/the-farthest/about"], "producing about 158 We each, at launch"),
    C("Ann Druyan's brain waves were recorded for the disc a few days after she and Carl Sagan declared their love; they married in 1981.", "brain love lovestar", "fact", [NATLOVE, NPR],
      "An hour of meditation by a young woman newly fallen in true love."),
    C("Shrinivasa Upadhyaya, born in a village in Udupi district and then a PhD student at Cornell, spoke the Kannada greeting; in the 1990s his son recognised his voice in a museum.", "kan1 kan2 kan3 kanq", "fact",
      [GREET, WEEK], "Greetings. On behalf of Kannada-speaking people, 'good wishes.'"),
    C("A line is hand-etched on the record: 'To the makers of music - all worlds, all times'. NASA rejected the records over it and prepared blank discs, until Carl Sagan appealed to the NASA administrator.", "etch reject waiver", "fact", [MAKE, NYER], "The records also had the inscription"),
    C("The English greeting is from a small child: 'Hello from the children of planet Earth.'", "child", "fact", [GREET, PLAN], "Hello from the children of planet Earth."),
]
K = b.keys
b.write("voyager1", {
    "topic": "Voyager 1: the farthest machine carries a Telugu greeting (Golden Record, 2026 silence)",
    "category": "space",
    "angle": "The farthest thing humans ever made carries a greeting in Telugu; it fell silent four days before its one-light-day record and a 1981 note saved it",
    "title": "ఏలియన్స్ కోసం తెలుగులో మెసేజ్ పంపిన నాసా! | Voyager 1 Golden Record Telugu",
    "title_b": "భూమికి అత్యంత దూరంలో ఒక తెలుగు గొంతు! | Voyager 1 Story in Telugu",
    "search_te": "వాయేజర్ 1 కథ, గోల్డెన్ రికార్డ్ తెలుగు",
    "thumbnail_text": "ఏలియన్స్‌కి|తెలుగు మెసేజ్!",
    "thumbnail_visual": "a tall alien with huge glossy black eyes holding a shining gold record disc up to its face, gold light on its cracked skin, deep starry space behind, "
                        "a small white dish-shaped space probe far away",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "భూమి నుంచి|ఒక రోజు దూరం!", "visual": "a tiny white space probe with a big dish alone in a vast black starry sky, the Sun only a small bright dot behind it"},
        {"text": "45 ఏళ్ల నోట్|బతికించింది!", "visual": "an old yellowed folder glowing under a lamp on a control-room desk, a dark wall screen with one flat line behind it"}],
    "thumbnail_design": {
        "subject": "an ancient alien being, tall elongated bald skull with cracked bony plates, huge slanted glossy black eyes with a golden reflection inside, tiny nose, thin closed mouth, long "
                   "sinewy neck, weathered grey-beige skin, holding a shining gold record disc with fine engraved lines in front of its chest with long thin fingers, facing the camera straight "
                   "on, head and chest portrait, whole head and whole disc inside the frame with empty space above and on both sides, warm gold light from the disc and cold teal light from the "
                   "left, plain dark background",
        "subject_style": "creature",
        "scene": "realistic photograph of deep space, a small white space probe with one big round dish antenna and a long thin boom flying away at the centre, the faint band of the Milky Way low "
                 "behind it, one small bright distant sun, empty dark sky at the upper right, sharp stars, deep focus",
        "big": [["VOYAGER", "white"], [" 1", "yellow"]], "label": "ALIENS కి తెలుగు MESSAGE?", "tag": "NASA  |  GOLDEN RECORD",
        "chips": [["55", "LANGUAGES"], ["1", "LIGHT-DAY AWAY"]], "glow": [230, 190, 90],
        "photos": [{"search": "File:The Sounds of Earth Record Cover - GPN-2000-001978.jpg", "title_has": "Sounds of Earth Record Cover", "caption": "REAL: GOLDEN RECORD"},
                   {"search": "File:Mounting-the-golden-record 30269499363 o.jpg", "title_has": "Mounting-the-golden-record", "caption": "REAL: 1977"}]},
    "description": [
        "భూమికి అన్నిటికంటే దూరంలో ఉన్న మెషిన్ వాయేజర్ వన్. దాని మీద బిగించిన గోల్డెన్ రికార్డులో ఒక తెలుగు గొంతు ఉంది. ఆ పలకరింపు అక్కడికి ఎలా చేరింది, లాంచ్ రోజు మూడున్నర "
        "సెకన్ల ఇంధనంతో వాయేజర్ ఎలా బయటపడింది, ఐయో అగ్నిపర్వతం, పేల్ బ్లూ డాట్ ఫోటో వెనక కథ ఈ వీడియోలో చూడండి.",
        "ట్వంటీ ట్వంటీ సిక్స్ నవంబర్‌లో ఒక లైట్ డే రికార్డుకి నాలుగు రోజుల ముందు వాయేజర్ వన్ మూగబోయింది. నైంటీన్ ఎయిటీ వన్ రికార్డులు దాన్ని ఎలా కాపాడాయి, ఇంకో నలభై వేల ఏళ్లకి అది "
        "ఎక్కడ ఉంటుంది: అన్నీ నాసా ఆధారాలతో.",
        "The story of Voyager 1 in Telugu: the farthest human-made object, one light-day from Earth since 18 November 2026, carries the Golden Record with a greeting in Telugu for aliens. The near-failed "
        "1977 launch, Io's volcanoes, Titan, the Pale Blue Dot, the 2023 chip failure, the dead thrusters revived in 2025 and the November 2026 silence solved with 1981 records. Main sources: NASA and JPL "
        "(news, Voyager blog, Golden Record pages); NASA History; Space.com; University of Southern California (Scalar)."],
    "tags": ["Voyager 1", "Voyager 1 Telugu", "Golden Record Telugu", "Voyager Golden Record", "NASA Telugu", "one light day", "Pale Blue Dot", "Pale Blue Dot Telugu", "Carl Sagan",
             "aliens Telugu", "Io volcano", "interstellar space", "Space Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["తెలుగు గొంతు", "ఒక రోజు దూరం", "మూడున్నర సెకన్లు", "నిప్పులు కక్కే చంద్రుడు", "ఆఖరి ఫోటో", "మూగబోయిన వాయేజర్", "బంగారు రికార్డు"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Voyager 1 reaches one light-day - NASA JPL", LD), ("Voyager 1 returns science data again - NASA (22 Dec 2026)", B1222), ("Voyager 1 sending data again - NASA (10 Dec 2026)", B1210),
        ("Greetings in 55 languages - NASA", GREET), ("Golden Record contents - NASA", CONT), ("Golden Record cover - NASA", COVER), ("Voyager 1 begins its journey - NASA History", HIST),
        ("Voyager fact sheet - NASA", FACT), ("Voyager 1's Pale Blue Dot - NASA", PBD), ("Voyager 1 resumes updates, 2024 - NASA JPL", FDS23), ("Thrusters revived, 2025 - NASA JPL", THR),
        ("The launch that almost failed - Space.com", SPACE35), ("Golden Record greetings - USC", USC)]],
    "comment": "ఆ బంగారు రికార్డులో మీ గొంతు ఉంటే, ఏలియన్స్‌కి ఏం చెప్పేవాళ్లు? ఒక్క లైన్‌లో రాయండి.",
    "music": "warm_mystery_piano", "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["wish"], "to": K["blind"], "title": "భూమి ఆఖరి ఫోటో... ఒక్క చుక్క! | Pale Blue Dot", "comment": "ఆ చిన్న చుక్కని చూస్తే మీకు ఏం అనిపిస్తోంది?"},
        {"from": K["2026"], "to": K["why"], "title": "మూగబోయిన వాయేజర్‌ని బతికించిన పాత నోట్! | Voyager 1", "comment": "ఆ సెట్టింగ్స్ ఎలా మారిపోయి ఉంటాయి? మీ గెస్ ఏంటి?"},
        {"from": K["tel"], "to": K["heard"], "title": "ఏలియన్స్‌కి తెలుగులో నమస్తే! | Golden Record", "comment": "ఏలియన్స్‌కి మీరైతే ఏం చెప్పేవాళ్లు?"},
        {"from": K["kan1"], "to": K["kanq"], "title": "మ్యూజియంలో వినిపించిన నాన్న గొంతు! | Voyager Record", "comment": "మీ నాన్న గొంతు ఇలా వినిపిస్తే మీకు ఏం అనిపిస్తుంది?"}],
})
