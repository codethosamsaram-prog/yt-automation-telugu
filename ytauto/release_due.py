"""Has a scheduled video or Short gone public since the promoter last started? (2026-12-26: the ISRO Short waited 50 minutes for
the question and the full-video line under it; its first viewers never saw them.)

    python -m ytauto.release_due <epoch of the last promoter start>     # prints "yes" or "no"

The watchdog asks this while it waits for its next hour. Standard library only: nothing to install there."""
import json
import sys
import time
from datetime import datetime
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1] / "data" / "autopublish.json"
SETTLE = 120      # seconds YouTube gets to really make it public
LOOK_BACK = 3600  # older ones were handled by the hourly run


def due(book: dict, last_start: float, now: float) -> bool:
    """True when a release is 2-60 minutes old and the promoter has not started since it was really public."""
    for v in book.values():
        if v.get("status") in ("rejected", "failed"):
            continue
        for at in [v.get("publish_at"), *(v.get("shorts_at") or [])]:
            if at:
                ready = datetime.fromisoformat(at).timestamp() + SETTLE
                if last_start < ready <= now <= ready + LOOK_BACK:
                    return True
    return False


if __name__ == "__main__":
    print("yes" if due(json.loads(BOOK.read_text(encoding="utf-8")), float(sys.argv[1] or 0), time.time()) else "no")
