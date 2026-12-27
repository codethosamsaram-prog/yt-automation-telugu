"""Builds boards/queue/one-call-60-lakh.json: the Nagarwala case, Delhi 1971 (the owner's pick of 27 Dec 2026).

Queued script (queue writer, 2026-12-27). The evening routine releases it as boards/<date>.json (keeps
"clip_board": "one-call-60-lakh"). The owner picked it in the topic mail ("pick_of" 2026-12-27:one-call-60-lakh).
    python3.13 research/build_one-call-60-lakh_board.py

ANGLE: one phone call, a voice "of the Prime Minister's office", and the chief cashier of SBI Parliament Street hands
Rs 60 lakh to a stranger in a taxi. Caught in eight hours, convicted in three days, the conviction set aside, the
investigating officer and the accused both dead within a year, and a commission that found "dark spots" it could not
explain. Told as a crime story with the record's own words; no praise of the crime, no invented conspiracy; where the
record disagrees (could he mimic a voice? whose money was it?) the video says so.

PROOF FIRST, every source opened in the writing session (2026-12-27):
- Lok Sabha Debates, Series 5, Vol 2, May-June 1971 (archive.org, dli.bengal.10689.16045, full text read): the
  Minister of State's statement of 26 May 1971 (times, staff car, taxi at Sardar Patel Marg, police at 2.30, arrest
  and recovery at 10.30, Rs 5,700, suspension) and the later debate (confession that he imitated the voice).
- Lok Sabha Debates 30 May 1972 (archive.org, eparlib.nic.in.1235, full text read): the Rule 193 discussion: the
  MPs' doubts (age 50, ex-army captain, defective voice, the 62 kg trunk), conviction on the 27th, the Sessions
  Judge's remand, Kashyap's car accident, the death on 2 March 1972 in G. B. Pant Hospital, the Finance Minister's
  reply ("unprecedented and something very fantastic", eight hours, the retrial).
- Mission R&AW, R. K. Yadav (archive.org, mission-raw, full text read): the call as Malhotra told it (Haksar,
  Bangladesh, the female voice, code words, Bible House, the Parsi Dharamshala, Defence Colony) and the denial by
  R&AW's R. N. Kao and K. Sankaran Nair (told as the author's account).
- The Competition Master (archive.org, dli.bengal.10689.13177, full text read): the Jaganmohan Reddy Commission's
  report (money removed for some secret use, no evidence it was the then Prime Minister's, "dark spots", Malhotra had
  handled similar transactions).
- Second sources (news, opened): Deccan Chronicle (arrest that night, four years, death of a heart attack), The
  Tribune (book review: the secretary's call, the fast trial, Kashyap's accident, the Reddy Commission), The Asian
  Age (book excerpt: code words, the Commission on the money and the mimicry), NewsGram (Parsi dharmshala, former army
  officer, the investigating officer's car accident in November 1971, the Commission's report).
- NOT reachable from this session: eparlib.nic.in / eparlib.sansad.in / rsdebate.nic.in (502/503/timeouts), ThePrint
  and Business Standard (403), India Today (blocked). Not cited.
Photos: Wikimedia's search API was rate-limited (429) for most of the session; photo shots name exact Commons files
found through api.wikimedia.org (see PH below). Never a photo of a real person; no AI likeness of a real person: every
person is a role seen from behind, in shadow or as hands.
"""
import json
import sys
from pathlib import Path

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
SLUG = "one-call-60-lakh"

# ---------------------------------------------------------------- shared look
BANK = ("inside a 1971 Indian government bank hall in New Delhi: high ceiling, slow ceiling fans, wooden counters with "
        "brass grilles, steel cupboards, ledgers, a black rotary telephone on a wooden desk")
VAULT = ("a 1971 Indian bank strong room: a heavy steel vault door, steel racks, bundles of old Indian hundred-rupee "
         "notes tied with string, a large dark steel trunk on the floor")
STREET = ("a wide 1971 New Delhi avenue: white colonial colonnades of Connaught Place style, neem trees, a few "
          "black-and-yellow Ambassador taxis, cycle rickshaws")
PARL = ("the round colonnaded sandstone Parliament House of New Delhi in 1971, long corridors of pale pillars, red "
        "sandstone base, lawns")
POLICE = ("a 1971 Delhi police station room: a wooden table, a big register book, a black telephone, a ceiling fan, a "
          "steel almirah, khaki caps on a peg")
DHARAM = ("an old Delhi travellers' rest house of 1971: a plain corridor of small rooms with wooden doors, a "
          "courtyard, a lamp, near the old city walls")
COURT = ("a 1971 Delhi magistrate's court room: a raised wooden bench, a ceiling fan, files tied with red tape, a "
         "dock with a wooden rail, a typewriter")
JAIL = ("a 1971 Indian jail corridor: whitewashed walls, iron bars, a single bulb, a steel plate and mug on the floor")
HOSP = ("a 1972 Delhi government hospital ward: iron beds with white sheets, a steel drip stand, green window "
        "shutters, a ceiling fan")
ROAD = ("a straight two-lane Indian highway at night in 1971: trees painted white at the base, open fields, a "
        "milestone, no lights")
ARCHIVE = ("a dusty government record room: tall steel shelves, bundles of old files tied with red cloth tape, "
           "yellowed pages, a desk lamp")

NOBODY = "no people visible"
CASHIER = ("an Indian bank officer in his 40s seen from behind or as hands only: white half-sleeve shirt, grey "
           "trousers, a wristwatch, oiled black hair; no face visible")
STRANGER = ("a tall man in his 50s seen only from behind or as a silhouette: an old grey safari suit, a slight limp, "
            "a walking stick; no face visible")
POLICEMEN = "Delhi policemen of 1971 in khaki uniforms and peaked caps, seen from behind, no clear faces"
MPS = ("Indian members of parliament of 1971 in white khadi kurtas, Nehru jackets and caps, seen from behind or far "
       "away, no clear faces")

CLEAR = "clear hot summer afternoon, hazy sky"
STILL = "still air indoors"
NIGHT = "clear warm night"
DUSK = "dusty summer evening haze"

SUN = "hard midday sunlight, crisp shadows"
TUBE = "flat greenish office light from old tube lights and a window, dust in the air"
LAMP = "one warm desk lamp, deep shadows"
NIGHTL = "sodium street light, deep blue shadows"
DRAMA = "harsh dramatic side light, high contrast"

G_DOC = "realistic 1970s documentary look, faded Kodachrome colours, fine film grain"
G_NOIR = "noir crime look, teal shadows and warm amber highlights, crushed blacks, fine film grain"

AVOID = ("the face of a real person, a recognisable face, smartphones, computers, modern cars, LED screens, modern "
         "buildings, plastic, English signboards, readable text, logos, watermark, cartoon look, gore, blood, guns")

CUR = dict(P=NOBODY, S=BANK, W=STILL, L=TUBE, G=G_DOC)


def S(subject, moment, details, camera, P=None, Sx=None, W=None, L=None, G=None, avoid=AVOID,
      motion="zoom_in", label="", te="", v=None, hero=False, frm="still", cue=""):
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
        s["clip_from"] = frm
        if hero:
            s["hero"] = True
    return s


def P(q, motion="zoom_in", cue=""):
    """A real archive photo shot (no label, rule 5)."""
    s = {"search": q, "pick": 1, "sources": ["wikimedia"], "motion": motion}
    if cue:
        s["cue"] = cue
    return s


def F(q, fallback, motion="zoom_in"):
    """Real free-licensed footage (Delhi b-roll, objects, weather), with a fallback photo."""
    return {"footage": q, "search": fallback, "sources": ["wikimedia"], "motion": motion}


beats = []
K = {}


def B(key, te, ro, ch, shots=None, scene=None, reveal=False, search=None):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": search or PH["parl"],
         "visual_type": "ai_image",
         "visual": (shots[0].get("still", {}).get("subject", shots[0].get("search", ""))[:120] if shots
                    else f"{scene['type']} graphic scene")}
    if reveal:
        b["reveal"] = True
    if shots:
        b["shots"] = shots
    if scene:
        b["scene"] = scene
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


# ---------------------------------------------------------------- sources
LS71 = "https://archive.org/details/dli.bengal.10689.16045"      # Lok Sabha Debates, May-June 1971
LS72 = "https://archive.org/details/eparlib.nic.in.1235"         # Lok Sabha Debates, 30 May 1972
RAW = "https://archive.org/details/mission-raw"                  # R. K. Yadav, Mission R&AW
CM = "https://archive.org/details/dli.bengal.10689.13177"        # The Competition Master (Reddy Commission)
CM93 = "https://archive.org/details/dli.bengal.10689.12025"      # The Competition Master 1993 (four years RI)
DC = ("https://www.deccanchronicle.com/nation/crime/"
      "50-years-on-unanswered-questions-in-indias-first-major-political-bankscandal-1881190")
TRIB = ("https://tribuneindia.com/news/book-reviews/"
        "the-scam-that-shook-a-nation-recalling-the-mother-of-all-scams-of-1970s-635470")
AGE = ("https://www.asianage.com/books/"
       "the-1971-rs-60l-sbi-heist-did-the-bank-keep-indiras-unaccounted-for-money-1817756")
NG = "https://www.newsgram.com/crime/2026/03/10/nagarwala-case-indira-gandhi-army-officer-unsolved"

# ---------------------------------------------------------------- places (python -m ytauto.geo, OpenStreetMap)
SANSAD, SPM, DGATE, DEFCOL, PARLH, MATHURA = ([77.2143, 28.6255], [77.1856, 28.6047], [77.2408, 28.6392],
                                              [77.233, 28.5714], [77.2078, 28.6172], [77.6856, 27.4956])

# ---------------------------------------------------------------- real photos (exact Commons files)
PH = {
    "parl": "File:Sansad Marg, a street in New Delhi, India 13.jpg",
}

# ================================================================ 0 HOOK
CUR.update(S=BANK, L=TUBE, G=G_NOIR, P=NOBODY)
B("ring", "మే ఇరవై నాలుగు, నైంటీన్ సెవెంటీ వన్. ఢిల్లీలో ఒక బ్యాంకు ఫోన్ మోగింది.",
  "May iravai naalugu, nineteen seventy one. Delhi lo oka bank phone mogindhi.", 0, [
    S("a black 1960s rotary telephone on a wooden bank desk, its receiver resting on the cradle",
      "the phone starts ringing in an empty bank office at noon",
      "a steel cash ledger, a brass bell, a glass paperweight, dust floating in a window beam",
      "close-up, 50 mm lens, low angle across the desk", L=DRAMA, label="24 MAY 1971",
      v=("a black rotary telephone sits on a wooden bank desk in a quiet office, dust floating in a light beam.",
         "the telephone's bell trembles as it rings, the dust in the light beam drifts slowly.",
         "the phone keeps ringing on the desk, the light stays steady to the end.",
         "locked camera, very slow push in", "only the dust and a tiny tremble of the telephone move",
         "an old telephone bell ringing, a ceiling fan humming"), hero=True)])
B("voice", "అవతల గొంతు చెప్పింది... ప్రధానమంత్రి ఆఫీస్ నుంచి మాట్లాడుతున్నాం. ఇది టాప్ సీక్రెట్.",
  "Avathala gonthu cheppindhi... Pradhaanamanthri office nunchi maatlaaduthunnaam. Idhi top secret.", 0, [
    S("a man's hand in a white shirt cuff lifting the black telephone receiver to his ear",
      "the first words of the secret call", "a wristwatch at noon, the coiled telephone cord, a ledger",
      "extreme close-up, 85 mm lens, shallow focus", P=CASHIER, label="TOP SECRET",
      te="అతి రహస్యం")])
B("doc_ls", "కొన్ని గంటల్లో, అరవై లక్షల రూపాయలు ఆ బ్యాంకు నుంచి బయటికి వెళ్ళిపోయాయి.",
  "Konni gantallo, aravai lakshala roopaayalu aa bank nunchi bayatiki vellipoyaayi.", 0,
  scene=DOC("Lok Sabha Debates, 26 May 1971: statement of the Minister of State for Finance",
            "Lok Sabha Debates, Series 5, Vol. 2 (1971), archive.org: " + LS71, "RS. 60 LAKHS TAKEN OUT",
            ["At about 12.30 P. M. on the 24th May, 1971 Shri V. P. Malhotra, Chief Cashier of the State Bank of "
             "India, Parliament Street, took out a sum of Rs. 60 lakhs in hundred rupees notes from the currency "
             "chest of the State Bank of India, Parliament Street Office."],
            "took out a sum of Rs. 60 lakhs in hundred rupees notes"))
B("question", "ఆ ఫోన్ అసలు ఎవరు చేశారు? యాభై ఏళ్ళు దాటినా, పూర్తి జవాబు ఇంకా దొరకలేదు.",
  "Aa phone asalu evaru chesaaru? Yaabhai ellu daatinaa, poorthi javaabu inkaa dhorakaledhu.", 0, [
    P(PH["parl"], "pan_left"),
    S("an old black telephone receiver hanging off the edge of a desk on its coiled cord",
      "the line has gone dead and nobody is there", "the receiver slowly turning on its cord, an empty chair",
      "medium close-up, 35 mm lens", L=LAMP, cue="జవాబు")])
B("humble", "నమ్మడం కష్టమే... రండి, పార్లమెంట్ రికార్డులు చదువుతూ, మీతో కలిసి నేనూ తెలుసుకుంటాను.",
  "Nammadam kashtame... Randi, Parliament recordulu chadhuvuthoo, meetho kalisi nenoo thelusukuntaanu.", 0, [
    S("bundles of yellowed parliament debate volumes tied with red cloth tape on a steel shelf",
      "an old record about to be opened", "a desk lamp, dust, the spine of a thick bound volume",
      "medium shot, 35 mm lens, slow push", Sx=ARCHIVE, L=LAMP, motion="zoom_in"),
    F("old books library", PH["parl"], "pan_right")])

# ================================================================ 1 THE CALL
CUR.update(S=BANK, L=TUBE, G=G_DOC, P=CASHIER)
B("cashier", "ఫోన్ ఎత్తింది వేద్ ప్రకాష్ మల్హోత్రా. స్టేట్ బ్యాంక్, పార్లమెంట్ స్ట్రీట్ బ్రాంచ్ చీఫ్ క్యాషియర్.",
  "Phone etthindhi Ved Prakash Malhotra. State Bank, Parliament Street branch chief cashier.", 1, [
    S("a bank officer's desk in a 1971 bank hall, a nameplate turned away, a cash register book and keys",
      "the chief cashier at his desk just before noon", "a big ring of vault keys, a fountain pen, a ledger",
      "wide shot, 28 mm lens, eye level", label="CHIEF CASHIER", te="ప్రధాన క్యాషియర్"),
    P(PH["parl"], "pan_right", cue="పార్లమెంట్")])
B("haksar", "మల్హోత్రా చెప్పిన ప్రకారం, అవతలి గొంతు తనను ప్రధాని ప్రిన్సిపల్ సెక్రటరీ హక్సర్ అని చెప్పుకుంది.",
  "Malhotra cheppina prakaaram, avathali gonthu thananu Pradhaani principal secretary Haksar ani cheppukundhi.", 1, [
    S("a telephone cord stretched across a bank desk towards a man's ear, his face hidden by his raised arm",
      "listening to a voice that names a powerful office", "a calendar showing May 1971, a ceiling fan shadow",
      "over-the-shoulder shot from behind, 50 mm lens", label="P. N. HAKSAR")])
B("bangla", "అవసరం ఏంటంటే, బంగ్లాదేశ్ పని కోసం, అరవై లక్షలు. వెంటనే, రహస్యంగా.",
  "Avasaram entante, Bangladesh pani kosam, aravai lakshalu. Ventane, rahasyamgaa.", 1, [
    S("neat bundles of old Indian hundred-rupee notes stacked on steel vault racks",
      "the money that the voice asks for", "string-tied bundles, a steel tag, a cash register book",
      "medium close-up, 50 mm lens, slow push", Sx=VAULT, L=LAMP, P=NOBODY, label="RS 60 LAKH",
      te="అరవై లక్షలు")])
B("female", "తర్వాత లైన్‌లోకి ఒక ఆడ గొంతు వచ్చింది. అది ప్రధాని ఇందిరా గాంధీ గొంతులా అనిపించింది.",
  "Tharvaatha line loki oka aada gonthu vacchindhi. Adhi Pradhaani Indira Gandhi gonthulaa anipinchindhi.", 1, [
    S("the black telephone receiver pressed to an ear, seen from behind, the knuckles of the hand white",
      "a second voice comes on the line", "the coiled cord, a ticking wall clock at noon",
      "extreme close-up from behind, 85 mm lens", L=DRAMA, cue="ఆడ")])
B("courier", "డబ్బు మీరే బయటికి తీసుకురండి. ఒక మనిషి వస్తాడు, ఒక కోడ్ వర్డ్ చెప్తాడు.",
  "Dabbu meere bayatiki theesukurandi. Oka manishi vasthaadu, oka code word chepthaadu.", 1, [
    S("a closed wooden door of a bank office with frosted glass, a tall shadow standing behind the glass",
      "someone who will come for the money", "a brass door handle, light behind the frosted glass",
      "medium shot, 35 mm lens", P=NOBODY, L=DRAMA, label="CODE WORD", te="రహస్య మాట")])
B("voucher", "వోచర్, రసీదు, తర్వాత ప్రధాని ఆఫీస్ నుంచి తీసుకోండి అని కూడా చెప్పిందట.",
  "Voucher, raseedhu, tharvaatha Pradhaani office nunchi theesukondi ani koodaa cheppindhata.", 1, [
    S("a blank bank voucher form and a rubber stamp on a wooden desk, a fountain pen beside it",
      "the receipt that will never be signed", "carbon paper, a steel pin, a green ink pad",
      "top-down shot, 50 mm lens", P=NOBODY),
    F("old typewriter", PH["parl"], "zoom_in")])
B("doc_raw", "ఈ మాటలన్నీ మల్హోత్రా తర్వాత పోలీసులకి చెప్పినవి. ఒక పుస్తకం వాటిని ఇలా రాసింది.",
  "Ee maatalannee Malhotra tharvaatha poleesulaki cheppinavi. Oka pusthakam vaatini ilaa raasindhi.", 1,
  scene=DOC("Mission R&AW, R. K. Yadav: the Nagarwala case",
            "R. K. Yadav, Mission R&AW, archive.org: " + RAW, "THE CALL",
            ["Thereafter, a female voice purporting to be that of Indira Gandhi, Prime Minister of India, told him "
             "to bring the money out of bank himself and hand over to a courier who should be recognized by the "
             "exchange of code words divulged to Malhotra."],
            "a female voice purporting to be that of Indira Gandhi"))

CUR.update(S=VAULT, L=LAMP, G=G_NOIR, P=CASHIER)
B("chest", "మధ్యాహ్నం పన్నెండున్నరకి, ఆయన కరెన్సీ చెస్ట్ నుంచి అరవై లక్షలు బయటికి తీశారు.",
  "Madhyaahnam pannendunnaraki, aayana currency chest nunchi aravai lakshalu bayatiki theesaaru.", 1, [
    S("a heavy round steel vault door standing half open, a steel trunk being dragged out across the floor",
      "the money leaves the strong room", "the thick door bolts, a key in the lock, hundred-rupee bundles",
      "wide low shot, 24 mm lens",
      v=("a heavy steel vault door stands half open in a dim strong room, a dark steel trunk on the floor.",
         "dust drifts slowly in the lamp light falling through the open door.",
         "the room stays still, the trunk waits by the door, the light stays steady to the end.",
         "locked camera, slow push in", "only the dust moves", "a deep metal hum, distant ceiling fan")),
    S("hands closing the lid of a dark steel trunk packed with bundles of hundred-rupee notes",
      "the trunk is shut", "two steel latches, string-tied bundles, a brass padlock",
      "close-up, 50 mm lens", cue="అరవై", label="12:30 PM")], reveal=False)
B("payment", "తోటి ఆఫీసర్లు అడిగితే, ఏదో పెద్ద పేమెంట్ ఉంది, వోచర్ తర్వాత ఇస్తా అన్నారు.",
  "Thoti officerlu adigithe, edho peddha payment undhi, voucher tharvaatha isthaa annaaru.", 1, [
    S("two bank clerks at a wooden counter watching a colleague walk away down the hall",
      "colleagues are told it is a big payment", "brass grilles, ledgers, a ceiling fan",
      "medium shot from behind the counter, 35 mm lens", Sx=BANK, L=TUBE, G=G_DOC,
      P="two Indian bank clerks of 1971 in white shirts, seen from behind, no clear faces")])
B("car", "బ్యాంక్ స్టాఫ్ కార్ తీసుకుని, డ్రైవర్ లేకుండా, ఆయనే స్టీరింగ్ పట్టారు.",
  "Bank staff car theesukuni, driver lekundaa, aayane steering pattaaru.", 1, [
    S("a white 1960s Ambassador car parked at the kerb outside a colonnaded Delhi building, its boot open",
      "the trunk is loaded into the bank's car", "a steel trunk inside the boot, a neem tree shadow",
      "wide shot, 35 mm lens, eye level", Sx=STREET, W=CLEAR, L=SUN, G=G_DOC, P=NOBODY,
      label="STAFF CAR", te="బ్యాంక్ కారు"),
    F("new delhi street", PH["parl"], "pan_left")])
B("map_route", "పార్లమెంట్ స్ట్రీట్ నుంచి కొంచెం దూరమే. అక్కడ ఒక మనిషి ఎదురుచూస్తున్నాడు.",
  "Parliament Street nunchi konchem dhoorame. Akkada oka manishi edhuruchoosthunnaadu.", 1,
  scene=MAP([(SANSAD, "PARLIAMENT STREET", 0.5), (PARLH, "PARLIAMENT HOUSE", 1.8), (SPM, "SARDAR PATEL MARG", 3.0)],
            [SANSAD, SPM], routes=[(SANSAD, SPM, 3.2)]))
CUR.update(S=STREET, W=CLEAR, L=SUN, G=G_DOC, P=STRANGER)
B("bible", "బైబిల్ హౌస్ దగ్గర ఒక పొడవాటి మనిషి కనిపించాడు. కోడ్ వర్డ్ కరెక్ట్‌గా చెప్పాడు.",
  "Bible House dhaggara oka podavaati manishi kanipinchaadu. Code word correct gaa cheppaadu.", 1, [
    S("a tall man in a grey safari suit standing under a colonnade, seen from behind, leaning on a stick",
      "the stranger waiting at the meeting spot", "a neem tree, a parked Ambassador, the white colonnade",
      "wide shot, 35 mm lens, from behind", label="BIBLE HOUSE"),
    S("a car door opening at the kerb, a man's shadow falling across the car seat",
      "the stranger gets into the car", "the chrome door handle, a dusty footboard",
      "close-up, 35 mm lens", P=STRANGER, cue="కోడ్")])
B("nagarwala_in", "ఆ మనిషి కారులో ఎక్కాడు. తనని ప్రధాని పంపిన కొరియర్ అని చెప్పుకున్నాడు.",
  "Aa manishi kaarulo ekkaadu. Thanani Pradhaani pampina courier ani cheppukunnaadu.", 1, [
    S("the back of two men's heads inside a 1960s car, one at the wheel, one beside him",
      "the courier sits beside the cashier", "the round steering wheel, a dashboard clock, sunlight",
      "from the back seat, 28 mm lens", P="two Indian men of 1971 seen from behind, no faces")])
B("taxi", "సర్దార్ పటేల్ మార్గ్ దగ్గర, డబ్బు పెట్టెని ఒక టాక్సీలోకి మార్చారు.",
  "Sardar Patel Marg dhaggara, dabbu pettenu oka taxi loki maarchaaru.", 1, [
    S("a black-and-yellow Ambassador taxi parked under trees on a wide Delhi road, its boot lid down",
      "the money box has just been moved into the taxi", "dust on the road, a cycle rickshaw far away",
      "wide shot, 35 mm lens", P=NOBODY, label="TAXI", te="టాక్సీ"),
    F("ambassador taxi", PH["parl"], "pan_right")])
B("gone", "తర్వాత ఆ టాక్సీ, ఆ మనిషి, ఆ అరవై లక్షలు... ముగ్గురూ కనిపించలేదు.",
  "Tharvaatha aa taxi, aa manishi, aa aravai lakshalu... mugguroo kanipinchaledhu.", 1, [
    S("an empty stretch of a wide Delhi road in the afternoon haze, only tyre marks in the dust",
      "the taxi has vanished", "a fallen neem leaf, heat shimmer, an empty kerb",
      "wide shot, 35 mm lens, low angle", P=NOBODY, W=DUSK,
      v=("an empty wide Delhi road in the afternoon haze, tyre marks in the dust.",
         "a light dust cloud drifts slowly across the road, neem leaves stir.",
         "the dust settles, the road stays empty, the light stays steady to the end.",
         "locked camera, very slow push in", "only dust and leaves move", "distant traffic, a crow")),
    ], reveal=True)
CUR.update(S=PARL, W=CLEAR, L=SUN, G=G_DOC, P=CASHIER)
B("pmhouse", "మల్హోత్రా రసీదు కోసం ప్రధాని ఇంటికి వెళ్ళారు. ఆమె పార్లమెంట్‌లో ఉన్నారని చెప్పారు.",
  "Malhotra raseedhu kosam Pradhaani intiki vellaaru. Aame Parliament lo unnaarani cheppaaru.", 1, [
    S("a white bungalow gate with a sentry box on a quiet tree-lined Delhi road, a man waiting outside",
      "the cashier asks for his receipt", "a white gate, bougainvillea, a guard's shadow",
      "wide shot from behind the man, 35 mm lens", Sx="a quiet tree-lined Lutyens Delhi road with white "
      "bungalows behind low walls in 1971")])
B("parlhouse", "అక్కడి నుంచి పార్లమెంట్ హౌస్‌కి. అక్కడ హక్సర్‌నే కలిశారు.",
  "Akkadi nunchi Parliament House ki. Akkada Haksar ne kalisaaru.", 1, [
    P(PH["parl"], "zoom_out"),
    S("a long corridor of pale sandstone pillars inside Parliament House, a lone man walking fast",
      "the cashier hurrying to find the secretary", "polished floor, shafts of sunlight between pillars",
      "wide shot from behind, 28 mm lens", cue="హక్సర్")])
B("nocall", "హక్సర్ చెప్పిన జవాబు ఒక్కటే... మా వైపు నుంచి అలాంటి ఫోన్ ఎవరూ చేయలేదు.",
  "Haksar cheppina javaabu okkate... Maa vaipu nunchi alaanti phone evaroo cheyaledhu.", 1, [
    S("a man's hand gripping the back of a wooden chair in a high-ceilinged office, a closed door ahead",
      "the moment he learns there was no call", "a brass lamp, a file on a desk, light through tall windows",
      "close-up, 50 mm lens", L=DRAMA, G=G_NOIR, label="NO SUCH CALL", te="అలాంటి ఫోన్ లేదు",
      v=("a man's hand grips the back of a wooden chair in a tall old office, light through tall windows.",
         "the fingers tighten slowly on the chair, dust drifts in the window light.",
         "the hand stays still on the chair, the light stays steady to the end.",
         "locked camera, slow push in on the hand", "only the fingers and dust move",
         "a ceiling fan, distant footsteps"))], reveal=True)
B("turn", "లెక్క తప్పింది. అరవై లక్షలు, ఒక్క ఫోన్ కాల్ మీద, ఒక అపరిచితుడి చేతికి వెళ్ళాయి.",
  "Lekka thappindhi. Aravai lakshalu, okka phone call meedha, oka aparichithudi chethiki vellaayi.", 1, [
    S("a dark empty steel trunk lying open on a road side, only a few string ties left inside",
      "what one phone call cost", "the open lid, a loose string, dust",
      "top-down shot, 35 mm lens", Sx=STREET, P=NOBODY, G=G_NOIR, L=DRAMA)])

# ================================================================ 2 THE HUNT
CUR.update(S=POLICE, W=STILL, L=TUBE, G=G_DOC, P=POLICEMEN)
B("station", "మధ్యాహ్నం రెండున్నరకి, ఆయన ఒక పోలీస్ ఆఫీసర్‌తో కలిసి పార్లమెంట్ స్ట్రీట్ పోలీస్ స్టేషన్‌కి వచ్చారు.",
  "Madhyaahnam rendunnaraki, aayana oka police officer tho kalisi Parliament Street police station ki vacchaaru.",
  2, [
    S("a 1971 Delhi police station room, a big register book open on the table, a ceiling fan turning",
      "a fraud of sixty lakh is reported", "a pen in an inkpot, khaki caps on a peg, a black telephone",
      "wide shot, 28 mm lens", label="2:30 PM",
      v=("a 1971 Delhi police station room, a big register open on a wooden table, a ceiling fan above.",
         "the ceiling fan turns slowly and the pages of the open register lift a little in its air.",
         "the pages settle, the fan keeps turning, the light stays steady to the end.",
         "locked camera, slow push in", "only the fan and the paper move", "a ceiling fan, a distant phone ring"),
      frm="still", hero=True)])
B("doc_police", "లోక్‌సభలో మంత్రి చదివిన స్టేట్‌మెంట్ ఆ సీన్‌ని ఇలా చెప్పింది.",
  "Lok Sabha lo manthri chadhivina statement aa scene ni ilaa cheppindhi.", 2,
  scene=DOC("Lok Sabha Debates, 26 May 1971", "Lok Sabha Debates, Series 5, Vol. 2 (1971), archive.org: " + LS71,
            "A FRAUD OF RS. 60 LAKHS",
            ["At about 2.30 P. M. Shri Malhotra accompanied by a police officer, came to the Parliament Street "
             "Police Station to report that he had fallen a victim to a fraud of Rs. 60 lakhs and the box "
             "containing the money had been shifted into a taxi at Sardar Patel Marg."],
            "the box containing the money had been shifted into a taxi"))
B("hunt", "ఢిల్లీ పోలీసులు సిటీ మొత్తం జల్లెడ పట్టారు. టాక్సీలు, హోటళ్ళు, సత్రాలు.",
  "Delhi poleesulu city motham jalleda pattaaru. Taxilu, hotellu, sathraalu.", 2, [
    S("policemen on bicycles and on foot spreading out along a crowded old Delhi street at dusk",
      "the hunt for the taxi begins", "shop shutters, tongas, rickshaws, a red post box",
      "wide shot from behind, 28 mm lens", Sx="a crowded old Delhi bazaar street in 1971 near the old city "
      "walls, small shops, tongas and rickshaws", W=DUSK, L=NIGHTL, label="DELHI POLICE"),
    F("old delhi street", PH["parl"], "pan_left")])
B("eight", "ఎనిమిది గంటలు... అంతే. రాత్రి పదిన్నరకి ఆ మనిషి దొరికాడు.",
  "Enimidhi gantalu... anthe. Raathri padhinnaraki aa manishi dhorikaadu.", 2, [
    S("a dark corridor of a travellers' rest house at night, torch beams from policemen at a wooden door",
      "the police reach the stranger's room", "a bolted wooden door, a hanging lantern, slippers outside",
      "medium shot from behind the policemen, 35 mm lens", Sx=DHARAM, W=NIGHT, L=NIGHTL, G=G_NOIR,
      label="10:30 PM")], reveal=True)
B("dharam", "అతను ఢిల్లీ గేట్ దగ్గర, ఒక పార్సీ ధర్మశాలలో దాక్కున్నాడు.",
  "Athanu Delhi Gate dhaggara, oka Parsi dharmashaala lo dhaakkunnaadu.", 2, [
    S("the arched red stone Delhi Gate of the old city at night with a few lamps",
      "near the hiding place", "old stone arch, a horse cart, sodium street light",
      "wide shot, 28 mm lens", Sx="the old red sandstone Delhi Gate in the walls of Old Delhi in 1971, a road "
      "passing beside it", W=NIGHT, L=NIGHTL, G=G_NOIR, P=NOBODY, label="DELHI GATE"),
    S("an empty plain room in a rest house: an iron cot, a small suitcase, a walking stick against the wall",
      "the room where he was found", "a bare bulb, a steel jug, a folded grey jacket",
      "medium shot, 35 mm lens", Sx=DHARAM, L=LAMP, P=NOBODY, cue="ధర్మశాల")])
B("map_catch", "డబ్బు మాత్రం వేరే చోట దొరికింది. డిఫెన్స్ కాలనీలో, ఒక ఫ్రెండ్ ఇంట్లో.",
  "Dabbu maathram vere chota dhorikindhi. Defence Colony lo, oka friend intlo.", 2,
  scene=MAP([(SANSAD, "PARLIAMENT STREET", 0.4), (DGATE, "DELHI GATE: ARRESTED", 1.6),
             (DEFCOL, "DEFENCE COLONY: THE MONEY", 3.2)], [SANSAD, DGATE, DEFCOL],
            routes=[(DGATE, DEFCOL, 3.4)]))
B("recovered", "అయిదు వేల ఏడు వందలు తప్ప, మొత్తం డబ్బు వెనక్కి వచ్చింది.",
  "Ayidhu vela edu vandhalu thappa, motham dabbu venakki vacchindhi.", 2, [
    S("bundles of hundred-rupee notes laid out in rows on a police station table, a policeman counting",
      "the money is counted back", "a register, a steel trunk with open lid, a table lamp",
      "top-down shot, 35 mm lens", L=LAMP, label="RS 5,700 MISSING", te="తగ్గిన డబ్బు")])
B("who", "మరి ఎవరితను? పేరు రుస్తుం సొహ్రాబ్ నాగర్‌వాలా. వయసు యాభై.",
  "Mari evarithanu? Peru Rustom Sohrab Nagarwala. Vayasu yaabhai.", 2, [
    S("a tall man's silhouette standing in a doorway at night, a walking stick in one hand",
      "the man behind the voice", "a bare bulb behind him, a long shadow on the floor",
      "medium wide shot, 35 mm lens, back light", Sx=DHARAM, L=DRAMA, G=G_NOIR, P=STRANGER,
      label="R. S. NAGARWALA")])
B("captain", "ఒకప్పుడు ఆర్మీలో కెప్టెన్. జపాన్‌లో ఇంగ్లీష్ కూడా నేర్పించాడని పార్లమెంట్‌లో ఒక ఎంపీ అన్నారు.",
  "Okappudu Army lo Captain. Japan lo English koodaa nerpinchaadani Parliament lo oka MP annaaru.", 2, [
    S("an old army officer's peaked cap and a pair of captain's shoulder pips on a wooden shelf",
      "a past life in uniform", "a leather swagger stick, a faded photo frame turned to the wall",
      "close-up, 50 mm lens", Sx="a small bare room of 1971", L=LAMP, P=NOBODY, label="EX-ARMY CAPTAIN",
      te="మాజీ కెప్టెన్")])
B("check1", "ఒక్క రోజులో జరిగింది చూడండి.",
  "Okka rojulo jarigindhi choodandi.", 2,
  scene=CHECK("24 MAY 1971", [("12:30 Rs 60 lakh leaves the vault", True, 0.4),
                              ("2:30 Police are told", True, 1.2), ("10:30 Arrest", True, 2.0)]))

# ================================================================ 3 THREE DAYS
CUR.update(S=COURT, W=STILL, L=TUBE, G=G_DOC, P=NOBODY)
B("confess", "మర్నాడు మెజిస్ట్రేట్ ముందు, తను నేరం ఒప్పుకుంటానన్నాడు.",
  "Marnaadu magistrate mundhu, thanu neram oppukuntaanannaadu.", 3, [
    S("a raised wooden magistrate's bench in an old court room, a closed file tied with red tape on it",
      "the accused offers to confess", "a ceiling fan, a brass bell, an inkpot",
      "wide shot, 28 mm lens, low angle", label="CONFESSION", te="నేరం ఒప్పుకోలు"),
    F("courtroom", PH["parl"], "zoom_in")])
B("mimic", "ప్రధాని గొంతుని తనే మిమిక్ చేశానని ఒప్పుకున్నాడు.",
  "Pradhaani gonthuni thane mimic chesaanani oppukunnaadu.", 3, [
    S("a man's hand holding an old black telephone receiver close to his mouth in a dim room, seen from behind",
      "the confession: he says he imitated the voice", "the coiled cord, a cigarette tin, a dim lamp",
      "extreme close-up from behind, 85 mm lens", Sx=DHARAM, L=LAMP, G=G_NOIR, P=STRANGER)], reveal=True)
B("doc_mimic", "ఆ మాట కూడా లోక్‌సభ రికార్డులో ఉంది.",
  "Aa maata koodaa Lok Sabha recordlo undhi.", 3,
  scene=DOC("Lok Sabha Debates, 1971: Re: misappropriation of money from the State Bank of India, New Delhi",
            "Lok Sabha Debates, Series 5, Vol. 2 (1971), archive.org: " + LS71, "THE CONFESSION",
            ["The accused has made a confession that he has imitated the voice of the Prime Minister."],
            "he has imitated the voice of the Prime Minister"))
B("convicted", "మే ఇరవై ఏడు. సంఘటన జరిగిన మూడో రోజే అతనికి శిక్ష పడింది.",
  "May iravai edu. Sanghatana jarigina moodo roje athaniki shiksha padindhi.", 3, [
    S("a wooden gavel and an open judgment file on a court bench, a pen resting across the page",
      "the verdict three days later", "red tape, a stamp, a court seal shape without text",
      "close-up, 50 mm lens", L=DRAMA, label="27 MAY 1971")])
B("fouryears", "నాలుగేళ్ళ కఠిన కారాగార శిక్ష. కేస్ క్లోజ్ అయిపోయిందని అందరూ అనుకున్నారు.",
  "Naalugella katina kaaraagaara shiksha. Case close ayipoyindhani andharoo anukunnaaru.", 3, [
    S("an iron jail gate swinging shut in a whitewashed corridor, a single bulb above",
      "four years behind bars", "heavy iron bars, a padlock, a steel plate on the floor",
      "medium shot, 35 mm lens", Sx=JAIL, L=DRAMA, G=G_NOIR, label="4 YEARS", te="నాలుగేళ్ళు",
      v=("an iron jail gate in a whitewashed corridor lit by a single bulb.",
         "the bulb sways a little on its wire and the shadows of the bars move slowly on the wall.",
         "the bulb settles, the corridor stays still, the light stays steady to the end.",
         "locked camera, slow push in", "only the bulb and the bar shadows move", "a slow creak, distant echo"))])
B("briefest", "కానీ పార్లమెంట్‌లో ఒక ఎంపీ అన్నారు... ఇది మన కోర్టుల చరిత్రలోనే అతి చిన్న ట్రయల్ అని.",
  "Kaani Parliament lo oka MP annaaru... Idhi mana kortula charithralone athi chinna trial ani.", 3, [
    S("the circular chamber of the Indian Lok Sabha in 1971 seen from the back benches, members standing",
      "an angry debate in parliament", "green benches, wooden desks, a raised speaker's chair far away",
      "wide shot, 24 mm lens", Sx=PARL + ", inside the Lok Sabha chamber with green benches", L=TUBE, P=MPS,
      label="LOK SABHA")])
B("question2", "అంత పెద్ద కేస్, అంత వేగంగా ఎందుకు ముగిసింది? ప్రశ్నలు అక్కడే మొదలయ్యాయి.",
  "Antha peddha case, antha vegamgaa endhuku mugisindhi? Prashnalu akkade modhalayyaayi.", 3, [
    S("a thick bundle of newspaper pages piled on a desk next to a teacup, the headlines blurred and unreadable",
      "the whole country is talking", "a teacup, spectacles, a newspaper stack",
      "close-up, 50 mm lens", Sx="a 1971 Indian living room table", L=SUN, P=NOBODY),
    F("newspaper", PH["parl"], "pan_left")])
B("appeal", "నాగర్‌వాలా అప్పీల్ చేశాడు. పై కోర్టు ఆ శిక్షనే పక్కన పెట్టింది.",
  "Nagarwala appeal chesaadu. Pai kortu aa shikshane pakkana pettindhi.", 3, [
    S("a sessions court file with its red tape untied, one sheet lifted, a stamp beside it",
      "the conviction is set aside", "an inkpot, a judge's pen, a brass paperweight",
      "top-down shot, 50 mm lens", label="CONVICTION SET ASIDE", te="శిక్ష రద్దు")], reveal=True)
B("remand", "కారణం, అతనికి ఆలోచించుకునే టైమ్ ఇవ్వలేదని. కేస్ మళ్ళీ మొదటికి వచ్చింది.",
  "Kaaranam, athaniki aalochinchukune time ivvaledhani. Case malli modhatiki vacchindhi.", 3, [
    S("a court clerk's hands carrying a tall pile of files back into a record room",
      "the case goes back for a new trial", "steel shelves, red tape bundles, a dusty floor",
      "medium shot from behind, 35 mm lens", Sx=ARCHIVE, L=LAMP,
      P="an Indian court clerk of 1971 in a white shirt seen from behind, no face")])
B("doc_remand", "ఫైనాన్స్ మినిస్టర్ పార్లమెంట్‌లో ఇదే చెప్పారు.",
  "Finance Minister Parliament lo idhe cheppaaru.", 3,
  scene=DOC("Lok Sabha Debates, 30 May 1972: the Finance Minister's reply",
            "Lok Sabha Debates, 30 May 1972, archive.org: " + LS72, "RETRIAL",
            ["On the basis of the confession, he was first convicted. Then, he went in appeal to the higher court. "
             "The higher Court set aside the conviction and remanded the case for retrial."],
            "The higher Court set aside the conviction"))
B("retract", "జైల్లో ఉన్నప్పుడు, తను ముందు చెప్పినదానికి వేరే కథలు కొంతమందికి చెప్పాడని ఎంపీలు అన్నారు.",
  "Jaillo unnappudu, thanu mundhu cheppinadhaaniki vere kathalu konthamandhiki cheppaadani MPlu annaaru.", 3, [
    S("a sheet of handwritten letter paper and an old fountain pen on a steel jail plate by a cell's bars",
      "a letter written from a jail cell", "a tin mug, a bar shadow across the paper, a single bulb",
      "close-up, 50 mm lens", Sx=JAIL, L=DRAMA, G=G_NOIR)])

# ================================================================ 4 TWO DEATHS
CUR.update(S=ROAD, W=NIGHT, L=NIGHTL, G=G_NOIR, P=NOBODY)
B("kashyap", "ఈ కేస్‌ని దర్యాప్తు చేసిన యువ ఆఫీసర్ పేరు డి. కె. కశ్యప్.",
  "Ee case ni dharyaapthu chesina yuva officer peru D. K. Kashyap.", 4, [
    S("a young police officer's khaki peaked cap and a case file on the seat of a parked car",
      "the investigating officer's things", "a leather belt, a notebook, a pen clipped to the file",
      "close-up, 50 mm lens", Sx="inside a 1971 Indian car parked at night", L=LAMP, label="D. K. KASHYAP")])
B("accident", "నవంబర్ నెలలో, ఆయన కారు ఒక యాక్సిడెంట్‌లో ఢీకొంది. ఆయన చనిపోయారు.",
  "November nelalo, aayana kaaru oka accident lo dheekondhi. Aayana chanipoyaaru.", 4, [
    S("a dark empty two-lane highway at night with white-painted tree trunks on both sides",
      "the road of the accident, empty afterwards", "a milestone, open fields, a broken branch on the road",
      "wide shot, 28 mm lens, low angle", label="NOVEMBER 1971",
      v=("a dark empty two-lane Indian highway at night, tree trunks painted white on both sides.",
         "a thin mist drifts slowly across the road in the faint light.",
         "the mist thins, the road stays empty and still, the light stays steady to the end.",
         "locked camera, very slow push in", "only the mist moves", "crickets, distant wind"))], reveal=True)
B("family", "కారులో ఆయన భార్య, పిల్లలు కూడా ఉన్నారని ఒక ఎంపీ సభలో చెప్పారు.",
  "Kaarulo aayana bhaarya, pillalu koodaa unnaarani oka MP sabhalo cheppaaru.", 4, [
    F("night highway", PH["parl"], "pan_left"),
    S("a small child's sandal lying alone on the gravel edge of a night road",
      "a family was in the car", "gravel, a white-painted tree trunk, dew",
      "close-up, 50 mm lens", cue="పిల్లలు")])
B("coincidence", "అది కేవలం యాదృచ్ఛికం అని ఒకరు. పోస్ట్‌మార్టమ్ ఎందుకు చేయలేదని ఇంకొకరు.",
  "Adhi kevalam yaadhruchchikam ani okaru. Post-mortem endhuku cheyaledhani inkokaru.", 4, [
    S("two groups of politicians in a parliament corridor facing each other, both seen from far behind",
      "two sides of the same question", "pale pillars, shafts of light, files under arms",
      "wide shot, 28 mm lens", Sx=PARL, W=STILL, L=TUBE, G=G_DOC, P=MPS)])
B("map_mathura", "ఆ యాక్సిడెంట్ జరిగింది మథుర దగ్గర, ఢిల్లీకి దాదాపు నూట నలభై కిలోమీటర్ల దూరంలో.",
  "Aa accident jarigindhi Mathura dhaggara, Delhiki dhaadhaapu noota nalabhai kilometerla dhooramlo.", 4,
  scene=MAP([(SANSAD, "NEW DELHI", 0.4), (MATHURA, "MATHURA", 2.0)], [SANSAD, MATHURA],
            routes=[(SANSAD, MATHURA, 2.2)]))
CUR.update(S=HOSP, W=STILL, L=TUBE, G=G_DOC, P=NOBODY)
B("ill", "అటు నాగర్‌వాలాకి సెప్టెంబర్ నుంచి గుండె నొప్పి మొదలైంది.",
  "Atu Nagarwalaki September nunchi gunde noppi modhalaindhi.", 4, [
    S("an iron hospital bed with white sheets by a window with green shutters, a steel drip stand beside it",
      "a sick prisoner in a government hospital", "a steel tumbler, a medicine chart, a ceiling fan",
      "wide shot, 28 mm lens", label="HEART PATIENT", te="గుండె జబ్బు"),
    F("hospital corridor", PH["parl"], "pan_right")])
B("pant", "చివర్లో జి. బి. పంత్ హాస్పిటల్, కరోనరీ కేర్ యూనిట్. భోజనం చేస్తుంటే కుప్పకూలాడు.",
  "Chivarlo G. B. Pant hospital, coronary care unit. Bhojanam chesthunte kuppakoolaadu.", 4, [
    S("a steel lunch plate with rice and dal left half eaten on a hospital bedside table, a spoon fallen",
      "the last lunch", "a steel tumbler of water tipped over, a white sheet, window light",
      "close-up, 50 mm lens", L=DRAMA)], reveal=True)
B("march2", "మార్చ్ రెండు, నైంటీన్ సెవెంటీ టూ. విచారణ పూర్తి కాకముందే నాగర్‌వాలా చనిపోయాడు.",
  "March rendu, nineteen seventy two. Vichaarana poorthi kaakamundhe Nagarwala chanipoyaadu.", 4, [
    S("an empty hospital bed with the white sheet pulled straight, morning light through green shutters",
      "the bed is empty now", "a steel drip stand pushed aside, a folded blanket",
      "wide shot, 35 mm lens", label="2 MARCH 1972",
      v=("an empty iron hospital bed with a smooth white sheet, morning light through green window shutters.",
         "the edge of a white curtain moves gently in a small breeze, dust floats in the light.",
         "the curtain settles, the ward stays still and empty, the light stays steady to the end.",
         "locked camera, very slow push in", "only the curtain and dust move", "a ceiling fan, distant birds"),
      hero=True)])
B("doc_death", "సభలో ఒక ఎంపీ ఆ చివరి రోజుల్ని ఇలా వివరించారు.",
  "Sabhalo oka MP aa chivari rojulni ilaa vivarinchaaru.", 4,
  scene=DOC("Lok Sabha Debates, 30 May 1972: discussion on the payment of Rs. 60 lakhs to Shri Nagarwala",
            "Lok Sabha Debates, 30 May 1972, archive.org: " + LS72, "2ND MARCH 72",
            ["Towards the end, he was treated in G. B. Pant Hospital in the coronary care unit. There "
             "unfortunately, he collapsed while taking his lunch."],
            "he collapsed while taking his lunch"))
B("heart", "ఆఫీషియల్ కారణం హార్ట్ అటాక్. కానీ ఒక్క సంవత్సరంలో రెండు మరణాలు... అనుమానాలు ఆగలేదు.",
  "Official kaaranam heart attack. Kaani okka samvathsaramlo rendu maranaalu... anumaanaalu aagaledhu.", 4, [
    S("two closed case files side by side on a dark desk, each tied with red tape, a single lamp above",
      "two deaths in one year", "dust, a magnifying glass, an ashtray",
      "top-down shot, 35 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR, label="2 DEATHS", te="రెండు మరణాలు")])

# ================================================================ 5 WHOSE MONEY?
CUR.update(S=PARL, W=STILL, L=TUBE, G=G_DOC, P=MPS)
B("debate", "మే ముప్ఫై, నైంటీన్ సెవెంటీ టూ. లోక్‌సభలో ఈ కేస్ మీద పెద్ద చర్చ జరిగింది.",
  "May muppai, nineteen seventy two. Lok Sabha lo ee case meedha peddha charcha jarigindhi.", 5, [
    S("rows of members of parliament on green benches in a round chamber, one standing with papers",
      "the big debate", "wooden desks, microphones on stalks, a clock on the wall",
      "wide shot from the back, 24 mm lens", Sx=PARL + ", inside the Lok Sabha chamber with green benches",
      label="30 MAY 1972"),
    P(PH["parl"], "pan_left")])
B("mody", "ఒక క్యాషియర్‌ ఒక్క ఫోన్‌కి ఇంత డబ్బు ఎలా ఇస్తాడు? ఇదే అందరి ప్రశ్న.",
  "Oka cashier okka phone ki intha dabbu elaa isthaadu? Idhe andhari prashna.", 5, [
    S("a black rotary telephone alone on an empty bank desk under a hanging lamp",
      "the question everyone asked", "a ledger, a cash stamp, dust",
      "close-up, 50 mm lens", Sx=BANK, L=LAMP, G=G_NOIR, P=NOBODY)])
B("defective", "ఇంకో ఎంపీ అన్నారు... నాగర్‌వాలా గొంతే సరిగ్గా లేదు, కాలికి దెబ్బ. అతను ఎవరి గొంతూ మిమిక్ చేయలేడు.",
  "Inko MP annaaru... Nagarwala gonthe sariggaa ledhu, kaaliki dhebba. Athanu evari gonthoo mimic cheyaledu.",
  5, [
    S("a wooden walking stick leaning against a steel cot in a jail cell, a shadow of bars on the wall",
      "a man with an injured leg", "a tin mug, a folded blanket, a single bulb",
      "medium close-up, 50 mm lens", Sx=JAIL, L=DRAMA, G=G_NOIR, P=NOBODY, label="DEFECTIVE VOICE",
      te="సరిగ్గా లేని గొంతు")], reveal=True)
B("trunk62", "ఆ డబ్బు పెట్టె బరువు దాదాపు అరవై రెండు కిలోలు అని కూడా ఆయన అన్నారు. అంటే, ఒక మనిషి బరువు.",
  "Aa dabbu pette baruvu dhaadhaapu aravai rendu kilolu ani koodaa aayana annaaru. Ante, oka manishi baruvu.", 5, [
    S("a large dark steel trunk on an old platform weighing scale, the needle pointing high",
      "the weight of sixty lakh in notes", "a brass weight, a steel latch, a dusty floor",
      "medium shot, 35 mm lens", Sx=VAULT, L=LAMP, G=G_NOIR, P=NOBODY, label="62 KG")])
B("doc_mp", "ఆ ఎంపీ మాటలు రికార్డులో ఇలా ఉన్నాయి.",
  "Aa MP maatalu recordlo ilaa unnaayi.", 5,
  scene=DOC("Lok Sabha Debates, 30 May 1972: Shri Jyotirmoy Bosu",
            "Lok Sabha Debates, 30 May 1972, archive.org: " + LS72, "COULD HE MIMIC?",
            ["He was physically handicapped; he had a defective voice and an injured leg. He was never capable of "
             "imitating anybody's voice."],
            "He was never capable of imitating anybody's voice."))
B("chavan", "ఫైనాన్స్ మినిస్టర్ చవాన్ కూడా ఒప్పుకున్నారు... ఇది ఇంతకుముందెప్పుడూ జరగని, ఫెంటాస్టిక్ ఘటన అని.",
  "Finance Minister Chavan koodaa oppukunnaaru... Idhi inthakumundheppudoo jaragani, fantastic ghatana ani.", 5, [
    S("a minister's open folder of typed notes on a polished parliament desk, spectacles resting on it",
      "the government's reply", "a fountain pen, a glass of water, a microphone stalk",
      "close-up, 50 mm lens", P=NOBODY, label="UNPRECEDENTED", te="ఎప్పుడూ జరగనిది")])
B("check2", "మరి ఆ ఫోన్ వెనక నిజం ఏంటి? అప్పట్లో వినిపించిన మాటలు ఇవి.",
  "Mari aa phone venaka nijam enti? Appatlo vinipinchina maatalu ivi.", 5,
  scene=CHECK("WHAT PEOPLE ASKED", [("Did he really copy the voice?", False, 0.6),
                                    ("Whose money was it?", False, 1.6), ("Why so fast a trial?", False, 2.6)]))
B("raw_claim", "బంగ్లాదేశ్ కోసం ఇంటెలిజెన్స్ డబ్బు అని కొంతమంది అంటారు. దానికి ప్రూఫ్ ఎవరూ చూపించలేదు.",
  "Bangladesh kosam intelligence dabbu ani konthamandhi antaaru. Dhaaniki proof evaroo choopinchaledhu.", 5, [
    S("a closed steel filing cabinet drawer with a blank label holder, a padlock hanging on it",
      "a theory without proof", "a grey government cabinet, dust, a dim lamp",
      "close-up, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR, P=NOBODY)])
B("kao", "రా సంస్థ పెద్దలు కావ్, నాయర్ దాన్ని పూర్తిగా ఖండించారని ఒక పుస్తకం రాసింది.",
  "RAW samstha peddhalu Kao, Nair dhaanni poorthigaa khandinchaarani oka pusthakam raasindhi.", 5, [
    S("an old reel-to-reel tape recorder on a desk with its reels still, a microphone beside it",
      "an interview recorded years later", "a cup of tea, a notebook, a lamp",
      "close-up, 50 mm lens", Sx="a writer's study of the 1990s in Delhi, bookshelves", L=LAMP, P=NOBODY,
      label="R&AW DENIED", te="రా ఖండించింది")])
B("commission", "నైంటీన్ సెవెంటీ సెవెన్‌లో కొత్త ప్రభుత్వం, జస్టిస్ జగన్మోహన్ రెడ్డి కమిషన్ వేసింది.",
  "Nineteen seventy seven lo kotha prabhuthvam, Justice Jaganmohan Reddy commission vesindhi.", 5, [
    S("a long wooden inquiry table with stacks of files, empty chairs and a single nameplate turned away",
      "the inquiry begins", "water glasses, a stenographer's typewriter, tall windows",
      "wide shot, 28 mm lens", Sx="a 1977 government inquiry hall in New Delhi with tall windows", L=SUN,
      P=NOBODY, label="REDDY COMMISSION", te="రెడ్డి కమిషన్")])
B("telugu_judge", "ఈ జస్టిస్ జగన్మోహన్ రెడ్డి గారు సుప్రీం కోర్టు జడ్జిగా పనిచేశారు.",
  "Ee Justice Jaganmohan Reddy gaaru Supreme Court judge gaa panichesaaru.", 5, [
    P(PH["parl"], "zoom_in")])
B("doc_cm", "కమిషన్ రిపోర్ట్ ఏం చెప్పిందో, అప్పటి ఒక మ్యాగజైన్ ఇలా రాసింది.",
  "Commission report em cheppindho, appati oka magazine ilaa raasindhi.", 5,
  scene=DOC("The Competition Master: Nagarwala Fraud Report",
            "The Competition Master, archive.org: " + CM, "DARK SPOTS",
            ["The Commission's report, which is now with the Government, says that though the possibility of "
             "unaccounted money being kept in the bank could not be ruled out, there was no evidence to show that "
             "the money belonged to Mrs Indira Gandhi"],
            "there was no evidence to show that the money belonged to Mrs Indira Gandhi"))
B("secretuse", "ఆ డబ్బు బ్యాంకుదే, ఏదో సీక్రెట్ అవసరానికి తీశారు అని కమిషన్ చెప్పింది.",
  "Aa dabbu bankudhe, edho secret avasaraaniki theesaaru ani commission cheppindhi.", 5, [
    S("a single bundle of hundred-rupee notes on an empty steel vault shelf, the rest of the shelf bare",
      "the bank's own money", "string ties, a steel tag without writing, dust",
      "close-up, 50 mm lens", Sx=VAULT, L=LAMP, G=G_NOIR, P=NOBODY)])
B("before", "మల్హోత్రా ఇలాంటి లావాదేవీలు ఇంతకుముందు కూడా చేశారని, కమిషన్ క్రాస్ ఎగ్జామినేషన్‌లో తేలింది.",
  "Malhotra ilaanti laavaadhevilu inthakumundhu koodaa chesaarani, commission cross examination lo thelindhi.", 5, [
    S("a thick old cash ledger open on a desk, several pages marked with small paper slips",
      "earlier transactions like this one", "a magnifying glass, red pencil ticks, a desk lamp",
      "top-down shot, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR, P=NOBODY)], reveal=True)
B("knew", "నాగర్‌వాలా, మల్హోత్రా ముందే ఒకరికొకరు తెలుసు అనడానికి సాక్ష్యాలు ఉన్నాయని కూడా అంది.",
  "Nagarwala, Malhotra mundhe okarikokaru thelusu anadaaniki saakshyaalu unnaayani koodaa andhi.", 5, [
    S("two empty chairs facing each other across a small café table with two cups of tea, 1970s Delhi",
      "two men who may have known each other", "steam from the cups, an ashtray, a fan",
      "medium shot, 35 mm lens", Sx="a small 1970s Delhi coffee house with marble tables", L=TUBE, G=G_DOC,
      P=NOBODY, label="DID THEY KNOW?", te="ముందే తెలుసా?")])
B("darkspots", "కానీ ఎవరు ఆ డబ్బు అడిగారు, ఎందుకు, అనేది మాత్రం కమిషన్ కూడా కనుక్కోలేకపోయింది.",
  "Kaani evaru aa dabbu adigaaru, endhuku, anedhi maathram commission koodaa kanukkolekapoyindhi.", 5, [
    S("a large old file with several blank pages and dark ink blots, lying under a desk lamp",
      "the dark spots nobody could explain", "ink blots, a broken pencil, dust in the light",
      "top-down shot, 35 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR, P=NOBODY, label="DARK SPOTS")])

# ================================================================ 6 ENDING
CUR.update(S=BANK, W=STILL, L=LAMP, G=G_NOIR, P=NOBODY)
B("still_open", "అంటే... ఆ ఫోన్ ఎవరు చేశారు అన్న ప్రశ్న, ఇప్పటికీ తెరిచే ఉంది.",
  "Ante... aa phone evaru chesaaru anna prashna, ippatikee therichi undhi.", 6, [
    S("the black rotary telephone on the empty bank desk at night, a thin line of light across it",
      "the unanswered question", "the coiled cord, a closed ledger, dust",
      "close-up, 50 mm lens"),
    F("old telephone", PH["parl"], "zoom_in")])
B("lesson", "కానీ ఆ కేస్ నేర్పిన పాఠం మాత్రం సింపుల్. ఒక పెద్ద పేరు, ఒక ఫోన్ కాల్, ఒక హడావిడి.",
  "Kaani aa case nerpina paatam maathram simple. Oka peddha peru, oka phone call, oka hadaavidi.", 6, [
    S("a 1971 rotary telephone and a modern-looking plain smartphone shape side by side as dark silhouettes",
      "the same trick across fifty years", "a single beam of light between them",
      "medium shot, 50 mm lens", Sx="a plain dark table", avoid=AVOID.replace("smartphones, ", ""),
      label="SAME TRICK", te="అదే ట్రిక్")])
B("today", "ఈ రోజు కూడా ఎవరైనా ఫోన్‌లో పెద్ద పేరు చెప్పి డబ్బు అడిగితే, ఒక్క నిమిషం ఆగండి.",
  "Ee roju koodaa evarainaa phone lo peddha peru cheppi dabbu adigithe, okka nimisham aagandi.", 6, [
    S("a hand resting flat on a closed phone on a kitchen table, a cup of tea beside it, morning light",
      "the pause before acting", "a steel tumbler, a newspaper, a calendar",
      "close-up, 50 mm lens", Sx="a modern Hyderabad kitchen table", L=SUN, G=G_DOC,
      P="a hand of an Indian adult only, no face", avoid=AVOID.replace("smartphones, ", ""))])
B("callback", "మీరే ఆ ఆఫీస్‌కి తిరిగి ఫోన్ చేసి, చెక్ చేసుకోండి. అంతే.",
  "Meere aa office ki thirigi phone chesi, check chesukondi. Anthe.", 6, [
    F("phone call", PH["parl"], "pan_right")])
B("ending_q", "మల్హోత్రా నిజంగా మోసపోయారా? లేక ఆ రోజు ఇంకెవరో తెర వెనక ఉన్నారా?",
  "Malhotra nijamgaa mosapoyaaraa? Leka aa roju inkevaro thera venaka unnaaraa?", 6, [
    S("a heavy theatre-like curtain in a dark hall with a thin line of light behind it, a shadow on the cloth",
      "someone behind the curtain", "dust in the light, the folds of the curtain",
      "medium shot, 35 mm lens", Sx="an empty old hall in Delhi at night", L=DRAMA,
      v=("a heavy dark curtain in an empty old hall, a thin line of light glowing behind it.",
         "the curtain moves very slightly as if a breeze passed behind it, dust floats in the line of light.",
         "the curtain settles, the light behind it stays steady to the end.",
         "locked camera, very slow push in", "only the curtain and dust move", "a low hum, a distant clock"),
      hero=True)])
B("comment_ask", "మీ ఊహ ఏంటి? ఆ ఫోన్ ఎవరు చేశారనుకుంటున్నారు? కామెంట్‌లో చెప్పండి.",
  "Mee ooha enti? Aa phone evaru chesaaranukuntunnaaru? Comment lo cheppandi.", 6, [
    S("an old black telephone receiver lying off its cradle on a desk, a faint dial tone glow",
      "the line still open", "the coiled cord, a closed ledger, a lamp",
      "close-up, 50 mm lens")])
B("subscribe", "చరిత్ర దాచిన ఇలాంటి నిజమైన కేసుల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Charithra dhaachina ilaanti nijamaina kesula kosam, subscribe chesukondi.", 6, [
    P(PH["parl"], "zoom_out")])


# ================================================================ PROOF TABLE
def C(claim, keys, status, sources, quote):
    return {"claim": claim, "beats": [K[k] for k in keys], "status": status, "sources": sources, "quote": quote}


claims = [
    C("At about 12.30 pm on 24 May 1971 V. P. Malhotra, Chief Cashier of SBI Parliament Street, took Rs 60 lakh in "
      "hundred-rupee notes out of the currency chest.",
      ["ring", "doc_ls", "cashier", "chest", "check1"], "fact", [LS71, NG],
      "At about 12.30 P. M. on the 24th May, 1971 Shri V. P. Malhotra, Chief Cashier of the State Bank of India, "
      "Parliament Street, took out a sum of Rs. 60 lakhs in hundred rupees notes from the currency chest of the "
      "State Bank of India, Parliament Street Office."),
    C("As Malhotra told it, the caller introduced himself as P. N. Haksar, the Prime Minister's Principal Secretary, "
      "said she needed Rs 60 lakh for Bangladesh, and told him to treat it as top secret.",
      ["voice", "haksar", "bangla"], "fact", [RAW, TRIB],
      "On 24 May 1971, V.P. Malhotra, Chief Cashier of State Bank of India, Parliament Street, New Delhi, received "
      "a telephone call introducing himself to be RN, Haksar, Principal Secretary to Prime Minister, Indira Gandhi"),
    C("Then a female voice purporting to be Indira Gandhi's told him to bring the money out himself and hand it to a "
      "courier recognised by code words, and to collect the voucher and receipt from her office afterwards.",
      ["female", "courier", "voucher", "doc_raw"], "fact", [RAW, AGE],
      "Thereafter, a female voice purporting to be that of Indira Gandhi, Prime Minister of India, told him to "
      "bring the money out of bank himself and hand over to a courier who should be recognized by the exchange of "
      "code words divulged to Malhotra."),
    C("Malhotra told colleagues the money was needed for some large payment and that the voucher would follow; he "
      "took the bank's staff car, drove it himself and met a person a short distance away who sat with him in the "
      "car.",
      ["payment", "car", "map_route", "nagarwala_in"], "fact", [LS71, DC],
      "Shri Malhotra told them that the money was needed for making some large payment."),
    C("Malhotra was met near Bible House on Parliament Street by R. S. Nagarwala, who said he was the courier sent "
      "by the Prime Minister and gave the code words; Malhotra handed over the money.",
      ["bible", "nagarwala_in"], "fact", [RAW, NG],
      "Malhotra met by R,S. Nagarwala near Bible House on Parliament Street. Nagarwala introduced himself to be the "
      "courier sent by the Prime Minister."),
    C("The box with the money was shifted into a taxi at Sardar Patel Marg, and Nagarwala disappeared in that taxi "
      "with the money.",
      ["taxi", "gone", "doc_police"], "fact", [LS71, LS72, NG],
      "the box containing the money had been shifted into a taxi at Sardar Patel Marg."),
    C("Malhotra went to the Prime Minister's house, was told she was in Parliament, went to Parliament House, met P. "
      "N. Haksar and was told no such demand had been made.",
      ["pmhouse", "parlhouse", "nocall", "turn"], "fact", [RAW, TRIB, NG],
      "he went to the Parliament House where he met P.N, Haksar, her Principal Secretary"),
    C("At about 2.30 pm Malhotra, with a police officer, reported the Rs 60 lakh fraud at Parliament Street police "
      "station.",
      ["station", "doc_police", "check1"], "fact", [LS71, NG],
      "At about 2.30 P. M. Shri Malhotra accompanied by a police officer, came to the Parliament Street Police "
      "Station to report that he had fallen a victim to a fraud of Rs. 60 lakhs"),
    C("By about 10.30 pm the same day Rustom Sohrab Nagarwala was arrested and the entire amount except Rs 5,700 was "
      "recovered; the Finance Minister later said it took eight hours.",
      ["hunt", "eight", "recovered", "check1", "who"], "fact", [LS71, LS72, DC],
      "the entire amount, with the exception of a sum of Rs. 5,700 is reported to have been recovered from one Shri "
      "Rustam Sohrab Nagarwala who has been arrested by the police."),
    C("Nagarwala was arrested from a Parsi dharamshala near Delhi Gate; the money was recovered from his friend's house "
      "in Defence Colony.",
      ["dharam", "map_catch"], "fact", [RAW, NG],
      "Nagarwala was immediately arrested from a Parsee Dharamshala near Delhi Gate and the entire amount was "
      "recovered from his friends house in Defence Colony."),
    C("In the 1972 debate an MP described Nagarwala as a man of 50 and an ex-British Indian Army captain who had taught "
      "English at Nagoya University in Japan.",
      ["who", "captain"], "legend", [LS72, NG],
      "a man of 50, an ex-British Indian Army captain"),
    C("Nagarwala confessed that he had imitated the voice of the Prime Minister.",
      ["confess", "mimic", "doc_mimic"], "fact", [LS71, DC],
      "The accused has made a confession that he has imitated the voice of the Prime Minister."),
    C("He was produced before the magistrate on 25 May, his confession was recorded and he was convicted on 27 May "
      "1971, three days after the theft.",
      ["confess", "convicted"], "fact", [LS72, NG],
      "On 27th, he was convicted."),
    C("He was sentenced to four years' rigorous imprisonment after he confessed.",
      ["fouryears"], "fact", [CM93, DC, NG],
      "He was sentenced to four years' rigorous imprisonment after he confessed to the crime."),
    C("An MP in Parliament called it the briefest trial in the history of the courts; the trial has been called one "
      "of the fastest in the country's history.",
      ["briefest", "question2"], "fact", [LS72, TRIB],
      "One hon. member said, this is the briefest trial in the history of courts."),
    C("On appeal the higher court set aside the conviction and remanded the case for retrial, because he had not been "
      "given enough time.",
      ["appeal", "remand", "doc_remand"], "fact", [LS72, NG],
      "The higher Court set aside the conviction and remanded the case for retrial."),
    C("MPs said Nagarwala had later told people a different story in interviews and letters; the minister said there "
      "were two stories.",
      ["retract"], "fact", [LS72, AGE],
      "So, the fact is, there are two stories."),
    C("The investigating officer D. K. Kashyap died in a car accident in November 1971, near Mathura; an MP said his "
      "wife and children were with him in the car, and others asked why no post-mortem was done.",
      ["kashyap", "accident", "family", "coincidence", "map_mathura"], "fact", [LS72, NG, TRIB],
      "When the car of Shri Kashyap collided with"),
    C("Nagarwala first complained of pain on 10 September 1971, was treated in Irwin Hospital and at the end in the "
      "coronary care unit of G. B. Pant Hospital, where he collapsed at lunch and died on 2 March 1972; the official "
      "cause was a heart attack.",
      ["ill", "pant", "march2", "doc_death", "heart"], "fact", [LS72, DC, NG],
      "There unfortunately, he collapsed while taking his lunch."),
    C("On 30 May 1972 the Lok Sabha discussed the payment of Rs 60 lakh to Nagarwala; the Finance Minister Y. B. "
      "Chavan called the taking of Rs 60 lakh 'very unprecedented and something very fantastic'.",
      ["debate", "chavan", "mody"], "fact", [LS72, LS71, TRIB],
      "it was something very unprecedented and something very fantastic"),
    C("In the 1972 debate MPs said Nagarwala had a defective voice and an injured leg and could not imitate anybody's "
      "voice, and that the trunk of currency weighed about 62 kg; the Reddy Commission later also doubted that he "
      "could mimic anyone.",
      ["defective", "trunk62", "doc_mp", "check2"], "disputed", [LS72, AGE, NG],
      "He was never capable of imitating anybody's voice."),
    C("Unconfirmed press reports said the money was withdrawn for R&AW's Bangladesh operations; R&AW's R. N. Kao and "
      "K. Sankaran Nair denied any involvement, the author of Mission R&AW writes.",
      ["raw_claim", "kao"], "legend", [RAW, NG],
      "Both emphatically denied that R&AW was ever involved in this case"),
    C("After 1977 the Justice P. Jaganmohan Reddy Commission probed the case; Justice Reddy had been a Supreme Court "
      "judge.",
      ["commission", "telugu_judge"], "fact", [CM, "https://www.sci.gov.in/judge/justice-p-jaganmohan-reddy/", TRIB],
      "The Jaganmohan Reddy Commission, which probed the Nagarwala scandal involving the removal of Rs. 60 lakhs"),
    C("The Reddy Commission said the money belonged to the bank and was removed for some secret use, found no "
      "evidence that it belonged to Mrs Indira Gandhi, could not find who requisitioned it and for what purpose, and "
      "admitted several 'dark spots'.",
      ["doc_cm", "secretuse", "darkspots", "still_open"], "fact", [CM, AGE, NG],
      "said the money belonged to the bank and was removed for some secret use."),
    C("The Commission found from Malhotra's cross-examination that he had handled similar transactions earlier, and "
      "that there was evidence that Nagarwala and Malhotra knew each other before the case.",
      ["before", "knew", "ending_q"], "fact", [CM, AGE],
      "his cross-examination indicated that he had been handling similar transactions earlier."),
]

board = {
    "topic": "Nagarwala case 1971: the Rs 60 lakh phone call",
    "category": "history",
    "pick_of": "2026-12-27:one-call-60-lakh",
    "angle": ("The owner's pick. One phone call in the name of the Prime Minister's office makes SBI's chief cashier "
              "hand Rs 60 lakh to a stranger in a taxi. Caught in 8 hours, convicted in 3 days, the conviction set "
              "aside, the investigating officer and the accused dead within a year, and a commission that found "
              "'dark spots'. Told from the Lok Sabha record itself; doubts said as doubts; ends on a phone-fraud "
              "lesson for today."),
    "title": "ఒక్క ఫోన్ కాల్... బ్యాంకు నుంచి 60 లక్షలు మాయం! | Nagarwala Case 1971 Telugu",
    "title_b": "ప్రధాని గొంతుతో ఫోన్... 60 లక్షలు ఎక్కడికి? | Nagarwala Scam Story Telugu",
    "search_te": "నాగర్‌వాలా కేసు, 60 లక్షల ఫోన్ కాల్ స్కామ్",
    "thumbnail_text": "ఒక్క ఫోన్ కాల్|60 లక్షలు మాయం?!",
    "thumbnail_visual": ("a black 1960s rotary telephone on a bank desk with its receiver off the hook, an open dark "
                         "steel trunk overflowing with bundles of old hundred-rupee notes beside it, a tall shadow of "
                         "a man falling across the desk; one clear mystery detail: the hanging receiver; deep teal and "
                         "warm amber, high contrast"),
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "ప్రధాని గొంతు|ఎవరిది?!",
         "visual": "a telephone receiver glowing in the dark with a sound wave shape coming out of it, a bank vault "
                   "door behind"},
        {"text": "8 గంటల్లో|దొరికాడు!",
         "visual": "a black-and-yellow Ambassador taxi at night on an old Delhi road under a street lamp, a steel "
                   "trunk in its open boot"},
    ],
    "thumbnail_design": {
        "subject": ("close-up photograph of an old black 1960s rotary telephone with its receiver lifted off the "
                    "cradle and hanging on its coiled cord, a few bundles of old Indian hundred-rupee notes beside "
                    "it, the whole object inside the frame with empty space on every side, plain dark background "
                    "with nothing else in it"),
        "subject_style": "photo",
        "scene": ("real photograph of a wide New Delhi avenue lined with white colonial colonnades and neem trees in "
                  "warm afternoon light, an old black-and-yellow Ambassador taxi parked far away, calm pale sky on "
                  "the right, wide angle, low camera"),
        "big": [["RS 60", "yellow"], [" LAKH", "white"]],
        "label": "ఒక్క PHONE CALL తో?",
        "tag": "NEW DELHI  |  1971",
        "chips": [["8", "HOURS TO CATCH HIM"], ["3", "DAYS TO CONVICT"]],
        "glow": [230, 170, 60],
        "photos": [
            {"search": PH["parl"], "title_has": "Sansad Marg", "caption": "REAL: PARLIAMENT STREET TODAY"},
            {"search": PH["parl"], "title_has": "Sansad Marg", "caption": "REAL: SANSAD MARG, NEW DELHI"},
        ],
    },
    "description": [
        "ఒక్క ఫోన్ కాల్... ప్రధానమంత్రి ఆఫీస్ పేరు... నైంటీన్ సెవెంటీ వన్ మే ఇరవై నాలుగున స్టేట్ బ్యాంక్ పార్లమెంట్ "
        "స్ట్రీట్ బ్రాంచ్ చీఫ్ క్యాషియర్ అరవై లక్షల రూపాయలు ఒక అపరిచితుడి చేతిలో పెట్టారు. ఎనిమిది గంటల్లో నాగర్‌వాలా "
        "దొరికాడు, మూడు రోజుల్లో శిక్ష పడింది. కానీ కథ అక్కడ ముగియలేదు.",
        "శిక్ష రద్దు, దర్యాప్తు ఆఫీసర్ యాక్సిడెంట్, జైల్లో ఉన్న నాగర్‌వాలా మరణం, పార్లమెంట్ చర్చ, జస్టిస్ జగన్మోహన్ రెడ్డి "
        "కమిషన్ చెప్పిన చీకటి మచ్చలు: అన్నీ లోక్‌సభ రికార్డుల ఆధారంగా. ఫోన్‌లో పెద్ద పేరు చెప్పి డబ్బు అడిగితే ఏం చేయాలో "
        "కూడా.",
        "The Nagarwala case, told in Telugu from the record: on 24 May 1971 the chief cashier of the State Bank of "
        "India's Parliament Street branch took Rs 60 lakh out of the vault after a phone call in the name of the "
        "Prime Minister's office and handed it to a stranger, Rustom Sohrab Nagarwala, who left in a taxi. Caught "
        "the same night and convicted in three days, he died in March 1972 before his retrial ended; the "
        "investigating officer died in a road accident. The Jaganmohan Reddy Commission found 'dark spots' it could "
        "not explain. Sources: Lok Sabha Debates of 26 May 1971 and 30 May 1972 (archive.org); R. K. Yadav, Mission "
        "R&AW (archive.org); The Competition Master on the Reddy Commission report (archive.org); Deccan Chronicle; "
        "The Tribune.",
    ],
    "tags": ["Nagarwala case", "Nagarwala case Telugu", "Nagarwala scam", "60 lakh phone call", "SBI 1971 fraud",
             "Parliament Street bank fraud", "Rustom Sohrab Nagarwala", "Indira Gandhi voice call", "Telugu crime story",
             "phone fraud Telugu", "Jaganmohan Reddy Commission", "1971 Delhi bank scam", "Indian history Telugu",
             "Telugu documentary", "Telugu facts"],
    "chapters": ["ఒక్క ఫోన్ కాల్", "ప్రధాని గొంతు?", "ఎనిమిది గంటల వేట", "మూడు రోజుల్లో శిక్ష", "రెండు మరణాలు",
                 "ఎవరి డబ్బు?", "ఇప్పటికీ ఒక పాఠం"],
    "sources": [
        {"title": "Lok Sabha Debates, Series 5, Vol. 2 (May-June 1971) - archive.org", "url": LS71},
        {"title": "Lok Sabha Debates, 30 May 1972 - archive.org", "url": LS72},
        {"title": "R. K. Yadav, Mission R&AW - archive.org", "url": RAW},
        {"title": "The Competition Master: Nagarwala Fraud Report - archive.org", "url": CM},
        {"title": "50 years on, unanswered questions - Deccan Chronicle", "url": DC},
        {"title": "The scam that shook a nation (review) - The Tribune", "url": TRIB},
        {"title": "The 1971 Rs 60L SBI heist (book excerpt) - The Asian Age", "url": AGE},
    ],
    "comment": "ఒక్క ఫోన్ కాల్‌కి అరవై లక్షలు... ఆ ఫోన్ నిజంగా ఎవరు చేశారని మీరు అనుకుంటున్నారు?",
    "clip_board": SLUG,
    "queue_order": ORDER,
    "claims": claims,
    "beats": beats,
}

board["shorts"] = [
    {"from": K["cashier"], "to": K["nagarwala_in"],
     "title": "ప్రధాని పేరుతో ఫోన్... 60 లక్షలు ఇచ్చేశాడు! | Nagarwala Case Telugu",
     "comment": "ఇలాంటి ఫోన్ మీకు వస్తే, మీరు ఏం చేస్తారు?"},
    {"from": K["station"], "to": K["captain"],
     "title": "8 గంటల్లో 60 లక్షల దొంగ దొరికాడు! | Delhi 1971 Telugu",
     "comment": "ఢిల్లీ పోలీసులు ఎనిమిది గంటల్లో ఎలా పట్టుకున్నారని అనుకుంటున్నారు?"},
    {"from": K["confess"], "to": K["remand"],
     "title": "3 రోజుల్లో శిక్ష... తర్వాత రద్దు! | Nagarwala Trial Telugu",
     "comment": "మూడు రోజుల్లో తీర్పు... ఇది న్యాయమా, హడావిడా?"},
    {"from": K["kashyap"], "to": K["heart"],
     "title": "ఒకే ఏడాదిలో రెండు మరణాలు! | Nagarwala Mystery Telugu",
     "comment": "ఈ రెండు మరణాలు యాదృచ్ఛికమేనా? మీ అభిప్రాయం ఏంటి?"},
]

out = Path(__file__).resolve().parents[1] / "boards" / "queue" / f"{SLUG}.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words, {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search') and not s.get('footage'))} real photos, "
      f"{sum(1 for s in shots if s.get('footage'))} footage), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero), {len(claims)} claims")
