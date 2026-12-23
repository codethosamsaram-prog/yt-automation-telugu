"""Builds boards/queue/padmanabhaswamy.json: the Sree Padmanabhaswamy Temple vaults (2011) and the unopened Vault B.

Queued script (queue writer, 2026-12-19). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "padmanabhaswamy").
    python3.13 research/build_padmanabhaswamy_board.py [queue_order]

ANGLE: an iron-bound door under a Kerala temple that a Supreme Court-ordered team did not open, after five other
vaults gave up a treasure the media priced at one lakh crore rupees and more. Who the Lord on the serpent is (legend
labelled as legend), the 12,008-salagrama idol, the king who gave his whole kingdom to the god in 1750, Emily Hatch's
1933 account of the cobras and the electric-lit vaults, the lone petitioner, what Vault A held, the serpent on Vault
B's door, the 2014 audit claim that B had been opened, and the 2020 judgment that left the door to a committee.
DOCUMENTED FACTS ONLY: every money figure is told as an estimate, nobody has officially valued it; curses, cobras and
"the gods' wrath" are told as beliefs; the audit claim is told as disputed.

PROOF FIRST, every source opened in the writing session (2026-12-19):
- Supreme Court of India, Sri Marthanda Varma (D) Thr. LRs. & Anr. vs. State of Kerala, Civil Appeal 2732 of 2020,
  judgment of 13 July 2020 (api.sci.gov.in PDF, 218 pp.): the six Kallaras (1-6 / A-F) and where they are, the
  Kerala High Court's 31 Jan 2011 directions (open all Kallaras, inventory, museum), the 2 May 2011 inventory order
  (observers incl. two retired judges and an ASI officer; Kallaras A and B "reportedly not opened for more than a
  century"), the royal family's 14 Jul 2011 affidavit (all articles belong to the deity; Kallara A "priceless"),
  commandos at the gates, the Expert Committee under the National Museum's Director General ("Examine and give an
  opinion whether it is necessary to open Kallara 'B'"; "there is no need to have a valuation"), "an inventory of
  the Kallara B is yet to be prepared", the 1949 Covenant (temple "vested in trust in the Ruler"), the last Ruler's
  death on 19/20.07.1991, the 1750 Thrippati Danam, Padmanabhadasa, "The land of Sree Anantha Padmanabhaswamy", the
  amicus report (katu sharkara yogam, 12008 Salagramas, consecrated 1739; Mathilakom palm-leaf records), and the
  final direction leaving Kallara B "to the best judgement and discretion of the Committees".
- A. Chakrabarti (IIT Kanpur) & S. Venkatraman (IIIT Delhi), "God's Wealth, Monetized Gold, and Cultural Policy:
  Insights from the Case of Sree Padmanabhaswamy Temple", IGPC conference paper hosted by IIM Ahmedabad
  (iima.ac.in PDF): 18-ft idol, three doors (head, stomach, feet), Silappathikaram and Nammazhwar, two million
  Mathilakam palm-leaf scrolls, the 1686 fire, the 1739 idol of 12,008 Shalagramas from the Gandaki, the 1750
  Thrippadidanam, estimates "between 22 billion to one trillion dollars", the jammed lever of Vault B, the 2014
  status report's claim of openings in 1990 and 2002, Hatch (1933) on openings in 1908 and 1931.
- Emily Gilchrist Hatch, Travancore: a guide book for the visitor (Oxford University Press, 1933), archive.org scan
  dli.csl.7010: the temple-founding legends, the offering chests lowered into the vaults, the torch-bearers who
  "found the vaults infested with cobras" about 25 years earlier, and the vaults "again opened" a year or two before
  1933 with electric lights and fans.
- incredibleindia.gov.in (Ministry of Tourism): 18-foot katu-sharkara idol, three doors, Vault B kept closed because
  "people believe that opening it brings bad fortune", the petitioner's death and the cobra stories as beliefs.
- Kerala Tourism (Govt. of Kerala, keralatourism.org): 12008 salagramams from the Gandaki, 1750 dedication, the name.
- The Hindu: B. Sarasa, "Tales that the fabulous collection in the vaults tell" (2011): the 1686 fire, the 1750
  dedication, coins; "Five-tier security system for Padmanabhaswamy temple" (2011): five vaults opened, "vault B"
  left out, stone-studded crowns, gold and silver coins, expert panel under C.V. Ananda Bose.
- Deccan Herald (2025): Vault A estimated at Rs 2 lakh crore, the Vinod Rai committee's "at least seven times
  between 1990 and 2002", the belief that B holds a reserve for a crisis, the 2020 judgment.
- The Tribune (13 Jul 2020), The News Minute (2016, 2020), Business Standard (Jul 2011, Rs 90,000 crore, Vijayanagar
  and European coins, inventory from June 27), Al Jazeera (Jul 2011), Outlook (2011: the petitioner, the iron door
  that "did not yield to any key"), India TV/PTI (Jul 2011, the serpent-sign affidavit), Gulf Times (Jul 2011, the
  petitioner's death).
- TIME's 2011 article and Britannica could not be reached from this session (HTTP 503/timeouts) and are not cited;
  Wikipedia answered HTTP 429 and was used for nothing. The archive picker found no usable Wikimedia photos, so
  real-photo shots carry `search` only (no `pick`); enhance.py tops them up at render time. Never a real person's
  likeness: the petitioner, judges and royals appear only as roles, from behind or at a distance.
Map coordinates: python -m ytauto.geo (OpenStreetMap).
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 10

# ---------------------------------------------------------------- shared look
KING = "@king"
PRIEST = "@priest"
TEMPLE = ("the Sree Padmanabhaswamy temple in Thiruvananthapuram, Kerala: a seven-tier Dravidian gopuram of carved "
          "grey stone with golden kalasams on top, the Padma Theertham tank in front, coconut palms, Kerala tiled "
          "roofs of the inner shrines")
CORRIDOR = ("the long stone corridor of a great Kerala temple: hundreds of carved granite pillars with lamp-bearing "
            "maiden figures, rows of brass oil lamps, a polished black stone floor")
SANCTUM = ("a dim Kerala temple sanctum of carved granite: rows of flickering brass oil lamps, a gold-plated door "
           "frame, through three doorways a huge dark idol of Vishnu reclining on a many-hooded serpent")
STEPS = ("a narrow passage under a Kerala temple: worn granite steps going down into darkness, an old iron grille, a "
         "massive iron-bound wooden door with two large cobras carved on it")
VAULT = ("an underground granite treasure chamber: old wooden chests, cloth sacks, tall brass pots, heaps of gold "
         "coins and gem-studded jewellery spilling onto the stone floor")
PALACE = ("an 18th-century Travancore palace hall of carved dark teak: wooden pillars, a low tiled roof, brass lamps, "
          "palm-leaf manuscripts on a low desk")
COURT = ("a wood-panelled Indian courtroom: a high judges' bench, stacks of case files tied with red tape, brass "
         "ceiling fans, tall windows")
FOREST = ("a dense ancient tropical forest of Kerala: giant trees with buttress roots, ferns, creepers, shafts of "
          "sunlight through the canopy")
FORT = ("old Thiruvananthapuram's East Fort: a thick laterite fort wall, the temple gopuram rising above tiled "
        "houses, coconut palms, a street of small shops")
ARCHIVE = ("a quiet records room of the Kerala State Archives: steel racks of bundled palm-leaf manuscripts tied "
           "with string, a reading table with a lamp")

NOBODY = "no people visible"
PRIESTS = ("Kerala temple priests in white mundu with bare chests, sacred thread and sandal-paste lines, seen at a "
           "respectful distance")
DEVOTEES = ("Kerala devotees: men in white mundu without shirts, women in cream-and-gold kasavu set-mundu with "
            "jasmine in their hair, seen from behind")
TEAM = ("an Indian inventory team of 2011 seen from behind: older men in white mundu and shawls (temple dress code, "
        "no shirts), notebooks, torches and a video camera; armed police commandos in khaki at the gate")
WORKERS = ("Travancore state officials and workers of the early 1900s in white mundu and small turbans, carrying "
           "flaming cloth torches, seen from behind")

DRY = "still dry tropical air"
HUMID = "warm humid evening, a little mist"
MONSOON = "monsoon rain, dark clouds, wet stone"
INDOOR = "still air underground, dust in the light"

LAMP = "warm flickering oil-lamp light, deep shadows"
TORCH = "orange torchlight in total darkness, hard shadows"
GOLD = "golden-hour light, warm rim light"
COLD = "cold blue daylight from high windows"
DIVINE = "radiant pale-gold light from above, glowing haze"

G_GOLD = "rich gold and deep brown, black shadows, cinematic mystery documentary look"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_WARM = "warm earth tones, gentle contrast, natural documentary look"
G_EPIC = "painterly epic realism, deep blue and gold, cinematic haze"
G_COOL = "cool neutral greys, crisp contrast, modern documentary look"

AVOID = ("English text, readable signs, North Indian or Mughal architecture, Thai or Chinese temples, skulls, gore, "
         "glowing magic beams, modern phones, plastic, cartoon style")

CUR = dict(P=NOBODY, S=TEMPLE, W=HUMID, L=LAMP, G=G_GOLD)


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
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual="", search="Padmanabhaswamy Temple Thiruvananthapuram",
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


SC_SRC = "Supreme Court of India, Sri Marthanda Varma vs. State of Kerala, judgment of 13 July 2020"
HATCH_SRC = "E. G. Hatch, Travancore: a guide book for the visitor (Oxford University Press, 1933)"
IIMA_SRC = "Chakrabarti & Venkatraman, God's Wealth, Monetized Gold, and Cultural Policy (IIM Ahmedabad)"
HYD, TVM, DELHI = [78.4867, 17.385], [76.9467, 8.4829], [77.2395, 28.6225]
MUKTINATH, KANYAKUMARI, PARAVUR = [83.8713, 28.8167], [77.5385, 8.0883], [76.2140, 10.1435]

# ================================================================ 0 HOOK
CUR.update(P=NOBODY, S=STEPS, W=INDOOR, L=TORCH, G=G_MYST)
B("ఒక గుడి కింద... ఒక ఇనుప తలుపు ఉంది. దాని మీద రెండు నాగుపాములు!",
  "Oka gudi kinda... oka inupa thalupu undhi. Dhaani meedha rendu naagupaamulu!", 0, [
    S("a massive iron-bound vault door deep under a Kerala temple with two huge cobras carved across it",
      "the impossible moment: a thin line of gold light glows through the crack under the sealed door",
      "rust, old brass rivets, carved cobra hoods with stone eyes, dust in the torch beam, granite steps",
      "slow low-angle push from the bottom step, 24 mm lens", label="వాల్ట్ బి", hero=True, v=(
          "a torch beam finds an iron-bound door at the bottom of dark granite steps; dust floats.",
          "the beam slides over two carved cobras on the door; a thin line of gold light glows under it.",
          "the camera stops at the crack; the gold glow pulses once; the torch flickers.",
          "slow push in down the steps, slight handheld sway",
          "realistic torchlight, floating dust; the door stays shut; no people",
          "a low drone, dripping water, a faint metallic creak")),
], tag="bdoor")
B("ట్వెంటీ ఎలెవెన్‌లో, ఆ గుడిలోని మిగతా గదులు తెరిస్తే... బంగారు గుట్టలు బయటపడ్డాయి!",
  "Twenty elevenlo, aa gudiloni migathaa gadhulu theristhe... bangaaru guttalu bayatapaddaayi!", 0, [
    S("heaps of antique gold coins, gem-studded crowns and gold necklaces on a stone floor in torchlight",
      "the treasure revealed", "coins spilling from a cracked brass pot, rubies and emeralds, a wooden chest lid",
      "high-angle close-up, 35 mm lens", Sx=VAULT, L=TORCH, G=G_GOLD),
    P("gold coins treasure India"),
], reveal=True, tag="vaultA")
B("కానీ ఈ ఒక్క తలుపు మాత్రం... ఈ రోజుకీ తెరుచుకోలేదు.",
  "Kaani ee okka thalupu maathram... ee rojukee therachukoledhu.", 0,
  scene=DOC("Sri Marthanda Varma vs. State of Kerala (2020)", SC_SRC, "KALLARA B: STILL CLOSED",
            ["The interim orders dated 27.11.2014 and 04.07.2017 passed by this Court had recorded that Kallara B "
             "was not opened.",
             "We deem it appropriate to leave this issue to the best judgement and discretion of the Committees."],
            "Kallara B was not opened"),
  callout="సుప్రీం కోర్టు", sub="13 జులై 2020", tag=["b_unopened", "b_committee"])
B("ఆ గుడి కింద మొత్తం ఆరు గదులు. ఏ నుంచి ఎఫ్ వరకూ పేర్లు పెట్టారు.",
  "Aa gudi kinda mottham aaru gadhulu. A nunchi F varakoo perlu pettaaru.", 0, [
    S("a cut-away view under a Kerala temple showing six stone chambers around the sanctum, one of them dark",
      "six vaults", "granite walls, steps, faint gold glow in five chambers, the sixth black", "isometric wide, 35 mm lens",
      Sx=STEPS, L=TORCH, G=G_MYST, label="ఆరు గదులు"),
], tag="bdoor")
B("ఇది కేరళ రాజధాని తిరువనంతపురంలో ఉన్న... శ్రీ పద్మనాభస్వామి ఆలయం.",
  "Idhi Kerala raajadhaani Thiruvananthapuramlo unna... Sree Padmanabhaswamy aalayam.", 0, [
    S("the seven-tier stone gopuram of the Sree Padmanabhaswamy temple reflected in the Padma Theertham tank at dusk",
      "the temple at dusk", "lamps lit along the gopuram, ripples, coconut palms, birds flying home",
      "wide establishing shot, 24 mm lens", Sx=TEMPLE, W=HUMID, L=GOLD, G=G_WARM),
    P("Sree Padmanabhaswamy Temple gopuram"),
])
B("హైదరాబాద్ నుంచి దక్షిణంగా వెళ్తే... భారతదేశం చివరి అంచు దగ్గర, సముద్రం పక్కనే.",
  "Hyderabad nunchi dhakshinangaa velthe... Bhaarathadhesham chivari anchu dhaggara, samudhram pakkane.", 0,
  scene=MAP([(HYD, "హైదరాబాద్", 0.4), (TVM, "తిరువనంతపురం", 2.0), (KANYAKUMARI, "కన్యాకుమారి", 2.8)],
            [[73.5, 7.5], [81.5, 18.5]], [(HYD, TVM, 1.0)]))
B("ఆ గదిలో ఏముందో... ఎవరికీ ఖచ్చితంగా తెలియదు. కోర్టుకు కూడా!",
  "Aa gadhilo emundho... evarikee khachchithangaa theliyadhu. Courtku kooda!", 0, [
    S("a judge's empty high-backed chair in a dim courtroom with a thick sealed file on the bench",
      "the court waiting for an answer", "a red wax seal on the file, dust in a sunbeam, a brass bell",
      "medium shot, 50 mm lens", Sx=COURT, W=DRY, L=COLD, G=G_COOL, avoid=AVOID + ", real faces"),
], tag="b_unopened")
B("ఆ తలుపు తెరిస్తే పెద్ద అపశకునం అని... అక్కడ తరతరాలుగా నమ్మకం.",
  "Aa thalupu theristhe peddha apashakunam ani... akkada tharatharaalugaa nammakam.", 0, [
    S(f"{PRIEST} standing before the cobra-carved vault door, one hand raised in warning", "a warning",
      "oil lamp in the other hand, the carved cobras behind him, sandal paste on his forehead",
      "medium close-up, 85 mm lens", P=PRIEST, label="నమ్మకం"),
], tag="badluck")
B("ఆ రెండు పాముల తలుపు వెనుక... అసలు కథ ఏంటి? చివరి వరకూ చూడండి.",
  "Aa rendu paamula thalupu venuka... asalu katha enti? Chivari varakoo choodandi.", 0, [
    S("extreme close-up of a carved stone cobra eye on the old vault door, torchlight sliding across it",
      "the question", "chipped stone scales, rust stains, a spider thread", "macro shot, 100 mm lens"),
    P("Padmanabhaswamy temple corridor"),
])

# ================================================================ 1 THE LORD ON THE SERPENT
CUR.update(P=NOBODY, S=SANCTUM, W=INDOOR, L=LAMP, G=G_GOLD)
B("ముందు, ఈ గుడి ఎవరిదో చూద్దాం. తిరువనంతపురం అనే పేరులోనే ఆ సమాధానం ఉంది.",
  "Mundhu, ee gudi evaridho chooddhaam. Thiruvananthapuram ane perulone aa samaadhaanam undhi.", 1, [
    S("the old East Fort street of Thiruvananthapuram at dawn with the temple gopuram rising behind tiled houses",
      "the city wakes", "a flower seller, brass lamps in doorways, temple flags", "wide shot, 35 mm lens",
      P=DEVOTEES, Sx=FORT, W=HUMID, L=GOLD, G=G_WARM),
    P("East Fort Thiruvananthapuram"),
], tag="name")
B("తిరువనంతపురం అంటే... శ్రీ అనంత పద్మనాభస్వామి నేల అని అర్థం.",
  "Thiruvananthapuram ante... Sree Anantha Padmanabhaswamy nela ani artham.", 1, [
    S("a giant thousand-hooded divine serpent coiled as a bed on a cosmic ocean, softly glowing",
      "Anantha, the serpent bed of Vishnu", "milky waves, hoods spread like an umbrella, lotus petals floating",
      "wide low angle, 24 mm lens", Sx="a mythic cosmic ocean of milk under a starry sky", W="calm sea",
      L=DIVINE, G=G_EPIC, label="అనంతుడు"),
    P("Anantashayana Vishnu sculpture"),
], tag="name")
B("ఈ ఆలయం ఏడు ఎకరాల ప్రాంగణం. పాత కోట గోడల లోపల... ఎనిమిది ద్వారాలతో ఉంటుంది.",
  "Ee aalayam edu ekaraala praanganam. Paatha kota godala lopala... enimidhi dhvaaraalatho untundhi.", 1,
  scene=DOC("Plaint 'A' schedule, O.S. 625/2007 (quoted by the Supreme Court)", SC_SRC, "7.04 ACRES, 8 ENTRANCES",
            ["Sree Padmanabhaswamy Temple situated inside the Fort Area with eight entrances spread over a "
             "sprawling 7.04 acres of land"],
            "inside the Fort Area with eight entrances spread over a sprawling 7.04 acres of land"),
  tag="complex")
B("గర్భగుడి లోపల విష్ణువు... వెయ్యి పడగల ఆదిశేషుడి మీద పడుకున్న రూపంలో ఉంటాడు.",
  "Garbhagudi lopala Vishnuvu... veyyi padagala Aadhisheshudi meedha padukunna roopamlo untaadu.", 1, [
    S("the great reclining Vishnu idol on the coiled serpent seen through a gold-framed temple doorway",
      "the reclining Lord", "lamp flames reflected on dark polished stone, flowers, a brass bell",
      "medium wide through the doorway, 35 mm lens", P=PRIESTS),
    P("Anantha Padmanabhaswamy reclining Vishnu painting"),
], tag="idol")
B("ఈ గుడి ఎలా పుట్టింది? దీని మీద ఒక పాత కథ ఉంది.",
  "Ee gudi elaa puttindhi? Dheeni meedha oka paatha katha undhi.", 1, [
    S("an old sage meditating under a great tree in a dense Kerala forest, small sacred stones laid before him",
      "the legend begins", "rudraksha beads, flowers on salagrama stones, sunbeams through leaves",
      "medium wide, 35 mm lens", P="an old Kerala sage in a saffron cloth with long grey hair and beard",
      Sx=FOREST, W=HUMID, L=GOLD, G=G_EPIC),
], tag="child")
B("కథ ప్రకారం, విల్వమంగళం స్వామి పూజ చేస్తుంటే... ఒక చిన్న పిల్లాడు అల్లరి చేసేవాడు.",
  "Katha prakaaram, Vilvamangalam Swami pooja chesthunte... oka chinna pillaadu allari chesevaadu.", 1, [
    S("a small glowing child playfully scattering flowers from a sage's worship stones while the sage's eyes are "
      "closed", "the mischief", "flowers in the air, the sage's frown, forest light",
      "medium shot, 50 mm lens", P="an old Kerala sage in saffron and a small radiant child of about four",
      Sx=FOREST, W=HUMID, L=GOLD, G=G_EPIC),
], tag="child")
B("స్వామి కోపంగా తోసేశాడు. ఆ పిల్లాడు... అనంతన్‌కాడుకు రా అని చెప్పి మాయమయ్యాడట.",
  "Swami kopangaa thosheshaadu. Aa pillaadu... Ananthankaaduku raa ani cheppi maayamayyaadata.", 1, [
    S("a radiant child vanishing into the deep forest, leaving a trail of golden light between the trees",
      "the child disappears", "the sage reaching out too late, leaves swirling", "wide shot, 28 mm lens",
      P="an old Kerala sage seen from behind", Sx=FOREST, W=HUMID, L=DIVINE, G=G_EPIC),
], tag="child")
B("వెతుక్కుంటూ వెళ్తే, ఒక పెద్ద చెట్టు కూలి... విష్ణువు రూపం కనిపించిందని నమ్మకం.",
  "Vethukkuntoo velthe, oka peddha chettu kooli... Vishnuvu roopam kanipinchindhani nammakam.", 1, [
    S("a huge ancient tree crashing down in a forest clearing and taking the shape of a reclining Vishnu on a serpent",
      "the vision", "dust and leaves in the air, golden light, the tiny sage kneeling", "wide shot, 24 mm lens",
      P="an old Kerala sage kneeling, seen from behind", Sx=FOREST, W=HUMID, L=DIVINE, G=G_EPIC,
      label="దివ్య దర్శనం", v=(
          "a giant old tree stands in a misty forest clearing; a sage kneels before it.",
          "the tree falls slowly in a shower of leaves and golden dust.",
          "on the ground its trunk glows into the outline of a reclining Lord on a coiled serpent.",
          "slow crane down from the treetops to the kneeling sage",
          "realistic falling tree, leaves and dust; soft divine glow; respectful, no gore",
          "a deep creak, a soft crash, temple bells far away")),
], reveal=True, tag="child")
B("ఆ చోటే ఈ గుడి కట్టారని... తాళపత్రాల్లో రాసి ఉందని చెబుతారు.",
  "Aa chote ee gudi kattaarani... thaalapathraallo raasi undhani chebuthaaru.", 1, [
    S("bundles of old palm-leaf manuscripts on a wooden stand under a lamp", "the old records",
      "incised Malayalam letters on brown leaves (unreadable), string ties, a brass lamp", "close-up, 50 mm lens",
      Sx=ARCHIVE, L=LAMP, G=G_WARM, avoid=AVOID + ", readable words"),
], tag="child")
B("ఇంకో కథ కూడా ఉంది. పొలంలో పనిచేసే ఒక పులయ మహిళకు... అడవిలో ఒక పసిబిడ్డ దొరికిందట.",
  "Inko katha kooda undhi. Polamlo panichese oka Pulaya mahilaku... adavilo oka pasibidda dhorikindhata.", 1, [
    S("a Kerala farm woman of long ago kneeling in a paddy field beside a glowing baby lying on banana leaves",
      "the woman finds the child", "green paddy, a sickle laid down, palms at the field's edge", "medium wide, 35 mm lens",
      P="a Kerala farm woman of long ago in a plain white cloth and a palm-leaf hat, seen from the side",
      Sx="green paddy fields at the edge of a Kerala forest", W=HUMID, L=GOLD, G=G_EPIC),
], tag="pulaya")
B("ఆమె వెళ్ళగానే, ఐదు తలల నాగుపాము... పడగ విప్పి ఆ బిడ్డకు నీడ పట్టిందని కథ.",
  "Aame vellagaane, aidhu thalala naagupaamu... padaga vippi aa biddaku needa pattindhani katha.", 1, [
    S("a five-hooded cobra rising over a glowing baby in the hollow of a great tree, shading him from the sun",
      "the cobra's shade", "spread hoods like an umbrella, sunbeams, leaves", "low angle, 35 mm lens",
      Sx=FOREST, W=HUMID, L=DIVINE, G=G_EPIC, label="ఐదు పడగలు"),
    P("Indian cobra hood"),
], tag="pulaya")
B("ఆ బిడ్డే విష్ణువని రాజుకు తెలిసి... అదే చోట గుడి కట్టించాడని ఆ కథ చెబుతుంది.",
  "Aa bidde Vishnuvani raajuku thelisi... adhe chota gudi kattinchaadani aa katha chebuthundhi.", 1,
  scene=DOC("Travancore: a guide book for the visitor (1933)", HATCH_SRC, "THE COBRA AND THE CHILD",
            ["As soon as she left, a five-headed cobra put the child in a hole in the tree and spread his hood to "
             "provide shelter from the sun.",
             "The ruler of Travancore heard of this and immediately had a temple built at the very place."],
            "a five-headed cobra put the child in a hole in the tree"),
  tag="pulaya")
B("ఈ గుడి ప్రస్తావన... తొమ్మిదో శతాబ్దపు తమిళ ఆళ్వారు నమ్మాళ్వారు పాటల్లోనే ఉంది.",
  "Ee gudi prasthaavana... thommidho shathaabdhapu Thamila Aalvaaru Nammaalvaaru paatallone undhi.", 1, [
    S("a Tamil Vaishnava poet-saint of the 9th century singing with cymbals before a temple", "the old hymns",
      "palm-leaf book, tulasi garland, devotees listening", "medium wide, 35 mm lens",
      P="a Tamil poet-saint of the 9th century with a shaved head, white cloth and Vaishnava namam on the forehead, "
        "devotees around him", Sx=TEMPLE, W=DRY, L=GOLD, G=G_EPIC),
    P("Nammalvar bronze"),
], tag="ancient")
B("అంతకంటే ముందే, ఐదో శతాబ్దపు తమిళ కావ్యం శిలప్పదికారంలో కూడా... ఈ గుడి ప్రస్తావన ఉంది అంటారు.",
  "Anthakante mundhe, aidho shathaabdhapu Thamila kaavyam Shilappadhikaaramlo kooda... ee gudi prasthaavana undhi antaaru.", 1, [
    S("an ancient Tamil palm-leaf manuscript of an epic poem open on a carved stand beside a lamp", "the old epic",
      "incised letters (unreadable), a peacock feather, flowers", "close-up, 50 mm lens", Sx=ARCHIVE, L=LAMP,
      G=G_WARM, avoid=AVOID + ", readable words"),
], tag="silap")
B("అందుకే ఇది... ఆళ్వారులు పాడిన విష్ణువు నూట ఎనిమిది దివ్యదేశాల్లో ఒకటి.",
  "Andhuke idhi... Aalvaarulu paadina Vishnuvu noota enimidhi dhivyadheshaallo okati.", 1,
  scene=CHECK("శ్రీ పద్మనాభస్వామి ఆలయం", [("108 దివ్యదేశాల్లో ఒకటి", True, 0.6),
                                         ("నమ్మాళ్వారు పాటల్లో", True, 1.8), ("ఏడు ఎకరాల ప్రాంగణం", True, 3.0)]),
  tag="ancient")
B("ఇప్పుడు గర్భగుడిలో ఉన్న ఆ విగ్రహం... ఏకంగా పద్దెనిమిది అడుగుల పొడవు!",
  "Ippudu garbhagudilo unna aa vigraham... ekangaa paddhenimidhi adugula podavu!", 1, [
    S("the full length of a colossal dark reclining Vishnu idol in a narrow lamp-lit sanctum, priests tiny beside it",
      "the scale of the idol", "gold ornaments, a lotus, oil lamps in rows", "wide low angle, 24 mm lens",
      P=PRIESTS, label="18 అడుగులు"),
], tag="idol", callout="18 అడుగులు", sub="అనంతశయన విగ్రహం")
B("అంత పెద్దది కాబట్టి... ఒకేసారి కనిపించదు. మూడు ద్వారాల్లోంచి చూడాలి.",
  "Antha peddhadhi kaabatti... okesaari kanipinchadhu. Moodu dhvaaraallonchi choodaali.", 1, [
    S("three separate gold-framed doorways in a granite sanctum wall, each glowing with lamplight", "three doors",
      "devotees' joined hands in the foreground, brass lamp stands", "frontal wide shot, 35 mm lens",
      P=DEVOTEES, motion="pan_right"),
], tag="doors")
B("మొదటి దాంట్లో తల, రెండో దాంట్లో నాభి, మూడో దాంట్లో పాదాలు.",
  "Modhati dhaantlo thala, rendo dhaantlo naabhi, moodo dhaantlo paadhaalu.", 1,
  scene=CHECK("మూడు ద్వారాలు", [("1: తల", True, 0.5), ("2: నాభి", True, 1.6), ("3: పాదాలు", True, 2.7)]),
  tag="doors")
B("అసలు రహస్యం ఏంటంటే, ఆ విగ్రహం లోపల... పన్నెండు వేల ఎనిమిది సాలగ్రామాలు ఉన్నాయి!",
  "Asalu rahasyam entante, aa vigraham lopala... pannendu vela enimidhi saalagraamaalu unnaayi!", 1, [
    S("thousands of smooth black fossil salagrama stones piled in a glowing heap", "twelve thousand sacred stones",
      "ammonite spirals on the black stones, a few marked with sandal paste, lamplight", "macro shot, 100 mm lens",
      label="12,008"),
    P("Shaligram stone ammonite"),
], reveal=True, tag="idol", callout="12,008", sub="సాలగ్రామాలు")
B("అవి నేపాల్‌లోని గండకి నది నుంచి వచ్చిన... పవిత్రమైన నల్ల రాళ్ళు.",
  "Avi Nepaallo Gandaki nadhi nunchi vachchina... pavithramaina nalla raallu.", 1,
  scene=MAP([(MUKTINATH, "గండకి నది", 0.4), (TVM, "తిరువనంతపురం", 2.2)], [[68.0, 6.5], [92.0, 31.0]],
            [(MUKTINATH, TVM, 1.0)]), tag="idol")
B("సెవెన్టీన్ థర్టీ నైన్‌లో వాటిని కటుశర్కర యోగం అనే మూలికల మిశ్రమంతో కలిపి... విగ్రహం చేశారు.",
  "Seventeen thirty ninelo vaatini Katusharkara Yogam ane moolikala mishramantho kalipi... vigraham chesaaru.", 1, [
    S("18th-century Kerala temple sculptors pressing a dark herbal paste over a frame packed with black stones",
      "the idol being made", "clay pots of paste, bundles of herbs, oil lamps, palm-leaf plans",
      "medium shot, 50 mm lens",
      P="Kerala temple sculptors of the 1730s in white mundu with sacred thread, focused, seen from the side",
      Sx=SANCTUM, L=LAMP, G=G_WARM),
], tag="idol")

# ================================================================ 2 THE KING WHO GAVE AWAY HIS KINGDOM
CUR.update(P=NOBODY, S=PALACE, W=DRY, L=LAMP, G=G_GOLD)
B("పద్మనాభస్వామి గుడిలో అంత బంగారం ఎలా పోగైంది? దానికి ఒక రాజే కారణం.",
  "Padmanabhaswamy gudilo antha bangaaram elaa pogaindhi? Dhaaniki oka raaje kaaranam.", 2, [
    S(f"{KING} standing alone in a lamp-lit teak hall, looking at a map of his kingdom", "a king deciding",
      "a palm-leaf map, a sheathed sword on the table, brass lamps", "medium wide, 35 mm lens", P=KING),
])
B("సిక్స్టీన్ ఎయిటీ సిక్స్‌లో, ఈ గుడి ఒక పెద్ద అగ్నిప్రమాదంలో కాలిపోయింది.",
  "Sixteen eighty sixlo, ee gudi oka peddha agnipramaadhamlo kaalipoyindhi.", 2, [
    S("a Kerala temple's wooden roofs and shrines burning at night, flames rising over stone walls", "the great fire",
      "sparks, smoke, collapsing tiled roofs, people with water pots far away", "wide shot, 24 mm lens",
      P="Kerala villagers of the 1680s in white mundu running with water pots, seen at a distance", Sx=TEMPLE,
      W="night, smoke", L="orange firelight", G=G_MYST, v=(
          "flames lick the wooden roof of an old Kerala temple at night.",
          "the fire spreads along the tiled roofs; sparks swirl into the dark sky.",
          "a roof section collapses in a burst of embers behind the stone walls.",
          "slow push in from the temple tank",
          "realistic fire, smoke and embers; distant small figures only; no injuries shown",
          "roaring fire, cracking wood, distant shouts, a temple bell")),
], tag="fire")
B("సెవెన్టీన్ ట్వెంటీ నైన్‌లో రాజైన మార్తాండ వర్మ... ఆ గుడిని మళ్ళీ కట్టించాడు.",
  "Seventeen twenty ninelo raajaina Maarthaanda Varma... aa gudini malli kattinchaadu.", 2, [
    S("hundreds of 18th-century Kerala stone masons raising granite pillars and a gopuram on scaffolds of bamboo",
      "the temple rises again", "ropes, bullocks hauling stone, chisels, dust", "aerial wide shot, 24 mm lens",
      P="Kerala stone masons of the 1730s in white mundu and head cloths", Sx=TEMPLE, W=DRY, L=GOLD, G=G_WARM),
    P("Padmanabhaswamy temple pillars corridor"),
], tag="renovate")
B("ఆయన యుద్ధాలతో... కన్యాకుమారి నుంచి కొచ్చి వరకూ ఒక పెద్ద రాజ్యం కట్టాడు.",
  "Aayana yuddhaalatho... Kanyaakumaari nunchi Kochchi varakoo oka peddha raajyam kattaadu.", 2,
  scene=MAP([(KANYAKUMARI, "కన్యాకుమారి", 0.4), (TVM, "తిరువనంతపురం", 1.2), (PARAVUR, "పరవూర్", 2.2)],
            [[75.5, 7.6], [78.5, 10.8]], [(KANYAKUMARI, PARAVUR, 1.4)]), tag="danam")
B("కానీ ఆ యుద్ధాల్లో చనిపోయిన వేలమంది... ఆయన్ని బాగా కలచివేశారని చెబుతారు.",
  "Kaani aa yuddhaallo chanipoyina velamandhi... aayanni baagaa kalachivesaarani chebuthaaru.", 2, [
    S(f"{KING} sitting alone on palace steps at dusk, his sword laid aside, eyes heavy", "the weight of war",
      "a darkening sky, smoke far on the horizon, an unlit lamp", "medium close-up, 85 mm lens", P=KING,
      L=GOLD, G=G_MYST),
], tag="danam")
B("అప్పుడు ఆయన చేసిన పని... చరిత్రలోనే చాలా అరుదైనది.",
  "Appudu aayana chesina pani... charithralone chaalaa arudhainadhi.", 2, [
    S(f"{KING} walking barefoot through a lamp-lit temple corridor towards the sanctum", "the walk",
      "rows of pillars, lamps on both sides, priests bowing", "wide symmetrical shot, 35 mm lens",
      P=f"{KING} and Kerala priests in white mundu", Sx=CORRIDOR, L=LAMP, G=G_GOLD),
])
B("సెవెన్టీన్ ఫిఫ్టీ జనవరిలో... తన రాజ్యం మొత్తాన్నీ దేవుడికే దానం చేశాడు!",
  "Seventeen fifty January lo... thana raajyam motthaannee dhevudike dhaanam chesaadu!", 2, [
    S(f"{KING} laying his royal sword at the threshold of the sanctum before the reclining Lord", "the gift of a kingdom",
      "the sword on the step, flowers, lamp flames, priests chanting", "low angle, 35 mm lens",
      P=f"{KING} kneeling, Kerala priests behind", Sx=SANCTUM, L=LAMP, G=G_GOLD, label="త్రిప్పడిదానం", v=(
          "a king in white and gold kneels at the sanctum threshold holding his sword flat.",
          "he lays the sword on the stone step and bows his head; lamp flames flicker.",
          "priests behind him raise their hands; flower petals fall around the sword.",
          "slow push in at floor level",
          "realistic cloth, flames and falling petals; respectful, the idol only glimpsed",
          "chanting, a conch, temple bells")),
], reveal=True, tag="danam")
B("దాన్ని త్రిప్పడిదానం అంటారు. అప్పటి నుంచి రాజు... పద్మనాభ దాసుడు, అంటే దేవుడి సేవకుడు.",
  "Dhaanni Thrippadidhaanam antaaru. Appati nunchi raaju... Padmanaabha Dhaasudu, ante dhevudi sevakudu.", 2,
  scene=DOC("Sri Marthanda Varma vs. State of Kerala (2020)", SC_SRC, "THE KINGDOM GIVEN TO GOD",
            ["In January 1750, he formally and solemnly dedicated the State to Sri Padmanabha, the tutelary deity of "
             "his family;",
             "and he and his successors have ever since ruled as 'Dasas', or servants of that deity."],
            "he formally and solemnly dedicated the State to Sri Padmanabha"),
  callout="1750", sub="రాజ్యమే దానం", tag="danam")
B("ఆ తర్వాత వచ్చిన ప్రతి రాజు పేరు ముందూ... ఆ బిరుదు ఉండేది.",
  "Aa tharvaatha vachchina prathi raaju peru mundhoo... aa birudhu undedhi.", 2, [
    S("a row of royal portraits of Travancore kings in a palace hall, each with a gold nameplate", "a line of servant-kings",
      "oil paintings in carved frames, brass lamps, a long red carpet", "slow pan, 35 mm lens",
      Sx=PALACE, L=LAMP, G=G_WARM, motion="pan_left", avoid=AVOID + ", real faces, readable names"),
    P("Travancore royal palace Kuthiramalika"),
], tag="danam")
B("అప్పటి నుంచి రాజ్యం ఆస్తిని... పండారవక, అంటే దేవుడి సొత్తు అని పిలిచేవారు.",
  "Appati nunchi raajyam aasthini... Pandaaravaka, ante dhevudi sotthu ani pilichevaaru.", 2, [
    S("a Travancore royal seal stamping a palm-leaf deed on a teak desk", "the god's property",
      "red seal wax, a brass stamp with a conch emblem, a lamp", "macro shot, 100 mm lens", Sx=PALACE, L=LAMP,
      G=G_WARM, avoid=AVOID + ", readable words"),
], tag="pandaravaka")
B("ఉద్యోగులకు వచ్చే జీతాన్ని కూడా... పద్మనాభుడి పణం, అంటే దేవుడిచ్చిన డబ్బు అనేవారని చరిత్రకారులు రాశారు.",
  "Udhyogulaku vachche jeethaanni kooda... Padmanaabhudi panam, ante dhevudichchina dabbu anevaarani charithrakaarulu raashaaru.", 2, [
    S("18th-century Travancore clerks counting out small silver coins to waiting palace staff", "god's salary",
      "a low wooden counter, brass trays of coins, palm-leaf registers", "medium shot, 50 mm lens",
      P="Travancore palace clerks and staff of the 1750s in white mundu, faces in soft shadow", Sx=PALACE,
      L=GOLD, G=G_WARM),
    P("Travancore coins silver chuckram"),
], tag="pandaravaka")
B("రాజులు, భక్తులు ఇచ్చిన కానుకలు... శతాబ్దాల పాటు ఆ గుడి నేలమాళిగల్లోకి చేరాయి.",
  "Raajulu, bhakthulu ichchina kaanukalu... shathaabdhaala paatu aa gudi nelamaaligalloki cheraayi.", 2, [
    S("a long line of devotees and courtiers offering gold coins, lamps and jewels at a temple across the centuries",
      "centuries of offerings", "brass plates of coins, silk bundles, gold lamps", "wide shot, 35 mm lens",
      P="Kerala devotees and royal courtiers of the 1700s in white and gold mundu, seen from behind", Sx=CORRIDOR,
      L=GOLD, G=G_GOLD),
], tag="mathilakam")
B("ఈ లెక్కలన్నీ... మతిలకం అనే తాళపత్ర రికార్డుల్లో రాసి ఉన్నాయి.",
  "Ee lekkalannee... Mathilakam ane thaalapathra recordullo raasi unnaayi.", 2, [
    S("steel racks crowded with bundles of ancient palm-leaf records in an archive", "the Mathilakam records",
      "string-tied bundles, numbered tags, a magnifying glass on a table", "medium wide, 35 mm lens",
      Sx=ARCHIVE, L=COLD, G=G_COOL, avoid=AVOID + ", readable words"),
    P("palm leaf manuscripts Kerala archives"),
], tag="mathilakam")
B("ఫోర్టీన్త్ సెంచరీ నుంచి రాసిన... ఇరవై లక్షలకు పైగా తాళపత్రాలు! ఊహించండి!",
  "Fourteenth century nunchi raasina... iravai lakshalaku paigaa thaalapathraalu! Oohinchandi!", 2,
  scene=DOC("God's Wealth, Monetized Gold, and Cultural Policy", IIMA_SRC, "TWO MILLION PALM LEAVES",
            ["Since the 14th century CE, the temple history and the history of the region of Travancore have been "
             "recorded in over two million palm leaf scrolls referred to as Mathilakam,",
             "which are now housed in the state department archives."],
            "recorded in over two million palm leaf scrolls referred to as Mathilakam"),
  callout="20 లక్షలు+", sub="తాళపత్రాలు", tag="mathilakam")
B("కానీ ఆ నేలమాళిగల్లో... అసలు ఎంత ఉంది? ఎవరూ బయట చెప్పలేదు.",
  "Kaani aa nelamaaligallo... asalu entha undhi? Evaroo bayata cheppaledhu.", 2, [
    S("a closed granite trapdoor in a temple floor with an iron ring, a lamp burning beside it", "the secret below",
      "worn stone, flowers, the lamp's shadow", "high angle, 35 mm lens", Sx=STEPS, L=LAMP, G=G_MYST),
])

# ================================================================ 3 THE COBRAS IN THE DARK
CUR.update(P=NOBODY, S=VAULT, W=INDOOR, L=TORCH, G=G_MYST)
B("నైన్టీన్ థర్టీ త్రీలో... ఎమిలీ హాచ్ అనే రచయిత్రి ఒక పుస్తకం రాశారు.",
  "Nineteen thirty threelo... Emily Hatch ane rachayithri oka pusthakam raasaaru.", 3, [
    S("an old cloth-bound 1930s travel book open on a desk beside a brass lamp and a fountain pen",
      "the old book", "yellowed pages, a pressed flower, an Oxford press emblem (unreadable)", "close-up, 50 mm lens",
      Sx=PALACE, L=LAMP, G=G_WARM, avoid=AVOID + ", readable words"),
], tag="hatch")
B("అందులో గుడి కానుకల పెట్టెల గురించి... ఒక వింత విషయం రాశారు.",
  "Andhulo gudi kaanukala pettela gurinchi... oka vintha vishayam raasaaru.", 3, [
    S("a heavy old wooden offering chest with a single coin slot on top inside a Kerala temple", "the offering chest",
      "iron bands, coins being dropped in, a brass lamp", "close-up, 50 mm lens", P=DEVOTEES, Sx=CORRIDOR,
      L=LAMP, G=G_GOLD),
], tag="hatch")
B("పైన చిన్న రంధ్రం మాత్రమే ఉన్న ఆ పెట్టెలు నిండగానే... కిందున్న నేలమాళిగల్లోకి దించేవారట.",
  "Paina chinna randhram maathrame unna aa pettelu nindagaane... kindhunna nelamaaligalloki dhinchevaarata.", 3, [
    S("an old wooden chest lowered on ropes into a dark stone pit below a temple floor", "down into the vault",
      "ropes over a wooden beam, torchlight on the chest, dust", "high angle looking down, 24 mm lens",
      P="Kerala temple workers of the 1800s in white mundu, seen from above", Sx=STEPS, L=TORCH),
], tag="hatch")
B("ఆ పుస్తకం రాయడానికి... సుమారు ఇరవై అయిదేళ్ళ ముందు, రాజ్యానికి డబ్బు అవసరం అయింది.",
  "Aa pusthakam raayadaaniki... sumaaru iravai aidhella mundhu, raajyaaniki dabbu avasaram ayindhi.", 3, [
    S("Travancore officials of the 1900s arguing over a ledger in a palace office", "the state needs money",
      "an empty treasury chest, a ledger, a hanging lamp", "medium shot, 50 mm lens", P=WORKERS.replace(
          "carrying flaming cloth torches, seen from behind", "around a table, faces in shadow"),
      Sx=PALACE, L=LAMP, G=G_WARM),
    P("Travancore old photograph palace"),
], tag="hatch")
B("ఆ పెట్టెలు తెరవాలని, కాగడాలు పట్టుకుని కొంతమంది... ఆ చీకటి గదుల్లోకి దిగారు.",
  "Aa pettelu theravaalani, kaagadaalu pattukuni konthamandhi... aa cheekati gadhulloki dhigaaru.", 3, [
    S("men with flaming cloth torches going down narrow granite steps into total darkness", "the descent",
      "smoke from the torches, wet stone, their long shadows", "from behind, low angle, 24 mm lens",
      P=WORKERS, Sx=STEPS),
    P("ancient stone steps underground India"),
], tag="hatch")
B("అక్కడ కనిపించింది... నాగుపాములు! గదుల నిండా నాగుపాములు!",
  "Akkada kanipinchindhi... naagupaamulu! Gadhula nindaa naagupaamulu!", 3, [
    S("dozens of hooded cobras rising from among old chests and pots in a torchlit underground vault",
      "the cobras rise", "flared hoods, flicking tongues, glinting coins under them, a dropped torch",
      "low angle at floor level, 24 mm lens", P=NOBODY, label="నాగుపాములు!", hero=True, v=(
          "torchlight swings into a dark vault full of old chests and pots.",
          "cobras rise one after another between the chests, hoods spreading.",
          "a torch drops to the floor; the cobras sway in its light; shadows of fleeing men on the wall.",
          "handheld push forward, then a quick stop",
          "realistic snakes and fire; the men only as shadows; no bites, no gore",
          "hissing, a dropped torch clattering, running feet")),
], reveal=True, tag="hatch_cobras")
B("వాళ్ళు ప్రాణభయంతో పారిపోయారు. ఆ సంపదకు దేవతలే పాములను కాపలా పెట్టారని... వాళ్ళ నమ్మకం.",
  "Vaallu praanabhayamtho paaripoyaaru. Aa sampadhaku dhevathale paamulanu kaapalaa pettaarani... vaalla nammakam.", 3,
  scene=DOC("Travancore: a guide book for the visitor (1933)", HATCH_SRC, "THE COBRAS IN THE VAULTS",
            ["The men, much to their surprise and horror, found the vaults infested with cobras, and quite naturally "
             "they fled for their lives.",
             "They said the gods had placed the cobras there to guard their wealth and that the State must not take "
             "it."],
            "found the vaults infested with cobras"),
  tag="hatch_cobras")
B("అలా ఆ నిధిని... ఆ తర్వాత చాలా ఏళ్ళు ఎవరూ ముట్టుకోలేదని హాచ్ రాశారు.",
  "Alaa aa nidhini... aa tharvaatha chaalaa ellu evaroo muttukoledhani Hatch raasaaru.", 3, [
    S("an untouched underground vault with chests covered in thick dust and cobwebs, one cobra coiled on a lid",
      "years of silence", "dust layers, a spider web catching a thin beam of light", "wide shot, 28 mm lens",
      L="a single thin beam of daylight through a crack", G=G_MYST),
], tag="hatch_cobras")
B("కానీ అదే పుస్తకం... ఇంకో ముఖ్యమైన విషయం కూడా చెబుతుంది. వినండి.",
  "Kaani adhe pusthakam... inko mukhyamaina vishayam kooda chebuthundhi. Vinandi.", 3, [
    S("the old 1930s book's page turning in lamplight", "the next page",
      "a finger turning the yellowed page, dust motes", "macro shot, 100 mm lens", Sx=PALACE, L=LAMP, G=G_WARM,
      avoid=AVOID + ", readable words"),
])
B("నైన్టీన్ థర్టీ వన్ ప్రాంతంలో... ఆ గదులను మళ్ళీ తెరిచారు!",
  "Nineteen thirty one praanthamlo... aa gadhulanu malli therichaaru!", 3, [
    S("an underground vault lit for the first time by bare electric bulbs on a cable, men in white carrying chests up",
      "the vaults reopened", "a cable along the steps, a big iron electric fan blowing air in, dust swirling",
      "wide shot, 28 mm lens", P=WORKERS.replace("carrying flaming cloth torches", "carrying wooden chests"),
      L="harsh yellow light of bare 1930s electric bulbs", G=G_WARM, label="1931"),
], tag="hatch1931")
B("ఈసారి కరెంటు లైట్లు, గాలి కోసం ఫ్యాన్లు పెట్టి... కొంత నిధిని బయటకు తీశారని రాశారు.",
  "Eesaari current lightlu, gaali kosam fanlu petti... kontha nidhini bayataku theesaarani raasaaru.", 3,
  scene=CHECK("ఎమిలీ హాచ్, 1933", [("కాగడాల టీమ్: పాములు, పరుగు", False, 0.6),
                                   ("1931: కరెంటు లైట్లు, ఫ్యాన్లు", True, 2.0), ("కొంత నిధి బయటకు", True, 3.4)]),
  tag="hatch1931")
B("అంటే... ఈ నేలమాళిగలు ఎప్పుడూ పూర్తిగా మూసే లేవు. గుర్తుపెట్టుకోండి.",
  "Ante... ee nelamaaligalu eppudoo poorthigaa moose levu. Gurthupettukondi.", 3, [
    S("a granite vault doorway half open with light spilling out onto dark steps", "never fully sealed",
      "dust in the light, footprints on the steps", "low angle, 35 mm lens", Sx=STEPS, L=GOLD, G=G_MYST),
], tag="hatch1931")
B("స్వాతంత్ర్యం తర్వాత, నైన్టీన్ ఫార్టీ నైన్‌లో ఈ రాజ్యం భారతదేశంలో కలిసింది.",
  "Svaathanthryam tharvaatha, nineteen forty ninelo ee raajyam Bhaarathadheshamlo kalisindhi.", 3, [
    S("a 1949 signing table with fountain pens, a seal and a printed covenant in a palace hall", "the merger",
      "two flags folded on the table, a brass inkstand, sunlight", "close-up, 50 mm lens", Sx=PALACE, L=COLD,
      G=G_COOL, avoid=AVOID + ", readable words, real faces"),
], tag="covenant")
B("మిగతా గుడులన్నీ దేవస్వం బోర్డుకు వెళ్ళాయి. కానీ ఈ గుడి మాత్రం... రాజు ట్రస్టులోనే ఉండిపోయింది.",
  "Migathaa gudulannee Dhevasvam Boardku vellaayi. Kaani ee gudi maathram... raaju trustlone undipoyindhi.", 3,
  scene=DOC("The Covenant of Travancore and Cochin (1949), Art. VIII(b)", SC_SRC, "VESTED IN THE RULER",
            ["The administration of Sri Padmanabhaswamy Temple, the Sri Pandaravaga properties and all other "
             "properties and funds of the said temple now vested in trust in the Ruler of the covenanting State of "
             "Travancore"],
            "now vested in trust in the Ruler of the covenanting State of Travancore"),
  tag="covenant")
B("గుడి ఖర్చుల కోసం... ప్రభుత్వం ఏటా అయిదు లక్షల రూపాయలు ఇవ్వాలని కూడా ఆ ఒప్పందంలో రాశారు.",
  "Gudi kharchula kosam... prabhuthvam etaa aidhu lakshala roopaayalu ivvaalani kooda aa oppandhamlo raasaaru.", 3, [
    S("an old government treasury ledger with a column of rupee figures and a stack of 1950s rupee notes",
      "the yearly grant", "a brass paperweight, an ink pot, a ceiling fan's shadow", "close-up, 50 mm lens",
      Sx=PALACE, L=COLD, G=G_COOL, avoid=AVOID + ", readable words, readable numbers"),
], tag=["covenant", "covenant5"])
B("నైన్టీన్ సెవెంటీ వన్‌లో రాజుల భరణాలు, ప్రత్యేక హక్కులు... రాజ్యాంగ సవరణతో రద్దయ్యాయి.",
  "Nineteen seventy onelo raajula bharanaalu, prathyeka hakkulu... raajyaanga savaranatho radhdhayyaayi.", 3, [
    S("an old palace gate with its royal crest half in shadow, a lock on the gate and dry leaves", "the end of privileges",
      "faded crest, rust on the hinges, sunset light", "medium wide, 35 mm lens", Sx=PALACE, L=GOLD, G=G_MYST,
      avoid=AVOID + ", readable words"),
], tag="privy")
B("నైన్టీన్ నైన్టీ వన్‌లో చివరి రాజు చనిపోయాక... ఆయన తమ్ముడు గుడి బాధ్యత చూశారు.",
  "Nineteen ninety onelo chivari raaju chanipoyaaka... aayana thammudu gudi baadhyatha choosaaru.", 3, [
    S("an old palace doorway with a garland-draped empty chair and a lit lamp", "the passing of the last ruler",
      "white flowers, a brass lamp, sunlight through wooden lattice", "medium shot, 50 mm lens", Sx=PALACE,
      L=GOLD, G=G_WARM, avoid=AVOID + ", real faces"),
], tag="ruler1991")

# ================================================================ 4 ONE MAN'S PETITION
CUR.update(P=NOBODY, S=FORT, W=HUMID, L=GOLD, G=G_WARM)
B("అసలు ఈ నేలమాళిగల కథ... బయటకు ఎలా వచ్చింది? ఒక్క మనిషి వల్ల!",
  "Asalu ee nelamaaligala katha... bayataku elaa vachchindhi? Okka manishi valla!", 4, [
    S("an elderly man in a white mundu and shawl walking alone towards the temple's west gate before dawn, seen from "
      "behind", "one man", "a lamp in the gateway, wet stone street, mist", "wide from behind, 35 mm lens",
      P="an elderly Kerala man in his late 60s in a white mundu and shawl, seen only from behind", label="ఒక్కడు"),
], tag="petition")
B("ఆయన పేరు టి పి సుందరరాజన్. ఒకప్పటి ఐ పి ఎస్ అధికారి, తర్వాత లాయర్.",
  "Aayana peru T P Sundararajan. Okappati I P S adhikaari, tharvaatha lawyer.", 4, [
    S("a modest lawyer's desk in an old house near a temple: case files, a black advocate's coat on a chair",
      "the lawyer's desk", "a framed temple picture, a lamp, stacks of papers tied with string",
      "medium shot, 50 mm lens", Sx="an old tiled Kerala house near a temple, wooden shutters", L=LAMP,
      avoid=AVOID + ", real faces, readable words"),
], tag="petition")
B("గుడి పక్కనే ఉండేవారు. రోజూ తెల్లవారుజామునే... గంటలకొద్దీ గుడిలోనే గడిపేవారు.",
  "Gudi pakkane undevaaru. Roju thellavaarujaamune... gantalakodhdhee gudilone gadipevaaru.", 4, [
    S("devotees sitting in prayer in a long lamp-lit temple corridor before dawn", "a devotee's routine",
      "folded hands, oil lamps, a priest passing far away", "wide shot, 35 mm lens", P=DEVOTEES, Sx=CORRIDOR,
      L=LAMP, G=G_GOLD),
    P("Padmanabhaswamy temple lamps"),
], tag="petition")
B("రోజూ తెల్లవారుజామున రెండున్నరకే లేచి... సుమారు ఎనిమిది గంటలు గుడిలోనే ఉండేవారట.",
  "Roju thellavaarujaamuna rendunnarake lechi... sumaaru enimidhi gantalu gudilone undevaarata.", 4, [
    S("a Kerala temple gate in the dark at half past two in the morning, a lone lamp burning, a figure in white from behind",
      "before dawn", "a wall clock glow far away, wet stone, mist", "wide from behind, 35 mm lens",
      P="an elderly Kerala man in a white mundu and shawl, seen only from behind", Sx=FORT, W=HUMID,
      L="deep blue night with one warm lamp", G=G_MYST),
], tag="petition")
B("ఇంత పెద్ద సంపదకు సరైన భద్రత లేదని... ఆయన చాలా భయపడ్డారు.",
  "Intha peddha sampadhaku saraina bhadhratha ledhani... aayana chaalaa bhayapaddaaru.", 4, [
    S("a dusty old padlock on a temple storeroom door, a crack in the wooden frame", "the fear",
      "rust, a cobweb, lamplight", "close-up, 85 mm lens", Sx=STEPS, L=LAMP, G=G_MYST),
], tag="petition")
B("అందుకే టూ థౌజండ్ నైన్‌లో... గుడి నిర్వహణపై కేరళ హైకోర్టులో కేసు వేశారు.",
  "Andhuke two thousand ninelo... gudi nirvahanapai Kerala High Courtlo case vesaaru.", 4, [
    S("a thick bundle of petition papers tied with red tape placed on a court clerk's desk", "the petition is filed",
      "a stamp, a fountain pen, a fan turning above", "close-up, 50 mm lens", Sx=COURT, L=COLD, G=G_COOL,
      avoid=AVOID + ", real faces, readable words"),
], tag="petition", callout="2009", sub="రిట్ పిటిషన్")
B("ట్వెంటీ ఎలెవెన్ జనవరిలో హైకోర్టు ఒక పెద్ద తీర్పు ఇచ్చింది.",
  "Twenty eleven January lo High Court oka peddha theerpu ichchindhi.", 4,
  scene=DOC("Kerala High Court directions, 31 Jan 2011 (quoted by the Supreme Court)", SC_SRC, "OPEN ALL KALLARAS",
            ["There will be direction to the authority constituted by the Government to open all Kallaras, make "
             "inventory of the entire articles and create a Museum",
             "and exhibit all the treasures of the Temple for the public, devotees and the tourists to view the "
             "same"],
            "open all Kallaras, make inventory of the entire articles and create a Museum"),
  tag="hc2011")
B("గుడిని ప్రభుత్వం తీసుకోవాలి. అన్ని గదులూ తెరవాలి. ఒక మ్యూజియం పెట్టాలి.",
  "Gudini prabhuthvam theesukovaali. Anni gadhuloo theravaali. Oka museum pettaali.", 4, [
    S("a bright imagined museum hall inside a temple compound with gold crowns in glass cases", "the museum idea",
      "spotlights, glass, a temple pillar in the background", "wide shot, 35 mm lens",
      Sx="a modern museum gallery built in Kerala temple style", L="clean white museum light", G=G_COOL),
], tag="hc2011")
B("కోర్టు లాజిక్ ఏంటి? చివరి రాజు చనిపోయాక... ఆ హక్కులూ ముగిశాయని.",
  "Court logic enti? Chivari raaju chanipoyaaka... aa hakkuloo mugishaayani.", 4, [
    S("an empty carved royal throne in a dim palace hall with a single beam of light on it", "no king any more",
      "dust on the velvet, a folded umbrella of state, a brass lamp gone out", "wide shot, 35 mm lens",
      Sx=PALACE, L="a single cold beam of daylight", G=G_MYST, label="రాజు లేడు"),
], tag="hc_reason")
B("ఈ తీర్పును సవాల్ చేస్తూ రాజ కుటుంబం... ఢిల్లీలోని సుప్రీం కోర్టుకు వెళ్ళింది.",
  "Ee theerpunu savaal chesthoo raaja kutumbam... Dhillee loni Supreme Courtku vellindhi.", 4, [
    S("the white dome and colonnade of a grand Indian court building in Delhi at morning", "to the Supreme Court",
      "lawyers' black coats on the steps far away, pigeons, a flag", "wide shot, 35 mm lens",
      P="lawyers in black coats far away, no faces", Sx="the Supreme Court of India building, New Delhi",
      W=DRY, L=GOLD, G=G_COOL),
    P("Supreme Court of India building"),
], tag="sc_inventory")
B("సుప్రీం కోర్టు ఆ ప్రభుత్వ స్వాధీనాన్ని నిలిపివేసింది. కానీ ఒక షరతు పెట్టింది.",
  "Supreme Court aa prabhuthva svaadheenaanni nilipivesindhi. Kaani oka sharathu pettindhi.", 4, [
    S("a court order sheet with an official seal being signed with a fountain pen", "the stay, with a condition",
      "a round seal, a blotter, a ceiling fan's shadow", "macro shot, 100 mm lens", Sx=COURT, L=COLD, G=G_COOL,
      avoid=AVOID + ", readable words, real faces"),
], tag="sc_stay")
B("ట్వెంటీ ఎలెవెన్ మేలో సుప్రీం కోర్టు చెప్పింది... ముందు ప్రతి గదిలో ఏముందో లెక్క తీయండి.",
  "Twenty eleven Maylo Supreme Court cheppindhi... mundhu prathi gadhilo emundho lekka theeyandi.", 4,
  scene=MAP([(DELHI, "సుప్రీం కోర్టు", 0.4), (TVM, "పద్మనాభస్వామి ఆలయం", 2.0)], [[70.0, 6.0], [86.0, 31.0]],
            [(DELHI, TVM, 1.0)]), tag="sc_inventory")
B("ఇద్దరు రిటైర్డ్ జడ్జిలు, పురావస్తు శాఖ అధికారి... అందరి ముందే లెక్కలు.",
  "Iddharu retired judgelu, puraavasthu shaakha adhikaari... andhari mundhe lekkalu.", 4,
  scene=CHECK("సుప్రీం కోర్టు ఆదేశం, మే 2011", [("ఇద్దరు రిటైర్డ్ జడ్జిలు", True, 0.6),
                                              ("ఏ ఎస్ ఐ అధికారి", True, 1.8), ("వీడియో, ఫొటోలు", True, 3.0)]),
  tag="sc_inventory")
B("అందులో రెండు గదులు... ఏ, బి... వంద ఏళ్ళకు పైగా తెరవలేదని అప్పుడు చెప్పారు.",
  "Andhulo rendu gadhulu... A, B... vandha ellaku paigaa theravaledhani appudu cheppaaru.", 4, [
    S("two ancient vault doors side by side under a temple, sealed with old locks and thick dust", "A and B",
      "brass locks gone green, cobwebs, a torch beam", "wide frontal, 28 mm lens", Sx=STEPS, L=TORCH, G=G_MYST,
      label="ఏ, బి"),
], tag="ab_century")
B("కేసు వేసిన సుందరరాజన్ కూడా... ఆ లెక్కలు చూసే బృందంలో ఒకరు అయ్యారు.",
  "Case vesina Sundararajan kooda... aa lekkalu choose brundhamlo okaru ayyaaru.", 4, [
    S("an inventory team in white mundu gathering at a temple door at dawn, seen from behind", "the team assembles",
      "notebooks, torches, a video camera on a tripod, police at the gate", "wide from behind, 35 mm lens",
      P=TEAM, Sx=CORRIDOR, L=GOLD),
], tag="petition")

# ================================================================ 5 WHAT THEY FOUND
CUR.update(P=TEAM, S=STEPS, W=INDOOR, L=TORCH, G=G_GOLD)
B("ట్వెంటీ ఎలెవెన్ జూన్ ట్వెంటీ సెవెన్. పద్మనాభస్వామి గుడి మొదటి నేలమాళిగ తాళం తీశారు.",
  "Twenty eleven June twenty seven. Padmanabhaswamy gudi modhati nelamaaliga thaalam theesaaru.", 5, [
    S("an old brass key turning in a huge rusted lock on an iron grille under a temple", "the first lock opens",
      "rust flakes falling, a torch beam, a hand in a white shawl sleeve", "macro shot, 100 mm lens",
      label="జూన్ 27"),
], tag="sc_inventory")
B("ఒక్కో పెట్టె తెరుస్తుంటే... టార్చ్ వెలుగులో కళ్ళు చెదిరే బంగారం!",
  "Okko pette therusthunte... torch velugulo kallu chedhire bangaaram!", 5, [
    S("an old wooden chest opened in a dark vault, gold coins and jewels glowing in the torch beams",
      "the chest opens", "hands lifting the lid, coins sliding, dust rising", "close-up, 35 mm lens", Sx=VAULT,
      hero=True, v=(
          "torch beams fall on an old wooden chest in a dark stone vault.",
          "hands lift the heavy lid; dust rises; a gold glow spreads over their faces' shadows.",
          "gold coins and gem-studded ornaments shine inside as the beams sweep over them.",
          "slow push in over the shoulders",
          "realistic dust, torchlight and metal reflections; faces stay in shadow",
          "a wooden creak, coins clinking, a gasp")),
], reveal=True, tag="vaultA")
B("బంగారు నాణేలు, వజ్రాలు, రత్నాలు పొదిగిన కిరీటాలు, విగ్రహాలు...",
  "Bangaaru naanelu, vajraalu, rathnaalu podhigina kireetaalu, vigrahaalu...", 5, [
    S("a gem-studded gold crown on a velvet cloth beside a small gold idol and a heap of coins", "the crown",
      "rubies, emeralds and diamonds catching the light", "macro shot, 100 mm lens", Sx=VAULT, P=NOBODY,
      label="కిరీటాలు"),
    P("gold crown jewels India museum"),
], tag="vaultA")
B("చెక్క పెట్టెల్లో బంగారు నాణేలు, బస్తాల నిండా రత్నాలు ఉన్నాయని... పర్యాటక శాఖ కూడా రాసింది.",
  "Chekka pettello bangaaru naanelu, basthaala nindaa rathnaalu unnaayani... paryaataka shaakha kooda raasindhi.", 5, [
    S("old cloth sacks split open on a vault floor spilling rubies, emeralds and diamonds next to wooden boxes",
      "sacks of gems", "gems catching torchlight, a frayed rope tie, coins under them", "low close-up, 35 mm lens",
      Sx=VAULT, P=NOBODY, motion="pan_left"),
], tag="vaultA")
B("బంగారు తామర పువ్వులు, బంగారు దీపాలు, హారాలు, పతకాలు... లెక్కలు, పరిశీలనకే చాలా కాలం పట్టింది.",
  "Bangaaru thaamara puvvulu, bangaaru dheepaalu, haaraalu, pathakaalu... lekkalu, pareesheelanake chaalaa kaalam pattindhi.", 5, [
    S("golden lotus flowers, tiered gold lamps and long gold necklaces laid out in rows on white cloth for counting",
      "the long count", "numbered tags, a weighing scale, a ledger", "high angle, 35 mm lens", Sx=VAULT, P=TEAM,
      L="clean white work lamps", G=G_GOLD, label="బంగారు తామరలు"),
    P("gold lotus temple ornament India"),
], tag=["vaultA", "longcount"])
B("విజయనగర సామ్రాజ్యం నాణేలు... యూరప్ దేశాల నాణేలు కూడా దొరికాయి.",
  "Vijayanagara saamraajyam naanelu... Europe dheshaala naanelu kooda dhorikaayi.", 5,
  scene=SPLIT("Vijayanagara gold coin", "విజయనగర నాణెం", "European gold coin 18th century", "యూరప్ నాణెం"),
  tag="vaultA")
B("ఇవన్నీ శతాబ్దాలుగా... దేవుడికి వచ్చిన కానుకలే అని చరిత్రకారులు చెబుతారు.",
  "Ivannee shathaabdhaalugaa... dhevudiki vachchina kaanukale ani charithrakaarulu chebuthaaru.", 5, [
    S("an old Travancore copper coin with a conch emblem on a palm-leaf record", "offerings over centuries",
      "patina, incised palm-leaf letters (unreadable), a brass lamp", "macro shot, 100 mm lens", P=NOBODY,
      Sx=ARCHIVE, L=LAMP, G=G_WARM, avoid=AVOID + ", readable words"),
    P("Travancore coin"),
], tag="mathilakam")
B("మిగతా గదులు సి, డి, ఇ, ఎఫ్... పూజలకు, ఉత్సవాలకు తరచూ తెరిచేవే.",
  "Migathaa gadhulu C, D, E, F... poojalaku, uthsavaalaku tharachoo theriche.", 5,
  scene=CHECK("ఆరు గదులు", [("ఏ: అపారమైన నిధి", True, 0.4), ("సి, డి: పూజల వస్తువులు", True, 1.4),
                           ("ఇ, ఎఫ్: దేవుడి ఆభరణాలు", True, 2.4), ("బి: మూసే ఉంది", False, 3.4)]),
  tag="cdef")
B("రాజ కుటుంబం కోర్టుకు ఇచ్చిన అఫిడవిట్‌లో ఒకటే మాట... ఇవన్నీ దేవుడివే.",
  "Raaja kutumbam Courtku ichchina affidavitlo okate maata... ivannee dhevudive.", 5,
  scene=DOC("Affidavit of 14.7.2011 (quoted by the Supreme Court)", SC_SRC, "IT ALL BELONGS TO THE DEITY",
            ["All articles, ornaments, valuables, precious stones, antiques without exception found in the "
             "Kallaras belong to the Presiding Deity of Shree Padmanabhaswamy Temple",
             "and neither Mr. Marthanda Varma nor his family members have any claim over them."],
            "belong to the Presiding Deity of Shree Padmanabhaswamy Temple"),
  tag="deity_owns")
B("మరి విలువ ఎంత? వార్తా పత్రికలు అంచనాలు వేయడం మొదలుపెట్టాయి.",
  "Mari viluva entha? Vaarthaa pathrikalu anchanaalu veyadam modhalupettaayi.", 5, [
    S("a pile of 2011 Indian newspapers on a tea-shop bench, headlines blurred, a glass of tea", "the headlines",
      "smudged ink, a fan blowing the pages, a radio", "close-up, 50 mm lens", P=NOBODY,
      Sx="a small Kerala tea shop with a wooden bench", W=HUMID, L=GOLD, G=G_WARM,
      avoid=AVOID + ", readable headlines"),
], tag="estimate")
B("ముందు తొంభై వేల కోట్లు అన్నారు. కొన్ని రోజుల్లోనే లక్ష కోట్ల రూపాయలు!",
  "Mundhu thombhai vela kotlu annaaru. Konni rojullone laksha kotla roopaayalu!", 5, [
    S("an endless heap of gold coins and ornaments filling a dark vault from wall to wall", "the number grows",
      "torchlight on gold, chests buried in coins", "wide high angle, 24 mm lens", P=NOBODY, Sx=VAULT,
      label="₹1 లక్ష కోట్లు"),
], reveal=True, tag="estimate", callout="₹1 లక్ష కోట్లు", sub="మీడియా అంచనా, 2011")
B("కొందరు ట్వెంటీ టూ బిలియన్ డాలర్లు అన్నారు. ఇంకొందరు... ఒక ట్రిలియన్ డాలర్లు అని కూడా!",
  "Kondharu twenty two billion dollarlu annaaru. Inkondharu... oka trillion dollarlu ani kooda!", 5,
  scene=DOC("God's Wealth, Monetized Gold, and Cultural Policy", IIMA_SRC, "ESTIMATES, NOT A VALUATION",
            ["These questions take on another dimension when the cultural goods in question are estimated at "
             "anywhere between 22 billion to one trillion dollars (and counting)."],
            "estimated at anywhere between 22 billion to one trillion dollars"),
  callout="$22 బిలియన్?", sub="అంచనాలు మాత్రమే", tag="estimate")
B("కానీ ఒక్క నిజం గుర్తుంచుకోండి. ఇవన్నీ ఊహాగానాలే... ఎవరూ అధికారికంగా విలువ కట్టలేదు.",
  "Kaani okka nijam gurthunchukondi. Ivannee oohaagaanaale... evaroo adhikaarikangaa viluva kattaledhu.", 5,
  scene=CHECK("అసలు విలువ?", [("మీడియా అంచనాలు", True, 0.6), ("అధికారిక విలువ", False, 2.0),
                             ("పురాతన విలువ లెక్కించలేనిది", True, 3.2)]), tag=["estimate", "novalue"])
B("సుప్రీం కోర్టు కూడా... లెక్క చూడండి, అమ్మడానికి కాదు అని చెప్పింది.",
  "Supreme Court kooda... lekka choodandi, ammadaaniki kaadhu ani cheppindhi.", 5, [
    S("an inventory officer writing in a thick ledger by torchlight beside opened chests", "counting, not selling",
      "a weighing scale with small gold items, a camera on a tripod", "medium shot, 50 mm lens", Sx=VAULT,
      avoid=AVOID + ", readable words, real faces"),
    P("gold coins hoard museum India"),
], tag="novalue")
B("గుడి చుట్టూ కమాండోలు. గేట్ల దగ్గర ఇరవై నాలుగు గంటల కాపలా.",
  "Gudi chuttoo commandolu. Gaetla dhaggara iravai naalugu gantala kaapalaa.", 5, [
    S("armed Indian police commandos in black and khaki guarding a Kerala temple gate at night", "the guard",
      "flood lights, a metal detector frame, a barricade, the lit gopuram behind", "wide shot, 35 mm lens",
      P="Indian police commandos in black uniforms with helmets, faces not visible", Sx=TEMPLE, W="night",
      L="harsh white floodlight and orange temple lamps", G=G_COOL),
    P("Padmanabhaswamy temple police security"),
], tag="security")
B("తర్వాత ఐదు అంచెల భద్రత వచ్చింది. యాభైకి పైగా కెమెరాలు, మెటల్ డిటెక్టర్లు.",
  "Tharvaatha aidhu anchela bhadhratha vachchindhi. Yaabhaiki paigaa camerelu, metal detectorlu.", 5, [
    S("security cameras and a metal detector gate at a Kerala temple entrance, devotees passing through",
      "five-tier security", "CCTV domes on old stone, a baggage scanner, police at a desk", "medium wide, 35 mm lens",
      P=DEVOTEES, Sx=TEMPLE, W=DRY, L=GOLD, G=G_COOL),
], tag="fivetier")
B("నేషనల్ మ్యూజియం డైరెక్టర్ నేతృత్వంలో... ఒక నిపుణుల కమిటీ వచ్చింది.",
  "National Museum director nethruthvamlo... oka nipunula committee vachchindhi.", 5, [
    S("conservation experts in gloves examining an antique gold lamp under a magnifying lamp", "the experts",
      "soft brushes, labelled trays, a microscope", "close-up, 85 mm lens",
      P="Indian conservation experts in white coats and gloves, faces out of frame", Sx=VAULT,
      L="clean white work lamp", G=G_COOL),
], tag="experts")
B("ప్రతి వస్తువును మూడు రకాలుగా విడదీయాలి. చారిత్రక విలువ, పూజకు అవసరం, కేవలం డబ్బు విలువ.",
  "Prathi vasthuvunu moodu rakaalugaa vidadheeyaali. Chaarithraka viluva, poojaku avasaram, kevalam dabbu viluva.", 5,
  scene=CHECK("నిపుణుల కమిటీ: మూడు రకాలు", [("చారిత్రక, కళా విలువ", True, 0.6), ("పూజలకు అవసరం", True, 2.0),
                                          ("కేవలం డబ్బు విలువ", True, 3.4)]), tag="experts")
B("వాళ్ళ పనుల్లో ఒకటి... బి గదిని ఇప్పుడు తెరవాలా వద్దా? అని సలహా చెప్పడం.",
  "Vaalla panullo okati... B gadhini ippudu theravaalaa vaddhaa? Ani salahaa cheppadam.", 5,
  scene=DOC("Supreme Court order on the Expert Committee (quoted in 2020)", SC_SRC, "SHOULD B BE OPENED?",
            ["(f) Examine and give an opinion whether it is necessary to open Kallara 'B' at this stage."],
            "whether it is necessary to open Kallara 'B' at this stage"),
  tag="experts")

# ================================================================ 6 THE DOOR THAT WAS NOT OPENED
CUR.update(P=NOBODY, S=STEPS, W=INDOOR, L=TORCH, G=G_MYST)
B("ఐదు గదులు తెరిచారు. మరి బి గది దగ్గర... ఏం జరిగింది?",
  "Aidhu gadhulu therichaaru. Mari B gadhi dhaggara... em jarigindhi?", 6, [
    S("five open vault doorways glowing gold in a row and one dark sealed door at the end", "five open, one shut",
      "torch beams, dust, the cobra carving on the last door", "long corridor shot, 35 mm lens", label="5 + 1"),
], tag="fiveopen")
B("బి గది... గర్భగుడికి చాలా దగ్గరగా, ఏ గది పక్కనే ఉంది.",
  "B gadhi... garbhagudiki chaalaa dhaggaragaa, A gadhi pakkane undhi.", 6,
  scene=DOC("Amicus Curiae report (quoted by the Supreme Court)", SC_SRC, "WHERE IS VAULT B?",
            ["there is a mandapam outside and by the side of Narasimha Murthy is Kallara 'A' adjoined by "
             "Kallara 'B'.",
             "Kallaras 'E' and 'F' are close to the sanctum."],
            "Kallara 'A' adjoined by Kallara 'B'"),
  tag="bplace")
B("బృందం దాన్ని తెరవడానికి ప్రయత్నించింది. కానీ లోపలి తలుపు లివర్... జామ్ అయిపోయింది.",
  "Brundham dhaanni theravadaaniki prayathninchindhi. Kaani lopali thalupu lever... jaam aipoyindhi.", 6, [
    S("gloved hands straining at a rusted iron lever on an ancient vault door that will not move", "the lever is stuck",
      "rust dust falling, a crowbar leaning on the wall, torch beams", "close-up, 50 mm lens",
      P="hands of the inventory team in white shawl sleeves, no faces", v=(
          "hands grip a rusted iron lever on an old iron-bound door under a temple.",
          "they pull hard; rust dust falls but the lever does not move.",
          "the hands let go; the torch beam settles on the carved cobra above the lever.",
          "static close-up, then a slow tilt up",
          "realistic strain, rust dust, torchlight; the door stays shut",
          "metal grinding, heavy breathing, a low drone")),
], tag="jammed")
B("ఏ తాళం చెవికీ ఆ ఇనుప తలుపు తెరుచుకోలేదని... అప్పటి వార్తలు చెప్పాయి.",
  "E thaalam chevikee aa inupa thalupu therachukoledhani... appati vaarthalu cheppaayi.", 6, [
    S("a ring of old iron keys hanging from a nail beside the sealed cobra door", "no key fits",
      "keys of many sizes, rust, a cobweb", "close-up, 85 mm lens"),
], tag="jammed")
B("రాజ కుటుంబం అఫిడవిట్ ఏం చెప్పింది? తలుపు మీద ఉన్న సర్ప చిహ్నం...",
  "Raaja kutumbam affidavit em cheppindhi? Thalupu meedha unna sarpa chihnam...", 6, [
    S("the carved cobra emblem on the old vault door lit by one oil lamp", "the serpent sign",
      "flower offering at the door's foot, sandal paste marks on the stone", "macro shot, 100 mm lens",
      L=LAMP, label="సర్ప చిహ్నం"),
    P("naga stone carving Kerala"),
], tag="serpent_sign")
B("ఆ గది తెరవడం శుభం కాదని సూచిస్తోందట. తెరిస్తే దేవుడి ఆగ్రహం వస్తుందని... భక్తుల నమ్మకం.",
  "Aa gadhi theravadam shubham kaadhani soochisthondhata. Theristhe dhevudi aagraham vasthundhani... bhakthula "
  "nammakam.", 6, [
    S(f"{PRIEST} performing an anxious prayer with a lamp before the sealed door, devotees behind",
      "fear of the Lord's anger", "camphor flame, folded hands, the carved cobras", "medium wide, 35 mm lens",
      P=f"{PRIEST} and Kerala devotees seen from behind", L=LAMP),
], tag=["serpent_sign", "badluck"])
B("ముందు దేవప్రశ్నం అనే జ్యోతిష ఆచారం చేయాలని... వాళ్ళు కోరారు.",
  "Mundhu Dhevaprashnam ane jyothisha aachaaram cheyaalani... vaallu koraaru.", 6, [
    S("Kerala astrologers seated on the floor around a chart drawn with cowrie shells and a lit lamp",
      "the deva prashnam", "cowrie shells, a palm-leaf chart, a brass lamp, flowers", "high angle, 35 mm lens",
      P="elderly Kerala astrologers in white mundu with sacred thread, seen from above", Sx=CORRIDOR, L=LAMP,
      G=G_GOLD),
    P("Kerala astrology cowrie shells"),
], tag="serpent_sign")
B("ఆ గది గర్భగుడికి దగ్గర కాబట్టి... తెరిస్తే కట్టడానికీ ప్రమాదమని కూడా వాళ్ళు అంటారు.",
  "Aa gadhi garbhagudiki dhaggara kaabatti... theristhe kattadaanikee pramaadhamani kooda vaallu antaaru.", 6, [
    S("a crack line in old granite blocks near a sanctum wall, lamplight raking across the stone", "fear for the stone",
      "ancient joints, soot, a small brass lamp", "close-up, 50 mm lens", L=LAMP, G=G_MYST),
], tag="serpent_sign")
B("ఆ తర్వాత ట్వెంటీ ఎలెవెన్ జులైలో... ఒక షాకింగ్ వార్త వచ్చింది.",
  "Aa tharvaatha twenty eleven Julylo... oka shocking vaartha vachchindhi.", 6, [
    S("a dark rainy night outside an old tiled house near a temple, one window lit", "the shocking news",
      "rain on the tiles, a lamp in the window, the gopuram silhouette", "wide shot, 35 mm lens",
      Sx=FORT, W=MONSOON, L="dim lamplight in rain", G=G_MYST, avoid=AVOID + ", real faces"),
], tag="sundar_death")
B("కేసు వేసిన సుందరరాజన్... సెవెంటీ ఏళ్ళ వయసులో జ్వరంతో చనిపోయారు.",
  "Case vesina Sundararajan... seventy ella vayasulo jvaramtho chanipoyaaru.", 6, [
    S("a single brass lamp burning beside a folded white shawl and a closed case file", "a life ends",
      "white flowers, a garland, rain light from a window", "close-up, 85 mm lens",
      Sx="an old tiled Kerala house room", L=LAMP, G=G_MYST, avoid=AVOID + ", real faces, bodies"),
], tag="sundar_death")
B("అది దేవుడి ఆగ్రహమే అని నమ్మారు చాలామంది. కానీ కుటుంబం మాత్రం... అనారోగ్యమే అంది.",
  "Adhi dhevudi aagrahame ani nammaaru chaalaamandhi. Kaani kutumbam maathram... anaarogyame andhi.", 6,
  scene=CHECK("ఆగ్రహమా? అనారోగ్యమా?", [("ప్రజల నమ్మకం: దేవుడి ఆగ్రహం", False, 0.6),
                                      ("కుటుంబం: జ్వరం, అనారోగ్యం", True, 2.2)]), tag="sundar_death")
B("ఇంకో కథ కూడా చెబుతారు. ఆ తలుపు తెరిస్తే... పాముల గుంపు బయటకు వస్తుందని!",
  "Inko katha kooda chebuthaaru. Aa thalupu theristhe... paamula gumpu bayataku vasthundhani!", 6, [
    S("a crack of darkness under the cobra door with the shadows of many snakes moving behind it", "the snake story",
      "dust trembling on the floor, a lamp flame bending", "low angle at the floor, 24 mm lens", L=LAMP),
], tag="cobra_story")
B("నరసింహుడే ఆ గదికి కాపలా అని కూడా... అక్కడి వాళ్ళు నమ్ముతారు.",
  "Narasimhude aa gadhiki kaapalaa ani kooda... akkadi vaallu nammuthaaru.", 6, [
    S("a fierce carved stone Narasimha guarding a dark temple passage, lamp smoke curling around it",
      "the guardian", "a lion face, flowers at its feet, soot on the stone", "low angle, 35 mm lens",
      L=LAMP, G=G_EPIC),
    P("Narasimha stone sculpture Kerala"),
], tag="cobra_story")
B("అసలు బి గదిలో... రాజులు కష్టకాలం కోసం దాచిన రిజర్వ్ సంపద ఉందని ఇంకో నమ్మకం.",
  "Asalu B gadhilo... raajulu kashtakaalam kosam dhaachina reserve sampadha undhani inko nammakam.", 6, [
    S("an imagined sealed chamber holding iron jars and stacked gold bars under a temple", "the rumoured reserve",
      "iron jars, gold bars, sacks, all half in shadow", "wide shot, 28 mm lens", Sx=VAULT, L=TORCH,
      label="రహస్య నిధి?"),
], tag="reserve")
B("కానీ ఇక్కడే అసలు ట్విస్ట్... ఒక ఆడిట్ రిపోర్టు వచ్చింది.",
  "Kaani ikkade asalu twist... oka audit report vachchindhi.", 6, [
    S("a thick bound audit report with many coloured tabs on a desk under a lamp", "the audit report arrives",
      "two volumes, sticky tabs, a red pen, a calculator", "close-up, 50 mm lens", Sx=COURT, L=COLD, G=G_COOL,
      avoid=AVOID + ", readable words, real faces"),
], tag="rai")
B("కోర్టు నియమించిన మాజీ సి ఏ జి వినోద్ రాయ్... గుడి లెక్కలు ఆడిట్ చేశారు.",
  "Court niyaminchina maajee C A G Vinod Rai... gudi lekkalu audit chesaaru.", 6, [
    S("auditors' desks in a temple office covered with old ledgers and registers, a fan turning",
      "the special audit", "ledgers, weighing records, a magnifying glass", "medium wide, 35 mm lens",
      P="auditors in white shirts seen from behind", Sx="a temple office with wooden cupboards", L=COLD,
      G=G_COOL, avoid=AVOID + ", real faces, readable words"),
], tag="rai")
B("ట్వెంటీ ఫోర్టీన్‌లో కోర్టు ఒక కొత్త కమిటీ, ప్రత్యేక ఆడిట్ ఆదేశించింది. అమికస్ క్యూరీ గోపాల్ సుబ్రమణియం సలహాతో.",
  "Twenty fourteenlo Court oka kottha committee, prathyeka audit aadheshinchindhi. Amicus curiae Gopal Subramaniam salahaatho.", 6, [
    S("a court-appointed audit team's sealed boxes of temple registers being carried into an office", "the 2014 audit",
      "cardboard boxes with seals, a trolley, ledgers", "medium wide, 35 mm lens",
      P="office staff in white shirts carrying boxes, faces not visible", Sx="a temple office corridor", L=COLD,
      G=G_COOL, avoid=AVOID + ", readable words, real faces"),
], tag="audit2014")
B("ఆ రిపోర్టు ప్రకారం... బి గదిని నైన్టీన్ నైన్టీలో, టూ థౌజండ్ టూలో తెరిచారట!",
  "Aa report prakaaram... B gadhini nineteen ninetylo, two thousand twolo therichaarata!", 6,
  scene=DOC("God's Wealth, Monetized Gold, and Cultural Policy", IIMA_SRC, "WAS B OPENED BEFORE?",
            ["This was followed by another status report in 2014,",
             "It also stated that the vaults had been opened twice in the past, once in 1990 and five times in "
             "2002"],
            "once in 1990 and five times in 2002"),
  reveal=True, callout="1990, 2002?", sub="ఆడిట్ వాదన", tag="rai")
B("కనీసం ఏడు సార్లు అని కొన్ని పత్రికలు రాశాయి. దీన్ని ఎవరూ పూర్తిగా నిరూపించలేదు.",
  "Kaneesam edu saarlu ani konni pathrikalu raasaayi. Dheenni evaroo poorthigaa niroopinchaledhu.", 6, [
    S("two old temple register books open side by side with dates circled, under a lamp", "the disputed record",
      "red circles, a ruler, dust", "close-up, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_MYST,
      avoid=AVOID + ", readable dates, readable words"),
], tag="rai")
B("అంటే నిజంగా తెరిచారా? తెరిస్తే... ఆ శాపం ఎటు పోయింది?",
  "Ante nijangaa therichaaraa? Theristhe... aa shaapam etu poyindhi?", 6, [
    S("the cobra-carved vault door with a faint old handprint in the dust on it", "the question",
      "a handprint, scratches near the lock, torchlight", "macro shot, 100 mm lens", label="శాపమా?"),
], tag="rai")

B("గుర్తుందా? వందేళ్ళ క్రితమే... కాగడాలతో, కరెంటు లైట్లతో ఈ గదుల్లోకి మనుషులు దిగారు.",
  "Gurthundhaa? Vandhella kritame... kaagadaalatho, current lightlatho ee gadhulloki manushulu dhigaaru.", 6,
  scene=SPLIT("torch light dark corridor", "కాగడాలు", "vintage electric bulb", "కరెంటు లైట్లు"),
  tag=["hatch", "hatch1931"])
# ================================================================ 7 THE VERDICT AND THE OPEN QUESTION
CUR.update(P=NOBODY, S=COURT, W=DRY, L=COLD, G=G_COOL)
B("ట్వెంటీ ట్వెంటీ జులై థర్టీన్. సుప్రీం కోర్టు తుది తీర్పు ఇచ్చింది.",
  "Twenty twenty July thirteen. Supreme Court thudhi theerpu ichchindhi.", 6, [
    S("a judgment file closing with a thud on a high bench in an empty wood-panelled courtroom", "the verdict",
      "a gavel-less Indian bench, brass name boards (unreadable), papers", "medium shot, 50 mm lens",
      avoid=AVOID + ", real faces, readable words"),
], tag="verdict2020", callout="13 జులై 2020", sub="తుది తీర్పు")
B("హైకోర్టు తీర్పును పక్కన పెట్టి... గుడి నిర్వహణలో రాజ కుటుంబం హక్కులను కోర్టు సమర్థించింది.",
  "High Court theerpunu pakkana petti... gudi nirvahanalo raaja kutumbam hakkulanu court samarthinchindhi.", 6, [
    S("the temple gopuram at sunrise with a royal umbrella procession entering the gate", "the royal role stays",
      "a ceremonial silk umbrella, drums, lamps", "wide shot, 35 mm lens",
      P="a temple procession of Kerala men in white mundu with drums, seen from behind", Sx=TEMPLE, L=GOLD,
      G=G_WARM),
    P("Padmanabhaswamy temple procession Arattu"),
], tag="verdict2020")
B("మరి బి గది సంగతి? ఆ నిర్ణయం... గుడి కమిటీలకే వదిలేసింది.",
  "Mari B gadhi sangathi? Aa nirnayam... gudi committeelake vadhilesindhi.", 6,
  scene=DOC("Sri Marthanda Varma vs. State of Kerala (2020)", SC_SRC, "LEFT TO THE COMMITTEES",
            ["(i) Shall consider whether Kallara B is to be opened for the purpose of inventorization.",
             "We deem it appropriate to leave this issue to the best judgement and discretion of the Committees."],
            "leave this issue to the best judgement and discretion of the Committees"),
  tag="b_committee")
B("బి గది లెక్కలు ఇంకా తయారు కాలేదని... కోర్టు రికార్డుల్లోనే ఉంది.",
  "B gadhi lekkalu inkaa thayaaru kaaledhani... Court recordullone undhi.", 6, [
    S("an empty inventory ledger page with a single heading and blank lines under a lamp", "the blank page",
      "a pen resting on the empty page, dust", "close-up, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_MYST,
      avoid=AVOID + ", readable words"),
], tag="b_noinventory")
B("ఈ రోజుకీ... ఆ రెండు పాముల ఇనుప తలుపు మూసే ఉంది.",
  "Ee rojukee... aa rendu paamula inupa thalupu moose undhi.", 6, [
    S("the cobra-carved vault door in silence with a single fresh flower on its step", "still closed",
      "a jasmine flower, dust undisturbed, a thin lamp flame", "slow push in, 50 mm lens", Sx=STEPS, L=LAMP,
      G=G_MYST, label="ఇంకా మూసే"),
    P("Padmanabhaswamy temple entrance"),
], tag="b_unopened")
B("ఎవరి కోసం ఈ సంపద? రాజులదా, ప్రభుత్వానిదా, ప్రజలదా? కోర్టుల్లో పదేళ్ళ పోరాటం నడిచింది.",
  "Evari kosam ee sampadha? Raajulaadhaa, prabhuthvaanidhaa, prajaladhaa? Courtullo padhella poraatam nadichindhi.", 6, [
    S("stacks of case files from many years piled high in a court record room, light through a high window",
      "a decade in court", "dust, red tape, file numbers (unreadable), a ladder", "wide low angle, 28 mm lens",
      Sx=COURT, L=COLD, G=G_COOL, avoid=AVOID + ", readable words"),
], tag="verdict2020")
B("మరి మనకు ఏం తెలుసు? ఏం తెలియదు? ఒకసారి చూద్దాం.",
  "Mari manaku em thelusu? Em theliyadhu? Okasaari chooddhaam.", 6, [
    S("the temple gopuram reflected in the still tank at blue hour", "taking stock",
      "a single lamp on the water steps, bats in the sky", "wide shot, 24 mm lens", Sx=TEMPLE, W=HUMID,
      L="blue hour with warm lamps", G=G_MYST),
    P("Padma Theertham Thiruvananthapuram"),
])
B("ఈ కథలో అసలు నిధి బంగారం మాత్రమే కాదు. ఆ ఇరవై లక్షల తాళపత్రాల్లో... ఆరు వందల ఏళ్ళ చరిత్ర ఉంది.",
  "Ee kathalo asalu nidhi bangaaram maathrame kaadhu. Aa iravai lakshala thaalapathraallo... aaru vandhala ella charithra undhi.", 6, [
    S("an archivist's gloved hands lifting one fragile palm leaf from a bundle under a soft lamp", "the real treasure",
      "incised letters (unreadable), dust motes, a magnifier", "macro shot, 100 mm lens", Sx=ARCHIVE, L=LAMP,
      G=G_WARM, avoid=AVOID + ", readable words"),
], tag="mathilakam")
B("తెలిసింది: తెరిచిన ఐదు గదుల్లో... శతాబ్దాల కానుకలతో అపారమైన సంపద ఉంది.",
  "Thelisindhi: therichina aidhu gadhullo... shathaabdhaala kaanukalatho apaaramaina sampadha undhi.", 6,
  scene=CHECK("తెలిసినవి", [("ఐదు గదులు తెరిచారు", True, 0.6), ("అపారమైన కానుకల సంపద", True, 1.8),
                           ("అంతా దేవుడిదే అని అఫిడవిట్", True, 3.0)]), tag=["fiveopen", "deity_owns"])
B("తెలియనిది: బి గదిలో ఏముందో. ఆ సంపద అసలు విలువ ఎంతో. గతంలో తెరిచారో లేదో.",
  "Theliyanidhi: B gadhilo emundho. Aa sampadha asalu viluva entho. Gathamlo therichaaro ledho.", 6,
  scene=CHECK("తెలియనివి", [("బి గదిలో ఏముంది?", False, 0.6), ("అధికారిక విలువ?", False, 1.8),
                           ("గతంలో తెరిచారా?", False, 3.0)]), tag=["b_noinventory", "novalue", "rai"])
B("నాగుపాముల శాపం నిజమా, లేక తరతరాల భయమా... అది మీరే నిర్ణయించుకోండి.",
  "Naagupaamula shaapam nijamaa, leka tharatharaala bhayamaa... adhi meere nirnayinchukondi.", 6, [
    S("a cobra's shadow on the vault door slowly fading as dawn light enters the passage", "belief or fear",
      "the carved cobras, the real shadow fading, dust in the light", "medium shot, 50 mm lens", Sx=STEPS,
      L="first grey dawn light", G=G_MYST),
], tag="badluck")
B("మీరైతే ఏం చేస్తారు? ఆ తలుపు తెరవాలా, మూసే ఉంచాలా? కామెంట్‌లో చెప్పండి.",
  "Meeraithe em chesthaaru? Aa thalupu theravaalaa, moose unchaalaa? Commentlo cheppandi.", 6, [
    S("the cobra-carved vault door split by light: one half glowing gold, one half in deep shadow", "your choice",
      "the carved cobras, dust in the split light", "frontal medium shot, 50 mm lens", Sx=STEPS, L=TORCH, G=G_MYST),
])
B("కానీ ఒక్కటి మాత్రం నిజం. ఒక రాజు తన రాజ్యాన్నే దేవుడికి ఇచ్చేశాడు.",
  "Kaani okkati maathram nijam. Oka raaju thana raajyaanne dhevudiki ichcheshaadu.", 6, [
    S(f"{KING} seen from behind walking away down the lamp-lit corridor, his sword left at the sanctum", "the true legacy",
      "lamps on both sides, a long shadow", "wide from behind, 35 mm lens", P=KING, Sx=CORRIDOR, L=LAMP, G=G_GOLD),
], tag="danam")
B("ఆ తర్వాత వందల ఏళ్ళు... ఆ సంపదను ఎవరూ పూర్తిగా ఖాళీ చేయలేదు.",
  "Aa tharvaatha vandhala ellu... aa sampadhanu evaroo poorthigaa khaalee cheyaledhu.", 6, [
    S("the vault seen from above as lamps are placed around the sealed doors, gold glinting in the opened ones",
      "the treasure still there", "lamps in a ring, coins, quiet", "top-down shot, 24 mm lens", Sx=VAULT, L=LAMP),
], tag="deity_owns")
B("ఆ తలుపు ఎప్పుడైనా తెరుచుకుంటే... ఈ కథకు చివరి అధ్యాయం రాస్తాం.",
  "Aa thalupu eppudainaa therachukunte... ee kathaku chivari adhyaayam raasthaam.", 6, [
    S("the cobra-carved iron door with gold light leaking from its edges as the camera slowly pulls away",
      "the final image", "the carved cobras, dust in the gold glow, darkness around", "slow pull back, 35 mm lens",
      label="తెరుచుకుంటుందా?", hero=True, v=(
          "a thin line of gold light glows around the edges of the cobra-carved vault door.",
          "the glow brightens slowly; dust drifts in the beams; the carved cobras seem to watch.",
          "the camera pulls back up the dark steps until the door is a small glowing shape below.",
          "slow pull back and rise up the stairs",
          "realistic light and dust; the door never opens; no people",
          "a deep drone, a single temple bell, silence")),
])
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham dhaachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("the temple gopuram at night under stars with lamps along every tier", "the end",
      "lamps reflected in the tank, a quiet street", "wide shot, 24 mm lens", Sx=TEMPLE, W="clear night",
      L="warm lamps under a starry sky", G=G_WARM),
    P("Padmanabhaswamy temple night lamps"),
])

# ================================================================ PROOF TABLE
SC = "https://api.sci.gov.in/supremecourt/2011/10179/10179_2011_32_1501_22898_Judgement_13-Jul-2020.pdf"
IIMA = ("https://iima.ac.in/sites/default/files/2023-06/Gods%20Gold%20and%20Cultural%20Policy%20IGPC%20Conference"
        "%20-%20Chakrabarti%20and%20Venkatraman.pdf")
HATCH = "https://archive.org/details/dli.csl.7010"
INCRED = "https://www.incredibleindia.gov.in/en/kerala/thiruvananthapuram/sree-padmanabhaswamy-temple"
KTOUR = "https://www.keralatourism.org/destination/padmanabha-swamy-temple-thiruvananthapuram/13/"
HINDU1 = "https://www.thehindu.com/news/national/tales-that-the-fabulous-collection-in-the-vaults-tell/article2233694.ece"
HINDU2 = ("https://www.thehindu.com/news/cities/Thiruvananthapuram/fivetier-security-system-for-padmanabhaswamy-"
          "temple/article2496807.ece")
DH = ("https://www.deccanherald.com/india/kerala/mystery-over-treasure-trove-of-padmanabhaswamy-temples-b-vault-"
      "resurfaces-3672666")
TRIB = ("https://www.tribuneindia.com/news/nation/sc-upholds-shebait-rights-of-travancore-royal-family-in-"
        "administration-of-sree-padmanabhaswamy-temple-112338")
TNM = "https://www.thenewsminute.com/kerala/sree-padmanabha-swamy-temple-and-myths-unopened-vault-b-48325"
TNM2 = ("https://www.thenewsminute.com/article/sc-upholds-travancore-royal-familys-admin-rights-over-sree-"
        "padmanabhaswamy-temple-128515")
BS = ("https://www.business-standard.com/article/economy-policy/kerala-temple-treasure-worth-rs-90-000-cr-"
      "111070300103_1.html")
AJ = "https://www.aljazeera.com/news/2011/7/4/royal-treasure-discovered-in-indian-temple"
GULF = "https://www.gulf-times.com/story/92179/lawyer-who-got-vaults-of-temple-opened-dead"
OUTLOOK = "https://www.outlookindia.com/society/the-worth-of-eternal-repose-news-277576"
INDIATV = "https://www.indiatvnews.com/news/india/opening-temple-vault-could-invite-deity-039-s-wrath-sc-told-9154.html"


def C(claim, tags, status, sources, quote):
    bs = sorted({i for t in tags for i in TAGS[t]})
    return {"claim": claim, "beats": bs, "status": status, "sources": sources, "quote": quote}


claims = [
    C("The temple has six vaults (Kallaras), listed in the 2007 suit as Kallaras 1-6 and later labelled A-F; five "
      "were opened in 2011 and Vault B was left out.", ["bdoor", "fiveopen"], "fact", [SC, HINDU2, OUTLOOK],
      "restraining the defendants ... from opening the six Kallara (cellars) inside the nalambalam"),
    C("The Supreme Court's orders of 27.11.2014 and 04.07.2017 recorded that Kallara B was not opened; it remains "
      "unopened.", ["b_unopened"], "fact", [SC, HINDU2, TRIB],
      "The interim orders dated 27.11.2014 and 04.07.2017 passed by this Court had recorded that Kallara B was not "
      "opened"),
    C("In its 13 July 2020 judgment the Supreme Court left the decision on opening Kallara B to the temple "
      "committees.", ["b_committee"], "fact", [SC, TRIB, TNM2],
      "We deem it appropriate to leave this issue to the best judgement and discretion of the Committees."),
    C("An inventory of Kallara B has not been prepared; it was to be prepared only after an express direction of "
      "the court.", ["b_noinventory"], "fact", [SC, HINDU2],
      "However, an inventory of the Kallara B is yet to be prepared, which shall be prepared only after express "
      "direction of this Court."),
    C("Opening Vault B is believed to bring bad fortune (a belief, not a fact).", ["badluck"], "legend",
      [INCRED, TRIB, TNM],
      "Vault B remains closed as people believe that opening it brings bad fortune to the temple and the people "
      "involved."),
    C("Thiruvananthapuram means 'the land of Sree Anantha Padmanabhaswamy'; the deity reclines on the serpent "
      "Anantha.", ["name"], "fact", [SC, KTOUR, INCRED],
      "The word Thiruvananthapuram literally means “The land of Sree Anantha Padmanabhaswamy”."),
    C("Legend: the sage Vilwamangalam was teased by a child who was Vishnu; the child vanished to Anantankad, and a "
      "falling tree there showed the Lord on his serpent.", ["child"], "legend", [HATCH, INCRED, SC],
      "There before him lay God Vishnu on his thousand-headed serpent"),
    C("The temple is one of the 108 Divya Desams and is sung by the 9th-century poet-saint Nammazhwar.",
      ["ancient"], "fact", [IIMA, SC, KTOUR],
      "The deity and the city have also been referenced in the 9th century CE by the Tamil poet-saint Nammazhwar."),
    C("The reclining idol is about 18 feet long, made in 1739 of katu sharkara yogam filled with 12,008 "
      "salagramas from the Gandaki river in Nepal.", ["idol"], "fact", [IIMA, SC, KTOUR, INCRED],
      "it was only in 1739 CE that the wooden idol of the deity was replaced with an 18-foot idol – made of 12,008 "
      "Shalagramas (... found in the Gandaki River in Nepal)"),
    C("The idol is seen through three doors: head, stomach/navel and feet.", ["doors"], "fact", [IIMA, INCRED, KTOUR],
      "three doors through which the devotees can view (darshan) the different parts of the deity, namely - the "
      "head, the stomach, and the feet"),
    C("A fire destroyed the temple in 1686.", ["fire"], "fact", [IIMA, HINDU1],
      "However, in 1686 CE, the temple seemed to have been destroyed in a fire."),
    C("Marthanda Varma (ruled 1729-1758) rebuilt the temple; his kingdom stretched from Kanyakumari to the limits "
      "of Cochin (Paravoor).", ["renovate"], "fact", [SC, HINDU1, KTOUR],
      "Marthandavarma ruled Travancore from 1729 to 1758 ... it is he who reconstructed the Temple which was in bad "
      "shape after a major fire"),
    C("In January 1750 Marthanda Varma dedicated his whole kingdom to Sri Padmanabha (Thrippadidanam); he and his "
      "successors ruled as Padmanabha Dasas, servants of the deity. (That the wars' toll troubled him is the royal "
      "family's account, told as 'they say'.)", ["danam"], "fact", [SC, IIMA, HINDU1, KTOUR],
      "In January 1750, he formally and solemnly dedicated the State to Sri Padmanabha, the tutelary deity of his "
      "family; and he and his successors have ever since ruled as 'Dasas', or servants of that deity."),
    C("The temple's history is recorded in the Mathilakam palm-leaf records since the 14th century, over two "
      "million scrolls; the vault treasures are offerings accumulated over centuries.", ["mathilakam"], "fact",
      [IIMA, SC, HINDU1],
      "Since the 14th century CE, the temple history and the history of the region of Travancore have been recorded "
      "in over two million palm leaf scrolls referred to as Mathilakam"),
    C("Emily Hatch (1933): offering chests were lowered into the vaults; about 25 years earlier, when the State "
      "needed money, men with torches went in.", ["hatch"], "fact", [HATCH, IIMA],
      "When the chests were filled they were lowered into the vaults for safe keeping. About twenty-five years ago, "
      "when the State needed additional money, it was thought expedient to open these chests"),
    C("Hatch's story: the men found the vaults infested with cobras, fled, and said the gods had placed them to "
      "guard the wealth (told as their story).", ["hatch_cobras"], "legend", [HATCH, IIMA],
      "They said the gods had placed the cobras there to guard their wealth and that the State must not take it."),
    C("Hatch: about a year or two before 1933 (c. 1931) the vaults were opened again with electric lights and fans, "
      "and some treasure was taken out.", ["hatch1931"], "fact", [HATCH, IIMA],
      "The treasure was left undisturbed until a year or two ago when the vaults were again opened. This time "
      "elaborate arrangements were made with electric lights and a system of fans"),
    C("Under the 1949 Covenant the temple stayed vested in trust in the Ruler of Travancore, while other temples "
      "went to the Devaswom boards.", ["covenant"], "fact", [SC, TNM2, BS],
      "The administration of Sri Padmanabhaswamy Temple ... now vested in trust in the Ruler of the covenanting "
      "State of Travancore"),
    C("The last Ruler, Sree Chithira Thirunal Balarama Varma, died in July 1991; his younger brother Uthradam "
      "Thirunal Marthanda Varma then ran the temple.", ["ruler1991"], "fact", [SC, TNM2, OUTLOOK],
      "Sree Chithira Thirunal Balarama Varma ... died on 19.07.1991. His younger brother Uthradam Thirunal "
      "Marthanda Varma"),
    C("T.P. Sundara Rajan, a former IPS officer turned advocate who lived beside the temple, filed Writ Petition "
      "36487 of 2009 and was a member of the inventory panel.", ["petition"], "fact", [SC, IIMA, OUTLOOK, GULF],
      "Writ Petition (C) No.36487 of 2009 was filed by one T.P. Sundara Rajan, a practising Advocate"),
    C("On 31 Jan 2011 the Kerala High Court directed the State to take over, open all Kallaras, make an inventory "
      "and create a museum.", ["hc2011"], "fact", [SC, TRIB, IIMA],
      "There will be direction to the authority constituted by the Government to open all Kallaras, make inventory "
      "of the entire articles and create a Museum"),
    C("The Supreme Court (2 May 2011) ordered a detailed inventory before observers incl. two retired High Court "
      "judges and an Archaeology officer, with video and photographs; it began on 27 June 2011.", ["sc_inventory"],
      "fact", [SC, BS, OUTLOOK],
      "There shall be a detailed inventory of the articles/valuables/ornaments in Kallaras described as (a) to (f)"),
    C("Kallaras A and B were reportedly not opened for more than a century (as recorded in the 2011 order).",
      ["ab_century"], "fact", [SC, GULF],
      "As far as Kallaras (a) and (b), which is reportedly not opened for more than a century"),
    C("Vault A held gold coins, precious stones, stone-studded crowns, idols and ornaments, incl. Vijayanagara and "
      "European coins.", ["vaultA"], "fact", [IIMA, INCRED, SC, HINDU2, BS, AJ],
      "Reports state that Vault A supposedly contains antique gold coins of historical and cultural value, precious "
      "stones, and several other valuables."),
    C("The royal family's affidavit: everything in the Kallaras belongs to the deity, and the family has no claim.",
      ["deity_owns"], "fact", [SC, BS],
      "All articles, ornaments, valuables, precious stones, antiques without exception found in the Kallaras belong "
      "to the Presiding Deity of Shree Padmanabhaswamy Temple"),
    C("The temple complex covers about seven acres inside the Fort area, with eight entrances.", ["complex"], "fact",
      [SC, IIMA, HINDU2],
      "Sree Padmanabhaswamy Temple situated inside the Fort Area with eight entrances spread over a sprawling 7.04 "
      "acres of land"),
    C("Second legend: a Pulaya woman found a divine child; a five-headed cobra shaded him; the ruler built the "
      "temple on that spot (a legend recorded by Hatch, 1933).", ["pulaya"], "legend", [HATCH, SC],
      "As soon as she left, a five- headed cobra put the child in a hole in the tree and spread his hood to provide "
      "shelter from the sun."),
    C("The temple is said to be referred to in the 5th-century Tamil epic Silappathikaram.", ["silap"], "legend",
      [IIMA, TNM],
      "The temple has been referenced in the 5th century CE in one of Tamil's legendary epics, Silappathikaram."),
    C("After 1750 the kingdom was called Pandaravaka (belonging to the deity) and state salaries 'Padmanabhante "
      "Panam', money given by the deity.", ["pandaravaka"], "fact", [IIMA, SC],
      "After 1750 CE, the kingdom was referred to as Pandaravaka (belonging to the Devaswom), and the state employee "
      "salary was referred to as Padmanabhante Panam – money given by the deity."),
    C("The High Court's reasoning: the family's rights ended with the death of the last Ruler in 1991.",
      ["hc_reason"], "fact", [SC, TNM2, TRIB],
      "after the death of the last Ruler on 20.7.1991"),
    C("The Supreme Court stayed the High Court's takeover direction and ordered an inventory instead (2 May 2011).",
      ["sc_stay"], "fact", [SC, TRIB],
      "Interim stay of direction (i) of the 2 impugned judgment which directs taking over the assets and management "
      "of Sree Padmanabhaswamy Temple"),
    C("Vaults C to F hold articles used for regular rituals and festivals and the deity's ornaments, and are opened "
      "periodically.", ["cdef"], "fact", [SC, INCRED, IIMA],
      "In regard to the articles in Kallaras (c) and (d) used for regular rituals and the ornaments etc. in Kallaras "
      "(e) and (f) said to be in the custody of Periya Nambi and Thekkedom Nambi"),
    C("A five-tier security system with over fifty cameras, metal detectors and scanners was put in place.",
      ["fivetier"], "fact", [IIMA, HINDU2],
      "the temple security includes a five-tier security blanket with over fifty cameras, roadblocks, metal "
      "detectors, baggage scanners"),
    C("The inventory and the expert evaluation of the vaults went on for years after 2011.", ["longcount"],
      "fact", [SC, IIMA, HINDU2],
      "The Expert Committee has also substantially completed its task."),
    C("The 1949 Covenant also provided Rs 5 lakh a year towards the temple's expenditure.", ["covenant5"], "fact",
      [SC, OUTLOOK],
      "the sum of five lakhs of Rupees contributed from year to year towards the expenditure in the Sree "
      "Padamanabhaswamy Temple"),
    C("In 1971 the 26th Amendment abolished the privy purses and privileges of the former rulers.", ["privy"],
      "fact", [IIMA, SC, GULF],
      "in 1971 the Constitution's Twenty-Sixth Amendment Act abolished the privy purses, privileges, and other "
      "special rights of the erstwhile rulers of the Indian States"),
    C("In 2014, on the amicus curiae Gopal Subramanium's suggestions, the Supreme Court set up an administrative "
      "committee and ordered a special audit by former CAG Vinod Rai.", ["audit2014"], "fact", [SC, TNM],
      "An Administrative Committee came to be constituted as reflected in the Order dated 24.04.2014. The Order also "
      "directed special audit of the Temple to be conducted."),
    C("Media estimates ranged from Rs 90,000 crore to Rs 1 lakh crore and more ($22 billion to $1 trillion); these "
      "are estimates, not an official valuation.", ["estimate"], "disputed", [IIMA, BS, DH, TRIB],
      "estimated at anywhere between 22 billion to one trillion dollars (and counting)"),
    C("No official valuation was made: the inventory's object was to ascertain what is available, not disposal or "
      "sale.", ["novalue"], "fact", [SC, IIMA],
      "As the primary object of the inventory is to ascertain what is available and not disposal or sale, there is "
      "no need to have a valuation."),
    C("Security was raised: commandos posted at the gates, round-the-clock guard.", ["security"], "fact",
      [SC, HINDU2],
      "The temple will be guarded round-the-clock. Commandos have been posted to guard the gates."),
    C("An Expert Committee led by the Director General of the National Museum was set up and asked whether it was "
      "necessary to open Kallara B.", ["experts"], "fact", [SC, HINDU2],
      "(f) Examine and give an opinion whether it is necessary to open Kallara 'B' at this stage."),
    C("Kallara B adjoins Kallara A, beside the Narasimha shrine near the sanctum.", ["bplace"], "fact", [SC, DH],
      "by the side of Narasimha Murthy is Kallara 'A' adjoined by Kallara 'B'"),
    C("The lever of Vault B was jammed; the iron door did not yield to any key.", ["jammed"], "fact",
      [IIMA, OUTLOOK],
      "Since the lever of Vault B was jammed, rumors of certain religious beliefs emerged, and hence the opening of "
      "Vault B was kept in abeyance"),
    C("The royal family's affidavit said the serpent sign at B's entrance shows it is not auspicious to open; it "
      "asked for a deva prashnam; devotees believe opening it invites the Lord's wrath.", ["serpent_sign"],
      "legend", [INCRED, INDIATV, TRIB, DH],
      "the sign of the ‘serpent' visible at the entrance indicates that it is not auspicious to open it"),
    C("Petitioner Sundararajan, 70, died in July 2011 after a fever; many believed it was divine wrath, his family "
      "said it was illness.", ["sundar_death"], "legend", [INCRED, GULF, TNM],
      "The untimely death of the petitioner and the death of another observer’s mother strengthened the belief in "
      "the myth."),
    C("Stories say a swarm of cobras would come out if B is opened, and that Narasimha guards it (beliefs).",
      ["cobra_story"], "legend", [INCRED, OUTLOOK],
      "The myth that circles Vault B is that Narsimha is the protector of this vault. ... Many say a few were able "
      "to open the door but a swarm of cobras came scurrying out."),
    C("Some believe Vault B holds a reserve the Travancore rulers kept for a financial crisis (a belief).",
      ["reserve"], "legend", [DH],
      "The vault is believed to have priceless treasures kept as reserve by the erstwhile rulers of Travancore as "
      "reserve that could be taken only in case of acute financial crisis"),
    C("Former CAG Vinod Rai's audit (2014 status report) said the vaults had been opened in 1990 and 2002 (at least "
      "seven times per press reports); never proved, the royal family opposes opening B.", ["rai"], "disputed",
      [IIMA, DH, TRIB, TNM],
      "It also stated that the vaults had been opened twice in the past, once in 1990 and five times in 2002"),
    C("On 13 July 2020 the Supreme Court upheld the Travancore royal family's shebait rights in running the temple.",
      ["verdict2020"], "fact", [SC, TRIB, TNM2],
      "The Supreme Court on Monday upheld the Shebait rights of the Travancore royal family in the administration of "
      "Shree Padmanabhaswamy Temple in Kerala."),
]

board = {
    "topic": "Padmanabhaswamy Temple vaults: the 2011 treasure inventory and unopened Vault B",
    "category": "temple",
    "angle": "an iron-bound cobra door under a Kerala temple that a Supreme Court-ordered team did not open, after "
             "five other vaults gave up a treasure the media priced at a lakh crore rupees and more: the Lord on "
             "the serpent (legend as legend), the 12,008-salagrama idol, the king who gave his kingdom to the god "
             "in 1750, Hatch's 1933 account of cobras and electric-lit vaults, one man's petition, what Vault A "
             "held, the serpent sign, the disputed audit claim that B had been opened, and the 2020 verdict",
    "title": "ఈ తలుపు ఎందుకు తెరవరు?! | Padmanabhaswamy Temple's Vault B",
    "thumbnail_text": "పాముల తలుపు|ఎందుకు తెరవరు?!",
    "thumbnail_visual": "a massive ancient iron-bound vault door deep under a Kerala temple with two huge carved cobras "
                        "rearing across it; one clear mystery detail: blazing gold light pouring out through the "
                        "crack under the sealed door onto heaps of gold coins on the granite steps; torchlight, "
                        "saturated gold and deep teal shadows, eerie and forbidden",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "₹1 లక్ష కోట్లు|ఇంకా ఉందా?!",
         "visual": "an underground temple vault overflowing with gold coins, gem-studded crowns and gold idols in "
                   "torchlight, one dark sealed door at the back with a cobra carving"},
        {"text": "తెరిచారు|పాములు?!",
         "visual": "men with flaming torches in a dark stone vault recoiling as dozens of hooded cobras rise between "
                   "old treasure chests, gold glinting under the snakes"},
    ],
    "description": [
        "తిరువనంతపురం శ్రీ పద్మనాభస్వామి ఆలయం కింద ఆరు నేలమాళిగలు. ట్వెంటీ ఎలెవెన్‌లో సుప్రీం కోర్టు ఆదేశంతో "
        "ఐదు తెరిచారు, బంగారు నాణేలు, కిరీటాలు, రత్నాలు బయటపడ్డాయి. కానీ రెండు నాగుపాముల చిహ్నం ఉన్న బి గది "
        "మాత్రం ఈ రోజుకీ మూసే ఉంది. ఎందుకు?",
        "పన్నెండు వేల ఎనిమిది సాలగ్రామాల విగ్రహం, రాజ్యాన్నే దేవుడికి ఇచ్చిన మార్తాండ వర్మ, నైన్టీన్ థర్టీ త్రీ "
        "పుస్తకంలోని నాగుపాముల కథ, ఒక్క మనిషి వేసిన కేసు, ఆడిట్ రిపోర్టు ట్విస్ట్, ట్వెంటీ ట్వెంటీ తీర్పు... "
        "అన్నీ కోర్టు రికార్డులు, పుస్తకాల ఆధారాలతో. అంచనాలను అంచనాలుగా, నమ్మకాలను నమ్మకాలుగా చెప్పాం.",
        "The Sree Padmanabhaswamy Temple in Thiruvananthapuram has six vaults. In 2011 a Supreme Court-ordered "
        "inventory opened five and found gold coins, gem-set crowns and idols that the media estimated at Rs 1 lakh "
        "crore or more (no official valuation exists). Vault B, with a serpent sign on its door, was never "
        "inventoried, and in 2020 the Supreme Court left the decision to the temple committees. Strongest sources: "
        "Supreme Court of India, Sri Marthanda Varma vs. State of Kerala (13 July 2020); Chakrabarti & Venkatraman, "
        "God's Wealth, Monetized Gold, and Cultural Policy (IIM Ahmedabad); E. G. Hatch, Travancore (1933); "
        "Incredible India (Ministry of Tourism); The Hindu (2011).",
    ],
    "tags": ["Padmanabhaswamy temple", "Vault B", "Padmanabhaswamy temple treasure", "Kerala temple mystery",
             "Thiruvananthapuram", "Marthanda Varma", "Travancore", "temple treasure Telugu", "Vault B mystery Telugu",
             "Anantha Padmanabha", "Indian temple mysteries", "Telugu documentary", "Telugu facts",
             "richest temple India", "Supreme Court Padmanabhaswamy"],
    "chapters": ["పాముల తలుపు", "శేషశయనుడు", "రాజ్యాన్నే ఇచ్చిన రాజు", "చీకట్లో నాగుపాములు", "ఒక్క మనిషి కేసు",
                 "ఐదు గదుల్లో ఏం దొరికింది?", "తెరవని తలుపు"],
    "sources": [
        {"title": "Supreme Court of India: Sri Marthanda Varma vs. State of Kerala, judgment of 13 July 2020",
         "url": SC},
        {"title": "Chakrabarti & Venkatraman, God's Wealth, Monetized Gold, and Cultural Policy (IIM Ahmedabad)",
         "url": IIMA},
        {"title": "E. G. Hatch, Travancore: a guide book for the visitor (1933) - archive.org", "url": HATCH},
        {"title": "Incredible India (Ministry of Tourism): Sree Padmanabhaswamy Temple", "url": INCRED},
        {"title": "Kerala Tourism (Govt. of Kerala): Sree Padmanabhaswamy Temple", "url": KTOUR},
        {"title": "The Hindu: Tales that the fabulous collection in the vaults tell", "url": HINDU1},
        {"title": "The Hindu: Five-tier security system for Padmanabhaswamy temple", "url": HINDU2},
        {"title": "Deccan Herald: Mystery over the B-vault resurfaces", "url": DH},
        {"title": "The Tribune: SC upholds Shebait rights of Travancore royal family", "url": TRIB},
    ],
    "comment": "బి గదిని తెరవాలా, మూసే ఉంచాలా? మీ అభిప్రాయం ఏంటి?",
    "characters": {
        "king": "a Travancore king of the 1740s-1750s (a role, not a portrait): a man in his 40s from Kerala, lean and "
                "strong, wheat-brown skin, a neat black moustache, a tuft of hair tied on the side of the head, a "
                "white mundu with a broad gold border, a red-and-gold silk shoulder cloth, gold armlets, a pearl "
                "necklace, sandal-paste marks on the forehead, barefoot",
        "priest": "an elderly Kerala temple priest in his 70s: bare-chested, white mundu, sacred thread, three "
                  "sandal-paste lines on the forehead and arms, short grey hair and grey stubble, calm deep eyes, a "
                  "small brass lamp in his hand",
    },
    "clip_board": "padmanabhaswamy",
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

# shorts: the cobras of 1933, the king who gave away his kingdom, the treasure count, the audit twist
hc, dn, va, ra = TAGS["hatch"][0], TAGS["danam"][0], TAGS["vaultA"][1], TAGS["serpent_sign"][0]
board["shorts"] = [
    {"from": hc, "to": hc + 7, "title": "నిధి గదిలో నాగుపాములు! | The cobras in the temple vault (1933)"},
    {"from": dn, "to": dn + 5, "title": "రాజ్యాన్నే దేవుడికి ఇచ్చిన రాజు! | The king who gave his kingdom to God"},
    {"from": va - 1, "to": va + 6, "title": "ఆ గదుల్లో ఏం దొరికింది? | What was inside the five vaults"},
    {"from": ra, "to": ra + 6, "title": "ఆ తలుపు ఎందుకు తెరవరు? | Why Vault B stays shut"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / "padmanabhaswamy.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
