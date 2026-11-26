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


def publish_link(video_id: str) -> str:
    return f"{_base()}/api/publish?v={video_id}&s={sign('pub:' + video_id)}"


def _button(url: str, text: str, color: str = "#E5484D") -> str:
    return (f'<a href="{html.escape(url)}" style="display:inline-block;background:{color};color:#fff;'
            f'padding:16px 28px;border-radius:12px;font:600 18px sans-serif;text-decoration:none">{text}</a>')


def send(subject: str, body_html: str, attach: Path | None = None) -> None:
    user = os.environ["GMAIL_USER"]
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = f"YT Robot <{user}>", os.getenv("NOTIFY_TO") or user, subject
    msg.set_content("Open this email in an app that shows HTML.")
    msg.add_alternative(f'<div style="font:16px/1.5 sans-serif;max-width:560px">{body_html}</div>', subtype="html")
    if attach and attach.exists():
        msg.add_attachment(attach.read_bytes(), maintype="image", subtype="jpeg", filename=attach.name)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=60) as s:
        s.login(user, os.environ["GMAIL_APP_PASSWORD"].replace(" ", ""))
        s.send_message(msg)
    print(f"[notify] sent: {subject}")


def record(board_path: Path) -> None:
    board = json.loads(board_path.read_text(encoding="utf-8"))
    day = board_path.stem
    words = sum(len(b["narration"].split()) for b in board["beats"])
    mins = words / 1.56 / 60
    send(f"🎙️ Record today's video: {board['title'][:70]}",
         f"<h2>{html.escape(board['title'])}</h2>"
         f"<p>{len(board['beats'])} lines · about {mins:.0f} min of talking.</p>"
         f"<p>Open the link, press the red button, read the line, press again. When every line is done, "
         f"press <b>Make my video</b>. The cloud does the rest and emails you the video.</p>"
         f"<p>{_button(recorder_link(day), '🎙️ Open recorder')}</p>"
         f"<p style='color:#888;font-size:13px'>Quiet room · phone 15-20 cm from your mouth · airplane mode on.</p>")


def review() -> None:
    entry = next(e for e in reversed(runlog.history()) if e.get("video_id"))
    vid = entry["video_id"]
    send(f"✅ Video ready for review: {entry.get('title', vid)[:70]}",
         f"<h2>{html.escape(entry.get('title', ''))}</h2>"
         f"<p>Uploaded as <b>private</b>. Watch it first (you're signed in to YouTube on your phone):</p>"
         f"<p>{_button(f'https://youtu.be/{vid}', '▶ Watch the video', '#3E63DD')}</p>"
         f"<p>Happy with it? One tap makes it public:</p>"
         f"<p>{_button(publish_link(vid), '✅ Yes, publish')}</p>"
         f"<p style='color:#888;font-size:13px'>Not happy? Do nothing — it stays private.</p>",
         attach=settings.OUTPUT / "thumbnail.jpg")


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
    f = sub.add_parser("failed")
    f.add_argument("--why", default="The render stopped.")
    f.add_argument("--url", default="")
    a = ap.parse_args()
    if a.cmd == "record":
        record(a.board)
    elif a.cmd == "review":
        review()
    else:
        failed(a.why, a.url)
    return 0


if __name__ == "__main__":
    sys.exit(main())
