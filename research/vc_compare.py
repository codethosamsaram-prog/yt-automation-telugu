"""Render the same phone takes through several Seed-VC settings on Kaggle so the owner can pick by ear.

    python research/vc_compare.py --zip-url "https://.../takes.zip" --out research/vc_compare_out
Writes <out>/<variant>.wav (all lines joined, 0.6 s gaps) + the cleaned original for reference.
"""
from __future__ import annotations

import argparse
import io
import json
import sys
import tempfile
import time
import zipfile
from pathlib import Path

import numpy as np
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ytauto import cloud_takes, kaggle_vc  # noqa: E402

VARIANTS = {
    "A_v1_current": "python inference.py --source {src} --target {tgt} --output /tmp/A --diffusion-steps 50 "
                    "--length-adjust 1.0 --inference-cfg-rate 0.7 --f0-condition False --fp16 True",
    "B_v1_gentle": "python inference.py --source {src} --target {tgt} --output /tmp/B --diffusion-steps 50 "
                   "--length-adjust 1.0 --inference-cfg-rate 0.3 --f0-condition False --fp16 True",
    "C_v1_keep_intonation": "python inference.py --source {src} --target {tgt} --output /tmp/C --diffusion-steps 50 "
                            "--length-adjust 1.0 --inference-cfg-rate 0.7 --f0-condition True --auto-f0-adjust True --fp16 True",
    "D_v2_timbre_only": "python inference_v2.py --source {src} --target {tgt} --output /tmp/D --diffusion-steps 50 "
                        "--length-adjust 1.0 --intelligibility-cfg-rate 1.0 --similarity-cfg-rate 0.6 "
                        "--convert-style false --anonymization-only false",
}

KERNEL = r'''
import glob, os, re, subprocess, shutil
run = lambda c: subprocess.run(c, shell=True, check=True)
src = glob.glob("/kaggle/input/**/joined.wav", recursive=True)[0]
tgt = glob.glob("/kaggle/input/**/target.wav", recursive=True)[0]
run("git clone -q https://github.com/Plachtaa/seed-vc.git /tmp/svc && cd /tmp/svc && git checkout -q {commit}")
run("pip install -q munch einops librosa soundfile hydra-core pydub descript-audio-codec accelerate 'transformers==4.46.3'")
for p in glob.glob("/tmp/svc/*.py"):
    code = open(p).read()
    code = re.sub(r"torchaudio\.save\((.*), vc_wave\.cpu\(\), sr\)",
                  r"__import__('soundfile').write(\1, vc_wave.cpu().squeeze(0).numpy(), sr)", code)
    open(p, "w").write(code)
os.makedirs("/kaggle/working/out", exist_ok=True)
variants = {variants}
for name, cmd in variants.items():
    try:
        run("cd /tmp/svc && USE_TF=0 TRANSFORMERS_NO_TF=1 USE_FLAX=0 " + cmd.format(src=src, tgt=tgt))
        letter = cmd.split("/tmp/")[1].split()[0]
        wav = sorted(glob.glob(f"/tmp/{{letter}}/*.wav"))[-1]
        shutil.copy(wav, f"/kaggle/working/out/{{name}}.wav")
        print("OK", name)
    except Exception as e:
        print("FAILED", name, e)
'''


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip-url", required=True)
    ap.add_argument("--out", type=Path, default=Path("research/vc_compare_out"))
    a = ap.parse_args()
    user = kaggle_vc.os.environ["KAGGLE_USERNAME"]
    data = cloud_takes.clean_zip(requests.get(a.zip_url, timeout=300).content)
    takes = []
    with zipfile.ZipFile(io.BytesIO(data)) as z, tempfile.TemporaryDirectory() as tmp:
        for name in sorted(z.namelist()):
            p = Path(tmp) / name
            p.write_bytes(z.read(name))
            takes.append(kaggle_vc._load(p))
    gap = np.zeros(kaggle_vc.GAP, np.float32)
    joined = np.concatenate([x for t in takes for x in (t, gap)])
    a.out.mkdir(parents=True, exist_ok=True)
    kaggle_vc._write(a.out / "0_original_cleaned.wav", joined)

    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        ds, kn, out = Path(work, "ds"), Path(work, "kn"), Path(work, "out")
        for d in (ds, kn, out):
            d.mkdir()
        kaggle_vc._write(ds / "joined.wav", joined)
        kaggle_vc._write(ds / "target.wav", kaggle_vc._load(kaggle_vc._target())[: 25 * kaggle_vc.SR])
        ds_id = f"{user}/ytauto-vc-compare"
        (ds / "dataset-metadata.json").write_text(json.dumps(
            {"title": "ytauto-vc-compare", "id": ds_id, "licenses": [{"name": "other"}]}))
        exists = kaggle_vc._kaggle("datasets", "status", ds_id, check=False).returncode == 0
        (kaggle_vc._kaggle("datasets", "version", "-p", "ds", "-m", "compare", check=False) if exists
         else kaggle_vc._kaggle("datasets", "create", "-p", "ds", check=False))
        for _ in range(60):
            if "ready" in kaggle_vc._kaggle("datasets", "status", ds_id, check=False).stdout:
                break
            time.sleep(10)
        kid = f"{user}/ytauto-voice-ab-test"
        (kn / "vc.py").write_text(KERNEL.format(commit=kaggle_vc.SEEDVC_COMMIT, variants=repr(VARIANTS)))
        (kn / "kernel-metadata.json").write_text(json.dumps({
            "id": kid, "title": "ytauto-voice-ab-test", "code_file": "vc.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
            "dataset_sources": [ds_id], "competition_sources": [], "kernel_sources": []}))
        r = kaggle_vc._kaggle("kernels", "push", "-p", "kn", "--accelerator", "NvidiaTeslaT4", check=False)
        print(r.stdout.strip()[-200:], r.stderr.strip()[-200:])
        if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
            raise SystemExit("[compare] Kaggle refused the job (another GPU job running?); try again later")
        t0 = time.time()
        while time.time() - t0 < 3600:
            time.sleep(30)
            st = kaggle_vc._kaggle("kernels", "status", kid, check=False).stdout.lower()
            if any(k in st for k in ("complete", "error", "cancel")):
                break
        print(f"[compare] kernel done in {time.time() - t0:.0f} s: {st.strip()}")
        kaggle_vc._kaggle("kernels", "output", kid, "-p", "out", check=False)
        for f in out.rglob("*.wav"):
            (a.out / f.name).write_bytes(f.read_bytes())
            print("[compare] got", f.name)
        log = next(out.glob("*.log"), None)
        if log:
            txt = log.read_text(errors="ignore")
            print("\n".join(l for l in txt.replace("\\n", "\n").splitlines() if "OK " in l or "FAILED" in l)[-800:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
