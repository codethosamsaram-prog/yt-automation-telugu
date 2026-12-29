"""Builds boards/queue/alive-on-earth-dead-on-paper.json (FOCUS list story 2 of 10, 2026-12-29).

Lal Bihari "Mritak" of Azamgarh, Uttar Pradesh: written dead in the land register in the mid-1970s by a relative who
wanted his plot, alive again on paper only in 1994. Sources opened for this script (2026-12-29):
  TIME, 19 Jul 1999, "Plight of the Living Dead" (time.com/archive/6955273)            STRONG
  Harvard Gazette, Oct 2003, Ig Nobel report (news.harvard.edu)                          STRONG
  NHRC, "Important Intervention" press page (nhrc.nic.in)                                STRONG
  Open magazine, "The Living Dead" (openthemagazine.com, 2009)                           other
  Improbable Research: Ig Nobel winners list (improbable.com)                            other
  BBC Science Focus, "Can you be declared alive?" (sciencefocus.com)                     other
  The Better India, Kaagaz real story (thebetterindia.com)                               other (opened via search summary)
Not reachable from this session: BBC News, NYT, The Hindu, ThePrint, web.archive.org, Google Books. None is cited.
His own recollections that only Open magazine records are told as HIS ACCOUNT (status legend, "కథ" marker).
Living person: no AI likeness; AI shots show hands, papers, rooms and a figure from behind only.
"""
import json
from pathlib import Path

SLUG = "alive-on-earth-dead-on-paper"
ROOT = Path(__file__).resolve().parent.parent

TIME = "https://time.com/archive/6955273/plight-of-the-living-dead/"
HARV = "https://news.harvard.edu/gazette/story/2003/10/ducks-sheep-and-chickens-oh-my"
NHRC = "https://nhrc.nic.in/media/press-release/important-intervention"
OPEN = "https://openthemagazine.com/features/india/the-living-dead"
IMPR = "https://improbable.com/ig/winners/"
SCIF = "https://www.sciencefocus.com/science/can-you-be-declared-alive"
TBI = "https://www.thebetterindia.com/246941/uttar-pradesh-lal-bihari-pankaj-tripathi-kaagaz-real-story-fake-court-case-dead-man-alive-india-gop94/"

AVOID = ("readable text or letters, modern phones, plastic, cartoon, gore, blood, magic glow, light beams, "
         "sparks, any visible face, portraits, Buddha statues, anime look")
GRADE = "natural colours, soft film grain, realistic documentary photograph"
OFFICE = "a small 1970s north Indian government revenue office: lime-washed walls, wooden tables, steel almirahs, a ceiling fan"
VILLAGE = "a flat north Indian village in Uttar Pradesh: mud-brick houses, mango trees, wheat fields, a dirt lane"


def S(subject, moment, setting=OFFICE, people="no people visible", light="soft daylight from one window",
      camera="medium shot, 35 mm lens", details="", weather="still, dry air", motion="zoom_in", label=None,
      label_te=None, cue=None, clip=None, hero=False):
    shot = {"still": {"subject": subject, "moment": moment, "people": people, "setting": setting, "weather": weather,
                      "light": light, "camera": camera, "grade": GRADE, "details": details or "dust in the air, worn wood",
                      "avoid": AVOID}, "motion": motion}
    if label:
        shot["label"] = label
        if label_te:
            shot["label_te"] = label_te
    if cue:
        shot["cue"] = cue
    if clip:
        shot["clip"] = dict(zip(("t0", "t1", "t2", "camera", "physics", "sound"), clip))
        shot["clip_from"] = "still"
        if hero:
            shot["hero"] = True
    return shot


def P(file, motion="zoom_in", cue=None):
    s = {"search": f"File:{file}", "sources": ["wikimedia"], "motion": motion}
    if cue:
        s["cue"] = cue
    return s


def F(query, file, motion="zoom_out"):
    return {"footage": query, "search": f"File:{file}", "sources": ["wikimedia"], "motion": motion}


def DOC(title, source, headline, text, outlet=None, date=None):
    fact = {"title": title, "source": source, "headline": headline, "paragraphs": [text], "highlight": [text]}
    if outlet:
        fact.update({"style": "news", "outlet": outlet, "date": date})
    return {"type": "document", "fact": fact}


def MAP(pins, focus=None, routes=None):
    return {"type": "map", "map": {"pins": [{"lonlat": p[0], "label": p[1], "at": p[2]} for p in pins],
                                   "routes": routes or [], "focus": focus or [p[0] for p in pins]}}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": at} for t, ok, at in items]}}


VIL = "Village Scene - Mau - Chitrakoot - Uttar Pradesh - 2014-07-04 5688.JPG"
VIL2 = "Village Scene - Mau - Chitrakoot - Uttar Pradesh - 2014-07-04 5689.JPG"
WELL = "Public well in Surouli Bujurg Village, Uttar Pradesh, India.jpg"
AZM = "11054 Azamgarh Mumbai LTT Weekly Express - Train board.jpg"
VB = "Lucknow Vidhan Bhawan.jpg"
MEM = "Harvard University Memorial Hall (2639465492).jpg"
MEM2 = "Sanders theater 2009y.JPG"
SAND = "Sanders Theater, Memorial Hall, Harvard.jpg"

AZ = [83.18, 26.07]
LKO = [80.95, 26.85]
ALD = [81.85, 25.44]
AME = [81.81, 26.15]

LEDGER = "a thick old cloth-bound land register lying open on a wooden table, pages of faded handwritten columns"
HANDS = "the hands of a young village man in a plain white cotton kurta"

# (chapter, narration, roman, claim keys, visual) ; visual = list of shots, or ("scene", scene, fallback_search)
B = []


def add(ch, te, ro, keys=(), shots=None, scene=None, search=VIL, extra=None):
    B.append({"ch": ch, "te": te, "ro": ro, "keys": list(keys), "shots": shots, "scene": scene, "search": search,
              "extra": extra or {}})


# ---------------- chapter 0: the hook ----------------
add(0, "ఒక యువకుడు ఆఫీస్ టేబుల్ ముందు నిలబడి అంటున్నాడు... సార్, నేను బతికే ఉన్నాను.",
    "Oka yuvakudu office table mundhu nilabadi antunnaadu... Sir, nenu bathike unnaanu.", ["alive"],
    [S("a young village man in a white kurta standing before a cluttered wooden office table, seen only from behind",
       "he waits in front of a clerk's empty chair, a ledger open on the table", people=
       "one young man of about 21 in a white cotton kurta and dhoti, seen from behind, no face visible",
       light="hot afternoon light through one barred window, a slowly turning ceiling fan", camera="wide shot from behind, 28 mm lens",
       details="stacks of tied files, an ink pot, a brass bell", label="I'M ALIVE", label_te="నేను బతికే ఉన్నాను",
       clip=("the ceiling fan turns slowly above the office table, dust floats in the window light",
             "the pages of the open register lift a little in the fan's breeze",
             "a very slow push in towards the table, the light stays steady to the end", "slow push in",
             "only the fan, the dust and the page edges move; the man stands still", "ceiling fan hum, distant street"),
       hero=True)])
add(0, "కానీ ఎదురుగా ఉన్న రిజిస్టర్‌లో మాత్రం, అతను చనిపోయాడని రాసి ఉంది.",
    "Kaani edhurugaa unna register lo maathram, athanu chanipoyaadani raasi undhi.", ["alive", "uncle"],
    [S(LEDGER, "one handwritten line in the register is struck through with a single line of ink",
       light="one window, soft dusty light", camera="top-down close-up, 50 mm lens",
       details="blue-black ink, a rubber stamp mark, a steel pen nib", label="DEAD", label_te="చనిపోయాడు")])
add(0, "ఒక సైన్స్ మేగజైన్ ఇలా రాసింది. ఆ యువకుడి పేరు, లాల్ బిహారీ.",
    "Oka science magazine ilaa raasindhi. Aa yuvakudi peru, Lal Bihari.", ["alive", "year"],
    scene=DOC("Can you be declared alive?", SCIF, "WRONGLY DECLARED DEAD",
              "In 1975, 20-year-old Lal Bihari Mritak from India found that he had been wrongly declared dead.",
              "BBC Science Focus", "2026"), search=VIL)
add(0, "తాను బతికే ఉన్నానని నిరూపించడానికి, అతనికి ఎంత టైమ్ పట్టిందో తెలుసా? పద్దెనిమిది ఏళ్ళు.",
    "Thaanu bathike unnaanani niroopinchadaaniki, athaniki entha time pattindho thelusaa? Padhdhenimidhi ellu.", ["years"],
    [S("an old wall calendar with many pages torn off and lying on the floor below it", "the last torn pages resting on the floor",
       light="late afternoon light, long shadows", camera="medium shot, 35 mm lens", label="18 YEARS", label_te="పద్దెనిమిది ఏళ్ళు")])
add(0, "రండి, ఆ పద్దెనిమిది ఏళ్ళ పాత పేపర్లని, మీతో కలిసి నేనూ ఒక్కొక్కటిగా తిరగేస్తాను.",
    "Randi, aa padhdhenimidhi ella paatha paperlani, meetho kalisi nenuu okkokkatigaa thiragesthaanu.", [],
    [S("a hand turning the yellowed page of an old land register", "the page is half turned", camera="close-up, 50 mm lens",
       people=HANDS + ", only the hand is visible", motion="zoom_in")])
add(0, "ఆ పద్దెనిమిది ఏళ్ళలో, అతను తనని అరెస్ట్ చేయమని పోలీసుల్నే అడిగాడు.",
    "Aa padhdhenimidhi ellalo, athanu thanani arrest cheyamani police lne adigaadu.", ["tactics"],
    [S("an empty 1970s police station verandah in a small north Indian town, a wooden bench and a hanging lantern",
       "the bench is empty, a khaki cap rests on it", setting="a small north Indian town police station, lime-washed walls",
       camera="wide shot, 28 mm lens", details="a lantern, a notice board without readable text", motion="pan_left")])
add(0, "తన సొంత భార్యకి, విధవ పెన్షన్ కోసం అప్లికేషన్ పెట్టాడు.",
    "Thana sontha bhaaryaki, vidhava pension kosam application pettaadu.", ["pension"],
    [S("a handwritten application form and a thumb-print ink pad on a wooden table", "a pen lies across the unsigned form",
       camera="close-up, 50 mm lens", label="WIDOW PENSION", label_te="విధవ పెన్షన్")])
add(0, "అంతేకాదు, ఒక చిన్న పిల్లాడిని... కిడ్నాప్ కూడా చేశాడు.", "Anthekaadhu, oka chinna pillaadini... kidnap kuudaa chesaadu.", ["tactics"],
    [S("a small school slate and a cloth school bag lying on a village lane", "the bag lies alone on the dirt lane",
       setting=VILLAGE, light="soft morning light", camera="low close-up, 35 mm lens", details="dust, a neem tree's shadow")])
add(0, "నమ్మలేకపోతున్నారా? కానీ ఇదే నిజం. ఇవన్నీ, తాను బతికున్నానని చూపించడానికే.",
    "Nammalekapothunnaaraa? Kaani idhe nijam. Ivanni, thaanu bathikunnaanani choopinchadaanike.", ["tactics"],
    scene=CHECK("18 YEARS, ONE AIM", [("అరెస్ట్ అడిగాడు", True, 0.6), ("విధవ పెన్షన్", True, 1.8), ("కిడ్నాప్", True, 3.0)]), search=VIL2)
add(0, "ఫైనల్‌గా అతని భూమి అతనికి తిరిగొచ్చింది. కానీ దాంతో అతను ఏం చేశాడో తెలుసా?",
    "Final gaa athani bhoomi athaniki thirigochindhi. Kaani dhaantho athanu em chesaado thelusaa?", ["giveback"],
    [S("a small green wheat field at the edge of a village at sunset, a low mud boundary ridge", "wind moves the wheat",
       setting=VILLAGE, light="warm evening sun", camera="wide shot, 24 mm lens", weather="light breeze",
       clip=("wind moves softly over the young wheat in the small field", "the evening light glows on the mud boundary ridge",
             "a slow pan to the right along the field, the light stays steady to the end", "slow pan right",
             "only the wheat and the light move", "wind, birds"))])
add(0, "అది వింటే మీరు షాక్ అవుతారు. అది చివర్లో చెప్తాను.",
    "Adhi vinte meeru shock avuthaaru. Adhi chivarlo chepthaanu.", [],
    [F("india village farmer", VIL, "zoom_in")])

# ---------------- chapter 1: death on paper ----------------
add(1, "అతనికి ఒక మగ్గం ఉండేది. బట్టలు నేసి, కుటుంబాన్ని నడిపేవాడు.",
    "Athaniki oka maggam undedhi. Battalu nesi, kutumbaanni nadipevaadu.", ["account"],
    [S("an old wooden handloom in a mud-walled room with a half-woven cotton cloth on it", "the shuttle rests on the threads",
       setting="a village weaver's room in Uttar Pradesh, mud walls, a small window", light="soft daylight from a small window",
       camera="medium shot, 35 mm lens", details="cotton threads, a wooden shuttle, a reed comb",
       clip=("light falls on the threads of the wooden handloom, a few loose threads stir in the air",
             "dust drifts slowly through the window light", "a slow push in, the light stays steady to the end",
             "slow push in", "only the loose threads and the dust move; the loom stays still", "soft room tone, birds outside"))])
add(1, "ఆ పని ఇంకొంచెం పెంచాలనుకున్నాడు. దానికోసం ఒక చిన్న బ్యాంక్ లోన్ కావాలి.",
    "Aa pani inkonchem penchaalanukunnaadu. Dhaanikosam oka chinna bank loan kaavaali.", ["account"],
    [S("an old small-town bank counter with a wooden grille and a brass nameplate without text", "the counter waits, empty",
       setting="a 1970s small-town bank in north India, wooden counters", camera="medium shot, 35 mm lens")])
add(1, "లోన్‌కి కొన్ని సర్టిఫికెట్లు కావాలి. అందుకే రెవెన్యూ ఆఫీస్‌కి వెళ్ళాడు.",
    "Loan ki konni certificate lu kaavaali. Andhuke revenue office ki vellaadu.", ["account"],
    [S("a dusty lane leading to a small lime-washed government office with a tin roof", "a bicycle leans against the wall",
       setting="a small north Indian town in the 1970s", light="harsh noon light", camera="wide shot, 28 mm lens", motion="pan_right")])
add(1, "అక్కడ ఉన్న అధికారి, ఒక పెద్ద రిజిస్టర్ తెరిచి చూశాడు.",
    "Akkada unna adhikaari, oka pedhdha register therichi choosaadu.", ["account"],
    [S(LEDGER, "a clerk's hand in a khaki sleeve runs a finger down a column", people=
       "only the hand and khaki sleeve of a middle-aged clerk, no face", camera="close-up from the side, 50 mm lens")])
add(1, "తర్వాత చాలా సింపుల్‌గా చెప్పాడు. లాల్ బిహారీ పోయిన ఏడాదే చనిపోయాడు.",
    "Tharvaatha chaalaa simple gaa cheppaadu. Lal Bihari poyina edaadhe chanipoyaadu.", ["account"],
    scene=DOC("Reel Vs Real: Meet the 'Dead' Man Behind Pankaj Tripathi's Character in Kaagaz", TBI, "DECLARED DEAD AT 22",
              "At the age of 22, Bihari, a resident of Azamgarh district, learned that his uncle had declared him dead", "The Better India", "11 Jan 2021"), search=VIL)
add(1, "అతను గట్టిగా నవ్వాడు. మొదట అది ఎవరో వేసిన జోక్ అనుకున్నాడు.",
    "Athanu gattigaa navvaadu. Modhata adhi evaro vesina joke anukunnaadu.", ["account"],
    [S("a young man in a white kurta standing in an office doorway, seen from behind against the bright street",
       "he stands still in the doorway", people="one young man in a white kurta, seen from behind as a dark silhouette, no face",
       light="bright street light behind him, a dim office", camera="wide shot, 28 mm lens")])
add(1, "కానీ నేను మీ ముందే నిలబడి ఉన్నాను కదా అన్నాడు.",
    "Kaani nenu mee mundhe nilabadi unnaanu kadhaa annaadu.", ["account", "alive"],
    [S("two shadows on a lime-washed office wall, one standing and one seated behind a table",
       "the standing shadow raises a hand", people="only shadows on the wall, no people visible",
       light="low window light casting long shadows", camera="medium shot, 35 mm lens")])
add(1, "కానీ అధికారి కొంచెం కూడా కదల్లేదు. పేపర్ మీద చనిపోయాడంటే, చనిపోయినట్టే.",
    "Kaani adhikaari konchem kuudaa kadhalledhu. Paper meedha chanipoyaadante, chanipoyinatte.", ["account"],
    [S(LEDGER, "the heavy register is closed with a thud, dust rises", camera="low close-up, 35 mm lens", motion="zoom_out")])
add(1, "ఓపెన్ మేగజైన్‌కి అతను తర్వాత చెప్పిన కథ, సరిగ్గా ఇదే.",
    "Open magazine ki athanu tharvaatha cheppina katha, sariggaa idhe.", ["account"],
    [S("a young man in a white kurta sitting on a charpai under a neem tree, seen from far behind", "he sits still, looking at the fields",
       people="one small figure seen from behind, no face", setting=VILLAGE, light="soft evening light", camera="wide shot, 28 mm lens")])
add(1, "ఇక్కడే అసలు కథ మొదలైంది.", "Ikkade asalu katha modhalaindhi.", [],
    [P(WELL, "zoom_in")])
add(1, "అతని పేరు మీద ఒక చిన్న భూమి ఉంది. ఒక బిఘా... అంటే ఎకరంలో ఐదో వంతు.",
    "Athani peru meedha oka chinna bhoomi undhi. Oka bigha... ante ekaramlo aidho vanthu.", ["account"],
    [S("a very small plot of farmland marked by low mud ridges between bigger fields", "one small square of wheat between others",
       setting=VILLAGE, light="soft morning light", camera="high wide shot, 24 mm lens", label="1 BIGHA", label_te="ఎకరంలో ఐదో వంతు")])
add(1, "అతను చనిపోయాడని రాయగానే, ఆ భూమి బంధువుల పేరు మీదకి వెళ్ళిపోయింది.",
    "Athanu chanipoyaadani raayagaane, aa bhoomi bandhuvula peru meedhaki vellipoyindhi.", ["uncle"],
    [S(LEDGER, "a new name is being written into the next column with a steel pen", people="only a hand holding a pen",
       camera="close-up, 50 mm lens"),
     P(VIL, "pan_left", cue="భూమి")])
add(1, "అంటే ఒక పెన్ను గీతతో, భూమి ఒకరి పేరు నుంచి ఇంకొకరి పేరుకి మారిపోయింది.",
    "Ante oka pennu geethatho, bhoomi okari peru nunchi inkokari peruki maaripoyindhi.", ["uncle"],
    scene=CHECK("THE LAND REGISTER", [("లాల్ బిహారీ: మృతుడు", False, 0.6), ("భూమి: బంధువుల పేరు మీద", True, 2.2)]), search=VIL)
add(1, "ఊరి భూముల ఆ రిజిస్టర్‌ని అక్కడ ఖతౌనీ అంటారు. అందులో ఒక్క లైన్ మారిస్తే చాలు.",
    "Oori bhoomula aa register ni akkada khatauni antaaru. Andhulo okka line maaristhe chaalu.", ["ploy"],
    [S("a tall pile of old cloth-bound land registers on a wooden shelf in a village office", "dust on the spines",
       camera="medium shot, 35 mm lens", label="KHATAUNI", label_te="భూముల రిజిస్టర్")])
add(1, "ఎవరు చేశారు ఇది? టైమ్ ప్రకారం, ఆ భూమి కాజేసింది అతని సొంత చిన్నాన్న.",
    "Evaru chesaaru idhi? Time prakaaram, aa bhoomi kaajesindhi athani sontha chinnaanna.", ["uncle"],
    [S("an old village courtyard house with a wooden door slightly open, a charpai outside", "the door stands half open",
       setting=VILLAGE, light="evening light", camera="medium wide shot, 35 mm lens", motion="pan_right")])
add(1, "బతికున్న మనిషిని, ఒక్క దెబ్బ కూడా కొట్టకుండానే చంపేశారు.", "Bathikunna manishini, okka dhebba kuudaa kottakundaane champesaaru.", ["ploy"],
    [S("an empty charpai under a neem tree with a folded white cloth on it", "the cloth lies still", setting=VILLAGE,
       light="grey evening light", camera="wide shot, 28 mm lens")])
add(1, "ఈ ప్లాన్ ఎలా పనిచేస్తుందో, లాల్ బిహారీ తర్వాత ఒక మాటలో చెప్పాడు.",
    "Ee plan elaa panichesthundho, Lal Bihari tharvaatha oka maatalo cheppaadu.", ["ploy"],
    [S("a bundle of old tied court and revenue files on a shelf", "a thread around the bundle hangs loose",
       camera="medium shot, 50 mm lens")])
add(1, "చేతికి రక్తం అంటదు, హత్య చేయక్కర్లేదు. కానీ ఆ మనిషి చనిపోయినట్టే.",
    "Chethiki raktham antadhu, hathya cheyakkarledhu. Kaani aa manishi chanipoyinatte.", ["ploy"],
    scene=CHECK("THE PLOY", [("హత్య లేదు", True, 0.6), ("రక్తం లేదు", True, 1.6), ("మనిషి 'చనిపోయాడు'", False, 2.8)]), search=VIL2)
add(1, "దీనికి లంచం ఎంత? టైమ్ లెక్క ప్రకారం, ఒక డాలర్ నుంచి యాభై డాలర్ల దాకా.",
    "Dheeniki lancham entha? Time lekka prakaaram, oka dollar nunchi yaabhai dollarla dhaakaa.", ["bribe"],
    [S("a few old folded Indian rupee notes and coins on a wooden table, half hidden under a file", "a hand slides the file over them",
       people="only a hand", camera="close-up, 50 mm lens", label="$1 - $50", label_te="లంచం")])
add(1, "భూమి సైజుని బట్టి, రైతు దగ్గర ఉన్న డబ్బుని బట్టి, రేటు మారేది.",
    "Bhoomi size ni batti, raithu dhaggara unna dabbuni batti, rate maaredhi.", ["bribe"],
    [P(VIL2, "pan_right")])
add(1, "తన చావుకి ఎంత ఖర్చైందో, అతనే చెప్పాడు... మూడు వందల రూపాయలు.",
    "Thana chaavuki entha kharchaindho, athane cheppaadu... Moodu vandhala roopaayalu.", ["bribe"],
    scene=DOC("Reel Vs Real: Meet the 'Dead' Man Behind Pankaj Tripathi's Character in Kaagaz", TBI, "RS 300",
              "All it took was a bribe of Rs 300 for my uncle to usurp property,", "The Better India", "11 Jan 2021"), search=VIL)
add(1, "అంటే, ఒక మనిషి జీవితం మొత్తం... ఒక కాగితం, కొన్ని నోట్ల మీద ఆగిపోయింది.",
    "Ante, oka manishi jeevitham mottham... oka kaagitham, konni notla meedha aagipoyindhi.", ["bribe"],
    [S("a single sheet of yellowed paper on a table with a rubber stamp beside it", "a breeze from the fan lifts one corner",
       camera="close-up, 50 mm lens")])
add(1, "ఇది ఏ ఏడాది జరిగిందో కూడా, రిపోర్టుల్లో ఒకే మాట లేదు.",
    "Idhi ae edaadhi jarigindho kuudaa, reportullo oke maata ledhu.", ["year"],
    [S("two old magazines and a newspaper lying open on a desk, their pages blurred and unreadable", "the pages flutter",
       camera="top-down shot, 35 mm lens")])
add(1, "టైమ్ నైంటీన్ సెవెంటీ సిక్స్ అని రాసింది. ఇంకొన్ని రిపోర్టులు సెవెంటీ ఫైవ్ అంటున్నాయి.",
    "Time nineteen seventy six ani raasindhi. Inkonni reportulu seventy five antunnaayi.", ["year"],
    scene=CHECK("WHEN WAS HE 'DEAD'?", [("1976: TIME", True, 0.8), ("1975: ఇతర రిపోర్టులు", True, 2.4)]), search=VIL)
add(1, "ఏ ఏడాది అయినా, అప్పుడు అతని వయసు ఇరవై ఏళ్ళ చుట్టూనే.",
    "Ae edaadhi ayinaa, appudu athani vayasu iravai ella chuttune.", ["year"],
    [S("a young man's hands resting on a wooden handloom frame", "the hands rest still on the frame",
       people=HANDS + ", only the hands are visible", setting="a village weaver's room in Uttar Pradesh", camera="close-up, 50 mm lens")])
add(1, "ఇదంతా జరిగింది ఉత్తరప్రదేశ్‌లోని ఆజంగఢ్ జిల్లాలో. అతని ఊరి పేరు, అమిలో.",
    "Idhantha jarigindhi Uttar Pradesh loni Azamgarh jillaalo. Athani oori peru, Amilo.", ["place"],
    scene=MAP([(AZ, "AZAMGARH", 0.5), (LKO, "LUCKNOW", 2.0)], focus=[AZ, LKO, [77.2, 28.6], [88.3, 22.6]]), search=AZM)
add(1, "అక్కడ భూమి చాలా తక్కువ. ఒక్కో ముక్క కోసం కూడా గొడవలే.",
    "Akkada bhoomi chaalaa thakkuva. Okko mukka kosam kuudaa godavale.", ["place"],
    [P(AZM, "zoom_in"), F("india farm field", VIL2, "pan_left")])
add(1, "లాల్ బిహారీ ముందు రెండే దారులు ఉన్నాయి. మౌనంగా ఉండటం, లేదా పోరాడటం.",
    "Lal Bihari mundhu rende dhaarulu unnaayi. Mounamgaa undatam, ledhaa poraadatam.", [],
    [S("a dirt lane that splits into two at a lonely banyan tree outside a village", "dust settles on the fork of the lane",
       setting=VILLAGE, light="early morning mist", weather="light mist", camera="wide shot, 24 mm lens")])
add(1, "అతను పోరాటమే ఎంచుకున్నాడు. కానీ పేపర్ మీద చనిపోయినవాడు, ఎవరితో పోరాడతాడు?",
    "Athanu poraatame enchukunnaadu. Kaani paper meedha chanipoyinavaadu, evaritho poraadathaadu?", [],
    [S("a young man in a white kurta walking away down the dirt lane towards a small town, seen far from behind",
       "he walks alone", people="one small figure seen far from behind, no face", setting=VILLAGE,
       light="early morning mist", weather="light mist", camera="wide shot, 24 mm lens", motion="zoom_out")])

# ---------------- chapter 2: how do you prove you are alive? ----------------
add(2, "మొదట మామూలుగానే ట్రై చేశాడు. ఆఫీసుల చుట్టూ తిరిగాడు, అర్జీలు రాశాడు.",
    "Modhata maamoolugaane try chesaadu. Officeula chuttu thirigaadu, arjeelu raasaadu.", ["fought"],
    [S("a long dim government corridor with wooden benches and closed doors", "a pile of petitions on a bench",
       setting="a 1970s north Indian district office corridor", light="tube light and one window", camera="deep wide shot, 28 mm lens",
       motion="zoom_in")])
add(2, "కానీ ప్రతి ఫైల్ ఒకే మాట చెప్పింది. ఈ మనిషి లేడు.",
    "Kaani prathi file oke maata cheppindhi. Ee manishi ledu.", ["fought"],
    [S("a rubber stamp being pressed on a file", "the stamp is lifted from the paper", people="only a hand",
       camera="macro close-up, 85 mm lens", label="NOT ALIVE", label_te="బతికి లేడు")])
add(2, "అప్పుడు అతని మనసులో, ఒక వింత ఐడియా పుట్టింది.", "Appudu athani manasulo, oka vintha idea puttindhi.", [],
    [S("a kerosene lantern burning on a window sill at night in a mud house", "the flame flickers", setting=VILLAGE,
       light="night, one lantern", camera="close-up, 50 mm lens",
       clip=("the lantern flame flickers softly on the window sill at night", "moths circle slowly in the warm light",
             "a slow push in towards the flame, the light stays steady to the end", "slow push in",
             "only the flame and the moths move", "crickets, night wind"))])
add(2, "చనిపోయినవాడు ఏదైనా తప్పు చేస్తే? పోలీసులు కేసు పెట్టాలి కదా?",
    "Chanipoyinavaadu edhainaa thappu chesthe? Police lu case pettaali kadhaa?", [],
    [S("an old police case register and a pair of handcuffs on a wooden table", "the handcuffs lie open",
       setting="a small north Indian police station", camera="close-up, 50 mm lens")])
add(2, "కేసు పెడితే, పేపర్ మీద అతను బతికున్నట్టే. ఇదే అతని ప్లాన్.",
    "Case pedithe, paper meedha athanu bathikunnatte. Idhe athani plan.", [],
    [S(LEDGER, "a pen hovers over an empty line of a police register", people="only a hand", camera="close-up, 50 mm lens")])
add(2, "టైమ్ మేగజైన్ రాసింది, అతను తనని అరెస్ట్ చేయమని స్వయంగా అడిగాడని.",
    "Time magazine raasindhi, athanu thanani arrest cheyamani swayamgaa adigaadani.", ["tactics"],
    [S("an empty small police lock-up with iron bars and a wooden bench", "light falls through the bars",
       setting="a small north Indian town police station", light="afternoon light through iron bars", camera="medium shot, 35 mm lens")])
add(2, "ఇది అతని లిస్ట్. బతికే ఉన్నానని చెప్పడానికి, ఒకదాని తర్వాత ఒకటి.",
    "Idhi athani list. Bathike unnaanani cheppadaaniki, okadhaani tharvaatha okati.", ["tactics", "pension", "name"],
    scene=CHECK("TO PROVE HE WAS ALIVE", [("అరెస్ట్ అడిగాడు", True, 0.5), ("పేరు మార్చాడు", True, 1.4),
                                          ("కిడ్నాప్", True, 2.3), ("విధవ పెన్షన్", True, 3.2)]), search=VIL)
add(2, "ప్రతి ప్లాన్ వెనక ఒకటే లాజిక్. ప్రభుత్వమే నన్ను గుర్తుపట్టాలి.",
    "Prathi plan venaka okate logic. Prabhuthvame nannu gurthupattaali.", [],
    [S("a government seal and an ink pad on a clerk's empty table", "the seal waits on the ink pad", camera="close-up, 50 mm lens")])
add(2, "మొదటిది, తన పేరు. పేరు పక్కన, మృతక్ అనే మాట చేర్చుకున్నాడు.",
    "Modhatidhi, thana peru. Peru pakkana, Mritak ane maata cherchukunnaadu.", ["name"],
    [S("a hand writing a name on a postcard with a fountain pen", "the pen is mid-stroke, the writing not readable",
       people="only a hand", camera="macro close-up, 85 mm lens", label="MRITAK", label_te="మృతక్")])
add(2, "మృతక్ అంటే హిందీలో, చనిపోయినవాడు అని అర్థం. అదే అతని కొత్త పేరు.",
    "Mritak ante Hindi lo, chanipoyinavaadu ani artham. Adhe athani kottha peru.", ["name"],
    [S("a pile of old inland letters and postcards tied with string on a desk", "the string is being untied",
       camera="close-up, 50 mm lens")])
add(2, "లాల్ బిహారీ మృతక్. ఉత్తరాలు కూడా అదే పేరుతో రాశాడు.",
    "Lal Bihari Mritak. Uttharaalu kuudaa adhe perutho raasaadu.", ["name"],
    scene=CHECK("HIS NEW NAME", [("లాల్ బిహారీ", True, 0.4), ("లాల్ బిహారీ మృతక్", True, 1.6)]), search=VIL)
add(2, "ఓపెన్ మేగజైన్ ప్రకారం, ఈ పేరు మార్పు నైంటీన్ ఎయిటీలో జరిగింది.",
    "Open magazine prakaaram, ee peru maarpu nineteen eighty lo jarigindhi.", ["name"],
    [P(VIL, "zoom_out")])
add(2, "అదే ఏడాది ఒక సంఘం కూడా పెట్టాడు. దాని పేరు, మృతక్ సంఘ్.",
    "Adhe edaadhi oka sangham kuudaa pettaadu. Dhaani peru, Mritak Sangh.", ["sangh"],
    [S("a hand-painted cloth banner rolled up and leaning against a mud wall, its letters not readable", "the banner is half unrolled",
       setting=VILLAGE, camera="medium shot, 35 mm lens", label="MRITAK SANGH", label_te="చనిపోయిన వాళ్ళ సంఘం")])
add(2, "అంటే, చనిపోయిన వాళ్ళ కోసం, చనిపోయిన వాళ్ళే పెట్టుకున్న సంఘం.", "Ante, chanipoyina vaalla kosam, chanipoyina vaalle pettukunna sangham.", ["sangh"],
    [S("a row of empty plastic-free wooden chairs in a small village room", "the chairs wait, empty", setting=VILLAGE,
       light="soft window light", camera="wide shot, 28 mm lens")])
add(2, "ఒక చిన్న ప్రాబ్లమ్. ఆ సంఘంలో అతను తప్ప, ఇంకెవ్వరూ లేరు.",
    "Oka chinna problem. Aa sanghamlo athanu thappa, inkevvaruu leru.", ["sangh"],
    [S("one single wooden chair in an empty room with a lantern beside it", "the lantern burns low", setting=VILLAGE,
       light="one lantern", camera="wide shot, 28 mm lens")])
add(2, "రెండోది, ఇంకా షాకింగ్. కథ అడ్డం తిరిగింది.", "Rendodhi, inkaa shocking. Katha addam thirigindhi.", [],
    [F("india village road", VIL2, "zoom_in")])
add(2, "చనిపోయిన మనిషి, ఒక పిల్లాడిని కిడ్నాప్ చేశాడు. అతనే లాల్ బిహారీ.",
    "Chanipoyina manishi, oka pillaadini kidnap chesaadu. Athane Lal Bihari.", ["tactics", "kidnap"],
    [S("a village school building with a verandah and a school bell hanging from a beam", "the bell hangs still, no children",
       setting=VILLAGE, light="noon light", camera="wide shot, 28 mm lens", motion="pan_left")])
add(2, "ఎవరి కొడుకునో తెలుసా? తన భూమి కాజేసిన, అదే చిన్నాన్న కొడుకుని.",
    "Evari kodukuno thelusaa? Thana bhoomi kaajesina, adhe chinnaanna kodukuni.", ["tactics", "kidnap"],
    scene=DOC("Reel Vs Real: Meet the 'Dead' Man Behind Pankaj Tripathi's Character in Kaagaz", TBI, "KIDNAPPED",
              "Bihari kidnapped his uncle's son, expecting him to register a case.", "The Better India", "11 Jan 2021"), search=VIL)
add(2, "అతను ఓపెన్ మేగజైన్‌కి చెప్పిన కథ ప్రకారం, ఆ పిల్లాడి పేరు బాబూరామ్.",
    "Athanu Open magazine ki cheppina katha prakaaram, aa pillaadi peru Baburam.", ["kidnap"],
    [S("a child's cloth school bag and a wooden slate on a bench, seen up close", "chalk dust on the slate",
       camera="close-up, 50 mm lens", setting=VILLAGE)])
add(2, "భయపడకండి. ఆ పిల్లాడిని రోజూ సినిమాకి తీసుకెళ్ళేవాడని, అతనే చెప్పాడు.",
    "Bhayapadakandi. Aa pillaadini roju cinema ki theesukellevaadani, athane cheppaadu.", ["kidnap"],
    [S("an old single-screen cinema hall in a small north Indian town at dusk, a hand-painted poster without readable text",
       "people's shadows at the ticket window", setting="a small north Indian town in the 1980s", light="dusk, warm bulbs",
       camera="wide shot, 28 mm lens", people="a few small figures far away from behind, no faces",
       clip=("the warm bulbs of the old cinema facade glow and flicker a little at dusk", "a light evening breeze moves a cloth awning",
             "a slow push in towards the entrance, the light stays steady to the end", "slow push in",
             "only the bulbs and the awning move; the building stays still", "distant film music, street"))])
add(2, "అతని లెక్క ఒక్కటే. కేసు పడితే, పోలీసులు తనని బతికున్న మనిషిగా రాయాలి.",
    "Athani lekka okkate. Case padithe, police lu thanani bathikunna manishigaa raayaali.", ["kidnap"],
    [S("an empty police complaint register open on a desk with a pen beside it", "the page is blank", people="no people visible",
       setting="a small north Indian police station", camera="close-up, 50 mm lens")])
add(2, "కానీ లెక్క తప్పింది. ఆ కిడ్నాప్ మీద, ఎవరూ కేసే పెట్టలేదు.", "Kaani lekka thappindhi. Aa kidnap meedha, evaruu case e pettaledhu.", ["kidnap"],
    scene=CHECK("THE PLAN", [("కిడ్నాప్", True, 0.5), ("పోలీస్ కేసు", False, 1.6), ("బతికున్నట్టు రికార్డు", False, 2.8)]), search=WELL)
add(2, "చివరికి ఆ పిల్లాడిని, మళ్ళీ ఇంటికి పంపేశాడు. మరి తర్వాతి ప్లాన్ ఏంటి?",
    "Chivariki aa pillaadini, mallii intiki pampesaadu. Mari tharvaathi plan enti?", ["kidnap"],
    [S("a village lane at sunset with a small school bag hanging on a house door", "the bag hangs on the door",
       setting=VILLAGE, light="warm sunset", camera="medium shot, 35 mm lens")])
add(2, "పిల్లాడు ఇంటికెళ్ళాడు. కానీ లాల్ బిహారీ మాత్రం, పేపర్ మీద ఇంకా శవమే.",
    "Pillaadu intikellaadu. Kaani Lal Bihari maathram, paper meedha inkaa shavame.", ["fought"],
    [S(LEDGER, "the struck-out line in the register, untouched", camera="top-down close-up, 50 mm lens", light="dim window light")])
add(2, "బతికున్న భర్త, భార్యకి విధవ పెన్షన్ అడిగించాడు. ఇదే లాల్ బిహారీ వేసిన ఉచ్చు.",
    "Bathikunna bhartha, bhaaryaki vidhava pension adiginchaadu. Idhe Lal Bihari vesina ucchu.", ["pension"],
    [S("a hand placing a handwritten application into a wooden tray marked only with a number", "the paper settles in the tray",
       people="only a hand", camera="close-up, 50 mm lens")])
add(2, "భార్య కరమీ పేరు మీద, ఆ అప్లికేషన్ నిజంగానే ప్రభుత్వానికి వెళ్ళింది.",
    "Bhaarya Karami peru meedha, aa application nijamgaane prabhuthvaaniki vellindhi.", ["pension"],
    scene=DOC("Reel Vs Real: Meet the 'Dead' Man Behind Pankaj Tripathi's Character in Kaagaz", TBI, "WIDOW PENSION",
              "He also tried availing wife’s widow pension, but all in vain.", "The Better India", "11 Jan 2021"), search=VIL)
add(2, "భర్త చనిపోయాడని పేపర్ చెప్తోంది కదా? అయితే ఆమెకి పెన్షన్ రావాలి.",
    "Bhartha chanipoyaadani paper chepthondhi kadhaa? Ayithe aameki pension raavaali.", ["pension"],
    [P(WELL, "pan_right")])
add(2, "వాళ్ళు పెన్షన్ కాదంటే, అతను బతికే ఉన్నాడని వాళ్ళే రాసిచ్చినట్టు.",
    "Vaallu pension kaadhante, athanu bathike unnaadani vaalle raasicchinattu.", ["pension"],
    [S("an official reply letter in an envelope lying on a charpai", "the envelope is unopened", setting=VILLAGE,
       camera="close-up, 50 mm lens")])
add(2, "కానీ వచ్చిన జవాబులో, అతని పేరే లేదు. మరి ఇప్పుడు ఏం చేయాలి?",
    "Kaani vachina javaabulo, athani pere ledhu. Mari ippudu em cheyaali?", ["pension"],
    [S("an opened official letter on a charpai, its typed lines blurred and unreadable", "a breeze lifts the letter's edge",
       setting=VILLAGE, camera="close-up, 50 mm lens")])

# ---------------- chapter 3: the assembly and the elections ----------------
add(3, "అయినా అతను ఆగలేదు. ఈసారి నేరుగా రాష్ట్ర రాజధాని లక్నోకి వెళ్ళాడు.",
    "Ayinaa athanu aagaledhu. Eesaari neruga raashtra raajadhaani Lucknow ki vellaadu.", ["assembly"],
    scene=MAP([(AZ, "AZAMGARH", 0.3), (LKO, "LUCKNOW", 1.8)], routes=[{"from": AZ, "to": LKO, "at": 1.0, "color": "#F59E0B",
                                                                       "dashed": True}]), search=VB)
add(3, "ఉత్తరప్రదేశ్ అసెంబ్లీ. రాష్ట్రాన్ని నడిపే నాయకులు, చట్టాలు చేసే చోటు.",
    "Uttar Pradesh assembly. Raashtraanni nadipe naayakulu, chattaalu chese chotu.", ["assembly"],
    [P(VB, "zoom_in")])
add(3, "అక్కడ అతను తన కంప్లైంట్ల కాగితాల్ని, ఎమ్మెల్యేల మీదకి విసిరేశాడు.",
    "Akkada athanu thana complaint la kaagithaalni, MLA la meedhaki visiresaadu.", ["assembly"],
    [S("printed leaflets flying through the air of a high-ceilinged assembly hall with wooden benches", "the leaflets are in mid-air",
       setting="a grand old Indian legislative hall with wooden benches and a high dome", light="warm hall lights",
       camera="wide shot, 24 mm lens", people="no people visible",
       clip=("a few paper leaflets drift down slowly through the air of the empty assembly hall",
             "the leaflets turn softly in the air under the hall lights", "they settle on the wooden benches, the light stays steady to the end",
             "static wide shot", "only the leaflets move, slowly and gently", "paper rustle, hall echo"), hero=True)])
add(3, "ఓపెన్ మేగజైన్ ప్రకారం, ఇది నైంటీన్ ఎయిటీ సిక్స్‌లో జరిగింది.",
    "Open magazine prakaaram, idhi nineteen eighty six lo jarigindhi.", ["assembly"],
    [P(VB, "pan_left")])
add(3, "అతను గట్టిగా అరిచింది ఒక్కటే మాట... నన్ను బతికించండి.",
    "Athanu gattigaa arichindhi okkate maata... Nannu bathikinchandi.", ["assembly"],
    [S("a leaflet lying on a polished wooden assembly bench", "the leaflet rests still", setting=
       "a grand old Indian legislative hall", camera="close-up, 50 mm lens", label="MAKE ME ALIVE", label_te="నన్ను బతికించండి")])
add(3, "మార్షల్స్ అతన్ని బయటికి ఈడ్చుకెళ్ళారు. ఏడు గంటలు లోపల వేశారు.",
    "Marshals athanni bayatiki eedchukellaaru. Edu gantalu lopala vesaaru.", ["assembly"],
    scene=DOC("Reel Vs Real: Meet the 'Dead' Man Behind Pankaj Tripathi's Character in Kaagaz", TBI, "STATE ASSEMBLY",
              "To that effect, he even marched inside the State Assembly with a placard and shouted", "The Better India", "11 Jan 2021"), search=VB)
add(3, "అసెంబ్లీలో గొడవ చేసినవాడు, చనిపోయినవాడు ఎలా అవుతాడు?",
    "Assembly lo godava chesinavaadu, chanipoyinavaadu elaa avuthaadu?", ["assembly"],
    [S("an empty polished wooden bench in a grand assembly hall with scattered papers on the floor", "papers lie on the floor",
       setting="a grand old Indian legislative hall", camera="low wide shot, 24 mm lens")])
add(3, "ఒక్కసారి ఊహించండి. ఆ ఏడు గంటల జైలు, అతనికి ఒక గెలుపు.",
    "Okkasaari oohinchandi. Aa edu gantala jail, athaniki oka gelupu.", ["assembly"],
    [S("light falling through iron bars onto an empty wooden bench", "the bar shadows lie across the bench",
       setting="a small Indian lock-up room", light="warm light through bars", camera="medium shot, 35 mm lens")])
add(3, "ఎందుకంటే, చనిపోయినవాడిని ఎవరూ జైల్లో వేయరు కదా. జైలుకి వెళ్ళాడంటే బతికున్నట్టే.",
    "Endhukante, chanipoyinavaadini evaruu jaillo veyaru kadhaa. Jail ki vellaadante bathikunnatte.", [],
    [S("an open iron lock-up door with a big old padlock hanging open", "the padlock hangs open", camera="close-up, 50 mm lens",
       setting="a small Indian lock-up room", light="soft light")])
add(3, "కానీ పేపర్ మాత్రం మారలేదు. రిజిస్టర్‌లో అతను ఇంకా చనిపోయినవాడే.",
    "Kaani paper maathram maaraledhu. Register lo athanu inkaa chanipoyinavaade.", ["fought"],
    [S(LEDGER, "the same struck-out line, now faded with years", camera="top-down close-up, 50 mm lens", light="dim window light")])
add(3, "చనిపోయిన మనిషి ఎన్నికల్లో నిలబడితే? లాల్ బిహారీ అదే చేశాడు.",
    "Chanipoyina manishi ennikallo nilabadithe? Lal Bihari adhe chesaadu.", ["election"],
    [S("an old wooden ballot box with a wax seal on a table in a village school room", "a dusty beam of light falls on it",
       setting="a village school room used as a polling booth", camera="medium close-up, 50 mm lens", label="ELECTION",
       label_te="ఎన్నికలు")])
add(3, "టైమ్ కూడా రాసింది, అతను పార్లమెంట్‌కి పోటీ చేయాలని చూశాడని.",
    "Time kuudaa raasindhi, athanu parliament ki poti cheyaalani choosaadu.", ["election"],
    [S("a wall in a small north Indian town covered with faded old election posters without readable text", "one poster is peeling",
       setting="a small north Indian town lane", light="afternoon light", camera="medium shot, 35 mm lens")])
add(3, "ఓపెన్ రిపోర్ట్ ప్రకారం, నైంటీన్ ఎయిటీ ఎయిట్‌లో అలహాబాద్ నుంచి నిలబడ్డాడు.",
    "Open report prakaaram, nineteen eighty eight lo Allahabad nunchi nilabaddaadu.", ["election"],
    scene=MAP([(AZ, "AZAMGARH", 0.3), (ALD, "ALLAHABAD", 1.5), (AME, "AMETHI", 3.0)]), search=VIL)
add(3, "ఎవరి మీద పోటీకి దిగాడో తెలుసా? వి పి సింగ్ మీద.", "Evari meedha potiki dhigaado thelusaa? V P Singh meedha.", ["election"],
    [S("a crowd's paper flags and a stage with a microphone stand at an empty election ground at dusk",
       "the stage is empty", setting="a dusty election rally ground in north India", light="soft dusk light", camera="wide shot, 24 mm lens")])
add(3, "ఆ ఎన్నికల ఖర్చు కోసం, తన పేరు మీద ఉన్న ఆస్తిని అమ్మేశాడు.",
    "Aa ennikala kharchu kosam, thana peru meedha unna aasthini ammesaadu.", ["election"],
    [S("a small bundle of rupee notes and a sale deed paper tied with string", "the string is pulled tight",
       people="only two hands", camera="close-up, 50 mm lens")])
add(3, "రిజల్ట్ వచ్చింది. అతనికి దాదాపు వెయ్యి ఆరొందల ఓట్లు పడ్డాయి.", "Result vachindhi. Athaniki dhaadhaapu veyyi aarondhala votlu paddaayi.", ["election"],
    [S("heaps of paper ballots on a counting table under a tube light", "the heaps wait to be counted",
       setting="an Indian vote counting hall", camera="top-down shot, 35 mm lens", label="1,600 VOTES",
       label_te="వెయ్యి ఆరొందల ఓట్లు")])
add(3, "అంటే ఒక పెద్ద ఊరు ఊరంతా, ఒక చనిపోయిన మనిషికి ఓటేసినట్టు.",
    "Ante oka pedhdha ooru ooranthaa, oka chanipoyina manishiki votesinattu.", ["election"],
    [P(VIL, "pan_left")])
add(3, "నైంటీన్ ఎయిటీ నైన్‌లో అమేఠీలో, రాజీవ్ గాంధీ మీద కూడా నామినేషన్ వేశాడు.",
    "Nineteen eighty nine lo Amethi lo, Rajiv Gandhi meedha kuudaa nomination vesaadu.", ["election"],
    scene=CHECK("ELECTIONS", [("1988: అలహాబాద్, 1,600 ఓట్లు", True, 0.6), ("1989: అమేఠీ నామినేషన్", True, 2.2)]), search=VIL2)
add(3, "అతనికి గెలవాలని లేదు. అతనికి కావాల్సింది ఒక్కటే, ఒక ప్రభుత్వ కాగితం.",
    "Athaniki gelavaalani ledhu. Athaniki kaavaalsindhi okkate, oka prabhuthva kaagitham.", [],
    [S("a single official receipt paper held up to the light from a window", "the paper glows a little in the light",
       people="only two hands", camera="close-up, 50 mm lens")])
add(3, "నామినేషన్ పేపర్ ఒప్పుకుంటే, తాను బతికున్నాడని ప్రభుత్వమే ఒప్పుకున్నట్టు కదా.",
    "Nomination paper oppukunte, thaanu bathikunnaadani prabhuthvame oppukunnattu kadhaa.", [],
    [S("a stamped receipt pinned to a file", "the stamp ink shines", camera="macro close-up, 85 mm lens")])
add(3, "అయినా రెవెన్యూ రిజిస్టర్‌లో, అతని పేరు పక్కన అదే మాట. చనిపోయాడు. ఇంకేం చేయగలడు?",
    "Ayinaa revenue register lo, athani peru pakkana adhe maata. Chanipoyaadu. Inkem cheyagaladu?", ["fought"],
    [S(LEDGER, "the struck-out line in the register, covered by a thin layer of dust", camera="top-down close-up, 50 mm lens",
       label="STILL DEAD", label_te="ఇంకా చనిపోయినవాడే")])

# ---------------- chapter 4: not the only one ----------------
add(4, "ఇన్నేళ్ళ పోరాటంలో, ఊళ్ళు తిరుగుతూ, లాల్ బిహారీకి ఒక విషయం అర్థమైంది.",
    "Innella poraatamlo, oollu thiruguthuu, Lal Bihari ki oka vishayam arthamaindhi.", [],
    [F("india village evening", VIL2, "zoom_out")])
add(4, "ఈ దెబ్బ తనకి ఒక్కడికే కాదు. చాలా మందికి తగిలింది.",
    "Ee dhebba thanaki okkadike kaadhu. Chaalaa mandhiki thagilindhi.", ["victims"],
    [S("a row of worn sandals left outside the door of a small village meeting room", "the sandals lie in a row", setting=VILLAGE,
       light="soft daylight", camera="low close-up, 35 mm lens")])
add(4, "అతని మాటల్లో, ఎక్కువగా దెబ్బ తిన్నది విధవలు, జబ్బు పడినవాళ్ళు, అమాయకులు.",
    "Athani maatallo, ekkuvagaa dhebba thinnadhi vidhavalu, jabbu padinavaallu, amaayakulu.", ["victims"],
    [S("an old village woman in a white sari sitting on a charpai, seen from behind against a mud wall", "she sits still",
       people="an elderly village woman in a plain white sari, seen from behind, no face", setting=VILLAGE,
       light="soft evening light", camera="medium shot, 35 mm lens")])
add(4, "పల్టన్ యాదవ్ అనే రైతుని కూడా, అలాగే పేపర్ మీద చంపేశారు.",
    "Paltan Yadav ane raithuni kuudaa, alaage paper meedha champesaaru.", ["paltan"],
    [S("a ploughed field with an abandoned wooden plough lying in it", "the plough lies on its side", setting=VILLAGE,
       light="grey morning light", camera="wide shot, 28 mm lens")])
add(4, "భూమి పోయాక, బతకడానికి దారి లేక, అతను సాధువుగా మారిపోయాడు.",
    "Bhoomi poyaaka, bathakadaaniki dhaari leka, athanu saadhuvugaa maaripoyaadu.", ["paltan"],
    scene=CHECK("PALTAN YADAV", [("భూమి పోయింది", False, 0.6), ("సాధువుగా మారాడు", True, 2.0)]), search=VIL)
add(4, "మృతక్ సంఘంలోకి, మెల్లగా ఇలాంటి వాళ్ళు ఒక్కొక్కరుగా చేరడం మొదలుపెట్టారు.",
    "Mritak sanghamloki, mellagaa ilaanti vaallu okkokkarugaa cheradam modhalupettaaru.", ["sangh"],
    [P(VIL2, "zoom_in")])
add(4, "ఎంత మంది ఉన్నారో, లాల్ బిహారీకే సరిగ్గా తెలీదని టైమ్ రాసింది.",
    "Entha mandhi unnaaro, Lal Bihari ke sariggaa theleedhani Time raasindhi.", ["sangh"],
    [S("a thin notebook of names lying on a mat, its pages blank and unreadable", "the pages flutter in the breeze",
       setting=VILLAGE, camera="close-up, 50 mm lens")])
add(4, "ఈ పోరాటం కోర్టు దాకా వెళ్ళింది. అలహాబాద్ హైకోర్ట్ దాకా.",
    "Ee poraatam court dhaakaa vellindhi. Allahabad High Court dhaakaa.", ["nhrc"],
    [S("an old colonial-era Indian high court corridor with tall arches and stacked files", "files stacked on a bench",
       setting="a colonial-era Indian high court building", light="soft arched-window light", camera="deep wide shot, 24 mm lens")])
add(4, "జాతీయ మానవ హక్కుల కమిషన్ రికార్డుల్లో, ఈ మాటలు ఇప్పటికీ ఉన్నాయి.",
    "Jaatheeya maanava hakkula commission records lo, ee maatalu ippatikii unnaayi.", ["nhrc"],
    scene=DOC("NHRC: Important Intervention", NHRC, "ALMOST 2 DECADES",
              "who was, like many others, shown to be dead in the revenue records and it took him almost 2 decades"),
    search=VIL)
add(4, "రెండు వేల సంవత్సరంలో, ఈ కేసు ఆ కమిషన్ ముందుకి వచ్చింది.",
    "Rendu vela samvathsaramlo, ee case aa commission mundhuki vachindhi.", ["nhrc"],
    [S("a thick government case file tied with a red ribbon on a large desk", "the ribbon is being untied", people="only two hands",
       camera="close-up, 50 mm lens", label="2000")])
add(4, "కమిషన్ యూపీ అంతటా లెక్క అడిగింది. ఇలాంటి వాళ్ళు ఎంత మంది?",
    "Commission UP anthataa lekka adigindhi. Ilaanti vaallu entha mandhi?", ["count"],
    [S("many tied files stacked on a long table in a government record room", "dust floats above the stacks",
       setting="an Indian government record room with steel racks", camera="wide shot, 28 mm lens", motion="pan_right")])
add(4, "టూ థౌజండ్ సెవెన్ నాటికి, ఆ లెక్క మూడు వందల మూడు కేసులకి చేరింది.",
    "Two thousand seven naatiki, aa lekka moodu vandhala moodu case laki cherindhi.", ["count"],
    extra={"callout": "303 CASES"}, scene=CHECK("UTTAR PRADESH, 2007", [("303 కేసులు", True, 0.8), ("91 మంది ఉద్యోగుల మీద చర్యలు", True, 2.2)]), search=VIL)
add(4, "అంటే ఒక పెద్ద స్కూల్‌లో పిల్లలందరూ, పేపర్ మీద చనిపోయినట్టు.",
    "Ante oka pedhdha school lo pillalandharuu, paper meedha chanipoyinattu.", ["count"],
    [S("rows of empty wooden school benches in a big village school hall", "the benches are empty", setting=VILLAGE,
       light="soft daylight", camera="wide shot, 24 mm lens")])
add(4, "తొంభై ఒక్క మంది రెవెన్యూ ఉద్యోగుల మీద, చర్యలు మొదలయ్యాయి.",
    "Thombhai okka mandhi revenue udhyogula meedha, charyalu modhalayyaayi.", ["count"],
    [S("a row of office files each with a red tag on a steel rack", "one file is pulled halfway out", camera="medium shot, 50 mm lens",
       label="91 OFFICIALS", label_te="తొంభై ఒక్క మంది")])
add(4, "కానీ ఇవి బయటికొచ్చిన కేసులే. బయటికి రానివి ఎన్నో, ఎవరికీ తెలీదు.",
    "Kaani ivi bayatikochina case le. Bayatiki raanivi enno, evarikii theleedhu.", [],
    [P(VIL, "zoom_out")])
add(4, "ఈ లెక్కలన్నింటికీ మొదలు, ఆ ఒక్క మనిషి కోర్టుకి వెళ్ళడమే.",
    "Ee lekkalanninttikii modhalu, aa okka manishi court ki velladame.", ["nhrc"],
    [S("a single pair of worn leather sandals on the stone steps of an old court building", "the sandals rest on the step",
       setting="a colonial-era Indian court building's stone steps", light="morning light", camera="low close-up, 35 mm lens")])

# ---------------- chapter 5: born again on paper ----------------
add(5, "ఇప్పుడు మళ్ళీ లాల్ బిహారీ దగ్గరికి వెళ్దాం. నైంటీన్ నైంటీ ఫోర్.",
    "Ippudu mallii Lal Bihari dhaggariki veldhaam. Nineteen ninety four.", ["back"],
    [S("an old wall calendar on a lime-washed wall with only a few pages left", "a breeze moves the last pages",
       setting=OFFICE, camera="medium shot, 35 mm lens", label="1994")])
add(5, "ఒక విచారణ జరిగింది. అతన్ని బతికున్నట్టు ప్రకటించాలని, రిపోర్ట్ కూడా వచ్చింది.",
    "Oka vichaarana jarigindhi. Athanni bathikunnattu prakatinchaalani, report kuudaa vachindhi.", ["back"],
    [S("a typed report with an official seal lying on a desk", "the seal is pressed into the paper", camera="close-up, 50 mm lens")])
add(5, "కానీ సీన్ రివర్స్ అయ్యింది. ఆ ఫైల్ కనిపించకుండా పోయింది.",
    "Kaani scene reverse ayyindhi. Aa file kanipinchakundaa poyindhi.", ["back"],
    scene=CHECK("1994", [("విచారణ రిపోర్ట్", True, 0.5), ("ఫైల్ మాయం", False, 1.8)]), search=VIL2)
add(5, "ఈసారి లాల్ బిహారీ, ఊరంతా పోస్టర్లు అతికించాడు, కరపత్రాలు పంచాడు.",
    "Eesaari Lal Bihari, ooranthaa posterlu athikinchaadu, karapathraalu panchaadu.", ["back"],
    [S("hand-written paper posters pasted on a mud wall in a village lane, the writing not readable", "one poster flaps in the wind",
       setting=VILLAGE, light="morning light", camera="medium shot, 35 mm lens", weather="light breeze")])
add(5, "అందులో ఒకే మాట. తహసీల్దార్ ఆఫీస్‌ని, నేనే స్వాధీనం చేసుకుంటాను.",
    "Andhulo oke maata. Tahsildar office ni, nene swaadheenam chesukuntaanu.", ["back"],
    [S("the closed wooden door of a small district revenue office with a padlock", "the morning light falls on the door",
       setting="a small north Indian tehsil office building", camera="medium shot, 35 mm lens")])
add(5, "తర్వాత నెలలోనే, తహసీల్దార్ ఒక ఆర్డర్ మీద సంతకం పెట్టాడు.",
    "Tharvaatha nelalone, Tahsildar oka order meedha santhakam pettaadu.", ["back"],
    [S("an official order paper being stamped and signed on a desk", "the stamp comes down", people="only hands",
       camera="close-up, 50 mm lens",
       clip=("a hand lifts a rubber stamp from an ink pad above an official paper", "the stamp presses down on the paper and lifts",
             "the fresh ink mark shines, the light stays steady to the end", "static close-up",
             "only the hand and the stamp move, slowly", "stamp thud, fan hum"))])
add(5, "అందులో రాసింది ఒక్కటే. లాల్ బిహారీ, బతికే ఉన్నాడు.", "Andhulo raasindhi okkate. Lal Bihari, bathike unnaadu.", ["back"],
    [S(LEDGER, "a fresh line of ink written below the old struck-out line", camera="top-down close-up, 50 mm lens",
       light="bright morning window light", label="ALIVE", label_te="బతికే ఉన్నాడు")])
add(5, "హార్వర్డ్ యూనివర్సిటీ పేపర్ కూడా ఇదే రాసింది. నైంటీన్ నైంటీ ఫోర్‌లో, అధికారికంగా మళ్ళీ బతికాడు.",
    "Harvard University paper kuudaa idhe raasindhi. Nineteen ninety four lo, adhikaarikangaa mallii bathikaadu.", ["back"],
    scene=DOC("Ducks, sheep, and chickens, oh my!", HARV, "REINSTATED, 1994",
              "Bihari fought the Indian governmental bureaucracy for years before being reinstated, officially, as a living person in 1994.",
              "Harvard Gazette", "Oct 2003"), search=MEM)
add(5, "ఒక్క కాగితం, అతనికి మళ్ళీ ప్రాణం పోసింది.",
    "Okka kaagitham, athaniki mallii praanam posindhi.", ["years"],
    [S("one fresh official paper held in two hands against the morning sun", "the paper glows a little",
       people="only two hands of a man in a white kurta", setting=VILLAGE, light="morning sun", camera="close-up, 50 mm lens")])
add(5, "అంటే ఒక బిడ్డ పుట్టి, ఓటు వేసే వయసు వచ్చేంత టైమ్.",
    "Ante oka bidda putti, votu vese vayasu vachentha time.", ["years"],
    [S("a voter's ink-marked finger beside a ballot box", "the ink mark on the finger", people="only a hand",
       camera="macro close-up, 85 mm lens", label="18 YEARS")])
add(5, "లాల్ బిహారీకి భూమి తిరిగొచ్చింది. పద్దెనిమిది ఏళ్ళ పోరాటం తర్వాత.", "Lal Bihari ki bhoomi thirigochindhi. Padhdhenimidhi ella poraatam tharvaatha.", ["giveback"],
    [F("wheat field wind", VIL2, "pan_right")])
add(5, "అసలు ట్విస్ట్ ఇక్కడే ఉంది.", "Asalu twist ikkade undhi.", [],
    [S("a small wheat field at dusk with one young man in a white kurta standing at its edge, seen from far behind",
       "he stands still at the edge of the field", people="one small figure far away, seen from behind, no face", setting=VILLAGE,
       light="deep dusk", camera="wide shot, 24 mm lens")])
add(5, "ఆ భూమిని అతను ఎవరికి ఇచ్చాడో తెలుసా?", "Aa bhoomini athanu evariki icchaado thelusaa?", ["giveback"],
    [S("an old land document in an envelope held out by one hand towards another", "the envelope is between two hands",
       people="only two hands, no faces", setting=VILLAGE, light="soft dusk light", camera="close-up, 50 mm lens")])
add(5, "తనని పేపర్ మీద చంపేసిన, అదే చిన్నాన్నకి... తిరిగి ఇచ్చేశాడు.",
    "Thanani paper meedha champesina, adhe chinnaannaki... thirigi icchesaadu.", ["giveback"],
    [S("an open wooden village door at dusk with lamp light inside, an envelope resting on the doorstep",
       "the envelope rests on the doorstep", setting=VILLAGE, light="dusk, one oil lamp inside", camera="medium shot, 35 mm lens",
       label="GAVE IT BACK", label_te="తిరిగి ఇచ్చేశాడు",
       clip=("the oil lamp inside the open doorway flickers softly at dusk", "a light breeze moves the edge of the envelope on the doorstep",
             "a slow push in towards the doorway, the light stays steady to the end", "slow push in",
             "only the lamp flame and the envelope's edge move", "crickets, a distant temple bell"), hero=True)])
add(5, "టైమ్ మేగజైన్ ఈ విషయాన్ని, నైంటీన్ నైంటీ నైన్‌లోనే చాలా స్పష్టంగా రాసింది.",
    "Time magazine ee vishayaanni, nineteen ninety nine lone chaalaa spashtamgaa raasindhi.", ["giveback"],
    [S("an old magazine lying open on a wooden table beside a land register, its print blurred and unreadable", "the pages rest still",
       light="soft window light", camera="top-down shot, 35 mm lens")])
add(5, "ఇంకో రిపోర్ట్ కూడా అదే చెప్తోంది. బంధువులతో రాజీపడ్డాడు, భూమి వాళ్ళకే వదిలేశాడు.",
    "Inko report kuudaa adhe chepthondhi. Bandhuvulatho raajeepaddaadu, bhoomi vaallake vadhilesaadu.", ["giveback"],
    scene=DOC("Reel Vs Real: Meet the 'Dead' Man Behind Pankaj Tripathi's Character in Kaagaz", TBI, "KEEP THE LAND",
              "Now that he had accomplished his goal, he made peace with his relatives, and allowed them to keep the land.", "The Better India", "11 Jan 2021"), search=WELL)
add(5, "అతని కజిన్ పతిరామ్ మాటల్లో... మేం తప్పు చేశాం. కానీ ఇప్పుడు మేమంతా ఒక్కటే.",
    "Athani cousin Patiram maatallo... Mem thappu chesaam. Kaani ippudu memanthaa okkate.", ["giveback"],
    [S("two cups of tea on a charpai in a village courtyard in the evening", "steam rises from the cups", setting=VILLAGE,
       light="warm evening light", camera="close-up, 50 mm lens")])
add(5, "అంటే అతను పోరాడింది, ఒక బిఘా భూమి కోసం కాదు.",
    "Ante athanu poraadindhi, oka bigha bhoomi kosam kaadhu.", [],
    [P(VIL2, "pan_left")])
add(5, "తన పేరు కోసం. తాను బతికే ఉన్నానని, ప్రపంచం ఒప్పుకోవడం కోసం.",
    "Thana peru kosam. Thaanu bathike unnaanani, prapancham oppukovadam kosam.", [],
    [S("a man's hand writing a name with a fountain pen on a clean page", "the pen moves along the line",
       people="only a hand", camera="macro close-up, 85 mm lens")])
add(5, "ఒక్క మాటలో చెప్పాలంటే, అతను గెలిచింది భూమి కాదు... తన ఉనికి. మీరైతే ఆ భూమి వదిలేసేవాళ్ళా?",
    "Okka maatalo cheppaalante, athanu gelichindhi bhoomi kaadhu... thana uniki. Meeraithe aa bhoomi vadhilesevaallaa?", [],
    [S("the small wheat field at sunrise with mist lifting over it", "the first sunlight touches the wheat", setting=VILLAGE,
       light="soft sunrise", weather="light mist", camera="wide shot, 24 mm lens")])

# ---------------- chapter 6: all the way to Harvard ----------------
add(6, "ఇది ఇక్కడితో ఆగలేదు. ఈ వింత కథ, సముద్రాలు దాటి వెళ్ళింది.", "Idhi ikkaditho aagaledhu. Ee vintha katha, samudhraalu dhaati vellindhi.", [],
    scene=MAP([(AZ, "AZAMGARH", 0.4), ([-71.12, 42.37], "HARVARD, USA", 2.0)],
              routes=[{"from": AZ, "to": [-71.12, 42.37], "at": 1.0, "color": "#F59E0B", "dashed": True}]), search=MEM)
add(6, "టూ థౌజండ్ త్రీ. అమెరికాలోని హార్వర్డ్ యూనివర్సిటీలో, ఒక వింత అవార్డ్ ఫంక్షన్.",
    "Two thousand three. America loni Harvard University lo, oka vintha award function.", ["ig"],
    [P(MEM, "zoom_in"), P(SAND, "pan_left", cue="అవార్డ్")])
add(6, "దాని పేరు ఇగ్ నోబెల్. నోబెల్ ప్రైజ్‌కి ఒక సరదా పేరడీ లాంటిది.",
    "Dhaani peru Ig Nobel. Nobel prize ki oka saradhaa parody laantidhi.", ["ig"],
    [P(MEM2, "zoom_out")])
add(6, "ఆ ఏడాది శాంతి బహుమతి, ఎవరికి వెళ్ళిందో తెలుసా? లాల్ బిహారీకి.",
    "Aa edaadhi shaanthi bahumathi, evariki vellindho thelusaa? Lal Bihari ki.", ["ig"],
    [S("a small plain trophy on a dark wooden stage under one spotlight", "the trophy stands alone",
       setting="an old wooden university theatre stage", light="one warm spotlight", camera="medium close-up, 50 mm lens",
       label="IG NOBEL PEACE PRIZE", label_te="శాంతి బహుమతి")])
add(6, "చనిపోయాడని ప్రకటించినా, చురుగ్గా బతికినందుకు ఇచ్చారు, అని వాళ్ళ రికార్డు చెప్తోంది.",
    "Chanipoyaadani prakatinchinaa, churuggaa bathikinandhuku icchaaru, ani vaalla record chepthondhi.", ["ig"],
    scene=DOC("Ducks, sheep, and chickens, oh my!", HARV, "PEACE PRIZE",
              "The Peace Prize was awarded to an Indian man who lived for years as the living dead, literally.",
              "Harvard Gazette", "Oct 2003"), search=SAND)
add(6, "కానీ ఇక్కడ కూడా ఒక చిన్న ట్విస్ట్. అమెరికా అతనికి వీసా ఇవ్వలేదు.",
    "Kaani ikkada kuudaa oka chinna twist. America athaniki visa ivvaledhu.", ["ig"],
    scene=CHECK("IG NOBEL 2003", [("శాంతి బహుమతి", True, 0.6), ("అమెరికా వీసా", False, 2.0)]), search=MEM)
add(6, "అతని తరఫున, ఒక స్నేహితుడు స్టేజ్ ఎక్కి ఆ అవార్డ్ అందుకున్నాడు.",
    "Athani tharaphuna, oka snehithudu stage ekki aa award andhukunnaadu.", ["ig"],
    [P("Sanders theatre inside 3.JPG", "zoom_in")])
add(6, "ఒక చిన్న ఊరి చేనేత మనిషి పేరు, అలా ప్రపంచం అంతా తెలిసింది.",
    "Oka chinna oori chenetha manishi peru, alaa prapancham anthaa thelisindhi.", ["ig"],
    [P(SAND, "zoom_out")])
add(6, "ఇన్నేళ్ళు కాగితాల కోసం పోరాడిన మనిషిని, చివరికి ఆపింది కూడా ఒక కాగితమే.",
    "Innellu kaagithaala kosam poraadina manishini, chivariki aapindhi kuudaa oka kaagithame.", ["ig"],
    [S("an Indian passport and a single sheet of paper on a dark table under a lamp", "the lamp light falls on the paper",
       light="one warm lamp", camera="close-up, 50 mm lens")])
add(6, "ఇప్పుడు ఒక్కసారి ఆలోచించండి. ఇలాంటి వాళ్ళు ఈ రోజుకీ ఎంత మంది ఉన్నారు?",
    "Ippudu okkasaari aalochinchandi. Ilaanti vaallu ee rojukii entha mandhi unnaaru?", [],
    [F("india village sunset", VIL, "zoom_out")])
add(6, "సరైన లెక్క ఎవరికీ తెలీదు. ఈ కథలో ఇంకా తెరుచుకోని ఫైల్ అదే.",
    "Saraina lekka evarikii theleedhu. Ee kathalo inkaa therachukoni file adhe.", [],
    [S("a closed old file on a dusty shelf in a dim record room, tied with string", "dust lies on the closed file",
       setting="an Indian government record room with steel racks", light="dim light", camera="close-up, 50 mm lens")])
add(6, "ఒక మనిషి బతికున్నాడా లేదా, కొన్నిసార్లు ఒక ఆఫీసులో ఒక పెన్ను నిర్ణయిస్తుంది.",
    "Oka manishi bathikunnaadaa ledhaa, konnisaarlu oka office lo oka pennu nirnayisthundhi.", [],
    [S("a steel-nib pen resting on an open register in a quiet office at dusk", "the pen rests still", light="dusk window light",
       camera="macro close-up, 85 mm lens")])
add(6, "లాల్ బిహారీ అదే పెన్నుతో, అదే పేపర్లతో పోరాడాడు. పద్దెనిమిది ఏళ్ళు.",
    "Lal Bihari adhe pennutho, adhe paperlatho poraadaadu. Padhdhenimidhi ellu.", ["years"],
    [S("a young man in a white kurta walking along the edge of a wheat field at sunrise, seen far from behind",
       "he walks slowly along the field", people="one small figure far away, seen from behind, no face", setting=VILLAGE,
       light="soft sunrise", camera="wide shot, 24 mm lens", motion="zoom_out")])
add(6, "ప్రపంచం దాచిన ఇలాంటి నిజమైన కథల కోసం, మన ఛానెల్‌ని సబ్‌స్క్రైబ్ చేసుకోండి.",
    "Prapancham dhaachina ilaanti nijamaina kathala kosam, mana channel ni subscribe chesukondi.", [],
    [P(VIL2, "zoom_out")])
add(6, "మీకు తెలిసిన ఊళ్ళో ఇలాంటి కథ ఏదైనా ఉందా? కామెంట్‌లో చెప్పండి.",
    "Meeku thelisina oollo ilaanti katha edhainaa undhaa? Comment lo cheppandi.", [],
    [S("the small wheat field at sunset with a low mud ridge in front", "wind moves over the wheat", setting=VILLAGE,
       light="warm sunset", weather="light breeze", camera="wide shot, 24 mm lens",
       clip=("wind moves softly over the wheat in the small field at sunset", "the warm light lies on the low mud ridge",
             "a slow pull back from the field, the light stays steady to the end", "slow pull back",
             "only the wheat and the light move", "wind, evening birds"), hero=True)])

CLAIMS = {
    "alive": ("Lal Bihari told revenue officials he was alive when he found he was listed as dead; he said he stood before "
              "the official who told him he had died.", "fact", [TIME, OPEN],
              "I'm here. I'm alive, Lal Bihari told revenue officials after discovering he was listed as deceased in 1976."),
    "year": ("TIME gives 1976 as the year he was listed as deceased; other reports (BBC Science Focus) give 1975.",
             "disputed", [TIME, SCIF, OPEN],
             "In 1975, 20-year-old Lal Bihari Mritak from India found that he had been wrongly declared dead."),
    "years": ("It took him about 18 years (NHRC: almost two decades) to be accepted as alive and to get his land back.",
              "fact", [TIME, NHRC, HARV], ""),
    "tactics": ("To prove he was alive he sought arrest, tried to run for parliament, kidnapped the son of the uncle who had "
                "stolen his property, threw leaflets at legislators and demanded a widow's pension for his wife.",
                "fact", [TIME, OPEN, TBI],
                "tried to run for parliament, kidnapped the son of the uncle who had stolen his property, threatened murder,"),
    "pension": ("He had a widow's pension sought for his wife Karami; the reply did not mention him (his account to Open).",
                "fact", [TIME, OPEN], "and demanded a widow's pension for his wife."),
    "account": ("His own account to Open magazine: he needed certificates for a bank loan for his handloom business, the "
                "lekhpal told him he had died the year before, he first thought it a joke; his plot was one bigha "
                "(one-fifth of an acre).", "legend", [TIME, OPEN],
                "\u201cLal Bihari died last year,\u201d the lekhpal repeated."),
    "uncle": ("He was declared dead at the instigation of relatives who wanted his property; TIME names the uncle who "
              "had stolen his property; the land passed to relatives.", "fact", [HARV, TIME, OPEN, SCIF],
              "his uncle had bribed officials so that he could inherit a small plot of farmland."),
    "ploy": ("TIME quotes him: 'It is a clever ploy... You don't get your hands dirty by committing murder, and yet the "
             "person is as good as dead.'", "fact", [TIME, OPEN],
             "You don't get your hands dirty by committing murder, and yet the person is as good as dead."),
    "bribe": ("TIME: such a bribe to land records officials cost between $1 and $50; he told Open the price of his death "
              "was Rs 300.", "fact", [TIME, OPEN],
              "it costs between $1 and $50, depending on the size of the plot and the wealth of the farmer"),
    "place": ("It happened in Azamgarh district, Uttar Pradesh, where land is scarce; his village is Amilo.", "fact",
              [TIME, OPEN, NHRC], ""),
    "name": ("He added the word Mritak ('dead') to his name; Open dates it to 1980 and says he wrote letters with it.",
             "fact", [TIME, OPEN],
             "During that time, he added the word Mritak, or Dead, to his name and to prove that he was living sought arrest,"),
    "sangh": ("He founded the Association of Dead People (Mritak Sangh), in 1980 per Open, with no members but himself at "
              "first; other 'dead' people joined, and TIME says he was not sure how many members it had.", "fact",
              [TIME, HARV, OPEN, IMPR], ""),
    "kidnap": ("He took the uncle's son (Baburam, per his account to Open), took him to the cinema, no case was filed and the "
               "boy was sent home.", "legend", [TIME, OPEN, TBI], "\u201cI took him to a movie every day.\u201d"),
    "fought": ("He fought the bureaucracy for years while the records still showed him dead.", "fact", [HARV, TIME, NHRC],
               "Bihari fought the Indian governmental bureaucracy for years before being reinstated, officially, as a living person in 1994."),
    "assembly": ("He threw leaflets listing his complaints at legislators in the Uttar Pradesh assembly; Open dates it to "
                 "1986, says he shouted 'make me alive' and was held for seven hours.", "fact", [TIME, OPEN],
                 "threw leaflets listing his complaints at legislators in the state assembly"),
    "election": ("He tried to run for parliament (TIME); Open: he sold property to contest the 1988 Lok Sabha election from "
                 "Allahabad against V. P. Singh, got about 1,600 votes, and filed papers against Rajiv Gandhi in Amethi in 1989.",
                 "fact", [TIME, OPEN], ""),
    "victims": ("Most victims are widows, or the sick or simple, Lal Bihari told TIME; Open lists many other such cases.",
                "fact", [TIME, OPEN], "Most victims are widows, or someone sick or simple who are listed as dead, Lal Bihari says."),
    "paltan": ("Paltan Yadav was shown dead, lost his land and became a holy man (sadhu).", "fact", [TIME, OPEN],
               "Paltan Yadav became a sadhu after being shown dead."),
    "nhrc": ("The matter reached the Allahabad High Court through Lal Bihari 'Mritak'; the NHRC took it up on a petition of "
             "14 Feb 2000 and records that it took him almost two decades.", "fact", [NHRC, OPEN],
             "who was, like many others, shown to be dead in the revenue records and it took him almost 2 decades"),
    "count": ("By 2007 the cases of living landholders shown dead in UP revenue records counted 303; proceedings began "
              "against 91 revenue officials.", "fact", [NHRC, OPEN],
              "Proceedings have been initiated against 91 revenue officials"),
    "back": ("In 1994, after an inquiry file went missing and he threatened to capture the tehsil office, the tehsildar "
             "ordered him alive; Harvard Gazette: reinstated officially as a living person in 1994.", "fact", [HARV, OPEN, TIME],
             "Bihari fought the Indian governmental bureaucracy for years before being reinstated, officially, as a living person in 1994."),
    "giveback": ("When he recovered his land in 1994 he gave it back to the uncle who had stolen it (TIME); Open: he made "
                 "peace with his relatives and did not take back his land; cousin Patiram: 'We made a mistake. But we are one now.'",
                 "fact", [TIME, OPEN],
                 "Indeed, when Lal Bihari finally recovered his land in 1994, he gave it back to the very uncle who had stolen it."),
    "ig": ("He won the 2003 Ig Nobel Peace Prize at Harvard; he was denied a US visa and a friend/representative accepted "
           "it for him.", "fact", [HARV, IMPR],
           "Though Bihari was denied a visa to attend the ceremony, a representative attended and accepted the prize on his behalf."),
}

# quote_check can't open TIME or Open (both refuse scripted readers): their lines stay in `claim`, and `quote` holds a
# sentence from a page a program can read (The Better India, Harvard, NHRC, Science Focus), or nothing.
QUOTE = {
 "alive": "",
 "ploy": "",
 "victims": "",
 "paltan": "",
 "count": "",
 "sangh": "",
 "tactics": "Bihari kidnapped his uncle's son, expecting him to register a case.",
 "pension": "He also tried availing wife’s widow pension, but all in vain.",
 "account": "He applied for a loan to set it up, but when he approached the district administration",
 "bribe": "All it took was a bribe of Rs 300 for my uncle to usurp property,",
 "name": "He told Bihari to openly call himself mritak (the dead), and even use the term as a prefix to his name.",
 "kidnap": "However, when his uncle pressed no charges, he sent his cousin back.",
 "assembly": "To that effect, he even marched inside the State Assembly with a placard and shouted",
 "election": "In the following year, he fought against Rajiv Gandhi in Amethi.",
 "back": "Finally, on 30 June 1994, the district administration fixed the land records and rolled back his “dead” status.",
 "giveback": "Now that he had accomplished his goal, he made peace with his relatives, and allowed them to keep the land."
}
for _k, _q in QUOTE.items():
    _c, _st, _src, _old = CLAIMS[_k]
    if _q.startswith(('He ', 'Bihari', 'However', 'To that', 'In the following', 'Finally', 'All it', 'Now that', 'At the age')) and TBI not in _src:
        _src = _src + [TBI]
    CLAIMS[_k] = (_c, _st, _src, _q)

SHORTS = [  # (first beat narration start, last beat narration start, title, comment)
    ("చనిపోయిన మనిషి, ఒక పిల్లాడిని", "చివరికి ఆ పిల్లాడిని",
     "చనిపోయిన మనిషి చేసిన కిడ్నాప్! | Lal Bihari Mritak Story Telugu",
     "బతికున్నానని నిరూపించడానికి మీరైతే ఏం చేసేవాళ్ళు?"),
    ("బతికున్న భర్త, భార్యకి", "కానీ వచ్చిన జవాబులో",
     "బతికున్న భర్త... భార్యకి విధవ పెన్షన్?! | Dead On Paper Telugu",
     "ఆ జవాబులో అతని పేరు ఎందుకు లేదనుకుంటున్నారు?"),
    ("చనిపోయిన మనిషి ఎన్నికల్లో", "అయినా రెవెన్యూ రిజిస్టర్‌లో",
     "చనిపోయిన మనిషికి 1600 ఓట్లు! | Lal Bihari Election Story Telugu",
     "ఒక చనిపోయిన మనిషికి మీరు ఓటేస్తారా?"),
    ("లాల్ బిహారీకి భూమి తిరిగొచ్చింది", "ఒక్క మాటలో చెప్పాలంటే",
     "18 ఏళ్ళ పోరాటం... భూమి ఎవరికిచ్చాడు?! | Lal Bihari Mritak Telugu",
     "మీరైతే ఆ భూమి తిరిగి ఇచ్చేసేవాళ్ళా?"),
]


def build():
    beats, keymap, used = [], {}, {}
    for i, b in enumerate(B):
        beat = {"narration": b["te"], "narration_roman": b["ro"], "chapter": b["ch"], "search": b["search"],
                "visual_type": "ai_image"}
        if b["scene"]:
            beat["visual"] = f"{b['scene']['type']} graphic scene"
            beat["scene"] = b["scene"]
        else:
            first = b["shots"][0]
            beat["visual"] = (first["still"]["subject"][:120] if "still" in first
                              else f"real archive picture: {first['search'][5:]}")
            if "still" not in first:
                beat["search"] = first["search"]
            beat["shots"] = b["shots"]
        for sh in beat.get("shots", []):
            if "still" not in sh and "search" in sh and "footage" not in sh:
                n = used.get(sh["search"], 0)
                used[sh["search"]] = n + 1
                if n:
                    sh["search"] += f"#{(12 * n) % 48 + 6}"
        beat.update(b["extra"])
        beats.append(beat)
        for k in b["keys"]:
            keymap.setdefault(k, []).append(i)
    for k in CLAIMS:
        assert k in keymap, f"claim {k} has no beat"
    for k in keymap:
        assert k in CLAIMS, f"beat key {k} has no claim"
    claims = [{"claim": c, "beats": keymap[k], "status": st, "sources": src, "quote": q}
              for k, (c, st, src, q) in CLAIMS.items()]
    shorts = []
    for a, z, title, comment in SHORTS:
        fa = next(i for i, b in enumerate(beats) if b["narration"].startswith(a))
        fz = next(i for i, b in enumerate(beats) if b["narration"].startswith(z) and i >= fa)
        shorts.append({"from": fa, "to": fz, "title": title, "comment": comment})
    board = {
        "topic": "Lal Bihari Mritak, alive but dead on paper for 18 years",
        "category": "history",
        "focus": "person",
        "angle": ("A young weaver from Amilo in Azamgarh district finds in the mid-1970s that the land register lists him as "
                  "dead, so that his uncle could take his small plot. For about 18 years he tries everything to prove he is "
                  "alive: he adds 'Mritak' (dead) to his name, founds an Association of Dead People, seeks arrest, takes his "
                  "uncle's son, has a widow's pension sought for his wife, throws leaflets in the UP assembly, stands for "
                  "election. In 1994 he is declared alive; the NHRC later counts 303 such cases in UP. The twist: he gave "
                  "the land back to the uncle who had stolen it. Ending: the Ig Nobel Peace Prize 2003, which he could not "
                  "collect because the US refused him a visa."),
        "title": "18 ఏళ్ళు బతికే ఉన్నాడు... కానీ పేపర్ మీద శవం! | Lal Bihari Mritak Dead Man Telugu",
        "title_b": "బతికున్నానని నిరూపించడానికి 18 ఏళ్ళ పోరాటం! | Alive But Dead On Paper Story Telugu",
        "search_te": "లాల్ బిహారీ మృతక్ కథ, బతికుండగానే చనిపోయినట్టు రికార్డు",
        "thumbnail_text": "బతికే ఉన్నా|చనిపోయాడట?!",
        "thumbnail_visual": ("an old cloth-bound Indian land register open on a wooden office table, one handwritten line "
                             "struck through with ink, a steel pen lying across it, soft window light; one clear detail: "
                             "the single struck-out line"),
        "thumbnail_badge": "నిజమైన కథ",
        "thumbnail_variants": [
            {"text": "తన చావు ధర|300 రూపాయలు!", "visual": "three old folded rupee notes on a land register under one lamp"},
            {"text": "భూమి వచ్చింది|ఎవరికిచ్చాడు?", "visual": "a small wheat field at dusk with an envelope on a village doorstep"},
        ],
        "thumbnail_design": {
            "subject": ("close-up photograph of an old cloth-bound Indian land register lying open, faded handwritten columns, "
                        "one line struck through with blue-black ink and a steel pen lying across it, whole inside the frame, "
                        "plain dark background, ordinary soft window light from the side"),
            "subject_style": "photo",
            "scene": ("real photograph of a flat north Indian village in Uttar Pradesh in daylight: mud-brick houses, trees and "
                      "a dirt lane, wide angle, a calm open sky on the right"),
            "big": [["DEAD ", "white"], ["ON PAPER", "yellow"]],
            "label": "బతికున్నా DEAD ఎలా?",
            "tag": "UTTAR PRADESH | 1976",
            "chips": [["18 YRS", "TO PROVE ALIVE"], ["303", "SUCH CASES"]],
            "photos": [
                {"search": f"File:{VIL}", "title_has": "Village Scene - Mau - Chitrakoot",
                 "caption": "UTTAR PRADESH VILLAGE"},
                {"search": f"File:{VB}", "title_has": "Lucknow Vidhan Bhawan", "caption": "UP ASSEMBLY, LUCKNOW"},
            ],
        },
        "description": [
            ("ఉత్తరప్రదేశ్‌లోని ఆజంగఢ్ జిల్లా అమిలో ఊరికి చెందిన లాల్ బిహారీ, బతికే ఉన్నా... రెవెన్యూ రిజిస్టర్‌లో "
             "చనిపోయినట్టు రాశారు. అతని చిన్న భూమిని బంధువులు కాజేయడానికే ఇది జరిగింది. తాను బతికే ఉన్నానని "
             "నిరూపించడానికి అతనికి దాదాపు పద్దెనిమిది ఏళ్ళు పట్టింది."),
            ("పేరు పక్కన 'మృతక్' అని పెట్టుకోవడం, చనిపోయిన వాళ్ళ సంఘం పెట్టడం, అసెంబ్లీలో కాగితాలు విసరడం, ఎన్నికల్లో "
             "నిలబడటం... నైంటీన్ నైంటీ ఫోర్‌లో మళ్ళీ బతికాడు. కానీ తిరిగొచ్చిన భూమితో అతను ఏం చేశాడో, ఇగ్ నోబెల్ "
             "బహుమతి కథ ఏంటో ఈ వీడియోలో ఉంది."),
            ("The true story of Lal Bihari 'Mritak' of Azamgarh, Uttar Pradesh, told in Telugu: listed as dead in the land "
             "records in the mid-1970s (TIME gives 1976) so that relatives could take his plot, he spent about 18 years "
             "proving he was alive: he added 'Mritak' (dead) to his name, founded the Association of Dead People, sought "
             "arrest, threw leaflets in the UP assembly and stood for election. He was declared alive in 1994 and gave the "
             "land back to the uncle who had taken it. The NHRC later counted 303 such cases in Uttar Pradesh; in 2003 he "
             "won the Ig Nobel Peace Prize. Strongest sources: TIME (19 Jul 1999), Harvard Gazette (Oct 2003), the National "
             "Human Rights Commission of India, Open magazine (2009)."),
        ],
        "tags": ["Lal Bihari", "Lal Bihari Mritak", "Lal Bihari Mritak Telugu", "dead on paper", "living dead India",
                 "Mritak Sangh", "Association of Dead People", "Azamgarh", "Uttar Pradesh true story", "Kaagaz real story",
                 "Ig Nobel Peace Prize 2003", "true story Telugu", "real life story Telugu", "Telugu documentary", "Telugu facts"],
        "chapters": ["బతికే ఉన్నాను సార్", "పేపర్ మీద చావు", "బతికున్నానని ఎలా చెప్పాలి?", "అసెంబ్లీ, ఎన్నికలు",
                     "అతను ఒక్కడే కాదు", "మళ్ళీ పుట్టిన రోజు", "హార్వర్డ్ దాకా"],
        "sources": [
            {"title": "TIME (19 Jul 1999): Plight of the Living Dead", "url": TIME},
            {"title": "Harvard Gazette (Oct 2003): Ig Nobel Prizes report", "url": HARV},
            {"title": "National Human Rights Commission of India: Important Intervention", "url": NHRC},
            {"title": "Open magazine (2009): The Living Dead", "url": OPEN},
            {"title": "Improbable Research: Ig Nobel winners", "url": IMPR},
            {"title": "BBC Science Focus: Can you be declared alive?", "url": SCIF},
        ],
        "comment": "బతికే ఉన్నానని నిరూపించాల్సి వస్తే, మీరు ముందు ఏ పేపర్ చూపిస్తారు? కామెంట్‌లో చెప్పండి.",
        "queue_order": 2,
        "claims": claims,
        "shorts": shorts,
        "clip_board": SLUG,
        "beats": beats,
    }
    out = ROOT / "boards" / "queue" / f"{SLUG}.json"
    out.write_text(json.dumps(board, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out, len(beats), "beats", sum(len(b["narration"].split()) for b in beats), "words")


if __name__ == "__main__":
    build()
