"""The warm mid-video request (owner 2026-12-23): like + subscribe, "join our family", comment ("I read every comment"),
the fields of knowledge we cover, and "all sources are in the description". In EVERY long video, about halfway, on a
chapter boundary right after a payoff or cliffhanger (never inside a Short's range). It never mentions image/video credits.

    python -m ytauto.cta boards/queue/x.json              # picks the chapter boundary nearest 55%
    python -m ytauto.cta boards/queue/x.json --before 72  # or: insert before this beat

Owner 2026-12-25: right after the ask, one line asks them to share it in their WhatsApp and other stories, so our people know their real
history and don't forget their roots (`share`). On a script that already has the ask, only that line is added.

Run it once, after the script is final and BEFORE it is committed. Running it again changes nothing. Later beats keep
their old number in `seed_beat`, because clip ids are hashed from it (made clips would be lost otherwise).
"""

from __future__ import annotations

import argparse
import json
import sys
import zlib
from pathlib import Path

FIELDS = [("space", "స్పేస్", "Space"), ("history", "హిస్టరీ", "History"), ("science", "సైన్స్", "Science"),
          ("temple", "మన గుడులు", "Mana gudulu"), ("mahabharata", "పురాణాలు", "Puraanaalu")]
ALIAS = {"museum": "history", "richest": "history", "culture": "history", "moral": "mahabharata", "news": "science", "whatif": "science"}

# (ask, comment + sources): short spoken lines in modern Telugu; the wording changes from video to video
LINES = [
    (("మీతో ఒక్క చిన్న మాట. {f}... ఇలాంటి నాలెడ్జ్ మీకూ, మీ పిల్లలకీ ఉపయోగపడుతుంది. "
      "నచ్చితే ప్లీజ్, ఒక లైక్ చేయండి. సబ్‌స్క్రైబ్ చేసుకుని మన ఫ్యామిలీలోకి రండి."),
     ("Meetho okka chinna maata. {f}... ilaanti knowledge meekuu, mee pillalakii upayogapaduthundi. "
      "Nachithe please, oka like cheyandi. Subscribe chesukuni mana family loki randi."),
     "మీ మనసులో మాట కామెంట్‌లో రాయండి. ప్రతి కామెంట్ నేను చదువుతాను. ఆధారాలన్నీ డిస్క్రిప్షన్‌లో ఉన్నాయి. ఇక కథలోకి వెళ్దాం.",
     "Mee manasulo maata comment lo raayandi. Prathi comment nenu chaduvuthaanu. Aadhaaraalannii description lo unnaayi. Ika kathaloki veldaam."),
    (("ఇక్కడిదాకా చూశారంటే, మీరు మా ఫ్యామిలీనే. {f}... రోజూ కలిసి నాలెడ్జ్ పెంచుకుందాం. "
      "దయచేసి లైక్ చేసి, సబ్‌స్క్రైబ్ చేసుకోండి."),
     ("Ikkadidaakaa choosaarante, meeru maa family ne. {f}... rojuu kalisi knowledge penchukundaam. "
      "Dayachesi like chesi, subscribe chesukondi."),
     "మీకేం అనిపిస్తుందో కామెంట్ చేయండి. ప్రతి ఒక్కటీ నేనే చదువుతాను. ఆధారాలన్నీ డిస్క్రిప్షన్‌లో ఇచ్చాను. సరే, మళ్ళీ కథలోకి.",
     "Meekem anipisthundo comment cheyandi. Prathi okkatii nene chaduvuthaanu. Aadhaaraalannii description lo ichaanu. Sare, mallii kathaloki."),
    (("ఒక చిన్న రిక్వెస్ట్. {f}... ఈ నాలెడ్జ్ ఇంకా కావాలంటే, సబ్‌స్క్రైబ్ చేసుకోండి. "
      "మీ ఒక్క లైక్ మాకు ఎంతో ధైర్యం. మన ఫ్యామిలీలో మీరూ ఒకరు అవ్వండి."),
     ("Oka chinna request. {f}... ee knowledge inkaa kaavaalante, subscribe chesukondi. "
      "Mee okka like maaku entho dhairyam. Mana family lo meeruu okaru avvandi."),
     "ఏ ప్రశ్న ఉన్నా కామెంట్‌లో అడగండి. ప్రతి కామెంట్ నేను చదువుతాను. ఆధారాలు డిస్క్రిప్షన్‌లో చూడొచ్చు. ఇప్పుడు మళ్ళీ కథలోకి.",
     "Ae prashna unnaa comment lo adagandi. Prathi comment nenu chaduvuthaanu. Aadhaaraalu description lo choodochu. Ippudu mallii kathaloki."),
]

# owner 2026-12-25: share it in stories, people should not forget their roots. "status" is what WhatsApp calls its story.
SHARE = [
    ("ఇంకో మాట. ఈ వీడియోని మీ వాట్సాప్ స్టేటస్‌లో, ఇన్‌స్టా, ఫేస్‌బుక్ స్టోరీల్లో షేర్ చేయండి. "
     "మన అసలు చరిత్ర మన వాళ్ళందరికీ తెలియాలి. మన మూలాల్ని మనం మర్చిపోకూడదు.",
     "Inko maata. Ee video ni mee WhatsApp status lo, Insta, Facebook storyllo share cheyandi. "
     "Mana asalu charithra mana vaallandharikii theliyaali. Mana moolaalni manam marchipokoodadhu."),
    ("నచ్చితే మీ వాట్సాప్ స్టేటస్‌లో, ఇన్‌స్టా, ఫేస్‌బుక్ స్టోరీల్లో పెట్టండి. "
     "మీ ఒక్క షేర్‌తో ఇంకొంతమందికి మన నిజమైన చరిత్ర తెలుస్తుంది. మన మూలాల్ని ఎవరూ మర్చిపోకూడదు.",
     "Nachithe mee WhatsApp status lo, Insta, Facebook storyllo pettandi. "
     "Mee okka share tho inkonthamandhiki mana nijamaina charithra thelusthundhi. Mana moolaalni evaruu marchipokoodadhu."),
    ("ఈ వీడియోని మీ వాట్సాప్ స్టేటస్‌లో, ఇన్‌స్టా, ఫేస్‌బుక్ స్టోరీల్లో షేర్ చేస్తారు కదా? "
     "మన పిల్లలకీ మన అసలు చరిత్ర తెలియాలి. ఎంత ఎదిగినా, మన మూలాల్ని మర్చిపోకూడదు.",
     "Ee video ni mee WhatsApp status lo, Insta, Facebook storyllo share chesthaaru kadhaa? "
     "Mana pillalakii mana asalu charithra theliyaali. Entha edhiginaa, mana moolaalni marchipokoodadhu."),
]
# roots: a great banyan, then the roots of a century-old one near Bheemunipatnam (looked at 2026-12-25; no AI picture needed)
SHARE_SHOTS = [
    {"search": "File:A tree with it's prodigious wealth.jpg#20", "pick": 1, "sources": ["wikimedia"], "motion": "zoom_in"},
    {"search": "File:An old Banyan tree near Kummaripalem 01.jpg#14", "pick": 1, "sources": ["wikimedia"], "motion": "pan_right"}]

_AVOID = "people, family, faces, hands, text, letters, logos, app icons, watermarks"


def _shot(subject: str, moment: str, people: str, setting: str, details: str, motion: str, label: str = "") -> dict:
    s = {"still": {"subject": subject, "moment": moment, "people": people, "setting": setting,
                   "weather": "calm clear night", "light": "warm lamp light with soft shadows",
                   "camera": "eye level, 35 mm lens, shallow depth of field", "grade": "warm amber, cosy documentary look",
                   "details": details, "avoid": _AVOID}, "motion": motion}
    if label:
        s["label"] = label
    return s


# owner 2026-12-23: never show a family (or any people) here, "it looks weird"; the words stay, the pictures are objects
DESK = "a wooden study desk in a modern Telugu home at night, present day, bookshelf behind"
HILL = "a quiet rocky hilltop in Andhra Pradesh at night, an old South Indian stone temple on the next hill"
SHOTS = [
    [_shot("a brass telescope on a tripod pointing at a sky full of stars above an old stone temple",
           "the Milky Way glows over the temple tower", "no people visible", HILL,
           "fine brass scratches, weathered granite, tiny oil lamps glowing at the temple", "zoom_in", "JOIN OUR FAMILY"),
     _shot("a brass compass, a palm-leaf manuscript, a small stone temple model and a globe together on a desk",
           "the lamp lights them one beside the other", "no people visible", DESK,
           "fine brass scratches, dry palm-leaf edges, dust in the lamp light", "pan_right")],
    [_shot("a phone lying on a desk beside a glass of tea, its screen a plain soft glow",
           "the phone lights up in the quiet room", "no people visible", DESK,
           "steam rising from the tea, a closed notebook, warm reflections on the wood", "zoom_in"),
     _shot("a stack of old books, research papers and an open notebook with a pen on a desk",
           "the evidence behind the story lies ready to read", "no people visible", DESK,
           "worn book spines without readable words, paper clips, a magnifying glass", "pan_left")],
]
VISUAL = ["a brass telescope under a starry sky near an old stone temple, no people",
          "a glowing phone beside a glass of tea, then a desk with books and research papers, no people"]
SEARCH = ["Palm-leaf manuscript", "Old books library"]


def has(board: dict) -> bool:
    return any(b.get("cta") for b in board["beats"])


def has_share(board: dict) -> bool:
    return any(b.get("cta") and "వాట్సాప్" in b["narration"] for b in board["beats"])


def _moments(board: dict) -> list[dict]:
    """Daily and extra Shorts: both count beats (until 2026-12-30 the extra ones stayed behind and began 3 lines too early)."""
    return (board.get("shorts") or []) + (board.get("more_shorts") or [])


def _add(board: dict, at: int, new: list[dict]) -> None:
    """Puts beats in, and moves everything that counts beats. Clips keep their id through `seed_beat`."""
    beats, n = board["beats"], len(new)
    for i, b in enumerate(beats[at:], at):
        b.setdefault("seed_beat", i)
    beats[at:at] = new
    for s in _moments(board):
        if s["from"] >= at:
            s["from"], s["to"] = s["from"] + n, s["to"] + n
    for c in board.get("claims") or []:
        c["beats"] = [x + n if x >= at else x for x in c.get("beats") or []]


def share(board: dict) -> int | None:
    """The line about sharing, right after the ask. None = it is there already, or there is no ask."""
    at = next((i for i, b in enumerate(board["beats"]) if b.get("cta")), None)
    if at is None or has_share(board):
        return None
    te, ro = SHARE[zlib.crc32(board["topic"].encode()) % len(SHARE)]
    _add(board, at + 1, [{"narration": te, "narration_roman": ro, "chapter": board["beats"][at].get("chapter", 0),
                          "search": "Banyan tree roots India", "visual_type": "ai_image",
                          "visual": "a great old banyan tree and its roots in red soil, no people",
                          "shots": json.loads(json.dumps(SHARE_SHOTS)), "cta": True}])
    return at + 1


def place(board: dict, target: float = 0.55) -> int:
    """The beat to insert before: the chapter start nearest `target` of the words, not strictly inside a Short."""
    beats = board["beats"]
    words = [len(b["narration"].split()) for b in beats]
    total, best = sum(words), None
    for i in range(1, len(beats)):
        at = sum(words[:i]) / total
        if beats[i].get("chapter") == beats[i - 1].get("chapter") or not 0.4 <= at <= 0.7:
            continue
        if any(s["from"] < i <= s["to"] for s in _moments(board)):
            continue
        if best is None or abs(at - target) < abs(best[0] - target):
            best = (at, i)
    if best is None:
        raise ValueError("no chapter boundary at 40-70% outside the Shorts: give --before")
    return best[1]


def insert(board: dict, before: int | None = None) -> int | None:
    """Adds the three beats in place; returns their first index, or None when the board already has them."""
    if has(board):
        return None
    beats = board["beats"]
    at = place(board) if before is None else before
    if not 0 < at < len(beats):
        raise ValueError(f"--before {at} is out of range")
    if any(s["from"] < at <= s["to"] for s in _moments(board)):
        raise ValueError(f"beat {at} is inside a Short")
    cat = ALIAS.get(board.get("category", ""), board.get("category", ""))
    order = sorted(FIELDS, key=lambda f: f[0] != cat)[:4]         # this video's own field is named first
    te, ro = ", ".join(f[1] for f in order), ", ".join(f[2] for f in order)
    ask, ask_ro, com, com_ro = LINES[zlib.crc32(board["topic"].encode()) % len(LINES)]
    chapter = beats[at - 1].get("chapter", 0)
    new = [{"narration": n, "narration_roman": r, "chapter": chapter, "search": SEARCH[k], "visual_type": "ai_image",
            "visual": VISUAL[k], "shots": json.loads(json.dumps(SHOTS[k])), "cta": True}
           for k, (n, r) in enumerate([(ask.format(f=te), ask_ro.format(f=ro)), (com, com_ro)])]
    _add(board, at, new)
    share(board)
    return at


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("board", type=Path)
    ap.add_argument("--before", type=int)
    a = ap.parse_args()
    raw = a.board.read_bytes().decode("utf-8")
    board = json.loads(raw)
    at, added = insert(board, a.before), None
    if at is None:
        added = share(board)
        if added is None:
            print(f"{a.board}: already has the subscribe and share request")
            return 0
    ind = 1 if "\n " in raw and "\n  \"" not in raw[:200] else 2
    out = json.dumps(board, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else "")
    a.board.write_bytes((out.replace("\n", "\r\n") if "\r\n" in raw else out).encode("utf-8"))
    print(f"{a.board}: " + (f"share line added at beat {added}" if at is None else f"subscribe and share request inserted at beats {at}-{at + 2}"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
