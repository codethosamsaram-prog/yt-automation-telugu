"""YouTube Music without a new account (outside-YouTube research, 2026-12-23): one playlist holds every public full
video and is marked as a podcast, so YouTube Music can show the stories as audio episodes.

YouTube wants a square playlist picture before a playlist can be a podcast (research/outside_youtube.md). Shorts are left out.
"""

from __future__ import annotations

from pathlib import Path

COVER = Path(__file__).resolve().parent.parent / "assets" / "podcast_cover.jpg"
TITLE = "తెలుగు కథలు పాడ్‌కాస్ట్ | Telugu Hidden Knowledge Podcast"
DESC = ("గుడులు, మహాభారతం, చరిత్ర, అంతరిక్షం... దాగిన నిజాలు తెలుగులో, వినడానికి వీలుగా.\n\n"
        "Telugu stories about temples, the Mahabharata, history and space, made for listening. "
        "The narrator is an AI voice; research and scripts are made with the help of AI, with sources in every episode.")


def _playlist(yt) -> dict | None:
    token = None
    while True:
        r = yt.playlists().list(part="snippet,status", mine=True, maxResults=50, pageToken=token).execute()
        for p in r.get("items", []):
            if p["snippet"]["title"] == TITLE:
                return p
        token = r.get("nextPageToken")
        if not token:
            return None


def _episodes(yt, pid: str) -> set[str]:
    ids, token = set(), None
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=pid, maxResults=50, pageToken=token).execute()
        ids |= {x["contentDetails"]["videoId"] for x in r.get("items", [])}
        token = r.get("nextPageToken")
        if not token:
            return ids


def missing(videos: list[dict], have: set[str]) -> list[dict]:
    """Public full videos not in the podcast yet, oldest first."""
    return sorted((v for v in videos if v["public"] and not v["short"] and v.get("seconds", 0) >= 240 and v["id"] not in have),
                  key=lambda v: -v["age_h"])


def sync(yt, videos: list[dict]) -> str:
    p = _playlist(yt)
    todo = missing(videos, _episodes(yt, p["id"]) if p else set())
    if not p:
        if not todo:
            return ""
        p = yt.playlists().insert(part="snippet,status", body={
            "snippet": {"title": TITLE, "description": DESC, "defaultLanguage": "te"},
            "status": {"privacyStatus": "public"}}).execute()
        print("[podcast] playlist made")
    pid = p["id"]
    for v in todo:
        yt.playlistItems().insert(part="snippet", body={"snippet": {
            "playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": v["id"]}}}).execute()
        print(f"[podcast] episode added: {v['id']}")
    if p["status"].get("podcastStatus") != "enabled":
        from googleapiclient.http import MediaFileUpload
        if not yt.playlistImages().list(part="snippet", parent=pid).execute().get("items"):
            yt.playlistImages().insert(part="snippet", body={"snippet": {
                "playlistId": pid, "type": "hero"}},   # width and height are refused
                media_body=MediaFileUpload(str(COVER), mimetype="image/jpeg")).execute()
            print("[podcast] cover set")
        r = yt.playlists().update(part="snippet,status", body={
            "id": pid, "snippet": {"title": TITLE, "description": DESC, "defaultLanguage": "te"},
            "status": {"privacyStatus": "public", "podcastStatus": "enabled"}}).execute()
        print(f"[podcast] status: {r['status'].get('podcastStatus')}")
    return pid
