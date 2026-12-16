"""DeepFilterNet speech enhancement for the phone takes (owner 2026-12-16: "do all of them").

Runs BEFORE the voice change (cloud_takes.clean_zip): a cleaner input converts better, and nothing is denoised after
it (afftdn on converted audio stripped the target voice's airy top, see human_voice.process). DeepFilterNet3
(Rikorose/DeepFilterNet, MIT/Apache-2.0) removes fan, traffic and room noise while keeping the voice; it replaces
ffmpeg's afftdn there. Any failure falls back to afftdn, so a take is never lost.

    python -m ytauto.denoise in.wav out.wav
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import types
from pathlib import Path

from . import settings

_df = None
ATTEN_DB = float(os.getenv("DF_ATTEN_DB", "30"))   # cap the noise reduction: natural, never "underwater"


def _load():
    global _df
    if _df is None:
        # df.io imports a torchaudio module that newer torchaudio removed; it is only a type, so stub it
        try:
            import torchaudio.backend.common  # noqa: F401
        except Exception:  # noqa: BLE001
            import torchaudio
            mod = types.ModuleType("torchaudio.backend.common")
            mod.AudioMetaData = type("AudioMetaData", (), {})
            sys.modules.setdefault("torchaudio.backend", types.ModuleType("torchaudio.backend"))
            sys.modules["torchaudio.backend.common"] = mod
            torchaudio.backend = sys.modules["torchaudio.backend"]
        from df.enhance import enhance, init_df
        model, state, _ = init_df(log_level="ERROR")
        _df = (model, state, enhance)
    return _df


def deepfilter(src: Path, dst: Path) -> None:
    """src (any audio) -> dst wav, enhanced at DeepFilterNet's 48 kHz, mono."""
    import numpy as np
    import soundfile as sf
    import torch
    model, state, enhance = _load()
    sr = state.sr()
    with tempfile.TemporaryDirectory() as tmp:
        w48 = Path(tmp) / "in48.wav"
        subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", str(src), "-ac", "1",
                        "-ar", str(sr), str(w48)], check=True)
        x, _ = sf.read(w48, dtype="float32")
        y = enhance(model, state, torch.from_numpy(np.ascontiguousarray(x))[None], atten_lim_db=ATTEN_DB)
        sf.write(dst, y.squeeze(0).numpy(), sr)


def clean(src: Path, dst: Path) -> str:
    """Denoise src into dst; returns which denoiser ran ("deepfilternet" or "afftdn")."""
    if os.getenv("DENOISE", "deepfilternet") != "afftdn":
        try:
            deepfilter(src, dst)
            return "deepfilternet"
        except Exception as exc:  # noqa: BLE001
            print(f"[denoise] DeepFilterNet failed ({type(exc).__name__}: {exc}); using afftdn", flush=True)
    subprocess.run([settings.binary("ffmpeg"), "-loglevel", "error", "-y", "-i", str(src), "-af", "afftdn=nf=-28",
                    "-ac", "1", str(dst)], check=True)
    return "afftdn"


if __name__ == "__main__":
    print(clean(Path(sys.argv[1]), Path(sys.argv[2])))
