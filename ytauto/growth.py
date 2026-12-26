"""Small free growth boosts on every upload (owner 2026-12-16: "more views and subscribers").

* Playlists by category: the video joins its category's playlist (created on first use, public), so a viewer who
  finishes one video gets the next in the same series (session watch time is what YouTube rewards).
* The question comment: a board's "comment" (or a default question) travels in the "Yes, publish" link; the Vercel
  publish endpoint posts it under the video once it is public. The API can't pin a comment: pin it in Studio.
End screens are not in the YouTube API: set them once per video in Studio, or not at all.
"""

from __future__ import annotations

PLAYLISTS = {
    "temple": ("ఆలయ రహస్యాలు | Temple Mysteries", "Telugu deep dives into India's temple mysteries."),
    "museum": ("మ్యూజియం నిధులు | Museum Treasures", "The stories behind the world's great museum treasures."),
    "richest": ("చరిత్రలో ధనవంతులు | Richest in History", "The richest people of every era, in Telugu."),
    "mahabharata": ("మహాభారతం తెలియని కథలు | Untold Mahabharata", "Lesser-known Mahabharata stories, with their sources."),
    "moral": ("షాకింగ్ నీతి కథలు | Shocking Moral Stories", "Old stories with twists, and the moral of each."),
    "culture": ("అద్భుత సంస్కృతులు | Hidden Cultures", "Little-known human cultures and customs."),
    "history": ("చరిత్ర రహస్యాలు | History Mysteries", "Wars, lost cities and mysteries of history, in Telugu."),
    "heroes": ("వీరుల కథలు | Real Heroes & Operations", "India's real forces, heroes and operations, in Telugu."),
    "space": ("అంతరిక్ష రహస్యాలు | Space Mysteries", "ISRO, the Moon and the mysteries of space, in Telugu."),
    "whatif": ("ఇలా జరిగితే? | What If", "What would really happen if...? Answers from science and history, in Telugu."),
    "news": ("వార్త వెనుక అసలు కథ | Behind the News", "The real story behind a big news event, in Telugu."),
}
DEFAULT_COMMENT = ("ఈ కథలో మిమ్మల్ని ఎక్కువగా ఆశ్చర్యపరిచిన నిజం ఏది? 👇 కామెంట్‌లో చెప్పండి. "
                   "తర్వాత ఏ రహస్యం గురించి వీడియో చేయాలి?")


def comment(board: dict) -> str:
    return (board.get("comment") or DEFAULT_COMMENT).strip()[:500]


def old_copies(items: list[dict], video_id: str, title: str) -> list[str]:
    """Playlist entries (not videos) of PRIVATE earlier uploads of the same story: same Telugu title before the "|"."""
    hook = lambda t: t.split("|")[0].strip()  # noqa: E731
    return [i["id"] for i in items if i["status"]["privacyStatus"] == "private" and hook(title)
            and i["snippet"]["resourceId"]["videoId"] != video_id and hook(i["snippet"]["title"]) == hook(title)]


def add_to_playlist(yt, video_id: str, board: dict, log) -> str | None:
    """Put the video in its category playlist (created if missing). Never raises."""
    cat = board.get("category") or "history"
    title, desc = PLAYLISTS.get(cat, PLAYLISTS["history"])
    te, en = (x.strip() for x in title.split("|"))   # the words people search stand in the playlist's own text
    desc = f"తెలుగులో {te}: ఆధారాలతో, ఒక్కో వీడియోలో ఒక పూర్తి కథ.\n{en} in Telugu. {desc} One full story per video."
    try:
        pid = None
        req = yt.playlists().list(part="snippet", mine=True, maxResults=50)
        while req is not None and not pid:
            resp = req.execute()
            pid = next((p["id"] for p in resp.get("items", []) if p["snippet"]["title"] == title), None)
            req = yt.playlists().list_next(req, resp)
        if not pid:
            pid = yt.playlists().insert(part="snippet,status", body={
                "snippet": {"title": title, "description": desc, "defaultLanguage": "te"},
                "status": {"privacyStatus": "public"}}).execute()["id"]
        # owner 2026-12-25: three Kailasa copies stood in one playlist. A new copy takes the place of its private older ones.
        for item in old_copies(yt.playlistItems().list(part="snippet,status", playlistId=pid, maxResults=50).execute().get("items", []),
                               video_id, board.get("title") or ""):
            yt.playlistItems().delete(id=item).execute()
        yt.playlistItems().insert(part="snippet", body={"snippet": {
            "playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}}).execute()
        log.event("growth", f"added to playlist '{title}'")
        return pid
    except Exception as exc:  # noqa: BLE001
        log.event("growth", f"playlist skipped: {str(exc)[:200]}")
        return None
