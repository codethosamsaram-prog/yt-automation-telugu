"""Board enhancer: measurable fixes applied to every board at render time, before the motion engine.

    real_photos(board)  critic T7 (real archive photos 15-35% of shots) + T3 (median shot 2.5-4 s).
        The writers make one AI shot per beat and no real photos (Lepakshi 2026-12-16: 0% real, median shot 5.6 s).
        The longest non-hero beats get a SECOND shot: a real Wikimedia Commons photo of the place (free licences only,
        credited in the description by the archive module). One photo per beat, never the same photo twice, and only
        photos whose title names the place, so an unrelated "temple" never slips in. The AI shot (and its clip job:
        job ids depend on the shot index, which doesn't change) stays first.

Never fails a render: any error leaves the board as it was.

    python -m ytauto.enhance boards/2026-12-14.json      # dry run: which beats would get which photo
"""

from __future__ import annotations

import os
import re
import sys
from typing import Any

from . import settings

sys.path.insert(0, str(settings.ROOT / "motion"))
from pipeline import archive  # noqa: E402

TARGET_SHARE = float(os.getenv("REAL_PHOTO_SHARE", "0.40"))   # owner 2026-12-18 "more real photos" (was 0.22); T7 30-55%
MIN_CHARS = 55               # a beat shorter than this is ~4 s: one shot is enough
SOURCES = ["wikimedia"]      # the history archive; NASA/Met/etc. rarely have Indian places
GENERIC = {"temple", "temples", "the", "of", "and", "in", "at", "fort", "palace", "india", "indian", "old", "ancient",
           "ruins", "village", "river", "statue", "museum", "sri", "shri", "a", "an", "photo", "real", "city", "cave",
           "caves", "hill", "lake", "district", "state", "near", "inside", "outside", "view", "pillar", "pillars"}
STATES = {"andhra", "pradesh", "telangana", "karnataka", "tamil", "nadu", "kerala", "odisha", "orissa", "maharashtra",
          "gujarat", "rajasthan", "uttarakhand", "bengal", "rayalaseema", "india", "south", "north"}
MOTIONS = ["pan_left", "zoom_out", "pan_right", "zoom_in"]


def _queries(board: dict) -> tuple[list[str], set[str]]:
    """Archive queries for the place + the distinctive words a photo title must contain."""
    searches = [b.get("search", "").strip() for b in board["beats"] if b.get("search")]
    searches += [sh.get("search", "").strip() for b in board["beats"] for sh in (b.get("shots") or []) if sh.get("search")]
    searches = list(dict.fromkeys(s for s in searches if s))
    tokens = {w.lower() for s in searches for w in re.findall(r"[A-Za-z]{4,}", s)} - GENERIC
    if not tokens:   # no searches on the board: use the topic's proper nouns
        tokens = {w.lower() for w in re.findall(r"\b[A-Z][a-z]{3,}", board.get("topic", ""))} - GENERIC
    queries = searches + sorted(t.capitalize() for t in tokens)
    # owner 2026-12-18 "more real photos": also "<place> <thing>" for the names in the shots' own descriptions
    # (Lepakshi Nandi, Lepakshi Durga, Lepakshi mandapa ...); the title must still contain a place token
    from collections import Counter
    main = Counter(w.lower() for q in searches or [board.get("topic", "")] for w in re.findall(r"[A-Za-z]{4,}", q)
                   if w.lower() in tokens).most_common(1)
    if main:
        things = Counter()
        for bt in board["beats"]:
            for sh in bt.get("shots") or []:
                st = sh.get("still") or {}
                for w in re.findall(r"\b[A-Z][a-z]{3,}\b", " ".join(str(st.get(k, "")) for k in ("subject", "setting"))):
                    if w.lower() not in GENERIC and w.lower() not in tokens and w.lower() not in STATES:
                        things[w] += 1
        names = [w for w, _ in things.most_common(8)] + ["sculpture", "carving", "painting", "inscription"]
        queries += [f"{main[0][0].capitalize()} {w}" for w in names]
    return list(dict.fromkeys(queries))[:18], tokens


def _pool(board: dict, used: set[str], log=None, need: int = 10 ** 6) -> list[tuple[str, int, str]]:
    """(query, pick, title) for usable, relevant, not-yet-used photos; stops once `need` are found."""
    queries, tokens = _queries(board)
    pool, seen = [], set(used)
    for q in queries:
        try:
            if len(pool) >= need:
                break
            cands = archive.search(q, n=30, sources=SOURCES)
        except Exception as exc:  # noqa: BLE001
            if log:
                log.event("enhance", f"archive search {q!r} failed: {exc}")
            continue
        for c in cands:
            k = re.sub(r"\W+", "", re.sub(r"\.(jpe?g|png)$", "", c["title"].lower()))  # same file from 2 queries
            if k in seen or not any(t in c["title"].lower() for t in tokens):
                continue
            try:
                if not archive.full(c):     # full size too small / gone: build would refuse the pick
                    continue
            except Exception:  # noqa: BLE001
                continue
            seen.add(k)
            pool.append((q, c["n"], c["title"]))
    return pool


def real_photos(board: dict[str, Any], log=None, dry: bool = False) -> int:
    """Add real-photo second shots until real photos are ~TARGET_SHARE of all shots. Returns how many were added."""
    beats = board["beats"]
    shots = [sh for b in beats for sh in (b.get("shots") or [])]
    if not shots:
        return 0
    real = sum(1 for sh in shots if sh.get("search") and not (sh.get("clip") or sh.get("video")))
    want = int((TARGET_SHARE * len(shots) - real) / (1 - TARGET_SHARE) + 0.999)
    if want <= 0:
        return 0
    used = set()
    pool = _pool(board, used, log, need=want + 8)
    pool = [x for x in pool if (x[0], x[1]) not in board.get("_enhance_used", set())]

    def ai_still(sh: dict) -> bool:        # a plain AI still: no clip, no real photo, no evidence inset
        return not (sh.get("search") or sh.get("clip") or sh.get("video") or sh.get("hero") or sh.get("inset"))
    # 1-shot beats get a real photo as a 2nd shot; 2-shot beats get their 2nd AI still REPLACED (owner 2026-12-18:
    # more real photos; it also saves the free AI image quota)
    cands = [i for i, b in enumerate(beats)
             if not b.get("scene") and len(b["narration"]) >= MIN_CHARS and b.get("shots")
             and not any(sh.get("search") for sh in b["shots"]) and not b["shots"][0].get("hero")
             and (len(b["shots"]) == 1 or (len(b["shots"]) == 2 and ai_still(b["shots"][1])))]
    # beats about the place (no people in the AI shot) first, then the longest lines; never two in a row
    def people(i: int) -> bool:
        p = ((beats[i]["shots"][0].get("still") or {}).get("people") or "").lower()
        return bool(p) and "no people" not in p and "no one" not in p
    cands.sort(key=lambda i: (people(i), -len(beats[i]["narration"])))
    def words(t: str) -> set[str]:
        return {w for w in re.findall(r"[a-z]{4,}", t.lower())} - GENERIC

    def beat_words(i: int) -> set[str]:
        st = beats[i]["shots"][0].get("still") or {}
        return words(" ".join([beats[i].get("narration_roman", ""), st.get("subject", ""), st.get("setting", "")]))

    _, tokens = _queries(board)
    free = list(pool)
    added, taken = [], set()
    for i in cands + cands:                # 2nd pass: neighbours allowed when the first left photos unused
        if len(added) >= want or not free:
            break
        if i in taken or (len(added) < want // 2 and (i - 1 in taken or i + 1 in taken)):
            continue
        bw = beat_words(i)
        # the photo whose title shares the most words with this beat (hanging pillar -> the hanging-pillar photo)
        best = max(range(len(free)), key=lambda j: (len((words(free[j][2]) - tokens) & bw), -j))
        q, pick, title = free.pop(best)
        shot = {"search": q, "pick": pick, "sources": SOURCES, "motion": MOTIONS[len(added) % len(MOTIONS)],
                "prompt": "", "label": "", "quote": "", "video": False, "enhanced": "real_photo"}
        if not dry:
            if len(beats[i]["shots"]) == 2:
                shot["motion"] = beats[i]["shots"][1].get("motion") or shot["motion"]
                beats[i]["shots"][1] = shot
            else:
                beats[i]["shots"].append(shot)
        taken.add(i)
        added.append((i, title))
    if log:
        log.event("enhance", f"real photos: +{len(added)} second shots (wanted {want}, {len(pool)} relevant Commons "
                             f"photos): " + ", ".join(f"b{i}" for i, _ in added))
    if dry:
        for i, t in added:
            print(f"beat {i:3d}: {t}")
    return len(added)


def proof_inset(board: dict[str, Any], log=None, dry: bool = False) -> bool:
    """critic T5: real proof on screen before 0:25. If beats 0-3 have no document scene and no inset, the first AI shot
    of beat 1 (or 2) gets a real Commons photo of the place as an evidence inset (no caption: owner rule 5)."""
    beats = board["beats"][:4]
    if any((b.get("scene") or {}).get("type") == "document" or any(sh.get("inset") for sh in b.get("shots") or [])
           for b in beats):
        return False
    pool = _pool(board, set(), log)
    if not pool:
        return False
    for i in (1, 2, 3):
        if i < len(beats) and beats[i].get("shots") and not beats[i]["shots"][0].get("search"):
            q, pick, title = pool[0]
            if not dry:
                beats[i]["shots"][0]["inset"] = {"search": q, "pick": pick, "sources": SOURCES}
            board.setdefault("_enhance_used", set()).add((q, pick))
            if log:
                log.event("enhance", f"proof inset on beat {i}: {title}")
            if dry:
                print(f"proof inset beat {i}: {title}")
            return True
    return False


def apply(board: dict[str, Any], log=None) -> dict[str, Any]:
    try:
        proof_inset(board, log)
    except Exception as exc:  # noqa: BLE001
        if log:
            log.event("enhance", f"proof inset skipped: {type(exc).__name__} {exc}")
    try:
        real_photos(board, log)
    except Exception as exc:  # noqa: BLE001 - an enhancement must never stop a render
        if log:
            log.event("enhance", f"real photos skipped: {type(exc).__name__} {exc}")
    board.pop("_enhance_used", None)   # storyboard.built.json is json-dumped
    return board


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    from pathlib import Path
    from . import writer
    b = writer.load(Path(sys.argv[1]), None, check_history=False)
    proof_inset(b, dry=True)
    print("added", real_photos(b, dry=True))
