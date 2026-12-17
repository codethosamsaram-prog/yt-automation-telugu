"""Proof audit of boards/queue/ramappa.json (2026-12-17). Every source below was opened (except UNESCO's own pages,
which return 403 to automated readers: their wording comes from the search index and is marked so)."""
import json
from pathlib import Path

P = Path("boards/queue/ramappa.json")
b = json.loads(P.read_text(encoding="utf-8"))
B = b["beats"]

PIB = "https://pib.gov.in/PressReleasePage.aspx?PRID=1738864"
II = "https://www.incredibleindia.gov.in/en/telangana/warangal/ramappa-temple"
LHI = "https://livehistoryindia.com/story/monuments/ramappa-temple-legacy-of-the-kakatiyas"
TT = "https://telanganatoday.com/floating-bricks-sandbox-technology-bag-unesco-tag-for-ramappa-temple"
DH = "https://www.deccanherald.com/india/800-year-old-warangal-temple-2459198"
UN = "https://whc.unesco.org/document/172292"
KU = "https://kakatiya.ac.in/about-warangal"
WS = "https://en.wikisource.org/wiki/Historic_Landmarks_of_the_Deccan/Chapter_4"
BBC = "https://www.bbc.com/news/world-asia-india-58255574"
NR = "https://archive.org/details/nrttaratnavaliofjayasenapatiraghavanv.universityofmadras"
IH = "https://indian-heritage.org/snippets/dance/andhranatyam_perini.html"

# lines that stated things no source proves -> rewritten (narration, narration_roman)
fix = {
    8: ("వరంగల్ నగరానికి దగ్గర్లో... పచ్చని కొండలు, పొలాల మధ్య ప్రశాంతంగా ఉంటుంది.", "Warangal nagaraaniki daggarlo... pachchani kondalu, polaala madhya prashaanthamgaa untundhi."),
    19: ("పక్కనే ఉన్న పెద్ద చెరువు కూడా కాకతీయుల కాలంలోనే తవ్వారు... అదే ఈనాటి రామప్ప చెరువు.",
         "Pakkane unna pedda cheruvu kooda Kaakatheeyula kaalamlone thavvaaru... adhe eenaati Raamappa cheruvu."),
    25: ("కానీ ఇక్కడ ఒక ట్విస్ట్ ఉంది... గుడి కట్టించింది సేనాని రుద్రుడని శాసనం చెబుతోంది.",
         "Kaani ikkada oka twist undi... gudi kattinchindhi senaani Rudrudani shaasanam chebuthondhi."),
    26: ("మరి రామప్ప పేరు ఎక్కడిది? అది తరతరాలుగా ప్రజల్లో వస్తున్న కథ అంటారు.",
         "Mari Raamappa peru ekkadidhi? Adhi tharatharaalugaa prajallo vasthunna katha antaaru."),
    36: ("ద్వారపాలకుల రాతి మీద... ముఖం కనిపించేంత మెరుపు ఉందని చెబుతారు.",
         "Dwaarapaalakula raathi meedha... mukham kanipinchentha merupu undani chebuthaaru."),
    40: ("శతాబ్దాల తర్వాత... డాక్టర్ నటరాజ రామకృష్ణ ఈ శిల్పాలను చూసి, పేరిణిని మళ్లీ బతికించారని అంటారు.",
         "Shathaabdhaala tharvaatha... Doctor Nataraaja Raamakrishna ee shilpaalanu choosi, Perinini malli bathikinchaarani antaaru."),
    41: ("గుడికి ఎదురుగా ఉన్న మండపంలో... పెద్ద నంది కూర్చుని ఉంది.",
         "Gudiki edhurugaa unna mandapamlo... pedda Nandhi koorchuni undhi."),
    47: ("ఆ గోతి లోతు ఎంతో... ఎనిమిది వందల ఏళ్ల తర్వాత ఇప్పటికీ ఖచ్చితంగా ఎవరికీ తెలియదు.",
         "Aa gothi lothu entho... enimidhi vandala ella tharvaatha ippatikee khachchithamgaa evarikee theliyadhu."),
    59: ("బంకమట్టిలో తేలికైన పదార్థాలు కలిపి... ఈ ఇటుకలు చేశారని నిపుణులు చెబుతారు.",
         "Bankamattilo thelikaina padhaarthaalu kalipi... ee itukalu chesaarani nipunulu chebuthaaru."),
    60: ("బట్టీలో కాల్చినప్పుడు ఆ పదార్థాలు కాలిపోయి... ఇటుక లోపల చిన్న చిన్న రంధ్రాలు మిగిలాయని అంటారు.",
         "Batteelo kaalchinappudu aa padhaarthaalu kaalipoyi... ituka lopala chinna chinna randhraalu migilaayani antaaru."),
    63: ("అందుకే అవి మామూలు ఇటుకల కంటే... చాలా తేలిక అని నిపుణులు చెబుతారు.",
         "Andhuke avi maamoolu itukala kante... chaalaa thelika ani nipunulu chebuthaaru."),
    66: ("కాకతీయ వారసత్వ ట్రస్ట్ ప్రొఫెసర్ పాండురంగారావు ప్రకారం... వాటి సాంద్రత దాదాపు జీరో పాయింట్ నైన్. నీటిది వన్.",
         "Kaakatheeya vaarasathva trust professor Paandurangaa Rao prakaaram... vaati saandratha daadaapu zero point nine. Neetidhi one."),
    71: ("తర్వాత ఢిల్లీ సుల్తానుల సైన్యాలు... ఓరుగల్లు మీద మళ్లీ మళ్లీ దండెత్తాయి.",
         "Tharvaatha Delhi Sulthaanula sainyaalu... Orugallu meedha malli malli dandetthaayi."),
    75: ("ఎనిమిది వందల ఏళ్ల ఎండలు, వానలు, యుద్ధాలు, దండయాత్రలు... అన్నింటినీ ఈ గుడి తట్టుకుని నిలబడింది.",
         "Enimidi vandala ella endalu, vaanalu, yuddhaalu, dandayaathralu... annintinee ee gudi thattukuni nilabadindhi."),
    76: ("ఆ ఇసుక పునాది, తేలే గోపురమే... గుడిని నిలబెట్టాయని నిపుణులు అంటారు.",
         "Aa isuka punaadhi, thele gopurame... gudini nilabettaayani nipunulu antaaru."),
    79: ("ఎన్నో ఏళ్లుగా... పాండురంగారావు లాంటి నిపుణులు ఈ గుడి గుర్తింపు కోసం పట్టువదలకుండా పోరాడారు.",
         "Enno ellugaa... Paandurangaa Rao laanti nipunulu ee gudi gurthimpu kosam pattuvadhalakundaa poraadaaru."),
    80: ("ఆ తేలే ఇటుకల్ని... రెండు వేల పందొమ్మిదిలో గుడిని చూడటానికి వచ్చిన UNESCO అధికారులకు కూడా చూపించారు.",
         "Aa thele itukalni... rendu vela pandhommidhilo gudini choodataaniki vachchina UNESCO adhikaarulaku kooda choopinchaaru."),
    82: ("కోవిడ్ వల్ల... ఆ రోజు UNESCO సమావేశం ఆన్‌లైన్‌లో జరిగింది. మన వాళ్లంతా ఊపిరి బిగబట్టి చూశారు.", "Covid valla... aa roju UNESCO samaavesham online lo jarigindhi. Mana vaallanthaa oopiri bigabatti choosaaru."),
    85: ("ఇది భారతదేశంలో... ముప్పై తొమ్మిదో ప్రపంచ వారసత్వ ప్రదేశం!", "Idhi Bhaaratha dheshamlo... muppai thommidho prapancha vaarasathva pradhesham!"),
}
for i, (te, ro) in fix.items():
    B[i]["narration"], B[i]["narration_roman"] = te, ro

UNQ = "(UNESCO blocks automated readers; wording from the search index of this document) "
b["claims"] = [
    {"claim": "The tower (vimana) is built of lightweight porous 'floating bricks' that reduce the load on the roof structures.",
     "beats": [6, 57, 58, 61, 62, 65, 67, 68, 89], "status": "fact", "sources": [II, TT],
     "quote": "This tower is made of lightweight porous bricks known as 'floating bricks', which help alleviate the load on the roof structures. (Incredible India, Govt of India)"},
    {"claim": "Prof M. Panduranga Rao says the bricks' density is about 0.9 g/cc against water's 1 g/cc, so they float.",
     "beats": [0, 64, 66, 80, 88], "status": "fact", "sources": [TT, II],
     "quote": "The lightweight or floating bricks' density is 0.9 gms/cc whereas the density of water is 1 gm/cc. Those bricks are lighter than water. Hence, they float on water. (Telangana Today)"},
    {"claim": "Experts say light materials mixed into the clay burnt away in the kiln, leaving pores that make the bricks very light.",
     "beats": [59, 60, 63], "status": "legend", "sources": [II, TT],
     "quote": "lightweight porous bricks known as 'floating bricks' (Incredible India). The exact recipe is not proved by a published test, so the video says 'experts say'."},
    {"claim": "The temple stands on a 'sandbox' foundation: a pit filled with a sand mixture instead of resting on hard rock, a Kakatiya technique.",
     "beats": [44, 45, 46, 48, 49, 50, 51], "status": "fact", "sources": [UN, DH, TT],
     "quote": UNQ + "the Rudreshwara (Ramappa) Temple sits on a bordered and compacted sand bed (sand box). Deccan Herald: 'Engineers expressed astonishment over the technique the Kakatiyas used, now termed Sand Box Technology.'"},
    {"claim": "The sand-box foundation and light tower helped the temple resist earthquakes.",
     "beats": [52, 53, 54, 69, 76], "status": "fact", "sources": [UN, TT, DH],
     "quote": UNQ + "construction of foundation of a lofty temple making it an earthquake resistant structure. Telangana Today: 'The sandbox technology and floating bricks, which are the unique features of the temple, helped get the UNESCO tag.'"},
    {"claim": "The Rudreswara temple was built in 1213 AD by Recharla Rudra, a general of Kakatiya king Ganapati Deva.",
     "beats": [1, 3, 9, 10, 12, 13, 14, 15, 16, 17, 25, 56], "status": "fact", "sources": [PIB, LHI, II],
     "quote": "The Rudreswara temple was constructed in 1213 AD during the reign of the Kakatiya Empire by RecharlaRudra, a general of Kakatiya king Ganapati Deva. (PIB, Ministry of Culture)"},
    {"claim": "The temple is named after its sculptor Ramappa, who worked on it for 40 years; rare because temples are usually named after the deity.",
     "beats": [18, 22, 24, 30], "status": "fact", "sources": [PIB, II, LHI],
     "quote": "It is also knownas the Ramappa temple, after the sculptor who executed the work in the temple for 40 years. (PIB)"},
    {"claim": "Who Ramappa was is known only from tradition; the 1213 inscription credits the general Rudra.",
     "beats": [23, 26, 27, 29], "status": "legend", "sources": [PIB, LHI],
     "quote": "An inscription on the shrine dates it to 1213 CE and attributes its construction to Recharla Rudra, a general under Ganapathi Deva. (Live History India)"},
    {"claim": "Beside the temple is Ramappa Cheruvu, a reservoir built during the Kakatiya reign.",
     "beats": [19, 20], "status": "fact", "sources": [II, LHI],
     "quote": "near the banks of the Ramappa Cheruvu, a reservoir constructed during the Kakatiyan reign (Incredible India)"},
    {"claim": "The temple is at Palampet, Mulugu district, near Warangal in Telangana.",
     "beats": [7, 8], "status": "fact", "sources": [PIB, LHI],
     "quote": "Rudreswara Temple, (also known as the Ramappa Temple) at Palampet, Mulugu district, near Warangal in the state of Telangana (PIB)"},
    {"claim": "Its sculptures and bracket figures show the dances and culture of the Kakatiya period.",
     "beats": [31, 32, 33, 37], "status": "fact", "sources": [II, NR, LHI],
     "quote": "The sculptures within the temple, showcasing regional dance customs and Kakatiyan culture, are of exceptional artistic quality. (Incredible India)"},
    {"claim": "Jaya (Jayapa) Senapati, a general of King Ganapati, wrote the dance text Nrttaratnavali (AD 1253-4), which describes the Perani dance.",
     "beats": [38, 39], "status": "fact", "sources": [NR, IH],
     "quote": "the Senapati and Gaja-sadhanika of Maharaja Ganapatideva ... the year in which he wrote the Nrttaratnavali, -Kali 4355, cyclic year Ananda, i.e. A.D. 1253-4. (V. Raghavan, ed., 1965)"},
    {"claim": "Dr Nataraja Ramakrishna revived the Perini dance by studying the Ramappa sculptures and Jayapa's text.",
     "beats": [40, 43], "status": "legend", "sources": [BBC, LHI, IH],
     "quote": "Its sculptures celebrate dance and they are believed to have inspired a famed male dance teacher at the time to revive a warrior dance performed by men. (BBC)"},
    {"claim": "Delhi Sultanate armies attacked Warangal; Ulugh Khan took Prataparudra prisoner and Kakatiya rule ended in 1323.",
     "beats": [71, 72, 73], "status": "fact", "sources": [KU, WS],
     "quote": "Prataparudra repulsed Allauddin Khilji's swarming armies six times but was finally taken as a prisoner, through the betrayal by Ulugh Khan (Kakatiya University); Kakatiyas ruled 'between 1150 AD and 1323 AD'."},
    {"claim": "UNESCO inscribed the temple as a World Heritage Site on 25 July 2021 at the 44th session, India's 39th.",
     "beats": [83, 84, 85, 82], "status": "fact", "sources": [PIB, TT],
     "quote": "India gets its 39th World Heritage Site ... The decision was taken at the 44th session of the World Heritage Committee of UNESCO today. Posted On: 25 JUL 2021 (PIB)"},
    {"claim": "The story that Marco Polo praised this temple has no proof: he praised Queen Rudrama Devi's rule; the 'brightest star' line is from an unnamed traveller.",
     "beats": [86, 87], "status": "debunked", "sources": [KU, PIB],
     "quote": "Marco Polo, who visited South India during the reign of Queen Rudrama Devi (1269-89) paid rich tributes to her administration (Kakatiya University); PIB: 'one such traveler had remarked that the temple was the brightest star'."},
]
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("claims", len(b["claims"]), "lines fixed", len(fix))
