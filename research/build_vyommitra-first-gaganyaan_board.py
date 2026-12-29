"""Builds boards/queue/vyommitra-first-gaganyaan.json (space, CLAUDE.md "ISRO FIRST" item 0, 2026-12-29).

    python3.13 research/build_vyommitra-first-gaganyaan_board.py && python3.13 -m ytauto.cta boards/queue/vyommitra-first-gaganyaan.json

ANGLE: why ISRO sends a legless half-humanoid robot before any Indian astronaut. What must not go wrong (the 1983 and 2018
Soyuz aborts), how the crew gets out (Crew Escape System, TV-D1 on 21 Oct 2023 with its T-5 s hold, ten parachutes, the
Chinook air-drop test), who waits (four IAF pilots) and what the robot will sense and report on G1.
Every page below was opened on 2026-12-29. No launch day is stated: on 23 Dec 2026 the minister gave only "Q1 of 2027" as
the target, and the script says that no day is fixed, so it stays true after the launch too.
Left out (no strong source opened): Vyommitra's 800 g skull (only news and exam-prep sites), the 1983 crew's names and
G-forces (only a NASA-hosted PDF we could not open, and blogs), the COVID delay, the "10 km off Sriharikota" splash point.
Real people (the four pilots) are only named: no AI likeness; AI pictures show roles from behind.
"""
import sys

from board_dsl import Board, doc, check, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="readable text or letters, logos, flags, famous faces, any real person's face, cartoon look, magic glow, "
                "light beams, sparks, energy effects, legs on the robot, extra arms, Buddha statues, aliens")
S, C = b.ai, b.claim


def B(key, te, ro, ch, shots=None, scene=None, search="", **kw):
    """b.beat, with a short fallback photo when the first shot's file name is too long for the beat's 80-letter search field."""
    first = next((s.get("search", "") for s in shots or [] if s.get("search")), "")
    if len(search) > 80 or (not search and (not first or len(first) > 80)):
        search = "File:" + STACK
    b.beat(key, te, ro, ch, shots, scene, search=search, **kw)


def P(name, cue=""):
    """One exact, looked-at Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": 1, "pick": 1}


# ---- looked-at Commons files (contact sheets 2026-12-29)
DECK = "Gaganyaan TV-D1 successfully secured on deck 01.jpg"            # crew module craned onto a Navy ship
SHIP = "Gaganyaan TV-D1 successfully secured on deck 04.jpg"            # ship, boats and the module at sea
STACK = "TV-D1 mission stacking operations 08.jpg"                      # module hanging in the clean room
TRUCK = "TV-D1 mission stacking operations 01.jpg"                      # TV-D1 crew module + escape tower on a trailer at SHAR
LIFT = "LVM3 M4, Chandrayaan-3 - Launch vehicle lifting off from the Second Launch Pad (SLP) of SDSC-SHAR, Sriharikota (edit).jpg"
PADN = "02 GSLV Mk III D2 with GSAT-29 on Second Launch Pad of Satish Dhawan Space Centre, Sriharikota (SDSC SHAR).jpg"
CHUTE = ("The Crew Module, part the Crew Escape System (CES), floating back to earth under its parachutes over the Bay of Bengal "
         "about 2.9 km from the Satish Dhawan Space Centre, Sriharikota.JPG")
CESM = "Scaled-down model of the Crew Escape System (CES).jpg"
MS10 = "Image of the Soyuz MS-10 launch as seen from the International Space Station.jpg"
PULI = "Pulicat Lake.jpg"

ROBOT = ("a half-humanoid robot, head, arms and upper body only, no legs, smooth pale grey face panel, short dark synthetic hair, "
         "light-blue uniform top")
CAB = dict(setting="inside a small cone-shaped Indian space capsule: padded seats in a row, grey control panels with small square "
                   "buttons, one small round window, cables tied neatly along the walls",
           weather="still air inside a sealed cabin", light="soft white cabin lights and small green and amber panel lamps",
           grade="cool grey-blue with warm panel highlights, realistic documentary photograph", people="no people visible")
HALL = dict(setting="a 2020 conference hall in Bengaluru: a long desk with a white cloth, microphones, rows of chairs, a plain blue backdrop",
            weather="still air indoors", light="bright even stage lights", grade="natural colours, realistic news photograph",
            people="reporters and officials in their 30s-50s in shirts and saris, seen only from behind, faces not visible")
PAD = dict(setting="a coastal rocket launch pad on Sriharikota island, Andhra Pradesh: tall steel umbilical tower, flat sandy scrub, "
                   "casuarina trees, the Bay of Bengal behind",
           weather="humid morning, light sea haze", light="soft morning sun through haze",
           grade="natural warm colours, realistic documentary photograph", people="no people visible")
SEA = dict(setting="the open Bay of Bengal off the Andhra Pradesh coast, grey-blue water, low swell",
           weather="warm breezy day with scattered clouds", light="bright midday sun on the water",
           grade="natural sea blues, realistic documentary photograph", people="no people visible")
ROOM = dict(setting="an Indian mission control room: rows of desks with monitors showing plain curves, a big dark wall screen",
            weather="still air indoors", light="blue monitor glow and small warm desk lamps", grade="teal shadows, warm highlights",
            people="engineers in their 30s-50s in shirts, seen only from behind, faces not visible")
STEPPE = dict(setting="a flat Central Asian steppe launch site, a lone steel launch gantry, dry grass to the horizon",
              weather="cold dry night, light wind", light="dark night, one distant orange glow low on the horizon",
              grade="deep blue night, faded 1980s film look with grain", people="no people visible")
ORBIT = dict(setting="low Earth orbit about 400 km up, the curved Earth below with clouds and the Indian coastline, thin blue air line",
             weather="no air, perfectly still vacuum", light="hard white sunlight from one side, deep black space",
             grade="natural Earth colours, realistic space photograph", people="no people visible")
OLD = dict(setting="a 1961 American rocket test site on a flat sandy coast, a small white capsule on a gantry",
           weather="clear winter morning", light="hard low sun", grade="faded 1960s colour film with grain",
           people="technicians in white coats seen only from far behind, faces not visible")
TRAIN = dict(setting="an Indian astronaut training hall in Bengaluru: a capsule simulator, padded mats, a centrifuge arm in the back",
             weather="still air indoors", light="even white overhead light", grade="natural colours, realistic documentary photograph",
             people="pilots in blue flight suits seen only from behind, faces not visible")

# ---- sources (all opened 2026-12-29)
ISROG = "https://www.isro.gov.in/Gaganyaan.html"
TVD1 = "https://www.isro.gov.in/Gaganyaan_TV-D1_Mission.html"
IADT = "https://www.isro.gov.in/Integrated_Air_Drop_Test_for_Gaganyaan_Missions.html"
SDSC = "https://www.isro.gov.in/SDSC.html"
PMV = "https://www.isro.gov.in/PM_Visited_VSSC_2024.html"
PMI = "https://www.pmindia.gov.in/en/news_updates/pm-visits-vikram-sarabhai-space-center-vssc-in-thiruvananthapuram-kerala/"
AX4 = "https://www.isro.gov.in/Axiom04_mission_successfully_concluded_return_ISRO_Gaganyatri_ShubhanshuShukla.html"
DTE = "https://www.downtoearth.org.in/science-technology/shubhanshu-shukla-all-set-to-make-history-as-part-of-axiom-mission-4-ax-4"
PIBA = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2295557&reg=48&lang=1"      # 6 Aug 2026, Rajya Sabha
PIBJ = "https://pib.gov.in/PressReleasePage.aspx?PRID=2291083"                         # 29 Jul 2026, Lok Sabha
PIBN = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2217027&reg=3&lang=1"       # 21 Jan 2026
DDN = ("https://ddnews.gov.in/en/india-targets-first-uncrewed-gaganyaan-mission-with-vyommitra-in-late-2026-human-spaceflight-"
       "programme-achieves-major-milestones/")
DH = "https://www.deccanherald.com/india/lsq-gaganyaan-4265235"                       # 23 Dec 2026, Lok Sabha reply
DDI = "https://ddindia.co.in/2026/12/indias-first-human-space-mission-gaganyaan-scheduled-for-2028-jitendra-singh/"
HANS = "https://www.thehansindia.com/business/indias-1st-human-space-mission-gaganyaan-scheduled-for-2028-dr-jitendra-singh-1154891"
HINDU = ("https://www.thehindu.com/sci-tech/science/isro-to-send-lady-robot-vyomamitra-in-unmanned-gaganyaan-spacecraft-ahead-"
         "of-human-spaceflight/article30625261.ece")
IT20 = "https://www.indiatoday.in/science/story/gaganyaan-vyommitra-talking-humanoid-isro-space-1639077-2020-01-22"
IT26 = ("https://www.indiatoday.in/science/story/gaganyaan-isro-integrating-vyommitra-in-crew-module-key-safety-tests-underway-"
        "2902675-2026-04-28")
IEX = "https://indianexpress.com/article/cities/bangalore/isro-design-skull-humanoid-gaganyaan-mission-9534361/lite/"
BBC = "https://www.bbc.com/news/world-asia-india-48918280"
SPO = "https://spacepolicyonline.com/?p=65810"
SCROLL = "https://scroll.in/latest/1057911/scroll_in"
TRIB = "https://www.tribuneindia.com/news/india/test-vehicle-launch-crew-module-successfully-recovered-says-isro-chief-555382"
NGEO = "https://www.nationalgeographic.com/science/article/news-soyuz-rockets-accidents-iss-roscosmos-nasa-space"
NASA10 = "https://www.nasa.gov/blogs/spacestation/2018/10/11/statement-on-soyuz-ms-10-launch-abort/"
PLAN10 = "https://www.planetary.org/articles/soyuz-crew-abort"
HAMN = "https://www.nasa.gov/image-article/chimpanzee-ham-with-trainers/"
HAMS = "https://www.space.com/16065-space-chimp-ham.html"
TRIBG1 = "https://www.tribuneindia.com/news/india/isro-to-launch-gaganyaans-first-uncrewed-mission-g1-with-robot-vyommitra-in-december/"
TRIB24 = "https://www.tribuneindia.com/news/india/pm-reveals-names-of-gaganyaan-astronauts-595172"
SPIADT = "https://www.space.com/space-exploration/human-spaceflight/india-tests-parachutes-for-1st-ever-human-spaceflight-mission-in-2027-photos"

# ================================================================ 0 HOOK
b.look(search="File:" + STACK, **CAB)
B("seat", "ఒక స్పేస్ క్యాప్సూల్‌లో, మనిషి కూర్చోవాల్సిన సీట్‌లో... ఒక రోబో కూర్చుని ఉంది.",
  "Oka space capsule lo, manishi koorchovaalsina seat lo... oka robot koorchuni undhi.", 0, [
    S(ROBOT + ", sitting still in a padded capsule seat, seen from the side in soft shadow",
      "the robot waits alone where an astronaut should sit", "seat straps across its chest, small panel lamps glowing", "medium shot from the side, 35 mm lens",
      label="NOT A HUMAN", te="మనిషి కాదు", hero=True, frm="still", clip=(
          "the robot sits still in the capsule seat, panel lamps glowing softly.",
          "one small amber lamp on the panel blinks slowly twice.",
          "the camera moves a little closer to the seat, the light stays steady to the end.",
          "very slow push in", "no movement of the robot, only the lamp blinks", "a low steady cabin hum"))])
B("nolegs", "దానికి ముఖం ఉంది, రెండు చేతులు ఉన్నాయి. కానీ కాళ్ళు మాత్రం లేవు.",
  "Dhaaniki mukham undhi, rendu chethulu unnaayi. Kaani kaallu maathram levu.", 0, [
    S(ROBOT + ", the body ends at the waist on a flat metal base", "a robot that has no legs at all", "the flat base, cables at the waist, folded hands",
      "low three-quarter angle, 28 mm lens", cue="కాళ్ళు")])
B("proof", "ఇస్రో దాన్ని మొదటిసారి చూపించినప్పుడు, అది తనని తానే ఇలా పరిచయం చేసుకుంది.",
  "ISRO dhaanni modhatisaari choopinchinappudu, adhi thanani thaane ilaa parichayam chesukundhi.", 0,
  scene=doc("Meet Vyommitra, first Indian 'woman' to ride to space", HINDU, "THE ROBOT SPEAKS",
            ["“I am Vyommitra,” the half-humanoid tells her visitors. Her body stops at the torso and has no legs."],
            "“I am Vyommitra,” the half-humanoid tells her visitors.", style="news", outlet="The Hindu", date="22 Jan 2020"),
  search="File:" + STACK, reveal=True)
B("why", "దాని పేరు వ్యోమమిత్ర. మన ఆస్ట్రోనాట్స్ కంటే ముందు, అదే అంతరిక్షంలోకి వెళ్తుంది.",
  "Dhaani peru Vyommitra. Mana astronauts kante mundhu, adhe antharikshamloki velthundhi.", 0, [
    S(ROBOT + ", seen from behind, facing a small round capsule window with the blue Earth outside",
      "the robot looks out at the Earth", "the round window frame, blue light on its shoulders", "over-the-shoulder shot, 35 mm lens",
      label="VYOMMITRA")])
B("q", "మనిషిని కాకుండా, ఒక రోబోని ముందు ఎందుకు పంపుతున్నారు? అదే నా ప్రశ్న కూడా.",
  "Manishini kaakundaa, oka robot ni mundhu endhuku pamputhunnaaru? Adhe naa prashna kuudaa.", 0, [
    P(TRUCK), S("an empty padded capsule seat with its straps lying open", "the seat waits for its first rider", "open straps, a folded checklist card",
                "tight close-up, 85 mm lens", cue="రోబోని")])
B("fear", "ఎందుకంటే ఆ ఫ్లైట్‌లో, ఏది తప్పు జరగకూడదో... ముందు దాన్నే పరీక్షించాలి.",
  "Endhukante aa flight lo, edhi thappu jaragakoodadho... mundhu dhaanne pareekshinchaali.", 0, [
    P(LIFT + "#30"), S("rows of engineers watching a wall screen with one rising curve", "everyone watches the climb", "hands near keyboards, a headset on a desk",
                       cue="పరీక్షించాలి", **ROOM)])
B("humble", "నిజం చెప్పాలంటే, ఈ కథ చదువుతుంటే నాకే ఒళ్ళు జలదరించింది. మీతో పంచుకుంటాను.",
  "Nijam cheppaalante, ee katha chadhuvuthunte naake ollu jaladharinchindhi. Meetho panchukuntaanu.", 0, [
    F("ocean waves sunrise", PULI)])
B("promise", "ఆ రోబో పైన ఏం చూస్తుంది, కిందకి ఏం చెప్తుంది... ఈ కథ చివర్లో తెలుస్తుంది.",
  "Aa robot paina em choosthundhi, kindhaki em chepthundhi... ee katha chivarlo thelusthundhi.", 0, [
    S("the curved Earth seen through a small round capsule window, the Indian coastline under thin clouds", "the view the robot will have",
      "window frame edge, a faint reflection of panel lamps", "wide shot through the window, 24 mm lens", **ORBIT)])

# ================================================================ 1 THE ROBOT WITHOUT LEGS
b.look(search="File:" + STACK, **HALL)
B("hall", "బెంగళూరులో ఒక పెద్ద హాల్. కెమెరాలన్నీ ఒకే టేబుల్ వైపు తిరిగి ఉన్నాయి.",
  "Bengaluru lo oka peddha hall. Cameraalannee oke table vaipu thirigi unnaayi.", 1, [
    S("a long desk on a stage with microphones, a crowd of reporters holding cameras toward it", "all cameras turn to one desk",
      "camera flashes frozen as small white dots, name cards without text", "wide shot from the back of the hall, 24 mm lens")])
B("desk", "ఆ టేబుల్ దగ్గర, యూనిఫామ్ వేసుకుని, మెడలో ఐడీ కార్డుతో... ఒక రోబో కూర్చుని ఉంది.",
  "Aa table dhaggara, uniform vesukuni, medalo ID card tho... oka robot koorchuni undhi.", 1, [
    S(ROBOT + ", seated at a desk with a white cloth, a plain identity badge on a lanyard", "the robot sits at the desk like a guest",
      "a blank badge card, a microphone in front of it", "medium shot, 50 mm lens", label="ID CARD", te="గుర్తింపు కార్డు")])
B("sivan", "అది చైర్మన్‌కే స్వయంగా తనని పరిచయం చేసుకుంది. హాల్ మొత్తం ఆశ్చర్యపోయింది.",
  "Adhi chairman ke swayangaa thanani parichayam chesukundhi. Hall motham aashcharyapoyindhi.", 1, [
    S("a crowd of reporters leaning forward with phones raised toward a stage desk", "the hall is surprised",
      "raised phones with dark screens, a tangle of microphones", "wide shot from behind, 28 mm lens")])
B("tells", "తను ఏం చేయగలదో అది తనే చెప్పింది. స్విచ్ ప్యానెల్స్ ఆపరేట్ చేస్తాను అంది.",
  "Thanu em cheyagaladho adhi thane cheppindhi. Switch panels operate chesthaanu andhi.", 1,
  scene=doc("Meet Vyommitra, first Indian 'woman' to ride to space", HINDU, "IN HER OWN WORDS",
            ["Detailing her functions, she says, “I can do switch panel operations, ECLSS [environment control and life support systems] "
             "functions, be a companion, converse with the astronauts, recognise them and also respond to their queries.”"],
            "“I can do switch panel operations", style="news", outlet="The Hindu", date="22 Jan 2020"), search="File:" + STACK)
B("talk", "ఆస్ట్రోనాట్స్‌ని గుర్తుపడతాను, వాళ్ళతో మాట్లాడతాను, వాళ్ళ ప్రశ్నలకి జవాబిస్తాను అంది.",
  "Astronauts ni gurthupadathaanu, vaallatho maatlaadathaanu, vaalla prashnalaki javaabisthaanu andhi.", 1, [
    S(ROBOT + ", turning its head slightly toward an empty seat beside it", "it is ready to talk to a crew", "two seats side by side, soft cabin light",
      "medium two-shot, 35 mm lens", **CAB)])
B("half", "మరి కాళ్ళు ఎందుకు లేవు? ఒక ఇస్రో సైంటిస్ట్ చాలా సింపుల్‌గా చెప్పారు.",
  "Mari kaallu endhuku levu? Oka ISRO scientist chaalaa simple gaa cheppaaru.", 1, [P(STACK)])
B("legsdoc", "కాళ్ళు లేవు కాబట్టే దాన్ని హాఫ్ హ్యూమనాయిడ్ అంటారు. అది పక్కకి, ముందుకి మాత్రమే వంగుతుంది.",
  "Kaallu levu kaabatte dhaanni half humanoid antaaru. Adhi pakkaki, mundhuki maathrame vanguthundhi.", 1,
  scene=doc("Gaganyaan mission: Meet Vyommitra, the talking human robot that Isro will send to space", IT20, "HALF HUMANOID",
            ["\"It's called a half humanoid because it doesn't have legs. It can only bend sidewards and forward.\""],
            "\"It's called a half humanoid because it doesn't have legs.", style="news", outlet="India Today", date="22 Jan 2020"),
  search="File:" + STACK)
B("job", "అంటే దాని పని నడవడం కాదు. సీట్‌లో కూర్చుని, అన్నీ గమనించి, కిందకి చెప్పడం.",
  "Ante dhaani pani nadavadam kaadhu. Seat lo koorchuni, annee gamaninchi, kindhaki cheppadam.", 1, [
    S(ROBOT + ", sitting in the capsule seat with one hand resting on the switch panel", "the robot at work",
      "its fingers on a covered switch, a small screen with a plain curve", "medium close-up, 50 mm lens", **CAB)])
B("warn", "లోపల గాలి ఇబ్బందిగా మారితే, ముందే హెచ్చరిస్తుంది. అవసరమైతే గాలిని కూడా మారుస్తుంది.",
  "Lopala gaali ibbandhigaa maarithe, mundhe hechcharisthundhi. Avasaramaithe gaalini kuudaa maaruthundhi.", 1, [
    S("one amber warning lamp glowing on a capsule panel beside a small air vent", "a warning before the air goes wrong",
      "the vent grille, a thin thread fluttering in the air flow", "tight close-up, 85 mm lens", label="AIR WARNING", te="గాలి హెచ్చరిక", **CAB)])
B("iisu", "దీన్ని తయారు చేసింది తిరువనంతపురంలోని ఇస్రో యూనిట్. ఒక ఏడాది కష్టం ఇది.",
  "Dheenni thayaaru chesindhi Thiruvananthapuram loni ISRO unit. Oka edaadhi kashtam idhi.", 1, [
    S("an Indian electronics workbench with robot arm parts, small motors and wires laid out neatly", "a year of building",
      "a soldering iron, a robot hand without its cover, coconut trees seen through the window", "high three-quarter angle, 28 mm lens",
      setting="a clean electronics lab in Thiruvananthapuram, Kerala, white benches, a window with coconut palms",
      light="soft daylight and white lab lamps", people="no people visible")])
B("dec20", "అదే రోజు చైర్మన్ ఒక మాట చెప్పారు. రోబోతో మొదటి ఫ్లైట్, ట్వంటీ ట్వంటీ డిసెంబర్ ప్రాంతంలో.",
  "Adhe roju chairman oka maata cheppaaru. Robot tho modhati flight, twenty twenty December praanthamlo.", 1, [
    S("a desk calendar turned to December on a stage desk, a microphone beside it", "a date is promised",
      "the calendar has no readable text, only a red ring around one square", "tight close-up, 85 mm lens", label="DECEMBER 2020")])
B("twist", "కానీ కథ అడ్డం తిరిగింది. ఆ డిసెంబర్ వచ్చింది, వెళ్ళింది. రోబో భూమి మీదే ఉంది. ఎందుకు?",
  "Kaani katha addam thirigindhi. Aa December vachindhi, vellindhi. Robot bhoomi meedhe undhi. Endhuku?", 1, [
    S(ROBOT + ", sitting under a dust cover sheet in a dim store room, only its shoulders and head shape visible", "the robot still waits on the ground",
      "a thin plastic cover, dust in a slanted light", "medium shot, 35 mm lens", setting="a dim clean store room with metal racks",
      light="one slanted beam of daylight from a high window", people="no people visible")], reveal=True)
B("years", "ఆ రోజు నుంచి ఆరేళ్ళు గడిచాయి. ట్వంటీ ట్వంటీ సిక్స్ చివరికి కూడా, అది ఇంకా ఇక్కడే ఉంది.",
  "Aa roju nunchi aarellu gadichaayi. Twenty twenty six chivariki kuudaa, adhi inkaa ikkade undhi.", 1, [
    P(STACK + "#20"), F("clouds time sky", PADN, cue="ట్వంటీ")])
B("whywait", "ఒక రోబో కోసం ఇంత లేట్ ఎందుకు? ఎందుకంటే దాని ఫ్లైట్, నిజానికి మనుషుల ఫ్లైట్‌కి రిహార్సల్.",
  "Oka robot kosam intha late endhuku? Endhukante dhaani flight, nijaaniki manushula flight ki rehearsal.", 1, [
    S("a capsule simulator with an open hatch and steps leading up to it", "a rehearsal for the real crew",
      "the open hatch, a padded seat inside", "wide shot, 24 mm lens", **TRAIN)])
B("jobs", "దాని లిస్ట్‌లో ఉన్న పనులు చూడండి.", "Dhaani list lo unna panulu choodandi.", 1,
  scene=check("VYOMMITRA'S JOBS", ("స్విచ్ ప్యానెల్స్", True, 0.5), ("లైఫ్ సపోర్ట్ చెక్", True, 1.3), ("ఆస్ట్రోనాట్స్‌తో మాటలు", True, 2.1),
              ("కాళ్ళతో నడక", False, 2.9)), search="File:" + STACK)
B("ecl", "లైఫ్ సపోర్ట్ అంటే, లోపల వేడి, తేమ, గాలి ఒత్తిడి, కార్బన్ డయాక్సైడ్... అన్నీ సరిగ్గా ఉంచే సిస్టమ్.",
  "Life support ante, lopala vedi, thema, gaali otthidi, carbon dioxide... annee sariggaa unche system.", 1, [
    S("a compact grey life-support unit with small fans, pipes and a gauge, mounted inside a capsule wall", "the machine that keeps the air alive",
      "a small round pressure gauge, neatly bundled pipes", "medium close-up, 50 mm lens", label="LIFE SUPPORT", **CAB)])
B("small", "ఆ సిస్టమ్‌లో ఒక చిన్న వెర్షన్‌ని, మనిషి లేని ఫ్లైట్లలోనే పరీక్షిస్తారు.",
  "Aa system lo oka chinna version ni, manishi leni flight lalone pareekshisthaaru.", 1, [P(STACK + "#45")])

# ================================================================ 2 ANIMALS FIRST?
b.look(search="File:" + PADN, **OLD)
B("before", "ఇప్పుడు ఒక్కసారి వెనక్కి వెళ్దాం. అంతరిక్షంలోకి మనుషుల కంటే ముందు వెళ్ళింది ఎవరు?",
  "Ippudu okkasaari venakki veldhaam. Antharikshamloki manushula kante mundhu vellindhi evaru?", 2, [
    F("night sky stars", MS10)])
B("animals", "మనుషులు కాదు, జంతువులు. అంతరిక్షంలోకి వెళ్ళిన మొదటి ప్రాణులు అవే.",
  "Manushulu kaadhu, janthuvulu. Antharikshamloki vellina modhati praanulu ave.", 2, [
    S("a small white bell-shaped test capsule standing on a gantry on a sandy coast", "a capsule built for an animal",
      "rivets, a small round hatch, sea wind on the grass", "wide shot, 28 mm lens", label="ANIMALS FIRST", te="ముందు జంతువులు")])
B("ham", "నైంటీన్ సిక్స్టీ వన్ జనవరిలో, అమెరికా హామ్ అనే ఒక చింపాంజీని పైకి పంపింది.",
  "Nineteen sixty one January lo, America Ham ane oka chimpanzee ni paiki pampindhi.", 2, [
    S("a small padded couch shaped like a box with straps, inside an open test capsule", "the seat made for the chimpanzee",
      "canvas straps, a small padded headrest, steel frame", "tight close-up, 85 mm lens", label="HAM, 1961")])
B("couch", "దాన్ని ఒక చిన్న పెట్టె లాంటి సీట్‌లో పడుకోబెట్టి, బెల్టులతో కట్టి పంపారు.",
  "Dhaanni oka chinna pette laanti seat lo padukobetti, beltulatho katti pampaaru.", 2, [
    S("a small closed box-shaped couch with a round window lid on a workbench, belts hanging from its side", "the box that flew",
      "leather belts, steel buckles, a round porthole lid", "medium close-up, 50 mm lens")])
B("three", "దాని వయసు మూడేళ్ళు. అంటే మన ఇళ్ళల్లో ఎల్కేజీకి వెళ్ళే పిల్లాడి వయసు.",
  "Dhaani vayasu moodellu. Ante mana illallo LKG ki velle pillaadi vayasu.", 2, [
    S("a small Indian school bag and a tiny water bottle on a wooden bench", "the age of a small child",
      "a cloth school bag, a steel water bottle, morning light", "tight close-up, 85 mm lens",
      setting="a small Telugu town verandah in the morning", light="soft morning sun", grade="warm natural colours, realistic photograph",
      people="no people visible")])
B("shep", "అది క్షేమంగా తిరిగొచ్చాకే, మొదటి అమెరికన్ మనిషి అంతరిక్షంలోకి వెళ్ళాడు.",
  "Adhi kshemangaa thirigochchaake, modhati American manishi antharikshamloki vellaadu.", 2, [
    S("a recovery ship deck at sea with a small white capsule lifted on a crane", "the chimpanzee comes back safe",
      "sailors seen far away from behind, the sea calm", "wide shot, 28 mm lens", setting="the deck of a 1961 navy recovery ship in the Atlantic",
      light="bright afternoon sun"), F("ocean waves", SHIP, cue="మనిషి")])
B("india", "కానీ మన ఇస్రో తేల్చి చెప్పింది. జంతువులు కాదు, హ్యూమనాయిడ్ రోబోలు.",
  "Kaani mana ISRO thelchi cheppindhi. Janthuvulu kaadhu, humanoid robots.", 2, [
    S(ROBOT + ", standing on a lab trolley under bright clean-room light", "India's answer: a robot", "white clean-room walls, a trolley with soft straps",
      "medium shot, 35 mm lens", setting="an ISRO clean room with white walls and blue floor", light="bright even white light",
      grade="clean natural colours, realistic photograph", people="no people visible", label="NO ANIMALS", te="జంతువులు లేవు")])
B("bbc", "బీబీసీ కూడా రాసింది. మనం జంతువుల్ని పంపం, రోబోల్ని పంపుతాం అని.",
  "BBC kuudaa raasindhi. Manam janthuvulni pampam, robots ni pamputhaam ani.", 2,
  scene=doc("Why is India sending humanoid robots into space?", BBC, "NO ANIMALS",
            ["But, unlike other nations that have carried out human space flights, India will not fly animals into space."],
            "India will not fly animals into space.", style="news", outlet="BBC News", date="25 Jul 2019"), search="File:" + PADN)
B("radi", "బరువు లేని స్థితి, రేడియేషన్... ఇవి మనిషి శరీరాన్ని ఏం చేస్తాయో తెలుసుకోవడానికే ఇది.",
  "Baruvu leni sthithi, radiation... ivi manishi shareeraanni em chesthaayo thelusukovadaanike idhi.", 2, [
    S("a pen and a small notebook floating freely inside a capsule cabin", "weightless inside the cabin", "the pen drifting, a strap loose in the air",
      "medium close-up, 50 mm lens", **CAB)])
B("norisk", "రోబో అయితే, ఏ ప్రాణానికీ రిస్క్ లేదు. పైగా అది ప్రతి క్షణం లెక్కలు చెప్తూనే ఉంటుంది.",
  "Robot aithe, e praanaanikee risk ledhu. Paigaa adhi prathi kshanam lekkalu chepthoone untundhi.", 2, [
    S("a monitor in a control room showing many small steady curves", "the numbers keep coming", "plain curves, no readable text",
      "tight close-up, 85 mm lens", **ROOM)])

# ================================================================ 3 WHAT MUST NOT GO WRONG
b.look(search="File:" + MS10, **STEPPE)
B("worst", "ఇప్పుడు అసలు భయం గురించి మాట్లాడుకుందాం. రాకెట్ పైకి లేస్తుండగానే ఏదైనా తప్పు జరిగితే?",
  "Ippudu asalu bhayam gurinchi maatlaadukundhaam. Rocket paiki lesthundagaane edhainaa thappu jarigithe?", 3, [
    S("a tall rocket standing alone on a launch pad at night under floodlights", "the moment before a launch",
      "floodlights, thin vapour drifting from the rocket's side", "low angle, 24 mm lens", label="WHAT IF?", te="తప్పు జరిగితే?")])
B("1983", "నైంటీన్ ఎయిటీ త్రీలో, సోవియట్ యూనియన్‌లో సరిగ్గా అదే జరిగింది.",
  "Nineteen eighty three lo, Soviet Union lo sariggaa adhe jarigindhi.", 3, [
    S("a lone steel launch gantry on a flat steppe at night, a distant orange glow at its base", "a night launch goes wrong",
      "smoke drifting low across the ground, the glow far away", "wide shot, 24 mm lens", frm="still", clip=(
          "the gantry stands still on the dark steppe, a faint orange glow at its base.",
          "low smoke drifts slowly across the ground from left to right.",
          "the camera holds, the glow stays steady and the night stays dark to the end.",
          "locked-off camera", "only smoke moves, nothing collapses", "wind and a distant low rumble"))])
B("fire", "లాంచ్‌కి కొన్ని క్షణాల ముందు, ఆ సోయుజ్ రాకెట్‌కి మంటలు అంటుకున్నాయి.",
  "Launch ki konni kshanaala mundhu, aa Soyuz rocket ki mantalu antukunnaayi.", 3, [
    S("the base of a rocket on a launch pad lit orange from below, thick smoke rising", "fire at the foot of the rocket",
      "smoke, steel beams, orange light on metal", "low close angle, 35 mm lens")])
B("tower", "అప్పుడు పైన ఉన్న చిన్న ఎస్కేప్ టవర్ మండింది. క్యాప్సూల్‌ని రాకెట్ నుంచి లాగేసింది.",
  "Appudu paina unna chinna escape tower mandindhi. Capsule ni rocket nunchi laagesindhi.", 3, [
    S("the tip of a rocket at night with a thin escape tower on top, small rocket nozzles around it", "the tower that pulls the crew away",
      "the slim tower, the nose cone, dark sky", "telephoto close-up, 135 mm lens", label="ESCAPE TOWER", te="తప్పించుకునే టవర్")], reveal=True)
B("lived", "లోపల ఉన్న కాస్మోనాట్స్... ఏమీ కాకుండా ప్రాణాలతో బయటపడ్డారు.",
  "Lopala unna cosmonauts... emee kaakundaa praanaalatho bayatapaddaaru.", 3,
  scene=doc("Soyuz rocket failure: What it means for the International Space Station", NGEO, "UNHARMED",
            ["The Russian space program has not had a crew fatality since 1971, and it hasn't seen a crewed launch failure since 1983, when a "
             "Soyuz rocket caught fire just before launch. Those cosmonauts safely aborted and were unharmed."],
            "Those cosmonauts safely aborted and were unharmed.", style="news", outlet="National Geographic", date="11 Oct 2018"),
  search="File:" + STACK)
B("2018", "ఇది ఇక్కడితో ఆగలేదు. ట్వంటీ ఎయిటీన్ అక్టోబర్‌లో, మళ్ళీ ఇలాంటిదే జరిగింది.",
  "Idhi ikkadithoo aagaledhu. Twenty eighteen October lo, malli ilaantidhe jarigindhi.", 3, [P(MS10)])
B("weight", "ఆస్ట్రోనాట్స్‌కి సడన్‌గా బరువు లేనట్టు అనిపించింది. లాంచ్ అయిన దాదాపు రెండు నిమిషాలకే.",
  "Astronauts ki sudden gaa baruvu lenattu anipinchindhi. Launch aina dhaadhaapu rendu nimishaalake.", 3, [
    S("two empty spacesuit gloves floating up slightly inside a dim capsule", "the cabin goes weightless too early",
      "gloves drifting, a strap rising, warning lamps", "medium close-up, 50 mm lens", **CAB)])
B("fall", "లెక్క తప్పింది. అంటే... రాకెట్ కిందకి పడిపోవడం మొదలైంది.", "Lekka thappindhi. Ante... rocket kindhaki padipovadam modhalaindhi.", 3, [
    S("a rocket's white exhaust trail in a blue sky bending sharply off its straight line", "the climb breaks", "the bent trail, clear blue sky",
      "telephoto shot, 200 mm lens", light="bright day", setting="the sky high above a Central Asian steppe", weather="clear sky")], reveal=True)
B("abort", "వెంటనే ఎమర్జెన్సీ సిస్టమ్ పని చేసింది. క్యాప్సూల్ రాకెట్ నుంచి విడిపోయింది.",
  "Ventane emergency system pani chesindhi. Capsule rocket nunchi vidipoyindhi.", 3, [
    S("a small capsule separating from a rocket high in the sky, the rocket falling away below", "the capsule breaks free",
      "a gap of sky between capsule and rocket", "telephoto shot, 200 mm lens", light="bright day", setting="high blue sky over a dry steppe",
      weather="clear sky", label="ABORT", te="ఆపేయ్")])
B("7g", "కిందకి దిగేటప్పుడు, వాళ్ళ మీద దాదాపు ఏడు రెట్ల బరువు పడింది.",
  "Kindhaki dhigetappudu, vaalla meedha dhaadhaapu edu retla baruvu padindhi.", 3, [
    S("a capsule under one orange-and-white parachute above a flat steppe", "a hard ride down", "the parachute lines tight, dust below",
      "wide shot, 35 mm lens", light="bright day", setting="above a flat dry steppe", weather="clear windy day")])
B("70kg", "అంటే మీ బరువు డెబ్బై కిలోలు అయితే, ఒక్కసారిగా నాలుగు వందల తొంభై కిలోలు.",
  "Ante mee baruvu debbai kilolu aithe, okkasaarigaa naalugu vandhala thombhai kilolu.", 3,
  scene=check("SEVEN TIMES YOUR WEIGHT", ("మీ బరువు: డెబ్బై కిలోలు", True, 0.6), ("ఏడు రెట్లు", True, 1.6), ("నాలుగు వందల తొంభై కిలోలు", True, 2.6)),
  search="File:" + MS10)
B("nasa", "కొన్ని గంటల్లోనే నాసా ప్రకటించింది. ఇద్దరూ క్షేమంగా ఉన్నారు. మరి మన గగన్‌యాన్‌లో ఏర్పాటు ఏంటి?",
  "Konni gantallone NASA prakatinchindhi. Iddharuu kshemangaa unnaaru. Mari mana Gaganyaan lo erpaatu enti?", 3,
  scene=doc("Statement on Soyuz MS-10 Launch Abort", NASA10, "BOTH SAFE",
            ["NASA astronaut Nick Hague and Russian cosmonaut Alexey Ovchinin are in good condition following today's aborted launch."],
            "are in good condition following today's aborted launch.", outlet="NASA", date="11 Oct 2018"), search="File:" + MS10, reveal=True)
B("lesson", "ఒక్క మాటలో చెప్పాలంటే... రాకెట్ ఫెయిల్ అవ్వచ్చు. కానీ మనిషి బతకాలి.",
  "Okka maatalo cheppaalante... rocket fail avvachchu. Kaani manishi bathakaali.", 3, [P(CESM)])
B("ces", "అందుకే మన గగన్‌యాన్ రాకెట్ పైన కూడా, ఒక క్రూ ఎస్కేప్ సిస్టమ్ ఉంటుంది.",
  "Andhuke mana Gaganyaan rocket paina kuudaa, oka crew escape system untundhi.", 3, [
    P(TRUCK + "#15"), S("the tall pointed escape tower on top of a white crew capsule, small motor nozzles around its base", "our own escape tower",
                "nozzle rings, white paint, rivets", "low angle close-up, 85 mm lens", cue="క్రూ", **PAD)])
B("motors", "అందులో చాలా వేగంగా మండే సాలిడ్ మోటార్లు ఉంటాయి. క్షణాల్లో పని చేస్తాయి.",
  "Andhulo chaalaa vegangaa mande solid motors untaayi. Kshanaallo pani chesthaayi.", 3, [
    S("a row of four short thick solid rocket motors on a test stand in a hangar", "the motors that fire in a blink",
      "steel casings, nozzles, safety tags", "medium shot, 35 mm lens", setting="a clean ISRO motor test hangar with a high roof",
      light="even white hangar light", grade="natural colours, realistic photograph", people="no people visible", label="SOLID MOTORS")])
B("where", "ప్యాడ్ మీద అయినా, పైకి వెళ్తున్నప్పుడు అయినా... క్యాప్సూల్‌ని దూరంగా లాగేస్తాయి.",
  "Pad meedha ainaa, paiki velthunnappudu ainaa... capsule ni dhooramgaa laagesthaayi.", 3, [
    S("a launch pad seen from far away across flat scrub, the rocket tiny against a hazy sky", "safety distance",
      "casuarina trees in front, haze over the sea", "wide shot, 24 mm lens", **PAD)])
B("testq", "కానీ ఒక ప్రశ్న. ఈ సిస్టమ్ పని చేస్తుందని, మనిషిని కూర్చోబెట్టకుండా ఎలా తెలుస్తుంది?",
  "Kaani oka prashna. Ee system pani chesthundhani, manishini koorchobettakundaa elaa thelusthundhi?", 3, [P(CESM + "#15")])

# ================================================================ 4 SRIHARIKOTA, FIVE SECONDS
b.look(search="File:" + TRUCK, **PAD)
B("ap", "ఇక్కడే అసలు కథ మొదలైంది. జవాబు మన ఆంధ్రప్రదేశ్ తీరంలోనే దొరికింది. శ్రీహరికోటలో.",
  "Ikkade asalu katha modhalaindhi. Javaabu mana Andhra Pradesh theeramlone dhorikindhi. Sriharikota lo.", 4, [P(PULI), F("sea waves coast", PULI, cue="శ్రీహరికోటలో")])
B("map", "సముద్రం పక్కనే ఉన్న ఈ దీవే, ఇండియా స్పేస్‌పోర్ట్. ఇక్కడి నుంచే గగన్‌యాన్ వెళ్తుంది.",
  "Samudhram pakkane unna ee dheeve, India spaceport. Ikkadi nunche Gaganyaan velthundhi.", 4,
  scene=geomap([([80.2256, 13.6281], "SRIHARIKOTA", 0.6), ([80.2707, 13.0827], "CHENNAI", 1.8), ([79.9865, 14.4426], "NELLORE", 2.6)]),
  search="File:" + PULI)
B("date", "ట్వంటీ ట్వంటీ త్రీ, అక్టోబర్ ట్వంటీ ఫస్ట్. ఉదయం ఒక ప్రత్యేకమైన రాకెట్ రెడీగా ఉంది.",
  "Twenty twenty three, October twenty first. Udhayam oka prathyekamaina rocket readygaa undhi.", 4, [
    S("a slim white single-stage test rocket on a coastal launch pad, a pointed capsule and tower on its top", "the test rocket waits",
      "the white body, the dark escape tower on top, haze", "low angle, 24 mm lens", hero=True, frm="still", label="TV-D1", clip=(
          "the slim rocket stands still on the pad in morning haze.",
          "thin sea mist drifts slowly across the base of the pad.",
          "the camera tilts up slowly to the capsule on top, the light stays steady.",
          "slow tilt up", "only mist moves, the rocket stays still", "sea wind and distant birds"))])
B("tvd1", "దాని పేరు టీవీ డీ వన్. పైన ఒక ఖాళీ క్యాప్సూల్, దాని పైన ఎస్కేప్ సిస్టమ్.",
  "Dhaani peru TV D one. Paina oka khaalee capsule, dhaani paina escape system.", 4, [P(TRUCK + "#55"), P(STACK + "#50", cue="క్యాప్సూల్")])
B("tall", "దాని పొడవు దాదాపు ముప్పై ఐదు మీటర్లు. అంటే పన్నెండు అంతస్తుల బిల్డింగ్ అంత.",
  "Dhaani podavu dhaadhaapu muppai aidhu meetarlu. Ante pannendu anthasthula building antha.", 4, [
    S("the test rocket on its pad next to a twelve-storey apartment block drawn as a faint outline beside it for scale", "how tall it stands",
      "a thin dotted outline of the building, the rocket in sunlight", "wide shot, 24 mm lens", label="35 METRES", te="పన్నెండు అంతస్తులు")])
B("44t", "బయలుదేరేటప్పుడు దాని బరువు నలభై నాలుగు టన్నులు. అంటే దాదాపు పది ఏనుగులు. మామూలు విషయం కాదు.",
  "Bayaludheretappudu dhaani baruvu nalabhai naalugu tannulu. Ante dhaadhaapu padhi enugulu. Maamoolu vishayam kaadhu.", 4, [P(TRUCK + "#30")])
B("cm45", "పైన ఉన్న ఆ ఖాళీ క్యాప్సూల్ ఒక్కటే, నాలుగు వేల ఐదు వందల కిలోలు.",
  "Paina unna aa khaalee capsule okkate, naalugu vela aidhu vandhala kilolu.", 4, [P(STACK + "#10")])
B("late", "ముందు వాతావరణం వల్ల లాంచ్ కొంచెం లేట్ అయ్యింది. తర్వాత కౌంట్‌డౌన్ మళ్ళీ మొదలైంది.",
  "Mundhu vaathaavaranam valla launch konchem late ayyindhi. Tharvaatha countdown malli modhalaindhi.", 4, [
    F("rain clouds sky", PADN), S("a big digital countdown clock in a control room, its digits blurred", "the countdown runs again",
                                 "blurred red digits, a wall of screens", "medium shot, 35 mm lens", cue="కౌంట్‌డౌన్", **ROOM)])
B("eight", "నిజానికి ముందు అనుకున్న టైమ్, ఉదయం ఎనిమిది గంటలు.", "Nijaaniki mundhu anukunna time, udhayam enimidhi gantalu.", 4, [
    S("a wall clock in a control room showing eight o'clock, monitors glowing below it", "the planned time", "the clock hands at eight, no numbers readable",
      "medium shot, 35 mm lens", **ROOM)])
B("5s", "సరిగ్గా ఐదు సెకన్లు మిగిలి ఉండగా... కంప్యూటర్ లాంచ్‌ని ఆపేసింది.",
  "Sariggaa aidhu secanlu migili undagaa... computer launch ni aapesindhi.", 4, [
    S("a control room monitor showing a flat stopped curve and one red block", "the computer stops the launch at five seconds",
      "the red block, a hand frozen above a keyboard", "tight close-up, 85 mm lens", label="T-5 SECONDS", te="ఐదు సెకన్లు", **ROOM)], reveal=True)
B("still", "లైవ్‌లో అందరూ చూస్తుండగానే, రాకెట్ కదల్లేదు. పొగ కూడా రాలేదు.",
  "Live lo andharuu choosthundagaane, rocket kadhalledhu. Poga kuudaa raaledhu.", 4, [
    S("the test rocket standing silent on its pad, no smoke at all, birds flying past", "nothing moves on the pad", "still air, a few birds",
      "wide shot, 28 mm lens")])
B("anom", "తర్వాత ఇస్రో చైర్మన్ చెప్పారు. అది ఒక మానిటరింగ్ లోపం అని.",
  "Tharvaatha ISRO chairman cheppaaru. Adhi oka monitoring lopam ani.", 4,
  scene=doc("India Aces Crew Capsule Abort Test", SPO, "A MONITORING ANOMALY",
            ["The countdown resumed and got as far as 5 seconds before liftoff when the automated launch sequence stopped the launch."],
            "got as far as 5 seconds before liftoff when the automated launch sequence stopped the launch.", style="news",
            outlet="SpacePolicyOnline", date="21 Oct 2023"), search="File:" + TRUCK)
B("fix", "లోపం కనిపెట్టారు, సరి చేశారు. కొత్త టైమ్, ఉదయం పది గంటలు.",
  "Lopam kanipettaaru, sari chesaaru. Kottha time, udhayam padhi gantalu.", 4, [
    S("engineers at desks leaning toward one screen, one of them pointing at a single line", "the fault is found",
      "a pointing hand, coffee cups, headsets", "medium shot from behind, 35 mm lens", **ROOM)])
B("lift", "పది గంటలకి... ఈసారి రాకెట్ నిజంగానే పైకి లేచింది.", "Padhi gantalaki... eesaari rocket nijangaane paiki lechindhi.", 4, [
    P(LIFT + "#40")])
B("mach", "శబ్దం కంటే వేగంగా వెళ్తూ, దాదాపు పన్నెండు కిలోమీటర్ల ఎత్తుకి చేరింది.",
  "Shabdham kante vegangaa velthuu, dhaadhaapu pannendu kilometarla etthuki cherindhi.", 4, [
    S("a slim rocket climbing fast through a thin cloud layer, a white trail behind it", "faster than sound", "the trail, the cloud layer below",
      "telephoto shot, 200 mm lens", setting="the sky high above the Andhra Pradesh coast", weather="clear sky with thin clouds",
      light="bright morning sun", label="MACH 1.2")])
B("plane", "అంటే మనం ఎక్కే విమానాలు ఎగిరే ఎత్తు. అక్కడే ఇంజనీర్లు కావాలని ఒక ఎమర్జెన్సీ సృష్టించారు.",
  "Ante manam ekke vimaanaalu egire etthu. Akkade engineers kaavaalani oka emergency srushtinchaaru.", 4, [
    S("a passenger jet far away at cruising height above white clouds, a thin rocket trail crossing far behind it", "the height where jets fly",
      "two contrails, the cloud sea below", "telephoto shot, 200 mm lens", setting="high above the clouds", weather="clear sky",
      light="bright morning sun")])
B("pull", "ఎస్కేప్ మోటార్లు మండాయి. క్యాప్సూల్ రాకెట్ నుంచి దూరంగా వెళ్ళిపోయింది.",
  "Escape motors mandaayi. Capsule rocket nunchi dhooramgaa vellipoyindhi.", 4, [
    S("a white capsule with its tower pulling away from a rocket body high in the sky, small white exhaust plumes", "the capsule escapes",
      "a growing gap of blue sky, exhaust plumes", "telephoto shot, 200 mm lens", setting="the sky high above the sea",
      weather="clear sky", light="bright morning sun", label="ESCAPE", te="తప్పించుకుంది")])
B("17km", "దాదాపు పదిహేడు కిలోమీటర్ల ఎత్తులో, క్యాప్సూల్ ఆ టవర్ నుంచి కూడా విడిపోయింది.",
  "Dhaadhaapu padhihedu kilometarla etthulo, capsule aa tower nunchi kuudaa vidipoyindhi.", 4, [
    S("a cone-shaped white capsule falling alone high above the sea, the empty tower flying away above it", "the capsule is on its own",
      "the tower small above, the sea far below", "wide shot, 35 mm lens", setting="high above the Bay of Bengal", weather="clear sky",
      light="bright morning sun")])
B("10chute", "తర్వాత ఒకదాని వెనక ఒకటి, మొత్తం పది పారాచూట్లు తెరుచుకున్నాయి. క్యాప్సూల్ ఎక్కడ దిగింది?",
  "Tharvaatha okadhaani venaka okati, motham padhi paarachootlu therachukunnaayi. Capsule ekkada dhigindhi?", 4, [
    S("a white cone-shaped capsule hanging under three huge orange-and-white main parachutes over the sea", "ten parachutes, one after another",
      "the canopies full of air, lines taut, the sea below", "wide low angle, 28 mm lens", hero=True, frm="still", label="10 PARACHUTES",
      te="పది పారాచూట్లు", clip=(
          "the capsule hangs under three big parachutes over the sea.",
          "the parachute cloth ripples gently in the wind.",
          "the capsule sways a little and sinks slowly lower, the light stays steady.",
          "slow tilt down", "gentle sway, nothing tears or appears", "wind in the canopies"), **SEA)], reveal=True)
B("steps", "ఆ రోజు టెస్ట్‌లో ఏం జరిగిందో ఒక్కసారి చూడండి.", "Aa roju test lo em jarigindho okkasaari choodandi.", 4,
  scene=check("TV-D1, 21 OCT 2023", ("శబ్దం కంటే వేగం", True, 0.4), ("ఎస్కేప్", True, 1.1), ("పది పారాచూట్లు", True, 1.8), ("సముద్రంలో దిగింది", True, 2.5)),
  search="File:" + CHUTE)
B("splash", "నీళ్ళని తాకేటప్పుడు దాని వేగం, సెకనుకి ఎనిమిదిన్నర మీటర్లు మాత్రమే. అంటే ఒక వేగమైన సైకిల్ అంత.",
  "Neellani thaaketappudu dhaani vegam, secanuki enimidhinnara meetarlu maathrame. Ante oka vegamaina cycle antha.", 4, [
    P(CHUTE), S("a white capsule floating on grey-blue sea water, small waves around it", "the capsule rests on the sea",
                "white foam ring, the deflated parachute floating", "wide shot, 35 mm lens", cue="నీళ్ళని", frm="still", clip=(
                    "the capsule floats still on the sea.",
                    "small waves lift it gently up and down.",
                    "the camera holds, the sun glints on the water and the light stays steady.",
                    "locked-off camera", "gentle swell only", "small waves lapping"), **SEA)])
B("float", "అది మునిగిపోకుండా లోపల తేలే బ్లాకులు పెట్టారు. ఎక్కడుందో చెప్పడానికి, ఒక లొకేషన్ ట్రాన్స్‌మిటర్ కూడా ఉంది.",
  "Adhi munigipokundaa lopala thele blocklu pettaaru. Ekkadundho cheppadaaniki, oka location transmitter kuudaa undhi.", 4, [
    S("a bright orange sea-marker dye patch spreading on blue water beside a floating white capsule", "the capsule tells where it is",
      "the orange dye, a small antenna on the capsule", "high angle, 35 mm lens", **SEA)])
B("navy", "అక్కడే ఎదురుచూస్తున్న నేవీ, దాన్ని పట్టుకుని ఒడ్డుకి తెచ్చింది.",
  "Akkade edhuruchoosthunna Navy, dhaanni pattukuni odduki thechchindhi.", 4, [P(SHIP), P(DECK, cue="ఒడ్డుకి")])
B("isrodoc", "ఆ రోజు ఇస్రో తన వెబ్‌సైట్‌లో, చాలా సింపుల్‌గా ఒకే లైన్ రాసింది.",
  "Aa roju ISRO thana website lo, chaalaa simple gaa oke line raasindhi.", 4,
  scene=doc("Gaganyaan TV-D1 Mission", TVD1, "IT WORKED",
            ["TV D1 Test Flight is accomplished. Crew Escape System performed as intended."],
            "Crew Escape System performed as intended.", outlet="ISRO", date="2023"), search="File:" + DECK, reveal=True)
B("empty", "ఆ క్యాప్సూల్ లోపల ఎవరూ లేరు. కానీ రేపు అదే చోట, మన వాళ్ళు ఉంటారు.",
  "Aa capsule lopala evaruu leru. Kaani repu adhe chota, mana vaallu untaaru.", 4, [P(DECK + "#25")])

# ================================================================ 5 THE PARACHUTES AND THE FOUR PILOTS
b.look(search="File:" + CHUTE, **SEA)
B("drop", "ఒక హెలికాప్టర్ క్యాప్సూల్‌ని ఆకాశంలోంచి వదిలేసింది. పారాచూట్ల కోసం ఇస్రో చేసిన వింత టెస్ట్ ఇది.",
  "Oka helicopter capsule ni aakaashamlonchi vadhilesindhi. Paarachootla kosam ISRO chesina vintha test idhi.", 5, [
    S("the twin-rotor helicopter climbing with the capsule swinging gently below it", "carrying almost five tonnes",
      "the cable taut, the capsule small below", "telephoto shot, 135 mm lens", frm="still", clip=(
          "the helicopter hangs in the sky with the capsule below it on a cable.",
          "the capsule sways gently on the cable.",
          "the camera holds as the helicopter moves very slowly to the right, the light stays steady.",
          "slow pan right", "steady flight, nothing falls yet", "deep rotor thump"))])
B("chinook", "ట్వంటీ ట్వంటీ ఫైవ్ ఆగస్ట్. ఎయిర్ ఫోర్స్ చినూక్ హెలికాప్టర్ పైకి లేచింది. కింద, దాదాపు నాలుగు పాయింట్ ఎనిమిది టన్నుల డమ్మీ క్యాప్సూల్.",
  "Twenty twenty five August. Air Force Chinook helicopter paiki lechindhi. Kindha, dhaadhaapu naalugu point enimidhi tannula dummy capsule.", 5,
  scene=doc("ISRO accomplishes first Integrated Air Drop Test for Gaganyaan Missions successfully", IADT, "DROPPED FROM 3 KM",
            ["In IADT-01, the simulated Crew module (~4.8 t) with Parachute system was released from an altitude of about 3 km using Indian Air "
             "Force's Chinook Heavy lift helicopter."],
            "released from an altitude of about 3 km", outlet="ISRO", date="24 Aug 2025"), search="File:" + CHUTE)
B("3km", "మూడు కిలోమీటర్ల ఎత్తు నుంచి, దాన్ని కిందకి వదిలేశారు. అంటే చార్మినార్‌ని యాభై సార్లకి పైగా పేర్చినంత ఎత్తు.",
  "Moodu kilometarla etthu nunchi, dhaanni kindhaki vadhilesaaru. Ante Charminar ni yaabhai saarlaki paigaa perchinantha etthu.", 5, [
    S("a white capsule falling free in the sky just after release, a helicopter small above it", "the capsule is let go", "clear sky, the empty cable above",
      "low angle telephoto, 200 mm lens", weather="clear sky")])
B("25m", "అందులో ఒక్కో మెయిన్ పారాచూట్ వెడల్పు ఇరవై ఐదు మీటర్లు. అంటే ఒక క్రికెట్ పిచ్ కంటే ఎక్కువ.",
  "Andhulo okko main paarachoot vedalpu iravai aidhu meetarlu. Ante oka cricket pitch kante ekkuva.", 5, [
    S("one huge orange-and-white parachute canopy fully open seen from right below", "how big one parachute is",
      "the canopy panels, the lines meeting at the centre", "low angle, 24 mm lens", label="25 METRES", te="ఇరవై ఐదు మీటర్లు")])
B("open", "పారాచూట్లు వరుసగా తెరుచుకున్నాయి. క్యాప్సూల్ సముద్రంలో క్షేమంగా దిగింది.",
  "Paarachootlu varusagaa therachukunnaayi. Capsule samudhramlo kshemangaa dhigindhi.", 5, [P(CHUTE + "#10")])
B("anvesha", "తర్వాత దాన్ని ఒక నేవీ షిప్‌లో చెన్నై పోర్ట్‌కి తీసుకెళ్ళారు.",
  "Tharvaatha dhaanni oka Navy ship lo Chennai port ki theesukellaaru.", 5, [F("ship sea", SHIP)])
B("two", "ఇలాంటి ఎయిర్ డ్రాప్ టెస్టులు రెండు అయిపోయాయని మంత్రి చెప్పారు. ఇదంతా ఎవరి కోసం?",
  "Ilaanti air drop testulu rendu ayipoyaayani manthri cheppaaru. Idhantha evari kosam?", 5,
  scene=doc("Development activities for Gaganyaan mission", PIBJ, "TWO AIR DROPS DONE",
            ["Integrated Air Drop Test- 01 (IADT-01) and Integrated Air Drop Test- 02 (IADT-02) with simulated Crew Module for validation of "
             "deceleration system have been completed successfully."],
            "have been completed successfully.", outlet="PIB", date="29 Jul 2026"), search="File:" + CHUTE)
B("whom", "జవాబు, నలుగురు ఎయిర్ ఫోర్స్ పైలట్లు. వాళ్ళే మన మొదటి ఆస్ట్రోనాట్స్ అవ్వబోతున్నారు.",
  "Javaabu, naluguru Air Force pilotlu. Vaalle mana modhati astronauts avvabothunnaaru.", 5, [
    S("four Indian Air Force pilots in blue flight suits walking away down a long corridor, seen only from behind", "four pilots who wait",
      "four shadows on the floor, helmets in their hands", "wide shot from behind, 28 mm lens", label="FOUR PILOTS", te="నలుగురు పైలట్లు", **TRAIN)])
B("feb24", "ట్వంటీ ట్వంటీ ఫోర్ ఫిబ్రవరిలో, తిరువనంతపురంలో వాళ్ళ పేర్లని దేశానికి చెప్పారు.",
  "Twenty twenty four February lo, Thiruvananthapuram lo vaalla perlani dheshaaniki cheppaaru.", 5, [
    S("a large auditorium stage with a blue backdrop and an empty row of four chairs under spotlights", "the names are told to the country",
      "four empty chairs, spotlights, audience heads in darkness", "wide shot, 24 mm lens", **HALL)])
B("names", "ప్రశాంత్ బాలకృష్ణన్ నాయర్, అజిత్ కృష్ణన్, అంగద్ ప్రతాప్, శుభాంశు శుక్లా.",
  "Prasanth Balakrishnan Nair, Ajit Krishnan, Angad Prathap, Shubhanshu Shukla.", 5,
  scene=check("GAGANYAAN ASTRONAUT-DESIGNATES", ("ప్రశాంత్ బాలకృష్ణన్ నాయర్", True, 0.5), ("అజిత్ కృష్ణన్", True, 1.3), ("అంగద్ ప్రతాప్", True, 2.1),
              ("శుభాంశు శుక్లా", True, 2.9)), search="File:" + TRUCK)
B("wings", "ప్రధాని వాళ్ళ యూనిఫామ్ మీద, ఆస్ట్రోనాట్ వింగ్స్ బ్యాడ్జ్‌లు పెట్టారు.",
  "Pradhaani vaalla uniform meedha, astronaut wings badgelu pettaaru.", 5, [
    S("a golden wings badge pinned on a blue flight suit chest, close up", "the wings on the uniform", "fabric weave, the shiny pin",
      "macro close-up, 100 mm lens", **TRAIN)])
B("blr", "బెంగళూరులో వాళ్ళ కోసం ఒక ఆస్ట్రోనాట్ ట్రైనింగ్ సెంటర్ ఉంది. అక్కడ యోగా కూడా ట్రైనింగ్‌లో భాగమే.",
  "Bengaluru lo vaalla kosam oka astronaut training center undhi. Akkada yoga kuudaa training lo bhaagame.", 5, [
    S("a quiet training hall with blue yoga mats laid in a row beside a capsule simulator", "even yoga is training",
      "four rolled mats, the simulator hatch", "wide shot, 24 mm lens", **TRAIN)])
B("russia", "రష్యాలో కూడా వాళ్ళు స్పేస్ ఫ్లైట్ ట్రైనింగ్ పూర్తి చేశారు.",
  "Russia lo kuudaa vaallu space flight training poorthi chesaaru.", 5, [
    S("a snowy training ground outside a large grey building, footprints in fresh snow", "training in the Russian winter",
      "fresh snow, bare birch trees", "wide shot, 28 mm lens", setting="a cosmonaut training centre near Moscow in winter",
      weather="cold winter morning, light snow", light="flat grey winter light", grade="cold natural colours", people="no people visible")])
B("iss", "వాళ్ళలో శుభాంశు శుక్లా, ట్వంటీ ట్వంటీ ఫైవ్‌లో ఇంటర్నేషనల్ స్పేస్ స్టేషన్‌కి వెళ్ళి వచ్చారు.",
  "Vaallalo Shubhanshu Shukla, twenty twenty five lo International Space Station ki velli vachchaaru.", 5, [
    S("the International Space Station seen against the curved Earth, solar panels shining", "the station he reached",
      "the long solar wings, thin blue air line", "wide shot, 35 mm lens", label="18 DAYS", te="పద్దెనిమిది రోజులు", **ORBIT)])
B("firstiss", "అక్కడికి వెళ్ళిన మొదటి ఇండియన్ ఆయనే.", "Akkadiki vellina modhati Indian aayane.", 5, [
    S("the station's long solar panels catching the sun above a dark Earth", "the first Indian there", "solar panels gleaming, city lights below",
      "telephoto shot, 135 mm lens", **ORBIT)])
B("18", "పద్దెనిమిది రోజులు అక్కడే ఉండి, మన సైంటిస్ట్స్ పంపిన ఏడు ఎక్స్‌పెరిమెంట్స్ చేశారు.",
  "Padhdhenimidhi rojulu akkade undi, mana scientists pampina edu experiments chesaaru.", 5, [
    S("small clear experiment boxes with green algae and seed trays strapped to a white station wall", "seven Indian experiments",
      "green algae in a small bag, tiny sprouts", "tight close-up, 85 mm lens", setting="inside a space station lab module, white padded walls",
      light="soft white panel light", grade="clean natural colours, realistic photograph", people="no people visible", weather="no air movement")])
B("dragon", "కానీ అది అమెరికా కంపెనీ క్యాప్సూల్‌లో. మన సొంత క్యాప్సూల్‌లో కాదు.",
  "Kaani adhi America company capsule lo. Mana sontha capsule lo kaadhu.", 5, [P(STACK + "#60")])
B("dream", "మన గడ్డ మీద నుంచి, మన రాకెట్‌లో, మన వాళ్ళు... అదే గగన్‌యాన్ కల.",
  "Mana gadda meedha nunchi, mana rocket lo, mana vaallu... adhe Gaganyaan kala.", 5, [P(PADN)])
B("plan", "ప్లాన్ ఇది. ముగ్గురు ఆస్ట్రోనాట్స్, నాలుగు వందల కిలోమీటర్ల ఎత్తు, మూడు రోజులు.",
  "Plan idhi. Mugguru astronauts, naalugu vandhala kilometarla etthu, moodu rojulu.", 5,
  scene=check("GAGANYAAN PLAN", ("ముగ్గురు ఆస్ట్రోనాట్స్", True, 0.5), ("నాలుగు వందల కిలోమీటర్లు", True, 1.4), ("మూడు రోజులు", True, 2.3),
              ("మన సముద్రంలో ల్యాండింగ్", True, 3.1)), search="File:" + PADN,
  callout="400 KM", callout_sub="ORBIT, 3 DAYS")
B("400", "నాలుగు వందల కిలోమీటర్లు అంటే, మన రోడ్ మీద దాదాపు ఆరు గంటల జర్నీ. కానీ ఇది నిలువుగా పైకి.",
  "Naalugu vandhala kilometarlu ante, mana road meedha dhaadhaapu aaru gantala journey. Kaani idhi niluvugaa paiki.", 5, [
    S("an APSRTC-style bus on a long empty highway at dawn, the road running straight to the horizon", "six hours of road",
      "the long straight road, paddy fields on both sides", "wide shot, 24 mm lens", setting="a highway through Andhra Pradesh farmland",
      weather="clear dawn", light="soft dawn light", grade="warm natural colours, realistic photograph", people="no people visible"),
    S("the curved Earth from 400 km up, a thin blue line of air on the edge", "the same distance, straight up", "clouds over India below",
      "wide shot, 24 mm lens", cue="నిలువుగా", **ORBIT)])
B("money", "దీని కోసం ప్రభుత్వం, ఇరవై వేల నూట తొంభై మూడు కోట్ల రూపాయలు ఆమోదించింది.",
  "Dheeni kosam prabhuthvam, iravai vela noota thombhai moodu kotla roopaayalu aamodhinchindhi.", 5, [
    S("a neat stack of closed government files tied with red ribbon on a wooden desk", "a big budget", "red cloth ribbon, a brass paperweight",
      "tight close-up, 85 mm lens", setting="a Delhi government office", light="soft window light", grade="natural colours",
      people="no people visible", weather="still air indoors", label="₹20,193 CRORE", te="ఇరవై వేల కోట్లు")])
B("eightm", "అంటే ఎనిమిది మిషన్లకి కలిపి. ఒక్కో మిషన్‌కి సగటున దాదాపు రెండు వేల ఐదు వందల కోట్లు.",
  "Ante enimidhi missions ki kalipi. Okko mission ki sagatuna dhaadhaapu rendu vela aidhu vandhala kotlu.", 5, [P(LIFT)])

# ================================================================ 6 G1: THE ROBOT'S TURN
b.look(search="File:" + STACK, **CAB)
B("back", "ఇప్పుడు మళ్ళీ మన రోబో దగ్గరికి వద్దాం. ఆ నలుగురి కంటే ముందు, వ్యోమమిత్ర వెళ్ళాలి.",
  "Ippudu malli mana robot dhaggariki vaddhaam. Aa naluguri kante mundhu, Vyommitra vellaali.", 6, [
    S(ROBOT + ", sitting in the capsule seat, its face turned up toward the hatch", "the robot's turn comes first",
      "the closed hatch above, soft lamps", "low angle, 28 mm lens")])
B("g1", "ఆ ఫ్లైట్ పేరు జీ వన్. మనిషి లేకుండా గగన్‌యాన్ చేసే మొదటి ఫ్లైట్.",
  "Aa flight peru G one. Manishi lekundaa Gaganyaan chese modhati flight.", 6, [P(STACK + "#30"), P(TRUCK + "#40", cue="మొదటి")])
B("hlvm", "దాని కోసం ఇస్రో పెద్ద రాకెట్ ఎల్ వీ ఎం త్రీని, మనుషుల్ని మోసేలా మళ్ళీ తీర్చిదిద్దింది.",
  "Dhaani kosam ISRO peddha rocket LVM three ni, manushulni mosela malli theerchidhiddhindhi.", 6, [
    P(PADN + "#30"), F("night clouds", PADN, cue="మనుషుల్ని")])
B("ready", "రాకెట్ అన్ని స్టేజెస్, ఎస్కేప్ మోటార్లు రెడీ అని ప్రభుత్వం పార్లమెంట్‌లో చెప్పింది.",
  "Rocket anni stages, escape motors ready ani prabhuthvam Parliament lo cheppindhi.", 6, [
    S("rocket stage segments lying on transport cradles in a huge assembly building", "the stages are ready", "steel cradles, white segments",
      "wide shot, 24 mm lens", setting="a tall rocket assembly building at Sriharikota", light="even white hangar light",
      grade="natural colours, realistic photograph", people="no people visible", weather="still air indoors")])
B("when", "మరి ఎప్పుడు? ట్వంటీ ట్వంటీ సిక్స్ డిసెంబర్ ట్వంటీ థర్డ్‌న, మంత్రి లోక్‌సభలో రాసిన జవాబులో చెప్పారు.",
  "Mari eppudu? Twenty twenty six December twenty third na, manthri Lok Sabha lo raasina javaabulo cheppaaru.", 6, [
    S("a written reply sheet on a desk in a parliament office, text blurred, a pen beside it", "the written answer", "blurred lines, a fountain pen",
      "tight close-up, 85 mm lens", setting="a parliament office", light="soft desk lamp", grade="natural colours", people="no people visible",
      weather="still air indoors")])
B("q1", "జీ వన్ టార్గెట్, ట్వంటీ ట్వంటీ సెవెన్ మొదటి మూడు నెలలు. కచ్చితమైన రోజు అప్పటికి చెప్పలేదు.",
  "G one target, twenty twenty seven modhati moodu nelalu. Kachchithamaina roju appatiki cheppaledhu.", 6,
  scene=doc("India’s First Human Space Mission Gaganyaan Scheduled for 2028: Jitendra Singh", DDI, "TARGET: FIRST QUARTER OF 2027",
            ["India’s first human spaceflight mission, Gaganyaan, is scheduled for 2028, with the first uncrewed experimental mission targeted "
             "for the first quarter of 2027, Union Minister of State for the Prime Minister’s Office Jitendra Singh informed the Lok Sabha on Wednesday."],
            "with the first uncrewed experimental mission targeted for the first quarter of 2027", style="news", outlet="DD India",
            date="23 Dec 2026"), search="File:" + STACK, reveal=True)
B("g2g3", "దాని తర్వాత ఇంకో రెండు, మనిషి లేని ఫ్లైట్లు. జీ టూ, జీ త్రీ.",
  "Dhaani tharvaatha inko rendu, manishi leni flightlu. G two, G three.", 6, [P(LIFT + "#20")])
B("h1", "అవి కూడా బాగా జరిగితేనే, మనుషులతో మొదటి ఫ్లైట్ హెచ్ వన్. టార్గెట్, ట్వంటీ ట్వంటీ ఎయిట్.",
  "Avi kuudaa baagaa jarigithene, manushulatho modhati flight H one. Target, twenty twenty eight.", 6, [
    S("four empty padded seats in a capsule with helmets resting on them", "the seats for the crew", "four helmets, straps ready",
      "medium wide shot, 35 mm lens", label="H1: 2028")])
B("slow", "ఇంత నెమ్మదిగా ఎందుకు? ఎందుకంటే ఇక్కడ ఒక్క చిన్న తప్పుకి, మనిషి ప్రాణమే ధర.",
  "Intha nemmadhigaa endhuku? Endhukante ikkada okka chinna thappuki, manishi praaname dhara.", 6, [F("sea waves", SHIP)])
B("imagine", "ఇప్పుడు ఆ రోజుని ఒక్కసారి ఊహించండి. క్యాప్సూల్ లోపల, వ్యోమమిత్ర ఒంటరిగా కూర్చుని ఉంది.",
  "Ippudu aa rojuni okkasaari oohinchandi. Capsule lopala, Vyommitra ontarigaa koorchuni undhi.", 6, [
    S(ROBOT + ", alone in a dim capsule, strapped into the seat, panel lamps around it", "alone in the capsule before launch",
      "straps, lamps, the closed hatch", "medium shot, 35 mm lens", label="ALONE", te="ఒంటరిగా")])
B("shake", "రాకెట్ మండుతుంది. క్యాప్సూల్ మొత్తం వణుకుతుంది. ప్యానెల్ మీద లైట్లు వెలుగుతాయి.",
  "Rocket manduthundhi. Capsule motham vanukuthundhi. Panel meedha lightlu veluguthaayi.", 6, [
    S("a capsule control panel with many small lamps lit green and amber, a loose strap blurred by shaking", "the cabin shakes",
      "motion blur on the strap, steady lamps", "tight close-up, 85 mm lens")])
B("report", "లోపల వేడి ఎంత, గాలి ఒత్తిడి ఎంత, ఏ సిస్టమ్ ఎలా పని చేస్తోంది... అది కిందకి చెప్తూనే ఉంటుంది.",
  "Lopala vedi entha, gaali otthidi entha, e system elaa pani chesthondhi... adhi kindhaki chepthoone untundhi.", 6,
  scene=check("WHAT VYOMMITRA REPORTS", ("లోపల వేడి", True, 0.6), ("గాలి ఒత్తిడి", True, 1.6), ("సిస్టమ్స్ పని తీరు", True, 2.8)),
  search="File:" + STACK)
B("touch", "ఇస్రో సైంటిస్ట్ చెప్పినట్టే, అది ఎప్పుడూ కమాండ్ సెంటర్‌తో టచ్‌లోనే ఉంటుంది.",
  "ISRO scientist cheppinatte, adhi eppuduu command center tho touch lone untundhi.", 6, [
    S("a large ground station dish antenna pointing up at a clear evening sky", "always in touch", "the big dish, a thin crescent moon",
      "low angle, 24 mm lens", setting="a ground station on the edge of an Indian city", weather="clear evening", light="soft dusk light",
      grade="natural colours, realistic photograph", people="no people visible")])
B("gcc", "ఆ కమాండ్ సెంటర్‌కి కూడా ఒక పేరు ఉంది. గగన్‌యాన్ కంట్రోల్ సెంటర్.",
  "Aa command center ki kuudaa oka peru undhi. Gaganyaan control center.", 6,
  scene=doc("Development activities for Gaganyaan mission", PIBJ, "CONTROL CENTRE READY",
            ["Infrastructure established: Orbital Module Preparation Facility, Gaganyaan Control Centre, Gaganyaan Control facility, Crew "
             "training facility, Second Launch pad modifications have been realised."],
            "Gaganyaan Control Centre", outlet="PIB", date="29 Jul 2026"), search="File:" + STACK)
B("orbit", "పైకి వెళ్ళాక, కిటికీ బయట మన భూమి తిరుగుతూ ఉంటుంది. బంగాళాఖాతం, మన తీరం.",
  "Paiki vellaaka, kitikee bayata mana bhoomi thiruguthuu untundhi. Bangaalaakhaatham, mana theeram.", 6, [
    S("the Indian east coast and the Bay of Bengal seen from orbit through a small round window", "home seen from above",
      "the window rim, white clouds over the coast", "wide shot through the window, 24 mm lens", frm="still", clip=(
          "the Earth turns slowly past the round window.",
          "white clouds drift over the Indian coastline below.",
          "the camera holds on the window, the sunlight stays steady to the end.",
          "locked-off camera", "slow steady drift of the Earth", "soft cabin hum"), **ORBIT)])
B("nofear", "కానీ ఒక్కటి మాత్రం అది చెప్పలేదు. భయం.", "Kaani okkati maathram adhi cheppaledhu. Bhayam.", 6, [
    S(ROBOT + ", its calm face lit by a blue window light, eyes still", "a machine feels no fear", "the calm face panel, a reflection of Earth",
      "tight close-up, 85 mm lens")], reveal=True)
B("ours", "ఆ భయం మనది. మన ఆస్ట్రోనాట్స్‌ది. ఆ భయాన్ని తగ్గించేది, అది పంపే లెక్కలే.",
  "Aa bhayam manadhi. Mana astronauts dhi. Aa bhayaanni thagginchedhi, adhi pampe lekkale.", 6, [P(DECK + "#40")])
B("wall", "తిరిగి వచ్చేటప్పుడు, క్యాప్సూల్‌కి రెండు గోడలు కాపాడుతాయి. బయటి గోడ వేడిని తట్టుకుంటుంది.",
  "Thirigi vachchetappudu, capsule ki rendu godalu kaapaaduthaayi. Bayati goda vedini thattukuntundhi.", 6, [
    S("the dark heat-shield side of a cone-shaped capsule, its thick outer skin close up", "the outer wall takes the heat",
      "thick protective tiles, scorch marks", "tight close-up, 85 mm lens", setting="a clean room at an ISRO centre", light="even white light",
      grade="natural colours, realistic photograph", people="no people visible", weather="still air indoors", label="TWO WALLS", te="రెండు గోడలు")])
B("same", "తర్వాత అవే పారాచూట్లు. అదే మన సముద్రం. అదే నేవీ.", "Tharvaatha ave paarachootlu. Adhe mana samudhram. Adhe Navy.", 6, [
    P(CHUTE + "#5"), P(SHIP + "#30", cue="నేవీ")])
B("wrong", "ఒకవేళ ఏదైనా తప్పు జరిగితే? అప్పుడు కూడా అది ఒక గెలుపే.",
  "Okavela edhainaa thappu jarigithe? Appudu kuudaa adhi oka gelupe.", 6, [P(STACK + "#35")])
B("found", "అసలు ట్విస్ట్ ఇక్కడే ఉంది. ఆ తప్పు... మనిషి కూర్చోక ముందే దొరికింది.", "Asalu twist ikkade undhi. Aa thappu... manishi koorchoka mundhe dhorikindhi.", 6, [
    S("an empty capsule seat with its straps neatly buckled, seen in soft light", "the seat is still empty, and safe",
      "buckled straps, a small checklist clipped beside it", "medium close-up, 50 mm lens")], reveal=True)
B("answer", "అదే మన ప్రశ్నకి జవాబు. రోబో ముందు వెళ్ళేది, మనిషి తర్వాత క్షేమంగా తిరిగి రావడానికే.",
  "Adhe mana prashnaki javaabu. Robot mundhu velledhi, manishi tharvaatha kshemangaa thirigi raavadaanike.", 6, [P(DECK + "#10")])
B("bas", "ఈ కల అక్కడితో ఆగదు. ట్వంటీ థర్టీ ఫైవ్ కల్లా, మన సొంత స్పేస్ స్టేషన్ ప్లాన్ కూడా ఉంది.",
  "Ee kala akkadithoo aagadhu. Twenty thirty five kallaa, mana sontha space station plan kuudaa undhi.", 6,
  scene=doc("Dr. Jitendra Singh Informs Rajya Sabha of Key Milestones in Gaganyaan and India's Human Space Exploration Roadmap", PIBA,
            "SPACE STATION BY 2035",
            ["Sharing the Government's long-term vision for human space exploration, Dr. Jitendra Singh said Bharatiya Antariksh Station (BAS) "
             "is planned to be operationalised by 2035."],
            "Bharatiya Antariksh Station (BAS) is planned to be operationalised by 2035.", outlet="PIB", date="6 Aug 2026"),
  search="File:" + STACK)
B("open2", "కానీ ఒక ప్రశ్న మిగిలే ఉంది. జీ వన్ రోజు, ఆ రోబో పంపే మొదటి మాట ఏంటి?",
  "Kaani oka prashna migile undhi. G one roju, aa robot pampe modhati maata enti?", 6, [
    S("a ground station dish at night under a sky full of stars", "waiting for the first word", "the dish, faint Milky Way",
      "low angle, 24 mm lens", setting="a ground station in south India", weather="clear night", light="starlight",
      grade="deep blue night, natural look", people="no people visible")])
B("last", "ఏదో ఒక రోజు, మన ఆస్ట్రోనాట్ ఆ సీట్‌లో కూర్చుంటారు. ఆ సీట్‌ని ముందుగా పరీక్షించింది, కాళ్ళు లేని ఒక మిత్ర.",
  "Edho oka roju, mana astronaut aa seat lo koorchuntaaru. Aa seat ni mundhugaa pareekshinchindhi, kaallu leni oka mithra.", 6, [
    S(ROBOT + ", sitting beside an empty seat in the capsule, one hand resting on the empty seat's armrest", "the friend who went first",
      "the empty seat, soft warm light", "medium wide shot, 35 mm lens", hero=True, frm="still", label="SPACE FRIEND", te="అంతరిక్ష మిత్ర",
      clip=("the robot sits still beside the empty seat in soft light.",
            "a small panel lamp glows a little brighter.",
            "the camera pulls back slowly, the light stays steady to the end.",
            "slow pull back", "no movement of the robot, only the lamp glows", "a low warm hum"))])
B("sub", "మన ఇస్రో కథల్ని మనమే తెలుసుకోవాలి అనుకుంటే, ఈ ఛానెల్‌ని సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana ISRO kathalni maname thelusukovaali anukunte, ee channel ni subscribe chesukondi.", 6, [P(LIFT + "#10")])

# ================================================================ CLAIMS
claims = [
    C("ISRO plans the Bharatiya Antariksh Station by 2035, ", "bas", "fact", [PIBA, SPO],
      "Bharatiya Antariksh Station (BAS) is planned to be operationalised by 2035"),
    C("A Gaganyaan Control Centre has been set up.", "gcc", "fact", [PIBJ, TRIBG1, PIBA], "Gaganyaan Control Centre"),
    C("The IADT main parachutes are 25 m across (three of them).", "25m", "fact", [IADT, SPIADT], "Main parachutes (Ø 25 m - 3nos.)"),
    C("TV-D1 weighed 44 t at liftoff; its crew module 4,520 kg, with flotation blocks, sea markers and a location transmitter; the launch had been set for 08:00.",
      "44t cm45 float eight", "fact", [TVD1, SPO], "Liftoff mass: 44 T"),
    C("On 22 January 2020 Vyommitra introduced herself to ISRO's chairman at the symposium.", "sivan", "fact", [HINDU, IT20, PIBA],
      "Vyommitra created a sensation as she introduced herself to ISRO Chairman K. Sivan"),
    C("Vyommitra is ISRO's half-humanoid robot: its body stops at the torso and it has no legs; it was shown in Bengaluru in January 2020 and said 'I am Vyommitra'.",
      "seat nolegs proof why half legsdoc job", "fact", [PIBA, HINDU, IT20], "“I am Vyommitra,” the half-humanoid tells her visitors."),
    C("An ISRO scientist said it is called a half humanoid because it has no legs and can only bend sideways and forward.", "legsdoc job", "fact",
      [IT20, HINDU, PIBA], "It's called a half humanoid because it doesn't have legs."),
    C("At the 2020 symposium Vyommitra sat at a desk in a uniform with an ISRO identity badge and said it can do switch panel operations and "
      "ECLSS functions, converse with astronauts, recognise them and respond to their queries.", "hall desk tells talk jobs", "fact",
      [HINDU, IT20, PIBA], "I can do switch panel operations, ECLSS [environment control and life support systems] functions"),
    C("It can warn when the cabin environment gets uncomfortable and change the air condition; it was built in about a year by the ISRO Inertial "
      "Systems Unit, Thiruvananthapuram.", "warn iisu", "fact", [HINDU, IEX, PIBA],
      "She can detect and give out warnings if environmental changes within the cabin get uncomfortable to astronauts and change the air condition"),
    C("In January 2020 the first uncrewed flight with the humanoid was planned for around December 2020; it had not flown by the end of 2026.",
      "dec20 twist years whywait", "fact", [HINDU, IT20, DH, PIBA],
      "Two trial flights without crew will take place with a humanoid — the first around December 2020 and the second around July 2021."),
    C("The first uncrewed Gaganyaan mission carries the Vyommitra half-humanoid to validate technologies developed for the first time under the programme.",
      "why q g1 back", "fact", [PIBA, DDN, IT26],
      "the first uncrewed experimental Gaganyaan mission carrying the Vyommitra half-humanoid is targeted during the fourth quarter of 2026"),
    C("ECLSS keeps temperature, humidity, pressure and carbon dioxide levels in the crew module; a reduced version is to be flight-demonstrated on uncrewed missions.",
      "ecl small", "fact", [PIBJ, ISROG, IT26],
      "Flight demonstration of reduced version of ECLSS is planned in uncrewed Gaganyaan missions."),
    C("Animals were the first living creatures sent into space; on 31 January 1961 the US flew a three-year-old chimpanzee, Ham, on Mercury-Redstone 2, "
      "before the first American astronaut.", "before animals ham couch three shep", "fact", [HAMN, HAMS, BBC],
      "A three-year-old chimpanzee, named Ham, in the biopack couch for the MR-2 suborbital test flight."),
    C("India will not fly animals; it flies humanoid robots to understand what weightlessness and radiation do to the human body.",
      "india bbc radi norisk", "fact", [BBC, PIBA, IEX],
      "India will not fly animals into space. Instead, it will fly humanoid robots for a better understanding of what weightlessness and radiation do to the human body"),
    C("In 1983 a Soyuz rocket caught fire just before launch; the tower escape system pulled the capsule away and the cosmonauts were unharmed.",
      "1983 fire tower lived", "fact", [NGEO, PLAN10],
      "it hasn't seen a crewed launch failure since 1983, when a Soyuz rocket caught fire just before launch. Those cosmonauts safely aborted and were unharmed"),
    C("On 11 October 2018 (Soyuz MS-10), almost two minutes after liftoff the crew felt weightless as the rocket began to fall; the abort system "
      "jettisoned the capsule and the crew endured nearly seven times the force of gravity.", "2018 weight fall abort 7g 70kg", "fact",
      [NGEO, NASA10, PLAN10], "almost two minutes after liftoff, Hague and Ovchinin reported feeling weightless"),
    C("NASA said Nick Hague and Alexey Ovchinin were in good condition after the aborted launch.", "nasa", "fact", [NASA10, NGEO, PLAN10],
      "NASA astronaut Nick Hague and Russian cosmonaut Alexey Ovchinin are in good condition following today’s aborted launch."),
    C("Gaganyaan's rocket has a Crew Escape System powered by quick-acting, high-burn-rate solid motors that take the crew module to a safe distance "
      "on the pad or during ascent.", "lesson ces motors where", "fact", [ISROG, PIBJ, SCROLL],
      "Crew Escape System (CES) powered by a set of quick acting, high burn rate solid motors"),
    C("Sriharikota (SDSC SHAR) in Andhra Pradesh is India's spaceport; Gaganyaan missions launch from its Second Launch Pad.", "ap map", "fact",
      [SDSC, PIBJ, SCROLL], "Satish Dhawan Space Centre (SDSC) SHAR, Sriharikota, the Spaceport of India"),
    C("TV-D1 flew on 21 October 2023 from Sriharikota: a single-stage test vehicle (about 35 m long) with the crew module and escape system on top.",
      "date tvd1 tall", "fact", [TVD1, SCROLL, SPO], "Length: 34.954 m"),
    C("The launch was delayed by weather; the countdown stopped automatically at 5 seconds; ISRO's chairman called it a monitoring anomaly; it lifted off at 10:00.",
      "late 5s still anom fix lift", "fact", [SPO, SCROLL, TVD1],
      "The countdown resumed and got as far as 5 seconds before liftoff when the automated launch sequence stopped the launch."),
    C("The abort was made at Mach 1.2 at 11.7 km; the crew module separated from the escape system at about 17 km and used 10 parachutes; touchdown speed 8.5 m/s.",
      "mach plane pull 17km 10chute steps splash", "fact", [TVD1, SPO, SCROLL], "Total of 10 parachutes with pyro systems"),
    C("The crew module splashed into the Bay of Bengal and was recovered by the Indian Navy; ISRO wrote that the Crew Escape System performed as intended.",
      "navy isrodoc empty", "fact", [TVD1, TRIB, SPO], "TV D1 Test Flight is accomplished. Crew Escape System performed as intended."),
    C("On 24 August 2025 (IADT-01) an IAF Chinook released a ~4.8 t simulated crew module from about 3 km; its parachutes worked and it was taken to Chennai port on INS Anvesha.",
      "drop chinook 3km open anvesha", "fact", [IADT, SPIADT, PIBJ],
      "the simulated Crew module (~4.8 t) with Parachute system was released from an altitude of about 3 km using Indian Air Force's Chinook Heavy lift helicopter"),
    C("Two integrated air drop tests (IADT-01 and IADT-02) have been completed.", "two", "fact", [PIBJ, PIBA, DH],
      "have been completed successfully"),
    C("On 27 February 2024 at VSSC, Thiruvananthapuram, the four astronaut-designates were named and the Prime Minister gave them astronaut wings: "
      "Prasanth Balakrishnan Nair, Ajit Krishnan, Angad Prathap and Shubhanshu Shukla.", "whom feb24 names wings", "fact", [PMV, PMI, TRIB24],
      "Group Captains from Airforce Prasanth Balakrishnan Nair, Ajith Krishnan, Angad Prathap, and Wing commander Shubhanshu Shukla received the patches."),
    C("The Astronaut Training Facility in Bengaluru includes yoga in its training; the Gaganyatris completed generic training at Glavkosmos, Russia.",
      "blr russia", "fact", [ISROG, PIBJ, DH], "Aero medical training, Periodical flying practice and Yoga are also included as part of the training."),
    C("Shubhanshu Shukla flew to the ISS on Axiom-4 (launched 25 June 2025 on SpaceX Dragon), stayed 18 days and did seven Indian experiments.",
      "iss firstiss 18 dragon", "fact", [AX4, DTE], "he returned after a historic 18-day scientific mission aboard the International Space Station (ISS)"),
    C("Gaganyaan plans a crew of 3 to a 400 km orbit for 3 days, landing in Indian sea waters.", "dream plan 400", "fact", [ISROG, SCROLL, PIBA],
      "launching crew of 3 members to an orbit of 400 km for a 3 days mission"),
    C("In September 2024 the Union Cabinet approved ₹20,193 crore for eight missions of the Human Spaceflight Programme.", "money eightm", "fact",
      [PIBA, DH], "the Union Cabinet approved a budgetary allocation of ₹20,193 crore in September 2024 for the execution of eight missions"),
    C("LVM3 was reconfigured for human rating (HLVM3); all its stages and the Crew Escape System motors are ready for G1.", "hlvm ready", "fact",
      [ISROG, PIBJ, HANS], "All stages of HLVM3 viz. HS200, L110 and C32 and CES motors ready."),
    C("On 23 December 2026 the minister's written Lok Sabha reply targeted G1 in Q1 2027, then two uncrewed missions G2 and G3, and the first crewed "
      "mission H1 by 2028; in August 2026 the target had been Q4 2026.", "when q1 g2g3 h1", "fact", [DH, DDI, HANS, PIBA],
      "with the first uncrewed experimental mission targeted for the first quarter of 2027"),
    C("Vyommitra simulates astronaut functions and monitors the environment, staying in touch with the ISRO command centre.", "report touch shake",
      "fact", [IT26, IT20, HINDU, PIBA], "It will carry out certain experiments and will always remain in touch with the Isro command centre"),
    C("The crew module is double-walled with a thermal protection system and is designed for re-entry.", "wall same", "fact", [ISROG, PIBJ, SCROLL],
      "It is of double walled construction consisting of pressurized metallic Inner Structure and unpressurised External Structure with Thermal Protection System"),
]

K = b.keys
b.write("vyommitra-first-gaganyaan", {
    "topic": "Vyommitra: why ISRO sends a robot before the first Gaganyaan astronauts (G1, crew escape)",
    "category": "space", "focus": "hit",
    "angle": "A legless half-humanoid robot goes to space before any Indian astronaut: what must not go wrong (1983 and 2018 Soyuz aborts), how ISRO "
             "tested the escape (TV-D1, its five-second hold, ten parachutes, the Chinook drop), who waits, and what the robot reports on G1",
    "title": "మనిషి కంటే ముందు రోబో ఎందుకు?! | Vyommitra Gaganyaan Robot Telugu",
    "title_b": "కాళ్ళు లేని ఈ రోబోనే ముందు అంతరిక్షంలోకి! | Gaganyaan G1 Vyommitra Story in Telugu",
    "search_te": "వ్యోమమిత్ర రోబో, గగన్‌యాన్ జీ వన్ తెలుగు",
    "thumbnail_text": "మనిషి కంటే|ముందు రోబో?!",
    "thumbnail_visual": "a calm half-humanoid robot with no legs strapped into a padded seat inside a small Indian space capsule, the blue Earth in a round window "
                        "behind it; one clear detail: the empty space where its legs should be",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "ఐదు సెకన్లు|మిగిలుండగా ఆగింది!", "visual": "a slim white test rocket standing silent on a coastal launch pad, no smoke"},
        {"text": "పది పారాచూట్లు|ఎందుకు?", "visual": "a white capsule under three big parachutes over the sea"}],
    "thumbnail_design": {
        "subject": "close-up photograph of a half-humanoid space robot: a smooth pale grey face panel with calm simple features, short dark synthetic "
                   "hair, a plain light-blue uniform top, the body ending at the waist on a flat metal base, no legs, facing the camera, head and "
                   "chest whole inside the frame with space above, ordinary soft white light from one side, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of a white rocket on a coastal launch pad at Sriharikota in daylight: tall steel umbilical tower, flat sandy scrub "
                 "and casuarina trees, wide angle, a calm open sky on the right",
        "big": [["VYOM", "white"], ["MITRA", "yellow"]], "label": "మనిషి కంటే ముందు ROBOT?", "tag": "ISRO  |  GAGANYAAN G1",
        "chips": [["10", "PARACHUTES"], ["400 KM", "ORBIT"]],
        "photos": [{"search": "File:" + TRUCK, "title_has": "TV-D1 mission stacking operations 01", "caption": "REAL: TV-D1 CREW MODULE"},
                   {"search": "File:" + DECK, "title_has": "Gaganyaan TV-D1 successfully secured on deck 01", "caption": "REAL: 2023 RECOVERY"}]},
    "description": [
        "మన గగన్‌యాన్‌లో మొదట అంతరిక్షంలోకి వెళ్ళేది మనిషి కాదు, కాళ్ళు లేని ఒక హాఫ్ హ్యూమనాయిడ్ రోబో... వ్యోమమిత్ర. ఇస్రో ఎందుకు రోబోని ముందు పంపుతోంది, "
        "నైంటీన్ ఎయిటీ త్రీ, ట్వంటీ ఎయిటీన్ సోయుజ్ ఎమర్జెన్సీల్లో ఆస్ట్రోనాట్స్ ఎలా బతికారు, మన క్రూ ఎస్కేప్ సిస్టమ్ ఎలా పని చేస్తుందో ఈ వీడియోలో చూడండి.",
        "శ్రీహరికోటలో టీవీ డీ వన్ టెస్ట్, ఐదు సెకన్ల ముందు ఆగిన కౌంట్‌డౌన్, పది పారాచూట్లు, చినూక్ హెలికాప్టర్ డ్రాప్ టెస్ట్, ఎదురుచూస్తున్న నలుగురు పైలట్లు, "
        "జీ వన్ ఫ్లైట్‌లో రోబో ఏం చెప్తుంది: అన్నీ ఇస్రో, పీఐబీ ఆధారాలతో.",
        "Why ISRO sends the half-humanoid robot Vyommitra before any Indian astronaut, told in Telugu: the robot without legs shown in 2020, why India "
        "flies robots instead of animals, the 1983 and 2018 Soyuz aborts, Gaganyaan's Crew Escape System, the TV-D1 test from Sriharikota on 21 "
        "October 2023 with its five-second hold and ten parachutes, the 2025 Chinook air-drop test, the four astronaut-designates and the G1 "
        "mission (targeted for Q1 2027 as of 23 December 2026). Main sources: ISRO (Gaganyaan, TV-D1, IADT-01 pages), PIB (July and August 2026 "
        "parliament replies), NASA, National Geographic, The Hindu."],
    "tags": ["Vyommitra", "Vyommitra Telugu", "Gaganyaan", "Gaganyaan Telugu", "Gaganyaan G1", "ISRO robot", "ISRO Telugu", "half humanoid robot",
             "Crew Escape System", "TV-D1 test", "Sriharikota", "Indian astronauts", "Space Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["కాళ్ళు లేని ఆస్ట్రోనాట్", "హాల్‌లో మాట్లాడిన రోబో", "ముందు జంతువులా?", "ఏది తప్పు జరగకూడదు?", "ఐదు సెకన్లు",
                 "నలుగురు పైలట్లు", "జీ వన్: రోబో వంతు"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Gaganyaan - ISRO", ISROG), ("Gaganyaan TV-D1 Mission - ISRO", TVD1), ("First Integrated Air Drop Test - ISRO", IADT),
        ("Gaganyaan milestones, Rajya Sabha (6 Aug 2026) - PIB", PIBA), ("Development activities for Gaganyaan (29 Jul 2026) - PIB", PIBJ),
        ("Meet Vyommitra (22 Jan 2020) - The Hindu", HINDU), ("Statement on Soyuz MS-10 launch abort - NASA", NASA10),
        ("Soyuz rocket accidents - National Geographic", NGEO), ("PM visits VSSC, astronaut-designates (27 Feb 2024) - ISRO", PMV),
        ("Axiom-4 mission concluded - ISRO", AX4), ("Gaganyaan targets, Lok Sabha reply (23 Dec 2026) - Deccan Herald", DH)]],
    "comment": "మన మొదటి ఆస్ట్రోనాట్ పక్కన కూర్చునే అవకాశం వస్తే, మీరు వెళ్తారా? కామెంట్‌లో చెప్పండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["5s"], "to": K["10chute"], "title": "ఐదు సెకన్ల ముందు ఆగిన రాకెట్! | Gaganyaan TV-D1 Telugu",
         "comment": "ఆ ఐదు సెకన్లలో మీరు అక్కడ ఉంటే ఏం అనిపించేది?"},
        {"from": K["weight"], "to": K["nasa"], "title": "రాకెట్ పడిపోతుంటే ఆస్ట్రోనాట్స్ ఎలా బతికారు? | Soyuz Abort Telugu",
         "comment": "ఏడు రెట్ల బరువు... మీరు తట్టుకోగలరా?"},
        {"from": K["half"], "to": K["twist"], "title": "కాళ్ళు లేని ఆస్ట్రోనాట్! | Vyommitra ISRO Robot Telugu",
         "comment": "రోబోకి కాళ్ళు ఎందుకు అవసరం లేదనుకుంటున్నారు?"},
        {"from": K["drop"], "to": K["two"], "title": "హెలికాప్టర్ నుంచి క్యాప్సూల్‌ని వదిలేశారు! | Gaganyaan Air Drop Test Telugu",
         "comment": "పది పారాచూట్లలో ఒకటి తెరుచుకోకపోతే ఏం జరుగుతుంది?"}],
})
