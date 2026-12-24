"""Builds boards/queue/ramappa.json: Ramappa (Kakatiya Rudreshwara) Temple, the floating bricks. REMAKE (owner 2026-12-25).

The first Ramappa video stayed private; the owner said yes to "take Lepakshi and Ramappa off hold and remake them with
the new voice". This builder writes the script again to today's rules:
    python3.13 research/build_ramappa_board.py [queue_order]      # writes boards/queue/ramappa.json
It already inserts the mid-video request (ytauto.cta) in the place of two beats, so running
`python3.13 -m ytauto.cta boards/queue/ramappa.json` afterwards changes nothing.

THE 10 MADE AI CLIPS ARE REUSED (CLAUDE.md, REMAKES). A clip's id = its beat number + its prompt, so the 10 clip shots
are loaded unchanged from research/audits/ramappa_clip_shots.json (copied from the old board) and put back in the SAME
beat numbers 0, 4, 29, 40, 42, 76, 91, 95, 101, 109 as shot 0; `characters` stays empty. Only the on-screen label of
beat 109 changed ("BHOOKAMPAM" in Latin letters -> "EARTHQUAKE" + label_te; the label is not part of the clip prompt).
`python3.13 -m ytauto.clip_status report` must show 10/10.

PROOF, every source opened in the writing session (2026-12-25) and its text kept for the quote check:
- ASI / Government of India, "Rudreshwara (Ramappa) Temple, Palampet, India: Nomination Dossier" (archive.org full
  text): the floating bricks (density 0.85-0.90 g/cc, strength over 30 kg/cm2 against ~20, 14" x 6" x 4", almost 3 kg,
  the hollow spire, the presumed recipe: tank-bed clay, gum karaya, jute, rice husk, resins burnt away leaving closed
  holes "like the pumice"); the sand-box (pit 2-3 m, dry-stone walls, ~6 m of sand, floor slabs laid with no mortar,
  foundations not on hard strata); iron dowels; the floor beams heaved 10-20 cm "and yet, the entire structure is
  intact"; the 201-line pillar inscription of Recharla Rudra, Saka 1135 (1213 AD), the tank, the town Akunuru, the
  two villages, Katesvara and Kamesvara; "remembered by the name of its sculptor"; the madanikas (Nagini, huntress,
  Jayassi pose "as described by Jaya senapati"), Yazdani's caryatid line, the "Nartaki in high heels" caption; dolerite
  "mirror like polish"; the Nandi (veins, looks at the on-looker from every angle, its mandapa roof fallen); Ganapatideva
  unites the Telugu region; Telangana falls to the Delhi Sultanate in 1323.
- V. Raghavan (ed.), Nrttaratnavali of Jaya Senapati (University of Madras; archive.org): Jaya, commander of King
  Ganapati's elephant forces, wrote it in AD 1253-4; and his verdict that the idea that the Palampet dance sculptures
  illustrate Jaya's text "lacks foundation" (the twist of chapter 3).
- Hyderabad Archaeological Series 3, Inscriptions at Palampet and Uparpalli (1919; archive.org): Yazdani's ink
  estampages of December 1916 and L. D. Barnett.
- PIB (25 July 2021): 1213, Recharla Rudra, Ganapati Deva, the sculptor who worked 40 years, the 44th session, the only
  nomination for 2019, 21 members with China in the chair, online meetings after COVID, the 6-foot star platform,
  "one such traveler" and the "brightest star" line. Incredible India (Ministry of Tourism): floating bricks "help
  alleviate the load", ~40 years, Ramappa Cheruvu, and the Marco Polo legend (and that its namesake is "its sculptor
  Recherla Rudra": a mix-up shown as such). Live History India: Yazdani as the author of "the brightest star" line,
  the Perini revival, the lake still irrigating fields, the plunder in the Sultanate wars. Telangana Today (2 reports):
  Prof. M. Panduranga Rao's 1984 ASI project, the 500-page report of 1987, 0.85-0.9 vs 2.2 g/cc, the Kakatiya Heritage
  Trust of 2009, the tentative list of 2014, the ICOMOS visit of 25-26 Sept 2019, the "nail-biting" online session, the
  39th site, the thread through the pillar holes, the Godavari seismic belt. Drishti IAS: the sand-lime, jaggery and
  karakkaya fill, vibrations "lose their strength while passing through the sand". BBC: the older temple on the site,
  the dance revival. Haig, Historic Landmarks of the Deccan (Wikisource): Prataparudra sent prisoner to Delhi.
  indian-heritage.org: Nataraja Ramakrishna revived Perini.
- NOT used any more: ThePrint and Deccan Herald (they refuse programs, so no quote can be checked), the 17th/18th
  century earthquake story and the Paris demonstration (ThePrint only), Norway's objection (ThePrint only), the
  acacia/chaff/myrobalan recipe (replaced by the dossier's own wording).
No real person's likeness: the general, the sculptor, the engineers are roles, never a portrait; no living politician.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ytauto import cta  # noqa: E402

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 12
CLIPS = json.loads((ROOT / "research" / "audits" / "ramappa_clip_shots.json").read_text(encoding="utf-8"))
CLIP_BEATS = sorted(int(k) for k in CLIPS)

# ---------------------------------------------------------------- shared look
TEMPLE = ("Ramappa (Rudreshwara) Temple, Palampet, Telangana: a 13th-century Kakatiya temple of pink-red sandstone on a "
          "tall star-shaped plinth, a stepped pyramidal brick tower over the sanctum, black dolerite bracket figures "
          "under sloping stone eaves, green lawns and trees around it")
HALL = ("inside the Ramappa temple hall: glossy black dolerite pillars carved with rows of dancers, a carved stone "
        "ceiling, a worn stone floor, light coming in from the open porches")
EAVE = ("the outer porch of the Ramappa temple: black polished dolerite bracket figures of dancing women under the "
        "sloping stone eave, pink sandstone walls")
PIT = ("an open 13th-century foundation pit in red earth beside the Ramappa temple site, its walls of rough dry stone, "
       "the pit being filled with pale sand")
KILN = "a 13th-century village brick kiln of mud and stacked bricks beside a lake in the Deccan countryside"
LAKE = ("Ramappa lake in Telangana: a wide calm lake ringed by low wooded hills, an earthen bund, green paddy fields "
        "below it")
COURT = ("a 13th-century Kakatiya royal court at Orugallu (Warangal): carved stone pillars, silk canopies, brass oil "
         "lamps, a raised throne platform")
COLLEGE = ("a 1980s Indian engineering college laboratory: steel tables, a balance scale, soil samples in jars, a "
           "blackboard with sums, a ceiling fan")
OFFICE = ("a 1980s Indian government office: steel cupboards, files tied with red tape, a typewriter, a ceiling fan")
SCREEN = "a dark room lit by a laptop screen showing an online video meeting, many small video windows"
WORKSHOP = "a 13th-century sculptors' yard beside the temple: blocks of black dolerite and pink sandstone, chips on the ground"

ENGINEERS = ("four Indian civil engineering professors of the 1980s seen from behind or far away (roles, never "
             "portraits): half-sleeve shirts, trousers, one with a measuring tape, one with a notebook")
WORKERS = ("13th-century Telugu workers seen from behind or far away: lean men in knee-length off-white dhotis and "
           "cloth turbans, women in cotton sarees carrying baskets")
SCULPTOR = ("a 13th-century Telugu sculptor seen from behind or in shadow (a role, never a portrait): off-white dhoti, "
            "cloth turban, an iron chisel and a wooden mallet")
GENERAL = ("a 13th-century Kakatiya army general seen from behind or in silhouette (a role, never a portrait): "
           "red-and-gold turban, a sword at his side, a white angavastram")
KING = ("a 13th-century Kakatiya king seen from behind or in silhouette (a role, never a portrait): tall gold crown, "
        "pearl necklaces, silk dhoti")
SOLDIERS = "13th-century soldiers seen far away in dust: horsemen with spears and banners, no faces"
NOBODY = "no people visible"

CLEAR = "clear weather, deep blue sky, a few white clouds"
MONSOON = "monsoon clouds, soft rain, wet stone"
STILLAIR = "still air indoors, dust in the light"
DUSK = "dusk, the sky fading from orange to indigo"

SUN = "warm late-afternoon sunlight, crisp long shadows"
SHAFT = "a single shaft of daylight through the open porch, deep shadows, dust in the beam"
LAMP = "warm golden oil-lamp light only, deep shadows"
GOLD = "golden-hour light, long shadows, glowing rim light"
TUBE = "flat white tube-light glow mixed with daylight from a window"
FIRE = "orange firelight from the kiln, deep night shadows"

G_WARM = "warm ochre, rose sandstone and dolerite-black tones, gentle contrast"
G_MYST = "moody teal shadows with warm amber highlights, crushed blacks, mysterious documentary look"
G_ARCH = "slightly desaturated period tones, soft film grain"
G_CLEAN = "clean neutral documentary colour, natural contrast"

AVOID = ("tall painted modern gopuram, North Indian shikhara, marble, tiles, plastic, tourists' phones, English text, "
         "readable signs, a real person's face, gore")

CUR = dict(P=NOBODY, S=TEMPLE, W=CLEAR, L=SUN, G=G_WARM)   # chapter defaults, changed as the story moves


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, motion="zoom_in", label="",
      label_te="", cue=""):
    """One structured AI still."""
    s = {"still": {"subject": subject, "moment": moment, "people": P or CUR["P"], "setting": Sx or CUR["S"],
                   "weather": W or CUR["W"], "light": L or CUR["L"], "camera": camera, "grade": G or CUR["G"],
                   "details": details, "avoid": AVOID}, "motion": motion}
    if label:
        s["label"] = label
    if label_te:
        s["label_te"] = label_te
    if cue:
        s["cue"] = cue
    return s


def P(name, motion="zoom_in", cue=""):
    """A real Commons photo of THIS temple, named exactly (looked at first). No label (rule 5)."""
    s = {"search": "File:" + name, "pick": 1, "motion": motion}
    if cue:
        s["cue"] = cue
    return s


def F(query, photo, motion="zoom_in"):
    """Real free-licensed footage; `photo` (an exact Commons file) is its fallback."""
    return {"footage": query, "search": "File:" + photo, "pick": 1, "motion": motion}


def CLIP(i, label=None, label_te=None):
    s = json.loads(json.dumps(CLIPS[str(i)]))
    if label:                    # English on screen, the Telugu meaning small under it (not part of the clip prompt)
        s["label"] = label
    if label_te:
        s["label_te"] = label_te
    return s


beats = []
TAGS = {}


def B(te, ro, ch, shots=None, scene=None, reveal=False, tag=None, callout="", sub=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": "Ramappa temple", "visual_type": "ai_image",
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
    fact = {"title": title, "source": source, "headline": headline, "paragraphs": paragraphs, "highlight": [highlight]}
    fact.update(news)
    return {"type": "document", "fact": fact}


def CHECK(title, items):
    return {"type": "checklist", "checklist": {"title": title, "items": [
        {"text": t, "ok": ok, "at": a} for t, ok, a in items]}}


def MAP(pins, focus, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": lb, "at": at} for ll, lb, at in pins],
                                   "routes": [{"from": a, "to": b, "at": at, "color": "#F59E0B", "dashed": True}
                                              for a, b, at in routes], "focus": focus}}


def SPLIT(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": "File:" + lq, "pick": 1, "label": ll},
                                       "right": {"search": "File:" + rq, "pick": 1, "label": rl}}}


# ---------------------------------------------------------------- sources
DOS = "https://archive.org/details/kakatiya-rudreshwara-temple"
DOS_T = "ASI, Rudreshwara (Ramappa) Temple: Nomination Dossier"
NRT = "https://archive.org/details/nrttaratnavaliofjayasenapatiraghavanv.universityofmadras"
HAS = "https://archive.org/details/dli.csl.8681"
PIB = "https://pib.gov.in/PressReleasePage.aspx?PRID=1738864"
INC = "https://www.incredibleindia.gov.in/en/telangana/warangal/ramappa-temple"
LHI = "https://livehistoryindia.com/story/monuments/ramappa-temple-legacy-of-the-kakatiyas"
TT1 = "https://telanganatoday.com/floating-bricks-sandbox-technology-bag-unesco-tag-for-ramappa-temple"
TT2 = "https://telanganatoday.com/the-crusaders-behind-ramappa-temple-unesco-tag"
DRI = ("https://www.drishtiias.com/daily-updates/daily-news-analysis/india-s-39th-world-heritage-site-ramappa-temple/"
       "print_manually")
BBC = "https://www.bbc.com/news/world-asia-india-58255574"
HAIG = "https://en.wikisource.org/wiki/Historic_Landmarks_of_the_Deccan/Chapter_4"
IHO = "https://indian-heritage.org/snippets/dance/andhranatyam_perini.html"

TEMPLE_LL, LAKE_LL, FORT_LL = [79.9433, 18.2592], [79.9394, 18.2340], [79.6154, 17.9565]
HYD_LL, DELHI_LL = [78.4741, 17.3606], [77.2170, 28.6665]

# ---------------------------------------------------------------- photos (Commons, looked at on contact sheets)
PH = json.loads((ROOT / "research" / "audits" / "ramappa_photos.json").read_text(encoding="utf-8"))
globals().update(PH)        # TOWER, FRONT, NANDI, ... = exact Commons file names (see that file)

