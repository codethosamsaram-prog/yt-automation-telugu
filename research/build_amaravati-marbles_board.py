"""Builds boards/queue/amaravati-marbles.json: the Amaravati Marbles, Andhra's stupa sculptures in London and Chennai.

Queued script (queue writer, 2026-12-22). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "amaravati-marbles").
    python3.13 research/build_amaravati-marbles_board.py [queue_order]

ANGLE: a carved stone lying in a London barber's back yard turns out to be from OUR Amaravati (the capital being built
again since May 2025). How did 120 sculptures of Andhra's great Buddhist stupa end up in the British Museum? The raja
who dug the "hill of lamps" for bricks and treasure, the lime kilns, Mackenzie's drawings, Robertson's market mound,
Elliot's 79 slabs left in the sun for 14 years, the reverend who read Brahmi as Greek, the coach house full of rubbish,
and the barber's slab found again in the museum's own cellar.
PROOF FIRST, every source opened in the writing session (2026-12-22):
- J. Burgess, The Buddhist Stupas of Amaravati and Jaggayyapeta (ASSI, 1887), full text on archive.org (BURGESS):
  Mackenzie's 1797 report and 1823 account quoted verbatim (the raja, bricks, treasure, reservoir 108 ft, Sivaganga
  steps, careless digging, lime), Elliot 1845 (west gate, lion, the green in front of the College), Taylor 1856,
  the grand staircase of the British Museum, Hiuen Thsang's visit (~636), Burgess's rail estimate (136 / 348 / 803).
- J. Fergusson, Tree and Serpent Worship (2nd ed.), archive.org (FERG): fourteen years in sun and rain, the Fife House
  coach-house "buried under rubbish of all sorts" until January 1867, the barber's back yard and the slab in the
  cellars, the casts and the December 1866 fire.
- A. Shimada and M. Willis (eds), Amaravati: The Art of an Early Buddhist Monument in Context (British Museum, 2016),
  archive.org (BMVOL): discovery c. 1797 by the raja, Mackenzie 1798 / 1816, 79 Elliot pieces, the 1854 drawings,
  120 pieces shipped 1859, arrival 1860, Beale's Wharf, Fife House, Lambeth 1869, South Kensington 1875, British
  Museum 1880, Asahi Shimbun gallery 1992, Taylor's 'Elliot Marbles' and Greek misreading, the barber's frieze bought
  in 1860, treasure hunting, reliefs of the Buddha's life and jatakas.
- A. Shimada, Early Buddhist Architecture in Context (Brill 2013, open access PDF on library.oapen.org) (SHIM): same
  history from the archives (crystal box and pearl, 1816 death of the raja, 37 Robertson's Mound pieces, 79-2+37+6=120,
  April 1860, the Fife House damage), the railing (59 m, 3 m, carved with the Buddha's life), Xuanzang's twenty
  monasteries, the reused sculptures found at the Amaresvara temple.
- British Library, WD1061 Mackenzie Amaravati album catalogue (BL): 85 sheets, draftsmen till October 1817, 23 of the
  drawn sculptures now in the British Museum.
- S. Bhandare, ch. 3 of the BM volume, Oxford ORA PDF (ORA): "the local zamindar's vandalizing it for building
  material".
- Scroll.in, J. Howes (British Library curator) on Robertson's Mound (SCROLL); dtnext.in on the Chennai Amaravati
  gallery (DTNEXT); Incredible India (Govt of India) on the Government Museum Chennai (INCRED); PMIndia press release
  2 May 2025 and ThePrint/PTI on the Amaravati capital relaunch (PMO, PRINT); The Met's collection API record of
  Linnaeus Tripe's 1858 photographs of the Elliot Marbles (MET).
- britishmuseum.org, britannica.com, nga.gov.au, siasat.com: 403 to this session; eparlib.nic.in (Lok Sabha debates on
  bringing the sculptures back): not reachable. Not cited. The script does NOT claim any official demand for their
  return; it only asks the viewer.
Map coordinates: python -m ytauto.geo (OpenStreetMap); Chennai museum and London from OSM. Real photos: shot `search`
only (contact sheets not checked this session), never a photo of a real person; footage queries are river / lamps /
sea / rain / village b-roll only.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 12

# ---------------------------------------------------------------- shared look
RAJA = "@raja"
SAHIB = "@sahib"
STUPA = ("the great Buddhist stupa of Amaravati in its glory, about the 3rd century CE: a huge white hemispherical "
         "dome faced with carved limestone slabs, a tall carved limestone railing with round lotus medallions around "
         "it, gateways with seated lion pillars, the wide Krishna river and palmyra palms beyond, the flat Andhra plain")
MOUND = ("a large overgrown earth mound at the edge of an 18th-century Andhra village: broken old bricks sticking out, "
         "thorny scrub, palmyra palms, thatched huts nearby, the Krishna river in the distance")
DIG = ("the Amaravati stupa mound being dug up in the 1790s: a deep trench cut into huge old bricks, broken carved "
       "white limestone slabs scattered in the mud, bamboo baskets, crowbars, heaps of earth")
TOWN = ("a new Andhra town being built in the 1790s: houses of brick and lime under construction, bamboo scaffolding, "
        "the gopuram of a Shiva temple, the Krishna river beyond")
KILN = ("a village lime kiln in 18th-century Andhra: a round open brick kiln with thick white smoke, broken carved white "
        "stone pieces piled beside it, heaps of white lime powder")
CAMP = ("a British survey camp at Amaravati in 1816: canvas tents, wooden drawing tables under a banyan tree, "
        "measuring chains, sketchbooks, carved slabs propped up against the earth")
COAST = ("the market square of the old port town of Masulipatam in about 1820: low colonial and Indian houses, "
         "palm trees, bullock carts, a strange round mound built of carved white stones in the middle")
MADRAS = ("the green lawn in front of an old colonial college building in 1840s Madras: arched verandas, palm trees, "
          "dozens of carved white stone slabs lying flat on the grass")
SEA = "a 19th-century three-masted sailing cargo ship on a grey rough Indian Ocean, heavy clouds"
WHARF = ("a foggy Thames riverside warehouse wharf in Southwark, London, 1860: wooden cranes, stacked crates, "
         "coal smoke, wet cobblestones")
COACH = ("a dark Victorian coach house behind a grand Whitehall mansion in London: old carriages, broken furniture, "
         "sacks and rubbish heaps, carved white Indian stone slabs half-buried under them")
SHOP = ("a small Victorian barber shop in Great Marlborough Street, London, about 1860: a tall wooden chair, mirror, "
        "razors and brushes, gas lamp, a back door open to a wet yard")
YARD = ("the wet brick back yard of a Victorian London shop: a drainpipe, puddles, a broken barrel, and a carved white "
        "limestone slab leaning against the soot-black wall")
CELLAR = ("the vaulted brick cellar of a great Victorian museum in London: one gas lamp, wooden crates, labelled "
          "shelves, dust in the lamp beam")
STAIR = ("the grand stone staircase of a Victorian museum in London, about 1880: carved Indian Buddhist limestone slabs "
         "fixed in a row along the staircase walls")
GALLERY = ("a modern museum gallery with soft spotlights: carved white Buddhist limestone reliefs and drum slabs "
           "behind glass, a reconstructed section of a carved stone railing")
SITE = ("the ruined Amaravati stupa site today: a low round mound with broken granite and limestone railing pillars "
        "around it, green Krishna river plain, palm trees")

NOBODY = "no people visible"
VILLAGERS = ("Telugu village workers of the 1790s, men in their 20s-50s: bare chests, white dhotis, head cloths, "
             "dark skin, seen from the side or from behind")
BRITS = ("British East India Company officers of the 19th century, men in their 30s-50s: dark frock coats, white "
         "shirts, side whiskers, pith helmets; ordinary faces, no famous people")
LONDONERS = "Victorian Londoners of the 1860s in dark coats, waistcoats and bowler hats, seen from behind"
MONKS = "Buddhist monks in saffron robes with shaven heads, seen from behind or far away"

CLEAR = "clear weather, deep blue sky"
HAZE = "hot dry haze, dust in the air"
RAIN = "monsoon rain, wet ground, grey clouds"
FOG = "thick London fog and coal smoke"
STILL = "still air indoors"
NIGHT = "clear night, stars"

SUN = "hard midday sunlight, crisp shadows"
GOLD = "golden-hour light, warm rim light, long shadows"
LAMP = "warm golden oil-lamp or gas-lamp light only, deep shadows"
GREY = "flat grey overcast light, cold and gloomy"
SPOT = "soft museum spotlights from above, dark background"

G_WARM = "warm saffron, ochre and earth tones, gentle contrast, cinematic"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_COLD = "cold desaturated blue-grey with one warm highlight, Victorian gloom"
G_EPIC = "painterly epic realism, warm amber against deep blue, cinematic haze"

AVOID = ("modern buildings, cars, phones, plastic, English text, logos, Chinese or Japanese style, Hindu temple "
         "towers on the stupa, gore, broken bodies, famous faces")

CUR = dict(P=NOBODY, S=STUPA, W=CLEAR, L=SUN, G=G_EPIC)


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


def P(q, motion="zoom_in"):
    """A real archive photo shot (no label, rule 5)."""
    return {"search": q, "motion": motion}


def F(q, fallback, motion="zoom_in"):
    """Real free-licensed footage (river / lamps / sea / rain b-roll only), with a fallback photo."""
    return {"footage": q, "search": fallback, "motion": motion}


beats = []
K = {}


def B(key, te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Amaravati stupa sculpture",
      callout="", callout_sub=""):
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
        if callout_sub:
            b["callout_sub"] = callout_sub
    assert key not in K, key
    K[key] = len(beats)
    beats.append(b)


def DOC(title, source, headline, paragraphs, highlight, **extra):
    fact = {"title": title, "source": source, "headline": headline, "paragraphs": paragraphs,
            "highlight": [highlight]}
    fact.update(extra)
    return {"type": "document", "fact": fact}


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


# ---------------------------------------------------------------- sources (all opened 2026-12-22)
BURGESS = "https://archive.org/details/BuddhistStupasAmaravati"
FERG = "https://archive.org/details/treeserpentworsh00jame"
BMVOL = "https://archive.org/details/amaravati-the-art-of-an-early-buddhist-monument-in-context"
SHIM = "https://library.oapen.org/bitstream/20.500.12657/105313/1/9789004233263.pdf"
BL = "https://searcharchives.bl.uk/catalog/040-003289176"
ORA = ("https://ora.ox.ac.uk/objects/uuid:cee284bc-96cb-4213-b390-8b7cdab71856/files/"
       "m5759035f6a7248788dedd737ebdbc9c7")
SCROLL = "https://scroll.in/article/869687/scroll_in"
DTNEXT = "https://www.dtnext.in/news/chennai/an-introduction-to-the-art-of-amaravati"
INCRED = "https://www.incredibleindia.gov.in/en/tamil-nadu/chennai/government-museum"
PMO = ("https://www.pmindia.gov.in/en/news_updates/pm-lays-foundation-stone-inaugurates-development-works-worth-over-"
       "rs-58000-crore-in-amaravati-andhra-pradesh/")
PRINT = ("https://theprint.in/india/pm-modi-launches-projects-worth-rs-58k-crore-in-ap-assures-full-support-for-"
         "states-development/2612969")
MET = "https://www.metmuseum.org/art/collection/search/282072"

SWK, WHL, LMB, SKN = [-0.0996, 51.5057], [-0.1260, 51.5028], [-0.1163, 51.4952], [-0.1831, 51.4956]
AMR, DHK, MCH, CHN, LDN = ([80.3580, 16.5753], [80.3420, 16.5850], [81.1431, 16.1747], [80.2565, 13.0694],
                           [-0.1267, 51.5193])

# ================================================================ 0 HOOK
CUR.update(S=YARD, W=FOG, L=GREY, G=G_COLD, P=NOBODY)
B("yard", "లండన్‌లో ఒక బార్బర్ షాప్ వెనక పెరట్లో, ఒక తెల్ల రాయి పడి ఉంది.",
  "London lo oka barber shop venaka perattlo, oka thella raayi padi undhi.", 0, [
    S("a carved white limestone slab full of tiny ancient Indian figures, leaning against a soot-black brick wall in "
      "a wet London back yard, rain dripping on it", "the forgotten stone in the barber's yard",
      "puddles, a broken barrel, a drainpipe, the carved figures catching a faint gold light through the fog",
      "slow low angle, 35 mm lens, the slab in the centre", label="LONDON, 1860", hero=True, v=(
          "a foggy wet brick back yard in Victorian London, rain dripping from a drainpipe into puddles.",
          "the camera glides low over the puddles towards a pale carved stone slab leaning on the black wall.",
          "rain runs over hundreds of tiny carved figures on the slab as a faint warm glow catches them.",
          "slow push in, low, steady",
          "realistic rain, water drops and fog; the stone stays still and solid",
          "rain on cobbles, a far horse cart, a dripping gutter")),
], search="Amaravati drum slab British Museum")
B("ours", "ఆ రాయి ఎక్కడిదో తెలుసా... కృష్ణా నది ఒడ్డున ఉన్న మన అమరావతిది!",
  "Aa raayi ekkadidho thelusaa... Krishnaa nadhi odduna unna mana Amaraavathidhi!", 0, [
    S("a glowing outline map of Andhra Pradesh with a bright gold dot on Amaravati by the Krishna river, and a "
      "carved white stone slab floating above it", "the stone traced back home to Andhra",
      "a thin gold line arcing from London to Amaravati across a dark globe", "top-down graphic shot, 50 mm",
      Sx="a dark studio with a glowing relief map of South India", W=STILL, L=SPOT, G=G_MYST,
      label="AMARAVATI", te="మన ఆంధ్రా"),
    F("krishna river", "Krishna river Amaravati", "pan_right"),
], reveal=True, search="Amaravati stupa site")
B("fergus", "ఇది కట్టుకథ కాదు. జేమ్స్ ఫెర్గూసన్ అనే స్కాలర్ తన పుస్తకంలోనే రాశాడు.",
  "Idhi kattukatha kaadhu. James Fergusson ane scholar thana pusthakamlone raasaadu.", 0,
  scene=DOC("Tree and Serpent Worship", "James Fergusson, Tree and Serpent Worship, 2nd ed. (archive.org): " + FERG,
            "THE BARBER'S BACK YARD",
            ["One day, however, talking to Mr. Vaux, of the British Museum, about the Amravati discovery, he said, "
             "\"We have a slab with a Gupta inscription on it in the cellars\".",
             "It seems an officer of the Museum was getting his hair cut in Great Marlborough Street, when the "
             "barber, knowing who his customer was, asked him to look at a piece of marble lying in the back yard."],
            "It seems an officer of the Museum was getting his hair cut in Great Marlborough Street, when the barber, "
            "knowing who his customer was, asked him to look at a piece of marble lying in the back yard."),
  visual="document: Fergusson's note on the barber's back yard", search="Amaravati sculpture British Museum")
CUR.update(S=SHOP, L=LAMP, P=LONDONERS)
B("haircut", "ఒక మ్యూజియం ఆఫీసర్ అక్కడ హెయిర్‌కట్ చేయించుకుంటుంటే, బార్బరే ఆ రాయిని చూపించాడు.",
  "Oka museum officer akkada haircut cheyinchukuntunte, barbare aa raayini choopinchaadu.", 0, [
    S("a Victorian barber with a razor pointing through the open back door towards the yard, his customer half "
      "shaved and turning his head", "the barber shows the stone", "steam from a hot towel, a mirror, gas lamp",
      "medium shot from inside the shop, 35 mm lens",
      P="a Victorian London barber in his 40s in a striped waistcoat, and a customer in a white shirt, side view"),
    S("the customer's eyes widening as he looks at the carved stone in the yard", "the officer recognises its worth",
      "rain beyond the door, the gold edge of carved figures", "close-up over the shoulder, 85 mm lens",
      P="a Victorian gentleman in his 30s with side whiskers, seen in profile", cue="రాయిని"),
], search="Victorian barber shop London")
B("tenpound", "ట్రస్టీల దగ్గర పది పౌండ్లు తీసుకుని, ఆ ఆఫీసర్ దాన్ని కొనేశాడు.",
  "Trustees dhaggara padhi pounds theesukuni, aa officer dhaanni konesaadu.", 0, [
    S("a few gold sovereign coins and a handwritten receipt for ten pounds on a wooden counter next to a carved "
      "stone fragment", "the ten-pound deal", "ink pen, a museum seal, rain light from a window",
      "top-down close-up, 50 mm lens", Sx="a Victorian office desk", W=STILL, L=LAMP, label="£10"),
], search="British Museum 1860")
B("120", "అలా మన అమరావతి రాళ్ళు ఒక్కటి కాదు, దాదాపు నూట ఇరవై లండన్ చేరాయి.",
  "Alaa mana Amaraavathi raallu okkati kaadhu, dhaadhaapu noota iravai London cheraayi.", 0, [
    S("rows of carved white limestone Buddhist slabs and pillars from Amaravati standing in a dim museum store, "
      "dozens of them, numbered tags hanging", "the whole collection seen at once",
      "lotus medallions, rows of tiny figures, dust in the lamp beams", "wide shot down the row, 24 mm lens",
      Sx=CELLAR, L=LAMP, G=G_MYST, label="120", te="నూట ఇరవై శిల్పాలు", motion="pan_left"),
], search="Amaravati Gallery British Museum", callout="120", callout_sub="లండన్ చేరిన శిల్పాలు")
B("news", "ట్వంటీ ట్వంటీ ఫైవ్ మేలో రాజధాని పనులు మళ్ళీ మొదలుపెడుతూ, ప్రధాని ఒక మాట అన్నారు.",
  "Twenty twenty five May lo raajadhaani panulu malli modhalupeduthoo, Pradhaani oka maata annaaru.", 0,
  scene=DOC("PM lays foundation stone, inaugurates development works worth over Rs 58,000 crore in Amaravati, "
            "Andhra Pradesh", PMO, "BUDDHIST HERITAGE",
            ["“Amaravati is a land where tradition and progress go hand in hand, embracing both the peace of its "
             "Buddhist heritage and the energy of building a developed India”, remarked the Prime Minister."],
            "embracing both the peace of its Buddhist heritage",
            style="news", outlet="PMIndia (Prime Minister's Office)", date="2 May 2025"),
  visual="news clipping: the Amaravati capital relaunch, 2 May 2025", search="Amaravati Andhra Pradesh capital")
CUR.update(S=SITE, W=CLEAR, L=GOLD, G=G_WARM, P=NOBODY)
B("heritage", "అమరావతి బౌద్ధ వారసత్వం ఉన్న నేల అని. ఆ వారసత్వం ముక్కలు మాత్రం లండన్‌లో ఉన్నాయి.",
  "Amaraavathi Bauddha vaarasathvam unna nela ani. Aa vaarasathvam mukkalu maathram London lo unnaayi.", 0, [
    P("Amaravati stupa ruins", "zoom_out"),
    S("an empty glass museum case under a spotlight with a small brass label reading nothing, a carved Buddhist "
      "slab shape outlined in dust inside", "the missing pieces", "reflections in the glass, dark room",
      "medium close-up, 50 mm lens", Sx=GALLERY, L=SPOT, G=G_MYST, cue="ముక్కలు"),
], search="Amaravati stupa ruins")
CUR.update(S=DIG, W=HAZE, L=SUN, G=G_WARM, P=VILLAGERS)
B("teaser1", "ఇటుకల కోసం తవ్విన ఒక రాజా, సున్నం కోసం కాల్చిన ఊరి జనం.",
  "Itukala kosam thavvina oka raaja, sunnam kosam kaalchina oori janam.", 0, [
    S("village workers hacking at a huge brick mound with crowbars while a carved slab cracks in two",
      "the stupa torn apart for bricks", "dust clouds, baskets of bricks on heads, broken lotus carvings",
      "wide shot, 28 mm lens", cue="ఇటుకల"),
    S("broken carved white stones thrown into a smoking village lime kiln", "carvings turned into lime",
      "white smoke, heaps of white powder, a carved face of a figure on a fragment about to fall in",
      "medium shot, 35 mm lens", Sx=KILN, cue="సున్నం"),
], search="Amaravati stupa excavation")
CUR.update(S=MADRAS, W=RAIN, L=GREY, G=G_COLD, P=NOBODY)
B("teaser2", "ఎండలో, వానలో పద్నాలుగేళ్ళు పడి ఉన్న శిల్పాలు... లండన్‌లో చెత్త కింద!",
  "Endalo, vaanalo padhnaalugellu padi unna shilpaalu... London lo chettha kindha!", 0, [
    S("carved white stone slabs lying flat on a lawn in heavy monsoon rain, water pooling in the carvings",
      "fourteen years in the open", "an old colonial college building behind, palm trees bending",
      "low wide angle, 24 mm lens"),
    S("carved stones half buried under sacks, broken chairs and rubbish in a dark coach house",
      "the treasure under rubbish", "dust, cobwebs, a carriage wheel", "medium shot, 35 mm lens",
      Sx=COACH, W=STILL, L=LAMP, cue="చెత్త"),
], reveal=True, search="Elliot Marbles Madras")
CUR.update(S=STUPA, W=CLEAR, L=GOLD, G=G_EPIC, P=MONKS)
B("promise", "ఈ రాళ్ళు అంత దూరం ఎలా వెళ్ళాయి? ఆ కథ మొత్తం, ఆధారాలతో సహా చూద్దాం.",
  "Ee raallu antha dhooram elaa vellaayi? Aa katha motthamm, aadhaaraalatho sahaa choodhdhaam.", 0, [
    S("the great white Amaravati stupa at sunset seen across the Krishna river, its carved railing glowing",
      "the stupa as it once stood", "monks walking around the railing, lamps on the dome terrace",
      "wide establishing shot, 24 mm lens", label="DEEP DIVE", te="పూర్తి కథ", motion="zoom_out"),
], search="Amaravati stupa model")
B("glory", "ముందుగా, ఆ స్తూపం ఎంత గొప్పదో చూద్దాం.",
  "Mundhugaa, aa sthoopam entha goppadho choodhdhaam.", 0, [
    P("Amaravati stupa relief British Museum", "pan_right"),
], search="Amaravati stupa relief British Museum")

# ================================================================ 1 HILL OF LAMPS
B("where", "కృష్ణా నది ఒడ్డున, పాత ధరణికోట పక్కనే ఉంది అమరావతి స్తూపం.",
  "Krishnaa nadhi odduna, paatha Dharanikota pakkane undhi Amaraavathi sthoopam.", 1,
  scene=MAP([(AMR, "AMARAVATI STUPA", 0.4), (DHK, "DHARANIKOTA", 1.4), (MCH, "MACHILIPATNAM", 2.6)],
            [[79.9, 15.9], [81.4, 16.9]]),
  visual="map: Amaravati stupa and Dharanikota on the Krishna", search="Amaravati stupa site")
CUR.update(S=STUPA, W=CLEAR, L=SUN, G=G_EPIC, P=MONKS)
B("age", "దాదాపు క్రీస్తుపూర్వం మూడు వందల నుంచి, క్రీస్తు శకం మూడు వందల దాకా ఇది పెరుగుతూ వచ్చింది.",
  "Dhaadhaapu kreesthupoorvam moodu vandhala nunchi, kreesthu shakam moodu vandhala dhaakaa idhi peruguthoo vachchindhi.",
  1, [
    S("stonemasons carving a limestone slab beside the stupa while the brick dome rises behind on bamboo scaffolding",
      "the stupa growing over centuries", "chisels, stone dust, a half-finished lotus medallion",
      "medium wide shot, 35 mm lens",
      P="ancient Andhra stonemasons in their 20s-50s: white dhotis, bare chests, head cloths, side view"),
], search="Amaravati stupa model")
B("600", "అంటే దాదాపు ఆరు వందల ఏళ్ళు. ఇరవై తరాల జనం దీన్ని కట్టుకుంటూ వచ్చారు.",
  "Ante dhaadhaapu aaru vandhala ellu. Iravai tharaala janam dheenni kattukuntoo vachchaaru.", 1, [
    S("three generations of an ancient Andhra family of stone carvers working side by side on one long carved panel",
      "a craft passed down", "an old man guiding a boy's chisel, a young woman carrying water",
      "medium shot, 50 mm lens",
      P="an ancient Andhra family: a white-haired carver in his 70s, a man in his 30s, a boy of 10, in cotton dhotis",
      label="600 YEARS", te="ఆరు వందల ఏళ్ళు"),
], search="Amaravati sculpture railing pillar")
B("skin", "లోపల ఇటుకల గుట్ట, బయట మొత్తం తెల్లటి సున్నపురాయి పలకలతో కవర్ చేశారు.",
  "Lopala itukala gutta, bayata mottham thellati sunnapuraayi palakalatho cover chesaaru.", 1, [
    S("a cut-away view of the stupa: a core of huge red bricks inside, carved white limestone slabs fixed on the "
      "outside", "brick inside, carved stone outside", "each slab shows a small carved stupa and figures",
      "side cut-away, 35 mm lens", P=NOBODY, cue="లోపల"),
    P("Amaravati drum slab stupa relief", "zoom_in"),
], search="Amaravati drum slab")
B("stories", "ఆ పలకల మీద బుద్ధుడి జీవితం, ఆయన పూర్వ జన్మల జాతక కథలు చెక్కారు.",
  "Aa palakala meedha Buddhudi jeevitham, aayana poorva janmala jaathaka kathalu chekkaaru.", 1, [
    P("Amaravati relief Buddha life", "pan_left"),
    P("Amaravati jataka relief", "zoom_in"),
], search="Amaravati relief Buddha life")
B("rail", "చుట్టూ ఉన్న రాతి రెయిలింగ్ వ్యాసం యాభై తొమ్మిది మీటర్లు, ఎత్తు మూడు మీటర్లకు పైనే.",
  "Chuttoo unna raathi railing vyaasam yaabhai thommidhi meetarlu, etthu moodu meetarlaku paine.", 1, [
    S("the full round carved limestone railing around the stupa seen from above, with gateways at the sides",
      "the giant ring of carved stone", "three rows of lotus discs on every pillar, people tiny beside it",
      "high drone-style view, 20 mm lens", label="59 METRES", te="రెయిలింగ్ వ్యాసం"),
], search="Amaravati railing reconstruction", callout="59 మీ.", callout_sub="రెయిలింగ్ వ్యాసం")
B("football", "అంటే దాదాపు ఒక ఫుట్‌బాల్ గ్రౌండ్ వెడల్పంత గుండ్రటి గోడ, నిండా శిల్పాలే.",
  "Ante dhaadhaapu oka football ground vedalpantha gundrati godaa, nindaa shilpaale.", 1,
  scene=CHECK("అమరావతి స్తూపం", [("ఇటుకల గుమ్మటం", True, 0.6), ("సున్నపురాయి పలకలు", True, 1.6),
                                   ("చెక్కిన రాతి రెయిలింగ్", True, 2.6), ("నాలుగు గేట్లు", True, 3.6)]),
  visual="checklist: what the stupa was made of", search="Amaravati stupa model")
B("burgess", "బర్జెస్ లెక్క ప్రకారం, నూట ముప్పై ఆరు స్తంభాలు, మూడు వందల నలభై ఎనిమిది అడ్డ పలకలు.",
  "Burgess lekka prakaaram, noota muppai aaru sthambhaalu, moodu vandhala nalabhai enimidhi adda palakalu.", 1, [
    S("a row of tall carved railing pillars joined by three round carved crossbars each, a carved coping on top",
      "pillar after pillar", "lotus medallions, tiny dancing figures, worshippers", "low angle along the row, 24 mm",
      P=NOBODY, motion="pan_right"),
    P("Amaravati railing pillar British Museum", "zoom_in"),
], search="Amaravati railing pillar")
CUR.update(S=MOUND, W=HAZE, L=GOLD, G=G_WARM, P=NOBODY)
B("lamps", "ఆ దిబ్బను ఊరి జనం దీపాల దిబ్బ అని పిలిచేవారు.",
  "Aa dhibbanu oori janam Dheepaala Dhibba ani pilichevaaru.", 1, [
    S("a tall round earth mound at dusk with a few small clay oil lamps flickering on its slope",
      "the hill of lamps", "palmyra palms, a footpath, village huts beyond", "wide shot, 35 mm lens",
      L="dusk, deep blue sky, tiny warm lamp flames", label="DIPALDINNE", te="దీపాల దిబ్బ"),
    F("diya lamp", "oil lamp India", "zoom_in"),
], search="Amaravati stupa mound")
CUR.update(S=STUPA, P=MONKS, L=GOLD)
B("xuan", "ఏడో శతాబ్దంలో చైనా నుంచి షువాన్‌జాంగ్ అనే బౌద్ధ సన్యాసి ఇక్కడికి వచ్చాడు.",
  "Edo shathaabdhamlo China nunchi Xuanzang ane Bauddha sanyaasi ikkadiki vachchaadu.", 1, [
    S("a lone Chinese Buddhist pilgrim with a bamboo backpack of scrolls walking through a thick forest towards a "
      "river city", "the pilgrim arrives", "a walking staff, a small lantern on the pack, dusty road",
      "wide shot from behind, 35 mm lens", P="one Chinese Buddhist monk in grey robes seen from behind",
      Sx="a thick South Indian forest opening onto the Krishna river plain"),
], search="Xuanzang painting")
B("ruined", "ఆయన రాసిన దాని ప్రకారం, ఇక్కడ విహారాలు చాలా ఉండేవి, కానీ ఎక్కువ పాడుబడిపోయాయి.",
  "Aayana raasina dhaani prakaaram, ikkada vihaaraalu chaalaa undevi, kaani ekkuva paadubadipoyaayi.", 1,
  scene=DOC("The Buddhist Stupas of Amaravati and Jaggayyapeta",
            "James Burgess, Archaeological Survey of Southern India, 1887 (archive.org): " + BURGESS,
            "HIUEN THSANG, c. 636",
            ["The country he found thinly populated — possibly the result of the recent conquest ; the convents had "
             "been numerous, but were mostly deserted and ruined ; while of those preserved there were about twenty "
             "with a thousand priests or so."],
            "the convents had been numerous, but were mostly deserted and ruined"),
  visual="document: Burgess on Xuanzang's visit", search="Xuanzang")
B("twenty", "మిగిలినవి దాదాపు ఇరవై. వాటిలో దాదాపు వెయ్యి మంది భిక్షువులు ఉండేవారు.",
  "Migilinavi dhaadhaapu iravai. Vaatilo dhaadhaapu veyyi mandhi bhikshuvulu undevaaru.", 1, [
    S("a quiet monastery courtyard with a few monks sweeping fallen leaves, half the cells empty and cracked",
      "a faith fading", "a small stupa in the yard, moss on the steps, a bell", "medium wide shot, 35 mm lens",
      Sx="an ancient Buddhist monastery of brick and stone in Andhra, partly ruined", motion="pan_left"),
], search="Buddhist monastery ruins Andhra")
CUR.update(S="a rocky hill monastery in a forest near the Krishna, abandoned caves and broken pavilions",
           P=NOBODY, L="cold moonlight, deep blue shadows", W=NIGHT, G=G_MYST)
B("legend1", "ఒక కొండ మీద ఉన్న విహారం గురించి, ఆయన ఒక వింత కథ రాశాడు.",
  "Oka konda meedha unna vihaaram gurinchi, aayana oka vintha katha raasaadu.", 1, [
    S("empty rock-cut monastery cells on a forest hillside at night, a broken pavilion, wind in the trees",
      "the deserted hill monastery", "fallen roof tiles, an old oil lamp gone cold, vines",
      "wide shot, 28 mm lens"),
], search="rock cut monastery Andhra")
B("legend2", "కథ ప్రకారం, కొండ దేవుడు ఒకసారి తోడేలుగా, ఒకసారి కోతిగా మారి భిక్షువులను భయపెట్టాడు.",
  "Katha prakaaram, konda dhevudu okasaari thodelugaa, okasaari kothigaa maari bhikshuvulanu bhayapettaadu.", 1, [
    S("the shadow of a wolf on a cave wall in moonlight that seems to turn into the shadow of a monkey",
      "the shape-changing spirit of the legend", "a dropped begging bowl, a lamp tipped over, eerie mist",
      "medium shot, 35 mm lens", cue="తోడేలుగా"),
], search="wolf shadow")
B("legend3", "అందుకే వందేళ్ళుగా అక్కడ ఒక్క సన్యాసి కూడా లేడట.",
  "Andhuke vandhellugaa akkada okka sanyaasi koodaa ledata.", 1, [
    S("a single empty stone seat in a ruined cave, dust and dead leaves, moonlight through the entrance",
      "no one left", "a cracked carving of a lotus on the wall", "static close shot, 50 mm lens", motion="zoom_out"),
], search="cave monastery empty")
CUR.update(S=MOUND, W=HAZE, L=GOLD, G=G_WARM, P=NOBODY)
B("buried", "కాలం గడిచింది. బౌద్ధం తగ్గిపోయింది. స్తూపం మీద మట్టి, గడ్డి కప్పేశాయి.",
  "Kaalam gadichindhi. Bauddham thaggipoyindhi. Sthoopam meedha matti, gaddi kappesaayi.", 1, [
    S("time-lapse feeling: the white stupa slowly covered by earth, grass and thorny bushes until it is a mound",
      "centuries burying the stupa", "a few carved slab corners still showing through the soil",
      "wide static shot, 35 mm lens", v=(
          "the white carved stupa stands in sunlight by the river.",
          "seasons pass quickly: dust, rain and grass creep up over the carved slabs and the dome.",
          "only a green-brown mound with a few pale stone corners is left, palms growing around it.",
          "locked-off wide shot, very slow push in",
          "time-lapse of grass, earth and shadows; the mound shape stays the same",
          "wind, birds, a soft low drone"), frm="text"),
], search="Amaravati stupa mound")
B("mound", "పద్దెనిమిదో శతాబ్దం చివరికి, అది ఊరి చివర ఒక పెద్ద మట్టి దిబ్బ మాత్రమే.",
  "Padhdhenimidho shathaabdham chivariki, adhi oori chivara oka peddha matti dhibba maathrame.", 1, [
    S("a big low earth mound beyond the last village huts, goats grazing on it, a boy on top",
      "just a hill of earth", "thorny scrub, palmyra palms, broken bricks", "wide shot, 28 mm lens",
      P="a village boy of 10 in a small dhoti, far away, seen from behind"),
    F("india village", "Andhra village", "pan_right"),
], search="Amaravati stupa mound")
B("height", "పైన ఇరవై అడుగుల ఎత్తు, ముప్పై గజాల వెడల్పు ఉన్న ఒక గుండ్రటి గుట్ట.",
  "Paina iravai adugula etthu, muppai gajaala vedalpu unna oka gundrati gutta.", 1, [
    S("a round brick-cased hillock on top of the wider mound, about as tall as a two-storey house",
      "the hidden dome", "old giant bricks showing on its sides, a crow on top", "low angle, 24 mm lens",
      label="20 FEET", te="ఇరవై అడుగులు"),
], search="Amaravati stupa mound")
B("house", "అంటే మన ఊళ్ళో రెండంతస్తుల ఇల్లంత ఎత్తు. లోపల ఏముందో ఎవరికీ తెలీదు.",
  "Ante mana oollo rendanthasthula illantha etthu. Lopala emundho evarikee theledhu.", 1, [
    S("a cut-away of the hillock showing carved white slabs and a stone box hidden deep inside the bricks",
      "the secret inside", "darkness, a faint glow from the stone box", "side cut-away, 35 mm lens",
      G=G_MYST, cue="లోపల"),
], search="Amaravati relic casket")
B("dibbadoc", "బర్జెస్ పుస్తకంలో, ఆ దిబ్బ గురించి ఉన్న పాత వర్ణన ఇదే.",
  "Burgess pusthakamlo, aa dhibba gurinchi unna paatha varnana idhe.", 1,
  scene=DOC("The Buddhist Stupas of Amaravati and Jaggayyapeta",
            "James Burgess, Archaeological Survey of Southern India, 1887 (archive.org): " + BURGESS,
            "HILL OF LIGHTS",
            ["To the south of the town, just beyond the outer huts of the lower castes, is the now famous mound "
             "which, before 1796, presented the appearance of a very large low tumulus, crowned by a smaller one "
             "about thirty yards in diameter and twenty feet high, which had been cased with brick, and was locally "
             "known as Dipaldinne or \"Hill of Lights.\""],
            "locally known as Dipaldinne or \"Hill of Lights.\""),
  visual="document: Burgess describes the Hill of Lights mound", search="Amaravati stupa mound")

# ================================================================ 2 BRICKS AND TREASURE
CUR.update(S=TOWN, W=CLEAR, L=GOLD, G=G_WARM, P=RAJA)
B("start", "సెవెంటీన్ నైంటీస్ చివర్లో, ఇక్కడే అసలు కథ మొదలైంది.",
  "Seventeen nineties chivarlo, ikkade asalu katha modhalaindhi.", 2, [
    S(f"{RAJA} riding into Amaravati on a decorated elephant with attendants and drums", "the raja arrives",
      "parasols, flags, the Shiva temple gopuram behind, curious villagers", "wide shot, 28 mm lens",
      label="1790s"),
], search="Amaravati Amareswara temple")
B("raja", "చింతపల్లి జమీందారు రాజా వాసిరెడ్డి వెంకటాద్రి నాయుడు, తిరుపతి యాత్ర నుంచి తిరిగొచ్చాడు.",
  "Chinthapalli jameendhaaru Raaja Vaasireddy Venkataadri Naayudu, Thirupathi yaathra nunchi thirigochchaadu.", 2, [
    S(f"{RAJA} sitting in a palanquin on a road lined with palms, returning from pilgrimage",
      "the pilgrim raja comes home", "tilak fresh on his forehead, attendants with umbrellas",
      "medium shot, 50 mm lens"),
], search="Vasireddy Venkatadri Nayudu")
B("capital1", "కృష్ణా నది పక్కనే, అమరేశ్వరుడి గుడి ఉన్న అమరావతిని తన కొత్త రాజధానిగా ఎంచుకున్నాడు.",
  "Krishnaa nadhi pakkane, Amareshvarudi gudi unna Amaraavathini thana kottha raajadhaanigaa enchukunnaadu.", 2, [
    P("Amareswara temple Amaravati", "zoom_out"),
    S(f"{RAJA} pointing across the Krishna river at the open land, an architect unrolling a plan",
      "choosing the new capital", "the temple gopuram, river boats, wide sky", "medium wide shot, 35 mm lens",
      cue="రాజధానిగా"),
], search="Amareswara temple Amaravati")
B("imagine", "ఒక్కసారి ఊహించండి, రెండు వందల ఏళ్ళ కిందటే అమరావతి ఒక రాజధాని!",
  "Okkasaari oohinchandi, rendu vandhala ella kindhate Amaraavathi oka raajadhaani!", 2,
  scene=SPLIT("Amaravati town 19th century", "1790s", "Amaravati capital construction", "2025"),
  visual="split: Amaravati the raja's capital vs today's capital", search="Amaravati town")
CUR.update(P=VILLAGERS)
B("advance", "వ్యాపారులకు, బ్రాహ్మణులకు ఇళ్ళు కట్టుకోడానికి డబ్బులు అడ్వాన్స్ ఇచ్చాడు.",
  "Vyaapaarulaku, Braahmanulaku illu kattukodaaniki dabbulu advance ichchaadu.", 2, [
    S("a treasurer counting silver coins into the hands of merchants in front of half-built brick houses",
      "the raja pays settlers", "a ledger, scales, bags of coins, bamboo scaffolding", "medium shot, 35 mm lens",
      P="Telugu merchants and Brahmins of the 1790s in their 30s-60s: white dhotis, angavastrams, tilak, turbans"),
], search="Andhra village 18th century")
B("bricks", "ఇన్ని ఇళ్ళకు ఇటుకలు చాలా కావాలి. అప్పుడే రాజాకి ఒక ఐడియా వచ్చింది.",
  "Inni illaku itukalu chaalaa kaavaali. Appude Raajaaki oka idea vachchindhi.", 2, [
    S(f"{RAJA} looking at an empty brick yard, then turning his head towards the old mounds outside town",
      "the idea", "a broken brick in his hand, evening light", "close-up, 85 mm lens", P=RAJA),
], search="old bricks India")
B("free", "చుట్టుపక్కల ఉన్న పాత దిబ్బలు తవ్వితే, ఇటుకలు ఫ్రీగా దొరుకుతాయి కదా?",
  "Chuttupakkala unna paatha dhibbalu thavvithe, itukalu freegaa dhorukuthaayi kadhaa?", 2, [
    S("workers with baskets carrying huge old bricks out of a dug-open mound towards the new town",
      "free bricks from old mounds", "brick dust, a line of workers, the half-built town behind",
      "wide shot, 28 mm lens", Sx=DIG, motion="pan_right"),
], search="Amaravati stupa bricks")
B("first", "మొదట వేరే దిబ్బలు తవ్వారు. కొన్ని పెద్ద ఇటుకలు దొరికాయి, అంతే.",
  "Modhata vere dhibbalu thavvaaru. Konni peddha itukalu dhorikaayi, anthe.", 2, [
    S("a shallow dug pit in a small mound with only a few big old bricks, tired workers leaning on crowbars",
      "a poor haul", "hot sun, cracked earth, an empty basket", "medium shot, 35 mm lens", Sx=DIG),
], search="old bricks excavation India")
B("carved", "తర్వాత దీపాల దిబ్బ దగ్గర తవ్వుతున్న వాళ్ళకి, అందంగా చెక్కిన ముక్కలు కనిపించాయి.",
  "Tharvaatha Dheepaala Dhibba dhaggara thavvuthunna vaallaki, andhamgaa chekkina mukkalu kanipinchaayi.", 2, [
    S("a worker's hands brushing earth off a beautifully carved white stone fragment with tiny dancing figures",
      "the first carving comes to light", "a crowbar beside it, the brick mound behind", "close-up, 85 mm lens",
      Sx=DIG, v=(
          "a worker's hands dig into the brown earth of the mound.",
          "the hands brush the soil away and a carved white stone with tiny figures appears.",
          "the worker freezes, then calls out, other hands reaching in to clear more of the carving.",
          "slow push in, close",
          "realistic soil falling away; the carving stays sharp and still",
          "scraping soil, a sharp intake of breath, distant voices"), frm="still"),
], search="Amaravati sculpture fragment")
B("treasure", "వార్త రాజా దాకా వెళ్ళింది. ఈ దిబ్బ కింద ఏదో నిధి ఉండే ఉంటుందనుకున్నాడు.",
  "Vaartha Raajaa dhaakaa vellindhi. Ee dhibba kindha edho nidhi unde untundhanukunnaadu.", 2, [
    S(f"{RAJA} standing on the mound with his hand on his chin, eyes on the ground, imagining gold below",
      "the dream of treasure", "workers waiting, a faint gold glow under the soil", "low angle, 35 mm lens",
      P=RAJA, G=G_MYST, label="TREASURE?", te="నిధి?"),
], search="Amaravati stupa")
B("tank", "అక్కడ తోట, మధ్యలో పెద్ద చెరువు కడతానని, తవ్వకం మొదలుపెట్టించాడు.",
  "Akkada thota, madhyalo peddha cheruvu kadathaanani, thavvakam modhalupettinchaadu.", 2, [
    S("hundreds of workers swarming over the mound, cutting into its centre with crowbars and baskets",
      "the mound torn open", "dust clouds, broken carved slabs tumbling down", "high wide shot, 24 mm lens",
      Sx=DIG),
], search="Amaravati stupa excavation")
B("careless", "పని వాళ్ళు ఎంత అజాగ్రత్తగా తవ్వారంటే, ఒక్క రాయి కూడా సరిగ్గా మిగల్లేదు.",
  "Pani vaallu entha ajaagratthagaa thavvaarante, okka raayi koodaa sariggaa migalledhu.", 2, [
    S("a carved slab cracking in half as a crowbar levers it, fragments flying", "careless digging",
      "a lotus medallion split down the middle, dust", "close-up, slow-motion feel, 85 mm lens", Sx=DIG,
      cue="రాయి"),
], reveal=True, search="Amaravati broken sculpture")
B("quote1", "బర్జెస్ ఎయిటీన్ ఎయిటీ సెవెన్ రిపోర్ట్‌లో, ఆ పాత రికార్డ్ మాట అక్షరాలా ఇదే.",
  "Burgess eighteen eighty seven report lo, aa paatha record maata aksharaalaa idhe.", 2,
  scene=DOC("The Buddhist Stupas of Amaravati and Jaggayyapeta",
            "James Burgess, Archaeological Survey of Southern India, 1887 (archive.org): " + BURGESS,
            "SCARCELY A SINGLE STONE",
            ["From the extremely careless manner in which the workmen proceeded in opening the mound, scarcely a "
             "single stone has escaped uninjured, while a great many have been totally destroyed.",
             "The intention of digging into the mound, I have been told, originated in a desire of finding "
             "treasure, which the late Raja supposed it contained"],
            "scarcely a single stone has escaped uninjured, while a great many have been totally destroyed."),
  visual="document: Burgess quoting the old record on the careless digging", search="Amaravati stupa")
CUR.update(S=DIG, P=NOBODY, G=G_WARM)
B("square", "స్తూపం మధ్యలో, ఒక్కో వైపు నూట ఎనిమిది అడుగుల చతురస్రం గొయ్యి తవ్వేశారు.",
  "Sthoopam madhyalo, okko vaipu noota enimidhi adugula chathurasram goyyi thavvesaaru.", 2, [
    S("a huge square pit cut into the centre of the ruined mound, water at the bottom, brick walls exposed",
      "the stupa's heart turned into a pit", "a narrow well in the middle, workers tiny on the edge",
      "high wide shot, 20 mm lens", label="108 FEET", te="ఒక్కో వైపు"),
], search="Amaravati stupa plan 1817", callout="108 అడుగులు", callout_sub="మధ్యలో తవ్విన గొయ్యి")
B("bus", "అంటే ఒక్కో వైపు, దాదాపు మూడు ఆర్టీసీ బస్సులు వరుసగా పెట్టినంత పొడవు.",
  "Ante okko vaipu, dhaadhaapu moodu RTC bussulu varusagaa pettinantha podavu.", 2, [
    S("three long red and cream Indian public buses parked end to end beside the edge of a vast square pit, for scale",
      "the size made simple", "a clean scale-comparison illustration", "side view, 35 mm lens",
      Sx="a flat illustration-style comparison against a plain earth background", W=STILL, L=SUN,
      avoid="logos, readable text, modern people"),
], search="APSRTC bus")
B("box", "నిధి దొరికిందా? మధ్యలో ఒక రాతి పెట్టె మాత్రం దొరికింది.",
  "Nidhi dhorikindhaa? Madhyalo oka raathi pette maathram dhorikindhi.", 2, [
    S("a small carved stone casket lifted out of the brick core, workers crowding around it",
      "the casket comes out", "an oil lamp, hands reaching, dust", "close-up, 50 mm lens", P=VILLAGERS, L=LAMP,
      G=G_MYST),
], search="Amaravati relic casket")
B("pearl", "అందులో ఒక స్ఫటికం డబ్బా, ఒక చిన్న ముత్యం, కొన్ని బంగారు రేకులు.",
  "Andhulo oka sphatikam dabbaa, oka chinna muthyam, konni bangaaru rekulu.", 2, [
    S("an open stone casket with a small clear crystal box inside, holding one tiny pearl and a few thin gold leaves",
      "the only treasure", "lamp light shining through the crystal", "macro close-up, 100 mm lens", Sx=STILL,
      L=LAMP, G=G_MYST, label="PEARL", te="ఒక చిన్న ముత్యం"),
], reveal=True, search="crystal reliquary Andhra")
B("empty", "అంతే. రాజా ఊహించిన నిధి ఇదే. ఉత్త చేతులతో మిగిలింది ఒక పెద్ద గొయ్యి.",
  "Anthe. Raajaa oohinchina nidhi idhe. Uttha chethulatho migilindhi oka peddha goyyi.", 2, [
    S(f"{RAJA} staring down into the empty square pit at dusk, alone", "the treasure that wasn't",
      "a long shadow, broken slabs around the rim", "wide shot from behind, 28 mm lens", P=RAJA,
      L="dusk, cold blue light with a last orange glow"),
], search="Amaravati stupa ruins")
CUR.update(S=TOWN, P=VILLAGERS)
B("where2", "మరి ఆ చెక్కిన పలకలు ఏమయ్యాయి? ఇది వింటే కడుపు మండుతుంది.",
  "Mari aa chekkina palakalu emayyaayi? Idhi vinte kadupu manduthundhi.", 2, [
    S("a cart loaded with carved white slabs being pulled away from the mound by bullocks", "the slabs taken away",
      "lotus medallions upside down on the cart, a dusty road", "medium wide shot, 35 mm lens"),
    F("bullock cart", "bullock cart India", "pan_left"),
], search="bullock cart India")
B("steps", "ఉత్తరం వైపు దొరికిన పలకలతో, శివగంగ చెరువుకు ఇరవై మెట్లు కట్టారు.",
  "Uttharam vaipu dhorikina palakalatho, Shivaganga cheruvuku iravai metlu kattaaru.", 2, [
    S("a flight of twenty stone steps down into a temple tank, each step a carved white slab laid face up",
      "sculptures turned into steps", "water at the bottom, feet walking on the carvings", "high angle, 28 mm lens",
      Sx="a village temple tank in Andhra with stone steps", P="village women in sarees with brass pots, from behind",
      label="20 STEPS", te="ఇరవై మెట్లు"),
], search="temple tank steps Andhra")
B("temple", "కొన్ని రాళ్ళు అమరేశ్వరుడి గుడిలో, గర్భగుడికి మెట్లుగా మారిపోయాయి.",
  "Konni raallu Amareshvarudi gudilo, garbhagudiki metlugaa maaripoyaayi.", 2, [
    P("Amareswara temple Amaravati", "zoom_in"),
], search="Amareswara temple Amaravati")
B("lime", "మిగిలిన చాలా రాళ్ళను ఊరి జనం, సున్నం బట్టీల్లో కాల్చి సున్నంగా మార్చేశారు.",
  "Migilina chaalaa raallanu oori janam, sunnam batteello kaalchi sunnamgaa maarchesaaru.", 2,
  scene=CHECK("చెక్కిన పలకలు ఎక్కడికి?", [("ఇళ్ళ గోడలు", False, 0.6), ("చెరువు మెట్లు", False, 1.6),
                                          ("గుడి మెట్లు", False, 2.6), ("సున్నం బట్టీ", False, 3.6)]),
  visual="checklist: where the carved slabs went", search="lime kiln India")
CUR.update(S=KILN, P=VILLAGERS, L="orange firelight and white smoke", G=G_WARM)
B("kiln", "రెండు వేల ఏళ్ళ నాటి కళ, ఇళ్ళ గోడలకు పూసే సున్నం అయిపోయింది.",
  "Rendu vela ella naati kala, illa godalaku poose sunnam aipoyindhi.", 2, [
    S("a carved white stone with a seated figure tipping into the glowing mouth of a lime kiln",
      "art becoming lime", "sparks, white smoke, a man pushing it with a pole", "medium close-up, 50 mm lens", v=(
          "a carved white stone fragment with a small seated figure rests on the rim of a glowing lime kiln.",
          "a wooden pole pushes it; it tips and slides into the orange fire.",
          "white smoke bursts up and the carving disappears into the glow.",
          "slow push in, slightly high",
          "real fire, embers and smoke; the stone falls naturally, no explosions",
          "crackling fire, a heavy thud, wind"), frm="text"),
], reveal=True, search="lime kiln India")
CUR.update(S=TOWN, L=GOLD)
B("until", "ఈ విధ్వంసం ఎయిటీన్ సిక్స్టీన్ మార్చి దాకా ఆగలేదు.",
  "Ee vidhvamsam eighteen sixteen March dhaakaa aagaledhu.", 2, [
    S("the mound now a wide ruin of pits and spoil heaps, a few broken pillars sticking up",
      "years of digging", "goats, a half-dug reservoir, a lone palm", "wide shot, 24 mm lens", Sx=DIG, P=NOBODY,
      motion="zoom_out"),
], search="Amaravati stupa plan 1817")
B("death", "అదే ఏడాది ఆగస్ట్‌లో రాజా హఠాత్తుగా చనిపోయాడు. చెరువు పని అక్కడే ఆగిపోయింది.",
  "Adhe edaadhi August lo raajaa hathaatthugaa chanipoyaadu. Cheruvu pani akkade aagipoyindhi.", 2, [
    S("an abandoned half-dug square reservoir with tools left lying, a funeral lamp in the distance",
      "the work stops forever", "a broken basket, a crowbar in the mud, an empty path",
      "wide static shot, 35 mm lens", Sx=DIG, P=NOBODY, L="grey evening light", G=G_MYST),
], search="Amaravati stupa ruins")

# ================================================================ 3 MACKENZIE'S DRAWINGS
CUR.update(S=CAMP, W=CLEAR, L=SUN, G=G_WARM, P=SAHIB)
B("mack", "ఈ మధ్యలో, ఒక స్కాటిష్ సర్వేయర్ ఈ దిబ్బ గురించి విన్నాడు. పేరు కాలిన్ మెకంజీ.",
  "Ee madhyalo, oka Scottish surveyor ee dhibba gurinchi vinnaadu. Peru Colin Mackenzie.", 3, [
    S(f"{SAHIB} reading a letter by lamplight in a tent, a map of the Krishna district spread out",
      "the surveyor hears of the mound", "a brass compass, a quill, a telescope", "medium shot, 50 mm lens",
      L=LAMP, label="COLIN MACKENZIE"),
], search="Colin Mackenzie surveyor")
B("1798", "సెవెంటీన్ నైంటీ ఎయిట్‌లో, ఆయన మొదటిసారి అమరావతి వచ్చాడు.",
  "Seventeen ninety eight lo, aayana modhatisaari Amaraavathi vachchaadu.", 3, [
    S(f"{SAHIB} on horseback with two Indian assistants arriving at the edge of the dug-up mound",
      "the first visit", "workers pausing to look, broken slabs in the trench", "wide shot, 35 mm lens",
      P=f"{SAHIB} and two Telugu assistants in white turbans"),
], search="Amaravati stupa 1816 drawing")
B("brick16", "అక్కడ ఆయన చూసిన ఇటుక ఒక్కొక్కటీ, పదహారు అంగుళాల చతురస్రం, నాలుగు అంగుళాల మందం.",
  "Akkada aayana choosina ituka okkokkatee, padhahaaru angulaala chathurasram, naalugu angulaala mandham.", 3, [
    S(f"{SAHIB} kneeling in a trench and measuring one huge ancient brick with a folding ruler",
      "measuring the giant bricks", "a wall of the same huge bricks behind him, a notebook on his knee",
      "close-up, 50 mm lens", Sx=DIG, label="16 INCHES", te="పదహారు అంగుళాలు"),
], search="ancient brick India")
B("brick8", "అంటే ఒక్క పాత ఇటుకలో, మన మామూలు ఇటుకలు దాదాపు ఎనిమిది పడతాయి.",
  "Ante okka paatha itukalo, mana maamoolu itukalu dhaadhaapu enimidhi padathaayi.", 3,
  scene=SPLIT("ancient brick India stupa", "16 x 16 x 4", "red brick", "9 x 4.5 x 3"),
  visual="split: the stupa's giant brick vs an ordinary brick", search="old brick India")
B("couldnot", "చూశాడు, కొన్ని స్కెచ్‌లు వేయించాడు. కానీ శక్తివంతమైన జమీందారును ఆపలేకపోయాడు.",
  "Choosaadu, konni sketches veyinchaadu. Kaani shakthivanthamaina jameendhaarunu aapalekapoyaadu.", 3, [
    S(f"{SAHIB} watching helplessly as the raja's men keep digging and carrying slabs away",
      "powerless to stop it", "a sketchbook in his hand, a guard with a spear blocking the way",
      "over-the-shoulder medium shot, 50 mm lens", P=f"{SAHIB} and Telugu workers"),
], search="Mackenzie drawing Amaravati")
B("1816", "ఎయిటీన్ సిక్స్టీన్ మార్చిలో ఆయన మళ్ళీ వచ్చాడు. ఈసారి సర్వేయర్ జనరల్‌గా.",
  "Eighteen sixteen March lo aayana malli vachchaadu. Eesaari Surveyor General gaa.", 3, [
    S(f"{SAHIB} older now, in a dark uniform coat, walking up to the ruined mound with a team carrying drawing boards",
      "the return", "assistants with measuring chains and easels, palm trees", "wide shot, 28 mm lens",
      P=f"{SAHIB} with British and Indian assistants", label="1816"),
], search="Colin Mackenzie")
B("gone", "వచ్చి చూస్తే లెక్క తప్పింది. స్తూపం గుమ్మటం మొత్తం మాయమైపోయింది.",
  "Vachchi choosthe lekka thappindhi. Sthoopam gummatam mottham maayamaipoyindhi.", 3, [
    S("where the dome once stood there is only a huge water-filled square pit, broken slabs around it",
      "the dome is gone", "a surveyor's shadow on the edge, scattered bricks", "high wide shot, 20 mm lens",
      Sx=DIG, P=NOBODY, G=G_MYST),
], reveal=True, search="Amaravati stupa plan 1817")
B("draw", "మెకంజీ టీమ్ ఎయిటీన్ సెవెంటీన్ అక్టోబర్ దాకా అక్కడే ఉండి, రాళ్ళను గీసింది.",
  "Mackenzie team eighteen seventeen October dhaakaa akkade undi, raallanu geesindhi.", 3, [
    S("draftsmen at easels under a banyan tree drawing carved slabs propped up in front of them",
      "drawing every stone", "ink, watercolour boxes, measuring rods beside each slab", "medium wide shot, 35 mm",
      P="British and Indian draftsmen of 1817 in their 20s-40s: shirt sleeves, turbans, seen from the side"),
    P("Mackenzie Amaravati drawing British Library", "zoom_in"),
], search="Mackenzie Amaravati drawing")
B("85", "ఆ బొమ్మలు మొత్తం ఎనభై ఐదు షీట్లు. ఇప్పుడు లండన్ బ్రిటిష్ లైబ్రరీలో ఉన్నాయి.",
  "Aa bommalu mottham enabhai aidhu sheets. Ippudu London British Library lo unnaayi.", 3, [
    S("an old leather-bound album open on a library table, a watercolour drawing of a carved stupa slab inside",
      "the album today", "white cotton gloves, a reading lamp, numbered pages", "top-down close-up, 50 mm lens",
      Sx="a quiet modern rare-books reading room", W=STILL, L=SPOT, P=NOBODY, label="85 SHEETS",
      te="ఎనభై ఐదు షీట్లు"),
], search="British Library Mackenzie collection")
B("blcat", "బ్రిటిష్ లైబ్రరీ కేటలాగ్‌లోనే ఒక లైన్ ఉంది. ఇది చూడండి.",
  "British Library catalogue lone oka line undhi. Idhi choodandi.", 3,
  scene=DOC("85 sheets of drawings of the site and sculptures at Amaravati and two notes, 1816-20 (WD1061)",
            "British Library, Search Archives, WD1061: " + BL, "TWENTY THREE",
            ["Besides maps and plans of this early Buddhist site, the album contains drawings of the sculptures "
             "that once encircled the stupa.",
             "Twenty three of the sculptures drawn in this album are now in the British Museum and are identified "
             "by their BM accession numbers in brackets."],
            "Twenty three of the sculptures drawn in this album are now in the British Museum"),
  visual="document: British Library catalogue of the Mackenzie album", search="Mackenzie album Amaravati")
CUR.update(S=MOUND, P=NOBODY, L=GOLD)
B("23", "ఆ బొమ్మల్లో ఉన్న ఇరవై మూడు శిల్పాలు, ఇప్పుడు బ్రిటిష్ మ్యూజియంలో ఉన్నాయి.",
  "Aa bommallo unna iravai moodu shilpaalu, ippudu British Museum lo unnaayi.", 3, [
    P("Amaravati sculpture British Museum", "zoom_in"),
], search="Amaravati sculpture British Museum")
B("rest", "మరి మిగతావి? బర్జెస్ రాసిన మాట గుండెను పిండేస్తుంది.",
  "Mari migathaavi? Burgess raasina maata gundenu pindesthundhi.", 3, [
    S("a single watercolour drawing of a carved slab lying beside an empty patch of earth where that slab once was",
      "the drawing survives, the stone doesn't", "wind moving the paper, dust", "close-up, 50 mm lens",
      W="dry wind", G=G_MYST),
], search="Mackenzie drawing Amaravati")
B("perish", "గీయడానికి బయటకు తీసిన చాలా రాళ్ళు, బహుశా తర్వాత సున్నంలోకే వెళ్ళిపోయాయి.",
  "Geeyadaaniki bayataku theesina chaalaa raallu, bahushaa tharvaatha sunnamlone vellipoyaayi.", 3, [
    S("rows of exposed carved slabs left in the open after the draftsmen left, villagers carrying one towards smoke",
      "left exposed, then lost", "empty easels, a distant kiln smoking", "wide shot, 28 mm lens",
      P=VILLAGERS, cue="సున్నంలోకే"),
], search="Amaravati sculpture fragments")
B("onlydraw", "అంటే చాలా శిల్పాలకు ఈరోజు మిగిలింది, ఆ పాత బొమ్మలు మాత్రమే.",
  "Ante chaalaa shilpaalaku eeroju migilindhi, aa paatha bommalu maathrame.", 3, [
    P("Mackenzie drawing Amaravati sculpture", "zoom_out"),
], search="Mackenzie drawing Amaravati sculpture")
CUR.update(S=COAST, P=BRITS, L=SUN, W=HAZE)
B("masuli", "ఇంకో విషయం, మెకంజీ టీమ్ కొన్ని రాళ్ళను సముద్ర తీరంలోని మచిలీపట్నం పంపింది.",
  "Inko vishayam, Mackenzie team konni raallanu samudhra theeramloni Machilipatnam pampindhi.", 3,
  scene=MAP([(AMR, "AMARAVATI", 0.4), (MCH, "MACHILIPATNAM", 1.6)], [[79.9, 15.8], [81.5, 16.9]],
            routes=[(AMR, MCH, 1.0)]),
  visual="map: Amaravati to Machilipatnam", search="Machilipatnam")
B("robertson", "అక్కడ రాబర్ట్‌సన్ అనే కంపెనీ ఆఫీసర్, ఒక వింత పని చేశాడు.",
  "Akkada Robertson ane company officer, oka vintha pani chesaadu.", 3, [
    S("a young East India Company officer in a white coat proudly showing a sketch plan to a local mason",
      "the strange plan", "the market behind, palm shade, a builder's line", "medium shot, 50 mm lens",
      P="a young British East India Company officer in his 20s and a Telugu mason in a turban"),
], search="Masulipatam 19th century")
B("monument", "మార్కెట్‌ని అందంగా చేయడానికి, ముప్పై ఏడు అమరావతి శిల్పాలతో ఒక దిబ్బ కట్టాడు!",
  "Marketni andhamgaa cheyadaaniki, muppai edu Amaraavathi shilpaalatho oka dhibba kattaadu!", 3, [
    S("a strange round decorative mound in a market square built of carved white Buddhist slabs set into brick",
      "Robertson's Mound", "vegetable sellers around it, a cow, a bullock cart", "wide shot, 28 mm lens",
      P="Telugu market people of 1820 in dhotis and sarees", label="37", te="ముప్పై ఏడు శిల్పాలు"),
], reveal=True, search="Masulipatam market")
B("named", "ఊళ్ళో జనం దాన్ని రాబర్ట్‌సన్స్ మౌండ్ అని పిలిచేవారు.",
  "Oollo janam dhaanni Robertson's Mound ani pilichevaaru.", 3, [
    S("children sitting on the carved stone mound in the market, one boy tracing a carved horse with his finger",
      "the market's odd landmark", "afternoon shade, baskets of fruit", "medium shot, 35 mm lens",
      P="Telugu village children of 6-10 in small cotton clothes, playing", cue="మౌండ్"),
], search="Masulipatam market")
B("adam", "ఎయిటీన్ థర్టీస్‌లో మద్రాస్ గవర్నర్ దాన్ని చూసి, మ్యూజియానికి పంపమన్నాడు.",
  "Eighteen thirties lo Madras Governor dhaanni choosi, museum ki pampamannaadu.", 3, [
    S("a British governor in a plumed hat pointing at the carved mound from his carriage, an aide writing the order",
      "the governor's order", "parasol bearers, dust, the market crowd", "medium wide shot, 35 mm lens",
      P="a British colonial governor of the 1830s in his 50s and his aides; no famous face"),
], search="Madras Presidency governor 1830s")
B("20yrs", "కానీ ఆ ఆర్డర్ అమలు కావడానికి, ఇరవై ఏళ్ళకు పైనే పట్టింది.",
  "Kaani aa order amalu kaavadaaniki, iravai ellaku paine pattindhi.", 3,
  scene=DOC("The Buddhist Stupas of Amaravati and Jaggayyapeta",
            "James Burgess, Archaeological Survey of Southern India, 1887 (archive.org): " + BURGESS,
            "MORE THAN TWENTY YEARS",
            ["Fortunately they were seen by Sir Frederick Adam, Governor of Madras, when on tour in 1835, and, struck "
             "by their extreme interest, he ordered them to be sent to Madras, to be better cared for in the Museum of "
             "the Literary Society.",
             "This order, however, was not carried out for more than twenty years after."],
            "This order, however, was not carried out for more than twenty years after."),
  visual="document: Burgess on the governor's order delayed twenty years", search="Masulipatam old town")
B("garden", "ఈలోగా కొన్ని మంచి రాళ్ళు, ఆఫీసర్ల ఇళ్ళ తోటల్లోకి చేరిపోయాయి.",
  "Eelogaa konni manchi raallu, officerla illa thotalloki cheripoyaayi.", 3, [
    S("a carved Buddhist slab used as a garden ornament in a colonial bungalow garden, a teacup on it",
      "art as garden decoration", "roses, a cane chair, a servant with a tray seen from behind",
      "medium shot, 50 mm lens", Sx="a colonial bungalow garden in Masulipatam, 1830s", P=NOBODY),
], search="colonial bungalow garden India")
CUR.update(S=MOUND, P=NOBODY)
B("cliff3", "కానీ అమరావతి దగ్గర, ఇంకో ఆఫీసర్ పెద్ద తవ్వకానికి రెడీ అవుతున్నాడు.",
  "Kaani Amaraavathi dhaggara, inko officer peddha thavvakaaniki ready avuthunnaadu.", 3, [
    S("a British officer's boots stepping onto the ruined Amaravati mound, a spade handed to him",
      "the next dig begins", "workers waiting with baskets, morning mist", "low close shot, 35 mm lens",
      P="a British officer seen only from the knees down and Telugu workers", L=GOLD),
], search="Amaravati stupa")

# ================================================================ 4 THE ELLIOT MARBLES
CUR.update(S=MOUND, P=SAHIB, L=SUN, W=CLEAR, G=G_WARM)
B("elliot", "ఎయిటీన్ ఫార్టీ ఫైవ్. గుంటూరు కమిషనర్ వాల్టర్ ఎలియట్ అమరావతి వచ్చాడు.",
  "Eighteen forty five. Guntur Commissioner Walter Elliot Amaraavathi vachchaadu.", 4, [
    S(f"{SAHIB} arriving at the bare Amaravati mound with a hired gang of workers, looking around",
      "the commissioner arrives", "a notebook, a horse tied to a palm, flat bare earth", "wide shot, 28 mm lens",
      label="1845"),
], search="Walter Elliot Madras")
B("nothing", "మెకంజీ రిపోర్ట్ చదివి వచ్చాడు. కానీ నేల మీద ఒక్క రాయి కూడా కనిపించలేదు.",
  "Mackenzie report chadhivi vachchaadu. Kaani nela meedha okka raayi koodaa kanipinchaledhu.", 4, [
    S(f"{SAHIB} holding an old printed report and staring at flat bare ground with no stones anywhere",
      "nothing left above ground", "heat shimmer, a dry thorn bush", "medium shot, 50 mm lens", cue="నేల"),
], search="Amaravati stupa site")
B("lion", "పశ్చిమ గేటు దగ్గర ఊరికే తవ్వడం మొదలుపెట్టాడు. మొదట దొరికింది... ఒక రాతి సింహం!",
  "Pashchima gate dhaggara oorike thavvadam modhalupettaadu. Modhata dhorikindhi... oka raathi simham!", 4, [
    S("a carved stone lion lying on its side half-buried in a trench, workers clearing earth from its mane",
      "the first find", "a crowbar, sweat, sunlight on the stone mane", "close-up, 50 mm lens",
      P="Telugu workers of the 1840s in dhotis, hands only and backs"),
    P("Amaravati lion sculpture", "zoom_in"),
], reveal=True, search="Amaravati lion sculpture")
B("79", "కొన్ని నెలల్లోనే, డెబ్బై తొమ్మిది శిల్పాలు తవ్వి మద్రాస్‌కి పంపేశాడు.",
  "Konni nelallone, debbai thommidhi shilpaalu thavvi Madras ki pampesaadu.", 4, [
    S("a long line of bullock carts loaded with carved slabs leaving the mound, dust rising",
      "79 sculptures leave Amaravati", "numbers chalked on each slab", "high wide shot, 24 mm lens",
      P="Telugu cart drivers of the 1840s, seen from behind", motion="pan_right", label="79",
      te="డెబ్బై తొమ్మిది"),
], search="bullock cart India 19th century", callout="79", callout_sub="ఎలియట్ తవ్విన శిల్పాలు")
B("tomadras", "మచిలీపట్నం రేవు నుంచి, ఆ రాళ్ళు మద్రాస్ చేరాయి.",
  "Machilipatnam revu nunchi, aa raallu Madras cheraayi.", 4,
  scene=MAP([(AMR, "AMARAVATI", 0.3), (MCH, "MACHILIPATNAM", 0.9), (CHN, "MADRAS", 2.2)],
            [[79.4, 12.6], [81.6, 17.0]], routes=[(AMR, MCH, 0.6), (MCH, CHN, 1.6)]),
  visual="map: Amaravati, Machilipatnam port, Madras", search="Chennai Government Museum")
CUR.update(S=MADRAS, P=NOBODY, W=RAIN, L=GREY, G=G_COLD)
B("lawn", "మద్రాస్‌లో వాటిని కాలేజీ ముందు, పచ్చిక మీద పడేశారు.",
  "Madras lo vaatini college mundhu, pachchika meedha padesaaru.", 4, [
    S("dozens of carved white slabs lying flat on an open lawn in front of an old colonial college building",
      "left on the grass", "a goat walking between them, crows on a slab", "wide shot, 24 mm lens", W=CLEAR,
      L=SUN, G=G_WARM),
], search="Fort St George Madras old college")
B("14", "ఎండకు ఎండాయి, వానకు తడిశాయి. ఒకటి రెండు కాదు, పద్నాలుగేళ్ళు!",
  "Endaku endaayi, vaanaku thadishaayi. Okati rendu kaadhu, padhnaalugellu!", 4, [
    S("the same slabs in pouring monsoon rain, water filling the carvings, moss creeping over them",
      "fourteen years in the open", "rain splashing, a dark sky", "low close shot, 35 mm lens", v=(
          "carved white slabs lie on a lawn in harsh sunlight, the grass dry.",
          "the light darkens and heavy monsoon rain starts beating down on the carvings.",
          "water floods the carved grooves, green moss creeping over the edges as the rain keeps falling.",
          "slow push in, low",
          "real rain, splashes and running water; the stones stay still",
          "heavy rain, thunder far away"), frm="still"),
    F("monsoon rain", "monsoon rain India", "zoom_in"),
], search="monsoon rain India", callout="14 ఏళ్ళు", callout_sub="ఎండలో, వానలో")
B("lost2", "ఎవరూ పట్టించుకోలేదు. ఈలోగా రెండు శిల్పాలు ఏకంగా మాయమైపోయాయి.",
  "Evaroo pattinchukoledhu. Eelogaa rendu shilpaalu ekamgaa maayamaipoyaayi.", 4, [
    S("two empty rectangular pale patches in the grass where two slabs used to lie, the others around them",
      "two sculptures vanish", "flattened grass, footprints leading away", "high angle, 35 mm lens", W=CLEAR,
      L=SUN, G=G_MYST, label="MISSING", te="మాయం"),
], search="Amaravati sculpture Chennai museum")
CUR.update(S="a Victorian East India Company boardroom in London: long table, portraits, maps of India",
           P=BRITS, W=STILL, L="grey window light", G=G_COLD)
B("1853", "ఎయిటీన్ ఫిఫ్టీ త్రీలో, లండన్‌లోని కంపెనీ డైరెక్టర్లు వీటి గురించి ఆరా తీశారు.",
  "Eighteen fifty three lo, London loni company directorlu veeti gurinchi aaraa theeshaaru.", 4, [
    S("company directors around a long table reading a report about marbles in Madras", "London asks questions",
      "a ledger, quills, a map of India on the wall", "medium wide shot, 35 mm lens"),
], search="East India House London")
B("worthy", "ఇవి ఇంగ్లాండ్‌కి పంపేంత విలువైనవా కాదా అని తేల్చడానికి, బొమ్మలు గీయించారు.",
  "Ivi England ki pampentha viluvainavaa kaadhaa ani thelchadaaniki, bommalu geeyinchaaru.", 4, [
    S("an Indian artist in a turban drawing a carved slab on paper with fine ink lines on a Madras veranda",
      "drawn for the judges", "ink pots, a magnifying glass, the slab propped on a stand", "medium shot, 50 mm lens",
      Sx=MADRAS, P="a Tamil artist of the 1850s in his 40s: white turban, white dhoti, spectacles", W=CLEAR, L=SUN,
      G=G_WARM),
], search="Elliot Marbles drawing 1855")
B("quote2", "ఆ రికార్డ్‌లో రాసిన మాట, అక్షరాలా ఇదే.",
  "Aa record lo raasina maata, aksharaalaa idhe.", 4,
  scene=DOC("Early Buddhist Architecture in Context: The Great Stupa at Amaravati",
            "Akira Shimada, Brill 2013 (open access, OAPEN): " + SHIM, "WORTHY OF TRANSMISSION?",
            ["In 1854, drawings of the sculptures were made ‘to enable the Honorable Court to decide whether the "
             "marbles are worthy of transmission to England or not’."],
            "whether the marbles are worthy of transmission to England or not"),
  visual="document: the 1854 drawings 'worthy of transmission to England'", search="Elliot Marbles")
CUR.update(S="a cluttered study in 1850s Madras: books, papers, oil lamp", P=NOBODY, L=LAMP, G=G_WARM)
B("taylor", "ఇక్కడ ఇంకో కామెడీ జరిగింది. విలియం టేలర్ అనే రెవరెండ్, వీటికి లిస్ట్ రాశాడు.",
  "Ikkada inko comedy jarigindhi. William Taylor ane Reverend, veetiki list raasaadu.", 4, [
    S("an English clergyman in a black coat and white collar writing at a cluttered desk, a carved slab beside him",
      "the reverend at work", "stacks of paper, a magnifying glass, an inkwell", "medium shot, 50 mm lens",
      P="an English clergyman of the 1850s in his 60s, white hair, seen from the side"),
], search="Madras 1850s")
B("elgin", "గ్రీస్ ఎల్జిన్ మార్బుల్స్ లాగే, వీటికి ఎలియట్ మార్బుల్స్ అని పేరు పెట్టాడు.",
  "Greece Elgin Marbles laage, veetiki Elliot Marbles ani peru pettaadu.", 4,
  scene=SPLIT("Elgin Marbles British Museum", "ELGIN", "Amaravati sculpture British Museum", "ELLIOT"),
  visual="split: Elgin Marbles vs Elliot Marbles", search="Elgin Marbles")
B("greek", "రాళ్ళ మీద ఉన్న బ్రాహ్మీ అక్షరాలను, గ్రీకు అక్షరాలు అనుకున్నాడు.",
  "Raalla meedha unna Braahmee aksharaalanu, Greeku aksharaalu anukunnaadu.", 4, [
    S("a close-up of an ancient Brahmi inscription carved on white limestone, Greek letters ghosting over it",
      "the misreading", "a lamp, a magnifying glass, a notebook of wrong letters", "macro, 100 mm lens",
      G=G_MYST, label="BRAHMI ≠ GREEK", te="బ్రాహ్మీ లిపి"),
], search="Brahmi inscription Amaravati")
B("publish", "పైగా వాటికి ఒక సొంత అనువాదం రాసి, పబ్లిష్ కూడా చేశాడు!",
  "Paigaa vaatiki oka sontha anuvaadham raasi, publish koodaa chesaadu!", 4, [
    S("a freshly printed old report with nonsense translations, the ink still wet, a proud signature",
      "the wrong translation printed", "a printing press tray, stacked pages", "top-down close-up, 50 mm lens"),
], search="old printed book 1856")
B("nonsense", "బర్జెస్ తర్వాత ఆ అనువాదాన్ని, సింపుల్‌గా అర్థం లేనిదని తేల్చి చెప్పాడు.",
  "Burgess tharvaatha aa anuvaadhaanni, simple gaa artham lenidhani thelchi cheppaadu.", 4, [
    S("a stern Victorian scholar striking through lines of an old report with a red pencil",
      "the verdict", "spectacles on the desk, Burgess's own drawings of inscriptions", "close-up, 85 mm lens",
      P="a Scottish scholar of the 1880s in his 50s with a big beard, seen from the side"),
], search="James Burgess archaeologist")
CUR.update(S=MADRAS, P=NOBODY, W=CLEAR, L=SUN, G=G_WARM)
B("tripe", "ఎయిటీన్ ఫిఫ్టీ ఎయిట్‌లో, లినియస్ ట్రైప్ అనే ఫోటోగ్రాఫర్ వీటిని ఫోటోలు తీశాడు.",
  "Eighteen fifty eight lo, Linnaeus Tripe ane photographer veetini photolu theeshaadu.", 4, [
    S("a big wooden box camera on a tripod in front of a group of carved slabs propped against a museum wall",
      "the first photographs", "a black cloth over the camera, glass plates in a box", "medium wide shot, 35 mm",
      P="a Victorian photographer in his 30s under a black cloth, seen from behind", label="1858"),
], search="Linnaeus Tripe Elliot Marbles")
B("met", "ఆ పాత ఫోటోలు ఇప్పటికీ, న్యూయార్క్‌లోని మెట్ మ్యూజియం కలెక్షన్‌లో ఉన్నాయి.",
  "Aa paatha photolu ippatikee, New York loni Met Museum collection lo unnaayi.", 4, [
    P("Linnaeus Tripe Central Museum Madras", "zoom_in"),
], search="Linnaeus Tripe Central Museum Madras")
B("sum", "ఫైనల్‌గా లెక్క తేలింది. మొత్తం నూట ఇరవై శిల్పాలు.",
  "Finalgaa lekka thelindhi. Mottham noota iravai shilpaalu.", 4,
  scene=CHECK("లండన్‌కి వెళ్ళిన లెక్క", [("ఎలియట్: 79 − 2", True, 0.5), ("రాబర్ట్‌సన్ దిబ్బ: 37", True, 1.4),
                                       ("కొత్తగా చేరినవి: 6", True, 2.3), ("మొత్తం: 120", True, 3.2)]),
  visual="checklist: 79 - 2 + 37 + 6 = 120", search="Amaravati sculptures British Museum",
  callout="120", callout_sub="శిల్పాలు")
CUR.update(S=SEA, P=NOBODY, W="storm clouds, rough sea, spray", L=GREY, G=G_COLD)
B("ship", "ఎయిటీన్ ఫిఫ్టీ నైన్‌లో, ఆ నూట ఇరవై రాళ్ళు ఓడ ఎక్కాయి... లండన్‌కి.",
  "Eighteen fifty nine lo, aa noota iravai raallu oda ekkaayi... London ki.", 4, [
    S("a three-masted sailing cargo ship ploughing through grey waves, wooden crates stencilled MADRAS on its deck",
      "the voyage to London", "sea spray, ropes, a gull", "wide shot, 24 mm lens", v=(
          "a three-masted cargo ship sails out over grey waves, crates lashed on its deck.",
          "a big wave lifts the bow and spray bursts over the crates.",
          "the ship heels and carries on towards a dark horizon.",
          "slow tracking shot alongside, then drifting back",
          "realistic ocean waves, spray and sails in wind",
          "waves, creaking wood, wind in the rigging"), frm="text", label="1859"),
    F("sea waves", "sailing ship sea", "pan_right"),
], reveal=True, search="sailing ship 19th century")
B("journey", "మన ఆంధ్రా శిల్పాలు, ఇంగ్లాండ్ ప్రయాణం మొదలుపెట్టాయి.",
  "Mana Aandhraa shilpaalu, England prayaanam modhalupettaayi.", 4, [
    S("inside a dark ship's hold, crates creaking, a lantern swinging, a carved lotus visible through a broken slat",
      "inside the hold", "ropes, water dripping, straw packing", "medium close-up, 35 mm lens", W=STILL, L=LAMP,
      G=G_MYST),
], search="ship hold 19th century")
B("cliff4", "కానీ లండన్‌లో వాటి కోసం ఎదురుచూసింది, ఇంకో పెద్ద అవమానం.",
  "Kaani London lo vaati kosam edhuruchoosindhi, inko peddha avamaanam.", 4, [
    S("a foggy grey London riverside seen from the deck of an arriving ship, warehouses looming",
      "arrival in fog", "cranes, chimneys, the dome of a church far away", "wide shot, 28 mm lens",
      Sx=WHARF, W=FOG),
], search="London docks 1860")

# ================================================================ 5 LONDON
CUR.update(S=SHOP, P=NOBODY, W=FOG, L=LAMP, G=G_COLD)
B("twist", "ఇప్పుడు మొదట్లో చెప్పిన బార్బర్ కథకి వద్దాం. అసలు ట్విస్ట్ ఇక్కడే ఉంది.",
  "Ippudu modhatlo cheppina barber kathaki vadhdhaam. Asalu twist ikkade undhi.", 5, [
    S("the barber shop at night, empty, the back door creaking open onto the dark yard", "back to the barber",
      "a gas lamp flickering, scissors on the counter", "slow push towards the door, 35 mm lens"),
], search="Victorian barber shop")
B("monti", "ఫెర్గూసన్ ఆ రాయిని అంతకుముందే, అదే వీధిలో మాంటీ అనే శిల్పి ఇంట్లో చూశాడు.",
  "Fergusson aa raayini anthakumundhe, adhe veedhilo Monti ane shilpi intlo choosaadu.", 5,
  scene=DOC("Tree and Serpent Worship", "James Fergusson, Tree and Serpent Worship, 2nd ed. (archive.org): " + FERG,
            "THE HISTORY OF THIS SLAB",
            ["The history of this slab is so curious that it may be worth recording.",
             "When I was at the Crystal Palace, Monti the sculptor one day asked me to come to his place in Great "
             "Marlborough Street to see a piece of Indian sculpture which belonged to a friend of his, and had been "
             "left in his charge."],
            "Monti the sculptor one day asked me to come to his place in Great Marlborough Street"),
  visual="document: Fergusson on the history of the barber's slab", search="Victorian sculptor studio")
B("casts", "ఎంత నచ్చిందంటే, దానికి మూడు అచ్చులు పోయించాడు.",
  "Entha nachchindhante, dhaaniki moodu achchulu poyinchaadu.", 5, [
    S("three white plaster casts of the same carved slab drying in a row on a workshop table",
      "three copies", "plaster dust, buckets, moulds", "medium shot, 50 mm lens",
      Sx="a Victorian plaster workshop", L=LAMP, label="3 CASTS", te="మూడు అచ్చులు"),
], search="plaster cast workshop")
B("fire", "రెండు అచ్చులు ఒక అగ్నిప్రమాదంలో బూడిదైపోయాయి. అసలు రాయి ఏమైందో తెలీలేదు.",
  "Rendu achchulu oka agnipramaadhamlo boodidhaipoyaayi. Asalu raayi emaindho theleledhu.", 5, [
    S("a great Victorian glass exhibition hall on fire at night, flames behind iron and glass", "the fire",
      "smoke, sparks, a crowd far away", "wide shot, 28 mm lens", P=LONDONERS, W=NIGHT,
      L="orange firelight against the night", G=G_COLD),
], search="Crystal Palace fire 1866")
B("cellar", "ఏళ్ళ తర్వాత బ్రిటిష్ మ్యూజియం ఆఫీసర్ అన్నాడు, మా సెల్లార్‌లో ఒక పలక ఉంది.",
  "Ella tharvaatha British Museum officer annaadu, maa cellar lo oka palaka undhi.", 5, [
    S("a museum official leading a scholar down narrow stone stairs into a dark cellar with a lantern",
      "into the cellar", "the lantern swinging, shadows on brick vaults", "medium shot from behind, 35 mm lens",
      Sx=CELLAR, P="two Victorian gentlemen in dark coats seen from behind"),
], search="museum cellar")
B("same", "వెళ్ళి చూస్తే... అదే రాయి! బార్బర్ పెరట్లో దొరికిన అదే అమరావతి శిల్పం.",
  "Velli choosthe... adhe raayi! Barber perattlo dhorikina adhe Amaraavathi shilpam.", 5, [
    S("a lantern lifted in a dark museum cellar revealing the same carved white Amaravati slab propped against crates",
      "the stone is found again", "dust in the lantern beam, tiny carved figures catching the light",
      "slow push in, 35 mm lens", Sx=CELLAR, P="a Victorian scholar's hand holding a lantern", hero=True,
      label="FOUND", te="దొరికింది", v=(
          "darkness in a brick cellar; a lantern swings into frame.",
          "the lantern light sweeps across crates and lands on a pale carved stone slab.",
          "the carvings of tiny figures glow gold in the beam as the lantern stops still in front of it.",
          "slow push in towards the slab",
          "realistic lantern flame, dust motes in the beam; the slab stays still",
          "footsteps on stone, a creak, a low swell of music"), frm="still"),
], reveal=True, search="Amaravati drum frieze British Museum")
B("path", "శిల్పి ఇల్లు, బార్బర్ పెరడు, మ్యూజియం సెల్లార్. ఒక్క రాయికి ఎన్ని మలుపులో!",
  "Shilpi illu, barber peradu, museum cellar. Okka raayiki enni malupulo!", 5, [
    S("three small glowing panels side by side: a sculptor's studio, a rainy back yard, a cellar, the same stone in "
      "each", "the stone's journey in one picture", "a dotted gold line joining them", "graphic triptych, 50 mm",
      Sx="a dark studio background with three glowing panels", L=SPOT, G=G_MYST),
], search="Amaravati sculpture British Museum")
B("unknown", "ఇది ఒక్క రాయి కథ మాత్రమే. మిగతా ముక్కలు ఏ దారుల్లో వెళ్ళాయో, రికార్డులే లేవు.",
  "Idhi okka raayi katha maathrame. Migathaa mukkalu e dhaarullo vellaayo, recordule levu.", 5, [
    S("scattered carved fragments on a dark table with question-mark shaped shadows, an old map of India beneath",
      "the untraced pieces", "torn shipping labels, a broken seal", "top-down shot, 35 mm lens", Sx=CELLAR,
      L=SPOT),
], search="Amaravati sculpture fragments")
B("arrive", "అదే ఎయిటీన్ సిక్స్టీ ఏప్రిల్‌లో, మద్రాస్ ఓడ కూడా లండన్ చేరింది.",
  "Adhe eighteen sixty April lo, Madras oda koodaa London cherindhi.", 5,
  scene=MAP([(CHN, "MADRAS", 0.3), (LDN, "LONDON", 2.0)], [[-20.0, 0.0], [90.0, 58.0]],
            routes=[(CHN, LDN, 0.8)]),
  visual="map: Madras to London", search="London 1860")
CUR.update(S=WHARF, P=LONDONERS, W=FOG, L=GREY, G=G_COLD)
B("company", "కానీ టైమింగ్ అస్సలు బాలేదు. తిరుగుబాటు తర్వాత ఈస్ట్ ఇండియా కంపెనీయే రద్దయిపోయింది.",
  "Kaani timing assalu baaledhu. Thirugubaatu tharvaatha East India Companye radhdhaipoyindhi.", 5, [
    S("workmen taking down a painted East India Company sign from a London building in the fog",
      "the company is gone", "ladders, a cart, puddles", "medium wide shot, 35 mm lens"),
], search="East India House London")
B("noroom", "కంపెనీ మ్యూజియం మూతపడింది. నూట ఇరవై రాళ్ళు పెట్టడానికి చోటే లేదు.",
  "Company museum moothapadindhi. Noota iravai raallu pettadaaniki chote ledhu.", 5, [
    S("crates of stones stacked outside a locked museum door with a closed sign hanging", "nowhere to go",
      "rain, a confused porter with a list", "medium shot, 35 mm lens"),
], search="London 1860 street")
B("wharf", "ఏడాది పాటు, థేమ్స్ ఒడ్డున బీల్స్ వార్ఫ్ అనే రేవు గోడౌన్‌లో పడి ఉన్నాయి.",
  "Edaadhi paatu, Thames odduna Beale's Wharf ane revu godown lo padi unnaayi.", 5, [
    S("crates of carved stones stacked in a damp riverside warehouse, river light through the gaps",
      "a year at the wharf", "coal sacks, rope, a cat", "wide shot, 28 mm lens", P=NOBODY),
    F("london thames", "Thames river London", "pan_left"),
], search="Thames wharf Victorian")
CUR.update(S=COACH, P=NOBODY, W=STILL, L=LAMP, G=G_COLD)
B("coach", "తర్వాత ఫైఫ్ హౌస్ అనే బిల్డింగ్ వెనక, గుర్రపు బండ్ల షెడ్డులోకి తోసేశారు.",
  "Tharvaatha Fife House ane building venaka, gurrapu bandla sheddu loki thosesaaru.", 5, [
    S("porters shoving crates of carved stones into a dark coach house next to old carriages",
      "into the coach house", "straw, harness on the walls, a horse looking on", "medium wide shot, 35 mm lens",
      P="Victorian porters in flat caps, seen from behind", label="FIFE HOUSE"),
], search="Fife House Whitehall")
B("rubbish", "అక్కడ రకరకాల చెత్త కింద, ఏళ్ళ తరబడి ఎవరికీ కనిపించకుండా పడి ఉన్నాయి.",
  "Akkada rakarakaala chettha kindha, ella tharabadi evarikee kanipinchakundaa padi unnaayi.", 5, [
    S("carved white slabs buried under sacks, broken chairs and rubbish in a dark coach house",
      "buried under rubbish", "cobwebs, dust, a sliver of light from the door", "slow push in, 35 mm lens", v=(
          "a dark coach house full of sacks, broken furniture and rubbish, a thin beam of light from the door.",
          "dust drifts through the beam; the camera moves slowly over the heaps.",
          "a carved lotus medallion and tiny figures show between the sacks, grey with dust.",
          "slow push in, slightly low",
          "dust motes drifting, no moving objects",
          "silence, a drip, a distant cart"), frm="still"),
], search="Victorian coach house")
CUR.update(P=SAHIB)
B("1867", "ఎయిటీన్ సిక్స్టీ సెవెన్ జనవరిలో, ఫెర్గూసన్‌కి అనుకోకుండా వీటి సంగతి తెలిసింది.",
  "Eighteen sixty seven January lo, Fergusson ki anukokundaa veeti sangathi thelisindhi.", 5,
  scene=DOC("Tree and Serpent Worship", "James Fergusson, Tree and Serpent Worship, 2nd ed. (archive.org): " + FERG,
            "BURIED UNDER RUBBISH",
            ["There was no proper place for their reception, and the greater part of them were consequently stowed "
             "away in the coach-house of Fife House, where they remained buried under rubbish of all sorts till "
             "accidentally I heard of their existence in January 1867."],
            "buried under rubbish of all sorts"),
  visual="document: Fergusson on the coach house", search="Fife House")
B("photo", "అన్నిటినీ బయటికి తీయించి, ఒక్కొక్కటీ ఒకే స్కేల్‌లో ఫోటో తీయించాడు.",
  "Annitinee bayatiki theeyinchi, okkokkatee oke scale lo photo theeyinchaadu.", 5, [
    S(f"carved slabs laid out in rows in a London courtyard, {SAHIB} directing a photographer with a box camera",
      "every stone photographed", "measuring rods beside each slab, a grey sky", "high wide shot, 28 mm lens",
      W=FOG, L=GREY, P=f"{SAHIB} and a Victorian photographer"),
], search="Fergusson Amaravati photograph")
B("jigsaw", "ఆ ఫోటోలను జిగ్సా పజిల్‌లా కలిపి, స్తూపం ఎలా ఉండేదో గీశాడు.",
  "Aa photolanu jigsaw puzzle laa kalipi, sthoopam elaa undedho geeshaadu.", 5, [
    S("photographs of carved slabs fitted together on a big table like a jigsaw, forming a drawing of the stupa",
      "the stupa rebuilt on paper", "pins, rulers, a lamp", "top-down shot, 35 mm lens", P=NOBODY,
      cue="జిగ్సా"),
    P("Fergusson Tree and Serpent Worship Amaravati plate", "zoom_out"),
], search="Fergusson Tree and Serpent Worship")
B("smog", "కానీ అప్పటికే లండన్ పొగ, దుమ్ము, మంచు కలిసి రాళ్ళను దెబ్బతీశాయి.",
  "Kaani appatike London poga, dhummu, manchu kalisi raallanu dhebbatheeshaayi.", 5, [
    S("a carved slab outdoors in black London smog and frost, its surface crumbling, soot in the grooves",
      "London's air eats the stone", "icicles, coal smoke from chimneys", "close-up, 85 mm lens", Sx=WHARF, W=FOG,
      P=NOBODY),
], search="London smog 19th century")
B("eroded", "బయట గోడకు పెట్టిన కొన్ని రాళ్ళ మీద, బొమ్మలు దాదాపు చెరిగిపోయాయి.",
  "Bayata godaku pettina konni raalla meedha, bommalu dhaadhaapu cherigipoyaayi.", 5, [
    S("two weathered slabs fixed on the outer wall of a London mansion, the figures almost worn smooth",
      "carvings wiped away", "rain streaks, black soot, ivy", "medium shot, 50 mm lens", Sx=COACH, W=RAIN,
      L=GREY, P=NOBODY),
], search="weathered sculpture London")
B("moves", "ఇది ఇక్కడితో ఆగలేదు. ఎయిటీన్ సిక్స్టీ నైన్‌లో మళ్ళీ లాంబెత్‌లోని ఒక స్టోర్‌కి.",
  "Idhi ikkaditho aagaledhu. Eighteen sixty nine lo malli Lambeth loni oka store ki.", 5, [
    S("crates being loaded onto a horse-drawn wagon again in a foggy London street", "moved again",
      "a tired porter, a list of numbers", "wide shot, 28 mm lens", Sx=WHARF, P=LONDONERS),
], search="London horse wagon 1860s")
B("kens", "తర్వాత సౌత్ కెన్సింగ్టన్. ఇరవై ఏళ్ళలో ఎన్ని చోట్లు మారాయో లెక్కే లేదు.",
  "Tharvaatha South Kensington. Iravai ellalo enni chotlu maaraayo lekke ledhu.", 5,
  scene=MAP([(SWK, "BEALE'S WHARF 1860", 0.3), (WHL, "FIFE HOUSE 1861", 1.0), (LMB, "LAMBETH 1869", 1.7),
             (SKN, "SOUTH KENSINGTON 1875", 2.4), (LDN, "BRITISH MUSEUM 1880", 3.1)],
            [[-0.20, 51.485], [-0.08, 51.525]],
            routes=[(SWK, WHL, 0.7), (WHL, LMB, 1.4), (LMB, SKN, 2.1), (SKN, LDN, 2.8)]),
  visual="map: the stones' moves around London, 1860-1880", search="Victorian map of London")
CUR.update(S=STAIR, P=LONDONERS, W=STILL, L="soft daylight from high windows", G=G_EPIC)
B("1880", "ఎయిటీన్ ఎయిటీలో ఫైనల్‌గా, బ్రిటిష్ మ్యూజియం వాటికి శాశ్వత ఇల్లయింది.",
  "Eighteen eighty lo finalgaa, British Museum vaatiki shaashvatha illaindhi.", 5, [
    P("British Museum building", "zoom_out"),
], search="British Museum building")
B("stair", "మ్యూజియం పెద్ద మెట్ల గోడల వెంట, వాటిని వరుసగా అమర్చారు.",
  "Museum peddha metla godala venta, vaatini varusagaa amarchaaru.", 5, [
    S("carved Amaravati slabs fixed in a long row along the walls of a grand museum staircase, visitors climbing",
      "on the grand staircase", "brass handrails, top hats, long skirts", "low angle up the stairs, 24 mm lens",
      motion="pan_right"),
], search="British Museum staircase 19th century")
B("1992", "నైంటీన్ నైంటీ టూలో, వాటి కోసమే ఒక స్పెషల్ గ్యాలరీ తెరిచారు.",
  "Nineteen ninety two lo, vaati kosame oka special gallery therichaaru.", 5, [
    S("a quiet modern gallery of carved white Amaravati reliefs behind glass under soft spotlights",
      "the special gallery", "a reconstructed railing section, visitors in today's clothes seen from behind",
      "wide shot, 24 mm lens", Sx=GALLERY, L=SPOT, P="museum visitors of today seen from behind",
      label="ROOM 33a"),
], search="Amaravati Gallery British Museum")

# ================================================================ 6 WILL THEY COME HOME?
CUR.update(S=SITE, P=NOBODY, W=CLEAR, L=GOLD, G=G_WARM)
B("three", "ఇప్పుడు మన అమరావతి శిల్పాలు ఎక్కడెక్కడ ఉన్నాయి? మూడు ముఖ్యమైన చోట్ల.",
  "Ippudu mana Amaraavathi shilpaalu ekkadekkada unnaayi? Moodu mukhyamaina chotla.", 6, [
    S("three glowing museum doors side by side on a dark background, a carved slab silhouette in each",
      "three homes", "soft light, no text", "frontal graphic shot, 50 mm", Sx="a dark empty studio with a black backdrop", L=SPOT, G=G_MYST),
], search="Amaravati sculpture museum")
B("places", "ఒకటి లండన్ బ్రిటిష్ మ్యూజియం, రెండు చెన్నై ఎగ్మోర్ మ్యూజియం, మూడు అమరావతి మ్యూజియం.",
  "Okati London British Museum, rendu Chennai Egmore museum, moodu Amaraavathi museum.", 6,
  scene=CHECK("అమరావతి శిల్పాలు ఈరోజు", [("లండన్: బ్రిటిష్ మ్యూజియం", True, 0.6),
                                         ("చెన్నై: ఎగ్మోర్ మ్యూజియం", True, 2.0),
                                         ("అమరావతి: ఆర్కియాలజికల్ మ్యూజియం", True, 3.4)]),
  visual="checklist: where the Amaravati sculptures are today", search="Government Museum Chennai")
B("chennai", "ఎలియట్ తవ్విన రాళ్ళలో చాలావి, ఇప్పటికీ చెన్నై మ్యూజియంలోనే ఉన్నాయి.",
  "Elliot thavvina raallalo chaalaavi, ippatikee Chennai museum lone unnaayi.", 6, [
    P("Government Museum Chennai", "zoom_out"),
    P("Amaravati sculpture Chennai museum", "zoom_in"),
], search="Government Museum Chennai")
CUR.update(S=DIG, P=BRITS, L=SUN, G=G_WARM)
B("fight", "చెన్నైకి రాళ్ళు వెళ్ళడం కూడా, ఒక పెద్ద గొడవతోనే జరిగింది.",
  "Chennai ki raallu velladam koodaa, oka peddha godavathone jarigindhi.", 6, [
    S("two Victorian officials arguing over a carved slab in the dusty Amaravati pit, papers waving",
      "the quarrel", "workers waiting with ropes, a cart half loaded", "medium wide shot, 35 mm lens"),
], search="Amaravati stupa 1880 excavation")
B("burg81", "ఎయిటీన్ ఎయిటీ వన్ డిసెంబర్‌లో, ఆర్కియాలజికల్ సర్వే తరఫున జేమ్స్ బర్జెస్ అమరావతి వచ్చాడు.",
  "Eighteen eighty one December lo, Archaeological Survey tharaphuna James Burgess Amaraavathi vachchaadu.", 6, [
    S("a bearded Victorian archaeologist with a notebook walking to the edge of a huge empty pit where the stupa was",
      "Burgess arrives", "scattered numbered slabs, a few palms", "wide shot from behind, 28 mm lens",
      P="a Scottish scholar of the 1880s in his 40s with a big beard, seen from behind", label="1881"),
], search="James Burgess archaeologist")
B("pit", "చూస్తే స్తూపం ఉన్న చోట, ఒక పెద్ద గొయ్యి మాత్రమే మిగిలింది.",
  "Choosthe sthoopam unna chota, oka peddha goyyi maathrame migilindhi.", 6, [
    P("Amaravati stupa excavation 1880", "zoom_out"),
], search="Amaravati stupa excavation 1880")
B("175", "అక్కడి నుంచి నూట డెబ్బై ఐదు మంచి శిల్పాలు ఏరి, మద్రాస్ పంపాలనుకున్నాడు.",
  "Akkadi nunchi noota debbai aidhu manchi shilpaalu eri, Madras pampaalanukunnaadu.", 6, [
    S("rows of carved slabs with chalked numbers being sorted in the sun, the best ones marked with a red cross",
      "picking the best", "a ledger, a pencil, workers lifting one slab", "high angle, 28 mm lens", P=VILLAGERS,
      label="175"),
], search="Amaravati sculptures numbered", callout="175", callout_sub="మద్రాస్‌కి ఎంచిన శిల్పాలు")
B("cole", "కానీ కొత్త క్యూరేటర్ కోల్ అడ్డుపడ్డాడు. బర్జెస్ సైట్‌ని దోచేశాడని రాశాడు.",
  "Kaani kottha curator Cole addupaddaadu. Burgess site ni dhochesaadani raasaadu.", 6,
  scene=DOC("Early Buddhist Architecture in Context: The Great Stupa at Amaravati",
            "Akira Shimada, Brill 2013 (open access, OAPEN): " + SHIM, "RANSACKED THE PLACE",
            ["He selected 175 fine pieces and arranged to send them to Madras immediately.",
             "He also criticized Burgess's work, saying he had ‘ransacked the place’ and ‘monopolized the ground "
             "peculiarly important to my department.’"],
            "saying he had ‘ransacked the place’"),
  visual="document: Cole accuses Burgess of ransacking Amaravati", search="Amaravati")
B("won", "రెండు ప్రభుత్వ ఆఫీసుల మధ్య పొలిటికల్ గొడవ. ఫైనల్‌గా రాళ్ళు మద్రాస్ మ్యూజియంకే వెళ్ళాయి.",
  "Rendu prabhuthva officela madhya political godava. Finalgaa raallu Madras museum ke vellaayi.", 6, [
    P("Government Museum Chennai Amaravati gallery", "zoom_in"),
], search="Government Museum Chennai Amaravati gallery")
B("gudivada", "అదే కాలంలో గుడివాడలోని ఒక పాత స్తూపాన్ని, రోడ్ల కోసం ప్రభుత్వ శాఖే కూల్చేసింది.",
  "Adhe kaalamlo Gudivaada loni oka paatha sthoopaanni, rodla kosam prabhuthva shaakhe koolchesindhi.", 6, [
    S("labourers breaking an ancient brick stupa mound into rubble and loading it onto carts for a new road",
      "a stupa turned into a road", "a road roller far away, a British engineer with a map", "wide shot, 28 mm lens",
      Sx="an ancient brick stupa mound beside a dusty new road near Gudivada, Krishna district, 1871",
      P="Telugu labourers in dhotis and a British engineer, seen from the side"),
], search="Gudivada")
CUR.update(S=SITE, P=NOBODY, W=CLEAR, L=GOLD, G=G_WARM)
B("question", "ఇప్పుడు అసలు ప్రశ్న. ఈ రాళ్ళను ఎవరు కాపాడారు, ఎవరు నాశనం చేశారు?",
  "Ippudu asalu prashna. Ee raallanu evaru kaapaadaaru, evaru naasanam chesaaru?", 6, [
    S("a carved slab split down the middle by light: one half glowing in a museum, the other half crumbling in a "
      "lime kiln's smoke", "saved or destroyed", "dramatic split lighting", "frontal medium shot, 50 mm",
      Sx="a dark empty studio with a black backdrop", L="half warm spotlight, half orange fire", G=G_MYST),
], search="Amaravati sculpture")
B("blame1", "ఇటుకల కోసం తవ్విన జమీందారు ఒకవైపు, సున్నం కోసం కాల్చిన జనం ఇంకోవైపు.",
  "Itukala kosam thavvina jameendhaaru okavaipu, sunnam kosam kaalchina janam inkovaipu.", 6, [
    S(f"{RAJA} on the left and a smoking lime kiln on the right, the broken stupa mound between them",
      "the destroyers at home", "dust and smoke", "wide shot, 28 mm lens", Sx=DIG, P=RAJA, cue="సున్నం"),
], search="Amaravati stupa ruins")
B("blame2", "ఎండలో వదిలేసిన మద్రాస్ ఆఫీసర్లు, చెత్తలో పడేసిన లండన్ ఆఫీసర్లు.",
  "Endalo vadhilesina Madras officerlu, chetthalo padesina London officerlu.", 6,
  scene=CHECK("నష్టం ఎక్కడెక్కడ?", [("ఇటుకల కోసం తవ్వకం", False, 0.3), ("సున్నం బట్టీలు", False, 1.0),
                                    ("మద్రాస్ పచ్చిక, 14 ఏళ్ళు", False, 1.9), ("లండన్ బండ్ల షెడ్డు", False, 2.8)]),
  visual="checklist: every place the sculptures were harmed", search="Elliot Marbles Madras")
B("miracle", "ఒక్క మాటలో చెప్పాలంటే, ఇవి ఈరోజు మిగిలి ఉండటమే ఒక అద్భుతం.",
  "Okka maatalo cheppaalante, ivi eeroju migili undatame oka adhbhutham.", 6, [
    P("Amaravati sculpture British Museum relief", "zoom_in"),
], reveal=True, search="Amaravati relief British Museum")
B("method", "ఆ రోజుల్లో తవ్వకాలకు ఒక పద్ధతి లేదు. చాలామందికి కావాల్సింది నిధులే.",
  "Aa rojullo thavvakaalaku oka padhdhathi ledhu. Chaalaamandhiki kaavaalsindhi nidhule.", 6, [
    S("a 19th-century excavation pit with men grabbing a gold-glinting object while a carved slab lies trampled",
      "treasure first", "dust, crowbars, a careless boot on the carving", "medium shot, 35 mm lens", Sx=DIG,
      P=BRITS),
], search="19th century excavation India")
B("unident", "ఇప్పటికీ చాలా పలకల మీద ఉన్న దృశ్యాలు ఏ కథవో, ఎవరూ గుర్తుపట్టలేకపోయారు.",
  "Ippatikee chaalaa palakala meedha unna dhrushyaalu e kathavo, evaroo gurthupattalekapoyaaru.", 6, [
    P("Amaravati drum frieze", "zoom_in"),
    S("a scholar's magnifying glass moving over a crowded carved relief of unknown figures, a question in the air",
      "the unsolved scenes", "notes with crossed-out guesses", "macro close-up, 100 mm lens", Sx=GALLERY, L=SPOT,
      G=G_MYST, cue="గుర్తుపట్టలేకపోయారు"),
], search="Amaravati drum frieze")
B("stories2", "తెలియని దారులు, తెలియని దృశ్యాలు. ఈ రాళ్ళు చెప్పని కథలు ఇంకా చాలా ఉన్నాయి.",
  "Theliyani dhaarulu, theliyani dhrushyaalu. Ee raallu cheppani kathalu inkaa chaalaa unnaayi.", 6, [
    F("buddha statue", "Buddha statue Amaravati", "zoom_out"),
], search="Buddha statue Amaravati")
B("capital2", "అమరావతి మళ్ళీ రాజధానిగా పెరుగుతోంది. దాని పాత కళ మాత్రం సముద్రాలకు అవతల ఉంది.",
  "Amaraavathi malli raajadhaanigaa peruguthondhi. Dhaani paatha kala maathram samudhraalaku avathala undhi.", 6, [
    S("dusk over the Amaravati stupa ruins by the Krishna river, small oil lamps lit around the old railing pillars, "
      "far-off construction cranes with lights on the horizon", "old and new Amaravati at once",
      "a lone carved pillar in front, the river glowing", "wide shot, 24 mm lens", L=GOLD, G=G_EPIC, hero=True, v=(
          "dusk at the ruined Amaravati stupa, broken carved pillars in front, the river behind.",
          "one by one small oil lamps flicker alight around the old pillars.",
          "far away on the horizon the lights of construction cranes switch on as the lamps glow brighter.",
          "slow crane up and back",
          "real lamp flames and evening haze; nothing in the ruins moves",
          "evening birds, river water, a soft temple-like bell"), frm="text"),
], search="Amaravati stupa ruins")
B("ask", "ఆ శిల్పాలు ఎప్పటికైనా అమరావతికి తిరిగి రావాలా? కామెంట్‌లో మీ మాట చెప్పండి.",
  "Aa shilpaalu eppatikainaa Amaraavathiki thirigi raavaalaa? Comment lo mee maata cheppandi.", 6, [
    S("a carved white Amaravati slab in a museum case, its reflection in the glass showing the Krishna river",
      "a stone longing for home", "soft spotlight, a faint river shimmer in the glass", "close-up, 85 mm lens",
      Sx=GALLERY, L=SPOT, G=G_MYST),
], search="Amaravati sculpture British Museum")
B("sub", "ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam, subscribe chesukondi.", 6, [
    F("krishna river sunset", "Krishna river sunset", "zoom_out"),
], search="Krishna river sunset")


# ================================================================ claims
def C(claim, keys, status, sources, quote):
    return {"claim": claim, "beats": [K[k] for k in keys], "status": status, "sources": sources, "quote": quote}


claims = [
    C("A British Museum officer found an Amaravati slab lying in a barber's back yard in Great Marlborough Street; "
      "the museum bought it (Fergusson: a grant of 10 pounds from the trustees; the BM volume: purchased in 1860).",
      ["yard", "fergus", "haircut", "tenpound", "twist"], "fact", [FERG, BMVOL, SHIM],
      "It seems an officer of the Museum was getting his hair cut in Great Marlborough Street, when the barber, "
      "knowing who his customer was, asked him to look at a piece of marble lying in the back yard. The officer ... "
      "got a grant from the trustees for 10/., and purchased it."),
    C("Fergusson had first seen the slab at the sculptor Monti's place in Great Marlborough Street, had three casts "
      "made, two were destroyed in the December 1866 fire, and he later found the slab in the British Museum cellars.",
      ["monti", "casts", "fire", "cellar", "same", "path"], "fact", [FERG, BMVOL, SHIM],
      "Monti the sculptor one day asked me to come to his place in Great Marlborough Street ... I got it moulded, and "
      "three casts were taken ... The two first were destroyed in the fire in December 1866 ... \"We have a slab ... "
      "in the cellars\""),
    C("About 120 Amaravati sculptures (Elliot's 79 less 2 lost, 37 from Robertson's Mound, 6 more) were shipped from "
      "Madras to London in 1859; Scroll/Howes count 121.",
      ["120", "sum", "ship", "journey", "noroom"], "fact", [SHIM, BMVOL, SCROLL],
      "These sculptures (79-2+37+6=120 pieces), named by Taylor as the 'Elliot Marbles', were shipped to London "
      "in 1859."),
    C("On 2 May 2025 the Prime Minister relaunched the building of the capital Amaravati with projects worth over "
      "Rs 58,000 crore and spoke of its Buddhist heritage.", ["news", "heritage", "capital2"], "fact",
      [PMO, PRINT],
      "Amaravati is a land where tradition and progress go hand in hand, embracing both the peace of its Buddhist "
      "heritage and the energy of building a developed India"),
    C("The Great Stupa at Amaravati was built and enlarged in phases between about 300 BCE and 300 CE, next to the "
      "ancient city of Dharanikota on the Krishna river.", ["where", "age", "600"], "fact", [SHIM, BMVOL, BURGESS],
      "Early Buddhist Architecture in Context: The Great Stūpa at Amarāvatī (ca. 300 BCE-300 CE)"),
    C("The stupa was a mass of large bricks faced with slabs of greyish-white limestone carved with scenes of the "
      "Buddha's life and his previous lives (jatakas).", ["skin", "stories", "football"], "fact",
      [BURGESS, BMVOL, SHIM],
      "The reliefs illustrate scenes from the life story of the Buddha, or his previous lives, the jātakas."),
    C("The later limestone railing was about 59 m in diameter and over 3 m high, fully carved; Burgess estimated 136 "
      "pillars, 348 crossbars and 803 feet of coping, with four gateways.",
      ["rail", "football", "burgess"], "fact", [SHIM, BURGESS],
      "This new railing was about fifty-nine metres in diameter, more than three metres in height, and was fully "
      "carved with sculptures"),
    C("Locally the mound was called Dipaldinne, 'Hill of Lights/Lamps'; before 1796 it was a large low mound crowned "
      "by a smaller one about thirty yards across and twenty feet high.",
      ["lamps", "mound", "height", "house", "buried", "dibbadoc"], "fact", [BURGESS, SHIM, BL],
      "was locally known as Dipaldinne or \"Hill of Lights.\" ... crowned by a smaller one about thirty yards in "
      "diameter and twenty feet high"),
    C("The Chinese pilgrim Xuanzang (Hiuen Thsang) visited Dhanakataka near Amaravati in the 7th century (about "
      "636): many monasteries, mostly ruined; about twenty left with about a thousand monks.",
      ["xuan", "ruined", "twenty"], "fact", [BURGESS, SHIM],
      "the convents had been numerous, but were mostly deserted and ruined ; while of those preserved there were "
      "about twenty with a thousand priests or so."),
    C("Xuanzang's account says no monks had lived at a hill monastery for a hundred years because the mountain "
      "spirit appeared as a wolf or a monkey and frightened them (a legend he recorded).",
      ["legend1", "legend2", "legend3"], "legend", [BURGESS],
      "there have been no priests (here) for the last hundred years, in consequence of the spirit of the mountain "
      "changing his shape, and appearing sometimes as a wolf, sometimes as a monkey, and frightening the disciples"),
    C("Around 1797 Raja Vasireddy Venkatadri Nayudu, zamindar of Chintapalle, back from Tirupati, made Amaravati his "
      "new capital, advanced money to settlers, and dug old mounds, including the stupa, for bricks.",
      ["start", "raja", "capital1", "imagine", "advance", "bricks", "free", "first"], "fact", [BURGESS, BMVOL, ORA],
      "The discovery of the stūpa was made around 1797 by Raja Vesireddy Nayudu ... In the process of searching for "
      "building materials to renovate Amaravati town as his new capital, Nayudu and his subjects came across the "
      "stūpa mound"),
    C("Diggers found carved fragments at Dipaldinne; the raja thought it hid treasure and dug the centre to make a "
      "reservoir (about 108 feet square); the digging was so careless that scarcely a stone escaped unharmed.",
      ["carved", "treasure", "tank", "careless", "quote1", "square", "bus"], "fact", [BURGESS, SHIM],
      "The zamindar also ordered the centre of the mound to be dug up to search for treasure, and then converted "
      "the excavated hole into a large reservoir"),
    C("In the centre a stone casket was found holding a crystal box with a small pearl and some small gold leaves.",
      ["box", "pearl", "empty"], "fact", [BURGESS, SHIM],
      "the Raja seems to have discovered a stone casket which contained a crystal box with a small pearl, some "
      "small leaves of gold etc."),
    C("Sculptured slabs were reused: twenty steps of the Sivaganga tank, steps to the Amaresvara sanctuary, houses "
      "and other buildings; many slabs were burnt into lime.",
      ["where2", "steps", "temple", "lime", "kiln", "teaser1", "blame1"], "fact", [BURGESS, SHIM, ORA],
      "all the sculptured slabs ... were removed to the tank of Sivaganga, with which the flight of steps on the "
      "western side, to the number of twenty, was constructed ... some are placed as steps to the sanctuary of "
      "Amaresvara"),
    C("The digging went on until March 1816 and stopped when the raja died suddenly in August 1816.",
      ["until", "death"], "fact", [SHIM, BURGESS],
      "These works continued until March 1816, but were terminated by the sudden death of the Raja in August of the "
      "same year."),
    C("Colin Mackenzie first visited Amaravati in 1798 (his report dates it 1797) but could not stop the powerful "
      "zamindar; he returned in March 1816 as Surveyor General and found the dome destroyed.",
      ["mack", "1798", "couldnot", "1816", "gone"], "fact", [SHIM, BMVOL, BL],
      "Mackenzie returned to the site in March 1816, and although he left five months later, his draftsmen stayed "
      "on until October 1817."),
    C("Mackenzie's album of 85 sheets of Amaravati drawings (1816-20) is in the British Library; 23 of the sculptures "
      "drawn are now in the British Museum; many drawn stones were later lost or burnt into lime.",
      ["draw", "85", "blcat", "23", "rest", "perish", "onlydraw"], "fact", [BL, BURGESS, SHIM],
      "Twenty three of the sculptures drawn in this album are now in the British Museum"),
    C("Thirty-seven Amaravati sculptures sent to Masulipatam decorated 'Robertson's Mound' in the market place; a "
      "Governor of Madras in the 1830s ordered them sent to a museum, which took over twenty years; some pieces "
      "were kept by local officials.",
      ["masuli", "robertson", "monument", "named", "adam", "20yrs", "garden"], "fact", [SCROLL, SHIM, BURGESS],
      "Together, they made plans to beautify Masulipatam's market place by building a monument out of Amaravati "
      "sculptures. The resulting monument, known locally as \"Robertson's Mound\", was probably completed around "
      "1819."),
    C("In 1845 Walter Elliot, Commissioner of Guntur, dug near the west gate (first find: a fallen lion), collected "
      "79 sculptures in a few months and sent them to Madras via Machilipatnam.",
      ["cliff3", "elliot", "nothing", "lion", "79", "tomadras"], "fact", [BURGESS, SHIM, DTNEXT],
      "He began to dig, quite haphazard, near the west gate, and the first object that rewarded his search was one "
      "of the lions lying prostrate"),
    C("In Madras the slabs lay exposed on the green in front of the College for about fourteen years; two of the 79 "
      "were lost.", ["teaser2", "lawn", "14", "lost2", "blame2"], "fact", [FERG, SHIM, DTNEXT],
      "sent down to Madras a large collection of the sculptures, where they lay exposed to the sun and rain for "
      "fourteen years"),
    C("In 1853 the Court of Directors enquired; in 1854 drawings were made to decide whether the marbles were worthy "
      "of transmission to England.", ["1853", "worthy", "quote2"], "fact", [SHIM, BURGESS],
      "In 1854, drawings of the sculptures were made 'to enable the Honorable Court to decide whether the marbles "
      "are worthy of transmission to England or not'."),
    C("Rev. William Taylor named them the 'Elliot Marbles' after the Elgin Marbles, read their Brahmi inscriptions "
      "as Greek letters and published a translation; Burgess called his transcriptions nonsensical.",
      ["taylor", "elgin", "greek", "publish", "nonsense"], "fact", [BMVOL, SHIM, BURGESS],
      "He called the sculptures 'the Elliot Marbles', most likely to compare them with the Elgin Marbles ... he "
      "misinterpreted the accompanying Brahmi inscriptions as localized Greek letters and even published his "
      "translation!"),
    C("Linnaeus Tripe photographed the Amaravati sculptures in Madras in 1858; his prints are in The Met's collection.",
      ["tripe", "met"], "fact", [MET, SHIM, BMVOL],
      "Linnaeus Tripe ... Central Museum Madras: Group 27 ... May–June 1858"),
    C("The sculptures reached London in April 1860 after the 1857 rebellion ended the East India Company; they lay "
      "a year at Beale's Wharf, then in the Fife House coach house under rubbish until Fergusson heard of them in "
      "January 1867.", ["cliff4", "arrive", "company", "wharf", "coach", "rubbish", "1867"], "fact",
      [SHIM, FERG, BMVOL],
      "When they reached London in April 1860 ... they remained for a year at Beale's Wharf in Southwark. After "
      "being transported into the coach house of Fife House, Whitehall, in May 1861, they were again forgotten "
      "until 1867"),
    C("Fergusson had every piece photographed to one scale and used the photos to reconstruct the stupa; dust, "
      "polluted air and frost damaged the stones, and those on the outer wall were almost worn smooth.",
      ["photo", "jigsaw", "smog", "eroded"], "fact", [FERG, SHIM],
      "Because of the dust in the coach house and the polluted air and frost of 19th century London, the "
      "sculptures had sustained further damage during that time."),
    C("The sculptures moved to a Lambeth store in 1869 and South Kensington in 1875, reached the British Museum in "
      "1880 and were set along its grand staircase; a dedicated gallery opened in 1992.",
      ["moves", "kens", "1880", "stair", "1992"], "fact", [BMVOL, SHIM, SCROLL],
      "the sculptures were transferred again in 1880 to the British Museum ... not effectively solved until the "
      "opening in 1992 of the Asahi Shimbun gallery."),
    C("Amaravati sculptures are today held mainly in the British Museum, the Government Museum Chennai (Egmore) and "
      "the Archaeological Museum at Amaravati.", ["three", "places", "chennai"], "fact", [INCRED, SHIM, DTNEXT],
      "Buddhist ruins from Amaravati find a prominent place here."),
    C("Early surveys had no standard method and often aimed at finding treasure; many relief scenes are still "
      "unidentified, and the fate of many pieces is unrecorded.",
      ["unknown", "method", "unident", "stories2", "miracle", "question"], "fact", [BMVOL, SHIM],
      "Since there was no standard method for surveying and recording the sites ... the primary aim of the "
      "excavations was often to find treasures."),
    C("Mackenzie found the mound's masonry made of bricks sixteen inches square and four inches thick.",
      ["brick16", "brick8"], "fact", [BURGESS, SHIM],
      "I found a circular trench about ten feet wide, dug about twelve feet deep, into a mass of masonry, composed of "
      "bricks of sixteen inches square and four inches thick."),
    C("In December 1881 James Burgess (ASI) found the stupa site turned into a large pit and chose 175 fine pieces "
      "for Madras; H. H. Cole, the new Curator of Ancient Monuments, objected that he had 'ransacked the place'; the "
      "sculptures went to the Madras Central Museum.",
      ["fight", "burg81", "pit", "175", "cole", "won"], "fact", [SHIM, BMVOL],
      "He selected 175 fine pieces and arranged to send them to Madras immediately ... He also criticized Burgess's "
      "work, saying he had 'ransacked the place'"),
    C("In 1871 the Public Works Department destroyed an early stupa at Gudivada for its materials (road-making).",
      ["gudivada"], "fact", [BMVOL, SHIM],
      "In 1871, the Public Works Department of the government even destroyed an early stūpa at Gudivada to use the "
      "materials for road-making"),
]

for k, q in [("age", "Amaravati stupa model"), ("600", "Amaravati railing pillar"),
             ("height", "Amaravati stupa mound"), ("start", "Amareswara temple gopuram"),
             ("raja", "Amaravati town Andhra Pradesh"), ("treasure", "Amaravati stupa ruins"),
             ("tank", "Amaravati stupa excavation"), ("square", "Amaravati stupa plan"),
             ("1816", "Colin Mackenzie"), ("gone", "Amaravati stupa ruins"), ("79", "Amaravati sculpture slab"),
             ("lawn", "Government Museum Chennai"), ("worthy", "Elliot Marbles"), ("tripe", "Linnaeus Tripe"),
             ("stair", "British Museum Amaravati"), ("1992", "Amaravati Gallery British Museum"),
             ("method", "Amaravati excavation"), ("ask", "Amaravati sculpture British Museum"),
             ("burg81", "Amaravati stupa site"), ("175", "Amaravati sculpture Chennai")]:
    sh = beats[K[k]]["shots"]
    assert len(sh) == 1 and "still" in sh[0], k
    sh.append(P(q, "zoom_out"))

board = {
    "topic": "Amaravati Marbles: how Andhra's Buddhist stupa sculptures reached London",
    "category": "museum",
    "angle": "a carved slab in a London barber's back yard was ours: the raja who dug the Hill of Lamps for bricks "
             "and treasure, the lime kilns, Mackenzie's drawings, Robertson's market mound, Elliot's 79 slabs left "
             "14 years in the rain, the reverend who read Brahmi as Greek, the coach house under rubbish, and the "
             "slab found again in the museum cellar; now the capital Amaravati is being built again",
    "title": "మన అమరావతి శిల్పం లండన్ బార్బర్ పెరట్లోకి ఎలా వెళ్ళింది?! | Amaravati Marbles",
    "thumbnail_text": "అమరావతి శిల్పం|బార్బర్ పెరట్లో?!",
    "thumbnail_visual": "a glowing white carved ancient Buddhist limestone slab full of tiny figures lying in a dark wet "
                        "Victorian London back yard, a shocked barber in a striped waistcoat with scissors in his hand "
                        "staring at it, rain and gaslight fog, the carvings shining gold, saturated deep blue and gold",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "120 శిల్పాలు|లండన్‌కి!",
         "visual": "a sailing ship in a storm with dozens of carved white Buddhist slabs stacked on its deck, the "
                   "great white Amaravati stupa fading on the shore behind, dramatic sky"},
        {"text": "ఇటుకల కోసం|స్తూపం తవ్వేశారు!",
         "visual": "village workers smashing a huge white carved Buddhist stupa with crowbars, carved slabs falling "
                   "into a smoking lime kiln, a raja on an elephant watching, dust and fire"},
    ],
    "description": [
        "లండన్‌లో ఒక బార్బర్ పెరట్లో దొరికిన తెల్ల రాయి మన అమరావతిదే! దీపాల దిబ్బను ఇటుకలు, నిధి కోసం తవ్విన రాజా, "
        "సున్నం బట్టీల్లోకి వెళ్ళిన శిల్పాలు, మెకంజీ బొమ్మలు, మచిలీపట్నం మార్కెట్‌లో రాబర్ట్‌సన్ దిబ్బ, "
        "మద్రాస్‌లో పద్నాలుగేళ్ళు ఎండలో వానలో పడి ఉన్న ఎలియట్ మార్బుల్స్.",
        "నూట ఇరవై శిల్పాలు లండన్ ఎలా చేరాయి, ఫైఫ్ హౌస్ బండ్ల షెడ్డులో చెత్త కింద ఎలా పడి ఉన్నాయి, బ్రిటిష్ మ్యూజియం "
        "సెల్లార్‌లో ఆ బార్బర్ రాయి మళ్ళీ ఎలా దొరికింది: అంతా పాత రికార్డులు, స్కాలర్ల పుస్తకాల ఆధారంగా.",
        "The Amaravati Marbles: how the sculptures of Andhra Pradesh's great Buddhist stupa reached the British Museum. "
        "Raja Vasireddy Venkatadri Nayudu dug the 'Hill of Lamps' for bricks and treasure (c. 1797), villagers burnt "
        "slabs into lime, Colin Mackenzie drew what was left (1816-17), Robertson built a market mound of 37 "
        "sculptures at Masulipatam, Walter Elliot sent 79 to Madras (1845) where they lay in the open for 14 years, "
        "and 120 were shipped to London in 1859 to wait in a coach house under rubbish. Sources: J. Burgess, The "
        "Buddhist Stupas of Amaravati and Jaggayyapeta (1887); J. Fergusson, Tree and Serpent Worship; A. Shimada, "
        "Early Buddhist Architecture in Context (Brill 2013, open access); A. Shimada and M. Willis (eds), "
        "Amaravati: The Art of an Early Buddhist Monument in Context (British Museum 2016); British Library WD1061.",
    ],
    "tags": ["Amaravati Marbles", "Amaravati stupa", "British Museum Amaravati", "Amaravati sculptures",
             "Elliot Marbles", "Andhra Pradesh history", "Amaravati history Telugu", "Buddhist stupa Andhra",
             "Colin Mackenzie", "Dharanikota", "Government Museum Chennai", "Telugu history",
             "Telugu documentary", "Indian artefacts abroad", "Telugu facts"],
    "chapters": ["లండన్‌లో మన రాయి", "దీపాల దిబ్బ", "ఇటుకల కోసం తవ్వకం", "మెకంజీ బొమ్మలు",
                 "ఎలియట్ మార్బుల్స్", "లండన్ కష్టాలు", "తిరిగి వస్తాయా?"],
    "sources": [
        {"title": "J. Burgess, The Buddhist Stupas of Amaravati and Jaggayyapeta (1887) - archive.org", "url": BURGESS},
        {"title": "A. Shimada, Early Buddhist Architecture in Context (Brill 2013, open access) - OAPEN", "url": SHIM},
        {"title": "A. Shimada & M. Willis (eds), Amaravati: The Art of an Early Buddhist Monument in Context "
                  "(British Museum 2016) - archive.org", "url": BMVOL},
        {"title": "J. Fergusson, Tree and Serpent Worship - archive.org", "url": FERG},
        {"title": "British Library WD1061: Mackenzie's Amaravati album", "url": BL},
        {"title": "S. Bhandare, Money and the Monuments (BM 2016), Oxford ORA", "url": ORA},
        {"title": "J. Howes, Robertson's Mound - Scroll.in", "url": SCROLL},
        {"title": "PM lays foundation stone ... in Amaravati (2 May 2025) - PMIndia", "url": PMO},
        {"title": "Government Museum, Chennai - Incredible India", "url": INCRED},
        {"title": "Linnaeus Tripe, Central Museum Madras: Group 27 (1858) - The Met", "url": MET},
    ],
    "comment": "అమరావతి శిల్పాలు లండన్ నుంచి మన అమరావతికి తిరిగి రావాలా? మీ మాట కామెంట్‌లో చెప్పండి.",
    "music": "warm_mystery_piano",
    "characters": {
        "raja": "a Telugu zamindar raja of the 1790s in his 40s: brown skin, a thick black moustache, a red and gold "
                "turban with a jewel, a white angarkha coat, pearl necklaces, a red Vaishnava tilak, a sword at his "
                "waist (a role, not a portrait of any real person)",
        "sahib": "a British East India Company officer of the 19th century in his 40s: pale sunburnt skin, brown side "
                 "whiskers, a dark blue frock coat with brass buttons, white shirt, a pith helmet, a leather "
                 "notebook (a role, not a portrait of any real person)",
    },
    "clip_board": "amaravati-marbles",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

board["shorts"] = [
    {"from": K["twist"], "to": K["path"], "title": "బార్బర్ పెరట్లో మన అమరావతి శిల్పం! | The Barber's Slab"},
    {"from": K["careless"], "to": K["empty"], "title": "నిధి కోసం స్తూపం తవ్వేశాడు! | The Raja's Treasure Hunt"},
    {"from": K["elliot"], "to": K["lost2"], "title": "పద్నాలుగేళ్ళు ఎండలో, వానలో! | The Elliot Marbles"},
    {"from": K["arrive"], "to": K["1867"], "title": "లండన్‌లో చెత్త కింద మన శిల్పాలు! | Under the Rubbish"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "amaravati-marbles.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search') and not s.get('footage'))} real photos, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
