"""Can an AI read the script in the OWNER's way of speaking (from his own Lepakshi takes), then go through the same
Seed-VC pick "C" as his real takes? If yes, he stops recording.

    python research/my_voice_clone_test.py

Everything heavy runs on Kaggle (owner rule: no media work on the laptop). The kernel:
  1. decodes his 105 Lepakshi phone takes (boards/2026-12-14.json, the takes zip from the recorder),
  2. builds two references from them: A = one ~10 s take, B = ~20 s of consecutive takes (more of his rhythm),
  3. OmniVoice reads 5 Lepakshi lines he recorded (not used in the references) + 2 Ramappa lines he never read,
  4. runs Seed-VC pick C (v1, 50 steps, cfg 0.7, f0 + auto-f0) on his real takes AND on the clones,
  5. writes per line: COMPARE = real(after VC) | clone A(after VC) | clone B(after VC), with short beeps between.
Output -> research/my_voice_out/ (gitignored via research/*_out).
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ytauto import audio, kaggle_vc  # noqa: E402

TAKES_URL = os.getenv("TAKES_URL", "https://l42juj3ffxtkfjzd.public.blob.vercel-storage.com/takes/"
                      "2026-12-14-84672c01446600bd/takes-1797398142516-DjHdielkyCGAozWzpHpW9cZCInc5Ne.zip")
BOARD = ROOT / "boards/2026-12-14.json"
UNSEEN = ROOT / "boards/queue/ramappa.json"
KID, DSID = "ytauto-myvoice-test", "ytauto-myvoice-data"

KERNEL = r'''
import glob, json, os, subprocess, zipfile, re
import numpy as np, soundfile as sf
run = lambda c: subprocess.run(c, shell=True, check=True)
d = os.path.dirname(glob.glob("/kaggle/input/**/job.json", recursive=True)[0])
job = json.load(open(f"{d}/job.json", encoding="utf-8"))
W = "/kaggle/working"; T = "/tmp/takes"; os.makedirs(T, exist_ok=True); os.makedirs(f"{W}/out", exist_ok=True)
SR = 22050

def load(p, sr=SR):
    raw = subprocess.run(["ffmpeg", "-loglevel", "quiet", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def trim(y, sr=SR):          # cut leading/trailing silence (phone takes start with a tap)
    e = np.convolve(y ** 2, np.ones(int(0.02 * sr)) / int(0.02 * sr), "same")
    on = np.where(e > (e.max() * 10 ** (-40 / 10)))[0]
    return y[max(on[0] - int(0.1 * sr), 0): on[-1] + int(0.15 * sr)] if len(on) else y

def norm(y):                 # same loudness for a fair A/B
    r = np.sqrt(np.mean(y ** 2)) + 1e-9
    return np.clip(y * (0.08 / r), -0.98, 0.98).astype(np.float32)

# 1. his takes
zipfile.ZipFile(f"{d}/takes.bin").extractall(T)
takes = {}
for p in glob.glob(f"{T}/**/*", recursive=True):
    m = re.search(r"beat_(\d+)\.\w+$", p)
    if m:
        y = trim(load(p))
        if len(y) > SR:
            takes[int(m.group(1))] = norm(y)
print("takes", len(takes), "total", round(sum(len(v) for v in takes.values()) / SR), "s")
text = {int(k): v for k, v in job["text"].items()}
test = [i for i in job["test"] if i in takes]

# 2. references (never a test line)
pool = [i for i in sorted(takes) if i not in test and i > 3]
a = min(pool, key=lambda i: abs(len(takes[i]) / SR - 10))
best, refb = None, None
for i in pool:                                   # 2-3 consecutive takes, 16-24 s
    run_ = [i]
    while len(run_) < 3 and run_[-1] + 1 in takes and run_[-1] + 1 not in test:
        run_.append(run_[-1] + 1)
        dur = sum(len(takes[j]) for j in run_) / SR
        if 16 <= dur <= 24 and (best is None or abs(dur - 20) < best):
            best, refb = abs(dur - 20), list(run_)
gap = np.zeros(int(0.35 * SR), np.float32)
refs = {"A": [a], "B": refb or [a]}
for k, ids in refs.items():
    y = np.concatenate(sum([[takes[j], gap] for j in ids], [])[:-1])
    sf.write(f"{W}/out/ref_{k}.wav", y, SR)
    print("ref", k, ids, round(len(y) / SR, 1), "s")

# 3. OmniVoice in his style
run("pip install -q omnivoice")
os.environ["USE_TF"] = "0"; os.environ["TRANSFORMERS_NO_TF"] = "1"
import torch
from omnivoice import OmniVoice
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
lines = [(f"L{i:02d}", text[i]) for i in test] + [(f"U{n}", t) for n, t in enumerate(job["unseen"])]
clones = {}
for k, ids in refs.items():
    prompt = model.create_voice_clone_prompt(ref_audio=f"{W}/out/ref_{k}.wav",
                                             ref_text=" ".join(job["ref_text"][str(j)] for j in ids))
    for name, t in lines:
        y = np.asarray(model.generate(text=t, voice_clone_prompt=prompt)[0], np.float32)
        import librosa
        y = norm(trim(librosa.resample(y, orig_sr=24000, target_sr=SR)))
        clones[f"{name}_clone{k}"] = y
        sf.write(f"{W}/out/{name}_clone{k}_raw.wav", y, SR)
        print("clone", k, name, round(len(y) / SR, 1), "s")
del model; torch.cuda.empty_cache()

# 4. Seed-VC pick C on everything in ONE pass (same as ytauto/kaggle_vc.py)
items = [(f"L{i:02d}_real", takes[i]) for i in test] + sorted(clones.items())
G = int(0.6 * SR); parts, cuts, pos = [np.zeros(G, np.float32)], [], G
for name, y in items:
    cuts.append((name, pos, pos + len(y))); parts += [y, np.zeros(G, np.float32)]; pos += len(y) + G
sf.write("/tmp/joined.wav", np.concatenate(parts), SR)
sf.write("/tmp/target.wav", load(f"{d}/target.audio")[: 25 * SR], SR)
run("git clone -q https://github.com/Plachtaa/seed-vc.git /tmp/svc && cd /tmp/svc && git checkout -q " + job["commit"])
run("pip install -q munch einops librosa soundfile hydra-core pydub descript-audio-codec 'transformers==4.46.3'")
p = "/tmp/svc/inference.py"; code = open(p).read()
code = re.sub(r"torchaudio\.save\((.*), vc_wave\.cpu\(\), sr\)",
              r"__import__('soundfile').write(\1, vc_wave.cpu().squeeze(0).numpy(), sr)", code)
open(p, "w").write(code)
run("cd /tmp/svc && USE_TF=0 TRANSFORMERS_NO_TF=1 USE_FLAX=0 python inference.py --source /tmp/joined.wav "
    "--target /tmp/target.wav --output /tmp/vcout --diffusion-steps 50 --length-adjust 1.0 --inference-cfg-rate 0.7 "
    "--f0-condition True --auto-f0-adjust True --fp16 True")
y, osr = sf.read(glob.glob("/tmp/vcout/*.wav")[0]); k = osr / SR
vc = {}
for name, s, e in cuts:
    vc[name] = norm(y[int(s * k): int(e * k)].astype(np.float32))
    sf.write(f"{W}/out/{name}_vc.wav", vc[name], osr)

# 5. one COMPARE file per line
t = np.arange(int(0.15 * osr)) / osr
beep = np.concatenate([np.zeros(int(0.4 * osr)), 0.15 * np.sin(2 * np.pi * 880 * t), np.zeros(int(0.4 * osr))]).astype(np.float32)
for name, _ in lines:
    order = ([f"{name}_real"] if name.startswith("L") else []) + [f"{name}_cloneA", f"{name}_cloneB"]
    sf.write(f"{W}/out/COMPARE_{name}.wav", np.concatenate(sum([[vc[o], beep] for o in order], [])[:-1]), osr)
print("DONE", len(lines), "lines")
'''


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    user = os.environ["KAGGLE_USERNAME"]
    board = json.loads(BOARD.read_text(encoding="utf-8"))
    beats = board["beats"]
    n = len(beats)
    test = [int(n * f) for f in (0.12, 0.3, 0.5, 0.68, 0.88)]          # spread over the video
    unseen = [b["narration"] for b in json.loads(UNSEEN.read_text(encoding="utf-8"))["beats"][5:7]]
    out_dir = ROOT / "research/my_voice_out"
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        ds, kn, out = Path(work, "ds"), Path(work, "kn"), Path(work, "out")
        for p in (ds, kn, out):
            p.mkdir()
        r = requests.get(TAKES_URL, timeout=300)
        r.raise_for_status()
        (ds / "takes.bin").write_bytes(r.content)          # not .zip: Kaggle would unpack it
        (ds / "target.audio").write_bytes(kaggle_vc._target().read_bytes())
        (ds / "job.json").write_text(json.dumps({
            "test": test, "commit": kaggle_vc.SEEDVC_COMMIT,
            "text": {i: audio.normalize_telugu_tts(beats[i]["narration"]) for i in test},
            "ref_text": {i: audio.normalize_telugu_tts(b["narration"]) for i, b in enumerate(beats)},
            "unseen": [audio.normalize_telugu_tts(t) for t in unseen],
        }, ensure_ascii=False), encoding="utf-8")
        (ds / "dataset-metadata.json").write_text(json.dumps(
            {"title": DSID, "id": f"{user}/{DSID}", "licenses": [{"name": "other"}]}))
        ds_id = f"{user}/{DSID}"
        exists = kaggle_vc._kaggle("datasets", "status", ds_id, check=False).returncode == 0
        r = (kaggle_vc._kaggle("datasets", "version", "-p", "ds", "-m", time.strftime("%H:%M"), check=False) if exists
             else kaggle_vc._kaggle("datasets", "create", "-p", "ds", check=False))
        print("[test] dataset:", (r.stdout + r.stderr).strip()[-200:])
        for _ in range(60):
            if "ready" in kaggle_vc._kaggle("datasets", "status", ds_id, check=False).stdout:
                break
            time.sleep(10)
        kid = f"{user}/{KID}"
        (kn / "k.py").write_text(KERNEL, encoding="utf-8")
        (kn / "kernel-metadata.json").write_text(json.dumps({
            "id": kid, "title": KID, "code_file": "k.py", "language": "python", "kernel_type": "script",
            "is_private": True, "enable_gpu": True, "enable_internet": True,
            "dataset_sources": [ds_id], "competition_sources": [], "kernel_sources": []}))
        r = kaggle_vc._kaggle("kernels", "push", "-p", "kn", check=False)   # never force T4 (sits queued for hours)
        print("[test] push:", (r.stdout + r.stderr).strip()[-300:])
        if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
            return 1
        t0, st = time.time(), ""
        while time.time() - t0 < 3 * 3600:
            time.sleep(60)
            st = kaggle_vc._kaggle("kernels", "status", kid, check=False).stdout.lower()
            print(f"[test] {time.time() - t0:.0f}s {st.strip()[-40:]}", flush=True)
            if any(k in st for k in ("complete", "error", "cancel")):
                break
        kaggle_vc._kaggle("kernels", "output", kid, "-p", "out", check=False)
        for f in out.rglob("*.wav"):
            (out_dir / f.name).write_bytes(f.read_bytes())
        log = next(out.glob("*.log"), None)
        if log:
            (out_dir / "kernel.log").write_text(log.read_text(errors="ignore"), encoding="utf-8")
        print(f"[test] {st.strip()}; {len(list(out_dir.glob('*.wav')))} wavs in {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
