"""Kaggle T4 clip test (owner 2026-12-14, the college GPU is gone): can a free Kaggle T4 make clips that show what
the script says? The 2026-11-27 Wan 1.3B test drew a plain river for "temple after a flood" and people with a
Chinese flag for "pilgrims with prayer flags", so this compares, on 4 real Lepakshi shots with their full 13-line
prompts:

  A  Wan 2.1 T2V 1.3B, text only (full prompt at 512 tokens + a strong negative)
  B  LTX-Video 2B, animates our Z-Image still of the same shot (image + text)
  C  Wan 2.1 VACE 1.3B, animates the same still (first frame fixed, Wan's motion quality)

Stills come from the Z-Image HF Space (scenes.shot, cached), everything heavy runs on Kaggle (2x T4: A on GPU 0,
B then C on GPU 1). Kaggle also makes one side-by-side mp4 per shot and a CLIP score (does the clip match the
words / the still?) as a first try at the automatic reject check.

    python research/kaggle_clip_compare.py          # -> research/clip_compare_out/
"""

from __future__ import annotations

import base64
import io
import json
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ytauto import kaggle_vc, prompts, scenes  # noqa: E402
from ytauto.clips import NEGATIVE  # noqa: E402

BOARD = ROOT / "boards/queue/lepakshi.json"
PICK = [(1, 0, "pilgrims"), (33, 0, "sculptors"), (49, 0, "hanging_pillar"), (68, 0, "nandi")]
EXTRA_NEG = "flags, banners, Chinese characters, East Asian architecture, modern clothes, sunglasses, plastic"
OUT = ROOT / "research/clip_compare_out"
import os as _os
SLUG = _os.getenv("SLUG", "ytauto-clip-compare")
ACCEL = _os.getenv("ACCEL", "NvidiaTeslaT4")   # or NvidiaTeslaP100 (1 GPU: A, B, C run one after another)

KERNEL = r'''
import os, sys, json, base64, subprocess, time, gc
JOBS = json.loads(base64.b64decode("__JOBS__").decode())
W = "/kaggle/working"
os.makedirs(f"{W}/out", exist_ok=True)
for j in JOBS:
    open(f"{W}/out/{j['name']}_still.jpg", "wb").write(base64.b64decode(j["still_b64"]))
subprocess.run("pip install -q -U diffusers transformers accelerate ftfy imageio imageio-ffmpeg sentencepiece open_clip_torch",
               shell=True, check=True)
json.dump([{k: v for k, v in j.items() if k != "still_b64"} for j in JOBS], open(f"{W}/jobs.json", "w"))

WORKER = r"""
import os, sys, json, time, gc, traceback, torch
from PIL import Image
from diffusers.utils import export_to_video
W = "/kaggle/working"
which = sys.argv[1]
jobs = json.load(open(f"{W}/jobs.json"))
print(which, "gpu", torch.cuda.get_device_name(0), flush=True)

def log(*a): print(which, *a, flush=True)

def wan_text():
    from diffusers import WanPipeline, AutoencoderKLWan
    mid = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
    vae = AutoencoderKLWan.from_pretrained(mid, subfolder="vae", torch_dtype=torch.float32)
    pipe = WanPipeline.from_pretrained(mid, vae=vae, torch_dtype=torch.float16)
    pipe.text_encoder.to("cuda")
    embeds = {}
    with torch.no_grad():
        for j in jobs:
            pe, ne = pipe.encode_prompt(j["prompt"], j["negative"], True, 1, max_sequence_length=512, device="cuda")
            embeds[j["name"]] = (pe.cpu(), ne.cpu())
    torch.save(embeds, f"{W}/wan_embeds.pt")
    pipe.text_encoder.to("cpu"); pipe.text_encoder = None; gc.collect(); torch.cuda.empty_cache()
    open(f"{W}/encoded.flag", "w").write("ok")        # GPU 1 may start loading now (RAM)
    log("encoded")
    pipe.transformer.to("cuda"); pipe.vae.to("cuda"); pipe.vae.enable_tiling()
    for j in jobs:
        t = time.time()
        pe, ne = embeds[j["name"]]
        fr = pipe(prompt_embeds=pe.to("cuda"), negative_prompt_embeds=ne.to("cuda"), height=480, width=832,
                  num_frames=57, num_inference_steps=20, guidance_scale=5.0,
                  generator=torch.Generator("cuda").manual_seed(j["seed"])).frames[0]
        export_to_video(fr, f"{W}/out/{j['name']}_A_wan_text.mp4", fps=16)
        log("CLIP A", j["name"], "secs", round(time.time() - t), "vram", round(torch.cuda.max_memory_allocated() / 1e9, 1))

def ltx_still():
    from diffusers import LTXImageToVideoPipeline
    for dtype in (torch.bfloat16, torch.float16):
        try:
            pipe = LTXImageToVideoPipeline.from_pretrained("Lightricks/LTX-Video", torch_dtype=dtype)
            pipe.enable_model_cpu_offload(); pipe.vae.enable_tiling()
            for j in jobs:
                t = time.time()
                img = Image.open(f"{W}/out/{j['name']}_still.jpg").convert("RGB").resize((832, 480))
                fr = pipe(image=img, prompt=j["prompt"], negative_prompt=j["negative"], width=832, height=480,
                          num_frames=81, frame_rate=24, num_inference_steps=40, max_sequence_length=256,
                          generator=torch.Generator("cuda").manual_seed(j["seed"])).frames[0]
                import numpy as np
                if float(np.asarray(fr[len(fr) // 2]).std()) < 2:
                    raise RuntimeError(f"flat/black frames with {dtype}")
                export_to_video(fr, f"{W}/out/{j['name']}_B_ltx_still.mp4", fps=24)
                log("CLIP B", j["name"], str(dtype), "secs", round(time.time() - t))
            break
        except Exception:
            traceback.print_exc(); log("B failed with", dtype)
            pipe = None; gc.collect(); torch.cuda.empty_cache()
    pipe = None; gc.collect(); torch.cuda.empty_cache()

def vace_still():
    from diffusers import WanVACEPipeline, AutoencoderKLWan
    from diffusers.schedulers import UniPCMultistepScheduler
    mid = "Wan-AI/Wan2.1-VACE-1.3B-diffusers"
    while not os.path.exists(f"{W}/wan_embeds.pt"):
        time.sleep(20)
    embeds = torch.load(f"{W}/wan_embeds.pt")          # same umt5 text encoder as T2V 1.3B
    vae = AutoencoderKLWan.from_pretrained(mid, subfolder="vae", torch_dtype=torch.float32)
    pipe = WanVACEPipeline.from_pretrained(mid, vae=vae, text_encoder=None, torch_dtype=torch.float16)
    pipe.scheduler = UniPCMultistepScheduler.from_config(pipe.scheduler.config, flow_shift=3.0)
    pipe.to("cuda"); pipe.vae.enable_tiling()
    n, w, h = 57, 832, 480
    for j in jobs:
        t = time.time()
        img = Image.open(f"{W}/out/{j['name']}_still.jpg").convert("RGB").resize((w, h))
        video = [img] + [Image.new("RGB", (w, h), (128, 128, 128))] * (n - 1)
        mask = [Image.new("L", (w, h), 0)] + [Image.new("L", (w, h), 255)] * (n - 1)
        pe, ne = embeds[j["name"]]
        fr = pipe(video=video, mask=mask, prompt_embeds=pe.to("cuda"), negative_prompt_embeds=ne.to("cuda"),
                  height=h, width=w, num_frames=n, num_inference_steps=20, guidance_scale=5.0,
                  generator=torch.Generator("cuda").manual_seed(j["seed"])).frames[0]
        export_to_video(fr, f"{W}/out/{j['name']}_C_vace_still.mp4", fps=16)
        log("CLIP C", j["name"], "secs", round(time.time() - t))

if which == "gpu0":
    try: wan_text()
    except Exception: traceback.print_exc(); open(f"{W}/encoded.flag", "w").write("fail")
else:
    while not os.path.exists(f"{W}/encoded.flag"):
        time.sleep(15)
    try: ltx_still()
    except Exception: traceback.print_exc()
    try: vace_still()
    except Exception: traceback.print_exc()
"""
open(f"{W}/worker.py", "w").write(WORKER)
t0 = time.time()
import torch as _t
ngpu = _t.cuda.device_count()
print("GPUS", ngpu, [_t.cuda.get_device_name(i) for i in range(ngpu)], flush=True)
del _t
if ngpu >= 2:      # T4 x2: A on GPU 0, B then C on GPU 1, at the same time
    procs = [subprocess.Popen([sys.executable, f"{W}/worker.py", f"gpu{g}"], env={**os.environ, "CUDA_VISIBLE_DEVICES": str(g)})
             for g in (0, 1)]
    for p in procs:
        p.wait()
else:              # one GPU (P100): A, then B and C
    for g in (0, 1):
        subprocess.run([sys.executable, f"{W}/worker.py", f"gpu{g}"], env={**os.environ, "CUDA_VISIBLE_DEVICES": "0"})
print("WORKERS_DONE secs", round(time.time() - t0), flush=True)

# ---- CLIP check: does each clip match the shot's words, and (B/C) the still it started from? ----
import torch, open_clip, imageio.v3 as iio
from PIL import Image
model, _, prep = open_clip.create_model_and_transforms("ViT-L-14", pretrained="openai")
tok = open_clip.get_tokenizer("ViT-L-14")
model = model.cuda().eval()
def img_emb(ims):
    with torch.no_grad():
        e = model.encode_image(torch.stack([prep(i) for i in ims]).cuda()); return e / e.norm(dim=-1, keepdim=True)
scores = {}
for j in JOBS:
    with torch.no_grad():
        te = model.encode_text(tok([j["subject"]]).cuda()); te = te / te.norm(dim=-1, keepdim=True)
    still = img_emb([Image.open(f"{W}/out/{j['name']}_still.jpg").convert("RGB")])
    row = {"still_vs_text": round(float((still @ te.T).item()), 3)}
    for v in ("A_wan_text", "B_ltx_still", "C_vace_still"):
        f = f"{W}/out/{j['name']}_{v}.mp4"
        if not os.path.exists(f):
            continue
        frames = [Image.fromarray(x) for x in iio.imread(f)]
        e = img_emb([frames[len(frames) // 4], frames[len(frames) // 2], frames[-1]])
        row[v] = {"text": round(float((e @ te.T).mean()), 3), "still": round(float((e @ still.T).mean()), 3),
                  "last_frame_still": round(float((e[-1:] @ still.T).item()), 3)}
    scores[j["name"]] = row
json.dump(scores, open(f"{W}/out/scores.json", "w"), indent=1)
print("SCORES", json.dumps(scores), flush=True)

# ---- one side-by-side per shot: still | A | B | C, each 640x368, same length ----
import imageio_ffmpeg
ff = imageio_ffmpeg.get_ffmpeg_exe()
for j in JOBS:
    n = j["name"]
    ins, labels = [], []
    for v, lab in (("A_wan_text", "A Wan text"), ("B_ltx_still", "B LTX from still"), ("C_vace_still", "C Wan-VACE from still")):
        f = f"{W}/out/{n}_{v}.mp4"
        if os.path.exists(f):
            ins += ["-i", f]; labels.append(lab)
    if not ins:
        continue
    k = len(labels)
    fl = "".join(f"[{i}:v]fps=16,scale=640:368,setsar=1,trim=duration=3.5,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=4,trim=duration=3.5[v{i}];" for i in range(k))
    fl += "".join(f"[v{i}]" for i in range(k)) + (f"hstack=inputs={k}[o]" if k > 1 else "null[o]")
    subprocess.run([ff, "-y", "-loglevel", "error", *ins, "-filter_complex", fl, "-map", "[o]", "-c:v", "libx264",
                    "-crf", "20", "-pix_fmt", "yuv420p", f"{W}/out/{n}_SIDE_BY_SIDE.mp4"], check=False)
    open(f"{W}/out/{n}_SIDE_BY_SIDE.txt", "w").write(" | ".join(labels))
print("ALL_DONE secs", round(time.time() - t0), flush=True)
'''


def jobs() -> list[dict]:
    board = json.loads(BOARD.read_text(encoding="utf-8"))
    chars = board.get("characters") or {}
    out = []
    for i, k, name in PICK:
        sh = board["beats"][i]["shots"][k]
        seed = 1000 + i * 10 + k
        errs: list[str] = []
        got = scenes.shot(prompts.still(sh["still"]), chars, seed=seed, errors=errs)
        if not got:
            raise SystemExit(f"[compare] no still for {name}: {errs[-3:]}")
        print(f"[compare] still {name}: {got.get('provider')} {'(cached)' if got.get('cached') else ''}")
        from PIL import Image, ImageOps
        im = ImageOps.fit(Image.open(got["file"]).convert("RGB"), (832, 480), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=92)
        neg = ", ".join(x for x in (NEGATIVE, EXTRA_NEG, sh.get("negative") or "") if x)
        out.append({"name": name, "beat": i, "seed": seed, "subject": sh["still"]["subject"][:200],
                    "prompt": prompts.clip(sh["still"], sh["clip"])[:2000], "negative": neg[:1000],
                    "still_b64": base64.b64encode(buf.getvalue()).decode()})
    return out


def main() -> int:
    user = kaggle_vc.os.environ["KAGGLE_USERNAME"]
    js = jobs()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "prompts.json").write_text(json.dumps([{k: v for k, v in j.items() if k != "still_b64"} for j in js],
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
    payload = base64.b64encode(json.dumps(js).encode()).decode()
    with tempfile.TemporaryDirectory() as work:
        kaggle_vc._CWD = work
        kn, out = Path(work, "kn"), Path(work, "out")
        kn.mkdir()
        out.mkdir()
        kid = f"{user}/{SLUG}"
        (kn / "run.py").write_text(KERNEL.replace("__JOBS__", payload))
        (kn / "kernel-metadata.json").write_text(json.dumps({
            "id": kid, "title": SLUG, "code_file": "run.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
            "dataset_sources": [], "competition_sources": [], "kernel_sources": []}))
        r = kaggle_vc._kaggle("kernels", "push", "-p", "kn", "--accelerator", ACCEL, check=False)
        print(r.stdout.strip()[-300:], r.stderr.strip()[-300:])
        if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
            raise SystemExit("[compare] Kaggle refused the job")
        t0, st = time.time(), ""
        while time.time() - t0 < 8 * 3600:
            time.sleep(90)
            st = kaggle_vc._kaggle("kernels", "status", kid, check=False).stdout.lower()
            print(f"[compare] {time.time() - t0:.0f}s {st.strip()[-80:]}", flush=True)
            if any(k in st for k in ("complete", "error", "cancel")):
                break
        kaggle_vc._kaggle("kernels", "output", kid, "-p", "out", check=False)
        for f in list(out.rglob("*.mp4")) + list(out.rglob("*.jpg")) + list(out.rglob("*.json")) + list(out.rglob("*.txt")):
            (OUT / f.name).write_bytes(f.read_bytes())
        log = next(out.glob("*.log"), None)
        if log:
            txt = log.read_text(errors="ignore").replace("\\n", "\n")
            (OUT / "kaggle.log").write_text(txt, encoding="utf-8")
            keys = ("gpu ", "encoded", "CLIP ", "failed", "Error", "error:", "SCORES", "DONE", "Traceback")
            print("\n".join(l for l in txt.splitlines() if any(k in l for k in keys))[-4000:])
    print("[compare] files in", OUT)
    return 0


if __name__ == "__main__":
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
