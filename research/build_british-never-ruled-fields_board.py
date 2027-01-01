"""Builds boards/queue/british-never-ruled-fields.json: the owner's own pick of 1 Jan 2027 (key 2027-01-01:own-325c894d).

    python research/build_british-never-ruled-fields_board.py

HIS WISH: "what if the British didn't conquer India ... say all things that might be possible, like leading in architecture,
money and more fields". The Plassey what-if (boards/queue/british-never-came.json, his pick of 29 Dec) already tells the
hinge, the map, Japan's railway and the drain. THIS one goes field by field, with only what is PROVED of each field around
1700-1820, and keeps the guesses apart and said to be guesses: surgery (the 1794 nose letter, Carpue 1814), steel (wootz =
our word "ukku"), ships (HMS Trincomalee, Bombay 1817, still afloat), city planning and the sky (Jaipur, Jantar Mantar),
cloth and money (Britain's Calico Acts of 1700 and 1721). Ends honest: nobody can know; one gap named; the ship twist.
Nothing here repeats the Plassey script (no Plassey, no rockets, no Maddison, no drain, no railways).

Sources were opened on 1 Jan 2027 (requests / curl). Real people appear only in real archive pictures: no AI likeness.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, geomap, split

SLUG = "british-never-ruled-fields"
b = Board(avoid="any writing, letters, numbers, signs, logos, watermarks, cartoon look, magic glow, light beams, sparks, famous faces, "
                "gore, blood, wounds, injured faces, modern buildings, cars, phones, plastic")
S, C = b.ai, b.claim


def B(key, te, ro, ch, shots=None, scene=None, **k):
    first = next((s["search"] for s in shots or [] if s.get("search") and len(s["search"]) <= 80), "")
    b.beat(key, te, ro, ch, shots, scene, search=first or b.cur["search"], **k)


USED: dict[str, set] = {}
CUTS = [None, 15, 30, 45, 10, 25, 40, 5, 20, 35]
SMALL_CUTS = [None, 15, 25, 10, 20, 5]    # photos of 640 x 480 or 800 x 600: close-ups only up to #25


def _name(name, cut=None):
    """Every shot gets its own picture: a file already used gets the next free close-up ('#15' = a wide cut starting 15% down)."""
    if cut == 0:
        cut = None
    have, cuts = USED.setdefault(name, set()), SMALL_CUTS if name in SMALL else CUTS
    if cut in have or cut not in cuts:
        cut = next(c for c in cuts if c not in have)
    have.add(cut)
    return "File:" + name + (f"#{cut}" if cut is not None else "")


def P(name, cut=None, cue=""):
    """One exact, looked-at Commons file."""
    return {**b.photo(_name(name, cut), cue), "pick": 1}


def F(q, fallback, cue=""):
    return {**b.film(q, _name(fallback), cue), "footage_pick": 1, "pick": 1}


def clip(t0, t1, t2, cam, phys, snd, frm="still"):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm=frm)


# ---- photos (each looked at on a contact sheet, 2027-01-01)
TRI_A, TRI_B = "HMS_Trincomalee_at_Hartlepool_2010_(800x600).jpg", "H.M.S._Trincomalee,_Hartlepool_Maritime_Experience_-_geograph.org.uk_-_1604022.jpg"   # 1605077 and 1605081 are under 500 px wide
TRI_D, TRI_E, TRI_F = "H.M.S._Trincomalee,_Hartlepool_Maritime_Experience_-_geograph.org.uk_-_1605098.jpg", "Captains_cabin_HMS_Trincomalee_geograph.org.uk_1605087_e0de772e-by-Ian-Petticrew.jpg", "HMS_Trincomalee.jpg"
TRI_G = "H.M.S._Trincomalee,_Hartlepool_Maritime_Experience_-_geograph.org.uk_-_1604019.jpg"
TRI_SEA = "Her_Majesty's_Ships_Amphitrite_and_Trincomalee_Beating_out_of_San_Francisco_on_Sepr_23rd_1854_RMG_PY0799.jpg"
WADIA = "Jamsetjee_Bomanjee_Wadia_(1756-1821)_and_Nourojee_Jamsetjee_Wadia_(1774-1860),_Shipbuilders_RAS_01.007-8.jpg"
JM_A, JM_B, JM_C = "Jaipur,_Jantar_Mantar,_Brihat_Samrat_Yantra_(9713595658).jpg", "Jantar_Mantar,_Jaipur_India.jpg", "Jantar_Mantar_at_Jaipur.jpg"
JM_D, JM_E, JM_F = "Jantar_Mantar_in_Jaipur_giant_sundial.jpg", "JaiPrakashYantraJaipur20080213-3.jpg", "Kapali_Yantra.jpg"
JAI_SINGH = "1_Maharaja_Sawai_Jai_Singh_II_ca_1725_Jaipur._British_museum.jpg"
HM_A, HM_B, HM_C = "East_facade_Hawa_Mahal_Jaipur_from_ground_level_(July_2022)_-_img_01.jpg", "Jaipur,_India,_Hawa_Mahal_Palace.jpg", "Hawa_Mahal_on_a_stormy_afternoon.jpg"
CP_A, CP_B, CP_C = "City_Palace,_Jaipur_(edited).jpg", "Chandra_Mahal_Jaipur_(2022_July).jpg", "Jaipur_03-2016_22_City_Palace_complex.jpg"
CARPUE, SUSRUTA = "Joseph_Constantine_Carpue._Stipple_engraving._Wellcome_V0001016.jpg", "Susruta._Pen_drawing._Wellcome_V0006619.jpg"
CORN, MAP1793 = "Cornwallis's_army_marching_towards_Malwakul.jpg", "1793_Faden_Wall_Map_of_India_-_Geographicus_-_India-faden-1793.jpg"
WOOTZ, WATER = "Wootz_Steel_Detail.jpg", "Watered_pattern_on_sword_blade1.Iran.JPG"
FARADAY, FLAB, RI, RI_HALL = "Michael_Faraday_(1791-1867).jpg", "M_Faraday_Lab_H_Moore.jpg", "Royal_Institution_of_Great_Britain.JPG", "Royal_Institution_Lecture_Theatre.jpg"
MASULI = "Musalipatam_Mschilipatnam_port_in_1759.jpg"
CH_A, CH_B, CH_C = "Chintz_Panel_(India),_18th_century_(CH_18481755).jpg", "Chintz_dresses,_Victoria_&_Albert_Museum,_London_-_DSCF0380.JPG", "Chintz_fragment_with_tulips_and_insects.JPG"
CH_E, CH_F, CH_G = "Antique_Palampore_Chintz_Indian_Textile.jpg", "Palempore_aux_paons_(3).jpg", "Kalamkari_Rumal_MET_Rumal_MMA_1928.159.2.jpg"
KALAM, WOOL = "Kalamkari_painting.jpg", "Spinning_and_carding_wool_-_The_costume_of_Yorkshire_(1814),_plate_XXIX,_opposite_69_-_BL.jpg"

SMALL = {TRI_A, TRI_B, TRI_D, TRI_E, TRI_F, TRI_G, JM_F}   # sizes read on their Commons pages, 2027-01-01

# ---- sources (all opened 2027-01-01)
BL = "https://www.bl.uk/stories/blogs/posts/britains-first-nose-job"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/PMC4520582/"           # Freshwater, Aesthetic Surgery Journal 2015 (read with curl)
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4520582/fullTextXML"   # the same paper's full text at Europe PMC (readable by programs)
IIS = "https://dtrinkle.matse.illinois.edu/MatSE584/articles/wootz_advanced_material/wootz_steel.html"   # Srinivasan & Ranganathan, IISc
KIEL = "https://www.tf.uni-kiel.de/matwis/amat/iss/kap_a/advanced/ta_4_2.html"
NAT = "https://www.nature.com/articles/129045a0"
EPS = "https://epsilon.ac.uk/view/faraday/letters/Faraday0114"
DOCK = "https://archive.org/details/in.gov.ignca.4870"                # The Bombay Dockyard and the Wadia Master Builders (1955)
NHS = "https://nationalhistoricships.org.uk/register/497/hms-trincomalee"
RMG = "https://www.rmg.co.uk/collections/objects/rmgc-object-150859"
NMRN = "https://www.nmrn.org.uk/visit-us/hartlepool/hms-trincomalee"
UVIC = "https://bcgenesis.uvic.ca/trincomalee.html"
NASA = "https://science.nasa.gov/earth/earth-observatory/the-first-planned-city-in-india-145509/"
CNN = "https://amp.cnn.com/cnn/travel/article/jaipur-india-planned-city"
INC = "https://www.incredibleindia.gov.in/en/rajasthan/jaipur/jantar-mantar"
SKY = "https://www.skyatnightmagazine.com/space-science/jantar-mantar-jaipur"
JMO = "https://jantarmantar.org/learn/observatories/instruments/samrat/index.html"
VAM = "https://www.vam.ac.uk/exhibitions/chintz"
JBS = "https://www.cambridge.org/core/journals/journal-of-british-studies/article/calico-madams-and-south-sea-cheats-global-trade-finance-and-popular-protest-in-early-hanoverian-england/A42541469AC2D07D56DB379D6B34EFAA"
WMQ = "https://sai.columbia.edu/sites/default/files/content/docs/Eacott - Imperial Compromise_0.pdf"   # Eacott, William and Mary Quarterly 2012

# ---- looks
LONDON = dict(setting="a small wood-panelled London study in the 1790s, tall sash window, oak desk, shelves of leather books", weather="grey drizzle outside the window",
              light="warm light of one candle and dull daylight", grade="natural muted colours, realistic documentary photograph, soft grain",
              people="no people visible", search="File:" + CARPUE)
DECCAN = dict(setting="a village on the Deccan plateau in south India around 1790, mud-brick houses with tiled roofs, tamarind trees, dry red earth", weather="clear dry afternoon",
              light="warm low evening sun", grade="natural colours, realistic documentary photograph, gentle contrast",
              people="Indian villagers in plain cotton dhotis and saris, seen from behind or far away, faces not visible", search="File:" + CORN)
FORGE = dict(setting="an open-air village smithy in the Deccan around 1700, a low round clay furnace, small clay crucible pots, leather bellows, a thatched shade", weather="still dry air",
             light="orange glow of charcoal and soft daylight", grade="natural colours, realistic documentary photograph, deep shadows",
             people="one Indian smith in a white dhoti seen from behind, only his arms and back visible", search="File:" + WOOTZ)
DOCKL = dict(setting="a teak shipyard on the Bombay harbour around 1816, a huge wooden ship hull on a slipway under tall teak sheds, palm trees, calm sea", weather="humid morning haze",
             light="soft early morning sun", grade="natural colours, realistic documentary photograph",
             people="Indian shipwrights in white turbans and dhotis, small and far away, faces not visible", search="File:" + TRI_A)
JAIPUR = dict(setting="Jaipur in Rajasthan around 1730, pink and ochre stone buildings, wide straight streets, city wall and gates, Aravalli hills behind", weather="clear dry sky",
              light="golden morning light", grade="natural colours, realistic documentary photograph",
              people="no people visible", search="File:" + HM_A)
CLOTH = dict(setting="a cotton-painting workshop on the Coromandel coast of south India around 1700, long white cloths drying on bamboo poles by a river", weather="bright breezy day",
             light="clear daylight", grade="natural colours, realistic documentary photograph",
             people="Indian craftsmen in white dhotis, only hands and arms, faces not visible", search="File:" + CH_A)
ENG = dict(setting="a narrow cobbled street in London around 1720, brick houses with small windows, shop signs without letters", weather="cold grey morning",
           light="flat overcast light", grade="muted natural colours, realistic documentary photograph, soft grain",
           people="English people in early eighteenth-century coats and long dresses, far away, faces not visible", search="File:" + CH_B)

# ================= 0: the letter
b.look(**LONDON)
B("open", "లండన్ పత్రికలో ఒక వింత ఉత్తరం అచ్చయింది. ఇండియా నుంచి వచ్చిన ఉత్తరం, సెవెంటీన్ నైంటీ ఫోర్‌లో.",
  "London pathrikalo oka vintha uttharam achchayindhi. India nunchi vachina uttharam, seventeen ninety four lo.", 0,
  [S("an old open printed magazine lying on an oak desk beside a burning candle, its pages blurred and unreadable",
     "a letter from India has just arrived in a London magazine", "candle flame, quill, brass inkpot, folded letter with a red wax seal, rain on the window glass",
     cam="tight close-up, 50 mm lens, low angle across the desk", label="LONDON, 1794",
     **clip("a candle burns beside an open old magazine on a dark oak desk.", "the flame flickers, a thin line of smoke rises.",
            "rain runs down the window behind, the light stays steady to the end.", "locked camera, very slow push in", "only the flame, smoke and rain move",
            "soft rain, a clock ticking"), hero=True)])
B("who", "అందులో ఒక మనిషి కథ ఉంది. అతని పేరు కవాస్జీ, బ్రిటిష్ వాళ్ళ దగ్గర పని చేసేవాడు.",
  "Andhulo oka manishi katha undhi. Athani peru Cowasjee, British vaalla dhaggara pani chesevaadu.", 0,
  [P(MAP1793), P(CORN, cue="బ్రిటిష్")])
B("cut", "ఆ పని చేసినందుకే, టిప్పు సుల్తాన్ సైనికులు అతని ముక్కు కోసేశారు.",
  "Aa pani chesinandhuke, Tippu Sultan sainikulu athani mukku kosesaaru.", 0,
  [P(CORN, 30), S("a dusty army road across the Deccan plateau with bullock carts in a long line, seen from far away",
                  "the army's carts move through dry country in 1791", "wooden cart wheels, white bullocks, dust in the air, palm trees", **DECCAN)])
b.beats[-1]["shots"][1]["inset"] = {"search": _name(CORN), "pick": 1}
B("nose", "కానీ ఉత్తరం అసలు చెప్పింది వేరే. ఒక ఇండియన్, అతనికి కొత్త ముక్కు పెట్టాడు.",
  "Kaani uttharam asalu cheppindhi vere. Oka Indian, athaniki kotha mukku pettaadu.", 0,
  [S("an Indian healer's two hands holding a thin green leaf against a wooden board, small brass bowls of herbs beside it",
     "the healer measures a leaf pattern before his work", "brass bowls, folded cotton cloth, a small clay lamp, palm-leaf bundles",
     people="only the hands and forearms of an old Indian man in a white cotton shirt, no face", **{k: v for k, v in DECCAN.items() if k != "people"},
     label="A NEW NOSE", te="కొత్త ముక్కు")], reveal=True)
b.look(**LONDON)
B("skin", "నుదుటి చర్మంతోనే, అతని ముక్కుని మళ్ళీ తయారు చేశాడని ఆ ఉత్తరం రాసింది.",
  "Nudhuti charmamthone, athani mukkuni malli thayaaru chesaadani aa uttharam raasindhi.", 0,
  [P(SUSRUTA), S("a folded old letter with a broken red wax seal lying on a desk beside a small Indian brass lamp, the writing blurred and unreadable",
                   "the letter that told London about the Indian operation", "red wax, yellowed paper, brass lamp, a quill", cam="tight close-up, 85 mm lens", cue="ఉత్తరం")])
B("twenty", "ఇంకో ఇరవై ఏళ్ళ దాకా, ఇంగ్లాండ్‌లో ఇలాంటి ఆపరేషన్ జరగలేదు. మరి ఎవరు ముందున్నారు?",
  "Inko iravai ella dhaakaa, England lo ilaanti operation jaragaledhu. Mari evaru mundhunnaaru?", 0,
  [S("an empty operating room of a London hospital around 1800, a plain wooden table, a row of steel instruments on a cloth",
     "the room is ready but nobody yet knows this operation", "steel knives on white linen, a basin, tall windows, wooden benches",
     cam="wide establishing shot, 24 mm lens, eye level")])
B("teacher", "అంటే ఆ రోజుల్లో, ఈ ఒక్క విద్యలో మాత్రం, మనం ఇంగ్లాండ్ కంటే ముందున్నాం.",
  "Ante aa rojullo, ee okka vidhyalo maathram, manam England kante mundhunnaam.", 0,
  [P(CARPUE), S("an Indian healer's brass and steel instruments laid in a neat row on a banana leaf, a clay lamp burning beside them",
                  "the tools of an old Indian skill", "small knives, needles, cotton thread, herbs in a bowl", **{**DECCAN, "people": "no people visible"})])
B("q", "ఇప్పుడు ఒక ప్రశ్న. బ్రిటిష్ వాళ్ళు మనల్ని అసలు ఎప్పుడూ పాలించకపోతే?",
  "Ippudu oka prashna. British vaallu manalni asalu eppudu paalinchakapothe?", 0,
  [P(MAP1793, 20), S("a wide empty harbour on the Indian coast at dawn with no foreign ships, only small Indian wooden boats",
                      "an imagined morning in which no foreign fleet ever came", "fishing boats with square sails, calm water, palm trees, morning mist",
                      **{**DOCKL, "people": "no people visible"}, label="WHAT IF?", te="ఒకవేళ...")])
B("fields", "ఆర్కిటెక్చర్, డబ్బు, సైన్స్, వైద్యం... ఈ రంగాల్లో ఇవాళ మనం ఎక్కడ ఉండేవాళ్ళం?",
  "Architecture, dabbu, science, vaidhyam... ee rangaallo ivaala manam ekkada undevaallam?", 0,
  [P(JM_A), P(TRI_A, cue="సైన్స్"), P(CH_A, cue="వైద్యం")])
B("imagined", "ఇది ఊహించిన ప్రశ్న మాత్రమే. కానీ ఆ ఊహ వెనక, నిజమైన ఆధారాలు ఉన్నాయి.",
  "Idhi oohinchina prashna maathrame. Kaani aa ooha venaka, nijamaina aadhaaraalu unnaayi.", 0,
  [P(RI), S("a wooden museum drawer pulled open with an old steel ingot, a palm-leaf bundle and a folded painted cotton cloth resting on felt",
                "real objects that carry the clues", "felt lining, small paper tags without writing, soft museum light", setting="a quiet museum store room", people="no people visible")])
B("humble", "రండి, మీతో పాటు నేనూ, ఒక్కో రంగాన్ని మెల్లగా తిరిగి చూస్తాను.",
  "Randi, meetho paatu nenuu, okko rangaanni mellagaa thirigi choosthaanu.", 0,
  [F("jaipur", HM_A)])
B("path", "ఉక్కు, ఓడలు, వీధులు, ఆకాశం, బట్ట. చివర్లో, ఒక నిజాయితీ జవాబు కూడా ఉంది.",
  "Ukku, odalu, veedhulu, aakaasam, batta. Chivarlo, oka nijaayithii javaabu kooda undhi.", 0,
  scene=check("FIVE FIELDS", ("STEEL", True, 0.6), ("SHIPS", True, 1.4), ("CITIES & SKY", True, 2.2), ("CLOTH & MONEY", True, 3.0)))

# ================= 1: surgery
b.look(**DECCAN)
B("war", "మళ్ళీ కవాస్జీ దగ్గరికి వెళ్దాం. అతనికి ఇది జరిగింది, ఒక పెద్ద యుద్ధం మధ్యలో.",
  "Malli Cowasjee dhaggariki veldhaam. Athaniki idhi jarigindhi, oka pedda yuddham madhyalo.", 1,
  [P(CORN, 10), S("a long column of soldiers and bullock carts crossing a dry plain, tiny in the distance under big clouds",
                   "an army on the move in the Mysore war", "dust clouds, carts, tents far away, rocky hills", cam="wide establishing shot, 24 mm lens, high angle")])
B("mysore", "అది మూడో ఆంగ్లో మైసూర్ యుద్ధం. ఒక వైపు టిప్పు సుల్తాన్, ఇంకో వైపు కంపెనీ సైన్యం.",
  "Adhi moodo Anglo Mysore yuddham. Oka vaipu Tippu Sultan, inko vaipu company sainyam.", 1,
  scene=geomap([([76.69, 12.42], "SRIRANGAPATNA", 0.5), ([77.59, 12.97], "BANGALORE", 1.3), ([80.27, 13.08], "MADRAS", 2.1)]))
B("custom", "ఆ రోజుల్లో ముక్కు కోయడం, శిక్షగా, పగ తీర్చుకోవడానికి కూడా జరిగేది.",
  "Aa rojullo mukku koyadam, shikshagaa, paga theerchukovadaaniki kooda jarigedhi.", 1,
  [S("an empty village court under a huge banyan tree, a low stone platform and a wooden seat",
     "the place where punishments were once announced, now quiet", "hanging banyan roots, a brass pot, dry leaves on the ground", **{**DECCAN, "people": "no people visible"})])
B("centuries", "అందుకే ఇక్కడ, ముక్కుని మళ్ళీ పెట్టే విద్య కూడా, వందల ఏళ్ళుగా మామూలు పనైపోయింది.",
  "Andhuke ikkada, mukkuni malli pette vidhya kooda, vandhala elluga maamuulu panaipoyindhi.", 1,
  [P(SUSRUTA, 45), S("old palm-leaf manuscripts tied with string on a low wooden stand beside a clay lamp",
                      "a healer's family books kept for generations", "palm leaves, brass lamp, cotton cloth wrap, wooden box",
                      cam="tight close-up, 85 mm lens, shallow depth of field", label="CENTURIES OLD", te="వందల ఏళ్ళ విద్య")])
B("sushruta", "ఈ ఆపరేషన్, సుశ్రుత సంహిత అనే చాలా పాత వైద్య గ్రంథంలో రాసి ఉంది.",
  "Ee operation, Sushrutha Samhitha ane chaalaa paatha vaidhya granthamlo raasi undhi.", 1,
  [P(SUSRUTA, 0), P(SUSRUTA, 25, cue="గ్రంథంలో")])
B("age", "అది క్రీస్తు పూర్వం నాటిదని బ్రిటిష్ లైబ్రరీ అంచనా. అంటే దాదాపు రెండున్నర వేల ఏళ్ళు.",
  "Adhi Kreesthu poorvam naatidhani British Library anchanaa. Ante dhaadhaapu rendunnara vela ellu.", 1,
  [S("the tall stone front of a great old library in London at dusk, wide steps, no signs",
     "the archive that keeps the old Indian medical manuscripts", "stone columns, lit windows, wet pavement", **LONDON | {"setting": "central London today, a large modern brick library with a wide courtyard"}),
   ], callout="~2,500 YEARS")
B("families", "పంతొమ్మిదో శతాబ్దం దాకా, ఈ విద్య ఇండియాలో మూడు ప్రాంతాల్లో, కొన్ని కుటుంబాల్లోనే బతికింది.",
  "Panthommidho shathaabdham dhaakaa, ee vidhya Indialo moodu praanthaallo, konni kutumbaallone bathikindhi.", 1,
  [S("an old Indian father's hands guiding a young boy's hands over a folded cotton cloth and a small steel knife",
     "a family skill passed from one generation to the next", "brass bowls, cotton bandages, a clay lamp, herbs on a banana leaf",
     people="only the hands of an old Indian man and a boy of about twelve, no faces"),
   P(SUSRUTA, 35)])
B("hands", "ఒక తరం నుంచి ఇంకో తరానికి, చేతులతోనే నేర్పిన విద్య అది.",
  "Oka tharam nunchi inko tharaaniki, chethulathone nerpina vidhya adhi.", 1,
  [F("india village", CORN)])
b.look(**LONDON)
B("carpue", "ఇప్పుడు లండన్‌కి వెళ్దాం. జోసెఫ్ కార్ప్యూ అనే సర్జన్, ఇలాంటి ఇండియన్ రిపోర్టులు చదివాడు.",
  "Ippudu London ki veldhaam. Joseph Carpue ane surgeon, ilaanti Indian reportlu chadhivaadu.", 1,
  [P(CARPUE, 0), S("a London surgeon's desk covered with letters and printed reports from India, a candle and spectacles on top, the writing blurred",
                     "the surgeon reads the Indian reports", "letters, spectacles, candle, a human skull model", cue="రిపోర్టులు")])
B("1814", "ఎయిటీన్ ఫోర్టీన్ అక్టోబర్‌లో, ఒక ఆర్మీ ఆఫీసర్‌కి, అదే పద్ధతిలో ముక్కు పెట్టాడు.",
  "Eighteen fourteen October lo, oka army officer ki, adhe paddhathilo mukku pettaadu.", 1,
  [S("a surgeon's hands in white cuffs laying out steel instruments on a linen cloth beside a wooden operating chair",
     "the minutes before the first such operation in Britain", "steel knives, silk thread, a basin of water, a candle", label="OCTOBER 1814"),
   P(CARPUE, 35)])
B("mercury", "ఆ ఆఫీసర్ ముక్కు, లివర్ జబ్బుకి ఏళ్ళ తరబడి వాడిన పాదరసం మందులతో కూలిపోయింది.",
  "Aa officer mukku, liver jabbuki ella tharabadi vaadina paadharasam mandhulatho koolipoyindhi.", 1,
  [S("small old glass medicine bottles of silver-grey mercury pills on a wooden shelf in a London apothecary around 1810", "the medicine that ruined the officer's nose",
     "glass bottles, a brass spoon, a mortar and pestle, dust in the light", cam="medium shot, 35 mm lens, eye level")])
B("15min", "ఆపరేషన్ పదిహేను నిమిషాలు. అప్పటికి మత్తుమందు అనేదే లేదు.",
  "Operation padhihenu nimishaalu. Appatiki matthumandhu anedhe ledhu.", 1,
  [S("a brass pocket watch lying open on a white linen cloth beside a steel surgical knife",
     "fifteen minutes measured without any anaesthetic", "polished brass, fine chain, linen folds, drops of water, no blood",
     cam="tight close-up, 85 mm lens, shallow depth of field", label="15 MINUTES", te="పదిహేను నిమిషాలు",
     **clip("an open brass pocket watch lies on white linen beside a steel knife.", "the second hand moves slowly, candle light flickers on the brass.",
            "the watch keeps ticking, nothing else moves, the light stays steady to the end.", "locked macro camera, very slow push in",
            "only the watch hand and the candle light move", "a loud ticking watch, a quiet room"))])
B("three", "మూడు రోజుల తర్వాత కట్టు విప్పారు. పక్కనే ఉన్న పేషెంట్ ఫ్రెండ్ అరిచాడు.",
  "Moodu rojula tharvaatha kattu vippaaru. Pakkane unna patient friend arichaadu.", 1,
  [S("a rolled white bandage and a pair of scissors on a side table by a window, morning light", "the day the bandage comes off",
     "linen bandage, steel scissors, a glass of water, a chair with a coat over it", cam="medium shot, 35 mm lens, eye level")])
B("mygod", "మై గాడ్, దేర్ ఈజ్ ఎ నోస్! అంటే... దేవుడా, నిజంగా ముక్కు వచ్చేసింది!",
  "My God, there is a nose! Ante... dhevudaa, nijamgaa mukku vachesindhi!", 1,
  [P(CARPUE, 45)], reveal=True)
B("first", "అదే బ్రిటన్‌లో జరిగిన మొదటి ప్లాస్టిక్ సర్జరీ అని, బ్రిటిష్ లైబ్రరీ రాసింది.",
  "Adhe Britain lo jarigina modhati plastic surgery ani, British Library raasindhi.", 1,
  [F("london", RI), P(RI_HALL)])
B("book", "ఎయిటీన్ సిక్స్టీన్‌లో ఆయన ఒక పుస్తకం రాశాడు. అందులో ఇండియన్ పద్ధతి, ఇటాలియన్ పద్ధతి రెండూ ఉన్నాయి.",
  "Eighteen sixteen lo aayana oka pusthakam raasaadu. Andhulo Indian paddhathi, Italian paddhathi rendoo unnaayi.", 1,
  [S("an old leather-bound medical book lying open on a desk, its pages blurred, a hand-coloured engraving of a face in profile",
     "the 1816 book that spread the method", "leather binding, yellowed paper, a magnifying glass, a quill", label="1816")])
B("germany", "ఇది ఇక్కడితో ఆగలేదు. ఆ పుస్తకం తర్వాత, జర్మనీలో ఒక సర్జన్ ఇదే పనిని ముందుకు తీసుకెళ్ళాడు.",
  "Idhi ikkaditho aagaledhu. Aa pusthakam tharvaatha, Germany lo oka surgeon idhe panini mundhuku theesukellaadu.", 1,
  [S("a quiet nineteenth-century German university street with stone buildings and a church tower, early morning",
     "the method moves on to Berlin", "cobbles, gas lamps, bare trees, a horse cart far away", **{**LONDON, "setting": "a street in Berlin around 1820, stone university buildings"})])
B("plastic", "ప్లాస్టిక్ సర్జరీ అనే పేరు పెట్టింది కూడా, ఆయనే అని చెబుతారు.",
  "Plastic surgery ane peru pettindhi kooda, aayane ani chebuthaaru.", 1,
  [S("an old German medical textbook page corner with a small engraved nose diagram, beside steel instruments, the printed words blurred", "a new name for an old skill",
     "yellowed paper, a steel probe, a reading glass", cam="tight close-up, 85 mm lens", **{**LONDON, "setting": "a surgeon's desk in Berlin around 1820"})])
B("italy", "ఇటలీలో కూడా, పదహారో శతాబ్దంలో ఒక సర్జన్, ఇలాంటి ముక్కు ఆపరేషన్లు చేశాడు.",
  "Italy lo kooda, padhahaaro shathaabdhamlo oka surgeon, ilaanti mukku operationlu chesaadu.", 1,
  [S("a sixteenth-century Italian university courtyard in Bologna with brick arches and a stone well, quiet afternoon", "the Italian branch of the story",
     "red brick arcades, a stone well, pigeons, long shadows", **{**LONDON, "setting": "Bologna in Italy around 1590, brick arcades"})])
B("arabic", "మన పద్ధతి, అరబిక్ అనువాదాల ద్వారా అక్కడికి చేరి ఉండొచ్చని, బ్రిటిష్ లైబ్రరీ రాసింది.",
  "Mana paddhathi, Arabic anuvaadhaala dhvaaraa akkadiki cheri undochchani, British Library raasindhi.", 1,
  [S("an old Arabic manuscript lying open beside a palm-leaf manuscript on a low wooden reading stand, a brass lamp glowing", "two old books, one idea travelling",
     "ink pots, reed pens, silk cloth, the writing blurred and unreadable", cam="tight close-up, 85 mm lens", label="VIA ARABIC", te="అరబిక్ ద్వారా")])
B("doubt", "కానీ ఒక్క మాట. ఒక సర్జరీ చరిత్రకారుడు, ఆ ఇండియా కథని పూర్తిగా నమ్మలేమన్నాడు.",
  "Kaani okka maata. Oka surgery charithrakaarudu, aa India kathani poorthigaa nammalemannaadu.", 1,
  [S("a modern reading room with a researcher's hands turning the pages of an old bound journal under a lamp", "a historian checks the old story",
     "a desk lamp, white cotton gloves, pencil notes, old bound volumes", people="only the hands of a researcher in white cotton gloves, no face",
     setting="a quiet modern library reading room with long wooden tables", label="DOUBT", te="అనుమానం")])
B("honest", "ఆ ఉత్తరం పత్రికలో వచ్చింది నిజం. కథలోని ప్రతి వివరం మాత్రం, రుజువు కాలేదు.",
  "Aa uttharam pathrikalo vachindhi nijam. Kathaloni prathi vivaram maathram, rujuvu kaaledhu.", 1,
  scene=check("WHAT IS PROVED", ("LETTER PRINTED, 1794", True, 0.5), ("LONDON OPERATION, 1814", True, 1.5), ("EVERY DETAIL OF THE STORY", False, 2.6)))
b.look(**DECCAN)
B("ifmed", "ఇప్పుడు ఊహ. ఈ కుటుంబాల విద్య, పెద్ద మెడికల్ కాలేజీలుగా ఎదిగి ఉంటే?",
  "Ippudu ooha. Ee kutumbaala vidhya, pedda medical college luga edhigi unte?", 1,
  [S("an imagined stone medical college in an Indian town, a courtyard with a neem tree, students' sandals at the door",
     "what a family craft might have grown into", "stone arches, neem tree, brass bells, rows of palm-leaf books", **{**DECCAN, "people": "no people visible"},
     label="IMAGINED", te="ఊహ మాత్రమే")])
B("world", "ప్లాస్టిక్ సర్జరీ కోసం ప్రపంచం, మన ఊళ్ళకే వచ్చేదేమో. కానీ ఇది మన ఊహ అంతే.",
  "Plastic surgery kosam prapancham, mana oollake vachedhemo. Kaani idhi mana ooha anthe.", 1,
  [F("india sunrise", MAP1793)])
B("lump", "ఆ ఉత్తరం వచ్చిన మరుసటి ఏడాదే, లండన్‌కి ఇంకో సర్‌ప్రైజ్ చేరింది. ఒక ఉక్కు ముక్క.",
  "Aa uttharam vachina marusati edaadhe, London ki inko surprise cherindhi. Oka ukku mukka.", 1,
  [P(WOOTZ, 0)])

# ================= 2: steel
b.look(**FORGE)
B("1795", "సెవెంటీన్ నైంటీ ఫైవ్. లండన్ రాయల్ సొసైటీ పత్రికలో, ఒక పేపర్ అచ్చయింది.",
  "Seventeen ninety five. London Royal Society pathrikalo, oka paper achchayindhi.", 2,
  [P(RI, 20), S("a small dark grey cake-shaped lump of steel on a white sheet of paper beside a brass balance", "the Indian steel sample reaches London",
                "brass scales, glass jars, a wooden desk, soft window light", cam="tight close-up, 85 mm lens", **{**LONDON, "search": "File:" + WOOTZ},
                label="1795")])
B("bombay", "విషయం, బొంబాయిలో తయారయ్యే ఒక ఉక్కు. దాన్ని అక్కడ వూట్జ్ అంటారని రాశారు.",
  "Vishayam, Bombay lo thayaarayye oka ukku. Dhaanni akkada wootz antaarani raasaaru.", 2,
  [P(WOOTZ, 20), P(WATER, cue="వూట్జ్")])
B("name", "ఆ వింత పేరు ఎక్కడిది? ఇక్కడే మనకి ఒక తెలుగు షాక్.",
  "Aa vintha peru ekkadidhi? Ikkade manaki oka Telugu shock.", 2,
  [S("a glowing orange lump of steel just lifted out of a clay crucible with iron tongs, held in the air", "the moment the steel comes out",
     "charcoal embers, broken clay pot, iron tongs, smoke", **clip("iron tongs hold a glowing lump of steel above a low clay furnace.",
     "the lump glows orange and slowly darkens at the edges, smoke curls up.", "the steel keeps cooling, the tongs stay still, the light stays steady to the end.",
     "locked camera, slow push in", "only the glow, smoke and embers change", "crackling charcoal, a soft hiss"))])
B("ukku", "దిమ్మతిరిగే నిజం. వూట్జ్ అంటే మరేం కాదు... మన తెలుగు మాట, ఉక్కు!",
  "Dhimmathirige nijam. Wootz ante marem kaadhu... mana Telugu maata, ukku!", 2,
  [S("a big plain dark steel ingot standing upright on a smith's wooden block, a white cloth behind it", "the word behind the name",
     "hammer marks on the steel, wood grain, charcoal dust", cam="medium shot, 35 mm lens, eye level", label="WOOTZ = UKKU", te="ఉక్కు")], reveal=True)
B("iisc", "కన్నడంలోనూ అదే మాట అని, బెంగళూరు ఐ ఐ ఎస్ సి సైంటిస్ట్స్ రాశారు.",
  "Kannadamlonuu adhe maata ani, Bengaluru I I S C scientists raasaaru.", 2,
  [P(WOOTZ, 40)])
B("misspell", "అంటే ఇంగ్లీష్ వాళ్ళు, మన మాటనే మార్చి పలికారు. మరి ఆ ఉక్కులో అంత స్పెషల్ ఏముంది?",
  "Ante English vaallu, mana maatane maarchi palikaaru. Mari aa ukkulo antha special emundhi?", 2,
  [F("blacksmith", WOOTZ)])
B("carbon", "ఆ ఉక్కులో, ఒకటి నుంచి రెండు శాతం కార్బన్ ఉంటుంది. అదే దాని అసలు బలం.",
  "Aa ukkulo, okati nunchi rendu shaatham carbon untundhi. Adhe dhaani asalu balam.", 2,
  [S("a broken clay crucible pot lying in grey ash, a small shining steel button inside it", "what the crucible gives after the fire",
     "cracked red clay, ash, charcoal bits, a smith's iron tongs", label="1-2% CARBON", te="కార్బన్"), P(WATER, 30)], callout="1-2%")
B("damascus", "దీనితోనే, పేరుపొందిన డమాస్కస్ కత్తులు చేశారని నమ్మకం.",
  "Dheenithone, perupondhina Damascus katthulu chesaarani nammakam.", 2,
  [P(WATER, 0), P(WATER, 45, cue="కత్తులు")])
B("gauze", "ఆ కత్తి, గాల్లో పడుతున్న సన్నటి రుమాలుని కూడా రెండుగా కోసేదట.",
  "Aa katthi, gaallo paduthunna sannati rumaaluni kooda rendugaa kosedhata.", 2,
  [S("a thin white silk scarf floating down in the air in front of a curved steel sword blade held still", "the old claim about the blade",
     "wavy pattern on the steel, dark background, the scarf's soft folds", cam="medium shot, 50 mm lens", people="only a hand on the sword grip, no face",
     setting="a dark plain room with a stone wall", light="one soft side light")])
B("export", "యూరప్, చైనా, అరబ్ దేశాలు... దక్షిణ ఇండియా ఉక్కు, ఇవన్నీ చేరేదని పాత రాతలు చెబుతాయి.",
  "Europe, China, Arab dheshaalu... dhakshina India ukku, ivannii cheredhani paatha raathalu chebuthaayi.", 2,
  [S("a wooden merchant ship's deck piled with small round steel cakes in straw baskets, a calm blue sea around", "Indian steel sails abroad",
     "straw baskets, ropes, wooden crates, gulls", **{**DOCKL, "people": "no people visible"})])
B("edrisi", "పన్నెండో శతాబ్దంలో ఒక అరబ్ రచయిత రాశాడు. ఇండియన్ ఉక్కు అంచుని మించింది, ఎక్కడా దొరకదని.",
  "Pannendo shathaabdhamlo oka Arab rachayitha raasaadu. Indian ukku anchuni minchindhi, ekkadaa dhorakadhani.", 2,
  [S("a steel sword edge catching the light in close-up, a fine wavy pattern in the metal, dark background", "the edge the Arab writer praised",
     "wavy grain in the steel, a razor edge, a soft reflection", cam="tight close-up, 85 mm lens", label="12TH CENTURY", people="no people visible",
     setting="a dark plain room", light="one soft side light")])
B("persia", "పదిహేడో శతాబ్దం చివర్లో, వేలకు వేల ఉక్కు ముద్దలు, కోరమాండల్ తీరం నుంచి పర్షియాకి వెళ్ళేవి.",
  "Padhihedho shathaabdham chivarlo, velaku vela ukku mudhdhalu, Coromandel theeram nunchi Persia ki vellevi.", 2,
  scene=geomap([([81.14, 16.17], "COROMANDEL COAST", 0.4), ([51.42, 35.69], "PERSIA", 1.6)], [([81.14, 16.17], [51.42, 35.69], 2.2)]))
B("scale", "అంటే ఇంగ్లాండ్ ఫ్యాక్టరీల కంటే ముందే, ఇక్కడ దాదాపు ఇండస్ట్రీ స్థాయిలో ఉక్కు తయారైంది.",
  "Ante England factoryla kante mundhe, ikkada dhaadhaapu industry sthaayilo ukku thayaaraindhi.", 2,
  [P(MASULI), S("a row of many low clay furnaces smoking side by side in a village yard, seen from a little hill", "the steel work on a big scale",
                "smoke columns, stacks of charcoal, clay pots drying in rows", cam="wide establishing shot, 24 mm lens, high angle",
                people="many small Indian workers in white dhotis far away, faces not visible")])
B("golconda", "ఉక్కు తయారైన చోట్లలో, మన గోల్కొండ పేరు కూడా ఉంది.",
  "Ukku thayaaraina chotlalo, mana Golconda peru kooda undhi.", 2,
  [F("golconda fort", MAP1793)])
B("hyderabad", "హైదరాబాద్ ప్రాంతంలో అలాంటి ఎన్నో పాత సైట్లని, రీసెర్చర్లు వెతికి రాశారు.",
  "Hyderabad praanthamlo alaanti enno paatha sitelni, researcherlu vethiki raasaaru.", 2,
  [S("a dry field on the Deccan plateau with a small mound of broken red clay crucible pieces and grey slag", "the traces of old steel work today",
     "broken clay pots, black slag lumps, dry grass, granite boulders", **{**DECCAN, "people": "no people visible"}, label="HYDERABAD REGION")])
b.look(**LONDON)
B("hadfield", "నైంటీన్ ట్వెల్వ్‌లో ఒక బ్రిటిష్ స్టీల్ ఎక్స్‌పర్ట్ కూడా తేల్చి చెప్పాడు. యూరప్ పాత స్టీల్ కంటే, మన వూట్జ్ చాలా మెరుగు.",
  "Nineteen twelve lo oka British steel expert kooda thelchi cheppaadu. Europe paatha steel kante, mana wootz chaalaa merugu.", 2,
  [P(WATER, 20)])
B("faraday", "మైకేల్ ఫారడే అనే పెద్ద సైంటిస్ట్, లండన్‌లో మన ఉక్కు మీద పడ్డాడు.",
  "Michael Faraday ane pedda scientist, London lo mana ukku meedha paddaadu.", 2,
  [P(FARADAY), P(FLAB, cue="సైంటిస్ట్")])
B("1819", "ఎయిటీన్ నైంటీన్‌లో, ఇండియన్ వూట్జ్ ఎలా తయారైందో, ఆయన ఒక పేపర్ రాశాడు.",
  "Eighteen nineteen lo, Indian wootz elaa thayaaraindho, aayana oka paper raasaadu.", 2,
  [P(FLAB, 30), S("a small steel bar being weighed on brass scales in a candle-lit laboratory, glass bottles behind", "Faraday studies the Indian steel",
                     "brass scales, glass flasks, a steel bar, notes without readable writing", label="1819")])
B("copy", "ఒక కత్తుల వ్యాపారితో కలిసి, అదే ఉక్కుని ల్యాబ్‌లో కాపీ చేయాలని చూశాడు.",
  "Oka katthula vyaapaarithoo kalisi, adhe ukkuni lab lo copy cheyaalani choosaadu.", 2,
  [S("glass flasks, a small furnace and steel bars on a laboratory bench in the 1810s", "two men try to copy the Indian steel",
     "glass retorts, brass tongs, a small brick furnace, dark bottles on shelves", label="COPY?", te="కాపీ")])
B("letter", "ఒక ఉత్తరంలో, తమ ఉక్కు బెస్ట్ బొంబాయి వూట్జ్ అంత బాగుందని, గర్వంగా రాశాడు.",
  "Oka uttharamlo, thama ukku best Bombay wootz antha baagundhani, garvamgaa raasaadu.", 2,
  [P(FARADAY, 30), S("a folded handwritten letter and a steel penknife on a desk, the writing blurred and unreadable", "the 1820 letter",
                      "ink, wax seal, steel blade, quill", cam="tight close-up, 85 mm lens")])
B("wrong", "కానీ కథ అడ్డం తిరిగింది. వాళ్ళ లెక్క తప్పని, తర్వాత తేలింది.",
  "Kaani katha addam thirigindhi. Vaalla lekka thappani, tharvaatha thelindhi.", 2,
  [P(FLAB, 0)], reveal=True)
B("alum", "అల్యూమినియం కలిపితే ఆ గుణం వస్తుందనుకున్నారు. అది నిజం కాదు. మరి మన కొలిమిలు ఏమయ్యాయి?",
  "Aluminium kalipithe aa gunam vasthundhanukunnaaru. Adhi nijam kaadhu. Mari mana kolimilu emayyaayi?", 2,
  [S("a broken small steel bar and a crucible on a laboratory bench, notes with crossed-out lines blurred beside them", "the wrong answer",
     "broken steel, glass flasks, a brass tong, ink notes", **LONDON)])
b.look(**FORGE)
B("lost", "కత్తులు చేసిన మన పాత కేంద్రాల్లో, ఒక్కటి కూడా ఇవాళ మిగల్లేదు. అంతా కుప్పకూలిపోయింది.",
  "Katthulu chesina mana paatha kendhraallo, okkati kooda ivaala migalledhu. Anthaa kuppakoolipoyindhi.", 2,
  [S("a cold abandoned village smithy, a broken clay furnace full of leaves, a rusty pair of tongs on the ground", "what is left of the old steel centres",
     "dry leaves, cracked clay, rust, a fallen thatch roof", people="no people visible", label="NONE SURVIVE", te="ఒక్కటీ మిగల్లేదు")])
B("ifsteel", "ఊహ చేద్దాం. ఆ కొలిమిలు ఆగకుండా, పెద్ద ఫ్యాక్టరీలుగా మారి ఉంటే?",
  "Ooha cheddhaam. Aa kolimilu aagakundaa, pedda factorylugaa maari unte?", 2,
  [S("an imagined large steel works built in Indian stone architecture beside a river, chimneys with thin smoke, morning haze", "a steel town that never was",
     "stone arches, tiled roofs, river boats carrying steel bars", people="no people visible", cam="wide establishing shot, 24 mm lens",
     label="IMAGINED", te="ఊహ")])
B("steelworld", "మంచి స్టీల్ కోసం ప్రపంచం, మన దగ్గరికే వచ్చేదేమో. ఇది రుజువు కాదు, ఒక ఆలోచన అంతే.",
  "Manchi steel kosam prapancham, mana dhaggarike vachedhemo. Idhi rujuvu kaadhu, oka aalochana anthe.", 2,
  [F("steel", WOOTZ)])
B("tobombay", "ఉక్కు ఒక్కటే కాదు. అదే బొంబాయిలో, ఇంకో పెద్ద పని జరుగుతోంది.",
  "Ukku okkate kaadhu. Adhe Bombay lo, inko pedda pani jaruguthondhi.", 2,
  scene=geomap([([78.40, 17.38], "GOLCONDA", 0.4), ([72.84, 18.94], "BOMBAY", 1.6)], [([78.40, 17.38], [72.84, 18.94], 2.0)]))

# ================= 3: ships
b.look(**DOCKL)
B("dock", "బొంబాయి డాక్‌యార్డ్. అక్కడ మాస్టర్ బిల్డర్లు, వాడియా అనే ఒక పార్సీ కుటుంబం.",
  "Bombay dockyard. Akkada master builderlu, Wadia ane oka Parsi kutumbam.", 3,
  [S("a huge wooden warship hull on a slipway under a tall shed of rough teak beams, beside a calm harbour", "the Bombay dockyard at work",
     "scaffolding, stacks of teak planks, ropes, palm trees, small boats", label="BOMBAY DOCKYARD",
     **clip("a huge wooden ship hull stands on a slipway under a tall teak shed by the sea.", "morning mist drifts slowly past the hull, water ripples below.",
            "the mist keeps drifting, nothing else moves, the light stays steady to the end.", "locked wide camera, very slow push in",
            "only the mist and the water move", "sea gulls, distant hammering, soft waves")), P(WADIA, cue="వాడియా")])
B("150", "దాదాపు నూట యాభై ఏళ్ళు, తరతరాలుగా, ఆ కుటుంబమే అక్కడ ఓడలు కట్టింది.",
  "Dhaadhaapu noota yaabhai ellu, tharatharaalugaa, aa kutumbame akkada odalu kattindhi.", 3,
  [P(WADIA, 0), P(WADIA, 30)], callout="1736-1884")
B("navy", "ఆ ఓడలు ఎవరి కోసం? ఆశ్చర్యం... బ్రిటిష్ రాయల్ నేవీ కోసం.",
  "Aa odalu evari kosam? Aashcharyam... British Royal Navy kosam.", 3,
  [P(TRI_SEA, 20)], reveal=True)
B("jamsetjee", "జంషెట్జీ బొమన్జీ వాడియా. ఆయన కట్టిన ఓడలు, బలానికి, సముద్రంలో నిలకడకి పేరుపొందాయి.",
  "Jamsetjee Bomanjee Wadia. Aayana kattina odalu, balaaniki, samudhramlo nilakadaki perupondhaayi.", 3,
  [P(WADIA, 15), F("sailing ship", TRI_F)])
B("1816", "ఎయిటీన్ సిక్స్టీన్‌లో, ఆయన చూసుకుంటుండగా, ఒక కొత్త యుద్ధ నౌక మొదలైంది.",
  "Eighteen sixteen lo, aayana choosukuntundagaa, oka kotha yuddha nouka modhalaindhi.", 3,
  [S("the bare ribs of a big wooden ship keel on a slipway, teak frames rising like a skeleton, morning mist", "the keel of a new frigate is laid",
     "teak frames, wooden wedges, ropes, a harbour behind", label="1816")])
B("nail", "ఓడ పని మొదలయ్యే రోజు, దాని కీల్‌లో ఒక వెండి మేకు కొట్టేవాళ్ళు. ఇది బొంబాయి పద్ధతి.",
  "Oda pani modhalayye roju, dhaani keel lo oka vendi meku kottevaallu. Idhi Bombay paddhathi.", 3,
  [S("a shining silver nail being driven into a thick teak ship keel with a wooden mallet, wood shavings around", "the silver nail ceremony",
     "teak grain, a silver nail head, a wooden mallet, flower garlands on the keel", people="only an Indian shipwright's hands, no face",
     cam="tight close-up, 85 mm lens", label="SILVER NAIL", te="వెండి మేకు")])
B("shipname", "దాని పేరు ట్రింకోమలీ. నలభై ఆరు ఫిరంగుల యుద్ధ నౌక. కానీ దాని ప్లాన్లు ఎక్కడ?",
  "Dhaani peru Trincomalee. Nalabhai aaru phirangula yuddha nouka. Kaani dhaani planlu ekkada?", 3,
  [P(TRI_D), P(TRI_B, cue="యుద్ధ")], callout="46 GUNS")
B("plans", "ట్రింకోమలీ ప్లాన్లు, సముద్రంలో మునిగిపోయాయి! ఒక విచిత్రమైన కష్టం.",
  "Trincomalee planlu, samudhramlo munigipoyaayi! Oka vichithramaina kashtam.", 3,
  [S("rolled paper ship plans tied with ribbon floating in dark sea water among broken wooden planks", "the plans are lost at sea",
     "floating rope, splintered wood, grey water", people="no people visible", setting="the open Atlantic ocean", weather="grey stormy sky",
     light="dim grey light", label="PLANS LOST", te="ప్లాన్లు మునిగాయి",
     **clip("rolled paper plans float among broken planks on dark sea water.", "small waves lift and lower the floating plans.",
            "the plans drift slowly, the light stays steady to the end.", "locked camera from just above the water", "only the water and the floating things move",
            "waves, wind"))])
B("java", "ప్లాన్లు తెస్తున్న ఓడని, ఒక అమెరికన్ యుద్ధ నౌక కొట్టి ముంచేసింది.",
  "Planlu thesthunna odani, oka American yuddha nouka kotti munchesindhi.", 3,
  [P(TRI_SEA, 40)])
B("twoyears", "రెండో సెట్ ప్లాన్లు, రెండేళ్ళ తర్వాత గానీ ఇండియాకి రాలేదు.",
  "Rendo set planlu, rendella tharvaatha gaanii India ki raaledhu.", 3,
  [S("an empty shipyard slipway in Bombay with piled teak frames waiting under a shed, a monsoon sky", "two years of waiting for the plans",
     "idle teak timbers, coiled ropes, puddles, palm trees", **{**DOCKL, "people": "no people visible", "weather": "monsoon clouds"})])
B("oak", "ఇంగ్లాండ్ ఇలాంటి నలభై ఏడు ఓడల్లో, దాదాపు అన్నీ ఓక్ చెక్కతోనే కట్టింది.",
  "England ilaanti nalabhai edu odallo, dhaadhaapu annii oak chekkathone kattindhi.", 3,
  scene=split(_name(TRI_B), "OAK: ENGLAND", _name(TRI_SEA), "TEAK: BOMBAY"))
B("teak", "కానీ బొంబాయి ఓడలు మాత్రం, మలబార్ టేకుతో. అదే వాటి సీక్రెట్.",
  "Kaani Bombay odalu maathram, Malabar teak tho. Adhe vaati secret.", 3,
  [S("thick golden-brown teak planks stacked in a dry shed, their grain shining in a shaft of sun", "the wood that made the difference",
     "oily teak grain, adze marks, wood shavings on the floor", cam="tight close-up, 85 mm lens", label="MALABAR TEAK", te="మలబార్ టేకు")])
B("courier", "ఆ రోజుల్లో బొంబాయి పేపర్ ఒకటి, గర్వంగా ఇలా రాసింది.",
  "Aa rojullo Bombay paper okati, garvamgaa ilaa raasindhi.", 3,
  [S("a folded 1808 Bombay newspaper lying on a teak table beside a cup of tea, its print blurred and unreadable", "the Bombay paper's proud line",
     "newsprint, a brass cup, teak grain, morning light", cam="tight close-up, 85 mm lens", **{**DOCKL, "people": "no people visible"})])
B("rival", "మన ఇండియన్ టేకు, బ్రిటిష్ ఓక్ కీర్తికే పోటీ ఇస్తుందని. మరి ఆ ఓడ ఎప్పుడు నీళ్ళలోకి దిగింది?",
  "Mana Indian teak, British oak keerthike poti isthundhani. Mari aa oda eppudu neellaloki dhigindhi?", 3,
  [P(TRI_G, 0), P(TRI_D, 30)])
B("launch", "ఎయిటీన్ సెవెంటీన్, అక్టోబర్ పన్నెండు. ట్రింకోమలీ బొంబాయి నీళ్ళలోకి దిగింది.",
  "Eighteen seventeen, October pannendu. Trincomalee Bombay neellaloki dhigindhi.", 3,
  [S("a big new wooden frigate sliding slowly down the slipway into calm harbour water, small boats waiting", "launch day at Bombay",
     "ropes, waves spreading from the hull, flags without symbols, palm trees", label="12 OCT 1817", cam="wide establishing shot, 24 mm lens")])
B("portsmouth", "ఎయిటీన్ నైంటీన్‌లో, అది సముద్రం దాటి, ఇంగ్లాండ్‌లోని పోర్ట్స్‌మౌత్ చేరింది.",
  "Eighteen nineteen lo, adhi samudhram dhaati, England loni Portsmouth cherindhi.", 3,
  [F("sailing ship sea", TRI_SEA), P(TRI_F, cue="పోర్ట్స్‌మౌత్")])
B("ifships", "ఇప్పుడు ఊహ. ఇలాంటి డాక్‌యార్డులు, మన రాజుల చేతుల్లోనే పెరిగి ఉంటే?",
  "Ippudu ooha. Ilaanti dockyardlu, mana raajula chethullone perigi unte?", 3,
  [S("an imagined busy Indian harbour of the 1820s full of teak sailing ships flying plain saffron pennants, stone warehouses behind", "a fleet that might have been",
     "many tall masts, plain saffron cloth pennants without symbols, stone quays", cam="wide establishing shot, 24 mm lens, high angle", label="IMAGINED", te="ఊహ")])
B("rivalships", "ఓడల తయారీలో మనం, ప్రపంచానికే పోటీ ఇచ్చేవాళ్ళమేమో.",
  "Odala thayaareelo manam, prapanchaanike poti ichevaallamemo.", 3,
  [F("ocean waves", TRI_A)])
B("later", "కానీ ఈ ఓడ కథ ఇక్కడ అయిపోలేదు. దాని అసలు ట్విస్ట్, చివర్లో చెబుతాను.",
  "Kaani ee oda katha ikkada ayipoledhu. Dhaani asalu twist, chivarlo chebuthaanu.", 3,
  [S("a big teak frigate sailing on a calm sea at sunset, seen from far away, sails full", "the ship sails into the rest of the story",
     "full white sails, golden water, a few gulls", **{**DOCKL, "people": "no people visible", "setting": "the open Arabian Sea"})])

# ================= 4: cities and the sky
b.look(**JAIPUR)
B("land", "ఒక నగరం మొత్తాన్ని, కట్టక ముందే పేపర్ మీద గీశారు. అది మన జైపూర్.",
  "Oka nagaram motthaanni, kattaka mundhe paper meedha geesaaru. Adhi mana Jaipur.", 4,
  [S("a large old hand-drawn city plan on cloth spread on a stone floor, a square grid of streets, brass weights on its corners", "the city is drawn before it is built",
     "ink lines, brass compass, a wooden ruler, a reed pen", cam="high three-quarter angle, 28 mm lens", label="A CITY ON PAPER")])
B("jaisingh", "సెవెంటీన్ ట్వంటీలలో, రాజా సవాయ్ జై సింగ్, జైపూర్ నగరాన్ని కట్టించాడు.",
  "Seventeen twenty lalo, Raja Sawai Jai Singh, Jaipur nagaraanni kattinchaadu.", 4,
  [P(JAI_SINGH), P(CP_C, cue="జైపూర్")])
B("vidyadhar", "ఆయనకి తోడు, విద్యాధర్ భట్టాచార్య అనే ఒక ఇండియన్ ఆర్కిటెక్ట్.",
  "Aayanaki thodu, Vidhyaadhar Bhattacharya ane oka Indian architect.", 4,
  [P(JAI_SINGH, 30)])
B("grid", "వీధులు నేరుగా, ఒకదాన్ని ఒకటి సరిగ్గా లంబంగా దాటుతాయి. చెస్ బోర్డ్ లాగా.",
  "Veedhulu neruga, okadhaanni okati sariggaa lambamgaa dhaatuthaayi. Chess board laagaa.", 4,
  [F("jaipur", HM_B), P(HM_B, 30)])
B("nine", "నగరాన్ని తొమ్మిది భాగాలుగా విభజించారు. ఒక్కో భాగం, ఒక గ్రహానికి గుర్తు.",
  "Nagaraanni thommidhi bhaagaalugaa vibhajinchaaru. Okko bhaagam, oka grahaaniki gurthu.", 4,
  scene=check("JAIPUR PLAN", ("9 SQUARES", True, 0.5), ("STRAIGHT STREETS", True, 1.4), ("CITY WALL", True, 2.3)))
B("vastu", "దీనికి ఆధారం, వాస్తు శాస్త్రం అనే పాత ఇండియన్ గ్రంథం అని, నాసా పేజీ రాసింది.",
  "Dheeniki aadhaaram, Vaasthu Shaasthram ane paatha Indian grantham ani, NASA pagee raasindhi.", 4,
  [P(CP_A), P(CP_B, cue="నాసా")])
B("gates", "తూర్పు వైపు, సూర్యుడి గేటు. పడమర వైపు, చంద్రుడి గేటు.",
  "Thoorpu vaipu, sooryudi gate. Padamara vaipu, chandhrudi gate.", 4,
  [S("a tall old city gate of pink stone with three arches, morning sun falling straight through it", "the gate that faces the rising sun",
     "pink stone, carved arches, small domed kiosks on top, an empty road", label="SUN GATE", te="సూర్య ద్వారం")])
B("wall", "నగరం చుట్టూ, ఆరు మీటర్ల ఎత్తున్న గోడ. దానికి పెద్ద పెద్ద గేట్లు.",
  "Nagaram chuttuu, aaru meetarla etthunna goda. Dhaaniki pedda pedda gatelu.", 4,
  [S("a long high city wall of pink stone with battlements running along a hillside, a gate tower in the middle", "the wall that closed the planned city",
     "pink stone, small arches, dry grass, hills", cam="wide establishing shot, 24 mm lens")])
B("indus", "నాసా ప్రకారం, జైపూర్ కంటే ముందు గ్రిడ్ ప్లాన్, సింధు నాగరికతలోనే కనిపించింది. మధ్యలో ఎంత గ్యాప్?",
  "NASA prakaaram, Jaipur kante mundhu grid plan, Sindhu naagarikathalone kanipinchindhi. Madhyalo entha gap?", 4,
  [S("the ruins of an ancient brick city laid out in straight streets, seen from above in soft evening light", "the only older grid in India",
     "baked brick walls, straight lanes, drains, dry ground", setting="ruins of an Indus valley city in the plains", cam="high three-quarter angle, 28 mm lens")])
B("4000", "అంటే, నాలుగు వేల ఏళ్ళకు పైగా తర్వాత, మళ్ళీ అలాంటి ప్లానింగ్ మన గడ్డ మీద.",
  "Ante, naalugu vela ellaku paigaa tharvaatha, malli alaanti planning mana gadda meedha.", 4,
  [P(HM_C)], callout="4,000+ YEARS")
B("hawa", "తర్వాత ఇక్కడే, ఐదు అంతస్తుల హవా మహల్ కట్టారు. రాణుల కోసం, వీధి చూసే కిటికీలతో.",
  "Tharvaatha ikkade, aidhu anthasthula Hawa Mahal kattaaru. Raanula kosam, veedhi choose kitikeelatho.", 4,
  [P(HM_A)])
B("sky", "జైపూర్ రాజు జై సింగ్, ఆకాశాన్ని కూడా కొలవాలనుకున్నాడు.",
  "Jaipur raaju Jai Singh, aakaashaanni kooda kolavaalanukunnaadu.", 4,
  [P(JM_C)])
B("jantar", "సెవెంటీన్ ట్వంటీ ఎయిట్ నుంచి థర్టీ ఫోర్ దాకా, జంతర్ మంతర్ కట్టారు.",
  "Seventeen twenty eight nunchi thirty four dhaakaa, Jantar Mantar kattaaru.", 4,
  [P(JM_B)])
B("samrat", "అందులో సమ్రాట్ యంత్రం. దాదాపు ఇరవై ఏడు మీటర్ల ఎత్తున్న, రాతి సన్‌డయల్.",
  "Andhulo Samraat Yanthram. Dhaadhaapu iravai edu meetarla etthunna, raathi sundial.", 4,
  [{**P(JM_A), "still": {"subject": "the giant triangular stone sundial wall of the Samrat Yantra at Jantar Mantar, Jaipur",
                          "moment": "clouds pass slowly over the sundial on a clear morning", "people": "no people visible", "setting": "Jantar Mantar observatory, Jaipur",
                          "weather": "clear sky with a few clouds", "light": "morning sun", "camera": "wide shot, low angle", "grade": "natural colours",
                          "details": "yellow plaster, stone steps, small pavilion on top", "avoid": b.avoid},
    "clip": {"t0": "the huge stone sundial stands still under a clear sky.", "t1": "a few white clouds drift slowly behind it.",
             "t2": "the clouds keep drifting, the stone never moves, the light stays steady to the end.", "camera": "locked camera, very slow push in",
             "physics": "only the clouds move", "sound": "soft wind, birds"}, "clip_from": "photo", "hero": True}], callout="27 M")
B("floors", "అంటే, తొమ్మిది అంతస్తుల బిల్డింగ్ అంత ఎత్తు. మరి అది ఎంత కరెక్ట్‌గా టైమ్ చెబుతుంది?",
  "Ante, thommidhi anthasthula building antha etthu. Mari adhi entha correct gaa time chebuthundhi?", 4,
  [P(JM_D)])
B("2sec", "దాని నీడ చూసి టైమ్ చెబితే, రెండు సెకన్ల తేడా కూడా రాదు.",
  "Dhaani needa choosi time chebithe, rendu secondla thedaa kooda raadhu.", 4,
  [P(JM_F), S("the sharp edge of a stone sundial's shadow falling across carved marble hour marks", "time read from a shadow",
               "carved marble scale, fine lines, warm stone", cam="tight close-up, 85 mm lens", label="2 SECONDS", te="రెండు సెకన్లు")], reveal=True)
B("five", "ఇలాంటి అబ్జర్వేటరీలను, ఆయన మొత్తం ఐదు ఊళ్ళలో కట్టించాడు.",
  "Ilaanti observatorylanu, aayana motham aidhu oollalo kattinchaadu.", 4,
  scene=geomap([([75.82, 26.92], "JAIPUR", 0.3), ([77.22, 28.63], "DELHI", 0.8), ([75.78, 23.18], "UJJAIN", 1.3), ([83.01, 25.31], "VARANASI", 1.8), ([77.67, 27.49], "MATHURA", 2.3)]))
B("unesco", "ఇవాళ జైపూర్ జంతర్ మంతర్, యునెస్కో వరల్డ్ హెరిటేజ్ సైట్.",
  "Ivaala Jaipur Jantar Mantar, UNESCO World Heritage site.", 4,
  [P(JM_B, 30), F("jantar mantar", JM_C)])
B("ifsky", "ఊహించండి. ఈ సైన్స్ ఇక్కడే ఆగకుండా, పెద్ద యూనివర్సిటీలుగా ఎదిగి ఉంటే?",
  "Oohinchandi. Ee science ikkade aagakundaa, pedda universitylugaa edhigi unte?", 4,
  [S("an imagined domed stone observatory and university on a hill above a pink city at night, a huge brass instrument pointing to a starry sky", "a science that could have grown",
     "brass rings, stone stairs, lamps in windows, stars", people="no people visible", light="steady moonlight", label="IMAGINED", te="ఊహ")])
B("money", "కానీ ఇక్కడ ఇంకో ప్రశ్న. మన దగ్గర ఇంత పనితనం ఉంటే, డబ్బు ఎక్కడి నుంచి వచ్చింది?",
  "Kaani ikkada inko prashna. Mana dhaggara intha panithanam unte, dabbu ekkadi nunchi vachindhi?", 4,
  [S("a heap of old silver coins on a painted cotton cloth beside a brass weighing scale in an Indian merchant's shop", "where the money came from",
     "silver coins, brass scale, folded bright cloth, a wooden box", **{**CLOTH, "setting": "an Indian merchant's shop on the Coromandel coast around 1700", "people": "no people visible"})])

# ================= 5: cloth and money
b.look(**CLOTH)
B("cloth", "ఆ రోజుల్లో మన దేశానికి పెద్ద సంపాదనల్లో ఒకటి, మన బట్ట.",
  "Aa rojullo mana dheshaaniki pedda sampaadhanallo okati, mana batta.", 5,
  [S("long painted cotton cloths with red flowers drying on bamboo poles beside a wide river, the wind lifting them", "the cloth that the world wanted",
     "red and blue painted flowers, bamboo poles, river sand, palm trees",
     **clip("long painted cotton cloths hang drying on bamboo poles beside a river.", "the wind lifts the cloths slowly, they ripple.",
            "the cloths keep rippling, the light stays steady to the end.", "locked wide camera", "only the cloth moves in the wind", "wind, river water"), hero=True),
   P(CH_E, cue="బట్ట")])
B("chintz", "దక్షిణ ఇండియాలో, పత్తి బట్ట మీద చేత్తోనే బొమ్మలు గీసేవాళ్ళు. దాని పేరు చింట్జ్.",
  "Dhakshina Indialo, patthi batta meedha chetthone bommalu geesevaallu. Dhaani peru chintz.", 5,
  [P(KALAM), P(CH_C, cue="చింట్జ్")])
B("vam", "లండన్ వి అండ్ ఎ మ్యూజియం, దాన్ని చరిత్రలో ఎక్కువ కాపీ అయిన బట్టల్లో ఒకటి అంది.",
  "London V and A museum, dhaanni charithralo ekkuva copy aina battallo okati andhi.", 5,
  [P(CH_B), P(CH_F, cue="కాపీ")])
B("expo", "ఆ మ్యూజియం వెబ్‌సైట్ ప్రకారం, ఈ సెప్టెంబర్‌లో మన చింట్జ్ మీదే పెద్ద ఎగ్జిబిషన్ పెడుతోంది.",
  "Aa museum website prakaaram, ee September lo mana chintz meedhe pedda exhibition peduthondhi.", 5,
  [P(CH_G)])
B("cloth_world", "ఈస్ట్ ఇండియా కంపెనీ ఈ బట్టని, లండన్ నుంచి యూరప్, ఆఫ్రికా, అమెరికా దాకా అమ్మింది.",
  "East India Company ee battani, London nunchi Europe, Africa, America dhaakaa ammindhi.", 5,
  [S("bales of painted Indian cotton being unloaded from a sailing ship onto a London dock, crates and barrels around", "Indian cloth arrives for the world",
     "bales wrapped in sacking, ropes, barrels, the Thames in fog", **{**ENG, "setting": "a busy London dock on the Thames around 1700"})])
B("riot", "కానీ మూడు వందల ఏళ్ళ క్రితం, ఇదే బట్ట ఇంగ్లాండ్‌లో పెద్ద గొడవ రేపింది.",
  "Kaani moodu vandhala ella kritham, idhe batta England lo pedda godava repindhi.", 5,
  [P(WOOL)])
b.look(**ENG)
B("weavers", "ఇంగ్లాండ్ నేతగాళ్ళకి ముచ్చెమటలు పట్టాయి. కారణం, మన ఇండియన్ బట్ట. ఉన్ని, పట్టు పని పోతోందని భయం.",
  "England nethagaallaki mucchematalu pattaayi. Kaaranam, mana Indian batta. Unni, pattu pani pothondhani bhayam.", 5,
  [P(WOOL, 30), S("an English wooden hand loom with half-woven grey wool cloth in a dim cottage, no weaver present", "the wool weavers' fear",
                   "wool yarn, wooden shuttle, a small window, a stool", people="no people visible", setting="a weaver's cottage in England around 1720",
                   label="WOOL vs COTTON")])
B("250k", "ఉన్ని పని మీదే, దాదాపు రెండున్నర లక్షల మంది బతుకుతున్నారని వాళ్ళు వాదించారు.",
  "Unni pani meedhe, dhaadhaapu rendunnara lakshala mandhi bathukuthunnaarani vaallu vaadhinchaaru.", 5,
  [P(WOOL, 45)], callout="250,000")
B("1700", "సెవెంటీన్ హండ్రెడ్‌లో, ఇంగ్లాండ్ పార్లమెంట్ మొదటి క్యాలికో చట్టం తెచ్చింది.",
  "Seventeen hundred lo, England Parliament modhati calico chattam thechindhi.", 5,
  [S("a long oak-panelled parliament hall around 1700 with rows of empty green benches and tall windows", "the first law against Indian cloth",
     "green leather benches, oak panels, a mace on a table, candles", people="no people visible", setting="the old House of Commons in London",
     light="dim candle light", label="1700 ACT", te="మొదటి చట్టం")])
B("buy", "అయినా జనం మన బట్టలే కొన్నారు. దాంతో, వీధుల్లో గొడవలు మొదలయ్యాయి.",
  "Ayinaa janam mana battale konnaaru. Dhaamtho, veedhullo godavalu modhalayyaayi.", 5,
  scene=split(_name(CH_C), "INDIAN COTTON", _name(WOOL), "ENGLISH WOOL"))
B("attack", "సెవెంటీన్ నైంటీన్ నుంచి, నేతగాళ్ళ గుంపులు, ఆ బట్టలు వేసుకున్న ఆడవాళ్ళ మీదే దాడి చేశాయి.",
  "Seventeen nineteen nunchi, nethagaalla gumpulu, aa battalu vesukunna aadavaalla meedhe dhaadi chesaayi.", 5,
  [S("a narrow London street in 1720 with a torn piece of flowered cotton cloth lying in the mud, an angry crowd far away in the fog", "the calico riots",
     "flowered cotton scrap, cobbles, mud, fog, shop shutters", cam="tight close-up on the cloth, the crowd blurred far behind",
     label="CALICO RIOTS", te="బట్ట గొడవలు")])
B("1721", "సెవెంటీన్ ట్వంటీ వన్, మార్చి ఇరవై మూడు. రాజు ఆమోదంతో, కొత్త క్యాలికో చట్టం వచ్చింది.",
  "Seventeen twenty one, March iravai moodu. Raaju aamodhamtho, kotha calico chattam vachindhi.", 5,
  [S("a heavy wax seal being pressed onto a folded parchment on an oak table, a king's ring hand only", "the 1721 act gets the royal assent",
     "red wax, parchment, a gold ring, candle", people="only one hand with a gold ring, no face", cam="tight close-up, 85 mm lens", label="23 MARCH 1721")])
B("ban", "ఆసియా నుంచి వచ్చే క్యాలికో అమ్మకం బంద్. అది వేసుకోవడం కూడా నేరం!",
  "Asia nunchi vache calico ammakam bandh. Adhi vesukovadam kooda neram!", 5,
  [P(CH_A, 30)], reveal=True)
B("colonies", "కానీ ఒక తమాషా. ఈ బ్యాన్, బ్రిటన్ కాలనీలలో మాత్రం అమలు కాలేదు.",
  "Kaani oka thamaashaa. Ee ban, Britain colony lalo maathram amalu kaaledhu.", 5,
  [S("an American colonial port street around 1730 with wooden houses and a shop window showing bright flowered cotton cloth", "the loophole far away",
     "wooden shutters, flowered cotton bolts, barrels, a muddy street", **{**ENG, "setting": "a harbour town in British North America around 1730"})])
B("think", "ఇది మామూలు విషయం కాదు. ఒక దేశం పార్లమెంట్, మన బట్టకి భయపడి చట్టం చేసింది. ఎందుకంత భయం?",
  "Idhi maamuulu vishayam kaadhu. Oka dhesham Parliament, mana battaki bhayapadi chattam chesindhi. Endhukantha bhayam?", 5,
  [P(CH_F, 30)])
B("demand", "ఒక్క మాటలో చెప్పాలంటే, అంత డిమాండ్, అంత డబ్బు, ఒకప్పుడు మన నేతగాళ్ళ చేతుల్లోనే ఉంది.",
  "Okka maatalo cheppaalante, antha demand, antha dabbu, okappudu mana nethagaalla chethullone undhi.", 5,
  [P(CH_E, 30)])
b.look(**CLOTH)
B("ifcloth", "బ్రిటిష్ పాలన రాకపోతే, ఈ బట్ట బిజినెస్ మన చేతుల్లోనే ఉండేదా?",
  "British paalana raakapothe, ee batta business mana chethullone undedhaa?", 5,
  [S("an imagined cloth market in a south Indian port town, bales of painted cotton stacked under awnings, ships in the harbour behind", "a trade that might have stayed ours",
     "bales, bright cotton, wooden scales, awnings", people="no people visible", label="IMAGINED", te="ఊహ")])
B("paris", "బహుశా ఇవాళ ఫ్యాషన్ అంటే, పారిస్ లాగా, మన తీరం ఊళ్ళ పేర్లు వినిపించేవేమో.",
  "Bahushaa ivaala fashion ante, Paris laagaa, mana theeram oolla perlu vinipinchevemo.", 5,
  [P(MASULI, 30), F("cotton weaving", CH_C)])

# ================= 6: the honest answer
b.look(**LONDON)
B("honestq", "ఇప్పుడు నిజాయితీగా మాట్లాడదాం. ఈ ఊహలన్నీ, పక్కాగా నిజమయ్యేవా?",
  "Ippudu nijaayitheegaa maatlaadadhaam. Ee oohalannii, pakkaagaa nijamayyevaa?", 6,
  [S("an empty wooden writing chair pushed back from a desk by a window at dusk, a candle just lit", "time for the honest question",
     "candle, a closed book, spectacles, rain drops on the glass", cam="medium shot, 50 mm lens")])
B("notenough", "చెప్పలేం. ఒక దేశం ఎదగాలంటే, పనితనం ఒక్కటే సరిపోదు.",
  "Cheppalem. Oka dhesham edhagaalante, panithanam okkate saripodhu.", 6,
  [S("an old empty workshop bench in India with fine tools laid out and nobody there, late evening light", "skill alone is not the whole story",
     "chisels, a small hammer, a brass lamp, wood shavings", **{**DECCAN, "people": "no people visible"})])
B("france", "ఫారడే కాపీ చేయలేకపోయినా, ఆయన రీసెర్చ్ తర్వాత ఫ్రాన్స్‌లో స్టీల్ రీసెర్చ్ బాగా పెరిగింది.",
  "Faraday copy cheyalekapoyinaa, aayana research tharvaatha France lo steel research baagaa perigindhi.", 6,
  [P(FLAB, 45), P(RI, 0)])
B("gap", "మన దగ్గర విద్య కుటుంబాల్లో ఉంది. వాళ్ళ దగ్గర, పత్రికలు, సొసైటీలు, ల్యాబ్‌లు ఉన్నాయి.",
  "Mana dhaggara vidhya kutumbaallo undhi. Vaalla dhaggara, pathrikalu, societylu, lablu unnaayi.", 6,
  scene=split(_name(SUSRUTA), "FAMILIES", _name(RI_HALL), "SOCIETIES"))
B("myview", "ఆ తేడానే పెద్ద ఆట అని నాకు అనిపిస్తుంది. ఇది నా ఆలోచన మాత్రమే.",
  "Aa thedaane pedda aata ani naaku anipisthundhi. Idhi naa aalochana maathrame.", 6,
  [F("india sunrise", JM_C)])
B("comment", "మీరు ఏమనుకుంటున్నారు? ఏ రంగంలో మనం ఇవాళ టాప్‌లో ఉండేవాళ్ళం? కామెంట్‌లో చెప్పండి.",
  "Meeru emanukuntunnaaru? Ae rangamlo manam ivaala top lo undevaallam? Comment lo cheppandi.", 6,
  [S("a quiet stone courtyard in Jaipur at dusk with lamps lit in small niches, a neem tree, nobody present", "a question for the viewer",
     "clay lamps, pink stone, neem leaves, the first stars", **{**JAIPUR, "light": "soft dusk light"})])
b.look(**DOCKL)
B("twist", "ఇప్పుడు ఆ ఓడ ట్విస్ట్. ట్రింకోమలీ చివరికి ఏమైంది?",
  "Ippudu aa oda twist. Trincomalee chivariki emaindhi?", 6,
  [P(TRI_A, 15)])
B("afloat", "రెండు వందల ఏళ్ళ తర్వాత కూడా, అది ఇంకా నీళ్ళ మీద తేలుతూనే ఉంది.",
  "Rendu vandhala ella tharvaatha kooda, adhi inkaa neella meedha theluthoone undhi.", 6,
  [{**P(TRI_A), "still": {"subject": "the old three-masted wooden frigate HMS Trincomalee moored at the quay in Hartlepool",
                          "moment": "a calm grey day, the ship floats still at her berth", "people": "no people visible", "setting": "Hartlepool historic quay, England",
                          "weather": "overcast", "light": "soft grey daylight", "camera": "wide shot across the water", "grade": "natural colours",
                          "details": "black hull with a white stripe, tall masts, reflections in the water", "avoid": b.avoid},
    "clip": {"t0": "the old wooden warship floats still at the quay.", "t1": "small ripples move across the water in front of her.",
             "t2": "the ripples keep moving, the ship does not move, the light stays steady to the end.", "camera": "locked camera, very slow push in",
             "physics": "only the water moves", "sound": "soft harbour water, gulls"}, "clip_from": "photo", "hero": True}])
B("hartlepool", "ఇంగ్లాండ్‌లోని హార్ట్‌ల్‌పూల్ రేవులో, బ్రిటన్‌లో తేలుతున్న అతి పాత యుద్ధ నౌక అదే.",
  "England loni Hartlepool revulo, Britain lo theluthunna athi paatha yuddha nouka adhe.", 6,
  [P(TRI_B, 30), P(TRI_E, 30)])
B("built", "బ్రిటిష్ నేవీ మ్యూజియం గర్వంగా చూపించే ఆ ఓడని, బొంబాయిలో, మన టేకుతో, ఒక ఇండియన్ కట్టాడు.",
  "British Navy museum garvamgaa choopinche aa odani, Bombay lo, mana teak tho, oka Indian kattaadu.", 6,
  [P(WADIA, 45), P(TRI_B, 40)], reveal=True)
B("end", "గతాన్ని మళ్ళీ రాయలేం. కానీ మన ఉక్కు మాట వెనక ఉన్న కథ, ఇప్పుడు మీకు తెలుసు.",
  "Gathaanni malli raayalem. Kaani mana ukku maata venaka unna katha, ippudu meeku thelusu.", 6,
  [S("a small dark steel ingot resting on an old palm-leaf manuscript on a wooden table, warm lamp light", "the word and the steel together",
     "palm leaf, steel ingot, brass lamp, wood grain", **{**FORGE, "people": "no people visible"})])
B("sub", "ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 6,
  [S("the Jantar Mantar sundial's stone edge at golden evening light with a long shadow across the marble scale", "the ending image",
     "yellow plaster, marble scale, long shadow, clear sky", **JAIPUR)])

# ================= proof table
claims = [
    C("A 1794 report in the Gentleman's Magazine described the rebuilding of the nose of a man named Cowasjee, mutilated by Tipu Sultan's forces in the Third Anglo-Mysore War for working for the British; the skin came from the forehead or cheek.",
      "open who cut nose skin war mysore", "fact", [BL, PMC],
      "The most famous of these was a 1794 report in the Gentleman’s Magazine , describing the reconstruction of the nose of a man named Cowasjee. Cowasjee had been mutilated by the forces of Tipu Sultan during the Third Anglo-Mysore War for working for the British."),
    C("In October 1814 Joseph Constantine Carpue performed the first plastic surgery operation in Britain, on an army officer; it lasted fifteen minutes with no anaesthetic; three days later a friend exclaimed 'My God, there is a nose!'. He was inspired by reports of Indian nasal reconstructions.",
      "twenty carpue 1814 mercury 15min three mygod first", "fact", [BL, PMC],
      "The operation lasted fifteen minutes, with no anaesthetic. Three days later, the patient’s dressing was removed, and on observing the successful results a friend of the patient exclaimed: “My God, there is a nose!”"),
    C("Nasal reconstruction had been routine in India for centuries, driven by nasal mutilation as punishment or private vengeance; it is described in the Susruta Samhita (thought to date to the middle of the first millennium BCE); by the 19th century it was handed down through separate families in three parts of India.",
      "teacher custom centuries sushruta age families hands", "fact", [BL, PMC],
      "By the nineteenth century the technique had been handed down through separate families in three different parts of India."),
    C("Rhinoplasty with skin flaps was also practised in 16th-century Italy (Tagliacozzi); the Indian technique probably reached Italy through Arabic scholarship, the Susruta Samhita probably being translated into Arabic in the late 8th century.",
      "italy arabic", "disputed", [BL, PMC],
      "The Indian technique probably spread to Italy via Arabic scholarship - it is probable that the Suśruta Saṃhitā was translated into Arabic in the later 8th century CE on the orders of the Vizier Yahya ibn Khalid."),
    C("Carpue's 1816 book described two operations and the Indian and Italian methods; it inspired the German surgeon Carl Ferdinand von Graefe, who is credited with coining the term 'plastic surgery'.",
      "book germany plastic", "fact", [BL, PMC],
      "Carpue’s work inspired further practice by the German surgeon Carl Ferdinand von Gräfe, who is credited with coining the term “plastic surgery”."),
    C("A surgeon-historian (Freshwater, Aesthetic Surgery Journal 2015) calls the Indian story that Carpue used 'apocryphal': the report is real, its details are not proved.",
      "doubt honest", "disputed", [EPMC, PMC, BL],
      "Carpue took an apocryphal story of surgery performed in India more than twenty years earlier and transformed it into the beginning of modern plastic surgery."),
    C("George Pearson's 1795 paper in the Philosophical Transactions of the Royal Society was on 'a kind of steel manufactured at Bombay and there called wootz'; he was the first to use the word in print.",
      "lump 1795 bombay", "fact", [KIEL, IIS],
      "George Pearson , a British physician and celebrated chemist was first to voice an opinion in his paper: \"Experiments and Observations to Investigate the Nature of a Kind of Steel Manufactured at Bombay and there called Wootz\", published 1795 in the Philosophical Transaction of the Royal Society."),
    C("Wootz is the anglicised version of 'ukku', the word for steel in Kannada and Telugu (Andhra Pradesh) (Srinivasan & Ranganathan, Indian Institute of Science).",
      "name ukku iisc misspell", "fact", [IIS, KIEL],
      "Wootz is the anglicized version of ukku in the languages of the states of Karnataka, and Andhra Pradesh, a term denoting steel."),
    C("Wootz was an ultra-high-carbon steel with 1-2% carbon, believed to have been used for the Damascus blades; blades were reputed to cut a gauze handkerchief in mid-air (told, not proved).",
      "carbon damascus gauze", "legend", [IIS, KIEL],
      "Studies on wootz indicate that it was an ultra-high carbon steel with 1-2% carbon and was believed to have been used to fashion the Damascus blades with a watered steel pattern."),
    C("Literary accounts say steel from southern India was exported to Europe, China, the Arab world and the Middle East; in the 12th century the Arab Edrisi wrote that nothing surpassed the edge of Indian steel; in 1912 Robert Hadfield recorded that Indian wootz was far superior to steel previously made in Europe.",
      "export edrisi hadfield", "fact", [IIS, KIEL],
      "In the 12th century the Arab Edrisi mentioned that the Hindus excelled in the manufacture of iron and that it was impossible to find anything to surpass the edge from Indian steel"),
    C("By the late 1600s shipments of tens of thousands of wootz ingots went from the Coromandel coast to Persia: production almost on an industrial scale before Europe's Industrial Revolution; European travellers saw it made at Mysore, Malabar and Golconda.",
      "persia scale golconda", "fact", [IIS, KIEL],
      "By the late 1600s shipments running into tens of thousands of wootz ingots were traded from the Coromandel coast to Persia. This indicates that the production of wootz steel was almost on an industrial scale in what was still an activity predating the Industrial Revolution in Europe."),
    C("Lowe's investigations surveyed numerous crucible-steel sites in the Hyderabad region (the Deccani process).",
      "hyderabad", "fact", [IIS, KIEL],
      "Lowes investigations have concentrated mainly on surveying and studying numerous sites from the Hyderabad region or the Deccani crucible steel process"),
    C("Michael Faraday published a paper on the composition of Indian wootz steel in 1819, and worked on it with the cutler James Stodart.",
      "faraday 1819 copy", "fact", [NAT, IIS, EPS],
      "PRIOR to 1819, when Faraday published a paper on the composition of Indian Wootz steel, his contributions to knowledge had been represented by comparatively short communications, with no very obvious connexion."),
    C("In a letter of 26 June 1820 Faraday wrote that their alloys were declared by Stodart to be equal in all qualities to the best Bombay wootz.",
      "letter", "fact", [EPS, NAT],
      "we succeeded in getting alloys which when worked were declared by Mr. Stodart to be equal in all qualities to the best Bombay Wootz."),
    C("Faraday and Stodart incorrectly concluded that aluminium oxide and silica additions gave wootz its properties; Faraday's research later made a big impact on steel research in France.",
      "wrong alum france", "fact", [IIS, KIEL],
      "Along with the cutler Stodart, Faraday attempted to study how to make Damascus steel and they incorrectly concluded that aluminium oxide and silica additions contributed to the properties of the steel and their studies were published in 1820"),
    C("In India wootz swords and daggers were made until the 19th century at centres such as Lahore, Agra, Jaipur, Tanjore, Mysore and Golconda, none of which survive today.",
      "lost", "fact", [IIS, KIEL],
      "In India till the 19th century swords and daggers of wootz steel were made at centres including Lahore, Amritsar, Agra, Jaipur, Gwalior, Tanjore, Mysore, Golconda etc. although none of these centres survive today."),
    C("The Wadia family were master builders of the Bombay Dockyard from 1736 to 1884; Jamsetjee Bomanjee (1756-1821) built line-of-battle ships and frigates for the British Navy, remarkable for their strength and seaworthiness.",
      "dock 150 navy jamsetjee", "fact", [DOCK, UVIC, NHS],
      "Mr. Jamsetjee Bomanjee, who built for the British Navy some line of battleships and several frigates which were remarkable for their strength and seaworthy qualities."),
    C("HMS Trincomalee, 46 guns, was laid down at Bombay in 1816 under Jamsetjee Bomanjee Wadia, launched at Bombay Dockyard on 12 October 1817 and reached Portsmouth on 3 April 1819.",
      "1816 shipname launch portsmouth", "fact", [RMG, NHS, DOCK, UVIC],
      "HMS 'Trincomalee', 46-guns, was launched at Bombay Dockyard on 12 October 1817, and arrived at Portsmouth on 3 April 1819, the date inscribed on Schetky’s drawing."),
    C("Her building was delayed because the plans were lost on HMS Java, sunk by USS Constitution; a second set arrived in India two years later. Nearly all 47 Leda-class frigates were of oak, the two Bombay ships of Malabar teak.",
      "plans java twoyears oak teak", "fact", [NHS, DOCK, RMG],
      "Nearly all of them were of oak, but the two Bombay ships were made of Malabar teak. Her building had been delayed by the plans being lost on HMS JAVA which was sunk by USS CONSTITUTION, a second set of plans not arriving in India until two years later."),
    C("At Bombay a silver nail was driven in to unite the stem and keel of a new ship (Bombay Courier, 2 January 1808); Trincomalee's silver nail is dated 29 May 1816.",
      "nail", "fact", [DOCK, UVIC],
      "a Royal Salute is firing as a signal that the Silver Nail has been driven in and united the stem and keel of the new 74."),
    C("The Bombay Courier of 2 January 1808 hoped that 'the ever-enduring Indian teak' would 'rival the glories of the British oak'.",
      "courier rival", "fact", [DOCK, NHS],
      "the ever- enduring Indian teak, under the auspices of our gallant tars, rival the glories of the British oak"),
    C("HMS Trincomalee is today Britain's oldest floating warship, at Hartlepool (National Museum of the Royal Navy).",
      "afloat hartlepool built", "fact", [NMRN, RMG, NHS, DOCK],
      "Step aboard HMS Trincomalee, Britain’s oldest floating warship, restored and moored at Hartlepool’s historic quay."),
    C("Jaipur was created in the 1720s (NASA: 1726; UNESCO: 1727) by Sawai Jai Singh with the architect Vidyadhar Bhattacharya, on Vastu shastra, with a grid of broad streets at right angles, nine squares for the planets, a wall with Sun (east) and Moon (west) gates; before it only the Indus civilisation shows grid planning in India.",
      "land jaisingh vidyadhar grid nine vastu gates wall indus 4000 hawa", "fact", [NASA, CNN],
      "Using principles of Vastu shastra, Singh designed Jaipur with a grid-like system, dividing the city into squares and with broad streets crisscrossing at right angles."),
    C("The Jaipur Jantar Mantar was built between 1728 and 1734 by Sawai Jai Singh II, one of five observatories he built; it is a UNESCO World Heritage Site.",
      "sky jantar five unesco", "fact", [INC, SKY],
      "Among his visionary pursuits, he established five astronomical observatories across India, with the Jaipur observatory emerging as the largest and most sophisticated. Built between 1728 and 1734"),
    C("The Samrat Yantra is a giant sundial about 27 m tall that tells the time to about two seconds.",
      "samrat floors 2sec", "fact", [INC, SKY, JMO],
      "The structure is a 27.5m high and 45m long triangle."),
    C("Chintz is a South Indian fabric made by hand-drawing designs on cotton, 'one of the most coveted, copied and contentious fabrics in history'; the V&A's exhibition on it opens on 18 September 2027 (V&A page, read 1 Jan 2027).",
      "chintz vam expo", "fact", [VAM, WMQ],
      "this exhibition re-discovers the story of chintz, a South Indian fabric created by hand-drawing designs on cotton – one of the most coveted, copied and contentious fabrics in history."),
    C("English wool and silk producers demanded protection from the Company's cotton calicoes; the wool weavers claimed their industry employed perhaps a quarter of a million people; in 1700 Parliament passed the first Calico Act.",
      "weavers 250k 1700", "fact", [WMQ, JBS],
      "In 1700 Parliament attempted to solve these problems with “An Act for the more effectual employing the Poor, by encouraging the Manufactures of this Kingdom,” the first Calico Act."),
    C("The Company distributed the calicoes from London to the rest of Britain, Europe, West Africa, the West Indies and the Americas; the 1721 act regulated consumption in Britain but not in the colonies.",
      "cloth_world colonies", "fact", [WMQ, JBS],
      "In 1721 Parliament responded to this renewed campaign in the streets and in print with a second Calico Act that more strictly regulated consumption throughout Britain—but again not in the colonies."),
    C("In 1719-1721 weavers in London and other towns attacked women wearing calicoes; on 23 March 1721 George I assented to the Calico Act, which banned the import of South Asian calicoes for sale in Britain and outlawed their wear and use.",
      "buy attack 1721 ban", "fact", [JBS, WMQ],
      "And on 23 March 1721, George I gave his assent to the so-called Calico Act, which prohibited the importation of all plain and printed calico cottons from South Asia for sale in Britain and outlawed their wear and use."),
]

board = {
    "topic": "What if the British had never ruled India: the fields India led around 1700-1820 (surgery, steel, ships, city planning, astronomy, cloth)",
    "category": "whatif",
    "pick_of": "2027-01-01:own-325c894d",
    "angle": "The owner's own wish, told field by field with only proved history for each and the guesses kept apart: the 1794 nose letter and Carpue's 1814 copy, "
             "wootz = our Telugu word ukku and Faraday who could not copy it, HMS Trincomalee built of teak at Bombay by a Wadia and still afloat in England, "
             "Jaipur's planned grid and the Jantar Mantar sundial, and the Calico Acts by which Britain banned Indian cloth. Ends honest: nobody can know; one real gap; the ship twist.",
    "title": "బ్రిటిష్ రాకపోతే ఇండియా ఏ రంగంలో టాప్?! | What If British Never Ruled India Telugu",
    "title_b": "మన ఉక్కు, మన ఓడ, మన సర్జరీ! | India Before British Rule Telugu",
    "search_te": "బ్రిటిష్ రాకముందు ఇండియా, ఉక్కు, జంతర్ మంతర్",
    "thumbnail_text": "బ్రిటిష్ రాకపోతే|ఇండియా టాప్?",
    "thumbnail_visual": "the old black wooden warship Trincomalee at a quiet quay under a grey sky; one clear mystery detail: the teak hull built in Bombay",
    "thumbnail_variants": [{"text": "వూట్జ్ అంటే|మన ఉక్కే?!", "visual": "a dark lump of old crucible steel on a wooden block"},
                           {"text": "బొంబాయి ఓడ|ఇంకా తేలుతోంది?", "visual": "an old wooden warship with tall masts at a quay"}],
    "thumbnail_design": {
        "subject": "close-up photograph of a dark old crucible steel ingot with a wavy watered pattern on its polished face, lying on a worn wooden block, the whole ingot inside the frame with space on every side, plain dark background, ordinary daylight from one window",
        "subject_style": "photo",
        "scene": "real photograph of an old black three-masted wooden warship moored at a quiet stone quay under a soft grey sky, calm water, calm empty sky on the right, wide angle, daylight",
        "big": [["NO", "yellow"], [" BRITISH?", "white"]],
        "label": "INDIA ఏ రంగంలో TOP?",
        "tag": "SURGERY | STEEL | SHIPS",
        "chips": [["46 GUNS", "BUILT IN BOMBAY"], ["2 SEC", "STONE SUNDIAL"]],
        "photos": [{"search": "File:" + TRI_A, "title_has": "HMS Trincomalee at Hartlepool", "caption": "REAL: BOMBAY SHIP, 1817"},
                   {"search": "File:" + JM_A, "title_has": "Brihat Samrat Yantra", "caption": "REAL: JANTAR MANTAR"}],
    },
    "description": [
        "బ్రిటిష్ వాళ్ళు ఇండియాని పాలించకపోతే, ఏ రంగాల్లో మనం ముందుండేవాళ్ళం? సెవెంటీన్ నైంటీ ఫోర్‌లో లండన్ పత్రికలో వచ్చిన ఇండియన్ ముక్కు సర్జరీ ఉత్తరం, ఎయిటీన్ ఫోర్టీన్‌లో దాన్ని కాపీ చేసిన బ్రిటన్ మొదటి ప్లాస్టిక్ సర్జరీ, వూట్జ్ అంటే మన తెలుగు మాట ఉక్కు అని, ఫారడే కాపీ చేయలేకపోయిన మన స్టీల్.",
        "బొంబాయిలో వాడియా కట్టిన టేకు యుద్ధ నౌక ట్రింకోమలీ, ఇప్పటికీ ఇంగ్లాండ్‌లో తేలుతోంది. జైపూర్ గ్రిడ్ ప్లాన్, జంతర్ మంతర్ రాతి సన్‌డయల్, మన బట్టకి భయపడి ఇంగ్లాండ్ పార్లమెంట్ చేసిన క్యాలికో చట్టాలు. ఏది జరిగిన చరిత్రో, ఏది ఊహో, వేరువేరుగా.",
        "What if the British had never ruled India? This Telugu documentary goes field by field with proved history only and keeps guesses apart: the 1794 Gentleman's Magazine report of an Indian nose reconstruction and Carpue's 1814 copy in London, wootz steel (the word is the Telugu and Kannada 'ukku') and Faraday's failed attempt to copy it, HMS Trincomalee built of Malabar teak at Bombay by Jamsetjee Bomanjee Wadia and still afloat at Hartlepool, Jaipur's 1720s grid plan and the Jantar Mantar sundial, and Britain's Calico Acts of 1700 and 1721. Main sources: British Library; Freshwater, Aesthetic Surgery Journal (2015); Srinivasan & Ranganathan (IISc); The Bombay Dockyard and the Wadia Master Builders (1955); Royal Museums Greenwich; NASA Earth Observatory; Journal of British Studies.",
    ],
    "tags": ["british never ruled india", "what if british never came to india", "india before british rule telugu", "wootz steel telugu", "ukku",
             "hms trincomalee", "wadia shipbuilders", "jantar mantar jaipur telugu", "jaipur planned city", "sushruta rhinoplasty",
             "indian rhinoplasty 1794", "calico act 1721", "chintz india", "telugu documentary", "TeluguDiscoverX"],
    "chapters": ["లండన్‌కి ఒక ఉత్తరం", "ముక్కు సర్జరీ", "మన ఉక్కు", "బొంబాయి ఓడ", "జైపూర్: వీధులు, ఆకాశం", "బట్టకి భయపడిన చట్టం", "నిజాయితీ జవాబు"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("British Library: Britain's first nose job", BL), ("Freshwater, Carpue and the bicentennial of modern plastic surgery, Aesthetic Surgery Journal 2015", PMC),
        ("Srinivasan & Ranganathan, Wootz steel: an advanced material of the ancient world (IISc)", IIS), ("Nature (1932): Metallurgical researches of Michael Faraday", NAT),
        ("Faraday to De La Rive, 26 June 1820 (Epsilon)", EPS), ("The Bombay Dockyard and the Wadia Master Builders (1955)", DOCK),
        ("Royal Museums Greenwich: HMS Trincomalee, 1819", RMG), ("National Historic Ships UK: HMS Trincomalee", NHS),
        ("NASA Earth Observatory: The first planned city in India", NASA), ("Incredible India: Jantar Mantar, Jaipur", INC),
        ("V&A: Chintz exhibition", VAM), ("Journal of British Studies: Calico madams and South Sea cheats", JBS),
        ("Eacott, Making an imperial compromise, William and Mary Quarterly", WMQ)]],
    "comment": "బ్రిటిష్ వాళ్ళు రాకపోతే, ఏ రంగంలో ఇండియా ఇవాళ ప్రపంచంలో టాప్‌లో ఉండేది? మీ మాట కామెంట్‌లో రాయండి.",
    "queue_order": 1,
    "claims": claims,
}

K = b.keys
board["shorts"] = [
    {"from": K["open"], "to": K["twenty"], "title": "1794లో ఇండియా ముక్కు సర్జరీ?! | Indian Nose Surgery 1794 Telugu",
     "comment": "ఇంగ్లాండ్ కంటే ఇరవై ఏళ్ళ ముందే మన దగ్గర ఈ సర్జరీ ఉందంటే నమ్మగలరా?"},
    {"from": K["1795"], "to": K["misspell"], "title": "వూట్జ్ అంటే మన ఉక్కే! | Wootz Steel Ukku Telugu",
     "comment": "మీ ఊళ్ళో స్టీల్‌ని ఇంకా ఉక్కు అనే అంటారా?"},
    {"from": K["dock"], "to": K["shipname"], "title": "బొంబాయిలో కట్టిన బ్రిటిష్ యుద్ధ నౌక | HMS Trincomalee Telugu",
     "comment": "బ్రిటిష్ నేవీకి ఓడలు కట్టింది మనవాళ్ళే అని మీకు తెలుసా?"},
    {"from": K["weavers"], "to": K["think"], "title": "మన బట్టకి భయపడిన ఇంగ్లాండ్! | Calico Act 1721 Telugu",
     "comment": "ఒక దేశం మన బట్టని బ్యాన్ చేసిందంటే, అది ఎంత గొప్పగా ఉండేదో ఊహించండి. మీరేమంటారు?"},
]
board["more_shorts"] = [
    {"from": K["faraday"], "to": K["alum"], "title": "ఫారడే కాపీ చేయలేని మన ఉక్కు | Faraday Wootz Steel Telugu",
     "comment": "అంత పెద్ద సైంటిస్ట్‌కి కూడా దొరకని సీక్రెట్ ఏంటి అనుకుంటున్నారు?"},
    {"from": K["land"], "to": K["indus"], "title": "పేపర్ మీద గీసిన నగరం జైపూర్ | Jaipur Planned City Telugu",
     "comment": "మీ ఊరి వీధులు కూడా ఇలా ప్లాన్ చేసి ఉంటే ఎలా ఉండేది?"},
    {"from": K["sky"], "to": K["floors"], "title": "రెండు సెకన్ల రాతి గడియారం | Jantar Mantar Sundial Telugu",
     "comment": "నీడతో టైమ్ చెప్పే ఈ సన్‌డయల్ మీరు చూశారా?"},
    {"from": K["plans"], "to": K["rival"], "title": "సముద్రంలో మునిగిన ఓడ ప్లాన్లు | Trincomalee Lost Plans Telugu",
     "comment": "ప్లాన్లు లేకుండా రెండేళ్ళు ఆగాల్సి వచ్చింది. మీరైతే ఏం చేసేవాళ్ళు?"},
]

if __name__ == "__main__":
    b.write(SLUG, board)
