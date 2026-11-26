# yt automation: daily Telugu deep-dive videos at $0

Stage 1 (Claude, see `CLAUDE.md`): research → topic → Wikipedia facts → `output/storyboard.json`.
Stage 2 (Python, no LLM): `python -m ytauto.main --storyboard output/storyboard.json [--no-upload]`.

| Module | Job |
|---|---|
| `ytauto/research.py` | yt-dlp outliers/transcripts of the reference channels, Wikipedia facts (Stage 1 helpers) |
| `ytauto/writer.py` | Pydantic schema + validator for the storyboard (`--schema` prints it) |
| `ytauto/audio.py` | Telugu number/acronym normalization, edge-tts per beat (exact word timings), silence trim, broadcast master, generated dark bed + whoosh/bass-hit/riser SFX |
| `ytauto/visuals.py` | free tiers: Cloudflare FLUX → HF FLUX (+ alt framings); Pexels/Pixabay b-roll; ZeroGPU Wan 2.2 (90 s cap); Wikimedia last resort |
| `ytauto/editor.py` | 3.5–5.5 s Ken Burns/b-roll shots, dissolves, vignette, kinetic callout + chapter cards, Telugu captions (libass), ducked music + SFX, thumbnail, ffprobe checks |
| `ytauto/uploader.py` | YouTube Data API v3 upload, thumbnail, containsSyntheticMedia, 19:30 IST publishAt |
| `ytauto/main.py` | Stage 2 driver, run log, history |

Setup: copy `.env.example` to `.env`, fill the free keys, `pip install -r requirements.txt`,
`python -m ytauto.uploader login` once (on a machine with a browser). Royalty-free music dropped in
`assets/music/` is used alongside the generated `dark_tension.wav`.
