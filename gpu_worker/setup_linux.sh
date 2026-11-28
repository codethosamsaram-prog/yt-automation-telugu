#!/usr/bin/env bash
# One-time setup on the college GPU PC (Linux). Needs: NVIDIA driver, python3 (3.10-3.12) with venv.
set -e
cd "$(dirname "$0")"
nvidia-smi
python3 -m venv .venv
. .venv/bin/activate
pip install -U pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
pip install -r requirements.txt
export HF_HOME="$PWD/hf_cache"
python run.py selftest
echo "Setup finished. From now on run ./start_linux.sh"
