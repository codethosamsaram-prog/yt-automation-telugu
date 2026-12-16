"""Last-resort voice change on GitHub's own runners (owner 2026-12-16: Kaggle queued every job, GPU and CPU, for hours).

No GPU and no queue: the same Seed-VC model and the owner's pick-C settings on CPU (~30x slower than real time), split
over PARTS parallel matrix jobs of .github/workflows/vcgh.yml. The render job hands the cleaned takes over through a
temporary private release (tag vc-<id>), each matrix job uploads out_<k>.zip to it, the render collects them and
deletes the release.

    python -m ytauto.gh_vc convert --part 0 --parts 8 --tag vc-123     # one matrix job (on the runner)
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import uuid
import zipfile
from pathlib import Path

import numpy as np

from . import kaggle_vc as kv

PARTS = int(os.getenv("VC_GH_PARTS", "16"))   # 10 min video -> ~45-50 min per job (CPU ~67x real time, tested 2026-12-16)
TIMEOUT_S = int(os.getenv("VC_GH_TIMEOUT_S", str(3 * 3600)))
SVC = Path(os.getenv("SEEDVC_DIR", "/tmp/svc"))


def _gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", check=check)


def _takes(data: bytes) -> list[tuple[str, np.ndarray]]:
    out = []
    with zipfile.ZipFile(io.BytesIO(data)) as z, tempfile.TemporaryDirectory() as tmp:
        for name in sorted(z.namelist()):
            m = re.search(r"(beat_\d+)\.\w+$", name)
            if m:
                p = Path(tmp) / Path(name).name
                p.write_bytes(z.read(name))
                out.append((m.group(1), kv._load(p)))
    return out


def _groups(takes: list, parts: int) -> list[list]:
    """Balanced by audio length, keeping beat order inside each part."""
    total = sum(len(y) for _, y in takes)
    groups, cur, acc = [], [], 0
    for t in takes:
        cur.append(t)
        acc += len(t[1])
        if acc >= total * (len(groups) + 1) / parts and len(groups) < parts - 1:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    return groups


def convert_part(data: bytes, part: int, parts: int) -> bytes:
    """Run on a matrix runner: Seed-VC on this part's takes, joined into one file like the Kaggle kernel does."""
    groups = _groups(_takes(data), parts)
    buf = io.BytesIO()
    if part >= len(groups):
        zipfile.ZipFile(buf, "w").close()
        return buf.getvalue()
    group = groups[part]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        chunks, cuts, pos = [np.zeros(kv.GAP, np.float32)], [], kv.GAP
        for name, y in group:
            cuts.append({"name": name, "start": pos, "end": pos + len(y)})
            chunks += [y, np.zeros(kv.GAP, np.float32)]
            pos += len(y) + kv.GAP
        kv._write(tmp / "joined.wav", np.concatenate(chunks))
        kv._write(tmp / "target.wav", kv._load(kv._target())[: 25 * kv.SR])
        print(f"[vc-gh] part {part}/{parts}: {len(group)} takes, {pos / kv.SR:.0f} s", flush=True)
        t0 = time.time()
        subprocess.run(
            [sys.executable, "inference.py", "--source", str(tmp / "joined.wav"), "--target", str(tmp / "target.wav"),
             "--output", str(tmp / "out"), "--diffusion-steps", str(kv.STEPS), "--length-adjust", "1.0",
             "--inference-cfg-rate", "0.7", "--f0-condition", "True", "--auto-f0-adjust", "True", "--fp16", "False"],
            cwd=SVC, check=True, env={**os.environ, "USE_TF": "0", "TRANSFORMERS_NO_TF": "1", "USE_FLAX": "0"})
        print(f"[vc-gh] part {part}: converted in {time.time() - t0:.0f} s", flush=True)
        import soundfile as sf
        y, sr = sf.read(next((tmp / "out").glob("*.wav")))
        k = sr / kv.SR
        with zipfile.ZipFile(buf, "w") as z:
            for c in cuts:
                a, b = int(c["start"] * k), min(int(c["end"] * k), len(y))
                wb = io.BytesIO()
                sf.write(wb, y[a:b], sr, format="WAV")
                z.writestr(f"{c['name']}.wav", wb.getvalue())
    return buf.getvalue()


def convert_zip(data: bytes) -> bytes:
    """Run in the render job: hand the takes to vcgh.yml, wait for its PARTS matrix jobs, collect the converted takes."""
    tag = f"vc-{time.strftime('%Y%m%d%H%M')}-{uuid.uuid4().hex[:6]}"
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp, "takes.zip")
        src.write_bytes(data)
        r = _gh("release", "create", tag, str(src), "--title", tag, "--notes", "temporary: voice-change hand-off",
                "--prerelease", check=False)
        if r.returncode != 0:
            raise SystemExit(f"[vc-gh] release failed: {r.stderr}")
        try:
            r = _gh("workflow", "run", "vcgh.yml", "-f", f"tag={tag}", "-f", f"parts={PARTS}", check=False)
            if r.returncode != 0:
                raise SystemExit(f"[vc-gh] dispatch failed: {r.stderr}")
            print(f"[vc-gh] {len(_takes(data))} takes -> {PARTS} GitHub CPU jobs ({tag})", flush=True)
            t0, run_id = time.time(), None
            while time.time() - t0 < TIMEOUT_S:
                time.sleep(60)
                if not run_id:
                    runs = json.loads(_gh("run", "list", "-w", "vcgh.yml", "-L", "10", "--json",
                                          "databaseId,displayTitle").stdout)
                    run_id = next((x["databaseId"] for x in runs if tag in x["displayTitle"]), None)
                    continue
                v = json.loads(_gh("run", "view", str(run_id), "--json", "status,conclusion").stdout)
                if v["status"] == "completed":
                    if v["conclusion"] != "success":
                        raise SystemExit(f"[vc-gh] run {run_id} ended {v['conclusion']}")
                    break
            else:
                raise SystemExit(f"[vc-gh] not done after {TIMEOUT_S // 60} min")
            print(f"[vc-gh] done in {time.time() - t0:.0f} s", flush=True)
            out = Path(tmp, "out")
            out.mkdir()
            _gh("release", "download", tag, "-p", "out_*.zip", "-D", str(out))
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w") as zout:
                for f in sorted(out.glob("out_*.zip")):
                    with zipfile.ZipFile(f) as z:
                        for n in z.namelist():
                            zout.writestr(n, z.read(n))
            want = {n for n, _ in _takes(data)}
            got = {Path(n).stem for n in zipfile.ZipFile(io.BytesIO(buf.getvalue())).namelist()}
            if want - got:
                raise SystemExit(f"[vc-gh] missing {sorted(want - got)[:5]}")
            return buf.getvalue()
        finally:
            _gh("release", "delete", tag, "-y", "--cleanup-tag", check=False)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["convert"])
    ap.add_argument("--part", type=int, required=True)
    ap.add_argument("--parts", type=int, default=PARTS)
    ap.add_argument("--tag", required=True)
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        _gh("release", "download", a.tag, "-p", "takes.zip", "-D", tmp)
        res = convert_part(Path(tmp, "takes.zip").read_bytes(), a.part, a.parts)
        out = Path(tmp, f"out_{a.part}.zip")
        out.write_bytes(res)
        _gh("release", "upload", a.tag, str(out), "--clobber")
    print(f"[vc-gh] part {a.part} uploaded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
