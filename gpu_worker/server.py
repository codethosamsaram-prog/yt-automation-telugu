"""GPU worker for the college A6000: a small HTTP server that runs FIXED models only (no code from outside).

    POST /jobs   {"kind": "image" | "clip" | "tts", ...}   -> {"id": "..."}
    GET  /jobs/<id>                                       -> {"status": "queued|running|done|error", "error": ...}
    GET  /jobs/<id>/result                                -> the bytes (png / mp4 / zip of wavs)
    GET  /health                                          -> GPU name, VRAM, queue length

Every request needs the header  Authorization: Bearer <GPU_SECRET>  (from worker.env). Jobs run one at a time on
the GPU; only one model family is kept in VRAM (switching costs ~30-60 s, so the renderer sends work grouped).

Models (all open licences, downloaded once into the Hugging Face cache, ~60 GB):
  image  Tongyi-MAI/Z-Image-Turbo           (Apache-2.0)  1920x1088, 9 steps
  clip   Wan-AI/Wan2.2-TI2V-5B-Diffusers    (Apache-2.0)  image-to-video, 1280x704, 24 fps
         (WAN_MODEL=Wan-AI/Wan2.2-I2V-A14B-Diffusers for the bigger model: better motion, ~3x slower)
  tts    k2-fsa/OmniVoice                   (Apache-2.0)  Telugu narration cloned from a reference clip
"""

from __future__ import annotations

import base64
import gc
import io
import json
import os
import queue
import tempfile
import threading
import time
import traceback
import uuid
import zipfile
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import Response

SECRET = os.environ.get("GPU_SECRET", "")
WAN_MODEL = os.environ.get("WAN_MODEL", "Wan-AI/Wan2.2-TI2V-5B-Diffusers")
WAN_STEPS = int(os.environ.get("WAN_STEPS", "30"))
OUT = Path(os.environ.get("WORKER_OUT", Path(tempfile.gettempdir()) / "ytauto_gpu_jobs"))
OUT.mkdir(parents=True, exist_ok=True)

app = FastAPI()
jobs: dict[str, dict] = {}
todo: "queue.Queue[str]" = queue.Queue()
_loaded: dict[str, object] = {}   # at most one model family at a time


def _auth(authorization: str | None) -> None:
    if not SECRET or authorization != f"Bearer {SECRET}":
        raise HTTPException(401, "bad key")


# ---------- models ----------

def _free_except(name: str) -> None:
    import torch
    for k in list(_loaded):
        if k != name:
            del _loaded[k]
    gc.collect()
    torch.cuda.empty_cache()


def _zimage():
    if "image" not in _loaded:
        _free_except("image")
        import torch
        from diffusers import ZImagePipeline
        pipe = ZImagePipeline.from_pretrained("Tongyi-MAI/Z-Image-Turbo", torch_dtype=torch.bfloat16)
        _loaded["image"] = pipe.to("cuda")
    return _loaded["image"]


def _wan():
    if "clip" not in _loaded:
        _free_except("clip")
        import torch
        from diffusers import AutoencoderKLWan, WanImageToVideoPipeline
        vae = AutoencoderKLWan.from_pretrained(WAN_MODEL, subfolder="vae", torch_dtype=torch.float32)
        pipe = WanImageToVideoPipeline.from_pretrained(WAN_MODEL, vae=vae, torch_dtype=torch.bfloat16)
        if "A14B" in WAN_MODEL:
            pipe.enable_model_cpu_offload()   # two 14B experts don't fit 48 GB together
        else:
            pipe.to("cuda")
        _loaded["clip"] = pipe
    return _loaded["clip"]


def _omnivoice():
    if "tts" not in _loaded:
        _free_except("tts")
        os.environ["USE_TF"] = "0"
        os.environ["TRANSFORMERS_NO_TF"] = "1"
        import torch
        from omnivoice import OmniVoice
        _loaded["tts"] = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
    return _loaded["tts"]


# ---------- jobs ----------

ONLY_CLIPS = os.environ.get("ONLY_CLIPS", "1") == "1"   # owner 2026-11-30: this GPU makes ONLY video clips


def run_image(j: dict, out: Path) -> Path:
    import torch
    pipe = _zimage()
    w, h = int(j.get("width", 1920)), int(j.get("height", 1088))
    img = pipe(prompt=j["prompt"][:2000], width=w - w % 16, height=h - h % 16,
               num_inference_steps=int(j.get("steps", 9)), guidance_scale=0.0,
               generator=torch.Generator("cuda").manual_seed(int(j.get("seed", 7)))).images[0]
    dst = out / "image.png"
    img.save(dst)
    return dst


def run_clip(j: dict, out: Path) -> Path:
    import torch
    from diffusers.utils import export_to_video
    from PIL import Image
    pipe = _wan()
    img = Image.open(io.BytesIO(base64.b64decode(j["image_b64"]))).convert("RGB")
    w, h = (1280, 704) if "5B" in WAN_MODEL else (832, 480)
    img = img.resize((w, h), Image.LANCZOS)
    fps = 24 if "5B" in WAN_MODEL else 16
    frames = int(float(j.get("seconds", 3.5)) * fps)
    frames = frames - (frames - 1) % 4          # Wan needs 4k+1 frames
    video = pipe(image=img, prompt=j["prompt"][:2000],
                 negative_prompt=j.get("negative", "blurry, distorted faces, morphing, text, watermark, jittery"),
                 height=h, width=w, num_frames=frames, num_inference_steps=int(j.get("steps", WAN_STEPS)),
                 guidance_scale=5.0, generator=torch.Generator("cuda").manual_seed(int(j.get("seed", 7)))).frames[0]
    dst = out / "clip.mp4"
    export_to_video(video, str(dst), fps=fps)
    return dst


def run_tts(j: dict, out: Path) -> Path:
    import numpy as np
    import soundfile as sf
    model = _omnivoice()
    ref = out / "ref.wav"
    ref.write_bytes(base64.b64decode(j["ref_wav_b64"]))
    prompt = model.create_voice_clone_prompt(ref_audio=str(ref))
    dst = out / "tts.zip"
    with zipfile.ZipFile(dst, "w") as z:
        for name, text in j["lines"]:
            y = np.asarray(model.generate(text=text, voice_clone_prompt=prompt, speed=float(j.get("speed", 1.0)))[0],
                           np.float32)
            buf = io.BytesIO()
            sf.write(buf, y, 24000, format="WAV")
            z.writestr(f"{name}.wav", buf.getvalue())
    return dst


RUNNERS = {"image": run_image, "clip": run_clip, "tts": run_tts}


def worker() -> None:
    while True:
        jid = todo.get()
        job = jobs[jid]
        job["status"], t0 = "running", time.time()
        out = OUT / jid
        out.mkdir(exist_ok=True)
        try:
            job["file"] = str(RUNNERS[job["kind"]](job.pop("req"), out))
            job["status"] = "done"
        except Exception as exc:  # noqa: BLE001 - report to the caller, keep serving
            traceback.print_exc()
            job["status"], job["error"] = "error", f"{type(exc).__name__}: {str(exc)[:400]}"
            job.pop("req", None)
        job["seconds"] = round(time.time() - t0, 1)
        print(f"[job] {job['kind']} {jid} {job['status']} in {job['seconds']} s", flush=True)
        _gc_old()


def _gc_old() -> None:
    """Results are fetched within minutes; drop anything older than 6 h so the disk never fills."""
    cutoff = time.time() - 6 * 3600
    for jid, job in list(jobs.items()):
        if job["created"] < cutoff and job["status"] in ("done", "error"):
            f = job.get("file")
            if f and Path(f).exists():
                for p in Path(f).parent.glob("*"):
                    p.unlink(missing_ok=True)
            jobs.pop(jid, None)


@app.get("/health")
def health(authorization: str | None = Header(None)):
    _auth(authorization)
    import torch
    p = torch.cuda.get_device_properties(0)
    return {"ok": True, "gpu": p.name, "vram_gb": round(p.total_memory / 2**30, 1), "queue": todo.qsize(),
            "loaded": list(_loaded), "wan": WAN_MODEL}


@app.post("/jobs")
async def submit(request: Request, authorization: str | None = Header(None)):
    _auth(authorization)
    req = await request.json()
    if req.get("kind") not in RUNNERS:
        raise HTTPException(400, "kind must be image, clip or tts")
    if ONLY_CLIPS and req["kind"] != "clip":
        raise HTTPException(403, "this worker makes only video clips (ONLY_CLIPS=1)")
    jid = uuid.uuid4().hex[:12]
    jobs[jid] = {"kind": req["kind"], "status": "queued", "created": time.time(), "req": req}
    todo.put(jid)
    return {"id": jid, "ahead": todo.qsize() - 1}


@app.get("/jobs/{jid}")
def status(jid: str, authorization: str | None = Header(None)):
    _auth(authorization)
    job = jobs.get(jid) or {}
    if not job:
        raise HTTPException(404, "unknown job")
    return {k: job.get(k) for k in ("kind", "status", "error", "seconds")}


@app.get("/jobs/{jid}/result")
def result(jid: str, authorization: str | None = Header(None)):
    _auth(authorization)
    job = jobs.get(jid) or {}
    if job.get("status") != "done":
        raise HTTPException(409, "not ready")
    data = Path(job["file"]).read_bytes()
    kind = {"image": "image/png", "clip": "video/mp4", "tts": "application/zip"}[job["kind"]]
    return Response(data, media_type=kind)


threading.Thread(target=worker, daemon=True).start()
