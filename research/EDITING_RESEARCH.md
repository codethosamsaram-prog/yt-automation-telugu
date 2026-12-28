# Editing research (owner 2026-12-18: "editing should be peak... search all research papers")

What the research says, what we changed because of it, and what is only practitioner advice. Every change below is
deterministic code (no per-video manual work). Strength: **study** = peer-reviewed / large dataset; **advice** =
creator/vendor guides (no controlled evidence; used only where it agrees with the studies).

## Applied (2026-12-18)

| Finding | Source | Strength | What the pipeline does now |
|---|---|---|---|
| Pace follows the story: motion falls through the setup and rises at the climax; the image darkens across the development and brightens across the climax | Cutting 2016, "The evolution of pace in popular movies", Cognitive Research 1:30 (180 films, 1930-2015); Cutting 2016, "Narrative theory and the dynamics of popular movies", Psychon Bull Rev | study | `motion_engine._arc`: every scene gets `energy` (camera move 0.8-1.4) and `tone` (brightness 0.92-1.06) by its position in the narration, peaking on the last reveal at 60-92 %. Remotion: `components/arc.ts`, `ParallaxPhoto`, `SceneView` |
| Neighbouring shots are correlated in length (1/f), like human attention; not random, not uniform | Cutting, DeLong & Nothelfer 2010, Psychological Science (150 films) | study | the arc is a smooth curve, so neighbouring scenes move alike; cuts already land on the narration's pauses (`build._story`) |
| Tense music alone creates suspense and the highest arousal (skin conductance) | Bente et al. 2022, Humanities & Social Sciences Communications 9:1461 | study | music drops to 20 % over the 0.7 s before each reveal (no riser: owner removed all whooshes 2026-12-28), back with the hit: `Documentary.tsx revealDip` |
| A pause placed before key information raised recall; ~450 ms pauses helped comprehension; overall speech rate barely mattered | arXiv 2404.19119 (2024); ARELE 27 (2016); child cued-recall r = .34 for pause duration vs -.02 for speech rate (PMC12704921) | study (mixed) | 0.45 s of silence before every reveal line (`build.py`, the line before the reveal holds longer) |
| Signaling (on-screen cues for the key information) improves retention, g ≈ 0.53 (103 studies) | Schneider, Beege, Nebel & Rey 2018, Educational Research Review 23; Alpizar et al. 2020 (d = .38, stronger when paired with visuals) | study | keyword `label`s kept: `enhance` never replaces a labelled/quoted shot; writer asks for a label on 1 beat in 3 |
| Proof on screen keeps viewers (the "here's the evidence" beat) and graphics every 5-9 beats | critic T5/T8 measurements on our renders | own data | `enhance.evidence_scenes`: every run over 9 beats without a graphic gets a document scene with the claims table's verbatim strong-source quote |
| Curiosity (an information gap) activates reward circuitry and improves memory, most for surprising answers; it peaks at moderate confidence | Kang et al. 2009, "The Wick in the Candle of Learning", Psychological Science | study | already in the script rules: a question label ("...?") before each reveal, chapters open on a mini-question; the thumbnail asks, beats 0-3 repeat the question |

## Applied later the same night (found by test renders + the Gemini frame critic)

| Problem seen on screen | Fix |
|---|---|
| Climax shots no shorter than the setup (Cutting 2016: pace rises at the climax) | punch-ins: at energy >= 1.15 a still of 2.8 s+ is cut at a word into a 15 % tighter crop (`build._punch_ins`) |
| The same Commons photo twice in a row (two picks, or one photo under two searches) | used-set also holds source URL + 64-bit dHash (<= 4 bits = same picture); a used pick takes the next photo |
| Generic temple photos on lines about hills, kings, forts; 16 photos of one conference stage; a Nepal temple in a Ramappa video | real-photo top-up only where the title shares a word with the line or the AI shot shows the place; outside series capped at 3 |
| State-level map = one pin on an empty dark frame | Natural Earth 10m states (pinned state tinted), rivers, India's own outline, state names (`motion/src/geo/india.json`) |
| Thumbnail payoff line covering the setup line, block over the subject | lines stacked by measured ink (libass anchors by the Telugu line box), block at the bottom edge |
| A full video rendered with 10 AI images in 142 scenes (free quota spent by failed runs), all labels gone | media cache saved after every run; QA floor of 50 % planned AI stills, else held until 06:30 IST |

## New techniques (2026-12-19 night, owner: "find new techniques and improve old ones")

| Technique | Basis | Where |
|---|---|---|
| Real photos colour-matched to the AI stills (60 % Reinhard transfer in Lab) so the film has one look | Reinhard, Ashikhmin, Gooch & Shirley 2001, "Color Transfer between Images", IEEE CG&A | `build._graded` |
| Ambience beds under the picture (wind, water, rain, fire, night, temple), chosen from the shot descriptions, smoothed | audio-visual congruence raises presence/immersion (e.g. Larsson et al., presence research) | `sfx_bank.AMBIENCE`, `motion_engine._ambience`, `Documentary.tsx` |
| Music per act: setup bed -> mystery piano -> dark tension -> home, crossfaded under chapter cards | Bente et al. 2022 (tense music = suspense arousal); Cutting 2016 acts | `motion_engine._music_acts` |
| Opening shot shows the thumbnail's payoff words | the opening must pay off the click (YouTube creator guidance on the first seconds) | `motion_engine._thumb_echo` |
| Chapter cards preview the chapter (blurred first picture), number above the title | plain black cards were dead air | `Overlays.ChapterCard`, `build.py` |
| Shorts: word-by-word captions (spoken word yellow) + 1.4x picture | Shorts are mostly watched muted; standard Shorts look | `shorts._captions`, `shorts.cut` |
| Thumbnail: setup line on a black strip (2/3 the payoff height), Gemini finds the mystery detail, red circle + zoom lens + spotlight, text on the other half | owner 2026-12-19 "visible to all, suspicious"; red circle/arrow is the top Telugu channels' most-used device (research/thumbs) | `editor.thumbnail`, `_auto_pointer` |

## Round 3 (2026-12-20, owner: "use more repos, research papers, internet and social media to improve editing")

| Technique | Basis | Strength | Where |
|---|---|---|---|
| Shots cut ON the word they show: a shot's `cue` word starts the shot 0.2 s before it is spoken | B-Script (Huber, Shin, Russell, Wang & Mysore, CHI 2019, arXiv 1902.11216): 115 expert editors; the illustrated word is spoken within 1 s of the b-roll start in 73 % of insertions, a stronger predictor than pauses or sentence ends | study | `build._cue_frame`, writer `cue` field + warning, CLAUDE.md |
| Pans already moving on the cut (fast start, soft settle) instead of starting from a standstill | Smith & Henderson 2008, "Edit Blindness", JEMR 2(2) (a quarter of same-scene cuts unnoticed, a third when the cut meets a motion onset); Smith & Martin-Portugues Santacreu 2017, Media Psychology 20 (removing motion AFTER the cut made cuts detected faster) | study | `theme.panOut`, `ParallaxPhoto` |
| J-cut ambience: each bed starts 0.4 s before its picture | Smith 2017: edit blindness largely disappeared without audio (continuous sound carries cuts); J/L-cuts are the standard documentary device (PremiumBeat documentary guide) | study + advice | `Documentary.tsx` ambience sequences |
| Music swells (up to +2.5 dB) in the pauses of high-energy scenes; the level under the voice is unchanged | AIR Media-Tech long-form analysis (100 channels, method unpublished): calm sections -20..-25 dB under voice, builds -8..-12 dB; agrees with Cutting 2016 (intensity rises at the climax) | advice + study | `Documentary.tsx duck()` via scene `energy` |
| Render must never die on one photo: a picked photo that vanished/shrank takes the next one | own incident: Roopkund render 50523060510 died on 'Himalaya trekking trail' pick 1 | own data | `build._photo_file` |

| Hard cuts between beats; whips only in high-energy scenes (hook/climax, 4+ scenes apart), fades only into chapter cards and the closing 2 scenes. Was: whip on 2 of 3 beat changes + fade on the rest (~100 animated transitions a video) | Cutting, DeLong & Brunick 2011 (Psychology of Aesthetics, Creativity, and the Arts 5(2)): modern films are nearly all cuts, dissolves/fades kept for time jumps; Smith & Henderson 2008 (cuts on continuing sound go unnoticed); over-editing warnings (AIR, Descript editor interviews) | study + advice | `motion_engine._cuts` (MOTION_TRANSITIONS=classic restores) |
| Push-ins zoom toward the subject instead of the frame centre: U2-Net-p salient-object mask (rembg, ~0.25 s a still), point = mask centre across, 40 % down from its top; clamped 0.3-0.7 so no edge shows | Niklaus, Mai, Yang & Liu 2019 "3D Ken Burns Effect from a Single Image" (ACM TOG 38(6)): aim the camera at the salient region; Qin et al. 2020 U^2-Net. Spectral-residual saliency (Hou & Zhang 2007) tested and REJECTED: locked onto pillar texture, not people | study | `motion/pipeline/saliency.py`, `ParallaxPhoto` transformOrigin |
| 6+ real/related video shots in every video at render time (real-photo shots become footage where a clip exists); stock montages cut to their longest single shot | owner 2026-12-20; PySceneDetect ContentDetector (open source) | owner rule + tool | `enhance.footage_shots`, `footage._one_shot` |

| Measured word times for the AI voice: MMS-300M forced aligner (Pratap et al. 2023, JMLR) on the uroman romanisation, our own CTC Viterbi; drives cue cuts, roman-caption word highlight, punch-ins | align-check vs edge-tts's exact word boundaries: 101 ms mean start error raw, 31 ms after removing the measured 80 ms CTC lag (~1 frame); ~1 s a line on a runner | own measurement | `ytauto/align.py`, `human_voice.word_times`, `aligncheck.yml` (ALIGN=off reverts) |
| Each music act's first strong hit (spectral-flux onset, numpy) lands as its chapter title appears | Davis & Agrawala 2018 (picture events on musical beats read as intended); AIR: cut to the beat on hard cuts | study + advice | `motion_engine._first_hit`, `Documentary.tsx` trimBefore |

Also not adopted tonight: **film grain on every shot** (hides the AI "plastic" look per colourists' practice): SVG grain on
every 1080p frame would slow every render a lot, grain in the final ffmpeg pass needs a full re-encode, and YouTube's
encoder turns fine grain into blocky noise at typical bitrates. Grain stays on archival shots only.

Silent failures found and fixed the same night (all were turning into "no photos" or dead renders):
- Commons search answers HTTP 200 + `cirrussearch-too-busy-error` (3 of 4 searches on 2026-12-20): read as zero results.
- Wikimedia now serves thumbnails only at standard widths, so the `/2400px-` -> `/480px-` preview swap stopped matching
  and every contact-sheet preview downloaded a 3840 px original.
- clip-queue failed (exit 2) every time no board was held: `jq` on an empty glob under `set -e`.
- A `pick` that a short search no longer returned killed the render (Roopkund, twice).
- New `ytauto/watchdog.py` + `watchdog.yml`: hourly; re-renders a dated board that never became a video (2 tries),
  restarts the pending-render chain, emails only what it can't fix, once.

Read but not adopted:
- **Cut every few seconds** (Opus Clip blog, "13.5 M clips"): those are short-form prevalence counts, not retention
  effects. AIR's long-form data says the opposite (calm 15-25 s holds with bursts). Our ~2.6-3.7 s shots come from the
  AI-scene style of ThinkDeep, which the critic measures; unchanged.
- **Beat-snapped cuts** (Davis & Agrawala 2018 "Visual Rhythm and Beat"; MVAA arXiv 2506.18881 monotonic peak-to-beat
  matching; OpenCut `beatsToFrames`): built for music-led edits. Ours are narration-led and the music sits under the
  voice, so snapping cuts to beats would move them off words. Candidate only for chapter cards and Shorts.
- **Montage AI / OpenMontage / OpenCut repos**: no documentary pacing numbers in their docs (ducking -12 dB,
  -14 LUFS: we already sit at -14 LUFS and ~17 dB voice-over-music). OpenMontage's "slideshow risk" check (repetition,
  weak motion, decorative visuals) matches our critic's T3/T8.
- Reddit r/editors threads were not reachable from search; creator advice came from AIR, Opus, PremiumBeat and
  Descript's editor interviews instead.

## Checked and NOT applied

- **Faces in thumbnails**: the large dataset (1of10, 300k+ viral videos, 2025) found faces vs no faces perform about
  the same on average; the big CTR lifts come from small vendor studies. We keep a face only when the story moment has
  one (shock/awe), never a stock reaction face.
- **"Cut every 3-7 s / interrupt every 30-60 s"**: practitioner advice without controlled evidence. Our measured
  median shot is ~2.6 s (critic T3) and graphics every 5-9 beats, so we already sit inside it.
- **Short videos engage more** (Guo, Kim & Rubin 2014, 6.9 M MOOC sessions: 1-3 min peak): education MOOCs, not
  entertainment documentaries; the owner's 10+ min rule stands.

## Next candidates (to measure with critic + YouTube retention before adopting)

- A more dramatic Parler description for reveal lines only (risk: the owner-approved Kiran timbre may drift; test with
  voicegen.yml A/B before using).

- Shot length shaped by the same arc (shorter at the climax), within the word-aligned cuts.
- Most Replayed heatmap (YTMR500, arXiv 2309.06102) once our videos pass ~50k views: find the replayed moments and
  copy their pattern.
