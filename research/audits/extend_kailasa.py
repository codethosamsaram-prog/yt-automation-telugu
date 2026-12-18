"""Lengthen boards/queue/kailasa.json to 10+ min for the Kiran voice (owner 2026-12-18).

The Kiran AI voice reads ~1.95 words/s incl. cards, so the 979-word script would render ~8.4 min. This adds 35 beats
built ONLY from sources opened in this session (2026-12-18), djvu text / page text copied into the quotes:
  - J. Burgess, Report on the Elura Cave Temples (Archaeological Survey of Western India vol. V, 1883), archive.org
    (STRONG): the resemblance to the Virupaksha temple at Pattadakal, the dating to Dantidurga.
  - A Guide to the Elura Cave Temples (Nizam's Government, 1900; Burgess's text), archive.org (STRONG): the
    Gajalakshmi at the entrance, the two great elephants, the elephant-and-lion plinth "tearing one another or
    feeding", Kal Bhairava and the Mahayogi under the bridge, the Ramayana / Mahabharata stair friezes, the
    yajnashala and its free-standing mother goddesses, Virabhadra's bowl for the blood-demon, Parvati clinging and
    her maid fleeing in the Ravana panel, Ravana with nine cut heads round the linga, the 2-3 paint coatings that
    "would compare favourably even among many of the Ajanta paintings".
  - ThePrint, excerpt from the MAP Academy's Encyclopedia of Art, "Kailasanatha Temple's rock-cut glory even attracted
    Aurangzeb" (second source): the Virupaksha model and the victory reading, Pallava sculptor guilds, the newer
    "two decades under Dantidurga and Krishna I" dating, Gajalakshmi and kingship, the facing Gajasura / meditating
    Shiva sculptures, the epic friezes, the sacrificial hall, Ravana's whirl vs Shiva's stillness, Bahmani / Nizam
    Shahi visits, Aurangzeb's visit, Ahilyabai Holkar's repainting.
  - Sahapedia, "Manifestation of the Unmanifested: Shiva Sculptures of Kailash Temple, Ellora" (second source):
    the Ravananugraha panel (Parvati's attendant about to run, gods behind clouds), Ravana offering his head in the
    northern gallery, the Andhaka blood story, the yajnashala.
Britannica, worldhistory.org, whc.unesco.org, artnet, smarthistory and the Heidelberg digital library returned 403 /
bot walls to this session; gazetteers.maharashtra.gov.in did not connect. Items only ThePrint reports (guilds,
Aurangzeb and the sultans' visits, Ahilyabai) are told with అంటారు / చెబుతారు as legend claims. No new clips (the
board keeps its 10); data/clip_status.json shows 0 clips made for kailasa, so beats go anywhere.
    python3.13 research/audits/extend_kailasa.py && python3.13 -m ytauto.writer boards/queue/kailasa.json
"""

import copy
import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "boards" / "queue" / "kailasa.json"
BR = "https://archive.org/details/in.ernet.dli.2015.57069"       # Burgess, Report on the Elura Cave Temples (1883)
BG = "https://archive.org/details/in.ernet.dli.2015.102084"      # A Guide to the Elura Cave Temples (1900)
TP = ("https://theprint.in/pageturner/excerpt/kailasanatha-temples-rock-cut-glory-even-attracted-aurangzeb-gopurams-"
      "to-ravana-sculptures/1785402")
SH = "https://www.sahapedia.org/manifestation-unmanifested-shiva-sculptures-kailash-temple-ellora"

b = json.loads(P.read_text(encoding="utf-8"))
assert len(b["beats"]) == 107, "already extended?"
beats = b["beats"]
TEMPLE = beats[58]["shots"][0]["still"]    # the temple, sunrise
SITE = beats[40]["shots"][0]["still"]      # 8th-century carving site
PANEL = beats[67]["shots"][0]["still"]     # carved relief panel
AVOID = TEMPLE["avoid"]
CARVERS = SITE["people"]
SCULPT = ("the Kailasa temple, Ellora Cave 16, Maharashtra: carved dark grey-brown basalt walls and galleries of an "
          "8th-century Dravida-style rock-cut Shiva temple, deep relief panels between carved pilasters")


CARVE_AVOID = ("living or painted-skin gods, cartoon style, modern idol, gore, marble, cement, tiles, tube lights, "
               "plastic, phones, English text")


def shot(base, subject, moment, camera, details, people="no people visible", motion="zoom_in", setting=None,
         light=None, grade=None, avoid_extra="", label=None, avoid=None):
    s = copy.deepcopy(base)
    s.update({"subject": subject, "moment": moment, "people": people, "camera": camera, "details": details})
    for k, v in (("setting", setting), ("light", light), ("grade", grade)):
        if v:
            s[k] = v
    s["avoid"] = (AVOID + (", " + avoid_extra if avoid_extra else ""))[:200].rsplit(",", 1)[0] \
        if len(AVOID) + len(avoid_extra) + 2 > 200 else AVOID + (", " + avoid_extra if avoid_extra else "")
    if avoid:
        s["avoid"] = avoid
    out = {"still": s, "motion": motion}
    if label:
        out["label"] = label
    return out


def carving(subject, moment, camera, details, **kw):
    """A carved-stone close view (no living deities, no people)."""
    return shot(PANEL, subject, moment, camera, details, setting=SCULPT,
                **kw, avoid=CARVE_AVOID)


def photo(q, m="zoom_in"):
    return {"search": q, "motion": m}


def beat(te, roman, ch, visual, shots=None, scene=None, search="Kailasa temple Ellora"):
    x = {"narration": te, "narration_roman": roman, "chapter": ch, "search": search,
         "visual_type": "ai_image", "visual": visual}
    if scene:
        x["scene"] = scene
    else:
        x["shots"] = shots
    return x


ADD = {
    27: [   # ch2: the Chalukya model and the southern carvers
        (beat("ఇంకో బలమైన పోలిక ఉంది... కర్ణాటకలోని పట్టదకల్‌లో చాళుక్యులు కట్టిన విరూపాక్ష గుడి!",
              "Inko balamaina polika undhi... Karnaatakaloni Pattadhakallo Chaalukyulu kattina Viroopaaksha gudi!", 2,
              "split: the Virupaksha temple at Pattadakal and the Kailasa at Ellora",
              scene={"type": "split", "split": {
                  "left": {"search": "Virupaksha temple Pattadakal", "label": "పట్టదకల్ (చాళుక్యులు)"},
                  "right": {"search": "Kailasa temple Ellora", "label": "ఎల్లోరా కైలాసం"}}}), "pattadakal"),
        (beat("ఆ గుడి నమూనానే తీసుకుని... ఇక్కడ ఒకే కొండలో ఇంకా పెద్దగా చెక్కారని పరిశోధకులు అంటారు.",
              "Aa gudi namoonaane theesukuni... ikkada oke kondalo inkaa peddhagaa chekkaarani parishodhakulu antaaru.", 2,
              "the Virupaksha temple at Pattadakal",
              [photo("Virupaksha temple Pattadakal"),
               shot(TEMPLE, "the Kailasa temple's tiered Dravida tower rising inside its rock pit, seen from the cliff rim",
                    "the copied plan grown into a giant", "high wide shot from the cliff rim, 24 mm lens",
                    "the pyramidal tower, the flat-roofed hall, the Nandi pavilion and the bridge, all one rock",
                    motion="zoom_out")], search="Virupaksha temple Pattadakal"), "pattadakal"),
        (beat("ఓడించిన రాజుల గుడినే మించిపోయే గుడి... అదే అసలు గెలుపు ప్రకటన అని ఒక వాదన.",
              "Odinchina raajula gudine minchipoye gudi... adhe asalu gelupu prakatana ani oka vaadhana.", 2,
              "a Rashtrakuta king looking down at the finished temple",
              [shot(TEMPLE, "an 8th-century Deccan king seen from behind on the cliff rim, looking down at the new temple",
                    "victory carved in stone",
                    "an 8th-century Deccan king seen from behind: gold crown, silk dhoti, gold armlets, a white "
                    "umbrella held by an attendant; no face visible", "wide shot over the king's shoulder, 35 mm lens",
                    "royal banners in the wind, the temple glowing far below", motion="pan_right")]), "pattadakal"),
        (beat("పల్లవ దేశం నుంచి శిల్పుల బృందాలు... ఇక్కడికి వచ్చి పనిచేసి ఉండొచ్చని కూడా అంటారు.",
              "Pallava dhesham nunchi shilpula brundhaalu... ikkadiki vachchi panichesi undochchani kooda antaaru.", 2,
              "a guild of southern stone carvers walking north",
              [shot(SITE, "a guild of stone carvers walking along a dusty Deccan road with tools on their shoulders",
                    "the long walk north", "wide shot, 35 mm lens",
                    "bundles of iron chisels, wooden mallets, bullock carts, a banner of the guild",
                    people=CARVERS, setting="a dusty 8th-century road across the Deccan plateau, dry grass, "
                                            "acacia trees, low hills", motion="pan_left")]), "guilds"),
    ],
    52: [   # ch3: how long did it take? the dating debate
        (beat("పద్దెనిమిది వందల ఎనభై మూడులో... బ్రిటిష్ సర్వేయర్ జేమ్స్ బర్జెస్ ఇది దంతిదుర్గుడి కాలం పని అన్నాడు.",
              "Paddhenimidhi vandhala enabhai moodulo... British surveyor James Burgess idhi Dhanthidhurgudi kaalam pani annaadu.", 3,
              "document: Burgess's 1883 report on the date",
              scene={"type": "document", "fact": {
                  "title": "Report on the Elura Cave Temples (1883)",
                  "source": "J. Burgess, Archaeological Survey of Western India vol. V (1883), archive.org",
                  "headline": "దంతిదుర్గుడి కాలం?",
                  "paragraphs": ["It is by far the most extensive and elaborate rock-cut temple in India",
                                 "it was constructed in the reign of Dantidurga"],
                  "highlight": ["it was constructed in the reign of Dantidurga"]}}), "dating"),
        (beat("ఇంకొందరైతే... ఇది ఎన్నో తరాలు, ఎన్నో రాజవంశాలు కలిసి చేసిన పని అనుకున్నారు.",
              "Inkondharaithe... idhi enno tharaalu, enno raajavamshaalu kalisi chesina pani anukunnaaru.", 3,
              "generations of carvers, old and young, at work",
              [shot(SITE, "an old master carver and a young apprentice chiselling the same wall side by side",
                    "generations passing the chisel", "medium shot, 50 mm lens",
                    "grey beard and a boy's hands on the same chisel line, rock dust in the light",
                    people="an old Deccan master carver with a grey beard and a boy apprentice, both in off-white "
                           "dhotis and cloth headbands")]), "dating"),
        (beat("కానీ ఇప్పటి అంచనా ప్రకారం... ప్రధాన గుడి దాదాపు ఇరవై ఏళ్లలోనే చెక్కారు!",
              "Kaani ippati anchanaa prakaaram... pradhaana gudi dhaadhaapu iravai ellalone chekkaaru!", 3,
              "the temple rising out of the rock over two decades",
              [shot(SITE, "the half-carved temple standing out of the rock, its upper tower finished and the base "
                          "still rough", "two decades of work frozen in one frame", "high wide shot, 24 mm lens",
                    "the finished tower top, rough lower walls, scaffolds of rope and ladders", people=CARVERS,
                    label="~20 ఏళ్లు")]), "dating"),
    ],
    56: [   # ch4 opens: the entrance
        (beat("గుడి ముఖద్వారం దాటగానే ఎదురుగా... తామర మీద కూర్చున్న గజలక్ష్మి కనిపిస్తుంది.",
              "Gudi mukhadhvaaram dhaataagaane edhurugaa... thaamara meedha koorchunna Gajalakshmi kanipisthundhi.", 4,
              "the Gajalakshmi panel at the entrance",
              [photo("Kailasa temple Ellora Gajalakshmi"),
               carving("a carved basalt panel of the goddess Lakshmi seated on a lotus, elephants on both sides",
                       "the first thing every visitor sees", "medium shot, 50 mm lens",
                       "lotus petals, stone water-pots raised by the elephants' trunks, worn basalt")]), "gaja"),
        (beat("ఆమె పక్కన ఏనుగులు... ఈ బొమ్మను రాజరికానికి గుర్తుగా చూస్తారు.",
              "Aame pakkana enugulu... ee bommanu raajarikaaniki gurthugaa choosthaaru.", 4,
              "the carved elephants beside Lakshmi",
              [carving("carved stone elephants raising their trunks beside the seated goddess",
                       "a sign of kingship", "close-up, 85 mm lens",
                       "trunk folds, carved jewellery on the elephants, chisel marks", motion="pan_left")]), "gaja"),
        (beat("ప్రాంగణంలో రెండు వైపులా... రెండు భారీ రాతి ఏనుగులు కాపలా కాస్తున్నట్టు నిలబడి ఉంటాయి.",
              "Praanganamlo rendu vaipulaa... rendu bhaaree raathi enugulu kaapalaa kaasthunnattu nilabadi untaayi.", 4,
              "the two free-standing stone elephants in the courtyard",
              [photo("Kailasa temple Ellora elephant statue"),
               shot(TEMPLE, "a life-size free-standing stone elephant in the rock courtyard, the temple behind it",
                    "a stone guard at the gate", "low angle, 35 mm lens",
                    "weathered trunk, a broken tusk, the tall dhvajastambha pillar beyond")]), "gaja"),
    ],
    58: [
        (beat("ఆ ఏనుగులు, సింహాలు ఒకేలా ఉండవు... కొన్ని మేస్తూ, కొన్ని ఒకదాన్నొకటి చీల్చుకుంటూ!",
              "Aa enugulu, simhaalu okelaa undavu... konni mesthoo, konni okadhaannokati cheelchukuntoo!", 4,
              "the plinth frieze of elephants and lions in every attitude",
              [photo("Kailasa temple Ellora elephant frieze", "pan_right"),
               carving("a long carved frieze of elephants and lions along the temple plinth, each in a different pose",
                       "one elephant feeding, a lion fighting another beast", "medium wide, 35 mm lens",
                       "curled trunks, lion manes, lotus mouldings above them", motion="pan_right")]), "plinth"),
    ],
    61: [   # under the bridge, and the epic friezes
        (beat("ఆ రాతి వంతెన కిందే... రెండు భారీ శివ శిల్పాలు ఎదురెదురుగా ఉంటాయి.",
              "Aa raathi vanthena kindhe... rendu bhaaree Shiva shilpaalu edhuredhurugaa untaayi.", 4,
              "the shadowy space under the rock bridge",
              [shot(TEMPLE, "the dark space under the carved rock bridge between the Nandi pavilion and the hall",
                    "two giant carvings facing each other in the shadow", "low angle, 24 mm lens",
                    "the bridge's underside, shafts of light, huge carved figures on both walls",
                    light="soft shafts of light into deep shadow")]), "bridge"),
        (beat("ఒక వైపు ఉగ్ర రూపంలో మండే కళ్లతో శివుడు... ఇంకో వైపు ధ్యానంలో మహాయోగి.",
              "Oka vaipu ugra roopamlo mande kallatho Shivudu... inko vaipu dhyaanamlo Mahaayogi.", 4,
              "the fierce Shiva and the meditating Shiva",
              [photo("Kailasa temple Ellora Shiva sculpture"),
               carving("a calm carved basalt Shiva seated in meditation, eyes half closed, sages around him",
                       "stillness facing fury", "medium shot, 50 mm lens",
                       "folded legs, matted hair, small carved hermits at his sides", motion="zoom_out")]), "bridge"),
        (beat("ఒకే దేవుడు, రెండు రూపాలు... ఒక వైపు ఉగ్రం, ఇంకో వైపు ప్రశాంతం.",
              "Oke dhevudu, rendu roopaalu... oka vaipu ugram, inko vaipu prashaantham.", 4,
              "the two carvings in one frame",
              [carving("two colossal carved Shiva figures on facing walls, one many-armed and fierce, one seated calm",
                       "one god, two moods", "wide shot, 24 mm lens",
                       "the fierce figure's raised arms and weapons, the calm figure's folded hands",
                       label="ఉగ్రం / ప్రశాంతం")]), "bridge"),
        (beat("పక్కనే మెట్ల గోడల మీద... రామాయణ కథ మొత్తం వరుసలు వరుసలుగా చెక్కారు.",
              "Pakkane metla godala meedha... Raamaayana katha mottham varusalu varusalugaa chekkaaru.", 4,
              "split: the Ramayana and Mahabharata friezes",
              scene={"type": "split", "split": {
                  "left": {"search": "Kailasa temple Ellora Ramayana panel", "label": "రామాయణం"},
                  "right": {"search": "Kailasa temple Ellora Mahabharata panel", "label": "మహాభారతం"}}}), "epics"),
        (beat("అవతలి వైపు గోడ మీద... మహాభారత ఘట్టాలు, పాండవులు కౌరవుల యుద్ధం కనిపిస్తాయి.",
              "Avathali vaipu goda meedha... Mahaabhaaratha ghattaalu, Paandavulu Kauravula yuddham kanipisthaayi.", 4,
              "the Mahabharata friezes on the other stair wall",
              [carving("carved bands of chariots, archers and elephants in battle on a basalt wall",
                       "the great war frozen in stone", "close-up tracking along the frieze, 50 mm lens",
                       "chariot wheels, bows drawn, falling warriors, worn edges", motion="pan_right")]), "epics"),
    ],
    64: [   # the side halls: mother goddesses and the blood-demon
        (beat("దక్షిణం వైపు కొండలో ఇంకో హాలు... దాన్ని యజ్ఞశాల అని పిలుస్తారు.",
              "Dhakshinam vaipu kondalo inko haalu... dhaanni yagnashaala ani pilusthaaru.", 4,
              "the yajnashala hall cut into the south cliff",
              [shot(TEMPLE, "a pillared hall cut into the sheer south cliff face of the temple court",
                    "a hidden hall in the cliff", "medium wide, 35 mm lens",
                    "two square pillars with tall carved female guardians, dark interior beyond",
                    light="soft shafts of light into deep shadow")]), "yajna"),
        (beat("అందులో వరుసగా మాతృదేవతల పెద్ద విగ్రహాలు... గోడకు అంటకుండా విడిగా చెక్కారు.",
              "Andhulo varusagaa maathrudhevathala peddha vigrahaalu... godaku antakundaa vidigaa chekkaaru.", 4,
              "the row of mother-goddess sculptures",
              [photo("Kailasa temple Ellora Matrikas"),
               carving("a row of large seated goddess sculptures carved almost free of the back wall",
                       "a gallery of mothers in stone", "wide shot tracking along the row, 35 mm lens",
                       "seated figures with their mounts below them, some heads broken, deep shadow behind",
                       motion="pan_right")]), "yajna"),
        (beat("వాటి మధ్యలో ఎముకల గూడు లాంటి కాలుడి బొమ్మ... నవ్వుతూ చూస్తుంటుంది!",
              "Vaati madhyalo emukala goodu laanti Kaaludi bomma... navvuthoo choosthuntundhi!", 4,
              "the grinning skeletal Kal figure",
              [carving("a gaunt skeletal carved figure with a grinning face and a cobra necklace, in dim light",
                       "an eerie grin in the dark", "close-up, 85 mm lens",
                       "ribs carved in stone, a cobra girdle, worn basalt",
                       light="a single low warm side light, deep shadows",
                       grade="moody teal shadows with warm amber highlights, crushed blacks")]), "yajna"),
        (beat("తూర్పు గ్యాలరీలో ఇంకో వింత కథ... రక్తం నుంచి పుట్టే రాక్షసుడి కథ!",
              "Thoorpu gyaalareelo inko vintha katha... raktham nunchi putte raakshasudi katha!", 4,
              "the long east gallery of carved panels",
              [shot(TEMPLE, "a long pillared gallery cut into the back cliff, panel after panel of carvings",
                    "walking into the story gallery", "one-point perspective down the gallery, 24 mm lens",
                    "square pillars, deep carved panels, light falling in from the court",
                    light="soft shafts of light into deep shadow")]), "blood"),
        (beat("కథ ప్రకారం, వాడి ప్రతి రక్తపు చుక్క నేల మీద పడితే... ఇంకో రాక్షసుడు పుడతాడు.",
              "Katha prakaaram, vaadi prathi rakthapu chukka nela meedha padithe... inko raakshasudu pudathaadu.", 4,
              "a carved demon multiplying in the panel",
              [carving("a carved panel where small demon figures seem to multiply around a large one",
                       "one becomes many", "medium shot, 50 mm lens",
                       "many small carved figures, a many-armed warrior god above them, no blood shown")]), "blood"),
        (beat("అందుకే శిల్పంలో వీరభద్రుడు... ఆ రక్తం కింద పడకుండా ఒక గిన్నె పట్టుకుని ఉంటాడు.",
              "Andhuke shilpamlo Veerabhadhrudu... aa raktham kindha padakundaa oka ginne pattukuni untaadu.", 4,
              "document: the Guide on Virabhadra's bowl",
              scene={"type": "document", "fact": {
                  "title": "A Guide to the Elura Cave Temples (1900), Kailasa, east corridor",
                  "source": "A Guide to the Elura Cave Temples (Nizam's Government, 1900), archive.org",
                  "headline": "రక్తం పడకుండా గిన్నె",
                  "paragraphs": ["Virabhadra, six-armed, with damru, trisula, and bowl to catch the blood of "
                                 "Ratnasura, for every drop of it that fell to the ground produced another demon "
                                 "like himself"],
                  "highlight": ["bowl to catch the blood"]}}), "blood"),
    ],
    68: [   # the Ravana panel, close up
        (beat("ఆ శిల్పాన్ని దగ్గరగా చూడండి... పార్వతి భయంతో శివుడిని గట్టిగా పట్టుకుంది.",
              "Aa shilpaanni dhaggaragaa choodandi... Paarvathi bhayamtho Shivudini gattigaa pattukundhi.", 4,
              "Parvati clinging to Shiva in the Ravana panel",
              [photo("Ravana shaking Mount Kailasa Ellora"),
               carving("in the carved panel, the goddess turning and clinging to the seated god's arm",
                       "fear frozen in stone", "close-up, 85 mm lens",
                       "her hand on his arm, her turned body, the mountain carved under them")]), "panel"),
        (beat("ఆమె చెలికత్తె అయితే... నేల కంపిస్తుంటే భయపడి పారిపోతూ కనిపిస్తుంది!",
              "Aame chelikaththe aithe... nela kampisthunte bhayapadi paaripothoo kanipisthundhi!", 4,
              "checklist: who does what in the Ravana panel",
              scene={"type": "checklist", "checklist": {"title": "రావణ శిల్పంలో", "items": [
                  {"text": "రావణుడు: పర్వతం కుదుపు", "ok": True, "at": 0.4},
                  {"text": "పార్వతి: శివుడిని పట్టుకుంది", "ok": True, "at": 1.4},
                  {"text": "చెలికత్తె: పారిపోతోంది!", "ok": True, "at": 3.0}]}}), "panel"),
        (beat("పైన మేఘాల వెనక నుంచి... దేవతలు ఈ దృశ్యాన్ని తొంగి చూస్తుంటారు.",
              "Paina meghaala venaka nunchi... dhevathalu ee dhrushyaanni thongi choosthuntaaru.", 4,
              "carved gods peeping from carved clouds",
              [carving("small carved divine figures peeping over carved clouds at the top of the panel",
                       "the heavens watching", "medium close-up, 50 mm lens",
                       "scalloped stone clouds, crowned heads, folded hands", motion="zoom_out")]), "panel"),
        (beat("కింద రావణుడి గిరగిరా కదలిక... పైన శివుడి నిశ్చలత. అదే ఈ శిల్పం మ్యాజిక్.",
              "Kindha Raavanudi giragiraa kadhalika... paina Shivudi nishchalatha. Adhe ee shilpam magic.", 4,
              "the whole Ravana panel, motion below and stillness above",
              [photo("Ravana shaking Mount Kailasa Ellora", "zoom_out"),
               carving("the whole carved panel: a many-armed demon king straining below, a calm seated god above",
                       "whirl against stillness", "wide shot, 35 mm lens",
                       "the demon's fan of arms, the god's still pose, attendants and clouds")]), "panel"),
    ],
    69: [   # Ravana's heads
        (beat("ఉత్తరం గ్యాలరీలో మాత్రం... రావణుడి ఇంకో రూపం ఉంది. ఇది ఇంకా షాకింగ్.",
              "Uththaram gyaalareelo maathram... Raavanudi inko roopam undhi. Idhi inkaa shocking.", 4,
              "the dark north gallery",
              [shot(TEMPLE, "a dim pillared gallery on the north side of the court, one panel lit at the far end",
                    "something waiting in the dark", "slow push down the gallery, 35 mm lens",
                    "square pillars, carved panels in shadow, a single shaft of light",
                    light="a single low warm side light, deep shadows",
                    grade="moody teal shadows with warm amber highlights, crushed blacks")]), "heads"),
        (beat("శివలింగం ముందు మోకాళ్ల మీద రావణుడు... చుట్టూ తనే నరుక్కున్న తొమ్మిది తలలు!",
              "Shivalingam mundhu mokaalla meedha Raavanudu... chuttoo thane narukkunna thommidhi thalalu!", 4,
              "document: the Guide's description of Ravana's nine heads",
              scene={"type": "document", "fact": {
                  "title": "A Guide to the Elura Cave Temples (1900), Kailasa, north corridor",
                  "source": "A Guide to the Elura Cave Temples (Nizam's Government, 1900), archive.org",
                  "headline": "తొమ్మిది తలలు",
                  "paragraphs": ["a kneeling figure of Ravana upholding the salunkha or altar on which is a linga, "
                                 "with nine of his heads, which he has already cut off, around it"],
                  "highlight": ["with nine of his heads, which he has already cut off"]}}), "heads"),
        (beat("పదో తల కూడా నరకబోతుంటే... శివుడే ప్రత్యక్షమై ఆపాడని పురాణ కథ.",
              "Padho thala kooda narakabothunte... Shivude prathyakshamai aapaadani puraana katha.", 4,
              "the carved linga on its altar",
              [carving("a carved Shiva linga on a raised altar with a ring of small carved crowned heads around it",
                       "the moment before the tenth", "medium shot, 50 mm lens",
                       "the linga, the ring of stone heads, a kneeling carved figure below; no blood, no gore",
                       light="a single low warm side light, deep shadows")]), "heads"),
    ],
    73: [   # the paint
        (beat("మండపం పైకప్పు మీద చూస్తే... రెండు మూడు పొరల రంగులు ఒకదాని మీద ఒకటి కనిపిస్తాయి.",
              "Mandapam paikappu meedha choosthe... rendu moodu poralu rangulu okadhaani meedha okati kanipisthaayi.", 4,
              "old painted layers on the porch ceiling",
              [photo("Kailasa temple Ellora ceiling painting"),
               carving("faded painted fragments on a carved stone ceiling, layers of colour peeling over each other",
                       "three paintings on top of each other", "close-up looking up, 50 mm lens",
                       "red ochre, faded green and white, flaking plaster edges", motion="pan_right")]), "paint"),
        (beat("అంటే ఈ రంగుల్ని శతాబ్దాల పాటు... మళ్లీ మళ్లీ వేస్తూ వచ్చారు.",
              "Ante ee rangulni shathaabdhaala paatu... malli malli vesthoo vachchaaru.", 4,
              "checklist: the temple's paint history",
              scene={"type": "checklist", "checklist": {"title": "రంగుల చరిత్ర", "items": [
                  {"text": "8వ శతాబ్దం: మొత్తం రంగులు", "ok": True, "at": 0.8},
                  {"text": "2-3 పొరలు, ఒకదానిపై ఒకటి", "ok": True, "at": 2.4},
                  {"text": "18వ శతాబ్దం: మళ్లీ రంగులు?", "ok": True, "at": 3.8}]}}), "paint"),
        (beat("పద్దెనిమిదో శతాబ్దంలో మరాఠా రాణి అహల్యాబాయి హోల్కర్... కొన్ని భాగాలకు రంగులు వేయించిందని అంటారు.",
              "Paddhenimidho shathaabdhamlo Maraatha raani Ahalyaabaai Holkar... konni bhaagaalaku rangulu veyinchindhani antaaru.", 4,
              "painters repainting the temple walls by lamp light",
              [shot(TEMPLE, "18th-century painters on bamboo scaffolds repainting a carved temple wall",
                    "fresh colour on old stone", "medium wide, 35 mm lens",
                    "clay pots of red ochre and lime, brushes, bamboo scaffolds, a carved wall",
                    people="18th-century Maratha-era painters: men in white dhotis and red turbans, seen from behind",
                    avoid_extra="a queen's face or portrait")]), "ahilya"),
        (beat("బర్జెస్ మాటల్లో... ఆ పాత ముక్కలు కొన్ని, అజంతా చిత్రాలతో కూడా పోటీ పడతాయట!",
              "Burgess maatallo... aa paatha mukkalu konni, Ajanthaa chithraalatho kooda poti padathaayata!", 4,
              "a fine old painted fragment",
              [carving("a fine faded painted fragment of a flying figure on a temple ceiling, delicate lines",
                       "beauty under the soot", "macro close-up, 100 mm lens",
                       "thin black outlines, ochre and green, cracked plaster", label="అజంతా స్థాయి?")]), "paint"),
    ],
    93: [   # ch6: later visitors
        (beat("రాష్ట్రకూటులు పోయాక కూడా... బహమనీ, నిజాంషాహీ సుల్తానులు తమ దర్బారుతో ఇక్కడికి వచ్చేవారని అంటారు.",
              "Raashtrakootulu poyaaka kooda... Bahamanee, Nizaamshaahee sulthaanulu thama dharbaarutho ikkadiki vachchevaarani antaaru.", 6,
              "a sultan's court party arriving at the temple court",
              [shot(TEMPLE, "a Deccan sultan's court party on horses and elephants arriving at the rim of the temple court",
                    "a royal picnic at a wonder", "wide shot, 28 mm lens",
                    "silk canopies, horses, a howdah elephant, attendants with umbrellas; all seen from afar",
                    people="15th-16th-century Deccan courtiers seen from far away: long jamas, turbans, sashes; "
                           "no faces in close-up, no ruler shown", motion="pan_right")]), "visitors"),
        (beat("పదిహేడో శతాబ్దం చివర్లో... మొఘల్ చక్రవర్తి ఔరంగజేబ్ కూడా ఈ గుడిని చూశాడని చెబుతారు.",
              "Padhihedho shathaabdham chivarlo... Moghal chakravarthi Aurangazeb kooda ee gudini choosaadani chebuthaaru.", 6,
              "a Mughal camp near Ellora",
              [shot(TEMPLE, "a distant Mughal camp of white tents on the plateau above the Ellora cliffs at dusk",
                    "an emperor's visit", "high wide shot, 24 mm lens",
                    "rows of white tents, banners, camp fires, the dark cliff and the temple pit below",
                    light="golden-hour light, long shadows", avoid_extra="the emperor's face or portrait",
                    motion="zoom_out")]), "visitors"),
    ],
}

NEW_CLAIMS = {
    "pattadakal": {"claim": "Kailasa's plan and details closely resemble the Chalukya Virupaksha temple at Pattadakal; "
                            "scholars read this as a statement of Rashtrakuta victory over the Chalukyas.",
                   "status": "fact", "sources": [BR, TP],
                   "quote": "the resemblances both in plan and details between this and the temple of Virupaksha at "
                            "Pattadakal (Burgess 1883); Scholars have suggested that this is meant to represent the "
                            "victory of its patrons, the Rashtrakuta Dynasty, over the Chalukyas (MAP Academy)"},
    "guilds": {"claim": "It has been argued that sculptor guilds from Pallava territories came to Ellora under "
                        "Rashtrakuta patronage.", "status": "legend", "sources": [TP],
               "quote": "it has also been argued that sculptor guilds from Pallava territories may have been drawn to "
                        "Ellora by Rashtrakuta patronage."},
    "dating": {"claim": "Burgess (1883) dated it to Dantidurga's reign; it was once thought the work of many "
                        "generations; the newer consensus is about two decades under Dantidurga and Krishna I.",
               "status": "disputed", "sources": [BR, TP],
               "quote": "a new consensus attributing it to around two decades of activity under the Rashtrakuta "
                        "kings Dantidurga and Krishna I in the late eighth century CE (MAP Academy)"},
    "gaja": {"claim": "A Gajalakshmi (Lakshmi on lotuses with elephants), a sign of kingship, faces the entrance; two "
                      "great free-standing stone elephants stand in the front court.", "status": "fact",
             "sources": [BG, TP],
             "quote": "the visitor is met by a large sculpture of Lakshmi over the lotuses, with her attendant elephants"},
    "plinth": {"claim": "The plinth's elephants and lions are carved in every attitude, feeding or tearing one another.",
               "status": "fact", "sources": [BG, TP],
               "quote": "its row of huge elephants and sardulas or lions, griffins, etc., in every possible attitude, "
                        "tearing one another or feeding"},
    "bridge": {"claim": "Under the bridge, a fierce Shiva (Kal Bhairava / Gajasura-slayer) and a meditating Shiva "
                        "(Mahayogi) face each other.", "status": "fact", "sources": [BG, TP],
               "quote": "on the lower exterior walls of the Nandi mandapa and the sabhamandapa, are large sculptures of "
                        "Gajasurasamharamurti and a meditating Shiva facing each other (MAP Academy)"},
    "epics": {"claim": "Friezes on the stair walls tell the Ramayana and episodes of the Mahabharata war.",
              "status": "fact", "sources": [BG, TP],
              "quote": "On the outer wall of the south stair is carved, in a series of lines, the story of the "
                       "Ramayana ... and on the north side some of the episodes from the other Hindu epic"},
    "yajna": {"claim": "A hall in the south cliff, called the yajnashala (sacrificial hall), holds a row of "
                       "mother-goddess figures carved free of the wall, with a grinning skeletal Kal.",
              "status": "fact", "sources": [BG, TP, SH],
              "quote": "Kal, a grinning skeleton with cobra girdle and necklace ... All these figures are quite separate "
                       "from the wall"},
    "blood": {"claim": "A gallery panel shows Virabhadra with a bowl to catch the blood of a demon, every drop of which "
                       "would produce another demon (a Puranic story).", "status": "legend", "sources": [BG, SH],
              "quote": "Virabhadra, six-armed, with damru, trisula, and bowl to catch the blood of Ratnasura, for every "
                       "drop of it that fell to the ground produced another demon like himself"},
    "panel": {"claim": "In the Ravana panel Parvati clings to Shiva, her maid flees, gods watch from the clouds; "
                       "Ravana's whirl contrasts with Shiva's stillness.", "status": "fact", "sources": [BG, SH, TP],
              "quote": "Parvati is stretched out clinging to Siva; while her maid, in fright at the shaking of the "
                       "ground under her feet, is represented in the background fleeing for safety."},
    "heads": {"claim": "A north-gallery panel shows Ravana kneeling before a linga with nine heads he has cut off around "
                       "it; in the story Shiva stops him before the tenth.", "status": "fact", "sources": [BG, SH],
              "quote": "a kneeling figure of Ravana upholding the salunkha or altar on which is a linga, with nine of his "
                       "heads, which he has already cut off, around it, while he is in the act of cutting off the tenth"},
    "paint": {"claim": "The temple was painted and repainted: two or three successive coatings survive on the porch "
                       "roof, some comparable to Ajanta paintings.", "status": "fact", "sources": [BG, TP],
              "quote": "there are still some bits in the roof of the porch, of two or three successive coatings, that "
                       "would compare favourably even among many of the Ajanta paintings."},
    "ahilya": {"claim": "In the 18th century the Maratha queen Ahilyabai Holkar sponsored repainting of some sections.",
               "status": "legend", "sources": [TP],
               "quote": "in the eighteenth century, the Maratha queen Ahilyabai Holkar sponsored a renovation and the "
                        "repainting of some sections of the temple."},
    "visitors": {"claim": "Bahmani and Nizam Shahi rulers visited with their courts; Aurangzeb visited in the late 17th "
                          "century.", "status": "legend", "sources": [TP],
                 "quote": "These included various rulers of the Bahmani and Nizam Shahi dynasties, who visited the "
                          "temples for recreational visits along with their courts; the Mughal emperor Aurangzeb "
                          "Alamgir visited it in the late seventeenth century"},
}

# pacing (writer warnings): a real-photo proof inset by beat 2 (was the document at ~31 s), and a graphic on the
# clip-free beats 18, 33, 49 and 82 so no run of 10+ beats are not 10 in a row without one
assert beats[2]["narration"].startswith("మనుషులు... కేవలం ఉలి") and not beats[2]["shots"][0].get("clip")
beats[2]["shots"][0]["inset"] = {"search": "Kailasa temple Ellora"}
bt = beats[18]
assert bt["narration"].startswith("దాదాపు ఏడు వందల యాభైలు") and not any(x.get("clip") for x in bt["shots"])
bt.pop("shots")
bt["scene"] = {"type": "checklist", "checklist": {"title": "ఎప్పుడు చెక్కారు?", "items": [
    {"text": "రాష్ట్రకూట రాజులు", "ok": True, "at": 0.6},
    {"text": "క్రీ.శ. 750-760లు (అంచనా)", "ok": True, "at": 2.2},
    {"text": "~1200 ఏళ్ల క్రితం", "ok": True, "at": 4.0}]}}
bt["visual"] = "checklist: when was it carved?"
bt = beats[33]     # the ch2 run after the new Pattadakal map would be 11 beats long without a graphic
assert bt["narration"].startswith("ప్రధాన మండపంలో పదహారు") and not any(x.get("clip") for x in bt["shots"])
bt.pop("shots")
bt["scene"] = {"type": "checklist", "checklist": {"title": "ప్రధాన మండపం", "items": [
    {"text": "16 స్తంభాలు", "ok": True, "at": 1.4},
    {"text": "నాలుగు నాలుగు వరుసలు", "ok": True, "at": 3.2}]}}
bt["visual"] = "checklist: the sixteen-pillar hall"
bt = beats[49]     # ch3: beats 43-52 had no graphic
assert bt["narration"].startswith("గుడి ఉన్న ప్రాంగణం") and not any(x.get("clip") for x in bt["shots"])
bt.pop("shots")
bt["scene"] = {"type": "checklist", "checklist": {"title": "రాతి ప్రాంగణం", "items": [
    {"text": "పొడవు ~82 మీటర్లు", "ok": True, "at": 2.0},
    {"text": "వెడల్పు ~46 మీటర్లు", "ok": True, "at": 4.0}]}}
bt["visual"] = "checklist: the size of the rock court"
bt = beats[82]     # ch5: Bhandarkar's identification (beats 79-90 had no graphic)
assert bt["narration"].startswith("చరిత్రకారుడు ఆర్ జీ భండార్కర్") and not any(x.get("clip") for x in bt["shots"])
bt.pop("shots")
bt["scene"] = {"type": "checklist", "checklist": {"title": "భండార్కర్ గుర్తింపు", "items": [
    {"text": "ఏలాపురం = ఎల్లోరా", "ok": True, "at": 1.6},
    {"text": "కొండ మీద అద్భుత గుడి = కైలాసం", "ok": True, "at": 3.6}]}}
bt["visual"] = "checklist: Bhandarkar's identification"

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
for src in ({"title": "J. Burgess, Report on the Elura Cave Temples (ASWI V, 1883), archive.org", "url": BR},
            {"title": "A Guide to the Elura Cave Temples (Nizam's Government, 1900), archive.org", "url": BG},
            {"title": "ThePrint / MAP Academy: Kailasanatha Temple's rock-cut glory", "url": TP},
            {"title": "Sahapedia: Shiva Sculptures of Kailash Temple, Ellora", "url": SH}):
    if not any(x.get("url") == src["url"] for x in b["sources"]):
        b["sources"].append(src)

P.write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
words = sum(len(x["narration"].split()) for x in new_beats)
print(f"{len(beats)} -> {len(new_beats)} beats, {words} words, {len(b['claims'])} claims")
