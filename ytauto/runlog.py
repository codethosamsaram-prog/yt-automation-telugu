"""Run log (logs/run_YYYYMMDD.json) and the covered-topic history (logs/history.json)."""

from __future__ import annotations

import json
import traceback
from datetime import datetime
from pathlib import Path
from typing import Any

from . import settings

HISTORY = settings.LOGS / "history.json"


class RunLog:
    def __init__(self) -> None:
        self.path = settings.LOGS / f"run_{settings.today()}.json"
        try:   # a held board can render on a day another video already went up: never overwrite that upload's log
            if self.path.exists() and (json.loads(self.path.read_text(encoding="utf-8")).get("youtube") or {}).get("video_id"):
                self.path = settings.LOGS / f"run_{settings.today()}_{datetime.now().strftime('%H%M%S')}.json"
        except (ValueError, OSError):
            pass
        self.data: dict[str, Any] = {"date": settings.today(), "started": _now(), "events": [], "status": "running"}
        self.save()

    def event(self, step: str, msg: str, **extra: Any) -> None:
        entry = {"t": _now(), "step": step, "msg": msg, **extra}
        self.data["events"].append(entry)
        print(f"[{step}] {msg}", flush=True)
        self.save()

    def set(self, key: str, value: Any) -> None:
        self.data[key] = value
        self.save()

    def fail(self, step: str, exc: BaseException) -> None:
        self.data.setdefault("errors", []).append(
            {"t": _now(), "step": step, "error": f"{type(exc).__name__}: {exc}", "trace": traceback.format_exc().replace(str(Path.home()), "~")})   # public repo: no user name
        print(f"[{step}] ERROR {type(exc).__name__}: {exc}", flush=True)
        self.save()

    def save(self) -> None:
        self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding="utf-8")


def _now() -> str:
    return datetime.now(settings.TZ).isoformat(timespec="seconds")


def history() -> list[dict[str, Any]]:
    if not HISTORY.exists():
        return []
    try:
        return json.loads(HISTORY.read_text(encoding="utf-8"))
    except ValueError:
        return []


def add_history(entry: dict[str, Any]) -> None:
    items = [h for h in history() if not (h.get("date") == entry.get("date") and h.get("topic") == entry.get("topic"))]
    items.append(entry)
    HISTORY.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def already_made(topic: str | None, since: str = "") -> bool:
    """Owner 2026-12-18: a video that was already made (uploaded once, any day) never gets NEW AI clips; a re-render
    reuses the clips it has and only improves the editing. New videos get new clips."""
    return bool(topic) and any(h.get("topic") == topic and h.get("video_id") and str(h.get("date", "")) >= since for h in history())


def uploaded_today(topic: str | None = None) -> dict[str, Any] | None:
    """Was a video uploaded today? With `topic`: was THIS script already uploaded today (clips-first, 2026-12-18: a
    held board renders on a later day, so another board's upload today must not block this one)."""
    return next((h for h in history() if h.get("date") == settings.today() and h.get("video_id")
                 and (topic is None or h.get("topic") == topic)), None)
