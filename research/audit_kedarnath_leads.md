# Kedarnath (boards/2026-11-30.json) proof audit: LEADS (not yet opened)

Run 2026-12-12: the session's network policy blocked every source host (en.wikipedia.org, currentscience.ac.in,
pib.gov.in, ndma.gov.in, thehindu.com, britannica.com, asi.nic.in, archive.org, bbc.com, springer, jstor...).
Only web-search result titles were visible, so nothing below has been opened or quoted yet. Open each, copy the
exact sentence into `claims[].quote`, then build the 15+ row table (beats 7, 8, 30-31, 38, 55-66, 70-82, 85-97).

| Claim area (beats) | Lead URL (tier) |
|---|---|
| Chorabari lake, burst morning 17 Jun 2013, drained in 5-10 min, moraine dam (55-68) | Dobhal et al. 2013, "Kedarnath disaster: facts and plausible causes", Current Science 105(2):171-174, https://www.currentscience.ac.in/Volumes/105/02/0171.pdf (strong, .ac.in) |
| Same + rainfall 210 mm in 12 h at Chorabari camp; lake did not re-form (38, 63, 96) | NHESS 15:1597 (2015), https://nhess.copernicus.org/articles/15/1597/2015/nhess-15-1597-2015.pdf (journal; add doi.org link so the writer counts it strong) |
| GLOF model of the event (64-68) | J. Mountain Science 2019, https://link.springer.com/doi/10.1007/s11629-018-4972-8 (strong) |
| Natural Hazards 77(2):769-786 (2015) (64-68) | https://ideas.repec.org/a/spr/nathaz/v77y2015i2p769-786.html (lead to the doi) |
| Temple trust's own 2013 account (77-82) | https://shrikedarnathcharitabletrust.uk.gov.in/Naturalcalamities2013 (strong, .gov.in) |
| Uttarakhand gov reports (deaths, rescue) (87-94) | https://cdnbbsr.s3waas.gov.in/s34a06d868d044c50af0cf9bc82d2fc19f/uploads/2025/08/20250805999454833.pdf and .../202508051930025240.pdf (gov hosting) |
| Climate background, "several thousand drowned" (87) | https://e360.yale.edu/features/unnatural_disaster_how_global_warming_helped_cause_indias_catastrophic_flood (strong, .edu) |
| Lake at 3,960 m, ~2 km upstream (55, 58) | https://dialogue.earth/en/climate/death-of-chorabari-lake/ (other; 2nd source only) |

Still to find: altitude 3,583 m and highest jyotirlinga (7-8), Rawal from Karnataka Veerashaiva (22), Thevaram (21),
Adi Shankara (25-26, legend), Pandava/bull legend (9-16, legend: needs a strong/news source recording it),
Gandhi Sarovar ashes (57), 6,054 deaths / 934 locals (87-88), 110,000+ evacuated, ITBP 33,000 (92-93),
25 Jun helicopter crash, 20 dead (94), NIM rebuilding (97). Beat 4 says "Wikipedia kooda ide chebuthondi": change it
to cite the paper/trust page once opened (Wikipedia is weak).

Run 2026-12-16: still blocked (curl: en.wikipedia.org, currentscience.ac.in, nhess.copernicus.org, uk.gov.in, yale.edu,
britannica.com, archive.org, thehindu.com, pib.gov.in, unesco.org all refused by the network policy; WebFetch: DNS fails).
New leads from search titles only (NOT opened):
- Natural Hazards, doi 10.1007/s11069-015-2076-0 (https://link.springer.com/article/10.1007/s11069-015-2076-0)
- Landslides, doi 10.1007/s10346-015-0584-3: "lake outburst and debris flow" caused most fatalities
- Search snippet attributes to Singh et al. 2015: 115 mm between 05:00-17:00 IST on 16 Jun, 325 mm in 24 h. This
  differs from the "210 mm in 12 h" lead above: check which paper says what before beat 38/63 states a number.
- Dobhal is quoted (news) blaming an avalanche into the lake on the morning of 17 Jun: a 2nd cause to mention as
  "experts disagree" if the sources hold.

Run 2026-12-16 15:21 UTC: still blocked (curl: en.wikipedia.org, currentscience.ac.in, pib.gov.in, thehindu.com,
britannica.com, archive.org, badrinath-kedarnath.gov.in, uttarakhandtourism.gov.in, nrsc.gov.in, rudraprayag.nic.in,
nidm.gov.in refused; WebFetch DNS fails). Only pypi.org and api.github.com are reachable. No claims added. Fixed the
offline part instead: 23 -> 25 clips (owner's 2026-12-16 rule) by restoring the builder's own clips on beats 19 and 55;
the 23 existing clip shots are unchanged.
More leads to open: badrinath-kedarnath.gov.in (Rawal, winter seat Ukhimath, 3,583 m), pib.gov.in 2013 releases
(110,000+ evacuated, ITBP rescues, 25 Jun Mi-17 crash), NRSC/ISRO post-flood satellite report (beat 95).

Run 2026-12-17 00:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, currentscience.ac.in, pib.gov.in, thehindu.com,
britannica.com, archive.org, doi.org, ndma.gov.in, bbc.com; WebFetch DNS fails). No claims added; queue writing stays paused
because the audit must pass first.

Run 2026-12-17 03:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, currentscience.ac.in, pib.gov.in, thehindu.com,
britannica.com, archive.org, doi.org, nhess.copernicus.org, link.springer.com, commons.wikimedia.org; WebFetch DNS fails).
No claims added. All 4 boards (2026-11-30, kailasa, konark, ramappa) still INVALID for 0 claims; queue writing stays paused.

Run 2026-12-17 06:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, currentscience.ac.in, pib.gov.in, thehindu.com,
britannica.com, archive.org, doi.org, nhess.copernicus.org, uk.gov.in, yale.edu, bbc.com, commons.wikimedia.org; WebFetch DNS
fails). No claims added; queue writing stays paused.

Run 2026-12-17 09:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, britannica.com, pib.gov.in, thehindu.com,
archive.org, currentscience.ac.in, doi.org, ndma.gov.in, jstor.org; WebFetch: "unable to fetch" britannica.com). No claims
added; queue writing stays paused.

Run 2026-12-17 12:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, britannica.com, pib.gov.in, thehindu.com,
archive.org, doi.org, asi.nic.in, whc.unesco.org, bbc.com; WebFetch: "unable to fetch" britannica.com). No claims added;
all 4 boards still INVALID for 0 claims; queue writing stays paused.

Run 2026-12-17 15:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, currentscience.ac.in, britannica.com, pib.gov.in,
thehindu.com, archive.org, nhess.copernicus.org, e360.yale.edu, worldhistory.org; WebFetch: "unable to fetch" britannica.com).
No claims added. kailasa/konark/ramappa now validate (audited from the owner's machine); boards/2026-11-30.json is the only
INVALID board (0 claims), so queue writing stays paused.

Run 2026-12-17 18:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, britannica.com, pib.gov.in, thehindu.com,
archive.org, currentscience.ac.in, doi.org, ndma.gov.in, bbc.com; WebFetch: "unable to fetch" britannica.com). No claims
added; boards/2026-11-30.json is still the only INVALID board (0 claims), so queue writing stays paused.

Run 2026-12-17 21:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, currentscience.ac.in, britannica.com, pib.gov.in,
archive.org, doi.org, thehindu.com, nhess.copernicus.org; WebFetch: DNS fails for currentscience.ac.in). No claims added;
boards/2026-11-30.json is still the only INVALID board (0 claims), so queue writing stays paused.

Run 2026-12-18 00:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, currentscience.ac.in, britannica.com, pib.gov.in,
archive.org, doi.org, thehindu.com, nhess.copernicus.org; WebFetch: DNS fails for currentscience.ac.in, "unable to fetch"
britannica.com). No claims added; boards/2026-11-30.json is still the only INVALID board (0 claims), so queue writing stays paused.

Run 2026-12-18 03:2x UTC: still blocked (curl 403 from proxy: en.wikipedia.org, currentscience.ac.in, britannica.com, pib.gov.in,
archive.org, doi.org; WebFetch: DNS fails for currentscience.ac.in, "unable to fetch" britannica.com). No claims added;
boards/2026-11-30.json is still the only INVALID board (0 claims), so queue writing stays paused.
