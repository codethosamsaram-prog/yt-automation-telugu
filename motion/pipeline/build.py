"""Script + images -> scene JSON -> 1080p60 documentary render.

    python -m pipeline.build examples/sr71.script.json            # build props + render out/sr71.mp4
    python -m pipeline.build examples/sr71.script.json --props-only

The script is the scene schema (src/schema.ts) with local image paths and narration text instead of
public/ paths and frame counts. Narration uses the project's Telugu chain (ytauto.audio: number/acronym
normalization + edge-tts te-IN-MohanNeural with question/reveal pitch), so durations come from the real voice.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path

MOTION = Path(__file__).resolve().parent.parent
ROOT = MOTION.parent
sys.path.insert(0, str(ROOT))

from ytauto import audio, human_voice, settings  # noqa: E402

from . import archive, depth_layers, fact_sheet, saliency, sfx_bank  # noqa: E402

# Owner 2026-12-18 "why are the photos splitting": the 3-plane depth parallax cut every still at fixed depth
# quantiles, so one object (a pillar, the Nandi) landed in two planes that moved 0.35x vs 1.15x and visibly tore
# along the cut, over a smeared inpainted background. Default now: the whole picture moves as ONE plane (Ken Burns
# push/pan, nothing can tear). MOTION_PARALLAX=on brings the depth planes back (e.g. to test a better cutter).
PARALLAX = __import__("os").getenv("MOTION_PARALLAX", "off").lower() == "on"

PUBLIC = MOTION / "public"
RUN = PUBLIC / "run"
SALIENCY = os.getenv("MOTION_SALIENCY", "on") != "off"   # push-ins toward the subject (pipeline/saliency.py)
FPS = 30  # 30 fps: looks the same for documentary motion, renders ~2x faster than 60
T = 9  # transition frames (0.3 s)


def _asset(path: str, base: Path) -> str:
    """Copy a local asset into public/run/ and return its public path."""
    src = (base / path).resolve() if not Path(path).is_absolute() else Path(path)
    if not src.exists():
        raise FileNotFoundError(src)
    # archive photos are all called 00.jpg, 01.jpg... in per-query folders: keep public names unique
    tag = __import__("hashlib").md5(str(src).encode()).hexdigest()[:6]
    dst = RUN / f"{src.stem}_{tag}{src.suffix}" if src.parent != RUN else src
    if src != dst:
        shutil.copy(src, dst)
    return f"run/{dst.name}"


FALLBACKS: list[str] = []   # every photo search in the script (set in build()): last resort for a used-up search


def _searches(obj) -> list[str]:
    """All "search" values anywhere in a scene/shot/inset/split structure, in order."""
    out = []
    if isinstance(obj, dict):
        if isinstance(obj.get("search"), str):
            out.append(obj["search"])
        for v in obj.values():
            out += _searches(v)
    elif isinstance(obj, list):
        for v in obj:
            out += _searches(v)
    return out


def closeups(query: str) -> list[str]:
    """Other cuts of a named photo: "File:Name.jpg#30" starts 30% down. Cuts that look the same are refused by is_used."""
    name = query.split("#")[0]
    return [q for q in (f"{name}#{n}" for n in (15, 30, 45)) if q != query]


def _photo_file(spec: dict, base: Path, used: set[str], credits: list[dict]) -> str:
    """A scene image: an explicit file ("image"/"src"), or an archive photo for "search" (candidate "pick", default best)."""
    if spec.get("image") or spec.get("src"):
        return spec.get("image") or spec["src"]
    query, pick = spec["search"], spec.get("pick")
    if pick:
        cands = archive.search(query, sources=spec.get("sources"))
        c = next((c for c in cands if c["n"] == pick), None)
        if not c:
            # the search came back short (Openverse 429 rate limit on runners, a photo deleted on Commons): the plain
            # search below has the board's fallback searches; never kill the render (2026-12-20 Roopkund 'Nanda Devi')
            print(f"[archive] pick {pick} not among {len(cands)} candidates for {query!r}; searching without the pick")
            return _photo_file({k: v for k, v in spec.items() if k != "pick"}, base, used, credits)
        if archive.is_used(c, used):
            # the same photo was already shown (two shots picked it, or another search found it): never repeat it,
            # the render check refuses a photo shown twice (2027-01-01: seven repeats, the robot video was not uploaded).
            # A named file first gives way to another file the board names (2026-12-31: a search gave strangers)
            if archive.exact(query):
                about = archive.subject_words(query, spec.get("fallback_search"))
                named = [q for q in dict.fromkeys([spec.get("fallback_search"), *(spec.get("fallback_more") or []),
                                                   *FALLBACKS]) if q and q != query and archive.exact(q)]
                named.sort(key=lambda q: -len(archive.subject_words(q) & about))
                # first a close-up of the same photo (the one chosen for this line), last close-ups of the board's others
                for q in closeups(query) + named + [z for q in named for z in closeups(q)]:
                    try:
                        c = archive.fetch(q, used, spec.get("sources"))
                    except LookupError:
                        continue
                    print(f"[archive] {query!r} is already in the video; showing the board's {q!r}")
                    credits.append({k: c[k] for k in ("title", "author", "license", "provider", "source_url")})
                    return str(ROOT / c["file"])
            print(f"[archive] pick {pick} for {query!r} is already in the video; taking the next unused photo")
            return _photo_file({k: v for k, v in spec.items() if k != "pick"}, base, used, credits)
        if not archive.full(c):
            # a picked photo can vanish or shrink on Commons between writing and rendering (2026-12-19 Roopkund render
            # died on 'Himalaya trekking trail' pick 1): take the next good photo, never kill the render
            print(f"[archive] pick {pick} for {query!r}: full-size photo too small or unavailable; taking the next photo")
            return _photo_file({k: v for k, v in spec.items() if k != "pick"}, base, used, credits)
        archive.mark(c, used)
    else:
        # on the subject first (this search, then the board's other searches, title must match), and only then anything
        # at all: 2026-12-23 Chandrayaan-3 showed a palm-leaf museum and rice fields for a used-up "lander" search
        about = archive.subject_words(query, spec.get("fallback_search"))
        others = [q for q in dict.fromkeys([spec.get("fallback_search"), *(spec.get("fallback_more") or []), *FALLBACKS])
                  if q and q != query and archive.subject_words(q) & about]
        c = None
        for q in ([query] + others) if about else []:
            try:
                c = archive.fetch(q, used, spec.get("sources"), about=about)
                if q != query:
                    print(f"[archive] nothing left for {query!r}; same subject from {q!r}")
                break
            except LookupError:
                continue
        try:
            c = c or archive.fetch(query, used, spec.get("sources"))
        except LookupError:
            # one missing photo must not kill a 4-minute render: fall back to the video's main subject, then to every
            # other photo search of the video (insets and splits carry no fallback of their own; 2026-12-18 Ramappa)
            c = None
            rest = list(dict.fromkeys(q for q in (spec.get("fallback_search"), *(spec.get("fallback_more") or []), *FALLBACKS) if q))
            # a named photo is gone from Commons: when the board's others are shown too, a close-up of one of them
            for q in rest + [z for q in rest if archive.exact(q) for z in closeups(q)]:
                if q == query:
                    continue
                try:
                    c = archive.fetch(q, used, spec.get("sources"))
                    print(f"[archive] nothing left for {query!r}; used {q!r} instead")
                    break
                except LookupError:
                    continue
            if c is None:   # a photo of another place is better than a dead render, but only as the very last choice
                try:
                    c = archive.fetch(query, used, spec.get("sources"), any_place=True)
                except LookupError:
                    raise LookupError(f"no unused archive photo for {query!r} or any of the board's other searches") from None
    credits.append({k: c[k] for k in ("title", "author", "license", "provider", "source_url")})
    print(f"[archive] {query!r} -> #{c['n']} {c['title'][:60]} ({c['license']})")
    return str(ROOT / c["file"])


def _fact_document(fact: dict, idx: int, dur: float, t_in: float) -> dict:
    """A generated fact sheet; highlight sweeps spread over the first ~70% of the narration."""
    out = RUN / f"fact_{idx:02d}.jpg"
    if fact.get("style") == "news" and fact.get("outlet"):    # a real news report: the "why now" peg (2026-12-20)
        boxes = fact_sheet.news(fact["title"], fact["source"], fact["paragraphs"], fact.get("highlight", []), out,
                                fact["outlet"], fact.get("date", ""))
    else:
        boxes = fact_sheet.make(fact["title"], fact["source"], fact["paragraphs"], fact.get("highlight", []), out)
    start, span = t_in + 0.9, max(0.6, dur * 0.7 - 0.9)
    for i, b in enumerate(boxes):
        b["at"] = round(start + span * i / max(1, len(boxes)), 2)
    doc = {"src": f"run/{out.name}", "highlights": boxes, "dark": True}
    try:
        from PIL import Image
        with Image.open(out) as im:
            doc["aspect"] = round(im.width / im.height, 4)
    except Exception:  # noqa: BLE001
        pass
    if fact.get("headline") and fact.get("style") != "news":   # a clipping already has its own headline
        doc["headline"] = fact["headline"]
    return doc


GRADE: dict = {}          # Lab mean/std of this video's AI stills (set in build); empty = no grading
GRADE_STRENGTH = 0.6


def _lab_stats(path: Path):
    import cv2
    import numpy as np
    im = cv2.imread(str(path))
    if im is None:
        return None
    im = cv2.resize(im, (320, 180), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    return lab.mean(0), lab.std(0) + 1e-3


def _grade_target(scenes: list[dict], base: Path) -> dict:
    """The colour look of this video = the average Lab statistics of its AI stills."""
    import numpy as np
    files = [sh["image"] for sc in scenes for sh in (sc.get("shots") or []) if sh.get("image") and not sh.get("video")]
    stats = [st for f in files[:60] if (st := _lab_stats((base / f) if not Path(f).is_absolute() else Path(f)))]
    if len(stats) < 5:
        return {}
    return {"mean": np.mean([m for m, _ in stats], 0), "std": np.mean([s for _, s in stats], 0)}


def _graded(path: str, base: Path) -> str:
    """Reinhard et al. 2001 colour transfer, GRADE_STRENGTH of the way: a real photo takes the video's colour mood
    (the AI stills' Lab mean/spread) so archive snapshots and AI scenes cut together like one film (Gemini polish 6/10,
    2026-12-19). The file in the shared archive cache is never changed."""
    import cv2
    import numpy as np
    src = (base / path).resolve() if not Path(path).is_absolute() else Path(path)
    if not GRADE or not src.exists():
        return path
    im = cv2.imread(str(src))
    if im is None:
        return path
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    m, s = lab.reshape(-1, 3).mean(0), lab.reshape(-1, 3).std(0) + 1e-3
    ratio = np.clip(GRADE["std"] / s, 0.7, 1.4)                     # never flatten or blow out a photo
    moved = (lab - m) * ratio + GRADE["mean"]
    out = lab + GRADE_STRENGTH * (moved - lab)
    res = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    tag = __import__("hashlib").md5(str(src).encode()).hexdigest()[:6]
    dst = RUN / f"graded_{src.stem}_{tag}.jpg"
    cv2.imwrite(str(dst), res, [cv2.IMWRITE_JPEG_QUALITY, 93])
    return str(dst)


# The cold-open montage's beat grid (owner 2026-12-20 "next level: swap many clips in milliseconds, like the strong
# intros of top channels"). 120 BPM at 30 fps = 15 frames a beat: 4 cuts on the beat, 8 on the 8th, 8 on the 16th,
# then 8 flash frames of 2 (the classic accelerating trailer build), a 0.27 s black + silent DROP, then the logo lands
# on the BRAAM. motion/pipeline/intro_bgm.py writes the music from this same grid, so every cut has its hit.
GLIMPSE_GRID = [15, 15, 15, 15, 8, 7, 8, 7, 8, 7, 8, 7, 4, 4, 4, 3, 4, 4, 4, 3, 2, 2, 2, 2, 2, 2, 2, 2]
GLIMPSE_DROP = 8
STING_FRAMES = 96
HOOK_S = (8.0, 13.0, 20.0)   # the logo comes after the hook: earliest, ideal, latest second (owner 2026-12-23)


def _hook_end(scenes: list[dict]) -> int:
    """Main-timeline frame where the hook ends and the short logo plays: the scene start nearest 13 s (a chapter card
    in the window wins). Only scenes that already open on a hard cut (their word and shot times are built for it) or
    voiceless chapter cards. 0 = no fitting scene: the logo opens the video."""
    lo, ideal, hi = (x * FPS for x in HOOK_S)
    clock, best = 0, None
    for i, s in enumerate(scenes):
        ok = s.get("transitionIn", "whip") == "cut" or (s.get("type") == "chapter" and not s.get("voice"))
        if i and ok and lo <= clock <= hi and not s.get("reveal"):   # a reveal's music drop must not be split by the logo
            rank = (s.get("type") != "chapter", abs(clock - ideal))
            if best is None or rank < best[0]:
                best = (rank, i, clock)
        clock += s["durationInFrames"]
        if i + 1 < len(scenes) and scenes[i + 1].get("transitionIn", "whip") != "cut":
            clock -= T
    if not best:
        return 0
    _, i, clock = best
    if scenes[i].get("transitionIn", "whip") != "cut":
        clock += T
        scenes[i]["transitionIn"] = "cut"
    return clock


def _glimpse(scenes: list[dict], n: int) -> list[dict]:
    """n moments for the cold-open montage: every AI clip and real clip of the video (each moment its own part of
    the clip), then reveal and AI stills, from 8-92 % of the video (the ending stays unspoiled), in story order.
    Fewer sources than cuts = the same clip again from another second (trailers do this too)."""
    m = len(scenes)
    clips, stills = [], []
    for i, sc in enumerate(scenes):
        if not (0.08 * m <= i <= 0.92 * m):
            continue
        for sh in sc.get("shots") or []:
            ph = sh.get("photo") or {}
            if not ph.get("src") or sh.get("punch"):
                continue
            lab = sh.get("label") if sh.get("label") and not ph.get("realVideo") else None
            item = {"src": ph["src"], **({"label": lab} if lab else {})}
            if ph.get("video"):
                clips.append((i, {**item, "video": ph["video"], "videoFrom": float(ph.get("videoFrom") or 0),
                                  "_len": float(ph.get("videoSeconds") or 4)}))
            elif sc.get("reveal") or not ph.get("realVideo"):
                stills.append((0 if sc.get("reveal") else 1, i, item))
    stills.sort(key=lambda r: r[0])
    pool = [c for _, c in clips] + [it for _, _, it in stills[: max(0, n - len(clips))]]
    if not pool:
        return []
    order = sorted(range(len(pool)), key=lambda k: k)          # story order as collected
    out, used = [], {}
    for k in range(n):
        it = dict(pool[order[k % len(pool)]])
        rep = used.get(it["src"], 0)
        used[it["src"]] = rep + 1
        if it.get("video") and rep:
            it["videoFrom"] = round((it["videoFrom"] + 1.3 * rep) % max(0.5, it["_len"] - 1.0), 2)
        if rep:
            it.pop("label", None)
        it.pop("_len", None)
        if not it.get("videoFrom"):
            it.pop("videoFrom", None)
        out.append(it)
    return out


# The channel's ONE intro (owner 2026-12-21: "no glimpse of every video; one channel intro of the topics we cover,
# space and news too; good pictures, it opens every video"). Same 28 cuts in every video, on GLIMPSE_GRID: the first
# four (the 0.5 s cuts) slam a topic word (ARCHITECTURE / SPACE / LEGENDS / NEWS; owner 2026-12-21: no Taj Mahal), then the build runs through every topic. Pictures: public/brand/intro/
# (free Commons/NASA/ISRO pictures, credited in every description from credits.json). Never a Nizam (owner rule).
CHANNEL_MONTAGE = [("11_temple", "ARCHITECTURE"), ("00_space", "SPACE"), ("16_mahabharata", "LEGENDS"), ("07_news", "NEWS"),
                   "21_history", "05_space", "17_richest", "13_temple", "01_space", "09_news", "31_history",
                   "15_mahabharata", "14_temple", "02_space", "24_heroes", "19_museum", "06_space", "26_culture",
                   "12_temple", "04_space", "03_space", "23_history", "00_space", "11_temple", "16_mahabharata",
                   "05_space", "07_news", "01_space"]


def _channel_montage(n: int) -> list[dict]:
    out = []
    for item in CHANNEL_MONTAGE[:n]:
        name, label = item if isinstance(item, tuple) else (item, None)
        src = f"brand/intro/{name}.jpg"
        if (PUBLIC / src).exists():
            out.append({"src": src, **({"label": label} if label else {})})
    return out if len(out) == n else []


def _follow_hint(scenes: list[dict]) -> dict | None:
    """Where the small silent subscribe pill shows (4 s at most): the plain picture scene nearest 80 s, between 60 and 150 s, with no label,
    badge, proof photo or reveal, so it never covers something to read. No such scene = no pill."""
    clock, best = 0, None
    for i, s in enumerate(scenes):
        if i and s.get("transitionIn", "whip") != "cut":
            clock -= T
        start, n = clock + (T if i else 0), s["durationInFrames"] - 2 * T
        plain = s.get("type") in ("story", "photo") and not s.get("badge") and not s.get("reveal") and not any(
            sh.get("label") or sh.get("inset") or sh.get("quote") for sh in s.get("shots") or [])
        if plain and n >= 3 * FPS and 60 * FPS <= start <= 150 * FPS and (best is None or abs(start - 80 * FPS) < abs(best[0] - 80 * FPS)):
            best = (start, min(n, 4 * FPS))
        clock += s["durationInFrames"]
    logo = PUBLIC / settings.CFG.get("intro", {}).get("logo", "brand/emblem.jpg")
    return {"from": best[0], "frames": best[1], "logo": logo.relative_to(PUBLIC).as_posix()} if best and logo.exists() else None


def _intro(scenes: list[dict], script: dict) -> dict | None:
    """Cold-open montage + channel sting before scene 0 (config.json "intro"; a board may set "intro": false)."""
    cfg = settings.CFG.get("intro", {})
    if not cfg.get("enabled", True) or script.get("intro") is False:
        return None
    logo = PUBLIC / cfg.get("logo", "brand/emblem.jpg")
    if not logo.exists():
        return None
    k = FPS / 30
    grid = [max(1, round(f * k)) for f in GLIMPSE_GRID]
    mode = cfg.get("montage", "none")
    glimpse = _channel_montage(len(grid)) if mode == "channel" else _glimpse(scenes, len(grid)) if mode == "video" else []
    for g, f in zip(glimpse, grid):
        g["len"] = f
    gl = sum(grid) + round(GLIMPSE_DROP * k) if glimpse else 0
    bgm = PUBLIC / "brand/intro_bgm.wav"
    sting = STING_FRAMES if glimpse else int(cfg.get("sting_frames", 75))
    return {"frames": gl + round(sting * k), "glimpseFrames": gl, "at": 0 if glimpse else _hook_end(scenes), "logo": logo.relative_to(PUBLIC).as_posix(),
            "glimpse": glimpse, **({"bgm": "brand/intro_bgm.wav"} if bgm.exists() else {}),
            "bgmSkip": 0 if glimpse else round((sum(GLIMPSE_GRID) + GLIMPSE_DROP) * k)}


def _is_mono(path: Path) -> bool:
    """True for a black-and-white or faded old photo (Lab chroma spread tiny). Johnny Harris shows archive photos of
    historical figures fully b/w on a paper print: a half-coloured scan looks like a mistake, a clean b/w one looks
    like evidence."""
    st = _lab_stats(path)
    if not st:
        return False
    m, s = st
    import numpy as np
    return float(np.hypot(m[1] - 128, m[2] - 128)) < 5 and float(max(s[1], s[2])) < 4


def _video_look(frame: Path) -> str | None:
    """CSS filter that moves a real stock/Commons clip toward the video's colour mood, from its first frame: the
    video counterpart of _graded (Reinhard 2001 can't run per frame in Remotion, so brightness/contrast/saturation
    follow the Lab mean/spread ratios, GRADE_STRENGTH of the way, clamped). Saturated stock timelapses were the
    loudest cut in the Konark preview (2026-12-20)."""
    import numpy as np
    if not GRADE or not frame.exists():
        return None
    st = _lab_stats(frame)
    if not st:
        return None
    (m, s), k = st, GRADE_STRENGTH
    chroma = lambda mm, ss: float(np.hypot(ss[1], ss[2]) + 0.5 * np.hypot(mm[1] - 128, mm[2] - 128))
    b = 1 + k * (float(np.clip(GRADE["mean"][0] / max(m[0], 1), 0.75, 1.25)) - 1)
    c = 1 + k * (float(np.clip(GRADE["std"][0] / s[0], 0.8, 1.25)) - 1)
    sat = 1 + k * (float(np.clip(chroma(GRADE["mean"], GRADE["std"]) / max(chroma(m, s), 1), 0.6, 1.3)) - 1)
    if max(abs(b - 1), abs(c - 1), abs(sat - 1)) < 0.03:
        return None
    return f"brightness({b:.2f}) contrast({c:.2f}) saturate({sat:.2f})"


def _photo_spec(spec: dict, base: Path, used: set[str], credits: list[dict], parallax: bool = True) -> dict:
    """Image file (AI shot or archive search) -> public photo dict with depth planes."""
    photo = {"motion": spec.get("motion", "push_in"), "era": spec.get("era", "modern"), "frame": "full"}
    f = _photo_file(spec, base, used, credits)
    if not (spec.get("image") or spec.get("src")) and spec.get("era", "modern") != "archival":
        f = _graded(f, base)                                        # real archive photo: match the video's look
    photo["src"] = _asset(f, base)
    if spec.get("video"):  # hero clip: real motion, so no depth planes needed
        photo["video"] = _asset(spec["video"], base)
        photo["videoSeconds"] = float(spec.get("video_seconds") or 3.0)
        if spec.get("real_video"):
            photo["realVideo"] = True                       # critic T13 counts these apart from AI clips (T6)
            look = _video_look(base / spec["image"] if not Path(spec["image"]).is_absolute() else Path(spec["image"]))
            if look:
                photo["look"] = look
        return photo
    if not photo["motion"].startswith("pan") and SALIENCY:
        fc = saliency.focus(PUBLIC / photo["src"])   # the push-in moves toward the subject
        if fc:
            photo["focus"] = fc
    if parallax and PARALLAX:
        info = depth_layers.make_planes(PUBLIC / photo["src"], RUN)
        photo["planes"] = [f"run/{p}" for p in info["planes"]]
    return photo


def _pauses(wav: Path, min_gap: float = 0.12) -> list[tuple[float, float]]:
    """Breaths/pauses inside a narration take: (start, end) seconds where the 20 ms RMS stays 16 dB under the speech
    (tuned on the owner's takes 2026-11-26: 26 dB missed soft breaths)."""
    import numpy as np
    sig = audio._read(wav)
    hop = int(0.02 * audio.SR)
    rms = np.sqrt(np.convolve(sig ** 2, np.ones(hop) / hop, mode="same")[::hop] + 1e-12)
    loud = np.percentile(rms, 90)
    quiet = rms < loud * 10 ** (-16 / 20)
    end = len(rms) * 0.02 - 0.3  # the tail after the last word is not a pause
    out, start = [], None
    for k, q in enumerate(np.append(quiet, False)):
        if q and start is None:
            start = k
        elif not q and start is not None:
            a, b = start * 0.02, k * 0.02
            if b - a >= min_gap and a > 0.15 and b < end:  # skip the lead-in silence and the tail
                out.append((a, b))
            start = None
    return out


def _cue_frame(spec: dict, words: list[dict], shots: list[dict], frames: int, t_in: int) -> int | None:
    """The shot's own cue word: the picture changes 0.2 s before the word it shows is spoken. B-Script (Huber et al.,
    CHI 2019, 115 expert editors): the word a b-roll shot illustrates is spoken within 1 s of the shot's start in 73 %
    of expert insertions, a stronger signal than pauses or sentence ends. None (= the old even split) when the beat has
    no such word or the cut would leave a neighbour under 1.2 s."""
    cue = (spec.get("cue") or "").strip(" .,!?…'\"")
    if not cue or not words:
        return None
    prev = shots[-1]["from"] if shots else 0
    for w in words:
        tok = w["w"].strip(" .,!?…'\"‘’“”")
        if tok.startswith(cue) or (len(cue) >= 3 and cue in tok):
            f = round(w["t"] * FPS) - round(0.2 * FPS)
            if f - prev >= 36 and frames - f >= 36 + T:
                return max(t_in + 6, f)
            return None
    return None


def _story(raw: dict, words: list[dict], frames: int, t_in: int, base: Path, used: set[str], credits: list[dict],
           pauses: list[tuple[float, float]] | None = None) -> list[dict]:
    """1-3 shots splitting one beat. With a recorded take each cut lands in the narrator's real pause nearest the
    even split (the picture turns when the sentence turns); with TTS, just before the word at the split."""
    shots, n = [], len(raw["shots"])
    for k, spec in enumerate(raw["shots"]):
        cue = _cue_frame(spec, words, shots, frames, t_in) if k else None
        if k == 0:
            start = 0
        elif cue is not None:
            start = cue
        elif pauses:
            voiced = (frames - t_in - T) / FPS
            goal = voiced * k / n
            # nearest pause to the even split, favouring longer ones (a sentence break beats a quick breath)
            prev = (shots[-1]["from"] - t_in) / FPS if shots else 0.0
            # only pauses that leave both neighbouring shots >= 1.2 s on screen
            ok = [p for p in pauses if prev + 1.2 <= (p[0] + p[1]) / 2 <= voiced - 1.2]
            a, b = min(ok, key=lambda p: abs((p[0] + p[1]) / 2 - goal) - (p[1] - p[0])) if ok else (goal, goal)
            mid = (a + b) / 2 if abs((a + b) / 2 - goal) < voiced * 0.35 else goal
            start = max(t_in + 6, round(t_in + mid * FPS))
        elif words:
            w = words[min(len(words) - 1, round(k * len(words) / n))]
            start = max(t_in + 6, round(w["t"] * FPS) - 3)
        else:
            start = round(frames * k / n)
        try:
            shot = {"photo": _photo_spec(spec, base, used, credits), "from": start}
        except LookupError as exc:
            # every photo search failed (sources down/rate-limited): the beat's other shots cover its time
            if n > 1 and (shots or k < n - 1):
                print(f"[story] shot {k} dropped: {exc}")
                continue
            raise
        for f in ("label", "quote"):
            if spec.get(f):
                shot[f] = spec[f]
        if spec.get("label") and spec.get("label_te"):
            shot["labelSub"] = spec["label_te"]       # Telugu meaning under the English keyword (owner 2026-12-19)
        if spec.get("ai"):
            shot["ai"] = True
        if spec.get("inset"):
            ins = spec["inset"]
            try:  # evidence is a bonus: a missing archive photo must not stop the render
                shot["inset"] = {"src": _asset(_photo_file(ins, base, used, credits), base)}
                if _is_mono(PUBLIC / shot["inset"]["src"]):
                    shot["inset"]["mono"] = True   # an old b/w or faded photo: shown fully b/w, like an archive print
                if ins.get("label"):
                    shot["inset"]["label"] = ins["label"]
            except (LookupError, OSError) as exc:
                print(f"[inset] skipped {ins.get('search')!r}: {exc}")
        shots.append(shot)
    if not shots:
        raise LookupError("no shot of this beat could get a picture")
    # a shot squeezed under ~1.2 s by word timing reads as a glitch: drop it
    keep = [shots[0]] + [b for a, b in zip(shots, shots[1:]) if b["from"] - a["from"] >= 36]
    keep = [a for a, b in zip(keep, keep[1:] + [{"from": frames}]) if b["from"] - a["from"] >= 36] or keep[:1]
    keep[0]["from"] = 0
    out = _punch_ins(keep, raw, words, frames, t_in)
    _sync_labels(out, words, frames)
    return out


def _sync_labels(shots: list[dict], words: list[dict], frames: int) -> None:
    """A keyword label pops 0.13 s before its word is spoken inside its shot (temporal contiguity + signaling:
    the cue and the narration at once), matched on the Telugu meaning (label_te) or, for names, on the romanised
    word. Default: 6 frames into the shot, as before."""
    strip = " .,!?…'\"‘’“”:;()-"
    for k, sh in enumerate(shots):
        if not sh.get("label"):
            continue
        a, b = sh["from"], (shots[k + 1]["from"] if k + 1 < len(shots) else frames) - 30
        te = [t.strip(strip) for t in (sh.get("labelSub") or "").split() if len(t.strip(strip)) >= 2]
        en = _place_key(sh["label"])[:6]
        for w in words:
            f = round(w["t"] * FPS)
            if not a + 4 <= f <= b:
                continue
            tok = w["w"].strip(strip)
            hit = any(tok.startswith(t[:max(2, len(t) - 2)]) for t in te)
            if not hit and len(en) >= 4:
                try:
                    from difflib import SequenceMatcher
                    from ytauto.align import romanize
                    key = _place_key(romanize(tok))
                    hit = bool(key) and SequenceMatcher(None, en, key[:len(en)]).ratio() >= 0.8
                except Exception:  # noqa: BLE001
                    hit = False
            if hit:
                sh["labelAt"] = max(0, f - a - 4)
                break


PUNCH_ENERGY, PUNCH_MIN_S, PUNCH_SCALE = 1.15, 2.8, 1.15


def _sync_items(items: list[dict], words: list[dict]) -> None:
    """Each checklist tick lands 0.1 s before the narration word it names (Mayer's temporal contiguity principle:
    words and their picture at the same moment, d ~ 1.2 across studies; Mayer 2009, Multimedia Learning). Was the
    writer's guess at ~1.56 words/s. Items are matched in order; an item with no matching word keeps its 'at'."""
    strip = " .,!?…'\"‘’“”:;()-"
    toks = [w["w"].strip(strip) for w in words]
    j, prev = 0, None
    for it in items:
        keys = [k.strip(strip) for k in str(it.get("text", "")).split() if len(k.strip(strip)) >= 2]
        hit = next((n for n in range(j, len(toks))
                    if any(toks[n].startswith(k[:max(2, len(k) - 2)]) for k in keys)), None)
        if hit is not None:
            it["at"] = round(max(0.2, words[hit]["t"] - 0.1), 2)
            j = hit + 1
        elif prev is not None:
            it["at"] = round(max(float(it.get("at") or 0), prev + 0.6), 2)   # unmatched: keep the order
        prev = float(it.get("at") or 0)


def _place_key(text: str) -> str:
    """Loose spelling key so an English place label and a romanised Telugu word meet: 'Roopkund' ~ 'ruupkumdd'."""
    import re as _re
    t = text.lower().replace("oo", "u").replace("ee", "i").replace("ck", "k").replace("c", "k").replace("w", "v")
    t = _re.sub(r"[^a-z]", "", t).replace("h", "").replace("v", "b")
    t = _re.sub(r"m(?=[kgcjtdpb])", "n", t)
    return _re.sub(r"(.)\1+", r"\1", t)


def _sync_pins(spec: dict, words: list[dict]) -> int:
    """Map pins / labelled routes appear 0.1 s before the narration names the place (temporal contiguity), matched
    through the uroman romanisation of the Telugu words (ytauto.align.romanize). Returns how many were moved."""
    try:
        from ytauto.align import romanize
    except Exception:  # noqa: BLE001
        return 0
    from difflib import SequenceMatcher
    try:
        keys = [_place_key(romanize(w["w"])) for w in words]
    except Exception:  # noqa: BLE001 - no uroman on this machine
        return 0
    moved = 0
    for item in [*(spec.get("pins") or []), *(r for r in spec.get("routes") or [] if r.get("label"))]:
        want = _place_key(item["label"].split(",")[0].split("|")[0])[:6]
        if len(want) < 3:
            continue
        hit = next((n for n, k in enumerate(keys) if k and SequenceMatcher(None, want, k[:len(want)]).ratio() >= 0.75),
                   None)
        if hit is not None:
            item["at"] = round(max(0.2, words[hit]["t"] - 0.1), 2)
            moved += 1
    return moved


def _max_shot_s(energy: float) -> float:
    """Longest a still may hold before a punch-in, by the act's energy (motion_engine._arc): 2.8 s at the hook and
    climax (energy 1.15+), 4.2 s at normal energy, 5.2 s in the calm middle. Cutting 2016: shots shorten toward the
    climax; AIR long-form study: calm holds, then bursts. Critic on Ramappa 2026-12-19: median shot 3.7 s, too long."""
    return max(PUNCH_MIN_S, min(5.2, 4.2 - (energy - 1.0) * 9.33))


def _punch_ins(shots: list[dict], raw: dict, words: list[dict], frames: int, t_in: int) -> list[dict]:
    """Shorter shots without new images: a still shot longer than _max_shot_s(energy) is split, preferably in a
    pause between words near its middle (else at the word nearest it), and the second half is a hard cut to a
    tighter crop of the same picture toward its subject (the editor's punch-in). Never on a hero clip (its video
    would restart). Labels/quotes/insets stay on the first half."""
    limit = _max_shot_s(float(raw.get("energy") or 1))
    out = []
    for k, sh in enumerate(shots):
        out.append(sh)
        end = shots[k + 1]["from"] if k + 1 < len(shots) else frames - T
        # a clip is split too (critic T4, Ramappa: a 9.3 s hero clip): the second half continues the SAME video
        # from where the cut leaves it (videoFrom), at the rate the whole span needs, so nothing restarts
        vid = sh["photo"].get("video")
        if sh.get("punch") or end - sh["from"] < (max(limit, 4.5) if vid else limit) * FPS:
            continue
        lo, hi = sh["from"] + round(1.3 * FPS), end - round(1.2 * FPS)
        mid = (sh["from"] + end) // 2
        marks = [(t_in + round(w["t"] * FPS) - 2, (w["t"] - words[j - 1]["e"]) if j else 0.0)
                 for j, w in enumerate(words)]
        marks = [(m, gap) for m, gap in marks if lo <= m <= hi]
        if not marks:
            cut = mid
        else:   # a breath between words (>= 0.12 s) within ~0.6 s of the middle beats the exact middle
            pauses = [m for m, gap in marks if gap >= 0.12 and abs(m - mid) <= 0.6 * FPS]
            cut = min(pauses or [m for m, _ in marks], key=lambda m: abs(m - mid))
        if vid:
            secs = float(sh["photo"].get("videoSeconds") or 3.0)
            rate = max(0.5, min(1.0, (secs * FPS - 2) / max(1, end - sh["from"])))
            sh["photo"] = {**sh["photo"], "videoRate": round(rate, 3)}
            second = {**sh["photo"], "videoFrom": round((cut - sh["from"]) * rate / FPS, 3)}
            out.append({"photo": second, "from": cut, "punch": PUNCH_SCALE})
            continue
        out.append({"photo": sh["photo"], "from": cut, "punch": PUNCH_SCALE})
    return out


HOLD_SCALE, HOLD_SPLIT_S = 1.28, 4.5


def _hold_pictures(scenes: list[dict]) -> None:
    """A line that had a proof card (owner 2027-01-01: those cards and their marker sound are gone) shows a closer view of the
    picture before it; a long line changes halfway to a closer view of the next picture. A still goes before a clip's first
    frame, and two such lines in a row never show the same picture."""
    def pics(j: int, last: bool) -> dict | None:
        if not 0 <= j < len(scenes) or scenes[j].get("hold"):
            return None
        sc = scenes[j]
        sh = (sc.get("shots") or [{"photo": sc["photo"]} if sc.get("photo") else {}])[-1 if last else 0]
        return sh if (sh.get("photo") or {}).get("src") else None

    def view(sh: dict) -> dict:
        ph = {k: v for k, v in sh["photo"].items() if not k.startswith("video") and k != "realVideo"}
        return {"photo": ph, "punch": HOLD_SCALE if sh.get("punch") else PUNCH_SCALE, **({"ai": True} if sh.get("ai") else {})}

    for i, sc in enumerate(scenes):
        if not sc.get("hold"):
            continue
        before, after = pics(i - 1, True), pics(i + 1, False)
        near = [p for p in (before, after) if p] or [p for d in range(2, len(scenes)) for p in (pics(i - d, True), pics(i + d, False)) if p][:1]
        if not near:
            raise LookupError("no picture in the whole video for a line without its own")
        near.sort(key=lambda p: bool(p["photo"].get("video")))          # stable: the one before stays first
        stills = [p for p in near if not p["photo"].get("video")]
        two = len(stills) == 2 and stills[0]["photo"]["src"] != stills[1]["photo"]["src"] and not scenes[i + 1].get("reveal")
        sc["shots"] = [{**view(near[0]), "from": 0}]
        end = sc["durationInFrames"] - T
        if end < HOLD_SPLIT_S * FPS:
            continue
        cut = min([round(w["t"] * FPS) - 2 for w in sc.get("words") or []] or [end // 2], key=lambda f: abs(f - end // 2))
        if not 36 <= cut <= end - 36:
            cut = end // 2
        second = view(stills[1]) if two else {**view(near[0]), "punch": PUNCH_SCALE if sc["shots"][0]["punch"] == HOLD_SCALE else HOLD_SCALE}
        sc["shots"].append({**second, "from": cut})


def _take_gain(wav: Path, target: float = -19.0) -> float:
    """dB to bring a recorded take to `target` LUFS (before the studio compressor), capped at +30 dB."""
    err = subprocess.run([settings.binary("ffmpeg"), "-hide_banner", "-i", str(wav), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    import re as _re
    m = _re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return min(30.0, target - float(m[-1])) if m else 0.0


def _voice(i: int, text: str, reveal: bool, work: Path, take: str | None = None) -> tuple[str, float, list[dict]]:
    """Narration for one scene: the narrator's recorded take when there is one, else edge-tts."""
    tokens = text.split()
    wav = RUN / f"voice_{i:02d}.wav"
    if take:
        shutil.copy(take, wav)
        spoken, words = None, None
    else:
        spoken = [audio.normalize_telugu_tts(t) if t != "ఒక" else t for t in audio.normalize_tokens(tokens)]
        words = audio.edge_beat(" ".join(spoken), reveal, wav, work, f"m{i:02d}")
    # studio chain (EQ + compressor) per scene; loudness is normalised once on the final mix
    chain = ",".join(f for f in settings.CFG["audio"]["voice_master"].split(",") if not f.startswith("loudnorm"))
    raw = wav.with_name(wav.stem + "_raw.wav")
    wav.replace(raw)
    if take:  # a human take: bring every line to the same loudness first (mic distance varies line to line)
        rnn = str(ROOT / "assets" / "rnnoise" / "cb.rnnn").replace("\\", "/").replace(":", "\\:")
        # arnndn spits a full-scale burst into the last ~30 ms at end of stream (some lengths only), which
        # forced the final loudnorm into dynamic mode: pad 0.5 s of silence first, trim back right after
        take_s = len(audio._read(raw)) / audio.SR
        converted = human_voice.is_converted(take)
        tts = human_voice.is_tts(take)
        # a voice-changed take is clean generated audio: no denoisers/gate/de-esser (they dull the target voice)
        clean = (f"apad=pad_dur=0.5,arnndn=m='{rnn}':mix=0.95,atrim=duration={take_s:.4f},afftdn=nr=6:nf=-55,"
                 # soft downward gate: room tone between words drops ~20 dB, words untouched
                 "agate=threshold=0.012:ratio=2.5:range=0.1:attack=4:release=180,") if not converted else ""
        chain = (f"volume={_take_gain(raw):.1f}dB,{clean}"
                 # trim dead air at both ends, keep a short natural lead-in / tail
                 f"silenceremove=start_periods=1:start_threshold=-42dB:start_silence={0.03 if tts else 0.12},areverse,"
                 f"silenceremove=start_periods=1:start_threshold=-42dB:start_silence={0.05 if tts else 0.2},areverse,"
                 # a hesitation longer than 0.5 s is cut down to 0.5 s ("..." pauses stay, dead air goes)
                 "silenceremove=stop_periods=-1:stop_duration=0.5:stop_threshold=-42dB:stop_silence=0.5,"
                 + ("deesser=i=0.5:m=0.5:f=0.5," if not converted else "") +
                 # "radio storyteller" (owner's pick 2026-11-26): warm body, airy top, close-mic compression,
                 # a whisper of room so it isn't bone-dry. Replaces the generic studio chain for human takes.
                 "equalizer=f=180:t=q:w=1.0:g=2,highshelf=f=8000:g=3,"
                 "acompressor=threshold=-24dB:ratio=4:attack=5:release=120:makeup=3,"
                 "aecho=1.0:0.95:22:0.05,alimiter=limit=0.89:level=disabled")  # out_gain 0.4 cut the voice ~9 dB under the music
    subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", str(raw), "-af", chain,
                    "-ar", str(audio.SR), "-ac", "1", str(wav)], check=True)
    raw.unlink()
    dur = len(audio._read(wav)) / audio.SR
    if take:
        times = human_voice.word_times(tokens, wav)
        _voice.spoken[i] = ""  # a person read it: nothing for the TTS-leak check
    else:
        times = audio.token_times(tokens, spoken, words, dur)
        _voice.spoken[i] = " ".join(spoken)
    return f"run/{wav.name}", dur, [{"w": tok, "t": round(t, 3), "e": round(e, 3)} for tok, (t, e) in zip(tokens, times)]


_voice.spoken = {}  # scene index -> the exact text the TTS spoke (QA checks it for digit/acronym leaks)


def build(script_path: Path) -> Path:
    script = json.loads(script_path.read_text(encoding="utf-8"))
    base = script_path.parent
    shutil.rmtree(RUN, ignore_errors=True)
    RUN.mkdir(parents=True)
    work = settings.WORK / "motion"
    work.mkdir(parents=True, exist_ok=True)
    sfx_bank.ensure(PUBLIC / "sfx")
    scenes, credits, used = [], [], set()
    FALLBACKS[:] = list(dict.fromkeys(_searches(script["scenes"])))
    GRADE.clear()
    GRADE.update(_grade_target(script["scenes"], base))
    print(f"[grade] real photos take the AI stills' look: {'on' if GRADE else 'off (under 5 AI stills)'}")
    for i, raw in enumerate(script["scenes"]):
        s = {k: v for k, v in raw.items() if k not in ("narration", "image", "search", "pick", "sources", "fact", "fallback_search", "fallback_more", "take", "shots")}
        s.setdefault("id", f"s{i:02d}")
        t_in = 0 if i == 0 or s.get("transitionIn") == "cut" else T
        if raw.get("narration"):
            voice, dur, words = _voice(i, raw["narration"], raw.get("reveal", False), work, raw.get("take"))
            s["voice"] = voice
            s["spoken"] = _voice.spoken[i]
            s["words"] = [{**w, "t": w["t"] + t_in / FPS, "e": w["e"] + t_in / FPS} for w in words]
        else:
            dur = float(raw.get("seconds", 3.0))
        if s["type"] == "photo":
            photo = dict(s.get("photo", {}))
            img = _asset(_photo_file(raw, base, used, credits), base)
            photo["src"] = img
            if photo.pop("parallax", True) and PARALLAX:
                info = depth_layers.make_planes(PUBLIC / img, RUN)
                photo["planes"] = [f"run/{p}" for p in info["planes"]]
            s["photo"] = photo
        # breath after the line: 0.35 s for a recorded take; a synthetic line flows straight on (owner 2026-12-18:
        # "continuous like famous YouTubers"): gap to the next line = T (0.3 s) + its ~0.08 s of kept edges
        breath = (0.0 if raw.get("take") and human_voice.is_tts(raw["take"]) else 0.35) if raw.get("narration") else 0
        # a held breath before every reveal line (owner 2026-12-18 "editing should be peak"): a correctly placed pause
        # before key information raised recall (arXiv 2404.19119); ~450 ms pauses helped comprehension (ARELE 2016).
        # It lands with the music drop of Documentary.tsx revealDip, so the reveal's first word comes out of silence.
        nxt = script["scenes"][i + 1] if i + 1 < len(script["scenes"]) else {}
        if raw.get("narration") and nxt.get("reveal") and nxt.get("narration"):
            breath += 0.45
        frames = t_in + math.ceil((dur + breath) * FPS) + T
        if s.get("hold"):
            s["shots"] = []        # _hold_pictures fills it when every other picture is known
            if raw.get("fact"):
                credits.append({"title": raw["fact"]["title"], "author": "", "license": "", "provider": "text",
                                "source_url": raw["fact"]["source"]})
        elif s["type"] == "story":
            pauses = _pauses(PUBLIC / s["voice"]) if raw.get("take") and s.get("voice") else None
            s["shots"] = _story(raw, s.get("words", []), frames, t_in, base, used, credits, pauses)
            if pauses:
                print(f"[align] {s['id']}: pauses {[(round(a, 2), round(b, 2)) for a, b in pauses]} -> cuts at "
                      f"{[round((sh['from'] - t_in) / FPS, 2) for sh in s['shots'][1:]]} s")
        if s["type"] == "document":
            if raw.get("fact"):
                s["document"] = _fact_document(raw["fact"], i, dur, t_in / FPS)
                credits.append({"title": raw["fact"]["title"], "author": "", "license": "", "provider": "text",
                                "source_url": raw["fact"]["source"]})
            else:
                s["document"] = {**s["document"], "src": _asset(s["document"]["src"], base)}
        if s["type"] == "map" and s.get("words") and s.get("map"):
            _sync_pins(s["map"], s["words"])
        if s["type"] == "checklist" and s.get("words"):
            _sync_items(s["checklist"].get("items") or [], s["words"])
        if s["type"] == "split":
            for side in ("left", "right"):
                spec = s["split"][side]
                s["split"][side] = {"label": spec["label"], "src": _asset(_photo_file(spec, base, used, credits), base)}
        # room for the incoming transition, the voice, a breath, and the next scene's transition
        s["durationInFrames"] = frames
        scenes.append(s)
        print(f"[scene] {s['id']} {s['type']}: {s['durationInFrames'] / FPS:.1f}s")
    (RUN / "credits.json").write_text(json.dumps(credits, ensure_ascii=False, indent=1), encoding="utf-8")
    _hold_pictures(scenes)
    # no text on a blank screen (owner 2026-12-19, like ThinkDeep's news cards): document and checklist scenes sit on
    # the nearest story picture (dimmed), not on a grid/desk; chapter cards show their chapter's first picture.
    def _pic(sc: dict) -> str | None:
        return ((sc.get("shots") or [{}])[0].get("photo") or sc.get("photo") or {}).get("src")
    for i, sc in enumerate(scenes):
        if sc.get("type") in ("document", "checklist"):
            near = [scenes[j] for j in (i - 1, i + 1, i - 2, i + 2) if 0 <= j < len(scenes)]
            src = next((_pic(n) for n in near if n.get("type") in ("story", "photo") and _pic(n)), None)
            if src:
                sc["backdrop"] = src
    # chapter cards preview the chapter: its first picture behind the title (Overlays.ChapterCard)
    n_ch = sum(1 for sc in scenes if sc.get("type") == "chapter" and sc.get("chapter"))
    for i, sc in enumerate(scenes):
        if sc.get("type") == "chapter" and sc.get("chapter") and n_ch > 1:
            sc["chapter"]["of"] = n_ch     # the progress bar (James Jani's "sense of progression")
        if sc.get("type") == "chapter" and sc.get("chapter"):
            for nxt in scenes[i + 1:i + 3]:
                src = ((nxt.get("shots") or [{}])[0].get("photo") or nxt.get("photo") or {}).get("src")
                if src:
                    sc["chapter"]["preview"] = src
                    break
    music = script.get("music")
    if music is None:  # the project's generated warm piano bed
        music_src = audio.pick_music()
        shutil.copy(music_src, RUN / "music.wav")
        music = "run/music.wav"
    elif music:
        music = _asset(music, base)
    cues = [{"src": _asset(c["src"], base), "scene": int(c["scene"]), "onset": float(c.get("onset") or 0)}
            for c in (script.get("musicCues") or [])
            if Path(c["src"]).exists()]
    props = {"fps": FPS, "transitionFrames": T, "music": music or None, "musicVolume": script.get("musicVolume", 0.14),
             "musicCues": cues if len(cues) > 1 else [],
             "musicDuck": script.get("musicDuck", 0.45),
             "sfxVolume": script.get("sfxVolume", 0.4), "ambienceVolume": script.get("ambienceVolume", 0.03),
             "captionFont": "Noto Sans Telugu",
             "captions": bool(script.get("captions", settings.CFG.get("captions", {}).get("burn_in", False))),
             # ThinkDeep's base (2026-12-19): the line in English letters at the bottom on some beats, the spoken
             # word highlighted (Overlays.RomanCaptions)
             "romanCaptions": bool(settings.CFG.get("captions", {}).get("roman", True)), "scenes": scenes}
    intro = _intro(scenes, script)
    if intro:
        props["intro"] = intro
    hint = _follow_hint(scenes)
    if hint:
        props["followHint"] = hint
    if not props["music"]:
        props.pop("music")
    out = RUN / "props.json"
    out.write_text(json.dumps(props, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def render(props: Path, name: str) -> Path:
    out = MOTION / "out" / f"{name}.mp4"
    out.parent.mkdir(exist_ok=True)
    npx = shutil.which("npx") or shutil.which("npx.cmd")
    subprocess.run([npx, "remotion", "render", "src/index.ts", "Documentary", str(out), f"--props={props}",
                    "--concurrency=50%", "--crf=22", "--log=warn"], cwd=MOTION, check=True)
    return out


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("script", type=Path)
    ap.add_argument("--props-only", action="store_true")
    a = ap.parse_args()
    p = build(a.script)
    print(f"[props] {p}")
    if not a.props_only:
        print(f"[render] {render(p, a.script.stem.split('.')[0])}")
