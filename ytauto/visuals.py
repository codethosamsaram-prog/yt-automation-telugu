"""Step 3b: one visual per beat from $0 free tiers only (budget = "zero_extra_cost").

  ai_video    -> keyframe (Tier 2) animated by a free Hugging Face ZeroGPU Wan 2.1 Space (gradio_client),
                 hard 90 s limit; if the Space is busy/down the keyframe is used with a stronger 1.18x move.
  ai_image    -> Cloudflare Workers AI FLUX.1-schnell, backup Hugging Face Inference FLUX.1-schnell.
  stock_video -> Pexels, then Pixabay (1080p landscape b-roll).

Whatever the tier, two keyless free fallbacks follow so a run never stalls: a real public-domain / CC
photo from Wikimedia Commons (credited in the description), then a moody gradient card.
Each network provider gets up to 3 tries with exponential backoff before the next one is used.
"""

from __future__ import annotations

import base64
import io
import json
import random
import re
import shutil
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeout
from pathlib import Path
from typing import Any, Callable

import requests
from PIL import Image, ImageEnhance, ImageFilter

from . import settings

V = settings.CFG["visuals"]
assert settings.BUDGET == "zero_extra_cost"
OK_LICENSES = ("public domain", "pd", "cc0", "cc by", "cc-by", "no restrictions")


class NoMedia(RuntimeError):
    """This provider can't serve this beat (missing key, nothing found): move on, don't retry."""


def _prompt(visual: str) -> str:
    return f"{visual}. {V['style']}"


def _retry(fn: Callable[[], Any], attempts: int = 3) -> Any:
    for k in range(attempts):
        try:
            return fn()
        except NoMedia:
            raise
        except Exception:  # noqa: BLE001 - network / rate limit: back off
            if k + 1 == attempts:
                raise
            time.sleep(2 * 2 ** k)


# ---------- cache: QA re-renders must not spend the daily free quota again ----------

CACHE = settings.ROOT / "cache"


def _cached(kind: str, key: str, ext: str) -> tuple[Path, Path]:
    import hashlib
    h = hashlib.sha1(f"{kind}|{key}".encode("utf-8")).hexdigest()[:20]
    d = CACHE / kind
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{h}{ext}", d / f"{h}.json"


def cached_image(fn: Callable[[str], tuple[bytes, dict]]) -> Callable[[str], tuple[bytes, dict]]:
    def wrapper(visual: str) -> tuple[bytes, dict]:
        img, meta = _cached(fn.__name__, _prompt(visual), ".jpg")
        if img.exists() and meta.exists():
            return img.read_bytes(), {**json.loads(meta.read_text(encoding="utf-8")), "cached": True}
        data, m = fn(visual)
        img.write_bytes(data)
        meta.write_text(json.dumps(m), encoding="utf-8")
        return data, m
    wrapper.__name__ = fn.__name__
    return wrapper


_ZEROGPU_EXHAUSTED = False


# ---------- Tier 2: free AI images ----------

@cached_image
def cloudflare(visual: str) -> tuple[bytes, dict]:
    if not (settings.CF_ACCOUNT_ID and settings.CF_API_TOKEN):
        raise NoMedia("CF_ACCOUNT_ID / CF_API_TOKEN not set")
    url = (f"https://api.cloudflare.com/client/v4/accounts/{settings.CF_ACCOUNT_ID}"
           "/ai/run/@cf/black-forest-labs/flux-1-schnell")
    resp = requests.post(url, timeout=120, headers={"Authorization": f"Bearer {settings.CF_API_TOKEN}"},
                         json={"prompt": _prompt(visual)[:2000], "steps": V.get("flux_steps", 4)})
    if resp.status_code == 429:
        raise RuntimeError("cloudflare daily free neurons used up (429)")
    resp.raise_for_status()
    img = resp.json().get("result", {}).get("image")
    if not img:
        raise RuntimeError(f"cloudflare: no image in answer {resp.text[:150]}")
    return base64.b64decode(img), {"provider": "cloudflare-flux-schnell", "ai": True}


@cached_image
def hf_image(visual: str) -> tuple[bytes, dict]:
    if not settings.HF_TOKEN:
        raise NoMedia("HF_TOKEN not set")
    resp = requests.post("https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell",
                         timeout=180, headers={"Authorization": f"Bearer {settings.HF_TOKEN}"},
                         json={"inputs": _prompt(visual), "parameters": {"width": 1344, "height": 768,
                                                                          "num_inference_steps": 4}})
    if resp.status_code == 402:
        raise NoMedia("HF free inference credits used up (402); not paying")
    if resp.status_code == 403:
        raise NoMedia("HF token lacks the 'Make calls to Inference Providers' permission (403)")
    resp.raise_for_status()
    if not resp.headers.get("content-type", "").startswith("image/"):
        raise RuntimeError(f"hf: not an image: {resp.text[:150]}")
    return resp.content, {"provider": "hf-flux-schnell", "ai": True}


# ---------- keyless fallbacks ----------

def _commons(query: str, used: set[str]) -> tuple[bytes, dict] | None:
    resp = requests.get("https://commons.wikimedia.org/w/api.php", timeout=40, headers={"User-Agent": settings.USER_AGENT},
                        params={"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
                                "gsrsearch": f"{query} filetype:bitmap", "gsrlimit": 20, "prop": "imageinfo",
                                "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 2400})
    resp.raise_for_status()
    pages = sorted(resp.json().get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = re.sub(r"<[^>]+>", "", meta.get("LicenseShortName", {}).get("value", "")).strip()
        if p["title"] in used or ii.get("mime") not in ("image/jpeg", "image/png"):
            continue
        if not any(lic.lower().startswith(ok) for ok in OK_LICENSES) or "nc" in lic.lower().split("-"):
            continue
        w, h = ii.get("width", 0), ii.get("height", 0)
        if w < 1000 or h < 560 or w / max(h, 1) < 1.0:
            continue
        data = requests.get(ii.get("thumburl") or ii["url"], timeout=90, headers={"User-Agent": settings.USER_AGENT}).content
        if len(data) < 20000:
            continue
        artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()[:80] or "Unknown"
        used.add(p["title"])
        return data, {"provider": "wikimedia", "ai": False, "file": p["title"], "license": lic, "author": artist,
                      "source": ii.get("descriptionurl", "")}
    return None


def wikimedia(search: str, topic: str, used: set[str]) -> tuple[bytes, dict]:
    tries = [q for q in (search, " ".join(search.split()[:2]), topic) if q.strip()]
    for q in dict.fromkeys(tries):
        got = _commons(q, used)
        if got:
            return got
    raise NoMedia(f"no usable Commons photo for {tries}")


def card(seed: int) -> tuple[bytes, dict]:
    import numpy as np
    rnd = np.random.default_rng(seed)
    w, h = settings.W // 2, settings.H // 2
    y, x = np.mgrid[0:h, 0:w]
    cx, cy = rnd.uniform(0.3, 0.7) * w, rnd.uniform(0.3, 0.7) * h
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / max(w, h)
    base = np.array(random.Random(seed).choice([(30, 60, 70), (70, 45, 20), (25, 30, 60), (60, 20, 25)]), float)
    img = base[None, None, :] * np.clip(1.4 - d * 2.2, 0.05, 1.4)[..., None] + rnd.normal(0, 6, (h, w, 1))
    im = Image.fromarray(np.clip(img, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(3))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=92)
    return buf.getvalue(), {"provider": "card", "ai": False}


def image(visual: str, search: str, topic: str, used: set[str], seed: int, errors: list[str]) -> tuple[bytes, dict]:
    chain = [("cloudflare", lambda: cloudflare(visual)), ("hf", lambda: hf_image(visual))]
    if not settings.CF_ACCOUNT_ID:  # with Cloudflare configured, never fall back to mismatched stock photos
        chain.append(("wikimedia", lambda: wikimedia(search, topic, used)))
    for name, fn in chain:
        try:
            return _retry(fn, 1 if name == "wikimedia" else 3)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{name}: {type(exc).__name__} {str(exc)[:90]}")
    return card(seed)


# ---------- Tier 3: free stock video ----------

def pexels(query: str, used: set[str]) -> tuple[str, dict]:
    if not settings.PEXELS_API_KEY:
        raise NoMedia("PEXELS_API_KEY not set")
    resp = requests.get("https://api.pexels.com/videos/search", timeout=40, headers={"Authorization": settings.PEXELS_API_KEY},
                        params={"query": query, "orientation": "landscape", "size": "medium", "per_page": 15})
    resp.raise_for_status()
    for v in resp.json().get("videos", []):
        if str(v["id"]) in used or v.get("duration", 0) < 4:
            continue
        files = [f for f in v.get("video_files", []) if f.get("width") and f["width"] >= 1280 and f.get("file_type") == "video/mp4"]
        if not files:
            continue
        f = min(files, key=lambda f: abs(f["width"] - 1920))
        used.add(str(v["id"]))
        return f["link"], {"provider": "pexels", "ai": False, "author": v.get("user", {}).get("name", ""), "source": v.get("url", "")}
    raise NoMedia(f"pexels: nothing for '{query}'")


def pixabay(query: str, used: set[str]) -> tuple[str, dict]:
    if not settings.PIXABAY_API_KEY:
        raise NoMedia("PIXABAY_API_KEY not set")
    resp = requests.get("https://pixabay.com/api/videos/", timeout=40,
                        params={"key": settings.PIXABAY_API_KEY, "q": query[:100], "per_page": 15, "safesearch": "true"})
    resp.raise_for_status()
    for hit in resp.json().get("hits", []):
        if f"px{hit['id']}" in used or hit.get("duration", 0) < 4:
            continue
        vids = hit.get("videos", {})
        f = next((vids[k] for k in ("large", "medium") if vids.get(k, {}).get("url") and vids[k].get("width", 0) >= 1280), None)
        if not f:
            continue
        used.add(f"px{hit['id']}")
        return f["url"], {"provider": "pixabay", "ai": False, "author": hit.get("user", ""), "source": hit.get("pageURL", "")}
    raise NoMedia(f"pixabay: nothing for '{query}'")


def stock(query: str, out: Path, used: set[str], errors: list[str]) -> dict | None:
    queries = [q for q in dict.fromkeys([query, " ".join(query.split()[:2])]) if q.strip()]
    for name, fn in (("pixabay", pixabay),):   # Pexels off (owner 2026-12-20: Pexels stopped giving API keys)
        for q in queries:
            try:
                url, meta = _retry(lambda: fn(q, used))
                with requests.get(url, timeout=180, stream=True) as r:
                    r.raise_for_status()
                    with out.open("wb") as fh:
                        shutil.copyfileobj(r.raw, fh)
                if out.stat().st_size > 50_000:
                    return meta
            except NoMedia as exc:
                errors.append(str(exc))
                if "not set" in str(exc):
                    break
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{name}: {type(exc).__name__} {str(exc)[:90]}")
    return None


# ---------- Tier 1: free AI video (ZeroGPU Spaces) ----------

def _find_endpoint(client) -> tuple[str, list[str]]:
    info = client.view_api(return_format="dict", print_info=False)
    best = None
    for name, ep in info.get("named_endpoints", {}).items():
        params = [p["parameter_name"] for p in ep["parameters"]]
        if "prompt" not in params:
            continue
        score = ("video" in name) * 2 + ("generate" in name)
        if best is None or score > best[0]:
            best = (score, name, params)
    if not best:
        raise NoMedia("no endpoint with a 'prompt' parameter")
    return best[1], best[2]


def _space_job(space: str, visual: str, keyframe: Path, seconds: float) -> str:
    from gradio_client import Client, handle_file

    client = Client(space, token=settings.HF_TOKEN or None, verbose=False)
    api, params = _find_endpoint(client)
    kw: dict[str, Any] = {"prompt": _prompt(visual)[:900]}
    for p in params:
        if p in ("input_image", "image", "init_image"):
            kw[p] = handle_file(str(keyframe))
        elif p == "negative_prompt":
            kw[p] = V["negative"]
        elif p in ("duration_seconds", "duration"):
            kw[p] = min(5, max(2, round(seconds)))
        elif p == "width":
            kw[p] = 896
        elif p == "height":
            kw[p] = 512
        elif p == "randomize_seed":
            kw[p] = True
    job = client.submit(api_name=api, **kw)
    try:
        result = job.result(timeout=V.get("video_timeout_seconds", 90))
    except Exception:
        job.cancel()
        raise
    text = json.dumps(result, default=str)
    m = re.search(r'([^"\']+\.(?:mp4|webm|mov))', text)
    if not m or not Path(m.group(1)).exists():
        raise RuntimeError(f"space returned no video: {text[:150]}")
    return m.group(1)


def ai_video(visual: str, keyframe: Path, out: Path, seconds: float, errors: list[str]) -> dict | None:
    """Try each configured Space within one hard deadline; None means 'use the keyframe instead'."""
    global _ZEROGPU_EXHAUSTED
    clip_cache, _ = _cached("clips", visual + "|" + str(keyframe.stat().st_size), ".mp4")
    if clip_cache.exists():
        shutil.copy(clip_cache, out)
        return {"provider": "hf-space (cached)", "ai": True}
    if _ZEROGPU_EXHAUSTED:
        errors.append("ZeroGPU quota already exhausted this run")
        return None
    deadline = time.monotonic() + V.get("video_timeout_seconds", 90)
    pool = ThreadPoolExecutor(1)
    try:
        for space in V.get("video_spaces", []):
            left = deadline - time.monotonic()
            if left < 10:
                errors.append("video: out of time")
                break
            fut = pool.submit(_space_job, space, visual, keyframe, seconds)
            try:
                path = fut.result(timeout=left)
                shutil.copy(path, out)
                shutil.copy(path, clip_cache)
                return {"provider": f"hf-space:{space}", "ai": True}
            except FutureTimeout:
                errors.append(f"{space}: no result within the deadline")
                break  # the thread can't be killed; don't start another job behind it
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{space}: {type(exc).__name__} {str(exc)[:100]}")
                if "ZeroGPU" in str(exc) and "limit" in str(exc):  # one quota for every Space: stop asking
                    _ZEROGPU_EXHAUSTED = True
                    break
    finally:
        pool.shutdown(wait=False, cancel_futures=True)
    return None


# ---------- grading + driver ----------

def grade(data: bytes, out: Path) -> None:
    """Cover-crop to the frame and apply one moody grade so mixed sources look like one film."""
    im = Image.open(io.BytesIO(data)).convert("RGB")
    tw, th = settings.W, settings.H
    r = max(tw / im.width, th / im.height)
    im = im.resize((max(tw, round(im.width * r)), max(th, round(im.height * r))), Image.LANCZOS)
    left, top = (im.width - tw) // 2, max(0, (im.height - th) // 3)
    im = im.crop((left, top, left + tw, top + th))
    im = ImageEnhance.Contrast(im).enhance(1.12)
    im = ImageEnhance.Color(im).enhance(0.88)
    im = ImageEnhance.Brightness(im).enhance(0.92)
    im.save(out, "JPEG", quality=93)


def fetch_all(board: dict[str, Any], work: Path, log) -> list[dict]:
    """Fills beat['media'] = {kind: image|video, file, provider, ai, zoom?}."""
    used: set[str] = set()
    credits = []
    clips_made = 0
    for i, beat in enumerate(board["beats"]):
        errors: list[str] = []
        kind = beat["visual_type"]
        seconds = beat["end"] - beat["start"]
        media: dict[str, Any] | None = None
        if kind == "stock_video":
            clip = work / f"stock{i:03d}.mp4"
            meta = stock(beat.get("search") or beat["visual"][:60], clip, used, errors)
            if meta:
                media = {**meta, "kind": "video", "file": clip.name}
        if media is None:
            data, meta = image(beat["visual"], beat.get("search", ""), board.get("topic", ""), used, i, errors)
            img = work / f"img{i:03d}.jpg"
            grade(data, img)
            media = {**meta, "kind": "image", "file": img.name}
            if kind == "ai_video" and clips_made >= V.get("max_ai_video_clips", 2):
                media["zoom"] = V.get("zoom_fallback", 1.18)
                errors.append("ai_video cap reached: keyframe with a stronger move")
            elif kind == "ai_video":
                clip = work / f"aivid{i:03d}.mp4"
                vmeta = ai_video(beat["visual"], img, clip, seconds, errors)
                if vmeta:
                    clips_made += 1
                    media = {**vmeta, "kind": "video", "file": clip.name, "keyframe": img.name}
                else:
                    media["zoom"] = V.get("zoom_fallback", 1.18)  # stronger move stands in for the clip
        media["requested"] = kind
        alts = _alternates(beat, media, seconds, errors)
        if alts:
            beat["media_alt"] = alts
        if errors:
            media["fallback_reasons"] = errors[:6]
        beat["media"] = media
        credits.append(media)
        log.event("visuals", f"beat {i} {kind} -> {media['provider']} ({media['kind']})"
                  + (f" after: {'; '.join(errors[:3])}" if errors else ""))
    by: dict[str, int] = {}
    for c in credits:
        by[c["provider"]] = by.get(c["provider"], 0) + 1
    log.event("visuals", f"{len(credits)} visuals: {by}", providers=by)
    return credits


def _shots_needed(seconds: float) -> int:
    lo, hi = V.get("shot_seconds", [3.5, 5.5])
    from .editor import shot_count
    return shot_count(seconds, lo, hi)


_ALT_COUNT = [0]


def _alternates(beat: dict[str, Any], media: dict[str, Any], seconds: float, errors: list[str]) -> list[dict]:
    """Extra AI framings (close-up, wide) for beats long enough to need 2+ shots. Stock b-roll keeps rolling
    instead, and a failure here just means the editor punches in on the first image."""
    need = min(_shots_needed(seconds) - 1, max(0, V.get("max_alt_images", 10) - _ALT_COUNT[0]))
    if need <= 0 or not (media.get("ai") and media["kind"] == "image" or media.get("keyframe")):
        return []
    out = []
    i = int(re.sub(r"\D", "", media.get("keyframe") or media["file"]) or 0)
    for k in range(need):
        variant = V.get("alt_prompts", ["close-up detail shot"])[k % len(V.get("alt_prompts", [1]))]
        prompt = f"{beat['visual']}, {variant}"
        for fn in (cloudflare, hf_image):
            try:
                data, meta = _retry(lambda: fn(prompt))
                f = Path(media.get("keyframe") or media["file"]).with_name(f"alt{i:03d}_{k}.jpg")
                grade(data, settings.WORK / settings.today() / f.name)
                out.append({**meta, "kind": "image", "file": f.name})
                _ALT_COUNT[0] += 1
                break
            except Exception as exc:  # noqa: BLE001
                errors.append(f"alt {fn.__name__}: {str(exc)[:60]}")
    return out


def thumbnail_base(board: dict[str, Any], work: Path, log) -> Path:
    """A dedicated FLUX thumbnail when a free AI image tier answers, else the strongest beat image."""
    out = work / "thumb_base.jpg"
    errors: list[str] = []
    for fn in (cloudflare, hf_image):
        try:
            data, _ = _retry(lambda: fn(board["thumbnail_visual"] + ", bold single focal subject, extreme contrast, rim light"))
            grade(data, out)
            return out
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{fn.__name__}: {str(exc)[:80]}")
    log.event("thumbnail", f"no AI thumbnail ({'; '.join(errors)}); using a beat image")
    pick = next((b for b in board["beats"][:8] if b["media"]["provider"] != "card"), board["beats"][0])
    src = pick["media"].get("keyframe") or pick["media"]["file"]
    if src.endswith(".mp4"):  # grab a frame from the clip
        subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-ss", "1", "-i", str(work / src),
                        "-frames:v", "1", "-q:v", "2", str(out)], check=True)
    else:
        shutil.copy(work / src, out)
    return out
