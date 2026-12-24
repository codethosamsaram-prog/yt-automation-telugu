"""Builds boards/queue/gandikota.json: how did Gandikota fall? The 1652 siege told from an eyewitness's diary.

Queued script (queue writer, 2026-12-24; LOCAL TELUGU PLACES #3 in research/TOPIC_IDEAS.md, category `history` = a
fort). The evening routine releases it as boards/<date>.json (keeps "clip_board": "gandikota").
    python3.13 research/build_gandikota_board.py [queue_order]
    python3.13 -m ytauto.cta boards/queue/gandikota.json      # after every rebuild: the mid-video request

ANGLE: Gandikota (Jammalamadugu mandal, YSR Kadapa district), the fort on the cliff above the Penna gorge. Three
different founding dates in the records (1123 by the Kaifiyat, S.S. 1213 = AD 1291 by the sthala purana, 1589 by
Ferishta, quoted by Tavernier's editor) are told as an open question; the Kaka Maharaju and Harihara-Bukka stories are
told as the sthala purana (legend). The body is the eyewitness account of Jean-Baptiste Tavernier, who reached the
fort in September 1652, eight days after Golconda's general Mir Jumla took it after a three-month siege: one gate,
three walls, two iron guns, European gunners paid to haul four guns up the heights, the gate half battered, the
defenders leaving on honourable terms; 12,000 men digging diamonds for a year for five small bags of dark stones; and
the cannon foundry where six large copper idols of the Gandikota temple could not be melted and not one cannon was
made. After: the granary (a travellers' bungalow by 1915), 1740, the British in 1791, and today's Rs 77.91 crore
"Fort and Gorge" project. Told neutrally: no glory for any conqueror (no Nizam anywhere, no Qutb Shahi praise; the
Mini Charminar is left out), no communal blame beyond what the eyewitness wrote.

PROOF FIRST, every source opened in the writing session (2026-12-24):
- Madras District Gazetteers, Cuddapah, Vol. I (1915; archive.org in.ernet.dli.2015.177162): name = gandi (gorge) +
  kota (fort); the gorge "four miles long", cliffs "some two or three hundred feet high"; the sthala purana (Kaka
  Maharaju, S.S. 1213; Harihara Bukkarayalu, S.S. 1297, the Madhavaswami temple); the Kakatiya identification;
  Gandikota a Vijayanagara district (Pulivendla, Proddatur...) under Udayagiri; Thimma Nayudu (S.S. 1523) in the
  purana; Golconda's Nawab; the State granary "now used as a travellers' bungalow"; 1740; cannon at the cession,
  cannon balls in the Jammalamadugu taluk office; wells and the koneru "Rayalcheruvu" with perennial springs.
- A Manual of the District of Cuddapah (1875; archive.org): Gandi = gorge, Kota = fort; the gorge; "must in olden
  times have been impregnable"; the sasanam of Kapa Maharazu (Agastya's resort, two streams, the fort).
- Tavernier, Travels in India, tr. V. Ball (1889), Vol. I (archive.org travelsinindia01tave): Book I ch. XVIII-XIX,
  Sept 1652: the siege, the road, the gate, the guns, the Raja, the Frank gunners, the pearls, the diamonds and 12,000
  diggers, the gunners' wages, Claude Maille, the foundry and the six copper idols; Ball's notes: elevation 1670 ft,
  "According to Ferishta it was built in 1589", captured by the British under Captain Little in 1791.
- YSR Kadapa district, Govt. of AP (kadapa.ap.gov.in/gandikota): "Grand Canyon of India", ~100 m hill, the Kaifiyat's
  1123, Tavernier's visit, "Timma Nayar", diamonds, Madhavaraya gopura (four storeys, 16.20 m x 10.72 m, fallen
  sikhara, 36-pillar mahamandapa, yali pillars), Jama Masjid by Mir Jumla, the granary (two rows of twelve pillars),
  Raghunatha temple by Pemmasani chiefs (idol now at Mylavaram museum), gorge ~200 m wide, Yogi Vemana (belief),
  British 1791.
- Ministry of Tourism via PIB (static.pib.gov.in, March 2026): "Gandikota- Enriching the Fort and Gorge Experience",
  Rs 77.91 crore, November 2024, ongoing, 49.16% physical progress.
- Deccan Chronicle (7 Dec 2025): Rs 79 crore under SASCI, tent city, boating, ropeway, glass-bottom walkway.
  Deccan Chronicle (27 Nov 2026) + Outlook Traveller: NIMAS MoU, paramotor course 6-31 Jan 2027, 'Gandikota Run-2026'
  on December 27.
- NOT used: Mir Jumla's temple-material and cow stories (gazetteer: "is said", hearsay, and needlessly communal);
  the Gandikota Quartzite's zircon age (Gondwana Research 2015: abstract not readable here); the 1650 date for the
  mosque (it clashes with Tavernier's 1652; the script gives no year for it).
- Not reachable from this session: Wikimedia Commons search and API ("too busy" / rate limit), tourism.gov.in and
  pib.gov.in HTML (403): real-photo shots carry `search` only (no `pick`); enhance.py tops them up at render.
  No real person appears: Tavernier, Mir Jumla, gunners and defenders are roles, seen from behind or far away.
Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 10

# ---------------------------------------------------------------- shared look
GORGE = ("the Penna river gorge at Gandikota, Rayalaseema, Andhra Pradesh: sheer layered red-brown quartzite "
         "cliffs, a wide green river far below, boulders, dry scrub on the rim")
FORT = ("a 17th-century Deccan hill fort on a cliff edge in Andhra Pradesh: massive cut-stone walls, square "
        "bastions, crenellated parapets, the gorge dropping away beside it")
GATE = ("a fortified gateway of a Deccan hill fort: a tall pointed arch in cut granite, heavy wooden doors studded "
        "with iron spikes, three lines of stone walls with a stone-faced ditch in front")
ROAD = ("a narrow road cut into a rock face on a steep hillside in Andhra Pradesh, a sheer precipice on one side "
        "and a river far below")
PLAIN = ("a small flat plateau inside a hill fort in Rayalaseema: rice and millet fields, small springs, stone "
         "step-wells, fort walls on the horizon")
TEMPLE = ("a ruined Vijayanagara-style temple complex inside a fort in Andhra Pradesh: a four-storeyed carved "
          "granite gopuram with a fallen top, pillared mandapas with rearing yali pillars, a stone courtyard")
CAMP = ("a 17th-century Deccan army camp on a plain below a rocky hill: white tents, cavalry horses, banners, "
        "cooking smoke, a river nearby")
SIEGE = ("the rocky heights above a Deccan hill fort in 1652: old bronze cannons on wooden carriages, ropes, "
         "gunpowder barrels, smoke over the fort walls below")
TENT = ("the inside of a large 17th-century Deccan commander's tent: carpets, bolsters, brass lamps, a low "
        "wooden chest, silk hangings")
FOUNDRY = ("a 17th-century cannon foundry inside a hill fort: a brick furnace glowing orange, clay cannon moulds in "
           "a pit, piles of copper, bellows, smoke")
MINE = ("17th-century diamond diggings on a dry riverbed in the Deccan: hundreds of shallow pits, baskets of "
        "gravel, sieves, labourers far away")
GRANARY = ("a long stone granary hall inside a Deccan hill fort: a high vaulted roof, two rows of twelve tall "
           "square pillars, dusty light from small openings")
TODAY = ("the Gandikota gorge viewpoint today: rock ledges above the gorge, a few tourists far away, an old fort "
         "wall, a clear evening sky")
ARCHIVE = ("a dusty archive table: an old leather-bound travel book open at an engraved page, a colonial district "
           "gazetteer, a brass magnifying glass, a candle")

NOBODY = "no people visible"
TRAVELLER = ("a 17th-century French jewel merchant seen from behind (a role, never a portrait): long brown coat, "
             "wide-brimmed hat, riding boots, a small leather case")
GUNNERS = ("17th-century European gunners seen from behind or far away: loose shirts, breeches, sashes, "
           "hauling ropes")
DEFENDERS = ("17th-century Telugu fort soldiers seen from behind or far away: white dhotis tied high, turbans, "
             "spears and shields")
GENERAL = ("a 17th-century Deccan general seen from behind or in silhouette (a role, never a portrait): a white "
           "turban, a long robe, a sash")
LABOUR = "Andhra village labourers far away: dhotis, head cloths, carrying baskets"
PRIESTS = ("elderly Andhra temple priests in white dhotis and angavastrams, sacred threads, seen from behind or far "
           "away")
TOURISTS = "a few Indian tourists far away, seen from behind"

DRY = "hot dry air, a little haze"
MIST = "morning mist rising out of the gorge"
SMOKE = "gunpowder smoke drifting in the air"
INDOOR = "still air inside, dust in the light"

GOLDEN = "low golden-hour sun, long shadows"
DAWN = "soft blue dawn light"
DAY = "clear hard daylight"
FIRE = "orange furnace glow, deep shadows"
LAMP = "warm brass-lamp light, deep shadows"

G_DOC = "warm earth tones, gentle contrast, natural documentary look"
G_WAR = "desaturated amber and grey, gritty, cinematic war documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_ARCH = "slightly faded colour film look, warm and grainy"

AVOID = ("English text, readable signs, Rajasthani or Mughal palaces, European castles, Thai or Chinese temples, "
         "modern vehicles, plastic, cartoon style, gore, blood, dead bodies, a real person's face")

PRE = {
    "gorge": dict(P=NOBODY, S=GORGE, W=MIST, L=DAWN, G=G_DOC),
    "fort": dict(P=NOBODY, S=FORT, W=DRY, L=GOLDEN, G=G_DOC),
    "gate": dict(P=DEFENDERS, S=GATE, W=SMOKE, L=DAY, G=G_WAR),
    "road": dict(P=NOBODY, S=ROAD, W=DRY, L=DAY, G=G_DOC),
    "plain": dict(P=NOBODY, S=PLAIN, W=DRY, L=GOLDEN, G=G_DOC),
    "temple": dict(P=NOBODY, S=TEMPLE, W=DRY, L=GOLDEN, G=G_DOC),
    "camp": dict(P=NOBODY, S=CAMP, W=DRY, L=GOLDEN, G=G_ARCH),
    "siege": dict(P=GUNNERS, S=SIEGE, W=SMOKE, L=DAY, G=G_WAR),
    "tent": dict(P=GENERAL, S=TENT, W=INDOOR, L=LAMP, G=G_MYST),
    "foundry": dict(P=NOBODY, S=FOUNDRY, W=SMOKE, L=FIRE, G=G_MYST),
    "mine": dict(P=LABOUR, S=MINE, W=DRY, L=DAY, G=G_ARCH),
    "granary": dict(P=NOBODY, S=GRANARY, W=INDOOR, L=GOLDEN, G=G_DOC),
    "today": dict(P=TOURISTS, S=TODAY, W=DRY, L=GOLDEN, G=G_DOC),
    "archive": dict(P=NOBODY, S=ARCHIVE, W=INDOOR, L=LAMP, G=G_ARCH),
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


def B(te, ro, ch, shots=None, scene=None, reveal=False, search="Gandikota fort", tag=None, callout="", sub=""):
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

# ---------------------------------------------------------------- sources
GAZ = "https://archive.org/details/in.ernet.dli.2015.177162"
MAN = "https://archive.org/details/manual-of-the-district-of-cuddapah-in-the-presidency-of-madras-1875"
TAV = "https://archive.org/details/travelsinindia01tave"
KDP = "https://kadapa.ap.gov.in/gandikota/"
PIB = "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/mar/doc2026316826801.pdf"
PIB2 = "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/mar/doc202639818101.pdf"
DC25 = ("https://www.deccanchronicle.com/southern-states/andhra-pradesh/"
        "rs-79-crore-tourism-boost-to-transform-gandikota-into-global-attraction-1922330")
DC26 = ("https://www.deccanchronicle.com/southern-states/andhra-pradesh/"
        "gandikota-to-emerge-as-south-indias-adventure-sports-hub-2008665")
OT26 = ("https://www.outlooktraveller.com/News/"
        "gandikota-to-become-an-adventure-sports-hub-paramotor-training-nimas-partnership-and-more")

GANDI, JAMMALA, KADAPA = [78.287, 14.815], [78.3822, 14.8473], [78.8217, 14.4753]
MYLAVARAM, GOLCONDA, MASULI = [78.3328, 14.8554], [78.4011, 17.3834], [81.1348, 16.1817]
MADRAS = [80.2707, 13.0827]

T_FORT = "Gandikota fort"
T_GORGE = "Gandikota gorge Penna river"
T_TEMPLE = "Madhavaraya temple Gandikota"
T_GRAN = "Gandikota granary"

# ================================================================ 0 HOOK
B("పదహారు వందల యాభై రెండు, సెప్టెంబర్. ఒక ఫ్రెంచ్ వజ్రాల వ్యాపారి గండికోట చేరాడు.",
  "Padahaaru vandala yaabhai rendu, September. Oka French vajraala vyaapaari Gandikota cheraadu.", 0, [
    S("fort", "massive stone fort walls on the edge of a sheer red cliff above a river gorge, at dawn",
      "the first sight of the fort from the road, smoke still hanging over the walls",
      "square bastions, a broken gate far away, a horse rider tiny on the road below, mist in the gorge",
      "slow wide push from the gorge rim, 24 mm lens, fort on the right third", label="GANDIKOTA",
      label_te="గండికోట", hero=True, P=TRAVELLER, v=(
          "morning mist drifts slowly through a deep red-rock gorge below a stone hill fort.",
          "thin smoke rises from behind the fort walls; the mist keeps sliding along the river.",
          "the camera settles on the fort's bastions as soft sunlight touches the cliff edge.",
          "slow push in from the gorge rim, steady", "drifting mist, thin rising smoke, the walls never move",
          "wind in the gorge, distant birds"))], tag=["hook", "arrive"], search=T_FORT)
B("ఎనిమిది రోజుల ముందే, మూడు నెలల ముట్టడి తర్వాత ఆ కోట పడిపోయింది.",
  "Enimidhi rojula mundhe, moodu nelala muttadi tharvaatha aa kota padipoyindhi.", 0, [
    S("gate", "a half-battered fort gate with splintered wooden doors and fallen stones", "the silence after the siege",
      "cannon-ball dents in the stone, a broken door hanging, smoke thinning", "low-angle shot, 28 mm lens",
      label="3 MONTHS", label_te="మూడు నెలల ముట్టడి", P=NOBODY)], tag=["hook", "siege"], search=T_FORT)
B("ఇది కథ కాదు. ఆ వ్యాపారి సొంత డైరీలో రాసిన లైన్ ఇది.",
  "Idhi katha kaadhu. Aa vyaapaari sontha dairylo raasina line idhi.", 0,
  scene=DOC("Travels in India, Book I, Chapter XVIII", TAV, "THREE MONTHS' SIEGE",
            ["It was only eight days since the Nawab had taken this town after a three months\u2019 siege, and he "
             "would not have taken it but for the aid of some Frenchmen who had quitted the Dutch service on "
             "account of the treatment which they had received."],
            "It was only eight days since the Nawab had taken this town after a three months\u2019 siege"),
  tag=["hook", "siege"], search=T_FORT)
B("అంత ఎత్తైన కొండ మీదకి, తుపాకులని ఎలా ఎక్కించారు?",
  "Antha etthaina konda meedhaki, thupaakulani elaa ekkinchaaru?", 0, [
    S("siege", "a bronze cannon being dragged up a rocky slope with thick ropes", "the hardest pull of the climb",
      "taut ropes, wooden rollers under the wheels, dust", "low side shot, 35 mm lens")], tag="guns", search=T_FORT)
B("ఇంకా షాకింగ్ విషయం... ఆ ఊరి గుడిలోని ఆరు రాగి విగ్రహాలు అస్సలు కరగలేదట.",
  "Inkaa shocking vishayam... aa oori gudiloni aaru raagi vigrahaalu assalu karagaledhata.", 0, [
    S("foundry", "large copper temple figures standing untouched in the shadows beside a glowing furnace",
      "the furnace roars but the figures stay whole", "sparks, a dark silhouette of the figures, clay moulds",
      "wide shot from the furnace side, 35 mm lens", label="6 IDOLS", label_te="ఆరు విగ్రహాలు")],
  reveal=True, tag=["idols_tease"], search=T_TEMPLE)
B("ఈ కథ ఇప్పుడే ఎందుకు? రెండు వేల ఇరవై ఆరు, డిసెంబర్ ఇరవై ఏడు. ఆ రోజు కోట చుట్టూ ఒక రన్ ప్లాన్ చేశారు.",
  "Ee katha ippude endhuku? Rendu vela iravai aaru, December iravai edu. Aa roju kota chuttoo oka run plan chesaaru.",
  0, scene=DOC("Gandikota To Emerge As South India's Adventure Sports Hub", DC26, "GANDIKOTA RUN",
               ["The department would also organise the 'Gandikota Run-2026' on December 27 to promote the "
                "region's heritage and fitness.",
                "The route would cover the historic fort, Penna river valley and surrounding areas."],
               "The department would also organise the 'Gandikota Run-2026' on December 27 to promote the "
               "region's heritage and fitness.", style="news", outlet="Deccan Chronicle", date="27 Nov 2026"),
  tag="run", search=T_FORT)
B("ఇంకోవైపు, ఈ కోట, లోయ కోసం సెంటర్ డెబ్బై ఏడు కోట్ల ప్రాజెక్ట్ శాంక్షన్ చేసింది.",
  "Inkovaipu, ee kota, loya kosam Centre debbhai edu kotla project sanction chesindhi.", 0, [
    S("today", "an old fort wall on the rim of a red gorge with new stone walking paths being laid",
      "work going on beside the heritage walls", "stacked stone slabs, a wheelbarrow, safety rails",
      "wide shot, 35 mm lens", label="₹77.91 CRORE", label_te="ఫోర్ట్ అండ్ గార్జ్ ప్రాజెక్ట్", P=NOBODY)],
  tag="project", search=T_FORT)
B("కానీ ఆ పాత కోట అసలు కథ, మన రాయలసీమలో కూడా చాలామందికి తెలీదు.",
  "Kaani aa paatha kota asalu katha, mana Raayalaseemalo kuudaa chaalaamandhiki theliidhu.", 0, [
    S("archive", "an old leather-bound travel book open beside a colonial district gazetteer", "the records laid out",
      "a brass magnifying glass, candle wax, yellowed pages", "top-down shot, 35 mm lens")], search=T_FORT)
B("కడప జిల్లా, జమ్మలమడుగు నుంచి పదహారు కిలోమీటర్లు. పెన్నా నది ఒడ్డున ఉంది ఈ కోట.",
  "Kadapa jillaa, Jammalamadugu nunchi padhahaaru kilometerlu. Penna nadhi oddunaa undhi ee kota.", 0,
  scene=MAP([(KADAPA, "KADAPA", 0.3), (JAMMALA, "JAMMALAMADUGU", 1.2), (GANDI, "GANDIKOTA", 2.0)],
            [[78.1, 14.3], [79.0, 15.0]], [(JAMMALA, GANDI, 2.4)]), tag="place", search=T_GORGE)
B("ఇందులో ప్రతీ మాటకి ప్రూఫ్ ఉంది. పాత గెజిటీర్, ఆ వ్యాపారి డైరీ, గవర్నమెంట్ రికార్డులు.",
  "Indhulo prathee maataki proof undhi. Paatha gazetteer, aa vyaapaari dairy, government recordulu.", 0, [
    S("archive", "a colonial district gazetteer, an old travel book and a government file side by side",
      "the three kinds of proof", "red tape, a stamp, a ribbon bookmark", "top-down shot, 35 mm lens")],
  search=T_FORT)
B("కోట ఎవరు కట్టారు, ఎలా పడింది, ఆ విగ్రహాలకి ఏమైంది. మూడూ చూద్దాం.",
  "Kota evaru kattaaru, elaa padindhi, aa vigrahaalaki emaindhi. Mooduu chooddhaam.", 0, [
    F("gandikota", T_FORT, "pan_right")], search=T_FORT)
B("చివరి వరకు ఉండండి. ఆ ఆరు విగ్రహాల ట్విస్ట్, మీరు అస్సలు ఊహించరు.",
  "Chivari varaku undandi. Aa aaru vigrahaala twist, meeru assalu oohinchharu.", 0, [
    S("temple", "a carved granite gopuram with a fallen top against an evening sky", "the temple standing silent",
      "carved deities, pilasters, birds on the ledges", "low-angle shot, 24 mm lens", motion="zoom_out")],
  search=T_TEMPLE)

# ================================================================ 1 GANDI + KOTA
B("ముందు ఆ పేరు చూద్దాం. గండి అంటే లోయ, కోట అంటే కోట.",
  "Mundhu aa peru chooddhaam. Gandi ante loya, kota ante kota.", 1, [
    S("gorge", "a deep red-rock gorge with a fort wall on its rim", "the gorge and the fort in one frame",
      "layered cliffs, a green river, a bastion on the edge", "wide high shot, 24 mm lens", label="GANDI + KOTA",
      label_te="లోయ + కోట")], tag="name", search=T_GORGE)
B("రెండు తెలుగు మాటలు కలిస్తే, గండికోట. పేరులోనే మొత్తం కథ ఉంది.",
  "Rendu Telugu maatalu kalisthe, Gandikota. Perulone motham katha undhi.", 1, [
    S("gorge", "sheer layered cliffs of a gorge seen from the river level", "the walls rising on both sides",
      "rock layers like stacked books, a fisherman's coracle far away", "low wide shot, 20 mm lens"),
    F("gorge river india", T_GORGE)], tag="name", search=T_GORGE)
B("పెన్నా నది ఇక్కడ, కొండల్ని కోసుకుంటూ దారి చేసుకుంది.",
  "Penna nadhi ikkada, kondalni kosukuntuu dhaari chesukundhi.", 1, [
    S("gorge", "a wide river winding through a narrow red-rock gorge", "the river curving round a cliff",
      "ripples, sand bars, boulders, birds over the water", "high aerial-style shot, 24 mm lens", v=(
          "a wide calm river flows slowly through a deep red-rock gorge.",
          "light ripples move on the water; morning mist thins along the cliffs.",
          "the camera glides slowly forward along the same bend of the river.",
          "slow forward glide at the same height", "gentle water flow, thin mist, the cliffs never move",
          "soft water, wind"))], search=T_GORGE)
B("పందొమ్మిది వందల పదిహేను నాటి కడప గెజిటీర్ ఏం రాసిందో చూడండి.",
  "Pandhommidhi vandala padhihenu naati Kadapa gazetteer em raasindho choodandi.", 1,
  scene=DOC("Madras District Gazetteers: Cuddapah, Vol. I (1915)", GAZ, "THE GORGE",
            ["The name is comprised of two Telugu words, gandi, a gorge, and kota, a fort ; and in these lie all "
             "the interest and importance that the place possesses.",
             "The gorge where the Penner has cut its way through sheer rugged cliffs of bedded sandstone some two "
             "or three hundred feet high is four miles long"],
            "is four miles long"), tag=["name", "gorge"], search=T_GORGE)
B("ఆ లోయ పొడవు నాలుగు మైళ్ళు. అంటే దాదాపు ఆరున్నర కిలోమీటర్లు.",
  "Aa loya podavu naalugu mailllu. Ante dhaadhaapu aarunnara kilometerlu.", 1, [
    S("gorge", "a long gorge stretching away into the distance in folds of red rock", "the whole length of the gorge",
      "bend after bend of cliffs, a thin river line", "very wide shot, 35 mm lens", label="4 MILES",
      label_te="నాలుగు మైళ్ళు")], tag="gorge", search=T_GORGE)
B("రెండు వైపులా రెండు, మూడు వందల అడుగుల ఎత్తైన రాతి గోడలు.",
  "Rendu vaipulaa rendu, moodu vandala adugula etthaina raathi godalu.", 1, [
    S("gorge", "a sheer cliff face dropping straight into the river", "looking straight down from the rim",
      "a tiny boat on the water far below, wind-bent bushes", "top-down shot from the edge, 20 mm lens"),
    F("canyon cliff", T_GORGE)], tag="gorge", search=T_GORGE)
B("అంటే ఇరవై, ముప్పై అంతస్తుల బిల్డింగ్ అంత ఎత్తు. కిందకి చూస్తే కళ్లు తిరిగే లోతు.",
  "Ante iravai, muppai anthasthula building antha etthu. Kindhaki choosthe kallu thirige lothu.", 1, [
    S("gorge", "a lone person's legs at the edge of a sheer gorge, the river tiny far below",
      "the dizzy look down", "loose pebbles, a shoe at the very edge", "point-of-view shot, 16 mm lens",
      P="one young Indian man in jeans and sandals, only his feet visible")], tag="gorge", search=T_GORGE)
B("ఆ నది వెడల్పు దాదాపు రెండు వందల మీటర్లు, అని జిల్లా సైట్ రాసింది.",
  "Aa nadhi vedalpu dhaadhaapu rendu vandala meterlu, ani jillaa site raasindhi.", 1, [
    S("gorge", "the gorge seen from directly above at noon, the river filling its floor", "the full width of the gorge",
      "both cliff rims, a sandbank, the fort on one rim", "overhead shot, 24 mm lens"),
    P(T_GORGE)], tag="width", search=T_GORGE)
B("అందుకే ఇప్పుడు దీన్ని, గ్రాండ్ కాన్యన్ ఆఫ్ ఇండియా అని పిలుస్తున్నారు.",
  "Andhuke ippudu dheenni, Grand Canyon of India ani pilusthunnaaru.", 1,
  scene=SPLIT("Grand Canyon Arizona", "GRAND CANYON, USA", T_GORGE, "GANDIKOTA, AP"), tag="canyon",
  search=T_GORGE)
B("ఆ లోయకి దక్షిణ ఒడ్డున, కొండ కొన మీద కోట గోడలు ఉన్నాయి.",
  "Aa loyaki dhakshina oddunaa, konda kona meedha kota godalu unnaayi.", 1, [
    S("fort", "fort walls running along the very edge of the cliff above the gorge", "the walls catching sunset",
      "crenellations, a square bastion, the river below", "long lens from across the gorge, 85 mm"),
    P(T_FORT)], tag="gorge", search=T_FORT)
B("కొండ ఎత్తు దాదాపు వంద మీటర్లు. సముద్ర మట్టానికి పదహారు వందల డెబ్బై అడుగులు.",
  "Konda etthu dhaadhaapu vandha meterlu. Samudhra mattaaniki padhahaaru vandala debbhai adugulu.", 1, [
    S("fort", "a rocky hill crowned by fort walls, seen from the plain", "the hill rising out of the plain",
      "fields at the foot, palm trees, the walls along the top", "wide low shot, 35 mm lens", label="1670 FT")],
  tag="height", search=T_FORT)
B("అంత ఎత్తు మీద శత్రువు ఎక్కి రావడం, మామూలు విషయం కాదు.",
  "Antha etthu meedha shathruvu ekki raavadam, maamuulu vishayam kaadhu.", 1, [
    S("road", "a steep hillside path climbing towards fort walls", "the climb seen from below",
      "loose stones, thorn bushes, the walls high above", "low-angle shot, 28 mm lens")], search=T_FORT)
B("పాత కడప మాన్యువల్ కూడా తేల్చి చెప్పింది, ఒకప్పుడు దీన్ని ఎవరూ గెలవలేరని.",
  "Paatha Kadapa manual kuudaa thelchi cheppindhi, okappudu dheenni evaruu gelavaleranee.", 1, [
    S("archive", "an open 19th-century district manual beside a sketch map of a hill fort", "the old verdict on paper",
      "a pencil, a ruler, a folded map", "top-down shot, 50 mm lens"),
    P(T_FORT, "zoom_out")], tag="impreg", search=T_FORT)
B("కానీ పైకి వెళ్తే ఒక సర్‌ప్రైజ్. కొండ మీద ఒక చిన్న మైదానం.",
  "Kaani paiki velthe oka surprise. Konda meedha oka chinna maidhaanam.", 1, [
    S("plain", "a surprising flat green plateau inside fort walls on a hilltop", "the first view of the plateau",
      "small fields, a stone well, a path", "wide shot, 24 mm lens"),
    F("india village fields", T_FORT)], tag="plain", search=T_FORT)
B("అక్కడ వరి, జొన్న పండించేవాళ్ళు. చిన్న చిన్న ఊటలు నీళ్ళు ఇచ్చేవి.",
  "Akkada vari, jonna pandinchevaallu. Chinna chinna ootalu neellu icchevi.", 1, [
    S("plain", "rice and millet fields watered by a small spring on a hilltop", "water trickling into the fields",
      "a stone channel, green rice, millet heads", "medium shot, 50 mm lens",
      P="a Telugu farmer in a dhoti and head cloth, far away")], tag="plain", search=T_FORT)
B("కోట లోపల రాతి మెట్ల బావులు, రాయల చెరువు అనే కోనేరు కూడా ఉన్నాయి.",
  "Kota lopala raathi metla baavulu, Raayala cheruvu ane koneru kuudaa unnaayi.", 1, [
    S("plain", "a deep stone step-well with revetted walls inside a fort", "green water at the bottom of the steps",
      "worn steps, moss, a copper pot on a ledge", "top-down shot, 24 mm lens"),
    P("Gandikota Rayala Cheruvu")], tag="wells", search=T_FORT)
B("ఆ కోనేరు ఊటలు ఎప్పుడూ ఎండవు, అని గెజిటీర్ రాసింది.",
  "Aa koneru ootalu eppuduu endavu, ani gazetteer raasindhi.", 1, [
    S("plain", "a square stone tank full of clear water under a dry summer sky", "water still there in the heat",
      "cracked dry ground around it, birds drinking", "medium shot, 35 mm lens")], tag="wells", search=T_FORT)
B("అంటే తిండి, నీళ్ళు, రెండూ కోట లోపలే.",
  "Ante thindi, neellu, renduu kota lopale.", 1,
  scene=CHECK("కోట బలం", [("లోతైన లోయ", True, 0.4), ("నీళ్ళు లోపలే", True, 1.2), ("పంటలు లోపలే", True, 2.0)]),
  tag=["plain", "wells"], search=T_FORT)
B("ఇంకో విషయం. ఈ ప్రాంతంలో వజ్రాలు తవ్వేవాళ్ళు అని జిల్లా రికార్డులు ఉన్నాయి.",
  "Inko vishayam. Ee praanthamlo vajraalu thavvevaallu ani jillaa recordulu unnaayi.", 1, [
    S("mine", "rough uncut diamonds in a labourer's palm beside a gravel sieve", "a tiny stone glinting in the gravel",
      "wet gravel, a bamboo sieve, a cotton cloth", "macro close-up, 85 mm lens", label="DIAMONDS",
      label_te="వజ్రాలు")], tag="diam_area", search=T_FORT)
B("ఆ వజ్రాల కథ, దిమ్మతిరిగేలా ఉంటుంది. దాని దగ్గరికి తర్వాత వస్తాం.",
  "Aa vajraala katha, dhimmathirigelaa untundhi. Dhaani dhaggariki tharvaatha vasthaam.", 1, [
    S("mine", "hundreds of shallow pits on a dry riverbed stretching into haze", "the diggings seen from far",
      "baskets, sieves, heaps of gravel", "very wide shot, 35 mm lens")], search=T_GORGE)

# ================================================================ 2 WHO BUILT IT
B("సరే, ఇంత పెద్ద కోటని ఎవరు కట్టారు? ఇక్కడే లెక్క తప్పుతుంది.",
  "Sare, intha peddha kotani evaru kattaaru? Ikkade lekka thapputhundhi.", 2, [
    S("fort", "weathered fort walls of different stone sizes built one over another", "the layers of the wall",
      "older rough blocks below, neat cut stone above", "close-up, 50 mm lens")], search=T_FORT)
B("రికార్డుల్లో ఒకటి కాదు, మూడు వేర్వేరు సంవత్సరాలు ఉన్నాయి.",
  "Recordullo okati kaadhu, moodu vervveru samvathsaraalu unnaayi.", 2, [
    S("archive", "three old documents laid side by side, each with a different wax seal", "the three answers",
      "a palm-leaf bundle, a gazetteer, a printed book", "top-down shot, 35 mm lens", label="3 DATES",
      label_te="మూడు సంవత్సరాలు")], tag="dates", search=T_FORT)
B("మొదటిది, గండికోట కైఫియత్. దాని ప్రకారం కోట పదకొండు వందల ఇరవై మూడు నాటిది.",
  "Modhatidhi, Gandikota Kaifiyat. Dhaani prakaaram kota padakondu vandala iravai moodu naatidhi.", 2,
  scene=DOC("Gandikota, District YSR Kadapa, Govt. of Andhra Pradesh", KDP, "THE KAIFIYAT",
            ["The Gandikota Kaifiyat reveals that the region\u2019s renowned ancient fortress dates back to 1123.",
             "The region gained significance during the rule of the Kakatiyas and their subordinate Kayasthas."],
            "The Gandikota Kaifiyat reveals that the region\u2019s renowned ancient fortress dates back to 1123."),
  tag=["dates", "kaifiyat"], search=T_FORT)
B("రెండోది, అక్కడి స్థల పురాణం. కాక మహారాజు అనే రాజు కథ.",
  "Rendodhi, akkadi sthala puraanam. Kaaka Mahaaraaju ane raaju katha.", 2, [
    S("plain", "a palm-leaf manuscript bundle on a temple step at dawn", "the old story about to be read",
      "a brass lamp, flowers, a cloth wrap", "close-up, 50 mm lens", P=PRIESTS)], tag="kaka", search=T_FORT)
B("కథ ప్రకారం, ఆయన వేటకి వెళ్ళినప్పుడు ఈ కొండని చూశాడు.",
  "Katha prakaaram, aayana vetaki vellinappudu ee kondani choosaadu.", 2, [
    S("gorge", "a royal hunting party on horses at the rim of a gorge, seen from behind", "the king seeing the hill",
      "spears, hunting dogs, banners, morning haze", "wide shot from behind, 35 mm lens",
      P="a medieval Telugu king and his hunters on horseback seen from behind: turbans, silk sashes, spears")],
  tag="kaka", search=T_GORGE)
B("అక్కడి రెండు సెలయేళ్ళు చూసి, ఇది అగస్త్య మహాముని ఉండే చోటు అని విన్నాడట.",
  "Akkadi rendu selayellu choosi, idhi Agasthya Mahaamuni unde chotu ani vinnaadata.", 2, [
    S("gorge", "two small streams falling down a rock face into the gorge", "the two streams side by side",
      "ferns, wet rock, a small sacred stone at the foot", "medium shot, 35 mm lens"),
    F("waterfall rocks india", T_GORGE)], tag="kaka", search=T_GORGE)
B("అక్కడ ఊరు కట్టి, కొండ మీద కోట గోడలు లేపాడు, అని పురాణం.",
  "Akkada ooru katti, konda meedha kota godalu lepaadu, ani puraanam.", 2, [
    S("fort", "masons laying the first big stone blocks of a fort wall on a hilltop", "the first wall going up",
      "wooden scaffolds, ropes, chisels, stone dust", "medium wide shot, 35 mm lens",
      P="medieval Telugu masons in dhotis and head cloths, seen from behind")], tag="kaka", search=T_FORT)
B("ఆ పురాణం ఇచ్చిన సంవత్సరం, శాలివాహన శకం పన్నెండు వందల పదమూడు.",
  "Aa puraanam icchina samvathsaram, Shaalivaahana shakam pannendu vandala padhamoodu.", 2, [
    S("archive", "an old palm-leaf with a line of Telugu numerals under a lamp", "the date on the leaf",
      "faded ink, a frayed edge, a thread through the hole", "macro shot, 85 mm lens")], tag="kaka_date",
  search=T_FORT)
B("అంటే దాదాపు మన లెక్కలో, పన్నెండు వందల తొంభై ఒకటి.",
  "Ante dhaadhaapu mana lekkalo, pannendu vandala thombhai okati.", 2, [
    S("archive", "a modern notebook converting an old era date with a pencil", "the sum on paper",
      "a calculator, a pencil, an old book open", "top-down shot, 50 mm lens", label="AD 1291")], tag="kaka_date",
  search=T_FORT)
B("గెజిటీర్ ఇంకో పాయింట్ చెప్పింది. ఆ కాక మహారాజు, కాకతీయ రాజే కావచ్చు అని.",
  "Gazetteer inko point cheppindhi. Aa Kaaka Mahaaraaju, Kaakatheeya raaje kaavacchu ani.", 2, [
    S("temple", "a Kakatiya-style carved stone gateway arch standing alone in a field", "a Kakatiya echo",
      "carved swans and lotus motifs, grass around it", "wide shot, 35 mm lens", label="KAKATIYA?")],
  tag="kakatiya", search=T_FORT)
B("ఎందుకంటే అప్పట్లో ఈ జిల్లాని కాకతీయులే పాలించారని, కొత్త శాసనాలు చూపించాయి.",
  "Endhukante appatlo ee jillaani Kaakatheeyule paalinchaarani, kottha shaasanaalu choopinchaayi.", 2, [
    S("temple", "an inscribed stone slab with old Telugu letters half buried near a temple", "the inscription in light",
      "lichen, a chalk outline of letters, grass", "close-up, 50 mm lens")], tag="kakatiya", search=T_FORT)
B("మూడోది ఇంకా దూరం. ఫెరిష్తా అనే చరిత్రకారుడి ప్రకారం, కోట కట్టింది పదిహేను వందల ఎనభై తొమ్మిదిలో.",
  "Moododhi inkaa dhooram. Ferishta ane charithrakaarudi prakaaram, kota kattindhi padhihenu vandala enabhai "
  "thommidhilo.", 2, [
    S("archive", "a Persian chronicle manuscript open beside a 19th-century English book", "the third date",
      "Persian script, a footnote marked with a pencil", "top-down shot, 50 mm lens", label="1589")],
  tag="ferishta", search=T_FORT)
B("దాదాపు నాలుగు వందల ఏళ్ళ తేడా. ఏది నిజమో ఇప్పటికీ పక్కా ఆన్సర్ లేదు.",
  "Dhaadhaapu naalugu vandala ella thedaa. Edhi nijamo ippatikee pakkaa answer ledhu.", 2,
  scene=CHECK("గండికోట కట్టిన సంవత్సరం?", [("1123: కైఫియత్", True, 0.4), ("1291: స్థల పురాణం", True, 1.2),
                                         ("1589: ఫెరిష్తా", True, 2.0)]),
  reveal=True, tag=["dates", "kaifiyat", "kaka_date", "ferishta"], search=T_FORT)
B("కానీ ఒక విషయం పక్కా. విజయనగరం కాలంలో గండికోట ఒక జిల్లా కేంద్రం.",
  "Kaani oka vishayam pakkaa. Vijayanagaram kaalamlo Gandikota oka jillaa kendhram.", 2, [
    S("fort", "a busy 16th-century hill-fort town with banners on the walls", "the fort at its height",
      "ox carts, traders, temple flags, a gate open", "wide shot, 35 mm lens",
      P="16th-century Telugu townspeople far away: dhotis, sarees, turbans")], tag="vijay", search=T_FORT)
B("ఇప్పటి పులివెందుల, ప్రొద్దుటూరు తాలూకాలు కూడా ఆ జిల్లాలోనే ఉండేవి.",
  "Ippati Pulivendula, Proddhutooru thaalookaalu kuudaa aa jillaalone undevi.", 2, [
    S("plain", "a wide Rayalaseema plain of fields and villages seen from a fort wall", "the district from the wall",
      "palm trees, a river line, small temples", "very wide shot, 35 mm lens"),
    F("andhra pradesh village", T_FORT)], tag="vijay", search=T_FORT)
B("పురాణంలో ఇంకో కథ. హరిహర బుక్కరాయలు కాశీ నుంచి గంగాజలం తెస్తున్నారట.",
  "Puraanamlo inko katha. Harihara Bukkaraayalu Kaashi nunchi Gangaajalam thesthunnaarata.", 2, [
    S("road", "a royal procession with an elephant on a dusty road carrying sealed water pots",
      "the procession moving slowly", "copper pots on carts, umbrellas, a decorated elephant",
      "wide shot from behind, 35 mm lens",
      P="a 14th-century Telugu royal procession seen from behind: attendants in dhotis, umbrellas")],
  tag="harihara", search=T_TEMPLE)
B("దారిలో ఇసుకలో నాలుగు దేవుళ్ళ విగ్రహాలు దొరికాయట.",
  "Dhaarilo isukalo naalugu dhevulla vigrahaalu dhorikaayata.", 2, [
    S("plain", "four small stone deity figures half buried in river sand", "the sand being brushed away",
      "a hand brushing sand, flowers placed beside them", "close-up, 50 mm lens")], tag="harihara",
  search=T_TEMPLE)
B("గండికోటలో వేటాడుతుంటే, మాధవస్వామి కనిపించి గుడి కట్టమన్నాడని కథ.",
  "Gandikotalo vetaadutunte, Maadhavaswaami kanipinchi gudi kattamannaadani katha.", 2, [
    S("temple", "a soft glow inside an empty stone shrine on a hilltop at dusk", "the vision in the story",
      "a single lamp, mist, a carved doorway", "medium shot, 35 mm lens")], tag="harihara", search=T_TEMPLE)
B("అదే గండికోట మాధవరాయ గుడి. దాని గోపురం ఇప్పటికీ నిలబడి ఉంది.",
  "Adhe Gandikota Maadhavaraaya gudi. Dhaani gopuram ippatikee nilabadi undhi.", 2, [
    S("temple", "a tall four-storeyed granite gopuram with its top missing, inside fort walls",
      "the gopuram in late sun", "carved deities, pilasters, birds", "low-angle shot, 24 mm lens", v=(
          "late sunlight slides slowly across a tall carved granite temple tower.",
          "a few birds circle the tower; long shadows of the carvings shift slightly.",
          "the camera tilts up slowly to the broken top of the tower.",
          "slow tilt up, steady", "moving shadows and birds, the stone never moves", "birds, soft wind"),
      frm="still"),
    P(T_TEMPLE)], tag="madhava", search=T_TEMPLE)
B("నాలుగు అంతస్తుల గోపురం. కింద వెడల్పు పదహారు మీటర్లకి పైనే.",
  "Naalugu anthasthula gopuram. Kindha vedalpu padhahaaru meterlaki paine.", 2,
  scene=DOC("Gandikota, District YSR Kadapa, Govt. of Andhra Pradesh", KDP, "THE GOPURA",
            ["The Madhavaraya Temple is distinguished by its four-storeyed entrance tower \u2014 the gopura.",
             "The gopura measures 16.20 m X 10.72 m at its base."],
            "The gopura measures 16.20 m X 10.72 m at its base."), tag="madhava", search=T_TEMPLE)
B("పైన శిఖరం మాత్రం కూలిపోయింది. మిగతా గోపురం నిండా దేవతల శిల్పాలు.",
  "Paina shikharam maathram koolipoyindhi. Migathaa gopuram nindaa dhevathala shilpaalu.", 2, [
    S("temple", "carved deity figures and pilasters on a granite gopuram wall", "the carvings close up",
      "worn faces of stone deities, lichen, small plants", "close-up, 85 mm lens"),
    P(T_TEMPLE, "zoom_out")], tag="madhava", search=T_TEMPLE)
B("లోపల మహా మండపంలో ముప్పై ఆరు స్తంభాలు. లోపలి స్తంభాలు, యాళి రూపంలో.",
  "Lopala mahaa mandapamlo muppai aaru sthambhaalu. Lopali sthambhaalu, yaali roopamlo.", 2, [
    S("temple", "a pillared hall whose inner pillars are carved as rearing mythical yali beasts", "light between pillars",
      "yali heads with curled trunks, riders, bracket capitals", "medium wide shot, 24 mm lens", label="36 PILLARS",
      label_te="ముప్పై ఆరు స్తంభాలు")], tag="madhava", search=T_TEMPLE)
B("పక్కనే రఘునాథ స్వామి గుడి. దాన్ని పెమ్మసాని నాయకులు కట్టారు.",
  "Pakkane Raghunaatha Swaami gudi. Dhaanni Pemmasaani Naayakulu kattaaru.", 2, [
    S("temple", "a low temple on high ground with a pillared courtyard, no tall tower, the gorge behind it",
      "the temple at the gorge's edge", "a prakara wall, a carved doorway, dry grass", "wide shot, 28 mm lens"),
    P("Raghunatha temple Gandikota")], tag="raghu", search=T_TEMPLE)
B("ఆ గుడి విగ్రహం మాత్రం ఇప్పుడు అక్కడ లేదు. దగ్గర్లోని మైలవరం మ్యూజియంలో ఉంది.",
  "Aa gudi vigraham maathram ippudu akkada ledhu. Dhaggarloni Mylavaram museumlo undhi.", 2, [
    S("archive", "an empty stone pedestal in a dim shrine, a museum gallery glimpsed in an inset frame",
      "the place where the idol stood", "a ring of old oil stains, a cobweb", "medium shot, 50 mm lens")],
  tag="raghu", search=T_TEMPLE)
B("తెలుగు కవి యోగి వేమన కూడా, ఈ ప్రాంతంలోనే ఉండేవాడని నమ్మకం.",
  "Telugu kavi Yogi Vemana kuudaa, ee praanthamlone undevaadani nammakam.", 2, [
    S("plain", "a wandering poet's staff and cloth bag resting against a rock above a valley",
      "a quiet evening on the hill", "palm-leaf books in the bag, a water gourd", "medium shot, 50 mm lens")],
  tag="vemana", search=T_FORT)
B("కోట, గుళ్ళు, మైదానం, అన్నీ సెట్. కానీ పదహారు వందల యాభై రెండులో, కథ అడ్డం తిరిగింది.",
  "Kota, gullu, maidhaanam, annee set. Kaani padahaaru vandala yaabhai rendulo, katha addam thirigindhi.", 2, [
    S("camp", "an army camp spreading across the plain below the fort hill", "the army arriving at dusk",
      "rows of tents, horses, cooking fires", "very wide high shot, 35 mm lens")], tag="siege", search=T_FORT)

# ================================================================ 3 THE SIEGE
B("గోల్కొండ సైన్యానికి అప్పుడు ఒకే మనిషి బాస్. పేరు మీర్ జుమ్లా.",
  "Golkonda sainyaaniki appudu oke manishi boss. Peru Meer Jumla.", 3, [
    S("tent", "a commander seen from behind studying a map spread on a low table in a tent",
      "the general bent over the map", "brass weights on the map corners, a sword on a stand",
      "over-the-shoulder shot, 35 mm lens")], tag="mirjumla", search=T_FORT)
B("ఆయన సైన్యాధిపతి, అదే టైమ్‌లో ప్రధాన మంత్రి కూడా, అని ఆ వ్యాపారి రాశాడు.",
  "Aayana sainyaadhipathi, adhe time lo pradhaana manthri kuudaa, ani aa vyaapaari raashaadu.", 3, [
    S("tent", "a turbaned general in silhouette against a lamp-lit tent wall", "the general's shadow on the cloth",
      "a seal ring, a stack of letters", "silhouette shot, 50 mm lens")], tag="mirjumla", search=T_FORT)
B("ఆ వ్యాపారి పేరు టావెర్నియర్. మచిలీపట్నంలో దిగి, మద్రాస్ మీదుగా గండికోటకి వచ్చాడు.",
  "Aa vyaapaari peru Tavernier. Machilipatnamlo dhigi, Madras meedhugaa Gandikotaki vacchaadu.", 3,
  scene=MAP([(MASULI, "MACHILIPATNAM", 0.3), (MADRAS, "MADRAS", 1.2), (GANDI, "GANDIKOTA", 2.2),
             (GOLCONDA, "GOLCONDA", 2.8)], [[77.6, 12.6], [81.6, 17.7]],
            [(MASULI, MADRAS, 0.8), (MADRAS, GANDI, 1.8)]), tag="route", search=T_FORT)
B("ఎందుకు? గోల్కొండ రాజుకి ముత్యాలు అమ్మాలి. కానీ మీర్ జుమ్లా చూడకుండా, రాజు ఖరీదైనది ఏదీ కొనడు.",
  "Endhuku? Golkonda raajuki muthyaalu ammaali. Kaani Meer Jumla choodakundaa, raaju khareedhainadhi edhee "
  "konadu.", 3, [
    S("tent", "large pear-shaped pearls on a velvet cloth in a merchant's open case", "the pearls catching lamp light",
      "a small brass scale, a folded letter", "macro shot, 85 mm lens", P=NOBODY)], tag="why_go", search=T_FORT)
B("ఆయన అప్పుడు గండికోట ముట్టడిలో ఉన్నాడు. అందుకే నేరుగా అక్కడికే బయలుదేరాడు.",
  "Aayana appudu Gandikota muttadilo unnaadu. Andhuke neragaa akkadike bayaludheraadu.", 3, [
    S("road", "a merchant on horseback with an ox cart on a dusty road along a river valley",
      "the journey towards the hills", "luggage chests, a servant leading oxen", "wide shot from behind, 35 mm lens",
      P=TRAVELLER)], tag="why_go", search=T_GORGE)
B("ఇప్పుడు ఆ ముట్టడి ఎలా జరిగిందో, ఆయన రాతల నుంచే చూద్దాం.",
  "Ippudu aa muttadi elaa jarigindho, aayana raathala nunche chooddhaam.", 3, [
    S("archive", "an engraved page of an old travel book showing a hill fort", "the chapter title on the page",
      "a ribbon bookmark, foxing on the paper", "close-up, 50 mm lens")], search=T_FORT)
B("గండికోటకి వెళ్ళే దారి ఒక్కటే. వెడల్పు ఇరవై, ఇరవై ఐదు అడుగులు.",
  "Gandikotaki velle dhaari okkate. Vedalpu iravai, iravai aidhu adugulu.", 3, [
    S("road", "a narrow road cut into a rock wall climbing to a fort", "the only way up",
      "chisel marks on the rock, a low parapet, dust", "long lens down the road, 85 mm"),
    F("mountain road india", T_FORT)], tag="road", search=T_FORT)
B("కొన్ని చోట్ల అయితే ఏడెనిమిది అడుగులే. అంటే ఒక కారు అతి కష్టం మీద పట్టేంత.",
  "Konni chotla aithe edenimidhi adugule. Ante oka kaaru athi kashtam meedha pattentha.", 3, [
    S("road", "the narrowest stretch of a rock-cut road with a sheer drop beside it", "the road pinching thin",
      "a rock wall on one side, empty air on the other", "low-angle shot, 24 mm lens", label="7-8 FEET",
      label_te="ఏడెనిమిది అడుగులు")], tag="road", search=T_FORT)
B("దారికి కుడి పక్కన లోతైన లోయ. కింద ఒక పెద్ద నది.",
  "Dhaariki kudi pakkana lothaina loya. Kindha oka peddha nadhi.", 3, [
    S("road", "a sheer precipice beside a rock-cut road, a wide river at its base", "the drop beside the road",
      "loose stones at the edge, the river glinting far below", "high side shot, 24 mm lens", v=(
          "dust drifts slowly off the edge of a narrow road cut into a cliff.",
          "far below, the river glints and moves gently; the dust keeps falling.",
          "the camera leans slowly over the edge to look down at the river.",
          "slow tilt down over the edge", "falling dust, river shimmer, the rock never moves",
          "wind, faint river sound"))], tag="road", search=T_GORGE)
B("కోటలోకి వెళ్ళడానికి ఒకే ఒక్క గేటు. అది కూడా మైదానం వైపు మాత్రమే.",
  "Kotaloki velladaaniki oke okka gate. Adhi kuudaa maidhaanam vaipu maathrame.", 3, [
    S("gate", "a single fortified gateway facing an open plateau", "the gate seen across the open ground",
      "iron-studded doors shut, guards on the walls", "wide shot, 35 mm lens")], tag="gate", search=T_FORT)
B("ఆ వైపు మూడు బలమైన రాతి గోడలు. వాటి కింద రాతి కందకాలు.",
  "Aa vaipu moodu balamaina raathi godalu. Vaati kindha raathi kandhakaalu.", 3, [
    S("gate", "three lines of cut-stone walls one behind another, a stone-faced ditch at each base",
      "the layered defence", "deep ditches, narrow bridges, bastions", "high wide shot, 28 mm lens", P=NOBODY),
    P(T_FORT)], tag="gate", search=T_FORT)
B("లోపలి వాళ్ళు కాపలా కాయాల్సింది, నాలుగైదు వందల అంగల జాగా మాత్రమే.",
  "Lopali vaallu kaapalaa kaayaalsindhi, naalugaidhu vandala angala jaagaa maathrame.", 3,
  scene=CHECK("ముట్టడిలో కోట", [("ఒకే దారి", True, 0.4), ("ఒకే గేటు", True, 1.1), ("మూడు గోడలు", True, 1.8)]),
  tag=["gate", "paces"], search=T_FORT)
B("వాళ్ళ దగ్గర ఉన్నవి రెండే రెండు ఇనుప తుపాకులు. ఒకటి గేటు మీద.",
  "Vaalla dhaggara unnavi rende rendu inupa thupaakulu. Okati gate meedha.", 3,
  scene=DOC("Travels in India, Book I, Chapter XVIII", TAV, "ONLY TWO GUNS",
            ["They had only two iron guns \u2014 one being a 12-pounder, the other 7 to 8 ; the first was placed "
             "on the gate, and the other on the point of a kind of bastion."],
            "They had only two iron guns"), tag="twoguns", search=T_FORT)
B("అయినా సరే, మూడు నెలల పాటు ఆ సైన్యానికి చుక్కలు చూపించారు.",
  "Ainaa sare, moodu nelala paatu aa sainyaaniki chukkalu choopinchaaru.", 3, [
    S("gate", "defenders on a fort wall behind a parapet, watching an army camp far below",
      "the defenders holding the wall", "spears, round shields, a drum", "over-the-shoulder shot, 35 mm lens")],
  tag="siege", search=T_FORT)
B("లోపలి సైనికులు పదే పదే బయటికి దూకి దాడి చేసేవాళ్ళు. బయటి సైన్యం చాలా మందిని పోగొట్టుకుంది.",
  "Lopali sainikulu padhe padhe bayatiki dhooki dhaadi chesevaallu. Bayati sainyam chaalaa mandhini "
  "pogottukundhi.", 3, [
    S("gate", "fort soldiers rushing out of a side gate at dusk, dust rising", "the sortie bursting out",
      "spears lowered, torches, the gate half open", "wide shot from the wall, 35 mm lens")], tag="sorties",
  search=T_FORT)
B("లోపల ఉన్న రాజు గురించి, టావెర్నియర్ ఒక మాట రాశాడు.",
  "Lopala unna raaju gurinchi, Tavernier oka maata raashaadu.", 3, [
    S("gate", "a fort commander seen from behind on a bastion, looking down at the enemy camp",
      "the commander alone on the wall", "a sword at the hip, a banner flapping", "from behind, 50 mm lens",
      P="a 17th-century Telugu fort commander seen from behind: a white turban, a sword, a red sash")],
  tag="raja", search=T_FORT)
B("అప్పటి కమాండర్లలో, అత్యంత ధైర్యవంతుల్లో ఒకడు, అని.",
  "Appati commanderlalo, athyantha dhairyavanthullo okadu, ani.", 3, [
    S("gate", "the commander's silhouette against a smoky sky on top of the gate", "standing firm under fire",
      "smoke, a torn banner", "low-angle silhouette, 35 mm lens",
      P="a 17th-century Telugu fort commander in silhouette: turban, sword")], tag="raja", search=T_FORT)
B("కానీ ఆ రాజు పేరు ఆయన రాయలేదు. జిల్లా సైట్ మాత్రం, తిమ్మ నాయర్ అని రాసింది.",
  "Kaani aa raaju peru aayana raayaledhu. Jillaa site maathram, Thimma Naayar ani raasindhi.", 3,
  scene=DOC("Gandikota, District YSR Kadapa, Govt. of Andhra Pradesh", KDP, "TIMMA NAYAR",
            ["Tavernier, a gem merchant, travelled to Gandikota to seek Mir Jumla\u2019s endorsement for the pearls "
             "he intended to sell to the Sultan of Golconda, with Mir Jumla, then the wazir of the Sultan, having "
             "recently conquered Gandikota from Timma Nayar."],
            "having recently conquered Gandikota from Timma Nayar."), tag="timma", search=T_FORT)
B("మీర్ జుమ్లా అప్పుడు ఏం చేశాడు? ఇక్కడే అసలు ట్విస్ట్.",
  "Meer Jumla appudu em chesaadu? Ikkade asalu twist.", 3, [
    S("tent", "a general seen from behind pointing up at the heights above a fort", "the idea taking shape",
      "a map, a sword, gunners waiting", "from behind, 35 mm lens")], tag="franks", search=T_FORT)
B("తన దగ్గర పనిచేసే యూరోపియన్ గన్నర్లని పిలిపించాడు. ఫ్రెంచ్, ఇంగ్లీష్, డచ్, ఇటాలియన్.",
  "Thana dhaggara panichese European gunnerlani pilipinchaadu. French, English, Dutch, Italian.", 3, [
    S("siege", "a group of European gunners in 17th-century clothes gathered in an Indian army camp",
      "the gunners called together", "powder flasks, ramrods, wide hats", "wide shot from behind, 35 mm lens",
      label="FRANK GUNNERS", label_te="యూరోపియన్ గన్నర్లు")], tag="franks", search=T_FORT)
B("తుపాకుల్ని ఆ కొండ పైకి ఎక్కిస్తే, నాలుగు నెలల జీతం ఎక్స్‌ట్రా అని ఆఫర్.",
  "Thupaakulni aa konda paiki ekkisthe, naalugu nelala jeetham extra ani offer.", 3, [
    S("tent", "silver coins poured from a cloth bag onto a low table", "the offer on the table",
      "coins spilling, a ledger, a brass lamp", "close-up, 50 mm lens", label="+4 MONTHS PAY", P=NOBODY)],
  tag="franks", search=T_FORT)
B("వాళ్ళు చేసి చూపించారు. నాలుగు తుపాకులు కొండ పైకి ఎక్కాయి.",
  "Vaallu chesi choopinchaaru. Naalugu thupaakulu konda paiki ekkaayi.", 3, [
    S("siege", "four bronze cannons in position on a rocky height above a fort", "the guns finally in place",
      "ropes coiled, powder barrels, the fort below", "wide high shot, 28 mm lens", hero=True, v=(
          "gunners lean on thick ropes beside bronze cannons on a rocky height.",
          "the ropes tighten and a cannon on its wooden carriage creeps one step forward.",
          "dust drifts past as the gunners hold the cannon in place on the ledge.",
          "slow sideways track, steady", "taut ropes, slow drifting dust, small careful movement",
          "creaking ropes, grunts, wind"))], tag="fourguns", search=T_FORT)
B("మొదటి దెబ్బలకే, గేటు మీద ఉన్న తుపాకీ పనికిరాకుండా పోయింది.",
  "Modhati dhebbalake, gate meedha unna thupaakee panikiraakundaa poyindhi.", 3, [
    S("siege", "a cannon firing from a height towards a fort gate, a plume of smoke", "the shot that hits the gate gun",
      "smoke rings, sparks, stone chips flying", "long lens, 135 mm")], tag="fourguns", search=T_FORT)
B("గేటు సగం బద్దలైంది. అప్పుడు లోపలి వాళ్ళు లొంగిపోయారు.",
  "Gate sagam baddhalaindhi. Appudu lopali vaallu longipoyaaru.", 3,
  scene=CHECK("గండికోట ముట్టడి", [("నాలుగు తుపాకులు పైకి", True, 0.4), ("గేటు తుపాకీ", False, 1.2),
                                  ("సగం గేటు", False, 2.0)]),
  reveal=True, tag=["fourguns", "fall"], search=T_FORT)
B("కానీ గౌరవంగా, షరతులతోనే కోట ఖాళీ చేశారు అని రాశాడు.",
  "Kaani gouravamgaa, sharathulathone kota khaalee chesaaru ani raashaadu.", 3, [
    S("gate", "defenders walking out of a damaged gate in a calm line, carrying their shields", "leaving with honour",
      "a broken door, dust settling, soldiers watching from the side", "wide shot from behind, 35 mm lens")],
  tag="fall", search=T_FORT)
B("ఎవరూ గెలవలేని కోట అనుకున్నదాన్ని, చివరికి కొండ ఎక్కిన తుపాకులు గెలిచాయి.",
  "Evaruu gelavaleni kota anukunnadhaanni, chivariki konda ekkina thupaakulu gelichaayi.", 3, [
    S("fort", "a silent fort on a cliff at sunset with smoke thinning above it", "the end of the siege",
      "broken parapets, a lone bird", "wide shot, 35 mm lens", motion="zoom_out"),
    P(T_FORT)], tag=["fall", "impreg"], search=T_FORT)

# ================================================================ 4 THE DIARY
B("ఇప్పుడు టావెర్నియర్ డైరీలో, ఇంకా దిమ్మతిరిగే పేజీలు ఉన్నాయి.",
  "Ippudu Tavernier dairylo, inkaa dhimmathirige pejeelu unnaayi.", 4, [
    S("archive", "pages of an old travel book being turned under candle light", "a page turning",
      "engravings, a ribbon, wax drips", "close-up, 50 mm lens")], search=T_FORT)
B("సెప్టెంబర్ మూడున, కొండ మీద మీర్ జుమ్లా గుడారానికి వెళ్ళాడు.",
  "September moodunaa, konda meedha Meer Jumla gudaaraaniki vellaadu.", 4, [
    S("camp", "a large commander's tent pitched on the summit near a rock-cut road", "the tent on the summit",
      "guards at the entrance, banners, horses tied", "wide shot, 35 mm lens", P=TRAVELLER)], tag="tent3",
  search=T_FORT)
B("నాలుగున ముత్యాలు చూపించాడు. అన్నిటికంటే చిన్నది కూడా, ఇరవై నాలుగు క్యారెట్లకి పైనే.",
  "Naalugunaa muthyaalu choopinchaadu. Annitikante chinnadhi kuudaa, iravai naalugu caratlaki paine.", 4, [
    S("tent", "a merchant's hands opening a case of large pear-shaped pearls before a seated host",
      "the pearls revealed", "velvet lining, lamp light on the pearls", "close-up, 50 mm lens", P=TRAVELLER)],
  tag="pearls", search=T_FORT)
B("ధర విన్నాక, ఆలోచిస్తా అని తిరిగి ఇచ్చేశాడు.",
  "Dhara vinnaaka, aalochisthaa ani thirigi icchesaadu.", 4,
  scene=CHECK("ముత్యాల డీల్", [("ముత్యాలు చూపించాడు", True, 0.4), ("ధర చెప్పాడు", True, 1.0),
                               ("కొన్నాడా?", False, 1.8)]), tag="pearls", search=T_FORT)
B("సెప్టెంబర్ పదిన పిలుపు వచ్చింది. గుడారంలోకి ఐదు చిన్న సంచులు తెచ్చారు.",
  "September padhinaa pilupu vacchindhi. Gudaaramloki aidhu chinna sanchulu thecchaaru.", 4, [
    S("tent", "five small cloth bags set down on a carpet in a lamp-lit tent", "the bags placed in a row",
      "drawstrings, a brass tray, a guard's hand", "top-down shot, 35 mm lens", label="5 BAGS",
      label_te="ఐదు సంచులు")], tag="bags", search=T_FORT)
B("ప్రతీ సంచి నిండా వజ్రాలు. ఒక్కో సంచిలో, గుప్పెడంత.",
  "Prathee sanchi nindaa vajraalu. Okko sanchilo, guppedantha.", 4, [
    S("tent", "a small cloth bag of rough diamonds poured into an open palm", "the stones spilling out",
      "dozens of tiny dark stones, a carpet below", "macro shot, 85 mm lens", v=(
          "a handful of small rough diamonds rests in an open palm under lamp light.",
          "the fingers tilt slightly and a few stones slide and catch the light.",
          "the lamp flame flickers; the stones glint softly in the palm.",
          "static close-up, very slow push", "small sliding stones, flickering light", "soft clink of stones"),
      frm="still", P="a man's hand only, a gold ring, a white sleeve")], tag="bags", search=T_FORT)
B("కానీ అవి చాలా చిన్నవి. ఎక్కువ శాతం ఒక క్యారెట్, లేదా అర క్యారెట్.",
  "Kaani avi chaalaa chinnavi. Ekkuva shaatham oka carat, ledhaa ara carat.", 4, [
    S("tent", "tiny dark rough diamonds beside a brass jeweller's scale", "one stone on the scale pan",
      "small weights, tweezers, a magnifying lens", "macro shot, 100 mm lens")], tag="bags", search=T_FORT)
B("రంగు కూడా నల్లగా, మసకగా. యూరప్‌లో ఇలాంటి వాటికి విలువ ఉండదని చెప్పారు.",
  "Rangu kuudaa nallagaa, masakagaa. Europe lo ilaanti vaatiki viluva undadhani cheppaaru.", 4, [
    S("tent", "a dark brownish rough diamond held up to a lamp, no sparkle", "the stone held to the light",
      "tweezers, a lamp flame, a disappointed hand gesture", "macro shot, 100 mm lens")], tag="dark",
  search=T_FORT)
B("అప్పుడు ఆ సంచుల వెనక కథ బయటికి వచ్చింది.",
  "Appudu aa sanchula venaka katha bayatiki vacchindhi.", 4, [
    S("mine", "a dry riverbed full of shallow diggings seen from a low hill", "the source of the stones",
      "endless pits, gravel heaps, haze", "very wide shot, 35 mm lens")], search=T_GORGE)
B("ఇక్కడ వజ్రాల గనులు ఉన్నాయని విని, మీర్ జుమ్లా పన్నెండు వేల మందిని తవ్వకానికి పంపాడు.",
  "Ikkada vajraala ganulu unnaayani vini, Meer Jumla pannendu vela mandhini thavvakaaniki pampaadu.", 4, [
    S("mine", "thousands of labourers digging and sieving across a vast dry riverbed", "the huge dig at work",
      "baskets passed hand to hand, water pots, dust", "high wide shot, 24 mm lens", label="12,000 MEN",
      label_te="పన్నెండు వేల మంది")], tag="diggers", search=T_GORGE)
B("ఒక ఏడాది పాటు తవ్వారు. దొరికింది మాత్రం ఆ ఐదు సంచులే!",
  "Oka edaadhi paatu thavvaaru. Dhorikindhi maathram aa aidhu sanchule!", 4, [
    S("mine", "a single small cloth bag set on a rock in front of a huge empty dig", "the whole year in one bag",
      "abandoned baskets, dry pits, evening light", "low shot, 35 mm lens")], reveal=True, tag="diggers",
  search=T_GORGE)
B("అంటే ఒక చిన్న టౌన్ జనాభా అంతా, ఏడాదంతా తవ్వినా దాదాపు ఉత్త చేతులే.",
  "Ante oka chinna town janaabhaa anthaa, edaadhanthaa thavvinaa dhaadhaapu uttha chethule.", 4,
  scene=DOC("Travels in India, Book I, Chapter XVIII", TAV, "12,000 MEN, ONE YEAR",
            ["When he first began to contemplate the conquest of this Kingdom for the King of Golconda, he was "
             "told that it had diamond mines, and he sent 12,000 men to work them, who in the space of a year only "
             "found those which he had in the five bags."],
            "he sent 12,000 men to work them, who in the space of a year only found those which he had in the "
            "five bags."), tag="diggers", search=T_GORGE, callout="12,000", sub="MEN, ONE YEAR, 5 BAGS")
B("దాంతో తవ్వకం ఆపేసి, వాళ్ళందరినీ మళ్ళీ వ్యవసాయానికి పంపేశాడు.",
  "Dhaantho thavvakam aapesi, vaallandharinee malli vyavasaayaaniki pampesaadu.", 4, [
    S("plain", "labourers walking away from a dig towards green fields, carrying their baskets",
      "going back to the farms", "ploughs waiting, bullocks, a village", "wide shot from behind, 35 mm lens",
      P=LABOUR)], tag="tillage", search=T_FORT)
B("ఇంకో సీన్. సెప్టెంబర్ పదకొండున, గన్నర్లందరూ గుడారం ముందు గొడవకి దిగారు.",
  "Inko scene. September padhakondunaa, gunnerlandharuu gudaaram mundhu godavaki dhigaaru.", 4, [
    S("camp", "European gunners crowding in front of a commander's tent, arms raised", "the shouting crowd",
      "hats waved, guards blocking the entrance", "wide shot, 35 mm lens", P=GUNNERS)], tag="wages",
  search=T_FORT)
B("ప్రామిస్ చేసిన నాలుగు నెలల జీతం ఇవ్వలేదు, ఇవ్వకపోతే వేరే చోటికి వెళ్తాం అన్నారు.",
  "Promise chesina naalugu nelala jeetham ivvaledhu, ivvakapothe vere chotiki velthaam annaaru.", 4, [
    S("camp", "a gunner seen from behind holding up four fingers before guards", "the demand",
      "an empty purse, the tent door", "over-the-shoulder shot, 50 mm lens", P=GUNNERS)], tag="wages",
  search=T_FORT)
B("చివరికి మూడు నెలల జీతం ఇచ్చారు. నాలుగోది నెలాఖరుకి అని మాట.",
  "Chivariki moodu nelala jeetham icchaaru. Naalugodhi nelaakharuki ani maata.", 4, [
    S("tent", "three small stacks of silver coins counted out on a ledger", "the pay counted",
      "a fourth empty space on the cloth, a quill", "top-down shot, 50 mm lens", P=NOBODY)], tag="wages",
  search=T_FORT)
B("ఇప్పుడు ఈ కథలో అసలు షాకింగ్ పార్ట్. క్లాడ్ మెయీ అనే ఒక ఫ్రెంచ్ మనిషి.",
  "Ippudu ee kathalo asalu shocking part. Claude Maillé ane oka French manishi.", 4, [
    S("foundry", "a European craftsman seen from behind standing before a cold brick furnace", "the man and his furnace",
      "a leather apron, tongs, clay moulds", "from behind, 35 mm lens",
      P="a 17th-century French craftsman seen from behind: leather apron, rolled sleeves")], tag="maille",
  search=T_FORT)
B("బటేవియాలో డచ్ గవర్నర్ దగ్గర, తోటమాలిగా పనిచేసినవాడు.",
  "Bataviaalo Dutch governor dhaggara, thotamaaligaa panichesinavaadu.", 4, [
    S("plain", "a 17th-century colonial garden with grottoes and a stone fountain", "a gardener at work far away",
      "trimmed hedges, a fountain, tropical trees", "wide shot, 35 mm lens",
      P="a European gardener far away, seen from behind")], tag="maille", search=T_FORT)
B("తర్వాత సర్జన్ అని చెప్పుకున్నాడు. ఆ తర్వాత, తుపాకులు పోత పోస్తానన్నాడు.",
  "Tharvaatha surgeon ani cheppukunnaadu. Aa tharvaatha, thupaakulu potha posthaanannaadu.", 4,
  scene=CHECK("క్లాడ్ మెయీ రెజ్యూమ్", [("తోటమాలి", True, 0.4), ("సర్జన్", True, 1.1), ("ఫిరంగుల పోత?", False, 1.9)]),
  tag="maille", search=T_FORT)
B("కోట లోపలికి ఫిరంగులు మోయడం కష్టం. అందుకే లోపలే పోత పోయమన్నాడు మీర్ జుమ్లా.",
  "Kota lopaliki firangulu moyadam kashtam. Andhuke lopale potha poyamannaadu Meer Jumla.", 4, [
    S("foundry", "a cannon foundry being set up inside fort walls", "the furnace being built",
      "bricks, clay, a pit for moulds", "wide shot, 35 mm lens")], tag="foundry", search=T_FORT)
B("ఇరవై ఫిరంగులు. పది నలభై ఎనిమిది పౌండ్లవి, పది ఇరవై నాలుగు పౌండ్లవి.",
  "Iravai firangulu. Padhi nalabhai enimidhi poundlavi, padhi iravai naalugu poundlavi.", 4, [
    S("foundry", "rows of empty clay cannon moulds in a pit", "twenty moulds waiting",
      "big and small moulds, iron bands, wet clay", "high angle, 28 mm lens", label="20 CANNONS",
      label_te="ఇరవై ఫిరంగులు")], tag="foundry", search=T_FORT)
B("అన్ని వైపుల నుంచి రాగి తెప్పించారు. సైన్యం వెళ్ళిన గుళ్ళ నుంచి విగ్రహాలు కూడా.",
  "Anni vaipula nunchi raagi theppinchaaru. Sainyam vellina gulla nunchi vigrahaalu kuudaa.", 4, [
    S("foundry", "heaps of copper sheets and pots piled beside a furnace", "the metal arriving",
      "carts unloading, copper glowing in firelight", "medium wide shot, 35 mm lens")], tag="copper",
  search=T_FORT)
B("గండికోట గుడిలో, ఆరు పెద్ద రాగి విగ్రహాలు ఉండేవి.",
  "Gandikota gudilo, aaru peddha raagi vigrahaalu undevi.", 4, [
    S("temple", "six large copper temple figures in a dim shrine, lamps before them", "the figures in lamp light",
      "flowers, oil lamps, a carved doorway", "wide shot, 35 mm lens", P=PRIESTS)], tag="six", search=T_TEMPLE)
B("మూడు కూర్చున్న విగ్రహాలు. మిగతా మూడు, దాదాపు పది అడుగుల ఎత్తు.",
  "Moodu koorchunna vigrahaalu. Migathaa moodu, dhaadhaapu padhi adugula etthu.", 4, [
    S("temple", "three tall standing copper figures about ten feet high beside three seated ones",
      "their height against a man-sized doorway", "lamp light on copper, garlands", "low-angle shot, 24 mm lens",
      label="10 FEET", label_te="పది అడుగులు")], tag="six", search=T_TEMPLE)
B("మిగతావన్నీ కరిగాయి. కానీ ఆ ఆరు విగ్రహాలు... ఎంత ఖర్చు పెట్టినా కరగలేదు!",
  "Migathaavannee karigaayi. Kaani aa aaru vigrahaalu... entha kharchu pettinaa karagaledhu!", 4, [
    S("foundry", "a furnace roaring orange while large copper figures stand untouched in shadow",
      "the fire at its fiercest and the figures still whole", "sparks, heat haze, the figures' outline",
      "wide shot, 35 mm lens", hero=True, v=(
          "a brick furnace glows orange; large copper figures stand in the shadows nearby.",
          "sparks and heat haze rise from the furnace; the figures stay perfectly still.",
          "the camera pushes slowly towards the still figures through the shimmering haze.",
          "slow push in, steady", "sparks, heat shimmer, flickering firelight, nothing melts",
          "roaring fire, bellows"), frm="still")], reveal=True, tag="nomelt", search=T_TEMPLE)
B("గుడి పూజారులు మంత్రం వేశారని నిందించి, వాళ్ళని బెదిరించాడు కూడా.",
  "Gudi poojaarulu manthram veshaarani nindhinchi, vaallani bedhirinchaadu kuudaa.", 4,
  scene=DOC("Travels in India, Book I, Chapter XVIII", TAV, "THE IDOLS WOULD NOT MELT",
            ["It was impossible for him to melt them, no matter how much the Nawab expended ; and he even "
             "threatened the priests of the pagoda, whom he accused of having bewitched the idols."],
            "It was impossible for him to melt them"), tag="nomelt", search=T_TEMPLE)
B("చివరికి ఒక్క ఫిరంగి కూడా తయారు కాలేదు. ఒకటి పగిలింది, ఇంకోటి సగంలో ఆగింది.",
  "Chivariki okka firangi kuudaa thayaaru kaaledhu. Okati pagilindhi, inkoti sagamlo aagindhi.", 4, [
    S("foundry", "a split, cracked cannon barrel lying in the mould pit", "the failed cannon",
      "a long crack along the barrel, smoke, scattered tools", "low close shot, 35 mm lens", label="0 CANNONS",
      label_te="ఒక్కటీ లేదు")], reveal=True, tag="nocannon", search=T_FORT)
B("మెయీ ఆ పనంతా వదిలేశాడు. కొన్నాళ్ళకి ఉద్యోగమే మానేశాడు.",
  "Maillé aa panantha vadhileshaadu. Konnaallaki udhyogame maaneshaadu.", 4, [
    S("road", "a lone craftsman with a bundle walking away down a rock-cut road", "leaving the fort",
      "a cold furnace chimney behind, dust", "wide shot from behind, 35 mm lens",
      P="a 17th-century French craftsman seen from behind, carrying a bundle")], tag="nocannon", search=T_FORT)
B("ఎందుకు కరగలేదు? ఆ విగ్రహాలు తర్వాత ఏమయ్యాయి? ఆయన పుస్తకంలో దానికి జవాబు లేదు.",
  "Endhuku karagaledhu? Aa vigrahaalu tharvaatha emayyaayi? Aayana pusthakamlo dhaaniki javaabu ledhu.", 4, [
    S("temple", "an empty dark shrine with six faint marks on the floor where figures once stood",
      "the empty places", "oil stains, a single lamp, dust", "wide shot, 35 mm lens")], tag="open_idols",
  search=T_TEMPLE)

# ================================================================ 5 AFTER
B("మరి ఆ తర్వాత గండికోట ఏమైంది? కోట చేతులు మారుతూనే ఉంది.",
  "Mari aa tharvaatha Gandikota emaindhi? Kota chethulu maaruthune undhi.", 5, [
    S("fort", "fort walls under shifting clouds, a different banner on each bastion", "time passing over the fort",
      "weathered stone, grass on the walls", "wide shot, 35 mm lens"),
    F("india fort ruins", T_FORT)], search=T_FORT)
B("మీర్ జుమ్లా అక్కడ ఒక జామా మసీదు కట్టాడు, అని జిల్లా సైట్ రాసింది.",
  "Meer Jumla akkada oka Jaamaa Maseedhu kattaadu, ani jillaa site raasindhi.", 5, [
    S("granary", "a stone mosque with two corner minarets and triple arches inside fort walls",
      "the facade in afternoon light", "a dry fountain in front, a wide courtyard", "wide shot, 28 mm lens"),
    P("Jamia Masjid Gandikota")], tag="masjid", search=T_FORT)
B("దాని పక్కనే పెద్ద ధాన్యాగారం. పన్నెండేసి స్తంభాల రెండు వరుసలు.",
  "Dhaani pakkane peddha dhaanyaagaaram. Pannendesi sthambhaala rendu varusalu.", 5, [
    S("granary", "a long vaulted stone hall with two rows of tall square pillars", "light falling between pillars",
      "dust in the air, worn floor, small openings", "symmetrical wide shot, 24 mm lens", label="24 PILLARS",
      label_te="ఇరవై నాలుగు స్తంభాలు", v=(
          "soft light falls through small openings into a long vaulted stone hall.",
          "dust floats slowly in the beams of light between two rows of pillars.",
          "the camera moves slowly forward down the middle of the hall.",
          "slow forward dolly, centred", "floating dust in light beams, the stone never moves",
          "echoing silence, a pigeon's wings"), frm="still")], tag="granary", search=T_GRAN)
B("పైకప్పు వంపుగా, స్తంభాలు చాలా ఎత్తుగా ఉంటాయి.",
  "Paikappu vampugaa, sthambhaalu chaalaa etthugaa untaayi.", 5, [
    S("granary", "looking up at a high vaulted stone ceiling over tall pillars", "the vault overhead",
      "pigeons, old soot marks", "upward shot, 16 mm lens"),
    P(T_GRAN)], tag="granary", search=T_GRAN)
B("పందొమ్మిది వందల పదిహేను నాటికి, అదే ధాన్యాగారం ట్రావెలర్స్ బంగ్లా అయిపోయింది!",
  "Pandhommidhi vandala padhihenu naatiki, adhe dhaanyaagaaram travellers bungalow aipoyindhi!", 5, [
    S("granary", "a 1910s travellers' bungalow set up inside an old stone granary: a camp bed, a writing desk",
      "a colonial traveller's room inside the vault", "a hurricane lamp, a pith helmet on a hook",
      "medium wide shot, 35 mm lens", label="1915")], tag="bungalow", search=T_GRAN)
B("పదిహేడు వందల నలభైలో, కడప నవాబు మరాఠాల చేతిలో ఓడిపోయాడు. కుటుంబాన్ని భద్రత కోసం ఇక్కడికే పంపాడు.",
  "Padhihedu vandala nalabhailo, Kadapa navaabu Maraathaala chethilo odipoyaadu. Kutumbaanni bhadhratha kosam "
  "ikkadike pampaadu.", 5,
  scene=MAP([(KADAPA, "KADAPA", 0.3), (GANDI, "GANDIKOTA", 1.6)], [[78.0, 14.3], [79.1, 15.0]],
            [(KADAPA, GANDI, 1.0)]), tag="y1740", search=T_FORT)
B("అంటే అప్పటికీ, ఈ ప్రాంతంలో అదే సేఫ్ ప్లేస్.",
  "Ante appatikee, ee praanthamlo adhe safe place.", 5, [
    S("fort", "a closed fort gate at night with torches burning on the walls", "the fort guarding its guests",
      "guards on the walls, a covered cart inside", "wide shot, 35 mm lens", P=DEFENDERS)], tag="y1740",
  search=T_FORT)
B("పదిహేడు వందల తొంభై ఒకటిలో, టిప్పు సుల్తాన్‌తో యుద్ధం టైమ్‌లో, బ్రిటిష్ వాళ్ళు కోట తీసుకున్నారు.",
  "Padhihedu vandala thombhai okatilo, Tippu Sultan tho yuddham time lo, British vaallu kota theesukunnaaru.",
  5, [
    S("gate", "red-coated soldiers seen from far away marching towards a hill fort gate", "the next siege",
      "muskets, a flag, dust on the road", "long lens, 135 mm",
      P="18th-century soldiers in red coats far away, faces not visible"), P(T_FORT)], tag="y1791",
  search=T_FORT)
B("కెప్టెన్ లిటిల్ అనే అధికారి నాయకత్వంలో, అని ఆ పుస్తకం ఎడిటర్ రాశాడు.",
  "Captain Little ane adhikaari naayakathvamlo, ani aa pusthakam editor raashaadu.", 5, [
    S("archive", "a footnote in an old printed book under a magnifying glass", "the footnote enlarged",
      "small print, a pencil tick", "macro shot, 85 mm lens", label="1791")], tag="y1791", search=T_FORT)
B("బ్రిటిష్ వాళ్ళకి అప్పగించినప్పుడు కూడా, గోడల మీద ఫిరంగులు ఉన్నాయని అంటారు.",
  "British vaallaki appaginchinappudu kuudaa, godala meedha firangulu unnaayani antaaru.", 5, [
    S("fort", "old iron cannons resting on a fort bastion overlooking a gorge", "the guns left on the walls",
      "rust, grass in the cracks, a cannon ball pile", "medium shot, 35 mm lens")], tag="cession", search=T_FORT)
B("కొన్ని ఫిరంగి గుండ్లని, జమ్మలమడుగు తాలూకా ఆఫీసులో దాచారు, అని గెజిటీర్.",
  "Konni firangi gundlani, Jammalamadugu thaalookaa aafeesulo dhaachaaru, ani gazetteer.", 5, [
    S("archive", "a few round iron cannon balls on a shelf in an old government office", "the last relics",
      "dusty files, a wooden almirah, a brass label plate without text", "medium shot, 50 mm lens")],
  tag="cession", search=T_FORT)
B("ఇప్పుడు రెండు వేల ఇరవై ఆరుకి రండి.",
  "Ippudu rendu vela iravai aaruki randi.", 5, [
    S("today", "the gorge viewpoint at sunset with tourists far away on the rocks", "a calm evening today",
      "phones held up far away, the fort wall, the river", "wide shot, 35 mm lens"),
    F("gandikota", T_GORGE)], search=T_GORGE)
B("ఫోర్ట్ అండ్ గార్జ్ ప్రాజెక్ట్‌కి, డెబ్బై ఏడు పాయింట్ తొంభై ఒక్క కోట్లు. మార్చ్ నాటికి దాదాపు సగం పని అయింది.",
  "Fort and Gorge projectki, debbhai edu point thombhai okka kotlu. March naatiki dhaadhaapu sagam pani aindhi.",
  5, scene=DOC("Ministry of Tourism: projects sanctioned in Andhra Pradesh (PIB, March 2026)", PIB,
               "FORT AND GORGE PROJECT",
               ["Gandikota- Enriching the Fort and Gorge Experience (November 2024)",
                "77.91",
                "Ongoing (49.16% physical progress)"],
               "Gandikota- Enriching the Fort and Gorge Experience"), tag="project", search=T_FORT,
  callout="₹77.91 CR", sub="FORT AND GORGE PROJECT")
B("టెంట్ సిటీ, బోటింగ్, రోప్‌వే, గ్లాస్ వాక్‌వే ప్లాన్‌లో ఉన్నాయి.",
  "Tent city, boating, ropeway, glass walkway planlo unnaayi.", 5, [
    S("today", "an eco tent camp on the plateau near the gorge at dusk", "lamps coming on in the tents",
      "canvas tents, a walking trail, the fort wall", "wide shot, 35 mm lens"),
    F("tent camping india", T_GORGE)], tag="plans", search=T_GORGE)
B("జనవరిలో ఇక్కడ పారామోటర్ ట్రైనింగ్ కోర్స్ కూడా ప్లాన్ చేశారు.",
  "Janavarilo ikkada paramotor training course kuudaa plan chesaaru.", 5, [
    S("today", "a paramotor glider flying high over a red-rock gorge", "the glider crossing the gorge",
      "a bright wing, the river below, the fort far away", "wide shot, 35 mm lens",
      P="one pilot far away in the air, too small to see a face")], tag="para", search=T_GORGE)
B("అంటే ఒకప్పుడు తుపాకులు ఎక్కించిన ఆ కొండల మీద, ఇప్పుడు మనుషులు ఎగరబోతున్నారు.",
  "Ante okappudu thupaakulu ekkinchina aa kondala meedha, ippudu manushulu egarabothunnaaru.", 5, [
    S("siege", "an old cannon on a rock ledge with a glider wing in the sky far above", "past and present in one frame",
      "a rusted cannon, a bright wing, the gorge", "low-angle shot, 24 mm lens", P=NOBODY)], tag="para",
  search=T_FORT)
B("కానీ ఇన్ని రికార్డులు ఉన్నా, మూడు ప్రశ్నలకి ఇప్పటికీ జవాబు లేదు.",
  "Kaani inni recordulu unnaa, moodu prashnalaki ippatikee javaabu ledhu.", 5, [
    S("archive", "three old books stacked with a question card on top under a lamp", "the unanswered questions",
      "a candle, a quill, an empty notebook page", "top-down shot, 35 mm lens")], search=T_FORT)
B("కోట కట్టింది ఎప్పుడు? ఆ ధైర్యవంతుడైన రాజు పూర్తి కథ ఏంటి? ఆరు విగ్రహాలు ఎక్కడ?",
  "Kota kattindhi eppudu? Aa dhairyavanthudaina raaju poorthi katha enti? Aaru vigrahaalu ekkada?", 5,
  scene=CHECK("ఇంకా జవాబు లేనివి", [("కట్టిన సంవత్సరం", False, 0.5), ("రాజు కథ", False, 1.4),
                                    ("ఆరు విగ్రహాలు", False, 2.3)]),
  tag=["dates", "open_idols", "raja"], search=T_FORT)
B("ఒక్కటి మాత్రం పక్కా. ఈ కోటని బలంతో కాదు, బయటి గన్నర్ల టెక్నిక్‌తో గెలిచారు.",
  "Okkati maathram pakkaa. Ee kotani balamtho kaadhu, bayati gunnerla technique tho gelichaaru.", 5, [
    S("siege", "an old bronze cannon silhouetted on a height above the fort at dusk", "the gun that changed it all",
      "ropes, a wooden carriage, the gorge behind", "silhouette shot, 35 mm lens", P=NOBODY)],
  tag="fourguns", search=T_FORT)
B("ఆ లోయ మాత్రం ఇప్పటికీ అలాగే ఉంది. పెన్నా నది ఇంకా ఆ రాళ్ళ మధ్యే పారుతోంది.",
  "Aa loya maathram ippatikee alaage undhi. Penna nadhi inkaa aa raalla madhye paaruthondhi.", 5, [
    S("gorge", "the red-rock gorge at dusk with the river glowing and the fort walls on the rim",
      "the last light over the gorge", "a bird gliding, first stars", "wide shot, 24 mm lens", hero=True, v=(
          "the last light of evening glows on a deep red-rock gorge with a river below.",
          "a single bird glides slowly across; the water shimmers gently.",
          "the light fades a little as the camera pulls back slowly from the rim.",
          "slow pull back, steady", "fading light, gentle water shimmer, the cliffs never move",
          "evening wind, river"))], tag="gorge", search=T_GORGE)
B("మీరు గండికోట వెళ్ళారా? ఆ విగ్రహాల గురించి ఏదైనా కథ విన్నారా? కామెంట్‌లో చెప్పండి.",
  "Meeru Gandikota vellaaraa? Aa vigrahaala gurinchi edhainaa katha vinnaaraa? Commentlo cheppandi.", 5, [
    F("river canyon sunset", T_GORGE, "zoom_out")], search=T_GORGE)
B("మన నేల దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Mana nela dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 5, [
    S("fort", "the fort walls on the cliff under a starry sky", "night falling over the fort",
      "stars, a faint glow on the river", "wide shot, 24 mm lens", motion="zoom_out")], search=T_FORT)

# Real photos (~40%, rule 4): a second real-photo shot of THIS place on every other single-shot AI beat about the
# fort, the gorge, the temple or the granary (no `pick`: Commons was down this session; enhance.py checks them).
_n = 0
for _b in beats:
    _sh = _b.get("shots") or []
    if len(_sh) == 1 and "clip" not in _sh[0] and _b["search"] in (T_FORT, T_GORGE, T_TEMPLE, T_GRAN):
        _n += 1
        if _n % 2:
            _sh.append(P(_b["search"], "zoom_out"))


# ================================================================ PROOF TABLE
def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("The name Gandikota is made of two Telugu words, gandi (gorge) and kota (fort).", ["name"], "fact",
      [GAZ, MAN, KDP],
      "The name is comprised of two Telugu words, gandi, a gorge, and kota, a fort"),
    C("The Penna (Penner) has cut a gorge about four miles long through cliffs some 200-300 feet high; the fort "
      "stands on the heights of the south bank.", ["gorge"], "fact", [GAZ, MAN, KDP],
      "The gorge where the PennSr has cut its way through sheer rugged cliffs of bedded sandstone some two or "
      "three hundred feet high is four miles long"),
    C("The YSR Kadapa district calls Gandikota 'The Grand Canyon of India'; the gorge is about 200 m wide.",
      ["width", "canyon"], "fact", [KDP, DC25],
      "with a width of around 200 metres, forming one of the finest gorges in South India"),
    C("Gandikota is perched on a hill about 100 m high above the gorge; Tavernier's editor gives the fort's "
      "elevation as 1670 feet above the sea.", ["height"], "fact", [KDP, TAV],
      "Perched on a hill, at a height of approximately 100 metres, it overlooks the Penna River gorge."),
    C("The 1875 Cuddapah Manual calls Gandikota a strong natural fortress which 'must in olden times have been "
      "impregnable'; Tavernier called it one of the strongest cities of the Golconda kingdom (district site).",
      ["impreg"], "fact", [MAN, KDP],
      "the strong natural fortress of Gandikota, which must in olden times have been impregnable"),
    C("On top of the hill is a small plain sown with rice and millet and watered by many small springs (Tavernier, "
      "1652); inside the fort are stone-stepped wells and the koneru Rayalcheruvu, whose springs are perennial "
      "(Gazetteer, 1915).", ["plain", "wells"], "fact", [TAV, GAZ, KDP],
      "It is sown with rice and millet, and is watered by many small springs."),
    C("Diamonds were mined in the Gandikota region.", ["diam_area"], "fact", [KDP, TAV],
      "historical accounts reflect that diamonds were mined in the region."),
    C("Gandikota's founding date is disputed: the Gandikota Kaifiyat dates the fortress to 1123, the sthala purana "
      "to Salivahana era 1213 (about AD 1291), and Ferishta, quoted by Tavernier's editor, to 1589.",
      ["dates", "kaifiyat", "ferishta"], "disputed", [KDP, GAZ, TAV],
      "The Gandikota Kaifiyat reveals that the region\u2019s renowned ancient fortress dates back to 1123."),
    C("Legend (sthala purana / sasanam): King Kaka (Kapa) Maharaju, out hunting, found the hill, heard it was the "
      "resort of the sage Agastya with two streams, founded a village and fortified the hill, in S.S. 1213.",
      ["kaka", "kaka_date"], "legend", [GAZ, MAN, KDP],
      "In the 1213th year of the era of Salivahana there lived a certain king called Kaka Maharaju in Bommanapalle"),
    C("The 1915 Gazetteer suggests Kaka Maharaju was the Kakatiya king or his viceroy, since inscriptions show the "
      "Kakatiyas ruled the district; the district site says the region gained significance under the Kakatiyas.",
      ["kakatiya"], "fact", [GAZ, KDP],
      "The region gained significance during the rule of the Kakatiyas and their subordinate Kayasthas."),
    C("Under the Vijayanagara empire Gandikota was a district that included the present taluks of Pulivendla and "
      "Proddatur.", ["vijay"], "fact", [GAZ, KDP],
      "During the Vijayanagar ascendancy Gandikota was a district embracing the present taluks of Pulivendla, "
      "Proddatur"),
    C("Legend (sthala purana): Harihara Bukkarayalu, bringing Ganga water from Benares, found four images in the "
      "sand; at Gandikota Madhavaswami appeared and told him to build a temple.", ["harihara"], "legend",
      [GAZ, MAN],
      "While he was out hunting, the god Madhavaswami appeared and told him that as the place was sacred"),
    C("The Madhavaraya temple's gopura has four storeys and measures 16.20 m x 10.72 m at its base; its sikhara has "
      "fallen; the mahamandapa has 36 pillars, the inner ones carved as rearing yalis.", ["madhava"], "fact",
      [KDP, GAZ],
      "The gopura measures 16.20 m X 10.72 m at its base."),
    C("The Raghunatha Swamy temple was built by the Pemmasani chiefs; its Ranganayaka Swamy idol is now in the "
      "Mylavaram Archaeological Museum.", ["raghu"], "fact", [KDP, MAN],
      "The idol of Ranganayaka Swamy, originally housed in this temple, is now located in the Mylavaram "
      "Archaeological Museum near Gandikota."),
    C("Belief: the poet Yogi Vemana lived in the Gandikota area.", ["vemana"], "legend", [KDP],
      "Yogi Vemana , the celebrated Telugu poet, is believed to have resided in the Gandikota area."),
    C("In 1652 the French jeweller Tavernier went from Masulipatam via Madras to Gandikota to show pearls to Mir "
      "Jumla, who commanded the Golconda king's army and was his Prime Minister, because the king bought nothing "
      "costly without his advice; on 3 and 4 September he met him in his tent on the summit and showed pearls of "
      "over 24 carats, which Mir Jumla returned, saying he would consider.",
      ["arrive", "mirjumla", "route", "why_go", "tent3", "pearls"], "fact", [TAV, KDP],
      "Mir Jumla, who commanded his army and was the Prime Minister of his Court, had not first seen"),
    C("When Tavernier arrived it was only eight days since Mir Jumla had taken Gandikota after a three months' "
      "siege, with the aid of Frenchmen who had left Dutch service.", ["hook", "siege"], "fact", [TAV, KDP],
      "It was only eight days since the Nawdb had taken this town after a three months\u2019 siege"),
    C("Tavernier describes one road 20-25 feet wide (7-8 in places) with a precipice and a river on the right, one "
      "gate on the plain side fortified with three walls of cut stone and stone-faced ditches, 400-500 paces to "
      "guard, and only two iron guns, one on the gate.", ["road", "gate", "paces", "twoguns"], "fact", [TAV, KDP],
      "the sole means of access to it is by a very difficult road, which is only 20 or 25 feet wide"),
    C("Frequent sorties cost the besiegers many men; Tavernier calls the Raja in the town one of the best and "
      "bravest commanders but gives no name; the district site names him Timma Nayar.",
      ["sorties", "raja", "timma"], "fact", [TAV, KDP],
      "The Raja who was in the town was considered to be one of the best and bravest commanders"),
    C("Mir Jumla promised the Frank gunners four months' extra wages to get guns onto the heights; they mounted four "
      "guns, disabled the gun on the gate, battered down half the gate, and the defenders capitulated and left "
      "under honourable conditions.", ["guns", "franks", "fourguns", "fall"], "fact", [TAV, KDP],
      "When they had battered down half the gate of the town the besieged capitulated"),
    C("On 10 September 1652 Mir Jumla showed five small bags of small, dark diamonds (mostly 1 or half a carat); "
      "12,000 men had dug for a year and found only these, so he stopped the mining and sent them back to tillage.",
      ["bags", "dark", "diggers", "tillage"], "fact", [TAV, KDP],
      "he sent 12,000 men to work them, who in the space of a year only found those which he had in the five bags."),
    C("On 11 September the Frank gunners protested that the promised four months' wages were unpaid; they were "
      "paid three months, with the fourth promised at the month's end.", ["wages"], "fact", [TAV, KDP],
      "he ordered them to be paid for three months"),
    C("Claude Maille of Bourges, once the Dutch General's gardener at Batavia, became Mir Jumla's surgeon and then "
      "his gun-founder; he was to cast twenty cannon (ten of 48 and ten of 24 pounds) inside the fort, from copper "
      "and idols taken from temples.", ["maille", "foundry", "copper"], "fact", [TAV, KDP],
      "twenty pieces \u2014 ten of 48 pounds, and ten others of 24 pounds"),
    C("Tavernier writes that the Gandikota temple had six copper idols (three seated, three about 10 feet high) "
      "that could not be melted however much was spent; the priests were accused of bewitching them; not one "
      "cannon was made and Maille left the work; he does not say what became of the six idols.",
      ["idols_tease", "six", "nomelt", "nocannon", "open_idols"], "fact", [TAV, KDP],
      "It was impossible for him to melt them, no matter how much the Nawab expended"),
    C("Mir Jumla built the Jama Masjid in the fort; north of it stands a large granary with a vaulted roof and two "
      "rows of twelve pillars, which by 1915 was used as a travellers' bungalow.",
      ["masjid", "granary", "bungalow"], "fact", [KDP, GAZ],
      "The large Granary to the mosque\u2019s north stands with a vaulted roof and a spacious hall supported by two "
      "rows of twelve massive pillars each."),
    C("After his defeat by the Marathas in 1740, the Cuddapah Nawab Abdul Nabi sent his family to Gandikota for "
      "security.", ["y1740"], "fact", [GAZ, KDP],
      "sent his family for security after his defeat by the Mahrattas in 1740"),
    C("Gandikota was captured by the British under Captain Little in the first war with Tipu, 1791.", ["y1791"],
      "fact", [TAV, KDP],
      "It was captured by the British under Captain Little in the first war with Tipu in 1791"),
    C("The Gazetteer records that the fort is said to have still had cannon at the cession to the East India "
      "Company, and that some cannon balls were kept in the Jammalamadugu taluk office.", ["cession"], "legend",
      [GAZ],
      "Some cannon balls are preserved in the Jammalamadugu taluk office to this day."),
    C("The Ministry of Tourism sanctioned Rs 77.91 crore (SASCI, November 2024) for 'Gandikota - Enriching the Fort "
      "and Gorge Experience'; it was ongoing at 49.16% physical progress in March 2026.", ["project"], "fact",
      [PIB, PIB2, DC25],
      "Gandikota- Enriching the Fort and Gorge Experience"),
    C("Planned under the project: a tent city, boating around the gorge, a ropeway and a glass-bottom walkway.",
      ["plans"], "fact", [DC25, PIB],
      "Dr Cherukuri said the project will also feature a ropeway, glass-bottom walkway and light-and-sound show."),
    C("A 'Gandikota Run-2026' around the fort and the Penna valley was set for 27 December 2026, and the first "
      "paramotor course at Gandikota for 6-31 January 2027 (NIMAS MoU, 27 Nov 2026).", ["run", "para"], "fact",
      [DC26, OT26, PIB],
      "The department would also organise the 'Gandikota Run-2026' on December 27 to promote the region's "
      "heritage and fitness."),
]

# ================================================================ BOARD
board = {
    "topic": "Gandikota fort: the 1652 siege, the diamonds and the idols that would not melt (Tavernier's account)",
    "category": "history",
    "angle": "Gandikota, the fort on the Penna gorge (YSR Kadapa): three different founding dates in the records, the "
             "sthala purana told as legend, then the eyewitness diary of Tavernier, who arrived in September 1652 "
             "eight days after Golconda's general took the fort after a three-month siege: one road, one gate, two "
             "guns, European gunners paid to haul four guns up the heights, the half-battered gate; 12,000 men "
             "digging a year for five bags of dark diamonds; six copper idols that could not be melted and not one "
             "cannon made; then 1740, the British in 1791 and today's Rs 77.91 crore Fort and Gorge project",
    "title": "గండికోట ఎలా పడిపోయింది? | Gandikota Fort History Telugu",
    "title_b": "కరగని ఆరు విగ్రహాలు, గండికోట ముట్టడి! | Gandikota Fort Mystery Telugu",
    "search_te": "గండికోట చరిత్ర, గండికోట ముట్టడి",
    "thumbnail_text": "గండికోట|ఎలా పడింది?",
    "thumbnail_visual": "a massive stone hill fort on the edge of a deep red-rock gorge at sunset, an old bronze cannon "
                        "on a rocky height above it aimed at a half-battered fort gate, smoke rising; one clear "
                        "mystery detail: the broken half of the gate, lit by the setting sun; saturated orange and "
                        "teal, dramatic",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "12,000 మంది|దొరికింది 5 సంచులే!",
         "visual": "five small cloth bags of dark rough diamonds on a carpet before a huge empty diamond dig"},
        {"text": "ఆరు విగ్రహాలు|కరగలేదు?!",
         "visual": "tall copper temple figures standing untouched in shadow beside a roaring orange furnace"},
    ],
    "thumbnail_design": {
        "subject": "close-up photograph of the muzzle and front half of an old weathered bronze cannon on a "
                   "wooden carriage, green patina and rust, a faint wisp of smoke, whole inside the frame with "
                   "empty space above and on both sides, plain dark background",
        "subject_style": "photo",
        "scene": "real photograph of a deep red-rock river gorge with old stone fort walls on the cliff edge at "
                 "sunset, wide angle, a calm open sky on the right",
        "big": [["GANDIKOTA ", "white"], ["FORT", "yellow"]],
        "label": "FORT ఎలా పడింది?",
        "tag": "KADAPA | 1652",
        "chips": [["3 MONTHS", "SIEGE"], ["12,000", "DIAMOND DIGGERS"]],
        "glow": [235, 150, 80],
        "photos": [{"search": "Gandikota fort", "title_has": "Gandikota", "caption": "GANDIKOTA"},
                   {"search": "Madhavaraya temple Gandikota", "title_has": "Madhavaraya",
                    "caption": "MADHAVARAYA TEMPLE"}],
    },
    "description": [
        "కడప జిల్లా గండికోట, పెన్నా నది లోయ మీద నిలబడిన కోట. దాన్ని కట్టిన సంవత్సరం మీద రికార్డుల్లో మూడు వేర్వేరు "
        "లెక్కలు ఉన్నాయి. స్థల పురాణం కథలని కథలుగానే చెప్పాం, మిగతా ప్రతీ మాటకి ఆధారం చూపించాం.",
        "పదహారు వందల యాభై రెండులో కోటని చూసిన ఫ్రెంచ్ వ్యాపారి టావెర్నియర్ డైరీ నుంచి: మూడు నెలల ముట్టడి, "
        "కొండ ఎక్కిన తుపాకులు, పన్నెండు వేల మంది తవ్వినా దొరికిన ఐదు వజ్రాల సంచులు, కరగని ఆరు రాగి విగ్రహాలు. "
        "చివర్లో ఈరోజు ఫోర్ట్ అండ్ గార్జ్ ప్రాజెక్ట్.",
        "How did Gandikota fort, the 'Grand Canyon of India' in YSR Kadapa district, Andhra Pradesh, fall? The three "
        "founding dates in the records (1123, about 1291, 1589), the sthala purana told as legend, the Madhavaraya "
        "and Raghunatha temples, and the 1652 siege from the eyewitness account of Jean-Baptiste Tavernier: one "
        "road, one gate, two guns, European gunners hauling cannon up the heights, 12,000 diamond diggers and five "
        "bags of stones, and the six copper idols that would not melt. Then 1740, 1791 and today's Rs 77.91 crore "
        "Fort and Gorge project. Strongest sources: Madras District Gazetteers, Cuddapah (1915); A Manual of the "
        "District of Cuddapah (1875); Tavernier, Travels in India, tr. V. Ball (1889); YSR Kadapa district, Govt. "
        "of AP; Ministry of Tourism via PIB (2026).",
    ],
    "tags": ["Gandikota", "Gandikota fort history in Telugu", "Gandikota fort", "Gandikota mystery",
             "Grand Canyon of India", "Gandikota Kadapa", "Madhavaraya temple", "Tavernier Gandikota",
             "Gandikota siege 1652", "Penna river gorge", "Jammalamadugu", "Andhra Pradesh forts",
             "Rayalaseema history", "Telugu documentary", "Telugu facts"],
    "chapters": ["కోట పడిన రోజు", "గండి + కోట", "ఎవరు కట్టారు?", "మూడు నెలల ముట్టడి", "టావెర్నియర్ డైరీ",
                 "ఆ తర్వాత"],
    "sources": [
        {"title": "Madras District Gazetteers: Cuddapah, Vol. I (1915)", "url": GAZ},
        {"title": "A Manual of the District of Cuddapah in the Presidency of Madras (1875)", "url": MAN},
        {"title": "Tavernier, Travels in India, tr. V. Ball (1889), Vol. I, Book I ch. XVIII", "url": TAV},
        {"title": "YSR Kadapa District, Govt. of Andhra Pradesh: Gandikota", "url": KDP},
        {"title": "Ministry of Tourism (PIB, March 2026): projects sanctioned in Andhra Pradesh", "url": PIB},
        {"title": "Deccan Chronicle (7 Dec 2025): Rs 79-crore tourism boost for Gandikota", "url": DC25},
        {"title": "Deccan Chronicle (27 Nov 2026): Gandikota to emerge as South India's adventure sports hub",
         "url": DC26},
    ],
    "comment": "గండికోట మీరు చూశారా? ఆ ఆరు విగ్రహాలు ఏమయ్యాయని మీకు అనిపిస్తోంది? కామెంట్‌లో చెప్పండి.",
    "clip_board": "gandikota",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}


def at(prefix):
    return next(i for i, b in enumerate(beats) if b["narration"].startswith(prefix))


board["shorts"] = [
    {"from": at("మీర్ జుమ్లా అప్పుడు"), "to": at("ఎవరూ గెలవలేని కోట"),
     "title": "కొండ ఎక్కిన తుపాకులు! | Gandikota Siege 1652 Telugu",
     "comment": "మూడు నెలలు నిలిచిన కోట, ఆ గేటు పడకపోతే ఏమయ్యేది?"},
    {"from": at("సెప్టెంబర్ పదిన"), "to": at("దాంతో తవ్వకం"),
     "title": "12,000 మంది, ఐదు సంచులే! | Gandikota Diamonds Telugu",
     "comment": "ఏడాదంతా తవ్వి ఐదు సంచులు, మీరైతే ఏం చేసేవాళ్ళు?"},
    {"from": at("గండికోట గుడిలో, ఆరు"), "to": at("ఎందుకు కరగలేదు?"),
     "title": "కరగని ఆరు విగ్రహాలు! | Gandikota Idols Mystery Telugu",
     "comment": "ఆ ఆరు రాగి విగ్రహాలు ఏమయ్యాయని మీకు అనిపిస్తోంది?"},
    {"from": at("గండికోటకి వెళ్ళే దారి"), "to": at("అయినా సరే, మూడు నెలల"),
     "title": "ఒకే దారి, ఒకే గేటు! | Gandikota Fort Secrets Telugu",
     "comment": "రెండే తుపాకులతో మూడు నెలలు, ఇది ఎలా సాధ్యం అనిపిస్తోంది?"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "gandikota.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos/footage, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
