"""Builds boards/queue/sangameswaram.json: two Sangameswara temples, one river, one dam.

Queued script (queue writer, 2026-12-23; LOCAL TELUGU PLACES #1 in research/TOPIC_IDEAS.md). The evening routine
releases it as boards/<date>.json (keeps "clip_board": "sangameswaram").
    python3.13 research/build_sangameswaram_board.py [queue_order]
    python3.13 -m ytauto.cta boards/queue/sangameswaram.json      # the mid-video request, after every rebuild

ANGLE: the Sangameswara temple at the Krishna-Bhavanasi confluence (Nandyal district, AP) spends most of the year
under the Srisailam backwater and comes up in summer; its twin, the early-Chalukyan Kudali-Sangamesvara temple at the
Krishna-Tungabhadra confluence (Kudavelli, then Mahbubnagar, now Telangana), was excavated by the ASI before the water
came (two foreign gold coins: Constantius II and Anastasius), taken apart in dry-stone courses and rebuilt at Alampur,
25 km away. The neem-wood linga and Dharmaraja are told as BELIEFS; the temple's date is told as DISPUTED (the same
NCF document says 740 AD and "pre-Pulakesin-II"); nobody has tested the "wooden linga", and the script says so.

PROOF FIRST, every source opened in the writing session (2026-12-23):
- ASI, Indian Archaeology 1978-79 - A Review (archive.org, text PDF): the Kudavelli excavation "before its
  submergence due to the Srisailam Irrigation Hydel Project" at the Krishna-Tungabhadra confluence; Period I (4th-6th
  c. AD) walls and brick shrines under the "Sangamesvara temple, built in eighth century A.D."; two gold coins of
  Constantius II (AD 337-361) and Anastasius (AD 491-518), perforated as pendants; the two Kudavelli inscriptions
  (8th-century Telugu-Kannada characters; Saka 1646 = AD 1724, gifts to the principal deity Sangamesvara); the Temple
  Survey Project's documentation of "temple-complexes getting submerged under the Srisailam Project"; dry construction
  with metal ties (p. 118); jungle clearing and start of dismantling (no. 241, p. 143).
- ASI, Indian Archaeology 1979-80 - A Review: plaster removed from sikhara and mukha-mandapa, "the detailed
  architectural drawings to scale were prepared to transplant the temple built in dry stone masonry" (no. 255).
- ASI, Indian Archaeology 1980-81 - A Review: "The entire temple with its prakara has been dismantled and shifted to
  Alampur, which is 25 km away from the original temple site, for its reconstruction" (no. 242).
- ASI, Indian Archaeology 1982-83 - A Review: excavation under the garbha-griha "necessary for reconstructing the
  complex at a new site", first working level at 7.45 m, ant-hill earth and taki-slab layers, the "Agadikola Sri"
  slab in Chalukyan characters of the early sixth century; the 23 Papanasi temples (A to W) dismantled and shifted;
  clearance of the new site. 1984-85: Papanasi basement stones and linga moved to the stackyard.
- National Culture Fund (Ministry of Culture), "Monuments of Telangana under Hyderabad Circle" (ncf.nic.in PDF):
  "Kudavelly Sangameswara is derived from the word Sangam meaning confluence"; "dated to pre-Pulakesin-II (r. 610-642
  CE) time period and is the oldest of all the Chalukyan temples at Alampur"; shifted to Alampur in 1979 because of
  the Srisailam dam; the same page's heading "built by Chalukya ruler Pulakesin II in 740 AD"; the Papanasi temples
  "transplanted on a higher place ... as a result of the Srisailam Dam".
- Coin Hoards of the Roman Empire (Ashmolean, Oxford: chre.ashmus.ox.ac.uk/reference/5122): Ghosh & Ismail 1980,
  "Two foreign gold coins from excavation at Kudavelli, District Mahabubnagar", J. Numismatic Society of India.
- Nandyal district (Govt. of AP, nandyal.ap.gov.in/temple-tourism): "Sangameswaram is a place where seven rivers
  joints and known on Saptanadi Sangameswaram"; the six rivers that join the Krishna; "It was known that Darmaraja of
  Pandawas established sivalingam at the junction of the rivers"; "Normally most of the time this temples is
  submerged in Srisailam back water. It appears in Summer Season"; Srisailam "one of the twelve Jyotirlingams".
- Deccan Chronicle (30 Aug 2026; 13 Jan 2025), The Federal (18 Jul 2022), The Hans India (26 Jan 2023), eSamskriti
  (Sudha Raju, Temples of Alampur), V. Gopalan (Sangameswara Temple, Alampur): press/second sources only.
- Not reachable from this session: The Hindu (search 500, articles blocked), Britannica (blocked), Google Books
  (captcha), web.archive.org (blocked), Telangana/AP tourism sites (timeouts). asihyderabadcircle.com is no longer
  the ASI's site (a spam page now) and is NOT cited. Wikipedia was used for leads only.
- Commons/Openverse answered HTTP 429 all session: real-photo shots carry `search` only (no `pick`); enhance.py
  tops them up at render time. No real person appears; priests and ASI workers are roles, seen from behind.
Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 8

# ---------------------------------------------------------------- shared look
RIVER = ("the wide Krishna river between the low rocky Nallamala hills of Rayalaseema, Andhra Pradesh: green-brown "
         "water, dry scrub forest on the slopes, sandbanks")
SUBMERGED = ("a huge still reservoir in the Nallamala hills, Andhra Pradesh: only the carved stone tower (shikhara) of "
             "an old South Indian Shiva temple rises above the water, distant hills")
EMERGED = ("an old stone Shiva temple of Andhra on wet cracked mud after the reservoir has gone down: algae-stained "
           "granite walls, a small pillared mandapa, puddles, the water shining behind")
SANCTUM = ("a small dim granite sanctum of an old Andhra Shiva temple: a dark wooden linga on a stone pedestal, brass "
           "oil lamps, a wet stone floor, marigold garlands")
KUDAVELLI = ("an early Chalukyan stone temple of the Deccan at a river confluence: a curved northern-style tower with "
             "an amalaka on top, a pillared porch, a stone enclosure wall, palm trees, the wide river behind")
DIG = ("a 1978 Indian archaeological excavation beside an old stone temple: square trenches, wooden pegs and strings, "
       "sieves, cane baskets of earth, a canvas tent")
CAMP = ("a 1980 temple dismantling site in the Deccan: carved stone blocks laid in long rows on the ground, a wooden "
        "tripod hoist with chains, a tarpaulin shed, an old lorry")
ALAMPUR = ("the rebuilt early-Chalukyan Sangamesvara temple on open high ground near Alampur, Telangana: curved stone "
           "tower, pillared porch, a lawn and a low wall, the Tungabhadra plain behind")
DAM = ("a huge masonry-and-concrete gravity dam across a river gorge in the Nallamala hills, Andhra Pradesh: tall "
       "spillway gates, a vast reservoir behind it")
MYTH = ("a mythic river confluence in an ancient forest: several streams meeting in a wide sandy bed, huge old trees, "
        "misty hills, a neem tree on the bank")
OFFICE = ("a 1980 government drawing office: a large drafting table with ink drawings of a temple elevation, set "
          "squares, a brass lamp, files tied with red tape")

NOBODY = "no people visible"
PRIESTS = ("an elderly Andhra temple priest in a white dhoti and angavastram, bare-chested, sacred thread, vibhuti "
           "lines on the forehead, seen from behind or at a distance")
DEVOTEES = ("Andhra village devotees: men in white dhotis and shirts, women in cotton sarees with flowers in their "
            "hair, seen from behind")
ASI = ("Indian archaeology workers of 1978-80 seen from behind: men in khaki shirts and trousers or white dhotis, "
       "cloth caps, measuring tapes and notebooks")
PANDAVA = ("a mythic prince of the epic age seen from behind (a role, never a portrait): long dark hair tied up, white "
           "silk dhoti, gold armlets, a cloth over the shoulder")

HOT = "hot dry summer air, a little haze"
STILL = "still humid air, calm water"
MONSOON = "monsoon clouds, light rain on the water"
INDOOR = "still air inside, dust in the light"

GOLDEN = "low golden-hour sun, long shadows"
DAY = "clear hard daylight"
LAMP = "warm flickering oil-lamp light, deep shadows"
DAWN = "soft blue dawn light, mist on the water"
OVER = "flat grey overcast light"

G_DOC = "warm earth tones, gentle contrast, natural documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_ARCH = "slightly faded 1970s colour film look, warm and grainy"
G_EPIC = "painterly epic realism, deep blue and gold, cinematic haze"

AVOID = ("English text, readable signs, North Indian or Mughal domes, Thai or Chinese temples, modern phones, "
         "plastic, cartoon style, skulls, gore")

PRE = {
    "river": dict(P=NOBODY, S=RIVER, W=HOT, L=GOLDEN, G=G_DOC),
    "sub": dict(P=NOBODY, S=SUBMERGED, W=STILL, L=DAWN, G=G_MYST),
    "emer": dict(P=NOBODY, S=EMERGED, W=HOT, L=DAY, G=G_DOC),
    "sanc": dict(P=PRIESTS, S=SANCTUM, W=INDOOR, L=LAMP, G=G_MYST),
    "kuda": dict(P=NOBODY, S=KUDAVELLI, W=HOT, L=GOLDEN, G=G_ARCH),
    "dig": dict(P=ASI, S=DIG, W=HOT, L=DAY, G=G_ARCH),
    "camp": dict(P=ASI, S=CAMP, W=HOT, L=DAY, G=G_ARCH),
    "alam": dict(P=NOBODY, S=ALAMPUR, W=HOT, L=GOLDEN, G=G_DOC),
    "dam": dict(P=NOBODY, S=DAM, W=MONSOON, L=OVER, G=G_MYST),
    "myth": dict(P=PANDAVA, S=MYTH, W=STILL, L=DAWN, G=G_EPIC),
    "office": dict(P=ASI, S=OFFICE, W=INDOOR, L=LAMP, G=G_ARCH),
}


def S(pre, subject, moment, details, camera, motion="zoom_in", label="", label_te="", v=None, hero=False,
      frm=None, P=None, cue=""):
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
        s["clip_from"] = frm or "text"
        if hero:
            s["hero"] = True
    return s


def P(q, motion="zoom_in"):
    """A real archive photo shot (no label, rule 5)."""
    return {"search": q, "motion": motion}


def F(q, photo, motion="zoom_in"):
    """A real free-licensed footage shot with its fallback photo."""
    return {"footage": q, "search": photo, "motion": motion}


beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, search="Sangameswara Temple Alampur", tag=None,
      callout="", sub=""):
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
NANDYAL = "https://nandyal.ap.gov.in/temple-tourism/"
NCF = "https://ncf.nic.in/assets/images/Telangana%20under%20Hyderabad%20Circle.pdf"
IAR79 = "https://archive.org/details/indianarchaeology197879areview_173_b"
IAR80 = "https://archive.org/details/indianarchaeology197980areview_675_H"
IAR81 = "https://archive.org/details/indianarchaeology198081areview_317_L"
IAR83 = "https://archive.org/details/indianarchaeology198283areview_186_b"
IAR85 = "https://archive.org/details/indianarchaeology198485areview_374_U"
CHRE = "https://chre.ashmus.ox.ac.uk/reference/5122"
DC26 = ("https://www.deccanchronicle.com/southern-states/andhra-pradesh/"
        "andra-pradesh-devotees-must-wait-till-march-for-sangameswara-darshan-1983530")
DC25 = ("https://www.deccanchronicle.com/southern-states/andhra-pradesh/"
        "sangameswaram-shiva-temple-re-emerges-1854008")
FED = ("https://thefederal.com/states/south/andhra-pradesh/"
       "when-sighting-of-sangameshwara-temple-means-drought-and-misery-for-farmers")
HANS = "https://www.thehansindia.com/amp/andhra-pradesh/sangameshwara-temple-surfaces-in-river-krishna-779248"
ESAM = "https://esamskriti.com/e/Culture/Indian-Culture/Temples-Of-Alampur,-Telangana-1.aspx"
VGO = "https://vgopalan.myportfolio.com/sangameswara-temple"

IAR_SRC = "ASI, Indian Archaeology - A Review"
SANGAM, ALAMPUR_LL = [78.3307, 16.0237], [78.1351, 15.88]
DAM_LL, SRISAILAM, KURNOOL, HYD = [78.897, 16.0868], [78.8726, 16.075], [78.0425, 15.8309], [78.4741, 17.3606]
MUCHUMARRI = [78.3061, 15.9704]

T_SUB = "Sangameswaram temple Srisailam backwater"
T_ALAM = "Sangameswara Temple Alampur"
T_RIVER = "Krishna river Andhra Pradesh"
T_DAM = "Srisailam Dam"

# ================================================================ 0 HOOK
B("ఈ క్షణం, కృష్ణా నది నీళ్ళ అడుగున... ఒక శివాలయం మునిగి ఉంది.",
  "Ee kshanam, Krishna nadhi neella aduguna... oka Shivaalayam munigi undhi.", 0, [
    S("sub", "the carved stone tower of an old Shiva temple standing alone in the middle of a vast still reservoir",
      "the impossible moment: only the top of the temple tower breaks the surface, the rest of the temple is under "
      "the water",
      "wet dark granite courses of the tower, a small stone kalasha on top, green algae lines, ripples around it",
      "slow low push over the water towards the tower, 35 mm lens, tower on the left third", label="UNDER WATER",
      label_te="నీళ్ళ అడుగున", hero=True, v=(
          "dawn mist drifts over a vast still reservoir; a stone temple tower stands alone in the water.",
          "small ripples spread from the tower's base; mist slides slowly past the carved stone.",
          "the camera settles closer; a thin line of sunlight touches the wet top of the tower.",
          "slow push in just above the water, steady", "gentle ripples, drifting mist, no splashes",
          "soft lapping water, distant birds"))], tag="hook_sub", search=T_SUB)
B("ఇది పాడుబడిన గుడి కాదు. ఎండాకాలం వస్తే, మళ్ళీ పైకి వస్తుంది.",
  "Idhi paadubadina gudi kaadhu. Endaakaalam vasthe, mallii paiki vasthundhi.", 0, [
    S("emer", "an old stone Shiva temple standing on wet cracked mud with the reservoir pulled far back behind it",
      "the temple stands in the open again after months under water",
      "algae-stained walls, a mud line half way up the tower, puddles shining around the steps",
      "wide eye-level shot, 24 mm lens, temple in the centre"),
    P(T_SUB)], tag="hook_sub", search=T_SUB)
B("ఇది ఊహించి చెప్తున్న కథ కాదు. నంద్యాల జిల్లా గవర్నమెంట్ సైట్‌లోనే ఉంది.",
  "Idhi oohinchi chepthunna katha kaadhu. Nandhyaala jillaa Government site lone undhi.", 0,
  scene=DOC("Nandyal District, Govt. of Andhra Pradesh: Temple Tourism", NANDYAL, "SAPTANADI SANGAMESWARAM",
            ["Sangameswaram is a place where seven rivers joints and known on Saptanadi Sangameswaram.",
             "Normally most of the time this temples is submerged in Srisailam back water.",
             "It appears in Summer Season, this is situated 81 km from the Kurnool."],
            "Normally most of the time this temples is submerged in Srisailam back water."),
  tag=["hook_sub", "proof_gov"], search=T_SUB)
B("ఏడాదిలో ఎక్కువ రోజులు శ్రీశైలం బ్యాక్‌వాటర్‌లో మునిగే ఉంటుంది. సమ్మర్‌లో బయటపడుతుంది.",
  "Edaadhilo ekkuva rojulu Srisailam backwater lo munige untundhi. Summer lo bayatapaduthundhi.", 0, [
    S("sub", "the top of a stone temple tower just above a calm reservoir, hills behind",
      "the water line sits right under the tower's kalasha",
      "a white heron standing on the stone top, reflections of the tower in the water",
      "wide telephoto shot from the shore, 85 mm lens", motion="pan_right")], tag="hook_sub", search=T_SUB)
B("ఈ డిసెంబర్‌లో కూడా, ఆ గర్భగుడి నిండా నీళ్ళే.",
  "Ee December lo kuudaa, aa garbhagudi nindaa neelle.", 0, [
    S("sanc", "the inside of a small stone sanctum filled with still green water up to the ceiling, seen underwater",
      "the flooded sanctum, a dark linga shape below the surface",
      "silt drifting, a stone doorway frame, faint shafts of light from above the water",
      "underwater wide shot, 20 mm lens", P=NOBODY)], tag="now", search=T_SUB)
B("కానీ అసలు ట్విస్ట్ ఏంటంటే... అదే కృష్ణ ఒడ్డున, ఇంకో సంగమేశ్వర గుడి ఉండేది.",
  "Kaani asalu twist entante... adhe Krishna odduna, inko Sangameshwara gudi undedhi.", 0, [
    S("kuda", "a second old stone temple with a curved northern-style tower on a high river bank at a confluence",
      "the first view of the twin temple, long ago, before any dam",
      "palm trees, a stone enclosure wall, two rivers meeting in the background",
      "wide high-angle shot, 28 mm lens", label="TWIN TEMPLE", label_te="రెండో గుడి")], tag="twin",
  search=T_ALAM)
B("నీళ్ళు దాన్ని మింగకముందే, రాయి రాయిగా విప్పి... వేరే ఊరికి మోసుకెళ్ళారు!",
  "Neellu dhaanni mingakamundhe, raayi raayigaa vippi... vere ooriki mosukellaaru!", 0, [
    S("camp", "a carved temple stone block being lifted by a wooden tripod hoist with chains",
      "one carved block hangs in the air above rows of numbered stones",
      "chains, a painted number on the stone, dust, workers' hands on the ropes",
      "low-angle medium shot, 35 mm lens", cue="రాయి"),
    S("alam", "the rebuilt stone temple standing on high open ground at golden hour",
      "the temple whole again, far from its river", "a curved tower, a pillared porch, a lawn, a low wall",
      "wide shot, 24 mm lens", motion="zoom_out", cue="మోసుకెళ్ళారు")], reveal=True, tag="twin", search=T_ALAM)
B("ఒకే పేరు, ఒకే నది, ఒకే డ్యామ్. రెండు గుళ్ళు, రెండు దారులు.",
  "Oke peru, oke nadhi, oke dam. Rendu gullu, rendu dhaarulu.", 0,
  scene=MAP([(SANGAM, "SANGAMESWARAM", 0.3), (DAM_LL, "SRISAILAM DAM", 1.3), (ALAMPUR_LL, "ALAMPUR", 2.3),
             (KURNOOL, "KURNOOL", 3.0)], [[77.9, 15.7], [79.0, 16.25]]), tag="map1", search=T_RIVER)
B("కర్నూలుకి దగ్గర్లో, ఆంధ్రా తెలంగాణా బార్డర్ మీదే ఈ కథ అంతా.",
  "Karnooluki dhaggarlo, Andhra Telangana border meedhe ee katha anthaa.", 0, [
    F("krishna river", T_RIVER), P(T_RIVER, "pan_left")], tag="map1", search=T_RIVER)
B("ఒక గుడి నీళ్ళతో కలిసి బతకడం నేర్చుకుంది. ఇంకోటి బతకడానికి ఊరే మార్చుకుంది.",
  "Oka gudi neellatho kalisi bathakadam nerchukundhi. Inkoti bathakadaaniki oore maarchukundhi.", 0, [
    S("sub", "a temple tower in the water at dusk, a small fishing coracle far away",
      "the lonely tower at the end of the day", "a round coracle, orange sky reflected, ripples",
      "wide shot, 35 mm lens", motion="pan_left")], search=T_SUB)
B("ఆ రెండో గుడి కింద తవ్వితే, ఒక రోమన్ చక్రవర్తి బంగారు నాణెం దొరికింది.",
  "Aa rendo gudi kinda thavvithe, oka Roman chakravarthi bangaaru naanem dhorikindhi.", 0, [
    S("dig", "a worn gold coin with a Roman emperor's profile lying in brown excavation soil",
      "the gold coin just uncovered, catching the light",
      "a small perforation near the rim, a soft brush beside it, soil crumbs",
      "macro close-up, 100 mm lens", P=NOBODY, label="ROMAN GOLD", label_te="రోమన్ బంగారం")],
  tag="coin_tease", search="Roman gold coin Constantius II")
B("ఇది ఎలా జరిగిందో, ఒక్కో ఆధారంతో చూద్దాం. ముందు ఆ మునిగే గుడి దగ్గరికి వెళ్దాం.",
  "Idhi elaa jarigindho, okko aadhaaramtho chooddhaam. Mundhu aa munige gudi dhaggariki veldhaam.", 0, [
    F("krishna river boat", T_RIVER, "pan_right")], search=T_RIVER)

# ================================================================ 1 SEVEN RIVERS
B("నంద్యాల జిల్లా, కొత్తపల్లి మండలం. నల్లమల కొండల మధ్య ఒక చిన్న ఊరు.",
  "Nandhyaala jillaa, Kotthapalli mandalam. Nallamala kondala madhya oka chinna ooru.", 1, [
    S("river", "a small Andhra village of tiled houses on a hill slope above a wide river among rocky hills",
      "a quiet morning view of the village above the water",
      "neem trees, a dirt road, cattle, smoke from one kitchen, the river beyond",
      "wide high-angle shot, 24 mm lens", P=DEVOTEES, motion="pan_right"),
    F("india village", T_RIVER)], tag="place", search=T_RIVER)
B("ఆ ఊరి పేరే సంగమేశ్వరం. సంగమం అంటే, నదులు కలిసే చోటు.",
  "Aa oori pere Sangameshwaram. Sangamam ante, nadhulu kalise chotu.", 1, [
    S("river", "two rivers of slightly different colours meeting in one wide bed between rocky hills",
      "the line where the two waters join", "a darker stream and a lighter stream, sandbanks, a few boulders",
      "aerial wide shot, 24 mm lens", label="SANGAMAM", label_te="నదులు కలిసే చోటు")], tag="place",
  search=T_RIVER)
B("ఈ చోటుకి ఇంకో పేరుంది. సప్తనది సంగమం... అంటే ఏడు నదుల కలయిక.",
  "Ee chotuki inko perundhi. Sapthanadhi sangamam... ante edu nadhula kalayika.", 1, [
    S("myth", "seven streams of water flowing together into one wide river in an ancient forest valley",
      "the seven streams joining as one", "sunlight on each stream, huge old trees, sandbanks between the streams",
      "aerial wide shot, 20 mm lens", P=NOBODY, motion="zoom_out")], tag="seven", search=T_RIVER)
B("గవర్నమెంట్ లిస్ట్ ప్రకారం, కృష్ణలో కలిసే ఆ ఆరు నదులు ఇవే.",
  "Government list prakaaram, Krishna lo kalise aa aaru nadhulu ive.", 1,
  scene=CHECK("సప్తనది సంగమం", [("తుంగ, భద్ర", True, 0.6), ("వేణి, భీమరథి", True, 1.4), ("మలప్రభ", True, 2.2),
                                ("భవనాశి + కృష్ణ", True, 3.0)]), tag="seven", search=T_RIVER)
B("వీటిలో భవనాశి అనే చిన్న నది, సరిగ్గా ఇక్కడే కృష్ణలో కలుస్తుంది.",
  "Veetilo Bhavanaashi ane chinna nadhi, sariggaa ikkade Krishna lo kalusthundhi.", 1, [
    S("river", "a narrow river flowing out of a forested gorge into the wide Krishna",
      "the small river pouring into the big one", "rocks, ferns, a shallow ford, light ripples",
      "medium-wide shot, 35 mm lens"),
    P(T_RIVER)], tag="bhavanasi", search=T_RIVER)
B("ఆ కలయిక ఒడ్డునే, రాతితో కట్టిన ఒక పాత శివాలయం.",
  "Aa kalayika odduné, raathitho kattina oka paatha Shivaalayam.", 1, [
    S("emer", "an old stone Shiva temple on the bank where two rivers meet, seen in the dry season",
      "the temple at the meeting point of the waters", "a nandi in front, stone steps down to the water",
      "wide eye-level shot, 28 mm lens"),
    P(T_SUB, "pan_right")], tag="bhavanasi", search=T_SUB)
B("ఇక్కడి లింగాన్ని ప్రతిష్ఠించింది ఎవరో తెలుసా? కథ ప్రకారం, పాండవుల్లో పెద్దవాడు ధర్మరాజు!",
  "Ikkadi lingaanni prathishtinchindhi evaro thelusaa? Katha prakaaram, Paandavullo peddhavaadu Dharmaraaju!", 1, [
    S("myth", "a prince of the epic age kneeling at a river confluence, setting a linga on a stone pedestal, seen "
              "from behind", "the moment the linga is set in place at dawn",
      "flowers on the sand, a small clay lamp, mist over the meeting waters",
      "medium shot from behind, 35 mm lens", v=(
          "dawn mist drifts over the meeting rivers; a prince kneels on the sand, seen from behind.",
          "his hands lower a dark linga onto a stone pedestal; a small clay lamp flickers beside it.",
          "he bows his head; the lamp flame steadies; mist keeps drifting.",
          "slow push in from behind, steady", "gentle mist, a small flame, cloth moving slightly",
          "river water, a soft temple bell"), frm="text")], tag="legend", search=T_SUB)
B("ఈ నమ్మకాన్ని నంద్యాల జిల్లా సైట్ కూడా రాసింది. కానీ ఇది నమ్మకం మాత్రమే, చరిత్ర కాదు.",
  "Ee nammakaanni Nandhyaala jillaa site kuudaa raasindhi. Kaani idhi nammakam maathrame, charithra kaadhu.", 1,
  scene=DOC("Nandyal District, Govt. of Andhra Pradesh: Temple Tourism", NANDYAL, "THE PANDAVA LEGEND",
            ["The river Veni, Tunga, Bhadra, Bheeravathi, Malyaprabha, Bhavanasi joins Krishna.",
             "It was known that Darmaraja of Pandawas established sivalingam at the junction of the rivers."],
            "It was known that Darmaraja of Pandawas established sivalingam at the junction of the rivers."),
  tag=["legend", "seven"], search=T_SUB)
B("ఇంకో షాకింగ్ నమ్మకం... ఈ లింగం రాయి కాదు, వేప చెక్క అని భక్తుల మాట.",
  "Inko shocking nammakam... ee lingam raayi kaadhu, vepa chekka ani bhakthula maata.", 1, [
    S("sanc", "a dark polished wooden Shiva linga with visible wood grain on a stone pedestal, lit by oil lamps",
      "the lamp light shows the grain of the wood on the linga",
      "fine wood grain, vibhuti lines, a marigold garland, brass lamps, wet stone",
      "close-up, 85 mm lens", P=NOBODY, label="NEEM WOOD", label_te="వేప చెక్క", v=(
          "oil lamps flicker around a dark wooden linga on a stone pedestal.",
          "the warm light slides across the wood grain; a marigold petal settles on the pedestal.",
          "the flames steady; a faint wisp of lamp smoke rises.",
          "very slow push in, steady", "flickering flames, a light falling petal, thin smoke",
          "a soft bell, lamp crackle"), frm="still")], reveal=True, tag="neem", search=T_SUB)
B("అంటే, మన ఇంటి ముందు ఉండే వేప చెట్టు కర్ర లాంటిదే.",
  "Ante, mana inti mundhu unde vepa chettu karra laantidhe.", 1, [
    S("river", "a big neem tree in front of a village house in Andhra, its branches over the doorway",
      "an ordinary neem tree on an ordinary morning", "small serrated neem leaves, a rangoli at the door, a broom",
      "medium shot, 35 mm lens", P=NOBODY),
    F("neem tree", "Neem tree India")], tag="neem", search="Neem tree India")
B("చెక్క నెలల తరబడి నీళ్ళలో నానితే, కుళ్ళిపోవాలి కదా?",
  "Chekka nelala tharabadi neellalo naanithe, kullipovaali kadhaa?", 1, [
    S("sub", "an old wooden log rotting at the bottom of a lake, seen underwater",
      "soft rotten wood falling apart in green water", "flaking wood, silt, algae, small bubbles",
      "underwater close-up, 35 mm lens")], tag="neem", search=T_SUB)
B("కానీ ఆ లింగం చెక్కుచెదరలేదని, పూజారులు భక్తులు తరతరాలుగా చెప్పుకుంటారు.",
  "Kaani aa lingam chekkuchedharaledhani, poojaarulu bhakthulu tharatharaalugaa cheppukuntaaru.", 1, [
    S("sanc", "an elderly priest pouring water over a dark linga in a lamp-lit stone sanctum, seen from behind",
      "abhishekam water running down the linga", "a brass vessel, flowers, vibhuti, lamps, water on the floor",
      "medium shot from behind, 50 mm lens")], tag="neem", search=T_SUB)
B("అందుకే దీన్ని ఇక్కడ వేపదారు శివలింగం అని పిలుస్తారు.",
  "Andhuke dheenni ikkada Vepadhaaru Shivalingam ani pilusthaaru.", 1, [
    P(T_SUB), S("sanc", "devotees' hands joined in prayer at the doorway of a small stone sanctum",
                "prayer at the threshold", "bangles, flowers, a brass bell rope", "close-up, 50 mm lens",
                P=DEVOTEES)], tag="neem", search=T_SUB)
B("ఇదే కృష్ణ, ఇక్కడి నుంచి నల్లమల అడవుల్లోకి శ్రీశైలం వైపు వెళ్తుంది.",
  "Idhe Krishna, ikkadi nunchi Nallamala adavulloki Srisailam vaipu velthundhi.", 1, [
    F("nallamala forest", T_RIVER, "pan_right"),
    S("river", "the Krishna river winding through deep green forested hills", "the river heading into the forest",
      "a long bend, steep green slopes, low clouds", "aerial wide shot, 24 mm lens", motion="pan_right")],
  tag="srisailam", search=T_RIVER)
B("శ్రీశైలం మల్లికార్జునుడు... పన్నెండు జ్యోతిర్లింగాల్లో ఒకడు అని భక్తుల నమ్మకం.",
  "Srisailam Mallikaarjunudu... pannendu jyothirlingaallo okadu ani bhakthula nammakam.", 1, [
    P("Srisailam Mallikarjuna temple"),
    S("river", "a large South Indian temple complex with tall gopurams on a forested hilltop above a river gorge",
      "the hill temple at sunset", "gopurams, lamps lit along the walls, the gorge below",
      "wide telephoto shot, 85 mm lens", P=DEVOTEES)], tag="jyotir", search="Srisailam Mallikarjuna temple")
B("కానీ అక్కడే, నదికి అడ్డంగా ఒక భారీ గోడ లేచింది. అసలు కథ అక్కడే మొదలైంది.",
  "Kaani akkade, nadhiki addangaa oka bhaaree goda lechindhi. Asalu katha akkade modhalaindhi.", 1, [
    S("dam", "a colossal concrete dam wall across a river gorge, seen from below", "the wall that stops the river",
      "spillway gates, water stains, tiny figures on the top road for scale", "low-angle wide shot, 20 mm lens",
      label="SRISAILAM DAM")], tag="dam", search=T_DAM)

# ================================================================ 2 THE WATER IS COMING
B("దాని పేరు, శ్రీశైలం ఇరిగేషన్ హైడల్ ప్రాజెక్ట్. కరెంట్, సాగునీళ్ళ కోసం కట్టిన డ్యామ్.",
  "Dhaani peru, Srisailam Irrigation Hydel Project. Current, saagu neella kosam kattina dam.", 2, [
    F("srisailam dam", T_DAM), P(T_DAM, "zoom_out")], tag="dam", search=T_DAM)
B("డ్యామ్ కడితే, వెనకాల నది నీళ్ళు పైకి లేచి, ఊళ్ళ మీదకి ఎక్కుతాయి.",
  "Dam kadithe, venakaala nadhi neellu paiki lechi, oolla meedhaki ekkuthaayi.", 2, [
    S("dam", "brown flood water spreading over fields and the edge of a village behind a new dam",
      "water covering the low ground", "half-drowned palm trees, a cart track disappearing under water",
      "aerial wide shot, 28 mm lens", v=(
          "brown water lies over flat fields; half-drowned palm trees stand in it.",
          "small waves move slowly across the water towards a line of village roofs.",
          "the camera holds; the waves lap at the first mud wall.",
          "slow drone drift forward, steady", "slow small waves, no splashing", "wind, water lapping"),
      frm="text")], tag="dam", search=T_DAM)
B("ఆ నీళ్ళ దారిలో ఊళ్ళు, పొలాలు, వందల ఏళ్ల పాత గుళ్ళు ఉన్నాయి.",
  "Aa neella dhaarilo oollu, polaalu, vandhala ella paatha gullu unnaayi.", 2, [
    S("kuda", "a group of small old stone temples on a river bank among fields", "the old temples before the flood",
      "mossy stone, a banyan tree, a footpath, the river close by", "wide shot, 35 mm lens", motion="pan_left")],
  tag="survey", search=T_ALAM)
B("అప్పుడు ఆర్కియాలజికల్ సర్వే ఆఫ్ ఇండియా... అంటే ఏ ఎస్ ఐ, టైమ్‌తో పోటీ పడింది.",
  "Appudu Archaeological Survey of India... ante A S I, time tho potee padindhi.", 2, [
    S("dig", "Indian archaeologists of 1978 measuring an old temple wall with tapes, seen from behind",
      "the team racing to record everything", "a plumb line, a clipboard, a theodolite on a tripod",
      "medium shot from behind, 35 mm lens", label="ASI")], tag="survey", search=T_ALAM)
B("వాళ్ళ టీమ్స్, మునిగిపోయే ప్రతి పెద్ద గుడిని కొలిచి, డీటెయిల్‌గా డాక్యుమెంట్ చేశాయి.",
  "Vaalla teams, munigipoye prathi peddha gudini kolichi, detail gaa document chesaayi.", 2, [
    S("office", "ink drawings of a temple plan and elevation spread on a drafting table under a lamp",
      "a drawing of the temple growing line by line", "set squares, a scale ruler, pencils, a black-and-white "
      "photo of the temple pinned up", "top-down close-up, 50 mm lens", P=NOBODY)], tag="survey", search=T_ALAM)
B("అలా వాళ్ళు వెళ్ళిన ఒక ఊరు... కూడవెల్లి.",
  "Alaa vaallu vellina oka ooru... Kuudavelli.", 2, [
    S("kuda", "an early Chalukyan stone temple on a high bank where two big rivers meet", "the first arrival",
      "a jeep parked on a dirt track, dry grass, the two rivers below", "wide shot, 24 mm lens",
      label="KUDAVELLI")], tag="kuda", search=T_ALAM)
B("అప్పటి మహబూబ్‌నగర్ జిల్లా. కృష్ణ, తుంగభద్ర కలిసే చోటు.",
  "Appati Mahaboobnagar jillaa. Krishna, Thungabhadhra kalise chotu.", 2, [
    S("river", "two very wide rivers meeting under a big sky in the Deccan plain", "the confluence from above",
      "sandbanks, a ferry boat, palm groves", "aerial wide shot, 24 mm lens", motion="zoom_out"),
    F("tungabhadra river", T_RIVER)], tag="kuda", search=T_RIVER)
B("కూడలి అంటే కలయిక. అక్కడి దేవుడి పేరు కూడా సంగమేశ్వరుడే.",
  "Kuudali ante kalayika. Akkadi dhevudi peru kuudaa Sangameshwarude.", 2, [
    S("kuda", "a dark stone linga inside a small Chalukyan sanctum with a carved doorframe",
      "lamp light on the linga of the old temple", "river-goddess figures on the doorframe, a lamp, flowers",
      "medium shot, 35 mm lens", P=PRIESTS)], tag="name", search=T_ALAM)
B("ఏ ఎస్ ఐ సొంత రిపోర్ట్‌లో ఈ లైన్ ఉంది. మునిగిపోయేలోపే తవ్వాలి.",
  "A S I sontha report lo ee line undhi. Munigipoyelope thavvaali.", 2,
  scene=DOC(f"{IAR_SRC} 1978-79, p. 37", IAR79, "BEFORE THE WATER",
            ["carried out excavation at Kudavelli, situated at the confluence of the rivers Krishna and "
             "Tungabhadra, with a view to establishing the cultural sequence of the site before its submergence due "
             "to the Srisailam Irrigation Hydel Project."],
            "before its submergence due to the Srisailam Irrigation Hydel Project."), tag=["kuda", "dig"],
  search=T_ALAM)
B("నైంటీన్ సెవెంటీ ఎయిట్ ప్రాంతంలో, గుడి చుట్టూ గుంటలు తవ్వడం మొదలుపెట్టారు.",
  "Nineteen seventy eight praanthamlo, gudi chuttoo guntalu thavvadam modhalupettaaru.", 2, [
    S("dig", "square excavation trenches being dug beside an old stone temple wall", "the first trenches opening",
      "wooden pegs and string, cane baskets of soil, a sieve on a stand", "high-angle wide shot, 28 mm lens"),
    S("dig", "a worker's hands brushing soil from an old brick wall at the bottom of a trench",
      "old bricks appearing", "a soft brush, a trowel, crumbling soil", "close-up, 50 mm lens", cue="గుంటలు")],
  tag="dig", search=T_ALAM)
B("గుడి కిందే, ఇంకా పాత గోడలు, ఇటుకలతో కట్టిన చిన్న గుడులు బయటపడ్డాయి.",
  "Gudi kindhe, inkaa paatha godalu, itukalatho kattina chinna gudulu bayatapaddaayi.", 2, [
    S("dig", "the base of a small ancient brick shrine exposed at the bottom of a trench under a stone temple",
      "an older shrine found under the temple", "large baked bricks, a brick pedestal, stone slab floor",
      "high-angle close shot, 35 mm lens", P=NOBODY)], tag="dig", search=T_ALAM)
B("అప్పుడే లెక్క తప్పింది. మట్టిలో ఏదో మెరిసింది.",
  "Appude lekka thappindhi. Mattilo edho merisindhi.", 2, [
    S("dig", "a glint of gold in dark trench soil under a worker's brush", "the first glint",
      "a brush, crumbs of soil, a tiny bright curve of metal", "macro close-up, 100 mm lens", P=NOBODY, v=(
          "a soft brush sweeps dark soil at the bottom of a trench.",
          "a small curve of gold appears and catches the sunlight.",
          "the brush stops; a few soil crumbs roll away from the gold.",
          "locked macro shot, very slight push", "small soil crumbs moving, no big motion",
          "brush strokes, a quiet breath"), frm="still")], tag="coin", search="Roman gold coin")
B("రెండు బంగారు నాణేలు! ఒకటి రోమన్ చక్రవర్తి కాన్స్టాన్షియస్ ద సెకండ్‌ది.",
  "Rendu bangaaru naanelu! Okati Roman chakravarthi Constantius the Second dhi.", 2, [
    S("dig", "an ancient Roman gold coin with an emperor's profile on a white tray beside a ruler",
      "the coin cleaned and laid out", "a profile head, Latin letters worn smooth, two small holes at the top",
      "top-down macro shot, 100 mm lens", P=NOBODY, label="CONSTANTIUS II"),
    P("Constantius II gold solidus")], reveal=True, tag="coin", search="Constantius II gold solidus")
B("ఆయన రోమ్‌ని పాలించింది, త్రీ థర్టీ సెవెన్ నుంచి త్రీ సిక్స్టీ వన్ వరకు.",
  "Aayana Rome ni paalinchindhi, three thirty seven nunchi three sixty one varaku.", 2,
  scene=CHECK("కూడవెల్లి బంగారం", [("రోమన్: కాన్స్టాన్షియస్ II (337-361)", True, 0.8),
                                   ("బైజాంటైన్: అనస్టాసియస్ (491-518)", True, 2.0),
                                   ("రెండిటికీ పైన చిల్లులు", True, 3.0)]),
  tag="coin", search="Roman gold coin")
B("రెండోది సగం కోసిన నాణెం. అది బైజాంటైన్ చక్రవర్తి అనస్టాసియస్‌ది.",
  "Rendodhi sagam kosina naanem. Adhi Byzantine chakravarthi Anastasius dhi.", 2, [
    S("dig", "half of a cut ancient gold coin beside a whole one on an excavation tray",
      "the half coin beside the whole one", "a straight cut edge, worn letters, a label card without writing",
      "top-down macro shot, 100 mm lens", P=NOBODY), P("Anastasius gold solidus")], tag="coin",
  search="Anastasius gold solidus")
B("అంటే, పదహారు వందల ఏళ్ళ క్రితమే, రోమ్ బంగారం మన కృష్ణా ఒడ్డుకి వచ్చింది.",
  "Ante, padhahaaru vandhala ella krithame, Rome bangaaram mana Krishna odduki vachindhi.", 2,
  scene=MAP([([12.4964, 41.9028], "ROME", 0.3), ([28.9784, 41.0082], "CONSTANTINOPLE", 1.2),
             ([78.25, 16.0], "KUDAVELLI", 2.4)], [[10.0, 5.0], [82.0, 45.0]],
            routes=[([12.4964, 41.9028], [78.25, 16.0], 1.6)]), tag="coin", search="Roman gold coin")
B("ఆ నాణేలకు పైన రెండు చిల్లులు. మెడలో లాకెట్‌లా వేసుకునేవారు.",
  "Aa naanelaku paina rendu chillulu. Medalo locket laa vesukunevaaru.", 2, [
    S("kuda", "a gold coin pendant on a thread around the neck of a merchant's wife of the 5th century Deccan, "
              "seen from the side without her face", "the coin worn as jewellery",
      "a cotton saree border, black beads, the gold coin on a red thread", "close-up, 85 mm lens",
      P="a Deccan woman of the 5th century in a simple cotton saree, face out of frame")], tag="coin",
  search="Roman gold coin")
B("మామూలు విషయం కాదు. ఆ రోజుల్లోనే ఈ ఊరికి, రోమ్‌తో ట్రేడ్ లింక్ ఉంది.",
  "Maamoolu vishayam kaadhu. Aa rojullone ee ooriki, Rome tho trade link undhi.", 2, [
    S("river", "an ancient river port on the Krishna with wooden boats, sacks and traders", "a busy trading day",
      "clay jars, bales of cloth, a boat with a square sail, palm trees", "wide shot, 28 mm lens",
      P="Deccan traders of the 4th-5th century in dhotis and turbans, seen at a distance")], tag="coin",
  search=T_RIVER)
B("అలాంటి చోటుని నీళ్ళకి వదిలేయాలా? లేక గుడినైనా కాపాడాలా?",
  "Alaanti chotuni neellaki vadhileyaalaa? Leka gudinainaa kaapaadaalaa?", 2, [
    S("kuda", "the old Chalukyan temple alone on its bank under a dark monsoon sky", "the temple waiting",
      "storm clouds, wind in the palms, the river rising at the bank", "wide shot, 24 mm lens",
      motion="zoom_out")], search=T_ALAM)
B("అప్పుడు ఏ ఎస్ ఐ ఒక దిమ్మతిరిగే నిర్ణయం తీసుకుంది.",
  "Appudu A S I oka dhimmathirige nirnayam theesukundhi.", 2, [
    S("office", "an officer's hand signing a file order on a desk, a temple drawing beside it",
      "the decision is signed", "a fountain pen, a rubber stamp, a cup of tea, the temple elevation drawing",
      "close-up, 50 mm lens", P="an Indian government officer of 1978, only his hand and shirt cuff visible")],
  search=T_ALAM)
B("మొత్తం గుడిని ఊడదీసి, వేరే చోట మళ్ళీ కట్టాలి!",
  "Mottham gudini oodadheesi, vere chota mallii kattaali!", 2, [
    S("camp", "a whole old stone temple half taken apart, its tower already removed, stones in rows around it",
      "the temple coming apart course by course", "rows of carved blocks, a hoist, chalk numbers on stones",
      "high-angle wide shot, 24 mm lens", label="MOVE IT", label_te="తరలించాలి")], reveal=True, tag="decide",
  search=T_ALAM)

# ================================================================ 3 STONE BY STONE
B("వినడానికి సింపుల్‌గా ఉంది. కానీ ఇది పన్నెండు వందల ఏళ్ళకు పైగా పాత గుడి.",
  "Vinadaaniki simple gaa undhi. Kaani idhi pannendu vandhala ellaku paigaa paatha gudi.", 3, [
    S("kuda", "the curved stone tower of an early Chalukyan temple, every course of carved stone visible",
      "the old tower in full detail before it is touched", "horseshoe-arch window motifs, an amalaka, weathered "
      "sandstone", "low-angle close-up of the tower, 50 mm lens", motion="pan_left")], tag="age_line",
  search=T_ALAM)
B("ముందు గోపురం మీద ఉన్న మందపాటి ప్లాస్టర్ పొరను జాగ్రత్తగా తీశారు.",
  "Mundhu gopuram meedha unna mandhapaati plaster poranu jaagratthagaa theesaaru.", 3, [
    S("camp", "a worker on bamboo scaffolding chipping old white plaster off a carved temple tower",
      "a slab of plaster coming away", "bamboo poles tied with rope, a small chisel, white dust",
      "medium shot from below, 50 mm lens"),
    S("camp", "a carved stone figure appearing under broken white plaster", "the hidden carving uncovered",
      "fine chisel marks, a dancing figure, plaster flakes", "close-up, 85 mm lens", P=NOBODY, cue="ప్లాస్టర్")],
  tag="plaster", search=T_ALAM)
B("ప్లాస్టర్ కింద నుంచి, అసలు చెక్కిన బొమ్మలు మళ్ళీ కళ్ళముందుకు వచ్చాయి.",
  "Plaster kindha nunchi, asalu chekkina bommalu mallii kallamundhuku vachaayi.", 3, [
    P(T_ALAM), S("alam", "carved panels of gods and dancers on the outer wall of an early Chalukyan temple",
                 "the carvings in clean light", "pilasters, small shrine motifs, a river goddess figure",
                 "medium close-up, 50 mm lens", motion="pan_right")], tag="plaster", search=T_ALAM)
B("ప్రతి భాగానికి స్కేల్ డ్రాయింగ్స్ గీశారు. ఏ రాయి ఎక్కడుందో, పక్కా రికార్డ్.",
  "Prathi bhaagaaniki scale drawings geesaaru. Ae raayi ekkadundho, pakkaa record.", 3, [
    S("office", "a draughtsman's hand inking a precise elevation drawing of a temple tower, stone courses numbered",
      "a number written on one stone in the drawing", "a fine nib pen, a scale ruler, tracing paper",
      "top-down close-up, 50 mm lens", P="a draughtsman of 1979, only his hands visible", v=(
          "a hand holds an ink pen over a precise drawing of a temple tower.",
          "the pen writes a small number inside one stone course of the drawing.",
          "the hand lifts the pen; the lamp light flickers slightly on the paper.",
          "locked top-down shot, very slow push", "small hand movement only", "pen scratching, a clock ticking"),
      frm="still")], tag="drawings", search=T_ALAM)
B("ఈ లైన్ చూడండి. డ్రై స్టోన్ మేసనరీ... అంటే సిమెంట్ కాదు, సున్నం కూడా లేదు!",
  "Ee line choodandi. Dry stone masonry... ante cement kaadhu, sunnam kuudaa ledhu!", 3,
  scene=DOC(f"{IAR_SRC} 1979-80, p. 145", IAR80, "DRY STONE MASONRY",
            ["the original sculptural decorations were exposed by removing thick plaster coating over the sikhara "
             "and mukha-mandapa.",
             "After exposition the detailed architectural drawings to scale were prepared to transplant the temple "
             "built in dry stone masonry."],
            "to transplant the temple built in dry stone masonry."), reveal=True, tag=["drawings", "dry"],
  search=T_ALAM)
B("రాళ్ళను ఒకదానిపై ఒకటి పేర్చారు. లోపల ఇనుప బిగింపులతో పట్టి ఉంచారు.",
  "Raallanu okadhaanipai okati perchaaru. Lopala inupa bigimpulatho patti unchaaru.", 3, [
    S("camp", "two carved stone blocks pulled apart, showing a rusted iron clamp slot cut across both",
      "the hidden metal tie between the stones", "a dovetail slot, rust stains, chisel marks, no mortar at all",
      "macro close-up, 85 mm lens", P=NOBODY, label="NO MORTAR", label_te="సున్నం లేదు")], tag="dry",
  search=T_ALAM)
B("అంటే ఒక పెద్ద లెగో సెట్ లాంటిది. విప్పొచ్చు, మళ్ళీ కట్టొచ్చు.",
  "Ante oka peddha Lego set laantidhi. Vippochu, mallii kattochu.", 3, [
    S("camp", "rows of carved temple stones laid out on the ground in exact order like a giant puzzle",
      "the whole temple lying flat in pieces", "chalk numbers, string lines between rows, a measuring tape",
      "high top-down wide shot, 24 mm lens", motion="zoom_out")], tag="dry", search=T_ALAM)
B("కానీ ఒక్క రాయి తప్పు చోట పడినా, మొత్తం లెక్క తప్పుతుంది.",
  "Kaani okka raayi thappu chota padinaa, mottham lekka thapputhundhi.", 3, [
    S("camp", "a carved stone hanging on a chain, two workers guiding it by hand towards its place",
      "the careful last few centimetres", "taut chains, a wooden lever, chalk marks lining up",
      "medium shot, 50 mm lens")], search=T_ALAM)
B("అందుకే వాళ్ళు ఫోటోలు తీసి, పొరపొరగా... రాయి రాయిగా విప్పారు.",
  "Andhuke vaallu photolu theesi, poraporagaa... raayi raayigaa vippaaru.", 3, [
    S("camp", "an old box camera on a tripod photographing a half-dismantled temple", "a photo before each layer",
      "a black cloth over the camera, a numbered board, stones stacked behind", "medium-wide shot, 35 mm lens"),
    S("camp", "a stone course lifted off the top of a half-dismantled temple wall",
      "one layer comes off", "a hoist chain, ropes, dust in the sun", "low-angle shot, 35 mm lens", v=(
          "a carved stone block hangs from a chain just above a half-dismantled temple wall.",
          "the block sways very slightly as the chain takes its weight; dust drifts in the sun.",
          "the block holds still in the air; the chain stops moving.",
          "locked low-angle shot, very slow push", "slight sway of the chain, drifting dust",
          "chain creak, wind"), frm="still", cue="రాయి")], tag="layers", search=T_ALAM)
B("నైంటీన్ ఎయిటీ, ఎయిటీ వన్ నాటికి... ప్రాకారంతో సహా గుడి మొత్తం విప్పేశారు.",
  "Nineteen eighty, eighty one naatiki... praakaaramtho sahaa gudi mottham vippeshaaru.", 3, [
    S("camp", "an empty stone platform where a temple stood, rows of stones loaded on a lorry nearby",
      "the place where the temple was, now empty", "a bare plinth, tyre tracks, a loaded flatbed lorry",
      "wide shot, 28 mm lens")], tag="shift", search=T_ALAM)
B("ఆ రాళ్ళన్నీ, ఇరవై ఐదు కిలోమీటర్ల దూరంలో ఉన్న అలంపూర్‌కి ప్రయాణం చేశాయి.",
  "Aa raallannee, iravai aidhu kilometerla dhooramlo unna Alampur ki prayaanam chesaayi.", 3,
  scene=DOC(f"{IAR_SRC} 1980-81, p. 145", IAR81, "SHIFTED TO ALAMPUR",
            ["SANGAMESVARASVAMI TEMPLE, KUDAVALLI, DISTRICT MAHBUBNAGAR.",
             "The entire temple with its prakara has been dismantled and shifted to Alampur, which is 25 km away "
             "from the original temple site, for its reconstruction."],
            "which is 25 km away from the original temple site"), tag="shift", callout="25 KM",
  sub="కూడవెల్లి నుంచి అలంపూర్", search=T_ALAM)
B("అలంపూర్, తుంగభద్ర ఒడ్డున ఉన్న పాత గుళ్ళ ఊరు. ఇప్పుడు తెలంగాణాలోని జోగులాంబ గద్వాల్ జిల్లా.",
  "Alampur, Thungabhadhra odduna unna paatha gulla ooru. Ippudu Telangana loni Jogulaamba Gadhwaal jillaa.", 3,
  scene=MAP([(ALAMPUR_LL, "ALAMPUR", 0.4), (KURNOOL, "KURNOOL", 1.2), (SANGAM, "SANGAMESWARAM", 2.0),
             (HYD, "HYDERABAD", 2.8)], [[77.7, 15.6], [78.9, 17.6]]), tag="alampur", search=T_ALAM)
B("కానీ కొత్త చోట కట్టే ముందు, ఇంకో పెద్ద సవాల్ ఎదురైంది.",
  "Kaani kottha chota katte mundhu, inko peddha savaal edhuraindhi.", 3, [
    S("alam", "an empty high piece of land near a small town, pegged out with string for a new temple",
      "the bare new site waiting", "wooden pegs, a lime line on the ground, a pile of stones under tarpaulin",
      "wide shot, 28 mm lens", P=ASI)], tag="foundation", search=T_ALAM)
B("పాత గుడి పునాది ఎంత లోతులో ఉంది? అది తెలియకపోతే, కొత్తగా కట్టలేరు.",
  "Paatha gudi punaadhi entha lothulo undhi? Adhi theliyakapothe, kotthagaa kattaleru.", 3, [
    S("dig", "a deep narrow trench cut down beside the old foundation where a temple's sanctum once stood",
      "looking down into the deep cut", "a long wooden ladder, layered soil and stone, a measuring staff",
      "high-angle shot looking down, 24 mm lens")], tag="foundation", search=T_ALAM)
B("ఏ ఎస్ ఐ రిపోర్ట్ ప్రకారం, గర్భగుడి కింద ఏడు పాయింట్ నాలుగు ఐదు మీటర్ల లోతులో, మొదటి లెవెల్ దొరికింది.",
  "A S I report prakaaram, garbhagudi kindha edu point naalugu aidhu meterla lothulo, modhati level dhorikindhi.",
  3, [S("dig", "the bottom of a very deep archaeological trench with layers of brown earth and flat stone slabs",
        "the deepest layer reached", "alternating layers of packed earth and rough stone slabs, a ladder",
        "low-angle shot from the trench floor, 20 mm lens", label="7.45 M")], tag="foundation", search=T_ALAM)
B("అంటే, దాదాపు రెండు అంతస్తుల బిల్డింగ్ అంత లోతు.",
  "Ante, dhaadhaapu rendu anthasthula building antha lothu.", 3, [
    S("river", "a two-storey Andhra town house beside a deep trench of the same depth, for scale",
      "the house and the trench side by side", "a balcony, a water tank on the roof, the trench edge",
      "wide eye-level shot, 28 mm lens", P=NOBODY)], tag="foundation", search=T_ALAM)
B("అక్కడ చీమల పుట్ట మట్టి, రాతి పలకలు... పొరలు పొరలుగా పేర్చిన గట్టి పునాది.",
  "Akkada cheemala putta matti, raathi palakalu... poralu poralugaa perchina gatti punaadhi.", 3, [
    S("dig", "a cut section through a temple foundation showing stone slabs alternating with packed brown earth",
      "the layered foundation in section", "flat grey slabs, compact anthill earth, a trowel for scale",
      "close-up, 50 mm lens", P=NOBODY)], tag="foundation", search=T_ALAM)
B("ఆ మట్టిలో ఒక రాతి ముక్క. దాని మీద చెక్కిన ఆరు అక్షరాలు.",
  "Aa mattilo oka raathi mukka. Dhaani meedha chekkina aaru aksharaalu.", 3, [
    S("dig", "a small stone slab with six old carved letters, held up in two hands",
      "the inscribed slab out of the soil", "worn Chalukyan letters, soil on the edges, a brush",
      "close-up, 85 mm lens", P="an archaeology worker, only his hands visible")], tag="agadi", search=T_ALAM)
B("అగడికోల శ్రీ... ఆరో శతాబ్దం మొదటి నాటి చాళుక్యుల లిపి అని రిపోర్ట్.",
  "Agadikola Sri... aaro shathaabdham modhati naati Chaalukyula lipi ani report.", 3, [
    S("office", "a rubbing of six carved letters pinned on a board beside a magnifying glass",
      "the letters being studied", "black-and-white rubbing paper, a lens, notes", "close-up, 50 mm lens",
      P=NOBODY, label="AGADIKOLA SRI")], tag="agadi", search=T_ALAM)
B("అలా పాత గుడి, కొత్త ఊరిలో రాయి రాయిగా మళ్ళీ లేచి నిలబడింది.",
  "Alaa paatha gudi, kottha oorilo raayi raayigaa mallii lechi nilabadindhi.", 3, [
    P(T_ALAM, "zoom_out"),
    S("alam", "the rebuilt early-Chalukyan temple at sunrise on its new high ground", "the temple whole again",
      "dew on the lawn, the curved tower, a lone tree", "wide shot, 24 mm lens", motion="zoom_out")],
  tag="rebuilt", search=T_ALAM)
B("అదే సమయంలో, దగ్గర్లోని పాపనాశి గుళ్ళకీ అదే గతి పట్టింది.",
  "Adhe samayamlo, dhaggarloni Paapanaashi gullakee adhe gathi pattindhi.", 3, [
    P("Papanasi temples Alampur"),
    S("kuda", "a cluster of small stone temples with stepped pyramidal roofs near a river", "the Papanasi group",
      "plain walls, square towers, one apsidal shrine, a stone gateway", "wide shot, 28 mm lens")],
  tag="papanasi", search="Papanasi temples Alampur")
B("ఇరవై మూడు గుళ్ళు! వాటినీ విప్పి, కొంచెం ఎత్తైన చోటికి మార్చారు.",
  "Iravai moodu gullu! Vaatinee vippi, konchem etthaina chotiki maarchaaru.", 3,
  scene=SPLIT(T_ALAM, "SANGAMESVARA", "Papanasi temples Alampur", "PAPANASI: 23 TEMPLES"), tag="papanasi",
  callout="23", sub="పాపనాశి గుళ్ళు", search="Papanasi temples Alampur")
B("ఇక్కడితో ఆగలేదు. ఈ గుడి వయసు మీదే పెద్ద గొడవ ఉంది.",
  "Ikkaditho aagaledhu. Ee gudi vayasu meedhe peddha godava undhi.", 3, [
    S("office", "two old reports lying open side by side on a desk, different dates circled in pencil",
      "two answers to one question", "faded paper, pencil circles, a magnifying glass",
      "top-down shot, 35 mm lens", P=NOBODY)], tag="date", search=T_ALAM)
B("ఒకే గవర్నమెంట్ డాక్యుమెంట్‌లో, పైన ఏడు వందల నలభై, పులకేశి టూ కట్టాడని ఉంది.",
  "Oke Government document lo, paina edu vandhala nalabhai, Pulakeshi Two kattaadani undhi.", 3,
  scene=DOC("National Culture Fund, Ministry of Culture: Monuments of Telangana under Hyderabad Circle", NCF,
            "ONE PAGE, TWO DATES",
            ["It was built by Chalukya ruler Pulakesin II in 740 AD",
             "On the basis of a label inscription found in the temple, the temple is dated to pre-Pulakesin-II "
             "(r. 610-642 CE) time period and is the oldest of all the Chalukyan temples at Alampur."],
            "the temple is dated to pre-Pulakesin-II (r. 610-642 CE) time period"), tag="date", search=T_ALAM)
B("కింద అదే పేజీలో, పులకేశి టూ కంటే ముందే కట్టిన గుడి అని ఉంది.",
  "Kindha adhe pejeelo, Pulakeshi Two kante mundhe kattina gudi ani undhi.", 3, [
    S("office", "a finger pointing at a printed line lower on a government page", "the second date on the page",
      "a printed paragraph, a pencil underline", "close-up, 50 mm lens", P=NOBODY)], tag="date", search=T_ALAM)
B("కానీ పులకేశి టూ పాలన, ఆరు వందల నలభై రెండులోనే ముగిసింది. కథ అడ్డం తిరిగింది!",
  "Kaani Pulakeshi Two paalana, aaru vandhala nalabhai rendulone mugisindhi. Katha addam thirigindhi!", 3,
  scene=CHECK("ఈ గుడి ఎప్పటిది?", [("740 AD, పులకేశి II (NCF హెడ్డింగ్)", False, 0.6),
                                  ("610-642 కంటే ముందు (అదే NCF)", True, 1.6),
                                  ("8వ శతాబ్దం (ASI, 1979)", True, 2.6),
                                  ("విక్రమాదిత్య I, 655-681 (గుడి బోర్డ్)", True, 3.6)]), reveal=True,
  tag="date", search=T_ALAM)
B("ఏ ఎస్ ఐ తవ్వకాల రిపోర్ట్ ఎనిమిదో శతాబ్దం అంది. గుడి బోర్డ్ ఇంకో రాజు పేరు చెబుతుంది.",
  "A S I thavvakaala report enimidho shathaabdham andhi. Gudi board inko raaju peru chebuthundhi.", 3, [
    P(T_ALAM, "pan_left")], tag="date", search=T_ALAM)
B("ఒక్క మాటలో, ఎగ్జాక్ట్ డేట్ మీద ఎక్స్‌పర్ట్స్ ఇంకా ఒక్క మాట మీదకి రాలేదు.",
  "Okka maatalo, exact date meedha experts inkaa okka maata meedhaki raaledhu.", 3, [
    S("alam", "the old temple's tower against a cloudy sky, half in shadow", "the unanswered date",
      "weathered stone, a crow on the amalaka, moving cloud shadow", "low-angle shot, 35 mm lens")],
  tag="date", search=T_ALAM)
B("కానీ ఒక్క విషయం తేల్చి చెప్పింది. అలంపూర్ చాళుక్యుల గుళ్ళలో, ఇదే అన్నిటికంటే పాతది.",
  "Kaani okka vishayam thelchi cheppindhi. Alampur Chaalukyula gullalo, idhe annitikante paathadhi.", 3, [
    S("alam", "a row of old Chalukyan temples at Alampur with the rebuilt Sangamesvara temple in front",
      "the oldest one in front of the others", "curved towers in a line, a lawn, the river plain",
      "wide telephoto shot, 85 mm lens", label="OLDEST", label_te="అన్నిటికంటే పాతది")], tag="oldest",
  search="Alampur Navabrahma temples")
