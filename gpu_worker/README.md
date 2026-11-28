# College GPU worker (RTX A6000)

This folder lets the cloud video robot use the college GPU for AI images, 25-30 video clips per video,
and narration. It runs only these fixed models (Z-Image-Turbo, Wan 2.2, OmniVoice) and no other code.
It opens no ports: a free Cloudflare tunnel connects OUT. Close the window and the GPU is offline;
the videos then fall back to the free cloud GPUs on their own.

**Ask the lab in-charge first** and agree on a time slot. Each video uses the GPU for about 1.5-2 hours.

## What the PC needs
- An NVIDIA driver (`nvidia-smi` works in a terminal)
- Python 3.10, 3.11 or 3.12 (on Windows, tick "Add python.exe to PATH" when installing)
- About 100 GB of free disk on the drive where this folder sits (models are downloaded once)
- Internet that allows huggingface.co, download.pytorch.org, github.com and *.trycloudflare.com

## One-time setup (about 30-60 min, mostly downloads)
1. Copy this whole `gpu_worker` folder to the PC, **including `worker.env`** (it holds the secret key).
2. Optional, for the narration test: put a short voice clip named `voice_ref.wav` in the folder.
3. Windows: double-click `setup_windows.bat`. Linux: `bash setup_linux.sh`.
4. It ends with a self-test that makes one image and one clip. Wait for `SELFTEST PASSED`.
   The image and clip paths are printed, so you can open them and check the quality.

## Every time you want to lend the GPU
- Windows: double-click `start_windows.bat`. Linux: `./start_linux.sh`.
- Wait for `[online] the cloud render can now use this GPU`. Leave the window open.
- Close the window when you're done.

## If something goes wrong
- `NVIDIA driver not found`: install the driver from nvidia.com, then run setup again.
- `could not tell the recorder site`: the college network blocks it. Try a phone hotspot to confirm.
- Out of memory: another person is using the GPU (check `nvidia-smi`). Wait, then start again.
- Send Claude the last 30 lines of the window.
