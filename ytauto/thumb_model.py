"""What do the Telugu thumbnails that win have in common? (owner 2026-12-27: "train on the 100000s of telugu thumbnail which gained more click rate").
Runs in thumbmodel.yml on GitHub, never on his laptop.

    python -m ytauto.thumb_model collect [--few 6]    # channels, videos, their marks -> work/videos.json
    python -m ytauto.thumb_model look <k> <n>         # part k of n: fetch the pictures, measure them -> work/part<k>.npz
    python -m ytauto.thumb_model learn [--few 1]      # compare, test on unseen channels -> data/thumb_model.json, research/THUMB_MODEL.md
    python -m ytauto.thumb_model learn --ours         # the same on videos like ours only -> data/thumb_model_ours.json, research/THUMB_MODEL_OURS.md

THE CLICK RATE OF OTHER CHANNELS IS PRIVATE: YouTube shows it to the owner only. The mark here = views against the same channel's normal at that time
(topic_model.marks). Views also depend on the topic, so every number is given twice: as it is, and after taking away what the TITLE alone explains.
FULL videos only: the Shorts feed shows no thumbnail. Pictures, titles and views stay on the GitHub machines; the repo gets only what was learned."""

from __future__ import annotations

import io
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

from . import settings
from . import topic_model as tm

WORK, OUT, PAGE, FOUND = settings.ROOT / "work", settings.DATA / "thumb_model.json", settings.ROOT / "research" / "THUMB_MODEL.md", settings.DATA / "telugu_channels_wide.json"
UNITS, PER_CHANNEL, CHANNELS = 6500, 4000, 400
ASK = ("తెలుగు కథలు", "తెలుగు స్టోరీ", "ఆసక్తికరమైన విషయాలు", "నిజ జీవిత కథ", "రహస్యాలు తెలుగు", "పురాణ కథలు తెలుగు", "రామాయణం కథ తెలుగు", "మహాభారతం తెలుగు", "గరుడ పురాణం తెలుగు", "దేవాలయం చరిత్ర",
       "top 10 telugu", "unknown facts telugu", "interesting facts telugu", "amazing facts telugu", "psychology telugu", "health facts telugu", "human body telugu", "ancient history telugu", "indian history telugu",
       "kings history telugu", "world war telugu", "scam story telugu", "business case study telugu", "success story telugu", "life story telugu", "horror story telugu", "ghost story telugu", "aliens telugu",
       "universe telugu", "nasa isro telugu", "technology explained telugu", "geography telugu", "country facts telugu", "village telugu documentary", "travel documentary telugu", "wild animals telugu",
       "snakes telugu", "ocean mystery telugu", "treasure telugu", "accident case telugu", "serial killer telugu", "court case telugu", "explained in telugu", "motivational story telugu", "moral stories telugu",
       "money telugu explained", "farming success telugu", "inventions telugu", "archaeology telugu", "hindu mythology telugu")
# (name for a person, what a picture WITH it looks like, what one WITHOUT it looks like) for CLIP
LOOKS = {
    "a shocked or scared face": ("a close-up of a person with a shocked, open-mouthed scared face", "a close-up of a person with a calm neutral face"),
    "a person looking at you": ("a person looking straight into the camera", "a scene with no people"),
    "one single big subject": ("one single large subject filling the picture", "a crowded collage of many small pictures"),
    "two things side by side": ("a split picture comparing two things side by side", "one single scene"),
    "a red arrow or circle": ("a thumbnail with a red arrow or a red circle pointing at something", "a plain photo without arrows or circles"),
    "real photo, not drawn": ("a real photograph", "a digital painting or cartoon illustration"),
    "glowing fantasy look": ("a glowing dramatic fantasy digital artwork", "an ordinary documentary photograph"),
    "an old photo": ("an old black and white historical photograph", "a modern colour photograph"),
    "a map": ("a map", "a photo of a scene"),
    "an animal": ("a photo of an animal", "a photo without animals"),
    "a temple or god": ("a Hindu temple or a Hindu god", "a modern city or a room"),
    "money or gold": ("gold, treasure or bundles of money", "a scene without money or gold"),
    "danger, fire, blood": ("danger, fire, explosion or blood", "a peaceful calm scene"),
    "a dark night scene": ("a dark night scene", "a bright daylight scene"),
    "space": ("outer space, planets and stars", "a scene on the ground"),
    "an attractive woman": ("a portrait of a woman", "a portrait of a man"),
    "a mystery shape": ("a mysterious hidden silhouette in shadow", "a clear well-lit subject"),
    "before and after or a question": ("a thumbnail with a big question mark", "a thumbnail without a question mark"),
}
# Seen on the sheets of the first full run (2026-12-27): these picked the wrong pictures (plants and phones as "an animal"), so nobody may learn from them.
BROKEN = {"an animal", "a person looking at you", "one single big subject", "before and after or a question"}
# Yes/no looks: the picture must fit the first line better than all the others together. The sheet shows a random sample of the "yes" pictures.
OTHERS = ("a photo of a person", "a photo of plants or food", "a photo of a phone or a machine", "a slide with only text", "a modern building or a street", "a landscape")
KINDS = {
    "an animal (yes/no)": ("a photo of a wild animal such as a tiger, snake, shark or elephant",),
    "a skull or skeleton": ("a human skull or a skeleton",),
    "an alien or monster": ("an alien or a monster creature",),
    "a stone statue or carving": ("an ancient stone statue or stone carving",),
    "an old temple or ruin": ("an ancient stone temple or ruins",),
    "a painted god or hero": ("a painting of a Hindu god or a mythological warrior",),
    "a collage of many photos": ("a collage of many small photos",),
}
# "Videos like ours" by title: these themes of topic_model.THEMES, and none of the words of lessons, songs, films, horoscopes, phones and children's stories.
OURS = ("what if", "secret, spies, operations", "experiments", "mystery, unsolved", "survival", "escape, prison", "crime, murder", "heist, fraud", "disaster, crash", "war, army", "space", "body, mind, death", "temples, gods",
        "epics", "kings, history", "real person's life", "animals")
NOT_LIKE_OURS = (r"class\b|syllabus|exam|model paper|constable|appsc|tspsc|\bdsc\b|group.?[1-4]\b|current affairs|\bgk\b|\bquiz|\bbits?\b|recruit|\bjobs?\b|\bsongs?\b|bhakti|stotra|trailer|teaser|full movie|movie scene|\bscenes?\b|\blive\b|"
                 r"rasi|horoscope|unboxing|review|mobile|phone|\b5g\b|kids|cartoon|rhymes|moral stor|recipe|stock market|trading|పాటలు|స్తోత్ర|రాశి|జాతక|నీతి కథ|కరెంట్ అఫైర్స్")
PIXEL = ("bright", "strong contrast", "strong colours", "much red", "much yellow", "much blue", "much black", "busy, many details", "has a face", "faces (number)", "a big face", "text area", "text pieces (number)", "height of the biggest text")
SHARE = {"has a face"}      # yes/no; the others compare each channel's top third with its bottom third


def channels(yt) -> list[dict]:
    if FOUND.exists():
        return json.loads(FOUND.read_text(encoding="utf-8"))["channels"]
    base, hits = json.loads(tm.FOUND.read_text(encoding="utf-8"))["channels"], {}
    for q in ASK:
        try:
            for it in yt.search().list(part="snippet", q=q, type="video", order="viewCount", relevanceLanguage="te", regionCode="IN", maxResults=50, videoDuration="medium").execute(num_retries=2)["items"]:
                hits[it["snippet"]["channelId"]] = hits.get(it["snippet"]["channelId"], 0) + 1
        except Exception as exc:  # noqa: BLE001
            print(f"[thumb] search {q}: {str(exc)[:120]}", flush=True)
            break
    have, new = {c["id"] for c in base}, []
    ids = [i for i in sorted(hits, key=lambda k: -hits[k]) if i not in have]
    for k in range(0, len(ids), 50):
        for ch in yt.channels().list(part="snippet,statistics", id=",".join(ids[k:k + 50])).execute(num_retries=2).get("items", []):
            st = ch["statistics"]
            if not tm.NOT_OURS.search(ch["snippet"]["title"]) and int(st.get("videoCount", 0)) >= 40:
                new.append({"id": ch["id"], "name": ch["snippet"]["title"], "subs": int(st.get("subscriberCount", 0)), "found": hits[ch["id"]]})
    new.sort(key=lambda c: (-min(c["found"], 3), -c["subs"]))
    print(f"[thumb] {len(base)} known channels + {len(new)} new", flush=True)
    return (base + new)[:CHANNELS]


def collect(few: int) -> int:
    from . import uploader
    yt = uploader.service()
    chs = [c for c in (json.loads(tm.FOUND.read_text(encoding="utf-8"))["channels"] if few else channels(yt)) if "zee" not in c["name"].lower()]
    tm.UNITS, tm.PER_CHANNEL, tm.find_channels = (few * 12 if few else UNITS), (300 if few else PER_CHANNEL), lambda _yt: chs
    keep, tm.FOUND = tm.FOUND, WORK / "good.json"          # collect() writes the channels that passed its Telugu check there
    WORK.mkdir(exist_ok=True)
    videos, info = tm.collect(yt, few)
    tm.FOUND = keep
    if not few and not FOUND.exists() and (WORK / "good.json").exists():
        d = json.loads((WORK / "good.json").read_text(encoding="utf-8"))
        d["about"] = "Telugu channels the thumbnail training learns from (ytauto/thumb_model.py). Delete this file to search again."
        FOUND.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rows = [v for v in tm.marks([v for v in videos if v["seconds"] >= 180], datetime.now(settings.TZ))]
    (WORK / "videos.json").write_text(json.dumps({"units": info["units"], "seen": len(videos), "rows": rows}, ensure_ascii=False), encoding="utf-8")
    print(f"[thumb] {len(videos):,} videos seen, {len(rows):,} full ones with a mark, {len({v['channel'] for v in rows})} channels", flush=True)
    return 0 if rows else 1


def fetch(vid: str) -> bytes | None:
    import requests
    for _ in range(2):
        try:
            r = requests.get(f"https://i.ytimg.com/vi/{vid}/mqdefault.jpg", timeout=15)
            if r.status_code == 200 and len(r.content) > 1500:       # the grey "no picture" is smaller
                return r.content
            if r.status_code == 404:
                return None
        except requests.RequestException:
            pass
    return None


def measure(im, face, text) -> list[float]:
    """The PIXEL numbers of one 320x180 picture (BGR)."""
    import cv2
    import numpy as np
    hsv, grey = cv2.cvtColor(im, cv2.COLOR_BGR2HSV), cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    vivid, area = (s > 120) & (v > 90), im.shape[0] * im.shape[1]
    _, f = face.detect(im)
    sizes = [float(b[2] * b[3]) / area for b in f] if f is not None else []
    boxes, _ = text.detect(im)
    rects = [cv2.minAreaRect(np.array(b, dtype=np.float32))[1] for b in boxes]
    return [v.mean() / 255, grey.std() / 255, s.mean() / 255, (vivid & ((h < 8) | (h > 172))).mean(), (vivid & (h > 20) & (h < 34)).mean(), (vivid & (h > 95) & (h < 130)).mean(), (v < 40).mean(),
            (cv2.Canny(grey, 80, 180) > 0).mean(), float(bool(sizes)), len(sizes), max(sizes, default=0.0), min(1.0, sum(a * b for a, b in rects) / area), len(rects), max((min(a, b) for a, b in rects), default=0.0) / im.shape[0]]


def look(k: int, n: int) -> int:
    import cv2
    import numpy as np
    from PIL import Image
    from sentence_transformers import SentenceTransformer
    rows = json.loads((WORK / "videos.json").read_text(encoding="utf-8"))["rows"][k::n]
    clip = SentenceTransformer("clip-ViT-B-32")
    face = cv2.FaceDetectorYN.create(str(WORK / "face.onnx"), "", (320, 180), .7)
    text = cv2.dnn.TextDetectionModel_DB(cv2.dnn.readNet(str(WORK / "text.onnx")))
    text.setBinaryThreshold(.3).setPolygonThreshold(.5).setMaxCandidates(60).setUnclipRatio(2.0)
    text.setInputParams(1 / 255.0, (320, 192), (123.675, 116.28, 103.53))
    ids, emb, px = [], [], []
    with ThreadPoolExecutor(16) as pool:
        for a in range(0, len(rows), 256):
            part = [(r, b) for r, b in zip(rows[a:a + 256], pool.map(lambda r: fetch(r["id"]), rows[a:a + 256])) if b]
            pics = []
            for r, b in part:
                try:
                    im = Image.open(io.BytesIO(b)).convert("RGB").resize((320, 180))
                    m = measure(np.asarray(im)[..., ::-1].copy(), face, text)
                except Exception as exc:  # noqa: BLE001 - one broken picture must not stop 25,000
                    print(f"[thumb] {r['id']}: {str(exc)[:80]}")
                    continue
                ids.append(r["id"]), px.append(m), pics.append(im)
            if pics:
                emb.append(clip.encode(pics, batch_size=64, normalize_embeddings=True, show_progress_bar=False).astype("float32"))
            if a % 2560 == 0:
                print(f"[thumb] part {k}: {len(ids):,} of {len(rows):,}", flush=True)
    np.savez(WORK / f"part{k}.npz", ids=np.array(ids), emb=np.concatenate(emb), px=np.array(px, dtype="float32"))
    return 0 if len(ids) > .8 * len(rows) else 1


def effect(x, y, by: dict, yes_no: bool) -> dict | None:
    """Inside every channel: mean mark of the third with the most of it minus the third with the least (or with minus without)."""
    import numpy as np
    d, n = [], 0
    for i in by.values():
        if yes_no:
            hi, lo = i[x[i] > 0], i[x[i] <= 0]
        else:
            o = i[np.argsort(x[i], kind="stable")]
            t = len(o) // 3
            lo, hi = o[:t], o[-t:]
            if not t or x[hi].mean() <= x[lo].mean():
                continue
        if len(hi) >= 10 and len(lo) >= 10:
            d.append(y[hi].mean() - y[lo].mean())
            n += len(hi) + len(lo)
    if len(d) < 5:
        return None
    d, rng = np.array(d), np.random.default_rng(3)
    boot = np.median(d[rng.integers(0, len(d), (2000, len(d)))], axis=1)
    return {"times": round(float(2 ** np.median(d)), 3), "low": round(float(2 ** np.quantile(boot, .025)), 3), "high": round(float(2 ** np.quantile(boot, .975)), 3), "agree": round(float((d > 0).mean()), 2), "channels": len(d), "videos": n}


def outside(x, y, g):
    """Predictions for every channel from a model that never saw it."""
    import numpy as np
    names, g = sorted(set(g)), np.array(g)
    np.random.default_rng(7).shuffle(names)
    p = np.zeros(len(y))
    for k in range(5):
        h = np.isin(g, names[k::5])
        p[h] = tm.fit(x[~h], y[~h])(x[h])
    return p


def sheet(rows: list[dict], name: str) -> None:
    from PIL import Image
    w = Image.new("RGB", (6 * 320, 7 * 180))
    for k, r in enumerate(rows[:42]):
        if b := fetch(r["id"]):
            w.paste(Image.open(io.BytesIO(b)).convert("RGB").resize((320, 180)), (k % 6 * 320, k // 6 * 180))
    w.save(WORK / f"sheet_{name}.jpg", quality=80)


def spread(rows: list[dict], order, per: int = 2, n: int = 42) -> list[dict]:
    out, seen = [], {}
    for i in order:
        c = rows[i]["channel"]
        if seen.get(c, 0) < per:
            seen[c] = seen.get(c, 0) + 1
            out.append(rows[i])
        if len(out) == n:
            break
    return out


def like_ours(title: str) -> bool:
    return not re.search(NOT_LIKE_OURS, title, re.I) and any(re.search(tm.THEMES[k], title, re.I) for k in OURS)


def learn(few: int, ours: bool = False) -> int:
    import numpy as np
    from sentence_transformers import SentenceTransformer
    src = json.loads((WORK / "videos.json").read_text(encoding="utf-8"))
    parts = [np.load(p) for p in sorted(WORK.glob("part*.npz"))]
    at = {v: k for k, v in enumerate(np.concatenate([p["ids"] for p in parts]))}
    emb, px = np.concatenate([p["emb"] for p in parts]).astype("float64"), np.concatenate([p["px"] for p in parts]).astype("float64")
    rows = [r for r in src["rows"] if r["id"] in at and (not ours or like_ours(r["title"]))]
    k = [at[r["id"]] for r in rows]
    emb, px, y, g = emb[k], px[k], np.array([r["mark"] for r in rows]), [r["channel"] for r in rows]
    if len(rows) < (100 if few else 3000 if ours else 20000):
        print(f"::warning::[thumb] only {len(rows)} pictures: nothing saved")
        return 1
    by = {n: np.where(np.array(g) == n)[0] for n in sorted(set(g))}
    t = SentenceTransformer(tm.MODEL).encode([tm.clean(r["title"]) for r in rows], batch_size=128, normalize_embeddings=True, show_progress_bar=False).astype("float64")
    pt = outside(t, y, g)
    slope = float(np.polyfit(pt, y, 1)[0])
    rest = y - max(slope, 0) * pt                                   # what the title does not explain
    agree = lambda p, q: float(np.median([tm.spearman(p[i], q[i]) for i in by.values() if len(i) >= 25]))  # noqa: E731
    test = {"title": agree(pt, y), "picture": agree(outside(emb, y, g), y), "both": agree(outside(np.hstack([t, emb]), y, g), y), "picture, title taken away": agree(outside(emb, rest, g), rest),
            "chance": agree(outside(emb, np.random.default_rng(1).permutation(y), g), y)}
    clip = SentenceTransformer("clip-ViT-B-32")
    new = np.array([r["at"][:4] >= "2025" for r in rows])
    recent = {n: i[new[i]] for n, i in by.items()}
    feats = [(n, px[:, j], n in SHARE) for j, n in enumerate(PIXEL)]
    for n, pair in LOOKS.items():
        if n in BROKEN:
            continue
        q = clip.encode(list(pair), normalize_embeddings=True).astype("float64")
        s = emb @ (q[0] - q[1])
        feats.append((n, s, False))
        sheet(spread(rows, np.argsort(-s)), "look_" + "".join(c if c.isalnum() else "_" for c in n))
    no = clip.encode(list(OTHERS), normalize_embeddings=True).astype("float64")
    for n, yes in KINDS.items():
        a = np.exp(100 * (emb @ np.vstack([clip.encode(list(yes), normalize_embeddings=True).astype("float64"), no]).T))
        s = a[:, 0] / a.sum(axis=1) - .5
        feats.append((n, s, True))
        some = np.random.default_rng(5).permutation(np.where(s > 0)[0])
        print(f"[thumb] {n}: {len(some):,} pictures")
        sheet(spread(rows, some), "kind_" + "".join(c if c.isalnum() else "_" for c in n))
    out = []
    for n, x, yn in feats:
        a, b, c = effect(x, y, by, yn), effect(x, rest, by, yn), effect(x, rest, recent, yn)
        if a and b:
            out.append({"look": n, "raw": a, "picture_only": b, "since_2025": c})
    out.sort(key=lambda f: -f["picture_only"]["times"])
    big = np.array([r["views"] >= 50_000 for r in rows])
    sheet(spread(rows, [i for i in np.argsort(-rest) if big[i]]), "winners")
    sheet(spread(rows, np.argsort(rest)), "losers")
    d = {"date": f"{datetime.now(settings.TZ):%Y-%m-%d}", "thumbnails": len(rows), "channels": len(by), "since_2025": int(new.sum()), "seen": src["seen"], "units": src["units"], "test": {n: round(v, 3) for n, v in test.items()}, "looks": out, "ours": ours}
    print(page(d))
    if not few:
        PAGE.with_stem(PAGE.stem + "_OURS" * ours).write_text(page(d), encoding="utf-8")
        OUT.with_stem(OUT.stem + "_ours" * ours).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


def page(d: dict) -> str:
    f = lambda e: f"{e['times']:.2f}x ({e['low']:.2f}-{e['high']:.2f})" if e else "-"  # noqa: E731
    return "\n".join(["# What winning Telugu thumbnails have in common (learned, not guessed)", "", "Written by `ytauto/thumb_model.py` in the cloud. Do not edit by hand. Our own A/B tests and the owner's word win.", "",
                      f"**{d['date']}:** {d['thumbnails']:,} thumbnails of full videos, {d['channels']} Telugu channels ({d['since_2025']:,} since 2025)." + (" ONLY videos like ours (temples, history, mysteries, true stories, science), chosen by title." if d.get("ours") else ""), "",
                      "Other channels' click rate is private. The measure is VIEWS against the same channel's normal; \"picture only\" takes away what the title explains. In brackets: the range that chance allows (95%). "
                      "A range that contains 1.00 = no proof of any effect.", "",
                      "**Test on channels it never saw** (0 = luck, 1 = perfect): " + ", ".join(f"{n} {v:.2f}" for n, v in d["test"].items()), "",
                      "| In the picture | picture only | as it is | since 2025 | channels where it helps |", "|---|---|---|---|---|",
                      *(f"| {x['look']} | {f(x['picture_only'])} | {f(x['raw'])} | {f(x['since_2025'])} | {x['picture_only']['agree']:.0%} of {x['picture_only']['channels']} |" for x in d["looks"]), "",
                      f"{len(d['looks'])} looks were compared, so one or two can seem proven by luck. A look going together with more views does not prove that it causes them.", ""])


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv
    few = int(a[a.index("--few") + 1]) if "--few" in a else 0
    return collect(few) if a[1] == "collect" else look(int(a[2]), int(a[3])) if a[1] == "look" else learn(few, "--ours" in a)


if __name__ == "__main__":
    sys.exit(main())
