"""Stage 2: the deterministic build. No LLM calls: Claude already wrote output/storyboard.json in Stage 1.

    python -m ytauto.main --storyboard output/storyboard.json              # build + upload
    python -m ytauto.main --storyboard output/storyboard.json --no-upload  # build only
    python -m ytauto.main --storyboard test.json --minutes 1.5 --no-upload # short test (scaled limits)

validate -> Telugu normalization + edge-tts narration (exact word timings) -> $0 visuals -> FFmpeg render ->
ffprobe checks -> QA gate (frames, loudness, music balance, motion) -> YouTube upload (19:30 IST) -> logs/history.json. Exit code 0 = done, 1 = failed, 2 = QA failed (not uploaded)
(the run log in logs/run_YYYYMMDD.json says where and why; rendered files stay in output/).
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from pathlib import Path

from . import audio, editor, motion_engine, publish, qa, runlog, settings, shorts, uploader, visuals, writer
from . import scenes as ai_scenes


PICTURES_BACK_S = 24 * 3600


def _hold_for_images(storyboard: str, ai: dict, log) -> None:
    """The free image quota ran out mid-render: hold the board (pending-render.yml) until the quota is back, instead of
    publishing a photo slideshow. Cloudflare's free pictures come back about 24 h after they were USED, not at 00:00 UTC (measured:
    used up 18 Dec 16:00 UTC, still refused 19 Dec 00:22, 03:36 and 09:22, fine at 12:41; the same on 25 Dec at 05:02, with
    nothing made since midnight). A retry at midnight could come hours too early and render another hour for nothing."""
    _hold(storyboard, time.time() + PICTURES_BACK_S,
          f"only {ai.get('made')}/{ai.get('planned')} AI images (free quota out)", log)


def _hold(storyboard: str, not_before: float, why: str, log) -> None:
    """data/pending_clips/<board>: pending-render.yml starts the render again once not_before has passed."""
    hold = settings.ROOT / "data" / "pending_clips" / Path(storyboard).name
    hold.parent.mkdir(parents=True, exist_ok=True)
    hold.write_text(json.dumps({"storyboard": Path(storyboard).as_posix(), "since": time.time(),
                                "not_before": not_before, "why": why}) + "\n", encoding="utf-8")
    log.event("hold", f"held {storyboard}: {why}; pending-render retries after "
                      f"{time.strftime('%Y-%m-%d %H:%M', time.gmtime(not_before + 19800))} IST")


def _thumb_image(board: dict, visual: str, seed: int, log) -> Path | None:
    """The thumbnail's own bright AI scene (owner 2026-12-18 "more shocking thumbnails"); None = image quota is out."""
    errs: list[str] = []
    got = ai_scenes.shot(visual, board.get("characters") or {}, seed=seed, errors=errs, style=ai_scenes.THUMB_STYLE)
    if not got:
        log.event("thumbnail", f"no AI thumbnail image ({'; '.join(errs)[:160]}); using the hook photo")
    return Path(got["file"]) if got else None


def _design_thumbnail(board: dict, work: Path, dst: Path, log) -> tuple[list[Path], list[dict]] | None:
    """The owner-approved design (2026-12-22, ytauto/thumb_v3.py) -> ([48 h swap variants], [photo credits]).
    None = no design on the board, or it failed: the older thumbnail is made instead, so a video never waits for it."""
    if not board.get("thumbnail_design"):
        log.event("thumbnail", "warning: the board has no thumbnail_design; making the older style")
        return None
    from . import thumb_v3
    # b = the clean version (one subject, name, one big question): really different from a; c = a with another question
    labels = [(v["text"].replace("|", " "), settings.OUTPUT / "thumb_c.jpg")
              for v in (board.get("thumbnail_variants") or [])[:1]]
    full = board["thumbnail_design"]
    first, other = (thumb_v3.clean(full), full) if board.get("_thumb") == "simple" and not full.get("few_words") else (full, thumb_v3.clean(full))
    try:
        credits = thumb_v3.make(first, work / "thumb_v3", dst, labels)
    except Exception as exc:  # noqa: BLE001
        log.event("thumbnail", f"warning: thumbnail_design failed ({type(exc).__name__}: {exc}); making the older style")
        return None
    spare = [f for _, f in labels]
    try:
        b = settings.OUTPUT / "thumb_b.jpg"
        credits += thumb_v3.make(other, work / "thumb_v3_other", b)   # its real photos are credited too
        spare.insert(0, b)
    except Exception as exc:  # noqa: BLE001 - a spare is a bonus
        log.event("thumbnail", f"warning: the other version failed ({type(exc).__name__}: {exc})")
    log.event("thumbnail", f"owner-approved design ({board.get('_thumb', 'full')} first), {len(credits)} real photos, {len(spare)} variants")
    return spare, credits


def _thumb_variants(board: dict, base: Path, work: Path, log) -> list[Path]:
    """thumbnail_variants -> output/thumb_b.jpg, thumb_c.jpg (the 48 h swap candidates). Each gets its own AI image
    for its 'visual' when the image quota allows, else the main thumbnail's base image with the new text."""
    out = []
    for j, v in enumerate(board.get("thumbnail_variants") or []):
        img = _thumb_image(board, v["visual"], 500 + j, log)
        dst = settings.OUTPUT / f"thumb_{'bc'[j]}.jpg"
        try:
            editor.thumbnail(img or base, v["text"], work, dst, log, color=("yellow", "red")[j % 2],
                             pos=board.get("thumbnail_pos", "bottom"), hint=v["visual"] if img else "")
            out.append(dst)
        except Exception as exc:  # noqa: BLE001 - a variant is a bonus
            log.event("thumbnail", f"variant {'bc'[j]} failed: {exc}")
    return out


def _min_len(args) -> float:
    """45 s floor for real videos; a --minutes test render scales it (a 0.5 min test needs >= 20 s)."""
    return min(45.0, args.minutes * 40) if args.minutes else 45.0


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--storyboard", type=Path, default=settings.OUTPUT / "storyboard.json")
    ap.add_argument("--no-upload", action="store_true")
    ap.add_argument("--minutes", type=float, help="scale the length limits for a short test video")
    ap.add_argument("--force", action="store_true", help="build even if today's video is already uploaded")
    ap.add_argument("--engine", choices=["motion", "classic"], default=settings.CFG.get("engine", "motion"),
                    help="motion = Remotion 2.5D documentary (default); classic = FFmpeg Ken Burns editor")
    ap.add_argument("--skip-qa-gate", action="store_true", help="upload even if the QA checks fail (not for routines)")
    args = ap.parse_args()

    log = runlog.RunLog()
    try:
        topic = json.loads(Path(args.storyboard).read_text(encoding="utf-8")).get("topic")
    except (OSError, ValueError):
        topic = None
    if not args.force and not args.no_upload and (done := runlog.uploaded_today(topic)):
        log.event("run", f"this video is already up today ({done['video_id']}); nothing to do")
        log.set("status", "skipped")
        return 0

    out = settings.OUTPUT
    work = settings.WORK / settings.today()
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    step, board = "validate", None
    try:
        board = writer.load(args.storyboard, args.minutes, check_history=not args.force)
        from . import gpu_pull
        board["board_id"] = gpu_pull.board_id(args.storyboard)
        from . import enhance
        enhance.apply(board, log)   # critic T7/T3: real Commons photos as second shots on long beats
        log.event("validate", f"{len(board['beats'])} beats, {board['est_words']} words, visuals {board['visual_counts']}")
        for w in board["warnings"]:
            log.event("validate", f"warning: {w}")
        log.set("topic", board["topic"])
        log.set("title", board["title"])

        if args.engine == "motion":
            step = "render"
            final = out / "final_video.mp4"
            info = motion_engine.render(board, work, final, log)
            credits = motion_engine.credits_for_publish(info)
            from .thumb_v3 import first_style
            board["_thumb"] = first_style(Path(args.storyboard).stem)
            made = _design_thumbnail(board, work, out / "thumbnail.jpg", log)
            if made:
                thumb, variants = out / "thumbnail.jpg", made[0]
                credits = made[1] + credits
            else:
                thumb_base = _thumb_image(board, board["thumbnail_visual"], 400, log) or motion_engine.thumbnail_base(info, work)
                thumb = editor.thumbnail(thumb_base, board["thumbnail_text"], work, out / "thumbnail.jpg", log,
                                         pos=board.get("thumbnail_pos", "bottom"), pointer=board.get("thumbnail_pointer"),
                                         badge=board.get("thumbnail_badge", ""), hint=board.get("thumbnail_visual", ""))
                variants = _thumb_variants(board, thumb_base, work, log)
            step = "verify"
            p = info["props"]
            expected = (motion_engine._scene_starts(p)[-1] + p["scenes"][-1]["durationInFrames"]) / p["fps"]
            report = editor.verify(final, expected, min_s=_min_len(args))
            log.event("verify", f"ok: {report['duration']}s, {report['size_mb']} MB, mean {report['mean_volume_db']} dB",
                      report=report)
            (out / "storyboard.built.json").write_text(json.dumps(board, ensure_ascii=False, indent=1, default=str),
                                                       encoding="utf-8")
            step = "qa"
            qa_report = qa.run_motion(board, final, info, log)
            made_shorts = shorts.make(board, info["props"], final, work) if qa_report["passed"] else []
        else:
            step = "voice"
            narration = audio.narrate(board, work, log)
            step = "visuals"
            credits = visuals.fetch_all(board, work, log)
            (out / "storyboard.built.json").write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
            shutil.copy(work / "captions.json", out / "captions.json")
            shutil.copy(narration["wav"], out / "voice.wav")

            step = "render"
            segs = editor.segments(board, work, log)
            final = editor.assemble(board, segs, narration["wav"], narration["captions"], work, out / "final_video.mp4", log)
            thumb = editor.thumbnail(visuals.thumbnail_base(board, work, log), board["thumbnail_text"], work,
                                     out / "thumbnail.jpg", log)
            step = "verify"
            report = editor.verify(final, narration["duration"], min_s=_min_len(args))
            log.event("verify", f"ok: {report['duration']}s, {report['size_mb']} MB, mean {report['mean_volume_db']} dB",
                      report=report)
            (out / "storyboard.built.json").write_text(json.dumps(board, ensure_ascii=False, indent=1, default=str),
                                                       encoding="utf-8")
            step = "qa"
            qa_report = qa.run(board, final, log)
        if not qa_report["passed"] and not args.skip_qa_gate:
            log.set("status", "qa_failed")
            ai = (qa_report.get("checks") or {}).get("a_ai_images") or {}
            if ai and not ai.get("pass") and not args.no_upload:
                _hold_for_images(args.storyboard, ai, log)
            log.event("qa", "not uploading: fix what output/qa/report.json flags and re-run (see CLAUDE.md, QA loop)")
            return 2
        desc = publish.description(board, credits)
        if not args.no_upload:
            try:   # free promotion (owner 2026-12-23): links to our closest public videos, nothing private in the text
                from . import promote
                vids = promote.channel(uploader.service())[1]
                desc = promote.with_related(desc, promote.related(board["title"], board["tags"], vids))
                desc = promote.scrub(desc)
            except Exception as exc:  # noqa: BLE001 - a bonus, never fails the upload
                log.event("growth", f"watch-next links skipped: {str(exc)[:160]}")
        (out / "description.txt").write_text(f"{board['title']}\n\n{desc}\n\nTAGS: {', '.join(board['tags'])}",
                                             encoding="utf-8")
        entry = {"date": settings.today(), "topic": board["topic"], "title": board["title"],
                 "duration": report["duration"], "status": "rendered",
                 **({"music": board["music_ids"]} if board.get("music_ids") else {})}

        if args.no_upload:
            log.event("publish", "skipped (--no-upload); files are in output/")
        else:
            step = "publish"
            pub = uploader.upload(final, thumb, title=board["title"], description=desc, tags=board["tags"],
                                  synthetic=any(c.get("ai") for c in credits), log=log)
            entry.update(pub, status="awaiting_review" if pub.get("review") else "scheduled" if pub["publish_at"] else "published")
            if args.engine == "motion":
                # te/en/hi subtitle tracks + en/hi title and description (never fails the upload)
                from . import captions
                pub["captions"] = captions.publish(pub["video_id"], board, info["props"], desc, log)
                # owner 2026-12-16: category playlist now; the question comment is posted by the publish button
                from . import growth
                pub["playlist"] = growth.add_to_playlist(uploader.service(), pub["video_id"], board, log)
                pub["comment"] = growth.comment(board)
                # 48 h thumbnail swap candidates, committed by the workflow (ytauto/analytics.py swaps them in)
                tdir = settings.ROOT / "thumbs" / pub["video_id"]
                tdir.mkdir(parents=True, exist_ok=True)
                shutil.copy(thumb, tdir / "a.jpg")
                if board.get("title_b"):   # tried by analytics.py when few people click and no thumbnail is left
                    (tdir / "title_b.txt").write_text(board["title_b"], encoding="utf-8")
                for v in variants:
                    shutil.copy(v, tdir / f"{v.stem[-1]}.jpg")
                pub["shorts"] = []
                for r in made_shorts:
                    for attempt in range(3):       # owner 2026-12-25: 4 Shorts every day, so a hiccup is tried again
                        try:
                            sp = uploader.upload(Path(r["file"]), None, title=shorts.upload_title(r, board),
                                                 description=shorts.description(r, board, pub["url"]),
                                                 tags=board["tags"][:10] + ["Shorts"],
                                                 synthetic=any(c.get("ai") for c in credits), log=log, notify=False)
                            pub["shorts"].append({"video_id": sp["video_id"], "url": sp["url"], "title": r["title"],
                                                  "file": Path(r["file"]).name, "full_url": pub["url"]})
                            break
                        except Exception as exc:  # noqa: BLE001 - a Short never fails the long video
                            log.event("shorts", f"short {r['n']} upload failed (try {attempt + 1}): {exc}")
                            if "uploadLimitExceeded" in str(exc):
                                break
                            time.sleep(20 * (attempt + 1))
                # which file is which Short: the Facebook poster needs it (ytauto/facebook.py)
                (settings.OUTPUT / "shorts.json").write_text(json.dumps(pub["shorts"], ensure_ascii=False), encoding="utf-8")
            log.set("youtube", pub)
        if not args.minutes:  # test renders don't use up a topic
            runlog.add_history(entry)
        log.set("status", entry["status"])
        return 0
    except Exception as exc:  # noqa: BLE001 - log everything, keep the assets
        log.fail(step, exc)
        log.set("status", f"failed:{step}")
        if step == "publish" and board:
            # rendered fine: record the topic so tomorrow doesn't redo it; output/ keeps the files
            runlog.add_history({"date": settings.today(), "topic": board["topic"], "title": board["title"],
                                "status": "upload_failed", "error": str(exc)[:300]})
            if "uploadLimitExceeded" in str(exc) and not args.no_upload:
                # 2026-12-18 Ramappa: YouTube's daily upload limit. Tried again after 6 h (the limit is a rolling one; 24 h could cost a day).
                _hold(args.storyboard, time.time() + 6 * 3600, "YouTube uploadLimitExceeded", log)
                # a planned hold, not a failure: exit 0 so GitHub sends no failure email (owner 2026-12-22)
                print("::warning::YouTube daily upload limit: board held 6 h, pending-render uploads it later")
                return 0
        return 1


if __name__ == "__main__":
    sys.exit(main())
