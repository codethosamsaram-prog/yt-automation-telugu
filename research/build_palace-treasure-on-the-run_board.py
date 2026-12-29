"""Builds boards/queue/palace-treasure-on-the-run.json: the owner's pick of 29 Dec 2026
("Thousands of boxes of royal treasure that kept running from a war").

The Forbidden City's treasures, 1933-1965: packed into ~20,000 crates, sent south by night under guard, London 1935,
the Nanjing store, three escape routes in 1937 (the Changsha library bombed after they left, a Swedish warehouse in
Chongqing, lorries over the mountains from Baoji), the Sichuan hiding places, the return in 1947, and the split of 1948-49
(about 3,000 crates to Taiwan, 2,221 still in Nanjing).

Strong sources opened for this script: TIME (20 Feb 1933), Durham University's "Journey of a Century" (the Palace Museum's own
photographs and captions), China Daily on english.shanghai.gov.cn (Shanghai History Museum exhibition, 2024), Hunan University
(hnu.edu.cn). Second sources: Sixth Tone (Huang Wei's series, 2020), the Palace Museum's own page (intl.dpm.org.cn), the Bowers
Museum, China Daily, People's Daily, Global Times, Literary Review. The National Palace Museum's own sites (npm.gov.tw,
theme.npm.edu.tw), the SCMP and archive.org could not be reached from this session, so nothing is cited from them.
Run: python3.13 research/build_palace-treasure-on-the-run_board.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, doc, geomap, split  # noqa: E402

SLUG = "palace-treasure-on-the-run"

TIME33 = "https://time.com/archive/6863201/art-forbidden-city/"
DUR = "https://stories.durham.ac.uk/journey-of-a-century/"
SH = "https://english.shanghai.gov.cn/en-ArtExhibitions/20240105/2aabda77acd34dd0b5e3102d75f3fcdd.html"
HNU = "https://www-en.hnu.edu.cn/info/1041/4540.htm"
SIX1 = "https://www.sixthtone.com/news/1006218"
SIX3 = "https://www.sixthtone.com/news/1006387"
DPM = "https://intl.dpm.org.cn/about_us/126.html"
BOW = "https://bowers.org/index.php/collection/collections-blog/the-crate-escape-protecting-china-s-cultural-patrimony-from-imperial-japan"
CDE = "https://govt.chinadaily.com.cn/s/202512/16/WS6941322c498e23165e06bce1/collection-evacuation-safeguards-cultural-heritage-of-the-palace-museum.html"
CD25 = "https://global.chinadaily.com.cn/a/202510/01/WS68dc6f6ca310f735438b33d8.html"
CDW2 = "https://global.chinadaily.com.cn/a/202106/17/WS60ca8f82a31024ad0bac9921_2.html"
CDW3 = "https://global.chinadaily.com.cn/a/202106/17/WS60ca8f82a31024ad0bac9921_3.html"
PEO = "https://en.people.cn/n3/2023/0614/c90000-20031296.html"
GT = "https://www.globaltimes.cn/page/202510/1345284.shtml"
CDHNU = "https://govt.chinadaily.com.cn/s/202509/24/WS68f63330498e3685503366a1/hunan-university-preserves-legacy-of-wartime-history.html"
LITREV = "https://literaryreview.co.uk/operation-hanging-scroll"
CDG = "https://global.chinadaily.com.cn/a/202601/10/WS6961d509a310d6866eb330db_3.html"

# real photos, all opened on Commons (category pages + the files themselves) on 29 Dec 2026
P_CRATES = "File:National Palace Treasure Crates 1930s.jpg"            # lorries with crates, Sichuan-Shaanxi road, before 1940
P_NJ1 = "File:19360415 in Nanjing,01.jpg"                              # officials at the Nanjing depository, 1936
P_NJ3 = "File:19360415 in Nanjing,03.jpg"                              # the depository under construction, 1936
P_NJ = "File:1936 in Nanjing,20251227.jpg"                             # the finished Nanjing depository
P_CAVE = "File:Members of the Joint Administration at the newly constructed cave storage.jpg"   # Taiwan, cave store
P_CAVE2 = "File:北溝故宮文物典藏山洞.jpg"                                   # Beigou cave store entrance today
P_BEIGOU = "File:The cultural relics are displayed in the exhibition gallery in Beigou.jpg"
P_GATE = "File:Meridian Gate (Forbidden City) 2015 December.jpg"
P_GATE_SNOW = "File:Meridian Gate in snow (20220213153145).jpg"
P_WALL_SNOW = "File:Forbidden City in snow.jpg"
P_GATE_OLD = "File:Meridian Gate Beijing Pre 1900.jpg"
P_GATE84 = "File:Gugong Wumen September 1984.jpg"
P_NPM = "File:National Palace Museum, Taipei, Taiwan 2023.jpg"
P_NPM2 = "File:National Palace Museum 2026 6K.jpg"
P_CABBAGE = "File:Jade cabbage, Qing dynasty.jpg"
P_DRUMHALL = "File:Inside the Palace of Tranquil Longevity (Stone Drum Exhibition Hall) of the Palace Museum, 2017-05-21.jpg"
P_LESHAN = "File:Leshan-Giant-Buddha and Min-River.jpg"
P_LESHAN2 = "File:China - Leshan 16 - river view (135958537).jpg"
P_EMEI = "File:China - Emei Shan 1 - lush misty forest (135959880).jpg"
P_EMEI2 = "File:China - Emei Shan 9 - misty mountains (135961844).jpg"
P_GORGE = "File:Cliffs and a boat on the Yangtze river.jpg"
P_WUGORGE = "File:Wu Gorge on Yangtze.jpg"
P_GORGE04 = "File:Upstream on the Yangtze Gorge about 2004 before the dam.jpg"
P_BUND = "File:Shanghai Bund seen from the French Concession.jpg"
P_BUND35 = "File:Shanghai. The Bund, circa 1935.jpg"
P_SUFFOLK = "File:HMS Suffolk anchored in the Whampoa River off Shanghai, China, with the French armoured cruiser Waldeck Rousseau in the background 1930. (49613473203).jpg"
P_SUFFOLK2 = "File:HMS Suffolk (55).jpg"
P_HARBOR = "File:Shanghai Harbor 1937.jpg"

BEIJING, SHANGHAI, NANJING = [116.40, 39.91], [121.47, 31.23], [118.80, 32.06]
CHANGSHA, CHONGQING, LESHAN = [112.94, 28.23], [106.55, 29.56], [103.76, 29.55]
EMEI, BAOJI, HANZHONG, TAIPEI = [103.48, 29.60], [107.24, 34.36], [107.02, 33.07], [121.56, 25.04]

b = Board(avoid="English text, signs, flags, modern cars, phones, plastic, cartoon, gore, blood, explosions, magic glow, "
                "light beams, close-up faces, Buddha statues, anime look")
STAFF = "1930s Chinese museum staff in long dark cotton gowns and felt hats, seen from behind and far away (a role, never a portrait)"
PORTERS = "1930s Chinese porters in padded cotton jackets, seen from behind and far away"
PALACE = ("the Forbidden City in Beijing in the 1930s: a vast stone-paved courtyard, red walls, yellow glazed roof tiles, "
          "carved white marble balustrades")
FILM = "slightly faded warm film look, soft grain, natural colours, realistic documentary photograph"
NIGHT = "dark winter night, lantern light, deep shadows"
b.look(people="no people visible", setting=PALACE, weather="cold dry winter air", light="low winter evening light", grade=FILM,
       search=P_GATE)

CRATE = "stacks of plain wooden crates with iron corner bands and paper seal strips"

# ---------------------------------------------------------------- 0: the night
b.beat("night", "ఒక రాత్రంతా... ఒక రాజభవనం గుమ్మం నుంచి, వేల చెక్క పెట్టెలు బయటకు వెళ్ళాయి.",
       "Oka raathranthaa... oka raajabhavanam gummam nunchi, vela chekka pettelu bayataku vellaayi.", 0,
       [b.ai(f"{CRATE} piled on wooden carts in a huge dark palace courtyard", "the carts waiting at night before the great gate",
             "frost on the stones, a row of paper lanterns, cart wheels, rope", "low wide shot, 24 mm lens", label="1933",
             clip=("paper lanterns sway a little in the wind above crates stacked on wooden carts in a dark courtyard",
                   "the lantern light flickers softly over the crate lids, thin frost glitters on the stones",
                   "a slow push in towards the carts, the light stays steady to the end",
                   "slow push in", "only the lantern flames and their light move; carts and crates stay still",
                   "wind, a lantern creaking"), hero=True, frm="still", light=NIGHT)], search=P_GATE_SNOW)
b.beat("law", "ఆ రాత్రి ఎనిమిదికి, స్టేషన్ దాకా ఉన్న రోడ్డు మొత్తం మార్షల్ లా కిందకి వెళ్ళింది.",
       "Aa raathri enimidhiki, station dhaakaa unna roddu mottham martial law kindhaki vellindhi.", 0,
       scene=doc("Journey to the South: How China Saved Its Most Precious Artifacts", SIX1, "MARTIAL LAW",
                 ["At 8 that night, the road from Tiananmen Square through the Great Qing Gate to Zhengyangmen West Train "
                  "Station was put under martial law."],
                 "At 8 that night, the road from Tiananmen Square through the Great Qing Gate to Zhengyangmen West Train "
                 "Station was put under martial law.",
                 style="news", outlet="Sixth Tone", date="2 Oct 2020"), search=P_GATE_OLD)
b.beat("time33", "అప్పటి టైమ్ మేగజైన్ రాసింది, ఆ ఒక్క రాత్రే మూడు వేల పెట్టెలు వెళ్ళాయని.",
       "Appati Time magazine raasindhi, aa okka raathre moodu vela pettelu vellaayani.", 0,
       [b.photo(P_GATE84), b.ai(f"{CRATE} piled high on a long line of handcarts in a dark street", "the line of carts stretching away",
                                 "lanterns on poles, frost, rope", "high wide shot, 28 mm lens", setting="a wide old Beijing street of the 1930s",
                                 light=NIGHT, cue="మూడు")])
b.beat("mogul", "అదే మేగజైన్, అంత పెద్ద ఖజానా... మన మొఘల్ సామ్రాజ్యం తర్వాత, ప్రపంచం చూడలేదని రాసింది.",
       "Adhe magazine, antha pedhdha khajaanaa... mana Mughal saamraajyam tharvaatha, prapancham chuudaledhani raasindhi.", 0,
       [b.photo(P_CABBAGE)])
b.beat("humble", "నమ్మడం కష్టమే... రండి, ఈ ప్రయాణాన్ని మీతో కలిసి నేనూ ఒక్కో అడుగు వెంబడిస్తాను.",
       "Nammadam kashtame... randi, ee prayaanaanni meetho kalisi nenuu okko adugu vembadisthaanu.", 0,
       [b.photo(P_GATE_SNOW), b.photo(P_WALL_SNOW)])
b.beat("whatin", "వాటిలో ఉన్నది డబ్బు కాదు. వందల ఏళ్ళ నాటి పెయింటింగ్స్, పింగాణీ, కంచు పాత్రలు.",
       "Vaatilo unnadhi dabbu kaadhu. Vandhala ella naati paintings, pingaani, kanchu paathralu.", 0,
       [b.ai("an old Chinese porcelain vase and a bronze ritual vessel resting on cotton inside an open wooden crate",
             "the crate lid just lifted", "cotton padding, straw, a folded paper list, iron corner bands",
             "tight close-up, 85 mm lens", light="one warm oil lamp, deep shadows", label="NOT GOLD", te="బంగారం కాదు"),
        b.photo(P_DRUMHALL, cue="కంచు")])
b.beat("decade", "అది మొదలు మాత్రమే. ఆ పెట్టెలు పదేళ్ళకు పైగా, ఒక్క చోట ఆగకుండా పరిగెడుతూనే ఉన్నాయి.",
       "Adhi modhalu maathrame. Aa pettelu padhellaku paigaa, okka chota aagakundaa parigeduthune unnaayi.", 0,
       [b.photo(P_CRATES), b.film("old steam train", P_HARBOR)])
b.beat("ways", "రైళ్ళలో, చిన్న పడవల్లో, లారీల్లో. మంచు కొండల మీదుగా, నదుల మీదుగా.",
       "Raillalo, chinna padavallo, laareello. Manchu kondala meedhugaa, nadhula meedhugaa.", 0,
       scene=geomap([(BEIJING, "BEIJING", 0.3), (SHANGHAI, "SHANGHAI", 0.9), (NANJING, "NANJING", 1.5), (LESHAN, "SICHUAN", 2.4),
                     (TAIPEI, "TAIWAN", 3.2)], [(BEIJING, SHANGHAI, 0.6), (NANJING, LESHAN, 2.0)]), search=P_GORGE)
b.beat("bombs", "వెనకాలే బాంబులు. ముందు తెలియని దారి. ఆగితే, అంతా అయిపోతుంది.", "Venakaale baambulu. Mundhu theliyani dhaari. Aagithe, anthaa ayipothundhi.", 0,
       [b.ai("a dark winding mountain road at dusk with distant smoke rising over the hills behind it", "the empty road ahead",
             "mud, rocks, a broken wooden bridge rail", "wide shot, 28 mm lens",
             setting="a muddy mountain road in western China in the 1930s, steep green slopes, low clouds",
             weather="damp mist", light="grey dusk light")])
b.beat("question", "ఆ పెట్టెలు చివరికి ఎక్కడ ఆగాయి? ఎన్ని మిగిలాయి? వాటిని ఎవరు కాపాడారు?", "Aa pettelu chivariki ekkada aagaayi? Enni migilaayi? Vaatini evaru kaapaadaaru?", 0,
       [b.photo(P_NPM2), b.photo(P_NJ)])
b.beat("promise", "ఆ లెక్క తెలిస్తే, మీరు నమ్మలేరు. అది చివర్లో చెప్తాను.",
       "Aa lekka thelisthe, meeru nammaleru. Adhi chivarlo chepthaanu.", 0,
       [b.ai(f"{CRATE} in a long dim warehouse, one crate in front with its lid half open", "dust floating over the crates",
             "paper seal strips, chalk numbers on the wood", "slow tracking view, 50 mm lens",
             setting="a 1930s brick warehouse with wooden roof beams", light="one hanging bulb, deep shadows")])

# ---------------------------------------------------------------- 1: the enemy at the door
b.look(people="no people visible", setting=PALACE)
b.beat("china", "ఈ కథ మొదలైంది చైనాలో. బీజింగ్ నగరం మధ్యలో, ఫర్బిడెన్ సిటీ అనే రాజభవనంలో.",
       "Ee katha modhalaindhi Chainaalo. Beijing nagaram madhyalo, Forbidden City ane raajabhavanamlo.", 1,
       [b.photo(P_GATE), b.film("beijing forbidden city", P_GATE84)])
b.beat("emperors", "ఒకప్పుడు అక్కడ చక్రవర్తులు ఉండేవాళ్ళు. సామాన్యులు లోపలికి అడుగు పెట్టడానికే లేదు.",
       "Okappudu akkada chakravarthulu undevaallu. Saamaanyulu lopaliki adugu pettadaanike ledhu.", 1,
       [b.ai("an empty imperial throne hall with a carved golden throne on a raised platform", "dust in the still air",
             "red lacquered pillars, gold dragons, a closed door", "wide shot, 24 mm lens",
             setting="an old imperial Chinese throne hall: red lacquered pillars, painted beams, a raised carved platform",
             light="soft daylight through paper windows")])
b.beat("museum", "రాజులు పోయాక, ఆ భవనం ఒక మ్యూజియం అయ్యింది. పేరు, ప్యాలెస్ మ్యూజియం.",
       "Raajulu poyaaka, aa bhavanam oka museum ayyindhi. Peru, Palace Museum.", 1,
       [b.photo(P_GATE_OLD), b.photo(P_DRUMHALL, cue="మ్యూజియం")])
b.beat("count", "లోపల దాదాపు పద్దెనిమిది లక్షల వస్తువులు. అంటే రోజుకు వెయ్యి చూసినా, ఐదేళ్ళు పడుతుంది.",
       "Lopala dhaadhaapu padhdhenimidhi lakshala vasthuvulu. Ante rojuku veyyi chuusinaa, aidhellu padathundhi.", 1,
       scene=check("THE PALACE MUSEUM, 1925", ("18 లక్షల వస్తువులు", True, 0.8), ("రోజుకు వెయ్యి", True, 2.2),
                   ("ఐదేళ్ళు", True, 3.6)), search=P_GATE, callout="18 LAKH", callout_sub="వస్తువులు")
b.beat("war", "కానీ బయట, ఒక పెద్ద యుద్ధం మెల్లగా దగ్గర పడుతోంది.", "Kaani bayata, oka pedhdha yudhdham mellagaa dhaggara paduthondhi.", 1,
       [b.ai("dark storm clouds gathering over the yellow roofs of a vast palace", "the first wind before the storm",
             "roof dragons, crows in the sky", "wide shot, 24 mm lens", weather="heavy grey storm clouds",
             light="flat grey light")])
b.beat("1931", "పంతొమ్మిది వందల ముప్పై ఒకటిలో, జపాన్ సైన్యం చైనా ఈశాన్య భాగాన్ని ఆక్రమించింది.",
       "Panthommidhi vandhala muppai okatilo, Japan sainyam Chainaa eeshaanya bhaagaanni aakraminchindhi.", 1,
       scene=geomap([([123.43, 41.80], "MANCHURIA", 0.3), (BEIJING, "BEIJING", 1.8)], [([123.43, 41.80], BEIJING, 2.6)]),
       search=P_GATE)
b.beat("closer", "రెండేళ్ళలోపే శత్రువు, బీజింగ్‌కి చాలా దగ్గరకి వచ్చేశాడు.",
       "Rendellalope shathruvu, Beijing ki chaalaa dhaggaraki vachcheshaadu.", 1,
       [b.ai("a row of military trucks on a frozen dirt road far away, seen from a hill", "dust rising behind them",
             "bare winter trees, a distant stone wall", "high wide shot, 50 mm lens",
             setting="a cold north China plain in winter with a distant mountain wall", weather="dry cold haze",
             light="pale winter sun", label="THE ENEMY", te="శత్రువు")])
b.beat("sweat", "మ్యూజియం పెద్దలకి ముచ్చెమటలు పట్టాయి. యుద్ధంలో ఈ భవనం తగలబడితే?",
       "Museum pedhdhalaki muchchematalu pattaayi. Yudhdhamlo ee bhavanam thagalabadithe?", 1,
       [b.ai("two men in long dark gowns standing at a window of a dim office looking out at palace roofs", "silhouettes against the window",
             "papers on a desk, an inkstone, a lamp", "medium shot from behind, 35 mm lens", people=STAFF,
             setting="a 1930s office inside an old Chinese palace hall: wooden desk, paper windows", light="cold window light")])
b.beat("onebomb", "ఒక్క బాంబు చాలు. వందల ఏళ్ళ చరిత్ర... బూడిదైపోతుంది.",
       "Okka baambu chaalu. Vandhala ella charithra... boodidhaipothundhi.", 1,
       [b.photo(P_WALL_SNOW), b.ai("old scroll paintings rolled and stacked on wooden shelves in a dark storeroom",
                                    "dust settling on the scrolls", "silk wrappers, ivory rollers, paper labels",
                                    "tight close-up, 85 mm lens", setting="a dark old palace storeroom with wooden shelves",
                                    light="one warm oil lamp, deep shadows", cue="చరిత్ర")])
b.beat("decide", "అప్పుడు ఒక పెద్ద నిర్ణయం తీసుకున్నారు. ముఖ్యమైన వస్తువుల్ని, దక్షిణానికి తరలించాలి.",
       "Appudu oka pedhdha nirnayam theesukunnaaru. Mukhyamaina vasthuvulni, dhakshinaaniki tharalinchaali.", 1,
       [b.ai("a long wooden table with an open ledger and a brush pen beside a stack of empty crates",
             "a hand writing a list in the ledger", "an inkstone, a seal, paper labels", "high three-quarter angle, 28 mm lens",
             people="one hand of a 1930s Chinese clerk in a dark cotton sleeve, no face visible",
             setting="a 1930s office inside an old Chinese palace hall", light="warm lamp light")])
b.beat("fears", "కానీ అందరూ ఒప్పుకోలేదు. దారిలో పగిలిపోతే? ఎవరైనా అమ్మేస్తే? పోగొట్టుకుంటే?",
       "Kaani andharuu oppukoledhu. Dhaarilo pagilipothe? Evaraina ammesthe? Pogottukunte?", 1,
       scene=check("THE FEARS", ("పగిలిపోతే?", False, 1.0), ("అమ్మేస్తే?", False, 1.8), ("పోగొట్టుకుంటే?", False, 2.6)),
       search=P_GATE)
b.beat("antiques", "దేశం కోసం ప్రాణాలు ఇస్తుంటే, పాత సామాన్ల కోసం ఇంత హడావుడా అని... కొందరు నిలదీశారు.",
       "Dhesham kosam praanaalu isthunte, paatha saamaanla kosam intha hadaavudaa ani... kondharu niladheeshaaru.", 1,
       [b.ai("an old printed newspaper page lying on a wooden table beside a cup of tea", "steam rising from the tea",
             "Chinese newsprint with unreadable columns, a pair of spectacles", "tight close-up, 85 mm lens",
             setting="a 1930s Beijing tea house table", light="soft window light")])
b.beat("packing", "అయినా పని ఆగలేదు. పెట్టెలు సర్దడం మొదలైంది.", "Ayinaa pani aagaledhu. Pettelu sardhadam modhalaindhi.", 1,
       [b.ai(f"{CRATE} lined up open in a long palace side hall", "workers bending over the open crates",
             "straw, cotton bales, rope coils, hammers", "wide shot, 24 mm lens", people=PORTERS,
             setting="a long side hall of an old Chinese palace with red pillars", light="soft daylight through paper windows",
             clip=("workers in padded jackets bend over open crates in a long hall, seen from far behind",
                   "dust drifts slowly in the daylight from the paper windows", "a slow push along the row of crates, light steady",
                   "slow dolly forward", "only dust, cloth and the workers' arms move a little; the hall stays the same",
                   "soft hammering, rustling straw"), frm="still")])
b.beat("noeasy", "సర్దడం అంటే మామూలు విషయం కాదు. ఒక్క పగులు వచ్చినా, అది మళ్ళీ అతకదు.",
       "Sardhadam ante maamuulu vishayam kaadhu. Okka pagulu vachchinaa, adhi malli athakadhu.", 1,
       [b.ai("a pale celadon porcelain bowl held in two hands above a crate", "the bowl lowered onto cotton",
             "cotton wadding, straw, the bowl's crackle glaze", "tight close-up, 85 mm lens",
             people="two hands of a 1930s museum worker in dark cotton sleeves, no face visible",
             setting="inside a palace side hall, a crate on a wooden bench", light="soft daylight through paper windows")])
b.beat("wetpaper", "ముందు తడి కాగితంతో వస్తువుని చుట్టారు. అది ఎండి, ఆ వస్తువు ఆకారంలోనే గట్టిపడుతుంది.",
       "Mundhu thadi kaagithamtho vasthuvuni chuttaaru. Adhi endi, aa vasthuvu aakaaramlone gattipaduthundhi.", 1,
       [b.ai("a small bronze vessel being wrapped in layers of wet brown paper", "fingers pressing the damp paper to its shape",
             "a water bowl, a stack of paper, the bronze's green patina", "tight close-up, 85 mm lens",
             people="two hands of a 1930s museum worker, no face visible", setting="a wooden work bench in a palace hall",
             light="warm lamp light", label="WET PAPER", te="తడి కాగితం")])
b.beat("rope", "తర్వాత జనపనార తాళ్ళు, దూది, వరి గడ్డి. పింగాణీ ప్లేట్ల అంచులకి దూది పెట్టారు.",
       "Tharvaatha janapanaara thaallu, dhoodhi, vari gaddi. Pingaani pletla anchulaki dhoodhi pettaaru.", 1,
       [b.ai("a stack of porcelain plates tied with hemp rope, their edges wrapped in cotton, lying in rice straw",
             "the stack set into the straw bed", "hemp rope knots, white cotton, golden straw", "high three-quarter angle, 28 mm lens",
             setting="inside an open wooden crate on a palace hall floor", light="soft daylight"),
        b.photo(P_CRATES, cue="వరి")])
b.beat("oilpaper", "పెయింటింగ్స్‌కి నీళ్ళు తగలకుండా, నూనె కాగితంలో చుట్టారు.",
       "Paintings ki neellu thagalakundaa, noone kaagithamlo chuttaaru.", 1,
       [b.ai("a rolled silk scroll painting being wrapped in shiny brown oiled paper", "the paper folded over the scroll end",
             "the scroll's ivory roller, a string tie", "tight close-up, 85 mm lens",
             people="two hands of a 1930s museum worker, no face visible", setting="a wooden table in a palace hall",
             light="warm lamp light")])
b.beat("twolists", "ప్రతీ పెట్టెలో ఏముందో, రెండు లిస్టులు రాశారు. ఒకటి పెట్టె లోపల, ఇంకోటి పుస్తకంలో.",
       "Prathee pettelo emundho, rendu listulu raashaaru. Okati pette lopala, inkoti pusthakamlo.", 1,
       [b.ai("a handwritten Chinese list on thin paper lying on top of the packed objects in an open crate",
             "a second copy of the list in an open ledger beside it", "brush calligraphy, a red seal, an inkstone",
             "high top-down shot, 35 mm lens", setting="a wooden bench in a palace hall", light="warm lamp light",
             cue="పుస్తకంలో")])
b.beat("fort", "ఒక్క మాటలో చెప్పాలంటే, ఒక్కో పెట్టె ఒక చిన్న కోట.", "Okka maatalo cheppaalante, okko pette oka chinna kota.", 1,
       scene=check("ONE CRATE", ("తడి కాగితం", True, 0.4), ("జనపనార తాళ్ళు", True, 1.0), ("దూది", True, 1.6),
                   ("వరి గడ్డి", True, 2.2)), search=P_CRATES)
b.beat("13427", "మ్యూజియం సొంత పెట్టెలే పదమూడు వేల నాలుగొందలకు పైగా. ఇంకో ఆరు వేలు, బీజింగ్‌లోని వేరే చోట్ల నుంచి.",
       "Museum sontha pettele padhamoodu vela naalugondhalaku paigaa. Inko aaru velu, Beijing loni vere chotla nunchi.", 1,
       [b.ai(f"{CRATE} piled high in rows across a huge palace courtyard", "the rows stretching to the far gate",
             "chalk numbers on the crates, carts, ropes", "high wide shot, 24 mm lens", light="pale winter morning light"),
        b.photo(P_GATE84)], callout="13,427", callout_sub="పెట్టెలు")
b.beat("20000", "అంటే మొత్తం దాదాపు ఇరవై వేల పెట్టెలు. ఒక్కోటి, ఒక పెద్ద ట్రంకు పెట్టె సైజు.",
       "Ante mottham dhaadhaapu iravai vela pettelu. Okkoti, oka pedhdha tranku pette size.", 1,
       [b.photo(P_CRATES), b.ai("one plain wooden crate with iron corner bands standing beside an old leather trunk of the same size",
                                 "the two side by side on a stone floor", "paper seal strips, chalk numbers",
                                 "medium shot, 50 mm lens", setting="a stone-floored hall", light="soft daylight",
                                 label="20,000 CRATES", te="ఇరవై వేల పెట్టెలు", cue="ట్రంకు")])

# ---------------------------------------------------------------- 2: south, to Shanghai, London and Nanjing
b.beat("feb33", "పంతొమ్మిది వందల ముప్పై మూడు, ఫిబ్రవరి. ఒక గడ్డకట్టే రాత్రి, మొదటి విడత పెట్టెలు బయలుదేరాయి.",
       "Panthommidhi vandhala muppai moodu, February. Oka gaddakatte raathri, modhati vidatha pettelu bayaludheraayi.", 2,
       [b.photo(P_GATE_SNOW), b.photo(P_GATE, cue="మొదటి")])
b.beat("yard", "మ్యూజియం ముందు ఉన్న పెద్ద ప్రాంగణం, పెట్టెలతో, బళ్ళతో, మనుషులతో నిండిపోయింది.",
       "Museum mundhu unna pedhdha praanganam, pettelatho, ballatho, manushulatho nindipoyindhi.", 2,
       [b.ai(f"{CRATE} being loaded onto wooden handcarts in a huge stone courtyard before a great hall gate",
             "porters pulling the loaded carts", "cart wheels, ropes, frost", "high wide shot, 24 mm lens", people=PORTERS,
             light="pale winter morning light")])
b.beat("carts", "చిరిగిన దూది చొక్కాల కూలీలు, కీచుమనే బళ్ళని రాత్రంతా లాగారు.",
       "Chirigina dhoodhi chokkaala kooleelu, keechumane ballani raathranthaa laagaaru.", 2,
       [b.ai("a line of wooden handcarts piled with crates rolling down a dark city road", "porters leaning into the cart ropes",
             "creaking wooden wheels, lanterns hung on poles", "low wide shot from behind, 28 mm lens", people=PORTERS,
             setting="a wide old Beijing street of the 1930s beside a high red city wall", light=NIGHT,
             clip=("a line of loaded handcarts stands on a dark road, lanterns hanging from poles",
                   "the lantern light flickers on the crates, breath rises as mist in the cold air",
                   "the camera drifts slowly closer, the light stays steady to the end", "slow drift forward",
                   "only the lantern light and the breath mist move", "creaking wood, footsteps"), frm="still")])
b.beat("train", "స్టేషన్‌లో పెట్టెల్ని, రైలు బోగీల్లోకి ఎక్కించారు.",
       "Station lo pettelni, railu boggeelloki ekkinchaaru.", 2,
       [b.ai("an old steam locomotive and closed wooden freight wagons standing at a dark station platform",
             "steam drifting along the platform", "crates stacked by the wagon doors, lanterns", "low wide shot, 24 mm lens",
             setting="a 1930s railway station platform in north China", light=NIGHT,
             clip=("an old steam locomotive stands at a dark platform beside closed freight wagons",
                   "white steam drifts slowly along the platform under the lanterns",
                   "the steam keeps drifting, the light stays steady to the end", "locked-off camera",
                   "the train does not move; only steam and lamp light move", "hissing steam"), frm="still"),
        b.film("steam train", P_HARBOR)])
b.beat("detour", "రైలు నేరుగా వెళ్ళలేదు. జాగ్రత్త కోసం, చుట్టు దారుల్లో తిరిగి తిరిగి వెళ్ళింది.",
       "Railu neruga vellaledhu. Jaagraththa kosam, chuttu dhaarullo thirigi thirigi vellindhi.", 2,
       [b.film("train countryside", P_CRATES)])
b.beat("shanghai", "ఐదు విడతలు. మే నెల కల్లా, ఆఖరి పెట్టె కూడా షాంఘై చేరింది.",
       "Aidhu vidathalu. May nela kallaa, aakhari pette kuudaa Shanghai cherindhi.", 2,
       scene=geomap([(BEIJING, "BEIJING", 0.3), (SHANGHAI, "SHANGHAI", 2.2)], [(BEIJING, SHANGHAI, 1.2)]), search=P_BUND)
b.beat("warehouse", "అక్కడ ఒక విదేశీ ప్రాంతంలోని గోదాముల్లో దాచారు.", "Akkada oka vidheshee praanthamloni godhaamullo dhaachaaru.", 2,
       [b.photo(P_BUND), b.photo(P_BUND35)])
b.beat("90vols", "అక్కడా పని ఆపలేదు. తొంభైకి పైగా పుస్తకాల్లో, ఆ వస్తువుల వివరాలు రాశారు.",
       "Akkadaa pani aapaledhu. Thombhaiki paigaa pusthakaallo, aa vasthuvula vivaraalu raashaaru.", 2,
       [b.ai("a desk piled with thick hand-bound ledgers beside stacked crates in a dim warehouse", "a lamp lit over the open ledger",
             "brush pens, an inkstone, ledgers tied with string", "medium shot, 35 mm lens",
             setting="a 1930s Shanghai brick warehouse with wooden beams", light="one warm lamp, deep shadows",
             label="90 VOLUMES", te="తొంభై పుస్తకాలు")])
b.beat("london", "ఇంతలో ఒక వింత ఆఫర్ వచ్చింది. లండన్‌లో, ఒక పెద్ద ఎగ్జిబిషన్.",
       "Inthalo oka vintha offer vachchindhi. London lo, oka pedhdha egzibishan.", 2,
       [b.photo(P_HARBOR), b.film("london river thames", P_BUND)])
b.beat("735", "పారిపోతున్న ఖజానాలోంచే, ఏడు వందల ముప్పై ఐదు వస్తువులు సముద్రం దాటాయి.",
       "Paaripothunna khajaanaalonche, edu vandhala muppai aidhu vasthuvulu samudhram dhaataayi.", 2,
       [b.ai("rows of Chinese porcelain and bronzes in glass cases in a grand old European gallery with a skylight",
             "visitors' shadows on the floor", "glass cases, a high skylight, stone walls", "wide shot, 24 mm lens",
             setting="a grand 1930s London art gallery hall with a glass skylight", light="soft grey skylight light")],
       callout="735", callout_sub="వస్తువులు లండన్‌కి")
b.beat("suffolk", "బ్రిటన్ నేవీ, తన యుద్ధ నౌకనే పంపింది. పేరు, హెచ్ ఎమ్ ఎస్ సఫోక్.",
       "Britain navy, thana yudhdha naukane pampindhi. Peru, H M S Suffolk.", 2,
       [b.photo(P_SUFFOLK), b.photo(P_SUFFOLK2, cue="సఫోక్")])
b.beat("48days", "తొంభై మూడు పెట్టెలు. నలభై ఎనిమిది రోజులు. పది వేల నాటికల్ మైళ్ళకు పైగా.",
       "Thombhai moodu pettelu. Nalabhai enimidhi rojulu. Padhi vela nautical maillaku paigaa.", 2,
       scene=check("HMS SUFFOLK, 1935", ("93 పెట్టెలు", True, 0.6), ("48 రోజులు", True, 1.6), ("10,000+ మైళ్ళు", True, 2.8)),
       search=P_SUFFOLK)
b.beat("first", "చైనా బయట, అంత పెద్ద చైనా ఎగ్జిబిషన్ జరగడం అదే మొదటిసారి.",
       "Chainaa bayata, antha pedhdha Chainaa egzibishan jaragadam adhe modhatisaari.", 2,
       [b.ai("a carved Chinese jade piece on a velvet stand in a glass case, a crowd blurred in the background",
             "the case lit from above", "velvet, glass, a small blank card", "tight close-up, 85 mm lens",
             setting="a grand 1930s London art gallery hall", light="soft grey skylight light")])
b.beat("nanjing", "తిరిగొచ్చాక, నాన్జింగ్‌లో ఇంకో ఎగ్జిబిషన్ పెట్టారు. అదే నాన్జింగ్‌లో, వాటి కోసమే కొత్త గోదాము కట్టారు.",
       "Thirigochchaaka, Nanjing lo inko egzibishan pettaaru. Adhe Nanjing lo, vaati kosame kotha godhaamu kattaaru.", 2,
       [b.photo(P_NJ3), b.photo(P_NJ, cue="గోదాము")])
b.beat("second", "చైనాలో అలా కట్టిన మ్యూజియం స్టోర్లలో, అది రెండోది మాత్రమే.",
       "Chainaalo alaa kattina museum storlalo, adhi rendodhi maathrame.", 2,
       [b.photo(P_NJ1)])
b.beat("relief", "ఆ ఏడాది చివర్లో, పెట్టెలన్నీ అక్కడికి చేరాయి. హమ్మయ్య అనుకున్నారు.",
       "Aa edaadhi chivarlo, pettelannee akkadiki cheraayi. Hammayya anukunnaaru.", 2,
       [b.photo(P_NJ), b.ai(f"{CRATE} neatly stacked in a long clean concrete storeroom", "a man in a gown walking away between the rows",
                             "numbered crates, a swept floor, high windows", "slow tracking view, 50 mm lens", people=STAFF,
                             setting="a new 1936 concrete museum storeroom with high windows", light="soft daylight")])
b.beat("reverse", "కానీ కథ అడ్డం తిరిగింది. ఆ ప్రశాంతత, ఏడాది కూడా నిలవలేదు.",
       "Kaani katha addam thirigindhi. Aa prashaanthatha, edaadhi kuudaa nilavaledhu.", 2,
       [b.ai("a sky full of dark storm clouds over a river city at dusk", "the clouds rolling in", "old rooftops, a river, a pagoda",
             "wide shot, 24 mm lens", setting="a Chinese river city of the 1930s with tiled roofs", weather="heavy storm clouds",
             light="grey dusk light")], reveal=True)

# ---------------------------------------------------------------- 3: three roads
b.beat("1937", "పంతొమ్మిది వందల ముప్పై ఏడులో, జపాన్ పూర్తి స్థాయి యుద్ధం మొదలుపెట్టింది.",
       "Panthommidhi vandhala muppai edulo, Japan poorthi sthaayi yudhdham modhalupettindhi.", 3,
       [b.photo(P_HARBOR), b.ai("old warplanes flying in a row high over a river city, seen from far below as small dark shapes",
                                 "the planes crossing the grey sky", "smoke far away on the horizon, rooftops",
                                 "low wide shot, 24 mm lens", setting="a Chinese river city of the 1930s",
                                 weather="grey overcast", light="flat grey light", cue="యుద్ధం")])
b.beat("shanghaifall", "షాంఘై మీద దాడి మొదలైంది. నాన్జింగ్, అక్కడికి మూడొందల కిలోమీటర్ల దూరమే.",
       "Shanghai meedha dhaadi modhalaindhi. Nanjing, akkadiki moodondhala kilometerla dhooramme.", 3,
       scene=geomap([(SHANGHAI, "SHANGHAI", 0.3), (NANJING, "NANJING", 1.6)], [(SHANGHAI, NANJING, 1.0)]), search=P_HARBOR)
b.beat("again", "పెట్టెలు మళ్ళీ రోడ్డెక్కాల్సి వచ్చింది. ఈసారి, మూడు వేర్వేరు దారుల్లో.",
       "Pettelu malli roddekkaalsi vachchindhi. Eesaari, moodu vervveru dhaarullo.", 3,
       [b.photo(P_NJ), b.photo(P_CRATES, cue="మూడు")])
b.beat("routes", "ఒక దారి దక్షిణానికి. ఒకటి యాంగ్సీ నది మీదుగా పడమరకి. ఇంకోటి రైలులో ఉత్తరానికి.",
       "Oka dhaari dhakshinaaniki. Okati Yangtze nadhi meedhugaa padamaraki. Inkoti railulo uththaraaniki.", 3,
       scene=geomap([(NANJING, "NANJING", 0.2), (CHANGSHA, "SOUTH", 1.0), (CHONGQING, "WEST", 2.0), (BAOJI, "NORTH", 3.0)],
                    [(NANJING, CHANGSHA, 0.8), (NANJING, CHONGQING, 1.8), (NANJING, BAOJI, 2.8)]), search=P_CRATES)
b.beat("onehit", "అన్నీ ఒక్క చోట ఉంటే, ఒక్క దెబ్బతో అంతా పోవచ్చు.", "Annee okka chota unte, okka dhebbatho anthaa povachchu.", 3,
       [b.ai(f"{CRATE} split into three separate groups on a wide riverside wharf", "porters moving the three groups apart",
             "ropes, a gangplank, a river barge", "high wide shot, 28 mm lens", people=PORTERS,
             setting="a 1930s Yangtze riverside wharf with wooden barges", weather="grey river mist", light="flat grey light")])
b.beat("library", "దక్షిణానికి వెళ్ళిన ఖజానాని, ఒక యూనివర్సిటీ లైబ్రరీ కింద దాచారు. ఆ ఊరు, చాంగ్షా.",
       "Dhakshinaaniki vellina khajaanaani, oka university library kindha dhaachaaru. Aa ooru, Changsha.", 3,
       [b.ai("a grand 1930s university library building with tall stone columns at the front", "students' bicycles by the steps",
             "four tall stone columns, wide steps, trees", "wide shot, 24 mm lens",
             setting="a 1930s university campus in Changsha, south China, at the foot of a green hill", light="soft afternoon light",
             label="CHANGSHA", te="చాంగ్షా")])
b.beat("airraid", "కొన్ని నెలలకే, ఆ ఊరి మీద జపాన్ విమానాలు బాంబులు వేయడం మొదలుపెట్టాయి.",
       "Konni nelalake, aa oori meedha Japan vimaanaalu baambulu veyadam modhalupettaayi.", 3,
       [b.ai("old warplanes as small dark shapes in a grey sky above a green hill and a river city", "distant smoke over the rooftops",
             "a pagoda on the hill, tiled roofs", "low wide shot, 24 mm lens", setting="a Chinese river city of the 1930s at the foot of a green hill",
             weather="grey overcast", light="flat grey light")])
b.beat("moved", "పెట్టెల్ని మళ్ళీ ఎక్కించి, ఇంకా లోపలికి, కొండల ప్రాంతానికి పంపారు.",
       "Pettelni malli ekkinchi, inkaa lopaliki, kondala praanthaaniki pampaaru.", 3,
       [b.film("china mountains road", P_CRATES), b.photo(P_EMEI2)])
b.beat("collapse", "అవి వెళ్ళిన మూడు నెలలకి... ఆ లైబ్రరీ మీద బాంబు పడింది. బిల్డింగ్ మొత్తం కుప్పకూలిపోయింది.",
       "Avi vellina moodu nelalaki... aa library meedha baambu padindhi. Building mottham kuppakoolipoyindhi.", 3,
       [b.ai("the ruins of a 1930s stone library building, only four tall columns still standing amid rubble",
             "dust drifting slowly between the columns", "broken stone, scorched beams, scattered paper", "low wide shot, 24 mm lens",
             setting="a ruined 1930s university library on a green campus", weather="still air, dust", light="grey morning light",
             clip=("four tall stone columns stand among rubble, dust hangs in the air",
                   "the dust drifts slowly between the columns, a few torn papers flutter on the ground",
                   "a slow push towards the columns, the light stays steady to the end", "slow push in",
                   "only dust and papers move; the columns and rubble stay still", "wind, distant silence"), frm="still")],
       reveal=True)
b.beat("columns", "ఇప్పుడు అక్కడ, నాలుగు రాతి స్తంభాలు మాత్రమే మిగిలాయి.", "Ippudu akkada, naalugu raathi sthambhaalu maathrame migilaayi.", 3,
       [b.ai("four weathered Ionic stone columns standing on a quiet green campus lawn", "students walking past far away",
             "moss on the stone, trees, a path", "medium shot, 50 mm lens", setting="a modern Chinese university campus with trees",
             light="soft daylight", people="students seen from far away, no faces")])
b.beat("chill", "ఇంకొన్ని రోజులు ఆలస్యం అయ్యుంటే, ఒళ్ళు జలదరిస్తుంది. మరి ఆ పెట్టెలు తర్వాత ఎక్కడ దాక్కున్నాయి?",
       "Inkonni rojulu aalasyam ayyunte, ollu jaladharisthundhi. Mari aa pettelu tharvaatha ekkada dhaakkunnaayi?", 3,
       [b.photo(P_EMEI)])
b.beat("9331", "రెండో దారి అన్నిటికంటే పెద్దది. తొమ్మిది వేల మూడొందలకు పైగా పెట్టెలు, నది పడవల్లో.",
       "Rendo dhaari annitikante pedhdhadhi. Thommidhi vela moodondhalaku paigaa pettelu, nadhi padavallo.", 3,
       scene=geomap([(NANJING, "NANJING", 0.3), ([111.29, 30.69], "YICHANG", 1.4), (CHONGQING, "CHONGQING", 2.4)],
                    [(NANJING, [111.29, 30.69], 0.9), ([111.29, 30.69], CHONGQING, 1.9)]), search=P_GORGE,
       callout="9,331", callout_sub="పెట్టెలు")
b.beat("upriver", "యాంగ్సీ నది మీద, పైకి... ఇంకా పైకి... కొండల మధ్యకి.",
       "Yangtze nadhi meedha, paiki... inkaa paiki... kondala madhyaki.", 3,
       [b.ai("an old wooden river steamer with crates on its deck moving slowly through a narrow misty river gorge",
             "mist drifting along the cliffs", "steep cliffs, green slopes, crates under canvas", "wide shot, 24 mm lens",
             setting="the Yangtze river gorges in the 1930s: towering grey cliffs, green slopes", weather="morning river mist",
             light="soft grey morning light",
             clip=("an old wooden river steamer sits on calm water in a narrow misty gorge",
                   "mist drifts slowly along the tall cliffs, the water ripples gently past the hull",
                   "the camera holds as the mist keeps moving, light steady to the end", "locked-off wide camera",
                   "only mist and water move; the cliffs stay exactly the same", "river water, a distant engine"),
             hero=True, frm="still")])
b.beat("nanjingfall", "అవి వెళ్ళిన కొన్ని వారాలకే, షాంఘై పడిపోయింది. నాన్జింగ్ కూడా శత్రువు చేతిలో పడింది.",
       "Avi vellina konni vaaraalake, Shanghai padipoyindhi. Nanjing kuudaa shathruvu chethilo padindhi.", 3,
       [b.photo(P_WUGORGE), b.photo(P_NJ1)])
b.beat("massacre", "అక్కడ జరిగిన దారుణం, చరిత్రలో నాన్జింగ్ మారణకాండగా మిగిలిపోయింది.",
       "Akkada jarigina dhaarunam, charithralo Nanjing maaranakaandagaa migilipoyindhi.", 3,
       [b.ai("an empty old city gate in grey winter light with fallen leaves on the stones", "the gate standing silent",
             "a closed wooden door, bare trees", "wide shot, 35 mm lens", setting="an old Nanjing city gate in the 1930s",
             weather="cold grey winter", light="flat grey light")])
b.beat("swedish", "పడవలు చోంగ్‌చింగ్ నగరం చేరాయి. అక్కడ ఒక స్వీడన్ కంపెనీ గోదాముల్లో దాచారు.",
       "Padavalu Chongqing nagaram cheraayi. Akkada oka Sweden company godhaamullo dhaachaaru.", 3,
       [b.ai("an old brick riverside trading-company warehouse on a steep riverbank", "fog over the river below",
             "stone steps, wooden doors, a hill city behind", "wide shot, 28 mm lens",
             setting="a hilly Chinese river city of the 1930s on the Yangtze, old brick warehouses on the bank",
             weather="thick river fog", light="soft grey light"),
        b.photo(P_GORGE04)])
b.beat("flag", "ఒక గోదాము పైకప్పు మీద, స్వీడన్ జెండా పెట్టారు. ఎందుకు?",
       "Oka godhaamu paikappu meedha, Sweden jenda pettaaru. Endhuku?", 3,
       [b.ai("a large plain blue cloth with a yellow cross laid flat on a warehouse roof, seen from above", "the cloth stirring in the wind",
             "old roof tiles, a river below", "high top-down shot, 35 mm lens",
             setting="the roof of an old brick riverside warehouse in a hilly Chinese city", light="soft grey light",
             avoid="English text, signs, other flags, modern cars, phones, cartoon, gore")])
b.beat("neutral", "యుద్ధంలో స్వీడన్ ఎవరి పక్షమూ కాదు. అందుకే ఆ జెండాని, బాంబులు వేసేవాళ్ళు వదిలేశారు.",
       "Yudhdhamlo Sweden evari pakshamuu kaadhu. Andhuke aa jendaani, baambulu vesevaallu vadhileshaaru.", 3,
       [b.photo(P_GORGE04)])
b.beat("leshanmove", "కానీ బాంబులు ఆ నగరాన్ని వదల్లేదు. పెట్టెలు మళ్ళీ కదిలాయి, లేషాన్ వైపు.",
       "Kaani baambulu aa nagaraanni vadhalledhu. Pettelu malli kadhilaayi, Leshan vaipu.", 3,
       scene=geomap([(CHONGQING, "CHONGQING", 0.3), (LESHAN, "LESHAN", 1.8)], [(CHONGQING, LESHAN, 1.0)]), search=P_LESHAN)
b.beat("smallboats", "పెద్ద ఓడలు దొరకలేదు. చిన్న చెక్క పడవల్లో, విడతలుగా తీసుకెళ్ళారు. అక్కడైనా అవి సేఫ్‌గా ఉన్నాయా?",
       "Pedhdha odalu dhorakaledhu. Chinna chekka padavallo, vidathalugaa theesukellaaru. Akkadainaa avi safe gaa unnaayaa?", 3,
       [b.film("wooden boat river china", P_LESHAN2), b.photo(P_LESHAN)])
b.beat("north", "మూడో దారి, అన్నిటికంటే భయంకరమైనది. ఏడు వేలకు పైగా పెట్టెలు, రైలులో.",
       "Moodo dhaari, annitikante bhayankaramainadhi. Edu velaku paigaa pettelu, railulo.", 3,
       [b.film("old steam train night", P_CRATES)])
b.beat("fivedays", "ఆ రైలు బయలుదేరిన ఐదు రోజులకే, నాన్జింగ్ పడిపోయింది.",
       "Aa railu bayaludherina aidhu rojulake, Nanjing padipoyindhi.", 3,
       [b.ai("the tail lamp of a freight train disappearing into a dark winter plain", "the red lamp fading away",
             "rails, frost, a signal post", "low wide shot, 35 mm lens", setting="a north China railway line across a frozen plain",
             light=NIGHT)])
b.beat("baoji", "పట్టాలు ఎక్కడ ఆగిపోయాయో, అక్కడ దిగారు. బావోజీ అనే ఊరు.",
       "Pattaalu ekkada aagipoyaayo, akkada dhigaaru. Baoji ane ooru.", 3,
       scene=geomap([(NANJING, "NANJING", 0.2), (BAOJI, "BAOJI", 1.6), (HANZHONG, "HANZHONG", 2.6)],
                    [(NANJING, BAOJI, 0.9), (BAOJI, HANZHONG, 2.2)]), search=P_CRATES)
b.beat("na", "ఒక యువకుడు, ఖజానా లారీలతో కొండ దారుల్లో బయలుదేరాడు. పేరు, నా జీలియాంగ్.",
       "Oka yuvakudu, khajaanaa laareelatho konda dhaarullo bayaludheraadu. Peru, Na Zhiliang.", 3,
       [b.photo(P_CRATES)], search="File:那志良.jpg")
b.beat("nacourier", "మ్యూజియం స్టాఫ్‌లో ఒకడు. ఈ ప్రయాణంలో, ఎన్నో పెట్టెల్ని దగ్గరుండి గమ్యం చేర్చాడు.",
       "Museum staff lo okadu. Ee prayaanamlo, enno pettelni dhaggarundi gamyam cherchaadu.", 3,
       [b.ai("a young man in a long dark gown standing beside an old lorry loaded with crates, seen from far behind",
             "him looking at the mountain road ahead", "crates under canvas, a muddy road", "wide shot from behind, 35 mm lens",
             people="a young 1930s Chinese museum worker in a long dark gown, seen only from behind (a role, never a portrait)",
             setting="a muddy mountain road in west China", light="soft grey light", label="NA ZHILIANG")])
b.beat("lorries", "బావోజీ నుంచి లారీలు. మంచు కొండల మీదుగా, ఇరుకు దారుల్లో.",
       "Baoji nunchi laareelu. Manchu kondala meedhugaa, iruku dhaarullo.", 3,
       [b.photo(P_CRATES), b.ai("an old 1930s lorry loaded with crates under canvas parked on a narrow snowy mountain road",
                                 "snow falling softly on the canvas", "a stone cliff, a drop on one side, tyre tracks",
                                 "wide shot, 28 mm lens", setting="a narrow mountain road in the Qinling mountains of west China, snow on the slopes",
                                 weather="light snow", light="cold grey light",
                                 clip=("an old lorry loaded with crates under canvas stands still on a narrow snowy mountain road",
                                       "soft snow keeps falling on the canvas and the road", "the camera holds, the light stays steady to the end",
                                       "locked-off camera", "the lorry does not move; only the snow falls", "wind, falling snow"),
                                 frm="still", cue="మంచు")])
b.beat("water", "కొండచరియలు విరిగిపడే దారులు. కొన్ని చోట్ల, లారీలు లోతైన నీళ్ళలోంచి వెళ్ళాయి.",
       "Kondachariyalu virigipade dhaarulu. Konni chotla, laareelu lothaina neellalonchi vellaayi.", 3,
       scene=check("THE NORTH ROAD", ("మంచు కొండలు", True, 0.6), ("కొండచరియలు", True, 1.4), ("లోతైన నీళ్ళు", True, 2.4)),
       search=P_CRATES)
b.beat("ferry", "బ్రిడ్జిలు లేని నదుల్ని, లారీల్నే చిన్న పడవల మీద ఎక్కించి దాటించారు.",
       "Bridgelu leni nadhulni, laareelne chinna padavala meedha ekkinchi dhaatinchaaru.", 3,
       [b.ai("two old 1930s lorries with crates standing on a flat wooden ferry raft on a wide brown river", "the raft tied at the bank",
             "bamboo poles, ropes, muddy banks", "wide shot, 28 mm lens", people="boatmen in straw hats seen from far behind",
             setting="a wide brown river in west China with low green hills", weather="humid haze", light="soft grey light",
             label="NO BRIDGE", te="బ్రిడ్జి లేదు")])
b.beat("father", "ఈ హడావుడిలో, ఆయన నాన్న చనిపోయారు. ఆ విషయం, గండం గడిచాకే ఆయనకి తెలిసింది.",
       "Ee hadaavudilo, aayana naanna chanipoyaaru. Aa vishayam, gandam gadichaake aayanaki thelisindhi.", 3,
       [b.ai("an unopened letter in a paper envelope lying on top of a wooden crate", "rain drops on the envelope",
             "the crate's iron band, a candle stub", "tight close-up, 85 mm lens", setting="a dim storeroom in a mountain town",
             light="one candle, deep shadows")])
b.beat("you", "మీరైతే ఏం చేసేవాళ్ళు? ఇంటికి వెళ్ళేవాళ్ళా, పెట్టెల దగ్గరే ఉండేవాళ్ళా?",
       "Meeraithe em chesevaallu? Intiki vellevaallaa, pettela dhaggare undevaallaa?", 3,
       [b.photo(P_EMEI2)])

# ---------------------------------------------------------------- 4: the mountains of Sichuan
b.beat("sichuan", "చివరికి మూడు దారుల పెట్టెలూ, సిచువాన్ కొండల్లో తల దాచుకున్నాయి.",
       "Chivariki moodu dhaarula pettelu, Sichuan kondallo thala dhaachukunnaayi.", 4,
       [b.photo(P_EMEI), b.film("misty mountains forest", P_EMEI2)])
b.beat("three", "బాషియన్, ఎమెయ్, లేషాన్... మూడు చోట్ల దాచారు.", "Baxian, Emei, Leshan... moodu chotla dhaachaaru.", 4,
       scene=geomap([(CHONGQING, "BAXIAN", 0.4), (EMEI, "EMEI", 1.4), (LESHAN, "LESHAN", 2.4)]), search=P_EMEI)
b.beat("fortress", "ఎత్తైన కొండలు, లోతైన లోయలు, మెలికలు తిరిగే నదులు. అది ఒక సహజమైన కోట.",
       "Eththaina kondalu, lothaina loyalu, melikalu thirige nadhulu. Adhi oka sahajamaina kota.", 4,
       [b.photo(P_EMEI2), b.photo(P_LESHAN2, cue="నదులు")])
b.beat("temple", "ఎమెయ్ కొండ మీద, ఒక పాత గుడి లాంటి భవనమే గోదాము అయ్యింది.",
       "Emei konda meedha, oka paatha gudi laanti bhavaname godhaamu ayyindhi.", 4,
       [b.ai(f"{CRATE} stacked inside an old wooden Chinese mountain temple hall", "mist drifting in through the open doors",
             "wooden pillars, a bronze incense burner, damp stone floor", "wide shot, 24 mm lens",
             setting="an old wooden Chinese Buddhist mountain temple hall on Mount Emei, forest outside",
             weather="mountain mist", light="soft grey light through open doors",
             clip=("crates stand stacked inside an old wooden mountain temple hall, the doors open to the forest",
                   "mist drifts slowly in through the open doors and curls along the floor",
                   "the camera holds as the mist moves, light steady to the end", "locked-off wide camera",
                   "only the mist moves; crates and pillars stay still", "dripping water, birds far away"),
             frm="still")])
b.beat("families", "కాపలా ఉన్న వాళ్ళ కుటుంబాలు కూడా, అక్కడే చిన్న ఇళ్ళలో ఉండిపోయాయి.",
       "Kaapalaa unna vaalla kutumbaalu kuudaa, akkade chinna illalo undipoyaayi.", 4,
       [b.ai("a small mud-and-timber house with a tiled roof at the edge of a misty forest, a cooking fire's smoke rising",
             "laundry drying on a bamboo pole", "a stone path, a water jar, firewood", "medium shot, 35 mm lens",
             setting="a small village house in the hills of Sichuan in the 1940s", weather="mountain mist", light="soft grey light"),
        b.photo(P_EMEI)])
b.beat("guards2", "వాళ్ళకి తుపాకీ పట్టడం కూడా రాదు. కానీ ఆ పెట్టెల్ని, ప్రాణం కంటే ఎక్కువగా చూసుకున్నారు.",
       "Vaallaki thupaakee pattadam kuudaa raadhu. Kaani aa pettelni, praanam kante ekkuvagaa chuusukunnaaru.", 4,
       [b.ai("a man in a long dark gown checking the paper seal on a crate by lamp light, seen from behind",
             "his hand on the seal", "a ledger under his arm, a lamp on the floor", "medium shot from behind, 50 mm lens",
             people=STAFF, setting="an old wooden mountain temple hall full of crates", light="one warm lamp, deep shadows",
             label="GUARDIANS", te="కాపలాదారులు")])
b.beat("1945", "పంతొమ్మిది వందల నలభై ఐదు, ఆగస్టు. జపాన్ లొంగిపోయింది. యుద్ధం ముగిసింది. వాళ్ళ ఊపిరి కుదుటపడింది.",
       "Panthommidhi vandhala nalabhai aidhu, August. Japan longipoyindhi. Yudhdham mugisindhi. Vaalla oopiri kudhutapadindhi.", 4,
       [b.film("sunrise mountains", P_EMEI2)])
b.beat("back", "పెట్టెలన్నీ ముందు చోంగ్‌చింగ్‌లో కలిశాయి. తర్వాత ఏడాది, మళ్ళీ నాన్జింగ్ చేరాయి.",
       "Pettelannee mundhu Chongqing lo kalishaayi. Tharvaatha edaadhi, malli Nanjing cheraayi.", 4,
       scene=geomap([(LESHAN, "LESHAN", 0.2), (CHONGQING, "CHONGQING", 1.0), (NANJING, "NANJING", 2.4)],
                    [(LESHAN, CHONGQING, 0.6), (CHONGQING, NANJING, 1.8)]), search=P_NJ)
b.beat("count2", "పదేళ్ళ పరుగు తర్వాత, మ్యూజియం స్టాఫ్ పెట్టెల్ని లెక్క పెట్టారు. ఎన్ని పోయాయి? ఎన్ని పగిలాయి?",
       "Padhella parugu tharvaatha, museum staff pettelni lekka pettaaru. Enni poyaayi? Enni pagilaayi?", 4,
       [b.ai(f"{CRATE} in long rows, a man with a ledger walking between them, seen from far behind", "his lamp moving along the rows",
             "chalk numbers, ledgers, paper seals", "high wide shot, 28 mm lens", people=STAFF,
             setting="the long concrete museum storeroom in Nanjing, 1947", light="soft daylight from high windows")])
b.beat("none", "మ్యూజియం సొంత మాట ప్రకారం... ఒక్కటి కూడా పోలేదు. ఒక్కటి కూడా పాడవలేదు.",
       "Museum sontha maata prakaaram... okkati kuudaa poledhu. Okkati kuudaa paadavaledhu.", 4,
       scene=doc("About the Palace Museum (The Palace Museum, Beijing)", DPM, "NONE LOST",
                 ["During this tumultuous decade of war and revolution, none of the treasures were lost or damaged, "
                  "in spite of the incredible quantity of antiquities."],
                 "During this tumultuous decade of war and revolution, none of the treasures were lost or damaged, "
                 "in spite of the incredible quantity of antiquities."),
       search=P_NJ, reveal=True)
b.beat("oftsaid", "ఒక అమెరికా మ్యూజియం కూడా, ఈ మాట ఎన్నోసార్లు వినిపిస్తుందని రాసింది. నమ్మలేకపోతున్నారా? లెక్క అదే.",
       "Oka America museum kuudaa, ee maata ennosaarlu vinipisthundhani raasindhi. Nammalekapothunnaaraa? Lekka adhe.", 4,
       [b.photo(P_CRATES)])

# ---------------------------------------------------------------- 5: across the sea
b.beat("civilwar", "కానీ కథ ఇక్కడితో ఆగలేదు. చైనాలో ఇంకో యుద్ధం మొదలైంది, సొంత దేశంలోనే.",
       "Kaani katha ikkaditho aagaledhu. Chainaalo inko yudhdham modhalaindhi, sontha dheshamlone.", 5,
       [b.photo(P_HARBOR)])
b.beat("1948", "పంతొమ్మిది వందల నలభై ఎనిమిది చివర్లో, ఓడిపోతున్న ప్రభుత్వం ఒక నిర్ణయం తీసుకుంది.",
       "Panthommidhi vandhala nalabhai enimidhi chivarlo, odipothunna prabhuthvam oka nirnayam theesukundhi.", 5,
       [b.ai("a wharf at dusk with crates being carried up a gangplank onto an old steamship, seen from far away",
             "porters carrying crates in a line", "ropes, crates, a ship's hull, lamps", "high wide shot, 28 mm lens",
             people=PORTERS, setting="a 1940s Chinese river port wharf with an old steamship", weather="cold wind",
             light="grey dusk light")])
b.beat("best", "బెస్ట్ వస్తువుల్ని ఎంచి, సముద్రం అవతల ఉన్న తైవాన్ దీవికి పంపాలి.",
       "Best vasthuvulni enchi, samudhram avathala unna Taiwan dheeviki pampaali.", 5,
       scene=geomap([(NANJING, "NANJING", 0.3), (TAIPEI, "TAIWAN", 2.0)], [(NANJING, TAIPEI, 1.2)]), search=P_NPM)
b.beat("sea", "నలభై తొమ్మిది మొదట్లో కూడా, ఓడలు సముద్రం దాటుతూనే ఉన్నాయి.",
       "Nalabhai thommidhi modhatlo kuudaa, odalu samudhram dhaatuthune unnaayi.", 5,
       [b.ai("an old steamship far away on a dark grey sea at night, a few deck lamps lit", "waves rolling past",
             "white foam, a low cloud ceiling", "wide shot, 24 mm lens", setting="the open sea between mainland China and Taiwan",
             weather="rough sea, cold wind", light="dark night, a few ship lamps",
             clip=("an old steamship sits far away on a dark sea, a few lamps lit on deck",
                   "grey waves roll past in the foreground, foam breaking", "the waves keep rolling, the light stays steady to the end",
                   "locked-off wide camera", "only the waves move; the ship stays in the same place", "wind and waves"),
             hero=True, frm="still")])
b.beat("3000", "దాదాపు మూడు వేల పెట్టెలు. అంటే మొత్తంలో దాదాపు ఐదో వంతు.",
       "Dhaadhaapu moodu vela pettelu. Ante motthamlo dhaadhaapu aidho vanthu.", 5,
       scene=check("TO TAIWAN, 1948-1949", ("2,972 పెట్టెలు", True, 0.6), ("ఐదో వంతు", True, 1.8)), search=P_NPM,
       callout="2,972", callout_sub="పెట్టెలు తైవాన్‌కి")
b.beat("onein5", "అంటే ప్రతి ఐదు పెట్టెల్లో ఒకటి, బీజింగ్‌కి తిరిగి రానేలేదు. మరి అవి ఇప్పుడు ఎక్కడ?",
       "Ante prathi aidhu pettello okati, Beijing ki thirigi raanele dhu. Mari avi ippudu ekkada?", 5,
       [b.photo(P_CAVE)], reveal=True)
b.beat("sugar", "తైవాన్‌లో ముందు ఒక చక్కెర ఫ్యాక్టరీ గోదాములో. తర్వాత, వాటి కోసమే కట్టిన స్టోర్లలో.",
       "Taiwan lo mundhu oka chakkera factory godhaamulo. Tharvaatha, vaati kosame kattina storlalo.", 5,
       [b.photo(P_CAVE2), b.photo(P_BEIGOU, cue="స్టోర్లలో")])
b.beat("taipei", "పంతొమ్మిది వందల అరవై ఐదులో, తైపేలో వాటికి కొత్త మ్యూజియం తెరిచారు.",
       "Panthommidhi vandhala aravai aidulo, Taipei lo vaatiki kotha museum therichaaru.", 5,
       [b.photo(P_NPM), b.photo(P_NPM2, cue="మ్యూజియం")])
b.beat("rest", "మిగిలినవి? పదివేలకు పైగా పెట్టెలు, యాభై ఎనిమిది కల్లా బీజింగ్ తిరిగి వెళ్ళాయి.",
       "Migilinavi? Padhivelaku paigaa pettelu, yaabhai enimidhi kallaa Beijing thirigi vellaayi.", 5,
       [b.photo(P_GATE), b.photo(P_GATE84)])
b.beat("2221", "రెండు వేల రెండొందల ఇరవై ఒక్క పెట్టెలు మాత్రం, నాన్జింగ్‌లోనే ఉండిపోయాయి.",
       "Rendu vela rendondhala iravai okka pettelu maathram, Nanjing lone undipoyaayi.", 5,
       [b.photo(P_NJ)], callout="2,221", callout_sub="పెట్టెలు నాన్జింగ్‌లో")
b.beat("threecities", "ఒకే ఖజానా... ఇప్పుడు మూడు నగరాల్లో. బీజింగ్, తైపే, నాన్జింగ్.",
       "Oke khajaanaa... ippudu moodu nagaraallo. Beijing, Taipei, Nanjing.", 5,
       scene=geomap([(BEIJING, "BEIJING", 0.4), (TAIPEI, "TAIPEI", 1.4), (NANJING, "NANJING", 2.4)]), search=P_NPM)
b.beat("twomuseums", "బీజింగ్‌లో ఒక ప్యాలెస్ మ్యూజియం. సముద్రం అవతల, ఇంకో ప్యాలెస్ మ్యూజియం.",
       "Beijing lo oka Palace Museum. Samudhram avathala, inko Palace Museum.", 5,
       scene=split("File:Meridian Gate 1, Forbidden City, Beijing.jpg", "BEIJING", "File:Taiwan's National Palace Museum.jpg", "TAIPEI"), search=P_GATE)
b.beat("naTaiwan", "నా జీలియాంగ్ కూడా, ఆ పెట్టెలతో పాటే సముద్రం దాటాడు.",
       "Na Zhiliang kuudaa, aa pettelatho paate samudhram dhaataadu.", 5,
       [b.photo(P_CAVE)])

# ---------------------------------------------------------------- 6: the end
b.beat("divided", "ఆ ఖజానా ఇప్పటికీ ఒక్కటి కాలేదు. ఎప్పటికైనా కలుస్తుందా? ఎవరికీ తెలియదు.",
       "Aa khajaanaa ippatikee okkati kaaledhu. Eppatikainaa kalusthundhaa? Evarikee theliyadhu.", 6,
       [b.photo(P_NPM2), b.photo(P_GATE_SNOW)])
b.beat("exhibit", "ఇప్పుడు ఆ ప్రయాణం మీదే, మ్యూజియంలలో ఎగ్జిబిషన్లు పెడుతున్నారు. ఆ పాత పెట్టెలే అక్కడ ఎగ్జిబిట్స్.",
       "Ippudu aa prayaanam meedhe, museumlalo egzibishanlu peduthunnaaru. Aa paatha pettele akkada egzibits.", 6,
       [b.ai("one old wooden crate with iron corner bands and faded paper seals displayed alone in a dark museum gallery",
             "a soft spotlight on the crate", "a glass barrier, a small blank label, a polished floor", "medium shot, 50 mm lens",
             setting="a modern dark museum gallery", light="one soft spotlight, steady",
             clip=("one old wooden crate stands alone under a soft spotlight in a dark gallery",
                   "fine dust drifts slowly through the spotlight above the crate", "a slow push in, the light stays steady to the end",
                   "slow push in", "only the dust moves; the crate stays still", "quiet room tone"), hero=True, frm="still")])
b.beat("soldiers", "ఆ ఖజానాని కాపాడింది సైనికులు కాదు. కాగితం, దూది, ఓపిక ఉన్న మ్యూజియం ఉద్యోగులు.",
       "Aa khajaanaani kaapaadindhi sainikulu kaadhu. Kaagitham, dhoodhi, opika unna museum udhyogulu.", 6,
       scene=check("WHO SAVED IT?", ("సైనికులు", False, 0.6), ("కాగితం", True, 1.8), ("దూది", True, 2.4), ("ఓపిక", True, 3.0)),
       search=P_CRATES)
b.beat("thought", "ఒక దేశం భూమిని పోగొట్టుకోవచ్చు. కానీ తన జ్ఞాపకాన్ని కాపాడుకుంటే, మళ్ళీ లేచి నిలబడుతుంది.",
       "Oka dhesham bhoomini pogottukovachchu. Kaani thana gnaapakaanni kaapaadukunte, malli lechi nilabaduthundhi.", 6,
       [b.photo(P_DRUMHALL), b.photo(P_CABBAGE)])
b.beat("india", "మన గుళ్ళూ, మన శాసనాలూ కూడా అలాంటి జ్ఞాపకాలే. వాటిని మనం ఎలా కాపాడుకుంటున్నాం?",
       "Mana gullu, mana shaasanaalu kuudaa alaanti gnaapakaale. Vaatini manam elaa kaapaadukuntunnaam?", 6,
       [b.film("india old stone temple", P_GATE)])
b.beat("subscribe", "ప్రపంచం దాచిన ఇలాంటి నిజమైన కథల కోసం, మన ఛానెల్‌ని సబ్‌స్క్రైబ్ చేసుకోండి.",
       "Prapancham dhaachina ilaanti nijamaina kathala kosam, mana channel ni subscribe chesukondi.", 6,
       [b.photo(P_GATE_SNOW)])
b.beat("comment", "ఆ ఇరవై వేల పెట్టెల్లో, మీరు ఏ ఒక్కదాన్ని తెరిచి చూడాలనుకుంటారు? కామెంట్‌లో చెప్పండి.",
       "Aa iravai vela pettello, meeru e okkadhaanni therichi chuudaalanukuntaaru? Comment lo cheppandi.", 6,
       [b.photo(P_CRATES)])


# ---------------------------------------------------------------- more beats, each from the sources above
I = b.insert
I("closer", "greatwall", "ఆ ఏడాది జనవరిలో, మహా గోడ దగ్గరి కోట కూడా శత్రువు చేతికి చిక్కింది.",
  "Aa edaadhi January lo, mahaa goda dhaggari kota kuudaa shathruvu chethiki chikkindhi.",
  [b.ai("the old stone Great Wall climbing over bare winter hills under a heavy grey sky", "cold wind over the wall",
        "watchtowers, dry grass, snow patches", "wide shot, 24 mm lens", setting="the Great Wall of China in winter, bare hills",
        weather="cold grey winter", light="flat grey light", label="THE GREAT WALL", te="మహా గోడ")])
I("decide", "imagine", "ఒక్కసారి ఊహించండి. మన హంపి శిల్పాలు, మన తాళపత్రాలు... రాత్రికి రాత్రే పెట్టెల్లోకి.",
  "Okkasaari oohinchandi. Mana Hampi shilpaalu, mana thaalapathraalu... raathriki raathre pettelloki.",
  [b.ai("a bundle of old Indian palm-leaf manuscripts tied with string lying beside an empty wooden crate", "a lamp beside them",
        "dry palm leaves with faint script, string, a brass lamp", "tight close-up, 85 mm lens",
        setting="a dim old South Indian storeroom with a stone floor", light="one warm oil lamp, deep shadows")])
I("fort", "packyear", "ఇలా ఒక్కో వస్తువునీ సర్దడానికి, ఏడాదికి పైగా పట్టింది.",
  "Ilaa okko vasthuvunee sardhadaaniki, edaadhiki paigaa pattindhi.",
  [b.photo(P_DRUMHALL)], search=P_GATE)
I("train", "carriages", "మొదటి రోజే, ఇరవై ఒక్క రైలు బోగీలు నిండిపోయాయి.",
  "Modhati roje, iravai okka railu bogeelu nindipoyaayi.",
  [b.film("old train wagons", P_HARBOR)])
I("warehouse", "police", "పెట్టెలు దిగిన రోజు, రేవు చుట్టూ పోలీసులు కాపలా నిలబడ్డారు.",
  "Pettelu dhigina roju, revu chuttuu poleesulu kaapalaa nilabaddaaru.",
  [b.photo(P_BUND35)])
I("suffolk", "british", "బ్రిటన్ ప్రభుత్వం, ప్రతి అడుగులో భద్రత ఇస్తామని మాట ఇచ్చింది.",
  "Britain prabhuthvam, prathi adugulo bhadhratha isthaamani maata ichchindhi.",
  [b.photo(P_SUFFOLK2)])
I("48days", "opened", "లండన్ చేరాక, అందరి ముందే పెట్టెలు తెరిచారు. లిస్టుతో ఒక్కొక్కటీ సరిచూశారు.",
  "London cheraaka, andhari mundhe pettelu therichaaru. Listutho okkokkatee sarichuushaaru.",
  [b.ai("men in 1930s suits and gowns standing around an opened wooden crate in a grand hall, one holding a list, seen from behind",
        "the lid lifted off", "straw spilling out, a typed list, a long table", "medium shot from behind, 35 mm lens",
        people="1930s British and Chinese officials in suits and long gowns, seen from behind, no faces",
        setting="a grand 1930s London gallery hall with a skylight", light="soft grey skylight light")])
I("first", "diplomacy", "అంటే యుద్ధం మధ్యలో కూడా, ప్రపంచానికి తమ చరిత్రని గర్వంగా చూపించారు.",
  "Ante yudhdham madhyalo kuudaa, prapanchaaniki thama charithrani garvamgaa chuupinchaaru.",
  [b.photo(P_SUFFOLK)], search=P_SUFFOLK2)
I("second", "funds", "చేతిలో డబ్బులు చాలా తక్కువ. అయినా సిమెంట్ గోడలతో, గట్టి గోదాము కట్టించారు.",
  "Chethilo dabbulu chaalaa thakkuva. Ayinaa cement godalatho, gatti godhaamu kattinchaaru.",
  scene=check("NANJING STORE, 1936", ("డబ్బు తక్కువ", False, 0.6), ("సిమెంట్ గోడలు", True, 1.8), ("చైనాలో రెండోది", True, 2.8)),
  search=P_NJ3)
I("library", "maheng", "మ్యూజియం డైరెక్టర్ మా హెంగ్, దగ్గర్లోని కొండని తొలిచి, రాతి గదులు కట్టాలనుకున్నాడు.",
  "Museum director Ma Heng, dhaggarloni kondani tholichi, raathi gadhulu kattaalanukunnaadu.",
  [b.ai("a green forested hill above a river city with a small old pavilion near its top", "mist on the slopes",
        "stone steps, pine trees, a pavilion roof", "wide shot, 28 mm lens",
        setting="a green hill above Changsha in south China in the 1930s", weather="light mist", light="soft morning light")])
I("moved", "guiyang", "ముందు గుయిలిన్, తర్వాత గుయాంగ్. నాన్జింగ్ నుంచి దాదాపు పదిహేను వందల కిలోమీటర్లు.",
  "Mundhu Guilin, tharvaatha Guiyang. Nanjing nunchi dhaadhaapu padhihenu vandhala kilometerlu.",
  scene=geomap([(NANJING, "NANJING", 0.2), (CHANGSHA, "CHANGSHA", 1.0), ([110.29, 25.27], "GUILIN", 1.8),
                ([106.63, 26.65], "GUIYANG", 2.6)],
               [(NANJING, CHANGSHA, 0.6), (CHANGSHA, [110.29, 25.27], 1.4), ([110.29, 25.27], [106.63, 26.65], 2.2)]),
  search=P_EMEI2)
I("ferry", "guangyuan", "ముప్పై తొమ్మిదిలో తీసిన ఒక ఫోటో ఉంది. వేల బుద్ధుల కొండ పక్కనుంచి, ఆ లారీలు వెళ్తున్నాయి.",
  "Muppai thommidhilo theesina oka photo undhi. Vela budhdhula konda pakkanunchi, aa laareelu velthunnaayi.",
  [b.photo(P_CRATES), b.ai("an old dirt road running along the foot of a tall cliff carved with rows of small niches", "a lorry far away on the road",
                            "a river below, rocks, dust", "wide shot, 28 mm lens",
                            setting="a cliff road in Guangyuan, north Sichuan, in the 1930s, the cliff full of small carved niches",
                            light="soft grey light", cue="కొండ")])
I("guangyuan", "hanzhong", "హాన్‌జోంగ్ చేరాక, అక్కడా బాంబుల భయమే. నెల తిరక్కుండానే, మళ్ళీ ప్రయాణం.",
  "Hanzhong cheraaka, akkadaa baambula bhayame. Nela thirakkundaane, malli prayaanam.",
  [b.film("mountain road fog", P_EMEI2)])
I("temple", "emei40", "ఎమెయ్ కొండ మీద ఆ గోదాము ఫోటో, పంతొమ్మిది వందల నలభై నాటిది. చుట్టూ దట్టమైన అడవి.",
  "Emei konda meedha aa godhaamu photo, panthommidhi vandhala nalabhai naatidhi. Chuttuu dhattamaina adavi.",
  [b.photo(P_EMEI)])
I("guards2", "waiting", "ఏళ్ళు గడిచాయి. బయట యుద్ధం, లోపల నిశ్శబ్దం. పెట్టెలు మాత్రం కదలకుండా ఎదురుచూశాయి.",
  "Ellu gadichaayi. Bayata yudhdham, lopala nishshabdham. Pettelu maathram kadhalakundaa edhuruchuushaayi.",
  [b.photo(P_EMEI2), b.photo(P_LESHAN2)])
I("waiting", "occupied", "చూడండి, వాళ్ళు వదిలి వచ్చిన బీజింగ్... ఎనిమిదేళ్ళు శత్రువు చేతిలోనే ఉంది.",
  "Chuudandi, vaallu vadhili vachchina Beijing... enimidhellu shathruvu chethilone undhi.",
  [b.photo(P_WALL_SNOW)])
I("neutral", "3694", "తొమ్మిది వేల పెట్టెల్లో, మూడు వేల ఆరొందలకు పైగా ఆ గోదాముల్లోనే ఉన్నాయి.",
  "Thommidhi vela pettello, moodu vela aarondhalaku paigaa aa godhaamullone unnaayi.",
  [b.ai(f"{CRATE} stacked to the roof beams inside an old brick riverside warehouse", "fog light through a high window",
        "wooden beams, stone floor, chalk numbers", "wide shot, 24 mm lens",
        setting="an old brick trading-company warehouse on the Yangtze bank in a hilly Chinese city", light="soft grey light",
        label="3,694 CRATES")])
I("3694", "nohit", "ఆ జెండా పని చేసింది. ఆ గోదాముల మీద, ఒక్క బాంబు కూడా పడలేదు.",
  "Aa jenda pani chesindhi. Aa godhaamula meedha, okka baambu kuudaa padaledhu.",
  [b.film("foggy river city", P_GORGE04)])
I("2221", "njmuseum", "అవి ఇప్పుడు, నాన్జింగ్ మ్యూజియం ఖజానాలో ముఖ్యమైన భాగం.",
  "Avi ippudu, Nanjing museum khajaanaalo mukhyamaina bhaagam.",
  [b.photo(P_NJ1)])
I("exhibit", "memorial", "రెండు వేల ఇరవై ఒకటిలో, చోంగ్‌చింగ్‌లోని ఆ పాత స్వీడన్ గోదామే, ఒక మెమోరియల్ అయ్యింది.",
  "Rendu vela iravai okatilo, Chongqing loni aa paatha Sweden godhaame, oka memorial ayyindhi.",
  [b.photo(P_GORGE04)])
I("memorial", "miracle", "వేల కిలోమీటర్ల ఆ ప్రయాణం, ఒక అద్భుతం అని... ఇప్పటి మ్యూజియం డైరెక్టర్ అన్నారు.",
  "Vela kilometerla aa prayaanam, oka adhbhutham ani... ippati museum director annaaru.",
  [b.photo(P_GATE_SNOW)])
I("naTaiwan", "stay", "వెళ్ళినవాళ్ళు అనుకున్నది, కొన్నాళ్ళే అని. కానీ ఆ దూరం, ఇప్పటికీ తీరలేదు.",
  "Vellinavaallu anukunnadhi, konnaalle ani. Kaani aa dhooram, ippatikee theeraledhu.",
  [b.photo(P_NPM)])
I("thought", "mogulback", "మొఘల్ ఖజానాతో పోల్చిన ఆ సంపద, ఈ రోజు నిలిచి ఉందంటే... కారణం కొన్ని పెట్టెలు, కొంతమంది మనుషులు.",
  "Mughal khajaanaatho polchina aa sampadha, ee roju nilichi undhante... kaaranam konni pettelu, konthamandhi manushulu.",
  [b.photo(P_CRATES), b.photo(P_GATE84)])

# ---------------------------------------------------------------- proof table
C = b.claim
claims = [
    C("On the night the first crates left the Forbidden City in February 1933, troops lined the road to the Peiping railway station, "
      "all other traffic was cut off and carts carried the cases all night; TIME counted about 3,000 cases that night and 882 the next day.",
      "night law time33 carts", "fact", [TIME33, SIX1, CD25],
      "At 8 that night, the road from Tiananmen Square through the Great Qing Gate to Zhengyangmen West Train Station was put "
      "under martial law."),
    C("TIME (20 Feb 1933, opened by hand; it refuses scripted readers) wrote that the Forbidden City \"contained the greatest assemblage of treasure: gold, jade, precious stone, porcelain, ancient paintings, carvings, that the world has seen since the fall of the Mogul Empire in India.\"",
      "mogul", "fact", [TIME33, BOW, DPM]),
    C("The crates held ancient books and documents, bronze, jade, ceramics, paintings and calligraphy; it took over a year to pack the "
      "selected artifacts into more than 13,000 wooden crates.",
      "whatin decade packyear", "fact", [SH, BOW, SIX1],
      "It took over a year to pack the selected artifacts in more than 13,000 wooden crates."),
    C("The evacuation lasted over a decade and crossed thousands of miles, by train, boat and lorry, through mountains and across rivers.",
      "decade ways bombs", "fact", [DUR, BOW, SH],
      "This marked the start of an odyssey that lasted over a decade and crossed thousands of miles."),
    C("The Palace Museum was founded inside the Forbidden City on 10 October 1925, after the imperial court; commoners had never entered "
      "the Inner Court before. It held around 1,860,000 objects.",
      "emperors museum count", "fact", [DUR, BOW, DPM],
      "It was the first time members of the public had entered the Inner Court, the residence halls of the emperors and the most "
      "sacred space in imperial China."),
    C("Japan invaded north-eastern China in 1931; under the growing threat of war the Palace Museum began moving most of its collection "
      "south in 1933, after Japanese forces had reached the Great Wall.",
      "1931 closer greatwall decide", "fact", [DUR, CD25, GT],
      "In 1931, Japan invaded northeastern China and soon established an occupation."),
    C("The move caused public alarm: people feared the objects could be damaged, sold or lost, and critics asked why antiques should be "
      "saved before land and people.",
      "fears antiques", "fact", [SH, SIX1, BOW],
      "Some feared the objects could be damaged, sold or lost."),
    C("Objects were wrapped in wet paper that dried to their shape, tied with hemp rope, padded with cotton and bedded in rice straw; "
      "porcelain edges were wrapped in cotton and paintings in oiled paper; every crate's contents went on two lists. The staff took strict "
      "measures to protect them.",
      "noeasy wetpaper rope oilpaper twolists fort", "fact", [BOW, SIX1, SH],
      "Objects were first wrapped in an amount of wet paper equivalent to half their thickness in order to contour to their shape, then "
      "tightly wrapped in hemp ropes, padded with a layer of cotton, and finally inserted into a bed of cotton wadding and rice straw."),
    C("13,427 crates and 64 bundles from the Palace Museum went to Shanghai in five batches between February and May 1933; another "
      "6,000-odd crates came from other Beijing institutions, about 20,000 in all.",
      "13427 20000 shanghai", "fact", [DUR, DPM, SH, BOW],
      "Due to the tremendous size of the collections, over 13,000 crates of objects were divided into five batches to be packed and "
      "transported by departments or organisations."),
    C("In 1933 the courtyard before the Gate of Supreme Harmony was filled with crates, people and carts; the crates went by cart and "
      "then by train, and the train took detours on its way south.",
      "feb33 yard train carriages detour", "fact", [DUR, BOW, SIX1],
      "In 1933, it was filled with crates, people and carts."),
    C("In Shanghai the crates were stored in a warehouse in the former French Concession, and staff there produced more than 90 volumes "
      "of documentation about the objects.",
      "warehouse police 90vols", "fact", [SH, SIX1, BOW],
      "workers at the Palace Museum in Shanghai produced more than 90 volumes of documentation about the objects."),
    C("For the 1935-36 International Exhibition of Chinese Art in London, 735 Palace Museum objects were lent; HMS Suffolk carried 93 "
      "crates from Shanghai to Portsmouth in 48 days over more than 10,000 nautical miles; it was the first large overseas exhibition "
      "of Chinese artifacts.",
      "london 735 suffolk british 48days opened first diplomacy", "fact", [DUR, SH],
      "The journey took 48 days across over 10,000 nautical miles."),
    C("A purpose-built store in Nanjing, the second purpose-built museum store in China, was completed in September 1936 and the "
      "collection moved there at the end of 1936; about a year later it had to move again.",
      "nanjing second funds relief reverse", "fact", [DUR, SH, DPM, BOW],
      "It was the second purpose-built museum store in China."),
    C("In 1937 Japan launched its full-scale invasion; after the attack on Shanghai the collection left Nanjing along three routes "
      "(south, west up the Yangtze, north by rail).",
      "1937 shanghaifall again routes onehit", "fact", [DUR, SIX3, CDE, BOW],
      "In 1937, Japan launched its full-scale invasion of China."),
    C("The southern batch was kept in the basement of the Hunan University library in Changsha, left after Japanese air raids began, "
      "and the library was destroyed by Japanese bombing in April 1938; four of its columns still stand.",
      "library maheng airraid moved guiyang collapse columns chill", "fact", [HNU, SIX3, CDHNU, LITREV],
      "four Ionic columns rise from the former site of the university library, destroyed in April 1938."),
    C("9,331 boxes went up the Yangtze to Chongqing on the middle route, on the way to the Sichuan stores; 3,694 of them were stored in warehouses of the Swedish firm "
      "Anderson, which flew a Swedish flag on its roof and was not bombed.",
      "9331 upriver swedish flag neutral 3694 nohit", "fact", [CDW2, SH, CDW3, PEO, SIX3],
      "Consequently, 9,331 boxes of the cultural relics arrived in Chongqing that year through the middle route."),
    C("Within weeks Shanghai and Nanjing fell; Japanese troops sacked Nanjing in December 1937 (the Nanjing Massacre); Beijing was under Japanese occupation from 1937 to 1945.",
      "nanjingfall massacre fivedays occupied", "fact", [DUR, SIX3],
      "Japanese troops sacked Nanjing in December 1937, an episode which included the infamous Nanjing Massacre."),
    C("After Chongqing was bombed in 1939 the crates were moved to Leshan; small local wooden boats were hired to carry them in batches.",
      "leshanmove smallboats", "fact", [DUR, CDW3, SIX3],
      "Due to the short notice and the need to move fast ahead of the Japanese military advancement, small local wooden boats were "
      "hired for transporting the vehicles in batches."),
    C("The northern batch of more than 7,000 crates left by train five days before Nanjing fell, went to Baoji, then by lorry over "
      "snowy mountain passes, through deep water and across rivers on ferries into Sichuan.",
      "north fivedays baoji lorries water ferry guangyuan hanzhong", "fact", [DUR, SIX3, BOW],
      "Lorries loaded with objects driving through deep water."),
    C("Na Chih-liang (Na Zhiliang, 1908-1998), a Palace Museum staff member photographed near Baoji, couriered large numbers of the "
      "collections to safety; he learned of his father's death only after the crisis had passed; in late 1948 he escorted artifacts to Taiwan.",
      "na nacourier father naTaiwan", "fact", [DUR, GT, "https://thetech.com/2024/07/11/fragile-cargo-review"],
      "Mr Na (1908-1998) was a member of the Palace Museum staff who couriered large numbers of the collections to safety."),
    C("The crates ended the war in three places in Sichuan: Baxian, Emei and Leshan; mountains, gorges and rivers made Sichuan a natural "
      "fortress; in Emei a converted temple was used as a warehouse; families of the staff lived near the stores.",
      "sichuan three fortress temple emei40 families", "fact", [DUR, SH, DPM, SIX3, CDG],
      "The high mountains, deep gorges and winding rivers create a natural fortress around Sichuan."),
    C("The staff who guarded the collection were not soldiers; they cherished the artifacts like their own lives.",
      "guards2 soldiers", "fact", [SH, SIX3, DUR],
      "People working for the Palace Museum cherished the artifacts like their own lives and carried out strict measures to ensure "
      "their protection throughout the lengthy process"),
    C("Japan surrendered in August 1945; the crates were gathered in Chongqing in 1946 and returned to Nanjing in 1947.",
      "1945 back", "fact", [SH, DPM, SIX3],
      "In 1946, just after the war, these artifacts were moved to Chongqing and the next year to Nanjing."),
    C("The Palace Museum says none of the treasures were lost or damaged during the decade of war; a US museum notes this is often repeated.",
      "count2 none oftsaid", "disputed", [DPM, BOW, CD25, SH],
      "During this tumultuous decade of war and revolution, none of the treasures were lost or damaged, in spite of the incredible "
      "quantity of antiquities."),
    C("From late 1948 to early 1949, during the civil war between Nationalists and Communists, the Kuomintang shipped 2,972 crates "
      "(about one fifth) to Taiwan; they were stored first at the Taichung sugar mill and later in purpose-built stores; the Taipei "
      "Palace Museum opened in 1965. The separation was meant to be temporary but has lasted.",
      "civilwar 1948 best sea 3000 onein5 sugar taipei stay", "fact", [SH, DPM, BOW, CD25],
      "The 2,971 boxes of artifacts later made up the Palace Museum in Taipei's core collection."),
    C("By 1958 more than 10,000 boxes in Nanjing had gone back to Beijing; 2,221 stayed and became the core of the Nanjing Museum's "
      "collection; the collection is still divided between Beijing, Taipei and Nanjing, with two Palace Museums.",
      "rest 2221 njmuseum threecities twomuseums divided", "fact", [SH, DPM, CDW3, SIX3],
      "The 2,221 boxes left behind then became the main collection of the Nanjing Museum in Jiangsu province."),
    C("Exhibitions now tell the story of the evacuation and old crates are shown as exhibits; in 2021 the old Anderson warehouse in Chongqing became a memorial; the Palace Museum director called the journey a miraculous achievement.",
      "exhibit memorial miracle", "fact", [SH, CD25, BOW, CDW3, PEO],
      "The Long March of the National Treasures: An Exhibition Commemorating the Southward Evacuation of the Palace Museum's "
      "Artifacts"),
]

board = {
    "topic": "The Forbidden City's treasures on the run from war, 1933-1949",
    "category": "history",
    "pick_of": "2026-12-29:palace-treasure-on-the-run",
    "angle": ("The owner's pick: about 20,000 crates of the Forbidden City's treasures, packed for over a year and sent south on a "
              "guarded night in February 1933 (TIME counted 3,000 cases that night), then Shanghai, London 1935 on HMS Suffolk, the "
              "Nanjing store, three escape routes in 1937 (the Changsha library bombed after they left, a Swedish warehouse in "
              "Chongqing, lorries over snowy passes from Baoji), the Sichuan hiding places, the count in 1947 (the museum says none "
              "were lost), and the twist: one fifth crossed the sea to Taiwan in 1948-49 and the collection is still split in three "
              "cities. Indian hook: TIME compared the treasure with the Mughal Empire's."),
    "title": "వేల పెట్టెల రాజ ఖజానా... ఏళ్ల తరబడి దాక్కుంటూ ప్రయాణం! | Forbidden City Treasure Telugu",
    "title_b": "యుద్ధం నుంచి పారిపోయిన ఖజానా! | China Palace Museum Treasures Story Telugu",
    "search_te": "ఫర్బిడెన్ సిటీ ఖజానా, చైనా ప్యాలెస్ మ్యూజియం చరిత్ర",
    "thumbnail_text": "20 వేల పెట్టెలు|ఎక్కడికి?",
    "thumbnail_visual": ("old wooden crates with iron corner bands stacked on wooden carts in front of the red walls and great gate "
                         "of the Forbidden City on a winter evening; one clear detail: a single crate lid half open with a porcelain "
                         "vase inside; natural light"),
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "ఒక్క రాత్రి|3000 పెట్టెలు!", "visual": "a line of handcarts piled with crates on a dark old city road lined with soldiers, lantern light"},
        {"text": "ఐదో వంతు|ఎక్కడ?", "visual": "an old steamship on a dark sea at night with crates on its deck"},
    ],
    "thumbnail_design": {
        "subject": ("close-up photograph of one old plain wooden crate with iron corner bands and faded paper seal strips, its lid "
                    "half open with a pale porcelain vase on cotton inside, whole inside the frame with empty space around it, plain "
                    "dark background, one warm lamp from the side"),
        "subject_style": "photo",
        "scene": ("real photograph of the red walls and the great Meridian Gate of the Forbidden City in Beijing on a calm winter "
                  "evening, wide angle, a calm open sky on the right"),
        "big": [["FORBIDDEN ", "white"], ["CITY", "yellow"]],
        "label": "20,000 పెట్టెలు ఎక్కడికి?",
        "tag": "CHINA | 1933",
        "chips": [["20,000", "CRATES"], ["10+ YRS", "ON THE RUN"]],
        "photos": [{"search": P_CRATES, "title_has": "National Palace Treasure Crates", "caption": "CRATES ON THE ROAD"},
                   {"search": P_GATE, "title_has": "Meridian Gate", "caption": "FORBIDDEN CITY GATE"}],
    },
    "description": [
        "బీజింగ్ ఫర్బిడెన్ సిటీలోని ప్యాలెస్ మ్యూజియం ఖజానాని యుద్ధం నుంచి కాపాడటానికి, దాదాపు ఇరవై వేల చెక్క పెట్టెల్లో "
        "సర్దారు. పంతొమ్మిది వందల ముప్పై మూడులో ఒక రాత్రంతా, సైనికుల కాపలాలో అవి బయలుదేరాయి. షాంఘై, లండన్, నాన్జింగ్... "
        "తర్వాత మూడు దారుల్లో సిచువాన్ కొండల దాకా.",
        "బాంబు పడిన చాంగ్షా లైబ్రరీ, స్వీడన్ జెండా ఉన్న చోంగ్‌చింగ్ గోదాము, మంచు కొండల మీద లారీలు, ఆఖరికి ఐదో వంతు పెట్టెలు "
        "సముద్రం దాటి తైవాన్‌కి వెళ్ళిన కథ... ఆ ఖజానా ఇప్పటికీ మూడు నగరాల్లో ఎందుకు ఉందో ఈ వీడియోలో ఉంది.",
        "The true story of the Forbidden City's treasures on the run, told in Telugu: about 20,000 crates of the Palace Museum's "
        "collection were packed for over a year and left Beijing under guard in February 1933, then went to Shanghai, to London for "
        "the 1935 exhibition on HMS Suffolk, to a new store in Nanjing, and in 1937 along three routes to Sichuan (Changsha, the "
        "Yangtze to Chongqing and Leshan, the railway to Baoji and the mountain roads). After 1945 they returned to Nanjing; in "
        "1948-49 about 2,972 crates went to Taiwan and became the Taipei Palace Museum's core; 2,221 stayed in Nanjing. Strongest "
        "sources: TIME (20 Feb 1933); Durham University, Journey of a Century (Palace Museum photographs); China Daily on "
        "english.shanghai.gov.cn (2024); the Palace Museum, About the Palace Museum; Hunan University (2025).",
    ],
    "tags": ["Forbidden City treasure", "Forbidden City treasure Telugu", "Palace Museum", "Palace Museum evacuation",
             "China treasures war", "National Palace Museum Taipei", "Forbidden City history Telugu", "Second Sino-Japanese War",
             "HMS Suffolk 1935", "Nanjing", "Leshan", "Mount Emei", "history in Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["పెట్టెల రాత్రి", "శత్రువు గుమ్మం దగ్గర", "షాంఘై నుంచి లండన్ దాకా", "మూడు దారులు", "కొండల్లో దాచిన ఖజానా",
                 "సముద్రం దాటిన పెట్టెలు", "ఇప్పటికీ విడివిడిగా"],
    "sources": [
        {"title": "TIME (20 Feb 1933): Art: Forbidden City", "url": TIME33},
        {"title": "Durham University: Journey of a Century (photographs and captions from the Palace Museum)", "url": DUR},
        {"title": "China Daily on english.shanghai.gov.cn (5 Jan 2024): Treasures continue their journey", "url": SH},
        {"title": "The Palace Museum, Beijing: About the Palace Museum", "url": DPM},
        {"title": "Hunan University (2025): Hunan University preserves legacy of wartime history", "url": HNU},
        {"title": "Sixth Tone (2 Oct 2020), Huang Wei: Journey to the South", "url": SIX1},
        {"title": "Sixth Tone (9 Nov 2020), Huang Wei: Through Fire and Flames", "url": SIX3},
        {"title": "Bowers Museum (15 Dec 2022): The Crate Escape", "url": BOW},
        {"title": "China Daily (17 Jun 2021): Wartime collection", "url": CDW2},
        {"title": "People's Daily Online (14 Jun 2023): Chongqing's museum displays history of Palace Museum antiques", "url": PEO},
        {"title": "Global Times (Oct 2025): the Palace Museum's guardians", "url": GT},
        {"title": "Literary Review (Sep 2022), Julia Lovell on Adam Brookes, Fragile Cargo", "url": LITREV},
    ],
    "comment": "ఆ ఇరవై వేల పెట్టెల్లో మీరు ఏ ఒక్కదాన్ని తెరిచి చూడాలనుకుంటారు? కామెంట్‌లో చెప్పండి.",
    "queue_order": 1,
    "claims": claims,
}


def at(key):
    return b.keys[key]


board["shorts"] = [
    {"from": at("library"), "to": at("chill"),
     "title": "ఖజానా వెళ్ళిన 3 నెలలకి బాంబు! | Changsha Library Bombing Telugu",
     "comment": "ఇంకొన్ని రోజులు ఆలస్యమై ఉంటే ఏమయ్యేది అనుకుంటున్నారు?"},
    {"from": at("flag"), "to": at("smallboats"),
     "title": "గోదాము మీద స్వీడన్ జెండా ఎందుకు? | Chongqing Swedish Warehouse Telugu",
     "comment": "ఒక జెండా ఒక ఖజానాని కాపాడిందంటే నమ్ముతారా?"},
    {"from": at("na"), "to": at("you"),
     "title": "నాన్న చనిపోయినా పెట్టెల దగ్గరే! | Na Zhiliang Story Telugu",
     "comment": "మీరైతే ఇంటికి వెళ్ళేవాళ్ళా, పెట్టెల దగ్గరే ఉండేవాళ్ళా?"},
    {"from": at("count2"), "to": at("onein5"),
     "title": "ఒక్క పెట్టె కూడా పోలేదా? | Forbidden City Treasure Count Telugu",
     "comment": "ఐదో వంతు పెట్టెలు ఎక్కడికి వెళ్ళాయో ఊహించగలరా?"},
]


# one photo, one place: a photo already shown is dropped from a beat that has another shot, or swapped for a plain AI still
POOL = {0: ("old wooden crates with iron bands stacked in a dark warehouse", PALACE),
        1: ("a quiet corner of a vast palace courtyard with red walls and a bare winter tree", PALACE),
        2: ("a busy 1930s river harbour with old steamships and wooden sampans in grey light", "the Huangpu river harbour of Shanghai in the 1930s"),
        3: ("a narrow muddy mountain road winding through steep green hills in mist", "a mountain road in west China in the 1930s"),
        4: ("misty forested mountain slopes with an old tiled temple roof among the trees", "Mount Emei in Sichuan, west China"),
        5: ("a grey sea horizon at dusk with low clouds", "the open sea off the coast of south China"),
        6: ("an old wooden crate with iron corner bands in a quiet dark museum gallery", "a modern dark museum gallery")}
seen = set()
for x in b.beats:
    keep = []
    for sh in x.get("shots") or []:
        name = sh.get("search", "") if not sh.get("still") and not sh.get("footage") else ""
        if name.startswith("File:"):
            base = name.split("#")[0]
            if base in seen:
                if len(x["shots"]) > 1:
                    continue
                subj, sett = POOL[x["chapter"]]
                sh = b.ai(subj, "a quiet still moment", "natural textures, soft shadows", "wide shot, 35 mm lens", setting=sett,
                          light="soft natural light")
            seen.add(base)
        keep.append(sh)
    if x.get("shots"):
        x["shots"] = keep
for x in b.beats:
    sp = (x.get("scene") or {}).get("split")
    if sp:
        seen |= {sp["left"]["search"], sp["right"]["search"]}

for x in b.beats:
    if len(x["search"]) > 80:
        x["search"] = P_GATE
b.write(SLUG, board)

# the warm mid-video ask + the WhatsApp line (CLAUDE.md: run once on the final script)
import subprocess  # noqa: E402
subprocess.run([sys.executable, "-m", "ytauto.cta", f"boards/queue/{SLUG}.json"], cwd=Path(__file__).resolve().parents[1], check=True)
