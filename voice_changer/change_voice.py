"""Change the VOICE of phone recordings with Seed-VC. Words, slang, timing and pauses stay exactly as recorded.

Folders (next to this file):
  1_put_phone_recordings_here/   drop any .m4a/.mp3/.wav/.aac/.ogg/.opus/.amr/.3gp/.mp4 here
  2_target_voice/                put ONE clean copyright-free voice clip here (10-25 s, no music)
  3_changed_voice_output/        results appear here as <name>_newvoice.wav and .mp3

Run: double-click change_voice.bat   (or: python change_voice.py)
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
INBOX = HERE / "1_put_phone_recordings_here"
DONE_IN = INBOX / "already_done"
TARGET_DIR = HERE / "2_target_voice"
OUT = HERE / "3_changed_voice_output"
REPO = HERE.parent / "research" / "seedvc" / "repo"
PY = HERE.parent / "research" / "seedvc" / "venv" / "Scripts" / "python.exe"

AUDIO_EXT = {".m4a", ".mp3", ".wav", ".aac", ".ogg", ".opus", ".amr", ".3gp", ".mp4", ".flac", ".webm"}

# Speech settings. length-adjust 1.0 = same speed/timing as your recording.
DIFFUSION_STEPS = "50"   # owner picked version "A" (v1, 50 steps). Slow on this CPU (~35 min per 30 s); the cloud uses a GPU
CFG_RATE = "0.7"


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True)


def find_target() -> Path:
    clips = [p for p in TARGET_DIR.iterdir() if p.suffix.lower() in AUDIO_EXT]
    if len(clips) != 1:
        sys.exit(f"Put exactly ONE voice clip in {TARGET_DIR} (found {len(clips)}).")
    return clips[0]


def main():
    for d in (INBOX, DONE_IN, TARGET_DIR, OUT):
        d.mkdir(parents=True, exist_ok=True)
    target = find_target()
    jobs = sorted(p for p in INBOX.iterdir() if p.is_file() and p.suffix.lower() in AUDIO_EXT)
    if not jobs:
        print(f"No recordings in {INBOX}. Copy your phone recording there and run again.")
        return

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # Clean mono 22.05 kHz copy of the target voice, trimmed to 25 s (Seed-VC uses up to ~25 s).
        tgt = tmp / "target.wav"
        ffmpeg("-i", str(target), "-t", "25", "-ac", "1", "-ar", "22050", str(tgt))

        for i, src in enumerate(jobs, 1):
            print(f"[{i}/{len(jobs)}] {src.name} -> changing voice ...")
            # Light cleanup of phone audio: cut rumble, gentle denoise, even loudness. Words untouched.
            clean = tmp / "source.wav"
            ffmpeg("-i", str(src), "-ac", "1", "-ar", "22050",
                   "-af", "highpass=f=70,afftdn=nf=-25,loudnorm=I=-18:TP=-2", str(clean))
            run_out = tmp / "run"
            subprocess.run([str(PY), "inference.py", "--source", str(clean), "--target", str(tgt),
                            "--output", str(run_out), "--diffusion-steps", DIFFUSION_STEPS,
                            "--length-adjust", "1.0", "--inference-cfg-rate", CFG_RATE,
                            "--f0-condition", "False", "--fp16", "False"], cwd=REPO, check=True)
            result = next(run_out.glob("*.wav"))
            final_wav = OUT / f"{src.stem}_newvoice.wav"
            ffmpeg("-i", str(result), "-ar", "44100", "-af", "loudnorm=I=-16:TP=-1.5", str(final_wav))
            ffmpeg("-i", str(final_wav), "-b:a", "192k", str(final_wav.with_suffix(".mp3")))
            shutil.rmtree(run_out)
            shutil.move(str(src), DONE_IN / src.name)
            print(f"    done -> {final_wav.name} (+ .mp3)")
    print(f"\nAll done. Open: {OUT}")


if __name__ == "__main__":
    main()
