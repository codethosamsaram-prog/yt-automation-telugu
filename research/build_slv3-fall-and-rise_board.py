"""Builds boards/queue/slv3-fall-and-rise.json (wish of the growth manager, 30 Dec 2026; space / ISRO).

    python research/build_slv3-fall-and-rise_board.py [queue_order]

ANGLE: one quest. 1979: the computer stops the launch, people overrule it, the rocket falls. 1980: the same team, the same pad, a cable that
will not come off a live rocket, and a technician who climbs the tower. Facts and clashes: research/briefs/slv3-fall-and-rise.md.
Real people are only named or shown in real photos: no AI likeness. Never "live telecast", never a date for a coming launch.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, doc, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 2
b = Board(avoid="text, letters, numbers, logos, flags, watermarks, cartoon look, neon glow, light beams, famous faces, modern giant rockets, space shuttles, side boosters")
S, C = b.ai, b.claim


def B(*a, search="", **k):
    """A beat; a Commons name too long for the board's search field is replaced there by the chapter's own (the shot keeps the full name)."""
    first = next((s["search"] for s in (a[4] if len(a) > 4 else None) or [] if s.get("search")), "")
    b.beat(*a, search=search or (first if first and len(first) <= 80 else b.cur["search"]), **k)


def P(name, cue=""):
    """One exact, looked-at Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, n, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": n, "pick": 1}


def clip(t0, t1, t2, cam, phys, snd):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm="still")


# ---- photos (all looked at, 2026-12-30)
PAD, LAUNCH, FAM = "SLV-3-construction.jpg", "SLV-3 launch.jpg", "ISRO rockets.JPG"
KAL, HOUSE, DHA, SAR = "A. P. J. Abdul Kalam.jpg", "APJ Abdul kalam house.jpg", "S Dhawan official Portrait ISRO.webp", "Dr. Vikram Sarabhai.jpg"
SMILE, THINK = "A. P. J. Abdul Kalam in 2008.jpg", "Kalam-Sapta.jpg"
SPEAK = "The former President, Dr. A.P.J. Abdul Kalam addressing at the celebration of National Technology Day, at BARC in Mumbai on May 11, 2008.jpg"
NIKE, THUMBA = "TERLS Nike Apache launch.png", "TERLS-01.jpg"
ROAD, DRY, BOAT, SHORE, LAKE = ("Road leading to ISRO SDSC SHAR.jpg", "Barren land (2006).jpg", "Three men on a boat (Sriharikota, Andhra Pradesh, India) 2006.jpg",
    "India - Pulicat Lake - 020 - the ocean-side of the barrier islands (1181580511).jpg", "India - Pulicat Lake - 023 - lake landscape.jpg")
ISSA, ISSB, ISLE, FLAM = "ISS016-E-34955 - View of India.jpg", "ISS065-E-78009 - View of Earth.jpg", "Satish Dhawan Space Centre, India by Planet Labs.jpg", "Greater Flamingo at Pulicat Lake.jpg"
GAS1, GAS2 = "Nitrogen dioxide gas.jpg", "Nitrogen dioxide.jpg"
INDIRA, PSLV, MOX, ASLV = ("Dr V K Iya with Indira Gandhi.jpg", "PSLVC61 at FLP.webp",
    "A view of Mission Operations Complex 1 (MOX-1) at ISTRAC, Peenya before commencement of fourth orbit raising burn for Chandrayaan-2.jpg", "ASLV-D2 at pad.jpg")
BALLOON, EXH = "Balloon fully inflated.jpg", "Vikram Sarabhai Space Exhibition.JPG"

# ---- sources
DO, MM, SC = "https://dailyo.in/politics/slv-3-isro-apj-abdul-kalam-16388", "https://madrasmusings.com/vol-28-no-1/sriharikota-days/", "https://scroll.in/article/892545/scroll_in"
AN, NI = "https://blog.aerospacenerd.com/p/lessons-learnt-first-flight-slv-3", "http://eprints.nias.res.in/1348/1/2016-Rajaram-Nagappa-Astropolitics.pdf"
FP = "https://www.freepressjournal.in/india/when-former-president-dr-kalam-talked-about-failure-post-the-1979-space-mission"
KS = "https://presidentofindia.nic.in/dr-apj-abdul-kalam/speeches/laying-foundation-stone-isro-training-complex-and-presentation"
KA = "https://presidentofindia.nic.in/dr-apj-abdul-kalam/speeches/address-memebers-isro-community-satish-dhawan-space-centre"
HI, BI, WI = "https://www.inkl.com/news/an-event-that-gained-india-a-membership-in-space-club", "https://thebetterindia.com/191495/isro-first-rocket-r-aravamudan-vikram-sarabhai-apj-abdul-kalam-history-india", "https://science.thewire.in/?p=7397"
I1, I2, SL, RS, RT = ("https://www.isro.gov.in/mission_SLV_3E1.html", "https://www.isro.gov.in/mission_SLV_3E2.html", "https://www.isro.gov.in/SLV.html",
    "https://www.isro.gov.in/RohiniSatellite_RS_1.html", "https://www.isro.gov.in/RohiniTechnologyPayload.html")
WK = "https://en.wikipedia.org/wiki/Satellite_Launch_Vehicle"
# archived copies: GitHub's computers cannot open the two newspaper pages themselves
SA, FA = "https://web.archive.org/web/20241207184232/https://scroll.in/article/892545/scroll_in", "https://web.archive.org/web/20221018052954/https://www.freepressjournal.in/india/when-former-president-dr-kalam-talked-about-failure-post-the-1979-space-mission"
NJ = "https://doi.org/10.1080/14777622.2016.1244877"   # the same paper as NI, at the journal
BA, BS = "https://books.google.com/books?id=Xe8VDgAAQBAJ", "https://books.google.com/books?id=fgVnDwAAQBAJ"   # the two insider books themselves: Aravamudan; Sandlas
WF, WG = "https://archive.org/details/kalam-wings-of-fire", "https://books.google.com/books?id=c3qmIZtWUjAC"   # Kalam, Wings of Fire (read 2026-12-30)
AI = "https://presidentofindia.nic.in/dr-apj-abdul-kalam/speeches/address-foundation-day-and-golden-jubilee-celebrations-all-india"
ID = "https://www.indiandefensenews.in/2019/10/dr-apj-abdul-kalams-birthday-when.html"

# ---- looks
TOWER = dict(setting="a flat sandy launch site on the Andhra coast in 1980, casuarina trees, grey sea behind, one steel lattice launch tower", weather="heavy rain clouds, damp sea wind",
             light="soft grey early morning light", grade="faded 1980 colour film, soft grain, muted green and grey", people="one Indian technician in a khaki shirt and trousers, seen from behind and far away, face not visible")
BLOCK = dict(setting="a concrete launch control room in India around 1979, steel consoles with round dials, small green screens, paper rolls, ceiling fans", weather="still air indoors",
             light="white tube lights and soft green screen light", grade="faded 1970s colour film, green and cream", people="Indian engineers in half-sleeve shirts seen only from behind, faces not visible")
FIELD = dict(setting="a flat sandy launch pad beside the sea in Andhra in 1979, steel tower, casuarina trees", weather="clear humid morning, light sea wind", light="low golden early sun",
             grade="faded 1970s colour film, warm and natural", people="no people visible")
SEA = dict(setting="the open Bay of Bengal far from land", weather="light wind, long slow swell", light="flat morning light under thin cloud", grade="muted blue-grey, natural documentary look", people="no people visible")
SHOP = dict(setting="a small bright rocket workshop in Kerala in the late 1970s, steel benches, drawing boards, palm trees outside the window", weather="humid afternoon", light="window light and one tube light",
            grade="faded 1970s colour film, cream and blue", people="Indian engineers in half-sleeve shirts seen from behind, faces not visible")
STATION = dict(setting="a small radio tracking station on a green hill near Trivandrum in 1980, one dish antenna, racks of receivers", weather="thin monsoon cloud", light="grey daylight through a window and small dial lamps",
               grade="faded 1980 colour film, soft green and grey", people="one radio operator with headphones seen from behind, face not visible")
SKY = dict(setting="high above the Earth, black space over a blue curved horizon with white monsoon clouds", weather="no air, still vacuum", light="hard white sunlight from one side, steady to the end",
           grade="natural blue and black, realistic space photo look", people="no people visible")
ROCKET = "a slim tall plain white four-stage rocket about one metre thick with four small fins at its base, no side boosters"

# ================================================================ 0 the climb
b.look(search="File:" + PAD, **TOWER)
B("climb", "పేలడానికి రెడీగా ఉన్న రాకెట్ పక్కన... ఒక మనిషి అరవై అడుగుల టవర్ ఎక్కుతున్నాడు.", "Peladaaniki ready gaa unna rocket pakkana... oka manishi aravai adugula tower ekkuthunnaadu.", 0, [
    S("one small man climbing a steel lattice ladder beside " + ROCKET, "alone beside a live rocket", "wet steel rungs, thick black cables, low clouds", "low wide shot looking up, 24 mm lens", hero=True, label="LIVE ROCKET!",
      **clip("a small man holds a steel ladder beside the tall white rocket.", "the man climbs two rungs with steady hands and feet.", "the man reaches toward a thick black cable, clouds drift behind.", "slow tilt up", "careful heavy climbing, loose shirt in the wind", "sea wind, soft metal creak")),
    P(PAD, cue="మనిషి")])
B("bapiah", "అతని పేరు బాపయ్య. శ్రీహరికోటలో ఒక టెక్నీషియన్.", "Athani peru Bapayya. Sriharikota lo oka technician.", 0, [P(ISLE)])
B("proof", "ఆ రోజు అక్కడే ఉన్న ఇస్రో ఇంజనీర్ రాసిన మాట చూడండి.", "Aa roju akkade unna ISRO engineer raasina maata choodandi.", 0,
  scene=doc("ISRO: A Personal History, by R. Aravamudan", DO, "AN ISRO ENGINEER WHO WAS THERE", ["Bapiah quickly climbed the tower and gave the cable a hefty kick"], "a hefty kick"), search="File:" + PAD, reveal=True)
B("stuck", "రాకెట్‌కి కట్టిన ఒక బరువైన కేబుల్ ఊడి రాలేదు. లాంచ్ ఆగిపోయింది.", "Rocket ki kattina oka baruvaina cable oodi raaledu. Launch aagipoyindi.", 0, [
    S("a thick black cable with a heavy metal plug stuck firmly in the side of a white rocket", "the one cable that would not let go", "scratched metal plug, rain drops, bolts", "tight close-up, 85 mm lens")])
B("why0", "అందరి గుండెల్లో ఒకటే భయం. పదకొండు నెలల ముందు, ఇదే చోట వాళ్ళ రాకెట్ సముద్రంలో పడిపోయింది.", "Andari gundello okate bhayam. Padakondu nelala mundu, ide chota vaalla rocket samudramlo padipoyindi.", 0, [
    P(SHORE), S("a wide empty grey sea with a thin trail of white smoke fading above it", "where the first one went", "long swell, one thin broken smoke line", "wide shot, 35 mm lens", cue="సముద్రంలో", **SEA)])
B("warn0", "అప్పుడు కంప్యూటర్ వద్దని ఆపింది. మనుషులు వినలేదు.", "Appudu computer vaddani aapindi. Manushulu vinaledu.", 0, [
    S("a row of old steel consoles with one small red lamp glowing among dark ones", "one red lamp said stop", "round dials, worn switches, paper roll", "close-up, 85 mm lens", label="COMPUTER SAID STOP", **BLOCK)], reveal=True)
B("warm", "మొదటి రాకెట్ ఎందుకు పడిందో, కలిసి వెతుకుదాం. మరి ఈ రాకెట్ ఎగిరిందా?", "Modati rocket enduku padindo, kalisi vethukudaam. Mari ee rocket egirindaa?", 0, [P(LAUNCH)])

# ================================================================ 1 a rocket of our own
b.look(search="File:" + THUMBA, **SHOP)
B("foreign", "నైన్టీన్ సిక్స్టీ త్రీలో, కేరళ తీరం నుంచి మొదటి రాకెట్ ఎగిరింది. కానీ అది మనది కాదు.", "Nineteen sixty three lo, Kerala theeram nunchi modati rocket egirindi. Kaani adi manadi kaadu.", 1, [P(NIKE), P(THUMBA, cue="కానీ")])
B("dream", "మన శాటిలైట్, మన రాకెట్ మీదే వెళ్ళాలి. ఆ కల విక్రమ్ సారాభాయ్‌ది.", "Mana satellite, mana rocket meede vellaali. Aa kala Vikram Sarabhai di.", 1, [P(SAR)])
B("gone", "డిసెంబర్ నైన్టీన్ సెవెంటీ వన్‌లో, ఆయన హఠాత్తుగా చనిపోయారు. కల మాత్రం మిగిలింది.", "December nineteen seventy one lo, aayana hataatthugaa chanipoyaaru. Kala maathram migilindi.", 1, [
    S("an empty wooden chair before a desk with rolled rocket drawings", "the chair is empty, the drawings remain", "rolled paper, pencil, soft dust in window light", "medium shot, 50 mm lens", people="no people visible")])
B("two", "ఆ కలని ఇద్దరు భుజాన వేసుకున్నారు. ఇస్రో ఛైర్మన్ సతీశ్ ధావన్, ప్రాజెక్ట్ డైరెక్టర్ అబ్దుల్ కలాం.", "Aa kalani iddaru bhujaana vesukunnaaru. ISRO chairman Satish Dhawan, project director Abdul Kalam.", 1, [P(DHA), P(KAL, cue="ప్రాజెక్ట్")])
B("boy", "కలాం రామేశ్వరంలో పుట్టిన ఒక మామూలు ఇంటి అబ్బాయి.", "Kalam Rameswaram lo puttina oka maamoolu inti abbaayi.", 1, [P(HOUSE)])
B("slv", "రాకెట్ పేరు ఎస్ ఎల్ వీ త్రీ. ఎత్తు ఇరవై రెండు మీటర్లు, అంటే ఏడంతస్తుల బిల్డింగ్ అంత.", "Rocket peru S L V three. Etthu iravai rendu meetarlu, ante edanthasthula building antha.", 1, None,
  doc("Satellite Launch Vehicle-3 (SLV-3)", SL, "ISRO", ["an all solid, four stage vehicle weighing 17 tonnes with a height of 22m"], "17 tonnes with a height of 22m"), search="File:" + FAM)
B("family", "ఇప్పటి పెద్ద రాకెట్ల పక్కన పెడితే, ఇది చిన్న తమ్ముడిలా కనిపిస్తుంది.", "Ippati pedda rocketla pakkana pedithe, idi chinna thammudilaa kanipisthundi.", 1, [P(FAM)])
B("forty", "మోయగలిగేది నలభై కిలోలే. ఒక బియ్యం బస్తా, పైన ఇంకో అర బస్తా.", "Moyagaligedi nalabhai kilole. Oka biyyam basthaa, paina inko ara basthaa.", 1, [
    S("one full jute rice sack and one half-full jute sack standing side by side on a stone floor", "all that weight for one launch", "coarse jute weave, a few spilled rice grains", "medium close shot, 50 mm lens",
      setting="a small Telugu rice shop", weather="dry warm air", light="soft daylight from the door", grade="warm brown and cream, real photo look", people="no people visible")])
B("tools", "చేతిలో ఉన్నవి డ్రాయింగ్ బోర్డులు, మెకానికల్ క్యాలిక్యులేటర్లు, పంచ్ కార్డ్ కంప్యూటర్లు.", "Chethilo unnavi drawing boardlu, mechanical calculatorlu, punch card computerlu.", 1, None,
  check("ROCKET TOOLS, 1973", ("DRAWING BOARD", True, 0.6), ("HAND CALCULATOR", True, 1.8), ("PUNCH CARDS", True, 3.0)), search="File:" + EXH)
B("home", "పన్నెండు వందల మంది టీమ్. అందులో ఫారిన్‌లో చదివినవాళ్ళు, వేళ్ళ మీద లెక్కపెట్టేంత మందే.", "Pannendu vandala mandi team. Andulo foreign lo chadivinavaallu, vella meeda lekkapettentha mande.", 1, [
    S("a big group of young engineers walking out of a simple workshop gate at the end of the day", "home-grown engineers", "lunch boxes, bicycles, palm trees", "wide shot from behind, 35 mm lens")])
B("fire", "దారి సులువుగా లేదు. మే నైన్టీన్ సెవెంటీ ఎయిట్‌లో, ఒక టెస్ట్‌కి ముందు యాసిడ్ లైన్‌లో తేడా వచ్చింది.", "Daari suluvugaa ledu. May nineteen seventy eight lo, oka test ki mundu acid line lo thedaa vachindi.", 1, [
    S("orange-brown vapour curling from a steel pipe joint in an empty test shed", "one small leak", "wet steel joint, stained concrete floor", "close-up, 85 mm lens", people="no people visible"), P(GAS1, cue="యాసిడ్")])
B("burn", "ఒక్కసారిగా పేలుడు! ఆరుగురికి తీవ్రంగా కాలిన గాయాలు అయ్యాయి.", "Okkasaarigaa peludu! Aaruguriki theevramgaa kaalina gaayaalu ayyaayi.", 1, [
    S("a dark empty test shed with a blackened wall and thin smoke rising after a fire", "after the blast", "soot marks, bent sheet metal, wet floor", "wide shot, 28 mm lens", people="no people visible")])
B("remember", "ఆ యాసిడ్‌ని గుర్తుపెట్టుకోండి. ఈ కథలో అది మళ్ళీ వస్తుంది.", "Aa acid ni gurthupettukondi. Ee kathalo adi mallee vasthundi.", 1, [P(GAS2)])
B("site", "లాంచ్ కోసం ఎంచుకున్న చోటు మన ఆంధ్ర తీరంలోని శ్రీహరికోట. ఒక పక్క సముద్రం, ఇంకో పక్క పులికాట్ సరస్సు.", "Launch kosam enchukunna chotu mana Andhra theeramloni Sriharikota. Oka pakka samudram, inko pakka Pulicat sarassu.", 1, None,
  geomap([((80.23, 13.72), "SRIHARIKOTA", 0.4), ((76.87, 8.53), "THUMBA", 1.4), ((80.27, 13.08), "CHENNAI", 2.2)], [((76.87, 8.53), (80.23, 13.72), 1.8)]), search="File:" + ISSB)

# ================================================================ 2 the computer said no
b.look(search="File:" + PAD, **FIELD)
B("dday", "శ్రీహరికోటలో రాకెట్ రెడీగా నిలబడి ఉంది. ఆగస్ట్ పది, నైన్టీన్ సెవెంటీ నైన్, ఉదయం.", "Sriharikota lo rocket ready gaa nilabadi undi. August padi, nineteen seventy nine, udayam.", 2, [
    S(ROCKET + " standing beside a steel tower at sunrise", "the first morning", "low sun on white metal, long shadow on sand", "wide establishing shot, 28 mm lens", label="10 AUGUST 1979"), F("sea waves", 1, SHORE, cue="ఉదయం")])
B("ten", "ఏళ్ళ తరబడి పడ్డ కష్టం, ఈ ఒక్క ఉదయం తేలిపోతుంది.", "Ella tharabadi padda kashtam, ee okka udayam thelipothundi.", 2, [S("a pair of worn hands tightening one last bolt on the fin of a white rocket", "the last bolt", "steel spanner, oil marks, white paint", "close-up, 85 mm lens", people="two adult hands only, no face")])
B("count", "కౌంట్‌డౌన్ నడుస్తోంది. నాలుగు నిమిషాలు, మూడు, రెండు, ఒకటి...", "Countdown nadusthondi. Naalugu nimishaalu, moodu, rendu, okati...", 2, [
    S("a row of engineers sitting still before round dials and small green screens", "nobody speaks", "worn switches, paper rolls, one ceiling fan", "medium shot from behind, 35 mm lens", **BLOCK,
      **clip("engineers sit still before green screens and dials.", "the needles on two dials tremble slightly.", "one engineer leans slowly forward toward the screen.", "slow push forward", "small natural movements, papers stay still", "low electric hum, fan"))])
B("hold", "సరిగ్గా నలభై సెకన్ల ముందు, కంప్యూటర్ ఆపేసింది. లాంచ్ చేయొద్దు!", "Sariggaa nalabhai secondla mundu, computer aapesindi. Launch cheyoddu!", 2,
  scene=doc("When Former President Dr Kalam talked about failure", FP, "ABDUL KALAM REMEMBERS, 2013", ["the computer put it on hold, don't launch it"], "don't launch it"), search="File:" + KAL, reveal=True)
B("who", "ఇప్పుడు నిర్ణయం ఒక్క మనిషి చేతిలో ఉంది. మిషన్ డైరెక్టర్ కలాం.", "Ippudu nirnayam okka manishi chethilo undi. Mission director Kalam.", 2, [P(KAL + "#8")])
B("experts", "వెనక ఆరుగురు ఎక్స్‌పర్ట్స్ స్క్రీన్లు చూస్తున్నారు. కంట్రోల్ సిస్టమ్‌లో ఏదో తేడా ఉందన్నారు.", "Venaka aaruguru experts screenlu choosthunnaaru. Control system lo edo thedaa undannaaru.", 2, [
    S("six engineers standing close together behind a console looking at one small green screen", "six people, one screen", "rolled sleeves, pencils, tense shoulders", "medium shot from behind, 50 mm lens", **BLOCK)])
B("enough", "ప్రెషర్ తగ్గుతోంది. కానీ మిగిలింది సరిపోతుందని స్పెషలిస్ట్‌లు లెక్కేశారు.", "Pressure thagguthondi. Kaani migilindi saripothundani specialistlu lekkesaaru.", 2, [
    S("a round pressure gauge with a thin needle resting lower than the middle", "falling, but is it enough?", "scratched glass, brass ring, plain dial with small marks only", "macro close-up, 100 mm lens", **BLOCK)])
B("choice", "మీరైతే ఏం చేసేవాళ్లు? ఆపేస్తారా, ఎగరేస్తారా?", "Meeraithe em chesevaallu? Aapesthaaraa, egaresthaaraa?", 2, None,
  check("T MINUS 40 SECONDS", ("COMPUTER: STOP", False, 0.3), ("SPECIALISTS: ENOUGH", True, 1.2), ("DIRECTOR: GO?", True, 2.1)), search="File:" + PAD)
B("bypass", "కలాం కంప్యూటర్‌ని పక్కన పెట్టారు. లాంచ్! మరి గెలిచింది మనిషా, కంప్యూటరా?", "Kalam computer ni pakkana pettaaru. Launch! Mari gelichindi manishaa, computeraa?", 2, [
    S("a hand in a half-sleeve shirt turning a worn metal key switch on a steel console", "the human says go", "scratched steel, small lamps", "tight close-up, 100 mm lens", **{**BLOCK, "people": "one adult hand only, no face"}),
    P(LAUNCH + "#40", cue="లాంచ్")], reveal=True)
B("rise", "మంటలు చిమ్ముతూ రాకెట్ పైకి లేచింది. మొదటి స్టేజ్ అద్భుతంగా పనిచేసింది.", "Mantalu chimmuthoo rocket paiki lechindi. Modati stage adbhuthamgaa panichesindi.", 2, [
    S(ROCKET + " lifting off from a sandy pad with bright flame and thick white smoke", "the first stage works", "rolling smoke, bent trees, bright flame", "wide shot, 35 mm lens", hero=True,
      **clip("the white rocket stands in bright flame and smoke.", "the rocket rises straight up, smoke spreads over the sand.", "the rocket climbs out of the top of the frame.", "locked camera", "fast steady rise, heavy rolling smoke", "deep long roar"))])
B("second", "రెండో స్టేజ్ మొదలైంది. అంతే, కథ అడ్డం తిరిగింది. రాకెట్ పిచ్చిగా దొర్లుతోంది!", "Rendo stage modalaindi. Anthe, katha addam thirigindi. Rocket pichigaa dorluthondi!", 2, [
    S("a slim white rocket stage tilted sideways high in a deep blue sky, its white smoke trail curling into a loop", "it lost its balance", "one bright small flame, curling smoke", "long lens shot from the ground, 200 mm lens", people="no people visible")], reveal=True)
B("sim", "కర్రని వేలి మీద నిలబెట్టినట్టు. చెయ్యి కదపకపోతే, కర్ర పడిపోవాల్సిందే.", "Karrani veli meeda nilabettinattu. Cheyyi kadapakapothe, karra padipovaalsinde.", 2, [
    S("a long thin bamboo stick balanced upright on one fingertip, leaning slightly", "balance needs a moving hand", "smooth bamboo, one steady finger", "close-up from the side, 85 mm lens", setting="a Telugu village lane", weather="calm evening", light="soft evening sun",
      grade="warm natural colours, real photo look", people="one teenage boy's hand only, no face")])
B("fall", "మూడు వందల పదిహేడు సెకన్లు. అంతే, కల మొత్తం బంగాళాఖాతంలో కలిసిపోయింది.", "Moodu vandala padihedu secondlu. Anthe, kala mottham Bangaalaakhaatamlo kalisipoyindi.", 2, [
    S("a tall column of white water rising from a grey open sea", "317 seconds after launch", "heavy spray, dark swell, empty horizon", "wide shot, 50 mm lens", label="317 SECONDS", **SEA,
      **clip("a tall white splash stands on the grey sea.", "the water column falls back slowly in heavy spray.", "rings spread over the dark swell.", "locked camera", "heavy falling water", "deep splash, wind"))])
B("dist", "శ్రీహరికోట నుంచి, దాదాపు ఐదు వందల అరవై కిలోమీటర్ల దూరంలో.", "Sriharikota nunchi, daadaapu aidu vandala aravai kilometerla dooramlo.", 2, None,
  geomap([((80.23, 13.72), "SRIHARIKOTA", 0.3), ((84.4, 10.8), "SPLASH", 1.3)], [((80.23, 13.72), (84.4, 10.8), 0.7)]), search="File:" + ISSB)

# ================================================================ 3 who takes the blame
b.look(search="File:" + DHA, **BLOCK)
B("press", "కలాం గుర్తుచేసుకున్నట్టు, బయట గది నిండా జర్నలిస్టులు. ప్రశ్నలు కత్తుల్లా వస్తున్నాయి.", "Kalam gurthuchesukunnattu, bayata gadi nindaa journalistulu. Prashnalu katthullaa vasthunnaayi.", 3, [
    S("a crowded plain room with rows of reporters holding notebooks and old cameras, seen from behind", "every question hurts", "flash bulbs, notebooks, ceiling fan", "wide shot from the back of the room, 28 mm lens",
      setting="a simple meeting room in India in 1979, wooden chairs, one long table", people="reporters in 1970s clothes seen from behind, faces not visible")])
B("dread", "కోట్ల రూపాయల రాకెట్ సముద్రంలో ఉంది. తప్పు ఎవరిది అంటే ఏం చెప్పాలి?", "Kotla roopaayala rocket samudramlo undi. Thappu evaridi ante em cheppaali?", 3, [P(SHORE + "#35")])
B("dhawan", "అప్పుడు ఛైర్మన్ ధావన్ లేచారు. ఈ రోజు నేను మాట్లాడతాను అన్నారు.", "Appudu chairman Dhawan lechaaru. Ee roju nenu maatlaadathaanu annaaru.", 3, [P(DHA)])
B("tumble", "మనం తడబడ్డాం... కానీ బోర్లా పడిపోలేదు!", "Manam thadabaddaam... kaani borlaa padipoledu!", 3,
  scene=doc("Speech of President A.P.J. Abdul Kalam", KS, "SATISH DHAWAN, AS KALAM TOLD IT", ["We have tumbled but not fallen flat."], "tumbled but not fallen flat"), search="File:" + DHA, reveal=True)
B("noblame", "ఒక్క మాటలో చెప్పాలంటే, కలాం పేరు కానీ, టీమ్ పేరు కానీ, ఆయన తప్పు పట్టనే లేదు.", "Okka maatalo cheppaalante, Kalam peru kaani, team peru kaani, aayana thappu pattane ledu.", 3, [
    S("an older man in a dark suit standing in front of a line of younger engineers like a wall, all seen from behind", "he stood in front of them", "straight shoulders, quiet room", "medium shot from behind, 35 mm lens", people="adults seen only from behind, faces not visible")])
B("own", "లీడర్ అంటే ఎవరో, ఆ రోజు కలాం నేర్చుకున్నారు. ఓటమి తనది, గెలుపు టీమ్‌ది.", "Leader ante evaro, aa roju Kalam nerchukunnaaru. Otami thanadi, gelupu team di.", 3, [P(SPEAK)])
B("clash", "ఒక చిన్న తేడా కూడా చెప్పాలి. జర్నలిస్టులని లోపలికే రానివ్వలేదని, ఇంకో ఇంజనీర్ రాశారు.", "Oka chinna thedaa kooda cheppaali. Journalistulani lopalike raanivvaledani, inko engineer raasaaru.", 3, [P(ROAD)])
B("same", "మీటింగ్ ఎక్కడ జరిగినా, ఇద్దరూ చెప్పిన విషయం ఒకటే. నింద మొత్తం ధావన్ మోశారు.", "Meeting ekkada jariginaa, iddaroo cheppina vishayam okate. Ninda mottham Dhawan mosaaru.", 3, None,
  check("AFTER THE FALL", ("44 MAIN SYSTEMS", True, 0.3), ("36 WORKED WELL", True, 1.1), ("SATELLITE IN ORBIT", False, 1.9)), search="File:" + DHA)
B("thirtysix", "ఇంకో నిజం కూడా ఉంది. నలభై నాలుగు ముఖ్యమైన సిస్టమ్స్‌లో, ముప్పై ఆరు బాగానే పనిచేశాయి.", "Inko nijam kooda undi. Nalabhai naalugu mukhyamaina systems lo, muppai aaru baagaane panichesaayi.", 3, [
    S("a long steel bench with many small rocket parts laid out in neat rows, a few set apart on a cloth", "most of it worked", "machined metal, tags without writing", "high three-quarter angle, 35 mm lens", **{**SHOP, "people": "no people visible"})])
B("slvjoke", "బయట మాత్రం జోకులు ఆగలేదు. పిల్లల స్కూల్లో దానికి పెట్టిన పేరు... సీ లవింగ్ వెహికల్!", "Bayata maathram jokulu aagaledu. Pillala school lo daaniki pettina peru... Sea Loving Vehicle!", 3,
  scene=doc("ISRO: A Personal History, by R. Aravamudan", DO, "S-L-V: THE SCHOOL JOKE", ["In their school the SLV had been dubbed the Sea Loving Vehicle."], "Sea Loving Vehicle"), search="File:" + LAKE)
B("sealove", "అంటే, సముద్రాన్ని ప్రేమించే రాకెట్ అని. ఆ ఇంజనీర్ సొంత కొడుకులే అది విన్నారు.", "Ante, samudraanni preminche rocket ani. Aa engineer sontha kodukule adi vinnaaru.", 3, [
    S("two small Indian school boys in uniform walking home on a village road with their heads down", "even the children heard it", "cloth school bags, dust, long shadows", "wide shot from behind, 50 mm lens", setting="a quiet palm-lined road in Trivandrum in 1979", weather="warm evening",
      light="low evening sun", people="two school boys seen from behind, faces not visible")])
B("find", "కానీ అసలు కథ ఇక్కడే మొదలైంది. రాకెట్‌ని పడేసింది ఎవరు?", "Kaani asalu katha ikkade modalaindi. Rocket ni padesindi evaru?", 3, [P(DRY)])

# ================================================================ 4 the thief on the pad
b.look(search="File:" + GAS2, **FIELD)
B("film", "ఇంజనీర్లు డిటెక్టివ్‌ల్లా మారారు. లాంచ్‌ని రికార్డ్ చేసిన ఒకే ఒక కలర్ ఫిల్మ్‌ని మళ్ళీ చూశారు.", "Engineerlu detectivellaa maaraaru. Launch ni record chesina oke oka colour film ni mallee choosaaru.", 4, [
    S("an old film projector throwing light in a dark room, engineers sitting before a white screen", "one roll of colour film", "film reel, dust in the light, wooden chairs", "medium shot from behind, 35 mm lens", **{**BLOCK, "light": "only the projector light", "setting": "a small dark meeting room in India in 1979"})])
B("fumes", "ఒక మూల నుంచి నారింజ రంగు పొగ వస్తోంది. లాంచ్‌కి ముందే!", "Oka moola nunchi naarinja rangu poga vasthondi. Launch ki munde!", 4, [
    S("thin orange-brown vapour drifting from a small nozzle on the side of a white rocket on its pad", "the clue was on film", "small metal nozzle, orange haze against white paint", "long lens close shot, 135 mm lens", label="ORANGE FUMES",
      **clip("thin orange vapour hangs at a small nozzle on the white rocket.", "the vapour drifts slowly to the right in the wind.", "a little more orange vapour comes out and thins away.", "locked camera", "light drifting vapour", "soft wind")), P(GAS1 + "#25", cue="లాంచ్‌కి")], reveal=True)
B("yellow", "లాంచ్‌ప్యాడ్ నేల మీద పసుపు రంగు మరకలు కూడా ఉన్నాయి. ఎవరూ పట్టించుకోలేదు.", "Launchpad nela meeda pasupu rangu marakalu kooda unnaayi. Evaroo pattinchukoledu.", 4, [
    S("yellow liquid stains on a rough concrete floor under a steel frame", "stains nobody asked about", "wet edges, sand grains, steel bolts", "close-up from above, 50 mm lens")])
B("acid", "అది మన పాత శత్రువే. ఎర్రగా పొగలు కక్కే నైట్రిక్ యాసిడ్.", "Adi mana paatha shathruve. Erragaa pogalu kakke nitric acid.", 4, [P(GAS2 + "#15")])
B("rcs", "రెండో స్టేజ్ బ్యాలెన్స్ తప్పకుండా, చిన్న చిన్న మంటలతో పక్కకి నెట్టే సిస్టమ్ ఒకటి ఉంది.", "Rendo stage balance thappakundaa, chinna chinna mantalatho pakkaki nette system okati undi.", 4, [
    S("a white rocket stage high in the sky with one very small side jet firing from a tiny nozzle", "small pushes keep it straight", "tiny clear flame, smooth white skin", "close shot, 85 mm lens", **SKY)])
B("fuel", "ఆ చిన్న మంటలకి కావాల్సిందే ఈ యాసిడ్. అది లేకపోతే, రాకెట్‌కి స్టీరింగ్ లేనట్టే.", "Aa chinna mantalaki kaavaalsinde ee acid. Adi lekapothe, rocket ki steering lenatte.", 4, [
    S("the steering wheel area of an old empty Indian bus with the steering wheel missing", "a bus without steering", "bare steering column, cracked seat, dusty glass", "medium shot from the driver's side, 35 mm lens", setting="an old bus depot in Andhra", weather="dry warm air", light="soft daylight", people="no people visible")])
B("valve", "దొంగ దొరికాడు. మూసుకోవాల్సిన ఒక చిన్న వాల్వ్, తెరుచుకునే ఉండిపోయింది.", "Donga dorikaadu. Moosukovaalsina oka chinna valve, theruchukune undipoyindi.", 4,
  scene=doc("Rajaram Nagappa, Astropolitics (2016)", NI, "WHY THE FIRST SLV-3 FELL", ["The cause was a stuck valve in the second-stage Reaction Control System (RCS)"], "a stuck valve"), search="File:" + PAD, reveal=True)
B("empty", "రాకెట్ ఎగరక ముందే, యాసిడ్ మొత్తం కారిపోయింది.", "Rocket egaraka munde, acid mottham kaaripoyindi.", 4, [
    S("an empty round steel tank cut open on a bench, a few last orange drops at its outlet", "empty before take-off", "polished steel, one thin pipe, orange stain", "close-up, 85 mm lens", **{**SHOP, "people": "no people visible"})])
B("dust", "వాల్వ్ ఎందుకు ఇరుక్కుంది? లోపలికి దూరిన కొంచెం మురికి వల్ల. అంతే.", "Valve enduku irukkundi? Lopaliki doorina konchem muriki valla. Anthe.", 4, [
    S("one tiny grain of dust lying on the polished seat of a small open metal valve", "smaller than a grain of sand", "mirror-like steel, one dull speck", "extreme macro, 100 mm lens", **{**SHOP, "people": "no people visible"})])
B("grain", "ఒక్కసారి ఊహించండి. పదిహేడు టన్నుల రాకెట్‌ని, ఒక చిన్న మురికి ఒక్క దెబ్బతో పడేసింది.", "Okkasaari oohinchandi. Padihedu tannula rocket ni, oka chinna muriki okka debbatho padesindi.", 4, None,
  check("WHAT BROUGHT IT DOWN", ("ENGINE", False, 0.3), ("DESIGN", False, 1.0), ("ONE DIRTY VALVE", True, 1.9)), search="File:" + GAS2)
B("right", "అంటే ఆ రోజు కంప్యూటర్ చెప్పింది కరెక్ట్!", "Ante aa roju computer cheppindi correct!", 4, [
    S("an old steel computer cabinet with spinning tape reels standing alone in a quiet room", "it had been right", "tape reels, small lamps, cream paint", "medium shot, 35 mm lens", **{**BLOCK, "people": "no people visible"})])
B("fix", "ఈసారి వాల్వ్‌ల ముందు సన్నని ఫిల్టర్లు పెట్టారు. శుభ్రమైన టెంట్ లోపలే బిగించారు.", "Eesaari valvela mundu sannani filterlu pettaaru. Shubhramaina tent lopale biginchaaru.", 4, [
    S("engineers in white coats and caps working inside a clean white tent around a rocket stage", "no dust this time", "white cloth walls, steel stand, gloves", "medium shot from behind, 35 mm lens", **{**SHOP, "people": "engineers in white coats and caps seen from behind, faces not visible"})])

# ================================================================ 5 eleven months later
b.look(search="File:" + PAD, **BLOCK)
B("back", "అదే టీమ్, అదే శ్రీహరికోట. మే నైన్టీన్ ఎయిటీ. కానీ ఈసారి నవ్వులు తక్కువ.", "Ade team, ade Sriharikota. May nineteen eighty. Kaani eesaari navvulu thakkuva.", 5, [P(ROAD + "#30"), P(LAKE, cue="కానీ")])
B("quiet", "పని మాత్రం సాఫీగా సాగుతోంది. ఒక్క గొడవ కూడా లేదు. అదే కలాంకి నచ్చలేదు!", "Pani maathram saafeegaa saaguthondi. Okka godava kooda ledu. Ade Kalam ki nachaledu!", 5, [P(SMILE)])
B("confuse", "రాత్రి పదకొండుకి కలాం కంట్రోల్ రూమ్‌కి వచ్చారు. రండి, కొంచెం కన్ఫ్యూజన్ పుట్టిద్దాం అన్నారు!", "Raathri padakonduki Kalam control room ki vachaaru. Randi, konchem confusion puttiddaam annaaru!", 5,
  scene=doc("V.P. Sandlas, SLV-3 team", SC, "KALAM, 11 PM, BLOCK HOUSE", ["Come on then, let us create some confusion."], "create some confusion"), search="File:" + KAL)
B("ask", "అర్థరాత్రి ఇద్దరూ తిరిగి, ప్రతి ఒక్కరినీ ప్రశ్నలు అడిగారు. దాక్కున్న తప్పులు బయటికి రావాలని.", "Artharaathri iddaroo thirigi, prathi okkarinee prashnalu adigaaru. Daakkunna thappulu bayatiki raavaalani.", 5, [
    S("two engineers walking at night between steel consoles, one holding a torch and papers", "questions at midnight", "torch light on dials, long shadows", "slow tracking view from behind, 50 mm lens")])
B("rehearse", "జూలై పదహారు, రిహార్సల్. ఐదు నిమిషాల ముందు... కౌంట్‌డౌన్ మళ్ళీ ఆగిపోయింది!", "July padahaaru, rehearsal. Aidu nimishaala mundu... count-down mallee aagipoyindi!", 5, [
    S("a steel console where many small lamps have turned red at once, an engineer standing up fast", "the count has stopped", "red lamps, falling pencil, paper roll", "medium shot from behind, 35 mm lens", label="HOLD! T-5 MINUTES",
      **clip("an engineer sits before a console with green lamps.", "the small lamps turn red one after another.", "the engineer stands up and leans over the console.", "locked camera", "quick natural human movement", "low buzzer, chair scrape"))], reveal=True)
B("panic", "ముచ్చెమటలు పట్టాయి. రాకెట్ నిండా ఇంధనం ఉంది. ఏమైందో ఎవరికీ తెలియదు.", "Mucchematalu pattaayi. Rocket nindaa indhanam undi. Emaindo evarikee theliyadu.", 5, [
    S(ROCKET + " standing alone beside its tower under dark clouds", "fully loaded and silent", "wet sand, one warning lamp", "low wide shot, 24 mm lens", **{**TOWER, "people": "no people visible"})])
B("trick", "కారణం వింటే నోరెళ్లబెడతారు. ఒక సీనియర్ కావాలనే వైర్ పీకేశారు. టీమ్ అలర్ట్‌గా ఉందా అని చూడటానికి!", "Kaaranam vinte norellabedathaaru. Oka senior kaavaalane wire peekesaaru. Team alert gaa undaa ani choodataaniki!", 5,
  scene=doc("V.P. Sandlas, SLV-3 team", SC, "LAUNCH REHEARSAL, JULY 1980", ["some senior person had initiated this hold by deliberating removing a monitoring-line connector"], "some senior person had initiated this hold"), search="File:" + PAD, reveal=True)
B("risky", "అది మామూలు విషయం కాదు, చాలా రిస్క్. మరి ఆ వైర్ పీకిన సీనియర్ ఎవరు?", "Adi maamoolu vishayam kaadu, chaalaa risk. Mari aa wire peekina senior evaru?", 5, [
    S("a row of engineers sitting straight in their chairs with hands on the desk like school children", "nobody may stand up", "steel chairs, dials, quiet faces turned away", "wide shot from behind, 28 mm lens")])
B("tv", "ఈసారి లాంచ్‌ని టీవీలో చూపించాలనుకున్నారు. సిగ్నల్ కోసం, ఒక పెద్ద బెలూన్‌ని కిలోమీటర్ ఎత్తులో కట్టారు.", "Eesaari launch ni TV lo choopinchaalanukunnaaru. Signal kosam, oka pedda balloon ni kilometer etthulo kattaaru.", 5, [
    S("a very large white balloon held by one long steel cable high above flat green fields", "a TV tower made of air", "taut cable, soft white fabric, low clouds", "low wide shot, 24 mm lens", **{**TOWER, "people": "no people visible", "setting": "flat green paddy fields north of Madras in 1980"}), P(BALLOON, cue="బెలూన్‌ని")])
B("flew", "లాంచ్‌కి ఒక్క రోజు ముందు గాలి వచ్చింది. పక్కా ప్లాన్ అనుకున్న బెలూన్, తెంపుకుని ఎగిరిపోయింది!", "Launch ki okka roju mundu gaali vachindi. Pakkaa plan anukunna balloon, thempukuni egiripoyindi!", 5, [
    S("a white balloon drifting away small in a stormy sky, a broken cable swinging below it", "the cable has just broken", "loose cable, dark cloud, bent palm trees", "wide shot from the ground, 35 mm lens", **{**TOWER, "people": "no people visible", "setting": "flat green paddy fields north of Madras in 1980"},
      **clip("a white balloon pulls at a long cable under dark clouds.", "the cable breaks loose and the balloon lifts away.", "the balloon drifts off and grows small in the cloud.", "slow tilt up", "light fast drift, swinging cable", "strong wind"))])
B("rain", "జూలై పద్దెనిమిది. తెల్లవారుజామున ఆకాశం నిండా నల్లని మేఘాలు. తొంభై నిమిషాలు ఆగాల్సి వచ్చింది.", "July paddenimidi. Thellavaarujaamuna aakaasham nindaa nallani meghaalu. Thombhai nimishaalu aagaalsi vachindi.", 5, [
    F("rain clouds", 1, LAKE), S(ROCKET + " beside its steel tower under heavy black monsoon clouds", "ninety minutes of waiting", "wet steel, dark sky, pale sea", "wide shot, 28 mm lens", cue="మేఘాలు", label="18 JULY 1980", **{**TOWER, "people": "no people visible"})])
B("cable", "మేఘాలు విడిపోయాయి. ఇక ఎగరడమే అనుకుంటుండగా... ఆ కేబుల్ ఊడి రాలేదు.", "Meghaalu vidipoyaayi. Ika egaradame anukuntundagaa... aa cable oodi raaledu.", 5, [
    S("a thick black cable hanging from a steel arm, its metal plug still locked in a white rocket", "still locked in place", "heavy plug, taut cable, rain drops", "close-up from below, 50 mm lens", **{**TOWER, "people": "no people visible"})])
B("armed", "బటన్ నొక్కితే పేలే స్థితిలో రాకెట్. దగ్గరికి వెళ్ళడమే ప్రమాదం.", "Button nokkithe pele sthithilo rocket. Daggariki velladame pramaadam.", 5,
  scene=doc("ISRO: A Personal History, by R. Aravamudan", DO, "MINUTES BEFORE LAUNCH", ["The vehicle was fully armed and it was quite unsafe for anyone to venture near."], "quite unsafe for anyone to venture near"), search="File:" + PAD)
B("volunteer", "నేను వెళ్తాను అన్నాడు బాపయ్య.", "Nenu velthaanu annaadu Bapayya.", 5, [
    S("one man in khaki stepping forward from a line of men near a concrete bunker", "one man steps forward", "worn shoes on sand, open steel door", "medium shot from behind, 50 mm lens", **TOWER)], reveal=True)
B("turn", "సేఫ్టీ ఆఫీసర్లు చూడనట్టు వెనక్కి తిరిగారు. రూల్స్ ప్రకారం అయితే, ఒప్పుకోలేరు మరి.", "Safety officerlu choodanattu venakki thirigaaru. Rules prakaaram aithe, oppukoleru mari.", 5, [
    S("two officers in white shirts standing with their backs to a distant rocket, looking away", "they looked away", "folded arms, clipboards, wind in their shirts", "medium wide shot, 35 mm lens", **{**TOWER, "people": "two adult officers in white shirts, faces turned away and not visible"})])
B("kick", "టకటకా అరవై అడుగులు ఎక్కాడు. కేబుల్‌ని... గట్టిగా ఒక్క తన్ను తన్నాడు!", "Takatakaa aravai adugulu ekkaadu. Cable ni... gattigaa okka thannu thannaadu!", 5, [
    S("a man's shoe pushing hard against a heavy metal plug on the side of a white rocket", "one good kick", "dusty leather shoe, sparks of rain water, metal plug", "tight close-up, 85 mm lens", hero=True, **{**TOWER, "people": "one leg in khaki trousers only, no face"},
      **clip("a shoe rests against a heavy metal plug on the rocket.", "the shoe pushes hard and the plug jerks loose.", "the plug swings away on its black cable.", "locked camera", "one strong heavy push, swinging cable", "dull metal clank"))], reveal=True)
B("off", "ఊడిపోయింది! కోట్ల రూపాయల మిషన్‌ని, ఒక్క తన్ను కాపాడింది.", "Oodipoyindi! Kotla roopaayala mission ni, okka thannu kaapaadindi.", 5, [S("a thick black cable with a heavy metal plug swinging free in the air beside a white rocket", "free at last", "swinging plug, one bright scratch, drifting cloud", "medium close shot from below, 50 mm lens", **{**TOWER, "people": "no people visible"})])

# ================================================================ 6 the hiss
b.look(search="File:" + LAUNCH, **STATION)
B("go", "ఎనిమిది గంటల మూడు నిమిషాల నలభై ఐదు సెకన్లు. ఎస్ ఎల్ వీ త్రీ లేచింది.", "Enimidi gantala moodu nimishaala nalabhai aidu secondlu. S L V three lechindi.", 6, [P(LAUNCH + "#4")])
B("stage2", "మొదటి స్టేజ్ అయిపోయింది. ఇప్పుడు రెండోది... పోయినసారి చచ్చిపోయిన చోటు.", "Modati stage aipoyindi. Ippudu rendodi... poyinasaari chachipoyina chotu.", 6, [
    S("a slim white rocket climbing straight in a pale sky with one clean straight smoke trail", "the place where it died last time", "thin straight trail, thin cloud", "long lens shot from the ground, 200 mm lens", **{**TOWER, "people": "no people visible"})])
B("steady", "ఈసారి దొర్లలేదు. మూడోది, నాలుగోది కూడా దాటేసింది.", "Eesaari dorlaledu. Moododi, naalugodi kooda daatesindi.", 6, [
    S("a small white rocket stage flying level above the blue curved Earth, a spent stage falling far behind", "stage after stage", "thin haze on the horizon, white clouds below", "wide shot, 28 mm lens", **SKY)])
B("silent", "ధావన్ మౌనంగా కూర్చున్నారు. పైకి వెళ్ళిన మన శాటిలైట్, అసలు బతికే ఉందా?", "Dhawan mounamgaa koorchunnaaru. Paiki vellina mana satellite, asalu bathike undaa?", 6, [
    S("a row of men sitting very still in a control room, hands folded, looking at a silent speaker", "waiting for one sound", "old loudspeaker, folded hands, wall clock without numbers", "wide shot from behind, 35 mm lens", **BLOCK)])
B("trv", "దూరంగా త్రివేండ్రంలో, ఒక చిన్న స్టేషన్ ఆకాశం అంచుని వింటోంది.", "Dooramgaa Trivandrum lo, oka chinna station aakaasham anchuni vintondi.", 6, [
    S("a dish antenna on a green hill pointing low toward the horizon over the sea", "listening at the edge of the sky", "white dish, wet grass, grey sea", "wide shot, 35 mm lens", people="no people visible",
      **clip("a white dish antenna points low over the sea.", "the dish turns slowly a little to the right.", "the dish stops and holds still, clouds drift behind.", "locked camera", "slow heavy motor movement", "wind, soft motor hum"))])
B("hiss", "అప్పుడు హెడ్‌ఫోన్‌లో... సన్నగా ఒక శబ్దం. స్‌స్‌స్...", "Appudu headphone lo... sannagaa oka shabdam. Ssss...", 6, [
    S("a radio operator pressing one headphone to the ear, one needle on a dial moving", "the hiss from space", "old headphones, dial lamp, rack of receivers", "medium close shot from behind, 85 mm lens")], reveal=True)
B("alive", "అది మన శాటిలైట్ గొంతు! స్టేషన్ మొత్తం కేకలతో ఊగిపోయింది.", "Adi mana satellite gonthu! Station mottham kekalatho oogipoyindi.", 6,
  scene=doc("V.P. Sandlas, SLV-3 team", SC, "TRIVANDRUM TRACKING STATION", ["the sudden emergence of the background hissing sound of RS-1 telemetry, followed by the jubilant cries of the operators"], "jubilant cries of the operators"), search="File:" + LAUNCH, reveal=True)
B("rohini", "దాని పేరు రోహిణి. బరువు ముప్పై ఐదు కిలోలు. ఇప్పుడు అది భూమి చుట్టూ తిరుగుతోంది.", "Daani peru Rohini. Baruvu muppai aidu kilolu. Ippudu adi bhoomi chuttoo thiruguthondi.", 6, [
    S("a small drum-shaped metal satellite with four thin rod antennas slowly turning above the blue Earth", "thirty-five kilos of joy", "dull aluminium panels, small dark solar cells", "medium shot, 50 mm lens", hero=True, label="ROHINI RS-1", **SKY,
      **clip("a small drum satellite hangs above the blue Earth.", "the satellite turns slowly on its own axis.", "sunlight slides over its metal side as clouds pass below.", "very slow push forward", "slow even spin", "soft low tone")), P("ISS065-E-78018 - View of Earth.jpg", cue="ఇప్పుడు")])
B("phone", "ధావన్ ఆ ఫోన్‌లో, ప్రధాని ఇందిరా గాంధీకి విషయం చెప్పారు. వెంటనే పార్లమెంట్‌లో అనౌన్స్ చేశారు.", "Dhawan aa phone lo, pradhaani Indira Gandhi ki vishayam cheppaaru. Ventane Parliament lo announce chesaaru.", 6, [P(INDIRA)])
B("club", "సొంత రాకెట్‌తో శాటిలైట్‌ని పంపిన ఆరో దేశం ఇండియా! ముందున్న ఐదు దేశాలు ఏవో తెలుసా?", "Sontha rocket tho satellite ni pampina aaro desham India! Mundunna aidu deshaalu evo thelusaa?", 6, None,
  check("OWN ROCKET, OWN SATELLITE", ("SOVIET UNION, USA, FRANCE", True, 0.3), ("JAPAN, CHINA", True, 1.1), ("INDIA, 1980", True, 1.9)), search="File:" + LAUNCH, reveal=True)
B("hero", "ఇప్పుడు ప్రెస్ ముందుకి ఎవరు వెళ్ళాలి? ఈసారి ధావన్ వెనక్కి జరిగారు.", "Ippudu press munduki evaru vellaali? Eesaari Dhawan venakki jarigaaru.", 6, [S("a man in a dark suit stepping back from a row of microphones while a younger man in a blue half-sleeve shirt is moved to the front, both seen from behind", "he steps back", "old steel microphones, flash bulbs", "medium shot from behind the table, 35 mm lens", setting="a simple meeting room in India in 1980", people="two adult men seen from behind, faces not visible")])
B("kalamhero", "ఈ రోజు హీరో కలాం, అబ్దుల్ కలాం అని చూపించారు.", "Ee roju hero Kalam, Abdul Kalam ani choopinchaaru.", 6,
  scene=doc("V.P. Sandlas, SLV-3 team", SC, "SATISH DHAWAN TO THE PRESS", ["The Hero of the day is Kalam, Abdul Kalam."], "The Hero of the day is Kalam"), search="File:" + KAL)
B("pair", "ఓడిన రోజు ముందు నిలబడ్డారు. గెలిచిన రోజు వెనక్కి తప్పుకున్నారు.", "Odina roju mundu nilabaddaaru. Gelichina roju venakki thappukunnaaru.", 6, [S("two long shadows of men on a sunlit concrete floor, one shadow behind the other", "in front on the bad day, behind on the good day", "cracked concrete, sharp shadows", "high angle, 35 mm lens", **{**FIELD, "people": "only two shadows, no people visible"})])
B("sit", "ఆ గోలలోంచి ధావన్, కలాంని పక్కకి తీసుకెళ్ళారు. ఇద్దరూ లాంచ్‌ప్యాడ్ మీద కూర్చున్నారు.", "Aa golalonchi Dhawan, Kalam ni pakkaki theesukellaaru. Iddaroo launchpad meeda koorchunnaaru.", 6, [
    S("two men in simple 1980 clothes sitting side by side on an empty steel launch platform facing the sea", "two men and the sea", "scorched steel, calm water, long shadows", "wide shot from far behind, 50 mm lens", **{**FIELD, "people": "two men very small in the frame seen from behind, faces not visible"})])
B("waves", "ఏమీ మాట్లాడకుండా... అలల్ని చూస్తూ ఉండిపోయారు. పోయినసారి రాకెట్‌ని మింగిన అదే సముద్రం.", "Emee maatlaadakundaa... alalni choosthoo undipoyaaru. Poyinasaari rocket ni mingina ade samudram.", 6, [F("sea waves", 1, SHORE), P("Pulicat Lake 06.jpg", cue="పోయినసారి")])
B("thanks", "కొంచెం సేపటికి ధావన్ అన్నారు. ఎనిమిదేళ్ళు కష్టపడ్డావు, నీకు థ్యాంక్స్.", "Konchem sepatiki Dhawan annaaru. Enimidellu kashtapaddaavu, neeku thanks.", 6, [P(FLAM)])
B("best", "అంత అందమైన రోజు అంతకు ముందు చూడలేదని, కలాం ఎప్పటికీ చెప్పుకున్నారు.", "Antha andamaina roju anthaku mundu choodaledani, Kalam eppatikee cheppukunnaaru.", 6, [P(SMILE + "#6")])
B("child", "ఆ చిన్న రాకెట్ నేర్పిన పాఠాలతోనే పీ ఎస్ ఎల్ వీ పుట్టింది. తర్వాత చంద్రుడి దాకా వెళ్ళాం.", "Aa chinna rocket nerpina paataalathone P S L V puttindi. Tharvaatha chandrudi daakaa vellaam.", 6, [P(ASLV), P(PSLV, cue="పీ")])
B("again", "పీ ఎస్ ఎల్ వీ మొదటి లాంచ్ కూడా ఫెయిల్ అయ్యింది. కానీ పడిన చోటే ఎలా లేవాలో, మనకి అప్పటికే తెలుసు.", "P S L V modati launch kooda fail ayyindi. Kaani padina chote elaa levaalo, manaki appatike thelusu.", 6, [P(MOX)])
B("mystery", "ఆ రిహార్సల్ రోజు వైర్ పీకిన సీనియర్ ఎవరో, పుస్తకంలో పేరు రాయలేదు. నాకూ తెలియదు.", "Aa rehearsal roju wire peekina senior evaro, pusthakamlo peru raayaledu. Naakoo theliyadu.", 6, [
    S("a hand slipping a small metal connector out of the back of a steel cabinet in half darkness", "who was it?", "coiled wires, dull metal plug, deep shadow", "tight close-up, 85 mm lens", **{**BLOCK, "people": "one adult hand only, no face"})])
B("end", "బాపయ్య ఫోటో కూడా నాకు దొరకలేదు. కానీ ఈసారి రాకెట్ చూసినప్పుడు, ఆ ఒక్క తన్నుని గుర్తు చేసుకోండి.", "Bapayya photo kooda naaku dorakaledu. Kaani eesaari rocket choosinappudu, aa okka thannuni gurthu chesukondi.", 6, [
    S("one man in khaki standing alone on a beach at sunrise watching a thin smoke trail rise over the sea", "the man nobody photographed", "wet sand, footprints, thin white trail", "wide shot from behind, 35 mm lens", **{**TOWER, "weather": "clearing clouds, calm sea wind", "light": "soft golden early sun"})])

# ================================================================ scenes added after the first count (all from the opened pages)
def I(after, key, te, ro, shots=None, scene=None, look=None, **k):
    if look:
        b.look(**look)
    b.insert(after, key, te, ro, shots, scene, **k)


b.look(search="File:" + THUMBA, **SHOP)
I("tools", "seven", "డెబ్భై మూడులో పని మొదలైంది. ఆరేళ్ళ పాటు, రాత్రీ పగలూ తేడా లేదు.", "Debbhai moodulo pani modalaindi. Aarella paatu, raathree pagaloo thedaa ledu.", [
    S("one lit window in a dark workshop building at night with a drawing board visible inside", "work that never stopped", "moths near the lamp, wet palm leaves", "wide shot, 35 mm lens", light="one warm window in a dark blue night", people="no people visible")])
I("seven", "perfect", "ప్రతి టీమ్‌కి ఒకటే కోరిక. ఇంకొంచెం టైమ్ ఇవ్వండి, ఇంకా బాగా చేస్తాం!", "Prathi team ki okate korika. Inkonchem time ivvandi, inkaa baagaa chesthaam!", [
    S("a long table covered with papers and rocket parts, many half-sleeved arms pointing at different things", "everybody wants more time", "tea glasses, rolled drawings, steel parts", "high wide angle, 28 mm lens", people="adult arms and hands only, no faces")])
I("perfect", "bride", "అప్పుడు వాళ్ళ పెద్దాయన బ్రహ్మ ప్రకాశ్ ఒక జోక్ చెప్పారు. మీ నాన్న ఇంకా మంచి అమ్మాయి కోసం ఆగి ఉంటే...", "Appudu vaalla peddaayana Brahm Prakash oka joke cheppaaru. Mee naanna inkaa manchi ammaayi kosam aagi unte...", [
    S("an empty Telugu wedding canopy with banana stems and marigold garlands, two small wooden seats waiting", "nobody has come yet", "marigolds, banana leaves, brass lamp", "medium wide shot, 35 mm lens", setting="a village house courtyard in Andhra", light="soft morning sun", grade="warm natural colours", people="no people visible")])
I("bride", "bride2", "నువ్వు అసలు పుట్టేవాడివే కాదు! హాల్ మొత్తం నవ్వులు. పని మాత్రం ముందుకి కదిలింది.", "Nuvvu asalu puttevaadive kaadu! Hall mottham navvulu. Pani maathram munduki kadilindi.", [P(EXH)])
I("fire", "suit", "ఎండ, ఉక్కపోత. సరిచేయడానికి వెళ్ళినవాళ్ళు, ఆ వేడికి సేఫ్టీ సూట్లు తీసేశారు.", "Enda, ukkapotha. Saricheyadaaniki vellinavaallu, aa vediki safety suitlu theesesaaru.", [
    S("two heavy yellow rubber safety suits lying empty on a bench beside steel pipes", "too hot to wear", "creased rubber, sweat drops, steel pipes", "medium shot, 50 mm lens", people="no people visible")])
I("remember", "plane", "ఇంకోసారి, ఒక పార్ట్ తీసుకుని ఇంజనీర్ శివకామినాథన్ విమానంలో వస్తున్నారు. మద్రాస్‌లో విమానం రన్‌వే దాటి జారిపోయింది.", "Inkosaari, oka part theesukuni engineer Sivakaminathan vimaanamlo vasthunnaaru. Madras lo vimaanam runway daati jaaripoyindi.", [
    S("a propeller passenger plane stopped in grass beyond the end of a wet runway with grey smoke around it", "past the end of the runway", "bent grass, tyre marks, thick smoke", "wide shot, 50 mm lens", setting="a flat airport in south India in the 1970s", light="grey daylight", people="no people visible")])
I("plane", "smoke", "దట్టమైన పొగ. అందరూ దూకి పారిపోతున్నారు. ఆయన మాత్రం బ్యాగ్‌లో ఆ పార్ట్ కోసం వెతుకుతున్నారు!", "Dattamaina poga. Andaroo dooki paaripothunnaaru. Aayana maathram bag lo aa part kosam vethukuthunnaaru!", [
    S("a smoky aeroplane cabin with one man bending over an open bag on a seat", "everyone else has gone", "thick grey smoke, open lockers, scattered bags", "medium shot from behind, 35 mm lens", setting="inside a 1970s propeller passenger plane", light="dim daylight through small windows", people="one adult man from behind, face not visible")])
I("smoke", "chest", "చివరికి పొగలోంచి బయటికి వచ్చారు. గుండెలకి హత్తుకుని... రాకెట్ పార్ట్!", "Chivariki pogalonchi bayatiki vachaaru. Gundelaki hatthukuni... rocket part!", None,
  doc("Address to the ISRO community, Sriharikota", KA, "ABDUL KALAM REMEMBERS, 2003", ["he was holding the transponder close to his chest"], "close to his chest"), search="File:" + KAL)

b.look(search="File:" + PAD, **FIELD)
I("fall", "dream2", "నా కాళ్ళు నొప్పి పుట్టేంతగా బిగుసుకుపోయాయి అని, కలాం తన పుస్తకంలో రాసుకున్నారు.", "Naa kaallu noppi puttenthagaa bigusukupoyaayi ani, Kalam thana pusthakamlo raasukunnaaru.", [P(THINK)])
I("fall", "sum", "ఆరేళ్ళ పని... ఆరు నిమిషాలు కూడా ఎగరలేదు.", "Aarella pani... aaru nimishaalu kooda egaraledu.", [
    S("a single pencil and a rolled rocket drawing left on an empty launch pad floor beside the sea", "six years, not even six minutes", "sand grains, curled paper, scorched concrete", "low close shot, 50 mm lens", people="no people visible")])

b.look(search="File:" + DHA, **BLOCK)
I("dhawan", "partial", "ఇది మా మొదటి ప్రయత్నం. చాలా టెక్నాలజీలు పనిచేశాయి, ఇంకొన్ని నిరూపించాలి అన్నారు.", "Idi maa modati prayathnam. Chaalaa technologylu panichesaayi, inkonni niroopinchaali annaaru.", [S("a long steel table with many small rocket parts, most with a green cloth under them and a few on a red cloth", "some proved, some not yet", "machined steel, green and red cloth", "high angle, 35 mm lens", people="no people visible")])
I("noblame", "nextyear", "పైగా నా టీమ్‌కి కావాల్సిన సపోర్ట్ మొత్తం ఇస్తాను అని, అందరి ముందు మాటిచ్చారు.", "Paigaa naa team ki kaavaalsina support mottham isthaanu ani, andari mundu maatichaaru.", [
    S("a worn wooden table with one steel microphone and a glass of water before rows of empty chairs", "a promise made in public", "old microphone, water glass, folded paper", "medium close shot, 50 mm lens", people="no people visible")])

b.look(search="File:" + GAS2, **FIELD)
I("yellow", "hold2", "ఆ రోజు కంప్యూటర్ ఎందుకు ఆపిందో ఇప్పుడు అర్థమైంది. ప్రెషర్ తగ్గడం, ఆ లీక్ గుర్తే.", "Aa roju computer enduku aapindo ippudu arthamaindi. Pressure thaggadam, aa leak gurthe.", None,
  check("THE WARNING, READ AGAIN", ("PRESSURE FALLING", True, 0.6), ("COMPUTER HOLD", True, 1.6), ("LEAK UNDERSTOOD", False, 2.8)), search="File:" + GAS2)
I("valve", "pulse", "లాంచ్‌కి ముందు వార్మప్ కోసం వాల్వ్‌ని తెరిచారు. తెరుచుకుంది... మళ్ళీ మూసుకోలేదు.", "Launch ki mundu warm-up kosam valve ni therichaaru. Theruchukundi... mallee moosukoledu.", [P("Solenoid valves maintenance.jpg")])
I("pulse", "tap", "ఇంట్లో ట్యాప్ సరిగ్గా కట్టకపోతే, పొద్దునకి ట్యాంక్ ఖాళీ అవుతుంది కదా. అంతే!", "Intlo tap sariggaa kattakapothe, poddunaki tank khaalee avuthundi kadaa. Anthe!", [
    S("an old brass water tap dripping steadily into a full steel bucket on a stone floor", "drop by drop", "brass tap, water ripples, wet stone", "close-up, 85 mm lens", setting="the washing place behind a Telugu village house", light="soft early morning light", grade="warm natural colours", people="no people visible")])

b.look(search="File:" + PAD, **BLOCK)
I("ask", "gupta", "ఒక పెద్దాయన అడిగే ప్రశ్నలకి అయితే, కొందరు వణికిపోయేవాళ్లు. కానీ దాక్కున్న తప్పు దొరికితేనే కదా పని!", "Oka peddaayana adige prashnalaki aithe, kondaru vanikipoyevaallu. Kaani daakkunna thappu dorikithene kadaa pani!", [
    S("an older engineer from behind pointing a pencil at a large wiring drawing, younger men standing stiffly beside him", "one more question", "large wiring sheet, pencil, tense shoulders", "medium shot from behind, 50 mm lens")])
I("flew", "road", "ఇక చేసేది లేదు. వీడియో రికార్డ్ చేసి, రోడ్డు మీద మద్రాస్‌కి పంపాలని డిసైడ్ అయ్యారు.", "Ika chesedi ledu. Video record chesi, roddu meeda Madras ki pampaalani decide ayyaaru.", [P(ROAD + "#45")])
I("road", "tense", "ముందు రోజు ఇలా మొదలైతే, మనసులో ఏమనిపిస్తుంది? ఈసారి కూడా పడిపోతుందా?", "Mundu roju ilaa modalaithe, manasulo emanipisthundi? Eesaari kooda padipothundaa?", [F("sea waves", 1, LAKE)])
I("cable", "auto", "చిన్న కేబుళ్ళు లాంచ్‌లో వాటంతట అవే ఊడతాయి. ఇది మాత్రం బరువైంది, కమాండ్ ఇస్తేనే ఊడాలి.", "Chinna cablellu launch lo vaatanthata ave oodathaayi. Idi maathram baruvaindi, command isthene oodaali.", [
    S("a finger pressing a worn square button on a steel console again, a small lamp beside it staying dark", "the button does nothing", "scratched button, dark lamp", "macro close-up, 100 mm lens", people="one adult finger only, no face")])

b.look(search="File:" + LAUNCH, **STATION)
I("steady", "four36", "ఏడేళ్ళ కష్టం, నాలుగు వందల ముప్పై ఆరు సెకన్లలో తేలుతుందని కలాం ముందే చెప్పారు.", "Edella kashtam, naalugu vandala muppai aaru secondlalo theluthundani Kalam munde cheppaaru.", [P(KAL + "#5")])
I("four36", "nicobar", "కానీ కార్ నికోబార్ స్టేషన్‌కి రాకెట్ కనిపించనే లేదు. శ్రీహరికోటకి అది చాలా దూరం వెళ్ళిపోయింది.", "Kaani Car Nicobar station ki rocket kanipinchane ledu. Sriharikota ki adi chaalaa dooram vellipoyindi.", None,
  geomap([((80.23, 13.72), "SRIHARIKOTA", 0.3), ((92.78, 9.16), "CAR NICOBAR", 1.1), ((76.87, 8.53), "TRIVANDRUM", 2.2)], [((80.23, 13.72), (92.78, 9.16), 0.9)]), search="File:" + ISSB)
I("alive", "ninety", "శ్రీహరికోటలో మాత్రం, ఇంకో తొంభై నిమిషాలు ఆగండి అంటున్నారు. ధావన్ నవ్వుతూ ఫోన్ తీసుకున్నారు.", "Sriharikota lo maathram, inko thombhai nimishaalu aagandi antunnaaru. Dhawan navvuthoo phone theesukunnaaru.", [
    S("a hand lifting the handset of a heavy black telephone on a steel desk", "he does not wait", "black telephone, coiled cord, paper roll", "close-up, 85 mm lens", **{**BLOCK, "people": "one adult hand only, no face"})])
I("again", "two_names", "ఒక తేడా నిజాయితీగా చెప్పాలి. ఈ కేబుల్ కథ మూడో లాంచ్‌లో జరిగిందని, ఆయన పేరు పాపయ్య అని కలాం అన్నారు.", "Oka thedaa nijaayitheegaa cheppaali. Ee cable katha moodo launch lo jarigindani, aayana peru Paapayya ani Kalam annaaru.", None,
  doc("Address to the ISRO community, Sriharikota", KA, "KALAM'S MEMORY: THE THIRD LAUNCH", ["Shri Pappaiah volunteered to climb on to the launcher and release the mechanism manually."], "Shri Pappaiah volunteered"), search="File:" + KAL)
I("two_names", "both", "ఇద్దరూ కళ్ళారా చూసినవాళ్లే. ఏ రోజు అన్నది తెలియదు... ఆ ధైర్యం మాత్రం నిజం.", "Iddaroo kallaaraa choosinavaalle. E roju annadi theliyadu... aa dhairyam maathram nijam.", [S("an empty steel ladder on a launch tower against a clearing sky", "somebody climbed here", "wet rungs, one muddy shoe mark, soft clouds", "low angle, 35 mm lens", **{**TOWER, "people": "no people visible"})])

b.look(search="File:" + THUMBA, **SHOP)
I("burn", "beds", "ఆసుపత్రిలో ఆరు బెడ్లు కూడా ఖాళీ లేవు. కలాం వెళ్ళి, దయచేసి చేర్చుకోండి అని వేడుకున్నారు.", "Aasupathrilo aaru bedlu kooda khaalee levu. Kalam velli, dayachesi cherchukondi ani vedukunnaaru.", None,
  check("MAY 1978: THE HOSPITAL", ("SIX MEN BURNED", True, 0.3), ("SIX FREE BEDS", False, 1.2)), search="File:" + THUMBA)
I("beds", "three", "తెల్లవారుజామున మూడింటికి, ఒకాయనకి మెలకువ వచ్చింది. మొదటి మాట... సారీ సార్, మీ పని లేట్ అవ్వనివ్వను!", "Thellavaarujaamuna moodintiki, okaayanaki melakuva vachindi. Modati maata... sorry sir, mee pani late avvanivvanu!", [
    S("a man from behind sitting on a wooden stool beside an iron hospital bed, holding a bandaged hand", "awake until three", "white bandage, wooden stool, steel water jug", "medium shot from behind, 50 mm lens", setting="a government hospital ward in Kerala in the 1970s", light="one small bedside lamp, steady", people="one adult man from behind and one bandaged hand, no faces")])

b.look(search="File:" + DHA, **BLOCK)
I("same", "room", "ఆ రోజు కలాం గదికి వెళ్ళి, మంచం మీద అలాగే పడిపోయారు. వారం రోజులుగా సరిగ్గా నిద్ర లేదు.", "Aa roju Kalam gadiki velli, mancham meeda alaage padipoyaaru. Vaaram rojulugaa sariggaa nidra ledu.", [
    S("a plain guesthouse room with a narrow bed, a pair of dusty leather shoes beside it and closed curtains", "he had not slept for a week", "dusty shoes, thin curtain, ceiling fan", "low wide shot, 35 mm lens", setting="a simple government guesthouse room near the sea", light="late afternoon light through a thin curtain", people="no people visible")])
I("room", "lunch", "సాయంత్రం భుజం మీద ఒక చెయ్యి. పెద్దాయన బ్రహ్మ ప్రకాశ్. తినకుండా ఆగి, మూడోసారి పిలవడానికి వచ్చారు.", "Saayanthram bhujam meeda oka cheyyi. Peddaayana Brahm Prakash. Thinakundaa aagi, moodosaari pilavadaaniki vachaaru.", [
    S("a steel plate with rice, sambar and curd on a plain wooden table beside a window, two chairs pulled close", "come, let us eat", "steel plate, steam, two chairs", "medium close shot, 50 mm lens", setting="a simple canteen near the sea in Andhra", light="soft evening light", people="no people visible")])

b.look(search="File:" + GAS2, **BLOCK)
I("right", "meeting", "రిపోర్ట్ తేల్చి చెప్పేసింది. తప్పు వాల్వ్‌ది. అందరూ ఒప్పుకున్నారు, ఇక మీటింగ్ అయిపోయినట్టే.", "Report thelchi cheppesindi. Thappu valve di. Andaroo oppukunnaaru, ika meeting aipoyinatte.", [
    S("a long meeting table with closed files and engineers leaning back in their chairs, seen from behind", "case closed", "closed files, tea cups, ceiling fan", "wide shot from behind, 28 mm lens", setting="a plain meeting room in India in 1979")])
I("meeting", "stood", "అప్పుడు కలాం లేచి నిలబడ్డారు. ఆ లీక్ చిన్నదే అని అనుకున్నది నేను... బాధ్యత నాది!", "Appudu Kalam lechi nilabaddaaru. Aa leak chinnade ani anukunnadi nenu... baadhyatha naadi!", None,
  doc("A.P.J. Abdul Kalam, Wings of Fire", WG, "KALAM STANDS UP, 1979", ["I take the responsibility for judging the RFNA leak detected during the final phase of countdown as insignificant."], "I take the responsibility"), search="File:" + KAL, reveal=True)
I("stood", "should", "ఆ రోజు లాంచ్‌ని నేనే ఆపాల్సింది అన్నారు. కంప్యూటర్ చెప్పింది, ఆయన ఇప్పుడు ఒప్పుకున్నారు.", "Aa roju launch ni nene aapaalsindi annaaru. Computer cheppindi, aayana ippudu oppukunnaaru.", [P(THINK + "#8")])

K = b.keys
claims = [
    C("Kalam tells the same kind of rescue about the third SLV-3 launch and names the technician Pappaiah; the two eyewitnesses differ.", "two_names both", "disputed", [KA, DO], "Another incident I remember that happened during the third launch of SLV-3."),
    C("Engineer Sivakaminathan's plane overshot the runway at Madras; he stayed in the smoke until he had the transponder.", "plane smoke chest", "fact", [KA, WF], "all except Sivakami who stayed in the aircraft till he removed the transponder from his baggage"),
    C("The project began in 1973; Kalam spoke of seven years of work proved in 436 seconds.", "seven sum four36", "fact", [AI, HI], "This was one of the largest high technology space programmes undertaken in 1973."),
    C("Every team wanted more time; Brahm Prakash ended the review with a joke about waiting for the last suitable girl.", "perfect bride bride2", "fact", [BS, AN], "My friend, where would you have been if your father had waited for the last suitable girl?"),
    C("The valve opened for warm-up pulses on the pad and did not close.", "pulse hold2 tap", "fact", [WF, NI, AN], "But the valve, designed to close after the pulses, did not close."),
    C("The team had taken off the protective suits in the heat before the 1978 explosion.", "suit", "fact", [BS, AN], "To rectify the leaking joint, the team removed the protective garments."),
    C("Kalam writes that his legs became so stiff that they ached when the rocket fell.", "dream2", "fact", [WF, WG, KS], "I felt my legs become so stiff that they ached"),
    C("Kalam begged the hospital for six beds and stayed at a burned colleague's bedside until 3 am.", "beds three", "fact", [WF, AN], "Kurup and I rushed to the Trivandrum Medical College Hospital and begged to have our colleagues admitted"),
    C("After the launch Kalam slumped on his bed; in the evening Brahm Prakash woke him and took him to eat.", "room lunch", "fact", [WF, DO], "He had waited all that time for me to get up and have lunch with him."),
    C("At the review Kalam stood up and took the responsibility for judging the leak insignificant; he should have held the launch.", "meeting stood should", "fact", [WF, ID], "I take the responsibility for judging the RFNA leak detected during the final phase of countdown as insignificant."),
    C("Dhawan called it a partial success and promised his team support for the next mission.", "partial nextyear", "fact", [KS, ID], "We have proved many technologies in this launch but still we have to prove some more."),
    C("Some people grew afraid of the hair-splitting questions of the flight readiness review.", "gupta", "fact", [BS, SC, SA], "some people would grow afraid"),
    C("The heavier cable had to be detached by a remote command; after the balloon was lost the commentary was recorded and sent to Madras by road.", "auto road tense", "fact", [BA, DO], "We decided to record the commentary and rush it to Madras by road."),
    C("Car Nicobar could not track the rocket and it was too far for Sriharikota; the control centre was told to wait 90 minutes.", "nicobar ninety", "fact", [BS, SC, SA], "The Down Range Station (DRSN) at Car Nicobar could not track it"),
    C("Minutes before the July 1980 launch a remote-controlled cable would not detach; technician Bapiah climbed the roughly 60 ft tower and kicked it off.", "climb bapiah proof stuck cable volunteer kick off", "disputed", [KA, DO, MM, BA], "Bapiah quickly climbed the tower and gave the cable a hefty kick"),
    C("The rocket was fully armed; going near was unsafe.", "armed", "fact", [BA, DO, MM], "The vehicle was fully armed and it was quite unsafe for anyone to venture near."),
    C("Safety officials turned their backs while Bapiah climbed.", "turn", "fact", [BA, DO, MM], "with the safety officials turning their backs for a short while"),
    C("The first SLV-3 flight on 10 August 1979 did not reach orbit and fell into the Bay of Bengal.", "why0 dday fall", "fact", [RT, DO, KS], "However the satellite could not be placed into its intended orbit."),
    C("The first rocket launched from Thumba, 17 years before July 1980, was a foreign Nike-Apache.", "foreign", "fact", [BA, DO, MM], "almost 17 years after the first foreign Nike-Apache sounding rocket was launched from TERLS"),
    C("Vikram Sarabhai had proposed the SLV and died suddenly in December 1971; Satish Dhawan followed him.", "dream gone two", "fact", [BA, MM, DO], "Government decided to appoint Professor Satish Dhawan to succeed Sarabhai."),
    C("Abdul Kalam was the SLV-3 project director.", "two who", "fact", [AI, WI, HI], "They reposed their faith in Kalam and appointed him project director."),
    C("SLV-3: four solid stages, 22 m, 17 tonnes, 40 kg to low orbit.", "slv family forty", "fact", [SL, NJ, NI], "capable of placing 40 kg class payloads in Low Earth Orbit"),
    C("About 1,200 scientists and engineers worked on it, hardly a handful educated abroad; they used mechanical calculators, drafting boards and punch-card computers.", "tools home", "fact", [BA, DO, MM], "out of the 1,200 scientists and engineers who worked on the SLV-3 project, hardly a handful had had a foreign education"),
    C("In May 1978 nitric acid leaked before a hot test, the fuels exploded and six people were badly burned.", "fire burn remember", "fact", [WF, AN, BS], "Fortunately, no-one got killed, but six individuals sustained critical burns."),
    C("SHAR lies between the Bay of Bengal and Pulicat lake.", "site", "fact", [BA, MM], "Surrounded by Pulicat lake, the Bay of Bengal and Buckingham Canal"),
    C("Kalam: the computer stopped the count at T minus 40 seconds, he bypassed it and launched.", "warn0 count hold bypass experts", "fact", [WF, FP, FA, ID, AN], "I bypassed the computer and launched the system."),
    C("The computer hold showed falling pressure in the gas bottles; specialists judged the rest adequate.", "enough choice", "fact", [WF, AN], "the residual pressure was considered adequate by the concerned specialists"),
    C("The first stage worked; the second stage tumbled within seconds.", "rise second", "fact", [KS, FP, FA], "within a few seconds we witnessed the vehicle in a tumbling motion"),
    C("It hit the sea 317 seconds after launch, about 560 km south-east of Sriharikota.", "fall dist", "fact", [WF, AN], "splash into the Bay of Bengal at T+317 seconds, about 560km south-east of SHAR"),
    C("Kalam remembers a full press room and Dhawan handling it himself.", "press dread dhawan", "fact", [KS, FP, FA], "The press conference room was full with media."),
    C("Dhawan: we have tumbled but not fallen flat (as Kalam told it).", "tumble", "fact", [KS, BS], "We have tumbled but not fallen flat."),
    C("Dhawan never blamed Kalam or his team; Kalam learned that a leader takes failure and gives away success.", "noblame own same", "fact", [AI, BA, DO], "He never once blamed Kalam or his team for the failure"),
    C("Aravamudan writes that the press was not let in at the launch centre.", "clash", "disputed", [BA, DO], "Dhawan, who was very wary of the press, did not allow them in."),
    C("36 of 44 major subsystems worked in the first flight.", "thirtysix same", "fact", [BS, AN], "Thirty-six out of the forty-four significant subsystems of the SLV-3 performed satisfactorily."),
    C("At the school of Aravamudan's sons the SLV was called the Sea Loving Vehicle.", "slvjoke sealove", "fact", [BA, DO, BI], "In their school the SLV had been dubbed the Sea Loving Vehicle."),
    C("The only colour film showed orange fumes from a control thruster, and there were yellow spills on the pad floor.", "film fumes yellow", "fact", [BS, AN], "The only colour camera footage clearly showed orange-coloured fumes emanating from one of the control thrusters."),
    C("The second-stage control system used red fuming nitric acid and hydrazine.", "acid rcs fuel", "fact", [NJ, NI, AN], "Red Fuming Nitric Acid (RFNA) and Hydrazine were the two propellants used."),
    C("Cause: a stuck valve drained the control propellant, so control was lost.", "find valve", "fact", [NJ, NI, WF, AN], "The cause was a stuck valve in the second-stage Reaction Control System (RCS), resulting in the draining out of the RCS propellant and loss of control of the vehicle."),
    C("The acid had leaked away before lift-off.", "empty right", "fact", [WF, DO, AN], "The RFNA had leaked and depleted before the lift-off itself."),
    C("Contamination of the valve was taken as the likely reason, because an electrical fault was ruled out.", "dust grain", "fact", [WF, AN], "Contamination of the valve during the integration of the launch vehicle"),
    C("Filters were added and the final assembly was done in a clean tent.", "fix", "fact", [BS, AN], "carry out the final assembly of control system components in a clean tent"),
    C("The team was back at Sriharikota in May 1980, without the old enthusiasm.", "back quiet", "fact", [BS, SC, SA], "We were back at SHAR [Satish Dhawan Space Centre] in May 1980"),
    C("Kalam came at 11 pm and wanted to create some confusion; he and Sandlas went around asking questions.", "confuse ask quiet", "fact", [BS, SC, SA], "Come on then, let us create some confusion."),
    C("At the rehearsal a senior person pulled a connector on purpose at about T-5 minutes to test the team; after that nobody was allowed to move around. The book does not name the person.", "rehearse panic trick risky mystery", "fact", [BS, SC, SA],
      "with the objective of testing the efficacy of the automatic countdown system, and the alertness of the checkout team"),
    C("A balloon was to carry the TV signal from about 1 km up; wind tore it away the day before the launch.", "tv flew", "fact", [BA, DO], "wrenched the balloon off its tether"),
    C("Rain clouds held the launch for 90 minutes.", "rain", "fact", [BS, SC, SA], "a hold had to be imposed for 90 minutes because of rain clouds and heavily overcast sky"),
    C("SLV-3 E-02 was launched on 18 July 1980 at 08:03:45 and put the 35 kg Rohini RS-1 into orbit.", "go steady stage2 rohini", "fact", [SC, SA, I2, RS], "The SLV-3-E-02 was successfully launched on July 18, 1980 at 08.03.45 hrs"),
    C("Dhawan and others sat quietly; the Trivandrum station heard the hiss of the satellite and cheered.", "silent trv hiss alive", "fact", [BS, SC, SA], "the sudden emergence of the background hissing sound of RS-1 telemetry, followed by the jubilant cries of the operators"),
    C("Dhawan told Prime Minister Indira Gandhi by telephone; she announced it in Parliament.", "phone", "fact", [BS, SC, SA], "announcing the success to Prime Minister Indira Gandhi"),
    C("India became the sixth space-faring nation; before it the Soviet Union, USA, France, Japan and China.", "club", "fact", [SL, SC, SA, DO], "thereby making India the sixth member of an exclusive club of space-faring nations"),
    C("Dhawan called Kalam the hero of the day and let him handle the press.", "hero kalamhero pair", "fact", [SC, SA, KS], "The Hero of the day is Kalam, Abdul Kalam."),
    C("Dhawan and Kalam then sat on the launcher in silence and Dhawan thanked him for eight years of work.", "sit waves thanks best", "fact", [KA, BS], "We watched the waves of the Bay of Bengal in silence."),
    C("SLV-3 showed the way to ASLV, PSLV and GSLV.", "child", "fact", [SL, DO], "The successful culmination of the SLV-3 project showed the way to advanced launch vehicle projects"),
    C("The first PSLV launch in September 1993 also failed.", "again", "fact", ["https://www.isro.gov.in/mission_PSLV_D1.html", MM], "The first launch of PSLV vehicle had failed."),
]
b.write("slv3-fall-and-rise", {
    "topic": "SLV-3: the 1979 rocket that fell into the sea after a computer warning, and the 1980 launch saved by a technician's kick (ISRO, Kalam, Dhawan, Rohini)",
    "category": "space", "focus": "hit",
    "angle": "One quest: the computer said stop and was overruled, the rocket fell; eleven months later a technician climbed the tower beside the live rocket and kicked the stuck cable off",
    "title": "కంప్యూటర్ వద్దంది... కలాం వినలేదు! | ISRO SLV-3 Rocket Story Telugu",
    "title_b": "ఒక్క తన్నుతో ఎగిరిన ఇస్రో రాకెట్! | SLV-3 Abdul Kalam Story in Telugu",
    "search_te": "ఇస్రో మొదటి రాకెట్, అబ్దుల్ కలాం తెలుగు",
    "thumbnail_text": "కంప్యూటర్ వద్దంది|కలాం వినలేదు!",
    "thumbnail_visual": "a slim white rocket tilted over a grey sea with a curling smoke trail; one clear detail: thin orange vapour leaking from its side",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [{"text": "ఒక్క తన్ను|రాకెట్ ఎగిరింది!", "visual": "a man in khaki climbing a steel tower beside a slim white rocket under rain clouds, seen from behind"},
                           {"text": "317 సెకన్లు|సముద్రంలో కల", "visual": "a tall white splash in a grey empty sea under a curling smoke trail"}],
    "thumbnail_design": {
        "subject": "close-up photograph of the upper half of a slim plain white 1970s rocket leaning to one side, thin orange-brown vapour leaking from a small metal nozzle on its side, the whole nose cone inside the frame with space around it, "
                   "ordinary soft daylight from the left, plain dark background",
        "subject_style": "photo",
        "scene": "realistic photograph of a wide grey-blue sea under heavy monsoon clouds with one thin white smoke trail curling down to the horizon on the left, natural muted colours, an empty calm sky on the right, deep focus",
        "big": [["ISRO ", "white"], ["SLV-3", "yellow"]], "label": "కంప్యూటర్ వద్దంది... ఏమైంది?", "tag": "SRIHARIKOTA  |  1979", "chips": [["40", "SECONDS LEFT"], ["317", "SECONDS LATER"]],
        "photos": [{"search": "File:" + PAD, "title_has": "SLV-3-construction", "caption": "REAL: SLV-3"},
                   {"search": "File:" + KAL, "title_has": "A. P. J. Abdul Kalam", "caption": "REAL: ABDUL KALAM"}]},
    "description": [
        "నలభై సెకన్ల ముందు కంప్యూటర్ లాంచ్‌ని ఆపేసింది. మనుషులు వినలేదు. ఇస్రో మొదటి ఎస్ ఎల్ వీ త్రీ రాకెట్ బంగాళాఖాతంలో పడిపోయింది. పదకొండు నెలల తర్వాత, అదే శ్రీహరికోటలో, ఒక టెక్నీషియన్ టవర్ ఎక్కి కేబుల్‌ని తన్నాడు... ఈ నిజమైన కథ చూడండి.",
        "అబ్దుల్ కలాం, సతీశ్ ధావన్, బాపయ్య, రోహిణి శాటిలైట్: ఆ రోజు అక్కడే ఉన్న ఇంజనీర్ల పుస్తకాలు, కలాం ప్రసంగాలు, ఇస్రో పేజీల ఆధారంగా.",
        "The story of SLV-3, India's first satellite launch vehicle, in Telugu. On 10 August 1979 a computer hold was overruled and the rocket fell into the Bay of Bengal after 317 seconds: a stuck valve had drained the control propellant before "
        "lift-off. On 18 July 1980, after a rehearsal scare, a lost TV balloon, rain and a jammed cable that technician Bapiah kicked loose, SLV-3 put the 35 kg Rohini RS-1 into orbit and India became the sixth space-faring nation. "
        "Main sources: ISRO; R. Aravamudan, ISRO: A Personal History; V.P. Sandlas, The Leapfroggers; A.P.J. Abdul Kalam, Wings of Fire and his speeches; R. Nagappa, Astropolitics (2016)."],
    "tags": ["SLV-3", "ISRO Telugu", "ISRO first rocket", "Abdul Kalam Telugu", "Abdul Kalam story", "Satish Dhawan", "Rohini satellite", "Sriharikota", "ISRO history Telugu", "SLV 3 failure", "rocket launch 1980",
             "Vikram Sarabhai", "Space Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["టవర్ ఎక్కిన మనిషి", "మన సొంత రాకెట్ కల", "కంప్యూటర్ వద్దంది", "తప్పు ఎవరిది?", "లాంచ్‌ప్యాడ్ మీద దొంగ", "పదకొండు నెలల తర్వాత", "ఆకాశం నుంచి శబ్దం"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("R. Aravamudan, ISRO: A Personal History (excerpt, DailyO)", DO), ("Sriharikota days - Madras Musings (2018)", MM), ("V.P. Sandlas on the 1980 launch (excerpt, Scroll)", SC), ("Lessons from the first flight of SLV-3 (from Sandlas' book)", AN),
        ("R. Nagappa, Development of Space Launch Vehicles in India, Astropolitics (2016)", NJ), ("A.P.J. Abdul Kalam, Wings of Fire", WG), ("Kalam on failure - Free Press Journal", FP), ("Kalam at the AIMA golden jubilee", AI), ("Kalam's speech at the ISRO training complex", KS), ("Kalam's address to the ISRO community", KA),
        ("40 years of SLV-3 - The Hindu", HI), ("SLV-3E1 - ISRO", I1), ("SLV-3E2 - ISRO", I2), ("SLV - ISRO", SL), ("Rohini RS-1 - ISRO", RS)]],
    "comment": "కలాం స్థానంలో మీరుంటే, కంప్యూటర్ మాట వినేవాళ్లా, లేక ఎగరేసేవాళ్లా?",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["climb"], "to": K["warm"], "title": "లైవ్ రాకెట్ పక్కన టవర్ ఎక్కిన మనిషి! | ISRO Bapiah Telugu", "comment": "ఇంత ధైర్యం మీరు చేసేవాళ్లా?"},
        {"from": K["dday"], "to": K["bypass"], "title": "కంప్యూటర్ ఆపేసింది... కలాం ఏం చేశారు? | SLV-3 Telugu", "comment": "ఆపేస్తారా, ఎగరేస్తారా? మీ జవాబు రాయండి."},
        {"from": K["confuse"], "to": K["risky"], "title": "కావాలనే వైర్ పీకేసిన సీనియర్! | ISRO Rehearsal Telugu", "comment": "టీమ్‌ని ఇలా టెస్ట్ చేయడం కరెక్టేనా?"},
        {"from": K["silent"], "to": K["club"], "title": "అంతరిక్షం నుంచి వచ్చిన ఆ శబ్దం! | Rohini Satellite Telugu", "comment": "ఆ శబ్దం విన్నప్పుడు అక్కడ ఉంటే మీకేమనిపించేది?"}],
    "more_shorts": [
        {"from": K["plane"], "to": K["chest"], "title": "పొగలోంచి రాకెట్ పార్ట్‌తో బయటికి వచ్చాడు! | ISRO True Story Telugu", "comment": "ఆయన స్థానంలో మీరుంటే ఏం చేసేవాళ్లు?"},
        {"from": K["tools"], "to": K["remember"], "title": "చేతితో గీసిన రాకెట్! | ISRO Old Days Telugu", "comment": "కంప్యూటర్ లేకుండా రాకెట్ కట్టగలరా?"},
        {"from": K["press"], "to": K["own"], "title": "తప్పు ఎవరిది? లీడర్ అంటే ఇతనే! | Satish Dhawan Telugu", "comment": "ఇలాంటి బాస్ మీకు దొరికారా?"},
        {"from": K["film"], "to": K["right"], "title": "రాకెట్‌ని పడేసిన చిన్న మురికి! | SLV-3 Failure Telugu", "comment": "ఇంత చిన్న మురికి ఇంత పని చేస్తుందని అనుకున్నారా?"},
        {"from": K["tv"], "to": K["cable"], "title": "లాంచ్‌కి ముందు రోజు ఎగిరిపోయిన బెలూన్! | ISRO 1980 Telugu", "comment": "ఆ బెలూన్ ఎక్కడికి వెళ్ళి ఉంటుంది?"},
        {"from": K["armed"], "to": K["off"], "title": "ఒక్క తన్నుతో కదిలిన ఇస్రో రాకెట్! | Bapiah Story Telugu", "comment": "బాపయ్య గురించి మీరు ముందు విన్నారా?"},
        {"from": K["hero"], "to": K["best"], "title": "రాకెట్‌ని మింగిన సముద్రం ముందు ఇద్దరు! | Kalam Dhawan Telugu", "comment": "మీకు ఇలాంటి గురువు ఉన్నారా? పేరు రాయండి."}],
})
