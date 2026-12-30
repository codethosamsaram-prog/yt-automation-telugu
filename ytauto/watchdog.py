"""Silent-failure watchdog (owner 2026-12-20: "for silent failure plan something").

Failures used to sit unseen: the Roopkund render died on one photo (2026-12-19 run 50523060510) and nothing ever
retried it; the Kaggle doctor chain died twice; the daily writer can fail inside Claude's cloud with no trace here.
Failure emails are OFF (NOTIFY_FAILURES), so this job FIXES what it can and emails only what it can't, once per
problem. Runs every hour from .github/workflows/watchdog.yml (and chains itself, GitHub skips crons under load).

Checks, in order:
1. A dated board (last 3 days) with no uploaded video, not held for clips, no render running, its board file older
   than 40 min and its last watchdog retry over 30 min ago -> start render.yml (at most RETRIES times per board).
   After that: one email with the last render's error lines.
2. Failed runs of the pipeline's workflows in the last 24 h -> one digest email per new failure (doctor/check noise
   excluded), with each run's error lines.
3. Dead chains: boards held in data/pending_clips but no pending-render run for 90 min -> start it.
4. No board for last night's cycle by 09:00 IST -> email (checked 09:00-14:00 IST) (the daily writer runs in Claude's cloud: we can't see it).

State: data/watchdog.json (retries per board, failure run ids already reported, alerts already sent).

    python -m ytauto.watchdog            # check + fix + email (needs gh + GH_TOKEN; GMAIL_* for email)
    python -m ytauto.watchdog --dry      # print what it would do
"""
from __future__ import annotations

import argparse
import glob
import html
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

from . import problems, runlog, settings

ROOT = settings.ROOT
STATE = ROOT / "data" / "watchdog.json"
RETRIES = 2
# render failures are handled by check 1 (re-render, then one email), not mailed on the first failure
WATCH = ["clip-queue", "modal-clips", "kaggle-clips", "analytics", "improve", "script-ready", "tts-github",
         "pending-render", "publish", "learn", "picks", "clock", "footage-check", "motion-check", "promote"]


def _gh(*args: str) -> str:
    for attempt in range(3):           # the GitHub API drops connections now and then
        r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=120)
        if not r.returncode:
            return r.stdout
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"gh {' '.join(args[:3])}: {r.stderr.strip()[:200]}")


def _runs(workflow: str | None = None, limit: int = 40) -> list[dict]:
    args = ["run", "list", "-L", str(limit), "--json", "databaseId,number,name,status,conclusion,createdAt,updatedAt,event,url"]
    if workflow:
        args += ["-w", workflow]
    return json.loads(_gh(*args) or "[]")


def _ts(s: str) -> float:
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def _errors(run_id: int, n: int = 4) -> list[str]:
    try:
        log = _gh("run", "view", str(run_id), "--log-failed")
    except Exception as exc:  # noqa: BLE001
        return [f"(log unavailable: {exc})"]
    keep = []
    for line in log.splitlines():
        msg = line.split("Z ", 1)[-1].strip()
        if re.search(r"error|Traceback|failed|Exception|exit code [1-9]", msg, re.I) and "::warning" not in msg \
                and "DeprecationWarning" not in msg and msg not in keep:
            keep.append(msg[:220])
    return keep[-n:] or ["(no error line in the log)"]


def _details(key: str) -> str:
    """The error lines of a failed run for the cloud Claude (it can't open the logs). Only error and code lines: never a viewer's words."""
    m = re.match(r"run:(\d+)$", key)
    run = m.group(1) if m else next((r["databaseId"] for r in _runs("promote.yml" if key.startswith("run:promote") else "render.yml", 20)
                                     if r["conclusion"] == "failure"), None) if key.startswith(("run:", "board:")) else None
    if not run:
        return ""
    try:
        lines = [x.split("Z ", 1)[-1].rstrip() for x in _gh("run", "view", str(run), "--log-failed").splitlines()]
    except Exception:  # noqa: BLE001
        return ""
    return "\n".join([x[:300] for x in lines if re.match(r"\s*File \"|[\w.]*(Error|Exception)\b|##\[error\]|\[hold\]|\[qa\]|Traceback", x)][-40:])


def quota_only(log: str) -> bool:
    """True when every error in a failed run says that YouTube's daily allowance is used up."""
    errs = [m for m in (line.split("Z ", 1)[-1].strip() for line in log.splitlines()) if re.match(r"[\w.]*(Error|Exception)\b", m)]
    return bool(errs) and all("youtube" in e and ("quotaExceeded" in e or "exceeded your" in e) for e in errs)


def quota_wait(created: float, now: float, late: int = 3) -> bool:
    """The allowance comes back at midnight in California (13:30 IST in winter). Until 3 h after that, a run that failed only for it is
    no problem for the owner (2026-12-25: he got a mail one minute before the next run worked); after that it is mailed as before."""
    from zoneinfo import ZoneInfo
    d = datetime.fromtimestamp(created, ZoneInfo("America/Los_Angeles"))
    return now < (d.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)).timestamp() + late * 3600


def learn_again(today: list[dict], now: float) -> bool:
    """28 Dec 2026: the lessons run at 11:30 IST, two hours before the allowance comes back, so on a day it is used up they were lost until
    tomorrow. True once the allowance is back. The new run counts as today's newest, so this starts one run a day at most."""
    last = today[0] if today else None
    return bool(last and last["status"] == "completed" and last["conclusion"] == "failure" and not quota_wait(_ts(last["createdAt"]), now, late=0)
                and quota_only(_gh("run", "view", str(last["databaseId"]), "--log-failed")))


def gate_again(run: str) -> bool:
    """30 Dec 2026: Ubuntu's package servers were down for ten minutes, the merge gate stopped before its self-check and a good improvement lay
    unmerged. True = the check never ran and the branch still ends at that very commit, so the whole gate may start again (3 tries in all).
    A failed self-check is never started again."""
    repo = f"repos/{os.environ['GITHUB_REPOSITORY']}"
    r = json.loads(_gh("api", f"{repo}/actions/runs/{run}"))
    steps = [s for j in json.loads(_gh("api", f"{repo}/actions/runs/{run}/jobs"))["jobs"] for s in j["steps"]]
    if r["run_attempt"] >= 3 or [s["conclusion"] for s in steps if s["name"] == "Self-check"] != ["skipped"]:
        return False
    refs = json.loads(_gh("api", f"{repo}/git/matching-refs/heads/{r['head_branch']}"))
    return any(x["ref"] == f"refs/heads/{r['head_branch']}" and x["object"]["sha"] == r["head_sha"] for x in refs)


def publish_unstarted(run: str) -> bool:
    """30 Dec 2026: a hung package server stopped the publish run before its check. True = the check never ran, so nothing was decided or changed
    and _publish starts it again by itself. A check that ran and failed is always handed over."""
    jobs = json.loads(_gh("api", f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{run}/jobs"))["jobs"]
    return [s["conclusion"] for j in jobs for s in j["steps"] if s["name"] == "Check, then schedule"] == ["skipped"]


def load() -> dict:
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"retries": {}, "reported": [], "alerts": []}


def _cycle_date(now: datetime) -> str:
    return (now - timedelta(hours=14)).strftime("%Y-%m-%d")   # CLAUDE.md: the cycle starts at 20:00 IST


def _released(rel: str, day: str) -> str:
    """The day a board was released (supply.py may name one a few days ahead), as in logs/history.json."""
    try:
        got = json.loads((ROOT / "data" / "supply.json").read_text(encoding="utf-8")).get("released", {}).get(rel)
    except (OSError, ValueError):
        got = None
    return got or day.replace("-", "")


def _held() -> set[str]:
    out = set()
    for f in glob.glob(str(ROOT / "data" / "pending_clips" / "*.json")):
        try:
            out.add(json.loads(Path(f).read_text(encoding="utf-8")).get("storyboard", ""))
        except (OSError, ValueError):
            pass
    return out


def _committed_at(path: str) -> float:
    out = subprocess.run(["git", "log", "-1", "--format=%ct", "--", path], capture_output=True, text=True,
                         cwd=ROOT).stdout.strip()
    return float(out or 0)


def _youtube_token() -> str | None:
    """None when the refresh token still works (or isn't configured here); else Google's error text."""
    import requests
    raw, tok = os.getenv("YOUTUBE_CLIENT_SECRET", ""), os.getenv("YOUTUBE_REFRESH_TOKEN", "")
    if not raw or not tok:
        return None
    try:
        info = json.loads(raw)
        info = info.get("installed") or info.get("web") or info
        r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
            "client_id": info["client_id"], "client_secret": info["client_secret"],
            "refresh_token": tok, "grant_type": "refresh_token"})
    except Exception:  # noqa: BLE001 - a network blip is not a broken login
        return None
    if r.status_code == 200:
        return None
    try:
        err = r.json()
        return f"{err.get('error')}: {err.get('error_description', '')}"[:200]
    except ValueError:
        return None if r.status_code >= 500 else f"HTTP {r.status_code}"


def _publish(st: dict, renders: list[dict], now: float, dry: bool) -> list[str]:
    from . import autopublish
    last = _runs("publish.yml", 10)
    if os.getenv("AUTO_PUBLISH") == "false" or any(r["status"] != "completed" for r in last):
        return []
    # Barbarika, 27 Dec 2026: with the daily allowance used up, hourly tries would all be gone before it comes back at 13:30 IST
    if last and last[0]["conclusion"] == "failure" and quota_wait(_ts(last[0]["createdAt"]), now, late=0) \
            and quota_only(_gh("run", "view", str(last[0]["databaseId"]), "--log-failed")):
        print("[watchdog] publish: YouTube's daily allowance is used up; checked again after the reset")
        return []
    state, out, tries = autopublish.load(), [], st.setdefault("publish", {})
    known = {str(r.get("run")): r for r in state.values()}
    for r in renders:
        run = str(r["databaseId"])
        rec = known.get(run)
        if r["conclusion"] != "success" or now - _ts(r["updatedAt"]) > 48 * 3600 or now - _ts(r["updatedAt"]) < 20 * 60 \
                or (rec and rec["status"] != "unchecked") or tries.get(run, 0) >= 6:
            continue
        names = _gh("api", f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{run}/artifacts", "-q", ".artifacts[].name").split()
        if f"shortslist-{r['number']}" not in names:       # nothing was uploaded in that run
            continue
        out.append(f"publish: render {r['number']} is not decided yet -> checked again")
        if not dry:
            tries[run] = tries.get(run, 0) + 1
            _gh("workflow", "run", "publish.yml", "-f", f"run={run}", "-f", f"number={r['number']}")
        break                                               # one an hour is enough
    return out


def check(dry: bool = False) -> dict:
    st = load()
    st.setdefault("retries", {}), st.setdefault("reported", []), st.setdefault("alerts", [])
    now = time.time()
    ist = datetime.now(settings.TZ)
    actions, alerts = [], []
    renders = _runs("render.yml", 20)
    busy = any(r["status"] != "completed" for r in renders)
    last_render_end = max((_ts(r["updatedAt"]) for r in renders), default=0)
    held = _held()

    # 1. dated boards that never became a video
    for path in sorted(glob.glob(str(ROOT / "boards" / "20??-??-??.json"))):
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        day = Path(path).stem
        if (ist.date() - datetime.strptime(day, "%Y-%m-%d").date()).days > 3:
            continue
        try:
            board = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            alerts.append((f"board:{rel}:json", f"{rel} is not valid JSON ({exc}); it can never render."))
            continue
        if board.get("preview") or (runlog.already_made(board.get("topic"), _released(rel, day) if board.get("remake") else "")) or rel in held:
            continue
        if now - _committed_at(rel) < 40 * 60:
            continue                       # just pushed: script-ready starts its render
        if busy:
            continue                       # a render is running or queued (maybe this one): look next hour
        rec = st["retries"].get(rel, {"n": 0, "at": 0})
        if now - max(rec["at"], last_render_end) < 30 * 60:
            continue
        if rec["n"] < RETRIES:
            actions.append(f"render {rel} (retry {rec['n'] + 1}/{RETRIES}: no video, not held, no render running)")
            if not dry:
                _gh("workflow", "run", "render.yml", "-f", f"storyboard={rel}", "-f", "voice=tts")
                st["retries"][rel] = {"n": rec["n"] + 1, "at": now}
                busy = True                # one render at a time (render.yml's concurrency group)
        else:
            last = next((r for r in renders if r["conclusion"] == "failure"), None)
            errs = _errors(last["databaseId"]) if last else []
            alerts.append((f"board:{rel}:gaveup",
                           f"<b>{html.escape(board.get('topic', rel))}</b> ({rel}) still has no video after {RETRIES} "
                           f"automatic re-renders.<br>Last failed render: "
                           f"{last['url'] if last else '-'}<br><code>{'<br>'.join(map(html.escape, errs))}</code>"))

    # 2. failed workflow runs (new ones only)
    recent = _runs(None, 80)
    promote_ok = max((_ts(r["createdAt"]) for r in recent if r["name"] == "promote" and r["conclusion"] == "success"), default=0)
    learn_ok = max((_ts(r["createdAt"]) for r in recent if r["name"] == "learn" and r["conclusion"] == "success"), default=0)
    publish_ok = max((_ts(r["createdAt"]) for r in recent if r["name"] == "publish" and r["conclusion"] == "success"), default=0)
    for r in recent:
        if r["conclusion"] != "failure" or r["name"] not in WATCH or now - _ts(r["createdAt"]) > 24 * 3600:
            continue
        if str(r["databaseId"]) in st["reported"]:
            continue
        if r["name"] == "promote" and _ts(r["createdAt"]) < promote_ok:   # a later run worked: already fixed
            continue
        if r["name"] == "improve":
            try:
                if gate_again(str(r["databaseId"])):
                    actions.append(f"improve {r['databaseId']}: stopped before its self-check -> started again")
                    if not dry:
                        _gh("api", "-X", "POST", f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{r['databaseId']}/rerun-failed-jobs")
                    continue               # not marked as reported: handed over if the third try fails too
            except Exception as exc:  # noqa: BLE001 - can't tell: report it as before
                print(f"[watchdog] improve {r['databaseId']}: not started again: {str(exc)[:200]}")
        if r["name"] == "publish" and (now - _ts(r["createdAt"]) < 3 * 3600 or _ts(r["createdAt"]) < publish_ok):
            try:
                if publish_unstarted(str(r["databaseId"])):
                    print(f"[watchdog] publish {r['databaseId']}: stopped before its check; it is started again by itself")
                    continue               # not marked as reported: handed over if no later run gets through within 3 h
            except Exception as exc:  # noqa: BLE001 - can't tell: report it as before
                print(f"[watchdog] publish {r['databaseId']}: {str(exc)[:200]}")
        # promote runs every hour: one mail a day, not one per failed run
        key = f"run:promote:{r['createdAt'][:10]}" if r["name"] == "promote" else f"run:{r['databaseId']}"
        if key in [k for k, _ in alerts]:
            st["reported"].append(str(r["databaseId"]))
            continue
        if r["name"] in ("promote", "publish", "learn") and (quota_wait(_ts(r["createdAt"]), now)
                                                             or (r["name"] == "learn" and _ts(r["createdAt"]) < learn_ok)):
            try:
                if quota_only(_gh("run", "view", str(r["databaseId"]), "--log-failed")):
                    print(f"[watchdog] {r['name']} {r['databaseId']}: YouTube's daily allowance is used up; looking again after the reset")
                    continue               # not marked as reported: mailed later if no run works after the reset
            except Exception:  # noqa: BLE001 - no log: report it as before
                pass
        errs = _errors(r["databaseId"])
        alerts.append((key,
                       f"<b>{html.escape(r['name'])}</b> failed {r['createdAt'][:16].replace('T', ' ')} UTC "
                       f"({r['url']})<br><code>{'<br>'.join(map(html.escape, errs))}</code>"))
        st["reported"].append(str(r["databaseId"]))

    # 3. dead chains
    if held:
        pr = _runs("pendingrender.yml", 5)
        if not any(p["status"] != "completed" for p in pr) and \
                now - max((_ts(p["createdAt"]) for p in pr), default=0) > 90 * 60:
            actions.append("pending-render: no check for 90+ min while boards are held -> started one")
            if not dry:
                _gh("workflow", "run", "pendingrender.yml")

    # 3b. the Charon voice is down for days (owner 2026-12-22: no other voice stands in, so videos wait): tell him once
    for f in glob.glob(str(ROOT / "data" / "pending_clips" / "*.json")):
        try:
            h = json.loads(Path(f).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        stem = Path(f).stem
        dated = re.match(r"\d{4}-\d\d-\d\d$", stem)
        if "Charon voice:" in h.get("why", "") and dated and \
                (ist.date() - datetime.strptime(stem, "%Y-%m-%d").date()).days >= 3:
            alerts.append((f"voice:{stem}", f"{html.escape(h['storyboard'])} is still {html.escape(h['why'])}. "
                                                    "It is not published in another voice; the voice service needs a look."))

    # 3c. a video held because the free AI pictures ran out (2026-12-25 Matsya: far-away scripts had used them)
    for f in glob.glob(str(ROOT / "data" / "pending_clips" / "*.json")):
        try:
            h = json.loads(Path(f).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if "AI images" in h.get("why", ""):
            alerts.append((f"pictures:{Path(f).stem}:{int(h.get('not_before') or 0)}", f"{html.escape(h['storyboard'])} is held: "
                           f"{html.escape(h['why'])}. It tries again by itself after the reset. Make that try succeed: find what used the "
                           "free pictures, or put checked real photos (exact Commons files) in place of plain AI stills."))

    # 4. the daily writer (Claude cloud routine) left no board for last night's cycle
    if 9 <= ist.hour < 14:
        cyc = _cycle_date(ist)             # 09:00-14:00 IST: last night's cycle (the date formula rolls over at 14:00)
        if not (ROOT / "boards" / f"{cyc}.json").exists():
            alerts.append((f"daily:{cyc}", f"No script for the {cyc} cycle: the daily writer (Claude routine, 20:00 IST "
                                           f"onwards) didn't release or write a board. Check the routine's runs on "
                                           f"claude.ai/code; the queue has {len(glob.glob(str(ROOT / 'boards/queue/*.json')))} scripts."))

    # 7. publishing without the owner (2026-12-24): a finished render whose check never ran, or could not look at the pictures
    try:
        actions += _publish(st, renders, now, dry)
    except Exception as exc:  # noqa: BLE001 - the other checks still count
        print(f"[watchdog] publish check skipped: {str(exc)[:200]}")
    # 8. the daily lessons, when the 11:30 clock missed
    try:
        today = [r for r in _runs("learn.yml", 5) if datetime.fromtimestamp(_ts(r["createdAt"]), settings.TZ).date() == ist.date()]
        if ist.hour >= 12 and not today:
            actions.append("learn: no lessons run today -> started one")
            if not dry:
                _gh("workflow", "run", "learn.yml")
        elif learn_again(today, now):
            actions.append("learn: YouTube's daily allowance is back -> today's lessons are made now")
            if not dry:
                _gh("workflow", "run", "learn.yml")
        from . import picks
        if picks.due(ist) and not any(r["status"] != "completed" for r in _runs("picks.yml", 3)):
            actions.append("picks: today's topic mail was not sent -> started it")
            if not dry:
                _gh("workflow", "run", "picks.yml")
    except Exception as exc:  # noqa: BLE001
        print(f"[watchdog] lessons check skipped: {str(exc)[:200]}")

    first = not STATE.exists()
    # 5. credentials that fail only at the END of an hour-long render: the YouTube refresh token (revoked/expired ->
    # every upload fails) -- checked by a plain token refresh, no upload
    yt = _youtube_token()
    if yt:
        alerts.append((f"youtube:{yt[:40]}", f"<b>YouTube login is broken</b>: {html.escape(yt)}. Every upload will fail "
                                             "until it's renewed: run <code>python -m ytauto.uploader login</code> and put "
                                             "the new YOUTUBE_REFRESH_TOKEN in the repo secrets."))

    # 6. Modal spend near the owner's cap (past it, clips stop until he says yes)
    try:
        led = json.loads((ROOT / "data" / "modal_ledger.json").read_text(encoding="utf-8"))
        month = datetime.now(settings.TZ).strftime("%Y-%m")
        usd, cap = float(led.get(month, {}).get("usd", 0)), float(os.getenv("MODAL_BUDGET_USD") or 20.4)
        for frac in (0.8, 1.0):
            if usd >= frac * cap:
                alerts.append((f"modal:{month}:{frac}", f"Modal clip spend this month: <b>about ₹{usd * 93:,.0f} of the ₹{cap * 93:,.0f} "
                                                        f"cap ({usd / cap:.0%})</b>."
                               + (" Clips have STOPPED for due videos until you allow more (reply with a new cap)."
                                  if frac == 1.0 else " At the cap, AI clips stop until you allow more.")))
    except (OSError, ValueError):
        pass

    new = [(k, body) for k, body in alerts if k not in st["alerts"]]
    if first and new:   # the first run only records what was already broken (summarised in the report, not mailed)
        print(f"[watchdog] first run: {len(new)} existing problems recorded, not mailed")
        st["alerts"] += [k for k, _ in new]
        new = []
    st["publish"] = dict(list(st.get("publish", {}).items())[-30:])
    st["reported"] = st["reported"][-300:]
    st["alerts"] = (st["alerts"] + [k for k, _ in new])[-300:]
    # owner 2026-12-25: what needs Claude goes to the cloud Claude (ytauto/problems.py); he is mailed only what he alone can do
    rerun, late = problems.follow_up(st, now)
    claude, new = problems.split(new, st["fixes"], now)
    if not dry:
        problems.hand_over(claude, now, _details)
        for wf in rerun:
            _gh("workflow", "run", wf)
    actions += [f"{wf}: started again after the cloud Claude's repair" for wf in rerun]
    for k, body in claude:
        print(f"[watchdog] TO CLOUD CLAUDE {k}: {re.sub('<[^>]+>', ' ', body)[:300]}")
    new += late
    if actions:   # no timestamp in the file: an unchanged state makes no commit
        st["last_actions"] = [f"{datetime.now(settings.TZ):%Y-%m-%d %H:%M} IST {a}" for a in actions]
    for a in actions:
        print(f"[watchdog] FIX: {a}")
    for k, body in new:
        print(f"[watchdog] ALERT {k}: {re.sub('<[^>]+>', ' ', body)[:300]}")
    if new and not dry and os.getenv("GMAIL_USER") and os.getenv("WATCHDOG_EMAIL", "true") != "false":
        from . import notify
        notify.send(f"🛠️ YT robot: {len(new)} problem{'s' if len(new) > 1 else ''} that need{'s' if len(new) == 1 else ''} you",
                    "<p>The robot and the cloud Claude fix what they can by themselves. These are left:</p>"
                    + "".join(f"<p>{b}</p>" for _, b in new)
                    + (f"<p>Fixed by itself this hour: {html.escape('; '.join(actions))}</p>" if actions else ""))
    if not dry:
        STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    if not actions and not new:
        print("[watchdog] nothing new to fix or report")
    return st


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    check(ap.parse_args().dry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
