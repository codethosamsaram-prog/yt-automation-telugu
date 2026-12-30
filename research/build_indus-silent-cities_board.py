"""Builds boards/queue/indus-silent-cities.json: the owner's pick of 2026-12-29 (ancient India, story 1 of 3).

    python3.13 research/build_indus-silent-cities_board.py

Complete on its own (never 'Part 1'). Every fact comes from a page opened while writing (see SRC and CLAIMS).
The reasons for the end of the cities are debated: the script says so.
"""
import json
from pathlib import Path

SLUG = "indus-silent-cities"
OUT = Path(__file__).resolve().parents[1] / "boards" / "queue" / f"{SLUG}.json"

# ---------- sources (all opened while writing, 2026-12-30) ----------
SRC = {
    "asi_dh": "https://web.archive.org/web/20110903114242/http://asi.nic.in/asi_exca_2007_dholavira.asp",
    "bt_sign": "https://www.businesstoday.in/india/story/worlds-oldest-known-signboard-ministry-of-culture-shares-remarkable-indus-discovery-from-dholavira-542412-2026-07-12",
    "hindu_dh": "https://www.thehindu.com/society/ruins-on-the-tropic-of-cancer/article19284214.ece",
    "ie_unesco": "https://indianexpress.com/article/trending/trending-in-india/indians-celebrate-as-harappan-city-dholavira-get-unesco-world-heritage-tag-7425174/",
    "cunningham": "https://archive.org/details/dli.bengal.10689.15868",
    "doam_har": "https://doam.gov.pk/public/sites/6579",
    "doam_md": "https://doam.gov.pk/public/sites/4870",
    "marshall": "https://archive.org/details/in.ernet.dli.2015.722",
    "tribune": "https://www.tribuneindia.com/news/wonder-land-discovery-of-harappa-and-mohenjodaro-100-years-ago",
    "natgeo": "https://www.nationalgeographic.com/history/article/mohenjo-daro",
    "hssc": "https://www.nature.com/articles/s41599-023-02320-7",
    "scroll": "https://scroll.in/latest/1077596/tamil-nadu-announces-1-million-prize-for-deciphering-indus-valley-civilisation-script",
    "tribune_prize": "https://www.tribuneindia.com/news/stalin-announces-1-mn-prize-for-deciphering-indus-valley-script",
    "smithsonian": "https://www.smithsonianmag.com/smart-news/officials-are-offering-1-million-to-anyone-who-can-decode-this-ancient-script-180985922/",
    "nindia": "https://www.nature.com/articles/nindia.2019.121",
    "sciencedaily": "https://www.sciencedaily.com/releases/2019/09/190905145348.htm",
    "wheeler": "https://archive.org/details/in.ernet.dli.2015.537385",
    "cam_2014": "https://www.cam.ac.uk/research/news/decline-of-bronze-age-megacities-linked-to-climate-change",
    "cam_2023": "https://www.cam.ac.uk/research/news/prolonged-droughts-likely-spelled-the-end-for-indus-megacities",
    "nature_2014": "https://www.nature.com/articles/nature.2014.14800",
    "sarkar": "https://www.nature.com/articles/srep26555",
}

# ---------- photos (looked at on contact sheets, 2026-12-30; each File used once, close-ups as #NN) ----------
F = {
    "sign": "File:The 'Ten Indus Scripts' discovered near the northern gateway of the Dholavira citadel.jpg",
    "dh24": "File:DHOLAVIRA SITE (24).jpg", "dh1": "File:Dholavira1.JPG", "dhwell": "File:Well at ancient Harappan city of Dholavira.jpg",
    "dh": "File:Dholavira.jpg", "dh_1": "File:Dholavira-1.jpg", "dheast": "File:Dholavira East Gate.jpg",
    "md": "File:Mohenjo-daro.jpg", "mdstupa": "File:Mohenjodaro - view of the stupa mound.JPG",
    "mdruins": "File:Archaeological Ruins at Moenjodaro-108221.jpg", "md1924": "File:Mohenja-daro excavations 1924.jpg",
    "gb1": "File:Great bath view Mohenjodaro.JPG", "gb2": "File:The Great Bath of Moenjodaro.jpg",
    "gb3": "File:Great Bath, Mohenjo-daro 20160806 JYN-03.jpg", "mdsindh": "File:Mohenjodaro Sindh.jpeg",
    "mdother": "File:Other side of Moenjodaro by Usman Ghani.jpg", "priest": "File:Mohenjo-daro Priesterkönig.jpeg", "dancer": "File:Dancing girl of Mohenjo-daro.jpg",
    "seals": "File:IndusValleySeals.JPG",
    "unicorn": "File:Stamp seal and modern impression- unicorn and incense burner (?) MET DP23101 (cropped).jpg",
    "beads": "File:Harappan carnelian and terracotta beads - Mohenjo-daro.jpg", "weights": "File:Poids cubiques harappéens - BM.jpg",
    "harsketch": "File:Harappa Sketch Alexander Cunningham 1872.jpg", "harmounds": "File:Harappa Ruins - VI - Mounds.jpg",
    "hargranary": "File:View of Granary and Great Hall on Mound F - Archaeological site of Harappa.jpg",
    "rakhi": "File:Rakhigarhi Harappan civilization.jpg", "rann": "File:Rann of Kutch - White Desert.jpg",
    "lothaldock": "File:Dock at lothal.JPG", "kolkata": "File:Seal, 3rd-2nd Millennium BCE Mohenjodaro Harappa, Indian Museum Kolkata.jpg",
    "script": "File:Indus script.jpg", "susa": "File:Susa seal with Indus signs.jpg", "figs": "File:Harappan small figures.jpg",
    "cunningham": "File:Alexander Cunningham of the ASI 02.jpg", "marshall": "File:John Hubert Marshall - Cyclopedia of India 1906.jpg",
    "banerji": "File:Rakhaldas Bandyopadhyay.jpg", "sahni": "File:Daya Ram Sahni.jpg",
}

AVOID = ("real person's face, text, letters, logos, watermark, cartoon look, gore, blood, modern buildings, cars, phones, "
         "wires, plastic, glowing magic light")
GRADE = "natural muted documentary colours, soft film grain, realistic photograph"
MD_SET = ("ancient Indus city of Mohenjo-daro around 2500 BCE, straight streets of baked red-brown brick, flat-roofed "
          "brick houses, Sindh river plain")
DH_SET = ("ancient stone city of Dholavira around 2500 BCE on a dry rocky island in the white salt desert of Kutch, "
          "Gujarat, walls of cut sandstone blocks")
OFFICE = "a British colonial survey office in Punjab in the 1870s, wooden desk, oil lamp, paper notebooks, brick walls"
TOWNS = ("Indus townspeople around 2500 BCE: men in plain knee-length cotton wraps, women in simple wrap skirts with many "
         "white shell bangles and bead necklaces, seen small or from behind, faces not visible")

used: set[str] = set()


def ph(key: str, crop: int | None = None, motion: str = "zoom_in", cue: str = "") -> dict:
    name = F[key] + (f"#{crop}" if crop is not None else "")
    assert name not in used, f"photo used twice: {name}"
    used.add(name)
    d = {"search": name, "pick": 1, "sources": ["wikimedia"], "motion": motion}
    if cue:
        d["cue"] = cue
    return d


def ai(subject, moment, setting, people="no people visible", weather="dry still air", light="soft daylight",
       camera="wide shot, 35 mm lens, eye level", details="baked brick texture, dust, small cracks", avoid="",
       motion="zoom_in", label="", label_te="", cue="", clip=None, hero=False):
    d = {"still": {"subject": subject, "moment": moment, "people": people, "setting": setting, "weather": weather,
                   "light": light, "camera": camera, "grade": GRADE, "details": details,
                   "avoid": (AVOID + (", " + avoid if avoid else ""))[:200]},
         "motion": motion}
    if label:
        d["label"] = label
    if label_te:
        d["label_te"] = label_te
    if cue:
        d["cue"] = cue
    if clip:
        d["clip"] = clip
        d["clip_from"] = "still"
        if hero:
            d["hero"] = True
    return d


def clip(t0, t1, t2, camera="locked camera, very slow push in", physics="only the dust and light move",
         sound="soft desert wind"):
    return {"t0": t0, "t1": t1, "t2": t2, "camera": camera, "physics": physics, "sound": sound}


def doc(title, source, headline, paragraphs, highlight, **extra):
    return {"type": "document", "fact": {"title": title, "source": source, "headline": headline,
                                         "paragraphs": paragraphs, "highlight": highlight, **extra}}


HAR, MD, DH, RAKHI, LOTHAL = [72.8660, 30.6264], [68.1383, 27.3242], [70.2133, 23.8875], [76.1144, 29.2908], [72.2496, 22.5218]
UR = [46.1031, 30.9625]

BEATS: list[dict] = []
KEY: dict[str, int] = {}


def B(key, te, roman, ch, shots=None, scene=None, callout="", reveal=False, search=""):
    b = {"narration": te, "narration_roman": roman, "chapter": ch, "visual_type": "ai_image"}
    if scene:
        b["scene"] = scene
        b["visual"] = f"{scene['type']} graphic scene"
    else:
        b["shots"] = shots
        first = shots[0]
        b["visual"] = (first.get("still") or {}).get("subject") or f"real archive picture: {first['search']}"
    q = search or next((s["search"] for s in (shots or []) if s.get("search")), "")
    b["search"] = q.split("#")[0] if q and len(q.split("#")[0]) <= 80 else "Mohenjo-daro ruins"
    if callout:
        b["callout"] = callout
    if reveal:
        b["reveal"] = True
    KEY[key] = len(BEATS)
    BEATS.append(b)


# ======================= CHAPTER 0: the ten letters =======================
B("hook", "మట్టిలో పది పెద్ద అక్షరాలు బయటపడ్డాయి. ఒక పురాతన నగరం గేటు దగ్గరే.",
  "Mattilo padhi pedda aksharaalu bayatapaddaayi. Oka puraathana nagaram gate dhaggare.", 0,
  [ai("a ruined stone city gateway of cut sandstone blocks at dawn, ten large white stone letters half buried in the sand before it",
      "the first light falling on the white letters lying in the dust", DH_SET, weather="light dry wind carrying fine sand",
      light="low warm dawn light from the side", camera="wide shot, 28 mm lens, low angle close to the ground",
      details="white gypsum letter shapes, worn stone steps, fine sand drifting", avoid="readable words, modern signs",
      label="DHOLAVIRA", clip=clip("dawn light rests on a ruined stone gateway, white stone shapes lie in the sand before it.",
                                   "fine sand drifts slowly across the white shapes in the wind.",
                                   "the sand keeps drifting, nothing else moves, the light stays steady to the end."),
      hero=True)])
B("size", "ఒక్కో అక్షరం, ఒక అడుగు కంటే ఎత్తు. జిప్సం అనే తెల్లటి ఖనిజంతో చేసినవి.",
  "Okko aksharam, oka adugu kante etthu. Gypsum ane thellati khanijamtho chesinavi.", 0,
  [ph("sign", motion="pan_right"),
   ai("one large white gypsum letter shape lying on dark earth, about thirty-six centimetres tall, beside a measuring stick",
      "an excavator's measuring stick laid beside the white shape", DH_SET, camera="top-down close-up, 50 mm lens",
      details="chalky white surface, tiny cracks, brown soil grains, wooden measuring stick with black marks",
      avoid="readable writing", cue="జిప్సం")], callout="10 SIGNS")
B("asi", "ఆర్కియాలజికల్ సర్వే ఆఫ్ ఇండియా రిపోర్ట్ లోనే ఈ మాట ఉంది. మీరే చదవండి.",
  "Archaeological Survey of India report lone ee maata undhi. Meere chadhavandi.", 0,
  scene=doc("Excavations: Dholavira", "Archaeological Survey of India, excavation page: " + SRC["asi_dh"], "10 BIG LETTERS",
            ["The north gate is also remarkable for yielding a spectacularly large inscription made up of 10 unusually big "
             "Harappan letters which were surely inlaid on a wooden board since decayed"],
            ["a spectacularly large inscription made up of 10 unusually big Harappan letters"]), search=F["dheast"])
B("board", "అవి ఒకప్పుడు చెక్క బోర్డు మీద, గేటు పైన మెరిసేవి... దూరం నుంచే కనిపించేలా.",
  "Avi okappudu chekka board meedha, gate paina merisevi... dhooram nunche kanipinchelaa.", 0,
  [ai("a tall stone city gateway with a long wooden board above the door, ten white letter shapes inlaid on it",
      "the white letters catching the morning sun, seen from far down the road", DH_SET, people=TOWNS,
      light="bright morning sun", camera="long shot from far away, 85 mm lens", details="wooden board, white inlay, stone gate towers",
      avoid="readable words, Latin letters", label="CITY SIGNBOARD", label_te="నగరం బోర్డు")], reveal=True)
B("highway", "అంటే, ఇది ఒక నగరం బోర్డు. మన హైవే మీద, ఊరి పేరు బోర్డు లాగా.",
  "Ante, idhi oka nagaram board. Mana highway meedha, ooru peru board laaga.", 0,
  [ph("dheast", motion="zoom_out")])
B("noone", "కానీ ఆ బోర్డు మీద ఏం రాసుందో, ఈ రోజుకీ ఒక్కరికీ తెలీదు.",
  "Kaani aa board meedha em raasundho, ee rojukee okkarikee theleedhu.", 0,
  [ph("sign", 30, motion="zoom_in")])
B("builders", "వాటిని రాసిన మనుషులు, నాలుగున్నర వేల ఏళ్ళ క్రితం, పెద్ద పెద్ద నగరాలు కట్టారు.",
  "Vaatini raasina manushulu, naalugunnara vela ella kritham, pedda pedda nagaraalu kattaaru.", 0,
  scene={"type": "map", "map": {"pins": [{"lonlat": HAR, "label": "Harappa", "at": 0.6},
                                         {"lonlat": MD, "label": "Mohenjo-daro", "at": 1.4},
                                         {"lonlat": DH, "label": "Dholavira", "at": 2.2}],
                                "focus": [[66.0, 22.5], [76.5, 32.0]]}}, search=F["md"])
B("drains0", "రోడ్ల పక్కన డ్రైనేజ్. ఇంటింటికీ స్నానాల గది. ఊరంతా బావులు.",
  "Roadla pakkana drainage. Intintikee snaanaala gadhi. Oorantha baavulu.", 0,
  [ai("a straight ancient street of baked brick with a covered brick drain running along its side",
      "a quiet morning in the street before anyone is awake", MD_SET, light="soft early morning light",
      camera="eye-level shot down the street, 35 mm lens", details="brick drain covers, doorways, a clay pot by a door"),
   ph("mdother", motion="zoom_in", cue="బావులు")])
B("silent", "తర్వాత... ఆ నగరాలు నెమ్మదిగా నిశ్శబ్దం అయిపోయాయి.",
  "Tharvaatha... aa nagaraalu nemmadhigaa nishabdham aipoyaayi.", 0,
  [ai("an empty ancient brick street at dusk, doorways open and dark, dry leaves on the ground",
      "the street long after its people have left", MD_SET, weather="still dusty air", light="fading orange dusk light",
      camera="wide shot, 28 mm lens, low angle", details="cracked brick, sand piled in corners, an abandoned clay pot",
      clip=clip("an empty brick street at dusk, doorways dark and open.",
                "a few dry leaves roll slowly along the ground in a light wind.",
                "the leaves settle, the street stays empty, the light stays steady to the end."))])
B("three_q", "ఎందుకు? వాళ్ళు ఎవరు? ఆ పది అక్షరాల్లో ఏముంది?",
  "Endhuku? Vaallu evaru? Aa padhi aksharaallo emundhi?", 0,
  [ph("seals", motion="zoom_in")])
B("promise", "ఈ మూడు ప్రశ్నలకీ సైన్స్ ఇప్పటిదాకా ఏం కనిపెట్టిందో, వీడియో చివరికి మీ దగ్గర ఉంటుంది.",
  "Ee moodu prashnalakee science ippatidhaakaa em kanipettindho, video chivariki mee dhaggara untundhi.", 0,
  scene={"type": "checklist", "checklist": {"title": "THREE QUESTIONS", "items": [
      {"text": "నగరాలు ఎందుకు ఖాళీ అయ్యాయి?", "ok": False, "at": 0.8},
      {"text": "వాళ్ళు ఎవరు?", "ok": False, "at": 2.2},
      {"text": "ఆ పది అక్షరాల్లో ఏముంది?", "ok": False, "at": 3.6}]}}, search=F["unicorn"])
B("humble", "నిజం చెప్పాలంటే, నాకూ అన్ని జవాబులు తెలీవు. రండి, కలిసి తెలుసుకుందాం.",
  "Nijam cheppaalante, naakoo anni javaabulu theleevu. Randi, kalisi thelusukundhaam.", 0,
  [ph("mdstupa", motion="pan_right")])
B("rail0", "ఈ కథ ఒక రైలు పట్టాల దగ్గర మొదలవుతుంది.",
  "Ee katha oka railu pattaala dhaggara modhalavuthundhi.", 0,
  [ai("an old steam-era railway track running straight across a flat dusty plain, broken red bricks packed under the sleepers",
      "an empty track in the afternoon heat", "the flat plain of Punjab in the 19th century, scattered trees, a low earth mound far away",
      light="hard afternoon sun", camera="low angle along the rails, 24 mm lens",
      details="wooden sleepers, iron rails, broken red brick ballast, dry grass", avoid="trains, people")])

# ======================= CHAPTER 1: a city under the rails =======================
B("ballast", "ఒక రైల్వే లైన్ కడుతున్నారు. పట్టాల కింద పరచడానికి, గట్టి ఇటుక ముక్కలు కావాలి.",
  "Oka railway line kaduthunnaaru. Pattaala kindha parachadaaniki, gatti itika mukkalu kaavaali.", 1,
  [ai("workers carrying baskets of broken red bricks on their heads beside a half-built railway embankment",
      "the bricks being tipped out between the wooden sleepers", "the plain of Punjab in the 1850s, a new railway embankment, dusty ground",
      people="Punjabi labourers of the 1850s in white turbans and dhotis, seen from behind and far away",
      light="dusty afternoon sun", camera="wide shot, 35 mm lens", details="woven baskets, wooden sleepers, brick dust",
      label="RAILWAY", label_te="రైల్వే లైన్")])
B("mound", "దగ్గర్లో ఒక పెద్ద మట్టి దిబ్బ ఉంది. దాని నిండా, కాల్చిన ఇటుకలే.",
  "Dhaggarlo oka pedda matti dhibba undhi. Dhaani nindaa, kaalchina itukale.", 1,
  [ph("harmounds", motion="pan_left"),
   ai("a close view of an eroded earth mound with old baked bricks sticking out of its side",
      "bricks showing where rain has washed the soil away", "a low earth mound on the Punjab plain, dry grass, a few trees",
      camera="close-up, 50 mm lens", details="worn red-brown bricks in neat layers, cracked soil", cue="కాల్చిన")])
B("dug", "ఇంకేం... తవ్వి తవ్వి, ఆ ఇటుకల్ని బండ్లకెత్తి తీసుకెళ్ళిపోయారు.",
  "Inkem... thavvi thavvi, aa itukalni bandlaketthi theesukellipoyaaru.", 1,
  [ai("bullock carts loaded high with old red bricks rolling away from a broken earth mound",
      "a line of carts leaving a dug-out mound in a cloud of dust", "the plain of Punjab in the 1850s, cart tracks, dry fields",
      people="carters in white turbans seen from behind and far away", weather="dusty haze", light="hazy afternoon light",
      camera="wide shot, 35 mm lens", details="wooden cart wheels, bullocks, piles of bricks, dust")])
B("harappa", "దాని పేరు, హరప్పా. ఇప్పుడు పాకిస్తాన్ లోని పంజాబ్ లో ఉంది.",
  "Dhaani peru, Harappa. Ippudu Pakistan loni Punjab lo undhi.", 1,
  [ph("hargranary", motion="zoom_out")], search=F["hargranary"])
B("100mi", "ఎంత ఇటుక పోయిందో తెలుసా? దిమ్మతిరిగే లెక్క. దాదాపు వంద మైళ్ళ రైలు పట్టాలకు సరిపోయింది.",
  "Entha itika poyindho thelusaa? Dhimmathirige lekka. Dhaadhaapu vandha mailla railu pattaalaku saripoyindhi.", 1,
  scene={"type": "map", "map": {"pins": [{"lonlat": [74.3587, 31.5204], "label": "Lahore", "at": 0.4},
                                         {"lonlat": HAR, "label": "Harappa", "at": 1.0},
                                         {"lonlat": [71.5249, 30.1575], "label": "Multan", "at": 1.6}],
                                "routes": [{"from": [74.3587, 31.5204], "to": [71.5249, 30.1575], "at": 2.2,
                                            "color": "#F59E0B", "dashed": True}],
                                "focus": [[70.8, 29.6], [75.0, 32.0]]}}, callout="~100 MILES", search=F["harmounds"])
B("warangal", "అంటే, హైదరాబాద్ నుంచి దాదాపు వరంగల్ దాకా... పట్టాల కింద, ఒక పురాతన నగరం.",
  "Ante, Hyderabad nunchi dhaadhaapu Warangal dhaakaa... pattaala kindha, oka puraathana nagaram.", 1,
  [ai("a long railway line stretching to the horizon across a flat plain, its ballast made of old red bricks",
      "the rails vanishing into the distance", "flat Indian plain, telegraph-free 19th-century line, a few trees",
      light="golden late afternoon", camera="very wide shot, 24 mm lens, rails leading to the horizon",
      details="red brick ballast, wooden sleepers, long shadows", avoid="trains, people")], reveal=True)
B("cunning_doc", "ఈ లెక్క రాసింది, ఆర్కియాలజికల్ సర్వే అధికారి, అలెగ్జాండర్ కన్నింగ్‌హామ్.",
  "Ee lekka raasindhi, Archaeological Survey adhikaari, Alexander Cunningham.", 1,
  scene=doc("Archaeological Survey of India, Report for the year 1872-73, Vol. V (1875)",
            "A. Cunningham, ASI Reports Vol. V, p. 106-107 (archive.org): " + SRC["cunningham"], "100 MILES OF BALLAST",
            ["they have more than sufficed to furnish brick ballast for about 100 miles of the"],
            ["more than sufficed to furnish brick ballast for about 100 miles"]), search=F["cunningham"])
B("cleared", "ఆయన అక్కడ తవ్వినప్పుడు, పై పొర మొత్తం రైల్వే కాంట్రాక్టర్లు ఖాళీ చేసేశారు.",
  "Aayana akkada thavvinappudu, pai pora motham railway contractorlu khaali chesesaaru.", 1,
  [ph("cunningham", motion="zoom_in"), ph("harsketch", 10, motion="pan_left", cue="కాంట్రాక్టర్లు")])
B("sketches", "మిగిలిన కొన్ని రాతి పనిముట్లు, కుండ ముక్కలకు మాత్రం, ఆయన బొమ్మలు గీసి పెట్టారు.",
  "Migilina konni raathi panimuttlu, kunda mukkalaku maathram, aayana bommalu geesi pettaaru.", 1,
  [ai("old pencil sketches of stone blades and broken clay pots on yellowed report pages, a small chert blade lying beside them",
      "the drawings and the real blade side by side", OFFICE, light="warm lamp light", camera="close-up from above, 50 mm lens",
      details="pencil lines, yellowed paper, cream-coloured stone blade, pottery shard", avoid="readable words")])
B("seal", "హరప్పాలో ఒక నల్ల రాతి సీల్ దొరికింది. మేజర్ క్లార్క్ అనే ఆఫీసర్ దగ్గర ఉండేది.",
  "Harappalo oka nalla raathi seal dhorikindhi. Major Clark ane officer dhaggara undedhi.", 1,
  [ai("a small square black stone seal lying on an open notebook on a wooden desk beside an oil lamp",
      "the seal under the lamp light, a pencil beside it", OFFICE, light="warm flickering oil lamp light at night",
      camera="close-up, 85 mm lens, slightly from above", details="square seal with a carved bull, faded ink sketches, brass lamp",
      avoid="readable writing on the paper",
      clip=clip("a small black stone seal lies on an open notebook beside a brass oil lamp.",
                "the lamp flame flickers gently, its light moves softly across the carved seal.",
                "the flame keeps flickering, the seal stays still, the light stays warm to the end.",
                physics="only the flame and its light move", sound="a quiet room, a faint ticking clock"),
      label="THE FIRST SEAL", label_te="మొదటి సీల్")])
B("bull", "దాని మీద మూపురం లేని ఎద్దు బొమ్మ. పైన, ఆరు వింత గుర్తులు.",
  "Dhaani meedha moopuram leni eddhu bomma. Paina, aaru vintha gurthulu.", 1,
  [ph("kolkata", motion="zoom_in")])
B("notindian", "కన్నింగ్‌హామ్ రాసిన మాట ఇది: ఇవి ఇండియన్ అక్షరాలు కానే కావు.",
  "Cunningham raasina maata idhi: ivi Indian aksharaalu kaane kaavu.", 1,
  scene=doc("Archaeological Survey of India, Report for the year 1872-73, Vol. V (1875)",
            "A. Cunningham, ASI Reports Vol. V, p. 108 (archive.org): " + SRC["cunningham"], "\"NOT INDIAN LETTERS\"",
            ["They are certainly not Indian letters; and as the bull which accompanies them is without a hump, I conclude that the seal is foreign to India."],
            ["I conclude that the seal is foreign to India."]), search=F["kolkata"])
B("foreign", "ఎద్దుకు మూపురం లేదు కాబట్టి, ఈ సీల్ విదేశీది... అని తేల్చేశారు.",
  "Eddhuku moopuram ledhu kaabatti, ee seal videshidhi... ani thelchesaaru.", 1,
  [ai("a 19th-century hand holding a pen over an open report book, beside a small square stone seal",
      "the pen stopping over the page", OFFICE, people="only a man's hand in a dark 1870s coat sleeve, no face",
      light="warm lamp light", camera="close-up, 85 mm lens", details="ink pot, steel pen nib, square seal, yellowed paper",
      avoid="readable words")], reveal=True)
B("wrong", "లెక్క తప్పింది. ఆయన చేతిలో ఉన్నది, ఈ నేల మీదే పుట్టిన రాత. మరి అది ఎవరిది?",
  "Lekka thappindhi. Aayana chethilo unnadhi, ee nela meedhe puttina raatha. Mari adhi evaridhi?", 1,
  [ph("script", motion="pan_right")])
B("70yrs", "తర్వాత దాదాపు డెబ్బై ఏళ్ళు, ఆ దిబ్బని ఎవరూ పట్టించుకోలేదు.",
  "Tharvaatha dhaadhaapu debbai ellu, aa dhibbani evaru pattinchukoledhu.", 1,
  [ph("harmounds", 40, motion="zoom_out")])
B("sahni", "నైంటీన్ ట్వంటీ వన్ లో, దయా రామ్ సాహ్నీ హరప్పాలో సరైన తవ్వకం మొదలుపెట్టారు.",
  "Nineteen twenty one lo, Daya Ram Sahni Harappalo saraina thavvakam modhalupettaaru.", 1,
  [ph("sahni", motion="zoom_in"), ph("hargranary", 30, motion="pan_left", cue="తవ్వకం")])
B("banerji", "మరుసటి ఏడాది, సింధ్ లో, రాఖల్ దాస్ బెనర్జీ ఇంకో దిబ్బ తవ్వారు.",
  "Marusati edaadhi, Sindh lo, Rakhal Das Banerji inko dhibba thavvaaru.", 1,
  [ph("banerji", motion="zoom_in"), ph("md1924", motion="pan_right", cue="దిబ్బ")])
B("mdname", "మొహెంజొదారో అనే ఆ దిబ్బలో కూడా, అవే సీల్స్, అవే గుర్తులు.",
  "Mohenjodaro ane aa dhibbalo kooda, ave seals, ave gurthulu.", 1,
  [ph("mdruins", motion="zoom_in"), ph("seals", 35, motion="zoom_in", cue="సీల్స్")])
B("twocity", "రెండు ఊర్లకీ మధ్య చాలా దూరం. కానీ ఒకే రకం వస్తువులు, ఒకే రకం రాత.",
  "Rendu oorlakee madhya chaalaa dhooram. Kaani oke rakam vasthuvulu, oke rakam raatha.", 1,
  scene={"type": "map", "map": {"pins": [{"lonlat": HAR, "label": "Harappa", "at": 0.5},
                                         {"lonlat": MD, "label": "Mohenjo-daro", "at": 1.5}],
                                "routes": [{"from": HAR, "to": MD, "at": 2.2, "color": "#38BDF8", "dashed": True}],
                                "focus": [[66.5, 26.0], [75.5, 32.0]]}}, search=F["mdruins"])
B("marshall", "నైంటీన్ ట్వంటీ ఫోర్, సెప్టెంబర్ ట్వంటీ. లండన్ పత్రికలో, జాన్ మార్షల్ ఒక ప్రకటన చేశారు.",
  "Nineteen twenty four, September twenty. London pathrikalo, John Marshall oka prakatana chesaaru.", 1,
  [ph("marshall", motion="zoom_in"),
   ai("a folded 1920s London illustrated newspaper lying on a desk next to a magnifying glass and old photographs of brick ruins",
      "the newspaper just opened at a page of ruin photographs", "a 1920s office in London, wooden desk, window light",
      light="soft grey window light", camera="close-up from above, 50 mm lens",
      details="newsprint texture, black-and-white photographs, magnifying glass", avoid="readable headlines, real newspaper logos",
      cue="పత్రికలో")])
B("unknown", "ప్రపంచానికి తెలీని, ఒక కొత్త నాగరికత దొరికింది.",
  "Prapanchaaniki theleeni, oka kottha naagarikatha dhorikindhi.", 1,
  [ph("mdsindh", motion="pan_left")], callout="SEPT 20, 1924")
B("maurya", "అప్పటిదాకా, మన చరిత్ర మౌర్యుల దగ్గర మొదలవుతుంది అనుకునేవాళ్ళు.",
  "Appatidhaakaa, mana charithra Mauryula dhaggara modhalavuthundhi anukunevaallu.", 1,
  [ai("a tall carved sandstone pillar of the Maurya age standing alone in a green field",
      "the pillar in calm morning light", "north Indian plain, polished sandstone pillar, green grass, a few trees",
      light="calm morning light", camera="medium wide shot, 50 mm lens, eye level",
      details="polished stone surface, lotus capital, dew on grass", avoid="readable inscriptions, people")])
B("2000yrs", "ఒక్క దెబ్బతో, మన చరిత్ర రెండు వేల ఏళ్ళకు పైగా వెనక్కి వెళ్ళిపోయింది.",
  "Okka dhebbatho, mana charithra rendu vela ellaku paigaa venakki vellipoyindhi.", 1,
  scene={"type": "checklist", "checklist": {"title": "OUR HISTORY BEGAN...", "items": [
      {"text": "మౌర్యులు, దాదాపు 2,300 ఏళ్ళ క్రితం", "ok": False, "at": 0.6},
      {"text": "సింధు నగరాలు, దాదాపు 4,500 ఏళ్ళ క్రితం", "ok": True, "at": 2.0}]}}, search=F["md1924"], reveal=True)

# ======================= CHAPTER 2: a city without a king =======================
B("enter", "సరే, ఆ నగరం లోపల ఏముంది? రండి, మొహెంజొదారో వీధుల్లోకి వెళ్దాం.",
  "Sare, aa nagaram lopala emundhi? Randi, Mohenjodaro veedhulloki veldhaam.", 2,
  [ai("a busy straight street of baked brick houses in the morning, people walking, a covered drain along the side",
      "townspeople starting their day in the street", MD_SET, people=TOWNS, light="warm morning sun",
      camera="eye-level shot down the street, 35 mm lens", details="clay water pots, brick doorways, a bullock cart far away",
      label="MOHENJO-DARO")])
B("grid", "వీధులు చాలా పద్ధతిగా ఉన్నాయి. పక్కా ప్లాన్ తో గీసిన గ్రిడ్ లా.",
  "Veedhulu chaalaa paddhathigaa unnaayi. Pakkaa plan tho geesina grid laa.", 2,
  [ph("md", motion="zoom_out"),
   ai("an aerial view of an ancient brick city laid out in straight blocks, streets crossing at right angles",
      "the city seen from high above at noon", MD_SET, light="clear noon sun", camera="high aerial view, 35 mm lens, looking down",
      details="flat brick roofs, straight streets, courtyards", avoid="modern roads", cue="గ్రిడ్")])
B("acres", "ఊరంతా దాదాపు రెండు వందల యాభై ఎకరాలు. అంటే, వందకు పైగా ఫుట్‌బాల్ గ్రౌండ్లు.",
  "Oorantha dhaadhaapu rendu vandhala yaabhai ekaraalu. Ante, vandhaku paigaa football groundlu.", 2,
  scene={"type": "checklist", "checklist": {"title": "MOHENJO-DARO", "items": [
      {"text": "250 ఎకరాలు", "ok": True, "at": 0.8},
      {"text": "వందకు పైగా ఫుట్‌బాల్ గ్రౌండ్లు", "ok": True, "at": 2.6}]}}, callout="250 ACRES", search=F["mdstupa"])
B("storey", "ఇళ్ళు కాల్చిన ఇటుకలతో కట్టారు. ఇటుక మెట్లు చూస్తే, పైన ఇంకో అంతస్తు కూడా ఉండేది.",
  "Illu kaalchina itukalatho kattaaru. Itika mettlu choosthe, paina inko anthasthu kooda undedhi.", 2,
  [ph("mdruins", 25, motion="pan_left"),
   ai("a narrow brick staircase inside an ancient brick house leading up to a flat roof",
      "sunlight falling down the steps", MD_SET, light="warm light from above", camera="medium shot, 35 mm lens, looking up",
      details="worn brick steps, plastered mud walls", cue="మెట్లు")])
B("bathing", "దాదాపు ప్రతి ఇంట్లో, స్నానం చేసే చోటు. దాని నుంచి నీళ్ళు పోయే డ్రైన్.",
  "Dhaadhaapu prathi intlo, snaanam chese chotu. Dhaani nunchi neellu poye drain.", 2,
  [ai("a small bathing floor of fitted bricks inside an ancient house, a clay water jar, a channel leading out through the wall",
      "water from a jar running into the brick channel", MD_SET, light="soft light from a small window",
      camera="close medium shot, 35 mm lens", details="sloping brick floor, clay jar, wet bricks", label="BATHROOM", label_te="స్నానాల గది"),
   ph("gb3", 60, motion="zoom_in", cue="డ్రైన్")])
B("streetdrain", "వీధుల్లో కూడా, నీళ్ళు పోవడానికి డ్రైన్లు ఉండేవి.",
  "Veedhullo kooda, neellu povadaaniki drainlu undevi.", 2,
  [ai("a long covered brick drain along an ancient street, some cover bricks lifted to show the channel",
      "morning light along the drain line", MD_SET, light="low morning light", camera="low angle along the drain, 24 mm lens",
      details="cover bricks, channel, swept street",
      clip=clip("a long covered brick drain runs along an empty ancient street in morning light.",
                "thin dust drifts slowly across the cover bricks.",
                "the dust settles, nothing else moves, the light stays steady to the end."))])
B("wells", "ఇంకో విషయం. కాస్త పెద్ద ఇళ్ళకు, సొంత బావులు ఉండేవి.",
  "Inko vishayam. Kaastha pedda illaku, sontha baavulu undevi.", 2,
  [ph("mdother", 20, motion="zoom_in")])
B("think", "ఆలోచించండి. నాలుగున్నర వేల ఏళ్ళ క్రితం, ఇంట్లోనే బావి, స్నానాల గది. ఇది మామూలు విషయం కాదు.",
  "Aalochinchandi. Naalugunnara vela ella kritham, intlone baavi, snaanaala gadhi. Idhi maamoolu vishayam kaadhu.", 2,
  [ai("a round brick well in the courtyard of an ancient house, a rope and a clay pot on its rim",
      "water in the well catching the light", MD_SET, light="soft daylight", camera="medium shot, 35 mm lens, slightly from above",
      details="round brick lining, rope marks on the rim, clay pot",
      clip=clip("a round brick well in a quiet courtyard, a clay pot rests on its rim.",
                "the water deep inside the well ripples gently and catches the light.",
                "the ripples fade slowly, the light stays steady to the end.",
                physics="only the water surface moves", sound="a soft drip of water"))])
B("marshall_doc", "జాన్ మార్షల్ ఏం రాశారో చూడండి. ఆ కాలంలో ప్రపంచంలో ఇంకెక్కడా లేని సౌకర్యం అట.",
  "John Marshall em raashaaro choodandi. Aa kaalamlo prapanchamlo inkekkadaa leni soukaryam ata.", 2,
  scene=doc("Mohenjo-daro and the Indus Civilization, Vol. I (1931), Preface", "John Marshall, 1931 (archive.org): " + SRC["marshall"],
            "\"UNEXAMPLED\"",
            ["the ordinary townspeople enjoyed here a degree of comfort and luxury unexampled in other parts of the then civilized world."],
            ["a degree of comfort and luxury unexampled"]), search=F["gb1"])
B("mound_c", "ఇప్పుడు ఊరి మధ్యలో, ఎత్తైన దిబ్బ మీద, ఒక పెద్ద కట్టడం ఉంది.",
  "Ippudu oori madhyalo, etthaina dhibba meedha, oka pedda kattadam undhi.", 2,
  [ph("mdstupa", 40, motion="zoom_in")])
B("gb", "దాని పేరు, గ్రేట్ బాత్. ఒక పెద్ద ఈత కొలను లాంటిది.",
  "Dhaani peru, Great Bath. Oka pedda eetha kolanu laantidhi.", 2,
  [ph("gb1", motion="zoom_in"), ph("gb2", motion="pan_right", cue="కొలను")])
B("gbsize", "దాదాపు నలభై అడుగుల పొడవు, ఇరవై మూడు అడుగుల వెడల్పు, ఎనిమిది అడుగుల లోతు.",
  "Dhaadhaapu nalabhai adugula podavu, iravai moodu adugula vedalpu, enimidhi adugula lothu.", 2,
  scene={"type": "checklist", "checklist": {"title": "THE GREAT BATH", "items": [
      {"text": "39 అడుగుల పొడవు", "ok": True, "at": 0.6},
      {"text": "23 అడుగుల వెడల్పు", "ok": True, "at": 2.0},
      {"text": "8 అడుగుల లోతు", "ok": True, "at": 3.4}]}}, callout="39 x 23 FEET", search=F["gb3"])
B("bitumen", "రెండు వైపులా మెట్లు. మెట్ల మీద చెక్క, దాని కింద బిటుమెన్ అనే నల్ల తారు.",
  "Rendu vaipulaa mettlu. Mettla meedha chekka, dhaani kindha bitumen ane nalla thaaru.", 2,
  [ph("gb3", motion="zoom_in"),
   ai("a close view of ancient brick steps going down into a large empty pool, a thin black layer of tar between the bricks",
      "light falling on the steps", MD_SET, light="warm afternoon light", camera="close-up, 50 mm lens",
      details="fitted bricks, black bitumen seams, worn edges", cue="బిటుమెన్")])
B("gbwater", "పక్కనే ఒక బావి నుంచి నీళ్ళు నింపేవాళ్ళు. వాడిన నీళ్ళు, ఒక పెద్ద డ్రైన్ లోంచి బయటికి.",
  "Pakkane oka baavi nunchi neellu nimpevaallu. Vaadina neellu, oka pedda drain lonchi bayatiki.", 2,
  [ai("a large rectangular brick pool full of still water at dawn, steps at both ends, verandahs around it, mist on the water",
      "the pool just filled, morning mist rising", MD_SET, weather="cool still morning, light mist", light="soft blue dawn light",
      camera="wide shot, 28 mm lens, from one end of the pool", details="brick steps, still water, brick verandah walls",
      label="GREAT BATH",
      clip=clip("a large brick pool of still water at dawn, thin mist lies on the water.",
                "the mist drifts slowly across the water, small ripples spread from the steps.",
                "the mist keeps drifting, the light stays soft and steady to the end.",
                physics="only the mist and the water surface move", sound="birds far away, soft water"),
      hero=True)])
B("bricks_only", "ఇంత పెద్ద కట్టడంలో, ఒక్క చెక్కిన అలంకరణ కూడా లేదు. ఇటుకలు మాత్రమే, లక్షల లక్షల ఇటుకలు.",
  "Intha pedda kattadamlo, okka chekkina alankarana kooda ledhu. Itukalu maathrame, lakshala lakshala itukalu.", 2,
  [ph("gb2", 70, motion="pan_left"),
   ai("a long ancient wall of plain baked bricks in perfect courses, no carving anywhere",
      "afternoon light raking across the bricks", MD_SET, light="raking afternoon light", camera="close-up along the wall, 50 mm lens",
      details="thousands of plain bricks, thin mortar lines, worn edges", cue="ఇటుకలు")])
B("palace_q", "ఇంత పెద్ద నగరంలో, రాజభవనం ఎక్కడ? ఇదొక వింత.",
  "Intha pedda nagaramlo, raajabhavanam ekkada? Idhoka vintha.", 2,
  [ph("gb2", 30, motion="zoom_out")])
B("noking", "రాజు సమాధి లేదు. పెద్ద గుడి లేదు. రాజు ఉన్నాడని ఒక్క ఆధారం కూడా లేదు.",
  "Raaju samaadhi ledhu. Pedda gudi ledhu. Raaju unnaadani okka aadhaaram kooda ledhu.", 2,
  scene={"type": "checklist", "checklist": {"title": "MOHENJO-DARO HAS NO...", "items": [
      {"text": "రాజుల సమాధి", "ok": False, "at": 0.4},
      {"text": "పెద్ద గుడి", "ok": False, "at": 1.4},
      {"text": "రాజు ఉన్నాడని ఆధారం", "ok": False, "at": 2.6}]}}, callout="NO PALACE", search=F["mdsindh"])
B("pyramids", "అదే కాలంలో ఈజిప్ట్ లో, రాజుల కోసం పిరమిడ్లు కడుతున్నారు.",
  "Adhe kaalamlo Egypt lo, raajula kosam pyramidlu kaduthunnaaru.", 2,
  [ai("the great stone pyramids of Giza standing in the desert under a hazy sky",
      "the pyramids at late afternoon", "the Giza plateau in Egypt, desert sand", light="hazy golden late afternoon",
      camera="very wide shot, 50 mm lens", details="limestone blocks, sand dunes, heat haze", avoid="people, camels, tourists")])
B("citizens", "మార్షల్ మాటల్లో, ఇక్కడ బెస్ట్ కట్టడాలన్నీ సామాన్య జనం సౌకర్యం కోసమే.",
  "Marshall maatallo, ikkada best kattadaalannee saamaanya janam soukaryam kosame.", 2,
  [ph("md1924", 30, motion="zoom_in")])
B("priest", "ఒక చిన్న రాతి బొమ్మకు, ప్రీస్ట్ కింగ్ అని పేరు పెట్టారు.",
  "Oka chinna raathi bommaku, Priest King ani peru pettaaru.", 2,
  [ph("priest", motion="zoom_in")])
B("karachi", "ఇప్పుడు ఆ బొమ్మ, కరాచీలోని నేషనల్ మ్యూజియం ఆఫ్ పాకిస్తాన్ లో ఉంది.",
  "Ippudu aa bomma, Karachi loni National Museum of Pakistan lo undhi.", 2,
  [ai("a small ancient stone bust of a bearded man inside a glass museum case, seen from a distance in a dim gallery",
      "the case lit softly in an empty gallery", "a national museum gallery, dark walls, a single glass case",
      light="soft spotlight on the case", camera="medium wide shot, 50 mm lens", details="glass reflections, plinth, dark gallery",
      avoid="readable labels, visitors")])
B("noproof", "కానీ ఆయన పూజారో, రాజో, ఒక్క ఆధారం లేదు.",
  "Kaani aayana poojaaro, raajo, okka aadhaaram ledhu.", 2,
  [ph("priest", 35, motion="zoom_out")])
B("dancer", "నైంటీన్ ట్వంటీ సిక్స్ లో, ఇంకో చిన్న కంచు బొమ్మ దొరికింది. దాని పేరు, డాన్సింగ్ గర్ల్.",
  "Nineteen twenty six lo, inko chinna kanchu bomma dhorikindhi. Dhaani peru, Dancing Girl.", 2,
  [ph("dancer", motion="zoom_in")], callout="BRONZE, 1926")
B("bangles", "చేతి నిండా గాజులు, నడుము మీద చెయ్యి. సైజు చిన్నదే, కానీ ఆ నిలబడిన తీరులో ఒక ధీమా ఉంది.",
  "Chethi nindaa gaajulu, nadumu meedha cheyyi. Size chinnadhe, kaani aa nilabadina theerulo oka dheemaa undhi.", 2,
  [ph("dancer", 30, motion="zoom_out")])
B("faceless", "గ్రెగరీ పోసెల్ అనే నిపుణుడు ఒక మాట అన్నారు... ఈ నగరానికి ముఖమే లేదు.",
  "Gregory Possehl ane nipunudu oka maata annaaru... ee nagaraaniki mukhame ledhu.", 2,
  scene=doc("Rediscovering the lost city of Mohenjo Daro", "National Geographic: " + SRC["natgeo"], "\"PRETTY FACELESS\"",
            ["\"It's pretty faceless,\" says Indus expert Gregory Possehl of the University of Pennsylvania in Philadelphia.",
             "There's no obvious central seat of government or evidence of a king or queen."],
            ["\"It's pretty faceless,\""]), search=F["mdruins"], reveal=True)
B("who_ran", "మరి ఈ ఊరిని ఎవరు నడిపారు? ఇది ఇప్పటికీ తేలని ప్రశ్న.",
  "Mari ee oorini evaru nadipaaru? Idhi ippatikee theleni prashna.", 2,
  [ai("an empty brick lane in an ancient city at evening, long shadows, one open doorway",
      "the lane emptied at sunset", MD_SET, light="long low sunset light", camera="eye-level shot, 50 mm lens",
      details="brick walls, deep shadows, dust in the air")])

# ======================= CHAPTER 3: the script nobody can read =======================
B("answer_in", "జవాబు వాళ్ళ రాతలోనే ఉండొచ్చు. కానీ చిక్కు ఏంటంటే...",
  "Javaabu vaalla raathalone undochu. Kaani chikku entante...", 3,
  [ph("unicorn", motion="zoom_in")])
B("tiny", "ఈ రాత చాలావరకు, ఒక పోస్టల్ స్టాంప్ అంత చిన్న సీల్స్ మీదే ఉంది.",
  "Ee raatha chaalaavaraku, oka postal stamp antha chinna seals meedhe undhi.", 3,
  [ph("susa", motion="pan_right"),
   ai("a small square carved stone seal held between a thumb and a finger, a carved animal and a row of signs on it",
      "the seal turned to the light", "a museum study room, plain grey cloth background", people="only a hand, no face",
      light="soft side light", camera="macro close-up, 100 mm lens", details="carved steatite, tiny chips, fingerprint ridges",
      avoid="readable modern writing", cue="సీల్స్")])
B("five", "ఒక్కో రాతలో, సగటున ఐదే ఐదు గుర్తులు.",
  "Okko raathalo, sagatuna aidhe aidhu gurthulu.", 3,
  [ph("seals", 15, motion="zoom_in")], callout="~5 SIGNS")
B("animal", "చాలా సీల్స్ మీద, కింద ఒక జంతువు బొమ్మ. పైన, ఒక వరుస గుర్తులు.",
  "Chaalaa seals meedha, kindha oka janthuvu bomma. Paina, oka varusa gurthulu.", 3,
  [ai("a row of small square carved stone seals on dark cloth, each with an animal below and a short row of signs above",
      "the seals laid out for study", "a museum study room, dark cloth", light="soft side light",
      camera="close-up from above, 50 mm lens", details="carved bulls and rhinoceros shapes, chipped edges, cream stone",
      avoid="readable modern writing, labels")])
B("ten", "పది గుర్తులు దాటిన రాతలు, మొత్తం కలిపి యాభై కూడా లేవు.",
  "Padhi gurthulu dhaatina raathalu, motham kalipi yaabhai kooda levu.", 3,
  [ph("figs", motion="zoom_in")])
B("hssc_doc", "అంటే, ఒక వాట్సాప్ మెసేజ్ కంటే చిన్న ముక్కలు. వాటితో ఒక భాషని కనిపెట్టాలి.",
  "Ante, oka WhatsApp message kante chinna mukkalu. Vaatitho oka bhaashani kanipettaali.", 3,
  scene=doc("The semantic scope of the Indus inscriptions (Humanities and Social Sciences Communications, 2023)",
            "Nature portfolio journal: " + SRC["hssc"], "VERY SHORT TEXTS",
            ["the briefness of ISC inscriptions (average length around five signs, less than 50 inscription-lines contain ten or more signs)"],
            ["average length around five signs"]), search=F["unicorn"])
B("bilingual", "ఇంకో తెలిసిన భాష పక్కనే, ఇదే రాత ఉన్న ఒక్క వస్తువు దొరికినా చాలు.",
  "Inko thelisina bhaasha pakkane, idhe raatha unna okka vasthuvu dhorikinaa chaalu.", 3,
  [ai("an ancient carved stone tablet half buried in sand with two different kinds of carved signs side by side",
      "an imagined find, the tablet catching the light", "a desert excavation pit, sand walls, brushes",
      light="soft afternoon light", camera="close-up, 50 mm lens", details="carved stone, sand grains, a soft brush",
      avoid="readable real script, Latin letters")])
B("rosetta", "రోసెట్టా స్టోన్ లాంటి అలాంటి వస్తువు, ఇప్పటివరకూ ఒక్కటీ దొరకలేదు.",
  "Rosetta Stone laantii alaantii vasthuvu, ippativarakoo okkatee dhorakaledhu.", 3,
  [ph("seals", 70, motion="pan_left")])
B("language", "వాళ్ళు ఏ భాష మాట్లాడారో కూడా, ఎవరికీ పక్కాగా తెలీదు.",
  "Vaallu e bhaasha maatlaadaaro kooda, evarikee pakkaagaa theleedhu.", 3,
  [ai("an Indus craftsman's work table with a half-carved stone seal and a small bronze tool",
      "the seal left unfinished on the table", "an ancient workshop in a brick house, around 2500 BCE",
      light="warm light from a doorway", camera="close-up, 50 mm lens", details="stone chips, bronze graver, clay lamp",
      avoid="readable writing, people")])
B("100tries", "వంద ఏళ్ళు దాటింది. ఎంతో మంది ఎన్నో రకాలుగా ప్రయత్నించారు.",
  "Vandha ellu dhaatindhi. Entho mandhi enno rakaalugaa prayathninchaaru.", 3,
  [ph("kolkata", 30, motion="zoom_in")], callout="100 YEARS UNREAD")
B("experts", "ఆర్కియాలజిస్టులు, భాషా నిపుణులు, కంప్యూటర్ ఎక్స్‌పర్ట్స్... అందరికీ చుక్కలు కనిపించాయి.",
  "Archaeologistlu, bhaashaa nipunulu, computer experts... andharikee chukkalu kanipinchaayi.", 3,
  [ai("a dim study table covered with photographs of small square seals, a notebook full of sketched signs and a laptop",
      "late at night, the lamp still on", "a modern research room, bookshelves in the dark", light="warm desk lamp light",
      camera="close medium shot from above, 35 mm lens", details="seal photographs, pencil sketches, coffee cup",
      avoid="readable screen text, people")])
B("prize_doc", "ట్వంటీ ట్వంటీ ఫైవ్ లో, తమిళనాడు ప్రభుత్వం ఒక ఆఫర్ ప్రకటించింది.",
  "Twenty twenty five lo, Tamil Nadu prabhuthvam oka offer prakatinchindhi.", 3,
  scene=doc("Stalin announces $1 mn prize for deciphering Indus Valley script",
            SRC["tribune_prize"], "$1 MILLION PRIZE",
            ["This announcement was made during the inaugural ceremony of the International Seminar on the Centenary of the Discovery of the Indus Valley Civilisation, held at the Government Museum at Egmore on Sunday."],
            ["International Seminar on the Centenary of the Discovery of the Indus Valley Civilisation"],
            style="news", outlet="The Tribune", date="6 Jan 2025"), search=F["script"])
B("million", "ఈ రాతని చదివి చూపిస్తే, ఒక మిలియన్ డాలర్లు. అంటే, దాదాపు ఎనిమిదిన్నర కోట్ల రూపాయలు.",
  "Ee raathani chadhivi choopisthe, oka million dollarlu. Ante, dhaadhaapu enimidhinnara kotla roopaayalu.", 3,
  [ph("unicorn", 70, motion="zoom_out")], callout="$1 MILLION")
B("open", "ప్రైజ్ డబ్బు ఇంకా ఎవరికీ రాలేదు. ఛాలెంజ్ ఇప్పటికీ ఓపెన్ గానే ఉంది.",
  "Prize dabbu inkaa evarikee raaledhu. Challenge ippatikee open gaane undhi.", 3,
  [ph("sign", 60, motion="pan_left")])
B("yourguess", "మీరు ఈ సీల్ చూస్తే, మొదట ఏ గుర్తుని ఏమనుకుంటారు? కామెంట్ లో రాయండి.",
  "Meeru ee seal choosthe, modhata e gurthuni emanukuntaaru? Comment lo raayandi.", 3,
  [ph("kolkata", 60, motion="zoom_in")])

# ======================= CHAPTER 4: who were they? =======================
B("who", "రాత చదవలేం. మరి ఈ మనుషులు ఎవరో, ఎలా తెలుసుకోవాలి?",
  "Raatha chadhavalem. Mari ee manushulu evaro, elaa thelusukovaali?", 4,
  [ai("a row of small clay figurines and toy carts from an ancient city laid out on a museum table",
      "the figures under soft museum light", "a museum study room, grey cloth", light="soft museum light",
      camera="medium close-up, 50 mm lens", details="red terracotta, tiny wheels, worn surfaces", avoid="people, labels")])
B("grave", "జవాబు ఒక పాత సమాధిలో దొరికింది. హర్యానాలోని రాఖీగఢీలో.",
  "Javaabu oka paatha samaadhilo dhorikindhi. Haryanaaloni Rakhigarhilo.", 4,
  [ph("rakhi", motion="pan_right")], search=F["rakhi"])
B("largest", "తెలిసినంతవరకూ, ఈ నాగరికతలో అదే అతి పెద్ద టౌన్.",
  "Thelisinanthavarakoo, ee naagarikathalo adhe athi pedda town.", 4,
  scene={"type": "map", "map": {"pins": [{"lonlat": HAR, "label": "Harappa", "at": 0.3},
                                         {"lonlat": MD, "label": "Mohenjo-daro", "at": 0.8},
                                         {"lonlat": RAKHI, "label": "Rakhigarhi", "at": 1.4},
                                         {"lonlat": DH, "label": "Dholavira", "at": 2.0},
                                         {"lonlat": LOTHAL, "label": "Lothal", "at": 2.5}],
                                "focus": [[66.0, 21.5], [78.5, 32.5]]}}, search=F["rakhi"])
B("61", "సైంటిస్ట్స్ అక్కడి సమాధుల నుంచి, అరవై ఒక్క శాంపిల్స్ లో డీఎన్ఏ కోసం వెతికారు.",
  "Scientists akkadi samaadhula nunchi, aravai okka samples lo DNA kosam vethikaaru.", 4,
  [ai("a scientist in a white lab suit and mask working at a clean laboratory bench with small sample tubes",
      "the sample tubes lined up under bright lab light", "a modern ancient-DNA clean laboratory, white walls, steel bench",
      people="one lab worker in a full white suit, mask and hood, face hidden", light="bright clean white light",
      camera="medium shot, 35 mm lens", details="sample tubes, gloves, pipettes", avoid="bones, skulls")], callout="61 SAMPLES")
B("one", "అరవై ఒక్కటిలో, ఒక్కదాంట్లోనే, కొంచెం డీఎన్ఏ దొరికింది. ఒక స్త్రీది.",
  "Aravai okkatilo, okkadhaantlone, konchem DNA dhorikindhi. Oka sthreedhi.", 4,
  [ai("a single small sample tube held up in a gloved hand against bright lab light",
      "the one sample that worked", "a modern clean laboratory", people="only a gloved hand",
      light="bright white light", camera="macro close-up, 100 mm lens", details="clear tube, white label without writing, blue glove",
      avoid="bones, skulls, readable labels")], reveal=True)
B("era", "నాలుగు నుంచి ఐదు వేల ఏళ్ళ క్రితం, ఆ స్త్రీని అక్కడ సమాధి చేశారు.",
  "Naalugu nunchi aidhu vela ella kritham, aa sthreeni akkada samaadhi chesaaru.", 4,
  [ph("rakhi", 40, motion="zoom_in")])
B("ancestors", "ఆమె పూర్వీకులు, ఈ నగరాల కంటే వేల ఏళ్ళ ముందునుంచే, దక్షిణ ఆసియాలో ఉన్నారని డేటా చెప్తోంది.",
  "Aame poorveekulu, ee nagaraala kante vela ella mundhununche, dhakshina Aasiyaalo unnaarani data chepthondhi.", 4,
  [ai("a wide green river plain of north India at dawn with a small village of mud huts and grazing cattle",
      "dawn over the plain long before the cities", "north Indian river plain thousands of years ago, mud huts, trees",
      people="villagers seen very small and far away", weather="morning mist", light="soft dawn light",
      camera="very wide shot, 35 mm lens", details="thatched roofs, cattle, river bend")])
B("onegenome", "ఒక్క మనిషి డీఎన్ఏ తో, అందరి కథా తేలిపోదు. కానీ ఇది మొదటి సాక్ష్యం.",
  "Okka manishi DNA tho, andhari kathaa thelipodhu. Kaani idhi modhati saakshyam.", 4,
  [ph("figs", 40, motion="zoom_out")])
B("notalone", "ఇంకో విషయం పక్కా. వీళ్ళు ఒంటరిగా బతకలేదు.",
  "Inko vishayam pakkaa. Veellu ontarigaa bathakaledhu.", 4,
  [ph("lothaldock", motion="pan_left")])
B("trade", "వీళ్ళ సరుకులు, మెసొపొటేమియా దాకా వెళ్ళాయి. అంటే, ఇప్పటి ఇరాక్.",
  "Veella sarukulu, Mesopotamia dhaakaa vellaayi. Ante, ippati Iraq.", 4,
  scene={"type": "map", "map": {"pins": [{"lonlat": LOTHAL, "label": "Lothal", "at": 0.4},
                                         {"lonlat": MD, "label": "Mohenjo-daro", "at": 0.8},
                                         {"lonlat": UR, "label": "Mesopotamia (Ur)", "at": 2.0}],
                                "routes": [{"from": MD, "to": UR, "at": 2.4, "color": "#F59E0B", "dashed": True}],
                                "focus": [[44.0, 20.0], [74.0, 33.5]]}, "world": True}, search=F["lothaldock"])
B("beads", "కార్నేలియన్ పూసలు, బంగారు పూసలు, దంతం... ఆ సిటీ సంపదకి ఇవే గుర్తులు.",
  "Carnelian poosalu, bangaaru poosalu, dhantham... aa city sampadhaki ive gurthulu.", 4,
  [ph("beads", motion="zoom_in")])
B("akkad", "మెసొపొటేమియా ఊర్లలో, హరప్పా వస్తువులు చాలా దొరికాయని, మార్టిమర్ వీలర్ రాశారు.",
  "Mesopotamia oorlalo, Harappa vasthuvulu chaalaa dhorikaayani, Mortimer Wheeler raashaaru.", 4,
  [ph("susa", 50, motion="zoom_out")])
B("weights", "సీల్స్, తూకం రాళ్ళు చూస్తే, వ్యాపారం చాలా పద్ధతిగా నడిచిందని అర్థమవుతుంది.",
  "Seals, thookam raallu choosthe, vyaapaaram chaalaa paddhathigaa nadichindhani arthamavuthundhi.", 4,
  [ph("weights", motion="zoom_in")])
B("gujarat", "ఇప్పుడు గుజరాత్ కి వెళ్దాం. మొదట్లో చెప్పిన ఆ బోర్డు ఉన్న నగరం, ధోలావీరా.",
  "Ippudu Gujarat ki veldhaam. Modhatlo cheppina aa board unna nagaram, Dholavira.", 4,
  [ph("dh_1", motion="zoom_in")])
B("khadir", "ఉప్పు ఎడారి మధ్యలో, ఖదీర్ అనే దీవి మీద ఉంది.",
  "Uppu edaari madhyalo, Khadir ane dheevi meedha undhi.", 4,
  scene={"type": "map", "map": {"pins": [{"lonlat": DH, "label": "Dholavira (Khadir island)", "at": 0.8}],
                                "focus": [[68.8, 23.0], [71.6, 24.6]]}}, search=F["rann"])
B("water_less", "అక్కడ మంచి నీళ్ళు చాలా తక్కువ. అందుకే వాళ్ళు ఒక తెలివైన ప్లాన్ వేశారు.",
  "Akkada manchi neellu chaalaa thakkuva. Andhuke vaallu oka thelivaina plan veshaaru.", 4,
  [ai("dry cracked earth on a rocky island at the edge of a white salt flat, a few thorny bushes",
      "the heat of noon over the dry island", "the Khadir island in the Rann of Kutch, Gujarat, rocky ground, salt flat beyond",
      weather="hot dry air, heat haze", light="harsh white noon light", camera="wide shot, 24 mm lens, low angle",
      details="cracked mud, thorny bushes, white salt crust", avoid="people, animals")])
B("16res", "ఊరి చుట్టూ, పదహారు నీటి రిజర్వాయర్లు కట్టారు.",
  "Oori chuttoo, padhahaaru neeti reservoirlu kattaaru.", 4,
  [ph("dh1", motion="zoom_in"), ph("dh24", motion="pan_left", cue="రిజర్వాయర్లు")], callout="16 RESERVOIRS")
B("ponds", "ఈ రిజర్వాయర్లు చూస్తే, మన ఊరి చెరువుల ప్లాన్ గుర్తొస్తుంది. కానీ ఇవి రాతితో కట్టినవి.",
  "Ee reservoirlu choosthe, mana oori cheruvula plan gurthosthundhi. Kaani ivi raathitho kattinavi.", 4,
  [ph("dh1", 50, motion="pan_right")])
B("checkdams", "చెక్ డ్యామ్ లు, కాలువలు కట్టి, వర్షం నీటిని దాచుకున్నారు.",
  "Check damlu, kaaluvalu katti, varsham neetini dhaachukunnaaru.", 4,
  [ph("dhwell", motion="zoom_in"),
   ai("rainwater flowing along a stone channel into a large stone reservoir with steps, in an ancient city",
      "the first monsoon rain filling the reservoir", DH_SET, weather="light rain", light="grey monsoon light",
      camera="medium wide shot, 35 mm lens", details="cut stone blocks, steps, flowing water, wet stone", cue="కాలువలు")])
B("unesco", "ట్వంటీ ట్వంటీ వన్ లో, యునెస్కో ధోలావీరాని వరల్డ్ హెరిటేజ్ సైట్ గా ప్రకటించింది.",
  "Twenty twenty one lo, UNESCO Dholaviraani World Heritage site gaa prakatinchindhi.", 4,
  [ph("dh", motion="zoom_out")], callout="UNESCO, 2021")
B("whathappened", "అంత తెలివైన మనుషులు... మరి ఏమైపోయారు?",
  "Antha thelivaina manushulu... mari emaipoyaaru?", 4,
  [ph("rann", motion="zoom_out")])

# ======================= CHAPTER 5: why the cities emptied =======================
B("skeletons", "మొహెంజొదారో ఆఖరి పొరల్లో, కొందరి అస్థిపంజరాలు దొరికాయి.",
  "Mohenjodaro aakhari porallo, kondhari asthipanjaraalu dhorikaayi.", 5,
  [ph("md", 60, motion="zoom_in")])
B("wheeler1947", "నైంటీన్ ఫార్టీ సెవెన్ లో, మార్టిమర్ వీలర్ అనే ఆర్కియాలజిస్ట్ ఒక పెద్ద ఆరోపణ చేశారు.",
  "Nineteen forty seven lo, Mortimer Wheeler ane archaeologist oka pedda aaropana chesaaru.", 5,
  [ai("an old 1940s archaeology report lying open on a field table beside a trowel and a hat",
      "the report open at a page of notes, wind turning nothing", "an excavation camp in the 1940s, canvas tent, brick ruins behind",
      light="hot afternoon light", camera="close-up from above, 50 mm lens", details="typed pages, trowel, khaki sun hat",
      avoid="readable words, people")])
B("wheeler_doc", "ఆయన రాసిన మాట ఇది. చివరి రోజుల్లో, అక్కడ మనుషుల్ని ఊచకోత కోసినట్టు కనిపిస్తోందని.",
  "Aayana raasina maata idhi. Chivari rojullo, akkada manushulni oochakotha kosinattu kanipisthondhani.", 5,
  scene=doc("Harappa 1946: the defences and cemetery R 37, Ancient India No. 3 (1947)",
            "R. E. M. Wheeler, Ancient India No. 3, ASI 1947 (archive.org): " + SRC["wheeler"], "\"INDRA STANDS ACCUSED\"",
            ["It may be no mere chance that at a late period of Mohenjo-daro men, women and children appear to have been massacred there."],
            ["appear to have been massacred there"]), search=F["md1924"])
B("indra", "ఆధారాలను బట్టి, ఇంద్రుడే దోషి... అని రాశారు.",
  "Aadhaaraalanu batti, Indrudé dhoshi... ani raashaaru.", 5,
  [ai("dark storm clouds gathering low over the brick ruins of an ancient city",
      "the sky darkening over the empty city", MD_SET, weather="gathering storm clouds, no rain yet",
      light="dim grey storm light", camera="wide shot, 24 mm lens, low angle", details="brick walls, dark clouds, dust",
      avoid="lightning bolts, fire, gods, people", label="INDRA ACCUSED", label_te="ఇంద్రుడే దోషి?")], reveal=True)
B("twist", "కానీ తర్వాత, కథ అడ్డం తిరిగింది.",
  "Kaani tharvaatha, katha addam thirigindhi.", 5,
  [ph("mdruins", 80, motion="zoom_in")])
B("cause", "ఈ రోజు చాలా మంది సైంటిస్ట్స్, ఒక్క దాడి కంటే, ఇంకో కారణం వైపు చూస్తున్నారు.",
  "Ee roju chaalaa mandhi scientists, okka dhaadi kante, inko kaaranam vaipu choosthunnaaru.", 5,
  [ph("harmounds", 70, motion="pan_right")])
B("sky", "కారణం ఆకాశంలోనే ఉంది. వర్షాలు తగ్గిపోయాయి.",
  "Kaaranam aakaashamlone undhi. Varshaalu thaggipoyaayi.", 5,
  [ai("a cloudless pale sky over dry cracked fields and a thin empty river bed",
      "noon heat, no cloud anywhere", "the northwest Indian plain thousands of years ago, dry fields, dead trees",
      weather="hot dry air, no clouds", light="harsh white sunlight", camera="wide shot, 24 mm lens, low angle",
      details="cracked mud, dry stalks, dust",
      clip=clip("a cloudless pale sky over dry cracked fields and an empty river bed.",
                "a light hot wind lifts thin dust slowly across the cracked ground.",
                "the dust drifts away, the light stays harsh and steady to the end."),
      hero=True)], reveal=True)
B("kotla", "హర్యానాలో, కోట్లా దహర్ అనే ఒక పాత సరస్సు ఉంది.",
  "Haryanaalo, Kotla Dahar ane oka paatha sarassu undhi.", 5,
  [ai("a shallow seasonal lake in a flat plain of Haryana, reeds at the edge, half dry",
      "a quiet morning at the lake", "flat plain of Haryana, low trees, reeds", weather="still humid air",
      light="soft morning light", camera="wide shot, 35 mm lens", details="mud banks, reeds, shallow water", avoid="people")])
B("snails", "కేంబ్రిడ్జ్ సైంటిస్ట్స్, ఆ సరస్సు అడుగున పాతుకుపోయిన, చిన్న నత్త గుల్లలు సేకరించారు.",
  "Cambridge scientists, aa sarassu aduguna paathukupoyina, chinna nattha gullalu sekarinchaaru.", 5,
  [ai("a handful of tiny spiral snail shells on a researcher's palm, mud still on them",
      "the shells just taken from a sediment core", "a field camp beside a dry lake bed", people="only a hand",
      light="soft daylight", camera="macro close-up, 100 mm lens", details="tiny pointed spiral shells, grey mud",
      label="SNAIL SHELLS", label_te="నత్త గుల్లలు")])
B("shells_record", "ఈ చిన్న గుల్లల్లో, అప్పటి నీళ్ళ లెక్క దాగి ఉంది.",
  "Ee chinna gullallo, appati neella lekka dhaagi undhi.", 5,
  [ai("a long sediment core cut open on a laboratory table, layers of grey and brown mud with tiny shells",
      "a researcher's tool pointing at one layer", "a university earth-science laboratory",
      people="only a gloved hand", light="even lab light", camera="close-up, 50 mm lens",
      details="mud layers, tiny shells, measuring tape", avoid="readable labels")])
B("cam_doc", "నాలుగు వేల వంద ఏళ్ళ క్రితం, రుతుపవనం ఒక్కసారిగా బలహీనపడింది.",
  "Naalugu vela vandha ella kritham, ruthupavanam okkasaarigaa balaheenapadindhi.", 5,
  scene=doc("Decline of Bronze Age 'megacities' linked to climate change", "University of Cambridge: " + SRC["cam_2014"],
            "4,100 YEARS AGO",
            ["Scientists have demonstrated that an abrupt weakening of the summer monsoon affected northwest India 4,100 years ago."],
            ["an abrupt weakening of the summer monsoon"]), search=F["harmounds"])
B("200yrs", "అలా దాదాపు రెండు వందల ఏళ్ళు, మామూలు వర్షాలు సరిగ్గా రాలేదు.",
  "Alaa dhaadhaapu rendu vandhala ellu, maamoolu varshaalu sariggaa raaledhu.", 5,
  [ph("hargranary", 60, motion="zoom_out")], callout="~200 YEARS")
B("plusminus", "అయితే ఈ తేదీల్లో, వంద ఏళ్ళు అటూ ఇటూ తేడా ఉండొచ్చు. ఆ టీమ్ సైంటిస్టే ఈ మాట చెప్పారు.",
  "Aithe ee thedheello, vandha ellu atoo itoo thedaa undochu. Aa team scientiste ee maata cheppaaru.", 5,
  [ph("harsketch", 50, motion="zoom_in")])
B("egypt", "దాదాపు అదే కాలంలో, ఈజిప్ట్, గ్రీస్, మెసొపొటేమియా పతనాలకు కూడా, ఒక పెద్ద కరువే కారణం అంటున్నారు.",
  "Dhaadhaapu adhe kaalamlo, Egypt, Greece, Mesopotamia pathanaalaku kooda, oka pedda karuve kaaranam antunnaaru.", 5,
  [ai("a dry riverbank in an ancient desert land with empty clay storage jars and a dead palm tree",
      "midday heat over the empty jars", "an ancient river valley in a desert, mud-brick walls far away",
      weather="hot dry wind", light="harsh white noon light", camera="wide shot, 35 mm lens", details="cracked mud, empty jars, dry palm",
      avoid="people, pyramids, text")])
B("generations", "ఊహించండి. దాదాపు ఎనిమిది తరాలు. తాత నుంచి మునిమనవడి దాకా, కరువే.",
  "Oohinchandi. Dhaadhaapu enimidhi tharaalu. Thaatha nunchi munimanavadi dhaakaa, karuve.", 5,
  [ai("an old farmer and a small boy standing at the edge of a dry field, looking at an empty sky",
      "both looking up, waiting for rain", "a village field in northwest India thousands of years ago, dry soil",
      people="an old man in a plain cotton wrap and a boy of eight, seen from behind, faces not visible",
      light="hot hazy light", camera="medium wide shot from behind, 50 mm lens", details="cracked soil, dry stalks, clay pot")])
B("cave", "హిమాలయాల్లో, పిథోరాగఢ్ దగ్గర ఒక గుహలోని రాతి స్తంభం, ఇంకో కథ చెప్పింది.",
  "Himaalayaallo, Pithoragarh dhaggara oka guhaloni raathi sthambham, inko katha cheppindhi.", 5,
  [ai("a tall stalagmite rising from the floor of a dark limestone cave, lit by a single headlamp beam",
      "water dripping on the top of the stalagmite", "a limestone cave in the Himalayan foothills of Uttarakhand",
      light="one steady headlamp beam in darkness", camera="medium shot, 35 mm lens, low angle",
      details="wet limestone, growth rings, drops of water", avoid="people, glowing crystals, fantasy light",
      label="STALAGMITE", label_te="గుహ రాతి స్తంభం")])
B("3droughts", "మూడు పెద్ద కరువులు. ఒక్కోటి ఇరవై ఐదు నుంచి తొంభై ఏళ్ళు.",
  "Moodu pedda karuvulu. Okkoti iravai aidhu nunchi thombhai ellu.", 5,
  scene={"type": "checklist", "checklist": {"title": "THREE DROUGHTS", "items": [
      {"text": "కరువు 1", "ok": False, "at": 0.5}, {"text": "కరువు 2", "ok": False, "at": 1.5},
      {"text": "కరువు 3: 25 నుంచి 90 ఏళ్ళ మధ్య", "ok": False, "at": 2.5}]}}, callout="25-90 YEARS EACH", search=F["dh24"])
B("third", "మూడో కరువు అయితే, ఒక తరం దాటిపోయేంత పొడవు.",
  "Moodo karuvu aithe, oka tharam dhaatipoyentha podavu.", 5,
  [ph("dh_1", 50, motion="pan_left")])
B("died_q", "మరి జనం ఏం చేశారు? అందరూ చనిపోయారా?",
  "Mari janam em chesaaru? Andharoo chanipoyaaraa?", 5,
  [ai("an empty ancient brick house with its door open to a dusty street, a clay pot left on the step",
      "the house just left behind", MD_SET, light="flat dusty light", camera="medium shot, 35 mm lens",
      details="open wooden door, clay pot, sand on the threshold")])
B("no_twist", "లేదు. ఇదే ఈ కథలో అసలు ట్విస్ట్.",
  "Ledhu. Idhe ee kathalo asalu twist.", 5,
  [ph("gb3", 30, motion="zoom_out")], reveal=True)
B("villages", "పెద్ద నగరాలు నెమ్మదిగా ఖాళీ అయ్యాయి. జనం, తూర్పు వైపు చిన్న చిన్న పల్లెలకు వెళ్ళిపోయారు.",
  "Pedda nagaraalu nemmadhigaa khaali ayyaayi. Janam, thoorpu vaipu chinna chinna pallelaku vellipoyaaru.", 5,
  [ai("a small line of families walking east along a dirt track with bullocks and bundles, an ancient brick city far behind them",
      "the families leaving at sunrise", "the northwest Indian plain around 1900 BCE, a dirt track, trees",
      people="families of Indus people in plain cotton wraps carrying bundles and pots, seen from behind and far away",
      light="low sunrise light", camera="wide shot, 35 mm lens", details="bullocks, bundles on heads, dust from the track"),
   ai("a small village of mud huts beside a river, smoke from a cooking fire, fields around",
      "evening in the new village", "a river plain further east in north India, around 1900 BCE",
      people="villagers small in the distance", light="warm evening light", camera="wide shot, 35 mm lens",
      details="thatched mud huts, cattle pen, green fields", cue="పల్లెలకు")], callout="CITIES -> VILLAGES")
B("slowly", "ఒక్క రాత్రిలో కాదు. ఎన్నో తరాల పాటు, మెల్లగా.",
  "Okka raathrilo kaadhu. Enno tharaala paatu, mellagaa.", 5,
  [ph("mdsindh", 75, motion="zoom_in")])
B("1500bc", "క్రీస్తు పూర్వం దాదాపు పదిహేను వందల నాటికి, పెద్ద నగరాలన్నీ చిన్నవయ్యాయి, లేదా ఖాళీ అయ్యాయి.",
  "Kreesthu poorvam dhaadhaapu padhihenu vandhala naatiki, pedda nagaraalannee chinnavayyaayi, ledhaa khaali ayyaayi.", 5,
  scene=doc("Decline of Bronze Age 'megacities' linked to climate change", "University of Cambridge: " + SRC["cam_2014"],
            "SHRANK OR ABANDONED",
            ["But, by the mid 2nd millennium BC, all of the great urban centres had dramatically reduced in size or been abandoned."],
            ["dramatically reduced in size or been abandoned"]), search=F["md1924"])
B("adapt", "వాళ్ళు చేతులు ముడుచుకుని కూర్చోలేదు. కొత్త పరిస్థితికి అలవాటు పడటానికి ప్రయత్నించారు.",
  "Vaallu chethulu mudusukuni koorcholedhu. Kottha paristhithiki alavaatu padataaniki prayathninchaaru.", 5,
  [ai("Indus farmers planting a field of millet in dry ground with wooden digging sticks",
      "the first seeds going into the dry earth", "a village field in northwest India around 2000 BCE",
      people="two farmers in plain cotton wraps, seen from behind", light="morning light", camera="medium wide shot, 35 mm lens",
      details="wooden digging sticks, seed basket, dry soil")])
B("notone", "కానీ కరువు ఒక్కటే కారణం అని, ఎవరూ పక్కాగా చెప్పలేరు.",
  "Kaani karuvu okkate kaaranam ani, evaroo pakkaagaa cheppaleru.", 5,
  [ph("dheast", 40, motion="zoom_in")])
B("river", "జోనథన్ కెనోయర్ అనే నిపుణుడి ప్రకారం, సింధు నది దారి మారింది. దాంతో వ్యాపారం దెబ్బతింది.",
  "Jonathan Kenoyer ane nipunudi prakaaram, Sindhu nadhi dhaari maarindhi. Dhaanthoo vyaapaaram dhebbathindhi.", 5,
  [ai("a wide river seen from above, its old dry channel curving away beside the new flowing one",
      "two channels side by side, one dry and one full", "the Indus river plain in Sindh, sandbanks, fields",
      light="soft afternoon light", camera="high aerial view, 35 mm lens", details="sandbanks, dry riverbed, green strip along water",
      avoid="maps, text")])
B("possehl", "కానీ నది దారి మారడం, మొత్తం నాగరికత పతనాన్ని వివరించదు, అని గ్రెగరీ పోసెల్ అన్నారు.",
  "Kaani nadhi dhaari maaradam, motham naagarikatha pathanaanni vivarinchadhu, ani Gregory Possehl annaaru.", 5,
  [ph("harmounds", 20, motion="zoom_out")])
B("verdict", "ఒక్క మాటలో, కరువు బలమైన అనుమానితుడు. కానీ తీర్పు ఇంకా రాలేదు.",
  "Okka maatalo, karuvu balamaina anumaanithudu. Kaani theerpu inkaa raaledhu.", 5,
  scene={"type": "checklist", "checklist": {"title": "WHAT ENDED THE CITIES?", "items": [
      {"text": "వర్షాలు తగ్గడం: బలమైన ఆధారాలు", "ok": True, "at": 0.6},
      {"text": "నది దారి మారడం: కొందరి వాదన", "ok": True, "at": 2.0},
      {"text": "ఒక్క పెద్ద దాడి: ఆధారం బలహీనం", "ok": False, "at": 3.4}]}}, search=F["mdstupa"])
B("nobody", "పోసెల్ మాటల్లో, దీని వెనక ఏముందో ఎవరికీ తెలీదు. మరి మీ అంచనా ఏంటి?",
  "Possehl maatallo, dheeni venaka emundho evarikee theleedhu. Mari mee anchanaa enti?", 5,
  [ph("mdstupa", 70, motion="zoom_out")])

# ======================= CHAPTER 6: the last question =======================
B("backgate", "సరే, ఇప్పుడు మళ్ళీ ఆ గేటు దగ్గరికి వెళ్దాం.",
  "Sare, ippudu malli aa gate dhaggariki veldhaam.", 6,
  [ph("dheast", 75, motion="zoom_out")])
B("decayed", "చెక్క బోర్డు ఎప్పుడో పాడైపోయింది. తెల్లటి అక్షరాలు మాత్రం మిగిలాయి.",
  "Chekka board eppudo paadaipoyindhi. Thellati aksharaalu maathram migilaayi.", 6,
  [ph("sign", 85, motion="zoom_in")])
B("name_q", "ఆ బోర్డు, ఊరి పేరా? ఒక దేవుడి పేరా? ఎవరి పేరు?",
  "Aa board, oori peraa? Oka dhevudi peraa? Evari peru?", 6,
  scene={"type": "checklist", "checklist": {"title": "WHAT DO THE 10 SIGNS SAY?", "items": [
      {"text": "ఊరి పేరా?", "ok": False, "at": 0.5},
      {"text": "దేవుడి పేరా?", "ok": False, "at": 1.5},
      {"text": "ఇంకెవరి పేరైనానా?", "ok": False, "at": 2.5}]}}, search=F["dh"])
B("kingname", "రాజే లేని నగరంలో, రాజు పేరు ఉంటుందా?",
  "Raaje leni nagaramlo, raaju peru untundhaa?", 6,
  [ph("dh24", 75, motion="pan_right")])
B("change", "ఈ పది అక్షరాలు చదివే రోజు, ఈ మొత్తం కథే మారిపోవచ్చు.",
  "Ee padhi aksharaalu chadhive roju, ee motham kathe maaripovachu.", 6,
  [ph("seals", 50, motion="zoom_out")])
B("didnt_vanish", "ఒక విషయం మాత్రం పక్కా. ఈ మనుషులు మాయం కాలేదు.",
  "Oka vishayam maathram pakkaa. Ee manushulu maayam kaaledhu.", 6,
  [ph("figs", 70, motion="zoom_in")])
B("fought", "కరువుతో పోరాడారు. ఊర్లు మార్చారు. బతకడానికి దారి వెతుక్కున్నారు.",
  "Karuvutho poraadaaru. Oorlu maarchaaru. Bathakadaaniki dhaari vethukkunnaaru.", 6,
  [ai("a family walking along a riverbank at sunset with a bullock carrying their belongings",
      "the family walking on toward a new home", "a river plain in north India around 1900 BCE",
      people="a family in plain cotton wraps seen from behind, small in the frame", light="warm sunset light",
      camera="wide shot, 50 mm lens", details="bullock, bundles, river reflections")])
B("today", "వాళ్ళ వారసులు... బహుశా ఈ నేల మీదే, మనలోనే ఉన్నారేమో.",
  "Vaalla vaarasulu... bahushaa ee nela meedhe, manalone unnaaremo.", 6,
  [ph("lothaldock", 50, motion="zoom_out")])
B("comment", "ఆ బోర్డు మీద ఏం రాసుంటుందని మీ ఊహ? కామెంట్ లో రాయండి.",
  "Aa board meedha em raasuntundhani mee ooha? Comment lo raayandi.", 6,
  [ph("sign", 15, motion="pan_left")])
B("subscribe", "ప్రపంచం మర్చిపోయిన ఇలాంటి నిజమైన కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham marchipoyina ilaanti nijamaina kathala kosam, subscribe chesukondi.", 6,
  [ph("gb1", 40, motion="zoom_out")])
B("end", "నాలుగు వేల ఏళ్ళుగా, ఆ పది అక్షరాలు ఎదురుచూస్తున్నాయి... ఎవరైనా చదువుతారని.",
  "Naalugu vela ellugaa, aa padhi aksharaalu edhuruchoosthunnaayi... evaraina chadhuvuthaarani.", 6,
  [ai("a ruined stone city gateway at sunset on a dry island, the white salt desert glowing orange beyond it",
      "the last light on the old gate", DH_SET, weather="calm warm evening air", light="low orange sunset light",
      camera="wide shot, 28 mm lens, low angle", details="cut sandstone blocks, long shadows, salt flat",
      avoid="readable words, people",
      clip=clip("a ruined stone gateway at sunset, the salt desert beyond it.",
                "the sunset light slowly deepens on the stone, a little sand drifts past.",
                "the light keeps deepening slowly, nothing else moves, it stays steady to the end."),
      hero=True)])


def k(*keys):
    return [KEY[x] for x in keys]


CLAIMS = [
    {"claim": "Dholavira's north gate yielded a very large inscription of 10 big Indus signs, once inlaid on a wooden board that has decayed; the Ministry of Culture describes the 10 gypsum signs as about 36 cm tall each, the board nearly three metres long, the largest known Indus inscription.",
     "beats": k("hook", "size", "asi", "board", "decayed"), "status": "fact",
     "sources": [SRC["asi_dh"], SRC["bt_sign"]],
     "quote": "The north gate is also remarkable for yielding a spectacularly large inscription made up of 10 unusually big Harappan letters which were surely inlaid on a wooden board since decayed but fairly determinable for its size and shape"},
    {"claim": "The Indus script, mostly on tiny seals, sealings and tablets, is still undeciphered: inscriptions average about five signs, fewer than 50 lines have ten or more signs, no bilingual (Rosetta-type) object exists, and the underlying language is uncertain.",
     "beats": k("noone", "tiny", "five", "animal", "ten", "hssc_doc", "bilingual", "rosetta", "language"), "status": "fact",
     "sources": [SRC["hssc"], SRC["scroll"]],
     "quote": "the briefness of ISC inscriptions (average length around five signs, less than 50 inscription-lines contain ten or more signs); uncertainties about ISC’s underlying language(s)"},
    {"claim": "In January 2025, at the seminar marking 100 years since the discovery of the Indus civilisation, the Tamil Nadu Chief Minister announced a $1 million (about Rs 8.5 crore) prize for deciphering the Indus script; a century of attempts by archaeologists, linguists and computer experts has not deciphered it.",
     "beats": k("100tries", "experts", "prize_doc", "million", "open"), "status": "fact",
     "sources": [SRC["tribune_prize"], SRC["smithsonian"], SRC["scroll"]],
     "quote": "Tamil Nadu Chief Minister MK Stalin has announced a prize of one million US dollars for archaeologists who can decipher and provide a coherent understanding of the Indus Valley Civilisation scirpt."},
    {"claim": "The Harappa mounds were dug for railway ballast (from 1856); Cunningham wrote that their bricks sufficed for about 100 miles of the Lahore and Multan Railway and that contractors had cleared the surface.",
     "beats": k("ballast", "mound", "dug", "harappa", "100mi", "warangal", "cunning_doc", "cleared", "sketches"), "status": "fact",
     "sources": [SRC["cunningham"], SRC["doam_har"]],
     "quote": "in 1856 a British road-engineer, named William Bounton ruthlessly dug down these precious remains in search of brick-ballast for a railway line"},
    {"claim": "Cunningham described a black stone seal from Harappa belonging to Major Clark, with a humpless bull and six characters unknown to him; he decided they were not Indian letters and that the seal was foreign to India.",
     "beats": k("seal", "bull", "notindian", "foreign", "wrong"), "status": "fact",
     "sources": [SRC["cunningham"], SRC["doam_har"]],
     "quote": "They are certainly not Indian letters; and as the bull which accompanies them is without a hump, I conclude that the seal is foreign to India."},
    {"claim": "After that Harappa stayed unattended for about seventy years until regular excavation began in January 1921 (Daya Ram Sahni); R. D. Banerji dug Mohenjo-daro from 1922, and the same seals were found at both.",
     "beats": k("70yrs", "sahni", "banerji", "mdname", "twocity"), "status": "fact",
     "sources": [SRC["doam_har"], SRC["marshall"], SRC["tribune"]],
     "quote": "The site remained un-attended for the next seventy years when again in January 1921, regular excavations were started by the Archaeological Survey of India and the true significance of the ruins was recognized."},
    {"claim": "On 20 September 1924 John Marshall announced the discovery of Harappa and Mohenjo-daro in the Illustrated London News; before that the Mauryas marked the beginning of Indian history, and the civilisation had been entirely unknown.",
     "beats": k("marshall", "unknown", "maurya", "2000yrs"), "status": "fact",
     "sources": [SRC["tribune"], SRC["natgeo"], SRC["marshall"]],
     "quote": "A hundred years ago, on September 20, 1924, John Marshall, the then Director-General of the Archaeological Survey of India (ASI), wrote in the Illustrated London News announcing to the world the discovery of Harappa in western Punjab and Mohenjodaro in Sindh."},
    {"claim": "The Indus cities flourished about 2500-1900 BC (about 4,500 years ago), spread across today's Pakistan and northwest India into Gujarat, and traded with Mesopotamia.",
     "beats": k("builders", "trade", "think"), "status": "fact",
     "sources": [SRC["natgeo"], SRC["sarkar"], SRC["cam_2014"]],
     "quote": "This mysterious culture emerged nearly 4,500 years ago and thrived for a thousand years, profiting from the fertile lands of the Indus River floodplain and trade with nearby Mesopotamia."},
    {"claim": "Mohenjo-daro had a well-planned street grid and drainage, covered about 250 acres, wells throughout the city and a bathing area and drain in nearly every house; streets had drains and brick stairs show upper storeys.",
     "beats": k("drains0", "grid", "acres", "storey", "bathing", "streetdrain"), "status": "fact",
     "sources": [SRC["natgeo"], SRC["doam_md"]],
     "quote": "Wells were found throughout the city, and nearly every house contained a bathing area and drainage system."},
    {"claim": "Most buildings of any size at Mohenjo-daro had their own wells, and Marshall wrote that its townspeople enjoyed comfort unexampled in the then civilised world.",
     "beats": k("wells", "think", "marshall_doc"), "status": "fact",
     "sources": [SRC["marshall"], SRC["natgeo"]],
     "quote": "the ordinary townspeople enjoyed here a degree of comfort and luxury unexampled in other parts of the then civilized world."},
    {"claim": "The Great Bath on the high mound: a pool about 39 x 23 feet, sunk about 8 feet, with steps at both ends lined with timber bedded in bitumen, filled from a well and drained through a large covered drain.",
     "beats": k("mound_c", "gb", "gbsize", "bitumen", "gbwater", "bricks_only"), "status": "fact",
     "sources": [SRC["marshall"], SRC["natgeo"], SRC["doam_md"]],
     "quote": "a large swimming-bath, some 39 feet long by 23 feet broad and sunk about 8 feet below the paving of the court"},
    {"claim": "Mohenjo-daro, built at the time of the pyramids, has no palaces, grand temples or royal tombs and no evidence of a king; the 'Priest-King' statue is so called without evidence that he was a priest or king; an expert called the city 'pretty faceless'.",
     "beats": k("palace_q", "noking", "pyramids", "citizens", "priest", "karachi", "noproof", "faceless", "who_ran"), "status": "fact",
     "sources": [SRC["natgeo"], SRC["marshall"], SRC["doam_md"]],
     "quote": "There's no obvious central seat of government or evidence of a king or queen."},
    {"claim": "The first genome from the Indus civilisation: of 61 skeletal samples from Rakhigarhi (the largest known Indus town), one woman's yielded DNA; her ancestors lived in South Asia for thousands of years before the civilisation.",
     "beats": k("grave", "largest", "61", "one", "era", "ancestors", "onegenome"), "status": "fact",
     "sources": [SRC["nindia"], SRC["sciencedaily"]],
     "quote": "They painstakingly screened 61 skeletal samples excavated from graves in Rakhigarhi and were eventually able to detect a very small amount of DNA in a single sample from a woman’s remains."},
    {"claim": "Mohenjo-daro's wealth shows in carnelian, gold, lapis and ivory beads; Harappan objects were found on Akkadian (Mesopotamian) sites; seals and weights point to tightly controlled trade.",
     "beats": k("notalone", "beads", "akkad", "weights"), "status": "fact",
     "sources": [SRC["natgeo"], SRC["wheeler"]],
     "quote": "The city's wealth and stature is evident in artifacts such as ivory, lapis, carnelian, and gold beads, as well as the baked-brick city structures themselves."},
    {"claim": "Dholavira lies on the water-scarce island of Khadir in the Rann of Kutch; its people built sixteen reservoirs, check-dams and channels; UNESCO inscribed it as a World Heritage Site in July 2021.",
     "beats": k("gujarat", "khadir", "water_less", "16res", "ponds", "checkdams", "unesco"), "status": "fact",
     "sources": [SRC["hindu_dh"], SRC["ie_unesco"], SRC["asi_dh"]],
     "quote": "Sixteen reservoirs of varying sizes and designs were built around the township and a series of ducts carried water around it."},
    {"claim": "In 1947 Mortimer Wheeler suggested that men, women and children were massacred at a late period of Mohenjo-daro and wrote that 'Indra stands accused' (an Aryan attack); this invasion idea is disputed, and today's research points more to climate and other causes.",
     "beats": k("skeletons", "wheeler1947", "wheeler_doc", "indra", "twist", "cause"), "status": "disputed",
     "sources": [SRC["wheeler"], SRC["cam_2014"], SRC["natgeo"]],
     "quote": "It may be no mere chance that at a late period of Mohenjo-daro men, women and children appear to have been massacred there."},
    {"claim": "Snail shells from the ancient lake Kotla Dahar in Haryana show an abrupt weakening of the summer monsoon in northwest India 4,100 years ago; regular monsoons stopped for about 200 years (dates uncertain by about 100 years either way).",
     "beats": k("sky", "kotla", "snails", "shells_record", "cam_doc", "200yrs", "plusminus", "generations"), "status": "fact",
     "sources": [SRC["cam_2014"], SRC["nature_2014"]],
     "quote": "Scientists have demonstrated that an abrupt weakening of the summer monsoon affected northwest India 4,100 years ago."},
    {"claim": "The decline of Bronze Age civilisations in Egypt, Greece and Mesopotamia has also been attributed to a long drought that began around 2000 BC.",
     "beats": k("egypt"), "status": "fact",
     "sources": [SRC["nature_2014"], SRC["cam_2014"]],
     "quote": "The decline of Bronze-Age civilizations in Egypt, Greece and Mesopotamia has been attributed to a long-term drought that began around 2000 bc."},
    {"claim": "A small bronze statuette known as the Dancing Girl was found at Mohenjo-daro in 1926; it wears many armlets/bangles. The 'Priest-King' stone figure is in the National Museum of Pakistan, Karachi.",
     "beats": k("dancer", "bangles", "karachi"), "status": "fact",
     "sources": [SRC["natgeo"], SRC["doam_md"]],
     "quote": "A miniature bronze statuette of a nude female, known as the dancing girl, was celebrated by archaeologists when it was discovered in 1926, Kenoyer notes."},
    {"claim": "A stalagmite from a cave near Pithoragarh shows three long droughts, each lasting 25 to 90 years, in an arid period from about 4,200 years ago; the third was multi-generational.",
     "beats": k("cave", "3droughts", "third"), "status": "fact",
     "sources": [SRC["cam_2023"], SRC["nature_2014"]],
     "quote": "The research identified three protracted droughts — each lasting between 25 and 90 years — during this arid period."},
    {"claim": "The people did not simply die out: over about 200 years larger urban sites were depopulated in favour of smaller rural settlements towards the east, people adapted, and by the mid 2nd millennium BC all the great cities had shrunk or been abandoned.",
     "beats": k("died_q", "no_twist", "villages", "slowly", "1500bc", "adapt", "didnt_vanish", "fought"), "status": "fact",
     "sources": [SRC["cam_2023"], SRC["cam_2014"], SRC["nature_2014"]],
     "quote": "During this transformation, larger urban sites were depopulated in favour of smaller rural settlements towards the eastern extent of the area occupied by Indus populations."},
    {"claim": "The cause of the end is debated: no single cause is likely; Kenoyer suggests the Indus changed course, Possehl says that does not explain the whole collapse and 'nobody knows' what drove it; another study notes the settlements survived a long decline of the monsoon.",
     "beats": k("notone", "river", "possehl", "verdict", "nobody"), "status": "disputed",
     "sources": [SRC["natgeo"], SRC["cam_2014"], SRC["sarkar"]],
     "quote": "And, Possehl says, a changing river course doesn't explain the collapse of the entire Indus civilization."},
]

SHORTS = [
    {"from": KEY["hook"], "to": KEY["three_q"],
     "title": "ఎవరూ చదవలేని 10 అక్షరాల బోర్డు! | Dholavira Signboard Mystery Telugu",
     "comment": "ఊరి గేటు మీద పెట్టిన ఆ పది అక్షరాలు, ఊరి పేరా లేక ఇంకేమైనానా? మీ ఊహ ఏంటి?"},
    {"from": KEY["seal"], "to": KEY["wrong"],
     "title": "చేతిలో రహస్యం, కానీ విదేశీది అనుకున్నాడు! | Harappa First Seal Telugu",
     "comment": "మూపురం లేని ఎద్దుని చూసి విదేశీ సీల్ అనుకోవడం, మీకు సరైనదే అనిపిస్తుందా?"},
    {"from": KEY["palace_q"], "to": KEY["who_ran"],
     "title": "రాజే లేని నగరం?! | Mohenjo-daro Mystery Telugu",
     "comment": "రాజు లేకుండా ఇంత పెద్ద నగరాన్ని ఎవరు నడిపి ఉంటారు అనుకుంటున్నారు?"},
    {"from": KEY["died_q"], "to": KEY["nobody"],
     "title": "సింధు నగరాలు ఎందుకు ఖాళీ అయ్యాయి? | Indus Valley Civilization Decline Telugu",
     "comment": "రెండు వందల ఏళ్ళు వర్షాలు లేకపోతే, మీ ఊరు ఏం చేసేది?"},
]
MORE_SHORTS = [
    {"from": KEY["ballast"], "to": KEY["warangal"],
     "title": "రైలు పట్టాల కింద ఒక పురాతన నగరం! | Harappa Railway Bricks Telugu",
     "comment": "వంద మైళ్ళ పట్టాల కింద పురాతన ఇటుకలు, ఇది మీకు ఇంతకుముందు తెలుసా?"},
    {"from": KEY["enter"], "to": KEY["think"],
     "title": "4,500 ఏళ్ళ క్రితమే ఇంట్లో బాత్‌రూమ్! | Mohenjo-daro Drainage Telugu",
     "comment": "నాలుగున్నర వేల ఏళ్ళ క్రితం ఇంట్లో బావి, బాత్‌రూమ్. ఏది మిమ్మల్ని ఎక్కువ ఆశ్చర్యపరిచింది?"},
    {"from": KEY["tiny"], "to": KEY["million"],
     "title": "ఈ రాత చదివితే ఒక మిలియన్ డాలర్లు! | Indus Script Prize Telugu",
     "comment": "ఈ రాతని ఎప్పటికైనా ఎవరైనా చదువుతారని మీరు అనుకుంటున్నారా?"},
    {"from": KEY["who"], "to": KEY["onegenome"],
     "title": "61 సమాధుల్లో ఒక్కరి డీఎన్ఏ! | Rakhigarhi DNA Telugu",
     "comment": "ఒక్క స్త్రీ డీఎన్ఏ మన చరిత్ర గురించి ఇంకా ఏం చెప్పగలదు?"},
    {"from": KEY["skeletons"], "to": KEY["cause"],
     "title": "ఇంద్రుడే దోషి అన్నాడు! నిజమేనా? | Mohenjo-daro Skeletons Telugu",
     "comment": "ఒక్క దాడి వల్ల నగరాలు పోయాయా, లేక ఇంకేదైనా కారణమా? మీరేమనుకుంటున్నారు?"},
]

board = {
    "topic": "Indus Valley cities and the undeciphered Indus script",
    "focus": "mystery",
    "category": "history",
    "pick_of": "2026-12-29:indus-silent-cities",
    "angle": ("Start at Dholavira's ten-letter signboard that nobody can read; follow the railway bricks and the 'foreign' seal "
              "to the 1924 announcement; walk Mohenjo-daro (drains, Great Bath, no king); why the script is unread and the $1 "
              "million prize; who they were (Rakhigarhi DNA, trade); why the cities emptied (Wheeler's accusation, then the "
              "monsoon studies; debated); back to the ten letters."),
    "title": "4,500 ఏళ్ళ క్రితం నగరాలు... ఆ రాత ఎవరూ చదవలేదు! | Indus Valley Civilization Mystery Telugu",
    "title_b": "ఎవరూ చదవలేని 10 అక్షరాల బోర్డు?! | Dholavira Indus Script Mystery Telugu",
    "search_te": "సింధు నాగరికత, హరప్పా మొహెంజొదారో రహస్యం, సింధు లిపి",
    "thumbnail_text": "4,500 ఏళ్ళ రాత|ఎవరూ చదవలేదు?",
    "thumbnail_visual": ("a real ancient square stone seal with a carved bull and a row of strange signs, held close in museum light; "
                         "one clear mystery detail: the row of signs above the bull; plain dark background"),
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "రాజే లేని|నగరం?!", "visual": "the empty brick ruins of Mohenjo-daro with the stupa mound under a clear sky"},
        {"text": "$1 మిలియన్|ఈ రాత చదివితే?", "visual": "a row of small carved stone seals with animals and signs in a museum case"},
    ],
    "thumbnail_design": {
        "subject": ("close-up photograph of one small square ancient Indus stone seal, a carved bull facing right and a row of "
                    "carved signs above it, the whole seal inside the frame with empty space on every side, plain dark grey "
                    "background, ordinary soft museum light, natural cream and brown stone colours"),
        "subject_style": "photo",
        "scene": ("real photograph of the brick ruins of Mohenjo-daro with the rounded stupa mound in the distance, straight "
                  "brick walls in the foreground, wide angle, ordinary daylight, calm pale blue sky on the right"),
        "big": [["INDUS", "yellow"], [" SCRIPT", "white"]],
        "label": "ఈ రాత ఎవరిది?",
        "tag": "MOHENJO-DARO | 2500 BCE",
        "chips": [["100 YRS", "STILL UNREAD"], ["$1M", "PRIZE, 2025"]],
        "photos": [
            {"search": F["seals"], "title_has": "IndusValleySeals", "caption": "REAL: INDUS SEALS"},
            {"search": F["sign"], "title_has": "Ten Indus Scripts", "caption": "REAL: DHOLAVIRA SIGNS"},
        ],
    },
    "description": [
        "నాలుగున్నర వేల ఏళ్ళ క్రితం, రోడ్ల పక్కన డ్రైనేజ్, ఇంటింటికీ స్నానాల గది, ఊరంతా బావులు ఉన్న నగరాలు. హరప్పా, మొహెంజొదారో, ధోలావీరా, రాఖీగఢీ. ధోలావీరా గేటు దగ్గర దొరికిన పది పెద్ద అక్షరాల బోర్డుని ఈ రోజుకీ ఎవరూ చదవలేదు. రైలు పట్టాల కింద పోయిన ఇటుకలు, విదేశీది అనుకున్న మొదటి సీల్, గ్రేట్ బాత్, రాజు లేని నగరం.",
        "సింధు లిపి ఎందుకు చదవలేకపోతున్నాం, తమిళనాడు ప్రభుత్వం ప్రకటించిన ఒక మిలియన్ డాలర్ల ప్రైజ్, రాఖీగఢీ డీఎన్ఏ, మెసొపొటేమియాతో వ్యాపారం, మార్టిమర్ వీలర్ ఆరోపణ, రెండు వందల ఏళ్ళ కరువు స్టడీలు. నగరాలు ఎందుకు ఖాళీ అయ్యాయో నిపుణుల మధ్య ఇంకా వాదన ఉంది: ఏది రుజువైందో, ఏది అనుమానమో విడివిడిగా చెప్పాం.",
        "The Indus Valley Civilization in Telugu: Harappa, Mohenjo-daro, Dholavira and Rakhigarhi, 4,500 years ago. Why the Indus script is still undeciphered (and the $1 million prize of 2025), the Dholavira signboard, the Great Bath, a city with no king, the first Harappan genome, trade with Mesopotamia, and why the cities emptied: Wheeler's 1947 'Indra stands accused', then the monsoon and drought studies from Cambridge. The end is still debated, and the video says so. Main sources: ASI excavation report on Dholavira; A. Cunningham, ASI Report Vol. V (1875); J. Marshall, Mohenjo-daro and the Indus Civilization (1931); University of Cambridge research news (2014, 2023); Humanities and Social Sciences Communications (2023).",
    ],
    "tags": ["indus valley civilization telugu", "harappa mohenjo daro telugu", "indus script mystery", "dholavira signboard",
             "sindhu nagarikatha", "mohenjo daro great bath", "indus script decipher prize", "rakhigarhi dna",
             "harappan civilization telugu", "ancient india telugu", "indus valley decline drought", "mortimer wheeler",
             "telugu documentary", "telugu facts", "history in telugu"],
    "chapters": ["పది అక్షరాలు", "రైలు పట్టాల కింద నగరం", "రాజు లేని నగరం", "ఎవరూ చదవలేని రాత", "వాళ్ళు ఎవరు?",
                 "నగరాలు ఎందుకు ఖాళీ అయ్యాయి?", "ఆఖరి ప్రశ్న"],
    "sources": [
        {"title": "Archaeological Survey of India: Excavations, Dholavira (archived page)", "url": SRC["asi_dh"]},
        {"title": "A. Cunningham, Archaeological Survey of India Report Vol. V, 1872-73 (1875), archive.org", "url": SRC["cunningham"]},
        {"title": "John Marshall, Mohenjo-daro and the Indus Civilization Vol. I (1931), archive.org", "url": SRC["marshall"]},
        {"title": "R. E. M. Wheeler, Ancient India No. 3 (ASI, 1947), archive.org", "url": SRC["wheeler"]},
        {"title": "Department of Archaeology & Museums, Pakistan: Harappa", "url": SRC["doam_har"]},
        {"title": "Department of Archaeology & Museums, Pakistan: Moenjodaro", "url": SRC["doam_md"]},
        {"title": "University of Cambridge: Decline of Bronze Age 'megacities' linked to climate change (2014)", "url": SRC["cam_2014"]},
        {"title": "University of Cambridge: Prolonged droughts likely spelled the end for Indus megacities (2023)", "url": SRC["cam_2023"]},
        {"title": "Nature News: Two-hundred-year drought doomed Indus Valley Civilization (2014)", "url": SRC["nature_2014"]},
        {"title": "Sarkar et al., Scientific Reports 6, 26555 (2016)", "url": SRC["sarkar"]},
        {"title": "Humanities and Social Sciences Communications 10, 972 (2023): Indus inscriptions", "url": SRC["hssc"]},
        {"title": "Nature India: Where did the Indus Valley people come from? (2019)", "url": SRC["nindia"]},
        {"title": "National Geographic: Rediscovering the lost city of Mohenjo Daro", "url": SRC["natgeo"]},
        {"title": "The Hindu: Ruins on the Tropic of Cancer", "url": SRC["hindu_dh"]},
        {"title": "Scroll: Tamil Nadu announces $1 million prize for deciphering Indus script", "url": SRC["scroll"]},
    ],
    "comment": "సింధు నగరాలు ఖాళీ అవ్వడానికి అసలు కారణం ఏంటని మీరు అనుకుంటున్నారు: కరువా, నదా, లేక ఇంకేదైనానా? కామెంట్‌లో రాయండి.",
    "queue_order": 1,
    "clip_board": SLUG,
    "claims": CLAIMS,
    "shorts": SHORTS,
    "beats": BEATS,
    "more_shorts": MORE_SHORTS,
}

if __name__ == "__main__":
    OUT.write_text(json.dumps(board, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    import subprocess, sys
    subprocess.run([sys.executable, "-m", "ytauto.cta", str(OUT)], check=True, cwd=OUT.parents[2])
    done = json.loads(OUT.read_text(encoding="utf-8"))   # ytauto.cta shifts shorts and claims, not more_shorts
    at = next(i for i, b in enumerate(done["beats"]) if b.get("cta"))
    n = sum(1 for b in done["beats"] if b.get("cta"))
    for m in done["more_shorts"]:
        assert not (m["from"] < at <= m["to"]), m
        if m["from"] >= at:
            m["from"] += n
            m["to"] += n
    OUT.write_text(json.dumps(done, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    BEATS[:] = done["beats"]
    words = sum(len(b["narration"].split()) for b in BEATS)
    shots = [s for b in BEATS for s in b.get("shots", [])]
    real = sum(1 for s in shots if s.get("search"))
    clips = sum(1 for s in shots if s.get("clip"))
    print(f"{OUT.name}: {len(BEATS)} beats, {words} words, {len(shots)} shots ({real} real), {clips} clips, {len(CLAIMS)} claims")
