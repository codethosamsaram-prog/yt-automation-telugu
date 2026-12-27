# Lessons from our own videos

Written by `ytauto/learn.py` every day at 11:30 IST; last 27 Dec 2026, 12:34. Do not edit by hand.
**Sure** = enough videos on both sides: follow it. **Hint** = few videos: use it only to choose between two equal ideas.
About 1 video in 5 may try something new on purpose. Hard rules in CLAUDE.md always win; never pick a topic because a Short was liked.

## Full videos (5 public, 3 old enough to compare at 48 hours)

- No clear difference yet.

| Video | 48 h views | now | clicked (all) | clicked on home page | watched | new subscribers |
|---|---|---|---|---|---|---|
| ఈ గుడి ఓడల్ని లాగేసిందా?! | 220 | 312 | 1.2% | 4.2% | 33.1% | 2 |
| ఈ గుడిని మనుషులే చెక్కారా?! | - | 185 | - | - | - | - |
| హిమాలయాల్లో అస్థిపంజరాల సరస్సు... గ్రీకులు ఎందుకొచ్చారు?! | 142 | 174 | 1.9% | 4.1% | 22.8% | 0 |
| రష్యా కూలిపోయింది... మనం ఎలా దిగాం?! | 55 | 119 | 2.5% | 5.2% | 14.0% | 3 |
| 6 కిలోమీటర్ల లోతులో ఇండియాకి ఏం కావాలి?! | - | 29 | - | - | - | - |

## Shorts (17 public, 11 old enough to compare at 48 hours)

- **Sure:** kind of story = space: 1.34x more views after 48 h (4 videos against 5).
- **Sure:** publish hour = 18:30: 1.34x more views after 48 h (4 videos against 7).
- **Hint:** publish hour = 18:00: 5.26x fewer views after 48 h (3 videos against 8).
- **Hint:** opening = strange event: 1.67x fewer views after 48 h (2 videos against 7).

| Video | 48 h views | now | clicked (all) | clicked on home page | watched | new subscribers |
|---|---|---|---|---|---|---|
| ఒక్క పిక్సెల్‌తో విక్రమ్ దొరికింది! | 1901 | 1985 | 2.9% | 0.0% | 93.0% | 2 |
| చంద్రుడి మట్టి తమిళనాడులో?! | 1800 | 1880 | 4.3% | - | 75.7% | 0 |
| ఇస్రో 700 సార్లు ట్రై చేసింది! | - | 1602 | - | - | - | - |
| చనిపోయిన విక్రమ్ జవాబిచ్చింది! | 1451 | 1510 | 0.0% | - | 78.5% | 4 |
| నందాదేవి కోపం కథ | 1378 | 1417 | 5.8% | 15.4% | 52.7% | 0 |
| 2 లక్షల టన్నుల రాయి ఎక్కడికి? | - | 1352 | - | - | - | - |
| గుడిని ఇసుకతో నింపేశారు! | 1283 | 1300 | 5.9% | 0.0% | 60.0% | 0 |
| రాతి చక్రమే గడియారం! | 1275 | 1282 | 0.0% | 0.0% | 67.6% | 2 |
| చంద్రుడి మీద నిప్పుల సముద్రం! | 1251 | 1260 | 0.0% | - | 55.1% | 1 |
| 12 ఏళ్ల పిల్లాడు పూర్తి చేసిన గుడి! | 1209 | 1228 | 0.0% | - | 64.1% | 2 |
| ఓడల్ని లాగిన గుడి?! | 1207 | 1218 | 3.1% | 0.0% | 52.6% | 1 |
| ఈ గుడిని చూసి శిల్పే ఆశ్చర్యపోయాడు! | - | 881 | - | - | - | - |
| రక్తం నుంచి పుట్టే రాక్షసుడు! | - | 759 | - | - | - | - |
| టైటాన్ ఎందుకు పగిలింది? | - | 534 | - | - | - | - |
| హిమాలయాల్లో గ్రీకు DNA?! | 240 | 241 | 9.1% | 14.3% | 50.0% | 0 |
| ఒకే విపత్తు కాదు... రెండు! | 43 | 45 | 0.0% | - | 34.7% | 0 |
| కైలాసాన్నే ఎత్తిన రావణుడు! | - | 24 | - | - | - | - |

## Thumbnail test: simple (one picture, name, one question) against full

- Still testing: simple 0 videos, full 0 videos. 4 of each are needed.

## Going wrong now (against EXPECTED_OUTPUT.md)

- ఈ గుడి ఓడల్ని లాగేసిందా?! | Konark Sun Temple Magnet Mystery: thumbnail CTR % on the home page 4.23 < 5.0. Fix: a clearer picture or a stronger question in the title (the running thumbnail test decides the style)
- ఈ గుడి ఓడల్ని లాగేసిందా?! | Konark Sun Temple Magnet Mystery: share still watching at 0:30 0.60 < 0.65. Fix: find the beat at the biggest drop (logs/critic/<board>.json beat start/end) and change the PATTERN that caused it in the writer rules / playbook
- ఈ గుడి ఓడల్ని లాగేసిందా?! | Konark Sun Temple Magnet Mystery: average % viewed 33.12 < 40.0. Fix: find the beat at the biggest drop (logs/critic/<board>.json beat start/end) and change the PATTERN that caused it in the writer rules / playbook
- ఈ గుడి ఓడల్ని లాగేసిందా?! | Konark Sun Temple Magnet Mystery: likes per 1k views 24.79 < 40.0. Fix: find the beat at the biggest drop (logs/critic/<board>.json beat start/end) and change the PATTERN that caused it in the writer rules / playbook
- హిమాలయాల్లో అస్థిపంజరాల సరస్సు... గ్రీకులు ఎందుకొచ్చారు?! | : thumbnail CTR % on the home page 4.11 < 5.0. Fix: a clearer picture or a stronger question in the title (the running thumbnail test decides the style)
- హిమాలయాల్లో అస్థిపంజరాల సరస్సు... గ్రీకులు ఎందుకొచ్చారు?! | : share still watching at 0:30 0.48 < 0.65. Fix: find the beat at the biggest drop (logs/critic/<board>.json beat start/end) and change the PATTERN that caused it in the writer rules / playbook
- హిమాలయాల్లో అస్థిపంజరాల సరస్సు... గ్రీకులు ఎందుకొచ్చారు?! | : average % viewed 22.83 < 40.0. Fix: find the beat at the biggest drop (logs/critic/<board>.json beat start/end) and change the PATTERN that caused it in the writer rules / playbook
- హిమాలయాల్లో అస్థిపంజరాల సరస్సు... గ్రీకులు ఎందుకొచ్చారు?! | : subs per 1k views 0.00 < 3.0. Fix: find the beat at the biggest drop (logs/critic/<board>.json beat start/end) and change the PATTERN that caused it in the writer rules / playbook
