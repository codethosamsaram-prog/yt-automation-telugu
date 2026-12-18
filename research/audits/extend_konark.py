"""Lengthen boards/queue/konark.json to 10+ min for the Kiran voice (owner 2026-12-18).

The Kiran AI voice reads ~1.95 words/s incl. cards, so the 1,015-word script would render ~8.7 min. This adds 34 beats
built ONLY from sources opened in this session (2026-12-18):
  - L.S.S. O'Malley, Bengal District Gazetteers: Puri (1908), "Konarak" pp.271-284, archive.org djvu text (STRONG):
    Konakona inscriptions, Sivai Santra and the Raghab fish, the barkoli fruit, the curse on the porch, Ain-i-Akbari
    (12 years' revenue), iron girders 12-21 ft and Arnott's broken girder, fall theories, image moved to Puri in 1627,
    the sun pillar, Magha Saptami fair at the Chandrabhaga pool, the sea 1.5 miles away.
  - K.S. Behera, Konark: The Black Pagoda (Publications Division, Govt of India, 2005), archive.org djvu text
    (STRONG): Madala Panji legend of Sivai Santra (and the same Chandragupta legend), Dharmapada and the barakoli fruit,
    dry masonry with iron dowels and wrought-iron beams, Mahmud bin Amir Wali's 1626 "loadstone", the 1628 measurement
    and the "chumbaka luha dharana" iron rod, the Aruna pillar moved to Puri's Lion Gate.
  - Dhakla et al., "Historical footprints of iron metallurgy works in ancient India", Indian Journal of Traditional
    Knowledge 24(9), 2025, doi:10.56042/ijtk.v24i9.17079 (STRONG): beams 5.5-6.4 m, wrought iron, only surface rust.
  - Sahapedia, "Konark Sun Temple: A Unique Marriage of Form and Concept" (second source): iron cramps and dowels,
    built on the shoreline, Aruna Stambha now at Puri, Magha seventh-day dips in the Chandrabhaga pool.
  - OdishaTV, 25 Feb 2022 (second source): the beams "haven't corroded much even after 800 years".
Britannica, whc.unesco.org and pmc.ncbi.nlm.nih.gov returned 403/captcha to this session; magazines.odisha.gov.in failed
TLS. Facts get a STRONG source + a second independent site; items only the gazetteer or Behera report are told as
legends with అంటారు / చెబుతారు / కథ. Also turns 10 clip-free beats into checklist/document graphics (runs of
26 and 29 beats had none) and adds the gazetteer to the Black Pagoda and 1903-sand claims. No new clips (the board keeps its 18); 0 clips were made, so beats go anywhere.
    python3.13 research/audits/extend_konark.py && python3.13 -m ytauto.writer boards/queue/konark.json
"""

import copy
import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "boards" / "queue" / "konark.json"
GAZ = "https://archive.org/details/in.ernet.dli.2015.206884"
BEH = "https://archive.org/details/konarkblackpagod00behe"
IJTK = "https://doi.org/10.56042/ijtk.v24i9.17079"
SAHA = "https://sahapedia.org/konark-sun-temple-unique-marriage-of-form-and-concept"
OTV = "https://odishatv.in/news/miscellaneous/union-steel-minister-in-awe-of-800-year-old-iron-beams-in-konark-sun-temple-171421"

b = json.loads(P.read_text(encoding="utf-8"))
assert len(b["beats"]) == 103, "already extended?"
beats = b["beats"]
COAST = beats[21]["shots"][0]["still"]     # 13th-century carvers on the coast
SITE = beats[45]["shots"][0]["still"]      # construction site
HALL = beats[85]["shots"][0]["still"]      # inside the jagamohana
COURT = beats[10]["shots"][0]["still"]     # Eastern Ganga court
AVOID = COAST["avoid"]

CARVERS = ("13th-century Odia stone carvers: lean bare-chested men in knee-length off-white dhotis, cloth headbands, "
           "iron chisels and wooden mallets")
OFFICER = ("Sivai Santra: a 13th-century Odia royal officer in his 40s, white cotton turban, long white angarkha, "
           "gold ear studs, sandal tilak, a cloth sash")
TEMPLE_NOW = ("the Konark Sun Temple today: the great dark-stone pyramidal porch (jagamohana) on a high carved plinth with "
              "giant stone wheels, the ruined base of the fallen tower behind it, green lawns, casuarina trees")


def shot(base, subject, moment, people, camera, details, motion="zoom_in", light=None, setting=None, avoid_extra="",
         grade=None, weather=None, label=None):
    s = copy.deepcopy(base)
    s.update({"subject": subject, "moment": moment, "people": people, "camera": camera, "details": details})
    for k, v in (("light", light), ("setting", setting), ("grade", grade), ("weather", weather)):
        if v:
            s[k] = v
    if avoid_extra:
        s["avoid"] = AVOID + ", " + avoid_extra
    out = {"still": s, "motion": motion}
    if label:
        out["label"] = label
    return out


def beat(te, roman, ch, visual, shots=None, scene=None, search="Konark Sun Temple"):
    x = {"narration": te, "narration_roman": roman, "chapter": ch, "search": search,
         "visual_type": "ai_image", "visual": visual}
    if scene:
        x["scene"] = scene
    else:
        x["shots"] = shots
    return x


ADD = {
    13: [
        (beat("గంగ రాజుల శాసనాల్లో ఈ ఊరి పేరు... కోణకోణ అని కనిపిస్తుందని చరిత్రకారులు చెబుతారు.",
              "Ganga raajula shaasanaallo ee oori peru... Konakona ani kanipisthundhani charithrakaarulu chebuthaaru.", 1,
              "document: the 1908 Puri gazetteer on the Konakona inscriptions",
              scene={"type": "document", "fact": {
                  "title": "Bengal District Gazetteers: Puri (1908), Konarak",
                  "source": "L.S.S. O'Malley, Bengal District Gazetteers: Puri (1908), p.272",
                  "headline": "శాసనాల్లో 'కోణకోణ'",
                  "paragraphs": ["All records agree in ascribing the erection of the temple to king Narasinhadeva, who ruled from A. D. 1238 to 1264.",
                                 "Inscriptions record the fact that he built a temple to the sun-god at Konakona"],
                  "highlight": ["built a temple to the sun-god at Konakona"]}}), "name"),
    ],
    20: [
        (beat("మాదళ పాంజి అనే పూరీ ఆలయ చరిత్ర కథ ప్రకారం... పని బాధ్యత శివాయి సాంత్ర అనే అధికారిది.",
              "Maadhala Paanji ane Puri aalaya charithra katha prakaaram... pani baadhyatha Shivaayi Saanthra ane adhikaaridhi.", 1,
              "the royal officer Sivai Santra receiving the king's order",
              [shot(COURT, "a royal officer bowing before the king and receiving a palm-leaf order",
                    "the king hands him the order to build the sun temple", OFFICER + "; the king in a gold crown behind",
                    "medium shot, 50 mm lens", "a palm-leaf scroll tied with red thread, brass lamps, silk canopies")]), "sivai"),
        (beat("కానీ నీళ్ల మడుగు మధ్యలో వేసిన రాళ్లన్నీ... మాయమైపోయేవట! పని ముందుకు కదల్లేదు.",
              "Kaani neella madugu madhyalo vesina raallanni... maayamaipoyevata! Pani mundhuku kadhalledhu.", 1,
              "workers throwing big stones into the middle of a lotus pond",
              [shot(COAST, "workers heaving big cut stones into the middle of a wide lotus-covered pond", "a stone splashing and sinking",
                    CARVERS, "wide shot, 28 mm lens", "lotus leaves, ripples, ropes and rafts, a worried officer on the bank",
                    setting="a marshy lotus pond near the Odisha coast in the 13th century, dunes and palms around it",
                    motion="pan_right")]), "sivai"),
        (beat("ఒక రోజు ఒక ముసలావిడ వేడి పాయసం ఇచ్చింది... ఆయన మధ్యలో చేయి పెట్టి కాల్చుకున్నాడట.",
              "Oka roju oka musalaavida vedi paayasam ichchindhi... aayana madhyalo cheyi petti kaalchukunnaadata.", 1,
              "checklist: the old woman's hot plate lesson",
              scene={"type": "checklist", "checklist": {"title": "వేడి పాయసం పాఠం", "items": [
                  {"text": "మధ్యలో చేయి: చుర్రుమంది", "ok": False, "at": 2.2},
                  {"text": "అంచుల నుంచి: చల్లగా", "ok": True, "at": 4.2}]}}), "sivai"),
        (beat("అప్పుడామె అందట... మధ్యలో కాదు నాయనా, అంచుల నుంచి మొదలుపెట్టు!",
              "Appudaame andhata... madhyalo kaadhu naayanaa, anchula nunchi modhalupettu!", 1,
              "the old woman pointing to the edge of the plate",
              [shot(COAST, "the old woman pointing to the cool edge of the leaf plate, smiling knowingly",
                    "the officer suddenly understands", "an old Odia woman in a red-bordered cotton saree; " + OFFICER,
                    "close-up on her face and hand, 85 mm lens", "the leaf plate, steam, lamp light on her wrinkles",
                    setting="a village hut doorway near Konark in the 13th century", light="warm evening lamp light")]), "sivai"),
        (beat("అంచుల నుంచి రాళ్లు వేస్తే పునాది నిలిచిందని కథ... ఇదే కథ చంద్రగుప్తుడి గురించీ ఉందట!",
              "Anchula nunchi raallu vesthe punaadhi nilichindhani katha... idhe katha Chandhraguptudi gurinchee undhata!", 1,
              "stones laid from the edges of the pond, a foundation rising",
              [shot(SITE, "rows of cut stones laid inward from the edges of a pond, a solid platform rising out of the water",
                    "the foundation finally holds", CARVERS, "high wide shot, 24 mm lens",
                    "lotus leaves pushed aside, wet stones, ropes, men cheering", motion="zoom_out")]), "sivai"),
    ],
    42: [
        (beat("కానీ ఈ రాళ్లను పట్టి ఉంచింది... సిమెంట్ కాదు, సున్నం కూడా కాదు!",
              "Kaani ee raallanu patti unchindhi... cement kaadhu, sunnam kooda kaadhu!", 2,
              "two huge dressed stones meeting with a hairline joint",
              [shot(SITE, "two huge dressed khondalite blocks fitted together with a joint as thin as a hair",
                    "a carver runs his thumb along the invisible joint", CARVERS, "macro close-up, 100 mm lens",
                    "no mortar at all, polished stone faces, chisel marks at the edges", label="NO MORTAR")]), "dry"),
        (beat("రాళ్లను ఎంత నున్నగా చెక్కారంటే అతుకులే కనిపించవు... మధ్యలో ఇనుప మేకులు మాత్రమే.",
              "Raallanu entha nunnagaa chekkaarante athukule kanipinchavu... madhyalo inupa mekulu maathrame.", 2,
              "an iron dowel being set between two stones",
              [shot(SITE, "a blacksmith's iron dowel being hammered into a slot between two stone blocks",
                    "the mallet strikes the iron cramp", CARVERS + ", a blacksmith with a leather apron",
                    "close-up, 50 mm lens", "a glowing forge behind, iron cramps, stone dust, sparks")]), "dry"),
        (beat("పైకప్పుల కింద... దాదాపు పద్దెనిమిది నుంచి ఇరవై ఒక్క అడుగుల పొడవైన ఇనుప దూలాలు పెట్టారు!",
              "Paikappula kindha... dhaadhaapu paddhenimidhi nunchi iravai okka adugula podavaina inupa dhoolaalu pettaaru!", 2,
              "a giant iron beam being lifted into place",
              [shot(SITE, "dozens of men hauling a giant dark iron beam up an earthen ramp on log rollers",
                    "the beam about to slide under a stone ceiling", CARVERS, "low-angle wide shot, 24 mm lens",
                    "a long rectangular forged iron beam, ropes, log rollers, sweat, dust", label="IRON BEAMS")]), "beams"),
        (beat("రెండు వేల ఇరవై ఐదు నాటి ఒక పరిశోధన పత్రం చెబుతోంది... అది చేత ఇనుము.",
              "Rendu vela iravai aidu naati oka parishodhana pathram chebuthondhi... adhi chetha inumu.", 2,
              "document: the 2025 journal paper on the Konark iron beams",
              scene={"type": "document", "fact": {
                  "title": "Historical footprints of iron metallurgy works in ancient India",
                  "source": "Indian Journal of Traditional Knowledge 24(9), 2025, doi:10.56042/ijtk.v24i9.17079",
                  "headline": "కోణార్క్ ఇనుప దూలాలు",
                  "paragraphs": ["The iron beams are considerably large, measuring between 5.5 and 6.4 meters in length",
                                 "The iron employed in the beams of the Konark Sun Temple has been conclusively identified as wrought iron."],
                  "highlight": ["conclusively identified as wrought iron"]}}), "beams"),
        (beat("ఎనిమిది వందల ఏళ్లు సముద్రపు ఉప్పు గాలిలో ఉన్నా... అవి పెద్దగా తుప్పు పట్టలేదు!",
              "Enimidhi vandhala ellu samudhrapu uppu gaalilo unnaa... avi peddhagaa thuppu pattaledhu!", 2,
              "an old iron beam lying near the temple, only lightly rusted",
              [shot(SITE, "an 800-year-old forged iron beam lying on a stone platform near the temple, only a thin skin of rust",
                    "salt wind blowing sand across it", "no people visible", "low-angle close shot, 35 mm lens",
                    "visible weld lines and hammer marks, thin brown surface rust, grey metal beneath",
                    setting=TEMPLE_NOW, weather="humid sea breeze, light haze", motion="pan_left")]), "rust"),
        (beat("ఒక దూలం విరిగితే... లోపల చిన్న ఇనుప ముక్కల్ని ఇటుకల్లా పేర్చి అతికించారని తేలిందని పాత గెజెటీర్ అంటుంది.",
              "Oka dhoolam virigithe... lopala chinna inupa mukkalni itukallaa perchi athikinchaarani thelindhani paatha gazetteer antundhi.", 2,
              "the broken end of an iron girder showing small pieces stacked like bricks",
              [shot(SITE, "the broken end of a huge iron girder: small square iron bars stacked like bricks, gaps between them",
                    "a British-era engineer peering into the fracture", "a 1900s British engineer in a khaki suit and sola topee",
                    "extreme close-up, 100 mm lens", "a fractured iron cross-section, voids, polished outer skin",
                    grade="slightly desaturated period tones, soft film grain")]), "girder"),
    ],
    49: [
        (beat("కథ ప్రకారం, తండ్రిని ఎప్పుడూ చూడని ఆ పిల్లాడికి... తల్లి ఒక బరకోలి పండు ఇచ్చిందట.",
              "Katha prakaaram, thandrini eppudoo choodani aa pillaadiki... thalli oka Barakoli pandu ichchindhata.", 3,
              "a mother giving her son a small fruit at the courtyard tree",
              [shot(COAST, "a mother placing a small round barkoli (jujube) fruit in her 12-year-old son's hand under a tree",
                    "she sends him to find his father", "an Odia mother in her 30s in a plain cotton saree with sindoor; "
                    "a thin 12-year-old boy in a short dhoti with a cloth bundle", "medium close shot, 50 mm lens",
                    "a jujube tree in a mud-walled courtyard, a clay pot, morning light",
                    setting="a village courtyard in 13th-century Odisha")]), "barkoli"),
        (beat("ఆ పండు ఏ చెట్టుదో... మీ నాన్న ఒక్కడే గుర్తుపడతాడు అని చెప్పిందట.",
              "Aa pandu e chettudho... mee naanna okkade gurthupadathaadu ani cheppindhata.", 3,
              "the boy holding up the fruit before the master craftsman",
              [shot(SITE, "a boy holding up a small fruit before a grey-bearded master craftsman at the temple site",
                    "the old man recognises it, eyes filling with tears", "Bisu Maharana: an Odia master carver in his 50s, "
                    "grey beard, white headcloth, dhoti; the 12-year-old boy", "medium two-shot, 50 mm lens",
                    "stone dust, chisels, the half-built temple behind")]), "barkoli"),
    ],
    53: [
        (beat("ఇంకో పాత కథనం ప్రకారం... ఆ తర్వాత ఈ పని మీదే శాపం పడిందని కూడా అంటారు.",
              "Inko paatha kathanam prakaaram... aa tharvaatha ee pani meedhe shaapam padindhani kooda antaaru.", 3,
              "dark storm clouds over the half-finished temple",
              [shot(SITE, "dark storm clouds gathering over the half-finished stone temple on the shore",
                    "the work site suddenly empty and silent", "no people visible", "wide shot, 24 mm lens",
                    "abandoned scaffolds, ropes flapping, a lone chisel on a stone",
                    weather="a gathering storm over the sea", light="dim grey storm light", motion="zoom_out")]), "curse"),
    ],
    67: [
        (beat("మరి ఈ అయస్కాంతం కథ అసలు ఎక్కడ పుట్టింది? దానికీ ఒక జాడ ఉంది.",
              "Mari ee ayaskaantham katha asalu ekkada puttindhi? Dhaanikee oka jaada undhi.", 4,
              "an old travel book open on a desk",
              [shot(COURT, "an old Persian travel manuscript open on a wooden desk, a drawing of a temple tower in the margin",
                    "a candle flickers over the page", "no people visible", "top-down close-up, 50 mm lens",
                    "calligraphy, an ink pot, a reed pen, a brass astrolabe", avoid_extra="readable text")]), "wali"),
        (beat("పదహారు వందల ఇరవై ఆరులో... మహమూద్ బిన్ అమీర్ వలీ అనే యాత్రికుడు ఈ గుడికి వచ్చాడు.",
              "Padhahaaru vandhala iravai aarulo... Mahmood bin Ameer Wali ane yaathrikudu ee gudiki vachchaadu.", 4,
              "a 17th-century traveller from Balkh arriving at the ruined temple",
              [shot(COAST, "a 17th-century Central Asian traveller on horseback stopping before the dark, partly ruined temple",
                    "he looks up at the tower in wonder", "a traveller in his 40s in a long robe, turban and riding boots, "
                    "with a local Odia guide in a dhoti", "wide shot, 28 mm lens", "the horse, saddlebags, a palm tree",
                    setting="the Konark temple in the 1620s: dark stone tower partly broken, sand dunes around it")]), "wali"),
        (beat("గుడి పైభాగంలో వంద మణుగుల అయస్కాంత రాయి ఉందని... తన పుస్తకంలో రాశాడని బెహెరా అంటారు.",
              "Gudi paibhaagamlo vandha manugula ayaskaantha raayi undhani... thana pusthakamlo raashaadani Behera antaaru.", 4,
              "the traveller writing in his book by lamplight",
              [shot(COURT, "the traveller writing in his book by an oil lamp, glancing out at the dark tower",
                    "his pen pauses on the word for loadstone", "a 17th-century Central Asian traveller in a long robe and turban",
                    "medium close shot, 50 mm lens", "an oil lamp, an ink pot, the night sky and tower through a window",
                    setting="a 17th-century travellers' rest house near Konark")]), "wali"),
        (beat("పదహారు వందల ఇరవై ఎనిమిదిలో గుడిని కొలిచారు... అప్పుడు శిఖరం మీద ఏముంది?",
              "Padhahaaru vandhala iravai enimidhilo gudini kolichaaru... appudu shikharam meedha emundhi?", 4,
              "checklist: what the 1628 measurement found on top",
              scene={"type": "checklist", "checklist": {"title": "1628 కొలత: శిఖరం పైన", "items": [
                  {"text": "రాతి కలశం", "ok": False, "at": 1.2},
                  {"text": "తామర శిఖ", "ok": False, "at": 2.6},
                  {"text": "ఇనుప కడ్డీ", "ok": True, "at": 4.0}]}}), "rod"),
        (beat("ఆ ఇనుప కడ్డీ పేరే చుంబక లోహ ధారణ... అంటే అయస్కాంత ఇనుప కడ్డీ!",
              "Aa inupa kaddee pere Chumbaka Loha Dhaarana... ante ayaskaantha inupa kaddee!", 4,
              "a tall iron rod rising from the broken top of the tower",
              [shot(COAST, "a tall dark iron rod sticking up from the broken stone top of a temple tower against the sky",
                    "seabirds circling it", "no people visible", "low-angle telephoto shot, 200 mm lens",
                    "broken amalaka stones, the iron rod, clouds", label="IRON ROD",
                    setting="the top of the ruined Konark tower in the 1620s")]), "rod"),
        (beat("కలశాన్ని పట్టి ఉంచిన ఆ కడ్డీని చూసే... జనం అయస్కాంతం కథ అల్లారని బెహెరా అంటారు.",
              "Kalashaanni patti unchina aa kaddeeni choose... janam ayaskaantham katha allaarani Behera antaaru.", 4,
              "villagers looking up at the rod and whispering",
              [shot(COAST, "villagers at the foot of the ruined tower pointing up at the iron rod and whispering",
                    "a story being born", "17th-century Odia villagers: men in dhotis and shoulder cloths, a woman in a saree",
                    "low-angle medium-wide shot, 28 mm lens", "the iron rod far above, sand, broken stones",
                    setting="the ruined Konark temple in the 1600s, sand dunes around it")]), "rod"),
        (beat("ఇన్ని ఇనుప దూలాలు ఉన్న గుడిలో... అంత పెద్ద అయస్కాంతం ఉండేదన్న కథ నిలవదని కూడా ఆయన అంటారు.",
              "Inni inupa dhoolaalu unna gudilo... antha peddha ayaskaantham undedhanna katha nilavadhani kooda aayana antaaru.", 4,
              "the iron beams inside the temple",
              [shot(HALL, "long iron beams running under the stone ceiling of a dark temple hall", "a shaft of light along them",
                    "no people visible", "low-angle wide shot, 24 mm lens", "rusted iron beams, carved stone, dust in the light",
                    motion="pan_right")]), "rod"),
    ],
    73: [
        (beat("దీని ఖర్చు ఒడిశాకు పన్నెండేళ్లు వచ్చిన ఆదాయం అని... ఐన్ ఎ అక్బరీ అంటుంది.",
              "Dheeni kharchu Odishaaku pannendellu vachchina aadhaayam ani... Ain e Akbari antundhi.", 5,
              "a Mughal scribe writing the Ain-i-Akbari",
              [shot(COURT, "a Mughal court scribe writing in a large illuminated manuscript", "gold coins heaped beside the page",
                    "a Mughal scribe in his 50s in a white jama and turban", "medium close shot, 50 mm lens",
                    "illuminated margins, an ink pot, heaps of gold coins, a reed pen",
                    setting="a 16th-century Mughal record office: arches, carpets, low desks", avoid_extra="readable text")]), "ain"),
        (beat("ఎంత పెద్ద విమర్శకులైనా దీన్ని చూసి... ఆశ్చర్యపోయి నిలబడిపోతారని కూడా అందులో రాశారు.",
              "Entha peddha vimarshakulainaa dheenni choosi... aashcharyapoyi nilabadipothaarani kooda andhulo raashaaru.", 5,
              "16th-century visitors standing amazed before the full temple",
              [shot(COAST, "16th-century visitors standing frozen in awe before the complete towering sun temple",
                    "they look up, mouths open", "Mughal-era nobles in jamas and turbans with Odia guides in dhotis",
                    "low-angle wide shot, 24 mm lens", "the tall curved tower, carved wheels, horses, crowds",
                    setting="the complete Konark Sun Temple in the 1500s, its tall curved tower intact",
                    light="golden sunrise light on the dark stone")]), "ain"),
    ],
    77: [
        (beat("భూకంపం, పిడుగు, ఇసుక నేల, కట్టడంలో లోపం... ఇలా ఒక్కొక్కరు ఒక్కో కారణం చెబుతారు.",
              "Bhookampam, pidugu, isuka nela, kattadamlo lopam... ilaa okkokkaru okko kaaranam chebuthaaru.", 5,
              "lightning striking the tall temple tower in a storm",
              [shot(COAST, "a bolt of lightning striking near the tall temple tower during a violent coastal storm",
                    "rain lashing the dark stone", "no people visible", "wide shot, 24 mm lens",
                    "lightning, sheets of rain, waves, palm trees bending",
                    weather="a violent cyclone storm, lightning", light="blue-white lightning flash", motion="zoom_in")]), "fall"),
    ],
    78: [
        (beat("పదహారు వందల ఇరవై ఏడు నాటికే... ఈ గుడి పాడుబడిపోయిందని పాత రికార్డులు చెబుతాయి.",
              "Padhahaaru vandhala iravai edu naatike... ee gudi paadubadipoyindhani paatha recordlu chebuthaayi.", 5,
              "the deserted temple overgrown with plants",
              [shot(COAST, "the deserted dark temple with plants growing from its cracks, sand piling against its walls",
                    "no worshippers left", "no people visible", "wide shot, 28 mm lens",
                    "creepers, banyan roots in the stones, drifting sand, broken sculptures",
                    setting="the deserted Konark temple in the 1600s", motion="pan_left")]), "puri_image"),
        (beat("అప్పుడు ఖుర్దా రాజు... సూర్య విగ్రహాన్ని పూరీ జగన్నాథ ఆలయానికి తరలించాడని అంటారు.",
              "Appudu Khurdhaa raaju... Soorya vigrahaanni Puri Jagannaatha aalayaaniki tharalinchaadani antaaru.", 5,
              "priests carrying the sun-god image away in a palanquin",
              [shot(COAST, "priests carrying a covered stone image of the sun god in a palanquin along a sandy road at dawn",
                    "the procession leaves the deserted temple", "Odia priests in white dhotis with sandal tilak, "
                    "soldiers of the Khurda king with spears", "wide tracking shot, 35 mm lens",
                    "a cloth-covered palanquin, conch shells, torches, the dark temple behind",
                    light="pale dawn light", setting="a sandy coastal road from Konark toward Puri in the 1620s")]), "puri_image"),
        (beat("గుడి ముందు ఉండే అరుణ స్తంభం కూడా... తర్వాత పూరీకి చేరింది.",
              "Gudi mundhu unde Aruna sthambham kooda... tharvaatha Puriki cherindhi.", 5,
              "map: the sun pillar's journey from Konark to Puri",
              scene={"type": "map", "map": {
                  "pins": [{"lonlat": [86.0945, 19.8876], "label": "కోణార్క్", "at": 0.6},
                           {"lonlat": [85.8181, 19.8048], "label": "పూరీ జగన్నాథ ఆలయం", "at": 2.0}],
                  "routes": [{"from": [86.0945, 19.8876], "to": [85.8181, 19.8048], "at": 2.4,
                              "color": "#F59E0B", "dashed": True}],
                  "focus": [[85.7, 19.7], [86.2, 20.0]]}}), "pillar"),
        (beat("ఇప్పటికీ పూరీ జగన్నాథ ఆలయం సింహద్వారం ముందు... ఆ స్తంభం నిలబడి ఉంది!",
              "Ippatikee Puri Jagannaatha aalayam simhadhvaaram mundhu... aa sthambham nilabadi undhi!", 5,
              "the tall pillar before the Lion Gate of the Puri temple",
              [shot(COAST, "a tall slender sixteen-sided dark stone pillar standing before a temple's lion gate, crowds around it",
                    "pilgrims touching its base", "Odia pilgrims: women in bright cotton sarees, men in dhotis and shoulder cloths",
                    "low-angle shot, 24 mm lens", "two stone lions at the gate, flags, flower sellers, a small figure on the pillar top",
                    setting="the eastern Lion Gate of the Jagannath temple, Puri, Odisha: Kalinga-style gateway, Grand Road",
                    weather="clear weather", light="bright midday sun")]), "pillar"),
        (beat("దాని పైన సూర్యుడి సారథి అరుణుడి బొమ్మ ఉంటుంది... ఒకే నల్ల రాతి స్తంభం అది.",
              "Dhaani paina Sooryudi saarathi Arunudi bomma untundhi... oke nalla raathi sthambham adhi.", 5,
              "close-up of the small kneeling figure of Aruna on top of the pillar",
              [shot(COAST, "the small kneeling figure of Aruna, the sun's charioteer, carved on top of a dark stone pillar",
                    "the sun rising behind it", "no people visible", "telephoto close-up, 200 mm lens",
                    "polished dark chlorite stone, folded hands of the figure, a lotus capital",
                    setting="the top of the Aruna pillar at Puri", light="golden sunrise backlight")]), "pillar"),
    ],
    94: [
        (beat("గుడి కట్టినప్పుడు సముద్రం దీని పక్కనే ఉండేది... ఇప్పుడు దాదాపు రెండున్నర కిలోమీటర్ల దూరం జరిగింది.",
              "Gudi kattinappudu samudhram dheeni pakkane undedhi... ippudu dhaadhaapu rendunnara kilometerla dhooram jarigindhi.", 6,
              "aerial view: the temple and the distant sea beyond the casuarina belt",
              [shot(COAST, "an aerial view of the Konark temple with a wide belt of casuarina forest and sand between it and the sea",
                    "waves breaking far away on the shore", "no people visible", "high aerial shot, 24 mm lens",
                    "the dark porch, lawns, casuarina trees, a distant white surf line",
                    setting=TEMPLE_NOW, motion="zoom_out")]), "sea"),
        (beat("ప్రతి ఏటా మాఘ మాసం సప్తమి రోజు... వేల మంది భక్తులు ఇక్కడికి వస్తారు.",
              "Prathi etaa Maagha maasam sapthami roju... vela mandhi bhakthulu ikkadiki vasthaaru.", 6,
              "checklist: the Magha Saptami day at Konark",
              scene={"type": "checklist", "checklist": {"title": "మాఘ సప్తమి, కోణార్క్", "items": [
                  {"text": "చంద్రభాగ కొలనులో స్నానం", "ok": True, "at": 1.0},
                  {"text": "సముద్రం మీద సూర్యోదయం", "ok": True, "at": 2.4},
                  {"text": "గుడి దగ్గర జాతర", "ok": True, "at": 3.8}]}}), "magha"),
        (beat("తెల్లవారకముందే చంద్రభాగ కొలనులో స్నానం చేసి... సముద్రం మీద సూర్యోదయం చూస్తారు.",
              "Thellavaarakamundhe Chandhrabhaaga kolanulo snaanam chesi... samudhram meedha sooryodhayam choosthaaru.", 6,
              "pilgrims bathing at dawn and watching the sun rise over the sea",
              [shot(COAST, "crowds of pilgrims standing waist-deep in a pool and on the beach, folded hands toward the rising sun",
                    "the first red sliver of the sun over the sea", "Odia pilgrims: women in wet cotton sarees with sindoor, "
                    "men in white dhotis, children", "wide shot, 24 mm lens",
                    "oil lamps floating, marigolds, mist over the water, a red sun on the horizon",
                    setting="the Chandrabhaga beach near Konark, Odisha, today", light="red-gold sunrise", weather="light dawn mist")]), "magha"),
        (beat("ఆ రోజు సూర్యుడు తన రథంతో కనిపిస్తాడని... భక్తుల నమ్మకం.",
              "Aa roju Sooryudu thana rathamtho kanipisthaadani... bhakthula nammakam.", 6,
              "the rising sun glowing like a chariot over the sea",
              [shot(COAST, "the huge rising sun over the sea, its glow shaped by clouds like a faint golden chariot with horses",
                    "the moment of sunrise", "silhouettes of pilgrims with raised folded hands in the foreground",
                    "wide telephoto shot, 135 mm lens", "golden rays, clouds, waves, birds",
                    setting="the Bay of Bengal seen from the beach near Konark", light="blazing golden sunrise")]), "magha_belief"),
    ],
}

NEW_CLAIMS = {
    "name": {"claim": "Ganga inscriptions name the place Konakona (Konark = the Arka, sun, at Kona).", "status": "legend",
             "sources": [GAZ, BEH],
             "quote": "Inscriptions record the fact that he built a temple to the sun-god at Konakona, from which it appears that the modern name stands for Konarka, meaning \"the arka (sun-god) at Kona.\""},
    "sivai": {"claim": "Madala Panji legend: officer Sivai Santra's stones vanished in the pool until an old woman's hot kheer taught him to build from the edges; the same story is told of Chandragupta.",
              "status": "legend", "sources": [BEH, GAZ],
              "quote": "You are behaving like Sivai Santra. He is throwing stones into the centre of water. Instead, he should start from the edges to build the temple ... A similar legend is associated with Chandragupta Maurya"},
    "dry": {"claim": "The masonry is dry (no mortar); finely dressed stones are held by balance and iron dowels/cramps.", "status": "fact",
            "sources": [BEH, SAHA],
            "quote": "The masonry is of the dry order, mortar has not been used in the joints ... At places iron dowels have been used to keep the stone slabs in position."},
    "beams": {"claim": "Huge wrought-iron beams, about 5.5-6.4 m (18-21 ft) long, support the ceilings.", "status": "fact",
              "sources": [IJTK, GAZ],
              "quote": "The iron beams are considerably large, measuring between 5.5 and 6.4 meters in length ... The iron employed in the beams of the Konark Sun Temple has been conclusively identified as wrought iron."},
    "rust": {"claim": "Despite the sea air, the beams show only surface rust after about 800 years.", "status": "fact",
             "sources": [IJTK, OTV],
             "quote": "Despite their proximity to the seacoast, the iron beams remain in remarkably good condition, exhibiting only surface-level rusting"},
    "girder": {"claim": "Engineer M.H. Arnott (quoted in the 1908 gazetteer): a broken girder showed small iron lengths stacked like bricks and welded.",
               "status": "legend", "sources": [GAZ],
               "quote": "The iron was wrought into small lengths about 1 foot to 1½ feet in length and from 3 to 4 inches square, and these small lengths were placed end on, and side by side, somewhat in the same way as bricks are placed"},
    "barkoli": {"claim": "Dharmapada legend: his mother gave him a barkoli fruit that only his father could identify.", "status": "legend",
                "sources": [BEH, GAZ],
                "quote": "his mother gave him the fruit of barakoli tree that grew in their courtyard, telling him that only his father could identify it."},
    "curse": {"claim": "In one old version a curse fell on the work and the porch was left unfinished.", "status": "legend",
              "sources": [GAZ], "quote": "But a curse fell on the work, and the porch was left unfinished up to the final vase."},
    "wali": {"claim": "Behera: the traveller Mahmud bin Amir Wali (1626) wrote of a loadstone of about 100 maunds on top.", "status": "legend",
             "sources": [BEH],
             "quote": "Mahmud Bin Amir Wali from Balkh, who visited the temple in 1626 records that \"at the top of the building there is a single piece of loadstone approximately 100 maunds in weight.\""},
    "rod": {"claim": "In the 1628 measurement the kalasa and lotus finial were gone but an iron rod, 'chumbaka luha dharana', stood on top; Behera says the loadstone story grew from it, and iron beams contradict it.",
            "status": "legend", "sources": [BEH],
            "quote": "In 1628 A.D. when measurement of the empty temple was taken, the Kalasa and lotus finial of the temple had been broken but chumbaka luha dharana, magnetic iron road, was still existing. It appears that the story of the loadstone gained currency when people failed to understand the device to hold the Kalasa in position."},
    "ain": {"claim": "The Ain-i-Akbari says its cost was twelve years' revenue of the province and that even critics stand astonished.",
            "status": "legend", "sources": [GAZ, BEH],
            "quote": "Its cost was defrayed by twelve years' revenue of the province. Even those whose judgment is critical, and who are difficult to please, stand astonished at its sight."},
    "fall": {"claim": "The tower's fall is variously blamed on earthquake, lightning, the sandy foundation or faulty construction.",
             "status": "legend", "sources": [GAZ],
             "quote": "It is ascribed by some to earthquake or lightning, by others to the failure of the marshy or sandy foundation to support so enormous a mass, and by others again to faulty construction."},
    "puri_image": {"claim": "By 1627 the temple was deserted; the Raja of Khurda is said to have moved the sun image to a shrine in the Jagannath temple, Puri.",
                   "status": "legend", "sources": [GAZ],
                   "quote": "In 1627 the tower was so dilapidated, and the shrine so deserted ... that Narasinhadeva, Raja of Khurda, removed the presiding image of the sun-god to the temple of Indra in the inner enclosure of the Jagannath temple."},
    "pillar": {"claim": "The Aruna Stambha, a single dark-stone column topped by Aruna, stood before the temple and now stands before the Lion Gate of the Puri Jagannath temple.",
               "status": "fact", "sources": [BEH, SAHA],
               "quote": "the Aruna pillar was removed from Konark by the Marathaguru Brahamachari Gosain and placed it in front of the simha dvara (Lion's Gate) of Jagannath temple"},
    "sea": {"claim": "The temple was built on the shoreline; the sea is now about 1.5 miles (2.4 km) away.", "status": "fact",
            "sources": [GAZ, SAHA],
            "quote": "Originally built on the shoreline of the Bay of Bengal, at a site also known as Arka Kshetra ('sun realm'), the temple is now far from the sea. (Sahapedia) / The sea is about a mile and a half to the south-east of the temple (O'Malley 1908)"},
    "magha": {"claim": "On the seventh day of Magha, crowds bathe before dawn in the Chandrabhaga pool and watch the sunrise; a fair is held.",
              "status": "fact", "sources": [GAZ, SAHA],
              "quote": "On the seventh day of Magha (January–February) crowds of people descend on Konark to take pre-dawn purification dips in a pool, a vestige of the Chandrabhaga river. A fair accompanies this ritual congregation."},
    "magha_belief": {"claim": "Pilgrims believe the sun god is seen with his chariot on that day.", "status": "legend",
                     "sources": [GAZ], "quote": "it is believed that on this day the sun-god is seen with his chariot."},
}

# graphics on existing clip-free beats (critic T8: runs of 26 and 29 beats had no graphic), found by narration prefix
def ck(title, *items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": tx, "ok": ok, "at": at} for tx, ok, at in items]}}


GRAPHICS = {
    "ఈ రథానికి మొత్తం ఇరవై నాలుగు": ck("రాతి రథం", ("24 చక్రాలు", True, 1.2), ("12 జతలు", True, 3.0), ("7 గుర్రాలు", True, 4.2)),
    "లేకపోతే... పన్నెండు వందల": ck("రాజు ఆజ్ఞ", ("గడువు: 3 రోజులు", True, 0.6), ("లేకపోతే 1200 మంది ప్రాణాలు", False, 2.0)),
    "అయితే చరిత్రకారులు ఏమంటారంటే": ck("ధర్మపదుడి కథ: ఆధారం?", ("19వ శతాబ్దానికి ముందు రికార్డు", False, 2.5),
                                         ("మొదటి రాత: 1876 ఒడియా పుస్తకం", True, 4.5)),
    "పాత కాలంలోనే యూరప్ నావికులు": {"type": "document", "fact": {
        "title": "Bengal District Gazetteers: Puri (1908), Konarak",
        "source": "L.S.S. O'Malley, Bengal District Gazetteers: Puri (1908), pp.271, 283-284",
        "headline": "బ్లాక్ పగోడా",
        "paragraphs": ["The temple is also known as the Black Pagoda, a name given to it by captains of coasting vessels, for whom it formed a prominent landmark.",
                       "Four leagues E. & N. of Jagrenath Pagoda is the Black Pagoda, which at a distance (like the former) resembles a large ship under sail"],
        "highlight": ["a name given to it by captains of coasting vessels"]}},
    "దాని ముందు ఉన్న జగమోహనం": ck("ఎత్తులు", ("ప్రధాన శిఖరం ~227 అడుగులు (అంచనా)", False, 1.0), ("జగమోహనం 128 అడుగులు", True, 3.4)),
    "పదిహేను వందల అరవై ఎనిమిదిలో": ck("కాలాపహాడ్ కథ", ("1568: ఒడిశా మీద దాడి", True, 1.5), ("కోణార్క్‌ను పాడు చేశాడు?", False, 5.0),
                                       ("గట్టి రుజువు", False, 7.5)),
    "ఇప్పుడు మిగిలింది జగమోహనం": ck("ఇప్పుడు ఏం మిగిలింది?", ("ప్రధాన శిఖరం", False, 1.0), ("జగమోహనం (పగుళ్లతో)", True, 2.6)),
    "పంతొమ్మిది వందల మూడులో": {"type": "document", "fact": {
        "title": "Bengal District Gazetteers: Puri (1908), Konarak",
        "source": "L.S.S. O'Malley, Bengal District Gazetteers: Puri (1908), p.280",
        "headline": "హాలు నిండా ఇసుక",
        "paragraphs": ["In 1901 Government directed its excavation from the sand in which it was buried, and the work of conservation was begun in 1902.",
                       "the porch has been filled inside with stone and sand"],
        "highlight": ["the porch has been filled inside with stone and sand"]}},
    "లేదు. దానికి ఒక్క రుజువు": ck("అసలు సమాధానం", ("అయస్కాంతం ఓడల్ని లాగింది", False, 1.2), ("నావికుల జానపద కథ", True, 3.4)),
    "రెండు వేల ఇరవై రెండులో": ck("జగమోహనం ఇసుక", ("1903: ఇసుకతో నింపారు", True, 0.8), ("2022: తీయడం మొదలు", True, 2.6)),
}
for pre, sc in GRAPHICS.items():
    hits = [bt for bt in beats if bt["narration"].startswith(pre)]
    assert len(hits) == 1, pre
    bt = hits[0]
    assert not any(sh.get("clip") for sh in bt.get("shots") or []), pre
    bt.pop("shots", None)
    bt["scene"] = sc
    bt["visual"] = sc["type"] + ": " + (sc.get("checklist", {}).get("title") or sc.get("fact", {}).get("headline"))
for c in b["claims"]:   # the gazetteer, opened this session, also proves these two existing claims (document cards above)
    if c["claim"].startswith(("The temple is also known as the Black Pagoda", "In 1903 the Jagamohana")) and GAZ not in c["sources"]:
        c["sources"].append(GAZ)

new_beats, remap, tags = [], {}, {}
for i, bt in enumerate(beats):
    remap[i] = len(new_beats)
    new_beats.append(bt)
    for nb, tag in ADD.get(i, []):
        tags.setdefault(tag, []).append(len(new_beats))
        new_beats.append(nb)

for c in b["claims"]:
    c["beats"] = [remap[x] for x in c["beats"]]
for tag, idx in tags.items():
    b["claims"].append({**NEW_CLAIMS[tag], "beats": idx})
for s in b.get("shorts") or []:
    s["from"], s["to"] = remap[s["from"]], remap[s["to"]]
b["beats"] = new_beats
for src in ({"title": "O'Malley, Bengal District Gazetteers: Puri (1908), archive.org", "url": GAZ},
            {"title": "K.S. Behera, Konark: The Black Pagoda (Publications Division, 2005), archive.org", "url": BEH},
            {"title": "Dhakla et al., Indian Journal of Traditional Knowledge 24(9), 2025", "url": IJTK},
            {"title": "OdishaTV: Union Steel Minister in awe of 800-year-old iron beams (2022)", "url": OTV}):
    if not any(x.get("url") == src["url"] for x in b["sources"]):
        b["sources"].append(src)

P.write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
words = sum(len(x["narration"].split()) for x in new_beats)
print(f"{len(beats)} -> {len(new_beats)} beats, {words} words, {len(b['claims'])} claims")
