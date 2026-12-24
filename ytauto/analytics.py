"""Analytics feedback loop (owner-approved 2026-11-28).

    python -m ytauto.analytics swap      # daily: 48 h+ old public videos with a weak thumbnail get the next variant
    python -m ytauto.analytics report    # weekly: what worked -> data/analytics.json (Phase A reads it)

Thumbnail click-through rate is NOT in the YouTube Analytics API; it's in the bulk YouTube Reporting API "reach"
report (thumbnail impressions + CTR per video per day, ~2 days delay, needs a reporting job created once).
Until reach data exists for a video, the swap falls back to views: a video under half the channel's median
48-hour views counts as weak.

Needs the OAuth scopes yt-analytics.readonly (+ youtube for thumbnails.set): the owner re-runs
`python -m ytauto.uploader login` once after this was added, then updates the YOUTUBE_REFRESH_TOKEN secret.
Swap candidates live in thumbs/<video_id>/{a,b,c}.jpg (written by ytauto.main at upload).
"""

from __future__ import annotations

import csv
import io
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from . import settings, uploader

THUMBS = settings.ROOT / "thumbs"
STATE = settings.ROOT / "data" / "thumb_swaps.json"
REPORT = settings.ROOT / "data" / "analytics.json"
CTR_FLOOR = 4.0          # % : below this after 48 h, try the next thumbnail
MIN_IMPRESSIONS = 300    # too few impressions = no verdict yet
WAIT_H = 48
RETENTION_MIN_VIEWS = 30   # YouTube returns no curve for tiny audiences


def _creds():
    from google.oauth2.credentials import Credentials
    info = uploader._client_info()
    return Credentials(token=None, refresh_token=settings.YOUTUBE_REFRESH_TOKEN, token_uri=uploader.TOKEN_URI,
                       client_id=info["client_id"], client_secret=info["client_secret"])  # refresh keeps the consented scopes


def _svc(name: str, ver: str):
    from googleapiclient.discovery import build
    return build(name, ver, credentials=_creds(), cache_discovery=False)


# ---------- reach (CTR) from the Reporting API ----------

def reach_ctr(since: dict[str, str] | None = None) -> dict[str, dict]:
    """{video_id: {"impressions": n, "ctr": %}} summed over every downloaded reach report; {} if none yet.
    since = {video_id: "YYYYMMDD"}: only days after that one, so a new thumbnail is not judged by the old one's clicks."""
    rep = _svc("youtubereporting", "v1")
    types = rep.reportTypes().list().execute().get("reportTypes", [])
    reach = next((t["id"] for t in types if "reach" in t["id"] and "basic" in t["id"]), None)
    if not reach:
        print("[analytics] no reach report type offered to this channel yet")
        return {}
    jobs = rep.jobs().list().execute().get("jobs", [])
    job = next((j for j in jobs if j["reportTypeId"] == reach), None)
    if not job:
        job = rep.jobs().create(body={"reportTypeId": reach, "name": "ytauto reach"}).execute()
        print(f"[analytics] created reporting job {job['id']} ({reach}); first data in ~2 days")
        return {}
    reports = rep.jobs().reports().list(jobId=job["id"]).execute().get("reports", [])
    agg: dict[str, dict] = {}
    from googleapiclient.http import MediaIoBaseDownload
    for r in reports[:14]:
        buf = io.BytesIO()
        req = rep.media().download(resourceName=" ")
        req.uri = r["downloadUrl"]
        dl = MediaIoBaseDownload(buf, req)
        done = False
        while not done:
            _, done = dl.next_chunk()
        for row in csv.DictReader(io.StringIO(buf.getvalue().decode("utf-8"))):
            vid = row.get("video_id")
            imp = float(row.get("video_thumbnail_impressions") or 0)
            ctr = float(row.get("video_thumbnail_impressions_ctr") or 0)
            if not vid or (row.get("date") or "99999999").replace("-", "") <= (since or {}).get(vid, ""):
                continue
            a = agg.setdefault(vid, {"impressions": 0.0, "clicks": 0.0})
            a["impressions"] += imp
            a["clicks"] += imp * (ctr if ctr <= 1 else ctr / 100)
    return {v: {"impressions": int(a["impressions"]), "ctr": round(100 * a["clicks"] / a["impressions"], 2)}
            for v, a in agg.items() if a["impressions"]}


# ---------- views fallback from the Analytics API ----------

def views_since_publish(ids: list[str]) -> dict[str, dict]:
    yt = uploader.service()
    out = {}
    for k in range(0, len(ids), 50):
        res = yt.videos().list(part="statistics,status,snippet", id=",".join(ids[k:k + 50])).execute()
        for v in res.get("items", []):
            out[v["id"]] = {"views": int(v["statistics"].get("viewCount", 0)),
                            "public": v["status"]["privacyStatus"] == "public",
                            "published": v["snippet"]["publishedAt"]}
    return out


def next_thumb(vid: str, cur: str) -> str | None:
    """The next spare that exists (a missing b must not block c)."""
    return next((x for x in "bc" if cur in "abc" and x > cur and (THUMBS / vid / f"{x}.jpg").exists()), None)


def best_thumb(st: dict, ctr_now: float) -> str | None:
    """Everything was tried: an earlier thumbnail that got clearly more clicks (15%+) than the current one, else None."""
    old = [h for h in st["history"] if h.get("ctr") and h["from"] != st["current"]]
    top = max(old, key=lambda h: h["ctr"], default=None)
    return top["from"] if top and top["ctr"] > 1.15 * ctr_now else None


def swap() -> int:
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    ids = [d.name for d in THUMBS.iterdir() if d.is_dir()] if THUMBS.exists() else []
    if not ids:
        print("[analytics] no videos with thumbnail variants yet")
        return 0
    info = views_since_publish(ids)
    try:
        ctr = reach_ctr({v: s["history"][-1]["at"][:10].replace("-", "") for v, s in state.items() if s["history"]})
    except Exception as exc:  # noqa: BLE001 - scope missing or API not enabled: views fallback only
        print(f"[analytics] reach report unavailable ({str(exc)[:160]}); using views only")
        ctr = {}
    now = datetime.now(timezone.utc)
    ages = {v: (now - datetime.fromisoformat(i["published"].replace("Z", "+00:00"))).total_seconds() / 3600
            for v, i in info.items()}
    early = sorted(i["views"] for v, i in info.items() if i["public"] and ages[v] >= WAIT_H)
    median = early[len(early) // 2] if early else 0
    from googleapiclient.http import MediaFileUpload
    yt = uploader.service()
    for vid, i in info.items():
        st = state.setdefault(vid, {"current": "a", "history": []})
        if not i["public"] or ages[vid] < WAIT_H * (1 + len(st["history"])):  # give each thumbnail its own 48 h
            continue
        c = ctr.get(vid)
        weak, why = False, ""
        if c and c["impressions"] >= MIN_IMPRESSIONS:
            weak, why = c["ctr"] < CTR_FLOOR, f"CTR {c['ctr']}% on {c['impressions']} impressions"
        elif median and len(early) >= 3:
            weak, why = i["views"] < 0.5 * median, f"{i['views']} views vs channel median {median}"
        nxt = next_thumb(vid, st["current"])
        if not weak or st.get("settled"):
            continue
        real = bool(c and c["impressions"] >= MIN_IMPRESSIONS)
        if not nxt:
            # no thumbnail left to try: the second title, once, and only on real click numbers (owner 2026-12-23)
            tf = THUMBS / vid / "title_b.txt"
            if tf.exists() and c and c["impressions"] >= MIN_IMPRESSIONS and not st.get("title"):
                new = tf.read_text(encoding="utf-8").strip()[:100]
                sn = yt.videos().list(part="snippet", id=vid).execute()["items"][0]["snippet"]
                body = {k: sn[k] for k in ("description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in sn}
                yt.videos().update(part="snippet", body={"id": vid, "snippet": {**body, "title": new}}).execute()
                st["title"] = new
                st["history"].append({"from": sn["title"], "to": new, "at": now.isoformat(timespec="minutes"), "why": why})
                print(f"[analytics] {vid}: title -> {new} ({why})")
                continue
            nxt = best_thumb(st, c["ctr"]) if real else None      # nothing left to try: back to the best one, for good
            if not nxt or not (THUMBS / vid / f"{nxt}.jpg").exists():
                continue
            st["settled"] = True
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(THUMBS / vid / f"{nxt}.jpg"),
                                                                     mimetype="image/jpeg")).execute()
        st["history"].append({"from": st["current"], "to": nxt, "at": now.isoformat(timespec="minutes"), "why": why,
                              **({"ctr": c["ctr"]} if real else {})})
        st["current"] = nxt
        print(f"[analytics] {vid}: thumbnail {st['history'][-1]['from']} -> {nxt} ({why})")
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")
    return 0


def report() -> int:
    """Last 28 days per video: views, watch time, % viewed, subs gained -> data/analytics.json (+ CTR when known)."""
    ya = _svc("youtubeAnalytics", "v2")
    end = date.today()
    res = ya.reports().query(ids="channel==MINE", startDate=str(end - timedelta(days=28)), endDate=str(end),
                             metrics="views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes",
                             dimensions="video", sort="-views", maxResults=50).execute()
    cols = [h["name"] for h in res.get("columnHeaders", [])]
    rows = [dict(zip(cols, r)) for r in res.get("rows", [])]
    titles = {}
    if rows:
        yt = uploader.service()
        for k in range(0, len(rows), 50):
            got = yt.videos().list(part="snippet", id=",".join(r["video"] for r in rows[k:k + 50])).execute()
            titles.update({v["id"]: v["snippet"]["title"] for v in got.get("items", [])})
    try:
        ctr = reach_ctr()
    except Exception:  # noqa: BLE001
        ctr = {}
    for r in rows:
        r["title"] = titles.get(r["video"], "")
        r.update({f"thumb_{k}": v for k, v in (ctr.get(r["video"]) or {}).items()})
        if r.get("views", 0) >= RETENTION_MIN_VIEWS:   # where viewers leave (critic.py maps it to a beat)
            try:
                cur = ya.reports().query(ids="channel==MINE", startDate=str(end - timedelta(days=28)), endDate=str(end),
                                         metrics="audienceWatchRatio", dimensions="elapsedVideoTimeRatio",
                                         filters=f"video=={r['video']}").execute()
                r["retention"] = [[round(a, 2), round(b, 3)] for a, b in cur.get("rows", [])]
            except Exception as exc:  # noqa: BLE001 - the curve is a bonus, never fatal
                print(f"[analytics] retention curve for {r['video']} failed: {exc}")
    by_pct = sorted(rows, key=lambda r: -r.get("averageViewPercentage", 0))
    data = {"week_ending": str(end), "videos": rows,
            "best_retention": [r["title"] for r in by_pct[:5]],
            "most_subscribers": [r["title"] for r in sorted(rows, key=lambda r: -r.get("subscribersGained", 0))[:5]],
            "weakest_retention": [r["title"] for r in by_pct[-3:]] if len(by_pct) > 5 else []}
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in data.items() if k != "videos"}, ensure_ascii=False, indent=1))
    return 0


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    cmd = (sys.argv[1:] or ["swap"])[0]
    return {"swap": swap, "report": report}[cmd]()


if __name__ == "__main__":
    sys.exit(main())
