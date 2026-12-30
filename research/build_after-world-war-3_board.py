"""Builds boards/queue/after-world-war-3.json (the owner's pick 2026-12-29:after-world-war-3; whatif).

    python research/build_after-world-war-3_board.py [queue_order]

ANGLE: the owner's own wish, told the way he asked: it starts AFTER the war. No prediction that it will come, no country named
as the one to blame, no leaders, nothing on weapons, no panic. One imagined Konaseema farmer and his daughter live through the
clock (first week, first months, year 2, year 10) while every consequence comes from the climate and food studies themselves:
Xia et al. 2022 (Nature Food), Harrison et al. 2022 (AGU Advances, via LSU and Rutgers), Bardeen et al. 2021 (via Rutgers),
Coupe et al. 2019 (JGR, Rutgers copy). The other side is told too: Los Alamos (Reisner et al. 2018, OSTI) found no nuclear winter, and the
US National Academies (2025, via Arms Control Today) found too many unknowns. The true twist: hunger, not fire, is the big killer
(Table 1 of Xia et al.), and the cold hurts the grain-selling north most while warm countries lose less, yet trade stops.
Every source below was opened on 2026-12-30. Not reachable from this session: science.org, wiley.com, pnas.org, britannica.com and
nationalacademies.org (403) and Commons search (rate limit); photos were found through Wikipedia pages and Commons media search
and looked at on a contact sheet. Left out: the Berkeley reply to Los Alamos (page could not be opened), death figures by country.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, doc, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="text, letters, numbers, logos, flags, watermarks, cartoon look, neon glow, light beams, fire, explosions, mushroom clouds, "
                "weapons, soldiers, uniforms, ruins, dead bodies, blood, famous faces, crowds")
S, B, C = b.ai, b.beat, b.claim


def P(name, cue=""):
    """One exact, looked-at Commons file."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, n, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": n, "pick": 1}


def clip(t0, t1, t2, cam, phys, snd):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm="still")


# ---- photos (all looked at on a contact sheet, 2026-12-30)
YED, KAR, ELU, RICE = ("Crop fields in Yeditha village.jpg", "Karthalipalem.jpg", "Paddy crop near Malkapuram, Eluru.jpg", "Mature Rice (India) by Augustus Binu.jpg")
KONA, GMORN, DOWL, POLA, FRESH = ("Aerial view of Godavari River near Ayodhyalanka, Konaseema, Andhra Pradesh.jpg", "Early morning in Godavari 02.jpg",
                                  "Dowleswaram Barrage.jpg", "Polavaram Project.jpg", "FRESH RIVER.jpg")
ANTAR, CORI, KKD, KKDF, VIZ, CARGO = ("Antarvedi Beach view 02.jpg", "Coringa national park Mangrove forest 28.jpg", "Kakinada port.jpg",
                                      "Far view of Kakinada port from Beach.jpg", "Vizag Seaport aerial view.jpg", "Cargo Ship and breakwaters.jpg")
CLOUDS = "Mumbai india monsoon clouds.jpg"
AUSAT, AUISS, AUJ4, AUNZ = ("Satellite image of bushfire smoke over Eastern Australia (December 2019).jpg", "Australian bushfires as viewed from the ISS.jpg",
                            "Smoke of the Australian Bushfires - January 4th, 2020 (49327928461).jpg",
                            "Smoke from the Australian bushfires reaching New Zealand and the Southern Pacific Ocean - January 3rd, 2020 (49325184462).jpg")
PYRO, CEIL = "Picture of a pyro-cumulonimbus taken from a commercial airliner.jpg", "SmokeCeilingInLochcarron.jpg"
TAMB, TCAL, TPAN, PIN1, PIN2, LAKI = ("Mount Tambora Volcano, Sumbawa Island, Indonesia.jpg", "Caldera Mt Tambora Sumbawa Indonesia.jpg", "Panorama Mount Tambora caldera.jpg",
                                      "Eruption of Mount Pinatubo, June 15, 1991.jpg", "Pinatubo91eruption plume.jpg", "Laki fissure (2).jpg")
ARC, FLOE, MOS, BAF, THIN, ICEMAX = ("Arctic ice.jpg", "Ikaasaartik-strait-icefloes-aerial.jpg", "Mosaic of the Arctic.jpg", "Sea Ice off Baffin Island.jpg",
                                     "Sea ice is frozen seawater that floats in the ocean (thinning-arctic-sea-ice).jpg", "Arctic Sea Ice Maximum 2025 (SVS5522).jpg")
OZ, BLOOM, HOKK, SVAL, FROST1, FROST2 = ("Ozone hole recovery.jpg", "NASA satellite view of Southern Ocean phytoplankton bloom (crop).jpg",
                                         "Spring Bloom Colors the Pacific Near Hokkaido.jpg", "Storage containers in Svalbard Global Seed Vault 01.jpg",
                                         "Frost on leaves.jpg", "Feuilles-avec-glace-leaves-with-ice-1.jpg")

# ---- sources (all opened 2026-12-30)
XIA = "https://www.nature.com/articles/s43016-022-00573-0"
XIAT = "https://www.nature.com/articles/s43016-022-00573-0/tables/1"
RUT22 = "https://www.rutgers.edu/news/nuclear-war-would-cause-global-famine-and-kill-billions-rutgers-led-study-finds"
RUTOC = "https://www.rutgers.edu/news/nuclear-war-would-rewire-physical-biological-and-ecological-states-oceans"
RUTOZ = "https://www.rutgers.edu/news/climate-change-nuclear-wars-smoke-could-threaten-global-food-supplies-human-health"
LSU = "https://www.lsu.edu/mediacenter/news/2022/07/07docs_harrison_aguadvances.php"
UCAROC = "https://news.ucar.edu/132850/new-study-focuses-impact-nuclear-war-oceans"
WISC = "https://news.wisc.edu/nuclear-war-would-turn-oceans-upside-down-crash-food-web/"
COUPE = "https://climate.envsci.rutgers.edu/pdf/CoupeNWjgr.pdf"
RUTNW = "https://www.rutgers.edu/news/nuclear-winter-would-threaten-nearly-everyone-earth"
SD19 = "https://www.sciencedaily.com/releases/2019/08/190828080543.htm"
OSTI = "https://www.osti.gov/biblio/1422919-climate-impact-regional-nuclear-weapons-exchange-improved-assessment-based-detailed-source-calculations"
ACA = "https://www.armscontrol.org/index%2Ephp/node/14913"
NASA = "https://earthobservatory.nasa.gov/images/146235/australian-smoke-plume-sets-records"
UCART = "https://scied.ucar.edu/learning-zone/how-climate-works/mount-tambora-and-year-without-summer"
JST = "https://daily.jstor.org/tambora-volcano-felt-around-world"
ROB = "https://climate.envsci.rutgers.edu/nuclear/"

# ---- looks
FIELD = dict(setting="flat green paddy fields of the Godavari delta in Andhra Pradesh, rows of tall palm trees, a small canal, a few tiled village houses far away",
             weather="still air, a thin grey haze over everything", light="dim flat noon light, a small pale orange sun behind haze, steady to the end",
             grade="muted greens and greys, natural realistic photograph", people="no people visible")
HOME = dict(setting="inside a simple village house in coastal Andhra Pradesh, lime-washed walls, a steel plate and a brass pot on a mat, a wooden window",
            weather="cool still air indoors", light="one small clay oil lamp, soft warm light, deep shadows", grade="warm amber and brown, quiet realistic look",
            people="a Telugu farmer in his fifties in a white cotton shirt and lungi and his daughter of about twelve in a simple cotton frock, seen from behind, faces not visible")
SKY = dict(setting="the Earth seen from very high above, a thin blue band of air at the edge, clouds below", weather="no weather up here, still",
           light="hard sunlight from one side, steady to the end", grade="natural blue, white and grey, realistic satellite photo look", people="no people visible")
SEA = dict(setting="a grey northern sea with flat broken sea ice drifting on dark water, low grey coast far away", weather="cold calm air, light mist over the water",
           light="dim grey daylight, steady to the end", grade="cold blue-grey, natural realistic photograph", people="no people visible")
OLD = dict(setting="a small wooden farmhouse and a stone wall beside a field in New England in 1816, bare hills behind", weather="cold grey summer day, light frost on the ground",
           light="flat grey daylight", grade="faded muted colours like an old painting turned into a photograph, soft grain", people="no people visible")
STORE = dict(setting="a large old grain warehouse in Andhra Pradesh, high tin roof, long stacks of white jute sacks", weather="still dusty air", light="thin beams of grey daylight from high windows",
             grade="muted beige and grey, realistic documentary photograph", people="no people visible")
LAB = dict(setting="a quiet university office at night, a desk with printed climate maps, a computer screen with plain coloured bands of a world map",
           weather="still air indoors, rain on the window", light="one desk lamp and soft screen light", grade="warm amber and deep blue, documentary look",
           people="one adult scientist in a sweater seen only from behind, face not visible")
COAST = dict(setting="a small fishing harbour on the Godavari coast of Andhra Pradesh, wooden fishing boats tied up, palm trees, a low concrete jetty",
             weather="cold still morning, mist on the water", light="dim grey morning light behind haze, steady to the end", grade="muted grey-blue, natural realistic photograph",
             people="no people visible")

# ================================================================ 0 the noon sun
b.look(search="File:" + YED, **FIELD)
B("noon", "జూన్ నెల, మిట్ట మధ్యాహ్నం. కోనసీమలో ఒక రైతు పైకి చూశాడు... సూర్యుడు మసకబారాడు.",
  "June nela, mitta madhyaahnam. Konaseema lo oka raithu paiki choosaadu... Sooryudu masakabaaraadu.", 0, [
    S("wide green paddy fields with tall palm trees under a pale orange sun dimmed by grey haze at noon", "the noon sun has become a weak orange coin",
      "young rice plants in standing water, palm trunks, the sun a soft round disc", "wide shot, 24 mm lens, low angle", hero=True, label="NOON?",
      **clip("still paddy water and palm trees lie under a dim orange sun in grey haze.", "a thin layer of haze drifts slowly across the sun.",
             "the haze keeps drifting, the fields stay still, the light stays steady to the end.", "locked wide camera, very slow push in",
             "only the haze moves slowly", "quiet wind, one far crow")),
    P(YED, cue="సూర్యుడు")])
B("dark", "మబ్బులు లేవు, వర్షం లేదు. అయినా పగలే చీకటి.", "Mabbulu levu, varsham ledhu. Ainaa pagale cheekati.", 0, [
    P(KAR), S("an empty village road between paddy fields in strange dim daylight, palm trees fading into haze", "daytime that looks like evening",
              "dusty road, a lone bicycle leaning on a palm, dim sky", cue="చీకటి")])
B("proof", "ఇది ఒక ఊహ. కానీ ప్రతి లెక్క, నేచర్ ఫుడ్ సైన్స్ జర్నల్ స్టడీ నుంచే.", "Idhi oka ooha. Kaani prathi lekka, Nature Food science journal study nunche.", 0,
  scene=doc("Global food insecurity and famine from reduced crop, marine fishery and livestock production due to climate disruption from nuclear war soot injection",
            "Xia et al., Nature Food (2022): " + XIA, "NATURE FOOD, 2022",
            ["Here, we use climate, crop and fishery models to estimate the impacts arising from six scenarios of stratospheric soot injection, predicting the total food calories available in each nation post-war after stored food is consumed."],
            "predicting the total food calories available in each nation post-war"), search="File:" + AUISS)
B("imagine", "ఎక్కడో దూరంగా ఒక పెద్ద యుద్ధం జరిగి, ముగిసిన తర్వాతి కథ ఇది.",
  "Ekkado dhooramgaa oka pedda yuddham jarigi, mugisina tharvaathi katha idhi.", 0, [P(KONA)])
B("notwar", "యుద్ధం ఎవరు చేశారో కాదు, ఆయుధాల గురించీ కాదు. ఆ తర్వాత భూమికి ఏమవుతుంది, అంతే.",
  "Yuddham evaru chesaaro kaadhu, aayudhaala gurinchii kaadhu. Aa tharvaatha bhoomiki emavuthundhi, anthe.", 0, [P(AUISS)])
B("humble", "నిజం చెప్పాలంటే, ఈ స్టడీలు చదివినప్పుడు నేనూ షాక్ అయ్యాను. ఆ లెక్కలు ఒక్కొక్కటిగా మీతో పంచుకుంటాను.",
  "Nijam cheppaalante, ee studylu chadhivinappudu nenuu shock ayyaanu. Aa lekkalu okkokkatigaa meetho panchukuntaanu.", 0, [
    S("a desk lamp over printed world maps with soft coloured bands, a cup of tea going cold", "a long night of reading climate papers",
      "papers with plain coloured map bands, no readable text", "close-up, 50 mm lens", **LAB)])
B("promise", "అసలు ప్రమాదం మంటలు కాదు అంటున్నారు సైంటిస్ట్స్. మరి ఏంటి? అది చివర్లో.",
  "Asalu pramaadham mantalu kaadhu antunnaaru scientists. Mari enti? Adhi chivarlo.", 0, [P(RICE)], reveal=True)
B("satyam", "మన రైతుకి సత్యం అని పేరు పెట్టుకుందాం. అతని కూతురు లక్ష్మి, పన్నెండేళ్ల పిల్ల.",
  "Mana raithuki Satyam ani peru pettukundhaam. Athani koothuru Lakshmi, pannendellaa pilla.", 0, [
    S("a farmer and his young daughter standing at the edge of a green paddy field, both seen from behind", "a father and daughter look at their field",
      "his white towel on the shoulder, her plaited hair, palm trees ahead", "medium shot from behind, 35 mm lens",
      people="a Telugu farmer in his fifties in a white cotton shirt and lungi and his daughter of about twelve in a simple cotton frock, seen from behind, faces not visible")])
B("far", "వాళ్ళ ఊరు, ఆ యుద్ధానికి వేల కిలోమీటర్ల దూరం. అక్కడ ఒక్క బాంబూ పడలేదు.",
  "Vaalla ooru, aa yuddhaaniki vela kilometerla dhooram. Akkada okka bombuu padaledhu.", 0,
  scene=geomap([([82.006, 16.579], "AMALAPURAM", 0.5), ([82.248, 16.989], "KAKINADA", 1.5), ([81.78, 16.99], "RAJAHMUNDRY", 2.5)]), search="File:" + GMORN)
B("why", "అయినా వాళ్ళ జీవితం మొత్తం మారిపోబోతోంది. ఎందుకు?", "Ainaa vaalla jeevitham motham maaripobothondhi. Endhuku?", 0, [P(ELU)])

# ================================================================ 1 the smoke rises
b.look(search="File:" + AUISS, **SKY)
B("smoke", "కారణం ఒక్కటే. పొగ. నగరాలు కాలినప్పుడు పుట్టే నల్లటి, దట్టమైన పొగ.", "Kaaranam okkate. Poga. Nagaraalu kaalinappudu putte nallati, dhattamaina poga.", 1, [
    P(CEIL), P(PYRO, cue="నల్లటి")], callout="SOOT")
B("soot", "సైంటిస్ట్స్ దాన్ని సూట్ అంటారు. మన వంటింట్లో పొయ్యి పైన పట్టే మసి లాంటిదే.",
  "Scientists dhaanni soot antaaru. Mana vantintlo poyyi paina patte masi laantidhe.", 1, [
    S("black soot on the smoky clay wall above an old village wood stove, a blackened steel pot", "ordinary kitchen soot, seen up close",
      "thick black soot, cracked clay, a few dry sticks", "tight close-up, 85 mm lens", setting="a village kitchen in Andhra Pradesh with a mud wood stove",
      weather="still smoky air indoors", light="soft daylight from a small window", grade="natural brown and black, realistic photograph", people="no people visible")])
B("lift", "ఆ మసి ఎండని పీల్చుకుని వేడెక్కుతుంది. వేడి గాలి, బుడగలా పైకి లేస్తుంది.", "Aa masi endani peelchukuni vedekkuthundhi. Vedi gaali, budagalaa paiki lesthundhi.", 1, [
    P(PYRO), S("a dark grey layer of haze spread high above white clouds, seen from the edge of space", "the smoke climbs above the weather",
               "thin dark haze band over bright clouds, black sky above", cue="పైకి")])
B("stay", "మేఘాలు దాటి, వర్షం అందని ఎత్తుకి చేరుతుంది. అక్కడ నెలలు, ఏళ్ల తరబడి ఉంటుంది.", "Meghaalu dhaati, varsham andhani etthuki cheruthundhi. Akkada nelalu, ella tharabadi untundhi.", 1,
  scene=doc("Nuclear Winter Would Threaten Nearly Everyone on Earth", "Rutgers University, 27 August 2019: " + RUTNW, "MONTHS TO YEARS",
            ["Such a war could send 150 million tons of black smoke from fires in cities and industrial areas into the lower and upper atmosphere, where it could linger for months to years and block sunlight."],
            "where it could linger for months to years and block sunlight"), search="File:" + AUISS)
B("word", "ఈ భయం కొత్తది కాదు. నైంటీన్ ఎయిటీ త్రీలోనే, ఐదుగురు సైంటిస్ట్‌లు దీనికి పేరు పెట్టారు.",
  "Ee bhayam kotthadhi kaadhu. Nineteen eighty three lone, aiduguru scientists dheeniki peru pettaaru.", 1, [P(ARC)])
B("winter", "ఆ పేరే న్యూక్లియర్ వింటర్. వాళ్ళలో ఒకరు, ఆస్ట్రానమర్ కార్ల్ సేగన్.", "Aa pere nuclear winter. Vaallalo okaru, astronomer Carl Sagan.", 1, [
    S("a frozen empty plain under a dark grey sky with a weak pale sun", "the idea of a winter that comes in summer",
      "white frost on dry grass, a faint sun disc, no life", "wide shot, 24 mm lens", setting="a wide empty grassland plain with low hills", weather="cold still air, light frost",
      light="weak pale grey daylight", grade="cold grey and white, realistic photograph", people="no people visible")], callout="1983")
B("seen", "నమ్మలేకపోతున్నారా? ఇది చిన్న సైజులో, మన కళ్ళ ముందే ఒకసారి జరిగింది.", "Nammalekapothunnaaraa? Idhi chinna size lo, mana kalla mundhe okasaari jarigindhi.", 1, [P(AUSAT)])
B("aus", "ఆస్ట్రేలియా అడవుల్లో, టూ థౌజండ్ ట్వంటీలో పెద్ద కార్చిచ్చు. ఆ పొగ ఆకాశాన్ని దాటి పైకి వెళ్ళింది.",
  "Australia adavullo, two thousand twenty lo pedda kaarchichu. Aa poga aakaashaanni dhaati paiki vellindhi.", 1, [P(AUJ4), P(AUISS, cue="పొగ")])
B("25km", "నాసా శాటిలైట్ కొలిచింది. రెండు వారాల్లో, పొగ పై అంచు పాతిక కిలోమీటర్ల ఎత్తుకి ఎక్కింది.",
  "NASA satellite kolichindhi. Rendu vaaraallo, poga pai anchu paathika kilometerla etthuki ekkindhi.", 1,
  scene=doc("Australian Smoke Plume Sets Records", "NASA Earth Observatory, 3 February 2020: " + NASA, "25 KM HIGH",
            ["Within two weeks, the top of the plume had risen as high as 25 kilometers, making this the highest wildfire-caused plume ever tracked by CALIPSO."],
            "the top of the plume had risen as high as 25 kilometers"), search="File:" + AUJ4, callout="25 km")
B("sun", "ఎందుకంటే, ఎండ ఆ మసిని వేడి చేసి, ఇంకా పైకి తోసింది. అచ్చం స్టడీలు చెప్పినట్టే.",
  "Endhukante, enda aa masini vedi chesi, inkaa paiki thosindhi. Acham studylu cheppinatte.", 1, [P(AUNZ)])
B("cities", "అడవి మంటలకే అలా జరిగితే... కాలే నగరాల పొగకి ఏమవుతుంది?", "Adavi mantalake alaa jarigithe... Kaale nagaraala pogaki emavuthundhi?", 1, [
    S("a long grey smoke band stretched across the blue ocean seen from orbit", "smoke that crosses an ocean", "thin brown-grey streak over blue sea and white clouds", "high wide view, 35 mm lens")])
B("months", "ఆస్ట్రేలియా పొగ ప్రపంచం చుట్టూ తిరిగింది. నెలల తరబడి ఆకాశంలోనే ఉంది.", "Australia poga prapancham chuttuu thirigindhi. Nelala tharabadi aakaashamlone undhi.", 1, [P(AUNZ)])
B("confid", "ఆ స్టడీ రాసిన సైంటిస్ట్‌లకి, తమ లెక్కల మీద నమ్మకం పెంచింది అదే.", "Aa study raasina scientists ki, thama lekkala meedha nammakam penchindhi adhe.", 1, [
    S("a scientist at a desk looking at a printed satellite picture of a smoke band over an ocean", "the smoke that made them trust their models",
      "a satellite print, a pencil, a cup of tea", "medium shot from behind, 35 mm lens", **LAB)])
B("week", "పెద్ద యుద్ధం మోడల్‌లో, ఒక్క వారంలోనే, భూమి ఉత్తర భాగంలో చాలా వరకు పొగ పాకింది.", "Pedda yuddham model lo, okka vaaramlone, bhoomi utthara bhaagamlo chaalaa varaku poga paakindhi.", 1, [
    S("the curved Earth from high orbit with a thin dark grey veil spreading over the northern half", "a veil spreads over half the planet",
      "dark haze over clouds and land, a bright blue edge of air", "high wide view, 24 mm lens", hero=False,
      **clip("the curved Earth turns slowly under a thin grey veil over its northern half.", "the grey veil spreads a little further across the clouds.",
             "the planet keeps turning slowly, the light stays steady to the end.", "locked camera in orbit", "only the slow turn and the drifting haze", "deep quiet hum"))],
  callout="WEEK 1")
B("south", "రెండు వారాల్లో, దక్షిణ భాగానికీ పాకింది. దాక్కునే చోటు ఎక్కడా లేదు.", "Rendu vaaraallo, dhakshina bhaagaanikii paakindhi. Dhaakkune chotu ekkadaa ledhu.", 1, [P(MOS)])
B("every", "ఒక ఓషన్ సైంటిస్ట్ మాటల్లో చెప్పాలంటే, పైకి వెళ్ళిన పొగ అందరిదీ.", "Oka ocean scientist maatallo cheppaalante, paiki vellina poga andharidhii.", 1,
  scene=doc("How Nuclear War Would Affect Earth Today", "Louisiana State University, 7 July 2022 (Cheryl Harrison): " + LSU, "IT AFFECTS EVERYONE",
            ["Once the smoke is released into the upper atmosphere, it spreads globally and affects everyone."], "it spreads globally and affects everyone"),
  search="File:" + MOS)
B("days", "కోనసీమలో సత్యం ఊరి మీద కూడా, అదే మసక వెలుగు. రోజులు గడుస్తున్నాయి.", "Konaseema lo Satyam oori meedha kooda, adhe masaka velugu. Rojulu gadusthunnaayi.", 1, [P(FRESH)])
B("lakshmi", "లక్ష్మి అడుగుతుంది. నాన్నా, ఈసారి ఎండ ఎందుకు ఇంత నీరసంగా ఉంది?", "Lakshmi aduguthundhi. Naannaa, eesaari enda endhuku intha neerasamgaa undhi?", 1, [
    S("a young girl in a cotton frock standing in a village courtyard looking up at a hazy grey sky, seen from behind", "a child asks about the weak sun",
      "a tulasi pot, a clothes line, palm trees in haze", "medium shot from behind, 35 mm lens", **HOME)])

# ================================================================ 2 cold in June
b.look(search="File:" + YED, **FIELD)
B("heat", "అసలు ట్విస్ట్ ఇక్కడే ఉంది. ఎండ తగ్గితే, భూమికి వేడి కూడా తగ్గుతుంది.", "Asalu twist ikkade undhi. Enda thaggithe, bhoomiki vedi kooda thagguthundhi.", 2, [P(KAR)])
B("70", "పెద్ద యుద్ధం లెక్కలో, భూమిని చేరే సూర్యుడి వెలుగు డెబ్భై శాతం తగ్గింది.",
  "Pedda yuddham lekkalo, bhoomini chere sooryudi velugu debbhai shaatham thaggindhi.", 2, [
    S("a pale small sun barely showing through a thick grey sky over flat paddy fields and palm trees", "only a third of the sunlight is left",
      "grey sky, dim rice fields, still palm trees", "wide shot, 28 mm lens")], callout="-70% SUN")
B("7deg", "మొదటి నెలల్లోనే, భూమి సగటు టెంపరేచర్ ఏడు డిగ్రీలు పడిపోయింది.", "Modhati nelallone, bhoomi sagatu temperature edu degreelu padipoyindhi.", 2, [P(FROST1)], callout="-7°C")
B("small", "ఏడు డిగ్రీలే కదా అనిపిస్తుందా? ఒక చిన్న పోలిక చూడండి.", "Edu degreele kadhaa anipisthundhaa? Oka chinna polika choodandi.", 2, [P(BAF)])
B("iceage", "ఇరవై వేల ఏళ్ల క్రితం ఐస్ ఏజ్‌లో, భూమి ఇప్పటికంటే ఐదు డిగ్రీలే చల్లగా ఉండేది.",
  "Iravai vela ella kritham ice age lo, bhoomi ippatikante aidhu degreele challagaa undedhi.", 2,
  scene=check("HOW MUCH COLDER THAN TODAY?", ("ICE AGE, 20,000 ఏళ్ల క్రితం: ~5°C", True, 1.2), ("పెద్ద యుద్ధం, మొదటి నెలలు: ~7°C", False, 3.6)),
  search="File:" + ARC)
B("bigger", "అంటే, ఐస్ ఏజ్ కంటే పెద్ద చలి. మామూలు విషయం కాదు, అదీ కొన్ని వారాల్లో.", "Ante, ice age kante pedda chali. Maamoolu vishayam kaadhu, adhii konni vaaraallo.", 2, [P(FLOE)], reveal=True)
B("15deg", "పంటలు పండే ప్రాంతాల్లో అయితే, గరిష్టంగా దాదాపు పదిహేను డిగ్రీలు తగ్గుతుందని లెక్క.",
  "Pantalu pande praanthaallo aithe, garishtamgaa dhaadhaapu padhihenu degreelu thagguthundhani lekka.", 2, [P(FROST2)])
B("1.5", "చిన్న యుద్ధమైతే? ఒకటిన్నర డిగ్రీలు. వినడానికి చిన్నదే, పంటలకి మాత్రం కాదు.",
  "Chinna yuddhamaithe? Okatinnara degreelu. Vinadaaniki chinnadhe, pantalaki maathram kaadhu.", 2, [P(ELU)])
B("decade", "ఆ చలి ఒక్క ఏడాదితో పోదు. రెండేళ్లలో పీక్‌కి వెళ్ళి, పదేళ్లకు పైగా ఉంటుంది.",
  "Aa chali okka edaadhitho podhu. Rendellalo peak ki velli, padhellaku paigaa untundhi.", 2,
  scene=doc("Global food insecurity and famine ... (Nature Food, 2022)", "Xia et al., Nature Food (2022): " + XIA, "MORE THAN 10 YEARS",
            ["With less energy received, the maximum average 2 m air temperature reductions range from 1.5 °C (5 Tg soot injection) to 14.8 °C (150 Tg soot injection), peaking within 1–2 years after the war, with temperature reduction lasting for more than 10 years."],
            "with temperature reduction lasting for more than 10 years"), search="File:" + FROST1)
B("june", "ఇప్పుడు సత్యం పొలానికి వద్దాం. జూన్ అంటే మన రైతులకి ఏం గుర్తొస్తుంది?", "Ippudu Satyam polaaniki vaddhaam. June ante mana raithulaki em gurthosthundhi?", 2, [
    F("rice field", 2, KAR)])
B("rain", "తొలకరి వర్షాలు, నారుమళ్ళు. కానీ ఆ ఏడాది, ఆ వర్షాలు కూడా తగ్గిపోతాయి.", "Tholakari varshaalu, naarumallu. Kaani aa edaadhi, aa varshaalu kooda thaggipothaayi.", 2, [
    P(CLOUDS), S("a dry cracked paddy plot beside a canal with very little water, young rice seedlings yellowing", "the monsoon comes weak",
                 "cracked mud, thin yellow seedlings, a low canal", "low close shot, 35 mm lens", cue="తగ్గిపోతాయి")])
B("monsoon", "ఈ స్టడీలో ఒక లైన్, మనకోసమే రాసినట్టు ఉంటుంది.", "Ee study lo oka line, manakosame raasinattu untundhi.", 2,
  scene=doc("Global food insecurity and famine ... (Nature Food, 2022)", "Xia et al., Nature Food (2022): " + XIA, "THE MONSOON",
            ["The cooling also reduces precipitation over summer monsoon regions."], "reduces precipitation over summer monsoon regions"), search="File:" + CLOUDS)
B("gone", "పెద్ద యుద్ధం మోడల్స్‌లో, భూమి నీటి చక్రమే నెమ్మదిస్తుంది. వేసవి మాన్సూన్ వర్షం తగ్గుతుంది.",
  "Pedda yuddham models lo, bhoomi neeti chakrame nemmadhisthundhi. Vesavi monsoon varsham thagguthundhi.", 2, [P(DOWL)])
B("season", "ఉత్తర దేశాల్లో కొన్ని చోట్ల, పంట పండే కాలం దాదాపు తొంభై శాతం తగ్గింది.", "Utthara dheshaallo konni chotla, panta pande kaalam dhaadhaapu thombhai shaatham thaggindhi.", 2, [P(FROST2)], callout="-90%")
B("100days", "అంటే, వంద రోజుల పంట కాలం... పది రోజులకి.", "Ante, vandha rojula panta kaalam... padhi rojulaki.", 2, [
    S("a single young rice plant standing in cold grey water, its leaf tips white with frost", "a crop with no time to grow",
      "white frost crystals on green leaf tips, still grey water", "tight close-up, 85 mm lens",
      **clip("one young rice plant stands in still grey water, frost on its leaf tips.", "a thin mist drifts slowly over the water behind it.",
             "the plant stays still, the mist keeps drifting, the light stays steady to the end.", "locked close-up camera", "only the mist moves", "cold quiet air"))])
B("three", "చలి, చీకటి, వర్షం లేదు. పంటలకి ఈ మూడు దెబ్బలూ ఒకేసారి.", "Chali, cheekati, varsham ledhu. Pantalaki ee moodu dhebbaluu okesaari.", 2,
  scene=check("WHAT THE CROPS LOSE", ("వేడి: తగ్గుతుంది", False, 0.4), ("వెలుగు: తగ్గుతుంది", False, 1.4), ("వర్షం: తగ్గుతుంది", False, 2.4)), search="File:" + KAR)
B("nursery", "సత్యం నారుమడి వైపు చూస్తాడు. పది రోజులైనా, మొలకలు పెద్దగా పెరగలేదు.", "Satyam naarumadi vaipu choosthaadu. Padhi rojulainaa, molakalu peddhagaa peragaledhu.", 2, [P(ELU)])
B("history", "ఇలాంటిది చరిత్రలో ఎప్పుడైనా జరిగిందా? జరిగింది... కానీ చాలా చిన్నగా.", "Ilaantidhi charithralo eppudainaa jarigindhaa? Jarigindhi... Kaani chaalaa chinnagaa.", 2, [P(TCAL)])

# ================================================================ 3 the year without a summer
b.look(search="File:" + TAMB, **OLD)
B("tambora", "ఇండోనేషియాలో టంబోరా అనే అగ్నిపర్వతం, ఎయిటీన్ ఫిఫ్టీన్ ఏప్రిల్‌లో పేలింది.", "Indonesia lo Tambora ane agniparvatham, eighteen fifteen April lo pelindhi.", 3, [
    P(TAMB), P(TPAN, cue="పేలింది")], callout="1815")
B("largest", "రికార్డయిన చరిత్రలోనే, అతి పెద్ద అగ్నిపర్వత విస్ఫోటనం అది.", "Recordaina charithralone, athi pedda agniparvatha visphotanam adhi.", 3,
  scene=doc("Mount Tambora and the Year Without a Summer", "UCAR Center for Science Education: " + UCART, "TAMBORA, 1815",
            ["Over the following four months the volcano exploded - the largest volcanic explosion in recorded history."], "the largest volcanic explosion in recorded history"),
  search="File:" + TCAL)
B("ash", "దాని సన్నటి బూడిద, స్ట్రాటోస్ఫియర్ దాకా ఎక్కి, ప్రపంచం మొత్తం పాకింది.", "Dhaani sannati boodidha, stratosphere dhaakaa ekki, prapancham motham paakindhi.", 3, [
    S("a vast grey ash cloud spreading high and flat over a tropical sea and a distant island, seen from very far away", "the ash climbs and spreads",
      "flat grey ash layer, calm blue sea, a small dark island", "wide shot, 24 mm lens", setting="a tropical sea near a volcanic island in Indonesia in 1815",
      weather="still air under a spreading ash cloud", light="dim grey daylight", grade="muted grey and blue, like an old painting turned into a photograph")])
B("1816", "మరుసటి ఏడాది, ఎయిటీన్ సిక్స్టీన్. యూరప్, ఉత్తర అమెరికాల్లో వేసవే రాలేదు.", "Marusati edaadhi, eighteen sixteen. Europe, utthara Americaallo vesave raaledhu.", 3, [
    S("a small wooden farmhouse beside a stone wall and a field of dead brown crops under a grey summer sky", "a summer that never came",
      "frost on brown stalks, a closed door, bare trees", "wide shot, 28 mm lens",
      **clip("a wooden farmhouse stands by a field of dead crops under a grey sky.", "a light cold wind moves the dry stalks a little.",
             "the stalks settle, the grey sky stays the same, the light stays steady to the end.", "locked wide camera, very slow push in",
             "only the dry stalks sway gently", "cold wind, no birds"))], callout="1816")
B("name", "దానికి పేరే పెట్టారు. వేసవి లేని సంవత్సరం.", "Dhaaniki pere pettaaru. Vesavi leni samvathsaram.", 3, [P(TPAN)])
B("froze", "అమెరికా రైతులు ఇంకో పేరు పెట్టారు. ఎయిటీన్ హండ్రెడ్ అండ్ ఫ్రోజ్ టు డెత్.",
  "America raithulu inko peru pettaaru. Eighteen hundred and froze to death.", 3,
  scene=doc("How the Tambora Volcano Was Felt Around the World", "JSTOR Daily: " + JST, "1816",
            ["The following year, 1816, was known as “Eighteen-hundred-and-Froze-to-Death” in the U.S. New England colonies."], "“Eighteen-hundred-and-Froze-to-Death”"),
  search="File:" + TAMB)
B("crops", "మంచు కొట్టి, లేదా ఎండ లేక, పంటలు చచ్చిపోయాయి. తిండి ధరలు పెరిగిపోయాయి.", "Manchu kotti, ledhaa enda leka, pantalu chachipoyaayi. Thindi dharalu perigipoyaayi.", 3, [
    P(FROST1), S("a wooden market table with a few small sacks of grain and a slate with prices, in an empty 1816 village street", "food becomes dear",
                 "half-empty sacks, a tin scoop, cold grey light", "medium shot, 35 mm lens", cue="ధరలు")])
B("cattle", "మేత లేక, చాలా మంది రైతులు తమ పశువుల్ని అమ్మేసుకున్నారు.", "Metha leka, chaalaa mandhi raithulu thama pashuvulni ammesukunnaaru.", 3, [
    S("an empty wooden cow shed with a bare manger and a hanging rope, frost on the ground outside", "the cattle are gone",
      "empty manger, a loose rope, cold light through gaps", "medium shot, 35 mm lens")])
B("famine", "పేలుడు కంటే, తర్వాత వచ్చిన కరువులే ఎక్కువ ప్రాణాలు తీశాయి. యుద్ధం తర్వాత కూడా అదే జరుగుతుందా?",
  "Peludu kante, tharvaatha vachina karuvule ekkuva praanaalu theeshaayi. Yuddham tharvaatha kooda adhe jaruguthundhaa?", 3,
  scene=doc("How the Tambora Volcano Was Felt Around the World", "JSTOR Daily: " + JST, "AFTER THE BLAST",
            ["Resulting famines in Europe and Asia had a toll that surpassed the lives lost to the blast’s local effects (figures in the Indonesian Archipelago range from 70,000-100,000 dead)."],
            "Resulting famines in Europe and Asia had a toll that surpassed the lives lost to the blast’s local effects"), search="File:" + TCAL)
B("oats", "వేసవి లేని ఆ ఏడాది, గుర్రాలు తినే ఓట్స్ ధర పెరిగింది. ప్రయాణమే ఖరీదైపోయింది.", "Vesavi leni aa edaadhi, gurraalu thine oats dhara perigindhi. Prayaaname khareedhaipoyindhi.", 3, [P(LAKI)])
B("bike", "అదే, కార్ల్ డ్రైస్ అనే జర్మన్ గుర్రం లేని బండి కనిపెట్టడానికి ఒక కారణం అయ్యుండొచ్చు అంటారు. సైకిల్‌కి మొదటి రూపం.",
  "Adhe, Karl Drais ane German gurram leni bandi kanipettadaaniki oka kaaranam ayyundochu antaaru. Cycle ki modhati roopam.", 3, [
    S("an early wooden running machine with two wooden wheels and no pedals leaning against a stone wall", "a strange new wooden machine",
      "wooden frame, iron rims, a leather seat", "medium shot, 50 mm lens", setting="a cobbled street in a small German town in 1817", weather="cold grey day",
      light="flat grey daylight", grade="faded muted colours, soft grain", people="no people visible")])
B("shelley", "అదే చీకటి వేసవిలో, పద్దెనిమిదేళ్ల మేరీ షెల్లీ, ఫ్రాంకెన్‌స్టైన్ కథ మొదలుపెట్టింది.",
  "Adhe cheekati vesavilo, paddhenimidhella Mary Shelley, Frankenstein katha modhalupettindhi.", 3, [
    S("a candle burning on a wooden writing desk with an inkwell and a quill beside a dark rainy window by a lake", "a story begins on a stormy night",
      "rain on the glass, a dark lake outside, blank paper", "close-up, 50 mm lens", setting="an old villa room beside Lake Geneva in 1816", weather="heavy rain and storm outside",
      light="one candle, deep shadows", grade="warm candle amber and deep blue, soft grain", people="no people visible",
      **clip("a candle burns on a writing desk by a rainy dark window.", "the candle flame flickers, rain runs down the glass.",
             "the flame steadies, the rain keeps running, the light stays steady to the end.", "locked close-up camera", "only the flame and the rain move", "rain and a far thunder roll"))])
B("onlyone", "ఒక్క అగ్నిపర్వతం, ఒక్క సంవత్సరం. ఇంత జరిగింది. మరి పదేళ్లు ఉండే పొగకి ఏమవుతుంది?",
  "Okka agniparvatham, okka samvathsaram. Intha jarigindhi. Mari padhellu unde pogaki emavuthundhi?", 3, [P(TCAL)])
B("decade2", "తేడా ఇదే. పెద్ద అగ్నిపర్వతం మేఘం దాదాపు ఒక ఏడాది. ఈ మసి మాత్రం, పదేళ్ల పాటు నెమ్మదిగా తగ్గుతుంది.", "Thedaa idhe. Pedda agniparvatham megham dhaadhaapu oka edaadhi. Ee masi maathram, padhella paatu nemmadhigaa thagguthundhi.", 3,
  scene=doc("Coupe et al. 2019, Nuclear winter responses to nuclear war between the United States and Russia", "J. Geophys. Res. Atmos. (2019), Rutgers copy: " + COUPE, "A YEAR, OR A DECADE",
            ["Simulations of volcanic clouds including particle growth show that large volcanic eruptions, such as that of Mt. Pinatubo with 35 Tg of sulfate aerosols, produce clouds with lifetimes of about 1 year, as observed",
             "The initial injection of soot is followed by a gradual decline over the course of a decade."],
            "The initial injection of soot is followed by a gradual decline over the course of a decade."), search="File:" + TCAL)
B("smaller", "అంతెందుకు, టంబోరా చలి, ఈ స్టడీలోని అన్ని యుద్ధాల లెక్కల కంటే తక్కువే.", "Anthendhuku, Tambora chali, ee study loni anni yuddhaala lekkala kante thakkuve.", 3, [P(TAMB)])

# ================================================================ 4 year two: the plate
b.look(search="File:" + YED, **HOME)
B("plate", "ఇప్పుడు ఈ కథలో అసలైన భాగం. సత్యం ఇంట్లో, అన్నం గిన్నె.", "Ippudu ee kathalo asalaina bhaagam. Satyam intlo, annam ginne.", 4, [
    S("a steel plate with a small heap of white rice beside a brass pot on a mat, lit by one clay lamp", "one plate of rice in a quiet house",
      "a few grains, a brass tumbler of water, the lamp flame", "tight close-up, 85 mm lens",
      **clip("a small clay oil lamp burns beside a steel plate of rice.", "the flame flickers softly, shadows move on the wall.",
             "the flame steadies, nothing else moves, the light stays steady to the end.", "locked close-up camera", "only the small flame moves", "quiet room, a far dog"))])
B("year1", "మొదటి ఏడాది, పెద్దగా తేడా తెలియదు. గోదాముల్లో పాత ధాన్యం ఉంటుంది కదా.", "Modhati edaadhi, peddhagaa thedaa theliyadhu. Godaamullo paatha dhaanyam untundhi kadhaa.", 4, [
    S("long stacks of white jute grain sacks in a big warehouse with a high tin roof", "the old grain still fills the warehouse",
      "neat rows of sacks, dust in the air, a wooden pallet", "wide shot, 24 mm lens", **{k: v for k, v in STORE.items()})])
B("stored", "స్టడీ లెక్క కూడా అదే. నిల్వ ఉన్న తిండి, మొదటి ఏడాదిలోనే అయిపోతుంది.", "Study lekka kooda adhe. Nilva unna thindi, modhati edaadhilone aipothundhi.", 4,
  scene=doc("Global food insecurity and famine ... (Nature Food, 2022)", "Xia et al., Nature Food (2022): " + XIA, "YEAR 1, THEN YEAR 2",
            ["Our scenarios assume that all stored food is consumed in Year 1 and we present analysis of the remaining food in Year 2."],
            "all stored food is consumed in Year 1"), search="File:" + SVAL)
B("year2", "యుద్ధం తర్వాత రెండో సంవత్సరం, పొలంలో ఏం పండితే, అదే తినాలి.", "Yuddham tharvaatha rendo samvathsaram, polamlo em pandithe, adhe thinaali.", 4, [P(RICE)], callout="YEAR 2")
B("four", "సైంటిస్ట్స్ నాలుగు పంటలు లెక్కేశారు. మొక్కజొన్న, వరి, గోధుమ, సోయాబీన్.", "Scientists naalugu pantalu lekkesaaru. Mokkajonna, vari, godhuma, soybean.", 4,
  scene=check("THE FOUR CROPS THEY MODELLED", ("మొక్కజొన్న", True, 0.6), ("వరి", True, 1.2), ("గోధుమ", True, 1.8), ("సోయాబీన్", True, 2.4)), search="File:" + RICE)
B("7pc", "చిన్న యుద్ధం లెక్కలో, ఐదేళ్లలో ప్రపంచం పండించే తిండి, ఏడు శాతం తగ్గింది.", "Chinna yuddham lekkalo, aidhellalo prapancham pandinche thindi, edu shaatham thaggindhi.", 4, [P(ELU)], callout="-7%")
B("only7", "ఏడు శాతమేనా అనుకోకండి. ఈ ఒక్క వాక్యం చదవండి.", "Edu shaathamenaa anukokandi. Ee okka vaakyam chadhavandi.", 4, [P(POLA)])
B("record", "నైంటీన్ సిక్స్టీ వన్ నుంచి ఉన్న రికార్డులన్నీ బద్దలు. ఇంత పెద్ద పడిపోవడం ఎప్పుడూ లేదు.",
  "Nineteen sixty one nunchi unna recordulannii baddhalu. Intha pedda padipovadam eppuduu ledhu.", 4,
  scene=doc("Nuclear War Would Cause a Global Famine and Kill Billions, Rutgers-Led Study Finds", "Rutgers University, 15 August 2022: " + RUT22, "NEVER SINCE 1961",
            ["Even a 7 percent global decline in crop yield would exceed the largest anomaly ever recorded since the beginning of Food and Agricultural Organization observational records in 1961."],
            "would exceed the largest anomaly ever recorded"), search="File:" + ELU, reveal=True)
B("90pc", "ఇక పెద్ద యుద్ధం. మూడు నాలుగేళ్ల తర్వాత, ప్రపంచ తిండి ఉత్పత్తి దాదాపు తొంభై శాతం తగ్గింది.",
  "Ika pedda yuddham. Moodu naalugella tharvaatha, prapancha thindi uthpatthi dhaadhaapu thombhai shaatham thaggindhi.", 4, [P(YED)], callout="-90%")
B("mudda", "కళ్లు తిరిగే లెక్క. పది ముద్దలు తినే చోట... ఒక్క ముద్ద.", "Kallu thirige lekka. Padhi muddhalu thine chota... Okka muddha.", 4, [
    S("a single small ball of rice on an empty steel plate on a mat", "one mouthful where there were ten", "a clean empty plate, one rice ball, the lamp light", "top-down close-up, 50 mm lens")],
  reveal=True)
B("75pc", "రెండేళ్లలో, భూమి మీద డెబ్భై ఐదు శాతం మందికి పైగా ఆకలితో ఉంటారని అంచనా.",
  "Rendellalo, bhoomi meedha debbhai aidhu shaatham mandhiki paigaa aakalitho untaarani anchanaa.", 4, [P(KONA)])
B("today", "ఇంకో లెక్క వినండి. టూ థౌజండ్ ట్వంటీలో యుద్ధం లేదు. అయినా డెబ్భై రెండు నుంచి ఎనభై ఒక్క కోట్ల మందికి సరైన తిండి లేదు.",
  "Inko lekka vinandi. Two thousand twenty lo yuddham ledhu. Ainaa debbhai rendu nunchi enabhai okka kotla mandhiki saraina thindi ledhu.", 4, [P(GMORN)])
B("unequal", "తిండి సరిపడా పండుతున్నప్పుడే అలా. అందుకే, యుద్ధం తర్వాత పంపకం సమానంగా ఉండదని స్టడీ అంటుంది.",
  "Thindi saripadaa pandutunnappude alaa. Andhuke, yuddham tharvaatha pampakam samaanamgaa undadhani study antundhi.", 4, [P(SVAL)])
B("cows", "పశువుల మేతని మనుషులే తింటే? తిండి వేస్ట్ చేయకుండా ఉంటే?", "Pashuvula methani manushule thinte? Thindi waste cheyakundaa unte?", 4, [P(GMORN)])
B("minimal", "అది కూడా లెక్కేశారు. పెద్ద యుద్ధంలో, ఆ సేవింగ్స్ చాలా చిన్నవి అని తేలింది.",
  "Adhi kooda lekkesaaru. Pedda yuddhamlo, aa savings chaalaa chinnavi ani thelindhi.", 4,
  scene=doc("Global food insecurity and famine ... (Nature Food, 2022)", "Xia et al., Nature Food (2022): " + XIA, "SMALL HELP",
            ["Adaptation measures such as food waste reduction would have limited impact on increasing available calories."], "limited impact"), search="File:" + RICE)
B("fish", "మరి సముద్రం చేపలు ఆదుకుంటాయా? అక్కడ జవాబు కూడా అంత మంచిది కాదు.", "Mari samudhram chepalu aadhukuntaayaa? Akkada javaabu kooda antha manchidhi kaadhu.", 4, [P(KKD)])

# ================================================================ 5 the sea and the sky
b.look(search="File:" + ARC, **SEA)
B("slow", "సముద్రం వేడిని ఎక్కువ దాచుకుంటుంది. అందుకే, నేలకంటే నెమ్మదిగా చల్లబడుతుంది.", "Samudhram vedini ekkuva dhaachukuntundhi. Andhuke, nelakante nemmadhigaa challabaduthundhi.", 4, [P(ANTAR)])
B("noreturn", "కానీ ఒక్కసారి చల్లబడితే, పొగ పోయినా, పాత స్థితికి తిరిగి రాదు.", "Kaani okkasaari challabadithe, poga poyinaa, paatha sthithiki thirigi raadhu.", 4,
  scene=doc("Nuclear War Would Rewire the Physical, Biological and Ecological States of Oceans", "Rutgers University, 7 July 2022: " + RUTOC, "NO RETURN",
            ["Instead, the ocean takes many decades to return to normal, and some parts of the ocean would likely stay in the new state for hundreds of years or longer."],
            "the ocean takes many decades to return to normal"), search="File:" + ARC)
B("ice", "ఉత్తర సముద్రాల్లో మంచు, పది మిలియన్ చదరపు కిలోమీటర్లు పెరుగుతుంది.", "Utthara samudhraallo manchu, padhi million chadharapu kilometerlu peruguthundhi.", 4, [
    P(FLOE), S("flat white sea ice spreading across a dark grey sea up to a low grey coast", "new ice where there was open water",
               "broken plates of ice, dark water lanes, mist", "high wide view, 28 mm lens",
               **clip("flat plates of sea ice float on dark grey water.", "the ice plates drift slowly, mist moves over them.",
                      "the drift goes on, the light stays steady to the end.", "slow high camera, very slow push in", "only the ice and mist drift slowly", "low wind, soft creak of ice"),
               cue="మంచు")], callout="+10 million km²")
B("half", "అంటే, ఇప్పుడున్న మంచు కంటే యాభై శాతం పైనే ఎక్కువ ప్రాంతం.", "Ante, ippudunna manchu kante yaabhai shaatham paine ekkuva praantham.", 4, [P(ICEMAX)])
B("ports", "ఉత్తరాన కోపెన్‌హేగన్ లాంటి పెద్ద రేవులు, మంచులో చిక్కుకుంటాయి. ఓడలు కదలవు.", "Utthaaraana Copenhagen laanti pedda revulu, manchulo chikkukuntaayi. Odalu kadhalavu.", 4, [
    P(CARGO), S("a large cargo ship standing still in a harbour full of flat white sea ice", "a ship that cannot move", "ice around the hull, cranes in grey mist", "wide shot, 28 mm lens", cue="ఓడలు")])
B("lia", "సైంటిస్ట్స్ దీనికి పెట్టిన పేరు... న్యూక్లియర్ లిటిల్ ఐస్ ఏజ్.", "Scientists dheeniki pettina peru... Nuclear Little Ice Age.", 4, [P(MOS)])
B("1000y", "ఆ మంచు మార్పులు వేల ఏళ్లు ఉండొచ్చని వాళ్ళ అంచనా.", "Aa manchu maarpulu vela ellu undochani vaalla anchanaa.", 4,
  scene=doc("How Nuclear War Would Affect Earth Today", "Louisiana State University, 7 July 2022: " + LSU, "THOUSANDS OF YEARS",
            ["In the largest U.S.-Russia scenario, ocean recovery is likely to take decades at the surface and hundreds of years at depth, while changes to Arctic sea ice will likely last thousands of years and effectively be a “Nuclear Little Ice Age.”"],
            "changes to Arctic sea ice will likely last thousands of years"), search="File:" + THIN)
B("algae", "వెలుగు లేక, సముద్రంలో చిన్న చిన్న నాచు మొక్కలు చచ్చిపోతాయి. చేపలకి అదే మొదటి తిండి.",
  "Velugu leka, samudhramlo chinna chinna naachu mokkalu chachipothaayi. Chepalaki adhe modhati thindi.", 4, [P(BLOOM), P(HOKK, cue="చేపలకి")])
B("seafam", "అంటే, సముద్రంలో కూడా కరువు.", "Ante, samudhramlo kooda karuvu.", 4, [P(BLOOM)])
B("20pc", "మొదటి పదేళ్లలో, చేపలు దాదాపు ఇరవై శాతం తగ్గుతాయని లెక్క.", "Modhati padhellalo, chepalu dhaadhaapu iravai shaatham thagguthaayani lekka.", 4, [P(KKDF)], callout="-20% FISH")
B("boat", "కాకినాడ రేవులో, సత్యం తమ్ముడి పడవ ఉత్త చేతులతో తిరిగొస్తుంది.", "Kakinada revulo, Satyam thammudi padava uttha chethulatho thirigosthundhi.", 4, [
    S("an empty wooden fishing boat tied at a low jetty with a dry empty net folded inside, grey still water", "the net comes back empty",
      "folded empty net, coiled rope, palm trees in mist", "medium shot, 35 mm lens", **COAST,
      **clip("an empty wooden fishing boat rocks gently at a jetty in grey mist.", "the water laps softly, the boat moves a little.",
             "the boat settles, the mist stays, the light stays steady to the end.", "locked medium camera", "only the small waves and the boat move gently", "soft water lapping"))])
B("ozone", "మనల్ని కాపాడే ఓజోన్ పొరకి, ఇలాంటి యుద్ధం తర్వాత ఏమవుతుంది?", "Manalni kaapaade ozone poraki, ilaanti yuddham tharvaatha emavuthundhi?", 4, [P(OZ)])
B("umbr", "సూర్యుడి అల్ట్రావయొలెట్ కిరణాల నుంచి, ప్రాణాల్ని కాపాడేది ఆ పొరే.", "Sooryudi ultraviolet kiranaala nunchi, praanaalni kaapaadedhi aa pore.", 4, [
    S("the thin blue layer of air at the curved edge of the Earth seen from orbit", "the thin layer that protects life", "a fine blue line over clouds, black space above", "high wide view, 50 mm lens", **SKY)])
B("75oz", "పెద్ద యుద్ధంలో, ఆ ఓజోన్ దాదాపు డెబ్భై ఐదు శాతం పోతుంది. మనలాంటి వేడి ప్రాంతాల మీద కూడా, అరవై ఐదు శాతం.",
  "Pedda yuddhamlo, aa ozone dhaadhaapu debbhai aidhu shaatham pothundhi. Manalaanti vedi praanthaala meedha kooda, aravai aidhu shaatham.", 4,
  scene=check("OZONE LOST AT THE PEAK (BIG WAR)", ("ప్రపంచం సగటు: 75%", False, 1.2), ("వేడి ప్రాంతాలు: 65%", False, 4.0)), search="File:" + OZ)
B("25oz", "చిన్న యుద్ధంలో కూడా, ఓజోన్ ఇరవై ఐదు శాతం తగ్గి, మళ్ళీ కోలుకోవడానికి పన్నెండేళ్లు పడుతుంది.",
  "Chinna yuddhamlo kooda, ozone iravai aidhu shaatham thaggi, malli kolukovadaaniki pannendellu paduthundhi.", 4, [P(OZ)], callout="-25%")
B("wait", "కానీ ఆ కిరణాలు మొదట్లో కిందకి రావు. ఎందుకో తెలుసా?", "Kaani aa kiranaalu modhatlo kindhaki raavu. Endhuko thelusaa?", 4, [P(AUISS)])
B("block", "పైన ఉన్న పొగే వాటిని ఆపేస్తుంది. పొగ తగ్గాకే, అసలు దెబ్బ.", "Paina unna poge vaatini aapesthundhi. Poga thaggaake, asalu dhebba.", 4, [P(AUNZ)])
B("8y", "పెద్ద యుద్ధంలో, దాదాపు ఎనిమిదేళ్ల తర్వాత. చిన్న దాంట్లో, ఏడాదిలోపే.", "Pedda yuddhamlo, dhaadhaapu enimidhella tharvaatha. Chinna dhaantlo, edaadhilope.", 4, [P(ARC)])
B("uv", "అప్పుడు ఆ కిరణాలు, మనకీ జంతువులకీ హాని. క్యాన్సర్, కంటి శుక్లాలు పెరుగుతాయి.",
  "Appudu aa kiranaalu, manakii janthuvulakii haani. Cancer, kanti shuklaalu peruguthaayi.", 4,
  scene=doc("Climate Change from Nuclear War’s Smoke Could Threaten Global Food Supplies, Human Health", "Rutgers University, 15 September 2021: " + RUTOZ, "AFTER THE SMOKE",
            ["In addition, the ultraviolet light would damage animals, including us, increasing cancer and cataracts."], "increasing cancer and cataracts"), search="File:" + OZ)
B("sunback", "చీకటి పోయి ఎండ వస్తే సంతోషం అనుకుంటాం. కానీ ఆ ఎండే ప్రమాదమైతే?", "Cheekati poyi enda vasthe santhosham anukuntaam. Kaani aa ende pramaadhamaithe?", 4, [P(YED)])

# ================================================================ 6 scientists disagree
b.look(search="File:" + PYRO, **LAB)
B("other", "ఇంత వరకు చెప్పింది ఒక వైపు. ఇప్పుడు నిజాయితీగా, రెండో వైపు.", "Intha varaku cheppindhi oka vaipu. Ippudu nijaayitheegaa, rendo vaipu.", 5, [
    S("two stacks of printed climate maps side by side on a desk, one with dark bands and one with pale bands", "two answers to one question",
      "two piles of paper, a pencil between them, the lamp light", "high three-quarter angle, 35 mm lens")])
B("models", "ఈ లెక్కలన్నీ కంప్యూటర్ మోడల్స్. ఎవరూ దీన్ని నిజంగా కొలవలేదు, కొలవకూడదు కూడా.",
  "Ee lekkalannii computer models. Evaruu dheenni nijamgaa kolavaledhu, kolavakoodadhu kooda.", 5, [P(MOS)])
B("lanl", "అమెరికాలోని లాస్ అలమోస్ ల్యాబ్ సైంటిస్ట్‌లు, ఇదే ప్రశ్నని వేరే విధంగా లెక్కేశారు.",
  "Americaaloni Los Alamos lab scientists, idhe prashnani vere vidhamgaa lekkesaaru.", 5, [
    S("a row of computer screens in a dark room showing plain swirling grey smoke patterns", "another team runs its own fire models",
      "dark room, screens with grey swirls, no readable text", "medium shot from behind, 35 mm lens")], callout="2018")
B("fire", "నగరం మంటల్ని, మొదటి నుంచి చివరి దాకా సిమ్యులేట్ చేశారు. ఫలితం వేరుగా వచ్చింది.",
  "Nagaram mantalni, modhati nunchi chivari dhaakaa simulate chesaaru. Phalitham verugaa vachindhi.", 5, [P(PYRO)])
B("low", "వాళ్ళ లెక్కలో, మసిలో ఎక్కువ భాగం, వర్షం అందే ఎత్తు దాటి పైకి వెళ్ళలేదు.", "Vaalla lekkalo, masilo ekkuva bhaagam, varsham andhe etthu dhaati paiki vellaledhu.", 5,
  scene=doc("Climate impact of a regional nuclear weapons exchange: An improved assessment based on detailed source calculations",
            "Reisner et al., J. Geophys. Res. Atmos. (2018), OSTI 1422919: " + OSTI, "LOS ALAMOS, 2018",
            ["we find that the vast majority of the black carbon never reaches an altitude above weather systems (approximately 12 km)."],
            "the vast majority of the black carbon never reaches an altitude above weather systems"), search="File:" + CEIL)
B("washed", "వర్షం దాన్ని కడిగేసింది. అందుకే వాళ్ళ లెక్కలో, చలి చాలా తక్కువ.", "Varsham dhaanni kadigesindhi. Andhuke vaalla lekkalo, chali chaalaa thakkuva.", 5, [P(CLOUDS)])
B("nowinter", "వాళ్ళ ఒక్క సిమ్యులేషన్‌లో కూడా, న్యూక్లియర్ వింటర్ రాలేదు! కథ అడ్డం తిరిగింది.", "Vaalla okka simulation lo kooda, nuclear winter raaledhu! Katha addam thirigindhi.", 5, [P(GMORN)], reveal=True)
B("reisner", "వాళ్ళ ముగింపు? చిన్న యుద్ధంతో ప్రపంచం బాగా చల్లబడటం, చాలా అరుదు అని.",
  "Vaalla mugimpu? Chinna yuddhamtho prapancham baagaa challabadatam, chaalaa arudhu ani.", 5,
  scene=doc("Climate impact of a regional nuclear weapons exchange: An improved assessment based on detailed source calculations",
            "Reisner et al., J. Geophys. Res. Atmos. (2018), OSTI 1422919: " + OSTI, "HIGHLY UNLIKELY",
            ["Lastly, our analysis demonstrates that the probability of significant global cooling from a limited exchange scenario as envisioned in the previous studies is highly unlikely, a conclusion supported by examination of natural analogs, such as large forest fires and volcanic eruptions."],
            "is highly unlikely"), search="File:" + PYRO)
B("nas", "టూ థౌజండ్ ట్వంటీ ఫైవ్‌లో, అమెరికా నేషనల్ అకాడమీస్, ఈ స్టడీలన్నీ కలిపి చదివింది.",
  "Two thousand twenty five lo, America National Academies, ee studylannii kalipi chadhivindhi.", 5, [
    S("a long wooden table covered with open reports and printed climate maps in a quiet library hall", "a panel reads every study",
      "stacks of reports, reading lamps, tall shelves", "wide shot, 28 mm lens", setting="a quiet old library hall with tall wooden shelves", weather="still air indoors",
      light="warm reading lamps", grade="warm brown and amber, documentary look", people="no people visible")], callout="2025")
B("unknown", "వాళ్ళ తీర్పు? తెలియనివి ఇంకా చాలా ఉన్నాయి.", "Vaalla theerpu? Theliyanivi inkaa chaalaa unnaayi.", 5,
  scene=doc("How Would Nuclear War Affect Climate? Scientists Are Divided", "Arms Control Today, October 2025: " + ACA, "TOO MANY UNKNOWNS",
            ["When reviewing the existing literature, the committee concluded that too many uncertainties remained to ascertain how nuclear war scenarios might impact climatic, ecological, and socioeconomic conditions."],
            "too many uncertainties remained"), search="File:" + MOS)
B("agree", "కానీ ఒక్క దాంట్లో అందరూ ఒప్పుకున్నారు. మసి అంత పైకి చేరితే, ప్రపంచం బాగా చల్లబడుతుంది.",
  "Kaani okka dhaantlo andharuu oppukunnaaru. Masi antha paiki cherithe, prapancham baagaa challabaduthundhi.", 5, [P(AUISS)])
B("fight", "గొడవంతా ఒకే ప్రశ్న మీద. ఎంత మసి, ఎంత ఎత్తుకి?", "Godavanthaa oke prashna meedha. Entha masi, entha etthuki?", 5,
  scene=doc("How Would Nuclear War Affect Climate? Scientists Are Divided", "Arms Control Today, October 2025: " + ACA, "THE ONE QUESTION",
            ["The existing literature largely agreed that if large volumes of particulate matter from urban fires reached the upper troposphere and stratosphere, then substantial climatic cooling would occur globally.",
             "Studies conflicted, however, on whether substantial amounts of soot and smoke would be lofted so high."],
            "Studies conflicted, however, on whether substantial amounts of soot and smoke would be lofted so high."), search="File:" + PYRO)
B("nobody", "ఆ జవాబు, ఇప్పటికీ ఎవరికీ పక్కాగా తెలియదు.", "Aa javaabu, ippatikii evarikii pakkaagaa theliyadhu.", 5, [P(CEIL)])

# ================================================================ 7 the real danger
b.look(search="File:" + YED, **FIELD)
B("killer", "యుద్ధం తర్వాత ఎక్కువ మందిని తీసుకెళ్ళేది మంటలా? కాదు అంటోంది ఈ స్టడీ.", "Yuddham tharvaatha ekkuva mandhini theesukellaedhi mantalaa? Kaadhu antondhi ee study.", 6, [P(KONA)])
B("table", "అందులో ఒక టేబుల్ ఉంది. రెండు సంఖ్యలు, పక్కపక్కనే.", "Andhulo oka table undhi. Rendu sankhyalu, pakkapakkane.", 6, [P(RICE)])
B("36cr", "పెద్ద యుద్ధంలో నేరుగా చనిపోయేవాళ్ళు, దాదాపు ముప్పై ఆరు కోట్ల మంది అని వాళ్ళ అంచనా.",
  "Pedda yuddhamlo neerugaa chanipoyevaallu, dhaadhaapu muppai aaru kotla mandhi ani vaalla anchanaa.", 6, [P(MOS)], callout="360 million")
B("534cr", "రెండో సంవత్సరం చివరికి, తిండి దొరకని వాళ్ళు... ఐదు వందల ముప్పై కోట్లకు పైగా.",
  "Rendo samvathsaram chivariki, thindi dhorakani vaallu... Aidhu vandhala muppai kotlaku paigaa.", 6,
  scene=check("TABLE 1, BIGGEST CASE (ESTIMATES)", ("నేరుగా: ~36 కోట్లు", False, 1.0), ("తిండి లేక, 2వ ఏడాది చివరికి: ~534 కోట్లు", False, 3.4)), search="File:" + YED, reveal=True)
B("15x", "అంటే, మంటల కంటే దాదాపు పదిహేను రెట్లు ఎక్కువ మంది ప్రాణాలు, ఆకలిలో.",
  "Ante, mantala kante dhaadhaapu padhihenu retlu ekkuva mandhi praanaalu, aakalilo.", 6, [P(ELU)], callout="~15x")
B("10x", "చిన్న యుద్ధం లెక్కలో కూడా, ఆ తేడా దాదాపు పది రెట్లు.", "Chinna yuddham lekkalo kooda, aa thedaa dhaadhaapu padhi retlu.", 6, [P(KAR)])
B("plate2", "అంటే, అసలు దెబ్బ కొట్టేది మంట కాదు. ఖాళీ కంచం.", "Ante, asalu dhebba kottedhi manta kaadhu. Khaalii kancham.", 6, [
    S("an empty steel plate on a mat beside a brass pot, lit by one clay lamp", "an empty plate", "a clean plate, no food, a lamp flame", "top-down close-up, 50 mm lens", **HOME)], reveal=True)
B("ours", "మరి మన పొలాల సంగతేంటి? ఇక్కడే ఇంకో ట్విస్ట్ ఉంది.", "Mari mana polaala sangathenti? Ikkade inko twist undhi.", 6, [P(YED)])
B("north", "ఒక మధ్యస్థ యుద్ధం లెక్క చూడండి. చల్లని ఉత్తర దేశాల్లో, తిండి ముప్పై నుంచి ఎనభై ఆరు శాతం తగ్గింది.",
  "Oka madhyastha yuddham lekka choodandi. Challani utthara dheshaallo, thindi muppai nunchi enabhai aaru shaatham thaggindhi.", 6, [P(FLOE)], callout="-30% to -86%")
B("equator", "కానీ భూమధ్యరేఖకి దగ్గరగా ఉన్న ఇండియా లాంటి దేశాల్లో, పది శాతం కంటే తక్కువ!",
  "Kaani bhoomadhyarekhaki dhaggaragaa unna India laanti dheshaallo, padhi shaatham kante thakkuva!", 6,
  scene=doc("Global food insecurity and famine ... (Nature Food, 2022)", "Xia et al., Nature Food (2022): " + XIA, "WARM LANDS LOSE LESS",
            ["The nuclear-armed nations in mid- to high latitude regions (China, Russia, United States, France, North Korea and United Kingdom) show calorie reductions from 30% to 86%, and in lower latitudes (India, Pakistan and Israel), the reduction is less than 10%"],
            "in lower latitudes (India, Pakistan and Israel), the reduction is less than 10%"), search="File:" + YED, reveal=True)
B("warm", "వేడి నేల, కొంత కాపాడుతుంది. కానీ ఇది ఇక్కడితో ఆగలేదు.", "Vedi nela, kontha kaapaaduthundhi. Kaani idhi ikkaditho aagaledhu.", 6, [P(GMORN)])
B("export", "ధాన్యం ఎక్కువ అమ్మే ఉత్తర దేశాలే ఎక్కువ దెబ్బ తింటాయి. అవి అమ్మకాలు ఆపేయొచ్చు.",
  "Dhaanyam ekkuva amme utthara dheshaale ekkuva dhebba thintaayi. Avi ammakaalu aapeyochu.", 6, [P(VIZ), P(CARGO, cue="అమ్మకాలు")])
B("import", "అప్పుడు దిగుమతుల మీద బతికే దేశాలకి, తిండి దారే మూసుకుపోతుంది.", "Appudu dhigumathula meedha bathike dheshaalaki, thindi dhaare moosukupothundhi.", 6,
  scene=doc("Nuclear War Would Cause a Global Famine and Kill Billions, Rutgers-Led Study Finds", "Rutgers University, 15 August 2022: " + RUT22, "TRADE STOPS",
            ["Crop declines would be the most severe in the mid-high latitude nations, including major exporting countries such as Russia and the U.S., which could trigger export restrictions and cause severe disruptions in import-dependent countries in Africa and the Middle East."],
            "could trigger export restrictions"), search="File:" + VIZ)
B("alone", "అంటే, ఏ ఒక్క ఊరూ ఒంటరి కాదు. పొగలాగే, ఆకలి కూడా అందరిదీ.", "Ante, ae okka ooruu ontari kaadhu. Pogalaage, aakali kooda andharidhii.", 6, [P(KONA)])
B("why2", "మరి ఈ స్టడీలు ఎందుకు చేశారు? భయపెట్టడానికి కాదు.", "Mari ee studylu endhuku chesaaru? Bhayapettadaaniki kaadhu.", 6, [P(RICE)])
B("robock", "అలన్ రోబక్ అనే సైంటిస్ట్ మాట ఒక్కటే. అలాంటి యుద్ధం, ఎప్పటికీ జరగకూడదు.", "Alan Robock ane scientist maata okkate. Alaanti yuddham, eppatikii jaragakoodadhu.", 6,
  scene=doc("Nuclear War Would Cause a Global Famine and Kill Billions, Rutgers-Led Study Finds", "Rutgers University, 15 August 2022: " + RUT22, "ONE THING",
            ["“The data tell us one thing: We must prevent a nuclear war from ever happening,” said Alan Robock"], "We must prevent a nuclear war from ever happening"),
  search="File:" + YED)
B("80s", "ఎయిటీస్‌లో ఇలాంటి స్టడీలే, ఆయుధాల పోటీ ఆగడానికి ఒక కారణం అయ్యాయని ఆయన చెప్తారు.",
  "Eighties lo ilaanti studyle, aayudhaala poti aagadaaniki oka kaaranam ayyaayani aayana chepthaaru.", 6, [P(ARC)])
B("sunlight", "సత్యం పొలం మీద, మామూలు ఎండ. ఈ కథ ఎప్పటికీ ఊహగానే ఉండాలి.", "Satyam polam meedha, maamoolu enda. Ee katha eppatikii oohagaane undaali.", 6, [
    S("bright clear sunlight over green paddy fields and tall palm trees, a girl in a cotton frock walking on the field bund far away, seen from behind", "an ordinary bright day",
      "shining water between rice rows, blue sky, white clouds", "wide shot, 24 mm lens", hero=True, setting=FIELD["setting"], weather="clear warm morning, light breeze",
      light="bright natural sunlight, steady to the end", grade="fresh natural greens and blue, realistic photograph", people="one small girl far away seen from behind, face not visible",
      **clip("green paddy fields shine under a bright clear sky, palm trees stand still.", "a light breeze moves across the rice in soft waves.",
             "the rice settles, the sun stays bright, the light stays steady to the end.", "locked wide camera, very slow push in", "only the rice leaves sway gently", "birds, light breeze")),
    P(YED, cue="ఊహగానే")])
B("ask", "మీరైతే ఏమంటారు? ఎంత మసి పైకి వెళ్తుందో తెలియకపోయినా, ఆ రిస్క్ తీసుకోవచ్చా?",
  "Meeraithe emantaaru? Entha masi paiki velthundho theliyakapoyinaa, aa risk theesukovachaa?", 6, [P(KAR)])
B("sub", "ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.", "Prapancham dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 6, [P(GMORN)])


# ---- a photo already shown earlier becomes an AI scene of what the line says (writer: no repeated photos; aim 40-50% real)
NIGHT = dict(HOME)
ORBIT = dict(SKY)
REPL = {
    "lift": (SKY, "fine black soot specks rising in a warm column of air above white clouds, seen from high above", "soot lifted by sunlight", "dark specks, bright cloud tops, thin blue air"),
    "aus": (SKY, "a tall brown smoke column rising above a long eucalyptus forest ridge far away, seen from a high hill", "smoke climbing into the sky", "brown-grey smoke, blue hills, no flames visible"),
    "months": (SKY, "a thin brown haze band wrapped around the southern half of the Earth seen from orbit", "the smoke circles the world", "faint brown streak over blue ocean and white clouds"),
    "heat": (FIELD, "an old round wall thermometer hanging on a palm trunk beside a dim paddy field", "the heat goes down", "rusty metal rim, a red needle, grey haze behind"),
    "1.5": (FIELD, "a rice nursery bed of small pale seedlings with yellow leaf tips in cool grey light", "a little cold is enough to hurt", "thin seedlings, muddy water, a bamboo stick"),
    "season": (FIELD, "a short stunted wheat field covered in white frost on a flat northern plain with a wooden barn", "a growing season that is cut short",
               "frosted stalks, grey sky, a lone barn", dict(setting="a flat wheat plain in a cold northern country with a wooden barn", weather="cold still air, frost",
                                                             light="weak grey daylight", grade="cold grey and pale gold, realistic photograph")),
    "nursery": (FIELD, "a farmer's weathered hand touching small weak rice seedlings in a nursery bed", "the seedlings will not grow", "mud on the fingers, pale green shoots, cold water",
                dict(people="only the hand of an older Telugu farmer, no face")),
    "name": (OLD, "green summer grass with a thin layer of snow beside a wooden fence and a stone wall", "snow in the middle of summer", "white snow on green blades, grey sky"),
    "crops": (OLD, "dead brown corn stalks bent by frost in a small New England field", "the crops die", "frost on brown leaves, a wooden fence, grey sky"),
    "onlyone": (SKY, "a wide grey veil of haze high over a quiet dark sea, seen from far above", "one eruption, one year", "grey veil, dark water, thin blue air"),
    "smaller": (LAB, "two printed charts with plain coloured bands side by side on a desk, one much paler than the other", "Tambora was the smaller cold", "papers, a pencil, the lamp light"),
    "year2": (FIELD, "an old farmer cutting a thin poor rice harvest with a sickle, seen from behind", "the second year, only what the field gives",
              "thin short stalks, a small bundle, grey light", dict(people="a Telugu farmer in his fifties in a white cotton shirt and lungi, seen from behind, face not visible")),
    "7pc": (STORE, "an old iron weighing scale in a village grain shop with a small heap of rice on one pan", "a little less food in the world", "brass weights, jute sacks behind, dust"),
    "90pc": (STORE, "a huge grain warehouse almost empty, only three jute sacks left on the bare floor", "the food is almost gone", "empty floor, high tin roof, grey light from windows"),
    "75pc": (FIELD, "empty wooden vegetable stalls in a small town market street at dusk, no people", "a market with nothing to sell", "bare tables, folded tarps, haze in the air",
             dict(setting="a small town market street in coastal Andhra Pradesh with tiled roofs and wooden stalls")),
    "today": (STORE, "a ration shop counter with a steel scale, a few rice sacks and a closed shutter half down", "hunger exists even today", "steel scale, jute sacks, plain walls"),
    "cows": (FIELD, "two village cows eating dry straw in a thatched cattle shed", "the food we give to animals", "dry straw, a wooden post, soft grey light",
             dict(setting="a thatched cattle shed in a Godavari delta village")),
    "lia": (SEA, "a wide frozen bay with flat white sea ice up to a low grey coast", "a new little ice age", "ice plates, dark cracks, low mist"),
    "seafam": (SEA, "a calm dark grey sea surface with no birds and no boats under a grey sky", "a famine in the sea", "flat dark water, faint mist, no life"),
    "25oz": (ORBIT, "the thin blue band of air at the curved edge of the Earth, very faint and thin", "the shield grows thin", "a faint blue line, clouds below, black space"),
    "wait": (ORBIT, "a dark grey veil of smoke high over bright clouds blocking the sunlight, seen from orbit", "the smoke blocks the rays at first", "dark veil, dim clouds, the sun as a small dot"),
    "block": (ORBIT, "the dark haze veil thinning over the clouds and bright sunlight starting to pass through", "when the smoke goes, the rays come", "thinning haze, brighter clouds"),
    "8y": (FIELD, "harsh bright sunlight over a dry cracked field with a straw hat hanging on a stick", "years later the sun is too strong", "cracked earth, a faded hat, white sky",
           dict(light="harsh bright white sunlight, hard shadows", weather="dry hot still air", grade="bleached pale colours, realistic photograph")),
    "sunback": (FIELD, "a Telugu farmer shading his eyes under a harsh white sun at the edge of a paddy field, seen from behind", "the sun that comes back is a danger",
                "white sky, dry bund, a towel over his head", dict(light="harsh bright white sunlight", people="a Telugu farmer in his fifties in a white cotton shirt and lungi, seen from behind, face not visible")),
    "models": (LAB, "a computer screen showing a plain globe with soft grey and blue bands, a scientist's hand on the mouse", "everything here is a computer model", "the screen glow, a coffee cup, papers"),
    "fire": (LAB, "a row of screens showing a plain grey smoke plume rising in a simulation, dark room", "they simulated the fire from start to end", "grey swirling plume, no flames, no text"),
    "washed": (FIELD, "heavy rain falling from dark low clouds over a wide flat plain, washing grey haze out of the air", "the rain washes the soot down", "rain streaks, dark clouds, wet fields",
               dict(weather="heavy rain", light="dim grey storm light")),
    "nowinter": (FIELD, "ordinary green paddy fields and palm trees under a normal cloudy sky", "in their model no winter came", "green rice, palm trees, soft clouds",
                 dict(light="normal soft daylight", weather="mild cloudy day")),
    "_unused_direct": (LAB, "a scientist's desk with an open notebook and a closed laptop, rain on the window", "the direct harm can't be downplayed", "a pen on the notebook, lamp light"),
    "agree": (ORBIT, "the Earth from orbit with a thick dark veil high above the northern clouds", "if the soot goes high, the world cools", "dark veil, dimmed clouds, thin blue edge"),
    "nobody": (LAB, "an empty office chair at a desk with two open reports and a lamp still on", "nobody knows yet", "two reports, a cold cup of tea, rain on the window"),
    "killer": (FIELD, "a farmer standing alone at the edge of an empty field at dusk, seen from behind", "what is the real danger?", "bare field, palm trees, dim dusk light",
               dict(people="a Telugu farmer in his fifties in a white cotton shirt and lungi, seen from behind, face not visible")),
    "table": (LAB, "a printed table on a desk under a lamp, its numbers blurred and unreadable, a pencil beside it", "two numbers side by side", "blurred columns, a red pencil mark"),
    "36cr": (FIELD, "an empty city street at dawn under thin grey haze, closed shops, no people", "the first count", "closed shutters, a quiet road, haze",
             dict(setting="an ordinary Indian city street with closed shops and power lines")),
    "15x": (STORE, "a big empty steel grain bin with only a few grains of rice at the bottom", "hunger takes far more", "bare steel, a few grains, a small light"),
    "10x": (STORE, "a village granary room with half-empty jute sacks slumped against the wall", "even the small case", "slumped sacks, a broom, dust in the air"),
    "ours": (FIELD, "green paddy fields with tall palm trees under a dim grey sky", "and our fields?", "rice rows, a canal, palm trunks"),
    "north": (SEA, "a snow-covered wheat field beside a frozen grey coast with a wooden barn", "the cold north loses most", "snow on the stalks, a frozen shore",
              dict(setting="a cold northern farm by a frozen sea")),
    "warm": (FIELD, "warm light on young rice plants in a Godavari field", "warm land holds on", "green rice, a little warmth in the light", dict(light="soft warm daylight through thin haze")),
    "alone": (FIELD, "a narrow village road between paddy fields and palm trees under a hazy sky, a bicycle leaning on a post", "no village is alone", "dusty road, palm trees, haze"),
    "why2": (LAB, "a desk at night with stacks of climate papers and a desk lamp", "why did they do these studies?", "papers, a lamp, a pencil"),
    "80s": (LAB, "old 1980s computer printouts and paper climate maps on a desk with a green-screen monitor", "studies from the 1980s", "folded printouts, paper maps, a desk lamp"),
    "ask": (FIELD, "a young girl in a cotton frock looking at the sunrise over paddy fields, seen from behind", "what would you choose?", "golden sunrise, palm trees, water in the field",
            dict(light="soft golden sunrise light", weather="clear calm morning", people="a girl of about twelve in a simple cotton frock seen from behind, face not visible")),
    "sub": (FIELD, "sunrise over the wide Godavari river with a small wooden boat", "the start of a new day", "golden water, a far shore, a small boat",
            dict(setting="the wide Godavari river in Andhra Pradesh at sunrise", light="soft golden sunrise light", weather="clear calm morning")),
    "sunlight": None,
    "ice": None,
    "export": None,
    "15deg": None,
}
seen = set()
for key, idx in list(b.keys.items()):
    pass
for i, bt in enumerate(b.beats):
    key = next(k for k, v in b.keys.items() if v == i)
    new = []
    for sh in bt.get("shots", []):
        q = sh.get("search") if not sh.get("still") and not sh.get("footage") else None
        if q and q in seen:
            if key not in REPL:
                raise SystemExit(f"repeated photo in beat {key}: {q}")
            if REPL[key] is None:
                continue
            look, subj, mom, det, *extra = REPL[key]
            new.append(b.ai(subj, mom, det, **{**look, **(extra[0] if extra else {})}))
            continue
        if q:
            seen.add(q)
        new.append(sh)
    if "shots" in bt:
        bt["shots"] = new


# ---- second shots: other close-ups of photos already looked at (writer: a photo may give several close-ups, '#NN')
for key, name in [("satyam", YED + "#25"), ("lakshmi", FRESH + "#20"), ("lift", AUSAT + "#30"), ("cities", AUNZ + "#40"), ("small", ARC + "#30"),
                  ("70", KAR + "#30"), ("nursery", ELU + "#35"), ("1816", TPAN + "#20"), ("year1", SVAL + "#25"), ("boat", KKD + "#30"),
                  ("seafam", HOKK + "#30"), ("killer", KONA + "#30"), ("ours", YED + "#45"), ("sunlight", GMORN + "#30"), ("sub", GMORN + "#50")]:
    b.add(key, P(name))

# chapters (writer: 5-7 chapters, each under 3 min): the hook and the smoke share one; food and the sea get one each
for i, bt in enumerate(b.beats):
    c = bt["chapter"]
    bt["chapter"] = {0: 0, 1: 0, 2: 1, 3: 2, 4: 4 if i >= b.keys["slow"] else 3, 5: 5, 6: 6}[c]

K = b.keys
claims = [
    C("Xia et al. (Nature Food, 2022) used climate, crop and fishery models for six soot scenarios and estimated the food left in each nation after stored food is eaten.",
      "proof notwar", "fact", [XIA, RUT22], "Here, we use climate, crop and fishery models to estimate the impacts arising from six scenarios of stratospheric soot injection"),
    C("Firestorms in burning cities would put soot (black carbon) into the upper atmosphere, where sunlight heats it and lifts it higher.",
      "smoke soot lift", "fact", [XIA, COUPE], "In a nuclear war, bombs targeted on cities and industrial areas would start firestorms, injecting large amounts of soot into the upper atmosphere, which would spread globally and rapidly cool the planet"),
    C("Smoke lofted above the weather can linger for months to years and block sunlight.", "stay", "fact", [RUTNW, ACA], "where it could linger for months to years and block sunlight"),
    C("The term nuclear winter comes from the 1983 Science paper by Turco, Toon, Ackerman, Pollack and Sagan; scientists in the early 1980s first modelled it.",
      "word winter", "fact", [XIA, ACA], "Turco, R. P., Toon, O. B., Ackerman, T. P., Pollack, J. B. & Sagan, C. Nuclear winter: global consequences of multiple nuclear explosions. Science 222 , 1283–1292 (1983)."),
    C("The 2019-20 Australian bushfire smoke rose into the stratosphere; within two weeks its top reached 25 km, the highest wildfire plume CALIPSO tracked, lifted by sunlight heating the soot.",
      "aus 25km sun", "fact", [NASA, XIA], "Within two weeks, the top of the plume had risen as high as 25 kilometers"),
    C("That smoke went around the world and lasted for months, which the Xia team says adds confidence to their simulations.", "months confid", "fact", [XIA, NASA],
      "The smoke was transported around the world and lasted for many months. This adds confidence to our simulations"),
    C("In the large-war model the soot covered almost the whole Northern Hemisphere within a week and reached the Southern Hemisphere in two weeks.", "week south", "fact", [COUPE, LSU],
      "After a week, soot can be found throughout most of the Northern Hemisphere (NH), and after 2 weeks it drifts into the Southern Hemisphere."),
    C("Cheryl Harrison (LSU): once the smoke is in the upper atmosphere it spreads globally and affects everyone.", "every", "fact", [LSU, RUTOC],
      "Once the smoke is released into the upper atmosphere, it spreads globally and affects everyone."),
    C("In the large-war scenario sunlight was cut by 70% and global surface temperature fell about 7 °C in the first months, a larger change than the last Ice Age.",
      "70 7deg bigger", "fact", [RUTOC, LSU], "shortwave radiation from the Sun was reduced by 70 percent and the global average surface temperature declined by 7 degrees Celsius (12 degrees Fahrenheit) in the first months"),
    C("During the last Ice Age, 20,000 years ago, the Earth was about 5 °C cooler than today.", "iceage", "fact", [XIA, LSU],
      "For comparison, during the last Ice Age 20,000 years ago, global average surface temperatures were about 5 °C cooler than present."),
    C("Over crop regions the largest cooling ranges from 1.5 °C (smallest case) to 14.8 °C (largest), peaking within 1-2 years and lasting more than 10 years.",
      "15deg 1.5 decade", "fact", [XIA, RUT22], "the maximum average 2 m air temperature reductions range from 1.5 °C (5 Tg soot injection) to 14.8 °C (150 Tg soot injection), peaking within 1–2 years after the war, with temperature reduction lasting for more than 10 years"),
    C("The cooling also cuts rain over summer monsoon regions; the water cycle becomes far less active.", "rain monsoon gone", "fact", [XIA, COUPE],
      "The cooling also reduces precipitation over summer monsoon regions."),
    C("In the large-war model the growing season fell by nearly 90% in some areas (100 days to 10 days is our picture of 90%).", "season 100days", "fact", [RUTNW, COUPE, SD19],
      "with the growing season slashed by nearly 90 percent in some areas"),
    C("Mount Tambora erupted from April 1815, the largest volcanic explosion in recorded history; its fine particles reached the stratosphere and spread worldwide.",
      "tambora largest ash", "fact", [UCART, JST, XIA], "Over the following four months the volcano exploded - the largest volcanic explosion in recorded history."),
    C("1816 became the Year Without a Summer in Europe and North America; New England called it Eighteen-hundred-and-Froze-to-Death.", "1816 name froze", "fact", [JST, UCART],
      "The following year, 1816, was known as “Eighteen-hundred-and-Froze-to-Death” in the U.S. New England colonies."),
    C("Crops were killed by frost or lack of sun, food prices rose; farmers sold livestock they could not feed; oats grew dear and travel cost more.", "crops cattle oats", "fact", [UCART, XIA],
      "crop failures forced farmers to sell their livestock because they could not feed them"),
    C("The expensive oats may have been one of the reasons Karl Drais invented a horse-free running machine, the first form of the bicycle.", "bike", "disputed", [UCART, JST],
      "This may have been one of the factors that inspired a German man named Karl Drais to invent a way to get around without a horse: the bicycle."),
    C("Mary Shelley, eighteen, began Frankenstein in that gloomy summer of 1816 at Lake Geneva.", "shelley", "fact", [JST, UCART],
      "House-bound in miserable weather on the shores of Lake Geneva, Switzerland, eighteen-year-old Mary Shelley told a horror story that became the genesis of Frankenstein"),
    C("Big volcanic clouds last about a year; the soot declines gradually over a decade.", "decade2 onlyone", "fact", [COUPE, XIA], "produce clouds with lifetimes of about 1 year"),
    C("Tambora's cooling was smaller than in any of the war scenarios.", "smaller", "fact", [XIA, UCART], "Even though the temperature changes were smaller than modelled in any of the nuclear war scenarios here"),
    C("The study assumes all stored food is eaten in Year 1 and looks at Year 2.", "year1 stored year2", "fact", [XIA, RUT22],
      "Our scenarios assume that all stored food is consumed in Year 1 and we present analysis of the remaining food in Year 2."),
    C("The crops modelled were maize, rice, spring wheat and soybean.", "four", "fact", [RUT22, XIA], "productivity of major crops (maize, rice, spring wheat and soybean)"),
    C("Smallest case: global calories fell 7% within five years, more than any anomaly in FAO records since 1961.", "7pc only7 record", "fact", [RUT22, XIA],
      "Even a 7 percent global decline in crop yield would exceed the largest anomaly ever recorded since the beginning of Food and Agricultural Organization observational records in 1961."),
    C("Largest case: global calorie production fell about 90% three to four years after; more than 75% of the planet starving within two years.", "90pc mudda 75pc", "fact", [RUT22, XIA],
      "In the largest war scenario tested – a full-scale U.S.-Russia nuclear conflict – global average caloric production decreased by about 90 percent three to four years after the fighting."),
    C("In 2020, 720-811 million people were undernourished although enough food was produced, so post-war food distribution would likely be unequal.", "today unequal", "fact", [XIA, RUT22],
      "In 2020, 720 million–811 million people suffered from undernutrition worldwide 30 , despite food production being more than sufficient to nourish a larger world population."),
    C("After Tambora the famines in Europe and Asia killed more than the blast itself (70,000-100,000 dead in the Indonesian Archipelago).", "famine", "fact", [JST, XIA],
      "Resulting famines in Europe and Asia had a toll that surpassed the lives lost to the blast’s local effects"),
    C("A regional war would cut global column ozone by 25% with a 12-year recovery.", "25oz", "fact", [RUTOZ, XIA], "For a regional nuclear war, the global column ozone would be reduced by 25 percent with recovery taking 12 years."),
    C("Feeding livestock grain to people or cutting food waste would help little in the large cases.", "cows minimal", "fact", [XIA, RUT22],
      "Adaptation measures such as food waste reduction would have limited impact on increasing available calories."),
    C("The ocean cools more slowly than land because of its heat capacity, but does not return to its pre-war state when the smoke clears; recovery takes decades, parts hundreds of years.",
      "slow noreturn", "fact", [RUTOC, XIA, LSU], "Instead, the ocean takes many decades to return to normal, and some parts of the ocean would likely stay in the new state for hundreds of years or longer."),
    C("Arctic sea ice would grow by about 10 million km2, over 50% more area; ports such as Copenhagen would be blocked; the authors call it a Nuclear Little Ice Age lasting thousands of years.",
      "ice half ports lia 1000y", "fact", [RUTOC, LSU, UCAROC], "Arctic Sea ice expanded by 10 million square kilometers (4 million square miles), covering over 50 percent more area"),
    C("Loss of light and cold would kill marine algae, the base of the food web; fish stocks fall about 20% in the first decade.", "algae seafam 20pc", "fact", [LSU, RUTOC, WISC],
      "deplete fish stocks by about 20 percent in the first decade after war"),
    C("Large war: ozone falls up to 75% globally and 65% in the tropics; strong UV starts after about 8 years (large war) or within a year (small war), because the smoke first blocks it; UV raises cancer and cataracts.",
      "ozone umbr 75oz wait block 8y uv", "fact", [RUTOZ, XIA], "For a global nuclear war, heating in the stratosphere and other factors would cause a 15 year-long reduction in the ozone column, with a peak loss of 75 percent globally and 65 percent in the tropics."),
    C("Los Alamos scientists (Reisner et al. 2018) simulated the firestorm and found most black carbon stays below about 12 km, is washed out, and no simulation produced a nuclear winter.",
      "lanl fire low washed nowinter", "disputed", [OSTI, ACA], "None of the simulations produced a nuclear winter effect."),
    C("The Los Alamos team concluded that significant global cooling from a limited exchange is highly unlikely.", "reisner", "disputed", [OSTI, ACA],
      "the probability of significant global cooling from a limited exchange scenario as envisioned in the previous studies is highly unlikely"),
    C("The US National Academies' 2025 report found too many uncertainties; studies agree that soot lofted high would cool the world but conflict on whether it gets that high.",
      "nas unknown agree fight nobody", "disputed", [ACA, OSTI], "Studies conflicted, however, on whether substantial amounts of soot and smoke would be lofted so high."),
    C("Table 1 (largest case): about 360 million direct deaths and about 5.34 billion without food by the end of Year 2 (about 15 times more; our arithmetic); smallest case 27 million and 255 million (about 10 times).",
      "36cr 534cr 15x 10x plate2", "fact", [XIAT, XIA, RUT22], "150 4,400 100 360,000,000 5,341,000,000"),
    C("In a mid-size case, mid- and high-latitude nations lose 30-86% of calories, lower-latitude ones such as India less than 10%.", "north equator warm", "fact", [XIA, RUT22],
      "in lower latitudes (India, Pakistan and Israel), the reduction is less than 10%"),
    C("Crop losses would be worst in big grain exporters, which could stop exports and cut off import-dependent countries.", "export import alone", "fact", [RUT22, XIA],
      "which could trigger export restrictions and cause severe disruptions in import-dependent countries in Africa and the Middle East"),
    C("Alan Robock: the data tell us we must prevent a nuclear war from ever happening; he says such studies helped end the arms race of the 1980s.", "robock 80s", "fact", [RUT22, LSU, ROB],
      "World leaders have used our studies previously as an impetus to end the nuclear arms race in the 1980s"),
]

for _bt in b.beats:
    if len(_bt["search"]) > 80:
        _bt["search"] = {"File:" + KONA: "File:" + YED, "File:" + AUNZ: "File:" + AUJ4}.get(_bt["search"], "File:" + YED)
b.write("after-world-war-3", {
    "topic": "After World War 3: the climate and food studies (nuclear winter, Nature Food 2022)",
    "category": "whatif", "pick_of": "2026-12-29:after-world-war-3",
    "angle": "The owner's pick, told only AFTER the war: an imagined Konaseema farmer family lives through week 1, the first months, year 2 and year 10 while every consequence comes from the "
             "climate and food studies; Tambora 1816 as the small real version; the Los Alamos and National Academies doubts told fairly; the true twist that hunger, not fire, is the big killer "
             "and that warm countries lose less yet trade stops. No country blamed, no leaders, nothing on weapons, no prediction.",
    "title": "మూడో ప్రపంచ యుద్ధం తర్వాత భూమి ఎలా ఉంటుంది?! | What Happens After World War 3 Telugu",
    "title_b": "జూన్‌లో మంచు, మధ్యాహ్నం చీకటి? | World War 3 Explained in Telugu",
    "search_te": "మూడో ప్రపంచ యుద్ధం తర్వాత, న్యూక్లియర్ వింటర్",
    "thumbnail_text": "యుద్ధం తర్వాత|భూమి ఏమవుతుంది?",
    "thumbnail_visual": "green Godavari paddy fields and palm trees at noon under a dim small orange sun in grey haze; one clear mystery detail: white frost on the green rice leaves",
    "thumbnail_badge": "సైన్స్ లెక్కలు",
    "thumbnail_variants": [{"text": "ఐస్ ఏజ్ కంటే|పెద్ద చలి?", "visual": "flat sea ice spreading over a grey northern sea"},
                           {"text": "మంటలు కాదు|అసలు ప్రమాదం?", "visual": "an empty steel plate beside a clay lamp on a mat"}],
    "thumbnail_design": {
        "subject": "close-up photograph of one green rice plant whose leaf tips are covered in white frost crystals, the whole plant inside the frame with empty space on every side, "
                   "plain dark grey background with nothing else in it, ordinary soft grey daylight",
        "subject_style": "photo",
        "scene": "real photograph of wide green paddy fields with tall palm trees in the Godavari delta at noon, a small pale orange sun behind thin grey haze, calm grey sky on the right, "
                 "wide angle, natural muted colours",
        "big": [["AFTER ", "white"], ["WW3", "yellow"]], "label": "WW3 తర్వాత భూమి?", "tag": "NATURE FOOD  |  2022 STUDY",
        "chips": [["7°C", "COLDER IN MONTHS"], ["90%", "LESS FOOD"]],
        "photos": [{"search": "File:" + AUISS, "title_has": "Australian bushfires as viewed from the ISS", "caption": "REAL: SMOKE FROM SPACE"},
                   {"search": "File:" + TAMB, "title_has": "Mount Tambora Volcano", "caption": "REAL: TAMBORA VOLCANO"}]},
    "description": [
        "మూడో ప్రపంచ యుద్ధం తర్వాత భూమి ఎలా ఉంటుంది? ఇది ఒక ఊహ మాత్రమే: యుద్ధం గురించి కాదు, ఆ తర్వాత వచ్చే చలి, చీకటి, ఆకలి గురించి. కోనసీమలో ఒక రైతు కుటుంబం కళ్ళతో, మొదటి వారం నుంచి పదేళ్ల దాకా.",
        "నేచర్ ఫుడ్ స్టడీ, రట్జర్స్, ఎల్ ఎస్ యు సైంటిస్ట్‌ల లెక్కలు, టంబోరా అగ్నిపర్వతం తర్వాత వేసవి లేని సంవత్సరం, ఆస్ట్రేలియా పొగ, లాస్ అలమోస్ ల్యాబ్ వ్యతిరేక వాదన, నేషనల్ అకాడమీస్ తీర్పు: అన్నీ ఆధారాలతో.",
        "What happens after World War 3, explained in Telugu, only from the climate and food studies: soot from burning cities rising into the stratosphere (Xia et al., Nature Food 2022; Coupe et al. 2019), "
        "up to 7 °C of cooling in the first months, weaker monsoons, the Year Without a Summer after Tambora (1815-16), global calories down 7% to 90%, Arctic sea ice up 10 million km² "
        "(Harrison et al. 2022), ozone loss (Bardeen et al. 2021), and the other side: Los Alamos found no nuclear winter (Reisner et al. 2018) and the US National Academies (2025) found too many unknowns. "
        "An imagined situation, no prediction. Main sources: Nature Food; Rutgers University; Louisiana State University; JGR Atmospheres; OSTI; NASA Earth Observatory; UCAR."],
    "tags": ["what happens after world war 3", "world war 3 telugu", "world war 3 explained in telugu", "nuclear winter", "nuclear winter telugu", "what if telugu", "after world war 3",
             "year without a summer", "mount tambora", "nature food study", "food crisis telugu", "ozone layer telugu", "science telugu", "telugu documentary", "telugu facts"],
    "chapters": ["మధ్యాహ్నం చీకటి", "జూన్‌లో చలి", "వేసవి లేని సంవత్సరం", "రెండో ఏడాది: కంచం", "సముద్రం, ఓజోన్", "సైంటిస్ట్‌లే ఒప్పుకోరు", "అసలు ప్రమాదం"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Xia et al. 2022, Global food insecurity and famine ... nuclear war soot injection - Nature Food", XIA), ("Rutgers University: Nuclear war would cause a global famine (2022)", RUT22),
        ("Rutgers University: Nuclear war would rewire the oceans (2022)", RUTOC), ("Rutgers University: Nuclear war's smoke, ozone and UV (2021)", RUTOZ),
        ("Louisiana State University: How nuclear war would affect Earth today (2022)", LSU), ("Coupe et al. 2019, Nuclear winter responses (JGR Atmospheres) - Rutgers copy", COUPE), ("Rutgers University: Nuclear winter would threaten nearly everyone (2019)", RUTNW),
        ("Reisner et al. 2018, Climate impact of a regional exchange - OSTI", OSTI), ("Arms Control Today: Scientists are divided (2025)", ACA),
        ("NASA Earth Observatory: Australian smoke plume sets records (2020)", NASA), ("UCAR: Mount Tambora and the Year Without a Summer", UCART),
        ("JSTOR Daily: Tambora felt around the world", JST), ("UCAR News: impact of nuclear war on oceans", UCAROC)]],
    "comment": "తెలియని రిస్క్ అయినా, దాన్ని తీసుకోవచ్చా? లేక అలాంటి యుద్ధం ఎప్పటికీ రాకూడదా? మీ మాట కామెంట్‌లో రాయండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["aus"], "to": K["cities"], "title": "అడవి మంటల పొగ పాతిక కిలోమీటర్ల ఎత్తుకి! | Australia Smoke Telugu",
         "comment": "అడవి పొగే అంత పైకి వెళ్తే, నగరాల పొగ ఏమవుతుందని మీ ఊహ?"},
        {"from": K["tambora"], "to": K["famine"], "title": "వేసవి రాని సంవత్సరం! | Year Without a Summer Telugu",
         "comment": "ఒక్క అగ్నిపర్వతం ప్రపంచాన్ని ఇంతగా మార్చగలదని మీకు తెలుసా?"},
        {"from": K["ozone"], "to": K["sunback"], "title": "ఎండ వస్తే సంతోషమా? ఓజోన్ ట్విస్ట్! | Ozone Layer Telugu",
         "comment": "చీకటి కంటే ఎండే ప్రమాదం అవుతుందని మీరు ఊహించారా?"},
        {"from": K["killer"], "to": K["ours"], "title": "యుద్ధం తర్వాత అసలు ప్రమాదం మంటలు కాదు! | World War 3 Telugu",
         "comment": "అసలు దెబ్బ ఆకలి అని మీకు ముందే అనిపించిందా?"}],
    "more_shorts": [
        {"from": K["70"], "to": K["bigger"], "title": "ఐస్ ఏజ్ కంటే పెద్ద చలి, కొన్ని వారాల్లో? | Nuclear Winter Telugu", "comment": "ఏడు డిగ్రీలు అంటే ఇంత పెద్ద తేడా అని మీకు తెలుసా?"},
        {"from": K["year2"], "to": K["mudda"], "title": "రెండో సంవత్సరం, పది ముద్దలకు ఒక్క ముద్ద? | Food Crisis Telugu", "comment": "ఇలాంటప్పుడు మన ఊళ్లు ఎలా తట్టుకుంటాయి?"},
        {"from": K["ice"], "to": K["1000y"], "title": "వేల ఏళ్లు ఉండే కొత్త మంచు! | Nuclear Little Ice Age Telugu", "comment": "ఓడలు కదలకపోతే, మన దగ్గరికి ఏవేవి రావు?"},
        {"from": K["lanl"], "to": K["reisner"], "title": "న్యూక్లియర్ వింటర్ రాదా? రెండో వాదన! | Nuclear Winter Debate Telugu", "comment": "ఏ టీమ్ లెక్క నిజమని మీకు అనిపిస్తోంది?"},
        {"from": K["north"], "to": K["alone"], "title": "చల్లని దేశాలకే ఎక్కువ దెబ్బ, మరి మనం? | World War 3 Food Telugu", "comment": "మన పొలాలు బతికినా, మనం సేఫ్ అంటారా?"}],
})
