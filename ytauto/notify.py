"""Emails to the owner (Gmail SMTP with an app password). Links are HMAC-signed so only the owner's email can use them.

    python -m ytauto.notify record --board boards/2026-11-27.json    # "today's script is ready" + recorder link
    python -m ytauto.notify review                                   # private video link + "Yes, publish" button
    python -m ytauto.notify failed --why "QA failed" --url <run url>

Env: GMAIL_USER, GMAIL_APP_PASSWORD, NOTIFY_TO (defaults to GMAIL_USER), LINK_SECRET, RECORDER_URL.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import html
import json
import os
import re
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

from . import runlog, settings


def sign(msg: str) -> str:
    return hmac.new(os.environ["LINK_SECRET"].encode(), msg.encode(), hashlib.sha256).hexdigest()[:32]


def _base() -> str:
    return os.environ["RECORDER_URL"].rstrip("/")


def recorder_link(day: str) -> str:
    return f"{_base()}/?d={day}&k={sign('rec:' + day)}"


def publish_link(video_id: str, shorts: list[str] | None = None, comment: str = "") -> str:
    """The "Yes, publish" link. With shorts: they take the next free 8 AM / 1 PM / 6 PM / 9 PM IST slots;
    with comment: the channel posts it under the video once it is public (owner 2026-12-16)."""
    from urllib.parse import quote
    sh = ",".join(shorts or [])
    return (f"{_base()}/api/publish?v={video_id}&sh={sh}&c={quote(comment)}"
            f"&s={sign(f'pub2:{video_id}:{sh}:{comment}')}")


def studio_link(video_id: str) -> str:
    """The Studio edit page, where a Short's Related video (the tappable link to the full video) is set."""
    return f"https://studio.youtube.com/video/{video_id}/edit"


def _button(url: str, text: str, color: str = "#E5484D") -> str:
    return (f'<a href="{html.escape(url)}" style="display:inline-block;background:{color};color:#fff;'
            f'padding:16px 28px;border-radius:12px;font:600 18px sans-serif;text-decoration:none">{text}</a>')


def english(text: str) -> str:
    """Mails are in English only (owner 2026-12-24): "<Telugu hook> | <English title>" becomes the English title; other Telugu goes out."""
    text = re.sub(r"(?:\d+ )?[\u0c00-\u0c7f][^<>|\n]*\|\s*", "", text)
    return re.sub(r"[\u0c00-\u0c7f][\u0c00-\u0c7f\u200b-\u200d\s.,!?]*", "(Telugu text) ", text)


def name(title: str) -> str:
    """A video's short English name for a mail."""
    return re.sub(r"\s*#Shorts|\s+Telugu(?=\s*(#|$))", "", english(title), flags=re.I).strip()


def send(subject: str, body_html: str, attach: Path | list[Path] | None = None) -> None:
    subject, body_html = english(subject), english(body_html)
    user = os.environ["GMAIL_USER"]
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = f"YT Robot <{user}>", os.getenv("NOTIFY_TO") or user, subject
    msg.set_content("Open this email in an app that shows HTML.")
    msg.add_alternative(f'<div style="font:16px/1.5 sans-serif;max-width:560px">{body_html}</div>', subtype="html")
    for a in (attach if isinstance(attach, list) else [attach] if attach else []):
        if a.exists():
            mt, st = {".mp3": ("audio", "mpeg"), ".wav": ("audio", "wav")}.get(a.suffix.lower(), ("image", "jpeg"))
            msg.add_attachment(a.read_bytes(), maintype=mt, subtype=st, filename=a.name)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=60) as s:
        s.login(user, os.environ["GMAIL_APP_PASSWORD"].replace(" ", ""))
        s.send_message(msg)
    print(f"[notify] sent: {subject}")


def record(board_path: Path) -> None:
    board = json.loads(board_path.read_text(encoding="utf-8"))
    day = board_path.stem
    words = sum(len(b["narration"].split()) for b in board["beats"])
    mins = words / 1.56 / 60
    send(f"🎙️ Record today's video: {name(board['title'])[:70]}",
         f"<h2>{html.escape(board['title'])}</h2>"
         f"<p>{len(board['beats'])} lines · about {mins:.0f} min of talking.</p>"
         f"<p>Open the link, press the red button, read the line, press again. When every line is done, "
         f"press <b>Make my video</b>. The cloud does the rest and emails you the video.</p>"
         f"<p>{_button(recorder_link(day), '🎙️ Open recorder')}</p>"
         f"<p style='color:#888;font-size:13px'>Quiet room · phone 15-20 cm from your mouth · airplane mode on.</p>")


def pick_link(day: str) -> str:
    return f"{_base()}/pick.html?d={day}&k={sign('pick:' + day)}"


def topics(path: Path) -> None:
    """Morning email: today's topic ideas; the owner picks one (or writes his own) before any script is written."""
    data = json.loads(path.read_text(encoding="utf-8"))
    day = path.name.split(".")[0]
    rows = "".join(
        f"<li style='margin-bottom:12px'><b style='font-size:17px'>{html.escape(t.get('title_te', ''))}</b><br>"
        f"{html.escape(t.get('title_en', ''))}<br><span style='color:#666;font-size:14px'>{html.escape(t.get('why', ''))}</span></li>"
        for t in data.get("topics", []))
    ready = []          # owner 2026-12-15: the ready queued scripts are offered too
    for f in sorted((path.parent / "queue").glob("*.json")):
        try:
            b = json.loads(f.read_text(encoding="utf-8"))
            ready.append((b.get("queue_order", 99), b.get("title") or b.get("topic") or f.stem))
        except Exception:  # noqa: BLE001
            pass
    ready_html = ("<h3>📦 Ready scripts (fastest)</h3><ul style='padding-left:20px'>" + "".join(
        f"<li style='margin-bottom:8px'><b>{html.escape(t)}</b></li>" for _, t in sorted(ready)) + "</ul>"
        "<h3>💡 New ideas</h3>") if ready else ""
    send(f"🗳️ Pick today's topic ({len(ready)} ready + {len(data.get('topics', []))} ideas)" if ready
         else f"🗳️ Pick today's topic ({len(data.get('topics', []))} ideas)",
         f"<h2>Which story should we make today?</h2>{ready_html}<ol style='padding-left:20px'>{rows}</ol>"
         f"<p>Tap below to choose a ready script or an idea, or write your own topic and notes. "
         f"The script is written only after you choose.</p>"
         f"<p>{_button(pick_link(day), '🗳️ Choose a topic', '#30A46C')}</p>")


def review() -> None:
    # the newest run log that uploaded something (test renders upload too but never enter history.json)
    entry = None
    logs = sorted(settings.LOGS.glob("run_*.json"), key=lambda f: f.stat().st_mtime, reverse=True)
    if logs:   # 2026-12-18: a skipped render re-sent an old video's email; only THIS run's upload gets one
        last = json.loads(logs[0].read_text(encoding="utf-8"))
        if last.get("status") == "skipped" or not (last.get("youtube") or {}).get("video_id"):
            print(f"[notify] {logs[0].name}: nothing uploaded in this run ({last.get('status')}); no review email")
            return
    for f in logs:
        run = json.loads(f.read_text(encoding="utf-8"))
        if (run.get("youtube") or {}).get("video_id"):
            entry = {"video_id": run["youtube"]["video_id"], "title": run.get("title", ""),
                     "shorts": run["youtube"].get("shorts") or [], "comment": run["youtube"].get("comment") or ""}
            break
    entry = entry or next(e for e in reversed(runlog.history()) if e.get("video_id"))
    vid = entry["video_id"]
    shorts = entry.get("shorts") or []
    thumbs = [p for p in [settings.OUTPUT / "thumbnail.jpg", *sorted(settings.OUTPUT.glob("thumb_*.jpg"))] if p.exists()][:3]
    send(f"✅ Video ready for review: {name(entry.get('title', vid))[:70]}",
         f"<h2>{html.escape(entry.get('title', ''))}</h2>"
         f"<p>Uploaded as <b>private</b>. Watch it first (you're signed in to YouTube on your phone):</p>"
         f"<p>{_button(f'https://youtu.be/{vid}', '▶ Watch the video', '#3E63DD')}</p>"
         f"<p>Happy with it? One tap makes it public"
         + (f", then its {len(shorts)} Shorts go public by themselves at the next free times (<b>8 AM, 1 PM, 6 PM, 9 PM</b>)" if shorts else "")
         + (", and the channel posts a question comment under it (pin it in YouTube Studio)" if entry.get("comment") else "")
         + f":</p><p>{_button(publish_link(vid, [s['video_id'] for s in shorts], entry.get('comment', '')), '✅ Yes, publish')}</p>"
         + "".join(f"<hr><p><b>Short {n}:</b> {html.escape(sh.get('title', ''))}</p>"
                   f"<p>{_button(sh['url'], '▶ Watch', '#3E63DD')} "
                   f"{_button(studio_link(sh['video_id']), '🔗 Connect to full video', '#6E56CF')}</p>"
                   for n, sh in enumerate(shorts, 1))
         + ("<p style='color:#666;font-size:14px'>⏰ No need to publish Shorts one by one: spread out, each gets its own "
            "push. If you make the video public in YouTube Studio, still tap “Yes, publish” once to schedule them.</p>"
            if shorts else "")
         # owner 2026-12-23: YouTube has no API for a Short's "Related video", so he sets it in Studio
         + (f"<p style='color:#666;font-size:14px'>🔗 <b>Connect each Short</b> (on a computer, after the full video is "
            f"public): open it, Show more → <b>Related video</b> → pick <b>{html.escape(entry.get('title', ''))}</b> → Save.</p>"
            if shorts else "")
         + (f"<hr><p><b>3 thumbnails attached.</b> For more views: YouTube Studio → this video → Thumbnail → "
            f"<b>Test &amp; Compare</b> → add all 3. YouTube keeps the one people click most.</p>" if len(thumbs) > 1 else "")
         + f"<p style='color:#888;font-size:13px'>Not happy? Do nothing — it stays private.</p>",
         attach=thumbs)


def failed(why: str, url: str) -> None:
    send("⚠️ Today's video failed",
         f"<p>{html.escape(why)}</p><p>{_button(url, 'See what happened', '#3E63DD') if url else ''}</p>")


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("record")
    r.add_argument("--board", type=Path, required=True)
    sub.add_parser("review")
    t = sub.add_parser("topics")
    t.add_argument("--file", type=Path, required=True)
    f = sub.add_parser("failed")
    f.add_argument("--why", default="The render stopped.")
    f.add_argument("--url", default="")
    a = ap.parse_args()
    if a.cmd == "record":
        record(a.board)
    elif a.cmd == "review":
        review()
    elif a.cmd == "topics":
        topics(a.file)
    else:
        failed(a.why, a.url)
    return 0


if __name__ == "__main__":
    sys.exit(main())
