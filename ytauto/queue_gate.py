"""Checked merge of scripts written in the cloud (owner 2026-12-25: "automate everything from now").

    python -m ytauto.queue_gate <branch>       # queuemerge.yml, on every push to a claude/* branch

The cloud script writer may only push to its own claude/* branch; until today each script was merged by hand. This runs MAIN's
own checks on the branch's scripts and copies only those that pass. Nothing else of a branch is taken: never code that runs,
workflows, checks, dated boards or settings. A refused script keeps its reasons in data/queue_gate.json: the writer repairs it.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import requests

from . import settings

ROOT, LOG = settings.ROOT, settings.ROOT / "data" / "queue_gate.json"
SCRIPT = re.compile(r"boards/queue/[a-z0-9-]+\.json")
PHOTOS = .35
MUST = ("'...' on", "hedges (", "no humble", "AI lingam", "'this is not a made-up story'", 'put the word "Telugu"', "first proof scene",
        "can't follow", "shorts: write 4", "labels in Telugu script", "old pure-Telugu", "on-screen labels on under")


def _git(*a: str) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True).stdout


def photo_problems(board: dict, exists=None) -> list[str]:
    """Every photo names one exact Commons file, and that file is really there."""
    shots = [s for b in board["beats"] for s in b.get("shots") or []]
    # side-by-side pictures too: "Vijayanagara gold coin" had shown a foreign coin, "torch light" a statue's fist (2027-01-02)
    shots += [v for b in board["beats"] for v in ((b.get("scene") or {}).get("split") or {}).values() if isinstance(v, dict)]
    loose = [s["search"] for s in shots if s.get("search") and not s["search"].startswith("File:") and not s.get("footage") and not s.get("prompt")
             and not s.get("still")]
    names = sorted({s["search"].split("#")[0] for s in shots if str(s.get("search", "")).startswith("File:")})
    gone = (exists or missing)(names) if names else []
    return [f"photo without an exact file name: {x}" for x in loose[:6]] + [f"photo not on Commons, under 500 x 440, or its licence is not public domain / CC0 / CC BY / CC BY-SA: {x}" for x in gone[:6]]


def missing(names: list[str]) -> list[str]:
    from motion.pipeline import archive
    out = []
    for k in range(0, len(names), 40):
        r = archive._get("https://commons.wikimedia.org/w/api.php",   # waits and asks again when Commons says 429
                         params={"action": "query", "format": "json", "formatversion": 2, "prop": "imageinfo", "iiprop": "size|extmetadata",
                                 "iiextmetadatafilter": "LicenseShortName",
                                 "titles": "|".join(names[k:k + 40])})
        r.raise_for_status()
        for p in r.json()["query"]["pages"]:
            size = (p.get("imageinfo") or [{}])[0]      # too small = the render swaps it for another picture (Indus, 2027-01-01)
            lic = ((size.get("extmetadata") or {}).get("LicenseShortName") or {}).get("value", "")
            if p.get("missing") or size and (size["width"] < 500 or size["height"] < 440 or not archive.licence_ok(lic, isro=True)):
                out.append(p["title"])
    return out


def check(path: Path) -> list[str]:
    """Why this script may not join the queue; [] = fine."""
    r = subprocess.run([sys.executable, "-m", "ytauto.writer", str(path)], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if r.returncode or not r.stdout.startswith("OK"):
        return [(r.stdout or r.stderr).strip()[-600:]]
    board = json.loads(path.read_text(encoding="utf-8"))
    bad = [w[9:300] for w in r.stdout.splitlines() if w.startswith("warning:") and any(m in w for m in MUST)]
    if board.get("queue_order") is None or board.get("clip_board") is None:
        bad.append("queue_order or clip_board is missing")
    shots = [s for b in board["beats"] for s in b.get("shots") or []]
    real = sum(bool(s.get("search") or s.get("footage")) and not s.get("still") and not s.get("prompt") for s in shots)
    if board.get("remake") and real < PHOTOS * len(shots):
        bad.append(f"only {real} of {len(shots)} shots are real photos or footage (35% needed)")
    bad += photo_problems(board)
    if board.get("remake"):
        from . import clip_status
        have, want = clip_status.count(path)
        if have < want:
            bad.append(f"only {have} of {want} made clips still fit: put the clip shots back in their old beat number, unchanged")
    sys.path.insert(0, str(ROOT / "research"))
    import quote_check
    n = quote_check.main(str(path))
    if n["CHECK"]:
        bad.append(f"{n['CHECK']} quotes do not stand word for word on their pages (python research/quote_check.py {path.stem})")
    if n["UNREADABLE"] > .2 * max(sum(n.values()), 1):
        bad.append(f"{n['UNREADABLE']} quotes stand on pages no program can open: use readable sources")
    return bad


def main(branch: str) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ref, log = f"origin/{branch}", json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    files = [f for f in _git("diff", "--name-only", "--diff-filter=AM", f"origin/main...{ref}").splitlines() if SCRIPT.fullmatch(f)]
    passed = []
    for f in files:
        sha = _git("rev-parse", f"{ref}:{f}").strip()
        # started by hand = a refused script is judged again: its pages may answer now (2026-12-31)
        if any(x["sha"] == sha and (x["result"] == "merged" or os.environ.get("GITHUB_EVENT_NAME") != "workflow_dispatch") for x in log):
            continue                         # judged already
        old = (ROOT / f).read_bytes() if (ROOT / f).exists() else None
        if old is not None and _git("log", "-1", "--format=%ct", "origin/main", "--", f) > _git("log", "-1", "--format=%ct", ref, "--", f):
            continue                         # main has a newer version: never go back
        (ROOT / f).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / f).write_bytes(subprocess.run(["git", "show", f"{ref}:{f}"], cwd=ROOT, capture_output=True, check=True).stdout)
        try:
            bad = check(ROOT / f)
        except Exception as exc:  # noqa: BLE001 - a check that could not run is not a pass
            print(f"::warning::{f}: the check itself failed, tried again at the next push: {exc}")
            bad, sha = [f"check could not run: {str(exc)[:200]}"], ""
        if bad:
            (ROOT / f).write_bytes(old) if old is not None else (ROOT / f).unlink()
        else:
            passed.append(f)
            (ROOT / "boards" / "remake" / Path(f).name).unlink(missing_ok=True)
        log.append({"at": datetime.now(settings.TZ).isoformat(timespec="minutes"), "file": f, "branch": branch, "sha": sha,
                    "result": "refused" if bad else "merged", "problems": bad})
        print(f, "REFUSED: " + " | ".join(bad) if bad else "MERGED")
    if files:
        LOG.write_text(json.dumps(log[-40:], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(passed)} script(s) taken from {branch}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
