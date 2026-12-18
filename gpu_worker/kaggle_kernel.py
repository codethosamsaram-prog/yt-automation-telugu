"""Kaggle clip worker (owner 2026-12-15: the college GPU is gone, clips now come from Kaggle's free 2x T4).

Runs ON Kaggle, pushed by ytauto/kaggle_clips.py (the repo, a repo-only GitHub token and the hour budget are filled in
there). Since 2026-12-18 the clip queue lives in GitHub Releases (ytauto/clipstore.py: one prerelease `clips-<board>`
per video with jobs.json + <id>.mp4 + img-<id>.jpg): read the queued jobs, make each clip, upload the mp4 as an asset.

Model = Wan 2.1 VACE 1.3B (won the 2026-12-14 T4 test): the job's "image" (the shot's Z-Image still, or a real
archive photo) is frame 1 and the detailed prompt moves it. Keeps the still's correct Indian look; Wan text-only drew
the wrong content, so jobs WITHOUT an image are skipped (the render shows that shot's still instead). If an image URL
can't be read at clip time, that one clip is made from text.

Per batch: GPU 0 encodes every prompt with the UMT5 encoder (fp16, ~11 GB, then freed), then one worker process per
T4 claims jobs one by one (claim files) and makes them: 832x480, 16 fps, 20 steps, ~25 min per clip on a T4.
A clip is only started if it can finish before the session budget ends (Kaggle stops GPU sessions at 12 h).
With nothing left to make the session ENDS at once, so it never burns weekly GPU quota idling.
"""

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

REPO = "__REPO__"
KEY = "__KEY__"
HOURS = float("__HOURS__")
CLIP_MIN = 27.0                     # one clip on a T4, minutes (measured 25.5) + upload
W = "/kaggle/working"
TMP = "/tmp/clips"
START = time.time()
END = START + HOURS * 3600
MID = "Wan-AI/Wan2.1-VACE-1.3B-diffusers"
RIFE_NET = __RIFE_NET__             # ytauto/rife_net.py source, filled in by ytauto/kaggle_clips.py
ESRGAN_NET = __ESRGAN_NET__         # ytauto/esrgan_net.py source (Real-ESRGAN compact x4), same way


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)



def gh(method, url, data=None, ctype="application/json", raw=False):
    """GitHub API call (clip store = release assets, ytauto/clipstore.py; Vercel Blob was suspended 2026-12-17)."""
    if not url.startswith("http"):
        url = "https://api.github.com" + url
    h = {"Accept": "application/octet-stream" if raw else "application/vnd.github+json",
         "User-Agent": "kaggle-gpu-worker", "Content-Type": ctype}
    if KEY:                                           # no key = read-only: the repo is public
        h["Authorization"] = f"Bearer {KEY}"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method, headers=h), timeout=300) as r:
                b = r.read()
                return b if raw else (json.loads(b.decode()) if b else {})
        except urllib.error.HTTPError as e:
            if e.code in (502, 503, 504) and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            raise

def assets(rel_id):
    out, page = [], 1
    while True:
        got = gh("GET", f"/repos/{REPO}/releases/{rel_id}/assets?per_page=100&page={page}")
        out += got
        if len(got) < 100:
            return out
        page += 1

def put_clip(board, jid, data):
    if not KEY:
        # no GitHub token on Kaggle (owner 2026-12-18): the clip goes into this session's OUTPUT; the Kaggle doctor
        # (ytauto/kaggle_clips.py sync, on GitHub Actions) downloads the output and uploads it to the clip store.
        d = f"/kaggle/working/clips/{board}"
        os.makedirs(d, exist_ok=True)
        open(f"{d}/{jid}.mp4.part", "wb").write(data)
        os.replace(f"{d}/{jid}.mp4.part", f"{d}/{jid}.mp4")
        return
    rel = gh("GET", f"/repos/{REPO}/releases/tags/clips-{board}")
    if any(a["name"] == f"{jid}.mp4" for a in assets(rel["id"])):
        return                                       # already made by another session: fine
    try:
        gh("POST", f"https://uploads.github.com/repos/{REPO}/releases/{rel['id']}/assets?name={jid}.mp4", data, "video/mp4")
    except urllib.error.HTTPError as e:
        if e.code != 422:                            # 422 = name taken meanwhile
            raise

def queue():
    """Videos with clips still to make, oldest release first (max 4), like the old GET /api/clips."""
    rels, page = [], 1
    while True:
        got = gh("GET", f"/repos/{REPO}/releases?per_page=100&page={page}")
        rels += [r for r in got if r["tag_name"].startswith("clips-")]
        if len(got) < 100:
            break
        page += 1
    # owner 2026-12-18 clips-first: a board that is already DUE (a dated board held by render.yml's gate, i.e. not under
    # boards/queue/ in data/clip_status.json) goes before the scripts queued ahead, else it waits days behind them.
    due = set()
    try:
        with urllib.request.urlopen(f"https://raw.githubusercontent.com/{REPO}/main/data/clip_status.json", timeout=30) as r:
            st = json.loads(r.read().decode())
        due = {v["board_id"] for k, v in st.get("boards", {}).items() if not k.startswith("boards/queue/")}
        # boards failing the writer (too short) get lengthened, which moves their clip ids: skip them until fixed
        invalid = {v["board_id"] for v in st.get("boards", {}).values() if v.get("invalid")}
        rels = [r for r in rels if r["tag_name"][len("clips-"):] not in invalid]
    except Exception as e:                           # no status yet: plain oldest-first
        log("clip_status.json unavailable:", e)
    out = []
    for rel in sorted(rels, key=lambda r: (r["tag_name"][len("clips-"):] not in due, r["created_at"])):
        jobs, done = [], {}
        for a in assets(rel["id"]):
            if a["name"] == "jobs.json":
                jobs = json.loads(gh("GET", a["url"], raw=True).decode())
            elif a["name"].endswith(".mp4"):
                done[a["name"][:-4]] = a["browser_download_url"]
        board = rel["tag_name"][len("clips-"):]
        for j in jobs:                               # made earlier in THIS session, not uploaded yet (no-key mode)
            if os.path.exists(f"/kaggle/working/clips/{board}/{j['id']}.mp4"):
                done.setdefault(j["id"], "local")
        if any(j["id"] not in done for j in jobs):
            out.append({"board": rel["tag_name"][len("clips-"):], "jobs": jobs, "done": done})
        if len(out) >= 4:
            break
    return {"queue": out}


WORKER = r'''
import json, os, sys, time, glob, traceback, subprocess, urllib.request, urllib.error, io
import torch
from PIL import Image, ImageOps
from diffusers import WanVACEPipeline, AutoencoderKLWan
from diffusers.schedulers import UniPCMultistepScheduler
from diffusers.utils import export_to_video
import imageio_ffmpeg

g, B, REPO, KEY, END, CLIP_MIN, MID = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]
def log(*a): print(time.strftime("%H:%M:%S"), f"gpu{g}", *a, flush=True)
jobs = json.load(open(f"{B}/jobs.json"))
embeds = torch.load(f"{B}/embeds.pt")
vae = AutoencoderKLWan.from_pretrained(MID, subfolder="vae", torch_dtype=torch.float32)
pipe = WanVACEPipeline.from_pretrained(MID, vae=vae, text_encoder=None, torch_dtype=torch.float16)
pipe.scheduler = UniPCMultistepScheduler.from_config(pipe.scheduler.config, flow_shift=3.0)
pipe.to("cuda"); pipe.vae.enable_tiling()
log("loaded", torch.cuda.get_device_name(0))
w, h, fps = 832, 480, 16
try:   # RIFE (owner 2026-12-16): 16 -> 32 fps of real in-between frames, a few seconds per clip on the T4
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import rife_net
    rife = rife_net.load("cuda")
except Exception:
    traceback.print_exc(); rife = None; log("RIFE unavailable: clips stay 16 fps")
try:   # Real-ESRGAN (owner 2026-12-18 "more repos"): 832x480 -> 1080p with real detail, ~0.1 s/frame on a T4
    import esrgan_net
    sr = esrgan_net.load("cuda", half=True)
except Exception:
    traceback.print_exc(); sr = None; log("Real-ESRGAN unavailable: clips stay 832x480")

def smooth(frames):
    """frames (n, h, w, 3) floats 0-1 -> 2n-1 frames with a RIFE frame between every pair."""
    import numpy as np
    x = torch.from_numpy(np.stack(frames)).permute(0, 3, 1, 2).float().cuda()
    ph, pw = (32 - h % 32) % 32, (32 - w % 32) % 32
    x = torch.nn.functional.pad(x, (0, pw, 0, ph), mode="replicate")
    out = []
    with torch.inference_mode():
        for k in range(len(x) - 1):
            out += [x[k], rife(torch.stack([x[k], x[k + 1]]).reshape(1, 6, *x.shape[2:]))[0].clamp(0, 1)]
        out.append(x[-1])
    return [f[:, :h, :w].permute(1, 2, 0).cpu().numpy() for f in out]
times = []

def first_frame(url):
    req = urllib.request.Request(url, headers={"User-Agent": "kaggle-gpu-worker"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return ImageOps.fit(Image.open(io.BytesIO(r.read())).convert("RGB"), (w, h), Image.LANCZOS)

def gh(method, url, data=None, ctype="application/json", raw=False):
    "GitHub API call (clip store = release assets, ytauto/clipstore.py; Vercel Blob was suspended 2026-12-17)."
    if not url.startswith("http"):
        url = "https://api.github.com" + url
    h = {"Accept": "application/octet-stream" if raw else "application/vnd.github+json",
         "User-Agent": "kaggle-gpu-worker", "Content-Type": ctype}
    if KEY:                                           # no key = read-only: the repo is public
        h["Authorization"] = f"Bearer {KEY}"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method, headers=h), timeout=300) as r:
                b = r.read()
                return b if raw else (json.loads(b.decode()) if b else {})
        except urllib.error.HTTPError as e:
            if e.code in (502, 503, 504) and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            raise

def assets(rel_id):
    out, page = [], 1
    while True:
        got = gh("GET", f"/repos/{REPO}/releases/{rel_id}/assets?per_page=100&page={page}")
        out += got
        if len(got) < 100:
            return out
        page += 1

def put_clip(board, jid, data):
    if not KEY:
        # no GitHub token on Kaggle (owner 2026-12-18): the clip goes into this session's OUTPUT; the Kaggle doctor
        # (ytauto/kaggle_clips.py sync, on GitHub Actions) downloads the output and uploads it to the clip store.
        d = f"/kaggle/working/clips/{board}"
        os.makedirs(d, exist_ok=True)
        open(f"{d}/{jid}.mp4.part", "wb").write(data)
        os.replace(f"{d}/{jid}.mp4.part", f"{d}/{jid}.mp4")
        return
    rel = gh("GET", f"/repos/{REPO}/releases/tags/clips-{board}")
    if any(a["name"] == f"{jid}.mp4" for a in assets(rel["id"])):
        return                                       # already made by another session: fine
    try:
        gh("POST", f"https://uploads.github.com/repos/{REPO}/releases/{rel['id']}/assets?name={jid}.mp4", data, "video/mp4")
    except urllib.error.HTTPError as e:
        if e.code != 422:                            # 422 = name taken meanwhile
            raise

def put(board, jid, data):
    put_clip(board, jid, data)

for j in jobs:
    try:
        fd = os.open(f"{B}/claim_{j['id']}", os.O_CREAT | os.O_EXCL)      # the other T4 may have it
        os.close(fd)
    except FileExistsError:
        continue
    est = (sum(times) / len(times)) if times else CLIP_MIN * 60
    if time.time() + est > END:
        log("no time left for another clip before the session budget ends")
        break
    t = time.time()
    try:
        n = int(float(j.get("seconds", 3.5)) * fps)
        n = n + (4 - (n - 1) % 4) % 4                                  # Wan needs 4k+1 frames
        pe, ne = embeds[j["id"]]
        kw = dict(prompt_embeds=pe.to("cuda"), negative_prompt_embeds=ne.to("cuda"), height=h, width=w, num_frames=n,
                  num_inference_steps=20, guidance_scale=5.0,
                  generator=torch.Generator("cuda").manual_seed(int(j.get("seed", 7))))
        mode = "text"
        if j.get("image"):
            try:
                img = first_frame(j["image"])
                kw["video"] = [img] + [Image.new("RGB", (w, h), (128, 128, 128))] * (n - 1)
                kw["mask"] = [Image.new("L", (w, h), 0)] + [Image.new("L", (w, h), 255)] * (n - 1)
                mode = j.get("mode") if j.get("mode") in ("photo",) else "still"
            except Exception:
                traceback.print_exc(); log(j["id"], "first frame unreadable: making it from text")
        fr = pipe(**kw).frames[0]
        raw, small = f"/tmp/raw_{g}.mp4", f"/tmp/clip_{g}.mp4"
        out_fps = fps
        if rife is not None:
            try:
                fr, out_fps = smooth(fr), fps * 2
            except Exception:
                traceback.print_exc(); log(j["id"], "RIFE failed: keeping 16 fps")
        if sr is not None:
            try:
                t_sr = time.time()
                fr = esrgan_net.upscale_frames(sr, fr, 1080)
                log(j["id"], "Real-ESRGAN", f"{fr[0].shape[1]}x{fr[0].shape[0]}", round(time.time() - t_sr), "s")
            except Exception:
                traceback.print_exc(); log(j["id"], "Real-ESRGAN failed: keeping 832x480"); torch.cuda.empty_cache()
        export_to_video(fr, raw, fps=out_fps)
        for crf in (18, 22, 26, 30):
            subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", raw, "-an", "-c:v", "libx264",
                            "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p", small], check=True)
            if os.path.getsize(small) < 4_000_000:
                break
        put(j["board"], j["id"], open(small, "rb").read())
        times.append(time.time() - t)
        log("CLIP", j["board"], j["id"], "beat", j.get("beat"), "HERO" if j.get("hero") else "", mode,
            "secs", round(times[-1]), "vram", round(torch.cuda.max_memory_allocated() / 1e9, 1))
    except Exception:
        traceback.print_exc(); log("FAILED", j["board"], j["id"])
        open(f"{B}/failed_{j['id']}", "w").write("1")
        torch.cuda.empty_cache()
'''


def encode(batch, B):
    """Every prompt -> UMT5 embeds (512 tokens, the full detailed prompt), once, on GPU 0; the encoder is freed after."""
    import torch
    from diffusers import WanVACEPipeline
    pipe = WanVACEPipeline.from_pretrained(MID, transformer=None, vae=None, torch_dtype=torch.float16)
    pipe.text_encoder.to("cuda")
    out = {}
    with torch.no_grad():
        for j in batch:
            pe, ne = pipe.encode_prompt(j["prompt"][:2000], j.get("negative", "")[:1000], True, 1,
                                        max_sequence_length=512, device="cuda")
            out[j["id"]] = (pe.cpu(), ne.cpu())
    torch.save(out, f"{B}/embeds.pt")
    del pipe
    import gc
    gc.collect()
    torch.cuda.empty_cache()
    log("encoded", len(batch), "prompts")


def main():
    subprocess.run("pip install -q -U diffusers transformers accelerate ftfy imageio imageio-ffmpeg sentencepiece safetensors huggingface_hub",
                   shell=True, check=True)
    import torch
    ngpu = torch.cuda.device_count()
    log("GPUS", ngpu, [torch.cuda.get_device_name(i) for i in range(ngpu)], "budget h", HOURS)
    if ngpu == 0:
        sys.exit("no GPU in this session (Kaggle gave a CPU machine)")
    failed, made, rnd = {}, 0, 0
    while True:
        left_min = (END - time.time()) / 60
        if left_min < CLIP_MIN + 15:            # +15: load + encode time of a new batch
            log("session budget used up"); break
        st = queue()
        todo = []
        for q in st.get("queue") or []:
            done = q.get("done") or {}
            for j in q.get("jobs") or []:
                if j["id"] not in done and j.get("image") and failed.get(j["id"], 0) < 2:
                    todo.append({**j, "board": q["board"]})
        if not todo:
            log("queue empty (no pending clip with a first-frame image): ending the session (saves GPU quota)"); break
        fit = max(1, int(ngpu * (left_min - 15) // CLIP_MIN))
        batch = todo[:fit]
        rnd += 1
        B = f"{TMP}/b{rnd}"
        os.makedirs(B, exist_ok=True)
        json.dump(batch, open(f"{B}/jobs.json", "w"))
        log(f"batch {rnd}: {len(batch)} of {len(todo)} pending clips, {left_min:.0f} min left")
        encode(batch, B)
        procs = [subprocess.Popen([sys.executable, f"{TMP}/worker.py", str(i), B, REPO, KEY, str(END), str(CLIP_MIN), MID],
                                  env={**os.environ, "CUDA_VISIBLE_DEVICES": str(i)}) for i in range(min(ngpu, 2))]
        for p in procs:
            p.wait()
        for j in batch:
            if os.path.exists(f"{B}/failed_{j['id']}"):
                failed[j["id"]] = failed.get(j["id"], 0) + 1
            elif os.path.exists(f"{B}/claim_{j['id']}"):
                made += 1
        if all(not os.path.exists(f"{B}/claim_{j['id']}") for j in batch):
            break                                # workers stopped on time without touching anything
    log("SESSION_DONE clips", made, "hours", round((time.time() - START) / 3600, 2))
    json.dump({"made": made, "failed": failed}, open(f"{W}/summary.json", "w"))


os.makedirs(TMP, exist_ok=True)
open(f"{TMP}/worker.py", "w").write(WORKER)
open(f"{TMP}/rife_net.py", "w").write(RIFE_NET)
open(f"{TMP}/esrgan_net.py", "w").write(ESRGAN_NET)
main()
