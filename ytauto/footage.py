"""Real video footage for a shot (owner 2026-12-19: "add real video also", after comparing with ThinkDeep).

A storyboard shot {"footage": "varanasi ghat evening aarti", "footage_pick": 2, "search": "<photo fallback>"} plays a
REAL, freely licensed video clip instead of an AI image: Wikimedia Commons first (the exact place, CC/PD), then
Pixabay (Pexels off since 2026-12-20: no API keys any more). Only free licences that allow reuse with credit; never news channels' or other
YouTubers' footage. Every clip is credited in the description like the archive photos. Any failure returns None and
the shot falls back to its `search` photo, so footage never breaks a render.

    python -m ytauto.footage "konark sun temple"     # list the candidates (number = footage_pick)
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import requests

from . import settings

CACHE = settings.ROOT / "cache" / "footage"
UA = {"User-Agent": settings.USER_AGENT}   # Wikimedia answers 429 to an unknown agent on GitHub's runners (2026-12-19)
MAX_SECONDS = 8.0          # one shot is 2.5-4 s; keep a little slack for slow beats
MIN_SECONDS = 4.0
STOP = {"the", "and", "of", "in", "at", "temple", "india", "indian", "a", "with", "evening", "morning", "night"}


def _get(url: str, stream: bool = False, timeout: int = 40, **kw) -> requests.Response:
    """GET with 4 tries; a 429 waits for its Retry-After (max 30 s)."""
    headers = {**UA, **kw.pop("headers", {})}
    for k in range(4):
        try:
            r = requests.get(url, timeout=timeout, headers=headers, stream=stream, **kw)
            if r.status_code == 429 and k < 3:
                wait = r.headers.get("Retry-After", "")
                time.sleep(min(30, int(wait) if wait.isdigit() else 5 * 2 ** k))
                continue
            r.raise_for_status()
            return r
        except requests.HTTPError:
            raise
        except Exception:  # noqa: BLE001 - network: back off
            if k == 3:
                raise
            time.sleep(2 * 2 ** k)
    raise RuntimeError("unreachable")


BANNED = re.compile(r"japan|kyoto|china|chinese|pagoda|thailand|bangkok|nepal|tibet|bali|cambodia|angkor|vietnam|korea|"
                    r"usa|america|europe|desert|saguaro|christmas|church|mosque|buddhis|buddha|monk|myanmar|sri ?lanka|"
                    r"indonesia|malaysia|singapore|dubai|arab|egypt|mexico|peru|ital|france|spain|greece|turk|africa|"
                    r"brazil|cambod|laos|bhutan", re.I)   # wrong-country b-roll (AVOID list)


def _words(q: str) -> set[str]:
    """The query's meaningful words; a query of only generic words ('india temple') keeps them all."""
    allw = {w for w in re.findall(r"[a-z]{3,}", q.lower()) if w not in {"the", "and", "with"}}
    return {w for w in allw if w not in STOP} or allw


def _has(word: str, text: str) -> bool:
    """'konark' matches 'Konarka', 'ghat' matches 'ghats'."""
    return any(t.startswith(word) or word.startswith(t) and len(t) >= 4 for t in re.findall(r"[a-z]{3,}", text.lower()))


def relevant(query: str, text: str, every: bool) -> bool:
    """Stock sites return anything for a rare word (Pixabay gave Kyoto pagodas for 'konark'): stock needs EVERY query
    word in its tags; a Commons file title needs one. Wrong-country tags never pass."""
    want = _words(query)
    if query in _generic_queries():
        # a broad related query ('sunrise india') must match ALL its words, 'india' included: 'sunrise' alone gave a
        # 1927 Hollywood film on a Konark line (footage-check 2026-12-20)
        want, every = {w for w in re.findall(r"[a-z]{3,}", query.lower())}, True
    if not want or BANNED.search(text):
        return False
    hits = [w for w in want if _has(w, text)]
    return len(hits) == len(want) if every else bool(hits)


def _generic_queries() -> set[str]:
    return {q for _, q in RELATED}


def commons(query: str) -> list[dict]:
    """Wikimedia Commons videos whose TITLE shares a word with the query (its full-text search is noisy:
    'Hampi' returned clinical-trial explainers)."""
    for k in range(3):   # 'cirrussearch-too-busy-error' hits GitHub's shared runners now and then (2026-12-19)
        js = _get("https://commons.wikimedia.org/w/api.php", params={
            "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
            "gsrsearch": f"{query} filetype:video", "gsrlimit": 20, "prop": "videoinfo",
            "viprop": "url|size|mediatype|extmetadata"}).json()
        if "too-busy" not in str((js.get("error") or {}).get("code", "")):
            break
        if k < 2:            # it also waited after the last try: 75 s for each busy search ate the whole time (2026-12-27)
            time.sleep(5 * 2 ** k)
    if "error" in js or "query" not in js:
        print(f"[footage] commons {query!r}: {str(js.get('error') or 'no results')[:120]}", flush=True)
    out = []
    for p in sorted((js.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        vi = (p.get("videoinfo") or [{}])[0]
        meta = vi.get("extmetadata") or {}
        lic = (meta.get("LicenseShortName") or {}).get("value", "")
        w, h, dur = vi.get("width") or 0, vi.get("height") or 0, vi.get("duration") or 0
        if not relevant(query, p["title"], every=False) or w < 960 or w < h or dur < MIN_SECONDS:
            continue
        if not re.search(r"CC|Public domain|PD", lic, re.I) or re.search(r"\bNC\b|\bND\b", lic):
            continue
        author = re.sub(r"<[^>]+>", "", (meta.get("Artist") or {}).get("value", ""))[:80]
        out.append({"provider": "wikimedia", "url": vi["url"], "page": vi.get("descriptionurl", ""), "title": p["title"],
                    "author": author, "license": lic, "seconds": dur, "width": w})
    return out


def pexels(query: str) -> list[dict]:
    if not settings.PEXELS_API_KEY:
        return []
    js = _get("https://api.pexels.com/videos/search", headers={"Authorization": settings.PEXELS_API_KEY},
              params={"query": query, "orientation": "landscape", "per_page": 15}).json()
    out = []
    for v in js.get("videos", []):
        files = [f for f in v.get("video_files", []) if (f.get("width") or 0) >= 1280 and f.get("file_type") == "video/mp4"]
        slug = v.get("url", "").rstrip("/").split("/")[-1].replace("-", " ")
        if v.get("duration", 0) < MIN_SECONDS or not files or not relevant(query, slug, every=True):
            continue
        f = min(files, key=lambda f: abs(f["width"] - 1920))
        out.append({"provider": "pexels", "url": f["link"], "page": v.get("url", ""), "title": v.get("url", "").rstrip("/").split("/")[-1],
                    "author": (v.get("user") or {}).get("name", ""), "license": "Pexels License",
                    "seconds": v["duration"], "width": f["width"]})
    return out


def pixabay(query: str) -> list[dict]:
    if not settings.PIXABAY_API_KEY:
        return []
    js = _get("https://pixabay.com/api/videos/", params={"key": settings.PIXABAY_API_KEY, "q": query[:100],
                                                         "per_page": 15, "safesearch": "true"}).json()
    out = []
    for hit in js.get("hits", []):
        vids = hit.get("videos", {})
        f = next((vids[k] for k in ("large", "medium") if (vids.get(k) or {}).get("url") and vids[k].get("width", 0) >= 1280), None)
        if f and hit.get("duration", 0) >= MIN_SECONDS and relevant(query, hit.get("tags", ""), every=True):
            out.append({"provider": "pixabay", "url": f["url"], "page": hit.get("pageURL", ""), "title": hit.get("tags", ""),
                        "author": hit.get("user", ""), "license": "Pixabay Content License",
                        "seconds": hit["duration"], "width": f["width"]})
    return out


def candidates(query: str) -> list[dict]:
    """All candidates in a fixed order (Commons, Pixabay), so a footage_pick number stays stable. Pexels is OFF (owner
    2026-12-20: Pexels stopped giving API keys); pexels() is kept but never called."""
    out: list[dict] = []
    for fn in (commons, pixabay):
        try:
            out += fn(query)
        except Exception as exc:  # noqa: BLE001 - one source down must not hide the others
            print(f"[footage] {fn.__name__}: {type(exc).__name__} {str(exc)[:80]}", flush=True)
    return out


def exists(query: str) -> bool:
    """Is there any clip? The quick library is asked first, so a busy Commons does not use up the time."""
    for fn in (pixabay, commons):
        try:
            if fn(query):
                return True
        except Exception as exc:  # noqa: BLE001
            print(f"[footage] {fn.__name__}: {type(exc).__name__} {str(exc)[:80]}", flush=True)
    return False


# owner 2026-12-19: "if exact real video is not available take some random related video of it". A word in the query
# (or the line's English gloss) -> a broad Indian b-roll search that stock sites DO have.
# 2026-12-29: 'gold', 'money' and 'trade' no longer mean a market: an old gold coin or temple treasure got a modern street
RELATED = [(r"temple|shrine|mandir|gudi|god|deity|puja|pooja", "india temple"), (r"lamp|diya|deepam|aarti", "diya lamp"),
           (r"river|ganga|ganges|godavari|krishna", "india river"), (r"sea|coast|beach|ocean|ship|bay", "india beach"),
           (r"mountain|himalaya|peak|snow|glacier", "himalaya"), (r"forest|jungle|tiger|adivasi|tribal", "india forest"),
           (r"rain|monsoon|storm|flood|cloud", "india monsoon"), (r"village|farm|farmer|field|paddy", "india village"),
           (r"fort|palace|king|raja|empire|army|war|battle", "rajasthan fort"), (r"market|bazaar", "india market"),
           (r"city|hyderabad|delhi|mumbai|street|traffic", "india city"), (r"lake|pond|water", "india lake"),
           (r"sun|sunrise|sunset|dawn|sky", "sunrise india"), (r"fire|flame|burn", "fire flames"),
           (r"stone|rock|carving|sculpture|statue", "stone carving india"),
           # 2026-12-20 "add more real videos" (Pexels gone): atmosphere b-roll that Commons/Pixabay have plenty of and
           # that sits under almost any line of its kind (documentaries use it between story beats)
           (r"night|star|moon|mystery|secret|curse|ghost", "night sky stars"), (r"waterfall|falls", "waterfall"),
           (r"wave|tide|ocean|storm|sea", "ocean waves"), (r"cloud|sky|weather|wind|heaven", "clouds timelapse"),
           (r"fog|mist|haze|unknown|vanish|disappear", "fog forest"),
           (r"book|manuscript|scripture|palm leaf|inscription|record|text|history|story", "old book"),
           (r"incense|smoke|ritual|prayer|worship|puja|pooja", "incense smoke"), (r"candle|lamp|light|flame", "candle flame"),
           (r"sand|desert|dune", "desert sand"), (r"bird|crow|eagle|parrot|vulture", "birds flying"),
           (r"horse|chariot|cavalry", "horse running"), (r"cow|cattle|bull|nandi", "cow india")]


def related_queries(query: str, hint: str = "") -> list[str]:
    """The exact query first, then shorter versions of it (drop the leading place word), then broad related b-roll."""
    words = query.split()
    generic = STOP | {"lake", "river", "hill", "hills", "fort", "palace", "city", "village", "mountain", "forest", "sea",
                      "beach", "cave", "caves", "tower", "wall", "garden", "statue", "ruins", "old", "ancient", "sun"}
    specific = lambda q: {w for w in re.findall(r"[a-z]{3,}", q.lower())} - generic   # noqa: E731
    # a shorter query must keep a proper noun of the original (a place or name: 'Ellora', 'Lucknow'); dropping words
    # from 'radiocarbon dating' or 'Nanda Devi peak' gave 'dating' / 'peak' = unrelated stock (probe 2026-12-20)
    proper = {w for w in words[1:] if w[:1].isupper() and w.lower() not in generic}
    # a river's name alone is often a god's name: 'River Krishna' -> 'Krishna' brought butterflies (Sangameswaram, 2026-12-29)
    out = [query] + [" ".join(words[k:]) for k in range(1, len(words))
                     if specific(" ".join(words[k:])) and proper & set(words[k:])
                     and not (words[k - 1].lower() == "river" and k == len(words) - 1)]
    text = f"{query} {hint}".lower()
    # whole words only (Kailasa 2026-12-24: "sea" in "seated goddess" and "seasons" put a beach on a temple line)
    out += [q for pat, q in RELATED if re.search(rf"\b(?:{pat})(?:s|es)?\b", text)]
    return list(dict.fromkeys(out))


def fetch(query: str, pick: int | None, used: set[str], hint: str = "", exclude: set[str] | frozenset = frozenset()) -> dict | None:
    """{"file": 1920x1080 30 fps mp4 (<= 8 s, no audio), "seconds", credit fields, "related": bool} or None.
    No exact clip -> a related one (owner 2026-12-19); `hint` = the line's English gloss for picking the related kind."""
    for n, q in enumerate(q for q in related_queries(query, hint) if q == query or q not in exclude):
        got = _fetch(q, pick if n == 0 else None, used)
        if got:
            if n:
                print(f"[footage] no exact clip for {query!r}: related {q!r}", flush=True)
            return {**got, "related": bool(n)}
    return None


FIT_PROMPT = """One frame of a stock video clip, for a documentary about: {topic}.
While it is on screen the narrator says (Telugu): "{line}"
What the line's own picture shows: {gloss}
Would a viewer accept this clip as a natural picture for that line? Any view of the documentary's own place, close or wide, always fits. Mood and place pictures that belong to the story's world are fine.
An animal, beach, modern object, person or country that has nothing to do with the line is NOT fine.
A dim or unclear picture where a viewer cannot tell what it is, or a corridor, hallway, garage or empty room on a line that is not about that place, is NOT fine, even if it "could be part of" something in the story.
A green or blue screen background, an icon, a logo, clip art, a cartoon or an object on a plain studio-white background is NEVER fine, even when it shows the right thing: it looks unfinished in a documentary.
If the line only asks the viewer to subscribe, comment or share, it has no subject of its own: then the clip fits only if it clearly shows the documentary's own subject or place. People at leisure, jet skis, surfers, traffic or a plain sea are NOT fine there.
The clip was searched with the words "{wanted}": if the frame shows none of that and no plain link to the line, it is NOT fine.
Reply ONLY JSON: {{"shows":"<what is in the frame>","fits":true|false}}"""


def fits(file: str, topic: str, line: str, gloss: str = "", related: bool = True, wanted: str = "") -> bool:
    """Does this clip belong on this line? 2026-12-24: Kailasa's courtyard line showed a purple frog. No answer = an
    exact clip stays, a related one is not used (the shot's own real photo is always the safer picture)."""
    import tempfile
    from . import clip_judge
    try:
        with tempfile.TemporaryDirectory() as td:
            jpg = Path(td) / "f.jpg"
            subprocess.run([settings.binary("ffmpeg"), "-v", "error", "-y", "-ss", "1", "-i", file, "-vf", "scale=640:-2",
                            "-frames:v", "1", "-q:v", "4", str(jpg)], check=True, timeout=60)
            v = clip_judge.ask(jpg, FIT_PROMPT.format(topic=topic[:120], line=line[:300], gloss=gloss[:200] or "-", wanted=wanted[:80] or "-"), tries=3)
    except Exception as exc:  # noqa: BLE001 - a failed check must never stop a render
        print(f"[footage] fit check: {type(exc).__name__} {str(exc)[:80]}", flush=True)
        v = None
    ok = v["fits"] is True if v and "fits" in v else not related
    print(f"[footage] fit check {'ok' if ok else 'DROPPED'}: {(v or {}).get('shows', 'no answer')}"[:160], flush=True)
    return ok


def _one_shot(path: Path, start: float, total: float) -> tuple[float, float]:
    """(start, seconds) of the longest single shot in the window we would use. Stock and Commons clips are often
    edited montages; a hard cut INSIDE our 8 s piece reads as a glitch on top of our own cuts. PySceneDetect's
    ContentDetector (HSV frame difference, threshold 27 = its default) finds the cuts; without it, the old window."""
    try:
        from scenedetect import ContentDetector, detect
    except ImportError:
        return start, MAX_SECONDS
    end = min(total, start + 40.0) if total else start + 40.0
    try:
        scenes = detect(str(path), ContentDetector(threshold=27.0), start_time=start, end_time=end,
                        start_in_scene=True)
    except Exception as exc:  # noqa: BLE001 - a codec PySceneDetect can't read: keep the plain window
        print(f"[footage] scene detection skipped: {type(exc).__name__} {str(exc)[:60]}", flush=True)
        return start, MAX_SECONDS
    if len(scenes) <= 1:
        return start, MAX_SECONDS
    a, b = max(((s.get_seconds(), e.get_seconds()) for s, e in scenes), key=lambda se: se[1] - se[0])
    if b - a < 2.5:
        return start, MAX_SECONDS          # all tiny shots (a montage): nothing better to pick
    mid = (a + b) / 2                      # the middle of the shot, away from both cuts
    span = min(MAX_SECONDS, b - a - 0.2)
    print(f"[footage] {len(scenes)} shots in the clip; using the longest ({b - a:.1f}s)", flush=True)
    return max(a + 0.1, mid - span / 2), span


def motionless(path: Path) -> bool:
    """True when the clip stands still for 1.2 s or more. Chandrayaan-3 (render 43, 2026-12-23): a real night-sky clip
    that hardly moved ran 2.5 s and QA b_motion (freezedetect -60 dB, 2 s) rejected the finished video. A bit stricter
    than QA on purpose. Cached clips are tested too: the cache outlives a failed render."""
    err = subprocess.run([settings.binary("ffmpeg"), "-hide_banner", "-i", str(path), "-vf",
                          "freezedetect=n=-57dB:d=1.2", "-an", "-f", "null", "-"],
                         capture_output=True, text=True, errors="replace", timeout=120).stderr
    return "freeze_start" in err


def _fetch(query: str, pick: int | None, used: set[str]) -> dict | None:
    CACHE.mkdir(parents=True, exist_ok=True)
    # The query key only REMEMBERS which clip this query gave; the clip file itself is named by its source URL.
    # 2026-12-20 Konark (run 50637983414, QA a_no_repeated_photo): with the file named by the query, a second shot
    # with the same query downloaded the next candidate INTO THE SAME FILE, so both shots showed one clip.
    key = hashlib.sha1(f"{query}|{pick or 1}".encode()).hexdigest()[:16]
    meta_f = CACHE / f"{key}.json"
    if meta_f.exists():
        meta = json.loads(meta_f.read_text(encoding="utf-8"))
        hit = CACHE / meta.get("file", f"{key}.mp4")
        if meta["url"] not in used and hit.exists() and not motionless(hit):
            used.add(meta["url"])
            return {**meta, "file": str(hit)}
    cands = [c for c in candidates(query) if c["url"] not in used]
    if not cands:
        return None
    order = ([cands[pick - 1]] if pick and pick <= len(cands) else []) + cands
    for c in order[:6]:
        dst = CACHE / f"u{hashlib.sha1(c['url'].encode()).hexdigest()[:16]}.mp4"
        if dst.exists():      # this clip was cut before (another query found it): reuse the file
            meta = json.loads(dst.with_suffix(".json").read_text(encoding="utf-8")) if dst.with_suffix(".json").exists() else None
            if meta and motionless(dst):
                print(f"[footage] {c['title'][:50]}: hardly moves, skipped", flush=True)
                continue
            if meta:
                used.add(c["url"])
                if not meta_f.exists():
                    meta_f.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
                return {**meta, "file": str(dst)}
        raw = CACHE / f"{key}.src"
        try:
            with _get(c["url"], stream=True, timeout=180) as r:
                with raw.open("wb") as fh:
                    for chunk in r.iter_content(1 << 20):
                        fh.write(chunk)
            # skip a shaky first second; a long film starts with titles/intro, so take its middle part
            start = c["seconds"] * 0.3 if c["seconds"] > 40 else (1.0 if c["seconds"] >= MIN_SECONDS + 2 else 0.0)
            start, span = _one_shot(raw, start, c["seconds"])
            subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-ss", f"{start}", "-i", str(raw),
                            "-t", f"{span}", "-an", "-vf",
                            "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "19", str(dst)], check=True, timeout=300)
            secs = float(subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", str(dst)], capture_output=True, text=True,
                                        check=True).stdout.strip() or 0)
            if secs < 2.0:
                raise ValueError(f"only {secs:.1f}s")
            if motionless(dst):
                dst.unlink(missing_ok=True)
                raise ValueError("hardly moves")
        except Exception as exc:  # noqa: BLE001 - try the next candidate
            print(f"[footage] {c['provider']} {c['title'][:50]}: {type(exc).__name__} {str(exc)[:80]}", flush=True)
            continue
        finally:
            raw.unlink(missing_ok=True)
        meta = {k: c[k] for k in ("provider", "url", "page", "title", "author", "license")} | {"seconds": secs,
                                                                                               "file": dst.name}
        dst.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
        if not meta_f.exists():       # the query's default stays its FIRST clip
            meta_f.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
        used.add(c["url"])
        return {**meta, "file": str(dst)}
    return None


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    q = " ".join(sys.argv[1:]) or "varanasi ghat"
    for n, c in enumerate(candidates(q), 1):
        print(f"{n:2d}. [{c['provider']}] {c['seconds']:.0f}s {c['width']}px  {c['title'][:60]}  ({c['license']})  {c['page']}")
