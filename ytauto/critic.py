"""The critic: scores every render against EXPECTED_OUTPUT.md and tells the builder what to fix next.

Owner 2026-12-16: one agent builds, another one names the gaps between the expected output and the real output and
the next steps. This module never edits anything. It writes:
    logs/critic/<board>-<stamp>.json   full report (metrics, score, ranked gaps)
    logs/critic/latest.json            the same, for the improver routine (CLAUDE.md "Improver mode")
    logs/critic/history.jsonl          one line per render: score + per-target pass, so changes can be judged

    python -m ytauto.critic render            # after a render (render.yml runs it, even when QA failed)
    python -m ytauto.critic channel           # weekly, after `analytics report`: CTR / retention / subs / likes gaps
Inputs: output/final_video.mp4, output/motion.props.json, output/storyboard.built.json, output/qa/report.json,
output/thumbnail.jpg, data/analytics.json. Vision review uses Gemini (GEMINI_API_KEY, free tier) if set.
"""

from __future__ import annotations

import base64
import json
import os
import re
import statistics
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from . import settings

OUT = settings.ROOT / "logs" / "critic"
O = settings.OUTPUT
WEIGHTS = {"T1": 20, "T2": 6, "T3": 10, "T4": 8, "T5": 10, "T6": 10, "T7": 4, "T8": 5, "T9": 3, "T10": 4,
           "T11": 15, "T12": 5}
CHANNEL = {"C1": ("home_ctr", 5.0, "thumbnail CTR % on the home page"), "C2": ("ret30", 0.65, "share still watching at 0:30"),
           "C3": ("averageViewPercentage", 40.0, "average % viewed"), "C4": ("subs_per_1k", 3.0, "subs per 1k views"),
           "C5": ("likes_per_1k", 40.0, "likes per 1k views")}


def _gap(tid: str, sev: str, what: str, evidence: Any, fix: str, where: str = "") -> dict:
    return {"target": tid, "severity": sev, "gap": what, "evidence": evidence, "next_step": fix, "where": where}


def _load(p: Path, default=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return default


# ---------------------------------------------------------------- render: measured targets T1-T10
def _timeline(props: dict) -> list[dict]:
    """Every scene with start/end seconds and its shots' lengths (scene time split evenly, like build.py)."""
    fps, T = props.get("fps", 30), props.get("transitionFrames", 0)
    out, clock = [], 0
    for i, s in enumerate(props["scenes"]):
        if i:
            clock -= T
        d = s["durationInFrames"] / fps
        shots = s.get("shots") or []
        cuts = [sh.get("from", 0) for sh in shots] + [s["durationInFrames"] - T]   # exact cut frames (build.py)
        lens = [max(b - a, 1) / fps for a, b in zip(cuts, cuts[1:])] if shots else [d]
        out.append({"i": i, "type": s["type"], "beat": s.get("beat"), "start": clock / fps, "dur": d,
                    "lens": lens, "shot_len": max(lens), "shots": shots, "s": s})
        clock += s["durationInFrames"]
    return out


def _vid(sh: dict) -> bool:
    """An AI clip (T6). Real footage (photo.realVideo, 2026-12-20) is counted by T13 instead; a punch-in half of a
    split clip is the same clip."""
    ph = sh.get("photo") or {}
    return bool((ph.get("video") or sh.get("video")) and not ph.get("realVideo") and not sh.get("punch"))


def _real_vid(sh: dict) -> bool:
    return bool((sh.get("photo") or {}).get("realVideo") and not sh.get("punch"))


def measure(props: dict, board: dict, qa: dict) -> tuple[dict, list[dict]]:
    m: dict[str, Any] = {}
    gaps: list[dict] = []
    tl = _timeline(props)
    content = [t for t in tl if t["type"] != "chapter"]
    total = qa.get("duration") or (tl[-1]["start"] + tl[-1]["dur"] if tl else 0)

    # T1 QA
    failed = [k for k, v in (qa.get("checks") or {}).items() if not v.get("pass")]
    m["T1"] = {"pass": bool(qa) and not failed, "failed": failed}
    for k in failed:
        gaps.append(_gap("T1", "critical", f"QA check {k} failed", qa["checks"][k],
                         "fix the cause in the audio/visual code, not the threshold", "ytauto/qa.py + the step it checks"))

    # T2 length
    m["T2"] = {"pass": 600 <= total <= 810, "seconds": round(total)}
    if not m["T2"]["pass"]:
        gaps.append(_gap("T2", "high", f"length {total / 60:.1f} min outside 10:00-13:30", round(total),
                         "adjust word count / beats in the writer rules (CLAUDE.md), or pause caps in build",
                         "ytauto/writer.py, CLAUDE.md"))

    # T3 cut rate (story shots + every non-story scene as one 'shot')
    lens = [x for t in content for x in t["lens"]]
    med = statistics.median(lens) if lens else 0
    long_ = [round(x, 1) for x in lens if x > 5.5]
    share = len(long_) / len(lens) if lens else 1
    m["T3"] = {"pass": 2.5 <= med <= 4.0 and share < 0.10, "median_shot_s": round(med, 2), "long_share": round(share, 3)}
    if not m["T3"]["pass"]:
        worst = sorted(((round(t["shot_len"], 1), t["beat"]) for t in content), reverse=True)[:5]
        gaps.append(_gap("T3", "high", f"median shot {med:.1f} s, {share:.0%} of shots over 5.5 s",
                         {"longest(shot_s, beat)": worst},
                         "split long beats into 2-3 shots (writer rule + motion_engine), shorten graphic scenes",
                         "CLAUDE.md shots rule, ytauto/writer.py, ytauto/motion_engine.py"))

    # T4 static stretches: one shot with no clip, longer than 9 s
    static = [(t["beat"], round(t["shot_len"], 1)) for t in content
              if t["shot_len"] > 9 and not any(_vid(sh) for sh in t["shots"])
              and t["type"] not in ("map", "checklist", "document")]
    m["T4"] = {"pass": not static, "static": static[:10]}
    if static:
        gaps.append(_gap("T4", "high", f"{len(static)} static stretches over 9 s", static[:10],
                         "add a second shot / inset / clip on those beats; teach the writer to never leave a beat on one still",
                         "ytauto/writer.py validation"))

    # T5 hook
    first = content[0] if content else None
    b0_clip = bool(first and any(_vid(sh) for sh in first["shots"]))
    proof = next((round(t["start"], 1) for t in content
                  if any(sh.get("inset") or not (sh.get("ai") or sh.get("punch") or _vid(sh)) for sh in t["shots"])), None)   # a real photo
    ch1 = next((round(t["start"], 1) for t in tl if t["type"] == "chapter"), None)
    m["T5"] = {"pass": b0_clip and proof is not None and proof <= 25 and (ch1 is None or ch1 >= 20),
               "beat0_clip": b0_clip, "proof_at_s": proof, "first_chapter_s": ch1}
    if not m["T5"]["pass"]:
        gaps.append(_gap("T5", "critical", "opening misses Promise+Proof+Path",
                         m["T5"], "beat 0 must be a hero clip that rendered (priority in kaggle clip worker); "
                         "a real photo (alone or as inset) before 0:25", "gpu_pull/kaggle_clips priority, CLAUDE.md opening rule"))

    # T6 clips rendered
    vids = sum(1 for t in content for sh in t["shots"] if _vid(sh))
    wanted = sum(1 for b in board.get("beats", []) for sh in (b.get("shots") or []) if "clip" in sh or sh.get("video"))
    m["T6"] = {"pass": vids >= min(5, wanted),   # owner 2026-12-18 evening: 5-10 clips per video (was 18)
                "rendered": vids, "planned": wanted}
    if not m["T6"]["pass"]:
        gaps.append(_gap("T6", "high", f"only {vids}/{wanted} planned clips rendered (target 5-10)", m["T6"],
                         "start the clip worker earlier (queue scripts days ahead), check Kaggle quota, "
                         "lower steps/frames to fit 30 GPU h/week", "ytauto/kaggle_clips.py, gpu_worker/kaggle_kernel.py"))

    # T13 real video footage (owner 2026-12-20 "include real or related videos"); measured, not in the score (WEIGHTS)
    # so history.jsonl scores stay comparable
    real = sum(1 for t in content for sh in t["shots"] if _real_vid(sh))
    want = int(os.getenv("FOOTAGE_MIN") or 10)
    m["T13"] = {"pass": real >= want, "real_videos": real, "target": want}
    if not m["T13"]["pass"]:
        gaps.append(_gap("T13", "medium", f"only {real} real video clips (target {want}+)", m["T13"],
                         "writer: 6-12 footage shots; check footage-check workflow / Commons + Pixabay",
                         "ytauto/enhance.py footage_shots, ytauto/footage.py"))

    # T7 real photo share
    shots = [sh for b in board.get("beats", []) for sh in (b.get("shots") or [])]
    # the VALUE, not the key: writer.load gives every shot "clip": None, so '"clip" in sh' hid every photo the writer
    # chose (matsya6000 2026-12-26: 63 of 118 shots, reported as 0%). Same rule as enhance.py.
    real = sum(1 for sh in shots if sh.get("search") and not (sh.get("clip") or sh.get("video")))
    rs = real / len(shots) if shots else 0
    m["T7"] = {"pass": 0.30 <= rs <= 0.55,   # owner 2026-12-18 "more real photos" (was 15-35%)
                 "real_share": round(rs, 3)}
    if not m["T7"]["pass"]:
        gaps.append(_gap("T7", "medium", f"real photos {rs:.0%} of shots (target 30-55%)", m["T7"],
                         "writer: pick more/fewer archive shots", "CLAUDE.md, research/build_*_board.py"))

    # T8 graphics rhythm. Since 2027-01-01 (owner) there are no proof cards, which were most of the graphics: maps, lists and
    # comparisons alone come about every 20 beats, so the longest run allowed went from 12 to 25. Not comparable with older videos.
    kinds = [t["type"] for t in content]
    gidx = [i for i, k in enumerate(kinds) if k in ("map", "document", "checklist", "split")]
    gaps_b = [b - a for a, b in zip(gidx, gidx[1:])]
    twins = [i for a, i in zip(gidx, gidx[1:]) if i - a == 1 and kinds[a] == kinds[i]]
    biggest = max([gidx[0]] + gaps_b + [len(kinds) - gidx[-1]]) if gidx else len(kinds)
    m["T8"] = {"pass": bool(gidx) and biggest <= 25 and not twins, "graphics": len(gidx), "longest_gap_beats": biggest}
    if not m["T8"]["pass"]:
        gaps.append(_gap("T8", "medium", f"{len(gidx)} graphic scenes, longest run without one {biggest} beats", m["T8"],
                         "writer: a map, checklist or split at least every 20 beats (never a proof card)", "ytauto/writer.py"))

    # T9 labels
    story = [t for t in content if t["type"] == "story"]
    lab = [bool(any(sh.get("label") for sh in t["shots"])) for t in story]
    ls = sum(lab) / len(lab) if lab else 0
    rows = sum(1 for a, b in zip(lab, lab[1:]) if a and b)
    m["T9"] = {"pass": 0.25 <= ls <= 0.40 and rows == 0, "label_share": round(ls, 3), "back_to_back": rows}
    if not m["T9"]["pass"]:
        gaps.append(_gap("T9", "low", f"labels on {ls:.0%} of story beats, {rows} back-to-back", m["T9"],
                         "writer: labels on 1 beat in 3, never two in a row", "CLAUDE.md, ytauto/writer.py"))

    # T10 chapters
    starts = [t["start"] for t in tl if t["type"] == "chapter"]
    bounds = [0] + starts + [total]
    longest = max(b - a for a, b in zip(bounds, bounds[1:])) if total else 0
    nch = len(board.get("chapters") or [])
    m["T10"] = {"pass": 5 <= nch <= 7 and longest <= 180, "chapters": nch, "longest_s": round(longest)}
    if not m["T10"]["pass"]:
        gaps.append(_gap("T10", "medium", f"{nch} chapters, longest {longest / 60:.1f} min", m["T10"],
                         "writer: 5-7 chapters, each under 3 min, each opening on a mini-question", "CLAUDE.md"))
    return m, gaps


# ---------------------------------------------------------------- render: vision T11-T12 (Gemini, free tier)
def _gemini(parts: list[dict], prompt: str) -> str | None:
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    import requests
    from .council import GEMINI_MODELS
    models = list(GEMINI_MODELS)
    fails = 0
    for attempt in range(3 * len(models)):
        body = {"model": models[0], "temperature": 0.2,
                "messages": [{"role": "user", "content": [{"type": "text", "text": prompt}] + parts}]}
        try:
            r = requests.post("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
                              headers={"Authorization": f"Bearer {key}"}, json=body, timeout=180)
            if r.status_code == 404 and len(models) > 1:       # retired model name (2.5-flash, 2026-12-18): next one
                print(f"[critic] {models[0]} answered 404, trying {models[1]}")
                models = models[1:]
                continue
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"]
        except Exception as exc:  # noqa: BLE001
            print(f"[critic] gemini attempt {attempt + 1} ({models[0]}) failed: {str(exc)[:160]}")
            fails += 1
            if fails >= 2 and len(models) > 1:   # 503 overloaded / timeouts (test render 2026-12-19): next model
                models, fails = models[1:], 0
                continue
            time.sleep(15)
    return None


def _img(path: Path) -> dict:
    return {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode()}}


def _json_block(text: str | None):
    if not text:
        return None
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except Exception:  # noqa: BLE001
        return None


def vision(video: Path, props: dict, board: dict) -> tuple[dict, list[dict]]:
    gaps: list[dict] = []
    tl = [t for t in _timeline(props) if t["type"] != "chapter"]
    if not tl or not video.exists():
        return {"T11": {"pass": False, "skipped": "no video"}, "T12": {"pass": False, "skipped": "no video"}}, gaps
    pick = [tl[round(k * (len(tl) - 1) / 15)] for k in range(16)]
    fdir = O / "critic_frames"
    fdir.mkdir(parents=True, exist_ok=True)
    # where the scene really is in the file: _timeline() leaves out the 9 s channel intro and treats hard cuts as
    # overlaps, so until 2026-12-23 every frame was judged against the wrong beat
    from .motion_engine import _scene_starts
    starts = _scene_starts({"transitionFrames": 0, **props})
    parts, notes = [], []
    for n, t in enumerate(pick):
        sec = starts[t["i"]] / props.get("fps", 30) + t["dur"] * 0.55
        f = fdir / f"f{n:02d}.jpg"
        subprocess.run([settings.binary("ffmpeg"), "-v", "error", "-y", "-ss", f"{sec:.2f}", "-i", str(video),
                        "-frames:v", "1", "-vf", "scale=768:-2", "-q:v", "4", str(f)], check=False)
        if f.exists():
            b = board["beats"][t["beat"]] if t["beat"] is not None and t["beat"] < len(board.get("beats", [])) else {}
            gloss = b.get("narration_roman") or b.get("narration", "")
            notes.append(f"frame {n} = {sec:.0f}s, beat {t['beat']}, scene {t['type']}: narration \"{gloss[:160]}\"")
            parts.append(_img(f))
    prompt = (open(settings.ROOT / "EXPECTED_OUTPUT.md", encoding="utf-8").read()[:3000] +
              "\n\nYou are the strict visual critic of a Telugu documentary channel competing with ThinkDeep. "
              f"Topic: {board.get('topic')}. The frames below are in this order:\n" + "\n".join(notes) +
              "\n\nFor EACH frame judge: does the picture show what the narration says? Indian look correct (clothes, "
              "temple architecture, faces)? Any fake/garbled text, extra fingers, melted faces, wrong deity, modern objects "
              "in a period scene? Too dark/bright/blurry? Grade consistent with the others? Then rate the whole video's "
              "visual polish vs a top documentary channel 0-10. Reply ONLY with JSON: {\"polish\": n, \"frames\": "
              "[{\"frame\": n, \"ok\": true|false, \"problem\": \"...\", \"fix\": \"what to change in the prompt or edit\"}]}")
    res = _json_block(_gemini(parts, prompt))
    if res is None:
        m11 = {"pass": False, "skipped": "no GEMINI_API_KEY or no answer"}
    else:
        bad = [f for f in res.get("frames", []) if not f.get("ok", True)]
        polish = float(res.get("polish", 0) or 0)
        m11 = {"pass": polish >= 8 and len(bad) <= 1, "polish": polish, "bad_frames": len(bad)}
        for f in bad:
            n = f.get("frame")
            beat = pick[n]["beat"] if isinstance(n, int) and n < len(pick) else None
            gaps.append(_gap("T11", "high", f"beat {beat}: {f.get('problem', '')}", {"frame": n, "beat": beat},
                             f.get("fix", ""), "ytauto/prompts.py (prompt expansion) or the board writer rules"))
        if polish < 8:
            gaps.append(_gap("T11", "high", f"visual polish {polish}/10 (target 8+)", res.get("frames", [])[:3],
                             "look at the repeated problem class across frames and fix it at the source "
                             "(prompt template, grade, motion, clip worker settings)", "ytauto/prompts.py, motion/"))
    thumb = O / "thumbnail.jpg"
    m12 = {"pass": False, "skipped": "no thumbnail"}
    if thumb.exists():
        t = _json_block(_gemini([_img(thumb)], (
            "Judge this YouTube thumbnail for a Telugu mystery documentary at phone size (160 px wide): is the Telugu "
            "text readable (2 lines max, high contrast)? ONE big subject? An eerie/suspicious hint that makes people "
            f"click? Title: {board.get('title')}. Rate CTR potential 0-10. Reply ONLY JSON: "
            "{\"score\": n, \"problems\": [\"...\"], \"fix\": \"...\"}")))
        if t:
            sc = float(t.get("score", 0) or 0)
            m12 = {"pass": sc >= 8, "score": sc}
            if sc < 8:
                gaps.append(_gap("T12", "high", f"thumbnail {sc}/10: " + "; ".join(t.get("problems", [])[:3]),
                                 t.get("problems"), t.get("fix", ""), "the board's thumbnail_design, ytauto/thumb_v3.py (style approved by the owner), CLAUDE.md rule 7"))
    return {"T11": m11, "T12": m12}, gaps


SEV = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def score(m: dict) -> float:
    got = sum(w for k, w in WEIGHTS.items() if m.get(k, {}).get("pass"))
    known = sum(w for k, w in WEIGHTS.items() if "skipped" not in m.get(k, {}))
    return round(100 * got / known, 1) if known else 0.0


def render() -> int:
    props, board, qa = _load(O / "motion.props.json"), _load(O / "storyboard.built.json", {}), _load(O / "qa" / "report.json", {})
    if not props:
        print("[critic] no output/motion.props.json: the render did not get far enough to judge")
        return 0
    m, gaps = measure(props, board, qa)
    try:
        vm, vg = vision(O / "final_video.mp4", props, board)
        m.update(vm)
        gaps += vg
    except Exception as exc:  # noqa: BLE001 - vision is a bonus; never break the render job
        m.update({"T11": {"pass": False, "skipped": str(exc)[:200]}, "T12": {"pass": False, "skipped": "vision error"}})
    gaps.sort(key=lambda g: (SEV[g["severity"]], -WEIGHTS.get(g["target"], 0)))
    # a look-test (research/preview/, boards/test_*, a --minutes cut, an upload=false run) is never what the improver
    # judges. board.get("preview") alone missed: the BUILT board drops unknown fields, so the 1.9-min Konark preview
    # (2026-12-19) became latest.json and the improver changed label rules from it (ac84bde).
    sb = os.getenv("STORYBOARD", "")
    if board.get("preview") or sb.startswith("research/") or "/test_" in sb or os.getenv("MINUTES") \
            or os.getenv("UPLOAD", "true") != "true":
        print(f"[critic] test render ({sb or 'preview'}): score {score(m)}/100, not recorded")
        return 0
    stamp = time.strftime("%Y%m%d-%H%M")
    bid = board.get("board_id") or board.get("clip_board") or re.sub(r"\W+", "-", board.get("topic", "board"))[:40]
    rep = {"board": bid, "topic": board.get("topic"), "at": stamp, "run": os.getenv("GITHUB_RUN_ID"),
           "commit": os.getenv("GITHUB_SHA"), "score": score(m), "metrics": m, "gaps": gaps,
           "next_steps": [g["next_step"] for g in gaps[:3]]}
    OUT.mkdir(parents=True, exist_ok=True)
    for p in (OUT / f"{bid}-{stamp}.json", OUT / "latest.json"):
        p.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(OUT / "history.jsonl", "a", encoding="utf-8") as h:
        h.write(json.dumps({"at": stamp, "board": bid, "score": rep["score"], "commit": rep["commit"],
                            "pass": {k: v.get("pass") for k, v in m.items()}}) + "\n")
    print(f"[critic] score {rep['score']}/100; {len(gaps)} gaps")
    for g in gaps[:8]:
        print(f"  [{g['severity']}] {g['target']}: {g['gap']} -> {g['next_step']}")
    return 0


# ---------------------------------------------------------------- channel: C1-C5 from YouTube analytics
def channel() -> int:
    data = _load(settings.ROOT / "data" / "analytics.json", {})
    from .analytics import home_ctr
    gaps, per = [], []
    for v in data.get("videos", []):
        if "#Shorts" in v.get("title", "") or v.get("views", 0) < 30:   # too few views = no verdict
            continue
        views = max(v.get("views", 0), 1)
        vals = {"thumb_ctr": v.get("thumb_ctr"), "home_ctr": home_ctr({k[6:]: x for k, x in v.items() if k.startswith("thumb_")}), "averageViewPercentage": v.get("averageViewPercentage"),
                "subs_per_1k": 1000 * v.get("subscribersGained", 0) / views,
                "likes_per_1k": 1000 * v.get("likes", 0) / views if "likes" in v else None}
        cur = v.get("retention") or []
        if cur:
            length = v.get("averageViewDuration", 0) / max(v.get("averageViewPercentage", 0) / 100, 1e-3)  # video length, s
            vals["ret30"] = next((r for x, r in cur if x >= 30 / max(length, 1)), None)
            drops = sorted(((cur[i][1] - cur[i + 1][1], cur[i][0]) for i in range(len(cur) - 1)), reverse=True)[:2]
        else:
            drops = []
        row = {"video": v["video"], "title": v.get("title"), **{k: (round(x, 2) if isinstance(x, float) else x) for k, x in vals.items()}}
        per.append(row)
        for cid, (key, target, label) in CHANNEL.items():
            x = vals.get(key)
            if x is not None and x < target:
                gaps.append(_gap(cid, "high", f"{v.get('title', v['video'])[:60]}: {label} {x:.2f} < {target}",
                                 {"video": v["video"], "biggest_drops(at_ratio)": [d[1] for d in drops]},
                                 "a clearer picture or a stronger question in the title (the running thumbnail test decides the style)"
                                 if cid == "C1" else "find the beat at the biggest drop (logs/critic/<board>.json beat start/end) and change "
                                 "the PATTERN that caused it in the writer rules / playbook", "CLAUDE.md, research/SCRIPT_PLAYBOOK.md"))
    rep = {"at": time.strftime("%Y%m%d-%H%M"), "week_ending": data.get("week_ending"), "videos": per, "gaps": gaps,
           "note": "" if per else "no long video has 30+ views yet: channel targets can't be judged; render targets only"}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "channel.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[critic] channel: {len(per)} videos judged, {len(gaps)} gaps. {rep['note']}")
    return 0


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    cmd = (sys.argv[1:] or ["render"])[0]
    return {"render": render, "channel": channel}[cmd]()


if __name__ == "__main__":
    sys.exit(main())
