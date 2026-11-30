@echo off
cd /d "%~dp0"
set HF_HOME=%~dp0hf_cache
call .venv\Scripts\activate.bat
title YT GPU clips (pull mode) - close this window to stop
python pull.py
pause
