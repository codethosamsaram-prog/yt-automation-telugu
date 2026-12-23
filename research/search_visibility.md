# Can people find us on YouTube? (measured 23 Dec 2026, 23:38 IST, logged out, India)

22 searches, first page of results only.

- Found once: "konark temple magnet telugu" = place 3 (video 1 day old, 194 views). Close word match can beat big channels.
- Not found: "<name> telugu" for Konark, Roopkund, Chandrayaan 3; also not for our own channel name (channel made 27 Nov;
  YouTube says new channels can take a few days, or a common name can hide them). One search timed out.
- Cause fixed 1: the titles did not hold the word "Telugu". Now they do, and `ytauto/writer.py` warns.
- Cause fixed 2: an "en" translated title replaced the Telugu hook for everyone with an English phone
  (seen on the video page, channel page and in search). Removed; `ytauto/selfcheck.py` keeps it out.
- YouTube's automatic dubbing: Telugu can only be dubbed to English. None of the 4 videos checked has a dub.
- Measure the same searches again after about a week (from 30 Dec) before saying whether it helped.

Channel page, DONE 23 Dec 2026: Telugu + English description, country India, keywords, Home tab switched on with the Konark
welcome video, latest videos, Temple / Space / History playlists and Shorts (checked logged out).

End screens, DONE by hand in Studio for the 3 public full videos: "best for viewer" video + subscribe button in the last
11-20 s. The YouTube API cannot set them, so EVERY new full video needs one in Studio after publishing (Details > End
screen > "1 video, 1 subscribe"; start it after the last on-screen card).

Quiz posts (channel's Posts tab): first one live 23 Dec (Konark's sand), then 24 Dec 19:00 (Moon soil) and 25 Dec 19:00
(Roopkund DNA). Facts only from the boards' `claims`; the answer note links the full video. No API for posts either.
Check answers and views after a week before making more of them.

Looked at and left out: GitHub "growth" tools (title/tag generators we already have, or view bots); Hype needs 500
subscribers and the Partner Program; Dailyhunt, Way2News and Lokal: no public way for a small channel to send videos found.
