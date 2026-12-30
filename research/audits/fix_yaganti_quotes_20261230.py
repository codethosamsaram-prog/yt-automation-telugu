"""Yaganti: repair the 12 quotes the checked merge refused on 2026-12-30.

Why: nandyal.ap.gov.in now serves an expired certificate (unreadable for every checker; its Wayback copy is blocked here)
and newindianexpress.com answers 403. So every quote and screen card that stood only on those pages moves to sources
that were opened in this run and are read by research/quote_check.py:
- the Nandyal District Hand Book of Statistics, the exact Nandyal file inside the archive.org item (the old link to the
  whole item made the checker read the Anakapalli handbook): Yaganti 11 km / 58 km, the deity, the Nandi 15 x 10 x 8,
  Belum caves 1982 / 3229 m / second largest;
- Deccan Chronicle, 15 May 2025: Belum first recorded by Foote in 1884, mapped in the 1980s (beat 31 now says
  that instead of 'nobody knew before 1982');
- "Veerabrahmendra: the Precursor of Kalki" (archive.org): Kalagnanam on palm leaves, Banaganapalle, Achchamma;
- Deccan Chronicle, 29 Jan 2021: the three-member team that said the beam did not break from blasting.
The 74 km figure stood only on the unreadable page, so beats 65-67 no longer compare two distances; they say what the
handbook line does not give (who measured, how). No beat added or removed, no clip shot touched.
Run once: python3.13 research/audits/fix_yaganti_quotes_20261230.py
"""
import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "boards" / "queue" / "yaganti.json"
HB = "https://archive.org/download/district-handbook-of-statistics/ap-district-handbook-of-statistics/nandyal-2022040474_djvu.txt"
OLD_HB = "https://archive.org/details/district-handbook-of-statistics"
GOV = ("https://nandyal.ap.gov.in/places-of-interest", "https://nandyal.ap.gov.in/temple-tourism/")
NIE = ("https://www.newindianexpress.com/states/andhra-pradesh/2021/Jan/27/cracks-appear-on-stone-pillar-beam-of-"
       "yaganti-umamaheswara-swamy-templein-kurnool-district-2255557.html")
VB = "https://archive.org/stream/Sanari-visweswara-swamy-Kalagnam/Veerabrahmendra-the-Precursor-of-Kalki%20%281%29_djvu.txt"
DC = "https://www.deccanchronicle.com/nation/in-other-news/290121/mining-blasts-did-not-damage-yaganti-temple-says-report.html"
HINDU_BP = ("https://www.thehindu.com/news/national/andhra-pradesh/janardhan-reddy-performs-bhumi-puja-for-508-crore-"
            "pilgrim-facilities-at-yaganti-temple/article70853762.ece")
BELUM_DC = ("https://www.deccanchronicle.com/southern-states/andhra-pradesh/belum-caves-indias-second-longest-caves-"
            "attract-thousands-1879122")
HINDU = "https://www.thehindu.com/news/national/andhra-pradesh/yaganti-temple-mandapam-beam-breaks/article33670664.ece"

b = json.loads(P.read_text(encoding="utf-8"))
B, C = b["beats"], b["claims"]


def say(n, te, ro):
    B[n]["narration"], B[n]["narration_roman"] = te, ro


say(30, "మూడు వేల రెండు వందల ఇరవై తొమ్మిది మీటర్ల పొడవు. ఇండియాలో రెండో పెద్ద సహజ గుహలు అని జిల్లా హ్యాండ్‌బుక్ చెప్తుంది.",
    "Moodu vela rendu vandhala iravai thommidhi meetarla podavu. Indialo rendo peddha sahaja guhalu ani jillaa handbook chepthundhi.")
say(31, "వింత ఏంటంటే... ఈ గుహల్ని పూర్తిగా తిరిగి, మ్యాప్ గీసింది పంతొమ్మిది వందల ఎనభైలలోనే!",
    "Vintha entante... ee guhalni poorthigaa thirigi, map geesindhi panthommidhi vandhala enabhailalone!")
say(48, "కాలజ్ఞానం రాసిన స్వామి, ఇక్కడే తిరిగారు! ఆయన జీవిత కథ పుస్తకం చెప్తోంది ఇదే.",
    "Kaalagnaanam raasina swaami, ikkade thirigaaru! Aayana jeevitha katha pusthakam chepthondhi idhe.")
B[48]["scene"]["fact"] = {
    "title": "Veerabrahmendra: the Precursor of Kalki (book, archive.org)", "source": VB, "headline": "KALAGNANAM",
    "paragraphs": ["He was the author of a book called “Kalagyanam’, which was written on the leaves of a palm tree.",
                   "Finally he reached a village named “Banagana Palle’."],
    "highlight": ["He was the author of a book called “Kalagyanam’, which was written on the leaves of a palm tree."]}
say(61, "యాగంటి నంది సైజ్ ఎంత? జిల్లా గవర్నమెంట్ పుస్తకంలో, ఒక్క లైన్‌లో కొలతలు ఉన్నాయి.",
    "Yaaganti Nandi size entha? Jillaa Government pusthakamlo, okka line lo kolathalu unnaayi.")
B[61]["scene"]["fact"] = {
    "title": "Hand Book of Statistics, Nandyal District (Chief Planning Officer)", "source": HB, "headline": "THE HUGE NANDI",
    "paragraphs": ["The presiding deity is Uma Maheswara Swamy popularly known as Yaganti Swamy. This deity is in the form of "
                   "Statue and its tower posses beautiful sculptures.",
                   "The most striking scenic at this temple is huge Nandi of size of 15’ X 10’ X 8’."],
    "highlight": ["The most striking scenic at this temple is huge Nandi of size of 15’ X 10’ X 8’."]}
say(64, "ఈ లైన్, నంద్యాల జిల్లా స్టాటిస్టిక్స్ హ్యాండ్‌బుక్‌లోది. ప్లానింగ్ ఆఫీస్ పుస్తకం.",
    "Ee line, Nandhyaala jillaa statistics handbook lodhi. Planning office pusthakam.")
say(65, "ఇంకో చిన్న విషయం. ఇదే పేరా, నంద్యాల నుంచి యాభై ఎనిమిది కిలోమీటర్లు అంటుంది.",
    "Inko chinna vishayam. Idhe paraa, Nandhyaala nunchi yaabhai enimidhi kilometerlu antundhi.")
s = B[65]["shots"][0]["still"]
s["subject"] = "one printed page with a single paragraph, one number circled in red pencil"
s["moment"] = "a travel line in a government book"
say(66, "అంటే ఇది ఊరికి దారి చెప్పే పేరా. సైజ్ ఉంది, కొలిచిన వాళ్ల పేరు లేదు.",
    "Ante idhi ooriki dhaari cheppe paraa. Size undhi, kolichina vaalla peru ledhu.")
B[66]["scene"] = {"type": "checklist", "checklist": {"title": "WHAT THE LINE GIVES", "items": [
    {"text": "సైజ్: పదిహేను, పది, ఎనిమిది అడుగులు", "ok": True, "at": 3.5},
    {"text": "కొలిచిన వాళ్ల పేరు", "ok": False, "at": 5.2}]}}
say(67, "ఎలా కొలిచారో, ఏ టేప్‌తో కొలిచారో... ఆ పేరాలో ఒక్క మాట లేదు.",
    "Elaa kolichaaro, e tape tho kolichaaro... aa paraalo okka maata ledhu.")
s = B[67]["shots"][0]["still"]
s["subject"] = "a loose cloth measuring tape lying across an old printed page, no numbers readable"
s["moment"] = "a measurement with no method written down"
say(99, "ఇక్కడే ఇంకో ట్విస్ట్. కొన్ని రోజుల్లోనే, ఇంకో రిపోర్ట్ వేరే మాట చెప్పింది.",
    "Ikkade inko twist. Konni rojullone, inko report vere maata cheppindhi.")
say(100, "దూలం విరిగింది బ్లాస్టింగ్ వల్ల కాదని, ఒక టీమ్ తేల్చిందని డెక్కన్ క్రానికల్ రాసింది.",
    "Dhoolam virigindhi blasting valla kaadhani, oka team thelchindhani Deccan Chronicle raasindhi.")
B[100]["scene"]["fact"] = {
    "title": "Mining blasts did not damage Yaganti temple, says report", "source": DC, "headline": "TWO VERSIONS",
    "paragraphs": ["A team formed by Superintendent of Police Dr. Kaginelli Fakkeerappa to go into the damage at Yaganti temple "
                   "concluded that it was not due to mining blasts carried out in the area.",
                   "Members of the team were neither technically qualified to certify nor can absolve themselves of the "
                   "responsibility, said a conservation activist."],
    "highlight": ["A team formed by Superintendent of Police Dr. Kaginelli Fakkeerappa to go into the damage at Yaganti temple "
                  "concluded that it was not due to mining blasts carried out in the area."],
    "style": "news", "outlet": "Deccan Chronicle", "date": "29 Jan 2021"}
say(101, "ఒకే దూలం, రెండు రిపోర్ట్‌లు, రెండు మాటలు.", "Oke dhoolam, rendu reportlu, rendu maatalu.")
say(102, "ఆ టీమ్ ప్రకారం, రాయి వాతావరణానికి అరిగి పగలొచ్చు. ఆ రిపోర్ట్ మీదా డౌట్లు వచ్చాయి.",
    "Aa team prakaaram, raayi vaathaavaranaaniki arigi pagalocchu. Aa report meedhaa doubtlu vachhaayi.")

for c in C:   # the unreadable pages leave every claim; the handbook link names the Nandyal file itself
    c["sources"] = [HB if u == OLD_HB else u for u in c["sources"] if u not in GOV and u != NIE]
C[0]["sources"] = [HB, HINDU_BP, "https://archive.org/details/in.ernet.dli.2015.279408"]
C[0]["quote"] = ("Yaganti distance of 11Kms. from Banganapalli and 58 Kms from Nandyal situated admits natural scenery "
                 "with caves and waterfalls around.")
C[6]["quote"] = ("Belum Caves made known in 1982 and which are the second largest natural caves in Indian Sub Continent "
                 "after Meghalaya Caves.")
C[6]["claim"] = ("The hills around Yaganti are limestone with natural caves; the Belum Caves in the same district are 3,229 m "
                 "long, called the second largest natural caves of the subcontinent; first recorded by Robert Bruce Foote in "
                 "1884, they were explored and mapped in the 1980s (the district says 'made known in 1982').")
C[6]["sources"] = [HB, BELUM_DC, "https://archive.org/details/dli.calcutta.06868"]
C[16]["sources"] = C[16]["sources"] + [HB]
C[7]["claim"] = ("Tradition, told in his life story: Veera Brahmam wrote the Kalagnanam on palm leaves, came to Banaganapalle, "
                 "was sheltered by Garima Reddy Achchamma and looked after her cows.")
C[7]["sources"] = [VB]
C[7]["quote"] = "He was the author of a book called “Kalagyanam’, which was written on the leaves of a palm tree."
C[10]["claim"] = "The district statistics handbook lists the Nandi as 15' x 10' x 8' (feet) with no date of measurement."
C[10]["sources"] = [HB, HINDU]
C[10]["quote"] = "The most striking scenic at this temple is huge Nandi of size of 15’ X 10” X 8."
C[11]["claim"] = ("The handbook's Yaganti paragraph is a visiting-places note: it gives 11 km from Banaganapalli and 58 km "
                  "from Nandyal, the deity and the Nandi's size, but not who measured it or how.")
C[11]["sources"] = [HB, HINDU_BP]
C[11]["quote"] = C[0]["quote"]
C[15]["claim"] = ("The cause is disputed: a three-member official team concluded the damage was not due to mining blasts, "
                  "naming the weathering of the sedimentary stone as a possible reason; a conservation activist questioned "
                  "that team.")
C[15]["sources"] = [DC, HINDU, "https://archive.org/details/rsdebate.nic.in.35430"]
C[15]["quote"] = ("A team formed by Superintendent of Police Dr. Kaginelli Fakkeerappa to go into the damage at Yaganti temple "
                  "concluded that it was not due to mining blasts carried out in the area.")

src = []
for s in b["sources"]:
    if s["url"] in GOV:
        continue
    if s["url"] == OLD_HB:
        s = {**s, "url": HB}
    if s["url"] == NIE:
        s = {"title": "Deccan Chronicle (29 Jan 2021): Mining blasts did not damage Yaganti temple, says report", "url": DC}
    src.append(s)
src.append({"title": "Deccan Chronicle (15 May 2025): Belum Caves, India's second-longest caves attract thousands",
            "url": BELUM_DC})
src.append({"title": "Veerabrahmendra: the Precursor of Kalki (book, archive.org)", "url": VB})
b["sources"] = src
d = b["description"]
d[-1] = d[-1].replace("Nandyal district, Govt. of AP;", "Hand Book of Statistics, Nandyal District;")
P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("yaganti repaired")
