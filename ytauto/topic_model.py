"""Learn from tens of thousands of videos which topics people click (owner 2026-12-26: "train on 10000's of topics that gained more views ...
on cloud"). Runs in topicmodel.yml on GitHub, never on his laptop.

    python -m ytauto.topic_model            # collect, train, test, score our topic pool
    python -m ytauto.topic_model --few 6    # a quick try with 6 channels

1. TELUGU CHANNELS ONLY (owner 2026-12-27: "those videos will not click in the telugu, train telugu top channels"; the first training was mostly
   English). YouTube's own search finds the channels behind the most viewed Telugu story, fact, history and mystery videos; the list is kept in
   data/telugu_channels.json. Then titles and views of their newest videos, from the official API (2 units per 50 videos).
2. The mark of a video = how far above its OWN channel's normal it went, so a big channel does not win by being big.
3. A multilingual language model turns every title into numbers; a ridge regression learns the mark from them. It is TESTED on channels it has never
   seen. Only when that test is clearly better than chance are our topics scored with it (`USE`).
Nothing raw is kept: titles and views stay on the GitHub machine and are gone after the run. The repo gets only what was learned, the scores of our
own topics, and a few video ids for the daily study to watch. Subtitles: YouTube refuses them to cloud servers and we do not work around that."""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone

from . import settings, study

OUT, PAGE = settings.DATA / "topic_model.json", settings.ROOT / "research" / "TOPIC_MODEL.md"
UNITS, PER_CHANNEL, MIN_CHANNEL, USE, MODEL = 1500, 500, 25, .12, "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
CHANNELS, FOUND = 110, settings.DATA / "telugu_channels.json"
ASK = ("తెలుగు మిస్టరీ", "తెలుగు ఫ్యాక్ట్స్", "facts in telugu", "mystery in telugu", "unsolved mystery telugu", "history in telugu", "చరిత్ర తెలుగు", "real story in telugu", "true crime story telugu",
       "survival story in telugu", "what if in telugu", "space facts telugu", "science in telugu", "spy story telugu", "secret operation telugu", "experiment in telugu", "temple mystery telugu",
       "ఆలయ రహస్యాలు", "mahabharatam stories telugu", "biography in telugu", "documentary in telugu", "case study telugu", "disaster story telugu", "animals facts telugu")
NOT_OURS = re.compile(r"infobells|duniya|scary town|nxt|saregama|warangal pilla|experiments|movie|lockdown|talkie|boss wallah|info reels|traveller|toronto|vip telugu|t-series|news|\btv\b|tv9|ntv|abn|sakshi|etv|movies|cinema|music|songs|comedy|serial|kids|rhymes|cartoon|recipes|kitchen|gaming|live|న్యూస్|వార్త", re.I)
TELUGU = re.compile(r"[\u0c00-\u0c7f]|telugu", re.I)


def allowance(units: int, now: datetime | None = None) -> int:
    """YouTube gives 10,000 units a day, new at midnight in California (13:30 IST in winter), and publishing needs them first. On 27 Dec 2026 a study took
    6,500 in the first minutes of the day and the evening's video could not get its date. So a big study gets its units only in the last 3 hours before
    the reset, when they would be lost anyway; at any other time 1,500."""
    from zoneinfo import ZoneInfo
    hour = (now or datetime.now(timezone.utc)).astimezone(ZoneInfo("America/Los_Angeles")).hour
    return units if hour >= 21 else min(units, 1500)


def find_channels(yt) -> list[dict]:
    """The biggest Telugu story and fact channels, by YouTube's own search; asked once, then read from the file (delete it to search again)."""
    if FOUND.exists():
        return json.loads(FOUND.read_text(encoding="utf-8"))["channels"]
    hits: dict[str, int] = {}
    for q in ASK:
        try:
            for it in yt.search().list(part="snippet", q=q, type="video", order="viewCount", relevanceLanguage="te", regionCode="IN", maxResults=50, videoDuration="medium").execute(num_retries=2)["items"]:
                hits[it["snippet"]["channelId"]] = hits.get(it["snippet"]["channelId"], 0) + 1
        except Exception as exc:  # noqa: BLE001 - what was found so far is still good
            print(f"[model] search {q}: {str(exc)[:120]}", flush=True)
            break
    refs = settings.CFG["reference_channels"]
    known = [refs["primary"]["id"], *(x["id"] for x in refs.get("comparable", [])), *study.SMALL.values()]
    ids, out = list(dict.fromkeys(known + sorted(hits, key=lambda k: -hits[k]))), []
    for k in range(0, len(ids), 50):
        for ch in yt.channels().list(part="snippet,statistics", id=",".join(ids[k:k + 50])).execute(num_retries=2).get("items", []):
            n, st = ch["snippet"]["title"], ch["statistics"]
            if not NOT_OURS.search(n) and int(st.get("videoCount", 0)) >= MIN_CHANNEL:
                out.append({"id": ch["id"], "name": n, "subs": int(st.get("subscriberCount", 0)), "found": hits.get(ch["id"], 0)})
    out.sort(key=lambda x: (x["id"] not in known, -min(x["found"], 3), -x["subs"]))
    print(f"[model] {len(hits)} channels found, {len(out)} kept", flush=True)
    return out[:CHANNELS]


def collect(yt, few: int = 0) -> tuple[list[dict], dict]:
    """The newest videos of every Telugu channel, until the units for this run are used. A channel whose first 50 videos are not Telugu is left out."""
    used, out, good, bad = 0, [], [], []
    for ch in find_channels(yt)[:few or None]:
        page, n, full = None, 0, False
        while n < PER_CHANNEL and used + 2 <= UNITS:
            try:
                r = yt.playlistItems().list(part="contentDetails", playlistId="UU" + ch["id"][2:], maxResults=50, **({"pageToken": page} if page else {})).execute(num_retries=2)
                vs = yt.videos().list(part="snippet,contentDetails,statistics", id=",".join(i["contentDetails"]["videoId"] for i in r["items"])).execute(num_retries=2)["items"]
            except Exception as exc:  # noqa: BLE001 - one channel gone must not stop the others
                full = "quota" in str(exc).lower()
                print(f"[model] {ch['name']}: {str(exc)[:60]}", flush=True)
                break
            used += 2
            vs = [v for v in vs if v["snippet"].get("categoryId") not in ("1", "10", "17", "20", "25")]      # films, music, sport, games, news
            te = [v for v in vs if (v["snippet"].get("defaultAudioLanguage") or "").startswith("te") or TELUGU.search(v["snippet"]["title"])]
            if not n and (len(vs) < 10 or len(te) < .5 * len(vs)):
                bad.append(ch["name"])
                break
            n += len(r["items"])
            out += [{"id": v["id"], "channel": ch["name"], "title": v["snippet"]["title"], "at": v["snippet"]["publishedAt"], "seconds": study.length(v["contentDetails"].get("duration", "")),
                     "views": int(v["statistics"].get("viewCount", 0))} for v in te]
            page = r.get("nextPageToken")
            if not page:
                break
        if n:
            good.append(ch)
        if full:
            break
    if good and not few and not FOUND.exists():
        FOUND.write_text(json.dumps({"about": "Telugu channels the topic training learns from (ytauto/topic_model.py). Found by YouTube search; delete this file to search again.", "channels": good}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[model] {len(out)} videos, {used} units + search; not Telugu or not our kind: {'; '.join(bad)}", flush=True)
    return out, {"units": used}


def marks(videos: list[dict], now: datetime) -> list[dict]:
    """Views against the middle of the 30 neighbours in time, same channel and same kind (full or Short), as doublings, cut at 5."""
    import numpy as np
    by: dict[tuple, list[dict]] = {}
    for v in videos:
        age = (now - datetime.fromisoformat(v["at"].replace("Z", "+00:00"))).days
        if age >= 14 and v["seconds"] >= 15 and v["views"] > 0:      # younger ones still grow
            by.setdefault((v["channel"], v["seconds"] >= 180), []).append(v)
    out = []
    for (_, long), vs in by.items():
        if len(vs) < MIN_CHANNEL:
            continue
        vs.sort(key=lambda v: v["at"])
        logs = np.log2([v["views"] for v in vs])
        for k, v in enumerate(vs):
            a = max(0, min(k - 15, len(vs) - 31))
            out.append({**v, "long": long, "mark": float(np.clip(logs[k] - np.median(np.delete(logs[a:a + 31], k - a)), -5, 5))})
    return out


def clean(title: str) -> str:
    """Only the topic counts: no hashtags, channel names after a bar at the end, or emoji."""
    t = re.sub(r"#\S+|https?://\S+|[\U0001F000-\U0001FFFF\u2600-\u27bf\ufe0f]", " ", title)
    return re.sub(r"\s+", " ", re.sub(r"\|[^|]{0,28}$", "", t)).strip() or title


def fit(x, y):
    import numpy as np
    m = x.mean(0)
    a = x - m
    w = np.linalg.solve(a.T @ a + 30.0 * np.eye(a.shape[1]), a.T @ (y - y.mean()))
    return lambda z: (z - m) @ w + y.mean()


def spearman(a, b) -> float:
    import numpy as np
    r = lambda v: np.argsort(np.argsort(v))  # noqa: E731
    return float(np.corrcoef(r(a), r(b))[0, 1])


def test(x, y, groups, parts: int = 5) -> tuple[float, float, dict[str, float]]:
    """(middle rank agreement inside a channel, share of real hits among the top fifth against all, agreement of each channel) on channels it never saw."""
    import numpy as np
    names = sorted(set(groups))
    np.random.default_rng(7).shuffle(names)
    g, pred = np.array(groups), np.zeros(len(y))
    for k in range(parts):
        hold = np.isin(g, names[k::parts])
        pred[hold] = fit(x[~hold], y[~hold])(x[hold])
    inside = [spearman(pred[g == n], y[g == n]) for n in names if (g == n).sum() >= MIN_CHANNEL]
    lift = []
    for n in names:
        i = np.where(g == n)[0]
        top = i[np.argsort(-pred[i])[:max(1, len(i) // 5)]]
        if (y[i] >= 1).any():
            lift.append(float((y[top] >= 1).mean() / (y[i] >= 1).mean()))
    return float(np.median(inside)), float(np.mean(lift)), {n: spearman(pred[g == n], y[g == n]) for n in names if (g == n).sum() >= MIN_CHANNEL}


THEMES = {"what if": r"what (would happen )?if\b|ఒకవేళ|(పోతే|ైతే|ఐతే|అయితే|ఉంటే|వస్తే|ఆగితే|చేస్తే).{0,25}(ఏమ|ఏం)", "secret, spies, operations": r"secret|\bspy|spies|\bcia\b|mossad|kgb|operation|రహస్య|సీక్రెట్|గూఢచార|స్పై|ఆపరేషన్",
          "experiments": r"experiment|ప్రయోగ|ఎక్స్.?పెరిమెంట్", "mystery, unsolved": r"myster|unsolved|unexplained|మిస్టరీ|అంతుచిక్క|వింత", "survival": r"surviv|stranded|trapped|బతికి|బతక|ప్రాణాలతో|చిక్కుకు",
          "escape, prison": r"escape|prison|jail|జైలు|తప్పించు|పారిపో", "crime, murder": r"murder|killer|crime|\bcase\b|హత్య|కిల్లర్|క్రైమ్|కేసు", "heist, fraud": r"heist|robber|scam|fraud|thief|దోపిడీ|దొంగ|మోస|స్కామ్",
          "disaster, crash": r"disaster|crash|explo|tsunami|earthquake|volcan|titanic|ప్రమాద|కూలి|సునామీ|భూకంప", "war, army": r"\bwar\b|army|battle|soldier|యుద్ధ|సైన్య|సైనిక|ఆర్మీ", "space": r"space|planet|\bmoon\b|\bmars\b|black hole|nasa|isro|asteroid|అంతరిక్ష|చంద్ర(?!బాబు)|గ్రహ|నాసా|ఇస్రో",
          "body, mind, death": r"\bbody\b|brain|sleep|death|మెదడు|శరీర|చనిపో|మరణ|నిద్ర", "ghosts, fear": r"ghost|haunted|horror|scary|దెయ్య|భయ|ఆత్మ", "temples, gods": r"temple|\bgod\b|shiva|vishnu|hanuman|గుడి|ఆలయ|దేవ|శివ|విష్ణు|హనుమ",
          "epics": r"mahabharat|ramayan|krishna|karna|మహాభారత|రామాయణ|కృష్ణ|కర్ణ|అర్జున|భీష్మ|రావణ", "kings, history": r"history|king\b|empire|ancient|చరిత్ర|రాజు|సామ్రాజ్య|రాజ్య", "real person's life": r"biography|life story|జీవిత|బయోగ్రఫీ",
          "animals": r"animal|shark|snake|dinosaur|జంతు|పాము|పులి|షార్క్", "money, richest": r"rich|billion|\bgold\b|money|కోట్ల|బంగార|డబ్బు|ధనవంత|సంపద", "places, islands": r"island|village|\bcity\b|ద్వీప|గ్రామ|ఊరు|నగర", "India": r"india|ఇండియా|భారత",
          "a number in the title": r"\d", "a question": r"\?|\b(why|how|what|who)\b|ఎందుకు|ఎలా|ఏమ|ఎవరు"}


def themes(rows: list[dict]) -> list[dict]:
    """How a theme does against the same channels' other videos; only themes seen in 8 channels and 50 videos."""
    import numpy as np
    out = []
    for name, rx in THEMES.items():
        r = re.compile(rx, re.I)
        by: dict[str, tuple[list, list]] = {}
        for v in rows:
            by.setdefault(v["channel"], ([], []))[0 if r.search(v["title"]) else 1].append(v["mark"])
        diff = [np.mean(a) - np.mean(b) for a, b in by.values() if len(a) >= 5 and len(b) >= 5]
        n = sum(len(a) for a, _ in by.values())
        if len(diff) >= 8 and n >= 50:
            out.append({"theme": name, "videos": n, "channels": len(diff), "times": round(float(2 ** np.median(diff)), 2), "agree": round(float(np.mean(np.array(diff) > 0)), 2)})
    return sorted(out, key=lambda t: -t["times"])


def page(d: dict) -> str:
    out = ["# What makes a topic get views (learned, not guessed)", "", "Written by `ytauto/topic_model.py` in the cloud. Do not edit by hand. LESSONS.md (our own viewers), the owner's More / Less marks and CLAUDE.md win.", "",
           f"**{d['date']}:** {d['videos']:,} videos of {d['channels']} Telugu channels ({d['full']:,} full, {d['shorts']:,} Shorts). Each is compared with its own channel's normal at that time.", "",
           f"**Test on channels it had never seen:** rank agreement {d['agreement']:.2f} (0 = luck, 1 = perfect); its favourite fifth held {d['lift']:.2f}x as many hits as normal. "
           + ("A WEAK hint: it may order topics of one kind, it never decides alone. The title, opening and picture matter more." if d["use"] else "NOT good enough: our topics are not ranked with it."), "",
           "| Theme in the title | against the same channel's other videos | channels where it helps | videos |", "|---|---|---|---|"]
    out += [f"| {t['theme']} | {t['times']:.2f}x | {t['agree']:.0%} of {t['channels']} | {t['videos']:,} |" for t in d["themes"]]
    out += ["", "A theme going together with more views does not prove that it causes them."]
    if d["use"]:
        out += ["", "**Our topics, best first** (0-100 among real titles; a hint):", ""] + [f"- {s} {n}" for n, s in d["top"]]
    return "\n".join(out) + "\n"


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    import numpy as np
    from sentence_transformers import SentenceTransformer

    from . import picks, uploader
    now, few = datetime.now(settings.TZ), int(sys.argv[sys.argv.index("--few") + 1]) if "--few" in sys.argv else 0
    videos, info = collect(uploader.service(), few)
    rows = marks(videos, now)
    if len(rows) < (100 if few else 4000):
        print(f"::warning::[model] only {len(rows)} usable videos: the old result stays")
        return 1
    from collections import Counter
    print("[model] channels used: " + "; ".join(f"{n} {k}" for n, k in Counter(v["channel"] for v in rows).most_common()), flush=True)
    enc = SentenceTransformer(MODEL)
    x = enc.encode([clean(v["title"]) for v in rows], batch_size=128, normalize_embeddings=True).astype("float64")
    y, g = np.array([v["mark"] for v in rows]), [v["channel"] for v in rows]
    agreement, lift, _ = test(x, y, g)
    chance = test(x, np.random.default_rng(1).permutation(y), g)[0]
    print(f"[model] agreement {agreement:.3f}, lift {lift:.2f}, with shuffled marks {chance:.3f}", flush=True)
    for long, kind in ((True, "FULL"), (False, "SHORT")):       # for whoever reads the log: what these hits are about
        top, per = [], {}
        for v in sorted((v for v in rows if v["long"] == long and v["views"] >= 100_000), key=lambda v: -v["mark"]):
            per[v["channel"]] = per.get(v["channel"], 0) + 1
            if per[v["channel"]] <= 3 and len(top) < 110:
                top.append(v)
        for v in top:
            print(f"[hit {kind}] {2 ** v['mark']:.0f}x {v['views']:,} | {v['channel'][:22]} | {v['title'][:110]}")
    use = agreement >= USE and abs(chance) < USE / 2
    pool = picks._read(picks.POOL)["topics"]
    model = fit(x, y)
    base = np.sort(model(x))
    score = {t["id"]: round(float(np.searchsorted(base, p) / len(base) * 100)) for t, p in zip(pool, model(enc.encode([clean(t["title_te"]) for t in pool], normalize_embeddings=True).astype("float64")))}
    watch, seen = [], set()
    for v in sorted((v for v in rows if 240 <= v["seconds"] <= study.MAX_LEN and v["views"] >= 100_000), key=lambda v: -v["mark"]):
        if v["channel"] not in seen:                # one of each channel, for the daily study to watch
            seen.add(v["channel"])
            watch.append({"id": v["id"], "channel": v["channel"], "seconds": v["seconds"], "times": round(2 ** v["mark"], 1)})
    d = {"date": f"{now:%Y-%m-%d}", "videos": len(rows), "channels": len(set(g)), "full": sum(v["long"] for v in rows), "shorts": sum(not v["long"] for v in rows), "agreement": round(agreement, 3),
         "lift": round(lift, 2), "chance": round(chance, 3), "use": use, "themes": themes(rows), "units": info["units"], "scores": score if use else {}, "watch": watch[:40]}
    d["top"] = sorted(((t["title_en"], score[t["id"]]) for t in pool), key=lambda t: -t[1])
    print(page(d))
    if not few:
        PAGE.write_text(page(d), encoding="utf-8")
        d.pop("top")
        OUT.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
