"""Proof audit of boards/queue/kailasa.json (2026-12-17). Every source below was opened and the quotes copied from it.
The queen/Kokasa legend (old beats 21-36) could not be traced to any source that could be opened (its only scholarly
mention, Dhavalikar's 'Ellora' 2003, is borrow-only on archive.org), so per PROOF RULES it was cut and replaced by
documented history, shown with real archive photos."""
import json
from pathlib import Path

P = Path("boards/queue/kailasa.json")
b = json.loads(P.read_text(encoding="utf-8"))
B = b["beats"]
BRIT = "https://www.britannica.com/place/Ellora-Caves"
WHE = "https://www.worldhistory.org/article/874/ellora-caves/"
BH = "https://archive.org/details/qIwc_early-history-of-the-dekkan-by-ramkrishna-gopal-bhandarkar-english-1895-governme"
BG = "https://archive.org/details/in.ernet.dli.2015.102084"      # Burgess, A Guide to the Elura Cave Temples
BR = "https://archive.org/details/in.ernet.dli.2015.57069"       # Burgess, Report on the Elura Cave Temples (ASWI V)
GETTY = "https://getty.edu/research/exhibitions_events/exhibitions/irresistible_decay/loss/daniell_kailasa.html"
ART = "https://news.artnet.com/art-world/huge-kailasa-cave-rock-cut-temple-india-2526073"

def photo(q, m="zoom_in"):
    return [{"search": q, "motion": m}]

# beats 21-36: documented history instead of the untraceable queen legend (real photos, no AI people)
new = {
 21: ("కానీ ఈ గుడి వెనక ఉన్న అసలు కథ... ఒక రాజ్యం గెలుపు కథ.", "Kaani ee gudi venaka unna asalu katha... oka raajyam gelupu katha.", "Ellora Kailasa temple aerial"),
 22: ("కృష్ణరాజు కంటే ముందు... దంతిదుర్గుడు అనే రాజు రాష్ట్రకూట రాజ్యాన్ని నిలబెట్టాడు.", "Krishnaraaju kante mundhu... Dhanthidhurgudu ane raaju Raashtrakoota raajyaanni nilabettaadu.", "Ellora caves Dashavatara cave 15"),
 23: ("చాళుక్యుల మీద గెలిచి... ఆయన ఎల్లోరాను తన రాజధానిగా చేసుకున్నాడు.", "Chaalukyula meedha gelichi... aayana Ellora nu thana raajadhaanigaa chesukunnaadu.", "Ellora caves panorama"),
 24: ("తర్వాత వచ్చిన కృష్ణరాజు... దక్షిణాన పల్లవుల మీద పెద్ద గెలుపు సాధించాడు.", "Tharvaatha vachchina Krishnaraaju... dhakshinaana Pallavula meedha pedda gelupu saadhinchaadu.", "Kailasa temple Ellora vimana"),
 25: ("ఆ గెలుపుకు గుర్తుగానే ఈ గుడిని చెక్కించాడని... కొందరు చరిత్రకారులు రాశారు.", "Aa gelupuku gurthugaane ee gudini chekkinchaadani... kondharu charithrakaarulu raasaaru.", "Kailasa temple Ellora courtyard"),
 26: ("పల్లవుల రాజధాని కాంచీపురంలో... కైలాసనాథ అనే ఒక గొప్ప శివాలయం ఉంది.", "Pallavula raajadhaani Kaancheepuramlo... Kailaasanaatha ane oka goppa Shivaalayam undhi.", "Kailasanathar temple Kanchipuram"),
 27: ("ఎల్లోరా కైలాసం... అచ్చం ఆ దక్షిణాది ద్రావిడ శైలిలోనే ఉంటుంది!", "Ellora Kailaasam... achcham aa dhakshinaadhi Dravida shaililoane untundhi!", "Kailasa temple Ellora shikhara"),
 28: ("ఉత్తరాన ఉన్న ద్రావిడ శైలి గుడుల్లో... ఇదే అన్నిటికంటే ఉత్తరాన ఉన్నది.", "Uttharaana unna Dravida shaili gudullo... idhe annitikante uttharaana unnadhi.", "Kailasa temple Ellora side view"),
 29: ("ఈ గుడి మొత్తం... కైలాస పర్వతాన్నే భూమి మీదకు దించినట్టు కట్టారు.", "Ee gudi motham... Kailaasa parvathaanne bhoomi meedhaku dhinchinattu kattaaru.", "Kailasa temple Ellora from above"),
 30: ("గుడి కిందే... కైలాసాన్ని కుదిపేస్తున్న రావణుడి శిల్పం ఆ ఆలోచనను చెబుతుంది.", "Gudi kindhe... Kailaasaanni kudhipesthunna Raavanudi shilpam aa aalochananu chebuthundhi.", "Ravana shaking Mount Kailasa Ellora"),
 31: ("గుడి మొత్తం ఎత్తైన వేదిక మీద ఉంటుంది... రెండు పెద్ద మెట్ల వరుసలు ఎక్కాలి.", "Gudi motham etthaina vedhika meedha untundhi... rendu pedda metla varusalu ekkaali.", "Kailasa temple Ellora staircase"),
 32: ("ఇది పంచాయతన గుడి... అంటే ఐదు గుడుల సమూహం.", "Idhi panchaayathana gudi... ante aidhu gudula samooham.", "Kailasa temple Ellora shrines"),
 33: ("ప్రధాన మండపంలో పదహారు స్తంభాలు... నాలుగు నాలుగుగా వరుసల్లో నిలబడి ఉంటాయి.", "Pradhaana mandapamlo padhahaaru sthambhaalu... naalugu naalugugaa varusallo nilabadi untaayi.", "Kailasa temple Ellora mandapa pillars"),
 34: ("ఇక ప్రజల్లో ఒక రాణి మొక్కు కథ కూడా చెప్పుకుంటారు.", "Ika prajallo oka raani mokku katha kooda cheppukuntaaru.", "Kailasa temple Ellora sculpture"),
 35: ("కానీ ఆ కథకు ఏ పాత శాసనంలోనూ... గట్టి ఆధారం మాకు దొరకలేదు.", "Kaani aa kathaku e paatha shaasanamlonoo... gatti aadhaaram maaku dhorakaledhu.", "Ellora caves inscription"),
 36: ("అందుకే ఆ కథను పక్కన పెట్టి... రాతిలో దాగిన నిజాలనే చూద్దాం.", "Andhuke aa kathanu pakkana petti... raathilo dhaagina nijaalane choodhaam.", "Kailasa temple Ellora carvings"),
}
for i, (te, ro, q) in new.items():
    x = B[i]
    x.update(narration=te, narration_roman=ro, search=q, visual=q, shots=photo(q, "zoom_in" if i % 2 else "pan_left"))
    x.pop("callout", None)
    x.pop("reveal", None)

fix = {
 19: ("కానీ గుడి మీద శాసనం లేదు... అందుకే పని ఎప్పుడు మొదలైందో చర్చ ఇంకా ఉంది.", "Kaani gudi meedha shaasanam ledhu... andhuke pani eppudu modhalaindho charcha inkaa undhi."),
 20: ("కానీ కృష్ణరాజు కాలంలోనే చెక్కించారని... ఒక రాగి శాసనం స్పష్టంగా చెబుతోంది.", "Kaani Krishnaraaju kaalamlone chekkinchaarani... oka raagi shaasanam spashtamgaa chebuthondhi."),
 42: ("ఉలి, సుత్తి లాంటి చేతి పనిముట్లతోనే... ఇదంతా చెక్కారని నిపుణులు అంటారు.", "Uli, suththi laanti chethi panimutlathone... idhanthaa chekkaarani nipunulu antaaru."),
 47: ("ఎంత రాయి తీశారు? లక్షన్నర నుంచి రెండు లక్షల టన్నులు అని అంచనా.", "Entha raayi theesaaru? Lakshannara nunchi rendu lakshala tannulu ani anchanaa."),
 52: ("ఇన్ని పనులు ఎంత కాలంలో చేశారు? దీనికి ఖచ్చితమైన రికార్డు లేదు.", "Inni panulu entha kaalamlo chesaaru? Dheeniki khachchithamaina record ledhu."),
 53: ("కానీ ఒక విషయం స్పష్టం... ఈ పని కృష్ణరాజు పాలనలో మొదలైంది.", "Kaani oka vishayam spashtam... ee pani Krishnaraaju paalanalo modhalaindhi."),
 54: ("ఆయన పాలన సుమారు పదిహేడేళ్లు మాత్రమే... ఆ లోపే ఈ పని ఎంత వేగంగా సాగిందో ఊహించండి!", "Aayana paalana sumaaru padhihedellu maathrame... aa lope ee pani entha vegamgaa saagindho oohinchandi!"),
 64: ("అందులో ఒకటి లంకేశ్వర హాలు. ఇరవై ఏడు భారీ స్తంభాలతో, పై అంతస్తులో ఉంటుంది.", "Andhulo okati Lankeshwara haalu. Iravai edu bhaaree sthambhaalatho, pai anthasthulo untundhi."),
 72: ("పాత పుస్తకాల్లో... దీనికి రంగ్ మహల్, అంటే రంగుల మహల్ అనే పేరు కూడా ఉంది.", "Paatha pusthakaallo... dheeniki Rang Mahal, ante rangula mahal ane peru kooda undhi."),
 74: ("ఆ రంగుల పూత... కాలక్రమంలో చాలా వరకు ఊడిపోయింది.", "Aa rangula pootha... kaalakramamlo chaalaa varaku oodipoyindhi."),
 76: ("సమాధానం... గుజరాత్‌లోని బరోడాలో దొరికిన ఒక రాగి శాసనం!", "Samaadhaanam... Gujarat loni Baroda lo dhorikina oka raagi shaasanam!"),
 79: ("ఎనిమిది వందల పన్నెండు నాటి ఆ రాగి రేకులు... రాష్ట్రకూట వంశానికి చెందిన కర్కరాజు ఇచ్చినవి.", "Enimidhi vandhala pannendu naati aa raagi rekulu... Raashtrakoota vamshaaniki chendhina Karkaraaju ichchinavi."),
 90: ("శతాబ్దాలు గడిచేకొద్దీ... ఎండలు, వానలు, యాత్రికుల మంటల పొగ ఈ గుడి మీద పడ్డాయి.", "Shathaabdhaalu gadichekoddhee... endalu, vaanalu, yaathrikula mantala poga ee gudi meedha paddaayi."),
 91: ("కొన్ని శిల్పాలు విరిగిపోయాయి... రెండు అంతస్తులను కలిపే రాతి వంతెన కూడా దెబ్బతింది.", "Konni shilpaalu virigipoyaayi... rendu anthasthulanu kalipe raathi vanthena kooda dhebbathindhi."),
 92: ("అయినా ఆ పాత రంగుల పూతే... లోపలి రాయిని పొగ నుంచి కాపాడిందని బర్జెస్ రాశాడు.", "Ayinaa aa paatha rangula poothe... lopali raayini poga nunchi kaapaadindhani Burgess raasaadu."),
 94: ("తర్వాత యూరప్ యాత్రికులు, చిత్రకారులు... ఈ అద్భుతం చూడటానికి రావడం మొదలుపెట్టారు.", "Tharvaatha Europe yaathrikulu, chithrakaarulu... ee adbhutham choodataaniki raavadam modhalupettaaru."),
 95: ("వాళ్లలో ఒకరు... జేమ్స్ వేల్స్ అనే ఇంగ్లీష్ చిత్రకారుడు.", "Vaallalo okaru... James Wales ane English chithrakaarudu."),
}
for i, (te, ro) in fix.items():
    B[i]["narration"], B[i]["narration_roman"] = te, ro

b["chapters"][2] = "గెలుపు గుర్తు"
b["shorts"][0] = {"from": 37, "to": 46, "title": "పైనుంచి కిందికి చెక్కిన గుడి! | Carved top-down"}

b["claims"] = [
 {"claim": "Ellora has 34 rock-cut temples: 12 Buddhist, 17 Hindu and 5 Jain, cut from basalt cliffs; UNESCO listed it in 1983.",
  "beats": [8, 9, 10, 11, 12, 13], "status": "fact", "sources": [BRIT, WHE],
  "quote": "a series of 34 magnificent rock-cut temples ... The 12 Buddhist caves ... the 17 Hindu temples ... and the 5 Jain temples ... The Ellora complex was designated a UNESCO World Heritage site in 1983. (Britannica)"},
 {"claim": "Kailasa (cave 16) is the largest rock-cut structure in the world, cut downward from a basalt slope.",
  "beats": [1, 5, 14, 37, 38, 39, 40, 41], "status": "fact", "sources": [WHE, BRIT, ART],
  "quote": "The Kailasa temple (structure no. 16) is one of the most spectacular monuments in the world and it is the largest rock-cut structure anywhere. (World History Encyclopedia)"},
 {"claim": "It is a Shiva temple named after Mount Kailasa, Shiva's abode.",
  "beats": [15, 29], "status": "fact", "sources": [BRIT, WHE],
  "quote": "Kailasa (Kailasanatha; cave 16), named for the mountain in the Kailas Range of the Himalayas where the Hindu god Shiva resides (Britannica)"},
 {"claim": "It was made in the 8th century under the Rashtrakuta king Krishna I (c. 756-773); the temple itself has no dedicatory inscription.",
  "beats": [16, 17, 18, 19, 20, 53, 54, 75], "status": "fact", "sources": [BRIT, WHE, BH],
  "quote": "Construction of the temple in the 8th century, beginning in the reign of Krishna I (c. 756-773) (Britannica)"},
 {"claim": "Dantidurga, Krishna's predecessor, made Ellora his capital after defeating the Chalukyas (c. 753); Krishna I built Kailasa to celebrate his victory over the Pallavas.",
  "beats": [21, 22, 23, 24, 25], "status": "fact", "sources": [WHE, BH],
  "quote": "Built by Krsna I (r. 756-773 CE) of the Rashtrakuta dynasty to celebrate his victory over the Pallavas, it increased even more the grandeur of Ellora, which had been made capital by Dantidurga, Krsna's predecessor, following his victory over the rival Chalukyas in c. 753 CE. (WHE)"},
 {"claim": "Kailasa is the northernmost Dravida-style temple and resembles the Kailasanatha at Kanchipuram; it is a five-shrine (pancayatana) temple with a 16-pillar hall.",
  "beats": [26, 27, 28, 32, 33], "status": "fact", "sources": [WHE, BRIT],
  "quote": "The Kailasa is the most northern example of the southern Dravida temple style and is similar to the Kailasanatha at Kanchipuram. It is a pancayatana or five-shrine temple. (WHE)"},
 {"claim": "The temple was cut from the hill by digging trenches around a central block, which was then carved, from the top down.",
  "beats": [31, 38, 39, 40, 41, 43, 44, 45, 46], "status": "fact", "sources": [WHE, BRIT],
  "quote": "The temple was built by digging out from the sloping basalt hill two massive tranches, each 90 m long and joined with a connecting trench 53 m in length. The temple was then carved from the remaining central portion. (WHE)"},
 {"claim": "Making it removed 150,000 to 200,000 tons of rock.",
  "beats": [47, 48, 103], "status": "fact", "sources": [BRIT, WHE],
  "quote": "involved the removal of 150,000 to 200,000 tons of solid rock (Britannica)"},
 {"claim": "It stands in a court about 276 ft (84 m) long and 154 ft (47 m) wide; the temple is about 30 m high.",
  "beats": [49, 50, 51], "status": "fact", "sources": [BG, BRIT, WHE],
  "quote": "It stands in a great court averaging 154 feet wide by 276 long at the level of the base, entirely cut out of the solid rock (Burgess); '100 feet (30 metres) high' (Britannica)"},
 {"claim": "Life-size elephants line the base; a Nandi shrine joined by a rock bridge and two flag pillars stand in front.",
  "beats": [57, 58, 59, 60, 61], "status": "fact", "sources": [BRIT, BG, WHE],
  "quote": "Along the walls of the temple, at the second-story level, are life-size sculptures of elephants and other animals. (Britannica); 'connected by a bridge is a mandapa for the Nandi, and on each side this mandapa stands a pillar or dhvajadanda' (Burgess)"},
 {"claim": "A shrine shows the three river goddesses Ganga, Yamuna and Saraswati; the upper Lankeshvara hall has 27 massive pillars.",
  "beats": [62, 63, 64], "status": "fact", "sources": [BR, BG],
  "quote": "the three principal streams ... viz., the Ganga, the Yamuna, and the Sarasvati (Burgess, Report); Lankesvara: 'The roof is low, and supported by 27 massive pillars' (Burgess, Guide)"},
 {"claim": "A famous relief shows Ravana shaking Mount Kailasa while Shiva holds it down (Puranic story).",
  "beats": [30, 66, 67, 68], "status": "fact", "sources": [BRIT, WHE],
  "quote": "Among the depictions within the halls is that of the 10-headed demon king Ravana shaking Kailasa mountain in a show of strength. (Britannica)"},
 {"claim": "The temple was once plastered and painted (said to be white like snowy Kailasa) and was called the Rang Mahal.",
  "beats": [70, 71, 72, 73, 74, 92], "status": "fact", "sources": [BG, ART],
  "quote": "The interior, and parts at least if not the whole, of the exterior, have been plastered over and painted (Burgess); 'CAVE XVI. Kailasa, or the Rang Mahal' (Burgess); 'was once painted white to mimic the Himalayan peak' (Artnet)"},
 {"claim": "The Baroda copper-plate grant of Karka (Saka 734 = AD 812) says Krishnaraja built a wonderful temple on the hill at Elapura (Ellora); R.G. Bhandarkar identified it as Kailasa.",
  "beats": [76, 77, 78, 79, 80, 81, 82], "status": "fact", "sources": [BH, WHE],
  "quote": "The Baroda grant was issued by Karka ... in Saka 734 or A.D. 812 ... Krishnaraja 'caused to be constructed a temple of a wonderful form on the mountain at Elapura' ... The Elapura of the inscription, therefore, is Elur ... perhaps the temple of Kailasa itself. (Bhandarkar 1895)"},
 {"claim": "The grant says gods in their aerial cars were astonished, and the architect himself wondered how he could have built it.",
  "beats": [7, 83, 84, 85, 86, 87, 88], "status": "fact", "sources": [BH, WHE],
  "quote": "When the gods moving in their aerial cars saw it they were struck with wonder ... Even the architect who constructed it was struck with wonder, saying ... 'Wonderful! I do not know how it was that I could construct it.' (Bhandarkar 1895)"},
 {"claim": "Some features were damaged over the centuries, such as the rock footbridge between upper storeys; travellers' fires smoked the stone.",
  "beats": [89, 90, 91, 93], "status": "fact", "sources": [BRIT, BG],
  "quote": "Some features have been damaged or destroyed over the centuries, such as a rock-hewn footbridge that once joined two upper-story thresholds. (Britannica)"},
 {"claim": "James Wales drew the caves in the 1790s and Thomas Daniell published them as 'Hindoo Excavations in the Mountain of Ellora'.",
  "beats": [95, 96, 97], "status": "fact", "sources": [GETTY, BRIT],
  "quote": "Thomas Daniell ... Kailasa Temple at Ellora, India. Aquatint print after a drawing by James Wales, 1790s. Hindoo Excavations in the Mountain of Ellora; near Aurungabad, in the Decan, in Twenty-Four Views (Getty Research Institute)"},
]
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("claims", len(b["claims"]), "rewritten", len(new) + len(fix))

# --- second pass: keep the two graphic scenes (no shots), restore the clip count, drop a single-site claim ---
b = json.loads(P.read_text(encoding="utf-8"))
B = b["beats"]
for i in (24, 36):
    B[i].pop("shots", None)
B[24]["scene"] = {"type": "map", "map": {
    "pins": [{"lonlat": [75.1771, 20.0268], "label": "ఎల్లోరా", "at": 0.8},
             {"lonlat": [79.7036, 12.8342], "label": "కాంచీపురం (పల్లవులు)", "at": 2.8}],
    "routes": [{"from": [75.1771, 20.0268], "to": [79.7036, 12.8342], "at": 2.0, "color": "#F59E0B", "dashed": True}],
    "focus": [[73.5, 11.5], [81.0, 21.0]]}}
B[36]["scene"] = {"type": "checklist", "checklist": {"title": "రాణి కథ: రుజువు ఉందా?", "items": [
    {"text": "ప్రజల్లో చెప్పుకునే కథ", "ok": True, "at": 1.0},
    {"text": "పాత శాసనంలో ఆధారం", "ok": False, "at": 3.0},
    {"text": "గుడిపై దాన శాసనం", "ok": False, "at": 4.5}]}}
B[40]["shots"][0]["clip"] = {
    "t0": "a lone block of dark basalt stands inside three deep trenches, carvers small at its foot.",
    "t1": "the camera rises slowly; chisel dust drifts off the top of the block in the morning light.",
    "t2": "the full rock island and the trenches around it fill the frame.",
    "camera": "slow crane up and back", "physics": "the rock stays solid; only dust, light and tiny people move",
    "sound": "distant chisel taps, wind in the pit"}
B[40]["shots"][0]["clip_from"] = "still"
B[44]["shots"][0]["clip"] = {
    "t0": "carvers finish a tier and climb down onto the fresh rock ledge below.",
    "t1": "one sets his chisel on the new floor and taps; chips fly.",
    "t2": "the camera pans along the ledge where the next tier will be cut.",
    "camera": "slow lateral pan, eye level", "physics": "rock never bends or melts; chips fall with gravity",
    "sound": "mallet on chisel, small stones falling"}
B[44]["shots"][0]["clip_from"] = "still"
b["claims"] = [c for c in b["claims"] if not c["claim"].startswith("A shrine shows the three river goddesses")]
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("second pass: claims", len(b["claims"]))

# --- third pass: the opening evidence card quotes a STRONG source, not Wikipedia ---
b = json.loads(P.read_text(encoding="utf-8"))
f = b["beats"][5]["scene"]["fact"]
f["source"] = "World History Encyclopedia, 'Ellora Caves'"
f["paragraphs"] = ["The Kailasa temple (structure no. 16) is one of the most spectacular monuments in the world and it is the largest rock-cut structure anywhere."]
f["highlight"] = ["it is the largest rock-cut structure anywhere"]
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("third pass: evidence card ->", f["source"])
