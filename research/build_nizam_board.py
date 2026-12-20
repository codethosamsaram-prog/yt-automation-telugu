"""Builds boards/queue/nizam.json: Nizam Mir Osman Ali Khan of Hyderabad, TIME's 1937 'Richest Man in the World'.

Queued script (queue writer, 2026-12-20). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "nizam").
    python3.13 research/build_nizam_board.py [queue_order]

ANGLE: the richest man in the world rode a 26-year-old Rolls-Royce, and a diamond twice the size of today's Kohinoor
is said to have lain on his desk as a paperweight. TIME's 1937 cover story (its own numbers, told as estimates), the
thrift stories (and TIME's own verdict that they were exaggerated), the Jacob diamond in the shoe (told as the story
it is), the 1995 purchase of the 173 jewels, the 1908 flood and the reservoir he asked to be named after him,
Osmania University, Operation Polo and the London bank money moved three days after his cease-fire broadcast, the
2019 London judgment, the "5,000 kg of gold" myth that RTI replies busted (425 kg, invested in gold bonds), and his
death in 1967. WHY NOW: ThePrint (17 Nov 2026) reports the jewels will move from RBI vaults into the first gallery of
the new Yuge Yugeen Bharat museum (told as a report, "అంటుంది").
No AI likeness of the Nizam or any real person: he appears in AI scenes only from behind, as hands or a silhouette;
his real face only in archive photos.

PROOF FIRST, every source opened in the writing session (2026-12-20):
- TIME, "HYDERABAD: Silver Jubilee Durbar", 22 Feb 1937, all 5 pages (content.time.com, article 770599): "The
  Richest Man in the World", size of the UK, 15,000,000 subjects (about 90% Hindu), $5,000 daily income, jewels
  $150,000,000, $250,000,000 in gold bars, capital $1,400,000,000, Golconda mines "exhausted long ago", the 6-cent
  ice-cream story and the cut-down clothes ("In Sunday supplements he is said..."), "as tight & loose with his money
  as the poorer John D. Rockefellers", the cash present custom, the pared-down Durbar budget, one elephant, the $500
  fenders on a 26-year-old Rolls-Royce run but 300 miles, no ornament, prostrated in prayer at the Great Mosque, the
  $100,000,000 war gift to Britain, "Faithful Ally", gifts to Tagore's academy and Quetta victims, the power station
  and radio sets, $1,000,000 in Jubilee gifts.
- PIB (Ministry of Culture), 18 Feb 2019, release 1565100: 173 jewels, bought by the Government of India in 1995 for
  Rs 218 crore, the two trusts of 1951-52, Hong Kong Bank vaults, RBI vaults, Jacob diamond 184.75 carats "almost
  double the size of Kohinoor Diamond (in the present shape)", shows in 2001, 2007, 2019.
- Lok Sabha answers (Parliament Digital Library, eparlib.nic.in, read on archive.org): USQ 863 of 28.07.2000 (the
  Supreme Court's view that the public should see the jewels; RBI vaults, Mumbai); USQ 630 of 22.10.2008 (MEA: on 20
  Sept 1948 GBP 1,007,940 moved to the Pakistan High Commissioner's account "without the consent of the Nizam's
  Government"; GBP 31,966,253 in Jan 2008); USQ 574 of 20.04.2001; written answer 2504 of 06.12.1991 (Mir Barkat
  Ali Khan succeeded him on 24.2.1967); 22.04.2008 zero-hour mention ("police action").
- High Court of England and Wales, [2019] EWHC 2551 (Ch), 2 Oct 2019 (caselaw.nationalarchives.gov.uk): Operation
  Polo 13-18 Sept 1948, "Four and a half days", the Nizam's 17 Sept broadcast ("I have ordered a cease fire to my
  troops"), the 20 Sept 1948 transfer, and "Nizam VII was beneficially entitled to the Fund".
- Lawrence, Modern Hyderabad (Deccan), 1914 (archive.org modernhyderabadd00lawjuoft): the 1908 flood, Visvesvaraya's
  two reservoirs, the Nizam laying the foundation stone: "be called hereafter by my name", drinking water.
- Osmania University (osmania.ac.in, origin and history): Firman of 26 April 1917, Urdu as the medium.
- The Hindu, S. Nanisetti, "The truth about the Nizam and his gold" (11 Nov 2018): RTI replies, PMO has no record of
  a 5,000 kg gift; 4.25 lakh grams (425 kg) in the National Defence Gold Scheme at 6.5%; The Hindu of 11 Dec 1965:
  valued at about Rs 50 lakh. Second sites: Factly, DFRAC.
- ThePrint (17 Nov 2026, Yuge Yugeen Bharat gallery; "is said to have used as a paperweight"), Business Standard/PTI
  (2019 show), The News Minute (24 Feb 2017 life and legacy), The Business Standard (Dhaka, 2021), The Quint and
  LiveHistoryIndia (the Jacob sale, the Calcutta case, the shoe), The Irish Times (2 Oct 2019), Wisconsin library
  digital collections (Golconda = market, not a mine), LiveHistoryIndia (Musi flood, the two reservoirs).
- Not reachable or not used: Britannica (blocked), the Royal Collection and seapower.navy.gov.au (403/timeouts),
  indianculture.gov.in (pages render no text); Wikipedia used only as a lead. The archive and footage pickers hung
  from this session, so real-photo and footage shots carry queries only (no `pick`); enhance.py tops them up.
Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 11

# ---------------------------------------------------------------- shared look
STREET = ("a wide street of 1930s Hyderabad: Indo-Saracenic arches, the Charminar's four minarets in the distance, "
          "whitewashed shops with wooden balconies, Rumi-cap crowds, tram-free stone road")
PALACE = ("a plain 1930s Hyderabad palace study: high ceilings, faded green walls, a big teak desk piled with files "
          "tied in red tape, an old ceiling fan, wooden shutters")
DARBAR = ("a grand Hyderabad durbar hall of the 1930s: chandeliers, white columns, red carpets, rows of nobles in "
          "black sherwanis and Rumi caps")
VAULTR = ("a dim stone treasury vault: iron safes, wooden chests, gold bars stacked on shelves, velvet trays of "
          "diamonds, emeralds and pearls")
GARAGE = ("a 1930s railway workshop in Hyderabad: steel lathes, a black vintage Rolls-Royce on blocks, mechanics in "
          "khaki, sparks")
COURT = ("an 1890s Calcutta courtroom: tall arched windows, punkah fans, a British judge's bench, lawyers in black "
         "gowns, a velvet box on the table")
RIVER = ("the Musi river in Hyderabad in 1908: the old stone bridge, the city wall, low houses and banyan trees "
         "along the banks")
LAKE = ("a huge reservoir outside Hyderabad: a long granite masonry dam with arched sluices, calm blue water, "
        "rocky Deccan hills")
UNIV = ("the Osmania University Arts College in Hyderabad: a grand grey granite building with Ajanta-style arches "
        "and a tall central dome, wide lawns")
LONDON = ("a 1940s London bank hall: marble counters, brass grilles, tall windows, clerks with ledgers, grey "
          "drizzly light outside")
MUSEUM = ("a dark modern museum gallery: one glass case lit from above, black walls, a velvet stand")
DECCAN = ("the rocky Deccan plateau around Hyderabad: granite boulders, dry scrub, a dusty road")

NOBODY = "no people visible"
CROWD = ("Hyderabadi crowds of the 1930s: men in sherwanis, kurtas and Rumi caps, women in saris and burqas, "
         "children on shoulders, seen at a distance")
NIZAM_BACK = ("an elderly Hyderabadi ruler seen ONLY from behind or as hands: a plain grey sherwani, a worn "
              "Rumi cap, thin shoulders; never his face")
OFFICIALS = ("Hyderabad State officials of the 1930s in black sherwanis and Rumi caps, seen from behind or in "
             "profile at a distance")
SOLDIERS = ("Indian Army soldiers of 1948 in khaki uniforms and steel helmets, seen from behind at a distance, "
            "no weapons raised, no violence")

DRY = "dry clear Deccan air"
HAZE = "warm dusty haze"
RAIN = "heavy monsoon rain, swollen brown water"
INDOOR = "still indoor air, dust in the light"
DRIZZLE = "grey London drizzle"

SUN = "golden late-afternoon sunlight, long shadows"
LAMP = "warm lamp light, deep shadows"
WINDOW = "soft daylight from tall windows"
SPOT = "a single hard spotlight from above, black surroundings"
STORM = "dark storm light, flashes of lightning"

G_ROYAL = "rich gold and deep emerald, black shadows, cinematic historical documentary look"
G_SEPIA = "warm sepia and amber, soft film grain, archival documentary look"
G_COOL = "cool steel blue with warm highlights, crisp documentary look"
G_DARK = "moody teal shadows with gold highlights, crushed blacks, mystery documentary look"

AVOID = ("English text, readable signs, the face of any real person, a portrait of the Nizam, modern cars or phones, "
         "plastic, cartoon style, gore, weapons pointed at people")

CUR = dict(P=NOBODY, S=STREET, W=DRY, L=SUN, G=G_SEPIA)


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=AVOID,
      motion="zoom_in", label="", te="", v=None, hero=False, frm=None, cue=""):
    if len(moment) < 10:
        moment = f"the moment of {moment}"
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": avoid}, "motion": motion}
    if label:
        s["label"] = label
        if te:
            s["label_te"] = te
    if cue:
        s["cue"] = cue
    if v:
        t0, t1, t2, cam, physics, sound = v
        s["clip"] = {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}
        s["clip_from"] = frm or "text"
        if hero:
            s["hero"] = True
    return s


def P(q, motion="zoom_in", cue=""):
    """A real archive photo shot (no label, rule 5)."""
    s = {"search": q, "motion": motion}
    if cue:
        s["cue"] = cue
    return s


def F(q, search, motion="zoom_in", cue=""):
    """A real free-licensed video clip (ytauto/footage.py); `search` is the photo fallback. No label (real media)."""
    s = {"footage": q, "search": search, "motion": motion}
    if cue:
        s["cue"] = cue
    return s


beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Mir Osman Ali Khan Nizam Hyderabad",
      tag=None, callout="", sub=""):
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
        if sub:
            b["callout_sub"] = sub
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


TIME_SRC = "TIME, 'HYDERABAD: Silver Jubilee Durbar', 22 Feb 1937"
HYD, KINGKOTI, GOLCONDA = [78.4867, 17.385], [78.4824, 17.3937], [78.4011, 17.3834]
OSMANSAGAR, HIMAYATSAGAR = [78.2997, 17.3747], [78.3572, 17.3136]
DELHI, MUMBAI, CALCUTTA = [77.2195, 28.6117], [72.8361, 18.9322], [88.3639, 22.5726]
LONDON_LL, HONGKONG = [-0.0886, 51.5133], [114.1694, 22.3193]
MYSORE = [76.6394, 12.2958]

# ================================================================ 0 HOOK
CUR.update(P=CROWD, S=STREET, W=HAZE, L=SUN, G=G_SEPIA)
B("ఫిబ్రవరి నైన్టీన్ థర్టీ సెవెన్. హైదరాబాద్ వీధుల్లో ఒక పాత రోల్స్ రాయిస్ నెమ్మదిగా కదులుతోంది.",
  "February nineteen thirty seven. Hyderabad veedhullo oka paatha Rolls Royce nemmadhigaa kadhuluthondhi.", 0, [
    S("an old black 1911 Rolls-Royce with a gilt dome built on top like a throne, rolling slowly down a crowded "
      "Hyderabad street", "the parade car passing as crowds kneel at the roadside in prayer",
      "streamlined fenders, the gilt dome glinting, a lone figure inside seen only from behind, dust in the sunbeams",
      "low wide tracking shot from the roadside, 28 mm lens", label="HYDERABAD, 1937", hero=True, v=(
          "a black vintage Rolls-Royce with a golden dome on top rolls slowly into frame down a dusty street.",
          "crowds on both sides kneel and bow; the gilt dome catches the sun.",
          "the car passes the camera; dust drifts; the Charminar minarets stand in the haze behind.",
          "slow tracking shot alongside the car at wheel height",
          "realistic slow car movement, people kneeling still, drifting dust",
          "a low engine hum, murmured prayers, distant drums")),
    F("charminar hyderabad", "Charminar Hyderabad", cue="రోల్స్"),
], tag="rolls")
B("అందులో కూర్చున్న మనిషిని, అమెరికా టైమ్ పత్రిక ప్రపంచంలోనే అత్యంత ధనవంతుడు అంది.",
  "Andhulo koorchunna manishini, America Time pathrika prapanchamlone athyantha dhanavanthudu andhi.", 0,
  scene=DOC("HYDERABAD: Silver Jubilee Durbar", TIME_SRC, "THE RICHEST MAN IN THE WORLD",
            ["India has no native state so rich, potent and extensive as Hyderabad which is about the size of the "
             "United Kingdom and there last week the Royal Family of the Asafia Dynasty celebrated the Silver "
             "Jubilee of \"The Richest Man in the World,\" Lieut. General His Exalted Highness Sir Mir Osman Ali "
             "Khan, the Nizam of Hyderabad & Berar."],
            "\"The Richest Man in the World,\""),
  callout="TIME", sub="22 ఫిబ్రవరి 1937", tag="time_cover")
B("ఆయనే హైదరాబాద్ ఏడో నిజాం... మీర్ ఉస్మాన్ అలీ ఖాన్.",
  "Aayane Hyderabad edo Nizam... Mir Osman Ali Khan.", 0, [
    P("Mir Osman Ali Khan Nizam of Hyderabad portrait"),
    P("Chowmahalla Palace Hyderabad", motion="pan_left"),
], tag="time_cover")
B("కానీ అదే పత్రిక ఇంకో విషయం రాసింది. ఆ కారు వయసు ఇరవై ఆరేళ్లు.",
  "Kaani adhe pathrika inko vishayam raasindhi. Aa kaaru vayasu iravai aarellu.", 0, [
    S("close-up of the worn chrome radiator and old headlamps of a 1911 Rolls-Royce", "age showing on the car",
      "scratched paint, a patched leather seat, a brass horn, an old number plate blurred",
      "macro close-up, 85 mm lens", P=NOBODY, label="26 YEARS OLD", te="ఇరవై ఆరేళ్ల కారు"),
], tag="rolls")
B("ఆరు సెంట్ల ఐస్‌క్రీమ్‌కు కూడా ఆయన డబ్బులివ్వనన్నారని ఒక కథ ఉంది.",
  "Aaru centla icecreamku kooda aayana dabbulivvanannaarani oka katha undhi.", 0, [
    S("a 1930s ice-cream vendor's brass cart on a Hyderabad street, one small cup of ice cream held out",
      "a vendor waiting to be paid", "a brass bell, a hand-painted cart, a tiny paper cup, coins on the counter",
      "medium shot, 50 mm lens", P="a street vendor in a white kurta and cap, in his 40s, puzzled look",
      G=G_SEPIA, label="6 CENTS", te="ఆరు సెంట్లు"),
], tag="icecream")
B("ఇంకా షాకింగ్ విషయం ఏంటో తెలుసా? ఆయన టేబుల్ మీద ఒక వజ్రం ఉండేది.",
  "Inka shocking vishayam ento thelusaa? Aayana table meedha oka vajram undedhi.", 0, [
    S("a huge colourless diamond the size of a lemon lying on a pile of old government files on a teak desk",
      "the diamond holding down papers by an open window", "red tape, an inkwell, a pen, the diamond's sparkle",
      "slow overhead close-up, 50 mm lens", Sx=PALACE, L=WINDOW, G=G_ROYAL),
    P("Jacob Diamond", cue="వజ్రం"),
], tag="paperweight")
B("ఇప్పటి కోహినూర్ కంటే దాదాపు రెండింతలు పెద్దది. దాన్ని పేపర్‌వెయిట్‌గా వాడారని చెబుతారు!",
  "Ippati Kohinoor kante dhaadhaapu rendinthalu peddhadhi. Dhaanni paperweightgaa vaadaarani chebuthaaru!", 0, [
    S("a giant brilliant-cut diamond resting on loose papers on a desk while a breeze from the window lifts the "
      "pages around it", "the papers flutter but the diamond holds them down",
      "rainbow sparkles on the desk, a brass lamp, an old fountain pen, dust in the window light",
      "slow push in at desk height, 85 mm lens", Sx=PALACE, L=WINDOW, G=G_ROYAL, label="PAPERWEIGHT",
      te="కాగితాల బరువు", hero=True, frm="still", v=(
          "a huge diamond lies on a stack of papers on an old teak desk; window light falls on it.",
          "a breeze lifts the pages around it; the diamond holds them down and throws rainbow sparks.",
          "the camera stops close on the diamond; one spark flashes; the pages settle.",
          "slow push in at desk height",
          "realistic paper flutter in a breeze, the diamond does not move",
          "a soft breeze, paper rustle, a faint crystal shimmer")),
], reveal=True, tag=["paperweight", "jacob_size"])
B("ప్రపంచ కుబేరుడు అని పేరున్న మనిషి, ఒక పిసినారిలా ఎందుకు బతికాడు?",
  "Prapancha kuberudu ani perunna manishi, oka pisinaarilaa endhuku bathikaadu?", 0, [
    S("a lonely silhouette of an elderly man in a Rumi cap at a tall palace window looking down at a busy street",
      "the richest man alone", "a plain sherwani, an empty room, a single chair", "wide from behind, 35 mm lens",
      P=NIZAM_BACK, Sx=PALACE, L=SUN, G=G_SEPIA),
])
B("ఆ కోట్ల సంపద, ఆ నగలు, ఆ బంగారం... చివరికి ఎక్కడికి వెళ్లాయి?",
  "Aa kotla sampadha, aa nagalu, aa bangaaram... chivariki ekkadiki vellaayi?", 0, [
    S("an open empty iron treasury safe in a dark vault, a single gold coin left on the shelf",
      "the empty safe", "dust, cobwebs, a rusted key in the lock", "slow push in, 35 mm lens", Sx=VAULTR,
      L=LAMP, G=G_DARK),
    P("Nizam jewellery collection", cue="సంపద"),
])
B("ఈ రెండు ప్రశ్నలకు జవాబులు, పాత పత్రికల్లో, పార్లమెంట్ రికార్డుల్లో, కోర్టు తీర్పుల్లో దొరికాయి.",
  "Ee rendu prashnalaku javaabulu, paatha pathrikallo, Parliament recordullo, court theerpullo dhorikaayi.", 0, [
    S("stacks of old yellowed magazines, parliament record books and a thick court judgment on a library table",
      "the evidence laid out", "a reading lamp, a magnifying glass, ribbon bookmarks, no readable text",
      "top-down, 35 mm lens", P=NOBODY, Sx="a quiet old library reading room", W=INDOOR, L=LAMP, G=G_SEPIA),
])
B("గత నెలే ఒక వార్త వచ్చింది. ఆ నగలు మళ్లీ బయటకు రాబోతున్నాయి.",
  "Gatha nelane oka vaartha vachchindhi. Aa nagalu malli bayataku raabothunnaayi.", 0,
  scene=SPLIT("Reserve Bank of India Mumbai", "RBI VAULT", "National Museum New Delhi", "MUSEUM"), tag="news2026")
B("దిల్లీలో కడుతున్న యుగే యుగీన్ భారత్ మ్యూజియంలో పెడతారని, ద ప్రింట్ రిపోర్ట్ అంటుంది.",
  "Dhillilo kaduthunna Yuge Yugeen Bharat museumlo pedathaarani, The Print report antundhi.", 0, [
    S("an empty lit glass display case waiting in a new dark museum gallery", "the empty case waiting",
      "a velvet stand, a small brass plate without text, polished black floor", "slow dolly in, 35 mm lens",
      Sx=MUSEUM, L=SPOT, G=G_DARK, label="2027"),
    P("Nizam jewels exhibition National Museum"),
], tag="news2026")
B("ఒక రాజు, ఒక వజ్రం, ఒక పాత కారు. ఈ కథ మొదలైంది ఇరవయ్యో శతాబ్దం మొదట్లో.",
  "Oka raaju, oka vajram, oka paatha kaaru. Ee katha modhalaindhi iravayyo shathaabdham modhatlo.", 0, [
    F("hyderabad old city", "Hyderabad old city street"),
    P("Hyderabad 1930s street"),
])

# ================================================================ 1 TIME'S NUMBERS
CUR.update(P=OFFICIALS, S=DARBAR, W=INDOOR, L=LAMP, G=G_ROYAL)
B("నైన్టీన్ ఎలెవెన్‌లో, తండ్రి చనిపోయాక, ఇరవై ఐదేళ్ల ఉస్మాన్ అలీ ఖాన్ గద్దెనెక్కారు.",
  "Nineteen elevenlo, thandri chanipoyaaka, iravai aidhella Osman Ali Khan gaddhenekkaaru.", 1, [
    S("a coronation durbar in a Hyderabad palace hall, nobles bowing toward an empty gilded throne",
      "the new ruler about to take the throne", "chandeliers, a red carpet, silver trays of gifts, incense smoke",
      "wide symmetrical shot from the back of the hall, 24 mm lens", label="1911"),
    P("Chowmahalla Palace durbar hall", cue="గద్దెనెక్కారు"),
], tag="accession")
B("నైన్టీన్ థర్టీ సెవెన్ నాటికి, ఆయన పాలనకు సరిగ్గా ఇరవై ఐదేళ్లు.",
  "Nineteen thirty seven naatiki, aayana paalanaku sarigga iravai aidhellu.", 1, [
    S("Hyderabad's old city lit with strings of electric bulbs for the Silver Jubilee at dusk", "jubilee night",
      "bulbs along arches, flags, crowds below, the Charminar glowing", "high wide shot, 24 mm lens", P=CROWD,
      Sx=STREET, W=HAZE, L="blue dusk with warm bulb light", G=G_SEPIA),
    P("Charminar Hyderabad night"),
], tag="accession")
B("ఆ సిల్వర్ జూబ్లీ వేడుకల మీదే టైమ్ పత్రిక కవర్ స్టోరీ రాసింది.",
  "Aa silver jubilee vedukala meedhe Time pathrika cover story raasindhi.", 1, [
    S("a 1937 American news magazine lying open on a café table in New York, a photo of a Hyderabad parade inside",
      "the story reaching America", "coffee cup, folded newspaper, a typewriter in the background, no readable text",
      "top-down close-up, 50 mm lens", P=NOBODY, Sx="a 1930s New York café table", L=WINDOW, G=G_COOL),
], tag="time_cover")
B("అప్పట్లో నిజాం పాలించిన హైదరాబాద్ రాజ్యం, దాదాపు బ్రిటన్ దేశమంత పెద్దది.",
  "Appatlo Nizam paalinchina Hyderabad raajyam, dhaadhaapu Britain dheshamantha peddhadhi.", 1,
  scene=MAP([(HYD, "హైదరాబాద్", 0.4), (GOLCONDA, "గోల్కొండ", 1.4), (MUMBAI, "బొంబాయి", 2.2),
             (CALCUTTA, "కలకత్తా", 2.8)], [[72.0, 12.0], [89.0, 24.0]]),
  tag="size")
B("అందులో కోటిన్నర మంది ప్రజలు. వాళ్లలో దాదాపు తొంభై శాతం హిందువులు.",
  "Andhulo kotinnara mandhi prajalu. Vaallalo dhaadhaapu thombhai shaatham Hinduvulu.", 1, [
    F("india village farmer", "Deccan village farmers"),
    S("a busy 1930s Deccan village market: farmers with bullock carts, women with brass pots, a small temple "
      "gopuram behind", "market day", "cotton bales, red chillies drying, a banyan tree",
      "wide establishing shot, 28 mm lens", P="Telugu farmers in dhotis and turbans, women in cotton saris",
      Sx=DECCAN, W=HAZE, L=SUN, G=G_SEPIA, label="15 MILLION", te="కోటిన్నర మంది", cue="తొంభై"),
], tag="size")
B("ఇప్పుడు ఆ అమెరికా పత్రిక వేసిన లెక్క, ఒక్కొక్కటిగా వినండి.",
  "Ippudu aa America pathrika vesina lekka, okkokkatigaa vinandi.", 1, [
    S("an old brass abacus and a ledger with columns of numbers under a lamp", "the count beginning",
      "ink, a blotter, stacks of silver rupee coins", "close-up, 85 mm lens", P=NOBODY, Sx=PALACE),
])
B("ఆయన మొత్తం ఆస్తి... వన్ పాయింట్ ఫోర్ బిలియన్ డాలర్లు.",
  "Aayana mottham aasthi... one point four billion dollarlu.", 1, [
    S("endless stacks of gold bars on shelves in a deep treasury vault, lit by a lantern", "the wealth revealed",
      "gold bars, coin sacks, velvet jewel trays, iron doors", "slow crane down, 24 mm lens", P=NOBODY, Sx=VAULTR,
      L=LAMP, G=G_ROYAL, label="$1.4 BILLION", frm="still", v=(
          "a lantern beam slides across stacked gold bars in a dark vault.",
          "the camera cranes down past shelf after shelf of gold bars and coin sacks.",
          "the beam rests on a velvet tray of diamonds; the gold glows.",
          "slow crane down and push in",
          "realistic lantern light, still objects, floating dust",
          "a heavy iron door echo, a low drone")),
], reveal=True, tag="time_money")
B("నగల విలువే వన్ ఫిఫ్టీ మిలియన్ డాలర్లు అని అంచనా.",
  "Nagala viluve one fifty million dollarlu ani anchanaa.", 1, [
    S("velvet trays of emerald necklaces, ruby turban ornaments and pearl strings on a dark table",
      "the jewels counted", "a jeweller's loupe, tweezers, a ledger", "high-angle close-up, 50 mm lens",
      P=NOBODY, Sx=VAULTR, L=LAMP),
    P("Nizam jewellery emerald necklace", cue="అంచనా"),
], tag="time_money")
B("దీనికి తోడు, టూ ఫిఫ్టీ మిలియన్ డాలర్ల బంగారు కడ్డీలు దాచారని ఆ పత్రిక రాసింది.",
  "Dheeniki thodu, two fifty million dollarla bangaaru kaddeelu dhaachaarani aa pathrika raasindhi.", 1, [
    S("rows of gold bars stacked in wooden crates in a guarded underground room", "gold hidden away",
      "crates stencilled without text, iron bands, a guard's lantern on the floor", "low angle, 35 mm lens",
      P=NOBODY, Sx=VAULTR, L=LAMP),
], tag="time_money")
B("రోజువారీ ఆదాయం, దాదాపు ఫైవ్ థౌజండ్ డాలర్లు. కళ్లు తిరిగే లెక్క.",
  "Rojuvaari aadhaayam, dhaadhaapu five thousand dollarlu. Kallu thirige lekka.", 1, [
    S("a clerk's hand counting crisp banknotes and silver coins into a cash box", "a day's income counted",
      "Hyderabadi rupee notes without readable text, coins, a brass lamp", "close-up, 85 mm lens",
      P="a clerk's hands in a black sherwani sleeve", Sx=PALACE, label="$5,000 A DAY", te="రోజుకు ఆదాయం"),
], tag="time_money")
B("టైమ్ పత్రిక లెక్కలు ఇవి. కానీ ఎవరూ లెక్కపెట్టి చూడలేదు, అన్నీ అంచనాలే.",
  "Time pathrika lekkalu ivi. Kaani evaroo lekkapetti choodaledhu, annee anchanaale.", 1,
  scene=CHECK("TIME, 1937: ESTIMATES", [("ఆస్తి: $1.4 బిలియన్", True, 0.6), ("నగలు: $150 మిలియన్", True, 1.6),
                                         ("బంగారం: $250 మిలియన్", True, 2.6), ("రోజుకు: $5,000", True, 3.6)]),
  callout="అంచనాలు", sub="TIME, 1937", tag="time_money")
B("మరి ఇంత డబ్బు ఎక్కడిది? గోల్కొండ వజ్రాల గనుల నుంచే అని చాలామంది నమ్మకం.",
  "Mari intha dabbu ekkadidhi? Golconda vajraala ganula nunche ani chaalaamandhi nammakam.", 1, [
    F("golconda fort", "Golconda Fort Hyderabad"),
    S("diamond miners of old digging in a red-earth pit near a river, baskets of gravel", "the legend of the mines",
      "sieves, gravel heaps, one glinting stone in a palm", "wide shot, 35 mm lens",
      P="Deccan labourers in loincloths and turbans, seen at a distance", Sx=DECCAN, W=HAZE, L=SUN, G=G_SEPIA,
      cue="గనుల"),
], tag="golconda")
B("పాత ఇంగ్లీష్ కవితల్లో అయితే, గోల్కొండ గనుల నుంచి వజ్రాలు ఆగకుండా ప్రవహిస్తాయి.",
  "Paatha English kavithallo aithe, Golconda ganula nunchi vajraalu aagakundaa pravahisthaayi.", 1, [
    S("a dreamlike river of sparkling diamonds pouring out of a rocky hillside cave under moonlight",
      "the poets' dream of Golconda", "glittering stones, mist, a crumbling fort wall above",
      "wide painterly shot, 35 mm lens", P=NOBODY, Sx=DECCAN, W="night mist", L="silver moonlight",
      G=G_ROYAL, label="GOLCONDA"),
], tag="golconda")
B("కానీ కథ అడ్డం తిరిగింది. ఆ గనులు ఎప్పుడో ఖాళీ అయిపోయాయని టైమ్ పత్రికే రాసింది.",
  "Kaani katha addam thirigindhi. Aa ganulu eppudo khaali aipoyaayani Time pathrike raasindhi.", 1, [
    S("an abandoned dry diamond pit overgrown with thorn scrub under a harsh sky", "the mines exhausted",
      "broken baskets, cracked earth, a lone crow", "wide shot, 24 mm lens", P=NOBODY, Sx=DECCAN, W=DRY,
      L=SUN, G=G_SEPIA, label="EXHAUSTED", te="ఖాళీ గనులు"),
], reveal=True, tag="golconda")
B("గోల్కొండ అసలు గని కాదు. వజ్రాలు సానబెట్టి అమ్మే పెద్ద మార్కెట్.",
  "Golconda asalu gani kaadhu. Vajraalu saanabetti amme peddha market.", 1,
  scene=SPLIT("Golconda Fort", "GOLCONDA", "diamond cutting polishing", "CUTTING MARKET"), tag="golconda")
B("మొఘలుల కాలం నుంచి ఈ వంశం తరతరాలుగా పోగుచేసిన ఖజానా అది.",
  "Moghalula kaalam nunchi ee vamsham tharatharaalugaa poguchesina khajaanaa adhi.", 1, [
    P("Qutb Shahi Tombs Hyderabad", motion="pan_right"),
    P("Nizam of Hyderabad coins"),
], tag="dynasty")
B("ఇంత డబ్బున్న మనిషి ఎలా బతికాడో తెలిస్తే... నోరెళ్లబెడతారు.",
  "Intha dabbunna manishi elaa bathikaado thelisthe... norellabedathaaru.", 1, [
    S("a pair of old patched leather slippers beside a plain wooden cot in a bare room", "a simple life",
      "a tin cup, a folded worn sherwani, a cheap cigarette tin", "low close-up, 50 mm lens", P=NOBODY,
      Sx=PALACE, L=WINDOW),
])

# ================================================================ 2 THE THRIFT STORIES
CUR.update(P=CROWD, S=STREET, W=HAZE, L=SUN, G=G_SEPIA)
B("జూబ్లీ కోసం విదేశీ రిపోర్టర్లు హైదరాబాద్ వచ్చి, ముందే స్టోరీలు రాయాలని చూశారు.",
  "Jubilee kosam videshee reporterlu Hyderabad vachchi, mundhe storylu raayaalani choosaaru.", 2, [
    S("foreign press correspondents of the 1930s with notebooks and box cameras waiting at a palace gate",
      "reporters waiting", "trilby hats, cameras on straps, a guard in a Rumi cap", "medium wide, 35 mm lens",
      P="European reporters in 1930s suits, seen from behind", Sx=STREET),
], tag="budget")
B("కానీ నిజాం ఆ వేడుకల బడ్జెట్‌ను రోజురోజుకూ కత్తిరిస్తూనే పోయారు.",
  "Kaani Nizam aa vedukala budgetnu rojurojukoo kaththiristhoone poyaaru.", 2, [
    S("a hand striking out lines in a budget ledger with a fountain pen", "the budget cut again",
      "red ink lines, an inkwell, a pile of bills", "top-down close-up, 85 mm lens", P=NIZAM_BACK, Sx=PALACE,
      W=INDOOR, L=LAMP, label="BUDGET CUT", te="ఖర్చు కోత"),
], tag="budget")
B("అలంకరణల మీద డబ్బు వృథా చేయొద్దని, ప్రజలకు కూడా ఆయన ఆదేశం ఇచ్చారు.",
  "Alankaranala meedha dabbu vrudhaa cheyoddhani, prajalaku kooda aayana aadhesham ichchaaru.", 2, [
    S("a plain old Hyderabad street with hardly any decorations, one shopkeeper hesitantly hanging a single string "
      "of bulbs", "a jubilee without decorations", "bare arches, a ladder, a few paper flags",
      "medium wide, 35 mm lens", P="a Hyderabadi shopkeeper in a kurta and Rumi cap, seen from behind"),
], tag="budget")
B("వేరే రాజులు ఏనుగుల గుంపుతో ఊరేగుతారు. నిజాంకు ఒక్క ఏనుగు చాలు.",
  "Vere raajulu enugula gumputho ooregutharu. Nizamku okka enugu chaalu.", 2, [
    S("one decorated elephant with a silver howdah standing alone in a wide palace courtyard", "a single elephant",
      "painted trunk, a velvet cloth, a mahout, empty space around", "wide shot, 24 mm lens",
      P="a mahout in a white dhoti and turban", Sx="a Hyderabad palace courtyard with arches", v=(
          "a single decorated elephant with a silver howdah walks slowly into an empty palace courtyard.",
          "it stops alone in the middle; its ears flap; the mahout taps its head.",
          "the camera pulls back to show how empty the huge courtyard is.",
          "slow pull back, high angle",
          "realistic elephant gait, dust kicked up, cloth swaying",
          "heavy footsteps, a bell on the elephant, birds")),
], tag="elephant")
B("తర్వాత, ఆ ఒక్క ఏనుగు కూడా అసలు అవసరమా అని ఆలోచించారని టైమ్ అంటుంది.",
  "Tharvaatha, aa okka enugu kooda asalu avasaramaa ani aalochinchaarani Time antundhi.", 2, [
    P("Hyderabad elephant procession 1930s"),
], tag="elephant")
B("అప్పుడు హైదరాబాద్ రైల్వే వర్క్‌షాప్‌కు, ఒక అర్జెంట్ ఆర్డర్ వెళ్లింది.",
  "Appudu Hyderabad railway workshopku, oka urgent order vellindhi.", 2, [
    S("mechanics in a railway workshop gathered around an old black Rolls-Royce on blocks", "the order arrives",
      "a telegram in a foreman's hand, tools, sparks from a grinder", "medium wide, 35 mm lens",
      P="Indian railway mechanics in khaki shorts and caps", Sx=GARAGE, W=INDOOR, L=WINDOW),
    P("Hyderabad State Railway", cue="వర్క్‌షాప్‌కు"),
], tag="rolls")
B("పాత రోల్స్ రాయిస్‌కు కొత్త హంగులు చేయాలి. కానీ ఫైవ్ హండ్రెడ్ డాలర్లు దాటకూడదు!",
  "Paatha Rolls Roycek kotha hangulu cheyaali. Kaani five hundred dollarlu dhaatakoodadhu!", 2,
  scene=CHECK("THE JUBILEE ROLLS-ROYCE", [("కారు వయసు: 26 ఏళ్లు", True, 0.6), ("తిరిగింది: 300 మైళ్లు", True, 1.8),
                                         ("రిపేర్ లిమిట్: $500", True, 3.0)]),
  callout="$500", sub="TIME, 1937", tag="rolls")
B("ఆ కారు ఒక గ్యాలన్ పెట్రోల్‌కు, కేవలం ఎనిమిది మైళ్లే వెళ్తుంది. అందుకే బయటకు తీసేవారే కాదు.",
  "Aa kaaru oka gallon petrolku, kevalam enimidhi maile velthundhi. Andhuke bayataku theesevaare kaadhu.", 2, [
    S("an old Rolls-Royce under a dust sheet in a dim palace garage, only a headlamp showing", "the car kept hidden",
      "dust sheet, cobwebs, a fuel can", "medium shot, 50 mm lens", P=NOBODY, Sx=GARAGE, W=INDOOR, L=WINDOW),
], tag="rolls")
B("ఆ కారు ఇరవై ఆరేళ్లలో తిరిగింది... కేవలం మూడు వందల మైళ్లు.",
  "Aa kaaru iravai aarellalo thirigindhi... kevalam moodu vandhala mailu.", 2, [
    S("an old Rolls-Royce odometer close-up showing very few miles, dust on the glass", "the tiny mileage",
      "brass dials, cracked leather dashboard, a spider web", "macro close-up, 100 mm lens", P=NOBODY,
      Sx=GARAGE, W=INDOOR, L=WINDOW, label="300 MILES", te="మూడు వందల మైళ్లు"),
], reveal=True, tag="rolls")
B("అంటే ఏడాదికి పన్నెండు మైళ్లు కూడా కాదు. మన సిటీ బస్సు ఒక్క రోజులో తిరిగే దూరం కూడా కాదు.",
  "Ante edaadhiki pannendu mailu kooda kaadhu. Mana city bassu okka rojulo thirige dhooram kooda kaadhu.", 2, [
    F("hyderabad traffic", "Hyderabad city bus"),
], tag="rolls")
B("దాని మీద బంగారు గుమ్మటం పెట్టి, సింహాసనంలా మార్చారు. ఏనుగు ఖర్చు మిగిలింది.",
  "Dhaani meedha bangaaru gummatam petti, simhaasanamlaa maarchaaru. Enugu kharchu migilindhi.", 2, [
    S("workers fixing a small gilt dome and a raised throne seat onto the body of an old black Rolls-Royce",
      "the car becomes a throne", "gold leaf, brass rivets, a ladder, sparks", "low angle, 28 mm lens",
      P="Indian mechanics in khaki", Sx=GARAGE, W=INDOOR, L=WINDOW, G=G_ROYAL),
    P("Rolls-Royce 1911 Silver Ghost", cue="సింహాసనంలా"),
], tag="rolls")
B("దాని వెనక ముప్పై ఏళ్ల పాత రోల్స్ రాయిస్‌లు ఇంకో రెండు. రోడ్డుకు రెండు వైపులా ప్రజలు మోకరిల్లి ప్రార్థించారు.",
  "Dhaani venaka muppai ella paatha Rolls Roycelu inko rendu. Roddku rendu vaipulaa prajalu mokarilli praarthinchaaru.",
  2, [
    P("Hyderabad 1930s procession"),
    S("three old Rolls-Royces in a slow procession with cavalry escort, people kneeling in prayer at the roadside",
      "the parade passes", "cavalry pennants, dust, garlands on the cars", "high wide shot, 28 mm lens",
      P=CROWD, cue="మోకరిల్లి"),
], tag=["rolls", "plain"])
B("ఊరేగింపు రోజు, ఆయన ఒంటి మీద ఒక్క నగ కూడా లేదు.",
  "Ooregimpu roju, aayana onti meedha okka naga kooda ledhu.", 2, [
    S("a plain grey sleeve and a bare wrist resting on the door of an old car, no rings, no jewels",
      "no ornaments at all", "worn cloth, a simple button, sunlight on the bare hand", "close-up, 85 mm lens",
      P=NIZAM_BACK),
], tag="plain")
B("మామూలు సూట్, సింపుల్ తలపాగా. ప్రపంచ కుబేరుడి డ్రెస్ ఇదే.",
  "Maamoolu suit, simple thalapaagaa. Prapancha kuberudi dress idhe.", 2, [
    P("Nizam Osman Ali Khan 1930s photograph"),
    S("an old wooden wardrobe with only two plain suits and a worn cap on a hook", "a rich man's wardrobe",
      "moth-eaten edges, a cracked mirror", "medium shot, 50 mm lens", P=NOBODY, Sx=PALACE, L=WINDOW,
      cue="సూట్"),
], tag="plain")
B("మసీదులో ప్రజలతో పాటే, నేల మీద వంగి నమాజ్ చేశారు.",
  "Maseedhulo prajalatho paate, nela meedha vangi namaaz chesaaru.", 2, [
    P("Mecca Masjid Hyderabad"),
    S("rows of worshippers bowing together in a vast mosque courtyard at noon, one plain-dressed elderly man among "
      "them seen from behind", "all equal in prayer", "pigeons, prayer mats, stone arches",
      "high wide shot, 24 mm lens", P="Hyderabadi men in white kurtas and caps, all seen from behind",
      Sx="the courtyard of Hyderabad's great mosque, granite arches", L=SUN),
], tag="plain")
B("ఇక ఆయన పిసినారితనం మీద, పత్రికల్లో వచ్చిన కథలకు లెక్కే లేదు.",
  "Ika aayana pisinaarithanam meedha, pathrikallo vachchina kathalaku lekke ledhu.", 2,
  scene=DOC("HYDERABAD: Silver Jubilee Durbar (2 of 5)", TIME_SRC, "STORIES OF A TIGHT FIST",
            ["The Nizam of Hyderabad is supposed to have once refused to pay 6¢ for a dab of ice cream, rebuking "
             "the vendor for asking this \"high price.\"",
             "In Sunday supplements he is said to have his worn clothing cut down to fit the next smaller member "
             "of the Royal Family, and so on."],
            "refused to pay 6¢ for a dab of ice cream"),
  tag="icecream")
B("ఆరు సెంట్ల ఐస్‌క్రీమ్ ధర ఎక్కువని, అమ్మేవాడిని మందలించారని ఒక కథ.",
  "Aaru centla icecream dhara ekkuvani, ammevaadini mandhalinchaarani oka katha.", 2, [
    S("a vendor's hand holding a tiny cup of ice cream toward a plain grey sleeve that waves it away",
      "the refusal", "melting ice cream, a brass cart, coins not given", "close-up, 85 mm lens",
      P="a vendor's hand and an old man's plain grey sleeve, no faces", G=G_SEPIA),
], tag="icecream")
B("పాత బట్టలను కత్తిరించి, ఇంట్లో చిన్నవాళ్లకు కుట్టించేవారని ఇంకో కథ.",
  "Paatha battalanu kaththirinchi, intlo chinnavaallaku kuttinchevaarani inko katha.", 2, [
    S("a tailor cutting down an old grey sherwani on a wooden table, a smaller pattern chalked beside it",
      "old clothes resized", "scissors, chalk, thread, a sewing machine", "top-down, 35 mm lens",
      P="an old Hyderabadi tailor in a white kurta and cap, in his 60s", Sx=PALACE, W=INDOOR, L=WINDOW,
      label="HAND-ME-DOWN", te="పాత బట్టలు"),
], tag="icecream")
B("కానీ అసలు ట్విస్ట్ ఇక్కడే ఉంది. ఈ కథల్ని టైమ్ పత్రికే పూర్తిగా నమ్మలేదు.",
  "Kaani asalu twist ikkade undhi. Ee kathalni Time pathrike poorthigaa nammaledhu.", 2, [
    S("a 1930s editor's desk in New York with a red pencil circling a paragraph on a typed page",
      "the editor doubts the story", "a green desk lamp, a coffee cup, no readable text", "close-up, 50 mm lens",
      P=NOBODY, Sx="a 1930s New York magazine office", L=LAMP, G=G_COOL),
], reveal=True, tag="rockefeller")
B("ఆయన రాక్‌ఫెల్లర్ అంత పొదుపు, అంతే ఖర్చు కూడా చేసే మనిషి అని అంది.",
  "Aayana Rockefeller antha podhupu, anthe kharchu kooda chese manishi ani andhi.", 2, [
    P("John D. Rockefeller"),
    S("an old balance scale with a pile of coins on one side and a heap of gold on the other, perfectly level",
      "the balance", "brass scale, dark wood, soft shadows", "close-up, 50 mm lens", P=NOBODY, Sx=PALACE,
      L=LAMP, G=G_ROYAL, cue="ఖర్చు"),
], tag="rockefeller")
B("ఇంకో అలవాటు కూడా ఉంది. ఆయన్ని కలవాలంటే, ఎంత పేదవాడైనా కానుక తేవాలని టైమ్ అంటుంది.",
  "Inko alavaatu kooda undhi. Aayanni kalavaalante, entha pedhavaadainaa kaanuka thevaalani Time antundhi.", 2, [
    S("a poor farmer bowing at a palace door holding out a single silver coin on his palm", "the gift at the door",
      "a guard's boots, marble steps, the coin shining", "low angle close-up, 50 mm lens",
      P="a thin Telugu farmer in a dhoti and turban, in his 50s, seen in profile", Sx=PALACE, L=SUN,
      label="NAZAR", te="కానుక"),
], tag="nazar")
B("ఆ జూబ్లీకి ప్రజల కానుకలే, పది లక్షల డాలర్లు దాటుతాయని అంచనా.",
  "Aa jubileeki prajala kaanukale, padhi lakshala dollarlu dhaatuthaayani anchanaa.", 2, [
    S("long lines of people placing gifts and coins on silver trays at a jubilee hall", "gifts piling up",
      "silver trays overflowing with coins, garlands, cloth bundles", "wide shot, 28 mm lens", P=CROWD,
      Sx=DARBAR, W=INDOOR, L=LAMP),
], tag="nazar")
B("మరి ఆ వజ్రం సంగతేంటి? దాని కథ ఇంకా విచిత్రం.",
  "Mari aa vajram sangathenti? Dhaani katha inkaa vichithram.", 2, [
    P("Jacob Diamond National Museum"),
], tag="jacob_story")

# ================================================================ 3 THE DIAMOND IN THE SHOE
CUR.update(P=NOBODY, S=COURT, W=INDOOR, L=WINDOW, G=G_SEPIA)
B("వజ్రం కథ మొదలైంది ఆయన తండ్రి, ఆరో నిజాం మహబూబ్ అలీ ఖాన్ కాలంలో.",
  "Vajram katha modhalaindhi aayana thandri, aaro Nizam Mahboob Ali Khan kaalamlo.", 3,
  scene=MAP([(HYD, "హైదరాబాద్", 0.4), (CALCUTTA, "కలకత్తా", 1.6)], [[76.0, 15.0], [90.0, 25.0]],
            [(HYD, CALCUTTA, 1.0)]), tag="jacob_story")
B("అలెగ్జాండర్ జాకబ్ అనే విదేశీ నగల వ్యాపారి, ఒక పెద్ద వజ్రం తెచ్చాడు.",
  "Alexander Jacob ane videshee nagala vyaapaari, oka peddha vajram thechchaadu.", 3, [
    S("@jeweller opening a small velvet box on a palace table to show a huge diamond", "the offer",
      "the diamond blazing, a loupe, a gold watch chain", "medium close-up, 50 mm lens",
      P="@jeweller", Sx=DARBAR, L=LAMP, G=G_ROYAL, label="A. M. JACOB"),
], tag="jacob_story")
B("అప్పట్లో దాని పేరు ఇంపీరియల్ డైమండ్. బరువు వన్ ఎయిటీ ఫోర్ పాయింట్ సెవెంటీ ఫైవ్ క్యారెట్లు.",
  "Appatlo dhaani peru Imperial Diamond. Baruvu one eighty four point seventy five caratlu.", 3, [
    P("Jacob Diamond"),
    S("a huge cushion-shaped colourless diamond on a black velvet stand under a spotlight", "the diamond alone",
      "sharp facets, a rainbow fire, a tiny brass scale beside it", "macro close-up, 100 mm lens",
      Sx=MUSEUM, L=SPOT, G=G_DARK, label="184.75 CARATS", cue="క్యారెట్లు"),
], tag="jacob_size")
B("ఇప్పుడున్న ఆకారంలో కోహినూర్ కంటే, ఇది దాదాపు రెండింతలు పెద్దది.",
  "Ippudunna aakaaramlo Kohinoor kante, idhi dhaadhaapu rendinthalu peddhadhi.", 3,
  scene=SPLIT("Koh-i-Noor diamond", "KOHINOOR", "Jacob Diamond", "JACOB: 184.75 ct"),
  callout="2x కోహినూర్", sub="PIB, 2019", tag="jacob_size")
B("కానీ ఈ బేరం కోర్టుకెక్కింది. జాకబ్ మోసం చేశాడని నిజాం కేసు పెట్టారని కథ.",
  "Kaani ee beram courtkekkindhi. Jacob mosam chesaadani Nizam case pettaarani katha.", 3, [
    S("an 1890s Calcutta courtroom packed with lawyers in black gowns, a velvet jewel box on the evidence table",
      "the case in court", "punkah fans, files tied with red tape, a British judge's empty chair",
      "wide shot from the gallery, 28 mm lens", P="1890s lawyers in black gowns and white bands, seen from behind",
      label="CALCUTTA", te="కలకత్తా కోర్టు"),
], tag="jacob_story")
B("కలకత్తాలో పెద్ద కేసు నడిచింది. జాకబ్ పేరు ప్రతిష్ఠ బూడిదైపోయింది.",
  "Calcuttalo peddha case nadichindhi. Jacob peru prathishta boodidhaipoyindhi.", 3, [
    S("@jeweller sitting alone on a bench outside a courtroom, head in his hands", "a ruined man",
      "a crumpled newspaper, a closed velvet box, long corridor shadows", "medium shot, 50 mm lens",
      P="@jeweller", L=WINDOW, G=G_SEPIA),
], tag="jacob_story")
B("రాజులతో వ్యాపారం చేయకుండా, బ్రిటిష్ ప్రభుత్వం జాకబ్ మీద నిషేధం కూడా పెట్టిందని కథ.",
  "Raajulatho vyaapaaram cheyakundaa, British prabhuthvam Jacob meedha nishedham kooda pettindhani katha.", 3, [
    S("an official letter with a government seal lying on a jeweller's empty shop counter", "the ban",
      "an empty velvet tray, a closed shutter, dust", "close-up, 50 mm lens", Sx="an empty 1890s jeweller's shop",
      L=WINDOW, G=G_SEPIA),
], tag="jacob_story")
B("ఆ వజ్రం దురదృష్టం తెచ్చిందని, ఆరో నిజాం నమ్మారని చెబుతారు.",
  "Aa vajram dhuradhrushtam thechchindhani, aaro Nizam nammaarani chebuthaaru.", 3, [
    S("a dark palace room where a diamond on a table catches a sinister red glint from a lamp", "an unlucky stone",
      "a covered mirror, prayer beads, a dim brass lamp", "slow push in, 50 mm lens", Sx=PALACE, L=LAMP,
      G=G_DARK),
], tag="jacob_story")
B("దాన్ని ఒక మురికి గుడ్డలో చుట్టి... ఒక పాత చెప్పులో దాచేశారట.",
  "Dhaanni oka muriki guddalo chutti... oka paatha cheppulo dhaachesaarata.", 3, [
    S("hands wrapping a huge diamond in a dirty cloth and pushing it into the toe of an old leather shoe",
      "the diamond hidden", "a worn leather shoe, a dusty drawer, a ray of light", "close-up, 85 mm lens",
      P="an old man's hands, no face", Sx=PALACE, L=LAMP, G=G_DARK, label="IN A SHOE", te="చెప్పులో వజ్రం",
      frm="still", v=(
          "two hands wrap a huge sparkling diamond in a dirty piece of cloth.",
          "they push the bundle deep into the toe of an old leather shoe.",
          "the shoe is pushed to the back of a dark drawer and the drawer slides shut.",
          "static close-up, slight drift",
          "realistic cloth folds and hand movement",
          "cloth rustle, a wooden drawer sliding shut")),
], reveal=True, tag="jacob_story")
B("నైన్టీన్ ఎలెవెన్‌లో తండ్రి చనిపోయాక, ఆ వజ్రం కొడుకు ఉస్మాన్ అలీ ఖాన్ చేతికొచ్చింది.",
  "Nineteen elevenlo thandri chanipoyaaka, aa vajram koduku Osman Ali Khan chethikochchindhi.", 3, [
    S("an old leather shoe tipped over on a palace floor, a dirty cloth bundle rolled out, a glint inside",
      "the diamond found", "dust, a candle, an open drawer", "low close-up, 50 mm lens", Sx=PALACE, L=LAMP,
      G=G_DARK),
    P("Chowmahalla Palace interior", cue="కొడుకు"),
], tag="jacob_story")
B("దాన్ని ఆయన ఏం చేశారు? కాగితాలు ఎగరకుండా... పేపర్‌వెయిట్‌గా పెట్టుకున్నారట!",
  "Dhaanni aayana em chesaaru? Kaagithaalu egarakundaa... paperweightgaa pettukunnaarata!", 3, [
    S("a giant diamond sitting on a messy stack of office files on a plain desk, ordinary as a stone",
      "the diamond used as a paperweight", "files, a cheap tin cup, a cigarette tin, an inkwell",
      "slow orbit at desk level, 50 mm lens", Sx=PALACE, L=WINDOW, G=G_ROYAL),
], reveal=True, tag="paperweight")
B("ఒక్కసారి ఊహించండి. కోట్ల విలువైన వజ్రం, మామూలు ఫైళ్ల మీద బరువుగా.",
  "Okkasaari oohinchandi. Kotla viluvaina vajram, maamoolu filela meedha baruvugaa.", 3, [
    P("Jacob Diamond Nizam jewels"),
], tag="paperweight")
B("ఇది ఇక్కడితో ఆగలేదు. నిజాం దగ్గర ఇలాంటి నగలు వందల్లో ఉన్నాయి.",
  "Idhi ikkaditho aagaledhu. Nizam dhaggara ilaanti nagalu vandhallo unnaayi.", 3,
  scene=CHECK("THE NIZAM'S JEWELS", [("జాకబ్ వజ్రం: 184.75 క్యారెట్లు", True, 0.6),
                                     ("కొలంబియా పచ్చలు", True, 1.6), ("బసరా ముత్యాలు", True, 2.6),
                                     ("మొత్తం: 173 నగలు", True, 3.6)]),
  tag="jewels173")
B("ఈ నగలు పద్దెనిమిదో శతాబ్దం నుంచి, ఇరవయ్యో శతాబ్దం మొదటి వరకూ తయారైనవి.",
  "Ee nagalu paddhenimidho shathaabdham nunchi, iravayyo shathaabdham modhati varakoo thayaarainavi.", 3, [
    P("Nizam jewellery turban ornament sarpech"),
    S("a goldsmith's workbench of old Hyderabad with an unfinished emerald turban ornament and tiny tools",
      "jewels being made", "a blowpipe flame, gold wire, uncut stones in a dish", "close-up, 50 mm lens",
      P="an old Hyderabadi goldsmith's hands", Sx=PALACE, L=LAMP, G=G_ROYAL, cue="తయారైనవి"),
], tag="jewels_age")
B("నైన్టీన్ ఫిఫ్టీ వన్, ఫిఫ్టీ టూలో, వాటి కోసం ఆయన రెండు ట్రస్టులు పెట్టారు.",
  "Nineteen fifty one, fifty twolo, vaati kosam aayana rendu trustlu pettaaru.", 3, [
    S("old legal trust deeds with wax seals and ribbons on a lawyer's desk", "the trusts signed",
      "a fountain pen, a seal stamp, two thick documents", "top-down, 50 mm lens", Sx=PALACE, L=WINDOW,
      G=G_SEPIA, label="1951-52"),
], tag="trusts")
B("ఆ నగలన్నీ ఏళ్ల తరబడి, హాంకాంగ్ బ్యాంక్ లాకర్లలో భద్రంగా ఉండేవి.",
  "Aa nagalanni ella tharabadi, Hong Kong bank lockerlalo bhadhrangaa undevi.", 3, [
    S("rows of steel safe-deposit boxes in a bank vault, one drawer half open with a glint of gold",
      "the jewels locked away", "a heavy round vault door, brass numbers without text", "slow dolly, 35 mm lens",
      Sx="a mid-century bank vault", L=LAMP, G=G_COOL),
], tag="trusts")
B("తర్వాత పెద్ద కోర్టు పోరాటం. చివరికి నైన్టీన్ నైన్టీ ఫైవ్‌లో భారత ప్రభుత్వం వాటిని కొనేసింది.",
  "Tharvaatha peddha court poraatam. Chivariki nineteen ninety fivelo Bhaaratha prabhuthvam vaatini konesindhi.",
  3, [
    P("Reserve Bank of India Mumbai"),
], tag="bought1995")
B("దాని కోసం ప్రభుత్వం కట్టిన ధర... రెండు వందల పద్దెనిమిది కోట్ల రూపాయలు.",
  "Dhaani kosam prabhuthvam kattina dhara... rendu vandhala paddhenimidhi kotla roopaayalu.", 3,
  scene=DOC("Exhibition of Nizam's jewels at National Museum", "PIB, Ministry of Culture, 18 Feb 2019",
            "BOUGHT IN 1995: RS 218 CRORE",
            ["The Nizams' Jewellery is one of largest and rich collection of Jewels that was purchased in 1995 by "
             "the Government of India at a cost of Rs. 218 Crore.",
             "The trustees kept this treasure of great historical value in the vaults of Hong Kong Bank."],
            "purchased in 1995 by the Government of India at a cost of Rs. 218 Crore"),
  callout="₹218 కోట్లు", sub="1995", reveal=True, tag="bought1995")
B("మొత్తం నూట డెబ్బై మూడు నగలు. అప్పటి నుంచి అవి ఆర్‌బీఐ వాల్ట్‌లలోనే ఉన్నాయి.",
  "Mottham noota debbhai moodu nagalu. Appati nunchi avi RBI vaultlalone unnaayi.", 3, [
    S("a modern high-security vault corridor with steel doors and a single guard's shadow", "the jewels in a vault",
      "steel, keypads without text, cold light", "symmetrical dolly in, 24 mm lens", Sx="a modern bank vault",
      L="cold white light", G=G_COOL, label="173 JEWELS", te="నూట డెబ్బై మూడు నగలు"),
], tag="jewels173")
B("ఆ కేసు నడుస్తున్నప్పుడే, ప్రజలు వీటిని చూడాలని సుప్రీం కోర్టు అభిప్రాయపడింది.",
  "Aa case nadusthunnappude, prajalu veetini choodaalani Supreme Court abhipraayapadindhi.", 3, [
    P("Supreme Court of India building"),
], tag="sc_view")
B("అయినా దిల్లీ నేషనల్ మ్యూజియంలో, టూ థౌజండ్ వన్, సెవెన్, నైన్టీన్‌లో మాత్రమే బయట పెట్టారు.",
  "Ainaa Dhilli National Museumlo, two thousand one, seven, nineteenlo maathrame bayata pettaaru.", 3, [
    P("National Museum New Delhi"),
    S("visitors in a dark museum gallery leaning over a lit glass case of royal jewels", "a rare show",
      "reflections on glass, a security guard, emerald glints", "medium wide, 35 mm lens",
      P="Indian museum visitors of today seen from behind", Sx=MUSEUM, L=SPOT, G=G_DARK, cue="బయట"),
], tag="shows")
B("కొత్త మ్యూజియం తెరిస్తే, మన తరం కూడా ఆ వజ్రాన్ని దగ్గరగా చూడొచ్చు.",
  "Kotha museum theristhe, mana tharam kooda aa vajraanni dhaggaragaa choodochchu.", 3, [
    S("a young Indian family looking at a huge diamond in a lit museum case, the child pointing", "seeing it up close",
      "a black velvet stand, a soft spotlight, reflections", "over-the-shoulder, 50 mm lens",
      P="a young Telugu family of today in casual clothes, seen from behind", Sx=MUSEUM, L=SPOT, G=G_DARK),
], tag="news2026")
B("కానీ ఈ పొదుపు రాజు డబ్బు, ఒక నగరాన్నే మార్చేసింది. ఎలా?",
  "Kaani ee podhupu raaju dabbu, oka nagaraanne maarchesindhi. Elaa?", 3, [
    F("hussain sagar hyderabad", "Hussain Sagar Hyderabad"),
])

# ================================================================ 4 THE CITY HIS MONEY BUILT
CUR.update(P=NOBODY, S=RIVER, W=RAIN, L=STORM, G=G_DARK)
B("నైన్టీన్ ఓ ఎయిట్. మూసీ నది ఒక్కసారిగా ఉప్పొంగి, హైదరాబాద్‌ను ముంచేసింది.",
  "Nineteen o eight. Moosi nadhi okkasaarigaa uppongi, Hyderabadnu munchesindhi.", 4, [
    S("a raging brown flood of the Musi river surging over its banks into old Hyderabad, houses half under water",
      "the flood breaking into the city", "uprooted banyan trees, floating cart wheels, the old stone bridge "
      "straining", "wide high angle, 24 mm lens", label="MUSI FLOOD", te="మూసీ వరద", hero=True, v=(
          "a wall of brown floodwater races down the Musi river under a black sky.",
          "it bursts over the banks and floods the lanes between old stone houses; a banyan tree falls.",
          "the water swirls around the arches of the old bridge, rising fast.",
          "high wide shot, slow push in",
          "realistic heavy water, rain streaks, debris carried by the current",
          "roaring water, heavy rain, thunder")),
], tag="flood1908")
B("డెబ్బై ఐదేళ్లలో ఎప్పుడూ రానంత పెద్ద వరద అది.",
  "Debbhai aidhellalo eppudoo raanantha peddha varadha adhi.", 4, [
    S("the morning after a flood: a ruined lane of mud-brick houses, a family's belongings in the mud",
      "the damage", "a broken cradle, a brass pot, water marks high on the walls", "medium wide, 35 mm lens",
      P="no people visible", W="grey still morning after rain", L="flat grey light", G=G_SEPIA),
    P("Musi river Hyderabad"),
], tag="flood1908")
B("నగరాన్ని కాపాడే ప్లాన్ కోసం, ఒక ఇంజినీర్‌ను పిలిపించారు. ఆయనే మోక్షగుండం విశ్వేశ్వరయ్య.",
  "Nagaraanni kaapaade plan kosam, oka engineerni pilipinchaaru. Aayane Mokshagundam Visvesvaraya.", 4, [
    P("M. Visvesvaraya"),
    S("an engineer's drafting table with river survey maps, contour lines and a brass theodolite", "the plan drawn",
      "pencils, a slide rule, a rolled blueprint", "top-down, 35 mm lens", Sx=PALACE, W=INDOOR, L=LAMP,
      G=G_SEPIA, cue="విశ్వేశ్వరయ్య"),
], tag="visvesvaraya")
B("అప్పుడు ఆయన బొంబాయి ప్రభుత్వ ఇంజినీర్. తర్వాత మైసూర్ దీవాన్ అయ్యారు.",
  "Appudu aayana Bombay prabhuthva engineer. Tharvaatha Mysore Dheewaan ayyaaru.", 4, [
    S("an engineer in a 1900s turban and long coat surveying a dry riverbed with a theodolite, seen from behind",
      "the survey", "a measuring chain, an assistant with a flag pole, boulders", "wide shot, 35 mm lens",
      P="an Indian engineer of 1909 in a Mysore turban and long coat, seen from behind", Sx=RIVER, W=DRY, L=SUN,
      G=G_SEPIA, label="M. VISVESVARAYA"),
], tag="visvesvaraya")
B("నది పైభాగంలో, రెండు పెద్ద రిజర్వాయర్లు కట్టాలని ఆయన సూచించారు.",
  "Nadhi paibhaagamlo, rendu peddha reservoirlu kattaalani aayana soochinchaaru.", 4,
  scene=SPLIT("Musi river flood 1908", "1908", "Osman Sagar lake", "RESERVOIR"), tag="visvesvaraya")
B("కొత్త నిజాం ఆ పనికి, పునాది రాయి స్వయంగా వేశారు.",
  "Kotha Nizam aa paniki, punaadhi raayi swayangaa vesaaru.", 4, [
    S("a foundation-stone ceremony at a dam site: a decorated stone on ropes, officials in sherwanis watching",
      "the first stone lowered", "garlands, a silver trowel, flags, a crowd at a distance", "wide shot, 28 mm lens",
      P=OFFICIALS, Sx=LAKE, W=DRY, L=SUN, G=G_SEPIA, label="FOUNDATION STONE", te="పునాది రాయి"),
], tag="foundation")
B("ఆ రిజర్వాయర్‌కు ఇకపై నా పేరే పెట్టండి, అని ఆ రోజు ప్రసంగంలో చెప్పారు.",
  "Aa reservoirki ikapai naa pere pettandi, ani aa roju prasangamlo cheppaaru.", 4,
  scene=DOC("Modern Hyderabad (Deccan), 1914", "Modern Hyderabad (Deccan), 1914 (archive.org)",
            "\"BE CALLED HEREAFTER BY MY NAME\"",
            ["to-day I personally lay the foundation stone of the new reservoir of my capital.",
             "I am glad to accept the proposal of the Prime Minister and the Chief Engineer that the reservoir, "
             "which by the Almighty's favour will shortly be completed, be called hereafter by my name."],
            "be called hereafter by my name"),
  tag="foundation")
B("నా పాలనలో మొదలైన మొదటి పని, ప్రజలకు శాశ్వత మేలు చేసేదే కావాలని కూడా అన్నారు.",
  "Naa paalanalo modhalaina modhati pani, prajalaku shaashvatha melu chesedhe kaavaalani kooda annaaru.", 4, [
    S("a crowd of officials and villagers watching the first stones of a great dam rise in a dry valley",
      "the work begins", "scaffolding of wood, bullock carts of granite, workers in turbans", "wide, 24 mm lens",
      P="Deccan labourers and officials of 1913, seen at a distance", Sx=LAKE, W=DRY, L=SUN, G=G_SEPIA),
], tag="foundation")
B("అదే ఈ రోజు మనం గండిపేట అని పిలిచే, ఉస్మాన్ సాగర్.",
  "Adhe ee roju manam Gandipet ani piliche, Osman Sagar.", 4, [
    F("lake reservoir india", "Osman Sagar Gandipet"),
    P("Osman Sagar lake Gandipet", cue="ఉస్మాన్"),
], tag="foundation")
B("పక్కనే హిమాయత్ సాగర్. ఈ రెండూ కలిసి నగరాన్ని వరదల నుంచి కాపాడాయి.",
  "Pakkane Himayat Sagar. Ee rendoo kalisi nagaraanni varadhala nunchi kaapaadaayi.", 4,
  scene=MAP([(HYD, "హైదరాబాద్", 0.4), (OSMANSAGAR, "ఉస్మాన్ సాగర్", 1.4), (HIMAYATSAGAR, "హిమాయత్ సాగర్", 2.4)],
            [[78.15, 17.2], [78.6, 17.5]]), tag="reservoirs")
B("ఆ నీళ్లు తాగునీరుగా కూడా రావాలని, ఆయన అదే ప్రసంగంలో కోరారు.",
  "Aa neellu thaaguneerugaa kooda raavaalani, aayana adhe prasangamlo koraaru.", 4, [
    S("women filling brass pots at a public water tap in an old Hyderabad lane at dawn", "clean water arrives",
      "a cast-iron tap, brass and clay pots, wet stone", "medium shot, 50 mm lens",
      P="Hyderabadi women in cotton saris, seen from behind", Sx=STREET, W=DRY, L=SUN, G=G_SEPIA),
], tag="foundation")
B("నైన్టీన్ సెవెంటీన్, ఏప్రిల్ ట్వెంటీ సిక్స్త్. ఒక ఫర్మానా వచ్చింది.",
  "Nineteen seventeen, April twenty sixth. Oka farmaanaa vachchindhi.", 4, [
    S("a royal decree scroll with a wax seal unrolled on a desk, an Urdu calligraphy hand without readable words",
      "the decree", "a seal, a quill, a velvet cloth", "top-down, 50 mm lens", Sx=PALACE, W=INDOOR, L=LAMP,
      G=G_ROYAL, label="FIRMAN, 1917", te="రాజ ఆజ్ఞ"),
], tag="osmania")
B("అలా ఉస్మానియా యూనివర్సిటీ పుట్టింది. ఆయన పేరు మీదే, మన హైదరాబాద్‌లో.",
  "Alaa Osmania University puttindhi. Aayana peru meedhe, mana Hyderabadlo.", 4, [
    P("Osmania University Arts College"),
    F("osmania university", "Osmania University Hyderabad"),
], reveal=True, tag="osmania")
B("అక్కడ చదువు ఇంగ్లీష్‌లో కాదు, ఉర్దూలో. అప్పట్లో అది మామూలు విషయం కాదు.",
  "Akkada chadhuvu Englishlo kaadhu, Urdulo. Appatlo adhi maamoolu vishayam kaadhu.", 4, [
    S("students in sherwanis and caps in a high-ceilinged lecture hall, a teacher writing on a blackboard",
      "a lecture in Urdu", "wooden benches, arched windows, chalk dust, no readable text", "wide, 28 mm lens",
      P="Hyderabadi students of the 1920s in sherwanis, seen from behind", Sx=UNIV, W=INDOOR, L=WINDOW,
      G=G_SEPIA),
], tag="osmania")
B("నగరానికి కరెంట్, రైళ్లు వచ్చాయి. ప్రతి ఊరికీ రేడియో ఇస్తానని మాట ఇచ్చారు.",
  "Nagaraaniki current, raillu vachchaayi. Prathi ooriki radio isthaanani maata ichchaaru.", 4, [
    S("a 1930s power station building in Hyderabad with tall chimneys and humming transformers at dusk",
      "the city lights up", "wires, insulators, the first street lamps glowing", "wide low angle, 24 mm lens",
      Sx="a 1930s Hyderabad power station", W=DRY, L="blue dusk, warm bulbs", G=G_SEPIA),
    S("villagers gathered around a big wooden radio set under a banyan tree", "the radio arrives",
      "a valve radio, a tin loudspeaker, children sitting close", "medium wide, 35 mm lens",
      P="Telugu villagers of the 1930s in dhotis and saris", Sx=DECCAN, L=SUN, cue="రేడియో"),
], tag="power")
B("ఉస్మాన్ సాగర్, యూనివర్సిటీ, కరెంట్... అన్నీ ఒకే మనిషి పాలనలో.",
  "Osman Sagar, University, current... annee oke manishi paalanalo.", 4,
  scene=CHECK("BUILT IN HIS REIGN", [("ఉస్మాన్ సాగర్ రిజర్వాయర్", True, 0.6), ("ఉస్మానియా యూనివర్సిటీ, 1917", True, 1.6),
                                     ("పవర్ స్టేషన్", True, 2.6), ("ఊరూరా రేడియో హామీ", True, 3.4)]),
  tag=["foundation", "osmania", "power"])
B("మొదటి ప్రపంచ యుద్ధంలో బ్రిటన్‌కు, వంద మిలియన్ డాలర్లు ఇచ్చారని టైమ్ అంటుంది.",
  "Modhati prapancha yuddhamlo Britainku, vandha million dollarlu ichchaarani Time antundhi.", 4, [
    S("World War One era biplanes lined up on a grass airfield, ground crew in khaki", "a war gift",
      "wooden propellers, canvas wings, fuel drums", "wide shot, 28 mm lens",
      P="British and Indian ground crew of 1918, seen at a distance", Sx="a 1918 grass airfield",
      W="grey sky", L="flat light", G=G_SEPIA, label="$100 MILLION"),
], tag="war_gift")
B("బ్రిటిష్ ప్రభుత్వం దగ్గర ఆయన అధికారిక హోదా, ఫెయిత్‌ఫుల్ అలై. అంటే నమ్మకమైన మిత్రుడు.",
  "British prabhuthvam dhaggara aayana adhikaarika hodhaa, Faithful Ally. Ante nammakamaina mithrudu.", 4, [
    P("British Residency Hyderabad Koti"),
], tag="ally")
B("రవీంద్రనాథ్ ఠాగూర్ విద్యాసంస్థకు, క్వెట్టా భూకంప బాధితులకూ విరాళాలు వెళ్లాయని టైమ్ అంటుంది.",
  "Rabindranath Tagore vidhyaasamsthaku, Quetta bhookampa baadhithulakoo viraalaalu vellaayani Time antundhi.", 4, [
    P("Visva-Bharati Santiniketan"),
    P("Quetta earthquake 1935", cue="క్వెట్టా"),
], tag="donations")
B("కానీ కొన్నేళ్లకే, దేశం మారింది. సీన్ మొత్తం రివర్స్ అయ్యింది.",
  "Kaani konnellake, dhesham maarindhi. Scene mottham reverse ayyindhi.", 4, [
    S("storm clouds gathering over Golconda fort at dusk, a lone flag snapping in the wind", "a storm coming",
      "dark clouds, granite walls, the last red light", "wide shot, 24 mm lens", Sx=DECCAN, W="rising wind",
      L=STORM, G=G_DARK),
], reveal=True)

# ================================================================ 5 1948
CUR.update(P=NOBODY, S=DECCAN, W=DRY, L=SUN, G=G_COOL)
B("ఆగస్ట్ నైన్టీన్ ఫార్టీ సెవెన్. భారతదేశానికి స్వాతంత్ర్యం వచ్చింది.",
  "August nineteen forty seven. Bhaarathadheshaaniki swaathanthryam vachchindhi.", 5, [
    P("Indian independence 1947 celebration"),
], tag="indep")
B("కానీ నిజాం తన రాజ్యాన్ని, భారత్‌లో కలపడానికి ఒప్పుకోలేదు.",
  "Kaani Nizam thana raajyaanni, Bhaarathlo kalapadaaniki oppukoledhu.", 5,
  scene=MAP([(HYD, "హైదరాబాద్", 0.4), (DELHI, "దిల్లీ", 1.6)], [[70.0, 10.0], [88.0, 30.0]],
            [(DELHI, HYD, 1.2)]), tag="refused")
B("హైదరాబాద్ వేరే దేశంలా ఉండాలని ఆయన కోరుకున్నారు. ఉద్రిక్తత పెరిగింది.",
  "Hyderabad vere dheshamlaa undaalani aayana korukunnaaru. Udhrikthatha perigindhi.", 5, [
    S("a palace study at night: an elderly man from behind at a desk lit by one lamp, a radio and telegrams",
      "a tense night", "a map of the Deccan, a cold cup of tea, an ashtray", "wide from behind, 35 mm lens",
      P=NIZAM_BACK, Sx=PALACE, W=INDOOR, L=LAMP, G=G_DARK),
], tag="refused")
B("ఆగస్ట్ నైన్టీన్ ఫార్టీ ఎయిట్‌లో, హైదరాబాద్ తన గొడవను ఐక్యరాజ్యసమితి దాకా తీసుకెళ్లింది.",
  "August nineteen forty eightlo, Hyderabad thana godavanu Aikyaraajyasamithi dhaakaa theesukellindhi.", 5, [
    P("United Nations Security Council 1948"),
], tag="un")
B("నైన్టీన్ ఫార్టీ ఎయిట్, సెప్టెంబర్ థర్టీన్త్. భారత సైన్యం హైదరాబాద్ సరిహద్దు దాటింది.",
  "Nineteen forty eight, September thirteenth. Bhaaratha sainyam Hyderabad sarihaddhu dhaatindhi.", 5, [
    S("a long column of 1948 Indian Army trucks and jeeps moving along a dusty Deccan road at dawn",
      "the army crosses the border", "dust plumes, granite boulders, a road milestone without text",
      "high wide shot, 35 mm lens", P=SOLDIERS, label="OPERATION POLO", te="ఆపరేషన్ పోలో", v=(
          "a long column of olive army trucks and jeeps rolls along a dusty road through granite hills at dawn.",
          "dust rises behind the wheels; the column snakes toward the horizon.",
          "the camera rises to show the column stretching for miles; the sun comes up.",
          "slow crane up and back",
          "realistic vehicle motion and dust, no firing, no violence",
          "engines rumbling, gravel crunching, wind")),
], tag="polo")
B("దీని పేరు ఆపరేషన్ పోలో. ప్రభుత్వం దీన్ని పోలీస్ యాక్షన్ అంది.",
  "Dheeni peru Operation Polo. Prabhuthvam dheenni police action andhi.", 5, [
    P("Operation Polo 1948"),
], tag="polo")
B("అంతా ముగియడానికి పట్టింది... కేవలం నాలుగున్నర రోజులు. అంతే.",
  "Anthaa mugiyadaaniki pattindhi... kevalam naalugunnara rojulu. Anthe.", 5,
  scene=CHECK("OPERATION POLO, 1948", [("13 సెప్టెంబర్: సైన్యం ప్రవేశం", True, 0.6),
                                       ("17 సెప్టెంబర్: కాల్పుల విరమణ", True, 1.8),
                                       ("నాలుగున్నర రోజులు", True, 3.0)]),
  callout="4½ రోజులు", sub="1948", tag="polo")
B("సెప్టెంబర్ సెవెన్టీన్త్ సాయంత్రం, నిజాం స్వయంగా రేడియోలో ప్రజలతో మాట్లాడారు.",
  "September seventeenth saayanthram, Nizam swayangaa radiolo prajalatho maatlaadaaru.", 5, [
    S("an old studio microphone on a table in a dim palace room, a red ON AIR lamp glowing", "the broadcast",
      "a valve radio transmitter, papers, a glass of water", "close-up, 50 mm lens", Sx=PALACE, W=INDOOR,
      L=LAMP, G=G_DARK, avoid=AVOID + ", readable ON AIR text"),
], tag="broadcast")
B("నా సైన్యానికి కాల్పులు ఆపమని ఆదేశించాను, అని ప్రకటించారు.",
  "Naa sainyaaniki kaalpulu aapamani aadheshinchaanu, ani prakatinchaaru.", 5,
  scene=DOC("Pakistan v Mukarram Jah & Ors [2019] EWHC 2551 (Ch)", "High Court of England and Wales, 2 Oct 2019",
            "THE NIZAM'S BROADCAST, 17 SEPT 1948",
            ["However, I have ordered a cease fire to my troops and also have ordered to ban the Razakars and allow "
             "the Indian Union to occupy Bolarum and Secunderabad tomorrow."],
            "I have ordered a cease fire to my troops"),
  reveal=True, tag="broadcast")
B("ఇండియాతో స్నేహం అనే కొత్త అధ్యాయం మొదలుపెడుతున్నానని కూడా, అదే ప్రసంగంలో అన్నారు.",
  "Indiatho sneham ane kotha adhyaayam modhalupeduthunnaanani kooda, adhe prasangamlo annaaru.", 5, [
    S("an old valve radio on a shelf in a humble Hyderabad home, a family listening in silence", "the news heard",
      "a kerosene lamp, a brass tumbler, a calendar without text", "medium shot, 50 mm lens",
      P="a Hyderabadi family of 1948 seen from behind", Sx="a small 1940s Hyderabad home", W=INDOOR, L=LAMP,
      G=G_SEPIA),
], tag="broadcast")
B("ప్రపంచ కుబేరుడి రాజ్యం, ఒక్క రేడియో ప్రసంగంతో కుప్పకూలిపోయింది.",
  "Prapancha kuberudi raajyam, okka radio prasangamtho kuppakoolipoyindhi.", 5, [
    S("a palace flag being slowly lowered at dusk over a quiet Hyderabad courtyard", "the end of a kingdom",
      "a long flagpole rope, empty courtyard, birds", "low angle, 35 mm lens", Sx=PALACE, W=DRY,
      L="red dusk light", G=G_DARK),
], tag="broadcast")
B("కానీ అసలు కథ మూడు రోజుల తర్వాత, లండన్‌లో జరిగింది.",
  "Kaani asalu katha moodu rojula tharvaatha, Londonlo jarigindhi.", 5, [
    F("london city street rain", "London Westminster Bank 1940s"),
], tag="london")
B("లండన్ వెస్ట్‌మిన్‌స్టర్ బ్యాంక్‌లో, హైదరాబాద్ ప్రభుత్వానికి ఒక ఖాతా ఉంది.",
  "London Westminster Banklo, Hyderabad prabhuthvaaniki oka khaathaa undhi.", 5, [
    S("a quiet 1940s London bank hall, a clerk at a high desk writing in a huge ledger", "the account",
      "marble counter, brass grille, rain on the tall windows", "medium wide, 35 mm lens",
      P="a 1940s English bank clerk in a dark suit, seen from the side, face in shadow", Sx=LONDON, W=DRIZZLE,
      L=WINDOW, G=G_COOL),
], tag="london")
B("సెప్టెంబర్ ట్వెంటీయత్. అందులోంచి పది లక్షల పౌండ్లకు పైగా డబ్బు, ఒక్కసారిగా కదిలింది.",
  "September twentieth. Andhulonchi padhi lakshala poundlaku paigaa dabbu, okkasaarigaa kadhilindhi.", 5, [
    S("a pen moving a huge sum from one ledger column to another in an old bank book", "the transfer",
      "ink figures blurred, a blotter, a rubber stamp", "macro close-up, 100 mm lens", Sx=LONDON, W=INDOOR,
      L=LAMP, G=G_COOL, label="£1,007,940", frm="still", v=(
          "a pen writes a long figure into a bank ledger under a lamp.",
          "a rubber stamp comes down hard on the page; ink spreads.",
          "the ledger is closed and slid into a drawer; the lamp flickers.",
          "static macro, slight push in",
          "realistic pen and stamp movement, paper texture",
          "pen scratching, a heavy stamp thud, rain on glass")),
], tag="london")
B("ఆ డబ్బు వెళ్లింది... అదే బ్యాంక్‌లోని పాకిస్తాన్ హైకమిషనర్ ఖాతాలోకి.",
  "Aa dabbu vellindhi... adhe banklooni Pakistan High Commissioner khaathaaloki.", 5, [
    S("two old bank ledgers side by side, an arrow of red ink running from one to the other", "the money moves",
      "brass paper clips, a clerk's spectacles", "top-down, 50 mm lens", Sx=LONDON, W=INDOOR, L=LAMP, G=G_COOL,
      label="PAKISTAN HIGH COMMISSIONER", te="పాకిస్తాన్ ఖాతా"),
], reveal=True, tag="london")
B("నిజాం ప్రభుత్వం అనుమతి లేకుండానే ఇది జరిగిందని, మన విదేశాంగ శాఖ పార్లమెంట్‌లో చెప్పింది.",
  "Nizam prabhuthvam anumathi lekundaane idhi jarigindhani, mana videshaanga shaakha Parliamentlo cheppindhi.",
  5, [
    P("Parliament House New Delhi"),
], tag="london")
B("ఆ డబ్బు కోసం లండన్ కోర్టుల్లో, దాదాపు ఏడు దశాబ్దాలు కేసు నడిచింది.",
  "Aa dabbu kosam London courtullo, dhaadhaapu edu dhashaabdhaalu case nadichindhi.", 5,
  scene=MAP([(HYD, "హైదరాబాద్", 0.4), (LONDON_LL, "లండన్", 1.8)], [[-12.0, 5.0], [92.0, 58.0]],
            [(HYD, LONDON_LL, 1.0)]), tag="case")
B("వడ్డీతో పెరిగి, టూ థౌజండ్ ఎయిట్ నాటికి అది ముప్పై రెట్లకు పైగా అయింది.",
  "Vaddeetho perigi, two thousand eight naatiki adhi muppai retlaku paigaa ayindhi.", 5, [
    S("a mountain of old pound-sterling banknotes and coins growing in a bank vault, lit by a desk lamp",
      "the money grows", "banknotes without readable text, coin bags, ledgers", "slow crane up, 35 mm lens",
      Sx=LONDON, W=INDOOR, L=LAMP, G=G_COOL, label="30X", te="ముప్పై రెట్లు"),
], tag="case")
B("అది హైదరాబాద్‌కు ఆయుధాల కోసం ఇచ్చిన డబ్బు అని, పాకిస్తాన్ కోర్టులో వాదించింది.",
  "Adhi Hyderabadku aayudhaala kosam ichchina dabbu ani, Pakistan courtlo vaadhinchindhi.", 5, [
    S("a barrister in a wig and black gown standing to argue in a London courtroom, seen from behind",
      "the argument", "stacks of files, a lectern, green leather benches", "medium shot, 50 mm lens",
      P="an English barrister in wig and gown, seen from behind", Sx="a modern London High Court room",
      W=INDOOR, L=WINDOW, G=G_COOL, label="ARMS FOR MONEY?", te="ఆయుధాల డబ్బా?"),
], tag="arms_arg")
B("చివరికి టూ థౌజండ్ నైన్టీన్‌లో, లండన్ హైకోర్టు తీర్పు ఇచ్చింది.",
  "Chivariki two thousand nineteenlo, London High Court theerpu ichchindhi.", 5, [
    P("Rolls Building London High Court"),
], tag="case")
B("ఆ డబ్బు నిజాందే. ఆయన వారసులకు, భారత్‌కు చెందుతుంది. పాకిస్తాన్ ఉత్త చేతులతో వెళ్లింది.",
  "Aa dabbu Nizamdhe. Aayana vaarasulaku, Bhaarathku chendhuthundhi. Pakistan uththa chethulatho vellindhi.", 5, [
    S("an English judge's gavel resting on a closed judgment file in a modern London courtroom", "the verdict",
      "wood panelling, a water jug, legal books", "close-up, 50 mm lens",
      Sx="a modern London High Court room", W=INDOOR, L=WINDOW, G=G_COOL, label="2019 VERDICT",
      te="లండన్ తీర్పు"),
], reveal=True, tag="case")
B("మరి నిజాం దగ్గర మిగిలిన బంగారం సంగతేంటి? అక్కడో పెద్ద అబద్ధం దాగుంది.",
  "Mari Nizam dhaggara migilina bangaaram sangathenti? Akkado peddha abaddham dhaagundhi.", 5, [
    S("a pile of old gold coins and bars spilling from an iron box onto a dark floor", "gold in question",
      "a broken lock, dust, a lantern", "low angle close-up, 50 mm lens", Sx=VAULTR, W=INDOOR, L=LAMP,
      G=G_DARK),
])

# ================================================================ 6 THE GOLD MYTH AND THE END
CUR.update(P=NOBODY, S=PALACE, W=INDOOR, L=LAMP, G=G_SEPIA)
B("సోషల్ మీడియాలో నిజాం గురించి, ఒక కథ తరచూ కనిపిస్తుంది.",
  "Social medialo Nizam gurinchi, oka katha tharachoo kanipisthundhi.", 6, [
    S("a smartphone screen glowing in the dark with a viral post of gold coins, likes and shares rising",
      "a viral story", "blurred hearts and share icons, no readable text, a hand holding the phone",
      "close-up, 50 mm lens", P="a young Indian man's hand", Sx="a dark bedroom at night", L="phone glow",
      G=G_COOL, avoid=AVOID.replace("modern cars or phones, ", "")),
], tag="goldmyth")
B("నైన్టీన్ సిక్స్టీ ఫైవ్ యుద్ధం తర్వాత, నిజాం ఐదు వేల కిలోల బంగారం దానం చేశారని.",
  "Nineteen sixty five yuddham tharvaatha, Nizam aidhu vela kilola bangaaram dhaanam chesaarani.", 6, [
    S("dozens of iron boxes of gold being loaded onto army trucks at a palace gate, as in a legend",
      "the legend of the gold", "boxes, ropes, a crowd watching from afar", "wide shot, 28 mm lens",
      P="1960s Indian soldiers and palace staff seen from behind", Sx=STREET, W=DRY, L=SUN, G=G_SEPIA,
      label="5,000 KG?", te="ఐదు వేల కిలోలు?"),
], tag="goldmyth")
B("బంగారం ఇచ్చి, ఖాళీ పెట్టెలు మాత్రం తిరిగి అడిగారని కూడా ఆ కథ చెబుతుంది.",
  "Bangaaram ichchi, khaali pettelu maathram thirigi adigaarani kooda aa katha chebuthundhi.", 6, [
    S("a stack of empty wooden boxes with iron corners on a palace verandah", "only the boxes back",
      "open lids, straw packing, dust", "medium shot, 50 mm lens", Sx=STREET, W=DRY, L=SUN),
], tag="goldmyth")
B("కానీ ద హిందూ పత్రిక ఆర్‌టీఐ వేసి అడిగితే... లెక్క తప్పింది.",
  "Kaani The Hindu pathrika RTI vesi adigithe... lekka thappindhi.", 6, [
    S("an RTI reply letter on a desk next to a stack of old newspapers", "the reply", "a government seal, a "
      "pen, newspapers without readable text", "top-down, 50 mm lens", Sx="a newspaper office desk",
      L=WINDOW, G=G_COOL),
], reveal=True, tag="goldmyth")
B("అలాంటి దానం గురించి సమాచారమే లేదని, ప్రధాని కార్యాలయం జవాబు ఇచ్చింది.",
  "Alaanti dhaanam gurinchi samaachaarame ledhani, Pradhaani kaaryaalayam javaabu ichchindhi.", 6,
  scene=DOC("The truth about the Nizam and his gold", "The Hindu, 11 Nov 2018",
            "RTI BUSTS THE 5,000 KG MYTH",
            ["The Prime Minister's Office, under which the National Defence Fund functions, responded to this "
             "reporter's RTI query that it has no information of any such donation.",
             "In fact, the Nizam invested 4.25 lakh grams (425 kg) of gold in the National Defence Gold Scheme, "
             "floated in October 1965 with a generous 6.5% interest"],
            "the Nizam invested 4.25 lakh grams (425 kg) of gold"),
  callout="425 కిలోలు", sub="5,000 కాదు", tag="goldmyth")
B("నిజానికి ఆయన పెట్టింది నాలుగు వందల ఇరవై ఐదు కిలోలు. అది కూడా దానం కాదు.",
  "Nijaaniki aayana pettindhi naalugu vandhala iravai aidhu kilolu. Adhi kooda dhaanam kaadhu.", 6, [
    S("a modest pile of old gold coins and mohurs on a government counter, a clerk weighing them",
      "the real amount", "a brass weighing scale, receipts, ink stamps", "close-up, 50 mm lens",
      P="a 1960s Indian bank clerk's hands", Sx="a 1965 government bank counter", L=WINDOW, G=G_SEPIA,
      label="425 KG"),
], tag="goldmyth")
B("ఆరున్నర శాతం వడ్డీ వచ్చే గోల్డ్ బాండ్‌లో, పెట్టుబడిగా పెట్టారు.",
  "Aarunnara shaatham vaddee vachche gold bondlo, pettubadigaa pettaaru.", 6, [
    S("an old printed gold bond certificate with an ornate border and a seal", "a bond, not a gift",
      "ornate border, a seal, no readable text", "top-down, 85 mm lens", Sx="a 1965 government office desk",
      L=WINDOW, G=G_SEPIA),
], tag="goldmyth")
B("అంటే ఐదు వేలు కాదు, అందులో పన్నెండో వంతు మాత్రమే.",
  "Ante aidhu velu kaadhu, andhulo pannendo vanthu maathrame.", 6, [
    S("one small heap of gold coins beside a much larger empty outline chalked on a dark floor", "the real share",
      "chalk outline, a lamp, shadows", "high angle, 35 mm lens", Sx=VAULTR, L=LAMP, G=G_DARK),
], tag="goldmyth")
B("నైన్టీన్ సిక్స్టీ ఫైవ్ డిసెంబర్‌లో ప్రధాని లాల్ బహదూర్ శాస్త్రి హైదరాబాద్ వచ్చారు. ఆ పెట్టుబడికి నిజాంను మెచ్చుకున్నారు.",
  "Nineteen sixty five Decemberlo Pradhaani Lal Bahadur Shastri Hyderabad vachchaaru. Aa pettubadiki Nizamnu mechchukunnaaru.",
  6, [
    S("a 1960s airport tarmac in Hyderabad, a small crowd and officials greeting a visiting dignitary, seen from afar",
      "the Prime Minister arrives", "a propeller plane, garlands, white caps", "wide shot, 35 mm lens",
      P="1960s Indian officials in white kurtas and Gandhi caps, at a distance, no faces",
      Sx="Begumpet airport in the 1960s", W=DRY, L=SUN, G=G_SEPIA),
], tag="goldmyth")
B("అప్పట్లో దాని విలువ, దాదాపు యాభై లక్షల రూపాయలు.",
  "Appatlo dhaani viluva, dhaadhaapu yaabhai lakshala roopaayalu.", 6, [
    P("Lal Bahadur Shastri Hyderabad 1965"),
], tag="goldmyth")
B("నైన్టీన్ సిక్స్టీ సెవెన్, ఫిబ్రవరి ట్వెంటీ ఫోర్త్. ఉస్మాన్ అలీ ఖాన్ కన్నుమూశారు.",
  "Nineteen sixty seven, February twenty fourth. Osman Ali Khan kannumoosaaru.", 6, [
    S("an empty plain wooden chair by a window in a bare palace room, an old Rumi cap resting on it",
      "an empty chair", "a folded sherwani, a walking stick, dust in the light", "medium shot, 50 mm lens",
      Sx=PALACE, L=WINDOW, G=G_SEPIA, label="1886-1967"),
    P("King Kothi Palace Hyderabad", cue="కన్నుమూశారు"),
], tag="death")
B("అదే రోజు ఆయన మనవడు ముకర్రమ్ జా, ఎనిమిదో నిజాంగా వారసుడయ్యారు.",
  "Adhe roju aayana manavadu Mukarram Jah, enimidho Nizamgaa vaarasudayyaaru.", 6, [
    P("Mukarram Jah"),
], tag="death")
B("ఒక్క మాటలో చెప్పాలంటే, ఆయన అసలు ఆస్తి ఎంత? ఈ రోజుకీ ఎవరికీ తెలియదు.",
  "Okka maatalo cheppaalante, aayana asalu aasthi entha? Ee rojukee evarikee theliyadhu.", 6, [
    S("a dark archive room with endless shelves of bundled files and ledgers, one lamp on a table", "unanswered",
      "dust, red tape bundles, an open ledger with smudged figures", "wide slow dolly, 24 mm lens",
      Sx="a dim old records room", L=LAMP, G=G_DARK),
], tag="estimates")
B("టైమ్ వేసింది ఒక అంచనా. తర్వాత వచ్చిన అంకెలన్నీ కూడా అంచనాలే.",
  "Time vesindhi oka anchanaa. Tharvaatha vachchina ankelannee kooda anchanaale.", 6,
  scene=CHECK("WHAT WE KNOW", [("టైమ్ 1937: ఒక అంచనా", True, 0.6), ("జాకబ్ వజ్రం: మ్యూజియంకు", True, 1.6),
                               ("5,000 కిలోల దానం: మిత్", False, 2.6), ("ఉస్మాన్ సాగర్: ఇప్పటికీ ఉంది", True, 3.4)]),
  tag=["estimates", "goldmyth", "news2026"])
B("కానీ ఆయన కట్టించిన చెరువులు, ఆ యూనివర్సిటీ... ఇవి లెక్కకు అందవు.",
  "Kaani aayana kattinchina cheruvulu, aa university... ivi lekkaku andhavu.", 6, [
    F("sunset lake india", "Osman Sagar sunset"),
    P("Osmania University Arts College", cue="యూనివర్సిటీ"),
], tag="foundation")
B("చెప్పులో దాచిన వజ్రం మ్యూజియంకు చేరుతోంది. ఆ పాత కారు కథ, టైమ్ పత్రికలో మిగిలింది.",
  "Cheppulo dhaachina vajram museumku cheruthondhi. Aa paatha kaaru katha, Time pathrikalo migilindhi.", 6, [
    S("a huge diamond glowing alone in a lit glass case in a dark museum, a faint reflection of an old car in the "
      "glass", "the diamond's last home", "black velvet, a soft spotlight, dust motes",
      "slow push in, 85 mm lens", Sx=MUSEUM, L=SPOT, G=G_DARK, hero=True, frm="still", v=(
          "a huge diamond sits alone in a glass case in a dark museum; a spotlight falls on it.",
          "the camera pushes in; rainbow sparks dance across the glass and the black walls.",
          "a faint reflection of an old car with a gilt dome passes across the glass and fades.",
          "slow push in",
          "realistic light refraction, still diamond, soft reflections",
          "a quiet museum hum, a soft piano note")),
], tag=["news2026", "paperweight", "rolls"])
B("మీరైతే ఏమంటారు? ఆయన పిసినారా, పొదుపరా? కామెంట్‌లో చెప్పండి.",
  "Meeraithe emantaaru? Aayana pisinaaraa, podhuparaa? Commentlo cheppandi.", 6, [
    P("Mir Osman Ali Khan Nizam of Hyderabad"),
])
B("చరిత్ర దాచిన ఇలాంటి నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Charithra dhaachina ilaanti nijaala kosam, subscribe chesukondi.", 6, [
    F("charminar hyderabad sunset", "Charminar sunset"),
])

# ================================================================ PROOF TABLE
TIME1 = "https://content.time.com/time/subscriber/article/0,33009,770599,00.html"
TIME2 = "https://content.time.com/time/subscriber/article/0,33009,770599-2,00.html"
TIME3 = "https://content.time.com/time/subscriber/article/0,33009,770599-3,00.html"
TIME4 = "https://content.time.com/time/subscriber/article/0,33009,770599-4,00.html"
TIME5 = "https://content.time.com/time/subscriber/article/0,33009,770599-5,00.html"
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1565100"
LS2000 = "https://archive.org/details/eparlib.nic.in.409994"
LS2008 = "https://archive.org/details/eparlib.nic.in.566912"
LS2008N = "https://eparlib.nic.in/handle/123456789/566912"
LS2001 = "https://archive.org/details/eparlib.nic.in.406753"
LS1991 = "https://archive.org/details/eparlib.nic.in.17346"
LS2008Z = "https://archive.org/details/eparlib.nic.in.732717"
EWHC = "https://caselaw.nationalarchives.gov.uk/ewhc/ch/2019/2551"
MODHYD = "https://archive.org/details/modernhyderabadd00lawjuoft"
OU = "https://www.osmania.ac.in/aboutus-originandhistory.php"
HINDU = "https://www.thehindu.com/news/cities/Hyderabad/the-truth-about-the-nizam-and-his-gold/article25464770.ece"
FACTLY = ("https://factly.in/nizam-did-not-donate-5000-kg-of-gold-and-modi-did-not-transfer-280-kg-of-the-countrys-"
          "gold-for-collateral")
DFRAC = ("https://dfrac.org/en/2021/11/29/fact-check-did-nizam-mir-osman-ali-really-donate-5000-kgs-of-gold-to-fund-"
         "the-war-against-china")
PRINT = ("https://theprint.in/india/nizams-jewels-now-in-rbi-vaults-to-be-on-display-at-yuge-yugeen-bharat-museums-"
         "first-gallery/3100452/")
BS = ("https://www.business-standard.com/article/pti-stories/jewellery-collection-of-nizams-of-hyderabad-to-be-put-"
      "on-display-at-national-museum-119021800962_1.html")
TNM = "https://www.thenewsminute.com/telangana/tracing-life-and-legacy-hyderabads-last-nizam-who-died-50-years-ago-57706"
TBS = "https://www.tbsnews.net/node/180340"
QUINT = ("https://www.thequint.com/lifestyle/art-and-culture/mysterious-story-jacob-diamond-jeweller-alexander-jacob-"
         "sixth-nizam-of-hyderabad-calcutta-british-raj")
LHI = "https://livehistoryindia.com/story/cover-story/diamond-in-a-shoe-the-jacob-diamond"
LHIMUSI = "https://livehistoryindia.com/story/cover-story/musi-flood"
IRISH = ("https://www.irishtimes.com/news/world/uk/indian-prince-s-descendants-can-claim-fortune-from-uk-bank-after-"
         "70-years-1.4038222")
WISC = "https://search.library.wisc.edu/digital/AJ4CWCGBOERG6A87/text/AGYNJRSXCZMSRA8Z"


def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("TIME's cover story of 22 Feb 1937 called the Nizam of Hyderabad, Mir Osman Ali Khan, 'The Richest Man in the "
      "World', on the Silver Jubilee of his reign.", ["time_cover"], "fact", [TIME1, TBS, TNM],
      "celebrated the Silver Jubilee of \"The Richest Man in the World,\" Lieut. General His Exalted Highness Sir Mir "
      "Osman Ali Khan, the Nizam of Hyderabad & Berar."),
    C("He became Nizam in 1911 at 25, after his father's death; 1937 was his Silver Jubilee (25 years).",
      ["accession"], "fact", [TIME1, TNM, TBS],
      "Mir Osman Ali Khan ascended the throne on August 11, 1911, after the death of his father ... He was 25 at the "
      "time."),
    C("Hyderabad was about the size of the United Kingdom, with 15,000,000 subjects, about 90% Hindu (TIME 1937).",
      ["size"], "fact", [TIME1, TBS],
      "Hyderabad which is about the size of the United Kingdom ... while about 90% of his 15,000,000 subjects are "
      "Hindus"),
    C("TIME's 1937 estimates: capital about $1.4 billion, jewels $150 million, $250 million in gold bars, about "
      "$5,000 daily income; nobody had counted it, these are estimates.", ["time_money"], "fact", [TIME2, TBS],
      "$5,000 is his approximate daily income, his jewels have an estimated value of $150,000,000, he reputedly has "
      "salted down $250,000,000 in gold bars and his capital totals some $1,400,000,000"),
    C("The belief that Golconda's mines made him rich: TIME says the mines were exhausted long ago and Golconda was "
      "a diamond-cutting centre (a market, not a mine).", ["golconda"], "debunked", [TIME2, WISC],
      "Poesy aside, the Mines of Golconda have yielded diamonds in only trifling quantity and were exhausted long "
      "ago. What fooled early English travelers was the fact that Golconda was long one of India's chief centres of "
      "diamond cutting"),
    C("The Nizams descend from the Mughal viceroy of the Deccan (TIME: 'a descendant of the last Mogul Viceroy').",
      ["dynasty"], "fact", [TIME1, TBS],
      "his exalted Highness the Nizam is a Mohammedan (a descendant of the last Mogul Viceroy)"),
    C("Correspondents were frustrated as he kept paring down the Jubilee Durbar budget.", ["budget"], "fact",
      [TIME3, TNM],
      "Attempts by correspondents to get advance stories on the Nizam's Jubilee drove them frantic as His Exalted "
      "Highness kept paring down his Durbar budget."),
    C("One elephant was enough for him, and he wondered whether he needed to ride one at all (TIME).", ["elephant"],
      "legend", [TIME3, TBS],
      "one elephant has always seemed enough to the Nizam ... Of late he has given careful thought to whether the "
      "World's Richest Man need ride an elephant at all."),
    C("His Jubilee car was a 26-year-old Rolls-Royce run only 300 miles; the railway shops were told to spend no "
      "more than $500 on new fenders and a gilt-domed throne top (TIME).", ["rolls"], "fact", [TIME3, TIME4, TBS],
      "spend not a penny more than $500 putting streamlined fenders on a Rolls-Royce which gives only eight miles to "
      "the gallon and so has been run but 300 miles by His Exalted Highness during its career of 26 years"),
    C("At the Jubilee he wore no ornament, an ordinary suit and a simple turban, and prostrated himself with his "
      "subjects at the Great Mosque.", ["plain"], "fact", [TIME4, TNM],
      "the Nizam of Hyderabad on his Rolls Throne wore not a single ornament or diadem ... His Exalted Highness wore "
      "an ordinary suit and simple turban."),
    C("Stories (not proven): he refused to pay 6 cents for ice cream; his worn clothes were cut down for younger "
      "family members.", ["icecream"], "legend", [TIME2, TBS],
      "The Nizam of Hyderabad is supposed to have once refused to pay 6¢ for a dab of ice cream ... In Sunday "
      "supplements he is said to have his worn clothing cut down"),
    C("TIME's own verdict: he was 'just about as tight & loose with his money as the poorer John D. Rockefellers'.",
      ["rockefeller"], "fact", [TIME2, TBS],
      "In fact the World's Richest Man is just about as tight & loose with his money as the poorer John D. "
      "Rockefellers."),
    C("Subjects had to bring a cash present to be received; Jubilee cash gifts were expected to total at least "
      "$1,000,000 (TIME).", ["nazar"], "legend", [TIME2, TIME5],
      "never to receive one of his subjects, no matter how poor, unless the subject brings a cash present ... The "
      "cash Silver Jubilee gifts to the Nizam of Hyderabad, by his subjects were expected this week to total at "
      "least $1,000,000."),
    C("The story of the Jacob ('Imperial') diamond: sold to the sixth Nizam by Alexander Malcolm Jacob, a fraud case "
      "in Calcutta that ruined Jacob, the 'unlucky' stone hidden in a shoe and found by Osman Ali Khan after 1911 "
      "(told as the story it is).", ["jacob_story"], "legend", [PRINT, QUINT, LHI],
      "a court in Calcutta issued a warrant for Jacob's arrest because Nizam Mahboob Khan had accused Jacob of "
      "fraud. This ruined Jacob's reputation"),
    C("Osman Ali Khan is said to have used the Jacob diamond as a paperweight.", ["paperweight"], "legend",
      [PRINT, QUINT, TBS],
      "It includes the 184.75-carat Jacob diamond, which the last Nizam, Mir Osman Ali Khan, is said to have used as "
      "a paperweight."),
    C("The Jacob diamond weighs 184.75 carats, almost double the size of the Kohinoor in its present shape.",
      ["jacob_size"], "fact", [PIB, BS, PRINT],
      "the Imperial diamond now known as Jacob diamond, weighing 184.75 carats ... It is almost double the size of "
      "Kohinoor Diamond (in the present shape)."),
    C("The collection includes Golconda diamonds, Colombian emeralds and Basra pearls; 173 jewels in all, now in RBI "
      "custody.", ["jewels173"], "fact", [PIB, PRINT, BS],
      "rare collection comprising 173 precious jewels and jewellery items ... diamonds from the celebrated mines of "
      "Golconda and Colombian emeralds predominate ... pearls from Basra"),
    C("The jewels stayed with two trusts the Nizam formed in 1951-52, in the vaults of Hong Kong Bank.", ["trusts"],
      "fact", [PIB, BS],
      "\"H.E.H. Nizam Jewellery Trust\" and \"H.E.H. Nizam Supplemental Jewellery Trust\" formed by the last Nizam "
      "Mir Osman All Khan in 1951-1952 ... in the vaults of Hong Kong Bank."),
    C("After a prolonged legal battle the Government of India bought the collection in 1995 for Rs 218 crore.",
      ["bought1995"], "fact", [PIB, BS, PRINT],
      "purchased in 1995 by the Government of India at a cost of Rs. 218 Crore ... after a prolonged legal battle"),
    C("During the litigation the Supreme Court expressed the view that the public should be able to see the jewels.",
      ["sc_view"], "fact", [LS2000, PIB],
      "the Supreme Court expressed the view that these items will become public property after their acquisition "
      "and therefore, the public should have a chance of viewing the heritage"),
    C("The jewels were shown at the National Museum, New Delhi, in 2001, 2007 and 2019.", ["shows"], "fact",
      [PIB, BS],
      "The first exhibition was held in 2001 ... The second exhibition was held from 26 Sept-30th December 2007."),
    C("News peg: ThePrint (17 Nov 2026) reports the jewels will be shown in the first gallery of the Yuge Yugeen "
      "Bharat museum, expected to open in 2027 (a reported plan).", ["news2026"], "legend", [PRINT, PIB],
      "Jewels of the Nizams of Hyderabad, held in the Reserve Bank of India vaults, will be among more than a "
      "thousand adornments on display in the first gallery of the Yuge Yugeen Bharat museum"),
    C("The 1908 Musi flood was the worst in at least 75 years; Visvesvaraya advised two flood reservoirs above the "
      "city.", ["flood1908", "visvesvaraya"], "fact", [MODHYD, LHIMUSI],
      "After the terrible flood of 1908, which was the highest and most disastrous that had occurred in Hyderabad "
      "for at least three-quarters of a century ... engaged the services of Mr. M. Visvesvaraya"),
    C("The Nizam laid the foundation stone himself and accepted that the reservoir be named after him (Osman "
      "Sagar, Gandipet), asking that it also supply drinking water.", ["foundation"], "fact", [MODHYD, LHIMUSI],
      "to-day I personally lay the foundation stone of the new reservoir of my capital ... be called hereafter by "
      "my name."),
    C("Osman Sagar and Himayat Sagar, the two reservoirs, protect the city from floods.", ["reservoirs"], "fact",
      [MODHYD, LHIMUSI, TBS],
      "on Sir Visvesvaraya's proposal, two reservoir dams - Osman Sagar and Himayat Sagar - were built in 1920 and "
      "1927"),
    C("Osmania University was established by a Firman of 26 April 1917, with Urdu as the medium of instruction.",
      ["osmania"], "fact", [OU, TNM],
      "on 26th April, 1917 when a Firman was issued for the establishment of the University ... the medium of "
      "instruction of the University was 'Urdu'"),
    C("Electricity and railways were modernised; a power station; he promised communal radio sets to every town "
      "and village.", ["power"], "fact", [TIME5, TNM],
      "modernization of the Hyderabad State Railways and the still somewhat novel issues raised by electricity ... "
      "the Nizam has promised communal radio sets to every town and village."),
    C("TIME: during the World War he gave Britain some $100,000,000 cash.", ["war_gift"], "legend", [TIME1, TIME4],
      "during the World War, the dry, grave \"Richest Man in the World\" contributed to Britain some $100,000,000 "
      "cash plus untold supplies"),
    C("The Nizam held the official title 'Faithful Ally' of the British Crown.", ["ally"], "fact", [TIME1, TBS],
      "the Nizam now has the official status of \"Faithful Ally.\""),
    C("TIME lists gifts to the academy named after Tagore and to Quetta earthquake victims.", ["donations"],
      "legend", [TIME1],
      "$12,000 to victims of the Quetta earthquake and an additional $9,000 to the academy named after Indian Poet "
      "Sir Rabindranath Tagore"),
    C("The jewels date from the 18th to the early 20th century (PIB).", ["jewels_age"], "fact", [PIB, BS],
      "rare and precious gems and jewels belonging to the period ranging from 18th century to the early 20th "
      "century"),
    C("In August 1948 Hyderabad took its dispute with India to the UN Security Council.", ["un"], "fact",
      [EWHC, IRISH],
      "On 24 August 1948, the Secretary-General of the United Nations passed on to the Security Council of the "
      "United Nations a communication he (the Secretary-General) had received from Zahir Ahmed"),
    C("Pakistan argued in the London case that the money was payment for arms for Hyderabad (the 'Arms for Money "
      "Argument'); the court rejected its claim.", ["arms_arg"], "fact", [EWHC, IRISH],
      "it was suggested that the circumstances in which the Hyderabad Government Account and the Second Account "
      "were set up and operated suggested a close connection with the clandestine supply of arms to Hyderabad"),
    C("India became independent in August 1947; the Nizam resisted joining India and wanted Hyderabad independent.",
      ["indep", "refused"], "fact", [EWHC, IRISH],
      "from the appointed day (15 August 1947) to the end of Operation Polo, when the Nizam submitted to Indian "
      "forces, Hyderabad was a foreign state in the eyes of Her Majesty's Government"),
    C("Operation Polo ('police action') took place 13-18 Sept 1948; fighting ended officially after four and a half "
      "days.", ["polo"], "fact", [EWHC, LS2008Z, IRISH],
      "Operation Polo took place between 13 and 18 September 1948. ... Four and a half days after the Indian Army "
      "had crossed the Hyderabad border"),
    C("On 17 Sept 1948 the Nizam broadcast that he had ordered a cease fire.", ["broadcast"], "fact", [EWHC, IRISH],
      "However, I have ordered a cease fire to my troops"),
    C("On 20 Sept 1948 GBP 1,007,940 moved from the Hyderabad Government's account at Westminster Bank, London, to "
      "the Pakistan High Commissioner's account, without the consent of the Nizam's Government (MEA in Lok Sabha).",
      ["london"], "fact", [LS2008, EWHC, IRISH],
      "On 20th September 1948 an amount of over one million Pound Sterling (1,007,940 Pound Sterling and 9 "
      "Shillings) ... was transferred into an account in the name of the then High Commissioner of Pakistan in "
      "London. The transfer was without the consent of the Nizam's Government."),
    C("The case lasted about seven decades; by Jan 2008 the fund stood at GBP 31.97 million (over 30 times); on 2 "
      "Oct 2019 the London High Court held the Nizam was entitled and the Princes and India may have it paid out.",
      ["case"], "fact", [LS2008N, EWHC, IRISH],
      "Nizam VII was beneficially entitled to the Fund and those claiming in right of Nizam VII - the Princes and "
      "India - are entitled to have the sum paid out to their order."),
    C("The popular story that the Nizam gave 5,000 kg of gold in 1965 (and asked only for the boxes back) is a "
      "myth: the PMO had no record; he invested 425 kg in the National Defence Gold Scheme at 6.5%, valued at "
      "about Rs 50 lakh (The Hindu, RTI).", ["goldmyth"], "legend", [HINDU, FACTLY, DFRAC],
      "In fact, the Nizam invested 4.25 lakh grams (425 kg) of gold in the National Defence Gold Scheme, floated in "
      "October 1965 with a generous 6.5% interest"),
    C("He died on 24 Feb 1967; his grandson Mukarram Jah (Mir Barkat Ali Khan) succeeded him that day as the "
      "eighth Nizam.", ["death"], "fact", [LS1991, EWHC, TNM],
      "Nawab Mir Barkat Ali Khan, the eldest male descendant in the direct male line, succeeded him on 24.2.1967."),
    C("Every figure for his total wealth is an estimate (TIME 1937; later figures differ).", ["estimates"], "fact",
      [TIME2, TBS],
      "his jewels have an estimated value of $150,000,000 ... a fortune estimated at $2 billion in the early 1940s"),
]

board = {
    "topic": "Nizam Mir Osman Ali Khan: TIME's 1937 richest man, the Jacob diamond paperweight and his thrift",
    "category": "richest",
    "angle": "the man TIME called the richest in the world rode a 26-year-old Rolls-Royce and is said to have used a "
             "diamond twice the size of today's Kohinoor as a paperweight: TIME's own estimates, the thrift stories "
             "and TIME's verdict on them, the Jacob diamond in the shoe, the 173 jewels bought in 1995, the 1908 "
             "flood and Osman Sagar, Osmania University, Operation Polo and the London bank money, and the 5,000 kg "
             "gold myth",
    "title": "చెప్పులో దాచిన వజ్రం! | The Nizam: World's Richest Man Who Lived Like a Miser",
    "thumbnail_text": "ప్రపంచ కుబేరుడు|పిసినారా?!",
    "thumbnail_visual": "a giant blazing diamond the size of a lemon sitting as a paperweight on a messy pile of "
                        "old palace files on a plain teak desk, rainbow sparks everywhere; one clear mystery detail: "
                        "an old torn leather shoe beside it with a dirty cloth spilling out; behind, a silhouette of "
                        "an elderly man in a Rumi cap seen only from behind at a window; gold and deep emerald, hard "
                        "window light, saturated",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "రూ.218 కోట్ల|నగలు ఎక్కడ?!",
         "visual": "an open iron treasure chest overflowing with emerald necklaces, ruby turban jewels and one huge "
                   "diamond glowing in a dark vault, a single lantern"},
        {"text": "5000 కిలోల|బంగారం అబద్ధం?!",
         "visual": "dozens of iron boxes spilling gold coins on a palace verandah, a big red question mark of light "
                   "over them, dramatic sunset"},
    ],
    "description": [
        "నైన్టీన్ థర్టీ సెవెన్‌లో టైమ్ పత్రిక హైదరాబాద్ ఏడో నిజాం మీర్ ఉస్మాన్ అలీ ఖాన్‌ను ప్రపంచంలోనే అత్యంత "
        "ధనవంతుడు అంది. కానీ ఆయన ఇరవై ఆరేళ్ల పాత రోల్స్ రాయిస్‌లో తిరిగారు, కోహినూర్ కంటే రెండింతలు పెద్ద "
        "జాకబ్ వజ్రాన్ని పేపర్‌వెయిట్‌గా వాడారని చెబుతారు.",
        "టైమ్ పత్రిక అంచనాలు, పిసినారి కథలు (టైమ్ తీర్పుతో సహా), చెప్పులో దాచిన వజ్రం, రెండు వందల పద్దెనిమిది "
        "కోట్లకు భారత ప్రభుత్వం కొన్న నూట డెబ్బై మూడు నగలు, మూసీ వరద తర్వాత కట్టిన ఉస్మాన్ సాగర్, ఉస్మానియా "
        "యూనివర్సిటీ, ఆపరేషన్ పోలో, లండన్ బ్యాంక్ కేసు, ఐదు వేల కిలోల బంగారం మిత్... అన్నీ ఆధారాలతో.",
        "In 1937 TIME called Mir Osman Ali Khan, the last Nizam of Hyderabad, 'The Richest Man in the World' and "
        "estimated his capital at $1.4 billion, yet he rode a 26-year-old Rolls-Royce. This documentary covers the "
        "thrift stories, the 184.75-carat Jacob diamond said to have been his paperweight, the 173 jewels India "
        "bought for Rs 218 crore in 1995, Osman Sagar and Osmania University, Operation Polo and the London bank "
        "fund decided in 2019, and the busted myth of 5,000 kg of donated gold. Every wealth figure is an estimate. "
        "Strongest sources: TIME, 'Hyderabad: Silver Jubilee Durbar' (22 Feb 1937); PIB, Ministry of Culture (18 "
        "Feb 2019); Lok Sabha answers of 2000 and 2008 (Parliament Digital Library); High Court of England and "
        "Wales [2019] EWHC 2551 (Ch); The Hindu (11 Nov 2018).",
    ],
    "tags": ["Nizam of Hyderabad", "Mir Osman Ali Khan", "richest man in the world", "Jacob diamond",
             "Nizam jewels", "Hyderabad history Telugu", "Nizam history Telugu", "Osman Sagar", "Osmania University",
             "Operation Polo", "TIME magazine 1937", "Telugu documentary", "Telugu facts", "richest Indian ever",
             "Nizam gold myth"],
    "chapters": ["ప్రపంచ కుబేరుడు", "టైమ్ పత్రిక లెక్కలు", "పిసినారి కథలు", "చెప్పులో వజ్రం",
                 "నగరాన్ని కట్టిన డబ్బు", "1948: సీన్ రివర్స్", "బంగారం మిత్, చివరి రోజు"],
    "sources": [
        {"title": "TIME, 'HYDERABAD: Silver Jubilee Durbar', 22 Feb 1937", "url": TIME1},
        {"title": "PIB (Ministry of Culture): Nizam's jewels exhibition, 18 Feb 2019", "url": PIB},
        {"title": "Lok Sabha USQ 630, 22.10.2008: Transfer of money by Nizam of Hyderabad", "url": LS2008},
        {"title": "Lok Sabha USQ 863, 28.07.2000: Nizam Jewellery", "url": LS2000},
        {"title": "High Court of England and Wales, [2019] EWHC 2551 (Ch)", "url": EWHC},
        {"title": "Modern Hyderabad (Deccan), 1914 (archive.org)", "url": MODHYD},
        {"title": "Osmania University: Origin and History", "url": OU},
        {"title": "The Hindu: The truth about the Nizam and his gold (2018)", "url": HINDU},
        {"title": "ThePrint: Nizam's jewels to be on display at Yuge Yugeen Bharat museum (2026)", "url": PRINT},
    ],
    "comment": "నిజాం పిసినారా, పొదుపరా? మీ అభిప్రాయం కామెంట్‌లో చెప్పండి.",
    "characters": {
        "jeweller": "a European gem and antique dealer of the 1890s in India (a role, not a portrait of anyone): a "
                    "man in his 40s, pale skin tanned by the sun, a dark trimmed moustache and short wavy hair, a "
                    "dark three-piece wool suit, a gold watch chain, a high white collar, a jeweller's loupe in his "
                    "waistcoat pocket",
    },
    "clip_board": "nizam",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# shorts: the paperweight diamond, the 26-year-old Rolls, the London money, the gold myth
def span(start, lo=72, hi=96):
    """A short = a hook beat plus the beats after it, ~37-49 s of narration (1.95 words/s)."""
    end, w = start, 0
    while end < len(beats) and w + len(beats[end]["narration"].split()) <= hi:
        w += len(beats[end]["narration"].split())
        end += 1
        if w >= lo:
            break
    return {"from": start, "to": end - 1}


def span_to(end, lo=72, hi=96):
    """A short that ENDS on a payoff beat: walk back from it to ~37-49 s of narration."""
    start, w = end, 0
    while start >= 0 and w + len(beats[start]["narration"].split()) <= hi:
        w += len(beats[start]["narration"].split())
        start -= 1
        if w >= lo:
            break
    return {"from": start + 1, "to": end}


pw = next(i for i in TAGS["paperweight"] if "ఊహించండి" in beats[i]["narration"])
verdict = next(i for i in TAGS["case"] if "ఉత్త చేతులతో" in beats[i]["narration"])
rl, gm = TAGS["rolls"][2], TAGS["goldmyth"][0]
board["shorts"] = [
    {**span_to(pw), "title": "చెప్పులో దాచిన వజ్రం! | The diamond hidden in a shoe"},
    {**span(rl), "title": "ప్రపంచ కుబేరుడి పాత కారు! | The richest man's 26-year-old Rolls"},
    {**span_to(verdict), "title": "లండన్ బ్యాంక్‌లో నిజాం డబ్బు! | The Nizam's money in a London bank"},
    {**span(gm), "title": "5000 కిలోల బంగారం నిజమేనా? | The Nizam's 5,000 kg gold myth"},
]

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ytauto.writer import thin_labels  # noqa: E402  (critic T9: labels on 25-35% of beats, never two in a row)

thin_labels(beats)
for b in beats:   # drop the empty label fields thin_labels leaves behind
    for sh in b.get("shots", []):
        if sh.get("label") == "":
            sh.pop("label", None)
            sh.pop("label_te", None)

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "nizam.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos/footage, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
