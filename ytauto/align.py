"""Word times for a narration take by forced alignment (2026-12-20).

Before: human_voice.word_times() split the speech time in proportion to each word's length. The cue-word cuts
(B-Script), the roman-caption word highlight and the punch-ins all hang on those times, so a guessed word start
could be off by a few hundred ms. Now: CTC forced alignment with Meta's MMS multilingual aligner (Pratap et al.
2023, "Scaling Speech Technology to 1,000+ Languages", JMLR; the 300M forced-alignment checkpoint
MahmoudAshraf/mms-300m-1130-forced-aligner, which covers Telugu) on the uroman romanisation of the line
(Hermjakob et al. 2018, ACL demos). The Viterbi pass is our own (numpy), so a torchaudio release that drops
forced_align can't break it. Any failure -> None, and the caller keeps the old proportional split.

    python -m ytauto.align take.wav "తెలుగు వాక్యం ఇక్కడ"
"""
from __future__ import annotations

import os
import re
import sys
from functools import lru_cache
from pathlib import Path

MODEL = os.getenv("ALIGN_MODEL", "MahmoudAshraf/mms-300m-1130-forced-aligner")
SR = 16000
SHIFT = float(os.getenv("ALIGN_SHIFT", "0.08"))


@lru_cache(maxsize=1)
def _model():
    import torch
    from transformers import AutoModelForCTC, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCTC.from_pretrained(MODEL, dtype=torch.float32).eval()
    return model, tok


@lru_cache(maxsize=1)
def _uroman():
    import uroman
    return uroman.Uroman()


def romanize(word: str) -> str:
    """Telugu (or any script) -> lowercase latin letters, as the aligner's vocabulary expects."""
    out = _uroman().romanize_string(word)
    return re.sub(r"[^a-z']", "", out.lower())


def _viterbi(logp, targets: list[int], blank: int):
    """CTC forced alignment: frame index of every target label's first and last frame. logp: (T, V) log-probs."""
    import numpy as np
    T, L = logp.shape[0], len(targets)
    S = 2 * L + 1                                  # blank, t1, blank, t2, ..., blank
    lab = np.full(S, blank)
    lab[1::2] = targets
    NEG = -1e30
    dp = np.full((T, S), NEG)
    bp = np.zeros((T, S), dtype=np.int8)           # 0 = stay, 1 = from s-1, 2 = from s-2
    dp[0, 0] = logp[0, blank]
    if S > 1:
        dp[0, 1] = logp[0, lab[1]]
    skip = np.zeros(S, dtype=bool)
    skip[3::2] = np.array(targets[1:]) != np.array(targets[:-1]) if L > 1 else []
    for t in range(1, T):
        stay = dp[t - 1]
        one = np.concatenate([[NEG], dp[t - 1, :-1]])
        two = np.where(skip, np.concatenate([[NEG, NEG], dp[t - 1, :-2]]), NEG)
        best = np.maximum(stay, np.maximum(one, two))
        bp[t] = np.where(best == stay, 0, np.where(best == one, 1, 2))
        dp[t] = best + logp[t, lab]
    s = S - 1 if S == 1 or dp[T - 1, S - 1] >= dp[T - 1, S - 2] else S - 2
    if dp[T - 1, s] <= NEG / 2:
        raise ValueError("audio too short for the text")
    path = np.zeros(T, dtype=int)
    for t in range(T - 1, -1, -1):
        path[t] = s
        s -= int(bp[t, s])   # int8 back-pointers: keep the state index a Python int
    first, last = [-1] * L, [-1] * L
    for t, st in enumerate(path):
        if st % 2:
            k = st // 2
            if first[k] < 0:
                first[k] = t
            last[k] = t
    return first, last


def align(wav: Path, tokens: list[str]) -> list[tuple[float, float]] | None:
    """(start, end) seconds per token, or None when the aligner isn't available or the result looks wrong."""
    # on since align-check 50636436972 (2026-12-20): 101 ms mean word-start error vs edge-tts's exact boundaries
    if os.getenv("ALIGN", "on") == "off" or not tokens:
        return None
    try:
        import numpy as np
        import soundfile as sf
        import torch
        audio, sr = sf.read(str(wav), dtype="float32", always_2d=True)
        audio = audio.mean(axis=1)
        if sr != SR:
            idx = np.arange(0, len(audio), sr / SR)
            audio = np.interp(idx, np.arange(len(audio)), audio).astype(np.float32)
        model, tok = _model()
        vocab = tok.get_vocab()
        blank = vocab.get("<blank>", tok.pad_token_id if tok.pad_token_id is not None else 0)
        chars, owner = [], []
        for w, token in enumerate(tokens):
            for ch in romanize(token):
                if ch in vocab:
                    chars.append(vocab[ch])
                    owner.append(w)
        if len(chars) < 2:
            return None
        with torch.inference_mode():
            x = torch.from_numpy((audio - audio.mean()) / (audio.std() + 1e-7))[None]
            logits = model(x).logits[0]
            logp = torch.log_softmax(logits, dim=-1).numpy()
        if logp.shape[0] < len(chars) * 2 + 1:
            return None
        first, last = _viterbi(logp, chars, blank)
        sec = len(audio) / SR / logp.shape[0]
        spans: list[tuple[float, float] | None] = [None] * len(tokens)
        for k, w in enumerate(owner):
            a, b = first[k] * sec, (last[k] + 1) * sec
            cur = spans[w]
            spans[w] = (a, b) if cur is None else (min(cur[0], a), max(cur[1], b))
        # tokens with no romanisable letters (a lone '...' or digit): squeeze between their neighbours
        for w in range(len(tokens)):
            if spans[w] is None:
                prev = next((spans[j][1] for j in range(w - 1, -1, -1) if spans[j]), 0.0)
                nxt = next((spans[j][0] for j in range(w + 1, len(tokens)) if spans[j]), prev)
                spans[w] = (prev, max(prev, nxt))
        # CTC emissions trail the sound: align-check measured every start ~0.06-0.15 s late (edge-tts truth)
        out = [(round(max(0.0, a - SHIFT), 3), round(max(0.0, b - SHIFT), 3)) for a, b in spans]
        if out[-1][1] > len(audio) / SR + 0.2 or any(b[0] < a[0] - 0.05 for a, b in zip(out, out[1:])):
            return None                    # past the end or going backwards: don't trust it
        return out
    except Exception as exc:  # noqa: BLE001 - alignment is an upgrade, never a failure point
        print(f"[align] skipped: {type(exc).__name__} {str(exc)[:120]}", flush=True)
        return None


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    toks = sys.argv[2].split()
    for t, se in zip(toks, align(Path(sys.argv[1]), toks) or []):
        print(f"{se[0]:6.2f} {se[1]:6.2f}  {t}")
