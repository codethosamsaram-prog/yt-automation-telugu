"""Build the music library in the cloud (musiclib.yml): download, listen (Gemini), level, publish as release `music-v1`.

    python tools/musiclib.py out/          # writes out/<id>.mp3 + out/report.json

The tracks are Kevin MacLeod's (incompetech.com), Creative Commons BY 4.0: free to use and monetise with a credit line.
"""
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

NAMES = ["Dhaka", "Jalandhar", "Hidden Wonders", "Mystery Bazaar", "Tabuk", "The Pyre", "Oppressive Gloom", "River of Io",
         "Eastern Thought", "Shamanistic", "Ritual", "Lost Frontier", "Teller of the Tales", "Healing", "Frozen Star",
         "Lightless Dawn", "Echoes of Time", "Anguish", "Dreams Become Real", "Floating Cities", "Ibn Al-Noor", "Stay the Course",
         "Space 1990", "Spider Eyes", "Vadodora Chill Mix", "Heart of Nowhere", "Clean Soul", "Half Mystery", "Impact Prelude"]
BASE = "https://incompetech.com/music/royalty-free/"
UA = {"User-Agent": "Mozilla/5.0 (music library builder)"}
ASK = ("Listen to this whole track. It would play quietly UNDER a calm male storyteller in a Telugu documentary about temples, "
       "epics, history or space. Reply ONLY JSON: {\"vocals\": true|false, \"instruments\": \"...\", \"feel\": \"...\", "
       "\"start\": \"how the first 15 seconds feel\", \"jarring\": \"sudden loud or silly moments, or none\", "
       "\"fits\": [any of \"indian_epic\", \"temple\", \"history\", \"space\", \"mystery\", \"tension\", \"warm_opening\"], "
       "\"under_voice\": 0-10, \"interesting\": 0-10}")


def slug(n: str) -> str:
    return re.sub(r"\W+", "_", n.lower()).strip("_")


def fetch(n: str, d: Path) -> Path | None:
    for t in range(4):
        try:
            r = requests.get(BASE + "mp3-royaltyfree/" + urllib.parse.quote(n + ".mp3"), headers=UA, timeout=120)
            if r.ok and len(r.content) > 500_000:
                p = d / f"{slug(n)}.src.mp3"
                p.write_bytes(r.content)
                return p
            print(n, r.status_code)
        except requests.RequestException as exc:
            print(n, str(exc)[:100])
        time.sleep(5 * (t + 1))
    return None


def level(src: Path, out: Path) -> dict:
    """-17 LUFS (as the older beds), gentle levelling so no swell covers the voice, 4.5 min at most."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-t", "270", "-af",
                    "highpass=f=45,acompressor=threshold=-24dB:ratio=2.5:attack=40:release=600,loudnorm=I=-17:LRA=7:TP=-2",
                    "-ar", "44100", "-b:a", "160k", str(out)], check=True)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    f = lambda k: float(re.findall(rf"^\s+{k}:\s+(-?[\d.]+)", e, re.M)[-1])  # noqa: E731
    return {"lufs": f("I"), "lra": f("LRA")}


def listen(p: Path) -> dict:
    small = p.with_suffix(".small.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p), "-ac", "1", "-b:a", "48k", str(small)], check=True)
    data = base64.b64encode(small.read_bytes()).decode()
    small.unlink()
    for t, m in enumerate(["gemini-3.5-flash", "gemini-flash-latest", "gemini-3.5-flash-lite"] * 3):
        try:
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                              headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, timeout=120, json={"contents": [{"parts": [
                                  {"text": ASK}, {"inline_data": {"mime_type": "audio/mpeg", "data": data}}]}]})
            r.raise_for_status()
            return json.loads(re.search(r"\{.*\}", r.json()["candidates"][0]["content"]["parts"][0]["text"], re.S)[0])
        except Exception as exc:  # noqa: BLE001
            print(p.name, m, str(exc)[:100])
            time.sleep(12)
    return {}


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True)
    cat = {x["title"]: x for x in requests.get(BASE + "pieces.json", headers=UA, timeout=60).json()}

    def one(n: str):
        src = fetch(n, out)
        if not src:
            return n, None
        dst = out / f"{slug(n)}.mp3"
        rec = {"title": n, "isrc": cat.get(n, {}).get("isrc"), "length": cat.get(n, {}).get("length"), **level(src, dst)}
        src.unlink()
        rec["ear"] = listen(dst)
        print(json.dumps(rec, ensure_ascii=False), flush=True)
        return n, rec
    with ThreadPoolExecutor(3) as ex:
        got = dict(ex.map(one, NAMES))
    (out / "report.json").write_text(json.dumps({slug(n): r for n, r in got.items() if r}, indent=1, ensure_ascii=False), encoding="utf-8")


main()
