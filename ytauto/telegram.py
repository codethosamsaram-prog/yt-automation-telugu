"""Telegram channel: every public video and Short of ours is announced there by our own bot (owner 2026-12-26).

Free, official Bot API. Nothing happens until the secrets TG_BOT_TOKEN + TG_CHANNEL are saved:

    python -m ytauto.telegram setup     # the owner runs this once: asks for the key, saves it on GitHub, never prints it
    python -m ytauto.telegram post      # promote.yml, every hour: at most one post per run
    python -m ytauto.telegram check     # is the key fine, which channel is it?

Only what is already PUBLIC on YouTube, full videos first, 5 posts a day at most, 2 hours apart, 08-22 IST. The bot posts in our
own channel only: it never writes to people or to other groups.
"""

from __future__ import annotations

import html
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta

from . import settings

STATE = settings.ROOT / "data" / "telegram.json"
REPO = os.getenv("GITHUB_REPOSITORY", "codethosamsaram-prog/yt-automation-telugu")
PER_DAY, GAP_H, HOURS = 5, 2, range(8, 22)
CHANNEL = "https://www.youtube.com/@TeluguDiscoverX"


def text(title: str, vid: str, short: bool) -> str:
    te, _, en = title.replace("#Shorts", "").partition("|")
    url = f"https://youtube.com/shorts/{vid}" if short else f"https://youtu.be/{vid}"
    head = "⚡ చిన్న కథ | Short" if short else "🎬 పూర్తి వీడియో | Full video"
    lines = [f"{head}\n<b>{html.escape(te.strip())}</b>"] + ([html.escape(en.strip())] if en.strip() else [])
    return "\n".join(lines) + f'\n\n▶️ {url}\n\n<a href="{CHANNEL}">TeluguDiscoverX ని సబ్‌స్క్రైబ్ చేసుకోండి | Subscribe</a>'


def pick(promo: dict, state: dict, now: datetime) -> tuple[dict, bool] | None:
    """(video, is it a Short) to announce next, or None. Full videos before Shorts, the newest first."""
    posted = state.get("posted", {})
    times = [datetime.fromisoformat(p["at"]) for p in posted.values()]
    if now.hour not in HOURS or sum(t.date() == now.date() for t in times) >= PER_DAY:
        return None
    if times and now - max(times) < timedelta(hours=GAP_H):
        return None
    for key, short in (("videos", False), ("shorts", True)):
        for v in sorted(promo.get(key) or [], key=lambda v: v["age_h"]):
            if v["id"] not in posted:
                return v, short
    return None


def _call(token: str, method: str, **params) -> dict:
    """The key is part of the address, so no error text of `requests` may ever reach a log (run logs are public)."""
    import requests
    try:
        d = requests.post(f"https://api.telegram.org/bot{token}/{method}", json=params, timeout=60).json()
    except (requests.RequestException, ValueError) as exc:
        raise RuntimeError(f"Telegram did not answer ({type(exc).__name__})") from None
    if not d.get("ok"):
        raise RuntimeError(f"Telegram said {d.get('error_code')}: {str(d.get('description', ''))[:200]}")
    return d["result"]


def post() -> int:
    token, chat = os.getenv("TG_BOT_TOKEN", "").strip(), os.getenv("TG_CHANNEL", "").strip()
    if not token or not chat:
        print("[telegram] no channel key yet: nothing to do")
        return 0
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    now = datetime.now(settings.TZ)
    got = pick(json.loads((settings.ROOT / "data" / "promote.json").read_text(encoding="utf-8")), state, now)
    if not got:
        print("[telegram] nothing to post now")
        return 0
    v, short = got
    # written down BEFORE sending: a lost answer must never announce the same video twice
    rec = state.setdefault("posted", {})[v["id"]] = {"at": now.isoformat(timespec="minutes")}
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rec["message"] = _call(token, "sendMessage", chat_id=chat, text=text(v["title"], v["id"], short), parse_mode="HTML")["message_id"]
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[telegram] posted {v['id']}")
    return 0


def check(token: str = "", chat: str = "") -> int:
    token, chat = token or os.getenv("TG_BOT_TOKEN", ""), chat or os.getenv("TG_CHANNEL", "")
    me = _call(token, "getMe")
    c = _call(token, "getChat", chat_id=chat)
    m = _call(token, "getChatMember", chat_id=chat, user_id=me["id"])
    if c.get("type") != "channel" or m.get("status") != "administrator" or not m.get("can_post_messages"):
        print("[telegram] the bot is not an administrator of this channel with 'Post messages'. Add it, then try again.")
        return 1
    print(f"[telegram] fine: channel {c.get('title')} (@{c.get('username')})")
    return 0


def setup() -> int:
    """The owner types the key in their own window. It goes straight to GitHub's secret store and is never printed."""
    from getpass import getpass
    chat = "@" + input("Channel address (for example TeluguDiscoverX): ").strip().removeprefix("https://t.me/").lstrip("@")
    token = getpass("Bot key from BotFather (you will not see it while typing): ").strip()
    if check(token, chat):
        return 1
    login = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}   # as in facebook.py
    for name, value in (("TG_CHANNEL", chat), ("TG_BOT_TOKEN", token)):
        subprocess.run(["gh", "secret", "set", name, "-R", REPO], input=value, text=True, check=True, env=login)
    print("Done. The robot posts the newest public video within a few hours.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit({"post": post, "check": check, "setup": setup}[sys.argv[1] if len(sys.argv) > 1 else "post"]())
    except RuntimeError as exc:
        print(f"[telegram] {exc}")
        raise SystemExit(1) from None
