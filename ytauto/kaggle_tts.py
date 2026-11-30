"""AI narration on Kaggle's free GPU: the storyboard's lines -> OmniVoice (k2-fsa, Apache-2.0) in the target voice.

The owner's pick (2026-11-27, research/omnivoice_test.py "2_target_clone"): OmniVoice zero-shot cloned from the
first 10 s of assets/vc_target/ (the same voice as voice-change pick C). With this the owner does not record at all.

The result is a zip of beat_NN.wav files, installed exactly like phone takes that came out of the voice changer
(cloud_takes.install(..., converted=True): no denoise, the radio-storyteller chain and pause-aware cuts still apply).

    python -m ytauto.kaggle_tts --storyboard boards/2026-11-26.json --out tts.zip     # test by hand
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
import tempfile
import time
import zipfile
from pathlib import Path

from . import audio, kaggle_vc

KERNEL_ID = "ytauto-omnivoice-narration"   # must differ from the dataset slug (Kaggle answers 409 otherwise)
DATASET_ID = "ytauto-narration-lines"
SPEED = float(os.getenv("TTS_SPEED", "1.0"))
TIMEOUT_S = int(os.getenv("TTS_TIMEOUT_S", "3600"))
QUEUE_LIMIT_S = int(os.getenv("TTS_QUEUE_LIMIT_S", "900"))

KERNEL = r'''
import glob, json, os, subprocess
import numpy as np, soundfile as sf
subprocess.run("pip install -q omnivoice", shell=True, check=True)
os.environ["USE_TF"] = "0"; os.environ["TRANSFORMERS_NO_TF"] = "1"
import torch
from omnivoice import OmniVoice
d = os.path.dirname(glob.glob("/kaggle/input/**/lines.json", recursive=True)[0])
job = json.load(open(f"{d}/lines.json", encoding="utf-8"))
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
prompt = model.create_voice_clone_prompt(ref_audio=f"{d}/target_ref.wav")   # encode the voice once
os.makedirs("/kaggle/working/tts", exist_ok=True)
for name, text in job["lines"]:
    y = np.asarray(model.generate(text=text, voice_clone_prompt=prompt, speed=job["speed"])[0], np.float32)
    sf.write(f"/kaggle/working/tts/{name}.wav", y, 24000)
    print("line", name, round(len(y) / 24000, 2), "s")
print("narrated", len(job["lines"]), "lines")
'''


def lines(board: dict) -> list[tuple[str, str]]:
    """(beat_NN, text) with digits/acronyms already spelled out in Telugu, so the TTS never guesses."""
    return [(f"beat_{i:02d}", audio.normalize_telugu_tts(b["narration"])) for i, b in enumerate(board["beats"])]


def synthesize_zip(board: dict) -> bytes:
    """The college A6000 first (no queue, ~1-2 min), then Kaggle's free T4."""
    todo = lines(board)
    from . import gpu
    if False and gpu.online():  # owner 2026-11-30: the college GPU makes ONLY video clips
        try:
            ref = io.BytesIO()
            import soundfile as sf
            sf.write(ref, kaggle_vc._load(kaggle_vc._target())[: 10 * kaggle_vc.SR], kaggle_vc.SR, format="WAV")
            t0 = time.time()
            data = gpu.tts(todo, ref.getvalue(), SPEED)
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                missing = [n for n, _ in todo if f"{n}.wav" not in z.namelist()]
            if missing:
                raise RuntimeError(f"missing {missing[:3]}")
            print(f"[tts] {len(todo)} lines on the college GPU in {time.time() - t0:.0f} s")
            return data
        except Exception as exc:  # noqa: BLE001
            print(f"[tts] college GPU failed ({type(exc).__name__}: {str(exc)[:160]}); trying Kaggle")
    user = os.environ["KAGGLE_USERNAME"]
    print(f"[tts] {len(todo)} lines -> OmniVoice on Kaggle GPU")
    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        ds, kn, out = Path(work, "ds"), Path(work, "kn"), Path(work, "out")
        for p in (ds, kn, out):
            p.mkdir()
        kaggle_vc._write(ds / "target_ref.wav", kaggle_vc._load(kaggle_vc._target())[: 10 * kaggle_vc.SR])
        (ds / "lines.json").write_text(json.dumps({"lines": todo, "speed": SPEED}, ensure_ascii=False), encoding="utf-8")
        ds_id = f"{user}/{DATASET_ID}"
        (ds / "dataset-metadata.json").write_text(json.dumps(
            {"title": DATASET_ID, "id": ds_id, "licenses": [{"name": "other"}]}))
        exists = kaggle_vc._kaggle("datasets", "status", ds_id, check=False).returncode == 0
        r = (kaggle_vc._kaggle("datasets", "version", "-p", "ds", "-m", time.strftime("%Y-%m-%d %H:%M"), check=False)
             if exists else kaggle_vc._kaggle("datasets", "create", "-p", "ds", check=False))
        if r.returncode != 0:
            raise SystemExit(f"[tts] dataset upload failed: {r.stderr or r.stdout}")
        for _ in range(60):   # the kernel must mount the NEW version
            if "ready" in kaggle_vc._kaggle("datasets", "status", ds_id, check=False).stdout:
                break
            time.sleep(10)

        kid = f"{user}/{KERNEL_ID}"
        (kn / "tts.py").write_text(KERNEL)
        (kn / "kernel-metadata.json").write_text(json.dumps({
            "id": kid, "title": KERNEL_ID, "code_file": "tts.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
            "dataset_sources": [ds_id], "competition_sources": [], "kernel_sources": []}))
        r = kaggle_vc._kaggle("kernels", "push", "-p", "kn", "--accelerator", "NvidiaTeslaT4", check=False)
        if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
            raise SystemExit(f"[tts] kernel push failed: {r.stdout} {r.stderr}")

        t0, status = time.time(), ""
        while time.time() - t0 < TIMEOUT_S:
            time.sleep(30)
            status = kaggle_vc._kaggle("kernels", "status", kid, check=False).stdout.lower()
            if "queued" in status and time.time() - t0 > QUEUE_LIMIT_S:
                raise SystemExit("[tts] still queued on Kaggle after 15 min")
            if any(k in status for k in ("complete", "error", "cancel")):
                break
        print(f"[tts] kernel finished in {time.time() - t0:.0f} s: {status.strip()}")
        kaggle_vc._kaggle("kernels", "output", kid, "-p", "out", check=False)
        if "complete" not in status:
            log = next(out.glob("*.log"), None)
            raise SystemExit(f"[tts] Kaggle run failed ({status.strip()}):\n"
                             + (log.read_text(errors="ignore")[-1500:] if log else ""))
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            for name, _ in todo:
                f = next(out.rglob(f"{name}.wav"), None)
                if not f:
                    raise SystemExit(f"[tts] Kaggle output is missing {name}.wav")
                z.write(f, f"{name}.wav")
        return buf.getvalue()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--storyboard", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.write_bytes(synthesize_zip(json.loads(a.storyboard.read_text(encoding="utf-8"))))
    print(f"[tts] wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
