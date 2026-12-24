# EXPECTED OUTPUT: what a finished video must be (the critic scores every render against this)

Owner 2026-12-16: "fully automated, editing should look peak, do whatever it takes for top subscribers and likes;
one agent builds, another says the next steps and the gaps between the expected output and the real output."
The owner is NOT asked about editing. Videos that pass every check publish themselves (2026-12-24).

`ytauto/critic.py` measures the numbered targets below after every render and writes `logs/critic/latest.json`
(score 0-100 + ranked gaps). The improver routine (CLAUDE.md "Improver mode") fixes the top gaps in code/config/
playbook, never by hand-editing one video. Targets change only with data (retention/CTR), never by taste.

## Hard rules (never traded for score)
- The owner's raw voice is never published: the voice is always converted to the output voice (Seed-VC pick C).
- PROOF RULES (CLAUDE.md): every fact sourced; legends labelled. No copying another creator's script, voice or video.
- Nothing goes public before every check of `ytauto/autopublish.py` passed; a failed video stays private.

## Measured targets (critic.py)
| id | target | why |
|---|---|---|
| T1 qa | every QA check passes (loudness -15..-13 LUFS, voice 13-30 dB over music, no freezes, no repeated photo, no digits in TTS text) | technical floor |
| T2 length | 10:00-13:30 | owner rule; longer watch time |
| T3 cut_rate | median shot 2.5-4.0 s; under 10% of shots longer than 5.5 s | ThinkDeep measured: something changes every 2-3 s |
| T4 static | no stretch over 9 s without a cut, a clip or a graphic animation | the classic drop-off point |
| T5 hook | beat 0 is a moving clip; a proof scene (document/inset) starts before 0:25; first chapter card after 0:20 | Promise + Proof + Path |
| T6 clips | 5-10 video clips actually rendered (owner 2026-12-18 evening "only 5-10, focus on editing"; was 18) (not fallen back to stills), 2-4 hero | motion = retention |
| T7 ai_vs_real | real archive photos 30-55% of shots (owner 2026-12-18 "more real photos"; was 15-35%) | credibility + variety |
| T8 graphics | a map/document/checklist/split every 5-9 beats, never two of a type in a row | pattern interrupts |
| T9 labels | big keyword labels on 25-40% of story beats, never two beats in a row | readability on phones |
| T10 chapters | 5-7 chapters, none longer than 3 min | mid-video sag |
| T11 vision | frame review (Gemini vision on 16 frames + narration): subject matches the words, Indian look correct, no fake text/garbled letters, no extra fingers/melted faces, grade consistent, nothing too dark/bright | "peak" look |
| T12 thumbnail | thumbnail review: 2-line Telugu text readable at 160 px, one big subject, an eerie hint (FINDINGS.md) | CTR |

## Channel targets (critic.py channel, from data/analytics.json, weekly)
| id | target |
|---|---|
| C1 ctr | thumbnail CTR >= 5% after 48 h |
| C2 retention_30s | >= 65% of viewers still watching at 0:30 |
| C3 avg_view_pct | average percentage viewed >= 40% |
| C4 subs_per_1k | >= 3 subscribers gained per 1,000 views |
| C5 likes_per_1k | >= 40 likes per 1,000 views |
When a channel target misses, the critic names the video, the minute where viewers leave (retention curve) and the
beat at that minute, so the improver changes the pattern that caused it (hook type, chapter length, topic category).
