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
from pathlib import Path

from . import audio, editor, motion_engine, publish, qa, runlog, settings, uploader, visuals, writer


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
    if not args.force and not args.no_upload and (done := runlog.uploaded_today()):
        log.event("run", f"today's video is already up ({done['video_id']}); nothing to do")
        log.set("status", "skipped")
        return 0

    out = settings.OUTPUT
    work = settings.WORK / settings.today()
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    step, board = "validate", None
    try:
        board = writer.load(args.storyboard, args.minutes, check_history=not args.force)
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
            thumb = editor.thumbnail(motion_engine.thumbnail_base(info, work), board["thumbnail_text"], work,
                                     out / "thumbnail.jpg", log)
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
            log.event("qa", "not uploading: fix what output/qa/report.json flags and re-run (see CLAUDE.md, QA loop)")
            return 2
        desc = publish.description(board, credits)
        (out / "description.txt").write_text(f"{board['title']}\n\n{desc}\n\nTAGS: {', '.join(board['tags'])}",
                                             encoding="utf-8")
        entry = {"date": settings.today(), "topic": board["topic"], "title": board["title"],
                 "duration": report["duration"], "status": "rendered"}

        if args.no_upload:
            log.event("publish", "skipped (--no-upload); files are in output/")
        else:
            step = "publish"
            pub = uploader.upload(final, thumb, title=board["title"], description=desc, tags=board["tags"],
                                  synthetic=any(c.get("ai") for c in credits), log=log)
            entry.update(pub, status="awaiting_review" if pub.get("review") else "scheduled" if pub["publish_at"] else "published")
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
        return 1


if __name__ == "__main__":
    sys.exit(main())
