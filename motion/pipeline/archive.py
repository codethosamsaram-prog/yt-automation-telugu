"""Real photos from free, keyless archives: no AI quota, so a run never falls back to placeholder cards.

    python -m pipeline.archive "SR-71 Blackbird flight"            # candidates + numbered contact sheet
    python -m pipeline.archive "SR-71 Blackbird flight" --source nasa

Sources, all free and keyless:
  wikimedia : Wikimedia Commons (public domain / CC BY / CC BY-SA only, reuses ytauto.visuals._commons rules)
  nasa      : NASA Image and Video Library (images-api.nasa.gov), generally public domain
  openverse : Openverse (api.openverse.org), filtered to licences allowing commercial use + modification
  met       : The Metropolitan Museum of Art (public-domain objects only, CC0): Indian sculpture, temple art
  artic     : Art Institute of Chicago (public-domain works only, CC0): paintings, miniatures, sculpture
              (both found via github.com/public-apis/public-apis; best for temple/mythology/history topics)

Stage 1 (Claude) runs the CLI, LOOKS at the contact sheet and writes the chosen file into the scene
("image": "<path>"). A scene that only has "search" gets candidate #1 automatically (fetch()).
Every candidate is cached in cache/archive/<slug>/ with its credit, so re-runs cost nothing.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
from ytauto import settings  # noqa: E402

CACHE = ROOT / "cache" / "archive"
UA = {"User-Agent": settings.USER_AGENT}
MIN_W, MIN_H = 1100, 600
OK_LICENSES = ("public domain", "pd", "cc0", "cc by", "cc-by", "no restrictions", "by", "by-sa")
# ISRO's own photos on Commons are GODL-India (free reuse with credit, commercial too) and mostly WebP. Both were dropped, so
# "Vikram lander" returned other Moon pictures (2026-12-22). Only for ISRO searches and files named exactly: in other
# searches it would shift boards' `pick`s.
ISRO_QUERY = re.compile(r"chandrayaan|vikram lander|pragyan|lvm3|gslv|pslv|isro|aditya-l1|gaganyaan|samudrayaan|sriharikota", re.I)


def _get(url: str, **kw) -> requests.Response:
    """GET that honours 429 Retry-After (Wikimedia rate-limits bursts) instead of failing the source."""
    import time
    timeout = kw.pop("timeout", 40)
    headers = {**UA, **kw.pop("headers", {})}
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=timeout, headers=headers, **kw)
        except requests.ConnectTimeout:       # a slow server is not a dropped connection: do not wait 4 times
            raise
        except requests.ConnectionError:      # one dropped connection made a named photo "unavailable" (2026-12-24)
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))
            continue
        if r.status_code not in (429, 502, 503, 504):      # a passing server fault too (Commons gave a 503, 2027-01-02)
            r.raise_for_status()
            return r
        time.sleep(min(20.0, float(r.headers.get("Retry-After") or 2 ** (attempt + 1))))
    r.raise_for_status()
    return r


STOP = {"the", "a", "an", "of", "in", "on", "at", "and", "to", "for", "with", "from", "by"}
JUNK = re.compile(r"anniversar|festival|celebrat|ceremony|commemorat|logo|poster|exhibit|visitor|"
                  r"event|reunion|lecture|panel|award|portrait of|selfie|stamp|coin|model kit|toy", re.I)


def score(c: dict, query: str) -> float:
    """Relevance: query words in the title (full weight) or description (half), minus event/junk photos.
    Wikimedia gets a small bonus: it's the best archive for history; NASA's search ranks by recency."""
    words = [w for w in re.findall(r"[a-z0-9]+", query.lower()) if w not in STOP]
    title, desc = c["title"].lower(), c.get("desc", "").lower()
    hit = sum(1.0 if w in title else 0.5 if w in desc else 0 for w in words) / max(1, len(words))
    junk = 0.7 if JUNK.search(title) or JUNK.search(desc[:300]) else 0
    return hit - junk + (0.15 if c.get("provider") == "wikimedia" else 0) - 0.01 * c.get("rank", 0)


def _slug(query: str, source: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", query.lower()).strip("-")[:48]
    cut = "cut3" if crop_top(query) is not None else ""   # close-ups are cut differently since 2027-01-01: never an old one
    return f"{base}-{source}-{hashlib.md5((query + cut).encode()).hexdigest()[:6]}"


def _clean(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


# ---------- sources: each returns [{url, w, h, title, license, author, source_url, provider}] ----------

def exact(query: str) -> bool:
    """"File:Name.jpg" names one Commons file. It is read directly, not searched, so a busy search server or a changed
    ranking can never swap the photo (2026-12-24: Commons search answered "too busy" for hours)."""
    return query.lower().startswith("file:")


def crop_top(query: str) -> int | None:
    """"File:Name.jpg#12" = a wide close-up cut from the photo, starting 12% down. "#" can never be in a Commons title."""
    m = re.search(r"#(\d{1,2})$", query) if exact(query) else None
    return int(m[1]) if m else None


def licence_ok(lic: str, isro: bool = False) -> bool:
    """May a Commons photo with this licence be shown? The script gate asks the same question (2027-01-01: two GFDL / FAL
    photos passed the gate, were refused here, and 12 lines would have shown a palace or a portrait instead)."""
    low = lic.lower()
    parts = low.replace(" ", "-").split("-")
    return (any(low.startswith(ok) for ok in OK_LICENSES[:5]) or (isro and low.startswith("godl"))) and not {"nc", "nd"} & set(parts)


def wikimedia(query: str, n: int) -> list[dict]:
    import time
    find = {"titles": query.split("#")[0], "redirects": 1} if exact(query) else {
        "generator": "search", "gsrnamespace": 6, "gsrsearch": f"{query} filetype:bitmap", "gsrlimit": 30}
    # Commons answers HTTP 200 + {"error": {"code": "cirrussearch-too-busy-error"}} under load (3 of 4 searches on
    # 2026-12-20). That used to read as "no photos": picks vanished and renders died. Retry, then FAIL the source
    # (so search() doesn't cache an empty list and the board's fallbacks take over).
    for attempt in range(5):
        r = _get("https://commons.wikimedia.org/w/api.php", params={
            "action": "query", "format": "json", **find, "prop": "imageinfo",
            "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920})   # a standard thumb width; 1080p
        js = r.json()
        if "error" not in js:
            break
        time.sleep(1.5 * 2 ** attempt)
    else:
        raise RuntimeError(f"Commons search error: {js['error'].get('code')}")
    out = []
    for p in sorted(js.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = _clean(meta.get("LicenseShortName", {}).get("value", ""))
        # a file named exactly keeps ISRO's licence whatever its name says (2027-01-01: "TV-D1 mission stacking operations"
        # has neither "ISRO" nor "Gaganyaan" in it, came back empty, and the robot video ran out of photos)
        isro = exact(query) or bool(ISRO_QUERY.search(query))
        if ii.get("mime") not in ("image/jpeg", "image/png") and not (isro and ii.get("mime") == "image/webp"):
            continue
        if not licence_ok(lic, isro):
            continue
        full = ii.get("thumburl") or ii["url"]
        # Wikimedia serves thumbnails only at standard widths now (2400 -> a /3840px- URL, 2026-12-20), so the old
        # "/2400px-" -> "/480px-" swap stopped matching and every contact-sheet preview pulled the full file
        out.append({"url": full, "preview": re.sub(r"/\d+px-", "/500px-", full) if "/thumb/" in full else full,
                    "w": ii.get("width", 0), "h": ii.get("height", 0),
                    "title": p["title"].removeprefix("File:"), "license": lic,
                    "author": _clean(meta.get("Artist", {}).get("value", ""))[:80] or "Unknown",
                    "source_url": ii.get("descriptionurl", ""), "provider": "wikimedia"})
    return out[: n * 2]


def nasa(query: str, n: int) -> list[dict]:
    r = _get("https://images-api.nasa.gov/search", params={"q": query, "media_type": "image", "page_size": 40})
    r.raise_for_status()
    out = []
    items = [(item, (item.get("data") or [{}])[0]) for item in r.json().get("collection", {}).get("items", [])]
    items.sort(key=lambda it: -score({"title": it[1].get("title", ""), "desc": it[1].get("description", "")[:400], "provider": "nasa"}, query))
    def manifest(nid: str) -> list[str]:  # ~orig / ~large / ~medium / ~thumb renditions
        try:
            assets = requests.get(f"https://images-api.nasa.gov/asset/{nid}", timeout=30, headers=UA).json()
            return [a["href"].replace("http://", "https://") for a in assets["collection"]["items"]]
        except Exception:  # noqa: BLE001
            return []
    items = [(item, d) for item, d in items[: n * 2] if d.get("nasa_id")]
    with ThreadPoolExecutor(6) as ex:
        manifests = list(ex.map(lambda it: manifest(it[1]["nasa_id"]), items))
    for (item, d), hrefs in zip(items, manifests):
        nid = d["nasa_id"]
        pick = next((h for tag in ("~large.jpg", "~orig.jpg", "~medium.jpg") for h in hrefs if h.endswith(tag)), None)
        if not pick:
            continue
        prev = next((h for tag in ("~small.jpg", "~thumb.jpg", "~medium.jpg") for h in hrefs if h.endswith(tag)), pick)
        out.append({"url": pick, "preview": prev, "w": 0, "h": 0, "title": d.get("title", nid),
                    "license": "Public domain (NASA)", "author": d.get("photographer") or d.get("center") or "NASA",
                    "source_url": f"https://images.nasa.gov/details/{nid}", "provider": "nasa",
                    "desc": _clean(d.get("description", ""))[:400]})
    return out


def openverse(query: str, n: int) -> list[dict]:
    r = _get("https://api.openverse.org/v1/images/", timeout=20, params={
        "q": query, "license_type": "commercial,modification", "aspect_ratio": "wide", "size": "large",
        "page_size": 20, "mature": "false"})
    r.raise_for_status()
    out = []
    for it in r.json().get("results", []):
        lic = f"CC {it.get('license', '').upper()} {it.get('license_version') or ''}".strip()
        if it.get("license") in ("pdm", "cc0"):
            lic = "Public domain" if it["license"] == "pdm" else "CC0"
        out.append({"url": it["url"], "preview": it.get("thumbnail") or it["url"], "w": it.get("width") or 0, "h": it.get("height") or 0,
                    "title": it.get("title") or "untitled", "license": lic, "author": it.get("creator") or "Unknown",
                    "source_url": it.get("foreign_landing_url", ""), "provider": "openverse"})
    return out[: n * 2]


def met(query: str, n: int) -> list[dict]:
    """The Met (collectionapi.metmuseum.org, keyless): only isPublicDomain objects (CC0). Strong for Indian
    sculpture, temple art and miniature paintings (temple/mythology topics)."""
    r = _get("https://collectionapi.metmuseum.org/public/collection/v1.1/search",
             params={"q": query, "hasImages": "true", "limit": n * 2})   # v1/search retired 2026-10-01
    r.raise_for_status()
    ids = (r.json().get("objectIDs") or [])[: n * 2]

    def one(oid: int) -> dict | None:
        try:
            d = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}",
                             timeout=20, headers=UA).json()
        except Exception:  # noqa: BLE001
            return None
        if not d.get("isPublicDomain") or not d.get("primaryImage"):
            return None
        return {"url": d["primaryImage"], "preview": d.get("primaryImageSmall") or d["primaryImage"], "w": 0, "h": 0,
                "title": d.get("title") or "untitled", "license": "CC0 (The Met, public domain)",
                "author": d.get("artistDisplayName") or d.get("culture") or "The Met",
                "source_url": d.get("objectURL", ""), "provider": "met",
                "desc": " ".join(filter(None, [d.get("objectDate"), d.get("culture"), d.get("medium")]))[:200]}

    with ThreadPoolExecutor(6) as ex:
        return [c for c in ex.map(one, ids) if c]


def artic(query: str, n: int) -> list[dict]:
    """Art Institute of Chicago (api.artic.edu, keyless): public-domain works only (CC0), IIIF images."""
    r = _get("https://api.artic.edu/api/v1/artworks/search", headers={**UA, "AIC-User-Agent": settings.USER_AGENT},
             params={"q": query, "query[term][is_public_domain]": "true", "limit": n * 2,
                     "fields": "id,title,image_id,artist_display,date_display,thumbnail"})
    r.raise_for_status()
    out = []
    for d in r.json().get("data", []):
        if not d.get("image_id"):
            continue
        base = f"https://www.artic.edu/iiif/2/{d['image_id']}/full"
        th = d.get("thumbnail") or {}
        out.append({"url": f"{base}/1686,/0/default.jpg", "preview": f"{base}/400,/0/default.jpg",
                    "w": th.get("width") or 0, "h": th.get("height") or 0, "title": d.get("title") or "untitled",
                    "license": "CC0 (Art Institute of Chicago, public domain)",
                    "author": (d.get("artist_display") or "Art Institute of Chicago").split("\n")[0][:80],
                    "source_url": f"https://www.artic.edu/artworks/{d['id']}", "provider": "artic",
                    "desc": d.get("date_display") or ""})
    return out


def cleveland(query: str, n: int) -> list[dict]:
    """Cleveland Museum of Art Open Access (openaccess-api.clevelandart.org, keyless): CC0 works only. Strong for
    Chola bronzes, temple sculpture and Indian miniatures (added 2026-12-16 from the public-apis review)."""
    r = _get("https://openaccess-api.clevelandart.org/api/artworks/",
             params={"q": query, "has_image": 1, "cc0": 1, "limit": n * 2})
    r.raise_for_status()
    out = []
    for d in r.json().get("data", []):
        im = d.get("images") or {}
        big = (im.get("print") or im.get("web") or {})
        if not big.get("url"):
            continue
        out.append({"url": big["url"], "preview": (im.get("web") or big)["url"],
                    "w": int(big.get("width") or 0), "h": int(big.get("height") or 0),
                    "title": d.get("title") or "untitled", "license": "CC0 (Cleveland Museum of Art, public domain)",
                    "author": ((d.get("culture") or ["Cleveland Museum of Art"])[0])[:80],
                    "source_url": d.get("url", ""), "provider": "cleveland",
                    "desc": " ".join(filter(None, [d.get("creation_date"), d.get("technique")]))[:200]})
    return out


SOURCES = {"wikimedia": wikimedia, "nasa": nasa, "openverse": openverse, "met": met, "artic": artic, "cleveland": cleveland}


# ---------- download, filter, cache ----------

def _fits(w: int, h: int) -> bool:
    return w >= MIN_W and h >= MIN_H and 1.05 <= w / h <= 2.4  # landscape, no panoramas, big enough for 1080p


def _front(w: int, h: int) -> tuple[int, int]:
    """Size of a framed photo on the 1920x1080 picture: a margin, so the slow push-in never cuts the head off; small ones
    enlarged 1.5x at most."""
    fh = min(1000, round(h * 1.5), round(1700 * h / w))
    return round(w * fh / h), fh


def _cut(w: int, h: int, crop: int) -> tuple[int, int, int, int]:
    """The close-up "#30" of a photo: it starts 30% down. A photo with little height to spare (3:2, 16:9) used to slide back up, so
    "#20", "#30" and "#45" were one and the same picture (robot video, 2027-01-01): now the cut gets tighter instead. From a photo
    too small to fill the screen it is 4:3, and _frame shows it framed."""
    ratio = 16 / 9 if w >= MIN_W else 4 / 3
    top = round(h * min(crop, 55 if w >= MIN_W else 25) / 100)   # deep cuts of a small photo were stamps in an empty frame
    ch = min(round(w / ratio), h - top)
    cw = min(w, round(ch * ratio))
    left = (w - cw) // 2
    return left, top, left + cw, top + ch


def _frame(im: Image.Image, c: dict, real: tuple[int, int] | None = None) -> Image.Image | None:
    """An exact photo that is upright, square or small, made wide: a close-up cut ("#12"), or the whole photo over a blurred,
    darkened copy of itself. The Veiled Rebecca is only on Commons as upright photos (2026-12-24). None = too small.
    `real`: the photo's true size when `im` is only its small preview, so the preview is framed exactly like the photo."""
    im = im.convert("RGB")
    size = real or im.size
    if c.get("crop") is not None:
        x0, y0, x1, y1 = _cut(*size, c["crop"])
        kx, ky = im.width / size[0], im.height / size[1]     # a preview is cut in the same place as the photo
        im, size = im.crop((round(x0 * kx), round(y0 * ky), round(x1 * kx), round(y1 * ky))), (x1 - x0, y1 - y0)
    w, h = im.size
    if _fits(*size):
        return im
    if w / h > 2.4:
        return None
    from PIL import ImageEnhance, ImageFilter
    bw, bh = 1920, 1080
    cw, ch = min(w, round(h * 16 / 9)), min(h, round(w * 9 / 16))
    back = im.crop(((w - cw) // 2, (h - ch) // 2, (w + cw) // 2, (h + ch) // 2)).resize((bw // 8, bh // 8), Image.LANCZOS)
    back = ImageEnhance.Brightness(back.filter(ImageFilter.GaussianBlur(7))).enhance(0.45).resize((bw, bh), Image.BICUBIC)
    front = im.resize(_front(*size), Image.LANCZOS)
    fh = front.height
    back.paste(front, ((bw - front.width) // 2, (bh - fh) // 2))
    return back


def _usable(c: dict) -> bool:
    """Big enough for 1080p in the shape it will be shown in."""
    w, h = c["w"], c["h"]
    if not c.get("exact"):
        return _fits(w, h)
    # chosen by name after looking at it, so a small old painting is allowed (shown framed, never blown up)
    return w >= 500 and h >= 440 if c.get("crop") is not None else _fits(w, h) or (h >= 440 and w >= 400 and w / h <= 2.4)


def _rel(p: Path) -> str:
    return str(p.relative_to(ROOT)).replace("\\", "/")


def _download_full(c: dict, dst: Path) -> bool:
    try:
        im = Image.open(io.BytesIO(_get(c["url"], timeout=90).content))
        im.load()
    except Exception:  # noqa: BLE001
        return False
    if c.get("exact"):
        im = _frame(im, c)
        if im is None:
            return False
    w, h = im.size
    if not _fits(w, h):
        return False
    im = im.convert("RGB")
    if w > 2600:
        im = im.resize((2600, round(h * 2600 / w)), Image.LANCZOS)
    im.save(dst, quality=92)
    return True


def _download_preview(c: dict, dst: Path) -> dict | None:
    try:
        im = Image.open(io.BytesIO(_get(c.get("preview") or c["url"], timeout=40).content))
        im.load()
    except Exception:  # noqa: BLE001
        return None
    if c.get("exact"):
        im = _frame(im, c, (c["w"], c["h"]) if c.get("w") and c.get("h") else None)
        if im is None:
            return None
    if im.width / max(1, im.height) < 1.0:  # a portrait can't fill a landscape frame
        return None
    im = im.convert("RGB")
    im.thumbnail((640, 640))
    im.save(dst, quality=85)
    return {**c, "preview_file": _rel(dst), "file": None}


def key(c: dict) -> str:
    """Identity of a candidate for 'already used in this video'."""
    return c.get("preview_file") or c["file"]


def _same(c: dict) -> str:
    """The photo itself, whatever search or source found it (2026-12-18 Ramappa: one Commons photo came back under two
    searches and showed twice)."""
    return "src:" + (c.get("source_url") or c.get("title") or key(c)).strip().lower() \
        + (f"#{c['crop']}" if c.get("crop") is not None else "")   # a close-up of a photo is its own shot


NEAR = 4   # dHash bits that may differ: only true near-copies (8 matched two different flood scenes with the same layout)


def _dhash(c: dict) -> int | None:
    """64-bit difference hash of the candidate's preview (cheap: a 9x8 greyscale thumbnail)."""
    try:
        from PIL import Image
        p = ROOT / (c.get("preview_file") or c.get("file") or "")
        with Image.open(p) as im:
            w, h = c.get("w") or 0, c.get("h") or 0
            if c.get("crop") is not None and w and h:
                x0, y0, x1, y1 = _cut(w, h, c["crop"])
                w, h = x1 - x0, y1 - y0
            if c.get("exact") and w and h and not _fits(w, h) and w / h <= 2.4:
                # framed: compare the photo, not its blurred border (2026-12-26 Barbarika: three different upright
                # paintings counted as one, and two of them would have been swapped for other pictures)
                fw, fh = (v * im.width / 1920 for v in _front(w, h))
                im = im.crop((round((im.width - fw) / 2), round((im.height - fh) / 2),
                              round((im.width + fw) / 2), round((im.height + fh) / 2)))
            g = list(im.convert("L").resize((9, 8)).getdata())
        return sum(1 << i for i in range(64) if g[(i // 8) * 9 + i % 8] > g[(i // 8) * 9 + i % 8 + 1])
    except Exception:  # noqa: BLE001 - no preview: rely on the name checks
        return None


def is_used(c: dict, used: set[str]) -> bool:
    if key(c) in used or _same(c) in used:
        return True
    h = _dhash(c)
    return h is not None and any(bin(h ^ int(u[2:], 16)).count("1") <= NEAR for u in used if u.startswith("h:"))


def mark(c: dict, used: set[str]) -> None:
    used.add(key(c))
    used.add(_same(c))
    h = _dhash(c)
    if h is not None:
        used.add(f"h:{h:x}")


STILL = 0.3   # grey levels (0-255) a slow 3 % push-in must change; ytauto/qa.py calls about 0.26 a frozen video


def looks_frozen(path: Path) -> bool:
    """An (almost) black or empty photo: the camera moves over it and nothing changes, so QA fails the finished video as frozen. 2026-12-27:
    a radio signal chart (0.007) cost Voyager 1 two renders; the stillest of 900 other pictures had 0.79."""
    import numpy as np
    try:
        im = Image.open(path).convert("RGB").resize((960, 540))
        near = im.resize((960, 540), Image.BICUBIC, box=(14, 8, 946, 532))
        return float(np.abs(np.asarray(im, dtype=np.int16) - np.asarray(near, dtype=np.int16)).mean()) < STILL
    except OSError:
        return False   # an unreadable file is handled where it is opened


def full(c: dict) -> str | None:
    """Full-resolution file for a candidate: downloaded on first use, cached next to its preview.
    None if it's unavailable or too small for 1080p."""
    if c.get("file") and (ROOT / c["file"]).exists():
        return c["file"]
    prev = ROOT / c["preview_file"]
    dst = prev.with_name(prev.stem + "_full.jpg")
    if dst.exists() or _download_full(c, dst):
        if looks_frozen(dst):
            print(f"[archive] {c.get('title', '')[:60]!r} is (nearly) one flat colour: it would look like a frozen screen, not used", flush=True)
            return None
        c["file"] = _rel(dst)
        return c["file"]
    return None


_DOWN: dict[str, float] = {}   # source -> time it may be asked again (circuit breaker)
DOWN_S = 600


def search(query: str, n: int = 8, sources: list[str] | None = None) -> list[dict]:
    """Up to n candidates as small previews, best-scored first across sources. Cached per query."""
    import time
    sources = ["wikimedia"] if exact(query) else sources or list(SOURCES)
    # a source that answered 429 after all retries is rate-limiting this runner: skip it for 10 min instead of
    # spending ~30 s of retries on every search (2026-12-20 Roopkund render: Openverse 429 on ~40 searches in a row)
    folder = CACHE / _slug(query, "+".join(sources))   # cache key = the sources ASKED FOR, not the live ones
    index = folder / "candidates.json"
    if index.exists():
        return json.loads(index.read_text(encoding="utf-8"))
    folder.mkdir(parents=True, exist_ok=True)
    live = [s for s in sources if _DOWN.get(s, 0) <= time.time()]
    if live != sources and live:
        print(f"[archive] skipping rate-limited {sorted(set(sources) - set(live))} for {query!r}")
    skipped = set(sources) - set(live) if live else set()
    with ThreadPoolExecutor(len(sources)) as ex:
        results = {}
        for name, fut in [(s, ex.submit((lambda q, k: None) if s in skipped else SOURCES[s], query, n))
                          for s in sources]:
            try:
                results[name] = fut.result()
            except Exception as exc:  # noqa: BLE001
                print(f"[archive] {name}: {type(exc).__name__} {str(exc)[:100]}")
                results[name] = None
                if "429" in str(exc):
                    _DOWN[name] = time.time() + DOWN_S
    failed = [name for name in sources if results[name] is None]
    for name in sources:
        for rank, c in enumerate(results[name] or []):
            c["rank"] = rank
            if exact(query):
                c["exact"], c["crop"] = True, crop_top(query)
                if c["crop"] is None and c["h"] and c["w"] / c["h"] > 2.4:
                    c["crop"] = 0      # a panorama was refused and another picture shown: its middle fills the screen instead
    queue, seen = [], set()
    for c in sorted((c for name in sources for c in results[name] or []), key=lambda c: -score(c, query)):
        k = re.sub(r"\.(jpe?g|png|tiff?)$", "", c["title"].lower()).strip()  # same file mirrored on 2 sources
        if k in seen or (c["w"] and not _usable(c)):  # size known from the API: skip before downloading
            continue
        seen.add(k)
        queue.append(c)
    picked: list[dict] = []
    with ThreadPoolExecutor(3) as ex:  # upload.wikimedia.org 429s bursts
        futs = [ex.submit(_download_preview, c, folder / f"{i:02d}.jpg") for i, c in enumerate(queue[: n + 4])]
        for f in futs:
            got = f.result()
            if got and len(picked) < n:
                picked.append(got)
    for i, c in enumerate(picked, 1):
        c["n"] = i
    # Always cache a non-empty result, even if a source was down: a `pick` refers to the contact sheet
    # someone looked at, so the render must see exactly the same candidate list.
    if picked:
        index.write_text(json.dumps(picked, ensure_ascii=False, indent=1), encoding="utf-8")
    if failed:
        print(f"[archive] note: {', '.join(failed)} unavailable for {query!r}; cached what the others returned")
    return picked


# a contact sheet of many events is never a picture OF the subject (2026-12-23 Chandrayaan-3: "Vikram lander" gave
# "2023 Events montage 16-grid version": King Charles, a bombed tower, an earthquake)
COLLAGE = re.compile(r"montage|collage|\bgrid\b|contact sheet", re.I)
COMMON = STOP | {"file", "jpeg", "full", "view", "photo", "image", "picture", "old", "india", "indian", "launch", "vehicle", "model",
                 "one", "two", "surface", "taken", "temple", "ancient"}


def subject_words(*queries: str | None) -> set[str]:
    """The words that say WHAT a search is about; a photo title must share one to count as the same subject."""
    return {w for q in queries for w in re.findall(r"[a-z]{4,}", (q or "").lower())} - COMMON


def on_subject(c: dict, words: set[str]) -> bool:
    return not words or any(w in c["title"].lower() for w in words)


# Heritage places that share temple and god names. 2026-12-24 Kailasa: "Virupaksha temple Pattadakal" was shortened to
# "Virupaksha temple" while Commons was busy, and showed the Virupaksha temple at Hampi.
PLACES = ("hampi", "pattadakal", "ellora", "ajanta", "elephanta", "badami", "aihole", "kanchipuram", "mahabalipuram",
          "mamallapuram", "thanjavur", "tanjore", "madurai", "srirangam", "chidambaram", "gangaikonda", "darasuram",
          "belur", "halebid", "somnathpur", "lepakshi", "srisailam", "tirupati", "tirumala", "simhachalam", "ahobilam",
          "yaganti", "gandikota", "alampur", "sangameswaram", "amaravati", "nagarjunakonda", "warangal", "hanamkonda",
          "palampet", "ramappa", "golconda", "konark", "puri", "bhubaneswar", "khajuraho", "sanchi", "varanasi",
          "kedarnath", "badrinath", "somnath", "dwarka", "modhera", "rameswaram", "guruvayur", "sringeri", "udupi")


def wrong_place(c: dict, query: str) -> bool:
    """The search names a place, and this photo's title names only a different one."""
    asked = {p for p in PLACES if re.search(rf"\b{p}u?\b", query.lower())}
    title = c["title"].lower()
    # Ellora's Kailasa temple is cave 16; its ceiling search gave the Jain cave 32 (2026-12-24)
    caves = {int(n) for n in re.findall(r"\bcave[\s_]*(?:no\.?|number)?[\s_]*(\d+)", title)}
    if re.search(r"\bkailas\w* temple\b", query.lower()) and "ellora" in query.lower() and caves and 16 not in caves:
        return True
    named = {p for p in PLACES if re.search(rf"\b{p}u?\b", title)}
    # an art museum's search always answers with something: "Kailasa temple Ellora staircase" gave a staircase at Versailles (2026-12-24)
    if asked and c.get("provider") in ("met", "artic", "cleveland") and not any(p in title + " " + c.get("desc", "").lower() for p in asked):
        return True
    return bool(asked and named and not asked & named
                and not any(p in c.get("desc", "").lower() for p in asked))


def fetch(query: str, used: set[str] | None = None, sources: list[str] | None = None,
          about: set[str] | None = None, any_place: bool = False) -> dict:
    """The best candidate not yet used in this video whose full-size photo passes the size check.
    Tries a shorter query before giving up. `about`: only photos whose title shares one of these words."""
    used = used if used is not None else set()
    words = query.split()
    for q in [query] if exact(query) else dict.fromkeys([query, " ".join(words[:3]), " ".join(words[:2])]):
        for c in search(q, sources=sources):
            if COLLAGE.search(c["title"]) or not on_subject(c, about or set()):
                continue
            if not any_place and wrong_place(c, query):
                continue
            if not is_used(c, used) and full(c):
                mark(c, used)
                return c
    raise LookupError(f"no archive photo for {query!r}")


def credit_line(c: dict) -> str:
    return f"{c['title']} - {c['author']} ({c['license']}) via {c['provider']}: {c['source_url']}"


def contact_sheet(cands: list[dict], out: Path) -> Path:
    tw, th, cols = 480, 270, 4
    rows = max(1, -(-len(cands) // cols))
    sheet = Image.new("RGB", (cols * tw, rows * th), (12, 12, 12))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arialbd.ttf", 34)
    except OSError:
        font = ImageFont.load_default()
    for i, c in enumerate(cands):
        im = Image.open(ROOT / (c.get("preview_file") or c["file"])).convert("RGB")
        im.thumbnail((tw - 6, th - 6))
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(im, (x + (tw - im.width) // 2, y + (th - im.height) // 2))
        d.rectangle([x + 6, y + 6, x + 66, y + 50], fill=(250, 204, 21))
        d.text((x + 16, y + 8), str(c["n"]), font=font, fill=(0, 0, 0))
    sheet.save(out, quality=85)
    return out


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--source", action="append", choices=list(SOURCES))
    a = ap.parse_args()
    cands = search(a.query, a.n, a.source)
    for c in cands:
        print(f"#{c['n']} {key(c)}  {c['w']}x{c['h']}  [{c['provider']}] {c['title'][:70]} ({c['license']})")
    if cands:
        sheet = contact_sheet(cands, CACHE / f"{_slug(a.query, '+'.join(a.source or SOURCES))}.sheet.jpg")
        print(f"[sheet] {sheet}")
    else:
        print("[archive] nothing usable; try a broader query")
