"""Measure the editing style of a video: cuts, pacing, audio, speech rate, contact sheets.

Usage: python research/analyze_ref.py VIDEO.mp4 [--sheets] [--out research/analysis]
Writes <out>/<id>.json and (with --sheets) <out>/<id>_sheet_NN.jpg (one frame per 2 s, 60 s per sheet).
"""
import argparse
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip())


def cuts(path, thresh):
    # scdet scores every frame; keep the ones above thresh as hard cuts.
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf", f"scale=320:-2,scdet=threshold={thresh}",
             "-an", "-f", "null", "-"])
    return [float(m.group(1)) for m in re.finditer(r"lavfi\.scd\.time:\s*([\d.]+)", r.stderr)]


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=framelog=verbose", "-f", "null", "-"])
    short = [float(m.group(1)) for m in re.finditer(r"S:\s*(-?[\d.]+)", r.stderr)]
    summ = {}
    for key, pat in (("integrated_lufs", r"I:\s*(-?[\d.]+) LUFS\s*\n\s*Threshold"), ("lra_lu", r"LRA:\s*([\d.]+) LU\s*\n\s*Threshold")):
        m = list(re.finditer(pat, r.stderr))
        if m:
            summ[key] = float(m[-1].group(1))
    return summ, short


def silences(path):
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af", "silencedetect=noise=-35dB:d=0.35", "-f", "null", "-"])
    return [float(x) for x in re.findall(r"silence_duration:\s*([\d.]+)", r.stderr)]


def vtt_words(vtt):
    if not vtt or not vtt.exists():
        return None
    words, hook, seen = 0, [], set()
    t_last = 0.0
    for block in vtt.read_text(encoding="utf-8", errors="replace").split("\n\n"):
        m = re.search(r"(\d+):(\d+):([\d.]+) -->", block)
        if not m:
            continue
        t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        for line in block.splitlines()[1:]:
            line = re.sub(r"<[^>]+>", "", line).strip()
            if not line or "-->" in line or line in seen:
                continue
            seen.add(line)
            words += len(line.split())
            t_last = t
            if t < 45:
                hook.append(line)
    return {"words": words, "words_per_s": round(words / t_last, 2) if t_last else None, "hook_45s": " ".join(hook)}


def sheets(path, out, vid, dur):
    n = int(dur // 60) + 1
    made = []
    for i in range(n):
        dst = out / f"{vid}_sheet_{i:02d}.jpg"
        run(["ffmpeg", "-hide_banner", "-y", "-ss", str(i * 60), "-t", "60", "-i", str(path), "-vf",
             "fps=0.5,scale=256:-2,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x5",
             "-frames:v", "1", "-q:v", "4", str(dst)])
        made.append(dst.name)
    return made


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--sheets", action="store_true")
    ap.add_argument("--thresh", type=float, default=10.0)
    ap.add_argument("--out", default="research/analysis")
    a = ap.parse_args()
    path = Path(a.video)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    vid = path.stem
    dur = duration(path)
    c = cuts(path, a.thresh)
    shots = [b - a_ for a_, b in zip([0.0] + c, c + [dur])]
    # pacing per segment: hook (0-60 s), body, last 10 %
    def cpm(lo, hi):
        k = sum(1 for t in c if lo <= t < hi)
        return round(k / ((hi - lo) / 60), 1) if hi > lo else None
    summ, short = loudness(path)
    sil = silences(path)
    vtt = next((p for p in (path.with_suffix(".te.vtt"), path.with_suffix(".te-orig.vtt")) if p.exists()), None)
    res = {
        "id": vid,
        "duration_s": round(dur, 1),
        "cuts": len(c),
        "cuts_per_min": round(len(c) / (dur / 60), 1),
        "cuts_per_min_hook_0_60": cpm(0, min(60, dur)),
        "cuts_per_min_body": cpm(60, dur * 0.9),
        "cuts_per_min_end": cpm(dur * 0.9, dur),
        "shot_len_median_s": round(statistics.median(shots), 2),
        "shot_len_p10_p90_s": [round(sorted(shots)[int(len(shots) * q)], 2) for q in (0.1, 0.9)],
        "shots_over_8s": sum(1 for s in shots if s > 8),
        "audio": {**summ,
                  "short_term_lufs_p10_p90": [round(sorted(short)[int(len(short) * q)], 1) for q in (0.1, 0.9)] if short else None,
                  "pauses_over_0_35s": len(sil),
                  "pause_median_s": round(statistics.median(sil), 2) if sil else None,
                  "pauses_per_min": round(len(sil) / (dur / 60), 1)},
        "speech": vtt_words(vtt),
        "cut_times": [round(t, 2) for t in c],
    }
    if a.sheets:
        res["sheets"] = sheets(path, out, vid, dur)
    (out / f"{vid}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    brief = {k: v for k, v in res.items() if k not in ("cut_times", "sheets", "speech")}
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(brief, ensure_ascii=False))


if __name__ == "__main__":
    main()
