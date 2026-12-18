"""Lengthen boards/queue/richest.json to 10+ min for the Kiran voice (owner 2026-12-18).

The Kiran AI voice reads ~1.95 words/s incl. cards, so the 1,000-word script would render ~8.5 min. This adds beats
built ONLY from sources opened in this session (2026-12-18, scheduled queue run):
  - Res Gestae Divi Augusti: Thayer/LacusCurtius (penelope.uchicago.edu, Loeb text) + classics.mit.edu (both STRONG):
    four gifts to the treasury of 150 million sesterces, 82 temples rebuilt in one consulship, the bronze pillars.
  - Philostratus, Lives of the Sophists (Loeb, archive.org, STRONG): "Then misuse your windfall"; Herodes' will of a
    mina a year for every citizen and how the Athenians got little or nothing (single ancient source -> legend).
  - Hwui Li, The Life of Hiuen-Tsiang (tr. Beal 1911, archive.org b28983841, STRONG) + V.A. Smith in Jackson's
    History of India vol. 2 ch. 13 (ibiblio.org): 75 days, 10,000 monks each given 100 gold pieces and a pearl,
    the king begging his sister for a second-hand garment.
  - Psellus, Chronographia (Sewter tr.: sourcebooks.fordham.edu + archive.org, both STRONG): spiral underground
    galleries for Basil II's treasure, gems hidden not worn, a plain dark purple robe.
  - Marco Polo (Yule-Cordier: gutenberg.org + archive.org): nobody dares refuse the paper money, on pain of death.
  - Al-Umari via bu.edu + digitalhistory.uh.edu (both STRONG): "Kiss the ground!" refused, "I make obeisance to God
    who created me!", the mithqal fell from 25+ to 22 dirhams or less.
  - Domingo Paes in R. Sewell, A Forgotten Empire (1900; archive.org forgottenempire00robe + gutenberg.org 3310):
    "as large as Rome", "the best provided city in the world", streets crowded with people and elephants.
  - Jakob Fugger's 1523 letter to Charles V in R. Ehrenberg, Capital and Finance in the Age of the Renaissance
    (archive.org, STRONG) + Greg Steinmetz, Financial History issue 114 (2015, fhmagazine.org).
  - Tavernier, Travels in India (Ball ed., archive.org): the jewel-keepers' cost figure and Bernier's lower one
    (told as what he was told, legend status: estimates only).
britannica.com returned 403 to this session. No new clips (the board keeps its 10); 0 clips were made
(data/clip_status.json), so beats go anywhere. Also turns 3 clip-free beats into graphics.
    python3.13 research/audits/extend_richest.py && python3.13 -m ytauto.writer boards/queue/richest.json
"""

import copy
import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "boards" / "queue" / "richest.json"
RG1 = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Augustus/Res_Gestae/4*.html"
RG2 = "http://classics.mit.edu/Augustus/deeds.html"
PHIL = "https://archive.org/stream/philostratuseuna00phil/philostratuseuna00phil_djvu.txt"
LIFE = "https://archive.org/download/b28983841/b28983841_djvu.txt"
JACK = "https://ibiblio.org/britishraj/Jackson2/chapter13.html"
PS1 = "https://sourcebooks.fordham.edu/basis/psellus-chrono01.asp"
PS2 = "https://archive.org/download/michael-psellus-chronographia/Michael_Psellus_Chronographia_djvu.txt"
POLO1 = "https://archive.org/stream/bookofsermarcopo01polo_0/bookofsermarcopo01polo_0_djvu.txt"
POLO2 = "https://www.gutenberg.org/cache/epub/10636/pg10636.txt"
UM1 = "https://www.bu.edu/africa/outreach/teachingresources/history/ancient-to-medieval-history/k_o_mali"
UM2 = "https://www.digitalhistory.uh.edu/active_learning/explorations/1492/mansa_musa_visit.cfm"
SEW1 = "https://archive.org/download/forgottenempire00robe/forgottenempire00robe_djvu.txt"
SEW2 = "https://www.gutenberg.org/cache/epub/3310/pg3310.txt"
EHR = "https://archive.org/download/capitalandfinanc037633mbp/capitalandfinanc037633mbp_djvu.txt"
FHM = "https://fhmagazine.org/financial-history-issue-114-summer-2015/0717636001440076157/p22"
LITTLE = "https://archive.org/download/dli.bengal.10689.12736/10689.12736_djvu.txt"
BANG = "https://en.banglapedia.org/index.php/Jagat_Sheth_Family"
TAV = "https://archive.org/download/dli.ernet.381/381-Travels%20in%20India%20by%20Jean-baptiste%20Tavernier_djvu.txt"

b = json.loads(P.read_text(encoding="utf-8"))
assert len(b["beats"]) == 108, "already extended?"
beats = b["beats"]


def base(i):
    """The first AI still at or near beat i (same era/setting), used as the template for a new shot."""
    for j in [i, i - 1, i + 1, i - 2, i + 2, i - 3, i + 3]:
        for sh in beats[j].get("shots") or []:
            if sh.get("still"):
                return sh["still"]
    raise ValueError(i)


def shot(i, subject, moment, people, camera, details, motion="zoom_in", label=None, **kw):
    s = copy.deepcopy(base(i))
    s.update({"subject": subject, "moment": moment, "people": people, "camera": camera, "details": details})
    s.update({k: v for k, v in kw.items() if v})
    out = {"still": s, "motion": motion}
    if label:
        out["label"] = label
    return out


def beat(i, te, roman, visual, shots=None, scene=None):
    x = {"narration": te, "narration_roman": roman, "chapter": beats[i]["chapter"],
         "search": beats[i].get("search", "gold coins treasure"), "visual_type": "ai_image", "visual": visual}
    if scene:
        x["scene"] = scene
    else:
        x["shots"] = shots
    return x


def ck(title, *items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": tx, "ok": ok, "at": at} for tx, ok, at in items]}}


def doc(title, source, headline, paras, hl):
    return {"type": "document", "fact": {"title": title, "source": source, "headline": headline,
                                         "paragraphs": paras, "highlight": [hl]}}


ADD = {
    9: [
        (beat(9, "ఆ శాసనాన్ని రెండు కంచు స్తంభాల మీద చెక్కించి... రోమ్‌లో నిలబెట్టారు.",
              "Aa shaasanaanni rendu kanchu sthambhaala meedha chekkinchi... Romlo nilabettaaru.",
              "two tall bronze pillars engraved with Latin text before a round marble tomb",
              [shot(9, "two tall bronze pillars covered in engraved lines of Latin letters, standing before a huge round marble tomb",
                    "citizens stopping to read the emperor's own account", "Roman citizens in white togas and tunics, seen from behind",
                    "low-angle wide shot, 24 mm lens", "green-gold bronze, carved letters too small to read, cypress trees, marble steps",
                    avoid=base(9)["avoid"] + ", readable text")]), "rg_pillars"),
    ],
    12: [
        (beat(12, "అంతేకాదు... నాలుగుసార్లు ప్రభుత్వ ఖజానాకే తన సొంత డబ్బు ఇచ్చాడు.",
              "Anthekaadhu... naalugusaarlu prabhuthva khajaanaake thana sontha dabbu ichchaadu.",
              "an emperor's servants carrying chests of coins into a state treasury",
              [shot(12, "servants carrying heavy iron-bound chests of silver coins up the steps of a Roman temple treasury",
                    "the chests opened before officials", "Roman treasury officials in togas, slaves in plain tunics, faces in shadow",
                    "medium-wide shot, 35 mm lens", "silver coins spilling, wax tablets, marble columns, guards with spears")]), "aug_treasury"),
        (beat(12, "మొత్తం నూట యాభై మిలియన్ సెస్టర్సెస్... ఒకే ఏడాదిలో ఎనభై రెండు గుడులు కూడా మళ్లీ కట్టించాడు!",
              "Mottham noota yaabhai million sestertses... oke edaadhilo enabhai rendu gudulu kooda malli kattinchaadu!",
              "checklist: what Augustus paid from his own purse",
              scene=ck("అగస్టస్ సొంత డబ్బుతో", ("సైన్యానికి: 170 మిలియన్", True, 0.8),
                       ("ఖజానాకు: 150 మిలియన్", True, 2.2), ("82 గుడులు మళ్లీ కట్టడం", True, 4.2))), "aug_treasury"),
    ],
    17: [
        (beat(17, "కానీ అటికస్ భయపడ్డాడు... ఇది నా స్థాయికి మించిన నిధి అని మళ్లీ రాశాడట.",
              "Kaani Atticus bhayapaddaadu... idhi naa sthaayiki minchina nidhi ani malli raashaadata.",
              "a worried man writing a second letter by lamplight",
              [shot(17, "a worried Greek nobleman writing a second letter on a wax tablet by an oil lamp, gold glinting in the dark behind him",
                    "he hesitates before sealing it", "a Greek nobleman in his 50s in a white himation, face half in shadow",
                    "medium close shot, 50 mm lens", "a stylus, a wax tablet, a seal ring, a half-open chest of gold")]), "herodes_misuse"),
        (beat(17, "కథ ప్రకారం చక్రవర్తి జవాబు... అయితే దుర్వినియోగం చేసుకో! అది నీ అదృష్టం!",
              "Katha prakaaram chakravarthi javaabu... aithe dhurviniyogam chesuko! Adhi nee adhrushtam!",
              "quote card: Philostratus on Nerva's reply",
              scene=doc("Philostratus, Lives of the Sophists II.1", "Philostratus, tr. W.C. Wright (Loeb, 1922), archive.org",
                        "'దుర్వినియోగం చేసుకో!'",
                        ["To which the Emperor (Nerva at that time was on the throne) replied: \"Use what you have found.\"",
                         "\"Then misuse your windfall,\" replied the Emperor"],
                        "\"Then misuse your windfall,\" replied the Emperor")), "herodes_misuse"),
    ],
    19: [
        (beat(19, "తన వీలునామాలో... ప్రతి ఏథెన్స్ పౌరుడికీ ఏటా ఒక మినా ఇవ్వమని రాశాడని అంటారు.",
              "Thana veelunaamaalo... prathi Athens pourudikee etaa oka mina ivvamani raashaadani antaaru.",
              "a will being read aloud to a crowd in the Athenian agora",
              [shot(19, "a herald reading a long scroll aloud to a cheering crowd in a marble city square",
                    "the crowd hears they will each get money every year", "ancient Athenian citizens in tunics and himations, a herald on steps",
                    "wide shot, 28 mm lens", "the unrolled scroll, marble stoa columns, raised hands", motion="pan_right",
                    setting="the Agora of 2nd-century Athens: marble stoas, statues, the Acropolis on the hill behind",
                    avoid=base(19)["avoid"] + ", readable text")]), "herodes_will"),
        (beat(19, "కానీ ట్విస్ట్... తాతల కాలం నాటి అప్పుల లెక్కలు చూపించి, చాలామందికి ఏమీ ఇవ్వలేదట!",
              "Kaani twist... thaathala kaalam naati appula lekkalu choopinchi, chaalaamandhiki emee ivvaledhata!",
              "a clerk unrolling old debt records in front of angry citizens at a bank table",
              [shot(19, "a bank clerk unrolling old debt records across a table while citizens stare in anger",
                    "the promised money vanishes", "Athenian citizens in tunics, a clerk with a stylus",
                    "medium shot, 35 mm lens", "piles of old scrolls, a few coins, an abacus, angry pointing hands",
                    setting="a money-changer's hall in 2nd-century Athens")]), "herodes_will"),
    ],
    41: [
        (beat(41, "ఆ దాన సభ... మొత్తం డెబ్బై ఐదు రోజుల పాటు జరిగిందని హ్యుయెన్ త్సాంగ్ జీవిత చరిత్ర చెబుతుంది.",
              "Aa dhaana sabha... mottham debbai aidu rojula paatu jarigindhani Hiuen Tsang jeevitha charithra chebuthundhi.",
              "the vast gift camp on the sands at Prayag",
              [shot(41, "a vast camp of thatched pavilions on the sandy bank where two rivers meet, endless queues of people",
                    "the great distribution in full swing", "thousands of monks in saffron robes, Brahmins with tilak, poor families",
                    "high wide shot, 24 mm lens", "heaps of cloth and grain, banners, smoke from cooking fires", motion="zoom_out")]), "harsha_75"),
        (beat(41, "పది వేల మంది బౌద్ధ భిక్షువులకు... ఒక్కొక్కరికీ వంద బంగారు నాణేలు, ఒక ముత్యం!",
              "Padhi vela mandhi Bouddha bhikshuvulaku... okkokkarikee vandha bangaaru naanelu, oka muthyam!",
              "checklist: one day of Harsha's gifts",
              scene=ck("ఒక్క రోజు దానం", ("10,000 మంది భిక్షువులు", True, 0.8), ("ఒక్కొక్కరికి 100 బంగారు నాణేలు", True, 2.4),
                       ("ఒక ముత్యం, ఒక బట్ట", True, 4.0))), "harsha_75"),
        (beat(41, "అంతా ఇచ్చేశాక... తన సోదరి దగ్గర ఒక పాత బట్ట అడిగి కట్టుకున్నాడు!",
              "Anthaa ichchesaaka... thana sodhari dhaggara oka paatha batta adigi kattukunnaadu!",
              "a king in a plain worn cloth, his jewels gone",
              [shot(41, "a king standing in a plain, worn, second-hand cotton cloth on the empty sands, his jewels all gone",
                    "he wraps the old cloth around himself", "a 7th-century Indian king in his 50s, bare-chested under a faded cloth; "
                    "a royal woman in a simple white saree handing it to him, faces soft in haze",
                    "medium shot, 50 mm lens", "empty treasure chests, footprints in sand, a folded crown cloth",
                    label="పాత బట్ట")]), "harsha_garment"),
        (beat(41, "ఆ తర్వాత చేతులు జోడించి... నా సంపదంతా పుణ్యంలోకి చేరింది అని సంతోషపడ్డాడట.",
              "Aa tharvaatha chethulu jodinchi... naa sampadhanthaa punyamloki cherindhi ani santhoshapaddaadata.",
              "the king with folded hands at sunset by the river",
              [shot(41, "a king in a plain cloth standing with folded hands on the river bank at sunset, smiling with joy",
                    "the moment after giving everything away", "a 7th-century Indian king in a faded cotton cloth, seen in silhouette",
                    "wide silhouette shot, 35 mm lens", "the meeting of two rivers, birds, the setting sun",
                    light="red-gold sunset backlight", motion="zoom_out")]), "harsha_garment"),
    ],
    56: [
        (beat(56, "ఖజానా గదులు సరిపోలేదు... అందుకే భూమి కింద సుడి తిరిగే సొరంగాలు తవ్వించాడు!",
              "Khajaanaa gadhulu saripoledhu... andhuke bhoomi kindha sudi thirige sorangaalu thavvinchaadu!",
              "a spiral tunnel cut deep underground, lit by torches, lined with treasure chests",
              [shot(56, "a spiral stone tunnel winding down deep underground, lined with iron-bound treasure chests, torches on the walls",
                    "the tunnel disappears into darkness", "no people visible", "high angle looking down the spiral, 24 mm lens",
                    "rough-cut stone, torch smoke, gold glinting from half-open chests", label="భూగర్భ ఖజానా")]), "basil_vaults"),
        (beat(56, "ముత్యాలు, రత్నాలు కిరీటాల్లో పెట్టుకోలేదు... అన్నీ ఆ భూగర్భ గదుల్లో దాచాడు.",
              "Muthyaalu, rathnaalu kireetaallo pettukoledhu... annee aa bhoogarbha gadhullo dhaachaadu.",
              "pearls and gems poured into a dark underground chest",
              [shot(56, "hands pouring pearls and coloured gems into a dark wooden chest deep underground",
                    "the lid about to close", "a Byzantine servant's hands only, no face", "macro close-up, 100 mm lens",
                    "white pearls, red and green stones, iron hinges, torchlight")]), "basil_vaults"),
        (beat(56, "తను మాత్రం... ముదురు ఊదా రంగు సాదా బట్టలోనే దర్బారుకు వచ్చేవాడని ప్సెల్లోస్ రాశాడు.",
              "Thanu maathram... mudhuru oodhaa rangu saadhaa battalone dharbaaruku vachchevaadani Psellos raashaadu.",
              "an emperor in a plain dark purple robe receiving governors",
              [shot(56, "a stern Byzantine emperor in a plain dark purple robe with only a few gems, receiving kneeling governors",
                    "he listens, unsmiling", "an 11th-century Byzantine emperor in his 60s, grey beard, plain dark purple robe; "
                    "governors in embroidered silk", "medium-wide shot, 35 mm lens",
                    "a simple throne, mosaics on the walls, soldiers in mail", setting="an audience hall of the Great Palace, Constantinople")]), "basil_vaults"),
    ],
    45: [
        (beat(45, "ఇంకా పట్టు బట్టలు, సుగంధ ద్రవ్యాలు... తూర్పు దేశాల ఖరీదైన కానుకలు కూడా పంపాడు.",
              "Inkaa pattu battalu, sugandha dhravyaalu... thoorpu dhesaala khareedhaina kaanukalu kooda pampaadu.",
              "Abbasid envoys unloading silks and perfumes before a Frankish court",
              [shot(45, "Abbasid envoys unrolling bright silks and opening carved boxes of perfumes before a Frankish king's court",
                    "the Franks stare at the gifts", "Abbasid envoys in turbans and long embroidered robes; Frankish nobles in wool tunics and cloaks",
                    "medium-wide shot, 35 mm lens", "silk bolts, incense smoke, brass caskets, a timber hall")]), "harun_gifts"),
    ],
    63: [
        (beat(63, "ఆ కాగితం డబ్బును తీసుకోననే ధైర్యం ఎవరికీ లేదు... కాదంటే మరణశిక్ష అని పోలో రాశాడు!",
              "Aa kaagitham dabbunu theesukonane dhairyam evarikee ledhu... kaadhante maranashiksha ani Polo raashaadu!",
              "a merchant nervously accepting paper notes under the eyes of Mongol guards",
              [shot(63, "a nervous merchant accepting a stack of dark paper banknotes with red seals while Mongol guards watch",
                    "he takes the notes without a word", "a 13th-century Chinese merchant in a silk robe; Mongol guards in lamellar armour",
                    "medium shot, 50 mm lens", "mulberry-bark paper notes, red vermilion seals, scales, bolts of silk",
                    avoid=base(63)["avoid"] + ", readable text")]), "polo_death"),
    ],
    69: [
        (beat(69, "సుల్తాన్ ముందు నేలను ముద్దాడమంటే... అది ఎలా కుదురుతుంది? అని నిరాకరించాడట.",
              "Sultaan mundhu nelanu mudhdhaadamante... adhi elaa kudhuruthundhi? ani niraakarinchaadata.",
              "a king from Mali standing upright before a seated sultan",
              [shot(69, "a tall West African king in rich robes standing upright in a Mamluk throne hall while courtiers bow to the floor",
                    "he refuses to kneel", "a 14th-century Malian king in flowing white and gold robes and a turban; "
                    "Mamluk courtiers in silk robes and turbans", "wide shot, 28 mm lens",
                    "carpets, brass lamps, carved arches, the seated sultan far away", setting="the Citadel of Cairo, 1324")]), "musa_kneel"),
        (beat(69, "చివరికి... నన్ను సృష్టించిన దేవుడికే నమస్కరిస్తున్నా అంటూ సాష్టాంగపడ్డాడు!",
              "Chivariki... nannu srushtinchina dhevudike namaskaristhunnaa antu saashtaangapaddaadu!",
              "the king prostrating, saying he bows to God alone",
              [shot(69, "the Malian king bowing his forehead to a carpet in prayer while the sultan half rises from his throne",
                    "the bow is to God, not to the sultan", "a 14th-century Malian king in white and gold robes; "
                    "a Mamluk sultan in a silk robe and turban", "low-angle medium shot, 35 mm lens",
                    "carpet patterns, lamp light, courtiers watching", setting="the Citadel of Cairo, 1324")]), "musa_kneel"),
    ],
    71: [
        (beat(71, "ముందు ఒక మిత్కాల్ బంగారం... ఇరవై ఐదు దిర్హమ్‌లకు పైనే. తర్వాత ఇరవై రెండు కూడా దాటలేదు!",
              "Mundhu oka mithkaal bangaaram... iravai aidu dhirhamlaku paine. Tharvaatha iravai rendu kooda dhaataledhu!",
              "checklist: the price of gold in Cairo before and after",
              scene=ck("కైరోలో బంగారం ధర", ("ముందు: 25 దిర్హమ్‌లకు పైనే", True, 1.2),
                       ("తర్వాత: 22 లేదా తక్కువ", False, 4.0))), "musa_mithqal"),
    ],
    76: [
        (beat(76, "దాదాపు ఎనభై ఏళ్ల తర్వాత... పోర్చుగీస్ వ్యాపారి డొమింగో పేస్ కూడా ఇక్కడికి వచ్చాడు.",
              "Dhaadhaapu enabhai ella tharvaatha... Portuguese vyaapaari Domingo Paes kooda ikkadiki vachchaadu.",
              "a Portuguese traveller on a hill looking down at a vast stone city",
              [shot(76, "a Portuguese traveller on a granite boulder hill looking down at a vast walled city of temples and bazaars",
                    "his first sight of the city", "a 16th-century Portuguese merchant in a dark doublet, hat and boots, with a local guide in a dhoti",
                    "wide shot over his shoulder, 24 mm lens", "boulders, temple towers, groves, water tanks, haze",
                    motion="pan_left")]), "paes"),
        (beat(76, "కొండ మీద నుంచి చూస్తే... ఈ నగరం రోమ్ అంత పెద్దదిగా కనిపించిందని రాశాడు!",
              "Kondaa meedha nunchi choosthe... ee nagaram Rome antha peddhadhigaa kanipinchindhani raashaadu!",
              "document: Paes on the size of Vijayanagara",
              scene=doc("Domingo Paes on Vijayanagara, c. 1520", "R. Sewell, A Forgotten Empire (1900), archive.org",
                        "'రోమ్ అంత పెద్దది'",
                        ["What I saw from thence seemed to me as large as Rome, and very beautiful to the sight",
                         "This is the best provided city in the world"],
                        "seemed to me as large as Rome")), "paes"),
        (beat(76, "జనం, ఏనుగులతో వీధుల్లో నడవడానికే దారి లేదు... ప్రపంచంలోనే అన్నీ దొరికే నగరం అన్నాడు.",
              "Janam, enugulatho veedhullo nadavadaanike dhaari ledhu... prapanchamlone annee dhorike nagaram annaadu.",
              "a crowded bazaar street full of people and elephants",
              [shot(76, "a packed bazaar street with elephants, carts and crowds, sacks of rice and pulses piled high",
                    "an elephant pushes through the crowd", "16th-century South Indian traders in dhotis and turbans, "
                    "women in bright cotton sarees, mahouts on elephants", "wide shot, 28 mm lens",
                    "grain sacks, flower garlands, stone mandapas, dust in the sun", motion="pan_right")]), "paes"),
    ],
    80: [
        (beat(80, "పదిహేను వందల ఇరవై మూడులో... ఫుగ్గర్ ఆ చక్రవర్తికే ఒక ఉత్తరం రాశాడు. బాకీ తీర్చమని!",
              "Padhihenu vandhala iravai moodulo... Fugger aa chakravarthike oka uttharam raashaadu. Baakee theerchamani!",
              "an old banker dictating a letter to a scribe",
              [shot(80, "an elderly German banker in a gold cap dictating a letter to a scribe at a heavy oak desk",
                    "he points firmly at the page", "a 16th-century Augsburg banker in his 60s in a dark fur-trimmed coat and gold cap; "
                    "a young scribe with a quill", "medium shot, 50 mm lens", "ledgers, coins, a wax seal, candle light",
                    setting="a 16th-century merchant's counting room in Augsburg, Germany", avoid=base(80)["avoid"] + ", readable text")]), "fugger_letter"),
        (beat(80, "నా సాయం లేకుండా మీకు ఆ కిరీటం వచ్చేది కాదు... ఇది అందరికీ తెలుసు!",
              "Naa saayam lekundaa meeku aa kireetam vachchedhi kaadhu... idhi andharikee thelusu!",
              "document: Fugger's 1523 letter to Charles V",
              scene=doc("Jakob Fugger to Charles V, 1523", "R. Ehrenberg, Capital and Finance in the Age of the Renaissance (1928), archive.org",
                        "'నా సాయం లేకుండా...'",
                        ["We have, moreover, advanced to Your Majesty's Agents for the same end a Great Sum of Money",
                         "It is well known that Your Imperial Majesty could not have gained the Roman Crown save with mine aid"],
                        "could not have gained the Roman Crown save with mine aid")), "fugger_letter"),
        (beat(80, "ఒక వ్యాపారి... ప్రపంచంలోనే శక్తిమంతుడైన చక్రవర్తికి ఇలా రాయడం! అదీ డబ్బు బలం.",
              "Oka vyaapaari... prapanchamlone shakthimanthudaina chakravarthiki ilaa raayadam! Adhee dabbu balam.",
              "a young emperor reading a letter, frowning",
              [shot(80, "a young emperor with a long jaw reading a sealed letter in a palace hall, frowning, courtiers watching",
                    "he lowers the letter slowly", "a 16th-century Habsburg emperor in his 20s in black velvet and a gold chain; "
                    "courtiers in doublets", "medium close shot, 85 mm lens", "a broken wax seal, tapestries, a crown on a cushion",
                    setting="a 16th-century Spanish royal palace hall", avoid=base(80)["avoid"] + ", readable text")]), "fugger_letter"),
    ],
    83: [
        (beat(83, "దీని ఖర్చు కోట్ల రూపాయలు అని... రాజు నగల లెక్కలు రాసేవాళ్లు తవెర్నియర్‌కు చెప్పారని అంటారు.",
              "Dheeni kharchu kotla roopaayalu ani... raaju nagala lekkalu raasevaallu Tavernierku cheppaarani antaaru.",
              "Mughal accountants with ledgers beside the jewelled throne",
              [shot(83, "Mughal court accountants with thick ledgers beside a jewelled golden throne, a European traveller listening",
                    "they whisper the cost", "Mughal clerks in white jamas and turbans; a 17th-century French traveller in a long coat",
                    "medium-wide shot, 35 mm lens", "rubies, emeralds, pearls on the throne, open ledgers, oil lamps",
                    avoid=base(83)["avoid"] + ", readable text")]), "peacock_cost"),
        (beat(83, "కానీ బెర్నియర్ అనే ఇంకో యాత్రికుడి లెక్క చాలా తక్కువ... అందుకే ఇవన్నీ అంచనాలే!",
              "Kaani Bernier ane inko yaathrikudi lekka chaalaa thakkuva... andhuke ivannee anchanaale!",
              "checklist: two estimates of the Peacock Throne",
              scene=ck("నెమలి సింహాసనం విలువ?", ("తవెర్నియర్ విన్నది: ~10.7 కోట్ల రూపాయలు", False, 1.2),
                       ("బెర్నియర్: 4 కోట్లు", False, 3.0), ("కచ్చితమైన లెక్క", False, 4.6))), "peacock_cost"),
    ],
    88: [
        (beat(88, "ముర్షిదాబాద్ టంకశాలను... ఈ కుటుంబమే తన చేతుల్లో ఉంచుకుంది.",
              "Murshidaabaad tankashaalanu... ee kutumbame thana chethullo unchukundhi.",
              "silver bars being struck into rupee coins in a Bengal mint",
              [shot(88, "workers striking silver blanks into rupee coins with iron dies and hammers, a banker checking scales",
                    "a hammer comes down on the die", "18th-century Bengali mint workers in dhotis; a Marwari banker in a white angarkha and turban",
                    "medium close shot, 50 mm lens", "silver bars, fresh coins, brass scales, a furnace glow",
                    setting="the 18th-century Murshidabad mint, Bengal: brick arches, wooden benches", avoid=base(88)["avoid"] + ", readable text")]), "seth_mint"),
        (beat(88, "వాళ్లు కాకుండా ఇంకెవరూ... ఒక్క రూపాయి వెండిని కూడా నాణెంగా మార్చే ధైర్యం చేయలేదు!",
              "Vaallu kaakundaa inkevaroo... okka roopaayi vendini kooda naanemgaa maarche dhairyam cheyaledhu!",
              "English and Dutch traders turned away at the mint gate",
              [shot(88, "European traders with gift boxes being turned away at a guarded mint gate while a banker watches from a balcony",
                    "the gate stays shut", "18th-century English and Dutch merchants in tricorn hats and long coats; guards with spears",
                    "wide shot, 28 mm lens", "a carved wooden gate, gift caskets, a banker in a white turban above",
                    setting="the gate of the Murshidabad mint, Bengal, 1720s")]), "seth_mint"),
    ],
}

NEW_CLAIMS = {
    "harun_gifts": {"claim": "Einhard: Harun sent Charlemagne magnificent gifts, stuffs, perfumes and other rich products of the East.",
                    "status": "fact", "sources": ["https://sourcebooks.fordham.edu/basis/einhard.asp",
                                                  "https://archive.org/download/lifeofcharlemagn001594mbp/lifeofcharlemagn001594mbp_djvu.txt"],
                    "quote": "he dispatched his ambassadors with them, and sent magnificent gifts, besides stuffs, perfumes, and other rich products of the Eastern lands."},
    "seth_mint": {"claim": "Fateh Chand's house had the sole use of the Murshidabad mint (Calcutta Council: no other shroff dared coin a rupee's worth of silver).",
                  "status": "fact", "sources": [LITTLE, BANG],
                  "quote": "he alone having the sole use of the mint, nor dare any other shroff buy or coin a rupee's worth of silver"},
    "rg_pillars": {"claim": "Augustus' Res Gestae was engraved on two bronze pillars set up in Rome (before his Mausoleum).",
                   "status": "fact", "sources": [RG1.replace("4*", "1*"), RG2],
                   "quote": "as engraved upon two bronze columns which have been set up in Rome."},
    "aug_treasury": {"claim": "Res Gestae 17 and 20: four times Augustus aided the treasury with his own money, 150 million sesterces; in his sixth consulship he rebuilt 82 temples.",
                     "status": "fact", "sources": [RG1, RG2],
                     "quote": "Four times I aided the public treasury with my own money, paying out in this manner to those in charge of the treasury one hundred and fifty million sesterces. / I rebuilt in the city eighty-two temples of the gods"},
    "herodes_misuse": {"claim": "Philostratus: when Atticus wrote that the treasure was beyond his station, Nerva replied 'Then misuse your windfall, for it is yours.'",
                       "status": "legend", "sources": [PHIL],
                       "quote": "But Atticus did not abandon his caution and wrote that the extent of the treasure was beyond his station. \"Then misuse your windfall,\" replied the Emperor"},
    "herodes_will": {"claim": "Philostratus: Atticus' will left every Athenian citizen a mina a year, but Herodes set old family debts against it and some got little or nothing.",
                     "status": "legend", "sources": [PHIL],
                     "quote": "His will, moreover, in which he bequeathed to the people of Athens a mina annually for every citizen ... some received payment of only a small sum, others nothing at all"},
    "harsha_75": {"claim": "Harsha's Prayag distribution (644) lasted seventy-five days; 10,000 Buddhist monks each received 100 pieces of gold, a pearl and a cotton garment.",
                  "status": "fact", "sources": [LIFE, JACK],
                  "quote": "10,000 of the religious community, arranged in a hundred ranks. Each received 100 pieces of gold, one pearl, one cotton garment"},
    "harsha_garment": {"claim": "Having given everything away, Harsha begged an ordinary second-hand garment from his sister and rejoiced that his treasure went to religious merit.",
                       "status": "fact", "sources": [LIFE, JACK],
                       "quote": "All being given away, he begged from his sister an ordinary second-hand garment, and having put it on he paid worship to the Buddhas of the ten regions"},
    "basil_vaults": {"claim": "Psellus: Basil II had spiral galleries dug underground for his treasure, hid pearls and gems there, and wore a plain dark purple robe.",
                     "status": "fact", "sources": [PS1, PS2],
                     "quote": "he had spiral galleries dug underground, after the Egyptian style, and there he kept safe a considerable proportion of his treasures."},
    "polo_death": {"claim": "Marco Polo: nobody in Kublai's realm dared refuse the paper money, on pain of death.", "status": "fact",
                   "sources": [POLO1, POLO2],
                   "quote": "And nobody, however important he may think himself, dares to refuse them on pain of death."},
    "musa_kneel": {"claim": "Al-Umari: told to kiss the ground before the sultan, Mansa Musa refused, then said 'I make obeisance to God who created me!' and prostrated.",
                   "status": "fact", "sources": [UM1, UM2],
                   "quote": "When we came in the sultan's presence we said to him: 'Kiss the ground!' but he refused outright saying: 'How may this be?' ... he said: 'I make obeisance to God who created me!' then he prostrated himself"},
    "musa_mithqal": {"claim": "Al-Umari: the gold mithqal had not gone below 25 dirhams; after 1324 it did not exceed 22 dirhams or less.",
                     "status": "fact", "sources": [UM1, UM2],
                     "quote": "The mithqal did not go below 25 dirhams and was generally above, but from that time its value fell ... The mithqal does not exceed 22 dirhams or less."},
    "paes": {"claim": "Domingo Paes (c. 1520) said Vijayanagara seemed as large as Rome, crowded with people and elephants, 'the best provided city in the world'.",
             "status": "fact", "sources": [SEW1, SEW2],
             "quote": "What I saw from thence seemed to me as large as Rome, and very beautiful to the sight ... This is the best provided city in the world"},
    "fugger_letter": {"claim": "In 1523 Jakob Fugger wrote to Charles V asking for repayment: 'It is well known that Your Imperial Majesty could not have gained the Roman Crown save with mine aid.'",
                      "status": "fact", "sources": [EHR, FHM],
                      "quote": "It is well known that Your Imperial Majesty could not have gained the Roman Crown save with mine aid"},
    "peacock_cost": {"claim": "Tavernier was told by the keepers of the jewel accounts that the throne cost 107,000 lakhs (his editor reads 107,000,000) rupees; Bernier said 4 crores: estimates only.",
                     "status": "legend", "sources": [TAV],
                     "quote": "those who keep the accounts of the King's jewels, and of the cost of this great work, have assured me that it amounts to 107,000 lakhs of rupees ... Bernier says 4 crores of rupees"},
}

# critic T8: the Basil-to-Polo stretch had no graphic; the Khmer intro beat (clip-free AI still) becomes a map
_k = beats[57]
assert _k["narration"].startswith("పన్నెండో శతాబ్దం") and not any(sh.get("clip") for sh in _k.get("shots") or [])
_k.pop("shots", None)
_k["scene"] = {"type": "map", "map": {
    "pins": [{"lonlat": [79.1318, 10.7828], "label": "తంజావూరు", "at": 0.6},
             {"lonlat": [103.8666, 13.4125], "label": "అంకోర్, కంబోడియా", "at": 1.8}],
    "focus": [[75.0, 5.0], [108.0, 20.0]]}}
_k["visual"] = "map: from South India to Angkor, Cambodia"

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
# Harsha's short would now run past 50 s with the Kiran voice: end it on his joy after giving all (84 words, ~43 s)
_h = b["shorts"][0]
assert new_beats[_h["from"]]["narration"].startswith("ఏడో శతాబ్దం")
_h["to"] = _h["from"] + 8
assert new_beats[_h["to"]]["narration"].startswith("ఆ తర్వాత చేతులు జోడించి")
for src in ({"title": "Res Gestae Divi Augusti, Loeb text on LacusCurtius (uchicago.edu)", "url": RG1},
            {"title": "Philostratus, Lives of the Sophists (Loeb, 1922), archive.org", "url": PHIL},
            {"title": "Hwui Li, The Life of Hiuen-Tsiang, tr. S. Beal (1911), archive.org", "url": LIFE},
            {"title": "Domingo Paes in R. Sewell, A Forgotten Empire (1900), archive.org", "url": SEW1},
            {"title": "R. Ehrenberg, Capital and Finance in the Age of the Renaissance, archive.org", "url": EHR}):
    if not any(x.get("url") == src["url"] for x in b["sources"]):
        b["sources"].append(src)

P.write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
words = sum(len(x["narration"].split()) for x in new_beats)
print(f"{len(beats)} -> {len(new_beats)} beats, {words} words, {len(b['claims'])} claims")
