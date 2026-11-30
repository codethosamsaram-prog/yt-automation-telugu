"""Client for the college A6000 GPU worker (gpu_worker/). Every provider tries it FIRST when it's online.

Where it is: GPU_URL (manual override), else the recorder site's /api/gpu (the worker re-registers every 5 min, so an
address older than 15 min = offline). Each call is an async job: submit, poll, fetch. Any failure -> None/exception
and the caller falls back to the free cloud GPUs as before, so the render never depends on the college PC.

    python -m ytauto.gpu            # is it online? (GPU name, VRAM, queue)
"""

from __future__ import annotations

import base64
import sys
import time

import requests

from . import settings

_state: dict = {"url": None, "checked": False, "dead": False}
stats = {"image": 0, "clip": 0, "tts": 0, "failed": 0}


def _key() -> str:
    return (settings.env("GPU_SECRET") or "").strip()


def url() -> str | None:
    """The worker's base URL if it's online right now, else None (checked once per run)."""
    if _state["checked"]:
        return None if _state["dead"] else _state["url"]
    _state["checked"] = True
    if not _key():
        _state["dead"] = True
        return None
    u = (settings.env("GPU_URL") or "").strip().rstrip("/")
    try:
        if not u:
            site = (settings.env("RECORDER_URL") or "https://yt-recorder.vercel.app").rstrip("/")
            r = requests.get(f"{site}/api/gpu", headers={"x-gpu-key": _key()}, timeout=20)
            if r.status_code != 200 or r.json().get("age_s", 1e9) > 900:
                raise RuntimeError(f"not registered recently ({r.status_code} {r.text[:80]})")
            u = r.json()["url"]
        h = requests.get(f"{u}/health", headers=_auth(), timeout=30)
        h.raise_for_status()
        info = h.json()
        print(f"[gpu] college GPU online: {info.get('gpu')} {info.get('vram_gb')} GB, queue {info.get('queue')}")
        _state["url"] = u
    except Exception as exc:  # noqa: BLE001
        print(f"[gpu] college GPU offline ({type(exc).__name__}: {str(exc)[:120]}); using cloud GPUs")
        _state["dead"] = True
    return None if _state["dead"] else _state["url"]


def online() -> bool:
    return url() is not None


def _auth() -> dict:
    return {"Authorization": f"Bearer {_key()}"}


def run(kind: str, payload: dict, timeout_s: int = 1800) -> bytes:
    """Submit one job and wait for its bytes. Raises on any failure (3 network failures in a row = offline)."""
    base = url()
    if not base:
        raise RuntimeError("college GPU offline")
    try:
        r = requests.post(f"{base}/jobs", json={"kind": kind, **payload}, headers=_auth(), timeout=60)
        r.raise_for_status()
        jid, t0, misses = r.json()["id"], time.time(), 0
        while time.time() - t0 < timeout_s:
            time.sleep(4 if kind == "image" else 10)
            try:
                s = requests.get(f"{base}/jobs/{jid}", headers=_auth(), timeout=30).json()
                misses = 0
            except requests.RequestException:
                misses += 1
                if misses >= 3:
                    _state["dead"] = True
                    raise
                continue
            if s.get("status") == "done":
                data = requests.get(f"{base}/jobs/{jid}/result", headers=_auth(), timeout=300).content
                stats[kind] += 1
                return data
            if s.get("status") == "error":
                raise RuntimeError(f"worker: {s.get('error')}")
        raise TimeoutError(f"{kind} job took over {timeout_s} s")
    except Exception:
        stats["failed"] += 1
        raise


def image(prompt: str, seed: int, width: int = 1920, height: int = 1088) -> bytes:
    return run("image", {"prompt": prompt, "seed": seed, "width": width, "height": height}, timeout_s=600)


def clip(image_bytes: bytes, prompt: str, seconds: float, seed: int, negative: str = "") -> bytes:
    job = {"image_b64": base64.b64encode(image_bytes).decode(), "prompt": prompt, "seconds": seconds, "seed": seed}
    if negative:
        job["negative"] = negative
    return run("clip", job, timeout_s=1800)


def tts(lines: list[tuple[str, str]], ref_wav: bytes, speed: float = 1.0) -> bytes:
    return run("tts", {"lines": lines, "ref_wav_b64": base64.b64encode(ref_wav).decode(), "speed": speed},
               timeout_s=3600)


if __name__ == "__main__":
    sys.exit(0 if online() else 1)
