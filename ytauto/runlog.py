"""Run log (logs/run_YYYYMMDD.json) and the covered-topic history (logs/history.json)."""

from __future__ import annotations

import json
import traceback
from datetime import datetime
from typing import Any

from . import settings

HISTORY = settings.LOGS / "history.json"


class RunLog:
    def __init__(self) -> None:
        self.path = settings.LOGS / f"run_{settings.today()}.json"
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
            {"t": _now(), "step": step, "error": f"{type(exc).__name__}: {exc}", "trace": traceback.format_exc()})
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


def uploaded_today() -> dict[str, Any] | None:
    return next((h for h in history() if h.get("date") == settings.today() and h.get("video_id")), None)
