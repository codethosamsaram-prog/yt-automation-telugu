"""Owner 2026-12-18: "reduce 25 clips per video to 18". Trim already-written boards to 18 clip shots: keep every hero
clip and every clip already made in the clip store, drop the rest evenly spread (the shot stays as its AI still /
real photo). Other clip ids don't change (id = prompt + seed of the remaining shots)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ytauto import clipstore  # noqa: E402

TARGET = 18
BOARDS = {"boards/2026-12-14.json": "lepakshi", "boards/queue/ramappa.json": "ramappa",
          "boards/queue/konark.json": "konark", "boards/queue/kailasa.json": "kailasa",
          "boards/queue/richest.json": "richest"}

for path, bid in BOARDS.items():
    p = ROOT / path
    b = json.loads(p.read_text(encoding="utf-8"))
    st = clipstore.state(bid)
    made_beats = {j.get("beat") for j in st.get("jobs") or [] if j["id"] in (st.get("done") or {})}
    clips = [(i, k, sh) for i, bt in enumerate(b["beats"]) for k, sh in enumerate(bt.get("shots") or [])
             if sh.get("clip") or sh.get("video")]
    keep = [c for c in clips if c[2].get("hero") or c[0] in made_beats]
    cand = [c for c in clips if c not in keep]
    drop_n = len(clips) - TARGET
    if drop_n <= 0:
        print(path, len(clips), "clips: nothing to trim"); continue
    step = len(cand) / drop_n
    drop = [cand[int(step * n + step / 2)] for n in range(drop_n)]
    for i, k, sh in drop:
        for key in ("clip", "video", "clip_from", "hero"):
            sh.pop(key, None)
        if sh.get("search"):          # a real-photo clip becomes a plain real photo ('still' only described the clip)
            sh.pop("still", None)
    p.write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{path}: {len(clips)} -> {len(clips) - drop_n} clips (kept {len(keep)} hero/made; dropped beats "
          f"{[i for i, _, _ in drop]})")
