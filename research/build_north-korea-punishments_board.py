"""Builds boards/queue/north-korea-punishments.json (owner's pick 2026-12-29:north-korea-punishments).

    python research/build_north-korea-punishments_board.py [queue_order]

ANGLE: one schoolgirl, Kim Hye-sook, spent 28 years in Camp 18 and learned only after release that it was for her grandfather, who had
gone south during the Korean War. Around her: songbun (the birth file), guilt by association to the third generation, a second witness
(Kim Young-soon) whose whole family went to Yodok for a secret that an agent later called a "rumour", the UN inquiry of 2014, and today.
Main proof, as the owner asked: the UN commission of inquiry report (A/HRC/25/63 + CRP.1) and named testimony given in public
(US House hearing, 20 Sept 2011, govinfo.gov + chrissmith.house.gov). Opened on 2026-12-30.
Left out on purpose: Shin Dong-hyuk (he changed parts of his story in 2015, owner's note); Kang Chol-hwan (his book could not be opened,
his age in 1977 differs between sources); camp death totals; anything about the living leader (no likeness, no name in the story).
Commons was rate-limited (HTTP 429) for the whole run: real photos are the NASA night views and two Commons photos of the UN commission
that were looked at; enhance.py tops up at render time.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, doc, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="text, letters, numbers, logos, flags, watermarks, cartoon look, neon glow, light beams, famous faces, blood, wounds, dead bodies, weapons, chains, portraits, posters")
S, B, C = b.ai, b.beat, b.claim


def P(name, cue=""):
    """One exact, looked-at Commons file."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def N(nasa_id, cue=""):
    """One exact NASA Image Library photo (looked at on the contact sheet)."""
    return {"search": nasa_id, "pick": 1, "sources": ["nasa"], "motion": b._move(), **({"cue": cue} if cue else {})}


def F(q, fallback, cue=""):
    f = {**b.film(q, fallback, cue), "footage_pick": 1, "pick": 1}
    if not fallback.startswith("File:"):
        f["sources"] = ["nasa"]
    return f


def clip(t0, t1, t2, cam, phys, snd):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm="still")


# ---- real photos (looked at 2026-12-30)
KIRBY, PANEL = "Michael Kirby, Chairman of the UN Commission of Inquiry on the DPRK.jpg", "Commission of Inquiry on the DPRK Presents Report-2.jpg"
DARK, VIIRS, BORDER, BORDER2, ISS49 = "iss038e038300", "GSFC_20171208_Archive_e001639", "iss073e0824280", "iss073e0842436", "iss049e008889"
BAEKTU, SEOUL = "PIA18507", "iss062e082060"
NIGHT = "Korean Peninsula at night from space.jpg"   # looked at 2026-12-30 (Commons thumbnail)

# ---- sources (all opened 2026-12-30)
COI = "https://documents.un.org/api/symbol/access?s=A/HRC/25/63&l=en&t=pdf"
CRP = "https://www.ohchr.org/sites/default/files/Documents/HRBodies/HRCouncil/CoIDPRK/Report/A.HRC.25.CRP.1_ENG.doc"
H11 = "https://www.govinfo.gov/content/pkg/CHRG-112hhrg68443/html/CHRG-112hhrg68443.htm"
H11B = "https://chrissmith.house.gov/uploadedfiles/2011.11.20_human_rights_in_north_korea-_challenges_and_opportunities.pdf"
H14 = "https://www.govinfo.gov/content/pkg/CHRG-113hhrg88389/html/CHRG-113hhrg88389.htm"
SD23 = "https://www.state.gov/reports/2023-country-reports-on-human-rights-practices/north-korea/"
SD22 = "https://www.state.gov/reports/2022-country-reports-on-human-rights-practices/north-korea/"
SONG = "https://archive.org/details/2012-marked-for-life-songbun-north-koreas-social-classification-system-committee"
GUL = "https://archive.org/details/2015-the-hidden-gulag-iv-gender-repression-and-prisoner-disappearances-committee"
UN25 = "https://news.un.org/en/story/2025/09/1165837"
NASA1, NASA2 = "https://images.nasa.gov/details/iss038e038300", "https://images.nasa.gov/details/GSFC_20171208_Archive_e001639"
SMI = "https://www.smithsonianmag.com/smart-news/nasa-image-shows-north-korea-still-dark-180949912/"

# ---- looks
ROAD = dict(setting="a narrow dirt road between low grey tile-roofed houses in a bare mountain valley in North Korea in the 1970s", weather="late winter, cold thin mist",
            light="flat grey dusk light, steady to the end", grade="muted greys and browns, faded 1970s colour film, soft grain", people="no people visible")
FILES = dict(setting="a bare 1960s government records room with steel shelves full of brown cardboard folders and one wooden desk", weather="still dusty air indoors",
             light="one hanging bulb, soft shadows", grade="muted brown and grey, faded film look, soft grain", people="no people visible")
CAMP = dict(setting="a remote mountain valley with rows of low grey wooden barracks and a coal mine entrance, a tall wire fence on concrete posts along the ridge",
            weather="cold winter day, light snow", light="flat grey winter light, steady to the end", grade="cold blue-grey, muted, documentary photograph", people="no people visible")
HOME70 = dict(setting="a plain city apartment room in 1970: wooden floor, low table, a radio, thin curtains", weather="quiet summer night",
              light="one warm bulb, deep shadows", grade="warm amber and dark brown, faded 1970s film", people="no people visible")
HALL = dict(setting="a large modern conference hall with curved rows of light wooden desks and small microphones, a high plain beige wall", weather="still air indoors",
            light="soft even white light", grade="clean beige and wood, natural documentary photograph", people="no people visible")
TODAY = dict(setting="a small bedroom in a Telugu home at night, present day, a cot and a window", weather="warm quiet night",
             light="soft blue phone light and one dim yellow bulb", grade="deep blue and warm yellow, natural look", people="one young Telugu man seen from behind, face not visible")
GIRL = "one thin Korean schoolgirl of about thirteen in a plain dark 1970s winter coat, seen only from behind, small in the frame, face never visible"

# ================================================================ 0 the grandfather's mistake
b.look(search="File:" + PANEL, **ROAD)
B("girl", "పదమూడేళ్ళ ఒక అమ్మాయి, స్కూల్ నుంచి ఇంటికి వస్తోంది. ఆ రోజు ఆమె ఇంటికి చేరలేదు.",
  "Padamoodella oka ammaayi, school nunchi intiki vasthondi. Aa roju aame intiki cheraledu.", 0, [
    S("an empty dirt village road at dusk, a small worn cloth school bag lying alone in the middle of the road", "the bag left behind on the road",
      "frozen ruts, a broken wooden fence, smoke from one chimney far away", "low wide shot, 28 mm lens", hero=True, label="GONE",
      **clip("an empty dirt road at dusk with a small cloth bag lying in the middle.", "thin mist drifts slowly across the road past the bag.",
             "the mist keeps drifting, the bag stays still, the light stays steady to the end.", "very slow push forward", "only the mist moves", "cold wind, a far dog")),
    S("the back of a schoolgirl walking alone down a narrow village road between grey houses", "the last walk home", "worn shoes, a cloth bag on her shoulder, bare trees",
      "medium shot from behind, 50 mm lens", people=GIRL, cue="ఇంటికి")])
B("years", "తర్వాత ఇరవై ఎనిమిదేళ్ళు, ఒక కరెంట్ కంచె వెనక క్యాంప్‌లో బతికింది.",
  "Tharvaatha iravai enimidellu, oka current kanche venaka camp lo bathikindi.", 0, [
    S("a tall wire fence on concrete posts running along a snowy ridge above grey barracks", "the fence that held her for decades", "white insulators on the posts, snow on the wires",
      "long lens from far, 135 mm", label="28 YEARS", te="ఇరవై ఎనిమిదేళ్ళు", **CAMP)])
B("proof", "బయటికి వచ్చాక, అమెరికా కాంగ్రెస్ ముందు ఆమె చెప్పిన మాట ఇదే.",
  "Bayatiki vachaaka, America Congress mundu aame cheppina maata ide.", 0,
  scene=doc("Human Rights in North Korea: Challenges and Opportunities (House hearing, 20 September 2011)", H11, "WHY SHE WAS SENT",
            ["I only found out after I was out of that hell-on-earth camp number 18 why I was sent to the prison camp: Because my grandfather had defected South Korea during the Korean War."],
            "Because my grandfather had defected South Korea during the Korean War."), search="File:" + PANEL, callout="28 ఏళ్ళు", callout_sub="CAMP 18")
B("nofault", "ఆమె చేసిన తప్పు ఏమీ లేదు. శిక్ష... ఆమె తాత చేసిన పనికి.",
  "Aame chesina thappu emee ledu. Shiksha... aame thaatha chesina paniki.", 0, [
    S("an old black and white family photograph lying on a wooden table, the face of the grandfather in it scratched away", "the man the punishment was for",
      "bent photo corners, dust, a cracked glass frame beside it", "top-down close-up, 50 mm lens", label="HER GRANDFATHER", te="ఆమె తాత", **HOME70)], reveal=True)
B("south", "తాత చేసిందల్లా, యుద్ధం టైమ్‌లో దక్షిణ కొరియాకి వెళ్ళిపోవడం. అంతే.",
  "Thaatha chesindallaa, yuddham time lo Dakshina Korea ki vellipovadam. Anthe.", 0, [
    S("a long empty country road leading south through bare winter hills, one old wooden cart left at the side", "the road south in wartime",
                 "frozen puddles, a torn straw mat on the cart", "wide shot, 24 mm lens", cue="దక్షిణ",
                 setting="bare hills of the Korean countryside in 1951, no houses", weather="cold winter morning, low cloud", light="flat pale light",
                 grade="black and white war-era photograph look, soft grain", people="no people visible")])
B("why", "లోపల ఉన్నప్పుడు ఎందుకని అడిగితే చాలు, అక్కడ చంపేస్తారు.",
  "Lopala unnappudu endukani adigithe chaalu, akkada champesthaaru.", 0, [
    S("one bare wooden door of a grey barrack, shut, snow on the step", "a question nobody may ask", "an iron bolt, frost on the wood", "tight shot, 85 mm lens", **CAMP)], reveal=True)
B("humble", "వినడానికే బరువుగా ఉంది కదా. రండి, ఈ కథ మీతో కలిసి నేనూ మెల్లగా తెలుసుకుంటాను.",
  "Vinadaanike baruvugaa undi kadaa. Randi, ee katha meetho kalisi nenoo mellagaa thelusukuntaanu.", 0, [
    S("a narrow snowy mountain path at dusk with one small lantern glowing on a wooden post", "walking into the story together", "soft falling snow, bare trees", "wide shot, 28 mm lens")])
B("rule", "ఒకరి పనికి, మూడు తరాలకి శిక్ష వేసే ఆ రూల్ ఎలా పుట్టింది?",
  "Okari paniki, moodu tharaalaki shiksha vese aa rule elaa puttindi?", 0,
  scene=check("ఒకరి పనికి శిక్ష ఎవరికి?", ("తాత", True, 0.5), ("కొడుకు", True, 1.5), ("మనవరాలు", True, 2.6)), search="File:" + NIGHT)
B("name", "కిమ్ హే సూక్, అదే ఆ అమ్మాయి పేరు. చివరికి ఆమెకు ఏమైంది? వీడియో చివర్లో చెప్తాను.",
  "Kim Hye Sook, ade aa ammaayi peru. Chivariki aameku emaindi? Video chivarlo chepthaanu.", 0, [
    S("a schoolgirl standing alone at the edge of a misty mountain valley, seen from behind", "the girl whose story this is", "a cloth bag, bare trees, the valley below in mist",
      "wide shot from behind, 35 mm lens", people=GIRL, label="KIM HYE-SOOK")])

# ================================================================ 1 a mark from birth
b.look(search="File:" + NIGHT, **FILES)
B("file", "ఉత్తర కొరియాలో ప్రతి కుటుంబానికి ఒక ఫైల్ ఉంటుంది. అందులో మీ తాత కూడా ఉంటాడు.",
  "Uttara Korea lo prathi kutumbaaniki oka file untundi. Andulo mee thaatha kooda untaadu.", 1, [
    S("long steel shelves packed with brown cardboard folders tied with string", "every family has a file", "faded paper labels, dust on the shelves",
      "slow tracking view, 50 mm lens", label="THE FILE", te="కుటుంబ ఫైల్",
      **clip("long shelves of brown folders stand in a dim room under one bulb.", "the bulb sways a little and its light moves slowly over the folders.",
             "dust floats in the light, the folders stay still, the light stays steady to the end.", "slow sideways slide", "only the bulb light and the dust move", "a low hum, paper rustle"))])
B("ask", "ఆయన యుద్ధంలో ఎటు వైపు ఉన్నాడు? ఆస్తి ఉందా? ఏ దేవుణ్ణి నమ్మాడు?",
  "Aayana yuddhamlo etu vaipu unnaadu? Aasthi undaa? Ye devunni nammaadu?", 1, [
    S("an open file folder on a wooden desk with a small old photo clipped to the first page", "questions about a grandfather", "a fountain pen, a rubber stamp, a brass desk lamp",
      "top-down close-up, 50 mm lens")])
B("songbun", "జవాబులన్నీ కలిపి, మీ మీద ఒక ముద్ర పడుతుంది. దాని పేరు సోంగ్‌బున్.",
  "Javaabulannee kalipi, mee meeda oka mudra paduthundi. Daani peru Songbun.", 1, [
    S("a heavy rubber stamp held over a page in a file", "the mark that decides a life", "an ink pad, a worn wooden handle, a small shadow on the paper",
      "tight close-up, 85 mm lens", label="SONGBUN", te="పుట్టుక ముద్ర")])
B("decides", "అది మీరు ఎక్కడ ఉండాలో, ఏ ఉద్యోగం చేయాలో డిసైడ్ చేస్తుంది.",
  "Adi meeru ekkada undaalo, ye udyogam cheyyaalo decide chesthundi.", 1, [
    S("rows of identical grey apartment blocks on a wide empty avenue, one small low house far outside the city", "where you may live", "bare trees, a cold clear sky", "high wide shot, 24 mm lens", setting="a planned city of grey blocks in the 1960s", weather="cold clear day", light="flat winter sun", grade="muted grey, faded film", people="no people visible")])
B("all", "కాలేజీ సీట్ వస్తుందా, రేషన్ ఎంత, ఎవర్ని పెళ్ళి చేసుకోవచ్చు... అన్నీ అదే.",
  "College seat vasthundaa, ration entha, evarni pelli chesukovachu... annee ade.", 1,
  scene=check("ఈ ముద్ర ఏం డిసైడ్ చేస్తుంది?", ("ఎక్కడ ఉండాలి", True, 0.5), ("ఏ ఉద్యోగం", True, 1.4), ("ఎంత తిండి", True, 2.6), ("ఎవరితో పెళ్ళి", True, 3.8)),
  search="File:" + NIGHT)
B("ration", "మన దగ్గర రేషన్ కార్డ్ మార్చుకోవచ్చు. ఆ ముద్ర మాత్రం మనవళ్ళ దాకా వెళ్తుంది.",
  "Mana daggara ration card maarchukovachu. Aa mudra maathram manavalla daakaa velthundi.", 1, [
    S("a pale pink ration card lying on a steel plate beside a small heap of rice in an Indian kitchen", "our card can change", "a steel tumbler, a jute bag, morning light on a red floor",
      "top-down close-up, 50 mm lens", setting="a small kitchen in a Telugu town today", weather="warm morning", light="soft window light", grade="natural warm colours, real photo look",
      people="no people visible")])
B("three", "మొత్తం జనాన్ని మూడు గ్రూపులుగా విడదీశారు. పైన నమ్మకస్తులు, మధ్యలో ఊగిసలాడేవాళ్ళు.",
  "Mottham janaanni moodu groupulugaa vidadeeshaaru. Paina nammakasthulu, madhyalo oogisalaadevaallu.", 1, [
    S("three stacks of brown folders on a desk, one tall, one middle, one small, each tied with a different coloured string", "three groups of people", "red, grey and black strings",
      "eye level, 35 mm lens", label="CORE  |  WAVERING", te="నమ్మకస్తులు | ఊగిసలాట")])
B("hostile", "కింద ఉన్న మూడో గ్రూప్ పేరు వింటే షాకవుతారు. శత్రువుల క్లాస్!",
  "Kinda unna moodo group peru vinte shock avuthaaru. Shathruvula class!", 1, [
    S("one thin folder tied with black string set apart at the far end of an empty desk", "the third group", "a long shadow from the lamp", "tight close-up, 85 mm lens",
      label="HOSTILE CLASS", te="శత్రువుల క్లాస్")], reveal=True)
B("fiftyone", "మూడు గ్రూపుల లోపల మళ్ళీ యాభై ఒక్క రకాలు. కళ్లు తిరిగే లెక్క.",
  "Moodu groupula lopala malli yaabhai okka rakaalu. Kallu thirige lekka.", 1, [
    S("a wall of small wooden index drawers, each with a blank brass label holder", "fifty-one boxes for people", "brass handles, worn wood", "wide shot, 28 mm lens", label="51 CATEGORIES",
      te="యాభై ఒక్క రకాలు")])
B("report", "రెండు వేల పన్నెండులో, ఒక రీసెర్చ్ రిపోర్ట్ ఈ సిస్టమ్‌ని ఇలా రాసింది.",
  "Rendu vela pannendulo, oka research report ee system ni ilaa raasindi.", 1,
  scene=doc("Marked for Life: Songbun, North Korea's Social Classification System (HRNK, 2012)", SONG, "51 CATEGORIES",
            ["These many categories are grouped into three broad castes: the core, wavering, and hostile classes."],
            "the core, wavering, and hostile classes"), search="File:" + NIGHT)
B("speech", "నైంటీన్ ఫిఫ్టీ ఎయిట్‌లో, అప్పటి నాయకుడు కిమ్ ఇల్ సుంగ్ ఒక లెక్క చెప్పాడు.",
  "Nineteen fifty eight lo, appati naayakudu Kim Il Sung oka lekka cheppaadu.", 1, [
    S("an old valve radio on a shelf in a dim room, its dial glowing faintly", "a speech on the radio", "a lace cloth under the radio, a clock on the wall", "medium shot, 50 mm lens",
      setting="a plain room in 1958", weather="quiet evening", light="the warm dial glow and one bulb", grade="faded black and white photograph look, soft grain", people="no people visible")])
B("percent", "నమ్మకస్తులు పాతిక శాతం, మధ్యలో యాభై ఐదు, శత్రువులు ఇరవై శాతం.",
  "Nammakasthulu paathika shaatham, madhyalo yaabhai aidu, shathruvulu iravai shaatham.", 1, [
    S("three neat piles of grain on a dark wooden table, one middle-sized, one very large, one small", "a whole country divided", "a wooden scoop, a lamp from one side",
      "top-down, 35 mm lens", label="25%  |  55%  |  20%")])
B("twenty", "అంటే వంద మందిలో ఇరవై మంది, పుట్టకముందే అనుమానితులు.",
  "Ante vanda mandilo iravai mandi, puttakamunde anumaanithulu.", 1, [
    S("a row of small empty baby cots in a bare hospital room, one cot in the shadow", "suspected before birth", "white iron cots, folded blankets", "wide shot, 28 mm lens",
      setting="a plain 1960s hospital ward", weather="still air", light="cold window light", grade="muted grey-blue, faded film look", people="no people visible")], reveal=True)
B("y1964", "నైంటీన్ సిక్స్టీ ఫోర్‌లో, దేశంలో ప్రతి మనిషి మీద ఎంక్వైరీ మొదలైంది.",
  "Nineteen sixty four lo, deshamlo prathi manishi meeda enquiry modalaindi.", 1, [
    S("a clerk's hands writing in a thick ledger under a desk lamp, a tall pile of forms beside it", "every citizen investigated", "an inkwell, carbon paper, a rubber stamp",
      "tight close-up, 85 mm lens", people="only the hands of an office clerk in a dark 1960s jacket sleeve, no face")])
B("cousins", "మూడు తరాల దాకా వెతికారు. సెకండ్ కజిన్స్, భార్య వైపు బాబాయిలు కూడా.",
  "Moodu tharaala daakaa vethikaaru. Second cousins, bhaarya vaipu baabaayilu kooda.", 1,
  scene=doc("Marked for Life: Songbun, North Korea's Social Classification System (HRNK, 2012)", SONG, "THREE GENERATIONS",
            ["directives for investigating each individual, reaching out as far as three generations, to second cousins, to a spouse's uncles and aunts, and to similar levels for the mother's side of the family."],
            "reaching out as far as three generations"), search="File:" + NIGHT)
B("copies", "ప్రతి రిపోర్ట్‌కి మూడు కాపీలు. ఒకటి పార్టీకి, రెండు పోలీసులకి.",
  "Prathi report ki moodu copylu. Okati party ki, rendu police ki.", 1, [
    S("three identical carbon copies of one typed report fanned out on a desk", "one file, three copies", "carbon paper, a paper clip, a typewriter edge",
      "top-down close-up, 50 mm lens")])
B("marry", "కింద గ్రూప్ వాళ్ళతో పెళ్ళి? అది ఊహించలేని విషయం అని ఆ రిపోర్ట్ రాసింది.",
  "Kinda group vaallatho pelli? Adi oohinchaleni vishayam ani aa report raasindi.", 1, [
    S("two plain wedding cups on a low table, one of them tipped over", "a marriage that cannot happen", "a folded red cloth, rice grains spilled", "tight close-up, 85 mm lens", **HOME70)])
B("apart", "కొందరు రీసెర్చర్స్ దీన్ని దక్షిణాఫ్రికా అపార్థైడ్‌తో పోల్చారు. అక్కడ రంగు, ఇక్కడ తాత.",
  "Kondaru researchers deenni Dakshina Africa apartheid tho polchaaru. Akkada rangu, ikkada thaatha.", 1, [
    S("an old family photo album lying open on a table, one photo missing and only a pale square left where it was", "the grandfather decides", "faded paper corners, dust", "top-down close-up, 50 mm lens", **HOME70)], reveal=True)

# ================================================================ 2 families that vanish
b.look(search="File:" + NIGHT, **CAMP)
B("twist", "కానీ ఇక్కడే కథ అడ్డం తిరుగుతుంది. ఫైల్‌లో మరక పడితే ఏమవుతుంది?",
  "Kaani ikkade katha addam thiruguthundi. File lo maraka padithe emavuthundi?", 2, [
    S("a single drop of black ink spreading on a page in an open file", "one stain on a file", "a pen lying beside it, lamp light", "macro close-up, 100 mm lens", **FILES)])
B("vanish", "రాజకీయంగా పెద్ద తప్పు చేశారని అనుమానం వస్తే, ఆ మనిషి మాయమవుతాడు.",
  "Raajakeeyamgaa pedda thappu chesaarani anumaanam vasthe, aa manishi maayamavuthaadu.", 2, [
    S("an empty chair at a dinner table, a bowl of soup still steaming in front of it", "the man who did not come home", "chopsticks, a small radio, a coat on the hook",
      "eye level, 35 mm lens", **HOME70)])
B("notrial", "కోర్ట్ లేదు, తీర్పు లేదు. ఇంట్లో వాళ్ళకి కూడా ఏమీ చెప్పరు.",
  "Court ledu, theerpu ledu. Intlo vaallaki kooda emee chepparu.", 2,
  scene=check("మాయమైన మనిషికి ఏం దొరుకుతుంది?", ("కోర్ట్", False, 0.4), ("తీర్పు", False, 1.4), ("ఇంటికి కబురు", False, 2.6)), search="File:" + NIGHT)
B("kwanliso", "అతను వెళ్ళేది ఒక రాజకీయ ఖైదీల క్యాంప్‌కి. దాన్ని క్వాన్లిసో అంటారు.",
  "Athanu vellendi oka raajakeeya khaideela camp ki. Daanni kwanliso antaaru.", 2, [
    S("rows of low grey barracks in a snowy valley seen from a ridge", "a camp for political prisoners", "smoke from a few chimneys, a dirt track", "high wide shot, 28 mm lens",
      label="KWANLISO", te="రాజకీయ ఖైదీల క్యాంప్")])
B("family", "చాలాసార్లు అతనితో పాటు, మొత్తం కుటుంబాన్ని కూడా తీసుకెళ్ళేవాళ్ళు.",
  "Chaalaasaarlu athanitho paatu, mottham kutumbaanni kooda theesukellevaallu.", 2, [
    S("a pile of small cloth bundles and one child's shoe left at the door of an empty house", "the whole family taken", "an open door, snow blowing in", "low angle, 35 mm lens", **ROAD)])
B("unreport", "రెండు వేల పద్నాలుగులో, ఐక్యరాజ్యసమితి కమిషన్ రిపోర్ట్ ఈ మాట రాసింది.",
  "Rendu vela padnaalugulo, Aikyaraajyasamithi commission report ee maata raasindi.", 2,
  scene=doc("Report of the commission of inquiry on human rights in the DPRK (A/HRC/25/63, 2014)", COI, "TO THE THIRD GENERATION",
            ["In the past, it was common that the authorities sent entire families to political prison camps for political crimes committed by close relatives (including forebears, to the third generation) on the basis of the principle of guilt by association."],
            "to the third generation"), search="File:" + PANEL, callout="3 తరాలు", callout_sub="GUILT BY ASSOCIATION")
B("yeon", "కొరియన్ భాషలో దానికి ఒక పేరుంది. యోన్ జ్వా జే, అంటే బంధుత్వంతో వచ్చే నేరం.",
  "Korean bhaashalo daaniki oka perundi. Yeon jwa je, ante bandhuthvamtho vache neram.", 2, [
    S("an old wooden family altar shelf with three small framed photos turned face down", "guilt that comes with a family name", "a candle stub, dust", "medium close-up, 50 mm lens",
      label="GUILT BY ASSOCIATION", te="బంధుత్వపు శిక్ష", **HOME70)])
B("everyone", "తాత తప్పు చేస్తే కొడుకు, మనవడు, మనవరాలు... అందరూ లోపలికే.",
  "Thaatha thappu chesthe koduku, manavadu, manavaraalu... andaroo lopalike.", 2, [
    S("three pairs of shoes in a row at a barrack door, a man's boots, a woman's shoes, a child's small shoes, snow around them", "three generations inside", "frost, a wooden step",
      "low close-up, 50 mm lens")])
B("life", "క్యాంప్‌లో శిక్ష చాలావరకు జీవితాంతం. బయటికి వచ్చే దారి ఉండదు.",
  "Camp lo shiksha chaalaavaraku jeevithaantham. Bayatiki vache daari undadu.", 2, [
    F("snow mountains", "File:" + NIGHT + "#5"), S("a closed iron gate in a high fence at the end of a snowy track", "no road out", "a padlock, snow on the bars", "eye level, 50 mm lens", cue="దారి")])
B("howmany", "ఉత్తర కొరియా క్యాంపుల్లో ఇప్పుడు ఎంత మంది ఉన్నారు? కరెక్ట్ లెక్క ఎవరికీ తెలియదు.",
  "Uttara Korea campullo ippudu entha mandi unnaaru? Correct lekka evarikee theliyadu.", 2, [
    S("a dark snowy valley at night with a few faint lights scattered far apart", "how many inside?", "falling snow, black hills", "long lens, 135 mm", **{**CAMP, "light": "a few faint distant lights in deep blue night, steady to the end"})])
B("estimate", "బయటి అంచనా, ఎనభై వేల నుంచి లక్షా ఇరవై వేల మంది. మామూలు విషయం కాదు.",
  "Bayati anchanaa, enabhai vela nunchi lakshaa iravai vela mandi. Maamoolu vishayam kaadu.", 2, [
    S("hundreds of thin grey blankets folded in long rows on wooden bunks in a cold barrack", "tens of thousands inside", "rough wood, frost on a small window", "wide shot, 24 mm lens",
      label="80,000 - 1,20,000", te="ఖైదీల అంచనా")])
B("one200", "అంటే ఆ దేశంలో ప్రతి రెండొందల మందిలో ఒకరు క్యాంప్‌లో. దిమ్మతిరిగే లెక్క.",
  "Ante aa deshamlo prathi rendondala mandilo okaru camp lo. Dimmathirige lekka.", 2, [
    S("a crowded school assembly ground seen from high above, one small empty gap in the rows", "one in every two hundred", "dust, a flagless pole, morning shadows",
      "very high top-down, 24 mm lens", setting="a big school ground in a small town", weather="clear morning", light="soft early sun", grade="natural muted colours",
      people="many schoolchildren in plain uniforms seen from very high above, tiny, no faces", label="1 IN 200", te="రెండొందల మందిలో ఒకరు")], reveal=True)
B("school", "మన ఊరి స్కూల్‌లో ఐదు క్లాసుల పిల్లలు ఉంటే, అందులో ఒకరు మాయం.",
  "Mana oori school lo aidu classula pillalu unte, andulo okaru maayam.", 2, [
    S("an empty wooden school bench in a sunny Telugu village classroom, a slate and a chalk left on it", "one empty seat", "a blackboard behind, a tiffin box on the floor",
      "eye level, 35 mm lens", setting="a government school classroom in an Andhra village today", weather="warm day", light="soft window light", grade="natural warm colours",
      people="no people visible")])
B("deny", "కానీ ప్రభుత్వం ఏమంటుంది? అలాంటి క్యాంపులే లేవు అని.",
  "Kaani prabhuthvam emantundi? Alaanti campule levu ani.", 2, [
    S("a thick fog covering a whole mountain valley, only the top of one fence post visible", "they say there are no camps", "grey fog, a crow on the post", "long lens, 135 mm")])
B("satmap", "కానీ పై నుంచి తీసిన శాటిలైట్ ఫోటోల్లో, ఆ క్యాంపులు క్లియర్‌గా కనిపిస్తున్నాయి.",
  "Kaani pai nunchi theesina satellite photollo, aa campulu clear gaa kanipisthunnaayi.", 2,
  scene=geomap([([125.7526, 39.0197], "PYONGYANG", 0.4), ([126.3009, 39.5719], "CAMP 18", 1.6), ([126.95, 39.6385], "CAMP 15", 2.8)]), search="File:" + NIGHT, callout="80,000+", callout_sub="POLITICAL PRISONERS")
B("camp18", "అందులో ఒకటి, క్యాంప్ నంబర్ ఎయిటీన్. మన కిమ్ హే సూక్ కథ అక్కడే.",
  "Andulo okati, camp number eighteen. Mana Kim Hye Sook katha akkade.", 2, [
    S("a grey valley with a coal heap and barracks under low snow clouds", "the valley of Camp 18", "a mine tower, a black coal heap, snow", "wide shot, 24 mm lens", label="CAMP 18")])

# ================================================================ 3 camp eighteen
b.look(search="File:" + NIGHT, **CAMP)
B("father", "నైంటీన్ సెవెంటీ ఫోర్, డిసెంబర్. స్టేట్ సెక్యూరిటీ వాళ్ళు ఆమె నాన్నని తీసుకెళ్ళారు.",
  "Nineteen seventy four, December. State security vaallu aame naannani theesukellaaru.", 3, [
    S("an old dark sedan car parked in an empty snowy street at night, headlights on, one door open", "the night her father was taken", "falling snow in the headlights, a dark doorway",
      "wide shot, 35 mm lens", setting="an empty street of grey apartment blocks in a North Korean town in 1974", weather="cold night, light snow", light="two car headlights, steady to the end",
      grade="dark blue and grey, faded film look", people="no people visible",
      **clip("an old dark car stands in an empty snowy street at night with its headlights on.", "snow falls slowly through the beams of the headlights.",
             "the snow keeps falling, the car stays still, the light stays steady to the end.", "locked camera, slow push", "only falling snow moves", "engine idling, wind"))])
B("never", "ఆయన మళ్ళీ కనిపించలేదు. ఏమైందో తెలియదని, ముప్పై ఏళ్ళ తర్వాత కూడా చెప్పింది.",
  "Aayana malli kanipinchaledu. Emaindo theliyadani, muppai ella tharvaatha kooda cheppindi.", 3, [
    S("a man's coat still hanging on a hook by a door in an empty room", "he never came back", "a hat on the shelf, dust", "medium shot, 50 mm lens", **HOME70)])
B("feb75", "రెండు నెలల తర్వాత, ఫిబ్రవరి నైంటీన్ సెవెంటీ ఫైవ్. ఇప్పుడు ఆ పదమూడేళ్ళ అమ్మాయి వంతు.",
  "Rendu nelala tharvaatha, February nineteen seventy five. Ippudu aa padamoodella ammaayi vanthu.", 3, [
    S("a schoolgirl standing still on a snowy road, a dark car waiting further down", "now it is her turn", "her cloth bag, tyre tracks in the snow", "wide shot from behind, 35 mm lens", people=GIRL, **{k: v for k, v in ROAD.items() if k != "people"})])
B("dragged", "ఆమెని, ఇంట్లో వాళ్ళని, బుక్‌చాంగ్ అనే చోట ఉన్న క్యాంప్‌కి లాక్కెళ్ళారు.",
  "Aameni, intlo vaallani, Bukchang ane chota unna camp ki laakkellaaru.", 3, [
    S("an old covered army truck parked at a camp gate in the snow, its back open and empty", "taken to Bukchang", "tyre tracks, a wooden gate, a guard hut with a small light",
      "wide shot, 28 mm lens", label="BUKCHANG")])
B("fence", "చుట్టూ ఎత్తైన కరెంట్ కంచె. మూడు వేల వోల్ట్స్ కంటే ఎక్కువ, అని ఆమె చెప్పింది.",
  "Chuttoo etthaina current kanche. Moodu vela volts kante ekkuva, ani aame cheppindi.", 3, [
    S("a tall electric fence of many tight wires on concrete posts with white ceramic insulators, snow falling", "the fence around the camp", "snow gathering on the wires, a dark mountain behind",
      "low angle, 35 mm lens", label="3,000 VOLTS", te="కరెంట్ కంచె",
      **clip("a tall wire fence on concrete posts stands in a snowy valley.", "snow falls slowly past the wires.", "the snow keeps falling, the fence stays still, the light stays steady to the end.",
             "very slow push forward", "only the falling snow moves", "wind, a faint electric hum"))])
B("tenrules", "లోపలికి రాగానే పది రూల్స్ కంఠతా పట్టించారు. పిల్లలతో సహా అందరికీ.",
  "Lopaliki raagaane padi rules kanthathaa pattinchaaru. Pillalatho sahaa andarikee.", 3, [
    S("a bare wooden board on a barrack wall with ten blank paper sheets pinned on it", "ten rules to learn by heart", "rusty pins, frost on the wall", "eye level, 50 mm lens",
      label="10 RULES", te="పది రూల్స్")])
B("onerule", "అందులో ఒక్క రూల్ వింటే చాలు, ఎవరికైనా ఒళ్ళు జలదరిస్తుంది.",
  "Andulo okka rule vinte chaalu, evarikainaa ollu jaladharisthundi.", 3, [
    S("one paper sheet on the board lit by a small lamp while the others stay in shadow", "the one rule that matters", "a single pin, torn edges", "tight close-up, 85 mm lens")])
B("theruledoc", "మీరు ఇక్కడికి ఎందుకు వచ్చారో, మీరు తెలుసుకోకూడదు. తెలుసుకుంటే, కాల్చేస్తారు.",
  "Meeru ikkadiki enduku vachaaro, meeru thelusukokoodadu. Thelusukunte, kaalchesthaaru.", 3,
  scene=doc("Testimony of Kim Hye Sook, US House hearing, 20 September 2011", H11, "RULE: DO NOT ASK WHY",
            ["One of the rules was that the prisoners were not supposed to know the reason for ending up in the prison camp, and those found violating this rule will be relentlessly executed by a firing squad."],
            "not supposed to know the reason"), search="File:" + PANEL, reveal=True)
B("imagine", "ఒక్కసారి ఊహించండి. పదమూడేళ్ళ పిల్ల, ఎందుకని కూడా అడగలేకపోయింది. మీరైతే ఏం చేసేవాళ్ళు?",
  "Okkasaari oohinchandi. Padamoodella pilla, endukani kooda adagalekapoyindi. Meeraithe em chesevaallu?", 3, [
    S("a schoolgirl sitting on a bunk in a dim barrack, seen from behind, looking at a small frosted window", "she could not even ask", "a thin blanket, frost on the glass",
      "medium shot from behind, 50 mm lens", people=GIRL)])
B("lessons", "చిన్న పిల్లలకి కొంచెం చదువు. కొరియన్ అక్షరాలు, అంతే.",
  "Chinna pillalaki konchem chaduvu. Korean aksharaalu, anthe.", 3, [
    S("a few worn slates and chalk pieces on a rough wooden bench in a cold barrack room", "a little schooling", "a broken chalk stick, a small stove", "top-down, 35 mm lens")])
B("mine", "పదహారు, పదిహేడేళ్ళు రాగానే, ఒక్కరూ మిగలకుండా అందరూ బొగ్గు గనిలోకి.",
  "Padahaaru, padihedellu raagaane, okkaroo migalakundaa andaroo boggu ganiloki.", 3, [
    S("the dark mouth of a coal mine tunnel in a hillside, wooden supports, a lamp hanging at the entrance", "into the coal mine", "rail tracks, black dust, snow on the hill",
      "eye level wide, 28 mm lens", label="COAL MINE", te="బొగ్గు గని",
      **clip("the dark mouth of a coal mine with one oil lamp hanging at the entrance.", "the lamp swings very slightly and black dust drifts in its light.",
             "the dust keeps drifting, the tunnel stays dark, the light stays steady to the end.", "locked camera", "only the lamp and dust move", "dripping water, a far echo"))])
B("hours", "రోజుకి పదహారు నుంచి పద్దెనిమిది గంటల పని. సెలవు అనే మాటే లేదు.",
  "Rojuki padahaaru nunchi paddenimidi gantala pani. Selavu ane maate ledu.", 3, [
    F("coal mine", "File:" + NIGHT + "#25"), S("a row of empty coal carts on narrow rails outside a mine at night under one floodlight", "work without rest", "coal dust, frost", "wide shot, 28 mm lens",
                             label="16-18 HOURS", te="రోజుకి పని")])
B("food", "ఇక తిండి సంగతి వింటే, మీకు నమ్మబుద్ధి కూడా కాదు.",
  "Ika thindi sangathi vinte, meeku nammabuddhi kooda kaadu.", 3, [
    S("an empty dented tin bowl on a rough wooden table", "the food they were given", "a wooden spoon, a crack in the table", "tight close-up, 85 mm lens")])
B("corn", "ఏడుగురు ఉన్న కుటుంబానికి, నెలకి దాదాపు ఐదు కిలోల మొక్కజొన్న.",
  "Edugurunna kutumbaaniki, nelaki daadaapu aidu kilola mokkajonna.", 3,
  scene=check("ఏడుగురికి నెలకి ఏం దొరికేది?", ("మొక్కజొన్న, దాదాపు 4.5 కిలోలు", True, 0.6), ("బెరడు, గడ్డి గంజి", True, 1.8), ("తెల్ల అన్నం", False, 3.0)),
  search="File:" + NIGHT, callout="4.5 కిలోలు", callout_sub="7 PEOPLE, 1 MONTH")
B("ourrice", "అంటే మన ఇంట్లో ఒక్క వారానికి సరిపోయే బియ్యం కూడా కాదు.",
  "Ante mana intlo okka vaaraaniki saripoye biyyam kooda kaadu.", 3, [
    S("a steel drum of rice in a Telugu kitchen with a small steel measure on top", "less than our one week", "a jute sack, morning light", "medium close-up, 50 mm lens",
      setting="a small kitchen in a Telugu home today", weather="warm morning", light="soft window light", grade="natural warm colours, real photo look", people="no people visible")])
B("bark", "మిగతాది చెట్టు బెరడు, గడ్డి కలిపిన గంజి. రోజుకి ఒక్క పూటే.",
  "Migathaadi chettu beradu, gaddi kalipina ganji. Rojuki okka poote.", 3, [
    S("a pot of thin green-grey gruel with grass and strips of tree bark on a small fire", "bark and grass", "smoke, a dented pot, frost on the ground", "tight close-up, 85 mm lens")])
B("wish", "లోపల ఆ పాపకి ఒకే ఒక్క కోరిక ఉండేది. ఏంటో గెస్ చేయగలరా?",
  "Lopala aa paapaki oke okka koorika undedi. Ento guess cheyagalaraa?", 3, [
    S("a schoolgirl sitting alone at a barrack window at night, seen from behind, looking at the dark", "her one single wish", "frost flowers on the glass", "medium shot from behind, 50 mm lens", people=GIRL)])
B("rice", "ఒక్క పూట, ఒక్క గిన్నె నిండా తెల్ల అన్నం... ఆ కోరిక తీరిందా?",
  "Okka poota, okka ginne nindaa thella annam... aa koorika theerindaa?", 3, [
    S("one plain bowl full of hot white rice on a bare wooden table, steam rising", "her only wish", "a pair of wooden chopsticks, dark background", "tight close-up, 85 mm lens", hero=True,
      label="ONE BOWL OF RICE", te="ఒక్క గిన్నె అన్నం", setting="a bare dark room", weather="still air", light="one soft warm light from the side", grade="warm and simple, natural photograph",
      people="no people visible",
      **clip("one bowl of white rice sits on a dark wooden table.", "thin steam rises slowly from the rice.", "the steam keeps rising and fading, the bowl stays still, the light stays steady to the end.",
             "very slow push forward", "only the steam moves", "quiet room tone"))], reveal=True)
B("lungs", "బొగ్గు గనిలో పన్నెండేళ్ళకు పైగా పని. ఊపిరితిత్తుల్లో నల్ల దుమ్ము నిండిపోయింది.",
  "Boggu ganilo pannendellaku paigaa pani. Oopirithitthullo nalla dummu nindipoyindi.", 3, [
    S("black coal dust hanging in the air inside a low mine tunnel lit by one lamp", "black dust", "wooden props, wet black walls", "medium shot, 35 mm lens", label="BLACK LUNG", te="నల్ల దుమ్ము")])
B("lost", "అదే క్యాంప్‌లో ఆమె నానమ్మ, అమ్మ, బ్రదర్ చనిపోయారు.",
  "Ade camp lo aame naanamma, amma, brother chanipoyaaru.", 3,
  scene=check("క్యాంప్‌లో ఆమె కోల్పోయింది", ("నానమ్మ", False, 0.5), ("అమ్మ", False, 1.4), ("బ్రదర్", False, 2.3)), search="File:" + NIGHT)
B("accident", "భర్త కూడా అక్కడే పోయాడు. రికార్డుల్లో మాత్రం వాటిని ప్రమాదాలు అని రాశారు.",
  "Bhartha kooda akkade poyaadu. Recordullo maathram vaatini pramaadaalu ani raashaaru.", 3, [
    S("an open register on a desk with a few short lines of handwriting, too blurred to read, a stamp beside it", "written down as accidents", "a lamp, an ink stamp",
      "top-down close-up, 50 mm lens", **FILES)])
B("released", "ఇలా ఇరవై ఎనిమిదేళ్ళు గడిచాయి. ఒక రోజు ఆమెని బయటికి వదిలేశారు.",
  "Ilaa iravai enimidellu gadichaayi. Oka roju aameni bayatiki vadileshaaru.", 3, [
    S("an iron camp gate standing open on a snowy road, the road going away into mist", "the gate opens", "melting snow, a crow on the post", "wide shot, 28 mm lens")])
B("relative", "అప్పుడే ఒక బంధువు నోటి నుంచి, ఆ కారణం మొదటిసారి తెలిసింది.",
  "Appude oka bandhuvu noti nunchi, aa kaaranam modatisaari thelisindi.", 3, [
    S("two cups of tea on a low table in a small poor room, a hand resting on the table", "a relative tells her", "a cracked teapot, a small window", "tight close-up, 85 mm lens",
      people="only an old woman's hand in a plain sleeve, no face", **{k: v for k, v in HOME70.items() if k != "people"})])
B("reason", "కొరియా యుద్ధం టైమ్‌లో, ఆమె తాత దక్షిణానికి వెళ్ళిపోయాడు. అంతే.",
  "Korea yuddham time lo, aame thaatha dakshinaaniki vellipoyaadu. Anthe.", 3,
  scene=geomap([([126.3009, 39.5719], "CAMP 18", 0.4), ([126.9783, 37.5667], "SOUTH (SEOUL)", 2.0)], [([126.3009, 39.5719], [126.9783, 37.5667], 1.2)]),
  search="File:" + NIGHT, reveal=True)
B("nowhere", "కానీ అప్పటికి, కంప్లైంట్ చేయడానికి కూడా ఆమెకు ఏ దారీ లేదు.",
  "Kaani appatiki, complaint cheyyadaaniki kooda aameku ye daaree ledu.", 3, [
    S("a woman's thin silhouette standing at a crossroads of empty snowy roads, seen from far behind", "nowhere to go", "bare trees, grey sky", "very wide shot, 24 mm lens",
      people="one thin woman in a plain dark coat seen from far behind, tiny in the frame, no face", **{k: v for k, v in ROAD.items() if k != "people"})])
B("another", "అదే రోజు, అదే కమిటీ ముందు, ఇంకో కిమ్ కూడా మాట్లాడింది. ఆమె కథ ఇంకా వింత.",
  "Ade roju, ade committee mundu, inko Kim kooda maatlaadindi. Aame katha inkaa vintha.", 3, [
    S("an empty witness table with two microphones and two glasses of water in a hearing room", "two women, one day", "name card holders with no names, wooden panels",
      "eye level, 50 mm lens", **HALL)])

# ================================================================ 4 for knowing a secret
b.look(search="File:" + PANEL, **HOME70)
B("dancer", "ఆమె పేరు కిమ్ యంగ్ సూన్. ఒకప్పుడు స్టేజ్ మీద డాన్స్ చేసే ప్రొఫెషనల్ డాన్సర్.",
  "Aame peru Kim Young Soon. Okappudu stage meeda dance chese professional dancer.", 4, [
    S("an empty theatre stage with a single spotlight on the boards and a pair of old dance shoes", "she was a dancer", "red curtains, dust in the light", "wide shot, 28 mm lens",
      setting="an old theatre in 1960s Pyongyang", weather="still air indoors", light="one warm spotlight", grade="faded 1960s colour film, soft grain", people="no people visible",
      label="KIM YOUNG-SOON")])
B("hero", "ఫైల్‌లో వాళ్ళ కుటుంబానికి మంచి పేరే ఉండేది. అన్న యుద్ధంలో చనిపోయిన హీరో.",
  "File lo vaalla kutumbaaniki manchi pere undedi. Anna yuddhamlo chanipoyina hero.", 4, [
    S("an old framed black and white photo of a young soldier on a wall above a small shelf with a medal box", "a family with a war hero", "a dried flower, dust on the frame",
      "medium close-up, 50 mm lens")])
B("friend", "ఆమెకు ఒక స్కూల్ ఫ్రెండ్ ఉంది. పేరు సాంగ్ హే రిమ్.",
  "Aameku oka school friend undi. Peru Song Hye Rim.", 4, [
    S("two schoolgirls in 1950s school uniforms walking together down a tree-lined path, seen from behind", "two friends", "fallen leaves, satchels", "wide shot from behind, 35 mm lens",
      setting="a tree-lined school path in 1950s Pyongyang", weather="autumn afternoon", light="soft gold light", grade="faded 1950s colour film",
      people="two Korean schoolgirls in plain dark uniforms seen only from behind, faces never visible")])
B("secretlove", "తర్వాత ఆ ఫ్రెండ్, ఎవరికీ తెలియకుండా, అప్పటి నాయకుడి కొడుకు కిమ్ జోంగ్ ఇల్ జీవితంలోకి వెళ్ళింది.",
  "Tharvaatha aa friend, evarikee theliyakundaa, appati naayakudi koduku Kim Jong Il jeevithamloki vellindi.", 4, [
    S("a tall closed gate of a guarded villa at night behind trees, one window lit", "a hidden life behind a gate", "a long wall, bare trees", "long lens, 135 mm",
      setting="a walled villa among trees in 1969", weather="quiet night", light="one lit window and moonlight", grade="dark blue, faded film look", people="no people visible")])
B("statesecret", "అప్పట్లో అది దేశంలోనే పెద్ద సీక్రెట్. కిమ్ యంగ్ సూన్‌కి మాత్రం అది తెలుసు.",
  "Appatlo adi deshamlone pedda secret. Kim Young Soon ki maathram adi thelusu.", 4,
  scene=doc("Detailed findings of the commission of inquiry on human rights in the DPRK (A/HRC/25/CRP.1, 2014)", CRP, "A STATE SECRET",
            ["Ms Kim Young-soon knew about the relationship in 1969 when it was still a state secret."], "when it was still a state secret"), search="File:" + PANEL)
B("car", "నైంటీన్ సెవెంటీ, ఆగస్ట్ ఒకటి. ఆమెని బలవంతంగా ఒక కారులో ఎక్కించారు.",
  "Nineteen seventy, August okati. Aameni balavanthamgaa oka kaarulo ekkinchaaru.", 4, [
    S("an old black sedan with an open back door parked on an empty city street on a grey morning", "taken into a car", "wet road, a dropped handbag on the pavement",
      "wide shot, 35 mm lens", setting="a quiet street of grey buildings in 1970", weather="grey summer morning after rain", light="flat grey light",
      grade="faded 1970s colour film", people="no people visible")])
B("write", "రెండు నెలలు ఒకటే పని. నీ జీవితం మొత్తం రాయి, ఏదీ వదలొద్దు.",
  "Rendu nelalu okate pani. Nee jeevitham mottham raayi, edee vadaloddu.", 4, [
    S("a tall stack of handwritten pages on a bare table in an interrogation room, a pencil worn short", "write your whole life", "a bare bulb, a metal chair", "high angle, 35 mm lens",
      setting="a bare windowless room in 1970", weather="still air", light="one bare bulb", grade="cold grey-green, faded film", people="no people visible",
      label="2 MONTHS", te="రెండు నెలలు")])
B("honest", "ఆమె నిజాయితీగా రాసింది. ఫ్రెండ్ ఇంటికి వచ్చిన రోజు గురించి కూడా.",
  "Aame nijaayitheegaa raasindi. Friend intiki vachina roju gurinchi kooda.", 4, [
    S("a woman's hand writing with a pencil on lined paper", "she wrote the truth", "pencil shavings, the edge of a metal table", "macro close-up, 100 mm lens",
      people="only a woman's hand in a plain sleeve, no face")])
B("yodok", "అక్టోబర్ ఒకటి. ఆమెతో కలిపి ఇంట్లో ఏడుగురు, యోడొక్ క్యాంప్‌కి.",
  "October okati. Aametho kalipi intlo eduguru, Yodok camp ki.", 4, [
    S("seven small cloth bundles lined up on the floor of an empty room by an open door", "seven people, one punishment", "dust, a fallen curtain", "low wide shot, 28 mm lens",
      label="YODOK  |  7 PEOPLE")])
B("labels", "అక్కడ ఖైదీలకి రెండు లేబుల్స్. తప్పు చేసిన ఒక్కరు, ఊరికే వెంట వచ్చిన మిగతావాళ్ళు.",
  "Akkada khaideelaki rendu labels. Thappu chesina okkaru, oorike venta vachina migathaavaallu.", 4,
  scene=doc("Testimony of Kim Young Soon, US House hearing, 20 September 2011", H11, "TWO KINDS OF PRISONERS",
            ["The person who committed the crime was labeled the conspirator or ring leader, while those taken along for yeon-jwa-jweh, a Korean word for guilt by association, were labeled nonprincipal criminals"],
            "those taken along"), search="File:" + PANEL)
B("kids", "వెంట వచ్చినవాళ్ళలో ఆమె అమ్మానాన్న, ఇంకా నలుగురు చిన్న పిల్లలు.",
  "Venta vachinavaallalo aame ammaanaanna, inkaa naluguru chinna pillalu.", 4, [
    S("four pairs of small children's shoes of different sizes in a row on a barrack step in the snow", "her four children", "frost, a wooden step", "low close-up, 50 mm lens",
      label="AGES 3, 5, 7, 10", **CAMP)])
B("dawn", "అక్కడ రోజు ఇలా మొదలు. తెల్లవారుజామున మూడున్నరకే లేవాలి, నాలుగున్నరకి పని.",
  "Akkada roju ilaa modalu. Thellavaarujaamuna moodunnarake levaali, naalugunnaraki pani.", 4, [
    F("dark winter morning", "File:" + NIGHT + "#35"), S("a dark barrack window before dawn with a clock showing half past three", "half past three", "frost on the glass, a cold stove", "tight shot, 85 mm lens", cue="తెల్లవారుజామున", **CAMP)])
B("parents", "ఆకలితో ఆమె అమ్మానాన్న ఇద్దరూ, ఆ క్యాంప్‌లోనే కన్నుమూశారు. ఒక కొడుకు కూడా.",
  "Aakalitho aame ammaanaanna iddaroo, aa camp lone kannumooshaaru. Oka koduku kooda.", 4, [
    S("two worn straw sandals and a child's cap left on a snowy grave mound under a bare tree", "the family she lost", "dry grass, grey sky", "wide shot, 35 mm lens", **CAMP)])
B("y1979", "తొమ్మిదేళ్ళ తర్వాత, నైంటీన్ సెవెంటీ నైన్‌లో, ఆమెని బయటికి పంపారు.",
  "Thommidella tharvaatha, nineteen seventy nine lo, aameni bayatiki pampaaru.", 4, [
    S("a muddy road leading out of a mountain valley in early spring, melting snow at the sides", "out after nine years", "a broken fence post, a crow", "wide shot, 24 mm lens",
      **{**CAMP, "weather": "early spring, melting snow"})])
B("noreason", "కానీ ఎందుకు జైలుకి వెళ్ళిందో, అప్పటికీ ఎవరూ చెప్పలేదు.",
  "Kaani enduku jailu ki vellindo, appatikee evaroo cheppaledu.", 4, [
    S("the shadow of a woman sitting by a window falling on a bare wall of a small room", "still no reason", "a teacup, a thin curtain", "medium shot, 50 mm lens", **HOME70)])
B("y1989", "పదేళ్ళ తర్వాత ఒక సెక్యూరిటీ ఏజెంట్ ఆమెను కలిశాడు. అది నైంటీన్ ఎయిటీ నైన్.",
  "Padella tharvaatha oka security agent aamenu kalishaadu. Adi nineteen eighty nine.", 4, [
    S("a man in a plain dark 1980s overcoat waiting by a lamp post on an empty summer evening street, seen only from behind", "the agent who came back", "long shadows, a closed shop",
      "wide shot from behind, 35 mm lens", setting="an empty city street in 1989", weather="warm summer evening", light="one street lamp", grade="faded 1980s colour film",
      people="one man in a dark overcoat seen only from behind, no face")])
B("rumour", "ఏజెంట్ చెప్పిన మాట వింటే, సీన్ మొత్తం రివర్స్ అయిపోతుంది.",
  "Agent cheppina maata vinte, scene mottham reverse aipothundi.", 4,
  scene=doc("Testimony of Kim Young Soon, US House hearing, 20 September 2011", H11, "WHAT THE AGENT SAID",
            ["Sung Hae Rim was not the wife of Kim Jong Il nor did she bear him a son. These are all groundless rumors. If you mention anything about this again you will not be forgiven."],
            "These are all groundless rumors."), search="File:" + PANEL, reveal=True)
B("forrumour", "ఒక్క మాటలో చెప్పాలంటే, పుకారు కోసం ఏడుగురి కుటుంబం క్యాంప్‌కి. నిజంగా పుకారేనా?",
  "Okka maatalo cheppaalante, pukaaru kosam eduguri kutumbam camp ki. Nijangaa pukaarenaa?", 4, [
    S("seven empty wooden chairs around a family table in a dark abandoned room", "seven people for a rumour", "cobwebs, a cracked bowl", "wide shot, 28 mm lens")])
B("truth", "ఇంకా షాకింగ్ విషయం. ఆ ఫ్రెండ్ కిమ్ జోంగ్ ఇల్ భార్యే అని ఐక్యరాజ్యసమితి రిపోర్ట్ రాసింది.",
  "Inkaa shocking vishayam. Aa friend Kim Jong Il bhaaryae ani Aikyaraajyasamithi report raasindi.", 4, [
    S("a thick bound report with a plain pale-blue cover lying open on a wooden desk, its pages too small to read", "the report that said otherwise", "a pen, reading glasses",
      "top-down close-up, 50 mm lens", **HALL)], reveal=True)
B("escape", "రెండు వేల ఒకటిలో ఆమె పారిపోయింది. ఎనిమిది మంది కుటుంబంలో, బతికి బయటపడింది ఇద్దరే.",
  "Rendu vela okatilo aame paaripoyindi. Enimidi mandi kutumbamlo, bathiki bayatapadindi iddare.", 4,
  scene=check("ఎనిమిది మంది కుటుంబం", ("బతికి బయటపడినవాళ్ళు: ఇద్దరు", True, 0.8), ("మిగతా ఆరుగురు", False, 2.4)), search="File:" + NIGHT)

# ================================================================ 5 the day the world listened
b.look(search="File:" + NIGHT, **HALL)
B("howout", "ఇలాంటి కథలు బయటికి ఎలా వచ్చాయి? ఆ దేశంలోకి ఎవరినీ రానివ్వరు కదా.",
  "Ilaanti kathalu bayatiki elaa vachaayi? Aa deshamloki evarinee raanivvaru kadaa.", 5, [
    S("a sealed brown envelope lying on a wooden table under a desk lamp in a dark room", "how did the stories get out?", "a pen, a cup of tea", "tight close-up, 85 mm lens", **FILES)])
B("space", "రాత్రిపూట స్పేస్ నుంచి ఆ దేశాన్ని చూస్తే, ఒక వింత కనిపిస్తుంది.",
  "Raathripoota space nunchi aa deshaanni choosthe, oka vintha kanipisthundi.", 5, [P(NIGHT)])
B("darkness", "కింద దక్షిణ కొరియా లైట్లతో మెరుస్తుంది. పైన ఉత్తర కొరియా... దాదాపు చీకటి.",
  "Kinda Dakshina Korea lightlatho merusthundi. Paina Uttara Korea... daadaapu cheekati.", 5, [P(NIGHT + "#55"), P(NIGHT + "#12", cue="చీకటి")], reveal=True)
B("tried", "చీకటి లోపల ఏం జరుగుతోందో చూడటానికి, బయటి ప్రపంచం చాలా ఏళ్ళు ప్రయత్నించింది.",
  "Cheekati lopala em jaruguthondo choodataaniki, bayati prapancham chaalaa ellu prayathninchindi.", 5, [
    F("night city lights", "File:" + NIGHT + "#45"), S("a satellite dish on a hill under a night sky full of stars", "the world trying to look in", "dry grass, a small hut", "wide shot, 24 mm lens", cue="ప్రపంచం",
                                    setting="a quiet hill at night", weather="clear cold night", light="starlight", grade="deep blue, natural night photo", people="no people visible")])
B("commission", "చివరికి ఐక్యరాజ్యసమితి ఒక స్పెషల్ కమిషన్ పెట్టింది. దాని పేరు కమిషన్ ఆఫ్ ఇంక్వైరీ.",
  "Chivariki Aikyaraajyasamithi oka special commission pettindi. Daani peru Commission of Inquiry.", 5, [P(PANEL)])
B("kirby", "దానికి హెడ్, ఆస్ట్రేలియాకి చెందిన జడ్జ్ మైకేల్ కర్బీ. ఆయనతో పాటు ఇంకో ఇద్దరు.",
  "Daaniki head, Australia ki chendina judge Michael Kirby. Aayanatho paatu inko iddaru.", 5, [P(KIRBY + "#18"), P(PANEL + "#30", cue="ఇద్దరు")])
B("reject", "ఉత్తర కొరియా ఏమంది? ఈ కమిషన్‌ని మేం పూర్తిగా తిరస్కరిస్తున్నాం.",
  "Uttara Korea emandi? Ee commission ni mem poorthigaa thiraskaristhunnaam.", 5,
  scene=doc("Report of the commission of inquiry on human rights in the DPRK (A/HRC/25/63, 2014)", COI, "REJECTED",
            ["In a letter dated 10 May 2013, it informed the President of the Human Rights Council that it “totally and categorically rejects the commission of inquiry”."],
            "totally and categorically rejects the commission of inquiry"), search="File:" + PANEL)
B("outside", "లోపలికి రానివ్వలేదు. అందుకే బయటికి వచ్చిన వాళ్ళ దగ్గరికే కమిషన్ వెళ్ళింది.",
  "Lopaliki raanivvaledu. Anduke bayatiki vachina vaalla daggarike commission vellindi.", 5, [
    S("rows of empty chairs facing a long table with microphones in a public hearing room", "listening to those who got out", "water glasses, folders, soft light", "wide shot, 24 mm lens")])
B("fear", "చాలామంది నోరు విప్పలేదు. కారణం? లోపల మిగిలిపోయిన కుటుంబానికి ఏమవుతుందో అని.",
  "Chaalaamandi noru vippaledu. Kaaranam? Lopala migilipoyina kutumbaaniki emavuthundo ani.", 5, [
    S("a telephone on a small table in a dark room, the receiver lifted off and lying beside it", "afraid to speak", "a curtain, a cold cup of tea", "tight close-up, 85 mm lens",
      setting="a small apartment at night", weather="rain on the window", light="one dim lamp", grade="dark blue and amber", people="no people visible")])
B("again", "చూశారా, అదే బంధుత్వపు శిక్ష, దేశం బయట కూడా వాళ్ళ నోళ్ళు మూయించింది.",
  "Choosaaraa, ade bandhuthvapu shiksha, desham bayata kooda vaalla nollu mooyinchindi.", 5, [
    S("an empty witness chair in front of a microphone in a dark side room, the microphone light off", "the witness who stayed silent", "a glass of water, a closed door", "medium shot, 50 mm lens")], reveal=True)
B("feb2014", "రెండు వేల పద్నాలుగు, ఫిబ్రవరి. కమిషన్ రిపోర్ట్ బయటికి వచ్చింది.",
  "Rendu vela padnaalugu, February. Commission report bayatiki vachindi.", 5,
  scene=geomap([([125.7526, 39.0197], "PYONGYANG", 0.4), ([126.9783, 37.5667], "SEOUL", 1.4), ([6.1466, 46.2018], "GENEVA", 2.6)],
                [([126.9783, 37.5667], [6.1466, 46.2018], 2.0)]), search="File:" + NIGHT)
B("totalit", "రిపోర్ట్ ఆ దేశాన్ని ఇలా రాసింది. ప్రజల జీవితంలో ప్రతి విషయాన్నీ భయంతో కంట్రోల్ చేసే దేశం.",
  "Report aa deshaanni ilaa raasindi. Prajala jeevithamlo prathi vishayaannee bhayamtho control chese desham.", 5,
  scene=doc("Report of the commission of inquiry on human rights in the DPRK (A/HRC/25/63, 2014)", COI, "A TOTALITARIAN STATE",
            ["a State that does not content itself with ensuring the authoritarian rule of a small group of people, but seeks to dominate every aspect of its citizens’ lives and terrorizes them from within."],
            "terrorizes them from within"), search="File:" + PANEL)
B("crimes", "ఇవి చిన్న తప్పులు కాదు. మానవత్వానికి వ్యతిరేకమైన నేరాలు అని కమిషన్ తేల్చి చెప్పింది.",
  "Ivi chinna thappulu kaadu. Maanavathvaaniki vyathirekamaina neraalu ani commission thelchi cheppindi.", 5, [
    S("a large conference hall full of light wooden desks with many small microphones, every seat empty, one desk lamp on", "the verdict of the report", "headphones, folders, water glasses",
      "very wide shot, 24 mm lens", label="CRIMES AGAINST HUMANITY", te="మానవత్వానికి వ్యతిరేక నేరాలు")], reveal=True)
B("noexcuse", "కర్బీ ఒక మాట అన్నారు. ఇప్పుడు ఎవరికీ సాకు లేదు, ఎందుకంటే మనకు తెలుసు.",
  "Kirby oka maata annaaru. Ippudu evarikee saaku ledu, endukante manaku thelusu.", 5, [
    S("a large empty conference hall after a meeting, papers left on the desks, one microphone light still on", "now we know", "headphones on a desk, a closed folder",
      "wide shot, 24 mm lens", label="NO EXCUSE", te="సాకు లేదు")])

# ================================================================ 6 and now?
b.look(search="File:" + NIGHT, **CAMP)
B("now", "మరి ఇప్పుడు పరిస్థితి ఏంటి? ఆ మూడు తరాల రూల్ మారిందా?",
  "Mari ippudu paristhithi enti? Aa moodu tharaala rule maarindaa?", 6, [
    S("a snowy mountain valley at first light with low grey barracks far below", "what about today?", "thin smoke, a dirt track", "very wide shot, 24 mm lens")])
B("still", "అలాంటి కేసులు ఇంకా జరుగుతున్నాయి, కానీ ముందుకంటే తక్కువ అని కమిషన్ రాసింది.",
  "Alaanti casulu inkaa jaruguthunnaayi, kaani mundukante thakkuva ani commission raasindi.", 6, [
    F("snow valley", "File:" + NIGHT + "#65"), S("a quiet snowy valley with a thin line of smoke from a few low roofs", "fewer, but still", "bare trees, a dirt track", "long lens, 135 mm")])
B("six", "రెండు వేల ఇరవై మూడు అమెరికా రిపోర్ట్ ప్రకారం, ఆరు పెద్ద క్యాంపులు ఇంకా నడుస్తున్నాయి.",
  "Rendu vela iravai moodu America report prakaaram, aaru pedda campulu inkaa naduusthunnaayi.", 6, [
    S("six thin plumes of smoke rising from far-apart valleys in a range of snowy mountains seen from a high ridge", "six camps still running", "low clouds, a cold blue sky", "very wide shot, 24 mm lens",
      label="6 CAMPS (2023)", te="ఆరు క్యాంపులు")])
B("law", "ఉత్తర కొరియాలో రెండు వేల ఇరవైలో, ఇంకో కొత్త చట్టం వచ్చింది.",
  "Uttara Korea lo rendu vela iravailo, inko kotha chattam vachindi.", 6, [
    S("a thick new law book lying closed on a bare desk beside a small radio", "a new law arrives", "a lamp, a fountain pen", "tight close-up, 85 mm lens", **FILES)])
B("death", "విదేశీ సినిమాలు, డ్రామాలు పంచితే, మరణశిక్ష వరకు వేయొచ్చు.",
  "Videshee cinemalu, dramalu panchithe, maranashiksha varaku veyochu.", 6, [
    S("a small pile of plain unmarked USB sticks and old DVD discs in a cloth bag on a table", "foreign films are a crime", "a torch, a cloth bag, a dark room", "top-down close-up, 50 mm lens",
      label="DEATH PENALTY", te="మరణశిక్ష", **FILES)], reveal=True)
B("drama", "మనం రాత్రి ఫోన్‌లో ఒక కొరియన్ డ్రామా చూసి పడుకుంటాం. అక్కడ అది నేరం.",
  "Manam raathri phone lo oka Korean drama choosi padukuntaam. Akkada adi neram.", 6, [
    S("a phone screen glowing in a dark bedroom on a cot, its picture blurred and unreadable", "for us, a night show", "a pillow, a fan, a window", "over the shoulder, 35 mm lens", **TODAY)])
B("children", "తక్కువ ముద్ర ఉన్నవాళ్ళ పిల్లలకి, పై చదువులు కూడా చాలాసార్లు దొరకవు.",
  "Thakkuva mudra unnavaalla pillalaki, pai chaduvulu kooda chaalaasaarlu dorakavu.", 6, [
    S("an empty classroom desk with a child's cloth bag hanging on it in a cold grey classroom", "children punished for family", "a cracked window, a small stove", "eye level, 35 mm lens",
      setting="a plain cold classroom in a small North Korean town", weather="winter day", light="grey window light", grade="muted grey-blue", people="no people visible")])
B("hyesook", "మరి కిమ్ హే సూక్? బయటికి వచ్చాక చైనాకి వెళ్ళింది, మళ్ళీ పట్టుబడింది.",
  "Mari Kim Hye Sook? Bayatiki vachaaka China ki vellindi, malli pattubadindi.", 6, [
    S("a woman seen from far behind walking along a frozen riverbank at dawn", "she ran, and was caught", "reeds in the snow, mist over the ice", "very wide shot, 24 mm lens",
      setting="a frozen river bank between hills", weather="cold dawn, mist", light="pale early light", grade="cold blue and silver", people="one woman in a dark coat seen from far behind, tiny, no face")])
B("y2009", "చివరికి రెండు వేల తొమ్మిదిలో, చైనా, లావోస్, థాయిలాండ్ దాటి దక్షిణ కొరియా చేరింది.",
  "Chivariki rendu vela thommidilo, China, Laos, Thailand daati Dakshina Korea cherindi.", 6,
  scene=geomap([([124.3822, 40.1238], "CHINA", 0.4), ([102.6134, 17.9641], "LAOS", 1.5), ([100.4935, 13.7525], "THAILAND", 2.5), ([126.9783, 37.5667], "SEOUL", 3.6)],
               [([124.3822, 40.1238], [102.6134, 17.9641], 1.0), ([102.6134, 17.9641], [100.4935, 13.7525], 2.0), ([100.4935, 13.7525], [126.9783, 37.5667], 3.0)]), search="File:" + NIGHT)
B("siblings", "రెండు వేల పదకొండులో ఆమె చెప్పింది, తన తమ్ముడు, చెల్లి ఇంకా క్యాంప్ ఎయిటీన్‌లోనే ఉన్నారని.",
  "Rendu vela padakondulo aame cheppindi, thana thammudu, chelli inkaa camp eighteen lone unnaarani.", 6, [
    S("two small lit windows in a dark barrack far away in a snowy valley at night", "two still inside", "falling snow, a dark fence line", "long lens, 135 mm", hero=True,
      **{**CAMP, "light": "two small warm windows in deep blue night, steady to the end"},
      **clip("two small lit windows glow in a dark barrack far away in a snowy valley.", "snow falls slowly across the dark valley.",
             "the snow keeps falling, the windows stay lit, the light stays steady to the end.", "locked camera, very slow push", "only the falling snow moves", "wind, silence"))])
B("unknown", "వాళ్ళకి తర్వాత ఏమైంది? మేము వెతికిన ఏ రిపోర్ట్‌లోనూ, ఆ జవాబు దొరకలేదు.",
  "Vaallaki tharvaatha emaindi? Memu vethikina ye report lonoo, aa javaabu dorakaledu.", 6, [
    S("two lines of small footprints in fresh snow leading up to a closed iron gate and stopping there", "no answer yet", "falling snow, a dark fence", "low angle, 35 mm lens")])
B("comment", "మీ ఉద్దేశంలో, ఒకరి తప్పుకి మొత్తం కుటుంబాన్ని శిక్షించడం ఎప్పుడైనా న్యాయమా? కామెంట్‌లో రాయండి.",
  "Mee uddheshamlo, okari thappuki mottham kutumbaanni shikshinchadam eppudainaa nyaayamaa? Comment lo raayandi.", 6, [
    S("a small clay oil lamp burning on a window sill at night, snow outside the glass", "a light for those inside", "frost on the glass, a cracked sill", "tight close-up, 85 mm lens",
      **{**HOME70, "light": "one small lamp flame, steady"})])
B("moral", "ఒక్క మాట మాత్రం గుర్తుపెట్టుకోండి. ఒకరి తప్పు, వాళ్ళదే. వాళ్ళ మనవళ్ళది కాదు.",
  "Okka maata maathram gurthupettukondi. Okari thappu, vaalladhe. Vaalla manavalladi kaadu.", 6, [
    S("a mountain valley at dawn, mist slowly lifting off a river, warm light on the far hills", "the closing thought", "bare trees, a thin path", "wide shot, 24 mm lens", hero=True,
      setting="a quiet Korean mountain valley at dawn, no buildings", weather="cold still dawn, mist", light="first warm sunlight on the hills, steady to the end",
      grade="soft gold and blue, natural photograph", people="no people visible",
      **clip("a mountain valley at dawn with mist lying on a river.", "the mist lifts slowly off the water.", "the mist keeps thinning, the hills stay still, the light stays steady to the end.",
             "very slow push forward", "only the mist moves", "a far bird, soft wind"))])
B("subscribe", "ప్రపంచం దాచిన ఇలాంటి నిజమైన కథల కోసం, మన ఛానెల్‌ని సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham daachina ilaanti nijamaina kathala kosam, mana channel ni subscribe chesukondi.", 6, [
    S("a small brass oil lamp burning on a wooden desk beside a closed notebook at night", "more true stories", "a window with soft rain, warm light", "tight close-up, 85 mm lens", setting="a quiet study in a Telugu home at night", weather="soft rain outside", light="one warm lamp flame", grade="warm amber, cosy documentary look", people="no people visible")])

# ---- added beats (sources as the claims below)
I = b.insert
I("ration", "birth", "అక్కడ ఈ ముద్రని మీరు మార్చుకోలేరు. మీరు ఎవరి ఇంట్లో పుట్టారో, అదే డిసైడ్ చేస్తుంది.",
  "Akkada ee mudrani meeru maarchukoleru. Meeru evari intlo puttaaro, ade decide chesthundi.", [
    S("a newborn's tiny cloth wristband lying on a folded white hospital sheet beside a brown file", "decided at birth", "a metal tray, soft window light", "tight close-up, 85 mm lens")])
I("hostile", "impure", "వాళ్ళని ఇంప్యూర్ ఎలిమెంట్స్ అంటారు. అంటే, మలినమైన మనుషులు అని అర్థం.",
  "Vaallani impure elements antaaru. Ante, malinamaina manushulu ani artham.", [
    S("a single grey folder dropped on a dusty floor under a desk, apart from the others", "called impure", "a broom in the corner, dust", "low angle, 35 mm lens",
      label="IMPURE ELEMENTS", te="మలినమైన మనుషులు")])
I("impure", "everywhere", "ఉద్యోగం, ఆర్మీ, చదువు, తిండి, ఇల్లు, హాస్పిటల్... ప్రతి చోటా వాళ్ళకే చివరి వరుస.",
  "Udyogam, army, chaduvu, thindi, illu, hospital... prathi chotaa vaallake chivari varusa.", [
    S("a long queue of worn shoes on a dusty road outside a closed wooden ration hut, the last pair far behind", "always last in line", "a closed window, a cold morning", "low wide shot, 28 mm lens", **ROAD)])
I("copies", "police", "అంటే మీ వీధి పోలీసుకి కూడా, మీ తాత కథ మొత్తం తెలుసు.",
  "Ante mee veedhi police ki kooda, mee thaatha katha mottham thelusu.", [
    S("a small local police post at a street corner at night, one lit window, a bicycle leaning on the wall", "the local police know", "a wooden door, a lamp", "wide shot, 35 mm lens",
      setting="a quiet street corner in a North Korean town in the 1960s", weather="cold night", light="one lit window", grade="dark blue and amber, faded film", people="no people visible")])
I("family", "fearplan", "మనుషుల్ని ఇలా మాయం చేయడం కావాలనే చేసే పని, జనంలో భయం పెంచడానికి అని కమిషన్ రాసింది.",
  "Manushulni ilaa maayam cheyyadam kaavaalane chese pani, janamlo bhayam penchadaaniki ani commission raasindi.", [
    S("a row of houses on a village street at dusk with every window shut and dark", "fear is the plan", "closed shutters, an empty bench", "wide shot, 28 mm lens", **ROAD)])
I("fence", "noescape", "కంచె దాటి పారిపోవడమా? అది ఊహించడానికి కూడా వీల్లేని విషయం, అని ఆమె మాట.",
  "Kanche daati paaripovadamaa? Adi oohinchadaanikee veelleni vishayam, ani aame maata.", [
    S("deep untouched snow along the bottom of a tall wire fence, no footprints anywhere", "nobody crosses", "frost on the wires, grey sky", "low angle, 35 mm lens")])
I("rice", "neverfed", "కానీ ఇరవై ఎనిమిదేళ్ళలో, ఆ ఆకలి ఒక్క రోజు కూడా తీరలేదు.",
  "Kaani iravai enimidellalo, aa aakali okka roju kooda theeraledu.", [
    S("an empty tin bowl and a pair of chopsticks on a frosty window sill", "the hunger never ended", "snow outside the glass", "tight close-up, 85 mm lens")])
I("dawn", "group", "పని లెక్క కొంచెం తగ్గితే చాలు, మొత్తం గ్రూప్‌కే శిక్ష పడేది.",
  "Pani lekka konchem thaggithe chaalu, mottham group ke shiksha padedi.", [
    S("a row of empty wooden hand carts left in a muddy field at dusk, one tipped over", "the whole group punished", "broken stalks, frost", "wide shot, 28 mm lens", **CAMP)])
I("honest", "onepage", "ఒక్క పేజీ... ఆమె మొత్తం కుటుంబాన్ని క్యాంప్‌కి లాక్కెళ్ళింది.",
  "Okka pejee... aame mottham kutumbaanni camp ki laakkellindi.", [
    S("one handwritten page lifted out of a stack and laid alone under a lamp", "the one page that mattered", "the rest of the stack in shadow", "top-down, 50 mm lens")], reveal=True)
I("parents", "river", "ఆమె కొడుకుల్లో ఒకడు, క్యాంప్ దగ్గర నదిలో మునిగిపోయాడు. వాడికి తొమ్మిదేళ్ళు.",
  "Aame kodukullo okadu, camp daggara nadilo munigipoyaadu. Vaadiki thommidellu.", [
    S("a cold grey river running fast between snowy banks near a valley, a small cap caught on a reed", "the river near the camp", "ice at the edges, bare willows", "wide shot, 28 mm lens", **CAMP)])
I("y1979", "watched", "బయటికి వచ్చినా నిఘా ఆగలేదు. ప్రభుత్వ వ్యతిరేకి అనే ముద్ర అలాగే ఉంది.",
  "Bayatiki vachinaa nighaa aagaledu. Prabhuthva vyathireki ane mudra alaage undi.", [
    S("a man in a dark coat standing under a street lamp across the road from a small house at night, seen from behind", "still watched", "a lit window, wet road", "long lens, 135 mm",
      setting="a quiet town street in 1980", weather="damp night", light="one street lamp", grade="faded film, dark blue", people="one man in a dark coat seen only from behind, no face")])
I("commission", "job", "కమిషన్ పని ఒక్కటే. అక్కడ జరుగుతున్నవి మానవత్వానికి వ్యతిరేకమైన నేరాలా, కాదా?",
  "Commission pani okkate. Akkada jaruguthunnavi maanavathvaaniki vyathirekamaina neraalaa, kaadaa?", [P(KIRBY)])
I("death", "executed", "రెండు వేల ఇరవై ఐదులో ఐక్యరాజ్యసమితి చెప్పింది, విదేశీ వీడియోలు పంచినవాళ్ళకి మరణశిక్షలు అమలు చేశారని.",
  "Rendu vela iravai aidulo Aikyaraajyasamithi cheppindi, videshee videolu panchinavaallaki maranashikshalu amalu chesaarani.",
  scene=doc("DPR Korea: UN report finds human rights situation still dire, a decade on (UN News, 12 September 2025)", UN25, "EXECUTED FOR SHARING",
            ["We do have credible evidence that individuals have been executed – not just for watching K-dramas. The crime is for distributing at a certain level, foreign information, foreign media,"],
            "individuals have been executed", style="news", outlet="UN News", date="12 Sep 2025"), search="File:" + NIGHT)

K = b.keys
FACT = "fact"
claims = [
    C("Kim Hye Sook was 13 when she was taken to political prison camp No. 18 (Bukchang) in February 1975, with her family.", "girl feb75 dragged name", FACT, [H11, CRP, H11B],
      "In February 1975 for reasons that were unknown to me at that time, I was dragged with my parents to the prison camp. I was 13 years old at the time."),
    C("The UN commission recorded that she was arrested just as she returned from school.", "girl", FACT, [CRP, H11], "Ms Kim Hye-sook was 13 years old, when SSD agents arrested her just as she returned from school."),
    C("She was held in Camp 18 for 28 years.", "years released camp18 proof", FACT, [H11, CRP, H11B], "incarcerated in political prison camp number 18, Bukchang prison camp, in Bukchang-gun South Pyongang Province for 28 years"),
    C("Only after her release did she learn she was sent there because her grandfather defected to South Korea during the Korean War.", "proof nofault south reason relative", FACT, [H11, CRP, H11B],
      "Because my grandfather had defected South Korea during the Korean War."),
    C("One camp rule was that prisoners must not know why they were there; breaking it meant execution.", "why theruledoc tenrules onerule imagine", FACT, [H11, CRP, H11B],
      "One of the rules was that the prisoners were not supposed to know the reason for ending up in the prison camp"),
    C("Families were sent to political prison camps for crimes of relatives up to the third generation (guilt by association).", "rule unreport everyone family", FACT, [COI, SD23, GUL],
      "including forebears, to the third generation"),
    C("Songbun classifies people by state-assigned class and birth and decides where they live, their jobs, schooling, food and even whom they marry.", "songbun decides all ration file birth", FACT, [COI, SD23, SONG],
      "what occupations they were assigned to; whether they were effectively able to attend school, in particular university; how much food they received; and even whom they might marry"),
    C("Songbun groups people into core, wavering and hostile classes, divided into 51 categories.", "three hostile fiftyone report", FACT, [SONG, COI, SD22],
      "These many categories are grouped into three broad castes: the core, wavering, and hostile classes."),
    C("In a 1958 speech Kim Il-sung put the core class at 25%, wavering 55% and hostile 20% of the population.", "speech percent twenty", FACT, [SONG, "https://www.rfa.org/english/news/korea/songbun-06062012190255.html"],
      "Kim Il-sung gave a public speech in 1958 in which he reported that the core class represented 25%, wavering class 55%, and hostile class 20% of the population."),
    C("From 1964 every citizen was investigated back three generations, to second cousins and a spouse's uncles and aunts, including Korean War activity; three copies of each report were made.", "y1964 cousins copies ask police", FACT, [SONG, SD23],
      "reaching out as far as three generations, to second cousins, to a spouse's uncles and aunts"),
    C("Marrying someone of low songbun is described as unthinkable; the system has been compared to South Africa's apartheid.", "marry apart", FACT, [SONG, SD23],
      "The songbun system in some ways resembles the apartheid race-based classification system of South Africa."),
    C("People accused of major political crimes disappear without trial into political prison camps (kwanliso); families are not told.", "vanish notrial kwanliso", FACT, [COI, SD23, GUL],
      "Persons who are found to have engaged in major political crimes are “disappeared”, without trial or judicial order, to political prison camps (kwanliso)."),
    C("The Korean term for guilt by association is yeon-jwa-je.", "yeon", FACT, [H11, GUL], "yeon-jwa-jweh, a Korean word for guilt by association"),
    C("Incarceration in a kwanliso is in most cases for life.", "life", FACT, [CRP, SD23], "the inmates of all other existing prison camps are incarcerated for life without any chance of release"),
    C("No definitive count exists; most estimates put political prisoners at 80,000 to 120,000, about 1 in every 200 citizens.", "howmany estimate one200 satmap", FACT, [COI, SD23, GUL],
      "it is estimated that between 80,000 and 120,000 political prisoners are currently detained in four large political prison camps"),
    C("North Korea denies that the political prison camps exist, but they are visible on satellite imagery.", "deny satmap", FACT, [GUL, COI],
      "North Korea has long, formally and officially, denied that these political prison camps even exist"),
    C("Her father was taken by the State Security Bureau in December 1974 and never heard from again.", "father never", FACT, [H11, H11B],
      "in December 1974, before our family was sent off to prison camp, camp number 18, my father was hauled away by the State Security Bureau, never to be heard from again"),
    C("Camp 18 was surrounded by a high electrified fence of over 3,000 volts (her testimony).", "fence", FACT, [H11, H11B], "the whole prison camp was encircled by high electrified fence"),
    C("Children got rudimentary education; at 16 or 17 all were sent to the coal mines; work was 16 to 18 hours a day without holidays.", "lessons mine hours", FACT, [H11, H11B],
      "when we turned 16 or 17, everyone without exception was sent to the coal mines to dig out coal"),
    C("Her family of seven got about ten pounds (about 4.5 kg) of corn a month, plus gruel of tree bark and grass, one meal a day.", "food corn bark", FACT, [H11, CRP, H11B],
      "our family of seven was provided only around ten pounds of corn per month"),
    C("Her one wish was to eat one bowl of white rice for one meal.", "wish rice", FACT, [H11, H11B], "my one wish was to just eat one bowl of white rice for one meal"),
    C("After more than 12 years in the coal mines she got black lung; her grandmother, mother, brother and husband died in the camp, the deaths recorded as accidents.", "lungs lost accident", FACT, [H11, H11B],
      "During my incarceration at camp number 18 I lost my grandmother, mother, brother and my husband."),
    C("She learned the reason from a relative after her release, when she had nowhere to complain.", "relative nowhere", FACT, [CRP, H11], "From a relative she found out that the family had been punished because her grandfather had fled to the Republic of Korea during the Korean War."),
    C("Kim Young Soon, a former professional dancer from a family honoured for a brother killed in the Korean War, was a school friend of Sung Hae Rim.", "another dancer hero friend", FACT, [H11, CRP],
      "I was close friends with Sung Hae Rim, having gone to the same school with her from girl's high school to college"),
    C("Sung Hae Rim's relationship with Kim Jong Il was a state secret that Kim Young Soon knew.", "secretlove statesecret", FACT, [H11, CRP],
      "Ms Kim Young-soon knew about the relationship in 1969 when it was still a state secret."),
    C("On 1 August 1970 she was forced into a car and interrogated for two months, made to write her whole life story.", "car write honest onepage", FACT, [H11, H11B],
      "On August 1, 1970, I was forced into a car by state security agents and taken to a secret location where I was interrogated for 2 months"),
    C("On 1 October 1970 she and her family, seven people, were sent to Yodok camp; relatives taken along were labelled nonprincipal criminals.", "yodok labels", FACT, [H11, CRP],
      "After the investigations were over on October 1, 1970, my entire family and I, seven people in total, were sent to Yoduk political prison camp."),
    C("Her parents and her four children (aged 3, 5, 7 and 10) went with her; both parents and a son died in the camp.", "kids parents", FACT, [CRP, H11],
      "Ms Kim's parents and her four children (aged 3, 5, 7 and 10 when they disappeared) were sent to Yodok with her. Both her parents and one of her sons died in the camp."),
    C("Prisoners at Yodok woke at 3:30 to start work by 4:30.", "dawn", FACT, [H11, H11B], "We woke up at 3:30 in the morning to go to work by 4:30 a.m."),
    C("She was held until 1979 (nine years) and only in 1989 did an agent tell her the reason, calling it groundless rumours.", "y1979 noreason y1989 rumour forrumour", FACT, [H11, CRP],
      "These are all groundless rumors. If you mention anything about this again you will not be forgiven."),
    C("The UN commission's detailed findings say Song Hae-rim became Kim Jong-il's wife and the mother of his first-born son.", "truth", FACT, [CRP, H11],
      "Song Hae-rim, who later became Kim Jong-il's third wife and the mother to his first-born son Kim Jong-Nam"),
    C("She escaped in February 2001; of her family of eight only two survived and escaped.", "escape", FACT, [H11, H11B],
      "So from my original family of eight people, currently only two have survived and successfully escaped from North Korea--myself and another son."),
    C("From space at night South Korea is bright while North Korea is almost completely dark.", "space darkness", FACT, ["https://earthobservatory.nasa.gov/images/83182/the-koreas-at-night", SMI, NASA2],
      "North Korea is almost completely dark compared to neighboring South Korea and China."),
    C("A UN commission of inquiry, chaired by Michael Kirby with two other members, investigated; North Korea rejected it and refused access, so it heard those who had left.", "commission kirby reject outside", FACT, [COI, H14, GUL],
      "it “totally and categorically rejects the commission of inquiry”"),
    C("Most potential witnesses were afraid to testify because they feared for family members still inside.", "fear again", FACT, [COI, SD23],
      "Most of the potential witnesses residing outside the State were afraid to testify, even on a confidential basis, because they feared for the safety of family members"),
    C("The February 2014 report described a totalitarian state and found crimes against humanity.", "feb2014 totalit crimes", FACT, [COI, H14, GUL],
      "seeks to dominate every aspect of its citizens' lives and terrorizes them from within"),
    C("Kirby said the rest of the world had ignored the evidence for too long and that now there is no excuse because now we know.", "noexcuse", FACT, [H14, COI],
      "The rest of the world has ignored the evidence for too long. Now there is no excuse because now we know."),
    C("In 2014 the commission found such family punishments still occur but less often than in past decades.", "still now", FACT, [COI, SD23],
      "Such cases still occur, but appear to be less frequent now than in past decades."),
    C("The political prison camps still operate (satellite imagery, 2014); the US State Department's 2023 report says six kwanliso were known to operate.", "six", FACT, [COI, SD23, SD22],
      "Satellite imagery proves that the camp system continues to be in operation."),
    C("A 2020 law against reactionary ideology allows punishments up to the death penalty for foreign media; the UN reported executions for distributing it.", "law death drama executed", FACT, [UN25, SD23],
      "escapees said that from 2020, execution has been used for the distribution of unauthorized media"),
    C("The descendants of people with low songbun are often kept out of higher education.", "children", FACT, [CRP, SD23],
      "their descendants often were excluded from higher education"),
    C("After release she fled to China, was forced back and arrested again; in 2009 she reached South Korea via China, Laos and Thailand.", "hyesook y2009", FACT, [H11, H11B, CRP],
      "in 2009 I escaped North Korea and entered South Korea via China, Laos, and Thailand"),
    C("The hostile class is called impure elements and suffers discrimination in employment, military service, education, food, housing and medical care.", "impure everywhere", FACT, [SONG, SD23],
      "They are discriminated against in terms of employment, military service, education, food, housing, medical care, and especially opportunity."),
    C("The UN commission wrote that making suspects disappear is a deliberate feature of the system to instil fear.", "fearplan", FACT, [COI, SD23],
      "Making the suspect disappear is a deliberate feature of the system that serves to instil fear in the population."),
    C("She said escaping through the electrified fence was unimaginable.", "noescape", FACT, [H11, H11B], "trying to escape through this over 3,000 volts of electrified fence was unimaginable"),
    C("She said she was hungry from the day she entered the camp until the day she was released.", "neverfed", FACT, [H11, H11B], "I was plagued with hunger from the day I entered the prison camp until the day I was released."),
    C("At Yodok, if work goals were missed, the whole group was punished.", "group", FACT, [H11, H11B], "in case of falling short of work goals, the whole group was punished"),
    C("Her written confession about her friend's visit led to her family's imprisonment (her testimony).", "onepage", FACT, [H11, CRP],
      "In my writing I confessed and wrote about Sung Hae Rim coming over to my house"),
    C("One of her sons, 9 years old, drowned in the river near the camp.", "river", FACT, [H11, H11B], "One of my sons, who was 9 years old at the time, drowned to death in Ryongyung River which is near the prison camp."),
    C("After release she was classified as an anti-regime reactionary and kept under monitoring.", "watched", FACT, [H11, H11B], "I was classified as an anti-regime reactionary and suffered under the monitoring by the state security apparatus"),
    C("The commission was set up to investigate violations that may amount to crimes against humanity.", "job", FACT, [COI, H14], "in particular, for violations that may amount to crimes against humanity"),
    C("In 2011 she said her brother and sister were still held in Camp 18.", "siblings unknown", FACT, [H11, H11B], "my siblings are still incarcerated at camp number 18, my brother and sister"),
    C("Kim Young Soon and Kim Hye Sook testified at the same US House hearing on 20 September 2011.", "another proof", FACT, [H11, H11B], "Ms. Kim Hye Sook, who is a survivor of nearly three decades in Bukchang political prison camp"),
]

b.write("north-korea-punishments", {
    "topic": "North Korea's guilt by association: Kim Hye-sook, 28 years in Camp 18 for her grandfather (songbun, UN inquiry 2014)",
    "category": "history", "focus": "secret", "pick_of": "2026-12-29:north-korea-punishments",
    "angle": "One schoolgirl punished for 28 years for what her grandfather did, and only told why after she got out; around her the birth file (songbun), "
             "guilt to the third generation, a second witness jailed for a 'rumour', and the UN inquiry; all from named public testimony and the UN report",
    "title": "తాత చేసిన తప్పుకి మనవరాలికి 28 ఏళ్ళ శిక్ష! | North Korea Rules Telugu",
    "title_b": "ఎందుకని అడిగితే చంపేసే జైలు! | North Korea Prison Camp Story in Telugu",
    "search_te": "ఉత్తర కొరియా శిక్షలు, నార్త్ కొరియా రూల్స్",
    "thumbnail_text": "తాత తప్పుకి|28 ఏళ్ళ జైలు?!",
    "thumbnail_visual": "a small worn cloth school bag hanging on a snowy electric wire fence in a grey mountain valley; one clear detail: a child's name tag on the bag, blank",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [{"text": "ఎందుకని అడిగితే|కాల్చేస్తారు?", "visual": "a bare wooden board on a barrack wall with ten blank paper sheets, one lit by a lamp"},
                           {"text": "ఒక్క గిన్నె అన్నం|28 ఏళ్ళ కల!", "visual": "one bowl of steaming white rice on a bare wooden table in a dark room"}],
    "thumbnail_design": {
        "subject": "close-up photograph of a small worn dark-blue cloth school bag hanging on a wire of an electric fence, snow on the bag and the wire, a white ceramic insulator beside it, "
                   "the whole bag inside the frame with space around it, ordinary grey winter daylight, plain dark background",
        "subject_style": "photo",
        "scene": "realistic photograph of a wide grey mountain valley in winter with a long wire fence on concrete posts along a ridge and low grey barracks far below, natural muted colours, "
                 "an empty calm pale sky on the right, deep focus",
        "big": [["NORTH ", "white"], ["KOREA", "yellow"]], "label": "తాత తప్పుకి 28 ఏళ్ళ శిక్షా?", "tag": "CAMP 18  |  1975-2003",
        "chips": [["28", "YEARS INSIDE"], ["3", "GENERATIONS"]],
        "photos": [{"search": "File:" + KIRBY, "title_has": "Michael Kirby, Chairman of the UN Commission", "caption": "REAL: UN INQUIRY CHAIR"},
                   {"search": "File:" + PANEL, "title_has": "Commission of Inquiry on the DPRK Presents Report", "caption": "REAL: UN REPORT, GENEVA"}]},
    "description": [
        "పదమూడేళ్ళ కిమ్ హే సూక్‌ని ఉత్తర కొరియా క్యాంప్ నంబర్ ఎయిటీన్‌కి తీసుకెళ్ళారు. ఇరవై ఎనిమిదేళ్ళ తర్వాత బయటికి వచ్చాకే ఆమెకు కారణం తెలిసింది: కొరియా యుద్ధం టైమ్‌లో ఆమె తాత దక్షిణ కొరియాకి వెళ్ళిపోవడం. "
        "సోంగ్‌బున్ అనే పుట్టుక ముద్ర, మూడు తరాల దాకా వేసే బంధుత్వపు శిక్ష, ఒక పుకారు కోసం యోడొక్ క్యాంప్‌కి వెళ్ళిన కిమ్ యంగ్ సూన్ కథ ఈ వీడియోలో.",
        "ఐక్యరాజ్యసమితి కమిషన్ ఆఫ్ ఇంక్వైరీ రిపోర్ట్ (రెండు వేల పద్నాలుగు), అమెరికా కాంగ్రెస్ ముందు ఇచ్చిన సాక్ష్యాలు, అమెరికా స్టేట్ డిపార్ట్‌మెంట్ రిపోర్ట్స్ ఆధారంగా. ఏది రుజువైందో, ఏది అంచనానో స్పష్టంగా చెప్పాం.",
        "North Korea's guilt-by-association punishment explained in Telugu: Kim Hye Sook was taken to political prison camp No. 18 (Bukchang) at 13 in 1975 and learned only after 28 years that it was "
        "because her grandfather had gone south during the Korean War. The songbun class system, families sent to camps to the third generation, Kim Young Soon's nine years in Yodok for a secret, "
        "and the 2014 UN Commission of Inquiry that found crimes against humanity. Main sources: UN Commission of Inquiry report A/HRC/25/63 and detailed findings (2014); US House hearing of 20 September 2011 "
        "(testimony of Kim Hye Sook and Kim Young Soon); US State Department Country Report 2023; HRNK, Marked for Life (2012)."],
    "tags": ["North Korea", "North Korea Telugu", "North Korea rules Telugu", "North Korea facts Telugu", "North Korea prison camp", "guilt by association", "songbun", "Kim Hye Sook",
             "Camp 18", "Yodok camp", "UN Commission of Inquiry", "North Korea human rights", "true story Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["తాత చేసిన తప్పు", "పుట్టుకతోనే ఒక ముద్ర", "మాయమయ్యే కుటుంబాలు", "క్యాంప్ నంబర్ ఎయిటీన్", "ఒక రహస్యం తెలిసినందుకు", "ప్రపంచం విన్న రోజు", "ఇప్పుడు ఏమైంది?"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Report of the UN commission of inquiry on human rights in the DPRK, A/HRC/25/63 (2014)", COI), ("Detailed findings of the commission of inquiry, A/HRC/25/CRP.1 (2014)", CRP),
        ("Human Rights in North Korea: Challenges and Opportunities, US House hearing, 20 Sept 2011", H11), ("Human Rights Abuses and Crimes Against Humanity in North Korea, US House hearing (2014)", H14),
        ("2023 Country Reports on Human Rights Practices: North Korea, US State Department", SD23), ("Marked for Life: Songbun (HRNK, 2012)", SONG), ("The Hidden Gulag IV (HRNK, 2015)", GUL),
        ("Korean Peninsula at night, NASA (2014)", NASA1), ("DPR Korea: UN report a decade on, UN News (2025)", UN25)]],
    "comment": "ఒకరి తప్పుకి మొత్తం కుటుంబాన్ని శిక్షించడం ఎప్పుడైనా న్యాయమా? మీ మాట కామెంట్‌లో రాయండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["girl"], "to": K["name"], "title": "తాత తప్పుకి మనవరాలికి 28 ఏళ్ళ శిక్ష! | North Korea Telugu", "comment": "ఆ తాత చేసింది నిజంగా తప్పేనా?"},
        {"from": K["tenrules"], "to": K["imagine"], "title": "ఎందుకని అడిగితే కాల్చేసే రూల్! | North Korea Camp Telugu", "comment": "ఇలాంటి రూల్ ఎందుకు పెట్టి ఉంటారు?"},
        {"from": K["food"], "to": K["rice"], "title": "28 ఏళ్ళ కల... ఒక్క గిన్నె అన్నం! | North Korea Telugu", "comment": "ఈ రోజు మీ ప్లేట్‌లో అన్నం చూసి ఏమనిపిస్తోంది?"},
        {"from": K["y1989"], "to": K["forrumour"], "title": "ఒక పుకారు కోసం ఏడుగురికి జైలు! | North Korea Secret Telugu", "comment": "ఆ ఏజెంట్ ఎందుకు అలా చెప్పాడు అనుకుంటున్నారు?"}],
    "more_shorts": [
        {"from": K["file"], "to": K["hostile"], "title": "పుట్టగానే శత్రువు అని ముద్ర! | Songbun North Korea Telugu", "comment": "మీ తాత పనికి మిమ్మల్ని లెక్కేస్తే ఎలా ఉంటుంది?"},
        {"from": K["speech"], "to": K["twenty"], "title": "వంద మందిలో ఇరవై మంది శత్రువులు?! | North Korea Telugu", "comment": "పుట్టకముందే ఒకరిని అనుమానించడం న్యాయమా?"},
        {"from": K["howmany"], "to": K["school"], "title": "రెండొందల మందిలో ఒకరు క్యాంప్‌లో! | North Korea Telugu", "comment": "ఈ లెక్క విని మీకు ఏమనిపించింది?"},
        {"from": K["howout"], "to": K["tried"], "title": "స్పేస్ నుంచి చూస్తే చీకటి దేశం! | North Korea at Night Telugu", "comment": "ఆ చీకటి ఫోటో ముందే చూశారా?"},
        {"from": K["law"], "to": K["drama"], "title": "కొరియన్ డ్రామా పంచితే మరణశిక్ష?! | North Korea Law Telugu", "comment": "మీరు ఈ మధ్య చూసిన కొరియన్ డ్రామా ఏది?"}],
})
