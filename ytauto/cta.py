"""The warm mid-video request (owner 2026-12-23): like + subscribe, "join our family", comment ("I read every comment"),
the fields of knowledge we cover, and "all sources are in the description". In EVERY long video, about halfway, on a
chapter boundary right after a payoff or cliffhanger (never inside a Short's range). It never mentions image/video credits.

    python -m ytauto.cta boards/queue/x.json              # picks the chapter boundary nearest 55%
    python -m ytauto.cta boards/queue/x.json --before 72  # or: insert before this beat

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
ALIAS = {"museum": "history", "richest": "history", "culture": "history", "moral": "mahabharata", "news": "science"}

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

_AVOID = "text, letters, logos, app icons, watermarks, faces looking at the camera, distorted hands"


def _shot(subject: str, moment: str, people: str, setting: str, details: str, motion: str, label: str = "") -> dict:
    s = {"still": {"subject": subject, "moment": moment, "people": people, "setting": setting,
                   "weather": "calm evening indoors", "light": "warm lamp light with a soft glow from the screen",
                   "camera": "eye level, 35 mm lens, shallow depth of field", "grade": "warm amber, cosy documentary look",
                   "details": details, "avoid": _AVOID}, "motion": motion}
    if label:
        s["label"] = label
    return s


HOME = "a modest modern Telugu home in Andhra Pradesh, present day: living room with a cloth sofa and framed plants"
DESK = "a wooden study desk in a modern Telugu home at night, present day, bookshelf behind"
SHOTS = [
    [_shot("an Indian family of three generations sitting close together on a sofa, watching a glowing television",
           "everyone leans in, absorbed in the story", "grandmother in a cotton saree, parents in simple home clothes, "
           "two children, all seen from behind", HOME, "steel tumblers of tea, a shawl over the sofa, soft rim light", "zoom_in",
           "JOIN OUR FAMILY"),
     _shot("a brass telescope, a palm-leaf manuscript, a small stone temple model and a globe together on a desk",
           "the lamp lights them one beside the other", "no people visible", DESK,
           "fine brass scratches, dry palm-leaf edges, dust in the lamp light", "pan_right")],
    [_shot("close view of two hands holding a phone and typing a message with both thumbs",
           "someone shares a thought about the story", "an Indian adult's hands with a simple thread bracelet, face not visible",
           HOME, "the phone screen is a plain soft glow, a tea glass on the table", "zoom_in"),
     _shot("a stack of old books, research papers and an open notebook with a pen on a desk",
           "the evidence behind the story lies ready to read", "no people visible", DESK,
           "worn book spines without readable words, paper clips, a magnifying glass", "pan_left")],
]
VISUAL = ["an Indian family on a sofa watching a glowing television, seen from behind",
          "hands typing on a phone, then a desk with books and research papers"]
SEARCH = ["Palm-leaf manuscript", "Old books library"]


def has(board: dict) -> bool:
    return any(b.get("cta") for b in board["beats"])


def place(board: dict, target: float = 0.55) -> int:
    """The beat to insert before: the chapter start nearest `target` of the words, not strictly inside a Short."""
    beats = board["beats"]
    words = [len(b["narration"].split()) for b in beats]
    total, best = sum(words), None
    for i in range(1, len(beats)):
        at = sum(words[:i]) / total
        if beats[i].get("chapter") == beats[i - 1].get("chapter") or not 0.4 <= at <= 0.7:
            continue
        if any(s["from"] < i <= s["to"] for s in board.get("shorts") or []):
            continue
        if best is None or abs(at - target) < abs(best[0] - target):
            best = (at, i)
    if best is None:
        raise ValueError("no chapter boundary at 40-70% outside the Shorts: give --before")
    return best[1]


def insert(board: dict, before: int | None = None) -> int | None:
    """Adds the two beats in place; returns their first index, or None when the board already has them."""
    if has(board):
        return None
    beats = board["beats"]
    at = place(board) if before is None else before
    if not 0 < at < len(beats):
        raise ValueError(f"--before {at} is out of range")
    if any(s["from"] < at <= s["to"] for s in board.get("shorts") or []):
        raise ValueError(f"beat {at} is inside a Short")
    cat = ALIAS.get(board.get("category", ""), board.get("category", ""))
    order = sorted(FIELDS, key=lambda f: f[0] != cat)[:4]         # this video's own field is named first
    te, ro = ", ".join(f[1] for f in order), ", ".join(f[2] for f in order)
    ask, ask_ro, com, com_ro = LINES[zlib.crc32(board["topic"].encode()) % len(LINES)]
    chapter = beats[at - 1].get("chapter", 0)
    new = [{"narration": n, "narration_roman": r, "chapter": chapter, "search": SEARCH[k], "visual_type": "ai_image",
            "visual": VISUAL[k], "shots": json.loads(json.dumps(SHOTS[k])), "cta": True}
           for k, (n, r) in enumerate([(ask.format(f=te), ask_ro.format(f=ro)), (com, com_ro)])]
    for i, b in enumerate(beats[at:], at):
        b.setdefault("seed_beat", i)
    beats[at:at] = new
    n = len(new)
    for s in board.get("shorts") or []:
        if s["from"] >= at:
            s["from"], s["to"] = s["from"] + n, s["to"] + n
    for c in board.get("claims") or []:
        c["beats"] = [x + n if x >= at else x for x in c.get("beats") or []]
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
    at = insert(board, a.before)
    if at is None:
        print(f"{a.board}: already has the subscribe request")
        return 0
    ind = 1 if "\n " in raw and "\n  \"" not in raw[:200] else 2
    out = json.dumps(board, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else "")
    a.board.write_bytes((out.replace("\n", "\r\n") if "\r\n" in raw else out).encode("utf-8"))
    print(f"{a.board}: subscribe request inserted at beats {at}-{at + 1}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
