"""Fully synthetic Telugu narrator (owner 2026-12-17: "generate complete voice synthetic, don't use my anything").

AI4Bharat Indic Parler-TTS (Apache-2.0) reads every `narration` line itself: no phone takes, no voice change. The model
was trained on many consenting Telugu speakers; the storytelling delivery (low pitch, slow pace, expressive) is asked
for in words through the description. It never copies a real person's voice (no clone of any creator or celebrity).

Runs on GitHub's CPU runners (~70 s per line), split over PARTS parallel matrix jobs of .github/workflows/ttsgh.yml,
with the same release hand-off as ytauto/gh_vc.py. Each line is checked (length per character, silence) and re-made
with another seed when Parler garbles it.

    python -m ytauto.parler_tts speak --part 0 --parts 16 --tag tts-123      # one matrix job (on the runner)
    python -m ytauto.parler_tts sample --board boards/queue/kailasa.json --out voice   # A/B of the voice styles
"""

from __future__ import annotations

import argparse
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import uuid
import zipfile
from pathlib import Path

import numpy as np

MODEL = "ai4bharat/indic-parler-tts"
PARTS = int(os.getenv("TTS_GH_PARTS", "16"))
TIMEOUT_S = int(os.getenv("TTS_GH_TIMEOUT_S", str(3 * 3600)))
STYLE = os.getenv("TTS_STYLE", "deep_storyteller")
STYLES = {
    "deep_storyteller": ("Prakash speaks in a deep, low-pitched and warm voice at a slightly slow pace, like a calm "
                         "storyteller, with expressive emotion. The recording is very clear audio, close-sounding, "
                         "with no background noise."),
    "dramatic_narrator": ("Prakash speaks with a low pitch in a dramatic, highly expressive storytelling tone, slowing "
                          "down before reveals, at a moderate pace. Very clear studio audio, close-sounding, with no "
                          "background noise."),
    "kiran_storyteller": ("Kiran speaks in a low-pitched, rich and expressive storytelling voice at a slightly slow "
                          "pace. The recording is very clear audio, close-sounding, with no background noise."),
}


def _gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", check=check)


def lines(board: dict) -> list[tuple[str, str]]:
    from . import audio
    return [(f"beat_{i:02d}", audio.normalize_telugu_tts(b["narration"])) for i, b in enumerate(board["beats"])]


class Speaker:
    def __init__(self, style: str = STYLE):
        import torch
        from parler_tts import ParlerTTSForConditionalGeneration
        from transformers import AutoTokenizer
        torch.set_num_threads(os.cpu_count() or 2)
        self.torch = torch
        self.model = ParlerTTSForConditionalGeneration.from_pretrained(MODEL).eval()
        self.tok = AutoTokenizer.from_pretrained(MODEL)
        dtok = AutoTokenizer.from_pretrained(self.model.config.text_encoder._name_or_path)
        self.desc = dtok(STYLES[style], return_tensors="pt")
        self.sr = self.model.config.sampling_rate

    def _once(self, text: str, seed: int) -> np.ndarray:
        p = self.tok(text, return_tensors="pt")
        self.torch.manual_seed(seed)
        with self.torch.inference_mode():
            g = self.model.generate(input_ids=self.desc.input_ids, attention_mask=self.desc.attention_mask,
                                    prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
        return g.cpu().numpy().squeeze().astype(np.float32)

    @staticmethod
    def ok(y: np.ndarray, sr: int, text: str) -> bool:
        """Parler sometimes cuts a line short, drags it, or trails off into silence/noise."""
        spc = len(y) / sr / max(len(text), 1)
        if not 0.045 <= spc <= 0.13:
            return False
        h = int(0.05 * sr)
        fr = y[: len(y) // h * h].reshape(-1, h)
        db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
        return float((db < db.max() - 40).mean()) < 0.35        # mostly silence = broken

    @staticmethod
    def trim(y: np.ndarray, sr: int, below: float = 30.0, keep_s: float = 0.12) -> np.ndarray:
        """Cut Parler's lead-in/tail noise (owner 2026-12-18 heard a 'dizz' after every line: ~0.45 s of bright
        -48 dB hiss that Parler generates after the words end). Keeps from 40 ms before the first to keep_s after the
        last 10 ms frame within `below` dB of the line's peak, with short fades so the cut never clicks."""
        h = max(int(0.01 * sr), 1)
        n = len(y) // h
        if n < 3:
            return y
        db = 20 * np.log10(np.sqrt((y[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
        loud = np.flatnonzero(db > db.max() - below)
        a = max(int(loud[0] * h - 0.04 * sr), 0)
        b = min(int((loud[-1] + 1) * h + keep_s * sr), len(y))
        out = y[a:b].astype(np.float32).copy()
        fi, fo = min(int(0.015 * sr), len(out) // 4), min(int(0.06 * sr), len(out) // 4)
        out[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)
        out[len(out) - fo:] *= np.linspace(1, 0, fo, dtype=np.float32)
        return out

    def say(self, text: str, seed: int) -> np.ndarray:
        best = None
        for k in range(3):
            y = self._once(text, seed + 1000 * k)
            if self.ok(y, self.sr, text):
                return self.trim(y, self.sr)
            best = y if best is None else best
        print(f"[tts] kept a doubtful take for: {text[:40]}", flush=True)
        return self.trim(best, self.sr)


def _groups(todo: list, parts: int) -> list[list]:
    total = sum(len(t) for _, t in todo)
    groups, cur, acc = [], [], 0
    for x in todo:
        cur.append(x)
        acc += len(x[1])
        if acc >= total * (len(groups) + 1) / parts and len(groups) < parts - 1:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    return groups


def speak_part(todo: list, part: int, parts: int) -> bytes:
    import soundfile as sf
    groups = _groups(todo, parts)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        if part < len(groups):
            sp = Speaker()
            for name, text in groups[part]:
                t0 = time.time()
                y = sp.say(text, seed=int(name.split("_")[1]) + 7)
                wav = io.BytesIO()
                sf.write(wav, y, sp.sr, format="WAV")
                z.writestr(f"{name}.wav", wav.getvalue())
                print(f"[tts] {name}: {len(y) / sp.sr:.1f} s ({time.time() - t0:.0f} s)", flush=True)
    return buf.getvalue()


def synthesize_zip(board: dict) -> bytes:
    """Run in the render job: hand the lines to ttsgh.yml, wait for its matrix, collect beat_NN.wav."""
    todo = lines(board)
    tag = f"tts-{time.strftime('%Y%m%d%H%M')}-{uuid.uuid4().hex[:6]}"
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp, "lines.json")
        src.write_text(json.dumps(todo, ensure_ascii=False), encoding="utf-8")
        r = _gh("release", "create", tag, str(src), "--title", tag, "--notes", "temporary: TTS hand-off",
                "--prerelease", check=False)
        if r.returncode != 0:
            raise SystemExit(f"[tts] release failed: {r.stderr}")
        try:
            r = _gh("workflow", "run", "ttsgh.yml", "-f", f"tag={tag}", "-f", f"parts={PARTS}", check=False)
            if r.returncode != 0:
                raise SystemExit(f"[tts] dispatch failed: {r.stderr}")
            print(f"[tts] {len(todo)} lines -> Indic Parler-TTS on {PARTS} GitHub CPU jobs ({tag})", flush=True)
            t0, run_id = time.time(), None
            while time.time() - t0 < TIMEOUT_S:
                time.sleep(60)
                if not run_id:
                    runs = json.loads(_gh("run", "list", "-w", "ttsgh.yml", "-L", "10", "--json",
                                          "databaseId,displayTitle").stdout)
                    run_id = next((x["databaseId"] for x in runs if tag in x["displayTitle"]), None)
                    continue
                v = json.loads(_gh("run", "view", str(run_id), "--json", "status,conclusion").stdout)
                if v["status"] == "completed":
                    if v["conclusion"] != "success":
                        raise SystemExit(f"[tts] run {run_id} ended {v['conclusion']}")
                    break
            else:
                raise SystemExit(f"[tts] not done after {TIMEOUT_S // 60} min")
            print(f"[tts] done in {time.time() - t0:.0f} s", flush=True)
            out = Path(tmp, "out")
            out.mkdir()
            _gh("release", "download", tag, "-p", "out_*.zip", "-D", str(out))
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w") as zout:
                for f in sorted(out.glob("out_*.zip")):
                    with zipfile.ZipFile(f) as z:
                        for n in z.namelist():
                            zout.writestr(n, z.read(n))
            got = {Path(n).stem for n in zipfile.ZipFile(io.BytesIO(buf.getvalue())).namelist()}
            missing = [n for n, _ in todo if n not in got]
            if missing:
                raise SystemExit(f"[tts] missing {missing[:5]}")
            return buf.getvalue()
        finally:
            _gh("release", "delete", tag, "-y", "--cleanup-tag", check=False)


def sample(board_path: Path, out: Path, n: int = 8) -> None:
    """The same n storytelling lines in every style -> out/sample_<style>.mp3 (natural 0.45 s pauses)."""
    import soundfile as sf
    from .seedvc_batch import room_tone
    out.mkdir(parents=True, exist_ok=True)
    todo = [x for x in lines(json.loads(board_path.read_text(encoding="utf-8"))) if 6 <= len(x[1].split()) <= 16][:n]
    for style in STYLES:
        sp = Speaker(style)
        ys = []
        for name, text in todo:
            t0 = time.time()
            ys += [sp.say(text, seed=int(name.split("_")[1]) + 7), room_tone(int(0.45 * sp.sr), sp.sr, seed=len(ys))]
            print(f"[tts] {style} {name} ({time.time() - t0:.0f} s)", flush=True)
        wav = out / f"sample_{style}.wav"
        sf.write(str(wav), np.concatenate(ys), sp.sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5",
                        "-c:a", "libmp3lame", "-q:a", "3", str(out / f"sample_{style}.mp3")], check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("speak")
    s.add_argument("--part", type=int, required=True)
    s.add_argument("--parts", type=int, default=PARTS)
    s.add_argument("--tag", required=True)
    m = sub.add_parser("sample")
    m.add_argument("--board", type=Path, required=True)
    m.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if a.cmd == "sample":
        sample(a.board, a.out)
        return 0
    with tempfile.TemporaryDirectory() as tmp:
        _gh("release", "download", a.tag, "-p", "lines.json", "-D", tmp)
        todo = [tuple(x) for x in json.loads(Path(tmp, "lines.json").read_text(encoding="utf-8"))]
        out = Path(tmp, f"out_{a.part}.zip")
        out.write_bytes(speak_part(todo, a.part, a.parts))
        _gh("release", "upload", a.tag, str(out), "--clobber")
    print(f"[tts] part {a.part} uploaded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
