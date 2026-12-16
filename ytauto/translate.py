"""Telugu -> English / Hindi with AI4Bharat IndicTrans2 (MIT; owner 2026-12-16: "do all of them").

Used for the English + Hindi subtitle tracks and the Hindi title/description that ytauto.captions adds to every upload
(more viewers find and follow the video). CPU, distilled models (~200-320M), a few minutes per video.

The models are gated on Hugging Face ("agree" once, approved at once) for the account of HF_TOKEN:
  ai4bharat/indictrans2-indic-en-dist-200M     (te -> en)
  ai4bharat/indictrans2-indic-indic-dist-320M  (te -> hi)
Without access every call returns None and the upload simply goes without those tracks.

    python -m ytauto.translate en "తెలుగు వాక్యం"
"""

from __future__ import annotations

import os
import sys

MODELS = {"en": ("ai4bharat/indictrans2-indic-en-dist-200M", "eng_Latn"),
          "hi": ("ai4bharat/indictrans2-indic-indic-dist-320M", "hin_Deva")}
SRC = "tel_Telu"
_loaded: dict[str, tuple] = {}
_failed: set[str] = set()


def _load(lang: str):
    if lang not in _loaded:
        import torch
        from IndicTransToolkit.processor import IndicProcessor
        from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
        torch.set_num_threads(os.cpu_count() or 2)
        mid, _ = MODELS[lang]
        tok = AutoTokenizer.from_pretrained(mid, trust_remote_code=True)
        model = AutoModelForSeq2SeqLM.from_pretrained(mid, trust_remote_code=True).eval()
        _loaded[lang] = (tok, model, IndicProcessor(inference=True))
    return _loaded[lang]


def batch(lines: list[str], lang: str, beams: int = 4, size: int = 8) -> list[str] | None:
    """Translate Telugu lines to lang ("en"/"hi"); None when the model can't be used (no access, no package)."""
    if lang in _failed or not lines:
        return None if lang in _failed else []
    try:
        import torch
        tok, model, ip = _load(lang)
        tgt = MODELS[lang][1]
        out: list[str] = []
        for i in range(0, len(lines), size):
            chunk = ip.preprocess_batch(lines[i:i + size], src_lang=SRC, tgt_lang=tgt)
            enc = tok(chunk, truncation=True, padding="longest", return_tensors="pt", max_length=256)
            with torch.inference_mode():
                gen = model.generate(**enc, max_length=256, num_beams=beams, use_cache=False)  # IndicTrans2 remote code breaks with the new KV cache
            out += ip.postprocess_batch(tok.batch_decode(gen, skip_special_tokens=True,
                                                         clean_up_tokenization_spaces=True), lang=tgt)
        return out
    except Exception as exc:  # noqa: BLE001
        _failed.add(lang)
        import traceback; traceback.print_exc()
        print(f"[translate] {lang} unavailable: {type(exc).__name__}: {str(exc)[:200]}", flush=True)
        return None


if __name__ == "__main__":
    print(batch(sys.argv[2:], sys.argv[1]))
