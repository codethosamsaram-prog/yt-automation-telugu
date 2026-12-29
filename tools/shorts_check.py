"""Cloud test (shortscheck.yml): draw the opening (hook -> 2.5 s logo -> story) and one full-screen Short from made-up
scenes, then prove the sound and picture times. python -m tools.shorts_check -> shorts_check/*.jpg, *.mp4"""
from __future__ import annotations

import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

from ytauto import settings, shorts
from ytauto.motion_engine import _scene_starts

sys.path.insert(0, str(settings.ROOT / "motion"))
from pipeline import build as mbuild, fact_sheet, sfx_bank  # noqa: E402

PUB, OUT, SR = settings.ROOT / "motion" / "public", settings.ROOT / "shorts_check", 48000
PICS = sorted(p for p in (PUB / "brand" / "intro").glob("*.jpg"))


def tone(path: Path, hz: float, secs: float, amp: float) -> None:
    x = (np.sin(2 * np.pi * hz * np.arange(int(secs * SR)) / SR) * amp * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR), w.writeframes(x.tobytes())


def card() -> dict:
    """A real proof card with a marked line: the camera leans to it, which cut the card's sides in a Short (2026-12-24)."""
    from PIL import Image
    f = PUB / "run" / "card.jpg"
    marks = fact_sheet.make("A Guide to the Elura Cave Temples (1900)", "A Guide to the Elura Cave Temples (1900), archive.org",
                            ["Virabhadra, six-armed, with damru, trisula, and bowl to catch the blood of Ratnasura, for every drop of it "
                             "that fell to the ground produced another demon like himself"], ["bowl to catch the blood"], f)
    w, h = Image.open(f).size
    return {"src": "run/card.jpg", "dark": True, "aspect": w / h, "headline": "Record", "highlights": [{**m, "at": 0.6} for m in marks]}


def scenes() -> list[dict]:
    kinds = ["story"] * 4 + ["chapter", "story", "map", "split", "story", "checklist", "document", "story", "story"]
    out, pic = [], lambda k: f"brand/intro/{PICS[k % len(PICS)].name}"
    for i, kind in enumerate(kinds):
        s = {"id": f"s{i}", "type": kind, "beat": i, "durationInFrames": 100, "energy": 1, "tone": 1,
             "transitionIn": "fade" if kind == "chapter" else "whip" if i == 2 else "cut"}
        if kind != "chapter":
            tone(PUB / "run" / f"v{i}.wav", 500 + 100 * i, 1.0, 0.5)
            t = 0.0 if s["transitionIn"] == "cut" or i == 0 else 0.3
            s |= {"voice": f"run/v{i}.wav", "words": [{"w": w, "t": t + k * 0.8, "e": t + k * 0.8 + 0.7}
                                                     for k, w in enumerate(["ఇది", "చిన్న", "పరీక్ష"])]}
        if kind == "story":
            s["shots"] = [{"from": 0, "ai": True, "label": "TEST", "photo": {"src": pic(i), "focus": [0.2 + 0.05 * i, 0.4]}},
                          {"from": 50, "photo": {"src": pic(i + 9)}, **({"inset": {"src": pic(3)}} if i == 5 else {})}]
        if kind == "chapter":
            s["chapter"] = {"number": 2, "title": "రాత్రి జరిగిన కథ", "preview": pic(5), "of": 5}
        if kind == "map":
            s["map"] = {"pins": [{"lonlat": [75.18, 20.02], "label": "Ellora", "at": 0.3}], "focus": [[70, 14], [84, 26]]}
        if kind == "split":
            s["split"] = {"left": {"src": pic(1), "label": "LEFT"}, "right": {"src": pic(2), "label": "RIGHT"}}
        if kind == "checklist":
            s |= {"backdrop": pic(4), "checklist": {"title": "Proof", "items": [{"text": "మొదటి ఆధారం దొరికింది", "ok": True, "at": 0.2},
                                                                              {"text": "రెండో ఆధారం లేదు", "ok": False, "at": 0.8}]}}
        if kind == "document":
            s |= {"backdrop": pic(6), "document": card()}
        out.append(s)
    return out


def level(wav: np.ndarray, t: float, hz: float, secs: float = 0.5) -> float:
    x = wav[int(t * SR):int((t + secs) * SR)]
    n = np.arange(len(x)) / SR
    return float(2 * abs(np.mean(x * np.exp(-2j * np.pi * hz * n)))) if len(x) else 0.0


def main() -> int:
    OUT.mkdir(exist_ok=True), (PUB / "run").mkdir(parents=True, exist_ok=True)
    sfx_bank.ensure(PUB / "sfx")
    sc = scenes()
    tone(PUB / "run" / "music.wav", 220, 5, 0.5)
    props = {"fps": 30, "transitionFrames": 9, "music": "run/music.wav", "musicVolume": 0.2, "musicCues": [], "musicDuck": 1,
             "sfxVolume": 0, "ambienceVolume": 0, "romanCaptions": True, "scenes": sc}
    settings.CFG.setdefault("intro", {})["enabled"] = True   # off in real videos since 2026-12-29; this still tests it
    props["intro"] = mbuild._intro(sc, {})
    at, n = props["intro"]["at"], props["intro"]["frames"]
    print("logo plays at", at / 30, "s for", n / 30, "s")
    pj = PUB / "run" / "props.json"
    pj.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")
    video = mbuild.render(pj, "shorts_check")
    ff = settings.binary("ffmpeg")
    raw = subprocess.run([ff, "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    wav, st, bad = np.frombuffer(raw, np.float32), _scene_starts(props), []
    if not 8 <= at / 30 <= 20:
        bad.append("the logo is not after the hook")
    for i, s in enumerate(sc):
        if s.get("voice"):
            t = (st[i] + (0 if i == 0 or s["transitionIn"] == "cut" else 9)) / 30
            on, before = level(wav, t + 0.05, 500 + 100 * i), level(wav, t - 0.3, 500 + 100 * i, 0.25) if t > 0.3 else 0
            print(f"scene {i:2} voice at {t:6.2f}s  level {on:.3f}  just before {before:.3f}")
            if on < 0.1 or before > on / 3:
                bad.append(f"scene {i}: voice not at {t:.2f}s")
    mus = [level(wav, t, 220) for t in (4.0, (at + n) / 30 + 3.5, (at + n) / 30 + 9)]
    print("music level in the hook, after the logo, later:", [round(m, 3) for m in mus])
    if min(mus) < 0.5 * max(mus):
        bad.append("the music level jumps after the logo")
    subprocess.run([ff, "-v", "error", "-y", "-i", str(video), "-vf", "fps=1/1.5,scale=384:-1,tile=6x6", "-frames:v", "1",
                    str(OUT / "opening.jpg")], check=True)
    # the longest title we have: the ending card must hold it
    board = {"title": "మన అమరావతి శిల్పం లండన్ బార్బర్ పెరట్లోకి ఎలా వెళ్ళింది?! | Test", "beats": [{}] * len(sc), "shorts": [{"from": 5, "to": 11, "title": "రక్తం నుంచి పుట్టే రాక్షసుడు! | Test"}]}
    settings.OUTPUT.mkdir(parents=True, exist_ok=True)
    work = settings.WORK / "shorts_check"
    work.mkdir(parents=True, exist_ok=True)
    made = shorts.make(board, props, video, work)
    if not made or not (work / "short_1.tall.mp4").exists():
        bad.append("no full-screen Short")
    for r in made:
        src = Path(r["file"])
        (OUT / "short.mp4").write_bytes(src.read_bytes())
        subprocess.run([ff, "-v", "error", "-y", "-i", str(src), "-vf", "fps=1/1.65,scale=300:-1,tile=7x2", "-frames:v", "1",
                        str(OUT / "short.jpg")], check=True)
        raw = subprocess.run([ff, "-v", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        if level(np.frombuffer(raw, np.float32), st[8] / 30 - r["start"] + 0.05, 1300) < 0.1:
            bad.append("the Short's sound does not match its picture")
    for b in bad:
        print("FAIL", b)
    print("SHORTS CHECK", "FAILED" if bad else "PASSED")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
