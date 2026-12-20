"""Quality gate run on every render before the run counts as done.

Writes output/qa/: qa_frame_1..6.png (evenly spaced), spectrogram.png (15 s of the mix), report.json.
Checks:
  a) no Wikimedia fallback image anywhere (beat media or alternate framings)
  b) every shot 3.0-5.5 s (3.5-5.5 target; a 6-7 s beat can only split into two ~3.2 s shots) and no frozen
     picture for 2 s or more (ffmpeg freezedetect)
  c) integrated loudness -17..-15 LUFS (motion engine: -15..-13, mastered to -14), music audible in the pauses, voice clearly on top
  d) zero ASCII digits / Latin acronyms in the text sent to TTS

    python -m ytauto.qa            # re-check the last render in output/
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np

from . import settings

QA = settings.OUTPUT / "qa"


def _ff(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([settings.binary("ffmpeg"), "-hide_banner", "-nostats", *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def frames(video: Path, duration: float) -> list[str]:
    out = []
    for k in range(6):
        t = duration * (k + 0.5) / 6
        p = QA / f"qa_frame_{k + 1}.png"
        _ff("-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=1280:-1", str(p))
        out.append(f"{p.name} @ {t:.1f}s")
    return out


def loudness(video: Path) -> dict[str, float]:
    err = _ff("-i", str(video), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
    summary = err[err.rfind("Summary:"):]
    get = lambda key: float(re.search(rf"{key}:\s+(-?[\d.]+)", summary).group(1))  # noqa: E731
    return {"integrated_lufs": get("I"), "lra_lu": get("LRA"), "true_peak_dbfs": get("Peak")}


def _pcm(path: Path) -> np.ndarray:
    raw = subprocess.run([settings.binary("ffmpeg"), "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32)


def stems(video: Path, voice: Path, board: dict[str, Any]) -> dict[str, float]:
    """Music level from the stems: mix minus the (gain-matched) voice leaves music + SFX; SFX windows skipped."""
    mix, vo = _pcm(video), _pcm(voice)
    # the AAC encoder delays the mix a few ms; find the lag by cross-correlation and undo it
    a, b = mix[:16000 * 20], vo[:16000 * 20]
    size = 1 << (len(a) + len(b)).bit_length()
    corr = np.fft.irfft(np.fft.rfft(a, size) * np.conj(np.fft.rfft(b, size)), size)
    lag = int(np.argmax(np.concatenate([corr[-800:], corr[:800]]))) - 800
    mix = mix[lag:] if lag > 0 else np.concatenate([np.zeros(-lag, np.float32), mix])
    n = min(len(mix), len(vo))
    mix, vo = mix[:n], vo[:n]
    g = float(np.dot(mix, vo) / (np.dot(vo, vo) + 1e-9))
    res = mix - g * vo
    sr = 16000
    keep = np.ones(n, np.float32)
    for t, _ in board.get("sfx_cues", []):
        keep[max(0, int((t - 0.2) * sr)):int((t + 2.4) * sr)] = 0.0
    # the closing fade-out dips the voice in the mix but not in the stem: leave it out
    keep[max(0, n - int((settings.CFG["audio"].get("music_fade", 2.5) + 0.3) * sr)):] = 0.0
    # fade (don't splice) around the SFX windows: hard joins would add clicks that read as loud music;
    # the silent stretches fall under ebur128's -70 LUFS gate
    keep = np.convolve(keep, np.ones(800, np.float32) / 800, mode="same")

    def lufs(a: np.ndarray, name: str) -> float:
        """Perceived loudness (K-weighted) rather than RMS, which over-counts the piano's bass."""
        import wave
        p = QA / f"_{name}.wav"
        with wave.open(str(p), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sr)
            w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
        err = _ff("-i", str(p), "-af", "ebur128", "-f", "null", "-").stderr
        p.unlink(missing_ok=True)
        m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
        return float(m[-1]) if m else -99.0
    v, m = lufs(g * vo * keep, "voice"), lufs(res * keep, "music")
    return {"voice_lufs": round(v, 1), "music_lufs": round(m, 1), "voice_over_music_db": round(v - m, 1)}


def balance(video: Path, board: dict[str, Any]) -> dict[str, float]:
    """Mix level while the narrator speaks vs. in the pauses between beats (where only music/SFX play)."""
    x = _pcm(video)
    sr = 16000

    def db(a: np.ndarray) -> float:
        return float(20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9))

    speech, pauses = [], []
    beats = board["beats"]
    cues = [t for t, _ in board.get("sfx_cues", [])]
    for i, b in enumerate(beats):
        mid0, mid1 = b["start"] + 0.4, b["start"] + 0.4 + min(1.5, (b["end"] - b["start"]) * 0.4)
        speech.append(x[int(mid0 * sr):int(mid1 * sr)])
        if i + 1 < len(beats):  # the gap is the last chapter/beat pause before the next start
            gap = 0.55 if beats[i + 1]["chapter"] != b["chapter"] else 0.2
            g0, g1 = beats[i + 1]["start"] - gap + 0.05, beats[i + 1]["start"] - 0.03
            near_sfx = any(c - 0.2 < g1 and g0 < c + 2.4 for c in cues)  # whoosh/swell would read as "music"
            if g1 > g0 and not near_sfx:
                pauses.append(x[int(g0 * sr):int(g1 * sr)])
    s = db(np.concatenate(speech)) if speech else -99.0
    p = db(np.concatenate(pauses)) if pauses else -99.0
    return {"speech_db": round(s, 1), "pause_db": round(p, 1), "voice_over_music_db": round(s - p, 1)}


def freezes(video: Path) -> list[str]:
    err = _ff("-i", str(video), "-vf", "freezedetect=n=-60dB:d=2", "-map", "0:v", "-f", "null", "-").stderr
    return re.findall(r"freeze_start: ([\d.]+)", err)


def spectrogram(video: Path, duration: float) -> str:
    p = QA / "spectrogram.png"
    _ff("-y", "-ss", f"{max(0.0, duration * 0.2):.1f}", "-t", "15", "-i", str(video), "-lavfi",
        "showspectrumpic=s=1280x480:legend=1:color=intensity:scale=log", str(p))
    return p.name


def run(board: dict[str, Any], video: Path, log=None) -> dict[str, Any]:
    from .editor import plan_shots

    QA.mkdir(parents=True, exist_ok=True)
    for old in QA.glob("*"):
        old.unlink()
    duration = float(subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout)
    shots = board.get("shots") or plan_shots(board)
    media = [b["media"] for b in board["beats"]] + [m for b in board["beats"] for m in b.get("media_alt", [])]
    wiki = [i for i, b in enumerate(board["beats"]) if b["media"]["provider"] == "wikimedia"
            or any(m["provider"] == "wikimedia" for m in b.get("media_alt", []))]
    lens = [round(s["dur"], 2) for s in shots]
    lo, hi = settings.CFG["visuals"].get("shot_seconds", [3.5, 5.0])
    # a beat of 5.6-6.9 s can't be cut into shots inside [3.5, 5.5]: allow the nearest split
    bad_shots = [(j, d) for j, d in enumerate(lens) if not lo - 0.75 <= d <= hi + 0.6]
    cards = [i for i, b in enumerate(board["beats"]) if b["media"]["provider"] == "card"]
    frozen = freezes(video)
    loud = loudness(video)
    bal = balance(video, board)
    voice = settings.OUTPUT / "voice.wav"
    mus = stems(video, voice, board) if voice.exists() else {"voice_lufs": 0, "music_lufs": -99, "voice_over_music_db": 99}
    leaks = [(i, m.group(0)) for i, b in enumerate(board["beats"])
             for m in re.finditer(r"[0-9]|\b[A-Z]{2,}\b", b.get("spoken", ""))]
    checks = {
        "a_no_wikimedia": {"pass": not wiki, "beats": wiki},
        "a_no_placeholder_cards": {"pass": not cards, "beats": cards},
        "b_shot_lengths": {"pass": not bad_shots, "range_s": [min(lens), max(lens)], "out_of_range": bad_shots},
        "b_motion": {"pass": not frozen, "frozen_at_s": frozen},
        "c_loudness": {"pass": -17 <= loud["integrated_lufs"] <= -15, **loud},
        # target 18-28 dB: the bed is -19 dB in pauses and ducked to -26 dB under a voice that rarely stops (~24 dB)
        "c_music_present": {"pass": mus["music_lufs"] > -55 and 18 <= mus["voice_over_music_db"] <= 28, **mus,
                            "pauses": bal},
        "d_tts_text_clean": {"pass": not leaks, "leaks": leaks[:10]},
    }
    report = {"video": video.name, "duration": round(duration, 2), "voice_engines": board.get("voice_engines"),
              "providers": sorted({m["provider"] for m in media}), "shots": len(shots),
              "checks": checks, "passed": all(c["pass"] for c in checks.values()),
              "frames": frames(video, duration), "spectrogram": spectrogram(video, duration)}
    (QA / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    summary = ", ".join(f"{k}={'ok' if v['pass'] else 'FAIL'}" for k, v in checks.items())
    if log:
        log.event("qa", f"{'PASSED' if report['passed'] else 'FAILED'}: {summary}; "
                        f"{loud['integrated_lufs']} LUFS, voice {mus['voice_over_music_db']} dB over music", report=report)
    return report


def _motion_sfx_times(props: dict[str, Any]) -> list[tuple[float, str]]:
    """Where motion/src/timeline.ts sfxCues() puts foley (seconds), so stems() can skip those windows."""
    from .motion_engine import _scene_starts
    fps, out = props["fps"], []
    for i, (s, t0) in enumerate(zip(props["scenes"], _scene_starts(props))):
        t = t0 / fps
        out.append((t, "transition"))
        if s.get("reveal") and i > 0:
            out += [(t - 1.6 + k * 0.4, "riser") for k in range(5)]
        ats = [h["at"] for h in (s.get("document") or {}).get("highlights", [])]
        ats += [p.get("at", 0.2) for p in (s.get("map") or {}).get("pins", [])]
        ats += [r.get("at", 0.4) for r in (s.get("map") or {}).get("routes", [])]
        ats += [it["at"] for it in (s.get("checklist") or {}).get("items", [])]
        ats += [(s.get("split") or {}).get("at", 0.3)] if s.get("split") else []
        # AI-scene shots: keyword labels pop (ui_pop) and archive insets slide in (paper_slide)
        ats += [sh.get("from", 0) / fps for sh in s.get("shots") or [] if sh.get("label") or sh.get("inset")]
        out += [(t + a, "fx") for a in ats]
    return out


AI_FLOOR = 0.5


def run_motion(board: dict[str, Any], video: Path, info: dict[str, Any], log=None) -> dict[str, Any]:
    """QA for the Remotion engine: real media, no freezes, loudness, music under (not over) the voice, clean TTS text."""
    QA.mkdir(parents=True, exist_ok=True)
    for old in QA.glob("*"):
        old.unlink()
    props = info["props"]
    duration = float(subprocess.run([settings.binary("ffprobe"), "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout)
    photos = [s["photo"]["src"] for s in props["scenes"] if s["type"] == "photo"]
    # a punch-in (build._punch_ins) re-uses the previous shot's picture on purpose: not a repeat
    photos += [sh["photo"]["src"] for s in props["scenes"] if s["type"] == "story" for sh in s["shots"]
               if not sh.get("punch")]
    dupes = sorted({p for p in photos if photos.count(p) > 1})
    if dupes:   # name them in the run log: the report file is only in the (large) artifact
        print(f"[qa] repeated pictures: {[(Path(d).name, photos.count(d)) for d in dupes][:12]}", flush=True)
    frozen = freezes(video)
    loud = loudness(video)
    mus = stems(video, settings.OUTPUT / "voice.wav", {"sfx_cues": _motion_sfx_times(props)})
    leaks = [(i, m.group(0)) for i, s in enumerate(props["scenes"])
             for m in re.finditer(r"[0-9]|\b[A-Z]{2,}\b", s.get("spoken", ""))]
    # 2026-12-18 Ramappa: the free image quota was spent by earlier failed runs, every AI still fell back to an
    # archive photo (10 AI images in 142 scenes, all keyword labels gone) and it still passed. Half the planned AI
    # stills is the floor; below it main.py holds the board until the quota resets.
    planned_ai = sum(1 for b in board.get("beats", []) for sh in (b.get("shots") or []) if not sh.get("search"))
    ai_ok = planned_ai == 0 or len(info["ai_credits"]) >= AI_FLOOR * planned_ai
    checks = {
        "a_ai_images": {"pass": ai_ok, "made": len(info["ai_credits"]), "planned": planned_ai,
                        "floor": AI_FLOOR},
        "a_photos_resolved": {"pass": len(photos) > 0, "photos": len(photos), "archive_credits": len(info["credits"]),
                              "ai_images": len(info["ai_credits"])},
        "a_no_repeated_photo": {"pass": not dupes, "repeated": dupes},
        "b_motion": {"pass": not frozen, "frozen_at_s": frozen},
        "c_loudness": {"pass": -15 <= loud["integrated_lufs"] <= -13, **loud},
        "c_music_present": {"pass": mus["music_lufs"] > -55 and 13 <= mus["voice_over_music_db"] <= 30, **mus},
        "d_tts_text_clean": {"pass": not leaks, "leaks": leaks[:10]},
    }
    report = {"video": video.name, "engine": "motion", "duration": round(duration, 2),
              "scenes": {k: sum(s["type"] == k for s in props["scenes"])
                         for k in ("story", "photo", "map", "document", "checklist", "split", "chapter")},
              "checks": checks, "passed": all(c["pass"] for c in checks.values()),
              "frames": frames(video, duration), "spectrogram": spectrogram(video, duration)}
    (QA / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    summary = ", ".join(f"{k}={'ok' if v['pass'] else 'FAIL'}" for k, v in checks.items())
    if log:
        log.event("qa", f"{'PASSED' if report['passed'] else 'FAILED'}: {summary}; "
                        f"{loud['integrated_lufs']} LUFS, voice {mus['voice_over_music_db']} dB over music", report=report)
    return report


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    board = json.loads((settings.OUTPUT / "storyboard.built.json").read_text(encoding="utf-8"))
    rep = run(board, settings.OUTPUT / "final_video.mp4")
    print(json.dumps(rep["checks"], ensure_ascii=False, indent=1))
    print("PASSED" if rep["passed"] else "FAILED", "- frames + spectrogram in", QA)
    sys.exit(0 if rep["passed"] else 1)
