# Thumbnail study (2026-11-26)

Source: the 24 most-viewed and 12 least-viewed long videos (>= 4 min) of ThinkDeep (median 176k)
and LifeOrama (median 102k). Contact sheets: `*_top.jpg`, `*_bottom.jpg` (views and x-median shown top-left).

## What the winners share (ThinkDeep 5-14x)
1. **One huge cinematic scene that IS the story**: a sea-fort prison in a storm, a mountain of orange peel,
   monkeys swarming power poles, a gold temple under the earth, a stone bull buried under Kedarnath.
   Hyper-real, saturated, dramatic light. You understand the story without reading.
2. **Two-line Telugu text**: a small white setup line + a HUGE payoff line in red (or yellow) with a thick
   black/white stroke, ending in `!` or `?`. 2-5 words for the big line. Top or bottom third, never covering the subject.
3. **A famous Indian face or brand** with a strong emotion (Ratan Tata + Nano, Ambanis, Indira, Modi, Atiq):
   recognisable people sell. (We use AI look-alike roles or real archive photos, never a fake celebrity photo.)
4. **A pointer**: a red circle or white arrow on the one detail that creates the question (the bull under the temple,
   the carving at Konark, the crack in the Nano).
5. **Indian stakes + a concrete number**: "1000 trucks", "₹9000 crore", "120 vs 3000 soldiers", "123 years closed".
6. **Small badges** add trust/series feel: "DOCUMENTARY", "2D ANIMATION", "PART 1", "నిజంగా జరిగిన కేసు!".

## What the flops share (ThinkDeep 0.1x)
- Foreign or abstract topics (Planet 9, Nevada, Taiwan, a diamond planet, UFO lights): same design, no views.
  **Topic beats design**; the thumbnail can't save a topic Telugu viewers don't care about.
- Maps/infographics as the main image, self-help or astrology "do this before sleep", generic stock person.

## LifeOrama (7-22x)
- Mythology hero close-up in glowing colour (Krishna, Hanuman, Vishnu, Chanakya, Karna): one face, big.
- **"VS" match-ups** (Vishnu vs Shiva, Ravana vs Hanuman, Bhima vs Keechaka) and **series labels**
  ("MEGA MOVIE", "VOL 01", "MINI MOVIE") do best; social proof "1.8M+ VIEWS" on re-uploads.
- Flops: life advice, goals, Q&A, channel milestones, episodes featuring the host.

## Rules for our thumbnails
- Make the thumbnail from a **dedicated FLUX prompt** (not a frame of the video): one subject, the story's most
  shocking moment, saturated cinematic light, empty space in the top or bottom third for text.
- Text: `thumbnail_text` = setup (white, ~40% size) + payoff (red #E50914 or yellow #FFD400, black 10-14 px stroke).
- Optional `thumbnail_pointer`: circle/arrow at a given point of the image.
- Optional `thumbnail_badge`: "DOCUMENTARY" / "నిజమైన కథ" etc., top-left.
- Pick Indian topics with a famous name, a number, or a mystery at a holy place.
- Test idea: render 2 variants and use YouTube's "Test & compare" when the channel has it.

## Refresh 2026-12-18 (`research/thumb_study.py`, ThinkDeep latest 150 long videos, median 191k)
- Top 24 (2.8-11x) and bottom 12 (0.1-0.3x) use the SAME design: bright full-frame scene, giant red/yellow payoff line
  with white+black outline, white setup line, red circle/arrow. The flops are foreign/abstract (Mars, ozone, Kim,
  "Type 5 civilisation"); the winners are Indian stakes + one impossible image (a buried Nandi, 1000 trucks of peel,
  monkeys on power lines, Veerappan, Srisailam secrets). Topic + shock idea = views; design = entry ticket.
- OUR thumbnails were far below the entry ticket: dark, a rembg cut-out on black, small 2-word text, no scene
  (thumbs/4tJl9rQ2Q7k/a.jpg). Fixed 2026-12-18: own AI image in THUMB_STYLE (bright, saturated), cover-crop, measured
  text fill (~90% width), Ramabhadra font (assets/fonts, OFL), optional pointer + badge. LifeOrama's handle didn't
  resolve with yt-dlp (skipped).
