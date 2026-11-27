"""Can Kaggle's free T4 make our AI video clips? Tests Wan 2.1 T2V 1.3B (the model Wan2GP / Open-Generative-AI
run on "GPU-poor" cards) via diffusers, and times it. FreeVideo/MiniMax H3 can't run there (needs SM80+).

    python research/wan_kaggle_test.py
Writes research/wan_out/*.mp4 + the timing log. Runs entirely on Kaggle (owner's rule: nothing renders locally).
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

PROMPTS = {
    "kedarnath_flood": "Cinematic wide shot at dawn, an ancient stone Hindu temple in a narrow Himalayan valley after a "
                       "flash flood, muddy water rushing past huge boulders, mist rising, slow drone push-in, film grain",
    "pilgrims": "Medium shot, Indian pilgrims in wool shawls walking up a misty mountain path with walking sticks, "
                "prayer flags fluttering, soft morning light, handheld documentary camera",
}

KERNEL = r'''
import os, subprocess, time, json
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
import torch
subprocess.run("pip install -q -U diffusers transformers accelerate ftfy imageio imageio-ffmpeg", shell=True, check=True)
from diffusers import WanPipeline, AutoencoderKLWan
from diffusers.utils import export_to_video
print("gpu", torch.cuda.get_device_name(0), torch.cuda.get_device_capability(0), flush=True)
mid = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
t0 = time.time()
vae = AutoencoderKLWan.from_pretrained(mid, subfolder="vae", torch_dtype=torch.float32)
pipe = WanPipeline.from_pretrained(mid, vae=vae, torch_dtype=torch.float16)
pipe.enable_model_cpu_offload()
pipe.vae.enable_tiling()
print("load_s", round(time.time() - t0), flush=True)
os.makedirs("/kaggle/working/out", exist_ok=True)
neg = "blurry, low quality, distorted faces, text, watermark, static, overexposed"
for name, prompt in {prompts}.items():
    t = time.time()
    frames = pipe(prompt=prompt, negative_prompt=neg, height=480, width=832, num_frames=81,
                  num_inference_steps=25, guidance_scale=5.0).frames[0]
    export_to_video(frames, f"/kaggle/working/out/{{name}}.mp4", fps=16)
    print("CLIP", name, "secs", round(time.time() - t), "vram_gb", round(torch.cuda.max_memory_allocated() / 1e9, 1), flush=True)
'''


def main() -> int:
    user = kaggle_vc.os.environ["KAGGLE_USERNAME"]
    out_dir = ROOT / "research/wan_out"
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        kn, out = Path(work, "kn"), Path(work, "out")
        kn.mkdir(); out.mkdir()
        kid = f"{user}/ytauto-wan-t4-test"
        (kn / "wan.py").write_text(KERNEL.format(prompts=repr(PROMPTS)))
        (kn / "kernel-metadata.json").write_text(json.dumps({
            "id": kid, "title": "ytauto-wan-t4-test", "code_file": "wan.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
            "dataset_sources": [], "competition_sources": [], "kernel_sources": []}))
        r = kaggle_vc._kaggle("kernels", "push", "-p", "kn", "--accelerator", "NvidiaTeslaT4", check=False)
        print(r.stdout.strip()[-200:], r.stderr.strip()[-200:])
        if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
            raise SystemExit("[wan] Kaggle refused the job")
        t0, st = time.time(), ""
        while time.time() - t0 < 7200:
            time.sleep(60)
            st = kaggle_vc._kaggle("kernels", "status", kid, check=False).stdout.lower()
            if any(k in st for k in ("complete", "error", "cancel")):
                break
        print(f"[wan] kernel done in {time.time() - t0:.0f} s: {st.strip()}")
        kaggle_vc._kaggle("kernels", "output", kid, "-p", "out", check=False)
        for f in out.rglob("*.mp4"):
            (out_dir / f.name).write_bytes(f.read_bytes())
            print("[wan] got", f.name, f.stat().st_size // 1024, "KB")
        log = next(out.glob("*.log"), None)
        if log:
            txt = log.read_text(errors="ignore").replace("\\n", "\n")
            print("\n".join(l for l in txt.splitlines()
                            if any(k in l for k in ("gpu ", "load_s", "CLIP", "Error", "error:")))[-2500:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
