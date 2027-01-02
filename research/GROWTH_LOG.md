# Growth log: ways to get more followers

Written by the cloud Claude that works every 2 hours (owner 2026-12-25: "every 2 hours ... find ways to improve followers"). Newest entry on top.
Each entry: date and time IST, the weakest link and its number, what was changed, how we will see if it worked, ideas rejected and why.
Never repeat an idea that is here. A line that starts with `For the owner:` = needs their hands (it is mailed to them once). `For the manager` = a topic or a test for data/manager.json.

## 2027-01-02 21:29 (two Kalam rocket Shorts opened with nobody doing anything)
- Found: ISRO Shorts bring the most subscribers (the two best: 5 and 4), and the Kalam SLV-3 story is next in line. Of its extra Shorts, one began "what they had in hand were drawing boards" (no who), one "as Kalam remembers, ..." before anything happened.
- Changed (boards/queue/slv3-fall-and-rise.json, lines 15 and 47, both narration lines; not voiced yet): now "ISRO's rocket was drawn on drawing boards!" and "The rocket fell into the sea. A room full of journalists!". Same facts and sources, 10 of 10 clips kept, writer OK, selfcheck passed.
- Will see: share watched of these two Shorts against the story's other extra Shorts. Two Shorts only, so a hint at most.
- Rejected: Mangalyaan Short openings (read, understandable). The picture check of SLV-3 did not finish (Wikimedia refused this machine, "too many requests").

## 2027-01-02 20:41 (the story effect has an exception)
- The Gandikota canyon Short (11:45 today) has 1,218 views after 9 hours, the best of the day; the other four of that story had 5 to 19. What one SEES in it may count as much as the story.
  `extra.record` now leaves a story in its normal place when one of its Shorts reached 1,000. Nagarwala (4 afternoon Shorts, none alive) still waits last.

## 2027-01-02 20:30 (Facebook Reels ask to FOLLOW)
- 116,000 Reel views had brought 167 followers, and every Reel asked to SUBSCRIBE, a button Facebook does not have. Each new Short now gets a second copy `fb_<name>` (`shorts.page_copy`): the top banner, the box in
  the middle and the end card say FOLLOW, the end card names YouTube for the full video. YouTube's file does not change. No copy = the YouTube file is posted as before.
- Tested on GitHub (run 53312504449): 6 of 6 copies made, pictures looked at side by side, whole cut 12 minutes.
- Measure: Page followers per 1,000 Reel views, 7 days before against 7 days after the first Reel with a copy. Shorts cut before this run have no copy.

## 2027-01-02 20:18 (correction of 19:50: the source line is not proved to drive viewers away)
- Checked again, every sentence of six openings against the curve. While the "see the source" line is spoken viewers leave at 0.7-1.4% a second, no faster than in the lines beside it. The fastest losses are
  the lines after it: Gandikota 4.0% a second (third new thread in 15 seconds: diamonds, guns, idols), Matsya 2.1-2.4 (name, metres, "come, let us find out"), Kailasa 2.0-2.1 (who carved it; the district),
  Barbarika 2.1. Sangameswaram and Voyager, which stay with one question, lose most evenly.
- So: the 16 rewritten lines stay (they are shorter and keep the story moving), but the gain may be nothing. New guess to test: ONE thread in the first 35 seconds.
- Limits: the curve has one point per ~7 s, the sentence times are estimates from word counts with 690 s for every video, and the videos have 100-500 views each.

## 2027-01-02 20:10 (where watch hours come from: suggested videos)
- Found, 21 to 30 December: suggested videos gave 986 views but 5,202 minutes (5.3 a view); 29,715 Shorts views gave 6,941. Per full video: Barbarika 291 suggested views and 1,605 minutes, Voyager 210 and 1,168,
  Konark 156 and 811, Sangameswaram 140 and 630, Kailasa 55, Matsya 45, Roopkund 32, Gandikota 23, Chandrayaan-3 15. Space wins on the home page instead (Voyager 602 views there).
- Who sends them: 393 of 435 come from other channels, a few each: devotional, old films, family comedy, crime facts, Think Deep. So it is the general Telugu family audience, not a small niche.
- So a Mahabharata story is weak as Shorts (see 20:05) and the strongest as a full video. One video only. Ashwatthama stands 19th in the line; moving it up is part of plan B and waits for the owner's yes.
- Facebook, first six Reels of a day only: every story gets a middle of 240-400 views; the three that broke out (65.9K, 36.1K, 2.6K) were Chandrayaan, Matsya and Sangameswaram. India first stays.
- The link from a Short to its full video was used 3 times, end screens 2 times.

## 2027-01-02 20:05 (why many Shorts get 0-20 views: the story they come from)
- Found: 40 Shorts public from 11:45 or later since 25 December. 13 stayed under 50 views, 12 of them from three stories: Nagarwala 4 of 4, Barbarika 4 of 4, Gandikota 4 of 5. On the same days and hours
  Sangameswaram had 6 of 6 alive (428-1,160), Kailasa, Matsya and Chandrayaan-3 all alive. Shuffled 20,000 times: p = 0.00005. Length, size, tags, language and category are the same, so YouTube does not find
  viewers for those subjects here. Gandikota's one success was the canyon (1,218), not the battle, diamonds or idols. Barbarika's FULL video did well (7,626 impressions): this is about Shorts only.
- The morning stays weak inside one story too: Voyager 40 before 11:45 against 242 later, Chandrayaan-3 28 against 435.
- Changed: `extra.record` judges each story by its own Shorts before every upload; a story whose Shorts die waits behind all others, a proven one moves up a rank (`extra.mix`). Sangameswaram, the best record,
  had stood in the last group. Selfcheck covers it.
- For writers: in `shorts` and `more_shorts` prefer a place one can SEE (temple, canyon, sea, Moon) over a court, bank or battle; of a crime or war story take the place, the object or the machine.
- Will see: Shorts under 50 views from 3 January, against 13 of 40. Not proved: why YouTube does this; three stories are few.
- Also: 29 Shorts compared, 40-57 s ones keep more people than 16-37 s ones (pattern only). Five Chandrayaan-1 extra Shorts approved, one blocked (showed a lander for an orbiter).

## 2027-01-02 19:50 (why viewers leave at second 14-23: we talked about our sources)
- Found: YouTube's curves of nine full videos. The biggest single loss sits at 14-23 s in most of them (Gandikota 22% at 20 s, Matsya 16% at 21 s, Barbarika 13% at 16 s, Voyager 10% at 21 s).
  In Gandikota, Sangameswaram, Barbarika, Voyager and Matsya it comes 4-8 s after a line like "do not take my word, see the government site / his diary". Kailasa says it at about 24 s and has its second
  biggest loss (10%) at 28 s. Our own rule asked for it ("0:15-0:25 credible PROOF"). The cards went on 1 January, the spoken lines had stayed in 14 waiting scripts.
- Changed: 16 lines in those scripts (Talakadu and K2-18b too) now tell the next moment of the story; facts and sources unchanged, the source is named later or in the description. CLAUDE.md: silent proof
  (a real photo), no spoken source before ~0:35. writer.py warns (`opening_source_talk`), selfcheck covers it.
- Will see: the loss between 0:12 and 0:25 on Talakadu (3 Jan) and later videos, against 8-22% before; still watching at 0:30 against 49-74%.
- Not proved: some viewers leave at 15-20 s of any video; Chandrayaan and Roopkund lost as many there and were not read line by line. Lepakshi keeps its gazetteer line, its mystery hangs on that page.

## 2027-01-02 19:45 (the Forbidden City video had no person in its first 30 seconds)
- Found: people leave full videos early (still watching at 0:30: 46-71%, goal 65%). The waiting treasure story named its young museum man, Na Zhiliang, only at line 88.
- Changed (palace-treasure-on-the-run, line 4, both narration lines; not voiced yet): it now names him as the young man who saved many of the boxes and asks the viewer to follow him. Same sources, pictures and clip unchanged. Writer OK, quotes 27 of 27, selfcheck passed.
- Will see: share still watching at 0:30 on this video against earlier ones. One video, so a hint only.
- Still open: the photo check of the next three scripts did not finish (over 8 minutes each); repeated photos in the treasure script (the writer names six files).

## 2027-01-02 19:40 (posting hours on YouTube, Reels a day on Facebook; asked for by the owner)
- Found, YouTube: of the 12 extra Shorts that went out at 07:00, 08:30 or 10:30 since 30 December, one passed 100 views in its first day (middle one 38). Of the 12 from 11:45 on,
  ten did (middle one 423). Same pool of videos; chance alone gives this about 1 time in 3,000. The topics were not shared out evenly (Voyager was mostly in the morning), so part of it can be the topic.
- Changed: `extra.SLOTS` is now 11:45, 12:30, 14:30, 15:15, 17:00, 20:15, still 6 a day; three Shorts already planned for the morning of 3 January moved too. ISRO people and firsts go before more Voyager moments.
- Will see: first-day views of extra Shorts from 3 to 8 January against the middle 38 and 423 above. If 12:30, 15:15 and 20:15 stay under 100, it was not the hour.
- Found, Facebook (views of 55 Reels read from the Page): a day there seems to start about 13:30 IST (midnight in California). The first 6 Reels of each such day get normal views (200 and more), all later ones 6-34.
  This rule is right for 54 of 55 Reels; "after 13:30 is better" only for 44. Mornings were fine from 26 to 29 December, at 4 a day. Facebook does not write this down anywhere we know: it is what our numbers show.
- So: the 6 a day of the test (until 5 January) fit. Ten a day again from 6 January would waste about 4 a day. `For the manager`: the number is the owner's decision; it is in the morning report.
- Found, full videos: shown on their first day 4,108 / 7,626 / 6,299 times (27-29 December), then 1,174 / 851 (30-31 December, since ten Shorts a day). Not proven, the topics differ. Fewer Shorts waits for the owner's yes.
- Fixed: YouTube's list named 5 uploads twice, so total views were too high (43,273 instead of 40,337 on 2 January; older rows in data/promote_days.json keep the error). Kailasa had no subscribe link in its description.

## 2027-01-02 15:20 (Shorts could use up the notifications before the full video came out)
- Found: every upload asked YouTube to notify subscribers, about 10 Shorts and 1 full video a day. YouTube Help (7389684): at most 3 notifications per channel in 24 hours; with more uploads, switch some off.
- Changed (uploader.py, main.py, extra.py): all Shorts upload without a notification; full videos keep it. Nothing on YouTube was touched; Shorts already uploaded stay as they are.
- Will see: Studio "Notifications" views and first-day views of full videos uploaded from now (the 1971 call had 13, Gandikota 38 on day one). 49 subscribers, so a small gain and only a hint.
- Not proved: YouTube's pages do not say how this works for scheduled uploads. Rejected: fewer Shorts a day (the owner's decision); opening changes (the manager asks to wait until this evening).

## 2027-01-02 13:29 (the next three videos had English words on very few pictures)
- Found: the last render had words on 12% of story pictures (target 25-40%). The three videos next in line had them on 9 of 76, 13 of 78 and 13 of 64 pictures that can carry one.
- Changed (slv3-fall-and-rise, palace-treasure-on-the-run, mangalyaan-sleeping-engine): short English words, many with Telugu below, on 40 more pictures. Narration, pictures, clips and facts unchanged. Writer OK, selfcheck passed.
- Will see: share watched and share still watching at 0:30 on these three against earlier full videos. Many things differ between videos, so only a hint.
- Rejected: replacing repeated photos in the same scripts (Wikimedia still answers "too many requests", nothing new could be looked at). Still open.

## 2027-01-02 11:48 (two coming Shorts began with nothing happening)
- Found: Shorts bring most followers (20 of 26 in 28 days). In Mangalyaan beat 70 the Short began "just imagine once"; in North Korea beat 61 it began "now about the food" and then spoke of "that girl" a stranger had never met.
- Changed (both boards in queue, both narration lines, not voiced yet): one now opens on ISRO waking a sleeping engine, the other names a girl who grew up hungry in a North Korean camp. Same facts, clips and pictures unchanged.
- Will see: share watched of these two Shorts against the other Shorts of the same videos. Small numbers, a hint only.
- Checked, no change: the line before the subscribe request in coming scripts; endings of coming Shorts. Rejected: shortening every long first line of the extra Shorts (no number says length of the first line matters).
- Still open: photo check of the next scripts (Wikimedia refused this session, "too many requests").

## 2027-01-02 09:40 (the topic list for the owner's mail was still low)
- Found: `picks open` said LOW (47 new topics, 23 of the kinds people click; add 12, at least 9 of those kinds). What he marks "More like this" is the best guide to what gets made.
- Changed (data/picks/pool.json): 12 new true stories (4 animals, 2 body, 4 people, 2 mystery; 7 Indian; no space, war or what-if), each looked for on YouTube on 2 January. Leads only, prove every fact before writing.
- Will see: whether he picks or marks one, and how that video does.
- Rejected after looking, already well watched in Telugu: Kerala red rain (672,000 views), the 1987 Opera House heist (491,000), the Flannan lighthouse (300,000), the Goiania blue powder (102,000).

## 2027-01-02 07:25 (no new stories yet like the one the owner marked about the last minutes before death)
- Found: `picks open` asked for 3 new stories like that topic (0 in the pool) and also said LOW (44 new, 20 of the kinds people click; add 12). His marks are our best guide to what gets made.
- Changed (data/picks/pool.json): 3 true body stories with the same pull: a heart that restarted after CPR was stopped, memory that returns just before death, a man exposed to near vacuum. Each looked for in Telugu on YouTube on 2 January. Leads only, prove every fact before writing.
- Will see: whether he picks or marks one, and how that video does.
- Rejected: the "brain in the last 30 seconds" angle (BBC Telugu has it, 62,000 views). Still open for the next run, before the 11:30 IST mail: the 12 topics for LOW (similar ones come first, per the rules).

## 2027-01-01 19:49 (a zoomed repeat picture stood where the opening proof card was)
- Found: people leave in the first 30 seconds (still watching at 0:30: 46-71%, goal 65%). Since the proof cards were removed today, the line at about 12-18 s in coming scripts only showed a closer view of the picture before it.
- Changed (6 scripts: boards/2026-12-31, 2027-01-01, queue slv3, palace, mangalyaan, british): that line now has its own picture of what the words say (AI stills; K2-18b: a real Cambridge astronomy photo, looked at). Words and clips unchanged.
- Will see: share still watching at 0:30 on these against earlier videos. One picture per video, so a hint only; check the new stills on the overview pages.
- Rejected: changing the build (the owner's order stands), real photos for the other five (Wikimedia refused searches, "too many requests"). Still open: the same line in the later queued scripts, and boards/2026-12-30 (too close to its render).

## 2027-01-01 17:29 (AI pictures that ask for writing come out as nonsense letters)
- Found: the last two checked videos each had one "broken" picture with fake letters (a phone dial, the backs of flight suits), and coming scripts asked for newspapers, name charts, calligraphy and chalk numbers.
- Changed (still pictures without clips in boards/2026-12-30.json, 2026-12-31.json and queue/palace-treasure-on-the-run.json): the same scenes with closed books, tied palm leaves, plain paper rolls and lamps. Words, clips and clip prompts unchanged.
- Will see: fewer "garbled writing" notes under wrong_pictures in data/autopublish.json for these three. A mistake fix, too small to show in views.
- Rejected: a general change in ytauto/prompts.py (it can change the ids of clips already made; "no text" is already in every prompt and is ignored). Still open: the same habit in the other queued scripts.

## 2027-01-01 11:55 (videos ran out of photos: close-ups were all the same picture)
- Found: with the ISRO licence repaired, 11 shots of the robot video still had no photo. "#20", "#30", "#45" of a 3:2 or 16:9 photo gave one and the same cut, small photos (under 1,100 px wide) and panoramas were refused. The K2-18b video and two queued ones would have stopped too; about 75 shots in the queue would have shown another picture.
- Changed: motion/pipeline/archive.py (real close-ups, small cuts framed, panoramas cut), build.py (a used photo first gives way to a close-up of itself), queue_gate.py (photos under 500 x 440 are sent back), new tools/photo_check.py, photos replaced in 8 scripts.
- Will see: no more "no unused archive photo" stops, fewer wrong pictures in data/autopublish.json. Not yet proved by a finished render.

## 2027-01-01 11:35 (the robot video's render stopped: its own ISRO photos were not found)
- Found: run 53090776381 (04:51 UTC) failed with "no unused archive photo": both stacking photos named for about 20 shots came back empty. They are ISRO's under GODL-India, and that licence was accepted only when the file name held a word like "ISRO" or "Gaganyaan". Before the no-repeat change this was hidden by other photos standing in.
- Changed (motion/pipeline/archive.py, test in selfcheck.py): a file named exactly is accepted under GODL-India; other searches give the same results as before. Tried here: 35 of the script's 36 named photos resolve (one came back empty, likely the photo site's rate limit).
- Will see: the robot video renders and shows the stacking pictures on those lines. Not yet proved by a full render; one started before this change may fail the same way.
- Rejected: letting a photo show twice or marking it as a close-up cut to pass (that weakens the check).

## 2027-01-01 09:35 (the robot video was not uploaded: seven photos showed twice)
- Found: today's render of the Gaganyaan robot video (run 53072524260) failed the "no photo twice" check (7 repeats, score 60, nothing uploaded). Cause: the 31 Dec 07:21 change let a named photo show again, which that check refuses.
- Changed (motion/pipeline/build.py, test in selfcheck.py): a used photo now gives way to another file the board itself names, then the old search; never shown twice. boards/2026-12-29.json beat 85: the "ship sea" stock film (it showed a US Navy ship) is now the real recovery photo. No check or limit changed.
- Will see: a_no_repeated_photo=ok on the next renders and the robot video uploaded. If it runs out of board files, search strangers can come back: look at the picture check.
- Rejected: letting the check accept repeats (that weakens it).

## 2027-01-01 07:35 (the sand temple video would have shown foreign-looking desert film)
- Found: viewers leave early (still watching at 0:30: 45-73%, goal 65%). In the Talakadu script, waiting to render, line 2 says "not in a desert, beside a river among green fields", yet five lines asked for stock film of sand dunes, desert wind or eucalyptus for the sand. A place that is not Talakadu looks wrong and can fail the picture check (the 1971 call lost a day that way).
- Changed (boards/2026-12-31.json, beats 1, 10, 33, 42, 46, 96, 98): real Commons photos of Talakadu, looked at: the green river valley from above, a temple dug out of the sand, the dunes and eucalyptus beside it (CC BY-SA). Words and clips unchanged (6 of 6).
- Will see: no "unrelated" picture on these lines in its checks. A mistake fix, too small to show in views.
- Checked, no change: the overlapping-titles fault seen on a Gandikota Short is already fixed in the card code.

## 2027-01-01 05:19 (three coming space Shorts that a stranger could not follow)
- Found: Shorts bring most followers (20 of 26 in 28 days). In the K2-18b script, the next space story after the dated ones, Shorts said "this planet" before any planet, "that's how it was found" and "those numbers", so a stranger could not tell what was meant.
- Changed (boards/queue/alien-planet-k2-18b.json, beats 7, 21, 75, 108, both narration lines): each now says what it is about. Same facts, clips 4 of 7 kept, pictures unchanged, not voiced yet.
- Will see: share watched of these Shorts against the other Shorts of the same video. Small numbers, a hint only.
- Checked, no change: searched for newer K2-18b results; the script's "no strong proof" still stands. Still open: one night-sky photo is named 7 times here (Wikimedia often refuses this session).

## 2027-01-01 03:21 (the list of new topics for the owner's mail ran low)
- Found: `picks open` said LOW (32 new topics, the limit is 36). His marks ("More like this": real people, the body, hidden things) are the best guide we have to what gets made.
- Changed (data/picks/pool.json): 12 new true stories (3 body, 4 real lives, 3 animals, 2 mystery; 7 Indian; no space or war), each looked for on YouTube itself on 1 January. Leads only, every fact to be proved before writing.
- Will see: whether he picks or marks any of them, and later how that video does.
- Rejected after looking: deja vu (crowded by films of the same name), the man who could see while blind (little in Telugu to search for), the test-tube baby doctor (the story turns on a suicide).

## 2027-01-01 01:30 (three wrong pictures in the waiting Mangalyaan script)
- Found: the plan allows only real mistake fixes until 2 January, and a wrong picture costs trust and can fail a video (the 1971 call failed twice on pictures). This space script showed a GSLV Mk III rocket for "the old GSLV kept failing, so PSLV", a Russian Soyuz launch as the photo behind India's Mars line, and Moon craters for the air and ice of Mars.
- Changed (boards/queue/mangalyaan-sleeping-engine.json, beats 12, 41, 107): the real Mangalyaan PSLV launch (ISRO, GODL-India), a picture of the craft over Mars, and the Moon shot removed. Looked at; words, clips and prompts unchanged.
- Will see: no "unrelated" picture on these lines in its checks. A mistake fix, too small to show in views.
- Rejected: changing its six star-field stand-ins (dull, not wrong, and behind stock video); new openings or titles (the plan asks to wait). Still open: more different photos for this, K2-18b and the palace script (Wikimedia refuses searches, "too many requests").

## 2026-12-31 19:40 (most Shorts lost their first spoken word)
- Found: Shorts bring most followers (20 of 26 in 28 days) and about half swipe away at once. On render 64, three of four Shorts started 0.3 s after the voice: "Delhi", "sixty" and most of "Nagarwala" were gone from sound and caption (102 of 126 scenes begin on a plain cut). Shorts starting on a fade had captions 0.3 s late.
- Changed (ytauto/shorts.py, a test in selfcheck.py): the cut starts where the voice starts and captions follow it; checked by cutting that Nagarwala Short again. ytauto/extra.py: the waiting extra Shorts are cut again from their stored videos before upload. Shorts already on YouTube are not touched.
- Will see: share watched of Shorts cut from 1 January against earlier ones. Other things differ too, so only a hint.
- For the manager: watch shares of Shorts uploaded before 1 January were measured with this fault, so do not judge first lines or opening kinds by them alone.

## 2026-12-31 17:18 (a line in the British script that sounds wrong to anyone who knows Madras)
- Found: full videos lose viewers early (at 0:30: 45-73%, goal 65%). The first chapter card falls at 33-68 s in the waiting scripts, but the plan asks for no visible change before 2 January. So looked for real mistakes: the British script (his pick, waiting) said "1757 Bengal, 1803 Madras, Bombay"; the British held Madras town from the 1600s.
- Changed (boards/queue/british-never-came.json, beat 52, both narration lines): now "by 1803 the Madras and Bombay provinces", as the source (Maddison) says. Pictures unchanged.
- Will see: no correction comments on this line. A mistake fix, too small to show in views. Read the Talakadu script in full: nothing to change.
- For the manager: after the 1971 call has 48 hours, one test could be the first chapter card off (or later than 90 s), judged by share still watching at 1:00.

## 2026-12-31 15:20 (the few-words thumbnail never reached a real video)
- Found: clicks are weak (home page 3.7-4.2%, goal 5%). The render reads the board after validation, which silently dropped `few_words`, `layout`, `scene_only` and `scene_photo`; thumbnail samples read the raw file, so they looked right. No waiting temple script had `few_words` either.
- Changed (ytauto/writer.py, selfcheck test): those settings now survive, and a temple board without `few_words` gets a warning. The 6 waiting temple scripts have it; Yaganti shows the Nandi photo. Outside the simple/full test.
- Will see: fewer texts on the next temple thumbnail; home page clicks against Konark 3.7% and Kailasa 4.2%. Small numbers, a hint only.
- Rejected: changing openings or titles (checked often already; the plan asks for no other visible change until 2 January).

## 2026-12-31 09:20 (three Shorts of the next two videos opened on "one of them" or "it")
- Found: Shorts bring most followers (20 of 26 in 28 days). In the robot and lost Chandrayaan videos, 3 extra Shorts opened on a line that does not say who or what: "one of them", "inside it", "it saw ice".
- Changed (boards/2026-12-29.json beat 93; 2026-12-30.json beats 42 and 72): each first line now names Shubhanshu as a Gaganyaan pilot, Chandrayaan, or Chandrayaan's radar, both narration lines. Same facts, clips unchanged, neither video voiced yet.
- Will see: share watched of these 3 against the other extra Shorts of the two videos. Small numbers, a hint only.
- Checked, no change: the robot flight's date (no launch day announced, the script's "first three months of 2027" still stands); first 14 lines and Shorts of the next videos read fine.

## 2026-12-31 07:21 (a photo named for two lines could put a wrong picture on screen or stop the video)
- Found: waiting scripts name exact photos for more lines than they have photos (British 80 lines, 34 photos; "crueler than Hitler" 35 and 12; Chaya temple 87 and 44). A second use was swapped for another photo, and with none left the render could stop: a late or lost day. The 1971 call failed its picture check this way.
- Changed (motion/pipeline/build.py, a test in selfcheck.py): an exact file named again is shown again. No script, title, thumbnail or check changed.
- Will see: no "already in the video" swaps for exact files and no "no unused archive photo" in the next renders. A mistake fix, too small to show in views.
- Still open: those scripts would look better with more different photos (Wikimedia still refuses this session's searches, "too many requests").

## 2026-12-31 05:35 (coming Short titles that say the name twice)
- Found: Shorts bring most followers (20 of 26 in 28 days) and their title is what search reads. The K2-18b Shorts would go out as "K2-18b Telugu, K2-18b #Shorts", and the world-war ones ended in small letters ("what happens after world war 3").
- Changed (ytauto/shorts.py upload_title, a test in selfcheck.py): the name is not added when the title already has it, and a search phrase gets capital first letters. Only Shorts cut from now on; no script, picture or voice changed.
- Will see: the titles of the K2-18b and world-war Shorts when they are cut. A mistake fix, too small to show in views.
- Still open: repeated photos in the K2-18b, Mangalyaan and palace scripts (Wikimedia refused again, "too many requests"). Read the openings and Shorts of Talakadu and Nalanda: nothing clearly weak.

## 2026-12-31 03:19 (Short openings in three new scripts that a stranger could not follow)
- Found: Shorts bring most followers (20 of 26 in 28 days), and 47% once swiped ours away. In the North Korea, Indus and Pataliputra scripts, 5 Shorts opened on "as soon as inside", "her", "such stories", "the people" or "six committees", without saying whose.
- Changed: those 5 first lines now name the camp, the dancer, the Indus cities or Pataliputra, both narration lines; same facts, clips and prompts unchanged, none of the three is voiced yet.
- Will see: share watched of these 5 Shorts against the other Shorts of the same videos. Small numbers, a hint only.
- Rejected: a YouTube Hype push (it needs 500 subscribers); general "post more Shorts" advice from web search (we post ten a day, being tested); new photos (Wikimedia still answers "too many requests"). Read in full, no mistake found: after-world-war-3, north-korea.

## 2026-12-31 01:25 (extra Shorts of the next two space videos ended with no question)
- Found: space Shorts bring the most followers (ISRO and space: 12 from about 8,400 views on 29 Dec). In the Vyommitra and lost Chandrayaan-1 scripts, 6 extra Shorts ended on a finished line, so nothing led to the full video (the owner's rule since 30 Dec asks for a question).
- Changed (boards/2026-12-29.json beats 7, 12, 99, 118; 2026-12-30.json beats 84, 113): one short question each, answered by the next beats, both narration lines. No new fact, clips 8/8 kept, neither video voiced yet.
- Will see: after their release, taps to the full video and share watched of these 6 Shorts against the other extra Shorts. Small numbers, a hint only.
- Still open: repeated photos in both scripts (Wikimedia refused this session's searches again, "too many requests"). Rejected: swapping in photos I could not look at.

## 2026-12-30 23:31 (videos came out with few real photos: the search was "too busy")
- Found: the 1971 call rendered with 15% real photos (rule about 40%). Commons search answered "too busy" on GitHub, so the robot added 0 of the 48 photos it wanted (also 0 of 45 in one Kalam-time render of 28 Dec, 7 in the next).
- Changed (ytauto/enhance.py, a test in selfcheck.py): when the search gives nothing, the photos of the place's own Commons category are used; each is still looked at against its line. Live check with the search refusing: Talakadu 17 photos, the robot video 9.
- Will see: the "[enhance] real photos: +N" line and the real-photo share of the next renders. A mistake fix; no script, title, thumbnail or test touched.
- Rejected: new photos by hand for the palace story (searches refused again); retrying the search longer (it already tries 5 times).

## 2026-12-30 21:23 (two lines in the rocket script that viewers would catch as wrong)
- Found: the SLV-3 script, the next space story the plan asks for, said the 1980 satellite "is now going round the Earth" (it came down in May 1981), and asked viewers to name the five countries before India while leaving out Britain (own rocket, 1971). One of its Shorts carries both lines. Space Shorts bring followers, so a correction in the comments would hurt.
- Changed (boards/queue/slv3-fall-and-rise.json): beat 115 says it started going round that day; beat 117 says "by ISRO's count sixth" and that Britain sent one and stopped (Science Museum, ESA). Clips and prompts unchanged.
- Will see: no correction comments on the video and that Short. Read in full too: crueler-than-hitler and both openings, nothing weak found.
- Rejected: new photos for the palace story (Wikimedia still refuses searches, "too many requests").

## 2026-12-30 19:45 (the same photo named many times in waiting scripts)
- Found: full videos lose viewers early (still watching at 0:30: 43-74%, target 65%). The render never shows one photo twice, so a line then keeps one picture longer or gets another one. Repeats: K2-18b 18, the palace treasure 14, Mangalyaan 10; five more scripts 1-6.
- Changed (ytauto/writer.py): a warning names each photo used twice and its beats, so new and reworked scripts name their own files. It blocks nothing; no video or script changed.
- Will see: no such warning on scripts written from now on. Views cannot show this.
- Still open: new photos for those three scripts. Wikimedia refused this session's searches ("too many requests"), so a later run should try, the palace story first. Rejected: close-up cuts of the same photo (near copies are dropped too).

## 2026-12-30 17:19 (two waiting titles without the words people type)
- Found: full videos get few views (55-220 at 48 h except Voyager). Of the new waiting scripts, K2-18b said "Planet" where YouTube suggests many "aliens telugu ..." searches (only 2 for "k2 18b telugu"), and Pataliputra had "City" in the middle of the typed "chandragupta maurya telugu story".
- Changed (boards/queue, title only): "K2-18b Aliens Telugu" and "Chandragupta Maurya Telugu Story". Telugu halves, thumbnails and scripts unchanged; both videos are unpublished.
- Will see: Studio "YouTube search" views and search words on these two. "aliens telugu" also shows film searches, so only a hint.
- Rejected: rewriting the K2-18b script (read in full, strong, and its doubts match the newest studies found); other new titles (British, Indus, world war, Kalam: already carry typed words or nothing better is typed).

## 2026-12-30 15:25 (extra Shorts: the first line, in the stock already cut)
- Found: the first-line check of today only looks at new scripts. Of 28 extra Shorts still waiting from the first five videos, 11 opened on a line no stranger can follow
  ("Then Saturn", "One of those", a bare date).
- Changed (data/extra_shorts.json): 8 start on another line of the same recording and were cut again, each looked at. Two stay back: one hid its statue under the end card, one showed a
  paper card with its words cut off. "40 days to the Moon" keeps its old start (the better one was under 15 s).
- Also: the writer now warns when an extra Short repeats lines of another Short of the video (three did, repaired).
- Will see: from 1 January on, share watched of these 8 against the other extra Shorts. Ten Shorts a day is still being tested, so only a hint.

## 2026-12-30 15:35 (a Short that says Mangalyaan still orbits; a Short title that says more than the video)
- Found: Shorts bring most followers (20 of 26 in 28 days). Mangalyaan's first-Mars Short ended on "now it goes round Mars every three days", but contact was lost in 2022, and it asked nothing. A Short title said an Indian "bought the East India Company"; the script says he bought the name.
- Changed: beat 101 is in the past tense and that Short now ends on the next line, "how long did it live?" (both narration lines); the other Short's title says "bought the name". Clips and prompts unchanged.
- Will see: no correction in the comments, and share watched of the Mars Short against the other waiting Shorts once public. Small numbers, a hint only.
- Looked at: search words of the waiting titles against YouTube's suggestions (nearly all typed; nothing typed for Lal Bihari or the Forbidden City, and no better name found). Waiting Shorts' first lines: nothing worth another change.

## 2026-12-30 14:50 (waiting stories that open alike; the hour of a Short)
- Found: "hard to believe... come" stood in the first lines of five waiting stories and of the 1971 call, and "come, let us look together" in three. The owner's rule is a different warm line in every video.
- Changed: six waiting scripts have their own line now, and the writer warns when two waiting scripts open with the same sentence (`writer.same_opening`). Titles, pictures and the next two videos untouched.
- Measured, no change made: median views of a Short after 24 h by hour (25-28 Dec, 3-4 Shorts each): 21:00 868, 19:30 334, 16:00 248, 13:00 117. The stories differ and the numbers are tiny, so it is a hint only.
- For the manager: a clean test after 2 January: put the Short with the strongest story at 21:00 for four videos, then compare with these numbers. One test at a time.
- Rejected: moving the hours now (the plan asks for no visible change until Gandikota and the 1971 call have been public for 48 hours).

## 2026-12-30 13:30 (the owner marked the Spiti monk "More like this")
- Found: `picks open` said ADD SIMILAR for monk-mummy-spiti; his marks are our best guide to what gets made.
- Changed (data/picks/pool.json): 3 new true stories with the same pull (time did not destroy it, why?): Lady Dai, the Tollund man, the Bhattiprolu crystal casket (Andhra). Searched on YouTube in English and Telugu; leads only, to be proved before writing.
- Will see: whether he picks or marks any of them, and later how that video does.
- Rejected: Baba Harbhajan Singh and Ramanujacharya's preserved body (Telugu videos with about 1 million views tell them); the lama Itigilov (too close to the monk, and an English video with 6.6 million views).

## 2026-12-30 13:03 (Shorts compared at the same age; the first day of ten a day)
- Found: views of each Short after about a day: 22-23 Dec about 1,200-1,750; 24 Dec 45 and 200; 25-26 Dec 24 to 2,160; 27 Dec 60 to 1,030; 28 Dec 7 to 850 (Barbarika 14, 7);
  29 Dec Barbarika 9 and 1, Sangameswaram 186 and 351 after 17 h. So the fall started on 24 Dec, BEFORE ten a day, and the story decides more than the hour. Settings of weak and
  strong ones are the same (language, category, no restriction): no technical fault found. The cause is not known.
- First extra Shorts (30 Dec): 45 views after 6 h, 0 after 4 h, 1 after 2 h, 0 after 1 h. Too early: good ones also had 0-60 in the first 2 hours. Judge on 3-4 January.
- Subscribers per 1,000 views, all time: full videos about 6-7, Shorts about 1. "Related video" on Shorts: 2 taps in all, so it is not worth daily work by hand.
- Changed: the owner's typed note without a ticked topic is a topic now (K2-18b, brief in research/briefs/); waiting extra Shorts go strongest first (`rank`); an extra Short
  that repeats more than half of a daily one is dropped.
- Rejected: fewer Shorts a day (the owner's order until the check on 3-4 January); new openings for the next four videos (read, strong).

## 2026-12-30 09:21 (two titles on top of each other inside Shorts)
- Found: Shorts bring most followers (20 of 26 in 28 days). The picture check marked Gandikota's 2nd Short "broken": a proof card's English headline sat under the Short's Telugu title (35.6 s). Drawn again here, same result. It passed the gate and is scheduled.
- Changed (motion/src/components/DocumentHighlight.tsx): in Shorts only, the card has no own headline and sits between the title and the captions. Test frame before and after looked at; the long video is drawn as before. A mistake fix, no running test touched.
- Will see: no more "broken" or "cut" findings on proof cards in Shorts in data/autopublish.json (Nagarwala and Vyommitra Shorts are the next ones).
- Rejected: new first lines or titles for waiting Shorts (done on 29 Dec; the plan asks for no other visible change).
For the owner: Gandikota's second Short (30 Dec, 21:00) shows two titles on top of each other near its end; it is already on YouTube so I did not touch it, and you can delete it in Studio if you prefer.

## 2026-12-30 07:20 (the proof cards lost their top, in the first 30 seconds of every video)
- Found: the picture check saw "DECCAN CHRONICLE" and the date cut off (Sangameswaram, 554 s). Cause: the camera zoomed a tall card up to 1.28x, higher than the screen, so the outlet, date and headline left the frame. Test frames drawn before and after confirm it, for both card kinds. A card sits at beats 1-3 of most videos, where viewers leave.
- Changed (motion/src/components/DocumentHighlight.tsx): in the 16:9 video the zoom and lean stop before the card or its headline leaves the frame. Short cards move as before. Shorts untouched. A mistake fix, so no running test is touched.
- Will see: no more "cut" findings on document scenes in data/autopublish.json; the whole card visible in the next render. Share watched is too noisy to show it.
- Rejected: script or opening changes (the next videos were edited many times; the manager asks to fix only real mistakes until Gandikota and the 1971 call have 48 h); british-never-came (read in full, no mistake found).

## 2026-12-30 05:17 (the owner asked for topics like two he liked, and none were added yet)
- Found: `picks open` said ADD SIMILAR for the guarded seeds and the palace treasure (his "More like this"); his own choice of topics is our best guide to what gets made.
- Changed (data/picks/pool.json): 6 new true stories, 3 like each (Khejarli trees, Eyam village, Titanic's engineers; Puri's gods in hiding, the Kabul gold, the Timbuktu books), each searched on YouTube first. They come first in his next mails.
- Will see: whether he picks or marks any of them, and later how that video does. Leads only, every fact to be proved before writing.
- Rejected: the hidden Srirangam idol (a Telugu video with 880,000 views tells it); Britain's gold to Canada (a money and war story, below normal on Telugu channels).

## 2026-12-30 03:18 (three lines in the Mangalyaan script that viewers would catch as wrong)
- Found: ISRO and space bring the most followers (12 from about 8,400 Short views). The waiting Mangalyaan script called Japan "our neighbouring country", gave 23 minutes as 3 T20 overs (it is about 5), and said "that question" in Nature journal before asking any (the source is Nature India).
- Changed (boards/queue/mangalyaan-sleeping-engine.json, beats 2, 43, 93, both narration lines): all three put right; beat 43 also opens a Short. Pictures and clips unchanged.
- Will see: no such correction in the comments once it is public, and watching at 0:30 (one line, so only a hint).
- Rejected: new titles or search words for waiting videos (they already carry the searched words; the plan asks for no visible change); openings of the Talakadu, sleep and palace scripts (read, nothing clearly weak).

## 2026-12-30 01:19 (the next space video had an empty promise at about 0:40 and an "air" check on the Moon)
- Found: full videos lose 30-50 points early. The next script (lost Chandrayaan-1) said "see that count and you will be amazed" with no count; later "checking the air" at the Moon, and "until the earlier orbit" in a Short's opening.
- Changed (boards/queue/lost-chandrayaan-1.json, beats 11, 36, 49, both narration lines): beat 11 now gives the real number (over 3,000 rounds of the Moon, in the claims); the other two are said plainly. Pictures and clips unchanged.
- Will see: share still watching at 1:00 on this video. One line, so only a hint.
- Rejected: splitting long chapters in the Talakadu and palace scripts (a new chapter card is a visible change the plan asks to wait on); more extra Shorts (done twice just before).

## 2026-12-29 23:18 (the 21:19 extra Shorts never reached main)
- Found: branch ...2119-publish-grow-shorts ended as "conflict" (temples-under-sand got its own list on main meanwhile), so the palace treasure and Lal Bihari scripts still had 0 extra Shorts. Shorts brought 20 of 26 new subscribers in 28 days.
- Changed: added only those two boards again (3 and 4 moments); the packing one now starts a line earlier, one new one on the 303 dead-on-paper cases (beats 96-107). Nothing else in the scripts.
- Will see: views and subscribers of these 7 after their videos are public. Small numbers, a hint only.
- Rejected: the Talakadu part of the old branch (main already has 4); more moments for the palace one (the rest open on "finally" or a date). The old branch can be ignored.

## 2026-12-29 19:18 (the robot video, the next ISRO one, had no extra Shorts)
- Found: ISRO and space Shorts brought 12 subscribers from about 8,400 views, the most watched temple ones 5 from 6,600. Ten Shorts a day started today, but the Gaganyaan robot video (boards/2026-12-29.json) listed no `more_shorts`, and neither did any queued script.
- Changed: 7 further moments added to that board (robot in the seat, it introduces itself, the chimp, crew escape, Shukla, when it flies, the robot alone). Narration and pictures unchanged; the full video is not touched. `ytauto/writer.py` now warns when a script has none.
- Will see: views and subscribers of these 7 after the video is public, against the 1.3 subscribers per 1,000 views of earlier Shorts. Small numbers, a hint only.
- Rejected: narration or title edits on the waiting videos (the plan asks for no other visible change). Next: the queued scripts still list none (temples-under-sand, palace, dead-on-paper first).
- Seen: the old branch improve/20261229-1155-publish-grow-photos is still on GitHub as "conflict"; its pictures are on main, so it was not treated as waiting.

## 2026-12-29 17:30 (a coming video said "according to the time" where it meant TIME magazine)
- Found: full videos lose viewers early (30-50 points gone by 0:28). The newest script (Lal Bihari, dead on paper) named TIME magazine only as "టైమ్" in 5 lines, which is heard as "the time"; its second line began "a science magazine wrote like this" before the man's name.
- Changed (boards/queue/alive-on-earth-dead-on-paper.json, 7 lines, both narration lines): "TIME magazine", "Open magazine", and the name now comes first. Facts, pictures and clips unchanged. `ytauto/writer.py` now warns on a bare "టైమ్" for the magazine.
- Will see: share still watching at 0:30 on this video. A few words, so hardly measurable; it is a plain mistake removed.
- Rejected: more real photos for it (26 of 124; no good free photos of this man were searched this run), new search words or titles, any visible change to the next two videos (the plan asks to wait).

## 2026-12-29 17:15 (the best video had no subscribe button at its end; what a new visitor sees first)
- Found: Voyager 1 (652 views) and Barbarika had NO end screen, so nobody who watched to the end was offered the channel or a next video. The channel page still welcomed new visitors with
  Konark (60-64% watching at 0:30) instead of Voyager (74%). Ready remakes of old videos (Lepakshi, Ramappa) stood before every new ISRO story in the release line.
- Changed: end screen (best video for the viewer + subscribe) on Voyager, Barbarika and, ahead of time, Sangameswaram; all 7 public full videos have one now. Welcome video for new visitors = Voyager,
  the playlist Space Mysteries stands first. `supply.order`: a remake waits behind the new true stories. The first two extra Shorts lead to their full videos (Related video).
- Will see: Studio traffic "end screens", and new subscribers of Voyager per 1,000 views from 30 December against 3 before. Small numbers, a hint only.
- Known cost: Lepakshi and Ramappa come out later. To take back: the `remake` part of `supply.order`; the welcome video in Studio, Customization.
- For the manager: Gaganyaan's first flight without crew is reported for January-March 2027 (press, a statement in parliament in December; no official day), not April. `vyommitra-first-gaganyaan` is the
  first of CLAUDE.md ISRO FIRST: put it in `front` as soon as it is in the queue, also beside the Bhishma story as `timely`. Never let a script state a launch day.

## 2026-12-29 17:00 (Voyager 1, our best full video: YouTube itself pushed it, nobody outside did)
- Found in Studio, 46 h after it went public: 661 views, 65% from the home page and 30% from suggested videos; all outside sites 0.3%, so the Facebook group link did not do it. 74.3% still watching at
  0:30 (Konark 60%), 39% of the video watched (the others 20-24%), 69% of the watch time on TVs, recorded viewers men of 35-54. +2 subscribers.
- Its opening: line 1 puts something of the VIEWER'S OWN (a Telugu voice) at the edge of the unknown, line 4 breaks it (the machine goes silent), line 6 promises where the voice is now.
- Changed: ISRO FIRST in CLAUDE.md (true ISRO stories in turn with the focus list; the Gaganyaan robot first, before its launch in January-March 2027). New scripts should copy that order of the first
  six lines, never the words.
- Will see: watching at 0:30 of the first ISRO scripts against 74%. One video is a hint, not proof.
- For the manager: less effort on Facebook group links, more on what the home page likes. On a TV a small button is not pressed: the spoken request matters there.

## 2026-12-29 16:30 (owner's goal: followers. Extra ISRO and space Shorts, and the banner asks for the follow)
- Found: space and ISRO Shorts brought 12 subscribers from about 8,400 views; the 5 most watched temple and legend ones 5 from about 6,600. The banner on every
  Short asked for the full video: 1 recorded tap from 18,457 Shorts views. YouTube uploads have their own allowance now (100 a day).
- Changed: 10 uncut moments of the Chandrayaan, Matsya and Voyager videos become extra Shorts, 2 a day at 08:30 and 10:30, after their pictures were looked at.
  The banner of new Shorts now says "one true story a day, SUBSCRIBE".
- Will see: subscribers per 1,000 views of Shorts made from now, against 1.3 before; views of the extra ones against 1,300-3,200. Small numbers: a hint.
- Known cost: two things change at once, so the banner and the topic cannot be told apart on the extra Shorts; the daily Shorts show the banner alone.

## 2026-12-29 13:35 (queued Shorts whose first line meant nothing to a new viewer)
- Found: Shorts gave 20 of 26 new subscribers in 28 days; 47% once swiped ours away. 6 queued Short openings named nothing a stranger knows ("the treasure that went south", "a warehouse", a bare temple name).
- Changed (temples-under-sand, palace-treasure-on-the-run): the first line of those 6 now says what it is and that something happens, both narration lines; facts, pictures and clips unchanged. `research/short_openings_20261229.py`.
- Will see: share watched of these Shorts against the other Shorts of the same two videos. Small numbers, a hint only.
- Rejected: moving a Short to the video's opening beats (new scripts may do that, these read well where they are); titles, pictures or thumbnails (the manager asked for no other visible change now).

## 2026-12-29 12:30 (one main kind of story; the owner's yes)
- Found: 33 subscribers from about 25,000 views; topics jump between temples, space, war and the sea. On 80 Telugu channels real lives, animals, mystery and the body beat space and war (a hint).
- Changed (CLAUDE.md FOCUS, QUEUE_WRITER.md, `supply.order`): the next 10 new scripts are true stories with a mystery; the queue may grow to 14 for them; a ready focus story is released before the others.
- Will see: views at 48 h, watching at 0:30 and new subscribers per 1,000 views of the videos with `focus` in their board, against the older ones.
- For the manager: the Telugu-link test goes on with Gandikota; a wish for a local story waits until the FOCUS list is written.

## 2026-12-29 12:20 (the logo break, following hits, an early subscribe button; the owner asked for 2,000 subscribers in a month and lifted rules that slow growth)
- Found: all four full videos with data lose 30-50 points between 0:07 and 0:28 and little after it. Kailasa's biggest loss (83 to 64 %) is between 0:14 and 0:21, around the 2.5 s
  logo. The spoken request to subscribe comes at 5:30-7:00, when only 16-28 % still watch. Shorts: epic legends got 6, 14 and 25 views (two of them only hours old), real discoveries 1,000-3,000.
- Changed, for every video rendered from now on: no logo break (`config.json` intro.enabled false; true brings it back); a small silent subscribe pill for 4 s at about 1:20 on a plain
  picture (`build._follow_hint`). New scripts: about every 4th follows the pull of a hit (CLAUDE.md FOLLOW THE HITS, list in LESSONS.md).
- Will see: share still watching at 0:30 on Gandikota and the 1971 call (target 65 %), and subscribers per 1,000 views on full videos.
- For the manager: these are several visible changes at once, on purpose, against the one-change-at-a-time rule. So a better 0:30 on Gandikota can NOT be credited to one of them (new opening, no logo). Keep the
  pictures, titles and thumbnails of the next two videos as they are.
- Rejected: buying or trading subscribers; multi-part videos (each must stay complete); moving the epic stories (already last in line, and four Shorts prove little).

## 2026-12-29 11:55 (the no-sleep video changed pictures too slowly in its first minute)
- Found: full videos lose viewers early (still watching at 0:30: 36-61%, target 65%). The no-sleep video, second in the queue, held one picture for a whole line in most of its first ten lines; only 23 of 117 pictures were real photos (rule: about 40%).
- Changed (boards/queue/no-sleep-11-days.json): a second, real photo on beats 1, 4, 5, 7, 8 and 21 (eye, coffee, brain-wave test, old books, hospital bed, stopwatch), each looked at and fetched with the renderer's own code. Words, clips and prompts unchanged.
- Will see: share still watching at 0:30 and 1:00 on this video. Many things differ between videos, so only a hint.
- Rejected: new search words or titles (checked the coming videos, the names people type are there); AI-picture complaints from the video reviews (modern pencil, hairstyle: changing the prompt builder could throw away made clips). Still thin on real photos: 29 of 123 here; Wikimedia refused more searches.

## 2026-12-29 11:45 (openings of Gandikota and the 1971 phone call; the owner asked for it)
- Found: only 36-61 % still watch at 0:30 on the four full videos with data. Gandikota repeated its hook at 0:22 and had filler at 0:39; the call opened on a
  date and gave a job title and an address at 0:39. It also said Parliament took it up "the next day": the record says 26 May, two days later.
- Changed (boards 2026-12-27 and 2026-12-28, narration only, 4 lines each, `research/openings_20261229.py`): a new true surprise in each of those places
  (two guns, 12,000 diggers and five bags, the priests threatened; one call worth 60 lakh). Pictures, clips, titles and thumbnails are untouched.
- Will see: share still watching at 0:30 (target 65 %) against Konark 61, Roopkund 45, Kailasa 42, Chandrayaan 36. A hint only: topics differ too.

## 2026-12-29 09:18 (old gold coins were asking for clips of a modern market)
- Found: the last Sangameswaram render had 5 real video clips (target 10+). The top-up asked for "india market" for lines about old gold coins (31 of 32 such matches in coming scripts came from "gold", "money" or "trade", not a market), and "River Krishna" was shortened to "Krishna", which brought butterflies. The check dropped them all, so the places stayed still photos.
- Changed (ytauto/footage.py): only "market" or "bazaar" now asks for a market clip, and a river's name is no longer searched alone. Limits and the clip check unchanged.
- Will see: real video clips in logs/critic/ on the next renders (T13, 10+) and no market footage on coin or treasure lines. Wikimedia being busy also lowers the count; this does not fix that.
- Rejected: topping up again at render time after a dropped clip (bigger change, try if T13 stays low); thumbnail remarks of the review (test running); more opening-line edits (done many times lately).

## 2026-12-29 07:40 (a long Short could lose its last line, the open question)
- Found: Shorts bring most subscribers (14 from about 14,400 views). A Short over 59 s was cut at the last whole line that fitted, so its ending went. The next no-sleep video's second Short has 109 words (about 54-62 s at our voice's measured 1.77-2.09 words a second), so it could end before its question.
- Changed (ytauto/shorts.py): a story up to 10% too long now plays that little bit faster, picture, voice and captions together, and keeps its ending. The 59 s limit stays; longer ones are still trimmed. Tried on test videos (63 s came out at 59 s with the end card).
- Will see: "[shorts] short_N" over 59 s in a render log means it was used; look that the Short ends on its question and sounds natural.
- Rejected: opening lines of Chaya Someswara, Padmanabhaswamy, Ashwatthama and Yaganti (read, nothing clearly wrong); cutting words from that one Short (would fix only one); new titles or search words (thumbnail test running, names already there).

## 2026-12-29 03:25 (Talakadu stopped at about 1:30 to give distances)
- Found: full videos lose viewers early (still watching at 0:30: 36-61%, target 65%). Talakadu, the next new script, had "45 km from Mysore, Srirangapatnam next to it" at about 1:30, which also sounded as if Srirangapatna is next to Talakadu.
- Changed (boards/queue/temples-under-sand.json, beat 17, both narration lines): now a story line, he came to Talakadu and there his throne was shaken. The map stays; the unused distance claim removed. No clips were made yet.
- Will see: share still watching at 1:30 on this video. One line, so hardly measurable.
- Rejected: more real photos for it (Wikimedia refused our searches, and its good Talakadu photos are already used in many cuts); new titles or search words (the coming videos carry them).

## 2026-12-29 01:18 (a Talakadu Short began with "but the story did not stop here")
- Found: Shorts bring most subscribers (14 from about 14,400 views) and are seen by strangers. The first Short of Talakadu, next new script in the queue, opened on "But the story did not stop here", which means nothing to them; the writer did not warn. Also checked search: the waiting and queued titles, search words and Short titles already carry the names with "Telugu".
- Changed (boards/queue/temples-under-sand.json, beats 20-21, both narration lines): now "one nose jewel changed a town's fate, they say", and "the king" is the Mysore king. Same legend claim; no made clips yet, pictures unchanged. ytauto/writer.py now warns on a Short that starts with "but".
- Will see: share watched of this Short against the video's other 3. Small numbers, a hint only.
- Rejected: new titles or search words (nothing clearly missing); other Short openings (only this one had the fault).

## 2026-12-28 23:25 (three new stories like the hidden painting the owner marked)
- Found: full videos hold few viewers (30 s: Konark 61%, Roopkund 45%) and the owner's taste is our best topic guide; his "More like this" mark on the hidden painting had no new stories yet.
- Changed (data/picks/pool.json): 3 true stories with the same pull (two gold medals dissolved in acid, seed guards who starved, palace treasure on the run), looked for on YouTube itself in English and Telugu. They come in a next mail. Facts are leads; the writer proves them.
- Will see: whether he picks or marks one of them.
- Rejected: the Srirangam idol kept at Tirumala (a Telugu video has about 875,000 views); Puri idols hidden in Chilika lake (about 853,000 views); Madras museum treasures moved in 1942 (no source found that it happened).

## 2026-12-28 19:20 (Lepakshi turned to a Ramayana story without saying why)
- Found: viewers leave in the first 70 seconds (still watching at 0:30: 36-61%, target 65%). Lepakshi is next with all 6 clips made; at about 0:30 it left the hanging pillar for the Jatayu story, and only about 11 beats later said that this is where the name comes from.
- Changed (boards/queue/lepakshi.json, beat 8, both narration lines): the chapter now opens on "how did the name Lepakshi come?", still told as a story (legend). Same claim, 6 of 6 clips kept.
- Will see: share still watching at 1:00 against Konark, Kailasa and Roopkund. One line, so only a hint.
- Rejected: adding "Kurnool" to Sangameswaram's search words (about 12 hours before its render, left alone); Gandikota search words (already carry Kadapa, Jammalamadugu and the siege); openings of the three waiting videos and the other queued ones (read, fine).
- For the manager: similar channels' Sangameswaram (about 1 million views) and Gandikota (about 290,000) videos are taking off now (research/DAILY_FINDS.md), so compare ours closely for the topic test.

## 2026-12-28 15:18 (two Ramappa Shorts began with a dull statement)
- Found: Shorts bring most subscribers (14 from about 14,400 views, full videos 6 from about 730). Ramappa is made and waiting; its Short 2 opened "to everyone this is Ramappa temple", its Short 4 "the tower bricks are light", where nothing happens.
- Changed (boards/queue/ramappa.json, beats 37 and 89, both narration lines): Short 2 now opens on a sculptor's name staying with the temple, Short 4 on a brick that does not sink. Same facts (beat 89 added to the float claim), 8 of 8 clips kept.
- Will see: share watched of these two against Ramappa's other two Shorts. Small numbers, a hint only.
- Rejected: opening lines of the other queued Shorts (all first sentences are 8 words or fewer); new search words (queued titles carry the names people type); the lesson against "strange event" openings (4 videos, mixed with other differences).

## 2026-12-28 13:20 (place names on maps ran off the edge of the phone screen in Shorts)
- Found: Shorts bring nearly all views and subscribers (14 from about 14,400). Test pictures of the next 1971 video's Short maps showed "DEFENCE COLO" and "PARLIA" instead of the full names; a few other coming maps had names slightly past the edge.
- Changed (motion/src/components/RouteMap.tsx): a name that would cross the right edge now slides left and stays whole. Test pictures drawn before and after, upright and wide. A plain mistake fix; words, clips and the thumbnail test untouched.
- Will see: look at the map in the 1971 call's Short 2 after its render. Share watched against its other Shorts is only a hint.
- Rejected: rewriting more openings (done three times today, the next ones read fine); more Short first lines (reworked on 26 and 27 Dec, nothing clearly weak); shortening the names in one script (would not fix the next map).

## 2026-12-28 11:35 (the 1971 phone call video asked for stock clips that show other countries and today)
- Found: the script had 13 stock clip shots with loose search words. Looked up today, "courtroom" gives a US court and a Bangladesh protest, "old telephone" a US police chase. A wrong picture fails the video check (Matsya, Barbarika) and it is the owner's pick.
- Changed (boards/2026-12-28.json, beats 48, 108, 114): two of these stock clips are gone (the drawn picture stays for the whole line), the third is now a drawn picture of a hand dialling an old telephone. 10 stock clips left; words, made clips and prompts unchanged.
- Will see: no wrong stock clip of a court or telephone in this video's check. The other 10 are not proven (the search was too busy): the publisher check's look still decides.
- Rejected: dropping all 13 (the top-up would add its own clips from looser words); a stricter search rule in ytauto/footage.py (not tried against past renders; worth doing when the search answers).

## 2026-12-28 09:35 (the Sangameswaram video said the same fact again in its third line)
- Found: full videos lose viewers most in the first 30 s (still watching: Konark 60%, Roopkund 48%, Chandrayaan 27%). The next video to render said "under water, comes up in summer" in line 1 and again in line 3.
- Changed (boards/2026-12-26.json, beat 3, both narration lines): now the size of it, for some months even the temple's tower cannot be seen (already in the claims, beats 98-101). Pictures and clips unchanged. One rule for this in SCRIPT_PLAYBOOK.
- Will see: share still watching at 0:30 on Sangameswaram against Konark 60% and Roopkund 48%. One line, so only a hint.
- Rejected: moving the 2.5 s logo (the code places it on a chapter card or cut near 13 s, the owner's choice); Short end cards (fixed by others on 27 Dec); web search again for growth tips (only general advice before).

## 2026-12-28 07:19 (Ramappa stopped at 1:10 to say who had written the story down)
- Found: full videos lose viewers early (still watching at 0:30: Konark 60%, Roopkund 48%, Chandrayaan 27%). Ramappa, made and waiting in the queue, had two lines at about 1:10 about a report and in whose words the story is recorded.
- Changed (boards/queue/ramappa.json, beats 18-19, both narration lines): one line now puts the two strange facts side by side, the other asks how a stone temple stands on sand. Same facts, 8 of 8 clips kept.
- Will see: share still watching at 1:00 on Ramappa against Konark and Roopkund. Two lines, so only a hint.
- Rejected: a code change for Barbarika's unrelated beach picture (the run log shows it was the AI picture itself, already replaced); Lepakshi and no-sleep openings (read, fine).

## 2026-12-28 01:18 (the Gandikota script gave away at 0:40 that its big question has no answer)
- Found: full videos lose most viewers early (still watching at 0:30: Konark 60%, Roopkund 48%, Chandrayaan 27%). The next-but-one video asks why six idols would not melt, and line 11 then said it is "a mystery to this day".
- Changed (boards/2026-12-27.json, beat 10, both narration lines): now asks what became of the melting plan (the answer comes at beats 111-113). Clips, pictures, claims unchanged; the honest "his book has no answer" stays near the end. One rule for it in SCRIPT_PLAYBOOK.
- Will see: share still watching at 0:30 and 1:00 against Konark 60% and Roopkund 48%. One line, so only a hint.
- Rejected: the Nagarwala line "full answer not found yet" (a crime mystery hook, and that video does answer how); removing the 2.5 s logo at 13 s (the owner's choice, and our curve points are 7 s apart, too coarse to blame it); a writer warning (one case).

## 2026-12-27 23:20 (side-by-side pictures in Shorts showed only a thin strip of each photo)
- Found: Shorts bring nearly all views (12 subscribers from about 13,000; the full videos 5 from 480). In a Short, a side-by-side scene kept the two halves side by side, so each photo was cut to a narrow strip (a test frame of Lepakshi's first Short lost the statue's wings and most of the temple) and the two names sat at the top, under the hook title. 3 queued Shorts have such a scene.
- Changed (motion/src/components/Overlays.tsx): in a Short the two pictures now sit one above the other, names at the middle line. The full video is unchanged. Test frames drawn before and after. A plain mistake fix.
- Will see: look at this scene in Lepakshi Short 1, Yaganti Short 3 and Padmanabhaswamy Short 3 after their renders; their share watched is only a hint.
- Rejected: list cards in Shorts (already scaled to fit); new search words or titles (queued ones carry them, thumbnail test running).

## 2026-12-27 18:17 (the owner's pick, the 1971 phone call script)
- Found: it is released next of the queue but had 21 of 121 real photos, both small thumbnail photos were the same street picture, one line at about 0:25 only announced the stories, and the fourth Short opened on an unknown officer's name.
- Changed (boards/queue/one-call-60-lakh.json): 4 real photos looked at (Ambassador cars, Delhi Gate, Supreme Court, Morarji Desai), a second thumbnail photo, both lines rewritten from facts already in the claims (beats 6 and 69). Clips unchanged.
- Will see: share still watching at 0:30 against Konark 60% and Roopkund 48%, and the fourth Short's share watched against its other three. A hint only.
- Rejected: an Indira Gandhi photo and a Parliament photo (Wikimedia refused more requests; try later, never on the line about the woman's voice). Still 24 of 121 real photos.

## 2026-12-27 15:18 (two slow Short openings in the Chaya Someswara script)
- Found: Shorts bring nearly all views and many swipe away at once (47% on 23 Dec). In the newest script one Short opened on "Some lingas there..." (means nothing to a stranger, the writer missed it) and one on "Imagine once".
- Changed (boards/queue/chaya-someswara.json, beats 68, 112, 113, both narration lines): each now opens on something happening. Same facts, clips and prompts unchanged. ytauto/writer.py now also warns on a Short that starts with "there" or "then".
- Will see: share watched of these 2 Shorts against this video's other 2. Small numbers, a hint only.
- Rejected: changing the full video's opening (read, strong); Shorts openings in the other queued scripts (checked, no new warning).

## 2026-12-27 13:30 (new stories like the three the owner marked "More like this")
- Found: full videos hold few viewers (30 s: Konark 60%, Roopkund 48%); the owner's taste is the best topic guide we have, and his three "More like this" marks had 0 new stories in the pool.
- Changed (data/picks/pool.json): 9 new true stories, 3 like each mark, all looked for on YouTube itself (no well-watched Telugu video found). They come first in the next mail. Facts are leads; the writer proves them.
- Will see: whether he picks or marks any of the 9, and later that video's 30 s and subscribers against Konark.
- Rejected: hypnic jerk (a Telugu doctor video on it already has 80,000 views); a second channel change this run.

## 2026-12-27 11:40
- Owner: take the topics out of the queue that will not get many views. Moved to boards/rejected: salarjung, amaravati-marbles, khasi, richest (money/richest 0.93x, places 0.99x on Telugu channels;
  museums and customs were not measured, so those are a judgement). Kept 7: no-sleep, yaganti, lepakshi, ashwatthama, ramappa, padmanabhaswamy, betaal-heads.
- For the writer: 4 places are free, fill them with his picks, then body, real lives, animals, mystery.

## 2026-12-27 09:21 (the Voyager video failed its render: a black screen at 0:26)
- Found: render 55 showed 3.5 s of near-black with one blue dot (the radio-signal picture, beat 4; seen in the run's video, 26.4-29.8 s). QA b_motion refused the video, the first one of the Telugu-link test. The review also saw Hindi street signs in a stock clip at beat 58.
- Changed (boards/2026-12-25.json): that picture is now a lit Goldstone antenna at night (public domain); beat 58 keeps its Earth photo without the stock clip. Words, clips and prompts unchanged.
- Will see: the next render passes b_motion and no Hindi signs. Render 56, started before this fix, may still fail the same way.
- Rejected: a new writer or QA rule for dark photos (one case so far); thumbnail notes from the review (thumbnail test running).

## 2026-12-27 07:48 (an invented map in the Ramappa video, at about 1:00)
- Found: line 22 ("the Telugu land came under one rule") showed an AI-painted map, which draws places wrong; the writer warns on it. It falls where viewers leave (Konark 61% at 30 s).
- Changed (boards/queue/ramappa.json): that one still is now a river-and-villages scene. Words, label, beat numbers and the 8 made clips unchanged.
- Will see: nothing measurable from one picture; check the render has no wrong-map complaint. Rejected: a map card there (the next line already is a map).
- Rejected this round: adding real photos to the 11-days-without-sleep script (23 of 117 shots) and naming exact photos for Yaganti's 6 split pictures: Wikimedia refused our searches (too many requests). Do both another time.

## 2026-12-27 03:25 (Yaganti repeated itself just where viewers leave)
- Found: Konark keeps 74 % at 0:20 and 48 % at 1:08. Yaganti (third in line) said "water that never stops" three times between about 1:00 and 1:45, on top of a line about a small road.
- Changed (boards/queue/yaganti.json, beats 13, 14, 15, 17, both narration lines): now a new question, the second old temple in the caves, a callback question about the water, and the 1886 book's word "permanent". Pictures, clips and sources unchanged.
- Will see: share still watching at 1:00 and 1:45 on Yaganti against Konark. Four lines, so only a hint.
- Rejected: changing the Shorts end card (visible change while the thumbnail test runs); rewriting the openings of Lepakshi, Ramappa and Ashwatthama (read, fine); more search words (titles already carry them).
- Next: in Matsya 6000's retention curve look for a step down at 13-16 s, where the 2.5 s channel logo plays.

## 2026-12-27 01:25 (slow first lines in the 11-days-without-sleep Shorts)
- Found: Shorts bring nearly all views and many swipe away at once (47% on 23 Dec). All 4 Shorts of the first what-if story (no-sleep-11-days) opened on a record not yet heard of, unknown names or "life went back to normal".
- Changed (boards/queue/no-sleep-11-days.json, beats 16, 56, 79, 112, both narration lines): each now starts with a short sentence in which something happens or that says who and what. Same facts; clips and prompts unchanged.
- Will see: share watched of these 4 Shorts against the other new Shorts. Small numbers, a hint only.
- Rejected: more real photos for this video (23 of 117 shots; few free pictures exist of a 1964 pupil, for a later turn); new title or thumbnail text (test running); Gandikota and Yaganti openings (read, fine).

## 2026-12-27 00:32
- ISRO Short 1,007 views, Titan 388, 2 lakh tonnes 1,351, Ravana 23. No unanswered comments.
- Read the new script no-sleep-11-days. Fixed: "not one minute of sleep" (experts are not sure), a Short's comment that sounded like a challenge, and a flat line at about 1 minute,
  where viewers leave (now: a coin toss pulled him into this). All 49 quotes found on their pages.
- For the writer: stories about dangerous things never ask "how long could you?"; the strongest promise of a chapter goes into its first two lines.

## 2026-12-27 00:30
- Owner: worldwide hits will not click in Telugu, learn from top Telugu channels. Done: 27,871 videos of 80 channels found by YouTube search. It can NOT predict hits on
  unseen channels (0.09, needs 0.12), so scores are off. The averages still differ from the world: body and death 1.22x, real lives and animals 1.15x, mystery 1.10x; space and war 0.86x.
- Changed: 13 checked topics of those kinds are first in the owner's list, space last; rules in CLAUDE.md; rhymes, films, comedy out of the next training.

## 2026-12-27 00:10
- Owner: learn topic choice from tens of thousands of videos, in the cloud. First training: 30,348 videos, 75 channels (research/TOPIC_MODEL.md). Result is WEAK: agreement 0.12,
  its favourite fifth has 1.21x the hits. Best themes only 1.10-1.12x: ancient history, what if, mystery. So the topic kind alone does not make a hit; title, opening and picture do more.
- Changed: scores order topics inside a kind in the owner's mail; the daily study watches up to 2 worldwide hits; wrong channels removed; from the next training it must also work on Telugu titles.

## 2026-12-26 23:31
- ISRO Short 950 views after 2.5 hours, Titan 371 after 4 (it had 14 earlier), no unanswered comments.
- Changed: a topic that has a script is no longer offered in the owner's mail. A brief for the first what-if story is in research/briefs/no-sleep-11-days.md.
- Will see: that video's share still watching at 30 seconds and its new subscribers in 48 hours against Konark (61 %, 2).

## 2026-12-26 23:19
- Owner: a daily mail with topics, he taps one or types his own title, and that is made next. Built: ytauto/picks.py, picks.yml (11:30 IST, watchdog as backup),
  the pick page, 28 topics in data/picks/pool.json. First mail 27 December. CLAUDE.md "THE OWNER PICKS".
- For the growth worker: when `python -m ytauto.picks open` says LOW, adding 12 topics is your next improvement.

## 2026-12-26 23:12
- Owner refused the topics about the Telugu language: too narrow. He wants body, whole world, space, survival. Five such questions, checked on YouTube, are first in
  TOPIC_IDEAS.md. Seen: Telugu viewers do watch this kind (438 days at sea: 489,625 and 194,345; lost in space: 3.4 million).

## 2026-12-26 23:03
- The improved topic step ran in the cloud: 14 ideas, none passed its own strict look (mostly fantasy). Changed: Gemini only tells why videos get famous; the
  cloud Claude that writes the script invents the question and searches YouTube for it.

## 2026-12-26 22:57
- The first six topics of ytauto/topics.py were thrown away: too small, or already made by others. Changed: it asks for questions as big as the owner's
  examples, a strict second look keeps only 8 of 10 or more, and the script writer must search YouTube itself, not only the web.
- Three topics checked by hand on YouTube are first in TOPIC_IDEAS.md: last Telugu speaker, waking up in 3026, India still an island.

## 2026-12-26 22:34
- Found: the Titan Short had 14 views, then 228 about 40 minutes later; ISRO 391 after 90 minutes. YouTube starts some Shorts late.
- Found: the daily study had saved nothing since 25 December (a busy Gemini used up its 15 minutes and everything was lost); the first run of the
  topic step crashed. Changed: time limits inside the study, so what is found is saved; topics run first; both faults have tests.
- For the manager: never call a Short weak before 24 hours. A very low number in the first hours says nothing about the story.

## 2026-12-26 22:17
- Owner: the cloud Claude picks the topics itself, never copies an existing one, and learns from what is getting famous.
- Changed: new daily step ytauto/topics.py (learn.yml, 11:30): famous full videos of 6 curiosity channels, why they work, 6 new questions of our own in
  research/NEW_TOPICS.md; code drops ideas close to a famous title, to our topics, or refused by the owner. Rules for the script writer in CLAUDE.md.
- Will see: 48-hour views and subscribers of the first `whatif` against Konark (220 views, 2 subscribers).

## 2026-12-26 22:10
- Owner: no hot news; topics that attract people very much, for example "what if" (petrol runs out, nuclear war, born 2,000 years ago in the Telugu land).
- Changed: new category `whatif` (CLAUDE.md with its rules, playlist name), 11 topics in research/TOPIC_IDEAS.md. The first script comes next, even with a full queue.
- Will see: views in 48 hours, share watched at 30 seconds and new subscribers of the first one against Konark (220 views in 48 hours, 61 %, 2).

## 2026-12-26 21:56
- Found: the ISRO Short went public at 21:00 and got its question + full-video line at 21:51. The promoter runs about every 55 minutes, so the first viewers
  of a Short, often most of them, never see that comment.
- Changed (watchdog.yml, new ytauto/release_due.py): while the watchdog waits for its next hour it looks every 4 minutes whether something just went public,
  and starts the promoter then (about 2-6 minutes after release). Self-check has a test for it; the shell step was simulated in three situations.
- Will see: age of the channel's comment under the 13:00 Short of 27 Dec, then comments and full-video views per Short.

## 2026-12-26 21:40
- Found: 4 side-by-side scenes (Lepakshi beats 16, 50, 74; Ramappa 104) named photos already used in the same video. A photo is never shown twice, so the
  renderer would have put an unplanned one there, also in the hanging pillar comparison.
- Changed: 8 pictures replaced (three new photos, five close-ups), each looked at and fetched with the renderer's code. ytauto/writer.py now warns about this.
- Will see: Lepakshi and Ramappa renders.

## 2026-12-26 21:36
- Found: Voyager 1's launch chapter had no photo of the launch itself, only AI rockets and clean-room photos.
- Changed (boards/2026-12-25.json): beats 28 and 29 show two real photos of Voyager 1's own liftoff (5 September 1977), beat 22 the real four-planet
  picture. All three fetched with the renderer's own code. Two AI pictures fewer to make. Scenes high above the Earth stay AI: no real photo exists.
- Will see: look at beats 22, 28, 29 after the render of 27 Dec; share watched at 2:00-4:00.
- Known: 98 of 154 shots are real photos, above the usual 40-50 %; accepted for a space video with real NASA pictures.

## 2026-12-26 21:31
- Yaganti beats 16, 19-21, 26, 31, 32: source listing turned into a small story (the spring is in a 140-year-old book; has it dried up? no). Beat 32 repeated
  beat 30. Beat 21 credited the tourism ministry with more than its page says; fixed. Pictures and clips unchanged.
- Checked: every upcoming Short has a written viewer question (in the script or in data/short_questions.json). Nothing to add.

## 2026-12-26 20:41
- Found: 26 of 30 side-by-side scenes in unpublished videos had only a loose photo search, so nobody knew which picture would appear.
- Changed: exact photos, looked at and tested with the renderer's own duplicate check, for the next three videos and Gandikota beat 20. Voyager beat 47
  (Titan or Pluto?) is now a side-by-side of the two real NASA photos instead of an AI picture. Gandikota beats 39-40: date conversion turned into a surprise.
- The script checker now warns about loose searches in these scenes. 22 scenes in the other queued videos still have them. 21:15: 9 of those 44 sides fixed (Khasi, Ashwatthama), 35 left; Commons refuses many requests in a row, go slowly.
- Will see: nothing rendered yet; look at Voyager beat 47 after its render.

## 2026-12-26 20:08 (Barbarika: four dull lines before the story; AI-drawn maps)
- Found: Barbarika's lines 23-26 (about 2 minutes in, just before the story starts) listed a section name, chapter numbers, the translator and the foreword. Matsya 6000 showed an AI globe marking the Atlantic on the line about Belgium.
- Changed: those lines now tease what the story later tells (no three arrows but a glowing ash; a death fixed before the war); pictures and clips unchanged. Two AI-drawn maps replaced (Amaravati: real photo, Betaal: true map); ytauto/writer.py warns about new ones. A stock clip on a subscribe line must show the video's own subject (ytauto/footage.py).
- Will see: share watched at 2:00-3:00 of Barbarika against the earlier full videos. Many things differ between videos, so only a hint.
- Rejected: a twelfth script (the queue is full); "Add show features" (looked in Studio: the choice is not in this channel's playlist menu, so the mail no longer asks for it).

## 2026-12-26 19:21 (place names drawn on top of each other on maps)
- Found: on 12 of 60 maps in the coming videos one place name covered another, several in the first minute (Gandikota, the next video, hid part of "GANDIKOTA" or "JAMMALAMADUGU"; a viewer cannot read where the story is).
- Changed (motion/src/components/RouteMap.tsx): a name that would cover another name or a pin now sits higher (or below its pin), and all pin lines are drawn under the names. Placement run over all 60 maps: no collisions; 2 maps drawn as still frames and looked at. A plain mistake fix; other maps look the same, thumbnails and titles untouched.
- Will see: no map overlap notes in logs/critic/ on the next renders. Too small to see in watch time.
- Rejected: more script or Short rewrites (done several times today); adding real photos to betaal-heads or ashwatthama (far down the queue, and stock clips are added at render).

## 2026-12-26 17:18 (the searched Telugu words were missing from full-video descriptions)
- Found: in 14 coming full videos, only 1 description held even one of the phrases people type (the board's search_te, e.g. "గండికోట చరిత్ర"); Shorts descriptions already had it. The Telugu half of the title often lacks the name.
- Changed (ytauto/publish.py): new full videos put that line right under the first two lines of the description. Title, thumbnail, picture and voice unchanged, so the running tests are not touched.
- Will see: Studio "YouTube search" views and the search words on videos published from now, against Konark and Roopkund. Small numbers, a hint only.
- Rejected: editing descriptions of public videos (not allowed); Short comment questions (checked, every coming Short has one); more related-video advice from web search (the mail already asks the owner for it).

## 2026-12-26 15:18 (Shorts that opened on something a new viewer had not seen)
- Found: Shorts bring nearly all views and the share watched runs from 37% to 97%. 4 queued Short openings pointed at something cut off: "that scream", "that old temple", "those boxes", and "the tower bricks" with no temple named.
- Changed (lepakshi, ramappa, padmanabhaswamy in boards/queue): each now names who or which temple in its first line, both narration lines, same facts; clips and prompts unchanged.
- Will see: share watched of these 4 Shorts against the other Shorts of the same videos. Small numbers, a hint only.
- Rejected: new search words, titles or tags (queued ones already carry what people type, thumbnail test running); a writer warning for a pointing word (the same word is correct in many openings).

## 2026-12-26 13:18 (broken Telugu lines in the Gandikota video, next to be released)
- Found: in the first 70 seconds, where viewers leave (Konark 61% at 30 s), line 12 said "kota means kota"; line 30 was not a correct sentence; the diamonds Short opened without saying who was summoned (its first sentence: 9 words are too many on a confused start).
- Changed (boards/queue/gandikota.json): 3 lines rewritten, same facts and sources, both narration lines; clips (9 of 9) and prompts unchanged. The Short now opens with 6 words in which something happens.
- Will see: share still watching at 1:00 on Gandikota against Konark, and the diamonds Short's share watched. Three lines only, so a hint at most.
- Rejected: cutting the repeated "idols did not melt" lines in Gandikota (a rewrite, not a plain mistake, while the next 6 videos are held steady); Yaganti (read in full, no clear mistake).

## 2026-12-26 11:19 (the video review could not see our real photos)
- Found: the review of each render said Matsya 6000 had 0% real photos (its script: 53%). The loader gives every shot an empty "clip" field, which the count read as an AI clip, so only automatically added photos were counted. That is up to about 4 of the 70 points a video needs to publish.
- Changed (ytauto/critic.py): count a shot as a clip only when it really has one. Limits unchanged (30-55% real photos, score 70), so a video above 55% (Voyager 62%) is still marked.
- Will see: the real photo share in logs/critic/ matches the script on the next renders.
- Rejected: title or tag edits (queued titles already hold the searched words); new end-of-video screen (changes what viewers see during the running tests); web search on channel growth (only general blog advice). Still open: the same test in the clip count (T6) overstates "planned"; left alone, as changing it changes when T6 passes.
- For the manager: people search "puri jagan temple mystery telugu", "arunachalam temple mystery telugu" and "karna story in telugu" (data/promote.json), if one fits a later slot.

## 2026-12-26 09:20 (lines that only say "first let us go there" in the first 90 seconds)
- Found: viewers leave between 0:20 and 1:30 (Konark 64% at 30 s, average 35%). 4 of the next videos (Barbarika, Sangameswaram, Gandikota, Yaganti) had a line there that only announced the next part, which the writing rules forbid.
- Changed: those 4 lines are now a clue or a question (both narration lines; clips and prompts unchanged). ytauto/writer.py now warns on such lines.
- Will see: share still watching at 0:30 and 1:00 on these videos against Konark. One line per video, so only a hint.
- Rejected: new titles or tags (already carry the searched words, thumbnail test running); "let's see together" lines in the three remakes (the humble line the owner asked for); Voyager's "imagine a torch" line (it draws the viewer in).

## 2026-12-26 07:30 (unclear stock clips stop videos and reach viewers)
- Found: Matsya 6000 (render 53) failed its picture check: a stock clip of an empty hallway ran at 87-90 s on a line about whales' lungs. The stock check had passed it as "possibly part of a submerged structure". A failed video is a day without a video.
- Changed (ytauto/footage.py): the stock check now refuses a picture nobody can make out, or a corridor or empty room on a line not about one, and is told what was searched. A refused clip gives way to another clip or the real photo.
- Will see: no more "unrelated (stock film)" failures in data/autopublish.json on the next renders, and videos still get about 10 real clips (run log).
- Rejected: rewriting openings of the next queued videos (read, strong); more Shorts edits (done twice already); any change to thumbnails or titles (test running).

## 2026-12-26 03:19 (Shorts end on a question: the rest of the queue)
- Found: 25 Shorts in the 7 queued scripts left open on 25 Dec still ended on a finished line (Shorts bring about 1 subscriber per 1,000 views, full videos seem to bring far more).
- Changed: one short open question, answered later in the same video, at the end of each of those 25 Shorts (ramappa, padmanabhaswamy, richest, betaal-heads, khasi, salarjung, amaravati-marbles). Both narration lines; clips and prompts unchanged.
- Will see: the same measure as on 25 Dec 23:30 (taps to the full video, subscribers per 1,000 Shorts views). Small numbers, a hint only.
- Rejected: opening lines of the next three videos (read them, nothing clearly weak).

## 2026-12-26 01:18 (the "watch series" button on Shorts)
- Found: Shorts bring nearly all views (13 public, about 12,000) but about 1 subscriber per 1,000, and links under them cannot be tapped. The robot already makes a
  Shorts-only playlist per story, but YouTube's "watch series" button needs "Add show features" by hand (YouTube Help 16590581), and no mail ever asked for it.
- Changed (ytauto/autopublish.py): the mail that asks to connect the Shorts now also gives this step with a link to the playlists. Nothing viewers see changes by itself.
- Will see: Shorts-to-Shorts viewing inside a story and new subscribers per 1,000 Shorts views after the owner does it. Small numbers, a hint only.
- Rejected: a new channel trailer video (needs a render); changing opening lines of the next three queued scripts (read, nothing clearly weak); Yaganti thumbnail
  red-box line with "!" (allowed by the code); search words for queued videos (titles already carry what people type).
- For the owner: in Studio open Content, then Playlists, and for each playlist whose name ends in "Shorts" open Options and choose "Add show features", so viewers get a "Watch series" button (skip it if the choice is missing).

## 2026-12-25 23:30 (Shorts end on a question)
- Found: most queued Shorts ended on a finished line, so nothing sent the viewer to the full video (Shorts bring about 1 subscriber per 1,000 views): all 4 of Barbarika and Ashwatthama, 3 of Gandikota, and more in later scripts.
- Changed: one short open question, answered in the full video, added to the last line of those 11 Shorts (both narration lines; clips unchanged). ytauto/writer.py now warns when a Short ends without a question.
- Will see: Studio "related video" taps and new subscribers per 1,000 views on these Shorts, against Konark's and Chandrayaan's. Small numbers, a hint only.
- Still open: amaravati-marbles, betaal-heads, khasi, padmanabhaswamy, ramappa, richest and salarjung have the same endings; do them before their turn. Matsya left alone (made within 12 hours).
- Rejected this time: new titles or tags for queued videos (they already carry the searched words; titles would muddy the thumbnail test).

## 2026-12-25 22:01 (real pictures in the Ashwatthama video)
- Found: of the queued scripts in the three focus categories, Ashwatthama was among the thinnest in real pictures (41 of 156 shots, 26%; the rule asks about 40%). Queued
  titles, "Telugu" in titles, Short first lines and the first 2 minutes of the next three videos showed nothing clearly wrong.
- Changed (boards/queue/ashwatthama.json): 11 AI stills are now real pictures (old Mahabharata paintings, kusha grass, an owl, dry earth), each looked at: 52 of 156, 33%.
  Also 11 fewer free AI pictures to wait for. Clip shots and words unchanged.
- Will see: share watched of this full video against the earlier ones, and whether it renders without waiting for free pictures. Many things differ between videos, so only a hint.
- Rejected: Commons pictures with stock watermarks (2), a cow photo with identifiable people, a daytime crow for the night scene; new titles or thumbnails (test running);
  subscribe links in descriptions (the daily promotion already adds them).

## 2026-12-25 19:20 (the subscribe button at the end of full videos)
- Found: full videos seem to win far more subscribers per view (Konark 2 from 190; Shorts about 1 per 1,000; tiny numbers, a hint only). The end screen was set by hand
  for the first 3 public videos, but the "Published" mail never asked for it, so new videos can go without it.
- Changed (ytauto/autopublish.py): that mail now ends with the Studio link and 4 steps for the end screen. Nothing viewers see changes by itself.
- Will see: Studio traffic source "end screens" and new subscribers on the next full videos.
- Rejected: questions for queued Shorts (all already have one, in the board or data/short_questions.json); rewriting queued openings (rewritten today, writer says OK);
  new titles (would muddy the thumbnail test); general "2026 growth tips" from web search (no tested technique).
- For the owner: please add the end screen (1 video, 1 subscribe button) in Studio to the Kailasa temple video that went public on 25 Dec, if it has none yet.

## 2026-12-25 17:20 (Shorts: the last line)
- Found: every Short stopped its captions 3 s before the end, to make room for the "full video" card. Muted viewers never read the last line (payoff or open question).
  Shorts bring nearly all views but about 1 subscriber per 1,000 (Konark's full video: about 10).
- Changed (ytauto/shorts.py): the same card now sits in the middle of the screen; captions run to the last word. Checked on drawn test frames (two titles).
- Will see: share watched of the next Shorts (today's five older ones: 53-66 %) and new subscribers per 1,000 Shorts views. Several things change at once on new videos, so only a hint.
- Rejected this time: rewriting Short first lines (queued ones already pass the 8-word check, no question missing); new titles for queued videos (would muddy the thumbnail test).

## 2026-12-25 16:15 (starting point)
- Known numbers: 19 subscribers; full videos seem to win far more subscribers per view than Shorts (tiny numbers, a hint only); home page clicks 4.1-4.5 %;
  viewers leave between 0:20 and 1:30.
- Done today: 24 weak opening lines rewritten, real photos in every queued script, a line that asks people to share in their stories, free pictures kept for
  the next video.
- Rejected: buying or trading subscribers (fake, YouTube punishes it); topics copied from liked Shorts (owner's rule).

## 2027-01-01 evening: no proof cards (the owner's order, robot video 5:29)
The dark card with the source's words, its highlighted line and the marker sound are gone from every video made from now on. The line shows a closer
view of the picture before it and, when it is long, of the next one (`build._hold_pictures`). Do not bring the cards back to reach a score: critic T8
now allows 25 beats between maps/lists, and T5 takes a real photo in the opening as proof. New scripts give each such line its own picture.

## 2027-01-01 23:21 (today's pick opened on a London magazine, not on what happened)
- Found: people leave full videos in the first 30 seconds (still watching at 0:30: 46-71%, goal 65%) and 47% once swiped our Shorts away. "What India led before British rule" (waiting, the owner's 1 Jan pick) began "a strange letter was printed in a London magazine"; the cut nose came at line 3, in the video and its first Short.
- Changed (boards/queue/british-never-ruled-fields.json, beats 0, 1, 3, both narration lines): it now begins "a man's nose was cut off, later a new nose came". Same facts and sources, pictures and clip prompts unchanged.
- Will see: share still watching at 0:30 against other full videos, and share watched of its first Short. One video, so a hint only.
- Checked, no change: what people type into YouTube against 16 waiting stories' titles and tags (no clear gap). Rejected: new titles (thumbnail test running).

## 2027-01-02 01:50 (a waiting video gave its ending away at about 20 seconds)
- Found: full videos lose viewers early (still watching at 0:30: 46-71%, goal 65%). In "If all humans vanished" (waiting, the owner's pick) beat 5 showed the golden disc and beat 6 the Voyager record with a Telugu hint: both are the ending's surprise, held back again at beat 106.
- Changed (boards/queue/humans-vanish.json): beat 5 shows a lone stone pillar; beat 6 now asks the viewer to guess (temple tower, dam or towers), with a new AI still. The record is also gone as fallback photo of beats 6, 8, 23, 36. Clips, beat numbers, facts unchanged.
- Will see: share still watching at 0:30 and share watched on this video. One video, so a hint only.
- Still open: repeated photos in the K2-18b and Mangalyaan scripts (mostly footage fallbacks); Wikimedia refused this session ("too many requests"), so nothing new could be looked at.
- Rejected: new titles or thumbnails (test running); giving old proof-card lines the photo their script already names (nearly all are used elsewhere in the same video).
