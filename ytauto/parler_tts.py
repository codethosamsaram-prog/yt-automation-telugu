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
STYLE = os.getenv("TTS_STYLE") or "kiran_young"  # owner pick 2026-12-18 (an empty repo var must not blank it)
# Owner 2026-12-18: the low-pitched styles sounded like an aged man; he wants a 22-25-year-old YouTuber's voice.
# Parler has no age knob: a moderate (not low) pitch, a lively pace and "young" in the description are what move it.
STYLES = {
    "young_storyteller": ("Prakash, a young man in his early twenties, speaks with a moderate pitch in a lively, "
                          "engaging and expressive storytelling tone at a moderate pace, like a popular YouTube "
                          "narrator. The recording is very clear audio, close-sounding, with no background noise."),
    "young_energetic": ("Prakash, a young man, speaks with a slightly high pitch in an energetic, excited and highly "
                        "expressive tone at a moderately fast pace. Very clear studio audio, close-sounding, with no "
                        "background noise."),
    "kiran_young": ("Kiran, a young speaker, speaks with a moderate pitch in a friendly, expressive and engaging "
                    "storytelling tone at a moderate pace. The recording is very clear audio, close-sounding, with no "
                    "background noise."),
    # older picks (2026-12-17), kept so TTS_STYLE can still name them
    "deep_storyteller": ("Prakash speaks in a deep, low-pitched and warm voice at a slightly slow pace, like a calm "
                         "storyteller, with expressive emotion. The recording is very clear audio, close-sounding, "
                         "with no background noise."),
}
SAMPLE_STYLES = ["kiran_young"]  # owner picked it 2026-12-18; add styles here to compare again
# Owner 2026-12-18: "don't keep audio sounding line by line, keep it continuous like famous YouTubers". Consecutive
# lines of one chapter are read in ONE Parler pass (up to PASSAGE_LINES lines / PASSAGE_CHARS characters), so the
# intonation carries across sentences, then the audio is cut back into beats at the pauses between the sentences.
PASSAGE_LINES = int(os.getenv("TTS_PASSAGE_LINES", "3"))
PASSAGE_CHARS = int(os.getenv("TTS_PASSAGE_CHARS", "210"))
GAP_S = 0.36  # silence between two lines in the video (motion/pipeline/build.py, synthetic takes)


def _gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", check=check)


def lines(board: dict) -> list[tuple[str, str]]:
    from . import audio
    return [(f"beat_{i:02d}", audio.normalize_telugu_tts(b["narration"])) for i, b in enumerate(board["beats"])]


def passages(board: dict) -> list[list[list[str]]]:
    """Consecutive lines of one chapter, read together: [[[name, text], ...], ...] (each passage <= PASSAGE_LINES lines,
    <= PASSAGE_CHARS characters; a chapter change always starts a new passage)."""
    out: list[list[list[str]]] = []
    prev = None
    for (name, text), b in zip(lines(board), board["beats"]):
        cur = out[-1] if out else None
        if (cur is None or b.get("chapter") != prev or len(cur) >= PASSAGE_LINES
                or sum(len(t) for _, t in cur) + len(text) > PASSAGE_CHARS):
            out.append([])
        out[-1].append([name, text])
        prev = b.get("chapter")
    return out


def _as_passages(todo: list) -> list[list[list[str]]]:
    """lines.json from an older render job is a flat [[name, text], ...]: one line per passage."""
    return [[x] if isinstance(x[0], str) else x for x in todo]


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


    def _split(self, y: np.ndarray, texts: list[str]) -> list[np.ndarray] | None:
        """Cut one passage back into its lines at the pauses between the sentences. The expected cut is where the
        characters say; the cut goes to the longest quiet stretch (>= 60 ms, 35 dB under the peak) within 0.9 s of
        it. None when a boundary has no clear pause or a piece looks wrong: the caller then reads line by line."""
        sr, h = self.sr, max(int(0.01 * self.sr), 1)
        n = len(y) // h
        db = 20 * np.log10(np.sqrt((y[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
        quiet = db < db.max() - 35
        total = sum(len(t) for t in texts)
        cuts, acc, last = [], 0, 0
        for t in texts[:-1]:
            acc += len(t)
            want = int(n * acc / total)
            lo, hi = max(last + 1, want - 90), min(n - 1, want + 90)
            best, i = None, lo
            while i < hi:
                if quiet[i]:
                    j = i
                    while j < n and quiet[j]:
                        j += 1
                    if j - i >= 6 and (best is None or (j - i) - abs((i + j) // 2 - want) / 10 >
                                       (best[1] - best[0]) - abs(sum(best) // 2 - want) / 10):
                        best = (i, j)
                    i = j
                else:
                    i += 1
            if best is None:
                return None
            last = (best[0] + best[1]) // 2
            cuts.append(last * h)
        pieces = [y[a:b] for a, b in zip([0] + cuts, cuts + [len(y)])]
        for piece, t in zip(pieces, texts):
            if not 0.035 <= len(piece) / sr / max(len(t), 1) <= 0.15:
                return None
        return [self.trim(piece, sr) for piece in pieces]

    def say_passage(self, texts: list[str], seed: int) -> list[np.ndarray]:
        """One Parler pass over consecutive lines (continuous delivery), cut back into one array per line."""
        if len(texts) == 1:
            return [self.say(texts[0], seed)]
        joined = " ".join(texts)
        for k in range(2):
            y = self._once(joined, seed + 1000 * k)
            if self.ok(y, self.sr, joined):
                got = self._split(y, texts)
                if got:
                    return got
        print(f"[tts] passage not split cleanly, reading its {len(texts)} lines one by one: {texts[0][:30]}", flush=True)
        return [self.say(t, seed + 17 * i) for i, t in enumerate(texts)]


def _groups(todo: list, parts: int) -> list[list]:
    todo = _as_passages(todo)
    size = [sum(len(t) for _, t in ps) for ps in todo]
    total = sum(size)
    groups, cur, acc = [], [], 0
    for ps, n in zip(todo, size):
        cur.append(ps)
        acc += n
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
            for ps in groups[part]:
                t0 = time.time()
                ys = sp.say_passage([t for _, t in ps], seed=int(ps[0][0].split("_")[1]) + 7)
                for (name, _), y in zip(ps, ys):
                    wav = io.BytesIO()
                    sf.write(wav, y, sp.sr, format="WAV")
                    z.writestr(f"{name}.wav", wav.getvalue())
                print(f"[tts] {ps[0][0]}..{ps[-1][0]}: " + ", ".join(f"{len(y) / sp.sr:.1f}" for y in ys)
                      + f" s ({time.time() - t0:.0f} s)", flush=True)
    return buf.getvalue()


def synthesize_zip(board: dict) -> bytes:
    """Run in the render job: hand the lines to ttsgh.yml, wait for its matrix, collect beat_NN.wav."""
    todo = passages(board)
    names = [n for ps in todo for n, _ in ps]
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
            print(f"[tts] {len(names)} lines in {len(todo)} passages -> Indic Parler-TTS on {PARTS} GitHub CPU jobs ({tag})", flush=True)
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
            missing = [n for n in names if n not in got]
            if missing:
                raise SystemExit(f"[tts] missing {missing[:5]}")
            return buf.getvalue()
        finally:
            _gh("release", "delete", tag, "-y", "--cleanup-tag", check=False)


def sample(board_path: Path, out: Path, n: int = 8) -> None:
    """The board's first ~n lines in every SAMPLE_STYLES voice, read as passages exactly like a render and joined with
    the video's own gap between lines (GAP_S) -> out/sample_<style>.mp3."""
    import soundfile as sf
    out.mkdir(parents=True, exist_ok=True)
    todo, got = [], 0
    for ps in passages(json.loads(board_path.read_text(encoding="utf-8"))):
        if got >= n:
            break
        todo.append(ps)
        got += len(ps)
    for style in SAMPLE_STYLES:
        sp = Speaker(style)
        ys = []
        for ps in todo:
            t0 = time.time()
            for y in sp.say_passage([t for _, t in ps], seed=int(ps[0][0].split("_")[1]) + 7):
                # true silence: room_tone here was boosted ~14 dB by loudnorm into the 'dizz' the owner heard
                # between lines (2026-12-18); in a video the music bed fills the gap instead
                ys += [y, np.zeros(int(GAP_S * sp.sr), np.float32)]
            print(f"[tts] {style} {ps[0][0]}..{ps[-1][0]} ({time.time() - t0:.0f} s)", flush=True)
        wav = out / f"sample_{style}.wav"
        sf.write(str(wav), np.concatenate(ys), sp.sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5:linear=true",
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
