"""Problems the watchdog can't fix go to a cloud Claude, not to the owner (owner 2026-12-25: "if there is any issue that needs Claude,
send that to the cloud Claude so that it can solve").

watchdog.py writes them to data/problems/open.json; that push wakes the routine "Telugu YT: problem fixer". It repairs the cause on an
improve/<date>-publish-fix-<word> branch (improve.yml checks and merges it) and answers in data/problems/answers.json:
    {"<id>": {"status": "fixed" | "wait" | "owner", "did": "one plain English sentence", "at": <unix time>, "rerun": "promote"}}
The next watchdog starts `rerun` again. The owner gets a mail only for "owner" (login, money, an account), for a problem that is still
open after 12 h, and for one that came back after two repairs.
"""

from __future__ import annotations

import html
import json
import re

from . import settings

DIR = settings.ROOT / "data" / "problems"
OPEN, ANSWERS = DIR / "open.json", DIR / "answers.json"
OWNER_ONLY = ("youtube:", "modal:")   # his login, his money
TRIES, WAIT_S, KEEP_S = 2, 12 * 3600, 7 * 86400
RERUN = {"clip-queue": "clipqueue.yml", "kaggle-clips": "kaggleclips.yml", "promote": "promote.yml", "learn": "learn.yml",
         "analytics": "analytics.yml", "pending-render": "pendingrender.yml"}      # nothing that spends or publishes


def _load(p, default):
    try:
        got = json.loads(p.read_text(encoding="utf-8"))
        return got if isinstance(got, type(default)) else default
    except (OSError, ValueError):
        return default


def family(key: str, body: str) -> str:
    """The same problem on another day or in another run."""
    name = re.search(r"<b>(.*?)</b>", body)
    return f"run:{name.group(1)}" if key.startswith("run:") and name else re.sub(r":\d{9,}[\d.]*$", "", key)


def split(new: list[tuple[str, str]], fixes: dict[str, list[float]], now: float) -> tuple[list, list]:
    """(for the cloud Claude, for the owner)"""
    claude, owner = [], []
    for key, body in new:
        again = [t for t in fixes.get(family(key, body), []) if now - t < KEEP_S]
        (owner if key.startswith(OWNER_ONLY) or len(again) >= TRIES else claude).append((key, body))
    return claude, owner


def hand_over(new: list[tuple[str, str]], now: float, details=lambda key: "") -> None:
    """Written only when there is a new problem: every change of the file wakes the cloud Claude."""
    if not new:
        return
    rows = [p for p in _load(OPEN, []) if now - p["at"] < KEEP_S and p["id"] not in [k for k, _ in new]]
    for key, body in new:
        rows.append({"id": key, "family": family(key, body), "at": int(now), "what": html.unescape(re.sub(r"<[^>]+>", " ", body))[:1500],
                     "errors": details(key)[:5000]})
    DIR.mkdir(parents=True, exist_ok=True)
    OPEN.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def follow_up(st: dict, now: float) -> tuple[list[str], list[tuple[str, str]]]:
    """(workflow files to start again, problems for the owner). Every answer is used once."""
    seen, fixes = st.setdefault("answered", []), st.setdefault("fixes", {})
    answers, rerun, owner = _load(ANSWERS, {}), [], []
    for p in _load(OPEN, []):
        tag = f"{p['id']}@{p['at']}"
        a = answers.get(p["id"])
        try:                           # an answer to the same problem last week is no answer now
            a = a if isinstance(a, dict) and float(a.get("at") or 0) >= p["at"] else {}
        except (TypeError, ValueError):
            a = {}
        if tag in seen:
            continue
        did = str(a.get("did", ""))[:400]
        if a.get("status") == "fixed":
            fixes[p["family"]] = [t for t in fixes.get(p["family"], []) if now - t < KEEP_S] + [now]
            if RERUN.get(a.get("rerun")):
                rerun.append(RERUN[a["rerun"]])
            m = re.match(r"board:(.+):gaveup$", p["id"])
            if m:                      # two fresh tries for the repaired script
                st.get("retries", {}).pop(m.group(1), None)
            if p["id"] in st.get("alerts", []):
                st["alerts"].remove(p["id"])            # if it comes back it is a new problem
        elif a.get("status") == "owner":
            owner.append((p["id"], f"<b>Only you can do this:</b> {html.escape(did)}<br>{html.escape(p['what'][:400])}"))
        elif a.get("status") != "wait" and now - p["at"] > WAIT_S:
            owner.append((p["id"], f"The cloud Claude has not solved this in 12 hours:<br>{html.escape(p['what'][:600])}"))
        elif a.get("status") != "wait":
            continue
        seen.append(tag)
    st["answered"] = seen[-200:]
    return sorted(set(rerun)), owner
