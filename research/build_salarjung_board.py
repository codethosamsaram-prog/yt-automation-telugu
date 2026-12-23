"""Builds boards/queue/salarjung.json: the Salar Jung Museum, Hyderabad (one family's treasure, the Veiled Rebecca,
the musical clock).

Queued script (queue writer, 2026-12-19). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "salarjung").
    python3.13 research/build_salarjung_board.py [queue_order]

ANGLE: "the world's largest one-man collection" - except it is three generations, the marble veil is one block of
stone, the clock man comes out every hour, a 'royal gift' the museum itself says is unverified, and a bachelor with
no heir whose family gave everything to the nation.

PROOF FIRST, every source opened in the writing session (2026-12-19):
- The museum's own site, salarjungmuseum.in (STRONG): history-of-sjm, collections, galleries, explore-museum and the
  gallery pages (veiled-rebecca, european-clock, jade, ivory-carvings, manuscripts, arms-and-armour).
- Government of India, Ministry of Tourism, incredibleindia.gov.in (STRONG): third-largest museum, 1968 building
  opened by Dr. Zakir Hussain, Double Statue, 19th-century musical clock.
- Google Arts & Culture stories curated by the museum (Uma Nair / SJM): Treasures at Dewan Deodi, the museum's
  history, European clocks, the musical clock, Who is Rebecca?, the Double Statue.
- IANS feature (Business Standard, 2019), Time Out India (75th anniversary, 2026), ThePrint (Yunus Lasania, 2026),
  Live History India (the Double Statue).
- Cut because only one site supports them: the clock's '350 parts', the clock winder trained by his father, the
  450-village estate and its revenue (another 1912 book gives a different figure), 'one of four Rebeccas', visitor
  counts, the Aina Khana as the statue's first room. Britannica refused connections (403); not cited.
- Collection size really differs by source (43,000 IANS / 46,000 Incredible India / 48,000 the museum): the video
  says so instead of picking one.
Map coordinates: python -m ytauto.geo (OpenStreetMap). Real photos: shot `search` only (contact sheets not checked in
this session); AI shots never show a real person's face (the Salar Jungs appear only as silhouettes or from behind).
"""

import sys as _sys
if "--force-old" not in _sys.argv:  # owner 2026-12-21: never glorify the Nizams
    raise SystemExit("STOP: this builder still has the Nizam parts. The board in boards/queue/ was hand-edited "
                     "on 2026-12-21 to remove them (CLAUDE.md rule); edit that board, don't re-run this.")

import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 7

# ---------------------------------------------------------------- shared look
PALACE = ("Dewan Deodi, a grand 1930s Hyderabadi nobleman's palace in the Old City: Indo-Islamic arches, carved "
          "wooden balconies, crystal chandeliers, Persian carpets, glass cabinets crowded with art objects")
GALLERY = ("a museum gallery in Hyderabad at night: dark walls, spotlit glass showcases, polished stone floor, "
           "brass name plates")
REBECCA = ("a life-size white marble statue of a young bride standing on a dark pedestal, her face and head covered "
           "by a thin veil that looks transparent, carved folds of drapery, in a dark museum gallery")
CLOCKHALL = ("a museum clock hall: a huge ornate gilded 19th-century English musical clock against a dark red wall, "
             "a small doorway at its top, many antique clocks around it")
STUDIO = ("a sculptor's studio in Rome in the 1860s-70s: raw marble blocks, plaster casts, chisels and mallets, a "
          "tall north skylight, marble dust")
OLDCITY = ("Hyderabad's Old City beside the Musi river: Charminar's four minarets, old palaces and domes, narrow "
           "bazaars")
COURT = ("a Hyderabad Nizam-era durbar hall of the 1880s-1910s: carved arches, chandeliers, nobles in long "
         "sherwanis and turbans")
DOCKS = ("a 1920s Bombay harbour quay: steamships, wooden crates stencilled for Hyderabad, porters, cranes")
VAULT = ("a palace storeroom of the 1940s: wooden crates and cabinets stacked to the ceiling with clocks, statues, "
         "swords and porcelain, dust in lamp light")

NOBLE = ("a Hyderabadi nobleman in a long black sherwani and a red Rumi cap, seen from behind or in silhouette, face "
         "not visible")
VISITORS = ("Indian visitors of today: children in school uniforms, women in sarees and salwar kameez, men in shirts, "
            "looking up in wonder, faces soft and not the focus")
MERCHANTS = ("traders from Europe, Persia and Arabia in 1920s clothes (suits and hats, long robes and turbans) "
             "carrying wooden crates, seen from behind")
NOBODY = "no people visible"

STILLAIR = "still air indoors"
CLEAR = "clear weather, soft haze"
DUSK = "dusk, warm haze over the city"

SPOT = "a single warm museum spotlight from above, deep shadows around"
LAMP = "warm golden lamp and chandelier light, deep shadows"
GOLD = "golden-hour light, warm rim light, long shadows"
SKY = "soft north-light from a skylight, white marble dust glowing"
DRAMA = "harsh dramatic side light, high contrast"

G_MUSE = "moody teal shadows with warm amber highlights, crushed blacks, rich museum documentary look"
G_WARM = "warm sepia and gold tones, gentle contrast, nostalgic"
G_COLD = "cool marble whites against deep blue-black, elegant and mysterious"

AVOID = ("modern cars, phones, plastic, English text, wrong-era clothing, gore, distorted hands or faces, the face of "
         "a real historical person, cartoon style")

CUR = dict(P=NOBODY, S=GALLERY, W=STILLAIR, L=SPOT, G=G_MUSE)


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


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Salar Jung Museum Hyderabad",
      callout="", callout_sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": visual or (shots[0].get("still", {}).get("subject", shots[0].get("search", ""))[:120] if shots
                              else f"real photo: {search}" if not scene else f"{scene['type']} graphic")}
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


def SPLIT(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": lq, "label": ll}, "right": {"search": rq, "label": rl}}}


SJM_SITE = "Salar Jung Museum, Hyderabad (salarjungmuseum.in)"
GAC = "Google Arts & Culture, curated by the Salar Jung Museum"

SJMUS, CHAR, ROME, PARIS, LONDON = ([78.4801, 17.3714], [78.4746, 17.3616], [12.4829, 41.8933],
                                    [2.3484, 48.8535], [-0.1278, 51.5074])
HYD_FOCUS = [[78.462, 17.352], [78.495, 17.382]]

# ================================================================ 0 HOOK
CUR.update(S=GALLERY, P=NOBODY, L=SPOT, G=G_COLD)
B("హైదరాబాద్‌లో ఒక పాలరాతి అమ్మాయి ఉంది... ఆమె ముఖం మీది ముసుగు కూడా రాయే!",
  "Hyderabad lo oka paalaraathi ammaayi undhi... aame mukham meedhi musugu kooda raaye!", 0, [
    S(f"{REBECCA}, alone in the dark, a beam of light slowly revealing her veiled face",
      "the veil of solid stone that looks like thin cloth", "the veil seems see-through: the nose, closed eyes and "
      "lips visible under it, every fold sharp, marble glowing softly", "slow low-angle medium close-up, 85 mm "
      "lens, the veiled face in the upper third", label="ముసుగు = రాయి?", hero=True, frm="still", v=(
          "a dark gallery; only the marble statue's veiled face is faintly lit.",
          "a spotlight slowly grows brighter and the thin stone veil seems to glow like cloth.",
          "the light settles on the face under the veil; dust motes drift in the beam.",
          "slow push in on the veiled face, slight rise",
          "the statue never moves or changes shape; only light and dust move",
          "a low hum, a soft piano note, a hush")),
], search="Veiled Rebecca Salar Jung")
B("కానీ దగ్గరికెళ్ళి చూస్తే అది పల్చని గుడ్డలా ఉంటుంది... అవతల ముఖం కనిపిస్తుంది.",
  "Kaani dhaggarikelli chusthe adhi palchani guddalaa untundhi... avathala mukham kanipisthundhi.", 0, [
    P("Veiled Rebecca", "zoom_in"),
    S("extreme close-up of a carved marble veil over a young woman's face, folds as fine as silk",
      "the illusion of transparency", "tiny chisel-smooth ripples, the eyelids and lips seen through the veil",
      "macro, 100 mm lens, shallow depth of field", motion="pan_right"),
], search="Veiled Rebecca")
B("ఇది కట్టుకథ కాదు. మ్యూజియం సొంత వెబ్‌సైట్‌లో రాసిన లెక్క ఒక్కసారి చూడండి.",
  "Idhi kattukatha kaadhu. Museum sontha website lo raasina lekka okkasaari choodandi.", 0,
  scene=DOC("Collections", SJM_SITE, "48,000 ART OBJECTS",
            ["The collections of the Salar Jung Museum reflects human history from the 2nd century BCE to the 20th "
             "century.",
             "The Museum houses over 48,000 art objects, 8,000 manuscripts, and 60,000 printed books."],
            "The Museum houses over 48,000 art objects, 8,000 manuscripts, and 60,000 printed books."),
  visual="document: the museum's own collection count", search="Salar Jung Museum")
B("నలభై ఎనిమిది వేలకు పైగా కళా వస్తువులు, ఎనిమిది వేల చేతిరాత గ్రంథాలు!",
  "Nalabhai enimidhi velaku paigaa kalaa vasthuvulu, enimidhi vela chethiraatha granthaalu!", 0, [
    S("an endless museum corridor of glass cabinets filled with jade, ivory, porcelain, swords and clocks",
      "the scale of the treasure", "hundreds of objects glowing in cases, brass labels, reflections on the floor",
      "symmetrical wide shot down the corridor, 24 mm lens", label="48,000+"),
    P("Salar Jung Museum gallery", "pan_left"),
])
B("అదే మ్యూజియంలో, ప్రతి గంటకూ ఒక చిన్న బొమ్మ మనిషి తలుపు తెరుచుకుని బయటికొస్తాడు.",
  "Adhe museum lo, prathi gantakoo oka chinna bomma manishi thalupu theruchukuni bayatikosthaadu.", 0, [
    S("a tiny metal figure of a bearded blacksmith stepping out of a small door at the top of a giant gilded "
      "clock", "the hourly show", "gilded ormolu mounts, a small bell, a carved miniature workshop scene",
      "close-up from below, 70 mm lens", Sx=CLOCKHALL, L=LAMP, G=G_MUSE, v=(
          "the small doorway at the top of the gilded clock is closed.",
          "the door swings open and a tiny bearded figure glides out holding a hammer.",
          "the figure lifts the hammer and strikes a small bell; it shivers.",
          "static close-up from below, a slight push in",
          "clockwork stiffness: the figure moves in small mechanical jerks; the clock body stays still",
          "ticking, a clockwork whirr, a clear bell strike"), frm="still"),
    P("Salar Jung Museum musical clock", "zoom_out"),
], search="Salar Jung Museum musical clock")
B("ఇవన్నీ ఒకే కుటుంబం పోగుచేసింది. ముఖ్యంగా... తన జీవితమంతా వీటికే ఇచ్చిన ఒకే ఒక్క మనిషి.",
  "Ivanni oke kutumbam pogu chesindhi. Mukhyamgaa... thana jeevithamanthaa veetike ichchina oke okka manishi.", 0, [
    S("the silhouette of a nobleman standing alone in a vast palace hall crowded with statues and cabinets",
      "one man and his treasure", "chandeliers, statues, stacked frames, a long shadow on a carpet",
      "wide shot from behind him, 35 mm lens", P=NOBLE, Sx=PALACE, L=LAMP, G=G_WARM),
], search="Salar Jung III")
B("అతను పెళ్లి చేసుకోలేదు. పిల్లలు లేరు. మరి ఈ ఖజానా ఎవరికి దక్కింది?",
  "Athanu pelli chesukoledhu. Pillalu leru. Mari ee khajaanaa evariki dhakkindhi?", 0, [
    S("a huge carved wooden palace door half open, light falling on cabinets of treasure, an empty throne-like "
      "chair", "a mystery: who gets it all?", "dust, a single key on a velvet cushion, no people",
      "medium shot through the doorway, 50 mm lens", Sx=PALACE, L=DRAMA, G=G_WARM),
], search="Dewan Deodi Hyderabad")
B("ఆ రాతి ముసుగు రహస్యం ఏంటి? ఆ గడియారం మనిషి ఎవరు?",
  "Aa raathi musugu rahasyam enti? Aa gadiyaaram manishi evaru?", 0, [
    P("Veiled Rebecca marble", "zoom_in"),
    S("a giant ornate gilded clock face in a dark hall, a tiny closed door above it", "the hour approaching",
      "Roman numerals, the minute hand near twelve, ormolu cherubs", "low angle close-up, 50 mm lens",
      Sx=CLOCKHALL, L=LAMP, motion="zoom_out"),
])
B("మొఘల్ చక్రవర్తుల కత్తులు ఇక్కడికి ఎలా వచ్చాయి? అన్నీ ఆధారాలతో చూద్దాం.",
  "Mughal chakravarthula katthulu ikkadiki elaa vachchaayi? Anni aadhaaraalatho choodhdhaam.", 0, [
    S("a row of jade-handled Mughal daggers inlaid with rubies and emeralds in a spotlit showcase",
      "imperial treasures", "green jade hilts, gold wire, gemstones glinting, curved steel blades",
      "slow macro slide along the row, 100 mm lens", label="మొఘల్ కత్తులు"),
    P("Salar Jung Museum jade dagger", "pan_right"),
], search="Mughal jade dagger")
B("కథ మొదలయ్యేది చార్మినార్‌కి కొన్ని నిమిషాల దూరంలో... మూసీ నది ఒడ్డున.",
  "Katha modhalayyedhi Charminar ki konni nimishaala dhooramlo... Moosi nadhi odduna.", 0,
  scene=MAP([(CHAR, "చార్మినార్", 0.6), (SJMUS, "సాలార్ జంగ్ మ్యూజియం", 2.0)], HYD_FOCUS),
  visual="map: Salar Jung Museum on the Musi, near Charminar", search="Musi river Salar Jung Museum")

# ================================================================ 1 THREE GENERATIONS
CUR.update(S=COURT, P=NOBLE, L=LAMP, G=G_WARM)
B("దీన్ని ప్రపంచంలోనే అతి పెద్ద ఒక్క మనిషి సేకరణ అని చాలామంది అంటారు.",
  "Dheenni prapanchamlone athi peddha okka manishi sekarana ani chaalaamandhi antaaru.", 1, [
    P("Salar Jung Museum building", "zoom_out"),
    S("a grand semicircular museum building on a river bank at dusk, lights glowing in its windows",
      "the famous claim", "the Musi river in front, city domes behind", "wide establishing shot, 24 mm lens",
      P=VISITORS, Sx=OLDCITY, W=DUSK, L=GOLD, G=G_MUSE),
], search="Salar Jung Museum building")
B("కానీ ఇక్కడే మొదటి ట్విస్ట్... ఇది ఒక్కడి వేట కాదు, మూడు తరాల వేట!",
  "Kaani ikkade modhati twist... idhi okkadi veta kaadhu, moodu tharaala veta!", 1, [
    S("three silhouettes of Hyderabadi noblemen of three eras standing side by side in a palace hall: 1870s, "
      "1880s and 1930s clothes", "three generations", "long sherwanis, turbans and a Rumi cap, a portrait wall "
      "behind them", "wide symmetrical shot from behind, 35 mm lens", Sx=PALACE, label="3 తరాలు"),
], reveal=True, search="Salar Jung family")
B("ఆ కుటుంబం పేరు సాలార్ జంగ్. వాళ్ళు నిజాం నవాబులకు ప్రధాన మంత్రులు.",
  "Aa kutumbam peru Saalar Jung. Vaallu Nizam navaabulaku pradhaana manthrulu.", 1, [
    S("a Nizam-era durbar: a prime minister in a long coat bowing before an ornate royal seat, courtiers around",
      "the family's power", "silk turbans, swords at belts, gilded arches, a red carpet", "wide shot, 35 mm lens"),
    P("Founders Gallery Salar Jung Museum", "pan_left"),
])
B("మొదటివాడు మీర్ తురాబ్ అలీ ఖాన్. పదమూడేళ్ళకే అతనికి సాలార్ జంగ్ బిరుదు వచ్చింది.",
  "Modhativaadu Mir Turab Ali Khan. Padhamoodellake athaniki Saalar Jung birudhu vachchindhi.", 1, [
    P("Salar Jung I", "zoom_in"),
    S("a 13-year-old boy in a brocade sherwani and turban receiving a title scroll in a durbar hall, seen from "
      "behind", "a title at thirteen", "a red-sealed scroll on a silver tray, nobles watching",
      "medium shot from behind the boy, 50 mm lens", P="a 13-year-old Hyderabadi boy seen from behind, and "
      "nobles in sherwanis and turbans"),
], search="Salar Jung I")
B("ఇరవై నాలుగేళ్ళ వయసులో... నాలుగో నిజాం అతన్ని ప్రధాన మంత్రిని చేశాడు.",
  "Iravai naalugella vayasulo... naalugo Nizam athanni pradhaana manthrini chesaadu.", 1,
  callout="24 ఏళ్ళకే", callout_sub="ప్రధాన మంత్రి", search="Salar Jung I portrait")
B("హైదరాబాద్ పాలనను ఆధునికంగా మార్చిన గొప్ప పాలకుడిగా... ఈ రోజుకీ అతనికి మంచి పేరుంది.",
  "Hyderabad paalananu aadhunikamgaa maarchina goppa paalakudigaa... ee rojukee athaniki manchi perundhi.", 1, [
    S("an 1870s Hyderabad office of state: clerks at long desks with ledgers, a new telegraph machine, maps on the "
      "wall", "modernising Hyderabad", "brass lamps, stacks of files, a map of the Deccan",
      "wide shot, 35 mm lens", P="Hyderabadi clerks in the 1870s in white kurtas and turbans, seen from the side"),
])
B("అతనికి యూరప్ రాజకుటుంబాల పట్టాభిషేకాల జ్ఞాపిక వస్తువులంటే చాలా చాలా ఇష్టం.",
  "Athaniki Europe raajakutumbaala pattaabhishekaala gnaapika vasthuvulante chaalaa chaalaa ishtam.", 1, [
    S("a cabinet of European royal commemorative porcelain: coronation plates, cups with portraits, gilded rims",
      "the inspiration", "fine painted portraits on porcelain, crowns, gold leaf", "close-up, 85 mm lens",
      P=NOBODY, Sx=GALLERY, L=SPOT, G=G_MUSE),
    P("Salar Jung Museum porcelain", "pan_right"),
])
B("ఎయిటీన్ సెవెంటీ సిక్స్‌లో అతను యూరప్ ప్రయాణం చేశాడు. రోమ్, పారిస్, లండన్.",
  "Eighteen seventy six lo athanu Europe prayaanam chesaadu. Rome, Paris, London.", 1,
  scene=MAP([(SJMUS, "హైదరాబాద్", 0.3), (ROME, "రోమ్", 1.4), (PARIS, "పారిస్", 2.2), (LONDON, "లండన్", 3.0)],
            [[-10.0, 8.0], [85.0, 56.0]], routes=[(SJMUS, ROME, 1.0), (ROME, PARIS, 1.9), (PARIS, LONDON, 2.7)]),
  visual="map: Salar Jung I's 1876 European journey", search="Salar Jung I Europe 1876")
B("ఇంగ్లాండ్‌లో తన బొమ్మ ఉన్న పింగాణీ పాత్రలు ప్రత్యేకంగా చేయించుకున్నాడు... రాజుల లాగే!",
  "England lo thana bomma unna pingaani paathralu prathyekamgaa cheyinchukunnaadu... raajula laage!", 1, [
    S("a blue-and-white Wedgwood-style jasperware huqqa base with white classical figures, on a velvet stand",
      "a gift made for him", "pale blue ceramic, white relief figures, trees and leaves", "close-up, 85 mm lens",
      P=NOBODY, Sx=GALLERY, L=SPOT, G=G_MUSE),
    P("Wedgwood Salar Jung Museum", "zoom_out"),
])
B("ఆ ప్రయాణంలోనే అతను రెండు వింత విగ్రహాలు కొన్నాడు. ఆ కథ కాసేపట్లో.",
  "Aa prayaanamlone athanu rendu vintha vigrahaalu konnaadu. Aa katha kaasepatlo.", 1, [
    S("two shrouded statues being lowered into wooden crates on a Roman street of the 1870s",
      "two secrets packed for Hyderabad", "straw packing, ropes, a cart, cobblestones, cloth hiding the shapes",
      "medium wide shot, 35 mm lens", P="Italian workmen of the 1870s in caps and waistcoats, seen from behind",
      Sx="a Roman street of the 1870s with ochre buildings", W=CLEAR, L=GOLD),
])
B("ఎయిటీన్ ఎయిటీ త్రీలో అతను చనిపోయాడు. తర్వాత పెద్ద కొడుకు వంతు.",
  "Eighteen eighty three lo athanu chanipoyaadu. Tharvaatha peddha koduku vanthu.", 1, [
    S("an empty carved prime minister's chair in a dim durbar hall, a black mourning cloth over it",
      "an empty seat", "a portrait frame turned to the wall, a single lamp", "medium shot, 50 mm lens", P=NOBODY),
])
B("మీర్ లాయక్ అలీ ఖాన్. ఎయిటీన్ ఎయిటీ ఫోర్‌లో అతను కూడా ప్రధాన మంత్రి అయ్యాడు.",
  "Mir Laiq Ali Khan. Eighteen eighty four lo athanu kooda pradhaana manthri ayyaadu.", 1, [
    P("Salar Jung II", "zoom_in"),
    S("a young prime minister in a black sherwani taking an oath before the court, seen from behind",
      "a new prime minister", "courtiers in turbans, a Persian scroll, chandeliers", "wide shot, 35 mm lens"),
], search="Salar Jung II")
B("కానీ కేవలం ఇరవై ఆరేళ్ళ వయసులో... పూణేలో అతను చనిపోయాడు. అప్పుడు ఇంట్లో ఒక పసిబిడ్డ ఉన్నాడు.",
  "Kaani kevalam iravai aarella vayasulo... Poona lo athanu chanipoyaadu. Appudu intlo oka pasibidda unnaadu.", 1, [
    S("a lonely 1880s colonial bungalow in Poona at night, one window lit, rain on the veranda",
      "a sudden loss", "a carriage waiting, a lantern, wet garden", "wide shot, 35 mm lens", P=NOBODY,
      Sx="an 1880s colonial bungalow in Poona", W="night rain", L="cold moonlight and one warm window",
      G=G_MUSE),
])
B("అప్పుడు అతని కొడుకు వయసు ఎంతో తెలుసా? కేవలం ఇరవై నాలుగు రోజులు!",
  "Appudu athani koduku vayasu entho thelusaa? Kevalam iravai naalugu rojulu!", 1, [
    S("a newborn baby's tiny hand resting on an embroidered silk blanket in a carved wooden cradle",
      "a 24-day-old heir", "gold thread embroidery, a mother's hand in a dark dupatta at the edge, no faces",
      "macro close-up, 100 mm lens", P="a baby's hand and a mother's hand only, no faces", Sx=PALACE,
      label="24 రోజులు"),
], reveal=True, search="Salar Jung III")
B("ఆ పసిబిడ్డే మీర్ యూసుఫ్ అలీ ఖాన్... తర్వాత సాలార్ జంగ్ త్రీ.",
  "Aa pasibiddae Mir Yousuf Ali Khan... tharvaatha Saalar Jung three.", 1,
  scene=CHECK("మూడు తరాలు", [("సాలార్ జంగ్ 1: మీర్ తురాబ్ అలీ ఖాన్", True, 0.3),
                             ("సాలార్ జంగ్ 2: మీర్ లాయక్ అలీ ఖాన్", True, 1.2),
                             ("సాలార్ జంగ్ 3: మీర్ యూసుఫ్ అలీ ఖాన్", True, 2.2)]),
  visual="checklist: the three Salar Jungs", search="Salar Jung III")
B("ఎయిటీన్ ఎయిటీ నైన్‌లో పుట్టిన ఆ పిల్లాడికి... తాత నగలు, కళా వస్తువులు దక్కాయి.",
  "Eighteen eighty nine lo puttina aa pillaadiki... thaatha nagalu, kalaa vasthuvulu dhakkaayi.", 1, [
    S("an open antique jewellery chest overflowing with pearls, emerald necklaces and a jewelled turban "
      "ornament", "the inheritance", "velvet trays, gold, carved wooden chest", "top-down close-up, 50 mm lens",
      P=NOBODY, Sx=PALACE),
])
B("నిజాం పోషణలో ఆ పిల్లాడికి మంచి చదువు అందింది. పెరిగి పెద్ద కళా నిపుణుడయ్యాడు.",
  "Nizam poshanalo aa pillaadiki manchi chadhuvu andhindhi. Perigi peddha kalaa nipunudayyaadu.", 1, [
    S("a palace schoolroom of the 1900s: a boy in a small sherwani reading at a carved desk beside a tutor, "
      "shelves of books and a few art objects", "an education under the Nizam's patronage", "a globe, an inkpot, "
      "a jade cup on a shelf, afternoon light", "medium shot from behind the boy, 50 mm lens",
      P="a Hyderabadi boy of about 12 and an elderly tutor in a turban, both seen from behind", Sx=PALACE),
    P("Salar Jung Museum toys", "zoom_out"),
])
B("నైంటీన్ ట్వెల్వ్‌లో ఏడో నిజాం, మీర్ ఉస్మాన్ అలీ ఖాన్ అతన్ని ప్రధాన మంత్రిని చేశాడు.",
  "Nineteen twelve lo edo Nizam, Mir Osman Ali Khan athanni pradhaana manthrini chesaadu.", 1, [
    S("a 1912 durbar: a young prime minister in a black sherwani bowing in a grand hall, courtiers watching",
      "a new prime minister", "chandeliers, a royal seat in shadow, silk turbans", "wide shot, 35 mm lens"),
    P("Chowmahalla Palace durbar hall", "pan_right"),
])
B("కానీ రెండేళ్ళు కూడా కాలేదు. నైంటీన్ ఫోర్టీన్ నవంబర్‌లో పదవి వదిలేశాడు.",
  "Kaani rendellu kooda kaaledhu. Nineteen fourteen November lo padhavi vadhilesaadu.", 1, [
    S("a nobleman's hand setting down a seal of office and a sealed resignation letter on a desk",
      "walking away from power", "red wax seal, Persian script, a brass inkpot, lamp light",
      "close-up, 85 mm lens", label="1914"),
])
B("ఆరోగ్యం కారణంగా అని మ్యూజియం చెబుతుంది. ఇక మిగిలిన జీవితమంతా ఒకే పని.",
  "Aarogyam kaaranamgaa ani museum chebuthundhi. Ika migilina jeevithamanthaa oke pani.", 1, [
    S("a nobleman's silhouette at a palace window, looking out over the Old City at dusk",
      "a new life begins", "carved window arch, a cup of tea, catalogues on the sill", "medium shot from "
      "behind, 50 mm lens", Sx=PALACE, W=DUSK, L=GOLD),
])
B("మ్యూజియం మాటల్లోనే... తన జీవితాన్ని కళ, సాహిత్యం సేకరణకే అంకితం చేశాడు.",
  "Museum maatallone... thana jeevithaanni kala, saahithyam sekaranake ankitham chesaadu.", 1,
  scene=DOC("History of SJM", SJM_SITE, "HE GAVE UP POWER",
            ["Salar Jung III relinquished the post of Dewan (Prime Minister) in November 1914 and devoted his "
             "life to enriching his collection of art and literature."],
            "devoted his life to enriching his collection of art and literature."),
  visual="document: the museum's history page on 1914", search="Salar Jung III")
B("అతని ఇల్లు దివాన్ దేవడీ. పాత నగరంలోని వాళ్ళ పూర్వీకుల రాజభవనం.",
  "Athani illu Dewan Deodi. Paatha nagaramloni vaalla poorveekula raajabhavanam.", 1, [
    P("Dewan Deodi Hyderabad", "zoom_in"),
    S("the gateway and courtyard of a grand 1930s Hyderabad palace, arches and balconies glowing at dusk",
      "the treasure house", "a fountain, carriages, lamps in arches", "wide establishing shot, 24 mm lens",
      P=NOBODY, Sx=PALACE, W=DUSK, L=GOLD),
], search="Dewan Deodi")
B("ప్రపంచం నలుమూలల నుంచి వ్యాపారులు... తమ వస్తువులు అమ్మడానికి ఆ రాజభవనం గుమ్మానికి వచ్చేవాళ్ళు.",
  "Prapancham nalumoolala nunchi vyaapaarulu... thama vasthuvulu ammadaaniki aa raajabhavanam gummaaniki vachchevaallu.", 1, [
    S("a line of foreign merchants carrying crates and rolled carpets through the arched gate of a Hyderabad "
      "palace", "the world comes to his door", "camels' shadows, wooden crates, a Persian carpet roll, a "
      "porter's handcart", "wide shot, 35 mm lens", P=MERCHANTS, Sx=PALACE, W=CLEAR, L=GOLD, v=(
          "the arched palace gate is open; the courtyard is quiet.",
          "a line of merchants walks in through the gate, carrying crates and rolled carpets.",
          "porters set the crates down and a lid is lifted; gold glints inside.",
          "slow crane down from the arch to the courtyard",
          "natural walking, cloth and dust moving; the palace stays solid",
          "footsteps, voices in many languages, a cart creaking")),
])
B("విదేశాల్లో అతని ఏజెంట్లు ఉండేవాళ్ళు. పెద్ద డీలర్ల కేటలాగ్‌లు, జాబితాలు పోస్ట్‌లో పంపేవాళ్ళు.",
  "Videshaallo athani agentlu undevaallu. Peddha dealerla catalogue lu, jaabithaalu post lo pampevaallu.", 1, [
    S("a desk covered with 1920s antique-dealer catalogues, letters with foreign stamps and photographs of "
      "statues", "orders from across the world", "Paris and London letterheads, a magnifying glass, a fountain "
      "pen", "top-down shot, 35 mm lens", P=NOBODY, Sx=PALACE),
])
B("అతను స్వయంగా యూరప్, మిడిల్ ఈస్ట్ దేశాలు తిరిగి వస్తువులు కొన్నాడు.",
  "Athanu swayamgaa Europe, Middle East dheshaalu thirigi vasthuvulu konnaadu.", 1, [
    S("a 1920s steamship at a Bombay quay, crates stencilled 'HYDERABAD' being unloaded", "treasures arriving",
      "cranes, ropes, steam, porters", "wide shot, 24 mm lens",
      P="Bombay dock porters of the 1920s in dhotis and turbans, seen from behind", Sx=DOCKS, W=CLEAR, L=GOLD),
    P("Salar Jung III Egypt", "pan_left"),
])
B("అతని బంధువు ఒకరు చెప్పారు... అతను విందులు, పార్టీలకు డబ్బు ఖర్చు పెట్టలేదట.",
  "Athani bandhuvu okaru cheppaaru... athanu vindhulu, paartilaku dabbu kharchu pettaledhata.", 1, [
    S("an empty, silent banquet hall with a long table and covered chairs, while a lit room beyond is full of "
      "art", "no parties, only art", "dust sheets, an unlit chandelier, a doorway glowing with statues",
      "wide shot, 35 mm lens", P=NOBODY, Sx=PALACE, L=DRAMA),
])
B("ప్రతి రూపాయి కళా వస్తువులకే. ఏళ్ళు గడిచేకొద్దీ... చివరికి రాజభవనంలో చోటే మిగల్లేదట!",
  "Prathi roopaayi kalaa vasthuvulake. Ellu gadichekoddhee... chivariki raajabhavanamlo chote migalledhata!", 1, [
    S("a palace storeroom crammed to the ceiling: clocks, statues, swords, porcelain and crates in every corner",
      "no room left", "narrow paths between stacks, a ladder, lamps", "wide shot, 24 mm lens", P=NOBODY,
      Sx=VAULT, label="చోటే లేదు!"),
])
B("ఇలా దాదాపు నలభై ఏళ్ళలో... నలభై వేలకు పైగా వస్తువులు పోగయ్యాయి.",
  "Ilaa dhaadhaapu nalabhai ellalo... nalabhai velaku paigaa vasthuvulu pogayyaayi.", 1, [
    P("Salar Jung Museum collection", "zoom_out"),
    S("a time-lapse feel: a palace hall filling with more and more cabinets and statues, the light changing",
      "forty years of collecting", "calendars on the wall, cabinets multiplying", "wide locked-off shot, 24 mm "
      "lens", P=NOBODY, Sx=PALACE),
])
B("పెయింటింగ్‌లు, శిల్పాలు, గడియారాలు, ఆయుధాలు... చేతిరాత గ్రంథాలు కూడా. ఒక్కో గది ఒక్కో ప్రపంచం.",
  "Paintinglu, shilpaalu, gadiyaaraalu, aayudhaalu... chethiraatha granthaalu kooda. Okko gadhi okko prapancham.", 1,
  scene=CHECK("సేకరణలో ఏమున్నాయి?", [("పెయింటింగ్‌లు", True, 0.4), ("శిల్పాలు", True, 1.1),
                                     ("గడియారాలు", True, 1.8), ("ఆయుధాలు", True, 2.5)]),
  visual="checklist: what the collection holds", search="Salar Jung Museum")

# ================================================================ 2 THE VEIL
CUR.update(S=GALLERY, P=NOBODY, L=SPOT, G=G_COLD)
B("రాతితో చెక్కిన ఈ ముసుగు చూడండి. దీని వెనక ఉన్న పాలరాతి అమ్మాయి ఎవరు?",
  "Raathitho chekkina ee musugu choodandi. Dheeni venaka unna paalaraathi ammaayi evaru?", 2, [
    S(f"{REBECCA}, seen from the side in a pool of light", "a question in marble",
      "her bowed head, the veil's edge, the dark empty gallery", "profile medium shot, 85 mm lens"),
    P("Veiled Rebecca Salar Jung Museum", "zoom_in"),
], search="Veiled Rebecca")
B("ఆమె పేరు రెబెక్కా. బైబిల్ పాత నిబంధనలోని ఒక యువ వధువు.",
  "Aame peru Rebecca. Bible paatha nibandhanaloni oka yuva vadhuvu.", 2, [
    S("an ancient Mesopotamian desert at sunset: a young bride in flowing robes on a camel, a caravan behind",
      "the bride Rebecca", "a long veil in the wind, water jars, palm trees", "wide shot, 35 mm lens",
      P="a young woman in ancient Near-Eastern robes, seen from behind, and caravan servants",
      Sx="an ancient Mesopotamian desert landscape", W=CLEAR, L=GOLD, G=G_WARM),
])
B("కథ ప్రకారం, కాబోయే భర్త ఇస్సాక్‌ని చూడగానే... ఆమె ముఖానికి ముసుగు వేసుకుంది.",
  "Katha prakaaram, kaaboye bhartha Issac ni choodagaane... aame mukhaaniki musugu vesukundhi.", 2, [
    S("a young bride in ancient robes stepping down from a camel and drawing a veil over her face, a man praying "
      "in a far field", "the moment of the veil", "the veil mid-air, desert flowers, the sun low",
      "medium shot from the side, 50 mm lens, faces hidden", P="ancient Near-Eastern figures, faces hidden",
      Sx="an ancient desert field", W=CLEAR, L=GOLD, G=G_WARM),
])
B("సరిగ్గా ఆ క్షణాన్నే ఈ శిల్పంలో చెక్కారు. తల వంచి, కళ్ళు దించి నిలబడింది.",
  "Sariggaa aa kshanaanne ee shilpamlo chekkaaru. Thala vanchi, kallu dhinchi nilabadindhi.", 2, [
    P("Veiled Rebecca statue", "zoom_in"),
    S(f"{REBECCA}, her bowed head and lowered eyes beneath the veil", "modesty frozen in stone",
      "her left hand open at her side, fine folds", "medium close-up, 85 mm lens", motion="pan_left"),
])
B("చెక్కిన శిల్పి ఇటలీలోని మిలాన్‌కి చెందిన ప్రఖ్యాత శిల్పి... జియోవానీ మారియా బెంజోనీ.",
  "Chekkina shilpi Italy loni Milan ki chendhina prakhyaatha shilpi... Giovanni Maria Benzoni.", 2, [
    S("a 19th-century Italian sculptor's workshop: a half-finished veiled marble figure under a skylight",
      "the sculptor's studio", "chisels, mallets, rasps, a plaster model, marble chips on the floor",
      "wide shot, 35 mm lens", P="an Italian sculptor of the 1860s in a white smock, seen from behind",
      Sx=STUDIO, L=SKY, G=G_COLD),
])
B("సంవత్సరం ఎయిటీన్ సిక్స్టీ త్రీ. అంటే ఇప్పటికి నూట అరవై మూడేళ్ళ క్రితం.",
  "Samvathsaram eighteen sixty three. Ante ippatiki noota aravai moodella kritham.", 2,
  callout="1863", callout_sub="జి. ఎం. బెంజోనీ", search="Veiled Rebecca Benzoni")
B("ఇప్పుడు అసలు షాక్ చూడండి. ఈ శిల్పం గురించి మ్యూజియం మాటల్లోనే...",
  "Ippudu asalu shock choodandi. Ee shilpam gurinchi museum maatallone...", 2,
  scene=DOC("Veiled Rebecca Gallery", SJM_SITE, "ONE BLOCK OF MARBLE",
            ["Among the Museum's greatest treasures is the original marble sculpture Veiled Rebecca, created in "
             "1863 by the Italian sculptor Giovanni Maria Benzoni of Milan.",
             "Remarkably, both the figure and the seemingly transparent veil have been carved from a single block "
             "of marble."],
            "both the figure and the seemingly transparent veil have been carved from a single block of marble."),
  reveal=True, visual="document: the museum on the single block of marble", search="Veiled Rebecca")
B("ఆ అమ్మాయి, ఆ ముసుగు... రెండూ ఒకే పాలరాతి బండ నుంచి చెక్కినవే!",
  "Aa ammaayi, aa musugu... rendoo oke paalaraathi banda nunchi chekkinave!", 2, [
    S("a raw white marble block in a studio dissolving in the viewer's mind into the veiled bride, one shape",
      "one stone, two layers", "the block's rough edge, the smooth veiled face emerging", "medium shot, 50 mm lens",
      Sx=STUDIO, L=SKY, label="ఒకే రాయి!"),
])
B("రాయి గట్టిగా ఉంటుంది. కానీ ఇక్కడ అది గుడ్డలా మెత్తగా కనిపిస్తుంది.",
  "Raayi gattigaa untundhi. Kaani ikkada adhi guddalaa metthagaa kanipisthundhi.", 2, [
    P("Veiled Rebecca close up", "zoom_in"),
    S("macro of carved marble drapery folds that look like soft silk", "stone that looks soft",
      "light pooling in each fold", "macro, 100 mm lens", motion="pan_right"),
])
B("ముసుగు మడతలు, దుస్తుల ప్రతి పొర... దేనికదే వేర్వేరు అల్లికలా చెక్కాడు.",
  "Musugu madathalu, dhusthula prathi pora... dhenikadhe vervveru allikalaa chekkaadu.", 2, [
    S("detail of a marble statue's layered bridal clothes: a fringed shawl, a pleated skirt, a smooth veil",
      "each layer a different texture", "fringe threads, pleats, a beaded border, all stone", "macro slide, 100 mm "
      "lens"),
])
B("మరి రాయి పారదర్శకంగా ఎలా కనిపిస్తుంది? ఇక్కడ మాయ లేదు... నైపుణ్యం ఉంది.",
  "Mari raayi paaradharshakamgaa elaa kanipisthundhi? Ikkada maaya ledhu... naipunyam undhi.", 2, [
    S(f"{REBECCA}, a hand-held lamp light moving across the veil and the face showing through",
      "the secret of the veil", "light grazing the marble surface", "close-up, 85 mm lens", L=DRAMA),
])
B("విగ్రహాల పాలరాయి మీద పడ్డ కాంతి... ఉపరితలం కిందకు కొంచెం చొచ్చుకుపోతుంది.",
  "Vigrahaala paalaraayi meedha paddaa kaanthi... uparitham kindhaku konchem chochchukupothundhi.", 2, [
    S("a scientific-style close-up: a beam of light entering a white marble surface and glowing softly beneath it",
      "light under the skin of stone", "a soft inner glow, fine crystal grain", "macro, 100 mm lens",
      Sx=STUDIO, L=SKY),
])
B("అందుకే దానికి మెత్తని, ప్రాణం ఉన్నట్టు మెరుపు వస్తుంది. చర్మంలా అనిపిస్తుంది.",
  "Andhuke dhaaniki metthani, praanam unnattu merupu vasthundhi. Charmamlaa anipisthundhi.", 2, [
    P("Veiled Rebecca", "zoom_out"),
])
B("ఆ పారదర్శకత నిజం కాదు... అది బెంజోనీ చేతి నైపుణ్యం సృష్టించిన భ్రమ!",
  "Aa paaradharshakatha nijam kaadhu... adhi Benzoni chethi naipunyam srushtinchina bhrama!", 2, [
    S("a sculptor's hand with a fine rasp polishing a thin marble veil over a stone face",
      "the illusion is made", "marble dust in the skylight beam, a candle for checking thinness",
      "extreme close-up, 100 mm lens", P="only a sculptor's hand and forearm, 1860s white sleeve", Sx=STUDIO,
      L=SKY, label="భ్రమ"),
])
B("ఈ శిల్పాన్ని సాలార్ జంగ్ వన్... ఎయిటీన్ సెవెంటీ సిక్స్‌లో రోమ్‌లో కొన్నాడు.",
  "Ee shilpaanni Saalar Jung one... eighteen seventy six lo Rome lo konnaadu.", 2,
  scene=MAP([(ROME, "రోమ్, 1876", 0.4), (SJMUS, "హైదరాబాద్", 2.0)], [[5.0, 10.0], [85.0, 48.0]],
            routes=[(ROME, SJMUS, 1.0)]),
  visual="map: the Veiled Rebecca's journey from Rome to Hyderabad", search="Veiled Rebecca")
B("అంటే మ్యూజియం అతి పెద్ద ఖజానాను... సాలార్ జంగ్ త్రీ కొనలేదు! అతని తాత కొన్నాడు.",
  "Ante museum athi peddha khajaanaanu... Saalar Jung three konaledhu! Athani thaatha konnaadu.", 2, [
    S("a grandfather's silhouette in an 1870s turban beside the veiled statue, a boy's small silhouette beside it "
      "decades later, double exposure", "the grandfather's treasure", "one statue, two eras, soft fog",
      "medium shot, 50 mm lens", P=NOBLE, Sx=PALACE, L=LAMP, G=G_WARM),
], reveal=True)
B("మొదట దాదాపు తొంభై ఏళ్ళు అది దివాన్ దేవడీ రాజభవనంలోనే ఉండేది.",
  "Modhata dhaadhaapu thombhai ellu adhi Dewan Deodi raajabhavanamlone undedhi.", 2, [
    S("the veiled marble bride standing in a 1930s palace reception hall among mirrors and chandeliers",
      "the statue at home", "mirrored walls, glass lamps, Persian carpets", "wide shot, 35 mm lens",
      Sx=PALACE, L=LAMP, G=G_WARM),
    P("Dewan Deodi Veiled Rebecca", "pan_left"),
])
B("నైంటీన్ సిక్స్టీ ఎయిట్ నుంచి కొత్త మ్యూజియం భవనంలో నిలబడి ఉంది.",
  "Nineteen sixty eight nunchi kotha museum bhavanamlo nilabadi undhi.", 2, [
    P("Veiled Rebecca gallery Salar Jung Museum", "zoom_in"),
], search="Veiled Rebecca gallery")
B("కానీ అదే ప్రయాణంలో అతను ఇంకో వింత కొన్నాడు. ఈసారి రాయి కాదు, చెక్క.",
  "Kaani adhe prayaanamlo athanu inko vintha konnaadu. Eesaari raayi kaadhu, chekka.", 2, [
    S("a tall dark carved wooden statue under a cloth, being unveiled in a Paris shop of the 1870s",
      "a second secret", "gas lamps, a shop counter, the cloth sliding off", "medium shot, 50 mm lens",
      P="a Paris art dealer of the 1870s in a frock coat, seen from behind",
      Sx="a Paris antique shop of the 1870s", L=LAMP, G=G_WARM),
])
B("ఒకే చెక్క బొమ్మ. ముందు నుంచి చూస్తే ఒక మగాడు, తలపై ముసుగు ఉన్న కోటు, పెదవులపై వంకర నవ్వు.",
  "Oke chekka bomma. Mundhu nunchi chusthe oka magaadu, thalapai musugu unna kotu, pedhavulapai vankara navvu.", 2, [
    P("Mephistopheles and Margaretta Salar Jung", "zoom_in"),
    S("a carved wooden figure of a gaunt man in a hooded cloak and heeled boots with a sly smile, on a dark "
      "pedestal, a mirror behind", "the devil's agent", "polished sycamore grain, the cloak's folds",
      "medium shot, 50 mm lens", L=DRAMA),
], search="Mephistopheles and Margaretta")
B("కానీ వెనుక ఉన్న అద్దంలో చూస్తే... అక్కడ ఒక అమాయకమైన అమ్మాయి!",
  "Kaani venuka unna addhamlo chusthe... akkada oka amaayakamaina ammaayi!", 2, [
    S("a carved wooden double statue on a turntable-like pedestal, a gilt mirror behind showing a demure girl "
      "carved on its back", "the hidden second face", "the mirror reflection, the girl holding a prayer book",
      "medium shot, 50 mm lens", L=DRAMA, frm="still", v=(
          "the wooden statue of the hooded man faces us; a mirror stands behind it.",
          "the camera slowly arcs around the statue towards the mirror.",
          "the mirror and then the back reveal a shy girl with a prayer book carved in the same wood.",
          "slow 90-degree orbit around the statue",
          "the statue is solid and unchanging; only the camera moves",
          "a soft creak, a low string note")),
], reveal=True, search="Mephistopheles and Margaretta")
B("చేతిలో ప్రార్థన పుస్తకం, కిందికి దించిన కళ్ళు. ఇద్దరూ ఒకే చెక్క దుంగలో!",
  "Chethilo praarthana pusthakam, kindhiki dhinchina kallu. Iddharoo oke chekka dhungalo!", 2, [
    P("Double Statue Salar Jung Museum", "zoom_in"),
    S("a single sycamore log beside a sketch of two back-to-back figures, a carver's tools", "one log, two people",
      "wood shavings, the grain, a pencil sketch", "close-up, 50 mm lens", Sx=STUDIO, L=SKY, label="ఒకే దుంగ"),
])
B("వాళ్ళిద్దరూ జర్మన్ రచయిత గొయెతే రాసిన ప్రసిద్ధ నాటకం... 'ఫాస్ట్'లోని పాత్రలు.",
  "Vaalliddharoo German rachayitha Goethe raasina prasiddha naatakam... 'Faust' loni paathralu.", 2, [
    S("an old leather-bound book of Goethe's Faust open on a desk, a quill, candle light", "the story behind",
      "German blackletter type, a woodcut of a hooded figure", "close-up, 50 mm lens", Sx=STUDIO, L=LAMP,
      G=G_WARM),
])
B("అతను మెఫిస్టోఫిలిస్, దెయ్యం దూత, చెడుకు గుర్తు. ఆమె మార్గరెట్టా, మంచితనానికి గుర్తు.",
  "Athanu Mephistopheles, dheyyam dhootha, chedduku gurthu. Aame Margaretta, manchithanaaniki gurthu.", 2, [
    S("split lighting on the wooden double statue: red light on the hooded man's side, soft white on the girl's",
      "evil and good", "the two faces back to back, the grain continuous", "medium shot, 50 mm lens", L=DRAMA,
      G=G_MUSE),
])
B("చెక్కిన ఫ్రెంచ్ శిల్పి పేరు ఎవరికీ తెలియదు. అదీ ఒక చిన్న రహస్యమే.",
  "Chekkina French shilpi peru evarikee theliyadhu. Adhee oka chinna rahasyame.", 2,
  scene=SPLIT("Veiled Rebecca", "రాతిలో గుడ్డ", "Mephistopheles and Margaretta", "ఒక దుంగలో ఇద్దరు"),
  visual="split: Veiled Rebecca vs the Double Statue", search="Mephistopheles and Margaretta")

# ================================================================ 3 THE CLOCK
CUR.update(S=CLOCKHALL, P=NOBODY, L=LAMP, G=G_MUSE)
B("ఇప్పుడు ఆ గడియారం మనిషి దగ్గరికి వెళ్దాం. ఇక్కడ రోజూ ఒక నాటకం జరుగుతుంది.",
  "Ippudu aa gadiyaaram manishi dhaggariki veldhaam. Ikkada rojoo oka naatakam jaruguthundhi.", 3, [
    P("Salar Jung Museum clock room", "zoom_in"),
    S("a dark clock hall with dozens of antique clocks ticking on the walls", "a daily show", "pendulums, gilded "
      "dials, glass domes", "wide shot, 24 mm lens", motion="pan_left"),
], search="Salar Jung Museum clocks")
B("ప్రతి గంటకూ ముందు, సాలార్ జంగ్ మ్యూజియం క్లాక్ హాల్‌లో జనం గుంపులు గుంపులుగా చేరిపోతారు.",
  "Prathi gantaku mundhu, Salar Jung Museum clock halllo janam gumpulu gumpulugaa cheripothaaru.", 3, [
    S("a crowd of families gathering in front of a giant gilded clock, children lifted on shoulders",
      "waiting for the hour", "phones lowered, eyes up, a rope barrier", "wide shot from behind the crowd, 35 mm "
      "lens", P=VISITORS),
])
B("పిల్లలు, పెద్దలు... అందరి కళ్ళూ ఒకే పెద్ద గడియారం మీద. అందరూ సెకన్లు లెక్కపెడుతున్నారు.",
  "Pillalu, peddhalu... andhari kallu oke peddha gadiyaaram meedha. Andharoo secondlu lekkapeduthunnaaru.", 3, [
    P("Salar Jung Museum musical clock crowd", "zoom_out"),
], search="Salar Jung Museum musical clock")
B("దాని పైభాగంలో ఒక చిన్న లోహపు పనిశాల దృశ్యం చెక్కి ఉంటుంది. అదే ఈ నాటకానికి స్టేజ్.",
  "Dhaani paibhaagamlo oka chinna lohapu panishaala dhrushyam chekki untundhi. Adhe ee naatakaaniki stage.", 3, [
    S("a carved miniature metal-workshop scene at the top of a giant clock: an anvil, a tiny forge, a little door",
      "the stage of the show", "gilded details, a tiny bell on a frame", "close-up, 85 mm lens"),
])
B("గంట కావడానికి కొన్ని సెకన్ల ముందు... ఆ చిన్న తలుపు తెరుచుకుంటుంది.",
  "Ganta kaavadaaniki konni secondla mundhu... aa chinna thalupu theruchukuntundhi.", 3, [
    S("a tiny door at the top of a giant gilded clock opening, a small bearded metalsmith figure stepping out",
      "the door opens", "the minute hand touching twelve, the crowd's raised faces blurred below",
      "close-up from below, 70 mm lens", hero=True, frm="still", v=(
          "the minute hand clicks onto twelve; the little door is shut.",
          "the door swings open and a tiny bearded metalsmith figure slides out with a hammer.",
          "his helper figure beside him starts moving; the hammer rises.",
          "slow push in from below",
          "clockwork motion only: small jerky mechanical moves; the clock case stays still",
          "loud ticking, a clockwork whirr, a hush in the crowd")),
])
B("లోపలి నుంచి ఒక చిన్న బొమ్మ మనిషి బయటికొచ్చి... గంటను కొడతాడు!",
  "Lopali nunchi oka chinna bomma manishi bayatikochchi... gantanu kodathaadu!", 3, [
    S("a tiny metal figure striking a small bell with a hammer at the top of a gilded clock, a spark of light",
      "the strike", "the bell vibrating, motion streak on the hammer", "macro, 100 mm lens", label="ఠంగ్!"),
    P("Salar Jung musical clock figure", "zoom_in"),
], reveal=True, search="Salar Jung Museum musical clock")
B("ఎన్ని గంటలైతే అన్నిసార్లు కొడతాడు! పన్నెండు గంటలకు... సరిగ్గా పన్నెండు దెబ్బలు.",
  "Enni gantalaithe annisaarlu kodathaadu! Pannendu gantalaku... sariggaa pannendu dhebbalu.", 3, [
    S("a gilded clock dial at twelve o'clock, twelve glowing marks appearing around it like sound waves",
      "twelve strikes", "Roman numerals, ormolu cherubs", "close-up, 50 mm lens"),
])
B("అతని పక్కన ఒక సహాయకుడి బొమ్మ ఉంటుంది. దాని కదలిక సెకన్లను లెక్కిస్తుంది.",
  "Athani pakkana oka sahaayakudi bomma untundhi. Dhaani kadhalika secondlanu lekkisthundhi.", 3, [
    S("two tiny metal figures at a miniature anvil: a metalsmith with a hammer and a helper working bellows",
      "the helper counts seconds", "gilded miniature tools, a small forge glow", "macro, 100 mm lens"),
])
B("పని అయిపోగానే ఆ బొమ్మలు మళ్ళీ తలుపు లోపలికి వెళ్ళిపోతాయి. మళ్ళీ గంట వరకూ.",
  "Pani aipogaane aa bommalu malli thalupu lopaliki vellipothaayi. Malli ganta varakoo.", 3,
  scene=DOC("Musical Clock", GAC, "EVERY HOUR",
            ["A few seconds before the hour, tiny mechanised figures emerge through a door to strike the toy bell.",
             "While the hammer of the metalsmith strikes the hours, the movement of his assistant marks the passage "
             "of the seconds. Once done the tiny figures go back through the door."],
            "tiny mechanised figures emerge through a door to strike the toy bell."),
  visual="document: the museum's description of the musical clock", search="Salar Jung Museum musical clock")
B("ఈ గడియారం సమయం మాత్రమే కాదు... రోజు, తేదీ, నెల కూడా చూపిస్తుంది.",
  "Ee gadiyaaram samayam maathrame kaadhu... roju, thedhee, nela kooda choopisthundhi.", 3, [
    S("small subsidiary dials on an ornate clock face showing day, date and month", "more than time",
      "enamel dials, blued steel hands, ormolu frame", "close-up, 85 mm lens"),
    P("Salar Jung Museum clock dial", "pan_right"),
])
B("దీన్ని సాలార్ జంగ్ త్రీ... ఇంగ్లాండ్‌లోని కుక్ అండ్ కెల్వీ నుంచి కొన్నాడు.",
  "Dheenni Saalar Jung three... England loni Cooke and Kelvey nunchi konnaadu.", 3, [
    S("a 19th-century clockmaker's showroom with tall gilded clocks, a gentleman's gloved hand signing a receipt",
      "the purchase", "a ledger, a fountain pen, brass clocks ticking", "close-up, 50 mm lens",
      P="only a gloved hand in a dark sleeve", Sx="a 19th-century British clockmaker's showroom", G=G_WARM),
])
B("ఇది పందొమ్మిదో శతాబ్దపు బ్రిటిష్ గడియారం. చుట్టూ బంగారు రంగు లోహపు నగిషీలు.",
  "Idhi pandhommidho shathaabdhapu British gadiyaaram. Chuttoo bangaaru rangu lohapu nagishilu.", 3, [
    P("Salar Jung Museum musical clock", "zoom_in"),
    S("gilded ormolu decoration on a clock case: winged cherubs, acanthus leaves, floral wreaths",
      "gold on the case", "polished gilt metal, deep shadows", "macro slide, 100 mm lens", motion="pan_left"),
], search="Salar Jung Museum musical clock")
B("ఆ రోజుల్లో యూరప్‌లో ఇలాంటి వింత గడియారాలకు చాలా క్రేజ్ ఉండేది.",
  "Aa rojullo Europe lo ilaanti vintha gadiyaaraalaku chaalaa craze undedhi.", 3, [
    S("a 19th-century European salon with ladies and gentlemen gathered around a mechanical curio clock",
      "a European fashion", "candles, silk dresses, top hats, the clock on a mantelpiece",
      "wide shot, 35 mm lens", P="19th-century European ladies and gentlemen, faces soft",
      Sx="a 19th-century European salon", L=LAMP, G=G_WARM),
])
B("ఆ హాల్‌లో ఇంకా ఎన్నో గడియారాలు. పక్షి పంజరం గడియారాలు, గ్రాండ్‌ఫాదర్ గడియారాలు.",
  "Aa hall lo inkaa enno gadiyaaraalu. Pakshi panjaram gadiyaaraalu, grandfather gadiyaaraalu.", 3, [
    S("a gilded birdcage clock with a tiny mechanical bird beside a tall wooden grandfather clock",
      "more wonders", "cage bars, feathers of enamel, a pendulum", "medium shot, 50 mm lens"),
    P("Salar Jung Museum clock gallery", "zoom_out"),
])
B("లోపలి చక్రాలన్నీ బయటికే కనిపించే స్కెలిటన్ గడియారాలు కూడా ఇక్కడ ఉన్నాయి. అస్థిపంజరం లాగా!",
  "Lopali chakraalanni bayatike kanipinche skeleton gadiyaaraalu kooda ikkada unnaayi. Asthipanjaram laagaa!", 3, [
    S("an English skeleton clock under a glass dome with all its gears and springs visible", "the clock's bones",
      "brass wheels, a fusee chain, spring coils", "close-up, 85 mm lens", label="స్కెలిటన్"),
])
B("ఫ్రాన్స్, ఇంగ్లాండ్, స్విట్జర్లాండ్, జర్మనీ... ఫ్రెంచ్ రాజుల కాలం నాటివి కూడా.",
  "France, England, Switzerland, Germany... French raajula kaalam naativi kooda.", 3,
  scene=CHECK("క్లాక్ రూమ్", [("ఫ్రాన్స్", True, 0.3), ("ఇంగ్లాండ్", True, 0.9), ("స్విట్జర్లాండ్", True, 1.5),
                            ("జర్మనీ", True, 2.1)]),
  visual="checklist: where the clocks came from", search="Salar Jung Museum clocks")
B("కానీ గడియారాల కంటే విలువైనవి... చక్రవర్తుల చేతుల్లో తిరిగిన వస్తువులు.",
  "Kaani gadiyaaraala kante viluvainavi... chakravarthula chethullo thirigina vasthuvulu.", 3, [
    S("a jewelled jade dagger lying on a velvet cushion in a dark showcase, a gold-lettered Persian seal beside it",
      "imperial hands", "rubies, emeralds, gold wire, a faded seal", "close-up, 85 mm lens", Sx=GALLERY,
      L=SPOT),
])

# ================================================================ 4 EMPERORS' THINGS
CUR.update(S=GALLERY, P=NOBODY, L=SPOT, G=G_MUSE)
B("ఇప్పుడు ఇంకో ప్రశ్న. మొఘల్ చక్రవర్తుల గుర్తులు హైదరాబాద్‌లో ఎలా ఉన్నాయి?",
  "Ippudu inko prashna. Mughal chakravarthula gurthulu Hyderabad lo elaa unnaayi?", 4, [
    S("a Mughal emperor's silhouette in a jewelled turban on a terrace of a red fort, a dagger at his belt",
      "the emperors' world", "red sandstone arches, a falcon, sunset", "wide shot, 35 mm lens",
      P="a Mughal emperor seen only as a silhouette from behind", Sx="a Mughal palace terrace in red sandstone",
      W=CLEAR, L=GOLD, G=G_WARM),
])
B("మ్యూజియంలో ఒక జేడ్ గ్యాలరీ ఉంది. జేడ్ అంటే ఆకుపచ్చని గట్టి రాయి.",
  "Museum lo oka jade gallery undhi. Jade ante aakupachchani gatti raayi.", 4, [
    P("Salar Jung Museum jade gallery", "zoom_in"),
    S("pale green and white jade cups, mirror backs and plates glowing in a dark showcase", "the jade room",
      "translucent stone, carved flowers, gold inlay", "medium shot, 50 mm lens", motion="pan_right"),
], search="Salar Jung Museum jade")
B("మ్యూజియం ప్రకారం, ప్రపంచంలోని పెద్ద జేడ్ సేకరణల్లో ఇదీ ఒకటి కావచ్చు.",
  "Museum prakaaram, prapanchamloni peddha jade sekaranallo idhee okati kaavachchu.", 4, [
    S("a long wall of jade objects in showcases, glowing green in the dark", "one of the largest",
      "hundreds of carved jade pieces, reflections", "wide shot, 24 mm lens", label="జేడ్"),
])
B("ఇక్కడ దాదాపు నూట ముప్పై జేడ్ పిడి బాకులు ఉన్నాయి. చాలావాటిలో రత్నాలు పొదిగారు.",
  "Ikkada dhaadhaapu noota muppai jade pidi baakulu unnaayi. Chaalaavaatilo rathnaalu podhigaaru.", 4, [
    S("rows of jade-handled daggers inlaid with diamonds, rubies and emeralds", "a hundred and thirty daggers",
      "carved horse-head and flower hilts, curved blades", "macro slide, 100 mm lens"),
    P("jade hilted dagger Mughal", "zoom_out"),
], search="jade hilted dagger Salar Jung")
B("ఒక బాకు జహంగీర్ చక్రవర్తిది అని చెబుతారు. ఇంకొకటి నూర్జహాన్ పండ్ల కత్తి.",
  "Oka baaku Jahangir chakravarthidhi ani chebuthaaru. Inkokati Noorjahan pandla katthi.", 4, [
    S("a jade dagger and a small jewelled fruit knife side by side on dark velvet, a Mughal miniature behind",
      "an emperor's dagger and an empress's knife", "gemstone inlay, a painted court scene blurred",
      "close-up, 85 mm lens"),
])
B("షాజహాన్, ఔరంగజేబులతో ముడిపడిన ఆయుధాలు కూడా... ఈ మ్యూజియంలోనే ఉన్నాయి.",
  "Shahjahan, Aurangzeb latho mudipadina aayudhaalu kooda... ee museum lone unnaayi.", 4, [
    P("Salar Jung Museum arms and armour", "zoom_in"),
    S("a museum wall of Mughal swords, shields and a jade archer's ring in a showcase", "imperial weapons",
      "damascus steel patterns, gold koftgari, a round shield", "medium shot, 50 mm lens", motion="pan_left"),
], search="Salar Jung Museum arms")
B("కానీ అన్నిటికంటే పాతది... ఒక చిన్న తెల్లని జేడ్ ఖురాన్ స్టాండ్.",
  "Kaani annitikante paathadhi... oka chinna thellani jade Quran stand.", 4, [
    S("a small folding book-stand (rehal) of white jade on black velvet, a faint inscription along its edge",
      "the oldest piece", "creamy translucent jade, delicate carving", "close-up, 85 mm lens"),
])
B("దానిపై ఢిల్లీ సుల్తాన్ షంసుద్దీన్ ఇల్తుత్మిష్ పేరు... అందంగా చెక్కి ఉంది.",
  "Dhaanipai Delhi Sultan Shamsuddin Iltutmish peru... andhamgaa chekki undhi.", 4, [
    S("macro of an Arabic inscription carved into white jade, light raking across the letters",
      "a sultan's name", "fine calligraphy, polished stone", "macro, 100 mm lens", label="ఇల్తుత్మిష్"),
])
B("పన్నెండు వందల తొమ్మిది నాటిది. భారత్‌లో ఇస్లామిక్ జేడ్‌కి ఇదే అతి పాత ఉదాహరణ!",
  "Pannendu vandhala thommidhi naatidhi. Bhaarath lo Islamic jade ki idhe athi paatha udhaaharana!", 4,
  scene=DOC("Treasures of Salar Jung Museum", GAC, "THE EARLIEST JADE",
            ["This miniature portable Quran stand in white jade, is inscribed with the name of 'Shamsuddin "
             "Iltamish', and dates to 607 of the Hijri era.",
             "It is the earliest and therefore most precious example of Islamic jade in India."],
            "It is the earliest and therefore most precious example of Islamic jade in India."),
  reveal=True, visual="document: the Iltutmish jade Quran stand", search="Iltutmish jade")
B("చేతిరాత గ్రంథాల గదిలో... ఇంకా పెద్ద ఆశ్చర్యాలు మన కోసం ఎదురుచూస్తున్నాయి.",
  "Chethiraatha granthaala gadhilo... inkaa peddha aashcharyaalu mana kosam edhuruchoosthunnaayi.", 4, [
    P("Salar Jung Museum manuscripts", "zoom_in"),
    S("a dim manuscript room: illuminated Persian and Arabic books open under glass, gold borders shining",
      "the book treasures", "gold leaf, lapis blue, calligraphy", "wide shot, 35 mm lens", motion="pan_right"),
], search="Salar Jung Museum manuscripts")
B("తొమ్మిదో శతాబ్దం నాటి ఖురాన్... నీలిమందు రంగు చర్మపత్రంపై రాసింది.",
  "Thommidho shathaabdham naati Quran... neelimandhu rangu charmapathrampai raasindhi.", 4, [
    S("an ancient Quran page on deep indigo parchment with flowing golden script", "a 9th-century book",
      "indigo-dyed vellum, gold letters, worn edges", "macro, 100 mm lens", label="9వ శతాబ్దం"),
])
B("ఇంకో ఖురాన్ మీద జహంగీర్, షాజహాన్, ఔరంగజేబు... ముగ్గురి రాతలూ ఉన్నాయి.",
  "Inko Quran meedha Jahangir, Shahjahan, Aurangzeb... mugguri raathaloo unnaayi.", 4, [
    S("an illuminated manuscript flyleaf with three different Persian inscriptions and seals in the margins",
      "three emperors' handwriting", "red and black ink seals, gold rulings", "close-up, 85 mm lens"),
])
B("అక్బర్, ఔరంగజేబు, జహనారా బేగం ముద్రలు, సంతకాలు ఉన్న ప్రతులు కూడా ఉన్నాయి.",
  "Akbar, Aurangzeb, Jahanara Begum mudhralu, santhakaalu unna prathulu kooda unnaayi.", 4,
  scene=CHECK("చక్రవర్తుల గుర్తులు", [("అక్బర్", True, 0.3), ("జహంగీర్", True, 0.9), ("షాజహాన్", True, 1.5),
                                    ("ఔరంగజేబు", True, 2.1)]),
  visual="checklist: emperors whose marks are in the collection", search="Mughal manuscript seal")
B("ఒక హాఫిజ్ కవితల పుస్తకం... అది అక్బర్‌కి కానుకగా వచ్చిందని జహంగీర్ స్వయంగా రాశాడు.",
  "Oka Hafiz kavithala pusthakam... adhi Akbar ki kaanukagaa vachchindhani Jahangir swayamgaa raasaadu.", 4, [
    S("an old Persian poetry book open, a royal note in the margin, a quill and seal beside it",
      "a gift to Akbar", "Nastaliq script, gold-flecked paper, a red seal", "close-up, 85 mm lens"),
    P("Diwan of Hafiz manuscript", "zoom_out"),
])
B("ఆయుధాల గ్యాలరీలో, టిప్పు సుల్తాన్ పేరున్న ఒక రివాల్వర్ కూడా ఉంది.",
  "Aayudhaala gallery lo, Tippu Sultan perunna oka revolver kooda undhi.", 4, [
    S("an antique revolver engraved with a tiger-stripe pattern in a museum showcase", "the tiger's gun",
      "engraved steel, a carved grip, a brass label", "close-up, 85 mm lens"),
])
B("టిప్పు సుల్తాన్‌వి అని చెప్పే రెండు దంతపు కుర్చీలు, సాలార్ జంగ్ మ్యూజియంలో ఉన్నాయి.",
  "Tipu Sultanvi ani cheppe rendu dhanthapu kurchilu, Salar Jung Museumlo unnaayi.", 4, [
    P("Ivory chair Tipu Sultan Salar Jung Museum", "zoom_in"),
], search="Ivory chair Tipu Sultan")
B("ఫ్రాన్స్ రాజు పదహారో లూయీ... టిప్పు సుల్తాన్‌కి ఇచ్చిన కానుక అని చెబుతారు.",
  "France raaju padhahaaro Louis... Tippu Sultan ki ichchina kaanuka ani chebuthaaru.", 4, [
    S("an 18th-century French royal court scene: a gift of ivory chairs being crated for a voyage to India",
      "a royal gift, so the story goes", "gilded salon, a ship painting on the wall, crates",
      "wide shot, 35 mm lens", P="18th-century French courtiers in wigs, seen from behind",
      Sx="an 18th-century French palace salon", L=LAMP, G=G_WARM),
])
B("ఆ కుర్చీ చేతులు పులి తలల్లా, కాళ్ళు జంతువుల పాదాల్లా చెక్కారు.",
  "Aa kurchee chethulu puli thalallaa, kaallu janthuvula paadhaallaa chekkaaru.", 4, [
    S("close-up of an ivory chair's armrest carved as a tiger's head, lattice work behind",
      "the tiger arms", "fine ivory lattice, animal-paw feet", "macro, 100 mm lens", label="పులి తల"),
])
B("ఇనుప మేకులు ఒక్కటీ లేవు. జాయింట్లన్నింటికీ దంతపు మేకులే వాడారు! అందం చెడకూడదని.",
  "Inupa mekulu okkatee levu. Jointlannintikee dhanthapu mekule vaadaaru! Andham chedakoodadhani.", 4, [
    S("extreme close-up of an ivory chair joint fixed with tiny ivory pegs instead of metal nails",
      "no metal anywhere", "ivory grain, peg heads, smooth joints", "macro, 100 mm lens"),
])
B("సాలార్ జంగ్ త్రీ చనిపోయే ముందు కొన్న ఆఖరి వస్తువు ఇదే అని కూడా అంటారు.",
  "Saalar Jung three chanipoye mundhu konna aakhari vasthuvu idhe ani kooda antaaru.", 4, [
    S("a nobleman's silhouette touching the carved arm of an ivory chair in a lamp-lit palace room",
      "the last purchase, as told", "dust sheets, an open crate, evening light", "medium shot from behind, "
      "50 mm lens", P=NOBLE, Sx=PALACE, L=LAMP, G=G_WARM),
])
B("కానీ ఇక్కడ ఒక నిజాయితీ ట్విస్ట్ ఉంది. ఈ కథను మ్యూజియం కూడా పూర్తిగా ఒప్పుకోలేదు!",
  "Kaani ikkada oka nijaayithee twist undhi. Ee kathanu museum kooda poorthigaa oppukoledhu!", 4, [
    S("an ivory chair under a museum spotlight with a large question mark of light projected behind it",
      "a doubt", "a brass label, the tiger arm in shadow", "medium shot, 50 mm lens", L=DRAMA, label="నిజమా?"),
])
B("మ్యూజియం సొంత వెబ్‌సైట్ ఈ కుర్చీల గురించి ఏం రాసిందో చూడండి.",
  "Museum sontha website ee kurchila gurinchi em raasindho choodandi.", 4,
  scene=DOC("Ivory Carvings Gallery", SJM_SITE, "SHOULD BE VERIFIED",
            ["Another notable exhibit is a pair of ivory-inlaid chairs believed to have belonged to Tipu Sultan "
             "and traditionally said to have been presented to him by King Louis XVI of France. (This attribution "
             "should be verified.)"],
            "(This attribution should be verified.)"),
  reveal=True, visual="document: the museum says the Tipu attribution should be verified", search="Ivory chair")
B("అంటే లూయీ కానుక అనేది ఒక నమ్మకం మాత్రమే. గట్టి రుజువు ఇంకా దొరకలేదు.",
  "Ante Louis kaanuka anedhi oka nammakam maathrame. Gatti rujuvu inkaa dhorakaledhu.", 4, [
    P("Salar Jung Museum ivory", "zoom_out"),
    S("a magnifying glass over an old French inventory ledger, a sketch of a chair, question marks in pencil",
      "the proof is missing", "yellowed paper, ink, lamp light", "close-up, 50 mm lens", L=LAMP, G=G_WARM),
])

# ================================================================ 5 NO HEIR
CUR.update(S=PALACE, P=NOBLE, L=LAMP, G=G_WARM)
B("ఇప్పుడు అసలు ప్రశ్న. ఇంత ఖజానా ఉన్న మనిషికి... వారసుడు ఎవరు?",
  "Ippudu asalu prashna. Intha khajaanaa unna manishiki... vaarasudu evaru?", 5, [
    S("the silhouette of an old nobleman sitting alone in a vast hall of treasures, one lamp burning",
      "the question of an heir", "statues, clocks, cabinets in shadow", "wide shot from behind, 24 mm lens"),
])
B("నైంటీన్ ఫోర్టీ నైన్, మార్చి రెండో తేదీ. సాలార్ జంగ్ త్రీ కన్నుమూశాడు.",
  "Nineteen forty nine, March rendo thedhee. Saalar Jung three kannumoosaadu.", 5,
  callout="2 మార్చి 1949", search="Salar Jung III")
B("అతను జీవితాంతం పెళ్లి చేసుకోలేదు. భార్య లేదు, పిల్లలు లేరు.",
  "Athanu jeevithaantham pelli chesukoledhu. Bhaarya ledhu, pillalu leru.", 5, [
    S("an empty carved chair with a folded black sherwani and a red Rumi cap on it, lamp light",
      "he left no child", "a closed book, prayer beads, silence", "medium shot, 50 mm lens", P=NOBODY),
])
B("నలభై వేలకు పైగా వస్తువులు... ఒక్క వారసుడు కూడా లేకుండా మిగిలిపోయాయి.",
  "Nalabhai velaku paigaa vasthuvulu... okka vaarasudu kooda lekundaa migilipoyaayi.", 5, [
    S("a palace hall full of covered statues and cabinets under white dust sheets, doors locked", "no heir",
      "a padlock on a cabinet, dust in a light beam", "wide shot, 24 mm lens", P=NOBODY, Sx=VAULT,
      label="వారసుడు?"),
])
B("అతనికి వాటిని ఇంకో పెద్ద భవనంలోకి మార్చే ప్లాన్ ఉండేదట. కానీ ఆ లోపే వెళ్ళిపోయాడు.",
  "Athaniki vaatini inko peddha bhavanamloki maarche plan undedhata. Kaani aa lope vellipoyaadu.", 5, [
    S("an unrolled architect's plan of a large palace on a desk, weighted by a clock and a dagger",
      "the plan he never finished", "faded blue lines, a dried-up inkpot", "top-down shot, 35 mm lens", P=NOBODY),
])
B("ఇప్పుడు కుటుంబం ముందు రెండు దారులు. అందరూ పంచుకోవడమా? లేక దేశానికి ఇవ్వడమా?",
  "Ippudu kutumbam mundhu rendu dhaarulu. Andharoo panchukovadamaa? Leka dheshaaniki ivvadamaa?", 5,
  scene=SPLIT("Dewan Deodi Hyderabad", "పంచుకోవడమా?", "Salar Jung Museum building", "దేశానికా?"),
  visual="split: divide it or give it to the nation", search="Dewan Deodi")
B("పంచుకుంటే ఏమయ్యేది? ఆ కుటుంబ వారసుడు ఒకరు తర్వాత చెప్పిన మాట వినండి.",
  "Panchukunte emayyedhi? Aa kutumba vaarasudu okaru tharvaatha cheppina maata vinandi.", 5, [
    S("family members in 1949 clothes gathered around a long table in a palace room, seen from behind, papers "
      "spread out", "the family council", "lamps, a list of objects, cups of tea", "wide shot, 35 mm lens",
      P="Hyderabadi family members in 1949: men in sherwanis, women in sarees and dupattas, seen from behind"),
])
B("ఏదో ఒక రోజు అవి అమ్ముడుపోయేవి... బహుశా దేశం దాటి వెళ్ళిపోయేవి కూడా.",
  "Edho oka roju avi ammudupoyevi... bahushaa dhesham dhaati vellipoyevi kooda.", 5, [
    S("a ghostly vision: crates of statues and clocks being loaded onto a foreign ship at night",
      "what could have happened", "a foggy harbour, cranes, a ship's lights", "wide shot, 24 mm lens",
      P=NOBODY, Sx=DOCKS, W="night fog", L="cold moonlight", G=G_MUSE),
])
B("కానీ కుటుంబ సభ్యులు కలిసి ఒక నిర్ణయం తీసుకున్నారు... మొత్తం ఖజానా దేశానికే!",
  "Kaani kutumba sabhyulu kalisi oka nirnayam theesukunnaaru... mottham khajaanaa dheshaanike!", 5, [
    S("the great palace doors swinging open and morning light flooding a hall of statues and clocks",
      "the gift to the nation", "dust sheets lifting, chandeliers catching light", "wide shot, 24 mm lens",
      P=NOBODY, L=GOLD, label="దేశానికే!", hero=True, v=(
          "the tall carved palace doors are shut; dust sheets cover the treasures in darkness.",
          "the doors swing open and warm morning light floods across the hall.",
          "the dust sheets lift in the breeze, revealing statues and clocks glowing in the light.",
          "slow dolly forward through the opening doors",
          "realistic cloth and dust motion; the statues and the room stay solid",
          "a door creak, a rising string swell, birds outside")),
], reveal=True)
B("నైంటీన్ ఫిఫ్టీ వన్, డిసెంబర్ పదహారు. దివాన్ దేవడీలోనే మ్యూజియం తెరుచుకుంది.",
  "Nineteen fifty one, December padhahaaru. Dewan Deodi lone museum theruchukundhi.", 5,
  callout="16 డిసెంబర్ 1951", search="Inauguration of the Salar Jung Museum by Prime Minister Jawaharlal Nehru")
B("దాన్ని ప్రారంభించింది ఎవరో తెలుసా? దేశ మొదటి ప్రధాని జవహర్‌లాల్ నెహ్రూ.",
  "Dhaanni praarambhinchindhi evaro thelusaa? Dhesha modhati pradhaani Jawaharlal Nehru.", 5, [
    P("Inauguration of the Salar Jung Museum by Prime Minister Jawaharlal Nehru", "zoom_in"),
], search="Inauguration of the Salar Jung Museum Nehru")
B("నైంటీన్ ఫిఫ్టీ ఎయిట్‌లో... కుటుంబం మొత్తం సేకరణను భారత ప్రభుత్వానికి ఇచ్చేసింది.",
  "Nineteen fifty eight lo... kutumbam mottham sekarananu Bhaaratha prabhuthvaaniki ichchesindhi.", 5, [
    S("a 1958 government office: a deed of gift on a desk being signed, an Ashoka emblem on the wall",
      "the formal gift", "a fountain pen, stamp paper, files tied with red tape", "close-up, 50 mm lens",
      P="only hands in 1950s sleeves", Sx="a 1950s Government of India office", L=LAMP),
])
B("నైంటీన్ సిక్స్టీ వన్‌లో పార్లమెంట్ ఈ మ్యూజియం కోసమే ఒక ప్రత్యేక చట్టం చేసింది.",
  "Nineteen sixty one lo Parliament ee museum kosame oka prathyeka chattam chesindhi.", 5,
  scene=DOC("History of SJM", SJM_SITE, "NATIONAL IMPORTANCE",
            ["Finally, in 1961, through an Act of Parliament, the Salar Jung Museum, along with its library, was "
             "declared an 'Institution of National Importance' by the Government of India."],
            "declared an 'Institution of National Importance' by the Government of India."),
  visual="document: the 1961 Act of Parliament", search="Salar Jung Museum")
B("అప్పటి నుంచి ఇది జాతీయ ప్రాముఖ్యత ఉన్న సంస్థ. బోర్డుకు తెలంగాణ గవర్నర్ చైర్మన్.",
  "Appati nunchi idhi jaatheeya praamukhyatha unna samstha. Boarduku Telangana Governor chairman.", 5, [
    P("Salar Jung Museum", "zoom_out"),
    S("a museum board meeting room with a long table, files and a portrait wall, empty chairs",
      "a national institution", "name plates, glasses of water, a window over the Musi", "wide shot, 35 mm lens",
      P=NOBODY, Sx=GALLERY, L=GOLD, G=G_MUSE),
])
B("నైంటీన్ సిక్స్టీ ఎయిట్‌లో సేకరణ మొత్తం... మూసీ ఒడ్డున కొత్త భవనంలోకి మారింది.",
  "Nineteen sixty eight lo sekarana mottham... Moosi odduna kotha bhavanamloki maarindhi.", 5, [
    S("1968: museum workers carrying crated statues across a courtyard into a new semicircular building",
      "the big move", "trucks, straw, ropes, a crate marked fragile", "wide shot, 35 mm lens",
      P="museum workers of 1968 in khaki shirts and dhotis, seen from behind", Sx=OLDCITY, W=CLEAR, L=GOLD),
    P("Musi river Salar Jung Museum", "pan_left"),
])
B("ఆ కొత్త భవనాన్ని అప్పటి రాష్ట్రపతి డాక్టర్ జాకిర్ హుస్సేన్ ప్రారంభించారు.",
  "Aa kotha bhavanaanni appati raashtrapathi Doctor Zakir Hussain praarambhinchaaru.", 5, [
    P("Salar Jung Museum front view", "zoom_in"),
], search="Salar Jung Museum front view")
B("టూ థౌజండ్‌లో పడమర, తూర్పు బ్లాకులు వచ్చాయి. వాటికి తాత, తండ్రి పేర్లు పెట్టారు.",
  "Two thousand lo padamara, thoorpu blockulu vachchaayi. Vaatiki thaatha, thandri perlu pettaaru.", 5, [
    S("a modern museum campus by a river: a semicircular central building flanked by two newer wings, gardens and "
      "fountains", "three blocks today", "name boards in Telugu, Urdu and English blurred, palm trees",
      "aerial wide shot, 24 mm lens", P=VISITORS, Sx=OLDCITY, W=CLEAR, L=GOLD, G=G_MUSE),
])
B("ఈ రోజు ఇది భారతదేశంలో మూడో అతి పెద్ద మ్యూజియం. మన హైదరాబాద్‌లోనే!",
  "Ee roju idhi Bhaarathadheshamlo moodo athi peddha museum. Mana Hyderabad lone!", 5,
  scene=MAP([(CHAR, "చార్మినార్", 0.4), (SJMUS, "భారత్‌లో 3వ పెద్ద మ్యూజియం", 1.2)], HYD_FOCUS),
  visual="map: the museum today", search="Salar Jung Museum")
B("నలభై గ్యాలరీలు. ప్రదర్శనలో దాదాపు పదహారు వేల వస్తువులు. మిగతావి స్టోర్‌లో.",
  "Nalabhai gallerylu. Pradharshanalo dhaadhaapu padhahaaru vela vasthuvulu. Migathaavi store lo.", 5, [
    S("visitors walking through a long bright museum gallery full of showcases and statues", "forty galleries",
      "families, school children, polished floors", "wide shot, 24 mm lens", P=VISITORS, Sx=GALLERY, L=GOLD,
      G=G_MUSE, label="40 గ్యాలరీలు"),
    P("Salar Jung Museum gallery hall", "pan_right"),
])
B("ట్వెంటీ ట్వెంటీ సిక్స్‌లో ఈ మ్యూజియం డెబ్బై ఐదేళ్ళు పూర్తి చేసుకుంది.",
  "Twenty twenty six lo ee museum debbai aidhellu poorthi chesukundhi.", 5, [
    S("the museum's facade at night lit with festive lights, a number 75 projected softly on the wall",
      "seventy-five years", "the Musi reflecting lights, people at the gate", "wide shot, 24 mm lens",
      P=VISITORS, Sx=OLDCITY, W=DUSK, L="festive night lights", G=G_MUSE),
])

# ================================================================ 6 ENDING
CUR.update(S=GALLERY, P=NOBODY, L=SPOT, G=G_COLD)
B("మరి మొదటి ప్రశ్నకు జవాబు? ఇది నిజంగా ఒక్క మనిషి సేకరణేనా?",
  "Mari modhati prashnaku javaabu? Idhi nijamgaa okka manishi sekaranenaa?", 6, [
    P("Salar Jung Museum", "zoom_in"),
    S("the veiled marble bride and a giant gilded clock in one dark hall, light from above", "the answer",
      "reflections on the floor, silence", "wide shot, 35 mm lens"),
])
B("కాదు. తాత రోమ్‌లో కొన్న రెబెక్కాతో ఈ కథ ఎయిటీన్ సెవెంటీ సిక్స్‌లోనే మొదలైంది.",
  "Kaadhu. Thaatha Rome lo konna Rebecca tho ee katha eighteen seventy six lone modhalaindhi.", 6, [
    P("Veiled Rebecca", "zoom_in"),
])
B("కానీ దాన్ని నలభై వేల వస్తువుల ఖజానాగా మార్చింది... ఆ మనవడే.",
  "Kaani dhaanni nalabhai vela vasthuvula khajaanaagaa maarchindhi... aa manavade.", 6, [
    S("a nobleman's silhouette walking away down an endless corridor of treasures", "the grandson's legacy",
      "lit showcases on both sides, a long shadow", "wide shot from behind, 24 mm lens", P=NOBLE, Sx=PALACE,
      L=LAMP, G=G_WARM),
])
B("కానీ ఒక మిస్టరీ మాత్రం ఇంకా మిగిలే ఉంది. అసలు ఎన్ని వస్తువులు?",
  "Kaani oka mystery maathram inkaa migile undhi. Asalu enni vasthuvulu?", 6, [
    S("an old museum register open at a page of numbers, a pencil and a question mark", "how many?",
      "columns of entries, faded ink", "close-up, 50 mm lens", L=LAMP, G=G_WARM, label="ఎన్ని?"),
])
B("ఒక లెక్క నలభై మూడు వేలు. ఇంకొకటి నలభై ఆరు వేలు. మ్యూజియం లెక్క నలభై ఎనిమిది వేలు!",
  "Oka lekka nalabhai moodu velu. Inkokati nalabhai aaru velu. Museum lekka nalabhai enimidhi velu!", 6,
  scene=CHECK("ఎన్ని వస్తువులు?", [("43,000 (IANS, 2019)", True, 0.5), ("46,000 (పర్యాటక శాఖ)", True, 1.6),
                                  ("48,000 (మ్యూజియం)", True, 2.8)]),
  visual="checklist: the collection count differs by source", search="Salar Jung Museum")
B("ఎందుకీ తేడా? ఎవరూ స్పష్టంగా చెప్పలేదు. మీకు ఏమనిపిస్తుంది? కామెంట్‌లో చెప్పండి.",
  "Endhukee thedaa? Evaroo spashtamgaa cheppaledhu. Meeku emanipisthundhi? Comment lo cheppandi.", 6, [
    S("a dark storeroom of the museum with numbered crates and shelves fading into darkness", "the open question",
      "inventory tags, dust, a single bulb", "wide shot, 24 mm lens", Sx=VAULT, L=DRAMA, G=G_MUSE),
])
B("ఒక మనిషి డబ్బును విందులకు కాకుండా... అందమైన వస్తువుల కోసం ఖర్చు పెట్టాడు.",
  "Oka manishi dabbunu vindhulaku kaakundaa... andhamaina vasthuvula kosam kharchu pettaadu.", 6, [
    S("a nobleman's silhouette placing a small jade cup into a glass cabinet, lamp light", "a life for beauty",
      "glowing jade, his reflection in the glass", "medium close-up from behind, 50 mm lens", P=NOBLE, Sx=PALACE,
      L=LAMP, G=G_WARM),
])
B("అతని కుటుంబం దాన్ని అమ్ముకోకుండా, పంచుకోకుండా... మనందరికీ ఇచ్చేసింది.",
  "Athani kutumbam dhaanni ammukokundaa, panchukokundaa... manandharikee ichchesindhi.", 6, [
    S("school children in uniforms looking up at the veiled marble bride in wonder", "a gift to all of us",
      "soft spotlight, reflections, a teacher's hand pointing", "medium wide shot from behind the children, "
      "35 mm lens", P=VISITORS),
])
B("అందుకే ఈ రోజు ఎవరైనా టికెట్ కొని... ఆ రాతి ముసుగును దగ్గరగా చూడొచ్చు.",
  "Andhuke ee roju evaraina ticket koni... aa raathi musugunu dhaggaragaa choodochchu.", 6, [
    S(f"{REBECCA}, the camera slowly circling as the light warms", "the ending", "dust motes, a soft glow on "
      "the veil", "slow orbit, 85 mm lens", hero=True, frm="still", v=(
          "the veiled marble bride stands in a soft pool of light.",
          "the camera slowly circles her; the light turns warm gold.",
          "the light settles on the veiled face; the gallery fades to black around her.",
          "slow half orbit around the statue",
          "the statue never moves; only light, dust and the camera move",
          "a soft piano phrase, a fading hum")),
])
B("తర్వాతి సారి హైదరాబాద్ వెళ్తే... ఆ గడియారం గంట కొట్టే క్షణం మిస్ అవ్వకండి.",
  "Tharvaathi saari Hyderabad velthe... aa gadiyaaram ganta kotte kshanam miss avvakandi.", 6, [
    P("Salar Jung Museum musical clock", "zoom_in"),
], search="Salar Jung Museum musical clock")
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam subscribe chesukondi.", 6, [
    S("the museum building on the Musi river at blue hour, lights reflecting in the water", "the last frame",
      "Charminar's minarets faint in the distance", "wide shot, 24 mm lens", Sx=OLDCITY, W=DUSK,
      L="blue hour, warm windows", G=G_MUSE),
], search="Salar Jung Museum night")

# ================================================================ PROOF TABLE
SJH = "https://salarjungmuseum.in/history-of-sjm/"
SJC = "https://salarjungmuseum.in/collections/"
SJGAL = "https://salarjungmuseum.in/galleries/"
SJE = "https://salarjungmuseum.in/explore-museum/"
SJV = "https://salarjungmuseum.in/collection-gallery/veiled-rebecca-gallery/"
SJCL = "https://salarjungmuseum.in/collection-gallery/european-clock-gallery/"
SJJ = "https://salarjungmuseum.in/collection-gallery/jade-gallery/"
SJI = "https://salarjungmuseum.in/collection-gallery/ivory-carvings-gallery/"
SJMS = "https://salarjungmuseum.in/collection-gallery/manuscripts-gallery/"
SJA = "https://salarjungmuseum.in/collection-gallery/arms-and-armour-gallery/"
SJCH = "https://salarjungmuseum.in/collection-gallery/childrens-gallery/"
II = "https://incredibleindia.gov.in/en/telangana/hyderabad/salar-jung-museum"
BS = ("https://www.business-standard.com/article/current-affairs/salar-jung-museum-how-one-man-s-art-collection-"
      "became-a-national-treasure-119012000161_1.html")
TO = ("https://www.timeout.com/india/news/hyderabads-ultimate-treasure-chest-turns-75-a-relook-at-salar-jung-"
      "museum-061526")
TP = "https://theprint.in/opinion/hyderabad-heart/hyderabadis-salar-jung-museums-75th-anniversary/2882592"
LHI = "https://livehistoryindia.com/story/art-history/salar-jung-museums-double-statue"
GA_T = "https://artsandculture.google.com/story/BgVxLZ85CUb4Jw"
GA_H = "https://artsandculture.google.com/story/tgUxSoU8YB1YLg"
GA_C = "https://artsandculture.google.com/story/GAUBcpK6DA_MTw"
GA_CL = "https://artsandculture.google.com/asset/musical-clock/SAFe6zA0bf2fpw"
GA_R = "https://artsandculture.google.com/story/LQUBX7PceqUZRA"
GA_D = "https://artsandculture.google.com/story/rgWx4k-NUhxHAg"


def idx(prefix):
    hits = [i for i, b in enumerate(beats) if b["narration"].startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]


def C(claim, starts, status, sources, quote):
    return {"claim": claim, "beats": [idx(s) for s in starts], "status": status, "sources": sources,
            "quote": quote}


claims = [
    C("The museum lists over 48,000 art objects, 8,000 manuscripts and 60,000 printed books; other counts are "
      "43,000 (IANS 2019) and over 46,000 (Ministry of Tourism).",
      ["ఇది కట్టుకథ కాదు", "నలభై ఎనిమిది వేలకు", "కానీ ఒక మిస్టరీ", "ఒక లెక్క నలభై", "ఎందుకీ తేడా"], "fact",
      [SJC, II, BS],
      "The Museum houses over 48,000 art objects, 8,000 manuscripts, and 60,000 printed books."),
    C("Salar Jung III collected over 40,000 objects over about forty years, displayed in Dewan Deodi; he is "
      "credited with gathering the bulk of the collection.",
      ["ఇవన్నీ ఒకే కుటుంబం", "ఇలా దాదాపు", "కానీ దాన్ని నలభై", "నలభై వేలకు పైగా వస్తువులు... ఒక్క"], "fact",
      [SJH, BS, TO],
      "By the mid-twentieth century, salar Jun III had collected over 40,000 objects, and a hoard of manuscripts "
      "and rare books, all of which were meticulously displayed in a personalised manner in the Dewan Deodi."),
    C("Salar Jung III died a bachelor on 2 March 1949, leaving the collection without an inheritor.",
      ["అతను పెళ్లి", "నైంటీన్ ఫోర్టీ నైన్", "అతను జీవితాంతం"], "fact", [SJH, GA_T, BS, TP],
      "But when he died as a bachelor on 2 March 1949, the entire collection was left behind without an "
      "inheritor."),
    C("The museum stands on the southern bank of the Musi, a few minutes from the Charminar.",
      ["కథ మొదలయ్యేది"], "fact", [SJH, BS, II],
      "situated on the southern bank of the River Musi in the Darulshifa area of Hyderabad ( only a few minutes "
      "from the Char Minar)"),
    C("Popularly called the world's largest one-man collection, it is really the collection of three "
      "generations of the Salar Jung family, prime ministers to the Nizams.",
      ["దీన్ని ప్రపంచంలోనే", "కానీ ఇక్కడే మొదటి", "ఆ కుటుంబం పేరు"], "fact", [SJE, BS, TO, TP],
      "His penchant for art manifested into a zeal for collecting, a tradition continued by the Salar Jung family "
      "for three generations."),
    C("Salar Jung I (Mir Turab Ali Khan) got the title at 13, became prime minister at 24 under Nizam IV, "
      "modernized Hyderabad's administration, and died in 1883.",
      ["మొదటివాడు", "ఇరవై నాలుగేళ్ళ", "హైదరాబాద్ పాలనను", "ఎయిటీన్ ఎయిటీ త్రీలో"], "fact", [SJH, GA_H],
      "Nawab Mir Turab Ali Khan, Salar Jung I, was awarded the title of Salar Jung Bahadur at the age of 13 and "
      "was later appointed Prime Minister at the age of 24 by Nizam IV"),
    C("Inspired by European royal mementos, Salar Jung I visited England in 1876 and ordered ceramics bearing his "
      "portraits; a Wedgwood huqqa base was made for him then.",
      ["అతనికి యూరప్", "ఎయిటీన్ సెవెంటీ సిక్స్‌లో అతను", "ఇంగ్లాండ్‌లో"], "fact", [SJH, GA_T, LHI],
      "On his visit to England in 1876, he ordered ceramic objects bearing his portraits."),
    C("Salar Jung II (Mir Laiq Ali Khan) became prime minister in 1884 and died at 26 in Poona, leaving a "
      "24-day-old son, Mir Yousuf Ali Khan (born 1889), later Salar Jung III, who inherited jewellery and art.",
      ["మీర్ లాయక్", "కానీ కేవలం ఇరవై", "అప్పుడు అతని కొడుకు", "ఆ పసిబిడ్డే", "ఎయిటీన్ ఎయిటీ నైన్"], "fact",
      [SJH, BS, GA_H],
      "When he was 26 years old he died at Poona leaving behind a 24-day old infant, Abdul Qasim Mir Yousuf Ali "
      "Khan."),
    C("Under the Nizam's patronage Salar Jung III received a sound education (great care was taken in his "
      "upbringing) and became a renowned art connoisseur.",
      ["నిజాం పోషణలో"], "fact", [SJH, GA_H, BS],
      "Under the patronage of the Nizam, he received a sound education. He also inherited a priceless collection "
      "of jewellery and innumerable objects of art and became a renowned art connoisseur."),
    C("Nizam VII Mir Osman Ali Khan made Salar Jung III prime minister in 1912; he resigned in November 1914 on "
      "health grounds and devoted his life to collecting.",
      ["నైంటీన్ ట్వెల్వ్", "కానీ రెండేళ్ళు", "ఆరోగ్యం కారణంగా", "మ్యూజియం మాటల్లోనే... తన"], "fact",
      [SJH, BS, TO, TP],
      "Salar Jung III relinquished the post of Dewan (Prime Minister) in November 1914 and devoted his life to "
      "enriching his collection of art and literature."),
    C("Dewan Deodi, the family's ancestral palace, was visited by merchants from all over the world; he had agents "
      "abroad who sent dealers' catalogues and he bought in person in Europe and the Middle East.",
      ["అతని ఇల్లు", "ప్రపంచం నలుమూలల", "విదేశాల్లో", "అతను స్వయంగా"], "fact", [SJH, BS, TO, TP],
      "his ancestral palace, the Dewan Deodi, was frequently visited by merchants from all corners of the world "
      "... He also had agents abroad who sent him catalogues and lists from well-known antique dealers."),
    C("A family descendant (Nawab Ahteram Ali Khan, to IANS) said he spent nothing on parties, ran out of space "
      "in Dewan Deodi and planned to move the collection to another palace before he died.",
      ["అతని బంధువు", "ప్రతి రూపాయి", "అతనికి వాటిని"], "fact", [BS, TO, SJH],
      "He never spent his money on extravagant spending and never opted for big parties and singing sessions. "
      "... he realized that there was no more space in his palace"),
    C("The Veiled Rebecca (Rebecca, an Old Testament bride who veils herself on seeing Isaac) was made in 1863 by "
      "Giovanni Maria Benzoni of Milan; figure and veil are carved from a single block of marble.",
      ["హైదరాబాద్‌లో ఒక", "కానీ దగ్గరికెళ్ళి", "ఆమె పేరు రెబెక్కా", "కథ ప్రకారం, కాబోయే", "సరిగ్గా ఆ",
       "చెక్కిన శిల్పి", "సంవత్సరం ఎయిటీన్", "ఇప్పుడు అసలు షాక్", "ఆ అమ్మాయి, ఆ ముసుగు", "రాయి గట్టిగా",
       "ముసుగు మడతలు"], "fact", [SJV, GA_R, GA_T, BS],
      "Remarkably, both the figure and the seemingly transparent veil have been carved from a single block of "
      "marble."),
    C("Statuary marble transmits light beneath its surface, giving a lifelike softness; the transparent veil is an "
      "illusion of Benzoni's skill.",
      ["మరి రాయి పారదర్శకంగా", "విగ్రహాల పాలరాయి", "అందుకే దానికి", "ఆ పారదర్శకత"], "fact", [SJV, GA_T, TO],
      "Statuary marble is prized for its fine grain and its ability to transmit light beneath the surface, giving "
      "sculptures a lifelike softness"),
    C("Salar Jung I (the grandfather), not Salar Jung III, bought the Veiled Rebecca in Rome in 1876; it stood in "
      "Dewan Deodi and has been in the new building since 1968.",
      ["ఈ శిల్పాన్ని", "అంటే మ్యూజియం అతి", "మొదట దాదాపు", "నైంటీన్ సిక్స్టీ ఎయిట్ నుంచి", "కాదు. తాత"], "fact",
      [SJV, SJC, GA_R, BS, TO],
      "The sculpture was acquired by Salar Jung I during his visit to Rome in 1876."),
    C("The Double Statue (Mephistopheles and Margaretta from Goethe's Faust) was carved from a single log of "
      "sycamore by an unknown 19th-century French artist and acquired by Salar Jung I in Europe in 1876.",
      ["ఆ ప్రయాణంలోనే", "కానీ అదే ప్రయాణంలో", "ముందు నుంచి", "కానీ వెనుక ఉన్న", "చేతిలో ప్రార్థన",
       "వాళ్ళిద్దరూ", "అతను మెఫిస్టో", "చెక్కిన ఫ్రెంచ్"], "fact", [II, GA_D, LHI, GA_T],
      "Carved out of a single log of Sycamore wood, this 'Double Statue' is one of the most photographed exhibits "
      "at the Salar Jung Museum. ... Sculpted in the 19th century by an unknown French artist"),
    C("The musical clock, a 19th-century British clock bought by Salar Jung III from Cooke and Kelvey of England: "
      "every hour a figure comes out to strike a gong as many times as the hour, and crowds gather to watch.",
      ["అదే మ్యూజియంలో", "ఆ రాతి ముసుగు", "ఇప్పుడు ఆ గడియారం", "ప్రతి గంటకూ ముందు", "పిల్లలు, పెద్దలు",
       "లోపలి నుంచి", "ఎన్ని గంటలైతే", "దీన్ని సాలార్", "ఇది పందొమ్మిదో", "తర్వాతి సారి"], "fact",
      [SJE, II, BS, TO, GA_T],
      "The most unique item is the musical clock that Salar Jung III purchased from Cook and Kelvey of England. "
      "Every hour, a figure emerges from the upper deck of the clock to strike a gong corresponding to the hour"),
    C("At the top of the clock is a miniature metal-workshop scene: seconds before the hour figures come out of a "
      "door, the metalsmith strikes the hours, his assistant marks the seconds, then they go back; the clock "
      "also shows day, date and month and has ormolu mounts (a European curio-clock fashion).",
      ["దాని పైభాగంలో", "గంట కావడానికి", "అతని పక్కన", "పని అయిపోగానే", "ఈ గడియారం సమయం", "ఆ రోజుల్లో"], "fact",
      [SJCL, GA_T, GA_CL, BS],
      "A few seconds before the hour, tiny mechanised figures emerge through a door to strike the toy bell. While "
      "the hammer of the metalsmith strikes the hours, the movement of his assistant marks the passage of the "
      "seconds."),
    C("The clock collection comes from France, England, Switzerland, Germany, the Netherlands and the USA: "
      "birdcage, bracket, grandfather and skeleton clocks, including clocks of the reigns of Louis XV, Louis XVI "
      "and Napoleon I.",
      ["ఆ హాల్‌లో ఇంకా", "లోపలి చక్రాలన్నీ", "ఫ్రాన్స్, ఇంగ్లాండ్"], "fact", [SJCL, SJE, GA_C],
      "The collection includes bird-cage, bracket, grandfather, and skeleton clocks."),
    C("The jade collection is probably one of the largest museum jade collections in the world, with about 130 "
      "jade-handled daggers, many inlaid with stones; daggers associated with Jahangir, Shah Jahan, Nur Jahan "
      "(fruit knife) and Aurangzeb.",
      ["మొఘల్ చక్రవర్తుల కత్తులు", "కానీ గడియారాల", "ఇప్పుడు ఇంకో ప్రశ్న", "మ్యూజియంలో ఒక జేడ్",
       "మ్యూజియం ప్రకారం", "ఇక్కడ దాదాపు", "ఒక బాకు", "షాజహాన్, ఔరంగ"], "fact", [SJJ, SJE, II, TO],
      "The collection includes approximately 130 jade-handled daggers, several of which are inlaid with precious "
      "stones."),
    C("A white jade Quran stand inscribed with the name of Shamsuddin Iltutmish, dated 607 AH (AD 1209-10), is the "
      "earliest example of Islamic jade in India.",
      ["కానీ అన్నిటికంటే", "దానిపై ఢిల్లీ", "పన్నెండు వందల"], "fact", [SJE, GA_T, TO],
      "The museum is adorned with a jade book-stand ('Rehal') bearing the name of Shamsuddin Iltutmish"),
    C("The manuscripts include a 9th-century Qur'an in Naskh on indigo parchment, a Qur'an bearing inscriptions of "
      "Jahangir, Shah Jahan and Aurangzeb, manuscripts with seals/signatures of Akbar, Aurangzeb and Jahanara "
      "Begum, and a Hafiz noted by Jahangir as presented to Akbar.",
      ["చేతిరాత గ్రంథాల", "తొమ్మిదో శతాబ్దం", "ఇంకో ఖురాన్", "అక్బర్, ఔరంగ", "ఒక హాఫిజ్"], "fact",
      [SJMS, SJC, GA_T, TP],
      "The earliest manuscript on display is a Holy Qur'an, written in Arabic in Naskh script on parchment against "
      "a rich indigo background. It is dated to the 9th century CE."),
    C("Tipu Sultan items: a revolver bearing his name (arms gallery) and a pair of ivory chairs traditionally said "
      "to be Louis XVI's gift to him, said to be Salar Jung III's last acquisition, with tiger-head arms and ivory "
      "nails; the museum itself says the attribution should be verified.",
      ["ఆయుధాల గ్యాలరీలో", "టిప్పు అంటే", "ఫ్రాన్స్ రాజు", "ఆ కుర్చీ చేతులు", "ఇనుప మేకులు", "సాలార్ జంగ్ త్రీ చనిపోయే",
       "కానీ ఇక్కడ ఒక నిజాయితీ", "మ్యూజియం సొంత వెబ్‌సైట్", "అంటే లూయీ"], "disputed",
      [SJI, SJA, GA_T, BS, II],
      "a pair of ivory-inlaid chairs believed to have belonged to Tipu Sultan and traditionally said to have been "
      "presented to him by King Louis XVI of France. (This attribution should be verified.)"),
    C("A descendant said that if the collection had been divided among claimants it might have been sold off or "
      "left India; the family gave it to the nation instead.",
      ["ఇప్పుడు అసలు ప్రశ్న. ఇంత", "ఇప్పుడు కుటుంబం", "పంచుకుంటే", "ఏదో ఒక రోజు", "కానీ కుటుంబ సభ్యులు",
       "ఒక మనిషి డబ్బును", "అతని కుటుంబం"], "fact", [SJH, BS, TP],
      "As the entire collection was left without an inheritor, the late Nawab's family members gathered to gift "
      "this extraordinary collection to the nation, as there could not have been a more fitting tribute."),
    C("Jawaharlal Nehru opened the museum at Dewan Deodi on 16 December 1951; in 1958 the family donated the "
      "collection to the Government of India.",
      ["నైంటీన్ ఫిఫ్టీ వన్", "దాన్ని ప్రారంభించింది", "నైంటీన్ ఫిఫ్టీ ఎయిట్"], "fact", [SJH, SJE, BS, GA_H],
      "The Museum was formally opened on 16th December 1951 at the Dewan Deodi, the residence of the Salar Jungs, "
      "by Pandit Jawaharlal Nehru, the first Prime Minister of India."),
    C("In 1961 an Act of Parliament declared it an Institution of National Importance; its board is chaired by the "
      "Governor of Telangana.",
      ["నైంటీన్ సిక్స్టీ వన్", "అప్పటి నుంచి"], "fact", [SJH, II, BS],
      "Finally, in 1961, through an Act of Parliament, the Salar Jung Museum, along with its library, was declared "
      "an 'Institution of National Importance' by the Government of India."),
    C("In 1968 the museum moved to its new building on the Musi, inaugurated by President Dr. Zakir Hussain; the "
      "Western (Mir Turab Ali Khan) and Eastern (Mir Laiq Ali Khan) blocks came up in 2000.",
      ["నైంటీన్ సిక్స్టీ ఎయిట్‌లో సేకరణ", "ఆ కొత్త భవనాన్ని", "టూ థౌజండ్‌లో"], "fact", [II, GA_H, BS, TO, SJGAL],
      "In 1968, the museum was transferred to its present building, and inaugurated by Dr. Zakir Hussain, "
      "President of India."),
    C("It is the third-largest museum in India, with 40 galleries and nearly 16,000 objects on display; it turned "
      "75 in 2026.",
      ["ఈ రోజు ఇది", "నలభై గ్యాలరీలు", "ట్వెంటీ ట్వెంటీ"], "fact", [II, SJE, SJGAL, BS, TO, TP],
      "It is the third-largest museum in India and situated picturesquely along the banks of the Musi River."),
]

board = {
    "topic": "Salar Jung Museum, Hyderabad: one family's treasure, the Veiled Rebecca and the musical clock",
    "category": "museum",
    "angle": "the 'largest one-man collection' that is really three generations: a marble veil carved from one "
             "block, a clock man who comes out every hour, emperors' jade, a royal gift the museum itself doubts, "
             "and a bachelor with no heir whose family gave everything to the nation",
    "title": "రాతి ముసుగు, గంట కొట్టే బొమ్మ... ఈ ఖజానా ఎవరిది?! | Salar Jung Museum Secrets",
    "thumbnail_text": "రాతి ముసుగు|ఎలా సాధ్యం?!",
    "thumbnail_visual": "a huge white marble statue of a young bride whose face shows clearly through a thin "
                        "see-through veil of stone, lit by one dramatic golden spotlight in a pitch-dark museum "
                        "hall; the veil over her face is the one mystery detail, glowing; behind her, faint, a giant "
                        "gilded clock; saturated gold, ivory white and deep blue",
    "thumbnail_pos": "top",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "ప్రతి గంటకూ|బయటికొస్తాడు!",
         "visual": "a tiny metal bearded man with a hammer bursting out of a small door at the top of a giant "
                   "gilded clock, striking a bell, sparks of light, crowds' raised faces blurred below"},
        {"text": "వారసుడు లేని|40,000 ఖజానా!",
         "visual": "a palace hall stacked to the ceiling with statues, clocks, jade daggers and gold, one empty "
                   "carved chair in the centre under a single beam of light"},
    ],
    "description": [
        "హైదరాబాద్ మూసీ ఒడ్డున ఉన్న సాలార్ జంగ్ మ్యూజియంలో ఒకే పాలరాతి బండ నుంచి చెక్కిన ముసుగు అమ్మాయి వెయిల్డ్ "
        "రెబెక్కా, ప్రతి గంటకూ బొమ్మ మనిషి బయటికొచ్చి గంట కొట్టే మ్యూజికల్ క్లాక్, ఒకే చెక్క దుంగలో ఇద్దరు మనుషుల "
        "డబుల్ స్టాట్యూ... ఇవన్నీ ఎలా వచ్చాయి?",
        "సాలార్ జంగ్ కుటుంబం మూడు తరాల వేట, పెళ్లి చేసుకోని సాలార్ జంగ్ త్రీ నలభై వేలకు పైగా వస్తువుల సేకరణ, మొఘల్ "
        "చక్రవర్తుల జేడ్ బాకులు, ఇల్తుత్మిష్ జేడ్ ఖురాన్ స్టాండ్, టిప్పు సుల్తాన్ దంతపు కుర్చీల వెనుక సందేహం, వారసుడు "
        "లేని ఖజానాను కుటుంబం దేశానికి ఇచ్చిన కథ. మ్యూజియం సొంత ఆధారాలతో.",
        "The Salar Jung Museum in Hyderabad, opened by Jawaharlal Nehru on 16 December 1951 and declared an "
        "Institution of National Importance in 1961, holds the collection of three generations of the Salar Jung "
        "family, mostly gathered by Salar Jung III, who resigned as prime minister in 1914 and died a bachelor in "
        "1949. Inside: the Veiled Rebecca (G. M. Benzoni, 1863, one block of marble, bought in Rome in 1876), the "
        "Double Statue of Mephistopheles and Margaretta, the hourly musical clock from Cooke and Kelvey, Mughal "
        "jade daggers, and ivory chairs whose Tipu Sultan story the museum itself says should be verified. "
        "Sources: Salar Jung Museum (salarjungmuseum.in); Ministry of Tourism (incredibleindia.gov.in); Google "
        "Arts & Culture stories curated by the museum; IANS in Business Standard; Time Out India.",
    ],
    "tags": ["Salar Jung Museum", "Veiled Rebecca", "Salar Jung Museum musical clock", "Hyderabad museum",
             "Salar Jung III", "Mephistopheles and Margaretta", "Double statue", "Telugu documentary",
             "Hyderabad history", "Nizam Hyderabad", "museum secrets Telugu", "Tipu Sultan ivory chair",
             "Mughal jade", "Telugu facts", "Dewan Deodi"],
    "chapters": ["రాతి ముసుగు, గంట మనిషి", "మూడు తరాల వేట", "ముసుగు వెనుక రహస్యం", "ప్రతి గంటకూ ఓ నాటకం",
                 "చక్రవర్తుల ఖజానా", "వారసుడు లేని సంపద", "ఆఖరి ప్రశ్న"],
    "sources": [
        {"title": "History of SJM - Salar Jung Museum", "url": SJH},
        {"title": "Collections - Salar Jung Museum", "url": SJC},
        {"title": "Explore the Museum - Salar Jung Museum", "url": SJE},
        {"title": "Veiled Rebecca Gallery - Salar Jung Museum", "url": SJV},
        {"title": "European Clock Gallery - Salar Jung Museum", "url": SJCL},
        {"title": "Jade Gallery - Salar Jung Museum", "url": SJJ},
        {"title": "Ivory Carvings Gallery - Salar Jung Museum", "url": SJI},
        {"title": "Manuscripts Gallery - Salar Jung Museum", "url": SJMS},
        {"title": "Salar Jung Museum - Incredible India, Ministry of Tourism", "url": II},
        {"title": "Treasures of Salar Jung Museum (Google Arts & Culture, SJM)", "url": GA_T},
        {"title": "The Salar Jung Museum (Google Arts & Culture, SJM)", "url": GA_H},
        {"title": "The Double Statue (Google Arts & Culture, SJM)", "url": GA_D},
        {"title": "Salar Jung museum: How one man's art collection became a national treasure (IANS, Business "
                  "Standard)", "url": BS},
        {"title": "Hyderabad's ultimate treasure chest turns 75 (Time Out India)", "url": TO},
        {"title": "Salar Jung Museum's 'Double Statue' (Live History India)", "url": LHI},
    ],
    "comment": "సాలార్ జంగ్ మ్యూజియంలో మీకు ఏది ఎక్కువ నచ్చింది? రాతి ముసుగా, గంట కొట్టే గడియారమా?",
    "music": "warm_mystery_piano",
    "clip_board": "salarjung",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# shorts: the veil, the double statue, the clock, the doubted royal gift
vl, ds, ck, tp = (idx("ఇప్పుడు ఆ రాతి ముసుగు"), idx("కానీ అదే ప్రయాణంలో"), idx("ఇప్పుడు ఆ గడియారం"),
                  idx("టిప్పు అంటే"))
board["shorts"] = [
    {"from": vl, "to": vl + 9, "title": "రాతితో పారదర్శక ముసుగు?! | The Veiled Rebecca"},
    {"from": ds, "to": ds + 6, "title": "ఒకే దుంగలో ఇద్దరు! | The Double Statue"},
    {"from": ck, "to": ck + 8, "title": "ప్రతి గంటకూ బయటికొచ్చే బొమ్మ! | Salar Jung musical clock"},
    {"from": tp, "to": tp + 8, "title": "రాజు కానుక... నిజమేనా? | Tipu's ivory chairs"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "salarjung.json"
out.parent.mkdir(parents=True, exist_ok=True)
if "nizam" in json.dumps(board, ensure_ascii=False).lower() or "నిజాం" in json.dumps(board, ensure_ascii=False):
    raise SystemExit("This old builder still has content the owner removed; edit the queue JSON instead.")
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
