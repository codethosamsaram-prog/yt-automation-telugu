"""Test (2026-12-18, owner: "search other repos that might help and use them"): Wan2.2-TI2V-5B (Wan-Video/Wan2.2,
Apache-2.0) on a Modal L40S vs our Wan2.1-VACE-1.3B clip of the same job. 1280x704 @24 fps, image+text when the job has
a first frame. Writes the mp4 to --out and adds the cost to data/modal_ledger.json.

    python -m modal run research/modal_wan22_test.py --board ramappa --job d16bf9e3c961a0c4 --out <dir>
"""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parent.parent
MID = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"
app = modal.App("ytauto-wan22-test")
image = (modal.Image.debian_slim(python_version="3.11").apt_install("ffmpeg")
         .pip_install("torch", "diffusers", "transformers", "accelerate", "ftfy", "imageio", "imageio-ffmpeg",
                      "sentencepiece", "safetensors", "huggingface_hub", "numpy", "pillow")
         .env({"HF_HOME": "/cache/hf", "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"}))
cache = modal.Volume.from_name("ytauto-hf-cache", create_if_missing=True)


@app.function(image=image, gpu="L40S", volumes={"/cache": cache}, timeout=2400)
def make(j: dict) -> dict:
    import io
    import os
    import subprocess
    import urllib.request

    import torch
    from diffusers import AutoencoderKLWan, WanImageToVideoPipeline, WanPipeline
    from diffusers.utils import export_to_video
    from PIL import Image, ImageOps
    t0 = time.time()
    vae = AutoencoderKLWan.from_pretrained(MID, subfolder="vae", torch_dtype=torch.float32)
    img = None
    if j.get("image"):
        req = urllib.request.Request(j["image"], headers={"User-Agent": "ytauto-modal-test"})
        img = ImageOps.fit(Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=120).read())).convert("RGB"),
                           (1280, 704), Image.LANCZOS)
    cls = WanImageToVideoPipeline if img is not None else WanPipeline
    pipe = cls.from_pretrained(MID, vae=vae, torch_dtype=torch.bfloat16)
    pipe.enable_model_cpu_offload()     # 1st try OOMed on 44 GB: text encoder + fp32 VAE decode of 85 frames at 720p
    pipe.vae.enable_tiling()
    cache.commit()
    load_s = time.time() - t0
    t = time.time()
    n = int(float(j.get("seconds", 3.5)) * 24)
    n = n + (4 - (n - 1) % 4) % 4
    kw = dict(prompt=j["prompt"][:2000], negative_prompt=(j.get("negative") or "")[:1000], height=704, width=1280,
              num_frames=n, num_inference_steps=40, guidance_scale=5.0,
              generator=torch.Generator("cuda").manual_seed(int(j.get("seed", 7))))
    if img is not None:
        kw["image"] = img
    fr = pipe(**kw).frames[0]
    gen_s = time.time() - t
    export_to_video(fr, "/tmp/raw.mp4", fps=24)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/raw.mp4", "-an", "-c:v", "libx264", "-crf", "20",
                    "-pix_fmt", "yuv420p", "/tmp/clip.mp4"], check=True)
    return {"mp4": open("/tmp/clip.mp4", "rb").read(), "gen_s": gen_s, "load_s": load_s,
            "gpu": torch.cuda.get_device_name(0), "mode": cls.__name__, "frames": n,
            "vram": round(torch.cuda.max_memory_allocated() / 1e9, 1), "size": os.path.getsize("/tmp/clip.mp4")}


@app.local_entrypoint()
def main(board: str = "ramappa", job: str = "d16bf9e3c961a0c4", out: str = "."):
    sys.path.insert(0, str(ROOT))
    from ytauto import clipstore
    spec = importlib.util.spec_from_file_location("mc", ROOT / "gpu_worker" / "modal_clips.py")
    mc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mc)
    if mc.spent() > mc.BUDGET - 2:
        print("budget nearly used: no test"); return
    st = clipstore.state(board)
    j = next(x for x in st["jobs"] if x["id"] == job)
    r = make.remote(j)
    cost = (r["gen_s"] + r["load_s"] + 60) * mc.PRICE["L40S"] * mc.OVERHEAD
    mc._add(cost, 0, "L40S-wan22-test")
    Path(out).mkdir(parents=True, exist_ok=True)
    (Path(out) / f"wan22_{job}.mp4").write_bytes(r["mp4"])
    print(f"[wan22] {r['mode']} on {r['gpu']}: {r['frames']} frames 1280x704, gen {r['gen_s']:.0f}s, load "
          f"{r['load_s']:.0f}s, vram {r['vram']} GB, {r['size'] // 1024} KB, cost ${cost:.3f} (about Rs {cost * 85:.0f})")
