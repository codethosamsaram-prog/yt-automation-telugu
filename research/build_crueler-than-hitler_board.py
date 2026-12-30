"""Builds boards/queue/crueler-than-hitler.json (the owner's pick of 29 Dec 2026, key 2026-12-29:crueler-than-hitler).

    python research/build_crueler-than-hitler_board.py [queue_order]

ANGLE: one quest. A shipping clerk in Antwerp sees ships come in full of rubber and ivory and go back with guns: the sum does not add up.
His question leads to King Leopold II's private Congo, the rubber quotas, the hostages, the burned archives, and to the owner's question:
was he crueler than Hitler? The answer stays a question: the death count is disputed (the range is told), the Holocaust is never made
smaller, and the two crimes are not ranked. No gore: the hands are said once in words, never shown. Real people only in real photos.
Sources were opened on 30 Dec 2026: the Casement Report, Morel's Red Rubber, Twain's Soliloquy and Williams' open letter (archive.org),
A. Roes' 2010 paper (White Rose, Sheffield), TIME, National Geographic, the US National Archives, the USHMM, JSTOR Daily, Yale,
Euronews, the Brussels Times (Hochschild himself), the Harvard Crimson and the Africa Museum's own book.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, doc, geomap

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="text, letters, numbers, logos, flags, watermarks, cartoon look, neon glow, light beams, famous faces, blood, wounds, dead bodies, severed limbs, chains, modern objects")
S, C = b.ai, b.claim


def B(*a, search="", **k):
    first = next((s["search"] for s in (a[4] if len(a) > 4 else None) or [] if s.get("search")), "")
    b.beat(*a, search=search or (first if first and len(first) <= 80 else b.cur["search"]), **k)


def P(name, cue=""):
    """One exact Commons file ('#12' = a wide close-up starting 12% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def clip(t0, t1, t2, cam, phys, snd):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm="still")


# ---- photos (exact Commons files)
LEO, LEO2 = "Leopold II, King of the Belgians by Alexander Bassano (1889).jpg", "Koning Leopold II (1835-1909).jpg"
STATUE, STATUE2 = "Belgique - Bruxelles - Statue équestre de Léopold II - 01.jpg", "Statue équestre de Léopold II - 01.JPG"
PUNCH, BERLIN = "Punch congo rubber cartoon.jpg", "Cartoon depicting Leopold 2 and other emperial powers at Berlin conference 1884.jpg"
FUNERAL, CINQ = "Solemn Funeral of the King.jpg", "Brussels Cinquantenaire R02.jpg"
MOREL, MOREL2 = "E.D Morel, ca. 1900-1915 (IMP-CSCNWW33-OS10-23).jpg", "E. D. Morel, c1905 (6950307678).jpg"
CASE = "Casement Roger.jpg"

# ---- sources
CR = "https://archive.org/details/CasementReport"            # Casement's 1904 report, the printed parliamentary paper
CR2 = "https://archive.org/details/casement-report"
RR = "https://archive.org/details/redrubberstoryof00more_0"   # E. D. Morel, Red Rubber (1906)
TW = "https://archive.org/details/kingleopoldssoli00twaiuoft"  # Mark Twain, King Leopold's Soliloquy (1905)
GW = "https://archive.org/details/open-letter-to-leopold-ii"  # G. W. Williams, Open Letter (1890)
DY = "https://archive.org/details/crimeofcongo00doyliala"     # A. Conan Doyle, The Crime of the Congo (1909)
WR = "https://eprints.whiterose.ac.uk/id/eprint/74340/2/roesAW2.pdf"   # A. Roes, South African Historical Journal 62 (2010)
AM = "https://www.africamuseum.be/publication_docs/No%20Documents%20No%20History.pdf"   # Royal Museum for Central Africa
BT = "https://brusselstimes.com/1602653/the-men-who-exposed-the-horrors-of-leopolds-congo"   # Adam Hochschild, 2025
HC = "https://www.thecrimson.com/article/1998/12/4/a-voyage-into-the-heart-of/"
T35 = "https://time.com/archive/6895681/books-congo-king/"
T20 = "https://time.com/5850135/edward-colston-statue-slave-trader-protests/"
T65 = "https://time.com/archive/6633393/ireland-closing-the-account/"
NG = "https://www.nationalgeographic.com/environment/article/congo-basin-carbon-research-climate-change"
JD = "https://daily.jstor.org/george-washington-williams-and-the-origins-of-anti-imperialism"
YA = "https://andovernewton.yale.edu/node/1206"
EU = "https://www.euronews.com/2020/06/30/belgian-king-expresses-deepest-regret-for-colonial-era-cruelty"
EU2 = "https://www.euronews.com/2020/06/08/king-leopold-ii-who-was-belgium-s-colonial-era-monarch-and-why-do-some-want-his-statues-re"
SM = "https://www.smithsonianmag.com/smart-news/dutch-king-apology-netherlands-slave-trade-180982473/"
NA = "https://www.archives.gov/news/topics/holocaust-remembrance-day"
US = "https://encyclopedia.ushmm.org/narrative/72/en"

# ---- looks
RIVER = dict(setting="a wide brown river in the central African rainforest around 1900, dense green forest walls on both banks, no buildings", weather="warm humid morning, low mist on the water",
             light="soft grey-gold early light, steady to the end", grade="muted greens and browns, natural documentary photograph", people="no people visible")
DOCK = dict(setting="the port of Antwerp in Belgium around 1898, a stone quay, a black-hulled steamship, iron cranes, wooden crates, cobblestones", weather="cold grey morning, light fog",
            light="flat grey daylight", grade="faded sepia and grey, old photograph look, soft grain", people="dock workers in 1890s caps and coats seen from behind and far away, faces not visible")
OFFICE = dict(setting="a shipping company office in England around 1900, tall wooden desks, thick leather ledgers, a brass oil lamp, a window with rain", weather="rainy evening",
              light="warm lamp light and grey window light", grade="warm brown and cream, old photograph look", people="no people visible")
FOREST = dict(setting="deep central African rainforest around 1900, huge tree trunks, thick climbing vines, ferns, wet red earth", weather="humid, light rain dripping from leaves",
              light="dim green light under the canopy with one soft patch of daylight", grade="deep natural greens, realistic photograph", people="no people visible")
VILLAGE = dict(setting="a small village of round mud-walled houses with thatched roofs in a rainforest clearing in central Africa around 1900", weather="still humid air, thin smoke from a cooking fire",
               light="soft evening light", grade="muted earth colours, natural documentary photograph", people="no people visible")
PALACE = dict(setting="a grand royal study in Brussels around 1890, dark wood panels, a large desk with maps and papers, a marble fireplace, tall curtained windows", weather="still air indoors",
              light="soft lamp light and grey window light", grade="dark gold and brown, old oil painting mood but realistic photograph", people="no people visible")
DESK = dict(setting="a quiet dark wooden desk with old letters, a fountain pen and an ink pot", weather="still air", light="one warm lamp, deep shadows", grade="warm brown and black, realistic photograph",
            people="no people visible")

# ================================================================ 0 one man's country
b.look(search="File:" + STATUE, **RIVER)
B("hook", "ఒక దేశం మొత్తం... ఒక్క మనిషి సొంత ఆస్తి. ఆ మనిషి అక్కడ ఒక్కసారి కూడా అడుగు పెట్టలేదు.", "Oka desham mottham... okka manishi sontha aasthi. Aa manishi akkada okkasaari kooda adugu pettaledu.", 0, [
    S("a wide brown river winding through endless green rainforest, mist lying on the water", "a whole country that belonged to one man far away", "calm water, floating leaves, mist between tall trees",
      "high wide shot, 24 mm lens", hero=True, label="ONE MAN'S COUNTRY",
      **clip("a wide brown river lies still between walls of green forest under low mist.", "the mist drifts slowly across the water.", "the mist keeps drifting, the river stays calm, the light stays steady to the end.",
             "very slow push forward", "only the mist and the water surface move gently", "soft birds, water, far insects")),
    P(STATUE, cue="మనిషి")])
B("king", "అతను బెల్జియం రాజు, లియోపోల్డ్ ది సెకండ్. ఆ దేశం పేరు కాంగో.", "Athanu Belgium raaju, Leopold the Second. Aa desham peru Congo.", 0, [P(LEO), P(LEO2, cue="కాంగో")])
B("proof", "నైంటీన్ ఓ సిక్స్‌లో, ఒక బ్రిటిష్ రచయిత పుస్తకంలో ఇదే మాట అచ్చయింది.", "Nineteen O six lo, oka British rachayitha pusthakamlo ide maata achchayindi.", 0,
  scene=doc("Red Rubber, by E. D. Morel (1906)", RR, "ONE MAN, ONE COUNTRY", ["This estate is claimed by one man — although he has never set foot in it — living in Europe, as his exclusive property"],
            "although he has never set foot in it"), search="File:" + LEO, reveal=True)
B("toll", "అతని పాలనలో లక్షల మంది చనిపోయారు. కోటి మంది అని కొందరు అంచనా వేస్తారు.", "Athani paalanalo lakshala mandi chanipoyaaru. Koti mandi ani kondaru anchanaa vesthaaru.", 0, [
    S("an empty village of round thatched mud houses in a rainforest clearing, doors open, no one there", "the village is silent", "an overturned clay pot, cold ashes, grass growing on the path",
      "wide shot, 28 mm lens", label="MILLIONS?", te="లక్షల మంది?", **VILLAGE)])
B("school", "మన స్కూల్ బుక్స్‌లో హిట్లర్ పేరు అందరికీ తెలుసు. ఇతని పేరు మాత్రం దాదాపు ఎవరికీ తెలియదు.", "Mana school books lo Hitler peru andariki thelusu. Ithani peru maathram daadaapu evarikee theliyadu.", 0, [
    S("an open history textbook on a worn wooden school desk, a pencil and a steel lunch box beside it", "the page we never read", "chalk dust, ink stains on the desk, a blackboard blurred behind",
      "medium close shot, 50 mm lens", setting="an Indian government school classroom, wooden benches, green blackboard, ceiling fan", weather="warm afternoon", light="soft window light",
      grade="natural warm colours, realistic photograph", people="no people visible")])
B("question", "అందుకే ఒక ప్రశ్న. ఇతను హిట్లర్ కంటే క్రూరుడా?", "Anduke oka prashna. Ithanu Hitler kante kroorudaa?", 0, [P(STATUE2)])
B("humble", "నేను జడ్జిని కాదు. ఆధారాలు మీ ముందు పెడతాను, తీర్పు మీరే చెప్పండి.", "Nenu judge ni kaadu. Aadhaaraalu mee mundu pedathaanu, theerpu meere cheppandi.", 0, [
    S("old yellowed letters, a printed report and a magnifying glass laid out on a dark desk", "the evidence, one paper at a time", "worn paper edges, faded ink, a brass lamp", "high three-quarter angle, 35 mm lens", **DESK)])
B("promise", "ఈ కథలో ఒక మామూలు క్లర్క్, ఒక రాజుని ఎలా పట్టుకున్నాడో... చివర్లో తెలుస్తుంది.", "Ee kathalo oka maamoolu clerk, oka raajuni elaa pattukunnaado... chivarlo thelusthundi.", 0, [
    S("a young man in an 1890s coat and cap standing on a foggy stone quay with a ledger under his arm, watching a steamship", "one ordinary clerk", "wet cobblestones, coiled ropes, crates",
      "wide shot from behind, 35 mm lens", **DOCK), P(MOREL, cue="క్లర్క్")])

# ================================================================ 1 the sum that did not add up
b.look(search="File:" + MOREL, **DOCK)
B("dock", "కథ మొదలయ్యేది ఆఫ్రికాలో కాదు. బెల్జియంలోని ఆంట్వెర్ప్ రేవులో.", "Katha modalayyedi Africa lo kaadu. Belgium loni Antwerp revulo.", 1, [
    S("a black-hulled steamship tied to a stone quay, iron cranes above it, fog over the water", "the Congo ship is in", "wet ropes, crates stacked on the quay, gulls on a post",
      "wide establishing shot, 24 mm lens", label="ANTWERP",
      **clip("a black steamship rests at a stone quay in grey fog.", "thin smoke rises slowly from its funnel, fog drifts.", "the fog keeps drifting past the cranes, the ship stays still to the end.",
             "slow pan right", "only smoke and fog move", "harbour water, a far ship horn, gulls"))])
B("clerk", "ఎయిటీన్ నైంటీ ఎయిట్ ప్రాంతం. ఎడ్మండ్ మోరెల్ అనే యువకుడు, ఒక షిప్పింగ్ కంపెనీలో క్లర్క్.", "Eighteen ninety eight praantham. Edmund Morel ane yuvakudu, oka shipping company lo clerk.", 1, [P(MOREL2), P(MOREL + "#10", cue="క్లర్క్")])
B("french", "అతనికి ఫ్రెంచ్ బాగా వచ్చు. అందుకే కంపెనీ ప్రతి కొన్ని వారాలకి అతన్ని బెల్జియం పంపేది.", "Athaniki French baagaa vachchu. Anduke company prathi konni vaaraalaki athanni Belgium pampedi.", 1, [
    S("a small steamer crossing a grey sea channel, one figure in a long coat standing at the rail", "the crossing every few weeks", "spray, a wooden deck, a leather bag at his feet", "medium wide shot, 35 mm lens",
      setting="the English Channel around 1898, a small passenger steamer", weather="cold wind, grey waves", light="flat grey daylight", grade="faded sepia and grey, old photograph look",
      people="one man in an 1890s long coat seen from behind, face not visible")])
B("monopoly", "కాంగోకి వెళ్ళే సరుకు, అక్కడి నుంచి వచ్చే సరుకు, అంతా ఈ కంపెనీ ఓడల్లోనే.", "Congo ki velle saruku, akkadi nunchi vachche saruku, anthaa ee company odallone.", 1,
  scene=geomap([((-2.98, 53.41), "LIVERPOOL", 0.4), ((4.40, 51.22), "ANTWERP", 1.2), ((13.05, -5.85), "BOMA, CONGO", 2.4)], [((4.40, 51.22), (13.05, -5.85), 2.0)]), search="File:" + MOREL)
B("incoming", "కాంగో నుంచి వచ్చే ఓడలు నిండుగా ఉండేవి. రబ్బర్ ముద్దలు, ఏనుగు దంతాలు.", "Congo nunchi vachche odalu ninduga undevi. Rubber muddalu, enugu danthaalu.", 1, [
    S("a ship's hold piled high with dark round balls of raw rubber and long pale elephant tusks", "the hold is full to the top", "rough dark rubber lumps, curved ivory, wooden beams",
      "medium shot, 35 mm lens", label="RUBBER + IVORY", te="రబ్బర్, దంతాలు", light="lamp light inside a dark ship's hold", people="no people visible")])
B("outgoing", "మరి తిరిగి వెళ్ళే ఓడల్లో ఏముంది? ఆర్మీ ఆఫీసర్లు, తుపాకులు, బుల్లెట్ పెట్టెలు.", "Mari thirigi velle odallo emundi? Army officerlu, thupaakulu, bullet pettelu.", 1, [
    S("long wooden crates stamped with military marks being lowered into a ship by a crane", "what goes back", "rope slings, iron hooks, plain crates with no labels readable", "low angle, 28 mm lens"),
    S("a brass band's instruments and a row of young men in 1890s uniforms at a ship's rail, seen from far behind", "a band plays on the pier", "flags hidden, peaked caps, fog", "wide shot from behind, 35 mm lens", cue="ఆర్మీ")])
B("sum", "అతనికి లెక్క తప్పింది. ఇటు నుంచి, ఆ సరుకుకి బదులుగా ఏమీ వెళ్ళడం లేదు.", "Athaniki lekka thappindi. Itu nunchi, aa sarukuki baduluga emee velladam ledu.", 1,
  scene=check("SHIPS ON THE CONGO RUN", ("RUBBER, IVORY: IN", True, 0.6), ("GUNS, BULLETS: OUT", True, 1.8), ("GOODS TO PAY: NONE", False, 3.0)), search="File:" + MOREL)
B("quote", "తర్వాత మోరెల్ రాసిన మాట ఇది. వచ్చే దానికి డబ్బు కట్టడానికి, ఏదీ వెళ్ళడం లేదు.", "Tharvaatha Morel raasina maata idi. Vachche daaniki dabbu kattadaaniki, edee velladam ledu.", 1,
  scene=doc("The men who exposed the horrors of Leopold's Congo, by Adam Hochschild", BT, "THE CLERK'S DISCOVERY", ["Nothing was going in to pay for what was coming out."], "Nothing was going in"), search="File:" + MOREL, reveal=True)
B("free", "మరి అంత రబ్బర్ ఎవరు ఇస్తున్నారు? ఫ్రీగా ఎవరైనా ఇస్తారా?", "Mari antha rubber evaru isthunnaaru? Free gaa evaraina isthaaraa?", 1, [
    S("one dark lump of raw rubber on a wooden table beside an open ledger with columns of numbers", "the question in his head", "ink figures too small to read, a pen", "tight close-up, 85 mm lens", **OFFICE)])
B("records", "లివర్‌పూల్‌లో కంపెనీ రికార్డులు తిరగేశాడు. లెక్కలన్నీ ఒకే కథ చెప్పాయి.", "Liverpool lo company recordlu thiragesaadu. Lekkalannee oke katha cheppaayi.", 1, [
    S("tall stacks of leather-bound ledgers on a wooden desk under a brass lamp, one ledger open", "the ledgers tell the story", "dust in the lamp light, worn spines, a blotter", "medium shot, 50 mm lens", **OFFICE,
      **clip("an open ledger lies under a brass lamp on a desk.", "the lamp flame flickers softly, dust drifts in its light.", "the dust keeps drifting, the pages stay still, the light stays steady to the end.",
             "slow push in", "only the flame and dust move", "rain on a window, a clock ticking"))])
B("forced", "బలవంతపు చాకిరీ తప్ప, ఇంత లాభానికి వేరే కారణం లేదు అనుకున్నాడు.", "Balavanthapu chaakiree thappa, intha laabhaaniki vere kaaranam ledu anukunnaadu.", 1, [P(MOREL + "#18")])
B("gang", "అతని మాటల్లో... తను ఒక హత్యని కాదు, రాజే నడిపే హంతకుల ముఠానే పట్టుకున్నాడు.", "Athani maatallo... thanu oka hathyani kaadu, raaje nadipe hanthakula mutaane pattukunnaadu.", 1,
  scene=doc("The men who exposed the horrors of Leopold's Congo, by Adam Hochschild", BT, "MOREL'S OWN WORDS", ["I had stumbled upon a secret society of murderers with a King for a croniman."], "a secret society of murderers"), search="File:" + MOREL, reveal=True)
B("quit", "అప్పటి నుంచి మోరెల్ చేతిలో ఆయుధం ఒక్కటే. ఒక పెన్ను, దాంతో రాసిన పుస్తకాలు.", "Appati nunchi Morel chethilo aayudham okkate. Oka pennu, daantho raasina pusthakaalu.", 1, [
    S("a fountain pen lying on a blank sheet of paper beside a closed ledger", "he leaves the ledgers for the pen", "fresh ink drop, a blotter, morning light on the paper", "tight close-up, 85 mm lens", **DESK)])
B("war", "ఒక క్లర్క్, ఒక రాజుతో యుద్ధం. కానీ ముందు ఆ రాజు ఎవరో చూద్దాం.", "Oka clerk, oka raajutho yuddham. Kaani mundu aa raaju evaro choodaam.", 1, [P(LEO + "#8")])

# ================================================================ 2 the king who bought a forest
b.look(search="File:" + LEO, **PALACE)
B("small", "లియోపోల్డ్ రాజు అయ్యింది ఎయిటీన్ సిక్స్టీ ఫైవ్‌లో. దేశం చిన్నది, అతని ఆశ మాత్రం చాలా పెద్దది.", "Leopold raaju ayyindi eighteen sixty five lo. Desham chinnadi, athani aasha maathram chaalaa peddadi.", 2, [P(LEO2 + "#3"), P(CINQ, cue="ఆశ")])
B("cage", "చిన్న రాజ్యం అతనికి పంజరంలా అనిపించింది. అతనికి ఒక కాలనీ కావాలి.", "Chinna raajyam athaniki panjaramlaa anipinchindi. Athaniki oka colony kaavaali.", 2, [
    S("a gold pen and a red wax seal lying on a royal desk beside rolled old papers", "a king looking for a colony", "brass globe stand, rolled maps, a wax seal", "medium shot, 50 mm lens")])
B("people", "కానీ బెల్జియం ప్రజలకి కాలనీ అక్కర్లేదు. అందుకే అతను సొంతంగా పని మొదలుపెట్టాడు.", "Kaani Belgium prajalaki colony akkarledu. Anduke athanu sonthangaa pani modalupettaadu.", 2, [P(CINQ + "#20")])
B("stanley", "హెన్రీ స్టాన్లీ అనే ఎక్స్‌ప్లోరర్‌ని పనిలో పెట్టుకున్నాడు. కాంగో నది దాకా వెళ్ళగలిగిన మనిషి.", "Henry Stanley ane explorer ni panilo pettukunnaadu. Congo nadi daakaa vellagaligina manishi.", 2, [
    S("a small expedition camp of canvas tents on a high riverbank above a wide brown river", "the explorer's camp", "wooden boxes, a flagpole with no flag, cooking smoke", "wide shot, 28 mm lens", **RIVER)])
B("mask", "పైకి చెప్పింది వేరు. బానిస వ్యాపారం ఆపుతాను, అక్కడి ప్రజలకి మంచి చేస్తాను, అని.", "Paiki cheppindi veru. Baanisa vyaapaaram aaputhaanu, akkadi prajalaki manchi chesthaanu, ani.", 2,
  scene=check("WHAT HE PROMISED EUROPE", ("STOP THE SLAVE TRADE", True, 0.8), ("BRING THE BIBLE", True, 2.0), ("HELP THE PEOPLE", True, 3.2)), search="File:" + LEO)
B("treaty", "కాంగో నాయకులతో, రాజు మనుషులు ఒప్పందాల మీద సంతకాలు చేయించారు. ఎలా? ఒక ట్రిక్‌తో.", "Congo naayakulatho, raaju manushulu oppandaala meeda santhakaalu cheyinchaaru. Elaa? Oka trick tho.", 2, [
    S("an old treaty paper with a row of cross marks instead of names, a quill beside it", "marks on a paper they could not read", "faded ink crosses, a torn edge, a wax seal", "high angle, 35 mm lens", **DESK)])
B("lens", "ఒక తెల్లవాడు భూతద్దంతో, ఎండలో సిగార్ వెలిగించాడు. సూర్యుడితో తనకి దోస్తీ అన్నాడు.", "Oka thellavaadu bhoothaddamtho, endalo cigar veliginchaadu. Sooryuditho thanaki dosthee annaadu.", 2, [
    S("a brass magnifying glass held up in bright sunlight, its bright spot on the tip of a cigar, a thin curl of smoke", "the sun trick", "a hand in a white cuff, dry grass below, harsh sunlight",
      "tight close-up, 85 mm lens", setting="a sunny riverbank clearing in central Africa around 1880", weather="hot dry midday", light="hard bright sunlight", grade="warm natural colours, realistic photograph",
      people="only one adult hand in a white shirt cuff, no face",
      **clip("a hand holds a magnifying glass over a cigar tip in bright sun.", "a thin curl of white smoke rises from the cigar tip.", "the smoke keeps curling upward, the hand stays still, the light stays steady to the end.",
             "locked close-up", "only the smoke moves", "insects, dry wind"))])
B("gin", "ఇలాంటి ట్రిక్కులతో, కొన్ని జిన్ పెట్టెలతో, ఊళ్ళకి ఊళ్ళు రాజు పేరు మీద రాసేశారు.", "Ilaanti trickkulatho, konni gin pettelatho, oollaki oollu raaju peru meeda raasesaaru.", 2, [
    S("a few wooden boxes of gin bottles stacked on a riverbank beside a paper weighed down by a stone", "whole villages for a few boxes", "green glass bottles, straw packing, a river behind", "medium shot, 35 mm lens", **RIVER)])
B("who", "ఈ మాట రాసింది ఒక అమెరికన్, జార్జ్ వాషింగ్టన్ విలియమ్స్. అతను అక్కడ ఇంకా ఏం చూశాడు?", "Ee maata raasindi oka American, George Washington Williams. Athanu akkada inkaa em choosaadu?", 2,
  scene=doc("An Open Letter to His Serene Majesty Leopold II, by George W. Williams (1890)", GW, "WHOLE VILLAGES, FOR GIN", ["and a few boxes of gin, whole villages have been signed away to your Majesty."],
            "whole villages have been signed away"), search="File:" + LEO)
B("usa", "ఎయిటీన్ ఎయిటీ ఫోర్‌లో, రాజు సంస్థని అందరికంటే ముందు అమెరికా గుర్తించింది. వెంటనే ప్రపంచం కూడా ఒప్పుకుంది.", "Eighteen eighty four lo, raaju samsthani andarikante mundu America gurthinchindi. Ventane prapancham kooda oppukundi.", 2, [P(BERLIN)])
B("praise", "యూరప్ నాయకులు అతని ప్లాన్‌ని పొగిడారు. అతను మంచి మనిషి అనుకున్నారు.", "Europe naayakulu athani plan ni pogidaaru. Athanu manchi manishi anukunnaaru.", 2, [P(BERLIN + "#15")])
B("born", "ఎయిటీన్ ఎయిటీ ఫైవ్‌లో కాంగో ఫ్రీ స్టేట్ పుట్టింది. పేరులో ఫ్రీ ఉంది, నిజంలో లేదు.", "Eighteen eighty five lo Congo Free State puttindi. Perulo free undi, nijamlo ledu.", 2, [
    S("a freshly printed official decree with a large red wax seal lying on a dark desk", "a new state on paper", "no readable words, a quill, a ribbon", "high angle, 35 mm lens", label="CONGO FREE STATE", te="కాంగో ఫ్రీ స్టేట్")], reveal=True)
B("size", "దాని సైజ్ ఊహించండి. బెల్జియం కంటే డెబ్భై ఆరు రెట్లు. అంటే ఒక గది ఉన్నవాడు, డెబ్భై ఆరు గదుల బంగ్లా సొంతం చేసుకున్నట్టు.", "Daani size oohinchandi. Belgium kante debbhai aaru retlu. Ante oka gadi unnavaadu, debbhai aaru gadula banglaa sontham chesukunnattu.", 2,
  scene=geomap([((4.35, 50.85), "BRUSSELS", 0.4), ((13.05, -5.85), "BOMA", 1.6), ((15.31, -4.32), "LEOPOLDVILLE", 2.4), ((25.19, 0.52), "STANLEY FALLS", 3.2)], [((4.40, 51.22), (13.05, -5.85), 1.2)]),
  search="File:" + LEO, callout="76x", callout_sub="BELGIUM")
B("own", "అది బెల్జియం దేశానిది కాదు. రాజు ఒక్కడిదే, అతని పర్సనల్ ప్రాపర్టీ.", "Adi Belgium deshaanidi kaadu. Raaju okkadide, athani personal property.", 2, [P(LEO + "#14")])
B("never", "అయినా అతను ఒక్కసారి కూడా అక్కడికి వెళ్ళలేదు. బ్రసెల్స్ నుంచే అంతా నడిపాడు.", "Ainaa athanu okkasaari kooda akkadiki vellaledu. Brussels nunche anthaa nadipaadu.", 2, [
    S("an empty royal desk with a large map of Africa pinned above it and a telegraph key on the desk", "ruled from a desk in Europe", "ink pot, sealed letters, heavy curtains", "medium wide shot, 35 mm lens")])
B("turn", "ఒక సైకిల్ టైర్ వల్ల, కాంగో కథ అడ్డం తిరిగింది.", "Oka cycle tyre valla, Congo katha addam thirigindi.", 2, [
    S("an old black bicycle leaning on a brick wall, its inflated rubber tyre in sharp focus", "a tyre changed everything", "a worn leather saddle, a cobbled street", "low close shot, 50 mm lens",
      setting="a quiet European street around 1895, brick wall, cobblestones", weather="dry morning", light="soft morning sun", grade="faded colour photograph look", people="no people visible")], reveal=True)

# ================================================================ 3 red rubber
b.look(search="File:" + PUNCH, **FOREST)
B("tyre", "గాలి నింపే సైకిల్ టైర్ వచ్చింది. తర్వాత కార్లు వచ్చాయి. ప్రపంచానికి రబ్బర్ పిచ్చి పట్టింది.", "Gaali nimpe cycle tyre vachchindi. Tharvaatha kaarlu vachchaayi. Prapanchaaniki rubber pichchi pattindi.", 3, [
    S("an early 1900s motor car with thin rubber tyres parked on a cobbled street", "the world wants rubber", "brass lamps, spoked wheels, dust", "medium shot, 35 mm lens",
      setting="a European city street around 1905", weather="dry day", light="soft daylight", grade="faded colour photograph look", people="no people visible")])
B("ours", "మనం చిన్నప్పుడు తొక్కిన సైకిల్ గుర్తుందా? దాని టైర్ కోసమే అప్పుడు ప్రపంచం ఎగబడింది.", "Manam chinnappudu thokkina cycle gurthundaa? Daani tyre kosame appudu prapancham egabadindi.", 3, [
    S("a black Indian bicycle parked against a whitewashed village wall, a cloth bag hanging on the handle", "our own cycle", "worn rubber grips, a bell, a dusty lane", "medium shot, 50 mm lens",
      setting="a small village lane in Andhra Pradesh, whitewashed walls, a neem tree", weather="warm afternoon", light="soft golden light", grade="warm natural colours, realistic photograph", people="no people visible")])
B("vines", "కాంగో అడవుల్లో అడవి రబ్బర్ తీగలు ఉండేవి. పెద్ద చెట్ల మీద పాకే లావైన తీగలు.", "Congo adavullo adavi rubber theegalu undevi. Pedda chetla meeda paake laavaina theegalu.", 3, [
    S("a thick twisted climbing vine wrapped around a huge rainforest tree trunk, one small cut in its bark with a white drop of sap", "the wild rubber vine", "moss, wet bark, ferns, white milky sap",
      "tight close-up, 85 mm lens", label="WILD RUBBER", te="అడవి రబ్బర్",
      **clip("a thick vine on a huge tree trunk, one white drop of sap on its bark.", "the white drop slowly grows and slides down the bark.", "the drop keeps sliding slowly, leaves stay still, the light stays steady to the end.",
             "locked close-up, very slow push in", "only the sap drop moves, slow and heavy", "rain drops on leaves, insects"))])
B("quota", "ప్రతి ఊరికి ఒక టార్గెట్. ఇంత రబ్బర్ తేవాలి, లేకపోతే శిక్ష.", "Prathi ooriki oka target. Intha rubber thevaali, lekapothe shiksha.", 3,
  scene=check("EVERY VILLAGE", ("A RUBBER TARGET", True, 0.6), ("TARGET MET: SAFE", True, 1.8), ("SHORT: PUNISHMENT", False, 3.0)), search="File:" + PUNCH)
B("men", "మగవాళ్ళని బలవంతంగా అడవిలోకి పంపారు. రోజులు, వారాలు.", "Magavaallani balavanthangaa adaviloki pampaaru. Rojulu, vaaraalu.", 3, [
    S("a narrow muddy path disappearing into dark rainforest, a woven basket left at its edge", "the road into the forest", "deep footprints in mud, hanging vines", "low wide shot, 24 mm lens")])
B("hostage", "మగవాళ్ళు తప్పకుండా అడవికి వెళ్ళాలని, ఒక దారుణమైన దారి. వాళ్ళ భార్యల్ని బందీలుగా పట్టుకున్నారు.", "Magavaallu thappakundaa adaviki vellaalani, oka daarunamaina daari. Vaalla bhaaryalni bandeeluga pattukunnaaru.", 3, [
    S("a closed wooden gate of a fenced compound at dusk, an empty stool beside it", "where the wives were kept", "rough poles, a dim lamp, long shadows", "wide shot, 28 mm lens", label="HOSTAGES", te="బందీలు", **VILLAGE)], reveal=True)
B("casementsaw", "రోజర్ కేస్‌మెంట్ అనే బ్రిటిష్ కాన్సుల్, అలాంటి బందీల్ని తన కళ్ళతో చూసి రాశాడు.", "Roger Casement ane British consul, alaanti bandeelni thana kallatho choosi raasaadu.", 3, [P(CASE)])
B("form", "దీనికి ప్రింటెడ్ ఫారాలు కూడా ఉండేవి. ఈ నెలలో బందీలు ఎంతమంది, అని.", "Deeniki printed faaraalu kooda undevi. Ee nelalo bandeelu enthamandi, ani.", 3,
  scene=doc("The men who exposed the horrors of Leopold's Congo, by Adam Hochschild", BT, "A PRINTED FORM FOR HOSTAGES", ["natives under bodily detention during the month of __________, 1903."],
            "natives under bodily detention"), search="File:" + CASE)
B("whip", "రబ్బర్ తక్కువైతే చికోట్. నీటి గుర్రం చర్మంతో చేసిన కొరడా.", "Rubber thakkuvaithe chicotte. Neeti gurram charmamtho chesina koradaa.", 3, [
    S("a coiled dark leather whip lying on a rough wooden table, nothing else", "the chicotte", "twisted dried hide, a worn handle", "tight close-up, 85 mm lens", label="CHICOTTE", te="కొరడా", **DESK)])
B("complain", "ఒక మనిషి తన దెబ్బలు చూపించి కేస్‌మెంట్‌తో అన్నాడు. కంప్లైంట్ ఇస్తే, ఇంకా ఎక్కువే తగుల్తాయి.", "Oka manishi thana debbalu choopinchi Casement tho annaadu. Complaint isthe, inkaa ekkuve thagulthaayi.", 3,
  scene=doc("The Casement Report (1904)", CR2, "A MAN TO CASEMENT", ["If I complained I should only get more of these."], "only get more of these"), search="File:" + CASE)
B("bullets", "ఇది ఇక్కడితో ఆగలేదు. సైనికులకి ఇచ్చిన ప్రతి బుల్లెట్‌కి లెక్క చెప్పాలి.", "Idi ikkaditho aagaledu. Sainikulaki ichchina prathi bullet ki lekka cheppaali.", 3, [
    S("a small open wooden box of old brass cartridges on a table beside a ledger", "every bullet counted", "dull brass, a pencil, tally marks too small to read", "tight close-up, 85 mm lens", **DESK)])
B("hand", "వాడిన ప్రతి బుల్లెట్‌కి ప్రూఫ్‌గా... ఒక కుడి చెయ్యి తేవాలి.", "Vaadina prathi bullet ki proof gaa... oka kudi cheyyi thevaali.", 3,
  scene=doc("The Casement Report (1904)", CR, "WHAT AN OFFICER TOLD CASEMENT", ["for every one used, he must bring back a right hand."], "bring back a right hand"), search="File:" + CASE, reveal=True)
B("told", "ఈ మాట ఒక ఆఫీసరే స్వయంగా కేస్‌మెంట్‌కి చెప్పాడు. దాన్ని దాచాలని కూడా అనుకోలేదు.", "Ee maata oka officere swayamgaa Casement ki cheppaadu. Daanni daachaalani kooda anukoledu.", 3, [P(CASE + "#12")])
B("sixk", "అతని కథనం ప్రకారం, ఒకే నది దగ్గర ఆరు నెలల్లో ఆరు వేల బుల్లెట్లు వాడారు. అంటే రోజుకి దాదాపు ముప్పై మూడు.", "Athani kathanam prakaaram, oke nadi daggara aaru nelallo aaru vela bulletlu vaadaaru. Ante rojuki daadaapu muppai moodu.", 3, [
    S("a calm narrow river in the rainforest at dusk, one empty dugout canoe pulled up on the mud bank", "one river, six months", "still water, roots, an abandoned paddle", "wide shot, 28 mm lens", label="6,000 BULLETS", te="ఆరు వేల బుల్లెట్లు", **RIVER)])
B("profit", "ఈ రబ్బర్‌తో రాజు కోట్లు సంపాదించాడు. ఈ రోజు లెక్కలో వంద కోట్ల డాలర్లకి పైనే, అని ఒక చరిత్రకారుడి అంచనా.", "Ee rubber tho raaju kotlu sampaadinchaadu. Ee roju lekkalo vanda kotla daalarlaki paine, ani oka charithrakaarudi anchanaa.", 3, [
    S("tall stacks of old gold coins and banknotes on a polished palace table under a chandelier", "the king's profits", "gold coins, ribbon-tied papers, a crown seal", "medium shot, 50 mm lens", label="$1.1 BILLION?", **PALACE)])
B("howknown", "కానీ ఇంత దారుణం యూరప్‌కి ఎలా తెలిసింది? ఎవరు బయటపెట్టారు?", "Kaani intha daarunam Europe ki elaa thelisindi? Evaru bayatapettaaru?", 3, [P(PUNCH)])

# ================================================================ 4 the witness nobody could bribe
b.look(search="File:" + CASE, **RIVER)
B("williams", "మొదట గొంతు విప్పింది విలియమ్స్. పద్నాలుగేళ్ళకే అమెరికా సివిల్ వార్‌లో పోరాడిన మనిషి.", "Modata gonthu vippindi Williams. Padnaalugellake America civil war lo poraadina manishi.", 4, [
    S("an old black-and-white style study table with a soldier's cap from the 1860s, a Bible and a stack of history books", "a soldier who became a writer", "brass buttons, worn cloth, a candle", "medium close shot, 50 mm lens", **DESK)])
B("went", "అతను కాంగోకి వెళ్ళి స్వయంగా చూశాడు. ఎయిటీన్ నైంటీలో, రాజుకే ఓపెన్ లెటర్ రాశాడు.", "Athanu Congo ki velli swayamgaa choosaadu. Eighteen ninety lo, raajuke open letter raasaadu.", 4, [
    S("a small river steamboat with a tall thin funnel moving up a wide brown river between forest walls", "going to see for himself", "smoke from the funnel, a paddle wheel, mist", "wide shot, 24 mm lens", **RIVER,
      **clip("a small steamboat moves slowly on a wide brown river between forests.", "smoke drifts from its thin funnel, the water ripples behind it.", "the boat keeps moving slowly forward, the forest stays still, the light stays steady to the end.",
             "slow pan left", "slow steady boat, gentle ripples", "engine chugging, birds"))])
B("letter", "ఆ లెటర్‌లో అతను రాశాడు. నేను పూర్తిగా నిరాశపడ్డాను, గుండె విరిగింది.", "Aa letter lo athanu raasaadu. Nenu poorthigaa niraashapaddaanu, gunde virigindi.", 4,
  scene=doc("An Open Letter to His Serene Majesty Leopold II, by George W. Williams (1890)", GW, "AN OPEN LETTER TO THE KING", ["how thoroughly I have been disenchanted, disappointed and disheartened"],
            "disenchanted, disappointed and disheartened"), search="File:" + LEO)
B("crimes", "ఇంకో సీక్రెట్ లెటర్‌లో అతను ఒక కొత్త మాట వాడాడు. మానవత్వం మీద నేరాలు.", "Inko secret letter lo athanu oka kotha maata vaadaadu. Maanavathvam meeda neraalu.", 4, [
    S("a handwritten letter in old ink on a desk, an envelope with a red wax seal beside it", "three words for the first time", "a steel nib pen, blotting paper, candle light", "tight close-up, 85 mm lens",
      label="CRIMES AGAINST HUMANITY", te="మానవత్వం మీద నేరాలు", **DESK)], reveal=True)
B("nuremberg", "అదే మాట, యాభై ఏళ్ళ తర్వాత నాజీ నాయకుల విచారణలో మళ్ళీ వినిపించింది.", "Ade maata, yaabhai ella tharvaatha Nazi naayakula vichaaranalo mallee vinipinchindi.", 4, [
    S("an empty wood-panelled courtroom with rows of benches and a judges' bench under tall windows", "the words return", "dust in the light, headphones on the benches, microphones", "wide shot, 24 mm lens",
      setting="a large wood-panelled courtroom in Germany in 1945", weather="still air indoors", light="pale daylight through tall windows", grade="faded black and white photograph look", people="no people visible")])
B("conrad", "ఒక నెల తర్వాత అదే దారిలో జోసెఫ్ కాన్రాడ్ అనే రచయిత వెళ్ళాడు. అక్కడ చూసినదే ఒక నవల అయ్యింది.", "Oka nela tharvaatha ade daarilo Joseph Conrad ane rachayitha vellaadu. Akkada choosinade oka navala ayyindi.", 4, [
    S("a sailor's small notebook open on a steamboat's wooden rail, a wide river and forest behind", "a notebook on the river", "pencil notes too small to read, a brass compass", "close shot, 50 mm lens", **RIVER)])
B("consul", "తర్వాత బ్రిటన్ తన కాన్సుల్‌ని లోపలికి పంపింది. ఐర్లాండ్‌కి చెందిన ఆ రోజర్ కేస్‌మెంటే.", "Tharvaatha Britain thana consul ni lopaliki pampindi. Ireland ki chendina aa Roger Casemente.", 4, [P(CASE + "#5")])
B("steamer", "అతను ఒక స్టీమర్ అద్దెకి తీసుకుని, మూడు నెలలకి పైగా తిరిగాడు. బతికినవాళ్ళతో మాట్లాడాడు.", "Athanu oka steamer addeki theesukuni, moodu nelalaki paigaa thirigaadu. Bathikinavaallatho maatlaadaadu.", 4, [
    S("a small steamboat moored at a muddy riverbank at dusk, a lamp lit on its deck", "months on the river", "a gangplank, a folding chair, a notebook on the chair", "medium wide shot, 35 mm lens", **RIVER)])
B("report", "నైంటీన్ ఓ ఫోర్‌లో అతని రిపోర్ట్ బయటికి వచ్చింది. బ్రిటిష్ ప్రభుత్వం దాన్ని ప్రింట్ చేసింది.", "Nineteen O four lo athani report bayatiki vachchindi. British prabhuthvam daanni print chesindi.", 4, [
    S("a thin printed government report with a plain grey cover lying on a desk", "the report is out", "printed lines too small to read, a paper knife", "high angle, 35 mm lens", label="CASEMENT REPORT", te="కేస్‌మెంట్ రిపోర్ట్", **DESK)])
B("camera", "కాంగోలో మిషనరీల చేతికి కెమెరాలు వచ్చాయి. అవే కొత్త సాక్షులు.", "Congo lo missionaryla chethiki cameralu vachchaayi. Ave kotha saakshulu.", 4, [
    S("an old wooden box camera on a tripod standing in a quiet mission yard near a river", "a witness made of wood and glass", "brass lens, black cloth hood, a whitewashed wall", "medium shot, 50 mm lens",
      setting="a small mission station near a central African river around 1904, whitewashed walls, palm trees", weather="hot still afternoon", light="soft afternoon light", grade="faded sepia photograph look", people="no people visible",
      **clip("an old wooden box camera stands on a tripod in a quiet yard.", "the black cloth hood over the camera moves slightly in a breeze.", "the cloth keeps moving gently, palm leaves sway a little, the light stays steady to the end.",
             "slow push in", "only the cloth and leaves move", "soft wind, distant birds"))])
B("slides", "ఆ ఫోటోలు యూరప్ అంతా తిరిగాయి. మోరెల్ మీటింగుల్లో అరవై ఫోటోల స్లైడ్ షో. రాజు అడ్డంగా దొరికిపోయాడు.", "Aa photolu Europe anthaa thirigaayi. Morel meetingullo aravai photola slide show. Raaju addangaa dorikipoyaadu.", 4, [
    S("a dark meeting hall where an old magic lantern projector throws a pale square of light on a white sheet", "the slide show", "a brass projector, rows of empty wooden chairs, smoke in the beam", "wide shot from the back, 28 mm lens",
      setting="a large Victorian meeting hall in England around 1906", weather="still air indoors", light="one pale projector beam in the dark", grade="faded sepia photograph look", people="no people visible")])
B("halls", "హాళ్ళకి హాళ్ళు నిండిపోయాయి. నైంటీన్ ఓ సెవెన్ నాటికి, ఏడాదికి దాదాపు మూడు వందల మీటింగులు.", "Haallaki haallu nindipoyaayi. Nineteen O seven naatiki, edaadiki daadaapu moodu vandala meetingulu.", 4,
  scene=check("THE CAMPAIGN GROWS", ("CASEMENT REPORT, 1904", True, 0.6), ("REFORM ASSOCIATION, 1904", True, 1.8), ("300 MEETINGS A YEAR, 1907", True, 3.0)), search="File:" + MOREL2)
B("twain", "మార్క్ ట్వైన్ కూడా కలం పట్టాడు. నైంటీన్ ఓ ఫైవ్‌లో, ఈ రాజు గొంతుతోనే ఒక వ్యంగ్య రచన.", "Mark Twain kooda kalam pattaadu. Nineteen O five lo, ee raaju gonthuthone oka vyangya rachana.", 4, [P(PUNCH + "#10")])
B("kodak", "అందులో రాజు ఏడుస్తాడు. ఈ కెమెరా ఒక్కటే, నేను లంచం ఇవ్వలేకపోయిన సాక్షి. మరి నిజం రాజు ఏం చేశాడు?", "Andulo raaju edusthaadu. Ee camera okkate, nenu lancham ivvalekapoyina saakshi. Mari nijam raaju em chesaadu?", 4,
  scene=doc("King Leopold's Soliloquy, by Mark Twain (1905)", TW, "THE KING COMPLAINS", ["The only witness I have encountered in my long experience that I couldn't bribe."],
            "that I couldn't bribe"), search="File:" + PUNCH, reveal=True)
B("press", "ఒత్తిడి పెరిగింది, రాజుకి ముచ్చెమటలు పట్టాయి. ఫైళ్ళ దగ్గరే మంటలు మొదలయ్యాయి.", "Ottidi perigindi, raajuki muchchematalu pattaayi. Faillaa daggare mantalu modalayyaayi.", 4, [
    S("a single sheet of old paper curling at one edge as a small orange glow spreads along it on a dark iron grate", "the papers begin to burn", "grey ash, a curl of smoke", "tight close-up, 85 mm lens", **PALACE)])

# ================================================================ 5 the burned papers
b.look(search="File:" + FUNERAL, **PALACE)
B("handover", "నైంటీన్ ఓ ఎయిట్‌లో రాజు కాంగోని బెల్జియం ప్రభుత్వానికి అప్పగించాడు.", "Nineteen O eight lo raaju Congo ni Belgium prabhuthvaaniki appaginchaadu.", 5, [P(LEO + "#20")])
B("colony", "అప్పటి నుంచి అది బెల్జియం కాలనీ. కానీ బలవంతపు పని, ఇంకా చాలా ఏళ్ళు నడిచింది.", "Appati nunchi adi Belgium colony. Kaani balavanthapu pani, inkaa chaalaa ellu nadichindi.", 5, [
    S("a colonial river station of brick buildings with tin roofs beside a wide river around 1910", "a new flag, the same work", "a wooden jetty, stacked baskets, a steam launch", "wide shot, 28 mm lens", **RIVER)])
B("fire", "ఒక రాజు ఫైళ్ళు మంటల్లో కాలిపోయాయి. నైంటీన్ ఓ ఎయిట్ ప్రాంతం, లియోపోల్డ్ కాంగో రికార్డుల్లో పెద్ద భాగం.", "Oka raaju faillu mantallo kaalipoyaayi. Nineteen O eight praantham, Leopold Congo recordullo pedda bhaagam.", 5, [
    S("an old iron stove door half open in a dark stone room, bundles of tied papers waiting on the floor beside it", "the archive goes into the fire", "string-tied files, a soft orange glow in the stove, ash on the floor",
      "low wide shot, 28 mm lens", hero=True, label="ARCHIVES BURNED", te="ఫైళ్ళు కాలిపోయాయి",
      **clip("an iron stove door stands half open in a dark room, paper bundles beside it.", "a soft orange glow flickers inside the stove, thin smoke rises.", "the glow keeps flickering gently, the bundles stay still, the light stays steady to the end.",
             "locked wide camera, very slow push in", "only the glow and smoke move", "soft crackle, a clock ticking"))])
B("museumsays", "ఈ మాట చెప్పింది ఎవరో కాదు. బెల్జియం సొంత ఆఫ్రికా మ్యూజియం పుస్తకం.", "Ee maata cheppindi evaro kaadu. Belgium sontha Africa museum pusthakam.", 5,
  scene=doc("No Documents, No History (Royal Museum for Central Africa)", AM, "BELGIUM'S OWN MUSEUM", ["Leopold II himself had burned part of the archives of the Congo Free State"],
            "Leopold II himself had burned part of the archives"), search="File:" + CINQ, reveal=True)
B("what", "ఏ కాగితాలు బూడిదైపోయాయి? ఎగ్జాక్ట్‌గా ఈ రోజుకీ ఎవరికీ తెలియదు.", "E kaagithaalu boodidaipoyaayi? Exact gaa ee rojukee evarikee theliyadu.", 5, [
    S("a cold empty iron stove full of grey ash with one scorched corner of paper left", "what was lost", "fine ash, a scorched paper edge with no readable words", "tight close-up, 85 mm lens")])
B("money", "ఒక రీసెర్చర్ అంచనా ప్రకారం, దాచాలనుకుంది చావుల లెక్క కాకపోవచ్చు. రాజు డబ్బు లెక్కలు కావచ్చు. మరి నిజం ఏంటి?", "Oka researcher anchanaa prakaaram, daachaalanukundi chaavula lekka kaakapovachchu. Raaju dabbu lekkalu kaavachchu. Mari nijam enti?", 5, [
    S("an old ledger with a heavy brass lock on its cover lying on a palace desk", "the locked accounts", "leather cover, a small key missing, dust", "medium close shot, 50 mm lens")])
B("death", "నైంటీన్ ఓ నైన్‌లో లియోపోల్డ్ చనిపోయాడు.", "Nineteen O nine lo Leopold chanipoyaadu.", 5, [P(FUNERAL)])
B("count", "లియోపోల్డ్ కాంగోలో ఎంత మంది చనిపోయారు? ఇదే అందరి ప్రశ్న.", "Leopold Congo lo entha mandi chanipoyaaru? Ide andari prashna.", 5, [
    S("a long empty dirt path through tall grass to an abandoned village in the evening", "how many died here?", "broken fences, grass on the roofs", "wide shot, 24 mm lens", **VILLAGE)])
B("ten", "నేషనల్ జియోగ్రాఫిక్, టైమ్ మేగజైన్ చెప్పే అంచనా, దాదాపు కోటి మంది.", "National Geographic, Time magazine cheppe anchanaa, daadaapu koti mandi.", 5, [
    S("a vast misty rainforest seen from above at dawn, no villages, no roads", "an estimate, not a count", "endless tree tops, rivers like threads", "high wide shot, 24 mm lens", label="10 MILLION?", te="కోటి మంది?", **FOREST)])
B("how", "అందులో చాలా మంది తుపాకుల వల్ల కాదు. ఆకలి, రోగాలు, దారుణమైన చాకిరీ వల్ల.", "Andulo chaalaa mandi thupaakula valla kaadu. Aakali, rogaalu, daarunamaina chaakiree valla.", 5, [
    S("an empty clay cooking pot and a cold fire place in a deserted village yard", "hunger came first", "dry grass, a broken basket", "medium close shot, 50 mm lens", **VILLAGE)])
B("nocount", "కానీ అప్పట్లో ఎవరూ జనాభాని సరిగ్గా లెక్కపెట్టలేదు.", "Kaani appatlo evaroo janaabhaani sariggaa lekkapettaledu.", 5, [
    S("a blank page of an old census register with empty columns, an unused pen beside it", "nobody counted", "empty ruled columns, a dry ink pot", "high angle, 35 mm lens", **DESK)])
B("camps", "అందుకే చరిత్రకారుల్లో రెండు వర్గాలు. కొందరు కోట్లలో అంటారు, కొందరు ఆ లెక్కలు నమ్మలేం అంటారు.", "Anduke charithrakaarullo rendu vargaalu. Kondaru kotlalo antaaru, kondaru aa lekkalu nammalem antaaru.", 5,
  scene=check("HOW MANY DIED?", ("ABOUT 10 MILLION: SOME", True, 0.6), ("5 TO 8 MILLION: OLDER BOOKS", True, 1.8), ("EXACT COUNT: NOBODY", False, 3.0)), search="File:" + FUNERAL)
B("range", "ఆ రోజుల ఉద్యమ పుస్తకాలు, యాభై నుంచి ఎనభై లక్షలు అని రాశాయి.", "Aa rojula udyama pusthakaalu, yaabhai nunchi enabhai lakshalu ani raasaayi.", 5, [P(MOREL + "#25")])
B("same", "కానీ ఒక్క మాటలో అందరూ ఒకటే. లెక్క తగ్గించినా, అది దారుణమైన సిస్టమే.", "Kaani okka maatalo andaroo okate. Lekka thagginchinaa, adi daarunamaina systeme.", 5,
  scene=doc("A. Roes, Towards a History of Mass Violence in the Etat Indépendant du Congo (2010)", WR, "BOTH SIDES AGREE",
            ["even a serious downward revision of the estimated 10 million victims forwarded by Morel, Hochschild and others does not substantially alter the picture of a brutal colonial system"],
            "does not substantially alter the picture of a brutal colonial system"), search="File:" + FUNERAL, reveal=True)
B("back", "ఇప్పుడు మన మొదటి ప్రశ్నకి వద్దాం. ఇతను హిట్లర్ కంటే క్రూరుడా?", "Ippudu mana modati prashnaki vaddaam. Ithanu Hitler kante kroorudaa?", 5, [P(STATUE + "#35")])

# ================================================================ 6 crueler than Hitler?
b.look(search="File:" + STATUE, **DESK)
B("hitler", "హిట్లర్ నాజీ ప్రభుత్వం, అరవై లక్షల మంది యూదుల్ని ప్లాన్ చేసి చంపింది.", "Hitler Nazi prabhuthvam, aravai lakshala mandi yoodulni plan chesi champindi.", 6, [
    S("rows of small memorial candles burning in a dark stone hall", "six million lives", "small steady flames, dark stone, no writing", "wide shot, 35 mm lens", label="6 MILLION", te="అరవై లక్షలు",
      setting="a quiet stone memorial hall", weather="still air", light="only small candle flames, steady", grade="dark warm amber and black", people="no people visible")])
B("twothirds", "అంటే యూరప్‌లోని ప్రతి ముగ్గురు యూదుల్లో, దాదాపు ఇద్దరు.", "Ante Europe loni prathi mugguru yoodullo, daadaapu iddaru.", 6, [
    S("three small candles on a stone ledge, two of them blown out with thin smoke rising", "two out of every three", "dark stone, wax drips", "tight close-up, 85 mm lens",
      setting="a quiet stone memorial hall", weather="still air", light="one small flame, steady", grade="dark warm amber and black", people="no people visible")])
B("aim", "వాళ్ళ లక్ష్యం ఒక జాతి మొత్తాన్ని తుడిచిపెట్టడం. పుట్టుక వల్లే మనిషిని చంపడం.", "Vaalla lakshyam oka jaathi motthaanni thudichipettadam. Puttuka valle manishini champadam.", 6, [
    S("a long empty railway track running into grey fog between bare trees", "a plan to erase a people", "rusted rails, wooden sleepers, frost on the grass", "low wide shot, 24 mm lens",
      setting="a flat Central European landscape in winter", weather="cold fog", light="flat grey light", grade="cold grey, black and white photograph look", people="no people visible")])
B("leoaim", "లియోపోల్డ్ సిస్టమ్ లక్ష్యం వేరు. దానికి కావాల్సింది రబ్బర్, డబ్బు.", "Leopold system lakshyam veru. Daaniki kaavaalsindi rubber, dabbu.", 6, [P(LEO2 + "#5")])
B("cost", "మనుషులు చచ్చిపోతున్నా, ఆ మెషిన్ ఆగలేదు. లాభం ముందు, మనిషి ప్రాణం ఒక ఖర్చు మాత్రమే.", "Manushulu chachchipothunnaa, aa machine aagaledu. Laabham mundu, manishi praanam oka kharchu maathrame.", 6, [
    S("a heavy old iron balance scale with gold coins on one pan and a single wilted flower on the other", "profit against a life", "dark iron, worn brass, a dark background", "tight close-up, 85 mm lens")])
B("rank", "మరి ఎవరు ఎక్కువ క్రూరుడు? నిజానికి ఇది ర్యాంకుల పోటీ కాదు.", "Mari evaru ekkuva kroorudu? Nijaaniki idi rankula poti kaadu.", 6,
  scene=check("TWO CRIMES", ("HOLOCAUST: A PEOPLE MURDERED BY PLAN", True, 0.6), ("CONGO: LIVES SPENT FOR PROFIT", True, 1.8), ("RANK THEM? NO", False, 3.0)), search="File:" + STATUE2)
B("both", "ఒకరి నేరం, ఇంకొకరి నేరాన్ని చిన్నది చేయదు. రెండూ మానవత్వం మీద నేరాలే.", "Okari neram, inkokari neraanni chinnadi cheyadu. Rendoo maanavathvam meeda neraale.", 6, [
    S("two candles burning side by side on a dark stone ledge", "two crimes, side by side", "steady flames, wax, dark stone", "medium close shot, 50 mm lens", setting="a quiet stone memorial hall", weather="still air",
      light="two small flames, steady", grade="dark warm amber and black", people="no people visible")], reveal=True)
B("twist", "కానీ ఇక్కడే అసలు తేడా. హిట్లర్ పేరుని ప్రపంచం మొత్తం ఛీ కొట్టింది.", "Kaani ikkade asalu thedaa. Hitler peruni prapancham mottham chhee kottindi.", 6, [
    S("a dusty old history book open on a library table, light from a high window", "one name the world never forgot", "worn pages with no readable words, dust in the light", "medium shot, 50 mm lens",
      setting="a quiet old library", weather="still air", light="soft light from a high window", grade="warm brown, realistic photograph", people="no people visible")])
B("statues", "లియోపోల్డ్‌కి మాత్రం బెల్జియంలో విగ్రహాలు పెట్టారు. బిల్డర్ కింగ్ అని పొగిడారు.", "Leopold ki maathram Belgium lo vigrahaalu pettaaru. Builder King ani pogidaaru.", 6, [P(STATUE + "#25"), P(CINQ + "#40", cue="బిల్డర్")])
B("paint", "టూ థౌజండ్ ట్వెంటీలో, ఒక విగ్రహం మీద నిరసనకారులు ఎర్ర రంగు పూశారు.", "Two thousand twenty lo, oka vigraham meeda nirasanakaarulu erra rangu pooshaaru.", 6, [
    S("a dark bronze bust on a stone pedestal splashed with red paint, in a city park at dusk", "red paint on the bust", "dripping red paint, wet grass, a park bench", "medium shot, 50 mm lens",
      setting="a small city park in Belgium in 2020", weather="cloudy evening", light="soft grey evening light", grade="natural colours, news photograph look", people="no people visible")])
B("removed", "ఇంకో ఊళ్ళో విగ్రహానికి నిప్పు పెట్టారు. తర్వాత దాన్ని తీసేశారు.", "Inko oollo vigrahaaniki nippu pettaaru. Tharvaatha daanni theesesaaru.", 6, [
    S("an empty stone pedestal in a city square with dark scorch marks on its base", "only the pedestal is left", "soot marks, a few dry flowers, cobblestones", "low wide shot, 28 mm lens",
      setting="a city square in Belgium in 2020", weather="grey morning", light="flat grey daylight", grade="natural colours, news photograph look", people="no people visible")])
B("philippe", "అదే ఏడాది జూన్ ముప్పైన, కాంగో స్వాతంత్ర్యానికి అరవై ఏళ్ళు. ఆ రోజు బెల్జియం రాజు ఫిలిప్, కాంగో ప్రెసిడెంట్‌కి ఒక లెటర్ రాశారు.", "Ade edaadi June muppaina, Congo swaathanthryaaniki aravai ellu. Aa roju Belgium raaju Philippe, Congo president ki oka letter raasaaru.", 6, [
    S("a sealed cream envelope with a plain royal crest shape on a desk beside a fountain pen", "a letter from a king", "no readable writing, a wax seal, a soft shadow", "tight close-up, 85 mm lens", **DESK)])
B("regret", "ఆ గాయాలకి నా లోతైన విచారం, అని రాశారు.", "Aa gaayaalaki naa lothaina vichaaram, ani raasaaru.", 6,
  scene=doc("Belgian king expresses 'deepest regret' for colonial-era cruelty", EU, "KING PHILIPPE, 30 JUNE 2020", ["I would like to express my deepest regrets for these wounds of the past"],
            "my deepest regrets for these wounds of the past", style="news", outlet="Euronews", date="30 Jun 2020"), search="File:" + STATUE)
B("notsorry", "విచారం చెప్పారు, కానీ అధికారికంగా సారీ మాత్రం చెప్పలేదు.", "Vichaaram cheppaaru, kaani adhikaarikangaa sorry maathram cheppaledu.", 6, [P(STATUE2 + "#20")])
B("casementend", "కేస్‌మెంట్ కథ ఇంకా విచిత్రం. ఐర్లాండ్ స్వాతంత్ర్యం కోసం పోరాడి, నైంటీన్ సిక్స్టీన్‌లో ఉరి తీయబడ్డాడు.", "Casement katha inkaa vichithram. Ireland swaathanthryam kosam poraadi, nineteen sixteen lo uri theeyabaddaadu.", 6, [P(CASE + "#15")])
B("morelend", "మోరెల్ ఉద్యమం గురించి చరిత్రకారులు ఈ రోజుకీ రాస్తున్నారు. ఒక క్లర్క్ లేవనెత్తిన ప్రశ్న అది.", "Morel udyamam gurinchi charithrakaarulu ee rojukee raasthunnaaru. Oka clerk levanetthina prashna adi.", 6, [P(MOREL2 + "#30")])
B("close", "ఒక రాజు, ప్యాలెస్‌లో కూర్చుని ఒక అడవిని పిండేశాడు. ఒక క్లర్క్, ఓడల లెక్కలతో దాన్ని పట్టుకున్నాడు.", "Oka raaju, palace lo koorchuni oka adavini pindesaadu. Oka clerk, odala lekkalatho daanni pattukunnaadu.", 6, [
    S("a black steamship leaving a foggy harbour at dawn, seen from the end of a stone pier", "the ship leaves, the question stays", "calm water, a lamp post, coiled rope", "wide shot, 24 mm lens", **DOCK, hero=True,
      **clip("a black steamship sits far out in a foggy harbour at dawn.", "fog drifts slowly between the pier and the ship.", "the fog keeps drifting, the water stays calm, the light stays steady to the end.",
             "locked wide camera, slow push in", "only fog and water move", "soft water, gulls, a far horn"))])
B("mystery", "కానీ ఒక్క ప్రశ్నకి జవాబు ఎప్పటికీ దొరకదేమో. ఆ మంటల్లో ఏమేం కాలిపోయాయి?", "Kaani okka prashnaki javaabu eppatikee dorakademo. Aa mantallo emem kaalipoyaayi?", 6, [
    S("a cold iron stove in a dark empty room, one thin line of morning light across the floor", "the fire left no answer", "grey ash, a closed door, dust", "wide shot, 28 mm lens", **PALACE)])
B("thought", "లెక్క తప్పినప్పుడు ఒక్కరు అడిగినా చాలు. చరిత్ర మారుతుంది.", "Lekka thappinappudu okkaru adiginaa chaalu. Charithra maaruthundi.", 6, [
    S("an open ledger with one line of figures circled by hand in pencil", "one question is enough", "a pencil, soft lamp light, the rest of the page blurred", "tight close-up, 85 mm lens", **OFFICE)])
B("ask", "మీరైతే ఎవరిని ఎక్కువ క్రూరుడు అంటారు? లేక పోల్చకూడదు అంటారా? కామెంట్‌లో రాయండి.", "Meeraithe evarini ekkuva kroorudu antaaru? Leka polchakoodadu antaaraa? Comment lo raayandi.", 6, [P(STATUE + "#15")])
B("sub", "ప్రపంచం మర్చిపోయిన ఇలాంటి నిజమైన కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.", "Prapancham marchipoyina ilaanti nijamaina kathala kosam, subscribe chesukondi.", 6, [
    S("a wide brown river in the rainforest at sunrise, mist lifting off the water", "the river remembers", "calm water, birds over the trees", "high wide shot, 24 mm lens", **RIVER)])

# ---- more beats (all from the sources above), placed where they continue the story
b.insert("clerk", "family", "పెద్ద హీరో ఏమీ కాదు. ఇంట్లో జబ్బుపడ్డ అమ్మ, భార్య, పెరుగుతున్న పిల్లలు ఉన్న మామూలు ఉద్యోగి.", "Pedda hero emee kaadu. Intlo jabbupadda amma, bhaarya, peruguthunna pillalu unna maamoolu udyogi.", [
    S("a small lamp-lit family room in an English terrace house around 1898, a shawl on an armchair and children's shoes by the door", "an ordinary home", "a teapot, a framed picture, a clock",
      "medium shot, 35 mm lens", setting="a small terrace house in England around 1898", weather="cold evening", light="warm lamp light", grade="warm sepia, old photograph look", people="no people visible")])
b.insert("monopoly", "praised", "ఆ రోజుల్లో యూరప్ పేపర్లు ఈ రాజుని పొగిడేవి. ఆఫ్రికా కోసం సొంత డబ్బు ఖర్చు పెడుతున్నాడని.", "Aa rojullo Europe paperlu ee raajuni pogidevi. Africa kosam sontha dabbu kharchu peduthunnaadani.", [
    S("a folded old European newspaper on a café table beside a cup of coffee, a blurred engraving of a bearded king on it", "the papers praise the king", "no readable words, a spoon, morning light", "tight close-up, 85 mm lens",
      setting="a café in Brussels around 1898", weather="still morning", light="soft window light", grade="faded sepia photograph look", people="no people visible")])
b.insert("outgoing", "band", "రేవు మీద మిలిటరీ బ్యాండ్ మోగుతుంటే, యూనిఫామ్ వేసుకున్న కుర్రాళ్ళు ఓడ ఎక్కేవాళ్ళు.", "Revu meeda military band moguthunte, uniform vesukunna kurraallu oda ekkevaallu.", [
    S("brass instruments of a military band shining on a foggy pier beside a steamship's gangway", "music for the ship to Congo", "brass horns, a drum, wet planks", "medium shot, 50 mm lens")])
b.insert("mask", "train", "అతను ప్రచారంలో మాస్టర్. యూరప్ లగ్జరీ రైళ్ళలో, బైబిల్ పక్కనే తన కాంగో పుస్తకం పెట్టించాడని ఒక కథనం.", "Athanu prachaaramlo master. Europe lagzaree raillalo, Bible pakkane thana Congo pusthakam pettinchaadani oka kathanam.", [
    S("a small pamphlet lying beside a leather Bible on the folded bed of a luxury sleeping compartment of an old train", "the king's pamphlet on every bed", "polished wood panels, a brass lamp, velvet curtains",
      "tight close-up, 85 mm lens", setting="a luxury sleeping car of a European train around 1900", weather="still air", light="warm lamp light", grade="warm brown and gold, old photograph look", people="no people visible")])
b.insert("whip", "diary", "ఒక మిషనరీ తన డైరీలో రాశాడు. రబ్బర్ కోసం ఎంతమంది చనిపోయారో చెప్పలేను, కానీ ఆ సంఖ్య పెద్దది.", "Oka missionary thana diary lo raasaadu. Rubber kosam enthamandi chanipoyaaro cheppalenu, kaani aa sankhya peddadi.", [
    S("an open old diary with faded handwriting too small to read, a candle burning low beside it", "a missionary's diary", "ink blots, a cracked leather cover", "tight close-up, 85 mm lens", **DESK)])
b.insert("williams", "historian", "తర్వాత అతను ఓహియో రాష్ట్ర శాసనసభలో పని చేశాడు. నల్లజాతి అమెరికన్ల చరిత్ర రాసిన చరిత్రకారుడు అయ్యాడు.", "Tharvaatha athanu Ohio raashtra shaasanasabhalo pani chesaadu. Nallajaathi Americanla charithra raasina charithrakaarudu ayyaadu.", [
    S("two thick old history volumes standing on a shelf beside a quill pen in an ink stand", "a historian's books", "gilt lettering worn away, leather spines, a candle", "medium close shot, 50 mm lens", **DESK)])
b.insert("report", "cra", "అదే ఏడాది మోరెల్, తెర వెనక కేస్‌మెంట్ సాయంతో, కాంగో రిఫార్మ్ అసోసియేషన్ మొదలుపెట్టాడు.", "Ade edaadi Morel, thera venaka Casement saayamtho, Congo Reform Association modalupettaadu.", [P(MOREL2 + "#20")])
b.insert("halls", "liverpool", "లివర్‌పూల్‌లో ఒక మీటింగ్‌కి, మూడు వేల సీట్ల హాలు నిండి, పక్కన రెండు హాళ్ళూ నిండిపోయాయి. ఉద్యమం రాజుకి చుక్కలు చూపించింది.", "Liverpool lo oka meeting ki, moodu vela seetla haalu nindi, pakkana rendu haalloo nindipoyaayi. Udyamam raajuki chukkalu choopinchindi.", [
    S("a huge Victorian meeting hall with curved balconies, every seat filled, seen from the very back so no faces show", "three thousand seats are not enough", "gas lamps, a stage far away, hats and coats",
      "wide shot from behind, 24 mm lens", setting="a large Victorian meeting hall in Liverpool around 1907", weather="still air indoors", light="warm gas light", grade="faded sepia photograph look",
      people="a big crowd of men and women in 1900s coats and hats seen only from behind, tiny and far, no faces")])
b.insert("range", "time35", "నైంటీన్ థర్టీ ఫైవ్‌లో టైమ్ మేగజైన్ ఇంకా పెద్ద లెక్క రాసింది. రెండు కోట్ల జనాభాలో, సగమే మిగిలారని.", "Nineteen thirty five lo Time magazine inkaa pedda lekka raasindi. Rendu kotla janaabhaalo, sagame migilaarani.", [P(LEO2 + "#18")])
b.insert("same", "footnote", "ఈ కథని మళ్ళీ ప్రపంచం ముందుకి తెచ్చింది ఆడమ్ హోక్‌షీల్డ్ అనే రచయిత పుస్తకం. ఆయనకి మొదట దొరికింది ఒక పాత పుస్తకంలో చిన్న ఫుట్‌నోట్.", "Ee kathani mallee prapancham munduki thechchindi Adam Hochschild ane rachayitha pusthakam. Aayanaki modata dorikindi oka paatha pusthakamlo chinna footnote.", [
    S("a small printed footnote at the bottom of an old book page under a reading lamp, the rest of the page out of focus", "a footnote starts a search", "yellowed paper, a pencil mark in the margin", "tight close-up, 85 mm lens", **DESK)])
b.insert("incoming", "quay", "మోరెల్ తర్వాత రాశాడు. ఆ రేవు మీద నిలబడి, ఓడ కడుపులోంచి రబ్బర్ దిగుతుంటే చూశాను, అని.", "Morel tharvaatha raasaadu. Aa revu meeda nilabadi, oda kadupulonchi rubber diguthunte choosaanu, ani.", [
    S("dark lumps of raw rubber pouring down a wooden chute from a ship's side onto a stone quay", "the rubber comes out of the ship", "rope, a crane hook, wet stones, fog", "low wide shot, 28 mm lens")])
b.insert("death", "grave", "రాజు సమాధి అయ్యాడు. కానీ అతను వదిలిన ప్రశ్నలు మాత్రం, ఈ రోజుకీ సమాధి కాలేదు.", "Raaju samaadhi ayyaadu. Kaani athanu vadilina prashnalu maathram, ee rojukee samaadhi kaaledu.", [P(FUNERAL + "#15")])

K = b.keys
claims = [
    C("Morel wrote in 1906 that the Congo estate was claimed by one man living in Europe who had never set foot in it.", "hook proof never", "fact", [RR, EU2],
      "This estate is claimed by one man — although he has never set foot in it — living in Europe, as his exclusive property"),
    C("Leopold II, King of the Belgians 1865-1909, ruled the Congo Free State and never visited it.", "king small never", "fact", [T20, EU2], "As King of Belgium from 1865 to 1909, Leopold oversaw the genocide of an estimated 10 million people in the Congo Free State"),
    C("Estimates of the deaths under Leopold's rule go up to about 10 million; the figure is an estimate and disputed.", "toll ten camps", "disputed", [NG, T20, EU, WR],
      "An estimated 10 million people were killed as a result of famine, disease, and the colonizers' brutality."),
    C("Morel worked for the Elder Dempster line, whose subsidiary had the monopoly on Congo cargo; he spoke French and was sent to Belgium every few weeks, around 1897-98.", "clerk french monopoly", "fact", [BT, HC, WR],
      "Because Morel speaks fluent French, his company sends him to Belgium every few weeks to supervise the loading and unloading of ships on the Congo run."),
    C("At Antwerp the ships came in full of rubber and ivory and went back mostly with army officers, firearms and ammunition.", "dock incoming outgoing sum", "fact", [BT, RR],
      "what they carry is mostly army officers, firearms, and ammunition"),
    C("Morel stood on the Antwerp quay and saw the rubber unloaded; he concluded that nothing was going in to pay for what was coming out.", "quote quay", "fact", [BT, RR, HC], "Nothing was going in to pay for what was coming out."),
    C("From his company's records in Liverpool Morel deduced forced labour: a secret society of murderers with a King for a croniman.", "records forced gang", "fact", [BT, RR],
      "Forced labour of a terrible and continuous kind could alone explain such unheard of profits"),
    C("Morel took up his pen against the Congo system; his books include Red Rubber (1906).", "quit", "fact", [RR, BT, HC], "In 1901 Morel quit his job and took up his pen"),
    C("Leopold saw his small kingdom as a cage; the people of Belgium did not want the Congo; he worked on his own and employed Stanley.", "cage people stanley", "fact", [T35, BT],
      "Leopold II regarded his little kingdom as a cage"),
    C("The early work was done behind humanitarian phrases about suppressing the slave trade.", "mask", "fact", [T35, DY], "The early work was done behind a screen of humanitarian phrases about suppressing the slave trade"),
    C("Williams (1890): treaties were got by tricks such as lighting a cigar with a lens and claiming friendship with the sun, and with boxes of gin.", "treaty lens gin who", "fact", [GW, JD],
      "By such means as these, too silly and disgusting to mention, and a few boxes of gin, whole villages have been signed away to your Majesty."),
    C("The United States recognized Leopold's enterprise first, in 1884, and the rest of the world followed.", "usa", "fact", [DY, T35],
      "America hastened before all the rest of the world in 1884 to recognize this new State, and her recognition caused the rest of the world to follow suit."),
    C("European nations at Berlin extolled the plans and high aims of the King of the Belgians.", "praise", "fact", [DY, BT], "the nations vied with each other in furthering the plans of the King of the Belgians and in extolling his high aims"),
    C("In 1885 Leopold founded the Congo Free State as his own private colony.", "born own", "fact", [NG, EU2], "which is where Belgium's King Leopold II in 1885 founded one of the first settlements of what would become his own private colony, the Congo Free State"),
    C("The Congo Free State was some 76 times the size of Belgium (Morel: nearly one million square miles).", "size", "fact", [BT, RR], "an estate in Africa covering nearly one million square miles"),
    C("The inflatable bicycle tyre and then the car set off a worldwide rubber boom; Congo's forest was rich in wild rubber vines.", "turn tyre ours vines", "fact", [BT, NG],
      "The invention of the inflatable bicycle tyre, followed by that of the automobile, had set off a worldwide rubber boom."),
    C("Failure to meet quotas was punished, including by hostage taking.", "quota men", "fact", [WR, BT], "failure to meet set quotas was countered by corporal punishment and hostage taking"),
    C("Women were held hostage to make their husbands bring in rubber; Casement saw such hostages himself.", "hostage casementsaw", "fact", [CR, BT],
      "Mr. Casement had found women hostages tied up and guarded by two sentries of that Company"),
    C("A printed form listed natives under bodily detention during the month.", "form", "fact", [BT, WR], "natives under bodily detention during the month of"),
    C("The chicotte was a hippopotamus-hide whip; a man told Casement that if he complained he would only get more.", "whip complain", "fact", [CR2, DY, WR], "flogging with the chicotte—or hippopotamus-hide whip"),
    C("An officer told Casement that soldiers had to account for cartridges and bring back a right hand for every one used.", "bullets hand told", "fact", [CR, EU2],
      "He must bring back all not used ; and for every one used, he must bring baek a right hand."),
    C("The same officer said 6,000 cartridges were used in six months on the Momboyo River.", "sixk", "legend", [CR, CR2], "in six months they, the State, on the Momboyo River, had used 6,000 cartridges"),
    C("Leopold made millions from red rubber; historian Jules Marchal estimated his profits at over $1.1 billion in today's dollars.", "profit", "disputed", [T35, BT, HC],
      "the late Belgian historian Jules Marchal estimated those profits as being well over $1.1 billion in today's dollars"),
    C("George Washington Williams joined the US Civil War at 14.", "williams", "fact", [YA, JD], "which he ran away from home to join at the young age of fourteen"),
    C("Williams visited the Congo and in 1890 wrote an open letter to Leopold.", "went letter", "fact", [GW, JD, WR], "how thoroughly I have been disenchanted, disappointed and disheartened"),
    C("In a confidential letter Williams accused Leopold of crimes against humanity, decades before the phrase was used at Nuremberg.", "crimes nuremberg", "fact", [JD, HC],
      "in a confidential letter, Williams accused King Leopold of crimes against humanity, decades before the term would reappear in the Nuremberg trials"),
    C("A month after Williams, Joseph Conrad followed the same trail; it became Heart of Darkness.", "conrad", "fact", [JD, HC], "A month later, the Polish-British novelist Joseph Conrad followed the same trail that Williams took."),
    C("The British consul Roger Casement, an Irishman, rented a steamboat, spent more than three months interviewing survivors and wrote the report published in 1904.", "consul steamer report", "fact", [BT, WR, CR],
      "Casement rented a steamboat and spent more than three months interviewing survivors of Leopold's rubber terror."),
    C("Missionaries' photographs were shown widely; Morel's slide show had some 60 photos.", "camera slides", "fact", [BT, TW], "This consisted of some 60 vivid photos of life under Leopold's rule."),
    C("By 1907 there were nearly 300 protest meetings a year in the British Isles.", "halls", "fact", [BT, WR], "By 1907, there were nearly 300 protest meetings a year in the British Isles."),
    C("Mark Twain's King Leopold's Soliloquy (1905) has the king complain of the kodak, the only witness he could not bribe.", "twain kodak", "fact", [TW, WR],
      "The only witness I have encountered in my long experience that I couldn't bribe."),
    C("In 1908 Belgium took the Congo over from Leopold; forced labour continued long after.", "handover colony", "fact", [NG, BT, WR], "The government of Belgium had wrested control away from Leopold by 1908 and established the Belgian Congo."),
    C("A large part of the Congo Free State archives was burned at annexation; Leopold himself burned part of them.", "press fire museumsays", "fact", [WR, AM],
      "Leopold II himself had burned part of the archives of the Congo Free State"),
    C("It is not clear exactly what was destroyed; the cover-up may have aimed at the King's finances rather than the human cost.", "what money mystery", "fact", [WR, AM],
      "It seems likely that what Leopold‟s collaborators aimed to cover up was not the human cost of his administration, but the King‟s financial machinations."),
    C("Leopold died in 1909.", "death", "fact", [T35, BT], "only 10,000,000 were left alive when Leopold died in 1909"),
    C("Deaths came from famine, disease and brutality.", "how", "fact", [NG, WR], "An estimated 10 million people were killed as a result of famine, disease, and the colonizers' brutality."),
    C("Population data of the time are unreliable and rudimentary; minimalists question the figures.", "nocount camps", "disputed", [WR, NG], "stresses the unreliable and extremely rudimentary nature of available demographic data"),
    C("Writings of the protest movement put the toll at an estimated 5 to 8 million lives.", "range", "disputed", [HC, WR], "protesting atrocities in the Congo that had taken an estimated 5 to 8 million lives"),
    C("Even a serious downward revision of the 10 million estimate does not change the picture of a brutal system.", "same", "fact", [WR, NG],
      "even a serious downward revision of the estimated 10 million victims forwarded by Morel, Hochschild and others does not substantially alter the picture of a brutal colonial system"),
    C("The Holocaust was the systematic, state-sponsored murder of six million European Jews, nearly two of every three in Europe.", "hitler twothirds aim", "fact", [NA, US],
      "By the end of World War II, the Holocaust had claimed the lives of over 6 million Jewish people—nearly two out of every three in Europe."),
    C("Leopold's forced labour system was built mainly to gather rubber.", "leoaim cost", "fact", [BT, T35], "that Leopold had constructed his forced labour system"),
    C("Statues were put up to Leopold in Belgium and he was called the Builder King; Belgium glorified him after his death.", "statues", "fact", [EU2, WR], "a number of statues were erected in his honour in Belgium"),
    C("In June 2020 a bust of Leopold in Ghent was daubed with red paint, a statue in Antwerp was set on fire and later removed.", "paint removed", "fact", [T20, EU], "a bust of Leopold was defaced in the city of Ghent , daubed with red paint"),
    C("On 30 June 2020 King Philippe wrote to the Congo's president expressing his deepest regrets, without a formal apology.", "philippe regret notsorry", "fact", [EU, SM],
      "I would like to express my deepest regrets for these wounds of the past"),
    C("Casement later fought for Irish independence and was hanged for treason in 1916.", "casementend", "fact", [T65, BT], "Casement was convicted and hanged as a traitor to England."),
    C("Morel's Congo reform campaign was one of the great human rights movements of its time.", "morelend", "fact", [BT, WR], "gave birth to one of the great human rights movements of his time"),
    C("Morel had an ailing mother, a wife and a growing family; for over a decade European papers had praised Leopold for investing his fortune in Africa.", "family praised", "fact", [BT, T35],
      "With an ailing mother and a wife and growing family to support"),
    C("Military bands played on the pier and young men in uniform lined the rails as the ships left for the Congo.", "band", "fact", [BT, RR], "while military bands play on the pier and young men in uniform line the ships' rails"),
    C("Leopold was a master of propaganda; his pamphlet was reportedly placed next to the Bible on luxury trains.", "train", "fact", [RR, T35, HC],
      "He ordered that a copy of his propagandist pamphlet, The Truth about the Congo, be placed next to the Bible in the sleeping compartment of every luxury train in Europe."),
    C("A missionary wrote: how many people have been slain for the sake of rubber I cannot tell, but the number is large.", "diary", "fact", [RR, WR], "How many people have been slain for the sake of rubber I cannot tell, but the number is large."),
    C("Williams served in the Ohio state legislature and wrote a history of Black America.", "historian", "fact", [YA, HC, JD], "served in the State Legislature of Ohio"),
    C("In 1904 Morel organised the Congo Reform Association, helped quietly by Casement.", "cra", "fact", [BT, WR], "behind the scenes quietly helped him organise the Congo Reform Association in 1904"),
    C("In Liverpool an audience overflowed an auditorium of nearly 3,000 seats and two adjoining halls.", "liverpool", "fact", [BT, WR], "an audience overflowed an auditorium which seated nearly 3,000 and filled two adjoining halls"),
    C("TIME in 1935 repeated the old claim that of some 20 million people only 10 million were left by 1909.", "time35", "disputed", [T35, WR],
      "of a population of some 20,000,000 blacks living along the Congo when Henry M. Stanley first traced the river from source to sea only 10,000,000 were left alive when Leopold died in 1909"),
    C("Adam Hochschild's book King Leopold's Ghost brought the story back; he had first read of it in a footnote.", "footnote", "fact", [WR, HC, BT], "he learned about the atrocities in the Congo from a"),
    C("King Philippe's letter marked the 60th anniversary of Congo's independence.", "philippe", "fact", [EU, SM], "to mark the 60th anniversary of the African country's independence"),
]
b.write("crueler-than-hitler", {
    "topic": "King Leopold II and the Congo Free State: the shipping clerk who found the rubber terror, and was he crueler than Hitler",
    "category": "history", "focus": "person", "pick_of": "2026-12-29:crueler-than-hitler",
    "angle": "The owner's pick, kept a question: a clerk in Antwerp notices ships come in with rubber and ivory and go back with guns; that sum leads to Leopold's private Congo, "
             "quotas, hostages and burned archives. The death toll is told as a disputed range (no census, two camps of historians); the Holocaust is never made smaller; the answer "
             "is that two crimes are not ranked, and the true twist is that one name was cursed while the other got statues until 2020.",
    "title": "హిట్లర్ కంటే క్రూరుడా?! చరిత్ర దాచిన రాజు | King Leopold II Congo Story Telugu",
    "title_b": "ఓడల లెక్కతో రాజుని పట్టుకున్న క్లర్క్! | Belgian Congo History in Telugu",
    "search_te": "కింగ్ లియోపోల్డ్ కాంగో చరిత్ర, హిట్లర్ కంటే క్రూరుడు",
    "thumbnail_text": "హిట్లర్ కంటే|క్రూరుడా?",
    "thumbnail_visual": "the dark bronze head of a bearded king on a horse statue against a grey sky; one clear detail: a splash of red paint across the bronze",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [{"text": "ఓడల లెక్క|రాజు దొరికాడు!", "visual": "a black steamship at a foggy stone quay with crates of dark rubber and ivory tusks on the dock"},
                           {"text": "కాలిపోయిన|ఫైళ్ళు?", "visual": "an iron stove door half open with a soft orange glow and bundles of old papers beside it"}],
    "thumbnail_design": {
        "subject": "close-up photograph of the dark bronze head and shoulders of a bearded 19th-century king statue, crowned with no crown, a splash of dried red paint across the bronze cheek, "
                   "the whole head inside the frame with space around it, ordinary grey daylight, plain dark background",
        "subject_style": "photo",
        "scene": "realistic photograph of a wide brown river winding through dense green rainforest under a calm grey-white sky, natural muted colours, an empty calm sky on the right, deep focus",
        "big": [["KING ", "white"], ["LEOPOLD II", "yellow"]], "label": "హిట్లర్ కంటే క్రూరుడా?", "tag": "CONGO  |  1885-1908", "chips": [["76x", "BELGIUM'S SIZE"], ["1885", "HIS OWN COUNTRY"]],
        "photos": [{"search": "File:" + STATUE, "title_has": "Statue équestre de Léopold II", "caption": "REAL: HIS STATUE"},
                   {"search": "File:" + MOREL, "title_has": "Morel", "caption": "REAL: E. D. MOREL"}]},
    "description": [
        "ఒక దేశం మొత్తం ఒక్క రాజు సొంత ఆస్తి. ఆ రాజు అక్కడికి ఒక్కసారి కూడా వెళ్ళలేదు. బెల్జియం రాజు లియోపోల్డ్ ది సెకండ్ కాంగోలో రబ్బర్ కోసం నడిపిన దారుణమైన సిస్టమ్‌ని, ఆంట్వెర్ప్ రేవులో ఓడల లెక్కలు చూసిన ఒక మామూలు క్లర్క్ ఎలా బయటపెట్టాడో ఈ వీడియోలో చూడండి.",
        "ఎంత మంది చనిపోయారు? ఆ ఫైళ్ళు ఎందుకు కాలిపోయాయి? హిట్లర్ కంటే క్రూరుడా? కేస్‌మెంట్ రిపోర్ట్, మోరెల్, విలియమ్స్, మార్క్ ట్వైన్ రాతలు, చరిత్రకారుల పేపర్ల ఆధారంగా.",
        "The true story of King Leopold II of Belgium and the Congo Free State (1885-1908), told in Telugu: a shipping clerk, E. D. Morel, saw ships come in with rubber and ivory and go back with guns, "
        "and exposed a forced-labour system of quotas, hostages and the chicotte. Roger Casement's 1904 report, George Washington Williams' 1890 open letter and Mark Twain's satire followed. "
        "Leopold had archives burned; estimates of the dead reach about 10 million and are disputed. The video asks whether he was crueler than Hitler without ranking two crimes. "
        "Main sources: the Casement Report (1904); E. D. Morel, Red Rubber (1906); A. Roes, South African Historical Journal (2010); National Geographic; TIME; the US Holocaust Memorial Museum."],
    "tags": ["King Leopold II", "Leopold II Telugu", "Congo Free State", "Belgian Congo", "Congo history Telugu", "crueler than Hitler", "Hitler Telugu", "E D Morel", "Roger Casement",
             "Casement Report", "rubber terror", "world history Telugu", "Telugu documentary", "true story Telugu", "Telugu facts"],
    "chapters": ["ఒక్క మనిషి సొంత దేశం", "ఓడల్లో తప్పిన లెక్క", "అడవిని సొంతం చేసుకున్న రాజు", "ఎర్ర రబ్బర్", "లంచం తీసుకోని సాక్షి", "కాలిపోయిన ఫైళ్ళు", "హిట్లర్ కంటే క్రూరుడా?"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("The Casement Report (1904), archive.org", CR), ("E. D. Morel, Red Rubber (1906), archive.org", RR), ("G. W. Williams, An Open Letter to Leopold II (1890), archive.org", GW),
        ("Mark Twain, King Leopold's Soliloquy (1905), archive.org", TW), ("A. Roes, Towards a History of Mass Violence in the Congo Free State (2010)", WR),
        ("Royal Museum for Central Africa, No Documents, No History", AM), ("National Geographic, the Congo Basin", NG), ("TIME, 2020", T20), ("TIME, 1935", T35),
        ("JSTOR Daily, George Washington Williams", JD), ("Adam Hochschild in the Brussels Times (2025)", BT), ("Euronews, 30 June 2020", EU),
        ("US National Archives, Holocaust Remembrance", NA), ("USHMM, Introduction to the Holocaust", US)]],
    "comment": "ఒక క్రూరత్వాన్ని ఇంకో క్రూరత్వంతో పోల్చొచ్చా? మీ మాట కామెంట్‌లో రాయండి.",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K["incoming"], "to": K["free"], "title": "ఓడల లెక్కతో రాజు బండారం బయటపెట్టిన క్లర్క్! | King Leopold Telugu", "comment": "మీరు ఆ క్లర్క్ స్థానంలో ఉంటే ఏం చేసేవాళ్లు?"},
        {"from": K["treaty"], "to": K["who"], "title": "భూతద్దంతో ఊళ్ళు రాయించుకున్నారు! | Congo Free State Telugu", "comment": "ఇలాంటి మోసం ఇంకెక్కడైనా విన్నారా?"},
        {"from": K["camera"], "to": K["kodak"], "title": "రాజు లంచం ఇవ్వలేకపోయిన ఒకే సాక్షి! | Mark Twain Leopold Telugu", "comment": "ఒక ఫోటో నిజాన్ని మార్చగలదా?"},
        {"from": K["fire"], "to": K["money"], "title": "రాజు కాల్చేసిన ఫైళ్ళలో ఏముంది? | Leopold II Mystery Telugu", "comment": "ఆ ఫైళ్ళలో ఏముండి ఉంటుందని మీ అనుమానం?"}],
    "more_shorts": [
        {"from": K["turn"], "to": K["quota"], "title": "మన సైకిల్ టైర్ వెనక ఒక దారుణం! | Rubber Boom Telugu", "comment": "సైకిల్ టైర్ వెనక ఈ కథ ఉందని ముందే తెలుసా?"},
        {"from": K["williams"], "to": K["nuremberg"], "title": "మానవత్వం మీద నేరాలు: ఈ మాట మొదట వాడింది ఇతనే! | George Washington Williams Telugu", "comment": "విలియమ్స్ పేరు ఇంతకు ముందు విన్నారా?"},
        {"from": K["hostage"], "to": K["complain"], "title": "భార్యల్ని బందీలుగా పెట్టి రబ్బర్ వసూలు! | Congo Free State Telugu", "comment": "ఈ నిజం మీకు ముందే తెలుసా?"},
        {"from": K["count"], "to": K["same"], "title": "కాంగోలో ఎంత మంది చనిపోయారు? | Congo Death Toll Telugu", "comment": "లెక్క తెలియకపోతే చరిత్ర ఎలా తీర్పు చెప్పాలి?"}],
})
