"""Builds boards/queue/nalanda-lost-library.json (owner's pick 2026-12-29:nalanda-lost-library, written 2026-12-30).

Story: 1235, a Tibetan student carries his 90-year-old teacher out of the half-ruined Nalanda while 300 soldiers search.
Then back to the 7th century (Xuanzang's entry exam, the teacher's dream, the rations, the 10,000 monks), the books that
left on horses and boats, the chronicle of the raid (which never names Nalanda), the last eyewitness, 700 years under
the soil, and the library stories: what is proved and what was told later.

Sources opened for this script (full texts read on archive.org):
- S. Beal, The Life of Hiuen-Tsiang by the Shaman Hwui Li (1911): archive.org/details/lifeofhuuentsian00sham
- S. Beal, Si-yu-ki, Buddhist Records of the Western World vol. II (1884/1906): archive.org/details/siyukibuddhistr00bealgoog
- J. Takakusu, I-tsing, A Record of the Buddhist Religion (1896): archive.org/details/arecordbuddhist01takagoog
- G. Roerich, Biography of Dharmasvamin (K. P. Jayaswal Research Institute, Patna 1959), archive.org
- H. G. Raverty, Tabakat-i-Nasiri vol. 1 (1881): archive.org/details/in.ernet.dli.2015.23988
- UNESCO World Heritage List 1502 and the nomination dossier by the Archaeological Survey of India (whc.unesco.org)
- Namit Arora, excerpt in Scroll.in (2021)
Neutral about religions (owner's note): the raiders are named as soldiers, the chronicle is quoted, the debate is said.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, doc, check, geomap, split  # noqa: E402

SLUG = "nalanda-lost-library"
LIFE = "https://archive.org/details/lifeofhuuentsian00sham"
SIYUKI = "https://archive.org/details/siyukibuddhistr00bealgoog"
ITSING = "https://archive.org/details/arecordbuddhist01takagoog"
DHARMA = "https://archive.org/details/iuto_biography-of-dharmasvamin-by-g.-roerich-moscow-ed-by-a.-s.-altekar-k.-p.-jayaswa"
TABAQAT = "https://archive.org/details/in.ernet.dli.2015.23988"
UNESCO = "https://whc.unesco.org/en/list/1502/"
DOSSIER = "https://whc.unesco.org/uploads/nominations/1502.pdf"
# the claims cite each book's own text file on archive.org (the checker reads it whole; the PDFs are too big to fetch)
LIFE_T = "https://archive.org/download/lifeofhuuentsian00sham/lifeofhuuentsian00sham_djvu.txt"
SIYUKI_T = "https://archive.org/download/siyukibuddhistr00bealgoog/siyukibuddhistr00bealgoog_djvu.txt"
ITSING_T = "https://archive.org/download/arecordbuddhist01takagoog/arecordbuddhist01takagoog_djvu.txt"
DHARMA_T = ("https://archive.org/download/iuto_biography-of-dharmasvamin-by-g.-roerich-moscow-ed-by-a.-s.-altekar-k.-p.-jayaswa/"
            "Biography%20Of%20Dharmasvamin%20By%20G.%20Roerich%20Moscow%20Ed%20By%20A.S.%20Altekar%20K.P.%20Jayaswal%20Series%20Vol.%202%201959%20Patna%20-%20K.P.%20Jayaswal%20Research%20Institute_djvu.txt")
TABAQAT_T = "https://archive.org/download/in.ernet.dli.2015.23988/2015.23988.Tabakat-i-nasiri--Vol1_djvu.txt"
EBSCO = "https://www.ebsco.com/research-starters/history/turkish-raiders-destroy-buddhist-university-nalanda"
TABAQAT2 = "https://distantreader.org/stacks/trust/yul/yul_12265780_001_00.txt"
JW = "https://journeytothewestresearch.com/2025/08/09/origin-of-the-white-turtle-accident-in-journey-to-the-west-chapters-98-and-99/"
NLB = "https://biblioasia.nlb.gov.sg/vol-5/issue2/jul-2009/journey-west-dusty-road-stormy-seas/"
EMBASSY = "https://www.indembastana.gov.in/section/news/three-sites-in-india-inscribed-in-world-heritage-list/"
CC = "https://countercurrents.org/2024/06/nalanda-mahavihar-did-bakhtiar-khilji-destroy-it/"
SCROLL = "https://scroll.in/article/985565/what-the-ruins-of-the-original-nalanda-university-tell-us-about-an-old-civilisation-of-india"

# real photos, every one looked at on a contact sheet (research/nalanda_photos in the commit message)
P = {
    "pano": "File:A panoramic view of Nalanda.jpg",
    "well": "File:Ancient well inside the Nalanda Mahavihara.jpg",
    "niche": "File:Nalanda - 038 Kuti Wall Niche (9253532448).jpg",
    "platform": "File:Nalanda - 043 Teaching Platform (9253479492).jpg",
    "stairs": "File:Nalanda - 041 Staircase and Walls (9250720247).jpg",
    "ruins40": "File:Nalanda - 040 Ruins of Monasteries (9253511832).jpg",
    "walltrees": "File:Nalanda - 039 Monastic Wall and Trees (9250741035).jpg",
    "brick": "File:Nalanda - 044 Carved Brick Pattern (9253469696).jpg",
    "in1": "File:Inside Monasteries - Nalanda Mahavihara (1).jpg",
    "in3": "File:Inside Monasteries - Nalanda Mahavihara (3).jpg",
    "in5": "File:Inside Monasteries - Nalanda Mahavihara (5).jpg",
    "mon1": "File:Monasteries - Nalanda Mahavihara (1).jpg",
    "mon3": "File:Monasteries - Nalanda Mahavihara (3).jpg",
    "mon5": "File:Monasteries - Nalanda Mahavihara (5).jpg",
    "mon7": "File:Monasteries - Nalanda Mahavihara (7).jpg",
    "m1ab": "File:Monastery 1A-B - Nalanda Mahavihara (1).jpg",
    "m5a": "File:Monastery 5 - Nalanda Mahavihara (1).jpg",
    "m5b": "File:Monastery 5 - Nalanda Mahavihara (4).jpg",
    "m5c": "File:Monastery 5 - Nalanda Mahavihara (8).jpg",
    "s01": "File:Nalanda Mahavihara Archaeological Site 01.jpg",
    "s05": "File:Nalanda Mahavihara Archaeological Site 05.jpg",
    "s10": "File:Nalanda Mahavihara Archaeological Site 10.jpg",
    "s15": "File:Nalanda Mahavihara Archaeological Site 15.jpg",
    "s20": "File:Nalanda Mahavihara Archaeological Site 20.jpg",
    "s25": "File:Nalanda Mahavihara Archaeological Site 25.jpg",
    "s30": "File:Nalanda Mahavihara Archaeological Site 30.jpg",
    "s40": "File:Nalanda Mahavihara Archaeological Site 40.jpg",
    "s50": "File:Nalanda Mahavihara Archaeological Site 50.jpg",
    "s60": "File:Nalanda Mahavihara Archaeological Site 60.jpg",
    "stupa": "File:Another view of the Stupa of ancient Nalanda Mahavihara.jpg",
    "y1993": "File:Famed Buddhist Nalanda University ruins, 1993.jpg",
    "corridor": "File:Nalanda Library Corridor (3751289941).jpg",
    "plate": "File:Nalanda Inscription of Devapāla Obverse.jpg",
    "museum": "File:Archaeological Museum Nalanda.jpg",
    "north": "File:Nalanda enclosure north.JPG",
    "medit": "File:Meditation Platforms - Nalanda Mahavihara (1).jpg",
    "fresh": "File:Nalanda - Fresh Students Quarters.jpg",
    "ruins42": "File:Nalanda - 042 Ruins of Monastery (9250708291).jpg",
    "lower": "File:Nalanda - 046 View of Lower Wall (9250673485).jpg",
    "long": "File:Long view nalanda.JPG",
}

AVOID = ("real person's face, text, letters, logos, watermark, cartoon look, gore, blood, fire, smoke, modern buildings, "
         "cars, phones, plastic, glowing magic light, temple towers, minarets, domes, pagodas")
b = Board(avoid=AVOID)

RUIN = dict(people="no people visible", setting="the excavated red-brick monastery ruins of Nalanda in Bihar, rows of thick brick walls, small square cells, brick stairs, green lawns between the blocks",
            weather="dry winter morning, light haze", light="soft low morning sun", grade="natural warm colours, realistic documentary photograph", search=P["pano"])
NIGHT1235 = dict(people="a young Tibetan monk of about 30 in a dark maroon robe carrying a very old thin Indian monk in a faded saffron robe on his back, both seen small and from behind, faces not visible",
                 setting="half-ruined red-brick monastery courtyards of Nalanda in 1235, broken walls, weeds between bricks, a few dark doorways",
                 weather="hot still summer evening, dust in the air", light="last blue light after sunset, one small oil lamp far away", grade="muted dark blue and brown, realistic film still", search=P["ruins40"])
OLD = dict(people="Indian and Chinese Buddhist monks of the 7th century in saffron and brown robes with shaven heads, seen small, from behind or in three-quarter view with faces in shadow",
           setting="Nalanda monastery in the 7th century, tall plastered red-brick halls of four storeys with wooden balconies, brick courtyards, a stone well, mango trees, lotus ponds",
           weather="clear warm morning", light="warm morning sun, long soft shadows", grade="natural warm colours, realistic cinematic film still", search=P["m1ab"])
CELL = dict(people="one Buddhist monk of the 7th century in a brown robe, seen from behind or as a dark silhouette, face not visible",
            setting="a small square monastery cell of plastered brick at Nalanda, a niche cut into the thick wall holding palm-leaf books, a low wooden seat, a clay oil lamp",
            weather="calm night", light="one small clay oil lamp, warm steady light, deep shadows", grade="warm amber and brown, realistic film still", search=P["niche"])
RIVER = dict(people="a Chinese Buddhist monk of the 7th century in a brown robe and a few boatmen in white dhotis, seen small and from behind, faces not visible",
             setting="a wide brown river in north-west India in the 7th century, a wooden ferry boat loaded with cloth-wrapped bundles of palm-leaf books, low dry hills on the far bank",
             weather="strong wind, grey storm clouds, rough water", light="grey stormy daylight", grade="cold grey and brown, realistic film still", search=P["s10"])
FORT = dict(people="horsemen of the late 12th century in quilted armour and turbans, seen small and from far behind as dark shapes, faces not visible",
            setting="a walled brick monastery-fortress on the plains of Bihar around 1200, a tall brick gateway, palm trees, dry fields",
            weather="dusty dry season", light="harsh midday sun, haze", grade="faded earthy brown, realistic film still", search=P["north"])
DIG = dict(people="Indian labourers of the 1910s in white dhotis and head cloths with baskets, seen small and from behind, faces not visible",
           setting="an archaeological excavation in the 1910s at Nalanda, Bihar, a huge earth mound cut open to show red brick walls, wooden ladders, baskets, a canvas tent",
           weather="dry winter morning", light="soft hazy sunlight", grade="faded sepia archival photograph look, soft grain", search=P["y1993"])

# Wikimedia refused every image request from this session (HTTP 429), so no contact sheet could be opened. Kept: only files
# from Commons' own "Nalanda Mahavihara" category whose titles say exactly what they show. The numbered series and the
# vaguely named files become AI stills of the ruins instead (premake's stills overview shows every picture before a render).
UNSEEN = {
    P["s01"]: "a long row of excavated red-brick monastery blocks with thick walls and stairs, green lawns between them",
    P["s05"]: "the tall stepped red-brick mound of the main stupa at Nalanda with small votive stupas around its base",
    P["s10"]: "rows of small square brick cells around an open courtyard, seen from a high wall",
    P["s15"]: "a broad brick staircase climbing the side of a ruined monastery wall",
    P["s20"]: "a narrow brick corridor between two thick ruined walls, morning light at the far end",
    P["s25"]: "low broken brick walls of a monastery courtyard with a raised brick platform in the middle",
    P["s30"]: "the outline of many brick cells seen from above, like a honeycomb of red walls",
    P["s40"]: "a ruined brick doorway leading into a small square cell",
    P["s50"]: "a long straight brick path between a row of monasteries and a row of temple mounds",
    P["s60"]: "weathered carved brick mouldings on the base of a ruined temple wall, close up",
    P["y1993"]: "a wide view of the excavated red-brick monastery ruins with a few trees at the edge",
    P["corridor"]: "a long brick veranda floor with the stumps of old pillar bases in a line",
    P["plate"]: "rows of small square brick cells around an open courtyard, seen from a high wall",
    P["museum"]: "rows of small square brick cells around an open courtyard, seen from a high wall",
    P["north"]: "the long northern brick boundary of the ruins with trees behind",
    P["long"]: "the whole row of red-brick monastery ruins seen from far away across a green lawn",
    P["m5c"]: "the corner of a ruined monastery with a brick stair going up to nowhere",
}
_photo = b.photo


USED = set()
AGAIN = ["a ruined red-brick monastery wall with a row of small square niches, soft morning light",
         "the top of a brick stair on a ruined monastery wall, green lawn far below",
         "thick red-brick walls of two monastery blocks with a narrow lawn path between them",
         "a brick floor of a ruined courtyard with the round mouth of an old well",
         "the corner of a ruined brick cell with a doorway and a worn threshold stone",
         "a long low brick wall with grass growing on its top, a monastery ruin behind",
         "the stepped side of a big brick stupa mound seen close, small votive stupas in front"]


def photo(q, cue=""):
    if q in UNSEEN or q in USED:   # every real photo is named once only (a repeat gets swapped at render and can fail the checks)
        subj = UNSEEN.get(q) or AGAIN[len(USED) % len(AGAIN)]
        USED.add(q + str(len(USED)))
        return b.ai(subj, "the ruins as they stand today", "red brick, green lawn, morning haze, no people", cue=cue, **RUIN)
    USED.add(q)
    return _photo(q, cue)


b.photo = photo

# ---------------- chapter 0: the hook (1235)
b.look(**NIGHT1235)
b.beat("h0", "ఒక యువ సన్యాసి పరుగెత్తుతున్నాడు. భుజాల మీద ఒక ముసలి గురువు.",
       "Oka yuva sanyaasi parugetthuthunnaadu. Bhujaala meedha oka musali guruvu.", 0,
       [b.ai("a young monk in a dark maroon robe walking fast between broken red-brick walls with a very old monk in a saffron robe on his back, both seen from behind",
             "the young monk hurries away down a ruined brick corridor", "dust hanging in the air, broken bricks on the ground, a cloth bag on his shoulder",
             cam="slow tracking view from behind, 35 mm lens", label="NALANDA, 1235",
             clip=("a young monk carries an old monk on his back between ruined brick walls, seen from behind, walking away.",
                   "he keeps walking slowly, dust drifts in the still air.", "he walks on, the light stays steady to the end.",
                   "camera follows slowly from behind", "slow walking steps, drifting dust", "quiet footsteps, distant birds"),
             hero=True, frm="still")])
b.beat("h1", "గురువు వయసు తొంభై ఏళ్ళు దాటింది. చుట్టూ పాడుబడిన ఎర్ర ఇటుకల గదులు.",
       "Guruvu vayasu thombhai ellu daatindhi. Chuttoo paadubadina erra itukala gadhulu.", 0,
       [b.ai("a very thin old monk's wrinkled hand holding the maroon cloth on a young man's shoulder, close up",
             "the old man holds on tight", "thin wrist, wooden prayer beads, rough maroon cloth", cam="tight close-up, 85 mm lens, shallow depth of field"),
        b.photo(P["ruins40"], cue="పాడుబడిన")])
b.beat("h3", "ఈ సంఘటన అతని జీవిత చరిత్రలోనే రాసి ఉంది. మీరే చదవండి.",
       "Ee sanghatana athani jeevitha charithraloney raasi undhi. Meere chadhavandi.", 0,
       scene=doc("Biography of Dharmasvamin (1959)", "G. Roerich (tr.), K. P. Jayaswal Research Institute, Patna 1959, p. 94: " + DHARMA,
                 "NALANDA, 1235",
                 ["While they were staying there, suddenly some three hundred Turushka soldiers appeared, armed and ready for battle."],
                 "suddenly some three hundred Turushka soldiers appeared, armed and ready for battle."), search=P["ruins40"])
b.beat("h2", "ఇది ట్వెల్వ్ థర్టీ ఫైవ్, బీహార్‌లోని నలంద. ఆ యువకుడు టిబెట్ నుంచి వచ్చాడు.",
       "Idhi twelve thirty five, Biharloni Nalanda. Aa yuvakudu Tibet nunchi vachchaadu.", 0,
       [b.photo(P["pano"]),
        b.ai("a young monk in a dark maroon robe with a cloth bag standing small at the end of a ruined brick courtyard, seen from behind",
             "he looks around the empty courtyard", "weeds between bricks, a dark doorway, a broken stair", cue="టిబెట్")])
b.beat("h4", "వాళ్ళ వెనక, ఆయుధాలతో దాదాపు మూడు వందల మంది సైనికులు వెతుకుతున్నారు.",
       "Vaalla venaka, aayudhaalatho dhaadhaapu moodu vandhala mandhi sainikulu vethukuthunnaaru.", 0,
       [b.ai("a line of spear tips and round shields seen far away over a broken brick wall against an evening sky",
             "the soldiers search the ruins", "dark shapes only, no faces, dust in the air", cam="wide establishing shot, 24 mm lens, low angle",
             label="300 SOLDIERS", te="మూడు వందల సైనికులు")])
b.beat("h5", "కానీ ఒకప్పుడు ఇదే చోటికి, దూర దేశాల నుంచి చదువుకోవడానికి వచ్చేవాళ్ళు.",
       "Kaani okappudu idhe chotiki, dhoora dheshaala nunchi chadhuvukovadaaniki vachchevaallu.", 0,
       scene=geomap([([85.4439, 25.1367], "Nalanda", 0.3), ([108.94, 34.34], "Chang'an (China)", 1.4), ([91.17, 29.65], "Tibet", 2.4)],
                    [([108.94, 34.34], [85.4439, 25.1367], 1.8), ([91.17, 29.65], [85.4439, 25.1367], 2.8)]), search=P["mon3"])
b.beat("h6", "చైనా నుంచి, టిబెట్ నుంచి కూడా. ఇక్కడ చోటు దొరకడమే ఒక గౌరవం.",
       "China nunchi, Tibet nunchi kooda. Ikkada chotu dhorakadame oka gauravam.", 0,
       [b.photo(P["in3"]), b.photo(P["stupa"], cue="గౌరవం")])
b.beat("h7", "మరి అలాంటి చోటు ఇంత ఖాళీగా ఎందుకు మారింది? ఆ పుస్తకాలు ఏమయ్యాయి?",
       "Mari alaanti chotu intha khaaleegaa endhuku maarindhi? Aa pusthakaalu emayyaayi?", 0,
       [b.ai("an empty square wall niche in a ruined brick cell, only dust inside",
             "the niche where books once lay is empty", "crumbling plaster, a spider web, dust", cam="tight close-up, 85 mm lens, shallow depth of field",
             **{**CELL, "people": "no people visible", "light": "pale grey daylight from a doorway"})])
b.beat("h8", "తొమ్మిది అంతస్తుల లైబ్రరీ, తొంభై లక్షల పుస్తకాలు, నెలల తరబడి మంటలు... ఇవన్నీ మనం వింటుంటాం.",
       "Thommidhi anthasthula library, thombhai lakshala pusthakaalu, nelala tharabadi mantalu... ivanni manam vintuntaam.", 0,
       [b.ai("a tall dark tower of red brick drawn faintly in morning mist, its top lost in the haze, seen from far away",
             "the famous story of a huge library", "mist, a dark outline only, mango trees in front", label="9 STOREYS?", te="తొమ్మిది అంతస్తులా?", **OLD)])
b.beat("h9", "ఈ కథ చదువుతూ నేనూ చాలా చోట్ల ఆగిపోయాను. మీతో కలిసి ఒక్కొక్కటీ చూస్తాను.",
       "Ee katha chadhuvuthoo nenoo chaala chotla aagipoyaanu. Meetho kalisi okkokkatee choosthaanu.", 0,
       [b.photo(P["niche"]), b.photo(P["brick"], cue="ఒక్కొక్కటీ")])
b.beat("h10", "ఆ ముసలి గురువు బతికాడా? దానికి జవాబు, ఈ కథలోనే ఉంది.",
       "Aa musali guruvu bathikaadaa? Dhaaniki javaabu, ee kathaloney undhi.", 0,
       [b.ai("a small dark doorway of a ruined brick shrine at dusk, an old wooden prayer bead string lying on the step",
             "the question hangs over the ruins", "weeds, broken step, the bead string", **NIGHT1235)])

# ---------------- chapter 1: the exam at the gate
b.look(**OLD)
b.beat("g0", "దాదాపు ఆరు వందల ఏళ్ళు వెనక్కి వెళ్దాం. ఒక విద్యార్థి నలంద గేటు ముందు నిలబడ్డాడు.",
       "Dhaadhaapu aaru vandhala ellu venakki veldhaam. Oka vidhyaarthi Nalanda gate mundhu nilabaddaadu.", 1,
       [b.ai("a traveller monk in a dusty brown robe with a bamboo backpack standing before a tall wooden gate in a high red-brick wall, seen from behind",
             "he waits at the gate", "carved wooden doors, a brick arch, a bell hanging", cam="wide establishing shot, 24 mm lens, low angle",
             clip=("a traveller monk stands still before a tall wooden gate in a brick wall, seen from behind.", "morning mist drifts slowly along the wall.",
                   "the mist keeps drifting, the light stays steady to the end.", "very slow push in", "gentle mist, a robe edge moving in the breeze", "soft wind, distant bell"),
             frm="still")])
b.beat("g1", "లోపలికి వెళ్ళాలంటే, ముందు గేటు దగ్గర కాపలా ఉండే పండితుడిని దాటాలి.",
       "Lopaliki vellaalante, mundhu gate dhaggara kaapalaa unde pandithudini dhaataali.", 1,
       [b.ai("an old monk scholar in a saffron robe seated on a stone bench beside a gateway, seen in three-quarter view from behind, face in shadow",
             "the gate keeper waits for the newcomer", "a palm-leaf book on his knee, a brass water pot", cue="పండితుడిని"), b.photo(P["stairs"])])
b.beat("g2", "ఆయన కఠినమైన ప్రశ్నలు అడుగుతాడు. జవాబు చెప్పలేకపోతే, అక్కడి నుంచే వెనక్కి.",
       "Aayana katinamaina prashnalu aduguthaadu. Javaabu cheppalekapothe, akkadi nunchey venakki.", 1,
       [b.ai("two monks facing each other at a gateway, one seated and one standing with folded hands, both seen from the side as dark shapes against bright sky",
             "a hard question is asked", "dust on the step, a bamboo backpack on the ground"), b.photo(P["lower"], cue="వెనక్కి")])
b.beat("g3", "ఈ రూల్ గురించి, అక్కడ చదివిన ఒక చైనా యాత్రికుడు స్వయంగా రాశాడు.",
       "Ee rule gurinchi, akkada chadhivina oka China yaathrikudu swayamgaa raashaadu.", 1,
       scene=doc("Si-yu-ki, Buddhist Records of the Western World, Book IX", "Hiuen Tsiang, tr. Samuel Beal (1884), vol. II p. 171: " + SIYUKI,
                 "THE GATE",
                 ["the keeper of the gate proposes some hard questions; many are unable to answer, and retire.",
                  "those who fail compared with those who succeed are as seven or eight to ten."],
                 "those who fail compared with those who succeed are as seven or eight to ten."), search=P["stairs"])
b.beat("g4", "బయటి నుంచి వచ్చిన పదిమందిలో, ఏడెనిమిది మంది ఉత్త చేతులతో వెనక్కి వెళ్ళేవాళ్ళు.",
       "Bayati nunchi vachchina padhimandhilo, edenimidhi mandhi uttha chethulatho venakki vellevaallu.", 1,
       scene=check("THE GATE EXAM", ("10 వచ్చారు", True, 0.6), ("7-8 వెనక్కి", False, 2.0), ("2-3 లోపలికి", True, 3.4)), search=P["lower"])
b.beat("g5", "అంటే పది మంది వస్తే, ఇద్దరు ముగ్గురికే లోపలికి ఎంట్రీ.",
       "Ante padhi mandhi vasthe, iddharu mugguriki lopaliki entry.", 1,
       [b.photo(P["m5a"]), b.ai("a small group of young monks walking in through a brick gateway while others walk away down a dusty road, seen from behind",
                                 "a few go in, most turn back", "dust on the road, long shadows", cue="ఇద్దరు")])
b.beat("g6", "మరి లోపలికి వెళ్ళిన వాళ్ళు అక్కడ ఏం చూశారు? ఆ కథ ఒక చైనా విద్యార్థిదే.",
       "Mari lopaliki vellina vaallu akkada em choosaaru? Aa katha oka China vidhyaarthidhe.", 1,
       [b.photo(P["in1"])])
b.beat("g7", "అతని పేరు హ్యూయెన్ త్సాంగ్. ఇప్పుడు చైనాలో అతన్ని షువాన్‌జాంగ్ అంటారు.",
       "Athani peru Hiuen Tsiang. Ippudu Chinalo athanni Xuanzang antaaru.", 1,
       [b.ai("a Chinese Buddhist monk of the 7th century with a tall bamboo backpack walking on a mountain path, seen from behind",
             "the long road to India", "a walking stick, a small lamp hanging from the backpack, rocks and pines",
             people="one Chinese Buddhist monk of the 7th century in a brown robe and straw sandals, seen from behind, face not visible",
             setting="a stony mountain path in Central Asia, pine trees, snowy peaks far away", weather="cold clear day", light="bright cold sunlight",
             label="XUANZANG")])
b.beat("g8", "మూడేళ్ళ పాటు ఎడారులు, మంచు కొండలు దాటి, ఇండియా వరకు ప్రయాణం చేశాడు.",
       "Moodella paatu edaarulu, manchu kondalu dhaati, India varaku prayaanam chesaadu.", 1,
       [b.film("desert sand dunes wind", P["s05"]),
        b.ai("a lone monk with a bamboo backpack crossing a snow field under high peaks, very small in the frame",
             "he crosses the snow", "footprints in snow, wind-blown powder", setting="a high snowy mountain pass in Central Asia",
             weather="cold windy day, blowing snow", light="flat white daylight", people="one monk in a brown robe, tiny and seen from behind", cue="మంచు")])
b.beat("g9", "నలంద దగ్గరికి రాగానే, రెండు వందల మంది సన్యాసులు ఎదురొచ్చారు.",
       "Nalanda dhaggariki raagaane, rendu vandhala mandhi sanyaasulu edhurochchaaru.", 1,
       scene=doc("The Life of Hiuen-Tsiang by the Shaman Hwui Li", "tr. Samuel Beal (1911), Book III p. 106: " + LIFE, "THE WELCOME",
                 ["with two hundred priests and some thousand lay patrons, who surrounded him as he went, recounting his praises, and carrying standards, umbrellas, flowers and perfumes"],
                 "with two hundred priests and some thousand lay patrons"), search=P["mon3"])
b.beat("g10", "వెనక వేల మంది జనం. గొడుగులు, జెండాలు, పూలు, సువాసనలతో ఒక పెద్ద ఊరేగింపు.",
       "Venaka vela mandhi janam. Godugulu, jendaalu, poolu, suvaasanalatho oka peddha ooregimpu.", 1,
       [b.film("india festival procession umbrellas", P["mon5"]), b.photo(P["mon1"], cue="ఊరేగింపు")])
b.beat("g11", "ఒక విదేశీ స్టూడెంట్‌కి ఇంత స్వాగతం... ఎందుకో తెలిస్తే ఆశ్చర్యపోతారు.",
       "Oka videshee studentki intha swaagatham... endhuko thelisthe aashcharyapothaaru.", 1,
       [b.photo(P["m5b"])])

# ---------------- chapter 2: the dream
b.look(**{**OLD, "setting": "a large hall of the 7th century at Nalanda, plastered brick walls, wooden pillars painted red, cotton mats on a brick floor",
          "light": "warm light from tall doorways, soft shadows"})
b.beat("d0", "నలంద పెద్ద గురువు పేరు శీలభద్రుడు. ఎవరూ ఆయన్ని పేరుతో కూడా పిలిచేవాళ్ళు కాదు.",
       "Nalanda peddha guruvu peru Sheelabhadhrudu. Evaroo aayanni perutho kooda pilichevaallu kaadhu.", 2,
       [b.ai("a very old Buddhist teacher in a saffron robe seated on a raised wooden seat in a hall, seen from behind and far away, monks seated in rows before him",
             "the great teacher in his hall", "palm-leaf books on a low table, a brass lamp", cam="wide establishing shot, 24 mm lens, low angle", label="SILABHADRA")])
b.beat("d1", "ఆయన్ని చూడగానే, షువాన్‌జాంగ్ మోకాళ్ళ మీద కూర్చుని పాదాలకు నమస్కరించాడు.",
       "Aayanni choodagaane, Xuanzang mokaalla meedha koorchuni paadhaalaku namaskarinchaadu.", 2,
       [b.ai("a traveller monk kneeling and bowing low on a brick floor before an old teacher's feet, seen from the side as dark shapes",
             "he bows to his teacher", "the teacher's bare feet on a mat, a bamboo backpack set aside", cam="medium shot, 35 mm lens, eye level")])
b.beat("d2", "గురువు అడిగారు, ఎక్కడి నుంచి వచ్చావు? చైనా నుంచి, యోగశాస్త్రం నేర్చుకోవడానికి.",
       "Guruvu adigaaru, ekkadi nunchi vachchaavu? China nunchi, Yogashaasthram nerchukovadaaniki.", 2,
       [b.photo(P["platform"])])
b.beat("d3", "మాట వినగానే, ముసలి గురువు కళ్ళలో నీళ్ళు తిరిగాయి.",
       "Maata vinagaane, musali guruvu kallalo neellu thirigaayi.", 2,
       [b.ai("an old man's hand wiping his eye with the edge of a saffron robe, close up, face hidden",
             "tears come to the old teacher", "wrinkled hand, rough cotton cloth, soft lamp light", cam="tight close-up, 85 mm lens, shallow depth of field")])
b.beat("d4", "శీలభద్రుడి శిష్యుడు, మూడేళ్ళ కిందటి ఒక కథ అందరి ముందు చెప్పడం మొదలుపెట్టాడు.",
       "Sheelabhadhrudi shishyudu, moodella kindhati oka katha andhari mundhu cheppadam modhalupettaadu.", 2,
       [b.ai("a grey-haired monk standing and speaking in a hall full of seated monks, seen from behind the rows",
             "the disciple tells the story", "rows of shaven heads, a lamp on a stand"), b.photo(P["in5"])])
b.beat("d5", "ఇరవై ఏళ్ళకు పైగా, గురువుని ఒక భయంకరమైన కడుపు నొప్పి వేధించింది.",
       "Iravai ellaku paigaa, guruvuni oka bhayankaramaina kadupu noppi vedhinchindhi.", 2,
       [b.ai("an old monk lying curled on a thin mat in a dim brick cell, seen from behind",
             "the pain will not stop", "a clay water pot, a folded robe, a small lamp", **{**CELL, "people": "one very old monk in a saffron robe, seen from behind, face not visible"})])
b.beat("d6", "నొప్పి తట్టుకోలేక, తిండి మానేసి చనిపోవాలని కూడా అనుకున్నారు.",
       "Noppi thattukoleka, thindi maanesi chanipovaalani kooda anukunnaaru.", 2,
       [b.ai("an untouched bowl of rice and a cup of water beside a sleeping mat on a brick floor",
             "he has stopped eating", "a full brass bowl, dust, a lamp burning low", **{**CELL, "people": "no people visible"})])
b.beat("d7", "ఆ రాత్రి కలలో, బంగారం, స్ఫటికం, వెండి రంగుల్లో ముగ్గురు కనిపించారని కథ.",
       "Aa raathri kalalo, bangaaram, sphatikam, vendi rangullo mugguru kanipinchaarani katha.", 2,
       scene=check("THE DREAM (A STORY)", ("బంగారం రంగు", True, 1.6), ("స్ఫటికం రంగు", True, 2.4), ("వెండి రంగు", True, 3.2)), search=P["medit"])
b.beat("d8", "వాళ్ళు చెప్పారట, చైనా నుంచి ఒక సన్యాసి నీ దగ్గర నేర్చుకోవడానికి వస్తున్నాడు.",
       "Vaallu cheppaarata, China nunchi oka sanyaasi nee dhaggara nerchukovadaaniki vasthunnaadu.", 2,
       [b.ai("a tiny figure of a traveller monk walking on a long road towards a far brick monastery at dawn, seen from very far",
             "someone is on the way", "a long dusty road, palm trees", cam="wide establishing shot, 24 mm lens, low angle")])
b.beat("d9", "అతనికి జాగ్రత్తగా నేర్పించు, అప్పుడు నీ నొప్పి తగ్గిపోతుంది అని.",
       "Athaniki jaagratthagaa nerpinchu, appudu nee noppi thaggipothundhi ani.", 2,
       [b.photo(P["medit"])])
b.beat("d10", "అదే రోజు నుంచి నొప్పి ఆగిపోయిందని, ఆ శిష్యుడు అందరి ముందు చెప్పాడు.",
       "Adhe roju nunchi noppi aagipoyindhani, aa shishyudu andhari mundhu cheppaadu.", 2,
       [b.ai("morning light falling through a doorway onto an old monk sitting up straight on his mat, seen from behind",
             "the pain has gone", "a rolled mat, an empty bowl, dust in the light", **{**CELL, "people": "one very old monk in a saffron robe sitting up, seen from behind", "light": "soft morning light through a doorway"})])
b.beat("d11", "కల నిజమా కాదా, మనం చెప్పలేం. కానీ ఈ కథ షువాన్‌జాంగ్ జీవిత చరిత్రలోనే ఉంది.",
       "Kala nijamaa kaadhaa, manam cheppalem. Kaani ee katha Xuanzang jeevitha charithraloney undhi.", 2,
       scene=doc("The Life of Hiuen-Tsiang by the Shaman Hwui Li", "tr. Samuel Beal (1911), Book III p. 108: " + LIFE, "THE DREAM",
                 ["Do not overlook that there is a priest of the country of China who delights in examining the great Law and is desirous to study with you; you ought to instruct him carefully."],
                 "there is a priest of the country of China who delights in examining the great Law and is desirous to study with you"), search=P["platform"])
b.beat("d12", "గురువు అడిగారు, ఎన్నేళ్ళుగా ప్రయాణం చేస్తున్నావు? జవాబు వచ్చింది, మూడేళ్ళు.",
       "Guruvu adigaaru, ennellugaa prayaanam chesthunnaavu? Javaabu vachchindhi, moodellu.", 2,
       [b.photo(P["corridor"])])
b.beat("d13", "కలలో విన్న లెక్క సరిపోయింది. ఆ రోజే వాళ్ళిద్దరూ గురు శిష్యులయ్యారు.",
       "Kalalo vinna lekka saripoyindhi. Aa roje vaalliddharoo guru shishyulayyaaru.", 2,
       [b.ai("an old teacher's hand resting on the shaven head of a kneeling young monk, close up, faces hidden",
             "teacher and student", "a saffron sleeve, a brown robe, warm lamp light", cam="tight close-up, 85 mm lens, shallow depth of field")])

# ---------------- chapter 3: ten thousand under one roof
b.look(**OLD)
b.beat("t0", "నలందలో షువాన్‌జాంగ్‌కి రోజూ ఏం ఇచ్చేవాళ్ళో, ఒక్కసారి ఊహించండి.",
       "Nalandalo Xuanzangki rojoo em ichchevaallo, okkasaari oohinchandi.", 3,
       [b.photo(P["fresh"])])
b.beat("t1", "రోజుకి నూట ఇరవై పండ్లు, ఇరవై వక్కలు, ఇరవై జాజికాయలు, కొంచెం కర్పూరం.",
       "Rojuki noota iravai pandlu, iravai vakkalu, iravai jaajikaayalu, konchem karpooram.", 3,
       scene=check("ONE DAY'S GIFT", ("120 పండ్లు", True, 0.8), ("20 వక్కలు", True, 1.8), ("20 జాజికాయలు", True, 2.8), ("కర్పూరం", True, 3.8)), search=P["fresh"])
b.beat("t2", "ఇంకా మగధలో మాత్రమే పండే, పెద్ద గింజల మహాశాలి బియ్యం.",
       "Inkaa Magadhalo maathrame pande, peddha ginjala Mahaashaali biyyam.", 3,
       [b.film("rice field bihar", P["s15"]),
        b.ai("a heap of long shining cooked rice grains in a clay bowl, close up", "the rare rice", "steam, a banana leaf, a brass spoon",
             cam="tight close-up, 85 mm lens, shallow depth of field", people="no people visible", cue="బియ్యం")])
b.beat("t3", "మహాశాలి బియ్యాన్ని రాజులకీ, పెద్ద పండితులకీ మాత్రమే ఇచ్చేవాళ్ళట.",
       "Mahaashaali biyyaanni raajulakee, peddha pandithulakee maathrame ichchevaallata.", 3,
       [b.photo(P["s20"])])
b.beat("t4", "నెలకి మూడు కొలతల నూనె, రోజూ వెన్న. తిరగడానికి ఒక ఏనుగు కూడా.",
       "Nelaki moodu kolathala noone, rojoo venna. Thiragadaaniki oka enugu kooda.", 3,
       [b.ai("a calm grey elephant with a cloth saddle standing in the shade of a mango tree beside a brick wall, a keeper in a white dhoti seen from behind",
             "the student's elephant waits", "a brass bell on the elephant, dust, a rope", cam="medium shot, 35 mm lens, eye level",
             people="one elephant keeper in a white dhoti and head cloth, seen from behind", label="1 ELEPHANT", te="ఒక ఏనుగు")])
b.beat("t5", "ఒక స్టూడెంట్‌కి సొంత ఏనుగు... మరి ఈ ఖర్చంతా ఎవరు భరించేవాళ్ళు?",
       "Oka studentki sontha enugu... mari ee kharchanthaa evaru bharinchevaallu?", 3,
       [b.photo(P["s25"])])
b.beat("t6", "రాజు దాదాపు వంద గ్రామాల పన్నును, నలంద కోసమే వదిలేశాడు.",
       "Raaju dhaadhaapu vandha graamaala pannunu, Nalanda kosame vadhileshaadu.", 3,
       [b.film("india village farmer bullock", P["s30"]),
        b.ai("village women and men carrying baskets of rice and pots of milk on their heads along a field path towards a brick monastery, seen from behind",
             "the villages send food", "clay pots, cane baskets, green paddy", cam="wide establishing shot, 24 mm lens, low angle",
             people="village men in dhotis and women in cotton saris of the 7th century, seen from behind", cue="గ్రామాల")],
       callout="100", callout_sub="గ్రామాలు")
b.beat("t7", "ఆ ఊళ్ళలోని రెండు వందల కుటుంబాలు, రోజూ బియ్యం, వెన్న, పాలు పంపేవి.",
       "Aa oollalo rendu vandhala kutumbaalu, rojoo biyyam, venna, paalu pampevi.", 3,
       [b.film("milk pots india village", P["s40"])])
b.beat("t8", "అందుకే అక్కడి స్టూడెంట్స్‌కి, ఏదీ అడుక్కోవాల్సిన పని ఉండేది కాదు.",
       "Andhuke akkadi studentski, edhee adukkovaalsina pani undedhi kaadhu.", 3,
       scene=doc("The Life of Hiuen-Tsiang by the Shaman Hwui Li", "tr. Samuel Beal (1911), Book III p. 112: " + LIFE, "100 VILLAGES",
                 ["The king of the country respects and honours the priests, and has remitted the revenues of about 100 villages for the endowment of the convent."],
                 "has remitted the revenues of about 100 villages for the endowment of the convent."), search=P["s20"])
b.beat("t9", "లోపల ఎంత మంది? షువాన్‌జాంగ్ లెక్క ప్రకారం, పది వేల మంది. మామూలు విషయం కాదు.",
       "Lopala entha mandhi? Xuanzang lekka prakaaram, padhi vela mandhi. Maamoolu vishayam kaadhu.", 3,
       [b.ai("a huge brick courtyard full of seated monks in saffron robes, seen from a high balcony behind them",
             "the whole community gathered", "thousands of shaven heads, wooden balconies all around", cam="high three-quarter angle, 28 mm lens",
             clip=("a vast brick courtyard full of seated monks seen from high above and behind.", "a light breeze moves the cloth banners on the balconies.",
                   "the banners keep moving softly, the light stays steady to the end.", "locked camera, very slow push in", "cloth moving in a breeze", "soft wind, a low bell"),
             frm="still", label="10,000", te="పది వేల మంది")])
b.beat("t10", "ఇత్సింగ్ అనే చైనా యాత్రికుడు, తర్వాత పదేళ్ళు ఇక్కడే ఉన్నాడు. అతని లెక్క, మూడు వేలకు పైనే.",
       "Itsing ane China yaathrikudu, tharvaatha padhellu ikkade unnaadu. Athani lekka, moodu velaku paine.", 3,
       [b.photo(P["s50"])], callout="3,000+", callout_sub="ఇత్సింగ్ లెక్క")
b.beat("t11", "లెక్కల్లో తేడా ఉంది. కానీ ఒక చిన్న టౌన్ అంత మంది, ఒకే క్యాంపస్‌లో.",
       "Lekkallo thedaa undhi. Kaani oka chinna town antha mandhi, oke campuslo.", 3,
       [b.photo(P["long"])])
b.beat("t12", "ఇక్కడ బౌద్ధం మాత్రమే కాదు. వేదాలు, వైద్యం, వ్యాకరణం, లాజిక్ కూడా చదివేవాళ్ళు.",
       "Ikkada bauddham maathrame kaadhu. Vedhaalu, vaidhyam, vyaakaranam, logic kooda chadhivevaallu.", 3,
       scene=check("WHAT THEY STUDIED", ("వేదాలు", True, 1.2), ("వైద్యం", True, 2.2), ("వ్యాకరణం", True, 3.2), ("లాజిక్", True, 4.0)), search=P["niche"])
b.beat("t13", "రోజూ దాదాపు వంద చోట్ల క్లాసులు. ఒక్క నిమిషం కూడా ఎవరూ మిస్ అయ్యేవాళ్ళు కాదట.",
       "Rojoo dhaadhaapu vandha chotla classulu. Okka nimisham kooda evaroo miss ayyevaallu kaadhata.", 3,
       [b.photo(P["platform"]), b.ai("a monk teacher seated on a raised brick platform speaking to a small group of seated students in a courtyard, seen from behind the students",
                                     "one of the hundred daily classes", "palm-leaf books on laps, a neem tree", cue="క్లాసులు")])
b.beat("t14", "పొద్దున్న నుంచి రాత్రి వరకు ప్రశ్నలు, జవాబులు, వాదనలు. రోజు చాలేది కాదట.",
       "Poddhunna nunchi raathri varaku prashnalu, javaabulu, vaadhanalu. Roju chaaledhi kaadhata.", 3,
       [b.ai("two young monks arguing with raised hands in a courtyard at evening while others listen, seen from the side as dark shapes",
             "a debate that runs into the night", "oil lamps being lit along the veranda", light="orange evening light, first lamps lit")])
b.beat("t15", "త్రిపిటకం మీద వాదించలేని వాళ్ళు, సిగ్గుతో దాక్కోవాల్సి వచ్చేదట.",
       "Thripitakam meedha vaadhinchaleni vaallu, siggutho dhaakkovaalsi vachchedhata.", 3,
       [b.photo(P["in3"])])
b.beat("t16", "టైమ్ చూడటానికి నీళ్ళ గడియారం ఉండేది. గంట అవ్వగానే పైన డప్పు కొట్టేవాళ్ళు.",
       "Time choodataaniki neella gadiyaaram undedhi. Ganta avvagaane paina dappu kottevaallu.", 3,
       [b.ai("a small copper bowl slowly sinking into a large clay basin of water on a wooden stand, close up",
             "the water clock counts the hour", "ripples on the water, a drum on a shelf behind", cam="tight close-up, 85 mm lens, shallow depth of field",
             **{**CELL, "people": "no people visible"},
             clip=("a small copper bowl floats on the water in a clay basin, water slowly seeping in.", "the bowl sinks a little lower, small ripples spread.",
                   "the bowl keeps sinking slowly, the lamp light stays steady to the end.", "locked camera", "slow sinking, gentle ripples", "soft trickle of water"),
             frm="still", label="WATER CLOCK", te="నీళ్ళ గడియారం")])
b.beat("t17", "క్యాంపస్ చుట్టూ ఒకే ఇటుక గోడ. లోపలికి ఒకే పెద్ద గేటు.",
       "Campus chuttoo oke itika goda. Lopaliki oke peddha gate.", 3,
       [b.photo(P["north"]), b.photo(P["walltrees"], cue="గేటు")])
b.beat("t18", "పై అంతస్తుల గదులు మేఘాలను తాకుతున్నట్టు ఉండేవని, ఆ బయోగ్రఫీ రాసింది.",
       "Pai anthasthula gadhulu meghaalanu thaakuthunnattu undevani, aa biography raasindhi.", 3,
       scene=doc("The Life of Hiuen-Tsiang by the Shaman Hwui Li", "tr. Samuel Beal (1911), Book III p. 111: " + LIFE, "ABOVE THE CLOUDS",
                 ["and the upper rooms tower above the clouds."], "and the upper rooms tower above the clouds."), search=P["walltrees"])
b.beat("t19", "లోతైన చెరువుల్లో నీలి కలువలు, ఎర్రటి పూలు, చుట్టూ మామిడి తోటల నీడ.",
       "Lothaina cheruvullo neeli kaluvalu, errati poolu, chuttoo maamidi thotala needa.", 3,
       [b.film("lotus pond india", P["well"]), b.film("mango tree orchard", P["s60"], cue="మామిడి")])
b.beat("t20", "ఇంత పెద్ద క్యాంపస్‌ని, ఆరుగురు రాజులు ఒకరి తర్వాత ఒకరు కట్టారు.",
       "Intha peddha campusni, aaruguru raajulu okari tharvaatha okaru kattaaru.", 3,
       [b.photo(P["s01"])])
b.beat("t21", "పునాది తవ్వుతుంటే, ఇది వెయ్యేళ్ళు వెలుగుతుంది అని ఒక జ్యోతిష్కుడు చెప్పాడని కథ.",
       "Punaadhi thavvuthunte, idhi veyyellu veluguthundhi ani oka jyothishkudu cheppaadani katha.", 3,
       [b.ai("workers in dhotis digging a foundation trench in red earth while an old man in a white shawl stands watching, all seen from behind",
             "a prophecy at the foundation", "baskets of earth, bamboo poles, a mango grove", people="labourers in dhotis and one old man in a white shawl, seen from behind",
             light="warm late afternoon sun")])
b.beat("t22", "ఆ జోస్యం దాదాపు నిజమైంది. ఈ చోటు దాదాపు ఎనిమిది వందల ఏళ్ళు నడిచింది.",
       "Aa jyosyam dhaadhaapu nijamaindhi. Ee chotu dhaadhaapu enimidhi vandhala ellu nadichindhi.", 3,
       [b.photo(P["s05"])], callout="800", callout_sub="ఏళ్ళు")

# ---------------- chapter 4: guests from far away
b.beat("f0", "ఈ క్యాంపస్ పేరు ఇండియా దాటి, సముద్రాలు కూడా దాటి వెళ్ళింది.",
       "Ee campus peru India dhaati, samudhraalu kooda dhaati vellindhi.", 4,
       [b.film("ocean waves sailing ship", P["s10"])])
b.beat("f1", "సుమత్రా దీవిని ఏలిన బాలపుత్రదేవుడు అనే రాజు, ఇక్కడ ఒక విహారం కట్టించాడు.",
       "Sumathra dheevini elina Baalaputhradhevudu ane raaju, ikkada oka vihaaram kattinchaadu.", 4,
       scene=geomap([([85.4439, 25.1367], "Nalanda", 0.4), ([101.4, -0.6], "Sumatra", 1.6)], [([101.4, -0.6], [85.4439, 25.1367], 2.2)]), search=P["s15"])
b.beat("f2", "ఆ విహారం ఖర్చుల కోసం, ఐదు ఊళ్ళ ఆదాయం కూడా రాసిచ్చారు.",
       "Aa vihaaram kharchula kosam, aidhu oolla aadhaayam kooda raasichchaaru.", 4,
       [b.photo(P["mon7"])], callout="5", callout_sub="ఊళ్ళు")
b.beat("f3", "అంటే పన్నెండు వందల ఏళ్ళ క్రితమే, ఇంటర్నేషనల్ క్యాంపస్. దిమ్మతిరిగే నిజం.",
       "Ante pannendu vandhala ella krithame, international campus. Dhimmathirige nijam.", 4,
       [b.photo(P["m5c"])])
b.beat("f4", "ఇంకో కథ కూడా ఉంది. నాగార్జునుడు ఇక్కడ పాఠాలు చెప్పాడని అంటారు.",
       "Inko katha kooda undhi. Naagaarjunudu ikkada paataalu cheppaadani antaaru.", 4,
       [b.ai("an old teacher in a simple saffron robe seated under a large tree teaching a few students, seen from far behind",
             "the old story of a great teacher", "a palm-leaf book, roots of the tree, soft dust", people="Buddhist monks of ancient times in saffron robes, seen from far behind, faces not visible",
             light="soft golden afternoon light")])
b.beat("f5", "కానీ ఆ మాటకి ప్రూఫ్ చాలా తక్కువ అని, చరిత్రకారులే రాస్తున్నారు.",
       "Kaani aa maataki proof chaala thakkuva ani, charithrakaarule raasthunnaaru.", 4,
       [b.photo(P["s15"])])
b.beat("f6", "షువాన్‌జాంగ్ ఇక్కడ ఏళ్ళ తరబడి చదివాడు. ఇత్సింగ్ అయితే పదేళ్ళు ఉన్నాడు.",
       "Xuanzang ikkada ella tharabadi chadhivaadu. Itsing ayithe padhellu unnaadu.", 4,
       scene=split(P["in1"], "XUANZANG", P["m5c"], "YIJING: 10 YEARS"), search=P["in1"])
b.beat("f7", "చదువు అయిపోయాక ఒకటే ప్రశ్న. ఈ జ్ఞానం అంతా ఇంటికి ఎలా మోసుకెళ్ళాలి?",
       "Chadhuvu ayipoyaaka okate prashna. Ee gnaanam anthaa intiki elaa mosukellaali?", 4,
       [b.ai("bundles of palm-leaf books wrapped in red cloth and tied with cord, stacked on a brick floor beside a bamboo backpack",
             "packing to go home", "red cloth, wooden covers, cord knots", cam="high angle top view, 35 mm lens", **{**CELL, "people": "no people visible"},
             clip=("cloth-wrapped bundles of palm-leaf books lie stacked beside a backpack in lamp light.", "the lamp flame flickers softly.",
                   "the flame keeps flickering gently, the light stays steady to the end.", "very slow push in", "gentle flicker of a small flame", "quiet room"),
             frm="still")])

# ---------------- chapter 5: the river that swallowed books
b.look(**RIVER)
b.beat("r0", "పుస్తకాల మూటలు ఒక పడవ ఎక్కాయి. షువాన్‌జాంగ్ చైనాకి తిరిగి వెళ్తున్నాడు.",
       "Pusthakaala mootalu oka padava ekkaayi. Xuanzang Chinaki thirigi velthunnaadu.", 4,
       [b.ai("cloth-wrapped book bundles being loaded onto a wooden ferry boat at a river bank, boatmen seen from behind",
             "the books go on the boat", "ropes, wet planks, a bamboo pole", light="pale grey morning light", weather="calm grey morning"),
        b.film("river boat india", P["s10"], cue="పడవ")])
b.beat("r1", "పెద్ద నది సింధు. పుస్తకాలకి కాపలాగా, ఒక మనిషి పడవలోనే కూర్చున్నాడు.",
       "Peddha nadhi Sindhu. Pusthakaalaki kaapalaagaa, oka manishi padavalone koorchunnaadu.", 4,
       scene=geomap([([85.4439, 25.1367], "Nalanda", 0.3), ([72.43, 34.03], "Sindhu crossing", 1.4), ([108.94, 34.34], "Chang'an (China)", 2.6)],
                    [([85.4439, 25.1367], [72.43, 34.03], 0.8), ([72.43, 34.03], [108.94, 34.34], 2.0)]), search=P["s10"])
b.beat("r2", "నది మధ్యలోకి రాగానే, ఒక్కసారిగా గాలి, అలలు లేచాయి.",
       "Nadhi madhyaloki raagaane, okkasaarigaa gaali, alalu lechaayi.", 4,
       [b.ai("a loaded wooden ferry boat tossing on rough brown waves in the middle of a wide river, seen from far",
             "the storm hits mid-river", "white spray, dark clouds, a bundle about to slide", cam="wide establishing shot, 24 mm lens, low angle",
             clip=("a wooden boat loaded with bundles rocks on rough brown river waves under grey clouds.", "the waves lift the boat and spray flies.",
                   "the boat keeps rocking, the light stays steady to the end.", "slow drift sideways", "rough waves, wind-blown spray", "howling wind, splashing water"),
             hero=True, frm="still")])
b.beat("r3", "పడవ ఊగిపోయింది. కాపలా మనిషికి ముచ్చెమటలు పట్టాయి, నీళ్ళలో పడిపోయాడు.",
       "Padava oogipoyindhi. Kaapalaa manishiki muchchematalu pattaayi, neellalo padipoyaadu.", 4,
       [b.ai("rough brown water splashing over the side of a wooden boat, a hand reaching out from the water towards the boat edge, close up",
             "the keeper falls in", "spray, a rope trailing in the water", cam="tight close-up, 85 mm lens, shallow depth of field")])
b.beat("r4", "అతన్ని కాపాడారు. కానీ యాభై పుస్తకాల ప్రతులు, నదిలో కొట్టుకుపోయాయి.",
       "Athanni kaapaadaaru. Kaani yaabhai pusthakaala prathulu, nadhilo kottukupoyaayi.", 4,
       [b.ai("a few cloth-wrapped bundles floating away on rough brown water, seen from a boat",
             "the books float away", "red cloth darkened by water, foam", cam="medium shot, 35 mm lens, eye level", label="50 LOST", te="యాభై పోయాయి")],
       reveal=True)
b.beat("r5", "ఒడ్డుకి వచ్చిన రాజు అన్నాడట, పూల విత్తనాలు తీసుకెళ్తే ఈ నది ఇలాగే చేస్తుంది అని.",
       "Odduki vachchina raaju annaadata, poola vitthanaalu theesukelthe ee nadhi ilaage chesthundhi ani.", 4,
       [b.film("river waves india", P["s30"])])
b.beat("r6", "మిగతా పుస్తకాలు కాపాడుకున్నారు. మరి నలందలో మిగిలిన పుస్తకాల సంగతి ఏంటి?",
       "Migathaa pusthakaalu kaapaadukunnaaru. Mari Nalandalo migilina pusthakaala sangathi enti?", 4,
       [b.ai("wet cloth-wrapped bundles laid out to dry on a sandy river bank in weak sunshine",
             "what was saved", "footprints in the sand, a wooden boat pulled up", light="weak sun breaking through clouds", weather="clearing after a storm")])
b.beat("r7", "చైనా చేరేసరికి, అతని దగ్గర ఆరు వందల యాభై ఏడు పుస్తకాలు ఉన్నాయి.",
       "China cheresariki, athani dhaggara aaru vandhala yaabhai edu pusthakaalu unnaayi.", 4,
       scene=doc("The Life of Hiuen-Tsiang by the Shaman Hwui Li", "tr. Samuel Beal (1911), Book VI: " + LIFE, "657 BOOKS",
                 ["altogether 520 fasciculi, comprising 657 distinct volumes, carried upon twenty horses."],
                 "comprising 657 distinct volumes, carried upon twenty horses."), search=P["museum"], callout="657", callout_sub="పుస్తకాలు")
b.beat("r8", "వాటిని మోయడానికి ఇరవై గుర్రాలు కావాల్సి వచ్చాయి. కళ్లు తిరిగే లెక్క.",
       "Vaatini moyadaaniki iravai gurraalu kaavaalsi vachchaayi. Kallu thirige lekka.", 4,
       [b.ai("a long line of twenty loaded horses walking on a dusty road, each carrying cloth-wrapped bundles, seen from behind",
             "the caravan of books", "dust, packs tied with rope, low hills", cam="wide establishing shot, 24 mm lens, low angle",
             people="a few travellers in brown robes walking beside the horses, seen from behind", setting="a dusty caravan road in Central Asia, low brown hills",
             weather="dry clear day", light="bright afternoon sun", label="20 HORSES", te="ఇరవై గుర్రాలు")])
b.beat("r9", "వాటిలో డెబ్బై నాలుగు పుస్తకాలను, అతనే స్వయంగా చైనా భాషలోకి అనువదించాడు.",
       "Vaatilo debbai naalugu pusthakaalanu, athane swayamgaa China bhaashaloki anuvadhinchaadu.", 4,
       [b.ai("an old monk's hand writing Chinese brush strokes on a long paper scroll beside an open palm-leaf book, close up",
             "the long work of translation", "an ink stone, a brush, a palm-leaf book held open with a stone", cam="tight close-up, 85 mm lens, shallow depth of field",
             **{**CELL, "setting": "a quiet Chinese monastery study room of the 7th century, a low wooden desk"})], callout="74", callout_sub="అనువాదాలు")
b.beat("r10", "ఈ ట్విస్ట్ గుర్తుపెట్టుకోండి. ఇక్కడ నేర్చుకున్న జ్ఞానంలో కొంత, నలంద బయటే బతికింది.",
       "Ee twist gurthupettukondi. Ikkada nerchukunna gnaanamlo kontha, Nalanda bayate bathikindhi.", 4,
       [b.photo(P["museum"])])
b.beat("r11", "ఇలాంటి యాత్రికుల రాతల వల్లే, మనకి ఇప్పుడు నలంద గురించి ఇంత తెలుసు.",
       "Ilaanti yaathrikula raathala valle, manaki ippudu Nalanda gurinchi intha thelusu.", 4,
       [b.photo(P["s40"])])

# ---------------- chapter 6: the fortress that was a college
b.look(**FORT)
b.beat("k0", "ఇక్కడే కథ అడ్డం తిరిగింది. పోషించే రాజులు మెల్లగా బలహీనమయ్యారు.",
       "Ikkade katha addam thirigindhi. Poshinche raajulu mellagaa balaheenamayyaaru.", 5,
       [b.photo(P["ruins42"])])
b.beat("k1", "డబ్బు ఇచ్చే వాళ్ళు తగ్గారు. ఆ తర్వాత, కొత్త సైన్యాలు బీహార్ వైపు వచ్చాయి.",
       "Dabbu ichche vaallu thaggaaru. Aa tharvaatha, kottha sainyaalu Bihar vaipu vachchaayi.", 5,
       scene=doc("Nomination of Nalanda Mahavihara, World Heritage List", "Archaeological Survey of India for UNESCO (2015): " + DOSSIER, "THE LAST YEARS",
                 ["Furthermore, the growing power of the Khilji army by 13th century CE became consequential to the existence of the Mahaviharas."],
                 "the growing power of the Khilji army by 13th century CE became consequential to the existence of the Mahaviharas."), search=P["ruins42"])
b.beat("k2", "అందులో ఒక సేనాని పేరు బఖ్తియార్ ఖిల్జీ. ఈ పేరు మీరు వినే ఉంటారు.",
       "Andhulo oka senaani peru Bakhtiyar Khilji. Ee peru meeru vine untaaru.", 5,
       [b.ai("the silhouette of one horseman on a hill against a hazy sky, seen from behind", "the general", "a spear, a flag, dust",
             cam="medium shot, 35 mm lens, eye level", label="BAKHTIYAR KHILJI")])
b.beat("k3", "అతని దాడి గురించి, ఆ కాలంలోనే బతికిన మిన్హాజ్ అనే చరిత్రకారుడు రాశాడు.",
       "Athani dhaadi gurinchi, aa kaalamlone bathikina Minhaj ane charithrakaarudu raashaadu.", 5,
       [b.ai("an old handwritten Persian book lying open on a carpet under a lamp, the lines blurred, close up",
             "the chronicle", "worn leather cover, a reed pen", cam="tight close-up, 85 mm lens, shallow depth of field",
             people="no people visible", setting="a writer's room of the 13th century, a low carpet and cushion", light="one oil lamp, warm light",
             label="TABAQAT-I-NASIRI")])
b.beat("k4", "అతను ఈ కథని, దాడిలో పాల్గొన్న ఒక సైనికుడి నోటి నుంచే విన్నాడు.",
       "Athanu ee kathani, dhaadilo paalgonna oka sainikudi noti nunchey vinnaadu.", 5,
       [b.photo(P["s25"])])
b.beat("k5", "ఒక కోట మీద హఠాత్తుగా దాడి. రెండు వందల గుర్రపు సైనికులు.",
       "Oka kota meedha hataatthugaa dhaadi. Rendu vandhala gurrapu sainikulu.", 5,
       [b.ai("a tall brick gateway of a walled monastery on the plain, dust rising in front of it, seen from far away",
             "the sudden attack on the gate", "dust clouds, small dark shapes of riders, palm trees", cam="wide establishing shot, 24 mm lens, low angle",
             label="200 HORSEMEN", te="రెండు వందల గుర్రాలు")])
b.beat("k6", "అక్కడ ఉన్న వాళ్ళు తల గుండు చేసుకున్న వాళ్ళు. వాళ్ళను చంపేశారని ఆ పుస్తకమే రాసింది.",
       "Akkada unna vaallu thala gundu chesukunna vaallu. Vaallanu champeshaarani aa pusthakame raasindhi.", 5,
       [b.photo(P["lower"])])
b.beat("k7", "అక్కడ చాలా పుస్తకాలు దొరికాయి. కానీ చదివి చెప్పేవాళ్ళు ఎవరూ మిగల్లేదు.",
       "Akkada chaalaa pusthakaalu dhorikaayi. Kaani chadhivi cheppevaallu evaroo migalledhu.", 5,
       [b.ai("scattered palm-leaf pages lying on a dusty brick floor in an empty hall, close up", "books nobody can read now",
             "broken cord, wooden covers, dust", cam="tight close-up, 85 mm lens, shallow depth of field", people="no people visible",
             setting="an empty brick hall, a dark doorway", light="dusty slanting daylight")])
b.beat("k8", "తర్వాత వాళ్ళకి అర్థమైంది. ఆ కోట మొత్తం, ఒక కాలేజీ అని.",
       "Tharvaatha vaallaki arthamaindhi. Aa kota motham, oka college ani.", 5,
       scene=doc("Tabakat-i-Nasiri, vol. 1", "Minhaj-us-Siraj, tr. H. G. Raverty (1881), p. 552: " + TABAQAT, "A FORTRESS?",
                 ["There were a great number of books there",
                  "it was found that the whole of that fortress and city was a college, and in the Hindui tongue, they call a college Bihar."],
                 "the whole of that fortress and city was a college"), search=P["north"], reveal=True)
b.beat("k9", "కానీ అసలు ట్విస్ట్ ఇది. ఆ పుస్తకంలో నలంద అనే పేరే లేదు.",
       "Kaani asalu twist idhi. Aa pusthakamlo Nalanda ane pere ledhu.", 5,
       [b.photo(P["s50"])], reveal=True)
b.beat("k10", "అతను రాసింది బీహార్ అనే చోటు గురించి. అక్కడ ఒదంతపురి అనే ఇంకో పెద్ద విహారం ఉండేది.",
       "Athanu raasindhi Bihar ane chotu gurinchi. Akkada Odhanthapuri ane inko peddha vihaaram undedhi.", 5,
       scene=geomap([([85.4439, 25.1367], "Nalanda", 0.4), ([85.5236, 25.1982], "Odantapuri (Bihar Sharif)", 1.6), ([85.4210, 25.0300], "Rajgir", 2.6)]),
       search=P["north"])
b.beat("k11", "అందుకే ఆ దాడి నలంద మీదేనా, ఒదంతపురి మీదా? చరిత్రకారులు ఒకే మాట మీద లేరు.",
       "Andhuke aa dhaadi Nalanda meedhenaa, Odhanthapuri meedhaa? Charithrakaarulu oke maata meedha leru.", 5,
       [b.photo(P["mon7"])])
b.beat("k12", "నలంద ఒక్క రోజులో పడిపోలేదు. పన్నెండు ముప్పై ఐదు నాటికి, కనీసం మూడు సార్లు దాడులు జరిగాయి.",
       "Nalanda okka rojulo padipoledhu. Pannendu muppai aidhu naatiki, kaneesam moodu saarlu dhaadulu jarigaayi.", 5,
       [b.photo(P["ruins40"])], callout="3", callout_sub="దాడులు")
b.beat("k13", "అయినా అది పూర్తిగా చనిపోలేదు. ఇక్కడే మన మొదటి సీన్ తిరిగి వస్తుంది.",
       "Ayinaa adhi poorthigaa chanipoledhu. Ikkade mana modhati scene thirigi vasthundhi.", 5,
       [b.photo(P["in5"])])

# ---------------- chapter 7: the last teacher
b.look(**NIGHT1235)
b.beat("l0", "ధర్మస్వామి అనే టిబెట్ సన్యాసి, పన్నెండు ముప్పై ఐదులో నలంద చేరాడు.",
       "Dharmaswaami ane Tibet sanyaasi, pannendu muppai aidhulo Nalanda cheraadu.", 5,
       [b.ai("a young monk in a dark maroon robe walking alone along a dusty path towards low broken brick ruins, seen from behind",
             "the Tibetan pilgrim arrives", "a cloth bag, a walking staff, weeds", light="hot afternoon sun, haze", label="DHARMASVAMIN")])
b.beat("l1", "అక్కడ ఎనభై నాలుగు విహారాలు ఉన్నాయి. చాలా వాటిని సైనికులు పాడు చేశారు.",
       "Akkada enabhai naalugu vihaaraalu unnaayi. Chaalaa vaatini sainikulu paadu chesaaru.", 5,
       [b.photo(P["s60"]), b.photo(P["ruins42"], cue="పాడు")], callout="84", callout_sub="విహారాలు")
b.beat("l2", "రెండే విహారాలు వాడుకునేలా మిగిలాయి. చూసుకునే వాళ్ళు, పూజ చేసే వాళ్ళు ఎవరూ లేరు.",
       "Rende vihaaraalu vaadukunelaa migilaayi. Choosukune vaallu, pooja chese vaallu evaroo leru.", 5,
       scene=check("NALANDA, 1235", ("84 విహారాలు", True, 0.8), ("చాలా పాడయ్యాయి", False, 2.0), ("2 మాత్రమే పనికొచ్చేవి", True, 3.2)), search=P["in1"])
b.beat("l3", "అయినా ఒక గురువు అక్కడే ఉండిపోయాడు. పేరు రాహుల శ్రీభద్రుడు.",
       "Ayinaa oka guruvu akkade undipoyaadu. Peru Raahula Shreebhadhrudu.", 5,
       [b.ai("a very old thin monk in a faded saffron robe sitting alone on a mat under a mosquito curtain in a damaged brick cell, seen from behind",
             "the last head teacher stays", "a thin cloth curtain, a small lamp, cracked plaster", label="RAHULA SRIBHADRA")])
b.beat("l4", "వయసు తొంభై దాటింది. అయినా డెబ్బై మంది ఆయన దగ్గర ఇంకా చదువుకుంటున్నారు.",
       "Vayasu thombhai dhaatindhi. Ayinaa debbai mandhi aayana dhaggara inkaa chadhuvukuntunnaaru.", 5,
       [b.ai("a small group of monks seated in rows on a cracked brick floor around an old teacher, seen from behind, lamps on the floor",
             "the last class in the ruins", "palm-leaf books, broken walls, a few oil lamps",
             clip=("monks sit quietly in rows around an old teacher in a ruined brick hall, seen from behind.", "the small lamp flames flicker softly.",
                   "the flames keep flickering, the light stays steady to the end.", "locked camera, very slow push in", "flickering small flames", "a low voice, crickets"),
             frm="still", label="70 STUDENTS", te="డెబ్బై మంది")])
b.beat("l5", "నలంద ఆఖరి గురువుకి, ఒక రోజు జైలు నుంచి సీక్రెట్ మెసేజ్ వచ్చింది.",
       "Nalanda aakhari guruvuki, oka roju jail nunchi secret message vachchindhi.", 5,
       [b.ai("a traveller in a white dhoti handing a folded cloth note to a monk at a dark doorway, both seen from the side as shadows",
             "a secret message arrives", "a lamp behind them, dust", cam="medium shot, 35 mm lens, eye level",
             people="a traveller in a white dhoti and one monk in a maroon robe, faces not visible")])
b.beat("l6", "గురువుకి అండగా ఉన్న జయదేవుడు అనే భక్తుడిని, సైన్యం అధికారి బంధించాడు.",
       "Guruvuki andagaa unna Jayadhevudu ane bhakthudini, sainyam adhikaari bandhinchaadu.", 5,
       [b.photo(P["lower"])])
b.beat("l7", "అతను పంపిన మాట ఒక్కటే. గురువుని చంపబోతున్నారు, వెంటనే పారిపోండి.",
       "Athanu pampina maata okkate. Guruvuni champabothunnaaru, ventane paaripondi.", 5,
       [b.ai("a folded cloth note lying on a brick step beside a small oil lamp, close up", "the warning", "rough cloth, a cord, dust",
             cam="tight close-up, 85 mm lens, shallow depth of field", people="no people visible")])
b.beat("l8", "మెసేజ్ వినగానే శిష్యులంతా పారిపోయారు. ఆ ముసలి గురువు మాత్రం కదల్లేదు.",
       "Message vinagaane shishyulanthaa paaripoyaaru. Aa musali guruvu maathram kadhalledhu.", 5,
       [b.ai("monks hurrying out through a broken gateway into the evening, while one old monk stays seated inside, seen from behind",
             "everyone runs, he stays", "dust kicked up, lamps left behind")])
b.beat("l9", "నాకు తొంభై ఏళ్ళు దాటాయి. తప్పించుకున్నా ఒకటే, లేకపోయినా ఒకటే అన్నాడు.",
       "Naaku thombhai ellu dhaataayi. Thappinchukunnaa okate, lekapoyinaa okate annaadu.", 5,
       scene=doc("Biography of Dharmasvamin (1959)", "G. Roerich (tr.), K. P. Jayaswal Research Institute, Patna 1959, p. 93: " + DHARMA, "I AM MORE THAN NINETY",
                 ["Having been advised to flee, the Guru said, \u201cYou flee! I am more than ninety years old.\u201d"],
                 "I am more than ninety years old."), search=P["ruins40"])
b.beat("l10", "టిబెట్ శిష్యుడు మాత్రం అన్నాడు, చంపినా సరే, మిమ్మల్ని వదిలి వెళ్ళను.",
       "Tibet shishyudu maathram annaadu, champinaa sare, mimmalni vadhili vellanu.", 5,
       [b.ai("a young monk in a maroon robe kneeling before an old seated monk, both seen from the side as dark shapes against a lamp",
             "the student refuses to leave", "a lamp between them, cracked walls")])
b.beat("l11", "గురువు సంతోషించి అడిగాడు, నన్ను మోసుకెళ్తావా? అయితే ఇద్దరం వెళ్దాం.",
       "Guruvu santhoshinchi adigaadu, nannu mosukelthaavaa? Ayithe iddharam veldhaam.", 5,
       [b.photo(P["niche"])])
b.beat("l12", "శిష్యుడు గురువుని భుజాల మీద ఎత్తుకున్నాడు. కొంచెం బియ్యం, చక్కెర, ఇష్టమైన పుస్తకాలు.",
       "Shishyudu guruvuni bhujaala meedha etthukunnaadu. Konchem biyyam, chakkera, ishtamaina pusthakaalu.", 5,
       [b.ai("a small cane basket holding a cloth bag of rice, a lump of brown sugar and two palm-leaf books tied with cord, close up",
             "what they took", "rough cane, red cord, dust", cam="tight close-up, 85 mm lens, shallow depth of field", people="no people visible"),
        b.ai("a young monk lifting a very old monk onto his back in a dark brick doorway, both seen from behind",
             "he lifts his teacher", "a lamp left on the floor behind", cue="భుజాల")])
b.beat("l13", "క్యాంపస్‌కి కొంచెం దూరంలో ఉన్న ఒక చిన్న గుడిలో, ఇద్దరూ దాక్కున్నారు.",
       "Campuski konchem dhooramlo unna oka chinna gudilo, iddharoo dhaakkunnaaru.", 5,
       [b.ai("a small half-broken brick shrine among weeds at dusk, a dark doorway, nobody visible", "the hiding place",
             "loose bricks, a thorny bush, the first stars", cam="wide establishing shot, 24 mm lens, low angle", people="no people visible",
             clip=("a small broken brick shrine stands among weeds at dusk, its doorway dark.", "the weeds sway a little in a warm breeze.",
                   "the weeds keep swaying softly, the light stays steady to the end.", "very slow push in", "grass moving in a light breeze", "crickets, a soft wind"),
             hero=True, frm="still")])
b.beat("l14", "కాసేపటికే మూడు వందల మంది సైనికులు, ఆయుధాలతో అక్కడికి వచ్చారు.",
       "Kaasepatike moodu vandhala mandhi sainikulu, aayudhaalatho akkadiki vachchaaru.", 5,
       [b.ai("many dark shapes of soldiers with spears walking between ruined brick walls at dusk, seen from far away behind a broken wall",
             "the soldiers search", "spear tips against the sky, dust", cam="high three-quarter angle, 28 mm lens",
             people="soldiers of the 13th century with spears and round shields, seen far away as dark shapes, faces not visible")])
b.beat("l15", "వెతికారు, వెతికారు... కానీ వాళ్ళు కనిపించలేదు. సైనికులు వెనక్కి వెళ్ళిపోయారు.",
       "Vethikaaru, vethikaaru... kaani vaallu kanipinchaledhu. Sainikulu venakki vellipoyaaru.", 5,
       [b.ai("an empty ruined brick courtyard at night after the soldiers have gone, footprints in the dust", "they are gone",
             "trampled weeds, footprints, a dropped torch stick unlit", cam="wide establishing shot, 24 mm lens, low angle", people="no people visible",
             light="moonlight, deep blue shadows")], reveal=True)
b.beat("l16", "ఆ ముసలి గురువు బతికాడు. ఈ కథ రాయించింది ఆ శిష్యుడే.",
       "Aa musali guruvu bathikaadu. Ee katha raayinchindhi aa shishyude.", 5,
       [b.ai("an old monk and a young monk sitting side by side at dawn on a broken brick step, seen from behind",
             "the morning after", "first light on the bricks, a basket beside them", light="soft first light of dawn")])
b.beat("l17", "నలంద పని చేస్తున్నప్పుడు చూసి రాసిన ఆఖరి రికార్డు, అదే అంటారు నిపుణులు.",
       "Nalanda pani chesthunnappudu choosi raasina aakhari record, adhe antaaru nipunulu.", 5,
       scene=doc("Nomination of Nalanda Mahavihara, World Heritage List", "Archaeological Survey of India for UNESCO (2015), p. 18: " + DOSSIER, "THE LAST EYEWITNESS",
                 ["By 1235 CE the Nalanda Mahavihara had been ravaged at least thrice and the 13thcentury CE account of Dharmasvamin, a Tibetan Monk remains the last description of the Mahavihara under use."],
                 "remains the last description of the Mahavihara under use."), search=P["pano"])

# ---------------- chapter 8: 700 years under the soil
b.look(**DIG)
b.beat("u0", "తర్వాత నలంద పేరు, దాదాపు ఏడు వందల ఏళ్ళు ఎక్కడా వినిపించలేదు.",
       "Tharvaatha Nalanda peru, dhaadhaapu edu vandhala ellu ekkadaa vinipinchaledhu.", 6,
       [b.ai("a wide low grassy mound with a few bricks showing through, cattle grazing, a village of mud houses far behind",
             "the ruins have become a hill", "palm trees, cow dung cakes on a wall, dry grass", cam="wide establishing shot, 24 mm lens, low angle",
             people="a cowherd boy in a dhoti seen tiny and from behind", setting="the flat plains of Bihar in the 1800s, a mud-walled village",
             light="soft evening sun", grade="natural warm colours, realistic film still",
             clip=("a grassy mound with bricks showing through stands on flat plains, cattle grazing near it.", "the grass moves in a light breeze.",
                   "the grass keeps moving softly, the light stays steady to the end.", "very slow pan right", "grass in the breeze", "distant cattle bells, birds"),
             frm="still")], callout="700", callout_sub="ఏళ్ళు")
b.beat("u1", "ఎర్ర ఇటుకల గోడల మీద మట్టి పేరుకుని, అవి దిబ్బలుగా మారిపోయాయి.",
       "Erra itukala godala meedha matti perukuni, avi dhibbalugaa maaripoyaayi.", 6,
       [b.photo(P["s10"])])
b.beat("u2", "ఎయిటీన్ ఫిఫ్టీ త్రీలో, షువాన్‌జాంగ్ పుస్తకం ఫ్రెంచ్ భాషలోకి వచ్చింది. అదే ఒక మ్యాప్‌లా పనిచేసింది.",
       "Eighteen fifty threelo, Xuanzang pusthakam French bhaashaloki vachchindhi. Adhe oka maplaa panichesindhi.", 6,
       [b.ai("an old printed book in French lying open on a wooden desk beside a brass compass and a hand-drawn map, close up",
             "the old account becomes a guide", "yellowed paper, a pencil, a magnifying glass", cam="tight close-up, 85 mm lens, shallow depth of field",
             people="no people visible", setting="a 19th century scholar's study, a wooden desk", light="window light", label="1853")])
b.beat("u3", "బర్గావ్ అనే ఊరి దగ్గరి దిబ్బలే నలంద అని, బ్రిటిష్ అధికారులు గుర్తించారు.",
       "Bargaon ane oori dhaggari dhibbale Nalanda ani, British adhikaarulu gurthinchaaru.", 6,
       [b.photo(P["long"])])
b.beat("u4", "ఎయిటీన్ సిక్స్టీ టూలో, అలెగ్జాండర్ కన్నింగ్‌హామ్ ఈ చోటుని సర్వే చేశాడు.",
       "Eighteen sixty twolo, Alexander Cunningham ee chotuni survey chesaadu.", 6,
       [b.photo(P["y1993"])], callout="1862", callout_sub="సర్వే")
b.beat("u5", "నైన్టీన్ సిక్స్టీన్ నుంచి దాదాపు ఇరవై ఏళ్ళు, ఏఎస్ఐ తవ్వకాలు జరిపింది.",
       "Nineteen sixteen nunchi dhaadhaapu iravai ellu, ASI thavvakaalu jaripindhi.", 6,
       [b.ai("labourers carrying baskets of earth up wooden ladders out of a deep cut in a big mound, red brick walls showing in the cut, seen from behind",
             "the dig begins", "baskets, ladders, a canvas tent, measuring poles", cam="high three-quarter angle, 28 mm lens", label="1916-1938")])
b.beat("u6", "ఎనిమిది అడుగుల మట్టి కింద నుంచి, పదకొండు విహారాలు బయటపడ్డాయి.",
       "Enimidhi adugula matti kindha nunchi, padhakondu vihaaraalu bayatapaddaayi.", 6,
       [b.photo(P["mon5"]), b.photo(P["m1ab"], cue="పదకొండు")], callout="11", callout_sub="విహారాలు")
b.beat("u7", "ప్రతి గది గోడలో పుస్తకాలు పెట్టుకునే గూళ్ళు. బావులు, మురుగు కాలువలు, వంట పొయ్యిలు.",
       "Prathi gadhi godalo pusthakaalu pettukune goollu. Baavulu, murugu kaaluvalu, vanta poyyilu.", 6,
       [b.photo(P["niche"]), b.photo(P["well"], cue="బావులు")])
b.beat("u8", "ఇరవై మూడు హెక్టార్ల ఈ చోటుని, ట్వెంటీ సిక్స్టీన్‌లో యునెస్కో వరల్డ్ హెరిటేజ్‌గా ప్రకటించింది.",
       "Iravai moodu hectarla ee chotuni, twenty sixteenlo UNESCO World Heritagegaa prakatinchindhi.", 6,
       scene=doc("Three Sites in India Inscribed in World Heritage List", "Embassy of India, Astana, 28 July 2016: " + EMBASSY, "UNESCO, 2016",
                 ["The Nalanda Mahavihara, founded in 5th century CE, was an international centre for organized learning.",
                  "It attracted scholars from Indian subcontinent and beyond and received patronage of local rulers and foreign kings for unbroken period of 800 years."],
                 "The Nalanda Mahavihara, founded in 5th century CE, was an international centre for organized learning."), search=P["pano"])
b.beat("u9", "నలంద లైబ్రరీ కథ మీరు వినే ఉంటారు. తొమ్మిది అంతస్తులు, తొంభై లక్షల పుస్తకాలు.",
       "Nalanda library katha meeru vine untaaru. Thommidhi anthasthulu, thombhai lakshala pusthakaalu.", 6,
       [b.photo(P["corridor"])])
b.beat("u10", "రత్నసాగర, రత్నోదధి, రత్నరంజక అనే మూడు లైబ్రరీలు ఉండేవని చెబుతారు.",
       "Rathnasaagara, Rathnodhadhi, Rathnaranjaka ane moodu librarylu undevani chebuthaaru.", 6,
       [b.ai("three tall red-brick buildings with tiled roofs in soft morning mist, their outlines faint, seen from far away",
             "the three libraries of the old stories", "mango trees, a lotus pond in front, mist", **OLD, label="3 LIBRARIES?", te="మూడు లైబ్రరీలా?")])
b.beat("u11", "తొమ్మిది అంతస్తుల మాట, ఒక టిబెట్ పుస్తకం నుంచి వచ్చింది.",
       "Thommidhi anthasthula maata, oka Tibet pusthakam nunchi vachchindhi.", 6,
       [b.photo(P["stupa"])])
b.beat("u12", "ఆ రోజుల్లో ఇటుకలతో అంత ఎత్తు కట్టడం కష్టమే అని, ఒక రీసెర్చర్ రాశాడు.",
       "Aa rojullo itukalatho antha etthu kattadam kashtame ani, oka researcher raashaadu.", 6,
       [b.photo(P["brick"])])
b.beat("u13", "తొంభై లక్షలు, నెలల తరబడి మంటలు... నేను చదివిన పాత రికార్డుల్లో, ఈ లెక్కలు ఎక్కడా లేవు.",
       "Thombhai lakshalu, nelala tharabadi mantalu... nenu chadhivina paatha recordullo, ee lekkalu ekkadaa levu.", 6,
       scene=check("THE OLD RECORDS", ("షువాన్‌జాంగ్: లేదు", False, 1.0), ("ఇత్సింగ్: లేదు", False, 2.2), ("మిన్హాజ్: లేదు", False, 3.4), ("ధర్మస్వామి: లేదు", False, 4.6)),
       search=P["corridor"], reveal=True)
b.beat("u14", "లైబ్రరీల ఆనవాళ్ళు తవ్వకాల్లో దొరకలేదు. అవి ఎక్కడ ఉండేవో ఇంకా తెలియదు.",
       "Libraryla aanavaallu thavvakaallo dhorakaledhu. Avi ekkada undevo inkaa theliyadhu.", 6,
       [b.photo(P["s01"])])
b.beat("u15", "కానీ నలంద జ్ఞానం మొత్తం చనిపోలేదు. కొంత గుర్రాల మీద, పడవల మీద బయటికి వెళ్ళింది.",
       "Kaani Nalanda gnaanam motham chanipoledhu. Kontha gurraala meedha, padavala meedha bayatiki vellindhi.", 6,
       [b.film("horses walking dust", P["s30"])])
b.beat("u17", "షువాన్‌జాంగ్ మోసుకెళ్ళిన పుస్తకాలు, ధర్మస్వామి మోసుకెళ్ళిన గురువు... రెండూ ఒకే మాట చెబుతాయి.",
       "Xuanzang mosukellina pusthakaalu, Dharmaswaami mosukellina guruvu... rendoo oke maata chebuthaayi.", 6,
       [b.photo(P["pano"])])
b.beat("u18", "ఒక్క మాటలో చెప్పాలంటే, లైబ్రరీని తగలబెట్టొచ్చు. మోసుకెళ్ళే మనుషుల్ని ఆపడం కష్టం.",
       "Okka maatalo cheppaalante, libraryni thagalabettochchu. Mosukelle manushulni aapadam kashtam.", 6,
       [b.ai("the long shadow of a monk carrying another monk on his back falling across ancient red-brick ruins at sunrise",
             "the closing thought", "long shadows, dew on the grass", cam="wide establishing shot, 24 mm lens, low angle", **RUIN,
             clip=("a long shadow of one man carrying another on his back lies across red-brick ruins at sunrise.", "the light grows a little warmer.",
                   "the light keeps growing softly, it stays steady to the end.", "very slow push in", "slowly warming light, a little mist", "birds at dawn"),
             frm="still")])
b.beat("u19", "లైబ్రరీ ఎక్కడ ఉండేదో, మీకేమైనా ఐడియా ఉందా? కామెంట్‌లో రాయండి.",
       "Library ekkada undedho, meekemainaa idea undhaa? Commentlo raayandi.", 6,
       [b.photo(P["s20"])])
b.beat("u20", "మన చరిత్రలో దాగిన ఇలాంటి నిజమైన కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
       "Mana charithralo dhaagina ilaanti nijamaina kathala kosam, subscribe chesukondi.", 6,
       [b.photo(P["mon1"])])

C = b.claim
claims = [
    C("In 1235 the Tibetan monk Dharmasvamin was at Nalanda; the head teacher Rahula Sribhadra was more than ninety years old and about seventy monks studied there.",
      "h1 h2 l0 l3 l4", "fact", [DHARMA_T, DOSSIER], "There resided a venerable and learned monk who was more than ninety years old"),
    C("Warned that soldiers would kill them, the old teacher told the others to flee; Dharmasvamin carried him on his shoulders to a shrine nearby with rice, sugar and books; some three hundred soldiers came, did not find them and went back.",
      "h0 h3 h4 l5 l6 l7 l8 l9 l10 l11 l12 l13 l14 l15 l16", "fact", [DHARMA_T, EBSCO],
      "While they were staying there, suddenly some three hundred Turushka soldiers appeared, armed and ready for battle."),
    C("Of the 84 viharas many were damaged and nobody looked after them; only two were in a serviceable condition in 1235.",
      "l1 l2", "fact", [DHARMA_T, DOSSIER], "The Dha-na-ba and Ghuna-bha were still in a useable condition."),
    C("Dharmasvamin's account is the last description of Nalanda while it was in use; by 1235 it had been ravaged at least three times.",
      "l17 k12", "fact", [DOSSIER, DHARMA_T], "By 1235 CE the Nalanda Mahavihara had been ravaged at least thrice"),
    C("Students from abroad had to pass hard questions from the keeper of the gate; seven or eight in ten failed, two or three were admitted.",
      "g1 g2 g3 g4 g5", "fact", [SIYUKI_T, SCROLL], "No more than two or three out of ten were admitted"),
    C("Xuanzang (Hiuen Tsiang) travelled about three years to reach India and was met near Nalanda by two hundred priests and some thousand lay people with standards, umbrellas, flowers and perfumes.",
      "g7 g8 g9 g10 g11 d12", "fact", [LIFE_T, SCROLL], "with two hundred priests and some thousand lay patrons"),
    C("The head of Nalanda was Silabhadra, whom the community did not call by his name out of respect; Xuanzang came to learn the Yoga-sastra.",
      "d0 d1 d2 d3", "fact", [LIFE_T, SCROLL], "do not venture to call him by his name"),
    C("Silabhadra's disciple told that the teacher had suffered colic for over twenty years, wished to starve himself, and in a dream saw three figures of gold, crystal and silver who told him a priest from China would come to study with him; after that the pain stopped. This is a story told in Xuanzang's biography.",
      "d4 d5 d6 d7 d8 d9 d10 d11 d13", "legend", [LIFE_T, SCROLL],
      "Do not overlook that there is a priest of the country of China who delights in examining the great Law and is desirous to study with you"),
    C("Xuanzang received each day 120 jambiras, 20 areca nuts, 20 nutmegs, an ounce of camphor and Mahasali rice that grows only in Magadha and is given to the king or great religious men; three measures of oil a month, butter daily, and a riding elephant.",
      "t0 t1 t2 t3 t4 t5", "fact", [LIFE_T, SCROLL], "Each day he received 120 Jambiras"),
    C("The king remitted the revenues of about 100 villages to the monastery; 200 householders brought rice, butter and milk daily, so the students did not need to ask for anything.",
      "t6 t7 t8", "fact", [LIFE_T, DOSSIER, ITSING_T], "has remitted the revenues of about 100 villages for the endowment of the convent"),
    C("Xuanzang's biography gives about 10,000 priests at Nalanda; Yijing, who lived there ten years, gives more than 3,000 and more than 200 villages.",
      "t9 t10 t11 f6", "fact", [LIFE_T, ITSING_T, SCROLL], "the number of the residents is great and exceeds 3,000"),
    C("Besides Buddhist books they studied the Vedas, logic (Hetuvidya), grammar (Sabdavidya), medicine (Chikitsavidya) and other subjects; about 100 pulpits for preaching were set up daily and debates ran from morning till night.",
      "t12 t13 t14 t15", "fact", [LIFE_T, DOSSIER, SIYUKI_T], "Within the Temple they arrange every day about 100 pulpits for preaching"),
    C("Nalanda used a clepsydra (water clock); the hours were announced by striking a drum in a loft.",
      "t16", "fact", [ITSING_T, DOSSIER], "followed the measure of time by a clepsydra (water clock)"),
    C("Xuanzang's biography says the whole establishment was surrounded by a brick wall with one gate, that the upper rooms towered above the clouds, with ponds of blue lotus and mango groves, and that six kings in succession built it; the ASI dossier also describes a gated wall.",
      "t17 t18 t19 t20", "fact", [LIFE_T, DOSSIER], "Thus six kings in connected succession added to these structures."),
    C("At the founding a soothsayer is said to have foretold that the monastery would flourish for a thousand years (a story recorded by Xuanzang).",
      "t21", "legend", [SIYUKI_T, SCROLL], "For a period of a thousand years it will flourish still"),
    C("Nalanda carried on organized teaching over an uninterrupted period of about 800 years and is the most ancient university of the Indian subcontinent (UNESCO).",
      "t22 u8", "fact", [UNESCO, EMBASSY, DOSSIER, SCROLL], "received patronage of local rulers and foreign kings for unbroken period of 800 years"),
    C("Balaputradeva, king of Suvarnadvipa (Sumatra), had a vihara built at Nalanda and the revenue of five villages was granted for it (9th century).",
      "f0 f1 f2 f3", "fact", [DOSSIER, SCROLL], "Balaputradeva of Suvarnadvipa who enabled the construction of a vihara"),
    C("Nagarjuna was said to have taught at Nalanda, but evidence for this is scant.",
      "f4 f5", "legend", [SCROLL], "was said to have taught here in the second century CE (though evidence for this is scant)"),
    C("Crossing the river Sindhu on the way home, a storm nearly sank the boat; the keeper of the books fell in and was rescued, but fifty manuscript copies of sutras and the flower seeds were lost; the king said rivers punish those who carry flower seeds.",
      "r0 r1 r2 r3 r4 r5 r6", "fact", [LIFE_T, JW], "there were lost fifty manuscript copies of Sutras"),
    C("Xuanzang brought back 657 volumes carried on twenty horses and translated seventy-four of them into Chinese.",
      "r7 r8 r9 r10", "fact", [LIFE_T, NLB], "comprising 657 distinct volumes, carried upon twenty horses."),
    C("The writings of Xuanzang and Yijing are the chief sources for Nalanda.",
      "r11", "fact", [SCROLL, DOSSIER], "Our chief sources for Nalanda are the writings of Xuanzang and Yijing"),
    C("Patronage dwindled with the fall of the regional powers, and the Khilji armies in the 13th century became consequential to the monasteries.",
      "k0 k1 k2", "fact", [DOSSIER, SCROLL], "the dwindling patronage and political instability"),
    C("Minhaj-us-Siraj's Tabakat-i-Nasiri tells, from a soldier who was there (Samsam-ud-Din), that Muhammad-i-Bakhtyar attacked a fortress with two hundred horsemen; its people had shaven heads and were slain; many books were found, nobody was left to read them, and the fortress and city proved to be a college called Bihar.",
      "k3 k4 k5 k6 k7 k8", "fact", [TABAQAT_T, TABAQAT2], "it was found that the whole of that fortress and city was a college"),
    C("The chronicle does not name Nalanda; it speaks of Bihar, where the Odantapuri mahavihara stood (today's Bihar Sharif); historians differ on whether the raid it describes hit Nalanda.",
      "k9 k10 k11", "disputed", [TABAQAT_T, CC, DHARMA_T, DOSSIER], "A military force had been stationed at Odantapuri (Bihar Sharif)"),
    C("For more than 700 years the site was not mentioned until British surveyors (Buchanan-Hamilton, Kittoe) identified the mounds at Bargaon; Cunningham's survey (1862) confirmed them; the remains lay under the earth for over seven centuries.",
      "u0 u1 u3 u4", "fact", [DOSSIER, UNESCO, SCROLL], "For more than 700 years no mention of the site was made"),
    C("Stanislas Julien's French translation of Xuanzang (1853) led archaeologists to the site.",
      "u2", "fact", [SCROLL, DOSSIER], "It was Stanislas Julien\u2019s French translation of Xuanzang\u2019s travels in 1853"),
    C("The ASI excavated the site for about twenty years from 1916 (to 1938), from under 8 feet of earth; eleven viharas were found; cells had wall niches for books, and wells, drains and stoves.",
      "u5 u6 u7", "fact", [DOSSIER, SCROLL], "excavated the site between 1916 and 1938"),
    C("UNESCO inscribed the 23-hectare Archaeological Site of Nalanda Mahavihara on the World Heritage List in 2016.",
      "u8", "fact", [UNESCO, EMBASSY, DOSSIER], "The 23 HA property-limits of the Property enclose all surviving remains"),
    C("Later tradition names three libraries (Ratnasagara, Ratnodadhi, Ratnaranjaka); a Tibetan source speaks of nine storeys, which seems implausible for the building technology of the day; no remains of these libraries have been found and the location is uncertain.",
      "h8 u9 u10 u11 u12 u14", "legend", [DOSSIER, SCROLL], "no remains of the famed libraries- Ratnasagara, Ratnadodhi and Ratnaranjak has been found"),
    C("The 'nine million books' and 'burned for months' stories are not in the old eyewitness and chronicle accounts read for this script (Xuanzang, Yijing, Minhaj, Dharmasvamin); they are later stories.",
      "h8 u13", "disputed", [LIFE_T, ITSING_T, TABAQAT_T, DHARMA_T, SCROLL], "the library\u2019s location remains uncertain"),
]

board = {
    "topic": "Nalanda Mahavihara: the lost library, the last teacher and what is proved",
    "pick_of": "2026-12-29:nalanda-lost-library",
    "category": "history",
    "focus": "mystery",
    "angle": "1235: a Tibetan student carries Nalanda's 90-year-old last teacher to a hiding place while 300 soldiers search. Then the Nalanda of Xuanzang (the gate exam, the dream, 10,000 monks, 100 villages), the books that left on horses and boats, the chronicle of the raid that never names Nalanda, 700 years under the soil, and the library stories: what is proved and what came later.",
    "title": "ప్రపంచమంతా ఇక్కడే చదువుకునేది... తర్వాత ఏమైంది?! | Nalanda University History Telugu",
    "title_b": "నలంద ఆఖరి గురువుని భుజాల మీద మోసుకెళ్ళాడు! | Nalanda Library Mystery Telugu",
    "search_te": "నలంద విశ్వవిద్యాలయం చరిత్ర, లైబ్రరీ ఏమైంది",
    "thumbnail_text": "నలంద లైబ్రరీ|ఏమైంది?",
    "thumbnail_visual": "a young monk in a maroon robe carrying a very old monk on his back through red-brick ruins at dusk, seen from behind; one clear mystery detail: an empty wall niche where books once lay",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [
        {"text": "90 లక్షల|పుస్తకాలు నిజమా?", "visual": "rows of empty brick wall niches in a ruined monastery cell, dust inside"},
        {"text": "10,000 మంది|ఒకే క్యాంపస్?", "visual": "huge red-brick monastery halls with hundreds of monks in saffron robes in the courtyards, seen from high above"},
    ],
    "thumbnail_design": {
        "subject": "a tied bundle of old palm-leaf book pages with wooden covers and a red cord, worn and dusty, lying on dark stone, the whole bundle inside the frame with empty space on every side, ordinary warm lamp light, natural brown colours, plain dark background",
        "subject_style": "photo",
        "scene": "realistic photograph of the excavated red-brick monastery ruins of Nalanda in Bihar, rows of thick brick walls and stairs, green lawn, ordinary morning sun, natural colours, wide angle, calm pale sky on the right",
        "big": [["NALANDA", "white"], ["LIBRARY", "yellow"]],
        "label": "LIBRARY ఏమైంది?",
        "tag": "BIHAR  |  1235",
        "chips": [["10,000", "MONKS"], ["657", "BOOKS"]],
        "photos": [
            {"search": P["pano"], "title_has": "A panoramic view of Nalanda", "caption": "REAL: NALANDA RUINS"},
            {"search": P["niche"], "title_has": "Kuti Wall Niche", "caption": "REAL: A BOOK NICHE"},
        ],
    },
    "description": [
        "ట్వెల్వ్ థర్టీ ఫైవ్‌లో, పాడుబడిన నలందలో తొంభై ఏళ్ళు దాటిన ఆఖరి గురువుని ఒక టిబెట్ విద్యార్థి భుజాల మీద ఎత్తుకుని దాక్కున్నాడు. మూడు వందల మంది సైనికులు వెతికి వెళ్ళిపోయారు. ఆ విద్యార్థి ధర్మస్వామి రాయించిన జీవిత చరిత్రలోనే ఈ కథ ఉంది.",
        "గేటు దగ్గరే పరీక్ష, పదిలో ఏడెనిమిది మంది ఫెయిల్, పది వేల మంది సన్యాసులు, వంద ఊళ్ళ పన్ను, ఆరు వందల యాభై ఏడు పుస్తకాలు మోసిన ఇరవై గుర్రాలు, నదిలో కొట్టుకుపోయిన యాభై పుస్తకాలు. దాడి గురించి రాసిన పాత పుస్తకంలో నలంద పేరే లేదు. తొమ్మిది అంతస్తుల లైబ్రరీ, తొంభై లక్షల పుస్తకాలు: ఏది రుజువు, ఏది తర్వాతి కథ అని విడివిడిగా చెప్పాం.",
        "Nalanda University history in Telugu: in 1235 the Tibetan monk Dharmasvamin carried Nalanda's last head teacher, Rahula Sribhadra, aged over ninety, to a hiding place while some three hundred soldiers searched the half-ruined monastery. The video goes back to Xuanzang's Nalanda (the exam at the gate, Silabhadra's dream, 10,000 monks, 100 villages, 657 books on twenty horses), the chronicle of Bakhtiyar's raid that never names Nalanda (Odantapuri), the 700 years under the soil and the ASI excavations, and the library stories: three named libraries, a nine-storey building and nine million books, told by later sources, not by the eyewitnesses. Main sources: The Life of Hiuen-Tsiang (tr. Beal, 1911); Si-yu-ki (tr. Beal); I-tsing, A Record of the Buddhist Religion (tr. Takakusu, 1896); Biography of Dharmasvamin (tr. Roerich, 1959); Tabakat-i-Nasiri (tr. Raverty, 1881); UNESCO and the Archaeological Survey of India's World Heritage nomination.",
    ],
    "tags": ["Nalanda", "Nalanda University", "Nalanda University history Telugu", "Nalanda library", "Nalanda Telugu", "Xuanzang", "Hiuen Tsang Telugu",
             "Dharmasvamin", "Bakhtiyar Khilji Nalanda", "Odantapuri", "ancient India Telugu", "Indian history Telugu", "Bihar history", "Telugu documentary", "Telugu history facts"],
    "chapters": ["ఆఖరి గురువు", "గేటు దగ్గరే పరీక్ష", "కలలో చెప్పిన విద్యార్థి", "పది వేల మంది ఒకే చోట", "దేశాలు దాటిన పుస్తకాలు",
                 "కోట కాదు, కాలేజీ", "మట్టి కింద ఏడు వందల ఏళ్ళు"],
    "sources": [
        {"title": "The Life of Hiuen-Tsiang by the Shaman Hwui Li, tr. Samuel Beal (1911), archive.org", "url": LIFE},
        {"title": "Si-yu-ki, Buddhist Records of the Western World vol. II, tr. Samuel Beal, archive.org", "url": SIYUKI},
        {"title": "I-tsing, A Record of the Buddhist Religion, tr. J. Takakusu (1896), archive.org", "url": ITSING},
        {"title": "Biography of Dharmasvamin, tr. G. Roerich (K. P. Jayaswal Research Institute, Patna 1959), archive.org", "url": DHARMA},
        {"title": "Minhaj-us-Siraj, Tabakat-i-Nasiri vol. 1, tr. H. G. Raverty (1881), archive.org", "url": TABAQAT},
        {"title": "UNESCO World Heritage Centre, Archaeological Site of Nalanda Mahavihara at Nalanda, Bihar", "url": UNESCO},
        {"title": "Archaeological Survey of India, Nomination dossier of Nalanda Mahavihara (UNESCO)", "url": DOSSIER},
        {"title": "Namit Arora, What the ruins of the original Nalanda University tell us, Scroll.in", "url": SCROLL},
    ],
    "comment": "నలంద లైబ్రరీ ఎక్కడ ఉండేది అనుకుంటున్నారు? తొంభై లక్షల పుస్తకాల కథ మీరు ఎక్కడ విన్నారు? కామెంట్‌లో రాయండి.",
    "queue_order": 1,
    "claims": claims,
}
K = b.keys
board["shorts"] = [
    {"from": K["h0"], "to": K["h10"], "title": "తొంభై ఏళ్ళ గురువుని భుజాల మీద మోసుకెళ్ళాడు! | Nalanda Last Teacher Telugu",
     "comment": "ఆ గురువు బతికాడా? మీ గెస్ ఏంటి?"},
    {"from": K["g0"], "to": K["g6"], "title": "పదిలో ఏడెనిమిది మంది ఫెయిల్! | Nalanda Entrance Exam Telugu",
     "comment": "ఆ గేటు పరీక్షలో మీరు పాస్ అవుతారా?"},
    {"from": K["r0"], "to": K["r6"], "title": "నది మింగిన యాభై పుస్తకాలు! | Xuanzang Nalanda Books Telugu",
     "comment": "అన్ని పుస్తకాలు ఒక్కసారిగా పోతే ఎలా అనిపిస్తుంది?"},
    {"from": K["k5"], "to": K["k11"], "title": "ఆ పుస్తకంలో నలంద పేరే లేదు?! | Bakhtiyar Khilji Nalanda Telugu",
     "comment": "ఆ దాడి నలంద మీదా, ఒదంతపురి మీదా? మీరేమంటారు?"},
]
board["more_shorts"] = [
    {"from": K["d4"], "to": K["d13"], "title": "కలలో చెప్పిన చైనా విద్యార్థి! | Silabhadra Xuanzang Telugu",
     "comment": "ఈ కల కథని మీరు నమ్ముతారా?"},
    {"from": K["t0"], "to": K["t8"], "title": "ఒక స్టూడెంట్‌కి సొంత ఏనుగు! | Nalanda Student Life Telugu",
     "comment": "ఇలాంటి హాస్టల్ ఉంటే మీరు చేరతారా?"},
    {"from": K["l5"], "to": K["l16"], "title": "తొంభై ఏళ్ళ గురువు, మూడు వందల సైనికులు! | Nalanda 1235 Telugu",
     "comment": "ఆ టిబెట్ శిష్యుడి స్థానంలో మీరుంటే ఏం చేసేవాళ్ళు?"},
    {"from": K["u9"], "to": K["u14"], "title": "తొంభై లక్షల పుస్తకాలు నిజమా? | Nalanda Library Truth Telugu",
     "comment": "నలంద లైబ్రరీ గురించి మీరు ఏం విన్నారు?"},
]
# fallback photos (beat search, footage fallback, split sides): never an unseen file, never one already named
SPARE = iter(["File:" + n for n in (
    "Nalanda - 030 Broken Decorations (9250820357).jpg", "Nalanda - 036 Walled off Building (9250767887).jpg",
    "Nalanda - 047 View of Lower Wall (9253448594).jpg", "Monasteries - Nalanda Mahavihara (2).jpg",
    "Monasteries - Nalanda Mahavihara (4).jpg", "Monasteries - Nalanda Mahavihara (6).jpg", "Monasteries - Nalanda Mahavihara (8).jpg",
    "Monastery 4 - Nalanda Mahavihara (1).jpg", "Monastery 4 - Nalanda Mahavihara (2).jpg", "Monastery 5 - Nalanda Mahavihara (2).jpg",
    "Monastery 5 - Nalanda Mahavihara (3).jpg", "Monastery 5 - Nalanda Mahavihara (5).jpg", "Monastery 5 - Nalanda Mahavihara (6).jpg",
    "Monastery 5 - Nalanda Mahavihara (7).jpg", "Monastery 5 - Nalanda Mahavihara (9).jpg", "Monastery 5 - Nalanda Mahavihara (10).jpg",
    "Monastery 5 - Nalanda Mahavihara (11).jpg", "Inside Monasteries - Nalanda Mahavihara (2).jpg",
    "Inside Monasteries - Nalanda Mahavihara (4).jpg", "Inside Monasteries - Nalanda Mahavihara (6).jpg",
    "Inside Monasteries - Nalanda Mahavihara (7).jpg", "Meditation Platforms - Nalanda Mahavihara (2).jpg",
    "Monastery 1A-B - Nalanda Mahavihara (2).jpg", "Monastery 1A-B - Nalanda Mahavihara (3).jpg",
    "Monastery 1 - 1A - 1B - Nalanda Mahavihara.jpg", "Monasteries - Nalanda Mahavihara.jpg", "Monastery 1A-B - Nalanda Mahavihara.jpg",
    "Inside Monasteries - Nalanda Mahavihara (5).jpg")] + [P["pano"]] * 40)
named = {sh["search"] for bt in b.beats for sh in bt.get("shots", []) if sh.get("search") and not sh.get("footage")}
seen = set(named)


def spare(f):
    if f in UNSEEN or f in seen:
        f = next(SPARE)
        while f in seen and f != P["pano"]:
            f = next(SPARE)
    seen.add(f)
    return f


for bt in b.beats:
    for sh in bt.get("shots", []):
        if sh.get("footage"):
            sh["search"] = spare(sh["search"])
    sp = (bt.get("scene") or {}).get("split")
    for side in (sp or {}).values():
        side["search"] = spare(side["search"])
    if bt.get("search") and not bt.get("shots"):   # the picture behind a card: any kept file will do
        bt["search"] = bt["search"] if bt["search"] not in UNSEEN else P["in3"]
    elif bt.get("shots"):
        own = next((sh["search"] for sh in bt["shots"] if sh.get("search")), None)
        bt["search"] = own or (bt["search"] if bt["search"] not in UNSEEN else P["in3"])
b.write(SLUG, board)

# the mid-video ask + WhatsApp line (ytauto.cta), right after the Nalanda daily-life chapter ends on its payoff
import subprocess  # noqa: E402
ROOT = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, "-m", "ytauto.cta", f"boards/queue/{SLUG}.json", "--before", str(K["r0"])], cwd=ROOT, check=True)
