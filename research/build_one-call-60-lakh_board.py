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
Photos: Wikimedia's APIs answered 429 (rate limit) for almost the whole session, so only one exact Commons file could
be found (via api.wikimedia.org): Sansad Marg, used as several close-ups. The rest are AI stills and free footage;
enhance.py tops real photos up at render time. Never a photo of a real person; no AI likeness of a real person: every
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

AVOID = ("a real person's face, recognisable faces, smartphones, computers, modern cars, modern buildings, "
         "readable text, logos, watermark, cartoon look, gore, blood, guns")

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
B("ring", "మే ఇరవై నాలుగు, నైంటీన్ సెవెంటీ వన్. మధ్యాహ్నం, న్యూ ఢిల్లీలో ఒక బ్యాంకు ఫోన్ మోగింది.",
  "May iravai naalugu, nineteen seventy one. Madhyaahnam, New Delhi lo oka bank phone mogindhi.", 0, [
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
B("doc_ls", "కొన్ని నిమిషాల్లోనే, అరవై లక్షల రూపాయలు ఆ బ్యాంకు వాల్ట్ నుంచి బయటికి వెళ్ళిపోయాయి.",
  "Konni nimishaallone, aravai lakshala roopaayalu aa bank vault nunchi bayatiki vellipoyaayi.", 0,
  scene=DOC("Lok Sabha Debates, 26 May 1971: statement of the Minister of State for Finance",
            "Lok Sabha Debates, Series 5, Vol. 2 (1971), archive.org: " + LS71, "RS. 60 LAKHS TAKEN OUT",
            ["At about 12.30 P. M. on the 24th May, 1971 Shri V. P. Malhotra, Chief Cashier of the State Bank of "
             "India, Parliament Street, took out a sum of Rs. 60 lakhs in hundred rupees notes from the currency "
             "chest of the State Bank of India, Parliament Street Office."],
            "took out a sum of Rs. 60 lakhs in hundred rupees notes"))
B("news", "రాత్రికల్లా ఈ వార్త ఢిల్లీ మొత్తం పాకిపోయింది. మర్నాడు పార్లమెంట్ కూడా ఊగిపోయింది.",
  "Raathrikallaa ee vaartha Delhi motham paakipoyindhi. Marnaadu Parliament koodaa oogipoyindhi.", 0, [
    S("a 1971 Delhi newspaper stall at night under a bulb, stacks of folded papers tied with string",
      "the news spreads through the city", "a kerosene lamp, a bicycle leaning on the stall, coins",
      "medium shot, 35 mm lens", Sx=STREET, W=NIGHT, L=NIGHTL, P=NOBODY)])
B("question", "ఫోన్ చేసింది నిజంగా ఎవరు? యాభై ఏళ్ళు దాటినా, పూర్తి జవాబు ఇంకా దొరకలేదు.",
  "Phone chesindhi nijamgaa evaru? Yaabhai ellu daatinaa, poorthi javaabu inkaa dhorakaledhu.", 0, [
    P(PH["parl"], "pan_left"),
    S("an old black telephone receiver hanging off the edge of a desk on its coiled cord",
      "the line has gone dead and nobody is there", "the receiver slowly turning on its cord, an empty chair",
      "medium close-up, 35 mm lens", L=LAMP, cue="జవాబు")])
B("humble", "నమ్మడం కష్టమే... రండి, ఆ రోజు ఏం జరిగిందో మీతో కలిసి నేనూ తెలుసుకుంటాను.",
  "Nammadam kashtame... Randi, aa roju em jarigindho meetho kalisi nenoo thelusukuntaanu.", 0, [
    S("bundles of yellowed parliament debate volumes tied with red cloth tape on a steel shelf",
      "an old record about to be opened", "a desk lamp, dust, the spine of a thick bound volume",
      "medium shot, 35 mm lens, slow push", Sx=ARCHIVE, L=LAMP, motion="zoom_in"),
    F("old books library", PH["parl"], "pan_right")])

B("promise", "ఫోన్ ఎత్తిన మనిషి నుంచి, డబ్బు పట్టుకెళ్ళిన మనిషి వరకు... ఒక్కొక్కరి కథ చూద్దాం.",
  "Phone etthina manishi nunchi, dabbu pattukellina manishi varaku... okkokkari katha choodhdhaam.", 0, [
    S("a dark steel trunk on a bank floor under a single hanging bulb, its lid slightly open",
      "the box at the centre of the story", "bundles of notes glimpsed inside, dust, a long shadow",
      "medium shot, 35 mm lens", Sx=VAULT, L=LAMP, G=G_NOIR)])

# ================================================================ 1 THE CALL
CUR.update(S=BANK, L=TUBE, G=G_DOC, P=CASHIER)
B("cashier", "ఫోన్ ఎత్తింది వేద్ ప్రకాష్ మల్హోత్రా. స్టేట్ బ్యాంక్, పార్లమెంట్ స్ట్రీట్ బ్రాంచ్ చీఫ్ క్యాషియర్.",
  "Phone etthindhi Ved Prakash Malhotra. State Bank, Parliament Street branch chief cashier.", 1, [
    S("a bank officer's desk in a 1971 bank hall, a nameplate turned away, a cash register book and keys",
      "the chief cashier at his desk just before noon", "a big ring of vault keys, a fountain pen, a ledger",
      "wide shot, 28 mm lens, eye level", label="CHIEF CASHIER", te="ప్రధాన క్యాషియర్"),
    P(PH["parl"]+'#15', "pan_right", cue="పార్లమెంట్")])
B("haksar", "ఫోన్‌లో గొంతు ఒక పెద్ద పేరు చెప్పింది. హక్సర్, ప్రధానమంత్రికి కుడిభుజం. ఇది మల్హోత్రా చెప్పిన మాట.",
  "Phone lo gonthu oka peddha peru cheppindhi. Haksar, Pradhaanamanthriki kudibhujam. Idhi Malhotra cheppina maata.", 1, [
    S("a telephone cord stretched across a bank desk towards a man's ear, his face hidden by his raised arm",
      "listening to a voice that names a powerful office", "a calendar showing May 1971, a ceiling fan shadow",
      "over-the-shoulder shot from behind, 50 mm lens", label="P. N. HAKSAR")])
B("bangla", "అవసరం ఏంటంటే, బంగ్లాదేశ్ పని కోసం, అరవై లక్షలు. వెంటనే, రహస్యంగా.",
  "Avasaram entante, Bangladesh pani kosam, aravai lakshalu. Ventane, rahasyamgaa.", 1, [
    S("neat bundles of old Indian hundred-rupee notes stacked on steel vault racks",
      "the money that the voice asks for", "string-tied bundles, a steel tag, a cash register book",
      "medium close-up, 50 mm lens, slow push", Sx=VAULT, L=LAMP, P=NOBODY, label="RS 60 LAKH",
      te="అరవై లక్షలు")])
B("rush", "అంత పెద్ద పేరు, అంత అర్జెంట్. ప్రశ్నలు అడిగే టైమ్ కూడా ఇవ్వలేదు ఆ గొంతు.",
  "Antha peddha peru, antha urgent. Prashnalu adige time koodaa ivvaledhu aa gonthu.", 1, [
    S("a wall clock in a bank office with its second hand moving, a ceiling fan shadow passing across it",
      "no time to think", "a calendar page of May 1971, peeling paint, a nail",
      "close-up, 50 mm lens", P=NOBODY, label="URGENT", te="అర్జెంట్")])
B("notes", "అదీ మొత్తం వంద రూపాయల నోట్లలోనే. ఒక పెద్ద పెట్టె నిండా, కట్టలు కట్టలుగా.",
  "Adhee motham vandha roopaayala notellone. Oka peddha pette nindaa, kattalu kattalugaa.", 1,
  scene=CHECK("THE DEMAND", [("Rs 60,00,000", True, 0.6), ("All in 100-rupee notes", True, 1.8),
                             ("Today, in secret", True, 3.0)]))
B("female", "తర్వాత లైన్‌లోకి ఒక ఆడ గొంతు వచ్చింది. అది ప్రధానమంత్రి ఇందిరా గాంధీ గొంతులా అనిపించింది.",
  "Tharvaatha line loki oka aada gonthu vacchindhi. Adhi Pradhaanamanthri Indira Gandhi gonthulaa anipinchindhi.", 1, [
    S("the black telephone receiver pressed to an ear, seen from behind, the knuckles of the hand white",
      "a second voice comes on the line", "the coiled cord, a ticking wall clock at noon",
      "extreme close-up from behind, 85 mm lens", L=DRAMA, cue="ఆడ")])
B("courier", "డబ్బు మీరే బయటికి తీసుకురండి. ఒక మనిషి వస్తాడు, ఒక కోడ్ వర్డ్ చెప్తాడు.",
  "Dabbu meere bayatiki theesukurandi. Oka manishi vasthaadu, oka code word chepthaadu.", 1, [
    S("a closed wooden door of a bank office with frosted glass, a tall shadow standing behind the glass",
      "someone who will come for the money", "a brass door handle, light behind the frosted glass",
      "medium shot, 35 mm lens", P=NOBODY, L=DRAMA, label="CODE WORD", te="రహస్య మాట")])
B("voucher", "వోచర్, రసీదు, తర్వాత పీఎం ఆఫీస్ నుంచి తీసుకోండి అని కూడా చెప్పిందట.",
  "Voucher, raseedhu, tharvaatha PM office nunchi theesukondi ani koodaa cheppindhata.", 1, [
    S("a blank bank voucher form and a rubber stamp on a wooden desk, a fountain pen beside it",
      "the receipt that will never be signed", "carbon paper, a steel pin, a green ink pad",
      "top-down shot, 50 mm lens", P=NOBODY),
    F("old typewriter", PH["parl"], "zoom_in")])
B("orders", "ఫోన్‌లో వచ్చిన ఆర్డర్లు నాలుగే. వినడానికి సింపుల్, కానీ చాలా డేంజర్.",
  "Phone lo vacchina orderlu naaluge. Vinadaaniki simple, kaani chaalaa danger.", 1,
  scene=CHECK("THE ORDERS ON THE PHONE", [("Rs 60 lakh, now", True, 0.6), ("Top secret", True, 1.6),
                                          ("Hand it to a courier", True, 2.6), ("Receipt later", True, 3.6)]))
B("think", "ఒక్క క్షణం ఊహించండి. మీరైతే ఆ కుర్చీలో, ఆ రోజు ఏం చేసేవాళ్ళు?",
  "Okka kshanam oohinchandi. Meeraithe aa kurchilo, aa roju em chesevaallu?", 1, [
    S("an empty wooden bank chair behind a desk with the black telephone, the receiver back on its cradle",
      "the seat of the man who must decide", "a ledger, a ring of keys, a fan shadow",
      "medium shot, 35 mm lens", P=NOBODY, L=LAMP, G=G_NOIR)])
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
B("boxcar", "ఆ పెట్టెని బ్యాంకు కారులో పెట్టించారు. ఎవరికీ అసలు విషయం చెప్పలేదు.",
  "Aa pettenu bank kaarulo pettinchaaru. Evarikee asalu vishayam cheppaledhu.", 1, [
    S("a steel trunk resting in the open boot of a white 1960s Ambassador car in a bank's back yard",
      "the box goes into the car", "a brick wall, a neem tree, a watchman's stool",
      "medium shot, 35 mm lens", Sx=STREET, W=CLEAR, L=SUN, G=G_DOC, P=NOBODY)])
B("payment", "తోటి ఆఫీసర్లు అడిగితే, ఏదో పెద్ద పేమెంట్ ఉంది, వోచర్ తర్వాత ఇస్తా అన్నారు.",
  "Thoti officerlu adigithe, edho peddha payment undhi, voucher tharvaatha isthaa annaaru.", 1, [
    S("two bank clerks at a wooden counter watching a colleague walk away down the hall",
      "colleagues are told it is a big payment", "brass grilles, ledgers, a ceiling fan",
      "medium shot from behind the counter, 35 mm lens", Sx=BANK, L=TUBE, G=G_DOC,
      P="two Indian bank clerks of 1971 in white shirts, seen from behind, no clear faces")])
B("car", "అర్జెంట్ ఆఫీస్ పని అని చెప్పి బ్యాంక్ స్టాఫ్ కార్ తీసుకున్నారు. డ్రైవర్ లేడు, ఆయనే నడిపారు.",
  "Urgent office pani ani cheppi bank staff car theesukunnaaru. Driver ledu, aayane nadipaaru.", 1, [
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
B("nagarwala_in", "కోడ్ సరిపోయింది. అతను కారు ఎక్కి, తనని పీఎం పంపిన కొరియర్ అని చెప్పుకున్నాడు.",
  "Code saripoyindhi. Athanu kaaru ekki, thanani PM pampina courier ani cheppukunnaadu.", 1, [
    S("the back of two men's heads inside a 1960s car, one at the wheel, one beside him",
      "the courier sits beside the cashier", "the round steering wheel, a dashboard clock, sunlight",
      "from the back seat, 28 mm lens", P="two Indian men of 1971 seen from behind, no faces")])
B("taxi", "సర్దార్ పటేల్ మార్గ్ దగ్గర, డబ్బు పెట్టెని ఒక టాక్సీలోకి మార్చారు.",
  "Sardar Patel Marg dhaggara, dabbu pettenu oka taxi loki maarchaaru.", 1, [
    S("a black-and-yellow Ambassador taxi parked under trees on a wide Delhi road, its boot lid down",
      "the money box has just been moved into the taxi", "dust on the road, a cycle rickshaw far away",
      "wide shot, 35 mm lens", P=NOBODY, label="TAXI", te="టాక్సీ"),
    F("ambassador taxi", PH["parl"], "pan_right")])
B("drive_off", "టాక్సీ కదిలింది. మల్హోత్రా మాత్రం, అది ఎటు వెళ్ళిందో చూస్తూ నిలబడ్డారు.",
  "Taxi kadhilindhi. Malhotra maathram, adhi etu vellindho choosthoo nilabaddaaru.", 1, [
    S("a man in a white shirt standing alone at the kerb of a wide Delhi road, seen from behind",
      "watching the taxi leave", "a parked white Ambassador, neem shadows, heat haze",
      "wide shot from behind, 35 mm lens", P=CASHIER)])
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
B("parlhouse", "అక్కడి నుంచి నేరుగా పార్లమెంట్ హౌస్‌కి. అక్కడ ప్రిన్సిపల్ సెక్రటరీ హక్సర్‌నే కలిశారు.",
  "Akkadi nunchi neruga Parliament House ki. Akkada principal secretary Haksar ne kalisaaru.", 1, [
    P(PH["parl"]+'#30', "zoom_out"),
    S("a long corridor of pale sandstone pillars inside Parliament House, a lone man walking fast",
      "the cashier hurrying to find the secretary", "polished floor, shafts of sunlight between pillars",
      "wide shot from behind, 28 mm lens", cue="హక్సర్")])
B("nocall", "కథ అడ్డం తిరిగింది. హక్సర్ జవాబు ఒక్కటే... మా వైపు నుంచి ఎవరూ ఫోన్ చేయలేదు.",
  "Katha addam thirigindhi. Haksar javaabu okkate... Maa vaipu nunchi evaroo phone cheyaledhu.", 1, [
    S("a man's hand gripping the back of a wooden chair in a high-ceilinged office, a closed door ahead",
      "the moment he learns there was no call", "a brass lamp, a file on a desk, light through tall windows",
      "close-up, 50 mm lens", L=DRAMA, G=G_NOIR, label="NO SUCH CALL", te="అలాంటి ఫోన్ లేదు",
      v=("a man's hand grips the back of a wooden chair in a tall old office, light through tall windows.",
         "the fingers tighten slowly on the chair, dust drifts in the window light.",
         "the hand stays still on the chair, the light stays steady to the end.",
         "locked camera, slow push in on the hand", "only the fingers and dust move",
         "a ceiling fan, distant footsteps"))], reveal=True)
B("doc_nocall", "ఏడాది తర్వాత ఫైనాన్స్ మినిస్టర్ సభలో ఆ సీన్‌ని ఇలా చెప్పారు.",
  "Edaadhi tharvaatha Finance Minister sabhalo aa scene ni ilaa cheppaaru.", 1,
  scene=DOC("Lok Sabha Debates, 30 May 1972: the Finance Minister's reply",
            "Lok Sabha Debates, 30 May 1972, archive.org: " + LS72, "NO PHONE WAS MADE",
            ["Then he came to Parliament House and met the officials from the Prime Minister's office; the Prime "
             "Minister was in Parliament.", "Then he was told that no phone was made from the Prime Minister's side."],
            "no phone was made from the Prime Minister's side"))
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
B("doc_police", "రెండు రోజుల తర్వాత, లోక్‌సభలో మంత్రి చదివిన స్టేట్‌మెంట్ ఆ సీన్‌ని ఇలా చెప్పింది.",
  "Rendu rojula tharvaatha, Lok Sabha lo manthri chadhivina statement aa scene ni ilaa cheppindhi.", 2,
  scene=DOC("Lok Sabha Debates, 26 May 1971", "Lok Sabha Debates, Series 5, Vol. 2 (1971), archive.org: " + LS71,
            "A FRAUD OF RS. 60 LAKHS",
            ["At about 2.30 P. M. Shri Malhotra accompanied by a police officer, came to the Parliament Street "
             "Police Station to report that he had fallen a victim to a fraud of Rs. 60 lakhs and the box "
             "containing the money had been shifted into a taxi at Sardar Patel Marg."],
            "the box containing the money had been shifted into a taxi"))
B("fir", "కానీ ఎఫ్ ఐ ఆర్ నాలుగున్నర వరకు రాయలేదు. ఎందుకని, తర్వాత ఒక ఎంపీ సభలో నిలదీశారు.",
  "Kaani FIR naalugunnara varaku raayaledhu. Endhukani, tharvaatha oka MP sabhalo niladheesaaru.", 2, [
    S("a blank police complaint register page with a fountain pen lying across it, a wall clock showing half past four",
      "the gap of two hours", "an inkpot, a rubber stamp, a ceiling fan shadow",
      "close-up, 50 mm lens", label="4:30 PM")])
B("hunt", "ఢిల్లీ పోలీసులు సిటీ మొత్తం జల్లెడ పట్టారు. టాక్సీలు, హోటళ్ళు, సత్రాలు.",
  "Delhi poleesulu city motham jalleda pattaaru. Taxilu, hotellu, sathraalu.", 2, [
    S("policemen on bicycles and on foot spreading out along a crowded old Delhi street at dusk",
      "the hunt for the taxi begins", "shop shutters, tongas, rickshaws, a red post box",
      "wide shot from behind, 28 mm lens", Sx="a crowded old Delhi bazaar street in 1971 near the old city "
      "walls, small shops, tongas and rickshaws", W=DUSK, L=NIGHTL, label="DELHI POLICE"),
    F("old delhi street", PH["parl"], "pan_left")])
B("eight", "ఎనిమిది గంటలు... అంతే. రాత్రి పదిన్నరకి, ఆ మనిషి పోలీసులకి అడ్డంగా దొరికిపోయాడు.",
  "Enimidhi gantalu... anthe. Raathri padhinnaraki, aa manishi poleesulaki addamgaa dhorikipoyaadu.", 2, [
    S("a dark corridor of a travellers' rest house at night, torch beams from policemen at a wooden door",
      "the police reach the stranger's room", "a bolted wooden door, a hanging lantern, slippers outside",
      "medium shot from behind the policemen, 35 mm lens", Sx=DHARAM, W=NIGHT, L=NIGHTL, G=G_NOIR,
      label="10:30 PM")], reveal=True)
B("praise", "ఢిల్లీ పోలీసులు ఆ రోజు అద్భుతమైన పని చేశారని, ప్రతిపక్ష ఎంపీ కూడా మెచ్చుకున్నారు.",
  "Delhi poleesulu aa roju adbhuthamaina pani chesaarani, prathipaksha MP koodaa mecchukunnaaru.", 2, [
    S("a Delhi police jeep of 1971 parked at night outside an old city gate, its headlights on",
      "the police at work through the night", "a police cap on the seat, a torch, a radio set",
      "wide shot, 28 mm lens", Sx="a road beside the old walls of Delhi in 1971", W=NIGHT, L=NIGHTL, G=G_NOIR,
      P=NOBODY, label="WONDERFUL JOB")])
B("dharam", "అతను పాత ఢిల్లీలో, ఢిల్లీ గేట్ దగ్గర ఉన్న ఒక పార్సీ ధర్మశాలలో ఉన్నాడు.",
  "Athanu paatha Delhi lo, Delhi Gate dhaggara unna oka Parsi dharmashaala lo unnaadu.", 2, [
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
B("friend", "తర్వాత అతను చెప్పిన ఒక ఫ్రెండ్ దగ్గర, ఇంకో రెండు వేల ఆరు వందలు దొరికాయి.",
  "Tharvaatha athanu cheppina oka friend dhaggara, inko rendu vela aaru vandhalu dhorikaayi.", 2, [
    S("a small cloth bag of folded hundred-rupee notes on a wooden table in a plain Delhi house",
      "the last bundle found", "a steel almirah, a calendar, a policeman's cap on the table",
      "close-up, 50 mm lens", Sx="a plain 1971 Delhi home", L=LAMP, P=NOBODY)])
B("suspend", "అదే సమయంలో, బ్యాంక్ మల్హోత్రాని సస్పెండ్ చేసింది. దర్యాప్తు కొనసాగింది.",
  "Adhe samayamlo, bank Malhotrani suspend chesindhi. Dharyaapthu konasaagindhi.", 2, [
    S("a bank officer's desk being cleared: a nameplate face down, keys handed over on a tray",
      "the cashier is suspended", "a ledger closed, a ring of keys on a steel tray",
      "close-up, 50 mm lens", Sx=BANK, L=TUBE, P=CASHIER, label="SUSPENDED", te="సస్పెన్షన్")])
B("who", "పేరు రుస్తుం సొహ్రాబ్ నాగర్‌వాలా. వయసు యాభై. కానీ అసలు ఎవరితను?",
  "Peru Rustom Sohrab Nagarwala. Vayasu yaabhai. Kaani asalu evarithanu?", 2, [
    S("a tall man's silhouette standing in a doorway at night, a walking stick in one hand",
      "the man behind the voice", "a bare bulb behind him, a long shadow on the floor",
      "medium wide shot, 35 mm lens, back light", Sx=DHARAM, L=DRAMA, G=G_NOIR, P=STRANGER,
      label="R. S. NAGARWALA")])
B("captain", "ఒకప్పుడు ఆర్మీలో కెప్టెన్. జపాన్‌లో ఇంగ్లీష్ కూడా నేర్పించాడని అంటారు. ఇదంతా ఒక ఎంపీ సభలో చెప్పిందే.",
  "Okappudu Army lo Captain. Japan lo English koodaa nerpinchaadani antaaru. Idhanthaa oka MP sabhalo cheppindhe.", 2, [
    S("an old army officer's peaked cap and a pair of captain's shoulder pips on a wooden shelf",
      "a past life in uniform", "a leather swagger stick, a faded photo frame turned to the wall",
      "close-up, 50 mm lens", Sx="a small bare room of 1971", L=LAMP, P=NOBODY, label="EX-ARMY CAPTAIN",
      te="మాజీ కెప్టెన్")])
B("mother", "అమ్మా, నేనేం చేస్తానో అడగొద్దు అని తన తల్లితో ఎప్పుడూ అనేవాడని చెబుతారు.",
  "Ammaa, nenem chesthaano adagoddhu ani thana thallitho eppudoo anevaadani chebuthaaru.", 2, [
    S("an old Bombay apartment window at dusk with a lace curtain, an empty rocking chair beside it",
      "a mother who never knew what her son did", "a framed picture turned away, a Parsi oil lamp",
      "medium shot, 35 mm lens", Sx="an old Parsi family flat in 1971 Bombay with wooden furniture", W=DUSK,
      L=LAMP, G=G_NOIR, P=NOBODY)])
B("check1", "ఒక్క రోజులో ఏం జరిగిందో, టైమ్ ప్రకారం ఒకసారి చూడండి.",
  "Okka rojulo em jarigindho, time prakaaram okasaari choodandi.", 2,
  scene=CHECK("24 MAY 1971", [("12:30 Rs 60 lakh leaves the vault", True, 0.4),
                              ("2:30 Police are told", True, 1.2), ("10:30 Arrest", True, 2.0)]))

# ================================================================ 3 THREE DAYS
CUR.update(S=COURT, W=STILL, L=TUBE, G=G_DOC, P=NOBODY)
B("confess", "నాగర్‌వాలా నేరం ఒప్పుకుంటానన్నాడు. అదీ మెజిస్ట్రేట్ ముందే, అరవై లక్షల కేస్‌లో.",
  "Nagarwala neram oppukuntaanannaadu. Adhee magistrate mundhe, aravai lakshala case lo.", 3, [
    S("a raised wooden magistrate's bench in an old court room, a closed file tied with red tape on it",
      "the accused offers to confess", "a ceiling fan, a brass bell, an inkpot",
      "wide shot, 28 mm lens, low angle", label="CONFESSION", te="నేరం ఒప్పుకోలు"),
    F("courtroom", PH["parl"], "zoom_in")])
B("mimic", "ఆ ఫోన్‌లో ప్రధాని గొంతుని, తనే మిమిక్ చేశానని ఒప్పుకున్నాడు.",
  "Aa phone lo Pradhaani gonthuni, thane mimic chesaanani oppukunnaadu.", 3, [
    S("a man's hand holding an old black telephone receiver close to his mouth in a dim room, seen from behind",
      "the confession: he says he imitated the voice", "the coiled cord, a cigarette tin, a dim lamp",
      "extreme close-up from behind, 85 mm lens", Sx=DHARAM, L=LAMP, G=G_NOIR, P=STRANGER)], reveal=True)
B("doc_mimic", "అతను ఒప్పుకున్న ఆ మాట కూడా, లోక్‌సభ రికార్డులో అలాగే ఉంది.",
  "Athanu oppukunna aa maata koodaa, Lok Sabha recordlo alaage undhi.", 3,
  scene=DOC("Lok Sabha Debates, 1971: Re: misappropriation of money from the State Bank of India, New Delhi",
            "Lok Sabha Debates, Series 5, Vol. 2 (1971), archive.org: " + LS71, "THE CONFESSION",
            ["The accused has made a confession that he has imitated the voice of the Prime Minister."],
            "he has imitated the voice of the Prime Minister"))
B("convicted", "మే ఇరవై ఏడు. డబ్బు పోయిన మూడో రోజే, అతనికి శిక్ష పడిపోయింది.",
  "May iravai edu. Dabbu poyina moodo roje, athaniki shiksha padipoyindhi.", 3, [
    S("a wooden gavel and an open judgment file on a court bench, a pen resting across the page",
      "the verdict three days later", "red tape, a stamp, a court seal shape without text",
      "close-up, 50 mm lens", L=DRAMA, label="27 MAY 1971")])
B("guilty", "నేరం ఒప్పుకుంటే చట్టం ప్రకారం వెంటనే శిక్ష వేయొచ్చు అని ప్రభుత్వం వైపు ఎంపీ వాదించారు.",
  "Neram oppukunte chattam prakaaram ventane shiksha veyocchu ani prabhuthvam vaipu MP vaadhinchaaru.", 3, [
    S("an open law book of the criminal procedure code on a lectern in a court room, a pair of spectacles on it",
      "the law that allowed it", "a brass lamp, a ribbon bookmark, dust",
      "close-up, 50 mm lens", L=LAMP, label="SECTION 251A")])
B("fouryears", "నాలుగేళ్ళ కఠిన కారాగార శిక్ష. కేస్ క్లోజ్ అయిపోయిందని అందరూ అనుకున్నారు.",
  "Naalugella katina kaaraagaara shiksha. Case close ayipoyindhani andharoo anukunnaaru.", 3, [
    S("an iron jail gate swinging shut in a whitewashed corridor, a single bulb above",
      "four years behind bars", "heavy iron bars, a padlock, a steel plate on the floor",
      "medium shot, 35 mm lens", Sx=JAIL, L=DRAMA, G=G_NOIR, label="4 YEARS", te="నాలుగేళ్ళు",
      v=("an iron jail gate in a whitewashed corridor lit by a single bulb.",
         "the bulb sways a little on its wire and the shadows of the bars move slowly on the wall.",
         "the bulb settles, the corridor stays still, the light stays steady to the end.",
         "locked camera, slow push in", "only the bulb and the bar shadows move", "a slow creak, distant echo"))])
B("timeline3", "మూడు రోజుల టైమ్‌లైన్ ఒకసారి చూడండి. ఇంత స్పీడ్ ఎప్పుడైనా విన్నారా?",
  "Moodu rojula timeline okasaari choodandi. Intha speed eppudainaa vinnaaraa?", 3,
  scene=CHECK("THREE DAYS", [("24 May: Rs 60 lakh gone", True, 0.6), ("25 May: before the magistrate", True, 1.8),
                             ("27 May: convicted", True, 3.0)]))
B("briefest", "కానీ పార్లమెంట్‌లో ఒక ఎంపీ అన్నారు... ఇది మన కోర్టుల చరిత్రలోనే అతి చిన్న ట్రయల్ అని.",
  "Kaani Parliament lo oka MP annaaru... Idhi mana kortula charithralone athi chinna trial ani.", 3, [
    S("the circular chamber of the Indian Lok Sabha in 1971 seen from the back benches, members standing",
      "an angry debate in parliament", "green benches, wooden desks, a raised speaker's chair far away",
      "wide shot, 24 mm lens", Sx=PARL + ", inside the Lok Sabha chamber with green benches", L=TUBE, P=MPS,
      label="LOK SABHA")])
B("question2", "ప్రశ్నలు అక్కడే మొదలయ్యాయి. అంత పెద్ద కేస్, మూడు రోజుల్లోనే ఎందుకు ముగిసింది?",
  "Prashnalu akkade modhalayyaayi. Antha peddha case, moodu rojullone endhuku mugisindhi?", 3, [
    S("a thick bundle of newspaper pages piled on a desk next to a teacup, the headlines blurred and unreadable",
      "the whole country is talking", "a teacup, spectacles, a newspaper stack",
      "close-up, 50 mm lens", Sx="a 1971 Indian living room table", L=SUN, P=NOBODY),
    F("newspaper", PH["parl"], "pan_left")])
B("fastest", "ఈ ట్రయల్ దేశ చరిత్రలోనే అతి వేగమైనవాటిలో ఒకటని, ఇప్పటికీ పుస్తకాలు రాస్తాయి.",
  "Ee trial dhesha charithralone athi vegamainavaatilo okatani, ippatikee pusthakaalu raasthaayi.", 3, [
    F("stopwatch", PH["parl"], "zoom_in")])
B("quick_q", "మోసగాడు దొరికాడు, డబ్బు దొరికింది. మరి ఇంకా అనుమానం ఎందుకు?",
  "Mosagaadu dhorikaadu, dabbu dhorikindhi. Mari inkaa anumaanam endhuku?", 3, [
    S("a single desk lamp lighting a closed case file with a question-shaped shadow of a bent pen across it",
      "a case closed too neatly", "red tape, a magnifying glass, an inkpot",
      "top-down shot, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR)])
B("appeal", "కానీ కథ ఇక్కడితో ఆగలేదు. నాగర్‌వాలా అప్పీల్ చేశాడు. పై కోర్టు ఆ శిక్షనే పక్కన పెట్టింది.",
  "Kaani katha ikkaditho aagaledhu. Nagarwala appeal chesaadu. Pai kortu aa shikshane pakkana pettindhi.", 3, [
    S("a sessions court file with its red tape untied, one sheet lifted, a stamp beside it",
      "the conviction is set aside", "an inkpot, a judge's pen, a brass paperweight",
      "top-down shot, 50 mm lens", label="CONVICTION SET ASIDE", te="శిక్ష రద్దు")], reveal=True)
B("remand", "కారణం, అతనికి ఆలోచించుకునే టైమ్ ఇవ్వలేదని. కేస్ మళ్ళీ మొదటికి వచ్చింది.",
  "Kaaranam, athaniki aalochinchukune time ivvaledhani. Case malli modhatiki vacchindhi.", 3, [
    S("a court clerk's hands carrying a tall pile of files back into a record room",
      "the case goes back for a new trial", "steel shelves, red tape bundles, a dusty floor",
      "medium shot from behind, 35 mm lens", Sx=ARCHIVE, L=LAMP,
      P="an Indian court clerk of 1971 in a white shirt seen from behind, no face")])
B("judge", "జడ్జి మాత్రం ఒక మాట స్పష్టంగా రాశారు. ఒప్పుకోలు నిజమా కాదా, నేను చెప్పను.",
  "Judge maathram oka maata spashtamgaa raasaaru. Oppukolu nijamaa kaadhaa, nenu cheppanu.", 3, [
    S("a judge's pen resting on a half-written page of a typed judgment, a court seal shape without text",
      "a careful line in the judgment", "a brass paperweight, red tape, a desk lamp",
      "top-down shot, 50 mm lens", L=LAMP)])
B("criminal", "శిక్ష ఖాయం అయ్యేవరకు అతన్ని నేరస్థుడు అనను అని, చవాన్ సభలో అన్నారు.",
  "Shiksha khaayam ayyevaraku athanni nerasthudu ananu ani, Chavan sabhalo annaaru.", 3, [
    S("a minister's hand resting on a stack of papers on a polished parliament desk, a microphone stalk",
      "careful words in parliament", "a glass of water, spectacles, a fountain pen",
      "close-up, 50 mm lens", Sx=PARL + ", inside the Lok Sabha chamber", P=NOBODY)])
B("doc_remand", "ఏడాది తర్వాత, ఫైనాన్స్ మినిస్టర్ పార్లమెంట్‌లో ఇదే విషయం చెప్పారు.",
  "Edaadhi tharvaatha, Finance Minister Parliament lo idhe vishayam cheppaaru.", 3,
  scene=DOC("Lok Sabha Debates, 30 May 1972: the Finance Minister's reply",
            "Lok Sabha Debates, 30 May 1972, archive.org: " + LS72, "RETRIAL",
            ["On the basis of the confession, he was first convicted. Then, he went in appeal to the higher court. "
             "The higher Court set aside the conviction and remanded the case for retrial."],
            "The higher Court set aside the conviction"))
B("memo", "ట్రయల్ ఫైల్ నుంచి ఒక ముఖ్యమైన మెమో మాయమైందని కూడా ఒక ఎంపీ సభలో ఆరోపించారు.",
  "Trial file nunchi oka mukhyamaina memo maayamaindhani koodaa oka MP sabhalo aaropinchaaru.", 3, [
    S("a court file tied with red tape with one page torn out, the stub of the torn sheet still in the binding",
      "a missing memo", "an empty space in the file, a pin, dust",
      "close-up, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR, label="MEMO MISSING", te="మాయమైన మెమో")])
B("retract", "జైల్లో ఉన్నప్పుడు, తను ముందు చెప్పినదానికి వేరే కథలు కొంతమందికి చెప్పాడని ఎంపీలు అన్నారు.",
  "Jaillo unnappudu, thanu mundhu cheppinadhaaniki vere kathalu konthamandhiki cheppaadani MPlu annaaru.", 3, [
    S("a sheet of handwritten letter paper and an old fountain pen on a steel jail plate by a cell's bars",
      "a letter written from a jail cell", "a tin mug, a bar shadow across the paper, a single bulb",
      "close-up, 50 mm lens", Sx=JAIL, L=DRAMA, G=G_NOIR)])

# ================================================================ 4 TWO DEATHS
CUR.update(S=ROAD, W=NIGHT, L=NIGHTL, G=G_NOIR, P=NOBODY)
B("kashyap", "యువ పోలీస్ ఆఫీసర్ డి. కె. కశ్యప్, ఈ అరవై లక్షల కేస్ మొత్తం దర్యాప్తు చేశారు.",
  "Yuva police officer D. K. Kashyap, ee aravai lakshala case motham dharyaapthu chesaaru.", 4, [
    S("a young police officer's khaki peaked cap and a case file on the seat of a parked car",
      "the investigating officer's things", "a leather belt, a notebook, a pen clipped to the file",
      "close-up, 50 mm lens", Sx="inside a 1971 Indian car parked at night", L=LAMP, label="D. K. KASHYAP")])
B("promoted", "కేస్ తర్వాత ఆయనకి ఒక్కసారిగా ప్రమోషన్ వచ్చిందని, ఒక ఎంపీ సభలో చెప్పారు.",
  "Case tharvaatha aayanaki okkasaarigaa promotion vacchindhani, oka MP sabhalo cheppaaru.", 4, [
    S("a new pair of police officer's shoulder badges in a small open box on a desk",
      "a quick promotion", "a khaki cap, a pen, a framed certificate without text",
      "close-up, 50 mm lens", Sx="a 1971 Delhi police office", L=TUBE, G=G_DOC)])
B("accident", "నవంబర్ నెలలో, ఆయన కారు ఒక యాక్సిడెంట్‌లో ఢీకొంది. ఆయన చనిపోయారు.",
  "November nelalo, aayana kaaru oka accident lo dheekondhi. Aayana chanipoyaaru.", 4, [
    S("a dark empty two-lane highway at night with white-painted tree trunks on both sides",
      "the road of the accident, empty afterwards", "a milestone, open fields, a broken branch on the road",
      "wide shot, 28 mm lens, low angle", label="NOVEMBER 1971",
      v=("a dark empty two-lane Indian highway at night, tree trunks painted white on both sides.",
         "a thin mist drifts slowly across the road in the faint light.",
         "the mist thins, the road stays empty and still, the light stays steady to the end.",
         "locked camera, very slow push in", "only the mist moves", "crickets, distant wind"))], reveal=True)
B("map_mathura", "ఆ యాక్సిడెంట్ జరిగింది ఢిల్లీకి దూరంగా, మథుర దగ్గర.",
  "Aa accident jarigindhi Delhiki dhooramgaa, Mathura dhaggara.", 4,
  scene=MAP([(SANSAD, "NEW DELHI", 0.4), (MATHURA, "MATHURA", 2.0)], [SANSAD, MATHURA],
            routes=[(SANSAD, MATHURA, 2.2)]))
CUR.update(S=HOSP, W=STILL, L=TUBE, G=G_DOC, P=NOBODY)
B("family", "కారులో ఆయన భార్య, పిల్లలు కూడా ఉన్నారని ఒక ఎంపీ సభలో చెప్పారు.",
  "Kaarulo aayana bhaarya, pillalu koodaa unnaarani oka MP sabhalo cheppaaru.", 4, [
    F("night highway", PH["parl"], "pan_left"),
    S("a small child's sandal lying alone on the gravel edge of a night road",
      "a family was in the car", "gravel, a white-painted tree trunk, dew",
      "close-up, 50 mm lens", cue="పిల్లలు")])
B("papers", "ఆయన చనిపోయిన రోజు ఇంట్లోంచి పేపర్లు తీసుకెళ్ళారని కూడా అదే ఎంపీ ఆరోపించారు.",
  "Aayana chanipoyina roju intlonchi paperlu theesukellaarani koodaa adhe MP aaropinchaaru.", 4, [
    S("an empty study table in a small house, the drawers pulled open and empty, a lamp still on",
      "papers taken away", "an empty file cover, a pen stand, dust marks where files lay",
      "medium shot, 35 mm lens", Sx="a small 1971 Delhi house at night", L=LAMP, G=G_NOIR)])
B("coincidence", "అది కేవలం యాదృచ్ఛికం అని ఒకరు. పోస్ట్‌మార్టమ్ ఎందుకు చేయలేదని ఇంకొకరు. ఏది నిజం?",
  "Adhi kevalam yaadhruchchikam ani okaru. Post-mortem endhuku cheyaledhani inkokaru. Edhi nijam?", 4, [
    S("two groups of politicians in a parliament corridor facing each other, both seen from far behind",
      "two sides of the same question", "pale pillars, shafts of light, files under arms",
      "wide shot, 28 mm lens", Sx=PARL, W=STILL, L=TUBE, G=G_DOC, P=MPS)])
B("ill", "అటు జైల్లో ఉన్న నాగర్‌వాలాకి, సెప్టెంబర్ పది నుంచి గుండె నొప్పి మొదలైంది.",
  "Atu jaillo unna Nagarwalaki, September padhi nunchi gunde noppi modhalaindhi.", 4, [
    S("an iron hospital bed with white sheets by a window with green shutters, a steel drip stand beside it",
      "a sick prisoner in a government hospital", "a steel tumbler, a medicine chart, a ceiling fan",
      "wide shot, 28 mm lens", label="HEART PATIENT", te="గుండె జబ్బు"),
    F("hospital corridor", PH["parl"], "pan_right")])
B("irwin", "నెలల తరబడి అతనికి జైలు హాస్పిటల్ కాదు, ఇర్విన్ హాస్పిటల్‌లో ట్రీట్‌మెంట్ జరిగింది.",
  "Nelala tharabadi athaniki jail hospital kaadhu, Irwin hospital lo treatment jarigindhi.", 4, [
    S("a long government hospital corridor with green shutters and iron benches, a policeman's chair by a door",
      "a prisoner under treatment", "a steel stretcher, a ceiling fan, a nurse's trolley",
      "wide shot, 28 mm lens", P="a Delhi policeman of 1971 sitting far away, seen from the side, no clear face")])
B("pant", "చివర్లో జి. బి. పంత్ హాస్పిటల్, కరోనరీ కేర్ యూనిట్. భోజనం చేస్తుంటే కుప్పకూలిపోయాడు.",
  "Chivarlo G. B. Pant hospital, coronary care unit. Bhojanam chesthunte kuppakoolipoyaadu.", 4, [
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
B("never_end", "అంటే, అతని రీట్రయల్ ఎప్పటికీ పూర్తి కాలేదు. కోర్టులో కథ అక్కడే ఆగిపోయింది.",
  "Ante, athani retrial eppatikee poorthi kaaledhu. Kortulo katha akkade aagipoyindhi.", 4, [
    S("an empty court dock with a wooden rail, a ceiling fan turning slowly above, dust in the light",
      "the trial that never finished", "a closed file on the bench, a clock stopped",
      "wide shot, 28 mm lens", Sx=COURT, L=TUBE, G=G_NOIR, label="TRIAL NEVER ENDED", te="ముగియని విచారణ")])
B("doc_death", "లోక్‌సభలో ఒక ఎంపీ, నాగర్‌వాలా చివరి రోజుల్ని ఇలా వివరించారు.",
  "Lok Sabha lo oka MP, Nagarwala chivari rojulni ilaa vivarinchaaru.", 4,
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
    P(PH["parl"]+'#45', "pan_left")])
B("guessing", "ఏడాదిగా దేశం మొత్తం ఊహించుకుంటూనే ఉంది అని ఎంపీ జ్యోతిర్మయ్ బసు చర్చ మొదలుపెట్టారు.",
  "Edaadhigaa dhesham motham oohinchukuntoone undhi ani MP Jyotirmoy Bosu charcha modhalupettaaru.", 5, [
    S("a member of parliament standing at his desk with papers raised, seen from far behind the benches",
      "the debate opens", "green benches, a microphone stalk, a wall clock",
      "wide shot from behind, 28 mm lens", Sx=PARL + ", inside the Lok Sabha chamber with green benches")])
B("mody", "ఒక క్యాషియర్ ఒక్క ఫోన్‌కి ఇంత డబ్బు ఇవ్వడం మామూలు విషయం కాదు. ఎలా ఇచ్చారు?",
  "Oka cashier okka phone ki intha dabbu ivvadam maamoolu vishayam kaadhu. Elaa icchaaru?", 5, [
    S("a black rotary telephone alone on an empty bank desk under a hanging lamp",
      "the question everyone asked", "a ledger, a cash stamp, dust",
      "close-up, 50 mm lens", Sx=BANK, L=LAMP, G=G_NOIR, P=NOBODY)])
B("ledger", "అరవై లక్షలు అసలు స్ట్రాంగ్ రూమ్ లెడ్జర్‌లో రాశారా? అది కూడా చెక్ చేయమని డిమాండ్ వచ్చింది.",
  "Aravai lakshalu asalu strong room ledger lo raasaaraa? Adhi koodaa check cheyamani demand vacchindhi.", 5, [
    S("a thick strong-room register open on a steel desk, columns of handwritten entries blurred, a lamp",
      "the register nobody showed", "a steel ruler, a rubber stamp, an inkpot",
      "top-down shot, 50 mm lens", Sx=VAULT, L=LAMP, G=G_NOIR, P=NOBODY, label="VAULT REGISTER")])
B("defective", "ఇంకో ఎంపీ అన్నారు... నాగర్‌వాలా గొంతే సరిగ్గా లేదు, కాలికి దెబ్బ. అతను ఎవరి గొంతూ మిమిక్ చేయలేడు.",
  "Inko MP annaaru... Nagarwala gonthe sariggaa ledhu, kaaliki dhebba. Athanu evari gonthoo mimic cheyaledu.",
  5, [
    S("a wooden walking stick leaning against a steel cot in a jail cell, a shadow of bars on the wall",
      "a man with an injured leg", "a tin mug, a folded blanket, a single bulb",
      "medium close-up, 50 mm lens", Sx=JAIL, L=DRAMA, G=G_NOIR, P=NOBODY, label="DEFECTIVE VOICE",
      te="సరిగ్గా లేని గొంతు")], reveal=True)
B("skull", "ఇంకో ఎంపీ ప్రకారం, ఒక యాక్సిడెంట్‌లో అతని పుర్రె పగిలి, మాట కూడా సరిగ్గా రాలేదు.",
  "Inko MP prakaaram, oka accident lo athani purre pagili, maata koodaa sariggaa raaledhu.", 5, [
    S("an old X-ray film of a human skull clipped to a light box in a dim doctor's room",
      "the old injury", "a stethoscope on the desk, a medical file, a lamp",
      "close-up, 50 mm lens", Sx="a 1970s Indian doctor's room", L=LAMP, G=G_NOIR, P=NOBODY)])
B("trunk62", "డబ్బు పెట్టె బరువు దాదాపు అరవై రెండు కిలోలు అని కూడా ఆయన అన్నారు. అంటే, ఒక మనిషంత బరువు.",
  "Dabbu pette baruvu dhaadhaapu aravai rendu kilolu ani koodaa aayana annaaru. Ante, oka manishantha baruvu.", 5, [
    S("a large dark steel trunk on an old platform weighing scale, the needle pointing high",
      "the weight of sixty lakh in notes", "a brass weight, a steel latch, a dusty floor",
      "medium shot, 35 mm lens", Sx=VAULT, L=LAMP, G=G_NOIR, P=NOBODY, label="62 KG")])
B("doc_mp", "పార్లమెంట్ రికార్డులో ఆ ఎంపీ మాటలు, ఇలాగే ఉన్నాయి.",
  "Parliament recordlo aa MP maatalu, ilaage unnaayi.", 5,
  scene=DOC("Lok Sabha Debates, 30 May 1972: Shri Jyotirmoy Bosu",
            "Lok Sabha Debates, 30 May 1972, archive.org: " + LS72, "COULD HE MIMIC?",
            ["He was physically handicapped; he had a defective voice and an injured leg. He was never capable of "
             "imitating anybody's voice."],
            "He was never capable of imitating anybody's voice."))
B("mahajan", "ప్రభుత్వం వైపు ఎంపీ మాత్రం సింపుల్‌గా అన్నారు. ఒకడు మోసం చేశాడు, దొరికాడు, అంతే.",
  "Prabhuthvam vaipu MP maathram simple gaa annaaru. Okadu mosam chesaadu, dhorikaadu, anthe.", 5, [
    S("a member of parliament waving a sheet of paper while speaking, seen from behind in a crowded chamber",
      "the other side of the debate", "green benches, raised hands, a microphone",
      "medium shot from behind, 35 mm lens", Sx=PARL + ", inside the Lok Sabha chamber with green benches")])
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
B("nair_tape", "బంగ్లాదేశ్ పనులకి డబ్బుకి ఏ కొరతా లేదని, నాయర్ ఒక టేప్ ఇంటర్వ్యూలో అన్నారట.",
  "Bangladesh panulaki dabbuki e korathaa ledhani, Nair oka tape interview lo annaarata.", 5, [
    S("an old cassette tape lying beside a notebook with handwritten notes blurred, a pen across it",
      "a recorded denial", "a desk lamp, a cup of tea, dust",
      "close-up, 50 mm lens", Sx="a writer's study of the 1990s in Delhi, bookshelves", L=LAMP, P=NOBODY)])
B("newgov", "నైంటీన్ సెవెంటీ సెవెన్‌లో ఢిల్లీలో ప్రభుత్వం మారింది. ఈ కేస్ ఫైల్ మళ్ళీ తెరుచుకుంది.",
  "Nineteen seventy seven lo Delhi lo prabhuthvam maarindhi. Ee case file malli therchukundhi.", 5, [
    S("a dusty old file tied with red cloth tape being untied by two hands under a desk lamp",
      "the old file reopened", "dust rising, a steel shelf behind, a stamp",
      "close-up, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR, P="hands of an Indian clerk only, no face",
      label="1977")])
B("commission", "కొత్త ప్రభుత్వం, జస్టిస్ పి. జగన్మోహన్ రెడ్డి నాయకత్వంలో, ఒక ఎంక్వైరీ కమిషన్ వేసింది.",
  "Kotha prabhuthvam, Justice P. Jaganmohan Reddy naayakathvamlo, oka enquiry commission vesindhi.", 5, [
    S("a long wooden inquiry table with stacks of files, empty chairs and a single nameplate turned away",
      "the inquiry begins", "water glasses, a stenographer's typewriter, tall windows",
      "wide shot, 28 mm lens", Sx="a 1977 government inquiry hall in New Delhi with tall windows", L=SUN,
      P=NOBODY, label="REDDY COMMISSION", te="రెడ్డి కమిషన్")])
B("telugu_judge", "ఈ జస్టిస్ పి. జగన్మోహన్ రెడ్డి గారు, అంతకుముందు సుప్రీం కోర్టు జడ్జిగా పనిచేశారు.",
  "Ee Justice P. Jaganmohan Reddy gaaru, anthakumundhu Supreme Court judge gaa panichesaaru.", 5, [
    P(PH["parl"]+'#60', "zoom_in")])
B("doc_cm", "కమిషన్ రిపోర్ట్ ఏం చెప్పిందో, అప్పటి ఒక మ్యాగజైన్ ఇలా రాసింది.",
  "Commission report em cheppindho, appati oka magazine ilaa raasindhi.", 5,
  scene=DOC("The Competition Master: Nagarwala Fraud Report",
            "The Competition Master, archive.org: " + CM, "DARK SPOTS",
            ["The Commission's report, which is now with the Government, says that though the possibility of "
             "unaccounted money being kept in the bank could not be ruled out, there was no evidence to show that "
             "the money belonged to Mrs Indira Gandhi"],
            "there was no evidence to show that the money belonged to Mrs Indira Gandhi"))
B("hamper", "కేస్ త్వరగా ముగించండి అని, పీఎం సెక్రటేరియట్ ఆఫీసర్లు కొందరు పోలీసులకి చెప్పారట. కమిషన్ రాసింది.",
  "Case thvaragaa muginchandi ani, PM secretariat officerlu kondharu poleesulaki cheppaarata. Commission raasindhi.",
  5, [
    S("a telephone receiver held to an ear in a high-ceilinged government office, seen from behind, files piled up",
      "a call to hurry the case", "tall windows, a brass lamp, red tape bundles",
      "medium shot from behind, 35 mm lens", Sx="a 1971 New Delhi government office with tall windows", L=TUBE,
      G=G_DOC, P="an Indian officer of 1971 in a white shirt seen from behind, no face", label="FINISH IT FAST",
      te="త్వరగా ముగించండి")])
B("deposed", "మొరార్జీ దేశాయ్, ఇందిరా గాంధీ, ఇద్దరూ ఆ కమిషన్ ముందుకు వచ్చి సాక్ష్యం చెప్పారు.",
  "Morarji Desai, Indira Gandhi, iddharoo aa commission mundhuku vacchi saakshyam cheppaaru.", 5, [
    S("a witness chair beside a long inquiry table, a glass of water and a microphone in front of it",
      "two leaders before the commission", "stacks of files, a stenographer's typewriter, tall windows",
      "medium shot, 35 mm lens", Sx="a 1977 government inquiry hall in New Delhi with tall windows", L=SUN,
      P=NOBODY)])
B("secretuse", "ఒక్క మాటలో, ఆ డబ్బు బ్యాంకుదే, ఏదో సీక్రెట్ అవసరానికి తీశారు అని కమిషన్ చెప్పింది.",
  "Okka maatalo, aa dabbu bankudhe, edho secret avasaraaniki theesaaru ani commission cheppindhi.", 5, [
    S("a single bundle of hundred-rupee notes on an empty steel vault shelf, the rest of the shelf bare",
      "the bank's own money", "string ties, a steel tag without writing, dust",
      "close-up, 50 mm lens", Sx=VAULT, L=LAMP, G=G_NOIR, P=NOBODY)])
B("before", "అసలు ట్విస్ట్ ఇక్కడే. మల్హోత్రా ఇలాంటి లావాదేవీలు ఇంతకుముందు కూడా చేశారని తేలింది.",
  "Asalu twist ikkade. Malhotra ilaanti laavaadhevilu inthakumundhu koodaa chesaarani thelindhi.", 5, [
    S("a thick old cash ledger open on a desk, several pages marked with small paper slips",
      "earlier transactions like this one", "a magnifying glass, red pencil ticks, a desk lamp",
      "top-down shot, 50 mm lens", Sx=ARCHIVE, L=LAMP, G=G_NOIR, P=NOBODY)], reveal=True)
B("practice", "ఇలా బ్యాంకు డబ్బు బయటికి వెళ్ళే అలవాటు, ఈ కేస్ కంటే ముందే ఉంది. అది కూడా తేలింది.",
  "Ilaa bank dabbu bayatiki velle alavaatu, ee case kante mundhe undhi. Adhi koodaa thelindhi.", 5, [
    S("a row of old steel cash trunks along a vault wall, some with their lids open and empty",
      "it had happened before", "steel racks, dust, a single hanging bulb",
      "wide shot, 28 mm lens", Sx=VAULT, L=LAMP, G=G_NOIR, P=NOBODY)])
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
B("books", "యాభై ఏళ్ళ తర్వాత కూడా, ఈ కేస్ మీద కొత్త పుస్తకాలు వస్తూనే ఉన్నాయి.",
  "Yaabhai ella tharvaatha koodaa, ee case meedha kotha pusthakaalu vasthoone unnaayi.", 6, [
    F("old books", PH["parl"], "pan_left")])
B("pieces", "మల్హోత్రా, నాగర్‌వాలా, కశ్యప్... ముగ్గురి కథల్లోనూ, ఒక్కో ముక్క ఇప్పటికీ దొరకలేదు.",
  "Malhotra, Nagarwala, Kashyap... mugguri kathallonoo, okko mukka ippatikee dhorakaledhu.", 6,
  scene=CHECK("STILL MISSING", [("Who made the call?", False, 0.8), ("Whose money was it?", False, 2.0),
                                ("Why did two men die so soon?", False, 3.2)]))
B("lesson", "కానీ ఆ కేస్ నేర్పిన పాఠం మాత్రం సింపుల్. ఒక పెద్ద పేరు, ఒక ఫోన్ కాల్, ఒక హడావిడి.",
  "Kaani aa case nerpina paatam maathram simple. Oka peddha peru, oka phone call, oka hadaavidi.", 6, [
    S("a 1971 rotary telephone and a modern-looking plain smartphone shape side by side as dark silhouettes",
      "the same trick across fifty years", "a single beam of light between them",
      "medium shot, 50 mm lens", Sx="a plain dark table", avoid=AVOID.replace("smartphones, ", ""),
      label="SAME TRICK", te="అదే ట్రిక్")])
B("repeat", "అప్పుడు ల్యాండ్‌లైన్, ఇప్పుడు మొబైల్. ట్రిక్ మాత్రం మారలేదు. పెద్ద పేరు, అర్జెంట్, సీక్రెట్.",
  "Appudu landline, ippudu mobile. Trick maathram maaraledhu. Peddha peru, urgent, secret.", 6,
  scene=CHECK("THE SAME TRICK", [("A big name", False, 1.6), ("Hurry", False, 2.4), ("Keep it secret", False, 3.2)]))
B("today", "ఈ రోజు కూడా ఎవరైనా ఫోన్‌లో పెద్ద పేరు చెప్పి డబ్బు అడిగితే, ఒక్క నిమిషం ఆగండి.",
  "Ee roju koodaa evarainaa phone lo peddha peru cheppi dabbu adigithe, okka nimisham aagandi.", 6, [
    S("a hand resting flat on a closed phone on a kitchen table, a cup of tea beside it, morning light",
      "the pause before acting", "a steel tumbler, a newspaper, a calendar",
      "close-up, 50 mm lens", Sx="a modern Hyderabad kitchen table", L=SUN, G=G_DOC,
      P="a hand of an Indian adult only, no face", avoid=AVOID.replace("smartphones, ", ""))])
B("callback", "ఫోన్ పెట్టేసి, ఆ ఆఫీస్ అసలు నంబర్‌కి మీరే తిరిగి ఫోన్ చేసి చెక్ చేసుకోండి.",
  "Phone pettesi, aa office asalu number ki meere thirigi phone chesi check chesukondi.", 6, [
    F("phone call", PH["parl"], "pan_right")])
B("otp", "ఫోన్‌లో ఎవరు ఓటీపీ, పిన్, పాస్‌వర్డ్ అడిగినా, పేరు ఎంత పెద్దదైనా, చెప్పకండి.",
  "Phone lo evaru OTP, PIN, password adiginaa, peru entha peddhadhainaa, cheppakandi.", 6, [
    S("a hand turning a phone face down on a table, a calendar and a steel tumbler nearby, morning light",
      "saying no to the caller", "a newspaper, a cup of tea, a window",
      "close-up, 50 mm lens", Sx="a modern Hyderabad kitchen table", L=SUN, G=G_DOC,
      P="a hand of an Indian adult only, no face", avoid=AVOID.replace("smartphones, ", ""),
      label="NEVER SHARE OTP", te="ఓటీపీ చెప్పొద్దు")])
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
B("thought", "పెద్ద పేరు ఉన్న గొంతుకి భయపడటం సహజం. కానీ ఒక్క నిమిషం ఆగితే, మన డబ్బు మనకే ఉంటుంది.",
  "Peddha peru unna gonthuki bhayapadatam sahajam. Kaani okka nimisham aagithe, mana dabbu manake untundhi.", 6, [
    S("the black rotary telephone on a desk at dawn, the receiver resting safely on its cradle",
      "the phone that is not answered in a hurry", "first light through a window, a closed ledger",
      "close-up, 50 mm lens", Sx=BANK, L=SUN, G=G_DOC)])
B("subscribe", "చరిత్ర దాచిన ఇలాంటి నిజమైన కేసుల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Charithra dhaachina ilaanti nijamaina kesula kosam, subscribe chesukondi.", 6, [
    P(PH["parl"]+'#25', "zoom_out")])


# ================================================================ PROOF TABLE
def C(claim, keys, status, sources, quote):
    return {"claim": claim, "beats": [K[k] for k in keys], "status": status, "sources": sources, "quote": quote}


claims = [
    C("At about 12.30 pm on 24 May 1971 V. P. Malhotra, Chief Cashier of SBI Parliament Street, took Rs 60 lakh in "
      "hundred-rupee notes out of the currency chest.",
      ["ring", "doc_ls", "cashier", "chest", "check1", "notes"], "fact", [LS71, NG],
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
      ["female", "courier", "voucher", "doc_raw", "orders"], "fact", [RAW, AGE],
      "Thereafter, a female voice purporting to be that of Indira Gandhi, Prime Minister of India, told him to "
      "bring the money out of bank himself and hand over to a courier who should be recognized by the exchange of "
      "code words divulged to Malhotra."),
    C("Malhotra told colleagues the money was needed for some large payment and that the voucher would follow; he "
      "took the bank's staff car, drove it himself and met a person a short distance away who sat with him in the "
      "car.",
      ["payment", "car", "boxcar", "map_route", "nagarwala_in"], "fact", [LS71, DC],
      "Shri Malhotra told them that the money was needed for making some large payment."),
    C("Malhotra was met near Bible House on Parliament Street by R. S. Nagarwala, who said he was the courier sent "
      "by the Prime Minister and gave the code words; Malhotra handed over the money.",
      ["bible", "nagarwala_in"], "fact", [RAW, NG],
      "Malhotra met by R,S. Nagarwala near Bible House on Parliament Street. Nagarwala introduced himself to be the "
      "courier sent by the Prime Minister."),
    C("The box with the money was shifted into a taxi at Sardar Patel Marg, and Nagarwala disappeared in that taxi "
      "with the money.",
      ["taxi", "gone", "doc_police", "drive_off"], "fact", [LS71, LS72, NG],
      "the box containing the money had been shifted into a taxi at Sardar Patel Marg."),
    C("Malhotra went to the Prime Minister's house, was told she was in Parliament, went to Parliament House, met P. "
      "N. Haksar and was told no such demand had been made.",
      ["pmhouse", "parlhouse", "nocall", "turn", "doc_nocall"], "fact", [RAW, TRIB, NG],
      "he went to the Parliament House where he met P.N, Haksar, her Principal Secretary"),
    C("At about 2.30 pm Malhotra, with a police officer, reported the Rs 60 lakh fraud at Parliament Street police "
      "station.",
      ["station", "doc_police", "check1"], "fact", [LS71, NG],
      "At about 2.30 P. M. Shri Malhotra accompanied by a police officer, came to the Parliament Street Police "
      "Station to report that he had fallen a victim to a fraud of Rs. 60 lakhs"),
    C("By about 10.30 pm the same day Rustom Sohrab Nagarwala was arrested and the entire amount except Rs 5,700 was "
      "recovered; the Finance Minister later said it took eight hours.",
      ["hunt", "eight", "recovered", "check1", "who", "friend", "suspend"], "fact", [LS71, LS72, DC],
      "the entire amount, with the exception of a sum of Rs. 5,700 is reported to have been recovered from one Shri "
      "Rustam Sohrab Nagarwala who has been arrested by the police."),
    C("Nagarwala was arrested from a Parsi dharamshala near Delhi Gate; the money was recovered from his friend's house "
      "in Defence Colony.",
      ["dharam", "map_catch"], "fact", [RAW, NG],
      "Nagarwala was immediately arrested from a Parsee Dharamshala near Delhi Gate and the entire amount was "
      "recovered from his friends house in Defence Colony."),
    C("In the 1972 debate an MP described Nagarwala as a man of 50 and an ex-British Indian Army captain who had taught "
      "English at Nagoya University in Japan.",
      ["who", "captain", "mother"], "legend", [LS72, NG],
      "a man of 50, an ex-British Indian Army captain"),
    C("Nagarwala confessed that he had imitated the voice of the Prime Minister.",
      ["confess", "mimic", "doc_mimic"], "fact", [LS71, DC],
      "The accused has made a confession that he has imitated the voice of the Prime Minister."),
    C("He was produced before the magistrate on 25 May, his confession was recorded and he was convicted on 27 May "
      "1971, three days after the theft.",
      ["confess", "convicted", "timeline3"], "fact", [LS72, NG],
      "On 27th, he was convicted."),
    C("He was sentenced to four years' rigorous imprisonment after he confessed.",
      ["fouryears"], "fact", [CM93, DC, NG],
      "He was sentenced to four years' rigorous imprisonment after he confessed to the crime."),
    C("An MP in Parliament called it the briefest trial in the history of the courts; the trial has been called one "
      "of the fastest in the country's history.",
      ["briefest", "question2", "fastest"], "fact", [LS72, TRIB],
      "One hon. member said, this is the briefest trial in the history of courts."),
    C("On appeal the higher court set aside the conviction and remanded the case for retrial, because he had not been "
      "given enough time.",
      ["appeal", "remand", "doc_remand", "judge", "never_end"], "fact", [LS72, NG],
      "The higher Court set aside the conviction and remanded the case for retrial."),
    C("MPs said Nagarwala had later told people a different story in interviews and letters; the minister said there "
      "were two stories.",
      ["retract", "criminal"], "fact", [LS72, AGE],
      "So, the fact is, there are two stories."),
    C("The investigating officer D. K. Kashyap died in a car accident in November 1971, near Mathura; an MP said his "
      "wife and children were with him in the car, and others asked why no post-mortem was done.",
      ["kashyap", "accident", "family", "coincidence", "map_mathura"], "fact", [LS72, NG, TRIB],
      "When the car of Shri Kashyap collided with"),
    C("Nagarwala first complained of pain on 10 September 1971, was treated in Irwin Hospital and at the end in the "
      "coronary care unit of G. B. Pant Hospital, where he collapsed at lunch and died on 2 March 1972; the official "
      "cause was a heart attack.",
      ["ill", "irwin", "pant", "march2", "doc_death", "heart"], "fact", [LS72, DC, NG],
      "There unfortunately, he collapsed while taking his lunch."),
    C("On 30 May 1972 the Lok Sabha discussed the payment of Rs 60 lakh to Nagarwala; the Finance Minister Y. B. "
      "Chavan called the taking of Rs 60 lakh 'very unprecedented and something very fantastic'.",
      ["debate", "chavan", "mody", "guessing", "mahajan"], "fact", [LS72, LS71, TRIB],
      "it was something very unprecedented and something very fantastic"),
    C("In the 1972 debate MPs said Nagarwala had a defective voice and an injured leg and could not imitate anybody's "
      "voice, and that the trunk of currency weighed about 62 kg; the Reddy Commission later also doubted that he "
      "could mimic anyone.",
      ["defective", "trunk62", "doc_mp", "check2", "skull", "ledger", "memo", "fir", "promoted", "papers"], "disputed", [LS72, AGE, NG],
      "He was never capable of imitating anybody's voice."),
    C("Unconfirmed press reports said the money was withdrawn for R&AW's Bangladesh operations; R&AW's R. N. Kao and "
      "K. Sankaran Nair denied any involvement, the author of Mission R&AW writes.",
      ["raw_claim", "kao", "nair_tape"], "legend", [RAW, NG],
      "Both emphatically denied that R&AW was ever involved in this case"),
    C("After 1977 the Justice P. Jaganmohan Reddy Commission probed the case; Justice Reddy had been a Supreme Court "
      "judge.",
      ["commission", "telugu_judge", "newgov"], "fact", [CM, "https://www.sci.gov.in/judge/justice-p-jaganmohan-reddy/", TRIB, NG],
      "The Jaganmohan Reddy Commission, which probed the Nagarwala scandal involving the removal of Rs. 60 lakhs"),
    C("The Reddy Commission said the money belonged to the bank and was removed for some secret use, found no "
      "evidence that it belonged to Mrs Indira Gandhi, could not find who requisitioned it and for what purpose, and "
      "admitted several 'dark spots'.",
      ["doc_cm", "secretuse", "darkspots", "still_open", "hamper", "deposed", "pieces"], "fact", [CM, AGE, NG],
      "said the money belonged to the bank and was removed for some secret use."),
    C("The Commission found from Malhotra's cross-examination that he had handled similar transactions earlier, and "
      "that there was evidence that Nagarwala and Malhotra knew each other before the case.",
      ["before", "knew", "ending_q", "practice"], "fact", [CM, AGE],
      "his cross-examination indicated that he had been handling similar transactions earlier."),
    C("The news spread at once: an MP said the Delhi press flashed it the same day; the Lok Sabha took it up on 26 "
      "May 1971 and the police were praised for detecting it immediately.",
      ["news", "praise"], "fact", [LS72, LS71, DC],
      "the police have done a wonderful job because they have detected it immediately"),
    C("Books keep going back to the case decades later: R. K. Yadav's Mission R&AW has a section on it, and a newer "
      "book on the scandal was reviewed by The Tribune and excerpted by The Asian Age.",
      ["books"], "fact", [RAW, TRIB, AGE],
      "Although not related to Emergency matter but the Nagarwala case related to the internal interference of R&AW in "
      "1971 and as such required certain clarifications."),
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
            {"search": PH["parl"], "title_has": "Sansad Marg", "caption": "REAL: SANSAD MARG"},
            {"search": PH["parl"], "title_has": "Sansad Marg", "caption": "REAL: NEW DELHI TODAY"},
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
    {"from": K["haksar"], "to": K["think"],
     "title": "పీఎం పేరుతో ఫోన్... 60 లక్షలు ఇచ్చేశాడు! | Nagarwala Case Telugu",
     "comment": "ఇలాంటి ఫోన్ మీకు వస్తే, మీరు ఏం చేస్తారు?"},
    {"from": K["hunt"], "to": K["who"],
     "title": "8 గంటల్లో 60 లక్షల దొంగ దొరికాడు! | Delhi 1971 Telugu",
     "comment": "ఢిల్లీ పోలీసులు ఎనిమిది గంటల్లో ఎలా పట్టుకున్నారని అనుకుంటున్నారు?"},
    {"from": K["confess"], "to": K["question2"],
     "title": "3 రోజుల్లో శిక్ష... ఎందుకంత హడావిడి? | Nagarwala Trial Telugu",
     "comment": "మూడు రోజుల్లో తీర్పు... ఇది న్యాయమా, హడావిడా?"},
    {"from": K["kashyap"], "to": K["coincidence"],
     "title": "దర్యాప్తు ఆఫీసర్ యాక్సిడెంట్... యాదృచ్ఛికమా? | Nagarwala Mystery Telugu",
     "comment": "ఈ యాక్సిడెంట్ కేవలం యాదృచ్ఛికమేనా? మీ అభిప్రాయం ఏంటి?"},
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
