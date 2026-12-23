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
