@echo off
rem Weekly college GPU session: makes video clips for the week's queued videos, stops by itself before 08:30,
rem deletes its temporary files and the key, and closes this window.
cd /d "%~dp0"
set HF_HOME=%~dp0hf_cache
if not defined WAN_MODEL set WAN_MODEL=E:\models\Wan2.2-TI2V-5B
if not defined WAN_STEPS set WAN_STEPS=24
if not defined STOP_AT set STOP_AT=08:30
if not exist worker.env (
  echo Paste the GPU key from the pen drive and press Enter:
  set /p GPU_KEY=
  call echo GPU_SECRET=%%GPU_KEY%%> worker.env
  echo RECORDER_URL=https://yt-recorder.vercel.app>> worker.env
)
call .venv\Scripts\activate.bat
title YT GPU clips - stops by itself before %STOP_AT%
python pull.py
exit
