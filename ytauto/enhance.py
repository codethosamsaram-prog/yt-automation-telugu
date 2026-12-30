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
TITLE_WORDS = {"what", "when", "after", "before", "lost", "world", "food", "nature", "forbidden", "company", "story", "case", "with"}   # say nothing about a place
STATES = {"andhra", "pradesh", "telangana", "karnataka", "tamil", "nadu", "kerala", "odisha", "orissa", "maharashtra",
          "gujarat", "rajasthan", "uttarakhand", "bengal", "rayalaseema", "india", "south", "north"}
SPACE_SOURCES = ["wikimedia", "nasa"]   # critic T7 (chandrayaan3 render 2026-12-23: 9% real photos): space/news boards also draw on NASA's public-domain library


def _sources(board: dict) -> list[str]:
    return SPACE_SOURCES if board.get("category") in ("space", "news") else SOURCES


MOTIONS = ["pan_left", "zoom_out", "pan_right", "zoom_in"]


def _queries(board: dict) -> tuple[list[str], set[str]]:
    """Archive queries for the place + the distinctive words a photo title must contain."""
    # never the subscribe / share lines (2026-12-30): in a script that names exact files theirs are the only free searches, so the
    # 1971 bank call was filled with banyan roots, palm leaves and old books
    story = [b for b in board["beats"] if not b.get("cta")]
    searches = [b.get("search", "").strip() for b in story if b.get("search")]
    searches += [sh.get("search", "").strip() for b in story for sh in (b.get("shots") or []) if sh.get("search")]
    searches = list(dict.fromkeys(s for s in searches if s and not s.lower().startswith("file:")))   # an exact file is not a search
    tokens = {w.lower() for s in searches for w in re.findall(r"[A-Za-z]{4,}", s)} - GENERIC
    if not tokens:   # no searches on the board: use the topic's proper nouns
        tokens = {w.lower() for w in re.findall(r"\b[A-Z][a-z]{3,}", board.get("topic", ""))} - GENERIC - TITLE_WORDS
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


CATEGORY_PHOTOS = 12        # per place, when the search gives nothing


def category_files(name: str) -> list[str]:
    """The photos of Commons' own category "<name>" as exact "File:..." names. A plain database list, not the search, so
    it answers when the search says "too busy" (2026-12-30: on GitHub's runners the 1971 bank call got 0 of the 48
    real photos it wanted). [] = no such category or no answer."""
    try:
        js = archive._get("https://commons.wikimedia.org/w/api.php", params={
            "action": "query", "format": "json", "list": "categorymembers", "cmtitle": f"Category:{name}",
            "cmtype": "file", "cmlimit": 60}).json()
        return [m["title"] for m in js["query"]["categorymembers"] if re.search(r"(?i)\.(jpe?g|png)$", m["title"])]
    except Exception as exc:  # noqa: BLE001 - a missing photo must never stop a render
        print(f"[enhance] category {name!r}: {type(exc).__name__} {str(exc)[:80]}", flush=True)
        return []


def _pool(board: dict, used: set[str], log=None, need: int = 10 ** 6) -> list[tuple[str, int, str]]:
    """(query, pick, title) for usable, relevant, not-yet-used photos; stops once `need` are found."""
    queries, tokens = _queries(board)
    pool, seen = [], set(used)
    # the files the script names itself: its own shot shows them, a second time they are only swapped away
    named = {re.sub(r"(?i)^file:|#\d+$", "", sh["search"]).strip() for b in board["beats"]
             for sh in (b.get("shots") or []) if str(sh.get("search", "")).lower().startswith("file:")}
    seen |= {re.sub(r"\W+", "", re.sub(r"\.(jpe?g|png)$", "", t.lower())) for t in named}
    for q in queries:
        try:
            if len(pool) >= need:
                break
            cands = archive.search(q, n=30, sources=_sources(board))
        except Exception as exc:  # noqa: BLE001
            if log:
                log.event("enhance", f"archive search {q!r} failed: {exc}")
            cands = []
        found = [(q, c) for c in cands]
        if not any(c.get("provider", "wikimedia") == "wikimedia" for c in cands):   # search busy, or nothing found
            names = [t for t in category_files(q) if any(w in t.lower() for w in tokens) and t[5:] not in named]
            for name in names[:CATEGORY_PHOTOS]:
                try:
                    found += [(name, c) for c in archive.search(name, n=1, sources=SOURCES)]
                except Exception:  # noqa: BLE001
                    continue
        for query, c in found:
            k = re.sub(r"\W+", "", re.sub(r"\.(jpe?g|png)$", "", c["title"].lower()))  # same file from 2 queries
            if k in seen or not any(t in c["title"].lower() for t in tokens):
                continue
            try:
                if not archive.full(c):     # full size too small / gone: build would refuse the pick
                    continue
            except Exception:  # noqa: BLE001
                continue
            seen.add(k)
            pool.append((query, c["n"], c["title"]))
    return pool


SERIES_MAX = 3
PHOTO_CHECKS = 60            # pictures looked at per render at most
PHOTO_PROMPT = """A real photo that may be shown in a documentary about: {topic}.
While it is on screen the narrator says (Telugu): "{line}"
The line's own picture shows: {gloss}
The photo's title: {title}
Would a viewer accept this photo as a natural picture for that line? A clear photo of the documentary's own place, person or object fits.
Trees, plants, animals, a landscape, another building or another subject that the line does not speak about is NOT fine, also when it was taken in the same city.
A story about a past year: a photo that plainly shows today (modern cars, phones, tourists) is NOT fine, unless the line speaks about today.
Reply ONLY JSON: {{"shows":"<what is in the photo>","fits":true|false}}"""


def photo_fits(board: dict, beat: dict, query: str, pick: int, title: str) -> bool | None:
    """Look at a photo together with the line it would stand on. None = no answer. The 1971 bank call (2026-12-30) got
    a jungle on "60 lakh was gone" and tree roots on a jail line: the titles shared one word with some search."""
    if not os.getenv("GEMINI_API_KEY"):
        return None
    import tempfile
    from pathlib import Path
    from PIL import Image
    from . import clip_judge
    try:
        c = next((c for c in archive.search(query, n=30, sources=_sources(board)) if c["n"] == pick), None)
        f = archive.full(c) if c else None
        if not f:
            return None
        st = ((beat.get("shots") or [{}])[0]).get("still") or {}
        with tempfile.TemporaryDirectory() as td:
            jpg = Path(td) / "p.jpg"
            im = Image.open(settings.ROOT / f).convert("RGB")
            im.thumbnail((768, 768))
            im.save(jpg, quality=80)
            v = clip_judge.ask(jpg, PHOTO_PROMPT.format(topic=str(board.get("topic", ""))[:120], line=beat.get("narration", "")[:300],
                                                        gloss=str(st.get("subject", ""))[:200] or "-", title=title[:120]), tries=2)
    except Exception as exc:  # noqa: BLE001 - a failed check must never stop a render
        print(f"[enhance] photo check: {type(exc).__name__} {str(exc)[:80]}", flush=True)
        return None
    return v["fits"] is True if v and "fits" in v else None
STOP = {"the", "and", "with", "from", "that", "this", "near", "view", "photo", "real", "india", "indian", "telangana",
        "andhra", "pradesh", "jpg", "png", "jpeg", "group", "file", "image", "century", "inside", "outside", "temple",
        "temples"}


def series(title: str) -> str:
    """'Perini ... 2023-04-28 8037.jpg' and '... 8094.jpg' are one shoot: the title without numbers/extension."""
    return re.sub(r"[\d\W_]+", " ", re.sub(r"\.\w+$", "", title.lower())).strip()


def real_photos(board: dict[str, Any], log=None, dry: bool = False, look=None) -> int:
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
        return not (sh.get("search") or sh.get("clip") or sh.get("video") or sh.get("hero") or sh.get("inset")
                    or sh.get("label") or sh.get("quote"))     # never drop a keyword label (signaling, critic T9)
    # 1-shot beats get a real photo as a 2nd shot; 2-shot beats get their 2nd AI still REPLACED (owner 2026-12-18:
    # more real photos; it also saves the free AI image quota)
    cands = [i for i, b in enumerate(beats)
             if not b.get("scene") and len(b["narration"]) >= MIN_CHARS and b.get("shots")
             and not any(sh.get("search") for sh in b["shots"]) and not b["shots"][0].get("hero")
             and (len(b["shots"]) == 1 or (len(b["shots"]) == 2 and ai_still(b["shots"][1])))]
    # critic T3 (Kailasa, render 48): second photos on short lines gave cuts of 2.4 s. A line under 5 s gets ONE picture:
    # the real photo instead of a plain AI still, or no photo at all.
    def short(i: int) -> bool:
        return len(beats[i]["narration"].split()) < 9
    cands = [i for i in cands if len(beats[i]["shots"]) == 2 or not short(i) or ai_still(beats[i]["shots"][0])]
    # beats about the place (no people in the AI shot) first, then the longest lines; never two in a row
    def people(i: int) -> bool:
        p = ((beats[i]["shots"][0].get("still") or {}).get("people") or "").lower()
        return bool(p) and "no people" not in p and "no one" not in p
    cands.sort(key=lambda i: (people(i), -len(beats[i]["narration"])))
    def words(t: str) -> set[str]:
        # matching a photo to a line: landscape nouns (lake, hill, fort, pillar) COUNT here, unlike GENERIC, which
        # only keeps them out of the place-name tokens
        return {w for w in re.findall(r"[a-z]{4,}", t.lower())} - STOP

    def beat_words(i: int) -> set[str]:
        st = beats[i]["shots"][0].get("still") or {}
        return words(" ".join([beats[i].get("narration_roman", ""), st.get("subject", ""), st.get("setting", "")]))

    _, tokens = _queries(board)
    place_words = tokens | {"temple", "gudi", "mandapa", "mandapam", "shrine", "gopuram", "vimana", "shikhara"}

    def shows_place(i: int) -> bool:       # the AI shot itself shows the place (its subject names it), no people
        st = beats[i]["shots"][0].get("still") or {}
        subj = {w for w in re.findall(r"[a-z]{4,}", str(st.get("subject") or beats[i]["shots"][0].get("prompt", ""))[:200].lower())}
        return not people(i) and bool(subj & place_words)
    free = list(pool)
    # the place's own name (Ramappa, Palampet): a photo without it (a Shiva linga in Nepal) must fit the line closely
    from collections import Counter
    main_words = {w for w, _ in Counter(w.lower() for b in beats for sh in (b.get("shots") or [b])
                                        for w in re.findall(r"[A-Za-z]{4,}", sh.get("search") or "")
                                        if w.lower() in tokens).most_common(2)}
    per_series: dict[str, int] = {}
    added, taken = [], set()
    look = look or (lambda b, q, n, t: photo_fits(board, b, q, n, t))
    asked, refused = 0, set()
    # critic T7 (render 2026-12-22: wanted 76 photos, strict fit gave 24 = 17% of shots vs the 30-55% target): the 3rd
    # pass lets the place's OWN photos (title shares the place name) go on beats whose AI shot has no people, even with
    # no word overlap; an outside photo still needs a real fit
    for k, i in enumerate(cands + cands + cands):
        relax = k >= 2 * len(cands)
        if len(added) >= want or not free:
            break
        if i in taken or i in refused or (len(added) < want // 2 and (i - 1 in taken or i + 1 in taken)):
            continue
        bw = beat_words(i)
        # the photo whose title shares the most words with this beat (hanging pillar -> the hanging-pillar photo)
        best = max(range(len(free)), key=lambda j: (len((words(free[j][2]) - tokens) & bw), -j))
        fit = len((words(free[best][2]) - tokens) & bw)
        local = bool(set(re.findall(r"[a-z]{4,}", free[best][2].lower())) & main_words)
        if relax and local and not people(i) and fit == 0:
            pass
        elif (not local and fit < 2) or (not fit and not shows_place(i)):
            # no photo fits this line and the line isn't about the place itself: a generic temple photo on "the
            # kingdom united" or "hills and fields" reads as wrong (critic T11, test render 2026-12-18)
            continue
        q, pick, title = free[best]
        ser = series(title)
        # the place's own photo sets (dozens of views of the temple) are fine; an outside series is capped
        if not local and per_series.get(ser, 0) >= SERIES_MAX:     # 16 photos of one 2023 conference stage = one repeated look
            free = [x for x in free if series(x[2]) != ser]
            continue
        # look at it on this line; no answer (or the limit is reached): only a photo of the story's own place stays
        seen = look(beats[i], q, pick, title) if not dry and asked < PHOTO_CHECKS else None
        asked += 1
        if seen is False or (seen is None and not dry and not local):
            refused.add(i)          # the photo stays in the pool: it may fit another line
            continue
        free.pop(best)
        per_series[ser] = per_series.get(ser, 0) + 1
        shot = {"search": q, "pick": pick, "sources": _sources(board), "motion": MOTIONS[len(added) % len(MOTIONS)],
                "prompt": "", "label": "", "quote": "", "video": False, "enhanced": "real_photo"}
        if not dry:
            if len(beats[i]["shots"]) == 1 and short(i):
                beats[i]["shots"] = [shot]      # too short for two pictures: the real photo stands alone
            elif len(beats[i]["shots"]) == 2:
                shot["motion"] = beats[i]["shots"][1].get("motion") or shot["motion"]
                beats[i]["shots"][1] = shot
            else:
                beats[i]["shots"].append(shot)
        taken.add(i)
        added.append((i, title))
    if log:
        log.event("enhance", f"real photos: +{len(added)} second shots (wanted {want}, {len(pool)} relevant Commons "
                             f"photos, {len(refused)} did not fit their line): " + ", ".join(f"b{i}" for i, _ in added))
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


MAX_RUN = 9                  # critic T8 / CLAUDE.md: a graphic at least every 9 beats
HEADLINES = {"fact": "ON RECORD", "debunked": "THE REAL EXPLANATION", "disputed": "EXPERTS DISAGREE"}


def _publisher(url: str) -> str:
    host = re.sub(r"^https?://(www\.)?", "", url.strip()).split("/")[0]
    return host


def evidence_scenes(board: dict[str, Any], log=None, dry: bool = False) -> int:
    """critic T8 (owner 2026-12-18 'focus more on editing'): break every run of more than MAX_RUN beats without a
    map/document/checklist/split by turning one PROVEN beat into a document scene: the claims table's verbatim `quote`
    from its STRONG source, highlighted, over that beat's own narration. Never a clip/hero beat, a chapter's first beat,
    or a beat next to another document; legends are never shown as evidence. Returns how many were added."""
    from .writer import source_tier
    beats = board["beats"]
    proof: dict[int, dict] = {}
    for c in board.get("claims") or []:
        q = (c.get("quote") or "").strip()
        strong = [u for u in c.get("sources") or [] if source_tier(u) == "strong"]
        if c.get("status") not in HEADLINES or not strong or not 40 <= len(q) <= 320:
            continue
        for i in c.get("beats") or []:
            proof.setdefault(i, {**c, "_src": strong[0]})

    def graphic(i: int) -> bool:
        return (beats[i].get("scene") or {}).get("type") in ("map", "document", "checklist", "split")

    def doc(i: int) -> bool:
        return 0 <= i < len(beats) and (beats[i].get("scene") or {}).get("type") == "document"

    def ok(i: int) -> bool:
        bt = beats[i]
        sh = bt.get("shots") or []
        return (i in proof and not bt.get("scene") and i > 0 and bt.get("chapter") == beats[i - 1].get("chapter")
                and not any(x.get("clip") or x.get("video") or x.get("hero") or x.get("inset") for x in sh)
                and not doc(i - 1) and not doc(i + 1))

    added, dead = [], set()
    while True:
        g = [-1] + [i for i in range(len(beats)) if graphic(i)] + [len(beats)]
        runs = [(a, b) for a, b in zip(g, g[1:]) if b - a - 1 > MAX_RUN and (a, b) not in dead]
        if not runs:
            break
        a, b = max(runs, key=lambda r: r[1] - r[0])
        mid = (a + b) / 2
        cand = sorted((i for i in range(a + 1, b) if ok(i)), key=lambda i: abs(i - mid))
        if not cand:
            dead.add((a, b))
            continue
        i = cand[0]
        c = proof[i]
        if not dry:
            bt = beats[i]
            bt["scene"] = {"type": "document", "fact": {
                "title": _publisher(c["_src"]), "source": c["_src"], "headline": HEADLINES[c["status"]],
                "paragraphs": [c["quote"]], "highlight": [c["quote"]]}}
            bt["shots"] = []
            bt["visual"] = f"document: {c['claim'][:120]}"
        else:
            beats[i] = {**beats[i], "scene": {"type": "document"}}     # so the next run sees it
        added.append((i, c["claim"][:60]))
    if log and added:
        log.event("enhance", f"evidence scenes: +{len(added)} documents from the claims table (critic T8): "
                             + ", ".join(f"b{i}" for i, _ in added))
    if dry:
        for i, t in added:
            print(f"document beat {i:3d}: {t}")
    return len(added)


FOOTAGE_MIN = int(os.getenv("FOOTAGE_MIN", "10"))    # owner 2026-12-20 "add more real videos" (was 6)
FOOTAGE_GAP = 4                                        # beats between auto footage shots (spread through the film)
# related stock kinds that show ANOTHER building: never on an auto top-up (a Rajasthan fort on a Konark line);
# nature, weather and daily life are fine as related footage
PLACE_KINDS = {"india temple", "rajasthan fort", "stone carving india"}


def file_queries(search: str, names: dict[str, int]) -> list[str]:
    """What to look for as VIDEO when the photo is named by its file. "Fight with Ghatotkacha, Scene From the Story of ..., LACMA M.82"
    found nothing, so Barbarika got 1 real clip instead of 10 (2026-12-27). Kept: the first short name in it, and the name that
    stands in most photos of this video (Gandikota, Srisailam)."""
    t = re.sub(r"(?i)^file:|(?:\.\w{3,4})?(?:#\d+)?$", "", search.strip())
    first = re.split(r",| - |\(|\b(?:from|at|behind|in|with|and|of the|PIC|IMG|DSC\w*)\b", t)[0]
    words = [w for w in first.replace("_", " ").split() if not re.search(r"\d", w)]
    while words and (words[0][:1].islower() or words[0] in ("A", "An", "The")):
        words.pop(0)
    out = [" ".join(words)] if 2 <= len(words) <= 4 and any(w[:1].isupper() for w in words[1:]) else []
    main = [w for w in re.findall(r"[A-Z][a-z]{4,}", t) if names.get(w, 0) >= 3 and w not in NOT_A_PLACE]
    return list(dict.fromkeys(out + sorted(main, key=lambda w: -names[w])[:1]))


# words of file names that name no place: alone they would bring any clip (a god's name brings dance shows)
NOT_A_PLACE = {"Temple", "Temples", "India", "Indian", "Pradesh", "Andhra", "Telangana", "River", "Reservoir", "Museum", "Hindu", "Folio", "Scene", "Story", "Statue",
               "Sculpture", "Mahabharata", "Krishna", "Shiva", "Vishnu", "Century", "View", "Painting", "Illustrated", "Razmnama", "Persian", "Translation", "Karnataka",
               "Bhima", "Arjuna", "Karna", "Shyam", "Drona", "Duryodhana", "Kurukshetra", "Rama", "Ravana", "Hanuman", "Ganesha", "Nandi", "Durga"}


def footage_shots(board: dict[str, Any], log=None, dry: bool = False, probe=None) -> int:
    """Every video gets at least FOOTAGE_MIN real video shots: real-photo shots (the script's own or real_photos')
    become `footage` shots, query = the photo's own search (the place) with the line as the related-kind hint, so a
    shot with no exact clip gets related nature/daily-life footage, and no clip at all = the same photo as before.
    Only queries that return candidates right now are used (`probe`: query -> bool, default footage.candidates)."""
    from . import footage
    beats = board["beats"]
    have = [i for i, b in enumerate(beats) for sh in (b.get("shots") or []) if sh.get("footage")]
    want = FOOTAGE_MIN - len(have)
    if want <= 0:
        return 0
    known: dict[str, bool] = {}
    import time
    t_end = time.time() + float(os.getenv("FOOTAGE_PROBE_S", "300"))   # searches are slow when Commons is busy

    def ok(q: str) -> bool:
        if q not in known:
            if time.time() > t_end:
                return False
            try:
                known[q] = bool(probe(q) if probe else footage.exists(q))
            except Exception:  # noqa: BLE001 - a search outage = no footage for this query
                known[q] = False
        return known[q]

    def hint(b: dict) -> str:   # never "setting"/"weather": "a few white clouds" gave monsoon clips, then a frog (Kailasa)
        st = (b.get("shots") or [{}])[0].get("still") or {}
        return " ".join(str(st.get(k, "")) for k in ("subject", "moment"))

    names: dict[str, int] = {}
    for f in {sh["search"] for b in beats for sh in (b.get("shots") or []) if str(sh.get("search") or "").lower().startswith("file:")}:
        for w in set(re.findall(r"[A-Z][a-z]{4,}", f)):
            names[w] = names.get(w, 0) + 1

    def queries(sh: dict, b: dict) -> list[str]:
        if not sh["search"].lower().startswith("file:"):
            return footage.related_queries(sh["search"], hint(b))
        own = file_queries(sh["search"], names)
        return own + [q for q in footage.related_queries(" ".join(own), hint(b) + " " + sh["search"]) if q in {r for _, r in footage.RELATED}]

    cands = []
    for i, b in enumerate(beats):
        if i < 2 or b.get("scene") or b.get("reveal") or not b.get("shots"):
            continue
        for k, sh in enumerate(b["shots"]):
            if sh.get("search") and not (sh.get("clip") or sh.get("video") or sh.get("inset") or sh.get("footage")
                                         or sh.get("clip_from") == "photo"):
                cands.append((i, k))
                break
    # spread: one per stretch of FOOTAGE_GAP beats, chapter openings first (establishing shots of the real place)
    opens = {i for i, b in enumerate(beats) if i and b.get("chapter") != beats[i - 1].get("chapter")}
    cands.sort(key=lambda ik: (not any(o <= ik[0] <= o + 2 for o in opens), ik[0]))
    taken = list(have)
    added = []
    for i, k in cands:
        if len(added) >= want:
            break
        if any(abs(i - t) < FOOTAGE_GAP for t in taken):
            continue
        sh = beats[i]["shots"][k]
        qs = [q for q in queries(sh, beats[i]) if q not in PLACE_KINDS]
        # one theme at most twice: 5 of Kailasa's 10 were "night sky stars" (2026-12-24)
        q = next((q for q in qs[:4] if (q == sh["search"] or sum(q == a for _, a in added) < 2) and ok(q)), None)
        if not q:
            continue
        if not dry:
            sh["footage"] = q
            sh["footage_related"] = q != sh["search"]
            sh["enhanced"] = "footage"
        taken.append(i)
        added.append((i, q))
    if log:
        log.event("enhance", f"footage: +{len(added)} real video shots (had {len(have)}, want {FOOTAGE_MIN}): "
                             + ", ".join(f"b{i} {q!r}" for i, q in added))
    if dry:
        for i, q in added:
            print(f"beat {i:3d}: footage {q!r}")
    return len(added)


def apply(board: dict[str, Any], log=None) -> dict[str, Any]:
    try:
        proof_inset(board, log)
    except Exception as exc:  # noqa: BLE001
        if log:
            log.event("enhance", f"proof inset skipped: {type(exc).__name__} {exc}")
    try:
        evidence_scenes(board, log)      # before the photo top-up, so photos aren't spent on beats that become documents
    except Exception as exc:  # noqa: BLE001
        if log:
            log.event("enhance", f"evidence scenes skipped: {type(exc).__name__} {exc}")
    try:
        real_photos(board, log)
    except Exception as exc:  # noqa: BLE001 - an enhancement must never stop a render
        if log:
            log.event("enhance", f"real photos skipped: {type(exc).__name__} {exc}")
    try:
        footage_shots(board, log)        # after the photo top-up: its photos become real video where clips exist
    except Exception as exc:  # noqa: BLE001
        if log:
            log.event("enhance", f"footage skipped: {type(exc).__name__} {exc}")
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
