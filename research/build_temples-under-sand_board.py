"""Builds boards/queue/temples-under-sand.json: Talakadu, the temples under the sand and the queen's curse.

The owner's pick of 2026-12-28 ("The temples that sank under sand, and a queen's curse"; pick_of
2026-12-28:temples-under-sand). Queued script, queue_order 1; the evening routine releases it first.
    python3.13 research/build_temples-under-sand_board.py
    python3.13 -m ytauto.cta boards/queue/temples-under-sand.json      # the mid-video request, after every rebuild

ANGLE: Talakadu on the Kaveri: an old capital under a sand mound, the curse the people blamed (told as a LEGEND,
with the two names and dates the sources give), what the sand did (9-10 feet a year, houses abandoned, people
"deeming it useless to fight against fate"), what lies under it (Ganga capital, Rajarajapura, Kirtinarayana 1117,
the five lingas), and the two scientific answers that still argue: a dam that dried the river bend and let the
monsoon wind blow the sand in (Ganeshaiah 2007; date of the dam DISPUTED) and earthquakes (Roy & Sethumadhav 2014,
DISPUTED). The final reveal: the three "curses" were already visible when the story was told (Ganeshaiah's view).

PROOF FIRST, every source opened in the writing session (2026-12-28):
- Mysore Gazetteer Vol. V (C. Hayavadana Rao, 1930), archive.org full text: the Talkad entry pp. 842-849 (the curse
  "in the original", Rangamma, 1634, the nose-jewel, sand hills a mile long, 9-10 feet a year, the people "deeming it
  useless to fight against fate", casuarinas, the five lingas, Vaidyesvara's 10-foot dvarapalakas, Kirtinarayana
  1117, the Madhavamantri dam and the Koppala manuscript); p. 598-600 (Ganga capital, Rajarajapura, Vishnuvardhana);
  p. 600 (Raja Wodeyar took Seringapatam in 1610).
- K. N. Ganeshaiah, "The Thalakaadu phenomenon: a miracle or an ecological disaster?", Current Science 93(11), 2007,
  pp. 1495-1500 (currentscience.ac.in PDF, a SCAN: read page by page as images, no program can read it, so it is
  never the only source of a quote).
- A. B. Roy and M. S. Sethumadhav, "The 'mystic' sand dune-covered temples of Talakad ... evidence of
  earthquake-related destruction", Current Science 107(2), 2014, pp. 246-254 (text PDF).
- Deccan Chronicle 2 Dec 2013 (Panchalinga Darshan), 4 Dec 2013 (excavations since 1992), 21 Jul 2019 (excavations,
  ASI rebuilt Kirtinarayana 2009-12, dunes mid-17th century); Karnataka Tourism (Govt. of Karnataka); Live History
  India (2019); OneIndia (2006 Panchalinga Darshana); The Hans India (5 Nov 2020, Panchalinga Darshana).
- Not reachable from this session: Deccan Herald (Cloudflare), core.ac.uk, i-scholar.in, web.archive.org,
  Springer, DNA, The News Minute, Quartz. Wikipedia was used for leads only. No real person is shown; the queen,
  the king and soldiers are roles, seen from behind or far away. No living person is named.
Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
from pathlib import Path

SLUG = "temples-under-sand"
ORDER = 1

# ---------------------------------------------------------------- shared look
DUNES = ("pale fine yellow sand dunes beside the wide Kaveri river in southern Karnataka, tall eucalyptus and "
         "casuarina trees, the carved granite top of an old South Indian temple tower showing out of the sand")
TOWN = ("an old South Indian temple town of the 1600s on the Kaveri bank, southern Karnataka: low tiled houses, "
        "granite temple towers, coconut palms, a sandy lane with sand piling against the doors")
RIVER = ("the wide Kaveri river in southern Karnataka at a sharp bend: a pale sandbank on the inner side, a hard dark "
         "rocky bank opposite, coconut palms, a round coracle boat")
WHIRL = ("a deep dark swirling pool in the Kaveri river beside a dark rocky bank in southern Karnataka, foam turning "
         "in one slow circle")
TEMPLE = ("a twelfth-century granite temple of southern Karnataka in Dravidian style: outer walls carved with "
          "miniature towers and pilasters, a flat-roofed pillared porch, a stone-paved courtyard")
SANCTUM = ("a small dim granite sanctum of an old Karnataka Shiva temple: one smooth solid upright pillar with "
           "straight sides and a rounded dome top on a low round stone base, brass oil lamps, flowers")
HOYSALA = ("a Hoysala-style Vishnu temple of 1117 in southern Karnataka half buried in pale sand: a stepped brick "
           "tower above the sanctum, a stone hall with lathe-turned pillars, sand up to the roof")
DIG = ("a 1990s Indian archaeological excavation in deep pale sand: a big square pit, old granite temple walls at the "
       "bottom, wooden ladders, cane baskets of sand, string lines on pegs")
WEIR = ("a long low old weir of rough granite blocks across the wide Kaveri river in southern Karnataka, water "
        "spilling over it, a stone canal head on the bank, palms")
RUIN = ("tumbled dressed granite blocks of a ruined old temple lying helter-skelter on reddish clay and thin pale "
        "sand in southern Karnataka, eucalyptus trees")
COURT = ("a seventeenth-century South Indian royal hall: carved wooden pillars, brass lamps, silk curtains, a low "
         "throne platform")
NOBODY = "no people visible"
QUEEN = ("a seventeenth-century South Indian queen seen only from behind (a role, never a portrait): a deep red silk "
         "saree, gold jewellery, long braided hair with jasmine")
SOLDIERS = ("seventeenth-century South Indian soldiers seen small and far away: white turbans, spears, round "
            "shields, horses")
VILLAGERS = ("Karnataka villagers of the 1600s seen from behind: men in white dhotis and shoulder cloths, women in "
             "cotton sarees, carrying bundles")
WORKERS = ("Indian archaeology workers of the 1990s seen from behind: khaki shirts, white dhotis, cloth caps, "
           "measuring tapes")
PRIEST = "an elderly Karnataka temple priest in a white dhoti, sacred thread, vibhuti lines, seen from behind"

DRY = "hot dry air, a little haze"
WIND = "strong monsoon wind lifting fine sand in streams"
STILL = "still humid air"
INDOOR = "still air inside, dust floating in the light"
STORM = "dark monsoon clouds, gusts of wind"

GOLDEN = "low golden evening sun, long shadows"
DAY = "clear hard daylight"
LAMP = "warm flickering oil-lamp light, deep shadows"
DAWN = "soft blue dawn light, mist on the water"
OVER = "flat grey overcast light"

G_DOC = "natural colours, warm earth tones, gentle contrast, realistic documentary photograph"
G_MYST = "moody teal shadows with warm amber highlights, deep blacks, realistic documentary photograph"
G_PAST = "slightly faded warm film look, soft grain, realistic"

AVOID = ("English text, signs, Mughal domes, Thai or Chinese temples, Buddha statues, pots, jars, lids, "
         "face on the linga, standing Nandi, walking statues, magic glow, phones, plastic, cartoon, gore")

PRE = {
    "dunes": dict(P=NOBODY, S=DUNES, W=DRY, L=GOLDEN, G=G_DOC),
    "town": dict(P=VILLAGERS, S=TOWN, W=WIND, L=OVER, G=G_PAST),
    "river": dict(P=NOBODY, S=RIVER, W=STILL, L=GOLDEN, G=G_DOC),
    "whirl": dict(P=NOBODY, S=WHIRL, W=STORM, L=OVER, G=G_MYST),
    "temple": dict(P=NOBODY, S=TEMPLE, W=DRY, L=GOLDEN, G=G_DOC),
    "sanc": dict(P=PRIEST, S=SANCTUM, W=INDOOR, L=LAMP, G=G_MYST),
    "hoy": dict(P=NOBODY, S=HOYSALA, W=DRY, L=DAY, G=G_PAST),
    "dig": dict(P=WORKERS, S=DIG, W=DRY, L=DAY, G=G_PAST),
    "weir": dict(P=NOBODY, S=WEIR, W=STILL, L=DAWN, G=G_DOC),
    "ruin": dict(P=NOBODY, S=RUIN, W=DRY, L=OVER, G=G_MYST),
    "court": dict(P=NOBODY, S=COURT, W=INDOOR, L=LAMP, G=G_PAST),
}


def S(pre, subject, moment, details, camera, motion="zoom_in", label="", label_te="", v=None, hero=False,
      P=None, cue=""):
    """One structured AI shot; `pre` names the look preset above."""
    p = PRE[pre]
    if len(moment) < 10:
        moment = f"the moment of {moment}"
    s = {"still": {"subject": subject, "moment": moment, "people": P or p["P"], "setting": p["S"], "weather": p["W"],
                   "light": p["L"], "camera": camera, "grade": p["G"], "details": details, "avoid": AVOID},
         "motion": motion}
    if label:
        s["label"] = label
    if label_te:
        s["label_te"] = label_te
    if cue:
        s["cue"] = cue
    if v:
        t0, t1, t2, cam, physics, sound = v
        s["clip"] = {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}
        s["clip_from"] = "still"
        if hero:
            s["hero"] = True
    return s


def P(f, motion="zoom_in"):
    """A real Commons photo, named exactly (no label, rule 5)."""
    return {"search": f, "pick": 1, "motion": motion}


def F(q, photo, motion="zoom_in"):
    """A real free-licensed footage shot with its fallback photo."""
    return {"footage": q, "search": photo, "pick": 1, "motion": motion}


# real photos of THIS place, every one looked at on its contact sheet (2026-12-28)
V_WIDE = "File:Vaidyanatheshwara Temple Thalakadu.jpg"
V_HDR1 = "File:Vaidyanatheshwara Temple (7727168374).jpg"
V_HDR2 = "File:Vaidyanatheshwara Temple (7727170382).jpg"
V_OLD = "File:Vaidyeshvara Temple (1000 AD) at Talakad.JPG"
V_TOWER = "File:Talakadu Shri Vaidhyanatheshwara Temple0.jpg"
V_DVARA = "File:Profile of Dwarapalakas (door keepers to the shrine) in Vaidyeshwara temple at Talakad.jpg"
V_PORCH = "File:Ornate porch entrance into the Vaidyeshwara temple at Talakad.jpg"
V_SHRINE = "File:View of shrine and porch with ornate pillars in Vaidyeshwara temple at Talakad.jpg"
V_WALL = "File:Outer wall articulation with aediculae at Vaidyeshwara temple in Talakad.jpg"
V_RELIEF = "File:Close up view of relief on outerwall at Vaidyeshwara Temple at Talakad.jpg"
T_PIT = "File:A Temple in Talakadu.jpg"
T_BURIED = "File:A temple buried in the sand, Talakadu.jpg"
T_CARVE = "File:A temple from Talakadu, Karnataka.jpg"
T_SCULPT = "File:SculptureTalakaduTemple.jpg"
T_BW = "File:TalakaduTemple1.jpg"
K_PANO = "File:Keerthinarayana Temple, Talakadu - panoramio.jpg"
K_1 = "File:Talakadu Shri Keerthinarayana Swamy Temple1.jpg"
K_0 = "File:Talakadu Shri Keerthinarayana Swamy Temple0.jpg"
R_SUN = "File:Sunset , Kaveri river, Talakadu - panoramio.jpg"

beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, search=V_WIDE, tag=None, callout="", sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search, "visual_type": "ai_image",
         "visual": (shots[0].get("still", {}).get("subject", shots[0].get("search", ""))[:120] if shots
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


def DOC(title, source, headline, paragraphs, highlight, **news):
    fact = {"title": title, "source": source, "headline": headline, "paragraphs": paragraphs,
            "highlight": [highlight]}
    fact.update(news)
    return {"type": "document", "fact": fact}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def MAP(pins, focus, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": lb, "at": at} for ll, lb, at in pins],
                                   "routes": [{"from": a, "to": b, "at": at, "color": "#38BDF8", "dashed": True}
                                              for a, b, at in routes],
                                   "focus": focus}}


def SPLIT(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": lq, "label": ll}, "right": {"search": rq, "label": rl}}}


# ---------------------------------------------------------------- sources
GAZ = "https://archive.org/details/in.ernet.dli.2015.11584"
GAZ_T = "Mysore Gazetteer, Vol. V (C. Hayavadana Rao, 1930)"
CS07 = "https://www.currentscience.ac.in/Volumes/93/11/1495.pdf"
CS14 = "https://www.currentscience.ac.in/Volumes/107/02/0246.pdf"
DC13 = "https://www.deccanchronicle.com/131202/news-current-affairs/article/thousands-visit-talakkad-town"
DC13B = ("https://www.deccanchronicle.com/131204/news-current-affairs/article/"
         "talakkadu-gears-excavation-ancient-temple")
DC19 = ("https://www.deccanchronicle.com/nation/current-affairs/210719/"
        "talakadu-buried-in-sands-of-time-rich-historic-treasures-emerge-out.html")
KT = "https://karnatakatourism.org/destinations/talakadu"
LHI = "https://livehistoryindia.com/story/places/talakadu-lost-in-kaveris-sands"
OI = ("https://www.oneindia.com/2006/11/20/"
      "the-millenniums-first-panchalinga-darshana-begins-in-talakadu-1164009808.html")
HANS = "https://thehansindia.com/karnataka/minister-somashekar-reviews-preparations-for-panchalinga-darshan-654892"

TALAKADU, MYSURU, SRIRANGA = [77.0294, 12.192], [76.653, 12.3041], [76.6849, 12.4226]
HEMMIGE = [77.0177, 12.2165]   # Hemmige, T. Narsipur taluk: the Gazetteer puts the dam "near the village of Henimige"

Q_THIRTY = "More than thirty temples, it is stated, are beneath the sand."
Q_BURIED = ("The old city of Talkad is completely buried beneath the hills of sand stretching for nearly a mile in "
            "length, only the tops of two pagodas being visible.")
Q_RATE = ("The sand hills used to advance upon the town at the rate of 9 or 10 feet a year, principally during the "
          "south-west monsoon")
Q_FATE = ("But without the directions of Government the people would do nothing, professing to look upon the "
          "phenomenon as the result of the curse before mentioned, and deeming it useless to fight against fate.")
Q_CURSE = ("throwing in the jewel, drowned herself opposite Malingi, at the same time uttering a three-fold curse, "
           "\u201cLet Talakad become sand ; let Malingi become a whirlpool ; let the Mysore Rajas fail to beget "
           "heirs.\u201d")
Q_1610 = "Raja Wodeyar, in 1610, succeeded in gaining possession of Seringapatam."
Q_RAJA = "Giving to Talkad the name of Rajarajapura"
Q_GANGA = ("They succeeded in capturing Talkad and overthrew the Ganga power, which had ruled over Mysore for nearly "
           "a thousand years.")
Q_1117 = ("It tells us that the king, having rooted out Adiyaman, the Chola Viceroy, took possession of Talkad and set "
          "up the god Kirtinarayana in A.D. 1117. This was also the year in which he set up the god at Belur.")
Q_DAM = ("That was the time when the normal flow of the Kaveri River was impeded because of the construction of a "
         "dam on the upstream side, north of Talakad and subsequent diversion of water in a different direction.")
Q_WIND = ("The accumulated sand was then actively reworked and carried by the northeasterly monsoon winds, which were "
          "subsequently deposited around Talakad engulfing the temples and other settlements in the region")
Q_ROY = ("Virtual absence of sand deposits over some severely damaged temples occurring near the top suggests that "
         "destruction could not have taken place only because of the load of the overlying sands.")

# ================================================================ 0 HOOK
B("ఒక ఊరి గుళ్ళు మొత్తం... ఇసుకలో మునిగిపోయాయి.",
  "Oka oori gullu mottham... isukalo munigipoyaayi.", 0, [
    S("dunes", "the carved granite top of an old South Indian temple tower sticking out of a smooth pale sand dune",
      "fine sand streaming over the stone tower top in the wind, the rest of the temple hidden under the dune",
      "sand ripples, a few dry leaves, the stone tiers of the tower edged with sand", "low wide shot, 35 mm lens",
      label="TALAKADU", v=("fine sand streams in the wind across a smooth dune around one carved stone tower top.",
                           "the sand keeps flowing past the tower in thin ribbons; the tower stays still.",
                           "the camera eases slowly closer; the evening light stays steady to the end.",
                           "slow push in, steady", "only sand grains and dust move, the stone never moves",
                           "wind hissing over sand, quiet"), hero=True)], tag="hook_sand")
B("ఎడారిలో కాదు. పచ్చని పొలాల మధ్య, ఒక పెద్ద నది ఒడ్డున.",
  "Edaarilo kaadhu. Pachchani polaala madhya, oka pedhdha nadhi odduna.", 0, [
    F("india river sunset", R_SUN, "pan_right"), P(T_PIT, "zoom_out")], search=R_SUN, tag="hook_sand")
B("దాదాపు వందేళ్ళ క్రితం ఒక గవర్నమెంట్ పుస్తకమే రాసింది, ముప్పైకి పైగా గుళ్ళు ఇసుక కింద ఉన్నాయట.",
  "Dhaadhaapu vandhella kritham oka government pusthakame raasindhi, muppaiki paigaa gullu isuka kindha unnaayata.",
  0, scene=DOC(f"{GAZ_T}, Talkad, p. 844", GAZ, "MORE THAN THIRTY TEMPLES",
               [Q_BURIED, Q_THIRTY], Q_THIRTY), search=T_BURIED, tag=["thirty", "buried"],
  callout="30+", sub="గుళ్ళు ఇసుక కింద")
B("ఊళ్ళో వాళ్ళు చెప్పే కారణం ఒక్కటే... ఒక రాణి పెట్టిన శాపం.",
  "Oollo vaallu cheppe kaaranam okkate... oka raani pettina shaapam.", 0, [
    S("river", "a lone woman in a deep red silk saree standing on the river bank, seen from far behind",
      "the woman looking at the dark river before the storm", "her saree edge moving, jasmine in her braid, dark water",
      "long lens from behind, 85 mm", P=QUEEN, label="THE CURSE", label_te="శాపం"),
    P(V_OLD, "zoom_in")], tag="curse_legend")
B("ఆ రాణి నదిలో దూకే ముందు, మూడు శాపాలు పెట్టిందని కథ.",
  "Aa raani nadhilo dhooke mundhu, moodu shaapaalu pettindhani katha.", 0, [
    S("whirl", "dark river water turning in one slow circle beside black rocks", "the swirl at the foot of the rocks",
      "foam lines curving inward, a fallen jasmine flower turning", "top-down shot, 24 mm lens", motion="zoom_in",
      cue="మూడు")], search=R_SUN, tag="curse_legend")
B("ఈ ఊరు ఇసుక అవ్వాలి. అవతలి ఊరు సుడిగుండం అవ్వాలి. ఈ రాజులకి, పిల్లలు పుట్టకూడదు.",
  "Ee ooru isuka avvaali. Avathali ooru sudigundam avvaali. Ee raajulaki, pillalu puttakoodadhu.", 0, [
    P(T_BURIED, "zoom_in"),
    S("court", "an empty low royal throne platform in a dark carved wooden hall, one brass lamp beside it",
      "the empty throne in the lamp light", "silk cushions, a folded shawl, carved lions on the pillars",
      "slow wide shot, 35 mm lens", label="NO HEIRS", label_te="వారసులు లేరు", cue="రాజులకి")],
  tag="curse_legend")
B("నమ్మడం కష్టమే. రండి, మీతో కలిసి నేనూ ఒక్కొక్కటీ చెక్ చేస్తాను.",
  "Nammadam kashtame. Randi, meetho kalisi nenuu okkokkatee check chesthaanu.", 0, [
    P(V_WIDE, "pan_right"), P(T_CARVE, "zoom_in")])
B("వింత ఏంటంటే, ఈ మూడూ నిజంగా జరిగినట్టే కనిపిస్తాయి.",
  "Vintha entante, ee moodoo nijamgaa jariginatte kanipisthaayi.", 0, [
    P(T_PIT, "zoom_in"), S("dunes", "a wide pale sand dune with two old stone tower tops rising out of it",
                           "the dune under the evening sun", "eucalyptus trunks, footprints in the sand",
                           "wide shot, 24 mm lens", motion="zoom_out")], tag="three_seen")
B("ఇసుక ఉంది. సుడిగుండం ఉంది. వారసుల కష్టం కూడా ఉంది.",
  "Isuka undhi. Sudigundam undhi. Vaarasula kashtam kuudaa undhi.", 0,
  scene=CHECK("మూడు శాపాలు", [("ఇసుక", True, 0.4), ("సుడిగుండం", True, 1.4), ("వారసుల కష్టం", True, 2.6)]),
  search=T_BURIED, tag="three_seen")
B("మరి శాపమేనా? లేక ఈ ఇసుక వెనక, ఇంకో చేయి ఉందా?",
  "Mari shaapamenaa? Leka ee isuka venaka, inko cheyi undhaa?", 0, [
    S("dunes", "a sand-covered stone doorway half buried, only its carved top lintel showing",
      "wind lifting sand off the lintel", "carved lotus on the lintel, sand ripples", "close shot, 50 mm lens"),
    P(T_SCULPT, "zoom_in")])
B("ఆ జవాబు ఈ వీడియో చివర్లో ఉంది. అది మీరు ఊహించనిది.",
  "Aa javaabu ee video chivarlo undhi. Adhi meeru oohinchanidhi.", 0, [
    P(V_HDR1, "zoom_in"), F("sand dunes wind", T_BURIED, "pan_left")])

# ================================================================ 1 THE QUEEN'S CURSE
B("కథ నాలుగొందల ఏళ్ళ వెనక్కి వెళ్తుంది. ఒక పెద్ద మనిషికి, మందు లేని జబ్బు.",
  "Katha naalugondhala ella venakki velthundhi. Oka pedhdha manishiki, mandhu leni jabbu.", 1, [
    S("court", "a sick old ruler lying on a carved wooden cot in a dim hall, seen from the foot of the cot",
      "a physician's brass bowl set down beside the cot", "a brass lamp, herbs on a plate, a silk shawl",
      "low wide shot, 35 mm lens",
      P="a sick old South Indian ruler of the 1600s seen from behind and far away (a role): white silk, no face visible"),
    P(V_PORCH, "zoom_in")], tag="tirumala")
B("చావు దగ్గర పడిందని ఆయనకి అర్థమైంది. ఆఖరి రోజులు, దేవుడి దగ్గరే గడపాలనుకున్నాడు.",
  "Chaavu dhaggara padindhani aayanaki arthamaindhi. Aakhari rojulu, dhevudi dhaggare gadapaalanukunnaadu.", 1, [
    S("sanc", "brass oil lamps burning before a dark stone linga in a small granite sanctum",
      "a lamp being lit before the linga", "flowers, a brass bell, smoke curling up", "close shot, 50 mm lens",
      v=("three small oil lamps flicker before a dark stone linga in a dim granite sanctum.",
         "the flames sway gently and a thin line of smoke rises.",
         "the camera stays almost still; the warm light stays steady to the end.",
         "very slow push in", "only the flames and smoke move", "a soft temple bell far away"))], tag="tirumala")
B("అలా ఆయన చేరిన ఊరే తలకాడు. కావేరి ఒడ్డున, వైద్యేశ్వరుడి గుడి.",
  "Alaa aayana cherina oore Thalakaadu. Kaaveri odduna, Vaidhyeshwarudi gudi.", 1, [
    P(V_WIDE, "zoom_in"), P(V_TOWER, "zoom_out")], tag="tirumala")
B("ఆయన పేరు తిరుమల రాజు. విజయనగర రాజుల తరఫున, శ్రీరంగపట్నాన్ని చూసుకునేవాడు.",
  "Aayana peru Thirumala Raaju. Vijayanagara raajula tharaphuna, Sreerangapatnaanni choosukunevaadu.", 1, [
    S("court", "a carved wooden royal hall with an empty seat and a silver betel box", "papers sealed with wax",
      "palm-leaf letters tied with thread, a seal ring", "medium shot, 50 mm lens", label="TIRUMALA RAJA"),
    P(T_BW, "zoom_in")], tag="tirumala")
B("ఆయనకి వచ్చిన జబ్బుని, రాజపుండు అని పిలిచేవాళ్ళని పాత కథ చెబుతుంది.",
  "Aayanaki vachchina jabbuni, raajapundu ani pilichevaallani paatha katha chebuthundhi.", 1, [
    S("court", "a physician's brass tray of herbs, oils and cloth bandages beside a carved cot", "oil poured into a bowl",
      "a mortar and pestle, neem leaves, a lamp", "close shot, 50 mm lens")], tag="boil")
B("ఆయన భార్య రాణి, అలమేలమ్మ అని అంటారు. భర్త చనిపోతున్నాడని తెలిసి, ఆమె కూడా బయల్దేరింది.",
  "Aayana bhaarya raani, Alamelamma ani antaaru. Bharththa chanipothunnaadani thelisi, aame kuudaa bayaldherindhi.",
  1, [S("river", "a covered palanquin carried along a sandy river path by four bearers, seen from far behind",
        "the palanquin moving away at dusk", "red silk curtains, dust from the bearers' feet",
        "long wide shot, 70 mm lens",
        P="four palanquin bearers in white dhotis seen small and from behind, the queen hidden inside")],
  tag=["queen", "names"])
B("తలకాడు, మైసూరుకి దాదాపు నలభై ఐదు కిలోమీటర్ల దూరం. శ్రీరంగపట్నం, దాని పక్కనే.",
  "Thalakaadu, Mysoreki dhaadhaapu nalabhai aidhu kilometerla dhooram. Sreerangapatnam, dhaani pakkane.", 1,
  scene=MAP([(MYSURU, "MYSURU", 0.3), (SRIRANGA, "SRIRANGAPATNA", 1.2), (TALAKADU, "TALAKADU", 2.2)],
            [[76.5, 12.05], [77.15, 12.5]], [(MYSURU, TALAKADU, 2.6)]), search=V_WIDE, tag="where")
B("ఆ రాజ్యం, శ్రీరంగపట్నం... మైసూరు రాజు రాజ ఒడెయరు చేతికి వెళ్ళింది.",
  "Aa raajyam, Sreerangapatnam... Mysore raaju Raaja Odeyaru chethiki vellindhi.", 1, [
    S("town", "a stone fort gate of the 1600s with new banners going up on its walls", "banners rising on the gate",
      "flags on bamboo poles, guards small on the walls", "wide low shot, 35 mm lens", P=SOLDIERS,
      label="RAJA WODEYAR")], tag="y1610")
B("పదహారు వందల పదిలో అది జరిగిందని, పాత మైసూరు గెజెటీర్ రాసింది.",
  "Padhahaaru vandhala padhilo adhi jarigindhani, paatha Mysore gazetteer raasindhi.", 1,
  scene=DOC(f"{GAZ_T}, Mysore District, p. 600", GAZ, "SERINGAPATAM, 1610",
            ["After evading the payment of tribute on various pretexts, Raja Wodeyar, in 1610, succeeded in "
             "gaining possession of Seringapatam.",
             "The mode in which this was accomplished is involved in some obscurity."], Q_1610),
  search=V_OLD, tag="y1610")
B("కానీ కథ ఇక్కడితో ఆగలేదు. రాణి అలమేలమ్మ దగ్గర, ఒక విలువైన ముక్కుపుడక ఉండేదని కథ.",
  "Kaani katha ikkaditho aagaledhu. Raani Alamelamma dhaggara, oka viluvaina mukkupudaka undedhani katha.", 1, [
    S("court", "a gold nose ornament with a large pearl and red stones lying on dark red silk",
      "lamp light catching the pearl", "a carved wooden jewel box, a silk cloth", "macro shot, 100 mm lens",
      label="NOSE JEWEL", label_te="ముక్కుపుడక")], tag=["jewel", "queen"])
B("ఆ నగ మీద రాజు కన్ను పడిందని, అదే గెజెటీర్ రాసింది.",
  "Aa naga meedha raaju kannu padindhani, adhe gazetteer raasindhi.", 1, [
    P(T_CARVE, "pan_left"), S("court", "a carved wooden jewel box closed on a silk cloth, a brass lamp beside it",
                              "the box being closed", "brass hinges, a ring of keys", "close shot, 50 mm lens")],
  tag="jewel")
B("రాణి ఇవ్వనంది. దాంతో సైన్యం, తలకాడు మీదకి కదిలింది.",
  "Raani ivvanandhi. Dhaanthoo sainyam, Thalakaadu meedhaki kadhilindhi.", 1, [
    S("town", "a line of soldiers with spears and banners crossing a dry plain toward a temple town",
      "dust rising behind the marching line", "palm trees, a temple tower far away", "very wide shot, 24 mm lens",
      P=SOLDIERS)], tag="jewel")
B("సైన్యం గోడలెక్కి తలకాడుని పట్టుకుంది. అక్కడి రాజు, ఆ యుద్ధంలోనే పడిపోయాడు.",
  "Sainyam godalekki Thalakaaduni pattukundhi. Akkadi raaju, aa yuddhamlone padipoyaadu.", 1, [
    S("town", "bamboo ladders leaning on a stone town wall under smoke, seen from far away", "the ladders on the wall",
      "smoke over the towers, fallen banners", "very wide shot, 24 mm lens", P=SOLDIERS)], tag="jewel")
B("ఇక దారి లేదు. రాణి నగని పట్టుకుని, కావేరి ఒడ్డుకి పరిగెత్తింది.",
  "Ika dhaari ledhu. Raani nagani pattukuni, Kaaveri oddukki parigeththindhi.", 1, [
    S("river", "a woman in a red silk saree running along a wet rocky river bank, seen from far behind",
      "her running toward the water", "the saree edge flying, footprints on wet sand", "long lens, 85 mm",
      P=QUEEN), F("kaveri river", R_SUN, "pan_right")], tag="queen")
B("చేతిలో ఉన్న నగని, నీళ్ళలోకి విసిరేసింది.",
  "Chethilo unna nagani, neellaloki visiresindhi.", 1, [
    S("whirl", "a small gold nose ornament with a pearl sinking slowly through dark green river water",
      "the jewel sinking, turning once", "tiny bubbles, a thread of light from above", "underwater close shot, 50 mm",
      v=("a small gold ornament with a pearl sinks slowly through dark green water.",
         "it turns once as it sinks, a few small bubbles rise past it.",
         "it drifts down out of the light; the dim green light stays steady to the end.",
         "steady, slight tilt down", "only the jewel and bubbles move", "muffled underwater hush"), hero=True)],
  tag="curse_legend")
B("అవతలి ఒడ్డున మాలంగి అనే ఊరు. సరిగ్గా దాని ఎదురుగా... ఆమె నదిలో దూకింది.",
  "Avathali odduna Maalangi ane ooru. Sariggaa dhaani edhurugaa... aame nadhilo dhookindhi.", 1, [
    S("whirl", "the dark swirling river below a rocky bank at dusk, ripples spreading on the surface",
      "rings spreading where something fell into the water", "a jasmine string floating, black rocks",
      "high wide shot, 35 mm lens")], reveal=True, tag="curse_legend")
B("దూకే ముందు, ఆమె మూడు శాపాలు పెట్టిందని చెబుతారు.",
  "Dhooke mundhu, aame moodu shaapaalu pettindhani chebuthaaru.", 1,
  scene=DOC(f"{GAZ_T}, Talkad, pp. 843-844", GAZ, "A THREE-FOLD CURSE",
            ["The Rani Rangamma thereupon went to the banks of the Cauvery, and " + Q_CURSE],
            "Let Talakad become sand ; let Malingi become a whirlpool ; let the Mysore Rajas fail to beget heirs."),
  search=T_BURIED, tag="curse_legend")
B("తలకాడు ఇసుక అవ్వాలి. మాలంగి సుడిగుండం అవ్వాలి.",
  "Thalakaadu isuka avvaali. Maalangi sudigundam avvaali.", 1, [
    P(T_BURIED, "zoom_in"), S("whirl", "a slow whirlpool in dark river water", "the water circling",
                               "foam spirals, dark rocks", "top-down shot, 24 mm lens", motion="zoom_in")],
  tag="curse_legend")
B("మైసూరు రాజులకి, పిల్లలు పుట్టకూడదు. ఇది నిజంగా జరిగిందా?",
  "Mysore raajulaki, pillalu puttakoodadhu. Idhi nijamgaa jarigindhaa?", 1, [
    S("court", "a small empty silver cradle in a dark palace room, one lamp", "the cradle standing still",
      "silk cloth folded in it, dust in the lamp light", "slow wide shot, 35 mm lens", motion="zoom_in")],
  tag="curse_legend")
B("కన్నడలో ఆ మాటలు ఇవి. తలకాడు మరళాగలి, మాలింగి మడువాగలి.",
  "Kannadalo aa maatalu ivi. Thalakaadu maralaagali, Maalingi maduvaagali.", 1,
  scene=DOC(f"{GAZ_T}, Talkad, p. 844", GAZ, "THE CURSE, IN THE ORIGINAL",
            ["The following is what is known as the curse of Talkad, in the original :-",
             "Talakadu Maral agali. Malingi maduv agali. Maisuru dhoregalu makkal illade hogali."],
            "Talakadu Maral agali."), search=V_OLD, tag="curse_legend")
B("ఇక్కడ ఒక చిన్న ట్విస్ట్ ఉంది. పాత గెజెటీర్‌లో, రాణి పేరు అలమేలమ్మ కాదు.",
  "Ikkada oka chinna twist undhi. Paatha gazetteerlo, raani peru Alamelamma kaadhu.", 1, [
    P(V_RELIEF, "zoom_in"), S("court", "an old open printed book with yellowed pages on a wooden desk, a brass lamp",
                              "a page being turned", "a magnifying glass, ink stains", "close shot, 50 mm lens",
                              label="RANGAMMA?")], tag="names")
B("అక్కడ ఆమె పేరు రంగమ్మ. తలకాడు మీద దాడి ఏడాది కూడా, పదహారు వందల ముప్పై నాలుగు అని ఉంది.",
  "Akkada aame peru Rangamma. Thalakaadu meedha dhaadi edaadhi kuudaa, padhahaaru vandhala muppai naalugu ani undhi.",
  1, scene=SPLIT(V_OLD, "ALAMELAMMA, 1610", T_BW, "RANGAMMA, 1634"), search=V_OLD, tag="names")
B("అంటే కథ నోటి నుంచి నోటికి మారుతూ వచ్చింది. కానీ ఇసుక మాత్రం మారలేదు.",
  "Ante katha noti nunchi notiki maaruthoo vachchindhi. Kaani isuka maathram maaraledhu.", 1, [
    P(T_PIT, "zoom_out"), F("sand dunes", T_BURIED, "pan_right")], tag="names")

# ================================================================ 2 THE SAND CAME
B("ఆ ఇసుక ఎంత పెద్దది? దాదాపు వందేళ్ళ క్రితం, గెజెటీర్ రాసింది ఇది.",
  "Aa isuka entha pedhdhadhi? Dhaadhaapu vandhella kritham, gazetteer raasindhi idhi.", 2, [
    S("dunes", "a long ridge of pale sand dunes with two stone tower tops showing", "the dunes from a distance",
      "eucalyptus line, a bullock cart track", "very wide shot, 24 mm lens", motion="pan_right")], tag="buried")
B("పాత ఊరు మొత్తం ఇసుక కొండల కింద. బయటికి కనిపించేది, రెండు గోపురాల పైభాగాలు మాత్రమే.",
  "Paatha ooru mottham isuka kondala kindha. Bayatiki kanipinchedhi, rendu gopuraala paibhaagaalu maathrame.", 2,
  scene=DOC(f"{GAZ_T}, Talkad, p. 844", GAZ, "ONLY THE TOPS OF TWO PAGODAS", [Q_BURIED], Q_BURIED),
  search=T_BURIED, tag="buried", callout="1 MILE", sub="ఇసుక కొండల పొడవు")
B("ఆ ఇసుక కొండలు దాదాపు ఒక మైలు పొడవు. అంటే, ఇరవై నిమిషాల నడక.",
  "Aa isuka kondalu dhaadhaapu oka mile podavu. Ante, iravai nimishaala nadaka.", 2, [
    S("dunes", "a long empty sand ridge running into the distance with a single footpath along it",
      "a lone path over the sand", "eucalyptus shadows, sand ripples", "long lens, 85 mm", label="1 MILE",
      label_te="ఒక మైలు"), P(T_PIT, "zoom_in")], tag="buried")
B("ఒక ఊరి మీదకి, ఇసుక నడిచి వచ్చింది. ప్రతి ఏడాది, తొమ్మిది పది అడుగులు.",
  "Oka oori meedhaki, isuka nadichi vachchindhi. Prathi edaadhi, thommidhi padhi adugulu.", 2, [
    S("town", "a sand dune edge creeping over a low stone wall into a lane of tiled houses",
      "sand sliding over the wall", "a wooden door half buried, a broom against the wall",
      "low shot, 35 mm lens", P=NOBODY, label="10 FEET A YEAR", label_te="ఏడాదికి పది అడుగులు",
      v=("fine sand slides slowly over the top of a low stone wall beside a wooden door.",
         "thin streams of sand pour down into the lane in the wind.",
         "the camera holds still; the grey light stays steady to the end.",
         "locked-off, steady", "only the sand moves, the wall and door never move", "wind and falling sand"))],
  tag="rate")
B("ఇది మామూలు విషయం కాదు. ఏడాదికి ఒక గది పొడవు. పది ఏళ్ళలో, వంద అడుగులు.",
  "Idhi maamoolu vishayam kaadhu. Edaadhiki oka gadhi podavu. Padhi ellalo, vandha adugulu.", 2, [
    S("town", "a row of tiled houses with sand piled up to the windows", "sand to the window sills",
      "a cot left outside, a clay stove half filled with sand", "wide shot, 28 mm lens", P=NOBODY)], tag="rate")
B("ఎక్కువగా వానాకాలంలో, నైరుతి రుతుపవనాల గాలులప్పుడు ఇది జరిగేది.",
  "Ekkuvagaa vaanaakaalamlo, nairuthi ruthupavanaala gaalulappudu idhi jarigedhi.", 2, [
    F("monsoon clouds wind", R_SUN, "pan_left"), P(T_BURIED, "zoom_in")], tag="rate")
B("ఇసుక ఇళ్ళ మీదకి వస్తుంటే, జనం ఇళ్ళు వదిలి ఇంకా లోపలికి వెళ్ళిపోయేవాళ్ళు.",
  "Isuka illa meedhaki vasthunte, janam illu vadhili inkaa lopaliki vellipoyevaallu.", 2, [
    S("town", "a village family walking away from their sand-filled house carrying bundles, seen from behind",
      "the family leaving down the lane", "a bullock cart with pots and mats, sand on the doorstep",
      "wide shot, 35 mm lens")], tag="rate")
B("ఒక్కసారి ఊహించండి. పొద్దున్న లేచేసరికి, మీ గుమ్మం ముందు ఇసుక గుట్ట.",
  "Okkasaari oohinchandi. Podhdhunna lechesariki, mee gummam mundhu isuka gutta.", 2, [
    S("town", "a wooden house door opening onto a mound of sand as high as a knee", "the door just opened",
      "a brass water pot by the door, rangoli buried in sand", "low close shot, 35 mm lens", P=NOBODY)],
  tag="rate")
B("మరి ఆ ఇసుకని ఎవరూ ఆపలేదా? ఇక్కడే కథ అడ్డం తిరిగింది.",
  "Mari aa isukani evaruu aapaledhaa? Ikkade katha addam thirigindhi.", 2, [
    P(V_HDR2, "zoom_in"), F("desert sand wind", T_BURIED, "pan_right")], tag="fate")
B("జనం దాన్ని రాణి శాపం అనుకున్నారు. విధితో పోరాడి లాభం లేదనుకున్నారు. నిజంగా శాపమేనా?",
  "Janam dhaanni raani shaapam anukunnaaru. Vidhitho poraadi laabham ledhanukunnaaru. Nijamgaa shaapamenaa?", 2, [
    S("town", "an old man sitting on a stone step looking at a dune covering the end of his lane, seen from behind",
      "his shoulders dropping as the wind blows sand", "a walking stick, a tiled roof, dust", "medium shot, 50 mm",
      P="an old Karnataka villager of the 1600s in a white dhoti and shoulder cloth, seen from behind")],
  tag="fate")
B("గవర్నమెంట్ చెప్పకపోతే, జనం ఏమీ చేసేవాళ్ళు కాదని గెజెటీర్ రాసింది.",
  "Government cheppakapothe, janam emee chesevaallu kaadhani gazetteer raasindhi.", 2,
  scene=DOC(f"{GAZ_T}, Talkad, p. 844", GAZ, "USELESS TO FIGHT AGAINST FATE?",
            ["These measures have been attended with a good deal of success.", Q_FATE], Q_FATE),
  search=V_OLD, tag="fate")
B("చివరికి గవర్నమెంటే, ఇసుక మీద తీగ మొక్కలు, సరుగుడు చెట్లు నాటించింది.",
  "Chivariki governmente, isuka meedha theega mokkalu, sarugudu chetlu naatinchindhi.", 2, [
    S("dunes", "rows of young casuarina saplings planted across a pale sand dune", "workers' footprints by the rows",
      "creeping green plants on the sand, a water pot", "wide shot, 35 mm lens", label="CASUARINA",
      label_te="సరుగుడు")], tag="trees")
B("ఆ చెట్లు గాలిని ఆపాయి. ఇసుక కదలిక చాలా వరకు తగ్గింది.",
  "Aa chetlu gaalini aapaayi. Isuka kadhalika chaalaa varaku thaggindhi.", 2, [
    F("eucalyptus trees wind", T_PIT, "pan_right"), P(T_PIT, "zoom_in")], tag="trees")
B("ఈరోజు చూస్తే, పచ్చని చెట్ల మధ్య ఒక పెద్ద ఇసుక దిబ్బ.",
  "Eeroju choosthe, pachchani chetla madhya oka pedhdha isuka dhibba.", 2, [
    P(T_BURIED, "pan_left"), P(T_PIT, "zoom_out")], tag="mound")
B("జియాలజిస్ట్స్ కొలిస్తే, ఆ దిబ్బ దాదాపు నాలుగున్నర చదరపు కిలోమీటర్లు.",
  "Geologists kolisthe, aa dhibba dhaadhaapu naalugunnara chadharapu kilometerlu.", 2,
  scene=DOC("Roy and Sethumadhav, Current Science 107(2), 2014, p. 246", CS14, "4.5 SQ. KM OF SEDIMENT",
            ["A huge pile of sediment covering an area of around 4.5 sq. km forms a low-lying ridge-like hump on the "
             "left bank of the meandering Kaveri River at Talakad in the Mysore District of Karnataka."],
            "A huge pile of sediment covering an area of around 4.5 sq. km"), search=T_PIT, tag="mound")
B("అంటే దాదాపు ఆరు వందల ఫుట్‌బాల్ గ్రౌండ్లు.",
  "Ante dhaadhaapu aaru vandhala football groundlu.", 2, [
    F("football field aerial", T_PIT, "zoom_out")], tag="mound")
B("పాత ఊరు ఉన్న చోట, ఇసుక మందం దాదాపు పది మీటర్లు... మూడంతస్తుల బిల్డింగ్ అంత.",
  "Paatha ooru unna chota, isuka mandham dhaadhaapu padhi meetarlu... moodanthasthula building antha.", 2, [
    S("dig", "a deep cut through pale sand showing a wall of sand three storeys high above old stone walls",
      "a worker small at the bottom of the cut", "a wooden ladder, layers in the sand", "low wide shot, 24 mm",
      label="10 METRES", label_te="పది మీటర్లు")], tag="mound")
B("ఆ ఇసుక కింద ఏముంది? తవ్వి చూసినప్పుడు, ఒక రాజధానే బయటపడింది.",
  "Aa isuka kindha emundhi? Thavvi choosinappudu, oka raajadhaane bayatapadindhi.", 2, [
    P(T_PIT, "zoom_in"), P(K_PANO, "zoom_in")])

# ================================================================ 3 A CAPITAL UNDER THE SAND
B("తలకాడు చిన్న ఊరు కాదు. ఒకప్పుడు ఇది, గంగ రాజుల రాజధాని.",
  "Thalakaadu chinna ooru kaadhu. Okappudu idhi, Ganga raajula raajadhaani.", 3, [
    P(V_SHRINE, "zoom_in"), P(V_WALL, "pan_right")], tag="ganga")
B("వాళ్ళ రాజులకి, ఇక్కడే పట్టాభిషేకం జరిగేది.",
  "Vaalla raajulaki, ikkade pattaabhishekam jarigedhi.", 3, [
    S("court", "a gold crown resting on a silk cushion on a stone platform in a temple hall", "the crown in the lamp light",
      "flower garlands, a conch, a brass plate of rice", "close shot, 50 mm lens", label="GANGA CAPITAL",
      label_te="గంగ రాజుల రాజధాని")], tag="ganga")
B("ఈ ఊరి పేరు వెనక కూడా ఒక కథ ఉంది. తల, కాడు అనే ఇద్దరు వేటగాళ్ళు.",
  "Ee oori peru venaka kuudaa oka katha undhi. Thala, Kaadu ane iddharu vetagaallu.", 3, [
    S("temple", "two old weathered stone figures of hunters with bows standing one behind the other before a temple",
      "the figures in evening light", "folded hands, bows and arrows carved, moss", "medium shot, 50 mm lens",
      label="TALA & KADU")], tag="name")
B("అడవి ఏనుగులు ఒక చెట్టుని పూజించడం చూసి, వాళ్ళు ఆ చెట్టుని నరికారట.",
  "Adavi enugulu oka chettuni poojinchadam choosi, vaallu aa chettuni narikaarata.", 3, [
    S("river", "a huge old tree in a misty riverside forest at dawn, its trunk wide and gnarled", "mist around the trunk",
      "hanging roots, ferns, the river behind", "low wide shot, 24 mm lens")], tag="name")
B("చెట్టు లోపల దేవుడి విగ్రహం కనిపించిందని, అలా ఊరికి తలకాడు అనే పేరు వచ్చిందని కథ.",
  "Chettu lopala dhevudi vigraham kanipinchindhani, alaa ooriki Thalakaadu ane peru vachchindhani katha.", 3, [
    P(T_SCULPT, "zoom_in")], tag="name")
B("ఆ ఇద్దరు వేటగాళ్ళవి అని చెప్పే రెండు రాతి బొమ్మల్ని, ఇప్పటికీ ఒక గుడి ముందు చూపిస్తారు.",
  "Aa iddharu vetagaallavi ani cheppe rendu raathi bommalni, ippatikee oka gudi mundhu choopisthaaru.", 3, 
  scene=DOC(f"{GAZ_T}, Talkad, p. 846", GAZ, "TALA AND KADA",
            ["The two figures in front of this temple, standing one behind the other at an interval of a few feet "
             "with folded hands and armed with bows and arrows, are said to represent the hunters Tala and Kada"],
            "are said to represent the hunters Tala and Kada"), search=T_CARVE, tag="name")
B("గంగ రాజుల తర్వాత చోళులు వచ్చారు. తలకాడుని గెలిచి, దానికి రాజరాజపురం అని పేరు పెట్టారు.",
  "Ganga raajula tharvaatha Cholulu vachchaaru. Thalakaaduni gelichi, dhaaniki Raajaraajapuram ani peru pettaaru.", 3, [
    S("town", "an army camp of the 1000s by a river with tall banners with a tiger emblem, seen from far away",
      "banners going up at dawn", "tents, war elephants small in the distance, smoke", "very wide shot, 24 mm",
      P=SOLDIERS, label="RAJARAJAPURA")], tag="chola")
B("అది దాదాపు వెయ్యి నాలుగో సంవత్సరం. ఆ పేరు, రాజరాజ చోళుడి పేరు మీదే.",
  "Adhi dhaadhaapu veyyi naalugo samvathsaram. Aa peru, Raajaraaja Choludi peru meedhe.", 3,
  scene=DOC(f"{GAZ_T}, Mysore District, pp. 598-599", GAZ, "RAJARAJAPURA",
            ["But in about 1004 a formidable invasion by the Cholas took place under the command of Rajendra Chola, "
             "son of the reigning king Rajaraja.", Q_GANGA], Q_GANGA), search=V_OLD, tag="chola")
B("దాదాపు వందేళ్ళ తర్వాత, హొయసల రాజు విష్ణువర్ధనుడు చోళుల్ని తరిమేశాడు.",
  "Dhaadhaapu vandhella tharvaatha, Hoysala raaju Vishnuvardhanudu Cholulni tharimeshaadu.", 3, [
    S("town", "horsemen with yellow banners riding out of a dusty river plain, seen small and far away",
      "the riders crossing the river shallows", "spray from the hooves, palms on the bank", "very wide shot, 24 mm",
      P=SOLDIERS)], tag="kirti1117")
B("ఆ గెలుపు గుర్తుగా, ఇక్కడ కీర్తినారాయణుడి గుడి కట్టించాడు.",
  "Aa gelupu gurthugaa, ikkada Keerthinaaraayanudi gudi kattinchaadu.", 3, [
    P(K_1, "zoom_in"), P(K_0, "zoom_out")], search=K_1, tag="kirti1117")
B("పదకొండు వందల పదిహేడు. అదే ఏడాది, ఆయన బేలూరులోనూ దేవుణ్ణి ప్రతిష్ఠించాడు.",
  "Padhakondu vandhala padhihedu. Adhe edaadhi, aayana Beloorulonu dhevunni prathishtinchaadu.", 3,
  scene=DOC(f"{GAZ_T}, Talkad, p. 847", GAZ, "A.D. 1117",
            ["There is a long inscription engraved in Grantha characters with a poetical introduction in Sanskrit.",
             Q_1117], "took possession of Talkad and set up the god Kirtinarayana in A.D. 1117."),
  search=K_1, tag="kirti1117")
B("ఆ రోజుల్లో తలకాడులో, ఏడు ఊళ్ళు, ఐదు మఠాలు ఉండేవట.",
  "Aa rojullo Thalakaadulo, edu oollu, aidhu mathaalu undevata.", 3, [
    S("town", "a busy riverside temple town of the 1100s with many granite towers, seen from a hill",
      "smoke from kitchens, carts on the road", "tanks of water, palm groves, flags on the towers",
      "very wide shot, 24 mm lens", P="small far-away townspeople in dhotis and sarees", label="7 TOWNS",
      label_te="ఏడు ఊళ్ళు")], tag="seven")
B("ఇప్పుడు ఆ గుళ్ళలోకి వెళ్దాం. మొదట, ఇసుకకి దొరక్కుండా నిలిచిన గుడి.",
  "Ippudu aa gullaloki veldhaam. Modhata, isukaki dhorakkundaa nilichina gudi.", 3, [
    F("ancient temple india", V_HDR1, "pan_right"), P(V_HDR1, "zoom_in")])
B("అదే వైద్యేశ్వర గుడి. మొత్తం గ్రానైట్ రాయితో కట్టారు.",
  "Adhe Vaidhyeshwara gudi. Mottham granite raayitho kattaaru.", 3, [
    P(V_HDR2, "zoom_in"), P(V_WIDE, "pan_left")], tag="vaidya")
B("బయటి గోడల నిండా చిన్న చిన్న గోపురాలు, స్తంభాలు, దేవుళ్ళ బొమ్మలు.",
  "Bayati godala nindaa chinna chinna gopuraalu, sthambhaalu, dhevulla bommalu.", 3, [
    P(V_WALL, "pan_right"), P(V_RELIEF, "zoom_in")], tag="vaidya")
B("గుమ్మం దగ్గర ఇద్దరు ద్వారపాలకులు. ఒక్కొక్కరు దాదాపు పది అడుగుల ఎత్తు.",
  "Gummam dhaggara iddharu dhvaarapaalakulu. Okkokkaru dhaadhaapu padhi adugula eththu.", 3, [
    P(V_DVARA, "zoom_out"), P(V_PORCH, "zoom_in")], tag="dvara")
B("అంటే ఒకరి భుజాల మీద ఇంకొకరు నిలబడితే, అంత ఎత్తు.",
  "Ante okari bhujaala meedha inkokaru nilabadithe, antha eththu.", 3, [
    P(V_DVARA, "zoom_in"), P(T_SCULPT, "pan_left")], tag="dvara")
B("ఈ గుడిలోని లింగం, పంచలింగాల్లో ఒకటి.",
  "Ee gudiloni lingam, panchalingaallo okati.", 3, [
    S("sanc", "a dark stone linga decorated with white flowers and a silver crescent in a lamp-lit sanctum",
      "the priest's hand placing a flower", "brass lamps, camphor smoke, a bell", "close shot, 50 mm lens",
      label="PANCHALINGA", label_te="ఐదు లింగాలు")], tag="five")
B("మూడు లింగాలు తలకాడులోనే ఉన్నాయి. వైద్యేశ్వర, పాతాళేశ్వర, మరళేశ్వర.",
  "Moodu lingaalu Thalakaadulone unnaayi. Vaidhyeshwara, Paathaaleshwara, Maraleshwara.", 3,
  scene=CHECK("తలకాడులో", [("వైద్యేశ్వర", True, 1.6), ("పాతాళేశ్వర", True, 2.6), ("మరళేశ్వర", True, 3.6)]),
  search=V_TOWER, tag="five")
B("మిగిలిన రెండు దగ్గర్లోనే. విజయపురలో అర్కేశ్వర, ముడుకుతొరెలో మల్లికార్జున.",
  "Migilina rendu dhaggarlone. Vijayapuralo Arkeshwara, Mudukuthorelo Mallikaarjuna.", 3, [
    F("temple tower stone", V_TOWER, "pan_right"), P(V_TOWER, "zoom_in")], tag="five")
B("కొన్నేళ్ళకి ఒకసారి ఒక అరుదైన రోజున, భక్తులు ఈ ఐదు గుళ్ళనీ ఒకే రోజు దర్శించుకుంటారు.",
  "Konnellaki okasaari oka arudhaina rojuna, bhakthulu ee aidhu gullanee oke roju dharshinchukuntaaru.", 3, [
    S("temple", "a long line of pilgrims with flowers walking on sand toward a lit granite temple at dawn, from behind",
      "the line moving toward the temple gate", "oil lamps along the path, flower plates",
      "wide shot, 35 mm lens", P="Karnataka pilgrims in white dhotis and cotton sarees seen from behind"),
    F("diya lamp", V_HDR1, "zoom_in")], tag="darshan")
B("దాన్నే పంచలింగ దర్శనం అంటారు. ఆ రోజు, లక్షల మంది క్యూ కడతారని పేపర్లు రాశాయి.",
  "Dhaanne Panchalinga dharshanam antaaru. Aa roju, lakshala mandhi queue kadathaarani paperlu raashaayi.", 3,
  scene=DOC("Thousands visit Talakkad town", DC13, "PANCHALINGA DARSHAN",
            ["A sea of humanity descended on the historic town of Talakkad on the eve of Panchalinga Darshan, "
             "which is scheduled to be held between 9.30 am and 12 midnight on Monday.",
             "Lakhs of devotees queue up to get a glimpse of the five shivalingas"],
            "Lakhs of devotees queue up to get a glimpse of the five shivalingas",
            style="news", outlet="Deccan Chronicle", date="2 Dec 2013"), search=V_HDR1, tag="darshan")
B("ఇప్పుడు ఇంకో గుడి కథ. ఇది ఇసుక కింద నుంచి బయటికి తీసిన గుడి.",
  "Ippudu inko gudi katha. Idhi isuka kindha nunchi bayatiki theesina gudi.", 4, [
    P(K_PANO, "zoom_in"), P(K_0, "pan_right")], search=K_PANO)
B("కీర్తినారాయణ గుడి. వందేళ్ళ క్రితం, దాని గోపురం పైభాగం మాత్రమే కనిపించేది.",
  "Keerthinaaraayana gudi. Vandhella kritham, dhaani gopuram paibhaagam maathrame kanipinchedhi.", 4, [
    S("hoy", "a stepped brick temple tower rising out of a pale sand dune, the hall below fully buried",
      "the tower top above the sand", "sand drifting at the tower base, eucalyptus", "wide shot, 35 mm lens",
      label="KIRTINARAYANA")], search=K_PANO, tag="kirti_buried")
B("పూజ చేయాలంటే, గుమ్మం దగ్గర ఇసుక తవ్వి లోపలికి దారి చేసేవాళ్ళు.",
  "Pooja cheyaalante, gummam dhaggara isuka thavvi lopaliki dhaari chesevaallu.", 4, [
    S("hoy", "a narrow trench dug through sand down to a stone temple doorway, a lamp inside",
      "a priest stepping down the sand trench, seen from behind", "sand walls of the trench, a brass lamp",
      "medium shot, 35 mm lens", P=PRIEST)], search=K_PANO, tag="kirti_buried")
B("తొంభైలలో ఆర్కియాలజీ డిపార్ట్‌మెంట్, ఆ గుడిని ఇసుక నుంచి పూర్తిగా బయటికి తీసింది.",
  "Thombhailalo archaeology department, aa gudini isuka nunchi poorthigaa bayatiki theesindhi.", 4, [
    S("dig", "workers lifting baskets of sand out of a deep pit around a carved stone temple hall",
      "a basket of sand handed up the ladder", "string lines, numbered pegs, a measuring staff",
      "high wide shot, 24 mm lens"), P(T_PIT, "zoom_in")], search=T_PIT, tag="dug")
B("అంత కష్టపడి బయటికి తీశారు. కానీ రెండు వేల సంవత్సరంలో... ఆ గుడి కుప్పకూలింది. ఎందుకు?",
  "Antha kashtapadi bayatiki theeshaaru. Kaani rendu vela samvathsaramlo... aa gudi kuppakoolindhi. Endhuku?", 4, [
    S("ruin", "a collapsed stone temple hall, pillars broken and roof slabs fallen into the sand",
      "dust still hanging over the fallen stones", "cracked beams, a fallen lathe-turned pillar",
      "wide shot, 35 mm lens", label="COLLAPSED, 2000", label_te="కుప్పకూలింది")], reveal=True, tag="collapse")
B("తర్వాత ఏ ఎస్ ఐ, ఆ గుడిని పునాది నుంచి విప్పి, రాయి రాయిగా మళ్ళీ కట్టింది.",
  "Tharvaatha A S I, aa gudini punaadhi nunchi vippi, raayi raayigaa malli kattindhi.", 4,
  scene=DOC("Talakadu: Buried in sands of time rich, historic Treasures emerge out these dunes", DC19,
            "DISMANTLED FROM THE FOUNDATION",
            ["Its restoration was taken up in 2009-10 and completed in 2012.",
             "The ASI officials say that the entire structure was dismantled from the foundation and after careful "
             "documentation of the stones."],
            "the entire structure was dismantled from the foundation",
            style="news", outlet="Deccan Chronicle", date="21 Jul 2019"), search=K_1, tag="rebuilt")
B("రెండు వేల పన్నెండుకి, కీర్తినారాయణుడి గుడి మళ్ళీ నిలబడింది.",
  "Rendu vela pannenduki, Keerthinaaraayanudi gudi malli nilabadindhi.", 4, [
    P(K_0, "zoom_out"), P(K_PANO, "pan_left")], search=K_0, tag="rebuilt")
B("లోపల విష్ణువు విగ్రహం, దాదాపు ఎనిమిది అడుగుల ఎత్తు. చేతుల్లో చక్రం, శంఖం, పద్మం, గద.",
  "Lopala Vishnuvu vigraham, dhaadhaapu enimidhi adugula eththu. Chethullo chakram, shankham, padhmam, gadha.", 4, [
    S("sanc", "a tall dark stone standing Vishnu image, crowned and four-armed, holding a discus and a conch, in a "
      "lamp-lit sanctum", "the lamp raised before the image", "flower garlands, a brass lamp, a silk cloth",
      "low medium shot, 50 mm lens", P=PRIEST, label="8 FEET", label_te="ఎనిమిది అడుగులు")], search=K_0,
  tag="vishnu")
B("అప్పట్లో ఆ గుడి దగ్గర ఉన్న ఒక శాసనం రాయి మీద, జనం నూనె పోసేవాళ్ళు.",
  "Appatlo aa gudi dhaggara unna oka shaasanam raayi meedha, janam noone posevaallu.", 4, [
    S("temple", "an old inscribed stone slab standing by a house, dark and shiny with oil", "oil running down the slab",
      "old Kannada letters, a small oil can, flowers at the foot", "close shot, 50 mm lens")], tag="oil")
B("ఆ నూనెని కాన్పు నొప్పుల్లో ఉన్న ఆడవాళ్ళ కడుపుకి రాస్తే, కాన్పు సులువు అవుతుందని నమ్మకం.",
  "Aa nooneni kaanpu noppullo unna aadavaalla kadupuki raasthe, kaanpu suluvu avuthundhani nammakam.", 4, [
    S("temple", "a small brass bowl of oil set on a stone step beside the inscribed slab", "a hand lifting the bowl",
      "drops of oil, marigolds", "macro shot, 100 mm lens", P="one woman's hand with glass bangles only")], tag="oil")
B("ఆ నూనె దెబ్బకే, శాసనం మధ్య భాగం చదవలేనంతగా అరిగిపోయిందని గెజెటీర్ రాసింది.",
  "Aa noone dhebbake, shaasanam madhya bhaagam chadhavalenanthagaa arigipoyindhani gazetteer raasindhi.", 4, [
    P(T_BW, "zoom_in")], tag="oil")
B("కానీ ఒక ప్రశ్న మిగిలింది. ఇసుక కింద ఉన్న గుళ్ళు, ఎందుకు అంత దెబ్బ తిన్నాయి?",
  "Kaani oka prashna migilindhi. Isuka kindha unna gullu, endhuku antha dhebba thinnaayi?", 4, [
    P(T_BURIED, "zoom_in"), S("ruin", "broken carved stones half in the sand under a grey sky",
                               "wind moving sand over the broken stones", "a carved lotus fragment, cracks",
                               "close shot, 50 mm lens", motion="zoom_in")])

# ================================================================ 4 THE DAM
B("ఇప్పుడు శాపాన్ని పక్కన పెట్టి, సైన్స్ ఏం చెబుతుందో చూద్దాం.",
  "Ippudu shaapaanni pakkana petti, science em chebuthundho choodhdhaam.", 5, [
    F("kaveri river", R_SUN, "pan_right"), P(R_SUN, "zoom_in")], search=R_SUN)
B("తలకాడుకి కొంచెం పైన, కావేరి మీద ఒక పాత ఆనకట్ట ఉంది.",
  "Thalakaaduki konchem paina, Kaaveri meedha oka paatha aanakatta undhi.", 5, [
    S("weir", "a long low old weir of rough granite blocks across a wide river, water spilling over",
      "the water pouring over the stones at dawn", "foam lines, a heron on the stones, a canal head",
      "wide low shot, 35 mm lens", label="MADHAVAMANTRI DAM", label_te="మాధవమంత్రి ఆనకట్ట",
      v=("water spills evenly over a long low weir of rough granite blocks across a wide river.",
         "white foam lines curl below the weir; mist drifts over the water.",
         "the camera pans very slowly along the weir; the dawn light stays steady to the end.",
         "slow pan right", "only water and mist move, the stones never move", "rushing water"))], tag="dam")
B("దాని పేరు మాధవమంత్రి ఆనకట్ట. దాని కాలువే, తలకాడు పొలాలకి నీళ్ళు ఇస్తుంది.",
  "Dhaani peru Maadhavamanthri aanakatta. Dhaani kaaluve, Thalakaadu polaalaki neellu isthundhi.", 5,
  scene=MAP([(HEMMIGE, "MADHAVAMANTRI DAM", 0.4), (TALAKADU, "TALAKADU", 1.6)],
            [[76.95, 12.15], [77.08, 12.25]], [(HEMMIGE, TALAKADU, 2.4)]), search=R_SUN, tag="dam")
B("ఇంకో వింత. ఆ కాలువ ఒకప్పుడు ఊరి మధ్య నుంచి వెళ్ళేది. ఇసుక దెబ్బకి, దాని దారే మారిపోయింది.",
  "Inko vintha. Aa kaaluva okappudu oori madhya nunchi velledhi. Isuka dhebbaki, dhaani dhaare maaripoyindhi.", 5, [
    S("town", "a narrow stone-lined irrigation canal choked with drifted sand in a village lane", "sand in the canal",
      "a footbridge slab, palms, a dry channel", "medium shot, 35 mm lens", P=NOBODY)], tag="canal")
B("కట్టింది విజయనగర కాలంలో, మాధవమంత్రి అనే మంత్రి అని చెబుతారు.",
  "Kattindhi Vijayanagara kaalamlo, Maadhavamanthri ane manthri ani chebuthaaru.", 5, [
    S("court", "a palm-leaf manuscript with old Kannada letters open on a wooden stand, a brass lamp",
      "the manuscript in the lamp light", "an iron stylus, a silk cloth", "close shot, 50 mm lens")], tag="dam")
B("ఆనకట్ట కట్టాక, నది నీళ్ళు ఒక కాలువ వైపు మళ్ళాయి.",
  "Aanakatta kattaaka, nadhi neellu oka kaaluva vaipu mallaayi.", 5,
  scene=DOC("Roy and Sethumadhav, Current Science 107(2), 2014, p. 247", CS14, "A DAM UPSTREAM",
            ["It is thought to have originated due to an \u2018eco-disaster\u2019 that lashed the region during the "
             "17th century.", Q_DAM], Q_DAM), search=R_SUN, tag="dam_effect")
B("కిందకి వచ్చే నీళ్ళు తగ్గాయి. నది మలుపులో ఉన్న ఇసుక తిన్నెలు, ఎండకి బయటపడ్డాయి.",
  "Kindhaki vachche neellu thaggaayi. Nadhi malupulo unna isuka thinnelu, endaki bayatapaddaayi.", 5, [
    S("river", "a wide dry pale sandbank on the inner side of a river bend, the water shrunk to a thin channel",
      "heat shimmer over the dry sand", "cracked mud at the edge, a stranded coracle", "wide shot, 24 mm lens",
      label="DRY SANDBANK", label_te="ఎండిన ఇసుక తిన్నె")], tag="dam_effect")
B("వానాకాలం గాలులు, ఆ ఇసుకని ఎత్తుకుని తలకాడు మీద పోశాయి.",
  "Vaanaakaalam gaalulu, aa isukani eththukuni Thalakaadu meedha poshaayi.", 5, [
    S("river", "wind lifting long streams of fine sand off a dry river sandbank toward distant temple towers",
      "sand streaming off the bank", "palms bending, dark clouds", "low wide shot, 24 mm lens",
      v=("wind lifts thin streams of fine sand off a dry riverbank sandbar.",
         "the sand drifts low across the ground toward distant palm trees.",
         "the camera holds; the grey light stays steady to the end.",
         "locked-off, steady", "only sand and palm leaves move", "strong wind")),
    F("sand dunes wind", T_BURIED, "pan_right")], tag="wind")
B("ఒక సైంటిస్ట్, నది దగ్గర్నుంచి ఊరి దాకా ఇసుకని పరీక్షించాడు.",
  "Oka scientist, nadhi dhaggarnunchi oori dhaakaa isukani pareekshinchaadu.", 5, [
    S("dunes", "sand samples in small glass jars lined up on a wooden board on the dune",
      "a hand writing a label on a jar", "a sieve, a notebook, a measuring tape", "close shot, 50 mm lens",
      P="a scientist's hands only, khaki sleeves")], tag="grains")
B("నది దగ్గర గులకరాళ్ళు ఎక్కువ. ఊరి వైపు వెళ్ళే కొద్దీ, సన్నని ఇసుక, మట్టి.",
  "Nadhi dhaggara gulakaraallu ekkuva. Oori vaipu velle koddhee, sannani isuka, matti.", 5,
  scene=SPLIT(R_SUN, "RIVER: GRAVEL", T_BURIED, "TOWN: FINE SAND"), search=T_BURIED, tag="grains")
B("దిబ్బల్లోని ఇసుక పసుపు రంగులో, ఒకే సైజులో ఉంటుంది. గాలి తెచ్చిన ఇసుకకి గుర్తు అదే.",
  "Dhibballoni isuka pasupu rangulo, oke sizulo untundhi. Gaali thechchina isukaki gurthu adhe.", 5, [
    S("dunes", "a hand letting fine yellow sand run through the fingers above a dune", "the sand falling",
      "uniform fine grains, sunlight on them", "macro shot, 100 mm lens", P="one hand only",
      label="WIND-BLOWN SAND", label_te="గాలి తెచ్చిన ఇసుక")], tag="wind")
B("అంటే శాపం కాదు. ఒక ఆనకట్ట వల్ల మొదలైన, పర్యావరణ ప్రమాదం అన్నమాట.",
  "Ante shaapam kaadhu. Oka aanakatta valla modhalaina, paryaavarana pramaadham annamaata.", 5, [
    P(T_PIT, "zoom_out"), S("weir", "the old granite weir seen from far away with the pale dunes on the horizon",
                             "the river and the dunes in one frame", "the canal, fields, eucalyptus",
                             "very wide shot, 24 mm lens", motion="zoom_out")], tag="eco")
B("కానీ ఇక్కడ లెక్క తప్పింది. ఆనకట్ట కట్టిన ఏడాది ఎప్పుడు?",
  "Kaani ikkada lekka thappindhi. Aanakatta kattina edaadhi eppudu?", 5, [
    P(V_OLD, "zoom_in"), F("river water flowing rocks", R_SUN, "pan_left")], tag="dam_date")
B("ఒక పేపర్ పదమూడు వందల ముప్పై ఆరు అంటుంది. ఇంకో పేపర్, పదిహేడో శతాబ్దం అంటుంది.",
  "Oka paper padhamoodu vandhala muppai aaru antundhi. Inko paper, padhihedo shathaabdham antundhi.", 5,
  scene=CHECK("ఆనకట్ట ఎప్పుడు?", [("1336?", False, 1.2), ("పదిహేడో శతాబ్దం?", False, 3.4),
                                   ("ఇంకా ముందా?", False, 5.0)]), search=V_OLD, tag="dam_date")
B("ఒక పాత తాళపత్రం అయితే, ఇంకా ఐదొందల ఏళ్ళ ముందే కట్టారని రాసింది.",
  "Oka paatha thaalapathram aithe, inkaa aidhondhala ella mundhe kattaarani raasindhi.", 5, [
    S("court", "an old bundle of palm-leaf manuscripts untied on a mat", "one leaf lifted to the light",
      "frayed thread, old Kannada letters, a lamp", "close shot, 50 mm lens")], tag="dam_date")
B("కానీ ఆ తాళపత్రాల్లోని లెక్కల్ని, పండితులే నమ్మలేదు. తల పట్టుకునే లెక్కలు అవి.",
  "Kaani aa thaalapathraalloni lekkalni, pandithule nammaledhu. Thala pattukune lekkalu avi.", 5, [
    P(T_BW, "zoom_in")], tag="dam_date")
B("ఇసుక ఎప్పుడు మొదలైంది అన్నదానిపైనా, ఒకే మాట లేదు.",
  "Isuka eppudu modhalaindhi annadhaanipainaa, oke maata ledhu.", 5, [
    P(T_BURIED, "pan_right"), S("dunes", "an excavation wall of sand showing many thin layers, one dark layer",
                                 "a finger pointing at the dark layer", "sand layers, a small trowel",
                                 "close shot, 50 mm lens", P="one hand only")], tag="sand_date")
B("ఒక పేపర్, పదహారో శతాబ్దం చివర్లో అంటుంది. తవ్వకాల టీమ్, పదిహేడో శతాబ్దం మధ్యలో అంటుంది.",
  "Oka paper, padhahaaro shathaabdham chivarlo antundhi. Thavvakaala team, padhihedo shathaabdham madhyalo antundhi.",
  5, scene=DOC("Talakadu: Buried in sands of time rich, historic Treasures emerge out these dunes", DC19,
               "MID-17TH CENTURY",
               ["Archaeological investigations have proved that the dunes formed in the town during the middle of "
                "the 17th century when south India faced a severe famine and drought with the south-westerly winds "
                "dropping fine grain sand in the Talakadu region."],
               "the dunes formed in the town during the middle of the 17th century",
               style="news", outlet="Deccan Chronicle", date="21 Jul 2019"), search=T_PIT, tag="sand_date")
B("అంటే రాణి కథకి ముందే, ఇసుక కదలడం మొదలై ఉండొచ్చు. ఈ విషయం గుర్తుంచుకోండి.",
  "Ante raani kathaki mundhe, isuka kadhaladam modhalai undochchu. Ee vishayam gurthunchukondi.", 5, [
    S("dunes", "a thin tongue of sand crossing a stone temple courtyard", "the first sand on the paving",
      "a carved step, a fallen flower", "low close shot, 35 mm lens")], tag="sand_date")
B("కానీ ఇంకో సైంటిస్ట్ టీమ్, ఇసుకొక్కటే దోషి కాదంటోంది.",
  "Kaani inko scientist team, isukokkate dhoshi kaadhantondhi.", 5, [
    P(T_BURIED, "zoom_in"), P(T_SCULPT, "zoom_in")])

# ================================================================ 5 AN EARTHQUAKE?
B("రెండు వేల పద్నాలుగులో, ఇద్దరు జియాలజిస్ట్స్ ఈ దిబ్బ మీద ఫీల్డ్ స్టడీ చేశారు.",
  "Rendu vela padhnaalugulo, iddharu geologists ee dhibba meedha field study chesaaru.", 5, [
    S("dunes", "two geologists' bags, a GPS unit and a hammer lying on a pale sand mound", "the kit set down",
      "a field notebook, a map, eucalyptus shade", "close shot, 50 mm lens"), P(T_PIT, "zoom_out")], tag="roy")
B("వాళ్ళకి ఒక వింత కనిపించింది. దిబ్బ పైభాగంలో, ఇసుక దాదాపు లేదు.",
  "Vaallaki oka vintha kanipinchindhi. Dhibba paibhaagamlo, isuka dhaadhaapu ledhu.", 5, [
    S("ruin", "reddish-brown hard ground with only a thin film of sand on top of a mound", "wind sweeping the thin sand",
      "broken brick pieces in the clay, a few stones", "low close shot, 35 mm lens")], tag="roy")
B("కానీ అక్కడి గుళ్ళు కూడా, ముక్కలు ముక్కలుగా పడిపోయి ఉన్నాయి.",
  "Kaani akkadi gullu kuudaa, mukkalu mukkalugaa padipoyi unnaayi.", 5, [
    S("ruin", "the scattered dressed stones of a fallen temple plinth on bare reddish ground",
      "the stones lying helter-skelter", "a carved moulding piece upside down, dry grass", "wide shot, 35 mm lens",
      label="RUINS", label_te="శిథిలాలు")], tag="roy")
B("ఇసుక బరువు వల్ల మాత్రమే, ఈ గుళ్ళు పడిపోలేదని వాళ్ళు రాశారు.",
  "Isuka baruvu valla maathrame, ee gullu padipoledhani vaallu raashaaru.", 5,
  scene=DOC("Roy and Sethumadhav, Current Science 107(2), 2014, p. 246", CS14, "NOT ONLY THE SAND",
            ["Our field studies coupled with archaeological reports on excavations indicate that the mound is not "
             "entirely made of dune sands.", Q_ROY], Q_ROY), search=T_BURIED, tag="roy")
B("ఒక జైన బసది దగ్గర, రాళ్ళు అటూ ఇటూ చెల్లాచెదురుగా పడి ఉన్నాయి.",
  "Oka Jaina basadhi dhaggara, raallu atuu ituu chellaachedhurugaa padi unnaayi.", 5, [
    S("ruin", "large dressed granite blocks lying scattered on the ground of a ruined Jain shrine site",
      "the blocks in grey light", "eucalyptus trunks, dry leaves, a broken lintel", "wide shot, 28 mm lens")],
  tag="quake")
B("మట్టి పొరల్లో, ఇటుక ముక్కలు, రాతి ముక్కలు, నది గులకరాళ్ళు కలిసిపోయి ఉన్నాయి.",
  "Matti poralo, ituka mukkalu, raathi mukkalu, nadhi gulakaraallu kalisipoyi unnaayi.", 5, [
    S("dig", "a trench wall showing a layer of broken bricks, stone pieces and small round pebbles in grey clay",
      "a trowel pointing at the mixed layer", "string line, a label tag", "close shot, 50 mm lens",
      P="one archaeologist's hand only")], tag="quake")
B("వాళ్ళ జవాబు... ఇక్కడ పెద్ద భూకంపాలు వచ్చి ఉండొచ్చు.",
  "Vaalla javaabu... ikkada pedhdha bhookampaalu vachchi undochchu.", 5, [
    S("ruin", "a cracked and sagging old brick gateway inside a temple compound", "dust falling from the crack",
      "fractured bricks, a leaning arch, sand at the base", "low wide shot, 24 mm lens",
      label="EARTHQUAKE?", label_te="భూకంపమా?")], reveal=True, tag="quake")
B("కావేరి వెంట ఒక ఫాల్ట్ జోన్ ఉందని, రెండు పేపర్లూ చెబుతున్నాయి.",
  "Kaaveri venta oka fault zone undhani, rendu paperluu chebuthunnaayi.", 5, [
    F("river aerial india", R_SUN, "zoom_out"), P(R_SUN, "pan_right")], tag="fault")
B("ఇదే నిజమైతే, కీర్తినారాయణ గుడి ఎందుకు కూలిందో కూడా అర్థమవుతుంది.",
  "Idhe nijamaithe, Keerthinaaraayana gudi endhuku koolindho kuudaa arthamavuthundhi.", 5, [
    P(K_PANO, "zoom_in"), P(K_1, "zoom_out")], search=K_PANO, tag="collapse")
B("ఆ గుడి అప్పటికే, ఒక పాత భూకంపం దెబ్బ తిని ఉండొచ్చని వాళ్ళ అంచనా.",
  "Aa gudi appatike, oka paatha bhookampam dhebba thini undochchani vaalla anchanaa.", 5, [
    S("ruin", "a long crack running up an old stone temple wall half buried in sand", "the crack in grey light",
      "shifted stone courses, sand in the gap", "close shot, 50 mm lens")], tag="collapse")
B("కానీ ఈ భూకంపం థియరీని అందరూ ఒప్పుకోలేదు. ఇది ఇంకా చర్చలోనే ఉంది.",
  "Kaani ee bhookampam theoryni andharuu oppukoledhu. Idhi inkaa charchalone undhi.", 5, [
    P(V_SHRINE, "zoom_in")], tag="quake")
B("ఇంకో విషయం దిమ్మతిరిగేలా చేస్తుంది. కీర్తినారాయణ గుడి కిందే, ఇంకా పాత కట్టడాలు ఉన్నాయి.",
  "Inko vishayam dhimmathirigelaa chesthundhi. Keerthinaaraayana gudi kindhe, inkaa paatha kattadaalu unnaayi.", 5, [
    S("dig", "a deep narrow excavation shaft beside a temple base showing an older stone wall far below",
      "a lamp lowered on a rope into the shaft", "wet sand walls, an older wall at the bottom",
      "top-down shot, 24 mm lens", P=NOBODY)], tag="below")
B("గోడలు, శాసనాలు, డ్రైనేజ్ పైపులు. చుట్టుపక్కల బావులు, ఒక జైన బసది, గాలిని ఆపే గోడ కూడా.",
  "Godalu, shaasanaalu, drainage paipulu. Chuttupakkala baavulu, oka Jaina basadhi, gaalini aape goda kuudaa.", 5,
  scene=CHECK("ఇసుక కింద", [("గోడలు, శాసనాలు", True, 0.6), ("డ్రైనేజ్ పైపులు", True, 2.0),
                              ("బావులు, బసది, గోడ", True, 3.6)]), search=T_PIT, tag="below")
B("అంటే ఈ ఇసుక కింద ఒక్క ఊరు కాదు. ఒకదాని మీద ఒకటి, ఊళ్ళ పొరలు.",
  "Ante ee isuka kindha okka ooru kaadhu. Okadhaani meedha okati, oolla poralu.", 5, [
    S("dig", "a cut-away view of an excavation showing stone walls at two different depths in the sand",
      "two levels of old walls, one above the other", "sand layers, a ladder", "wide shot, 28 mm lens",
      label="TWO LEVELS", label_te="రెండు పొరలు")], tag="levels")

# ================================================================ 6 THE OTHER TWO CURSES
B("మాలంగి దగ్గర కావేరిలో, నిజంగానే ఒక సుడిగుండం ఉంది.",
  "Maalangi dhaggara Kaaverilo, nijamgaane oka sudigundam undhi.", 6, [
    S("whirl", "a slow dark whirlpool in a wide river below a hard rocky bank, a village temple far behind",
      "the water turning in a wide circle", "foam rings, floating leaves, black rocks",
      "high wide shot, 35 mm lens", label="MALANGI", label_te="మాలంగి",
      v=("dark river water turns in one slow wide circle below black rocks.",
         "foam rings and a few leaves circle inward on the surface.",
         "the camera holds above; the grey light stays steady to the end.",
         "locked-off high angle", "only water, foam and leaves move", "deep rushing water"), hero=True)],
  tag="whirl")
B("ఒక సైంటిస్ట్ లాజిక్ సింపుల్. సుడిగుండం ముందే ఉంది కాబట్టే, రాణి అక్కడ దూకి ఉండొచ్చు.",
  "Oka scientist logic simple. Sudigundam mundhe undhi kaabatte, raani akkada dhooki undochchu.", 6, [
    P(R_SUN, "zoom_in"), S("river", "the rocky river bank at the deep pool, empty at dusk", "the empty bank",
                            "wet rocks, a jasmine string caught on a stone", "medium shot, 50 mm lens")],
  tag="whirl_first")
B("అంటే శాపం సుడిగుండాన్ని పుట్టించలేదు. సుడిగుండమే, శాపంలోకి వచ్చింది.",
  "Ante shaapam sudigundaanni puttinchaledhu. Sudigundame, shaapamloki vachchindhi.", 6, [
    S("whirl", "the whirlpool from water level, dark and smooth", "the surface curving down into the swirl",
      "spray, black water, grey sky", "water-level shot, 24 mm lens", motion="zoom_in")], tag="whirl_first")
B("ఇక ఆఖరి శాపం. మైసూరు రాజ కుటుంబంలో, వారసుల కష్టం నిజమేనా?",
  "Ika aakhari shaapam. Mysore raaja kutumbamlo, vaarasula kashtam nijamenaa?", 6, [
    S("court", "an old family tree chart drawn in ink on a long paper scroll on a wooden table",
      "the scroll unrolled under a lamp", "many names in boxes and lines, a brass paperweight",
      "top-down shot, 35 mm lens", label="FAMILY TREE", label_te="వంశవృక్షం")], tag="heirs")
B("ఆ సైంటిస్ట్, ప్యాలెస్ హెరిటేజ్ విభాగంలో ఉన్న ఫ్యామిలీ ట్రీని చెక్ చేశాడు.",
  "Aa scientist, palace heritage vibhaagamlo unna family treeni check chesaadu.", 6, [
    S("court", "a finger tracing lines on an old ink family tree chart", "the finger stopping at a box",
      "names, lines, a reading glass", "macro shot, 100 mm lens", P="one hand only")], tag="heirs")
B("పందొమ్మిది తరాల్లో, పది తరాలకి వారసుల సమస్య వచ్చిందని లెక్క తేల్చాడు.",
  "Pandhommidhi tharaallo, padhi tharaalaki vaarasula samasya vachchindhani lekka thelchaadu.", 6,
  scene=CHECK("పందొమ్మిది తరాలు", [("పది తరాలు: సమస్య", True, 1.4), ("తొమ్మిది తరాలు: లేదు", False, 3.0)]),
  search=V_OLD, tag="heirs", callout="10 / 19", sub="తరాల్లో వారసుల సమస్య")
B("కానీ ఆయన జవాబు వేరు. చాలా దత్తతలు, దగ్గరి బంధువుల్లోనుంచే జరిగాయి.",
  "Kaani aayana javaabu veru. Chaalaa dhaththathalu, dhaggari bandhuvullonunche jarigaayi.", 6, [
    S("court", "two small silver rings and a betel leaf on a plate, a ceremony set out in a lamp-lit hall",
      "the plate set down", "flowers, turmeric, a brass lamp", "close shot, 50 mm lens")], tag="adopt")
B("దగ్గరి బంధువుల మధ్య పెళ్ళిళ్ళ వల్ల వచ్చే జన్యు సమస్యలే, కారణం కావచ్చని ఆయన అంచనా.",
  "Dhaggari bandhuvula madhya pellilla valla vachche janyu samasyale, kaaranam kaavachchani aayana anchanaa.", 6, [
    F("diya lamp", V_HDR2, "zoom_in")], tag="adopt")
B("శాపం తర్వాత కొన్నేళ్ళకే, రాజుకి ఒక వారసుడు పుట్టాడని కూడా ఆయన రాశాడు. తర్వాత ఆ బాబు చనిపోయాడు.",
  "Shaapam tharvaatha konnellake, raajuki oka vaarasudu puttaadani kuudaa aayana raashaadu. Tharvaatha aa baabu "
  "chanipoyaadu.", 6, [
    S("court", "a small oil lamp burning beside an empty cradle in a palace room at night", "the lamp flickering",
      "a folded silk cloth, a string of beads", "close shot, 50 mm lens")], tag="heir_born")
B("ఇప్పుడు ఈ కథలో అతి పెద్ద ట్విస్ట్.",
  "Ippudu ee kathalo athi pedhdha twist.", 6, [
    P(T_BURIED, "zoom_in")])
B("శాపం పెట్టినప్పుడే, ఈ మూడు సంకేతాలు ఊళ్ళో కనిపిస్తూ ఉండొచ్చు.",
  "Shaapam pettinappude, ee moodu sankethaalu oollo kanipisthoo undochchu.", 6, [
    S("town", "sand already drifting along a lane of the 1600s past a temple wall, people looking at it from afar",
      "the first dune at the edge of town", "a temple tower, palms, a cart", "wide shot, 35 mm lens")],
  reveal=True, tag="moulded")
B("కనిపిస్తున్న వాటినే ఎవరో తెలివిగా, ఒక శాపం కథగా అల్లారని ఆయన వాదన.",
  "Kanipisthunna vaatine evaro thelivigaa, oka shaapam kathagaa allaarani aayana vaadhana.", 6, [
    P(T_SCULPT, "zoom_in"), S("court", "a storyteller's oil lamp and a palm-leaf book on a mat under a tree at night",
                               "villagers' shadows around the lamp", "the lamp, the leaves, a village wall",
                               "wide shot, 35 mm lens",
                               P="village listeners seen as dark silhouettes from behind")], tag="moulded")
B("మూడు శాపాలు, మూడు జవాబులు. ఇసుక, సుడిగుండం, వారసులు.",
  "Moodu shaapaalu, moodu javaabulu. Isuka, sudigundam, vaarasulu.", 6,
  scene=CHECK("మూడు జవాబులు", [("ఇసుక: ఆనకట్ట, గాలి", True, 0.8), ("సుడిగుండం: ముందే ఉంది", True, 2.0),
                                ("వారసులు: బంధువుల దత్తత", True, 3.2)]), search=T_BURIED, tag="answers")
B("అయినా ఒక ప్రశ్న మిగిలే ఉంది. ఈ దిబ్బ కింద, ఇంకా ఎన్ని గుళ్ళు నిద్రపోతున్నాయి?",
  "Ainaa oka prashna migile undhi. Ee dhibba kindha, inkaa enni gullu nidhrapothunnaayi?", 6, [
    S("dunes", "a smooth dune at dusk with the faint outline of a buried temple roof under the sand",
      "the last light on the dune", "a single stone finial showing, eucalyptus", "low wide shot, 24 mm lens")],
  tag="open")
B("ఇసుకా, భూకంపమా, మనుషుల తప్పా... ఏది ఎంత కారణం అన్నది, ఇంకా తేలలేదు.",
  "Isukaa, bhookampamaa, manushula thappaa... edhi entha kaaranam annadhi, inkaa thelaledhu.", 6, [
    P(V_HDR1, "zoom_out"), P(T_PIT, "pan_right")], tag="open")
B("ఒక్క మాటలో చెప్పాలంటే, ప్రకృతిని మనం మార్చితే, అది మన ఊళ్ళని మార్చేస్తుంది.",
  "Okka maatalo cheppaalante, prakruthini manam maarchithe, adhi mana oollani maarchesthundhi.", 6, [
    F("india river sunset", R_SUN, "zoom_out"), P(R_SUN, "zoom_in")])
B("నాలుగొందల ఏళ్ళుగా తలకాడు, ఆ మాటని ఇసుక రూపంలో చెబుతూనే ఉంది.",
  "Naalugondhala elluga Thalakaadu, aa maatani isuka roopamlo chebuthoone undhi.", 6, [
    S("dunes", "the carved stone tower top in the sand dune at sunset, the river shining beyond",
      "the sun going down behind the tower", "long shadows on the sand, birds over the river",
      "wide shot, 35 mm lens", v=("the sun sinks slowly behind a carved stone tower top standing in a sand dune.",
                                   "a little sand drifts over the dune crest; birds cross far away.",
                                   "the camera pulls back slowly; the warm light stays steady to the end.",
                                   "slow pull back", "only sand, birds and light move", "evening wind, birds"),
      hero=True)])
B("ప్రపంచం దాచిన ఇలాంటి నిజమైన కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti nijamaina kathala kosam, subscribe chesukondi.", 6, [
    P(V_WIDE, "zoom_out")])


# ---------------------------------------------------------------- one photo, shown once (or as a different close-up)
# Commons answered HTTP 429 for every further search on 2026-12-28, so the 19 photos above are all there is; a repeat
# becomes a close-up cut of another part of the same photo ("#NN", top or bottom band), then an AI still.
SLACK = {V_OLD: 25, V_DVARA: 25, V_PORCH: 25, V_WALL: 25, V_RELIEF: 25, K_PANO: 25, R_SUN: 25,
         V_HDR1: 15, V_HDR2: 15, V_TOWER: 15, V_SHRINE: 15, K_1: 15, K_0: 15}
ALT = {"V": ("temple", "the carved granite outer wall and pillared porch of an old Dravidian temple"),
       "K": ("hoy", "the stepped brick tower and stone hall of a Hoysala Vishnu temple beside sand"),
       "T": ("dunes", "old granite temple walls half buried in a pale sand dune"),
       "R": ("river", "the wide Kaveri river at evening with a coracle boat")}
KEY = {v: k[0] for k, v in globals().items() if isinstance(v, str) and v.startswith("File:") and k[:2] in
       ("V_", "K_", "T_", "R_")}


def _variants(f):
    out = [f]
    if f in SLACK:
        out += [f"{f}#0", f"{f}#{SLACK[f]}"]
    return out


used = {}


def _take(f):
    for v in _variants(f):
        if v not in used:
            used[v] = 1
            return v
    return None


for b in beats:
    sc = b.get("scene") or {}
    if sc.get("type") == "split":
        for side in ("left", "right"):
            got = _take(sc["split"][side]["search"])
            if got:
                sc["split"][side]["search"] = got
new_beats_shots = []
for i, b in enumerate(beats):
    keep = []
    for sh in b.get("shots", []):
        f = sh.get("search")
        if not (f or "").startswith("File:"):
            keep.append(sh)
            continue
        got = _take(f)
        if got:
            sh["search"] = got
            keep.append(sh)
        elif sh.get("footage"):
            sh.pop("pick", None)
            sh["search"] = {"V": "Talakadu temple", "K": "Kirtinarayana temple", "T": "Talakadu sand",
                            "R": "Kaveri river"}[KEY[f]]
            keep.append(sh)
        elif len(b.get("shots", [])) > 1 and keep:
            continue
        else:
            pre, subj = ALT[KEY[f]]
            keep.append(S(pre, subj, "a quiet moment at the site", "carved stone, sand, trees",
                          ["wide shot, 24 mm lens", "medium shot, 50 mm lens", "low angle, 35 mm lens"][i % 3],
                          motion=sh.get("motion", "zoom_in")))
    if b.get("shots"):
        b["shots"] = keep
    first = keep[0] if keep else None
    if first and first.get("search", "").startswith("File:") and len(first["search"]) <= 80:
        b["search"] = first["search"]


# ================================================================ PROOF TABLE
def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("The 1930 Mysore Gazetteer records that more than thirty temples are said to lie beneath the sand at Talakad; "
      "geologists describe a cluster of temples entombed under the sand mound.", ["thirty", "hook_sand"], "fact",
      [GAZ, CS14, LHI], Q_THIRTY),
    C("The old city of Talakad was buried beneath hills of sand nearly a mile long, with only the tops of two "
      "pagodas visible.", ["buried"], "fact", [GAZ, CS07, KT], Q_BURIED),
    C("The sand hills advanced on the town about 9-10 feet a year, mainly in the south-west monsoon, and people "
      "abandoned their houses and moved inland.", ["rate"], "fact", [GAZ, CS07, LHI], Q_RATE),
    C("The Gazetteer says people treated the sand as the curse and would do nothing without the Government; "
      "planting binding plants and casuarinas checked the drift with a good deal of success.", ["fate", "trees"],
      "fact", [GAZ, CS07],
      "by planting suitable binding plants to prevent the sand lifting, and groves of trees, especially casuarinas, "
      "which grow so well in sand, in order to stop its drifting with the wind."),
    C("Legend: the queen threw her jewel into the Kaveri, drowned herself opposite Malangi and uttered a three-fold "
      "curse: Talakad become sand, Malangi a whirlpool, the Mysore Rajas fail to beget heirs.",
      ["curse_legend"], "legend", [GAZ, CS07, DC19, LHI], Q_CURSE),
    C("The story says the queen owned a costly nose-jewel that Raja Wodeyar wanted, and he sent an army against "
      "Talakad.", ["jewel"], "legend", [GAZ, LHI, DC19],
      "It appears that Raja Wodeyar had been desirous of possessing a costly nose-jewel which was the property of the "
      "Rani"),
    C("The ailing viceroy Tirumala Raja (Sri Ranga Raya) of Seringapatam went to the temple at Talakad to be cured or "
      "to die there.", ["tirumala"], "fact", [GAZ, CS07, DC19],
      "being afflicted with an incurable disease, came to Talkad for the purpose of offering sacrifices in the temple "
      "of Vedesvara."),
    C("The prevailing tale says the viceroy suffered from the Rajpora, the 'royal boil'.", ["boil"], "legend",
      [GAZ], "being afflicted with the Rdjpora, or royal boil"),
    C("Legend of the name: two hunters, Tala and Kadu, cut a tree that wild elephants worshipped and found a god "
      "inside; two stone figures said to be them stand before a temple.", ["name"], "legend", [GAZ],
      "one tradition is that its name was derived from two Kirata brothers, Tala and Kadu"),
    C("Kirtinarayana's image is about 8 feet high and holds a discus, a conch, a lotus and a mace.", ["vishnu"],
      "fact", [GAZ, DC19],
      "The figure of Kirtinarayana, about 8 feet high, is well carved and stands on a high pedestal."),
    C("Oil poured on the inscription stone T.-Narsipur 5 was believed to ease childbirth; the oil made the middle of "
      "the inscription illegible.", ["oil"], "legend", [GAZ],
      "rendered illegible owing to the oil that is constantly poured over it in the belief that some of the oil in "
      "contact with the stone"),
    C("Raja Wodeyar of Mysore took Seringapatam in 1610.", ["y1610"], "fact", [GAZ, CS07, LHI], Q_1610),
    C("The queen's name and the date differ: the popular story says Alamelamma and 1610, the 1930 Gazetteer's Talkad "
      "entry says Rangamma and 1634.", ["names", "queen"], "disputed", [GAZ, CS07, LHI],
      "His wife Rangamma was left in charge of the Government of Seringapatam"),
    C("Talakadu is about 45 km (28 miles) from Mysore, near Seringapatam.", ["where"], "fact", [GAZ, KT, DC13],
      "Known for its sand dunes, Talakkad is located about 45 km from Mysore"),
    C("Talakad was the Ganga capital, where their kings were crowned; around 1004 the Cholas captured it and named "
      "it Rajarajapura.", ["ganga", "chola"], "fact", [GAZ, KT, LHI], Q_GANGA),
    C("The Hoysala king Vishnuvardhana drove the Cholas out and set up Kirtinarayana at Talakad in 1117, the same year "
      "as the god at Belur.", ["kirti1117"], "fact", [GAZ, CS14, LHI, DC19], Q_1117),
    C("After the Hoysala conquest Talkad was made up of seven towns and five mathas.", ["seven"], "fact",
      [GAZ, CS07],
      "After this time we find that Talkad was composed of seven towns and five mathas or monastic establishments."),
    C("The Vaidyesvara temple is built of granite; its outer walls carry miniature turrets, pilasters and figures of "
      "gods.", ["vaidya"], "fact", [GAZ, LHI],
      "The sculptures on the outer walls consist of miniature turrets, pilasters and figures of gods, etc."),
    C("The dvarapalakas of the Vaidyesvara temple are about 10 feet high.", ["dvara"], "fact", [GAZ, LHI],
      "The dvarapalakas, about 10 feet high, are the tallest that are known in the temples of the State."),
    C("The five lingas: Vaidyesvara, Patalesvara and Maralesvara at Talkad, Arkesvara at Vijayapura and Mallikarjuna "
      "at Mudukuthore.", ["five"], "fact", [GAZ, DC13, OI],
      "At Talkad are the Vaidyesvara, already mentioned, Patalesvara and Maralesvara temples"),
    C("Every few years, on a rare day, pilgrims visit all five temples in one day (Panchalinga Darshana); sand is "
      "cleared for it and lakhs come.", ["darshan"], "fact", [CS07, DC13, OI, HANS],
      "Lakhs of devotees queue up to get a glimpse of the five shivalingas"),
    C("A century ago Kirtinarayana was mostly buried, only its tower and the top of the front visible; sand was "
      "removed at the entrance so people could enter.", ["kirti_buried"], "fact", [GAZ, CS07],
      "It is, however, mostly buried in sand, only the tower over the garbhagriha and the top of the front portion "
      "being visible."),
    C("Excavations by the Karnataka archaeology department with the University of Mysore in the 1990s exposed the "
      "temples; Kirtinarayana was recovered in the mid-nineties.", ["dug"], "fact", [CS14, DC13B, DC19],
      "The temple after its recovery from a heap of sand dunes in the midnineties of the last century, collapsed in "
      "2000."),
    C("The excavated Kirtinarayana temple collapsed in 2000.", ["collapse"], "fact", [CS14, DC19],
      "The temple after its recovery from a heap of sand dunes in the midnineties of the last century, collapsed in "
      "2000."),
    C("The ASI dismantled Kirtinarayana from its foundation and rebuilt it; work taken up in 2009-10 was completed in "
      "2012.", ["rebuilt"], "fact", [DC19, CS14],
      "Its restoration was taken up in 2009-10 and completed in 2012."),
    C("Fields around Talakad are watered by the Madhavamantri anicut and channel on the Kaveri just above the town; "
      "the channel once ran through the town, but sand pushed its course a few hundred yards north.",
      ["dam", "canal"], "fact", [GAZ, CS07],
      "derived from the Madhavamantri anicut and channel."),
    C("A dam upstream diverted the Kaveri's water; the river's point bar dried, and monsoon winds carried the sand "
      "onto Talakad (the ecological-disaster explanation).", ["dam_effect", "wind", "eco"], "disputed",
      [CS14, CS07, LHI], Q_DAM),
    C("Sand grains change from gravel near the river to fine particles toward the town; the dune sand is uniformly "
      "fine and yellow, as wind-blown sand is.", ["grains", "wind"], "fact", [CS14, CS07, DC19],
      "The yellow coloured, uniformly fine-grained and homogeneous nature of the sand without any clay material in it "
      "provides further proof that the air-borne sand deposited as dunes"),
    C("The dam's date is disputed: 1336 (Ganeshaiah), the 17th century (Roy and Sethumadhav), and a manuscript "
      "verse giving a date nearly 500 years before Vidyaranya, which the Gazetteer's epigraphist called valueless.",
      ["dam_date"], "disputed", [GAZ, CS07, CS14],
      "The manuscript referred to above contains a verse giving Saka 816 as the date of the construction of the dam"),
    C("When the sand began is disputed: the end of the 16th century (Ganeshaiah) or the middle of the 17th century "
      "(Deccan Chronicle, citing archaeological work).", ["sand_date"], "disputed", [CS07, DC19],
      "Archaeological investigations have proved that the dunes formed in the town during the middle of the 17th "
      "century"),
    C("The mound covers about 4.5 sq km; about 10 m of dune sand lies where Old Talakad stood.", ["mound"], "fact",
      [CS14, DC19],
      "At present about 10 m thick deposits of dune sands occur in the eastern middle part of the sediment mound "
      "where the Old Talakad town existed."),
    C("Roy and Sethumadhav (2014): near the top of the mound sand is almost absent over badly damaged temples, so "
      "sand alone did not destroy them; they propose repeated earthquakes. Others disagree.",
      ["roy", "quake"], "disputed", [CS14, CS07, DC19], Q_ROY),
    C("A fault zone runs along the Kaveri in this region (Ganeshaiah; Roy and Sethumadhav cite Valdiya).", ["fault"],
      "fact", [CS07, CS14, DC19],
      "The Talakad sediment mound is sharply divided into two parts marked by straight-running tree line, which marks "
      "the trace of a fault"),
    C("Excavations exposed older structures: under Kirtinarayana a wall, inscriptions and drainage pipes; elsewhere "
      "ring wells, a Jain basadi and a wind-breaker wall; at least two levels of the town.",
      ["below", "levels"], "fact", [CS14, DC19],
      "Deep excavations revealed a wall, stone inscriptions and even drainage pipes"),
    C("A whirlpool exists at Malangi; Ganeshaiah argues it already existed and may have prompted her to jump there.",
      ["whirl", "whirl_first"], "disputed", [CS07, LHI, DC19],
      "Interestingly, all three scenarios have played out and stood the test of time."),
    C("Ganeshaiah examined the royal family tree kept at the Palace heritage division: lineage problems in 10 of 19 "
      "generations; adoptions from close kin may explain it (inbreeding depression); an heir was born a few years "
      "after the curse but died later.", ["heirs", "adopt", "heir_born"], "disputed", [CS07, LHI],
      "the family tree of the Wodeyars, since the 17th century, has had seven rulers who were adopted sons."),
    C("Ganeshaiah's thesis: the three 'curses' were already visible when the story arose, and the curse was "
      "intelligently moulded onto an ecological disaster.", ["moulded", "answers", "three_seen"], "disputed",
      [CS07, LHI],
      "Some say Talakadu was cursed; others believe it was a bizarre ecological phenomenon that spelled doom."),
]

# ================================================================ BOARD
board = {
    "topic": "Talakadu: the temple town buried under sand and the queen's curse",
    "category": "temple",
    "pick_of": "2026-12-28:temples-under-sand",
    "angle": "Talakadu on the Kaveri, an old Ganga and Hoysala capital buried under a sand mound; the curse the people "
             "blamed, told as a legend with its two names and dates; what the sand did (9-10 feet a year); what lies "
             "under it (Kirtinarayana dug out, collapsed in 2000, rebuilt by 2012); the two scientific answers that "
             "still argue (a dam and the monsoon wind; earthquakes); and the twist: the three 'curses' were already "
             "visible when the story was told",
    "title": "ఇసుకలో మునిగిపోయిన గుళ్ళు... రాణి శాపమేనా?! | Talakadu Curse Mystery Telugu",
    "title_b": "నాలుగొందల ఏళ్ళ శాపం నిజమేనా? | Talakadu Sand Temples Story Telugu",
    "search_te": "తలకాడు చరిత్ర, ఇసుకలో గుళ్ళు, శాపం",
    "thumbnail_text": "ఇసుకలో గుళ్ళు|శాపమేనా?",
    "thumbnail_visual": "a wide pale sand dune beside a river at evening with the carved granite top of an old South "
                        "Indian temple tower sticking out of it; one clear mystery detail: the rest of the temple "
                        "faintly outlined under the sand; natural warm evening light",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "ఏడాదికి|పది అడుగులు!",
         "visual": "a sand dune spilling over a village wall and burying a house door, natural daylight"},
        {"text": "రాణి శాపం|నిజమా?",
         "visual": "a woman in a red silk saree seen from behind on a rocky river bank above a dark whirlpool"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of the carved granite top of an old South Indian temple tower sticking out of "
                   "a smooth pale sand dune, sand grains on the stone tiers, whole inside the frame with empty space "
                   "above and on both sides, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of old granite temples half buried in pale sand dunes among tall eucalyptus trees "
                 "beside the Kaveri river in the evening sun, wide angle, a calm open sky on the right",
        "big": [["TALAKADU", "yellow"]],
        "label": "రాణి శాపమా?",
        "tag": "KARNATAKA | 1610",
        "chips": [["30+", "TEMPLES IN SAND"], ["10 FT", "SAND A YEAR"]],
        "photos": [
            {"search": T_BURIED, "title_has": "A temple buried in the sand", "caption": "TEMPLE IN THE SAND"},
            {"search": V_WIDE, "title_has": "Vaidyanatheshwara Temple Thalakadu", "caption": "VAIDYESHWARA TEMPLE"},
        ],
    },
    "description": [
        "కావేరి ఒడ్డున ఉన్న తలకాడు, ఒకప్పుడు గంగ రాజుల రాజధాని. ఇప్పుడు ఆ పాత ఊరు ఒక పెద్ద ఇసుక దిబ్బ కింద ఉంది. "
        "ఒక రాణి నదిలో దూకే ముందు మూడు శాపాలు పెట్టిందని కథ: తలకాడు ఇసుక అవ్వాలి, మాలంగి సుడిగుండం అవ్వాలి, "
        "మైసూరు రాజులకి పిల్లలు పుట్టకూడదు. ఆ కథని కథగానే చెప్పాం.",
        "ఇసుక ఏడాదికి పది అడుగులు ఎలా ముందుకు వచ్చింది, ఇసుక కింద నుంచి తీసిన కీర్తినారాయణ గుడి ఎందుకు కూలింది, "
        "ఒక ఆనకట్టా, భూకంపాలా, ఏది కారణం... రెండు సైన్స్ పేపర్లు ఏం చెబుతాయో, ఇంకా ఏ విషయంలో ఒకే మాట లేదో "
        "ఈ వీడియోలో ఉంది.",
        "Why are the temples of Talakadu, on the Kaveri near Mysuru in Karnataka, buried under sand? The legend of the "
        "queen's three-fold curse (Alamelamma or Rangamma), the sand that advanced 9-10 feet a year, the Ganga "
        "capital and Rajarajapura, Vishnuvardhana's Kirtinarayana temple (1117), the Panchalinga Darshana, and the "
        "two scientific answers: the Madhavamantri dam and the monsoon wind (Ganeshaiah, Current Science 2007) and "
        "earthquakes (Roy and Sethumadhav, Current Science 2014). Strongest sources: Mysore Gazetteer Vol. V (1930); "
        "K. N. Ganeshaiah, Current Science 93(11), 2007; A. B. Roy and M. S. Sethumadhav, Current Science 107(2), "
        "2014; Deccan Chronicle (2013, 2019); Karnataka Tourism.",
    ],
    "tags": ["Talakadu", "Talakadu temple", "Talakadu curse", "Talakadu mystery Telugu", "Alamelamma curse",
             "Mysore Wodeyar curse", "temples buried in sand", "Vaidyeshwara temple Talakadu",
             "Kirtinarayana temple", "Panchalinga Darshana", "Karnataka temples", "Kaveri river",
             "temple mystery Telugu", "Telugu documentary", "Telugu facts"],
    "chapters": ["ఇసుకలో గుళ్ళు", "రాణి శాపం", "ఇసుక వచ్చింది", "ఇసుక కింద రాజధాని", "తవ్వి తీసిన గుడి",
                 "సైన్స్ ఏం చెబుతుంది?", "మిగిలిన రెండు శాపాలు"],
    "sources": [
        {"title": "Mysore Gazetteer, Vol. V (C. Hayavadana Rao, 1930): Talkad, pp. 842-849", "url": GAZ},
        {"title": "K. N. Ganeshaiah, The Thalakaadu phenomenon: a miracle or an ecological disaster?, Current "
                  "Science 93(11), 2007, pp. 1495-1500", "url": CS07},
        {"title": "A. B. Roy and M. S. Sethumadhav, The 'mystic' sand dune-covered temples of Talakad, Current "
                  "Science 107(2), 2014, pp. 246-254", "url": CS14},
        {"title": "Deccan Chronicle (21 Jul 2019): Talakadu, buried in sands of time", "url": DC19},
        {"title": "Deccan Chronicle (2 Dec 2013): Thousands visit Talakkad town", "url": DC13},
        {"title": "Deccan Chronicle (4 Dec 2013): Talakkadu gears up for excavation of ancient temple", "url": DC13B},
        {"title": "Karnataka Tourism (Govt. of Karnataka): Talakadu", "url": KT},
        {"title": "Live History India (2019): Talakadu, a town buried under Kaveri's sands", "url": LHI},
    ],
    "comment": "ఇసుకకి కారణం శాపమా, ఆనకట్టా, భూకంపమా? మీకు ఏది నిజం అనిపిస్తోంది? కామెంట్‌లో చెప్పండి.",
    "clip_board": SLUG,
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("కానీ కథ ఇక్కడితో"), "to": at("మైసూరు రాజులకి, పిల్లలు"),
     "title": "రాణి పెట్టిన మూడు శాపాలు! | Talakadu Curse Story Telugu",
     "comment": "ఆ రాణి శాపం నిజంగా పని చేసిందంటారా? మీ మాట చెప్పండి."},
    {"from": at("ఒక ఊరి మీదకి, ఇసుక"), "to": at("జనం దాన్ని రాణి శాపం"),
     "title": "ఏడాదికి పది అడుగులు కదిలే ఇసుక! | Talakadu Sand Dunes Telugu",
     "comment": "మీ ఊరి మీదకి ఇసుక వస్తుంటే మీరేం చేసేవారు?"},
    {"from": at("కీర్తినారాయణ గుడి. వందేళ్ళ"), "to": at("అంత కష్టపడి బయటికి"),
     "title": "ఇసుక నుంచి తీశారు... కూలిపోయింది! | Kirtinarayana Temple Talakadu Telugu",
     "comment": "ఇసుక కింద ఇంకా ఎన్ని గుళ్ళు ఉండొచ్చు అనుకుంటున్నారు?"},
    {"from": at("మాలంగి దగ్గర కావేరిలో"), "to": at("ఇక ఆఖరి శాపం"),
     "title": "శాపం ముందా, సుడిగుండం ముందా? | Malangi Whirlpool Telugu",
     "comment": "సుడిగుండం ముందే ఉండి ఉంటుందా? మీకేమనిపిస్తోంది?"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / f"{SLUG}.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos/footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
