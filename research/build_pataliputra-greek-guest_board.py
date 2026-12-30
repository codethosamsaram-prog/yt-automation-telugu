"""Builds boards/queue/pataliputra-greek-guest.json (the owner's pick 2026-12-29:pataliputra-greek-guest, history, 2026-12-30).

    python3.13 research/build_pataliputra-greek-guest_board.py

ANGLE: 1876, Patna: men digging a tank strike a row of buried timber beams. More than two thousand years earlier a Greek
envoy, Megasthenes, had written that Chandragupta Maurya's capital was ringed by a wooden wall. What he saw (the wall, the
six city boards, births and deaths written down, rare thefts, the king's day), what he only heard (gold-digging ants,
men with ears to sleep in), and what the spade found (Waddell's beams 1892, Spooner's polished pillars at Kumrahar 1912-13).
His book is lost: we have it only as later writers quoted it, and the video says so (owner's note).
Complete on its own (one of three separate ancient-India stories the owner asked for): never "Part 1".

Every source was opened on 2026-12-30:
  McCrindle 1877 (Megasthenes' fragments + Arrian's Indika, archive.org), Strabo's Geography vol. I and III (Hamilton
  translation, Project Gutenberg), Waddell's 1903 report on the excavations at Pataliputra (archive.org), the ASI Annual
  Report 1912-13 (Spooner, archive.org), The Hindu (Aakar Patel on the Indika, 2020), Drishti IAS on the Kumrahar hall
  (Dec 2024), Ganguli's Mahabharata Sabha Parva (Project Gutenberg).
  Not reachable from this session: Britannica, worldhistory.org, LacusCurtius (penelope.uchicago.edu: TLS failure),
  ThePrint, Times of India, sacred-texts.com. None of them is cited.
Left out: kilometre conversions of the stadion (no opened source gives one), the 1895 capital's find story, Xuanzang.
No AI likeness of any real person: Megasthenes, Chandragupta and the excavators are only roles, seen from behind.
"""
import sys

from board_dsl import Board, doc, check, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="real person's face, text, letters, logos, watermark, cartoon look, gore, modern buildings, cars, phones, wires, "
                "plastic, glowing magic light, Greek marble temples, Buddha statues")
S, B, C = b.ai, b.beat, b.claim


def P(name, cue=""):
    """One exact, looked-at Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


# ---------------------------------------------------------------- sources (all opened 2026-12-30)
MCC = "https://archive.org/details/ancientindiaasd02mccrgoog"        # McCrindle 1877, Megasthenes + Arrian
STR3 = "https://www.gutenberg.org/files/44886/44886-h/44886-h.htm"   # Strabo, Geography vol. III (Book XV), Hamilton
STR1 = "https://www.gutenberg.org/files/44884/44884-h/44884-h.htm"   # Strabo, Geography vol. I (Book II)
WAD = "https://archive.org/details/reportonexcavat01waddgoog"         # L. A. Waddell, Report on the excavations at Pataliputra, 1903
ASI = "https://archive.org/details/in.ernet.dli.2015.208869"          # ASI Annual Report 1912-13 (Spooner, Kumrahar)
HINDU = "https://www.thehindu.com/books/hercules-lived-here-megastheness-indika/article32292473.ece"
DRISHTI = "https://www.drishtiias.com/daily-updates/daily-news-analysis/80-pillar-assembly-hall-of-kumhrar-and-mauryan-architecture"
MBH = "https://www.gutenberg.org/cache/epub/15474/pg15474.txt"        # Ganguli, Mahabharata vol. 1 (Sabha Parva)

# ---------------------------------------------------------------- photos (looked at on contact sheets)
KUM_POND, KUM_BITS, KUM_SHED, KUM_BITS2 = ("Kumhrar - Patna (9).jpg", "Kumhrar - Patna (5).jpg", "Kumhrar - Patna (1).jpg",
                                          "Kumhrar - Patna (4).jpg")
KUM_HALL, KUM_TREE, KUM_POND2 = "Kumhrar - Patna (13).jpg", "Kumhrar - Patna (11).jpg", "Kumhrar - Patna (10).jpg"
SEL = "Silver Drachma of Seleucus I Nicator, Ecbatana, 295 BCE–280 BCE. 1944.100.73481 (Obverse and reverse).jpg"
DH1, DH2, DH3 = ("Ashoka Rock Edicts, Pillars of Ashoka, Dhauli, Bhubaneswar, Odisha, India (2016).jpg", "Rock edicts of Ashoka at Dhauli.jpg",
                 "Ashoka rock edicts at the foothill of Dhauligiri - 1.jpg")
CAP, CAP2 = "Pataliputra capital, Bihar Museum, Patna, 3rd century BCE.jpg", "Pataliputra capital (volume).jpg"

# ---------------------------------------------------------------- looks
PIT = dict(setting="a wide muddy pit being dug for a water tank in 1876 Patna, Bihar, wet brown earth walls, bamboo baskets, "
                   "low brick houses with tiled roofs far behind", weather="cool misty winter morning",
           light="pale soft morning light", grade="faded warm sepia archival photograph look, soft grain",
           people="Indian labourers of the 1870s in white dhotis and head cloths, seen small and from behind, faces not visible")
CITY = dict(setting="the ancient Mauryan city of Pataliputra around 300 BCE on the bank of the wide Ganga river in Bihar, a tall "
                    "wall of upright dark sal-wood logs, wooden towers, thatched and timber houses behind",
            weather="warm dry haze over the river", light="warm late-afternoon sun from the side",
            grade="natural muted documentary colours, soft film grain, realistic photograph",
            people="Indian townspeople around 300 BCE in plain cotton dhotis and draped cotton saris, seen small or from behind, faces not visible")
GREEK = dict(setting="a plain Hellenistic Greek house around 300 BCE, whitewashed walls, a wooden table, clay oil lamps",
             weather="still air indoors", light="one warm clay oil lamp, deep shadows",
             grade="warm amber and brown, realistic historical photograph look",
             people="a Greek man in his forties in a plain white wool cloak, seen only from behind, face not visible")
COURT = dict(setting="a Mauryan royal hall around 300 BCE, rows of smooth polished sandstone pillars, a wooden ceiling, woven mats",
             weather="still air indoors", light="warm daylight through tall wooden doors, dust in the air",
             grade="natural warm colours, realistic historical photograph look",
             people="courtiers in cotton dhotis and shawls, seen small and from behind, faces not visible")
MARKET = dict(setting="a busy market street inside Mauryan Pataliputra around 300 BCE, timber shop fronts, clay pots, cloth bales, brass scales",
              weather="warm dry morning", light="bright morning sun and soft shade under thatch",
              grade="natural muted documentary colours, realistic photograph",
              people="Indian traders and buyers around 300 BCE in cotton dhotis and saris, seen from behind or small, faces not visible")
DIG = dict(setting="a 1912 archaeological excavation trench at Kumrahar near Patna, Bihar, straight earth walls, wooden ladders, baskets",
           weather="dry winter afternoon", light="low soft winter sun", grade="faded black-and-white early 1900s photograph look, soft grain",
           people="Indian workers in dhotis and one excavator in a pith helmet, all seen from behind, faces not visible")

# ================================================================ 0 HOOK
b.look(search="File:" + KUM_BITS, **PIT)
B("tank", "పాట్నాలో చెరువు తవ్వుతుంటే, పార ఒక చెక్కకి తగిలింది. ఎయిటీన్ సెవెంటీ సిక్స్.",
  "Patnalo cheruvu thavvuthunte, paara oka chekkaki thagilindhi. Eighteen seventy six.", 0, [
    S("the dark top of a thick old wooden beam showing in the wet mud at the bottom of a pit, an iron spade resting against it",
      "the spade has just struck buried wood", "black wet wood grain, brown mud, small pools of water, a bamboo basket",
      "low close shot, 35 mm lens", hero=True, frm="still", label="PATNA, 1876", clip=(
          "an iron spade rests against the dark top of a buried wooden beam in wet mud.",
          "muddy water seeps slowly around the wood.",
          "the water keeps seeping, nothing else moves, the light stays steady to the end.",
          "locked camera, very slow push in", "gentle seeping water, no splashes", "quiet dripping water"))])
B("beams", "పన్నెండు అడుగుల లోతులో, వరసగా నిలబెట్టిన మందపాటి దుంగలు. ఒకటి కాదు, ఒక వరస.",
  "Pannendu adugula lothulo, varasagaa nilabettina mandhapaati dhungalu. Okati kaadhu, oka varasa.", 0, [
    S("a long straight row of thick upright dark wooden beams standing in a muddy trench, leaning slightly to one side",
      "the whole row of buried posts is uncovered", "black wet wood, mud ridges, a rope line, puddles", "high three-quarter angle, 28 mm lens",
      cue="వరసగా")])
B("report", "ఆ తవ్వకం చూసిన ఒకాయన చెప్పిన మాటలు, ఎయిటీన్ సెవెంటీ సెవెన్ పుస్తకంలో ఉన్నాయి.",
  "Aa thavvakam choosina okaayana cheppina maatalu, eighteen seventy seven pusthakamlo unnaayi.", 0,
  scene=doc("Ancient India as described by Megasthenes and Arrian (1877)", "J. W. McCrindle, 1877, p. 207: " + MCC, "PATNA, 1876",
            ["the excavators, at a depth of some 12 or 15 feet below the swampy surface, discovered the remains of a long brick wall",
             "Not far from the wall and almost parallel to it was found a line of palisades"],
            "Not far from the wall and almost parallel to it was found a line of palisades"),
  search="File:" + KUM_POND)
B("who", "నేల కింద ఎవరో ఒక చెక్క గోడ కట్టారు. ఎవరు కట్టారు, ఎందుకు?",
  "Nela kindha evaro oka chekka goda kattaaru. Evaru kattaaru, endhuku?", 0, [
    S("a muddy trench wall with the dark ends of wooden posts sticking out of the earth in a line", "the question hangs over the pit",
      "layers of brown and grey earth, wet wood, a small lamp on the edge", "medium shot, 50 mm lens")])
B("book", "దానికి జవాబు, రెండు వేల ఏళ్ళకు పైగా పాత ఒక గ్రీకు పుస్తకంలో దొరికింది.",
  "Dhaaniki javaabu, rendu vela ellaku paigaa paatha oka Greeku pusthakamlo dhorikindhi.", 0, [
    S("an old leather-bound book lying open on a wooden table beside a clay oil lamp", "the old book holds the answer",
      "worn pages turned away from the camera, a reed pen, wax tablet", "close-up, 85 mm lens", **GREEK),
    P(KUM_SHED, cue="గ్రీకు")])
B("wall", "ఆ గ్రీకు అతిథి రాశాడు... ఈ నగరం చుట్టూ చెక్క గోడ, బాణాల కోసం రంధ్రాలతో.",
  "Aa Greeku athithi raashaadu... ee nagaram chuttoo chekka goda, baanaala kosam randhraalatho.", 0,
  scene=doc("The Geography of Strabo, Book XV", "Strabo, Geography XV.1.36 (tr. H. C. Hamilton): " + STR3, "A WOODEN WALL",
            ["is situated (the city) Palibothra, in length 80, and in breadth 15 stadia. It is in the shape of a parallelogram, "
             "surrounded by a wooden wall pierced with openings through which arrows may be discharged."],
            "surrounded by a wooden wall pierced with openings through which arrows may be discharged."),
  search="File:" + KUM_POND, reveal=True)
B("humble", "నమ్మడం కష్టమే. రండి, ఆ అతిథి కళ్ళతోనే మన పాత రాజధానిని కలిసి చూద్దాం.",
  "Nammadam kashtame. Randi, aa athithi kallathone mana paatha raajadhaanini kalisi choodhdhaam.", 0, [
    S("a tall wall of upright dark sal-wood logs with wooden towers rising beside a wide calm river", "the old capital seen from the river",
      "log tips cut to points, small arrow slits, boats on the water", "wide establishing shot, 24 mm lens", hero=True, frm="still",
      label="PATALIPUTRA", clip=(
          "a tall wooden log wall stands beside a wide calm river in warm light.",
          "thin haze drifts slowly over the water in front of the wall.",
          "the haze keeps drifting, the wall stays still, the light stays steady to the end.",
          "very slow pan right", "soft drifting haze, calm water", "soft river wind"), **CITY)])
B("births", "అక్కడ పుట్టుకలు, చావులు రాసి పెట్టేవారట. దొంగతనాలు దాదాపు ఉండేవి కావట.",
  "Akkada puttukalu, chaavulu raasi pettevaarata. Dhongathanaalu dhaadhaapu undevi kaavata.", 0, [
    S("a palm-leaf register held open on a low wooden desk beside a brass oil lamp", "a clerk's register of the city",
      "dry palm leaves tied with string, a stylus, the lamp flame", "top-down close-up, 50 mm lens", **{**MARKET, "people": "one Indian hand only, no face"}),
    P(KUM_BITS2, cue="దొంగతనాలు")])
B("ants", "అదే పుస్తకంలో బంగారం తవ్వే చీమలు కూడా ఉన్నాయి. ఏది నిజం, ఏది కథ, చివర్లో మీకే తెలుస్తుంది.",
  "Adhe pusthakamlo bangaaram thavve cheemalu koodaa unnaayi. Edhi nijam, edhi katha, chivarlo meeke thelusthundhi.", 0, [
    S("a small heap of gold dust on dry sandy ground with a few black ants walking over it", "the strange story in the old book",
      "glinting gold grains, tiny ants, sand ripples", "macro close-up, 100 mm lens", **{**CITY, "people": "no people visible"})])
B("lost", "ఇంకో ట్విస్ట్. ఆ పుస్తకమే ఇప్పుడు ఎక్కడా లేదు! మరి దాని మాటలు ఎలా బతికాయి?",
  "Inko twist. Aa pusthakame ippudu ekkadaa ledhu! Mari dhaani maatalu elaa bathikaayi?", 0, [
    S("an empty wooden shelf with a clear dust-free gap where one book used to stand", "the book is gone",
      "dust on the shelf, a lamp casting a long shadow over the gap", "medium shot, 50 mm lens", label="LOST BOOK",
      te="పోయిన పుస్తకం", **GREEK)], reveal=True)

# ================================================================ 1 THE GREEK GUEST
b.look(search="File:" + CAP, **GREEK)
B("seleucus", "అలెగ్జాండర్ చనిపోయిన తర్వాత, అతని జనరల్స్ లో ఒకడు సెల్యూకస్ నికేటర్.",
  "Alexander chanipoyina tharvaatha, athani generals lo okadu Seleucus Nicator.", 1, [
    S("a bronze Greek helmet and a folded red cloak lying on a wooden chest", "a general's armour after the great king's death",
      "dented bronze, worn leather straps, a clay lamp", "close-up, 85 mm lens"), P(SEL, cue="సెల్యూకస్")])
B("sandro", "ఇటు మన వైపు, మగధ రాజు చంద్రగుప్త మౌర్యుడు. గ్రీకులు అతన్ని సాండ్రకొట్టస్ అని పిలిచారు.",
  "Itu mana vaipu, Magadha raaju Chandragupta Mauryudu. Greekulu athanni Sandrakottos ani pilichaaru.", 1, [
    S("a carved wooden throne on a raised platform in an empty pillared hall", "the seat of the Mauryan king",
      "carved wood, woven mat, two brass lamps, polished stone floor", "wide shot, 28 mm lens", **COURT),
    P(CAP2, cue="సాండ్రకొట్టస్")])
B("deal", "వీళ్ళ మధ్య ఒక ఒప్పందం జరిగింది. సెల్యూకస్ కొంత భూమిని చంద్రగుప్తుడికి ఇచ్చేశాడు.",
  "Veella madhya oka oppandham jarigindhi. Seleucus kontha bhoomini Chandraguptudiki ichheshaadu.", 1,
  scene=check("THE DEAL", ("భూమి: చంద్రగుప్తుడికి", True, 1.2), ("ఏనుగులు: సెల్యూకస్ కి", True, 2.6), ("పెళ్ళి సంబంధం", True, 3.6)),
  search="File:" + CAP)
B("elephants", "బదులుగా ఏం తీసుకున్నాడు? ఐదు వందల ఏనుగులు. పెళ్ళి సంబంధం కూడా కలిసిందని రాశారు.",
  "Badhulugaa em theesukunnaadu? Aidhu vandhala enugulu. Pelli sambandham koodaa kalisindhani raashaaru.", 1, [
    S("a long line of Indian war elephants walking along a dusty river road at sunset", "five hundred elephants leave for the west",
      "dust clouds, cloth saddle blankets, a far line of trees", "wide long-lens shot, 135 mm lens", label="500 ELEPHANTS",
      te="ఐదు వందల ఏనుగులు", **{**CITY, "people": "mahouts seen small and far away"})], callout="500", callout_sub="ఏనుగులు")
B("envoy", "ఆ తర్వాత సెల్యూకస్, ఒక దూతని పాటలీపుత్రకి పంపాడు. అతని పేరు మెగస్తనీస్.",
  "Aa tharvaatha Seleucus, oka dhoothani Paataleeputhraki pampaadu. Athani peru Megasthenes.", 1, [
    S("a Greek traveller in a white wool cloak walking beside an ox cart on a long dusty road toward a river city", "the envoy sets out",
      "leather sandals, a satchel of scrolls, wheel ruts", "slow tracking view from behind, 50 mm lens",
      label="MEGASTHENES", te="గ్రీకు దూత", **{**CITY, "people": "one Greek man in a white wool cloak, seen only from behind"})])
B("300bc", "దాదాపు మూడు వందల బీసీ లో. అంటే ఇప్పటికి, రెండు వేల మూడు వందల ఏళ్ళ క్రితం.",
  "Dhaadhaapu moodu vandhala BC lo. Ante ippatiki, rendu vela moodu vandhala ella kritham.", 1, [
    P(KUM_TREE), S("a wooden city gate in a log wall at dawn, an ox cart waiting before it", "the guest arrives at the gate",
                   "smoke from cooking fires, birds over the river", "wide shot, 28 mm lens", cue="రెండు", **CITY)], callout="2,300", callout_sub="ఏళ్ళ క్రితం")
B("patna", "ఈ రోజు పాట్నా ఉన్న చోటే, గంగ ఒడ్డున ఆ రాజధాని ఉండేది.",
  "Ee roju Patna unna chote, Ganga odduna aa raajadhaani undedhi.", 1,
  scene=geomap([([85.1235, 25.6093], "PATNA = PATALIPUTRA", 0.4)]), search="File:" + KUM_POND2)
B("indika", "అతను ఇక్కడ చూసింది, విన్నది, అంతా ఒక పుస్తకంగా రాశాడు. దాని పేరు ఇండికా.",
  "Athanu ikkada choosindhi, vinnadhi, anthaa oka pusthakamgaa raashaadu. Dhaani peru Indica.", 1, [
    S("a hand writing with a reed pen on a long papyrus roll by lamplight", "the book is being written",
      "ink pot, papyrus fibres, lamp flame, wax tablet beside it", "close-up, 85 mm lens", label="INDIKA",
      people="one hand only, no face", clip=(
          "a hand holds a reed pen over a papyrus roll beside a lamp.",
          "the lamp flame flickers softly, the pen moves a little.",
          "the flame keeps flickering, the light stays steady to the end.",
          "locked camera", "small flame flicker only", "soft scratch of a pen"), frm="still")])
B("source", "తర్వాత ఇండియా గురించి రాసిన గ్రీకులందరూ, ముందు ఈ పుస్తకమే తెరిచేవారు.",
  "Tharvaatha India gurinchi raasina Greekulandharoo, mundhu ee pusthakame therichevaaru.", 1, [
    S("several papyrus scrolls stacked on a library shelf, one pulled out and unrolled", "later writers copy from it",
      "rolled scrolls, wooden pigeonholes, dust in lamplight", "medium shot, 35 mm lens")])
B("gone", "కానీ కథ అడ్డం తిరిగింది. ఆ ఒరిజినల్ పుస్తకం కాలంలో పోయింది.",
  "Kaani katha addam thirigindhi. Aa original pusthakam kaalamlo poyindhi.", 1, [
    S("a burnt and crumbling papyrus roll lying in ash on a stone floor", "the original is lost to time",
      "charred edges, grey ash, a broken clay lamp", "low close-up, 50 mm lens")])
B("quoted", "ఇప్పుడు ఉన్నవి, వేరే వాళ్ళ పుస్తకాల్లో కోట్ చేసిన ముక్కలు మాత్రమే.",
  "Ippudu unnavi, vere vaalla pusthakaallo quote chesina mukkalu maathrame.", 1,
  scene=doc("Hercules lived here: Megasthenes's 'Indika'", "Aakar Patel, The Hindu, 8 Aug 2020: " + HINDU, "ONLY QUOTES LEFT",
            ["Megasthenes's work, Indika , is available to us only through its quoted portions in other works but it is the best source for the India of 2,300 years ago."],
            "is available to us only through its quoted portions in other works", style="news", outlet="The Hindu", date="8 Aug 2020"),
  search="File:" + SEL)
B("strabo", "స్ట్రాబో, ప్లినీ, ఏరియన్... ఈ ముగ్గురి పుస్తకాల్లోనే అతని మాటలు బతికున్నాయి.",
  "Strabo, Pliny, Arrian... ee mugguri pusthakaallone athani maatalu bathikunnaayi.", 1, [
    S("three old leather-bound books standing side by side on a wooden desk", "three books keep his words alive",
      "cracked leather spines without titles, a brass lamp", "medium close-up, 50 mm lens")])
B("whatsapp", "అంటే, ఒకరి నుంచి ఒకరికి ఫార్వర్డ్ అయిన మెసేజ్ లాగా. ఒరిజినల్ మన దగ్గర లేదు.",
  "Ante, okari nunchi okariki forward ayina message laagaa. Original mana dhaggara ledhu.", 1, [
    S("a row of old hand-copied manuscripts, each copy slightly different in colour and size", "copies of copies",
      "yellowed pages, ink blots, string bindings", "slow tracking view, 50 mm lens")])
B("schwan", "పంతొమ్మిదో శతాబ్దంలో, స్కాలర్స్ ఆ కోట్స్ అన్నీ వెతికి, ఒకచోట చేర్చారు.",
  "Panthommidho shathaabdhamlo, scholars aa quotes anni vethiki, okachota cherchaaru.", 1, [
    S("a nineteenth-century scholar's desk piled with old books and handwritten notes by an oil lamp", "the fragments are collected",
      "quill pen, ink, magnifying glass, paper slips", "high angle, 35 mm lens",
      people="no people visible", setting="a European university study room in the 1800s, wooden shelves, tall window",
      grade="faded warm sepia, soft grain")])
B("mccr", "తర్వాత ఎయిటీన్ సెవెంటీ సెవెన్ లో, మెక్‌క్రిండిల్ వాటిని ఇంగ్లీష్ లోకి తెచ్చాడు.",
  "Tharvaatha eighteen seventy seven lo, McCrindle vaatini English loki thechhaadu.", 1, [
    P(KUM_BITS, cue="మెక్‌క్రిండిల్")])
B("date", "ఈ ముక్కల వల్ల ఒక పెద్ద చిక్కు విడింది. మన పాత చరిత్రకి మొదటి తారీఖు దొరికింది.",
  "Ee mukkala valla oka pedda chikku vidindhi. Mana paatha charithraki modhati thaareekhu dhorikindhi.", 1,
  scene=doc("Ancient India as described by Megasthenes and Arrian (1877)", "J. W. McCrindle, 1877, p. 7: " + MCC, "THE FIRST DATE",
            ["supplying for the first time a date to early Indian history, which had not a single chronological landmark of its own."],
            "supplying for the first time a date to early Indian history"),
  search="File:" + CAP)
B("same", "గ్రీకుల సాండ్రకొట్టస్, మన చంద్రగుప్తుడు ఒకడే అని తేలింది. అదే ఆ లింక్.",
  "Greekula Sandrakottos, mana Chandraguptudu okade ani thelindhi. Adhe aa link.", 1, [
    S("two old documents laid side by side, one Greek scroll and one Indian palm-leaf bundle, a cord tying them together",
      "two worlds are joined", "papyrus and palm leaf, a red cord, lamp light", "top-down close-up, 50 mm lens", label="SAME KING",
      te="ఒకే రాజు")], reveal=True)
B("gate", "ఇప్పుడు, ఆ గ్రీకు అతిథితో కలిసి, నగరం గేటు దగ్గరికి వెళ్దాం.",
  "Ippudu, aa Greeku athithitho kalisi, nagaram gate dhaggariki veldhaam.", 1, [
    S("a huge wooden city gate standing open in a log wall, ox carts and walkers passing through", "we walk to the gate",
      "iron-bound timber doors, dust on the road, a watchman's tower", "low angle, 24 mm lens", **CITY)])

# ================================================================ 2 THE CITY OF WOODEN WALLS
b.look(search="File:" + KUM_POND, **CITY)
B("rivers", "ఆ నగరం రెండు నదులు కలిసే చోట ఉంది. గంగ ఒకటి, ఎరన్నోబోవాస్ మరొకటి.",
  "Aa nagaram rendu nadhulu kalise chota undhi. Ganga okati, Erannoboas marokati.", 2, [
    S("two wide brown rivers meeting under a hazy sky, a long low city along one bank", "where the two rivers meet",
      "sandbanks, small boats, a long dark line of walls", "high wide shot, 24 mm lens", clip=(
          "two wide rivers meet under a hazy sky, a low city along one bank.",
          "the water flows slowly, small ripples move where the rivers meet.",
          "the water keeps flowing, nothing else moves, the light stays steady to the end.",
          "locked high camera", "slow river current only", "soft wind over water"), frm="still")])
B("son", "ఆ ఎరన్నోబోవాస్ ఈ రోజు మనం పిలిచే సోన్ నది అని, మెక్‌క్రిండిల్ నోట్ రాశాడు.",
  "Aa Erannoboas ee roju manam piliche Sone nadhi ani, McCrindle note raashaadu.", 2, [
    S("a wide sandy river bed with a thin silver stream, flat green fields on both sides", "the river called Son today",
      "white sand, a lone fishing boat, palm trees far away", "wide shot, 35 mm lens", **{**CITY, "people": "no people visible"})])
B("80", "మెగస్తనీస్ లెక్క ప్రకారం, పొడవు ఎనభై స్టేడియాలు, వెడల్పు పదిహేను.",
  "Megasthenes lekka prakaaram, podavu enabhai stadiaalu, vedalpu padhihenu.", 2, [
    S("a long city wall of dark logs running far along a river bank into the haze", "the city stretches out of sight",
      "towers at regular gaps, boats on the river", "long-lens shot, 135 mm lens", label="80 x 15 STADIA")], callout="80", callout_sub="స్టేడియాలు")
B("stadion", "స్టేడియం అంటే, గ్రీకుల పరుగు పందెం ట్రాక్ పొడవు. అలాంటివి ఎనభై, ఒకదాని తర్వాత ఒకటి.",
  "Stadium ante, Greekula parugu pandhem track podavu. Alaantivi enabhai, okadhaani tharvaatha okati.", 2, [
    S("an empty ancient Greek running track of packed earth with a low stone starting line", "one stadion, one race",
      "stone starting blocks, dry grass, low earth banks", "wide shot, 28 mm lens",
      setting="an ancient Greek stadium of packed earth around 300 BCE, low grassy banks on both sides", people="no people visible")])
B("walk", "అంటే, ఒక చివర నుంచి మరో చివరికి నడిస్తే, గంటలు పట్టే పొడవాటి నగరం.",
  "Ante, oka chivara nunchi maro chivariki nadisthe, gantalu patte podavaati nagaram.", 2, [
    S("a long straight dusty street inside log walls, houses on both sides fading into haze", "a city you walk for hours",
      "thatched roofs, timber balconies, a water carrier far away", "low angle, 50 mm lens")])
B("shape", "ఆకారం ఒక పొడవాటి దీర్ఘచతురస్రం. చుట్టూ, బలమైన చెక్క గోడ.",
  "Aakaaram oka podavaati dheergha chathurasram. Chuttoo, balamaina chekka goda.", 2,
  scene=check("THE CITY, BY MEGASTHENES", ("80 x 15 స్టేడియాలు", True, 0.8), ("దీర్ఘచతురస్రం", True, 1.8), ("చెక్క గోడ", True, 3.0)),
  search="File:" + KUM_SHED + "#20")
B("slits", "ఆ గోడలో, బాణాలు వేయడానికి చిన్న చిన్న రంధ్రాలు ఉండేవి.",
  "Aa godalo, baanaalu veyadaaniki chinna chinna randhraalu undevi.", 2, [
    S("close view of thick upright logs with narrow slits cut between them, a bow resting on a wooden ledge inside",
      "an archer's slit in the wall", "rough bark, rope lashings, light through the slit", "close-up, 85 mm lens", label="ARROW SLITS",
      te="బాణాల రంధ్రాలు", **{**CITY, "people": "no people visible"})])
B("ditch", "గోడ ముందు ఒక పెద్ద కందకం. శత్రువుని ఆపడానికి ఒకటి, ఇంకో పనికి మరొకటి.",
  "Goda mundhu oka pedda kandhakam. Shathruvuni aapadaaniki okati, inko paniki marokati.", 2, [
    S("a wide water-filled ditch running along the foot of a tall log wall", "the moat outside the wall",
      "green still water, reeds, a log bridge far away", "wide shot, 28 mm lens", clip=(
          "a wide still moat runs along the foot of a tall log wall.",
          "small ripples spread slowly across the green water.",
          "the ripples fade, nothing else moves, the light stays steady to the end.",
          "slow push in", "gentle ripples only", "frogs and soft wind"), frm="still")])
B("sewer", "నగరం మురుగు నీరంతా అందులోకే వెళ్ళేది... అంటే, ఆ కాలంలోనే ఒక డ్రైనేజ్ ప్లాన్.",
  "Nagaram murugu neerantha andhuloke velledhi... ante, aa kaalamlone oka drainage plan.", 2, [
    S("a covered wooden drain channel running under the wall and out into the ditch", "the city's drain meets the moat",
      "planks, wet stones, dark water trickling", "low angle, 35 mm lens", label="DRAINAGE", te="మురుగు కాలువ",
      **{**CITY, "people": "no people visible"})], reveal=True)
B("600ft", "ఏరియన్ కాపీ ప్రకారం ఆ కందకం వెడల్పు, ఆరు వందల అడుగులు.",
  "Arrian copy prakaaram aa kandhakam vedalpu, aaru vandhala adugulu.", 2, [
    S("a very wide moat seen from the top of a wooden tower, the far bank small", "how wide the moat was",
      "water, reeds, the shadow of the tower", "high angle from the tower, 24 mm lens", **{**CITY, "people": "no people visible"})],
  callout="600", callout_sub="అడుగుల కందకం")
B("cricket", "అంటే, ఒక క్రికెట్ గ్రౌండ్ కంటే వెడల్పు. లోతు ముప్పై మూరలు.",
  "Ante, oka cricket ground kante vedalpu. Lothu muppai mooralu.", 2, [
    P(KUM_POND2)])
B("cubit", "మూర అంటే, మోచేతి నుంచి వేలి కొన వరకు. అలాంటివి ముప్పై లోతు.",
  "Moora ante, mochethi nunchi veli kona varaku. Alaantivi muppai lothu.", 2, [
    S("a forearm laid along a wooden measuring rod marked with notches", "the old measure of the cubit",
      "rough wood, notches, a cotton sleeve", "close-up, 85 mm lens", people="one Indian forearm and hand only, no face")])
B("towers", "గోడ మీద ఐదు వందల డెబ్బై బురుజులు. అరవై నాలుగు గేట్లు.",
  "Goda meedha aidhu vandhala debbai burujulu. Aravai naalugu gatelu.", 2, [
    S("a long log wall with many square wooden towers rising at regular gaps along it", "tower after tower",
      "thatched tower roofs, flags without symbols, the river beside", "wide long-lens shot, 135 mm lens", label="570 TOWERS"),
    S("a pair of tall timber gates in the log wall, people walking in with baskets", "one of sixty-four gates",
      "iron studs, worn threshold, morning shadows", "medium shot, 35 mm lens", label="64 GATES", cue="అరవై")], callout="570", callout_sub="బురుజులు")
B("imagine", "ఒక్కసారి ఊహించండి. తెల్లవారుతూనే, అరవై నాలుగు గేట్ల నుంచి జనం లోపలికి.",
  "Okkasaari oohinchandi. Thellavaaruthoone, aravai naalugu gatela nunchi janam lopaliki.", 2, [
    S("a crowd of villagers with baskets and ox carts walking into a timber gate at sunrise, seen from behind", "the city wakes",
      "dust lit gold, baskets of vegetables, a goat", "wide shot from behind, 28 mm lens")])
B("road", "ఇంకో విషయం. సింధు నది నుంచి ఈ నగరం వరకూ, ఒక రాజమార్గం ఉండేది.",
  "Inko vishayam. Sindhu nadhi nunchi ee nagaram varakoo, oka raajamaargam undedhi.", 2, [
    S("a long straight earthen road lined with trees crossing flat plains toward the horizon", "the royal road",
      "milestone pillars without writing, ox carts far away, dust", "long-lens shot, 135 mm lens", label="ROYAL ROAD",
      te="రాజమార్గం", **{**CITY, "people": "travellers seen small and far away"})])
B("map", "పది వేల స్టేడియాల దారి. అంటే, ఉత్తర భారతం మొత్తం దాటే ఒకే రోడ్డు.",
  "Padhi vela stadiaala dhaari. Ante, utthara bhaaratham mottham dhaate oke roaddu.", 2,
  scene=geomap([([72.3611, 33.7695], "INDUS", 0.3), ([85.1235, 25.6093], "PATALIPUTRA", 1.6)],
               [([72.3611, 33.7695], [85.1235, 25.6093], 2.0)]), search="File:" + KUM_TREE)
B("true", "మరి గ్రీకు అతిథి చెప్పిన ఈ చెక్క గోడ, నిజంగా ఉందా?",
  "Mari Greeku athithi cheppina ee chekka goda, nijamgaa undhaa?", 2, [
    P(KUM_POND + "#30")])
B("waddell", "ఎయిటీన్ నైంటీ టూ లో, వాడెల్ అనే ఆఫీసర్ పాట్నాలో చాలా చోట్ల ఇలాంటి దుంగలు కనిపెట్టాడు.",
  "Eighteen ninety two lo, Waddell ane officer Patnalo chaalaa chotla ilaanti dhungalu kanipettaadu.", 2, [
    S("a man in a pith helmet standing at the edge of a deep pit looking down at buried upright posts", "the officer finds more beams",
      "rope, measuring tape, wet timber tops far below", "high angle from behind, 28 mm lens", **{**DIG, "grade": "faded warm sepia, soft grain"})])
B("wells", "ఊళ్ళో జనం బావి తవ్వుతుంటే, పదిహేను ఇరవై అడుగుల కింద పెద్ద దుంగలు తగిలేవి.",
  "Oollo janam baavi thavvuthunte, padhihenu iravai adugula kindha pedda dhungalu thagilevi.", 2, [
    S("looking down into a narrow round village well shaft, the top of a thick wooden beam showing in its side",
      "a beam blocks the new well", "rope and bucket, wet earth, a sliver of sky", "top-down shot, 24 mm lens", **PIT)])
B("scared", "అవి ఎక్కడివో తెలీక, భయపడి... ఆ బావినే వదిలేసేవారు.",
  "Avi ekkadivo theleeka, bhayapadi... aa baavine vadhilesevaaru.", 2, [
    S("an abandoned half-dug village well with a broken rope and a basket left beside it", "the well is left behind",
      "loose earth heap, a dropped spade, evening shadows", "medium shot, 35 mm lens", **{**PIT, "people": "no people visible"})], reveal=True)
B("wadquote", "వాడెల్ తన రిపోర్ట్ లో రాసిన మాట ఇదే.",
  "Waddell thana report lo raasina maata idhe.", 2,
  scene=doc("Report on the Excavations at Pataliputra (1903)", "L. A. Waddell, 1903, p. 15: " + WAD, "BEAMS UNDER PATNA",
            ["The great beams are found buried fifteen to twenty feet below the present surface level, when the villagers dig wells in particular places."],
            "The great beams are found buried fifteen to twenty feet below the present surface level"),
  search="File:" + KUM_BITS)

# ================================================================ 3 THE THIRTY WHO RAN THE CITY
b.look(search="File:" + KUM_SHED, **MARKET)
B("run", "గోడ దాటి లోపలికి వెళ్తే, ఇంత పెద్ద నగరాన్ని ఎవరు నడిపేవాళ్ళు?",
  "Goda dhaati lopaliki velthe, intha pedda nagaraanni evaru nadipevaallu?", 3, [
    S("a busy timber market street, cloth awnings and clay pots, traders and buyers", "inside the walls",
      "brass scales, sacks of rice, a cow resting in the shade", "slow tracking view, 50 mm lens", clip=(
          "a timber market street with cloth awnings in morning sun.",
          "the cloth awnings sway gently in the breeze.",
          "the awnings keep swaying, the light stays steady to the end.",
          "very slow push in", "cloth moving in light wind", "distant market murmur"), frm="still")])
B("boards", "మెగస్తనీస్ ప్రకారం, ఆరు కమిటీలు. ఒక్కో కమిటీలో ఐదుగురు.",
  "Megasthenes prakaaram, aaru committeelu. Okko committeelo aidhuguru.", 3, [
    S("five men seated cross-legged on a mat in a wooden hall, seen from behind, palm-leaf records between them",
      "one city board at work", "palm leaves, a brass lamp, a low wooden desk", "high three-quarter angle, 28 mm lens",
      label="6 BOARDS x 5", **COURT)], callout="30", callout_sub="మంది కమిటీలు")
B("crafts", "మొదటి కమిటీ, చేతి పనులు చేసే వాళ్ళ బాధ్యత చూసేది.",
  "Modhati committee, chethi panulu chese vaalla baadhyatha choosedhi.", 3, [
    S("a craftsman's workshop with a potter's wheel, wooden tools and finished clay pots on shelves", "the workshops of the city",
      "wet clay, wood shavings, a small fire", "medium shot, 35 mm lens", **{**MARKET, "people": "one potter seen from behind"})])
B("foreign", "రెండో కమిటీ పని వింటే షాక్ అవుతారు. విదేశీయుల బాగోగులు చూడటం.",
  "Rendo committee pani vinte shock avuthaaru. Videsheeyula baagogulu choodatam.", 3, [
    S("a foreign traveller in a white wool cloak being shown into a clean guest room with a cot and a water pot", "the guest is given a room",
      "rope cot, clay water pot, woven mat", "medium shot from behind, 35 mm lens", label="FOREIGNERS",
      te="విదేశీయులు", **{**MARKET, "people": "a Greek traveller and an Indian host, both seen from behind"})])
B("lodging", "వచ్చిన వాళ్ళకి ఉండటానికి చోటు ఇచ్చేవారు. ఏం చేస్తున్నారో, ఒక కన్ను వేసేవారు.",
  "Vachina vaallaki undataaniki chotu ichhevaaru. Em chesthunnaaro, oka kannu vesevaaru.", 3, [
    S("an Indian helper standing at a doorway watching a traveller unpack his bags inside", "a quiet eye on the guest",
      "leather bags, scrolls, doorway shadow", "over-the-shoulder shot, 50 mm lens", cue="కన్ను",
      **{**MARKET, "people": "two men seen from behind, faces not visible"})])
B("sick", "జబ్బు పడితే చూసుకునేవారు. చనిపోతే, అంత్యక్రియలు కూడా వాళ్ళే చేసేవారు.",
  "Jabbu padithe choosukunevaaru. Chanipothe, anthyakriyalu koodaa vaalle chesevaaru.", 3, [
    S("a clay cup of herbal drink and a folded cloth beside a rope cot in a dim room", "a sick guest is cared for",
      "steam from the cup, a small lamp, dried herbs", "close-up, 85 mm lens", **{**MARKET, "people": "no people visible"})])
B("property", "అతని ఆస్తిని, అతని సొంత వాళ్ళకి పంపించేవారు. అంటే, ఈ రోజు ఒక ఎంబసీ చేసే పని.",
  "Athani aasthini, athani sontha vaallaki pampinchevaaru. Ante, ee roju oka embassy chese pani.", 3, [
    S("a small wooden chest tied with rope and sealed with clay being loaded onto an ox cart", "his belongings go home",
      "clay seal without letters, rope knots, cart wheel", "medium shot, 35 mm lens", label="LIKE AN EMBASSY",
      **{**MARKET, "people": "a carter seen from behind"})])
B("third", "మూడో కమిటీ పని ఇంకా ఆశ్చర్యం. పుట్టుకలు, చావులు లెక్క రాసేవారు.",
  "Moodo committee pani inkaa aashcharyam. Puttukalu, chaavulu lekka raasevaaru.", 3, [
    S("a clerk's hand pressing a stylus onto a palm leaf beside a stack of tied palm-leaf records", "births and deaths are written down",
      "palm leaves, a stylus, lamp light", "top-down close-up, 50 mm lens", label="BIRTHS & DEATHS",
      te="పుట్టుక, చావు లెక్కలు", people="one Indian hand only, no face", clip=(
          "a hand holds a stylus over a palm leaf beside a stack of records and a lamp.",
          "the lamp flame flickers softly, the hand stays still.",
          "the flame keeps flickering, the light stays steady to the end.",
          "locked camera", "small flame flicker only", "quiet room"), frm="still", hero=True)], reveal=True)
B("strabo3", "స్ట్రాబో పుస్తకంలో ఈ మాట, ఇలా ఉంది.",
  "Strabo pusthakamlo ee maata, ilaa undhi.", 3,
  scene=doc("The Geography of Strabo, Book XV", "Strabo, Geography XV.1.51 (tr. H. C. Hamilton): " + STR3, "BIRTHS AND DEATHS",
            ["The third class consists of those who inquire at what time and in what manner births and deaths take place, which is done "
             "with a view to tax (on these occasions), and in order that the deaths and births of persons both of good and bad character should not be concealed."],
            "births and deaths take place"),
  search="File:" + KUM_SHED)
B("why", "పన్ను కోసం ఒక కారణం. ఇంకోటి, ఎవరి పుట్టుకా, ఎవరి చావూ దాగకూడదని.",
  "Pannu kosam oka kaaranam. Inkoti, evari puttukaa, evari chaavoo dhaagakoodadhani.", 3, [
    S("a mother's hands holding a newborn wrapped in white cotton near a doorway", "a new life in the city",
      "soft cotton, a marigold garland, morning light", "close-up, 85 mm lens", **{**MARKET, "people": "only a woman's hands and arms in a cotton sari, no face"})])
B("cert", "అంటే, మన బర్త్ సర్టిఫికెట్ ఆఫీస్... రెండు వేల మూడు వందల ఏళ్ళ క్రితమే. ఇది నిజమేనా?",
  "Ante, mana birth certificate office... rendu vela moodu vandhala ella krithame. Idhi nijamenaa?", 3, [
    P(KUM_BITS2 + "#25")])
B("trade", "నాలుగో కమిటీ, వ్యాపారం. తూకాలు, కొలతలు సరిగ్గా ఉన్నాయా అని చూసేది.",
  "Naalugo committee, vyaapaaram. Thookaalu, kolathalu sariggaa unnaayaa ani choosedhi.", 3, [
    S("a brass balance scale with grain on one pan and stone weights on the other", "weights are checked",
      "polished stone weights, rice grains, a cloth sack", "close-up, 85 mm lens", label="WEIGHTS", te="తూకాలు",
      **{**MARKET, "people": "no people visible"})])
B("double", "ఒక వ్యాపారి ఒకటి కంటే ఎక్కువ సరుకులు అమ్మాలంటే, డబుల్ టాక్స్ కట్టాలి.",
  "Oka vyaapaari okati kante ekkuva sarukulu ammaalante, double tax kattaali.", 3, [
    S("a market stall with only one kind of goods, piles of clay pots, the trader seen from behind", "one trader, one kind of goods",
      "stacked pots, a straw roof, coins on a cloth", "medium shot, 35 mm lens", cue="డబుల్")])
B("fifth", "ఐదో కమిటీ, తయారైన వస్తువుల అమ్మకం. కొత్తవి ఒక పక్క, పాతవి మరో పక్క.",
  "Aidho committee, thayaaraina vasthuvula ammakam. Kotthavi oka pakka, paathavi maro pakka.", 3, [
    S("two separate tables in a market, shining new brass pots on one, dull used pots on the other", "new and old are kept apart",
      "bright brass, worn brass, a cloth divider", "wide shot, 28 mm lens", **{**MARKET, "people": "no people visible"})])
B("phone", "రెండూ కలిపి అమ్మితే ఫైన్. అంటే, పాత ఫోన్‌ని కొత్త డబ్బాలో పెట్టి అమ్మితే దొరికిపోతారు.",
  "Rendoo kalipi ammithe fine. Ante, paatha phone ni kottha dabbaalo petti ammithe dhorikipothaaru.", 3, [
    S("an inspector's hand lifting a dull old pot from a pile of shiny new ones", "caught mixing old with new",
      "brass glint, a cloth tag, market dust", "close-up, 85 mm lens", people="one hand only, no face")])
B("tenth", "ఆరో కమిటీ, పన్ను వసూలు. అమ్మిన ధరలో పదో వంతు.",
  "Aaro committee, pannu vasoolu. Ammina dharalo padho vanthu.", 3, [
    S("a pile of small copper coins being counted into a wooden box on a counter", "a tenth for the city",
      "punch-marked copper coins, a wooden box, a cloth bag", "top-down close-up, 50 mm lens", label="10% TAX",
      people="one hand only, no face")], callout="1/10", callout_sub="పన్ను")
B("fraud", "ఆ పన్నులో మోసం చేస్తే? శిక్ష మరణమే. మామూలు విషయం కాదు.",
  "Aa pannulo mosam chesthe? Shiksha maraname. Maamoolu vishayam kaadhu.", 3, [
    S("an empty raised stone seat of judgement in a dim hall, a single lamp beside it", "the punishment is death",
      "cold stone, shadow, a wooden staff leaning on the seat", "low angle, 35 mm lens", **{**COURT, "people": "no people visible"})])
B("list", "ఒక్క మాటలో చెప్పాలంటే, ఇది ఒక పక్కా ప్లాన్ తో నడిచిన నగరం.",
  "Okka maatalo cheppaalante, idhi oka pakkaa plan tho nadichina nagaram.", 3,
  scene=check("SIX CITY BOARDS", ("విదేశీయుల బాగోగులు", True, 0.6), ("పుట్టుక, చావు లెక్కలు", True, 1.6),
              ("తూకాలు, కొలతలు", True, 2.6), ("పదో వంతు పన్ను", True, 3.4)), search="File:" + KUM_BITS)
B("onlyhim", "కానీ ఒక్కటి గుర్తుంచుకోండి. దీనికి మనకున్న ఆధారం, అతని మాటే.",
  "Kaani okkati gurthunchukondi. Dheeniki manakunna aadhaaram, athani maate.", 3, [
    P(KUM_SHED + "#10")])

# ================================================================ 4 AN ARMY WITHOUT THIEVES?
b.look(search="File:" + KUM_HALL, **CITY)
B("thefts", "ఇప్పుడు ఆ గ్రీకుని బాగా ఆశ్చర్యపరిచిన విషయం. దొంగతనాలు.",
  "Ippudu aa Greekuni baagaa aashcharyaparichina vishayam. Dhongathanaalu.", 4, [
    S("a row of open-fronted tents with goods left outside unguarded at night", "nobody guards the goods",
      "bundles, pots, lamps glowing, no guards", "wide shot, 28 mm lens", label="NO THIEVES?",
      setting="a vast Mauryan army camp around 300 BCE on a river plain, rows of cloth and bamboo tents", people="no people visible",
      light="warm lamps under a deep blue night sky", weather="still warm night")])
B("camp", "చంద్రగుప్తుడి సైన్యం క్యాంప్ లో, నాలుగు లక్షల మంది ఉండేవారు.",
  "Chandraguptudi sainyam camp lo, naalugu lakshala mandhi undevaaru.", 4, [
    S("an enormous army camp of tents stretching to the horizon along a river at dusk", "four hundred thousand people in one camp",
      "smoke from cooking fires, elephants small in the distance", "high wide shot, 24 mm lens",
      setting="a vast Mauryan army camp around 300 BCE on a river plain, rows of cloth and bamboo tents",
      people="soldiers seen tiny and far away")], callout="4,00,000", callout_sub="మంది")
B("town", "అంటే, ఒక పెద్ద పట్టణం జనాభా అంతా, ఒకే క్యాంప్ లో.",
  "Ante, oka pedda pattanam janaabhaa anthaa, oke camp lo.", 4, [
    P(KUM_TREE + "#15")])
B("200", "అక్కడ ఒక్క రోజులో రిపోర్ట్ అయిన దొంగతనాల విలువ, రెండు వందల డ్రాక్మాలు దాటలేదట.",
  "Akkada okka rojulo report ayina dhongathanaala viluva, rendu vandhala drachmaalu dhaataledhata.", 4,
  scene=doc("The Geography of Strabo, Book XV", "Strabo, Geography XV.1.53 (tr. H. C. Hamilton): " + STR3, "200 DRACHMAE A DAY",
            ["Megasthenes, who was in the camp of Sandrocottus, which consisted of 400,000 men, did not witness on any day thefts reported, which exceeded the sum of two hundred drachmæ"],
            "did not witness on any day thefts reported, which exceeded the sum of two hundred drachmæ"),
  search="File:" + CAP, callout="200", callout_sub="డ్రాక్మాలు")
B("drachma", "డ్రాక్మా అంటే గ్రీకుల వెండి నాణెం. నాలుగు లక్షల మందిలో, అంతే.",
  "Drachma ante Greekula vendi naanem. Naalugu lakshala mandhilo, anthe.", 4, [
    P(SEL + "#10")])
B("nolaw", "ఇంకా షాకింగ్ విషయం ఏంటో తెలుసా? వాళ్ళకి రాసిన చట్టాలే లేవని రాశాడు.",
  "Inkaa shocking vishayam ento thelusaa? Vaallaki raasina chattaale levani raashaadu.", 4, [
    S("an elder speaking to villagers under a big banyan tree, nothing written anywhere", "law by memory",
      "banyan roots, a woven mat, a brass water pot", "wide shot from behind, 28 mm lens",
      people="village elders in white dhotis and shawls, seen from behind")])
B("memory", "రాయడమే తెలీదు, అంతా జ్ఞాపకం మీదే నడుస్తుంది అన్నాడు.",
  "Raayadame theleedhu, anthaa gnaapakam meedhe nadusthundhi annaadu.", 4, [
    S("an old man's hands resting on his knees, counting on his fingers", "everything kept in memory",
      "wrinkled hands, a cotton dhoti, a string of beads", "close-up, 85 mm lens", people="one old Indian man's hands only, no face")])
B("wrong", "కానీ ఇక్కడ అతని లెక్క తప్పింది.",
  "Kaani ikkada athani lekka thappindhi.", 4, [
    P(CAP + "#20")])
B("ashoka", "కొన్ని దశాబ్దాల తర్వాత, చంద్రగుప్తుడి మనవడు అశోకుడు, రాళ్ళ మీద శాసనాలు చెక్కించాడు.",
  "Konni dhashaabdhaala tharvaatha, Chandraguptudi manavadu Ashokudu, raalla meedha shaasanaalu chekkinchaadu.", 4, [
    S("a huge grey boulder with long rows of carved script on its smooth face, green hills behind", "words carved in stone",
      "weathered carving, lichen, a low railing", "medium wide shot, 35 mm lens", label="ASHOKA'S EDICTS", te="అశోకుడి శాసనాలు",
      setting="a rocky hill in Odisha, India, green scrub and a quiet path", people="no people visible",
      light="soft daylight", grade="natural colours, realistic photograph"), P(DH2, cue="శాసనాలు")])
B("didnt", "అంటే ఆ దేశంలో రాత ఉంది. అతను చూడలేదో, పట్టించుకోలేదో, మనకి తెలీదు.",
  "Ante aa dheshamlo raatha undhi. Athanu choodaledho, pattinchukoledho, manaki theleedhu.", 4, [
    P(DH1), P(DH3, cue="తెలీదు")])
B("court", "అతను ఇంకోటి రాశాడు. వాళ్ళు కోర్టు గొడవలకి వెళ్ళేది చాలా అరుదు.",
  "Athanu inkoti raashaadu. Vaallu court godavalaki velledhi chaalaa arudhu.", 4, [
    S("an empty open court pavilion with wooden pillars and a raised seat, a sleepy afternoon", "few cases to hear",
      "swept floor, a palm-leaf fan, long shadows", "wide shot, 28 mm lens", **{**COURT, "people": "no people visible"})])
B("trust", "దాచమని డబ్బు ఇస్తే, సాక్షి లేదు, సీలు లేదు. ఒకరినొకరు నమ్మేవారు.",
  "Dhaachamani dabbu isthe, saakshi ledhu, seelu ledhu. Okarinokaru nammevaaru.", 4, [
    S("one hand passing a small cloth purse of coins into another hand", "a deposit without witnesses",
      "cotton cloth, coin edges, warm light", "close-up, 85 mm lens", **{**MARKET, "people": "two Indian hands only, no faces"})])
B("unguarded", "ఇళ్ళకి, ఆస్తికి కాపలా ఉండేది కాదట.",
  "Illaki, aasthiki kaapalaa undedhi kaadhata.", 4,
  scene=doc("The Geography of Strabo, Book XV", "Strabo, Geography XV.1.53 (tr. H. C. Hamilton): " + STR3, "NO GUARDS",
            ["nor do they require witnesses or seals, but make their deposits, and confide in one another. Their houses and property are unguarded."],
            "Their houses and property are unguarded."),
  search="File:" + KUM_TREE)
B("seven", "సమాజాన్ని ఏడు వర్గాలుగా రాశాడు. పండితులు, రైతులు, పశువుల కాపర్లు, సైనికులు...",
  "Samaajaanni edu vargaalugaa raashaadu. Pandithulu, raithulu, pashuvula kaaparlu, sainikulu...", 4, [
    S("farmers ploughing a wide green field with oxen near a river village", "the farmers, one of seven groups",
      "wooden plough, wet earth, egrets", "wide shot, 28 mm lens", label="7 GROUPS", te="ఏడు వర్గాలు",
      **{**CITY, "people": "farmers in dhotis seen small and from behind"})])
B("slaves", "అతని ఇంకో మాట: ఇండియాలో ఒక్కరూ బానిస కాదు.",
  "Athani inko maata: Indialo okkaroo baanisa kaadhu.", 4, [
    S("free labourers walking home along a village path at dusk carrying tools", "no slaves, he wrote",
      "hoes on shoulders, dust, setting sun", "wide shot from behind, 28 mm lens", label="NO SLAVES?",
      **{**CITY, "people": "workers in dhotis seen from behind"})])
B("onesi", "కానీ అప్పటి ఇంకో గ్రీకు రచయిత, అది ఒక్క ప్రాంతానికే నిజం అన్నాడు.",
  "Kaani appati inko Greeku rachayitha, adhi okka praanthaaniki nijam annaadu.", 4,
  scene=doc("The Geography of Strabo, Book XV", "Strabo, Geography XV.1.54 (tr. H. C. Hamilton): " + STR3, "NO SLAVES?",
            ["Megasthenes says, that none of the Indians employ slaves. But, according to Onesicritus, this is peculiar to the people in the territory of Musicanus."],
            "But, according to Onesicritus, this is peculiar to the people in the territory of Musicanus."),
  search="File:" + KUM_HALL)
B("debate", "అంటే ఈ మాట మీద, అప్పుడే వాదన మొదలైంది.",
  "Ante ee maata meedha, appude vaadhana modhalaindhi.", 4, [
    P(KUM_HALL)])
B("king", "ఇప్పుడు రాజు దగ్గరికి వెళ్దాం. ఇక్కడ కథ ఇంకా వింతగా ఉంటుంది.",
  "Ippudu raaju dhaggariki veldhaam. Ikkada katha inkaa vinthagaa untundhi.", 4, [
    S("a long royal hall of polished sandstone pillars, sunlight slanting across the floor", "into the king's hall",
      "mirror-smooth pillars, dust in the light, wooden beams", "low wide shot, 24 mm lens", **{**COURT, "people": "no people visible"}, clip=(
          "a long hall of polished stone pillars, sunlight slanting across the floor.",
          "dust floats slowly through the beams of sunlight.",
          "the dust keeps floating, the light stays steady to the end.",
          "very slow push in", "floating dust only", "quiet hall"), frm="still")])
B("women", "రాజు శరీరాన్ని కాపాడేది సైనికులు కాదు... ఆడవాళ్ళు.",
  "Raaju shareeraanni kaapaadedhi sainikulu kaadhu... aadavaallu.", 4, [
    S("women guards in cotton saris with spears standing at a palace doorway, seen from behind", "women guard the king",
      "bronze spear tips, wooden doorway, lamps", "medium shot from behind, 35 mm lens", label="WOMEN GUARDS",
      te="మహిళా కాపలా", **{**COURT, "people": "women guards in cotton saris seen only from behind, faces not visible"})], reveal=True)
B("outside", "సైనికులు, మిగతా సైన్యం, బయట గేట్ల దగ్గరే ఉండేవారు.",
  "Sainikulu, migathaa sainyam, bayata gatela dhaggare undevaaru.", 4,
  scene=doc("The Geography of Strabo, Book XV", "Strabo, Geography XV.1.55 (tr. H. C. Hamilton): " + STR3, "WOMEN GUARD THE KING",
            ["The care of the king’s person is committed to women, who are also purchased of their parents. The body-guard, and the rest of the military, are stationed without the gates."],
            "The care of the king’s person is committed to women"),
  search="File:" + CAP2)
B("sleep", "రాజు పగలు నిద్రపోకూడదు. రాత్రి, కుట్రలకి భయపడి, మధ్య మధ్యలో పడక మార్చేవాడు.",
  "Raaju pagalu nidhrapokoodadhu. Raathri, kutralaki bhayapadi, madhya madhyalo padaka maarchevaadu.", 4, [
    S("an empty carved bed in a dark palace room, a second bed in the next room, one lamp burning", "a different bed every night",
      "silk cushions, carved wood, long shadows", "medium shot, 35 mm lens", label="NEW BED EACH NIGHT",
      **{**COURT, "people": "no people visible", "light": "one small oil lamp at night"})])
B("allday", "రోజంతా కోర్టులో కూర్చుని తీర్పులు చెప్పేవాడు. మధ్యలో ఆపేవాడు కాదు.",
  "Rojanthaa courtlo koorchuni theerpulu cheppevaadu. Madhyalo aapevaadu kaadhu.", 4, [
    S("a king seated on a raised wooden seat in a crowded hall, seen from far behind", "the king judges all day",
      "rows of people sitting, pillars, a canopy", "wide shot from the back of the hall, 28 mm lens",
      **{**COURT, "people": "a king and courtiers seen small and from behind, faces not visible"})])
B("massage", "నలుగురు సేవకులు చెక్క ముక్కలతో ఒళ్ళు మర్దన చేస్తుంటే, కేసు వింటూనే ఉండేవాడు.",
  "Naluguru sevakulu chekka mukkalatho ollu mardhana chesthunte, case vintoone undevaadu.", 4, [
    S("smooth wooden rollers and a brass oil bowl laid on a cloth beside a royal seat", "the massage while he listens",
      "polished wooden rollers, oil, a silk cushion", "close-up, 85 mm lens", **{**COURT, "people": "no people visible"})])
B("massage2", "అంటే, మసాజ్ చేయించుకుంటూనే కోర్టు నడిపిన రాజు. ఈ మాటలన్నీ నమ్మొచ్చా?",
  "Ante, massage cheyinchukuntoone court nadipina raaju. Ee maatalannee nammochhaa?", 4, [
    P(CAP2 + "#10")])

# ================================================================ 5 ANTS THAT DIG GOLD
b.look(search="File:" + CAP, **GREEK)
B("reverse", "ఇప్పటిదాకా విన్నది బాగానే ఉంది. కానీ ఇప్పుడు సీన్ రివర్స్ అయ్యింది.",
  "Ippatidhaakaa vinnadhi baagaane undhi. Kaani ippudu scene reverse ayyindhi.", 5, [
    S("an old book lying open, its pages turning in a draught by lamplight", "the story turns",
      "yellowed pages, lamp flame bending", "close-up, 85 mm lens")])
B("ears", "అదే పుస్తకంలో, చెవులే దుప్పటిలా కప్పుకుని పడుకునే మనుషులు ఉన్నారు.",
  "Adhe pusthakamlo, chevule dhuppatilaa kappukuni padukune manushulu unnaaru.", 5, [
    S("a strange old-map style drawing of a creature sleeping wrapped in its own huge ears, on parchment", "a fable from the old book",
      "brown ink lines, parchment stains, no writing", "top-down shot, 50 mm lens", label="FABLES", te="కల్పిత కథలు",
      people="no real people")])
B("nomouth", "నోరు లేని మనుషులు, ఒంటి కన్ను మనుషులు, బంగారం తవ్వే చీమలు.",
  "Noru leni manushulu, onti kannu manushulu, bangaaram thavve cheemalu.", 5, [
    S("large ants digging in pale sand, small grains of gold heaped around their holes", "the gold-digging ants",
      "sand grains, glints of gold, low sun", "macro close-up, 100 mm lens",
      setting="a high dry mountain desert with pale sand", people="no people visible", light="low warm sun",
      grade="natural colours, realistic photograph")])
B("liar", "స్ట్రాబో అయితే తేల్చి చెప్పాడు. మెగస్తనీస్ మాటని ఏమాత్రం నమ్మలేం అని.",
  "Strabo ayithe thelchi cheppaadu. Megasthenes maatani emaathram nammalem ani.", 5, [
    S("an old Greek writer's desk with a scroll and a red wax seal broken in two", "a writer calls him a liar",
      "broken seal, scroll, quill", "close-up, 85 mm lens", **{**GREEK, "people": "no people visible"})])
B("strabo1", "స్ట్రాబో రాసిన మాటలే చూడండి.",
  "Strabo raasina maatale choodandi.", 5,
  scene=doc("The Geography of Strabo, Book II", "Strabo, Geography II.1.9 (tr. H. C. Hamilton): " + STR1, "NO FAITH",
            ["No faith whatever can be placed in Deimachus and Megasthenes. They coined the fables concerning men with ears large enough to sleep in, men without any mouths"],
            "No faith whatever can be placed in Deimachus and Megasthenes."),
  search="File:" + CAP2, reveal=True)
B("clue", "మరి ఏ మాట నమ్మాలి? ఇక్కడే ఒక చిన్న క్లూ ఉంది.",
  "Mari e maata nammaali? Ikkade oka chinna clue undhi.", 5, [
    P(KUM_BITS + "#40")])
B("mbh", "బంగారు చీమల కథ, మన మహాభారతంలోని సభాపర్వంలో కూడా ఉంది.",
  "Bangaaru cheemala katha, mana Mahaabhaarathamlo sabhaaparvamlo koodaa undhi.", 5, [
    S("heaps of gold dust in clay jars carried into a royal hall as tribute", "tribute of ant gold, the epic says",
      "clay jars, gold dust, carpets", "wide shot, 28 mm lens", label="MAHABHARATA",
      **{**COURT, "people": "bearers seen from behind, faces not visible"})])
B("tribute", "యుధిష్ఠిరుడికి కానుకగా, చీమలు తవ్వి తీసిన బంగారం కుండలతో వచ్చిందని ఆ కథ.",
  "Yudhishtirudiki kaanukagaa, cheemalu thavvi theesina bangaaram kundalatho vachindhani aa katha.", 5, [
    S("a row of clay pots filled with gold dust standing on a palace floor", "jars of gold for the king",
      "gold grains spilling, terracotta pots, lamp light", "low angle, 35 mm lens", **{**COURT, "people": "no people visible"})])
B("heard", "అంటే, ఆ కథ గ్రీకుడు కల్పించింది కాకపోవచ్చు. ఇక్కడే విన్న కథ కావచ్చు.",
  "Ante, aa katha Greekudu kalpinchindhi kaakapovachhu. Ikkade vinna katha kaavachhu.", 5, [
    S("a traveller in a white cloak sitting by a fire listening to a storyteller, both from behind", "he heard the story here",
      "fire glow, a shawl, night sky", "wide shot from behind, 28 mm lens",
      **{**CITY, "people": "a Greek traveller and an Indian storyteller seen from behind", "light": "firelight at night"})])
B("two", "అందుకే అతని మాటల్ని రెండుగా చూడాలి. కళ్ళతో చూసింది ఒకటి, చెవితో విన్నది మరొకటి.",
  "Andhuke athani maatalni rendugaa choodaali. Kallatho choosindhi okati, chevitho vinnadhi marokati.", 5,
  scene=check("SAW OR HEARD?", ("చెక్క గోడ: చూశాడు", True, 0.6), ("కోర్టు, కమిటీలు: చూశాడు", True, 1.6),
              ("బంగారు చీమలు: విన్నాడు", False, 2.8)), search="File:" + KUM_HALL)
B("saw", "నగరం, రాజు, కోర్టు... ఇవి అతను రాజధానిలో ఉండి చూసినవి.",
  "Nagaram, raaju, court... ivi athanu raajadhaanilo undi choosinavi.", 5, [
    P(KUM_POND + "#15")])
B("crops", "అతను సరిగ్గా చెప్పినవీ చాలా ఉన్నాయి. నీటి పారుదల వల్ల, ఏడాదికి రెండు పంటలు.",
  "Athanu sariggaa cheppinavee chaalaa unnaayi. Neeti paarudhala valla, edaadhiki rendu pantalu.", 5, [
    S("green paddy fields with a small irrigation channel running between them, a village beyond", "two harvests a year",
      "water in the channel, green rice, egrets", "wide shot, 28 mm lens", **{**CITY, "people": "farmers seen small and far away"})])
B("shape4", "ఇండియా ఆకారం నాలుగు వైపుల బొమ్మ లాంటిది అని రాశాడు. మ్యాప్ చూస్తే, నిజమే కదా.",
  "India aakaaram naalugu vaipula bomma laantidhi ani raashaadu. Map choosthe, nijame kadhaa.", 5,
  scene=geomap([([77.0, 30.5], "NORTH", 0.3), ([69.5, 22.5], "WEST", 1.0), ([88.0, 22.5], "EAST", 1.7), ([77.5, 8.2], "SOUTH", 2.4)]),
  search="File:" + KUM_TREE)
B("faraway", "చీమలు, ఒంటి కన్ను మనుషులు... ఇవి దూరం నుంచి విన్న కథలు.",
  "Cheemalu, onti kannu manushulu... ivi dhooram nunchi vinna kathalu.", 5, [
    S("far snowy mountains seen across a wide plain at dusk", "stories from far away",
      "a lone road, mist on the plain", "long-lens shot, 135 mm lens", **{**CITY, "people": "no people visible"})])
B("hindu", "ద హిందూలో ఒక రచయిత అన్నట్టు, పిచ్చి కథలు ఉన్నా, ఆ కాలానికి ఇదే బెస్ట్ ఆధారం.",
  "The Hindu lo oka rachayitha annattu, pichhi kathalu unnaa, aa kaalaaniki idhe best aadhaaram.", 5, [
    P(CAP)])
B("soil", "మరి అతను చూశాను అన్నవాటిలో నిజం ఎంత? దానికి జవాబు మట్టి కిందే ఉంది.",
  "Mari athanu choosaanu annavaatilo nijam entha? Dhaaniki javaabu matti kindhe undhi.", 5, [
    S("a cross-section of earth layers in a deep trench, a dark band of old wood near the bottom", "the answer lies under the soil",
      "brown, grey and black layers, roots, a small trowel", "medium shot, 50 mm lens", **DIG)])

# ================================================================ 6 THE CITY UNDER THE SOIL (and the ending)
b.look(search="File:" + KUM_BITS, **DIG)
B("remember", "ఎయిటీన్ సెవెంటీ సిక్స్ లో చెరువు దగ్గర దొరికిన ఆ దుంగలు గుర్తున్నాయా?",
  "Eighteen seventy six lo cheruvu dhaggara dhorikina aa dhungalu gurthunnaayaa?", 6, [
    S("the row of dark wooden posts in the muddy tank pit again, now seen from above", "back to the pit of 1876",
      "wet wood, mud, puddles reflecting sky", "high angle, 28 mm lens", **PIT)])
B("must", "అవి మెగస్తనీస్ చెప్పిన చెక్క గోడ అవశేషాలే అని, మెక్‌క్రిండిల్ తేల్చాడు.",
  "Avi Megasthenes cheppina chekka goda avasheshaale ani, McCrindle thelchaadu.", 6, [
    S("a tall log wall drawn as a faint ghost over a modern muddy pit, old wall and new ground in one view", "the wall he wrote about",
      "ghostly logs, wet posts below", "wide shot, 28 mm lens", **PIT)])
B("gateposts", "అక్కడే రెండు చెక్క స్తంభాలు, ఒక గేటు లాగా నిలబడి ఉన్నాయట.",
  "Akkade rendu chekka sthambhaalu, oka gate laagaa nilabadi unnaayata.", 6, [
    S("two tall wooden posts standing upright in a muddy pit with a gap between them like a doorway", "two gate posts",
      "black wood, mud up to their knees, sky above", "low angle, 24 mm lens", label="GATE POSTS", **PIT)])
B("tata", "నైంటీన్ ట్వెల్వ్ లో, బొంబాయికి చెందిన రతన్ టాటా ఏడాదికి ఇరవై వేల రూపాయలు ఇస్తానన్నాడు.",
  "Nineteen twelve lo, Bombaayiki chendhina Ratan Tata edaadhiki iravai vela roopaayalu isthaanannaadu.", 6, [
    S("an old ledger book and a pile of silver rupee coins on a colonial office desk", "money for the digging",
      "silver coins, inkwell, a brass desk lamp", "close-up, 85 mm lens",
      setting="a 1912 government office in Patna, wooden desk, tall shuttered window", people="no people visible",
      light="warm window light", grade="faded warm sepia, soft grain")], callout="20,000", callout_sub="రూపాయలు ఏడాదికి")
B("spooner", "ఆ పని స్పూనర్ అనే ఆర్కియాలజిస్ట్ కి ఇచ్చారు. చోటు, కుమ్రహార్.",
  "Aa pani Spooner ane archaeologist ki ichhaaru. Chotu, Kumrahar.", 6, [
    P(KUM_POND + "#8"), S("a long excavation trench with workers carrying baskets of earth up wooden ladders", "the dig at Kumrahar begins",
                   "baskets, ladders, heaps of soil", "wide shot, 28 mm lens", cue="కుమ్రహార్", label="KUMRAHAR, 1912")])
B("polish", "కుమ్రహార్‌లో తవ్వితే, అద్దంలా మెరిసే రాతి ముక్కలు దొరికాయి. ప్రతి కందకంలో.",
  "Kumrahar lo thavvithe, addhamlaa merise raathi mukkalu dhorikaayi. Prathi kandhakamlo.", 6, [
    P(KUM_BITS + "#18"), P(KUM_BITS2 + "#12", cue="ముక్కలు")])
B("many", "ముందు ఒక పెద్ద స్తంభం అనుకున్నారు. కానీ ముక్కలు మరీ ఎక్కువ, రంగులు కూడా వేరు.",
  "Mundhu oka pedda sthambham anukunnaaru. Kaani mukkalu maree ekkuva, rangulu koodaa veru.", 6,
  scene=check("KUMRAHAR, 1912-13", ("మెరిసే ముక్కలు: ప్రతి కందకంలో", True, 0.8), ("రంగులు: ఎరుపు నుంచి బూడిద", True, 2.0),
              ("ఒక్కటే స్తంభమా?", False, 3.2)), search="File:" + KUM_SHED + "#5")
B("building", "లెక్కలు వేస్తే తేలింది... ఇది ఒక్క స్తంభం కాదు, స్తంభాల మీద నిలిచిన పెద్ద భవనం.",
  "Lekkalu vesthe thelindhi... idhi okka sthambham kaadhu, sthambhaala meedha nilichina pedda bhavanam.", 6, [
    S("rows of smooth sandstone pillars standing in a grid in an open hall, a wooden roof above", "a hall of many pillars",
      "polished shafts, wooden beams, soft light", "wide shot, 24 mm lens", label="PILLARED HALL", te="స్తంభాల హాలు",
      **{**COURT, "people": "no people visible"})], reveal=True)
B("asiquote", "స్పూనర్ రిపోర్ట్ లో ఆ మాట ఇదే. మరి ఇంత పెద్ద భవనం ఏమైంది?",
  "Spooner report lo aa maata idhe. Mari intha pedda bhavanam emaindhi?", 6,
  scene=doc("Annual Report of the Archaeological Survey of India, 1912-13", "D. B. Spooner, ASI Annual Report 1912-13: " + ASI, "NOT ONE PILLAR",
            ["The inference was thus inevitable that the ground we were excavating covered the remains, not of one huge monolithic edict column, but of an extensive building of some sort"],
            "not of one huge monolithic edict column, but of an extensive building of some sort"),
  search="File:" + KUM_HALL)
B("80pillars", "తర్వాత తేలిన లెక్క: ఎనభై ఇసుకరాయి స్తంభాలు, పైన చెక్క పైకప్పు.",
  "Tharvaatha thelina lekka: enabhai isukaraayi sthambhaalu, paina chekka paikappu.", 6, [
    P(KUM_HALL + "#20")], callout="80", callout_sub="స్తంభాలు")
B("persep", "స్పూనర్ దీన్ని, పర్షియాలోని పర్సిపోలిస్ వంద స్తంభాల హాలుతో పోల్చాడు.",
  "Spooner dheenni, Persia loni Persepolis vandha sthambhaala haalutho polchaadu.", 6, [
    S("ruins of a great stone hall with many tall stone column stumps on a high terrace under a pale sky", "the hall he compared it with",
      "stone column bases, mountain behind, dry grass", "wide shot, 24 mm lens",
      setting="the ruins of an ancient Persian palace terrace in southern Iran, stone stairways and column bases", people="no people visible",
      light="soft daylight", grade="natural colours, realistic photograph")])
B("ash", "ఇంకో క్లూ. చాలా చోట్ల మందపాటి బూడిద పొరలు. అంటే ఆ భవనం మంటల్లో కాలిపోయిందేమో.",
  "Inko clue. Chaalaa chotla mandhapaati boodidha poralu. Ante aa bhavanam mantallo kaalipoyindhemo.", 6, [
    S("a trench wall showing a thick grey band of ash between brown earth layers", "the ash layer",
      "grey ash, charcoal flecks, a trowel stuck in the soil", "close-up, 50 mm lens", label="ASH LAYER", te="బూడిద పొర")])
B("1961", "నైంటీన్ సిక్స్టీ వన్ నుంచి మళ్ళీ తవ్వితే, ఇంకో నాలుగు స్తంభాలు బయటపడ్డాయి.",
  "Nineteen sixty one nunchi malli thavvithe, inko naalugu sthambhaalu bayatapaddaayi.", 6, [
    P(KUM_BITS2 + "#35")])
B("covered", "కానీ భూగర్భ నీళ్ళు పెరిగి, స్థలం మునుగుతోంది. అందుకే టూ థౌజండ్ ఫోర్ లో మళ్ళీ మట్టితో కప్పేశారు.",
  "Kaani bhoogarbha neellu perigi, sthalam munuguthondhi. Andhuke two thousand four lo malli mattitho kappeshaaru.", 6, [
    P(KUM_POND2 + "#20"), P(KUM_TREE + "#25", cue="మట్టితో")])
B("2024", "ట్వంటీ ట్వంటీ ఫోర్ లో, ఆర్కియాలజికల్ సర్వే ఆఫ్ ఇండియా మళ్ళీ బయటకు తీసే ప్రయత్నం మొదలుపెట్టింది.",
  "Twenty twenty four lo, Archaeological Survey of India malli bayataku theese prayathnam modhalupettindhi.", 6, [
    P(KUM_SHED + "#30")])
B("fahian", "మెగస్తనీస్ తర్వాత, ఈ రాజభవనాలు చూసిన ఇంకో అతిథి ఉన్నాడు. చైనా నుంచి ఫాహియాన్.",
  "Megasthenes tharvaatha, ee raajabhavanaalu choosina inko athithi unnaadu. China nunchi Fa-Hian.", 6, [
    S("a Buddhist pilgrim in a plain saffron robe walking with a staff toward old stone palace walls, seen from behind",
      "a pilgrim from China arrives", "dusty road, carved stone gateway, banyan tree", "wide shot from behind, 28 mm lens",
      **{**CITY, "people": "one Buddhist monk in a saffron robe seen only from behind"})])
B("400ad", "దాదాపు నాలుగు వందల ఏడీ లో. అశోకుడి భవనాలు చూసి, ఇవి మనుషులు కట్టినవి కావు అనుకున్నాడు.",
  "Dhaadhaapu naalugu vandhala AD lo. Ashokudi bhavanaalu choosi, ivi manushulu kattinavi kaavu anukunnaadu.", 6, [
    S("massive carved stone palace walls with finely carved window frames in evening light", "walls no man could build, he thought",
      "deep carvings of lotus and vines, huge stone blocks", "low angle, 24 mm lens", **{**CITY, "people": "no people visible"})])
B("genii", "అతని మాటల ప్రకారం, ఆ రాళ్ళని భూతాలు తెచ్చి పెట్టాయట. ఈ మాట కోట్ లో ఉంది.",
  "Athani maatala prakaaram, aa raallani bhoothaalu thechhi pettaayata. Ee maata quote lo undhi.", 6,
  scene=doc("Ancient India as described by Megasthenes and Arrian (1877)", "Fa-Hian, quoted by J. W. McCrindle, 1877, p. 207: " + MCC, "BUILT BY SPIRITS?",
            ["The palaces of the king which are in the city have walls of which the stones have been collected by the genii. "
             "The carvings and the sculptures which ornament the windows are such as this age could not make"],
            "such as this age could not make"),
  search="File:" + CAP)
B("700yrs", "అంటే, ఏడు వందల ఏళ్ళ తర్వాత కూడా, ఆ నగరం నిలబడే ఉంది.",
  "Ante, edu vandhala ella tharvaatha koodaa, aa nagaram nilabade undhi.", 6, [
    P(CAP2 + "#30")])
B("tally", "ఇప్పుడు లెక్క చూద్దాం. గ్రీకు అతిథి చెప్పిన చెక్క గోడ, మట్టి కింద దొరికింది.",
  "Ippudu lekka choodhdhaam. Greeku athithi cheppina chekka goda, matti kindha dhorikindhi.", 6,
  scene=check("WHAT THE SPADE SAYS", ("చెక్క గోడ: దొరికింది", True, 0.8), ("స్తంభాల భవనం: దొరికింది", True, 2.0),
              ("బంగారు చీమలు: కథ", False, 3.2)), search="File:" + KUM_BITS)
B("hall2", "మెరిసే రాతి స్తంభాల భవనం, కుమ్రహార్ లో దొరికింది.",
  "Merise raathi sthambhaala bhavanam, Kumrahar lo dhorikindhi.", 6, [
    P(KUM_BITS + "#10")])
B("word", "ఆరు కమిటీలు, పుట్టుకల లెక్కలు... వీటికి మన దగ్గర ఉన్నది అతని మాటే.",
  "Aaru committeelu, puttukala lekkalu... veetiki mana dhaggara unnadhi athani maate.", 6, [
    S("a single palm-leaf record lying on dark earth in a trench, half covered", "only his word remains",
      "dry palm leaf, soil grains, soft light", "close-up, 85 mm lens", **{**DIG, "people": "no people visible"})])
B("antsend", "బంగారం తవ్వే చీమలు? అది దూరం నుంచి విన్న ఒక కథ.",
  "Bangaaram thavve cheemalu? Adhi dhooram nunchi vinna oka katha.", 6, [
    S("a few ants walking over pale sand at sunset, no gold anywhere", "just ants after all",
      "sand ripples, long shadows", "macro close-up, 100 mm lens",
      setting="dry pale sandy ground", people="no people visible", light="low warm sunset light", grade="natural colours, realistic photograph")])
B("unknown", "కానీ ఒక విషయం మాత్రం, ఈ రోజుకీ ఎవరికీ తెలీదు.",
  "Kaani oka vishayam maathram, ee rojukee evarikee theleedhu.", 6, [
    P(KUM_POND + "#40")])
B("where", "చంద్రగుప్తుడి రాజధాని అంతా ఇప్పుడు ఎక్కడ? ఇంకా పాట్నా కింద నిద్రపోతోందా?",
  "Chandraguptudi raajadhaani anthaa ippudu ekkada? Inkaa Patna kindha nidhrapothondhaa?", 6, [
    S("a modern Indian city street at dusk drawn over faint buried wooden walls deep in the earth below, a cut-away view", "the old city sleeps below",
      "earth layers, old logs far below, street lamps above", "wide cut-away view, 24 mm lens",
      setting="a cut-away view of a city street in Bihar with the soil below shown in layers", people="no people visible",
      light="warm street lamps at dusk", grade="natural colours, realistic look")])
B("wellagain", "ఈ రోజు పాట్నాలో ఎవరైనా బావి తవ్వితే... ఆ దుంగ మళ్ళీ తగలొచ్చు.",
  "Ee roju Patnalo evarainaa baavi thavvithe... aa dhunga malli thagalochhu.", 6, [
    S("a spade cutting into dark wet soil at the bottom of a narrow well, the edge of an old wooden beam just showing",
      "the beam waits below", "wet soil, old black wood, a rope", "top-down close-up, 35 mm lens", hero=True, frm="still", clip=(
          "a spade rests in dark wet soil at the bottom of a narrow well, an old wooden beam edge showing.",
          "a little water seeps slowly from the soil around the wood.",
          "the water keeps seeping, nothing else moves, the light stays steady to the end.",
          "locked top-down camera", "slow seeping water only", "quiet dripping"), **{**PIT, "people": "no people visible"})])
B("thought", "రెండు వేల మూడు వందల ఏళ్ళ క్రితం, ఒక విదేశీయుడు మన రాజధాని చూసి నోరెళ్లబెట్టాడు.",
  "Rendu vela moodu vandhala ella kritham, oka videsheeyudu mana raajadhaani choosi norellabettaadu.", 6, [
    S("a Greek traveller in a white cloak standing on a riverbank looking at a long log-walled city at sunset, seen from behind",
      "the guest in wonder", "golden river, towers in silhouette", "wide shot from behind, 35 mm lens",
      **{**CITY, "people": "one Greek man in a white wool cloak seen only from behind"})])
B("waits", "ఆ నగరం ఇంకా, మట్టి కింద మన కోసం ఎదురుచూస్తోంది.",
  "Aa nagaram inkaa, matti kindha mana kosam edhuruchoosthondhi.", 6, [
    P(KUM_POND + "#22"), S("morning mist lying over a quiet green field and a still pond where the old city stood", "the old capital under the grass",
                   "mist, still water, trees", "wide shot, 24 mm lens", cue="మట్టి", **{**CITY, "people": "no people visible",
                                                                                   "setting": "a quiet green archaeological park in Patna, Bihar, with a pond and old trees"})])
B("subscribe", "మన మట్టి కింద దాగిన ఇలాంటి నిజమైన కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana matti kindha dhaagina ilaanti nijamaina kathala kosam, subscribe chesukondi.", 6, [
    P(KUM_SHED + "#15")])

# ================================================================ claims (quotes copied from the opened pages)
claims = [
    C("In the cold season of 1876, men digging a tank in Patna found, 12 to 15 feet down, a long brick wall and a line of wooden palisades beside it; "
      "two wooden posts 8 to 9 feet high looked like gate posts; McCrindle took them for the wooden wall of Megasthenes.",
      "tank beams report who remember must gateposts", "fact", [MCC, WAD, STR3],
      "Not far from the wall and almost parallel to it was found a line of palisades"),
    C("Megasthenes (in Strabo) describes Palibothra at the meeting of the Ganges and another river: 80 stadia long, 15 broad, a parallelogram "
      "surrounded by a wooden wall with openings for arrows, and a ditch in front for defence and the city's sewage.",
      "book wall rivers 80 stadion walk shape slits ditch sewer", "fact", [STR3, MCC],
      "surrounded by a wooden wall pierced with openings through which arrows may be discharged"),
    C("Arrian's version of Megasthenes adds a ditch six plethra (McCrindle: 600 feet) wide and 30 cubits deep, a wall with 570 towers and 64 gates.",
      "600ft cricket cubit towers imagine", "fact", [MCC, STR3],
      "and that the wall was crowned with five hundred and seventy towers and had four-and- sixty gates"),
    C("Megasthenes was sent by Seleucus Nicator as envoy to Sandrokottos (Chandragupta), king of the Prasii, whose capital was Palibothra (Pataliputra, now Patna), around 300 BC.",
      "seleucus sandro envoy 300bc patna", "fact", [MCC, HINDU],
      "sent his envoy, Megasthenes, to the court of Chandragupta Maurya in Patna around 300 BC"),
    C("Seleucus gave land to Chandragupta under a marriage contract and received 500 elephants in return.", "deal elephants", "fact", [STR3, MCC],
      "But Seleucus Nicator gave them to Sandrocottus in consequence of a marriage contract, and received in return five hundred elephants."),
    C("His work, the Indika, is lost; it survives only through quotations in later writers such as Strabo, Pliny and Arrian, and it was the main source of later writers on India.",
      "lost indika source gone quoted strabo whatsapp", "fact", [MCC, HINDU],
      "is available to us only through its quoted portions in other works but it is the best source for the India of 2,300 years ago"),
    C("In the 19th century the quoted passages were gathered into one collection; McCrindle published an English translation in 1877.", "schwan mccr", "fact", [MCC, HINDU],
      "is available to us only through its quoted portions in other works"),
    C("The identification of Sandrokottos with Chandragupta gave early Indian history its first date.", "date same", "fact", [MCC, HINDU],
      "supplying for the first time a date to early Indian history"),
    C("Waddell found traces of the old wooden walls at several places in Patna in 1892; villagers digging wells struck great beams 15 to 20 feet down and abandoned the wells.",
      "waddell wells scared wadquote", "fact", [WAD, MCC, STR3],
      "The great beams are found buried fifteen to twenty feet below the present surface level, when the villagers dig wells in particular places."),
    C("A royal road ran from the Indus to Palibothra, about 10,000 stadia.", "road map", "fact", [STR3, MCC], "and is a royal road of 10,000 stadia"),
    C("The city was run by six bodies of five members each: crafts; foreigners (lodging, watching, escorting, care when sick, burial, property sent to relatives); "
      "registration of births and deaths; trade, weights and measures (double tax for more than one commodity); sale of manufactured goods (new and old apart, a fine for mixing); "
      "collection of a tenth of the sale price, fraud punished by death.",
      "boards crafts foreign lodging sick property third strabo3 why trade double fifth phone tenth fraud list", "fact", [STR3, MCC],
      "The third class consists of those who inquire at what time and in what manner births and deaths take place"),
    C("Megasthenes says that in Sandrakottos' camp of 400,000 men the thefts reported on any day did not exceed 200 drachmae, among a people with no written laws who were ignorant of writing.",
      "thefts camp 200 nolaw memory births", "fact", [STR3, MCC],
      "which consisted of 400,000 men, did not witness on any day thefts reported, which exceeded the sum of two hundred drachmæ"),
    C("Writing did exist: Ashoka, third in succession from Chandragupta, had inscriptions cut on rock (e.g. at Dhauli) and on pillars.", "wrong ashoka didnt", "fact", [MCC, DRISHTI],
      "in his inscription on the rock at Dhauli in Katak, gives it the title of Metropolis"),
    C("They seldom went to law, made deposits without seals or witnesses, and left houses and property unguarded.", "court trust unguarded", "fact", [STR3, MCC],
      "They have no suits respecting pledges and deposits, nor do they require witnesses or seals, but make their deposits, and confide in one another. Their houses and property are unguarded."),
    C("Megasthenes divided Indians into seven castes (philosophers, farmers, herdsmen, artisans, soldiers, overseers, councillors).", "seven", "fact", [STR3, HINDU, MCC],
      "It is said that the Indians are divided into seven castes."),
    C("Megasthenes says no Indian is a slave; Onesicritus said this held only in the territory of Musicanus.", "slaves onesi debate", "disputed", [STR3, MCC],
      "Megasthenes says, that none of the Indians employ slaves. But, according to Onesicritus, this is peculiar to the people in the territory of Musicanus."),
    C("The king's person was guarded by women; soldiers stayed outside the gates; the king might not sleep in the daytime and changed his bed at night for fear of plots; "
      "he sat in court all day and was rubbed with pieces of wood by four attendants while hearing cases.",
      "women outside sleep allday massage massage2 king", "fact", [STR3, MCC],
      "This attention to his person consists of friction with pieces of wood, and he continues to listen to the cause, while the friction is performed by four attendants who surround him."),
    C("Strabo called Megasthenes untrustworthy: fables of men with ears large enough to sleep in, men without mouths, one-eyed men and gold-digging ants.",
      "ants ears nomouth liar strabo1 faraway antsend", "fact", [STR1, MCC],
      "No faith whatever can be placed in Deimachus and Megasthenes. They coined the fables concerning men with ears large enough to sleep in"),
    C("The Mahabharata's Sabha Parva tells of tribute of gold raised from the earth by ants, brought to Yudhishthira.", "mbh tribute heard", "legend", [HINDU, MBH],
      "heaps of gold measured in jars and raised from underneath the earth by ants and therefore called after these creatures"),
    C("Megasthenes wrote that most of the soil is irrigated and bears two crops a year, and that India is quadrilateral in shape.", "crops shape4", "fact", [MCC, HINDU],
      "is under irrigation, and consequently bears two crops in the course of the year"),
    C("A columnist in The Hindu calls the Indika the best source for the India of 2,300 years ago despite its wild claims.", "hindu", "fact", [HINDU, MCC],
      "is the best source for the India of 2,300 years ago despite some of its wild claims"),
    C("Ratan Tata of Bombay offered Rs 20,000 a year for the exploration of Pataliputra; D. B. Spooner led it from 1912.", "tata spooner", "fact", [ASI, DRISHTI],
      "announced his willingness to devote a sum of Es. 20,000 a year, for an unspecified number of years, to this purpose"),
    C("At Kumrahar polished pillar fragments turned up in every trench; there were too many, of different colours, for one column: it was an extensive pillared building.",
      "polish many building asiquote", "fact", [ASI, DRISHTI],
      "The inference was thus inevitable that the ground we were excavating covered the remains"),
    C("The Kumrahar hall is described as having 80 sandstone pillars and a wooden roof; the first excavation found one pillar and pits, thick ash layers suggest fire; "
      "four more pillars came up in 1961-65; the ASI covered the site with soil in 2004-05 because of rising water and in 2024 began to uncover it again.",
      "80pillars ash 1961 covered 2024", "fact", [DRISHTI, ASI],
      "The hall featured 80 sandstone pillars supporting a wooden roof and floor."),
    C("Spooner compared the hall with the Hall of a Hundred Columns at Persepolis.", "persep", "fact", [ASI, DRISHTI],
      "famous Hall of a Hundred Columns at Persepolis for purposes of comparison"),
    C("The Chinese pilgrim Fa-Hian saw the palaces at the beginning of the 5th century AD and wrote that their stones were collected by genii; "
      "the ruins now lie buried below modern Patna.", "fahian 400ad genii 700yrs where waits wellagain", "fact", [MCC, DRISHTI],
      "The palaces of the king which are in the city have walls of which the stones have been collected by the genii."),
]

for bt in b.beats:   # the coin's Commons name is too long for a beat's fallback search
    if len(bt["search"]) > 80:
        bt["search"] = "File:" + CAP
K = b.keys
b.write("pataliputra-greek-guest", {
    "topic": "Megasthenes and Pataliputra: a Greek envoy's account of the Mauryan capital (Indika)",
    "pick_of": "2026-12-29:pataliputra-greek-guest",
    "category": "history",
    "focus": "person",
    "angle": "1876: a tank dug in Patna hits buried timber; a Greek envoy had written 2,100 years before that the capital was ringed by a wooden wall. "
             "What Megasthenes saw, what he only heard, what the spade found. His book is lost: only quotes survive.",
    "title": "2,300 ఏళ్ళ క్రితం మన రాజధాని చూసి షాకైన గ్రీకు అతిథి! | Megasthenes Pataliputra Telugu",
    "title_b": "పాట్నా మట్టి కింద చెక్క గోడ?! | Pataliputra Mauryan Capital History Telugu",
    "search_te": "పాటలీపుత్ర చరిత్ర, మెగస్తనీస్ ఇండికా",
    "thumbnail_text": "2,300 ఏళ్ళ క్రితం|గ్రీకుడు ఏం చూశాడు?",
    "thumbnail_visual": "a tall wall of upright dark wooden logs with wooden towers beside a wide river at sunset, a lone traveller in a white cloak "
                        "seen from behind looking at it; one clear mystery detail: the row of buried log tops in the mud in the foreground",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "మట్టి కింద|చెక్క గోడ?!", "visual": "a muddy pit with a row of thick dark wooden beams standing in it, a spade leaning on one"},
        {"text": "570 బురుజుల|నగరం?", "visual": "a long log-walled city with many wooden towers along a river, seen from far away"}],
    "thumbnail_design": {
        "subject": "a Greek traveller of 300 BCE in a plain white wool cloak and leather sandals, holding a wax writing tablet, standing in three-quarter view "
                   "with his face lost in shadow under a hood, head to knees, the whole figure inside the frame with empty space on every side, "
                   "ordinary warm evening light, natural cream and brown colours, plain dark background",
        "subject_style": "figure",
        "scene": "realistic photograph of a tall wall of upright dark sal-wood logs with square wooden towers along the bank of a wide calm river, "
                 "ordinary evening sun, natural colours, wide angle, calm pale sky on the right",
        "big": [["PATALI", "white"], ["PUTRA", "yellow"]], "label": "GREEK అతిథి ఏం చూశాడు?", "tag": "PATNA  |  300 BCE",
        "chips": [["570", "TOWERS"], ["64", "GATES"]],
        "photos": [{"search": "File:" + KUM_BITS, "title_has": "Kumhrar - Patna (5)", "caption": "REAL: MAURYAN PILLARS"},
                   {"search": "File:" + CAP, "title_has": "Pataliputra capital, Bihar Museum", "caption": "REAL: FOUND IN PATNA"}]},
    "description": [
        "ఎయిటీన్ సెవెంటీ సిక్స్‌లో పాట్నాలో చెరువు తవ్వుతుంటే, పన్నెండు అడుగుల లోతులో చెక్క దుంగల వరస బయటపడింది. రెండు వేల మూడు వందల ఏళ్ళ క్రితం "
        "చంద్రగుప్త మౌర్యుడి రాజధాని పాటలీపుత్రకి వచ్చిన గ్రీకు దూత మెగస్తనీస్, ఈ నగరం చుట్టూ చెక్క గోడ ఉందని రాశాడు. అతని ఇండికా పుస్తకం పోయింది, ఇతరుల కోట్స్ మాత్రమే మిగిలాయి.",
        "ఐదు వందల డెబ్బై బురుజులు, అరవై నాలుగు గేట్లు, నగరాన్ని నడిపిన ఆరు కమిటీలు, పుట్టుక చావుల లెక్కలు, దొంగతనాలు లేని క్యాంప్, మహిళా కాపలా ఉన్న రాజు, బంగారం తవ్వే చీమల కథ, "
        "కుమ్రహార్‌లో బయటపడిన మెరిసే స్తంభాలు. ఏది అతను చూశాడో, ఏది విన్నాడో, ఏది మట్టి కింద దొరికిందో విడివిడిగా చెప్పాం.",
        "Megasthenes and Pataliputra in Telugu: a Greek envoy at the court of Chandragupta Maurya around 300 BCE described a capital on the Ganga ringed by a wooden wall "
        "with 570 towers and 64 gates, run by six boards that even recorded births and deaths. His Indika is lost and survives only in quotations; some of it is fable "
        "(gold-digging ants), and the video separates what he saw from what he heard. Then the spade: timber palisades under Patna (1876, Waddell 1892) and the polished "
        "pillared hall of Kumrahar (Spooner, 1912-13). Main sources: J. W. McCrindle, Ancient India as described by Megasthenes and Arrian (1877); Strabo, Geography "
        "(tr. Hamilton); L. A. Waddell, Report on the excavations at Pataliputra (1903); Archaeological Survey of India Annual Report 1912-13; The Hindu (2020)."],
    "tags": ["Megasthenes", "Megasthenes Telugu", "Pataliputra", "Pataliputra history Telugu", "Indica Megasthenes", "Chandragupta Maurya Telugu",
             "Mauryan empire Telugu", "Patna history", "Kumrahar", "ancient India Telugu", "Indian history Telugu", "Seleucus Chandragupta",
             "Telugu documentary", "Telugu history facts", "Ashoka Telugu"],
    "chapters": ["చెక్క దుంగలు", "గ్రీకు అతిథి", "చెక్క గోడల నగరం", "నగరాన్ని నడిపిన ముప్పై మంది", "దొంగలు లేని క్యాంప్", "బంగారం తవ్వే చీమలు",
                 "మట్టి కింద నగరం"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("J. W. McCrindle, Ancient India as described by Megasthenes and Arrian (1877), archive.org", MCC),
        ("Strabo, Geography vol. III, Book XV (tr. H. C. Hamilton), Project Gutenberg", STR3),
        ("Strabo, Geography vol. I, Book II (tr. H. C. Hamilton), Project Gutenberg", STR1),
        ("L. A. Waddell, Report on the excavations at Pataliputra (1903), archive.org", WAD),
        ("Archaeological Survey of India, Annual Report 1912-13 (D. B. Spooner), archive.org", ASI),
        ("Aakar Patel, Hercules lived here: Megasthenes's Indika, The Hindu (2020)", HINDU),
        ("80-pillar assembly hall of Kumhrar, Drishti IAS (Dec 2024)", DRISHTI),
        ("K. M. Ganguli, The Mahabharata, Sabha Parva, Project Gutenberg", MBH)]],
    "comment": "మెగస్తనీస్ చెప్పిన వాటిలో మీకు బాగా షాక్ ఇచ్చింది ఏది: పుట్టుకల లెక్కలా, మహిళా కాపలానా, బంగారు చీమలా? కామెంట్‌లో రాయండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["tank"], "to": K["lost"], "title": "పాట్నా మట్టి కింద చెక్క గోడ! | Pataliputra Wooden Wall Telugu",
         "comment": "నేల కింద ఆ చెక్క గోడ ఎవరు కట్టి ఉంటారు? మీ గెస్ ఏంటి?"},
        {"from": K["boards"], "to": K["cert"], "title": "2,300 ఏళ్ళ క్రితమే బర్త్ సర్టిఫికెట్?! | Megasthenes Telugu",
         "comment": "ఆ కాలంలో పుట్టుకలు ఎందుకు రాసి పెట్టేవారు అనుకుంటున్నారు?"},
        {"from": K["women"], "to": K["massage2"], "title": "రాజుకి కాపలా ఆడవాళ్ళే! | Chandragupta Maurya Telugu",
         "comment": "రాజు రోజూ పడక ఎందుకు మార్చేవాడు? మీరైతే ఏం చేసేవాళ్ళు?"},
        {"from": K["polish"], "to": K["asiquote"], "title": "ఒక్క స్తంభం కాదు... ఒక భవనం! | Kumrahar Mystery Telugu",
         "comment": "పాట్నా మట్టి కింద ఇంకా ఏం దాగి ఉండొచ్చు?"}],
    "more_shorts": [
        {"from": K["seleucus"], "to": K["indika"], "title": "500 ఏనుగులకి ఒక ఒప్పందం! | Seleucus Chandragupta Telugu",
         "comment": "భూమికి బదులు ఏనుగులు, ఈ డీల్ లో ఎవరు గెలిచారు అనుకుంటున్నారు?"},
        {"from": K["thefts"], "to": K["memory"], "title": "నాలుగు లక్షల మంది, దొంగతనాలే లేవా?! | Megasthenes Indica Telugu",
         "comment": "ఇది నిజమా, లేక గ్రీకుడి అతిశయోక్తా? మీరేమంటారు?"},
        {"from": K["reverse"], "to": K["heard"], "title": "బంగారం తవ్వే చీమలు?! | Megasthenes Fables Telugu",
         "comment": "ఈ కథ మహాభారతంలో కూడా ఉందని మీకు ముందే తెలుసా?"},
        {"from": K["waddell"], "to": K["wadquote"], "title": "బావి తవ్వితే దుంగలు! | Patna Buried City Telugu",
         "comment": "మీ ఊళ్ళో ఎప్పుడైనా తవ్వకాల్లో పాత వస్తువులు దొరికాయా?"}],
})
