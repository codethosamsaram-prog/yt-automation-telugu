"""Proof audit of boards/queue/konark.json (2026-12-17). Every source below was opened and the quotes copied from it."""
import json
from pathlib import Path

P = Path("boards/queue/konark.json")
b = json.loads(P.read_text(encoding="utf-8"))
B = b["beats"]
BRIT = "https://www.britannica.com/place/Surya-Deula"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12203308/"      # Bahinipati et al. 2025, F1000Research critical review
BEH = "https://archive.org/details/konarkblackpagod00behe"      # K.S. Behera, Konark: the Black Pagoda (Publications Division)
RBI = "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=42782"
BS = "https://www.business-standard.com/article/economy-policy/this-is-how-the-new-rs-10-note-looks-like-118010500728_1.html"
PIO = "https://www.dailypioneer.com/2014/india/wrong-information-on-konark--legend-in-cbse-book-flayed.html"

fix = {
 7: ("వందేళ్లకు పైగా ఈ గుడి లోపలి హాలు... పూర్తిగా ఇసుకతో నిండి ఉంది!", "Vandhellaku paigaa ee gudi lopali haalu... poorthigaa isukatho nindi undhi!"),
 27: ("పన్నెండు జతలు అంటే... పన్నెండు నెలలని కొందరు, ఇరవై నాలుగు పక్షాలని కొందరు చెబుతారు.",
      "Pannendu jathalu ante... pannendu nelalani kondharu, iravai naalugu pakshaalani kondharu chebuthaaru."),
 28: ("ఒక్కో చక్రం దాదాపు తొమ్మిదిన్నర అడుగుల ఎత్తు... ఒక మనిషి కంటే చాలా పెద్దది!",
      "Okko chakram dhaadhaapu thommidhinnara adugula ettu... oka manishi kante chaalaa peddhadhi!"),
 39: ("ఈ గుడిని ఖోండలైట్, క్లోరైట్ లాంటి... ఒడిశా రాళ్లతో కట్టారు.", "Ee gudini Khondalite, Chlorite laanti... Odisha raallatho kattaaru."),
 40: ("గుడి తూర్పు వైపు తిరిగి ఉంటుంది... ఉదయించే సూర్యుడి కిరణాలు ముందుగా గుడి మీద పడేలా కట్టారని అంటారు.",
      "Gudi thoorpu vaipu thirigi untundhi... udhayinche Suryudi kiranaalu mundhugaa gudi meedha padelaa kattaarani antaaru."),
 41: ("మెట్ల దగ్గర రెండు గజసింహాలు... ఏనుగును అణచేస్తున్న పెద్ద సింహాలు.", "Metla dhaggara rendu Gajasimhaalu... enugunu anachesthunna pedda simhaalu."),
 55: ("ఈ కథ మొదటిసారి రాతలో కనిపించింది... పద్దెనిమిది వందల డెబ్బై ఆరులో, ఒక ఒడియా పుస్తకంలో.",
      "Ee katha modhatisaari raathalo kanipinchindhi... paddhenimidhi vandala debbai aarulo, oka Odia pusthakamlo."),
 56: ("రెండు వేల పద్నాలుగులో ఒక పాఠ్య పుస్తకం ధర్మపదుడి వయసు మార్చి రాస్తే... ఒడిశాలో విమర్శలు వచ్చాయి.",
      "Rendu vela padhnaalugulo oka paatya pusthakam Dharmapadhudi vayasu maarchi raasthe... Odisha lo vimarshalu vachchaayi."),
 57: ("అంటే ఇది చరిత్ర కాదు... ప్రజల గుండెల్లో బతుకుతున్న కథ.", "Ante idhi charithra kaadhu... prajala gundello bathukuthunna katha."),
 59: ("పాత కాలంలోనే యూరప్ నావికులు... దీన్ని బ్లాక్ పగోడా అని పిలిచారు.", "Paatha kaalamlone Europe naavikulu... dheenni Black Pagoda ani pilichaaru."),
 64: ("చివరికి మొఘల్ కాలంలో ఒక ఓడ సిబ్బంది ఆ రాయిని ఎత్తుకెళ్లారట... అప్పుడే గుడి పాడైందని కథ.",
      "Chivariki Mughal kaalamlo oka oda sibbandhi aa raayini etthukellaarata... appude gudi paadaindhani katha."),
 70: ("ఒకప్పుడు ఈ గుడి ప్రధాన శిఖరం... దాదాపు రెండు వందల ఇరవై ఏడు అడుగులు ఉండేదని అంచనా.",
      "Okappudu ee gudi pradhaana shikharam... dhaadhaapu rendu vandala iravai edu adugulu undedhani anchanaa."),
 75: ("పదిహేను వందల అరవై ఎనిమిదిలో కాలాపహాడ్ ఒడిశా మీద దాడి చేశాడు... ఈ గుడినీ పాడు చేశాడని కొందరు చెబుతారు. కానీ దానికి గట్టి రుజువు లేదు.",
      "Padhihenu vandala aravai enimidhilo Kaalaapahaad Odisha meedha dhaadi chesaadu... ee gudinee paadu chesaadani kondharu chebuthaaru. Kaani dhaaniki gatti rujuvu ledhu."),
 83: ("బిషన్ స్వరూప్ అనే ఇంజనీర్ ఆధ్వర్యంలో... ఆ పని మొదలైంది.", "Bishan Swaroop ane engineer aadhvaryamlo... aa pani modhalaindhi."),
 84: ("పంతొమ్మిది వందల మూడులో... బెంగాల్ ప్రభుత్వం ఆదేశం ఇచ్చింది.", "Panthommidhi vandala moodulo... Bengal prabhuthvam aadhesham ichchindhi."),
 89: ("రెండు వేల ఇరవై రెండులో... ఆ ఇసుకను బయటికి తీసే ప్రాజెక్ట్ మొదలుపెట్టారు.", "Rendu vela iravai rendulo... aa isukanu bayatiki theese project modhalupettaaru."),
 90: ("లోపలి రాతి గోడలు దెబ్బ తినకుండా... ఆ పని చాలా జాగ్రత్తగా జరుగుతోంది.", "Lopali raathi godalu dhebba thinakundaa... aa pani chaalaa jaagratthagaa jaruguthondhi."),
 91: ("ఆ పని ఇప్పటికీ... నెమ్మదిగా సాగుతూనే ఉంది.", "Aa pani ippatikee... nemmadhigaa saaguthoone undhi."),
 96: ("ఒడిశా నుంచి ఢిల్లీ దాకా... ఈ చక్రం మన దేశానికి ఒక గుర్తుగా మారింది.", "Odisha nunchi Delhi dhaakaa... ee chakram mana dheshaaniki oka gurthugaa maarindhi."),
}
for i, (te, ro) in fix.items():
    B[i]["narration"], B[i]["narration_roman"] = te, ro

b["claims"] = [
 {"claim": "The Sun Temple was built in the 13th century by Narasimha I (reigned 1238-1264) of the Eastern Ganga dynasty, around 1250.",
  "beats": [10, 11, 12, 13, 14, 21, 99], "status": "fact", "sources": [BRIT, PMC],
  "quote": "Textual evidence indicates that Narasimha I (who reigned between 1238 and 1264) of the Eastern Ganga dynasty built the temple in 1250. (Britannica)"},
 {"claim": "The temple is the Sun god's chariot: 12 pairs of large wheels (24) and seven horses; only one horse is well preserved.",
  "beats": [8, 22, 23, 24, 25, 26, 29, 30], "status": "fact", "sources": [BRIT, BEH],
  "quote": "Decorating the exterior of the joined shrine and entrance hall are 12 pairs of large wheels ... The statues of seven galloping horses used to draw the chariot, but now only one horse remains well preserved. (Britannica)"},
 {"claim": "Each wheel is about 2.9 m (9.5 ft) across.",
  "beats": [28], "status": "fact", "sources": [BEH, BRIT],
  "quote": "The common platform for the deula and Jagamohana is decorated with twenty four wheels (2.9m in diameters) and seven horses (Behera)"},
 {"claim": "The 24 wheels are read as the fortnights/months of the year; each has eight major spokes for the eight divisions (3 hours each) of the day.",
  "beats": [27, 32, 33, 34, 36], "status": "fact", "sources": [BEH, PMC],
  "quote": "The twenty four wheels symbolise the twenty four fortnights of the year. Each wheel contains eight major spokes, symbolic of eight divisions of the day. (Behera)"},
 {"claim": "The wheel works as a vertical sundial that can tell the time of day from its shadow.",
  "beats": [31, 35, 37, 99], "status": "fact", "sources": [PMC, BEH],
  "quote": "The KT's wheel functions as a vertical sundial, meticulously designed to align with the exact latitude of Konark ... This design allows for the accurate determination of time throughout the day (PMC review)"},
 {"claim": "It is built of khondalite and chlorite stone; a separate dance hall stands in front.",
  "beats": [39, 42], "status": "fact", "sources": [BEH, PMC, BRIT],
  "quote": "The principal building stones are the khondalite ... The ultra-basic rocks, commonly known as chlorite (Behera); 'in front of this, and separate from it, is a pillared dance hall' (Britannica)"},
 {"claim": "Samba Purana legend: Krishna's son Samba, cursed with leprosy, was cured by the Sun god; historians place Samba's first Sun temple at Multan; 'Konark' = Kona (corner) + Arka (Sun).",
  "beats": [15, 16, 17, 18, 19, 20], "status": "legend", "sources": [BEH, PMC],
  "quote": "The traditional story regarding the erection of the first Sun temple at Mitravana is recorded in the Samba Purana ... the site of the first Sun temple was Mulastha or modern Multan in Punjab ... 'Arka' denotes Surya and 'Kona' means corner. (Behera)"},
 {"claim": "Dharmapada legend: chief craftsman Bishu Maharana's 12-year-old son placed the last stone and jumped into the sea to save 1,200 craftsmen; first written down in 1876.",
  "beats": [43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57], "status": "legend", "sources": [PMC, PIO],
  "quote": "Dharmapada immediately climbed to the top of the sanctum and jumped into the sea, sacrificing his life to save the 1,200 craftsmen ... This folktale, initially documented in 1876 A. D in 'Dhagamala' by Kapileshwar Vidyabhushan (PMC review)"},
 {"claim": "The temple is also known as the Black Pagoda.",
  "beats": [3, 59, 60], "status": "fact", "sources": [BRIT, BEH],
  "quote": "Also known as: Black Pagoda, Surya Deul, Surya Deula (Britannica); book title 'Konark: The Black Pagoda' (Behera)"},
 {"claim": "Legend: a huge lodestone on top pulled ships and spoiled compasses, until a ship's crew in Mughal times carried it off.",
  "beats": [0, 1, 2, 61, 62, 63, 64], "status": "legend", "sources": [BEH, PMC],
  "quote": "In 1825, Andrew Stirling mentioned, 'The natives of the neighbouring villages have a strange fable ... loadstone, of immense size, was formerly lodged' ... in the Mugal time, the crew of a ship ... carried off the loadstone. (Behera)"},
 {"claim": "There is no evidence that a magnet at Konark pulled ships; it is a fable that has never been verified.",
  "beats": [4, 65, 66, 67, 68, 97, 98], "status": "debunked", "sources": [BEH, PMC],
  "quote": "Stirling: 'a strange fable' (Behera); the PMC review lists metallurgical analysis as still needed to 'verify claims like the use of magnets in temple construction'."},
 {"claim": "The main tower was about 227 ft tall; in 1837 only one fragment stood, and a gale brought the last of it down in October 1848.",
  "beats": [69, 70, 71, 77, 79, 80], "status": "fact", "sources": [BEH, BRIT, PMC],
  "quote": "its remaining fragment was brought down by a strong gale in October, 1848 (Behera); 'reached a height of some 227 feet (69 m) ... it collapsed by the 19th century' (Britannica)"},
 {"claim": "The surviving porch (Jagamohana) is about 39 m (128 ft) high.",
  "beats": [72, 81], "status": "fact", "sources": [BEH, BRIT],
  "quote": "The total height of the jagamohana minus the release is about 39 meters. (Behera)"},
 {"claim": "Abul Fazl's Ain-i-Akbari (16th century) wrote about the temple.",
  "beats": [73], "status": "fact", "sources": [PMC, BEH],
  "quote": "Abu'l Fazl commented in Ain-i-Akbari, suggesting that the king allocated the revenue of twelve years of the kingdom for the completion of the construction of KT (PMC review)"},
 {"claim": "Kalapahar raided Odisha in 1568; that he ruined Konark is only a tradition without reliable evidence; some think the tower was weak or never finished.",
  "beats": [74, 75, 76, 78], "status": "legend", "sources": [BEH, PMC],
  "quote": "there is no reliable evidence to show that Kalapahar was responsible for the ruin of the temple. Kalapahar no doubt attacked Orissa in 1568 (Behera)"},
 {"claim": "In 1903 the Jagamohana was filled with sand and its entrances closed on the Bengal government's order to stop it collapsing; engineer Bishan Swarup ran the work.",
  "beats": [7, 82, 83, 84, 85, 86, 87], "status": "fact", "sources": [BEH, PMC, BRIT],
  "quote": "filled with sand in 1903 by the order of J.A. Baurdillon, then Lieutenant governor of Bengal (Behera; the PMC review names Sir John Woodburn, so the video names neither) ... Bishan Swarup, Executive Engineer in charge of conservation work"},
 {"claim": "A project to remove the sand and restore the entrance hall began in 2022.",
  "beats": [88, 89, 90, 91, 92, 93], "status": "fact", "sources": [BRIT, BEH],
  "quote": "a project to remove the sand and restore the entrance hall was initiated in 2022 (Britannica); Behera: 'the Archaeological Survey of India is seriously considering to remove the sand filling'"},
 {"claim": "UNESCO made the Sun Temple a World Heritage Site in 1984.",
  "beats": [94], "status": "fact", "sources": [BRIT, PMC],
  "quote": "The Sun Temple was designated a UNESCO World Heritage Site in 1984 (Britannica)"},
 {"claim": "The ₹10 banknote (Mahatma Gandhi New Series) shows the Sun Temple, Konark on its reverse.",
  "beats": [95], "status": "fact", "sources": [RBI, BS],
  "quote": "The new denomination has motif of Sun Temple, Konark on the reverse, depicting the country's cultural heritage. (RBI press release, Jan 2018)"},
]
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("claims", len(b["claims"]), "lines fixed", len(fix))
