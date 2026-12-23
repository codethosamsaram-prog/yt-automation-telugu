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

# No free photo of THIS temple exists; Commons' "Sangam sangameswaramTemple.jpg" is another temple (Srikakulam).
T_SUB = "Krishna river Andhra Pradesh"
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
B("ఈ చలికాలంలో కూడా, ఆ గర్భగుడి నిండా నీళ్ళే.",
  "Ee chalikaalamlo kuudaa, aa garbhagudi nindaa neelle.", 0, [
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
B("రెండూ ఒకే నది ఒడ్డున పుట్టాయి. కానీ వాటి గతి మాత్రం పూర్తిగా వేరు.",
  "Rendoo oke nadhi odduna puttaayi. Kaani vaati gathi maathram poorthigaa veru.", 0, [
    S("alam", "the rebuilt temple on dry land in sunlight, seen from far", "the dry twin",
      "dry grass, a clear sky, a low wall", "wide telephoto shot, 85 mm lens"),
    S("sub", "the drowned temple's tower in grey water", "the wet twin", "ripples, a heron",
      "wide telephoto shot, 85 mm lens", cue="గతి")], tag="twin", search=T_ALAM)
B("ఆ రెండో గుడి దగ్గర తవ్వితే, ఒక రోమన్ చక్రవర్తి బంగారు నాణెం దొరికింది.",
  "Aa rendo gudi dhaggara thavvithe, oka Roman chakravarthi bangaaru naanem dhorikindhi.", 0, [
    S("dig", "a worn gold coin with a Roman emperor's profile lying in brown excavation soil",
      "the gold coin just uncovered, catching the light",
      "a small perforation near the rim, a soft brush beside it, soil crumbs",
      "macro close-up, 100 mm lens", P=NOBODY, label="ROMAN GOLD", label_te="రోమన్ బంగారం")],
  tag="coin_tease", search="Roman gold coin Constantius II")
B("ఇది ఎలా జరిగిందో, ఒక్కో ఆధారంతో చూద్దాం. ముందు ఆ మునిగే గుడి దగ్గరికి వెళ్దాం.",
  "Idhi elaa jarigindho, okko aadhaaramtho chooddhaam. Mundhu aa munige gudi dhaggariki veldhaam.", 0, [
    F("krishna river boat", T_RIVER, "pan_right")], search=T_RIVER)

# ================================================================ 1 SEVEN RIVERS
B("ఈ కథ వెనక, ఏ ఎస్ ఐ రిపోర్టులు, గవర్నమెంట్ రికార్డులు ఉన్నాయి. దారిలో ఒక్కోటి చూపిస్తా.",
  "Ee katha venaka, A S I reportlu, Government recordlu unnaayi. Dhaarilo okkoti choopisthaa.", 0, [
    S("office", "old printed archaeology report volumes stacked on a wooden table beside a lamp",
      "the evidence on the table", "cloth-bound volumes, page markers, a magnifying glass",
      "medium shot, 50 mm lens", P=NOBODY)], search=T_ALAM)
B("నంద్యాల జిల్లా, కొత్తపల్లి మండలం. నల్లమల కొండల మధ్య ఒక చిన్న ఊరు.",
  "Nandhyaala jillaa, Kotthapalli mandalam. Nallamala kondala madhya oka chinna ooru.", 1,
  scene=MAP([(KURNOOL, "KURNOOL", 0.3), (MUCHUMARRI, "MUCHUMARRI", 1.1), (SANGAM, "SANGAMESWARAM", 1.9),
             (SRISAILAM, "SRISAILAM", 2.8)], [[77.9, 15.75], [79.0, 16.2]]), tag="place", search=T_RIVER)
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
B("ఊహించండి, అన్ని నదుల నీళ్ళూ ఒకే చోట కలిసి, ఒకటిగా ముందుకు సాగుతున్నాయి.",
  "Oohinchandi, anni nadhula neelluu oke chota kalisi, okatigaa mundhuku saaguthunnaayi.", 1, [
    F("river confluence", T_RIVER, "zoom_out")], tag="seven", search=T_RIVER)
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
B("సంగమేశ్వరంలో, ఏడాదిలో సగానికి పైగా నీళ్ళలో ఉండే ఒక పాత శివాలయం ఉంది.",
  "Sangameshwaramlo, edaadhilo sagaaniki paigaa neellalo unde oka paatha Shivaalayam undhi.", 1, [
    S("emer", "an old stone Shiva temple on the bank where two rivers meet, seen in the dry season",
      "the temple at the meeting point of the waters", "a nandi in front, stone steps down to the water",
      "wide eye-level shot, 28 mm lens"),
    P(T_SUB, "pan_right")], tag="bhavanasi", search=T_SUB)
B("చుట్టూ నల్లమల అడవి. ఆ నీళ్ళ మధ్య, ఒక్కటే గుడి.",
  "Chuttoo Nallamala adavi. Aa neella madhya, okkate gudi.", 1, [
    S("river", "an old stone temple alone on a river bank with thick forested hills all around",
      "the lone temple in the forest", "teak and bamboo on the slopes, a monkey on the temple wall",
      "aerial wide shot, 28 mm lens", motion="zoom_out")], search=T_SUB)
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
B("ధర్మరాజు అంటే, మహాభారతంలో యుధిష్ఠిరుడు. పంచ పాండవుల్లో పెద్దన్న.",
  "Dharmaraaju ante, Mahaabhaaratham lo Yudhishtirudu. Pancha Paandavullo peddhanna.", 1, [
    P("Yudhishthira painting"),
    S("myth", "five princes of the epic age walking along a forest river, seen from behind",
      "the five brothers on the bank", "bows on shoulders, bare feet on sand, morning mist",
      "wide shot from behind, 35 mm lens", P="five epic-age princes in white dhotis, seen from behind")],
  tag="legend", search="Yudhishthira painting")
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
B("మన ఇంట్లో చెక్క తలుపు ఒక్క వానాకాలం తడిస్తేనే, ఉబ్బిపోతుంది కదా.",
  "Mana intlo chekka thalupu okka vaanaakaalam thadisthene, ubbipothundhi kadhaa.", 1, [
    S("river", "an old swollen wooden house door with peeling paint after the monsoon", "the swollen door",
      "cracked paint, a rusty latch, damp marks", "close-up, 50 mm lens", P=NOBODY)], tag="neem",
  search="Neem tree India")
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
  "Idhe Krishna, ikkadi nunchi Nallamala adavulloki Srisailam vaipu velthundhi.", 1,
  scene=MAP([(SANGAM, "SANGAMESWARAM", 0.3), (SRISAILAM, "SRISAILAM", 2.0)], [[78.1, 15.85], [79.05, 16.25]],
            routes=[(SANGAM, SRISAILAM, 0.9)]), tag="srisailam", search=T_RIVER)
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
  "Aa neella dhaarilo oollu, polaalu, vandhala ella paatha gullu unnaayi.", 2,
  scene=DOC(f"{IAR_SRC} 1978-79, p. 116", IAR79, "TEMPLES IN THE WATER'S PATH",
            ["DOCUMENTATION OF TEMPLES SUBMERSIBLE UNDER SRISAILAM PROJECT.",
             "The Temple Survey Project (Southern Region) has also undertaken the detailed documentation of major "
             "temple-complexes getting submerged under the Srisailam, Project."],
            "temple-complexes getting submerged under the Srisailam, Project."), tag="survey", search=T_ALAM)
B("అప్పుడు ఆర్కియాలజికల్ సర్వే ఆఫ్ ఇండియా... అంటే ఏ ఎస్ ఐ, టైమ్‌తో పోటీ పడింది.",
  "Appudu Archaeological Survey of India... ante A S I, time tho potee padindhi.", 2, [
    S("dig", "Indian archaeologists of 1978 measuring an old temple wall with tapes, seen from behind",
      "the team racing to record everything", "a plumb line, a clipboard, a theodolite on a tripod",
      "medium shot from behind, 35 mm lens", label="ASI")], tag="survey", search=T_ALAM)
B("దాదాపు యాభై ఏళ్ళ క్రితం, ఇక్కడ ఒక పెద్ద రేస్ జరిగింది. నీళ్ళకీ మనుషులకీ మధ్య.",
  "Dhaadhaapu yaabhai ella krithham, ikkada oka peddha race jarigindhi. Neellakee manushulakee madhya.", 2, [
    S("dam", "a half-built dam wall with cranes on it, the river still flowing low through a gap",
      "the dam nearly finished, time running out", "tower cranes, scaffolding, a construction road",
      "wide shot, 24 mm lens", P="dam construction workers of the late 1970s at a distance")], tag="survey",
  search=T_DAM)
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
B("రిపోర్ట్ ప్రకారం, ఇక్కడ నాలుగో శతాబ్దం నుంచే మనుషులు ఉండేవాళ్ళు.",
  "Report prakaaram, ikkada naalugo shathaabdham nunche manushulu undevaallu.", 2, [
    S("kuda", "a small early Deccan settlement of mud-brick houses and a brick shrine by a river, 4th century",
      "daily life long before the stone temple", "clay pots, a cattle pen, a brick shrine, palm trees",
      "wide shot, 28 mm lens", P="Deccan villagers of the 4th century in simple cotton cloth, seen at a distance")],
  tag="periods", search=T_ALAM)
B("తర్వాత దాదాపు రెండు వందల ఏళ్ళు ఊరు ఖాళీ. ఎనిమిదో శతాబ్దంలో మళ్ళీ జనం వచ్చారు.",
  "Tharvaatha dhaadhaapu rendu vandhala ellu ooru khaalee. Enimidho shathaabdham lo mallii janam vachaaru.", 2, [
    S("kuda", "an abandoned overgrown mound by a river with a few broken bricks showing", "the empty centuries",
      "grass, thorn bushes, a layer of silt, broken bricks", "wide shot, 35 mm lens", P=NOBODY)],
  tag="periods", search=T_ALAM)
B("అప్పుడే కట్టారు, మనం చూస్తున్న ఈ రాతి సంగమేశ్వర గుడి.",
  "Appude kattaaru, manam choosthunna ee raathi Sangameshwara gudi.", 2, [
    S("kuda", "masons of the Chalukya age raising the curved stone tower of a temple with wooden scaffolding",
      "the tower being built", "wooden scaffolds, ropes, carved blocks, chisels",
      "wide shot, 28 mm lens", P="Chalukya-age masons in dhotis and head cloths, seen at a distance")],
  tag="periods", search=T_ALAM)
B("కూడవెల్లి గుడి దగ్గర తవ్వుతుంటే, ఎవరూ ఊహించనిది బయటపడింది.",
  "Koodavelli gudi dhaggara thavvuthunte, evaruu oohinchanidhi bayatapadindhi.", 2, [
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
B("ఈ నాణేలు ఎంత ప్రత్యేకమంటే, వాటి మీదే స్పెషల్‌గా ఒక రీసెర్చ్ ఆర్టికల్ వచ్చింది.",
  "Ee naanelu entha prathyekamante, vaati meedhe special gaa oka research article vachindhi.", 2, [
    S("office", "an old numismatics journal open at an article page with coin photographs",
      "the journal article on the two coins", "black-and-white coin plates, printed columns, a lamp",
      "top-down shot, 50 mm lens", P=NOBODY)], tag="coin", search="Roman gold coin")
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
B("రెండూ ఈ ఊరి మట్టిలోనే, ఈ రాతి గుడి కంటే పాత పొరలో దొరికాయి.",
  "Rendoo ee oori mattilone, ee raathi gudi kante paatha poralo dhorikaayi.", 2, [
    S("dig", "a trench wall with clear soil layers and a small paper tag pinned to the lowest layer",
      "the layer where the coins lay", "brown and grey bands, a pin flag, a tape measure",
      "close-up, 50 mm lens", P=NOBODY)], tag="coin", search="Roman gold coin")
B("అంటే, దాదాపు పదిహేను వందల ఏళ్ళ క్రితమే, రోమ్ బంగారం మన కృష్ణా ఒడ్డుకి వచ్చింది.",
  "Ante, dhaadhaapu padhihenu vandhala ella krithame, Rome bangaaram mana Krishna odduki vachindhi.", 2,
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
  "Appudu A S I oka dhimmathirige nirnayam theesukundhi.", 2,
  scene=DOC("National Culture Fund, Ministry of Culture: Monuments of Telangana under Hyderabad Circle", NCF,
            "THE DECISION",
            ["The Kudavelly Sangameswara temple was originally located at the meeting point of Tungabhadra and "
             "Krishna river, 20 km (12 mi) north east from the current site at Kudavelly village.",
             "It was shifted to Alampur in 1979 when the original site got submerged due to the construction of "
             "Srisailam dam."],
            "It was shifted to Alampur in 1979 when the original site got submerged"), tag="decide",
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
B("రాళ్ళను ఒకదానిపై ఒకటి పేర్చారు. లోపల మెటల్ బిగింపులతో పట్టి ఉంచారు.",
  "Raallanu okadhaanipai okati perchaaru. Lopala metal bigimpulatho patti unchaaru.", 3, [
    S("camp", "two carved stone blocks pulled apart, showing a crosswise metal clamp slot cut across both",
      "the hidden metal tie between the stones", "a dovetail slot, dull metal, chisel marks, no mortar at all",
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
B("ఊహించండి, మీ ఇంటిని ముక్కలు చేసి, ఇంకో ఊరిలో మళ్ళీ కట్టడం.",
  "Oohinchandi, mee intini mukkalu chesi, inko oorilo mallii kattadam.", 3, [
    S("river", "a village house drawn as numbered pieces floating apart in the air, like an exploded diagram",
      "a home in pieces", "tiles, beams, a door, each with a small number", "medium-wide shot, 35 mm lens",
      P=NOBODY)], search=T_ALAM)
B("అలంపూర్, తుంగభద్ర ఒడ్డున ఉన్న పాత గుళ్ళ ఊరు. ఇప్పుడు తెలంగాణాలోని జోగులాంబ గద్వాల్ జిల్లా.",
  "Alampur, Thungabhadhra odduna unna paatha gulla ooru. Ippudu Telangana loni Jogulaamba Gadhwaal jillaa.", 3,
  scene=MAP([(ALAMPUR_LL, "ALAMPUR", 0.4), (KURNOOL, "KURNOOL", 1.2), (SANGAM, "SANGAMESWARAM", 2.0),
             (HYD, "HYDERABAD", 2.8)], [[77.7, 15.6], [78.9, 17.6]]), tag="alampur", search=T_ALAM)
B("కానీ కొత్త చోట కట్టే ముందు, ఇంకో పెద్ద సవాల్ ఎదురైంది.",
  "Kaani kottha chota katte mundhu, inko peddha savaal edhuraindhi.", 3, [
    S("alam", "an empty high piece of land near a small town, pegged out with string for a new temple",
      "the bare new site waiting", "wooden pegs, a lime line on the ground, a pile of stones under tarpaulin",
      "wide shot, 28 mm lens", P=ASI)], tag="foundation", search=T_ALAM)
B("ఆ కొన్నేళ్ళు, ఈ గుడి ఎక్కడా నిలబడి లేదు. ముక్కలుగా నేల మీద పడుకుని ఉంది.",
  "Aa konnellu, ee gudi ekkadaa nilabadi ledhu. Mukkalugaa nela meedha padukuni undhi.", 3, [
    S("camp", "rows of carved temple stones under tarpaulins in a stackyard during rain", "the temple waiting",
      "blue tarpaulins, puddles, numbered stones, a watchman's hut", "wide shot, 28 mm lens", P=NOBODY)],
  tag="foundation", search=T_ALAM)
B("పాత గుడి పునాది ఎంత లోతులో ఉంది? అది తెలియకపోతే, కొత్తగా కట్టలేరు.",
  "Paatha gudi punaadhi entha lothulo undhi? Adhi theliyakapothe, kotthagaa kattaleru.", 3, [
    S("dig", "a deep narrow trench cut down beside the old foundation where a temple's sanctum once stood",
      "looking down into the deep cut", "a long wooden ladder, layered soil and stone, a measuring staff",
      "high-angle shot looking down, 24 mm lens")], tag="foundation", search=T_ALAM)
B("ఏ ఎస్ ఐ రిపోర్ట్ చూడండి. గర్భగుడి కింద, ఏడు పాయింట్ నాలుగు ఐదు మీటర్ల లోతులో మొదటి లెవెల్!",
  "A S I report choodandi. Garbhagudi kindha, edu point naalugu aidhu meterla lothulo modhati level!",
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
  "Agadikola Sri... aaro shathaabdham modhati naati Chaalukyula lipi ani report.", 3,
  scene=DOC(f"{IAR_SRC} 1982-83, p. 9", IAR83, "SIX LETTERS IN THE FOUNDATION",
            ["These details were necessary for reconstructing the complex at a new site.",
             "in phase - III an inscribed slab containing six letters \u201cAgadikola Sri\u201d in Chalukyan "
             "characters dateable to early sixth century AD was found."],
            "six letters \u201cAgadikola Sri\u201d in Chalukyan characters dateable to early sixth century AD"),
  tag="agadi", search=T_ALAM)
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
B("అలంపూర్ సంగమేశ్వర గుడి వయసు మీదే, ఇప్పటికీ పెద్ద గొడవ ఉంది.",
  "Alampur Sangameshwara gudi vayasu meedhe, ippatikee peddha godava undhi.", 3, [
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
B("నాలుగు ఆధారాలు, నాలుగు జవాబులు. ఇందులో ఏది నిజం?",
  "Naalugu aadhaaraalu, naalugu javaabulu. Indhulo edhi nijam?", 3, [
    S("office", "four pencil circles on printed pages laid side by side, one crossed out", "four answers at once",
      "a pencil, an eraser, printed pages, a magnifying glass", "top-down close-up, 50 mm lens", P=NOBODY)],
  tag="date", search=T_ALAM)
B("ఒక్క మాటలో, ఎగ్జాక్ట్ డేట్ మీద ఎక్స్‌పర్ట్స్ ఇంకా ఒక్క మాట మీదకి రాలేదు.",
  "Okka maatalo, exact date meedha experts inkaa okka maata meedhaki raaledhu.", 3, [
    S("alam", "the old temple's tower against a cloudy sky, half in shadow", "the unanswered date",
      "weathered stone, a crow on the amalaka, moving cloud shadow", "low-angle shot, 35 mm lens")],
  tag="date", search=T_ALAM)
B("కానీ ఆ డాక్యుమెంట్ ఒక్క విషయం తేల్చి చెప్పింది. అలంపూర్ చాళుక్యుల గుళ్ళలో, ఇదే అన్నిటికంటే పాతది.",
  "Kaani aa document okka vishayam thelchi cheppindhi. Alampur Chaalukyula gullalo, idhe annitikante paathadhi.", 3, [
    S("alam", "a row of old Chalukyan temples at Alampur with the rebuilt Sangamesvara temple in front",
      "the oldest one in front of the others", "curved towers in a line, a lawn, the river plain",
      "wide telephoto shot, 85 mm lens", label="OLDEST", label_te="అన్నిటికంటే పాతది")], tag="oldest",
  search="Alampur Navabrahma temples")

# ================================================================ 4 THE ONE THAT STAYED
B("సరే. మరి నీళ్ళలో మునిగే ఆ మొదటి సంగమేశ్వర గుడి సంగతేంటి?",
  "Sare. Mari neellalo munige aa modhati Sangameshwara gudi sangathenti?", 4, [
    S("sub", "the stone tower of the temple in the reservoir at noon, glare on the water", "back to the first temple",
      "heat haze, a dragonfly, the hills pale", "wide shot, 35 mm lens", motion="pan_right")], search=T_SUB)
B("దాన్ని ఎవరూ తరలించలేదు. డ్యామ్ నీళ్ళు వచ్చాయి, గుడి అక్కడే మునిగింది.",
  "Dhaanni evaruu tharalinchaledhu. Dam neellu vachaayi, gudi akkade munigindhi.", 4,
  scene=MAP([(SANGAM, "SANGAMESWARAM: STAYED", 0.4), (DAM_LL, "SRISAILAM DAM", 1.6)],
            [[78.1, 15.85], [79.05, 16.25]], routes=[(DAM_LL, SANGAM, 2.2)]), tag="stayed", search=T_SUB)
B("ప్రతి ఏడాది వానలు పడితే, శ్రీశైలం రిజర్వాయర్ నిండుతుంది.",
  "Prathi edaadhi vaanalu padithe, Srisailam reservoir nindu thundhi.", 4, [
    F("monsoon rain river", T_DAM), S("dam", "monsoon rain falling on a huge reservoir among hills",
                                      "the reservoir filling in the rain", "rain rings on the water, low clouds",
                                      "wide shot, 35 mm lens")], tag="cycle", search=T_DAM)
B("ఎగువన కర్ణాటక, మహారాష్ట్రలో వానలు పడితే, ఆ వరద అంతా ఇక్కడికే వస్తుంది.",
  "Eguvana Karnataka, Maharaashtra lo vaanalu padithe, aa varadha anthaa ikkadike vasthundhi.", 4, [
    S("river", "a swollen brown river in flood rushing between rocky hills after monsoon rain",
      "the flood coming down", "foam, floating branches, a submerged sandbank", "wide shot, 28 mm lens",
      P=NOBODY)], tag="cycle", search=T_RIVER)
B("నీళ్ళు మెల్లగా గుడి మెట్లు ఎక్కుతాయి. తర్వాత గర్భగుడిలోకి వస్తాయి.",
  "Neellu mellagaa gudi metlu ekkuthaayi. Tharvaatha garbhagudiloki vasthaayi.", 4, [
    S("sanc", "river water spreading across the stone floor of a small lamp-lit sanctum towards a linga",
      "water entering the sanctum", "one oil lamp still burning, flowers floating, wet pedestal",
      "low floor-level shot, 24 mm lens", P=NOBODY)], tag="cycle", search=T_SUB)
B("చివరికి శిఖరం కూడా కనిపించదు. పైన ఖాళీ నీళ్ళు మాత్రమే.",
  "Chivariki shikharam kuudaa kanipinchadhu. Paina khaalee neellu maathrame.", 4, [
    S("sub", "an empty calm reservoir surface where a temple tower stood, a single buoy of floating flowers",
      "nothing left above the water", "a ring of marigolds floating, faint ripples, hills",
      "wide shot, 35 mm lens", motion="zoom_out")], tag="cycle", search=T_SUB)
B("న్యూస్ రిపోర్ట్స్ ప్రకారం, ఆరు నుంచి ఎనిమిది నెలలు... గుడి నీళ్ళలోనే.",
  "News reports prakaaram, aaru nunchi enimidhi nelalu... gudi neellalone.", 4,
  scene=CHECK("ప్రతి ఏడాది జలాధివాసం", [("నీళ్ళు మెట్ల మీదకి", True, 0.5), ("గర్భగుడిలోకి నీళ్ళు", True, 1.3),
                                        ("శిఖరం కూడా మునక", True, 2.1), ("6-8 నెలలు నీళ్ళ కిందే", True, 3.0)]),
  tag="months", search=T_SUB)
B("అంటే, ఏడాదిలో సగానికి పైగా ఈ దేవుడు నీళ్ళ కిందే ఉంటాడు.",
  "Ante, edaadhilo sagaaniki paigaa ee dhevudu neella kindhe untaadu.", 4, [
    S("sanc", "a stone linga seen through clear green water inside a flooded sanctum, a fish passing",
      "the god under the water", "a small fish, silt, a shaft of light, the stone pedestal",
      "underwater close-up, 35 mm lens", P=NOBODY)], tag="months", search=T_SUB)
B("ఊరి వాళ్ళు దీన్ని జలాధివాసం అంటారు. దేవుడు నీళ్ళలో ఉంటాడని నమ్మకం.",
  "Oori vaallu dheenni jalaadhivaasam antaaru. Dhevudu neellalo untaadani nammakam.", 4, [
    S("river", "village women placing a small leaf boat with a lamp on the reservoir near the drowned temple",
      "a lamp sent out over the water", "a leaf boat, a tiny flame, flowers, ripples", "medium shot, 50 mm lens",
      P=DEVOTEES)], tag="jala", search=T_SUB)
B("ఎండాకాలం వస్తే, నీళ్ళు వెనక్కి తగ్గుతాయి. మొదట శిఖరం పైకి తేలుతుంది.",
  "Endaakaalam vasthe, neellu venakki thagguthaayi. Modhata shikharam paiki theluthundhi.", 4, [
    S("sub", "the top of a temple tower just showing above low reservoir water in harsh summer light",
      "the first sight of the tower again", "dry cracked shore, the tower's tip, a heron",
      "wide telephoto shot, 85 mm lens")], tag="summer", search=T_SUB)
B("తర్వాత గోడలు, మండపం, చివరికి గర్భగుడి బయటపడతాయి.",
  "Tharvaatha godalu, mandapam, chivariki garbhagudi bayatapadathaayi.", 4, [
    P(T_SUB), S("emer", "the full temple standing on dried mud, walls and mandapam visible, water far behind",
                "the whole temple back in the open", "a mud line on the walls, puddles, a path of stepping stones",
                "wide shot, 24 mm lens", motion="zoom_out")], tag="summer", search=T_SUB)
B("గోడల నిండా బురద, నాచు. ముందు గుడిని శుభ్రం చేస్తారు.",
  "Godala nindaa burada, naachu. Mundhu gudini shubhram chesthaaru.", 4, [
    S("emer", "villagers scrubbing mud off old temple steps with brooms and buckets of water",
      "the cleaning day", "coconut-fibre brushes, steel buckets, mud sliding off the stone",
      "medium shot, 35 mm lens", P=DEVOTEES)], tag="summer", search=T_SUB)
B("కొన్ని ఏళ్ళు నీళ్ళు త్వరగా తగ్గుతాయి. కొన్ని ఏళ్ళు ఆలస్యం. ఆ ఏడాది వానల మీద ఆధారం.",
  "Konni ellu neellu thvaragaa thagguthaayi. Konni ellu aalasyam. Aa edaadhi vaanala meedha aadhaaram.", 4, [
    S("sub", "water marks of several years drawn as dark lines at different heights on a temple tower",
      "the different water lines", "wet bands, dry bands, algae", "close-up, 50 mm lens")], tag="months",
  search=T_SUB)
B("తర్వాతే మళ్ళీ పూజలు మొదలు. దూరం నుంచి భక్తులు వస్తారు.",
  "Tharvaathe mallii poojalu modhalu. Dhooram nunchi bhakthulu vasthaaru.", 4, [
    S("sanc", "the first puja in the cleaned sanctum, a priest waving a camphor flame before the linga",
      "the first aarti after the water", "a camphor plate, bells, flowers, wet stone drying",
      "medium shot from behind, 50 mm lens"),
    F("temple puja india", T_SUB)], tag="summer", search=T_SUB)
B("అంటే ఈ దర్శనం కూడా ఒక సీజన్ లాంటిదే. మామిడి పళ్ళ సీజన్ లాగా.",
  "Ante ee dharshanam kuudaa oka season laantidhe. Maamidi palla season laagaa.", 4, [
    S("river", "a basket of ripe yellow mangoes at a roadside stall in a hot Andhra summer", "summer's mangoes",
      "a bamboo basket, mango leaves, a steel scale", "close-up, 50 mm lens", P=NOBODY)], search=T_SUB)
B("ఆగస్ట్ ఒకటిన, గుడి మళ్ళీ నీళ్ళలోకి వెళ్ళిపోయింది. న్యూస్‌లో కూడా వచ్చింది.",
  "August okatina, gudi mallii neellaloki vellipoyindhi. Newslo kuudaa vachindhi.", 4,
  scene=DOC("Devotees Must Wait Till March For Sangameswara Darshan", DC26, "BACK UNDER WATER",
            ["With the temple now submerged, devotees will have to wait for the Srisailam reservoir level to recede and the shrine to emerge fully.",
             "The next opportunity for darshan is expected around March 2027."],
            "The next opportunity for darshan is expected around March 2027.", style="news", outlet="Deccan Chronicle",
            date="30 Aug 2026"), tag="now", search=T_SUB)
B("సంగమేశ్వరం గుడి దర్శనం, మళ్ళీ మార్చ్ దగ్గర్లోనే ఉండొచ్చని రిపోర్ట్.",
  "Sangameshwaram gudi dharshanam, mallii March dhaggarlone undochani report.", 4, [
    S("sub", "the temple tower at dusk with only its top above the water, the first star in the sky",
      "waiting for spring", "a thin moon, the tower's reflection, calm water", "wide shot, 35 mm lens",
      motion="pan_left")], tag="now", search=T_SUB)
B("అంటే, మనం ఈ వీడియో చూస్తున్న ఈ రోజుల్లో, ఆ దేవుడు నీళ్ళ కిందే.",
  "Ante, manam ee video choosthunna ee rojullo, aa dhevudu neella kindhe.", 4, [
    S("sub", "the calm reservoir at night with no tower visible, only a lamp boat drifting",
      "the god under the water tonight", "a tiny leaf-boat lamp, black water, stars",
      "wide shot, 35 mm lens")], tag="now", search=T_SUB)
B("ఇప్పుడు ఒకసారి, ఈ రెండు గుళ్ళనీ పక్కపక్కన పెట్టి చూద్దాం.",
  "Ippudu okasaari, ee rendu gullanee pakkapakkana petti chooddhaam.", 4,
  scene=CHECK("రెండు సంగమేశ్వర గుళ్ళు", [
      ("SANGAMESWARAM: STAYED", True, 0.8), ("ALAMPUR: MOVED 25 KM", True, 2.2)]), tag="compare", search=T_SUB)
B("ఈ రెండు గుళ్ళ దేవుడి పేరూ ఒక్కటే. సంగమేశ్వరుడు. నదులు కలిసే చోటి దేవుడు.",
  "Ee rendu gulla dhevudi peruu okkate. Sangameshwarudu. Nadhulu kalise choti dhevudu.", 4, [
    S("sanc", "two lamps burning side by side before a dark linga", "one god, two temples",
      "two brass lamps, flowers, a stone pedestal", "close-up, 50 mm lens", P=NOBODY)], tag="name",
  search=T_SUB)
B("ఒకటి రాయి రాయిగా ప్రయాణం చేసింది. ఇంకోటి అక్కడే నిలబడి, నీళ్ళతో పోరాడుతోంది.",
  "Okati raayi raayigaa prayaanam chesindhi. Inkoti akkade nilabadi, neellatho poraaduthondhi.", 4, [
    S("alam", "the rebuilt temple on dry high ground under a blue sky", "the temple that moved",
      "dry grass, a clear sky, long shadows", "wide shot, 28 mm lens"),
    S("sub", "the temple tower in the water under a grey sky", "the temple that stayed",
      "grey water, a heron, ripples", "wide shot, 28 mm lens", cue="ఇంకోటి")], tag="compare", search=T_SUB)
B("అలంపూర్ గుడి ఎప్పుడూ పొడిగానే ఉంటుంది. కానీ దాని అసలు ఊరు, నీళ్ళ కింద ఉంది.",
  "Alampur gudi eppuduu podigaane untundhi. Kaani dhaani asalu ooru, neella kindha undhi.", 4, [
    S("dam", "a wide reservoir surface where a village and a temple once stood, nothing visible above it",
      "the drowned old site of Kudavelli", "calm water to the horizon, a far bank of hills, a lone boat",
      "wide shot, 24 mm lens", motion="pan_right")], tag="compare", search=T_DAM)
B("సంగమేశ్వరం గుడి సొంత మట్టిలోనే ఉంది. కానీ ఏడాదిలో ఎక్కువ రోజులు కనిపించదు.",
  "Sangameshwaram gudi sontha mattilone undhi. Kaani edaadhilo ekkuva rojulu kanipinchadhu.", 4, [
    P(T_SUB, "zoom_out")], tag="compare", search=T_SUB)
B("ఏది కరెక్ట్? గుడిని కాపాడటం అంటే ఊరు మార్చడమా, లేక మట్టిని వదలకపోవడమా?",
  "Edhi correct? Gudini kaapaadatam ante ooru maarchadamaa, leka mattini vadhalakapovadamaa?", 4, [
    S("river", "two paths on a riverbank at dusk, one leading up a hill, one leading down into the water",
      "the two choices", "a fork in a dirt path, footprints, the water's edge", "wide shot, 28 mm lens",
      P=NOBODY)], search=T_RIVER)

# ================================================================ 5 THE QUESTION UNDER THE WATER
B("కూడవెల్లి గుడి గోడల మీద, ఇంకో రెండు ఆధారాలు దొరికాయి.",
  "Kuudavelli gudi godala meedha, inko rendu aadhaaraalu dhorikaayi.", 5, [
    S("kuda", "an inscription carved in old letters on the wall of a Chalukyan shrine, lit from the side",
      "the carved words on the wall", "sharp raking light, worn letters, lichen", "close-up, 85 mm lens",
      P=NOBODY)], tag="inscr", search=T_ALAM)
B("ఒకటి ఎనిమిదో శతాబ్దం నాటి తెలుగు కన్నడ లిపిలో రాసిన శాసనం.",
  "Okati enimidho shathaabdham naati Telugu Kannada lipilo raasina shaasanam.", 5, [
    S("office", "a paper rubbing of an old inscription spread on a table with a ruler", "the 8th-century letters",
      "black rubbing paper, chalk, a ruler", "top-down shot, 50 mm lens", P=NOBODY, label="8TH CENTURY")],
  tag="inscr", search=T_ALAM)
B("ఇంకోటి సెవెంటీన్ ట్వెంటీ ఫోర్ నాటిది. సంగమేశ్వరుడికి భూమి దానం చేసిన రికార్డ్.",
  "Inkoti seventeen twenty four naatidhi. Sangameshwaruduki bhoomi dhaanam chesina record.", 5,
  scene=DOC(f"{IAR_SRC} 1978-79, pp. 76-77", IAR79, "TWO INSCRIPTIONS, KUDAVELLI",
            ["One of the two inscriptions engraved on the wall of the central shrine of the Kudali-Sangamesvara "
             "temple and written in Telugu-Kannada characters of the eighth century A.D.",
             "The other one, in Telugu language and characters, engraved on the doorway of the mukhamandapa, is "
             "dated in Saka 1646 (A.D. 1724); it records the grant of land ... and also the gifts to the principal "
             "deity Sangamesvara."],
            "the gifts to the principal deity Sangamesvara."), tag="inscr", search=T_ALAM)
B("అంటే, పదిహేను వందల ఏళ్ళ క్రితమే, ఈ సంగమం దగ్గర ఇటుక గుళ్ళు ఉండేవి.",
  "Ante, padhihenu vandhala ella krithame, ee sangamam dhaggara ituka gullu undevi.", 5, [
    S("myth", "generations of worshippers' oil lamps glowing along the steps of a river confluence at night",
      "a line of lamps over the ages", "clay lamps on every step, reflections in the water",
      "wide shot, 28 mm lens", P=DEVOTEES)], search=T_RIVER)
B("రోమన్ బంగారం వచ్చింది, చాళుక్యులు గుడి కట్టారు, తర్వాత డ్యామ్ వచ్చింది.",
  "Roman bangaaram vachindhi, Chaalukyulu gudi kattaaru, tharvaatha dam vachindhi.", 5, [
    S("dig", "a Roman gold coin resting on a carved temple stone with a dam drawing behind", "three ages together",
      "the coin, chisel marks on the stone, a blueprint edge", "close-up, 85 mm lens", P=NOBODY),
    S("dam", "the dam's spillway at dusk", "the newest chapter", "water pouring from gates, mist",
      "wide shot, 35 mm lens", cue="డ్యామ్")], search=T_DAM)
B("రాజులు మారారు, లిపులు మారాయి, ఊళ్ళు మునిగాయి. నదులు కలిసే ఆ చోటు మాత్రం అదే.",
  "Raajulu maaraaru, lipulu maaraayi, oollu munigaayi. Nadhulu kalise aa chotu maathram adhe.", 5, [
    F("river confluence india", T_RIVER, "zoom_out")], search=T_RIVER)
B("ఆ రెండు శాసనాల మధ్య, దాదాపు వెయ్యేళ్ళు. అయినా జనం ఈ దేవుణ్ణి మర్చిపోలేదు.",
  "Aa rendu shaasanaala madhya, dhaadhaapu veyyellu. Ayinaa janam ee dhevunni marchipoledhu.", 5, [
    S("sanc", "many hands of different ages offering flowers before a linga, only hands visible",
      "offerings across generations", "old hands, young hands, bangles, jasmine, a lamp",
      "close-up, 50 mm lens", P=DEVOTEES)], tag="inscr", search=T_SUB)
B("ఇన్ని ఆధారాలు దొరికినా, ఇప్పుడు మిగిలిన పెద్ద ప్రశ్న ఒక్కటే.",
  "Inni aadhaaraalu dhorikinaa, ippudu migilina peddha prashna okkate.", 5, [
    S("sub", "the temple tower in the reservoir at night under a full moon", "the last question",
      "moonlight path on the water, the dark tower", "wide shot, 35 mm lens")], tag="open", search=T_SUB)
B("నెలల తరబడి నీళ్ళలో ఉన్నా, ఆ వేప లింగం ఎలా నిలబడుతోంది?",
  "Nelala tharabadi neellalo unnaa, aa vepa lingam elaa nilabaduthondhi?", 5, [
    S("sanc", "a dark wooden linga in a lamp-lit sanctum with a thin film of river water on the floor",
      "the linga standing in the shallow water", "lamp reflections in the water, wood grain, flowers",
      "low close-up, 50 mm lens", P=NOBODY, hero=True, v=(
          "a dark wooden linga stands in a lamp-lit sanctum; a thin film of water covers the floor.",
          "lamp reflections tremble in the water around the pedestal; one flame bends and steadies.",
          "a single drop falls from the ceiling and makes a small ring in the water.",
          "very slow push in at floor level", "trembling reflections, one water drop, small flame",
          "a water drop, a faint bell"), frm="still")], tag=["open", "neem"], search=T_SUB)
B("అది నిజంగా చెక్కేనా? ఎవరైనా సైంటిఫిక్‌గా టెస్ట్ చేసిన రికార్డ్ మాకు దొరకలేదు.",
  "Adhi nijamgaa chekkenaa? Evarainaa scientific gaa test chesina record maaku dhorakaledhu.", 5,
  scene=CHECK("వేప లింగం: మనకు తెలిసింది", [("భక్తుల నమ్మకం: వేప చెక్క", True, 0.6),
                                          ("నెలల తరబడి నీళ్ళ కింద", True, 1.6),
                                          ("సైంటిఫిక్ టెస్ట్ రికార్డ్", False, 2.8)]),
  tag=["open", "neem"], search=T_SUB)
B("నమ్మేవాళ్ళకి అది దేవుడి మహిమ. ప్రశ్నించేవాళ్ళకి, ఇంకా జవాబు దొరకని పజిల్.",
  "Nammevaallaki adhi dhevudi mahima. Prashninchevaallaki, inkaa javaabu dhorakani puzzle.", 5, [
    S("sanc", "a devotee's silhouette praying at the doorway of a lamp-lit sanctum", "faith and the question",
      "lamplight, a bell rope, a shadow on the stone", "medium shot from behind, 50 mm lens", P=DEVOTEES)],
  tag=["open", "neem"], search=T_SUB)
B("గుడిని కాపాడటానికి, కొన్నిసార్లు ఊరు మార్చాలి. కొన్నిసార్లు ఓపికగా ఎదురుచూడాలి.",
  "Gudini kaapaadataaniki, konnisaarlu ooru maarchaali. Konnisaarlu opikagaa edhuruchoodaali.", 5, [
    S("alam", "the rebuilt temple at dawn with mist on the plain", "patience and change",
      "mist, dew, the curved tower glowing", "wide shot, 24 mm lens", motion="zoom_out")], search=T_ALAM)
B("ఈ కథలో విలన్ ఎవరూ లేరు. కరెంట్ కావాలి, పంటలకి నీళ్ళు కావాలి, గుడీ కావాలి.",
  "Ee kathalo villain evaruu leru. Current kaavaali, pantalaki neellu kaavaali, gudee kaavaali.", 5, [
    S("river", "green paddy fields fed by a canal, power lines crossing them, a temple tower far away",
      "what the dam gave", "a canal, transmission towers, paddy, a far temple", "wide shot, 28 mm lens",
      P=NOBODY)], search=T_DAM)
B("వచ్చే సమ్మర్‌లో ఆ శిఖరం మళ్ళీ నీళ్ళ మీద కనిపిస్తే, ఒక్కటి గుర్తుంచుకోండి.",
  "Vache summer lo aa shikharam mallii neella meedha kanipisthe, okkati gurthunchukondi.", 5, [
    S("sub", "the temple tower just above the water at sunrise, light hitting its top", "the tower returning",
      "golden light on wet stone, mist, a heron flying past", "wide shot, 35 mm lens", hero=True, v=(
          "sunrise mist lies on the reservoir; the temple tower stands just above the water.",
          "golden light slowly reaches the wet top of the tower; mist drifts past it.",
          "a heron glides through the back of the frame; the light settles on the stone.",
          "slow push in over the water, steady", "drifting mist, soft light change, one bird far back",
          "water lapping, morning birds"), frm="text")], tag="end", search=T_SUB)
B("దాని తోబుట్టువు, అలంపూర్‌లో పొడి నేల మీద నిలబడి ఉంది.",
  "Dhaani thobuttuvu, Alampur lo podi nela meedha nilabadi undhi.", 5, [P(T_ALAM, "zoom_out")], tag="end",
  search=T_ALAM)
B("ఒకటి నీళ్ళలో, ఒకటి నేల మీద. రెండూ కలిసి, ఒకే నది కథ చెబుతున్నాయి.",
  "Okati neellalo, okati nela meedha. Renduu kalisi, oke nadhi katha chebuthunnaayi.", 5,
  scene=MAP([(SANGAM, "STAYED", 0.4), (ALAMPUR_LL, "MOVED", 1.4), (DAM_LL, "SRISAILAM DAM", 2.4)],
            [[77.9, 15.7], [79.0, 16.25]]), tag="end", search=T_RIVER)
B("మీరైతే ఏం చేసేవారు? గుడిని తరలించేవారా, నీళ్ళకే వదిలేసేవారా? కామెంట్‌లో చెప్పండి.",
  "Meeraithe em chesevaaru? Gudini tharalinchevaaraa, neellake vadhilesevaaraa? Comment lo cheppandi.", 5, [
    S("river", "the river confluence at golden hour seen from a hill, both banks in view", "the choice to you",
      "two rivers meeting, a far temple tower in the water, long shadows", "wide shot, 24 mm lens",
      motion="zoom_out")], search=T_RIVER)
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 5, [
    S("sub", "the temple tower in the reservoir under a starry sky", "the last image",
      "stars reflected in the calm water, the dark tower", "wide shot, 24 mm lens", motion="zoom_out")],
  search=T_SUB)


# ================================================================ PROOF TABLE
def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


GOV_Q = "Normally most of the time this temples is submerged in Srisailam back water."
claims = [
    C("The Sangameswaram temple (Nandyal district, AP) stays in the Srisailam backwater for most of the year and "
      "comes up in summer, when worship starts again after cleaning.", ["hook_sub", "proof_gov", "stayed", "summer",
                                                                         "compare"], "fact",
      [NANDYAL, DC26, FED, HANS], GOV_Q + " It appears in Summer Season"),
    C("Each monsoon the Srisailam reservoir fills from the upstream floods; the water climbs the steps, enters the "
      "sanctum and finally covers the tower.", ["cycle"], "fact", [NANDYAL, DC26, FED],
      "Water enters the sanctum sanctorum at about 838 feet and reaches the mandapam at around 852 feet."),
    C("Press reports put the time under water at about six to eight months a year; it varies with the year's "
      "rains.", ["months"], "fact", [NANDYAL, DC25, DC26, FED],
      "submerged under Krishna waters for six to seven months annually"),
    C("It is under water now: in 2026 it went under on 1 August and darshan is expected around March 2027 "
      "(Deccan Chronicle, 30 Aug 2026); the district site says it is submerged most of the time.", ["now"], "fact",
      [DC26, NANDYAL], "The next opportunity for darshan is expected around March 2027."),
    C("Sangameswaram is in Nandyal district (Kothapalli mandal), on the Krishna amid the Nallamala hills.",
      ["place"], "fact", [NANDYAL, DC26, FED],
      "Sangameswaram is a place where seven rivers joints and known on Saptanadi Sangameswaram."),
    C("The place is called Saptanadi Sangameswaram; the district site lists Veni, Tunga, Bhadra, Bheemarathi, "
      "Malaprabha and Bhavanasi as the rivers that join the Krishna.", ["seven"], "fact", [NANDYAL, FED, DC26],
      "The river Veni, Tunga, Bhadra, Bheeravathi, Malyaprabha, Bhavanasi joins Krishna."),
    C("The Bhavanasi meets the Krishna at the Sangameswaram temple.", ["bhavanasi"], "fact", [NANDYAL, FED],
      "The river Veni, Tunga, Bhadra, Bheeravathi, Malyaprabha, Bhavanasi joins Krishna."),
    C("Belief, not history: Dharmaraja (Yudhishthira) of the Pandavas installed the linga; devotees believe it is "
      "carved from neem wood (Vepadaru Sivalingam) and stays intact under water (jaladhivasam). No scientific test "
      "of the wood was found.", ["legend", "neem", "jala", "open"], "legend", [NANDYAL, DC26, DC25, FED],
      "It was known that Darmaraja of Pandawas established sivalingam at the junction of the rivers."),
    C("Srisailam's Mallikarjuna is counted among the twelve Jyotirlingas (a belief of devotees).", ["jyotir"],
      "legend", [NANDYAL], "is listed as one of the twelve Jyotirlingams existing in the country."),
    C("Before the Srisailam Irrigation Hydel Project's water came, the ASI excavated Kudavelli at the "
      "Krishna-Tungabhadra confluence (then Mahbubnagar district), about 1978-79.", ["dam", "survey", "kuda", "dig"],
      "fact", [IAR79, NCF],
      "carried out excavation at Kudavelli, situated at the confluence of the rivers Krishna and Tungabhadra, with "
      "a view to establishing the cultural sequence of the site before its submergence due to the Srisailam "
      "Irrigation Hydel Project."),
    C("The ASI's Temple Survey Project documented the major temple complexes that the Srisailam Project would "
      "submerge.", ["survey"], "fact", [IAR79, NCF],
      "The Temple Survey Project (Southern Region) has also undertaken the detailed documentation of major "
      "temple-complexes getting submerged under the Srisailam, Project."),
    C("Kudavelli Sangameswara takes its name from sangam (confluence); the ASI calls it the Kudali-Sangamesvara "
      "temple, and both temples' god is Sangameswara.", ["name"], "fact", [NCF, IAR79],
      "Kudavelly Sangameswara is derived from the word Sangam meaning confluence of two or more rivers."),
    C("The dig found walls and brick shrines of the 4th-6th century AD under the temple; after a gap of about two "
      "hundred years the stone Sangamesvara temple was founded (8th century per the ASI excavators).",
      ["periods"], "fact", [IAR79, IAR83, NCF],
      "Occupation was resumed in Period II after a gap of nearly two hundred years. Period II A (eighth century to "
      "twelfth century A.D.) is remarkable, for it witnessed the foundation of the early Chalukyan Sangamesvara "
      "Siva temple."),
    C("Two foreign gold coins were found at Kudavelli: one of Roman emperor Constantius II (AD 337-361) and a half "
      "coin of Byzantine emperor Anastasius (AD 491-518), perforated to be worn; a journal article was written on "
      "them (Ghosh & Ismail 1980).", ["coin", "coin_tease"], "fact", [IAR79, CHRE],
      "two gold coins (pl. VII A), one belonging to the Roman emperor Constantius II ( A.D. 337-361) and the other "
      "one (half cut) belonging to the second Byzantine emperor Anastasisus ( A.D. 491-518) are noteworthy."),
    C("The temple was dry stone masonry with metal ties; the ASI removed the plaster, drew it to scale and took it "
      "apart layer by layer, stone by stone.", ["plaster", "drawings", "dry", "layers", "twin"], "fact",
      [IAR80, IAR79, ESAM, VGO],
      "After exposition the detailed architectural drawings to scale were prepared to transplant the temple built "
      "in dry stone masonry."),
    C("The entire temple with its prakara was dismantled and shifted to Alampur, 25 km away (ASI 1980-81; the NCF "
      "says the shift was in 1979); Alampur is now in Jogulamba Gadwal district, Telangana.",
      ["decide", "shift", "alampur", "rebuilt", "end"], "fact", [IAR81, NCF, ESAM, VGO],
      "The entire temple with its prakara has been dismantled and shifted to Alampur, which is 25 km away from the "
      "original temple site, for its reconstruction."),
    C("For the rebuild the ASI dug under the sanctum (1982-83): the first working level lay at 7.45 m, a platform "
      "of ant-hill earth and taki slabs; a slab reading 'Agadikola Sri' in early-sixth-century Chalukyan characters "
      "was found.", ["foundation", "agadi"], "fact", [IAR83, NCF],
      "the first working level was found at a depth of 7.45 m which consisted of river borne silt and clay."),
    C("The 23 Papanasi temples near Alampur were also dismantled and moved to higher ground because of the "
      "Srisailam dam.", ["papanasi"], "fact", [NCF, IAR83, ESAM],
      "These temples were transplanted on a higher place, not far from their original locus as a result of the "
      "SrisailamDam."),
    C("The temple's date is disputed: the NCF page's heading says Pulakesin II in 740 AD, its text says "
      "pre-Pulakesin-II (r. 610-642), the ASI excavators said 8th century, the site board names Vikramaditya I "
      "(655-681); the NCF calls it the oldest Chalukyan temple at Alampur.", ["date", "age_line", "oldest"],
      "disputed", [NCF, IAR79, ESAM, VGO],
      "On the basis of a label inscription found in the temple, the temple is dated to pre-Pulakesin-II (r. "
      "610-642 CE) time period and is the oldest of all the Chalukyan temples at Alampur."),
    C("Two inscriptions at Kudavelli: one in 8th-century Telugu-Kannada characters, one of AD 1724 (Saka 1646) "
      "recording gifts to the principal deity Sangamesvara.", ["inscr"], "fact", [IAR79, NCF],
      "One of the two inscriptions engraved on the wall of the central shrine of the Kudali-Sangamesvara temple "
      "and written m Telugu-Kannada characters of the eighth century A.D."),
]

# ================================================================ BOARD
board = {
    "topic": "Sangameswaram: the temple under the Srisailam backwater and its twin moved stone by stone to Alampur",
    "category": "temple",
    "angle": "two Sangameswara temples on the Krishna and one dam: the Nandyal temple that drowns every year and "
             "comes back in summer (Dharmaraja and the neem-wood linga told as beliefs), and the early-Chalukyan "
             "Kudavelli temple the ASI excavated (Roman and Byzantine gold coins), took apart in dry-stone courses "
             "and rebuilt at Alampur, 25 km away; the disputed date, and the untested wooden linga",
    "title": "నీళ్ళలో మునిగే సంగమేశ్వరం గుడి?! | Sangameswaram Temple Mystery Telugu",
    "title_b": "రాయి రాయిగా తరలించిన గుడి! | Alampur Sangameswara Temple Story Telugu",
    "search_te": "సంగమేశ్వరం గుడి, నీటిలో మునిగే ఆలయం",
    "thumbnail_text": "నీళ్ళ కింద|గుడి?!",
    "thumbnail_visual": "the carved stone tower of an old South Indian Shiva temple rising alone out of a vast calm "
                        "reservoir at dawn, the rest of the temple visible as a dark shape under the clear green "
                        "water; one clear mystery detail: a lamp glow shining up from the flooded sanctum doorway "
                        "under the water; mist, saturated teal and gold, eerie",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "రాయి రాయిగా|తరలించారు!",
         "visual": "a whole ancient stone temple taken apart, carved blocks hanging from a chain hoist over rows of "
                   "numbered stones, the river flooding in behind"},
        {"text": "వేప చెక్క|లింగం?!",
         "visual": "a dark wooden Shiva linga with visible wood grain half under green water in a flooded stone "
                   "sanctum, one lamp flame above the water"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of an ancient dark stone Shiva linga half under clear green river water, "
                   "wet glistening surface, a marigold garland floating around it, one warm lamp glow from the side, "
                   "whole inside the frame with empty space above and on both sides, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of the carved stone tower of an old South Indian temple rising out of a wide calm "
                 "reservoir among low rocky hills at sunrise, mist on the water, wide angle, calm open sky on the "
                 "right",
        "big": [["SANGAMESWARAM", "yellow"]],
        "label": "నీళ్ళ కింద గుడి?",
        "tag": "NANDYAL | ANDHRA PRADESH",
        "chips": [["7", "RIVERS MEET"], ["25 KM", "TEMPLE MOVED"]],
        "glow": [120, 200, 190],
        "photos": [{"search": "Sangameswara Temple Alampur", "title_has": "Alampur Sangameswara Temple",
                    "caption": "SANGAMESWARA, ALAMPUR"}],
    },
    "description": [
        "నంద్యాల జిల్లా సంగమేశ్వరం గుడి ఏడాదిలో ఎక్కువ రోజులు శ్రీశైలం బ్యాక్‌వాటర్‌లో మునిగే ఉంటుంది, సమ్మర్‌లో "
        "మళ్ళీ బయటపడుతుంది. ధర్మరాజు ప్రతిష్ఠించాడని, లింగం వేప చెక్కదని భక్తుల నమ్మకం. ఈ నమ్మకాలని నమ్మకాలుగానే "
        "చెప్పాం.",
        "అదే కృష్ణ ఒడ్డున ఉన్న కూడవెల్లి సంగమేశ్వర గుడిని, డ్యామ్ నీళ్ళు రాకముందే ఏ ఎస్ ఐ తవ్వింది. రోమన్, "
        "బైజాంటైన్ బంగారు నాణేలు దొరికాయి. తర్వాత గుడిని రాయి రాయిగా విప్పి, ఇరవై ఐదు కిలోమీటర్ల దూరంలోని "
        "అలంపూర్‌లో మళ్ళీ కట్టారు. గుడి వయసు మీద ఇంకా భిన్నాభిప్రాయాలు ఉన్నాయి.",
        "Sangameswaram Temple in Nandyal district, Andhra Pradesh, spends most of the year under the Srisailam "
        "reservoir and comes back in summer; the neem-wood linga and the Pandava story are told as beliefs. Its "
        "twin, the early Chalukyan Kudavelli Sangameswara temple at the Krishna-Tungabhadra confluence, was "
        "excavated by the ASI (Roman and Byzantine gold coins) and moved stone by stone to Alampur, Telangana. "
        "Strongest sources: ASI, Indian Archaeology - A Review 1978-79, 1979-80, 1980-81 and 1982-83; National "
        "Culture Fund (Ministry of Culture), Monuments of Telangana under Hyderabad Circle; Nandyal district, Govt. "
        "of Andhra Pradesh; Coin Hoards of the Roman Empire (Ashmolean, Oxford); Deccan Chronicle (2026).",
    ],
    "tags": ["Sangameswaram temple", "Sangameswaram temple Telugu", "Sangameswara temple Alampur",
             "temple under water", "Srisailam backwater temple", "Srisailam dam", "Alampur temples",
             "Kudavelli Sangameswara", "Nandyal temples", "Andhra Pradesh temples", "Telangana temples",
             "Indian temple mysteries", "Telugu documentary", "Telugu facts", "neem wood linga"],
    "chapters": ["నీళ్ళ కింద గుడి", "ఏడు నదుల సంగమం", "నీళ్ళు వస్తున్నాయి", "రాయి రాయిగా", "అక్కడే నిలిచిన గుడి",
                 "నీళ్ళ కింద ప్రశ్న"],
    "sources": [
        {"title": "ASI, Indian Archaeology 1978-79 - A Review (Kudavelli excavation, pp. 37-39, 76, 118, 143)",
         "url": IAR79},
        {"title": "ASI, Indian Archaeology 1979-80 - A Review (Sangamesvarasvami temple, no. 255)", "url": IAR80},
        {"title": "ASI, Indian Archaeology 1980-81 - A Review (temple shifted to Alampur, no. 242)", "url": IAR81},
        {"title": "ASI, Indian Archaeology 1982-83 - A Review (excavation for reconstruction; Papanasi)",
         "url": IAR83},
        {"title": "National Culture Fund (Ministry of Culture): Monuments of Telangana under Hyderabad Circle",
         "url": NCF},
        {"title": "Nandyal District, Govt. of Andhra Pradesh: Temple Tourism", "url": NANDYAL},
        {"title": "Coin Hoards of the Roman Empire (Ashmolean, Oxford): Two foreign gold coins from Kudavelli",
         "url": CHRE},
        {"title": "Deccan Chronicle (30 Aug 2026): Devotees must wait till March for Sangameswara darshan",
         "url": DC26},
        {"title": "The Federal (18 Jul 2022): When sighting of Sangameshwara temple means drought", "url": FED},
    ],
    "comment": "మీరైతే గుడిని తరలించేవారా, నీళ్ళకే వదిలేసేవారా? కామెంట్‌లో చెప్పండి.",
    "clip_board": "sangameswaram",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("కూడవెల్లి గుడి దగ్గర తవ్వుతుంటే"), "to": at("అలాంటి చోటుని"),
     "title": "గుడి కింద రోమన్ బంగారం! | Roman Gold Under a Telugu Temple"},
    {"from": at("సంగమేశ్వరంలో, ఏడాదిలో"), "to": at("చెక్క నెలల తరబడి"),
     "title": "వేప చెక్క శివలింగం?! | Sangameswaram Neem Linga Telugu"},
    {"from": at("అలంపూర్ సంగమేశ్వర గుడి వయసు"), "to": at("నాలుగు ఆధారాలు"),
     "title": "ఒకే పేజీలో రెండు డేట్లు?! | Alampur Temple Date Mystery Telugu"},
    {"from": at("సంగమేశ్వరం గుడి దర్శనం"), "to": at("ఏది కరెక్ట్"),
     "title": "గుడిని తరలించాలా, వదిలేయాలా? | Two Sangameswara Temples Telugu"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "sangameswaram.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos/footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
