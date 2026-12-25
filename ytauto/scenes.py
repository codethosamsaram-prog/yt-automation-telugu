"""AI-scene-first visuals: every beat is told with 1-3 cinematic AI shots of what the line SAYS
(people, action, emotion), not a museum photo of the object. Real archive photos still appear as
"evidence" insets and as the fallback when the free quota runs out.

Characters stay consistent: the storyboard's `characters` map ({"pilot": "1960s USAF test pilot, square
jaw, ..."}) is spliced into every prompt that mentions @pilot, and FLUX.2 [klein] also receives that
character's generated reference portrait as an input image.

Provider chain, all $0, all cached by prompt (re-renders never spend quota twice):
  -1. College A6000 GPU worker (gpu_worker/, ytauto/gpu.py): Z-Image-Turbo locally, no quota. Only when it's online,
     and only for shots without @character references.
  0. Hugging Face ZeroGPU   Tongyi-MAI/Z-Image-Turbo Space (Apache-2.0), 2048x1152, much sharper and more
     photoreal (tested 2026-11-28 vs Cloudflare klein: 2048 px vs 1344 px, real faces/cloth/water). Text-to-image
     only, so it takes shots WITHOUT @character references; the owner's HF_TOKEN, then FRIEND_n_HUGGING_KEY.
  1. Cloudflare Workers AI  @cf/black-forest-labs/flux-2-klein-4b   (reference images, 10k neurons/day)
  2. Cloudflare Workers AI  @cf/black-forest-labs/flux-1-schnell     (no references)
     (each Cloudflare step tries the owner's account, then CF_BACKUP_1..3 lent by friends)
  3. NVIDIA build.nvidia.com FLUX.1 [schnell]                        (one-time free credits)
  4. Hugging Face ZeroGPU   black-forest-labs/FLUX.2-klein-4B Space  (reference images, daily GPU quota)
  5. Pollinations.ai FLUX                                           (free; needs POLLINATIONS_TOKEN, else it
                                                                     stamps a watermark, so it's skipped)
  -> None: the caller falls back to the beat's archive photo.

    python -m ytauto.scenes "a pilot in an orange pressure suit in a dark cockpit" [--char pilot="..."]
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import re
import sys
from pathlib import Path

import requests
from PIL import Image, ImageEnhance

from . import settings

CACHE = settings.ROOT / "cache" / "scenes"
STYLE = settings.CFG.get("scenes", {}).get("style", (
    "cinematic film still, photorealistic, dramatic volumetric lighting, deep moody shadows, "
    "teal and orange color grade, shallow depth of field, anamorphic 16:9 composition, highly detailed, "
    "no text, no letters, no watermark"))
PORTRAIT = ("character reference portrait, head and shoulders, facing camera, soft studio light, plain dark grey "
            "background, photorealistic, sharp focus, no text")
W, H = 1344, 768  # 16:9-ish, multiples of 16; upscaled + graded to 1920x1080 afterwards

_dead: set[str] = set()  # providers that returned quota/permission errors this run: don't hammer them
stats = {"generated": 0, "cached": 0, "failed": 0, "providers": {}}


class Quota(RuntimeError):
    pass


class Skip(RuntimeError):
    """The provider can't make this kind of shot (e.g. needs references): try the next one, nothing is 'dead'."""


def expand(prompt: str, characters: dict[str, str | dict]) -> tuple[str, list[str]]:
    """'@pilot looks up' -> ('<pilot description> looks up', ['pilot'])."""
    used: list[str] = []

    def sub(m: re.Match) -> str:
        cid = m.group(1)
        if cid not in characters:
            return m.group(0)[1:]
        if cid not in used:
            used.append(cid)
        return f"({look(characters[cid])})"
    return re.sub(r"@([a-z0-9_]+)", sub, prompt), used


def _key(*parts: str) -> str:
    return hashlib.sha1("|".join(parts).encode("utf-8")).hexdigest()[:20]


# ---------- providers ----------

_cf_out: set[int] = set()  # indexes into settings.CF_ACCOUNTS whose daily free neurons are used up


def _cf(model: str, prompt: str, refs: list[Path], seed: int) -> bytes:
    """Try each configured Cloudflare account in order; an account that hits its daily limit is skipped
    for the rest of the run. Raises Quota only when every account is out."""
    why = ""
    for idx, (acct, token) in enumerate(settings.CF_ACCOUNTS):
        if idx in _cf_out:
            continue
        try:
            data = _cf_one(acct, token, model, prompt, refs, seed)
            stats["providers"][f"cf#{idx}"] = stats["providers"].get(f"cf#{idx}", 0) + 1
            return data
        except Quota as exc:
            _cf_out.add(idx)
            why = f": {exc}"
    raise Quota(f"all {len(settings.CF_ACCOUNTS)} cloudflare account(s) used up or not configured{why}")


def _cf_one(acct: str, token: str, model: str, prompt: str, refs: list[Path], seed: int) -> bytes:
    url = f"https://api.cloudflare.com/client/v4/accounts/{acct}/ai/run/{model}"
    hdr = {"Authorization": f"Bearer {token}"}
    if "flux-2" in model:  # FLUX.2 takes multipart form data; up to 4 reference images
        form = {"prompt": (None, prompt[:2000]), "width": (None, str(W)), "height": (None, str(H)),
                "seed": (None, str(seed))}
        for i, r in enumerate(refs[:4]):
            form[f"input_image_{i}"] = (r.name, r.read_bytes(), "image/jpeg")
        resp = requests.post(url, headers=hdr, files=form, timeout=180)
    else:
        resp = requests.post(url, headers=hdr, json={"prompt": prompt[:2000], "steps": 4, "seed": seed}, timeout=180)
    body = resp.text if resp.status_code != 200 else ""  # a 200 body is base64 image data: never pattern-match it
    if resp.status_code in (401, 403, 429) or "4006" in body or "daily free allocation" in body:
        # the real answer, without the account id (run logs are public): "quota" and "bad token" need different repairs
        raise Quota(f"HTTP {resp.status_code} {' '.join(body.replace(acct, '').split())[:120]}")
    if resp.status_code >= 400:
        raise RuntimeError(f"{model}: HTTP {resp.status_code} {body[:160]}")
    img = (resp.json().get("result") or {}).get("image")
    if not img:
        raise RuntimeError(f"{model}: no image in answer {resp.text[:160]}")
    return base64.b64decode(img)


def _hf_space(prompt: str, refs: list[Path], seed: int) -> bytes:
    from gradio_client import Client, handle_file
    try:
        client = Client("black-forest-labs/FLUX.2-klein-4B", token=settings.HF_TOKEN or None, verbose=False)
        r = client.predict(prompt=prompt, input_images=[handle_file(str(p)) for p in refs[:4]], mode_choice=None,
                           seed=seed, randomize_seed=False, width=1024, height=576, num_inference_steps=4,
                           guidance_scale=1.0, prompt_upsampling=False, api_name="/infer")
    except Exception as exc:  # noqa: BLE001
        if "quota" in str(exc).lower() or "runs limit" in str(exc).lower():
            raise Quota("ZeroGPU quota used up") from exc
        raise
    p = r[0] if isinstance(r, (list, tuple)) else r
    p = p.get("path", p) if isinstance(p, dict) else p
    return Path(p).read_bytes()


_zimage_dead: set[str] = set()
_zimage_made = [0]
ZIMAGE_MAX = int(__import__("os").getenv("ZIMAGE_MAX", "40"))  # shares the HF GPU quota with hero clips


def _zimage(prompt: str, refs: list[Path], seed: int) -> bytes:
    """Z-Image-Turbo on HF ZeroGPU, rotating through the owner's + friends' tokens (each has its own daily quota)."""
    if refs:
        raise Skip("z-image: no reference images (character shot)")
    if _zimage_made[0] >= ZIMAGE_MAX:
        raise Skip(f"z-image: per-video budget of {ZIMAGE_MAX} reached (saving GPU quota for hero clips)")
    from gradio_client import Client
    from .clips import tokens, _is_quota
    last = "no HF token"
    for who, tok in tokens():
        if who in _zimage_dead:
            continue
        try:
            client = Client("Tongyi-MAI/Z-Image-Turbo", token=tok, verbose=False)
            imgs, _, _ = client.predict(prompt[:1800], "2048x1152 ( 16:9 )", seed, 8, 3.0, False, [],
                                        api_name="/generate")
            im = imgs[0]["image"]
            _zimage_made[0] += 1
            return Path(im if isinstance(im, str) else im["path"]).read_bytes()
        except Exception as exc:  # noqa: BLE001
            last = f"{type(exc).__name__}: {str(exc)[:160]}"
            if _is_quota(last):
                _zimage_dead.add(who)
                continue
            raise RuntimeError(f"z-image: {last}") from exc
    raise Quota(f"z-image: every token's ZeroGPU quota is used up ({last[:80]})")


def _gpu_image(prompt: str, refs: list[Path], seed: int) -> bytes:
    """The college A6000 (ytauto/gpu.py): same Z-Image-Turbo model, no quota, no per-video budget."""
    from . import gpu
    if refs:
        raise Skip("gpu: no reference images (character shot)")
    if not gpu.online():
        raise Skip("gpu: offline")
    return gpu.image(prompt[:2000], seed)


def _nvidia(prompt: str, refs: list[Path], seed: int) -> bytes:
    """NVIDIA build.nvidia.com hosted FLUX.1 [schnell] (one-time free starter credits, no references)."""
    key = settings.env("NVIDIA_API_KEY")
    if not key:
        raise Quota("NVIDIA_API_KEY not set")
    resp = requests.post("https://ai.api.nvidia.com/v1/genai/black-forest-labs/flux.1-schnell", timeout=180,
                         headers={"Authorization": f"Bearer {key}", "Accept": "application/json"},
                         json={"prompt": prompt[:2000], "width": W, "height": H, "steps": 4})
    if resp.status_code in (401, 402, 403, 429):
        raise Quota(f"nvidia: HTTP {resp.status_code} (credits used up or key invalid)")
    if resp.status_code in (404, 410):   # 2026-12-18: flux.1-schnell endpoint retired (410 Gone): skip, don't retry
        raise Quota(f"nvidia: HTTP {resp.status_code} (endpoint retired)")
    if resp.status_code >= 400:
        raise RuntimeError(f"nvidia: HTTP {resp.status_code} {resp.text[:160]}")
    arts = resp.json().get("artifacts") or []
    if not arts or not arts[0].get("base64"):
        raise RuntimeError(f"nvidia: no image ({resp.text[:160]})")
    return base64.b64decode(arts[0]["base64"])


def _pollinations(prompt: str, refs: list[Path], seed: int) -> bytes:
    """Pollinations.ai FLUX, free. Only with a (free) account token: anonymous images carry a watermark."""
    token = settings.env("POLLINATIONS_TOKEN")
    if not token:
        raise Quota("POLLINATIONS_TOKEN not set (anonymous images are watermarked)")
    from urllib.parse import quote
    resp = requests.get(f"https://image.pollinations.ai/prompt/{quote(prompt[:1500])}", timeout=180,
                        headers={"Authorization": f"Bearer {token}"},
                        params={"width": W, "height": H, "model": "flux", "seed": seed, "nologo": "true",
                                "private": "true"})
    if resp.status_code in (401, 402, 403, 429):
        raise Quota(f"pollinations: HTTP {resp.status_code}")
    if resp.status_code >= 400 or not resp.headers.get("content-type", "").startswith("image/"):
        raise RuntimeError(f"pollinations: HTTP {resp.status_code} {resp.text[:160]}")
    return resp.content


PROVIDERS = [
    # ("gpu-zimage", _gpu_image),  owner 2026-11-30: the college GPU makes ONLY video clips
    ("zimage-turbo", _zimage),
    ("cf-flux2-klein", lambda pr, refs, seed: _cf("@cf/black-forest-labs/flux-2-klein-4b", pr, refs, seed)),
    ("cf-flux1-schnell", lambda pr, refs, seed: _cf("@cf/black-forest-labs/flux-1-schnell", pr, [], seed)),
    ("nvidia-flux1-schnell", _nvidia),
    ("hf-flux2-klein", _hf_space),
    ("pollinations-flux", _pollinations),
]


def _generate(prompt: str, refs: list[Path], seed: int, errors: list[str]) -> tuple[bytes, str] | None:
    if os.getenv("CACHED_PICTURES_ONLY") == "1":   # clipqueue.yml: a far-away script may not spend the next video's free quota
        errors.append("saved for the next video")
        return None
    for name, fn in PROVIDERS:
        group = name.split("-")[0]
        if group in _dead:
            continue
        for attempt in range(2):
            try:
                return fn(prompt, refs, seed), name
            except Skip:
                break  # this provider can't do this kind of shot; not a quota problem
            except Quota as exc:
                _dead.add(group)
                errors.append(f"{name}: {exc}")
                break
            except Exception as exc:  # noqa: BLE001 - network hiccup: one retry, then next provider
                if attempt:
                    errors.append(f"{name}: {type(exc).__name__} {str(exc)[:120]}")
    return None


# ---------- public ----------

def finish(data: bytes, out: Path) -> None:
    """Cover-crop to 1920x1080 and apply one grade so every shot looks like the same film."""
    im = Image.open(io.BytesIO(data)).convert("RGB")
    tw, th = settings.W, settings.H
    r = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * r + 0.5), round(im.height * r + 0.5)), Image.LANCZOS)
    left, top = (im.width - tw) // 2, (im.height - th) // 2
    im = im.crop((left, top, left + tw, top + th))
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Color(im).enhance(0.94)
    im.save(out, "JPEG", quality=93)


def look(spec: str | dict) -> str:
    return spec if isinstance(spec, str) else spec["look"]


def _real_photo(photo: dict) -> Path | None:
    """A real archive photo (search + pick) as the reference for a real place/object, downsized for upload."""
    sys.path.insert(0, str(settings.ROOT / "motion"))
    from pipeline import archive  # noqa: PLC0415
    cands = archive.search(photo["search"])
    c = next((c for c in cands if c["n"] == photo.get("pick", 1)), cands[0] if cands else None)
    if not c or not archive.full(c):
        return None
    dst = CACHE / f"ref_{_key('ref', photo['search'], str(photo.get('pick', 1)))}.jpg"
    if not dst.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        im = Image.open(settings.ROOT / c["file"]).convert("RGB")
        im.thumbnail((1024, 1024))
        im.save(dst, "JPEG", quality=92)
    return dst


def portrait(cid: str, spec: str | dict, errors: list[str]) -> Path | None:
    """The reference image for @cid: a real photo for real places/objects ({"look", "photo": {search, pick}}),
    otherwise a generated character portrait (cached forever)."""
    if isinstance(spec, dict) and spec.get("photo"):
        try:
            return _real_photo(spec["photo"])
        except Exception as exc:  # noqa: BLE001
            errors.append(f"ref photo for @{cid}: {exc}")
            return None
    desc = look(spec)
    dst = CACHE / f"char_{_key('char', desc)}.jpg"
    if dst.exists():
        return dst
    got = _generate(f"{desc}. {PORTRAIT}", [], 11, errors)
    if not got:
        return None
    CACHE.mkdir(parents=True, exist_ok=True)
    Image.open(io.BytesIO(got[0])).convert("RGB").save(dst, "JPEG", quality=94)
    return dst


THUMB_STYLE = (  # owner 2026-12-18 "more shocking thumbnails"; 2026-12-22 "remove the shocking avatars": NO people
    "eye-catching YouTube thumbnail art, hyper-detailed photorealistic digital painting, ultra vivid saturated colours, "
    "bright dramatic light with glowing highlights, strong contrast, sharp focus everywhere, the mysterious subject LARGE "
    "in the UPPER TWO THIRDS of the frame with one clear glowing mystery detail, NO people, no faces, no human figures, "
    "no characters, no avatars, the lower third only floor, ground or water (big text goes there), "
    "16:9, no text, no letters, no watermark, not dark, not blurry, not muddy")


def shot(prompt: str, characters: dict[str, str | dict], seed: int, errors: list[str],
         style: str | None = None) -> dict | None:
    """One graded 1920x1080 scene for `prompt`; None when every free provider is out (use the archive).
    style=THUMB_STYLE for thumbnails (bright and saturated instead of the video's moody film look)."""
    text, cids = expand(prompt, characters)
    full = f"{text}. {style or STYLE}"
    refs = [p for p in (portrait(c, characters[c], errors) for c in cids[:3]) if p]
    key = _key(full, *[p.name for p in refs], str(seed))
    dst, meta = CACHE / f"{key}.jpg", CACHE / f"{key}.json"
    if dst.exists() and meta.exists():
        stats["cached"] += 1
        return {**json.loads(meta.read_text(encoding="utf-8")), "file": str(dst), "cached": True}
    got = _generate(full, refs, seed, errors)
    if not got:
        stats["failed"] += 1
        return None
    CACHE.mkdir(parents=True, exist_ok=True)
    finish(got[0], dst)
    info = {"provider": got[1], "ai": True, "prompt": prompt, "characters": cids}
    meta.write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
    stats["generated"] += 1
    stats["providers"][got[1]] = stats["providers"].get(got[1], 0) + 1
    return {**info, "file": str(dst)}


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    chars = dict(a.split("=", 1) for a in (args[i + 1] for i, x in enumerate(args) if x == "--char"))
    prompt = next(a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] != "--char"))
    errs: list[str] = []
    print(json.dumps(shot(prompt, chars, 7, errs), ensure_ascii=False), errs)
