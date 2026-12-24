"""Builds boards/queue/betaal-heads.json: Vikram-Betaal, the story of the swapped heads (Vetala tale 6).

Queued script (queue writer, 2026-12-19). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "betaal-heads").
    python3.13 research/build_betaal-heads_board.py [queue_order]

ANGLE: the Bethala story every Telugu child read in Chandamama, told from the oldest full text: Somadeva's
Kathasaritsagara (Kashmir, 11th century), Vetala tale 6 "The Lady who caused her Brother and Husband to change Heads",
the king's answer, the other versions' different answers, Thomas Mann and Girish Karnad's retellings, and the final
twist of the frame story (the one riddle the king could not answer saved his life).

PROOF FIRST, every source opened in the writing session (2026-12-19):
- Somadeva, Kathasaritsagara, tr. C. H. Tawney, ed. N. M. Penzer, The Ocean of Story vol. VI (ch. LXXV, LXXX and the
  Appendix on the Vetalapanchavimsati) and vol. VII (ch. XCVIII-XCIX), full djvu text on archive.org. Story events
  that only Somadeva tells are claims of status "legend" ("the story says"), told with కథ / కథ ప్రకారం.
- Richard Burton, Vikram and the Vampire (Project Gutenberg #2400): the same swapped-heads tale and the king's
  "head is the best of limbs" answer, the Baital's covenant (answer = he returns to the siras tree).
- Thomas Mann, The Transposed Heads (Secker & Warburg 1941, tr. Lowe-Porter), archive.org: dedication to Heinrich
  Zimmer, characters Nanda, Shridaman, Sita.
- Girish Karnad, Hayavadana (play, with introduction), archive.org: plot from Kathasaritsagara via Mann; Karnad's
  note; the Bhagavata's line on King Vikrama and the Vetala.
- S. Regmi, Recycling of Myth: The Transposed Heads and Hayavadana (thesis, Tribhuvan University Central Library).
- Chandamama (Telugu), February 1971, archive.org: the Bethala story opening "పట్టువదలని విక్రమార్కుడు...".
- ThePrint (2020): Chandamama launched July 1947 in Telugu and Tamil by B. Nagi Reddy and Chakrapani; 640 print
  episodes of Vikram Betal in its archive.
- Britannica refused connections from this session; wisdomlib.org served only a bot check. Neither is cited.
Map coordinates: python -m ytauto.geo (OpenStreetMap). Real photos: shot `search` only (the archive search returned
off-topic results in this session, so no `pick`); never a photo of a real person.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 8

# ---------------------------------------------------------------- shared look
KING = "@king"
VET = "@vetala"
MAD = "@madana"
COURT = ("an ancient Deccan royal audience hall on the Godavari: carved sandstone pillars, silk canopies, brass lamps, "
         "a raised throne with lion arms, courtiers on low seats")
GROUND = ("a vast ancient Indian cremation ground at night: smouldering funeral pyres, scattered bones and skulls "
          "half in ash, a huge old banyan tree, jackals' eyes glinting in the dark")
TREE = ("a gnarled smoke-blackened shimshapa tree in a cremation ground at night, its bare branches like claws, "
        "funeral pyres glowing below")
TOWN = ("an ancient Indian temple town by a large sacred lake: stone bathing ghats, a tall Gauri temple with a "
        "carved shikhara, festival flags, crowds")
VILLAGE = ("a small ancient Indian village of washermen by a river: mud-walled houses with tiled roofs, long cloths "
           "drying on lines, flat washing stones at the water")
TEMPLE = ("the dark inner sanctum of an ancient Durga temple: a tall black-stone eighteen-armed Durga idol trampling "
          "the buffalo demon, a big bronze bell hanging on a chain, oil lamps, flowers")
ROAD = "a dusty ancient Indian country road between fields and palm trees leading to a temple town"
STUDY = ("a 1940s European writer's study: a wooden desk, an old typewriter, piles of books on Indian legends, a "
         "brass Nataraja figure on a shelf, a window with rain")
STAGE = ("a modern Indian theatre stage with a white half-curtain held by two actors, folk masks, a Bhagavata narrator "
         "with cymbals, warm spotlights")
FOREST = ("a dense ancient Indian forest clearing: soft mud with two clear sets of women's footprints, one small and "
          "one large, ferns, shafts of light")
KAILASA = "the snowy summit of Mount Kailasa above clouds, golden divine light, ancient gods in a radiant assembly"
LIB = ("an old manuscript library: stacks of palm-leaf and birch-bark manuscripts tied with cloth, a carved reading "
       "stand, brass lamps")

NOBODY = "no people visible"
COURTIERS = ("ancient Indian courtiers and guards in their 30s-60s: silk dhotis, angavastrams, turbans, gold earrings, "
             "tilak on foreheads")
PILGRIMS = ("ancient Indian pilgrims of all ages: men in white dhotis, women in cotton sarees with sindoor, children, "
            "seen in a crowd")
YOUTHS = ("two young Indian men in their early 20s in plain white cotton dhotis and shawls, simple tilak, seen from "
          "the side or behind, faces not in focus")
FAMILY = ("a working-class ancient Indian washerman family: a father in his 50s with a white moustache and dhoti, a "
          "mother in a faded cotton saree, a lovesick son of 20")

CLEAR = "clear weather, deep blue sky"
NIGHT = "moonless night, thin mist low on the ground"
STILL = "still air indoors"
DUST = "warm dry wind, dust in the air"

SUN = "hard midday sunlight, crisp shadows"
DAWN = "first golden light of sunrise, long shadows"
GOLD = "golden-hour light, warm rim light"
LAMP = "warm golden oil-lamp light only, deep shadows"
PYRE = "flickering orange firelight from funeral pyres, deep black shadows"
MOON = "cold blue moonlight, a faint eerie glow"
DIVINE = "radiant golden divine light from above, glowing haze"

G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_WARM = "warm saffron and earth tones, gentle contrast"
G_DARK = "near-monochrome blue-black with ember-orange highlights, eerie folk-horror mood"
G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"

AVOID = ("modern objects, phones, cement, Western vampire fangs, capes or coffins, Chinese or Japanese style, "
         "English text, gore, blood, wounds, severed body parts")

CUR = dict(P=COURTIERS, S=COURT, W=STILL, L=LAMP, G=G_MYST)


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
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Indian miniature painting goddess",
      tag=None):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": visual or (shots[0].get("still", {}).get("subject", shots[0].get("search", ""))[:120] if shots
                              else f"{scene['type']} graphic")}
    if reveal:
        b["reveal"] = True
    if shots:
        b["shots"] = shots
    if scene:
        b["scene"] = scene
    beats.append(b)
    for t in ([tag] if isinstance(tag, str) else tag or []):
        TAGS.setdefault(t, []).append(len(beats) - 1)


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


def SPLIT(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": lq, "label": ll}, "right": {"search": rq, "label": rl}}}


OS6 = "Somadeva, Kathasaritsagara, tr. C. H. Tawney, ed. N. M. Penzer, The Ocean of Story vol. VI"
OS7 = "Somadeva, Kathasaritsagara, tr. C. H. Tawney, ed. N. M. Penzer, The Ocean of Story vol. VII"
PAITHAN, SRINAGAR, UJJAIN = [75.3868, 19.4734], [74.8204, 34.0747], [75.7717, 23.1885]

# ================================================================ 0 HOOK
CUR.update(P=f"{MAD}, alone", S=TEMPLE, W=STILL, L=LAMP, G=G_MYST)
B("ఒక గుడిలో... ఒక అమ్మాయి, తన భర్త తలను అన్న శరీరానికి అతికించింది!",
  "Oka gudilo... oka ammaayi, thana bhartha thalanu anna shareeraaniki athikinchindhi!", 0, [
    S(f"{MAD} kneeling in a dark Durga temple between two young men lying still on the stone floor, a golden glow "
      "rising around their necks", "the instant the goddess's boon works: golden light sealing the necks",
      "eighteen-armed Durga idol behind, swinging bronze bell, scattered flowers, oil lamps, no blood, no wounds",
      "low wide angle at floor level, 24 mm lens", label="తలలు మారాయి!", hero=True, v=(
          "a young woman kneels between two still young men on a temple floor; lamps flicker.",
          "a ring of golden light glows around both their necks and spreads over their bodies.",
          "both men slowly sit up, alive; the woman gasps and pulls back her hands.",
          "slow push in at floor level, then a slight rise",
          "realistic cloth, hair and flame; faces stay the same; no wounds, no blood",
          "a deep temple bell, a soft divine hum, a gasp")),
], search="Durga temple interior lamps", tag="swap")
B("అన్న తలను భర్త శరీరానికి... ఇద్దరూ ప్రాణాలతో లేచి నిలబడ్డారు!",
  "Anna thalanu bhartha shareeraaniki... iddharoo praanaalatho lechi nilabaddaaru!", 0, [
    S("two young Indian men standing up in a lamp-lit temple, staring down at their own hands in confusion",
      "the confused first moment after waking", "one man touching his neck, the other looking at his feet, the "
      "Durga idol and the bell behind", "medium two-shot, 35 mm lens", P=YOUTHS),
    P("Durga Slaying the Buffalo Demon sculpture"),
], reveal=True, tag="swap")
B("ఆమె భర్త ఎవరు? తల ఉన్నవాడా? శరీరం ఉన్నవాడా?",
  "Aame bhartha evaru? Thala unnavaadaa? Shareeram unnavaadaa?", 0, [
    S(f"{MAD} standing frozen between the two young men, looking from one to the other", "her impossible choice",
      "both men reaching a hand towards her, a lamp between them, deep shadows", "over-the-shoulder shot, 50 mm",
      label="భర్త ఎవరు?"),
], tag="riddle")
B("ఇది కట్టుకథ కాదు. వెయ్యేళ్ళ నాటి సంస్కృత గ్రంథంలో... ఈ ప్రశ్న ఇలాగే ఉంది.",
  "Idhi kattukatha kaadhu. Veyyella naati Samskrutha granthamlo... ee prashna ilaage undhi.", 0,
  scene=DOC("The Lady who caused her Brother and Husband to change Heads", OS6 + ", ch. LXXX", "WHICH ONE?",
            ["Then they both rose up alive, with limbs free from wound, but, from their heads having been "
             "exchanged, their bodies had become mixed together.",
             "So tell me, King, which of the two people, thus mixed together, was her husband; and if you know and "
             "do not tell, the course previously denounced shall fall on you!"],
            "So tell me, King, which of the two people, thus mixed together, was her husband"),
  visual="document: Vetala tale 6, the question", search="Kathasaritsagara manuscript", tag=["riddle", "somadeva"])
CUR.update(P=f"{KING} carrying a shrouded corpse on his shoulder", S=GROUND, W=NIGHT, L=PYRE, G=G_DARK)
B("ఈ ప్రశ్న అడిగింది ఒక మనిషి కాదు... శవంలో దాగిన భేతాళుడు!",
  "Ee prashna adigindhi oka manishi kaadhu... shavamlo dhaagina Bhethaaludu!", 0, [
    S(f"{VET} grinning from the shrouded corpse slung over {KING}'s shoulder, eyes glowing in the dark",
      "the spirit speaking from the corpse", "funeral pyres behind, mist, the king's sword at his hip, no gore",
      "close two-shot, 35 mm lens, low angle"),
    P("Indian painting cremation ground night"),
], tag="frame")
B("జవాబు తెలిసీ చెప్పకపోతే... ఆ రాజు తల వంద ముక్కలవుతుందని కథలో శాపం!",
  "Javaabu thelisee cheppakapothe... aa raaju thala vandha mukkalavuthundhani kathalo shaapam!", 0, [
    S(f"{KING} walking grim-faced through the cremation ground, cracks of red light drawn faintly around his head "
      "like a warning", "the curse hanging over him", "a red glow, swirling ash, the corpse on his shoulder",
      "medium close-up, 50 mm lens", label="వంద ముక్కలు"),
], tag="curse")
B("చెప్తే... భేతాళుడు ఎగిరి మళ్ళీ ఆ చెట్టు మీదకే వెళ్ళిపోతాడు. ఎటు చూసినా ఓటమే!",
  "Chepthe... Bhethaaludu egiri malli aa chettu meedhake vellipothaadu. Etu choosinaa otame!", 0, [
    S("a shrouded corpse flying back through the night air to hang from the branch of a twisted tree",
      "the spirit escaping again", "pyres below, a trail of mist behind the corpse, the king's small figure far "
      "below", "wide shot, 24 mm lens, low angle", P=NOBODY, Sx=TREE, L=MOON),
], tag="covenant")
B("మన చిన్నప్పుడు చందమామలో చదివిన భేతాళ కథల్లో... అత్యంత షాకింగ్ కథ ఇదే.",
  "Mana chinnappudu Chandamaamalo chadhivina Bhethaala kathallo... athyantha shocking katha idhe.", 0, [
    S("a child in the 1980s reading an old Telugu children's magazine by a kerosene lamp on a village verandah",
      "nostalgia: the bedtime story", "the magazine's painted cover glowing, a tiled roof, a sleeping dog",
      "medium shot, 50 mm lens", P="a Telugu boy of 10 in shorts and a cotton shirt, seen from the side",
      Sx="a Telugu village house verandah at night", W="warm still night", L=LAMP, G=G_WARM,
      avoid="modern devices, English text, readable logos"),
    P("Chandamama magazine Telugu"),
], search="Chandamama magazine", tag="chandamama")
B("ఆ రాజు ఏం జవాబు చెప్పాడు? అసలు ఆ భేతాళుడు రాజును ఎందుకు పరీక్షించాడు?",
  "Aa raaju em javaabu cheppaadu? Asalu aa Bhethaaludu raajunu endhuku pareekshinchaadu?", 0, [
    S(f"{KING} stopping on a path between pyres, turning his head towards the corpse on his shoulder",
      "the king listening", "embers drifting, a jackal in the dark", "profile close-up, 85 mm lens"),
])
B("అసలు ట్విస్ట్... రాజు జవాబు చెప్పలేకపోయిన ఒకే ఒక్క ప్రశ్నలో ఉంది.",
  "Asalu twist... raaju javaabu cheppalekapoyina oke okka prashnalo undhi.", 0, [
    S(f"{KING} silent with closed lips, a finger of mist curling past his face", "the silence that matters",
      "the spirit's glowing eyes in the dark beside him", "extreme close-up, 85 mm lens"),
], tag="final")
B("ఆ మౌనమే... అతని ప్రాణాలను కాపాడింది. అదెలాగో చివర్లో చెప్తా.",
  "Aa mouname... athani praanaalanu kaapaadindhi. Adhelaago chivarlo cheptha.", 0, [
    S("a long sacrificial sword lying on the ground of a cremation ground beside a bone-powder circle",
      "a hint of the ending", "candles, a fire pit, the circle drawn in yellow powder", "top-down shot, 35 mm",
      P=NOBODY),
], tag="final")

# ================================================================ 1 THE VETALA
CUR.update(P=f"{KING} carrying a shrouded corpse on his shoulder", S=GROUND, W=NIGHT, L=PYRE, G=G_DARK)
B("పట్టువదలని విక్రమార్కుడు, చెట్టు దగ్గరకు తిరిగి వెళ్ళాడు... ఈ లైన్ గుర్తుందా?",
  "Pattuvadhalani Vikramaarkudu, chettu dhaggaraku thirigi vellaadu... ee line gurthundhaa?", 1, [
    S(f"{KING} climbing a twisted tree in a cremation ground to cut down a hanging shrouded corpse",
      "the famous opening: back to the tree again", "a sword in his teeth, pyres glowing below, mist",
      "low angle wide, 24 mm lens", Sx=TREE),
], tag="chandamama")
B("చందమామ, ఫిబ్రవరి నైంటీన్ సెవెంటీ వన్ సంచికలో కూడా... కథ ఇలాగే మొదలవుతుంది.",
  "Chandamaama, February nineteen seventy one sanchikalo kooda... katha ilaage modhalavuthundhi.", 1,
  scene=DOC("చందమామ, ఫిబ్రవరి 1971 (తెలుగు)", "Chandamama (Telugu), February 1971, archive.org", "బేతాళ కథ",
            ["పట్టువదలని విక్రమార్కుడు చెట్టు వద్దకు తిరిగి వెళ్ళి, చెట్టు పై నుంచి శవాన్ని దించి భుజాన వేసుకుని, "
             "ఎప్పటి లాగే మౌనంగా శ్మశానం కేసి నడవసాగాడు.",
             "రాజుకీ విధంగా మౌనభంగం కలగగానే బేతాళుడు శవంతో సహా మాయమై తిరిగి చెట్టెక్కాడు."],
            "పట్టువదలని విక్రమార్కుడు చెట్టు వద్దకు తిరిగి వెళ్ళి"),
  visual="document: Chandamama Telugu, Feb 1971", search="Chandamama magazine", tag="chandamama")
B("చందమామ నైంటీన్ ఫార్టీ సెవెన్‌లో తెలుగులో మొదలైంది... నాగిరెడ్డి, చక్రపాణి పత్రిక.",
  "Chandamaama nineteen forty seven lo Telugulo modhalaindhi... Naagireddy, Chakrapaani pathrika.", 1, [
    S("a 1940s Madras printing press: a big black letterpress machine, stacks of freshly printed Telugu magazine "
      "pages, ink rollers", "the first issues coming off the press", "workers' hands, paper dust in light beams, "
      "wooden type cases", "medium wide, 35 mm lens", P="printing-press workers in 1940s white shirts and dhotis, "
      "seen from behind", Sx="a 1940s South Indian printing press hall", W=STILL, L="warm window light, dust beams",
      G=G_WARM, avoid="modern machines, readable logos, English text"),
], search="old printing press India", tag="chandamama")
B("వాళ్ళ ముంబై ఆఫీసులో... విక్రమ్ బేతాళ్ ఆరు వందల నలభై ఎపిసోడ్లు భద్రంగా ఉన్నాయట!",
  "Vaalla Mumbai officelo... Vikram Bethaal aaru vandhala nalabhai episodlu bhadhramgaa unnaayata!", 1, [
    S("tall shelves of old bound magazine volumes and illustration boards in a dim archive room",
      "decades of stories stored away", "dust, string-tied bundles, a desk lamp", "slow pan, 35 mm lens",
      P=NOBODY, Sx="a dim publishing archive room", W=STILL, L=LAMP, G=G_WARM, avoid="readable logos, English text",
      label="640"),
], search="magazine archive shelves", tag="chandamama")
CUR.update(P="a Kashmiri poet-scholar in his 50s in a woollen shawl and turban, writing with a reed pen", S=LIB,
           W=STILL, L=LAMP, G=G_WARM)
B("కానీ ఈ కథలు చందమామతో పుట్టలేదు. వీటి వయసు... దాదాపు వెయ్యేళ్ళు!",
  "Kaani ee kathalu Chandamaamatho puttaledhu. Veeti vayasu... dhaadhaapu veyyellu!", 1, [
    S("a birch-bark manuscript in Sharada script opened on a carved reading stand", "a thousand-year-old book",
      "brass lamp, ink pot, reed pens, a snowy Kashmir window", "close-up, 50 mm lens", P=NOBODY),
    P("birch bark manuscript Kashmir"),
], tag="somadeva")
B("పదకొండో శతాబ్దంలో కాశ్మీర్ కవి సోమదేవుడు... కథాసరిత్సాగరం అనే మహా గ్రంథం రాశాడు.",
  "Padhakondo shathaabdhamlo Kashmir kavi Somadhevudu... Kathaasarithsaagaram ane mahaa grantham raasaadu.", 1, [
    S("a Kashmiri poet writing on birch-bark by lamplight in a wooden room with a carved window", "the "
      "storyteller at work", "a deodar-wood lattice window, snow outside, a copper samovar", "medium shot, 50 mm"),
    P("Kathasaritsagara manuscript"),
], search="Kathasaritsagara", tag="somadeva")
B("అంటే... కథల నదులు కలిసే సముద్రం. అందులో ఇరవై ఐదు కథల గుత్తి... వేతాళ పంచవింశతి.",
  "Ante... kathala nadhulu kalise samudhram. Andhulo iravai aidhu kathala gutthi... Vethaala Panchavimshathi.", 1, [
    S("countless glowing rivers of light flowing out of an open manuscript into a dark sea of stars",
      "a sea made of stories", "tiny painted figures of kings, spirits and lovers floating in the streams",
      "wide dreamy shot, 24 mm lens", P=NOBODY, Sx="a dreamlike night sea", L=DIVINE, G=G_EPIC, label="25 కథలు"),
], tag="somadeva")
B("పండితుడు పెంజర్ మాటల్లో... ఇది పంచతంత్రం అంత ప్రసిద్ధి చెందిన, చాలా పాత సంకలనం.",
  "Pandithudu Penzer maatallo... idhi Panchathanthram antha prasiddhi chendhina, chaalaa paatha sankalanam.", 1, [
    P("Panchatantra manuscript painting"),
    S("an old palm-leaf manuscript bundle untied on a cloth, painted animal and king figures in the margins",
      "an ancient bestseller", "brass lamp, cloth wrappers, a wooden cover board", "top-down, 50 mm lens",
      P=NOBODY),
], tag="somadeva")
B("సోమదేవుడి కథ ప్రకారం, ఆ రాజు నగరం ప్రతిష్ఠానం... గోదావరి నది ఒడ్డున ఉంది.",
  "Somadhevudi katha prakaaram, aa raaju nagaram Prathishtaanam... Godhaavari nadhi odduna undhi.", 1,
  scene=MAP([(SRINAGAR, "కాశ్మీర్ (సోమదేవుడు)", 0.5), (PAITHAN, "ప్రతిష్ఠానం (పైఠాన్)", 2.5),
             (UJJAIN, "ఉజ్జయిని", 4.0)], [[72.5, 17.5], [80.5, 35.0]], [(SRINAGAR, PAITHAN, 1.8)]),
  visual="map: Kashmir to Pratishthana on the Godavari", search="Godavari river Paithan", tag="andhra")
B("ఈ రోజు దాని పేరు పైఠాన్. ఈ రాజుకు ఆంధ్రులతో సంబంధం ఉండొచ్చని... పెంజర్ అంటారు!",
  "Ee roju dhaani peru Paithan. Ee raajuku Aandhrulatho sambandham undochhani... Penzer antaaru!", 1, [
    P("Godavari river ghat"),
    S("the wide Godavari river at sunrise below an ancient Deccan city with stone ghats and temple towers",
      "an old Andhra capital on the river", "boats, bathing steps, a royal banner", "wide aerial-style shot, 24 mm",
      P="distant figures in dhotis and sarees at the ghats", Sx="Pratishthana on the Godavari, ancient Deccan",
      W=CLEAR, L=DAWN, G=G_WARM),
], tag="andhra")
B("పద్దెనిమిదో శతాబ్దంలో, జైపూర్ రాజు జైసింగ్ ఆజ్ఞతో... ఈ కథలు బ్రజ్ భాషలోకి వచ్చాయి.",
  "Padhdhenimidho shathaabdhamlo, Jaipur raaju Jaisingh aagnatho... ee kathalu Braj bhaashaloki vachhaayi.", 1, [
    P("Jaipur painting Rajput court"),
    S("an 18th-century Rajput court scholar copying a manuscript under a carved marble arch, a king listening",
      "the first translation", "miniature-painting colours, a hookah, cushions, a peacock fan", "medium shot, "
      "50 mm lens", P="an 18th-century Rajput king in a turban and jama, and a scholar in white",
      Sx="an 18th-century Jaipur palace hall"),
], tag="translations")
B("తర్వాత హిందీలో బైతాల్ పచీసీ అయ్యాయి. తెలుగు, తమిళం, కన్నడ, బెంగాలీ... ఎన్నో భాషల్లోకి వెళ్ళాయి.",
  "Tharvaatha Hindilo Baithaal Pacheesee ayyaayi. Telugu, Thamilam, Kannada, Bengali... enno bhaashalloki vellaayi.",
  1, [
    S("a pile of old printed storybooks in many Indian scripts on a wooden table, the same king-and-spirit "
      "picture on every cover", "one story, many languages", "Telugu, Tamil, Kannada, Bengali and Devanagari "
      "letters blurred, a brass lamp", "top-down, 35 mm lens", P=NOBODY, Sx=LIB, avoid="readable logos, English"),
], tag="translations")
CUR.update(P=f"{KING} on his throne", S=COURT, W=STILL, L=LAMP, G=G_MYST)
B("కథలో ఆ రాజు పేరు త్రివిక్రమసేనుడు. రోజూ అతని సభకు ఒక సన్యాసి వచ్చేవాడు.",
  "Kathalo aa raaju peru Thrivikramasenudu. Roju athani sabhaku oka sanyaasi vachhevaadu.", 1, [
    S(f"{KING} seated on a lion throne in a pillared hall as a thin ash-smeared mendicant bows before him",
      "the daily visit", "courtiers watching, brass lamps, a carved canopy", "wide shot, 35 mm lens",
      P="a thin ascetic in his 50s with matted hair, rudraksha beads and an ochre cloth, bowing"),
], tag="fruit")
B("అతని పేరు క్షాంతిశీలుడు. వచ్చిన ప్రతిసారీ... రాజు చేతిలో ఒక పండు పెట్టేవాడు.",
  "Athani peru Kshaanthisheeludu. Vachhina prathisaaree... raaju chethilo oka pandu pettevaadu.", 1, [
    S("a bony ascetic's hand placing a single round golden fruit into a king's ringed palm", "the gift",
      "close detail of rudraksha beads and gold rings", "macro close-up, 85 mm lens",
      P="an ascetic and a king, only hands visible"),
], tag="fruit")
B("రాజు ఆ పండును చూడకుండానే ఖజానా అధికారికి ఇచ్చేసేవాడు. అలా పదేళ్ళు గడిచాయి!",
  "Raaju aa pandunu choodakundaane khajaanaa adhikaariki ichhesevaadu. Alaa padhellu gadichaayi!", 1, [
    S("a treasurer tossing a fruit through a small window into a locked dark treasury room", "ten years of "
      "unopened gifts", "an iron-bound door, a heavy lock, keys on his belt", "medium shot, 35 mm lens",
      P="an elderly treasurer in a white turban and angavastram", label="10 ఏళ్ళు"),
], tag="fruit")
B("ఒక రోజు, తప్పించుకు వచ్చిన ఒక పెంపుడు కోతికి... రాజు ఆ పండు ఇచ్చాడు.",
  "Oka roju, thappinchuku vachhina oka pempudu kothiki... raaju aa pandu ichhaadu.", 1, [
    S("a small pet monkey with a jewelled collar grabbing a golden fruit from the king's hand", "the playful "
      "accident", "the throne hall, courtiers laughing, a broken leash", "medium close-up, 50 mm lens"),
], tag="fruit")
B("కోతి కొరకగానే పండు పగిలింది... లోపల మెరుస్తూ, వెలకట్టలేని రత్నం!",
  "Kothi korakagaane pandu pagilindhi... lopala merusthoo, velakattaleni rathnam!", 1, [
    S("a monkey biting into a golden fruit that splits open to reveal a blazing red jewel inside",
      "the jewel revealed", "sparks of red light, the king leaning forward in shock, fruit pulp", "macro close-up, "
      "85 mm lens", P=f"{KING} in the background, a pet monkey", v=(
          "a small monkey holds a golden fruit in both paws and bites it.",
          "the fruit cracks open and a brilliant red jewel inside catches the lamplight.",
          "the jewel falls to the floor, glowing; the monkey jumps back startled.",
          "slow push in on the fruit", "realistic fur and fruit pulp; the jewel glows softly",
          "a crunch, a chime, gasps of courtiers"), frm="still"),
], reveal=True, tag="fruit")
B("ఖజానా తెరిస్తే, పండ్లన్నీ కుళ్ళిపోయాయి. కానీ అక్కడ... రత్నాల కుప్ప మెరుస్తోంది!",
  "Khajaanaa theristhe, pandlannee kullipoyaayi. Kaani akkada... rathnaala kuppa merusthondhi!", 1,
  scene=CHECK("పదేళ్ళ కానుకల రహస్యం", [("పండ్లు: కుళ్ళిపోయాయి", False, 1.0), ("లోపల: రత్నాల కుప్ప", True, 3.0),
                                        ("సన్యాసి: ఏం కావాలి?", False, 5.0)]),
  visual="checklist: the treasury secret", search="ruby gemstone", tag="fruit")
B("సంతోషంతో రాజు ఆ రత్నాలన్నీ... ఖజానా అధికారికే బహుమతిగా ఇచ్చేశాడు!",
  "Santhoshamtho raaju aa rathnaalannee... khajaanaa adhikaarike bahumathigaa ichhesaadu!", 1, [
    S("a king pouring a heap of glowing jewels into the trembling hands of an astonished old treasurer",
      "the generous king", "rubies and emeralds sparkling, courtiers gasping", "medium close-up, 50 mm lens",
      P=f"{KING} and an elderly treasurer in a white turban"),
], tag="fruit")
B("సన్యాసి రహస్యంగా చెప్పాడు... నా మంత్ర సాధనకు ఒక వీరుడి సాయం కావాలి.",
  "Sanyaasi rahasyamgaa cheppaadu... naa manthra saadhanaku oka veerudi saayam kaavaali.", 1, [
    S("the mendicant whispering into the king's ear in an empty side chamber of the palace", "the secret request",
      "a single lamp, long shadows, the mendicant's eyes glinting", "tight two-shot, 50 mm lens",
      P=f"{KING} and a thin ash-smeared ascetic with matted hair"),
], tag="fruit")
B("కృష్ణపక్షం రాత్రి... శ్మశానంలో మర్రి చెట్టు కింద కలవమన్నాడు.",
  "Krishnapaksham raathri... shmashaanamlo marri chettu kinda kalavamannaadu.", 1, [
    S("a huge banyan tree in a cremation ground under a moonless sky, aerial roots hanging like ropes",
      "the meeting place", "smouldering pyres, mist", "wide shot, 24 mm lens", P=NOBODY, Sx=GROUND, W=NIGHT,
      L=PYRE, G=G_DARK),
    P("banyan tree night"),
], tag="fruit")
CUR.update(P=f"{KING} in a black cloak, sword in hand", S=GROUND, W=NIGHT, L=PYRE, G=G_DARK)
B("కథ ప్రకారం, ఆ రాత్రి రాజు నల్లని వస్త్రం కప్పుకుని... కత్తితో ఒంటరిగా బయలుదేరాడు.",
  "Katha prakaaram, aa raathri raaju nallani vasthram kappukuni... katthitho ontarigaa bayaludheraadu.", 1, [
    S(f"{KING} slipping out of a palace side gate at night, head wrapped in black cloth, sword drawn", "leaving "
      "alone", "torches far away, a sleeping guard", "medium wide, 35 mm lens", Sx="an ancient palace side gate"),
], tag="ground")
B("చితుల మంటలు, ఎముకలు, పుర్రెలు, నక్కల అరుపులు... అదో భయంకర శ్మశానం.",
  "Chithula mantalu, emukalu, purrelu, nakkala arupulu... adho bhayankara shmashaanam.", 1, [
    S(f"{KING} walking through a terrifying cremation ground lit by burning pyres", "the walk through horror",
      "bones and skulls in ash, jackals with glowing eyes, smoke", "wide tracking shot, 24 mm lens"),
    P("Indian painting cremation ground"),
], tag="ground")
B("సన్యాసి అన్నాడు... దక్షిణంగా వెళ్ళు. ఒక శింశుపా చెట్టుకు శవం వేలాడుతోంది, తీసుకురా.",
  "Sanyaasi annaadu... dhakshinamgaa vellu. Oka shimshupaa chettuku shavam vrelaaduthondhi, theesukuraa.", 1,
  scene=DOC("King Trivikramasena and the Mendicant", OS6 + ", ch. LXXV", "THE CORPSE ON THE TREE",
            ["King, if I have found favour in your eyes, go alone a long way from here towards the south, and you "
             "will find a simsapa tree. On it there is a dead man hanging up; go and bring him here."],
            "On it there is a dead man hanging up; go and bring him here."),
  visual="document: the mendicant's order", search="Kathasaritsagara", tag="ground")
B("రాజు చెట్టెక్కి తాడు తెంచాడు. శవం కింద పడగానే... బాధగా అరిచింది!",
  "Raaju chettekki thaadu thenchaadu. Shavam kinda padagaane... baadhagaa arichindhi!", 1, [
    S(f"{KING} on a branch of a twisted tree cutting a rope with his sword as a shrouded corpse drops", "the cut",
      "the rope snapping, ash flying up from the ground", "low angle, 24 mm lens", Sx=TREE),
], tag="ground")
B("బతికే ఉన్నాడేమో అని రాజు రుద్దితే... ఆ శవం భయంకరంగా పగలబడి నవ్వింది!",
  "Bathike unnaademo ani raaju rudhdhithe... aa shavam bhayankaramgaa pagalabadi navvindhi!", 1, [
    S(f"{VET} bursting into a wild laugh from a shrouded body lying in ash as {KING} recoils",
      "the demonic laugh", "eyes glowing white, ash swirling, pyres flaring", "low close shot, 35 mm lens",
      v=("a king kneels beside a shrouded body on the ash and rubs its arm.",
         "the body's eyes snap open, glowing white, and it throws its head back laughing.",
         "the king jumps back, sword up, as ash swirls around the laughing figure.",
         "handheld push in, then a quick pull back", "realistic cloth and ash; no gore; faces stay the same",
         "a wild echoing laugh, jackals howling, fire crackle")),
], reveal=True, tag="ground")
B("అప్పుడు రాజుకు అర్థమైంది... ఆ శవంలో ఒక భేతాళుడు దాగి ఉన్నాడని.",
  "Appudu raajuku ardhamaindhi... aa shavamlo oka Bhethaaludu dhaagi unnaadani.", 1, [
    S(f"{VET} as a ghostly grey shape inside the shrouded corpse, visible like smoke", "the spirit inside",
      "faint glow, mist, the tree behind", "medium close-up, 50 mm lens", P=VET, Sx=TREE, L=MOON),
], tag="ground")
B("ఈ భేతాళుడు యూరప్ రక్తపిశాచి కాదు... ధైర్యాన్ని మెచ్చుకునే చిలిపి ఆత్మ అని పెంజర్ అంటారు.",
  "Ee Bhethaaludu Europe rakthapishaachi kaadhu... dhairyaanni mechhukune chilipi aathma ani Penzer antaaru.", 1, [
    S(f"{VET} sitting cross-legged on a branch of the twisted tree, chin on hand, watching the king with amused "
      "eyes", "a mischievous spirit, not a monster", "mist, moonlight, a jackal below", "medium shot, 50 mm lens",
      P=VET, Sx=TREE, L=MOON),
], tag="vetala_nature")
B("శవం మళ్ళీ చెట్టుకే వేలాడింది. రాజు మళ్ళీ ఎక్కి, భుజాన వేసుకుని, మౌనంగా నడిచాడు.",
  "Shavam malli chettuke vrelaadindhi. Raaju malli ekki, bhujaana vesukuni, mounamgaa nadichaadu.", 1, [
    S(f"{KING} walking silently through mist with the shrouded corpse over his shoulder", "the silent walk",
      "pyres in the distance, footprints in ash", "wide tracking shot, 35 mm lens"),
], tag="frame")
B("అప్పుడు భేతాళుడు అన్నాడు... దారి అలుపు తెలియకుండా ఒక కథ చెప్తా, విను.",
  "Appudu Bhethaaludu annaadu... dhaari alupu theliyakundaa oka katha cheptha, vinu.", 1, [
    S(f"{VET} leaning from the king's shoulder to whisper in his ear, grinning", "the storyteller begins",
      "mist curling, a faint glow on both faces", "tight two-shot, 50 mm lens"),
], tag="frame")
B("షరతు ఒక్కటే. జవాబు తెలిసీ మౌనంగా ఉంటే తల ముక్కలు. మాట్లాడితే... నేను మాయం!",
  "Sharathu okkate. Javaabu thelisee mounamgaa unte thala mukkalu. Maatlaadithe... nenu maayam!", 1,
  scene=CHECK("భేతాళుడి షరతు", [("జవాబు తెలిసీ మౌనం: తల వంద ముక్కలు", False, 1.0),
                                 ("జవాబు చెప్తే: శవం మళ్ళీ చెట్టుపైకి", False, 3.0),
                                 ("నిజంగా తెలియకపోతే: మౌనం", True, 5.0)]),
  visual="checklist: the Vetala's rules", search="Vikram and the Vampire", tag=["curse", "covenant"])
B("ఆ రాత్రి భేతాళుడు చెప్పిన ఆరో కథే... ఈ తలలు మారిన కథ.",
  "Aa raathri Bhethaaludu cheppina aaro kathe... ee thalalu maarina katha.", 1, [
    S(f"{VET} raising one bony finger beside the king's head, eyes glowing", "story number six",
      "mist forming the faint shape of a temple in the air", "close-up, 50 mm lens", label="6వ కథ"),
], tag="somadeva")

# ================================================================ 2 THE TEMPLE
CUR.update(P=PILGRIMS, S=TOWN, W=CLEAR, L=GOLD, G=G_WARM)
B("కథ ప్రకారం, శోభావతి అనే నగరంలో... గౌరీదేవికి ఒక గొప్ప గుడి ఉండేది.",
  "Katha prakaaram, Shobhaavathi ane nagaramlo... Gaureedheviki oka goppa gudi undedhi.", 2, [
    S("a tall ancient Gauri temple with a carved shikhara rising above a temple town, flags on the spire",
      "the temple town", "a lake to the south, stone ghats, palm trees", "wide establishing shot, 24 mm lens"),
    P("Gauri goddess sculpture"),
], search="Parvati sculpture", tag="tale_open")
B("గుడికి దక్షిణాన గౌరీతీర్థం అనే సరస్సు. ఆషాఢ శుక్ల చతుర్దశి రోజు అక్కడ పెద్ద జాతర.",
  "Gudiki dhakshinaana Gaureetheertham ane sarassu. Aashaada shukla chathurdhashi roju akkada pedda jaathara.", 2, [
    S("a great festival crowd on the stone steps of a sacred lake, flowers floating, drums and flags",
      "the bathing festival", "oil lamps on leaf boats, a temple tower behind", "wide high angle, 24 mm lens",
      W=CLEAR, L=GOLD),
], tag="tale_open")
B("ప్రపంచం నలుమూలల నుంచి జనం... ఆ పవిత్ర స్నానానికి వచ్చేవారు.",
  "Prapancham nalumoolala nunchi janam... aa pavithra snaanaaniki vachhevaaru.", 2, [
    S("pilgrims wading into a sacred lake at dawn, hands folded, water pouring from brass pots",
      "the holy bath", "marigolds on the water, temple bells", "medium wide, 35 mm lens", L=DAWN),
    P("Indian pilgrims bathing ghat"),
], tag="tale_open")
B("బ్రహ్మస్థలం అనే ఊరి నుంచి... ధవళుడు అనే ఒక యువ చాకలి కూడా వచ్చాడు.",
  "Brahmasthalam ane oori nunchi... Dhavaludu ane oka yuva chaakali kooda vachhaadu.", 2, [
    S("a young washerman of 20 in a white dhoti arriving at the lake festival with a cloth bundle on his "
      "shoulder", "the hero arrives", "the crowd, flags, the lake shining", "medium shot, 50 mm lens",
      P="a young Indian washerman of 20, lean, white dhoti, cotton shawl, tilak"),
], tag="tale_open")
B("నీళ్ళలో... శుద్ధపటుడి కూతురు మదనసుందరిని చూశాడు. చంద్రుడినే మించిన అందం!",
  "Neellalo... Shuddhapatudi koothuru Madhanasundharini choosaadu. Chandhrudine minchina andham!", 2, [
    S(f"{MAD} standing knee-deep in a sacred lake, pouring water from a brass pot, glancing up shyly",
      "love at first sight", "wet cotton saree, marigolds on the water, morning light", "medium close-up, 85 mm",
      P=MAD, L=DAWN),
], tag="tale_open")
CUR.update(P=FAMILY, S=VILLAGE, W=CLEAR, L=SUN, G=G_WARM)
B("ఆ క్షణమే అతని మనసు పోయింది. ఇంటికి వెళ్ళి... తిండి కూడా మానేశాడు.",
  "Aa kshaname athani manasu poyindhi. Intiki velli... thindi kooda maanesaadu.", 2, [
    S("a lovesick young man lying on a rope cot, untouched food on a banana leaf beside him", "lovesick",
      "a mud-walled hut, cloths drying outside, his mother watching from the door", "medium shot, 35 mm lens",
      L="soft afternoon light through a doorway"),
], tag="tale_open")
B("అమ్మ అడిగితే నిజం చెప్పాడు. తండ్రి విమలుడు నవ్వి... ఇంత చిన్న విషయానికా బాధ? అన్నాడు.",
  "Amma adigithe nijam cheppaadu. Thandri Vimaludu navvi... intha chinna vishayaanikaa baadha? annaadu.", 2, [
    S("a smiling father in his 50s patting his lovesick son's shoulder in a village hut", "the father's comfort",
      "the mother beside them, a clay lamp, washing stones outside", "medium two-shot, 50 mm lens"),
], tag="tale_open")
B("మనం కులంలో, ఆస్తిలో, వృత్తిలో సమానం. శుద్ధపటుడు నాకు తెలుసు, అడుగుతాను.",
  "Manam kulamlo, aasthilo, vrutthilo samaanam. Shuddhapatudu naaku thelusu, adugudhaam.", 2,
  scene=DOC("The Marriage is Arranged", OS6 + ", ch. LXXX", "EQUAL FAMILIES",
            ["Suddhapata will give you his daughter, if I ask him. For we are equal to him in family, wealth and "
             "occupation. I know him and he knows me; so this is not a difficult matter for me to arrange."],
            "For we are equal to him in family, wealth and occupation."),
  visual="document: the father's promise", search="Kathasaritsagara", tag="tale_open")
B("మరుసటి రోజే మాట కుదిరింది. మంచి ముహూర్తంలో ధవళుడు, మదనసుందరిల పెళ్ళి జరిగింది.",
  "Marusati roje maata kudhirindhi. Manchi muhoorthamlo Dhavaludu, Madhanasundharila pelli jarigindhi.", 2, [
    S(f"a simple village wedding: {MAD} in a red cotton saree and a young man in white garlanding each other",
      "the wedding", "a small fire, turmeric, mango-leaf toran, relatives throwing rice", "medium shot, 50 mm",
      P=f"{MAD} and a young washerman of 20 in white, relatives around", L=GOLD),
    P("Indian village wedding painting"),
], tag="tale_open")
B("చూసిన క్షణమే ఆమె కూడా అతన్ని ప్రేమించింది. ఇద్దరూ సంతోషంగా కాపురం చేశారు.",
  "Choosina kshaname aame kooda athanni preminchindhi. Iddharoo santhoshamgaa kaapuram chesaaru.", 2, [
    S(f"{MAD} laughing while drying long cloths on a line with her young husband by the river", "happy days",
      "flat washing stones, a donkey, sunlit river", "wide shot, 35 mm lens",
      P=f"{MAD} and her young husband in a white dhoti"),
], tag="tale_open")
B("కథలో ఒక రోజు మదనసుందరి అన్నయ్య వచ్చాడు. చెల్లెలు ఆనందంగా ఎదురెళ్ళింది.",
  "Kathalo oka roju Madhanasundhari annayya vachhaadu. Chellelu aanandhamgaa edhurellindhi.", 2, [
    S(f"{MAD} running to greet her elder brother arriving at the village gate", "the brother arrives",
      "dust on the road, a cloth bag on his shoulder", "medium wide, 35 mm lens",
      P=f"{MAD} and her brother, a young man of 22 in a white dhoti and red shawl"),
], tag="brother")
B("నాన్న దుర్గాదేవి ఉత్సవం చేస్తున్నారు. చెల్లినీ, బావనీ పిలుచుకు రమ్మన్నారు.",
  "Naanna Dhurgaadhevi uthsavam chesthunnaaru. Chellinee, baavanee piluchuku rammannaaru.", 2, [
    S("a young man speaking to a family seated on mats outside a village hut, food served on leaves",
      "the invitation", "brass tumblers, a clay stove, children listening", "medium shot, 50 mm lens"),
], tag="brother")
CUR.update(P=f"{MAD}, her young husband and her brother walking together", S=ROAD, W=DUST, L=DAWN, G=G_WARM)
B("మరుసటి రోజు తెల్లవారుజామునే... ముగ్గురూ అత్తగారి ఊరికి బయలుదేరారు.",
  "Marusati roju thellavaarujaamune... mugguroo atthagaari ooriki bayaludheraaru.", 2, [
    S("three travellers walking on a dusty road at dawn towards a distant temple town", "the journey",
      "palm trees, fields, birds, long shadows", "wide shot from behind, 24 mm lens"),
], tag="brother")
B("శోభావతి దగ్గర దుర్గాదేవి పెద్ద గుడి కనిపించింది. ధవళుడికి భక్తి పొంగింది.",
  "Shobhaavathi dhaggara Dhurgaadhevi pedda gudi kanipinchindhi. Dhavaludiki bhakthi pongindhi.", 2, [
    S("a dark stone Durga temple with a tall tower appearing at a bend in the road", "the temple on the way",
      "red flags, a stone lion at the gate, crows", "wide shot, 35 mm lens", L=GOLD),
    P("Durga temple stone ancient"),
], tag="brother")
B("రండి, దేవిని దర్శించుకుందాం అన్నాడు. బావమరిది ఆపాడు... ఖాళీ చేతులతో ఎలా?",
  "Randi, dhevini dharshinchukundhaam annaadu. Baavamaridhi aapaadu... khaalee chethulatho elaa?", 2, [
    S("two young men talking at a temple gate, one pointing inside, the other raising empty palms", "the "
      "hesitation", "the young wife waiting under a tree", "medium shot, 50 mm lens"),
], tag="brother")
B("అయితే నేనొక్కడినే వెళ్తా, మీరు బయట ఉండండి... అని ధవళుడు లోపలికి వెళ్ళాడు.",
  "Ayithe nenokkadine veltha, meeru bayata undandi... ani Dhavaludu lopaliki vellaadu.", 2, [
    S("a young man in white walking alone into the dark doorway of a stone temple", "going in alone",
      "the bright day behind him, darkness ahead", "wide shot from behind, 35 mm lens",
      P="a young washerman of 20 in a white dhoti, from behind"),
], tag="brother")
CUR.update(P="a young washerman of 20 in a white dhoti, face in shadow", S=TEMPLE, W=STILL, L=LAMP, G=G_MYST)
B("లోపల పద్దెనిమిది చేతులతో... మహిషాసురుడిని కాలితో తొక్కిన దుర్గ విగ్రహం.",
  "Lopala padhdhenimidhi chethulatho... Mahishaasurudini kaalitho thokkina Dhurga vigraham.", 2, [
    P("Durga Slaying the Buffalo Demon Mahishasura"),
    S("a towering eighteen-armed black-stone Durga idol trampling the buffalo demon, lit by oil lamps",
      "the goddess in the dark", "garlands, a bronze bell on a chain, incense smoke", "low angle, 24 mm lens",
      P=NOBODY),
], search="Durga Mahishasuramardini sculpture", tag="temple")
B("అప్పుడు విధి ప్రేరణతో అతనికి ఒక వింత ఆలోచన వచ్చింది... నన్నే బలి ఇచ్చుకుంటే?",
  "Appudu vidhi preranatho athaniki oka vintha aalochana vachhindhi... nanne bali ichhukunte?", 2,
  scene=DOC("The Changed Heads", OS6 + ", ch. LXXX", "A STRANGE THOUGHT",
            ["People worship this goddess with various sacrifices of living creatures, so why should not I, to "
             "obtain salvation, appease her with the sacrifice of myself?"],
            "why should not I, to obtain salvation, appease her with the sacrifice of myself?"),
  visual="document: Dhavala's thought", search="Kathasaritsagara", tag="temple")
B("కథ ప్రకారం, ఎప్పుడో భక్తులు సమర్పించిన ఒక కత్తి... గర్భగుడిలో ఉంది.",
  "Katha prakaaram, eppudo bhakthulu samarpinchina oka katthi... garbhagudilo undhi.", 2, [
    S("an old curved sword lying among offerings at the feet of a Durga idol, lamplight on the blade",
      "the sword in the shrine", "flowers, kumkum, a brass plate, the bell chain above", "close-up, 50 mm lens",
      P=NOBODY),
], tag="temple")
B("జుట్టును గంట గొలుసుకు కట్టి... ఆ కత్తితో తన తలను తానే నరుక్కున్నాడు!",
  "Juttunu ganta golusuku katti... aa katthitho thana thalanu thaane narukkunnaadu!", 2, [
    S("a huge bronze temple bell swinging violently on its chain in the dark, a sword fallen on the floor below",
      "the moment told only by the swinging bell", "lamp flames bending, flower petals scattering, no body, no "
      "blood", "low angle, 35 mm lens", P=NOBODY, G=G_DARK, label="బలి"),
], reveal=True, tag="temple")
B("ఎంతసేపైనా రాలేదని బావమరిది లోపలికి వెళ్ళాడు. బావను అలా చూసి దిమ్మెరపోయాడు.",
  "Enthasepainaa raaledhani baavamaridhi lopaliki vellaadu. Baavanu alaa choosi dhimmerapoyaadu.", 2, [
    S("a young man in a red shawl frozen in shock at the temple doorway, looking at something on the floor",
      "the brother's shock", "only his face and the lamps visible, the floor out of frame", "medium close-up, "
      "85 mm lens", P="a young man of 22 in a white dhoti and red shawl"),
], tag="temple")
B("అతనూ అదే కత్తితో... అదే విధంగా తన తల నరుక్కున్నాడు!",
  "Athanoo adhe katthitho... adhe vidhamgaa thana thala narukkunnaadu!", 2, [
    S("the bronze temple bell swinging again in the dark, two shadows on the wall, the sword glinting",
      "the second sacrifice, shown only by the bell", "petals, smoke, lamp flames, no body, no blood",
      "close-up on the bell, 50 mm lens", P=NOBODY, G=G_DARK),
], tag="temple")
B("బయట మదనసుందరి ఒంటరిగా ఎదురుచూస్తోంది. ఇద్దరూ ఎంతకీ రావడం లేదు...",
  "Bayata Madhanasundhari ontarigaa edhuruchoosthondhi. Iddharoo enthakee raavadam ledhu...", 2, [
    S(f"{MAD} waiting alone under a tree outside the temple, worry growing on her face", "the waiting",
      "the dark temple doorway, crows, the sun going down", "medium shot, 50 mm lens", P=MAD, Sx=ROAD, L=GOLD,
      G=G_WARM),
], tag="temple")

# ================================================================ 3 THE BOON AND THE MISTAKE
CUR.update(P=MAD, S=TEMPLE, W=STILL, L=LAMP, G=G_MYST)
B("కంగారుగా లోపలికి వెళ్ళింది. భర్త, అన్న... ఇద్దరూ నేలపై నిర్జీవంగా!",
  "Kangaarugaa lopaliki vellindhi. Bhartha, anna... iddharoo nelapai nirjeevamgaa!", 3, [
    S(f"{MAD} stopping in horror in the temple doorway, hands over her mouth", "the discovery",
      "only her face lit by lamps, the floor out of frame, no blood", "medium close-up, 85 mm lens"),
], tag="prayer")
B("అయ్యో, ఇదేంటి? నేను నాశనమయ్యాను! అంటూ నేలపై కుప్పకూలింది.",
  "Ayyo, idhenti? Nenu naashanamayyaanu! antoo nelapai kuppakoolindhi.", 3, [
    S(f"{MAD} collapsing to her knees on the stone floor in grief", "the collapse",
      "scattered flowers, a fallen lamp, her bangles broken", "high angle, 35 mm lens"),
], tag="prayer")
B("లేచి దేవిని నిలదీసింది... నీ భక్తురాలిని కదా, నా అన్ననూ, భర్తనూ ఎందుకు తీసుకున్నావు?",
  "Lechi dhevini niladheesindhi... nee bhaktharaalini kadhaa, naa annanoo, bharthanoo endhuku theesukunnaavu?", 3, [
    S(f"{MAD} standing before the towering Durga idol, arms raised, crying out", "questioning the goddess",
      "tears, lamp smoke rising, the idol's calm face above", "low angle from behind her, 24 mm lens"),
    P("Durga goddess bronze sculpture"),
], tag="prayer")
B("శివుడి సగం శరీరం నువ్వు... ఆడవాళ్ళకు దిక్కు నువ్వే కదా తల్లీ?",
  "Shivudi sagam shareeram nuvvu... aadavaallaku dhikku nuvve kadhaa thallee?", 3, [
    P("Ardhanarishvara Shiva Parvati sculpture"),
    S("a carved stone Ardhanarishvara figure, half Shiva half Parvati, in a temple niche lit by one lamp",
      "half the body of Shiva", "flowers, smoke, carved details", "close-up, 50 mm lens", P=NOBODY),
], search="Ardhanarishvara sculpture", tag="prayer")
B("ఆమె వేడుకుంది... ఏ జన్మలోనైనా, వీళ్ళిద్దరే నా భర్త, నా అన్న కావాలి.",
  "Aame vedukundhi... e janmalonainaa, veelliddhare naa bhartha, naa anna kaavaali.", 3,
  scene=CHECK("మదనసుందరి వేడుకోలు", [("ప్రతి జన్మలో ఇతనే భర్త", True, 1.0), ("ప్రతి జన్మలో ఇతనే అన్న", True, 3.0),
                                       ("ఈ జన్మ ఇక వద్దు", False, 5.0)]),
  visual="checklist: her prayer", search="Durga goddess painting", tag="prayer")
B("కథ ప్రకారం, ఆమె కూడా తన ప్రాణం తీసుకోబోయింది... సరిగ్గా అప్పుడే...",
  "Katha prakaaram, aame kooda thana praanam theesukobooyindhi... sariggaa appude...", 3, [
    S(f"{MAD} standing under an ashoka tree outside the temple at dusk, head bowed in despair", "the darkest "
      "moment", "red ashoka flowers falling, the temple behind, no rope shown", "wide shot, 35 mm lens",
      Sx="the courtyard of an ancient Durga temple with an ashoka tree", L=GOLD),
], tag="prayer")
B("ఆకాశం నుంచి ఒక గొంతు వినిపించింది... తొందరపడకు బిడ్డా!",
  "Aakaasham nunchi oka gonthu vinipinchindhi... thondharapadaku biddaa!", 3, [
    S(f"golden divine light bursting down through the clouds onto {MAD} in a temple courtyard", "the voice from "
      "the sky", "petals lifting in the light, the temple tower glowing", "wide low angle, 24 mm lens",
      Sx="the courtyard of an ancient Durga temple with an ashoka tree", W="clouds parting at dusk", L=DIVINE,
      G=G_EPIC, v=("a young woman stands with bowed head in a temple courtyard at dusk.",
                   "the clouds part and a shaft of golden light pours down around her; petals rise.",
                   "she lifts her face to the light, eyes wide, hands opening.",
                   "slow tilt up from her to the sky", "realistic light rays, cloth and petals; her face stays the "
                   "same", "a deep divine hum, wind, a single bell"), frm="still"),
], reveal=True, tag="boon")
B("నీ ధైర్యం నాకు నచ్చింది. తలలను వాళ్ళ శరీరాలకు అతికించు... ఇద్దరూ బతుకుతారు.",
  "Nee dhairyam naaku nachhindhi. Thalalanu vaalla shareeraalaku athikinchu... iddharoo bathukuthaaru.", 3, [
    S("the face of the goddess Durga glowing gently in the golden clouds, calm and kind", "the boon",
      "eighteen arms faint in the light, a lotus, divine haze", "wide dreamy shot, 35 mm lens",
      P="the goddess Durga as divine light in the clouds", Sx="golden clouds above a temple", L=DIVINE, G=G_EPIC),
], tag="boon")
B("కథలో ఇది దేవి వరం. ఆ గ్రంథంలో దేవి మాటలు... సరిగ్గా ఇలాగే ఉన్నాయి.",
  "Kathalo idhi dhevi varam. Aa granthamlo dhevi maatalu... sariggaa ilaage unnaayi.", 3,
  scene=DOC("The Changed Heads", OS6 + ", ch. LXXX", "THE BOON",
            ["Do not act rashly, my daughter! I am pleased with the exceeding courage which thou hast displayed, "
             "though a mere girl: join the heads of thy husband and thy brother to their bodies, and by virtue "
             "of my favour they shall both rise up alive."],
            "join the heads of thy husband and thy brother to their bodies"),
  visual="document: the goddess's boon", search="Kathasaritsagara", tag="boon")
B("ఆనందంతో మదనసుందరి లోపలికి పరిగెత్తింది. కానీ ఆ కంగారులో...",
  "Aanandhamtho Madhanasundhari lopaliki parigetthindhi. Kaani aa kangaarulo...", 3, [
    S(f"{MAD} running back into the dark temple, her saree flying, lamps flickering", "the rush",
      "petals scattering, motion blur", "tracking shot, 35 mm lens"),
], tag="swap")
B("చూసుకోకుండా... భర్త తలను అన్న శరీరానికి, అన్న తలను భర్త శరీరానికి అతికించింది!",
  "Choosukokundaa... bhartha thalanu anna shareeraaniki, anna thalanu bhartha shareeraaniki athikinchindhi!", 3, [
    S(f"{MAD}'s trembling hands in the lamplight, golden light gathering between them", "the mistake",
      "her bangles, the cloth, the shadows of two figures on the floor, nothing graphic", "macro close-up, "
      "85 mm lens", label="పొరపాటు!"),
], reveal=True, tag="swap")
B("క్షణంలో ఇద్దరూ లేచి కూర్చున్నారు. ఒక్క గాయం గుర్తు కూడా లేదు!",
  "Kshanamlo iddharoo lechi koorchunnaaru. Okka gaayam gurthu kooda ledhu!", 3, [
    S("two young men rising from the temple floor in a swirl of golden light, unhurt", "the return to life",
      "the Durga idol behind, the bell still, petals in the air", "medium wide, 35 mm lens", P=YOUTHS,
      label="ప్రాణం!", hero=True, v=(
          "two young men lie still on a lamp-lit temple floor in a ring of golden light.",
          "the light flares and both men take a sharp breath and sit up.",
          "they stand and look at each other, confused, as the light fades.",
          "slow orbit around the two men", "realistic bodies, cloth and light; no wounds; faces stay the same",
          "a rising divine hum, a gasp, a temple bell"), frm="still"),
], tag="swap")
B("కానీ తలలు మారిపోయాయి. శరీరాలు... ఒకరివి ఇంకొకరికి కలిసిపోయాయి.",
  "Kaani thalalu maaripoyaayi. Shareeraalu... okarivi inkokariki kalisipoyaayi.", 3, [
    S("two young men looking down at their own hands and bodies in disbelief", "the strange new bodies",
      "one tall and dark, one shorter and fair, each touching his own neck", "medium two-shot, 50 mm lens",
      P=YOUTHS),
], tag="swap")
B("జరిగిందంతా చెప్పుకుని, దేవికి మొక్కి... ముగ్గురూ మళ్ళీ ప్రయాణం సాగించారు.",
  "Jarigindhanthaa cheppukuni, dheviki mokki... mugguroo malli prayaanam saaginchaaru.", 3, [
    S("three travellers walking out of the temple into the golden evening, one woman between two men",
      "leaving the temple", "long shadows, the temple tower behind", "wide shot from behind, 24 mm lens",
      P=f"{MAD} and two young men in white", Sx=ROAD, L=GOLD, G=G_WARM),
], tag="swap")
B("దారిలో నడుస్తుంటే... మదనసుందరికి తను చేసిన పొరపాటు అర్థమైంది!",
  "Dhaarilo nadusthunte... Madhanasundhariki thanu chesina porapaatu ardhamaindhi!", 3, [
    S(f"{MAD} stopping on the road, staring from one man to the other in sudden horror", "the realisation",
      "the two men walking ahead unaware, dust in golden light", "medium close-up, 85 mm lens", Sx=ROAD, L=GOLD),
], reveal=True, tag="swap")
B("ఎవరి పక్కన నడవాలి? ఎవరు భర్త? ఆమె పూర్తిగా అయోమయంలో పడిపోయింది.",
  "Evari pakkana nadavaali? Evaru bhartha? Aame poorthigaa ayomayamlo padipoyindhi.", 3, [
    S(f"{MAD} alone at a fork in the road, the two men waiting on two different paths", "the impossible choice",
      "a lone tree, dust, the sun setting between the paths", "wide symmetrical shot, 35 mm lens", Sx=ROAD,
      L=GOLD, G=G_WARM),
], tag="swap")
B("ఒకడికి భర్త తల, అన్న శరీరం. ఇంకొకడికి అన్న తల, భర్త శరీరం.",
  "Okadiki bhartha thala, anna shareeram. Inkokadiki anna thala, bhartha shareeram.", 3,
  scene=SPLIT("Indian sculpture head of a young man", "భర్త తల + అన్న శరీరం", "Indian sculpture male torso",
              "అన్న తల + భర్త శరీరం"),
  visual="split: the two mixed men", search="Indian sculpture head", tag="swap")

# ================================================================ 4 THE ANSWER
CUR.update(P=f"{KING} carrying a shrouded corpse on his shoulder", S=GROUND, W=NIGHT, L=PYRE, G=G_DARK)
B("భేతాళుడు అడిగాడు... రాజా, ఈ ఇద్దరిలో ఆమె భర్త ఎవరు? తెలిసీ చెప్పకపోతే శాపం!",
  "Bhethaaludu adigaadu... Raajaa, ee iddharilo aame bhartha evaru? Thelisee cheppakapothe shaapam!", 4, [
    S(f"{VET} leaning over {KING}'s shoulder, one bony finger raised, grinning in the firelight", "the question",
      "pyres glowing, mist, the king's jaw tight", "tight two-shot, 50 mm lens", label="భర్త ఎవరు?"),
], tag="riddle")
B("మీరైతే ఏం చెప్తారు? ఒక్క క్షణం వీడియో ఆపి... ఆలోచించండి.",
  "Meeraithe em chepthaaru? Okka kshanam video aapi... aalochinchandi.", 4, [
    S("a single oil lamp flame burning steadily in total darkness", "a pause to think",
      "smoke curling slowly, nothing else", "extreme close-up, 85 mm lens", P=NOBODY, Sx="a pure black void with nothing in it",
      L="a single small flame", G=G_MYST),
], tag="riddle")
B("రాజు ఒక్క క్షణం కూడా ఆగలేదు. ఆయన జవాబు...",
  "Raaju okka kshanam kooda aagaledhu. Aayana javaabu...", 4, [
    S(f"{KING} looking straight ahead with calm certainty, firelight on one side of his face", "the instant answer",
      "the spirit's glowing eyes beside him", "close-up, 85 mm lens"),
], tag="answer")
B("భర్త తల ఎవరి మీద ఉందో... అతనే ఆమె భర్త!",
  "Bhartha thala evari meedha undho... athane aame bhartha!", 4, [
    S("a golden glowing outline of a man's head floating above a dark silhouette of a body", "head decides",
      "a soft spotlight, swirling mist", "symbolic medium shot, 50 mm lens", P=NOBODY,
      Sx="a dark symbolic void", L=DIVINE, G=G_MYST, label="తలే ముఖ్యం"),
], reveal=True, tag="answer")
B("ఎందుకంటే... శరీర భాగాల్లో తలే ప్రధానం. మనిషి గుర్తింపు తలలోనే ఉంది.",
  "Endhukante... shareera bhaagaallo thale pradhaanam. Manishi gurthimpu thalalone undhi.", 4,
  scene=DOC("King Trivikramasena and the Mendicant", OS6 + ", ch. LXXX", "THE KING'S ANSWER",
            ["That one of the two, on whom her husband's head was fixed, was her husband, for the head is the "
             "chief of the limbs, and personal identity depends upon it."],
            "for the head is the chief of the limbs, and personal identity depends upon it."),
  visual="document: the king's answer", search="Kathasaritsagara", tag="answer")
B("జవాబు సరైనదే. కానీ రాజు నోరు విప్పాడు... అంతే, భేతాళుడు మాయం!",
  "Javaabu sarainadhe. Kaani raaju noru vippaadu... anthe, Bhethaaludu maayam!", 4, [
    S("a shrouded corpse flying off a king's shoulder into the night towards a twisted tree", "the escape",
      "a trail of mist and embers, the king reaching out", "wide low angle, 24 mm lens", v=(
          "a king walks with a shrouded corpse over his shoulder through mist.",
          "the corpse suddenly lifts off his shoulder and flies up into the dark.",
          "it swoops to a twisted tree far away and hangs from a branch again.",
          "camera whips up following the corpse, then holds wide", "realistic cloth, mist and embers; no gore",
          "a whoosh, a fading laugh, an owl")),
], reveal=True, tag="covenant")
B("మళ్ళీ ఆ శింశుపా చెట్టుకే వేలాడాడు. రాజు విసుగు లేకుండా మళ్ళీ వెనక్కి నడిచాడు.",
  "Malli aa shimshupaa chettuke vrelaadaadu. Raaju visugu lekundaa malli venakki nadichaadu.", 4, [
    S(f"{KING} walking back towards the far tree with steady steps, sword in hand", "never giving up",
      "pyres, mist, the corpse hanging far away", "wide shot from behind, 24 mm lens", Sx=TREE),
], tag="covenant")
CUR.update(P=NOBODY, S=LIB, W=STILL, L=LAMP, G=G_WARM)
B("కానీ ఇక్కడే అసలు ట్విస్ట్... ఈ కథకు అన్ని పుస్తకాల్లో ఒకే జవాబు లేదు!",
  "Kaani ikkade asalu twist... ee kathaku anni pusthakaallo oke javaabu ledhu!", 4, [
    S("several old books in different scripts open side by side on a long table, the same painted scene in each",
      "many versions", "Devanagari, Tamil, Persian and English pages, a brass lamp", "slow pan, 35 mm lens",
      label="ట్విస్ట్"),
    P("Persian manuscript Tutinama"),
], tag="versions")
B("రిచర్డ్ బర్టన్ ఇంగ్లీష్‌లో రాసిన వెర్షన్‌లో... భేతాళుడే రాజుతో వాదిస్తాడు.",
  "Richard Burton Englishlo raasina versionlo... Bhethaaludu raajutho vaadhisthaadu.", 4, [
    S(f"{VET} arguing animatedly on the king's shoulder, waving bony hands", "the spirit disagrees",
      "the king's annoyed face, pyres, mist", "tight two-shot, 50 mm lens",
      P=f"{KING} carrying {VET}", Sx=GROUND, W=NIGHT, L=PYRE, G=G_DARK),
], tag="burton")
B("భార్య తలది కాదు... శరీరానిది అంటాడు ఆ భేతాళుడు. ఆత్మ కడుపులో ఉంటుందట!",
  "Bhaarya thaladhi kaadhu... shareeraanidhi antaadu aa Bhethaaludu. Aathma kadupulo untundhata!", 4, [
    S("a glowing light in the chest of a dark human silhouette, a dim skull-shaped outline above", "the body "
      "argument", "mist, a soft spotlight", "symbolic medium shot, 50 mm lens", Sx="a dark symbolic void",
      L=DIVINE, G=G_MYST),
], tag="burton")
B("బర్టన్ కథలో గుడే లేదు. అడవి దొంగలు తలలు నరికితే... భర్త నేర్పిన మంత్రంతో భార్య బతికిస్తుంది.",
  "Burton kathalo gude ledhu. Adavi dhongalu thalalu narikithe... bhartha nerpina manthramtho bhaarya bathikisthundhi.",
  4, [
    S("a young woman in a forest at dusk tying a magic thread around a sleeping man's neck, whispering a mantra",
      "Burton's version", "a hollow tree, dropped bows and arrows, fading light, no blood", "medium shot, 50 mm",
      P="a young Indian woman in a simple saree", Sx="a dark ancient Indian forest at dusk", L=GOLD, G=G_MYST),
], tag="burton")
B("పెంజర్ ప్రకారం బర్టన్ పుస్తకం అనువాదం కాదు... సొంత కల్పనలు కలిపిన స్వేచ్ఛా రూపం.",
  "Penzer prakaaram Burton pusthakam anuvaadham kaadhu... sontha kalpanalu kalipina swechhaa roopam.", 4, [
    S("a Victorian explorer's writing desk with a quill, an oil lamp, a map of India and a stack of manuscripts",
      "the free adaptation", "ink blots, a pith helmet on a chair", "medium close-up, 50 mm lens",
      Sx="a 19th-century English study", avoid="readable text, real faces, portraits"),
], tag="burton")
B("తమిళ వెర్షన్‌లో జవాబే మారిపోతుంది. ఆమెను చూడగానే భార్యలా చూసుకున్నవాడే భర్త!",
  "Thamila versionlo javaabe maaripothundhi. Aamenu choodagaane bhaaryalaa choosukunnavaade bhartha!", 4,
  scene=SPLIT("Sanskrit manuscript", "సంస్కృతం: తల", "Tamil palm leaf manuscript", "తమిళం: ప్రేమ చూపినవాడు"),
  visual="split: Sanskrit answer vs Tamil answer", search="Tamil palm leaf manuscript", tag="tamil")
B("హిందీ వెర్షన్‌లో అన్న బదులు స్నేహితుడు. అతను ఎందుకు ప్రాణం తీసుకున్నాడో వింటే షాక్!",
  "Hindi versionlo anna badhulu snehithudu. Athanu endhuku praanam theesukunnaado vinte shock!", 4, [
    S("a young man standing frozen in a temple doorway, fear of the world's judgement on his face",
      "the friend's dread", "lamps, the dark sanctum, his shadow long", "medium close-up, 85 mm lens",
      P="a young man of 22 in a white dhoti and shawl", Sx=TEMPLE, L=LAMP, G=G_MYST),
], tag="hindi")
B("అతని భార్య కోసం నేనే చంపానని లోకం అంటుంది. ఆ అవమానం కంటే... చావే మేలు.",
  "Athani bhaarya kosam nene champaanani lokam antundhi. Aa avamaanam kante... chaave melu.", 4, [
    S("a crowd of villagers pointing accusing fingers, imagined as dark shadows on a temple wall",
      "the feared gossip", "flickering lamp shadows, whispers", "wide shot, 35 mm lens",
      Sx="a temple wall with shadows", L=LAMP, G=G_DARK),
], tag="hindi")
B("పర్షియన్, టర్కిష్ తూతీనామా కథల్లో... చాకలి బదులు యువరాజు, అన్న బదులు పూజారి!",
  "Persian, Turkish Thootheenaamaa kathallo... chaakali badhulu yuvaraaju, anna badhulu poojaari!", 4, [
    P("Tutinama manuscript painting"),
    S("a Mughal-style miniature painting page of a parrot telling stories to a lady, gold borders", "the "
      "Tales of a Parrot", "floral margins, Persian script blurred", "top-down, 50 mm lens"),
], search="Tutinama painting", tag="tuti")
B("ఒకే కథ... కానీ ప్రతి భాషలో ఒక కొత్త జవాబు, ఒక కొత్త నైతిక ప్రశ్న!",
  "Oke katha... kaani prathi bhaashalo oka kotha javaabu, oka kotha naithika prashna!", 4,
  scene=CHECK("ఒక ప్రశ్న, ఎన్నో జవాబులు", [("సంస్కృతం (సోమదేవుడు): తల ఉన్నవాడే భర్త", True, 0.8),
                                             ("బర్టన్ భేతాళుడు: శరీరం ఉన్నవాడే", False, 2.6),
                                             ("తమిళం: ముందు భార్యగా చూసినవాడే", True, 4.4)]),
  visual="checklist: one riddle, many answers", search="Kathasaritsagara", tag=["answer", "burton", "tamil"])

# ================================================================ 5 AROUND THE WORLD
CUR.update(P="a European writer in his 60s in a 1940s suit, seen only from behind", S=STUDY, W=STILL,
           L="soft grey window light and a desk lamp", G=G_MYST)
B("ఈ తలల కథ భారతదేశం దాటి... యూరప్ దాకా ప్రయాణించింది.",
  "Ee thalala katha Bhaarathadhesham dhaati... Europe dhaakaa prayaaninchindhi.", 5, [
    S("an old map of the world with a glowing golden line travelling from India across Persia to Europe",
      "the story travels", "sailing ships, caravans drawn in the margins", "top-down, 35 mm lens", P=NOBODY,
      Sx="an antique world map on a table", L=LAMP, G=G_WARM),
], tag="mann")
B("జర్మన్ మహాకవి గోథే కూడా... తన లెజెండ్ కవితలో ఈ కథను వాడుకున్నాడని పెంజర్ అంటారు.",
  "German mahaakavi Goethe kooda... thana Legende kavithalo ee kathanu vaadukunnaadani Penzer antaaru.", 5, [
    S("a quill pen and an open leather-bound book of German verse beside a candle in a dark study",
      "the poet's borrowing", "ink pot, dried flowers, an old map of India pinned to the wall", "close-up, 50 mm",
      P=NOBODY, avoid="readable text, real faces, portraits"),
], tag="goethe")
B("అందులో ఒక కొడుకు తొందరలో... తల్లి తలను ఇంకో స్త్రీ శరీరానికి అతికిస్తాడు!",
  "Andhulo oka koduku thondharalo... thalli thalanu inko sthree shareeraaniki athikisthaadu!", 5, [
    S("a young Indian man by the Ganges at dusk, frozen in horror as a woman rises before him, divine light "
      "around her", "Goethe's version of the mistake", "the river, a fallen water pitcher, temple silhouettes, "
      "no blood", "medium wide, 35 mm lens", P="a young Brahmin man in a dhoti and a woman in a white saree",
      Sx="the banks of the Ganges at dusk", L=GOLD, G=G_MYST),
], tag="goethe")
B("జర్మన్ రచయిత థామస్ మాన్... దీని మీద ఒక పూర్తి నవల రాశాడు.",
  "German rachayitha Thomas Mann... dheeni meedha oka poorthi navala raasaadu.", 5, [
    S("a writer seen from behind at a desk, typing under a lamp, an Indian bronze figure on the shelf",
      "the novelist at work", "rain on the window, stacks of books on India", "over-the-shoulder, 35 mm lens",
      avoid="the writer's face, real likeness, readable text"),
], tag="mann")
B("పేరు... ది ట్రాన్స్‌పోజ్డ్ హెడ్స్. అంటే మారిన తలలు. ఉపశీర్షిక... ఒక భారతీయ ఐతిహ్యం.",
  "Peru... The Transposed Heads. Ante maarina thalalu. Upasheershika... oka Bhaaratheeya aithihyam.", 5, [
    P("The Transposed Heads Thomas Mann book"),
    S("a 1940s hardback book with a plain cloth cover lying on a desk beside a brass lamp", "the novel",
      "a pair of round spectacles, a fountain pen", "close-up, 50 mm lens", P=NOBODY,
      avoid="readable titles, logos, real faces"),
], tag="mann")
B("నైంటీన్ ఫార్టీ వన్‌లో దాని ఇంగ్లీష్ అనువాదం... లండన్, అమెరికాల్లో విడుదలైంది.",
  "Nineteen forty one lo dhaani English anuvaadham... London, Americaallo vidudhalaindhi.", 5, [
    S("a 1940s bookshop window with stacks of new hardback novels, rain outside", "the book arrives",
      "a bicycle, umbrellas, warm light inside", "medium wide, 35 mm lens", P="1940s passers-by, from behind",
      Sx="a 1940s London street bookshop", W="steady evening rain", L="warm shop light", avoid="readable signs, logos"),
], tag="mann")
B("మొదటి పేజీలో అంకితం... భారత విద్యల పండితుడు హైన్రిచ్ జిమ్మర్‌కు.",
  "Modhati pejeelo ankitham... Bhaaratha vidhyala pandithudu Heinrich Zimmerku.", 5,
  scene=DOC("The Transposed Heads (1941)", "Thomas Mann, tr. H. T. Lowe-Porter, Secker & Warburg, archive.org",
            "TO HEINRICH ZIMMER", ["To HEINRICH ZIMMER, THE GREAT INDIAN SCHOLAR, Returned with thanks",
                                   "This translation first published in U.S.A. by Alfred Knopf, Inc. June 6, 1941. "
                                   "First published in England July, 1941."],
            "To HEINRICH ZIMMER, THE GREAT INDIAN SCHOLAR, Returned with thanks"),
  visual="document: Mann's dedication", search="Thomas Mann book", tag="mann")
B("మాన్ కథలో ఇద్దరు స్నేహితులు... నందుడు, శ్రీదామన్. అమ్మాయి పేరు సీత.",
  "Mann kathalo iddharu snehithulu... Nandhudu, Shreedhaaman. Ammaayi peru Seetha.", 5, [
    S("two young Indian friends sitting by a river under a tree, one thin and scholarly, one strong and "
      "sun-browned", "the two friends", "a village of Kosala, cows, a temple in the distance", "medium wide, "
      "35 mm lens", P=YOUTHS, Sx="an ancient north Indian riverside village", W=CLEAR, L=GOLD, G=G_WARM),
], tag="mann")
CUR.update(P="Indian stage actors in folk costume and masks", S=STAGE, W=STILL, L="warm stage spotlights",
           G=G_WARM)
B("ఆ తర్వాత ఈ కథ మళ్ళీ భారతదేశానికి తిరిగొచ్చింది... ఒక కన్నడ నాటకంగా!",
  "Aa tharvaatha ee katha malli Bhaarathadheshaaniki thirigochhindhi... oka Kannada naatakamgaa!", 5, [
    S("an Indian theatre stage lit by spotlights, a white half-curtain held up by two actors", "the play begins",
      "a narrator with cymbals, folk drums, masks hanging at the side", "wide shot from the audience, 24 mm"),
    P("Indian folk theatre Yakshagana"),
], tag="karnad")
B("గిరీష్ కర్నాడ్ రాసిన ప్రసిద్ధ నాటకం... హయవదన.",
  "Gireesh Karnaad raasina prasiddha naatakam... Hayavadhana.", 5, [
    S("an actor in a horse-head mask standing in a spotlight on a dark stage", "Hayavadana, the horse-headed man",
      "a painted backdrop, a drum, mist on the stage floor", "medium shot, 50 mm lens", label="హయవదన"),
], tag="karnad")
B("ఆయనే రాశారు... ఈ కథ వేతాళ పంచవింశతిది, మాన్ నవల నుంచి చాలా తీసుకున్నానని.",
  "Aayane raasaaru... ee katha Vethaala Panchavimshathidhi, Mann navala nunchi chaalaa theesukunnaanani.", 5, [
    S("an old typed play script with handwritten notes lying on a wooden table under a lamp", "the author's note",
      "a pencil, a teacup, a folk mask beside it", "close-up, 50 mm lens", P=NOBODY,
      avoid="readable text, real faces, logos"),
], tag="karnad")
B("అందులో దేవదత్తుడు మేధావి, కపిలుడు బలశాలి. ఇద్దరి మధ్య... పద్మిని.",
  "Andhulo Dhevadhatthudu medhaavi, Kapiludu balashaali. Iddhari madhya... Padhmini.", 5, [
    S("three actors on a stage: a thin poet, a muscular wrestler and a young woman between them", "the triangle",
      "spotlights, a white curtain, a folk backdrop", "medium wide, 35 mm lens"),
], tag="karnad")
B("పద్మిని తలలు మార్చాక... దేవదత్తుడి తలకు కపిలుడి శరీరం వచ్చింది.",
  "Padhmini thalalu maarchaaka... Dhevadhatthudi thalaku Kapiludi shareeram vachhindhi.", 5, [
    S("the poet-actor flexing a strong arm in surprise while the wrestler-actor holds a book, both confused",
      "the swapped play", "comic stage lighting, the young woman laughing", "medium shot, 50 mm lens"),
], tag="karnad")
B("మొదట ఆమెకు ఇద్దరిలోని బెస్ట్ దొరికిందనిపించింది. కానీ నెమ్మదిగా...",
  "Modhata aameku iddharilooni best dhorikindhanipinchindhi. Kaani nemmadhigaa...", 5, [
    S("the young woman actor smiling at centre stage between the two men, a spotlight on her", "the happy illusion",
      "the curtain behind, petals", "medium close-up, 85 mm lens"),
], tag="karnad")
B("తలలు మళ్ళీ పాత స్వభావానికే మారాయి. శరీరాలు గతాన్ని గుర్తుంచుకున్నాయి!",
  "Thalalu malli paatha swabhaavaanike maaraayi. Shareeraalu gathaanni gurthunchukunnaayi!", 5, [
    S("the poet-actor alone in a spotlight looking at his own hands, haunted", "the body remembers",
      "a dim stage, a shadow of the other man behind him", "close-up, 85 mm lens", L="a single cold spotlight",
      G=G_MYST),
], reveal=True, tag="karnad")
B("ఆ నాటకంలో భాగవతుడే చెప్తాడు... ఇదే ప్రశ్నను విక్రమ రాజును భేతాళుడు అడిగాడని.",
  "Aa naatakamlo Bhaagavathude chepthaadu... idhe prashnanu Vikrama raajunu Bhethaaludu adigaadani.", 5,
  scene=DOC("Hayavadana", "Girish Karnad, Hayavadana (play), archive.org", "THE SAME QUESTION",
            ["Way back in the ages, when King Vikrama was ruling the world, shining in glory like the earth's "
             "challenge to the sun, he was asked the same question by the demon Vetala."],
            "he was asked the same question by the demon Vetala."),
  visual="document: the Bhagavata's line", search="Indian theatre", tag="karnad")
B("వెయ్యేళ్ళైనా అదే ప్రశ్న... మనిషి అంటే తలా? శరీరమా? జవాబు ఇంకా తేలలేదు.",
  "Veyyellainaa adhe prashna... manishi ante thalaa? Shareeramaa? Javaabu inkaa thelaledhu.", 5, [
    S("a human head silhouette and a body silhouette made of golden light drifting apart in a dark void",
      "the open question", "particles of light between them, mist", "symbolic wide shot, 35 mm lens", P=NOBODY,
      Sx="a dark symbolic void", L=DIVINE, G=G_MYST),
], tag="karnad")

# ================================================================ 6 THE LAST RIDDLE
CUR.update(P=f"{KING} carrying a shrouded corpse on his shoulder", S=GROUND, W=NIGHT, L=PYRE, G=G_DARK)
B("ఇప్పుడు అసలు క్లైమాక్స్. రాజు ఆ శవాన్ని ఇరవై నాలుగు సార్లు మోశాడు.",
  "Ippudu asalu climax. Raaju aa shavaanni iravai naalugu saarlu moshaadu.", 6, [
    S(f"{KING} walking the same misty path again, exhausted but steady, the corpse on his shoulder",
      "the endless walk", "many faint ghost copies of him walking the same path behind him", "wide shot, 24 mm",
      label="24 సార్లు"),
], tag="final")
B("ప్రతిసారీ కథ, ప్రశ్న, సరైన జవాబు... ప్రతిసారీ భేతాళుడు మళ్ళీ చెట్టుపైకి.",
  "Prathisaaree katha, prashna, saraina javaabu... prathisaaree Bhethaaludu malli chettupaiki.", 6, [
    S("a twisted tree in a cremation ground with a shrouded corpse hanging from it again, dawn not yet near",
      "back on the tree again", "pyres, mist, the king's small figure approaching", "wide shot, 24 mm lens",
      P=NOBODY, Sx=TREE, L=MOON),
], tag="final")
CUR.update(P="an ancient Indian king in his 50s and his son in his 20s, hunters' clothes, bows", S=FOREST,
           W=CLEAR, L="shafts of green-gold forest light", G=G_WARM)
B("చివరి కథలో... ఒక తండ్రీ కొడుకులు అడవిలో రెండు జతల పాదముద్రలు చూశారు.",
  "Chivari kathalo... oka thandree kodukulu adavilo rendu jathala paadhamudhralu choosaaru.", 6, [
    S("two sets of women's footprints in soft forest mud, one small and one large", "the footprints",
      "ferns, a dropped flower, shafts of light", "top-down close-up, 50 mm lens", P=NOBODY),
], tag="feet")
B("చిన్న పాదాల ఆమెను కొడుకు, పెద్ద పాదాల ఆమెను తండ్రి... పెళ్ళి చేసుకోవాలని ఒప్పందం.",
  "Chinna paadhaala aamenu koduku, pedda paadhaala aamenu thandri... pelli chesukovaalani oppandham.", 6, [
    S("a king and his son shaking hands over the footprints in a forest, smiling", "the agreement",
      "horses tied behind, bows on their backs", "medium two-shot, 50 mm lens"),
], tag="feet")
B("కానీ చిన్న పాదాలు తల్లివి... పెద్ద పాదాలు కూతురివి!",
  "Kaani chinna paadhaalu thallivi... pedda paadhaalu koothurivi!", 6, [
    S("a queen and her grown daughter hiding in the forest, the mother's feet clearly smaller", "the twist",
      "simple sarees, fear on their faces, thick ferns", "low shot at feet level, 35 mm lens",
      P="a queen in her 40s and her daughter of 20, simple silk sarees"),
], reveal=True, tag="feet")
B("అలా కూతురు తండ్రికి భార్య అయింది. తల్లి కొడుకుకు భార్య అయింది.",
  "Alaa koothuru thandriki bhaarya ayindhi. Thalli kodukuku bhaarya ayindhi.", 6, [
    S("a palace courtyard with two couples standing apart, a family tree drawn faintly in gold lines between "
      "them", "the tangled family", "pillars, lamps, confused servants", "wide shot, 35 mm lens",
      Sx="an ancient palace courtyard", L=LAMP, G=G_MYST),
], tag="feet")
CUR.update(P=f"{KING} carrying a shrouded corpse on his shoulder", S=GROUND, W=NIGHT, L=PYRE, G=G_DARK)
B("వాళ్ళకు పుట్టిన పిల్లలు ఒకరికొకరు ఏమవుతారు? ఇదే భేతాళుడి చివరి ప్రశ్న.",
  "Vaallaku puttina pillalu okarikokaru emavuthaaru? Idhe Bhethaaludi chivari prashna.", 6, [
    S(f"{VET} grinning wide on the king's shoulder, eyes glowing brighter than ever", "the last riddle",
      "pyres flaring, mist swirling", "tight close-up, 50 mm lens", label="చివరి ప్రశ్న"),
], tag="feet")
B("రాజు ఎంత ఆలోచించినా జవాబు తెలియలేదు. అందుకే... మౌనంగా నడిచాడు.",
  "Raaju entha aalochinchinaa javaabu theliyaledhu. Andhuke... mounamgaa nadichaadu.", 6, [
    S(f"{KING} walking on in silence, lips pressed, eyes thoughtful", "the silence",
      "mist, embers, the spirit watching him", "close tracking shot, 85 mm lens"),
], reveal=True, tag="feet")
B("తెలిసీ చెప్పకపోవడం కాదు... నిజంగా తెలియదు. అందుకే శాపం తగల్లేదు.",
  "Thelisee cheppakapovadam kaadhu... nijamgaa theliyadhu. Andhuke shaapam thagalledhu.", 6,
  scene=DOC("King Trivikramasena and the Mendicant", OS7 + ", ch. XCVIII", "THE KING FALLS SILENT",
            ["When the king heard this question of the Vetala's, he turned the matter over and over again in his "
             "mind, but he could not find out, so he went on his way in silence."],
            "he could not find out, so he went on his way in silence."),
  visual="document: the king's silence", search="Kathasaritsagara", tag="feet")
B("భేతాళుడు ఆ రాజు ధైర్యానికి మెచ్చాడు. ఒక భయంకర రహస్యం చెప్పాడు.",
  "Bhethaaludu aa raaju dhairyaaniki mechhaadu. Oka bhayankara rahasyam cheppaadu.", 6, [
    S(f"{VET} whispering into {KING}'s ear, its face serious for the first time", "the secret",
      "mist, a single ember drifting between them", "tight two-shot, 85 mm lens"),
], tag="plot")
B("ఆ సన్యాసి నిన్ను బలి ఇవ్వాలనుకుంటున్నాడు! అతనికి కావాల్సింది విద్యాధరుల సామ్రాజ్యం.",
  "Aa sanyaasi ninnu bali ivvaalanukuntunnaadu! Athaniki kaavaalsindhi Vidhyaadharula saamraajyam.", 6, [
    S("the thin ascetic's face lit from below by a sacrificial fire, eyes greedy", "the true villain",
      "smoke, bone-powder circle, candles", "low-angle close-up, 50 mm lens",
      P="a thin ash-smeared ascetic in his 50s with matted hair", label="కుట్ర!"),
], reveal=True, tag="plot")
B("సాష్టాంగ నమస్కారం చేయమంటాడు. ముందు నువ్వు చేసి చూపించు అని అడుగు.",
  "Saashtaanga namaskaaram cheyamantaadu. Mundhu nuvvu chesi choopinchu ani adugu.", 6, [
    S(f"{KING} nodding slowly as he listens, his hand tightening on the sword hilt", "the plan",
      "pyres, mist, the corpse now limp on his shoulder", "close-up, 85 mm lens"),
], tag="plot")
B("కథ ప్రకారం, సన్యాసి ఎముకల పొడితో ముగ్గు వేసి... దీపాలు, అగ్ని, అన్నీ సిద్ధం చేశాడు.",
  "Katha prakaaram, sanyaasi emukala podithoo muggu vesi... dheepaalu, agni, annee siddham chesaadu.", 6, [
    S("a ritual circle of yellow powder under a banyan tree with candles, clay pots and a fire pit, an ascetic "
      "waiting inside it", "the trap is ready", "smoke, pyres behind, no gore", "wide shot, 24 mm lens",
      P="a thin ash-smeared ascetic in his 50s with matted hair", Sx=GROUND),
], tag="plot")
B("రాజా, సాష్టాంగ పడు అన్నాడు. రాజు అన్నాడు... ఎలాగో తెలియదు, మీరే చూపించండి.",
  "Raajaa, saashtaanga padu annaadu. Raaju annaadu... elaago theliyadhu, meere choopinchandi.", 6, [
    S(f"{KING} standing calmly before the ascetic in the ritual circle, sword lowered", "the trick turned",
      "fire between them, the corpse laid on the ground, no gore", "medium two-shot, 35 mm lens",
      P=f"{KING} and a thin ash-smeared ascetic"),
], tag="plot")
B("సన్యాసి నేలపై పడగానే... రాజు ఒక్క వేటుతో అతని తల నరికాడు!",
  "Sanyaasi nelapai padagaane... raaju okka vetutho athani thala narikaadu!", 6, [
    S(f"{KING} swinging his sword in a bright arc over a fire in a cremation ground", "the strike",
      "sparks and embers flying, the fire flaring, the victim out of frame, no blood",
      "low angle, 24 mm lens", v=(
          "a king stands still beside a ritual fire, sword lowered.",
          "he raises the sword high and swings it down in one bright arc.",
          "sparks burst from the fire as the blade passes; the flames leap up.",
          "low angle, slight slow motion", "realistic sword, fire and embers; nothing graphic, no blood",
          "a ring of steel, a roar of fire")),
], reveal=True, tag="plot")
CUR.update(P=f"{KING} kneeling", S=KAILASA, W="glowing clouds", L=DIVINE, G=G_EPIC)
B("కథ ప్రకారం శివుడే ప్రత్యక్షమై అన్నాడు... నువ్వు నా అంశతో పుట్టిన విక్రమాదిత్యుడివి!",
  "Katha prakaaram Shivude prathyakshamai annaadu... nuvvu naa amshatho puttina Vikramaadhithyudivi!", 6, [
    S(f"Lord Shiva appearing in blazing light above a cremation ground before the kneeling {KING}", "the reveal",
      "crescent moon, matted hair, trident, serpent, glowing gods behind, the night turning gold",
      "low angle, 24 mm lens", P=f"Lord Shiva in divine form and {KING} kneeling", Sx=GROUND, hero=True, v=(
          "a king kneels in a dark cremation ground with his head bowed.",
          "a column of golden light descends and Lord Shiva appears within it, trident in hand.",
          "the king looks up as the light spreads and the night turns gold around them.",
          "slow tilt up from the king to the divine figure", "realistic light, smoke and cloth; faces stay the "
          "same", "a deep conch, a damaru drum, a rising choir"), frm="still"),
], reveal=True, tag="ending")
B("రాజు కోరిన వరం ఒక్కటే... ఈ ఇరవై ఐదు కథలు భూమి మీద ప్రసిద్ధి చెందాలని.",
  "Raaju korina varam okkate... ee iravai aidhu kathalu bhoomi meedha prasiddhi chendhaalani.", 6,
  scene=CHECK("రాజు కోరిన వరం", [("ఇరవై నాలుగు ప్రశ్నలు, జవాబులు", True, 1.0),
                                  ("ఇరవై ఐదో ముగింపు కథ", True, 2.6), ("భూమి మీద ఎప్పటికీ ప్రసిద్ధి", True, 4.2)]),
  visual="checklist: the king's boon", search="Kathasaritsagara", tag="ending")
B("కథ ప్రకారం భేతాళుడు ఇంకో మాట అన్నాడు... ఈ కథలు చదివే చోట, దెయ్యాలకు శక్తి ఉండదు!",
  "Katha prakaaram Bhethaaludu inko maata annaadu... ee kathalu chadhive chota, dheyyaalaku shakthi undadhu!", 6, [
    S(f"{VET} rising out of the corpse as a ribbon of white mist and fading into the dawn sky, smiling",
      "the spirit's farewell", "pyres dying out, first light, birds", "wide low angle, 24 mm lens", P=VET,
      Sx=GROUND, W=CLEAR, L=DAWN, G=G_WARM),
], tag="ending")
B("వెయ్యేళ్ళ తర్వాత... చందమామ నుంచి మన ఫోన్ల దాకా, ఆ కథలు ఇంకా బతికే ఉన్నాయి!",
  "Veyyella tharvaatha... Chandamaama nunchi mana phonla dhaakaa, aa kathalu inkaa bathike unnaayi!", 6, [
    S("a glowing old storybook open on a table, painted figures of a king and a spirit rising out of it as light",
      "the stories live on", "a brass lamp, a child's hand reaching in", "medium close-up, 50 mm lens",
      P="a child's hand only", Sx="a Telugu home at night", W=STILL, L=LAMP, G=G_WARM),
], tag="chandamama")
B("తలలు మారిన కథ నీతి... ఒక్క క్షణం తొందరపాటు, జీవితాన్నే తలకిందులు చేస్తుంది.",
  "Thalalu maarina katha neethi... okka kshanam thondharapaatu, jeevithaanne thalakindhulu chesthundhi.", 6, [
    S(f"{MAD} standing alone in the empty temple at dawn, looking at her own hands", "the moral",
      "soft dawn light through the door, a single lamp still burning", "medium shot, 50 mm lens", P=MAD,
      Sx=TEMPLE, L=DAWN, G=G_WARM),
], tag="moral")
B("రాజు కథ నీతి ఇంకా గొప్పది... తెలియనప్పుడు మౌనమే నిజమైన తెలివి.",
  "Raaju katha neethi inkaa goppadhi... theliyanappudu mounamee nijamaina thelivi.", 6, [
    S(f"{KING} walking out of the cremation ground at sunrise, sword sheathed, calm", "wisdom in silence",
      "smoke fading, birds flying, golden light", "wide shot from behind, 24 mm lens", P=KING, Sx=GROUND,
      W=CLEAR, L=DAWN, G=G_WARM, label="మౌనం"),
], tag="moral")
B("మీరైతే ఏం చెప్తారు? తల ఉన్నవాడా, శరీరం ఉన్నవాడా? కామెంట్‌లో రాయండి.",
  "Meeraithe em chepthaaru? Thala unnavaadaa, shareeram unnavaadaa? Commentlo raayandi.", 6, [
    S(f"{MAD} between the two men on the road at sunset, all three looking straight at the viewer",
      "the question to you", "the fork in the road, golden dust", "wide symmetrical shot, 35 mm lens",
      P=f"{MAD} and two young men in white", Sx=ROAD, W=DUST, L=GOLD, G=G_WARM),
], tag="riddle")
B("ప్రపంచం మర్చిపోయిన ఇలాంటి షాకింగ్ కథల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham marchipoyina ilaanti shocking kathala kosam... subscribe chesukondi.", 6, [
    S("an ancient palm-leaf manuscript closing slowly on a reading stand as a lamp flickers", "the end",
      "dust motes in lamplight, a cloth wrapper", "close-up, 50 mm lens", P=NOBODY, Sx=LIB, W=STILL, L=LAMP,
      G=G_WARM),
])

# ================================================================ PROOF TABLE
PZ6 = "https://archive.org/details/in.ernet.dli.2015.38725"
PZ6T = "https://archive.org/download/in.ernet.dli.2015.38725/2015.38725.Ocean-Of-Story--Vol-6_djvu.txt"
PZ7 = "https://archive.org/details/in.ernet.dli.2015.56907"
BUR = "https://www.gutenberg.org/ebooks/2400"
MANN = "https://archive.org/details/in.ernet.dli.2015.207945"
HAYA = "https://archive.org/details/hayavadana-play"
TUCL = "https://elibrary.tucl.edu.np/items/474eb8be-19e8-4aa1-a146-759a505db484"
CM71 = "https://archive.org/details/chandamama-1971-02-www.-rips-tracker.com"
PRINT = ("https://theprint.in/feature/chandamama-the-magazine-that-taught-generations-about-ethics-and-india-for-"
         "six-decades/416246")


def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("Vetala tale 6 (Somadeva): a woman joins her husband's head to her brother's trunk and her brother's head to "
      "her husband's trunk; both rise up alive; the Vetala asks which of the two is her husband.", ["swap", "riddle"],
      "fact", [PZ6, BUR],
      "she stuck, as fate would have it, her husband's head on to her brother's trunk, and her brother's head on to "
      "her husband's trunk, and then they both rose up alive"),
    C("The king answers: the one with the husband's head is the husband, because the head is the chief of the limbs "
      "(Burton's version: the head is the best and most excellent of limbs).", ["answer"], "fact", [PZ6, BUR],
      "That one of the two, on whom her husband's head was fixed, was her husband, for the head is the chief of the "
      "limbs, and personal identity depends upon it."),
    C("The Vetala's threat: if the king knows the answer and does not tell, his head will split into a hundred "
      "pieces.", ["curse"], "legend", [PZ6],
      "And if, King, you do not tell me the truth, though you know it, this head of yours shall certainly split in a "
      "hundred pieces."),
    C("When the king answers, the Vetala leaves his shoulder and returns to its tree (Burton: the Baital returns to "
      "the siras tree whenever the king answers).", ["covenant"], "fact", [PZ6, BUR, CM71],
      "Whenever thou answerest me ... I leave thee and return to my favourite place and position in the siras-tree"),
    C("Somadeva's Kathasaritsagara is an 11th-century Sanskrit work from Kashmir; the Vetalapanchavimsati "
      "(Twenty-five tales of a Vetala) is part of it, and Penzer calls it a very old collection as well known in "
      "India as the Panchatantra.", ["somadeva"], "fact", [PZ6, TUCL],
      "An eleventh century Hindu parable of Somadeva's Kathasaritsagara about a woman who switches the heads of her "
      "husband and her brother"),
    C("Chandamama was launched in July 1947 in Telugu (and Tamil) by B. Nagi Reddy and Chakrapani; its archive "
      "holds 640 print episodes of Vikram Betal; the Telugu issue of Feb 1971 opens its Bethala story with "
      "'పట్టువదలని విక్రమార్కుడు చెట్టు వద్దకు తిరిగి వెళ్ళి'.", ["chandamama"], "fact", [CM71, PRINT],
      "పట్టువదలని విక్రమార్కుడు చెట్టు వద్దకు తిరిగి వెళ్ళి, చెట్టు పై నుంచి శవాన్ని దించి భుజాన వేసుకుని, "
      "ఎప్పటి లాగే మౌనంగా శ్మశానం కేసి నడవసాగాడు."),
    C("Somadeva places the king at Pratishthana on the Godavari; Penzer suggests Vikrama was probably connected "
      "with the Andhras (Telugus), whose capital under Satakarni was Pratishthana (Paithan).", ["andhra"], "legend",
      [PZ6, PZ6T],
      "He places the hero of the Vetala tales in Pratishthana on the banks of the Godavari ... and so was probably "
      "connected with the Andhras (or Telugus), who under Satakarni had pushed northwards from their capital, "
      "Pratishthana"),
    C("The Vetala tales were first translated from Sanskrit into Braj-bhasha (by Surati Misar, under orders from Jai "
      "Singh of Jaipur), then into Hindi as the Baital Pachisi, and also into Bengali, Kannada, Telugu, Tamil and "
      "other languages.", ["translations"], "fact", [PZ6, BUR],
      "The first translation from the Sanskrit was into Braj-bhasha ... made by Surati Misar, under orders from Jai "
      "Singh Sawai, Raja of Jaipur ... There are also translations in Bengali, Kanarese, Telugu, Gujarati, Tamil, "
      "Marathi"),
    C("Penzer describes the Vetala of Hindu fiction as a mischievous, 'sporting' goblin who admires bravery, by no "
      "means an exact counterpart of the East European blood-sucking vampire.", ["vetala_nature"], "legend", [PZ6],
      "the Vetala of Hindu fiction is by no means an exact counterpart of the blood-sucking vampire of Eastern Europe"),
    C("Penzer notes (after Benfey) that Goethe took part of his Legende from this tale: a son hastily puts his "
      "mother's head on the trunk of another woman.", ["goethe"], "legend", [PZ6],
      "Benfey has already shown that Goethe took that part of his Legende ... which is based on this tale ... puts "
      "her head by mistake on the trunk of a female criminal"),
    C("The story says the mendicant Kshantishila gave King Trivikramasena a fruit every day for ten years; a pet "
      "monkey bit one open and found a priceless jewel; the treasury held a heap of jewels where the fruits had "
      "rotted; the king gave those jewels to the treasurer.", ["fruit"], "legend", [PZ6],
      "In this way ten years passed. ... While the monkey was eating that fruit it burst open, and there came out of "
      "it a splendid priceless jewel."),
    C("The story says the king went alone at night to the cremation ground, was sent south to a simsapa tree with a "
      "corpse hanging on it, and the corpse cried out and laughed: it was possessed by a Vetala.", ["ground"],
      "legend", [PZ6, BUR],
      "On it there is a dead man hanging up; go and bring him here ... that made the corpse utter a loud demoniac "
      "laugh. Then the king knew that it was possessed by a Vetala"),
    C("In Somadeva the tale opens at Shobhavati, with a Gauri temple and the lake Gauritirtha where crowds bathe on "
      "the 14th of the bright half of Ashadha; Dhavala, a young washerman of Brahmasthala, sees Madanasundari, "
      "daughter of Suddhapata, and falls in love; his father Vimala arranges the marriage.", ["tale_open"],
      "legend", [PZ6],
      "And every year, during a feast on the fourteenth day of the white fortnight of the month Ashadha, large "
      "crowds came there to bathe ... a young washerman of the name of Dhavala, from a village called Brahmasthala"),
    C("In the story Madanasundari's brother invites them to a festival of the goddess Durga; on the way Dhavala goes "
      "alone into a Durga temple.", ["brother"], "legend", [PZ6],
      "I have been sent here by my father, to invite Madanasundari and his son-in-law, since we are engaged in a "
      "festival in honour of the goddess Durga."),
    C("In the story Dhavala, before the eighteen-armed Durga, decides to offer himself, ties his hair to the bell "
      "chain and cuts off his head with a sword offered long ago by pilgrims; the brother-in-law does the same.",
      ["temple"], "legend", [PZ6],
      "after fastening his own head by his hair to the chain of the bell, he cut it off with the sword"),
    C("In the story Madanasundari reproaches the goddess (who occupies half the body of Shiva) and asks that the "
      "two be her husband and brother in all future births.", ["prayer"], "legend", [PZ6],
      "grant that in all my future births, whatever they may be, these two men may be my husband and brother"),
    C("In the story a voice from the air says: do not act rashly, join the heads to the bodies and both shall rise "
      "up alive.", ["boon"], "legend", [PZ6],
      "Do not act rashly, my daughter! I am pleased with the exceeding courage which thou hast displayed"),
    C("In Burton's Vikram and the Vampire the heads are cut off by forest robbers and the wife revives the men with "
      "the husband's thread and mantra; the Baital argues the wife belongs to the body, not the head; Penzer says "
      "Burton's work was not a translation but a very free adaptation.", ["burton"], "fact", [BUR, PZ6],
      "Burton's work was not a translation, but an adaptation, and a very free adaptation too."),
    C("In the Tamil version the king answers that whichever man first treats the girl as his wife is her husband.",
      ["tamil"], "legend", [PZ6],
      "whichever of the two, immediately on perceiving the girl, should pay her attention as his wife, he it is that "
      "ought to be her husband."),
    C("In the Hindi version a friend (not a brother) goes in and kills himself fearing people will say he killed "
      "the husband to get his beautiful wife.", ["hindi"], "legend", [PZ6],
      "they will say that this is my treachery, and that, to obtain possession of his wife, who is very beautiful, I "
      "have killed him. It is better that I should die, than thus live disgraced."),
    C("In the Persian and Turkish Tuti-nama versions the hero is a prince instead of a washerman and the second "
      "suicide a priest.", ["tuti"], "legend", [PZ6],
      "The hero is a prince instead of a washerman, and the second suicide is a priest instead of a brother-in-law "
      "or a friend."),
    C("Thomas Mann retold the tale as The Transposed Heads (subtitle 'A Legend of India'); the English translation "
      "was published in the USA (June 6, 1941) and England (July 1941), dedicated to Heinrich Zimmer; its friends "
      "are Nanda and Shridaman and the girl Sita.", ["mann"], "fact", [MANN, TUCL],
      "To HEINRICH ZIMMER THE GREAT INDIAN SCHOLAR Returned with thanks ... This translation first published in "
      "U.S.A. by Alfred Knopf, Inc. June 6, 1941"),
    C("Girish Karnad's Kannada play Hayavadana takes its Devadatta-Kapila-Padmini plot from the Vetala tale through "
      "Mann's retelling; Padmini transposes the heads; the Bhagavata recalls King Vikrama being asked the same "
      "question by the Vetala.", ["karnad"], "fact", [HAYA, TUCL],
      "The central episode in the play the story of Devadatta and Kapila-is based on a tale from the "
      "Vetalapanchavimshika, but I have drawn heavily on Thomas Mann's reworking of the tale in The Transposed Heads"),
    C("The 24th riddle (father and son marry the daughter and the mother by the footprints) is the one the king "
      "cannot answer, so he goes on in silence.", ["feet", "final"], "legend", [PZ7],
      "he turned the matter over and over again in his mind, but he could not find out, so he went on his way in "
      "silence."),
    C("The story says the Vetala warns the king that the mendicant will offer him as a victim to win the "
      "sovereignty of the Vidyadharas, tells him to ask the mendicant to show the prostration first, and the king "
      "beheads the mendicant in the bone-powder circle.", ["plot"], "legend", [PZ7],
      "Then the mendicant threw himself on the ground, to show the king what he was to do, and then the king cut off "
      "his head with a stroke of his sword."),
    C("The story says Shiva appears and tells the king he was created from a portion of Shiva as Vikramaditya; the "
      "king's boon is that the twenty-five tales become famous on the earth; the Vetala adds that Vetalas and other "
      "such creatures shall have no power where they are recited.", ["ending"], "legend", [PZ7],
      "I originally created thee out of a portion of myself, as Vikramaditya ... may these first twenty-four "
      "questions and answers ... and this conclusion, the twenty-fifth of the series, be all famous and honoured on "
      "the earth!"),
]

board = {
    "topic": "Vikram-Betaal: the story of the swapped heads (Vetala Panchavimshati tale 6)",
    "category": "moral",
    "angle": "the Bethala story Telugu children read in Chandamama, from the oldest full text (Somadeva's "
             "Kathasaritsagara): the temple, the self-sacrifice, the goddess's boon, the swapped heads, the king's "
             "answer, the other versions' different answers, Mann and Karnad's retellings, and the one riddle the "
             "king could not answer that saved his life",
    "title": "భేతాళుడి ప్రశ్న... మీరు జవాబు చెప్పగలరా?! | Vikram-Betaal: A 1,000-Year-Old Riddle",
    "thumbnail_text": "తలలు మారాయి|భర్త ఎవరు?!",
    "thumbnail_visual": "a young Indian woman in a red saree kneeling in a dark lamp-lit Durga temple, staring in "
                        "shock at two young men rising from the floor; one clear mystery detail: a glowing golden "
                        "seam of light around the neck of the man on the right; a bronze bell swinging above; "
                        "saturated crimson, gold and deep teal, eerie and shocking",
    "thumbnail_badge": "పురాణ కథ",
    "thumbnail_variants": [
        {"text": "శవం అడిగిన|ప్రశ్న ఇదే!",
         "visual": "a grinning ghostly spirit with glowing white eyes on a king's shoulder in a cremation ground "
                   "at night, pyres blazing orange behind, the king's face tense"},
        {"text": "తల ఒకడిది|శరీరం ఇంకొకడిది?!",
         "visual": "two young men in white dhotis standing side by side in a temple, each staring at his own hands "
                   "in horror, golden light around their necks"},
    ],
    "description": [
        "ఒక గుడిలో ఒక అమ్మాయి పొరపాటున తన భర్త తలను అన్న శరీరానికి, అన్న తలను భర్త శరీరానికి అతికించింది. ఇద్దరూ "
        "బతికారు. ఇప్పుడు ఆమె భర్త ఎవరు? చందమామలో మనం చదివిన విక్రమ్-బేతాళ్ కథల్లో అత్యంత షాకింగ్ కథ, "
        "వెయ్యేళ్ళ నాటి సోమదేవుడి కథాసరిత్సాగరం నుంచి పూర్తిగా.",
        "శవంలో దాగిన భేతాళుడు, పదేళ్ళ పండ్లలో రత్నాలు, దుర్గ గుడిలో బలి, దేవి వరం, తలల మార్పు, రాజు జవాబు, "
        "తమిళ, హిందీ, బర్టన్ వెర్షన్లలో మారిన జవాబులు, థామస్ మాన్ నవల, గిరీష్ కర్నాడ్ హయవదన, చివరికి రాజు "
        "జవాబు చెప్పలేకపోయిన ఒకే ప్రశ్న అతని ప్రాణం ఎలా కాపాడిందో... ఆధారాలతో.",
        "The swapped-heads riddle is Vetala tale 6 of the Vetalapanchavimsati in Somadeva's 11th-century "
        "Kathasaritsagara (Kashmir): the washerman Dhavala, his wife Madanasundari and her brother, the Durga temple, "
        "the goddess's boon and the mistake, and King Trivikramasena's answer that the head decides. We compare the "
        "Tamil, Hindi, Tuti-nama and Burton versions, Thomas Mann's The Transposed Heads and Girish Karnad's "
        "Hayavadana, and end with the frame story's twist. Sources: The Ocean of Story vols. VI-VII (Tawney/Penzer, "
        "archive.org); Burton, Vikram and the Vampire (Project Gutenberg); Mann, The Transposed Heads (1941); Karnad, "
        "Hayavadana; Chandamama (Telugu), Feb 1971.",
    ],
    "tags": ["Vikram Betaal", "Vikram Betal story Telugu", "Bethala Kathalu", "Chandamama stories",
             "Vetala Panchavimshati", "Kathasaritsagara", "swapped heads story", "Telugu moral stories",
             "Vikramarka Bethala", "Telugu stories", "Indian folk tales", "Hayavadana", "Transposed Heads",
             "Telugu facts", "Telugu documentary"],
    "chapters": ["భర్త ఎవరు?", "శవంలో భేతాళుడు", "ఆ గుడిలో ఏం జరిగింది?", "దేవి వరం... ఒక్క పొరపాటు",
                 "రాజు జవాబు", "ప్రపంచాన్ని చుట్టిన తలలు", "జవాబు లేని ప్రశ్న"],
    "sources": [
        {"title": "The Ocean of Story vol. VI (Somadeva, tr. Tawney, ed. Penzer) - archive.org", "url": PZ6},
        {"title": "The Ocean of Story vol. VII (Somadeva, tr. Tawney, ed. Penzer) - archive.org", "url": PZ7},
        {"title": "Vikram and the Vampire, R. F. Burton - Project Gutenberg", "url": BUR},
        {"title": "The Transposed Heads, Thomas Mann (1941) - archive.org", "url": MANN},
        {"title": "Hayavadana, Girish Karnad - archive.org", "url": HAYA},
        {"title": "Chandamama (Telugu), February 1971 - archive.org", "url": CM71},
        {"title": "Chandamama: the magazine that taught generations - ThePrint", "url": PRINT},
        {"title": "Regmi, Recycling of Myth: The Transposed Heads and Hayavadana - TU Central Library", "url": TUCL},
    ],
    "comment": "మీరైతే భేతాళుడికి ఏం జవాబు చెప్తారు? తల ఉన్నవాడా, శరీరం ఉన్నవాడా ఆమె భర్త?",
    "music": "warm_mystery_piano",
    "characters": {
        "king": "a brave ancient Indian king in his late 30s: strong jaw, trimmed black beard and moustache, long "
                "hair tied up, a simple gold crown band, gold earrings, a dark silk dhoti and a black cloak, a long "
                "sword",
        "vetala": "a ghostly Indian spirit in an old shrouded corpse: grey ash-coloured skin, sunken cheeks, long "
                  "tangled white hair, glowing white eyes, a wide mischievous grin, bony fingers; eerie, not gory",
        "madana": "a young Indian woman of 18 from a washerman family: large expressive eyes, long black braid with "
                  "jasmine, red sindoor, simple red cotton saree, glass bangles, a nose stud",
    },
    "clip_board": "betaal-heads",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# shorts: the fruit and the jewel, the temple + boon + swap, the king's answer + versions, the last riddle
fr, sw, an, ft = TAGS["fruit"][0], TAGS["boon"][0], TAGS["riddle"][-2], TAGS["feet"][0]
board["shorts"] = [
    {"from": fr, "to": fr + 7, "title": "పండులో రత్నం... పదేళ్ళ రహస్యం! | The jewel in the fruit"},
    {"from": sw, "to": sw + 8, "title": "దేవి వరం... ఒక్క పొరపాటు! | The swapped heads"},
    {"from": an, "to": an + 7, "title": "భర్త ఎవరు? రాజు జవాబు! | Vikram's answer"},
    {"from": ft, "to": ft + 7, "title": "రాజు జవాబు చెప్పలేని ప్రశ్న! | The riddle Vikram couldn't answer"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "betaal-heads.json"
out.parent.mkdir(parents=True, exist_ok=True)
if out.exists():
    raise SystemExit("The queue JSON was edited by hand after this builder ran (2026-12-24); edit the JSON instead.")
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
