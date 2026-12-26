"""Learn from tens of thousands of videos which topics people click (owner 2026-12-26: "train on 10000's of topics that gained more views ...
on cloud"). Runs in topicmodel.yml on GitHub, never on his laptop.

    python -m ytauto.topic_model            # collect, train, test, score our topic pool
    python -m ytauto.topic_model --few 6    # a quick try with 6 channels

1. Titles and views of the newest full videos and Shorts of the channels below, from YouTube's official API (2 units per 50 videos).
2. The mark of a video = how far above its OWN channel's normal it went, so a big channel does not win by being big.
3. A multilingual language model turns every title into numbers; a ridge regression learns the mark from them. It is TESTED on channels it has never
   seen. Only when that test is clearly better than chance are our topics scored with it (`USE`).
Nothing raw is kept: titles and views stay on the GitHub machine and are gone after the run. The repo gets only what was learned, the scores of our
own topics, and a few video ids for the daily study to watch. Subtitles: YouTube refuses them to cloud servers and we do not work around that."""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime

from . import settings, study

OUT, PAGE = settings.DATA / "topic_model.json", settings.ROOT / "research" / "TOPIC_MODEL.md"
UNITS, PER_CHANNEL, MIN_CHANNEL, USE, MODEL = 1500, 600, 25, .12, "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
HANDLES = """ThinkDeepTelugu VRRajaFacts TeluguBadi VikramAditya InfoMattersTelugu KranthiVlogger ArunSuryaTeja NBShowTelugu HDRavi DarkTeluguSpace AyeJude FACTS4U RishiTelugu MysteryVerseTelugu VybeEducationTelugu dhruvrathee FactTechz TirthakSaha ManojTalks VeerIndia Chanakyan AbhijitChavda RaazTv TheOpenBook WhatIfScienceShow TheInfographicsShow RealLifeLore BRIGHTSIDEOFFICIAL fern-tv WeirdHistory kurzgesagt veritasium Vsauce Thoughty2 MagnatesMedia SimpleHistory
johnnyharris Wendoverproductions RealEngineering LEMMiNO PBSSpaceTime SmarterEveryDay besmart Sciencephile AsapSCIENCE LifeNoggin TEDEd NatGeo
Biographics TodayIFoundOut TheWhyFiles MrBallen BedtimeStoriesChannel IntotheShadows megaprojects9649 HowtoSurviveShow IfHumans
ColdFusion Newsthink HalfasInteresting TierZoo Nexpo ScaryInteresting CaspianReport OverSimplified ArmchairHistorian Unpacked MustardChannel
PracticalPsychologyTips Sprouts CuriousDroid scottmanley sabinehossenfelder TomScottGo RealScience """.split()


def collect(yt, few: int = 0) -> tuple[list[dict], dict]:
    """The newest videos of every channel that is really there, until the units for this run are used."""
    ids, used, missing, out = {}, 0, [], []
    known = {**{c["id"]: c["name"] for c in [settings.CFG["reference_channels"]["primary"], *settings.CFG["reference_channels"].get("comparable", [])]
                if not any(w in c["name"].lower() for w in study.NEWS)}, **{i: n for n, i in study.SMALL.items()}}
    ids.update(known)
    from .topics import CURIOUS
    ids.update({i: n for n, i in CURIOUS.items()})
    for h in HANDLES:
        used += 1
        got = yt.channels().list(part="snippet", forHandle=h).execute(num_retries=2).get("items") or []
        if got:
            ids.setdefault(got[0]["id"], got[0]["snippet"]["title"])
        else:
            missing.append(h)
    full = False
    for cid, name in list(ids.items())[:few or None]:
        page, n = None, 0
        while n < PER_CHANNEL and not full:
            if used + 2 > UNITS:
                full = True
                break
            try:
                r = yt.playlistItems().list(part="contentDetails", playlistId="UU" + cid[2:], maxResults=50, **({"pageToken": page} if page else {})).execute(num_retries=2)
                vs = yt.videos().list(part="snippet,contentDetails,statistics", id=",".join(i["contentDetails"]["videoId"] for i in r["items"])).execute(num_retries=2)["items"]
            except Exception as exc:  # noqa: BLE001 - one channel gone must not stop the others
                full = "quota" in str(exc).lower()
                print(f"[model] {name}: {type(exc).__name__} {str(exc)[:100]}", flush=True)
                break
            used += 2
            n += len(r["items"])
            out += [{"id": v["id"], "channel": name, "title": v["snippet"]["title"], "at": v["snippet"]["publishedAt"], "seconds": study.length(v["contentDetails"].get("duration", "")),
                     "views": int(v["statistics"].get("viewCount", 0))} for v in vs]
            page = r.get("nextPageToken")
            if not page:
                break
    print(f"[model] {len(out)} videos, {used} units, not found: {' '.join(missing)}", flush=True)
    return out, {"units": used, "missing": missing}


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


THEMES = {"what if": r"\bwhat (would happen )?if\b|ఒకవేళ|పోతే", "secret, spies, operations": r"secret|spy|spies|\bcia\b|mossad|kgb|operation|classified|రహస్య",
          "experiments": r"experiment|ప్రయోగ", "mystery, unsolved": r"myster|unsolved|unexplained|మిస్టరీ", "survival": r"surviv|stranded|trapped|alone|బతికి|బతక", "escape, prison": r"escape|prison|jail|జైలు",
          "crime, heist, fraud": r"heist|robber|scam|fraud|stole|thief|దోపిడీ|దొంగ", "disaster, crash": r"disaster|crash|explo|tsunami|earthquake|volcan|ప్రమాద", "war": r"\bwar\b|army|battle|soldier|యుద్ధ|సైన్య",
          "space": r"space|planet|\bmoon\b|\bmars\b|black hole|nasa|isro|\bsun\b|asteroid|అంతరిక్ష|చంద్ర", "my body, mind, death": r"your (body|brain)|\bbody\b|brain|sleep|death|\bdie\b|మెదడు|శరీర|చనిపో",
          "ancient history, temples": r"ancient|temple|pyramid|egypt|pharaoh|lost city|civili|గుడి|ఆలయ", "animals": r"animal|shark|snake|dinosaur|\bcat\b|\bdog\b|పాము", "money, richest": r"rich|billion|million|gold|money|కోట్ల|బంగార",
          "places, countries, islands": r"island|country|countries|\bcity\b|village|దేశ|ద్వీప", "a number in the title": r"\d", "a question": r"\?|^(why|how|what|who|can|could)\b|ఎందుకు|ఎలా"}


def themes(rows: list[dict]) -> list[dict]:
    """How a theme does against the same channels' other videos; only themes seen in 8 channels and 60 videos."""
    import numpy as np
    out = []
    for name, rx in THEMES.items():
        r = re.compile(rx, re.I)
        by: dict[str, tuple[list, list]] = {}
        for v in rows:
            by.setdefault(v["channel"], ([], []))[0 if r.search(v["title"]) else 1].append(v["mark"])
        diff = [np.mean(a) - np.mean(b) for a, b in by.values() if len(a) >= 5 and len(b) >= 5]
        n = sum(len(a) for a, _ in by.values())
        if len(diff) >= 8 and n >= 60:
            out.append({"theme": name, "videos": n, "channels": len(diff), "times": round(float(2 ** np.median(diff)), 2), "agree": round(float(np.mean(np.array(diff) > 0)), 2)})
    return sorted(out, key=lambda t: -t["times"])


def page(d: dict) -> str:
    out = ["# What makes a topic get views (learned, not guessed)", "", "Written by `ytauto/topic_model.py` in the cloud. Do not edit by hand. LESSONS.md (our own viewers), the owner's More / Less marks and CLAUDE.md win.", "",
           f"**{d['date']}:** {d['videos']:,} videos of {d['channels']} channels ({d['full']:,} full, {d['shorts']:,} Shorts). Each is compared with its own channel's normal at that time.", "",
           f"**Test on channels it had never seen:** rank agreement {d['agreement']:.2f} (0 = luck, 1 = perfect); its favourite fifth held {d['lift']:.2f}x as many hits as normal. "
           + (f"On the {d['telugu_channels']} channels with Telugu titles: {d['telugu']:.2f}. " if "telugu" in d else "")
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
    if len(rows) < (100 if few else 5000):
        print(f"::warning::[model] only {len(rows)} usable videos: the old result stays")
        return 1
    from collections import Counter
    print("[model] channels used: " + "; ".join(f"{n} {k}" for n, k in Counter(v["channel"] for v in rows).most_common()), flush=True)
    enc = SentenceTransformer(MODEL)
    x = enc.encode([clean(v["title"]) for v in rows], batch_size=128, normalize_embeddings=True).astype("float64")
    y, g = np.array([v["mark"] for v in rows]), [v["channel"] for v in rows]
    agreement, lift, each = test(x, y, g)
    telugu = [a for n, a in each.items() if np.mean([bool(re.search(r"[\u0c00-\u0c7f]", v["title"])) for v in rows if v["channel"] == n]) > .3]
    te = float(np.median(telugu)) if telugu else 0.0
    print(f"[model] Telugu channels: {len(telugu)}, agreement {te:.3f}", flush=True)
    chance = test(x, np.random.default_rng(1).permutation(y), g)[0]
    print(f"[model] agreement {agreement:.3f}, lift {lift:.2f}, with shuffled marks {chance:.3f}", flush=True)
    use = agreement >= USE and te >= USE / 2 and abs(chance) < USE / 2      # it must also work for Telugu titles
    pool = picks._read(picks.POOL)["topics"]
    model = fit(x, y)
    base = np.sort(model(x))
    score = {t["id"]: round(float(np.searchsorted(base, p) / len(base) * 100)) for t, p in zip(pool, model(enc.encode([t["title_en"] for t in pool], normalize_embeddings=True).astype("float64")))}
    watch, seen = [], set()
    for v in sorted((v for v in rows if 240 <= v["seconds"] <= study.MAX_LEN and v["views"] >= 100_000), key=lambda v: -v["mark"]):
        if v["channel"] not in seen:                # one of each channel, for the daily study to watch
            seen.add(v["channel"])
            watch.append({"id": v["id"], "channel": v["channel"], "seconds": v["seconds"], "times": round(2 ** v["mark"], 1)})
    d = {"date": f"{now:%Y-%m-%d}", "videos": len(rows), "channels": len(set(g)), "full": sum(v["long"] for v in rows), "shorts": sum(not v["long"] for v in rows), "agreement": round(agreement, 3),
         "lift": round(lift, 2), "telugu": round(te, 3), "telugu_channels": len(telugu), "chance": round(chance, 3), "use": use, "themes": themes(rows), "units": info["units"], "scores": score if use else {}, "watch": watch[:40]}
    d["top"] = sorted(((t["title_en"], score[t["id"]]) for t in pool), key=lambda t: -t[1])
    print(page(d))
    if not few:
        PAGE.write_text(page(d), encoding="utf-8")
        d.pop("top")
        OUT.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
