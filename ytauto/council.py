"""LLM council: other free models give Claude second opinions on topics, hooks and scripts (owner's request,
2026-11-27: "take help of other LLMs based on their ability"). Claude (the routine) stays the writer and decides;
the council only suggests. NEVER take a fact, number, date, name or quote from a council answer: facts come only
from the sources in step 2 (CLAUDE.md).

    python -m ytauto.council topics   --brief brief.txt          # 5 topic ideas each + why they'd win
    python -m ytauto.council hooks    --brief brief.txt          # hook alternatives (English gloss)
    python -m ytauto.council critique --board boards/DATE.json   # retention / structure / Telugu review
Writes logs/council/<task>-<timestamp>.md (and prints it). Members without a key are skipped.

Roles by ability (tested 2026-11-27):
  gemini   Telugu naturalness + Indian culture/topic sense (best Telugu of the free models)   GEMINI_API_KEY
  kimi     long-form story structure, retention critique (NVIDIA NIM)                         NVIDIA_API_KEY
  mistral  devil's advocate: what's boring, what's unclear, title/thumbnail clash (NIM)       NVIDIA_API_KEY
  groq     fast extra vote with an open model                                                 GROQ_API_KEY
  openrouter  a free ":free" model as a further opinion                                       OPENROUTER_API_KEY
The NIM models write poor Telugu (Nemotron mixed in Japanese/Tamil): they get English tasks only.
"""

from __future__ import annotations

import argparse
import json
import sys
import os
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

from . import settings

OUT = settings.ROOT / "logs" / "council"

# Google retires Gemini model names (gemini-2.5-flash -> 404 "no longer available", 2026-12-18): try these in order,
# skipping one that answers 404. GEMINI_MODEL overrides the first choice.
GEMINI_MODELS = [m for m in (os.getenv("GEMINI_MODEL", ""), "gemini-3.5-flash", "gemini-flash-latest",
                             "gemini-3.5-flash-lite") if m]

MEMBERS = {
    # name: (env key, base url, model, telugu_ok)
    "gemini": ("GEMINI_API_KEY", "https://generativelanguage.googleapis.com/v1beta/openai", GEMINI_MODELS[0], True),
    "kimi": ("NVIDIA_API_KEY", "https://integrate.api.nvidia.com/v1", "moonshotai/kimi-k3.1-pro", False),
    "mistral": ("NVIDIA_API_KEY", "https://integrate.api.nvidia.com/v1", "mistralai/mistral-large-4-1t-a52b", False),
    "groq": ("GROQ_API_KEY", "https://api.groq.com/openai/v1", "openai/gpt-oss-120b", False),
    "openrouter": ("OPENROUTER_API_KEY", "https://openrouter.ai/api/v1", "deepseek/deepseek-chat-v3.1:free", False),
}

CHANNEL = ("Channel: a faceless Telugu YouTube documentary channel (deep dives: Indian business rise-and-fall, temple and "
           "mythology mysteries, Indian crime/politics/wars, famous world mysteries with a human angle). Audience: Telugu "
           "speakers 18-35 on phones. Style: cinematic cold opens, curiosity gaps, a 'but...' turn every minute, cliffhanger "
           "chapter endings, biggest reveal late, no intro, one subscribe line at the end.")

TASKS = {
    "topics": ("{channel}\n\nContext from today's research:\n{brief}\n\nPropose 5 video topics most likely to get far above "
               "the channel's median views. For each: English title, the hook idea, why Telugu viewers will click, and which "
               "facts are well documented (name the Wikipedia articles). Then rank all 5. Be concrete; no generic ideas. "
               "Answer in English."),
    "hooks": ("{channel}\n\nVideo brief:\n{brief}\n\nWrite 6 different opening hooks (first 8 seconds, max 20 words each), "
              "using different techniques (cinematic cold open, the boast then the break, 'everyone knows X... but', the weird "
              "fact, a direct question to the viewer, a stakes-first number). English only. Then say which 2 are strongest and why."),
    "critique": ("{channel}\n\nHere is a draft video script as storyboard beats (Telugu narration{gloss}):\n{brief}\n\n"
                 "Critique it as a retention editor. List the exact beats where a viewer would leave and why, beats that "
                 "repeat or drag, missing cliffhangers, a reveal that comes too early, and whether the title + thumbnail "
                 "text promise matches the opening. Give specific fixes per beat number. {telugu}Answer in English."),
}


def _key(env: str) -> str:
    return (settings.env(env) or "").strip()


def ask(name: str, prompt: str, max_tokens: int = 3000) -> str:
    env, base, model, _ = MEMBERS[name]
    key = _key(env)
    if not key:
        raise LookupError(f"{env} not set")
    last = ""
    models = GEMINI_MODELS if name == "gemini" else [model]
    for attempt in range(2 * len(models)):
        model = models[0]
        try:
            r = requests.post(f"{base}/chat/completions", timeout=300,
                              headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                              json={"model": model, "max_tokens": max_tokens, "temperature": 0.7,
                                    "messages": [{"role": "user", "content": prompt}]})
            if r.status_code == 404 and len(models) > 1:        # retired model name: next one
                last = f"{model} 404"
                models = models[1:]
                continue
            if r.status_code == 429:
                time.sleep(20)
                last = "rate limited"
                continue
            r.raise_for_status()
            msg = (r.json().get("choices") or [{}])[0].get("message") or {}
            text = (msg.get("content") or "").strip()
            if text:
                return text
            last = "empty answer (reasoning used the whole budget)"
            max_tokens *= 2
        except requests.RequestException as exc:
            last = f"{type(exc).__name__}: {str(exc)[:120]}"
            if len(models) > 1:                               # 503 overloaded / timeout: next Gemini model
                models = models[1:]
    raise RuntimeError(last)


def run(task: str, brief: str, members: list[str] | None = None) -> Path:
    members = members or [m for m in MEMBERS if _key(MEMBERS[m][0])]
    prompts = {}
    for m in members:
        telugu_ok = MEMBERS[m][3]
        prompts[m] = TASKS[task].format(
            channel=CHANNEL, brief=brief[:24000],
            gloss="" if telugu_ok else "; read the narration_roman lines if Telugu script is hard",
            telugu=("Also flag Telugu lines that sound bookish, unnatural or hard to say aloud, with a better spoken "
                    "version in Telugu script. " if telugu_ok else ""))
    with ThreadPoolExecutor(len(members) or 1) as ex:
        futs = {m: ex.submit(ask, m, p) for m, p in prompts.items()}
        answers = {}
        for m, f in futs.items():
            try:
                answers[m] = f.result()
            except Exception as exc:  # noqa: BLE001 - one member down never blocks the routine
                answers[m] = f"(no answer: {exc})"
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{task}-{time.strftime('%Y%m%d-%H%M%S')}.md"
    body = [f"# Council: {task}\n", "Suggestions only. Facts must come from the listed sources, never from here.\n"]
    for m, text in answers.items():
        body.append(f"\n## {m} ({MEMBERS[m][2]})\n\n{text}\n")
    path.write_text("\n".join(body), encoding="utf-8")
    return path


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("task", choices=list(TASKS))
    ap.add_argument("--brief", type=Path, help="text file: research notes / topic brief")
    ap.add_argument("--board", type=Path, help="storyboard JSON (critique)")
    ap.add_argument("--members", help="comma list, default = every member with a key")
    a = ap.parse_args()
    if a.board:
        b = json.loads(a.board.read_text(encoding="utf-8"))
        brief = f"TITLE: {b.get('title')}\nTHUMBNAIL TEXT: {b.get('thumbnail_text')}\n\n" + "\n".join(
            f"{i}. [ch{x.get('chapter', 0)}] {x.get('narration', '')}\n   ({x.get('narration_roman', '')})"
            for i, x in enumerate(b.get("beats", [])))
    elif a.brief:
        brief = a.brief.read_text(encoding="utf-8")
    else:
        brief = sys.stdin.read()
    members = a.members.split(",") if a.members else None
    if not (members or [m for m in MEMBERS if _key(MEMBERS[m][0])]):
        print("[council] no member has a key; skipping")
        return 0
    path = run(a.task, brief, members)
    print(path.read_text(encoding="utf-8"))
    print(f"\n[council] saved {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
