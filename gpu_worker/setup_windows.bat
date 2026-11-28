@echo off
REM One-time setup on the college GPU PC (Windows). Needs: NVIDIA driver, Python 3.10-3.12 on PATH.
cd /d "%~dp0"
nvidia-smi || (echo NVIDIA driver not found. & pause & exit /b 1)
python -m venv .venv || (echo Python not found. Install Python 3.12 from python.org, tick "Add to PATH". & pause & exit /b 1)
call .venv\Scripts\activate.bat
python -m pip install -U pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
pip install -r requirements.txt
REM keep the ~60 GB of models on the drive this folder is on
if not defined HF_HOME setx HF_HOME "%~dp0hf_cache" >nul
set HF_HOME=%~dp0hf_cache
python run.py selftest
echo.
echo Setup finished. From now on just double-click start_windows.bat
pause
