"""Engine "motion": storyboard beats -> Remotion 2.5D documentary (motion/), instead of the FFmpeg Ken Burns editor.

    beat (search)            -> photo scene: real archive photo, Depth-Anything parallax planes
    beat (visual_type=ai_*)  -> photo scene from FLUX when the free quota allows, else the archive photo
    beat (scene={...})       -> map / document (or generated fact sheet) / checklist / split scene
    chapter change           -> 1.8 s chapter card
    then: Remotion render (30 fps) -> two-pass loudnorm to -16 LUFS -> voice stem for QA.

    python -m ytauto.motion_engine output/storyboard.json   # build + render only (no QA, no upload)
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np

from . import clip_judge, gpu_pull, audio, clips, footage, human_voice, scenes as ai_scenes, settings, visuals

MOTION = settings.ROOT / "motion"
sys.path.insert(0, str(MOTION))
from pipeline import build as mbuild  # noqa: E402

MOTIONS = {"zoom_in": "push_in", "zoom_out": "pull_out", "pan_left": "pan_left", "pan_right": "pan_right"}
FOOTAGE_USED: set[str] = set()   # one real clip is never shown twice in a video (reset per board in to_script)
CHAPTER_SECONDS = 1.0  # + the two 0.3 s transitions = ~1.2 s on screen



def _more_searches(board: dict[str, Any]) -> list[str]:
    """Every distinct photo search of the board: the last fallback when a shot's own search and the main subject's are
    used up (2026-12-18: the 40% real-photo top-up + an AI-image quota run-out exhausted 'Ramappa temple')."""
    # never the subscribe lines' own (2026-12-30: a used-up Delhi street photo became palm-leaf manuscripts, five times)
    story = [b for b in board["beats"] if not b.get("cta")]
    out = [b.get("search") for b in story] + [sh.get("search") for b in story for sh in b.get("shots") or []]
    return list(dict.fromkeys(q for q in out if q))


PHOTOS_SHOWN: set[str] = set()   # exact photo files already placed in this video (reset per board in to_script)


def _shown_before(sh: dict) -> bool:
    """An exact photo ("File:Name.jpg#20") that this video already shows: the picture search would swap it for a stranger."""
    q = str(sh.get("search") or "").strip().lower()
    if not q.startswith("file:"):
        return False
    seen = q in PHOTOS_SHOWN
    PHOTOS_SHOWN.add(q)
    return seen


def _transition(i: int, scene: dict, prev: dict | None) -> str:
    """Transitions carry meaning: focus = new document, burn = into the archive, fade = reflective, whip = jump."""
    if i == 0:
        return "cut"
    if scene["type"] == "chapter":
        return "fade"
    if scene["type"] == "document":
        return "focus"
    if scene.get("photo", {}).get("era") == "archival" and (prev or {}).get("photo", {}).get("era") != "archival":
        return "burn"
    return "whip" if i % 3 else "fade"


def _ai_image(beat: dict, idx: int, work: Path, errors: list[str]) -> tuple[str, dict] | None:
    """FLUX for an ai_* beat when the free quota allows; None means 'use the archive instead'."""
    data, meta = visuals.image(beat["visual"], beat.get("search", ""), "", set(), idx, errors)
    if meta.get("provider") in ("card", "wikimedia"):
        return None
    out = work / f"flux_{idx:02d}.jpg"
    visuals.grade(data, out)
    return str(out), meta


def enhance_place_kinds() -> set[str]:
    from .enhance import PLACE_KINDS
    return PLACE_KINDS


def _story_shots(board: dict, b: dict, i: int, ai_credits: list[dict], log) -> list[dict] | None:
    """AI shots for one beat. A shot the free quota can't make is replaced by the beat's archive photo
    (once); None when no shot could be made at all, so the beat falls back to a plain photo scene."""
    out, errors, archive_used = [], [], False
    chars = board.get("characters") or {}
    for k, sh in enumerate(b["shots"]):
        spec = {"motion": MOTIONS[sh["motion"]], "era": b.get("era", "modern")}
        seed = 1000 + gpu_pull.seed_beat(b, i) * 10 + k
        if sh.get("footage"):   # a REAL video clip (owner 2026-12-19); none found = the shot's own photo below
            try:
                # a related fallback is never another building (2026-12-20 footage-check: Commons 'too busy' for
                # Konark -> 'india temple' -> a Bodhgaya temple clip on a Konark line); nature/daily life only
                # up to 3 different clips (a tried one is in FOOTAGE_USED): Kailasa 2026-12-24 gave up after one each
                # and had no real clip at all
                for n in range(3):
                    real = footage.fetch(sh["footage"], sh.get("footage_pick") if n == 0 else None, FOOTAGE_USED,
                                         hint=f"{b.get('visual', '')} {sh.get('search', '')}",
                                         exclude=enhance_place_kinds())
                    if not real or footage.fits(real["file"], str(board.get("topic", "")), b.get("narration", ""),
                                                str((b["shots"][0].get("still") or {}).get("subject", "")),
                                                bool(real.get("related") or sh.get("footage_related")), str(sh["footage"])):
                        break
                    real = None
            except Exception as exc:  # noqa: BLE001 - footage must never break a render
                real, errors = None, errors + [f"footage: {type(exc).__name__} {str(exc)[:80]}"]
            if real:
                spec.update({"image": gpu_pull.first_frame(real["file"]), "video": real["file"],
                             "video_seconds": real["seconds"], "real_video": True})
                ai_credits.append({"provider": real["provider"], "ai": False, "file": real["title"],
                                   "license": real["license"], "author": real["author"], "source": real["page"]})
                if sh.get("inset"):
                    spec["inset"] = {k2: v for k2, v in sh["inset"].items() if v}
                out.append(spec)
                continue
            errors.append(f"no footage for {sh['footage']!r}: photo instead")
        mine = gpu_pull.pulled(sh, seed) if sh.get("video") and sh.get("video_prompt") else None
        if mine:  # made by the college GPU from the detailed prompt (pull mode): no still needed
            norm = str(Path(mine).with_name(Path(mine).stem + ".norm.mp4"))
            try:
                secs = clips._normalize(mine, Path(norm))   # 1920x1080, 30 fps, like every other clip
            except Exception as exc:  # noqa: BLE001 - a broken upload: make the still instead
                secs, errors = 0.0, errors + [f"pulled clip unreadable: {exc}"]
            if secs < 1.5:          # broken/blank/too short (shared lab PC): don't trust it
                mine = None
        if mine:
            spec.update({"image": gpu_pull.first_frame(norm), "video": norm, "video_seconds": secs, "ai": True})
            ai_credits.append({"provider": "GPU clip worker (Wan)", "ai": True, "file": Path(norm).name,
                               "license": "AI-generated", "author": "", "source": ""})
            if sh.get("clip_from") == "photo":   # an animated archive photo: its author is still credited
                try:
                    c = (gpu_pull.archive_photo(sh["search"], sh.get("pick")) or (None, None))[1]
                except Exception:  # noqa: BLE001
                    c = None
                if c:
                    ai_credits.append({"provider": c["provider"], "ai": False, "file": c["title"],
                                       "license": c["license"], "author": c["author"], "source": c["source_url"]})
            clips.stats["made"] += 1
            got = None
        else:
            if sh.get("search") and _shown_before(sh) and (out or k + 1 < len(b["shots"])):
                errors.append(f"{sh['search'][:60]!r} was already shown: the line keeps its other picture")
                continue
            got = None if sh.get("search") else ai_scenes.shot(sh["prompt"], chars, seed=seed, errors=errors)
        if mine:
            pass
        elif sh.get("search"):  # a real archive photo, chosen on the contact sheet
            spec.update({"search": sh["search"], "fallback_search": b.get("search") or board["topic"],
                         "fallback_more": _more_searches(board)})
            if sh.get("pick"):
                spec["pick"] = sh["pick"]
            if sh.get("sources"):   # ytauto.enhance picks from a Wikimedia-only candidate list
                spec["sources"] = sh["sources"]
        elif got:
            spec["image"] = got["file"]
            spec["ai"] = True        # a small "REPRESENTATIONAL" tag, like ThinkDeep (owner 2026-12-19 "their base")
            ai_credits.append({"provider": got["provider"], "ai": True, "file": Path(got["file"]).name,
                               "license": "AI-generated", "author": "", "source": ""})
            if sh.get("video"):  # hero clip: animate this exact image (same faces/places as the stills)
                has_hero = any(s2.get("hero") for b2 in board["beats"] for s2 in (b2.get("shots") or []))
                vp = (sh.get("video_prompt") or "").strip()
                clip = clips.animate(got["file"], ai_scenes.expand(vp or sh["prompt"], chars)[0], seed=1000 + gpu_pull.seed_beat(b, i) * 10 + k,
                                     errors=errors, priority=bool(sh.get("hero")) or not has_hero,
                                     negative=sh.get("negative") or "", detailed=bool(vp))
                if clip:
                    spec["video"], spec["video_seconds"] = clip["file"], clip["seconds"]
        elif b.get("search") and not archive_used:
            archive_used = True
            spec.update({"search": b["search"], "fallback_search": board["beats"][0].get("search") or board["topic"],
                         "fallback_more": _more_searches(board)})
            if b.get("pick"):
                spec["pick"] = b["pick"]
        else:
            continue
        for f in ("label", "quote", "label_te"):
            if sh.get(f) and not spec.get("search") and sh.get("clip_from") != "photo":  # owner 2026-11-30: no caption text on real photos
                spec[f] = sh[f]
        if sh.get("cue"):
            spec["cue"] = sh["cue"]   # the word this shot shows: build._cue_frame cuts on it (B-Script, CHI 2019)
        if sh.get("inset"):
            spec["inset"] = {k2: v for k2, v in sh["inset"].items() if v}
        out.append(spec)
    if errors:
        log.event("scenes", f"beat {i}: " + "; ".join(sorted(set(errors)))[:300])
    return out or None


def to_script(board: dict[str, Any], work: Path, log) -> tuple[dict, list[dict]]:
    """Beats -> the motion script (motion/pipeline/build.py input). Returns (script, ai_credits)."""
    # pull mode (owner 2026-11-30): make every ordinary AI still first while the college GPU works on the clips,
    # then wait for its clips (they replace the stills of the clip shots).
    if gpu_pull.jobs_for(board):
        chars = board.get("characters") or {}
        refused: list[str] = []
        for i, b in enumerate(board["beats"]):
            for k, sh in enumerate(b.get("shots") or []):
                if not sh.get("search") and not (sh.get("video") and sh.get("video_prompt")):
                    ai_scenes.shot(sh["prompt"], chars, seed=1000 + gpu_pull.seed_beat(b, i) * 10 + k, errors=refused)
        if refused:      # 2026-12-25: 126 pictures failed and the log did not say why
            log.event("scenes", "pictures refused: " + "; ".join(dict.fromkeys(refused))[:900])
        bid = board.get("board_id") or "board"
        gpu_pull.publish(board, bid, log)        # again, in case the early post failed
        got = gpu_pull.wait(board, bid, log)
        got -= clip_judge.drop_broken(gpu_pull._got, gpu_pull.jobs_for(board), board, log)
        log.event("clips", f"college GPU delivered {got}/{len(gpu_pull.jobs_for(board))} clips")
    FOOTAGE_USED.clear()
    PHOTOS_SHOWN.clear()
    scenes: list[dict] = []
    ai_credits: list[dict] = []
    last_ch = 0
    for i, b in enumerate(board["beats"]):
        long_video = len(board["beats"]) >= 12  # chapter cards are dead air in a short/sample video
        if long_video and b["chapter"] != last_ch and b["chapter"] > 0:
            scenes.append({"type": "chapter", "background": "grid", "seconds": CHAPTER_SECONDS,
                           "chapter": {"number": b["chapter"], "title": board["chapters"][b["chapter"]]}})
        last_ch = b["chapter"]
        base = {"narration": b["narration"], "reveal": b["reveal"], "roman": b.get("narration_roman") or ""}
        if b.get("badge") or b.get("callout"):
            base["badge"] = (b.get("badge") or b["callout"])[:32]
        story = _story_shots(board, b, i, ai_credits, log) if b.get("shots") and not b.get("scene") else None
        if story:
            scene = {"type": "story", **base, "shots": story}
        elif b.get("scene"):
            spec = dict(b["scene"])
            kind = spec.pop("type")
            scene = {"type": kind, **base, "background": spec.pop("background", "grid")}
            if kind == "document":   # owner 2027-01-01: no proof card, no marker sound; build._hold_pictures gives the line a picture
                scene = {"type": "story", **base, "shots": [], "hold": True}
                if "fact" in spec:
                    scene["fact"] = spec.pop("fact")     # its source is still credited in the description
                spec.pop("document", None)
            if kind in spec:
                scene[kind] = spec.pop(kind)
        else:
            photo = {"motion": MOTIONS[b["motion"]], "era": b.get("era", "modern"), "frame": "full"}
            scene = {"type": "photo", **base, "photo": photo}
            got = _ai_image(b, i, work, []) if b["visual_type"] in ("ai_image", "ai_video") else None
            if got:
                scene["image"] = got[0]
                ai_credits.append(got[1])
            else:
                scene["search"] = b.get("search") or " ".join(b["visual"].split()[:5])
                scene["fallback_search"] = board["beats"][0].get("search") or board["topic"]
                scene["fallback_more"] = _more_searches(board)
                if b.get("pick"):
                    scene["pick"] = b["pick"]
        scene["beat"] = i  # lets ytauto.shorts find each beat in the final video
        take = human_voice.take_for(board, i)
        if take:
            scene["take"] = str(take)
        scene["transitionIn"] = "cut" if scene.get("hold") else _transition(len(scenes), scene, scenes[-1] if scenes else None)
        scenes.append(scene)
    st = human_voice.status(board)
    if settings.CFG["audio"].get("require_human_voice") and st.count("ok") < len(st):
        raise RuntimeError(f"require_human_voice: {st.count('missing')} beats missing, {st.count('stale')} stale; "
                           "record them with: python -m ytauto.recorder")
    log.event("voice", f"narrator takes for {st.count('ok')}/{len(st)} beats"
                       + (f", edge-tts for the other {len(st) - st.count('ok')}" if st.count("ok") < len(st) else ""))
    log.event("motion", f"{len(scenes)} scenes: " + ", ".join(
        f"{k}={sum(s['type'] == k for s in scenes)}" for k in ("story", "photo", "map", "document", "checklist", "split", "chapter"))
        + f"; AI shots {ai_scenes.stats}; hero clips {clips.stats}")
    _arc(scenes)
    _cuts(scenes)
    _ambience(scenes, board)
    _thumb_echo(scenes, board, log)
    _space_labels(scenes, log)
    mood = audio.music_mood(board)
    track, vol, duck = audio.MOODS.get(mood, (mood, 0.14, 0.45))
    music = audio.ensure_assets().get(track) or audio.pick_music()
    from . import music as library
    trio = library.for_video(board, log)      # owner 2026-12-24: other music in every video
    if trio:
        mood, music, vol, duck = "library", trio["base"], library.VOLUME, library.DUCK
    log.event("music", f"{mood} ({Path(music).name}), volume {vol}, duck {duck}")
    cues = _music_acts(scenes, Path(music), *((trio["mystery"], trio["tension"]) if trio else ()))
    if len(cues) > 1:
        log.event("music", "acts: " + " -> ".join(f"{Path(c['src']).stem}@scene{c['scene']}" for c in cues))
    return {"title": board["title"], "scenes": scenes, "music": str(music), "musicVolume": vol, "musicDuck": duck,
            "musicCues": cues}, ai_credits


def _thumb_echo(scenes: list[dict], board: dict, log=None) -> None:
    """The click's promise on screen at once (owner 2026-12-19 "new techniques"): the thumbnail's big payoff words
    (e.g. 'ఇటుక?!') become the keyword label of the opening shot, unless the writer already put one there. A viewer who
    sees no sign of the thumbnail in the first seconds leaves."""
    from .editor import split_thumb_text
    payoff = split_thumb_text(board.get("thumbnail_text") or "")[1].strip()
    first = next((s for s in scenes if s["type"] == "story" and s["shots"]), None)
    if not payoff or not first or scenes.index(first) > 1 or len(payoff) > 24:
        return
    shot = first["shots"][0]
    if shot.get("label") or shot.get("quote") or shot.get("search"):   # never a caption on a real photo (rule 5)
        return
    shot["label"] = payoff
    if log:
        log.event("motion", f"opening shot echoes the thumbnail: label {payoff!r}")


def _music_acts(scenes: list[dict], base: Path, mystery: Path | None = None, tension: Path | None = None) -> list[dict]:
    """Music that follows the story (owner 2026-12-19 "new techniques"; Bente et al. 2022: tense music drives
    suspense; Cutting 2016 act structure): setup = the topic's own bed, investigation = mystery piano, climax = dark
    tension, resolution = back to the opening bed. Switches only on a chapter card (the 2.5 s crossfade hides under
    it), nearest to 33 %, peak-15 % and peak+6 % of the narration; a switch with no chapter card near is skipped."""
    total = sum(len(s.get("narration") or "") for s in scenes) or 1
    pos, done = [], 0
    for s in scenes:
        pos.append(done / total)
        done += len(s.get("narration") or "")
    peak = max([p for p, s in zip(pos, scenes) if s.get("reveal") and 0.6 <= p <= 0.92] or [0.8])
    chapters = [i for i, s in enumerate(scenes) if s["type"] == "chapter"]
    mystery = mystery or settings.MUSIC / ("warm_mystery_piano.wav" if base.stem != "warm_mystery_piano" else "pleasant_storytelling.wav")
    tension = tension or settings.MUSIC / "dark_tension.wav"
    plan = [(0.33, mystery), (peak - 0.15, tension), (peak + 0.06, base)]
    cues, last = [{"src": str(base), "scene": 0}], 0
    for target, track in plan:
        near = [i for i in chapters if i > last and abs(pos[i] - target) <= 0.12]
        if not near or not track.exists():
            continue
        i = min(near, key=lambda c: abs(pos[c] - target))
        if Path(cues[-1]["src"]) != track:
            cues.append({"src": str(track), "scene": i, "onset": _first_hit(track)})
        last = i
    if Path(cues[-1]["src"]) == tension:               # never end the video in tension: home at the last chapter card
        late = [i for i in chapters if i > cues[-1]["scene"] and pos[i] >= 0.85]
        if late:
            cues.append({"src": str(base), "scene": late[-1], "onset": _first_hit(base)})
    return cues


def _first_hit(track: Path, lo: float = 1.6, hi: float = 12.0) -> float:
    """Seconds into `track` of its first strong onset after `lo` (spectral flux > mean + 2.5 sd). build.py trims the
    act's track so this hit lands as the chapter title appears: "cut to the beat on hard cuts" (AIR long-form
    study); picture events locked to musical beats read as intended (Davis & Agrawala 2018, "Visual Rhythm and
    Beat", SIGGRAPH). 0 = no clear hit: the track just crossfades in as before."""
    try:
        import numpy as np
        sig = audio._read(track)
        sr = audio.SR
        sig = sig[: int(sr * hi)]
        hop, win = 512, 2048
        frames = [sig[k:k + win] * np.hanning(win) for k in range(0, len(sig) - win, hop)]
        mag = np.abs(np.fft.rfft(np.array(frames), axis=1))
        flux = np.maximum(0, np.diff(mag, axis=0)).sum(axis=1)
        t = (np.arange(len(flux)) + 1) * hop / sr
        ok = t >= lo
        thr = flux[ok].mean() + 2.5 * flux[ok].std()
        hits = np.nonzero(ok & (flux > thr))[0]
        return round(float(t[hits[0]]), 3) if len(hits) else 0.0
    except Exception:  # noqa: BLE001 - alignment is a bonus
        return 0.0



AMBIENCE_KEYS = [   # priority order: the first bed whose words appear in the shot's English description wins
    ("rain", ("rain", "raining", "rainy", "monsoon", "downpour", "drizzle", "thunderstorm", "rainfall")),
    ("fire", ("fire", "flame", "torch", "burning", "blaze", "bonfire", "furnace", "pyre")),
    ("water", ("river", "lake", "water", "waterfall", "sea ", "ocean", "flood", "stream", "pond", "waves", "tank",
               "boat", "shore", "coast")),
    ("night", ("night", "midnight", "moonlit", "moonlight", "starry", "stars")),
    ("wind", ("mountain", "himalaya", "cliff", "desert", "snow", "peak", "wind", "dust storm", "plateau", "valley",
              "glacier", "sand dunes", "ridge", "storm", "stormy", "gale")),
    ("temple", ("temple", "sanctum", "shrine", "mandapa", "gopuram", "garbhagriha", "deity", "priest", "puja",
                "pillared hall", "vimana")),
]


def _ambience(scenes: list[dict], board: dict) -> None:
    """Place sound under the picture (owner 2026-12-19 "find new techniques"): each story/photo scene gets an
    ambience bed (motion/pipeline/sfx_bank.py AMBIENCE) from its shots' English description; audio-visual congruence
    raises presence. Smoothed so it never flickers: a 1-scene gap inside a bed is filled, a 1-scene bed is dropped.
    Graphic scenes (maps, documents, chapter cards) stay dry."""
    beats = board.get("beats") or []

    def pick(sc: dict) -> str | None:
        if sc["type"] not in ("story", "photo") or sc.get("beat") is None or sc["beat"] >= len(beats):
            return None
        b = beats[sc["beat"]]
        txt = " ".join(" ".join(str(v) for k, v in (sh.get("still") or {}).items() if k != "avoid") + " " +
                       str(sh.get("prompt") or "")[:400] + " " + str(sh.get("search") or "")
                       for sh in (b.get("shots") or [b])).lower()
        txt = re.sub(r"\b(no|without|not)\s+\w+", " ", txt)        # "no rain", "without fire"
        have = set(re.findall(r"[a-z]+(?: [a-z]+)?", txt)) | set(re.findall(r"[a-z]+", txt))
        for name, words in AMBIENCE_KEYS:
            if any(w.strip() in have or (" " in w.strip() and w.strip() in txt) for w in words):   # whole words only
                return name                                                                   # ("grain" != rain)
        return None
    amb = [pick(sc) for sc in scenes]
    for i in range(1, len(amb) - 1):                      # A x A -> A A A (x = a graphic or unmatched scene)
        if amb[i - 1] and amb[i - 1] == amb[i + 1] and amb[i] != amb[i - 1]:
            amb[i] = amb[i - 1]
    for i in range(len(amb)):                             # a lone 1-scene bed is noise, not a place
        if amb[i] and (i == 0 or amb[i - 1] != amb[i]) and (i + 1 >= len(amb) or amb[i + 1] != amb[i]):
            amb[i] = None
    for sc, a in zip(scenes, amb):
        if a:
            sc["ambience"] = a


def _lerp(pts: list[tuple[float, float]], x: float) -> float:
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return pts[-1][1]


WHIP_GAP = 4   # scenes between two whips


def _space_labels(scenes: list[dict], log) -> None:
    """Keyword labels stay rare enough to signal (Mayer's signaling principle loses its effect when everything is
    cued; critic T9 Ramappa: 26% of beats, 5 back-to-back). A story beat right after a labelled story beat loses its
    labels, unless it is a reveal or a chapter's first beat. Quotes are kept (sourced text, written on purpose)."""
    dropped, prev = 0, False
    for sc in scenes:
        if sc.get("type") == "chapter":
            prev = False
            continue
        if sc.get("type") != "story":
            prev = False
            continue
        has = any(sh.get("label") for sh in sc.get("shots") or [])
        if has and prev and not sc.get("reveal"):
            for sh in sc["shots"]:
                if sh.pop("label", None):
                    sh.pop("label_te", None)
                    dropped += 1
            has = False
        prev = has
    if dropped:
        log.event("motion", f"labels: dropped {dropped} on back-to-back beats (critic T9)")


def _cuts(scenes: list[dict]) -> None:
    """Hard cuts between beats by default (2026-12-20). Before: 2 of 3 beat changes were whip pans and the rest
    fades, ~100 animated transitions a video, the "template" look editors warn about. Modern films are nearly all
    hard cuts and keep dissolves/fades for time jumps (Cutting, DeLong & Brunick 2011, Psychology of Aesthetics,
    Creativity, and the Arts 5(2)); a plain cut on continuing sound goes unnoticed (Smith & Henderson 2008).
    Kept: chapter fade, document focus pull, archive burn; a whip only where energy is high (hook, climax), WHIP_GAP
    apart; a fade into the last 2 scenes (the closing thought). MOTION_TRANSITIONS=classic restores the old mix."""
    import os
    if os.getenv("MOTION_TRANSITIONS", "cuts") == "classic":
        return
    last_whip = -WHIP_GAP
    for i, s in enumerate(scenes):
        if i == 0 or s.get("transitionIn") not in ("whip", "fade") or s["type"] == "chapter":
            continue
        if i >= len(scenes) - 2:
            s["transitionIn"] = "fade"
        elif s.get("energy", 1) >= 1.15 and i - last_whip >= WHIP_GAP:
            s["transitionIn"] = "whip"
            last_whip = i
        else:
            s["transitionIn"] = "cut"


def _arc(scenes: list[dict]) -> None:
    """Act-level pace and light (owner 2026-12-18 "editing should be peak"; research: Cutting 2016, 'The evolution of
    pace in popular movies', Cognitive Research 1:30, 180 films: motion falls through the setup and rises at the climax,
    the image darkens across the development and brightens across the climax; Cutting et al. 2010, Psychological
    Science: neighbouring shots are correlated (1/f), so the curve is smooth, never random per shot).
    Writes scene["energy"] (camera-move strength, motion/src/components/arc.ts) and scene["tone"] (brightness).
    Position = share of the narration spoken so far; the climax peak sits on the last reveal at 60-92 %."""
    total = sum(len(s.get("narration") or "") for s in scenes) or 1
    pos, done = [], 0
    for s in scenes:
        pos.append((done + len(s.get("narration") or "") / 2) / total)
        done += len(s.get("narration") or "")
    peak = max([p for p, s in zip(pos, scenes) if s.get("reveal") and 0.6 <= p <= 0.92] or [0.8])
    energy = [(0, 1.3), (0.06, 1.25), (0.13, 1.0), (0.3, 0.88), (peak - 0.18, 0.95), (peak, 1.3),
              (min(0.95, peak + 0.07), 1.0), (1.0, 0.85)]
    tone = [(0, 1.0), (0.25, 1.0), (0.5, 0.94), (peak - 0.12, 0.94), (peak, 1.05), (1.0, 1.0)]
    for p, s in zip(pos, scenes):
        e = _lerp(energy, p) + (0.1 if s.get("reveal") else 0)
        s["energy"] = round(min(1.4, max(0.8, e)), 3)
        s["tone"] = round(min(1.06, max(0.92, _lerp(tone, p))), 3)

def _scene_starts(props: dict) -> list[int]:
    """ABSOLUTE start frame of every scene in the rendered file: timeline.ts sceneStarts() (relative to scene 0)
    plus the intro (glimpse + channel sting, owner 2026-12-20), which Documentary plays before scene 0. Chapters,
    Shorts cuts, QA frames and the voice stem all come from here, so they all shift with the intro."""
    intro = int((props.get("intro") or {}).get("frames") or 0)
    at = int((props.get("intro") or {}).get("at") or 0)      # 2026-12-23: the hook plays first, then the logo
    starts, clock, T = [], 0, props["transitionFrames"]
    for i, s in enumerate(props["scenes"]):
        clock -= 0 if i == 0 or s.get("transitionIn") == "cut" else T
        m = max(0, clock)
        starts.append(m + (intro if m >= at else 0))
        clock += s["durationInFrames"]
    return starts


def voice_stem(props: dict, out: Path) -> list[tuple[float, float]]:
    """Every scene's narration placed where Remotion plays it -> one mono WAV (QA needs the voice on its own).
    Returns the speech intervals in seconds."""
    fps, T = props["fps"], props["transitionFrames"]
    starts = _scene_starts(props)
    total = starts[-1] + props["scenes"][-1]["durationInFrames"]
    mix = np.zeros(int(total / fps * audio.SR) + audio.SR, np.float32)
    spans = []
    for i, s in enumerate(props["scenes"]):
        if not s.get("voice"):
            continue
        sig = audio._read(MOTION / "public" / s["voice"])
        at = int((starts[i] + (0 if i == 0 or s.get("transitionIn") == "cut" else T)) / fps * audio.SR)
        mix[at:at + len(sig)] += sig[: len(mix) - at]
        if s.get("words"):
            spans.append((starts[i] / fps + s["words"][0]["t"], starts[i] / fps + s["words"][-1]["e"]))
    audio._write_wav(out, mix)
    return spans


def _loudnorm(src: Path, dst: Path) -> None:
    """Two-pass EBU R128 to -14 LUFS (YouTube's reference; the references master at -13..-14) / -1.5 dBTP on the final mix; video stream copied untouched."""
    ff = settings.binary("ffmpeg")
    target = "I=-14:TP=-1.5:LRA=11"

    def measure(pre: str) -> dict:
        err = subprocess.run([ff, "-hide_banner", "-i", str(src), "-vn", "-af", f"{pre}loudnorm={target}:print_format=json",
                              "-f", "null", "-"], capture_output=True, text=True).stderr
        return json.loads(err[err.rindex("{"):err.rindex("}") + 1])

    # loudnorm only stays linear (one fixed gain) when the peaks fit under -1.5 dBTP after the gain; otherwise it
    # silently switches to dynamic mode and pumps the whole mix. Catch stray peaks with a limiter first.
    pre, m = "", measure("")
    gain = -14 - float(m["input_i"])
    if float(m["input_tp"]) + gain > -2.0:
        limit = 10 ** ((-2.5 - gain) / 20)
        pre = f"alimiter=limit={max(limit, 0.0625):.4f}:level=disabled:latency=true,"
        m = measure(pre)
    second = (f"{pre}loudnorm={target}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(src), "-c:v", "copy", "-af", second, "-ar", "48000",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(dst)], check=True)


def render(board: dict[str, Any], work: Path, out_video: Path, log) -> dict[str, Any]:
    script, ai_credits = to_script(board, work, log)
    script_path = work / "motion.script.json"
    script_path.write_text(json.dumps(script, ensure_ascii=False, indent=1), encoding="utf-8")
    props_path = mbuild.build(script_path)
    props = json.loads(props_path.read_text(encoding="utf-8"))
    credits = json.loads((mbuild.RUN / "credits.json").read_text(encoding="utf-8"))
    raw = mbuild.render(props_path, "_motion_raw")
    _loudnorm(raw, out_video)
    spans = voice_stem(props, settings.OUTPUT / "voice.wav")
    # beat start/end from the real scene timings (chapters in the description, QA speech windows);
    # a chapter's first beat starts at its chapter card
    starts, fps, k, pending = _scene_starts(props), props["fps"], 0, None
    for s, t0 in zip(props["scenes"], starts):
        if s["type"] == "chapter":
            pending = t0 / fps
            continue
        b = board["beats"][k]
        b["start"] = pending if pending is not None else t0 / fps
        b["end"] = (t0 + s["durationInFrames"]) / fps
        pending, k = None, k + 1
    shutil.copy(props_path, settings.OUTPUT / "motion.props.json")
    log.event("render", f"motion engine: {len(props['scenes'])} scenes, {out_video.stat().st_size / 1e6:.1f} MB, "
                        f"{len(credits)} archive credits, {len(ai_credits)} AI images")
    return {"props": props, "speech": spans, "credits": credits, "ai_credits": ai_credits}


def credits_for_publish(info: dict) -> list[dict]:
    """Shape the archive credits like visuals.fetch_all() credits so publish.description() can list them."""
    out = [{"provider": c["provider"], "ai": False, "file": c["title"], "license": c["license"], "author": c["author"],
            "source": c["source_url"]} for c in info["credits"] if c["provider"] != "text"]
    intro = []
    if ((info.get("props") or {}).get("intro") or {}).get("glimpse"):    # the channel intro's pictures (motion/public/brand/intro)
        cj = MOTION / "public/brand/intro/credits.json"
        if cj.exists():
            intro = [{k: c[k] for k in ("provider", "file", "author", "license", "source")} | {"ai": False}
                     for c in json.loads(cj.read_text(encoding="utf-8"))]
    return out + [{**c, "ai": c.get("ai", True)} for c in info["ai_credits"]] + intro


def thumbnail_base(info: dict, work: Path) -> Path:
    """The first (hook) photo scene's full-resolution image."""
    for s in info["props"]["scenes"]:
        if s["type"] == "photo":
            return MOTION / "public" / s["photo"]["src"]
        if s["type"] == "story":
            return MOTION / "public" / s["shots"][0]["photo"]["src"]
    raise LookupError("no photo scene for the thumbnail")


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    from . import runlog, writer
    board = writer.load(Path(sys.argv[1]), None, check_history=False)
    work = settings.WORK / "motion_cli"
    work.mkdir(parents=True, exist_ok=True)
    info = render(board, work, settings.OUTPUT / "final_video.mp4", runlog.RunLog())
    print(json.dumps({"scenes": len(info["props"]["scenes"]), "credits": len(info["credits"])}))
