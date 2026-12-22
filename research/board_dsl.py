"""Shared shot/scene helpers for the board builders (2026-12-22; before this every research/build_*_board.py copied them).

    from board_dsl import Board
    b = Board(avoid="...")
    b.look(setting=..., light=..., grade=..., weather=..., people=...)
    b.beat("key", "<Telugu>", "<roman>", chapter, [b.ai("subject", "moment", "details"), b.photo("search")])
"""
import json
from pathlib import Path

CAMS = ["wide establishing shot, 24 mm lens, low angle", "medium shot, 35 mm lens, eye level",
        "tight close-up, 85 mm lens, shallow depth of field", "high three-quarter angle, 28 mm lens",
        "slow tracking view, 50 mm lens, subject on the left third"]
MOVES = ["zoom_in", "pan_right", "zoom_out", "pan_left"]


class Board:
    def __init__(self, avoid: str):
        self.avoid, self.beats, self.keys, self.n = avoid, [], {}, 0
        self.cur = {}

    def look(self, **kw):
        self.cur.update(kw)

    def _move(self):
        self.n += 1
        return MOVES[self.n % 4]

    def ai(self, subject, moment, details, cam="", label="", te="", cue="", clip=None, hero=False, frm="text", **look):
        c = {**self.cur, **look}
        s = {"still": {"subject": subject, "moment": moment, "people": c["people"], "setting": c["setting"],
                       "weather": c["weather"], "light": c["light"], "camera": cam or CAMS[self.n % len(CAMS)],
                       "grade": c["grade"], "details": details, "avoid": self.avoid}, "motion": self._move()}
        for k, v in (("label", label), ("label_te", te), ("cue", cue)):
            if v:
                s[k] = v
        if clip:
            s["clip"] = dict(zip(("t0", "t1", "t2", "camera", "physics", "sound"), clip))
            s["clip_from"] = frm
            if hero:
                s["hero"] = True
        return s

    def photo(self, q, cue=""):
        return {"search": q, "sources": ["wikimedia"], "motion": self._move(), **({"cue": cue} if cue else {})}

    def film(self, q, fallback, cue=""):
        return {"footage": q, "search": fallback, "sources": ["wikimedia"], "motion": self._move(), **({"cue": cue} if cue else {})}

    def beat(self, key, te, ro, ch, shots=None, scene=None, search="", reveal=False, callout="", callout_sub=""):
        assert key not in self.keys, key
        first = (shots or [{}])[0]
        b = {"narration": te, "narration_roman": ro, "chapter": ch,
             "search": search or next((s["search"] for s in shots or [] if s.get("search")), self.cur["search"]),
             "visual_type": "ai_image",
             "visual": (first.get("still", {}).get("subject") or f"real archive picture: {first['search']}" if first.get("still") or first.get("search") else f"{(scene or {}).get('type')} graphic scene")[:120]}
        for k, v in (("reveal", reveal), ("shots", shots), ("scene", scene), ("callout", callout), ("callout_sub", callout_sub)):
            if v:
                b[k] = v
        self.keys[key] = len(self.beats)
        self.beats.append(b)

    def insert(self, after, key, te, ro, shots=None, scene=None, **kw):
        """A beat placed right after an existing one (same chapter)."""
        at = self.keys[after] + 1
        self.beat(key, te, ro, self.beats[at - 1]["chapter"], shots, scene, **kw)
        self.beats.insert(at, self.beats.pop())
        self.keys = {k: v + 1 if v >= at else v for k, v in self.keys.items()} | {key: at}

    def add(self, key, *shots):
        self.beats[self.keys[key]]["shots"].extend(shots)

    def claim(self, text, keys, status, sources, quote=""):
        return {"claim": text, "beats": [self.keys[k] for k in keys.split()], "status": status, "sources": sources,
                "quote": quote}

    def write(self, slug, board):
        out = Path(__file__).resolve().parents[1] / "boards" / "queue" / f"{slug}.json"
        out.write_text(json.dumps({**board, "clip_board": slug, "beats": self.beats}, ensure_ascii=False, indent=1), encoding="utf-8")
        shots = [s for b in self.beats for s in b.get("shots", [])]
        print(slug, len(self.beats), "beats", sum(len(b["narration"].split()) for b in self.beats), "words", len(shots), "shots",
              sum(1 for s in shots if s.get("search") and not s.get("footage")), "photos",
              sum(1 for s in shots if s.get("footage")), "footage", sum(1 for s in shots if s.get("clip")), "clips",
              len(board["claims"]), "claims")


def doc(title, source, headline, paragraphs, highlight, **extra):
    return {"type": "document", "fact": {"title": title, "source": source, "headline": headline, "paragraphs": paragraphs,
                                         "highlight": [highlight], **extra}}


def check(title, *items):
    return {"type": "checklist", "checklist": {"title": title, "items": [{"text": t, "ok": ok, "at": at} for t, ok, at in items]}}


def split(lq, ll, rq, rl):
    return {"type": "split", "split": {"left": {"search": lq, "label": ll}, "right": {"search": rq, "label": rl}}}


def geomap(pins, routes=()):
    return {"type": "map", "map": {"pins": [{"lonlat": p, "label": l, "at": a} for p, l, a in pins],
                                   "routes": [{"from": a, "to": b, "at": t, "color": "#F59E0B", "dashed": True} for a, b, t in routes],
                                   "focus": [p for p, _, _ in pins]}}
