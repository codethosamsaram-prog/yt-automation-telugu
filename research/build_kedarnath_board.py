"""Builds boards/<date>.json: Kedarnath 2013, the boulder that split the flood (owner's subject, 2026-11-30).

Owner's rules (2026-11-30): every video is 10+ minutes; EVERY still `prompt` and EVERY clip `video_prompt` is detailed,
10+ lines. One shot spec feeds both: sp() writes the still (the clip's first frame), vp() writes the motion.
    python research/build_kedarnath_board.py 2026-11-30
"""
import json
import sys
from pathlib import Path

DAY = sys.argv[1] if len(sys.argv) > 1 else "2026-11-30"

# ---------------------------------------------------------------- shared look (kept short: prompts must fit 2,000 chars)
TEMPLE = ("Kedarnath Temple: ancient grey granite North Indian Nagara temple of huge cut stone slabs, ONE tall pyramidal "
          "shikhara with a small gold kalash, pillared front hall with a low sloped stone roof, stone Nandi in front")
TOWN = (f"Kedarnath town, Uttarakhand, 3,583 m. {TEMPLE}. Around it 2-3 storey concrete lodges, tin-roof dharamshalas, "
        "shops with saffron flags; snow peaks of Kedarnath right behind")
TRAIL = ("the stone-paved pilgrim trail from Gaurikund to Kedarnath, Uttarakhand: steep green Himalayan gorge, the "
         "Mandakini river foaming below, waterfalls, iron railings, tea stalls with tin roofs")
LAKE = ("Chorabari glacial lake, 3,900 m, 2 km above Kedarnath: grey-green water about 250 m long, held back by a loose "
        "grey rubble moraine wall, a dirty rock-covered glacier snout behind, snow patches, steep cliffs")
MYTH = ("ancient Garhwal Himalaya in the Mahabharata age: alpine meadows of yellow and purple flowers, deodar forests, "
        "snow peaks, no buildings")
PILGRIMS = ("Indian Hindu pilgrims: men in white dhoti-kurta with woollen shawls and tilak, women in cotton sarees with "
            "sindoor and bindi, elderly couples, sadhus in saffron with rudraksha malas")
ARMY = ("Indian Army soldiers in olive-green uniforms and helmets, ITBP men in dark olive, NDRF rescuers in orange "
        "jackets, all Indian faces")
BHIMA = ("Bhima, the mighty Pandava: huge muscular Indian warrior in his 30s, thick black beard, long hair in a top "
         "knot, bare chest, deep red dhoti, gold armbands, a heavy gold mace")
BULL = "a magnificent white Himalayan bull with a large hump and long curved horns, a faint divine glow on its coat"
NOBODY = "no people visible"

RAIN = "torrential diagonal monsoon rain, black clouds on the peaks, mist in the valley"
DRIZZLE = "overcast, light drizzle, low cloud on the peaks"
CLEAR = "clear crisp mountain air, deep blue sky, a few white clouds"
FOG = "thick fog and drizzle, visibility 100 m"
SNOW = "heavy snowfall, deep snow drifts, white-out"

NIGHT = "night: warm yellow lamp and torch light against deep blue-black, lightning flashes"
DAWN = "cold grey-blue dawn light, low sun hidden behind cloud"
GREY = "flat grey overcast daylight"
SUN = "warm morning sunlight, crisp shadows"
LAMP = "warm golden oil-lamp light only, deep shadows"
GOLD = "golden-hour sunrise light, long shadows, glowing rim light"

G_STORM = "desaturated teal-grey with muddy browns, high contrast, dark documentary look"
G_WARM = "rich saffron, marigold and gold tones, gentle contrast"
G_NIGHT = "deep blue-black with warm practical lights, crushed blacks"
G_MYTH = "painterly epic realism, warm amber against deep blue, mythic haze"
G_GRIEF = "muted cool tones, soft contrast, quiet"

STYLE_IMG = "STYLE: photoreal cinematic film still, documentary reconstruction, 16:9, razor-sharp detail, real textures."
STYLE_VID = "STYLE: photoreal Indian disaster-film documentary, natural physics, 24 fps motion blur."
AVOID = ("pagoda roofs, South Indian gopurams, Western or Central Asian clothes or hats, cars, any text, logo or "
         "watermark, CGI or cartoon look, deformed faces, extra limbs, water flowing uphill")


def sp(k):
    return "\n".join([
        f"SUBJECT: {k['subject']}.",
        f"MOMENT: {k['moment']}.",
        f"PEOPLE: {k['P']}.",
        f"SETTING: {k['S']}.",
        f"WEATHER: {k['W']}.",
        f"LIGHT: {k['L']}.",
        f"CAMERA: {k['camera']}.",
        f"COLOUR GRADE: {k['G']}.",
        f"DETAILS: {k['details']}.",
        STYLE_IMG,
        f"AVOID: {AVOID}{', ' + k['avoid'] if k['avoid'] else ''}.",
    ])


def vp(k, v):
    t0, t1, t2, cam, physics, sound = v
    return "\n".join([
        f"SHOT: {k['subject']} (3.5 s image-to-video; the first frame is the still, keep its composition).",
        f"0.0-1.0 s: {t0}",
        f"1.0-2.5 s: {t1}",
        f"2.5-3.5 s: {t2}",
        f"PEOPLE: {k['P']}.",
        f"SETTING: {k['S']}.",
        f"WEATHER: {k['W']}.",
        f"LIGHT AND GRADE: {k['L']}; {k['G']}.",
        f"CAMERA: {cam}.",
        f"PHYSICS: {physics}.",
        f"SOUND (mood): {sound}.",
        STYLE_VID,
        f"AVOID: {AVOID}, morphing, the temple changing shape{', ' + k['avoid'] if k['avoid'] else ''}.",
    ])


def S(subject, moment, details, camera, P=NOBODY, Sx=TOWN, W=RAIN, L=GREY, G=G_STORM, avoid="", motion="zoom_in",
      label="", inset=None, v=None, hero=False):
    k = dict(subject=subject, moment=moment, details=details, camera=camera, P=P, S=Sx, W=W, L=L, G=G, avoid=avoid)
    s = {"still": {"subject": subject, "moment": moment, "people": P, "setting": Sx, "weather": W, "light": L,
                   "camera": camera, "grade": G, "details": details, "avoid": avoid}, "motion": motion}
    if label:
        s["label"] = label
    if inset:
        s["inset"] = inset
    if v:
        t0, t1, t2, cam, physics, sound = v
        s["clip"] = {"t0": t0, "t1": t1, "t2": t2, "camera": cam, "physics": physics, "sound": sound}
        if hero:
            s["hero"] = True
    return s


REAL = {"search": "Kedarnath Temple", "pick": 2}   # owner: no caption text on real photos
beats = []


def B(te, ro, ch, shots=None, scene=None, reveal=False, visual=""):
    b = {"narration": te, "narration_roman": ro, "chapter": ch, "search": "Kedarnath Temple", "pick": 2,
         "visual_type": "ai_image",
         "visual": visual or (shots[0]["still"]["subject"][:120] if shots else f"{scene['type']} graphic")}
    if reveal:
        b["reveal"] = True
    if shots:
        b["shots"] = shots
    if scene:
        b["scene"] = scene
    beats.append(b)


def MAP(pins, routes=(), focus=None):
    return {"type": "map", "map": {"pins": [{"lonlat": ll, "label": n, "at": a} for n, ll, a in pins],
                                   "routes": [{"from": f, "to": t, "at": a, "color": c, "dashed": d}
                                              for f, t, a, c, d in routes],
                                   "focus": focus}}


KED, GAURI, RAMB, SONP = [79.0669, 30.7339], [79.0268, 30.6534], [79.0547, 30.6953], [78.9987, 30.6317]
CHORA, UKHI, GUPT = [79.0608, 30.7475], [79.1288, 30.5845], [79.0818, 30.5283]
TUNG, RUDRA, MADHYA, KALP = [79.2153, 30.4894], [79.3182, 30.5186], [79.2161, 30.6369], [79.4548, 30.5489]
WIKI = "Wikipedia, '{}' (CC BY-SA 4.0)"

# ================================================================ 0 HOOK
B("జూన్ పదిహేడు, రెండు వేల పదమూడు... ఒక కొండంత వరద కేదార్‌నాథ్ ఆలయం వైపు దూసుకొచ్చింది.",
  "June padihedu, rendu vela padamoodu... oka kondantha varada Kedarnath aalayam vaipu doosukochchindi.", 0, [
    S("a gigantic wall of muddy floodwater racing down a Himalayan valley toward the lone Kedarnath Temple",
      "the flood front is 300 m behind the temple, the town below it not yet hit",
      "car-sized grey boulders and uprooted deodar trees tumbling inside thick brown water, spray exploding upward, "
      "tin roofs of lodges in the foreground", "drone at 150 m, 24 mm lens, looking down the valley over the temple",
      L=DAWN, label="KEDARNATH 2013", hero=True, avoid="a clean blue tsunami wave", v=(
        "the brown wall pours over the top of the valley 2 km above the town, foaming at its edge.",
        "it rolls fast down the valley floor toward the camera, swallowing the trail and the first tin-roof shops.",
        "the wall is now just behind the temple; the shikhara stands calm and grey in the foreground.",
        "slow push forward and slight tilt down toward the temple, steady drone",
        "the water is thick mud: it tumbles and rolls, boulders bounce inside it, everything moves downhill",
        "a deep continuous roar like thunder, grinding rocks")),
])
B("ఇళ్లు, హోటళ్లు, దుకాణాలు, మనుషులు... చూస్తుండగానే ఊరు మొత్తం ఆ వరదలో కొట్టుకుపోయింది.",
  "Illu, hotellu, dukaanaalu, manushulu... choosthundagaane ooru mottham aa varadalo kottukupoyindi.", 0, [
    S("a three-storey concrete lodge collapsing into a brown flood in Kedarnath town",
      "the lodge tilts and breaks apart as the flood undercuts it",
      "snapped iron rods, falling concrete slabs, a blue plastic water tank and tin sheets swept away",
      "static wide shot from a slope across the lane, 35 mm lens", L=DAWN, motion="pan_left", v=(
        "brown water surges around the base of the lodge, tearing away its ground floor.",
        "the whole building leans, cracks open and slides into the flood in large pieces.",
        "the current carries the broken slabs and a tin roof away down the valley.",
        "static camera, slight shake from the force",
        "the building falls with real weight and breaks into chunks; water only flows downhill",
        "cracking concrete, a crash, roaring water")),
])
B("కానీ శతాబ్దాల నాటి ఆ రాతి ఆలయం మాత్రం... చెక్కుచెదరలేదు.",
  "Kaani shathaabdaala naati aa raathi aalayam maatram... chekkuchedaraledu.", 0, [
    S("the morning after: Kedarnath Temple standing intact in a flattened town of boulders and mud",
      "mist lifting to reveal the temple whole, not one stone fallen, a saffron flag on top still moving",
      "a sea of grey boulders, dried mud, snapped iron rods and crushed tin roofs all around the temple",
      "crane shot rising from 3 m to 40 m, 35 mm lens", W=DRIZZLE, G=G_GRIEF, hero=True,
      inset=REAL, avoid="dead bodies, gore", v=(
        "mist drifts slowly across the flat field of boulders where the town used to be.",
        "the mist thins and reveals the grey temple standing whole in the centre, the saffron flag moving.",
        "thin muddy streams still trickle between the boulders around the temple base.",
        "slow crane up and pull back, very smooth",
        "nothing collapses; only mist, trickling water and the flag move",
        "silence, wind, dripping water, a distant crow")),
])
B("ఆ ఆలయాన్ని కాపాడింది కేవలం ఒక్క బండరాయి. ఆ రాయిని... శివుడే పంపాడా? ఈ వీడియో చివర్లో మీరే చెప్పండి.",
  "Aa aalayaanni kaapaadindi kevalam okka bandaraayi. Aa raayini... Shivude pampaadaa? Ee video chivarlo meere cheppandi.", 0, [
    S("one enormous rounded grey boulder resting in mud a few metres directly behind Kedarnath Temple",
      "the quiet morning after the flood, the boulder and the shikhara lined up one behind the other",
      "the boulder's wet granite surface with scratches from the flood, mud and pebbles piled against its uphill side",
      "low angle from behind the boulder looking toward the temple, 28 mm lens", W=DRIZZLE, motion="pan_right",
      label="ONE ROCK"),
])
B("నమ్మలేకపోతున్నారా? వికీపీడియా కూడా ఇదే చెబుతోంది... ఒక పెద్ద రాయి ఆలయానికి అడ్డుగోడలా నిలిచింది.",
  "Nammalekapothunnaaraa? Wikipedia kooda ide chebuthondi... oka pedda raayi aalayaaniki addugodalaa nilichindi.", 0,
  scene={"type": "document", "fact": {
      "title": "Kedarnath Temple", "source": WIKI.format("Kedarnath Temple"), "headline": "A ROCK SAVED THE TEMPLE",
      "paragraphs": [
          "Kēdāranātha was the worst affected area during the 2013 flash floods in North India.",
          "The temple complex, surrounding areas, and Kēdāranātha town suffered extensive damage, but the temple "
          "structure did not suffer any major damage.",
          "A large rock among the debris acted as a barrier, protecting the temple from the flood."],
      "highlight": ["A large rock among the debris acted as a barrier, protecting the temple from the flood."]}},
  visual="document: Wikipedia line about the rock that protected Kedarnath Temple")
B("కానీ ఆ రాయి అక్కడికి ఎలా వచ్చింది? దాని వెనుక ఒక దాగి ఉన్న సరస్సు, ఒక భయంకరమైన హిమపాతం ఉన్నాయి.",
  "Kaani aa raayi akkadiki ela vachchindi? Daani venuka oka daagi unna sarassu, oka bhayankaramaina himapaatham unnaayi.", 0, [
    S("a dark glacial lake hidden high above Kedarnath under a rock-covered glacier, storm clouds",
      "the calm before the disaster, the lake brim-full and silent", "dark water reflecting black clouds, a "
      "rubble wall at its near end, a thin waterfall pouring in from the snow", "wide shot from the moraine ridge, "
      "24 mm lens", Sx=LAKE, W=DRIZZLE, L=DAWN, motion="zoom_in"),
])

# ================================================================ 1 THE TEMPLE
B("కథలోకి వెళ్లే ముందు, ఈ ఆలయం గురించి కొంచెం తెలుసుకుందాం. అసలు ఇది ఎందుకు అంత పవిత్రమైనది?",
  "Kathaloki velle mundu, ee aalayam gurinchi konchem telusukundaam. Asalu idi enduku antha pavithramainadi?", 1, [
    S("Kedarnath Temple on a clear morning before 2013, pilgrims at its door, snow peaks behind",
      "a peaceful ordinary day, a priest ringing the big brass bell", "marigold garlands on the door, brass bells, "
      "incense smoke, the stone Nandi wet with water offerings", "eye-level wide shot from the plaza, 35 mm lens",
      P=PILGRIMS, W=CLEAR, L=SUN, G=G_WARM, v=(
        "pilgrims walk in a slow stream toward the temple door; a woman in a red saree rings the brass bell.",
        "a family stops and bows toward the shikhara with folded hands; incense smoke drifts sideways.",
        "a sadhu in saffron raises a conch to his lips; flags flutter on the shikhara.",
        "gimbal tracking shot moving left along the crowd at walking speed",
        "people walk at a normal pace, cloth and flags move in a light breeze",
        "temple bells, a conch, murmured 'Har Har Mahadev'")),
])
B("కేదార్‌నాథ్ ఉత్తరాఖండ్‌లో, సముద్ర మట్టానికి మూడు వేల ఐదు వందల ఎనభై మూడు మీటర్ల ఎత్తులో ఉంది.",
  "Kedarnath Uttarakhand lo, samudra mattaaniki moodu vela aidu vandala enabhai moodu meterla etthulo undi.", 1,
  scene=MAP([("Kedarnath  3,583 m", KED, 1.0), ("Gaurikund", GAURI, 3.0)], focus=[[78.8, 30.45], [79.3, 30.85]]),
  visual="map: Kedarnath in Uttarakhand, 3,583 m")
B("శివుడి పన్నెండు జ్యోతిర్లింగాల్లో... ఇదే అన్నిటికంటే ఎత్తులో ఉన్న పవిత్ర ఆలయం.",
  "Shivudi pannendu jyothirlingaallo... ide annitikante etthulo unna pavithra aalayam.", 1, [
    S("Kedarnath Temple seen tiny from high above, dwarfed by giant snow peaks",
      "showing how high and remote the temple is", "glaciers, snowfields, the thin silver Mandakini river, a "
      "few clouds below the camera", "aerial from 800 m, 24 mm lens", W=CLEAR, L=SUN, G=G_WARM, label="3,583 M",
      motion="zoom_out", v=(
        "the camera starts close above the shikhara.",
        "it rises fast and pulls back; the town shrinks and the snow peaks fill the frame.",
        "clouds pass below the camera; the temple is a tiny grey dot in a vast white world.",
        "fast smooth drone rise and pull back",
        "clouds drift slowly; nothing else moves",
        "high wind, a single temple bell far below")),
])
B("ఈ ఆలయం వెనుక ఒక అద్భుతమైన కథ ఉంది... వేల ఏళ్ల క్రితం, మహాభారతం నాటి కథ.",
  "Ee aalayam venuka oka adbhuthamaina katha undi... vela ella kritham, Mahaabhaaratham naati katha.", 1, [
    S("five Pandava brothers walking in a line across a high Himalayan meadow toward snow peaks",
      "the brothers, tired after the great war, searching the mountains for Shiva",
      "princely but worn clothes: dhotis and angavastrams in ochre, maroon and white, bows and a mace, Bhima the "
      "biggest", "wide shot from a low ridge, 35 mm lens, figures small against the mountains",
      P="five Indian royal brothers aged 25-40, long hair, beards, one huge muscular one (Bhima)", Sx=MYTH, W=CLEAR,
      L=GOLD, G=G_MYTH, motion="pan_right", avoid="Greek or Roman armour, crowns of European style"),
])
B("కురుక్షేత్ర యుద్ధం తర్వాత, పాండవులు శివుడి దర్శనం కోసం... హిమాలయాలకు వచ్చారు.",
  "Kurukshethra yuddham tharvaatha, Paandavulu Shivudi darshanam kosam... Himaalayaalaku vachchaaru.", 1, [
    S("the Pandavas kneeling in prayer at a mountain stream, a snow peak glowing behind them",
      "folded hands, eyes closed, searching for Shiva's blessing", "rudraksha beads, a small stone altar with "
      "flowers, mist rising off the stream", "medium shot from the side, 50 mm lens",
      P="five Indian royal brothers aged 25-40 in ochre and maroon dhotis, long hair", Sx=MYTH, W=CLEAR, L=GOLD,
      G=G_MYTH, v=(
        "the brothers kneel by the stream with folded hands, eyes closed.",
        "mist rises from the water and drifts across them; the eldest bows his head to the ground.",
        "the snow peak behind them catches the first gold sunlight.",
        "slow dolly in from the side",
        "only mist, water and light move; slow natural breathing",
        "stream, wind, a faint 'Om' chant")),
])
B("కానీ శివుడు వాళ్లకు కనిపించకూడదని... ఒక ఎద్దు రూపం ధరించాడు.",
  "Kaani Shivudu vaallaku kanipinchakoodadani... oka eddu roopam dharinchaadu.", 1, [
    S(f"{BULL} standing alone in a misty Himalayan meadow", "the divine bull looks back over its shoulder, "
      "mysterious", "dew on the grass, purple wildflowers, mist curling around its legs", "low angle, 85 mm lens, "
      "shallow depth of field", Sx=MYTH, W="early morning mist", L=GOLD, G=G_MYTH, v=(
        "the white bull stands still in the mist, breath steaming.",
        "it slowly turns its head and looks toward the camera; the glow on its coat brightens slightly.",
        "it turns away and walks calmly into the thicker mist.",
        "slow push in at low angle",
        "the bull moves with real weight, grass bends under its hooves",
        "soft wind, a distant bell, a deep low hum")),
])
B("గుప్తకాశీ దగ్గర గడ్డి మేస్తున్న ఆ ఎద్దును చూసి... భీముడు వెంటనే గుర్తుపట్టాడు.",
  "Gupthakaashi daggara gaddi mesthunna aa eddunu choosi... Bheemudu ventane gurthupattaadu.", 1, [
    S(f"{BHIMA} crouching behind a rock, staring at a white bull grazing in a meadow", "the moment of recognition, "
      "his eyes widen", "his hand gripping the rock, the bull blurred in the background", "over-the-shoulder close "
      "shot, 85 mm lens", P=BHIMA, Sx=MYTH, W=CLEAR, L=GOLD, G=G_MYTH, v=(
        "Bhima peers over the rock; the bull grazes calmly in the background.",
        "his eyes narrow, then widen with recognition; he whispers 'Mahadev'.",
        "he grips his mace and rises slowly from behind the rock.",
        "slow push in on his face, focus shifting from the bull to him",
        "natural face movement, no morphing, hair moves in the wind",
        "wind, grass, a heartbeat-like drum")),
])
B("భీముడు ఆ ఎద్దు తోకను, వెనక కాళ్లను గట్టిగా పట్టుకున్నాడు.",
  "Bheemudu aa eddu thokanu, venaka kaallanu gattigaa pattukunnaadu.", 1, [
    S(f"{BHIMA} seizing a glowing white bull by its tail and hind legs in a meadow", "the struggle at its peak, the "
      "bull lunging forward, Bhima's muscles straining", "dust and grass flying, the bull's hooves digging in",
      "dynamic low angle, 35 mm lens", P=BHIMA, Sx=MYTH, W=CLEAR, L=GOLD, G=G_MYTH, motion="zoom_in",
      label="BHIMA", v=(
        "Bhima lunges and grabs the bull's tail and hind legs.",
        "the bull surges forward dragging him; he digs his heels in, muscles straining.",
        "the bull begins to sink into the glowing ground in front, light pouring out of the earth.",
        "low handheld following the struggle",
        "both bodies have real weight; dust kicks up; the ground glows where the bull sinks",
        "a bellow, a war cry, a deep rumble")),
])
B("అప్పుడు ఆ ఎద్దు భూమిలోకి మాయమై... ఐదు చోట్ల ఐదు భాగాలుగా బయటపడింది.",
  "Appudu aa eddu bhoomiloki maayamai... aidu chotla aidu bhaagaalugaa bayatapadindi.", 1, [
    S("five beams of golden light rising from five distant Himalayan mountain tops at dusk",
      "the divine bull reappearing in five places", "deep blue dusk, the beams soft and misty, ridges layered into "
      "the distance", "very wide aerial, 24 mm lens", Sx=MYTH, W=CLEAR, L="blue dusk with five gold light beams",
      G=G_MYTH, motion="zoom_out"),
])
B("మూపురం కేదార్‌నాథ్‌లో, చేతులు తుంగనాథ్‌లో, ముఖం రుద్రనాథ్‌లో కనిపించాయి.",
  "Moopuram Kedarnath lo, chethulu Thunganaath lo, mukham Rudranaath lo kanipinchaayi.", 1,
  scene=MAP([("Kedarnath", KED, 0.4), ("Tungnath", TUNG, 1.4), ("Rudranath", RUDRA, 2.4),
             ("Madhyamaheshwar", MADHYA, 3.2), ("Kalpeshwar", KALP, 3.8)],
            focus=[[78.95, 30.4], [79.55, 30.8]]),
  visual="map: the five Panch Kedar temples")
B("అందుకే ఇక్కడి శివలింగం... ఎద్దు మూపురంలా, త్రికోణ ఆకారంలో ఉంటుంది.",
  "Anduke ikkadi Shivalingam... eddu moopuramlaa, thrikona aakaaramlo untundi.", 1, [
    S("the rough natural three-sided rock lingam inside the dark Kedarnath sanctum, covered in flowers",
      "a priest's hand pouring water over the rock", "marigolds, bilva leaves, a brass oil lamp, ghee shine on "
      "the rock, dark stone walls", "close shot at lingam height, 50 mm lens",
      P="a priest's hand with a rudraksha bracelet, rest out of frame", Sx="the inner sanctum of Kedarnath Temple",
      W="indoors, still air", L=LAMP, G=G_WARM, avoid="a smooth carved or marble lingam", v=(
        "a brass lota tilts and a thin stream of water pours over the rough rock.",
        "the water runs down the rock's ridges; the lamp flame flickers.",
        "a hand places a bilva leaf on top.",
        "very slow push in",
        "water flows down over the rock naturally; the flame flickers gently",
        "trickling water, a small bell, soft 'Om Namah Shivaya'")),
])
B("ఆలయం లోపలి మొదటి మండపంలో... ఐదుగురు పాండవుల రాతి విగ్రహాలు కూడా ఉన్నాయి.",
  "Aalayam lopali modati mandapamlo... aiduguru Paandavula raathi vigrahaalu kooda unnaayi.", 1, [
    S("old carved stone statues of the five Pandava brothers in the dim front hall of Kedarnath Temple",
      "pilgrims bowing before them", "worn dark stone, vermilion marks, marigold garlands, brass lamps, a "
      "Nandi statue nearby", "slow slider past the statues, 50 mm lens", P=PILGRIMS,
      Sx="the first mandapa hall inside Kedarnath Temple, carved stone pillars", W="indoors", L=LAMP, G=G_WARM,
      motion="pan_right"),
])
B("కేదార్‌నాథ్ అంటే అర్థం... 'పొలానికి అధిపతి'. సంస్కృతంలో కేదార అంటే పొలం, నాథ అంటే ప్రభువు.",
  "Kedarnath ante artham... 'polaaniki adhipathi'. Samskruthamlo Kedaara ante polam, Naatha ante prabhuvu.", 1, [
    S("a Himalayan alpine meadow below Kedarnath glowing green with wildflowers, the temple tiny in the distance",
      "the 'field' that gave the lord his name", "yellow and purple flowers, grazing sheep, a stream, prayer "
      "flags", "wide shot, 35 mm lens", Sx="the meadows around Kedarnath, Uttarakhand", W=CLEAR, L=SUN, G=G_WARM,
      motion="pan_right"),
])
B("స్కంద పురాణంలో కూడా కేదార ప్రస్తావన ఉంది... శివుడు తన జటాజూటం నుంచి గంగను వదిలిన చోటు ఇదే.",
  "Skanda Puraanamlo kooda Kedaara prasthaavana undi... Shivudu thana jataajootam nunchi Gangani vadilina chotu ide.", 1, [
    S("Lord Shiva as a mythic figure on a Himalayan peak releasing a glowing river from his matted hair",
      "the holy water pouring down the mountain", "blue-grey skin, crescent moon in his hair, rudraksha, a "
      "tiger skin, a trident; the river turning into a waterfall down the cliffs", "epic wide low angle, 24 mm lens",
      P="Lord Shiva in classic Indian iconography, serene face, no real person's likeness", Sx=MYTH, W=CLEAR,
      L=GOLD, G=G_MYTH, avoid="Western fantasy look", v=(
        "Shiva stands on the peak with eyes half closed; wind lifts his matted hair.",
        "a glowing stream of water pours out of his hair and falls down the cliff.",
        "the water becomes a river winding down the valley below.",
        "slow crane down from his face to the river",
        "the water falls under gravity and flows downhill",
        "rushing water, a deep 'Om', damru beat")),
])
B("పన్నెండో శతాబ్దం నాటికే... ఇది ఒక పెద్ద పుణ్యక్షేత్రంగా పేరు పొందింది.",
  "Pannendo shathaabdam naatike... idi oka pedda punyakshethrangaa peru pondindi.", 1, [
    S("medieval Indian pilgrims in the 12th century walking a rough mountain path toward a stone temple",
      "a long devoted line of pilgrims", "simple cotton dhotis, wooden staffs, cloth bundles, bare feet, a sadhu "
      "with a conch", "wide shot from above, 35 mm lens", P="medieval Indian pilgrims of all ages",
      Sx=f"Kedarnath valley in the 12th century, {TEMPLE}", W=CLEAR, L=GOLD, G=G_MYTH, motion="pan_left"),
])
B("తమిళ శైవ కవులు అప్పర్, సుందరర్, జ్ఞానసంబంధర్... తమ తేవారం పాటల్లో ఈ ఆలయాన్ని కీర్తించారు.",
  "Thamila Shaiva kavulu Appar, Sundarar, Gnaanasambandar... thama Thevaaram paatallo ee aalayaanni keerthinchaaru.", 1, [
    S("ancient Tamil Shaiva poet-saints singing devotional hymns with cymbals in a stone temple hall",
      "devotion in song", "palm-leaf manuscripts, brass cymbals, vibhuti on foreheads, white veshtis and shawls",
      "medium shot, 50 mm lens", P="Tamil saints aged 30-60, bare-chested with sacred thread, vibhuti stripes",
      Sx="a South Indian temple mandapa with stone pillars, 7th-8th century", W="indoors", L=LAMP, G=G_MYTH,
      motion="zoom_in", avoid="North Indian clothes"),
])
B("ఇక్కడ ప్రధాన పూజారిని రావల్ అంటారు. ఆయన కర్ణాటక నుంచి వచ్చే వీరశైవ సమాజానికి చెందినవారు.",
  "Ikkada pradhaana poojaarini Raaval antaaru. Aayana Karnaataka nunchi vachche Veerashaiva samaajaaniki chendinavaaru.", 1, [
    S("a dignified elderly head priest in saffron robes with a rudraksha mala standing at the temple door",
      "the Raval overseeing the morning rituals", "a silver staff, vibhuti stripes, a turban, marigold garlands on "
      "the door", "medium low angle, 50 mm lens", P="an Indian head priest about 65, white beard, saffron robes, "
      "no real person's likeness", W=CLEAR, L=SUN, G=G_WARM, motion="zoom_in"),
])
B("ఆలయాన్ని కాపాడే క్షేత్రపాలకుడు... భైరవనాథుడు. ఆయన ఆలయం పక్కనే కొండ మీద ఉంటుంది.",
  "Aalayaanni kaapaade kshethrapaalakudu... Bhairavanaathudu. Aayana aalayam pakkane konda meeda untundi.", 1, [
    S("a small stone shrine of Bhairavnath on a ridge above Kedarnath, saffron flags snapping in the wind",
      "the guardian watching over the valley", "red cloth, bells, a trident stuck in the ground, the Kedarnath "
      "temple far below", "wide shot from behind the shrine, 24 mm lens",
      Sx="the Bhairavnath shrine on a ridge above Kedarnath", W=CLEAR, L=GOLD, G=G_WARM, motion="zoom_out"),
])
B("ఇంకో విచిత్రం... ఇక్కడి త్రికోణ శివలింగం మీద, ఒక మనిషి తల చెక్కి ఉంటుంది.",
  "Inko vichithram... ikkadi thrikona Shivalingam meeda, oka manishi thala chekki untundi.", 1, [
    S("a mysterious close-up of an ancient rough triangular rock lingam with a faint carved human head on it",
      "lamp light revealing the carving", "worn stone, ghee shine, marigolds, a brass lamp, deep shadows",
      "macro close-up, 85 mm lens", Sx="the inner sanctum of Kedarnath Temple", W="indoors", L=LAMP, G=G_WARM,
      motion="zoom_in", avoid="a smooth carved or marble lingam"),
])
B("తర్వాత ఎనిమిదో శతాబ్దంలో, ఆది శంకరాచార్యులు ఈ ఆలయాన్ని పునరుద్ధరించారని నమ్ముతారు.",
  "Tharvaatha enimido shathaabdamlo, Aadi Shankaraachaaryulu ee aalayaanni punaruddharinchaarani nammuthaaru.", 1, [
    S("a young Indian ascetic in saffron robes with a staff walking through snow toward a stone temple",
      "an 8th-century sage arriving at Kedarnath, disciples following", "shaven head, rudraksha mala, wooden "
      "staff, a kamandalu water pot; disciples in saffron carrying bundles", "wide shot from behind, 35 mm lens",
      P="a young ascetic about 30 and four disciples, all in saffron", Sx=f"Kedarnath valley, 8th century, {TEMPLE}",
      W="light snowfall", L=DAWN, G=G_MYTH, avoid="portrait of a real person's face", v=(
        "the sage walks forward through knee-deep snow, staff in hand.",
        "the disciples follow in a line; snow falls softly.",
        "the stone temple appears through the falling snow ahead.",
        "slow tracking shot following from behind",
        "feet sink into snow, robes move in the wind",
        "wind, crunching snow, a soft chant")),
])
B("ఆది శంకరుల సమాధి కూడా... ఆలయం వెనుక కొండ మీదే ఉందని నమ్ముతారు.",
  "Aadi Shankarula samaadhi kooda... aalayam venuka konda meede undani nammuthaaru.", 1, [
    S("a simple open-air memorial shrine of Adi Shankara on a ridge overlooking Kedarnath Temple at dawn",
      "a quiet place of reverence", "a stone platform, a saffron flag, flowers, the temple and snow peaks behind",
      "wide shot, 35 mm lens", Sx=f"a ridge above {TEMPLE}", W=CLEAR, L=GOLD, G=G_WARM, motion="pan_right"),
])
B("శీతాకాలంలో ఇక్కడ మంచు కప్పేస్తుంది. అందుకే ఆరు నెలలు ఆలయం మూసే ఉంటుంది.",
  "Sheethaakaalamlo ikkada manchu kappesthundi. Anduke aaru nelalu aalayam moose untundi.", 1, [
    S("Kedarnath Temple buried in deep winter snow, doors closed, nobody around",
      "a blizzard sweeping over the shikhara", "snow piled two metres high on the hall roof, the Nandi only a white "
      "mound, icicles on the stone", "static wide shot, 35 mm lens", W=SNOW, L="cold blue winter light",
      G="cold blue-white, low saturation", motion="zoom_in", v=(
        "snow falls thick and sideways across the temple.",
        "a gust lifts a cloud of powder off the roof and blows it across the frame.",
        "the shikhara half disappears in the white-out, then reappears.",
        "static tripod shot, very slow push in",
        "snow blows with the wind, piles do not move",
        "howling wind")),
])
B("ఆ ఆరు నెలలు శివుడి విగ్రహాన్ని... కిందకు ఉఖీమఠ్‌కు తీసుకెళ్లి పూజిస్తారు.",
  "Aa aaru nelalu Shivudi vigrahaanni... kindaku Ukhimath ku theesukelli poojisthaaru.", 1, [
    S("a procession of priests and devotees carrying a decorated silver palanquin down a snowy mountain path",
      "the deity leaving Kedarnath for winter", "the palanquin draped in red and gold cloth and marigolds, drums, "
      "a conch, saffron flags", "wide shot from below the path, 35 mm lens", P=PILGRIMS + "; priests in white",
      Sx=TRAIL, W="light snow", L=DAWN, G=G_WARM, motion="pan_left", v=(
        "the palanquin comes down the snowy path on the shoulders of six men.",
        "drummers beat dhols; devotees throw marigold petals.",
        "the procession winds on down the mountain into the mist.",
        "slow pan left following the procession",
        "the bearers walk carefully in step, the palanquin sways gently",
        "dhol drums, a conch, chanting")),
])
B("ఏప్రిల్‌లో తలుపులు మళ్లీ తెరవగానే... వేల మంది భక్తులు ఇక్కడికి తరలివస్తారు.",
  "April lo thalupulu malli theravagaane... vela mandi bhakthulu ikkadiki tharalivasthaaru.", 1, scene={
    "type": "checklist", "checklist": {"title": "కేదార్‌నాథ్ ఆలయం", "items": [
        {"text": "ఏప్రిల్: తలుపులు తెరుస్తారు", "ok": True, "at": 0.8},
        {"text": "నవంబర్: మూసేస్తారు", "ok": False, "at": 2.2},
        {"text": "శీతాకాలం: ఉఖీమఠ్‌లో పూజ", "ok": True, "at": 3.6}]}},
  visual="checklist: temple open April to November, winter worship at Ukhimath")

# ================================================================ 2 YATRA + RAIN
B("రెండు వేల పదమూడు జూన్‌లో కూడా... వేల మంది యాత్రికులు కేదార్‌నాథ్ వెళ్లారు.",
  "Rendu vela padamoodu June lo kooda... vela mandi yaathrikulu Kedarnath vellaaru.", 2, [
    S("a long line of pilgrims with umbrellas and bags climbing the mountain trail", "June 2013, the busy "
      "pilgrim season", "bright plastic raincoats, cloth bags, steel water bottles, walking sticks", "high wide shot "
      "looking down the switchbacks, 35 mm lens", P=PILGRIMS, Sx=TRAIL, W=CLEAR, L=SUN, G=G_WARM, label="JUNE 2013",
      motion="pan_right"),
])
B("ఆలయానికి రోడ్డు లేదు. గౌరీకుండ్ నుంచి పదిహేడు కిలోమీటర్లు కొండ ఎక్కాలి.",
  "Aalayaaniki road ledu. Gaurikund nunchi padihedu kilometerlu konda ekkaali.", 2,
  scene=MAP([("Sonprayag", SONP, 0.3), ("Gaurikund", GAURI, 1.0), ("Rambara", RAMB, 2.2), ("Kedarnath", KED, 3.2)],
            [(GAURI, RAMB, 1.6, "#F59E0B", True), (RAMB, KED, 2.6, "#F59E0B", True)],
            focus=[[78.97, 30.62], [79.09, 30.75]]),
  visual="map: the 17 km trek from Gaurikund via Rambara to Kedarnath")
B("కొంతమంది నడిచి, కొంతమంది గుర్రాల మీద, ఇంకొంతమంది డోలీల్లో కూర్చుని పైకి వెళ్తారు.",
  "Konthamandi nadichi, konthamandi gurraala meeda, inkonthamandi doleello koorchuni paiki velthaaru.", 2, [
    S("pilgrims riding ponies and carried in palanquins up a steep stone trail", "an elderly woman carried in a "
      "doli by four porters, a pony with a child behind", "pony bells, coloured saddle cloth, porters in woollen "
      "caps, a stone parapet and a drop to the river", "medium-wide shot, 35 mm lens",
      P=PILGRIMS + "; local Garhwali porters in woollen caps and old jackets", Sx=TRAIL, W=CLEAR, L=SUN, G=G_WARM, v=(
        "a pony clip-clops up the steps with a man in a dhoti on its back.",
        "behind it four porters carry an old woman in a cane doli, breathing hard.",
        "a boy walks past them waving; the river roars below.",
        "slow gimbal shot walking backwards up the trail",
        "ponies and porters move with real effort and weight",
        "pony bells, hooves on stone, the river")),
])
B("దారి మధ్యలో రాంబాడా అనే చిన్న ఊరు ఉంది... టీ కొట్లు, హోటళ్లతో కళకళలాడుతూ.",
  "Daari madhyalo Rambada ane chinna ooru undi... tea kotlu, hotellatho kalakalalaaduthoo.", 2, [
    S("a small busy trek-halt village of tin-roof tea stalls and lodges on a river bank in a Himalayan gorge",
      "pilgrims resting with glasses of chai", "steam from a chai kettle, plastic stools, ponies tied, a fast "
      "river behind", "wide shot from across the river, 35 mm lens", P=PILGRIMS + "; a tea seller in a woollen cap",
      Sx="Rambara, a halt on the Kedarnath trek, Mandakini gorge, Uttarakhand", W=CLEAR, L=SUN, G=G_WARM,
      motion="pan_left"),
])
B("ఎంత కష్టమైనా, 'హర హర మహాదేవ్' అంటూ భక్తులు పైకి ఎక్కుతూనే ఉంటారు.",
  "Entha kashtamainaa, 'Hara Hara Mahaadev' antoo bhakthulu paiki ekkuthoone untaaru.", 2, [
    S("an elderly Telugu couple helping each other up steep stone steps, both smiling", "they pause and raise "
      "their hands shouting 'Har Har Mahadev'", "the man in a white dhoti and shawl with vibhuti on the forehead, "
      "the woman in a green cotton saree with sindoor and a woollen cap", "medium shot, 50 mm lens",
      P="an Indian couple in their late 60s from Andhra Pradesh", Sx=TRAIL, W=CLEAR, L=SUN, G=G_WARM, v=(
        "the old man takes his wife's hand and pulls her up a high step.",
        "both stop, breathing hard, and laugh together.",
        "they raise their arms and shout 'Har Har Mahadev'; pilgrims behind them echo it.",
        "slow push in, eye level",
        "natural tired movements of old people, clothes move in the wind",
        "panting, laughter, a chorus of 'Har Har Mahadev'")),
])
B("గంటల తరబడి నడిచి పైకి చేరగానే... మంచు కొండల మధ్య ఆ రాతి ఆలయం కనిపిస్తుంది.",
  "Gantala tharabadi nadichi paiki cheragaane... manchu kondala madhya aa raathi aalayam kanipisthundi.", 2, [
    S("first view of Kedarnath Temple from the end of the trail, snow peaks blazing behind",
      "pilgrims stop and fold hands at the sight", "the town spread below the temple, saffron flags, the "
      "Mandakini braided across the valley floor", "wide shot over the shoulders of pilgrims, 24 mm lens",
      P=PILGRIMS, W=CLEAR, L=SUN, G=G_WARM, v=(
        "pilgrims come over the last rise and stop.",
        "one by one they fold their hands; a woman touches the ground and her forehead.",
        "the camera rises over their heads to reveal the temple and the snow peaks.",
        "crane up over the crowd",
        "people move slowly and naturally",
        "a gasp, wind, distant temple bells")),
])
B("ఆలయం చుట్టూ హోటళ్లు, ధర్మశాలలు, దుకాణాలు... ఒక చిన్న పట్టణమే వెలిసింది.",
  "Aalayam chuttu hotellu, dharmashaalalu, dukaanaalu... oka chinna pattaname velisindi.", 2, [
    S("the busy little town of lodges, dharamshalas and shops packed around Kedarnath Temple, 2013",
      "a normal busy afternoon", "shops selling rudraksha, brass bells, prasad boxes, woollens; lodges with "
      "balconies; electric wires", "elevated wide shot, 35 mm lens", P=PILGRIMS, W=CLEAR, L=SUN, G=G_WARM,
      motion="pan_right", avoid="readable signboards"),
])
B("కానీ ఆ సంవత్సరం... హిమాలయాల్లో వాతావరణం మాత్రం అస్సలు మామూలుగా లేదు.",
  "Kaani aa samvathsaram... Himaalayaallo vaathaavaranam maathram assalu maamoolugaa ledu.", 2, [
    S("dark storm clouds pouring over the snow peaks toward the temple town", "the sky turning black in minutes",
      "clouds spilling like a waterfall over the ridge, the first gusts lifting flags", "time-lapse style wide shot, "
      "24 mm lens", W="storm clouds building, wind rising", L="sunlight being swallowed by cloud shadow", v=(
        "black clouds roll over the snow peaks like a slow wave.",
        "their shadow slides down the slopes and swallows the town.",
        "the saffron flags snap in a sudden gust; the first heavy drops fall.",
        "static wide shot, time-lapse speed for the clouds",
        "clouds move fast, everything on the ground moves at normal speed",
        "rising wind, distant thunder")),
])
B("జూన్ పదహారు ఉదయం నుంచే... హిమాలయాల మీద ఆగకుండా కుండపోత వర్షం మొదలైంది.",
  "June padahaaru udayam nunche... Himaalayaala meeda aagakunda kundapotha varsham modalaindi.", 2, [
    S("torrential rain hammering the Kedarnath valley, lightning over the peaks", "a solid grey curtain of rain "
      "sweeping across the valley", "white water starting to pour down every gully, lights of lodges blurred",
      "wide shot from a high slope, 24 mm lens", L=NIGHT, G=G_NIGHT, label="JUNE 16", v=(
        "a lightning bolt splits the black sky and lights the whole valley.",
        "the rain becomes a grey curtain sweeping left to right, hiding the lodges one by one.",
        "streams of white water start pouring down every gully.",
        "static wide shot, very slow push in",
        "rain falls hard and diagonal; gullies flow downhill",
        "thunder, roaring rain on tin roofs")),
])
B("కొండల మీద నుంచి వందల చిన్న జలపాతాలు... ఒక్కసారిగా పుట్టుకొచ్చాయి.",
  "Kondala meeda nunchi vandala chinna jalapaathaalu... okkasaarigaa puttukochchaayi.", 2, [
    S("hundreds of new white waterfalls streaming down a dark rain-soaked Himalayan cliff", "the mountain "
      "shedding water everywhere", "black wet rock, moss, loose stones rattling down with the water",
      "telephoto shot, 85 mm lens, compressing many falls", Sx="the cliffs above Kedarnath valley", L=GREY, v=(
        "thin white waterfalls pour down the black cliff side by side.",
        "a new one bursts out of a crack and joins them; stones tumble down with it.",
        "mist swirls across the cliff face.",
        "slow tilt down the cliff",
        "water falls straight down under gravity",
        "roar of water, rattling stones")),
])
B("ఊరి పక్కనే ప్రవహించే మందాకినీ నది నీటిమట్టం... గంట గంటకూ పెరుగుతూ పోయింది.",
  "Oori pakkane pravahinche Mandaakinee nadi neetimattam... ganta gantakoo peruguthoo poyindi.", 2, [
    S("the swollen brown Mandakini river roaring past the edge of Kedarnath town, almost at the level of the lodges",
      "the river rising over its banks", "a footbridge with water touching its planks, uprooted shrubs in the "
      "current", "low wide shot from the bank, 24 mm lens", motion="pan_left"),
])
B("భారీ వర్షం, కరిగే మంచు, నిండిన నదులు... ప్రమాదానికి అన్నీ సిద్ధమయ్యాయి.",
  "Bhaaree varsham, karige manchu, nindina nadulu... pramaadaaniki annee siddhamayyaayi.", 2, scene={
    "type": "checklist", "checklist": {"title": "ప్రమాదం సిద్ధం", "items": [
        {"text": "భారీ వర్షం", "ok": False, "at": 0.5},
        {"text": "కరిగే మంచు", "ok": False, "at": 1.5},
        {"text": "నిండిన నదులు", "ok": False, "at": 2.6}]}},
  visual="checklist: heavy rain, melting snow, full rivers")

# ================================================================ 3 THE FIRST NIGHT
B("కానీ అసలు భయం... ఆ రాత్రే, అందరూ నిద్రపోతున్న సమయంలో మొదలైంది.", "Kaani asalu bhayam... aa raathre, andaroo nidrapothunna samayamlo modalaindi.", 3, [
    S("Kedarnath town at night in the storm, a few lit windows, lightning over the temple", "an uneasy night",
      "rain streaming off roofs, a dog sheltering under a cart", "wide shot from above, 35 mm lens", L=NIGHT,
      G=G_NIGHT, motion="zoom_in"),
])
B("ధర్మశాలల్లో యాత్రికులు దుప్పట్లు కప్పుకుని... వర్షం ఆగాలని ప్రార్థిస్తున్నారు.",
  "Dharmashaalallo yaathrikulu duppatlu kappukuni... varsham aagaalani praarthisthunnaaru.", 3, [
    S("stranded pilgrims inside a tin-roof dharamshala at night, wrapped in blankets", "a young mother holding her "
      "sleeping child, an old man looking up at the roof", "a kerosene lamp, a Shiva calendar, steel bottles, wet "
      "clothes on a rope, water dripping into a tumbler", "slow sideways dolly at sitting height, 50 mm lens",
      P=PILGRIMS, Sx="a simple whitewashed dharamshala hall in Kedarnath", W="storm outside", L=LAMP, G=G_NIGHT, v=(
        "water drips through a crack into a steel tumbler.",
        "the old man looks up at the roof; the mother pulls her child closer.",
        "the lamp flame dips as a gust shakes the door.",
        "slow dolly sideways across the room",
        "small natural movements only, drops fall straight down",
        "drumming rain on tin, a low prayer")),
])
B("తగరపు పైకప్పుల మీద వర్షం... ఎవరో డప్పులు కొడుతున్నట్టు ఆగకుండా మోగుతోంది.",
  "Thagarapu paikappula meeda varsham... evaro dappulu koduthunnattu aagakunda moguthondi.", 3, [
    S("extreme close-up of heavy rain hammering a rusty corrugated tin roof at night", "drops exploding into spray",
      "rust streaks, a gutter overflowing, lamp light through the cracks", "macro shot, 100 mm lens", L=NIGHT,
      G=G_NIGHT, motion="zoom_in"),
])
B("ఉన్నట్టుండి, కొండ మీద నుంచి ఒక భయంకరమైన శబ్దం వినిపించింది.",
  "Unnattundi, konda meeda nunchi oka bhayankaramaina shabdam vinipinchindi.", 3, [
    S("frightened pilgrims at a dharamshala window at night staring toward the dark mountain", "faces frozen at a "
      "terrible roar", "torch in a man's hand, rain on the glass, lightning lighting their faces", "close shot "
      "through the window, 50 mm lens", P=PILGRIMS, L=NIGHT, G=G_NIGHT, v=(
        "pilgrims sit up suddenly and turn toward the window.",
        "a man rushes to the glass and raises a torch; the others crowd behind him.",
        "a lightning flash lights their terrified faces.",
        "slow push in through the window",
        "natural fast human reactions, no morphing",
        "a growing roar from the mountain, rain")),
])
B("బురద, రాళ్లతో నిండిన వరద... ఊరి సందుల్లోకి దూసుకొచ్చింది.",
  "Burada, raallatho nindina varada... oori sandulloki doosukochchindi.", 3, [
    S("a surge of mud and rocks bursting between lodges into a narrow lane of Kedarnath at night", "the surge "
      "knee-deep and rising, pushing a cart and plastic chairs", "torch beams from windows, brown water glinting, "
      "loose stones", "street-level handheld, 28 mm lens", L=NIGHT, G=G_NIGHT, avoid="readable signboards", v=(
        "a surge of brown mud and stones bursts out of a side gully between two lodges.",
        "it floods the lane knee-deep, pushing a wooden cart and plastic chairs along.",
        "torch beams from windows above swing wildly over the moving water.",
        "handheld, slowly backing away from the surge",
        "the mud is thick and heavy, it pushes objects rather than splashing",
        "roar of water, knocking rocks, shouting")),
])
B("చీకట్లో టార్చ్ లైట్లు, ఎటు చూసినా అరుపులు... ఎవరికీ ఏం చేయాలో తెలియలేదు.",
  "Cheekatlo torch lightlu, etu choosinaa arupulu... evarikee em cheyaalo theliyaledu.", 3, [
    S("panic in a dark flooded lane: torch beams criss-crossing, pilgrims shouting from balconies", "people "
      "calling for family members", "rain streaks in the torch light, a woman's shawl blowing", "low wide shot, "
      "24 mm lens", P=PILGRIMS, L=NIGHT, G=G_NIGHT, v=(
        "torch beams criss-cross through the rain from several balconies.",
        "a man leans over a railing shouting a name; a woman points down the lane.",
        "a beam sweeps across fast brown water below.",
        "slow pan across the balconies",
        "rain and water move naturally, beams flicker",
        "shouts, rain, roaring water")),
])
B("తండ్రులు పిల్లల్ని భుజాల మీద ఎక్కించుకుని... మెట్లెక్కి పైకి పరుగెత్తారు.",
  "Thandrulu pillalni bhujaala meeda ekkinchukuni... metlekki paiki parugetthaaru.", 3, [
    S("a father with a small girl on his shoulders running up stone steps at night in the rain", "fleeing to "
      "higher ground, brown water swirling over the bottom steps", "an older woman in a green saree helped up "
      "behind him", "handheld from below, 35 mm lens", P=PILGRIMS, L=NIGHT, G=G_NIGHT, motion="zoom_in", v=(
        "the man lifts the girl onto his shoulders and starts running up.",
        "behind him a young man helps an older woman in a green saree.",
        "they reach the top as water swirls over the bottom steps.",
        "handheld following up the steps",
        "people run with real weight, wet clothes cling",
        "rain, breathing, 'jaldi, jaldi'")),
])
B("కొన్ని హోటళ్ల కింది అంతస్తులు... క్షణాల్లో బురదతో నిండిపోయాయి.",
  "Konni hotella kindi anthasthulu... kshanaallo buradatho nindipoyaayi.", 3, [
    S("brown mud-water flooding the ground floor of a lodge at night, furniture floating", "water pouring "
      "through the doorway", "a reception desk, plastic chairs, a calendar on the wall, a dangling tube light",
      "interior wide shot, 24 mm lens", Sx="ground floor of a simple Kedarnath lodge", L=NIGHT, G=G_NIGHT,
      motion="pan_right", avoid="readable text"),
])
B("చాలా మంది ఆలయమే సురక్షితమని... ఆలయం లోపలికి పరుగెత్తారు.",
  "Chaalaa mandi aalayame surakshithamani... aalayam lopaliki parugetthaaru.", 3, [
    S("soaked pilgrims crowding up the steps into Kedarnath Temple at night", "the doorway packed, a priest "
      "waving people in", "oil lamps glowing inside, the stone Nandi wet in front, rain blowing in",
      "push in from the Nandi to the door, 35 mm lens",
      P=PILGRIMS + "; a priest about 60 in a white dhoti with a sacred thread and ash stripes", L=NIGHT, G=G_NIGHT, v=(
        "pilgrims push up the steps toward the glowing doorway.",
        "inside, people squeeze in shoulder to shoulder; the priest waves them in.",
        "a last man helps a woman over the threshold as rain blows in.",
        "slow push in from the Nandi",
        "the crowd moves as one, nobody slides unnaturally",
        "rain, prayers, a bell ringing fast")),
])
B("ఆలయం లోపల కాలు పెట్టడానికి కూడా చోటు లేదు... అందరూ 'ఓం నమః శివాయ' అని జపిస్తున్నారు.",
  "Aalayam lopala kaalu pettadaaniki kooda chotu ledu... andaroo 'Om Namah Shivaaya' ani japisthunnaaru.", 3, [
    S("pilgrims packed inside the pillared hall of Kedarnath Temple, chanting with folded hands", "fear and faith "
      "on every face", "carved stone pillars, statues of the Pandavas, brass lamps, wet clothes", "slow push through "
      "the crowd, 35 mm lens", P=PILGRIMS, Sx="the mandapa hall inside Kedarnath Temple", W="storm outside",
      L=LAMP, G=G_WARM, v=(
        "a crowd sits pressed together, hands folded, lips moving in prayer.",
        "an old woman closes her eyes; a child clutches his father's shawl.",
        "the lamp flames tremble as thunder shakes the hall.",
        "slow push through the crowd at sitting height",
        "small natural movements, flames flicker",
        "'Om Namah Shivaya' chanted together, thunder")),
])
B("ఆ రాత్రి ఆలయంలో ఉన్నవాళ్లు... తెల్లవారే వరకూ కంటి మీద కునుకు లేకుండా గడిపారు.",
  "Aa raathri aalayamlo unnavaallu... thellavaare varakoo kanti meeda kunuku lekunda gadipaaru.", 3, [
    S("pilgrims sitting awake against the stone pillars of the temple hall late at night, a few lamps burning",
      "tired eyes staring at the door", "wet shawls, a sleeping child across a lap, a priest sitting with a mala",
      "static wide shot, 35 mm lens", P=PILGRIMS, Sx="the mandapa hall inside Kedarnath Temple", W="storm outside",
      L=LAMP, G=G_NIGHT, motion="zoom_in"),
])
B("భయంభయంగా ఆ రాత్రి ఎలాగోలా గడిచింది. తెల్లవారేసరికి వరద తగ్గినట్టే అనిపించింది.",
  "Bhayambhayangaa aa raathri elaagolaa gadichindi. Thellavaaresariki varada thagginatte anipinchindi.", 3, [
    S("grey dawn over a muddy, damaged Kedarnath town, the rain easing", "exhausted pilgrims stepping out to look",
      "mud up to the doorsteps, scattered debris, a broken cart", "wide shot, 35 mm lens", P=PILGRIMS, W=DRIZZLE,
      L=DAWN, G=G_GRIEF, motion="zoom_out"),
])
B("కానీ పాపం వాళ్లకు తెలియదు... అసలు ప్రళయం ఇంకా రాలేదని, అది కొండ పైనే ఎదురుచూస్తోందని.",
  "Kaani paapam vaallaku theliyadu... asalu pralayam inkaa raaledani, adi konda paine eduruchoosthondani.", 3, [
    S("the valley above Kedarnath at dawn, dark and silent, the glacier hidden in cloud", "an ominous calm",
      "a single crow on a boulder, mist", "telephoto shot up the valley, 85 mm lens", W=DRIZZLE, L=DAWN,
      motion="zoom_in"),
])

# ================================================================ 4 THE LAKE
B("ఆలయానికి రెండు కిలోమీటర్ల పైన... ఒక సరస్సు నిశ్శబ్దంగా నిండిపోతోంది.",
  "Aalayaaniki rendu kilometerla paina... oka sarassu nishshabdangaa nindipothondi.", 4, [
    S("the camera rising from behind Kedarnath Temple up the valley to a brim-full glacial lake", "the hidden "
      "danger revealed", "the lake surface rippling, rubble moraine wall, the glacier snout", "drone flying up the "
      "valley at 30 m, 24 mm lens", Sx=LAKE, W=DRIZZLE, L=DAWN, v=(
        "start behind the temple shikhara in the drizzle.",
        "fly up the narrow valley over boulders and a rushing stream.",
        "reveal the grey lake trapped below the glacier, full to the brim.",
        "smooth drone flight up the valley",
        "the stream flows down toward the town; the lake is calm but full",
        "low wind, a tense low drone")),
])
B("దాని పేరు చోరాబారి సరస్సు. దాన్నే గాంధీ సరోవర్ అని కూడా పిలుస్తారు.",
  "Daani peru Chorabari sarassu. Daanne Gaandhee Sarovar ani kooda pilusthaaru.", 4,
  scene=MAP([("Kedarnath", KED, 0.5), ("Chorabari Lake", CHORA, 1.8)],
            [(CHORA, KED, 2.8, "#EF4444", False)], focus=[[79.045, 30.725], [79.08, 30.755]]),
  visual="map: Chorabari Lake 2 km above Kedarnath")
B("గాంధీజీ అస్థికల్లో కొంత భాగం ఇందులో కలిపాక... దానికి ఆ పేరు వచ్చింది.",
  "Gaandheejee asthikallo kontha bhaagam indulo kalipaaka... daaniki aa peru vachchindi.", 4, [
    S("a brass urn and marigold petals floating on a still mountain lake at dawn", "a quiet ritual remembered",
      "petals drifting, a clay diya floating, reflections of snow peaks", "low shot at water level, 50 mm lens",
      Sx=LAKE, W=CLEAR, L=GOLD, G=G_WARM, motion="zoom_in", avoid="any face or portrait"),
])
B("అది మూడు వేల తొమ్మిది వందల మీటర్ల ఎత్తులో... చోరాబారి హిమానీనదం కింద ఉంది.",
  "Adi moodu vela thommidi vandala meterla etthulo... Chorabari himaaneenadam kinda undi.", 4, [
    S("the dirty grey snout of the Chorabari glacier above its lake", "ice cracking and dripping",
      "rock debris on the ice, blue ice in the cracks, meltwater streams", "wide shot from the lake shore, 24 mm lens",
      Sx=LAKE, W=DRIZZLE, L=GREY, label="3,900 M", v=(
        "meltwater drips and trickles off the glacier's edge into the lake.",
        "a small chunk of ice breaks off and splashes in.",
        "ripples spread across the grey water toward the camera.",
        "static, slow push in",
        "ice falls under gravity, ripples spread naturally",
        "dripping, a crack, a splash")),
])
B("సుమారు రెండు వందల యాభై మీటర్ల పొడవు, నూట యాభై మీటర్ల వెడల్పు ఉన్న సరస్సు అది.",
  "Sumaaru rendu vandala yaabhai meterla podavu, noota yaabhai meterla vedalpu unna sarassu adi.", 4, [
    S("aerial top-down view of the Chorabari glacial lake, its whole shape visible", "the lake's size against the "
      "valley", "the moraine wall at one end, the glacier at the other, streams feeding it",
      "drone straight down from 300 m, 24 mm lens", Sx=LAKE, W=DRIZZLE, L=GREY, label="250 M x 150 M",
      motion="zoom_out"),
])
B("ఆ నీటిని ఆపేది ఒక్కటే... రాళ్లు, మట్టితో సహజంగా ఏర్పడిన ఒక గోడ.",
  "Aa neetini aapedi okkate... raallu, mattitho sahajangaa erpadina oka goda.", 4, [
    S("close view of the loose rubble moraine wall holding back the lake", "how fragile it looks", "loose "
      "boulders, gravel, mud, water seeping through low down", "low angle along the wall, 28 mm lens", Sx=LAKE,
      W=DRIZZLE, L=GREY, motion="pan_right"),
])
B("వాడియా ఇన్‌స్టిట్యూట్ శాస్త్రవేత్తలు... ఆ సరస్సును నిత్యం గమనిస్తూ ఉండేవాళ్లు.",
  "Wadia Institute shaasthravetthalu... aa sarassunu nithyam gamanisthoo undevaallu.", 4, [
    S("an Indian glaciologist in a rain jacket and woollen cap reading a measuring pole at the lake edge",
      "taking notes in a notebook, frowning", "a small orange tent camp, a tripod instrument, rain on the notebook",
      "medium shot, 50 mm lens", P="an Indian scientist about 40, glasses, beard, rain jacket", Sx=LAKE, W=DRIZZLE,
      L=GREY, motion="zoom_in", avoid="a real person's likeness"),
])
B("మామూలుగా వర్షాకాలంలో... ఇక్కడ నీళ్లు రెండు నుంచి నాలుగు మీటర్లు పెరిగేవి.",
  "Maamoolugaa varshaakaalamlo... ikkada neellu rendu nunchi naalugu meterlu perigevi.", 4, scene={
    "type": "document", "fact": {
        "title": "Chorabari Lake", "source": WIKI.format("Chorabari Lake"), "headline": "A LAKE UNDER WATCH",
        "paragraphs": [
            "A monitoring camp set up beside the glacier by the Wadia Institute of Himalayan Ecology was monitoring "
            "water levels in the lake; most years, the water depth increased by between 2 and 4 m (7 and 13 ft) at "
            "the start of the monsoon.",
            "In the upper Chorabari catchment, incessant rainfall and rapid melting of snow caused the water level in "
            "the lake to rise by 7 m (23 ft)."],
        "highlight": ["most years, the water depth increased by between 2 and 4 m (7 and 13 ft) at the start of "
                      "the monsoon."]}},
  visual="document: Wadia Institute monitoring, 2-4 m rise in normal years")
B("కానీ ఆ రెండు రోజుల్లో... నీటిమట్టం ఏకంగా ఏడు మీటర్లు పెరిగింది!",
  "Kaani aa rendu rojullo... neetimattam ekangaa edu meterlu perigindi!", 4, [
    S("the glacial lake rising fast, dozens of waterfalls of rain and meltwater pouring in", "water creeping up "
      "the moraine and spurting through it", "a submerged rock ledge, thin jets of muddy water spraying out low "
      "in the wall", "static wide shot at the moraine edge, 24 mm lens", Sx=LAKE, W=RAIN, L=GREY, label="+7 M", v=(
        "thin white waterfalls pour off the slopes into the lake.",
        "the water visibly creeps up the stones of the moraine wall.",
        "small waves slap the top of the wall; jets of muddy water spray out lower down.",
        "slow push toward the wall",
        "the water rises slowly and steadily; seepage jets spray outward",
        "rain on water, trickling falls, creaking stones")),
])
B("ఆ తర్వాత జూన్ పదిహేడు ఉదయం... పై కొండ నుంచి ఒక హిమపాతం నేరుగా సరస్సులో పడింది.",
  "Aa tharvaatha June padihedu udayam... pai konda nunchi oka himapaatham neruga sarassulo padindi.", 4, [
    S("an avalanche of snow and rock crashing down a steep slope into the glacial lake", "the moment of impact, "
      "a huge white plume rising", "snow dust, black rocks inside the slide, the lake surface exploding",
      "very wide shot from across the valley, 35 mm lens", Sx=LAKE, W=RAIN, L=DAWN, label="JUNE 17", hero=True,
      v=("high on the slope a slab of snow and rock breaks loose and starts sliding.",
         "the avalanche pours down as a white-grey cloud and smashes into the lake.",
         "a huge wave rises across the lake toward the moraine wall.",
         "static wide shot, slight shake at impact",
         "the avalanche falls downhill with real weight; the wave travels across the lake",
         "a cracking boom, a roaring slide, a crash of water")),
])
B("ఆ దెబ్బకు సరస్సులో పెద్ద అల లేచి... ఆ మట్టి గోడను బలంగా ఢీకొట్టింది.",
  "Aa debbaku sarassulo pedda ala lechi... aa matti godanu balangaa dheekottindi.", 4, [
    S("a huge wave slamming into the rubble moraine wall of the lake, spray shooting high", "the wall shuddering",
      "boulders loosening, mud streaming out of cracks", "low angle at the wall, 24 mm lens", Sx=LAKE, W=RAIN, L=DAWN,
      v=("the wave races across the lake toward the camera.",
         "it slams into the moraine wall; spray shoots 30 m into the air.",
         "rocks on top of the wall shift and roll; muddy water bursts through new cracks.",
         "static low angle, shake at impact",
         "the wave and spray obey gravity; rocks move heavily",
         "a booming crash, hissing spray")),
])
B("గోడ బద్దలైంది. ఐదు నుంచి పది నిమిషాల్లో... సరస్సు మొత్తం ఖాళీ అయిపోయింది!",
  "Goda baddalaindi. Aidu nunchi padi nimishaallo... sarassu mottham khaali aipoyindi!", 4, reveal=True, shots=[
    S("the glacial lake bursting through its rock dam, a massive torrent exploding out of the breach",
      "the dam collapsing in the middle", "brown water, flying boulders, the lake level dropping",
      "drone hovering beside the breach, 24 mm lens", Sx=LAKE, W=RAIN, L=DAWN, label="5-10 MIN", hero=True, v=(
        "a crack opens in the wall and a jet of brown water blasts out.",
        "the centre of the wall collapses; the lake pours through as a giant torrent.",
        "the torrent tears boulders from the valley sides and races down toward Kedarnath.",
        "drone hovering, then turning to follow the torrent downhill",
        "the lake level drops fast; water and rocks move downhill only",
        "an explosive crack, then a deafening roar")),
])
B("ఆ నీళ్లు తమతో పాటు... భారీ బండరాళ్లను, టన్నుల కొద్దీ బురదను లాక్కెళ్లాయి.",
  "Aa neellu thamatho paatu... bhaaree bandaraallanu, tannula koddee buradanu laakkellaayi.", 4, scene={
    "type": "document", "fact": {
        "title": "Chorabari Lake", "source": WIKI.format("Chorabari Lake"), "headline": "THE LAKE BURST",
        "paragraphs": [
            "On the morning of 17 June, an avalanche swept into the lake, putting immense pressure on the dam, which "
            "then burst.",
            "Water cascaded into the valley below, taking with it enormous boulders and great quantities of debris.",
            "The whole lake emptied in five to ten minutes."],
        "highlight": ["Water cascaded into the valley below, taking with it enormous boulders and great quantities "
                      "of debris."]}},
  visual="document: the lake burst and carried enormous boulders")
B("కొన్ని నిమిషాల్లోనే ఆ జల ప్రళయం... నేరుగా కేదార్‌నాథ్ పట్టణం వైపు దూసుకెళ్లింది.",
  "Konni nimishaallone aa jala pralayam... neruga Kedarnath pattanam vaipu doosukellindi.", 4, [
    S("the torrent of brown water and boulders roaring down the narrow valley toward Kedarnath town",
      "the town visible far below in the path of the flood", "spray, mist, uprooted trees, the valley walls "
      "scoured", "drone chasing the flood front, 24 mm lens", W=RAIN, L=DAWN, v=(
        "the flood front churns down the valley, spray flying.",
        "it gathers more rocks and trees as it scours the valley walls.",
        "the temple and lodges come into view ahead, directly in its path.",
        "drone chasing the flood front low and fast",
        "everything flows downhill, boulders roll heavily",
        "a continuous thunderous roar")),
])
B("ఆలయం లోపల ఉన్న భక్తులు... ఆ గర్జన విని వణికిపోయారు.",
  "Aalayam lopala unna bhakthulu... aa garjana vini vanikipoyaaru.", 4, [
    S("terrified pilgrims inside the temple hall looking toward the door as a roar grows", "a woman clutching a "
      "rudraksha mala, a man covering his child's ears", "lamp flames shaking, dust falling from the ceiling",
      "slow push in, 50 mm lens", P=PILGRIMS, Sx="the mandapa hall inside Kedarnath Temple", W="storm outside",
      L=LAMP, G=G_NIGHT, v=(
        "dust falls from the ceiling; the lamp flames shake.",
        "everyone turns toward the door; a woman grips her rudraksha mala.",
        "a man pulls his child close and covers her ears.",
        "slow push in through the crowd",
        "natural fear reactions, no morphing",
        "a growing roar, trembling stone, prayers")),
])

# ================================================================ 5 BHEEM SHILA
B("ఇక్కడే అసలు ట్విస్ట్... ఆ వరదతో పాటు ఒక భారీ బండరాయి దొర్లుకొచ్చింది.",
  "Ikkade asalu twist... aa varadatho paatu oka bhaaree bandaraayi dorlukochchindi.", 5, [
    S("one gigantic rounded grey boulder tumbling inside a torrent of brown floodwater", "the boulder lifting "
      "and turning over", "smaller rocks crushed beneath it, water piling up and spraying over it",
      "low tracking shot alongside, 35 mm lens", W=RAIN, L=DAWN, avoid="a boulder that floats or flies", v=(
        "inside the brown torrent a single enormous rounded boulder lifts and turns over.",
        "it rolls heavily forward, crushing smaller rocks, water spraying over it.",
        "it keeps rolling toward the town, slowing on the flatter ground.",
        "low tracking shot moving alongside the boulder",
        "the boulder is massive: it rolls slowly and never bounces lightly",
        "grinding rock, deep thuds, roaring water")),
])
B("ఆ వరద బలం అసలు ఎంతంటే... అంత పెద్ద రాయిని కూడా ఒక బొమ్మలా దొర్లించింది.",
  "Aa varada balam asalu enthante... antha pedda raayini kooda oka bommalaa dorlinchindi.", 5, [
    S("the giant boulder seen small inside the vast brown flood, rolling like a toy", "the scale of the flood",
      "lodges and trees on the valley sides for scale", "high wide aerial, 24 mm lens", W=RAIN, L=DAWN,
      motion="zoom_out"),
])
B("ఆ రాయి దొర్లుతూ, దొర్లుతూ... సరిగ్గా ఆలయం వెనకాల వచ్చి ఆగిపోయింది!",
  "Aa raayi dorluthoo, dorluthoo... sariggaa aalayam venakaala vachchi aagipoyindi!", 5, reveal=True, shots=[
    S("the gigantic boulder coming to rest in mud a few metres directly behind Kedarnath Temple", "the exact "
      "moment it stops", "floodwater beginning to pile up against its uphill side", "high camera behind the "
      "boulder looking toward the temple, 28 mm lens", W=RAIN, L=DAWN, label="BHEEM SHILA", hero=True,
      avoid="the boulder touching or damaging the temple", v=(
        "the boulder rolls out of the flood toward the back of the temple.",
        "it slows, grinds into the mud, and rocks to a stop a few metres behind the shikhara.",
        "it sits completely still; floodwater piles up against it.",
        "slow push in from behind",
        "the boulder stops with real weight; the temple never moves",
        "a heavy grinding thud, roaring water")),
])
B("ఒక్క క్షణం... ఆలయం దగ్గర ఉన్నవాళ్లకు ఏం జరుగుతోందో అస్సలు అర్థం కాలేదు.",
  "Okka kshanam... aalayam daggara unnavaallaku em jaruguthondo assalu artham kaaledu.", 5, [
    S("a frozen moment: a pilgrim at the temple door staring at the giant boulder behind the temple through rain",
      "disbelief on his face", "the boulder's dark shape, water piling against it, rain streaks",
      "over-the-shoulder shot, 50 mm lens", P="an Indian pilgrim man about 40 in a soaked white kurta and shawl",
      W=RAIN, L=DAWN, motion="zoom_in"),
])
B("కొండంత వరద ఆ రాయిని బలంగా ఢీకొట్టి... రెండు పాయలుగా చీలిపోయింది!",
  "Kondantha varada aa raayini balangaa dheekotti... rendu paayalugaa cheelipoyindi!", 5, reveal=True, shots=[
    S("top-down aerial: a raging brown flood hitting a giant boulder behind Kedarnath Temple and splitting into "
      "two streams that rush past both sides of the temple", "the instant of the split, the temple dry in the "
      "middle like an island", "car-sized rocks and timber in both streams, lodges on both sides being smashed",
      "drone looking straight down from 80 m, 24 mm lens", W=RAIN, L=DAWN, label="SPLIT IN TWO", hero=True,
      avoid="water going over or through the temple", v=(
        "the brown flood roars down from the top of the frame and crashes into the boulder, spray shooting up.",
        "the flow is forced apart: one stream swerves LEFT of the temple, the other RIGHT, both full of rocks.",
        "the two streams race past both sides and rejoin below; the temple stands dry behind the boulder.",
        "straight-down drone, very slow rise and rotation",
        "water flows from top to bottom of frame and divides exactly at the boulder; it never crosses the temple",
        "thunderous roar, crashing timber")),
])
B("ఒక పాయ ఆలయానికి ఎడమ వైపు, ఇంకో పాయ కుడి వైపు దూసుకెళ్లాయి.",
  "Oka paaya aalayaaniki edama vaipu, inko paaya kudi vaipu doosukellaayi.", 5, [
    S("front view of Kedarnath Temple with brown floodwater racing past on its left and right", "the temple "
      "untouched in the centre", "spray hitting the steps, debris in both streams", "static wide shot from a slope "
      "in front, 28 mm lens", W=RAIN, L=DAWN, v=(
        "two brown streams pour past the left and right of the temple toward the camera.",
        "a broken wooden door and a tin sheet are swept past on the left.",
        "the temple in the centre stays perfectly still, rain running off its shikhara.",
        "static, slow push in",
        "water flows only downhill; the temple never moves",
        "roar, banging debris")),
])
B("ఆ రెండు పాయలూ దారిలో ఉన్న హోటళ్లను, ఇళ్లను... పేకమేడల్లా కూల్చేశాయి.",
  "Aa rendu paayaloo daarilo unna hotellanu, illanu... pekamedallaa koolchesaayi.", 5, [
    S("lodges on both sides of the temple collapsing into the two flood streams", "a three-storey lodge falling "
      "like a house of cards", "concrete chunks, iron rods, tin roofs, a water tank tumbling", "wide shot, 28 mm lens",
      W=RAIN, L=DAWN, motion="pan_left", v=(
        "the stream undercuts a three-storey lodge on the left.",
        "the lodge leans and collapses into the water in large pieces.",
        "on the right a row of shop roofs folds and is swept away.",
        "slow pan left",
        "buildings fall with real weight and break apart",
        "cracking concrete, crashes, roaring water")),
])
B("చుట్టూ అంతా వరద, కానీ మధ్యలో ఉన్న ఆలయం మాత్రం... ఒక దీవిలా నిలబడిపోయింది.",
  "Chuttu anthaa varada, kaani madhyalo unna aalayam maatram... oka deevilaa nilabadipoyindi.", 5, [
    S("aerial view of Kedarnath Temple standing alone like an island in a sea of brown floodwater", "the only "
      "standing structure in sight", "debris swirling around, mist rolling across", "drone orbit at 60 m, 24 mm lens",
      W="rain easing, mist", L=GREY, hero=True, v=(
        "brown water swirls all around the temple, carrying debris.",
        "mist rolls across, hiding and then revealing the shikhara.",
        "the camera circles; the temple stands alone and whole.",
        "slow smooth drone orbit",
        "water moves around the temple, never over it",
        "wind, flowing water, a low choir-like hum")),
])
B("ఆ రాయి అడ్డు పడకపోతే... ఆలయం పరిస్థితి ఏమయ్యేదో ఒక్కసారి ఊహించండి.",
  "Aa raayi addu padakapothe... aalayam paristhithi emayyedo okkasaari oohinchandi.", 5, [
    S("the giant boulder in close-up with the shikhara rising just behind it", "the rock as a shield",
      "water and mud still piled against the boulder's uphill face, scratches on its granite", "low angle, "
      "35 mm lens", W=DRIZZLE, L=GREY, motion="zoom_in"),
])
B("నిజమే, ఆలయం చుట్టూ బురద, రాళ్లు చేరాయి. బయటి ప్రహరీ గోడ కూడా దెబ్బతింది.",
  "Nijame, aalayam chuttu burada, raallu cheraayi. Bayati prahari goda kooda debbathindi.", 5, [
    S("the base of Kedarnath Temple buried in mud and boulders after the flood, the perimeter wall broken",
      "the morning after", "mud up to the steps, a broken stone railing, debris piled against the Nandi",
      "medium wide shot, 35 mm lens", W=DRIZZLE, L=GREY, G=G_GRIEF, motion="pan_right"),
])
B("కానీ ఆలయ నిర్మాణానికి, లోపల ఉన్న శివలింగానికి... ఎలాంటి నష్టం జరగలేదు.",
  "Kaani aalaya nirmaanaaniki, lopala unna Shivalingaaniki... elaanti nashtam jaragaledu.", 5, [
    S("the rough rock lingam inside the dark sanctum after the flood, unharmed, mud on the floor around it",
      "a single lamp relit", "the flowers still on the rock, a muddy floor, a drop falling from the ceiling",
      "very slow push in at lingam height, 50 mm lens", P="a priest's hand placing a bilva leaf",
      Sx="the inner sanctum of Kedarnath Temple", W="indoors, damp", L=LAMP, G=G_WARM,
      avoid="a smooth carved or marble lingam", v=(
        "darkness; a single brass lamp flickers beside the rough rock.",
        "the light grows, revealing mud on the floor around the base.",
        "a drop falls from the ceiling onto the rock; a hand places a bilva leaf.",
        "very slow push in",
        "the flame flickers, the drop falls straight down",
        "a single bell, soft 'Om Namah Shivaya'")),
])
B("అప్పటి నుంచి భక్తులు ఆ రాయిని ఎంతో భక్తితో, ప్రేమగా... 'భీమ శిల' అని పిలుస్తారు.",
  "Appati nunchi bhakthulu aa raayini entho bhakthitho, premagaa... 'Bheema Shila' ani pilusthaaru.", 5, [
    S("today: the giant boulder behind Kedarnath Temple smeared with sindoor and marigold garlands, pilgrims "
      "praying at it", "a woman pressing her palms on the rock", "red threads tied on it, orange sindoor, the "
      "shikhara right in front in sunlight", "crane up from the hands to the shikhara, 35 mm lens", P=PILGRIMS,
      W=CLEAR, L=SUN, G=G_WARM, inset=REAL, v=(
        "a woman in a yellow saree presses her palms on the rock and bows her head.",
        "a man with a tilak ties a red thread in a crack; marigolds hang over it.",
        "the camera rises to show the shikhara right in front of the rock.",
        "slow crane up",
        "people move calmly, marigolds sway",
        "bells, birds, chanting")),
])
B("పాండవుల్లో భీముడు శివుడ్ని పట్టుకున్నాడు. ఈ భీమ శిల శివుడి ఆలయాన్ని కాపాడింది.",
  "Paandavullo Bheemudu Shivudni pattukunnaadu. Ee Bheema Shila Shivudi aalayaanni kaapaadindi.", 5, [
    S(f"a mythic double image: {BHIMA} in a golden haze above the giant boulder behind the temple", "the legend "
      "and the rock joined", "Bhima's form faint and translucent in the clouds, the real boulder solid below",
      "wide shot, 35 mm lens", P=BHIMA, Sx=TOWN, W=CLEAR, L=GOLD, G=G_MYTH, motion="zoom_out"),
])

# ================================================================ 6 AFTERMATH + ENDING
B("కానీ ఈ అద్భుతం వెనుక... ఒక భయంకరమైన విషాదం కూడా ఉంది.",
  "Kaani ee adbhutham venuka... oka bhayankaramaina vishaadam kooda undi.", 6, [
    S("a lone pair of children's sandals in the mud of the destroyed town, the temple blurred far behind",
      "the human cost", "dried mud, a torn rudraksha mala, rain puddles", "macro low shot, 85 mm lens",
      W=DRIZZLE, L=GREY, G=G_GRIEF, motion="zoom_in", avoid="bodies, gore"),
])
B("వరద తగ్గాక చూస్తే... కేదార్‌నాథ్ పట్టణం ఒక రాళ్ల మైదానంలా మారిపోయింది.",
  "Varada thaggaaka chooste... Kedarnath pattanam oka raalla maidaanamlaa maaripoyindi.", 6, [
    S("aftermath: the Kedarnath valley floor buried under grey boulders and mud, broken buildings half buried",
      "soldiers searching the rubble", "snapped iron rods, crushed tin, the temple standing in the distance",
      "slow lateral dolly on a rubble ridge, 28 mm lens", P=ARMY, Sx=TOWN + ", now destroyed", W=DRIZZLE, L=GREY,
      G=G_GRIEF, avoid="bodies, gore, foreign uniforms", v=(
        "soldiers climb carefully over boulders and broken concrete.",
        "one lifts a crushed tin sheet and looks under it; another signals.",
        "the camera reveals the whole rubble field with the temple standing far off.",
        "slow lateral dolly right",
        "people move carefully over unstable ground",
        "wind, a distant helicopter, quiet voices")),
])
B("కింద ఉన్న రాంబాడా ఊరు అయితే... మ్యాప్ మీద నుంచే పూర్తిగా మాయమైపోయింది.",
  "Kinda unna Rambada ooru aithe... map meeda nunche poorthigaa maayamaipoyindi.", 6, [
    S("the site of Rambara after the flood: a wide empty riverbed of boulders where a village stood", "nothing "
      "left standing", "a single bent iron pole, the river braided across the boulders", "static wide shot across "
      "the river, 35 mm lens", Sx="the Rambara halt on the Kedarnath trek, Mandakini gorge", W=DRIZZLE, L=GREY,
      G=G_GRIEF, v=(
        "the river flows across a wide bed of boulders where the village used to be.",
        "mist drifts down the gorge.",
        "a lone bent iron pole sways slightly in the current.",
        "static, very slow push in",
        "the river flows downstream, mist drifts",
        "river roar, wind")),
])
B("యాత్ర మొదలయ్యే గౌరీకుండ్ కూడా తుడిచిపెట్టుకుపోయింది. సోన్‌ప్రయాగ్ భారీగా దెబ్బతింది.",
  "Yaathra modalayye Gaurikund kooda thudichipettukupoyindi. Sonprayag bhaareegaa debbathindi.", 6,
  scene=MAP([("Rambara", RAMB, 0.4), ("Gaurikund", GAURI, 1.4), ("Sonprayag", SONP, 2.6)],
            focus=[[78.97, 30.62], [79.09, 30.75]]),
  visual="map: Rambara, Gaurikund and Sonprayag hit by the flood")
B("అధికారిక లెక్కల ప్రకారం... ఆరు వేల యాభై నలుగురు ప్రాణాలు కోల్పోయారు.",
  "Adhikaarika lekkala prakaaram... aaru vela yaabhai naluguru praanaalu kolpoyaaru.", 6, [
    S("thousands of small clay diyas burning in rows on stone ghat steps by a Himalayan river at dusk", "a "
      "memorial for the dead", "marigold petals floating, a woman's hands placing one more lamp", "slow crane up "
      "and back, 35 mm lens", P="a grieving Indian woman about 50 in a white saree, hands and back only",
      Sx="stone ghat steps by the Mandakini river, mountains in mist", W="still dusk, light mist",
      L="warm lamp glow against deep blue dusk", G=G_GRIEF, label="6,054", avoid="bodies, crying close-ups", v=(
        "rows of clay lamps flicker on the wet steps.",
        "a woman's hands place one more lamp and fold together.",
        "the camera rises to show thousands of lamps fading into the mist.",
        "slow crane up and back",
        "flames flicker gently, petals float downstream",
        "river, soft bells")),
])
B("మొదటి లెక్కల్లోనే... తొమ్మిది వందల ముప్పై నలుగురు స్థానికులు ఉన్నారు.",
  "Modati lekkallone... thommidi vandala muppai naluguru sthaanikulu unnaaru.", 6, [
    S("an empty Garhwali village house with a locked wooden door and a faded marigold garland", "the locals who "
      "never came home", "slate roof, carved wooden window, a pair of old shoes on the step", "static medium shot, "
      "50 mm lens", Sx="a Garhwali village near Kedarnath, Uttarakhand", W=DRIZZLE, L=GREY, G=G_GRIEF,
      motion="zoom_in"),
])
B("వేల మంది కొండల్లో చిక్కుకుపోయారు. అప్పుడు మొదలైంది... ఒక భారీ రెస్క్యూ ఆపరేషన్.",
  "Vela mandi kondallo chikkukupoyaaru. Appudu modalaindi... oka bhaaree rescue operation.", 6, [
    S("Indian soldiers and NDRF rescuers marching up a broken mountain path with ropes and stretchers", "the "
      "rescue beginning", "coiled ropes, orange helmets, stretchers, a landslide across the path", "low wide shot, "
      "28 mm lens", P=ARMY, Sx=TRAIL + ", now broken by landslides", W=FOG, L=GREY, G=G_STORM, v=(
        "a column of soldiers climbs out of the fog up the broken path.",
        "the leader signals; they cross a landslide one by one, holding a rope.",
        "the last man looks back and waves the next team on.",
        "low static shot, slow push in",
        "boots slip on wet rock, men move with weight and care",
        "boots, shouted orders, distant rotor")),
])
B("ఆర్మీ, ఎయిర్ ఫోర్స్, ఐ టి బి పి, ఎన్ డి ఆర్ ఎఫ్... అందరూ కలిసి రంగంలోకి దిగారు.",
  "Army, Air Force, I T B P, N D R F... andaroo kalisi rangamloki digaaru.", 6, [
    S("soldiers of the Indian Army, ITBP and NDRF working together at a makeshift rescue camp in the valley",
      "loading supplies and helping survivors", "tents, sacks of food, blankets, a radio set", "wide shot, 35 mm lens",
      P=ARMY + "; exhausted pilgrims in blankets", Sx="a muddy rescue camp in the Kedarnath valley", W=DRIZZLE,
      L=GREY, motion="pan_left"),
])
B("పొగమంచు, వర్షంలో హెలికాప్టర్లు... ప్రాణాలకు తెగించి కొండల మధ్య ఎగిరాయి.",
  "Pogamanchu, varshamlo helicopterlu... praanaalaku teginchi kondala madhya egiraayi.", 6, [
    S("an olive-grey Indian Air Force Mi-17 helicopter flying low through fog between steep mountain walls",
      "rotors cutting through the mist", "rain streaks, cliff faces close on both sides", "telephoto from a ridge, "
      "85 mm lens", Sx="the Mandakini gorge below Kedarnath", W=FOG, L=GREY, hero=True,
      avoid="foreign helicopters, text on the helicopter", v=(
        "the helicopter emerges from the fog between the cliffs.",
        "it banks carefully around a rock spur, rotor blur cutting the mist.",
        "it disappears into the fog again up the valley.",
        "telephoto pan following it",
        "the helicopter moves heavily and steadily",
        "rotor thump echoing off the cliffs")),
])
B("లక్షా పది వేల మందికి పైగా ప్రజలను... సురక్షితంగా కిందకు తీసుకొచ్చారు.",
  "Lakshaa padi vela mandiki paigaa prajalanu... surakshithangaa kindaku theesukochchaaru.", 6, [
    S("an Indian Air Force Mi-17 on a muddy helipad, soldiers helping elderly pilgrims aboard", "rotor wash "
      "flattening puddles", "an old woman in a saree carried on a chair, pilgrims waving from the door",
      "handheld from the edge of the pad, 28 mm lens", P=ARMY + "; " + PILGRIMS,
      Sx="a muddy clearing used as a helipad in the Kedarnath valley", W=FOG, L=GREY, label="1,10,000+",
      avoid="foreign uniforms, text on the helicopter", v=(
        "soldiers run forward carrying an old woman on a chair.",
        "they lift her into the open door; a line of pilgrims follows.",
        "the helicopter lifts off with pilgrims waving; a soldier salutes.",
        "handheld, shaking with rotor wash",
        "the helicopter moves slowly and heavily; clothes whip in the wind",
        "loud rotor thump, shouting")),
])
B("ఐ టి బి పి ఒక్కటే... పదిహేను రోజుల్లో ముప్పై మూడు వేల మందిని కాపాడింది.",
  "I T B P okkate... padihenu rojullo muppai moodu vela mandini kaapaadindi.", 6, [
    S("ITBP soldiers forming a human chain across a raging mountain river, passing a pilgrim along a rope",
      "the pilgrim reaching the bank", "waist-deep brown water, a rope tied between rocks", "static wide shot from "
      "the bank, 35 mm lens", P=ARMY + "; a pilgrim man in a dhoti", Sx="a river gorge below Kedarnath", W=DRIZZLE,
      L=GREY, label="33,009", v=(
        "soldiers stand waist-deep in the fast river, arms locked.",
        "a pilgrim holding the rope is passed hand to hand across.",
        "he reaches the bank and is pulled up; the next one starts.",
        "static wide shot",
        "the current pushes hard against their legs; everyone braces",
        "rushing river, shouts of encouragement")),
])
B("జూన్ ఇరవై ఐదున, ఒక రెస్క్యూ హెలికాప్టర్ కూలి... ఇరవై మంది వీరులు అమరులయ్యారు.",
  "June iravai aiduna, oka rescue helicopter kooli... iravai mandi veerulu amarulayyaaru.", 6, [
    S("twenty military caps and folded Indian tricolour flags in a row on a stone platform at dawn", "a memorial "
      "for the fallen rescuers", "a single oil lamp, marigolds, mountains in mist", "slow push along the row, "
      "50 mm lens", Sx="a mountain memorial in Uttarakhand", W="still dawn mist", L=DAWN, G=G_GRIEF,
      motion="pan_right", avoid="text, names, faces"),
])
B("ఆ వరద తర్వాత తీసిన శాటిలైట్ చిత్రాల్లో... కేదార్‌నాథ్ పట్టణం మధ్యలో ఒక కొత్త ప్రవాహం కనిపించింది.",
  "Aa varada tharvaatha theesina satellite chithraallo... Kedarnath pattanam madhyalo oka kottha pravaaham kanipinchindi.", 6, [
    S("a satellite-style top-down view of the Kedarnath valley after the flood, a new stream cutting through the "
      "town", "the changed landscape seen from orbit", "grey debris fans, the new channel bright with water, the "
      "temple a tiny grey square", "orthographic top-down view from very high, slight haze",
      W="clear, a few clouds", L="flat midday light", G="neutral satellite colours", motion="zoom_in",
      label="NEW STREAM"),
])
B("చోరాబారి సరస్సు మళ్లీ ఎప్పుడూ నిండలేదు. ఈ రోజు అక్కడ రాళ్లు, ఒక చిన్న వాగు మాత్రమే మిగిలాయి.",
  "Chorabari sarassu malli eppudoo nindaledu. Ee roju akkada raallu, oka chinna vaagu maathrame migilaayi.", 6, [
    S("the empty bed of the former Chorabari lake today: a flat boulder field with a small stream running through",
      "silence where the lake was", "grey boulders, a thin clear stream, the glacier snout far behind",
      "wide shot from the old moraine, 24 mm lens", Sx="the former Chorabari lake bed above Kedarnath", W=CLEAR,
      L=SUN, G=G_GRIEF, v=(
        "a thin clear stream winds between grey boulders where the lake used to be.",
        "a cloud shadow slides slowly across the empty basin.",
        "the camera rises to show the glacier far behind and no lake at all.",
        "slow crane up",
        "only the stream and cloud shadows move",
        "a trickling stream, wind")),
])
B("కేదార్‌నాథ్‌ను మళ్లీ నిర్మించే బాధ్యత... నెహ్రూ ఇన్‌స్టిట్యూట్ ఆఫ్ మౌంటెనీరింగ్‌కు అప్పగించారు.",
  "Kedarnath nu malli nirminche baadhyatha... Nehru Institute of Mountaineering ku appaginchaaru.", 6, [
    S("Indian mountaineering instructors and workers rebuilding stone paths beside Kedarnath Temple",
      "work in progress in the cold", "stone slabs, wheelbarrows, red helmets, prayer flags, the boulder behind "
      "the temple", "wide shot, 35 mm lens",
      P="Indian workers and mountaineering instructors in red jackets and woollen caps", W=CLEAR, L=SUN, G=G_WARM,
      motion="pan_left"),
])
B("మరి ఆలయం ఎందుకు నిలిచింది? ఒకటి, ఆ భీమ శిల. రెండు, దాని బలమైన రాతి నిర్మాణం.",
  "Mari aalayam enduku nilichindi? Okati, aa Bheema Shila. Rendu, daani balamaina raathi nirmaanam.", 6, [
    S("close-up of the huge thick grey granite slabs of Kedarnath Temple fitted tightly together", "the strength "
      "of the old stone", "rain water running down the joints, ancient carvings worn smooth", "slow slider along "
      "the wall then tilt up, 50 mm lens", W=DRIZZLE, L=GREY, G=G_WARM, v=(
        "the camera glides along the wall of huge tightly fitted slabs.",
        "rain water runs down the joints between the stones.",
        "the camera tilts up to the base of the shikhara.",
        "slow slider move, then tilt up",
        "only water moves",
        "rain, a low drone")),
])
B("కానీ ఆ రాయి సరిగ్గా అక్కడే ఎందుకు ఆగింది? దానికి జవాబు... ఎవరి దగ్గరా లేదు.",
  "Kaani aa raayi sariggaa akkade enduku aagindi? Daaniki javaabu... evari daggaraa ledu.", 6, [
    S("the giant boulder behind Kedarnath Temple at dusk, a single oil lamp on top of it", "the open question",
      "mist between rock and temple, the first stars over the shikhara", "very slow push in, 50 mm lens",
      W="calm clear dusk, light mist", L="deep blue dusk with a warm lamp glow", G=G_NIGHT, v=(
        "a single oil lamp flickers on top of the boulder.",
        "mist rolls slowly between the boulder and the temple.",
        "the first stars appear above the shikhara.",
        "very slow push in toward the lamp",
        "only mist, flame and stars move",
        "wind, a distant bell")),
])
B("సైన్స్ దాన్ని ఒక యాదృచ్ఛికం అంటుంది. కానీ భక్తులు మాత్రం... అది ఆ శివుడి లీల అంటారు.",
  "Science daanni oka yaadruchchikam antundi. Kaani bhakthulu maatram... adi aa Shivudi leela antaaru.", 6,
  reveal=True, shots=[
    S("Kedarnath Temple glowing gold at sunrise under snow peaks, the giant boulder behind it, pilgrims below",
      "the final image of faith", "saffron flags, folded hands raised, the whole valley in light",
      "drone pull back and rise from 10 m to 120 m, 24 mm lens", P=PILGRIMS, W=CLEAR, L=GOLD, G=G_WARM, hero=True, v=(
        "sunrise light hits the snow peaks first, turning them gold.",
        "the light slides down onto the shikhara and the boulder; flags lift in the wind.",
        "the camera pulls back to show pilgrims raising folded hands, the valley in light.",
        "smooth drone pull back and rise",
        "the light moves naturally, flags and clothes move in the wind",
        "a conch, temple bells, rising music")),
])
B("మీరేమంటారు? అది యాదృచ్ఛికమా, లేక దైవ లీలా? మీ అభిప్రాయం కామెంట్‌లో చెప్పండి.",
  "Meeremantaaru? Adi yaadruchchikamaa, leka daiva leelaa? Mee abhipraayam comment lo cheppandi.", 6, [
    S("the boulder and the temple side by side in soft morning light, a pilgrim sitting quietly between them",
      "a calm moment of thought", "a rudraksha mala in his hands, mist on the peaks", "wide shot, 35 mm lens",
      P="an elderly Indian sadhu in saffron with a white beard, sitting cross-legged", W=CLEAR, L=SUN, G=G_WARM,
      motion="zoom_out"),
])
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
  "Prapancham daachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 6, [
    S("Kedarnath Temple at night under the Milky Way, snow peaks, a few oil lamps at the door", "a timeless "
      "closing image", "stars reflected in puddles, the boulder dark behind the temple", "static wide shot, "
      "20 mm lens", W="clear cold night", L="starlight and warm lamp glow", G=G_NIGHT, motion="zoom_out"),
])

board = {
    "topic": "Kedarnath 2013 flood: how one boulder (Bheem Shila) saved the temple",
    "angle": "the flood that split in two around a single rock, from the Pandava legend to the rescue",
    "title": "శివుడే ఆ రాయిని పంపాడా?! | The Boulder That Saved Kedarnath in 2013",
    "thumbnail_text": "శివుడే పంపాడా?",
    "thumbnail_visual": "a giant dark boulder behind the grey Kedarnath temple with a brown flood splitting around it, "
                        "a faint glowing trident silhouette of Shiva in the black storm clouds above, eerie light on "
                        "the rock, mysterious and suspicious mood, dramatic aerial",
    "thumbnail_variants": [
        {"text": "ఈ రాయి ఎక్కడి నుంచి వచ్చింది?",
         "visual": "close-up of the giant boulder smeared with sindoor and marigolds, the temple shikhara behind it, "
                   "a strange golden glow on the rock, dusk"},
        {"text": "6,054 మంది... కానీ గుడి?",
         "visual": "the intact grey temple standing alone in a destroyed valley of boulders and mud, storm clouds"},
    ],
    "description": [
        "రెండు వేల పదమూడు కేదార్‌నాథ్ వరదల్లో ఊరు మొత్తం కొట్టుకుపోయింది, కానీ ఆలయం మాత్రం నిలిచింది. పాండవుల "
        "కథ నుంచి చోరాబారి సరస్సు ఎలా పగిలిందో, వరద ఎలా దూసుకొచ్చిందో ఈ వీడియోలో చూడండి.",
        "భీమ శిల అనే ఒక పెద్ద బండరాయి వరదను ఎలా రెండు పాయలుగా చీల్చి ఆలయాన్ని కాపాడిందో, ఆ తర్వాత జరిగిన భారీ "
        "రెస్క్యూ ఆపరేషన్ గురించి తెలుసుకోండి.",
        "On 16-17 June 2013, extreme rain and the outburst of Chorabari Lake sent a flood of water and boulders through "
        "Kedarnath in Uttarakhand. The town was destroyed and 6,054 people died, but the ancient Kedarnath Temple "
        "survived: a large boulder, now called Bheem Shila, came to rest behind it and acted as a barrier. Includes "
        "the Panch Kedar legend and the rescue of more than 110,000 people.",
    ],
    "tags": ["Kedarnath", "Kedarnath flood 2013", "Bheem Shila", "Kedarnath temple", "Chorabari lake",
             "Uttarakhand flood", "Panch Kedar", "Telugu facts", "Telugu mystery", "temple mystery", "Shiva temple",
             "Char Dham", "Telugu documentary", "Kedarnath history", "Indian Army rescue"],
    "chapters": ["కేదార్‌నాథ్ అద్భుతం", "శివుడి ఆలయం", "యాత్ర, వర్షం", "భయంకర రాత్రి", "పగిలిన సరస్సు", "భీమ శిల",
                 "ఆ తర్వాత"],
    "sources": [
        {"title": "Kedarnath Temple - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kedarnath_Temple"},
        {"title": "2013 North India floods - Wikipedia", "url": "https://en.wikipedia.org/wiki/2013_North_India_floods"},
        {"title": "Chorabari Lake - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chorabari_Lake"},
        {"title": "Panch Kedar - Wikipedia", "url": "https://en.wikipedia.org/wiki/Panch_Kedar"},
    ],
    "music_mood": "temple",
    "characters": {},
    "beats": beats,
}
# ---------------------------------------------------------------- owner 2026-11-30: 20-25 clips per video
EXTRA_CLIP_BEATS = (19, 54)
_all = [sh for b in beats for sh in b.get("shots", []) if sh.get("clip")]
_hero = [sh for sh in _all if sh.get("hero")][:8]
for sh in _all:
    if sh.get("hero") and sh not in _hero:
        del sh["hero"]
_rest = [sh for sh in _all if sh not in _hero]
_keep = {id(sh) for sh in _hero} | {id(_rest[round(i * (len(_rest) - 1) / 14)]) for i in range(15)}
_dropped = {}
for sh in _all:
    if id(sh) not in _keep:
        _dropped[id(sh)] = sh.pop("clip")          # stays a detailed AI still
# owner 2026-12-16: at least 25 clips. Keep the 23 above unchanged (already made on the GPU) and restore
# the dropped clips closest to the middle of the two longest clip-free stretches.
_cand = [(bi, sh) for bi, b in enumerate(beats) for sh in b.get("shots", []) if id(sh) in _dropped]
for target in EXTRA_CLIP_BEATS:
    bi, sh = min(_cand, key=lambda c: abs(c[0] - target))
    sh["clip"] = _dropped.pop(id(sh))
    _cand = [c for c in _cand if c[1] is not sh]

# real photos (picked by eye from the contact sheets, cache/archive/*.sheet.jpg); no labels on them
REALS = [
    ("కథలోకి వెళ్లే ముందు", "Kedarnath Temple", 2), ("శివుడి పన్నెండు", "Kedarnath Temple", 1),
    ("కేదార్‌నాథ్ అంటే అర్థం", "Kedarnath valley", 4), ("ఆలయం లోపలి మొదటి", "Kedarnath Temple", 8),
    ("ఆది శంకరుల సమాధి", "Kedarnath Temple", 5), ("మూపురం కేదార్‌నాథ్‌లో", None, None),
    ("ఆ ఆరు నెలలు", "Omkareshwar Temple Ukhimath", 4), ("రెండు వేల పదమూడు జూన్‌లో", "Kedarnath Temple", 7),
    ("కొంతమంది నడిచి", "Gaurikund", 4), ("దారి మధ్యలో రాంబాడా", "Gaurikund", 1),
    ("ఎంత కష్టమైనా", "Kedarnath valley", 2), ("ఆలయం చుట్టూ హోటళ్లు", "Kedarnath valley", 3),
    ("ఊరి పక్కనే ప్రవహించే", "Gaurikund", 5), ("కొండల మీద నుంచి వందల", "Gaurikund", 7),
    ("కానీ అసలు భయం", "Kedarnath Temple", 6), ("అప్పటి నుంచి భక్తులు", "Kedarnath Temple", 3),
    ("వరద తగ్గాక చూస్తే", "Kedarnath", 8), ("కింద ఉన్న రాంబాడా", "Gaurikund", 3),
    ("వేల మంది కొండల్లో", "Kedarnath", 2), ("కేదార్‌నాథ్‌ను మళ్లీ నిర్మించే", "Kedarnath", 1),
    ("మరి ఆలయం ఎందుకు", "Kedarnath Temple", 2), ("ప్రపంచం దాచిన", "Kedarnath Temple", 6),
    ("మూపురం", None, None),
]
for prefix, q, pick in REALS:
    if not q:
        continue
    b = next(b for b in beats if b["narration"].startswith(prefix))
    if b.get("shots") and len(b["shots"]) < 3:
        b["shots"].append({"search": q, "pick": pick, "motion": "zoom_out"})
for b in beats:                  # no keyword label on a real photo; insets carry no caption
    for sh in b.get("shots", []):
        if sh.get("search"):
            sh.pop("label", None)

# shorts: the split story and the Bhima legend, each 35-50 s
idx = {b["narration"][:12]: i for i, b in enumerate(beats)}
split_from = next(i for i, b in enumerate(beats) if b["narration"].startswith("ఆ రాయి దొర్లుతూ"))
legend_from = next(i for i, b in enumerate(beats) if b["narration"].startswith("కానీ శివుడు"))
board["shorts"] = [
    {"from": split_from, "to": split_from + 5, "title": "వరదను చీల్చిన రాయి! | The rock that split the Kedarnath flood"},
    {"from": legend_from, "to": legend_from + 5, "title": "భీముడు పట్టుకున్న ఎద్దు! | The Kedarnath bull legend"},
]

out = Path(__file__).resolve().parents[1] / "boards" / f"{DAY}.json"
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
shots = [s for b in beats for s in b.get("shots", [])]
vids = [s for s in shots if s.get("clip")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out.name}: {len(beats)} beats, {words} words (~{words / 1.56 / 60:.1f} min), {len(shots)} shots "
      f"({sum(1 for s in shots if s.get('search'))} real photos), {len(vids)} clips "
      f"({sum(1 for s in vids if s.get('hero'))} hero)")
