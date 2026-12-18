"""Owner 2026-12-18 evening: "use only 5-10 AI clips per video, reduce Modal usage, focus on editing". Trim the
queued boards to 10 clip shots with 2-4 heroes: beat 0's clip stays hero, up to 3 more heroes evenly spread, then the
other clips evenly spread (made ones preferred). Dropped shots stay as their AI still / real photo. Lepakshi
(boards/2026-12-14.json) is already rendered and is left alone."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ytauto import clipstore  # noqa: E402

TARGET, HEROES = 10, 4
BOARDS = {"boards/2026-12-14.json": "lepakshi", "boards/queue/ramappa.json": "ramappa", "boards/queue/konark.json": "konark",
          "boards/queue/kailasa.json": "kailasa", "boards/queue/richest.json": "richest"}


def spread(items: list, n: int) -> list:
    if n <= 0:
        return []
    if n >= len(items):
        return list(items)
    step = len(items) / n
    return [items[int(step * k + step / 2)] for k in range(n)]


for path, bid in BOARDS.items():
    p = ROOT / path
    if not p.exists():
        print(path, "missing"); continue
    b = json.loads(p.read_text(encoding="utf-8"))
    st = clipstore.state(bid)
    made_beats = {j.get("beat") for j in st.get("jobs") or [] if j["id"] in (st.get("done") or {})}
    clips = [(i, k) for i, bt in enumerate(b["beats"]) for k, sh in enumerate(bt.get("shots") or [])
             if sh.get("clip") or sh.get("video")]
    shot = lambda c: b["beats"][c[0]]["shots"][c[1]]  # noqa: E731
    heroes = [c for c in clips if shot(c).get("hero")]
    first = [c for c in clips if c[0] == min(i for i, _ in clips)][:1]          # the opening clip is always a hero
    rest_h = [c for c in heroes if c not in first]
    hero = first + spread(rest_h, HEROES - len(first))
    others = [c for c in clips if c not in hero]
    made = [c for c in others if c[0] in made_beats]
    pick = spread(made, TARGET - len(hero))
    pick += spread([c for c in others if c not in pick], TARGET - len(hero) - len(pick))
    keep = set(hero + pick)
    for c in clips:
        sh = shot(c)
        if c in keep:
            sh["hero"] = c in hero
            if not sh["hero"]:
                sh.pop("hero")
            continue
        for key in ("clip", "video", "clip_from", "hero"):
            sh.pop(key, None)
        if sh.get("search"):          # a real-photo clip becomes a plain real photo ('still' only described the clip)
            sh.pop("still", None)
    p.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{path}: {len(clips)} -> {len(keep)} clips, {len(hero)} hero (made kept: "
          f"{sum(1 for c in keep if c[0] in made_beats)}), beats {sorted(i for i, _ in keep)}")
