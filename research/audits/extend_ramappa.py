"""Lengthen boards/queue/ramappa.json to 10+ min for the Kiran voice (owner 2026-12-18).

The Kiran AI voice reads ~1.95 words/s incl. cards, so the 952-word script would render ~8 min. This adds 41 beats
(~480 words) built ONLY from sources opened in this session (2026-12-18):
  - ASI, UNESCO nomination dossier "Rudreshwara (Ramappa) Temple, Palampet", ch.2 Description, archive.org djvu text
    (STRONG; quotes verbatim below): sand-box foundation 2-3 m pit / ~6 m sand, dry-stone retaining walls, floor slabs
    on sand, iron dowels, floating bricks 0.85-0.90 g/cc vs 2.2, dolerite/sandstone/granite, Nandi, bracket figures,
    the 201-line inscription pillar, Ganapatideva uniting the Telugu land.
  - "Inscriptions at Palampet and Uparpalli", Hyderabad Archaeological Series no.3 (Nizam's Govt, 1919), archive.org
    (STRONG): Yazdani's 1916 estampages, Barnett's edition, Rudra's city/tank/temples, the names Katesvara/Kamesvara.
  - PIB press release 1738864 (STRONG, .gov.in), incredibleindia.gov.in (STRONG), Haig, Historic Landmarks of the
    Deccan (1907) on Wikisource, ThePrint + BBC (MEDIUM), LiveHistoryIndia, Telangana Today (second sources).
UNESCO's own whc.unesco.org pages return 403 to this session, so the ASI dossier copy on archive.org is cited instead.
Facts get a STRONG source + 2 independent non-weak sites; items only one source reports are told with
అంటారు / చెబుతారు / "the ASI report says" (status legend). Beat 47 ("nobody knows the pit's depth") is corrected to
the dossier's 2-3 m. Dropped on purpose: brick size 14x6x4 in / 3 kg (dossier only), "526 elephants" (ThePrint only),
Norway/Russia vote details (news only; told vaguely as "one country objected").

Indices of claims and shorts are remapped. data/clip_status.json shows 0 of 25 ramappa clips made, so beats are
inserted anywhere; the push re-posts the clip jobs.
    python3.13 research/audits/extend_ramappa.py && python3.13 -m ytauto.writer boards/queue/ramappa.json
"""

import copy
import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "boards" / "queue" / "ramappa.json"
DOS = "https://archive.org/details/kakatiya-rudreshwara-temple"
INSC = "https://archive.org/details/dli.csl.8681"
PIB = "https://pib.gov.in/PressReleasePage.aspx?PRID=1738864"
II = "https://www.incredibleindia.gov.in/en/telangana/warangal/ramappa-temple"
LHI = "https://livehistoryindia.com/story/monuments/ramappa-temple-legacy-of-the-kakatiyas"
TT = "https://telanganatoday.com/floating-bricks-sandbox-technology-bag-unesco-tag-for-ramappa-temple"
TT2 = "https://telanganatoday.com/the-crusaders-behind-ramappa-temple-unesco-tag"
TP = "https://theprint.in/india/floating-bricks-sandbox-tech-engineering-skill-behind-13th-c-telangana-temples-unesco-tag/706524"
BBC = "https://www.bbc.com/news/world-asia-india-58255574"
HAIG = "https://en.wikisource.org/wiki/Historic_Landmarks_of_the_Deccan/Chapter_4"

b = json.loads(P.read_text(encoding="utf-8"))
assert len(b["beats"]) == 95, "already extended?"
beats = b["beats"]
TEMPLE = beats[41]["shots"][0]["still"]   # exterior, golden hour
HALL = beats[35]["shots"][0]["still"]     # inside the mandapa
COURT = beats[12]["shots"][0]["still"]    # 13th-century Kakatiya court
SITE = beats[46]["shots"][0]["still"]     # 13th-century construction site
KILN = beats[60]["shots"][0]["still"]     # brick kiln yard
MODERN = beats[80]["shots"][0]["still"]   # modern workyard by the temple
AVOID = TEMPLE["avoid"]


def shot(base: dict, subject, moment, people, camera, details, motion="zoom_in", light=None, setting=None,
         label=None):
    s = copy.deepcopy(base)
    s.update({"subject": subject, "moment": moment, "people": people, "camera": camera, "details": details})
    if light:
        s["light"] = light
    if setting:
        s["setting"] = setting
    x = {"still": s, "motion": motion}
    if label:
        x["label"] = label
    return x


def beat(te, roman, ch, visual, shots=None, scene=None, search="Ramappa temple"):
    x = {"narration": te, "narration_roman": roman, "chapter": ch, "search": search,
         "visual_type": "ai_image", "visual": visual}
    if scene:
        x["scene"] = scene
    else:
        x["shots"] = shots
    return x


MASONS = ("13th-century Telugu stonemasons: lean bare-chested men in knee-length off-white dhotis and cloth turbans, "
          "iron chisels and wooden mallets")
PILGRIMS = ("Telugu visitors: a woman in her 40s in a cotton saree with sindoor and glass bangles, a grey-haired man in "
            "a white dhoti and shoulder towel")
ASI_SRC = "ASI, UNESCO nomination dossier: Rudreshwara (Ramappa) Temple, ch. 2 (archive.org)"

# new beats, keyed by the ORIGINAL index they follow; each entry: (beat dict, claim tag)
ADD = {
    10: [
        (beat("గణపతి దేవుడి కాలంలోనే... తెలుగు నేల మొత్తం మొదటిసారి ఒకే పాలన కిందకు వచ్చింది.",
              "Ganapathi Devudi kaalamlone... Telugu nela mottham modatisaari oke paalana kindaku vachchindi.", 1,
              "King Ganapati Deva on his throne receiving tribute from many regions",
              [shot(COURT, "a 13th-century Kakatiya king on a carved stone throne receiving envoys from many regions",
                    "envoys bowing and laying gifts before him",
                    "King Ganapati Deva in his 50s: gold crown, pearl necklaces, silk dhoti, vibhuti on the forehead; envoys in turbans and dhotis",
                    "wide shot from the hall floor, 28 mm lens", "brass plates of gold coins, rolled palm-leaf letters, war elephants seen outside",
                    motion="zoom_out")]), "united"),
        (beat("ఆయన రాజ్యం ఓరుగల్లు నుంచి... తూర్పున సముద్ర తీరం దాకా విస్తరించింది.",
              "Aayana raajyam Orugallu nunchi... thoorpuna samudra theeram daakaa vistharinchindi.", 1,
              "map: the Kakatiya kingdom from Warangal to the coast",
              scene={"type": "map", "map": {
                  "pins": [{"lonlat": [79.5941, 17.9689], "label": "ఓరుగల్లు", "at": 0.8},
                           {"lonlat": [79.943, 18.2593], "label": "పాలంపేట", "at": 1.8},
                           {"lonlat": [81.1348, 16.1817], "label": "సముద్ర తీరం", "at": 3.4}],
                  "routes": [{"from": [79.5941, 17.9689], "to": [81.1348, 16.1817], "at": 3.6,
                              "color": "#F59E0B", "dashed": True}],
                  "focus": [[78.8, 15.7], [81.8, 18.7]]}}), "united"),
        (beat("ఓరుగల్లు కోట లోపలి రాతి గోడను... పెద్ద పెద్ద బండలతో మళ్లీ కట్టించింది కూడా ఆయనే.",
              "Orugallu kota lopali raathi godanu... pedda pedda bandalatho malli kattinchindi kooda aayane.", 1,
              "huge granite blocks being set into the inner wall of Warangal fort",
              [shot(SITE, "masons levering an enormous dressed granite block into place on a massive fort wall",
                    "the block sliding into its slot", MASONS,
                    "low-angle wide shot, 24 mm lens", "ropes, wooden levers, earthen ramps, the wall curving away into the distance",
                    setting="the inner stone wall of 13th-century Warangal fort under construction: huge dressed grey granite blocks laid without mortar, earthen ramps, timber scaffolds")]), "wall"),
    ],
    13: [
        (beat("ఇక్కడ అంతకు ముందే ఒక పాత గుడి ఉండేదని... అది శిథిలమైపోయిందని చరిత్రకారులు అంటారు.",
              "Ikkada anthaku mundhe oka paatha gudi undedani... adi shithilamaipoyindani charithrakaarulu antaaru.", 1,
              "the ruins of an older small shrine overgrown with grass",
              [shot(SITE, "the tumbled stones of a small, older ruined shrine overgrown with grass and thorn bushes",
                    "a general looks at the ruins, deciding to build anew",
                    "a Kakatiya army general in his 40s (red turban with a gold band, quilted cotton armour) seen from behind",
                    "wide shot, 35 mm lens", "fallen carved stones, a broken linga pedestal, creepers, a lake glinting beyond",
                    motion="pan_right",
                    setting="a grassy rise beside a lake on the 13th-century Deccan plateau, low wooded hills, no new buildings yet")]), "older"),
    ],
    16: [
        (beat("ఆ స్తంభం ఒక చిన్న మండపంలో ఉంది... దాని మీద రెండు వందలకు పైగా లైన్లు చెక్కారు.",
              "Aa sthambham oka chinna mandapamlo undi... daani meedha rendu vandalaku paigaa lainlu chekkaaru.", 1,
              "document: the ASI dossier on the inscription pillar",
              scene={"type": "document", "fact": {
                  "title": "Rudreshwara (Ramappa) Temple, Palampet: Nomination Dossier", "source": ASI_SRC,
                  "headline": "201-LINE INSCRIPTION",
                  "paragraphs": ["A small Mandapa having four pillars supporting its flat roof houses a dolerite pillar on which is engraved 201 line inscription of the famous Recharla Rudra.",
                                 "This pillar inscription is major source of information, which informs about the temple and other works of Recharla Rudra, the general who built the temple."],
                  "highlight": ["engraved 201 line inscription of the famous Recharla Rudra"]}}), "pillar"),
        (beat("స్తంభం నాలుగు వైపులా ఉన్న ఆ అక్షరాలు... తెలుగు, కన్నడ లిపుల్లో ఉన్నాయి.",
              "Sthambham naalugu vaipulaa unna aa aksharaalu... Telugu, Kannada lipullo unnaayi.", 1,
              "close-up of the carved letters on the black inscription pillar",
              [shot(HALL, "dense rows of carved old Telugu-Kannada letters on a polished black stone pillar",
                    "a fingertip tracing one line of letters", "the hand of a Telugu man in his 60s with a silver ring, white sleeve",
                    "macro close-up, 100 mm lens", "worn letter edges, dust in the grooves, the four sides of the pillar",
                    setting="a small four-pillared stone mandapa in the Ramappa temple courtyard housing a tall black inscribed pillar",
                    label="1213")], search="Ramappa temple inscription"), "pillar"),
        (beat("పంతొమ్మిది వందల పదహారులో... గులాం యజ్దానీ అనే అధికారి ఆ అక్షరాలను కాగితం మీదకు అచ్చు తీశారు.",
              "Panthommidi vandala padahaarulo... Ghulam Yazdani ane adhikaari aa aksharaalanu kaagitham meedhaku achchu theesaaru.", 1,
              "1916: an archaeologist taking an ink rubbing of the inscription",
              [shot(HALL, "a 1916 archaeologist pressing wet paper onto the carved pillar and dabbing it with ink",
                    "the letters appearing white on black paper",
                    "a South Asian archaeologist in his 30s in a 1910s high-collared coat, round spectacles, a fez cap; an assistant in a dhoti",
                    "medium shot, 50 mm lens", "ink pads, sheets of paper, a wooden ladder, a kerosene lantern",
                    setting="the small stone mandapa with the black inscribed pillar at Palampet in 1916, wild grass around it")]), "estampage"),
        (beat("లండన్ బ్రిటిష్ మ్యూజియంలోని పండితుడు బార్నెట్... వాటిని చదివి అనువదించాడని నైంటీన్ నైంటీన్ రిపోర్ట్ అంటుంది.",
              "London British Museum loni pandithudu Barnett... vaatini chadhivi anuvadhinchaadani nineteen nineteen report antundhi.", 1,
              "a scholar in a London library reading the ink rubbings",
              [shot(HALL, "a 1910s scholar at a wooden desk studying large black ink rubbings of an Indian inscription",
                    "he writes a translation by lamp light",
                    "a British scholar in his 40s in a 1910s three-piece suit, moustache, reading glasses",
                    "medium close-up, 50 mm lens", "a fountain pen, a Sanskrit dictionary, stacks of manuscripts",
                    light="a green-shaded desk lamp, warm pool of light, dark shelves",
                    setting="a 1910s London museum reading room: tall wooden book shelves, a ladder, a large window with grey sky")]), "estampage"),
        (beat("ఆ శాసనం ప్రకారం రుద్రుడు... ఇక్కడ ఒక పెద్ద చెరువు, ఒక పట్టణం కూడా కట్టించాడు.",
              "Aa shaasanam prakaaram Rudrudu... ikkada oka pedda cheruvu, oka pattanam kooda kattinchaadu.", 1,
              "a 13th-century town rising beside a new lake",
              [shot(SITE, "a 13th-century Telugu town with tiled houses and a temple rising beside a newly built lake embankment",
                    "people walking along the new earthen bund at sunset",
                    "13th-century Telugu townspeople: women in cotton sarees with water pots, men in dhotis and turbans, a bullock cart",
                    "high wide shot, 24 mm lens", "the long earthen tank bund, palm trees, the temple scaffolding in the middle",
                    motion="pan_left",
                    setting="the Kakatiya town at Palampet in the 13th century: tiled houses, a temple under construction, a wide new lake held by an earthen bund, wooded hills behind")]), "town"),
        (beat("ప్రధాన గుడికి రెండు పక్కలా... కాటేశ్వర, కామేశ్వర అనే మరో రెండు గుడులు కట్టించాడు.",
              "Pradhaana gudiki rendu pakkalaa... Kaateshwara, Kaameshwara ane maro rendu gudulu kattinchaadu.", 1,
              "the main temple with two smaller temples on either side",
              [shot(TEMPLE, "the main Ramappa temple flanked by two smaller ruined stone temples to its north and south",
                    "a quiet morning in the temple compound", "no people visible",
                    "high wide aerial shot, 24 mm lens", "the smaller temples on star-shaped platforms, monolithic stone elephants at their steps, the Nandi pavilion in front",
                    motion="zoom_out")]), "twin"),
        (beat("రుద్రుడి తండ్రి, తాతల జ్ఞాపకార్థమే... ఆ రెండు గుడులకు ఆ పేర్లు పెట్టారని పండితులు చెబుతారు.",
              "Rudrudi thandri, thaathala gnaapakaarthame... aa rendu gudulaku aa perlu pettaarani pandithulu chebuthaaru.", 1,
              "an old general remembering his father and grandfather",
              [shot(COURT, "a Kakatiya general offering flowers before two small lamps lit in memory of his ancestors",
                    "he bows his head with folded hands",
                    "a Kakatiya army general in his 40s: red turban with a gold band, silk dhoti, vibhuti on the forehead",
                    "medium shot, 50 mm lens", "two brass lamps, jasmine garlands, a carved stone wall behind",
                    setting="a small stone shrine of the 13th century lit by oil lamps")]), "names"),
    ],
    33: [
        (beat("ఈ బొమ్మలు అందం కోసమే కాదు... బయటికి వచ్చిన పైకప్పు అంచును మోసే రాతి దిమ్మెలు కూడా.",
              "Ee bommalu andham kosame kaadu... bayatiki vachchina paikappu anchunu mose raathi dhimmelu kooda.", 3,
              "document: the ASI dossier on the bracket figures",
              scene={"type": "document", "fact": {
                  "title": "Rudreshwara (Ramappa) Temple: Bracket figures", "source": ASI_SRC,
                  "headline": "THEY HOLD THE ROOF",
                  "paragraphs": ["38 Bracket figures are installed along the exterior of the Sabha Mandapa to provide support to the overhanging Kapota.",
                                 "The bracket figures of Madanikas are arranged in pairs under the eaves."],
                  "highlight": ["to provide support to the overhanging Kapota."]}}), "bracket"),
        (beat("దాదాపు మనిషి ఎత్తు ఉండే ఈ బొమ్మలను... పాలంపేట మదనికలు అని పిలుస్తారు.",
              "Dhaadhaapu manishi etthu unde ee bommalanu... Paalampeta Madanikalu ani pilusthaaru.", 3,
              "a visitor standing beside a life-size bracket figure for scale",
              [shot(TEMPLE, "a life-size black stone dancer bracket figure beside a woman visitor of the same height",
                    "the visitor looks up at the figure's face", PILGRIMS,
                    "medium shot, 50 mm lens", "the figure's jewellery, the visitor's saree, the temple porch steps",
                    motion="zoom_in")], search="Ramappa madanika"), "lifesize"),
    ],
    36: [
        (beat("ఈ నల్లరాయి పేరు డోలరైట్... చెక్కడానికి ఇది చాలా గట్టి రాయి.",
              "Ee nallaraayi peru dolerite... chekkadaaniki idi chaalaa gatti raayi.", 3,
              "a sculptor struggling to cut hard black stone",
              [shot(SITE, "a sculptor's iron chisel striking a block of hard black dolerite, sparks flying",
                    "the chisel bounces, only a tiny chip comes off", MASONS,
                    "extreme close-up, 100 mm lens", "black stone dust, sparks, a worn wooden mallet, calloused hands",
                    light="hard midday sun, harsh shadows")]), "dolerite"),
        (beat("కానీ ఒక్కసారి చెక్కి రుద్దితే... అది అద్దంలా మెరుస్తుంది, శతాబ్దాల పాటు నిలుస్తుంది.",
              "Kaani okkasaari chekki ruddhithe... adi addhamlaa merusthundi, shathaabdhaala paatu nilusthundi.", 3,
              "a craftsman polishing a black pillar until it shines",
              [shot(HALL, "a craftsman rubbing a black dolerite pillar with sand and a cloth until his face reflects in it",
                    "his reflection appearing in the stone", MASONS,
                    "medium close-up, 50 mm lens", "wet sand, a cloth pad, a mirror-like black surface")]), "dolerite"),
        (beat("గోడలు, పైకప్పులు మాత్రం... దగ్గర్లోనే దొరికే గులాబీ రంగు ఇసుకరాయితో కట్టారు.",
              "Godalu, paikappulu maathram... dhaggarlone dhorike gulaabi rangu isukaraayitho kattaaru.", 3,
              "checklist: the three stones of Ramappa",
              scene={"type": "checklist", "checklist": {"title": "మూడు రాళ్లు", "items": [
                  {"text": "ఇసుకరాయి: గోడలు", "ok": True, "at": 1.2},
                  {"text": "డోలరైట్: స్తంభాలు, బొమ్మలు", "ok": True, "at": 2.8},
                  {"text": "గ్రానైట్: దూలాలు", "ok": True, "at": 4.4}]}}), "stones"),
        (beat("కొన్ని స్తంభాల మీద చెక్కడం ఎంత సన్నగా ఉంటుందంటే... వాటిలోంచి దారం దూరుతుందని అంటారు.",
              "Konni sthambhaala meedha chekkadam entha sannagaa untundante... vaatilonchi dhaaram dhoorutundani antaaru.", 3,
              "a thread passing through a tiny carved gap in a pillar",
              [shot(HALL, "a fine cotton thread being passed through a tiny hole in a lace-like stone carving on a black pillar",
                    "the thread slipping through the stone", "the fingers of a Telugu guide in his 50s",
                    "macro close-up, 100 mm lens", "lace-like carved stone, a red cotton thread, soft dust",
                    label="THREAD")], search="Ramappa temple pillar carving"), "thread"),
    ],
    39: [
        (beat("ఒక మదనిక భంగిమ... జాయప గ్రంథంలో చెప్పిన నాట్య భంగిమే అని చెబుతారు.",
              "Oka madhanika bhangima... Jaayapa granthamlo cheppina naatya bhangime ani chebuthaaru.", 3,
              "a dancer figure in the pose described in the Nritta Ratnavali",
              [shot(TEMPLE, "a black stone bracket figure of a dancer, head tilted, one hand raised above her head, legs crossed",
                    "frozen mid-dance", "no people visible",
                    "close-up, 85 mm lens", "carved anklets, circular earrings, a crescent-shaped hand at the waist",
                    motion="pan_left")], search="Ramappa madanika"), "jayapa"),
    ],
    41: [
        (beat("ఈ నందిని... ఒకే పెద్ద నల్లరాతి బండ నుంచి చెక్కారని అంటారు.",
              "Ee Nandhini... oke pedda nallaraathi banda nunchi chekkaarani antaaru.", 3,
              "document: the ASI dossier on the monolithic Nandi",
              scene={"type": "document", "fact": {
                  "title": "Rudreshwara (Ramappa) Temple: Nandi Mandapa", "source": ASI_SRC,
                  "headline": "ONE BLACK ROCK",
                  "paragraphs": ["The Nandi is cut out of a huge monolith rock of dolerite.",
                                 "A unique feature of this Nandi is that from which every angle you look at its face; it appears to be looking at the on-looker."],
                  "highlight": ["cut out of a huge monolith rock of dolerite."]}}), "nandi"),
        (beat("దాని చర్మం కింద నరాలు కూడా కనిపించేలా... శిల్పులు దాన్ని మలిచారు.",
              "Daani charmam kindha naraalu kooda kanipinchelaa... shilpulu dhaanni malichaaru.", 3,
              "close-up of the Nandi's carved veins and bells",
              [shot(TEMPLE, "extreme close-up of the polished black stone Nandi's neck and leg: carved veins under the skin, chains of bells",
                    "light gliding over the stone", "no people visible",
                    "macro close-up, 100 mm lens", "polished black stone, carved bell chains, garland flowers",
                    motion="pan_right")], search="Ramappa temple Nandi"), "nandi"),
        (beat("ఇంకో విచిత్రం... ఏ వైపు నుంచి చూసినా, ఆ నంది మనవైపే చూస్తున్నట్టు ఉంటుందని అంటారు.",
              "Inko vichithram... ae vaipu nunchi choosinaa, aa Nandhi manavaipe choosthunnattu untundani antaaru.", 3,
              "the Nandi's face seeming to watch the viewer",
              [shot(TEMPLE, "the face of the black stone Nandi looking straight into the lens",
                    "an eerie stillness, as if it is watching", "no people visible",
                    "close-up, 85 mm lens, eye level", "its calm eyes, carved forehead ornament, bells",
                    light="low golden light from the side, deep shadow on one half", label="WATCHING?")],
              search="Ramappa temple Nandi"), "nandi"),
    ],
    50: [
        (beat("తర్వాత చుట్టూ సున్నం లేని రాతి గోడ కట్టి... లోపల ఇంకా ఇసుక నింపారు.",
              "Tharvaatha chuttoo sunnam leni raathi goda katti... lopala inkaa isuka nimpaaru.", 4,
              "a dry-stone retaining wall around the sand-filled pit",
              [shot(SITE, "a low dry-stone wall without mortar rising around the edge of a sand-filled pit, workers pouring more sand inside",
                    "baskets of sand tipping into the enclosure", MASONS + "; women carrying head-baskets of sand in cotton sarees",
                    "high wide shot, 24 mm lens", "stacked unmortared stones, wet compacted sand, wooden rammers")]), "asi_sand"),
        (beat("గోతి అడుగు నుంచి పైదాకా ఇసుక మందం... దాదాపు ఆరు మీటర్లు అని ఆ నివేదిక అంటుంది.",
              "Gothi adugu nunchi paidhaakaa isuka mandham... dhaadhaapu aaru meetarlu ani aa nivedhika antundi.", 4,
              "document: the ASI dossier on the sand-box foundation",
              scene={"type": "document", "fact": {
                  "title": "Rudreshwara (Ramappa) Temple: Sand-box Technology", "source": ASI_SRC,
                  "headline": "6 METRES OF SAND",
                  "paragraphs": ["The method of construction of Kakatiya Temples was to excavate a wide foundation pit 2m to 3m deep below ground level and fill it with sand which acts as a \u201csand cushion\u201d under the foundation",
                                 "Thus the total sand thickness from the bottom of the foundation pit to the top of the second retaining wall was about 6.00 m."],
                  "highlight": ["the total sand thickness from the bottom of the foundation pit to the top of the second retaining wall was about 6.00 m."]}}), "asi_sand"),
        (beat("ఆ ఇసుక మీద పెద్ద ఇసుకరాతి పలకలు పరిచి... వాటి మీదే స్తంభాలు నిలబెట్టారు.",
              "Aa isuka meedha pedda isukaraathi palakalu parichi... vaati meedhe sthambhaalu nilabettaaru.", 4,
              "workers laying big sandstone slabs on the sand bed and raising pillars",
              [shot(SITE, "workers sliding huge flat sandstone slabs onto a levelled sand bed while a black pillar is raised on top with ropes",
                    "the first pillar standing upright", MASONS,
                    "wide shot, 28 mm lens", "a timber tripod crane, thick ropes, sand under the slabs, no mortar")]), "asi_sand"),
    ],
    54: [
        (beat("ఇంకో తెలివి... రాతి దిమ్మెలను ఇనుప కడ్డీలతో ఒకదానికొకటి బిగించారని నిపుణులు చెబుతారు.",
              "Inko thelivi... raathi dhimmelanu inupa kaddeelatho okadhaanikokati biginchaarani nipunulu chebuthaaru.", 4,
              "iron dowels joining two stone blocks",
              [shot(SITE, "a cut-away view of two carved stone blocks joined by a short iron dowel set in drilled holes",
                    "a mason hammering the dowel home", MASONS,
                    "macro close-up, 100 mm lens", "a dark iron rod, drilled sockets, a tongue-and-groove joint")]), "dowels"),
        (beat("అందుకే భూకంపం వచ్చినా... గుడి మొత్తం ఒకే బండలా కలిసి కదులుతుందని అంటారు.",
              "Anduke bhookampam vachchinaa... gudi mottham oke bandalaa kalisi kadhuluthundani antaaru.", 4,
              "the temple shaking as one piece in an earthquake",
              [shot(TEMPLE, "the whole temple swaying slightly as one solid block while dust rises from the ground around it",
                    "the ground ripples, the temple stays whole", "no people visible",
                    "wide shot, 24 mm lens", "dust clouds at ground level, birds flying off, trees bending",
                    light="stormy grey light, dust haze", motion="zoom_out")]), "dowels"),
    ],
    56: [
        (beat("పదిహేడు, పద్దెనిమిదో శతాబ్దాల్లో భూకంపాలు వచ్చాయని... ఎన్ ఐ టీ వరంగల్ మాజీ ప్రొఫెసర్ పాండురంగారావు చెబుతారు.",
              "Padhihedu, padhdhenimidho shathaabdhaallo bhookampaalu vachchaayani... N I T Warangal maajee professor Paandurangaraavu chebuthaaru.", 4,
              "an old village shaken by an earthquake, the temple behind",
              [shot(SITE, "an 18th-century Telangana village shaking in an earthquake, mud walls cracking, the stone temple standing behind",
                    "villagers running out of their houses",
                    "18th-century Telugu villagers: men in dhotis and turbans, women in cotton sarees carrying children",
                    "wide shot, 28 mm lens", "falling roof tiles, dust, a frightened bullock",
                    light="dusty dawn light", setting="Palampet village in the 18th century: mud-walled tiled houses, the old stone temple behind, palm trees")]), "quakes"),
        (beat("ఆ కుదుపులకు చుట్టూ ఉన్న ఇళ్లు కూలిపోయాయి... కానీ గుడి నిలిచిందని ఆయన అంటారు.",
              "Aa kudhupulaku chuttoo unna illu koolipoyaayi... kaani gudi nilichindhani aayana antaaru.", 4,
              "collapsed houses and the temple still standing",
              [shot(TEMPLE, "rubble of collapsed mud houses in the foreground, the stone temple standing whole behind them",
                    "dust settling after the quake", "villagers in dhotis and sarees staring at the temple",
                    "wide shot, 28 mm lens", "broken roof tiles, fallen beams, the intact temple tower",
                    light="pale dawn light through settling dust", motion="zoom_in")]), "quakes"),
        (beat("కాలక్రమంలో నేల కింది రాతి దూలాలు కొన్ని పగిలి పైకి లేచాయి... అయినా గుడి చెక్కుచెదరలేదు.",
              "Kaalakramamlo nela kindhi raathi dhoolaalu konni pagili paiki lechaayi... ayinaa gudi chekkuchedharaledhu.", 4,
              "a cracked, uneven stone floor inside the temple",
              [shot(HALL, "the stone floor beams of the mandapa cracked and pushed up unevenly, the pillars above still upright",
                    "a beam of light falling on the crack", "no people visible",
                    "low-angle wide shot, 24 mm lens", "uneven floor slabs, a long crack, upright black pillars")],
              search="Ramappa temple interior"), "beams"),
    ],
    59: [
        (beat("ఆ మట్టిలో వరి పొట్టు, కరక్కాయ, చెక్క ముక్కలు లాంటివి కలిపారని... నిపుణులు చెబుతారు.",
              "Aa mattilo vari pottu, karakkaaya, chekka mukkalu laantivi kalipaarani... nipunulu chebuthaaru.", 5,
              "document: what went into the floating bricks",
              scene={"type": "document", "fact": {
                  "title": "'Floating' bricks, sandbox tech: engineering skill behind 13th C Telangana temple's UNESCO tag",
                  "source": "ThePrint, 2021 (Prof. M. Panduranga Rao)", "headline": "CLAY + HUSK + MYROBALAN",
                  "paragraphs": ["The bricks were made of clay mixed with acacia wood, chaff, and myrobalan (a tree), making it sponge-like and allowing it to float on water."],
                  "highlight": ["clay mixed with acacia wood, chaff, and myrobalan"]}}), "mix"),
        (beat("ఆ మట్టిని పక్కనే ఉన్న చెరువు అడుగు నుంచే తెచ్చి ఉంటారని అంటారు.",
              "Aa mattini pakkane unna cheruvu adugu nunche thechchi untaarani antaaru.", 5,
              "workers digging clay from the dry lake bed",
              [shot(KILN, "workers digging grey clay from a dried lake bed and carrying it away in baskets",
                    "a basket of wet clay lifted onto a head", "13th-century Telugu labourers in dhotis and turbans, women in cotton sarees",
                    "wide shot, 35 mm lens", "cracked lake-bed mud, baskets, the temple scaffolding on the horizon",
                    setting="the shallow edge of the Kakatiya lake at Palampet in the dry season, low wooded hills")]), "mix"),
    ],
    66: [
        (beat("మనం ఈ రోజు ఇళ్లకు వాడే మామూలు ఇటుక సాంద్రత... దాదాపు టూ పాయింట్ టూ.",
              "Manam ee roju illaku vaade maamoolu ituka saandratha... dhaadhaapu two point two.", 5,
              "a modern red brick sinking in water beside a floating Ramappa brick",
              [shot(MODERN, "a glass tank of water: a modern red brick sinking to the bottom, an old brown porous brick floating on top",
                    "the red brick hits the bottom", "no people visible",
                    "medium close-up, 50 mm lens", "rising bubbles, the floating brick's pitted surface",
                    light="clean soft daylight", label="2.2")]), "modern"),
        (beat("అంటే రామప్ప ఇటుక బరువు... మామూలు ఇటుకలో సగం కూడా ఉండదు!",
              "Ante Raamappa ituka baruvu... maamoolu itukalo sagam kooda undadhu!", 5,
              "two bricks on an old balance scale",
              [shot(MODERN, "an old brass balance scale: one modern red brick on one pan, two light brown porous bricks on the other",
                    "the scale tipping toward the single red brick", "no people visible",
                    "close-up, 85 mm lens", "brass pans, worn wooden base, the porous bricks' holes")]), "modern"),
        (beat("అయినా అవి బలహీనం కాదు... మామూలు ఇటుక కంటే ఎక్కువ బరువు మోస్తాయని ఆ నివేదిక అంటుంది.",
              "Ayinaa avi balaheenam kaadhu... maamoolu ituka kante ekkuva baruvu mosthaayani aa nivedhika antundi.", 5,
              "a porous brick bearing a heavy load in a test",
              [shot(MODERN, "a porous brown brick under a steel testing press in a university lab, a gauge needle rising",
                    "the brick holding firm", "a Telugu engineer in his 50s in a white lab coat and spectacles",
                    "medium shot, 50 mm lens", "a steel press, a pressure gauge, lab notebooks",
                    setting="a civil engineering materials-testing lab at NIT Warangal", light="cool white lab light")]), "strength"),
    ],
    79: [
        (beat("ఈ పోరాటం పంతొమ్మిది వందల ఎనభైలలోనే మొదలైంది... ఆయన బృందం ఈ ఇటుకల్ని అప్పుడే గుర్తించిందని అంటారు.",
              "Ee poraatam panthommidhi vandala enabhailalone modhalaindhi... aayana brundham ee itukalni appude gurthinchindani antaaru.", 6,
              "1980s engineers studying the temple's bricks",
              [shot(MODERN, "a team of 1980s Indian engineering professors measuring a brown porous brick beside the temple",
                    "one drops the brick into a bucket and it floats",
                    "Telugu professors in their 40s in 1980s half-sleeve shirts, trousers and spectacles",
                    "medium wide shot, 35 mm lens", "a bucket of water, notebooks, a measuring tape, a 1980s scooter")]), "research"),
        (beat("రెండు వేల తొమ్మిదిలో... ఆయన, రిటైర్డ్ అధికారి పాపారావు కలిసి కాకతీయ హెరిటేజ్ ట్రస్ట్ పెట్టారని చెబుతారు.",
              "Rendu vela thommidhilo... aayana, retired adhikaari Paapaaraavu kalisi Kaakatheeya Heritage Trust pettaarani chebuthaaru.", 6,
              "checklist: the long road to the UNESCO tag",
              scene={"type": "checklist", "checklist": {"title": "గుర్తింపు కోసం పోరాటం", "items": [
                  {"text": "1980లు: ఇటుకలపై పరిశోధన", "ok": True, "at": 0.8},
                  {"text": "2009: హెరిటేజ్ ట్రస్ట్", "ok": True, "at": 2.4},
                  {"text": "2019: యునెస్కో నిపుణుల పరిశీలన", "ok": True, "at": 4.4}]}}), "trust"),
    ],
    80: [
        (beat("పారిస్‌లో కూడా ఆయన... ఆ ఇటుకల్ని నీటిలో వేసి తేలడం చూపించారని అంటారు.",
              "Paris lo kooda aayana... aa itukalni neetilo vesi theladam choopinchaarani antaaru.", 6,
              "a floating brick demonstrated in a glass bowl at a meeting in Paris",
              [shot(MODERN, "a brown porous brick floating in a glass bowl of water on a conference table, experts leaning in",
                    "the brick bobbing on the water", "international heritage experts in suits, an elderly Indian professor beside the bowl, no real likenesses",
                    "medium close-up, 50 mm lens", "a glass bowl, papers, name cards without text",
                    setting="a meeting room in Paris: tall windows, grey sky, rooftops outside", light="soft grey daylight")]), "paris"),
    ],
    82: [
        (beat("చైనాలోని ఫుజౌ నుంచి నడిచిన ఆ సమావేశంలో... ఇరవై ఒక్క దేశాలు సభ్యులు.",
              "Chinaaloni Fuzhou nunchi nadichina aa samaavesamlo... iravai okka dheshaalu sabhyulu.", 6,
              "an online committee meeting on many screens",
              [shot(MODERN, "a large video-call screen showing many small windows of delegates, a chairperson's window in the centre",
                    "the session begins", "no recognisable faces, small blurred delegates",
                    "medium shot of the screen, 35 mm lens", "a laptop, a cup of tea, a notepad with a temple sketch",
                    setting="a dim room in Warangal at night, a laptop and a big monitor", light="cool screen glow in a dark room",
                    label="21")]), "committee"),
        (beat("ఒక దేశం అభ్యంతరం చెప్పినా... చాలా దేశాలు మన గుడికే మద్దతిచ్చాయని అంటారు.",
              "Oka dhesham abhyantharam cheppinaa... chaalaa dheshaalu mana gudike madhdhathichchaayani antaaru.", 6,
              "anxious faces watching the vote on a screen",
              [shot(MODERN, "a small group of Telugu heritage volunteers watching a laptop screen, holding their breath",
                    "one clasps his hands in prayer", "Telugu men and women in their 50s and 60s, shirts and sarees",
                    "medium close-up, 50 mm lens", "screen glow on their faces, a photo of the temple on the wall",
                    light="cool screen glow, dark room")]), "vote"),
    ],
    85: [
        (beat("రెండు వేల పందొమ్మిది కోసం భారత్ పంపిన... ఒకే ఒక్క నామినేషన్ ఈ రామప్ప గుడే.",
              "Rendu vela pandhommidhi kosam Bhaarath pampina... oke okka naamineshan ee Raamappa gude.", 6,
              "the temple glowing at dusk, a lone nomination",
              [shot(TEMPLE, "the Ramappa temple alone at dusk under a vast sky, a thin crescent moon above",
                    "lamps lit on its steps", "no people visible",
                    "wide shot, 24 mm lens", "a few oil lamps on the steps, first stars appearing",
                    light="blue-hour dusk, warm lamp glow", motion="zoom_out", label="ONLY ONE")]), "only"),
        (beat("యునెస్కో జాబితాలో దీని పేరు... కాకతీయ రుద్రేశ్వర ఆలయం. రామప్ప పేరు బ్రాకెట్‌లో ఉంటుంది.",
              "UNESCO jaabithaalo dheeni peru... Kaakatheeya Rudreshwara aalayam. Raamappa peru bracket lo untundhi.", 6,
              "checklist: the temple's name on the UNESCO list",
              scene={"type": "checklist", "checklist": {"title": "యునెస్కో జాబితాలో పేరు", "items": [
                  {"text": "కాకతీయ", "ok": True, "at": 1.4},
                  {"text": "రుద్రేశ్వర ఆలయం", "ok": True, "at": 2.6},
                  {"text": "(రామప్ప)", "ok": True, "at": 4.2}]}}), "name_list"),
    ],
}

NEW_CLAIMS = {
    "united": {"claim": "Under Ganapatideva the Telugu-speaking region was united under one rule for the first time; his kingdom reached the sea in the east (coastal Andhra).",
               "status": "fact", "sources": [DOS, LHI],
               "quote": "Ganapatideva (1199-1261 CE.) was a great conqueror. By his prowess, he enlarged the frontiers of his kingdom up to the River Kaveri in the South and up to the sea in the east. ... For the first time the Telugu speaking region got united under one unified rule."},
    "wall": {"claim": "Ganapati (re)built the inner stone wall of Warangal fort with enormous granite blocks.", "status": "fact",
             "sources": [DOS, HAIG],
             "quote": "Ganapati appears to have been responsible for rebuilding the city's inner wall, using enormous blocks of dressed granite."},
    "older": {"claim": "Historians believe the temple was built on the site of an older temple that had become dilapidated.",
              "status": "legend", "sources": [BBC],
              "quote": "Historians believe that it was built on the site of an older temple that had since become dilapidated."},
    "pillar": {"claim": "A small four-pillared mandapa houses a dolerite pillar engraved on four sides with Recharla Rudra's ~200-line inscription in Telugu and Kannada scripts.",
               "status": "fact", "sources": [DOS, TP],
               "quote": "A small Mandapa having four pillars supporting its flat roof houses a dolerite pillar on which is engraved 201 line inscription of the famous Recharla Rudra. (ThePrint: a basalt pillar that has about 204 lines (in Telugu and Kannada scripts) engraved on the four sides of it)"},
    "estampage": {"claim": "In December 1916 G. Yazdani took ink estampages of the Palampet inscriptions; L. D. Barnett of the British Museum edited and translated them (Nizam's Government, 1919).",
                  "status": "legend", "sources": [INSC],
                  "quote": "In December 1916, Mr. G. Yazdani visited the temples at Palampet and Uparpalli and obtained ink estampages of all the inscriptions there, later on he approached Dr. L. D. Barnett, M.A., Litt.D., Keeper of Oriental Printed Books and MSS. in the British Museum, in connection with the editing of the epigraphs."},
    "town": {"claim": "According to the inscription, Recharla Rudra built a big tank and a town here along with the Rudreswara temple.",
             "status": "fact", "sources": [DOS, INSC, II],
             "quote": "According to the inscription of the four sides of the slab setup in the madapa of the courtyard of the main temple, Recharla Rudra constructed a big tank and a town named Akunuru on the tank bund and the Temple of Rudreshwara in the town."},
    "twin": {"claim": "Rudra also built the Katesvara and Kamesvara temples on either side of the main temple.", "status": "fact",
             "sources": [DOS, INSC, LHI],
             "quote": "He also constructed Katesvara and Kamesvara Temples on the either side of the Rudreshwara Temple, which is popularly known as Ramappa Temple."},
    "names": {"claim": "Scholars read the names as memorials: Katesvara for Rudra's father and great-grandfather, Kamesvara for his grandfather.",
              "status": "legend", "sources": [INSC],
              "quote": "The name of Rudresvara commemorates Rudra himself; that of Katesvara commemorates Rudra's father and great-grandfather, and that of Kamesvara, his grandfather."},
    "bracket": {"claim": "The figures are bracket figures that support the overhanging stone eaves of the hall.", "status": "fact",
                "sources": [DOS, LHI],
                "quote": "38 Bracket figures are installed along the exterior of the Sabha Mandapa to provide support to the overhanging Kapota."},
    "lifesize": {"claim": "The maiden bracket figures (Madanikas) are almost life-size.", "status": "fact", "sources": [DOS, LHI],
                 "quote": "North and south the temple has porticoes with beautiful, almost life size figures of maidens (Madanikas) on either side of the doors of these porticoes."},
    "dolerite": {"claim": "The black stone is dolerite: very hard to carve, but once cut and polished it takes a mirror-like polish and endures.",
                 "status": "fact", "sources": [DOS, II],
                 "quote": "Dolerite is an extremely tough stone to carve, but once cut and polished, endures for all time, hence used in making the bracket figures and columns, which were very exquisitely carved and have taken mirror like polish"},
    "stones": {"claim": "The temple is built mainly of local pink Chelvai sandstone, with granite, dolerite and sandstone beams.", "status": "fact",
               "sources": [DOS, II, BBC],
               "quote": "Pink Chelvai sandstone is mainly used in the construction of the temple. The Kakatiyas used sandstone for the main temple, but the beams of the temple are carved out of Granite, Dolerite and sandstone."},
    "thread": {"claim": "Some pillar carvings are said to be so fine that a thread (or needle) can pass through them.", "status": "legend",
               "sources": [TP, DOS],
               "quote": "One of the pillars has such fine, intricate carvings that a thread can be passed through them."},
    "jayapa": {"claim": "One Madanika is said to dance in a pose described in Jaya Senapati's Nritta Ratnavali.", "status": "legend",
               "sources": [DOS],
               "quote": "This Madanika is dancing in a pose as described by Jaya senapati in this book Nritta Ratnavali"},
    "nandi": {"claim": "The Nandi is described as cut from one huge dolerite monolith, with veins carved under the skin, and seems to look at the onlooker from every angle.",
              "status": "legend", "sources": [DOS],
              "quote": "The Nandi is cut out of a huge monolith rock of dolerite. ... A unique feature of this Nandi is that from which every angle you look at its face; it appears to be looking at the on-looker."},
    "asi_sand": {"claim": "ASI dossier: the foundation pit is 2-3 m deep, filled with sand, enclosed by dry-stone retaining walls without mortar and filled further; total sand ~6 m; floor slabs and columns rest on the sand bed.",
                 "status": "legend", "sources": [DOS],
                 "quote": "excavate a wide foundation pit 2m to 3m deep below ground level and fill it with sand ... a retaining (basement) wall of dry stone masonry without any cementing mortar was constructed over the sand cushion ... Thus the total sand thickness from the bottom of the foundation pit to the top of the second retaining wall was about 6.00 m."},
    "dowels": {"claim": "Experts say the stone members were tied with iron dowels so the temple vibrates as one monolithic unit in an earthquake.",
               "status": "legend", "sources": [DOS],
               "quote": "the Kakatiya engineers had integrated all the rock elements with iron dowels, thus creating stability even during earthquakes of moderate intensity. ... The structure vibrates as a monolithic member"},
    "quakes": {"claim": "Prof. Panduranga Rao says the temple survived earthquakes in the 17th and 18th centuries while houses around it collapsed.",
               "status": "legend", "sources": [TP],
               "quote": "According to him, the temple survived earthquakes in the 17th and 18th centuries even as the houses around it collapsed."},
    "beams": {"claim": "Some floor beams have failed and heaved up, yet the structure remains intact.", "status": "fact", "sources": [DOS, TP],
              "quote": "the floor beams have failed viloently creating upheavels to the tune of 10cm to 20cm have created differential settements in the structure and yet, the entire structure is intact. (ThePrint: The temple's pillars have sunk into the ground but despite this, the structure remains intact.)"},
    "mix": {"claim": "Experts say the brick clay (possibly from the tank bed) was mixed with organic matter such as husk/chaff, myrobalan and wood.",
            "status": "legend", "sources": [TP, DOS],
            "quote": "The bricks were made of clay mixed with acacia wood, chaff, and myrobalan (a tree), making it sponge-like and allowing it to float on water. (ASI dossier: presumably using locally available clay from the tank beds (Kaolinite clay) mixed with organic resigns like gum Karea ... along with jute and rise husk)"},
    "modern": {"claim": "A normal brick has a density of about 2.2 g/cc, against 0.85-0.90 g/cc for the floating bricks (less than half).",
               "status": "fact", "sources": [DOS, TP, TT],
               "quote": "These bricks float on water with a density ranging from 0.85gm./cc to 0.90gm/cc ... unlike the normal brick which takes about 20kg/cm2 with a density of about of 2.2gm/cc."},
    "strength": {"claim": "The ASI dossier says the floating bricks take higher strengths (over 30 kg/cm2) than a normal brick (~20 kg/cm2).",
                 "status": "legend", "sources": [DOS],
                 "quote": "highly porous and with very low permeability and take higher strengths exceeding 30kg/cm2 unlike the normal brick which takes about 20kg/cm2"},
    "research": {"claim": "Prof. Panduranga Rao's REC (NIT) Warangal team researched the temple from the 1980s and came upon the bricks.",
                 "status": "legend", "sources": [TP, TT2],
                 "quote": "It was his research back in the 1980s, along with a group of professors at the civil engineering department of the then Regional Engineering College (now National Institute of Technology), Warangal, that stumbled upon the bricks."},
    "trust": {"claim": "In 2009 Panduranga Rao and retired IAS officer B.V. Papa Rao set up the Kakatiya Heritage Trust to win the heritage tag.",
              "status": "legend", "sources": [TP, TT2],
              "quote": "In 2009, Rao and B.V. Papa Rao, a retired civil servant of the Assam cadre, set up the Kakatiya Heritage Trust to secure the heritage tag."},
    "paris": {"claim": "Rao is said to have given a live demonstration of the floating bricks to ICOMOS in Paris in 2019.", "status": "legend",
              "sources": [TP],
              "quote": "Ranga Rao had in fact provided a live demonstration of the floating bricks to the ICOMOS in Paris in 2019."},
    "committee": {"claim": "The 2021 session met online (hosted from Fuzhou, China); the World Heritage Committee had 21 members.",
                  "status": "fact", "sources": [PIB, TP, TT],
                  "quote": "ShReddy stated that there were 21 Members in the World Heritage Committee with China currently as the Chair of the Committee (Telangana Today: the extended 44th session of the World Heritage Committee held online from Fuzhou in China)"},
    "vote": {"claim": "One country objected (citing ICOMOS), but most committee members backed the inscription (reported by ThePrint, citing The Hindu).",
             "status": "legend", "sources": [TP],
             "quote": "This led Norway to oppose the inscription of the temple, at the World Heritage Committee (WHC) in Fuzhou, China, on 25 July, before Russia got 17 other countries to back India's efforts"},
    "only": {"claim": "Ramappa was the Indian government's only nomination for the World Heritage tag for 2019.", "status": "fact",
             "sources": [PIB, TT2],
             "quote": "Ramappa temple, a 13th century engineering marvel named after its architect, Ramappa, was proposed by the government as its only nomination for the UNESCO World Heritage site tag for the year 2019."},
    "name_list": {"claim": "UNESCO lists it as 'Kakatiya Rudreshwara (Ramappa) Temple, Telangana'.", "status": "fact", "sources": [PIB, TT2],
                  "quote": "Just inscribed as @UNESCO #WorldHeritage site: Kakatiya Rudreshwara (Ramappa) Temple, Telangana, in #India"},
}

# beat 47 said nobody knows the pit's depth: the ASI dossier gives 2-3 m (and ~6 m of sand in all)
beats[47]["narration"] = "ఆ గొయ్యి లోతు రెండు నుంచి మూడు మీటర్లు అని... ఏ ఎస్ ఐ నివేదిక అంటుంది."
beats[47]["narration_roman"] = "Aa goyyi lothu rendu nunchi moodu meetarlu ani... A S I nivedhika antundi."
beats[47]["visual"] = "the foundation pit being measured with a rope, 2 to 3 metres deep"

# critic T8: a graphic every 5-9 beats; beat 27 (no clip) becomes a checklist of what the inscription names
assert not any(sh.get("clip") for sh in beats[27].get("shots") or [])
beats[27].pop("shots", None)
beats[27]["scene"] = {"type": "checklist", "checklist": {"title": "శాసనంలో ఉన్న పేర్లు", "items": [
    {"text": "రాజు గణపతి దేవుడు", "ok": True, "at": 0.8},
    {"text": "సేనాని రేచర్ల రుద్రుడు", "ok": True, "at": 2.0},
    {"text": "శిల్పి రామప్ప?", "ok": False, "at": 3.4}]}}
beats[27]["visual"] = "checklist: names in the 1213 inscription"

# build the new beat list + old->new index map
new_beats, remap, tags = [], {}, {}
for i, bt in enumerate(beats):
    remap[i] = len(new_beats)
    new_beats.append(bt)
    for nb, tag in ADD.get(i, []):
        tags.setdefault(tag, []).append(len(new_beats))
        new_beats.append(nb)

for c in b["claims"]:
    c["beats"] = [remap[x] for x in c["beats"]]
    if "0.9" in c.get("quote", "") or "lightweight porous" in c.get("quote", "").lower():
        if DOS not in c["sources"]:
            c["sources"].append(DOS)   # the ASI dossier states the floating bricks too
for tag, idx in tags.items():
    b["claims"].append({**NEW_CLAIMS[tag], "beats": idx})
for c in b["claims"]:   # beat 47 joins the ASI sand-box claim
    if c["claim"].startswith("ASI dossier: the foundation pit") and remap[47] not in c["beats"]:
        c["beats"] = sorted(c["beats"] + [remap[47]])
for s in b.get("shorts") or []:
    s["from"], s["to"] = remap[s["from"]], remap[s["to"]]
    if s["from"] == remap[46]:
        s["from"] = remap[48]   # the 3 ASI sand-box beats made it ~53 s: open on "filled with sand, not stone!"
b["beats"] = new_beats
for src in ({"title": "ASI: Rudreshwara (Ramappa) Temple, UNESCO nomination dossier, ch. 2 (archive.org)", "url": DOS},
            {"title": "Inscriptions at Palampet and Uparpalli, Hyderabad Archaeological Series 3 (1919, archive.org)", "url": INSC},
            {"title": "PIB: India gets its 39th World Heritage Site, Rudreswara (Ramappa) Temple", "url": PIB},
            {"title": "BBC: Ramappa temple, the Indian shrine that is now a World Heritage site", "url": BBC},
            {"title": "LiveHistoryIndia: Ramappa Temple, Legacy of the Kakatiyas", "url": LHI},
            {"title": "Haig, Historic Landmarks of the Deccan (1907), ch. 4 (Wikisource)", "url": HAIG}):
    if not any(x.get("url") == src["url"] for x in b["sources"]):
        b["sources"].append(src)

P.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
words = sum(len(x["narration"].split()) for x in new_beats)
print(f"{len(beats)} -> {len(new_beats)} beats, {words} words, {len(b['claims'])} claims")
