"""Settings: config.json (committed) + environment / local .env (free-tier keys, never committed)."""

from __future__ import annotations

import json
import os
import platform
import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
LOGS = ROOT / "logs"
OUTPUT = ROOT / "output"
WORK = ROOT / "work"
ASSETS = ROOT / "assets"
MUSIC = ASSETS / "music"
FONTS = ASSETS / "fonts"
for _d in (DATA, LOGS, OUTPUT, WORK, MUSIC, FONTS):
    _d.mkdir(parents=True, exist_ok=True)


def _load_dotenv() -> None:
    env = ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_dotenv()


def env(name: str, default: str = "") -> str:
    return os.environ.get(name, default).strip()


CFG: dict = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))

# Only free-tier services are ever called. There is deliberately no setting for paid providers.
BUDGET = "zero_extra_cost"
CF_ACCOUNT_ID = env("CF_ACCOUNT_ID")
CF_API_TOKEN = env("CF_API_TOKEN")
# Cloudflare accounts for AI images, in order: the owner's, then friends' accounts they chose to lend
# (CF_BACKUP_1_ACCOUNT_ID / CF_BACKUP_1_API_TOKEN ... _3). A backup is only used after the one before it is out.
CF_ACCOUNTS = [(a, t) for a, t in [(CF_ACCOUNT_ID, CF_API_TOKEN)] + [
    (env(f"CF_BACKUP_{i}_ACCOUNT_ID"), env(f"CF_BACKUP_{i}_API_TOKEN")) for i in (1, 2, 3)] if a and t]
HF_TOKEN = env("HF_TOKEN")
PEXELS_API_KEY = env("PEXELS_API_KEY")
PIXABAY_API_KEY = env("PIXABAY_API_KEY")
# The Google OAuth client file (client_secret_*.json): a path to it, or its JSON text.
YOUTUBE_CLIENT_SECRET = env("YOUTUBE_CLIENT_SECRET")
YOUTUBE_REFRESH_TOKEN = env("YOUTUBE_REFRESH_TOKEN")

TZ = ZoneInfo(CFG["publish"]["timezone"])
LANG = CFG.get("language", "te")
FPS = 30
W, H = (1920, 1080) if CFG.get("format", "long") == "long" else (1080, 1920)

# Caption / thumbnail font. libass shapes Telugu correctly (Pillow without raqm can't).
CAPTION_FONT = env("CAPTION_FONT") or ("Nirmala UI" if platform.system() == "Windows" else "Noto Sans Telugu")

# Wikimedia rejects agents without a contact URL.
USER_AGENT = env("USER_AGENT") or "ytauto-docs-bot/1.0 (open-source research script; https://www.mediawiki.org/wiki/API:Etiquette)"


def binary(name: str) -> str:
    """Locate ffmpeg / ffprobe on PATH (same code on Windows and Linux)."""
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"{name} not found on PATH (Linux: apt-get install -y ffmpeg)")
    return path


def today() -> str:
    return datetime.now(TZ).strftime("%Y%m%d")
