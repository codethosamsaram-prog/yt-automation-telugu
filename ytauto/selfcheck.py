"""Safety check for the improver's changes (owner 2026-12-16: the loop changes code by itself, so it must not break).

    python -m ytauto.selfcheck        # exit 0 = safe to merge into main
Runs in .github/workflows/improve.yml on every improve/** branch. Cheap: no render, no GPU, no image quota.
  1. every ytauto/ and motion/pipeline/ module compiles and imports
  2. the critic scores a synthetic render (all targets computed, report written)
  3. the reference boards still validate with the current writer rules (the audited Lepakshi board)
  4. the hard rules are still in place (raw voice never published, proof table, publish check)
Real quality is judged after merge: the next render's critic score vs logs/critic/history.jsonl.
"""

from __future__ import annotations

import compileall
import importlib
import json
import pkgutil
import re
import sys
import tempfile
from pathlib import Path

from . import settings

ROOT = settings.ROOT
REFERENCE_BOARDS = ["boards/2026-12-14.json"]


def _synthetic(tmp: Path) -> None:
    (tmp / "qa").mkdir()
    scenes, beats = [], []
    for i in range(100):
        if i and i % 18 == 0:
            scenes.append({"type": "chapter", "durationInFrames": 36})
        if i % 7 == 3:
            scenes.append({"type": "map", "beat": i, "durationInFrames": 210})
            beats.append({"narration": "x", "chapter": i // 18})
            continue
        sh = [{"from": 0, "photo": {"src": "a.jpg", **({"video": "c.mp4"} if i % 4 == 0 else {})}},
              {"from": 100, "photo": {"src": "b.jpg"}}]
        scenes.append({"type": "story", "beat": i, "durationInFrames": 200, "shots": sh})
        beats.append({"narration": "x", "chapter": i // 18, "shots": [{"clip": {}}]})
    (tmp / "motion.props.json").write_text(json.dumps({"fps": 30, "transitionFrames": 12, "scenes": scenes}))
    (tmp / "storyboard.built.json").write_text(json.dumps({"topic": "selfcheck", "chapters": ["a"] * 6, "beats": beats}))
    (tmp / "qa" / "report.json").write_text(json.dumps({"duration": 690, "checks": {"x": {"pass": True}}}))


def _start_job_problems(tmp: Path) -> list[str]:
    """tools/start_job.sh tries again after a GitHub error, and never starts the same job twice (a pretend `gh`)."""
    import os
    import shutil
    import subprocess
    bash = shutil.which("bash")
    if not bash or "system32" in bash.lower():   # Windows' own bash is WSL: the cloud gate runs this test
        return []
    d = tmp / "start_job"
    d.mkdir(parents=True, exist_ok=True)
    gh = d / "gh"
    gh.write_text('#!/usr/bin/env bash\ncd "$(dirname "$0")"\n'
                  'if [ "$2" = list ]; then echo "$LISTED"; exit 0; fi\n'
                  'echo x >> starts\n[ "$(wc -l < starts)" -ge "$WORKS_AT" ]\n', encoding="utf-8", newline="\n")
    gh.chmod(0o755)
    script, bad = Path(__file__).resolve().parent.parent / "tools" / "start_job.sh", []
    for name, works_at, listed, code, starts in (("starts at once", 1, 0, 0, 1), ("starts at the third try", 3, 0, 0, 3),
                                                 ("an error, but it did start", 9, 1, 0, 1), ("never starts", 9, 0, 1, 4)):
        (d / "starts").unlink(missing_ok=True)
        env = {**os.environ, "PATH": f"{d}{os.pathsep}{os.environ['PATH']}", "START_JOB_WAIT": "0",
               "WORKS_AT": str(works_at), "LISTED": str(listed)}
        r = subprocess.run([bash, script.as_posix(), "x.yml"], env=env, capture_output=True, timeout=60)
        n = len((d / "starts").read_text().split()) if (d / "starts").exists() else 0
        if (r.returncode, n) != (code, starts):
            bad.append(f"tools/start_job.sh, {name}: exit {r.returncode} after {n} starts, expected {code} after {starts}")
    return bad


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    bad: list[str] = []

    for d in ("ytauto", "motion/pipeline"):
        if not compileall.compile_dir(str(ROOT / d), quiet=1):
            bad.append(f"{d}: does not compile")
    skip = {"ytauto.recorder"}   # needs a desktop audio device
    for m in pkgutil.iter_modules([str(ROOT / "ytauto")]):
        name = f"ytauto.{m.name}"
        if name in skip:
            continue
        try:
            importlib.import_module(name)
        except Exception as exc:  # noqa: BLE001
            bad.append(f"import {name}: {type(exc).__name__}: {str(exc)[:160]}")

    from . import critic
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _synthetic(tmp)
        critic.O, critic.OUT = tmp, tmp / "critic"
        import os
        key = os.environ.pop("GEMINI_API_KEY", None)
        try:
            critic.render()
            rep = json.loads((tmp / "critic" / "latest.json").read_text(encoding="utf-8"))
            missing = [k for k in critic.WEIGHTS if k not in rep["metrics"]]
            if missing:
                bad.append(f"critic: targets not computed {missing}")
        except Exception as exc:  # noqa: BLE001
            bad.append(f"critic: {type(exc).__name__}: {exc}")
        finally:
            if key:
                os.environ["GEMINI_API_KEY"] = key

    from . import writer
    for b in REFERENCE_BOARDS:
        try:
            writer.load(ROOT / b, None, check_history=False)
        except BaseException as exc:  # noqa: BLE001 - SystemExit too
            bad.append(f"{b} no longer validates: {str(exc)[:300]}")

    text = lambda p: (ROOT / p).read_text(encoding="utf-8", errors="ignore")  # noqa: E731
    if "--voice-change" not in text(".github/workflows/render.yml"):
        bad.append("render.yml lost the voice change: the owner's raw voice must never be published")
    if "if len(sb.claims) < 15" not in text("ytauto/writer.py"):
        bad.append("writer.py lost the 15-claim proof rule")
    yml = text(".github/workflows/render.yml")
    if "publish.yml" not in yml or "ytauto.notify review" not in yml:
        bad.append("render.yml lost the publish check or its off switch, the review email")
    from datetime import datetime, timezone
    from ytauto import growth as _gr
    from ytauto.autopublish import playlist_later as _pl
    _add, _seen = _gr.add_to_playlist, []
    with tempfile.TemporaryDirectory() as _d:      # 2026-12-27: a playlist the render missed is filled in at publishing, one it has is left alone
        try:
            _gr.add_to_playlist = lambda yt, vid, board, log: _seen.append((vid, board["category"])) or "P"
            _none = _pl(None, Path(_d), {"playlist": None}, "v0")
            (Path(_d) / "output").mkdir()
            (Path(_d) / "output" / "storyboard.built.json").write_text('{"category": "mahabharata"}', encoding="utf-8")
            if _none is not None or _pl(None, Path(_d), {"playlist": "X"}, "v1") != "X" or _pl(None, Path(_d), {"playlist": None}, "v2") != "P" or _seen != [("v2", "mahabharata")]:
                bad.append("autopublish.playlist_later: a missed playlist is not filled in, or one is added twice")
        finally:
            _gr.add_to_playlist = _add
    from ytauto import autopublish as ap   # publishing without the owner (2026-12-24): right hours, never on top of another video
    full, sh = ap.plan(4, [datetime(2026, 12, 25, 12, 30, tzinfo=timezone.utc)], datetime(2026, 12, 25, 4, 0, tzinfo=timezone.utc))
    if [f"{t:%d %H:%M}" for t in (full, *sh)] != ["26 18:00", "26 19:30", "26 21:00", "27 13:00", "27 16:00"]:
        bad.append(f"autopublish.plan gives wrong times: {full} {sh}")
    _u = {"a": {"status": "scheduled", "publish_at": "2026-12-28T18:00:00+05:30"}, "b": {"status": "scheduled", "publish_at": "2026-12-27T18:00:00+05:30"},
          "c": {"status": "failed"}, "d": {"status": "published", "publish_at": "2026-12-25T18:00:00+05:30"}}
    if ap.next_up(_u, datetime(2026, 12, 26, 9, 0, tzinfo=timezone.utc)) != "b" or ap.next_up({"c": _u["c"]}, datetime(2026, 12, 26, 9, 0, tzinfo=timezone.utc)):
        bad.append("autopublish.next_up: an empty day would not get the next finished video")
    _m = ap.connect_html("FULL", {"title": "క | Test Telugu", "shorts": ["s1", "s2"], "shorts_at": ["2026-12-25T19:30:00+05:30"] * 2}, {})
    if "youtu.be/FULL" not in _m or any(f"studio.youtube.com/video/{s}/edit" not in _m for s in ("s1", "s2")):
        bad.append("autopublish.connect_html: the publish mail lost a link")
    from datetime import timedelta as _td
    from ytauto import gemini_tts as _gt    # the free voice: ~10 requests a day, so a video must stay near 5
    _b = {"beats": [{"chapter": f"c{k // 4}", "narration": f"{k:03d}" + "x" * 497} for k in range(20)]}
    _p, _o = _gt.passages(_b), _gt.passages(_b, packed=False)
    if len(_p) != 5 or len(_o) != 5 or len(_p[0]) != 4 or any(sum(len(t) for _, t in p) > _gt.PASSAGE_CHARS for p in _p) \
            or [n for p in _p for n, _ in p] != [f"beat_{k:02d}" for k in range(20)] \
            or len(_gt.passages({"beats": [{**x, "narration": x["narration"][:300]} for x in _b["beats"]]})) != 3:
        bad.append("gemini_tts.passages: a video needs more voice requests than planned, or a line is lost")
    _c = {"F": {"status": "published", "publish_at": "2026-12-25T18:00:00+05:30", "shorts": ["a", "b"],
                "shorts_at": ["2026-12-25T19:30:00+05:30", "2026-12-26T13:00:00+05:30"]}}
    if ap.to_connect(_c, [], datetime(2026, 12, 25, 16, 0, tzinfo=timezone.utc)) != [("a", "F")] or ap.to_connect(_c, ["a"], datetime(2026, 12, 25, 16, 0, tzinfo=timezone.utc)):
        bad.append("autopublish.to_connect lists the wrong Shorts")
    from ytauto import report as _rp     # the growth worker's ideas for the owner reach his mail once
    if _rp.for_owner("- `For the owner:` do A\n**For the owner:** do B\n`For the manager`: C\nwords For the owner: no", ["do B"]) != ["do A"]:
        bad.append("report.for_owner loses or repeats an idea")
    from ytauto import cta as _cta        # owner 2026-12-25: ask people to share it in their stories; nothing else may move
    _bd = {"topic": "t", "beats": [{"narration": f"n{i}", "chapter": 0} for i in range(6)], "shorts": [{"from": 4, "to": 5}],
           "more_shorts": [{"from": 0, "to": 1}, {"from": 3, "to": 4}], "claims": [{"beats": [1, 4]}]}
    _bd["beats"][2]["cta"] = True
    if _cta.share(_bd) != 3 or _cta.share(_bd) is not None or _bd["shorts"] != [{"from": 5, "to": 6}] \
            or _bd["more_shorts"] != [{"from": 0, "to": 1}, {"from": 4, "to": 5}] or _bd["claims"][0]["beats"] != [1, 5] \
            or _bd["beats"][5]["seed_beat"] != 4 or not _cta.has_share(_bd):
        bad.append("cta.share: the share line is missing, doubled, or moves a Short, a proof or a clip")
    from ytauto import problems as _pb   # owner 2026-12-25: what needs Claude goes to the cloud Claude, not to him
    import tempfile as _tf
    from pathlib import Path as _P
    _keep = _pb.OPEN, _pb.ANSWERS, _pb.DIR
    with _tf.TemporaryDirectory() as _d:
        _pb.DIR, _pb.OPEN, _pb.ANSWERS = _P(_d), _P(_d) / "open.json", _P(_d) / "answers.json"
        _new = [("run:123456789", "<b>promote</b> failed"), ("youtube:expired", "login")]
        _c, _o = _pb.split(_new, {}, 1000.0)
        _pb.hand_over(_c, 1000.0)
        _st = {"alerts": ["run:123456789"]}
        _r0 = _pb.follow_up(_st, 2000.0)
        _pb.ANSWERS.write_text('{"run:123456789": {"status": "fixed", "did": "old", "at": 1}}', encoding="utf-8")
        _r0 = _r0 if _pb.follow_up(_st, 2500.0) == ([], []) else None
        _pb.ANSWERS.write_text('{"run:123456789": {"status": "fixed", "did": "x", "at": 2600, "rerun": "promote"}}', encoding="utf-8")
        _r1, _r2 = _pb.follow_up(_st, 3000.0), _pb.follow_up(_st, 3000.0 + _pb.WAIT_S * 2)
        _back = _pb.split([("run:987654321", "<b>promote</b> failed")], {"run:promote": [1.0, 2.0]}, 3000.0)
        _pb.hand_over([("pictures:x:1798243800", "held")], 5000.0)
        _late = _pb.follow_up(_st, 5000.0 + _pb.WAIT_S + 1)[1]
        if [k for k, _ in _c] != ["run:123456789"] or [k for k, _ in _o] != ["youtube:expired"] or _r0 != ([], []) or _r1 != (["promote.yml"], []) \
                or _r2 != ([], []) or _back[0] or len(_late) != 1 or _st["alerts"]:
            bad.append("problems: a problem is lost, repaired twice or never reaches the owner")
    _pb.OPEN, _pb.ANSWERS, _pb.DIR = _keep
    if not all((_pb.settings.ROOT / ".github" / "workflows" / f).exists() for f in _pb.RERUN.values()):
        bad.append("problems.RERUN names a workflow that does not exist")
    from ytauto import topic_model as _tm
    if [_tm.allowance(6500, datetime(2026, 12, 27, h, 5, tzinfo=timezone.utc)) for h in (4, 5, 7, 8, 12)] != [1500, 6500, 6500, 1500, 1500] or _tm.allowance(300) != 300:
        bad.append("topic_model.allowance: a study may take YouTube's daily allowance away from publishing")
    from ytauto import watchdog as _wd   # 2026-12-25: a used-up YouTube allowance is mailed only if it lasts past the reset
    _q1 = 'x\t2026-12-25T07:12:20.3Z googleapiclient.errors.HttpError: <HttpError 403 when requesting https://youtube.googleapis.com/x returned "you have exceeded your quota">'
    _t0 = datetime(2026, 12, 25, 7, 11, tzinfo=timezone.utc).timestamp()
    if not _wd.quota_only(_q1) or _wd.quota_only(_q1 + "\nx\t2026-12-25T07:12:21.3Z KeyError: 'a'") or _wd.quota_only("") \
            or not _wd.quota_wait(_t0, _t0 + 3600) or _wd.quota_wait(_t0, _t0 + 4 * 3600):
        bad.append("watchdog: hides a real promote failure, or mails a used-up daily allowance")
    _runs, _gh, _calls = _wd._runs, _wd._gh, []
    try:      # 2026-12-27: a publish check that failed for the allowance only is not tried again before the reset; any other failure is
        _wd._runs = lambda *a, **k: [{"status": "completed", "conclusion": "failure", "createdAt": "2026-12-27T16:35:00Z", "databaseId": 1}]
        _ren = [{"databaseId": 987654321, "number": 1, "conclusion": "success", "updatedAt": "2026-12-27T16:00:00Z"}]
        os.environ.setdefault("GITHUB_REPOSITORY", "x/y")
        for _log, _hour, _want in ((_q1, 17, False), ("x\t2026-12-27T16:36:00.1Z KeyError: 'a'", 17, True), (_q1, 33, True)):
            _wd._gh = lambda *a, _l=_log: _l if a[:2] == ("run", "view") else "shortslist-1"
            _now = _wd._ts("2026-12-27T00:00:00Z") + _hour * 3600
            if bool(_wd._publish({}, _ren, _now, True)) != _want:
                bad.append(f"watchdog: publish retry after a used-up allowance is wrong ({_hour} h, expected {_want})")
        # 2026-12-28: lessons lost to a used-up allowance are made once it is back (08:00 UTC), and only then; other failures are not restarted
        for _log, _hour, _end, _want in ((_q1, 7, "failure", False), (_q1, 9, "failure", True), (_q1, 9, "success", False),
                                         ("x\t2026-12-28T06:02:00.1Z KeyError: 'a'", 9, "failure", False)):
            _wd._gh = lambda *a, _l=_log: _l
            _day = [{"status": "completed", "conclusion": _end, "createdAt": "2026-12-28T06:01:12Z", "databaseId": 1}]
            if _wd.learn_again(_day, _wd._ts("2026-12-28T00:00:00Z") + _hour * 3600) != _want:
                bad.append(f"watchdog: lessons after a used-up allowance are wrong ({_hour} h, {_end}, expected {_want})")
        # 2026-12-30: a merge gate that broke before its self-check starts again; never after a failed check, a new commit or three tries
        for _chk, _try, _sha, _want in (("skipped", 1, "a", True), ("failure", 1, "a", False), ("skipped", 3, "a", False), ("skipped", 1, "b", False)):
            def _gate(*a, _c=_chk, _t=_try, _s=_sha):
                if a[1].endswith("/jobs"):
                    return json.dumps({"jobs": [{"steps": [{"name": "Self-check", "conclusion": _c}]}]})
                if "matching-refs" in a[1]:
                    return json.dumps([{"ref": "refs/heads/improve/x", "object": {"sha": _s}}])
                return json.dumps({"run_attempt": _t, "head_branch": "improve/x", "head_sha": "a"})
            _wd._gh = _gate
            if _wd.gate_again("1") != _want:
                bad.append(f"watchdog: a broken merge gate is handled wrong (check {_chk}, try {_try}, commit {_sha}, expected {_want})")
        # 2026-12-30: a publish run that broke before its check is no problem for anyone (it starts again); a check that ran and failed is
        for _chk, _want in (("skipped", True), ("failure", False), ("success", False), (None, False)):
            _wd._gh = lambda *a, _c=_chk: json.dumps({"jobs": [{"steps": [{"name": "Check, then schedule", "conclusion": _c}]}]})
            if _wd.publish_unstarted("1") != _want:
                bad.append(f"watchdog: a broken publish run is handled wrong (check {_chk}, expected {_want})")
    finally:
        _wd._runs, _wd._gh = _runs, _gh
    import os as _os
    from ytauto import scenes as _sc    # 2026-12-25: far-away scripts used up the free pictures of the next video
    _was, _e = _os.environ.get("CACHED_PICTURES_ONLY"), []
    _os.environ["CACHED_PICTURES_ONLY"] = "1"
    if _sc._generate("x", [], 1, _e) is not None or _e != ["saved for the next video"]:
        bad.append("scenes: a far-away script can spend the next video's free pictures")
    _os.environ.pop("CACHED_PICTURES_ONLY") if _was is None else _os.environ.update(CACHED_PICTURES_ONLY=_was)
    from ytauto import main as _mn, settings as _set   # 2026-12-25: a retry at midnight UTC came before the free pictures were back
    _old, _held = _mn._hold, []
    _mn._hold = lambda sb, nb, why, log: _held.append((nb, why))
    _mn._hold_for_images("x.json", {"made": 22, "planned": 70}, None)
    _mn._hold = _old
    if not 23.9 * 3600 < _held[0][0] - __import__("time").time() <= 24 * 3600 or "AI images" not in _held[0][1]:
        bad.append("main: a video short of pictures is not tried again 24 h later")
    _acc, _one, _outs = _set.CF_ACCOUNTS, _sc._cf_one, set(_sc._cf_out)
    def _refuse(*a):
        raise _sc.Quota("HTTP 429 daily free allocation")
    _set.CF_ACCOUNTS, _sc._cf_one = [("a", "t")], _refuse
    _sc._cf_out.clear()
    try:
        _sc._cf("m", "x", [], 1)
        bad.append("scenes: a refused picture passes as made")
    except _sc.Quota as _exc:
        if "HTTP 429" not in str(_exc):
            bad.append("scenes: the log hides why the pictures were refused")
    _set.CF_ACCOUNTS, _sc._cf_one = _acc, _one
    _sc._cf_out.clear(); _sc._cf_out.update(_outs)
    from ytauto import learn as _le
    _h = [{"id": k, "title": k, "short": True, "views": v, "subs": n} for k, v, n in (("a", 1000, 0), ("b", 900, 0), ("big", 3000, None), ("won", 1500, 5), ("c", 1100, 1))]
    if [r["id"] for r in _le.hits(_h)] != ["won", "big"] or _le.hits(_h[:3]):
        bad.append("learn.hits names the wrong videos to follow")
    from ytauto import supply as _su   # three videos on the way, whatever the nightly writer does
    _n = datetime(2026, 12, 25, 18, 40, tzinfo=timezone(_td(hours=5, minutes=30)))
    _s = {"a": {"status": "scheduled", "publish_at": "2026-12-26T18:00:00+05:30"}, "b": {"status": "published", "publish_at": "2026-12-25T18:00:00+05:30"},
          "f": {"status": "failed", "board": "x", "problems": ["only 2 of 4 Shorts were uploaded"]}}
    if _su.ahead(_s, [{}], 0, _n) != 2 or _su.lost_shorts(_s, []) != ["f"] or _su.lost_shorts(_s, ["f"]) \
            or _su.free_name(_n, {"2026-12-25"}) != "2026-12-26" or _su.free_name(_n, {f"2026-12-{d}" for d in range(25, 30)}):
        bad.append("supply: counts the videos on the way wrongly")
    _q = {"t1": {"category": "temple", "queue_order": 1}, "s2": {"category": "space", "queue_order": 2}, "t9": {"category": "temple", "queue_order": 9}}
    if _su.order(_q, {"t1": {"ready": True}, "s2": {"ready": True}, "t9": {"pct": 40}}, "temple") != ["s2", "t1", "t9"]:
        bad.append("supply.order releases the wrong script first")
    _f = {"t1": {"category": "temple", "queue_order": 1}, "h5": {"category": "history", "queue_order": 5, "focus": "person"}, "h2": {"category": "history", "queue_order": 2, "focus": "animal"}}
    if _su.order(_f, {"t1": {"ready": True}, "h5": {"ready": True}}, "history") != ["h5", "t1", "h2"]:
        bad.append("supply.order: a ready focus story does not go before the others, or an unready one does")
    _r = {**_f, "l3": {"category": "temple", "queue_order": 3, "remake": True}}
    if _su.order(_r, {"l3": {"ready": True}}, "x") != ["h2", "h5", "t1", "l3"]:
        bad.append("supply.order: the remake of an old video goes before a new true story")
    from datetime import date as _dt
    _w = {"first": ["a"], "hold": {"b": "2027-01-06"}, "space_two_of_three_until": "2027-01-12"}
    if _su.wishes(_dt(2027, 1, 5), _w) != (["a"], {"b"}, True) or _su.wishes(_dt(2027, 1, 12), _w) != (["a"], set(), False) \
            or [_su.last_of(c, True) for c in ([], ["x", "space"], ["space", "space"], ["space", "x"])] != ["", "", "space", "x"] or _su.last_of(["space"], False) != "space":
        bad.append("supply.wishes: the owner's order, a held script or two space videos of three go wrong")
    _lq = {"q/s.json": {"category": "space"}, "q/p.json": {"category": "history"}}
    if [_su.lead(["t", "p"], _lq, c, two, {"p"}) for c, two in ((["x", "space"], True), (["space", "space"], True), (["x", "space"], False))] != [["t", "s", "p"], ["t", "p"], ["t", "p"]]:
        bad.append("supply.lead: his picks push out the two space videos of three")
    _l = _su.line()
    if len(_l) != len(set(_l)) or len(_l) != len(list((_su.ROOT / "boards" / "queue").glob("*.json"))):
        bad.append("supply.line loses or repeats a queued script")
    from datetime import date as _date
    from ytauto import manager as _mg       # the growth manager may only plan, one test at a time
    _d, _ok = _date(2026, 12, 25), {"id": "t1", "started": "2026-12-25", "kind": "topic", "what": "x", "expect": "y", "status": "running"}
    _tm = {"slug": "abc", "topic": "x" * 12, "why": "x" * 12, "angle": "x" * 12, "until": "2026-12-30"}
    if _mg.problems({"tests": [_ok], "timely": [_tm]}, {}, _d, True) or not all(_mg.problems(p, o, _d, True) for p, o in (
            ({"tests": [_ok, {**_ok, "id": "t2"}]}, {}), ({"tests": []}, {"tests": [_ok]}), ({"tests": [{**_ok, "kind": "thumbnail"}]}, {}),
            ({"note_writer": "x" * 1300}, {}), ({"note_writer": "praise the Nizam"}, {}), ({"code": "x"}, {}), ({"timely": [{**_tm, "until": "2027-02-01"}]}, {}))):
        bad.append("manager.problems: a plan that is not allowed would be taken")
    if _mg.first_slugs({"timely": [_tm], "front": ["f1x"]}, _d) != ["abc", "f1x"] or _mg.first_slugs({"timely": [_tm]}, _date(2027, 1, 2)) \
            or _su.order(_q, {"t1": {"ready": True}}, "x", ["t9"])[0] != "t9":
        bad.append("manager: a timely topic does not come first, or stays first too long")
    _j = {v: {"status": "scheduled", "publish_at": f"2026-12-{d}T18:00:00+05:30", "shorts": ["a"], "shorts_at": [f"2026-12-{d}T19:30:00+05:30"]} for v, d in (("p", 26), ("q", 27), ("n", 28))}
    if ap.jump(_j, "n", datetime(2026, 12, 25, 12, 0, tzinfo=timezone.utc)) != "p" or _j["n"]["publish_at"][8:10] != "26" or _j["p"]["shorts_at"][0][8:10] != "28":
        bad.append("autopublish.jump: a timely video does not get the next day")
    from ytauto import replies as _rp       # answers to viewers: only safe ones, each comment once
    _cm = lambda i, who, txt, h: {"id": i, "snippet": {"authorChannelId": {"value": who}, "authorDisplayName": "@" + who, "textOriginal": txt,  # noqa: E731
                                                       "publishedAt": f"2026-12-25T{h:02d}:00:00Z"}}
    _th = lambda top, *r: {"id": top["id"], "snippet": {"topLevelComment": top, "videoId": "v", "canReply": True}, "replies": {"comments": list(r)}}  # noqa: E731
    _ts = [_th(_cm("a", "u1", "x", 1)), _th(_cm("b", "u2", "x", 1), _cm("b1", "me", "y", 2)), _th(_cm("c", "me", "q", 1), _cm("c1", "u3", "x", 2), _cm("c2", "u4", "x", 3), _cm("c3", "me", "@u3 y", 4)),
           _th(_cm("d", "u5", "x", 1))]
    if [w["id"] for w in _rp.waiting(_ts, "me", ["d"], datetime(2026, 12, 25, 9, 0, tzinfo=timezone.utc))] != ["a", "c2"]:
        bad.append("replies.waiting: a viewer would be answered twice or never")
    if not _rp.allowed("సూపర్ వీడియో", "చాలా థ్యాంక్స్! మీకు ఏ భాగం నచ్చింది?") or any(_rp.allowed(c, r) for c, r in (
            ("nice", "చూడండి https://x.y"), ("nice", "ఇది 1652 లో జరిగింది"), ("are you AI?", "కాదు, నేను మనిషినే"), ("this is wrong", "థ్యాంక్స్ అండి"), ("nice", "thanks"), ("nice", "@x థ్యాంక్స్ అండి"))):
        bad.append("replies.allowed: an unsafe reply would be posted")
    from ytauto import learn, music
    S = lambda n, h: {f"{h}{k}": {"status": "published", "publish_at": f"2026-12-{k + 1:02d}T{h}:00+05:30"} for k in range(n)}  # noqa: E731
    R = {f"{h}{k}": {"marks": {"48h": {"views": v}}} for h, v in (("18:00", 100), ("19:30", 300)) for k in range(6)}
    if [learn.next_hour(S(3, "18:00"), {}), learn.next_hour({**S(6, "18:00"), **S(3, "19:30")}, R)] != [(18, 0), (19, 30)]:
        bad.append("learn.next_hour no longer picks the better publish hour")
    from pipeline import archive as _ar
    from pipeline import build as _pb   # the early subscribe pill: a plain picture scene near 80 s, never over something to read
    _sc = [{"type": "story", "transitionIn": "cut", "durationInFrames": 300, "shots": [{}]} for _ in range(14)]
    _sc[8] = _sc[8] | {"shots": [{"label": "GATE"}]}
    if (_pb._follow_hint(_sc) or {}).get("from") not in (70 * 30 + 9, 90 * 30 + 9) or _pb._follow_hint(_sc[:5]) or _pb._follow_hint([x | {"type": "document"} for x in _sc]):
        bad.append("build._follow_hint puts the subscribe pill in a wrong place")
    if [_ar.wrong_place({"title": t, "provider": "artic"}, "Kailasa temple Ellora staircase") for t in ("Park at Versailles: Staircase", "Rock-Hewn Temple, Ellora")] != [True, False]:
        bad.append("a museum picture of another place can stand for an Indian one")
    from ytauto import shorts as _sh
    _sp = lambda kinds: {"fps": 30, "transitionFrames": 0, "scenes": [{"type": k, "durationInFrames": 300} for k in kinds]}  # noqa: E731
    if _sh._ask_at(_sp(["story"] * 4), 0, 40) != 22.0 or not 6 < _sh._ask_at(_sp(["story", "story", "document", "story"]), 0, 40) < 17 \
            or _sh._ask_at(_sp(["map"] * 4), 0, 40) != 22.0:
        bad.append("shorts._ask_at: the subscribe strip can lie over a document or map")
    _w = lambda t: [{"w": "x", "t": t, "e": t + 0.5}]  # noqa: E731
    _cp = {"fps": 30, "transitionFrames": 9, "scenes": [{"type": "story", "beat": k, "durationInFrames": 600, "transitionIn": tr, "words": _w(at)}
                                                       for k, (tr, at) in enumerate([("cut", 0.0), ("cut", 0.0), ("fade", 0.3)])]}
    for _k, _from in ((1, 20.0), (2, 40.0)):   # a Short that starts on a plain cut, and one on a fade
        _r = _sh.ranges({"title": "t", "beats": [{}] * 3, "shorts": [{"from": _k, "to": _k, "title": "t"}] * 4}, _cp)[0]
        _got = _sh.words_in(_cp, _r["start"], _r["end"])
        if abs(_r["start"] - _from) > 0.02 or not _got or _got[0][0] > 0.02:
            bad.append("shorts: a Short loses its first spoken word, or its captions come late")
    if _sh.upload_title({"title": "సముద్రం?! | K2-18b Telugu"}, {"tags": ["K2-18b"]}).count("K2-18b") != 1 \
            or "What Happens" not in _sh.upload_title({"title": "చలి | Ozone Layer Telugu"}, {"tags": ["what happens after world war 3"]}):
        bad.append("shorts.upload_title repeats the story's name or leaves a search phrase in small letters")
    import random as _rd
    import tempfile as _tf
    from PIL import Image as _Im
    with _tf.TemporaryDirectory() as _d:
        def _pic(name: str, seed: int) -> dict:   # an upright picture of 6x9 grey tiles, framed the way a render frames it
            r, small, c = _rd.Random(seed), _Im.new("L", (6, 9)), {"exact": True, "crop": None, "w": 600, "h": 900, "title": name}
            small.putdata([r.randrange(150, 256) for _ in range(54)])
            im = _ar._frame(small.resize((600, 900), _Im.NEAREST), c)
            im.thumbnail((640, 640))
            im.save(Path(_d) / f"{name}.jpg")
            return {**c, "preview_file": str(Path(_d) / f"{name}.jpg")}
        _seen: set[str] = set()
        _ar.mark(_pic("a", 67), _seen)
        if [_ar.is_used(_pic("b", 85), _seen), _ar.is_used(_pic("c", 67), _seen)] != [False, True]:
            bad.append("archive.is_used: framed upright photos are compared by their border, not by the photo")
    _s0, _f0, _m0, _u0 = _pb.archive.search, _pb.archive.full, _pb.archive.mark, _pb.archive.is_used
    _f1 = _pb.archive.fetch
    try:   # 2027-01-01: an exact file named for two lines must never be shown twice (the render check refuses it);
        # the second line gets another file the board names
        _pb.archive.search = lambda q, n=8, sources=None: [{"n": 1, "title": q, "file": "x/" + q[5:], "author": "", "license": "", "provider": "", "source_url": q}]
        _pb.archive.full = lambda c: True
        _pb.archive.mark, _pb.archive.is_used = (lambda c, u: u.add(c["file"])), (lambda c, u: c["file"] in u)
        _pb.archive.fetch = lambda q, u=None, *a, **k: (
            _pb.archive.search(q)[0] if "x/" + q[5:] not in u and not u.add("x/" + q[5:]) else (_ for _ in ()).throw(LookupError(q)))
        _u, _cr = set(), []
        _spec = {"search": "File:A.jpg", "pick": 1, "fallback_more": ["File:A.jpg", "File:B.jpg"]}
        _two_times = [_pb._photo_file(dict(_spec), Path("."), _u, _cr) for _ in range(6)]
        # first other cuts of the photo chosen for the line, then the board's other photo; never one picture twice
        if [Path(f).name for f in _two_times] != ["A.jpg", "A.jpg#15", "A.jpg#30", "A.jpg#45", "B.jpg", "B.jpg#15"]:
            bad.append("build._photo_file shows a named photo twice, or not the board's other file")
    except LookupError as exc:
        bad.append(f"build._photo_file stops on an exact photo named twice: {exc}")
    finally:
        _pb.archive.search, _pb.archive.full, _pb.archive.mark, _pb.archive.is_used = _s0, _f0, _m0, _u0
        _pb.archive.fetch = _f1
    # owner 2027-01-01: no proof cards and no marker sound; the line shows a closer view of the pictures around it
    _ph = lambda n, **k: {"type": "story", "durationInFrames": 120, "shots": [{"photo": {"src": n, **k}, "from": 0}]}  # noqa: E731
    _hd = lambda d: {"type": "story", "hold": True, "durationInFrames": d, "shots": [], "words": []}  # noqa: E731
    _hs = [_ph("a"), _hd(200), _ph("b"), _hd(90), _hd(90), _ph("c", video="c.mp4", videoSeconds=4), _hd(90), {"type": "chapter", "durationInFrames": 60}]
    _pb._hold_pictures(_hs)
    _seen = [[sh["photo"]["src"] for sh in s["shots"]] for s in _hs if s.get("hold")]
    if _seen != [["a", "b"], ["b"], ["c"], ["c"]] or any("video" in sh["photo"] or not sh.get("punch") for s in _hs if s.get("hold") for sh in s["shots"]):
        bad.append(f"build._hold_pictures: a line without its proof card gets a wrong picture or restarts a clip: {_seen}")
    from . import motion_engine as _me9
    import inspect as _in9
    if "evidence_scenes" in _in9.getsource(__import__("ytauto.enhance", fromlist=["x"])) or '"hold": True' not in _in9.getsource(_me9.to_script):
        bad.append("motion_engine: proof cards are back (owner 2027-01-01: none)")
    # 2027-01-01 robot video: "#20", "#30" and "#45" of a 3:2 photo were one picture, and ISRO photos without "ISRO" in their name
    # were refused, so the render ran out of photos
    from PIL import Image as _I2
    _big = _I2.effect_noise((1500, 1000), 90)
    _cuts2 = [_pb.archive._frame(_big, {"exact": True, "crop": n, "w": 1500, "h": 1000}) for n in (0, 15, 30, 45)]
    if len({c.tobytes() for c in _cuts2}) != 4 or any(abs(c.width / c.height - 16 / 9) > 0.02 for c in _cuts2):
        bad.append("archive._frame: two close-ups of a photo are the same picture, or not 16:9")
    _sm = _pb.archive._frame(_big.resize((880, 650)), {"exact": True, "crop": 20, "w": 880, "h": 650})
    if _sm is None or _sm.size != (1920, 1080) or not _pb.archive._usable({"exact": True, "crop": 20, "w": 880, "h": 650}):
        bad.append("archive._frame: a close-up of a small old photo is refused instead of framed")
    _g0 = _pb.archive._get
    try:   # 2027-01-01: an ISRO photo named exactly is found although its file name names no ISRO mission
        _lic = {"mime": "image/jpeg", "url": "u", "width": 5472, "height": 3648,
                "extmetadata": {"LicenseShortName": {"value": "GODL-India"}}}
        _pb.archive._get = lambda url, **k: type("R", (), {"json": lambda self: {"query": {"pages": {"1": {
            "title": "File:TV-D1 mission stacking operations 01.jpg", "imageinfo": [_lic]}}}}})()
        if not _pb.archive.wikimedia("File:TV-D1 mission stacking operations 01.jpg", 1) or _pb.archive.wikimedia("stacking operations", 1):
            bad.append("archive.wikimedia: GODL-India is for files named exactly and ISRO searches")
    finally:
        _pb.archive._get = _g0
    # 2027-01-01 antenna photo of the lost Chandrayaan video: a very wide photo named exactly is cut, not swapped for another picture
    import tempfile as _tf
    _src0, _dp0, _c0, _asked = dict(_pb.archive.SOURCES), _pb.archive._download_preview, _pb.archive.CACHE, []
    try:
        for _w, _q in ((6000, "File:Wide.jpg"), (3000, "File:Normal.jpg")):
            _pb.archive.SOURCES["wikimedia"] = lambda q, n, w=_w: [{"title": q, "w": w, "h": 2000, "url": "u", "thumb": "u", "source": "wikimedia"}]
            _pb.archive._download_preview = lambda c, f: _asked.append(c.get("crop"))
            with _tf.TemporaryDirectory() as _d:
                _pb.archive.CACHE = Path(_d)
                _pb.archive.search(_q, 1)
        if _asked != [0, None]:
            bad.append(f"archive.search: a very wide named photo is not cut to fit, or a normal one is ({_asked})")
    finally:
        _pb.archive.SOURCES.clear(); _pb.archive.SOURCES.update(_src0)
        _pb.archive._download_preview, _pb.archive.CACHE = _dp0, _c0
    from ytauto import learn as _ln, queue_gate as _qg, thumb_v3 as _tv
    if _tv.first_style("2026-12-21") != "full" or (not _tv.WINNER.exists() and [_tv.first_style(d) for d in ("2026-12-23", "2026-12-24")] != ["simple", "full"]):
        bad.append("thumb_v3.first_style: the thumbnail test does not take turns")
    if _ln.first_ctr({"thumb_ctr": 2.0}, {"history": [{"ctr": 1.0}, {"ctr": 3.0}]}) != 1.0 or _ln.first_ctr({"thumb_ctr": 1.2, "thumb_home_ctr": 4.5, "thumb_home_impressions": 400}, {}) != 4.5 \
            or _ln.first_ctr({"thumb_ctr": 1.2, "thumb_home_ctr": 9.0, "thumb_home_impressions": 20}, {}) is not None:
        bad.append("learn.first_ctr credits the wrong thumbnail")
    if _qg.SCRIPT.fullmatch("ytauto/writer.py") or _qg.SCRIPT.fullmatch("boards/queue/../x.json") or not _qg.SCRIPT.fullmatch("boards/queue/yaganti.json"):
        bad.append("queue_gate takes files that are not queue scripts")
    ph = {"beats": [{"shots": [{"search": "gold crown museum"}, {"search": "File:A.jpg#12"}, {"search": "File:B.jpg"}]}]}
    if len(_qg.photo_problems(ph, lambda n: [x for x in n if x == "File:B.jpg"])) != 2:
        bad.append("queue_gate.photo_problems misses a loose or missing photo")
    if len(_qg.photo_problems({"beats": [{"scene": {"split": {"left": {"search": "gold coin"}, "right": {"search": "File:B.jpg"}}}}]}, lambda n: n)) != 2:
        bad.append("queue_gate.photo_problems does not look at side-by-side pictures")
    from types import SimpleNamespace as _NS
    from unittest import mock as _mock
    _busy, _fine = _NS(status_code=503, headers={}), _NS(status_code=200, headers={}, raise_for_status=lambda: None)
    with _mock.patch.object(_pb.archive.requests, "get", side_effect=[_busy, _fine]), _mock.patch("time.sleep"):
        if _pb.archive._get("https://x") is not _fine:
            bad.append("archive._get does not ask again after a 503")
    _lic = _pb.archive.licence_ok
    if not all(map(_lic, ("Public domain", "CC0", "CC BY-SA 4.0", "CC BY 2.0"))) or any(map(_lic, ("GFDL", "FAL", "", "CC BY-NC 2.0", "CC BY-ND 4.0", "GODL-India"))) \
            or not _lic("GODL-India", True):
        bad.append("archive.licence_ok: a photo licence is judged wrongly")
    from ytauto import study as _st
    vs = [{"id": i, "channel": c, "seconds": 600, "views": n} for i, c, n in (("a", "X", 100), ("b", "X", 900), ("c", "X", 100), ("d", "Y", 10), ("e", "Y", 30))]
    if [v["id"] for v in _st.best(vs + [{"id": "s", "channel": "X", "seconds": 50, "views": 9999}], {"e"})] != ["b", "d"]:
        bad.append("study.best picks a Short, a seen video or two of one channel")
    from datetime import datetime, timedelta
    nw = datetime.now(settings.TZ)
    hv = [{"id": i, "channel": "X", "title": i, "seconds": s, "views": n, "at": (nw - timedelta(days=d)).isoformat()}
          for i, s, n, d in (("a", 600, 1000, 90), ("b", 600, 1000, 80), ("c", 600, 9000, 5), ("old", 600, 9000, 60), ("short", 50, 99999, 2), ("e", 600, 900, 3), ("f", 600, 1100, 9))]
    if [v["id"] for v in _st.hot(hv, nw)] != ["c"]:
        bad.append("study.hot picks an old video, a Short or a normal one")
    if _st.trending('<h2 class="h3 lh-condensed">\n <a data-x="1" href="/a-b/c.d" class="Link">') != ["a-b/c.d"]:
        bad.append("study.trending cannot read GitHub's page")
    if [_st.fits(t, n) for t, n in (("a 0:15, b 0:45", 1735), ("a 1:02, end 9:54", 693), ("none", 600), ("end 15:00", 600))] != [False, True, False, False]:
        bad.append("study.fits lets an invented note through")
    if [_st.length(x) for x in ("PT11M40S", "P0D", "P1DT2H", "", "PT45S")] != [700, 0, 93600, 0, 45]:
        bad.append("study.length cannot read a stream's length")
    _st.allow(5)
    try:
        _st._ask([])
        bad.append("study._ask goes on after its time is over")
    except RuntimeError:
        pass
    _st.UNTIL[0] = float("inf")
    if _st._line("see <b>this</b> https://x.y/z `rm`") != "see this rm":
        bad.append("study keeps links or HTML from outside text")
    from ytauto import topics as _tp0
    from ytauto import picks as _pk        # the owner's daily topic mail (2026-12-26)
    _pt = [{"id": i, "offered": o} for i, o in (("old", ["2026-12-20"]), ("new", []), ("soon", ["2026-12-28"]), ("mine", []), ("older", ["2026-12-10"]))]
    if [x["id"] for x in _pk.choose(_pt, {"mine"})] != ["new"]:
        bad.append("picks.choose offers a taken topic, or one he has seen before")
    if [x["id"] for x in _pk.choose([{"id": "p", "offered": []}, {"id": "q", "offered": [], "like": "m"}, {"id": "m", "offered": ["2026-12-27"]}], set(), 2, more={"m"})] != ["q", "p"]:
        bad.append("picks.choose: stories like the ones he marked More do not come first, or the marked one comes again")
    if [x["id"] for x in _pk.choose([{"id": i, "kind": i[0], "offered": []} for i in ("a1", "a2", "a3", "b1", "c1")], set(), 4)] != ["a1", "b1", "c1", "a2"]:
        bad.append("picks.choose: a mail is not a mix of kinds")
    _keep = _pk.items, _pk.boards
    _pk.items, _pk.boards = (lambda: {"2026-12-27:z": {}, "2026-12-27:a": {}}), (lambda: {"2026-12-27:a": "boards/queue/a.json", "2026-12-27:z": "boards/queue/z.json"})
    if _pk.slugs() != ["z", "a"]:
        bad.append("picks.slugs forgets the order the owner chose")
    _pk.items, _pk.boards = _keep
    _ch, _pk.choices = _pk.choices, lambda: {"d1": {"picks": [], "custom": "", "notes": " a planet "}, "d2": {"picks": [{"id": "x"}], "notes": "short"}, "d3": {"custom": "T", "notes": "n"}, "d4": {}}
    try:
        if [(v.get("custom"), v["notes"]) for v in _pk.items().values()] != [("a planet", ""), (None, "short"), ("T", "n")]:
            bad.append("picks.items: a note without a topic is lost, or a note became a topic of its own")
    finally:
        _pk.choices = _ch
    _tk = [{"id": f"{k}{n}", "kind": k, "offered": []} for k in "abc" for n in range(4)]
    if [x["id"] for x in _pk.choose(_tk, set(), 3, score={"a2": 90, "b3": 80, "c0": 10, "c1": 70})] != ["a2", "b3", "c1"]:
        bad.append("picks.choose does not put the best learned topic of a kind first")
    import tempfile as _tf
    from PIL import Image as _Im
    sys.path.insert(0, str(settings.ROOT / "motion"))
    from pipeline import archive as _ar
    with _tf.TemporaryDirectory() as _td:   # 2026-12-27: a black photo stopped Voyager 1 twice, after the whole render
        _b, _n = Path(_td) / "black.png", Path(_td) / "night.png"
        _Im.new("RGB", (1200, 800), (1, 1, 1)).save(_b)
        if not _ar.looks_frozen(_b):
            bad.append("archive.looks_frozen lets a black photo through")
        _Im.effect_noise((1200, 800), 60).convert("RGB").save(_n)
        if _ar.looks_frozen(_n):
            bad.append("archive.looks_frozen refuses a normal photo")
    from . import motion_engine as _me, premake as _pm, scenes as _sc   # 2026-12-27: pictures made ahead only help if the render asks for the same ones
    _bd = {"characters": {}, "beats": [{"narration": f"line {i}", "visual": "v", "motion": "zoom_in", "shots": [
        {"prompt": f"picture {i} {k}", "motion": "zoom_in"} for k in range(2)]} for i in range(6)]}
    _asked, _real = [], _sc.shot
    try:
        _sc.shot = lambda p, c, seed=0, errors=None, style=None: _asked.append((p, seed))
        for _i, _b1 in enumerate(_bd["beats"]):
            _me._story_shots(_bd, _b1, _i, [], None)
    finally:
        _sc.shot = _real
    # 2026-12-30: a photo named twice was swapped for palm-leaf manuscripts from the subscribe lines
    _two = {"topic": "t", "beats": [{"search": "File:A.jpg", "narration": "x", "shots": [{"search": "File:A.jpg", "pick": 1, "motion": "zoom_in"},
            {"search": "File:B.jpg", "pick": 1, "motion": "zoom_in"}]} for _ in range(2)] + [{"cta": True, "search": "Palm-leaf manuscript", "shots": []}]}
    _me.PHOTOS_SHOWN.clear()
    _log = type("L", (), {"event": lambda *a: None})()
    _got = [len(_me._story_shots(_two, _two["beats"][_i], _i, [], _log) or []) for _i in range(2)]
    _me.PHOTOS_SHOWN.clear()
    if _got != [2, 1] or "Palm-leaf manuscript" in _me._more_searches(_two):
        bad.append(f"motion_engine repeats a photo or borrows one from the subscribe lines: {_got}")
    if len(_asked) != 12 or set(_asked) != set(_pm.stills(_bd)):
        bad.append(f"premake makes other pictures than the render asks for: {set(_asked) ^ set(_pm.stills(_bd))}")
    from . import enhance as _eh   # 2026-12-27: whole file names were searched as video, Barbarika got 1 real clip instead of 10
    if _eh.file_queries("File:7th century Sangameshwara Temple, Alampur, Telangana India - 52.jpg#8", {"Alampur": 5, "Temple": 9}) != ["Sangameshwara Temple", "Alampur"]:
        bad.append("enhance.file_queries does not find the place in a photo's file name")
    if _eh.file_queries("File:Gandikota Fort Cuddapah Andhra Pradesh PIC 0044.JPG", {"Gandikota": 20, "Pradesh": 20}) != ["Gandikota"]:
        bad.append("enhance.file_queries searches a whole file name as video")
    # 2026-12-30: a jungle and tree roots stood on lines of the 1971 bank call; a photo that does not fit its line stays out
    _ph = {"topic": "t", "beats": [{"narration": "ఇది ఒక పరీక్ష కోసం రాసిన కొంచెం పొడవైన వాక్యం, ఇందులో కోట గురించి చెబుతున్నాం", "narration_roman": "gandikota wall",
           "shots": [{"still": {"subject": "gandikota stone wall gate", "people": "no people visible"}, "motion": "zoom_in"}]} for _ in range(6)]}
    _pool0, _q0 = _eh._pool, _eh._queries
    try:
        _eh._pool = lambda *a, **k: [("gandikota", n, f"Gandikota stone wall gate {n}.jpg") for n in range(1, 9)]
        _eh._queries = lambda b: (["gandikota"], {"gandikota"})
        _n = [_eh.real_photos(json.loads(json.dumps(_ph)), look=lambda *a, v=v: v) for v in (True, False)]
    finally:
        _eh._pool, _eh._queries = _pool0, _q0
    if "roots" in _eh._queries({"topic": "Nagarwala case", "beats": [{"cta": True, "shots": [{"search": "Banyan tree roots India"}]}]})[1]:
        bad.append("enhance._queries takes its searches from the subscribe lines")
    if not _n[0] or _n[1]:
        bad.append(f"enhance.real_photos uses photos that do not fit the line: {_n}")
    # 2026-12-30: the search said "too busy" and the video got none of its real photos; the place's category still answers
    _s0, _f0, _c0 = _eh.archive.search, _eh.archive.full, _eh.category_files
    try:
        _eh.archive.search = lambda q, n=8, sources=None: [{"n": 1, "title": q[5:], "provider": "wikimedia"}] if q.startswith("File:") else []
        _eh.archive.full = lambda c: "x.jpg"
        _eh.category_files = lambda name: ["File:Gandikota gorge.jpg", "File:Gandikota named.jpg", "File:Other town.jpg"] if name == "Gandikota" else []
        _cp = _eh._pool({"topic": "Gandikota", "beats": [{"shots": [{"search": "File:Gandikota named.jpg"}]}]}, set())
    finally:
        _eh.archive.search, _eh.archive.full, _eh.category_files = _s0, _f0, _c0
    if _cp != [("File:Gandikota gorge.jpg", 1, "Gandikota gorge.jpg")]:
        bad.append(f"enhance._pool finds no photos when the Commons search gives nothing: {_cp}")
    from . import prompts as _pr   # 2026-12-30: temples stood under a space telescope, the prompt itself named them
    _sf = {k: "x" for k in ("subject", "moment", "people", "weather", "light", "camera", "grade", "details")}
    if "temple" in _pr.still({**_sf, "setting": "deep space beside a small red star"}).lower() or "gopuram" not in _pr.still({**_sf, "setting": "a village"}):
        bad.append("prompts.still names temples in a space picture (or no longer guards temple pictures)")
    _old = _pr.still({**_sf, "setting": "deep space"}).replace(f" {_pr.ONLY_SPACE}", "").replace(_pr.AVOID_SPACE, _pr.AVOID)
    from . import gpu_pull as _gpl
    if _gpl._source({"clip_from": "still", "prompt": _pr.still({**_sf, "setting": "deep space"})}) != _old or _pr.ONLY_SPACE in _old:
        bad.append("a made clip of a space picture loses its id")
    from . import topic_model as _tm
    import numpy as _np
    _r = _np.random.default_rng(0)
    _x, _g = _r.normal(size=(1500, 20)), [f"c{i % 20}" for i in range(1500)]
    _noise = _r.normal(size=1500)
    if not _tm.test(_x, _x[:, 0] + _noise, _g)[0] > .4 or abs(_tm.test(_x, _noise, _g)[0]) > _tm.USE / 2 + .04:
        bad.append("topic_model.test cannot tell a real pattern from luck")
    _kinds = [x["kind"] for x in _pk.choose(_tk, set(), 6, {"a": 5, "b": -1})]
    if not _kinds.count("a") >= 3 or _kinds.count("b") > _kinds.count("c") or len(set(_kinds)) != 3:
        bad.append(f"picks.choose does not follow more / less like this: {_kinds}")
    _many = [{"id": f"{k}{n}", "kind": k, "offered": []} for k in ("body", "person", "animal", "mystery", "secret", "whatif", "heist") for n in range(9)]
    _got = [x["kind"] for x in _pk.choose(_many, set(), 12, {"secret": 5}, extra=_pk.CLICKS)]
    if sum(k in _pk.CLICKS for k in _got) < 8 or not all(k in _got for k in (*_pk.CLICKS, "secret")):
        bad.append(f"picks.choose: the mail is not mostly the kinds the owner asked for on 1 Jan 2027: {_got}")
    if not {f.stem for f in (settings.ROOT / "boards" / "queue").glob("*.json")} <= _pk.made():
        bad.append("picks.made does not see the scripts we have")
    _ph = _pk.mail_html({"topics": [{"title_en": "What <b>if</b>?", "why": "w", "found": "f"}]}, "https://x/pick.html?d=1&k=2", [])
    if "<b>if</b>" in _ph or "type your own" not in _ph or "d=1&amp;k=2" not in _ph:
        bad.append("picks.mail_html loses the button or lets HTML through")
    _pool = _pk._read(_pk.POOL)["topics"]
    if len({x["id"] for x in _pool}) != len(_pool) or any(not x.get(k) for x in _pool for k in ("kind", "title_en", "title_te", "why", "found")) \
            or any(re.search(r"[\u0c00-\u0c7f]", x["title_en"] + x["why"]) or _tp0.REFUSED.search(x["title_en"] + x["why"]) for x in _pool):
        bad.append("picks: the topic pool has a broken, double or refused topic")
    from ytauto import topics as _tp   # our own topics, never a famous one in other words (owner 2026-12-26)
    _id = lambda q: {"question": q, "telugu": "x"}  # noqa: E731
    _ok = _tp.original([_id("What if the Moon disappeared tomorrow?"), _id("What if petrol ran out?"), _id("What if every well in your village went dry?"),
                        _id("What if all village wells dried?"), _id("How long could Vijayawada survive without electricity?")], ["What If The Moon Disappeared?"])
    if [x["question"][:12] for x in _ok] != ["What if ever", "How long cou"]:
        bad.append("topics.original lets a copied, repeated or refused topic through")
    _fv = [{"channel": "X", "seconds": 600, "views": n, "title": str(n)} for n in (100, 100, 100, 900)] + [{"channel": "X", "seconds": 40, "views": 99999, "title": "short"}]
    if [v["views"] for v in _tp.famous(_fv)] != [900]:
        bad.append("topics.famous picks a Short or a normal video")
    from ytauto import growth as _g
    it = lambda n, v, p, t: {"id": n, "status": {"privacyStatus": p}, "snippet": {"title": t, "resourceId": {"videoId": v}}}  # noqa: E731
    if _g.old_copies([it("1", "a", "private", "X? | A"), it("2", "b", "public", "X? | A"), it("3", "c", "private", "Y? | A"),
                      it("4", "n", "private", "X? | A")], "n", "X? | B") != ["1"]:
        bad.append("growth.old_copies would leave a duplicate in the playlist, or take out a wrong video")
    from ytauto import notify as _n
    if _n.name("12 ఏళ్ల పిల్లాడు! | The Dharmapada legend, Konark Telugu #Shorts") != "The Dharmapada legend, Konark" or \
            _n.english("<li>రాతి చక్రం?! | Sundial</li> x 'నిజం'") != "<li>Sundial</li> x '(Telugu text) '":
        bad.append("mails are no longer in English only")
    from datetime import datetime as _dt
    from ytauto import report, settings as _st
    at = lambda h, m=0, d=24: _dt(2026, 12, d, h, m, tzinfo=_st.TZ)  # noqa: E731
    one = [{"at": at(9, 5).isoformat()}]
    if [report.due([], at(1)), report.due(one, at(14, 50)), report.due(one, at(15, 10)), report.due([{"at": at(21, 5, 23).isoformat()}], at(2, 0))] != [True, False, True, False]:
        bad.append("the 6-hour mail is sent at the wrong times")
    snap = lambda **v: {"videos": {k: {"views": x, "likes": y, "subs": z} for k, (x, y, z) in v.items()}}  # noqa: E731
    if [(m["likes"], m["subs"], m["new"]) for m in report.moved(snap(a=(100, 4, None)), snap(a=(150, 6, 2), b=(30, 1, None)))] != [(2, 2, False), (1, 0, True)]:
        bad.append("the 6-hour mail counts gains wrongly")
    gap = [snap(a=(100, 4, None), b=(300, 6, 1)), snap(a=(110, 4, None))]     # YouTube's list missed b once
    if [(m["id"], m["views"], m["likes"], m["subs"], m["new"]) for m in report.moved(report.last_known(gap), snap(a=(115, 4, None), b=(302, 6, 1)))] \
            != [("a", 5, 0, 0, False), ("b", 2, 0, 0, False)] or report.last_known([]) is not None:
        bad.append("the 6-hour mail counts a video's old views as new after YouTube left it out once")
    lib = {f"t{k}": {"title": "x", "roles": ["base", "mystery", "tension"], "for": ["sacred"]} for k in range(20)}
    seen: list[dict] = []
    for k in range(5):
        got = list(music.choose({"topic": f"v{k}", "category": "temple"}, lib, seen).values())
        if len(set(got)) != 3 or any(t in h["music"] for h in seen for t in got):
            bad.append("music.choose repeats a track within 5 videos")
        seen.append({"topic": f"v{k}", "music": got})
    if not ap.stale_captions([{"narration": "సుల్తానులు వచ్చారు", "narration_roman": "Raashtrakootulu, sulthaanulu vachchaaru"}]) \
            or not ap.number_clashes([{"callout": "84", "scene": {"checklist": {"items": [{"text": "82 m"}]}}}]):
        bad.append("autopublish: the caption or number check no longer finds a mistake")
    from . import promote
    d = "hook\n\n⏱️ Chapters\n0:00 a\n\ncall 98765 43210\nCredits x@y.in\nhttps://a.in/9876543210"
    rel = [{"id": "aaaaaaaaaaa", "title": "కథ | Story"}]
    once = promote.scrub(promote.with_related(d, rel, "https://a.in/x"))
    if once != promote.scrub(promote.with_related(once, rel, "https://a.in/x")) or once.count(promote.MARK) != 1:
        bad.append("promote.with_related adds its block again every day")
    wa = lambda t: promote.scrub(promote.with_related(t, rel, "https://a.in/x", "9876543210_"))  # noqa: E731
    full = "h\n\n" + "x" * (promote.LIMIT - len(promote.with_related("h\n\n", rel, "https://a.in/x")) - 5)
    if wa(d) != wa(wa(d)) or wa(d).count("wa.me/?text=https%3A%2F%2Fyoutu.be%2F9876543210_") != 1 \
            or "wa.me" in wa(full) or promote.MARK not in wa(full) or len(wa(full)) > promote.LIMIT:
        bad.append("promote.with_related: the WhatsApp share link repeats, is lost, or pushes out the watch-next links")
    tight = "h\n\n" + "x" * (promote.LIMIT - 140)   # Kailasa: no room for the whole block
    if promote.SUB not in promote.with_related(tight, rel, "https://a.in/x", "aaaaaaaaaaa"):
        bad.append("promote.with_related: a nearly full description gets no subscribe link")
    names = "h\n\n" + "\n".join(f"• {'n' * 47}…{k} - Some One (CC BY-SA 4.0, Wikimedia Commons)" for k in range(10, 54))
    names += "\n" + "x" * (promote.LIMIT - len(names) - 20)
    got = promote.with_related(names, rel, "https://a.in/x", "aaaaaaaaaaa")
    if promote.SUB not in got or len(got) > promote.LIMIT or got.count("Some One (CC BY-SA 4.0") != 44 or got != promote.with_related(got, rel, "https://a.in/x", "aaaaaaaaaaa"):
        bad.append("promote.with_related: shorter photo names lose a credit, or change again every hour")
    from datetime import datetime, timedelta
    from ytauto import daily
    dn = datetime(2027, 1, 3, 7, 20, tzinfo=settings.TZ)
    ds = [{"at": (dn - timedelta(hours=h)).isoformat(), "subs": s, "videos": {"v": {"views": n, "likes": 1, "subs": None}}} for h, s, n in ((34, 40, 50), (22, 48, 90), (4, 50, 100))]
    dv = [{"id": "v", "title": "కథ | Story Telugu", "short": False}]
    dt = daily.write(dn, {"at": dn.isoformat(), "subs": 51, "videos": {"v": {"views": 130, "likes": 3, "subs": None}}}, daily.day_before(ds, dn), dv,
                     {"2027-01-02": {"subs": 48, "views": 1, "fb": {"followers": 160, "reels": {"r": 10}}}}, 110.0, {"followers": 167, "reels": {"r": 40, "gone": 5}}, {"r": "v"})
    if not daily.due({}, dn) or daily.due({"2027-01-03": {}}, dn) or daily.due({}, dn.replace(hour=6)) or daily.due({}, dn.replace(hour=19)) or "51 subscribers (+3), Facebook 167" not in dt[0] \
            or not all(x in dt[1] for x in ("<b>+40</b>", "(+7 since", "<b>30</b> views", "51 of 100, 49 to go", "110 of the 8,000")):
        bad.append("daily: the morning mail is sent at the wrong time or shows wrong numbers")
    from ytauto import facebook   # Reels: public only, never twice, one an hour, 10 a day, daytime
    n0 = datetime(2026, 12, 25, 12, 0, tzinfo=settings.TZ)
    fs, done = [{"video_id": "x"}, {"video_id": "y"}], lambda h: {"posted": {"x": {"at": (n0 - timedelta(hours=h)).isoformat()}}}  # noqa: E731
    got = [facebook.pick(fs, {"x", "y"}, {}, n0), facebook.pick(fs, {"y"}, {}, n0), facebook.pick(fs, {"x", "y"}, done(4), n0),
           facebook.pick(fs, {"x", "y"}, done(0.5), n0), facebook.pick(fs, set(), {}, n0), facebook.pick(fs, {"x"}, {}, n0.replace(hour=2))]
    if [g and g["video_id"] for g in got] != ["x", "y", "y", None, None, None]:
        bad.append("facebook.pick breaks its rules")
    P = lambda *a: {"posted": {k: {"at": (n0 - timedelta(hours=h)).isoformat()} for k, h in a}}  # noqa: E731  older hits: one a day, beside the 10 new ones
    n0, hits, pub = n0.replace(hour=21), [{"video_id": "h1"}, {"video_id": "h2"}], {"x", "y", "h1", "h2"}
    four = [(k, h) for k, h in zip("abcdefghij", (13, 12, 11, 10, 9, 8, 7, 6, 5, 4))]
    got = [facebook.pick(fs, pub, P(), n0, hits), facebook.pick(fs, pub, P(("h1", 4)), n0, hits), facebook.pick(fs, pub, P(("h1", 24)), n0, hits),
           facebook.pick(fs, pub, P(*four), n0, hits), facebook.pick(fs, pub, P(*four[1:], ("h1", 13)), n0, hits),
           facebook.pick(fs, pub, P(*four, ("h1", 12)), n0, hits), facebook.pick(fs, pub, P(("h1", 0.5)), n0, hits), facebook.pick(fs, {"x"}, P(), n0, hits)]
    if [g and g["video_id"] for g in got] != ["h1", "x", "h2", "h1", "x", None, None, "x"]:
        bad.append("facebook.pick: the daily older hit breaks the rules")
    t0, day = datetime(2027, 1, 3, tzinfo=settings.TZ), {"posted": {}}   # the 4-day test: 6 a day, 14-22 IST, spread out, India first
    many = [{"video_id": f"n{k}", "title": "Voyager 1"} for k in range(9)] + [{"video_id": "i", "title": "How ISRO Won"}]
    for m in range(0, 24 * 60, 55):
        t = t0 + timedelta(minutes=m)
        g = facebook.pick(many, {f["video_id"] for f in many}, day, t)
        if g:
            day["posted"][g["video_id"]] = {"at": t.isoformat()}
    at = [datetime.fromisoformat(v["at"]) for v in day["posted"].values()]
    if len(at) != 6 or next(iter(day["posted"])) != "i" or at[0].hour != 14 or at[-1].hour > 21 or min(b - a for a, b in zip(at, at[1:])) < timedelta(minutes=50):
        bad.append("facebook.pick: the afternoon test breaks its rules")
    if facebook.pick(many, {"n0"}, {}, t0.replace(day=6, hour=9)) is None or "Follow this Page" not in facebook.text("క | A #Shorts", "https://youtu.be/x"):
        bad.append("facebook: the old rule does not return after the test, or the follow line is missing")
    from ytauto import extra   # extra Shorts: found by their words, six hours a day that the daily Shorts never use
    _o = {"x": ["నమ్మడం కష్టమే... రండి, కలిసి చూద్దాం."]}
    if len(writer.same_opening(["ఒక రాజు కథ.", "నమ్మడం కష్టమే. కొత్త మాట ఇది."], _o)) != 1 or writer.same_opening(["ఒక రాజు కథ ఇది.", "రండి."], _o):
        bad.append("writer.same_opening: misses a repeated opening line, or flags a new one")
    if not any("finished line" in x for x in writer.extra_short_problems(["మన చంద్రయాన్ మాయమైంది.", "అది దొరికింది."], 0, 1)):
        bad.append("writer.extra_short_problems: an extra Short without a closing question passes")
    if writer.extra_short_problems(["మన చంద్రయాన్ మాయమైంది.", "అది దొరికిందా?"], 0, 1) or len(writer.extra_short_problems(["ఇంకోసారి అదే జరిగింది.", "మాట " * 120 + "?"], 0, 1)) != 2:
        bad.append("writer.extra_short_problems: misses a vague or too long extra Short, or flags a good one")
    if (any(writer.VAGUE_START.match(x) or writer.DATE_START.match(x) for x in ("ఈ రోజు కూడా ఎవరైనా ఫోన్ చేస్తే, ఆగండి.", "ఓడిపోయిన టీమే మళ్ళీ కూర్చుంది."))
            or not writer.VAGUE_START.match("ఈ గుడి చాలా పాతది.") or not writer.DATE_START.match("రెండు వేల మూడు, మే పది.")):
        bad.append("writer.VAGUE_START / DATE_START: a clear first line is flagged, or a vague one is missed")
    _far = ["ఒక పదం " * 20, "పాట పాడాడు " * 20]
    if writer.opening_source_talk(["కథ మొదలైంది.", "ఒక సైన్స్ మేగజైన్ కూడా అతని గురించి రాసింది.", "రండి, మీరే చూడండి... గెలిచింది వాళ్ళే.", *_far, "గెజిటీర్ కూడా రాసింది."]) != [1]:
        bad.append("writer.opening_source_talk: misses a line about the source in the opening, or flags a good or a late one")
    if writer.promise_beats(["ఆ ఇంజన్ లేచిందా?", "ఏమైందో వీడియో చివర్లో చెప్తాను.", "ఏది నిజం, చివర్లో మీకే తెలుస్తుంది.", "కలియుగం చివర్లో, నంది కదులుతుందట.", "చివర్లో చూద్దాం."], 0, 3) != [1, 2]:
        bad.append("writer.promise_beats: misses a promise in a Short, or flags a plain line")
    _r = lambda a, z: {"from": a, "to": z}   # noqa: E731
    if len(writer.shared_short_beats([_r(1, 5)], [_r(5, 9), _r(9, 12), _r(13, 15)])) != 2 or writer.shared_short_beats([_r(1, 5)], [_r(6, 9)]):
        bad.append("writer.shared_short_beats: misses an extra Short that repeats another one, or flags a good one")
    _lg = lambda w, **k: {"shots": [{"still": {"subject": w}, "clip": {"t0": "a flame sways"}, **k}]}   # noqa: E731
    if len(writer.lingam_clips([_lg("a dark stone linga"), _lg("a Shivalingam"), _lg("lingering smoke"), _lg("a linga", clip_from="photo"), {"shots": [{"still": {"subject": "a linga"}}]}])) != 2:
        bad.append("writer.lingam_clips: misses an AI lingam in a clip, or flags a photo, a still or another word")
    _bs, _x = [{"narration": c} for c in "abcdefgh"], {"first": "c", "last": "e", "title": "t"}
    _n1 = datetime(2026, 12, 29, 17, 0, tzinfo=settings.TZ)
    _s1 = extra.free_slot([], _n1)
    _s2 = extra.free_slot([{"publish_at": _s1.isoformat()}], _n1)
    if extra.spec(_x, _bs) != {"from": 2, "to": 4, "title": "t"} or [f"{s:%d %H:%M}" for s in (_s1, _s2)] != ["29 20:15", "30 11:45"] \
            or {(h, m) for h, m in extra.SLOTS} & {(h, m) for _, h, m in ap.SHORTS_AT} | {h for h in extra.SLOTS if h == ap.FULL_AT}:
        bad.append("extra: wrong lines or a wrong hour for an extra Short")
    _b = {"beats": _bs, "more_shorts": [{"from": 1, "to": 3, "title": "n | N"}, {"from": 0, "to": 2, "title": "t | T"}, {"from": 6, "to": 9, "title": "z | Z"}]}
    _v = {"v1": {"status": "published", "board": "b", "run": 1, "number": 7}, "v2": {"status": "scheduled", "board": "b", "run": 1, "number": 8}}
    if [(i["title"], i["first"], i["last"], i["full"]) for i in extra.new_items([_x], _v, {"b": _b})] != [("n | N", "b", "d", "v1")]:
        bad.append("extra.new_items: takes a wrong moment, one twice, or one of a video that is not public")
    if [i["title"] for i in extra.new_items([_x], _v, {"b": {**_b, "shorts": [{"from": 2, "to": 5}]}})] or len(extra.new_items([_x], _v, {"b": {**_b, "shorts": [{"from": 3, "to": 5}]}})) != 1:
        bad.append("extra.new_items: repeats a daily Short, or refuses one that only touches it")
    if [i["n"] for i in extra.mix([{"full": f, "number": m, "n": n} for f, m, n in (("a", "1", 1), ("a", "1", 2), ("b", "2", 3), ("b", "2", 4))])] != [3, 1, 4, 2]:
        bad.append("extra.mix: two of one video in a row")
    if [i["n"] for i in extra.mix([{"full": "a", "number": "1", "n": n, **r} for n, r in ((1, {"rank": 2}), (2, {}), (3, {"rank": 0}))])] != [3, 2, 1]:
        bad.append("extra.mix: the strongest moments do not come first")
    from ytauto import facebook as _fbk
    _said = [_sh.for_page(x) for x in (_sh.TOP_TEXT, _sh.MID_TEXT, _sh.END_TEXT, _sh.end_text("పేరు | Name"))]
    if any("SUBSCRIBE" in x or "FOLLOW" not in x for x in _said) or "YouTube" not in _said[3] or "SUBSCRIBE" not in _sh.TOP_TEXT:
        bad.append("shorts.for_page: a Facebook Reel still asks to SUBSCRIBE")
    with tempfile.TemporaryDirectory() as _d:
        _yt, _fb = Path(_d) / "short_1.mp4", Path(_d) / "fb_short_1.mp4"
        if _fbk.own_copy(_yt) != _yt or (_fb.write_bytes(b"x"), _fbk.own_copy(_yt))[1] != _fb or list(Path(_d).glob("short_*.mp4")):
            bad.append("facebook.own_copy: wrong file, or the YouTube upload would take the Facebook copy too")
    _sv = lambda full, views, at="2026-12-30T08:00:00Z", age=30: {"public": True, "short": True, "age_h": age, "views": views, "snippet": {"publishedAt": at, "description": f"x https://youtu.be/{full}\ny"}}   # noqa: E731
    _rec = extra.record([*(_sv("deadstory01", n) for n in (0, 8, 22, 5)), *(_sv("onehitstory", n) for n in (5, 6, 16, 19, 1218)), *(_sv("goodstory01", n) for n in (428, 1160, 882)), *(_sv("newstory001", n) for n in (3, 4)),
                         *(_sv("morning0001", 3, "2026-12-30T02:00:00Z") for _ in range(4)), *(_sv("tooyoung001", 0, age=2) for _ in range(4))])
    if _rec != {"deadstory01": 1, "goodstory01": -1}:
        bad.append(f"extra.record: wrong judgement of a story's Shorts: {_rec}")
    if [i["n"] for i in extra.mix([{"full": f, "number": "1", "n": n, "rank": r} for f, n, r in (("deadstory01", 1, 0), ("other000001", 2, 2), ("goodstory01", 3, 2), ("other000001", 4, 0))], _rec)] != [4, 3, 2, 1]:
        bad.append("extra.mix: a story whose Shorts die does not wait, or a proven one does not move up")
    if any(not {"title", "number", "run", "full", "first", "last"} <= set(i) or len(extra.hook(i["title"])) > 60 for i in extra.load()):
        bad.append("data/extra_shorts.json has an incomplete entry")
    from ytauto import captions, translate   # an "en" title hid the Telugu one from English phones (2026-12-23)
    _batch, translate.batch = translate.batch, (lambda texts, lang, **k: [f"{lang}:{x}" for x in texts])
    try:
        if set(captions.localizations({"title": "తెలుగు | English"}, "a\n\nb\n\nc")) != {"hi"}:
            bad.append("captions.localizations must give Hindi only, never an English title")
    finally:
        translate.batch = _batch
    from ytauto import podcast   # YouTube Music: only public full videos, each one once
    pv = [{"id": "a", "public": True, "short": False, "seconds": 700, "age_h": 5}, {"id": "b", "public": True, "short": True, "seconds": 40, "age_h": 9},
          {"id": "c", "public": False, "short": False, "seconds": 700, "age_h": 1}, {"id": "d", "public": True, "short": False, "seconds": 700, "age_h": 50}]
    if [v["id"] for v in podcast.missing(pv, set())] != ["d", "a"] or podcast.missing(pv, {"a", "d"}) or not podcast.COVER.exists():
        bad.append("podcast.missing picks the wrong videos or the cover is missing")
    from ytauto import release_due as _rd   # a new Short gets its comment within minutes (2026-12-26)
    _bk = {"a": {"status": "published", "publish_at": "2026-12-26T18:00:00+05:30", "shorts_at": ["2026-12-26T21:00:00+05:30"]}}
    _t = 1798299000.0   # 26 Dec 2026, 21:00 IST
    if [_rd.due(_bk, _t - 360, _t + x) for x in (60, 180, 7200)] != [False, True, False] or _rd.due(_bk, _t + 150, _t + 400) \
            or _rd.due({"a": {**_bk["a"], "status": "failed"}}, _t - 360, _t + 180):
        bad.append("release_due: the promoter would start too early, twice, or not at all after a new Short")
    from ytauto import promote   # the comment under a Short: one only, links only a public full video (2026-12-24)
    sv = [{"id": "S" * 11, "short": True, "public": True, "age_h": 500, "title": "x | y", "snippet": {"description": "https://youtu.be/" + "F" * 11}},
          {"id": "F" * 11, "short": False, "public": True, "title": "కథ | Story", "snippet": {}}]
    if (promote.full_video(sv[0], sv) or {}).get("id") != "F" * 11 or promote.full_video(sv[0], [sv[0], {**sv[1], "public": False}]) \
            or "F" * 11 not in promote.short_comment("q?", sv[1]) or promote.short_comment("q?", None) != "q?":
        bad.append("promote: the full-video comment under Shorts is broken")
    from ytauto import series   # a Shorts series: public Shorts of a public video only, oldest first, two or more
    mk = lambda i, day, pub=True: {**sv[0], "id": i, "public": pub, "snippet": {**sv[0]["snippet"], "publishedAt": day}}  # noqa: E731
    if [[s["id"] for s in g[1]] for g in series.groups([mk("b", "2"), mk("a", "1"), mk("c", "3", False), sv[1]])] != [["a", "b"]] \
            or series.groups([mk("a", "1"), sv[1]]):
        bad.append("series.groups picks the wrong Shorts")
    from ytauto import analytics, thumb_v3   # thumbnail swaps: a missing b never blocks c; the best one wins at the end
    _th = analytics.THUMBS
    with tempfile.TemporaryDirectory() as td:
        analytics.THUMBS = Path(td)
        (Path(td) / "v").mkdir()
        (Path(td) / "v" / "c.jpg").write_bytes(b"x")
        nx = (analytics.next_thumb("v", "a"), analytics.next_thumb("v", "c"), analytics.next_thumb("v", "story"))
    analytics.THUMBS = _th
    hs = {"current": "c", "history": [{"from": "a", "to": "b", "ctr": 3.0}, {"from": "b", "to": "c", "ctr": 1.0}]}
    if nx != ("c", None, None) or analytics.best_thumb(hs, 2.0) != "a" or analytics.best_thumb(hs, 2.9) is not None:
        bad.append("analytics: the thumbnail swap picks the wrong picture")
    rr = [{"video_id": "k", "date": "20261223", "traffic_source_type": t, "video_thumbnail_impressions": i, "video_thumbnail_impressions_ctr": c}
          for t, i, c in (("3", "400", "0.045"), ("7", "7000", "0.01"), ("14", "30", "0.2"))]
    if analytics.sum_reach(rr, by_source=True) != {"k": {"home_impressions": 400, "home_ctr": 4.5, "suggested_impressions": 7000, "suggested_ctr": 1.0}} \
            or analytics.sum_reach(rr, {"k": "20261223"}, True):
        bad.append("analytics.sum_reach mixes home page clicks with other places")
    le = thumb_v3.lean({"few_words": True, "big": [["X", "white"]], "label": "q", "chips": [["1", "A"]], "tag": "T", "photos": [{"a": 1}, {"a": 2}]})
    if le["chips"] or le["tag"] or le["photos"] != [{"a": 1}] or thumb_v3.lean({"chips": [1]}) != {"chips": [1]}:
        bad.append("thumb_v3.lean must keep one photo and drop chips and tag, only with few_words")
    from .writer import ThumbDesign   # the render reads the validated board: the layout settings must survive it
    kept = ThumbDesign.model_validate({"subject": "x" * 60, "scene": "y" * 60, "big": [["X", "white"]], "label": "abc?", "chips": [["1", "A"]],
                                       "photos": [{"search": "abc", "title_has": "abc", "caption": "abc"}], "few_words": True, "layout": "story",
                                       "scene_only": True, "scene_photo": {"search": "abc"}, "scene_seed": 7}).model_dump()
    if not {"few_words", "layout", "scene_only", "scene_photo", "scene_seed"} <= set(kept):
        bad.append("writer.ThumbDesign loses few_words / layout / scene_only / scene_photo / scene_seed before the render")
    cl = thumb_v3.clean({"big": [["X", "white"]], "label": "q", "chips": [["1", "A"]], "tag": "T", "photos": [{}]})
    if cl["chips"] or cl["tag"] or cl["photos"] or cl["label"] != "q":
        bad.append("thumb_v3.clean must drop the small print and keep the question")
    if "98765 43210" in once or "x@y.in" in once or "https://a.in/9876543210" not in once:
        bad.append("promote.scrub: the owner's anonymity check is broken")
    from . import gpu_pull   # a stored first picture is kept; only a missing one is drawn
    _gp = (gpu_pull.status, gpu_pull._first_image, gpu_pull._frame, gpu_pull.clipstore.images, gpu_pull.clipstore.put_image)
    _sb = {"beats": [{"shots": [{"video": True, "video_prompt": f"v{n}", "prompt": "p", "clip_from": "still"}]} for n in "ab"]}
    _js, drawn = gpu_pull.jobs_for(_sb), []
    try:
        gpu_pull.status = lambda b: {"done": {}}
        gpu_pull._first_image = lambda sh, *a: drawn.append(sh["video_prompt"]) or Path("x")
        gpu_pull._frame = lambda src: b""
        gpu_pull.clipstore.images = lambda b: {_js[0]["id"]: "old"}
        gpu_pull.clipstore.put_image = lambda b, i, d: "new"
        gpu_pull.attach_images(_sb, "x", _js)
    finally:
        gpu_pull.status, gpu_pull._first_image, gpu_pull._frame, gpu_pull.clipstore.images, gpu_pull.clipstore.put_image = _gp
    if drawn != ["vb"] or [j.get("image") for j in _js] != ["old", "new"]:
        bad.append("gpu_pull.attach_images draws a stored first picture again")
    import hashlib
    from . import prompts
    if hashlib.sha1((prompts.STYLE_VID_ID + "|" + prompts.AVOID_ID).encode()).hexdigest()[:16] != "3c76a41cb6c88db1":
        bad.append("prompts.STYLE_VID_ID / AVOID_ID were edited: every made clip would be orphaned (edit STYLE_VID / "
                   "AVOID instead)")

    with tempfile.TemporaryDirectory() as td:
        bad += _start_job_problems(Path(td))

    for b in bad:
        print("FAIL", b)
    print("SELFCHECK", "PASSED" if not bad else f"FAILED ({len(bad)})")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
