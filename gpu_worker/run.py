"""Start the GPU worker: the server + a free Cloudflare tunnel, and tell the recorder site where it is.

    python run.py            # normal start (start_windows.bat / start_linux.sh call this)
    python run.py selftest   # make one image, one clip and two narration lines locally, then exit

No ports are opened on this machine: cloudflared connects OUT to Cloudflare and gets a random
https://<words>.trycloudflare.com address. Every 5 minutes the address is re-sent to the recorder site
(signed with GPU_SECRET), so the cloud render knows the GPU is online. Close this window = GPU offline;
the videos then fall back to the free cloud GPUs automatically.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_env() -> None:
    f = HERE / "worker.env"
    if not f.exists():
        sys.exit("worker.env is missing. Copy worker.env from the laptop into this folder.")
    for line in f.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())
    if not os.environ.get("GPU_SECRET"):
        sys.exit("worker.env has no GPU_SECRET")


def cloudflared() -> str:
    """The cloudflared binary next to this file (downloaded once from Cloudflare's GitHub releases)."""
    win = platform.system() == "Windows"
    exe = HERE / ("cloudflared.exe" if win else "cloudflared")
    if exe.exists():
        return str(exe)
    if shutil.which("cloudflared"):
        return shutil.which("cloudflared")
    name = "cloudflared-windows-amd64.exe" if win else "cloudflared-linux-amd64"
    url = f"https://github.com/cloudflare/cloudflared/releases/latest/download/{name}"
    print("downloading cloudflared ...", flush=True)
    urllib.request.urlretrieve(url, exe)
    if not win:
        exe.chmod(exe.stat().st_mode | stat.S_IEXEC)
    return str(exe)


def register(url: str) -> None:
    site = os.environ.get("RECORDER_URL", "https://yt-recorder.vercel.app").rstrip("/")
    ts = str(int(time.time()))
    sig = hmac.new(os.environ["GPU_SECRET"].encode(), f"{url}|{ts}".encode(), hashlib.sha256).hexdigest()
    body = json.dumps({"url": url, "ts": ts, "sig": sig}).encode()
    req = urllib.request.Request(f"{site}/api/gpu", data=body, method="POST",
                                 headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=20).read()
        print(f"[online] the cloud render can now use this GPU ({url})", flush=True)
    except Exception as exc:  # noqa: BLE001 - try again on the next heartbeat
        print(f"[warn] could not tell the recorder site: {exc}", flush=True)


def tunnel(port: int) -> None:
    proc = subprocess.Popen([cloudflared(), "tunnel", "--no-autoupdate", "--url", f"http://127.0.0.1:{port}"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="ignore")
    url = None
    for line in proc.stdout:
        m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", line)
        if m and not url:
            url = m.group(0)
            time.sleep(5)   # the hostname needs a moment before it resolves

            def beat(u=url):
                while proc.poll() is None:
                    register(u)
                    time.sleep(300)
            threading.Thread(target=beat, daemon=True).start()
    sys.exit("cloudflared stopped. Start this window again.")


def selftest() -> None:
    import base64
    import server
    out = Path(server.OUT) / "selftest"
    out.mkdir(parents=True, exist_ok=True)
    t = time.time()
    img = server.run_image({"prompt": "ancient North Indian stone temple in Himalayan mist at sunrise, "
                                      "cinematic film still, photorealistic", "seed": 3}, out)
    print(f"image OK in {time.time() - t:.0f} s -> {img}")
    t = time.time()
    clip = server.run_clip({"image_b64": base64.b64encode(img.read_bytes()).decode(),
                            "prompt": "mist drifting slowly past the temple, prayer flags moving in the wind, "
                                      "slow camera push in", "seconds": 3.5}, out)
    print(f"clip OK in {time.time() - t:.0f} s -> {clip}")
    ref = HERE / "voice_ref.wav"
    if ref.exists():
        t = time.time()
        z = server.run_tts({"ref_wav_b64": base64.b64encode(ref.read_bytes()).decode(),
                            "lines": [["beat_00", "నమస్కారం, ఇది ఒక పరీక్ష."], ["beat_01", "కేదార్‌నాథ్ ఆలయం చాలా పురాతనమైనది."]]},
                           out)
        print(f"tts OK in {time.time() - t:.0f} s -> {z}")
    print("SELFTEST PASSED. Run the start script for real now.")


def main() -> None:
    load_env()
    sys.path.insert(0, str(HERE))
    if sys.argv[1:] == ["selftest"]:
        selftest()
        return
    port = int(os.environ.get("PORT", "8765"))
    threading.Thread(target=tunnel, args=(port,), daemon=True).start()
    import uvicorn
    uvicorn.run("server:app", host="127.0.0.1", port=port, log_level="warning")


if __name__ == "__main__":
    main()
