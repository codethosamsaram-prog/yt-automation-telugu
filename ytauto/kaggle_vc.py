"""Cloud voice change on Kaggle's free GPU: the owner's phone takes -> the target voice (Seed-VC), words and timing kept.

GitHub's runners have no GPU (Seed-VC on CPU runs ~30x slower than real time), so this ships the takes to a private
Kaggle notebook that has a GPU, waits for it and brings the converted takes back.

To save model loading, all takes are joined into ONE file with 0.6 s of silence between them, converted in a single
pass (--length-adjust 1.0 keeps the length) and cut back apart at the same sample offsets.

    python -m ytauto.kaggle_vc --zip takes.zip --out takes_vc.zip      # test by hand

Needs KAGGLE_USERNAME + KAGGLE_KEY (phone-verified account, so GPU + internet are allowed) and a target voice clip in
assets/vc_target/ (one file, 10-25 s, clean, a voice we may use).
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

import wave

import numpy as np

from . import settings

SR = 22050                    # Seed-VC v1 speech model rate
GAP = int(0.6 * SR)           # silence between takes (crossfades stay inside it)
TARGET_DIR = settings.ROOT / "assets" / "vc_target"
SEEDVC_COMMIT = "51383efd921027683c89e5348211d93ff12ac2a8"   # the commit tested locally on Telugu (2026-11-26)
STEPS = int(os.getenv("VC_STEPS", "50"))   # owner picked "C" 2026-11-27: v1, 50 steps, cfg 0.7, f0 on + auto-f0 (keeps his intonation/pronunciation)
TIMEOUT_S = int(os.getenv("VC_TIMEOUT_S", "3600"))
QUEUE_LIMIT_S = int(os.getenv("VC_QUEUE_LIMIT_S", "900"))    # still QUEUED after 15 min -> fall back
# owner 2026-12-16: the Kaggle GPU queue can stall for hours, so a stuck GPU run falls back to Kaggle CPU sessions
# (no GPU queue; same model + settings, ~30x slower than real time) split into parallel parts.
CPU_PARTS = int(os.getenv("VC_CPU_PARTS", "3"))
CPU_TIMEOUT_S = int(os.getenv("VC_CPU_TIMEOUT_S", str(4 * 3600)))

KERNEL_SCRIPT = r'''
import json, os, re, subprocess, sys, glob
import numpy as np, soundfile as sf
COMMIT, STEPS, PART, FP16 = "{commit}", {steps}, {part}, "{fp16}"
src = glob.glob(f"/kaggle/input/**/joined_{{PART}}.wav", recursive=True)[0]
tgt = glob.glob("/kaggle/input/**/target.wav", recursive=True)[0]
cuts = json.load(open(glob.glob(f"/kaggle/input/**/cuts_{{PART}}.json", recursive=True)[0]))
run = lambda c: subprocess.run(c, shell=True, check=True)
run("git clone -q https://github.com/Plachtaa/seed-vc.git /tmp/svc && cd /tmp/svc && git checkout -q " + COMMIT)
run("pip install -q munch einops librosa soundfile hydra-core pydub descript-audio-codec 'transformers==4.46.3'")
p = "/tmp/svc/inference.py"
code = open(p).read()
code = re.sub(r"torchaudio\.save\((.*), vc_wave\.cpu\(\), sr\)",
              r"__import__('soundfile').write(\1, vc_wave.cpu().squeeze(0).numpy(), sr)", code)
open(p, "w").write(code)
run(f"cd /tmp/svc && USE_TF=0 TRANSFORMERS_NO_TF=1 USE_FLAX=0 python inference.py --source {{src}} --target {{tgt}} --output /tmp/out "
    f"--diffusion-steps {{STEPS}} --length-adjust 1.0 --inference-cfg-rate 0.7 --f0-condition True --auto-f0-adjust True --fp16 {{FP16}}")
y, sr = sf.read(glob.glob("/tmp/out/*.wav")[0])
os.makedirs("/kaggle/working/vc", exist_ok=True)
k = sr / {src_sr}   # cuts are in source samples; the f0 model writes 44.1 kHz
for c in cuts:
    a, b = int(c["start"] * k), min(int(c["end"] * k), len(y))
    sf.write(f"/kaggle/working/vc/{{c['name']}}.wav", y[a:b], sr)
print("converted", len(cuts), "takes;", len(y) / sr, "s")
'''


_CWD: str | None = None   # run the CLI from the work dir with relative paths (its Windows upload path breaks on "C:/")


def _kaggle(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    if env.get("KAGGLE_TOKEN") and not env.get("KAGGLE_API_TOKEN"):   # new-style KGAT_ tokens
        env["KAGGLE_API_TOKEN"] = env["KAGGLE_TOKEN"]
    return subprocess.run([sys.executable, "-m", "kaggle", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", check=check,
                          env=env, cwd=_CWD)


def _load(path: Path) -> np.ndarray:
    """Any phone/browser format -> mono float32 at SR (ffmpeg decodes webm/m4a/aac/...)."""
    out = subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(out, dtype=np.float32)


def _write(path: Path, y: np.ndarray) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())


def _target() -> Path:
    clips = [p for p in TARGET_DIR.glob("*") if p.suffix.lower() in {".wav", ".mp3", ".m4a", ".flac", ".ogg"}]
    if len(clips) != 1:
        raise SystemExit(f"[vc] put exactly one target voice clip in {TARGET_DIR} (found {len(clips)})")
    return clips[0]


def convert_zip(data: bytes) -> bytes:
    """Kaggle GPU -> Kaggle CPU (parallel) -> GitHub CPU runners (vcgh.yml) -> the public Seed-VC Space on HF ZeroGPU."""
    backend = os.getenv("VC_BACKEND", "auto")
    if backend in ("auto", "kaggle") and os.getenv("KAGGLE_USERNAME"):
        try:
            return _convert_kaggle(data, gpu=True)
        except SystemExit as exc:
            print(f"[vc] Kaggle GPU failed ({str(exc)[:200]}); falling back to {CPU_PARTS} Kaggle CPU sessions")
        try:
            return _convert_kaggle(data, gpu=False)
        except SystemExit as exc:
            print(f"[vc] Kaggle CPU failed ({str(exc)[:200]}); falling back to GitHub CPU runners")
    if backend in ("auto", "kaggle", "github") and os.getenv("GITHUB_ACTIONS") == "true":
        from . import gh_vc
        try:
            return gh_vc.convert_zip(data)
        except SystemExit as exc:
            if backend != "auto":
                raise
            print(f"[vc] GitHub CPU failed ({str(exc)[:200]}); falling back to the HF Space")
    return _convert_hf(data)


def _convert_hf(data: bytes) -> bytes:
    """Same settings as the owner's pick "C" (v1, 50 steps, cfg 0.7, f0 on + auto-f0), one call per take."""
    from gradio_client import Client, handle_file
    client = Client("Plachta/Seed-VC", token=os.getenv("HF_TOKEN"), verbose=False)
    buf = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as z, tempfile.TemporaryDirectory() as tmp,             zipfile.ZipFile(buf, "w") as zout:
        tgt = Path(tmp, "target.wav")
        _write(tgt, _load(_target())[: 25 * SR])
        names = sorted(n for n in z.namelist() if re.search(r"beat_\d+\.\w+$", n))
        for k, name in enumerate(names, 1):
            stem = re.search(r"(beat_\d+)", name).group(1)
            raw = Path(tmp, Path(name).name)
            raw.write_bytes(z.read(name))
            src = Path(tmp, f"{stem}_src.wav")
            _write(src, _load(raw))
            for attempt in range(3):
                try:
                    r = client.predict(source_audio_path=handle_file(str(src)), target_audio_path=handle_file(str(tgt)),
                                       diffusion_steps=STEPS, length_adjust=1.0, inference_cfg_rate=0.7,
                                       f0_condition=True, auto_f0_adjust=True, pitch_shift=0, api_name="/predict_1")
                    break
                except Exception as exc:  # ZeroGPU queue/quota hiccups
                    if attempt == 2:
                        raise SystemExit(f"[vc] HF Space failed on {stem}: {exc}")
                    time.sleep(20)
            out = r[1] if isinstance(r, (list, tuple)) else r
            zout.write(out, f"{stem}.wav")
            print(f"[vc] HF {k}/{len(names)} {stem}")
    return buf.getvalue()


def _convert_kaggle(data: bytes, gpu: bool = True) -> bytes:
    user = os.environ["KAGGLE_USERNAME"]   # + KAGGLE_KEY (legacy) or KAGGLE_TOKEN / KAGGLE_API_TOKEN (KGAT_)
    takes: list[tuple[str, np.ndarray]] = []
    with zipfile.ZipFile(io.BytesIO(data)) as z, tempfile.TemporaryDirectory() as tmp:
        for name in sorted(z.namelist()):
            m = re.search(r"(beat_\d+)\.\w+$", name)
            if m:
                p = Path(tmp) / Path(name).name
                p.write_bytes(z.read(name))
                takes.append((m.group(1), _load(p)))
    if not takes:
        raise SystemExit("[vc] no beat_NN files in the zip")

    nparts = 1 if gpu else max(1, min(CPU_PARTS, len(takes)))
    size = -(-len(takes) // nparts)
    groups = [takes[i:i + size] for i in range(0, len(takes), size)]
    kind = "GPU" if gpu else "CPU"
    print(f"[vc] {len(takes)} takes, {sum(len(y) for _, y in takes) / SR:.0f} s of audio -> Kaggle {kind} x{len(groups)}")

    global _CWD
    with tempfile.TemporaryDirectory() as work:
        _CWD = work
        ds = Path(work, "ds")
        ds.mkdir()
        for k, group in enumerate(groups):
            parts, cuts, pos = [np.zeros(GAP, np.float32)], [], GAP
            for name, y in group:
                cuts.append({"name": name, "start": pos, "end": pos + len(y)})
                parts += [y, np.zeros(GAP, np.float32)]
                pos += len(y) + GAP
            _write(ds / f"joined_{k}.wav", np.concatenate(parts))
            (ds / f"cuts_{k}.json").write_text(json.dumps(cuts))
        _write(ds / "target.wav", _load(_target())[: 25 * SR])
        ds_id = f"{user}/ytauto-vc-takes" + ("" if gpu else "-cpu")
        (ds / "dataset-metadata.json").write_text(json.dumps(
            {"title": ds_id.split("/")[1], "id": ds_id, "licenses": [{"name": "other"}]}))
        exists = _kaggle("datasets", "status", ds_id, check=False).returncode == 0
        r = (_kaggle("datasets", "version", "-p", "ds", "-m", time.strftime("%Y-%m-%d %H:%M"), check=False) if exists
             else _kaggle("datasets", "create", "-p", "ds", check=False))      # new datasets are private
        if r.returncode != 0:
            raise SystemExit(f"[vc] dataset upload failed: {r.stderr or r.stdout}")
        for _ in range(60):                       # the kernel must mount the NEW version
            if "ready" in _kaggle("datasets", "status", ds_id, check=False).stdout:
                break
            time.sleep(10)

        kids = []
        for k in range(len(groups)):
            kid = f"{user}/ytauto-voice-change" + ("" if gpu else f"-cpu{k}")
            kn = Path(work, f"kn{k}")
            kn.mkdir()
            (kn / "vc.py").write_text(KERNEL_SCRIPT.format(commit=SEEDVC_COMMIT, steps=STEPS, src_sr=SR, part=k,
                                                           fp16="True" if gpu else "False"))
            (kn / "kernel-metadata.json").write_text(json.dumps({
                "id": kid, "title": kid.split("/")[1], "code_file": "vc.py", "language": "python",
                "kernel_type": "script", "is_private": True, "enable_gpu": gpu, "enable_internet": True,
                "dataset_sources": [ds_id], "competition_sources": [], "kernel_sources": []}))
            r = _kaggle("kernels", "push", "-p", kn.name, check=False)
            if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
                raise SystemExit(f"[vc] kernel push failed ({kid}): {r.stdout} {r.stderr}")
            kids.append(kid)

        t0, done, limit = time.time(), {}, TIMEOUT_S if gpu else CPU_TIMEOUT_S
        while time.time() - t0 < limit and len(done) < len(kids):
            time.sleep(30)
            for kid in kids:
                if kid in done:
                    continue
                status = _kaggle("kernels", "status", kid, check=False).stdout.lower()
                if "queued" in status and time.time() - t0 > QUEUE_LIMIT_S:
                    raise SystemExit(f"{kid} still queued on Kaggle after {QUEUE_LIMIT_S // 60} min")
                if "complete" in status or "error" in status or "cancel" in status:
                    done[kid] = status.strip()
                    print(f"[vc] {kid} finished after {time.time() - t0:.0f} s: {done[kid]}")
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            for k, kid in enumerate(kids):
                out = Path(work, f"out{k}")
                out.mkdir()
                _kaggle("kernels", "output", kid, "-p", out.name, check=False)
                if "complete" not in done.get(kid, ""):
                    log = next(out.glob("*.log"), None)
                    tail = log.read_text(errors="ignore")[-1500:] if log else ""
                    raise SystemExit(f"[vc] {kid} failed ({done.get(kid, 'timed out')}). Log tail:\n{tail}")
                for name, _ in groups[k]:
                    f = next(out.rglob(f"{name}.wav"), None)
                    if not f:
                        raise SystemExit(f"[vc] Kaggle output is missing {name}.wav")
                    z.write(f, f"{name}.wav")
        return buf.getvalue()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.write_bytes(convert_zip(a.zip.read_bytes()))
    print(f"[vc] wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
