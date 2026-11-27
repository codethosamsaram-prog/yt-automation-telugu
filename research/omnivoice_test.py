"""Try OmniVoice (k2-fsa, Apache-2.0) Telugu TTS on Kaggle so the owner can judge it by ear.

    python research/omnivoice_test.py
Writes research/omnivoice_out/<voice>.wav, each reading the test board's lines:
  1_owner_clone   - cloned from the owner's OWN mic take (his consent: it's his voice)
  2_target_clone  - cloned from assets/vc_target/target.mp3 (the voice used for pick C)
  3_auto_voice    - OmniVoice picks a voice by itself (no reference)
If the owner's clone sounds right, the owner would not need to record every video.
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ytauto import kaggle_vc  # noqa: E402

KERNEL = r'''
import glob, json, os, subprocess
import numpy as np, soundfile as sf
subprocess.run("pip install -q omnivoice", shell=True, check=True)
os.environ["USE_TF"] = "0"; os.environ["TRANSFORMERS_NO_TF"] = "1"
import torch
from omnivoice import OmniVoice
d = os.path.dirname(glob.glob("/kaggle/input/**/job.json", recursive=True)[0])
job = json.load(open(f"{d}/job.json", encoding="utf-8"))
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
os.makedirs("/kaggle/working/out", exist_ok=True)
gap = np.zeros(int(24000 * 0.6), np.float32)
voices = {
    "1_owner_clone": dict(ref_audio=f"{d}/owner_ref.wav", ref_text=job["owner_ref_text"]),
    "2_target_clone": dict(ref_audio=f"{d}/target_ref.wav"),
    "3_auto_voice": {},
}
for name, kw in voices.items():
    try:
        parts = []
        for line in job["lines"]:
            parts += [np.asarray(model.generate(text=line, **kw)[0], np.float32), gap]
        sf.write(f"/kaggle/working/out/{name}.wav", np.concatenate(parts), 24000)
        print("OK", name)
    except Exception as e:
        print("FAILED", name, repr(e)[:300])
'''


def main() -> int:
    user = kaggle_vc.os.environ["KAGGLE_USERNAME"]
    board = json.loads((ROOT / "boards/2026-11-26.json").read_text(encoding="utf-8"))
    sample = json.loads((ROOT / "output/sample30_storyboard.json").read_text(encoding="utf-8"))
    takes = next((ROOT / "voice_takes").glob("kedarnath*"))
    out_dir = ROOT / "research/omnivoice_out"
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        ds, kn, out = Path(work, "ds"), Path(work, "kn"), Path(work, "out")
        for p in (ds, kn, out):
            p.mkdir()
        # owner's raw mic take of sample beat 1 (5.3 s) + the exact words he said
        kaggle_vc._write(ds / "owner_ref.wav", kaggle_vc._load(takes / "beat_01.wav"))
        kaggle_vc._write(ds / "target_ref.wav", kaggle_vc._load(kaggle_vc._target())[: 10 * kaggle_vc.SR])
        (ds / "job.json").write_text(json.dumps({
            "owner_ref_text": sample["beats"][1]["narration"],
            "lines": [b["narration"] for b in board["beats"]],
        }, ensure_ascii=False), encoding="utf-8")
        ds_id = f"{user}/ytauto-omnivoice-test"
        (ds / "dataset-metadata.json").write_text(json.dumps(
            {"title": "ytauto-omnivoice-test", "id": ds_id, "licenses": [{"name": "other"}]}))
        exists = kaggle_vc._kaggle("datasets", "status", ds_id, check=False).returncode == 0
        (kaggle_vc._kaggle("datasets", "version", "-p", "ds", "-m", "test", check=False) if exists
         else kaggle_vc._kaggle("datasets", "create", "-p", "ds", check=False))
        for _ in range(60):
            if "ready" in kaggle_vc._kaggle("datasets", "status", ds_id, check=False).stdout:
                break
            time.sleep(10)
        kid = f"{user}/ytauto-omnivoice-tts"
        (kn / "ov.py").write_text(KERNEL)
        (kn / "kernel-metadata.json").write_text(json.dumps({
            "id": kid, "title": "ytauto-omnivoice-tts", "code_file": "ov.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
            "dataset_sources": [ds_id], "competition_sources": [], "kernel_sources": []}))
        r = kaggle_vc._kaggle("kernels", "push", "-p", "kn", "--accelerator", "NvidiaTeslaT4", check=False)
        print(r.stdout.strip()[-200:], r.stderr.strip()[-200:])
        if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
            raise SystemExit("[omnivoice] Kaggle refused the job")
        t0, st = time.time(), ""
        while time.time() - t0 < 3600:
            time.sleep(30)
            st = kaggle_vc._kaggle("kernels", "status", kid, check=False).stdout.lower()
            if any(k in st for k in ("complete", "error", "cancel")):
                break
        print(f"[omnivoice] kernel done in {time.time() - t0:.0f} s: {st.strip()}")
        kaggle_vc._kaggle("kernels", "output", kid, "-p", "out", check=False)
        for f in out.rglob("*.wav"):
            (out_dir / f.name).write_bytes(f.read_bytes())
            print("[omnivoice] got", f.name)
        log = next(out.glob("*.log"), None)
        if log:
            txt = log.read_text(errors="ignore").replace("\\n", "\n")
            print("\n".join(l for l in txt.splitlines() if "OK " in l or "FAILED" in l or "Error" in l)[-1500:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
