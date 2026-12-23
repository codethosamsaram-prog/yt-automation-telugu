"""Builds boards/queue/richest.json: the richest person of every century, 1st century AD to now (owner's list, [richest]).

Queued script (owner 2026-12-18: daily automatic release; the Kaggle GPU makes its clips ahead):
    python3.13 research/build_richest_board.py [queue_order]
    python3.13 research/audits/trim_clips_10.py        # 10 clips, 4 hero (owner 2026-12-18 evening)
    python3.13 research/audits/extend_richest.py       # +29 beats to 1,307 words for the Kiran voice (2026-12-18)
A rebuild must run all three in this order: the trim and the extension edit the built board in place.

PROOF FIRST (owner 2026-12-01). Every number and name below was taken from a page opened in the writing session
(2026-12-18) and is listed in `claims` with its exact quote. britannica.com, worldhistory.org, unesco.org,
smithsonianmag.com and forbes.com blocked this session, so the proofs are primary texts and scholarly books on
archive.org, university pages (.edu/.ac.uk/.ac.jp), TIME's archive, Oxford University Press, National Geographic and
Forbes' own syndicated list (forbes.com.au). Rules kept:
- "Richest" for old centuries is never measurable: the video says so (beat 6-7) and only tells what eyewitnesses or
  historians recorded. No modern-dollar conversions anywhere (they vary wildly between estimators).
- 3rd century: no single name is claimed; the story is the silver coin turning into copper (Butcher, Warwick).
- 6th century: Procopius' Secret History is a hostile source and translations disagree on the amount
  (3,200 vs 320,000 centenaries), so no number is said.
- 9th century: the "Balhara" of Sulaiman (851) is told as disputed: older scholars (Tod, Lassen) said Ballabhi; the
  video says historians still argue and names no dynasty.
- 15th century: Abdur Razzaq says "bullion" in the palace cells (Major 1857), not "molten gold".
- 17th century: Tavernier's cost figure is garbled in his own text (Ball's note), so only his ruby count is used.
- Nizam: TIME 22 Feb 1937 called him "The Richest Man in the World"; the Jacob-diamond paperweight story is left out
  (only "several accounts" in a non-strong source).
- 21st century (living person): public Forbes facts only, no AI likeness (shots show screens and rockets, no face).
Real photos: Wikimedia contact sheets looked at in the session (Hagia Sophia, Angkor Wat, Odeon of Herodes Atticus).
"""

import sys as _sys
if "--force-old" not in _sys.argv:  # owner 2026-12-21: never glorify the Nizams
    raise SystemExit("STOP: this builder still has the Nizam parts. The board in boards/queue/ was hand-edited "
                     "on 2026-12-21 to remove them (CLAUDE.md rule); edit that board, don't re-run this.")

import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 5

# ---------------------------------------------------------------- shared look
NOBODY = "no people visible"
AVOID = ("modern buildings, cars, phones, plastic, English text, watermarks, logos, cartoon style, "
         "a recognisable real person's face")

ROME = ("1st-century Rome: white marble temples with Corinthian columns, the Forum, red tiled roofs, bronze "
        "statues, Roman soldiers' standards")
ROMANTREAS = ("a Roman treasury vault under a marble temple: stacked wooden chests, sacks of silver and gold "
              "coins, wax tablets with accounts, oil lamps")
ATHENS = ("2nd-century Athens under Roman rule: the Acropolis on its rock, white marble buildings, olive trees, "
          "a new marble stadium and a stone theatre")
CAMP = "a 3rd-century Roman frontier army camp: leather tents, wooden palisade, campfires, iron helmets"
MINT = ("an ancient Roman mint workshop: furnaces, anvils, coin dies, hammers, trays of small coins, smoke")
CONST = ("4th-century Constantinople and Trier: grand Roman palace halls, purple banners, gold mosaics, marble")
PATALI = ("5th-century Pataliputra in Magadha under the Guptas: timber and brick palaces, stupas, busy streets, "
          "the Ganga beyond, a charity hall with herbs and rice")
BYZ = ("6th-century Constantinople: the great domed church of Hagia Sophia, marble streets, the Bosporus, "
       "Byzantine palace with gold mosaics")
PRAYAG = ("7th-century Prayag: the sandy bank where the Ganga and Yamuna meet, huge cloth pavilions, thousands "
          "of monks, Brahmins and poor people waiting for gifts, heaps of gold, cloth and grain")
BAGHDAD = ("8th-century Abbasid Baghdad: round city walls, domed palaces, the Tigris with boats, bazaars of silk "
           "and spices")
AACHEN = "an 8th-9th century Frankish town: stone church, timber houses, muddy road, a crowd gathering"
DECCAN = ("9th-century Deccan and Konkan coast: a royal city with stone gateways, war elephants and horses, Arab "
          "trading ships at a western sea port")
THANJ = ("11th-century Thanjavur, Tamil Nadu: the tall granite vimana of the Brihadisvara temple, a stone Nandi, "
         "temple courtyard, Tamil inscriptions carved on granite walls")
BASIL = ("an 11th-century Byzantine imperial treasury under the Great Palace of Constantinople: stone vaults, "
         "iron-bound chests overflowing with gold coins, purple silk")
ANGKOR = ("12th-century Angkor, Cambodia: the five lotus-bud towers of Angkor Wat rising over a wide moat, "
          "sandstone galleries carved with Vishnu stories, jungle around")
KHAN = ("13th-century Khanbaliq (Beijing) under the Mongol Yuan court: grand halls, red pillars, Mongol "
        "guards, a mint where paper notes are cut from mulberry bark")
MALI = ("14th-century West Africa and Egypt: a huge pilgrim caravan of camels and people crossing the Sahara, "
        "then the crowded markets of Mamluk Cairo with minarets")
HAMPI = ("15th-century Vijayanagara (Hampi), Karnataka: granite boulder hills, stone temples, broad bazaar "
         "streets, seven rings of stone walls, a royal palace")
AUGS = ("16th-century Augsburg, Germany: half-timbered merchant houses, a counting house with ledgers, scales "
        "and stacks of gold florins")
MUGHAL = ("17th-century Mughal Delhi: the Red Fort's white marble Diwan-i-Khas hall, carved arches, silk "
          "carpets, a jewelled throne under a canopy")
MURSH = ("18th-century Murshidabad, Bengal: a banker's mansion by the Bhagirathi river, wooden chests of silver "
         "rupees, account books in red cloth, clerks at low desks")
NY = ("19th-century New York harbour and railways: steamships, black steam locomotives, brick warehouses, "
      "gas lamps")
OIL = ("early 20th-century American oil fields and a New York office: wooden oil derricks, barrels, a 1916 "
       "newspaper press")
HYD = ("1930s Hyderabad, Deccan: the King Kothi palace and Chowmahalla-style courtyards, Charminar on the "
       "skyline, guards in old Hyderabad State uniforms")
NOW = ("a 2020s city at night: glass towers, giant stock-market screens with green and red numbers, a rocket "
       "launch far away on the horizon")
VAULT = ("a dark timeless treasure vault: mountains of gold coins from many ages, Roman, Indian, Arab and "
         "modern, crowns and jewels, one beam of light")

ROMAN = "Roman citizens and senators in white togas, soldiers in red tunics and iron helmets, seen at a distance"
EMPEROR = ("a 1st-century Roman emperor seen from behind or in shadow: white toga with a purple border, laurel "
           "wreath; no face visible")
GREEK = ("a rich 2nd-century Athenian man in his 50s seen from behind: white himation cloak, grey curly hair, "
         "short beard; builders and slaves around him")
SOLDIERS = "3rd-century Roman soldiers in chain mail and iron helmets, tired and unpaid, faces in shadow"
WORKERS = "ancient mint workers in short tunics, sweating at furnaces, seen from the side"
INDIANS5 = ("5th-century Indian townspeople: men in white dhotis and turbans, women in cotton sarees with "
            "sindoor, a Buddhist monk in ochre robes, a physician giving herbs")
PILGRIM = ("a lean Chinese Buddhist pilgrim monk in his 50s in grey-brown robes, straw hat, staff and a bundle "
           "of scrolls, seen from behind or far away")
KING7 = ("a 7th-century North Indian emperor seen from behind or in silhouette: gold crown, silk dhoti, pearl "
         "necklaces; no face visible")
CALIPH = ("an 8th-century Abbasid caliph seen from behind: black robe and turban, gold-embroidered sleeves; "
          "courtiers bowing")
FRANKS = "8th-century Frankish townspeople and soldiers in wool tunics and cloaks, amazed, seen at a distance"
ARABMERCH = ("a 9th-century Arab merchant in his 40s: white turban, long robe, short black beard, writing in a "
             "notebook on a ship's deck")
CHOLA = ("an 11th-century Chola king seen from behind: tall gold crown, silk veshti, gold armlets; Shaiva priests "
         "with vibhuti and rudraksha; women of the court in silk sarees")
KHMER = "12th-century Khmer builders and priests in sampot wraps, carrying sandstone blocks, seen far away"
MONGOL = ("13th-century Mongol court officials in silk robes and fur hats, a Venetian traveller in a red cloak "
          "seen from behind")
CARAVAN = ("thousands of 14th-century West African pilgrims, servants and soldiers in white and indigo robes, "
           "camels loaded with gold; the king seen far away under a parasol, no face")
CAIRENES = "14th-century Cairo merchants and officials in turbans and robes, astonished, holding gold"
ENVOY = ("a 15th-century Persian envoy in his 40s seen from behind: tall turban, long brocade robe, a leather "
         "notebook; Vijayanagara nobles in white and gold")
BANKERS = ("16th-century German merchant-bankers in black fur-trimmed robes and flat caps, clerks with quills; "
           "faces in shadow")
TAVERNIER = ("a 17th-century French jewel merchant in his 60s seen from behind: long coat, wide hat, a "
             "magnifying lens; Mughal courtiers in white jamas and turbans")
SETHS = ("18th-century Bengali Jain bankers in white dhotis, angarakhas and red turbans, clerks writing in "
         "account books, British East India Company men in tricorn hats far away")
TYCOON = "a 19th-century American businessman seen from behind: black frock coat, top hat, white side-whiskers"
OILMEN = "1910s American oil workers in overalls and caps, newsboys holding papers, faces at a distance"
NIZAMLOOK = ("an elderly 1930s Hyderabad ruler seen from behind or in silhouette: a plain black sherwani and a "
             "simple fez-like cap, no face visible; courtiers in long sherwanis and turbans")
CROWD = "Hyderabadi people in 1930s clothes: men in sherwanis and caps, women in sarees, cheering, at a distance"

CLEAR = "clear weather, deep blue sky"
HAZE = "warm dusty haze"
STILLAIR = "still air indoors"
NIGHT = "clear night"
DESERT = "hot desert wind, blowing sand"

SUN = "hard midday sunlight, crisp shadows"
GOLD = "golden-hour light, long shadows, warm rim light"
LAMP = "warm golden oil-lamp light only, deep shadows"
DRAMA = "harsh dramatic side light, high contrast"
COLD = "cold blue moonlight with warm candle accents"

G_GOLD = "rich gold and deep black, warm amber highlights, cinematic documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"
G_ARCH = "slightly desaturated period tones, soft film grain"

CUR = dict(P=NOBODY, S=VAULT, W=STILLAIR, L=DRAMA, G=G_GOLD)   # chapter defaults, changed as the story moves


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=AVOID,
      motion="zoom_in", label="", v=None, hero=False, cf="text"):
    if len(moment) < 10:
        moment = f"{moment}, as the narration says"
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": avoid}, "motion": motion}
    if label:
        s["label"] = label
    if v:
        t0, t1, t2, cam, physics, sound = v
        s["clip"] = {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}
        if cf != "text":
            s["clip_from"] = cf
        if hero:
            s["hero"] = True
    return s


def PH(search, pick, motion="zoom_in"):
    """A real archive photo (picked on the contact sheet); no label on real photos (owner rule 5)."""
    return {"search": search, "pick": pick, "motion": motion}


def PHC(search, pick, subject, setting, v, motion="zoom_in"):
    """A clip that starts on a REAL photo of a place (never a person): gentle camera, the building never moves."""
    t0, t1, t2, cam, physics, sound = v
    return {"search": search, "pick": pick, "motion": motion, "clip_from": "photo",
            "still": {"subject": subject, "moment": "the real place today, quiet and grand", "people": NOBODY,
                      "setting": setting, "weather": CLEAR, "light": GOLD, "camera": "wide, eye level",
                      "grade": G_EPIC, "details": "real stone textures, real sky", "avoid": AVOID},
            "clip": {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}}


beats = []


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="gold coins treasure", callout="",
      callout_sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": visual or (shots[0]["still"]["subject"][:120] if shots and shots[0].get("still")
                              else (f"{scene['type']} graphic" if scene else search))}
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


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def DOC(title, source, headline, paragraphs, highlight):
    return {"type": "document", "fact": {"title": title, "source": source, "headline": headline,
                                         "paragraphs": paragraphs, "highlight": highlight}}


ROMA, ALEX = [12.4964, 41.9028], [29.9187, 31.2001]
XIAN, PATNA = [108.9398, 34.3416], [85.1376, 25.5941]
NIANI, CAIRO, MECCA = [-8.3500, 11.3833], [31.2357, 30.0444], [39.8262, 21.4225]
HAMPIC, HERAT = [76.4600, 15.3350], [62.2041, 34.3482]

# ================================================================ 0 HOOK
CUR.update(S=MALI, W=HAZE, L=GOLD, G=G_GOLD)
B("ఒక రాజు పంచిన బంగారానికి... ఒక దేశంలో బంగారం ధరే పడిపోయింది!",
  "Oka raaju panchina bangaaraaniki... oka dheshamlo bangaaram dharE padipoyindhi!", 0, [
    S("gold dust and gold bars pouring like a waterfall onto a crowded medieval Cairo market street",
      "the impossible moment: so much gold that the market drowns in it", "merchants' scales tipping, gold "
      "spilling off stalls, minarets in the haze behind", "low angle from the street, 24 mm lens",
      P=CAIRENES, label="బంగారం?", hero=True, v=(
          "a busy medieval Cairo market street in golden haze.",
          "a torrent of gold dust and bars pours down onto the stalls; merchants step back astonished.",
          "the gold piles up around their feet and glitters in the light.",
          "slow push in, then tilt down",
          "heavy gold falls heavily and piles up; cloth and dust move naturally",
          "rushing metal, a crowd gasp, a deep drum")),
], search="Cairo medieval market")
B("ఇంకో రాజు... ఐదేళ్లకోసారి తన సంపదంతా దానం చేసేశాడు.",
  "Inko raaju... aidhellakosaari thana sampadhanthaa dhaanam chesesaadu.", 0, [
    S("a king's silhouette standing over heaps of gold, cloth and grain being handed to a vast crowd at a river "
      "bank", "everything given away", "endless lines of people, monks, heaps shrinking", "high wide shot, 24 mm",
      P=KING7, Sx=PRAYAG, W=HAZE, L=GOLD, G=G_EPIC, v=(
          "huge heaps of gold, silk and grain stand on a river bank before a vast crowd.",
          "servants carry the gifts into the crowd; the heaps shrink fast.",
          "the king's silhouette stands alone beside the empty ground.",
          "slow crane up and back",
          "realistic crowd and cloth movement; the king's face never shown",
          "crowd murmur, conch shells, a soft rising string")),
], search="Prayagraj Sangam")
B("ఇవి కట్టుకథలు కాదు. ఆ కాలంలో రాసిన సాక్ష్యాలు ఉన్నాయి.",
  "Ivi kattukathalu kaadhu. Aa kaalamlo raasina saakshyaalu unnaayi.", 0,
  scene=DOC("Al-Umari on Mansa Musa in Cairo, 1324", "Al-Umari, tr. via Boston University African Studies Center",
            "GOLD PRICE FELL",
            ["This man [Mansa Musa] flooded Cairo with his benefactions.",
             "They exchanged gold until they depressed its value in Egypt and caused its price to fall."],
            ["They exchanged gold until they depressed its value in Egypt and caused its price to fall."]),
  visual="document: al-Umari's account of gold falling in Cairo", search="Mansa Musa Catalan Atlas",
  callout="1324", callout_sub="కైరోలో బంగారం ధర పతనం")
B("ఈ రోజు మనం చేసేది ఇరవై ఒక్క శతాబ్దాల ప్రయాణం... రెండు వేల ఏళ్లు!",
  "Ee roju manam chesedhi iravai okka shathaabdhaala prayaanam... rendu vela ellu!", 0, [
    S("a giant hourglass in a dark vault, its sand made of tiny gold coins from many ages", "time measured in gold",
      "Roman, Indian, Arab and modern coins falling through the glass", "medium close-up, 50 mm lens",
      motion="zoom_out", v=(
          "a giant hourglass stands in a dark vault, its top full of tiny gold coins.",
          "the coins stream down through the neck, glittering in a beam of light.",
          "the camera pulls back to show treasure piles around the hourglass.",
          "slow pull back",
          "coins fall like heavy sand; the glass stays still",
          "a soft clock tick, trickling metal, low drone")),
])
B("ప్రతి శతాబ్దంలో అసలు కుబేరుడు ఎవరు? ఎంత సంపాదించాడు? ఏం చేశాడు?",
  "Prathi shathaabdhamlo asalu kuberudu evaru? Entha sampaadhinchaadu? Em chesaadu?", 0, [
    S("a row of empty golden thrones from different ages fading into darkness", "who sat on each throne?",
      "a Roman curule chair, an Indian simhasana, a Mughal throne, a modern office chair, all gold-lit",
      "long tracking shot down the row, 35 mm lens", label="ఎవరు?", motion="pan_right"),
])
B("ఈ లిస్ట్‌లో ఒకరు... మన హైదరాబాద్ వాళ్లు! ఎవరో చివర్లో తెలుస్తుంది.",
  "Ee list lo okaru... mana Hyderabad vaallu! Evaro chivarlo thelusthundhi.", 0, [
    S("the Charminar at night with a faint gold glow, a mysterious silhouette on a balcony nearby",
      "the hidden Hyderabad connection", "the four minarets lit warm gold, a dark figure in a cap, mist",
      "low angle wide shot, 24 mm lens", P="a dark silhouette of a man in a cap, no face", Sx=HYD, W=NIGHT,
      L=COLD, G=G_MYST, label="హైదరాబాద్?", hero=True, cf="still", v=(
          "the Charminar stands in night mist with a warm glow.",
          "the camera drifts closer and a dark silhouette appears on a nearby balcony.",
          "the silhouette turns away into the shadow.",
          "slow push in",
          "the monument stays solid; only mist, light and the silhouette move",
          "night wind, a distant azaan-free low hum, a single tabla hit")),
], search="Charminar Hyderabad night")
B("కానీ ముందు ఒక నిజం... పాత కాలం సంపదను ఎవరూ కచ్చితంగా లెక్కపెట్టలేరు.",
  "Kaani mundhu oka nijam... paatha kaalam sampadhanu evaroo kacchithamgaa lekkapettaleru.", 0, [
    S("an old scale with Roman coins on one side and a modern banknote on the other, wobbling",
      "you cannot weigh different ages", "the scale never settles, dust in the light", "close-up, 85 mm lens",
      L=LAMP),
])
B("అందుకే మనం చెప్పేది... ఆ కాలం సాక్షుల మాటలు, చరిత్రకారుల అంచనాలు మాత్రమే.",
  "Andhuke manam cheppedhi... aa kaalam saakshula maatalu, charithrakaarula anchanaalu maathrame.", 0, [
    S("old manuscripts, a Latin wax tablet, a palm-leaf book and a Persian ledger on a desk", "the evidence",
      "a quill, a lamp, a magnifying glass, seals", "top-down shot, 35 mm lens", L=LAMP,
      avoid=AVOID + ", readable text"),
])

# ================================================================ 1 ROME: 1st-4th CENTURY
CUR.update(P=ROMAN, S=ROME, W=CLEAR, L=SUN, G=G_EPIC)
B("మొదటి శతాబ్దం. మన ప్రయాణం మొదలయ్యేది రోమ్‌లో. మొదటి చక్రవర్తి... అగస్టస్.",
  "Modhati shathaabdham. Mana prayaanam modhalayyedhi Rome lo. Modhati chakravarthi... Augustus.", 1, [
    S("1st-century Rome seen from a hill at sunrise, the Forum and marble temples", "the empire's heart",
      "smoke from hearths, the Tiber, crowds on the roads", "aerial wide shot, 24 mm lens", L=GOLD,
      v=("the sun rises over marble temples and red roofs of ancient Rome.",
         "the camera glides over the Forum where crowds gather.",
         "a gold-lit imperial palace comes into view on the hill.",
         "slow aerial glide", "smoke and people move naturally; buildings stay solid",
         "city murmur, a Roman horn, wind")),
], search="Roman Forum")
B("ఆయన తన పనులన్నీ ఒక శాసనంలో రాయించాడు. దాని పేరు... రెస్ గెస్టే.",
  "Aayana thana panulannee oka shaasanamlo raayinchaadu. Dhaani peru... Res Gestae.", 1, [
    S("bronze tablets with Latin inscriptions fixed on the wall of a Roman mausoleum", "the emperor's own record",
      "lines of engraved Latin, a torch's reflection", "medium close-up, 50 mm lens", P=NOBODY, L=LAMP,
      avoid=AVOID + ", readable text"),
], search="Monumentum Ancyranum")
B("అందులో ఒక లెక్క ఉంది. తన సొంత ఆస్తి నుంచి సైన్యానికి ఇచ్చిన డబ్బు.",
  "Andhulo oka lekka undhi. Thana sontha aasthi nunchi sainyaaniki icchina dabbu.", 1,
  scene=DOC("Res Gestae Divi Augusti, 17", "Res Gestae, tr. Shipley (LacusCurtius, University of Chicago)",
            "FROM MY OWN PATRIMONY",
            ["I contributed one hundred and seventy million sesterces out of my own patrimony to the military "
             "treasury, which was established on my advice that from it gratuities might be paid to soldiers who "
             "had seen twenty or more years of service."],
            ["one hundred and seventy million sesterces out of my own patrimony"]),
  visual="document: Res Gestae 17, 170 million sesterces", search="Res Gestae Divi Augusti",
  callout="170,000,000", callout_sub="సెస్టర్సెస్, సొంత ఆస్తి నుంచి")
B("నూట డెబ్బై మిలియన్ సెస్టర్సెస్! అది కూడా ఒక్కసారి ఇచ్చిన కానుక.",
  "Noota debbhai million sestertii! Adhi kooda okkasaari icchina kaanuka.", 1, [
    S("Roman soldiers carrying heavy chests of coins into a treasury", "the gift delivered",
      "chests bending wooden poles, coins spilling, a clerk counting on a wax tablet",
      "medium-wide shot, 35 mm lens", P="Roman soldiers and treasury clerks in tunics", Sx=ROMANTREAS, L=LAMP,
      v=("soldiers carry heavy iron-bound chests into a torch-lit vault.",
         "they set the chests down and one lid opens, coins spilling out.",
         "a clerk scratches a number on a wax tablet.",
         "tracking shot following the chests", "heavy chests move heavily; coins tumble naturally",
         "footsteps, clinking coins, torches crackling")),
])
B("ఇరవై ఏళ్లకు పైగా సేవ చేసిన సైనికులకు... బహుమతులు ఇవ్వడానికే ఆ ఖజానా పెట్టాడు.",
  "Iravai ellaku paigaa seva chesina sainikulaku... bahumathulu ivvadaanike aa khajaanaa pettaadu.", 1, [
    S("grey-haired Roman veterans receiving bags of coins from an official at a table", "the veterans paid",
      "scars, old helmets under their arms, a clerk's wax tablet, a line of soldiers", "medium shot, 35 mm lens",
      P="Roman veterans in their 40s and 50s in worn red tunics; a clerk in a white tunic", Sx=ROMANTREAS,
      L=LAMP),
])
B("ఈజిప్ట్‌ను రోమ్‌లో కలిపింది ఆయనే. ఆ ధాన్యపు దేశం ఆయన చేతుల్లోనే ఉంది.",
  "Egypt nu Rome lo kalipindhi aayane. Aa dhaanyapu dhesham aayana chethullone undhi.", 1,
  scene={"type": "map", "map": {"pins": [{"lonlat": ROMA, "label": "రోమ్", "at": 0.8},
                                         {"lonlat": ALEX, "label": "ఈజిప్ట్", "at": 2.4}],
                                "routes": [{"from": ALEX, "to": ROMA, "at": 3.4, "color": "#F5C542",
                                            "dashed": True}],
                                "focus": [[8.0, 26.0], [36.0, 46.0]]}},
  visual="map: Egypt's grain and gold flowing to Rome", search="Roman Egypt")
B("సెనేటర్లు ఆయన అనుమతి లేకుండా... ఈజిప్ట్‌లో అడుగు కూడా పెట్టకూడదు!",
  "Senatorlu aayana anumathi lekundaa... Egypt lo adugu kooda pettakoodadhu!", 1, [
    S("Roman guards blocking a senator in a toga at the harbour gate of Alexandria", "Egypt closed to senators",
      "spears crossed, grain ships behind, the lighthouse of Alexandria far away", "medium shot, 35 mm lens",
      P="Roman guards and an older senator in a white toga with a red stripe, faces half in shadow",
      Sx="the harbour of Roman Alexandria: grain ships, stone quays, the Pharos lighthouse", L=GOLD),
], search="Alexandria harbour ancient")
B("రెండో శతాబ్దం. ఈసారి రాజు కాదు... ఏథెన్స్‌లో ఒక పౌరుడు, హెరోడెస్ అటికస్.",
  "Rendo shathaabdham. Eesaari raaju kaadhu... Athens lo oka pourudu, Herodes Atticus.", 1, [
    S("a rich Athenian man walking through a marble workshop, sculptors bowing", "a private citizen richer "
      "than kings", "white marble blocks, chisels, the Acropolis behind", "tracking shot, 35 mm lens", P=GREEK,
      Sx=ATHENS, L=GOLD),
], search="Herodes Atticus")
B("కథ ప్రకారం... ఆయన తండ్రికి ఇంట్లోనే ఒక పెద్ద నిధి దొరికిందట!",
  "Katha prakaaram... aayana thandriki intlone oka pedda nidhi dhorikindhata!", 1, [
    S("an old Greek house floor broken open, a buried clay jar full of gold coins glowing in lamplight",
      "the treasure found", "broken floor tiles, a shovel, a hand lifting coins", "close-up, 50 mm lens",
      P="the weathered hands of an older Greek man, no face", Sx="a 1st-century house in Athens", L=LAMP,
      G=G_MYST, label="నిధి", v=(
          "a shovel breaks through the floor of a dark old house.",
          "a clay jar is uncovered and gold coins glow inside in the lamplight.",
          "a hand lifts a fistful of coins; they spill back down.",
          "slow push in", "coins fall heavily; dust settles", "digging, a gasp, clinking gold")),
], search="Herodes Atticus")
B("కథ ప్రకారం ఆయన చక్రవర్తికి ఉత్తరం రాశాడు... నిధి దొరికింది, ఏం చేయాలి? జవాబు: వాడుకో!",
  "Katha prakaaram aayana chakravarthiki uttharam raasaadu... nidhi dhorikindhi, em cheyaali? Javaabu: vaaduko!",
  1, [
    S("a nervous Greek man writing a letter by lamplight beside a jar of gold coins", "the letter to the emperor",
      "a wax tablet and stylus, a sealed scroll, the gold jar half hidden under a cloth", "medium shot, 50 mm lens",
      P="an older Greek man in a plain himation, seen from the side in shadow", Sx="a 1st-century house in Athens",
      L=LAMP, G=G_MYST, avoid=AVOID + ", readable text"),
])
B("ఆ డబ్బుతో ఏథెన్స్‌లో పాలరాతి స్టేడియం కట్టించాడు... కేవలం నాలుగేళ్లలో!",
  "Aa dabbutho Athens lo paalaraathi stadium kattinchaadu... kevalam naalugellalo!", 1, [
    S("a white marble stadium being completed in Athens, workers fitting the last marble seats",
      "the stadium rising", "hundreds of marble benches, ox carts with marble blocks, cranes of timber",
      "aerial wide shot, 24 mm lens", P="Greek and Roman stone workers in short tunics", Sx=ATHENS, L=SUN,
      v=("rough ground lies between two hills in ancient Athens.",
         "rows of white marble seats rise quickly around a long track.",
         "the finished stadium gleams in the sun.",
         "slow aerial orbit, time-lapse", "only construction progress changes; hills stay put",
         "hammering sped up, a crowd cheer")),
], search="Panathenaic Stadium")
B("చనిపోయిన భార్య రెజిల్లా జ్ఞాపకంగా... దేవదారు కప్పుతో ఒక సంగీత మందిరం కట్టాడు.",
  "Chanipoyina bhaarya Regilla gnyaapakamgaa... dhevadhaaru kapputho oka sangeetha mandhiram kattaadu.", 1, [
    PH("Odeon of Herodes Atticus", 2, "pan_right"),
], search="Odeon of Herodes Atticus")
B("మూడో శతాబ్దం... ఇక్కడ ట్విస్ట్. ఈ శతాబ్దంలో సంపాదించినవాళ్ల కంటే, కోల్పోయినవాళ్లే ఎక్కువ.",
  "Moodo shathaabdham... ikkada twist. Ee shathaabdhamlo sampaadhinchinavaalla kante, kolpoyinavaalle ekkuva.",
  1, [
    S("a Roman frontier camp at dusk, unpaid soldiers shouting around a general's tent", "an empire in crisis",
      "campfires, raised spears, an empty pay chest tipped over", "wide shot, 28 mm lens", P=SOLDIERS,
      Sx=CAMP, W="cold wind, smoke", L="dusk firelight", G=G_MYST, v=(
          "angry soldiers gather around an empty pay chest at dusk.",
          "they raise spears and shout toward a tent.",
          "the tent flap blows open in the wind; it is empty.",
          "handheld push in", "fire and cloth move in the wind; realistic crowd",
          "shouting, wind, a war horn")),
], search="Roman soldiers")
B("సైన్యానికి జీతాలు ఇవ్వలేక... చక్రవర్తులు నాణేల్లో వెండిని తగ్గించేశారు.",
  "Sainyaaniki jeethaalu ivvaleka... chakravarthulu naanellO vendini thagginchesaaru.", 1, [
    S("a mint worker pouring copper into a pot of melted silver", "silver mixed with copper",
      "a glowing crucible, sparks, coin moulds, a pile of shiny coins turning dull", "close-up, 50 mm lens",
      P=WORKERS, Sx=MINT, L="furnace glow", G=G_GOLD, v=(
          "melted silver glows in a crucible.",
          "a worker pours red molten copper into it; the silver turns dull and reddish.",
          "the mix is poured into coin moulds.",
          "static close-up", "real molten-metal flow and sparks", "furnace roar, hiss, hammer")),
])
B("ఒకప్పుడు స్వచ్ఛమైన వెండి నాణెం... రెండు వందల డెబ్బై నాటికి దాదాపు రాగి ముక్క!",
  "Okappudu svachchamaina vendi naanem... rendu vandhala debbhai naatiki dhaadhaapu raagi mukka!", 1,
  scene=CHECK("రోమ్ వెండి నాణెం", [("మొదటి శతాబ్దం: స్వచ్ఛమైన వెండి", True, 0.8),
                                  ("మూడో శతాబ్దం: దాదాపు రాగి", False, 3.0)]),
  visual="checklist: the Roman silver coin turning into copper", search="antoninianus coin", reveal=True)
B("అందుకే మూడో శతాబ్దంలో... ఒక్క కుబేరుడి పేరు కూడా గట్టిగా చెప్పలేం. డబ్బే విలువ కోల్పోయిన కాలం అది.",
  "Andhuke moodo shathaabdhamlo... okka kuberudi peru kooda gattigaa cheppalem. Dabbe viluva kolpoyina kaalam adhi.", 1, [
    S("an empty Roman throne covered in dust and spider webs in a ruined hall", "no clear name",
      "broken columns, a fallen laurel wreath, dull copper coins on the floor", "wide shot, 28 mm lens",
      P=NOBODY, Sx="a ruined 3rd-century Roman palace hall", L="dusty shafts of light", G=G_ARCH,
      motion="zoom_out"),
])
B("నాలుగో శతాబ్దం. కాన్స్టంటైన్ చక్రవర్తి ఒక కొత్త బంగారు నాణెం తెచ్చాడు... సాలిడస్.",
  "Naalugo shathaabdham. Constantine chakravarthi oka kottha bangaaru naanem thecchaadu... solidus.", 1, [
    S("a single new gold Roman coin spinning on a marble table in a palace hall", "the new gold coin",
      "a crowned profile on the coin (no real face detail), purple silk, a lamp", "macro shot, 100 mm lens",
      P=NOBODY, Sx=CONST, L=LAMP, G=G_GOLD, label="SOLIDUS", v=(
          "a bright gold coin spins on a dark marble table.",
          "it slows, wobbles and rings as it falls flat.",
          "lamplight glints across its rim.",
          "macro, slow orbit", "realistic spinning coin physics", "a ringing coin, a soft choir")),
], search="Constantine solidus")
B("ఒక రోమన్ పౌండ్ బంగారంతో... సరిగ్గా డెబ్బై రెండు నాణేలు. నమ్మకమైన డబ్బు తిరిగొచ్చింది.",
  "Oka Roman pound bangaaramtho... sariggaa debbhai rendu naanelu. Nammakamaina dabbu thirigocchindhi.", 1, [
    S("seventy-two gold coins laid out in neat rows beside a single gold bar on a scale", "seventy-two to a pound",
      "a bronze balance, a gold ingot, rows of coins", "top-down shot, 50 mm lens", P=NOBODY, Sx=MINT,
      L=LAMP, G=G_GOLD),
])

# ================================================================ 2 5th-9th CENTURY
CUR.update(P=INDIANS5, S=PATALI, W=HAZE, L=GOLD, G=G_EPIC)
B("ఐదో శతాబ్దం. ఇప్పుడు మన దేశం వంతు... గుప్తుల బంగారు కాలం.",
  "Aidho shathaabdham. Ippudu mana dhesham vanthu... Gupthula bangaaru kaalam.", 2, [
    S("a 5th-century Indian royal city at sunset with palaces, stupas and the Ganga", "India's golden age",
      "boats on the river, elephants at the gate, smoke from homes", "aerial wide shot, 24 mm lens",
      P="townspeople far away", v=(
          "the sun sets over a timber-and-brick royal city on the Ganga.",
          "boats drift and an elephant procession passes the city gate.",
          "temple lamps light up one by one.",
          "slow aerial glide", "water and people move naturally", "temple bells, river, flute")),
], search="Gupta gold coin")
B("చైనా నుంచి ఫాహియాన్ అనే బౌద్ధ యాత్రికుడు... కాలినడకన భారత్ వచ్చాడు.",
  "China nunchi Faahiyaan ane bauddha yaathrikudu... kaalinadakana Bhaarath vacchaadu.", 2,
  scene={"type": "map", "map": {"pins": [{"lonlat": XIAN, "label": "చైనా", "at": 0.8},
                                         {"lonlat": PATNA, "label": "మగధ", "at": 3.2}],
                                "routes": [{"from": XIAN, "to": PATNA, "at": 1.6, "color": "#38BDF8",
                                            "dashed": True}],
                                "focus": [[70.0, 18.0], [115.0, 42.0]]}},
  visual="map: Faxian's journey from China to Magadha", search="Faxian")
B("మగధ ప్రజలు ధనవంతులు, సుఖంగా ఉన్నారని ఆయన రాశాడు.",
  "Magadha prajalu dhanavanthulu, sukhamgaa unnaarani aayana raasaadu.", 2, [
    S("a Chinese pilgrim monk writing in a scroll while watching a busy, prosperous Indian street",
      "the eyewitness notes", "markets of cloth and grain, a procession of carts", "over-the-shoulder shot, 50 mm",
      P=PILGRIM + "; " + INDIANS5, L=GOLD),
], search="Faxian")
B("అక్కడ ఉచితంగా మందులు, సాయం ఇచ్చే ఇళ్లు కూడా ఉండేవట.",
  "Akkada uchithamgaa mandhulu, saayam icche illu kooda undevata.", 2, [
    S("a charity house where a physician gives herbs and rice to poor people for free", "free medicine",
      "clay pots of herbs, a mortar and pestle, people waiting on a veranda", "medium shot, 35 mm lens",
      L=GOLD, v=("poor people wait on the veranda of a charity house.",
                 "a physician grinds herbs and hands a bowl to an old man.",
                 "a woman receives rice and bows gratefully.",
                 "slow dolly sideways", "realistic hands and cloth movement", "soft voices, a pestle, birds")),
])
B("అనాథలు, వికలాంగులు, రోగులు... అందరినీ అక్కడ వైద్యులు ఉచితంగా చూసేవారట.",
  "Anaathalu, vikalaangulu, rogulu... andharinee akkada vaidhyulu uchithamgaa choosevaarata.", 2, [
    S("a physician examining a sick child while orphans and an old man with a crutch wait their turn",
      "doctors for the poor", "herbal pastes, clay bowls, a cotton mat, morning light through a doorway",
      "medium-wide shot, 35 mm lens", L="soft morning light"),
])
B("ఇంకా ఆశ్చర్యం... అక్కడి రాజు మరణశిక్ష వేయడు, ఎక్కువగా జరిమానాలే వేస్తాడట.",
  "Inkaa aashcharyam... akkadi raaju maranashiksha veyadu, ekkuvagaa jarimaanaale vesthaadata.", 2, [
    S("a royal court where a judge accepts a small bag of coins as a fine instead of punishment",
      "a fine, not a sword", "a scribe recording, a relieved man bowing, an unused sword on the wall",
      "medium-wide shot, 35 mm lens", P=INDIANS5 + "; a royal judge in white", Sx=PATALI + ", a court hall",
      L=LAMP),
])
CUR.update(P="Byzantine courtiers in silk, guards in gold armour, at a distance", S=BYZ, W=CLEAR, L=SUN)
B("ఆరో శతాబ్దం. కాన్స్టాంటినోపుల్‌లో జస్టీనియన్ చక్రవర్తి.",
  "Aaro shathaabdham. Constantinople lo Justinian chakravarthi.", 2, [
    S("6th-century Constantinople by the sea with palaces and a giant new dome", "the new Rome",
      "ships in the Bosporus, gold mosaics glinting", "aerial wide shot, 24 mm lens", L=GOLD),
], search="Constantinople")
B("ముందు చక్రవర్తి అనస్టేషియస్... ఖజానా నిండా బంగారం దాచి వెళ్లాడు.",
  "Mundhu chakravarthi Anastasius... khajaanaa nindaa bangaaram dhaachi vellaadu.", 2, [
    S("a vault packed to the ceiling with chests of gold, an old official locking the door", "the full treasury",
      "iron keys, wax seals, chests stacked high", "medium shot, 35 mm lens",
      P="an old Byzantine treasury official, seen from behind", Sx=BASIL, L=LAMP, G=G_GOLD),
])
B("రహస్య చరిత్రలో ప్రొకోపియస్ రాశాడు... జస్టీనియన్ ఆ బంగారమంతా ఖర్చు చేసేశాడని!",
  "Rahasya charithralo Procopius raasaadu... Justinian aa bangaaramanthaa kharchu chesesaadani!", 2,
  scene=DOC("The Secret History", "Procopius, Secret History (Fordham Medieval Sourcebook)", "NOTHING WAS LEFT",
            ["For the treasurers and those in charge of the other imperial properties had been able, during "
             "Anastasius's rule of more than twenty-seven years over the Romans, easily to accumulate 3,200 gold "
             "centenaries; and of all these nothing at all was left, for it had been squandered by this man while "
             "Justin still lived"],
            ["of all these nothing at all was left"]),
  visual="document: Procopius on Justinian spending Anastasius' gold", search="Justinian", reveal=True)
B("ఆ ఖర్చుతో కట్టిన ఒక అద్భుతం ఈ రోజుకీ నిలబడే ఉంది... హాగియా సోఫియా!",
  "Aa kharchutho kattina oka adbhutham ee rojukee nilabade undhi... Hagia Sophia!", 2, [
    PHC("Hagia Sophia interior", 4, "the giant dome of Hagia Sophia from below",
        "Hagia Sophia, Istanbul: the 6th-century dome with rings of windows",
        ("the great dome of Hagia Sophia seen from below, light pouring through its windows.",
         "the camera slowly rotates looking straight up into the dome.",
         "sunbeams shift gently across the gold surfaces.",
         "slow upward rotation", "the building never moves; only light and camera",
         "a deep choir echo")),
], search="Hagia Sophia interior")
B("ఐదు వందల ముప్పై ఏడులో పూర్తయిన గుడి. ఐదేళ్లలోనే కట్టేశారు.",
  "Aidhu vandhala muppai edulo poorthaina gudi. Aidhellalone kattesaaru.", 2, [
    PH("Hagia Sophia interior", 2, "zoom_out"),
    S("thousands of builders raising the great dome of Hagia Sophia on timber scaffolds", "the dome rising",
      "brick courses, timber cranes, ropes, mosaic workers", "wide low angle, 20 mm lens",
      P="6th-century Byzantine builders in tunics, at a distance", L=GOLD, G=G_EPIC),
], search="Hagia Sophia")
CUR.update(P=KING7, S=PRAYAG, W=HAZE, L=GOLD, G=G_EPIC)
B("ఏడో శతాబ్దం. సంపదంతా దానం చేసిన రాజు, హర్షవర్ధనుడు. ఇది నాకు బాగా నచ్చిన కథ.",
  "Edo shathaabdham. Sampadhanthaa dhaanam chesina raaju, Harshavardhanudu. Idhi naaku baagaa nacchina katha.", 2, [
    S("a 7th-century North Indian emperor in silhouette on a balcony above a river at dawn", "the giving king",
      "a gold crown's outline, river mist, temple spires", "low angle, 35 mm lens", L="dawn light",
      label="హర్షుడు"),
], search="Harsha")
B("చైనా యాత్రికుడు హ్యుయెన్ త్సాంగ్... ఇది స్వయంగా చూసి రాశాడు.",
  "China yaathrikudu Hiuen Tsang... idhi svayamgaa choosi raasaadu.", 2, [
    S("a Chinese pilgrim monk watching a vast assembly at a river confluence, writing on a scroll",
      "the eyewitness", "the monk's brush, the crowd below, pavilions", "over-the-shoulder, 50 mm lens",
      P=PILGRIM, L=GOLD),
], search="Xuanzang")
B("ప్రయాగలో, గంగా యమునల సంగమం దగ్గర... ఐదేళ్లకోసారి ఒక మహా సభ.",
  "Prayaaga lo, Gangaa Yamunala sangamam dhaggara... aidhellakosaari oka mahaa sabha.", 2, [
    S("the Ganga-Yamuna confluence at Prayag with a vast camp of tents and pavilions", "the great assembly",
      "two rivers of different colours meeting, flags, smoke, crowds", "aerial wide shot, 24 mm lens",
      P="a vast crowd of 7th-century monks, Brahmins and poor people, at a distance", v=(
          "two rivers of different colours meet beside a vast camp of pavilions.",
          "the camera glides over flags and crowds gathering on the sand.",
          "conch smoke rises as the assembly begins.",
          "slow aerial glide", "rivers flow, flags wave; crowd moves naturally",
          "conch shells, crowd, river")),
], search="Triveni Sangam Prayagraj")
B("ఐదేళ్లు కూడబెట్టిన సంపదంతా... ఒక్క రోజులో దానం చేసేవాడట!",
  "Aidhellu koodabettina sampadhanthaa... okka rojulo dhaanam chesevaadata!", 2,
  scene=DOC("Si-yu-ki, Buddhist Records of the Western World", "Xuanzang, tr. S. Beal (1884), archive.org",
            "ONE DAY, FIVE YEARS' WEALTH",
            ["Siladitya-raja, after the example of his ancestors, distributes here in one day the accumulated "
             "wealth of five years."],
            ["distributes here in one day the accumulated wealth of five years"]),
  visual="document: Xuanzang on Harsha's five-yearly gift", search="Xuanzang", reveal=True,
  callout="5 ఏళ్ల సంపద", callout_sub="ఒక్క రోజులో దానం")
B("చివరికి తన కిరీటం, రత్నాల హారాలు కూడా ఇచ్చేశాడు!",
  "Chivariki thana kireetam, rathnaala haaraalu kooda icchesaadu!", 2, [
    S("a king's hands lifting a jewelled crown and pearl necklaces off and placing them in a monk's bowl",
      "the last gift", "a gold crown, pearl strings, a wooden alms bowl", "close-up, 85 mm lens",
      P="a king's hands and a monk's hands only, no faces", L=GOLD, label="కిరీటం కూడా", hero=True,
      cf="still", v=(
          "a king's hands lift a jewelled gold crown.",
          "he lowers it with pearl necklaces into a monk's simple alms bowl.",
          "the hands fold in a namaste.",
          "slow push in", "real weight of gold and pearls; hands move gently",
          "a soft bell, a single flute note")),
], reveal=True)
B("సంపద దాచుకుంటే కాదు... ఇస్తే గొప్ప అని చూపించిన రాజు. ఇలాంటి రాజు చరిత్రలో అరుదు.",
  "Sampadha dhaachukunte kaadhu... isthe goppa ani choopinchina raaju. Ilaanti raaju charithralo arudhu.", 2, [
    S("the empty river bank at sunset with a lone simple cloth tent, the crowds walking home with gifts",
      "a quiet lesson", "footprints in the sand, the confluence glowing", "wide shot, 24 mm lens",
      P="people walking away far off", L=GOLD, motion="zoom_out"),
])
CUR.update(P=CALIPH, S=BAGHDAD, W=CLEAR, L=SUN, G=G_EPIC)
B("ఎనిమిదో శతాబ్దం. బాగ్దాద్ ఖలీఫా... హారూన్ అల్ రషీద్.",
  "Enimidho shathaabdham. Baghdad khaleefaa... Haaroon al Rasheed.", 2, [
    S("the round city of Baghdad on the Tigris in the 8th century, domes and boats", "the caliph's capital",
      "circular walls, green domes, boats with silk bales", "aerial wide shot, 24 mm lens",
      P="crowds at a distance", L=GOLD, v=(
          "the round walled city of Baghdad lies beside the Tigris at golden hour.",
          "boats drift on the river as the camera glides toward the domes.",
          "a palace gate opens in the distance.",
          "slow aerial glide", "water and boats move naturally", "river, call of traders, an oud")),
], search="Abbasid Baghdad")
B("చార్లెమాన్ జీవిత చరిత్ర ప్రకారం... హారూన్ దాదాపు తూర్పు అంతటినీ పాలించాడు.",
  "Charlemagne jeevitha charithra prakaaram... Haaroon dhaadhaapu thoorpu anthatinee paalinchaadu.", 2, [
    S("a caliph in silhouette at a palace window over a vast eastern empire", "the eastern ruler",
      "silk curtains, a map of the world on the wall, lamps", "medium shot from behind, 50 mm lens", L=LAMP),
])
B("చార్లెమాన్ ఒక ఏనుగు అడిగితే... తన దగ్గరున్న ఒకే ఒక ఏనుగును పంపించాడు!",
  "Charlemagne oka enugu adigithe... thana dhaggarunna oke oka enugunu pampinchaadu!", 2, [
    S("an Asian elephant walking into a muddy Frankish town as amazed people stare", "the gift arrives",
      "timber houses, a stone church, children pointing, an Arab handler", "wide shot, 28 mm lens", P=FRANKS,
      Sx=AACHEN, W="grey European sky", L="soft overcast light", G=G_EPIC, label="ఒకే ఏనుగు", hero=True, v=(
          "a muddy Frankish town street under a grey sky.",
          "a huge elephant walks in with its handler; people stop and stare, children run.",
          "the elephant raises its trunk.",
          "tracking shot beside the elephant", "heavy elephant steps, mud splashes, crowd reacts",
          "elephant trumpet, gasps, church bell")),
], reveal=True)
CUR.update(P=ARABMERCH, S=DECCAN, W=CLEAR, L=SUN, G=G_EPIC)
B("తొమ్మిదో శతాబ్దం. ఎనిమిది వందల యాభై ఒకటిలో... అరబ్ వ్యాపారి సులేమాన్ ఒక లిస్ట్ రాశాడు.",
  "Thommidho shathaabdham. Enimidhi vandhala yaabhai okatilo... Arab vyaapaari Sulaimaan oka list raasaadu.",
  2, [
    S("an Arab merchant writing in a notebook on a dhow's deck off India's western coast", "the list",
      "a lateen sail, spice sacks, the Konkan coast's green hills", "medium shot, 50 mm lens", v=(
          "an Arab trading dhow sails along a green coast.",
          "a merchant on deck writes quickly in his notebook.",
          "he looks up at the coastline as gulls pass.",
          "slow dolly in", "sea and sail move naturally", "waves, gulls, wind")),
], search="dhow ship")
B("ప్రపంచంలో నలుగురు గొప్ప రాజులు. బాగ్దాద్ ఖలీఫా, చైనా చక్రవర్తి, రోమన్ల రాజు...",
  "Prapanchamlo naluguru goppa raajulu. Baghdad khaleefaa, China chakravarthi, Romanla raaju...", 2,
  scene=CHECK("ప్రపంచంలో నలుగురు గొప్ప రాజులు", [("బాగ్దాద్ ఖలీఫా", True, 0.5), ("చైనా చక్రవర్తి", True, 1.7),
                                               ("రోమన్ల (బైజాంటైన్) రాజు", True, 2.9),
                                               ("భారత్: బల్హారా", True, 4.6)]),
  visual="checklist: Sulaiman's four great kings of the world", search="Sulaiman merchant")
B("నాలుగో పేరు... భారత్‌కు చెందిన 'బల్హారా'! భారత రాజుల్లో అందరికంటే గొప్పవాడు.",
  "Naalugo peru... Bhaarathku chendhina 'Balhara'! Bhaaratha raajullo andharikante goppavaadu.", 2, [
    S("a Deccan king's war elephants and cavalry parading through a stone gateway", "the Balhara's power",
      "dozens of armoured elephants, horses, banners, a crowd", "wide low angle, 24 mm lens",
      P="9th-century Deccan soldiers and mahouts in dhotis and turbans, a king far away under a parasol, no face",
      L=GOLD, label="బల్హారా", v=(
          "a stone city gate stands under a bright sky.",
          "armoured war elephants and cavalry march through it in a long parade.",
          "a royal parasol appears far behind them.",
          "low tracking shot", "heavy elephants move heavily, dust rises", "drums, trumpets, hooves")),
], reveal=True)
B("అయితే ఈ బల్హారా ఏ వంశమో... చరిత్రకారులు ఇప్పటికీ వాదించుకుంటున్నారు.",
  "Ayithe ee Balhara E vamshamo... charithrakaarulu ippatikee vaadhinchukuntunnaaru.", 2, [
    S("scholars' old books and maps open on a desk with two different routes marked in red", "a debate",
      "an old map of India, notes in the margin, a lamp", "top-down shot, 35 mm lens", P=NOBODY,
      Sx="a 19th-century scholar's study", L=LAMP, G=G_ARCH, avoid=AVOID + ", readable text"),
])

# ================================================================ 3 10th-13th CENTURY
CUR.update(P=CHOLA, S=THANJ, W=CLEAR, L=GOLD, G=G_EPIC)
B("పదో శతాబ్దం చివర్లో... తంజావూరులో రాజరాజ చోళుడు సింహాసనం ఎక్కాడు.",
  "Padho shathaabdham chivarlo... Thanjaavoorulo Raajaraaja Choludu simhaasanam ekkaadu.", 3, [
    S("a Chola coronation in a stone hall, a king seen from behind as priests raise a gold crown",
      "the coronation", "brass lamps, flower garlands, conch blowers", "wide shot from behind, 28 mm lens",
      L=LAMP, v=("priests raise a gold crown in a lamp-lit stone hall.",
                 "they lower it onto the king's head as conches are blown.",
                 "flower petals fall around him.",
                 "slow push in from behind", "petals fall softly; the king's face never shown",
                 "conch shells, nadaswaram, chanting")),
], search="Brihadeeswara Temple")
B("తన పాలన ఇరవై ఐదో ఏట... వెయ్యి పదిలో బృహదీశ్వర ఆలయం పూర్తయింది.",
  "Thana paalana iravai aidho eta... veyyi padhilo Bruhadheeshwara aalayam poorthayindhi.", 3, [
    S("the towering granite vimana of the Brihadisvara temple at Thanjavur at golden hour", "the great temple",
      "the giant stone shikhara, the Nandi pavilion, devotees far below", "low angle wide shot, 20 mm lens",
      P="devotees in veshtis and silk sarees far below", label="1010", hero=True, cf="still", v=(
          "the granite tower of the great temple glows in golden light.",
          "the camera rises slowly up the carved tiers toward the top.",
          "birds circle the dome-shaped top stone.",
          "slow crane up", "the temple stays solid; birds and light move", "temple bells, nadaswaram")),
], search="Brihadeeswara Temple")
B("ఆ గుడి గోడల మీదే... తాను, తన అక్క, రాణులు ఇచ్చిన కానుకల లెక్క చెక్కించాడు.",
  "Aa gudi godala meedhe... thaanu, thana akka, raanulu icchina kaanukala lekka chekkinchaadu.", 3, [
    S("a stone carver engraving long lines of Tamil script on the granite base of a temple", "the gift list",
      "chisel, granite dust, lamp, rows of carved letters", "close-up, 50 mm lens",
      P="an 11th-century Tamil stone carver in a white veshti", L=GOLD, avoid=AVOID + ", readable text"),
])
B("బంగారు పళ్లేలు, కిరీటాలు, రత్నాలు... ఒక్కొక్కటి బరువుతో సహా రాసి ఉన్నాయి!",
  "Bangaaru pallelu, kireetaalu, rathnaalu... okkokkati baruvutho sahaa raasi unnaayi!", 3, [
    S("gold plates, jewelled crowns and necklaces laid before a temple shrine, a scribe weighing them",
      "every gift weighed", "a balance scale, palm-leaf ledger, lamps", "medium shot, 50 mm lens", L=LAMP,
      G=G_GOLD, v=("gold plates and crowns lie before a lamp-lit shrine.",
                   "a temple scribe places a gold dish on a balance and notes its weight.",
                   "lamp flames flicker across the jewels.",
                   "slow push in", "the scale tips realistically", "a bell, chanting, metal clink")),
])
CUR.update(P=NOBODY, S=BASIL, W=STILLAIR, L=LAMP, G=G_GOLD)
B("పదకొండో శతాబ్దం. బైజాంటైన్ చక్రవర్తి... రెండో బేసిల్.",
  "Padhakondo shathaabdham. Byzantine chakravarthi... rendo Basil.", 3, [
    S("an armoured Byzantine emperor in silhouette riding at the head of an army", "the soldier-emperor",
      "lances, banners with crosses, mountains", "wide shot, 28 mm lens",
      P="11th-century Byzantine cavalry; the emperor seen from behind in gold armour, no face",
      Sx="11th-century Balkan mountains", W="cold wind", L=GOLD, G=G_EPIC),
], search="Basil II")
B("ఆయన పాలన చివరికి ఖజానాలో... రెండు లక్షల టాలెంట్ల బంగారం పోగుపడిందట!",
  "Aayana paalana chivariki khajaanaalo... rendu lakshala talentla bangaaram pogupadindhata!", 3,
  scene=DOC("Chronographia, Book 1", "Michael Psellus, tr. E. R. A. Sewter (Fordham Medieval Sourcebook)",
            "200,000 TALENTS",
            ["So a huge sum of money was built up, partly by the exercise of strict economy, partly by fresh "
             "additions from abroad.",
             "Actually, the sum accumulated in the imperial treasury reached the grand total of 200,000 talents."],
            ["the sum accumulated in the imperial treasury reached the grand total of 200,000 talents"]),
  visual="document: Psellos on Basil II's 200,000 talents", search="Basil II", callout="2,00,000",
  callout_sub="టాలెంట్లు, బేసిల్ ఖజానా")
B("ఓడిన శత్రువుల సంపద, తిరుగుబాటుదారుల డబ్బు కూడా... అంతా ఆయన ఖజానాకే చేరింది.",
  "Odina shathruvula sampadha, thirugubaatudhaarula dabbu kooda... anthaa aayana khajaanaake cherindhi.", 3, [
    S("captured treasure from many lands being stacked into an imperial vault", "the treasury overflows",
      "carpets, silver vessels, gold coins, crowns of defeated kings", "wide shot, 24 mm lens",
      P="Byzantine servants carrying treasure, faces in shadow", v=(
          "servants carry captured treasure into a stone vault.",
          "piles of gold, silver and crowns rise toward the ceiling.",
          "the heavy door swings shut.",
          "slow tracking shot", "heavy objects move heavily", "clinking, footsteps, door boom")),
])
CUR.update(P=KHMER, S=ANGKOR, W=CLEAR, L=GOLD, G=G_EPIC)
B("పన్నెండో శతాబ్దం. కంబోడియాలో ఖ్మేర్ రాజు... రెండో సూర్యవర్మ.",
  "Pannendo shathaabdham. Cambodia lo Khmer raaju... rendo Sooryavarma.", 3, [
    S("thousands of Khmer builders hauling sandstone blocks toward a rising temple in the jungle",
      "the great project", "elephants pulling sledges, bamboo scaffolds, a moat being dug",
      "aerial wide shot, 24 mm lens", v=(
          "jungle surrounds a vast construction site.",
          "elephants and workers haul sandstone blocks up ramps toward rising towers.",
          "the five towers take shape in the golden light.",
          "slow aerial orbit", "heavy blocks move heavily; elephants walk realistically",
          "drums, workers' chant, elephants")),
], search="Angkor Wat")
B("ఆయన కట్టించింది అంకోర్ వాట్. ఇది మొదట... విష్ణువు గుడి!",
  "Aayana kattinchindhi Angkor Wat. Idhi modhata... Vishnuvu gudi!", 3, [
    PHC("Angkor Wat", 1, "Angkor Wat's five towers reflected in its pond",
        "Angkor Wat, Siem Reap, Cambodia: 12th-century Khmer temple with lotus-bud towers",
        ("Angkor Wat stands reflected in still water under a blue sky.",
         "the camera glides slowly forward over the water.",
         "clouds drift and the reflection ripples gently.",
         "slow forward glide", "the temple never moves; only water, clouds and camera",
         "birds, soft water, a temple gong")),
], search="Angkor Wat", reveal=True)
B("ప్రపంచంలోనే అతిపెద్ద మత కట్టడాల్లో ఒకటి... గోడలపై మన పురాణ కథలు.",
  "Prapanchamlone athipedda matha kattadaallo okati... godalapai mana puraana kathalu.", 3, [
    PH("Angkor Wat", 8, "pan_left"),
    PH("Angkor Wat", 7, "zoom_in"),
], search="Angkor Wat")
CUR.update(P=MONGOL, S=KHAN, W=CLEAR, L=GOLD, G=G_EPIC)
B("పదమూడో శతాబ్దం. చైనాను ఏలిన మంగోల్ చక్రవర్తి... కుబ్లాయ్ ఖాన్.",
  "Padhamoodo shathaabdham. Chainaanu elina Mongol chakravarthi... Kublai Khan.", 3, [
    S("a Mongol imperial court hall with red pillars and a throne in deep shadow", "the Great Khan's court",
      "guards with bows, silk banners, a gold throne, no face visible", "wide symmetric shot, 24 mm lens",
      L=LAMP),
], search="Kublai Khan")
B("మంగోలుల సామ్రాజ్యం... చరిత్రలోనే అతిపెద్ద, అంతా కలిసి ఉన్న భూ సామ్రాజ్యం.",
  "Mangolula saamraajyam... charithralone athipedda, anthaa kalisi unna bhoo saamraajyam.", 3, [
    S("Mongol horsemen riding across an endless grassland toward the horizon", "an empire without end",
      "hundreds of riders, banners, dust, mountains far away", "aerial wide shot, 24 mm lens",
      P="13th-century Mongol horsemen in fur hats and leather armour", Sx="the Central Asian steppe",
      W="wind across the grass", L=GOLD, v=(
          "an endless green steppe under a wide sky.",
          "hundreds of Mongol riders gallop across it, dust rising.",
          "the camera rises to show they reach the horizon.",
          "aerial tracking then crane up", "real horse gallop and dust", "hooves, wind, throat singing")),
], search="Mongol Empire")
B("మార్కో పోలో ఆశ్చర్యపోయాడు... కుబ్లాయ్ చెట్టు బెరడుతో డబ్బు తయారుచేస్తున్నాడు!",
  "Marco Polo aashcharyapoyaadu... Kublai chettu beradutho dabbu thayaaruchesthunnaadu!", 3, [
    S("workers in a Mongol-era mint pressing mulberry bark into sheets and stamping red seals on paper notes",
      "money from bark", "stacks of dark paper notes, red ink seals, bark strips", "medium shot, 35 mm lens",
      P="13th-century Chinese mint workers in plain robes", L=LAMP, v=(
          "workers soak strips of mulberry bark in a vat.",
          "the pulp is pressed into dark sheets and cut into notes.",
          "an official stamps each note with a red seal.",
          "slow tracking shot", "realistic paper and water handling", "water, stamping thuds, murmur")),
], search="Yuan dynasty banknote")
B("కాగితం డబ్బు! అందుకే... ఖాన్ దగ్గర రసవాద రహస్యం ఉందని రాశాడు పోలో.",
  "Kaagitham dabbu! Andhuke... Khan dhaggara rasavaadha rahasyam undhani raasaadu Polo.", 3,
  scene=DOC("The Book of Ser Marco Polo, Book II", "Marco Polo, tr. H. Yule (archive.org)", "THE SECRET OF ALCHEMY",
            ["The Emperor's Mint then is in this same City of Cambaluc, and the way it is wrought is such that you "
             "might say he hath the Secret of Alchemy in perfection, and you would be right!",
             "He makes them take of the bark of a certain tree, in fact of the Mulberry Tree"],
            ["he hath the Secret of Alchemy in perfection"]),
  visual="document: Marco Polo on Kublai Khan's paper money", search="Yuan dynasty banknote", reveal=True)

# ================================================================ 4 14th-16th CENTURY
CUR.update(P=CARAVAN, S=MALI, W=DESERT, L=GOLD, G=G_GOLD)
B("పద్నాలుగో శతాబ్దం. ఒక్క రాజు వల్ల, కైరోలో బంగారం ధరే పడిపోయింది!",
  "Padhnaalugo shathaabdham. Okka raaju valla, Cairolo bangaaram dhare padipoyindhi!", 4, [
    S("a West African king's royal parasol seen from far away above a crowd, gold glinting", "the king returns",
      "a huge silk parasol, gold staffs, mud-brick walls", "telephoto, 200 mm lens",
      Sx="the 14th-century Mali Empire: mud-brick mosques and royal compounds", L=GOLD),
], search="Mali Empire")
B("పశ్చిమ ఆఫ్రికాలోని మాలి సామ్రాజ్యం రాజు... మాన్సా మూసా. బంగారు గనుల దేశం.",
  "Pashchima Africa loni Mali saamraajyam raaju... Mansa Moosa. Bangaaru ganula dhesham.", 4, [
    S("a mud-brick mosque in West Africa at sunset with wooden beams sticking out", "Mali's wealth",
      "a market of gold dust and salt slabs in front", "wide shot, 28 mm lens",
      P="West African traders in indigo and white robes, at a distance",
      Sx="14th-century Mali: Sudano-Sahelian mud-brick architecture", L=GOLD),
], search="Djinguereber Mosque")
B("పదమూడు వందల ఇరవై నాలుగులో... మక్కా యాత్రకు బయలుదేరాడు.",
  "Padhamoodu vandhala iravai naalugulo... Makkaa yaathraku bayaludherraadu.", 4,
  scene={"type": "map", "map": {"pins": [{"lonlat": NIANI, "label": "మాలి", "at": 0.6},
                                         {"lonlat": CAIRO, "label": "కైరో", "at": 2.2},
                                         {"lonlat": MECCA, "label": "మక్కా", "at": 3.6}],
                                "routes": [{"from": NIANI, "to": CAIRO, "at": 1.2, "color": "#F5C542"},
                                           {"from": CAIRO, "to": MECCA, "at": 3.0, "color": "#F5C542"}],
                                "focus": [[-15.0, 5.0], [45.0, 36.0]]}},
  visual="map: Mansa Musa's 1324 route from Mali through Cairo to Mecca", search="Mansa Musa",
  callout="1324", callout_sub="మాలి నుంచి మక్కాకు")
B("ఎడారి దాటుతూ వేల మంది, ఒంటెల మీద బంగారం... ఒక నగరమే కదిలినట్టు.",
  "Edaari dhaatuthu vela mandhi, ontela meedha bangaaram... oka nagarame kadhilinattu.", 4, [
    S("a gigantic caravan of thousands of people and camels crossing Saharan dunes", "a moving city",
      "camels loaded with gold sacks, banners, dust, the sun low", "aerial wide shot, 24 mm lens",
      hero=True, v=("endless dunes glow under a low sun.",
                    "a gigantic caravan of people and gold-laden camels winds across them.",
                    "the camera rises to reveal it stretches to the horizon.",
                    "aerial tracking then crane up", "real sand, wind and walking camels",
                    "wind, camel bells, drums")),
], search="Sahara caravan")
CUR.update(P=CAIRENES, S=MALI, W=HAZE)
B("కైరోలో ప్రతి అధికారికీ... ఒక మోపు బంగారం బహుమతిగా ఇచ్చాడట.",
  "Cairo lo prathi adhikaarikee... oka mopu bangaaram bahumathigaa icchaadata.", 4, [
    S("servants handing heavy sacks of gold to astonished Mamluk officials at a palace gate", "gold for everyone",
      "Mamluk officials in turbans, sacks spilling gold dust", "medium shot, 35 mm lens", v=(
          "West African servants carry heavy sacks to a palace gate in Cairo.",
          "they hand them to officials; gold dust spills from the sacks.",
          "the officials look at each other in astonishment.",
          "slow dolly", "heavy sacks move heavily; gold dust falls", "murmurs, coins, a drum")),
], search="Cairo citadel")
B("కైరో సుల్తాన్‌ను కలవమంటే... 'నేను యాత్ర కోసమే వచ్చాను' అని ఆయన మొదట ఒప్పుకోలేదట.",
  "Cairo Sultaannu kalavamante... 'nenu yaathra kosame vacchaanu' ani aayana modhata oppukoledhata.", 4, [
    S("a Mamluk official bowing and pointing toward a hilltop citadel while a royal parasol stays still",
      "the polite refusal", "the citadel walls on the hill, servants waiting, camels resting",
      "wide shot, 28 mm lens", P="a Mamluk official in a turban and robe; West African courtiers; the king far "
      "away under a parasol, no face", L=GOLD),
])
B("అంత బంగారం మార్కెట్లో పడితే... దాని విలువే పడిపోయింది!",
  "Antha bangaaram maarketlO padithe... dhaani viluve padipoyindhi!", 4, [
    S("a Cairo money-changer's scale tipping wildly as gold piles up and its price board falls",
      "the crash", "heaps of gold dust, worried merchants, the scale breaking", "close-up, 50 mm lens",
      L=DRAMA, label="ధర పతనం", hero=True, v=(
          "a money-changer's scale holds a little gold.",
          "more and more gold pours onto it until the scale tips and crashes.",
          "the merchant stares at the worthless heap.",
          "slow push in", "real metal weight and falling gold", "metal crash, a low boom")),
], reveal=True)
B("అల్ ఉమరీ రాశాడు... పన్నెండేళ్ల తర్వాత కూడా ఆ ధర పూర్తిగా కోలుకోలేదని.",
  "Al Umari raasaadu... pannendellaa tharvaatha kooda aa dhara poorthigaa kolukoledhani.", 4, [
    S("a scholar writing in Arabic in a lamp-lit Cairo library, a sack of gold on the shelf", "the record",
      "a reed pen, ink, stacks of books, window to the minarets", "medium shot, 50 mm lens",
      P="a 14th-century Cairo scholar in a turban and robe, seen from the side", L=LAMP,
      avoid=AVOID + ", readable text"),
])
CUR.update(P=ENVOY, S=HAMPI, W=CLEAR, L=GOLD, G=G_EPIC)
B("పదిహేనో శతాబ్దం. మళ్లీ మన దక్షిణ భారతం... విజయనగరం!",
  "Padhihenoo shathaabdham. Malli mana dhakshina Bhaaratham... Vijayanagaram!", 4, [
    S("the Vijayanagara capital among granite boulder hills at sunrise, temple towers and bazaars", "the city",
      "boulders, a river, gopurams, broad stone streets", "aerial wide shot, 24 mm lens",
      P="crowds far away", hero=True, v=(
          "sunrise lights granite boulder hills.",
          "the camera glides over them and a vast walled city with temple towers appears.",
          "bazaar streets fill with people and elephants.",
          "slow aerial glide forward", "the city stays solid; people and smoke move",
          "temple bells, crowd, birds")),
], search="Vittala Temple Hampi")
B("పద్నాలుగు వందల నలభై మూడులో... పర్షియా రాయబారి అబ్దుర్ రజాక్ ఇక్కడికి వచ్చాడు.",
  "Padhnaalugu vandhala nalabhai moodulo... Parshiyaa raayabaari Abdur Razzaq ikkadiki vacchaadu.", 4, [
    S("a Persian envoy on horseback arriving at a great stone city gate, guards saluting", "the envoy arrives",
      "his retinue with gifts, the gate's carved pillars", "wide shot from behind, 28 mm lens", L=GOLD),
    PH("Vittala Temple Hampi", 2, "zoom_in"),
], search="Hampi")
B("ఆయన రాశాడు... ఇలాంటి నగరాన్ని కన్ను ఎప్పుడూ చూడలేదు! ఏడు కోటలు, ఒకదాని లోపల ఒకటి.",
  "Aayana raasaadu... ilaanti nagaraanni kannu eppudoo choodaledhu! Edu kotalu, okadhaani lopala okati.", 4,
  scene=DOC("Narrative of Abd-er-Razzak, 1443", "R. H. Major, India in the Fifteenth Century (Hakluyt, 1857)",
            "SEVEN CITADELS",
            ["The city of Bidjanagar is such that the pupil of the eye has never seen a place like it, and the "
             "ear of intelligence has never been informed that there existed anything to equal it in the world.",
             "It is built in such a manner that seven citadels and the same number of walls enclose each other."],
            ["the pupil of the eye has never seen a place like it"]),
  visual="document: Abdur Razzaq on Vijayanagara", search="Hampi", callout="1443",
  callout_sub="అబ్దుర్ రజాక్ సాక్ష్యం")
B("రాజభవనంలో... గుంటల్లాంటి గదుల్లో బంగారం ముద్దగా నిండి ఉందట!",
  "Raajabhavanamlo... guntallaanti gadhullo bangaaram muddhagaa nindi undhata!", 4, [
    S("stone cells like basins in a palace floor, filled with solid gold bullion", "gold in the floor",
      "torchlight on the gold, stone edges, guards' spears", "high angle, 28 mm lens", P=NOBODY,
      Sx=HAMPI + ", inside the royal palace", L=LAMP, G=G_GOLD, label="బంగారు గదులు", hero=True, v=(
          "torchlight moves across a dark stone floor.",
          "the light reveals basin-like cells filled with solid gold.",
          "the glow reflects up onto the stone walls.",
          "slow overhead crane", "the gold is solid and still; only light moves", "torch crackle, low choir")),
], reveal=True)
B("బజార్లో పనివాళ్లు కూడా... ముత్యాలు, రత్నాల ఉంగరాలు పెట్టుకునేవారట. అంత సంపన్నమైన నగరం అది!",
  "Bajaarlo panivaallu kooda... muthyaalu, rathnaala ungaraalu pettukunevaarata. Antha sampannamaina nagaram adhi!", 4, [
    S("bazaar artisans in a Vijayanagara street wearing pearl earrings and jewelled rings while they work",
      "even workers wore jewels", "a potter, a weaver and a blacksmith, pearls on their ears",
      "medium shot, 35 mm lens", P="15th-century Karnataka artisans in white dhotis with pearl earrings",
      L=GOLD),
    PH("Vittala Temple Hampi", 3, "pan_right"),
], search="Hampi bazaar")
CUR.update(P=BANKERS, S=AUGS, W="grey European sky", L=LAMP, G=G_GOLD)
B("పదహారో శతాబ్దం. జర్మనీలో ఒక వ్యాపారి... యాకోబ్ ఫుగ్గర్.",
  "Padhahaaro shathaabdham. Germany lo oka vyaapaari... Jakob Fugger.", 4, [
    S("a 16th-century counting house with ledgers, scales and stacks of gold florins", "the banker's desk",
      "quills, wax seals, an abacus, a window to Augsburg's roofs", "medium shot, 50 mm lens", v=(
          "candlelight falls on ledgers and stacks of gold coins.",
          "clerks count coins into rows and write in ledgers.",
          "a black-robed banker's hand seals a letter with red wax.",
          "slow dolly along the desk", "realistic coins and quills", "coins, scratching quills, clock")),
], search="Fuggerei Augsburg")
B("పదిహేను వందల పందొమ్మిదిలో... ఎవరు చక్రవర్తి కావాలో డబ్బే నిర్ణయించింది.",
  "Padhihenu vandhala pandhommidhilo... evaru chakravarthi kaavaalo dabbe nirnayinchindhi.", 4, [
    S("German prince-electors in fur robes around a table piled with gold and loan papers", "an election bought",
      "a crown on a cushion, letters with seals, gold", "wide shot, 28 mm lens",
      P="16th-century German princes in fur and velvet, faces in shadow", L=LAMP),
])
B("చార్లెస్ ఎన్నికకు అయిన అప్పు... ఎనిమిది లక్షల యాభై వేల ఫ్లోరిన్లకు పైనే.",
  "Charles ennikaku ayina appu... enimidhi lakshala yaabhai vela florinlaku paine.", 4,
  scene=DOC("Capital & Finance in the Age of the Renaissance", "R. Ehrenberg (1928), archive.org",
            "THE FUGGER PAID MOST",
            ["the total loan now rose to over 860,000 florins, of which the Fugger lent 543,000 florins, the "
             "Welser 143,000 florins, the Genoese and the Florentines together 165,000 florins."],
            ["of which the Fugger lent 543,000 florins"]),
  visual="document: Ehrenberg on the 1519 election loans", search="Jakob Fugger", callout="5,43,000",
  callout_sub="ఫుగ్గర్ ఒక్కడే ఇచ్చిన ఫ్లోరిన్లు")
B("అందులో సగానికి పైగా ఫుగ్గర్ ఒక్కడే ఇచ్చాడు. ఆ డబ్బు లేకపోతే చార్లెస్ చక్రవర్తి అయ్యేవాడు కాదు!",
  "Andhulo sagaaniki paigaa Fugger okkade icchaadu. Aa dabbu lekapothe Charles chakravarthi ayyevaadu kaadhu!", 4, [
    S("a crown being lowered onto a young emperor's head while a banker watches from the shadows",
      "the banker behind the throne", "a cathedral, candles, the banker's hand on a ledger", "medium shot, 50 mm",
      P="a young 16th-century emperor seen from behind; a banker in black in the shadows, no faces",
      Sx="a 16th-century German cathedral", L="candle light", label="కింగ్ మేకర్", hero=True, cf="still", v=(
          "bishops lower a crown in a candle-lit cathedral.",
          "the camera slides past them to a banker standing in the shadows.",
          "the banker closes his ledger quietly.",
          "slow lateral dolly", "candles flicker; people move slowly", "choir, a closing book")),
], reveal=True)

# ================================================================ 5 17th-19th CENTURY
CUR.update(P=TAVERNIER, S=MUGHAL, W=STILLAIR, L=GOLD, G=G_GOLD)
B("పదిహేడో శతాబ్దం. ఢిల్లీలో మొఘల్ చక్రవర్తి... షాజహాన్.",
  "Padhihedo shathaabdham. Dhillilo Moghal chakravarthi... Shaajahaan.", 5, [
    S("the white marble hall of private audience in the Red Fort with carved arches and gold", "the Mughal court",
      "pietra dura flowers, silk carpets, a jewelled throne under a canopy", "wide symmetric shot, 24 mm lens",
      P="Mughal courtiers in white jamas and turbans, at a distance"),
], search="Diwan-i-Khas Red Fort")
B("ఆయన నెమలి సింహాసనాన్ని... ఫ్రెంచ్ వజ్రాల వ్యాపారి తవెర్నియర్ కళ్లారా చూశాడు.",
  "Aayana nemali simhaasanaanni... French vajraala vyaapaari Tavernier kallaaraa choosaadu.", 5, [
    S("a jewelled throne with a peacock of gems on top, seen past a French traveller's shoulder", "the throne",
      "rubies, emeralds, pearls, a gold canopy on pillars", "over-the-shoulder shot, 35 mm lens", hero=True,
      cf="still", label="నెమలి సింహాసనం", v=(
          "a French traveller stands before a glittering throne.",
          "the camera moves past his shoulder toward the jewelled peacock on top.",
          "light sparkles across rubies and pearls.",
          "slow push in", "only light and camera move", "a soft sitar, a gasp")),
], search="Peacock Throne")
B("దాని మీద పెద్ద కెంపులే... దాదాపు నూట ఎనిమిది లెక్కపెట్టాడు!",
  "Dhaani meedha pedda kempule... dhaadhaapu noota enimidhi lekkapettaadu!", 5, [
    S("extreme close-up of large red cabochon rubies set in gold on a throne", "counting the rubies",
      "deep red stones, gold settings, pearls", "macro, 100 mm lens", P=NOBODY, L=LAMP, label="108",
      motion="pan_right"),
], reveal=True)
B("కానీ పదిహేడు వందల ముప్పై తొమ్మిదిలో... నాదిర్ షా దాన్ని ఎత్తుకెళ్లిపోయాడు.",
  "Kaani padhihedu vandhala muppai thommidhilo... Naadir Shaa dhaanni etthukellipoyaadu.", 5, [
    S("soldiers carrying the jewelled throne out of a marble palace on poles at night", "the throne taken",
      "torches, smoke, an empty platform left behind", "wide shot, 28 mm lens",
      P="18th-century Persian soldiers in tall caps, seen from behind", L="torchlight", G=G_MYST, v=(
          "torches light a marble hall at night.",
          "soldiers lift the jewelled throne on poles and carry it out.",
          "the empty platform remains in the smoke.",
          "static wide shot", "heavy throne moves heavily; smoke drifts", "footsteps, torches, a war drum")),
])
CUR.update(P=SETHS, S=MURSH, W=HAZE, L=GOLD, G=G_GOLD)
B("పద్దెనిమిదో శతాబ్దం. బెంగాల్ ముర్షిదాబాద్‌లో... జగత్ సేఠ్ కుటుంబం.",
  "Padhdhenimidho shathaabdham. Bengal Murshidaabaadlo... Jagath Seth kutumbam.", 5, [
    S("a banker's riverside mansion in Murshidabad at golden hour with boats unloading silver", "the bankers",
      "chests of rupees, clerks with ledgers, the river", "wide shot, 28 mm lens", v=(
          "a riverside mansion glows at golden hour.",
          "boats unload chests; clerks carry them inside.",
          "a ledger opens on a low desk, full of numbers.",
          "slow dolly in", "boats and people move naturally", "river, oars, coins")),
], search="Jagat Seth House Murshidabad")
B("పదిహేడు వందల ఇరవై రెండులో ఫతే చంద్‌కు 'జగత్ సేఠ్' అనే బిరుదు వచ్చింది.",
  "Padhihedu vandhala iravai rendulo Phathe Chandku 'Jagath Seth' ane birudhu vacchindhi.", 5, [
    S("a Mughal envoy handing a royal title scroll to a Jain banker in a white angarakha", "the title",
      "a red silk scroll, a seal, courtiers bowing", "medium shot, 50 mm lens", L=LAMP),
])
B("పుస్తకాల్లో వాళ్లను 'భారత రాత్‌షైల్డ్స్' అన్నారు. బ్యాంక్ ఆఫ్ ఇంగ్లాండ్‌తో పోల్చారు!",
  "Pusthakaallo vaallanu 'Bhaaratha Rothschilds' annaaru. Bank of England tho polchaaru!", 5,
  scene={"type": "split", "split": {"left": {"search": "Jagat Seth House Murshidabad", "label": "జగత్ సేఠ్"},
                                    "right": {"search": "Bank of England building", "label": "BANK OF ENGLAND"}}},
  visual="split: the Jagat Seth house and the Bank of England", search="Jagat Seth", reveal=True)
B("మొఘల్ సామ్రాజ్యంలోనే అత్యంత ధనిక కుటుంబం అని... ఆ కాలం రచయిత ఓర్మ్ రాశాడు.",
  "Moghal saamraajyamlone athyantha dhanika kutumbam ani... aa kaalam rachayitha Orme raasaadu.", 5, [
    S("an 18th-century English historian writing at a desk by candlelight, a map of Bengal pinned up",
      "the record", "quill, ink, papers", "medium shot, 50 mm lens",
      P="an 18th-century Englishman in a wig, seen from behind", Sx="an 18th-century study", L=LAMP,
      G=G_ARCH, avoid=AVOID + ", readable text"),
])
CUR.update(P=TYCOON, S=NY, W="grey sky, coal smoke", L="soft overcast light", G=G_ARCH)
B("పంతొమ్మిదో శతాబ్దం. అమెరికాలో ఓడలు, రైళ్లతో... కార్నీలియస్ వాండర్‌బిల్ట్.",
  "Panthommidho shathaabdham. America lo odalu, raillatho... Cornelius Vanderbilt.", 5, [
    S("a 19th-century steam locomotive thundering out of a New York station past a steamship harbour",
      "steam and money", "black smoke, iron wheels, crowds on the platform", "low wide shot, 24 mm lens", v=(
          "a busy 19th-century station platform under grey smoke.",
          "a black steam locomotive thunders out past the camera.",
          "steamships sound their horns in the harbour behind.",
          "low static wide then slight pan", "real steam and smoke, heavy train", "steam whistle, iron wheels")),
], search="Grand Central Depot 1871")
B("పద్దెనిమిది వందల డెబ్బై ఏడులో చనిపోయేసరికి... దాదాపు వంద మిలియన్ డాలర్ల ఆస్తి అని అంచనా!",
  "Padhdhenimidhi vandhala debbhai edulo chanipoyesariki... dhaadhaapu vandha million dollarla aasthi ani "
  "anchanaa!", 5, [
    S("a will and a ledger on a mahogany desk with stacks of railway bonds", "the fortune",
      "a fountain pen, wax seal, gas lamp", "top-down shot, 50 mm lens", P=NOBODY,
      Sx="a 19th-century New York study", L="gas lamp light", avoid=AVOID + ", readable text"),
])
B("చనిపోయే ముందు ఒక యూనివర్సిటీకి... ఒక మిలియన్ డాలర్లు ఇచ్చాడు. అదే వాండర్‌బిల్ట్ యూనివర్సిటీ.",
  "Chanipoye mundhu oka university ki... oka million dollarlu icchaadu. Adhe Vanderbilt University.", 5, [
    S("the first brick building of a new university in 1870s Nashville, students in frock coats", "the gift",
      "a bell tower, young trees, a dirt road", "wide shot, 28 mm lens",
      P="1870s students and professors at a distance", Sx="1870s Nashville, Tennessee", L=GOLD),
], search="Vanderbilt University Kirkland Hall")

# ================================================================ 6 20th-21st CENTURY + ENDING
CUR.update(P=OILMEN, S=OIL, W="dusty prairie wind", L=SUN, G=G_ARCH)
B("ఇరవయ్యో శతాబ్దం. స్టాండర్డ్ ఆయిల్ యజమాని... జాన్ డి రాక్‌ఫెల్లర్.",
  "Iravayyo shathaabdham. Standard Oil yajamaani... John D Rockefeller.", 6, [
    S("a field of wooden oil derricks gushing black oil at sunset", "the oil fortune",
      "barrels, mud, workers running", "wide shot, 24 mm lens", v=(
          "wooden oil derricks stand in a muddy field at sunset.",
          "one derrick gushes a black fountain of oil; workers run toward it.",
          "oil rains down over the barrels.",
          "slow push in", "real liquid oil physics", "gushing oil, shouts, wind")),
], search="oil derricks 1900")
B("పంతొమ్మిది వందల పదహారులో... ప్రపంచపు మొదటి బిలియనీర్ అని పత్రికలు రాశాయి.",
  "Panthommidhi vandhala padhahaarulo... prapanchapu modhati billionaire ani pathrikalu raasaayi.", 6, [
    S("a 1916 newspaper printing press spinning out front pages", "the headline",
      "ink rollers, paper flying, newsboys grabbing bundles", "medium shot, 35 mm lens", L=LAMP,
      label="1916", avoid=AVOID + ", readable text", v=(
          "a large printing press spins in a dim hall.",
          "newspapers fly off the rollers into stacks.",
          "a newsboy grabs a bundle and runs out.",
          "slow tracking shot", "real paper motion", "press clatter, a newsboy's shout")),
])
CUR.update(P=NIZAMLOOK, S=HYD, W=CLEAR, L=GOLD, G=G_GOLD)
B("కానీ అసలు ట్విస్ట్ ఇక్కడే... అదే శతాబ్దంలో ఇంకో పేరు!",
  "Kaani asalu twist ikkade... adhe shathaabdhamlo inko peru!", 6, [
    S("a 1937 magazine cover-like portrait frame left blank, lit by a single spotlight", "who is it?",
      "a dark studio, a frame, dust in the light", "medium shot, 50 mm lens", P=NOBODY,
      Sx="a dark 1930s studio", L="single spotlight", G=G_MYST, label="ఎవరు?", motion="zoom_in"),
])
B("పంతొమ్మిది వందల ముప్పై ఏడు, టైమ్ మ్యాగజైన్... 'ప్రపంచంలోనే అత్యంత ధనవంతుడు'.",
  "Panthommidhi vandhala muppai edu, TIME magazine... 'prapanchamlone athyantha dhanavanthudu'.", 6,
  scene=DOC("HYDERABAD: Silver Jubilee Durbar", "TIME, 22 February 1937 (time.com archive)",
            "RICHEST MAN IN THE WORLD",
            ["\"The Richest Man in the World,\" Lieut. General His Exalted Highness Sir Mir Osman Ali Khan",
             "India has no native state so rich, potent and extensive as Hyderabad which is about the size of "
             "the United Kingdom"],
            ["\"The Richest Man in the World,\""]),
  visual="document: TIME 1937 on the Nizam", search="Nizam of Hyderabad", callout="TIME 1937",
  callout_sub="ప్రపంచ కుబేరుడు")
B("ఆయనే... మన హైదరాబాద్ ఏడో నిజాం, మీర్ ఉస్మాన్ అలీ ఖాన్!",
  "Aayane... mana Hyderabad edo Nizaam, Meer Usmaan Ali Khaan!", 6, [
    S("a grand Hyderabad palace durbar hall with chandeliers, an elderly ruler in a black sherwani seen from "
      "behind on a simple seat", "the reveal", "crowds of courtiers, crystal chandeliers, gold carpets",
      "wide shot from behind, 24 mm lens", L="warm chandelier light", label="ఏడో నిజాం", hero=True, cf="still",
      v=("a vast durbar hall glitters under chandeliers.",
         "the camera glides down the aisle toward a simple seat where an elderly ruler sits, seen from behind.",
         "courtiers bow on both sides.",
         "slow forward glide", "chandeliers sway slightly; people move slowly", "shehnai, a drum roll")),
], search="Chowmahalla Palace", reveal=True)
B("టైమ్ రాసింది... ఆయన హైదరాబాద్ రాజ్యం దాదాపు బ్రిటన్ అంత పెద్దది!",
  "TIME raasindhi... aayana Hyderabad raajyam dhaadhaapu Britain antha peddhadhi!", 6, [
    S("an old map of the Deccan with the vast Hyderabad State outlined in gold beside an outline of Britain",
      "as big as Britain", "a brass compass, a magnifying glass, the gold outline glowing", "top-down shot, 50 mm",
      P=NOBODY, Sx="a 1930s map room in a Hyderabad palace", L=LAMP, avoid=AVOID + ", readable text"),
])
B("టైమ్ ప్రకారం... ఆయన రత్నాల విలువే దాదాపు నూట యాభై మిలియన్ డాలర్లు!",
  "TIME prakaaram... aayana rathnaala viluve dhaadhaapu noota yaabhai million dollarlu!", 6, [
    S("steel trunks opened in a palace vault, overflowing with diamonds, pearls and emeralds", "the jewels",
      "steel trunks, velvet trays, a guard's lantern", "high angle, 28 mm lens", P=NOBODY, L=LAMP, v=(
          "a guard's lantern lights rows of steel trunks in a vault.",
          "a trunk lid swings open revealing heaps of pearls, emeralds and diamonds.",
          "the lantern light sparkles across the gems.",
          "slow push in", "heavy lid moves heavily; gems still", "creak, sparkle chime, low drone")),
], search="Nizam jewels")
B("ఇంత ఉన్నా... ఆయన పైసా పైసా జాగ్రత్తగా ఖర్చు పెడతాడని పత్రికలు కథలు రాసేవి.",
  "Intha unnaa... aayana paisaa paisaa jaagratthagaa kharchu pedathaadani pathrikalu kathalu raasevi.", 6, [
    S("an elderly man's hands counting a few coins on a plain wooden table beside a simple cap", "careful with "
      "his pennies", "worn cuffs, a plain cup of tea, coins", "close-up, 85 mm lens",
      P="an elderly man's hands only, plain black sleeve", Sx="a plain room in a 1930s Hyderabad palace",
      L="window light", G=G_ARCH),
])
CUR.update(P=NOBODY, S=NOW, W=NIGHT, L="neon and screen light", G=G_MYST)
B("ఇరవై ఒకటో శతాబ్దం. ఫోర్బ్స్ రెండు వేల ఇరవై ఐదు లిస్ట్‌లో... ఎలాన్ మస్క్ నంబర్ వన్.",
  "Iravai okato shathaabdham. Forbes rendu vela iravai aidhu list lo... Elon Musk number one.", 6, [
    S("giant stock-market screens over a night city, a rocket launching far away", "the modern list",
      "green and red numbers, glass towers, a rocket trail", "wide shot, 24 mm lens",
      avoid=AVOID + ", any face, readable text", v=(
          "giant screens of stock numbers glow over a night city.",
          "far away on the horizon a rocket lifts off, its trail glowing.",
          "the numbers flicker green and red.",
          "slow push in", "real rocket exhaust far away; screens flicker", "city hum, distant rocket roar")),
], search="Forbes billionaires")
B("కానీ గుర్తుంచుకోండి... ఈ రోజు కుబేరుల సంపద, షేర్ల ధరతో రోజూ మారుతుంది.",
  "Kaani gurthunchukondi... ee roju kuberula sampadha, sharela dharatho rojoo maaruthundhi.", 6, [
    S("a stock-market chart line rising and crashing on a huge screen", "wealth changes daily",
      "numbers rolling, a red arrow then a green arrow", "close-up, 50 mm lens",
      avoid=AVOID + ", any face, readable text"),
])
CUR.update(P=NOBODY, S=VAULT, W=STILLAIR, L=DRAMA, G=G_GOLD)
B("ఇప్పుడు మొదటి ప్రశ్న... రెండు వేల ఏళ్లలో అసలు కుబేరుడు ఎవరు?",
  "Ippudu modhati prashna... rendu vela ellalo asalu kuberudu evaru?", 6, [
    S("the row of golden thrones from the opening, now each with a faint glowing silhouette", "the question again",
      "Roman, Indian, Arab, Mughal and modern thrones, light beams", "long tracking shot, 35 mm lens",
      P="glowing silhouettes, no faces", motion="pan_left"),
])
B("నిజం ఏంటంటే... వేర్వేరు కాలాల సంపదను పోల్చడానికి సరైన త్రాసు లేదు. ఏ అంకె చెప్పినా అది అంచనానే.",
  "Nijam entante... vervveru kaalaala sampadhanu polchadaaniki saraina thraasu ledhu. E anke cheppinaa adhi anchanaane.", 6, [
    S("an ancient bronze scale with a pile of coins from every age on both sides, never balancing",
      "no true scale", "Roman, Indian, Arab coins and a modern card, dust in the light", "close-up, 50 mm lens",
      L=LAMP, v=("an ancient bronze scale holds piles of coins from many ages.",
                 "the pans swing up and down and never come to rest.",
                 "a single coin slides off and rings on the floor.",
                 "slow orbit", "real scale physics", "a soft ring, low drone")),
])
B("కానీ ఈ లిస్ట్‌లో మన దేశం పేరు... మళ్లీ మళ్లీ వచ్చింది.",
  "Kaani ee list lo mana dhesham peru... malli malli vacchindhi.", 6,
  scene=CHECK("ఈ కథలో భారత్", [("గుప్తుల మగధ", True, 0.5), ("హర్షుడి దానం", True, 1.2), ("బల్హారా", True, 1.9),
                              ("రాజరాజ చోళుడు", True, 2.6), ("విజయనగరం", True, 3.3), ("షాజహాన్, జగత్ సేఠ్", True, 4.0),
                              ("హైదరాబాద్ నిజాం", True, 4.7)]),
  visual="checklist: the Indian names in two thousand years of wealth", search="India gold")
B("మూసా బంగారం ఒక దేశం ధరలను కుదిపింది. హర్షుడి దానం లక్షల మంది కడుపు నింపింది.",
  "Moosaa bangaaram oka dhesham dharalanu kudhipindhi. Harshudi dhaanam lakshala mandhi kadupu nimpindhi.", 6, [
    S("a split world: on one side gold flooding a market, on the other a river bank of people eating together",
      "two kinds of wealth", "gold dust in the air on the left, rice leaves and smiling families on the right",
      "wide shot, 24 mm lens", P="crowds far away, no faces", Sx=MALI + "; and " + PRAYAG, L=GOLD, G=G_EPIC),
])
B("మీ దృష్టిలో అసలు కుబేరుడు ఎవరు? బంగారం పంచిన మూసానా... అంతా దానం చేసిన హర్షుడా?",
  "Mee dhrushtilo asalu kuberudu evaru? Bangaaram panchina Moosaanaa... anthaa dhaanam chesina Harshudaa?", 6, [
    S("two scenes side by side in one frame: a gold caravan in the desert and a king giving at a river",
      "the choice", "gold sand on the left, the river confluence on the right, a dividing beam of light",
      "wide shot, 24 mm lens", P="figures far away, no faces", Sx=MALI + "; and " + PRAYAG, L=GOLD, G=G_EPIC),
])
B("కామెంట్‌లో చెప్పండి. ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Comment lo cheppandi. Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("a single gold coin standing on its edge on a dark table, slowly falling flat", "the closing image",
      "the coin's glint, a dark vault fading", "macro, 100 mm lens", hero=True, motion="zoom_out", v=(
          "a single gold coin stands on its edge on a dark table.",
          "it wobbles slowly and spins down.",
          "it falls flat with a ring as the light fades.",
          "macro static", "real coin physics", "a final ring, soft piano")),
])

P = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Augustus/Res_Gestae/3*.html"
MIT = "http://classics.mit.edu/Augustus/deeds.html"
TAC = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Tacitus/Annals/2C%2A.html"
PHIL = "https://archive.org/stream/philostratuseuna00phil/philostratuseuna00phil_djvu.txt"
PAUS1 = "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0160:book=1:chapter=19:section=6"
PAUS7 = "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0160:book=7:chapter=20:section=6"
WARW = "https://warwick.ac.uk/classics/staff/butcher/debasement_and_decline.pdf"
KATS = "https://econwpa.ub.uni-muenchen.de/econ-wp/eh/papers/0204/0204001.pdf"
CAMB = ("https://cambridge.org/core/services/aop-cambridge-core/content/view/FFE7EA46EAF83B789DA9E2BE25BD0096/"
        "9781316182314c6_p110-140_CBO.pdf/precious-metal-coinages-and-monetary-expansion-in-late-antiquity.pdf")
KHM = "https://www.khm.at/en/artworks/constantinus-ii-1059908-1"
LEGGE = "https://archive.org/stream/arecordbuddhist00legggoog/arecordbuddhist00legggoog_djvu.txt"
GUT_FX = "https://www.gutenberg.org/files/2124/2124-h/2124-h.htm"
PROC = "https://sourcebooks.fordham.edu/basis/procop-anec.asp"
PROC2 = "https://archive.org/download/thesecrethistory12916gut/12916.txt"
HS1 = "https://sourcebooks.web.fordham.edu/source/procop-deaed1.asp"
HS2 = "https://projects.mcah.columbia.edu/medieval-architecture/htm/or/ma_or_discuss_hs.htm"
BEAL = "https://archive.org/stream/siyukibuddhistre01hsua_0/siyukibuddhistre01hsua_0_djvu.txt"
JACK = "https://ibiblio.org/britishraj/Jackson2/chapter13.html"
EIN = "https://sourcebooks.fordham.edu/basis/einhard.asp"
EIN2 = "https://archive.org/download/lifeofcharlemagn001594mbp/lifeofcharlemagn001594mbp_djvu.txt"
ED1 = "https://archive.org/stream/historyofindiaas01elli/historyofindiaas01elli_djvu.txt"
YULE = "https://dsr.nii.ac.jp/toyobunko/III-2-F-b-2/V-1/page/0199.html.en"
II = "https://www.incredibleindia.gov.in/en/tamil-nadu/thanjavur/brihadeeswarar-temple"
SII = "https://archive.org/download/india.history.resource.107644/107644_djvu.txt"
DH = "https://www.deccanherald.com/features/hex-fears-doom-temple-gala-2479824"
PSE = "https://sourcebooks.fordham.edu/basis/psellus-chrono01.asp"
PSE2 = "https://archive.org/download/michael-psellus-chronographia/Michael_Psellus_Chronographia_djvu.txt"
NGA = ("https://www.nationalgeographic.com/history/history-magazine/article/"
       "angkor-wat-the-worlds-biggest-religious-complex-served-two-faiths")
LS = "https://www.livescience.com/23841-angkor-wat.html"
POLO = "https://archive.org/stream/bookofsermarcopo01polo_0/bookofsermarcopo01polo_0_djvu.txt"
POLO2 = "https://www.gutenberg.org/cache/epub/10636/pg10636.txt"
COL = "http://afe.easia.columbia.edu/mongols/history/history.htm"
NGM = "https://www.nationalgeographic.com/culture/article/mongols"
BU = "https://www.bu.edu/africa/outreach/teachingresources/history/ancient-to-medieval-history/k_o_mali"
UH = "https://www.digitalhistory.uh.edu/active_learning/explorations/1492/mansa_musa_visit.cfm"
MAJ = ("https://archive.org/download/in.ernet.dli.2015.11543/2015.11543.India-In-The-Fifteenth-Century-Being-A-"
       "Collection-Of-Narratives-Of-Voyages-To-India-1857_djvu.txt")
OPEN = "https://openthemagazine.com/essay/the-untold-history-of-hampi"
EHR1 = "https://archive.org/download/capitalandfinanc037633mbp/capitalandfinanc037633mbp_djvu.txt"
EHR2 = ("https://archive.org/download/in.ernet.dli.2015.101803/2015.101803.Capital-And-Finance-In-The-Age-Of-The-"
        "Renaissance_djvu.txt")
GHD = ("https://germanhistorydocs.org/from-the-reformations-to-the-thirty-years-war-1500-1648/"
       "jakob-fugger-the-rich-c-1518")
TAV = "https://archive.org/download/dli.ernet.381/381-Travels%20in%20India%20by%20Jean-baptiste%20Tavernier_djvu.txt"
DAM = "https://www.dailyartmagazine.com/the-peacock-throne-of-shah-jahan/"
OUP = "https://blog.oup.com/?p=22593"
LITTLE = "https://archive.org/download/dli.bengal.10689.12736/10689.12736_djvu.txt"
BANG = "https://en.banglapedia.org/index.php/Jagat_Sheth_Family"
VU = "https://www.vanderbilt.edu/about/history/"
AH = "https://www.americanheritage.com/commodore-left-two-sons?page=5"
NNI = "https://newnetherlandinstitute.org/content/cornelius-vanderbilt-1794-1877/"
LOC = "https://blogs.loc.gov/inside_adams/2020/01/rockefeller-billionaire/"
MONEY = "https://money.com/first-american-billionaire-dispute/"
TIME37 = "https://time.com/archive/6768179/hyderabad-silver-jubilee-durbar/"
TNM = "https://www.thenewsminute.com/telangana/why-are-jewels-hyderabads-last-nizam-locked-rbi-vault-delhi-60045"
FAU = "https://www.forbes.com.au/?p=134235"
OPB = "https://www.opb.org/article/2025/04/01/forbes-unveils-the-2025-billionaires-list-here-are-the-top-10/"


def idx(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


def C(claim, prefixes, status, sources, quote):
    return {"claim": claim, "beats": [idx(p) for p in prefixes], "status": status, "sources": sources,
            "quote": quote[:400]}


claims = [
    C("Al-Umari reports that Mansa Musa's 1324 visit flooded Cairo with gold and caused its price to fall, and "
      "that it had stayed low for about twelve years when he wrote.",
      ["ఒక రాజు పంచిన", "ఇవి కట్టుకథలు", "పదమూడు వందల ఇరవై", "కైరోలో ప్రతి", "అంత బంగారం", "అల్ ఉమరీ"], "fact", [BU, UH],
      "They exchanged gold until they depressed its value in Egypt and caused its price to fall. ... from that "
      "time its value fell and it cheapened in price and has remained cheap till now. ... This has been the state "
      "of affairs for about twelve years until this day (al-Umari, via Boston University)"),
    C("Al-Umari: Mansa Musa gave every court emir and royal office-holder a load of gold.",
      ["కైరోలో ప్రతి"], "fact", [BU, UH],
      "He left no court emir nor holder of a royal office without the gift of a load of gold. (al-Umari)"),
    C("Al-Umari: Mansa Musa at first refused to go up to the Citadel to meet the sultan, saying he came only "
      "for the Pilgrimage.", ["కైరో సుల్తాన్‌ను"], "fact", [BU, UH],
      "I tried to persuade him to go up to the Citadel to meet the sultan, but he refused persistently saying: "
      "'I came for the Pilgrimage and nothing else.' (al-Umari)"),
    C("Augustus says in the Res Gestae that he gave 170 million sesterces from his own patrimony to the military "
      "treasury.", ["అందులో ఒక లెక్క", "నూట డెబ్బై", "ఇరవై ఏళ్లకు"], "fact", [P, MIT],
      "I contributed one hundred and seventy million sesterces out of my own patrimony to the military treasury "
      "(Res Gestae 17, LacusCurtius)"),
    C("Augustus added Egypt to Roman rule and kept it under his control; senators could not enter it without his "
      "permission.", ["ఈజిప్ట్‌ను రోమ్‌లో", "సెనేటర్లు"], "fact", [TAC, MIT],
      "Augustus ... by prohibiting all senators or Roman knights of the higher rank from entering the country "
      "without permission, kept Egypt isolated (Tacitus, Annals 2.59); I added Egypt to the rule of the Roman "
      "people. (Res Gestae 27)"),
    C("Philostratus tells that Herodes Atticus' father found a vast treasure in his house (told as a story).",
      ["కథ ప్రకారం... ఆయన తండ్రికి", "కథ ప్రకారం ఆయన"], "legend", [PHIL],
      "His son Atticus, however, the father of Herodes ... she revealed to him a prodigious treasure in one of "
      "the houses which he had acquired near the theatre. ... 'O Emperor, I have found a treasure in my own "
      "house.' (Philostratus, Lives of the Sophists)"),
    C("Herodes Atticus built the white-marble Panathenaic stadium in Athens, finished within four years.",
      ["రెండో శతాబ్దం", "ఆ డబ్బుతో ఏథెన్స్‌లో"], "fact", [PHIL, PAUS1],
      "In accordance with this promise he completed within four years the stadium on the other side of the "
      "Ilissus (Philostratus); This was built by Herodes, an Athenian (Pausanias 1.19.6)"),
    C("Herodes built the Odeon in Athens in memory of his dead wife Regilla, roofed with cedar.",
      ["చనిపోయిన భార్య"], "fact", [PHIL, PAUS7],
      "Herodes also dedicated to the Athenians the theatre in memory of Regilla, and he made its roof of cedar "
      "wood (Philostratus); built by Herodes, an Athenian, in memory of his dead wife (Pausanias 7.20.6)"),
    C("In the third-century crisis Roman silver coins were debased until a radiate of Claudius II (268-270) was "
      "almost pure copper; the army's pay needs drove it.",
      ["మూడో శతాబ్దం... ఇక్కడ", "సైన్యానికి జీతాలు", "ఒకప్పుడు స్వచ్ఛమైన", "అందుకే మూడో"], "fact", [WARW, KATS],
      "a denarius of the early first century AD was made of pure silver, whereas a radiate or antoninianus of "
      "Claudius II (AD 268-270) is almost pure copper. (K. Butcher, Warwick)"),
    C("Constantine's gold solidus was struck at 72 to the Roman pound.", ["నాలుగో శతాబ్దం", "ఒక రోమన్ పౌండ్"],
      "fact", [CAMB, KHM],
      "The basis of the late Roman monetary system was a gold denomination struck at 72 to the pound. ... the "
      "solidus was first issued at Trier c.310 (Cambridge University Press); der 1/72 eines romischen Pfundes "
      "wiegt (KHM Vienna)"),
    C("Faxian (in India c. 399-414, the Gupta age) found Magadha's people rich and prosperous, with houses giving "
      "charity and medicines, and a king who fined rather than executed.",
      ["ఐదో శతాబ్దం", "చైనా నుంచి ఫాహియాన్", "మగధ ప్రజలు", "అక్కడ ఉచితంగా", "అనాథలు", "ఇంకా ఆశ్చర్యం"], "fact",
      [LEGGE, GUT_FX],
      "The inhabitants are rich and prosperous ... establish in the cities houses for dispensing charity and "
      "medicines. ... The king governs without decapitation or (other) corporal punishments. Criminals are "
      "simply fined (Faxian, tr. Legge)"),
    C("Procopius' Secret History says Anastasius left a full treasury of gold and Justinian spent all of it.",
      ["ముందు చక్రవర్తి అనస్టేషియస్", "రహస్య చరిత్రలో"], "fact", [PROC, PROC2],
      "during Anastasius's rule of more than twenty-seven years ... accumulate 3,200 gold centenaries; and of "
      "all these nothing at all was left, for it had been squandered by this man (Fordham)"),
    C("Justinian's Hagia Sophia was built 532-537 and dedicated in 537.",
      ["ఆ ఖర్చుతో కట్టిన", "ఐదు వందల ముప్పై"], "fact", [HS1, HS2],
      "Built between 532 and 537 to replace an earlier, 5th century church destroyed in the fires of the Nika "
      "Rebellion of 532. (Columbia University); dedicated in 537 (Fordham)"),
    C("Xuanzang records that Harsha (Siladitya) gave away the accumulated wealth of five years in one day at "
      "Prayag, even his jewels and diadem.",
      ["ఇంకో రాజు", "ఏడో శతాబ్దం", "చైనా యాత్రికుడు హ్యుయెన్", "ప్రయాగలో", "ఐదేళ్లు కూడబెట్టిన", "చివరికి తన"],
      "fact", [BEAL, JACK],
      "Siladitya-raja ... distributes here in one day the accumulated wealth of five years. ... he next gives "
      "away his head diadem and his jewelled necklaces. (Xuanzang, tr. Beal)"),
    C("Einhard: Harun ('Aaron, King of the Persians') ruled almost all the East except India and sent "
      "Charlemagne the only elephant he had.", ["ఎనిమిదో శతాబ్దం", "చార్లెమాన్ జీవిత", "చార్లెమాన్ ఒక ఏనుగు"],
      "fact", [EIN, EIN2],
      "Aaron, King of the Persians, who ruled over almost the whole of the East, India excepted ... Charles had "
      "asked him for an elephant, and he sent the only one that he had. (Einhard)"),
    C("Sulaiman (851 AD) lists four great kings of the world: the Caliph, the emperor of China, the king of the "
      "Greeks/Romans, and the Balhara, the most eminent prince of India.",
      ["తొమ్మిదో శతాబ్దం", "ప్రపంచంలో నలుగురు", "నాలుగో పేరు"], "fact", [ED1, YULE],
      "the people of India and China agree that there are four great or principal kings in the world ... The "
      "Balhara is the most eminent of the princes of India (Elliot & Dowson I)"),
    C("Which dynasty the Balhara was is disputed (older scholars proposed Ballabhi; his capital is called "
      "Mankir).", ["అయితే ఈ బల్హారా"], "disputed", [ED1, YULE],
      "The name of Balhara Lassen considers to be a corruption of Ballabhi-raja (Yule, Cathay); E&D: the "
      "identification with Ballabhi ... except from M. Reinaud, who considered the term to represent Malwa Rai"),
    C("Rajaraja Chola I's Brihadisvara temple at Thanjavur was completed around 1010, in his 25th regnal year "
      "(so his reign began in the late 10th century).", ["పదో శతాబ్దం చివర్లో", "తన పాలన ఇరవై"], "fact",
      [II, SII, DH],
      "built around 1010 AD (Incredible India, Govt. of India); completed ... in the 25th year of his reign "
      "(1010 AD) (Deccan Herald)"),
    C("Rajaraja's inscription orders the gifts of himself, his elder sister and his queens to be engraved on the "
      "temple, listing gold vessels and jewels by weight.", ["ఆ గుడి గోడల", "బంగారు పళ్లేలు"], "fact", [SII, II],
      "issued orders, that the gifts made by himself, those made by his elder sister (viz. Kundavaiyar), those "
      "made by his wives ... should be engraved on the stone walls of the temple. ... one dish of gold ... "
      "weighing nine hundred and ninety-five kalanju and a half (SII II, OCR cleaned)"),
    C("Psellos says Basil II's treasury reached 200,000 talents, including wealth taken from defeated enemies.",
      ["పదకొండో శతాబ్దం", "ఆయన పాలన చివరికి", "ఓడిన శత్రువుల"], "fact", [PSE, PSE2],
      "the sum accumulated in the imperial treasury reached the grand total of 200,000 talents ... he carried "
      "off to his treasure-chambers ... all the money of those who rebelled against him (Psellus)"),
    C("Angkor Wat was built under the Khmer king Suryavarman II in the 12th century as a temple of Vishnu and "
      "is one of the largest religious monuments ever built.", ["పన్నెండో శతాబ్దం", "ఆయన కట్టించింది", "ప్రపంచంలోనే అతిపెద్ద"],
      "fact", [NGA, LS],
      "Construction of Angkor Wat began in the first half of the 12th century by the Khmer king Suryavarman II "
      "... originally called Vrah Visnuloka ('sacred dwelling of Vishnu') (National Geographic); one of the "
      "largest religious monuments ever constructed (Live Science)"),
    C("The Mongol Empire was the largest contiguous land empire in history.", ["మంగోలుల సామ్రాజ్యం"], "fact",
      [COL, NGM], "the Mongols carved out the largest contiguous land empire in world history (Columbia University)"),
    C("Marco Polo describes Kublai Khan's paper money made from mulberry bark, saying he has the Secret of "
      "Alchemy.", ["పదమూడో శతాబ్దం", "మార్కో పోలో", "కాగితం డబ్బు"], "fact", [POLO, POLO2],
      "you might say he hath the Secret of Alchemy in perfection, and you would be right! For he makes his "
      "money after this fashion. He makes them take of the bark of a certain tree, in fact of the Mulberry "
      "Tree (Marco Polo, tr. Yule)"),
    C("Abdur Razzaq (1443) wrote that the eye had never seen a city like Vijayanagara, with seven citadels, that "
      "the palace had cells filled with bullion, and that even bazaar artisans wore pearls and jewelled rings.",
      ["పదిహేనో శతాబ్దం", "పద్నాలుగు వందల నలభై", "ఆయన రాశాడు... ఇలాంటి", "రాజభవనంలో", "బజార్లో"], "fact", [MAJ, OPEN],
      "In the king's palace are several cells, like basins, filled with bullion, forming one mass. All the "
      "inhabitants ... down to the artizans of the bazaar, wear pearls, or rings adorned with precious stones "
      "(Major 1857)"),
    C("Charles V's 1519 election cost loans of over 850,000 florins, of which Jakob Fugger's firm lent 543,000; "
      "without the Fugger cash the electors would not have chosen him.",
      ["పదహారో శతాబ్దం", "పదిహేను వందల పందొమ్మిది", "చార్లెస్ ఎన్నికకు", "అందులో సగానికి"], "fact", [EHR1, EHR2, GHD],
      "the total loan now rose to over 860,000 florins, of which the Fugger lent 543,000 florins ... The German "
      "Electoral princes would never have chosen Charles had not the Fugger helped his cause (Ehrenberg)"),
    C("Tavernier, who saw Shah Jahan's Peacock Throne, counted about 108 large rubies on it; Nadir Shah carried "
      "the throne away from Delhi in 1739.", ["పదిహేడో శతాబ్దం", "ఆయన నెమలి", "దాని మీద పెద్ద", "కానీ పదిహేడు వందల"],
      "fact", [TAV, OUP, DAM],
      "I counted the large balass rubies on the great throne, and there are about 108 (Tavernier, tr. Ball); "
      "among the prizes he carried away was the fabled Peacock Throne (Oxford University Press, 1739)"),
    C("Fateh Chand received the hereditary title Jagat Seth in 1722; the house was called the Rothschilds of "
      "India, compared with the Bank of England, and Orme called it the wealthiest in the Mughal Empire.",
      ["పద్దెనిమిదో శతాబ్దం", "పదిహేడు వందల ఇరవై", "పుస్తకాల్లో", "మొఘల్ సామ్రాజ్యంలోనే"], "fact", [LITTLE, BANG],
      "Here once lived the Jagat Seths - the Rothschilds of India ... vied in capital with the Bank of England "
      "... Fateh Chand ... got the title of Jagat Seth as a hereditary distinction in 1722. (J. H. Little)"),
    C("Cornelius Vanderbilt died in 1877 leaving an estimated $100 million, the largest US fortune then; he gave "
      "$1 million to found Vanderbilt University.", ["పంతొమ్మిదో శతాబ్దం", "పద్దెనిమిది వందల డెబ్బై", "చనిపోయే ముందు"],
      "fact", [VU, AH, NNI],
      "The $1 million that he gave to endow and build the university (Vanderbilt University); America's greatest "
      "fortune up to that time, some $100,000,000 (American Heritage)"),
    C("Newspapers in 1916 announced John D. Rockefeller of Standard Oil as the world's first billionaire.",
      ["ఇరవయ్యో శతాబ్దం", "పంతొమ్మిది వందల పదహారు"], "fact", [LOC, MONEY],
      "newspaper headlines from 1916 announced he was the world's first billionaire (Library of Congress)"),
    C("TIME (22 Feb 1937) called the Nizam of Hyderabad, Mir Osman Ali Khan, 'The Richest Man in the World', put "
      "his jewels at about $150 million, and noted press stories of his care with money.",
      ["ఈ లిస్ట్‌లో ఒకరు", "పంతొమ్మిది వందల ముప్పై", "ఆయనే... మన", "టైమ్ రాసింది", "టైమ్ ప్రకారం", "ఇంత ఉన్నా"], "fact", [TIME37, TNM],
      "\"The Richest Man in the World,\" Lieut. General His Exalted Highness Sir Mir Osman Ali Khan ... his jewels "
      "have an estimated value of $150,000,000 ... chatter about how careful His Exalted Highness is with his "
      "pennies (TIME, 1937)"),
    C("On Forbes' 2025 World's Billionaires list Elon Musk was number one (net worths as of 7 March 2025).",
      ["ఇరవై ఒకటో శతాబ్దం"], "fact", [FAU, OPB],
      "Elon Musk remains number one on the Billionaires List. ... NET WORTHS ARE AS OF MARCH 7, 2025 1. Elon Musk "
      "(Forbes)"),
]

board = {
    "topic": "The richest person of every century, 1st century AD to now",
    "angle": "21 centuries of wealth told through eyewitnesses and historians' records: Augustus' own accounts, "
             "Harsha giving everything away, Sulaiman's four great kings, Rajaraja's temple gifts, Mansa Musa "
             "crashing Cairo's gold, Abdur Razzaq's Vijayanagara, the Fugger buying an election, the Peacock "
             "Throne, the Jagat Seths, and TIME's 1937 'Richest Man in the World': Hyderabad's Nizam",
    "category": "richest",
    "title": "2000 ఏళ్లలో అసలు కుబేరుడు ఎవరు? | The Richest Person of Every Century",
    "thumbnail_text": "అసలు కుబేరుడు ఎవరు?",
    "thumbnail_visual": "a mountain of gold coins from every age in a dark vault, a shadowy crowned silhouette sitting "
                        "on top with a faint glow, a red arrow pointing at the silhouette, the Charminar faintly "
                        "visible in the mist behind, eerie suspicious mood",
    "thumbnail_variants": [
        {"text": "బంగారం ధరే పడిపోయింది!",
         "visual": "a medieval market drowning in a waterfall of gold, a merchant's scale breaking, red circle on "
                   "the broken scale"},
        {"text": "ప్రపంచ కుబేరుడు మన నిజాం?",
         "visual": "steel trunks overflowing with diamonds and pearls in a Hyderabad palace vault, a dark "
                   "silhouette in a cap behind, a yellow '1937' tag"},
    ],
    "description": [
        "రెండు వేల ఏళ్లు, ఇరవై ఒక్క శతాబ్దాలు: ప్రతి శతాబ్దంలో అసలు కుబేరుడు ఎవరు? రోమ్ చక్రవర్తి అగస్టస్ సొంత లెక్కల నుంచి, "
        "ఐదేళ్ల సంపదను ఒక్క రోజులో దానం చేసిన హర్షుడు, కైరోలో బంగారం ధరనే పడగొట్టిన మాన్సా మూసా, విజయనగరం బంగారు "
        "గదుల వరకు... ఆ కాలం సాక్షులు రాసిన సాక్ష్యాలతో.",
        "అరబ్ వ్యాపారి సులేమాన్ చెప్పిన ప్రపంచంలోని నలుగురు గొప్ప రాజులు, రాజరాజ చోళుడి కానుకలు, నెమలి సింహాసనం, "
        "జగత్ సేఠ్‌లు, టైమ్ మ్యాగజైన్ పంతొమ్మిది వందల ముప్పై ఏడులో 'ప్రపంచ కుబేరుడు' అన్న మన హైదరాబాద్ ఏడో నిజాం వరకు "
        "పూర్తి కథ. పాత కాలం సంపదను కచ్చితంగా లెక్కపెట్టలేం: అందుకే అంచనాలను అంచనాలుగానే చెప్పాం.",
        "Who was the richest person of every century from the 1st century AD to today? This Telugu documentary "
        "follows the evidence, not modern guesswork: Augustus' Res Gestae, Philostratus on Herodes Atticus, the "
        "third-century coin collapse, Faxian and Xuanzang on Gupta and Harsha's India, Einhard on Harun al-Rashid, "
        "Sulaiman's four great kings (851), Rajaraja Chola's inscriptions, Psellos on Basil II, Angkor Wat, Marco "
        "Polo on Kublai Khan's paper money, al-Umari on Mansa Musa in Cairo (1324), Abdur Razzaq in Vijayanagara "
        "(1443), Ehrenberg on Jakob Fugger, Tavernier on the Peacock Throne, the Jagat Seths, Vanderbilt, "
        "Rockefeller, TIME's 1937 'Richest Man in the World' (the Nizam of Hyderabad) and Forbes' 2025 list. "
        "Strongest sources: Res Gestae (LacusCurtius, University of Chicago); al-Umari (Boston University); "
        "Beal's Si-yu-ki (archive.org); Elliot & Dowson vol. 1 (archive.org); TIME, 22 Feb 1937.",
    ],
    "tags": ["richest person in history", "richest person of every century", "Mansa Musa", "Nizam of Hyderabad",
             "Mir Osman Ali Khan", "richest man in the world", "Harsha", "Vijayanagara", "Jagat Seth",
             "Peacock Throne", "Augustus", "Jakob Fugger", "Telugu history", "Telugu documentary", "Telugu facts"],
    "chapters": ["అసలు కుబేరుడు?", "రోమ్ సంపద", "దానం, ఏనుగు, బల్హారా", "చోళులు నుంచి ఖాన్ వరకు",
                 "బంగారం పతనం", "సింహాసనాలు, బ్యాంకర్లు", "మన నిజాం, నేటి కుబేరులు"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("Res Gestae Divi Augusti (LacusCurtius, University of Chicago)", P),
        ("The Deeds of the Divine Augustus (MIT Classics)", MIT),
        ("Philostratus, Lives of the Sophists (Loeb 1922, archive.org)", PHIL),
        ("K. Butcher, Debasement and the decline of Rome (University of Warwick)", WARW),
        ("Faxian, A Record of Buddhistic Kingdoms, tr. Legge (archive.org)", LEGGE),
        ("Procopius, Secret History (Fordham Medieval Sourcebook)", PROC),
        ("Xuanzang, Si-yu-ki, tr. Beal (archive.org)", BEAL),
        ("Einhard, Life of Charlemagne (Fordham Medieval Sourcebook)", EIN),
        ("Elliot & Dowson, History of India as told by its own historians, vol. 1 (archive.org)", ED1),
        ("South Indian Inscriptions vol. II (archive.org)", SII),
        ("Michael Psellus, Chronographia (Fordham Medieval Sourcebook)", PSE),
        ("Angkor Wat (National Geographic)", NGA),
        ("Marco Polo, tr. Yule (archive.org)", POLO),
        ("Al-Umari on Mansa Musa's visit to Cairo (Boston University)", BU),
        ("R. H. Major, India in the Fifteenth Century (archive.org)", MAJ),
        ("R. Ehrenberg, Capital & Finance in the Age of the Renaissance (archive.org)", EHR1),
        ("Tavernier, Travels in India, tr. Ball (archive.org)", TAV),
        ("Nadir Shah captures the Peacock Throne (Oxford University Press blog)", OUP),
        ("J. H. Little, The House of Jagatseth (archive.org)", LITTLE),
        ("History of Vanderbilt University (vanderbilt.edu)", VU),
        ("Rockefeller, the first billionaire (Library of Congress)", LOC),
        ("HYDERABAD: Silver Jubilee Durbar (TIME, 22 Feb 1937)", TIME37),
        ("Forbes World's Billionaires 2025 (Forbes Australia)", FAU),
    ]],
    "music_mood": "mystery",
    "characters": {},
    "comment": "మీ దృష్టిలో రెండు వేల ఏళ్లలో అసలు కుబేరుడు ఎవరు? బంగారం పంచిన మాన్సా మూసానా, అంతా దానం చేసిన హర్షుడా, "
               "మన నిజామా?",
    "clip_board": "richest",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# ---------------------------------------------------------------- owner 2026-12-16: 25-32 clips, 6-8 hero
_all = [sh for b in beats for sh in b.get("shots", []) if sh.get("clip")]
_hero = [sh for sh in _all if sh.get("hero")]
_keep_hero = [_hero[round(i * (len(_hero) - 1) / 7)] for i in range(8)] if len(_hero) > 8 else _hero
for sh in _hero:
    if sh not in _keep_hero:
        del sh["hero"]
_photo = [sh for sh in _all if sh.get("clip_from") == "photo" and not sh.get("hero")]   # always kept
_rest = [sh for sh in _all if not sh.get("hero") and sh not in _photo]
_n = min(30 - len(_keep_hero) - len(_photo), len(_rest))
_keep = {id(sh) for sh in _keep_hero + _photo} | {id(_rest[round(i * (len(_rest) - 1) / (_n - 1))]) for i in range(_n)}
for sh in _all:
    if id(sh) not in _keep:
        del sh["clip"]          # stays a detailed AI still
        sh.pop("clip_from", None)
        sh.pop("hero", None)

# shorts: four self-contained mini-stories, 35-50 s each
h = idx("ఏడో శతాబ్దం")
m = idx("పద్నాలుగో శతాబ్దం")
v = idx("పదిహేనో శతాబ్దం")
n = idx("కానీ అసలు ట్విస్ట్")
board["shorts"] = [
    {"from": h, "to": h + 6, "title": "సంపదంతా ఒక్క రోజులో దానం చేసిన రాజు! | Harsha's five-yearly gift"},
    {"from": m, "to": m + 7, "title": "ఈ రాజు వల్ల బంగారం ధరే పడిపోయింది! | Mansa Musa in Cairo"},
    {"from": v, "to": v + 5, "title": "బంగారంతో నిండిన గదులు... విజయనగరం! | Vijayanagara's gold"},
    {"from": n, "to": n + 5, "title": "ప్రపంచ కుబేరుడు మన హైదరాబాద్ నిజాం! | TIME 1937"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "richest.json"
out.parent.mkdir(parents=True, exist_ok=True)
if "nizam" in json.dumps(board, ensure_ascii=False).lower() or "నిజాం" in json.dumps(board, ensure_ascii=False):
    raise SystemExit("This old builder still has content the owner removed; edit the queue JSON instead.")
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words (~{words / 1.56 / 60:.1f} min), {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
