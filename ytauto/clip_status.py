"""Clips-first (owner 2026-12-18: "I prefer AI videos", everything free).

A video renders only when (almost) all of its AI clips are made, so Kaggle queue waits delay a video instead of
turning its clips into stills. Free Kaggle T4 time makes ~5 full-clip videos a week; the clips of queued scripts are
made days ahead (clipqueue.yml), so a long Kaggle wait eats the buffer, not today's video.

    python -m ytauto.clip_status report               # data/clip_status.json: clips done per queued/pending board
    python -m ytauto.clip_status ready boards/X.json  # exit 0 when READY_PCT of its clips are made
    python -m ytauto.clip_status gate boards/X.json   # render.yml: go=1, or hold it in data/pending_clips/ (go=0)

A held board is re-checked by pending-render.yml every 30 min and rendered once ready (or after GIVE_UP_H, with
whatever clips exist, so one impossible clip never blocks the channel forever).
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

from . import gpu_pull, settings

# owner 2026-12-20 "never trust Kaggle; use GitHub, Modal or anything": a video never waits long for clips. 60% made
# (Modal makes a held board's clips in ~2-4 h) or 24 h held = render with what exists. Was 90% / 48 h.
READY_PCT = float(os.getenv("CLIP_READY_PCT", "60"))
GIVE_UP_H = float(os.getenv("CLIP_GIVE_UP_H", "24"))
ROOT = settings.ROOT
GAP_S = 24 * 3600   # was 12 h; 2026-12-25: the free AI pictures last for one video a day (Matsya got 22 of 70)
HOLD = ROOT / "data" / "pending_clips"
REPORT = ROOT / "data" / "clip_status.json"


def count(board_path: str | Path) -> tuple[int, int]:
    """(clips made, clips wanted) for a board file."""
    p = Path(board_path)
    from . import writer   # expands structured still/clip fields into video_prompt, exactly as publish does
    board = writer.load(p, None, check_history=False)
    jobs = gpu_pull.jobs_for(board)
    if not jobs:
        return 0, 0
    done = gpu_pull.status(gpu_pull.board_id(p)).get("done") or {}
    return sum(1 for j in jobs if gpu_pull.made_url(done, j)), len(jobs)


def pct(board_path) -> float:
    have, want = count(board_path)
    return 100.0 if want == 0 else 100.0 * have / want


def report() -> dict:
    boards = sorted((ROOT / "boards" / "queue").glob("*.json"))
    for h in sorted(HOLD.glob("*.json")) if HOLD.exists() else []:
        sb = json.loads(h.read_text(encoding="utf-8")).get("storyboard")
        if sb and (ROOT / sb).exists():
            boards.append(ROOT / sb)
    out = {}
    for b in boards:
        rel = b.relative_to(ROOT).as_posix()
        try:
            have, want = count(b)
        except Exception as exc:  # noqa: BLE001 - an INVALID board (e.g. too short) stays listed, never ready
            print(f"{rel}: {exc}")
            out[rel] = {"board_id": gpu_pull.board_id(b), "done": 0, "total": 0, "pct": 0, "ready": False,
                        "invalid": str(exc)[:300]}
            continue
        out[rel] = {"board_id": gpu_pull.board_id(b), "done": have, "total": want,
                    "pct": round(100.0 if want == 0 else 100.0 * have / want), "ready": want == 0 or
                    100.0 * have / want >= READY_PCT}
        print(f"{rel}: {have}/{want} clips")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({"ready_pct": READY_PCT, "boards": out}, indent=1, ensure_ascii=False) + "\n",
                      encoding="utf-8")
    return out


def _hold_file(board_path) -> Path:
    return HOLD / f"{Path(board_path).stem}.json"


def line_up(board_path: str, now: float | None = None) -> float | None:
    """Boards are made a day apart (12 h until the free pictures ran out, 2026-12-25; owner 2026-12-25 "one video must be published every day"): still ONE goes public a day, but the
    made ones get ahead, so a failed video never leaves a day empty. Returns its start time, or None = nobody waits, render now. Only not_before of real daily slots counts."""
    now = now or time.time()
    slots = [float(json.loads(h.read_text(encoding="utf-8")).get("not_before") or 0)
             for h in (HOLD.glob("*.json") if HOLD.exists() else []) if h != _hold_file(board_path)]
    at = max(slots, default=0) + GAP_S
    if not slots or max(slots) <= 0 or at <= now:
        return None
    HOLD.mkdir(parents=True, exist_ok=True)
    _hold_file(board_path).write_text(json.dumps({
        "storyboard": Path(board_path).as_posix(), "since": now, "not_before": at,
        "why": "made a day after the one before (free AI pictures, YouTube upload limit); it goes public on the next free day"}) + "\n", encoding="utf-8")
    print(f"{board_path} waits until {time.strftime('%Y-%m-%d %H:%M', time.gmtime(at + 19800))} IST")
    return at


RERENDER = False   # set by gate(): the hold file asked to re-render a topic already in logs/history.json


def gate(board_path: str) -> bool:
    """True = render now. False = held (data/pending_clips/<stem>.json written for pending-render)."""
    global RERENDER
    if os.getenv("FORCE") == "true" or os.getenv("CLIP_GATE", "on") == "off":
        print("clip gate skipped (force / CLIP_GATE=off)")
        return True
    try:
        from . import runlog
        if runlog.already_made(json.loads(Path(board_path).read_text(encoding="utf-8")).get("topic")):
            print(f"{board_path}: an already-made video re-renders with the clips it has (no new clips, owner rule)")
            hf = _hold_file(board_path)
            if hf.exists():   # a held re-render the owner asked for: main.py needs --force past logs/history.json
                RERENDER = bool(json.loads(hf.read_text(encoding="utf-8")).get("rerender"))
            hf.unlink(missing_ok=True)
            return True
    except (OSError, ValueError):
        pass
    try:
        have, want = count(board_path)
    except Exception as exc:  # noqa: BLE001 - clip site down: don't block the channel on it
        print(f"clip status unavailable ({exc}): render anyway")
        return True
    p = 100.0 if want == 0 else 100.0 * have / want
    hf = _hold_file(board_path)
    since, rerender = time.time(), False
    if hf.exists():
        held = json.loads(hf.read_text(encoding="utf-8"))
        since, rerender = held.get("since", since), bool(held.get("rerender"))
    RERENDER = rerender
    waited_h = (time.time() - since) / 3600
    print(f"{board_path}: {have}/{want} clips ({p:.0f}%), need {READY_PCT:.0f}%; held {waited_h:.1f} h so far")
    if p >= READY_PCT or waited_h >= GIVE_UP_H:
        if waited_h >= GIVE_UP_H and p < READY_PCT:
            print(f"::warning::waited {waited_h:.0f} h for clips: rendering with {have}/{want}")
        hf.unlink(missing_ok=True)          # rendering now: pending-render must not start it again
        return True
    HOLD.mkdir(parents=True, exist_ok=True)
    hf.write_text(json.dumps({"storyboard": Path(board_path).as_posix(), "since": since,
                              "clips": f"{have}/{want}", **({"rerender": True} if rerender else {})}) + "\n",
                  encoding="utf-8")
    return False


def main(argv: list[str]) -> int:
    cmd = argv[0] if argv else ""
    if cmd == "report":
        report()
        return 0
    if cmd == "ready" and len(argv) > 1:
        p = pct(argv[1])
        print(f"{argv[1]}: {p:.0f}% of clips made (need {READY_PCT:.0f}%)")
        return 0 if p >= READY_PCT else 1
    if cmd == "line_up" and len(argv) > 1:
        line_up(argv[1])
        return 0
    if cmd == "gate" and len(argv) > 1:
        go = gate(argv[1])
        if os.getenv("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
                f.write(f"go={'1' if go else '0'}\nrerender={'1' if go and RERENDER else '0'}\n")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
