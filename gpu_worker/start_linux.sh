#!/usr/bin/env bash
cd "$(dirname "$0")"
export HF_HOME="$PWD/hf_cache"
. .venv/bin/activate
exec python run.py
