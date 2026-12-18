"""Builds boards/queue/barbarika.json: Barbarika (Khatu Shyam), the warrior Krishna beheaded before Kurukshetra.

Queued script (queue writer, 2026-12-18). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "barbarika").
    python3.13 research/build_barbarika_board.py [queue_order]

ANGLE: the story everyone knows (three arrows, the head on the hill, Khatu Shyam) versus what the oldest text that
tells it actually says. PROOF FIRST, every source opened in the writing session:
- Skanda Purana, Maheshvara Khanda, Kaumarika Khanda ch. 59-66, G. V. Tagare's English translation (AITM vol. 50,
  Motilal Banarsidass) on archive.org (full text read: the-skanda-purana-part-2-...), cross-checked on wisdomlib.org
  (the same translation, chapter pages doc366047-doc366053). The editor's preface calls the Ghatotkaca/Barbarika
  chapters "definitely new". Everything in chapters 2-6 is told as "the Purana says", never as history.
- Vyasa's Mahabharata (K. M. Ganguli translation) on archive.org (Books IV-V, VII) + wisdomlib.org: Barbarika is
  absent; Ghatotkacha's son in the Udyoga Parva list is Anjanaparvan (killed by Ashwatthama, Drona Parva CLV);
  the Kaurava "how many days" council (Udyoga CXCVI-CXCVII).
- The popular telling (three arrows from Shiva, Agni's bow, head on a hillock, worshipped as Shyam, Falgun mela):
  Government of India, Ministry of Tourism, utsav.gov.in (status legend). The peepal-leaf test and the "losing side"
  vow could not be traced to any strong or news source, so they are NOT in the script.
- sacred-texts.com, Britannica and the Rajasthan government sites refused connections from this session; Google
  Books (Hiltebeitel 2009) showed a captcha. None of them is cited.
Map coordinates: python -m ytauto.geo (OpenStreetMap). Real photos: beat-level/shot `search` only (contact sheets not
checked in this session), never of a real person.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 6

# ---------------------------------------------------------------- shared look
BAR = ("@barbarika")
KAMA = ("a proud Indian princess in her 20s from the north-east: sharp eyes, gold and jade jewellery, a deep purple silk saree, long black hair braided with gold")
FIELD = ("the plain of Kurukshetra before the great war: two vast ancient Indian armies facing each other, war "
         "chariots with tall flags, elephants with armour, dust, conch shells, banners")
COUNCIL = ("an ancient Indian war council in a huge open-sided tent of red and gold cloth near Kurukshetra: kings on "
           "low carved seats in a half circle, brass lamps, weapons resting on stands")
PALACE = ("a thousand-storeyed golden palace in a great garden outside an ancient north-east Indian city: carved "
          "golden balconies, silk curtains, a jewelled swing, parrots and doves")
DWARKA = ("the ancient sea city of Dvaraka: white palaces and gold-topped towers by a blue sea, a royal assembly hall "
          "with carved pillars, Yadava guards with spears")
SHRINE = ("Guptakshetra on the Gujarat coast where the Mahi river meets the sea: a small ancient stone goddess shrine, "
          "a stepped stone water tank (kunda), banyan trees, oil lamps, the sea beyond")
TANK = ("a sacred stepped stone water tank (kunda) beside an ancient goddess shrine on the Gujarat coast, still green "
        "water, stone steps, lamps and flowers at the edge, the sea and dunes beyond")
SEA = "a wild Gujarat seashore at the mouth of the Mahi river: grey waves, wet sand, wind-bent trees"
HEAVEN = ("the golden summit of Mount Meru above the clouds: shining pillars of light, ancient gods in a celestial "
          "assembly, glowing mist")
PEAK = "a lone rocky hilltop overlooking the plain of Kurukshetra, a banner pole, wind, the battle far below"
TEXT = ("an old palm-leaf and paper manuscript library: stacks of Sanskrit manuscripts tied with cloth, brass "
        "lamps, a carved wooden reading stand")

NOBODY = "no people visible"
KINGS = ("ancient Indian kings and warriors in their 30s-60s: gold crowns, silk dhotis, angavastrams, armour, "
         "tilak on foreheads, beards")
PANDAVAS = ("five ancient Indian princes in simple pilgrim clothes, ochre dhotis and shawls, with a dignified woman "
            "in a red saree, seen from behind or far away, no clear faces")
GODDESSES = ("fourteen radiant Hindu goddesses standing in a glowing half circle: red and gold sarees, crowns, many "
             "arms holding lotus, sword and trident, calm faces, divine light")
SOLDIERS = "ancient Indian soldiers in dhotis and leather armour with bows and spears, seen in a crowd from behind"

CLEAR = "clear weather, deep blue sky"
DUST = "dry wind, golden dust hanging in the air"
STORM = "dark storm clouds, gusting wind"
NIGHT = "clear night, stars"
STILL = "still air indoors"

SUN = "hard midday sunlight, crisp shadows"
DAWN = "first golden light of sunrise, long shadows"
GOLD = "golden-hour light, warm rim light, long shadows"
LAMP = "warm golden oil-lamp light only, deep shadows"
MOON = "cold moonlight, deep blue shadows, a faint eerie glow"
DRAMA = "harsh dramatic side light, high contrast"
DIVINE = "radiant golden divine light from above, glowing haze"

G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_WARM = "warm saffron and earth tones, gentle contrast"
G_RED = "deep crimson and black with gold highlights, tense and dramatic"

AVOID = ("modern buildings, cars, phones, plastic, cement, tube lights, Western medieval armour, Chinese or Japanese "
         "style, English text, gore, blood, severed body parts shown graphically")

CUR = dict(P=KINGS, S=FIELD, W=CLEAR, L=SUN, G=G_EPIC)


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=AVOID,
      motion="zoom_in", label="", v=None, hero=False, frm=None):
    if len(moment) < 10:
        moment = f"the moment of {moment}"
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": avoid}, "motion": motion}
    if label:
        s["label"] = label
    if v:
        t0, t1, t2, cam, physics, sound = v
        s["clip"] = {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}
        s["clip_from"] = frm or "text"
        if hero:
            s["hero"] = True
    return s


def P(q, motion="zoom_in"):
    """A real archive photo shot (no label, rule 5)."""
    return {"search": q, "motion": motion}


beats = []


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Krishna Mahabharata painting",
      callout="", callout_sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": visual or (shots[0].get("still", {}).get("subject", shots[0].get("search", ""))[:120] if shots
                              else f"{scene['type']} graphic")}
    if reveal:
        b["reveal"] = True
    if shots:
        b["shots"] = shots
    if scene:
        b["scene"] = scene
    if callout:
        b["callout"] = callout
        if callout_sub:
            b["callout_sub"] = callout_sub
    beats.append(b)


def DOC(title, source, headline, paragraphs, highlight):
    return {"type": "document", "fact": {"title": title, "source": source, "headline": headline,
                                         "paragraphs": paragraphs, "highlight": [highlight]}}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def MAP(pins, focus, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": lb, "at": at} for ll, lb, at in pins],
                                   "routes": [{"from": a, "to": b, "at": at, "color": "#F59E0B", "dashed": True}
                                              for a, b, at in routes],
                                   "focus": focus}}


SKP = "Skanda Purana I.ii (Kaumarika Khanda), tr. G. V. Tagare, AITM vol. 50"
GAN = "The Mahabharata, tr. K. M. Ganguli"

KHATU, KURU, DVK, GUW, KHAM, DEL = ([75.5551, 27.3695], [76.8483, 29.9694], [68.9802, 22.2505],
                                    [91.7539, 26.1806], [72.6243, 22.3167], [77.2198, 28.6328])

# ================================================================ 0 HOOK
CUR.update(S=FIELD, W=DUST, L=GOLD, G=G_EPIC, P=SOLDIERS)
B("పద్దెనిమిది రోజుల కురుక్షేత్ర యుద్ధాన్ని... ఒక్క క్షణంలో ముగించగల వీరుడు ఒకడున్నాడు!",
  "Paddhenimidhi rojula Kurukshetra yuddhaanni... okka kshanamlo muginchagala veerudu okadunnaadu!", 0, [
    S(f"{BAR} standing alone on a rocky rise between two endless armies, drawing a giant bow with a glowing arrow",
      "the one warrior who could end the war: the arrow-tip blazing saffron red", "two armies of chariots and "
      "elephants stretching to the horizon on both sides, banners, dust, the arrow glowing", "low wide angle "
      "from behind his shoulder, 24 mm lens, both armies visible", label="ఒక్క క్షణం?", hero=True, v=(
          "a lone giant warrior stands between two vast armies, his bow lowered.",
          "he raises the bow and draws a glowing saffron arrow; dust swirls around him.",
          "the arrow-tip flares bright red as both armies freeze and look at him.",
          "slow push in from behind his shoulder, then a slight rise",
          "realistic cloth, hair and dust; the warrior's face and bow stay the same",
          "wind, a deep war drum, a rising conch")),
], search="Kurukshetra war painting")
B("కానీ యుద్ధం మొదలవకముందే... శ్రీకృష్ణుడే స్వయంగా అతని తలను నరికేశాడు!",
  "Kaani yuddham modhalavakamundhe... Sri Krishnude swayamgaa athani thalanu narikeshaadu!", 0, [
    S("a glowing spinning golden discus (Sudarshana chakra) flying through a war tent towards a giant warrior",
      "the instant before the strike: shocked kings rising from their seats", "the blazing discus with sharp "
      "teeth of light, motion streaks, toppled brass lamps, no blood", "dramatic low angle, 35 mm lens",
      P=KINGS, Sx=COUNCIL, W=STILL, L=DRAMA, G=G_RED, label="ఎందుకు?"),
], reveal=True, search="Sudarshana chakra Krishna painting")
B("ఇది కట్టుకథ కాదు. ఆ వీరుడి మాటలు... స్కాంద పురాణంలో ఇలా ఉన్నాయి.",
  "Idhi kattukatha kaadhu. Aa veerudi maatalu... Skaandha Puraanamlo ilaa unnaayi.", 0,
  scene=DOC("Krsna beheads Barbarika (Chapter 66)", SKP, "ONE MUHURTA",
            ["23. All of you stand by along with Arjuna and Kesava. Within one Muhurta I shall despatch everyone "
             "beginning with Bhisma to the abode of Yama.",
             "48. The infuriated son of Vasudeva cut off his head even as he was saying thus, by means of his "
             "sharp discus."],
            "Within one Muhurta I shall despatch everyone beginning with Bhisma to the abode of Yama."),
  visual="document: Skanda Purana ch. 66, Barbarika's boast and the beheading", search="Skanda Purana manuscript")
B("భీష్ముడితో మొదలుపెట్టి అందరినీ... ఒక్క ముహూర్తంలో యముడి దగ్గరకు పంపుతానన్నాడు.",
  "Bheeshmudi tho modhalupetti andharinee... okka muhoorthamlo Yamudi dhaggaraku panputhaanannaadu.", 0, [
    S(f"{BAR} speaking boldly in a royal war council, one hand raised", "the boast that shocked the kings",
      "kings in gold crowns turning to stare, Arjuna's bow resting on a stand", "medium shot, 50 mm lens",
      Sx=COUNCIL, W=STILL, L=LAMP, G=G_EPIC),
    P("Mahabharata miniature painting council", "pan_left"),
])
B("తన సొంత మనవడిని... పాండవుల వంశం వాడిని... కృష్ణుడు ఎందుకు చంపాడు?",
  "Thana sontha manavadini... Paandavula vamsham vaadini... Krishnudu endhuku champaadu?", 0, [
    S("a serene dark-skinned Krishna figure in yellow silk, peacock feather crown, seen from behind in a war tent, "
      "a discus of light hovering over his finger", "a mystery: why?", "dim lamps, the shadows of kings on the "
      "tent cloth", "over-the-shoulder shot, 50 mm lens", P="a divine figure seen only from behind, no face",
      Sx=COUNCIL, W=STILL, L=LAMP, G=G_MYST),
    P("Krishna miniature painting Met Museum", "zoom_out"),
], search="Krishna painting Metropolitan Museum")
B("ఆ వీరుడి పేరు బర్బరీకుడు. రాజస్థాన్‌లో ఇతన్నే ఖాటూ శ్యామ్ అని నమ్మి పూజిస్తారు.",
  "Aa veerudi peru Barbareekudu. Rajasthan lo ithanne Khatu Shyam ani nammi poojisthaaru.", 0, [
    P("Khatu Shyam temple Rajasthan"),
    S("a temple shrine glowing with oil lamps and marigold garlands around a dark sacred head-shaped idol, "
      "pilgrims' flags in saffron", "devotion today", "brass lamps, marigolds, saffron triangular flags, incense "
      "smoke", "medium shot, 50 mm lens", P="Rajasthani devotees in bright turbans and odhnis, seen from behind",
      Sx="a white marble Rajasthani temple interior", W=STILL, L=LAMP, G=G_WARM),
], search="Khatu Shyam temple")
B("కానీ మీకు తెలిసిన కథ... ఆ పాత గ్రంథంలోని కథ... రెండూ ఒకటి కాదు!",
  "Kaani meeku thelisina katha... aa paatha grantham loni katha... rendoo okati kaadhu!", 0,
  scene={"type": "split", "split": {"left": {"search": "Khatu Shyam temple", "label": "ప్రజల కథ"},
                                    "right": {"search": "Skanda Purana manuscript", "label": "స్కాంద పురాణం"}}},
  visual="split: the folk story vs the Skanda Purana", search="Khatu Shyam temple")
B("తల తెగిన తర్వాత కూడా... అతను యుద్ధాన్ని ఎలా చూశాడు? ఏం చూశాడు?",
  "Thala thegina tharvaatha kooda... athanu yuddhaanni elaa choosaadu? Em choosaadu?", 0, [
    S("a giant stone-like warrior's head with open glowing eyes resting on a lonely hilltop, watching a battle "
      "far below", "the watching head", "wind, a banner pole, distant dust of battle, no wound shown",
      "wide shot from behind the head, 24 mm lens", P=NOBODY, Sx=PEAK, W=STORM, L=MOON, G=G_MYST),
], search="Barbarika head Khatu Shyam")
B("ఆ తల చివరికి చెప్పిన నిజం... ఈ వీడియో చివర్లో మీకే తెలుస్తుంది.",
  "Aa thala chivariki cheppina nijam... ee video chivarlo meeke thelusthundhi.", 0, [
    S("the plain of Kurukshetra at dusk seen from the hilltop, a strange double-shaped glow on the horizon",
      "a quiet promise", "the glow half silver half gold, smoke, banners", "wide shot, 24 mm lens", P=NOBODY,
      Sx=PEAK, W=DUST, L="dusk, violet sky", G=G_MYST, motion="pan_left"),
])

# ================================================================ 1 NOT IN VYASA
CUR.update(S=TEXT, W=STILL, L=LAMP, G=G_WARM, P=NOBODY)
B("ముందు ప్రజల్లో బాగా ప్రచారంలో ఉన్న కథ చూద్దాం.",
  "Mundhu prajallo baagaa prachaaramlo unna katha choodhaam.", 1, [
    P("Khatu Shyam mela pilgrims"),
], search="Khatu Shyam mela")
B("ఆ కథ ప్రకారం... శివుడు బర్బరీకుడికి మూడు బాణాలు ఇచ్చాడు.",
  "Aa katha prakaaram... Shivudu Barbareekudiki moodu baanaalu icchaadu.", 1, [
    S("three glowing arrows floating in divine light above an open palm", "the gift of Shiva in the folk telling",
      "arrows with blazing tips, a trident silhouette in the clouds behind", "close-up, 85 mm lens",
      P="a young warrior's open hands only", Sx="a Himalayan mountain shrine in the clouds", W=CLEAR, L=DIVINE,
      G=G_EPIC, label="మూడు బాణాలు"),
], search="Shiva painting Himalaya")
B("అగ్నిదేవుడు ఒక విల్లు ఇచ్చాడట. దాంతో మూడు లోకాలు గెలవొచ్చు అంటారు.",
  "Agnidhevudu oka villu icchaadata. Dhaantho moodu lokaalu gelavocchu antaaru.", 1, [
    S("a great bow forged in fire rising out of sacred flames", "Agni's gift", "a curved bow glowing orange, "
      "sparks, a fire altar", "low angle, 35 mm lens", Sx="an ancient Vedic fire altar at night", W=NIGHT,
      L="firelight", G=G_RED),
    P("Agni sculpture museum", "zoom_out"),
], search="Agni sculpture")
B("అతని శక్తి చూసి... అతను యుద్ధంలోకి రాకూడదని కృష్ణుడు అనుకున్నాడని కథ.",
  "Athani shakthi choosi... athanu yuddhamloki raakoodadhani Krishnudu anukunnaadani katha.", 1, [
    P("Krishna Arjuna chariot painting"),
], search="Krishna Arjuna painting")
B("బర్బరీకుడు సంతోషంగా తన తలను అర్పించాడని భక్తులు చెబుతారు.",
  "Barbareekudu santhoshamgaa thana thalanu arpinchaadani bhakthulu chebuthaaru.", 1, [
    S(f"{BAR} kneeling calmly with folded hands before a divine figure, eyes closed in peace",
      "the offering in the folk story", "a sunrise behind, flowers at his knees, no weapon raised",
      "wide shot, 35 mm lens", P="a kneeling warrior and a divine figure seen from behind", Sx=PEAK, W=CLEAR,
      L=DAWN, G=G_WARM),
])
B("ఆ తలను కొండపై పెట్టి... కలియుగంలో నా పేరుతోనే పూజలందుకుంటావని వరమిచ్చాడట.",
  "Aa thalanu kondapai petti... Kaliyugamlo naa perutho ne poojalandhukuntaavani varamicchaadata.", 1, [
    S("a glowing sacred head-shaped idol on a hillock, marigold garlands, a saffron flag", "the boon",
      "lamps, a peacock feather, the hill and the plain behind", "medium shot, 50 mm lens", Sx=PEAK, W=CLEAR,
      L=GOLD, G=G_WARM),
], search="Khatu Shyam idol")
B("భారత ప్రభుత్వ పర్యాటక శాఖ వెబ్‌సైట్ కూడా... ఈ కథనే రాసింది.",
  "Bhaaratha prabhuthva paryaataka shaakha website kooda... ee kathane raasindhi.", 1,
  scene=DOC("Khatu Shyam Mela", "Ministry of Tourism, Govt. of India (utsav.gov.in)", "THE POPULAR STORY",
            ["Legend that once Lord Krishna asked for the head of Barbrika, grandson of Bhima. He was endowed with "
             "teen ban (three arrows) by Lord Shiva and Agni dev gave him a bow to conquer all the three worlds.",
             "Lord Krishna pleased had his head placed upon a hillock, to be worshipped in Kaliyuga like him."],
            "He was endowed with teen ban (three arrows) by Lord Shiva"),
  visual="document: Ministry of Tourism page on the Khatu Shyam legend", search="Khatu Shyam temple")
B("ఆ తల దొరికిందని నమ్మే చోటు... రాజస్థాన్, సీకర్ జిల్లాలోని ఖాటూ గ్రామం.",
  "Aa thala dhorikindhani namme chotu... Rajasthan, Sikar jillaaloni Khatu graamam.", 1,
  scene=MAP([(KHATU, "ఖాటూ", 1.5), (KURU, "కురుక్షేత్రం", 3.0), (DEL, "ఢిల్లీ", 4.0)],
            [[74.4, 26.6], [78.0, 30.4]], [(KURU, KHATU, 4.6)]),
  visual="map: Khatu in Sikar district, Rajasthan, and Kurukshetra", search="Khatu Shyam temple")
B("ఫాల్గుణ మాసంలో పది రోజుల జాతరకు... లక్షల మంది భక్తులు వస్తారని ఆ పేజీ చెబుతోంది.",
  "Phaalguna maasamlo padhi rojula jaatharaku... lakshala mandhi bhakthulu vasthaarani aa page chebuthondhi.", 1, [
    P("Khatu Shyam temple"),
    P("Khatu Shyam mela crowd", "pan_right"),
], search="Khatu Shyam mela")
B("కానీ ఇక్కడే మొదటి షాక్... వ్యాసుడి మహాభారతంలో బర్బరీకుడి పేరే లేదు!",
  "Kaani ikkade modhati shock... Vyaasudi Mahaabhaarathamlo Barbareekudi pere ledhu!", 1, [
    S("an ancient sage scribe writing on palm leaves by lamplight, a long scroll of names unrolled",
      "the name that is missing", "a stylus, palm leaves, a gap glowing in the scroll", "close-up, 85 mm lens",
      P="an elderly sage with a white beard, saffron cloth, rudraksha beads, seen in profile", L=LAMP,
      G=G_MYST, label="పేరే లేదు!"),
], reveal=True, search="Vyasa Mahabharata manuscript")
B("యుద్ధానికి ముందు పాండవ సైన్యంలో వీరుల జాబితా ఉంది. అందులో ఘటోత్కచుడు ఉన్నాడు.",
  "Yuddhaaniki mundhu Paandava sainyamlo veerula jaabithaa undhi. Andhulo Ghatothkachudu unnaadu.", 1, [
    P("Mahabharata manuscript illustration Pandava army"),
    S("@ghatotkacha towering over chariots in the Pandava camp", "the giant ally", "banners, elephants, warriors "
      "looking up at him", "low wide angle, 24 mm lens", P=SOLDIERS, Sx=FIELD, W=DUST, L=GOLD, G=G_EPIC),
], search="Ghatotkacha painting")
B("అతని కొడుకు పేరు కూడా ఉంది... కానీ ఆ పేరు అంజనపర్వుడు!",
  "Athani koduku peru kooda undhi... kaani aa peru Anjanaparvudu!", 1,
  scene=DOC("Udyoga Parva, Section CXCVII", GAN, "HIS SON'S NAME",
            ["...and the mighty-armed Sankha, and Hidimva's son of great might; and this latter's son Anjanparvan "
             "endued with great strength and prowess..."],
            "this latter's son Anjanparvan endued with great strength and prowess"),
  visual="document: Ganguli, Udyoga Parva CXCVII, Ghatotkacha's son Anjanaparvan", search="Mahabharata manuscript")
B("ఆ అంజనపర్వుడిని యుద్ధంలో... అశ్వత్థామ చంపాడని వ్యాసుడు రాశాడు.",
  "Aa Anjanaparvudini yuddhamlo... Ashwatthaama champaadani Vyaasudu raasaadu.", 1, [
    S("a night battle in the sky: a dark giant warrior hurling trees from the clouds at an archer on a chariot",
      "Anjanaparvan's last fight, from the Drona Parva", "arrows of light, a gold chariot, storm clouds, no gore",
      "wide low angle, 24 mm lens", P=SOLDIERS, Sx=FIELD, W=STORM, L=MOON, G=G_RED),
], search="Ashwatthama painting")
B("మరి బర్బరీకుడి కథ ఎక్కడిది? సమాధానం... స్కాంద పురాణం.",
  "Mari Barbareekudi katha ekkadidhi? Samaadhaanam... Skaandha Puraanam.", 1, [
    P("Skanda Purana manuscript"),
], search="Skanda Purana manuscript")
B("అందులో మాహేశ్వర ఖండంలో... కౌమారికా ఖండం అనే ఒక భాగం ఉంది.",
  "Andhulo Maaheshwara khandamlo... Kaumaarikaa khandam ane oka bhaagam undhi.", 1, [
    S("a thick stack of palm-leaf manuscript bundles, one bundle untied and glowing", "finding the chapter",
      "red cloth ties, wooden covers, lamp light", "close-up, 50 mm lens", L=LAMP, G=G_WARM),
])
B("అక్కడ యాభై తొమ్మిది నుంచి అరవై ఆరు వరకు అధ్యాయాల్లో... ఈ కథ ఉంది.",
  "Akkada yaabhai thommidhi nunchi aravai aaru varaku adhyaayaallo... ee katha undhi.", 1, [
    S("an old printed book of the Skanda Purana open on a stand, chapter pages turning in a breeze",
      "chapters fifty-nine to sixty-six", "old paper, a brass lamp, a bookmark ribbon", "close-up, 50 mm lens",
      avoid=AVOID + ", readable text"),
], callout="అధ్యాయాలు 59-66", callout_sub="స్కాంద పురాణం, కౌమారికా ఖండం")
B("దీన్ని ఇంగ్లీష్‌లోకి అనువదించిన పండితుడు... జి వి తగారే.",
  "Dheenni English loki anuvadhinchina pandithudu... G V Tagare.", 1, [
    P("Sanskrit manuscript library India", "pan_left"),
], search="Sanskrit manuscript library")
B("ఘటోత్కచుడు, బర్బరీకుడి సాహసాలు... ఖచ్చితంగా కొత్తవే అని ఆ పుస్తకం ముందుమాటే రాసింది.",
  "Ghatothkachudu, Barbareekudi saahasaalu... khachchithamgaa kotthave ani aa pusthakam mundhumaate raasindhi.", 1, [
    S("a scholar's desk with an open book, spectacles, notes and a lamp at night", "the editor's note",
      "ink pen, notebooks, an old Sanskrit dictionary", "medium close shot, 50 mm lens",
      avoid=AVOID + ", readable text"),
])
B("అంటే మహాభారతంలో లేని కథ... పురాణంలో పుట్టింది. ఇప్పుడు ఆ అసలు కథలోకి వెళ్దాం.",
  "Ante Mahaabhaarathamlo leni katha... puraanamlo puttindhi. Ippudu aa asalu kathaloki veldhaam.", 1, [
    S("a palm-leaf manuscript glowing as its painted figures seem to come alive", "into the story",
      "a painted warrior on the leaf, light spilling out", "macro shot, 85 mm lens", L=DIVINE, G=G_EPIC,
      motion="zoom_in"),
])

# ================================================================ 2 THE RIDDLE AND A WEDDING
CUR.update(S=PALACE, W=CLEAR, L=GOLD, G=G_EPIC, P=NOBODY)
B("కథ మొదలయ్యేది ఘటోత్కచుడితో. భీముడికి, హిడింబికి పుట్టిన రాక్షస వీరుడు.",
  "Katha modhalayyedhi Ghatothkachudi tho. Bheemudiki, Hidimbiki puttina raakshasa veerudu.", 2, [
    S("@ghatotkacha standing on a forest cliff, arms crossed, huge and proud", "the hero of the first part",
      "a deep green forest below, mist, birds", "low angle, 24 mm lens", P="@ghatotkacha alone",
      Sx="the dense Himalayan forest of Hidimba at dawn", L=DAWN, G=G_EPIC),
    P("Ghatotkacha wayang puppet", "zoom_out"),
], search="Ghatotkacha wayang")
B("కృష్ణుడి సలహాతో అతను... ప్రాగ్జ్యోతిషపురానికి ఒక పెళ్లి కోసం బయలుదేరాడు.",
  "Krishnudi salahaatho athanu... Praagjyothishapuraaniki oka pelli kosam bayaludheraadu.", 2, [
    S("@ghatotkacha flying through the night sky over forests with three giant companions", "the journey east",
      "moonlit clouds, rivers shining below", "wide aerial shot, 24 mm lens", P="@ghatotkacha and three giant "
      "companions in dark armour", Sx="the night sky over the Brahmaputra valley", W=NIGHT, L=MOON, G=G_MYST),
], search="Brahmaputra river night")
B("ఆకాశ మార్గంలో... తూర్పు దిక్కున ఉన్న ఆ నగరానికి చేరుకున్నాడు.",
  "Aakaasha maargamlo... thoorpu dhikkuna unna aa nagaraaniki cherukunnaadu.", 2,
  scene=MAP([(DEL, "ఇంద్రప్రస్థం", 1.0), (GUW, "ప్రాగ్జ్యోతిషం", 3.0)], [[75.5, 21.5], [94.0, 30.5]],
            [(DEL, GUW, 3.6)]),
  visual="map: Indraprastha to Pragjyotisha", search="Assam Brahmaputra")
B("నగరం బయట ఒక పెద్ద తోటలో... వెయ్యి అంతస్తుల బంగారు మేడ కనిపించింది!",
  "Nagaram bayata oka peddha thotalo... veyyi anthasthula bangaaru meda kanipinchindhi!", 2, [
    S("a fantastically tall golden palace rising into the clouds in a moonlit garden", "the thousand-storeyed "
      "mansion", "golden balconies stacked to the sky, lamps in every window, fountains", "low wide angle, "
      "20 mm lens", W=NIGHT, L=MOON, G=G_EPIC, label="1000 అంతస్తులు"),
])
B("అక్కడ ఉండేది ముర కూతురు... కామకటంకట అనే రాకుమారి.",
  "Akkada undedhi Mura koothuru... Kaamakatankata ane raakumaari.", 2, [
    S("the princess Kamakatankata seated on a jewelled golden swing, proud and dangerous", "the princess who killed her "
      "suitors", "a sword resting by the swing, parrots on a golden chain", "medium shot, 50 mm lens",
      P=KAMA, L=LAMP, G=G_MYST),
])
B("ఆమె పెట్టిన షరతు భయంకరమైనది. ఓడిపోయిన ప్రేమికుడు ప్రాణాలు వదలాల్సిందే.",
  "Aame pettina sharathu bhayankaramainadhi. Odipoyina premikudu praanaalu vadhalaalsindhe.", 2,
  scene=DOC("The Birth of Barbarika (Chapter 60)", SKP, "THE DEADLY CONDITION",
            ["6. O mighty-armed one, what have you to do with the daughter of Muru? O lover, crores of lovers "
             "have been killed by her previously."],
            "crores of lovers have been killed by her previously"),
  visual="document: Skanda Purana ch. 60, the princess's condition", search="Assam palace painting")
B("ఇప్పటికే కోట్ల మంది ప్రేమికులు చనిపోయారని... ఆమె చెలికత్తె హెచ్చరించింది.",
  "Ippatike kotla mandhi premikulu chanipoyaarani... aame chelikatthe heccharinchindhi.", 2, [
    S("a nervous maid-servant at the palace gate warning a giant guest", "the warning", "her raised hand, "
      "lamps, the golden gate", "medium shot, 50 mm lens", P="a young maid in a green silk saree and the "
      "towering @ghatotkacha", W=NIGHT, L=LAMP, G=G_MYST),
])
B("ఘటోత్కచుడు నవ్వుతూ లోపలికి వెళ్ళాడు... సింహం గుహలోకి వెళ్ళినట్టు!",
  "Ghatothkachudu navvuthoo lopaliki vellaadu... simham guhaloki vellinattu!", 2, [
    S("@ghatotkacha striding through a grand golden doorway, laughing", "fearless", "the doors swinging open, "
      "lamps flaring, shadows", "low angle from inside, 24 mm lens", P="@ghatotkacha alone", W=STILL, L=LAMP,
      G=G_EPIC),
])
B("ఆమె అంది... ఒక కథ చెప్పు. నన్ను సందేహంలో పడేస్తే నీదాన్ని అవుతాను.",
  "Aame andhi... oka katha cheppu. Nannu sandhehamlo padesthe needhaanni avuthaanu.", 2, [
    S("the princess Kamakatankata on her swing raising one finger in challenge", "the challenge", "the swing's golden "
      "chain, silk curtains, an hourglass of sand", "medium close shot, 85 mm lens", P=KAMA,
      W=STILL, L=LAMP, G=G_MYST),
])
B("ఘటోత్కచుడు కృష్ణుడిని తలుచుకుని... ఒక చిక్కు ప్రశ్న ఉన్న కథ చెప్పాడు.",
  "Ghatothkachudu Krishnudini thaluchukuni... oka chikku prashna unna katha cheppaadu.", 2, [
    S("@ghatotkacha sitting cross-legged telling a story, his hands shaping the tale", "the riddle story",
      "lamp smoke forming faint shapes in the air", "medium shot, 50 mm lens", P="@ghatotkacha alone",
      W=STILL, L=LAMP, G=G_WARM),
])
B("ఆమె ఎంత ఆలోచించినా... ఆ ప్రశ్నకు జవాబు దొరకలేదు!",
  "Aame entha aalochinchinaa... aa prashnaku javaabu dhorakaledhu!", 2, [
    S("the princess Kamakatankata frozen in thought, eyes wide, one hand at her lips", "defeated by a question",
      "the swing still, a parrot tilting its head", "close-up, 85 mm lens", P=KAMA,
      W=STILL, L=LAMP, G=G_MYST, label="ఓటమి?"),
])
B("కోపంతో మాయ ప్రయోగించింది. కోట్ల రాక్షసులు, సింహాలు, పులులు బయటకు దూకాయి!",
  "Kopamtho maaya prayoginchindhi. Kotla raakshasulu, simhaalu, pululu bayataku dhookaayi!", 2, [
    S("a swarm of magical lions, tigers, boars and shadow demons bursting out of a golden chain", "the magic attack",
      "glowing chain links, roaring beasts mid-leap, sparks", "wide low angle, 24 mm lens",
      P="@ghatotkacha standing calm in the middle", W=STILL, L=DRAMA, G=G_RED, v=(
          "a princess strikes the golden chain of her swing.",
          "lions, tigers, boars and shadowy demons burst out of the glowing chain and leap forward.",
          "the giant guest in the centre laughs as they rush at him.",
          "fast push in, slight shake",
          "magical beasts made of shadow and light; the giant's face stays the same",
          "roars, a metallic clang, a deep whoosh")),
])
B("ఘటోత్కచుడు వేళ్ళు రాపాడించాడు... రెట్టింపు రాక్షసులు వచ్చి అన్నిటినీ మింగేశారు.",
  "Ghatothkachudu vellu raapaadinchaadu... rettimpu raakshasulu vacchi annitinee mingeshaaru.", 2, [
    S("@ghatotkacha snapping his fingers as a wave of giant shadow warriors swallows the beasts", "magic beats magic",
      "swirling dark smoke, glowing eyes, the hall shaking", "wide shot, 24 mm lens", P="@ghatotkacha alone",
      W=STILL, L=DRAMA, G=G_RED),
])
B("కత్తి తీయబోయిన ఆమెను... జుట్టు పట్టి నేల మీద పడేశాడు.",
  "Katthi theeyaboyina aamenu... juttu patti nela meedha padeshaadu.", 2, [
    S("a fallen jewelled sword spinning on a golden floor", "the duel ends", "the sword, scattered pearls, the "
      "empty swing swaying", "low close shot, 35 mm lens", P=NOBODY, W=STILL, L=DRAMA, G=G_RED),
])
B("ప్రశ్నలో, మాయలో, బలంలో... మూడు విధాలా ఓడిపోయానని ఆమె ఒప్పుకుంది.",
  "Prashnalo, maayalo, balamlo... moodu vidhaalaa odipoyaanani aame oppukundhi.", 2,
  scene=CHECK("మూడు విధాలా ఓటమి", [("ప్రశ్నలో", False, 0.6), ("మాయలో", False, 1.5), ("బలంలో", False, 2.4)]),
  visual="checklist: defeated by question, magic and strength", search="Assam palace painting")
B("ఘటోత్కచుడు అన్నాడు... రహస్య పెళ్లి వద్దు. పెద్దల అనుమతితోనే చేసుకుందాం.",
  "Ghatothkachudu annaadu... rahasya pelli vaddhu. Peddhala anumathitho ne chesukundhaam.", 2, [
    S("@ghatotkacha offering his hand to help the princess up", "a gentle turn", "lamp light, the golden hall "
      "calm again", "medium shot, 50 mm lens", P="@ghatotkacha and the princess Kamakatankata", W=STILL, L=LAMP,
      G=G_WARM),
])
B("మా వంశ ఆచారం ప్రకారం... భార్యే భర్తను మోసుకెళ్ళాలి అన్నాడు!",
  "Maa vamsha aachaaram prakaaram... bhaarye bharthanu mosukellaali annaadu!", 2, [
    S("the princess Kamakatankata laughing in surprise, hands on hips", "an unexpected custom", "the swing behind her, "
      "parrots flying up", "medium close shot, 50 mm lens", P=KAMA, W=STILL, L=GOLD,
      G=G_WARM),
])
B("ఆమె అతన్ని వీపు మీద మోసుకుని... ఇంద్రప్రస్థానికి ఎగిరి వచ్చింది!",
  "Aame athanni veepu meedha mosukuni... Indhraprasthaaniki egiri vacchindhi!", 2, [
    S("a princess flying through golden clouds carrying a giant on her back, a train of attendants behind",
      "the flight to Indraprastha", "silk scarves streaming, treasure chests carried by attendants, rivers below",
      "wide aerial shot, 24 mm lens", P="the princess Kamakatankata carrying @ghatotkacha", Sx="the sky over the Gangetic "
      "plain", W=CLEAR, L=GOLD, G=G_EPIC, v=(
          "a princess rises from a golden palace with a giant warrior on her back.",
          "she flies through golden clouds, attendants carrying treasure behind her.",
          "the walls of a great city appear below as she descends.",
          "tracking shot alongside, then tilt down",
          "realistic cloth and hair in the wind; faces stay the same",
          "wind, a soft choir, temple bells far below")),
], search="Indraprastha painting")
B("కృష్ణుడు, పాండవుల సమక్షంలో... శుభ ముహూర్తాన వాళ్ళ పెళ్లి జరిగింది.",
  "Krishnudu, Paandavula samakshamlo... shubha muhoorthaana vaalla pelli jarigindhi.", 2, [
    S("an ancient royal wedding: a sacred fire, garlands, a giant groom and a princess bride", "the wedding",
      "marigolds, a decorated canopy, gifts of gold", "wide shot, 35 mm lens", P="@ghatotkacha, "
      "the princess Kamakatankata and royal guests in silk", Sx="the royal palace of Indraprastha", W=STILL, L=GOLD,
      G=G_WARM),
    P("Indian wedding miniature painting", "pan_left"),
])
B("కొంత కాలానికి వాళ్ళకు ఒక కొడుకు పుట్టాడు... ఉదయించే సూర్యుడిలాంటి కాంతితో.",
  "Kontha kaalaaniki vaallaku oka koduku puttaadu... udhayinche sooryudilaanti kaanthitho.", 2, [
    S("a newborn glowing like the rising sun in a forest palace", "the birth", "golden light pouring out, the "
      "parents amazed", "wide shot, 35 mm lens", P="@ghatotkacha and the princess Kamakatankata", Sx="a wooden forest "
      "palace in the woods of Hidimba", W=STILL, L=DIVINE, G=G_EPIC),
])
B("పుట్టిన వెంటనే పెరిగిపోయాడు! ఒక్క క్షణంలో యువకుడు అయిపోయాడు!",
  "Puttina ventane perigipoyaadu! Okka kshanamlo yuvakudu ayipoyaadu!", 2, [
    S(f"{BAR} as a young man rising to his full height in a burst of light", "grown in a moment",
      "light rings, leaves blown outward", "low angle, 24 mm lens", P=BAR, Sx="a wooden forest palace",
      W=STILL, L=DIVINE, G=G_EPIC, label="క్షణంలో యువకుడు"),
])
B("నీలి మేఘం రంగు, కుండ లాంటి ముఖం, పైకి నిక్కబొడుచుకున్న జుట్టు.",
  "Neeli megham rangu, kunda laanti mukham, paiki nikkabodachukunna juttu.", 2, [
    S(f"close portrait of {BAR}", "the strange new warrior", "wild upright hair, a broad round face, dark "
      "blue-grey skin, gold earrings", "close-up, 85 mm lens", P=BAR, Sx="a wooden forest palace", W=STILL,
      L=GOLD, G=G_EPIC),
])
B("బర్బరుల లాంటి జుట్టు ఉంది కాబట్టి... నీ పేరు బర్బరీకుడు అన్నాడు ఘటోత్కచుడు.",
  "Barbarula laanti juttu undhi kaabatti... nee peru Barbareekudu annaadu Ghatothkachudu.", 2,
  scene=DOC("The Birth of Barbarika (Chapter 60)", SKP, "HOW HE GOT HIS NAME",
            ["63-66. As soon as he was born, he increased in size. In a moment he became a young man.",
             "67-68. Since you have the hair like that of a Barbara, you will be named Barbarika, O mighty-armed "
             "one."],
            "Since you have the hair like that of a Barbara, you will be named Barbarika"),
  visual="document: Skanda Purana ch. 60, the naming", search="Skanda Purana")
B("బర్బరులు అంటే అప్పట్లో ఒక విదేశీ తెగ అని అనువాదకుడు వివరించాడు.",
  "Barbarulu ante appatlo oka videshee thega ani anuvaadhakudu vivarinchaadu.", 2, [
    S("a scholar's hand underlining a footnote in an old book by lamplight", "the meaning of the name",
      "pencil, the margin note, a magnifying glass", "macro shot, 85 mm lens", P="a scholar's hand only",
      Sx=TEXT, W=STILL, L=LAMP, G=G_WARM, avoid=AVOID + ", readable text"),
])

# ================================================================ 3 THE GODDESSES' BOON
CUR.update(S=DWARKA, W=CLEAR, L=SUN, G=G_EPIC, P=KINGS)
B("తర్వాత తండ్రీ కొడుకులు... ఆకాశ మార్గంలో ద్వారకకు బయలుదేరారు.",
  "Tharvaatha thandree kodukulu... aakaasha maargamlo Dhwaarakaku bayaludheraaru.", 3, [
    S("two giant warriors flying over the sea towards a shining white city", "to Dvaraka", "waves, sea birds, the "
      "gold-topped towers ahead", "wide aerial shot, 24 mm lens", P="@ghatotkacha and @barbarika", W=CLEAR,
      L=GOLD),
    P("Dwarkadhish temple Dwarka", "pan_right"),
], search="Dwarka temple")
B("ఇద్దరు రాక్షసులు వస్తున్నారని... ద్వారక సైనికులు బాణాలు ఎక్కుపెట్టారు!",
  "Iddharu raakshasulu vasthunnaarani... Dhwaaraka sainikulu baanaalu ekkupettaaru!", 3,
  scene=MAP([(DEL, "ఇంద్రప్రస్థం", 1.0), (DVK, "ద్వారక", 2.5)], [[67.5, 20.5], [79.5, 30.0]],
            [(DEL, DVK, 3.2)]),
  visual="map: Dvaraka on the Gujarat coast", search="Dwarka Gujarat")
B("నేను భీముడి కొడుకు ఘటోత్కచుడిని అని అరిచాక... కృష్ణుడి సభలోకి పిలిచారు.",
  "Nenu Bheemudi koduku Ghatothkachudini ani arichaaka... Krishnudi sabhaloki pilichaaru.", 3, [
    S("@ghatotkacha raising his huge arm and shouting from the sky to soldiers below", "the announcement",
      "archers lowering their bows, the white walls of Dvaraka", "low angle, 24 mm lens", W=CLEAR, L=SUN),
])
B("బర్బరీకుడు కృష్ణుడిని ఒకే ప్రశ్న అడిగాడు... మనిషికి మేలు దేని వల్ల జరుగుతుంది?",
  "Barbareekudu Krishnudini oke prashna adigaadu... manishiki melu dheni valla jaruguthundhi?", 3, [
    S(f"{BAR} bowing with folded hands in a grand pillared assembly hall", "the question", "Yadava elders on "
      "carved seats, a divine figure on a throne in soft focus", "medium wide shot, 35 mm lens", L=SUN),
], search="Krishna court painting")
B("కృష్ణుడు చెప్పాడు... నువ్వు క్షత్రియ వంశంలో పుట్టావు. ముందు సాటిలేని శక్తి సంపాదించు.",
  "Krishnudu cheppaadu... nuvvu kshathriya vamshamlo puttaavu. Mundhu saatileni shakthi sampaadhinchu.", 3, [
    P("Krishna miniature painting"),
    S("a divine blue-skinned figure in yellow silk on a throne, raising one hand in blessing", "the advice",
      "peacock feather, gold, the sea glinting through pillars", "medium shot from below, 50 mm lens",
      P="a divine figure, serene face, peacock feather crown", L=GOLD, motion="zoom_out"),
])
B("చెడ్డవాళ్ళను శిక్షించు, మంచివాళ్ళను కాపాడు. ఆ శక్తి దేవతల అనుగ్రహంతోనే వస్తుంది.",
  "Cheddavaallanu shikshinchu, manchivaallanu kaapaadu. Aa shakthi dhevathala anugrahamtho ne vasthundhi.", 3, [
    P("Durga painting Cleveland Museum of Art"),
], search="Durga painting museum")
B("మహీ నది సముద్రంలో కలిసే చోట... గుప్తక్షేత్రంలో తపస్సు చేయమన్నాడు.",
  "Mahee nadhi samudhramlo kalise chota... Gupthakshethramlo thapassu cheyamannaadu.", 3,
  scene=MAP([(DVK, "ద్వారక", 1.0), (KHAM, "మహీ సాగర సంగమం", 2.6)], [[67.8, 20.6], [74.5, 24.0]],
            [(DVK, KHAM, 3.2)]),
  visual="map: Dvaraka to the Mahi river mouth near Khambhat", search="Mahi river Gujarat")
B("ఆ నది కలిసేది ఈ రోజు గుజరాత్‌లోని ఖంభాత్ సింధుశాఖలో అని తగారే రాశాడు.",
  "Aa nadhi kalisedhi ee roju Gujarat loni Khambhat sindhushaakhalo ani Tagare raasaadu.", 3, [
    P("Gulf of Khambhat"),
    P("Mahi river estuary", "pan_left"),
], search="Gulf of Khambhat")
B("బర్బరీకుడి మంచి మనసు చూసి... కృష్ణుడు అతనికి సుహృదయుడు అనే రెండో పేరు పెట్టాడు.",
  "Barbareekudi manchi manasu choosi... Krishnudu athaniki Suhrudhayudu ane rendo peru pettaadu.", 3, [
    S(f"{BAR} receiving a blessing, a hand on his head", "a second name", "light falling between pillars",
      "medium close shot, 50 mm lens", P=f"{BAR} and a divine hand only", L=GOLD, label="సుహృదయుడు"),
])
CUR.update(S=SHRINE, W=CLEAR, L=DAWN, G=G_WARM, P=BAR)
B("గుప్తక్షేత్రంలో మూడేళ్ళు... రోజుకు మూడుసార్లు దేవతలను పూజించాడు.",
  "Gupthakshethramlo moodellu... rojuku moodusaarlu dhevathalanu poojinchaadu.", 3, [
    S(f"{BAR} offering flowers and a lamp at a small goddess shrine by the sea", "years of devotion",
      "incense smoke, flowers, the sea at dawn", "medium wide shot, 35 mm lens"),
], callout="3 ఏళ్ళు", callout_sub="రోజుకు మూడుసార్లు పూజ")
B("చివరికి దేవతలు ప్రత్యక్షమై... మూడు లోకాల్లో ఎవరికీ లేని అరుదైన శక్తి ఇచ్చారు!",
  "Chivariki dhevathalu prathyakshamai... moodu lokaallo evarikee leni arudhaina shakthi icchaaru!", 3, [
    S(f"{BAR} kneeling as radiant goddesses appear in a ring of light above the shrine", "the boon",
      "beams of golden light, flower petals falling, the sea glowing", "low wide angle, 24 mm lens",
      P=f"{BAR} and {GODDESSES}", L=DIVINE, G=G_EPIC, label="అరుదైన శక్తి", v=(
          "a warrior kneels at a small seaside shrine at dawn.",
          "a ring of golden light opens in the sky and radiant goddesses appear inside it.",
          "light pours down onto the warrior as petals fall around him.",
          "slow crane up and tilt",
          "divine light and petals; the warrior's face stays the same",
          "a rising choir, bells, the sea"), frm="still"),
], reveal=True, search="goddess painting museum")
B("తర్వాత మగధ నుంచి విజయుడు అనే బ్రాహ్మణుడు అక్కడికి వచ్చాడు.",
  "Tharvaatha Magadha nunchi Vijayudu ane braahmanudu akkadiki vacchaadu.", 3, [
    S("a lean travelling Brahmin scholar arriving at the seaside shrine on foot", "a new arrival",
      "a staff, a bundle of manuscripts, dust on his feet", "wide shot, 35 mm lens",
      P="a Brahmin in his 40s: white dhoti, sacred thread, tuft of hair, sandal-paste tilak", L=GOLD),
])
B("అతని పూజకు ఆటంకాలు రాకుండా... రాత్రంతా బర్బరీకుడు కాపలా కాశాడు.",
  "Athani poojaku aatankaalu raakundaa... raathranthaa Barbareekudu kaapalaa kaashaadu.", 3, [
    S(f"{BAR} standing guard with a bow at night beside a fire ritual", "the night watch", "a square fire pit, "
      "pegs and threads around it, a Brahmin chanting", "wide shot, 35 mm lens", W=NIGHT, L="firelight",
      G=G_MYST),
])
B("పాతాళంలో తొమ్మిది కోట్ల అనుచరులున్న పలాసి అనే రాక్షసుడిని... క్షణంలో చంపాడట.",
  "Paathaalamlo thommidhi kotla anucharulunna Palaasi ane raakshasudini... kshanamlo champaadata.", 3, [
    S(f"{BAR} fighting a shadowy demon army in a glowing underground cavern", "the underworld battle",
      "lava light, falling rocks, a demon king in dark armour", "wide low angle, 24 mm lens",
      Sx="a vast underground cavern of the netherworld lit by glowing rivers", W=STILL, L=DRAMA, G=G_RED),
])
B("అక్కడి నాగకన్యలు పెళ్లి చేసుకోమంటే... జీవితాంతం బ్రహ్మచర్య వ్రతం నాది అని తిరిగొచ్చాడు.",
  "Akkadi naagakanyalu pelli chesukomante... jeevithaantham brahmacharya vratham naadhi ani thirigocchaadu.", 3, [
    S(f"{BAR} bowing politely and turning away from a group of jewelled serpent maidens", "the vow",
      "glowing jewels, a Shiva linga in the cavern", "medium wide shot, 35 mm lens",
      P=f"{BAR} and graceful serpent maidens in jewelled silk with hooded crowns",
      Sx="an underground palace of the serpent world", W=STILL, L=LAMP, G=G_MYST),
])
B("విజయుడు సంతోషంతో ఒక కానుక ఇచ్చాడు... కుంకుమ రంగులో మెరిసే హోమ భస్మం.",
  "Vijayudu santhoshamtho oka kaanuka icchaadu... kunkuma rangulo merise homa bhasmam.", 3,
  scene=DOC("Vijaya's Accomplishment of Siddhi (Chapter 63)", SKP, "THE SAFFRON ASH",
            ["73-77. Take the sacred ash from the Homa. It has the lustre of saffron.",
             "If you discharge it at the outset, it will cause the death of your enemies. It will destroy their "
             "bodies."],
            "It has the lustre of saffron."),
  visual="document: Skanda Purana ch. 63, the saffron ash", search="Skanda Purana")
B("యుద్ధం మొదట్లో దీన్ని వదిలితే... శత్రువుల శరీరాలు నాశనం అవుతాయి అన్నాడు.",
  "Yuddham modhatlo dheenni vadhilithe... shathruvula shareeraalu naasham avuthaayi annaadu.", 3, [
    S("a small brass bowl of glowing saffron-red ash held in two hands", "the deadly gift", "red ash sparkling, "
      "smoke from the fire pit", "macro shot, 85 mm lens", P="two hands only", W=STILL, L="firelight",
      G=G_RED, label="మాయ భస్మం"),
])
B("బర్బరీకుడు అన్నాడు... ప్రతిఫలం ఆశించకుండా సాయం చేసేవాడే మంచివాడు. ఇది నాకు వద్దు.",
  "Barbareekudu annaadu... prathiphalam aashinchakundaa saayam chesevaade manchivaadu. Idhi naaku vaddhu.", 3, [
    S(f"{BAR} gently pushing back the bowl of ash with an open palm", "refusing the reward",
      "the Brahmin's surprised face in soft focus", "medium close shot, 50 mm lens", L=DAWN),
])
B("కానీ దేవతలు అన్నారు... ఇది కౌరవులకు దొరికితే పాండవులకు ప్రమాదం. తీసుకో!",
  "Kaani dhevathalu annaaru... idhi Kauravulaku dhorikithe Paandavulaku pramaadham. Theesuko!", 3, [
    S("voices of the gods: golden light breaking through clouds over the shrine", "the gods insist",
      "rays, flower petals, the bowl of ash glowing below", "wide shot, 24 mm lens", P=NOBODY, L=DIVINE),
])
B("అలా ఆ భస్మం బర్బరీకుడి చేతికి వచ్చింది. గుర్తుపెట్టుకోండి... ఇదే కథను మలుపు తిప్పుతుంది.",
  "Alaa aa bhasmam Barbareekudi chethiki vacchindhi. Gurthupettukondi... idhe kathanu malupu thipputhundhi.", 3, [
    S(f"{BAR} filling a quiver with glowing red ash", "remember this", "the quiver, ash spilling like embers",
      "close-up, 85 mm lens", W=STILL, L=MOON, G=G_MYST),
])

# ================================================================ 4 A FIGHT WITH HIS GRANDFATHER
CUR.update(S=TANK, W=CLEAR, L=SUN, G=G_WARM, P=PANDAVAS)
B("కానీ ఇప్పుడు ఎవరూ ఊహించని మలుపు... తాతా మనవళ్ళ మధ్య యుద్ధం!",
  "Kaani ippudu evaroo oohinchani malupu... thaathaa manavalla madhya yuddham!", 4, [
    S("two giant shadows facing each other across a stone water tank", "grandfather versus grandson",
      "rippling water, long shadows on the steps", "wide shot, 24 mm lens", P="two huge figures in silhouette",
      L=DRAMA, G=G_RED, label="తాత vs మనవడు"),
])
B("జూదంలో ఓడిపోయిన పాండవులు... తీర్థయాత్రలో ఆ గుప్తక్షేత్రానికి వచ్చారు.",
  "Joodhamlo odipoyina Paandavulu... theerthayaathralo aa Gupthakshethraaniki vacchaaru.", 4, [
    S("five weary pilgrims and a woman in red walking towards a seaside shrine", "the Pandavas arrive",
      "dusty road, walking staffs, the shrine ahead", "wide shot, 24 mm lens", L=GOLD),
    P("Pandavas painting", "pan_left"),
], search="Pandavas painting")
B("పుట్టినప్పటి నుంచి వాళ్ళు ఒకరినొకరు చూడలేదు. బర్బరీకుడికి వాళ్ళెవరో తెలియదు.",
  "Puttinappati nunchi vaallu okarinokaru choodaledhu. Barbareekudiki vaallevaro theliyadhu.", 4, [
    S(f"{BAR} watching the strangers from the shrine steps", "strangers to each other",
      "a lamp in his hand, the pilgrims below", "medium shot, 50 mm lens", P=BAR, L=GOLD),
])
B("బాగా దాహం వేసిన భీముడు... దేవి పూజకు వాడే కుండంలోకి నేరుగా దిగాడు.",
  "Baagaa dhaaham vesina Bheemudu... dhevi poojaku vaade kundamloki neruga dhigaadu.", 4, [
    S("@bhima striding down the stone steps into a sacred water tank", "the mistake", "his mace left on the "
      "steps, water splashing", "medium wide shot, 35 mm lens", P="@bhima alone", L=SUN),
], search="Bhima sculpture")
B("అక్కడే నీళ్ళలో... ముఖం, కాళ్ళు, చేతులు కడుక్కోవడం మొదలుపెట్టాడు.",
  "Akkade neellalo... mukham, kaallu, chethulu kadukkovadam modhalupettaadu.", 4,
  scene=DOC("The greatness of Bhimesvara (Chapter 64)", SKP, "THE SACRED TANK",
            ["13. O vicious one with sinful resolve, what is this that you are doing? You are washing your face, "
             "hands and feet in the Kunda..."],
            "You are washing your face, hands and feet in the Kunda"),
  visual="document: Skanda Purana ch. 64, the quarrel at the kunda", search="stepwell Gujarat")
B("పైనుంచి బర్బరీకుడు అరిచాడు... ఈ నీళ్ళతో నేను దేవికి అభిషేకం చేస్తాను! బయటకు రా!",
  "Painunchi Barbareekudu arichaadu... ee neellatho nenu dhevi ki abhishekam chesthaanu! Bayataku raa!", 4, [
    S(f"{BAR} shouting angrily from the top of the steps, pointing down", "the warning", "the shrine behind, "
      "lamps, water below", "high angle, 35 mm lens", P=BAR, L=SUN, G=G_RED),
])
B("భీముడు వినలేదు. నీ అరుపులకు నా చెవులు మూసుకుపోయాయి... ఇక్కడే తాగుతా అన్నాడు.",
  "Bheemudu vinaledhu. Nee arupulaku naa chevulu moosukupoyaayi... ikkade thaaguthaa annaadu.", 4, [
    S("@bhima in the water laughing defiantly, cupping water in his hands", "defiance", "water dripping, "
      "the steps above", "low angle, 35 mm lens", P="@bhima alone", L=SUN),
])
B("బర్బరీకుడు ఒక ఇటుక తీసి... భీముడి తల మీదకు విసిరాడు!",
  "Barbareekudu oka ituka theesi... Bheemudi thala meedhaku visiraadu!", 4, [
    S("a brick flying through the air towards a giant warrior in a water tank", "the brick", "motion blur, "
      "water spray, the shrine steps", "dramatic low angle, 35 mm lens", P="@bhima ducking", L=DRAMA, G=G_RED),
])
B("అంతే... ఇద్దరు మహాబలుల మధ్య భయంకరమైన కుస్తీ మొదలైంది!",
  "Anthe... iddharu mahaabalula madhya bhayankaramaina kusthee modhalaindhi!", 4, [
    S("two giant warriors grappling on the stone steps of a water tank", "the duel", "dust, splashing water, "
      "cracked steps", "wide low angle, 24 mm lens", P=f"@bhima and {BAR} wrestling", L=DRAMA, G=G_RED),
    P("Bhima wrestling sculpture", "pan_right"),
])
B("పిడికిళ్ళు, మోకాళ్ళు, మడమలు... కొంతసేపటికే భీముడు అలసిపోయాడు.",
  "Pidikillu, mokaallu, madamalu... konthasepatike Bheemudu alasipoyaadu.", 4, [
    S("@bhima on one knee, exhausted and breathing hard", "the strongest Pandava tires", "sweat, dust, the "
      "younger giant standing over him", "medium shot, 50 mm lens", P=f"@bhima and {BAR}", L=DRAMA),
])
B("బర్బరీకుడు భీముడిని పైకెత్తి... సముద్రంలోకి విసిరేయడానికి తీసుకెళ్ళాడు!",
  "Barbareekudu Bheemudini paikeththi... samudhramloki visireyadaaniki theesukellaadu!", 4, [
    S(f"{BAR} carrying @bhima over his head towards stormy waves", "about to throw him into the sea",
      "crashing surf, wind, wet sand", "wide low angle, 24 mm lens", P=f"{BAR} and @bhima", Sx=SEA, W=STORM,
      L=DRAMA, G=G_RED, v=(
          "a giant young warrior lifts an exhausted giant high above his head.",
          "he strides across the wet sand towards crashing waves.",
          "he stops at the edge of the surf, arms raised, as lightning flashes.",
          "tracking shot from the side, then low angle",
          "realistic weight and wind; both faces stay the same",
          "crashing waves, thunder, heavy footsteps")),
], reveal=True, search="Gujarat sea storm")
B("అప్పుడు ఆకాశం నుంచి రుద్రుడి గొంతు వినిపించింది... ఆగు! అతను నీ తాత!",
  "Appudu aakaasham nunchi Rudhrudi gonthu vinipinchindhi... aagu! Athanu nee thaatha!", 4,
  scene=DOC("The greatness of Bhimesvara (Chapter 64)", SKP, "HE IS YOUR GRANDFATHER",
            ["43. O Barbarika of great strength, tiger among Raksasas, let go off this Bhima, your grandfather, "
             "the most excellent one among the descendants of Bharata."],
            "let go off this Bhima, your grandfather"),
  visual="document: Skanda Purana ch. 64, Rudra stops the fight", search="Shiva painting")
B("బర్బరీకుడు వెంటనే భీముడి కాళ్ళ మీద పడ్డాడు. తల బాదుకుంటూ ఏడ్చాడు.",
  "Barbareekudu ventane Bheemudi kaalla meedha paddaadu. Thala baadhukuntoo edchaadu.", 4, [
    S(f"{BAR} fallen at the feet of @bhima on the wet sand, weeping", "remorse", "waves around them, grey sky",
      "high angle, 35 mm lens", P=f"{BAR} and @bhima", Sx=SEA, W=STORM, L=MOON, G=G_MYST),
])
B("భీముడు అతన్ని కౌగిలించుకుని అన్నాడు... తప్పు నీది కాదు నాయనా.",
  "Bheemudu athanni kaugilinchukuni annaadu... thappu needhi kaadhu naayanaa.", 4, [
    S("@bhima embracing the weeping young giant", "forgiveness", "rain easing, light breaking through",
      "medium shot, 50 mm lens", P=f"@bhima and {BAR}", Sx=SEA, W=STORM, L=GOLD, G=G_WARM),
])
B("కానీ బర్బరీకుడు ఒప్పుకోలేదు. తాతను బాధపెట్టిన ఈ శరీరం నాకు వద్దు అన్నాడు.",
  "Kaani Barbareekudu oppukoledhu. Thaathanu baadhapettina ee shareeram naaku vaddhu annaadu.", 4, [
    S(f"{BAR} standing alone facing the sea, fists clenched", "a terrible decision", "wind in his hair, waves",
      "wide shot from behind, 24 mm lens", P=BAR, Sx=SEA, W=STORM, L=MOON, G=G_MYST),
])
B("సముద్రంలోకి దూకేశాడు! సముద్రమే వణికిపోయిందని పురాణం చెబుతుంది.",
  "Samudhramloki dhookeshaadu! Samudhrame vanikipoyindhani puraanam chebuthundhi.", 4, [
    S("a giant warrior leaping into a churning sea, a huge wave rising", "the leap", "spray, lightning, the sky "
      "torn open", "wide shot, 24 mm lens", P=BAR, Sx=SEA, W=STORM, L=DRAMA, G=G_MYST),
])
B("దేవతలు అతన్ని పట్టుకుని ఆపారు. తెలియక చేసిన పనికి పాపం లేదన్నారు.",
  "Dhevathalu athanni pattukuni aapaaru. Theliyaka chesina paniki paapam ledhannaaru.", 4, [
    S("radiant goddesses holding a young giant up above the waves", "saved", "golden light on the water, calm "
      "spreading", "wide shot, 24 mm lens", P=f"{GODDESSES} holding {BAR}", Sx=SEA, W=STORM, L=DIVINE),
])
B("ఆపై ఒక భయంకరమైన రహస్యం చెప్పారు... నీ మరణం త్వరలో కృష్ణుడి చేతిలో రాసి ఉంది!",
  "Aapai oka bhayankaramaina rahasyam cheppaaru... nee maranam thwaralo Krishnudi chethilo raasi undhi!", 4,
  scene=DOC("The greatness of Bhimesvara (Chapter 64)", SKP, "A DESTINY FORETOLD",
            ["It has been destined that your death will take place in a short while at the hands of Krsna, the "
             "son of Devaki."],
            "your death will take place in a short while at the hands of Krsna"),
  visual="document: Skanda Purana ch. 64, the prophecy", search="Krishna painting", reveal=True)
B("అది విన్న బర్బరీకుడు... నిరాశగానే వెనక్కి తిరిగి వచ్చాడు.",
  "Adhi vinna Barbareekudu... niraashagaane venakki thirigi vacchaadu.", 4, [
    S(f"{BAR} walking slowly back up the beach, head bowed", "dejected", "footprints in the sand, dusk",
      "wide shot, 24 mm lens", P=BAR, Sx=SEA, W=CLEAR, L="dusk, violet sky", G=G_MYST, motion="zoom_out"),
])
B("భీముడు విడిపించబడిన చోట... భీమేశ్వర లింగాన్ని ప్రతిష్ఠించాడని పురాణం చెబుతుంది.",
  "Bheemudu vidipinchabadina chota... Bheemeshwara lingaanni prathishtinchaadani puraanam chebuthundhi.", 4, [
    P("Shiva linga ancient temple Gujarat"),
    P("Shiva lingam stone sculpture museum", "zoom_out"),
], search="Shiva linga ancient")

# ================================================================ 5 THE WAR COUNCIL
CUR.update(S=COUNCIL, W=STILL, L=LAMP, G=G_EPIC, P=KINGS)
B("ఇప్పుడు అసలు క్లైమాక్స్. పదమూడేళ్ళ వనవాసం, అజ్ఞాతవాసం ముగిశాయి.",
  "Ippudu asalu climax. Padhamoodella vanavaasam, agnyaathavaasam mugishaayi.", 5, [
    S("an ancient Indian army camp at dusk with thousands of tents and fires", "the eve of war",
      "flags, war elephants, smoke rising", "aerial wide shot, 24 mm lens", P=SOLDIERS, Sx=FIELD, W=DUST,
      L="dusk, red sky"),
], search="Kurukshetra")
B("రెండు సైన్యాలు... కురుక్షేత్రంలో ఎదురెదురుగా నిలబడ్డాయి.",
  "Rendu sainyaalu... Kurukshethramlo edhuredhurugaa nilabaddaayi.", 5,
  scene=MAP([(KURU, "కురుక్షేత్రం", 1.2), (DEL, "ఇంద్రప్రస్థం", 2.6)], [[75.6, 28.0], [78.2, 30.8]],
            [(DEL, KURU, 3.2)]),
  visual="map: Kurukshetra and Indraprastha", search="Kurukshetra")
B("దుర్యోధనుడు తన వీరులను అడిగాడు... పాండవులను ఎన్ని రోజుల్లో చంపగలరు?",
  "Dhuryodhanudu thana veerulanu adigaadu... Paandavulanu enni rojullo champagalaru?", 5, [
    S("a proud ancient king in gold armour addressing his generals in a dark war tent", "the question",
      "old warriors with white beards, a teacher with a bow, maps of cloth", "medium wide shot, 35 mm lens",
      G=G_RED),
    P("Duryodhana painting", "pan_left"),
], search="Duryodhana painting")
B("స్కాంద పురాణం ప్రకారం... భీష్ముడు ఒక నెల అన్నాడు. ద్రోణుడు పదిహేను రోజులు.",
  "Skaandha Puraanam prakaaram... Bheeshmudu oka nela annaadu. Dhronudu padhihenu rojulu.", 5,
  scene=CHECK("స్కాంద పురాణం: ఎన్ని రోజులు?", [("భీష్ముడు: ఒక నెల", True, 0.8), ("ద్రోణుడు: 15 రోజులు", True, 1.8),
                                          ("అశ్వత్థామ: 10 రోజులు", True, 3.2), ("కర్ణుడు: 6 రోజులు", True, 4.4)]),
  visual="checklist: the Kaurava generals' boasts in the Skanda Purana", search="Bhishma painting")
B("అశ్వత్థామ పది రోజులు. కర్ణుడు ఆరు రోజులు చాలన్నాడు.",
  "Ashwatthaama padhi rojulu. Karnudu aaru rojulu chaalannaadu.", 5, [
    S("an ancient archer in black armour smirking, a famous warrior with golden earrings beside him",
      "the boasts", "lamp light on armour, bows on stands", "medium shot, 50 mm lens", G=G_RED),
])
B("ఆసక్తికరమైన విషయం... వ్యాసుడి మహాభారతంలో కూడా ఇలాంటి సభ ఉంది!",
  "Aasakthikaramaina vishayam... Vyaasudi Mahaabhaarathamlo kooda ilaanti sabha undhi!", 5, [
    P("Mahabharata manuscript illustration"),
], search="Mahabharata manuscript")
B("అక్కడ భీష్ముడు, ద్రోణుడు ఒక్కొక్కరు ఒక నెల అన్నారు. కృపుడు రెండు నెలలు.",
  "Akkada Bheeshmudu, Dhronudu okkokkaru oka nela annaaru. Krupudu rendu nelalu.", 5,
  scene=DOC("Udyoga Parva, Section CXCVI", GAN, "VYASA'S VERSION",
            ["...Kripa said that he could annihilate the foe in two month's time. Drona's son (Aswatthaman) "
             "pledged himself to annihilate the Pandava army in ten nights. Karna, however... pledged himself to "
             "achieve that feat in five days."],
            "pledged himself to annihilate the Pandava army in ten nights"),
  visual="document: Ganguli, Udyoga Parva CXCVI, the generals' boasts", search="Mahabharata manuscript")
B("అశ్వత్థామ పది రాత్రులు, కర్ణుడు ఐదు రోజులు. లెక్కలు కొంచెం మారాయి అంతే!",
  "Ashwatthaama padhi raathrulu, Karnudu aidhu rojulu. Lekkalu konchem maaraayi anthe!", 5, [
    S("two old palm-leaf pages side by side with small differences glowing", "the same scene, two texts",
      "lamp light, a magnifying glass", "top-down shot, 50 mm lens", P=NOBODY, Sx=TEXT, L=LAMP, G=G_MYST,
      avoid=AVOID + ", readable text"),
])
B("స్కాంద పురాణంలో... ధర్మరాజు తన వీరులనూ అదే ప్రశ్న అడిగాడు.",
  "Skaandha Puraanamlo... Dharmaraaju thana veerulanoo adhe prashna adigaadu.", 5, [
    S("a calm ancient king in white silk asking his generals in a council tent", "Yudhishthira's question",
      "kings on carved seats, a lamp between them", "medium wide shot, 35 mm lens"),
], search="Yudhishthira painting")
B("అర్జునుడు అన్నాడు... నేను ఒక్కడినే, ఒక్క రోజులో కౌరవులందరినీ చంపుతాను!",
  "Arjunudu annaadu... nenu okkadine, okka rojulo Kauravulandharinee champuthaanu!", 5, [
    S("a heroic archer rising with a great bow in a war council", "Arjuna's promise", "the bow Gandiva, kings "
      "nodding, lamp light", "low angle, 35 mm lens", G=G_EPIC),
    P("Arjuna painting", "zoom_out"),
], search="Arjuna painting")
B("కృష్ణుడు నవ్వి... అర్జునుడి మాట నిజమే అన్నాడు. శంఖాలు మోగాయి.",
  "Krishnudu navvi... Arjunudi maata nijame annaadu. Shankhaalu mogaayi.", 5, [
    S("warriors blowing conch shells and beating war drums in a camp", "celebration", "conches, kettle-drums, "
      "raised arms", "wide shot, 24 mm lens", L=GOLD),
], search="conch shell")
B("అప్పుడు రాజుల మధ్య కూర్చున్న బర్బరీకుడు లేచి... అందరినీ ఆపాడు.",
  "Appudu raajula madhya koorchunna Barbareekudu lechi... andharinee aapaadu.", 5, [
    S(f"{BAR} rising to his feet among the kings, one hand raised for silence", "the interruption",
      "drums stopping, faces turning", "medium shot, 50 mm lens", P=f"{BAR} among kings"),
])
B("ఒక్క రోజా? అది కాలం వృథా! నేను ఒక్క ముహూర్తంలో అందరినీ యముడి దగ్గరకు పంపుతాను!",
  "Okka rojaa? Adhi kaalam vruthaa! Nenu okka muhoorthamlo andharinee Yamudi dhaggaraku panputhaanu!", 5,
  scene={"type": "split", "split": {"left": {"search": "Arjuna painting", "label": "ఒక్క రోజు"},
                                    "right": {"search": "Khatu Shyam", "label": "ఒక్క ముహూర్తం"}}},
  visual="split: Arjuna's one day vs Barbarika's one muhurta", search="Arjuna painting", reveal=True,
  callout="ఒక్క ముహూర్తం", callout_sub="స్కాంద పురాణం, అధ్యాయం 66")
B("నేను నిలబడి ఉన్నంత సేపు... మీలో ఎవరూ ఆయుధం పట్టకూడదు అన్నాడు.",
  "Nenu nilabadi unnantha sepu... meelo evaroo aayudham pattakoodadhu annaadu.", 5, [
    S(f"{BAR} towering over the seated kings, bow and quivers on his back", "the condition",
      "kings lowering their swords, lamp light", "low angle, 24 mm lens", P=f"{BAR} among kings", G=G_RED),
])
B("అర్జునుడు సిగ్గుపడి... కృష్ణుడి వైపు ఓరగా చూశాడు.",
  "Arjunudu siggupadi... Krishnudi vaipu oragaa choosaadu.", 5, [
    S("an archer glancing sideways in embarrassment at a calm blue-skinned figure", "the side glance",
      "lamp light, the bow in his lap", "medium close shot, 85 mm lens", G=G_MYST),
])
B("కృష్ణుడు అడిగాడు... శివుడు కూడా గెలవలేని ఈ సైన్యాన్ని క్షణంలో ఎలా చంపుతావు?",
  "Krishnudu adigaadu... Shivudu kooda gelavaleni ee sainyaanni kshanamlo elaa champuthaavu?", 5, [
    S("a divine blue-skinned figure in yellow silk asking a question, one eyebrow raised", "the test",
      "peacock feather, a discus of light resting near his finger", "medium shot, 50 mm lens",
      P="a divine figure, serene face", G=G_MYST),
])
B("బర్బరీకుడు అన్నాడు... చూపిస్తాను, అందరూ చూడండి. విల్లు ఎక్కుపెట్టాడు.",
  "Barbareekudu annaadu... choopisthaanu, andharoo choodandi. Villu ekkupettaadu.", 5, [
    S(f"{BAR} stringing a giant bow and fitting an arrow outside the tent", "the demonstration",
      "kings crowding the tent entrance, the battlefield beyond", "low angle, 24 mm lens", Sx=FIELD, W=DUST,
      L=GOLD),
])
B("ఆ బాణం నిండా... కుంకుమ రంగు భస్మం! విజయుడు ఇచ్చిన అదే భస్మం!",
  "Aa baanam nindaa... kunkuma rangu bhasmam! Vijayudu icchina adhe bhasmam!", 5, [
    S("a hollow arrow packed with glowing saffron-red ash on a drawn bowstring", "the ash returns",
      "red embers drifting from the arrow, a tense hand", "extreme close-up, 100 mm macro lens",
      P=f"{BAR}'s hand only", Sx=FIELD, W=DUST, L=GOLD, G=G_RED, label="అదే భస్మం!"),
])
B("బాణం వదిలాడు. ఆ ఎర్రటి భస్మం రెండు సైన్యాల మీదా వర్షంలా కురిసింది.",
  "Baanam vadhilaadu. Aa errati bhasmam rendu sainyaala meedhaa varshamlaa kurisindhi.", 5, [
    S("an arrow bursting high over two armies and showering glowing red ash like rain", "the red rain",
      "red specks falling on helmets, flags and elephants", "wide high angle, 24 mm lens", P=SOLDIERS,
      Sx=FIELD, W=DUST, L=GOLD, G=G_RED, hero=True, v=(
          "a glowing arrow shoots high into the sky above two vast armies.",
          "it bursts and a shower of glowing red ash rains down over both armies.",
          "red specks settle on helmets and shoulders as warriors look up in fear.",
          "wide static, slight tilt down",
          "fine glowing ash drifting realistically in the wind",
          "a whoosh, a soft burst, murmurs of fear")),
])
B("అది ఎక్కడ పడిందో చూస్తే ఒళ్ళు జలదరిస్తుంది... ప్రతి వీరుడి మర్మస్థానం మీద!",
  "Adhi ekkada padindho choosthe ollu jaladharisthundhi... prathi veerudi marmasthaanam meedha!", 5, [
    S("a single glowing red mark on the neck of an armoured warrior", "the vital spot", "the red ash glowing "
      "like an ember, armour, no blood", "extreme close-up, 100 mm macro lens", P="an armoured warrior's neck "
      "and jaw only", Sx=FIELD, W=DUST, L=DRAMA, G=G_RED, label="మర్మస్థానం"),
], reveal=True)
B("భీష్ముడి జుట్టు మీద, కర్ణుడు ద్రోణుల మెడ మీద, దుర్యోధనుడి తొడ మీద పడింది.",
  "Bheeshmudi juttu meedha, Karnudu Dhronula meda meedha, Dhuryodhanudi thoda meedha padindhi.", 5,
  scene=CHECK("భస్మం పడిన చోట్లు", [("భీష్ముడు: జుట్టు", True, 0.6), ("కర్ణుడు, ద్రోణుడు: మెడ", True, 1.8),
                                ("దుర్యోధనుడు: తొడ", True, 3.2), ("కృష్ణుడు: అరికాలు", True, 5.5)]),
  visual="checklist: where the ash fell", search="Bhishma painting")
B("శల్యుడి ఛాతీ మీద, శిఖండి నడుము మీద... చివరికి కృష్ణుడి అరికాలి మీద కూడా!",
  "Shalyudi chhaathee meedha, Shikhandi nadumu meedha... chivariki Krishnudi arikaali meedha kooda!", 5, [
    S("a glowing red speck on the sole of a divine bare foot resting on a chariot floor", "even Krishna",
      "anklet, yellow silk hem, the red mark glowing", "extreme close-up, 100 mm macro lens",
      P="a divine figure's foot only", Sx=FIELD, W=DUST, L=DRAMA, G=G_RED),
])
B("కానీ పాండవుల మీద, కృపుడు, అశ్వత్థామల మీద... ఒక్క రేణువు కూడా పడలేదు!",
  "Kaani Paandavula meedha, Krupudu, Ashwatthaamala meedha... okka renuvu kooda padaledhu!", 5, [
    S("a few warriors standing untouched while red ash glows on everyone around them", "spared",
      "clean armour, a circle of clear ground", "wide shot, 35 mm lens", P=SOLDIERS, Sx=FIELD, W=DUST,
      L=GOLD, G=G_MYST),
])
B("ఆ భస్మం పడిన చోట్లే... మహాభారతంలో వాళ్ళ మర్మస్థానాలు అని అనువాదకుడు రాశాడు.",
  "Aa bhasmam padina chotle... Mahaabhaarathamlo vaalla marmasthaanaalu ani anuvaadhakudu raasaadu.", 5,
  scene=DOC("Krsna beheads Barbarika (Chapter 66), translator's note", SKP, "A PROPHECY IN ASH",
            ["40b-43. The red ash fell on the vulnerable spot of everyone. But the ash did not touch the Pandavas, "
             "Krpa and Asvatthama.",
             "Note: The actual vulnerable points mentioned in Mbh are enumerated here in a prophetic vein."],
            "The actual vulnerable points mentioned in Mbh are enumerated here in a prophetic vein."),
  visual="document: Skanda Purana ch. 66 and Tagare's note on the vulnerable points", search="Skanda Purana")
B("బర్బరీకుడు అన్నాడు... చూశారా? ఇప్పుడు దేవి ఇచ్చిన బాణాలతో అదే చోట కొడతాను.",
  "Barbareekudu annaadu... choosaaraa? Ippudu dhevi icchina baanaalatho adhe chota kodathaanu.", 5, [
    S(f"{BAR} reaching for a quiver of sharp arrows that glow faintly", "the final threat", "the battlefield "
      "behind, red specks glowing on distant armies", "medium low shot, 35 mm lens", Sx=FIELD, W=DUST, L=GOLD,
      G=G_RED),
])
B("ఆ మాట పూర్తి కాకముందే... కృష్ణుడు కోపంతో తన పదునైన చక్రాన్ని వదిలాడు!",
  "Aa maata poorthi kaakamundhe... Krishnudu kopamtho thana padhunaina chakraanni vadhilaadu!", 5, [
    S("a blazing golden discus spinning off a divine finger across a war tent", "the strike",
      "streaks of light, kings frozen mid-applause, lamps flickering, no gore", "low angle, 35 mm lens",
      W=STILL, L=DRAMA, G=G_RED, label="చక్రం!", hero=True, v=(
          "kings applaud in a war tent as a giant warrior speaks.",
          "a blazing golden discus leaves a divine finger and streaks across the tent.",
          "the light flashes white and the applause freezes; the warrior is hidden by the glare.",
          "fast whip pan following the discus",
          "light and motion only; no blood, no wound shown",
          "a rising metallic whine, a sharp ring, sudden silence")),
], reveal=True, search="Sudarshana chakra")
B("రాజులందరూ భయపడ్డారు. ఇదేంటి? బర్బరీకుడిని ఎందుకు చంపావు? అని అడిగారు.",
  "Raajulandharoo bhayapaddaaru. Idhenti? Barbareekudini endhuku champaavu? ani adigaaru.", 5, [
    S("shocked kings staring at a calm divine figure in a war tent", "why?", "wide eyes, open mouths, lamp "
      "light", "wide shot, 35 mm lens", G=G_MYST),
])
B("పాండవులు కన్నీళ్ళు పెట్టారు. ఘటోత్కచుడు... నా కొడుకా! అంటూ స్పృహ తప్పి పడిపోయాడు.",
  "Paandavulu kanneellu pettaaru. Ghatothkachudu... naa kodukaa! antoo spruha thappi padipoyaadu.", 5, [
    S("@ghatotkacha collapsing in grief, kings reaching to catch him", "a father's grief", "tears, a fallen "
      "lamp, dim light", "medium wide shot, 35 mm lens", P="@ghatotkacha and kings", W=STILL, L=LAMP, G=G_MYST),
])

# ================================================================ 6 WHAT THE HEAD SAW
CUR.update(S=HEAVEN, W=CLEAR, L=DIVINE, G=G_EPIC, P=NOBODY)
B("అప్పుడు పద్నాలుగు మంది దేవతలు ప్రత్యక్షమయ్యారు. చండిక అసలు రహస్యం చెప్పింది.",
  "Appudu padhnaalugu mandhi dhevathalu prathyakshamayyaaru. Chandika asalu rahasyam cheppindhi.", 6, [
    S("fourteen radiant goddesses appearing in a half circle inside a war tent", "the goddesses speak",
      "light filling the tent, kings bowing", "wide shot, 24 mm lens", P=GODDESSES, Sx=COUNCIL),
    P("Devi goddess painting museum", "zoom_out"),
], search="Devi painting")
B("పూర్వం భూదేవి భారం తగ్గించమని... దేవతలు మేరు పర్వతం మీద సమావేశమయ్యారు.",
  "Poorvam Bhoodhevi bhaaram thagginchamani... dhevathalu Meru parvatham meedha samaaveshamayyaaru.", 6, [
    S("the gods gathered on golden Mount Meru, a weeping Earth goddess before them", "long ago", "clouds, "
      "pillars of light, the Earth goddess in green", "wide shot, 24 mm lens", P="ancient Hindu gods in gold "
      "crowns and a goddess of the Earth in a green saree"),
])
B("విష్ణువు అవతారం ఎత్తుతానని ఒప్పుకున్నాడు. అప్పుడు సూర్యవర్చస్సు అనే యక్షుడు చేయి ఎత్తాడు.",
  "Vishnuvu avathaaram etthuthaanani oppukunnaadu. Appudu Sooryavarchassu ane yakshudu cheyi etthaadu.", 6, [
    S("a proud golden-skinned yaksha lord raising his hand in a celestial assembly", "the boaster",
      "his jewelled armour, gods turning to look", "medium shot, 50 mm lens", P="a yaksha lord: broad, "
      "golden skin, jewelled crown, many rings"),
], search="Yaksha sculpture museum")
B("నేను ఒక్కడినే వెళ్ళి వాళ్ళందరినీ చంపుతాను. మీరెవరూ పుట్టాల్సిన పనిలేదు అన్నాడు!",
  "Nenu okkadine velli vaallandharinee champuthaanu. Meerevaroo puttaalsina panilledhu annaadu!", 6,
  scene=DOC("Krsna beheads Barbarika (Chapter 66)", SKP, "THE YAKSHA'S BOAST",
            ["58-61. ...a Yaksa leader named Suryavarcas, lord of eighty-four crores, lifted his hand and spoke "
             "loudly...",
             "I alone shall incarnate and kill these people who become burden to the Earth."],
            "I alone shall incarnate and kill these people who become burden to the Earth."),
  visual="document: Skanda Purana ch. 66, Suryavarcas's boast", search="Yaksha sculpture")
B("బ్రహ్మకు కోపం వచ్చింది... పెద్దల సభలో బలాబలాలు చూడకుండా మాట్లాడావని శపించాడు.",
  "Brahmaku kopam vacchindhi... peddhala sabhalo balaabalaalu choodakundaa maatlaadaavani shapinchaadu.", 6, [
    S("a four-faced ancient creator god pointing angrily", "the curse", "lightning in the clouds, a lotus "
      "seat", "low angle, 35 mm lens", P="a four-faced elderly god with a white beard, gold crown, lotus seat",
      L=DRAMA, G=G_RED),
    P("Brahma sculpture museum", "zoom_out"),
], search="Brahma sculpture")
B("యుద్ధం మొదలయ్యే ముందే... కృష్ణుడి చేతిలో నీ శరీరం నాశనం అవుతుంది!",
  "Yuddham modhalayye mundhe... Krishnudi chethilo nee shareeram naasham avuthundhi!", 6, [
    S("a curse of red light striking a yaksha lord, his golden armour cracking", "the curse lands",
      "red lightning, clouds swirling", "medium wide shot, 35 mm lens", P="a yaksha lord: golden skin, "
      "jewelled crown", L=DRAMA, G=G_RED),
], reveal=True)
B("ఆ యక్షుడే బర్బరీకుడు! అవే గొప్పలు... మళ్ళీ పెద్దల సభలోనే చెప్పాడు!",
  "Aa yakshude Barbareekudu! Ave goppalu... malli peddhala sabhalone cheppaadu!", 6, [
    S("a golden yaksha's silhouette dissolving into the face of a young giant warrior", "the twist",
      "two faces overlapping in light", "close-up, 85 mm lens", P=f"a yaksha lord fading into {BAR}",
      Sx=COUNCIL, L=DIVINE, G=G_MYST, label="అతనే!"),
], reveal=True)
B("కృష్ణుడు అన్నాడు... బ్రహ్మ మాట అబద్ధం కాకూడదు. అందుకే నేను చంపాను.",
  "Krishnudu annaadu... Brahma maata abaddham kaakoodadhu. Andhuke nenu champaanu.", 6, [
    S("a calm divine figure in yellow silk speaking to the kings, hand on heart", "the answer",
      "lamp light, the goddesses glowing behind", "medium shot, 50 mm lens", P="a divine figure, serene face",
      Sx=COUNCIL, L=LAMP),
])
B("కానీ పూర్వం విష్ణువు ఒక వరం కూడా ఇచ్చాడు... ప్రజలు నీ తలనే పూజిస్తారు!",
  "Kaani poorvam Vishnuvu oka varam kooda icchaadu... prajalu nee thalane poojisthaaru!", 6, [
    S("Vishnu on a celestial throne raising a hand in blessing", "the boon", "conch, discus, lotus, golden "
      "light", "low angle, 35 mm lens", P="a four-armed blue-skinned god with a crown"),
    P("Vishnu sculpture Metropolitan Museum", "zoom_out"),
], search="Vishnu sculpture Met Museum")
B("చండిక ఆ తలపై అమృతం చల్లింది. రాహువు తలలా అది చావు లేనిదైంది.",
  "Chandika aa thalapai amrutham challindhi. Raahuvu thalalaa adhi chaavu lenidhaindhi.", 6,
  scene=DOC("Krsna beheads Barbarika (Chapter 66)", SKP, "THE HEAD THAT LIVED",
            ["73. ...goddess Candika sprinkled the head of the devotee (i.e. Barbarika) with nectar immediately "
             "and made it unageing and immortal.",
             "74. It was immortal like the head of Rahu. Then that head bowed down to them and said: \"I wish to "
             "see the battle. Let it be permitted.\""],
            "I wish to see the battle. Let it be permitted."),
  visual="document: Skanda Purana ch. 66, the immortal head", search="Skanda Purana")
B("ఆ తల నమస్కరించి అడిగింది... నాకు యుద్ధం చూడాలని ఉంది.",
  "Aa thala namaskarinchi adigindhi... naaku yuddham choodaalani undhi.", 6, [
    S("a glowing giant warrior's head with calm open eyes, resting on a cushion of light", "the wish",
      "soft golden mist, no wound shown, peaceful face", "close-up, 85 mm lens", P=f"the head of {BAR}, calm",
      Sx=COUNCIL, L=DIVINE, G=G_WARM),
])
B("కృష్ణుడు ఆ తలను... కొండ శిఖరం మీదకు ఎక్కి యుద్ధం చూడమన్నాడు.",
  "Krishnudu aa thalanu... konda shikharam meedhaku ekki yuddham choodamannaadu.", 6, [
    S("a giant warrior's head resting on a rocky peak above a vast battlefield at dawn", "watching from the peak",
      "armies clashing far below, dust clouds, banners", "wide shot from behind the head, 24 mm lens",
      P=f"the head of {BAR}, calm, no wound shown", Sx=PEAK, W=DUST, L=DAWN, G=G_EPIC, v=(
          "a calm giant head rests on a rocky peak at dawn, eyes closed.",
          "the eyes open as far below two vast armies charge into each other.",
          "dust rises over the battlefield and the head watches without blinking.",
          "slow push past the head towards the battlefield",
          "the head stays still and calm; only dust, banners and armies move",
          "wind, distant war drums, a low choir"), frm="still"),
], search="Kurukshetra")
B("పద్దెనిమిది రోజుల యుద్ధం జరిగింది. చివరికి దుర్యోధనుడు కూడా పడిపోయాడు.",
  "Paddhenimidhi rojula yuddham jarigindhi. Chivariki Dhuryodhanudu kooda padipoyaadu.", 6, [
    S("a battlefield at sunset after the war, broken chariots and fallen banners", "the end of the war",
      "smoke, crows, a broken mace, no bodies shown", "wide shot, 24 mm lens", P=NOBODY, Sx=FIELD, W=DUST,
      L="sunset, red sky", G=G_MYST),
    P("Kurukshetra war painting", "pan_left"),
], callout="18 రోజులు", callout_sub="కురుక్షేత్ర యుద్ధం")
B("అప్పుడు భీముడు గర్వంగా అన్నాడు... కౌరవులను చంపింది నేనే, కృష్ణుడు కాదు!",
  "Appudu Bheemudu garvamgaa annaadu... Kauravulanu champindhi nene, Krishnudu kaadhu!", 6, [
    S("@bhima standing on the battlefield, chest out, mace on his shoulder", "the boast", "smoke, other "
      "princes behind him", "low angle, 35 mm lens", P="@bhima and princes", Sx=FIELD, W=DUST,
      L="sunset, red sky", G=G_RED),
])
B("అర్జునుడు అన్నాడు... యుద్ధంలో ఎప్పుడూ ముందు ఎవరో ఒకరు శత్రువులను చంపడం చూశాను.",
  "Arjunudu annaadu... yuddhamlo eppudoo mundhu evaro okaru shathruvulanu champadam choosaanu.", 6, [
    S("a ghostly radiant figure moving ahead of a chariot in battle smoke", "the mystery fighter",
      "light trails, smoke, the figure's face hidden", "wide shot, 35 mm lens", P="a radiant figure, face "
      "hidden in light", Sx=FIELD, W=DUST, L=DRAMA, G=G_MYST),
])
B("తేల్చుకోవడానికి భీముడు... కొండ మీది మనవడి తలనే అడిగాడు. అసలు చంపింది ఎవరు?",
  "Thelchukovadaaniki Bheemudu... konda meedhi manavadi thalane adigaadu. Asalu champindhi evaru?", 6, [
    S("@bhima looking up at a giant head on a hilltop at dusk", "the question", "the hill, the violet sky, "
      "wind", "low angle from behind Bhima, 35 mm lens", P=f"@bhima and the head of {BAR}", Sx=PEAK,
      L="dusk, violet sky", G=G_MYST),
])
B("ఆ తల చెప్పిన సమాధానమే... ఈ కథకు అసలు ముగింపు.",
  "Aa thala cheppina samaadhaaname... ee kathaku asalu mugimpu.", 6, [
    S("the giant head on the peak, eyes glowing softly at dusk", "the answer is coming",
      "mist, the first stars", "close-up, 85 mm lens", P=f"the head of {BAR}, calm", Sx=PEAK, W=NIGHT,
      L=MOON, G=G_MYST),
])
B("నాకు ఒక్కడే కనిపించాడు. ఎడమవైపు ఐదు ముఖాలు, పది చేతుల్లో త్రిశూలం...",
  "Naaku okkade kanipinchaadu. Edamavaipu aidhu mukhaalu, padhi chethullo thrishoolam...", 6,
  scene=DOC("Krsna beheads Barbarika (Chapter 66)", SKP, "WHAT THE HEAD SAW",
            ["90-94. One man was seen by me fighting with the enemies. On the left side he had five faces and on "
             "the right side he had only one face.",
             "On the left, he had ten hands holding trident and other weapons aloft; on the right he had four "
             "hands holding discus and other weapons aloft."],
            "On the left side he had five faces and on the right side he had only one face."),
  visual="document: Skanda Purana ch. 66, the vision of the head", search="Harihara sculpture")
B("జటాజూటం, విభూతి, చంద్రవంక... అంటే సగం శివుడు!",
  "Jataajootam, vibhoothi, chandhravanka... ante sagam Shivudu!", 6, [
    S("the left half of a divine warrior: matted hair, crescent moon, ash on skin, trident", "half Shiva",
      "smoke, glowing ash, the moon", "close-up, 85 mm lens", P="half of a divine figure", Sx=FIELD, W=DUST,
      L=MOON, G=G_MYST),
    P("Shiva sculpture Cleveland Museum of Art", "zoom_out"),
], search="Shiva sculpture")
B("కుడివైపు ఒక ముఖం, చేతిలో చక్రం, కిరీటం, కౌస్తుభం... సగం విష్ణువు!",
  "Kudivaipu oka mukham, chethilo chakram, kireetam, kausthubham... sagam Vishnuvu!", 6, [
    S("a towering divine warrior, left half Shiva and right half Vishnu, striding through battle smoke",
      "the Hari-Hara vision", "left: matted hair, crescent moon, ash, trident; right: gold crown, discus, "
      "sandal paste, a glowing jewel on the chest", "low wide angle, 24 mm lens",
      P="a divine figure, half Shiva half Vishnu", Sx=FIELD, W=DUST, L=DIVINE, G=G_EPIC, label="హరిహరుడు",
      hero=True, v=(
          "battle smoke hangs over a dark field.",
          "a towering divine figure steps out of the smoke: one half Shiva with a trident, one half Vishnu with a "
          "discus.",
          "both halves glow, silver on the left and gold on the right, as the smoke parts.",
          "slow low push in, slight tilt up",
          "a calm divine figure; smoke and light move, the figure stays the same",
          "a deep drone, a conch and a damaru together"), frm="still"),
], reveal=True, search="Harihara sculpture")
B("అతన్ని చూసి నేను కూడా భయపడ్డాను. శత్రువులను చంపింది అతనే!",
  "Athanni choosi nenu kooda bhayapaddaanu. Shathruvulanu champindhi athane!", 6, [
    P("Harihara sculpture museum"),
    P("Harihara stone sculpture", "pan_right"),
], search="Harihara sculpture")
B("ఈ వర్ణన శైవాన్నీ, వైష్ణవాన్నీ కలిపే ప్రయత్నం అని తగారే రాశాడు.",
  "Ee varnana Shaivaannee, Vaishnavaannee kalipe prayathnam ani Tagare raasaadu.", 6,
  scene=DOC("Krsna beheads Barbarika (Chapter 66), translator's note", SKP, "HARI AND HARA",
            ["Note on verses 90-94: an attempt to synthesize Vaisnavism and Saivism by combining Hari and Hara in "
             "one person."],
            "an attempt to synthesize Vaisnavism and Saivism by combining Hari and Hara in one person."),
  visual="document: Tagare's note on the Hari-Hara vision", search="Harihara sculpture")
B("భీముడు సిగ్గుపడ్డాడు. ఆకాశం నుంచి పూలవాన కురిసింది.",
  "Bheemudu siggupaddaadu. Aakaasham nunchi poolavaana kurisindhi.", 6, [
    S("flower petals raining from the sky over five princes bowing their heads", "humility", "petals, soft "
      "golden light, smoke clearing", "wide shot, 24 mm lens", P=PANDAVAS, Sx=FIELD, W=CLEAR, L=GOLD,
      G=G_WARM),
])
B("చివరికి కృష్ణుడు సుహృదయుడిని... లోకాలన్నీ తిరగమని దీవించి పంపాడు.",
  "Chivariki Krishnudu Suhrudhayudini... lokaalannee thiragamani dheevinchi panpaadu.", 6, [
    S("a glowing figure of a young giant rising into the stars above a hilltop", "the farewell",
      "a trail of light, the hill below", "wide shot, 24 mm lens", P=BAR, Sx=PEAK, W=NIGHT, L=DIVINE,
      G=G_EPIC),
])
B("ఈ రోజు ఖాటూలో ఆ తలనే శ్యామ్ బాబాగా పూజిస్తారని భక్తుల నమ్మకం.",
  "Ee roju Khatu lo aa thalane Shyam Baabaagaa poojisthaarani bhakthula nammakam.", 6,
  scene=MAP([(KHATU, "ఖాటూ శ్యామ్", 1.2), (KURU, "కురుక్షేత్రం", 2.6), (KHAM, "గుప్తక్షేత్రం", 3.8)],
            [[71.5, 21.5], [78.5, 30.6]], [(KHAM, KHATU, 4.4), (KURU, KHATU, 4.8)]),
  visual="map: Khatu, Kurukshetra and the Mahi river mouth", search="Khatu Shyam temple")
B("కానీ ఒక ప్రశ్న మిగిలే ఉంది... ఆ మూడు బాణాల కథ ఎప్పుడు, ఎక్కడ పుట్టింది?",
  "Kaani oka prashna migile undhi... aa moodu baanaala katha eppudu, ekkada puttindhi?", 6, [
    S("three glowing arrows fading into mist above an old manuscript", "the open mystery", "mist, lamp "
      "light, faint arrows", "close-up, 85 mm lens", Sx=TEXT, W=STILL, L=LAMP, G=G_MYST, label="ఎక్కడిది?"),
])
B("పురాణంలో భస్మం, ప్రజల కథలో మూడు బాణాలు... ఏది ముందో స్పష్టంగా తెలియదు.",
  "Puraanamlo bhasmam, prajala kathalo moodu baanaalu... edhi mundho spashtamgaa theliyadhu.", 6, [
    S("a bowl of red ash and three arrows lying side by side on a stone", "two versions", "lamp light, "
      "shadows, marigold petals", "top-down shot, 50 mm lens", Sx=TEXT, W=STILL, L=LAMP, G=G_MYST),
])
B("అపారమైన శక్తి ఉన్నా... పెద్దల సభలో ఒక్క అహంకారపు మాట చాలు, అంతా పోవడానికి.",
  "Apaaramaina shakthi unnaa... peddhala sabhalo okka ahankaarapu maata chaalu, anthaa povadaaniki.", 6, [
    S("a lone bow resting against a rock on a hilltop at sunrise", "the moral", "dew, the plain below, "
      "a saffron flag moving gently", "wide shot, 24 mm lens", Sx=PEAK, W=CLEAR, L=DAWN, G=G_WARM,
      motion="zoom_out"),
])
B("మీరేమంటారు? కృష్ణుడు చేసింది న్యాయమేనా? మీ అభిప్రాయం కామెంట్‌లో చెప్పండి.",
  "Meeremantaaru? Krishnudu chesindhi nyaayamenaa? Mee abhipraayam comment lo cheppandi.", 6, [
    P("Khatu Shyam temple night"),
], search="Khatu Shyam temple")
B("పురాణాలు దాచిన ఇలాంటి అసలు కథల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Puraanaalu dhaachina ilaanti asalu kathala kosam... subscribe chesukondi.", 6, [
    S("the hilltop at night under the Milky Way, a small lamp burning beside a saffron flag", "a closing image",
      "stars, the dark plain, the lamp glow", "static wide shot, 20 mm lens", Sx=PEAK, W=NIGHT,
      L="starlight and warm lamp glow", G="deep blue night with warm lights", motion="zoom_out"),
])


# more real archive photos (owner 2026-12-18: ~40% real): a second, real shot on AI-only beats (never a real person)
PHOTO2 = {
    "తల తెగిన తర్వాత": "Kurukshetra Jyotisar", "ఆ తల చివరికి": "Kurukshetra sunset",
    "ఆ కథ ప్రకారం": "Shiva painting Metropolitan Museum", "బర్బరీకుడు సంతోషంగా": "Krishna painting Cleveland Museum",
    "ఆ తలను కొండపై": "Khatu Shyam temple", "కానీ ఇక్కడే మొదటి": "Vyasa painting",
    "ఆ అంజనపర్వుడిని": "Mahabharata battle painting", "అందులో మాహేశ్వర": "palm leaf manuscript",
    "కృష్ణుడి సలహాతో": "Kamakhya temple Guwahati", "నగరం బయట": "Indian palace miniature painting",
    "ఆమె అంది": "Indian princess miniature painting", "కోపంతో మాయ": "Indian demon painting museum",
    "కొంత కాలానికి": "sunrise forest India", "నేను భీముడి": "Dwarka Gujarat coast",
    "గుప్తక్షేత్రంలో మూడేళ్ళు": "goddess shrine Gujarat", "అతని పూజకు": "yajna fire ritual",
    "విజయుడు సంతోషంతో": "Gulf of Khambhat", "పుట్టినప్పటి": "Gujarat coast temple",
    "బాగా దాహం": "stepwell kund Gujarat", "అంతే": "Indian wrestling sculpture",
    "సముద్రంలోకి": "Gulf of Khambhat waves", "దుర్యోధనుడు": "Mahabharata manuscript illustration",
    "అప్పుడు రాజుల": "Mahabharata painting court", "బాణం వదిలాడు": "Kurukshetra battle painting",
    "రాజులందరూ": "Krishna painting Met Museum", "పూర్వం భూదేవి": "Vishnu painting museum",
    "ఆ యక్షుడే": "Yaksha sculpture museum", "కృష్ణుడు ఆ తలను": "Kurukshetra Jyotisar",
    "భీముడు సిగ్గుపడ్డాడు": "Pandavas painting", "పురాణంలో భస్మం": "Khatu Shyam temple",
}
for pre, q in PHOTO2.items():
    b = next(x for x in beats if x["narration"].startswith(pre))
    if b.get("shots") and len(b["shots"]) < 2:
        b["shots"].append(P(q, "pan_left"))

# ---------------------------------------------------------------- proof table
SK = "https://archive.org/details/the-skanda-purana-part-2-ancient-indian-tradition-and-mythology"
WL = "https://www.wisdomlib.org/hinduism/book/the-skanda-purana/d/doc{}.html"
W60, W61, W63, W64, W66 = (WL.format(d) for d in (366047, 366048, 366050, 366051, 366053))
G45 = "https://archive.org/details/mahabharata-books-four-and-five"
G7 = "https://archive.org/details/mahabharata-book-seven"
G1 = "https://archive.org/details/mahabharata-book-1"
WM = "https://www.wisdomlib.org/hinduism/book/the-mahabharata-mohan/d/doc{}.html"
UTSAV = "https://utsav.gov.in/view-event/khatu-shyam-mela-1"


def idx(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


def C(claim, starts, status, sources, quote):
    return {"claim": claim, "beats": [idx(s) for s in starts], "status": status, "sources": sources,
            "quote": quote}


claims = [
    C("In the Skanda Purana, Barbarika tells the war council he will kill everyone, beginning with Bhishma, within "
      "one muhurta.", ["పద్దెనిమిది", "ఇది కట్టుకథ", "భీష్ముడితో", "ఒక్క రోజా"], "fact", [SK, W66],
      "23. All of you stand by along with Arjuna and Kesava. Within one Muhurta I shall despatch everyone beginning "
      "with Bhisma to the abode of Yama."),
    C("In the Skanda Purana, Krishna cuts off Barbarika's head with his sharp discus while Barbarika is speaking.",
      ["కానీ యుద్ధం", "ఆ మాట పూర్తి"], "fact", [SK, W66],
      "48. The infuriated son of Vasudeva cut off his head even as he was saying thus, by means of his sharp discus. "
      "It fell down."),
    C("Popular legend: Barbarika, Bhima's grandson, got three arrows from Shiva and a bow from Agni; Krishna asked "
      "for his head; the head was put on a hillock and is worshipped as Shyam (Khatu Shyam) in Khatu, Rajasthan, "
      "with a 10-day Falgun mela that draws lakhs of devotees.",
      ["ఆ వీరుడి పేరు", "ఆ కథ ప్రకారం", "అగ్నిదేవుడు", "అతని శక్తి", "బర్బరీకుడు సంతోషంగా", "ఆ తలను కొండపై",
       "భారత ప్రభుత్వ", "ఆ తల దొరికిందని", "ఫాల్గుణ", "ఈ రోజు ఖాటూలో"], "legend", [UTSAV],
      "Legend that once Lord Krishna asked for the head of Barbrika, grandson of Bhima. He was endowed with teen ban "
      "(three arrows) by Lord Shiva and Agni dev gave him a bow ... The Khatu shyam mela is celebrated for 10 days"),
    C("Vyasa's Mahabharata (Udyoga Parva) lists Ghatotkacha in the Pandava army and names his son Anjanaparvan, "
      "not Barbarika.", ["కానీ ఇక్కడే మొదటి", "యుద్ధానికి ముందు", "అతని కొడుకు పేరు"], "fact",
      [G45, WM.format(375135)],
      "...and Hidimva's son of great might; and this latter's son Anjanparvan endued with great strength and prowess"),
    C("In the Drona Parva, Ashwatthama kills Anjanaparvan, the son of Ghatotkacha.", ["ఆ అంజనపర్వుడిని"], "fact",
      [G7, WM.format(493143)],
      "The son of Drona then slew that son of Bhima's son, viz., Anjanaparvan, cased in an iron coat of mail"),
    C("The Barbarika story is in the Kaumarika Khanda of the Skanda Purana's Maheshvara Khanda, chapters 59 ff. "
      "(60-66), and the translation's preface calls these Ghatotkaca/Barbarika chapters definitely new.",
      ["మరి బర్బరీకుడి", "అందులో మాహేశ్వర", "అక్కడ యాభై", "దీన్ని ఇంగ్లీష్", "ఘటోత్కచుడు, బర్బరీకుడి",
       "అంటే మహాభారతంలో"], "fact", [SK, W60],
      "the exploits of Ghatotkaca and his son Barbarika in Chapters 59 ff are definitely new"),
    C("Ghatotkacha is the son of Bhima and Hidimba.", ["కథ మొదలయ్యేది"], "fact", [G1, W61],
      "And Bhimasena had some time before begat upon Hidimva a son named Ghatotkacha."),
    C("Skanda Purana: Ghatotkacha goes to Pragjyotisha and finds a thousand-storeyed golden mansion of Muru's "
      "daughter Kamakatankata, whose previous lovers (crores) were killed.",
      ["కృష్ణుడి సలహాతో", "ఆకాశ మార్గంలో", "నగరం బయట", "అక్కడ ఉండేది", "ఆమె పెట్టిన", "ఇప్పటికే కోట్ల"], "fact",
      [SK, W60],
      "1. He saw a thousand-storeyed golden mansion standing in a great park outside the city of Pragjyotisa. ... "
      "O lover, crores of lovers have been killed by her previously."),
    C("Skanda Purana: Ghatotkacha defeats Kamakatankata by a riddle, magic and strength; she carries him to "
      "Indraprastha because 'the wife should carry the husband', and they marry before Krishna and the Pandavas.",
      ["ఘటోత్కచుడు నవ్వుతూ", "ఆమె అంది", "ఘటోత్కచుడు కృష్ణుడిని", "ఆమె ఎంత", "కోపంతో మాయ",
       "ఘటోత్కచుడు వేళ్ళు", "కత్తి తీయబోయిన", "ప్రశ్నలో", "ఘటోత్కచుడు అన్నాడు", "మా వంశ", "ఆమె అతన్ని",
       "కృష్ణుడు, పాండవుల"], "fact", [SK, W60],
      "45. O Lord, I have been defeated by you in three ways, viz. by the question, by means of the (magical) power "
      "and by means of physical force. ... This is our family tradition that the wife should carry the husband."),
    C("Skanda Purana: the son was born with the lustre of the rising sun, became a young man in a moment, and was "
      "named Barbarika for hair like the Barbaras' (a foreign tribe, per the translator).",
      ["కొంత కాలానికి", "పుట్టిన వెంటనే", "నీలి మేఘం", "బర్బరుల లాంటి", "బర్బరులు అంటే"], "fact", [SK, W60],
      "Since you have the hair like that of a Barbara, you will be named Barbarika ... (note) This name is derived "
      "from Barbara, an alien tribe in India."),
    C("Skanda Purana: in Dvaraka Krishna tells Barbarika to gain power from the goddesses at Guptakshetra where "
      "the Mahi meets the sea, names him Suhrdaya, and after three years the goddesses grant him a power no one in "
      "the three worlds had.",
      ["తర్వాత తండ్రీ", "ఇద్దరు రాక్షసులు", "నేను భీముడి", "బర్బరీకుడు కృష్ణుడిని", "కృష్ణుడు చెప్పాడు",
       "చెడ్డవాళ్ళను", "మహీ నది", "బర్బరీకుడి మంచి", "గుప్తక్షేత్రంలో మూడేళ్ళు", "చివరికి దేవతలు"], "fact",
      [SK, W61],
      "At Mahi-sagara-sangama, there is the holy spot well-known as Guptaksetra ... a second name 'Suhrdaya' is "
      "given to him by me ... the goddesses became delighted in the course of three years."),
    C("Tagare's note: the Mahi river joins the Gulf of Cambay (Khambhat).", ["ఆ నది కలిసేది"], "fact",
      [SK, "https://archive.org/download/the-skanda-purana-part-2-ancient-indian-tradition-and-mythology/"
           "The%20Skanda%20Purana%20Part%202%20-%20Ancient%20Indian%20Tradition%20and%20Mythology_djvu.txt",
       "https://www.wisdomlib.org/hinduism/book/the-skanda-purana"],
      "It rises in the Puranic Pariyatra mountain (in Malwa) and joins the gulf of Cambay (Khambhat or Khambayat)."),
    C("Skanda Purana: Barbarika guards the Brahmin Vijaya's rite, kills Palasi (lord of nine crores) in Patala, "
      "refuses the serpent maidens citing lifelong celibacy, and is given saffron-coloured homa ash that kills "
      "enemies; he refuses it until the gods insist.",
      ["తర్వాత మగధ", "అతని పూజకు", "పాతాళంలో", "అక్కడి నాగకన్యలు", "విజయుడు సంతోషంతో", "యుద్ధం మొదట్లో",
       "బర్బరీకుడు అన్నాడు... ప్రతిఫలం", "కానీ దేవతలు", "అలా ఆ భస్మం"], "fact", [SK, W63],
      "Take the sacred ash from the Homa. It has the lustre of saffron. ... If you discharge it at the outset, it "
      "will cause the death of your enemies."),
    C("Skanda Purana: the Pandavas on pilgrimage reach Guptakshetra; neither side knows the other; Bhima washes in "
      "the goddess's kunda, Barbarika throws a brick, defeats Bhima and carries him to the sea until Rudra says "
      "'let go of Bhima, your grandfather'.",
      ["కానీ ఇప్పుడు ఎవరూ", "జూదంలో", "పుట్టినప్పటి", "బాగా దాహం", "అక్కడే నీళ్ళలో", "పైనుంచి", "భీముడు వినలేదు",
       "బర్బరీకుడు ఒక ఇటుక", "అంతే", "పిడికిళ్ళు", "బర్బరీకుడు భీముడిని", "అప్పుడు ఆకాశం"], "fact", [SK, W64],
      "43. O Barbarika of great strength, tiger among Raksasas, let go off this Bhima, your grandfather"),
    C("Skanda Purana: in remorse Barbarika leaps into the sea; the goddesses stop him and say his death is destined "
      "soon at Krishna's hands; Bhima installs the Bhimeshvara linga there.",
      ["బర్బరీకుడు వెంటనే", "భీముడు అతన్ని", "కానీ బర్బరీకుడు ఒప్పుకోలేదు", "సముద్రంలోకి", "దేవతలు అతన్ని",
       "ఆపై ఒక", "అది విన్న", "భీముడు విడిపించబడిన"], "fact", [SK, W64],
      "It has been destined that your death will take place in a short while at the hands of Krsna, the son of "
      "Devaki."),
    C("Skanda Purana ch. 66: after the 13th year, before Kurukshetra, Bhishma says a month, Drona a fortnight, "
      "Ashwatthama ten days, Karna six days; Arjuna says he alone can do it in a single day.",
      ["ఇప్పుడు అసలు క్లైమాక్స్", "రెండు సైన్యాలు", "దుర్యోధనుడు", "స్కాంద పురాణం ప్రకారం", "అశ్వత్థామ పది రోజులు",
       "స్కాంద పురాణంలో... ధర్మరాజు", "అర్జునుడు అన్నాడు... నేను", "కృష్ణుడు నవ్వి"], "fact", [SK, W66],
      "Bhisma promised that he would do it in a month. Krpa too promised so. Drona said that he would do it in a "
      "fortnight. Asvatthama ... within ten days. Karna ... in six days."),
    C("Vyasa's Mahabharata (Udyoga Parva CXCVI): Bhishma a month, Drona about a month, Kripa two months, "
      "Ashwatthama ten nights, Karna five days.", ["ఆసక్తికరమైన", "అక్కడ భీష్ముడు", "అశ్వత్థామ పది రాత్రులు"],
      "fact", [G45, WM.format(375134)],
      "Kripa said that he could annihilate the foe in two month's time. Drona's son (Aswatthaman) pledged himself "
      "to annihilate the Pandava army in ten nights. Karna ... in five days."),
    C("Skanda Purana: Barbarika forbids anyone to take up weapons, Arjuna looks at Krishna ashamed, and Krishna asks "
      "how he would kill an army Shiva could not conquer; Barbarika fires an arrow filled with saffron ash.",
      ["అప్పుడు రాజుల", "నేను నిలబడి", "అర్జునుడు సిగ్గుపడి", "కృష్ణుడు అడిగాడు", "బర్బరీకుడు అన్నాడు... చూపిస్తాను",
       "ఆ బాణం నిండా", "బాణం వదిలాడు"], "fact", [SK, W66],
      "The entire portion of the dart was filled with ash resembling saffron. The ash fell on the soldiers of both "
      "the armies exactly on the vulnerable spot."),
    C("Skanda Purana: the ash fell on Bhishma's hair, Karna's and Drona's necks, Duryodhana's thigh, Shalya's chest, "
      "Shikhandin's hip, Krishna's sole, but not on the Pandavas, Kripa and Ashwatthama; Tagare notes these are the "
      "vulnerable points mentioned in the Mahabharata.",
      ["అది ఎక్కడ", "భీష్ముడి జుట్టు", "శల్యుడి", "కానీ పాండవుల", "ఆ భస్మం పడిన"], "fact", [SK, W66],
      "The ash fell on the hair of Bhisma; on the neck of Karna and Drona; on the thigh of Duryodhana; on the chest "
      "of Salya ... on the sole of the foot of Krsna ... But the ash did not touch the Pandavas, Krpa and Asvatthama."),
    C("Skanda Purana: everyone praises Barbarika; after the beheading the kings ask why, the Pandavas weep and "
      "Ghatotkacha swoons; fourteen goddesses appear and Chandika explains.",
      ["బర్బరీకుడు అన్నాడు... చూశారా", "రాజులందరూ", "పాండవులు కన్నీళ్ళు", "అప్పుడు పద్నాలుగు"],
      "fact", [SK, W66],
      "50. They said: \"What is this? Why was Barbarika killed?\" The Pandavas shed tears along with the kings. 51. "
      "... Ghatotkaca swooned and fell over his son."),
    C("Skanda Purana: Barbarika was the yaksha Suryavarcas, who boasted on Meru that he alone would remove the "
      "Earth's burden; Brahma cursed him to die at Krishna's hands at the start of the war, and Vishnu granted that "
      "people would worship his head; Krishna says he killed him so Brahma's word would not be false.",
      ["పూర్వం భూదేవి", "విష్ణువు అవతారం", "నేను ఒక్కడినే వెళ్ళి", "బ్రహ్మకు కోపం", "యుద్ధం మొదలయ్యే",
       "ఆ యక్షుడే", "కృష్ణుడు అన్నాడు... బ్రహ్మ", "కానీ పూర్వం"], "fact", [SK, W66],
      "Hence at the start of the battle ... you will undoubtedly meet with the destruction of your body at the hands "
      "of Krsna. ... \"People will worship your head.\""),
    C("Skanda Purana: Chandika makes the head immortal like Rahu's; it asks to see the battle and watches from a "
      "mountain peak; the war lasts eighteen days.",
      ["చండిక ఆ తలపై", "ఆ తల నమస్కరించి", "కృష్ణుడు ఆ తలను", "పద్దెనిమిది రోజుల యుద్ధం"], "fact", [SK, W66],
      "74. It was immortal like the head of Rahu. Then that head bowed down to them and said: \"I wish to see the "
      "battle.\" ... Drona, Karna and others were killed within eighteen days."),
    C("Skanda Purana: Bhima claims he killed the Kauravas, Arjuna says he saw a man at the front killing them, and "
      "the head describes one figure with five faces, ten arms and a trident on the left, one face, four arms and a "
      "discus on the right; Tagare calls it an attempt to synthesize Vaishnavism and Shaivism.",
      ["అప్పుడు భీముడు", "అర్జునుడు అన్నాడు... యుద్ధంలో", "తేల్చుకోవడానికి", "ఆ తల చెప్పిన", "నాకు ఒక్కడే",
       "జటాజూటం", "కుడివైపు", "అతన్ని చూసి", "ఈ వర్ణన", "భీముడు సిగ్గుపడ్డాడు", "చివరికి కృష్ణుడు"], "fact",
      [SK, W66],
      "On the left side he had five faces and on the right side he had only one face. ... (note) an attempt to "
      "synthesize Vaisnavism and Saivism by combining Hari and Hara in one person."),
    C("The three arrows of the popular telling are not in the Skanda Purana version, where the weapon is the "
      "saffron ash and 'the arrows that the goddess granted me'.", ["కానీ మీకు తెలిసిన", "కానీ ఒక ప్రశ్న", "పురాణంలో భస్మం"],
      "fact", [SK, W66, UTSAV],
      "Now I shall discharge sharp arrows on the vulnerable spots of these, the arrows that will never fail, the "
      "arrows that the goddess granted me."),
]

board = {
    "topic": "Barbarika (Khatu Shyam): the warrior Krishna beheaded before Kurukshetra",
    "category": "mahabharata",
    "angle": "the folk story of Khatu Shyam versus what the Skanda Purana actually says: absent from Vyasa's "
             "Mahabharata, a riddle-wedding, a fight with Bhima, the saffron ash that marked every warrior's vital "
             "spot, a past-life curse, and the head that saw Hari-Hara",
    "title": "కృష్ణుడే తల నరికిన ఆ వీరుడు ఎవరు?! | Barbarika: The Warrior Krishna Beheaded",
    "thumbnail_text": "కృష్ణుడే|తల నరికాడా?!",
    "thumbnail_visual": "a giant young warrior with wild upright hair drawing a huge bow on a hilltop above two "
                        "vast armies, his arrow-tip blazing saffron red; in the upper right a glowing golden discus "
                        "spinning straight towards him; red ash glowing on the armies below; saturated gold, "
                        "crimson and deep blue, epic and shocking",
    "thumbnail_badge": "పురాణ కథ",
    "thumbnail_variants": [
        {"text": "తల తెగినా|యుద్ధం చూశాడు!",
         "visual": "a giant calm warrior's head with glowing open eyes on a rocky peak, a huge battle exploding in "
                   "dust far below, golden dawn light"},
        {"text": "ఒక్క క్షణంలో|యుద్ధం అయిపోయేదా?",
         "visual": "red glowing ash raining over two huge ancient armies, every warrior marked by a red ember, a "
                   "lone archer on a rise between them"},
    ],
    "description": [
        "పద్దెనిమిది రోజుల కురుక్షేత్ర యుద్ధాన్ని ఒక్క ముహూర్తంలో ముగిస్తానన్న వీరుడు బర్బరీకుడు. రాజస్థాన్ ఖాటూలో "
        "ఖాటూ శ్యామ్‌గా పూజలందుకునే ఈ ఘటోత్కచుడి కొడుకు తలను కృష్ణుడే ఎందుకు నరికాడు? ఆ తల యుద్ధంలో ఏం చూసింది?",
        "వ్యాసుడి మహాభారతంలో బర్బరీకుడు లేడు. అతని కథ స్కాంద పురాణం, కౌమారికా ఖండంలో ఉంది: కామకటంకట చిక్కు ప్రశ్న, "
        "గుప్తక్షేత్రంలో దేవతల వరం, భీముడితో కుస్తీ, కుంకుమ భస్మం, సూర్యవర్చస్సు శాపం, హరిహర దర్శనం. ప్రజల కథకు, "
        "పురాణ గ్రంథానికి తేడా ఏంటో పూర్తి ఆధారాలతో.",
        "Barbarika, worshipped as Khatu Shyam in Rajasthan, is absent from Vyasa's Mahabharata (there, Ghatotkacha's "
        "son is Anjanaparvan). His story comes from the Skanda Purana (Maheshvara Khanda, Kaumarika Khanda, ch. 60-66, "
        "tr. G. V. Tagare): the riddle-wedding of Ghatotkacha and Kamakatankata, the boon at Guptakshetra, the fight "
        "with Bhima, the saffron ash that marked every warrior's vital spot, Krishna's discus, the yaksha Suryavarcas "
        "and Brahma's curse, and the immortal head that saw one figure, half Shiva and half Vishnu. Sources: Skanda "
        "Purana tr. Tagare (archive.org, wisdomlib); Mahabharata tr. K. M. Ganguli (archive.org); Ministry of Tourism "
        "(utsav.gov.in).",
    ],
    "tags": ["Barbarika", "Khatu Shyam", "Barbareek story", "Mahabharata untold stories", "Skanda Purana",
             "Ghatotkacha son", "Krishna", "Kurukshetra", "Telugu Mahabharata", "Telugu mythology",
             "Khatu Shyam story Telugu", "Hari Hara", "Bhima", "Telugu facts", "Telugu documentary"],
    "chapters": ["ఒక్క క్షణంలో యుద్ధం?", "వ్యాసుడి గ్రంథంలో లేడు!", "చిక్కు ప్రశ్న, ఒక పెళ్లి", "దేవతల వరం",
                 "తాతతోనే కుస్తీ", "ఆ రాజసభలో ఏం జరిగింది?", "తల చూసిన నిజం"],
    "sources": [
        {"title": "The Skanda Purana Part 2 (Kaumarika Khanda), tr. G. V. Tagare - archive.org", "url": SK},
        {"title": "Skanda Purana ch. 60, The Birth of Barbarika - wisdomlib", "url": W60},
        {"title": "Skanda Purana ch. 61, The Liturgy of Ganesvara - wisdomlib", "url": W61},
        {"title": "Skanda Purana ch. 63, Vijaya's Accomplishment of Siddhi - wisdomlib", "url": W63},
        {"title": "Skanda Purana ch. 64, The greatness of Bhimesvara - wisdomlib", "url": W64},
        {"title": "Skanda Purana ch. 66, Krsna beheads Barbarika - wisdomlib", "url": W66},
        {"title": "The Mahabharata Books IV-V, tr. K. M. Ganguli - archive.org", "url": G45},
        {"title": "The Mahabharata Book VII, tr. K. M. Ganguli - archive.org", "url": G7},
        {"title": "The Mahabharata Book I, tr. K. M. Ganguli - archive.org", "url": G1},
        {"title": "Mahabharata, Udyoga Parva CXCVI-CXCVII (Ganguli) - wisdomlib", "url": WM.format(375135)},
        {"title": "Khatu Shyam Mela - Ministry of Tourism, Govt. of India", "url": UTSAV},
    ],
    "comment": "బర్బరీకుడి తల నరకడం న్యాయమేనా? ప్రజల కథ, పురాణ కథ... మీకు ఏది నమ్మదగినదిగా అనిపిస్తుంది?",
    "music": "krishna_flute",
    "characters": {
        "barbarika": "a towering young Indian warrior of about 18: dark blue-grey skin, a broad round face, long "
                     "eyes, thick wild hair standing straight up, gold earrings and armlets, a red silk dhoti, a "
                     "huge bow and quivers on his back",
        "ghatotkacha": "a gigantic Indian warrior in his 30s: dark skin, bald head with a small top-knot, fierce "
                       "kind eyes, thick moustache, gold armour plates over a black dhoti, heavy gold necklaces",
        "bhima": "a massive muscular Indian prince in his 40s: dark skin, thick black beard, curly hair tied up, "
                 "plain ochre dhoti, gold armlets, a heavy mace",
    },
    "clip_board": "barbarika",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# shorts: the riddle-wedding, the fight with Bhima, the ash on the vital spots, the head's vision
rw, bf, ash, hv = idx("ఆమె అంది"), idx("బాగా దాహం"), idx("బర్బరీకుడు అన్నాడు... చూపిస్తాను"), idx("అప్పుడు భీముడు")
board["shorts"] = [
    {"from": rw, "to": rw + 8, "title": "చిక్కు ప్రశ్నతో పెళ్లి గెలిచాడు! | Ghatotkacha's riddle wedding"},
    {"from": bf, "to": bf + 8, "title": "మనవడితోనే ఓడిన భీముడు?! | Bhima vs Barbarika"},
    {"from": ash, "to": ash + 7, "title": "ఒక్క బాణం... అందరి మర్మస్థానాలు! | Barbarika's ash arrow"},
    {"from": hv, "to": hv + 8, "title": "తెగిన తల చూసిన దేవుడు! | What Barbarika's head saw"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "barbarika.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
