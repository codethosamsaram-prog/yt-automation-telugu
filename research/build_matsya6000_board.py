"""Builds boards/queue/matsya6000.json (owner 2026-12-22: add a NEWS script near the front of the queue).

    python research/build_matsya6000_board.py [queue_order]

NEWS PEG: 11 Dec 2026, Matsya 6000 reached 503 m without a crew in the Bay of Bengal. ANGLE: what has to hold for three Indians
to go twelve times deeper, why Titan broke, how ISRO welded the ball, the two Indians who already went to 5,002 m, and the metal
potatoes lying down there. Every source below was opened on 2026-12-22.
Left out: the Trieste cracked-window story, the harbour dive count (PIB's own numbers disagree), Titan's implosion depth.
Date every status line: the plan for December 2027 is what the ministry said in August 2025.
Real people are only named: no AI likeness (aquanauts are shown from behind, faces not visible).
"""
import sys

from board_dsl import Board, check, doc, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 4
b = Board(avoid="sunlight or blue surface water in the deep, coral reefs, tropical fish, scuba divers in the deep sea, military submarine, "
                "text, logos, cartoon look, famous faces, gore")
S, P, F, B = b.ai, b.photo, b.film, b.beat

SUB = ("the Matsya 6000 submersible: a small white and orange Indian deep-sea craft with a round crew sphere at the front, one thick round "
       "window, bright lamps, side thrusters and two robot arms")
BALL = "a grey titanium sphere just over two metres wide with one round thick window and a heavy round hatch"
NOBODY = "no people visible"
CREW = "three Indian aquanauts in dark blue overalls seen from behind, faces not visible"
ENG = "Indian engineers, men and women in their 30s-50s, helmets and blue coats, seen from behind, faces not visible"

DEEP = dict(setting="the deep Indian Ocean far below any sunlight, pale grey mud plain at the bottom", weather="still, freezing water with slow "
            "drifting white specks", light="only the craft's own white lamps, fading into total black", grade="black and deep teal with warm lamp "
            "highlights, realistic ocean documentary look", people=NOBODY)
SEA = dict(setting="the open Bay of Bengal off Chennai, a white and blue Indian research ship with a large stern crane", weather="light swell, sea "
           "breeze", light="soft morning sunlight on water", grade="natural blues with warm highlights", people=ENG)
SHOP = dict(setting="a large Indian heavy-engineering hall, steel frames, yellow cranes, thick cables", weather="still air indoors",
            light="hard white work lights and one bright bluish glow", grade="cool steel greys with orange accents", people=ENG)
IN = dict(setting="the cramped inside of a two-metre metal ball: panels, switches, small screens, one round window", weather="cool damp air",
          light="dim blue screen glow", grade="deep blue with small amber lights", people=CREW)

ETV = ("https://www.etvbharat.com/en/bharat/matsya-6000-reaches-503-metres-in-uncrewed-sea-trials-india-moves-closer-to-human-deep-sea-"
       "exploration-enn26121102707")
IDRW = "https://idrw.org/indias-matsya-6000-submersible-reaches-503-metres-in-bay-of-bengal-trials/"
PIB = "https://pib.gov.in/PressReleasePage.aspx?PRID=2112793"
SPEC = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2102743"
WET = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2104039"
ISRO = "https://www.isro.gov.in/ISRO_EN/Samudrayaan_Project.html"
NAUT = "https://pib.gov.in/PressReleasePage.aspx?PRID=2156508"
IITM = "https://shaastramag.iitm.ac.in/special-feature/all-set-ocean-6000"
DH = "https://www.deccanherald.com/india/indias-first-deep-sea-human-submersible-set-for-2026-as-aquanaut-hits-5000-metre-depth-3681248"
NTSB = "https://www.ntsb.gov/investigations/Pages/DCA23FM036.aspx"
NBC = "https://www.nbcnews.com/news/us-news/faulty-engineering-led-implosion-titan-submersible-headed-titanic-wrec-rcna237905"
PRESS = "https://oceanservice.noaa.gov/facts/pressure.html"
LIGHT = "https://oceanservice.noaa.gov/facts/light_travel.html"
DEPTH = "https://oceanservice.noaa.gov/facts/oceandepth.html"
SEEN = "https://oceanexplorer.noaa.gov/ocean-fact/explored/"
SCI = "https://doi.org/10.1126/sciadv.adp8602"
VENT = "https://oceanservice.noaa.gov/facts/vents.html"
NATGEO = "https://education.nationalgeographic.org/resource/deep-sea-hydrothermal-vents/"
TRIESTE = "https://www.history.navy.mil/research/histories/ship-histories/danfs/t/trieste.html"
NOD = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1500266"
ISA = "https://www.isa.org.jm/exploration-contracts/polymetallic-nodules/"
GEOMAR = "https://www.geomar.de/en/discover/marine-resources/manganese-nodules"
NODNOAA = "https://oceanexplorer.noaa.gov/?p=14785"
MONGA = "https://india.mongabay.com/2024/11/india-advances-with-deep-sea-mining-technology/"
ANDA = "https://pib.gov.in/PressReleasePage.aspx?PRID=2152988"
SWA = ("https://swarajyamag.com/amp/story/news-brief/matsya-6000-indias-first-titanium-alloy-human-submersible-gears-up-for-6000-meter-ocean-"
       "exploration-all-about-it")
IDN25 = "https://www.indiandefensenews.in/2025/07/big-step-for-samudrayaan-as-isro-niot.html"
NMFS = "https://www.nationalgeographic.com/animals/mammals/facts/sperm-whale"
TIME = "https://time.com/6094560/deep-sea-mining-environmental-costs-benefits/"
BIO = "https://oceanservice.noaa.gov/facts/biolum.html"
BIO2 = "https://education.nationalgeographic.org/resource/bioluminescence/"
PAUSE = "https://seabedminingsciencestatement.org/"
CLUB = "https://pib.gov.in/PressReleasePage.aspx?PRID=1767579"
DOM = "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/aug/doc2025817614501.pdf"

# ================================================================ 0 HOOK
b.look(search="submersible", **DEEP)
B("black", "కళ్ళు మూసుకోండి. ఆరు కిలోమీటర్ల నీళ్ళు... మీ తల మీద ఉన్నాయి.",
  "Kallu moosukondi. Aaru kilometerla neellu... mee thala meedha unnaayi.", 0, [
    S(SUB + ", tiny, sinking into endless black water", "a tiny craft falls into the dark", "two thin lamp beams, slow white specks, black all around",
      "very wide shot from above, 24 mm lens", label="6,000 M", te="ఆరు కిలోమీటర్ల లోతు", hero=True, clip=(
          "a small white and orange submersible hangs in black water, two lamp beams pointing down.",
          "it sinks steadily away from the camera, white specks drifting upward past it.",
          "its lights shrink to one small dot and are swallowed by the black.",
          "locked shot from above, slow drift down", "slow heavy sinking, specks drift gently upward, no splashes",
          "deep low drone, one creak of metal"))])
B("nail", "వేలి గోరంత చోటు మీద ఆరు వందల కిలోల బరువు. అంటే ఒక గేదె మీ గోరు మీద నిలబడినట్టు!",
  "Veli goranta chotu meedha aaru vandhala kilola baruvu. Ante oka gedhe mee goru meedha nilabadinattu!", 0, [
    S("a huge black Indian buffalo balancing on one small round steel button in a dark studio", "a whole buffalo on one fingernail of space",
      "wet nostrils, curved horns, the button bending", "low angle, 35 mm lens", setting="a black studio floor", weather="still air",
      light="one hard spotlight", label="600 KG / CM²", te="గోరంత చోటు మీద")])
B("news", "అక్కడికి మనుషుల్ని పంపడానికి, ఈ డిసెంబర్‌లోనే ఇండియా పెద్ద అడుగు వేసింది.",
  "Akkadiki manushulni pampadaaniki, ee December lone India peddha adugu vesindhi.", 0,
  scene=doc("Matsya 6000 Reaches 503 Metres In Uncrewed Sea Trials, India Moves Closer To Human Deep-Sea Exploration", ETV, "503 METRES",
            ["India's indigenous deep-sea submersible Matsya 6000 has successfully completed uncrewed open-ocean trials, reaching a depth of 503 "
             "metres in the Bay of Bengal"], "reaching a depth of 503 metres in the Bay of Bengal", style="news", outlet="ETV Bharat",
            date="11 Dec 2026"))
B("name", "దాని పేరు మత్స్య సిక్స్ థౌజండ్. బంగాళాఖాతంలో అయిదు వందల మూడు మీటర్లు దిగి, సేఫ్‌గా పైకి వచ్చింది.",
  "Dhaani peru Matsya six thousand. Bangaalaakhaathamlo ayidhu vandhala moodu meterlu dhigi, safe gaa paiki vachindhi.", 0, [
    S(SUB + " breaking the surface beside a ship, water streaming off it", "Matsya comes back up", "white foam, a steel cable, wet orange paint",
      **SEA), F("ocean waves", "Bay of Bengal sea")])
B("empty", "కానీ అందులో మనుషులు లేరు. ఎందుకు?", "Kaani andhulo manushulu leru. Endhuku?", 0, [
    S("three empty seats inside a cramped metal ball, one round window glowing dark blue", "nobody inside", "straps hanging loose, small screens lit",
      **{**IN, "people": NOBODY})])
B("fear", "మూడేళ్ల కిందట, ఇలాంటి ప్రయాణంలోనే అయిదుగురు ఒక్క దెబ్బతో చనిపోయారు. అక్కడ తప్పుకి రెండో ఛాన్స్ ఉండదు.",
  "Moodella kindhata, ilaanti prayaanamlone ayidhuguru okka dhebbatho chanipoyaaru. Akkada thappuki rendo chance undadhu.", 0, [P("Wreckage of Titan submersible aft section")],
  reveal=True)
B("prize", "మరి ఇంత రిస్క్ దేనికి? ఆ చీకట్లో మన పేరు మీద ఒక నిధి ఉంది. బంగారం కాదు, అంతకంటే పనికొచ్చేది.",
  "Mari intha risk dheniki? Aa cheekatlo mana peru meedha oka nidhi undhi. Bangaaram kaadhu, anthakante panikochedhi.", 0, [
    P("Manganese-nodule"), S("a lamp beam sweeping over thousands of black round metal lumps on a pale seabed", "treasure in the dark",
                            "black potato-sized lumps to the horizon, pale mud", cue="నిధి")])
B("path", "ఆ లోతు ఎలా ఉంటుంది, ఈ గోళం ఎందుకు పగలదు, కింద ఏం ఉంది... అన్నీ చూద్దాం.",
  "Aa lothu elaa untundhi, ee golam endhuku pagaladhu, kindha em undhi... anni choodhdhaam.", 0, [
    S(BALL + " under one lamp in a dark workshop", "the ball that must not break", "brushed grey metal, a thick round window", **SHOP)])

# ================================================================ 1 THE WAY DOWN
B("start", "సరే, విక్రమ్ చంద్రుడికి వెళ్ళినట్టు, ఇప్పుడు మనం కిందికి వెళ్దాం.".replace("సరే, విక్రమ్ చంద్రుడికి వెళ్ళినట్టు, ఇప్పుడు మనం కిందికి వెళ్దాం.",
  "ముందు మనమే ఒకసారి కిందికి దిగి చూద్దాం. సముద్రం పైన అంతా మామూలుగానే ఉంది."),
  "Mundhu maname okasaari kindhiki dhigi choodhdhaam. Samudhram paina anthaa maamoolugaane undhi.", 1, [F("ocean waves", "Bay of Bengal sea")])
B("ten", "ప్రతి పది మీటర్లకి, మీ మీద ఇంకో వాతావరణం అంత బరువు పడుతుంది.",
  "Prathi padhi meterlaki, mee meedha inko vaathaavaranam antha baruvu paduthundhi.", 1,
  scene=doc("How does pressure change with ocean depth?", "NOAA: " + PRESS, "+1 EVERY 10 METRES",
            ["For every 33 feet (10.06 meters) you go down, the pressure increases by one atmosphere ."],
            "the pressure increases by one atmosphere"))
B("200", "రెండు వందల మీటర్లు. సూర్యుడి వెలుగు దాదాపు ఆగిపోయింది.", "Rendu vandhala meterlu. Sooryudi velugu dhaadhaapu aagipoyindhi.", 1, [
    F("underwater ocean", "Sperm whale pod recolored")])
B("503", "అయిదు వందల మూడు మీటర్లు. మొన్న మత్స్య దిగింది ఇక్కడి దాకానే. బరువు యాభై రెట్లు!",
  "Ayidhu vandhala moodu meterlu. Monna Matsya dhigindhi ikkadi dhaakaane. Baruvu yaabhai retlu!", 1, [
    S(SUB + " hovering in dark blue-black water, its lamps on", "the depth reached in December", "last trace of blue far above", label="503 M")],
  callout="503 m")
B("1000", "వెయ్యి మీటర్లు. ఇక ఒక్క వెలుగు కిరణం కూడా ఉండదు. పగలు, రాత్రి అనేవి లేవు.",
  "Veyyi meterlu. Ika okka velugu kiranam kooda undadhu. Pagalu, raathri anevi levu.", 1, [
    S("total black water with one faint living glow far away", "the last light is gone", "a single pale blue living spark, endless black")])
B("alive", "ఇక్కడి జీవులు కూడా వింతే. కొన్ని తమ వెలుగు తామే తయారు చేసుకుంటాయి.",
  "Ikkadi jeevulu kooda vinthe. Konni thama velugu thaame thayaaru chesukuntaayi.", 1, [
    P("Humpback anglerfish"), F("jellyfish", "deep sea jellyfish", cue="జీవులు")])
B("avg", "మూడు వేల మీటర్లు. తల మీద బరువు మూడు వందల రెట్లు అయ్యింది. అయినా మనం ఇంకా సగం దారిలోనే ఉన్నాం.",
  "Moodu vela meterlu. Thala meedha baruvu moodu vandhala retlu ayyindhi. Ayinaa manam inkaa sagam dhaarilone unnaam.", 1,
  scene=check("THE WAY DOWN", ("200 m: sunlight fades", True, 0.5), ("503 m: Matsya, Dec 2026", True, 1.8), ("3,000 m: only halfway", True, 3.0),
              ("6,000 m: the target", False, 4.4)))
B("cold", "చలి గడ్డకట్టే దగ్గరికి వచ్చింది. మత్స్య గోళాన్ని మైనస్ మూడు డిగ్రీలు కూడా తట్టుకునేలా డిజైన్ చేశారు.",
  "Chali gaddakatte dhaggariki vachindhi. Matsya golaanni minus moodu degreelu kooda thattukunelaa design chesaaru.", 1, [
    S("drops of cold water running down the inside of a curved titanium wall beside a round window", "the cold creeps in",
      "tiny droplets, brushed metal, black window", "macro close-up, 100 mm lens", **{**IN, "people": NOBODY})])
B("6000", "ఆరు వేల మీటర్లు. చివరికి వచ్చేశాం. బరువు ఆరు వందల రెట్లు... చుట్టూ నిశ్శబ్దం.",
  "Aaru vela meterlu. Chivariki vachesaam. Baruvu aaru vandhala retlu... chuttoo nissabdham.", 1, [
    S(SUB + " settling on a pale mud plain, its lamps lighting a small circle", "touchdown at the bottom", "a soft cloud of mud, black beyond the light",
      label="600x PRESSURE", clip=(
          "a small white and orange submersible sinks the last metres towards a pale mud plain in black water.",
          "its skids touch the mud and a soft pale cloud rolls slowly outward.",
          "the cloud settles and the lamps light a small circle of empty seabed.",
          "low locked shot on the seabed, slow push in", "slow underwater motion, mud cloud rolls heavily", "deep drone, a soft thud"),
      frm="still")], reveal=True, callout="600x")
B("seen", "ఇక్కడ అసలు షాకింగ్ విషయం వినండి. లోతైన సముద్రం అడుగున మనిషి కళ్ళతో చూసింది... సున్నా పాయింట్ సున్నా సున్నా ఒక్క శాతం కూడా కాదు.",
  "Ikkada asalu shocking vishayam vinandi. Lothaina samudhram aduguna manishi kallatho choosindhi... sunnaa point sunnaa sunnaa okka saatham kooda kaadhu.", 1,
  scene=doc("How much of the ocean has been explored?", "NOAA Ocean Exploration: " + SEEN, "LESS THAN 0.001%",
            ["explorers have seen less than 0.001% of the deep ocean seafloor"], "less than 0.001% of the deep ocean seafloor"), reveal=True)
B("five", "పైగా ఇప్పటిదాకా లెక్కల్లో ఉన్న డైవ్స్‌లో, తొంభై ఏడు శాతం చేసింది అయిదు దేశాలే.",
  "Paigaa ippatidhaakaa lekkallo unna dives lo, thombhai edu saatham chesindhi ayidhu dhesaale.", 1, [
    P("Alvin submersible"), P("Embarquement du Nautile", cue="దేశాలే")], callout="97%", callout_sub="అయిదు దేశాలే")
B("fivew", "అమెరికా, జపాన్, న్యూజిలాండ్, ఫ్రాన్స్, జర్మనీ. ఆ లిస్ట్‌లో ఇండియా పేరు లేదు.",
  "America, Japan, New Zealand, France, Germany. Aa list lo India peru ledhu.", 1,
  scene=geomap([([-98.0, 39.0], "USA", 0.4), ([138.0, 36.0], "Japan", 1.1), ([172.0, -41.0], "New Zealand", 1.8), ([2.0, 47.0], "France", 2.6),
                ([10.0, 51.0], "Germany", 3.2), ([80.27, 13.08], "India", 4.4)]))
B("change", "దాన్ని మార్చడానికే మత్స్య. కానీ ముందు ఒక చేదు పాఠం వినాలి.", "Dhaanni maarchadaanike Matsya. Kaani mundhu oka chedhu paatam vinaali.", 1, [
    P("Titan submersible on the ocean floor")])

# ================================================================ 2 TITAN
b.look(search="Titan submersible", **DEEP)
B("tdate", "ట్వంటీ ట్వంటీ త్రీ, జూన్ పద్దెనిమిది. కెనడా దగ్గర అట్లాంటిక్ సముద్రం.",
  "Twenty twenty three, June padhdhenimidhi. Canada dhaggara Atlantic samudhram.", 2,
  scene=geomap([([-52.71, 47.56], "St. John's, Canada", 0.8), ([-49.95, 41.73], "Titanic wreck", 2.6)], [([-52.71, 47.56], [-49.95, 41.73], 1.6)]),
  search="Titan submersible search pattern")
B("tgo", "టైటాన్ అనే ప్రైవేట్ సబ్‌మెర్సిబుల్‌లో అయిదుగురు ఎక్కారు. చూడాల్సింది టైటానిక్ ఓడ ముక్కల్ని.",
  "Titan ane private submersible lo ayidhuguru ekkaaru. Choodaalsindhi Titanic oda mukkalni.", 2, [P("Titanic wreck bow")])
B("tgone", "గంటన్నర తర్వాత... మాట ఆగిపోయింది.".replace("గంటన్నర తర్వాత", "కిందికి దిగుతూ ఉండగానే"),
  "Kindhiki dhiguthoo undagaane... maata aagipoyindhi.", 2, [
    S("an empty dark ocean with a slow column of silver bubbles rising", "silence where a craft used to be", "bubbles, black water, drifting specks")])
B("tboom", "బయట బరువు ఒక్కసారిగా లోపలికి దూసుకొచ్చింది. రెప్పపాటులో అంతా అయిపోయింది.",
  "Bayata baruvu okkasaarigaa lopaliki dhoosukochindhi. Reppapaatulo anthaa ayipoyindhi.", 2, [
    S("an empty metal and black-fibre cylinder in dark water folding inward on itself, no people", "the hull gives way",
      "cracked black fibre layers, a white shock of bubbles", label="IMPLOSION", te="లోపలికి నలిగిపోవడం", hero=True, clip=(
          "an empty dark cylinder with metal end caps hangs in black water.",
          "its middle suddenly buckles inward and a white ring of bubbles bursts out.",
          "broken black fibre pieces drift down slowly through the clearing water.",
          "locked wide shot, one sharp shake", "instant inward collapse, then slow underwater drift; no fire, no people",
          "a single deep crack, then silence"))], reveal=True)
B("twhy", "తర్వాత అమెరికా అధికారులు ఆ ముక్కలు తీసి, ఎందుకు పగిలిందో వెతికారు.",
  "Tharvaatha America adhikaarulu aa mukkalu theesi, endhuku pagilindho vethikaaru.", 2, [
    P("Coast Guard marine safety engineers survey aft titanium endcap Titan")])
B("tcf", "కారణం నంబర్ వన్: గోడలు. టైటాన్ గోడలు పూర్తి లోహంతో కాదు, కార్బన్ ఫైబర్‌తో చేశారు.",
  "Kaaranam number one: godalu. Titan godalu poorthi lohamtho kaadhu, carbon fiber tho chesaaru.", 2, [
    S("a cut block of thick black carbon fibre showing hundreds of thin glued layers, some coming apart", "layers that can come apart",
      "fine black layers, a thin gap of light between them", "macro close-up, 100 mm lens", people=NOBODY, setting="a laboratory table", weather="still air",
      light="one raking lamp", label="CARBON FIBER")])
B("tcf2", "కార్బన్ ఫైబర్ అంటే అట్టలా పొరలు పొరలుగా అంటించిన పదార్థం. ఆ పొరలు విడిపోవచ్చు.",
  "Carbon fiber ante attalaa poralu poralugaa antinchina padhaartham. Aa poralu vidipovachu.", 2, [
    S("hands bending a stack of old cardboard until its layers split", "layers splitting like cardboard", "torn brown edges, dust",
      people="only an Indian person's hands visible", setting="a plain wooden table", weather="still air", light="warm side light")])
B("t80", "ఎనభైయో డైవ్ తర్వాత ఆ పొరలు విడిపోయాయి. మెషిన్ డేటాలో ఆ గుర్తు కూడా ఉంది.",
  "Enabhaiyo dive tharvaatha aa poralu vidipoyaayi. Machine data lo aa gurthu kooda undhi.", 2,
  scene=doc("Hull Failure and Implosion of Submersible Titan", "NTSB, USA: " + NTSB, "DAMAGED AFTER DIVE 80",
            ["OceanGate’s analysis of Titan pressure vessel real-time monitoring data was flawed, so the company was unaware that the Titan was "
             "damaged and needed to be immediately removed from service after dive 80."],
            "the company was unaware that the Titan was damaged"), reveal=True)
B("t80b", "కానీ కంపెనీ లెక్క తప్పింది. డేంజర్ అని అర్థం చేసుకోలేదు. మళ్ళీ మళ్ళీ దించింది.",
  "Kaani company lekka thappindhi. Danger ani artham chesukoledhu. Malli malli dhinchindhi.", 2, [
    S("a graph on a screen with one sudden sharp jump, nobody looking at it", "the warning nobody read", "a single spike on a green line, an empty chair",
      people=NOBODY, setting="a small ship control cabin at night", weather="slight sway", light="green screen glow")])
B("t88", "ఎనభై ఎనిమిదో డైవ్. అదే చివరిది.", "Enabhai enimidho dive. Adhe chivaridhi.", 2, [S("a small private submersible shaped like a long white tube with a grey metal dome and one round window at the front, on a simple steel frame", "the last dive",
      "sinking away into dark water, one weak lamp, a trail of bubbles")],
  callout="DIVE 88")
B("ttest", "అసలు దాన్ని సరిగ్గా టెస్టే చేయలేదని రిపోర్ట్ తేల్చి చెప్పింది.", "Asalu dhaanni sariggaa teste cheyaledhani report thelchi cheppindhi.", 2,
  scene=check("WHY TITAN FAILED", ("Carbon fibre layers", False, 0.5), ("Not tested enough", False, 1.8), ("Warning data misread", False, 3.0)))
B("tq", "ఇప్పుడు మీరైతే ఇంకో సబ్‌మెర్సిబుల్ ఎక్కుతారా? మన వాళ్ళు ఎక్కబోతున్నారు.",
  "Ippudu meeraithe inko submersible ekkuthaaraa? Mana vaallu ekkabothunnaaru.", 2, [
    S("three Indian aquanauts walking along a ship's deck towards a white and orange submersible", "walking towards the craft",
      "blue overalls, wet deck, a crane above", **{**SEA, "people": CREW})])

# ================================================================ 3 THE BALL
b.look(search="titanium sphere submersible", **SHOP)
B("ball", "మరి మన గోళంలో తేడా ఏంటి? ముందు దాని ఆకారం చూడండి.", "Mari mana golamlo thedaa enti? Mundhu dhaani aakaaram choodandi.", 3, [
    S(BALL + " hanging from a yellow crane", "the sphere hangs in the hall", "crane chains, brushed metal, tiny reflections"),
    P("Bathyscaphe Trieste", cue="ఆకారం")])
B("egg", "కోడిగుడ్డుని అరచేతిలో పెట్టి గట్టిగా నొక్కండి. అంత తేలిగ్గా పగలదు. గుండ్రటి ఆకారం బరువుని అన్ని వైపులా పంచేస్తుంది.",
  "Kodiguddu ni arachethilo petti gattigaa nokkandi. Antha theliggaa pagaladhu. Gundrati aakaaram baruvuni anni vaipulaa panchesthundhi.", 3, [
    S("an Indian hand squeezing a whole white egg inside a closed fist without breaking it", "the egg does not break", "knuckles tight, smooth white shell",
      people="only an Indian person's hand visible", setting="a village kitchen", light="soft window light")])
B("ti", "రెండోది, లోహం. ఇది పూర్తిగా టైటానియం మిశ్రమం. గోడ మందం ఎనభై మిల్లీమీటర్లు.",
  "Rendodhi, loham. Idhi poorthigaa titanium misramam. Goda mandham enabhai millimeterlu.", 3,
  scene=doc("Development of Personnel Sphere for Samudrayaan Project", "ISRO: " + ISRO, "80 MM TITANIUM WALL",
            ["MATSYA-6000 is a sphere of 2260mm diameter with a wall thickness of 80mm, made out of Titanium alloy (Ti6Al4V - ELI grade) and is expected "
             "to withstand an external pressure up to 600bar under low temperature conditions of -3°C."],
            "a sphere of 2260mm diameter with a wall thickness of 80mm"))
B("phone", "అంటే మీ ఫోన్ వెడల్పు అంత మందం ఉన్న లోహం గోడ.", "Ante mee phone vedalpu antha mandham unna loham goda.", 3, [
    S("a smartphone held against the cut edge of a very thick curved metal wall, the same width", "as thick as a phone is wide",
      "raw silver edge, machining lines", "macro close-up, 100 mm lens", label="80 MM", people="only an Indian person's hand visible")])
B("who", "ఈ గోళాన్ని చేసింది ఎవరో తెలుసా? మనల్ని చంద్రుడికి తీసుకెళ్ళిన ఇస్రో!",
  "Ee golaanni chesindhi evaro thelusaa? Manalni chandrudiki theesukellina ISRO!", 3, [
    P("LVM3 M4 Chandrayaan-3"), F("rocket launch", "ISRO LVM3 rocket launch", cue="ఇస్రో")], reveal=True)
B("weld", "కానీ ఒక సమస్య. రెండు అర్ధ గోళాల్ని కలపాలి. అంత మందం లోహాన్ని దేశంలో ఎవరూ అతికించలేదు.",
  "Kaani oka samasya. Rendu ardha golaalni kalapaali. Antha mandham lohaanni dhesamlo evaroo athikinchaledhu.", 3, [
    S("two heavy grey titanium half-spheres facing each other on a machine, a thin gap between them", "two halves waiting to be one",
      "machined edges, clamps, a thin line of light between them")])
B("20mm", "అప్పటికి ఇస్రో దగ్గరున్న మెషిన్ ఇరవై మిల్లీమీటర్ల దాకానే చేయగలదు. కావాల్సింది ఎనభై.",
  "Appatiki ISRO dhaggarunna machine iravai millimeterla dhaakaane cheyagaladhu. Kaavaalsindhi enabhai.", 3,
  scene=check("THE WELDING PROBLEM", ("Old limit: 20 mm", False, 0.6), ("Needed: 80 mm", True, 3.0)))
B("700", "మెషిన్ పవర్ పెంచారు. ట్రై చేశారు, ఫెయిలయ్యారు, మళ్ళీ చేశారు. ఒక్క అతుకు కోసం దాదాపు ఏడు వందల ట్రయల్స్!".replace("ట్రై చేశారు, ఫెయిలయ్యారు, మళ్ళీ చేశారు. ", "ట్రై చేశారు, మార్చారు, మళ్ళీ చేశారు. "),
  "Machine power penchaaru. Try chesaaru, maarchaaru, malli chesaaru. Okka athuku kosam dhaadhaapu edu vandhala trials!", 3, [
    S("long shelves filled with hundreds of small cut metal weld samples with chalk marks", "hundreds of trials",
      "rows of grey blocks, bright weld lines, chalk numbers", label="700 TRIALS")], callout="700")
B("32", "చివరికి ఆ రోజు వచ్చింది. ముప్పై రెండు నిమిషాలు ఆగకుండా ఎలక్ట్రాన్ కిరణం తిరిగింది.",
  "Chivariki aa roju vachindhi. Muppai rendu nimishaalu aagakundaa electron kiranam thirigindhi.", 3, [
    S("a titanium sphere turning slowly inside a vacuum chamber while a thin blue-white beam melts its middle seam", "the beam joins the ball",
      "a glowing orange seam, dark chamber walls", hero=True, clip=(
          "a grey titanium sphere sits inside a dark vacuum chamber, a thin seam around its middle.",
          "a needle-thin blue-white beam hits the seam and the sphere turns slowly, leaving a glowing orange line.",
          "the glowing line closes into a full ring and fades from orange to dull red.",
          "slow push in towards the seam", "slow steady rotation, metal glows and cools, no sparks flying", "a deep electric hum"), frm="still")])
B("first", "ఒక్క నిమిషం ఆగినా మొత్తం వేస్ట్.".replace("ఒక్క నిమిషం ఆగినా మొత్తం వేస్ట్.", "ఏడు మీటర్లకి పైగా ఒకే అతుకు. దేశంలో ఇలా చేయడం ఇదే మొదటిసారి."),
  "Edu meterlaki paigaa oke athuku. Dhesamlo ilaa cheyadam idhe modhatisaari.", 3, [
    S("a finished shining weld ring around a grey metal sphere, an engineer's gloved hand resting on it", "the finished seam", "rainbow heat tint, a white glove")],
  reveal=True)
B("xray", "తర్వాత ఎక్స్‌రేతో లోపల చిన్న గాలి బుడగ కూడా లేదా అని వెతికారు.", "Tharvaatha X-ray tho lopala chinna gaali budaga kooda ledhaa ani vethikaaru.", 3, [
    S("a glowing X-ray film of a thick metal seam held up to a light box", "looking for one tiny bubble", "grey shades, one fine line, gloved fingers")])
B("720", "ఇప్పుడు టైటాన్ పాఠం గుర్తు చేసుకోండి. పార్లమెంట్‌లో చెప్పిన లెక్క ఇది. మన గోళాన్ని అవసరం కంటే ఒకటింబావు రెట్లు నొక్కి చూశారు.".replace("ఒకటింబావు రెట్లు", "ఇరవై శాతం ఎక్కువ"),
  "Ippudu Titan paatam gurthu chesukondi. Parliament lo cheppina lekka idhi. Mana golaanni avasaram kante iravai saatham ekkuva nokki choosaaru.", 3,
  scene=doc("PARLIAMENT QUESTION: MATSYA-6000", "Press Information Bureau, Government of India: " + PIB, "TESTED TO 720 BAR",
            ["the personnel sphere spherical pressure hull is tested to bear 720 bars of pressure, which is 1.2 times more than the pressure expected at "
             "6000 meters."], "tested to bear 720 bars of pressure"))
B("cert", "పగల్లేదు. అదీ అసలు తేడా.".replace("పగల్లేదు. అదీ అసలు తేడా.", "గోళం తట్టుకుంది. టైటాన్‌కి, మత్స్యకి అదీ అసలు తేడా."),
  "Golam thattukundhi. Titan ki, Matsya ki adhee asalu thedaa.", 3, scene=check("TITAN vs MATSYA", ("Titan: carbon fibre tube", False, 0.5), ("Matsya: titanium sphere", True, 2.4)))

# ================================================================ 4 INSIDE + TWO INDIANS
b.look(search="submersible inside cabin", **IN)
B("inside", "ఇప్పుడు లోపలికి వెళ్దాం. లోపల వెడల్పు రెండు మీటర్లే. మనుషులు ముగ్గురు.",
  "Ippudu lopaliki veldhaam. Lopala vedalpu rendu meterle. Manushulu mugguru.", 4, [
    S("three Indian aquanauts sitting shoulder to shoulder inside a small metal ball full of switches", "three people in a two-metre ball",
      "knees touching, small screens, one round window", "wide interior shot, 18 mm lens")])
B("auto", "అంటే ఒక ఆటోలో కూర్చున్నట్టు. కాకపోతే ఈ ఆటో పన్నెండు గంటలు ఆగదు!",
  "Ante oka auto lo koorchunnattu. Kaakapothe ee auto pannendu gantalu aagadhu!", 4, [
    F("auto rickshaw india", "auto rickshaw Hyderabad")])
B("air", "లోపల గాలి మన ఇంట్లో ఉన్నట్టే ఉంటుంది. ఆక్సిజన్ ఇరవై శాతం, మెషిన్లే చూసుకుంటాయి.",
  "Lopala gaali mana intlo unnatte untundhi. Oxygen iravai saatham, machinele choosukuntaayi.", 4, [
    S("a small gauge and a green lamp on a panel beside an aquanaut's gloved hand", "the air is checked every second", "a needle in the green zone, soft glow",
      "extreme close-up, 85 mm lens")])
B("96", "ఏదైనా తేడా జరిగితే? తొంభై ఆరు గంటల దాకా బతకడానికి ఏర్పాటు ఉంది. అంటే నాలుగు రోజులు.",
  "Edhainaa thedaa jarigithe? Thombhai aaru gantala dhaakaa brathakadaaniki erpaatu undhi. Ante naalugu rojulu.", 4, [
    S("oxygen cylinders and a wall clock inside a dim metal ball", "four days of life", "frosted steel cylinders, a ticking clock", label="96 HOURS",
      te="నాలుగు రోజుల ప్రాణం")], callout="96")
B("float", "ఇంకో తెలివైన ట్రిక్ ఉంది. మత్స్య సహజంగా తేలుతుంది. మునగాలంటేనే నీళ్ళు నింపాలి.",
  "Inko thelivaina trick undhi. Matsya sahajamgaa theluthundhi. Munagaalantene neellu nimpaali.", 4, [
    S(SUB + " bobbing at the surface like a cork", "it wants to float", "small waves, wet paint", **{**SEA, "people": NOBODY})])
B("drop", "కింద చిక్కుకుంటే, బరువులు వదిలేస్తుంది. దానికి ఒకటి కాదు, మూడు దారులు.",
  "Kindha chikkukunte, baruvulu vadhilesthundhi. Dhaaniki okati kaadhu, moodu dhaarulu.", 4, [
    S(SUB + " dropping two heavy steel weights into the mud and rising", "the weights fall away", "steel blocks sinking into mud, a pale cloud", clip=(
          "a white and orange submersible sits on pale mud in black water, steel weights under it.",
          "the weights unlock and drop into the mud with a soft puff.",
          "the craft lifts off the seabed and rises slowly out of the lamp-lit cloud.",
          "low side angle, slow tilt up", "weights fall heavily, craft rises gently, mud rolls slowly", "a metal clunk, then a low hum"), **DEEP)])
B("talk", "పైనున్న షిప్‌తో ప్రతి ముప్పై నిమిషాలకి ఒకసారి మాట్లాడాలి. రేడియో నీళ్ళల్లో పనిచేయదు, అందుకే శబ్దంతో.",
  "Painunna ship tho prathi muppai nimishaalaki okasaari maatlaadaali. Radio neellallo panicheyadhu, andhuke sabdhamtho.".replace("Radio neellallo panicheyadhu, andhuke sabdhamtho.", "Adhi kooda sabdha tharangaalatho."), 4,
  scene=check("IF SOMETHING GOES WRONG", ("96 hours of air", True, 0.5), ("Floats by itself", True, 1.8), ("3 ways to drop weights", True, 3.0),
              ("Call every 30 minutes", True, 4.2)))
b.beats[b.keys["talk"]]["narration"] = "పైనున్న షిప్‌తో ప్రతి ముప్పై నిమిషాలకి ఒకసారి మాట్లాడాలి. అది కూడా శబ్ద తరంగాలతో."
B("prac", "ఇవన్నీ పేపర్ మీద బాగుంటాయి. కానీ లోతు అంటే ఏంటో మన వాళ్ళకి తెలియాలి కదా?",
  "Ivanni paper meedha baaguntaayi. Kaani lothu ante ento mana vaallaki theliyaali kadhaa?", 4, [
    S("an aquanaut's hand resting on a cold round window looking into black water", "facing the dark", "fingertips on thick glass, faint reflections")])
B("france", "అక్కడే ఫ్రాన్స్ సాయం చేసింది. రెండేళ్లు మాటలు నడిచాయి. చివరికి ఒకే ఒక్క వారం ముందు ఫోన్ వచ్చింది, రండి అని!",
  "Akkade France saayam chesindhi. Rendellu maatalu nadichaayi. Chivariki oke okka vaaram mundhu kaburu vachindhi, randi ani!", 4, [
    P("Embarquement du Nautile"), P("L'hélice du Nautile", cue="వారం")])
b.beats[b.keys["france"]]["narration"] = "అక్కడే ఫ్రాన్స్ సాయం చేసింది. రెండేళ్లు మాటలు నడిచాయి. చివరికి ఒకే ఒక్క వారం ముందు కబురు వచ్చింది, రండి అని!"
B("raju", "ట్వంటీ ట్వంటీ ఫైవ్, ఆగస్టు అయిదు. రాజు రమేష్ నాలుగు వేల ఇరవై అయిదు మీటర్లు దిగారు.",
  "Twenty twenty five, August ayidhu. Raju Ramesh naalugu vela iravai ayidhu meterlu dhigaaru.", 4,
  scene=geomap([([-28.63, 38.53], "Horta, Azores", 0.5), ([80.27, 13.08], "Chennai", 2.4)], [([80.27, 13.08], [-28.63, 38.53], 1.0)]))
B("singh", "మర్నాడు ఇండియన్ నేవీ మాజీ కమాండర్ జతిందర్ పాల్ సింగ్. లోతు, అయిదు వేల రెండు మీటర్లు!",
  "Marnaadu Indian Navy maaji commander Jatinder Pal Singh. Lothu, ayidhu vela rendu meterlu!", 4, [
    S("a yellow French-style research submersible sinking into black water, lamps on", "an Indian goes to five kilometres", "yellow hull, two beams",
      label="5,002 M", **DEEP)], reveal=True, callout="5,002 m")
B("hours", "దిగడానికే దాదాపు రెండున్నర గంటలు. కింద నాలుగు గంటలు. మొత్తం తొమ్మిది గంటలకి పైగా ఆ చిన్న గోళంలోనే.",
  "Dhigadaanike dhaadhaapu rendunnara gantalu. Kindha naalugu gantalu. Motham thommidhi gantalaki paigaa aa chinna golamlone.", 4, [
    S("an aquanaut lying on his stomach on a thin mat inside a dark ball, looking through a small low window", "hours in the dark",
      "a thin mat, elbows, blue screen light")])
B("lie", "ఆ ఫ్రెంచ్ గోళంలో కూర్చునేది ఒక్కరే. మిగతా ఇద్దరూ పడుకునే ఉండాలి. మన మత్స్యలో ముగ్గురూ కూర్చోవచ్చు.",
  "Aa French golamlo koorchunedhi okkare. Migathaa iddharoo padukune undaali. Mana Matsya lo mugguroo koorchovachu.", 4,
  scene=check("WHO GETS TO SIT?", ("Nautile: 1 sits, 2 lie down", False, 0.8), ("Matsya: all 3 sit", True, 4.6)))
B("flag", "ఆ లోతులో, రోబో చేతితో మన వాళ్ళు జెండా కూడా పెట్టారు.", "Aa lothulo, robo chethitho mana vaallu jendaa kooda pettaaru.", 4, [
    S("a metal robot arm placing a small saffron, white and green Indian flag into pale deep-sea mud", "the tricolour on the seabed",
      "a small stiff tricolour flag with the blue wheel, steel claw, pale mud", clip=(
          "a steel robot arm holds a small Indian tricolour flag above pale mud in lamp light.",
          "the arm lowers slowly and pushes the flag's thin pole into the soft mud.",
          "the claw opens and pulls back, leaving the small flag standing in the beam.",
          "slow push in at seabed level", "slow precise machine motion, a small mud puff", "a soft motor whine, deep drone"), frm="still", **DEEP)],
  reveal=True)

# ================================================================ 5 THE TREASURE
b.look(search="Manganese-nodule", **DEEP)
B("whygo", "ఇప్పుడు అసలు ట్విస్ట్. ఇంత కష్టపడి కిందికి వెళ్ళేది జెండా కోసం కాదు.",
  "Ippudu asalu twist. Intha kashtapadi kindhiki velledhi jendaa kosam kaadhu.", 5, [P("Manganese-nodule")])
B("potato", "సముద్రం అడుగున నల్లటి బంగాళాదుంపల్లా రాళ్ళు పరుచుకుని ఉంటాయి. పేరు, నాడ్యూల్స్.",
  "Samudhram aduguna nallati bangaalaadhumpallaa raallu paruchukuni untaayi. Peru, nodules.", 5, [
    S("thousands of black potato-shaped lumps lying on pale seabed mud under a lamp beam", "a field of black potatoes",
      "rough black lumps, pale mud, darkness beyond", "low angle, 24 mm lens", label="NODULES")])
B("metal", "వాటి లోపల నికెల్, రాగి, కోబాల్ట్, మాంగనీస్ ఉన్నాయి. మీ ఫోన్ బ్యాటరీకి, ఎలక్ట్రిక్ కార్‌కి కావాల్సినవి ఇవే.",
  "Vaati lopala nickel, raagi, cobalt, manganese unnaayi. Mee phone battery ki, electric car ki kaavaalsinavi ive.", 5, [
    P("Manganese-nodule"), S("a cut black nodule beside an opened phone battery and a coil of copper on dark cloth", "metals of modern life",
                                        "growth rings, shining copper, battery foil", setting="a dark display table", weather="still air",
                                        light="one soft spotlight", cue="ఫోన్")])
B("tooth", "ఇవి ఎలా పుడతాయో తెలిస్తే నోరెళ్లబెట్టాల్సిందే. ఒక షార్క్ పన్ను రాలి కింద పడుతుంది.",
  "Ivi elaa pudathaayo thelisthe norellabettaalsindhe. Oka shark pannu raali kindha paduthundhi.", 5, [
    S("a single white shark tooth sinking slowly through black water towards pale mud", "one tooth falls", "serrated white tooth, drifting specks", clip=(
          "a single white shark tooth tumbles slowly through black water in a thin beam of light.",
          "it lands on pale mud with a tiny soft puff.",
          "black metal slowly creeps over the tooth until it becomes a round dark lump.",
          "slow follow down, then a close push in", "slow underwater tumble, tiny mud puff, smooth time-lapse growth", "a soft deep chime"))])
B("grow", "నీళ్ళల్లోని లోహం దాని చుట్టూ పొరలుగా అంటుకుంటుంది. పది లక్షల ఏళ్ళకి... కొన్ని మిల్లీమీటర్లు మాత్రమే!",
  "Neellalloni loham dhaani chuttoo poralugaa antukuntundhi. Padhi lakshala ellaki... konni millimeterlu maathrame!", 5,
  scene=doc("Manganese nodules", "GEOMAR, Germany: " + GEOMAR, "MILLIMETRES IN A MILLION YEARS",
            ["Their growth rate is only a few millimetres in a million years, so larger nodules with a size of 15 centimetres can be up to 15 million "
             "years old.", "This nucleus may consist of rock fragments, shell remains, or shark teeth."],
            "Their growth rate is only a few millimetres in a million years"), reveal=True)
B("old", "మీ చేతిలో ఒక పెద్ద నాడ్యూల్ పెట్టుకోండి. మనిషి పుట్టక ముందు నుంచే అది అక్కడ పెరుగుతోంది.",
  "Mee chethilo oka peddha nodule pettukondi. Manishi puttaka mundhu nunche adhi akkada peruguthondhi.", 5, [
    S("an open Indian palm holding a rough black round lump the size of a big potato", "millions of years in one hand", "black crust, palm lines",
      people="only an Indian person's hand visible", setting="a wooden museum display table", weather="still air", light="warm side light"), P("Manganese-nodule")])
B("ours", "ఇప్పుడు వినండి. హిందూ మహాసముద్రం మధ్యలో డెబ్బై అయిదు వేల చదరపు కిలోమీటర్లలో, వీటిని వెతికే హక్కు ఇండియాదే!",
  "Ippudu vinandi. Hindhu mahaasamudhram madhyalo debbai ayidhu vela chadharapu kilometerlalo, veetini vethike hakku India dhe!", 5,
  scene=geomap([([75.5, -13.0], "India's area (CIOB)", 0.8), ([80.27, 13.08], "Chennai", 2.6)], [([80.27, 13.08], [75.5, -13.0], 1.4)]), reveal=True)
B("tg", "అంటే తెలంగాణలో మూడింట రెండు వంతుల అంత స్థలం, సముద్రం అడుగున.", "Ante Telangana lo moodinta rendu vanthula antha sthalam, samudhram aduguna.", 5, [
    F("ocean waves", "Indian Ocean")])
B("380", "అక్కడ ముప్పై ఎనిమిది కోట్ల టన్నుల నాడ్యూల్స్ ఉన్నాయని ప్రభుత్వం అంచనా.",
  "Akkada muppai enimidhi kotla tonnula nodules unnaayani prabhuthvam anchanaa.", 5,
  scene=doc("India's Exclusive Rights to Explore Polymetallic Nodules from Central Indian Ocean Seabed Basin Extended by Five Years",
            "Press Information Bureau, 21 Aug 2017: " + NOD, "380 MILLION TONNES",
            ["The estimated polymetallic nodule resource potential is 380 million tonnes, containing 4.7 million tonnes of nickel, 4.29 million tonnes "
             "of copper and 0.55 million tonnes of cobalt and 92.59 million tonnes of manganese."],
            "The estimated polymetallic nodule resource potential is 380 million tonnes"))
B("1987", "నైన్టీన్ ఎయిటీ సెవెన్‌లోనే మనం ఆ హక్కు సంపాదించాం. ఈ లిస్ట్‌లో మొదటి దేశం మనదే.",
  "Nineteen eighty seven lone manam aa hakku sampaadhinchaam. Ee list lo modhati dhesam manadhe.", 5, [P("Indian research vessel ship")], callout="1987")
B("notyet", "అయితే అది రేపే చేతికొచ్చే డబ్బు కాదు. తవ్వి పైకి తేవడం ఇంకా లాభం కాదని ఆ రిపోర్టే చెప్పింది.",
  "Ayithe adhi repe chethikoche dabbu kaadhu. Thavvi paiki thevadam inkaa laabham kaadhani aa report e cheppindhi.", 5, [
    S("a long steel pipe hanging from a ship into black depths, a few black lumps in a net on deck", "a very long way to lift", "wet pipe, a small net of lumps",
      **SEA)])
B("varaha", "అయినా ట్రయల్స్ ఆగలేదు. వరాహ అనే మెషిన్ అండమాన్ సముద్రంలో వంద కిలోలకి పైగా నాడ్యూల్స్ ఏరింది.",
  "Ayinaa trials aagaledhu. Varaha ane machine Andaman samudhramlo vandha kilolaki paigaa nodules erindhi.", 5, [
    S("a tracked seabed crawler machine picking black lumps from the mud with a rotating comb", "Varaha collects the lumps", "steel tracks, mud cloud, black lumps",
      label="VARAHA")])
B("vishnu", "పేర్లు గమనించారా? మత్స్య, వరాహ. నీళ్ళల్లోంచి లోకాన్ని కాపాడిన విష్ణువు అవతారాలు!",
  "Perlu gamaninchaaraa? Matsya, Varaha. Purana katha prakaaram neellallonchi lokaanni kaapaadina Vishnuvu avathaaraalu!", 5, [
    P("Matsya Avatar ca 1870"), P("Varaha avatar sculpture", cue="వరాహ")])
b.beats[b.keys["vishnu"]]["narration"] = "పేర్లు గమనించారా? మత్స్య, వరాహ. పురాణ కథ ప్రకారం, నీళ్ళల్లోంచి లోకాన్ని కాపాడిన విష్ణువు అవతారాలు!"
B("pause", "కానీ ఇంకో వైపు కూడా ఉంది. తొమ్మిది వందల మందికి పైగా సైంటిస్ట్స్, నిపుణులు ఆగండి అంటున్నారు.",
  "Kaani inko vaipu kooda undhi. Thommidhi vandhala mandhiki paigaa scientists, nipunulu aagandi antunnaaru.", 5,
  scene=doc("India advances with deep-sea mining technology", "Mongabay India (Nov 2024): " + MONGA, "900+ SAY: PAUSE",
            ["More than 900 scientists and policy experts have recommended a pause on deep-sea mining, citing the stress and impact of seabed mining on "
             "the marine ecosystem and biodiversity."], "have recommended a pause on deep-sea mining"))
B("pause2", "కోటి ఏళ్ళు పట్టి పుట్టినదాన్ని ఒక్క రోజులో తవ్వేస్తే, అక్కడి జీవుల పరిస్థితి ఏంటి?",
  "Koti ellu patti puttinadhaanni okka rojulo thavvesthe, akkadi jeevula paristhithi enti?", 5, [
    F("deep sea", "deep sea octopus"), P("Dumbo octopus deep sea", cue="జీవుల")])

# ================================================================ 6 VENTS + WHAT NEXT
b.look(search="black smoker", **DEEP)
B("vent", "ఆ జీవుల కథ ఇంకా వింత. నైన్టీన్ సెవెంటీ సెవెన్ దాకా ఈ చీకట్లో ఇంత ప్రాణం ఉంటుందని ఎవరూ అనుకోలేదు.",
  "Aa jeevula katha inkaa vintha. Nineteen seventy seven dhaakaa ee cheekatlo intha praanam untundhani evaroo anukoledhu.", 6, [
    P("Alvin DSV-2 and Atlantis II 2")])
B("smoke", "అప్పుడు కనిపించాయి, సముద్రం అడుగున నల్లటి పొగ గొట్టాలు!", "Appudu kanipinchaayi, samudhram aduguna nallati poga gottaalu!", 6, [
    P("Expl1373 NOAA Photo Library black smoker"), F("hydrothermal vent", "MARUM Schwarzer Raucher", cue="నల్లటి")], reveal=True)
B("350", "ఆ నీళ్ళ వేడి మూడు వందల డెబ్బై డిగ్రీలు దాటుతుంది. మన వంటింట్లో నీళ్ళు వందకే మరుగుతాయి.",
  "Aa neella vedi moodu vandhala debbai degreelu dhaatuthundhi. Mana vantintlo neellu vandhake maruguthaayi.", 6, [
    S("a tall rocky chimney on the seabed pouring thick black fluid upward in lamp light", "a chimney of black water", "crusted rock, black billowing fluid, shimmer",
      label="370°C")], callout="370°C")
B("noboil", "మరి ఇక్కడ మరగవా? మరగవు. పైనున్న బరువు నీళ్ళని ఆవిరి కానివ్వదు.", "Mari ikkada maragavaa? Maragavu. Painunna baruvu neellani aaviri kaanivvadhu.", 6, [
    P("MARUM Schwarzer Raucher")])
B("life", "ఆ గొట్టాల చుట్టూ వందల కొత్త జీవులు. సూర్యుడు లేకుండా, విషం లాంటి రసాయనాల మీద బతుకుతున్నాయి!",
  "Aa gottaala chuttoo vandhala kottha jeevulu. Sooryudu lekundaa, visham laanti rasaayanaala meedha brathukuthunnaayi!", 6, 
  scene=doc("Deep Sea Hydrothermal Vents", "National Geographic Education: " + NATGEO, "LIFE WITHOUT THE SUN",
            ["They also realized that an entirely unique ecosystem, including hundreds of new species, existed around the vents.",
             "Despite the extreme temperatures and pressures, toxic minerals, and lack of sunlight that characterized the deep-sea vent ecosystem, the "
             "species living there were thriving."], "including hundreds of new species"), search="MARUM Schwarzer Raucher")
B("bactq", "సూర్యుడు అక్కర్లేని ప్రాణం. అంటే ప్రాణం మొదలైంది ఇలాంటి చోటేనా? సైంటిస్ట్స్ ఇంకా వెతుకుతున్నారు.",
  "Sooryudu akkarleni praanam. Ante praanam modhalaindhi ilaanti chotenaa? Scientists inkaa vethukuthunnaaru.", 6, [
    F("deep sea", "MARUM Schwarzer Raucher")])
B("trieste", "ఇంత లోతుకి మనిషి వెళ్ళడం కొత్త కాదు. నైన్టీన్ సిక్స్టీలో ఇద్దరు, భూమ్మీద అన్నిటికంటే లోతైన చోటుకి వెళ్ళొచ్చారు.",
  "Intha lothuki manishi velladam kottha kaadhu. Nineteen sixty lo iddharu, bhoommeedha annitikante lothaina chotuki vellochaaru.", 6, [
    P("USN 1044871 Bathyscaphe Trieste"), S("two explorers squeezed side by side inside a tiny round steel cabin", "two men in a steel ball, 1960",
      "old dials, one small round window, breath on cold metal", people="two men in 1960s work clothes, seen from behind", cue="ఇద్దరు")])
B("club", "కొత్తది ఏంటంటే, సొంతంగా తయారు చేసుకుని వెళ్ళడం. అలాంటి దేశాలు వేళ్ళ మీద లెక్కపెట్టేన్ని.",
  "Kotthadhi entante, sonthamgaa thayaaru chesukuni velladam. Alaanti dhesaalu vella meedha lekkapettenni.", 6,
  scene=doc("Union Minister Dr Jitendra Singh launches India's First and Unique Manned Ocean Mission Samudrayan at Chennai",
            "Press Information Bureau, 29 Oct 2021: " + CLUB, "A SMALL CLUB",
            ["with the launch of this Unique Ocean Mission, India joins the the elite club of nations such as USA, Russia, Japan, France and China to "
             "have such underwater vehicles for carrying out subsea activities."], "USA, Russia, Japan, France and China"))
B("steps", "మత్స్య ఒక్కో మెట్టే దిగుతోంది. ముందు చెన్నై దగ్గర హార్బర్‌లో, ఇప్పుడు ఖాళీగా అయిదు వందల మీటర్లు.",
  "Matsya okko mette dhiguthondhi. Mundhu Chennai dhaggara harbour lo, ippudu khaaleegaa ayidhu vandhala meterlu.", 6, [
    S(SUB + " being lowered by a stern crane into calm harbour water", "the first wet tests", "taut cables, engineers on the deck, ripples", **SEA)])
B("delay", "ఆ అయిదు వందలకి కూడా ఆలస్యం అయ్యింది. ఎందుకో తెలుసా? ఫ్రాన్స్ నుంచి రావాల్సిన ఒక ఫోమ్ కోసం!",
  "Aa ayidhu vandhalaki kooda aalasyam ayyindhi. Endhuko thelusaa? France nunchi raavaalsina oka foam kosam!", 6, [
    S("large blocks of dense yellow buoyancy foam being fitted around a grey metal sphere", "waiting for the foam", "yellow blocks, steel frame, straps", **SHOP)])
B("2027", "ట్వంటీ ట్వంటీ ఫైవ్‌లో చెప్పిన ప్లాన్ ప్రకారం, ఆరు కిలోమీటర్ల డైవ్ ట్వంటీ ట్వంటీ సెవెన్ డిసెంబర్‌లో.",
  "Twenty twenty five lo cheppina plan prakaaram, aaru kilometerla dive twenty twenty seven December lo.", 6,
  scene=check("MATSYA 6000", ("Harbour tests: 2025", True, 0.5), ("503 m, no crew: Dec 2026", True, 2.0), ("6,000 m, 3 people: Dec 2027 plan", False, 4.0)))
B("12x", "అంటే మొన్న దిగినదానికి పన్నెండు రెట్లు లోతు. ఇంకా ముచ్చెమటలు పట్టే దారి చాలా ఉంది.",
  "Ante monna dhiginadhaaniki pannendu retlu lothu. Inkaa muchematalu patte dhaari chaalaa undhi.", 6, [
    S(SUB + " as a small bright dot high above an enormous dark drop", "twelve times deeper to go", "one dot of light, black below", label="12x DEEPER")])
B("answer", "మరి అందులో మనుషులు ఎందుకు లేరు? లోపలి సిస్టమ్స్ అన్నీ పనిచేస్తాయని ముందు తేలాలి. టైటాన్ కథ నేర్పే పాఠం కూడా అదే.",
  "Mari andhulo manushulu endhuku leru? Lopali systems anni panichesthaayani mundhu thelaali. Titan katha nerpe paatam kooda adhe.", 6, [
    S("three empty seats inside a metal ball, a checklist clipped beside each one", "the seats wait for proof", "checklists, straps, a round window",
      **{**IN, "people": NOBODY})])
B("answer2", "ముందు మెషిన్ నిరూపించుకోవాలి. ఆ తర్వాతే మనిషి.", "Mundhu machine niroopinchukovaali. Aa tharvaathe manishi.", 6, [
    S(SUB + " strapped on a ship deck at dawn, ready for its next dive", "the machine goes first", "dew on orange paint, chains, a pale sky", **SEA)])
B("open", "ఒక్క ప్రశ్న మిగిలింది. ఎవరూ చూడని ఆ తొంభై తొమ్మిది శాతం చీకట్లో... ఇంకా ఏం దాగి ఉంది?",
  "Okka prashna migilindhi. Evaroo choodani aa thombhai thommidhi saatham cheekatlo... inkaa em dhaagi undhi?", 6, [
    S("a lone lamp beam ending in darkness where a huge vague shape could be a hill", "something beyond the light", "pale mud, the edge of the beam, black",
      hero=True, clip=(
          "a small submersible's lamp beam reaches across pale seabed into total black.",
          "the beam slides slowly sideways and touches the edge of a huge dark rocky shape.",
          "the light stops there, trembling, as white specks drift through it.",
          "slow forward drift behind the beam", "slow underwater drift, no fast motion, no monster", "deep drone rising, then silence"))])
B("close", "చంద్రుడి మీద మన జెండా ఉంది. రేపు సముద్రం అడుగున కూడా మన కిటికీలోంచి మనమే చూస్తాం.",
  "Chandrudi meedha mana jendaa undhi. Repu samudhram aduguna kooda mana kitikeelonchi maname choosthaam.", 6, [
    F("chennai beach", "Chennai Marina beach"), S("an aquanaut's silhouette looking out through a round window at a lamp-lit seabed", "our own window",
                                                  "round glass, pale mud outside", cue="కిటికీలోంచి", **IN)])
b.beats[b.keys["close"]]["narration"] = "ఇన్నాళ్ళూ ఇతరుల కిటికీలోంచి చూశాం. రేపు సముద్రం అడుగుని మన సొంత కిటికీలోంచి చూస్తాం."
b.beats[b.keys["close"]]["narration_roman"] = "Innaalloo itharula kitikeelonchi choosaam. Repu samudhram aduguni mana sontha kitikeelonchi choosthaam."
B("sub", "ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 6, [F("ocean waves", "Bay of Bengal sea")])

# ================================================================ more beats, placed after an existing one
I = b.insert
b.look(search="submersible", **DEEP)
I("1000", "whale", "ఈ లోతుల్లోనే స్పెర్మ్ వేల్స్ రాక్షస స్క్విడ్‌ల కోసం వేటాడతాయి. వెయ్యి మీటర్లకి పైగా దిగుతాయి.",
  "Ee lothullone sperm whales raakshasa squid la kosam vetaadathaayi. Veyyi meterlaki paigaa dhiguthaayi.", [
    S("a huge dark sperm whale diving straight down past a faint lamp beam in black water", "the hunter of the deep", "wrinkled grey skin, small eye, white scars"),
    P("Sperm whale underwater", cue="వేల్స్")])
I("whale", "whale2", "వాటి ఊపిరితిత్తులు బరువుకి ముడుచుకుంటాయి, మళ్ళీ తెరుచుకుంటాయి. మనిషికి ఆ వరం లేదు.",
  "Vaati oopirithiththulu baruvuki muduchukuntaayi, malli theruchukuntaayi. Manishiki aa varam ledhu.", [
    F("whale", "Pod of sperm whales engage in socialization")])
I("whale2", "metal1", "అందుకే మనిషి లోపల కూర్చుని ఉండాలంటే, బయట బరువుని ఆపే గోడ కావాలి. ఒక్క చీలిక వచ్చినా కథ ముగిసినట్టే.",
  "Andhuke manishi lopala koorchuni undaalante, bayata baruvuni aape goda kaavaali. Okka cheelika vachinaa katha mugisinatte.", [
    S(BALL + " alone in black water with lamp light on its curve", "one wall between life and the sea", "thick rim, one round window, tiny specks")])
I("fivew", "belg", "ఇంతవరకు చూసింది మొత్తం కలిపితే, బెల్జియం అనే చిన్న దేశంలో పదో వంతు కూడా రాదు.".replace("పదో వంతు కూడా రాదు", "పదో వంతు అంతే"),
  "Inthavaraku choosindhi motham kalipithe, Belgium ane chinna dhesamlo padho vanthu anthe.", [
    S("a glowing blue globe of deep ocean with one tiny lit square on it", "how little we have seen", "dark ocean basins, one pin-sharp lit patch",
      setting="a black studio with a large relief globe", light="soft blue rim light")])
I("t88", "tresc", "పైన వాళ్ళకి ముందే తెలిసి ఉంటే వెతకడం త్వరగా అయ్యేది. కానీ కాపాడటం మాత్రం అసాధ్యం.",
  "Paina vaallaki mundhe thelisi unte vethakadam thvaragaa ayyedhi. Kaani kaapaadatam maathram asaadhyam.", [
    P("Titan submersible search pattern"), F("ship ocean", "Coast Guard ship Atlantic", cue="కాపాడటం")])
I("ttest", "trule", "అమెరికా రిపోర్ట్ ఇంకో మాట కూడా చెప్పింది. ఇలాంటి వాటికి ఉన్న రూల్స్ సరిపోవు అని.",
  "America report inko maata kooda cheppindhi. Ilaanti vaatiki unna rules saripovu ani.", [
    S("a thick investigation file with grainy sonar pictures on a steel desk", "the report on the desk", "paper clips, sonar prints, a cold coffee",
      setting="a government investigation office", weather="still air", light="a desk lamp")])
I("20mm", "react", "పైగా టైటానియం చాలా మొండిది. వేడి మీద కొంచెం గాలి తగిలినా, లోపల బుడగలు వచ్చి పెళుసుగా మారుతుంది.",
  "Paigaa titanium chaalaa mondidhi. Vedi meedha konchem gaali thagilinaa, lopala budagalu vachi pelusugaa maaruthundhi.", [
    S("a cracked metal weld sample held in steel tongs, tiny holes inside the seam", "a bad weld full of bubbles", "pits, blue-purple heat tint", "macro close-up, 100 mm lens",
      **SHOP)])
I("react", "vac", "అందుకే గాలే లేని గదిలో అతికించాలి. ఎలక్ట్రాన్ కిరణంతో.", "Andhuke gaale leni gadhilo athikinchaali. Electron kiranamtho.", [
    S("a massive round steel vacuum chamber door being closed by engineers", "sealing out the air", "bolts, a red wheel handle, hoses", **SHOP)])
I("720", "720b", "ఆరు వందల రెట్లు వచ్చే చోటుకి, ఏడు వందల ఇరవై రెట్లు తట్టుకునే గోళం.", "Aaru vandhala retlu vache chotuki, edu vandhala iravai retlu thattukune golam.", [
    S("a grey titanium sphere inside a huge steel pressure tank, water rising around it", "pushed harder than the sea will push", "thick steel walls, bolts, dark water",
      label="720 BAR", **SHOP)])
I("inside", "sit", "మత్స్యలో ముగ్గురికీ సీట్లున్నాయి. కిటికీలోంచి బయటికి చూడొచ్చు. కదలడానికి మాత్రం చోటు లేదు.",
  "Matsya lo mugguriki seatlunnaayi. Kitikeelonchi bayatiki choodochu. Kadhaladaaniki maathram chotu ledhu.", [
    S("one aquanaut leaning towards a thick round window while the other two watch screens", "one window, three people", "glass thick as a hand, blue reflections", **IN)])
I("france", "refuse", "అంతకుముందు అమెరికాని, జపాన్‌ని, రష్యాని కూడా అడిగారు. ఒప్పుకుంది ఫ్రాన్స్ ఒక్కటే.",
  "Anthakumundhu America ni, Japan ni, Russia ni kooda adigaaru. Oppukundhi France okkate.", [
    P("Embarquement du Nautile à bord du Pourquoi pas")])
I("refuse", "secret", "ఎందుకంటే ఈ టెక్నాలజీ గురించి ఏ దేశమూ నోరు విప్పదు. కావాలంటే సొంతంగా నేర్చుకోవాల్సిందే.",
  "Endhukante ee technology gurinchi e dhesamoo noru vippadhu. Kaavaalante sonthamgaa nerchukovaalsindhe.", [
    S("a closed steel case with a combination lock on a dark table beside a blueprint of a round hull", "a secret nobody shares", "brass lock, blue drawing lines",
      setting="a dark meeting room table", light="one low lamp")])
I("hours", "arm", "కింద ఖాళీగా కూర్చోలేదు. రోబో చేతితో అడుగున ఉన్న మట్టి, రాళ్ళు ఏరారు.", "Kindha khaaleegaa koorcholedhu. Robo chethitho aduguna unna matti, raallu eraaru.", [
    S("a steel robot arm picking a small rock from pale seabed mud into a basket", "samples from the bottom", "steel claw, wire basket, mud puff"),
    P("Johnson-Sea-Link submersible", cue="రాళ్ళు")])
I("potato", "depthn", "ఇవి ఎక్కువగా దొరికేది నాలుగు నుంచి ఆరు వేల మీటర్ల లోతులో. మత్స్యని ఆరు వేలకి తయారు చేసింది ఇందుకే అర్థమవుతోందా?".replace("మత్స్యని ఆరు వేలకి తయారు చేసింది ఇందుకే అర్థమవుతోందా?", "మత్స్య వెళ్ళాల్సిన లోతు కూడా సరిగ్గా అదే!"),
  "Ivi ekkuvagaa dhorikedhi naalugu nunchi aaru vela meterla lothulo. Matsya vellaalsina lothu kooda sariggaa adhe!", [P("Manganese-nodule")])
I("tooth", "tooth2", "కొన్నిసార్లు చిన్న గవ్వ ముక్క, లేదా ఒక రాతి ముక్క. అక్కడి నుంచి కథ మొదలవుతుంది.",
  "Konnisaarlu chinna gavva mukka, ledhaa oka raathi mukka. Akkadi nunchi katha modhalavuthundhi.", [P("Manganese-nodule")])
I("varaha", "varaha2", "అంతకుముందు ఇంకో వరాహ, హిందూ మహాసముద్రంలో అయిదు వేల రెండు వందల మీటర్ల లోతులో కూడా తిరిగింది.",
  "Anthakumundhu inko Varaha, Hindhu mahaasamudhramlo ayidhu vela rendu vandhala meterla lothulo kooda thirigindhi.", [
    S("deep tyre-like tracks across pale seabed mud leading to a small crawling machine", "tracks at five kilometres", "two neat tracks, drifting mud")])
I("noboil", "bact", "అక్కడ వంట చేసేది బ్యాక్టీరియా. విషపు రసాయనాల్ని తిండిగా మార్చేస్తాయి.", "Akkada vanta chesedhi bacteria. Vishapu rasaayanaalni thindigaa maarchesthaayi.", [
    S("a mat of white threads covering warm black rock beside a vent, shimmering water", "bacteria making food from poison", "white filaments, black rock",
      "macro close-up, 100 mm lens")])
I("trieste", "trieste2", "వాళ్ళు కూడా ఇలాంటి లోహపు గోళంలోనే కూర్చున్నారు. దిగడానికి గంటలు పట్టింది, కానీ తిరిగొచ్చారు.",
  "Vaallu kooda ilaanti lohapu golamlone koorchunnaaru. Dhigadaaniki gantalu pattindhi, kaani thirigochaaru.", [P("USN 1044872 Bathyscaphe Trieste")])
I("12x", "team", "చెన్నైలో ఆ టీమ్ ఇప్పుడు ఆ దారిలోనే ఉంది. కరెంట్, బ్యాటరీ, ఆక్సిజన్, ఒక్కోటీ మళ్ళీ మళ్ళీ చెక్ చేస్తోంది.",
  "Chennai lo aa team ippudu aa dhaarilone undhi. Current, battery, oxygen, okkotee malli malli check chesthondhi.", [
    S("engineers around an opened white and orange submersible under work lights at night", "checking everything again", "open panels, coloured cables, laptops", **SHOP),
    F("chennai beach", "Chennai Marina beach", cue="దారిలోనే")])

I("tboom", "tinst", "అయిదుగురూ ఆ క్షణంలోనే చనిపోయారు. వాళ్ళకి ఏం జరిగిందో తెలిసే టైమ్ కూడా దొరకలేదేమో.",
  "Ayidhuguroo aa kshanamlone chanipoyaaru. Vaallaki em jarigindho thelise time kooda dhorakaledhemo.", [
    S("five small white candles floating on a dark calm sea at dusk", "five lives lost", "tiny flames, black water, last blue light", setting="a calm dark ocean surface at dusk",
      light="five small candle flames and a fading blue sky"), F("ocean waves", "North Atlantic ocean", cue="టైమ్")])
I("egg", "tube", "నైన్టీన్ సిక్స్టీలో లోతుకి వెళ్ళిన ట్రియెస్ట్ కూడా గోళమే. టైటాన్ మాత్రం ఒక పొడవాటి గొట్టంలా ఉండేది.",
  "Nineteen sixty lo lothuki vellina Trieste kooda golame. Titan maathram oka podavaati gottamlaa undedhi.", [
    P("Bathyscaphe Trieste"), S("a small private submersible shaped like a long white tube with a grey metal dome and one round window at the front, on a simple steel frame", "a tube, not a ball",
      "seen from the side in clear blue water so its long shape is easy to see", cue="గొట్టంలా")])
I("tg", "delhi", "ఢిల్లీ లాంటి నగరాలు యాభై దాకా అందులో పడతాయి. అంత చోటు, అంత లోతులో!", "Delhi laanti nagaraalu yaabhai dhaakaa andhulo padathaayi. Antha chotu, antha lothulo!", [
    S("a lamp beam crossing an endless pale seabed plain dotted with black lumps", "a plain with no end", "black lumps, soft hills of mud", "very wide shot, 24 mm lens")])
I("flag", "flag2", "చుట్టూ చీకటి, చలి, బరువు. మధ్యలో మన మూడు రంగులు.", "Chuttoo cheekati, chali, baruvu. Madhyalo mana moodu rangulu.", [
    S("a small Indian tricolour flag standing alone on pale seabed mud, lit by one fading lamp", "three colours in the dark", "tiny stiff flag with the blue wheel, black water",
      "low angle, 35 mm lens")])
I("steps", "stepq", "ప్రతి మెట్టులో ఒకటే ప్రశ్న. ఎక్కడైనా నీళ్ళు లీకయ్యాయా? ఏదైనా నలిగిందా? లేదంటేనే తర్వాతి మెట్టు.",
  "Prathi mettulo okate prashna. Ekkadainaa neellu leak ayyaayaa? Edhainaa naligindhaa? Ledhantene tharvaathi mettu.", [
    S("an engineer's torch checking the rubber seal of a round hatch on a grey metal sphere", "looking for a single drop", "black rubber ring, water beads, torch light",
      "extreme close-up, 85 mm lens", **SHOP)])

C = b.claim
claims = [
    C("Some deep-sea animals make their own light.", "alive", "fact", [BIO, BIO2], "Bioluminescence is light produced by a chemical reaction within a living organism."),
    C("Sperm whales hunt squid at 1,000 m (National Geographic) to over 2,000 m (NOAA); whales' lungs collapse safely under pressure.", "whale whale2", "fact", [PRESS, NMFS],
      "This allows sperm whales to hunt for giant squid at depths of 7,000 feet or more."),
    C("On 11 December 2026 the minister announced that Matsya 6000 had reached 503 m in uncrewed open-ocean trials in the Bay of Bengal.",
      "news name empty 503 steps 12x answer answer2", "fact", [ETV, IDRW, SPEC],
      "Matsya 6000 has successfully completed uncrewed open-ocean trials, reaching a depth of 503 metres in the Bay of Bengal"),
    C("Pressure rises by one atmosphere every 10 m, so about 600 times at 6,000 m (about 600 kg on each square centimetre).", "black nail ten 503 avg metal1 6000", "fact",
      [PRESS, ISRO, IITM], "For every 33 feet (10.06 meters) you go down, the pressure increases by one atmosphere."),
    C("Significant light ends at about 200 m; none is detected below 1,000 m.", "200 1000", "fact", [LIGHT, NATGEO],
      "Light may be detected as far as 1,000 meters down in the ocean, but there is rarely any significant light beyond 200 meters."),
    C("The sphere is 2,260 mm wide, 80 mm thick titanium alloy, designed for 600 bar at -3 C.", "cold ball ti phone path", "fact", [ISRO, IDN25],
      "MATSYA-6000 is a sphere of 2260mm diameter with a wall thickness of 80mm, made out of Titanium alloy (Ti6Al4V - ELI grade)"),
    C("Humans have seen less than 0.001% of the deep seafloor.", "seen open", "fact", [SEEN, SCI], "explorers have seen less than 0.001% of the deep ocean seafloor"),
    C("97% of the recorded deep dives in the study were made by the USA, Japan, New Zealand, France and Germany.", "five fivew belg change", "fact", [SCI, SEEN],
      "Ninety-seven percent of all dives we compiled have been conducted by just five countries: the United States, Japan, New Zealand, France, and Germany."),
    C("Titan imploded on 18 June 2023 on its way to the Titanic; all five on board died.", "fear tdate tgo tgone tboom tinst tube", "fact", [NTSB, NBC],
      "the submersible Titan's pressure hull failed, and the vessel imploded. All five persons on board the vessel died."),
    C("The hull was a carbon-fibre composite with anomalies and was not tested enough.", "twhy tcf tcf2 ttest trule tresc", "fact", [NTSB, NBC],
      "resulted in the construction of a carbon fiber composite pressure vessel that contained multiple anomalies and failed to meet necessary strength and durability requirements"),
    C("The layers were damaged after dive 80, the company's analysis missed it, and the hull failed on dive 88.", "t80 t80b t88", "fact", [NTSB, NBC],
      "the company was unaware that the Titan was damaged and needed to be immediately removed from service after dive 80"),
    C("ISRO made the sphere: nearly 700 weld trials, equipment upgraded from 20 mm capability, an 80 mm weld over 7,100 mm in 32 minutes, a first in India.",
      "who weld 20mm react vac 700 32 first xray", "fact", [ISRO, IDN25],
      "80mm weld thickness over 7100mm length with 32 minutes of weld duration, was carried out for the first time in the country"),
    C("The sphere was tested to 720 bar, 1.2 times the pressure at 6,000 m.", "720 720b cert", "fact", [PIB, SWA],
      "tested to bear 720 bars of pressure, which is 1.2 times more than the pressure expected at 6000 meters"),
    C("Three crew in a 2.1 m sphere at 1 atmosphere; 12 hours of work, 96 hours in an emergency; oxygen kept at 20%.", "inside sit auto air 96", "fact", [PIB, SWA, DH],
      "It is designed for operations of up to 12 hours, with an emergency endurance of up to 96 hours"),
    C("It floats unless ballast tanks are filled, has three ways to drop weights and calls the ship every 30 minutes by acoustic phone.", "float drop talk", "fact",
      [PIB, SWA], "The submersible is designed to perpetually float unless made to dive through water filling in its ballast tanks."),
    C("On 5 and 6 August 2025 Raju Ramesh (4,025 m) and Cdr Jatinder Pal Singh (Retd) (5,002 m) dived in France's Nautile; over nine hours each.",
      "prac raju singh hours arm", "fact", [IITM, NAUT, DH],
      "While Raju, who took the trip on August 5, travelled 4,025 metres below sea level, Singh's dive on August 6 reached a depth of around 5,002m."),
    C("Talks with France took two years and the team got one week's notice; in Nautile only one person sits.", "france refuse secret lie", "fact", [DH, IITM],
      "the NIOT team received only a week's notice to undertake the journey"),
    C("The aquanauts practised placing a flag with the robot arm.", "flag flag2", "fact", [NAUT, IITM], "intervention tasks using manipulators such as flag placement and sample collection"),
    C("Nodules hold nickel, copper, cobalt and manganese and start around a nucleus such as a shark tooth.", "prize whygo potato depthn metal tooth tooth2", "fact", [ISA, GEOMAR, NOD, MONGA],
      "This nucleus may consist of rock fragments, shell remains, or shark teeth."),
    C("Nodules grow only a few millimetres in a million years; large ones are millions of years old.", "grow old pause2", "fact", [GEOMAR, NODNOAA],
      "Their growth rate is only a few millimetres in a million years, so larger nodules with a size of 15 centimetres can be up to 15 million years old."),
    C("India has exploration rights over 75,000 sq km in the Central Indian Ocean Basin, with an estimated 380 million tonnes; first pioneer investor in 1987; "
      "extraction was not yet economically viable (2017).", "ours tg delhi 380 1987 notyet", "fact", [NOD, ISA, MONGA],
      "The estimated polymetallic nodule resource potential is 380 million tonnes"),
    C("Varaha collected over 100 kg of nodules in the Andaman Sea in 2024.", "varaha varaha2", "fact", [ANDA, MONGA],
      "demonstration of the collection of over 100 kg of Cobalt-rich deep-sea polymetallic nodules from a depth of 1173m in the Andaman Sea in 2024"),
    C("Matsya is named after an avatar of Vishnu.", "vishnu", "legend", [IITM], "an indigenous submersible, named after an avatar of Vishnu"),
    C("More than 900 scientists and policy experts have asked for a pause on deep-sea mining.", "pause", "fact", [MONGA, TIME, PAUSE],
      "More than 900 scientists and policy experts have recommended a pause on deep-sea mining"),
    C("Vents were found in 1977; the water passes 370 C but does not boil because of the pressure; the life there does not need sunlight.",
      "vent smoke 350 noboil bact life bactq", "fact", [VENT, NATGEO],
      "Seawater in hydrothermal vents may reach temperatures of over 700° Fahrenheit. Hot seawater in hydrothermal vents does not boil because of the extreme pressure"),
    C("On 23 January 1960 Don Walsh and Jacques Piccard reached the bottom of the Challenger Deep, the ocean's deepest point, in Trieste.", "trieste trieste2", "fact", [TRIESTE, DEPTH],
      "descended seven miles to the bottom of the Challenger Deep"),
    C("India joins a small group with crewed deep-sea craft: USA, Russia, Japan, France, China.", "club", "fact", [CLUB, IITM],
      "India joins the the elite club of nations such as USA, Russia, Japan, France and China to have such underwater vehicles"),
    C("Harbour tests were done at Kattupalli in January-February 2025; the 500 m dive waited for foam from France; the 6 km dive was planned for December 2027 "
      "(ministry secretary, August 2025).", "steps stepq delay 2027 team", "fact", [WET, DOM, DH],
      "Matsya's first dive to 500 metres is delayed by about six months as the floating foam for the human capsule is expected from France by November."),
]

K = b.keys
b.write("matsya6000", {
    "topic": "Matsya 6000: India's crewed dive to 6,000 metres, why Titan broke and the metal nodules below",
    "category": "news",
    "angle": "The December 2026 trial reached 503 m with nobody inside: what the next 5,500 m will do to a metal ball, how ISRO built one that holds, and why "
             "India wants to go there",
    "title": "6 కిలోమీటర్ల లోతులో ఇండియాకి ఏం కావాలి?! | Matsya 6000 Mission",
    "thumbnail_text": "6 కిలోమీటర్ల లోతులో|ఏం దాగుంది?!",
    "thumbnail_visual": "a small white and orange Indian submersible with a round glowing window hovering above an endless field of black metal lumps on the seabed, "
                        "a huge dark shape barely visible beyond its lamp beam, black deep-sea water",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "టైటాన్ పగిలింది|ఇది పగలదా?!", "visual": "a cracked black cylinder crumpling in dark water on one side and a shining grey titanium sphere standing whole "
                                                    "on the other, bubbles between them"},
        {"text": "సముద్రం అడుగున|ఇండియా నిధి?!", "visual": "a bright lamp beam from above lighting thousands of black metal lumps on a pale seabed, a robot arm lifting "
                                                 "one of them"}],
    "thumbnail_design": {
        "subject": "close-up photograph of a small deep-sea research submersible facing the camera, a round thick glass window glowing warm yellow in the middle of a "
                   "white and orange hull, bright lamps on top, two steel robot arms folded in front, water drops on the paint, the whole craft inside the frame "
                   "with empty space on every side, plain smooth black background with nothing else in it",
        "scene": "real wide-angle deep-sea photograph of a pale grey seabed covered with thousands of round black metal lumps, tall dark rocky chimneys pouring black "
                 "smoke in the distance, one white beam of light from above, black empty water at the upper right, cold teal tint, low camera",
        "big": [["MATSYA", "white"], [" 6000", "yellow"]], "label": "6 KM లోతులో ఏం దాగుంది?", "tag": "INDIAN OCEAN  |  2026",
        "chips": [["600x", "CRUSHING PRESSURE"], ["<0.001%", "EVER SEEN"]], "glow": [90, 200, 220],
        "photos": [{"search": "Manganese-nodule", "title_has": "Manganese-nodule", "caption": "REAL: METAL NODULE"},
                   {"search": "Expl1373 NOAA Photo Library", "title_has": "Expl1373", "caption": "REAL: BLACK SMOKER"}]},
    "description": [
        "మత్స్య సిక్స్ థౌజండ్ ఈ డిసెంబర్‌లో బంగాళాఖాతంలో అయిదు వందల మూడు మీటర్లు దిగింది, లోపల మనుషులు లేకుండా. ఆరు వేల మీటర్ల లోతులో ఏం జరుగుతుంది, టైటాన్ ఎందుకు "
        "పగిలింది, ఇస్రో చేసిన టైటానియం గోళం ఎందుకు తట్టుకుంటుంది అనేది ఈ వీడియోలో.",
        "అయిదు వేల మీటర్లు దిగిన ఇద్దరు ఇండియన్స్, హిందూ మహాసముద్రంలో ఇండియాకి హక్కు ఉన్న డెబ్బై అయిదు వేల చదరపు కిలోమీటర్లు, పది లక్షల ఏళ్ళకి కొన్ని మిల్లీమీటర్లు పెరిగే "
        "నాడ్యూల్స్, సూర్యుడు లేని చోట బతికే జీవులు: అన్నీ ఆధారాలతో.",
        "India's crewed submersible Matsya 6000 reached 503 metres without a crew in the Bay of Bengal in December 2026. This Telugu documentary explains the Samudrayaan "
        "mission: pressure at 6,000 metres, why the Titan submersible imploded (NTSB findings), ISRO's 80 mm titanium sphere, the two Indian aquanauts who dived to "
        "4,025 and 5,002 metres, polymetallic nodules in the Central Indian Ocean Basin and hydrothermal vents. Main sources: Press Information Bureau; ISRO; NTSB; "
        "NOAA; Science Advances (2025); IIT Madras Shaastra."],
    "tags": ["Matsya 6000", "Samudrayaan", "Matsya 6000 Telugu", "Deep Ocean Mission", "Titan submersible", "Titan implosion reason", "NIOT Chennai", "Polymetallic nodules",
             "Indian Ocean treasure", "Deep sea Telugu", "Hydrothermal vents", "ISRO titanium sphere", "Indian aquanauts", "Telugu documentary", "Telugu facts"],
    "chapters": ["ఆరు కిలోమీటర్ల చీకటి", "కిందికి ప్రయాణం", "టైటాన్ ఎందుకు పగిలింది?", "పగలని గోళం", "అయిదు వేల మీటర్లలో ఇద్దరు", "అడుగున ఉన్న నిధి", "తర్వాత ఏంటి?"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Matsya 6000 reaches 503 metres - ETV Bharat", ETV), ("Parliament question: Matsya-6000 - PIB", PIB), ("Personnel sphere for Samudrayaan - ISRO", ISRO),
        ("Titan investigation - NTSB", NTSB), ("Titan report - NBC News", NBC), ("All set for Ocean 6,000 - Shaastra, IIT Madras", IITM),
        ("Aquanaut hits 5,000-metre depth - Deccan Herald", DH), ("How little of the deep seafloor we have seen - Science Advances", SCI),
        ("Hydrothermal vents - NOAA", VENT), ("Manganese nodules - GEOMAR", GEOMAR), ("India's nodule rights - PIB", NOD), ("Deep-sea mining technology - Mongabay India", MONGA)]],
    "comment": "మీకు ఛాన్స్ వస్తే, మత్స్యలో ఆరు కిలోమీటర్ల లోతుకి వెళ్తారా? కామెంట్‌లో చెప్పండి.",
    "music": "warm_mystery_piano", "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["tdate"], "to": K["t80b"], "title": "టైటాన్ ఎందుకు పగిలింది? | Why Titan Imploded"},
        {"from": K["weld"], "to": K["720"], "title": "ఇస్రో 700 సార్లు ట్రై చేసింది! | ISRO's Titanium Ball"},
        {"from": K["potato"], "to": K["old"], "title": "షార్క్ పన్ను నుంచి నిధి?! | Metal Nodules"},
        {"from": K["smoke"], "to": K["bactq"], "title": "సూర్యుడు లేని చోట ప్రాణం! | Black Smokers"}],
})
