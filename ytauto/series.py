"""Each story's Shorts as one series (2026-12-24, "find new tricks to get more followers").

YouTube shows a tappable "watch series" button on a Short that belongs to a Shorts-only show (Help answer 16590581), and
the viewer swipes on to the next part. Links in Shorts comments cannot be tapped, so this is the best way to keep a
stranger with us. `sync()` makes one public playlist per full video, only its own PUBLIC Shorts, oldest first.

BY HAND, once per playlist (no API for it): Studio > Content > Playlists > Options > "Add show features".
Looked in Studio 2026-12-26: this channel's playlist menu does not have that choice, so the "Published" mail no longer asks for it.
"""

from __future__ import annotations

import time

WRITES = 8   # a run: each playlist change costs 50 of the day's 10,000 API units


def groups(vids: list[dict]) -> list[tuple[dict, list[dict]]]:
    """[(public full video, its public Shorts oldest first)], only stories with two Shorts or more."""
    from .promote import full_video
    by: dict[str, tuple[dict, list[dict]]] = {}
    for v in vids:
        if v["short"] and v["public"] and (f := full_video(v, vids)):
            by.setdefault(f["id"], (f, []))[1].append(v)
    return [(f, sorted(s, key=lambda v: v["snippet"].get("publishedAt", ""))) for f, s in by.values() if len(s) >= 2]


def name(full: dict) -> str:
    te, _, en = (x.strip() for x in full["title"].partition("|"))
    return f"{te} | {en.replace("Full Story ", "")} Shorts".replace("|  Shorts", "| Telugu Shorts")[:150]


def _all(call, **kw) -> list[dict]:
    out, token = [], None
    while True:
        r = call().list(maxResults=50, pageToken=token, **kw).execute()
        out += r.get("items", [])
        if not (token := r.get("nextPageToken")):
            return out


def _add(yt, pid: str, vid: str) -> int:
    """One Short into the playlist. YouTube answers 409 when a playlist it just changed is changed again at once."""
    for wait in (3, 10, 20, 0):
        try:
            yt.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
            time.sleep(1.5)
            return 1
        except Exception as exc:  # noqa: BLE001 - the next hourly run sees what is missing
            err = str(exc)[:160]
            try:
                if vid in {i["contentDetails"]["videoId"] for i in _all(yt.playlistItems, part="contentDetails", playlistId=pid)}:
                    return 1   # it did go in
            except Exception:  # noqa: BLE001 - a playlist made a second ago answers 404
                pass
            time.sleep(wait)
    print(f"[series] {vid} not added: {err}")
    return 0


def sync(yt, vids: list[dict], dry: bool = False) -> int:
    have, n = None, 0
    for full, shorts in groups(vids):
        have = have if have is not None else _all(yt.playlists, part="snippet", mine=True)
        mark = f"https://youtu.be/{full['id']}"
        p = next((p for p in have if mark in p["snippet"].get("description", "") and "Shorts" in p["snippet"]["title"]), None)
        inside = {i["contentDetails"]["videoId"] for i in _all(yt.playlistItems, part="contentDetails", playlistId=p["id"])} if p else set()
        todo = [s for s in shorts if s["id"] not in inside]
        if dry:
            print(f"[series] {name(full)}: {'exists' if p else 'new'}, to add: {[s['title'][:30] for s in todo]}")
            continue
        if not todo or n >= WRITES:
            continue
        if not p:
            p = yt.playlists().insert(part="snippet,status", body={
                "snippet": {"title": name(full), "defaultLanguage": "te",
                            "description": f"ఈ కథలోని Shorts అన్నీ వరుసగా.\nAll the Shorts of this story, in order.\nపూర్తి వీడియో | Full video: {mark}"},
                "status": {"privacyStatus": "public"}}).execute()
            n += 1
            print(f"[series] made: {name(full)}")
            time.sleep(5)
        for s in todo[:max(0, WRITES - n)]:
            n += _add(yt, p["id"], s["id"])
    print(f"[series] {n} changes")
    return n
