@echo off
cd /d "%~dp0"
set HF_HOME=%~dp0hf_cache
call .venv\Scripts\activate.bat
title YT GPU worker - close this window to take the GPU offline
python run.py
pause
