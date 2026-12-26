"""Clip queue on GitHub Releases (owner 2026-12-18: everything free).

The old store, Vercel Blob behind web/api/clips.js, was SUSPENDED on 2026-12-17 for going over the free Hobby usage
limit, so every clip upload failed with a 500. The repo is public now, so release assets are free to store and download.
One prerelease per video, tag `clips-<board>`:
    jobs.json          the clip jobs (same shape as before: id, prompt, negative, seconds, seed, hero, beat, mode, image?)
    <id>.mp4           a finished clip (never overwritten)
    img-<id>.jpg       an image+text clip's first frame (its download URL goes into the job's "image")
Queue order = release creation order (oldest first), as queue.json was.

Same answers as the old API, so callers barely change:
    post(board, jobs)  put_image(board, id, jpg) -> url  put_clip(board, id, mp4)  state(board)  queue()
Token: CLIP_GH_TOKEN, else GH_TOKEN / GITHUB_TOKEN (Actions). Repo: CLIP_REPO / GITHUB_REPOSITORY.
gpu_worker/kaggle_kernel.py carries a urllib copy of put_clip + queue (it runs on Kaggle without this package).
"""

from __future__ import annotations

import json
import os
import time

import requests

API = "https://api.github.com"
UP = "https://uploads.github.com"
PREFIX = "clips-"


def repo() -> str:
    return os.getenv("CLIP_REPO") or os.getenv("GITHUB_REPOSITORY") or "codethosamsaram-prog/yt-automation-telugu"


def token() -> str:
    for k in ("CLIP_GH_TOKEN", "GH_TOKEN", "GITHUB_TOKEN"):
        v = (os.getenv(k) or "").strip()
        if v:
            return v
    try:
        from . import settings
        return (settings.env("CLIP_GH_TOKEN") or settings.env("GH_TOKEN") or "").strip()
    except Exception:  # noqa: BLE001
        return ""


def _h(extra: dict | None = None) -> dict:
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ytauto-clips"}
    if token():
        h["Authorization"] = f"Bearer {token()}"
    return {**h, **(extra or {})}


def _req(method: str, url: str, **kw) -> requests.Response:
    headers, timeout = _h(kw.pop("headers", None)), kw.pop("timeout", 120)   # once: a retry must send the same headers
    for attempt in range(4):
        try:
            r = requests.request(method, url, headers=headers, timeout=timeout, **kw)
        except requests.ConnectionError:
            if method != "GET" or attempt == 3:   # an upload may have arrived: never send it twice blindly
                raise
            time.sleep(5 * (attempt + 1))
            continue
        if r.status_code in (502, 503, 504) or (r.status_code == 403 and "rate limit" in r.text.lower()):
            time.sleep(5 * (attempt + 1))
            continue
        return r
    return r


def _release(board: str, create: bool = False) -> dict | None:
    r = _req("GET", f"{API}/repos/{repo()}/releases/tags/{PREFIX}{board}")
    if r.status_code == 200:
        return r.json()
    if r.status_code != 404:
        r.raise_for_status()
    if not create:
        return None
    r = _req("POST", f"{API}/repos/{repo()}/releases",
             json={"tag_name": f"{PREFIX}{board}", "name": f"clips {board}", "prerelease": True,
                   "target_commitish": "main", "body": "AI clips for this video (made on Kaggle). Managed by ytauto/clipstore.py."})
    if r.status_code == 422:          # created by someone else meanwhile
        return _release(board)
    r.raise_for_status()
    return r.json()


def _assets(rel: dict) -> list[dict]:
    out, page = [], 1
    while True:
        r = _req("GET", f"{API}/repos/{repo()}/releases/{rel['id']}/assets", params={"per_page": 100, "page": page})
        r.raise_for_status()
        got = r.json()
        out += got
        if len(got) < 100:
            return out
        page += 1


def _upload(rel: dict, name: str, data: bytes, ctype: str) -> dict:
    r = _req("POST", f"{UP}/repos/{repo()}/releases/{rel['id']}/assets", params={"name": name},
             data=data, headers={"Content-Type": ctype}, timeout=300)
    r.raise_for_status()
    return r.json()


def _read_asset(asset: dict) -> bytes:
    r = _req("GET", asset["url"], headers={"Accept": "application/octet-stream"}, timeout=300)
    r.raise_for_status()
    return r.content


def post(board: str, jobs: list[dict]) -> dict:
    rel = _release(board, create=True)
    for a in _assets(rel):
        if a["name"] == "jobs.json":
            _req("DELETE", f"{API}/repos/{repo()}/releases/assets/{a['id']}").raise_for_status()
    _upload(rel, "jobs.json", json.dumps(jobs).encode(), "application/json")
    return {"ok": True, "jobs": len(jobs)}


def images(board: str) -> dict[str, str]:
    """{clip id: URL} of the first pictures already stored for this video."""
    rel = _release(board)
    return {a["name"][4:-4]: a["browser_download_url"] for a in (_assets(rel) if rel else [])
            if a["name"].startswith("img-") and a["name"].endswith(".jpg")}


def put_image(board: str, jid: str, jpg: bytes) -> str:
    rel = _release(board, create=True)
    name = f"img-{jid}.jpg"
    for a in _assets(rel):
        if a["name"] == name:                     # overwrites allowed for images
            _req("DELETE", f"{API}/repos/{repo()}/releases/assets/{a['id']}").raise_for_status()
    return _upload(rel, name, jpg, "image/jpeg")["browser_download_url"]


def put_clip(board: str, jid: str, mp4: bytes) -> str | None:
    """Upload a finished clip. None = it already exists (another session made it)."""
    if len(mp4) < 50000:
        raise ValueError("clip too small")
    rel = _release(board, create=True)
    if any(a["name"] == f"{jid}.mp4" for a in _assets(rel)):
        return None
    try:
        return _upload(rel, f"{jid}.mp4", mp4, "video/mp4")["browser_download_url"]
    except requests.HTTPError as exc:
        if exc.response is not None and exc.response.status_code == 422:   # name taken meanwhile
            return None
        raise


def _state_of(rel: dict, board: str) -> dict:
    jobs, done = [], {}
    for a in _assets(rel):
        n = a["name"]
        if n == "jobs.json":
            jobs = json.loads(_read_asset(a).decode())
        elif n.endswith(".mp4") and a.get("state", "uploaded") == "uploaded":
            done[n[:-4]] = a["browser_download_url"]
    return {"board": board, "jobs": jobs, "done": done}


def state(board: str) -> dict:
    rel = _release(board)
    return _state_of(rel, board) if rel else {"board": board, "jobs": [], "done": {}}


def boards() -> list[tuple[str, dict]]:
    """(board, release) for every clip release, oldest first."""
    out, page = [], 1
    while True:
        r = _req("GET", f"{API}/repos/{repo()}/releases", params={"per_page": 100, "page": page})
        r.raise_for_status()
        got = r.json()
        out += [(x["tag_name"][len(PREFIX):], x) for x in got if x["tag_name"].startswith(PREFIX)]
        if len(got) < 100:
            break
        page += 1
    return sorted(out, key=lambda t: t[1]["created_at"])


def queue(limit: int = 4) -> dict:
    """Videos with clips still to make, oldest first (max `limit`), like GET /api/clips."""
    pending = []
    for b, rel in boards():
        s = _state_of(rel, b)
        if any(j["id"] not in s["done"] for j in s["jobs"]):
            pending.append(s)
        if len(pending) >= limit:
            break
    first = pending[0] if pending else {"board": None, "jobs": [], "done": {}}
    return {"queue": pending, **first}
