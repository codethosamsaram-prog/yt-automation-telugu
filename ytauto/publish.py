"""SEO description: Claude's 3 paragraphs + timed chapters + sources + media credits + AI disclosure."""

from __future__ import annotations

import json
from typing import Any

from . import settings


def _ts(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


def chapters(board: dict[str, Any]) -> list[tuple[str, str]]:
    """YouTube chapters: first at 0:00, at least 3, each at least 10 s long."""
    out: list[tuple[float, str]] = []
    for idx, title in enumerate(board["chapters"]):
        first = next((b for b in board["beats"] if b["chapter"] == idx), None)
        if not first:
            continue
        start = 0.0 if not out else first["start"]
        if out and start - out[-1][0] < 10:
            continue
        out.append((start, title))
    return [(_ts(s), t) for s, t in out] if len(out) >= 3 else []


def search_words(board: dict[str, Any]) -> str:
    """The words Telugu people type for this story (`search_te`; data/search_te.json for boards written before it)."""
    if board.get("search_te"):
        return board["search_te"].strip()
    f = settings.ROOT / "data" / "search_te.json"
    return json.loads(f.read_text(encoding="utf-8")).get(board.get("topic"), "") if f.exists() else ""


def description(board: dict[str, Any], credits: list[dict]) -> str:
    parts = list(board["description"])
    # the ~120 characters YouTube shows in search and under the video: the title's question + an open loop, not the
    # answer (owner 2026-12-19 "new techniques"; the facts follow in the next paragraphs)
    hook = (board.get("title") or "").split("|")[0].strip()
    if hook and hook[-1] in "?!" and not parts[0].startswith(hook):
        en = board["title"].partition("|")[2].strip()
        parts.insert(0, f"{hook} అసలు నిజం ఏమిటో ఈ వీడియోలో చూడండి." + (f"\n{en}: the real story is in this video." if en else ""))
    if words := search_words(board):   # the searched Telugu words near the top: the Telugu title often lacks the name
        parts.insert(1, words)
    ch = chapters(board)
    if ch:
        parts.append("⏱️ Chapters\n" + "\n".join(f"{t} {name}" for t, name in ch))
    if board.get("sources"):
        parts.append("📚 Sources\n" + "\n".join(f"• {s['title']}: {s['url']}" for s in board["sources"]))
    if board.get("music_credit"):   # the licence asks for it: before the long list, so it is never cut off
        parts.append(board["music_credit"])
    lines = []
    names = {"wikimedia": "Wikimedia Commons", "nasa": "NASA Image Library", "openverse": "Openverse"}
    for c in {c.get("file") + c["provider"]: c for c in credits if c["provider"] in names}.values():
        lines.append(f"• {c['file'].removeprefix('File:')} - {c['author']} ({c['license']}, {names[c['provider']]})")
    for c in {c.get("source"): c for c in credits if c["provider"] in ("pexels", "pixabay")}.values():
        lines.append(f"• Video by {c.get('author') or 'unknown'} on {c['provider'].title()}")
    if lines:
        parts.append("📷 Footage & image credits\n" + "\n".join(lines))
    if any(c.get("ai") for c in credits):
        parts.append("Some scenes are AI-generated illustrations for storytelling (disclosed as altered/synthetic content).")
    parts.append(" ".join("#" + t.replace(" ", "") for t in board["tags"][:3]))
    text = "\n\n".join(parts)
    if len(text) > 4900:  # credits are the longest part: trim them, never the chapters
        text = text[:4850].rsplit("\n", 1)[0] + "\n…"
    return text
