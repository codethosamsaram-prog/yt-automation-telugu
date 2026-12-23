"""Modal clip worker (owner 2026-12-18: "modal.com has $30 credit, use it"; cap: Modal usage limit $30, spend limit
$0.10, and our own ledger stops at MODAL_BUDGET_USD, default $10 a month: owner 2026-12-18 "after 10 dollars
take my permission"). Only DUE boards (dated, waiting to render) get Modal clips; queued scripts wait for Kaggle.

Same clips as the Kaggle worker (gpu_worker/kaggle_kernel.py): Wan2.1-VACE-1.3B, 832x480 @16 fps, 20 steps, first-frame
image when the job has one, RIFE -> 32 fps, Real-ESRGAN -> 1080p, H.264 < 4 MB. The GPU container only MAKES the clip
and returns its bytes; this side (laptop or GitHub Actions) reads the public clip queue and uploads with clipstore, so
no GitHub credential goes to Modal.

    python -m modal run gpu_worker/modal_clips.py --max-clips 1 --gpu L40S      # one test clip
    python -m modal run gpu_worker/modal_clips.py --max-clips 6                 # a normal run
Spend so far: data/modal_ledger.json ({"2026-12": {"usd": .., "clips": ..}}).
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parent.parent
MID = "Wan-AI/Wan2.1-VACE-1.3B-diffusers"
# $/s from modal.com/pricing (2026-12-18)
PRICE = {"T4": 0.000150, "L4": 0.000206, "A10": 0.000275, "L40S": 0.000553, "A100-40GB": 0.000608,
         "A100-80GB": 0.000747, "H100": 0.001192, "H200": 0.001386}
OVERHEAD = 1.2            # CPU + memory on top of the GPU price (generous)
IDLE_S = 60               # scaledown window: an idle container is billed this long after its last clip
BUDGET = float(os.getenv("MODAL_BUDGET_USD", "15"))   # owner 2026-12-22: up to $15, carefully; past $15 ask him
LEDGER = ROOT / "data" / "modal_ledger.json"

app = modal.App("ytauto-clips")
image = (modal.Image.debian_slim(python_version="3.11")
         .apt_install("ffmpeg")
         .pip_install("torch", "diffusers", "transformers", "accelerate", "ftfy", "imageio", "imageio-ffmpeg",
                      "sentencepiece", "safetensors", "huggingface_hub", "numpy", "pillow")
         .env({"HF_HOME": "/cache/hf"})
         .add_local_file(str(ROOT / "ytauto" / "rife_net.py"), "/root/rife_net.py")
         .add_local_file(str(ROOT / "ytauto" / "esrgan_net.py"), "/root/esrgan_net.py")
         .add_local_file(str(ROOT / "ytauto" / "grid_check.py"), "/root/grid_check.py"))
cache = modal.Volume.from_name("ytauto-hf-cache", create_if_missing=True)


@app.cls(image=image, gpu="L40S", volumes={"/cache": cache}, timeout=1800, scaledown_window=IDLE_S, max_containers=3)
class Clipper:
    @modal.enter()
    def load(self):
        import torch
        from diffusers import AutoencoderKLWan, WanVACEPipeline
        from diffusers.schedulers import UniPCMultistepScheduler
        t = time.time()
        vae = AutoencoderKLWan.from_pretrained(MID, subfolder="vae", torch_dtype=torch.float32)
        self.pipe = WanVACEPipeline.from_pretrained(MID, vae=vae, torch_dtype=torch.bfloat16)
        self.pipe.scheduler = UniPCMultistepScheduler.from_config(self.pipe.scheduler.config, flow_shift=3.0)
        self.pipe.to("cuda")
        sys.path.insert(0, "/root")
        try:
            import rife_net
            self.rife = rife_net.load("cuda")
        except Exception as exc:  # noqa: BLE001
            print("RIFE unavailable:", exc); self.rife = None
        try:
            import esrgan_net
            self.sr = esrgan_net.load("cuda", half=True)
        except Exception as exc:  # noqa: BLE001
            print("Real-ESRGAN unavailable:", exc); self.sr = None
        cache.commit()
        self.load_s, self.first = time.time() - t, True
        self.gpu = torch.cuda.get_device_name(0)
        print("loaded on", self.gpu, round(self.load_s), "s")

    def _smooth(self, frames, h, w):
        import numpy as np
        import torch
        x = torch.from_numpy(np.stack(frames)).permute(0, 3, 1, 2).float().cuda()
        ph, pw = (32 - h % 32) % 32, (32 - w % 32) % 32
        x = torch.nn.functional.pad(x, (0, pw, 0, ph), mode="replicate")
        out = []
        with torch.inference_mode():
            for k in range(len(x) - 1):
                out += [x[k], self.rife(torch.stack([x[k], x[k + 1]]).reshape(1, 6, *x.shape[2:]))[0].clamp(0, 1)]
            out.append(x[-1])
        return [f[:, :h, :w].permute(1, 2, 0).cpu().numpy() for f in out]

    @modal.method()
    def make(self, j: dict) -> dict:
        import io
        import subprocess
        import urllib.request

        import torch
        from diffusers.utils import export_to_video
        from PIL import Image, ImageOps
        t = time.time()
        w, h, fps = 832, 480, 16
        n = int(float(j.get("seconds", 3.5)) * fps)
        n = n + (4 - (n - 1) % 4) % 4                                    # Wan needs 4k+1 frames
        kw = dict(prompt=j["prompt"][:2000], negative_prompt=(j.get("negative") or "")[:1000], height=h, width=w,
                  num_frames=n, num_inference_steps=20, guidance_scale=5.0, max_sequence_length=512,
                  generator=torch.Generator("cuda").manual_seed(int(j.get("seed", 7))))
        mode = "text"
        if j.get("image"):
            try:
                req = urllib.request.Request(j["image"], headers={"User-Agent": "ytauto-modal-worker"})
                img = ImageOps.fit(Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=120).read())).convert("RGB"),
                                   (w, h), Image.LANCZOS)
                kw["video"] = [img] + [Image.new("RGB", (w, h), (128, 128, 128))] * (n - 1)
                kw["mask"] = [Image.new("L", (w, h), 0)] + [Image.new("L", (w, h), 255)] * (n - 1)
                mode = "photo" if j.get("mode") == "photo" else "still"
            except Exception as exc:  # noqa: BLE001
                print(j["id"], "first frame unreadable, text only:", exc)
        fr = self.pipe(**kw).frames[0]
        try:                      # a checked pattern over the clip (Kailasa 2026-12-23): try up to 2 other seeds
            import grid_check
            import numpy as np
            grid = lambda f: grid_check.strength(np.stack([np.asarray(x) for x in f[::14]]).mean(-1) * 255)  # noqa: E731
            best = grid(fr)
            print(j["id"], f"grid {best:.1f}")
            for k in (1, 2):
                if best < grid_check.LIMIT:
                    break
                kw["generator"] = torch.Generator("cuda").manual_seed(int(j.get("seed", 7)) + 7919 * k)
                alt = self.pipe(**kw).frames[0]
                g = grid(alt)
                print(j["id"], f"grid {g:.1f} with seed {k + 1}")
                if g < best:
                    fr, best = alt, g
        except Exception as exc:  # noqa: BLE001
            print("grid check failed:", exc)
        gen_s = time.time() - t
        out_fps = fps
        if self.rife is not None:
            try:
                fr, out_fps = self._smooth(fr, h, w), fps * 2
            except Exception as exc:  # noqa: BLE001
                print("RIFE failed:", exc)
        if self.sr is not None:
            try:
                import esrgan_net
                fr = esrgan_net.upscale_frames(self.sr, fr, 1080)
            except Exception as exc:  # noqa: BLE001
                print("Real-ESRGAN failed:", exc); torch.cuda.empty_cache()
        export_to_video(fr, "/tmp/raw.mp4", fps=out_fps)
        for crf in (18, 22, 26, 30):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/raw.mp4", "-an", "-c:v", "libx264",
                            "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p", "/tmp/clip.mp4"], check=True)
            if os.path.getsize("/tmp/clip.mp4") < 4_000_000:
                break
        load_s = self.load_s if self.first else 0.0                     # count each container's load once
        self.first = False
        return {"id": j["id"], "board": j["board"], "mp4": open("/tmp/clip.mp4", "rb").read(), "mode": mode,
                "secs": time.time() - t, "gen_s": gen_s, "load_s": load_s, "gpu": self.gpu}


# ---------- local side: queue, budget, upload ----------

def _ledger() -> dict:
    try:
        return json.loads(LEDGER.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def _month() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m")


def spent() -> float:
    return float(_ledger().get(_month(), {}).get("usd", 0.0))


def _add(usd: float, clips: int, gpu: str) -> None:
    led = _ledger()
    m = led.setdefault(_month(), {"usd": 0.0, "clips": 0})
    m["usd"] = round(m["usd"] + usd, 4)
    m["clips"] += clips
    m.setdefault("per_clip", {})[gpu] = round(usd / max(clips, 1), 4)
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(led, indent=1), encoding="utf-8")


def _next_queued() -> str | None:
    """board id of the queued script that is released next (lowest queue_order)."""
    best = None
    for f in sorted((ROOT / "boards" / "queue").glob("*.json")):
        try:
            b = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        k = (float(b.get("queue_order") or 999), f.stem)
        if best is None or k < best[0]:
            best = (k, b.get("clip_board") or f.stem)
    return best[1] if best else None


def todo(limit: int) -> list[dict]:
    """Pending jobs with a first-frame image: boards that are DUE (held dated boards) first, then the queue order."""
    sys.path.insert(0, str(ROOT))
    from ytauto import clipstore
    due, invalid = set(), set()
    try:
        st = json.loads((ROOT / "data" / "clip_status.json").read_text(encoding="utf-8"))
        due = {v["board_id"] for k, v in st.get("boards", {}).items() if not k.startswith("boards/queue/")}
        # a board that fails the writer (e.g. too short) will be lengthened, which moves its clip ids: wait for it
        invalid = {v["board_id"] for v in st.get("boards", {}).values() if v.get("invalid")}
    except Exception:  # noqa: BLE001
        pass
    q = [b for b in clipstore.queue(limit=10)["queue"] if b["board"] not in invalid]
    # owner 2026-12-18 evening "reduce Modal usage": boards that are due to render; owner 2026-12-20 "never trust
    # Kaggle": plus the NEXT queued script (lowest queue_order), so the next release renders at once. The monthly
    # $ cap (BUDGET) still stops everything.
    nxt = _next_queued()
    q = [b for b in q if b["board"] in due or b["board"] == nxt]
    q.sort(key=lambda b: b["board"] not in due)   # due boards first (stable sort keeps the queue order)
    out = []
    for b in q:
        for j in b["jobs"]:
            if j["id"] not in b["done"] and j.get("image"):
                out.append({**j, "board": b["board"]})
    return out[:limit]


@app.local_entrypoint()
def main(max_clips: int = 6, gpu: str = "L40S", save: str = ""):
    sys.path.insert(0, str(ROOT))
    from ytauto import clipstore
    price = PRICE[gpu] * OVERHEAD
    est = 900 * price                                                   # worst case ~15 min per clip incl. load
    left = BUDGET - spent()
    n = min(max_clips, int(left // est))
    print(f"[modal] {_month()}: spent ${spent():.2f} of ${BUDGET:.0f} (about Rs {spent() * 85:.0f}); room for {n} clips on {gpu}")
    if n <= 0:
        print(f"[modal] ${BUDGET:.0f} monthly limit reached: nothing started. The owner must say yes before more "
              "(repo variable MODAL_BUDGET_USD); Kaggle keeps making clips meanwhile")
        return
    jobs = todo(n)
    if not jobs:
        print("[modal] no pending clips")
        return
    made, usd = 0, 0.0
    worker = Clipper.with_options(gpu=gpu)()
    for r in worker.make.map(jobs, return_exceptions=True):
        if isinstance(r, Exception):
            print("[modal] clip failed:", r)
            continue
        cost = (r["secs"] + r["load_s"]) * price
        usd += cost
        _add(cost, 1, gpu)                    # booked per clip: a run cut off midway still counts what it spent
        url = clipstore.put_clip(r["board"], r["id"], r["mp4"])
        made += 1
        if save:
            Path(save).mkdir(parents=True, exist_ok=True)
            (Path(save) / f"{r['id']}.mp4").write_bytes(r["mp4"])
        print(f"[modal] CLIP {r['board']}/{r['id']} {r['mode']} on {r['gpu']}: gen {r['gen_s']:.0f}s, total "
              f"{r['secs']:.0f}s (+load {r['load_s']:.0f}s) = ${cost:.3f} (Rs {cost * 85:.1f}); "
              f"{'uploaded' if url else 'already in the store'}")
    idle = IDLE_S * price * min(len(jobs), 3)                          # containers idle until scale-down
    usd += idle
    _add(idle, 0, gpu)
    print(f"[modal] made {made}/{len(jobs)} clips for ${usd:.2f} (about Rs {usd * 85:.0f}); month ${spent():.2f}")
