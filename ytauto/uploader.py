"""YouTube Data API v3 (google-api-python-client): upload, thumbnail, synthetic-media disclosure, 19:30 IST slot.

    python -m ytauto.uploader login     # one time on a computer with a browser; prints YOUTUBE_REFRESH_TOKEN
    python -m ytauto.uploader whoami    # checks the token and prints the channel it posts to
"""

from __future__ import annotations

import http.server
import json
import secrets
import sys
import threading
import urllib.parse
import webbrowser
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import requests

from . import settings

TOKEN_URI = "https://oauth2.googleapis.com/token"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
# full YouTube access: upload + make public (the "Yes, publish" button) + delete. Upload-only could not publish.
SCOPES = ["https://www.googleapis.com/auth/youtube",
          "https://www.googleapis.com/auth/youtube.force-ssl",       # 2026-12-16: subtitle tracks + the question comment
          "https://www.googleapis.com/auth/yt-analytics.readonly"]   # + analytics (2026-11-28): ytauto.analytics
P = settings.CFG["publish"]


class UploadError(RuntimeError):
    pass


def _client_info() -> dict[str, str]:
    raw = settings.YOUTUBE_CLIENT_SECRET
    if not raw:
        raise UploadError("YOUTUBE_CLIENT_SECRET is not set (path to, or JSON of, the Google OAuth client file)")
    text = Path(raw).read_text(encoding="utf-8") if not raw.lstrip().startswith("{") and Path(raw).exists() else raw
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise UploadError("YOUTUBE_CLIENT_SECRET is neither a readable file nor JSON") from exc
    info = data.get("installed") or data.get("web") or data
    if not info.get("client_id") or not info.get("client_secret"):
        raise UploadError("YOUTUBE_CLIENT_SECRET has no client_id / client_secret")
    return info


def have_credentials() -> bool:
    try:
        _client_info()
    except UploadError:
        return False
    return bool(settings.YOUTUBE_REFRESH_TOKEN)


def service():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build

    if not settings.YOUTUBE_REFRESH_TOKEN:
        raise UploadError("YOUTUBE_REFRESH_TOKEN is not set (run: python -m ytauto.uploader login)")
    info = _client_info()
    creds = Credentials(token=None, refresh_token=settings.YOUTUBE_REFRESH_TOKEN, token_uri=TOKEN_URI,
                        client_id=info["client_id"], client_secret=info["client_secret"])
    # no scopes on refresh: an older token (consented before analytics was added) must keep uploading
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def slot(now: datetime | None = None) -> str | None:
    """None = publish now (inside the peak window); else the next 19:30 IST slot as RFC 3339 UTC."""
    now = now or datetime.now(settings.TZ)
    hh, mm = (int(x) for x in P["peak_slot"].split(":"))
    today = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
    if today - timedelta(minutes=5) <= now <= today + timedelta(minutes=P.get("publish_now_window_minutes", 30)):
        return None
    target = today if now < today - timedelta(minutes=5) else today + timedelta(days=1)
    return target.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def upload(video: Path, thumb: Path | None, *, title: str, description: str, tags: list[str], synthetic: bool,
           log, notify: bool = True) -> dict[str, Any]:
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload

    yt = service()
    # review mode (owner's rule 2026-11-26): upload PRIVATE with no schedule; it goes public only when the owner
    # presses "Yes, publish" in the review email (ytauto.review). Never auto-publish while review is on.
    review = bool(P.get("review", True))
    publish_at = None if review else slot()
    status: dict[str, Any] = {"privacyStatus": P.get("privacy", "public"), "selfDeclaredMadeForKids": False,
                              "embeddable": True, "license": "youtube",
                              # altered / synthetic content disclosure for realistic AI scenes
                              "containsSyntheticMedia": synthetic}
    if review:
        status["privacyStatus"] = "private"
    elif publish_at:
        status.update(privacyStatus="private", publishAt=publish_at)
    body = {"snippet": {"title": title[:100], "description": description[:4900], "tags": tags[:30],
                        "categoryId": str(P.get("category_id", "27")), "defaultLanguage": settings.LANG,
                        "defaultAudioLanguage": settings.LANG},
            "status": status}
    log.event("publish", f"uploading; publishAt={publish_at or 'now'}; containsSyntheticMedia={synthetic}")
    # YouTube sends a subscriber at most 3 upload notifications per channel in 24 hours (Help 7389684), and with more
    # uploads it says to switch some off: Shorts pass notify=False, so the daily full video keeps its notification.
    req = yt.videos().insert(part="snippet,status", body=body, notifySubscribers=notify,
                             media_body=MediaFileUpload(str(video), mimetype="video/mp4", chunksize=16 * 1024 * 1024,
                                                        resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk(num_retries=5)
    vid = resp["id"]
    log.event("publish", f"uploaded https://youtu.be/{vid} privacy={resp.get('status', {}).get('privacyStatus')}")
    thumb_ok = bool(thumb)
    try:
        if thumb:  # Shorts upload without one (YouTube picks a frame)
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
    except HttpError as exc:
        thumb_ok = False
        log.event("publish", f"thumbnail not set ({exc.status_code}); phone-verify the channel to allow custom thumbnails")
    return {"video_id": vid, "url": f"https://youtu.be/{vid}", "publish_at": publish_at, "review": review,
            "privacy": resp.get("status", {}).get("privacyStatus"), "thumbnail_set": thumb_ok, "synthetic": synthetic}


# ---------- one-time login (needs a browser, so run it on your own computer) ----------

def login() -> None:
    info = _client_info()
    state = secrets.token_urlsafe(16)
    result: dict[str, str] = {}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(self.path).query))
            if q.get("state") == state:
                result.update(q)
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h2>Done. You can close this tab and go back to the terminal.</h2>")

        def log_message(self, *a):
            pass

    server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
    redirect = f"http://127.0.0.1:{server.server_port}"
    url = AUTH_URL + "?" + urllib.parse.urlencode({
        "client_id": info["client_id"], "redirect_uri": redirect, "response_type": "code", "scope": " ".join(SCOPES),
        "access_type": "offline", "prompt": "consent select_account", "state": state})
    print("Opening the browser. Sign in and PICK THE CHANNEL THAT SHOULD POST.\nIf it doesn't open, visit:\n" + url)
    webbrowser.open(url)
    t = threading.Thread(target=server.handle_request)
    t.start()
    t.join(timeout=600)
    if "code" not in result:
        sys.exit(f"No authorization code received ({result.get('error', 'timeout')}).")
    data = requests.post(TOKEN_URI, timeout=30, data={
        "code": result["code"], "client_id": info["client_id"], "client_secret": info["client_secret"],
        "redirect_uri": redirect, "grant_type": "authorization_code"}).json()
    if "refresh_token" not in data:
        sys.exit(f"Token exchange failed: {json.dumps(data)[:300]}")
    env = settings.ROOT / ".env"
    lines = [ln for ln in (env.read_text(encoding="utf-8").splitlines() if env.exists() else [])
             if not ln.startswith("YOUTUBE_REFRESH_TOKEN=")]
    env.write_text("\n".join(lines + [f"YOUTUBE_REFRESH_TOKEN={data['refresh_token']}"]) + "\n", encoding="utf-8")
    print("Saved YOUTUBE_REFRESH_TOKEN to .env (also add it to the cloud routine's environment).")


if __name__ == "__main__":
    if (sys.argv[1:] or ["whoami"])[0] == "login":
        login()
    else:
        ch = service().channels().list(part="snippet,statistics", mine=True).execute()["items"][0]
        print(f"{ch['snippet']['title']} ({ch['id']}): {ch['statistics'].get('subscriberCount')} subscribers")
