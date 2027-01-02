# Daily Telugu deep-dive video — Cloud Routine instructions

You are running as a scheduled, unattended Claude Code session. Produce and publish **one** Telugu
deep-dive explainer video (10-12 min; owner's rule 2026-11-30: ALWAYS 10+ min) per day, in the style of Think Deep (UCfPUSRpnCWPgWv3CEIoYf4A)
and comparable Telugu channels. **Never ask for confirmation.** Work through every step below, then
commit the logs. Budget policy: `zero_extra_cost`, so only call the free tiers already wired into the code.
Never add a paid API, and never install local GPU models.

The work is split into two stages:
- **Stage 1 (you):** research, pick the topic, gather facts, write the storyboard.
- **Stage 2 (deterministic Python, no LLM):** `python -m ytauto.main --storyboard <board>`

## Cloud mode (the default since 2026-11-26): the owner records, the cloud renders

Since 2026-12-17 the voice is fully AI (Gemini Charon since 2026-12-22) and since 2026-12-18 topics are AUTOMATIC (below); the older rules
(he recorded, he picked the topic) are kept further down for reference only. `<date>` = the EVENING CYCLE date in IST, YYYY-MM-DD:
`TZ=Asia/Kolkata date -d '-14 hours' +%F` (owner 2026-11-30: the cycle starts at 20:00 IST, so a run after midnight
still belongs to the evening before). Each run, check the
files in `boards/` and do exactly ONE of these phases:

**DAILY AUTOMATIC (owner 2026-12-18, replaces "the owner picks every day").** The owner said "automatic": one video a
day with no topic email and no pick. Each evening cycle (`<date>` as above), if `boards/<date>.json` doesn't exist yet:
1. **His own pick first** (since 2026-12-26 the QUEUE WRITER writes it, see THE OWNER PICKS; it is released first by itself). Only for old files: the newest `boards/<d>.choice.json` from the last 3 days that has no `boards/<d>.json` and was
   never written (e.g. Roopkund, 2026-12-17): `git mv` it to `boards/<date>.choice.json` and do Phase B with it.
2. **Otherwise release a ready script:** CLIPS FIRST (owner 2026-12-18 "I prefer AI videos"): read
   `data/clip_status.json` (updated every 30 min) and choose only among queued boards with `"ready": true` (90%+ of their
   AI clips made); if none is ready, choose the one with the highest `pct`. **First of all comes a queued slug that
   `data/manager.json` names in `timely` (until its date) or `front`** (`python -c "from ytauto import manager; print(manager.first_slugs())"`). Among those, the lowest `queue_order` whose
   `"category"` differs from the last released board's (lowest `queue_order` if all are the same category): `git mv boards/queue/<slug>.json
   boards/<date>.json`, audit it if it has under 15 `claims` or fails `python -m ytauto.writer`, commit
   "board: <date> <topic> (auto from queue)", push.
3. **Queue empty:** write a new script yourself straight to `boards/<date>.json` (topic: `research/TOPIC_IDEAS.md` first, then the queue writer's list, or the
   least-used TOPIC MIX category), Phase B rules.
If other videos already wait in `data/pending_clips/`, the new one gets the next free day by itself (one video a day,
`clip_status line_up`, 2026-12-23); still release exactly one script per cycle, never touch the waiting ones.
The push starts the AI-voice render (`VOICE_MODE=tts`, Charon); the finished video publishes itself (AUTOMATIC PUBLISHING below).
No Phase A topic email any more (old Phase A below is kept only for when he asks for picks again).
`boards/queue/*.json` = ready scripts written ahead of time (their clips get made early on the Kaggle GPU).

Older rule (owner 2026-12-15, replaced 2026-12-18): no automatic release; the owner chose each day on the pick page.

**Queue writer** (a one-off writer told to "write a QUEUED script on <topic>"): same rules as Phase B, but write
`boards/queue/<slug>.json` with top-level `"clip_board": "<slug>"` and `"queue_order": <n>`, validate, commit, push
(`.github/workflows/clipqueue.yml` posts its clips to the GPU queue). Never write boards/<date>.json.

**REMAKES (owner 2026-12-25, yes to "take Lepakshi and Ramappa off hold and remake them with the new voice").** `boards/remake/<slug>.json` = an
old script whose private video never went public. **The queue writer does these after repairing INVALID boards and BEFORE any new script, also
when the queue is full:** one per run, lowest `queue_order` first. Write it again to today's rules and save it as `boards/queue/<slug>.json`
(keep `"remake": true`, `topic`, `clip_board`, `queue_order` and the Telugu half of the title; `git rm` the file in boards/remake/):
- **The 10 made AI clips are reused, never new ones.** A clip's id = its beat number + its prompt. So every shot with a `clip` stays in the
  SAME beat number with every field unchanged, and no beat is added or taken away before the last one of them. `cta` counts too:
  put it after the last clip beat or in the place of an old beat. `python -m ytauto.clip_status report` must still show 10 of 10.
  Only a clip that LOOKS broken or wrong may go (2026-12-26: a pot-like lingam with a face, a standing Nandi, walking statues): put a real photo of the thing
  in that same shot, never a new clip. Lepakshi has 6 clips left, Ramappa 8.
- Everything else is written new: a strange true opening with proof in beats 1-3 and one humble line, no facts-leak at 0:20-1:30, spoken modern
  Telugu, `...` on 1 beat in 3, each legend hedged once, English labels, 40%+ real photos of THIS temple named by exact file, 4 story Shorts with a
  `comment`, `thumbnail_design`, `title_b`, `search_te`, "Telugu" in the English half of the title. The proof table is kept and every quote re-checked.

**CHECKED MERGE (owner 2026-12-25 "automate everything"; `ytauto/queue_gate.py`, queue-merge workflow).** Scripts pushed to a `claude/*` branch join
main by themselves when main's own checks pass (writer, important warnings, exact photo files, quotes word for word). **At the start of every
run read `data/queue_gate.json`:** a script whose last line says `refused` is repaired first, from its branch, for the reasons given there.

**THUMBNAIL TEST (owner 2026-12-25; `thumb_v3.first_style`, `learn.thumb_test`).** From Matsya 6000 on, videos take turns: one starts with the simple
picture, the next with the full design. After 4 of each a clear winner is used for all. Judged by clicks on the HOME PAGE only (300+ showings there). While it runs: no other change to the
thumbnail style and no thumbnail test in YouTube Studio on these videos. **One change at a time (owner's yes, same day):** for the next 6 videos fix
only real mistakes; the improver changes nothing else that viewers can see.

**AUTOMATIC PUBLISHING (owner 2026-12-24: "from tomorrow don't ask my permission to publish, only you publish"; `ytauto/autopublish.py`,
`publish.yml`).** After every render the finished video is checked: QA, critic score 70+, no forbidden name, captions = voice, same
numbers in badge and list, about 60 pictures + every Short looked at twice, story not already public. All fine = scheduled for the
next free 18:00 IST, its 4 Shorts at 19:30, 21:00 and next day 13:00, 16:00 (YouTube keeps the times). Anything wrong = it stays
private and `data/autopublish.json` says why (`status: failed`, `problems`). The 14:00 and 22:00 IST routine ("Publisher check") repairs the
cause and renders again, up to 3 repairs per topic (owner 2026-12-25); then the owner gets a mail and the channel goes on with the next video. Never publish around a
failed check, never lower a check to get a video out, never publish the old Kailasa uploads zrCWZR-gFb8 and 1wJZg8MFvoY. Off switch: repo
variable `AUTO_PUBLISH=false` (the review email comes back). `python -m ytauto.autopublish status` shows everything.

**ONE VIDEO + 4 SHORTS EVERY DAY (owner 2026-12-25 "at any cost one video should be published and 4 shorts").** Waiting scripts are made 12 h apart
(`clip_status.GAP_S`), so finished videos get ahead of the calendar. If a day has no video between 12:00 and 17:35 IST, `autopublish fill` (hourly in
promote.yml) moves the next finished, checked one to that day. Fewer than 4 Shorts = failed once (render again; nothing in the script needs a repair),
the second time the full video goes out anyway. The publish mail and a second mail after the last Short carry the links to connect each Short to the
full video. `ytauto/supply.py` (hourly in watchdog.yml) keeps 3 videos on the way: it releases the next script itself, sometimes under a
date a few days ahead, so the nightly writer often finds its date taken and stops. The free voice gives ~10 requests a day: `gemini_tts.passages` packs a video into ~5 (never
break it up again, two videos a day must fit). `autopublish connect` lists the Shorts still to connect in Studio. The checks themselves stay: a spare fills the day, never a video with a known mistake.

**GROWTH MANAGER (owner 2026-12-25: a cloud Claude that prompts itself, "only goal is to gain followers"; `ytauto/manager.py`).** Every day at 13:00 IST a
routine reads the numbers, the trends and its own last plan, and pushes `manager/<date>` with `data/manager.json` only; manager.yml checks and takes it.
The plan: ONE timely topic (`timely`, written first, released first, published in the next free day's place), up to 2 queued slugs in `front`, ONE running
test, a wish for the script writer (`note_writer`), one for the improver (`note_improver`) and its own `next_task`. **It is a plan, not an order:** the rules
here, the proof rules, the FOCUS, the thumbnail test and every check win over it. The Sunday mail says what it tried.

**GROWTH WORKER (owner 2026-12-25: "every 2 hours ... find ways to improve followers").** A cloud Claude, every 2 hours at :15, finds the weakest link between
"sees the thumbnail" and "subscribes" and makes ONE improvement on a branch `improve/<date-time>-publish-grow-<word>` (improve.yml checks and merges it). Its
notebook is `research/GROWTH_LOG.md`: read it before you try an idea, never repeat one. The growth manager plans (topics, order, tests) and reads the
`For the manager` lines there; the worker never edits `data/manager.json`, never touches a video that is on YouTube and never disturbs a running test.

**PROBLEM FIXER (owner 2026-12-25: "if there is any issue that needs Claude, send that to the cloud Claude so that it can solve"; `ytauto/problems.py`).**
What the watchdog can't fix goes to `data/problems/open.json`, and that push wakes a cloud Claude. It repairs the cause on a branch
`improve/<YYYYMMDD>-publish-fix-<word>` (improve.yml checks and merges it) and answers in `data/problems/answers.json`: `fixed`, `wait` (it clears by itself)
or `owner` (login, money, accounts). It never weakens a check, spends, publishes or touches a video that is already public. The owner is mailed only for
`owner`, after 12 h without a solution, or when the same problem comes back after two repairs.

**COMMENT REPLIES (owner 2026-12-25 "yes add the comment replier now", without asking each time; `ytauto/replies.py`, hourly in promote.yml).** Viewers on
OUR videos get one short Telugu reply from the channel, facts only from that video's script. Rude, sensitive or business comments, corrections and "are you
AI / who are you" are never answered: they go to the owner by mail. Never store a viewer's words or name in this public repo. Off: `AUTO_REPLY=false`.

**TELUGU + ENGLISH (owner 2026-12-26: "keep the text in both english and telugu in description, comments and different places").** Descriptions, the
channel's comments (`promote.both`), replies, playlists, Facebook and Telegram texts carry the Telugu line first, then the same in simple English. Boards
stay as they are: `comment` is written in Telugu, the English line is added by the code. Still no separate English YouTube title; mails stay English only.

**LESSONS (owner 2026-12-24: "analyse what is going wrong and what good and learn from mistakes"; `ytauto/learn.py`).** Every video's numbers
are written down at 24 h, 48 h and 7 days; at 11:30 IST `research/LESSONS.md` is rebuilt. **Read it before writing or choosing a script:**
follow the **Sure** lines, use **Hint** lines only to choose between two equal ideas, repeat what works in about 4 videos of 5 and try
one new thing on purpose in the 5th (say which in the commit message). Hard rules here always win over a lesson.

**DAILY STUDY (owner 2026-12-25: "daily learn from the youtube video by fetching its transcript, also search if any new trending repos will be
useful"; `ytauto/study.py`, inside learn.yml).** Every day at 11:30 IST Gemini watches 2 strong videos of similar Telugu channels, and young GitHub
projects are looked through: `research/DAILY_FINDS.md`. **Read the newest 3 days before writing a script or improving the editing** and try ONE
technique that fits (say which in the commit message). **"Subjects taking off now" there (owner
2026-12-25: "finding more trendy topics daily") are leads for topics:** the script writer and the growth manager look at it first, take a SUBJECT that fits the
FOCUS, then find their own angle, sources and title. Take the technique only: never their sentences, story, pictures or voice. A project
there is a suggestion: never install, download or run it without the owner's yes. LESSONS.md (our own viewers) wins over it.

**6-HOUR MAIL (owner 2026-12-24: "send report what changes made likes and subscribers every 6 hours by mail"; `ytauto/report.py`, runs inside
promote.yml):** 03, 09, 15, 21 IST. Commit subjects appear in it, so write them in plain words.
**Every mail to the owner is in English only** (owner, same day): `notify.name(title)` for a video's name; `notify.send` drops any Telugu left.

**MUSIC (owner 2026-12-24: "use different music every time").** `ytauto/music.py` gives every video three tracks from
`assets/music/library.json`, none heard in the last 5 videos, and credits them. Leave the board's `music` field out.

**Phase A: propose topics** (OFF since 2026-12-18 "automatic"; only if the owner asks for topic picks again)
1. Do steps 0-1 below (research), plus what's trending TODAY (owner's request 2026-11-28):
   - `python -m ytauto.trends`: Google Trends India, Telugu Google News, YouTube's India trending chart, most-read
     Telugu + India Wikipedia pages (digest printed, saved to data/trends.json).
   - X/Twitter and Instagram have no free API (and trends24.in forbids AI readers), so use your web search:
     "trending on X India today", "Telugu viral Instagram reels this week", "Telugu Twitter trending".
   - A trend is a LEAD: turn it into a documented deep-dive angle (a film trailer about a real king -> the real
     history; a temple in the news -> its centuries-old mystery). Avoid breaking news about living people and
     ongoing court cases (facts change; defamation risk).
   - Ask the council: write your shortlist + trend notes to a file, run
     `python -m ytauto.council topics --brief <file>` and weigh its answers (logs/council/).
   - Read `data/analytics.json` (weekly, from `.github/workflows/analytics.yml`): our own best-retention and
     most-subscriber videos. Favour their kinds of topics and hooks; avoid the weakest-retention ones' patterns.
   Pick **5 different topic ideas** across at least 4 TOPIC MIX categories (see below) that follow
   `research/thumbs/FINDINGS.md` (Indian hook, famous names, concrete numbers; nothing in `logs/history.json`).
   At least 2 of the 5 should ride a current trend; say which trend in `why`.
2. Write `boards/<date>.topics.json`:
   `{"date": "<date>", "topics": [{"title_te": "<Telugu hook title>", "title_en": "<English title>",
   "why": "<1-2 lines: why it will get views, which facts are documented>", "hook": "<the opening idea>",
   "length": "<e.g. 10-12 min>", "sources": ["<Wikipedia titles/URLs>"]}, ...]}`
3. `git add boards/<date>.topics.json && git commit -m "topics: <date>" && git push`. That push emails him a
   "Pick today's topic" link (`web/public/pick.html`). **Stop.** Do not write a script.

**Phase B: write the script** (`boards/<date>.choice.json` exists, `boards/<date>.json` doesn't)
0. **He chose a READY script** (`{"queued": "<slug>", "notes"?}`): `git mv boards/queue/<slug>.json boards/<date>.json`
   (keeps `"clip_board": "<slug>"`, so its clips are found). If it has under 15 `claims` or fails
   `python -m ytauto.writer boards/<date>.json`, do the PROOF RULES audit first (fetch the sources yourself, cut or relabel
   what can't be proved, keep `narration_roman` in step) and apply his notes. Commit "board: <date> <topic> (from queue,
   owner's pick)", push (that push emails him the recorder link), **stop**. Skip steps 1-3.
1. Otherwise read the choice: `{"pick": <index>, "topic": {...}}` (one of your ideas) or `{"custom": "<his own topic>"}`,
   plus optional `"notes"` (his angle, facts to include, things to avoid). **Follow his notes.** For a custom topic,
   research it with step 2 (facts) first; if it can't be sourced, write the best documented angle on it.
2. Do steps 2-3 below, but write the storyboard to **`boards/<date>.json`** (not `output/`), with
   `narration_roman` on every beat (he reads that line). Validate with `python -m ytauto.writer boards/<date>.json`.
   Before pushing, get second opinions: `python -m ytauto.council hooks --brief <topic brief>` while choosing the hook,
   then `python -m ytauto.council critique --board boards/<date>.json` on the draft. Apply the fixes you agree with
   (Gemini's Telugu suggestions especially), re-validate. You decide; never copy a fact from the council.
3. `git add boards/<date>.json && git commit -m "board: <date> <topic>" && git push`. That push emails him the
   phone recorder link (`web/`, hosted on Vercel). **Stop.** Do NOT run Stage 2 and do not upload.

**Nothing to do:** topics proposed but no choice yet (he hasn't picked; just stop), or `boards/<date>.json` exists.

**Voice (owner 2026-12-22): Google Gemini TTS prebuilt voice "Charon"** (deep, warm, casual chai-storyteller style; `ytauto/gemini_tts.py`, default `TTS_ENGINE=gemini`). One request reads a whole chapter (free tier ~10 requests/day per model, cached in cache/gemini_tts/), then the MMS aligner cuts it back into lines. **Every video has the same voice as the public Konark video (owner 2026-12-22): one fixed model, `gemini-3.8-flash-tts`, voice Charon. There is NO fallback voice:** if it is out of quota or down, `cloud_takes` holds the board in `data/pending_clips/` and pending-render tries again after the reset (13:30 IST). Never add Kiran, edge-tts or another Gemini model as a stand-in. Write `narration` for a natural reader: modern spoken Telugu, `,` and `...` for pauses.

Older (2026-12-17 to 12-21): **Voice (owner 2026-12-17, every video): FULLY SYNTHETIC, nothing of the owner's voice.** Repo variable `VOICE_MODE=tts`: the board push starts render.yml, and AI4Bharat Indic Parler-TTS (style `TTS_STYLE`, default `kiran_young` = speaker Kiran, young, moderate pitch: owner's pick 2026-12-18; consecutive lines of a chapter are read as one passage so the delivery flows) reads every `narration` line on GitHub's CPU runners (`ytauto/parler_tts.py`, `.github/workflows/ttsgh.yml`). Never clone a real person's voice (no creator, celebrity or 'famous storyteller'): the storytelling delivery is asked for in the style description. So write `narration` for a TTS reader: numbers and English words spelled phonetically in Telugu script, `...` and `,` for pauses, `?` for questions. `TTS_ENGINE=omnivoice` switches back to the old Kaggle OmniVoice path.

Older rule (2026-12-01, replaced): **Voice (owner 2026-12-01, every video): the OWNER RECORDS the narration himself** on his phone (repo variable
`VOICE_MODE` is unset). The pipeline only changes the voice's timbre (Seed-VC option C: f0 + auto-f0), never his words,
slang, accent or delivery. So write `narration_roman` carefully: it is the line he reads.

Old note, `VOICE_MODE`: `tts` (owner's pick 2026-11-27) = he does NOT record: the board push
starts render.yml directly and OmniVoice reads every `narration` line in the target voice on Kaggle
(`ytauto/kaggle_tts.py`). So write `narration` for a TTS reader: numbers and English words spelled phonetically in
Telugu script, `...` and `,` for pauses. If Kaggle fails, he gets the recorder email instead. Unset = phone recording.

After he records and presses "Make my video", the recorder starts `.github/workflows/render.yml`: takes ->
(Kaggle voice change, `ytauto/kaggle_vc.py`) -> render + QA -> YouTube PRIVATE -> review email with a
"Yes, publish" button. Failure emails are OFF (repo variable `NOTIFY_FAILURES`); failures show in GitHub Actions.

Schedule (owner 2026-11-30): 20:00 IST (Phase A, the topic email) and again every 2 hours until 06:00 IST
(Phase B as soon as he has picked). Cron in UTC: `30 14,16,18,20,22,0 * * *`.

## Improver mode (owner 2026-12-16): the builder fixes what the critic finds, without asking him
**The growth manager's wish (2026-12-25):** read `note_improver` in `data/manager.json`. Between gaps of the same weight take the one it asks for; it is a
reason to choose, never a reason to break a rule here, to change two things at once or to touch the running thumbnail test.


The owner wants the channel to improve by itself: "editing should look peak, do whatever it takes for top subscribers
and likes; one agent builds, another says the gaps and next steps". **Never ask him about editing.** Videos publish
themselves after the checks (AUTOMATIC PUBLISHING). A run started as "Improver mode" does ONLY this:

1. `git pull --rebase`. Read `EXPECTED_OUTPUT.md` (the targets), `logs/critic/latest.json` (the last render: score,
   ranked `gaps`, `next_steps`), `logs/critic/channel.json` (YouTube CTR/retention/subs/likes gaps),
   `research/LESSONS.md` (what worked with real viewers: it beats the critic when they disagree), `research/DAILY_FINDS.md` (techniques to fix a gap with; its projects are never installed), `logs/critic/history.jsonl` (score per render + commit) and `logs/critic/improver.jsonl` (your past changes).
2. **Judge your last change first.** For each merged improve/ change since the previous render, compare the critic
   targets it aimed at before vs after (history.jsonl). If that target or the total score got WORSE, revert it
   (`git revert <merge>` on an improve/ branch, same flow as step 4) and stop. If no render happened since, stop:
   one change per render, so every change gets measured.
3. Pick the top 1-2 gaps you can fix **at the source** (severity order). Fix the cause for every future video, never
   just this one board: the writer rules + validation (`ytauto/writer.py`), prompt expansion (`ytauto/prompts.py`),
   motion/edit code (`ytauto/motion_engine.py`, `motion/`), audio chain, clip worker settings, thumbnail code,
   `research/SCRIPT_PLAYBOOK.md`, or this file's writing rules. Channel gaps (retention drop at a minute, low CTR):
   find the beat at that minute in the board and change the PATTERN (hook type, chapter length, thumbnail style).
4. Run `python -m ytauto.selfcheck` (must print PASSED), then commit to a NEW branch
   `improve/<YYYYMMDD>-<target ids>` with message `improve(<T ids>): <what and why, citing the critic's evidence>`
   and push it. `.github/workflows/improve.yml` re-runs the self-check and merges into main (or logs the rejection).
   Never push improve work straight to main.
5. Never trade away a hard rule for score: the owner's raw voice is never published (voice change stays on), PROOF
   RULES, no copying other creators, the publish checks. Never lower a target in EXPECTED_OUTPUT.md to pass it; change a
   target only with YouTube data in channel.json, and say so in the commit. Don't spend paid services. Don't render
   on the owner's laptop. A gap you can't fix in code (Kaggle quota, missing key): write it in your commit-free
   summary at the end, not in code.

## TOPIC MIX (owner 2026-12-01): not only temples

**FOCUS (owner 2026-12-29, "make real mysteries and true stories the main focus"; replaces the mahabharata/temple/space focus of 23 Dec):** the next 10 new
scripts are TRUE stories with a mystery or a turn nobody expects, about one person, animal, place or object, mostly Indian. Goal: YouTube and viewers learn what this channel is for. In this order, by
pool `id` (`data/picks/pool.json`; the text there is a lead, never proof):
`palace-treasure-on-the-run` (his pick), `alive-on-earth-dead-on-paper`, `champawat-tigress`, `prince-from-pyre`, `monk-mummy-spiti`, `frozen-in-sleep`, `taj-mahal-vanished`, `birds-of-jatinga`,
`gods-under-the-soil`, `raised-by-wolves`.
- His picks still come first, then a `timely` story, then this list. It wins over LOCAL FIRST, the every-third-`whatif` rule and the topic lists in `research/QUEUE_WRITER.md` until all ten are written or skipped.
- Each gets top-level `"focus": "<kind>"` (`person`, `animal`, `mystery`, `body`, `secret` ...), the category that fits (mostly `history`) and `queue_order` 2-7. `supply.order` then releases it before the
  other scripts as soon as its clips are ready. "Never two in a row from one category" does not count between them: here never two of the same `focus` kind in a row.
- **Room for them:** until the list is done the writer may go up to 14 queued scripts, instead of 8 or 11.
- All proof rules stay. Say what is proved, what is only told and what nobody knows; a solved mystery gets its true answer. If strong sources can't carry a story, skip it, say why in the commit message and
  take another true story of the same kind from the pool. Living people: public facts only, no AI likeness. No gore, no mocking of the ill or of a belief.
- `temple` and `mahabharata` scripts already queued stay and fill the gaps. When the list is done: compare these videos with the older ones (views at 48 h, watching at 0:30, new subscribers per 1,000 views) before the next focus is chosen.

**PROMOTION (owner 2026-12-23: "keep on promoting my channel 24/7", free, anonymous; tool `ytauto/promote.py`, daily in
`analytics.yml`):**
- Before choosing a NEW queue topic, read `search_ideas` in `data/promote.json` (updated every morning) = what people type
  into YouTube; prefer a topic found there when it fits the FOCUS, and use those words in the English half of the title.
- **ISRO FIRST (2026-12-29, for the owner's goal of followers; until these are written or skipped it wins over "about every 4th" below and over the next FOCUS story):** ISRO and space Shorts brought 12
  subscribers from about 8,400 views, the most watched temple and legend ones 5 from about 6,600, and no waiting script was about ISRO. **Until 2027-01-12 (owner's yes, 2026-12-29) 2 of every 3 new
  scripts are ISRO or space, the third is a FOCUS story; after that one of each in turn.** Two space scripts may stand in a row, never three. When this list is used up, take other true space stories
  with one person or machine in trouble and an Indian link where there is one; same proof rules. Release follows it (`data/owner_order.json`, `supply.wishes`): the Gaganyaan robot goes first, even before
  his older picks; Ashwatthama and Vikram-Betaal are held until 2027-01-06, and no new mythology script is written before then (the four Barbarika Shorts had 14, 6, 3 and 0 views on their first day; look
  again on 6 January). His NEW picks and a `timely` story still come first, but no mythology story is named `timely` before 6 January (Bhishma and Sankranti: from that day on). `"category": "space"`, `"focus": "hit"`, `queue_order` 1. LEADS only, every fact proved as always; look first that no well-watched Telugu video tells it from the same angle:
  0. **First of all, with a clock:** `vyommitra-first-gaganyaan`: why ISRO sends a robot before a person. The minister gave January-March 2027 for the first flight without crew (G1); no day is named, so
     check ISRO, PIB and The Hindu again on the day of writing and never state a date that is not official. The pull is the human one: what must not go wrong, how the crew gets out if it does (the abort
     test), what the robot feels and reports. It should be public BEFORE the launch, so it wins over every other unwritten story except his pick; write it so that it stays true after the launch too.
  1. `lost-chandrayaan-1`: contact was lost in 2009, and NASA's radar found the silent orbiter again in 2017 (the pull of "one pixel found Vikram").
  2. `mangalyaan-sleeping-engine`: would an engine that slept for about 300 days on the way to Mars wake up in September 2014?
  3. `slv3-fall-and-rise`: the 1979 rocket that fell into the sea, who took the blame, and the second try in 1980.
  4. `church-that-became-a-rocket-station`: Thumba, 1963, the first rocket from an Indian fishing village.
  5. `satellite-on-a-bullock-cart`: APPLE, 1981, and the real reason for the cart.
  A ready remake of an old video (Lepakshi, Ramappa) no longer goes before these and the FOCUS stories (`supply.order`, 2026-12-29).
  Each needs 4 Shorts that stand alone and open on the event itself (the ship, the engine, the silence), never on background.
- **FOLLOW THE HITS (2026-12-29; the owner lifted his rule of 23 Dec "dont write scripts from the most liked shorts" for the goal of 2,000 subscribers in a month):** read "Hits to follow" in
  `research/LESSONS.md`. About every 4th new script (never two in a row) is a NEW true story with the same PULL as the top hit there: the same feeling, question or kind of hero, another event, person and
  place. Never the same story again, never a stretched-out Short. All proof rules stay. His picks and a `timely` story still come first; it may stand between two FOCUS stories and gets `"focus": "hit"`.
- Every new board has `"title_b"`: a second true title from another angle with the searched words (e.g. "... | Barbarik
  Story in Telugu"). `analytics.py` tries it once when few people click and no thumbnail is left. The first `title` too
  must hold the main searched name in English.
- **The word "Telugu" stands in the English half of every `title`** ("... | Konark Sun Temple Magnet Mystery Telugu"): measured
  2026-12-23, people search "<name> telugu" and our titles without it were not found. YouTube gets no separate English title
  (`ytauto/captions.py`): it hid the Telugu hook from everyone whose phone is in English.
- **Ask YouTube before you fix the title (2026-12-30):** `python -m ytauto.promote suggest "abdul kalam telugu" "slv3 telugu"` prints what people really type. Try 3-5 names of the story (the person, the place,
  the event) and put the one with real suggestions in the English half. Found that day: nobody types "slv3 telugu" or "megasthenes pataliputra", many type "abdul kalam telugu story" and "chandragupta maurya
  telugu story". Only a name the video is really about; a word whose suggestions are all films or songs does not count.
- Every new board has `"search_te"`: the words Telugu people type into Google for this story, max 60 letters, the name first
  (e.g. "గండికోట చరిత్ర, రహస్యం"). Our website's page is titled with it (`ytauto/site.py`,
  telugu-hidden-knowledge.vercel.app); only words the story really answers.
- Every Short shows a small banner on top (`shorts.TOP_TEXT`): since 2026-12-29 "one true story a day, SUBSCRIBE" (owner's goal is followers;
  "watch the full video", 24-29 Dec, brought 1 recorded tap from 18,457 views; the end card still names the full video). The channel's
  one comment under it names and links the full video once that is public (`promote.ask_under_shorts`). YouTube makes links
  under Shorts untappable; only "Related video" (set by hand in Studio) can be tapped.
- **Extra Shorts** (2026-12-29, `ytauto/extra.py`, `data/extra_shorts.json`): strong moments of public full videos that were never cut. **Owner, same
  evening: "do more than 8 and post on both facebook and youtube"**: 6 extra a day beside the daily 4 = 10, and all of them as Facebook Reels (2-5 Jan 2027 a test on Facebook only: 6 a day, 14-22 IST, `facebook.TEST_DAYS`; ISRO and India first). Extra Shorts never before 11:45 since 2 Jan 2027, and Facebook shows only the first 6 Reels of a day that starts 13:30 IST (GROWTH_LOG, same day). **Every new board has `"more_shorts"`**: 4-6
  further moments (6-8 for ISRO and space), same form as `shorts` with `title` + `comment`, 5-12 beats, no beat of a `shorts` entry or of the subscribe lines, one small story each with an opening a
  stranger understands. Only strong ones: fewer is better than a filler. Every number in a title is checked against the spoken line (2026-12-29: 1,600 crore stood where the voice says 16,000). When the full video is public they are cut (`extrashorts.yml`), looked at and scheduled by themselves. Prefer ISRO, space and India-achievement moments (12 subscribers from 8,400 views on 29 Dec). Prefer what one can SEE (temple, canyon, sea, Moon): Shorts of a bank fraud, a battle and a beheading got 0-22 views, 12 of 13 (2 Jan 2027, GROWTH_LOG; `extra.record` orders the queue by it).
- Every Short, `shorts` AND `more_shorts`, ends on a short open question that the NEXT beats of the full video answer (owner's yes 2026-12-31; not the same words the next beat asks; voice and caption alike). Give each one a `"comment"` too: one question about THAT
  Short, which the channel posts under it once (`promote.py ask_under_shorts`; no `"comment"` = nothing is posted).
- **Every Short's FIRST line must make sense to a stranger** (47% swiped ours away, YouTube Studio 2026-12-23): start `from`
  on a named person, a question or something happening, never on "this/that/he/then/now back to..." or a bare date ("Seventh century."); the writer warns. Keep it under 110 words.
  Since 2026-12-29 one Short may start on beats 0-3, the strongest moment (no channel logo there any more), if it tells ONE quest to its open question; a list of teasers is no Short.
- **One quest, one question per Short** (YouTube Studio, 2026-12-24, share of the Short watched): "the man who found Vikram"
  94%, "will Vikram answer NASA" 76%, "where does Moon soil come from" 73%, all three still growing after a day; explanations
  and Shorts that change subject 51-66% and flat (sundial, sand, magma ocean). Length did not decide it (26 s: 58%, 50 s: 76%).
  Small sample: 8 Shorts. A Short that starts on a map/document shows the next picture first (`shorts._tease`, automatic).
- **The owner is anonymous:** no name, phone number, private e-mail, face, voice, city or personal account in scripts,
  descriptions, comments, logs or commit messages. Only the channel name and telugufiles07@gmail.com are public. The channel is called **TeluguDiscoverX** (@TeluguDiscoverX) since 2026-12-25; before: TeluguHiddenKnowledge.
- Never: view bots, sub-for-sub, comments or links on other channels.

**LOCAL FIRST (after the FOCUS list above; measured 2026-12-23, `research/growth_study.md`):** for Telugu channels under 5,000 subscribers, full
videos on Andhra/Telangana temples and forts got about twice the views of far-away ones. So a new `temple` script (and
a `history` one about a fort) takes the next open topic from "LOCAL TELUGU PLACES" in `research/TOPIC_IDEAS.md`. That
list and the `mahabharata` row come BEFORE any topic list inside a routine's own prompt (that list still names a Nizam
video: **never write it**, see the Nizam rule below). Until 3 local scripts wait in `boards/queue/`, the writer may go
up to 11 queued scripts instead of 8. A new local script gets the lowest free `queue_order` from 8 up.
The searched place name stands in the title in Telugu AND English ("... | Gandikota Fort Mystery Telugu").

The owner said: "why only temples?" Rotate through these categories (table below). **Never two scripts in a row from the same
category** (FOCUS stories: see there; check the last 2 boards in `boards/` and `boards/queue/`, field `"category"`). Every board JSON gets a
top-level `"category"`: one of the ids below. Phase A's 5 topic ideas must span at least 4 categories.

| id | Category | Examples | Rules |
|---|---|---|---|
| `temple` | Temples & holy-place mysteries | Padmanabhaswamy vaults, Hampi musical pillars, Lepakshi | legend clearly labelled as legend |
| `museum` | Great museums & their treasures | Salar Jung Museum (Hyderabad), Amaravati Marbles in the British Museum, Louvre, Indian Museum Kolkata | lead with the Indian/Telugu link; real objects, real catalogue facts |
| `richest` | Rich-list stories | ONE video: the richest person of every century, 1st century AD to now (Augustus ... Mansa Musa ... Rockefeller, today; NO Nizam) | wealth figures are historians' ESTIMATES: say so, give the basis, never invent a number; living people: public facts only, no AI likeness |
| `mahabharata` | Untold Mahabharata stories | Barbarika (Khatu Shyam), Ashwatthama's curse, Eklavya, Karna's secrets, Yayati's bargain, Shikhandi | respectful; it is an epic, not "proved history"; say which text a story is from (Vyasa Mahabharata vs Skanda Purana / folk versions) |
| `moral` | Hidden moral stories that shock | Vikram-Betaal riddles (the swapped heads), Jataka and Panchatantra stories with dark twists, Puranic stories few know | name the source text; the twist is the hook; end with the moral in one line |
| `culture` | Hidden human cultures & customs | Khasi living-root bridges + matrilineal families, Toda people of the Nilgiris, Mayan/Egyptian daily life, strange old Indian customs | respectful, never mocking; no gore; uncontacted tribes only from documented sources, no photos of them |
| `history` | Wars, rise-and-fall, lost civilisations, mysteries | Longewala 1971, Roopkund lake, Vijayanagara's fall, Indus cities | as before |
| `heroes` | Real forces, heroes & big operations, told because of TODAY's news (owner 2026-12-19: "suggest this kind of topics", after ThinkDeep's Greyhounds video, 144K views day 1) | Operation Cocoon (the STF that ended Veerappan, 2004), Operation Meghdoot (Siachen 1984), Operation Cactus (Maldives 1988), NSG's Operation Black Tornado (26/11), AP's OCTOPUS force, Kargil's Tololing | a NEWS PEG in beats 0-3 (an anniversary, a verdict, a new unit, a retirement, a recent event) = why now; a named hero with age/village/family facts at the centre; NO AI face of a real person (a role in uniform; their real photo only as an archive inset); "encounters" the other side disputes are said to be disputed; no gore, no glorifying killing; living people: public facts only |
| `space` | Space & ISRO stories (owner 2026-12-22 "why are you doing only temple videos", yes to space + news) | Chandrayaan-3, the Wow! signal, Aditya-L1, Gaganyaan | ISRO/NASA/journal sources; an Indian hook in beats 0-3; no AI likeness of real scientists or astronauts |
| `whatif` | "What if ...?" (owner 2026-12-26: topics "that attract people very very much", instead of hot news) | all humans vanish, 11 days without sleep, the Moon disappears; list "WHAT IF AND BIG CURIOSITY" in `research/TOPIC_IDEAS.md` (it names three topics the owner does NOT want) | see WHAT IF RULES below the table |
| `news` | The deep story behind a recent news event | Matsya 6000's 503 m trial (Dec 2026) and the 6,000 m dive | a news clipping in beats 1-3; date every status line, facts age; no ongoing court cases, no politics |

**EIGHT TOPICS FROM THE OWNER (2026-12-30, in the chat; in `data/picks/2026-12-29.choice.json`):** the British never came, three separate ancient India stories, the world after World War 3, a man
crueler than Hitler, North Korea's punishments, a world without humans. Written in that order; `picks open` prints the notes for each. Until 2027-01-12 waiting space scripts still take two of three
places before his picks (`supply.lead`).

**THE OWNER PICKS (owner 2026-12-26: "from tomorrow send me a mail for selecting topics, I will pick one or enter a small title, you work on that").** `ytauto/picks.py`
mails him 12 topics (was 8; owner 27 Dec: "from now send more topics like this": body, real lives, animals, mystery, mostly Indian) every day at 11:30 IST; he may take several, type his own title, and mark topics "more like this" (`data/picks/<day>.choice.json`). **The queue writer's FIRST job in every run, before repairs, remakes and
any new script, also when the queue is full:** `python -m ytauto.picks open`. If a choice waits, write the oldest one as `boards/queue/<slug>.json` with `"pick_of": "<the key that picks open prints, <day>:<id>>"`,
`"clip_board": "<slug>"`, `"queue_order": 1` and the category that fits (`whatif` for a what-if). It is released before all others. His title is the subject and the promise: keep
its question, make the final title stronger if you can. His title and notes are his wish, and all other rules stay: proof, no Nizam, his name nowhere, no real danger to copy. If
strong sources can't carry it, write the nearest story they can carry and say so in the commit message; if there is none, add `"cannot": {"<key>": "<why, simple English>"}` to the choice file.
**A topic from the pool, his pick or your own choice, keeps its pool `id` as the file name and `clip_board`,** so the mail stops offering it. If `research/briefs/<id>.md` exists, read it first (leads, not proof).
No choice waiting = work as usual; never wait for him, never ask. The old choice files in `boards/` are history. **Who fills the pool:** when `picks open` says LOW, the growth
worker's next run adds 12 topics to `data/picks/pool.json` as its one improvement (WHAT IF RULES below; `found` = what YouTube really showed, never guessed; English in `title_en` and `why`).

**Every mail is a MIX (owner, same day: "not only the what if topics, also good topics", secret experiments, secret operations, "more and more").** `kind` of a pool topic: `whatif`,
`secret` (operations, spies), `experiment`, `mystery`, `escape`, `heist`, `survival`, `disaster`, or a new one. **Learned from tens of thousands of videos** (`research/TOPIC_MODEL.md`, new every Sunday, ytauto/topic_model.py): when it exists, read it before adding topics; it shows which themes beat a
channel's own normal ON TELUGU CHANNELS (owner: worldwide hits "will not click in the telugu").
**Seen on 80 Telugu channels, 27 Dec:** above normal: human body, mind and death; one real person's life; animals; mystery; crime; secrets; escapes; epics; temple secrets. Below normal: space, war, disaster,
money. So a set of 12 has at most one space or war topic, prefers INDIAN places and people, and foreign spy or heist stories need a very strong human pull. Small differences: a hint, no law. Learn the pull, never take a title from it or any channel. His marks and LESSONS.md win over it.
**His taste decides:** `picks open` prints what he wants MORE and LESS of; new topics follow the MORE ones in kind and feeling (never the same story again).
**MORE = SIMILAR, NOT THE SAME; NOTHING TWICE (owner 2026-12-27: "when i click more like suggest similar topics like that not same"; the "less like this" button is gone).** A topic is offered once only. When `picks open` prints
`ADD SIMILAR`, the growth worker's next run (before LOW) adds 3 DIFFERENT true stories with the same pull as that topic to the pool, each with `"like": "<that topic's id>"`: another person, place and event, checked on
YouTube like every other. They come first in the next mail.
When you add 12: at least 9 of the kinds that Telugu viewers click (`body`, `person`, `animal`, `mystery`; owner again 1 Jan 2027: "send more topics like this"), from 6 January also 1 epic (`epic`), at most 1 ISRO or space story and only with a mystery in it, at most 1 `whatif` unless he marked them MORE, at least 4 kinds, true stories with
documents behind them (opened files, court papers, museum pages, books). His own words (Nazi experiments, a Russian secret operation) were EXAMPLES: bring others of that kind. Tell
crimes and wars for what they were: no praise, no gore, no invented conspiracy; where experts doubt a famous version, say so. No running court case, no politics of today. Board
`category`: `history`, `heroes` or `whatif`, whichever fits. Seen on YouTube 26 Dec and already taken in Telugu: Alcatraz, D.B. Cooper, MH370, Dyatlov, Ravindra Kaushik, Operation Cactus, Tutankhamun.

**WHAT IF RULES (owner 2026-12-26).** The next new script is a `whatif`, before the local list, and this FIRST one is written even when the
queue is full, with the lowest free `queue_order`; after that about every third new script, only when there is room, never two in a row. The PROOF RULES stay: the question is imagined, the answer is not.
- **Choosing the topic (owner 2026-12-26: "don't copy the already existed topics but learn from the topics that are getting famous").** You choose, without
  asking him, and YOU invent: first the "CHECKED ON YOUTUBE" list in TOPIC_IDEAS.md; when it is empty, write 10 questions of your own, search each one, and add the
  free ones to that list. Never a fantasy that no study can answer (a pink sky). For the reasons people click, read the newest days of `research/NEW_TOPICS.md` (`ytauto/topics.py`, daily 11:30 IST: why videos get famous now, and new questions made
  from that); the list in TOPIC_IDEAS.md is only a reserve, many of its questions exist on other channels. Learn the PULL (a fear, a number, my body, my
  town), never take the question, title, story order or pictures. Search the web and YouTube for your question in Telugu and English first: if a well-watched
  video already asks it, change the question until it is ours, or take the next. A web search is not enough: on 26 Dec it missed a BBC News Telugu video with
  409,513 views, so look at YouTube's own results in both languages. Write in the commit message which pull you used and what you searched.
- The growth manager may name one of these as `timely`, or wish for a pull in `note_writer`, after comparing our own `whatif` numbers.
- Every consequence comes from an opened source (a study, a history book, a government figure). Say once, early, that this is an imagined situation; say
  "scientists estimate" for estimates; where studies disagree, say so. Never write it so that a viewer could think it is happening now.
- Tell it as a clock the viewer lives through ("first hour, first night, day 10, year 1") with one person or family we care about, not as a list of facts. The QUESTION is for everybody:
  my body, the whole world, space, survival. Never make the Telugu language or being Telugu the topic (owner 2026-12-26: "no one watches"); the narration is Telugu, that is enough.
- Beats 0-3 put the viewer inside it. The answer to the biggest question comes only near the end, and it is a surprise that is true.
- War topics: no real country as the attacker, no politics, no gore, no instructions of any kind. Past times: real daily life from inscriptions, coins and
  books, with caste, slavery and hardship told honestly.
- Pictures: AI scenes are fine here (nothing was photographed), but real photos wherever the thing exists. No realistic fake news screens or fake warnings.

**NEVER glorify the Nizams (owner 2026-12-21: "never ever glory nizam in my content, i hate them").** No video, chapter, hero shot, thumbnail or intro picture about a Nizam's wealth, jewels, palaces or greatness; no Nizam as a hero, a "richest man" or a wonder. Don't pick Nizam topics (boards/rejected/nizam.json was pulled for this). Owner, same day: "remove the nizam wherever it appears": NO Nizam at all, not even a neutral mention (say "Hyderabad State" or leave the ruler out; cite sources without the word).

**Every category gets a "why now" when one exists** (owner 2026-12-19): an anniversary this week, a news story, a
discovery, a court verdict, a film or series about it. Say it in beats 1-3 ("ఈ వారమే ..."). It's what made ThinkDeep's
Greyhounds video feel urgent.

**No multi-part videos (owner 2026-12-01) until the channel has reach:** every video is complete on its own; never
"Part 1/2", never "to be continued". A big subject gets one tight 10+ min video, not a series.

**REMOVED FOR LOW VIEWS (owner 2026-12-27: "remove the topics which you dont feel that get more views").** Salar Jung Museum, Amaravati Marbles, Khasi root bridges and the
richest-person list are in `boards/rejected/` (`salarjung`, `amaravati-marbles`, `khasi`, `richest`). Never write or release them again unless he asks. Write no new `museum`, `culture` or `richest`
script (also no Mansa Musa) unless HE picks one; this wins over the paragraph below and the TOPIC MIX rows. Fill the free places with his picks and with body, real lives, animals, mystery and epics.

These categories are the owner's explicit choice and override FINDINGS.md's "foreign topics flop" for `museum`,
`richest` and `culture`; still give every foreign topic an Indian hook in beats 0-3.

## OWNER'S STANDING RULES (2026-11-30): every video, until he changes them

- **Editing (owner 2026-12-28): no whoosh and no paper look.** No whoosh, rising swell or paper-slide sound, no page flip, no cream paper
  sheet. 
- **No proof cards (owner 2027-01-01, robot video 5:29: "remove that kind of text editing with their sound effects").** No card with the source's
  words, no highlighted line, no marker sound. Never write a `document` scene in a new script: give the line its own `shots` (an exact real photo or
  an AI still). Old scripts still hold some; the render shows a closer view of the neighbouring picture there (`build._hold_pictures`).
  Sources stay in `claims` and in the description.

1. **Length: 10+ minutes, always.** 1,300-1,500 Telugu words (owner 2026-12-18: the Kiran AI voice reads ~1.95 words/s incl. cards, 969 words rendered only 8.3 min; the writer refuses under 1,250 and warns under 1,300), 95-150 beats, 5-7 chapters (the writer refuses less).
2. **Full details of the subject.** Cover it completely: origin/legend, history, names and meanings, the people
   who run it, unusual facts, the main event minute by minute, aftermath, open mystery. Every fact sourced.
3. **Write only 5-10 AI video clip shots per video** (owner 2026-12-18 evening: "use only 5-10 AI clips, reduce the Modal GPU, focus more on editing"; was 18; 2-4 of them `hero`). Spend them on the moments that MUST move (beat 0, the biggest reveals, the ending); carry the rest with editing: real photos, maps, documents, labels, motion. The writer refuses fewer or more.
   **Clips first (owner 2026-12-18, replaces "best effort"): AI video beats publishing on schedule.** render.yml's gate
   (`ytauto/clip_status.py`) renders a board once 60% of its clips are made (owner 2026-12-20 "never trust Kaggle; use
   GitHub, Modal or anything": was 90%); otherwise it is held in `data/pending_clips/` and pending-render.yml starts it
   once Modal (or Kaggle, a bonus when it works) catches up; after 24 h (was 48) it renders with what exists. Free Kaggle time makes ~5 full-clip videos a week, so a day without a video is expected; keep the
   queue at 4+ scripts so their clips are made days ahead. Never add paid GPUs or other people's Kaggle accounts.
   **Made videos reuse their clips (owner 2026-12-18 night: "don't create new clips for the already done videos, just
   reuse them; generate new for new videos; for old videos just improve editing").** A video whose topic is in
   logs/history.json with a video_id never gets new clips: a re-render posts only its made clips (`gpu_pull.publish`)
   and the clips gate never holds it (`clip_status.gate`, `runlog.already_made`). Improve old videos with EDITING only.
   **Modal (owner 2026-12-18, his own $30/month free credit):** `.github/workflows/modalclips.yml` makes pending clips
   every 2 h on a Modal L40S (`gpu_worker/modal_clips.py`, ~97 s and ~Rs 5.5 a clip), for boards that are due (dated
   boards waiting to render) plus the NEXT queued script (owner 2026-12-20: never wait on Kaggle). It STOPS at ₹1,900 ($20.40) a month
   (`data/modal_ledger.json`, repo variable `MODAL_BUDGET_USD=20.4`, raised by the owner 2026-12-25; owner 2026-12-22 "use Modal as your wish until 15, but
   carefully, without wasting"; was $10): never raise it past ₹1,900 without the owner's explicit yes; his Modal usage
   limit is $30 with a $0.10 spend limit. **No waste:** Modal only makes clips that a video will really use (due
   boards + the NEXT queued script, never deeper into the queue), never re-makes clips of a made video, and is never
   used for model tests or experiments (the Wan2.2 tests cost $0.22-0.40 a clip); test on GitHub CPU or Kaggle.
3b. **Shorts-first growth** (owner 2026-12-16): write 4 `shorts` per board (missing ones are auto-cut around reveals);
   they go public by themselves after the full video (19:30, 21:00, next day 13:00, 16:00 IST). **Pick STORIES,
   not explanations** (first public numbers, 2026-12-23: legends and mysteries 900-1,300 views, a "how the sundial works"
   Short 98): a person, god or curse, something strange happens, and a twist or an open question at the end. Every board may set `"comment"`: one Telugu question
   the channel posts under the video (default question otherwise). Videos join their category playlist automatically.
4. **Everything else = detailed AI images + real photos; MORE real photos (owner 2026-12-18): ~40% of all shots.** `ytauto/enhance.py` tops a board up to 40% with matching Commons photos at render time (2nd shots, or replacing a beat's 2nd AI still), but pick your own first: aim for ~40-50 real archive photos (look at the contact
   sheets and set `pick`), the rest AI stills.
5. **No captions on real photos.** No `label` on a real-photo shot, no `inset.label` (the renderer drops them anyway).
6. **Every prompt detailed (10+ lines).** Write shots with structured `still` fields (and `clip` for video shots);
   `ytauto/prompts.py` expands them into the 11-line image prompt and 13-line motion prompt. See "Shot format" below.
7. **THUMBNAIL = `thumbnail_design`, the style the owner APPROVED (2026-12-22 "now they look fine, from future create this
   kind of interesting thumbnails"; `ytauto/thumb_v3.py`, schema `ThumbDesign`). REQUIRED on every new board** (the
   validator refuses a board without it). Copy the shape from `boards/2026-12-21.json` or any `boards/queue/*.json`:
   - `subject`: ONE huge realistic close-up for the left side (creature, statue head, skull, cobra, veiled statue, the key
     object), whole inside its frame, plain dark background. `subject_style`: `photo` | `creature` (aliens, spirits: bony
     cracked skull, glowing eyes; copy the alien wording from the Kailasa board) | `figure` (a mythic hero, face lost in
     shadow). If the question is about aliens, SHOW the alien. No shocked human faces/avatars, no real person's likeness.
   - `scene`: the real place as a realistic photograph, wide, calm sky on the right (the words go there).
   - `big`: the temple's/place's/hero's NAME in English, max 20 letters (`KAILASA TEMPLE`, `VAULT B`), one part yellow.
     **Temple videos: never just "<NAME> TEMPLE" (owner 2026-12-30: boring; "2000 years history of this ___ temple", "not every time, keep random similar to it").**
     `big` = a short hook, a DIFFERENT kind from the temple videos before it: its age (`400-YEAR CURSE`, `800 YEARS ON SAND`), a warning (`DO NOT OPEN`),
     a question (`WHOSE SHADOW?`), the strange thing (`HANGING PILLAR`). The age is the temple's REAL one, proven by `claims`, never a round 2,000. The
     temple's name goes in `label` (Telugu) or `tag`; `label` must work alone, the simple style drops the tag.
     Every temple video also gets `"few_words": true` in `thumbnail_design` (owner's yes 2026-12-31): only the hook, the red box and the FIRST of `photos`; outside the simple/full test.
     A mystery that is no single object (a shadow, a gap): `"scene_only": true`, and `scene` shows it big on the left half, a calm right half.
     When a free real photo shows the mystery itself, use it full size: `"scene_photo": {"search", "title_has", "caption", "crop": [x, y, width]}` (shares of the photo; the mystery left; look at it first, no recognisable people).
   - `label`: the curiosity QUESTION in the red box, Telugu mixed with English, ends in `?` (`ALIENS కట్టారా?`).
     Sensational questions are welcome, but a question only, never a false statement, and **the script must answer it**.
   - `tag` (place | century), `chips` (2 x number + words; every number proven by `claims`), `photos` (2 REAL photos:
     `search` + `title_has` = part of the exact title you saw in `python -m pipeline.archive` + an English `caption` that
     says only what the photo shows).
   - **LEARNED FROM TELUGU THUMBNAILS (owner 2026-12-27: "at least learn something from them"; 25,983 thumbnails of videos like ours on 129 Telugu
     channels, `research/THUMB_MODEL_OURS.md`).** For the pictures of every NEW script (both styles of the running test get them alike; scripts already
     written stay as they are). Small effects that go together with views, no proof of cause; the owner's word and our own tests win:
     1. **It must look like a real photograph** (1.07x, since 2025 1.15x), in ordinary light: daylight, evening sun, one lamp. **No glowing fantasy look**
        (0.89x, since 2025 0.85x): no magic glow, light beams, energy, sparks or blazing edges in `subject` and `scene`. Only an alien or spirit may keep its glowing eyes.
     2. **Temple or god story: show the temple or the god itself, big and easy to recognise** (1.10x), never only a stone, a door or a dark hall.
     3. **Natural colours** (strong colours since 2025 0.82x) and **few separate texts** (many pieces since 2025 0.83x): short `label`, short `chips`.
     4. **No fire, explosion or blood as the main thing** (0.94x), and no map (0.92x, unsure). A space story shows a real thing (the craft, the dish, the people's place)
        before planets and stars (space pictures 0.90x).
     No proven difference, so never argue with them: big or shocked face, red arrow or circle, dark scene, yellow, old photo.
   `thumbnail_text`/`thumbnail_visual` stay required as the fallback when the image quota is out. `thumbnail_variants[].text`
   become the other questions tried after 48 h on the same pictures (their `visual` is only used by the fallback).
   Never use stock/watermarked pictures. Try one without rendering: `gh workflow run thumbsample.yml -f boards="<board>"`.
   Older rule, now only the fallback: **SHOCKING thumbnail (owner 2026-12-18 "more shocking thumbnails, learn from the top ones"; study: `research/thumbs/`,
   `research/thumb_study.py`).** The renderer (`ytauto/editor.py thumbnail`) makes the thumbnail's OWN bright AI image from
   `thumbnail_visual` and draws the top channels' layout: a small white setup line + a HUGE red payoff line (white and black
   outline) across the bottom third. So write: `thumbnail_text` = `"<setup 1-3 words>|<payoff 1-3 words ending ?/!>"`
   (e.g. `"లేపాక్షి గుడిలో|గాల్లో స్తంభం?!"`, `"1000 ట్రక్కుల|తొక్కలు పారేశారు!"`); `thumbnail_visual` = ONE huge, saturated
   story moment (the impossible thing happening, a face in shock, a number of things, gold/fire/flood), subject in the
   upper two thirds, never a calm postcard; optional `thumbnail_pointer` {x, y, r} (red circle + arrow, only where your
   visual puts the detail), `thumbnail_badge` ("నిజమైన కథ"/"డాక్యుమెంటరీ"), `thumbnail_pos` "top" when the subject is low.
   **Owner 2026-12-19 "text visible to all, make everybody suspicious":** the setup line sits on a solid black strip
   (2/3 the payoff's height); without a `thumbnail_pointer`, Gemini finds the mystery detail in the picture at render
   time (`editor._auto_pointer`), circles it, adds a zoomed lens + a spotlight, and puts the text on the other half.
   So write `thumbnail_visual` with ONE clear, nameable mystery detail. Keep both text lines short (2-3 words each).
   Their winners vs flops use the SAME design: the topic + the shocking idea decide; the design is just the entry ticket.
   Older wording: **Suspicious thumbnail + title.** A question that makes people doubt and click: "శివుడే ఆ రాయిని పంపాడా?",
   "ఈ రాయి ఎక్కడి నుంచి వచ్చింది?". The visual shows the mystery object with an eerie hint (a glow, a shadow, a
   silhouette in the clouds). Beat 0-3 must raise the same question (the opening pays off the thumbnail).
8. Remotion motion engine stays the renderer.

Reference build: `research/build_kedarnath_board.py` (Kedarnath 2013, 103 beats, 23 clips, 21 real photos).

## YouTube skills (`.claude/skills/yt-*`, youtube-agent-skill, MIT; added 2026-11-27)

Eleven skills + offline Python tools. The channel's voice profile is `.claude/youtube/voice.md` (never ask for
videos). They are written for English creators, so use them as checks, and our rules in this file win on conflict
(title format, Telugu narration, no publishing by the skills). The tools only understand ENGLISH: run them on an
English gloss, then write the Telugu.
- **Phase A** (topics): rank ideas the `/yt-viral` way (multiple over each channel's own median, not raw views):
  `python3 .claude/skills/yt-viral/swipe.py <collected.json> --min 2.0` when you have collected outlier data.
- **Phase B** (script): write 5 hook options from `.claude/skills/yt-script/hooks.json` + the playbook's 4 hook types,
  score their English glosses (`python3 .claude/skills/yt-script/hookscore.py hooks.txt`), use the top one as beat 0.
- **Phase B** (packaging): lint the English half of the title against the thumbnail text, translated
  (`python3 .claude/skills/yt-package/title.py --title "<English part>" --thumb "<thumbnail text in English>"`);
  fix duplication and vagueness. Our title stays "<Telugu hook> | <English>", under 95 chars; ignore the 60-char rule
  for the Telugu half. Use `/yt-seo` for the description's English paragraph and the 15 tags.
- **On request only** (the owner asks in a chat): `/yt-retention` (his retention CSV export), `/yt-audit`,
  `/yt-comment`, `/yt-shorts`, `/yt-plan`, `/yt-chapters`, `/yt-edit`.

## Read before writing (owner's request, 2026-11-26)

- **`research/SCRIPT_PLAYBOOK.md`**: how the top Telugu deep-dive videos hook, escalate and end. Use the
  patterns; write an ORIGINAL script on our own topic. Never copy, translate or retell a reference video.
- **`research/thumbs/FINDINGS.md`**: what makes their thumbnails get clicked (one huge story scene, 2-line
  Telugu text with a red/yellow payoff line, a pointer on the key detail, Indian stakes and a number) and
  what flops (foreign or abstract topics, infographics, self-help).
- Every video is full-length (owner, 2026-11-30): 10-13 min = 1,300-1,500 Telugu words for the Kiran voice (~1.95 words/s incl. cards, measured 2026-12-18).

## 0. Setup (the container is fresh every run)

```bash
git pull --rebase || true
which ffmpeg || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg fonts-noto-core)
fc-list | grep -qi "Noto Sans Telugu" || sudo apt-get install -y -qq fonts-noto-core
pip install -q -r requirements.txt
mkdir -p ~/.claude/youtube && cp .claude/youtube/voice.md ~/.claude/youtube/voice.md   # channel voice for the yt-* skills
```

Council keys (optional, each member is skipped without its key): `NVIDIA_API_KEY` (Kimi + Mistral), `GEMINI_API_KEY`,
`GROQ_API_KEY`, `OPENROUTER_API_KEY`. `python -m ytauto.trends` uses the YouTube keys for the India trending chart.

The keys come from the routine's environment: `CF_ACCOUNT_ID`, `CF_API_TOKEN`, `HF_TOKEN`,
`PEXELS_API_KEY`, `PIXABAY_API_KEY`, `YOUTUBE_CLIENT_SECRET` (the JSON text of the Google OAuth client
file), and `YOUTUBE_REFRESH_TOKEN`. A missing image or video key is not fatal, because the code falls
back to free Wikimedia photos. Missing YouTube keys make Stage 2 fail at the publish step.

If `logs/history.json` already has an entry for today (IST) with a `video_id`, stop here. Today's video is done.

## 1. Research (Stage 1)

```bash
python -m ytauto.research        # outliers on the reference channels, opening hooks, topics already covered
```
- Read the outlier titles (what gets far above a channel's median), the opening hooks and the
  "ALREADY COVERED" list. If yt-dlp is blocked, the cached `data/research.json` is used; also run a
  web search for what is trending in science, space, history, mystery and Indian investigations this week.
- Pick ONE topic: a mystery, space/science, history, engineering or investigative story with a
  strong curiosity gap and well-documented facts. It must not be in `logs/history.json`, and it must not
  repeat a reference channel's exact recent video (take a fresh angle or a neighbouring story).

## PROOF RULES (owner 2026-12-01: "search for strong proofs"), enforced by `ytauto/writer.py`

Every board has a `claims` proof table (15+ rows): every number, date, name, record, "first/largest/richest",
quote and mystery the narration states, with `beats`, `status` and the `sources` that PROVE it (+ `quote`: the exact
sentence from the strongest source). The writer REFUSES the board when:
- a `fact` / `disputed` / `debunked` claim has no **STRONG** source, or fewer than **2 independent** non-weak sites.
  STRONG = government/heritage bodies (ASI, UNESCO, .gov/.gov.in/.nic.in), museums' own catalogue pages, universities
  (.edu/.ac.in), peer-reviewed journals (doi.org, JSTOR, Springer...), scholarly books (archive.org, Google Books
  with page), critical-edition texts (BORI; Ganguli on sacred-texts.com for the Mahabharata), Britannica, TIME/Forbes
  for rich lists. MEDIUM = reputed news (The Hindu, BBC, Indian Express...): fine as the 2nd source.
  WEAK = Wikipedia, blogs, Quora, YouTube, social media, temple-tourism and astrology sites: **leads only**. Open the
  Wikipedia footnote and cite THAT original source instead.
- a `legend` is told as fact: its beats must say "అని నమ్మకం" / "అంటారు" / "కథ ప్రకారం"; and even a legend needs a strong
  or news source that records the belief.
- a beat has a `callout` stat card that no claim covers.

**Before committing a board run `python research/quote_check.py <slug>`** (2026-12-24): it looks for every `quote` on its cited pages, PDFs
and archive.org books. Anything marked CHECK is read by hand; a `quote` is one passage copied from ONE page, never lines joined from
several pages, and a page nobody opened is never cited.
It also checks every `document` / news card: those lines are on screen as the source's own words, so they are copied, never reworded.
**Same name, other place:** many temples share a name (Commons' "Sangam sangameswaramTemple.jpg" is in Srikakulam, not Nandyal). Before a photo
`search` is used, open the contact sheet and the photo's own page; no photo of THIS place = the river, the hills or an AI still, never a namesake.

**Different photos, from the story's own year (2026-12-30):** the 1971 bank video named one modern Delhi street 15 times; each time it was used up another photo took its place (palm leaves, tree roots) and the video failed its checks twice. Name a different exact file for every photo shot, also for the `search` behind a `footage` shot. For a story after about 1850 search Commons with the year first ("Delhi 1971" gave ten real street photos from that very year). In a picture prompt never write "ring", "crown" or "inscribed" for something else than a planet's ring, a European crown or readable letters: describe the shape.

**Facts that age (2026-12-30):** a line that says "still", "now", "today", "nobody yet" or names a living company, prize, court case, planned launch or record can turn false while the script waits.
Search this month's news for each such line when you write it AND again when you touch the script. Found that day in one waiting script: "the East India Company name lives on in a London shop", while the
shop's company had been wound up in October 2025 (London Gazette). Say what was true at a named date instead of "now". A date in a search summary is not proof either: open the page and read its own date.

How to research: fetch the source page yourself and copy the exact sentence into `quote`; never cite a page you didn't
open. If strong proof isn't found, CUT the claim or mark it `disputed` / `legend` and say so on screen. When a popular
"mystery" has a known explanation (e.g. the Konark magnet story, "floating" bricks = light porous bricks), the video
gives the explanation: mark it `debunked` and keep the twist honest. Money figures are estimates: say who estimated
them and how. The description's last paragraph lists the 3-5 strongest sources.

## 2. Facts

```bash
python -m ytauto.research facts "Exact Wikipedia Title" "Another Title"
```
Use **only** facts from these sources (plus pages you fetched yourself and list in `sources`).
Never invent numbers, names, dates or quotes. If a fact isn't in a source, leave it out.

## 3. Write `output/storyboard.json`

The schema is `python -m ytauto.writer --schema`. Required fields:
`topic` (short English, the dedupe key), `angle`, `title`, `thumbnail_text`, `thumbnail_visual`,
`description` (exactly 3 paragraphs), `tags` (15), `chapters` (4–6), `sources` (≥1), and `beats`.

**Script**
- Spoken Telugu (వాడుక భాష), not bookish Telugu, in Telugu script. Keep common English technical words the
  way Telugu YouTubers say them, written in Telugu script (మిసైల్, శాటిలైట్, నాసా). Talk to the viewer.
  **Sentences of 7–11 words**, zero filler, and dramatic punctuation for pauses: `...` before a reveal,
  `,` for breath, `?` for questions.
- **Modern Telugu, not pure Telugu (owner 2026-12-21 "don't keep all words Telugu; use modern Telugu mixed with a few
  English words, only if needed").** Write the way people in Hyderabad/Vijayawada talk today: Telugu sentences with the
  odd English word that everyone actually says in English (ప్లాన్, సీక్రెట్, మిషన్, టెక్నాలజీ, సైంటిస్ట్స్,
  రీసెర్చ్, ప్రూఫ్, టైమ్, రిస్క్, ఫైనల్‌గా, ఎగ్జాక్ట్‌గా, టోటల్‌గా, సింపుల్‌గా), written in Telugu script. Never a
  pure-Telugu word nobody says any more (శాస్త్రవేత్తలు, ప్రణాళిక, సాంకేతికత, పరిశోధన, ప్రయోగం...). But FEW: about one
  English word every 2-3 lines, only where it's the natural word; the sentence stays Telugu (no Tanglish, no whole
  English phrases). `ytauto/writer.py` (OLD_WORDS) warns on the old words. research/SPOKEN_TELUGU.md rule 7.
- **Sound like a person, not a textbook (owner 2026-12-19 "more perfect slang"): follow `research/SPOKEN_TELUGU.md`.**
  Measured vs ThinkDeep: our lines had `...` on 95% of beats (theirs ~0), 26 "అంటారు/చెబుతారు" hedges (theirs 2), no
  spoken punch phrases. So: `...` on at most 1 beat in 3 (reveals and turns only; `,` elsewhere), proven facts said
  flatly, each legend hedged once, 8-15 punch phrases from its bank (లెక్క తప్పింది, కథ అడ్డం తిరిగింది, చుక్కలు
  చూపించారు...), spoken words instead of newspaper words, every big number followed by "అంటే..." in a picture the viewer
  knows. Open on a named person at an exact date/place/moment when the story has one. `ytauto/writer.py` warns on all of it.
- **Nobody may be able to tell a machine wrote it (owner 2026-12-19).** `research/SPOKEN_TELUGU.md` "Never sound like
  AI": vary line openers, '!' on at most 1 line in 4, rhetorical '?' on at most 1 in 5, no pet words (అసలు, రహస్యం,
  మీకు తెలుసా), short 3-5-word punch sentences mixed with long ones, local comparisons (a Hyderabad bus, a ₹10 note,
  a coconut). The writer warns on each (`ai_tells`). Then ask the council, in Telugu: `python -m ytauto.council
  critique --board <board>` with the brief "mark every line that sounds translated, bookish or machine-written and
  give the way a Telugu friend would say it"; take Gemini's Telugu fixes. Read the whole script aloud in your head as
  a Hyderabad 25-year-old telling a friend: any line he wouldn't say, rewrite.
- Numbers, years and acronyms: write them **phonetically in Telugu script** the way they're spoken
  (నైంటీన్ సిక్స్టీలలో, ఎస్ ఆర్ సెవెంటీ వన్, మాక్ త్రీ పాయింట్ టూ, ఎయిటీ ఫైవ్ థౌజండ్ అడుగులు). Digits and Latin
  acronyms are also auto-converted before TTS as a safety net (`ytauto/audio.py: normalize`), but phonetic text
  gives you control over how it's said. Callout cards (below) are where digits belong.
- Every beat also gets `narration_roman`: the SAME line in English letters, the way it's spoken
  ("Kaani veyyi ella naati aa aalayam... chekku chedaraledu!"). The owner records the narration himself and reads this
  version in the recorder (`python -m ytauto.recorder`); it's display-only.
- **1,300–1,500 Telugu words in total** (the Kiran voice runs ~1.95 words/s incl. chapter cards, so this lands at 11–13 min). Never shorter.
- **Opening = Promise + Proof + Path (0:00-0:25)**, owner-approved 2026-11-28. YouTube demotes videos whose opening
  doesn't pay off the title/thumbnail:
  - 0:00-0:05 (beat 0): a visual pattern interrupt that shows the EXACT mystery on the thumbnail. Make it a hero clip
    (`"video": true` on its first shot). No greeting, no channel name, no logo in the beats themselves.
  - **The opening (owner 2026-12-23, "more views": the story starts at once):** no intro before beat 0. The first ~13 s
    (beats 0-3) ARE the hook: open on the strangest moment, promise the answer, no greeting. No logo break since 2026-12-29 (`config.json` intro.enabled false: Kailasa lost 83 -> 64 % around it); when it is on, the renderer plays a 2.5 s
    channel logo by itself (`build._hook_end`: the hard cut or chapter card nearest 13 s) and the story goes on. Nothing to
    write for it; `"intro": false` turns it off. The old 9 s topic montage is still there (config.json intro.montage
    "channel"). Every timestamp (chapters, Shorts, QA) follows it (`motion_engine._scene_starts`).
    The times below count from beat 0.
  - **0:20-1:30 is where viewers leave** (Konark, measured 2026-12-24: 91% at the start, 53% at 1:07, then almost flat). No
    directions, districts, dynasties, reign years, name meanings or "we have records and reports" there: each line there
    must raise a question or move the story. Tell those facts later, when the viewer wants them (`writer.opening_leaks`).
    Second look 2026-12-25: 95% at 7 s, 74% at 20 s, 64% at 34 s, 50% at 68 s, so this holds from 0:13, right after the hook. Also no news,
    no funding figures and no "first let us look at the place": turn a needed fact into a clue ("ఈ ఊరి పేరులోనే ఒక క్లూ ఉంది").
    No news with a date that can pass before the video goes out.
  - **Humble and warm (owner 2026-12-24 "at starting keep the script very interesting and sound humble"):** beat 0 = the strangest TRUE
    moment, told simply; then in beats 1-6 one line that takes the viewer along like a friend, different in every video ("రండి, మీతో కలిసి
    నేనూ తెలుసుకుంటాను", "నమ్మడం కష్టమే... రండి", "భక్తుల నమ్మకాన్ని గౌరవిస్తూనే, ఒక చిన్న ప్రశ్న"). No boasting, no lecture, no "we will
    prove". Never again "ఇది కట్టుకథ కాదు": it stood in 9 of 13 scripts. The writer warns on both.
  - 0:05-0:15: the specific curiosity promise ("ఆ గుడి ఎలా నిలబడిందో... ఈ వీడియో చివర్లో తెలుస్తుంది").
  - 0:10-0:35: the story MOVES on, in ONE thread (six curves, 2 Jan 2027: viewers leave fastest at 14-30 s. Worst lines: Gandikota jumping from diamonds to guns
    to idols, Matsya's name and metres, Kailasa's district. Steadiest: Sangameswaram and Voyager, which stay with one question; a reading, not proved). Proof here is SILENT: a real archive photo as `inset`, never a proof card. No spoken
    source, book, paper or website before ~0:35 (`writer.opening_source_talk` warns): name it later, where the viewer starts to doubt. "అట" or a
    short "టైమ్ మేగజైన్ మాట" at the end of a line keeps a claim honest. Then one line on the twist ahead.
- **Proof by beat 3, a graphic at least every 20 beats** (critic T5/T8; no proof cards since 2027-01-01): put a real photo
  `inset` in beats 1-3 (before ~18 s of narration), then a map/checklist/split at least every 20 beats. `ytauto/writer.py` warns on both.
- Body: 4–5 chapters that escalate. Each chapter OPENS on a mini-question ("కానీ అసలు ట్విస్ట్ ఇక్కడే...") and ENDS on a
  concrete payoff + the next cliffhanger, so the middle never sags. The biggest reveal comes at about 75%.
- Ending: resolve the main question, leave one open mystery, one closing thought, then ONE identity-based subscribe
  line ("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం సబ్‌స్క్రైబ్ చేసుకోండి"), never "like, share, subscribe". Single-part videos
  only (owner, 2026-11-28): no "Episode 2", no series promises.
- **Mid-video request in EVERY video (owner 2026-12-23, replaces "never ask to subscribe mid-video"):** a warm, humble ask
  about halfway, right after a payoff: like + subscribe, "join our family", comment ("I read every comment"), the fields of
  knowledge we cover, all sources in the description. It never mentions image or video credits. Do not write it by hand:
  when the script is final and BEFORE committing the board, run `python -m ytauto.cta boards/<file>.json` (`--before N`
  picks the beat). `python -m ytauto.writer` says INVALID without it. Leave 65 words / 3 beats of room.
  **Right after the ask (owner 2026-12-25): "share it in your WhatsApp status and other stories, our people should know our real history and not
  forget their roots"**, over a real banyan and its roots. The same tool adds it, also to a script that has only the old ask.
- **Hero clips:** give a `clip` to only 5-10 AI shots (owner 2026-12-18 evening: 5-10 per video, was 18; owner, 2026-11-28: the college A6000 makes
  them, `gpu_worker/`), spread through the whole video, and ALSO `"hero": true` on the 2-4 most important of them
  (beat 0 + the biggest reveals + the ending). When the college GPU is offline, only the `hero` ones are animated on the
  free cloud GPUs. The shot's AI image is animated into a real video clip (`ytauto/clips.py`). Pick shots with clear motion in the words (water rushing, a crowd
  running, a door opening). If no clip can be made, the shot stays an animated photo, so it never breaks the render.
- **Shot format (owner 2026-11-30, every video):** write `still` fields, never a one-line prompt:
  `{"still": {"subject", "moment", "people", "setting", "weather", "light", "camera", "grade", "details", "avoid"},
  "clip": {"t0", "t1", "t2", "camera", "physics", "sound"}, "hero"?, "label"?, "motion"}`. `clip` = this shot is a
  video clip (its `t0`/`t1`/`t2` = what happens in 0-1 s / 1-2.5 s / 2.5-3.5 s, EXACTLY what the narration says, e.g.
  "the flood hits the boulder and splits into two streams, one LEFT and one RIGHT of the temple"). `people` names age
  and Indian clothing (dhoti, saree, tilak, sindoor, uniforms) or "no people visible"; `setting` names the
  architecture style and region; `avoid` lists shot-specific mistakes. The writer expands them (ytauto/prompts.py) and
  refuses short prompts. Real photo shot: `{"search": "...", "pick": N, "motion": ...}` with no label.
  Best: name the exact Commons file you looked at, `"search": "File:Name.jpg", "pick": 1` (no search server, never swapped).
  Upright or square photos work this way too (statues, portraits): shown whole over a blurred copy, or `"File:Name.jpg#12"`
  = a wide close-up cut starting 12% down. One photo may give several different close-ups. Look at each cut first.
  Licence of a Commons photo: public domain, CC0, CC BY or CC BY-SA (ISRO: GODL). GFDL, FAL, "No restrictions", NC and ND are refused and the
  line would show some other picture (2027-01-01); the script gate checks this. Same name is not same thing: "SLV-3-construction.jpg" is an American rocket.
  Small old paintings and photos (from 500 x 440 px) work when named exactly: they are shown framed, never blown up. Smaller
  ones are refused (the line would show another picture). Cuts of one photo must differ: #0, #15, #30, #45 (small photos: up to #25).
  **Check every script before its render (2027-01-01):** `python tools/photo_check.py --sheet out boards/queue/<name>.json` shows which
  photo each line really gets; it must report 0 missing and 0 without any picture. Then look at `out/<name>.jpg`.
  A vague search without a pick ("gold crown jewels India museum") can show the wrong place: do not write those.
  **One small movement per clip (2026-12-23):** t0, t1 and t2 stay in ONE scene with the same objects; move only light,
  dust, mist, cloth, a hand or a slow camera. Never ask for time-lapse, building, collapsing, transforming, appearing or
  a camera that travels to a new place: 13 of 37 clips broke that way. `ytauto/clip_judge.py` drops broken clips.
  Keep the `setting` of a clip shot under 190 letters: a long list of carvings gives a grid pattern.
  **No comparisons in a prompt (2026-12-26):** "umbrella-shaped plume" gave a real umbrella in space; describe the shape itself. "Shiva linga" alone became a pot:
  write "one smooth solid upright pillar, straight sides, rounded dome top, on a low round stone base", and pots, jars, lids in `avoid`. A clip in the dark
  (space, night, cave) says that the light stays steady to the end, or it fades to black in 2 seconds.
  **Words the picture model gets wrong (looked at 253 stills, 2026-12-27):** "deity figures" / "statues" became Buddhas (write "crowned four-armed Hindu god", `avoid` Buddha);
  a mace lying alone became a wheel, then a dumbbell (show it only in a warrior's hand); "exploded diagram" floated in the air; a 1652 European wore a 1930s coat (show his hands or
  the object); "@hero held up by goddesses" drew the hero twice (each character once, on the ground). premake.yml puts all stills on overview pages (artifact `stills-overview`): look at them before the render.
  **What this small clip model can do (looked at 60+ clips, 2026-12-26):** good = empty places, water, mist, lamps, one object, one or two people as dark
  silhouettes or small and from behind. Broken = a hero's face or body up close, animals, gods in a row, palaces, crowds at work, bows being drawn. Those moments
  are a `still` without `clip`. Naming a city or palace in `moment` makes it appear (Indraprastha came with minarets). Use `clip_from: "still"`: `text` clips drifted most.
- **How each clip starts: `clip_from` (owner 2026-12-13, mixed mode).** Set it on every `clip` shot:
  - `"text"` (default): text-to-video from the motion prompt. Use for BIG ACTION where the motion matters more than
    exact looks: floods, crowds running, battles, storms, fire.
  - `"still"`: image+text. The AI still is made first and the clip starts on it. Use when the LOOK must be right:
    the exact temple/place (with a `characters` photo ref), a recurring `@character`, a specific object or statue.
  - `"photo"`: image+text from a REAL archive photo: `{"search", "pick", "still", "clip", "clip_from": "photo"}` (no
    `prompt`; `still` describes what is in the photo, `clip` says how it moves: slow camera push, drifting mist,
    flickering lamps, moving clouds; never make the building move). Places, temples, objects and art ONLY, **never a
    photo of a real person**. Pick a sharp, wide, landscape photo on the contact sheet.
  - Aim for about 1/3 each. Image+text clips move less, so give them gentle camera moves, not big physical action.
- **Real video footage (owner 2026-12-19 "add real video also", 2026-12-20 "add more"): 10-15 `footage` shots per video**, besides the AI clips.
  `{"footage": "<English query>", "footage_pick": N, "search": "<fallback photo>", "motion": ...}` plays a REAL,
  free-licensed clip (Wikimedia Commons first, then Pixabay; Pexels is off, owner 2026-12-20: no API keys any more; `ytauto/footage.py`, credited in the
  description). List the candidates with `python -m ytauto.footage "<query>"` and pick by number; stock results need
  every query word in their tags, so name the place ("varanasi ganges", "konark", "himalaya snow", "india village
  farmer", "diya lamp"). Use them for establishing shots of the REAL place, today's life around it, nature, weather and
  rituals: the moments where real beats AI. Never footage of a person the story is about, never another place passed
  off as this one (no Nepal/Japan temples for an Indian temple), never news channels' or YouTubers' footage. No
  `label` on them (real media). **No exact clip = a RELATED real clip** (owner 2026-12-19 "take some random related
  video"): shorter queries, then broad Indian b-roll matched to the line (temple, river, forest, monsoon, village,
  fort, lamps, sunrise...; `footage.related_queries`). Nothing at all = the `search` photo, so it never breaks a render.
  ThinkDeep's own real footage is a framed news clip over a blurred picture; ours plays full-screen.
  **Auto top-up (owner 2026-12-20 "include real or related videos"):** at render time `enhance.footage_shots` turns
  real-photo shots into footage until the video has 10 (`FOOTAGE_MIN`; owner 2026-12-20 "add more real videos"), one per ~4 beats, chapter openings first,
  only where a clip exists right now; related fallback there is nature/weather/daily life only, never another
  building. Stock montages are cut to their longest single shot (PySceneDetect). Your own footage shots still come first.
- **Shorts:** set top-level `"shorts": [{"from": <beat>, "to": <beat>, "title": "<Telugu hook | English>"}, ...]`, 2 of
  them, each 35-50 s of narration: a self-contained mini-story that opens on its own hook and whose last line loops back
  into its first line. They're cut from the finished video in the cloud (`ytauto/shorts.py`).
- **Thumbnails (suspicious, owner rule 7):** give `"thumbnail_variants": [{"text": ..., "visual": ...}, {"text": ..., "visual": ...}]` (2 extra
  ideas besides `thumbnail_text`/`thumbnail_visual`, each a DIFFERENT angle: a number, a face/emotion, the object). After
  48 h the analytics job swaps in the next one if the click-through rate is low.

**Storyboard: 95–150 beats, each 9–14 words (4–7 s spoken), 5-7 chapters.** The default engine is `motion`
(`config.json` → `"engine"`): a Remotion 2.5D documentary (`motion/`, design notes in `motion/MOTION_DESIGN.md`).
Every beat becomes one scene; a chapter change inserts a 1.2 s chapter card automatically.

*AI-scene-first (about 70% of beats): show the STORY, not a museum photo of the object.*
This is how ThinkDeep works (measured 2026-11-25, `research/analyze_ref.py`): about 90% of their frames are cinematic
AI scenes of people doing what the narration says, with recurring characters, big keyword labels and something
changing on screen every 2-3 s.
- Top-level `characters`: `{"pilot": "1960s USAF test pilot, square jaw, short dark hair, orange pressure suit, white
  helmet"}`. Write the look ONCE, then use `@pilot` in prompts. FLUX.2 [klein] gets that character's reference portrait,
  so the face stays the same. Max 3 characters per video, and never a real living person's face. Use a role ("a CIA
  officer") with period clothes; real people appear only in archive insets.
- `shots`: 1-3 per beat (2 on most beats, so shots last 2.5-4 s). They split the beat's narration evenly, and each cut
  lands on a word. Each shot: `{"prompt": ..., "motion": zoom_in|zoom_out|pan_left|pan_right, "label"?, "quote"?, "inset"?}`.
  - `prompt` (legacy; use `still` instead): the STILL image prompt, **10+ lines, max ~1,700 chars** (owner's rule 2026-11-30, same detail as
    `video_prompt`): SUBJECT, MOMENT (what the narration says, frozen at its most dramatic instant), PEOPLE (age, face,
    Indian clothing: dhoti, saree, tilak, sindoor), SETTING (architecture, region), WEATHER, LIGHT, CAMERA (lens, angle,
    composition), COLOUR GRADE, DETAILS (textures, props), STYLE, AVOID. For a `video: true` shot it is the clip's first
    frame, so it shows the 0.0 s state of the `video_prompt`. Template: `sp()` in `research/build_kedarnath_board.py`.
    The old one-line form was e.g. `"@pilot gripping the throttle, red
    warning lights flashing across his visor, cramped 1960s cockpit, extreme close-up, night"`. Show what the words
    SAY: the emotion, the moment, the place. Mix wide establishing, medium and close-up shots. For an object, try a
    showcase: `"SR-71 Blackbird on a glowing circular display platform in a dark studio, blue rim light"`.
  - `label`: a BIG 1-3 word UPPERCASE keyword (`"MACH 3.2"`, `"PROTOTYPE"`). Use it on 1 beat in 3, never two in a row.
    **On-screen text (owner 2026-12-19): important words in ENGLISH, written ON the picture** (ThinkDeep: VANISHED,
    HIT LIST: NO. 1, 60 COMMANDOS, ONE BOAT, 38 LIVES LOST, SHADNAGAR | TELANGANA). About half of them get
    `label_te`, the Telugu meaning shown small under it (`"label": "HIT LIST", "label_te": "చంపాల్సిన వాళ్ల జాబితా"`);
    the rest stay English only (names, places, numbers: `"K. S. VYAS"`, `"1984"`, `"24 WHEELS"`). Text never sits on a
    blank screen: chapter cards show the chapter's own picture, document/checklist cards sit on the nearby picture
    (`motion/pipeline/build.py`), and every AI picture carries a tiny "REPRESENTATIONAL" tag like ThinkDeep's. The
    line in English letters (`narration_roman`) shows at the bottom on every 3rd beat and every reveal, the spoken
    word on a yellow block (`config.json` captions.roman), so write `narration_roman` cleanly: it is on screen now.
  - `cue` (2nd/3rd shot of a beat, 2026-12-20): the Telugu word of this beat's `narration` that the shot SHOWS (as
    written, a prefix is fine). The cut lands 0.2 s before that word is spoken, so the picture changes WITH the word
    (B-Script, CHI 2019: expert editors start b-roll on the word it illustrates). Set it whenever the shot shows a
    named thing in the line (the chariot, the skeletons, the king); leave it out and the cut falls back to the pause
    nearest the even split. The writer warns when the word isn't in the line.
  - `quote`: an on-screen quote card. Use only a real, sourced quote.
  - `inset`: `{"search": "Francis Gary Powers", "pick": 2, "label": "REAL PHOTO, 1960"}`, a real archive photo that
    pops in as evidence over the AI scene. Use one every 4-6 beats for the key real people, documents and objects. Pick it
    from the contact sheet: `cd motion && python -m pipeline.archive "<search>"`.
    For temple, deity and mythology stories try `--source met --source artic --source cleveland` (also searched by default): The Met, the Art Institute of Chicago and the Cleveland Museum of Art give
    public-domain (CC0) Indian sculpture, temple art and miniature paintings ("Shiva Nataraja", "Vishnu", "Chola bronze").
- Keep `search` (+ `pick`) on every shot beat: it's the fallback photo when the free image quota runs out.
- `era: "archival"` gives shots the film-grain look (pre-1990 stories).
- Budget: the college A6000 makes ONLY the video clips (owner 2026-11-30). Stills come from the free tiers: Z-Image on HF
  (ZIMAGE_MAX 40/video), then Cloudflare (~150 a day); when both run out a shot falls back to the beat's archive photo. Images are cached, so QA re-renders cost nothing.

*Plain photo beats* (no `shots`): a real archive photo for `search`/`pick`, with Depth-Anything parallax. Use them when
the real photo IS the point.

*Graphic scenes: set `scene` instead of shots. Use one at least every 20 beats, never two of the same type in a row.*
- `{"type": "map", "map": {"pins": [{"lonlat": [lon, lat], "label": "Kadena", "at": 0.3}], "routes": [{"from": [lon, lat],
  "to": [lon, lat], "at": 0.8, "color": "#38BDF8", "dashed": true}], "focus": [[lon, lat], [lon, lat]]}}`: real
  geography with great-circle routes. `at` is seconds from the scene start: time it to the words. Coordinates must be real.
  Get them with `python -m ytauto.geo "<place>, <district>, <state>"` (OpenStreetMap; India only unless `--world`). It
  prints the top 3 matches: CHECK the state/country in the name (a bare "Kedarnath Temple" matches Nepal and Gujarat).
- **NOT ANY MORE (owner 2027-01-01, no proof cards); kept only to read old scripts:** `{"type": "document", "fact": {"title": ..., "source": "Wikipedia, '<page>' (CC BY-SA 4.0)", "headline": "<3-5 words>",
  "paragraphs": ["<verbatim source sentences>", ...], "highlight": ["<the one sentence the line is about>"]}}`: a fact
  sheet with highlighter sweeps. Quote the source **verbatim**; this is the "here's the evidence" beat.
  **News clipping (2026-12-20, James Jani's "internet sequences"):** for the "why now" peg in beats 1-3, add
  `"style": "news", "outlet": "The Hindu", "date": "18 Dec 2026"` to the `fact`; `title` = the report's headline
  VERBATIM, `paragraphs` = its lead sentence(s) verbatim, `source` = the article URL. It renders as a plain typeset
  clipping (outlet name, date, headline, lead, source line; never the outlet's logo) with the key line highlighted.
  Only a report you opened yourself; the claim goes in `claims` like any other.
- `{"type": "checklist", "checklist": {"title": "...", "items": [{"text": "32 విమానాలు", "ok": true, "at": 0.8}, ...]}}`:
  2–4 ticks or crosses timed to the narration (Telugu speaks ~1.56 words/s).
- `{"type": "split", "split": {"left": {"search": "...", "label": "U-2"}, "right": {"search": "...", "label": "SR-71"}}}`:
  a then/now or slow/fast comparison.

*On every beat:*
- No burned-in subtitles (`config.json` → `captions.burn_in: false`); the references use none.
- `badge`/`callout` show only on graphic and plain photo scenes. On shot beats, use the shot `label` instead.
- `reveal: true` on the 2–4 biggest reveals (adds a bass hit).
- `chapter`: index into `chapters` (0 = hook). Indexes never go backwards.

The `classic` engine (`--engine classic`, FFmpeg Ken Burns with AI images) still works. It needs
`visual_type` ai_image/stock_video/ai_video and is quota-limited.

**Publishing**
- `title`: `"<Telugu curiosity-gap hook ending in ! or ?> | <short English title>"`, under 95 characters.
- `thumbnail_text`: 2–3 shocking Telugu words. `thumbnail_visual`: one bold, high-contrast focal subject.
- `description`: two Telugu paragraphs, then one English summary paragraph, all keyword-rich. The code appends
  chapters with timestamps, sources, credits and the AI disclosure.

Validate, and fix until it passes:
```bash
python -m ytauto.writer output/storyboard.json
```

## 4. Build and publish (Stage 2)

```bash
python -m ytauto.main --storyboard output/storyboard.json
```
With the motion engine it renders the scenes through Remotion (30 fps), normalises loudness to -14 LUFS and
makes a cut-out thumbnail (rembg). Then, as with the classic engine: this normalizes numbers/acronyms for Telugu TTS (no digit or acronym ever reaches a voice), narrates with
the zero-shot cloned narrator (IndicF5, then F5-TTS, on ZeroGPU) when `assets/voice_ref/` holds a consented
reference, otherwise edge-tts te-IN-MohanNeural (male) with question/reveal prosody. Cloning is all-or-nothing, so one voice
covers the whole video. Then: studio vocal master, the $0 visuals (Cloudflare FLUX, HF FLUX backup;
Pexels/Pixabay b-roll; ZeroGPU Wan 2.2 for ai_video beats with a hard 90 s limit; no Wikimedia while
Cloudflare is configured), 3.5–5 s shots with callout and chapter cards, a warm piano bed (-21 dB in
pauses, ducked to -30 dB under the voice) and soft SFX. It renders 1080p30 H.264 + AAC 192k, runs the ffprobe checks (it never uploads a 0-byte file, a file
without audio or one shorter than 45 s), uploads with the synthetic-content disclosure, and schedules for
19:30 IST. Exit code 0 means scheduled or published; 1 means failed (see `logs/run_YYYYMMDD.json` → `errors`).

### 4b. QA loop: mandatory, up to 3 iterations

Every render runs `ytauto/qa.py` before upload. Exit code **2** means QA failed and nothing was uploaded.
After every render (pass or fail):
1. **Look** at `output/qa/qa_frame_1.png` … `qa_frame_6.png` and `output/qa/spectrogram.png` (open the images),
   and read `output/qa/report.json`.
2. **Judge against the references:** ThinkDeep's dark documentary polish (consistent moody grade, a clear
   subject in every frame, bold readable callouts, no generic or wrong-looking subject) and LifeOrama's
   storytelling warmth (calm and intriguing, music present but never over the voice, unhurried but tight).
   Check: a wrong or off-topic image, a muddy or too-bright frame, an unreadable or clipped callout,
   caption collisions, music too loud or inaudible (`voice_over_music_db` between 13 and 30 dB; the louder Krishna-flute bed sits near 14-15),
   loudness outside -15..-13 LUFS, robotic delivery (flat with no `?`/`,` rhythm, or stop-start with `...` on every line).
3. **Fix the cause**, not the symptom: rewrite the beat's `visual` prompt (describe shapes, lighting,
   era), split long sentences, add `...` before reveals, adjust `config.json` audio levels, or fix code.
4. Re-run Stage 2. **Stop after 3 iterations**, or as soon as every check passes and the frames hold up.
   If iteration 3 still fails, keep the best render, don't upload, and record why in the run log.

- **Failed before `publish`:** read the error. Fix the storyboard if it's a content problem and rerun once.
- **Failed at `publish`** (quota/auth): don't retry in a loop. The rendered files are in `output/`. If `gh`
  is available, attach them to a release:
  `gh release create "video-$(date +%Y%m%d)" output/final_video.mp4 output/thumbnail.jpg output/description.txt output/storyboard.json --title "Unpublished $(date +%F)" --notes "Upload failed; see logs/"`

## 5. Commit the logs

```bash
git add logs/ data/research.json
git commit -m "chore(daily): $(date +%F) video log" || true
git push || git push origin HEAD:claude/daily-logs
```
Never commit `output/`, `work/` or `.env`.

## Narrator voice

Only clone a voice we have the right to use (the owner's own recording or a narrator who agreed),
prepared once with `python -m ytauto.voice_cloner prepare --source … --transcript … --consent …`.
**Never** take a reference from another creator's videos, LifeOrama and ThinkDeep included. Match their
storytelling style through the script and the edit, never by copying a voice.

## Network domains the routine must allow

api.cloudflare.com, huggingface.co, router.huggingface.co, *.hf.space, api.pexels.com, pixabay.com,
*.pexels.com, *.pixabay.com, commons.wikimedia.org, upload.wikimedia.org, en.wikipedia.org,
speech.platform.bing.com (edge-tts), www.youtube.com, *.googlevideo.com (yt-dlp), www.googleapis.com,
oauth2.googleapis.com, pypi.org, files.pythonhosted.org, github.com, trends.google.com, news.google.com,
wikimedia.org, te.wikipedia.org, nominatim.openstreetmap.org, collectionapi.metmuseum.org, api.artic.edu, www.artic.edu, openaccess-api.clevelandart.org, openaccess-cdn.clevelandart.org,
integrate.api.nvidia.com, generativelanguage.googleapis.com, api.groq.com, openrouter.ai.
