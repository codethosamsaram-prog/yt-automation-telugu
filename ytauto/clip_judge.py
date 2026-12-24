"""Look at every pulled AI clip before it goes into the video and drop the broken ones (the shot then shows its still).

2026-12-23: Kailasa was one day from upload with a motorbike, a red car and electric poles growing in an 8th-century
temple, and Chandrayaan-3's "landing" clip showed the lander falling apart. Nothing had ever looked at the clips.
One small Gemini call per clip (five frames in a strip). Test on 37 clips
marked by eye: it finds most of the badly broken ones, misses some (a lander that collapses scored 10/10), and rarely
drops a usable one; one call for ALL clips together called every clip fine. No key/answer = keep the clip.

    python -m ytauto.clip_judge DIR      # judge every mp4 in a folder (prints the verdicts, changes nothing)
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import grid_check, settings

MODELS = ("gemini-3.5-flash-lite", "gemini-3.5-flash")     # lite answers while the big ones say 503
DROP_AT = 3          # score 0-3 = dropped; 4-5 only when a grid pattern covers the picture too
PROMPT = """Five frames of ONE short video clip, start to end, left to right. Compare the first and the last frame carefully.
1. Name the main object and the place in the first frame. 2. Name them in the last frame.
3. List every object that changed into another object, lost its shape, collapsed, melted or disappeared, and every NEW object (vehicle, crane, pole, wire, person, building).
4. Is there a regular grid, tile or mosaic pattern over the picture?
Then score 0-10 how well the clip keeps the same scene and solid shapes: 10 = perfect, 5 = a viewer would notice something strange, 0 = a different scene or a destroyed object. Camera movement, light, mist, dust, walking people are normal and cost nothing.
The clip is meant to show: {about}. If it shows the opposite (a safe landing that crashes), score 0.
Reply ONLY JSON: {{"first":"","last":"","changes":["..."],"grid":true|false,"score":n}}"""


def _strip(mp4: str, out: Path) -> bool:
    secs = float(subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of",
                                 "csv=p=0", mp4], capture_output=True, text=True, check=True).stdout.strip() or 0)
    subprocess.run([settings.binary("ffmpeg"), "-v", "error", "-y", "-i", mp4, "-vf",
                    f"fps={5 / max(secs, 0.5):.4f},scale=400:-2,tile=5x1", "-frames:v", "1", "-q:v", "4", str(out)],
                   check=True, timeout=120)
    return out.exists()


def _ask(strip: Path, about: str) -> dict | None:
    return ask(strip, PROMPT.format(about=about[:250]))


def ask(picture: Path, prompt: str, tries: int = 6) -> dict | None:
    if not os.getenv("GEMINI_API_KEY"):
        return None
    import requests
    from .critic import _img, _json_block
    body = {"temperature": 0, "messages": [{"role": "user", "content": [
        {"type": "text", "text": prompt}, _img(picture)]}]}
    for n in range(tries):
        try:
            r = requests.post("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
                              headers={"Authorization": f"Bearer {os.environ['GEMINI_API_KEY']}"},
                              json={**body, "model": MODELS[n // 2 % len(MODELS)]}, timeout=60)
            if r.ok:
                return _json_block(r.json()["choices"][0]["message"]["content"])
        except requests.RequestException:
            pass
        time.sleep(10)
    return None


def judge(clips: dict[str, str], about: dict[str, str] | None = None) -> dict[str, str]:
    """{clip id: why} of the broken clips. `about` = what each clip should show."""
    if not os.getenv("GEMINI_API_KEY"):
        print("[clip-judge] no GEMINI_API_KEY: only the grid check runs", flush=True)

    def one(item: tuple[str, str]) -> tuple[str, str | None]:
        jid, mp4 = item
        try:
            g = grid_check.of_file(mp4, settings.binary("ffmpeg"))
            if g >= grid_check.LIMIT:
                print(f"[clip-judge] {jid}: grid pattern {g:.1f}", flush=True)
                return jid, f"grid pattern {g:.1f}"
        except Exception as exc:  # noqa: BLE001
            print(f"[clip-judge] {jid}: grid check {type(exc).__name__}", flush=True)
        try:
            f = Path(td) / f"{jid}.jpg"
            v = _ask(f, (about or {}).get(jid, "a documentary scene")) if _strip(mp4, f) else None
            score = float(v["score"]) if v else 10.0
        except Exception as exc:  # noqa: BLE001 - an unreadable clip is handled where it is normalized
            print(f"[clip-judge] {jid}: {type(exc).__name__}", flush=True)
            return jid, None
        print(f"[clip-judge] {jid}: {score:.0f}/10" if v else f"[clip-judge] {jid}: no answer, kept", flush=True)
        if score <= DROP_AT or (v and v.get("grid") is True and score <= 5):
            return jid, f"{score:.0f}/10 " + "; ".join(map(str, v.get("changes") or []))[:110]
        return jid, None

    with tempfile.TemporaryDirectory() as td, ThreadPoolExecutor(3) as ex:
        return {jid: why for jid, why in ex.map(one, clips.items()) if why}


def drop_broken(got: dict[str, str], jobs: list[dict], board: dict, log=None) -> int:
    """Remove the broken clips from `got` (gpu_pull's id -> file). Never raises: a failed check keeps the clips."""
    try:
        about = {}
        for j in jobs:
            sh = (board["beats"][j["beat"]].get("shots") or [{}])[0]
            about[j["id"]] = ", ".join(filter(None, [str((sh.get("still") or {}).get(k) or "") for k in
                                                       ("subject", "moment")])) or str(board.get("topic", ""))
        bad = judge({k: v for k, v in got.items() if k in about}, about)
    except Exception as exc:  # noqa: BLE001
        if log:
            log.event("clips", f"clip check skipped: {type(exc).__name__} {str(exc)[:120]}")
        return 0
    for jid in bad:
        got.pop(jid, None)
    if log:
        log.event("clips", f"clip check: {len(bad)} broken clips replaced by their still: "
                           + "; ".join(f"{k} {v}" for k, v in bad.items()) if bad else "clip check: no broken clips")
    return len(bad)


if __name__ == "__main__":
    files = {p.stem: str(p) for p in sorted(Path(sys.argv[1]).glob("*.mp4"))}
    verdicts = judge(files)
    for stem in files:
        print(stem, "BROKEN: " + verdicts[stem] if stem in verdicts else "ok")
