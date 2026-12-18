"""Hero clips: animate a shot's AI image into a short real video clip (image-to-video), for free.

Storyboard shots with "video": true (5-8 per video: the hook, the biggest reveals, the ending) get their FLUX image
animated, so characters and places stay the same as in the still shots. Everything is cached by image + prompt, so a
re-render spends no quota. A clip that can't be made returns None and the shot stays an animated photo: the render
never fails because of a clip.

Providers, tried in order:
  gpu     the college A6000 worker (ytauto/gpu.py) when online: Wan 2.2 locally, budget GPU_MAX_CLIPS (30)
Then Hugging Face ZeroGPU Spaces:
  wan22   zerogpu-aoti/wan2-2-fp8da-aoti-faster   Wan 2.2 image-to-video, best motion
  ltx     Lightricks/ltx-video-distilled           LTX-Video distilled, very fast (few GPU seconds)
Tokens: the owner's HF_TOKEN, then friends' FRIEND_1_HUGGING_KEY .. FRIEND_10_HUGGING_KEY (each friend's OWN account,
lent with their OK). Each account has its own small daily ZeroGPU quota; a token that answers "exceeded your ZeroGPU"
is skipped for the rest of the run.

    python -m ytauto.clips image.jpg "water rushing past the temple, mist rising"     # test one clip
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from . import settings

CACHE = settings.ROOT / "cache" / "clips"
SECONDS = float(os.getenv("CLIP_SECONDS", "3.5"))
MAX_CLIPS = int(os.getenv("MAX_CLIPS", "8"))            # free cloud GPUs (daily quotas)
GPU_MAX_CLIPS = int(os.getenv("GPU_MAX_CLIPS", "10"))   # GPU worker clips per video (owner 2026-12-18 evening: 5-10)
MOTION_HINT = ("cinematic documentary shot, slow natural camera motion, realistic movement, consistent faces, "
               "no text, no morphing")

_dead_tokens: dict[str, set[str]] = {"wan22": set(), "ltx": set()}
_dead_spaces: set[str] = set()
stats = {"made": 0, "cached": 0, "failed": 0, "by": {}}


def tokens() -> list[tuple[str, str]]:
    """(name, token): the owner's first, then each friend's. Empty slots are skipped."""
    out = []
    if settings.env("HF_TOKEN"):
        out.append(("owner", settings.env("HF_TOKEN").strip()))
    for i in range(1, 11):
        t = (settings.env(f"FRIEND_{i}_HUGGING_KEY") or "").strip()
        if t:
            out.append((f"friend_{i}", t))
    return out


def _is_quota(msg: str) -> bool:
    m = msg.lower()
    return "zerogpu" in m and any(k in m for k in ("exceeded", "quota", "limit")) or "429" in m


def _wan22(client, image: Path, prompt: str, seed: int) -> str:
    from gradio_client import handle_file
    out = client.predict(handle_file(str(image)), prompt, 6, "", SECONDS, 1, 1, seed, False, api_name="/generate_video")
    return out[0] if isinstance(out, (list, tuple)) else out


def _ltx(client, image: Path, prompt: str, seed: int) -> str:
    from gradio_client import handle_file
    out = client.predict(prompt, "worst quality, inconsistent motion, blurry, jittery, distorted, text, watermark",
                         handle_file(str(image)), None, 480, 832, "image-to-video", min(SECONDS, 3.0), 9, seed, False,
                         1, True, api_name="/image_to_video")
    v = out[0] if isinstance(out, (list, tuple)) else out
    return v["video"] if isinstance(v, dict) else v


PROVIDERS = [("wan22", "zerogpu-aoti/wan2-2-fp8da-aoti-faster", _wan22),
             ("ltx", "Lightricks/ltx-video-distilled", _ltx)]


def _normalize(src: str, dst: Path) -> float:
    """Any clip -> 1920x1080, 30 fps, H.264, no audio. Returns its length in seconds.
    A low-fps AI clip (Wan: 16 fps) is first doubled by RIFE (ytauto/rife.py), so 30 fps shows real in-between
    frames instead of repeated ones (owner 2026-12-16)."""
    ff = settings.binary("ffmpeg")
    from . import rife
    src = rife.smooth(src, dst.with_name(dst.stem + ".rife.mp4"))
    subprocess.run([ff, "-loglevel", "error", "-y", "-i", src, "-an", "-vf",
                    "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", str(dst)], check=True)
    probe = subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(dst)], capture_output=True, text=True, check=True)
    return float(probe.stdout.strip() or 0)


NEGATIVE = ("blurry, distorted faces, extra limbs, morphing, melting, flicker, jittery, text, subtitles, watermark, "
            "logo, cartoon, CGI look, Western or Central Asian clothing, Nepali or Chinese pagoda roofs")


def animate(image: str | Path, prompt: str, seed: int = 7, errors: list[str] | None = None,
            priority: bool = True, negative: str = "", detailed: bool = False) -> dict | None:
    """{"file": mp4, "seconds": float, "provider": str} or None (the shot keeps its animated photo)."""
    errors = errors if errors is not None else []
    image = Path(image)
    key = hashlib.sha1(image.read_bytes() + prompt.encode() + negative.encode() + str(seed).encode()).hexdigest()[:16]
    dst, meta = CACHE / f"{key}.mp4", CACHE / f"{key}.json"
    if dst.exists() and meta.exists():
        stats["cached"] += 1
        return {"file": str(dst), **json.loads(meta.read_text())}
    from . import gpu
    full = prompt if detailed else f"{prompt}. {MOTION_HINT}"   # a written video_prompt already says it all
    neg = ", ".join(x for x in (NEGATIVE, negative) if x)
    if gpu.online() and stats["made"] < GPU_MAX_CLIPS:
        t0 = time.time()
        try:
            CACHE.mkdir(parents=True, exist_ok=True)
            raw = CACHE / f"{key}.raw.mp4"
            raw.write_bytes(gpu.clip(image.read_bytes(), full, SECONDS, seed, neg))
            secs = _normalize(str(raw), dst)
            raw.unlink(missing_ok=True)
            if secs < 1.0:
                raise RuntimeError(f"clip too short ({secs:.1f}s)")
            info = {"seconds": round(secs, 2), "provider": "gpu:a6000"}
            meta.write_text(json.dumps(info))
            stats["made"] += 1
            stats["by"]["gpu"] = stats["by"].get("gpu", 0) + 1
            print(f"[clips] college GPU: {secs:.1f}s clip in {time.time() - t0:.0f}s")
            return {"file": str(dst), **info}
        except Exception as exc:  # noqa: BLE001 - fall back to the free Spaces
            errors.append(f"gpu: {type(exc).__name__}: {str(exc)[:200]}")
    if not priority:
        errors.append("non-hero clip skipped (college GPU offline; free quota kept for 'hero' shots)")
        return None
    if stats["made"] >= (GPU_MAX_CLIPS if gpu.online() else MAX_CLIPS):
        errors.append(f"clip budget reached ({stats['made']})")
        return None
    from gradio_client import Client
    for name, space, fn in PROVIDERS:
        if space in _dead_spaces:
            continue
        for who, tok in tokens():
            if who in _dead_tokens[name]:
                continue
            t0 = time.time()
            try:
                client = Client(space, token=tok, verbose=False)
                raw = fn(client, image, full, seed)
                CACHE.mkdir(parents=True, exist_ok=True)
                secs = _normalize(raw, dst)
                if secs < 1.0:
                    raise RuntimeError(f"clip too short ({secs:.1f}s)")
                info = {"seconds": round(secs, 2), "provider": f"{name}:{who}"}
                meta.write_text(json.dumps(info))
                stats["made"] += 1
                stats["by"][name] = stats["by"].get(name, 0) + 1
                print(f"[clips] {name} via {who}: {secs:.1f}s clip in {time.time() - t0:.0f}s")
                return {"file": str(dst), **info}
            except Exception as exc:  # noqa: BLE001 - next token / next Space
                msg = f"{type(exc).__name__}: {str(exc)[:200]}"
                if _is_quota(msg):
                    _dead_tokens[name].add(who)
                    errors.append(f"{name}/{who}: daily GPU quota used up")
                    continue
                errors.append(f"{name}/{who}: {msg}")
                if any(k in msg.lower() for k in ("could not fetch config", "space is paused", "runtime_error",
                                                  "not found", "sleeping")):
                    _dead_spaces.add(space)
                break  # a non-quota error is about the Space, not the token: try the next Space
    stats["failed"] += 1
    return None


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    img, prompt = Path(sys.argv[1]), sys.argv[2]
    errs: list[str] = []
    got = animate(img, prompt, errors=errs)
    print(json.dumps(got, indent=1) if got else "no clip", "\n".join(errs))
    if got:
        shutil.copy(got["file"], Path.cwd() / f"clip_{img.stem}.mp4")
    return 0 if got else 1


if __name__ == "__main__":
    sys.exit(main())
