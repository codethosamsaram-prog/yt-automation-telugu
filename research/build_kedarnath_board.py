"""Builds boards/<date>.json for the Kedarnath 2013 flood video (owner's subject, 2026-11-30).

Every `video: true` shot gets a 10+ line `video_prompt` (owner's rule): timed action, people, setting, weather, light,
camera, physics, sound, style, AVOID. The still `prompt` is the clip's first frame (made on the college A6000).
    python research/build_kedarnath_board.py 2026-11-30
"""
import json
import sys
from pathlib import Path

DAY = sys.argv[1] if len(sys.argv) > 1 else "2026-11-30"

TEMPLE = ("Kedarnath Temple: an ancient North Indian Nagara-style Hindu temple of huge evenly cut grey granite slabs, "
          "ONE tall pyramidal stone shikhara tower with a small golden kalash on top, a pillared front mandapa hall with a "
          "low sloped stone roof, a seated stone Nandi bull facing the door")
VALLEY = ("high Himalayan glacial valley of the Mandakini river at 3,583 m in Uttarakhand, India: steep grey moraine slopes, "
          "snow peaks of Kedarnath and Kedar Dome directly behind, around the temple small 2-3 storey concrete lodges, "
          "tin-roof dharamshalas and pilgrim shops with saffron flags")
PEOPLE = ("Indian Hindu pilgrims of all ages: men in white or cream dhoti-kurta with woollen shawls and tilak on the "
          "forehead, women in cotton sarees with sindoor and bindi, woollen shawls over the head, elderly couples, a few "
          "sadhus in saffron with rudraksha malas, cheap plastic raincoats in blue and red")
STYLE = "STYLE: photoreal Indian disaster-film documentary, natural physics, 24 fps motion blur."
AVOID = ("AVOID: pagoda roofs, gopurams, Western or Central Asian clothes or hats, cars, any text or logo, CGI look, "
         "morphing faces, extra limbs, water flowing uphill, the temple changing shape.")
TEMPLE_S = "grey granite Nagara temple, one tall pyramidal shikhara, pillared front hall, stone Nandi"
VALLEY_S = "Kedarnath valley, Uttarakhand, 3,583 m, moraine slopes, snow peaks, small lodges and tin-roof shops"
PEOPLE_S = "Indian pilgrims: men in dhoti-kurta, shawls, tilak; women in sarees, sindoor; sadhus in saffron"


def vp(shot, t0, t1, t2, people, setting, weather, light, camera, physics, sound, extra_avoid=""):
    """A detailed clip prompt, one fact per line (13 lines)."""
    return "\n".join([
        f"SHOT: {shot} (3.5 s image-to-video; the first frame is the still image, keep its composition).",
        f"0.0-1.0 s: {t0}",
        f"1.0-2.5 s: {t1}",
        f"2.5-3.5 s: {t2}",
        f"PEOPLE: {people}",
        f"SETTING: {setting}",
        f"WEATHER: {weather}",
        f"LIGHT AND GRADE: {light}",
        f"CAMERA: {camera}",
        f"PHYSICS: {physics}",
        f"SOUND (mood): {sound}",
        STYLE,
        AVOID + (f" Also avoid: {extra_avoid}." if extra_avoid else ""),
    ])


T = "the temple (" + TEMPLE_S + ")"
NIGHT_RAIN = "torrential diagonal monsoon rain, black clouds on the peaks, mist"
FLOOD = "a churning wall of thick brown mud-water with car-sized boulders, uprooted trees and tin sheets"
NOBODY = "no people visible"

beats = []


def beat(narr, roman, chapter, shots=None, scene=None, reveal=False, search="Kedarnath Temple", pick=2):
    b = {"narration": narr, "narration_roman": roman, "chapter": chapter, "search": search, "pick": pick,
         "visual": "", "visual_type": "ai_image"}
    if reveal:
        b["reveal"] = True
    if shots:
        b["shots"] = shots
    if scene:
        b["scene"] = scene
    b["visual"] = (shots[0]["prompt"][:120] if shots else f"{scene['type']} graphic: Kedarnath 2013 flood")
    beats.append(b)


def S(prompt, motion="zoom_in", video=None, hero=False, label="", inset=None):
    s = {"prompt": prompt, "motion": motion}
    if label:
        s["label"] = label
    if inset:
        s["inset"] = inset
    if video:
        s["video"] = True
        s["video_prompt"] = video
        if hero:
            s["hero"] = True
    return s


REAL = {"search": "Kedarnath Temple", "pick": 2, "label": "REAL PHOTO"}

# ---------------------------------------------------------------- 0 HOOK
beat("జూన్ పదిహేడు, రెండు వేల పదమూడు... ఒక కొండంత వరద కేదార్‌నాథ్ ఆలయం వైపు దూసుకొచ్చింది.",
     "June padihedu, rendu vela padamoodu... oka kondantha varada Kedarnath aalayam vaipu doosukochchindi.", 0, [
    S(f"wide aerial view of a narrow Himalayan valley at dawn, a gigantic wall of muddy brown floodwater and boulders "
      f"roaring down the valley straight toward a lone ancient grey stone Nagara temple with one tall pyramidal shikhara, "
      f"small lodges around it, snow peaks behind, rain, mist, dramatic grey-blue light", "zoom_in", hero=True,
      label="KEDARNATH 2013", video=vp(
        "drone shot of the 2013 Kedarnath flood racing toward the temple",
        f"{FLOOD} pours over the top of the valley 2 km above the town, foaming white at its edge.",
        "the wave front rolls fast down the valley floor toward the camera, swallowing the trekking path and the first "
        "tin-roof shops, spray exploding upward where boulders hit.",
        "the brown wall is now a few hundred metres behind the temple, the shikhara still standing calm and grey in the "
        "foreground, the town below it not yet hit.",
        NOBODY + " at this distance, only tiny moving dots of people far below",
        f"{T}; {VALLEY_S}",
        f"dawn after a night of {NIGHT_RAIN}",
        "cold grey-blue dawn light, desaturated, a faint warm glow on the temple stone, high contrast",
        "drone at 150 m, 24 mm lens, slow push forward and slight tilt down toward the temple, steady, no shake",
        "the water is heavy and thick with mud, it tumbles and rolls rather than splashes, boulders bounce inside it",
        "a deep continuous roar like thunder that never stops, rocks grinding",
        "a clean blue-water wave, a tsunami from the sea")),
    S(f"close-up of the grey granite shikhara of {TEMPLE}, rain streaming down the stones, dark storm sky", "zoom_out"),
])
beat("ఊరు మొత్తం కొట్టుకుపోయింది. కానీ వెయ్యి ఏళ్ల ఆ ఆలయం మాత్రం... చెక్కుచెదరలేదు.",
     "Ooru mottham kottukupoyindi. Kaani veyyi ella aa aalayam maatram... chekkuchedaraledu.", 0, [
    S(f"aftermath: a Himalayan town completely flattened into a field of grey boulders and mud, broken concrete and "
      f"twisted iron rods, and in the middle {TEMPLE} standing perfectly intact, mist, overcast", "zoom_out", hero=True,
      video=vp(
        "the morning after: the destroyed town and the one temple still standing",
        "mist drifts slowly across a flat sea of grey boulders and dried mud where the town used to be.",
        "the mist thins and reveals the grey granite temple standing whole in the centre, not one stone fallen, a "
        "saffron flag on its top still moving in the wind.",
        "thin streams of muddy water still trickle between the boulders around the temple base.",
        NOBODY,
        f"{T}; {VALLEY_S}, but every lodge and shop around it is flattened into rubble, snapped iron rods, crushed tin roofs",
        "overcast, light drizzle stopping, low cloud on the peaks",
        "soft flat grey light, muted colours, the saffron flag the only strong colour",
        "slow crane up and pull back from 3 m to 40 m height, 35 mm lens, very smooth",
        "nothing collapses, the scene is still except mist, water trickle and the flag",
        "silence, wind, dripping water, a distant crow",
        "dead bodies, gore")),
    S(f"low angle of {TEMPLE} rising above piles of mud and broken timber, a saffron flag fluttering on top", "zoom_in"),
])
beat("ఆలయాన్ని కాపాడింది ఒక పెద్ద బండరాయి. ఒక్క రాయి వరదను ఎలా ఆపింది... ఈ వీడియో చివర్లో తెలుస్తుంది.",
     "Aalayaanni kaapaadindi oka pedda bandaraayi. Okka raayi varadanu ela aapindi... ee video chivarlo telusthundi.", 0, [
    S(f"a single enormous rounded grey boulder, as big as a bus, sitting in mud directly behind {TEMPLE}, mist, "
      f"dramatic side light", "pan_right", label="ONE ROCK"),
    S("silhouette of the temple and the giant boulder at dusk, deep blue sky, rim light", "zoom_in"),
])
beat("వికీపీడియా కూడా ఇదే చెబుతోంది... ఒక పెద్ద రాయి ఆలయానికి అడ్డుగోడలా నిలిచింది.",
     "Wikipedia kooda ide chebuthondi... oka pedda raayi aalayaaniki addugodalaa nilichindi.", 0, scene={
    "type": "document", "fact": {
        "title": "Kedarnath Temple", "source": "Wikipedia, 'Kedarnath Temple' (CC BY-SA 4.0)",
        "headline": "A ROCK SAVED THE TEMPLE",
        "paragraphs": [
            "Kēdāranātha was the worst affected area during the 2013 flash floods in North India.",
            "The temple complex, surrounding areas, and Kēdāranātha town suffered extensive damage, but the temple "
            "structure did not suffer any major damage.",
            "A large rock among the debris acted as a barrier, protecting the temple from the flood."],
        "highlight": ["A large rock among the debris acted as a barrier, protecting the temple from the flood."]}})

# ---------------------------------------------------------------- 1 THE RAIN
beat("కానీ అసలు ఆ రోజు ఏం జరిగింది? ఈ కథ... ఒక రోజు ముందే, ఒక వర్షంతో మొదలైంది.",
     "Kaani asalu aa roju em jarigindi? Ee katha... oka roju munde, oka varshamtho modalaindi.", 1, [
    S(f"a crowded Kedarnath pilgrim town on a bright morning, {PEOPLE_S}, a woman ringing a big brass temple bell, "
      f"{TEMPLE_S} behind, dark clouds gathering on the snow peaks", "pan_left", video=vp(
        "the last normal morning in Kedarnath, June 2013",
        "pilgrims walk in a slow stream toward the temple door, a woman in a red saree rings the big brass bell.",
        "a family stops to fold hands and bow toward the shikhara; a sadhu in saffron blows a conch.",
        "dark clouds start rolling over the snow peaks behind the temple, the light dims slightly.",
        PEOPLE_S + "; faces calm and devoted, nobody is running",
        f"{T}; {VALLEY_S}; stone-paved path, marigold garlands, brass bells, incense smoke",
        "cool clear morning turning cloudy, a light breeze",
        "warm sunlight on the stone first, then a cold shadow from the clouds, rich saffron and marigold colours",
        "steady gimbal tracking shot moving left along the crowd at walking speed, 35 mm lens, eye level",
        "people walk at a normal pace, clothes and flags move in the breeze, smoke drifts sideways",
        "temple bells, conch, murmured 'Har Har Mahadev', footsteps",
        "people looking at the camera, modern selfie sticks")),
    S("close-up of an elderly Indian woman pilgrim in a cotton saree and woollen shawl, sindoor in her hair parting, "
      "folding her hands in prayer, eyes closed, temple bells blurred behind", "zoom_in"),
])
beat("జూన్ పదహారు... హిమాలయాల మీద ఆగకుండా కుండపోత వర్షం కురిసింది.",
     "June padahaaru... Himalayaala meeda aagakunda kundapotha varsham kurisindi.", 1, [
    S(f"black monsoon storm over a Himalayan temple valley, {NIGHT_RAIN}, lightning over snow peaks, {TEMPLE} small in "
      f"the valley", "zoom_in", label="JUNE 16", video=vp(
        "the cloudburst begins over Kedarnath",
        "a lightning bolt splits the black sky over the snow peaks and lights the whole valley for a moment.",
        "the rain becomes a solid grey curtain sweeping across the valley from left to right, swallowing the lights of "
        "the lodges one by one.",
        "streams of white water start pouring down every gully on the mountain sides.",
        NOBODY,
        f"{T} seen small from a high slope; {VALLEY}",
        f"evening, {NIGHT_RAIN}, wind bending the rain",
        "near darkness, cold blue-black, lightning flashes white, a few warm yellow windows in the lodges",
        "static wide shot on a tripod, 24 mm lens, very slow push in",
        "rain falls hard and diagonal, gullies fill with white water that flows DOWNHILL",
        "thunder rolling around the valley, roaring rain on tin roofs")),
    S("rainwater gushing down a stone-paved Himalayan pilgrim path like a river, night, yellow lamp light, splashes",
      "pan_right", video=vp(
        "the pilgrim path turns into a stream",
        "rainwater pours over the stone steps of the path like a small waterfall.",
        "a dropped marigold garland and a plastic slipper are carried away down the steps by the water.",
        "the water rises to ankle height and spreads into the doorway of a closed shop.",
        NOBODY,
        "stone-paved pilgrim path between shops with shutters half down, saffron cloth banners, Kedarnath town, night",
        NIGHT_RAIN,
        "warm yellow street lamp light on wet stone, deep blue shadows, reflections",
        "low camera 30 cm above the steps, 35 mm lens, slow push forward",
        "the water follows the steps downhill, garland and slipper float and turn naturally",
        "heavy rain, gurgling water")),
])
beat("ఆ సమయంలో కేదార్‌నాథ్‌లో... వేల మంది యాత్రికులు, దేశం నలుమూలల నుంచి వచ్చి ఉన్నారు.",
     "Aa samayamlo Kedarnath lo... vela mandi yaathrikulu, desham nalumoolala nunchi vachchi unnaaru.", 1, [
    S(f"inside a crowded tin-roof dharamshala at night in Kedarnath, {PEOPLE_S} sitting on mats wrapped in blankets, "
      f"rain hammering the roof, a kerosene lamp, worried faces", "pan_left", video=vp(
        "stranded pilgrims wait out the storm in a dharamshala",
        "rain hammers the tin roof; water drips through a crack into a steel tumbler.",
        "an old man looks up at the roof; a young mother pulls her sleeping child closer under a woollen blanket.",
        "the kerosene lamp flame flickers and dips as a gust shakes the door.",
        PEOPLE_S + "; tired, worried, whispering; a child asleep",
        "simple dharamshala hall with whitewashed walls, a Shiva calendar on the wall, bags and steel water bottles, "
        "plastic sheets, wet clothes hanging on a rope",
        "storm outside, rain sound only",
        "warm orange kerosene lamp light, deep shadows, faces half lit",
        "slow dolly sideways across the room at sitting height, 50 mm lens, shallow depth of field",
        "small natural movements only, the lamp flame flickers, drops fall straight down",
        "drumming rain on tin, a baby fussing, low prayer chant")),
    S("hundreds of colourful plastic raincoats of pilgrims crowded on a narrow Himalayan trek path in rain, ponies, "
      "seen from above", "zoom_out"),
])
beat("గౌరీకుండ్ నుంచి పదిహేడు కిలోమీటర్లు నడిస్తేనే... ఆ ఆలయం చేరుకోగలం.",
     "Gaurikund nunchi padihedu kilometerlu nadisthene... aa aalayam cherukogalam.", 1, scene={
    "type": "map", "map": {
        "pins": [{"lonlat": [79.0268, 30.6534], "label": "Gaurikund", "at": 0.5},
                 {"lonlat": [79.0669, 30.7339], "label": "Kedarnath", "at": 2.2}],
        "routes": [{"from": [79.0268, 30.6534], "to": [79.0669, 30.7339], "at": 1.0, "color": "#F59E0B",
                    "dashed": True}],
        "focus": [[78.99, 30.63], [79.10, 30.77]]}})
beat("ఆ రాత్రి... మొదటి వరద బురదతో సహా ఊళ్లోకి దూసుకొచ్చింది.",
     "Aa raathri... modati varada buradatho saha oollloki doosukochchindi.", 1, [
    S(f"night, a river of mud and rocks bursting between lodges into the Kedarnath town lanes, {NIGHT_RAIN}, "
      f"torch beams", "zoom_in", video=vp(
        "the first debris flow hits the town at night",
        "a surge of brown mud and stones bursts out of a side gully between two lodges.",
        "it floods the lane knee-deep in a second, pushing a wooden cart and plastic chairs along with it.",
        "torch beams from windows above swing wildly over the moving water.",
        "two pilgrim men in dhotis and shawls on a balcony shining torches, shouting, pulling each other back",
        "narrow lane of 2-3 storey concrete lodges with signboards blurred and unreadable, Kedarnath town",
        NIGHT_RAIN,
        "darkness lit only by white torch beams and a flickering tube light, brown water glinting",
        "handheld at street level, 28 mm lens, slight natural shake, slowly backing away from the surge",
        "the mud is thick, it carries objects and pushes them, it does not splash like clean water",
        "roar of water, rocks knocking, shouting voices",
        "readable signboards, English text")),
    S("pilgrims running up stone steps at night in rain carrying children and bags, panic, torch light", "pan_right",
      video=vp(
        "families run to higher ground",
        "a man in a white dhoti lifts a small girl onto his shoulders and starts running up the steps.",
        "behind him an older woman in a green saree is helped up by a young man, both soaked.",
        "they reach the top step as brown water swirls over the bottom steps behind them.",
        PEOPLE_S + "; frightened, urgent, helping each other",
        "steep stone steps between lodges in Kedarnath, wet iron railings, saffron flags",
        NIGHT_RAIN,
        "cold blue night, torch light and lightning flashes",
        "handheld following from behind and below, 35 mm lens, moving up the steps with them",
        "people run with real weight, wet clothes cling and swing, water rises slowly behind",
        "rain, heavy breathing, shouts of 'jaldi, jaldi', roar behind")),
])
beat("ఇళ్లు, హోటళ్లు, దుకాణాలు బురదలో మునిగాయి. చాలామంది ఆలయంలోకి పరుగెత్తారు.",
     "Illu, hotellu, dukaanaalu buradalo munigaayi. Chaalaamandi aalayamloki parugetthaaru.", 1, [
    S(f"pilgrims crowding into the stone doorway of {TEMPLE} at night to shelter, rain, oil lamps inside", "zoom_in",
      video=vp(
        "pilgrims take shelter inside the temple",
        "a crowd of soaked pilgrims pushes up the steps of the mandapa toward the open stone doorway.",
        "inside, oil lamps glow; people squeeze in shoulder to shoulder, an old priest waves them in.",
        "the doorway is packed; a last man helps a woman over the threshold as rain blows in.",
        PEOPLE_S + "; a temple priest of about 60 in a white dhoti, bare chest with a sacred thread, ash stripes on forehead",
        f"the front mandapa of {T}; the seated stone Nandi in front, wet steps",
        NIGHT_RAIN,
        "warm golden oil-lamp light from inside against cold blue rain outside",
        "slow push in from the Nandi toward the doorway, 35 mm lens, eye level",
        "the crowd moves as one, nobody floats or slides unnaturally",
        "rain, murmured prayers, a bell ringing fast")),
    S("brown floodwater swirling around the stone base of an ancient temple at night, lamp light", "pan_left"),
])

# ---------------------------------------------------------------- 2 THE LAKE
beat("కానీ అసలు ప్రమాదం ఇంకా రాలేదు... అది ఆలయం పైనే దాగి ఉంది.",
     "Kaani asalu pramaadam inka raaledu... adi aalayam paine daagi undi.", 2, [
    S("camera rising from behind the temple up the valley toward a glacier and a hidden lake in dark clouds, Himalaya, "
      "pre-dawn", "zoom_in", video=vp(
        "the camera rises from the temple to the hidden danger above",
        "start behind the temple shikhara in the dark rain.",
        "rise and fly up the narrow valley over boulders and a rushing stream toward the glacier.",
        "reveal a grey glacial lake trapped below the dirty glacier snout, full to the brim, wind ripples on it.",
        NOBODY,
        f"{T} at the start; then the narrow steep valley above Kedarnath, the Chorabari glacier covered in grey rock "
        "debris, a moraine ridge holding the lake",
        "pre-dawn, rain easing to drizzle, cloud lying low in the valley",
        "very dark blue-grey, ominous, the lake surface faintly reflecting the sky",
        "drone flying up the valley at 30 m height, 24 mm lens, smooth constant speed, ending on the lake",
        "water in the stream runs down toward the town, the lake is calm but brim full",
        "low wind, distant rumble, tense low drone",
        "a pretty turquoise tourist lake, sunshine")),
])
beat("ఆలయానికి రెండు కిలోమీటర్ల పైన... చోరాబారి అనే హిమానీనద సరస్సు ఉంది.",
     "Aalayaaniki rendu kilometerla paina... Chorabari ane himaaneenada sarassu undi.", 2, scene={
    "type": "map", "map": {
        "pins": [{"lonlat": [79.0669, 30.7339], "label": "Kedarnath", "at": 0.4},
                 {"lonlat": [79.0608, 30.7475], "label": "Chorabari Lake", "at": 1.8}],
        "routes": [{"from": [79.0608, 30.7475], "to": [79.0669, 30.7339], "at": 2.6, "color": "#EF4444"}],
        "focus": [[79.045, 30.725], [79.08, 30.755]]}})
beat("వర్షం, కరిగిన మంచు కలిసి... ఆ సరస్సు నీటిమట్టం ఏడు మీటర్లు పెరిగింది.",
     "Varsham, karigina manchu kalisi... aa sarassu neetimattam edu meterlu perigindi.", 2, [
    S("a grey glacial lake rising fast below a rock-covered glacier, waterfalls of meltwater and rain pouring into it "
      "from the slopes, storm, Himalaya", "zoom_in", label="+7 METRES", video=vp(
        "the glacial lake fills up",
        "dozens of thin white waterfalls of rain and meltwater pour off the rocky slopes into the lake.",
        "the water level visibly creeps up the stones of the moraine wall, swallowing a rock ledge.",
        "small waves slap against the top of the moraine; water starts seeping through it in thin jets.",
        NOBODY,
        "Chorabari glacial lake, 3,900 m, Kedarnath valley, Uttarakhand: a lake about 250 m long held by a grey "
        "rubble moraine ridge, dirty glacier snout behind, snow patches",
        "heavy rain, fog moving over the water",
        "dull grey-green water, cold grey light",
        "static wide shot at the moraine edge, 24 mm lens, slow push toward the wall",
        "the water rises slowly and steadily, seepage jets spray out of the moraine low down",
        "rain on water, many trickling waterfalls, a creak of shifting stones")),
    S("close-up of muddy water seeping and spurting through a wall of loose rocks and gravel", "zoom_in"),
])
beat("ఆ నీటిని ఆపింది ఒక్కటే... రాళ్లు, మట్టితో ఏర్పడిన ఒక సహజమైన గోడ.",
     "Aa neetini aapindi okkate... raallu, mattitho erpadina oka sahajamaina goda.", 2, [
    S("cross-section illustration-style but photoreal view of a glacial lake held back only by a loose wall of rocks "
      "and gravel (moraine), the valley and a temple far below, overcast", "pan_right"),
    S("a lone Indian scientist in a rain jacket and woollen cap watching the lake from a small tent camp, measuring "
      "pole in the water, worried", "zoom_in"),
])
beat("జూన్ పదిహేడు ఉదయం... ఒక హిమపాతం నేరుగా ఆ సరస్సులో కూలిపోయింది.",
     "June padihedu udayam... oka himapaatham neruga aa sarassulo koolipoyindi.", 2, [
    S("an avalanche of snow and rock crashing down a Himalayan slope into a grey glacial lake, huge white spray, "
      "early morning", "zoom_out", hero=True, label="JUNE 17", video=vp(
        "the avalanche falls into Chorabari lake",
        "high on the slope above the lake a slab of snow and rock breaks loose and starts sliding.",
        "the avalanche pours down the slope as a white-grey cloud and smashes into the lake.",
        "a huge wave rises across the lake and slams into the moraine wall, spray shooting 30 m high.",
        NOBODY,
        "Chorabari lake at 3,900 m below the glacier, steep snowy rock slopes above, moraine wall at the near end",
        "early morning, rain, low clouds, snow dust in the air",
        "cold blue-white morning light, white spray against dark grey rock",
        "static very wide shot from across the valley, 35 mm lens, slight camera shake when the wave hits",
        "the avalanche falls downhill with real weight, the wave travels across the lake toward the moraine",
        "a cracking boom, a roaring slide, a crash of water")),
])
beat("ఆ గోడ బద్దలైంది. ఐదు నుంచి పది నిమిషాల్లో... సరస్సు మొత్తం ఖాళీ అయిపోయింది.",
     "Aa goda baddalaindi. Aidu nunchi padi nimishaallo... sarassu mottham khaali aipoyindi.", 2, reveal=True, shots=[
    S("a glacial lake bursting through its rock dam, a massive torrent of brown water and boulders exploding out "
      "of a breach into a steep Himalayan valley", "zoom_in", hero=True, video=vp(
        "the moraine dam breaks (glacial lake outburst)",
        "a crack opens in the rock wall and a jet of brown water blasts out of it.",
        "the whole centre of the wall collapses; the lake pours through the breach as a giant torrent.",
        "the torrent tears boulders out of the valley sides and races down toward Kedarnath.",
        NOBODY,
        "the moraine wall of Chorabari lake, the steep narrow valley below it leading down to Kedarnath",
        "rain, spray, mist",
        "grey morning light, brown and white water, dark wet rock",
        "drone hovering beside the breach, 24 mm lens, then turning to follow the torrent downhill",
        "the lake level drops fast, water and rocks move downhill only, rocks roll and bounce inside the flow",
        "an explosive crack then a continuous deafening roar")),
    S("an empty muddy lake bed with a small stream left, boulders everywhere, mist", "zoom_out"),
])
beat("నీళ్లు, భారీ బండరాళ్లు, బురద... అన్నీ కలిసి కేదార్‌నాథ్ వైపు దూసుకెళ్లాయి.",
     "Neellu, bhaaree bandaraallu, burada... annee kalisi Kedarnath vaipu doosukellaayi.", 2, scene={
    "type": "checklist", "checklist": {"title": "వరదలో ఏమున్నాయి?", "items": [
        {"text": "నీళ్లు", "ok": True, "at": 0.6},
        {"text": "భారీ బండరాళ్లు", "ok": True, "at": 1.6},
        {"text": "బురద", "ok": True, "at": 2.8}]}})

# ---------------------------------------------------------------- 3 BHEEM SHILA
beat("కానీ అసలు ట్విస్ట్ ఇక్కడే... ఆ వరదతో పాటు ఒక పెద్ద బండరాయి దొర్లుకొచ్చింది.",
     "Kaani asalu twist ikkade... aa varadatho paatu oka pedda bandaraayi dorlukochchindi.", 3, [
    S("one gigantic rounded grey boulder, as big as a bus, tumbling down a Himalayan valley inside a torrent of brown "
      "floodwater and smaller rocks, spray", "pan_left", video=vp(
        "the giant boulder rolls down with the flood",
        "inside the brown torrent a single enormous rounded grey boulder lifts and turns over.",
        "it rolls heavily forward, crushing smaller rocks, water piling up and spraying over it.",
        "it keeps rolling toward the camera, slowing slightly on the flatter ground.",
        NOBODY,
        "the steep valley floor just above Kedarnath town, rubble, the first lodges visible below",
        "rain, spray, mud mist",
        "grey morning light, wet grey granite boulder shining, brown water",
        "low tracking shot moving alongside the boulder, 35 mm lens, slight shake",
        "the boulder is massive and heavy: it rolls slowly, never bounces lightly, water flows around it",
        "grinding rock, deep thuds, roaring water",
        "a boulder that floats or flies, a small rock")),
])
beat("ఆ రాయి దొర్లుతూ, దొర్లుతూ... సరిగ్గా ఆలయం వెనకాల వచ్చి ఆగిపోయింది.",
     "Aa raayi dorluthoo, dorluthoo... sariggaa aalayam venakaala vachchi aagipoyindi.", 3, reveal=True, shots=[
    S(f"a gigantic grey boulder coming to rest in mud a few metres directly behind {TEMPLE}, floodwater around, rain",
      "zoom_in", hero=True, label="BHEEM SHILA", video=vp(
        "the boulder stops right behind the temple",
        "the giant boulder rolls out of the brown flood toward the back wall of the temple.",
        "it slows, grinds into the mud and debris, and rocks to a stop a few metres behind the shikhara.",
        "it settles completely still; floodwater begins to pile up against its upstream side.",
        NOBODY,
        f"the back of {T}; {VALLEY}",
        "rain, mud mist",
        "grey morning light, wet grey stone of boulder and temple, brown water",
        "camera high behind the boulder looking down toward the temple, 28 mm lens, slow push in",
        "the boulder stops with real weight and does not bounce; the temple does not move at all",
        "a final heavy grinding thud, then roaring water",
        "the boulder touching or damaging the temple")),
])
beat("కొండంత వరద ఆ రాయిని బలంగా ఢీకొట్టి... రెండు పాయలుగా చీలిపోయింది!",
     "Kondantha varada aa raayini balamgaa dheekotti... rendu paayaluga cheelipoyindi!", 3, reveal=True, shots=[
    S(f"top-down aerial: a raging brown flood hitting a giant boulder behind {TEMPLE} and splitting into two separate "
      f"streams that rush past on either side of the temple, the temple dry in the middle", "zoom_out", hero=True,
      label="SPLIT IN TWO", video=vp(
        "the flood splits in two at the boulder (the key moment of the video)",
        f"{FLOOD} roars down from the top of the frame and crashes into the giant boulder behind the temple, a "
        "fountain of muddy spray shooting up.",
        "the flow is forced apart: one huge brown stream swerves LEFT of the temple, the other swerves RIGHT, both "
        "foaming and full of rocks and timber.",
        "the two streams race past both sides of the temple and rejoin below it; the temple stands in a dry wedge of "
        "calm behind the boulder, like an island.",
        NOBODY,
        f"{T}, seen from directly above, the boulder just upstream; lodges on both sides being smashed by the streams",
        "rain, spray, mist",
        "grey morning light, strong contrast between brown water and the grey temple roof",
        "drone looking straight down from 80 m, 24 mm lens, very slow rise and rotation",
        "water flows downhill from top to bottom of the frame and divides exactly at the boulder; it never flows over "
        "the temple; debris is carried along both streams",
        "thunderous roar, crashing timber",
        "water going over or through the temple, the temple moving")),
    S(f"ground level: a torrent of brown floodwater rushing past the side wall of {TEMPLE}, spray, debris", "pan_left",
      video=vp(
        "one arm of the split flood racing past the temple wall",
        "a fast brown stream rushes along the side of the temple, a few metres from its grey wall.",
        "a broken wooden door and a tin roof sheet are swept past in the current.",
        "spray hits the temple steps but the wall stands untouched.",
        NOBODY,
        f"side of {T}; smashed lodges on the far side of the stream",
        "rain, spray",
        "grey light, brown water, wet grey granite",
        "static camera at the temple corner, 24 mm lens, slight shake from the force",
        "water flows strongly in one direction, debris bobs and spins naturally",
        "roaring water, banging debris")),
])
beat("ఒక పాయ ఆలయానికి ఎడమ వైపు, ఇంకో పాయ కుడి వైపు దూసుకెళ్లాయి.",
     "Oka paaya aalayaaniki edama vaipu, inko paaya kudi vaipu doosukellaayi.", 3, [
    S(f"wide frontal view of {TEMPLE} with brown floodwater racing past on its left and right sides, lodges collapsing "
      f"on both sides, the temple untouched in the centre", "zoom_out", video=vp(
        "front view: the flood passes on both sides",
        "two brown streams pour past the left and right of the temple toward the camera.",
        "on the left a three-storey lodge leans and collapses into the water; on the right a row of shop roofs goes.",
        "the temple in the centre stays perfectly still and dry-topped, rain running off its shikhara.",
        NOBODY,
        f"front of {T}; {VALLEY}",
        "rain, spray, mist",
        "cold grey light, the temple slightly brighter in the centre",
        "static wide shot from a slope in front, 28 mm lens, slow push in",
        "buildings collapse with real weight and break apart; water only flows downhill",
        "roar, collapsing concrete")),
])
beat("చుట్టూ వరద, మధ్యలో ఉన్న ఆలయం మాత్రం... ఒక దీవిలా నిలబడిపోయింది.",
     "Chuttu varada, madhyalo unna aalayam maatram... oka deevilaa nilabadipoyindi.", 3, [
    S(f"aerial view of {TEMPLE} standing alone like an island in a sea of brown floodwater and debris, mist", "zoom_out",
      video=vp(
        "the temple stands like an island",
        "brown water swirls all around the temple, carrying debris.",
        "mist rolls across, partly hiding and then revealing the shikhara.",
        "the camera circles; the temple is the only standing structure in sight.",
        NOBODY,
        f"{T}; {VALLEY_S}, but flooded",
        "rain easing, mist",
        "grey-blue, a faint brighter patch of sky above the temple",
        "drone orbit at 60 m, 24 mm lens, slow and smooth",
        "water moves around the temple, never over it",
        "wind, flowing water, a low choir-like hum")),
])
beat("లోపల బురద చేరింది, కానీ ఆలయంలోని శివలింగానికి... ఎలాంటి నష్టం జరగలేదు.",
     "Lopala burada cherindi, kaani aalayamloni Shivalingaaniki... elaanti nashtam jaragaledu.", 3, [
    S("inside a dark ancient Himalayan stone temple sanctum, a rough natural rock Shiva lingam (not carved, "
      "three-sided boulder shape) covered with marigold flowers and a brass lamp, mud on the floor around it",
      "zoom_in", video=vp(
        "the sanctum after the flood: the lingam unharmed",
        "darkness; a single brass oil lamp flickers beside the rough rock lingam.",
        "the light slowly grows, revealing mud and water on the stone floor around the base.",
        "a drop of water falls from the ceiling onto the lingam; the flowers on it are still in place.",
        "a priest's hand in the corner of frame (about 60, a rudraksha bracelet) placing a fresh bilva leaf",
        "the inner sanctum of Kedarnath: dark grey stone walls, low ceiling, the self-formed rough triangular rock "
        "lingam, brass bells",
        "inside, still air, damp",
        "warm golden lamp light only, deep blacks",
        "very slow push in at lingam height, 50 mm lens",
        "the flame flickers gently, the drop falls straight down",
        "a single bell, soft 'Om Namah Shivaya'",
        "a smooth carved lingam, marble, bright lights")),
])
beat("అందుకే భక్తులు ఆ రాయిని ప్రేమగా... 'భీమ శిల' అని పిలుస్తారు.",
     "Anduke bhakthulu aa raayini premaga... 'Bheema Shila' ani pilusthaaru.", 3, [
    S(f"today: the giant grey boulder behind {TEMPLE} smeared with red sindoor and marigold garlands, Indian pilgrims "
      f"touching it and praying, sunny morning, snow peaks", "zoom_in", inset=REAL, video=vp(
        "Bheem Shila today, worshipped by pilgrims",
        "a woman pilgrim in a yellow saree presses her palms on the boulder and bows her head.",
        "a man in a white kurta with tilak ties a red thread on a crack in the rock; marigolds hang over it.",
        "the camera rises to show the temple shikhara right in front of the rock in sunlight.",
        PEOPLE_S + "; peaceful and devoted",
        f"{T} rebuilt surroundings, stone-paved plaza; the boulder smeared with orange sindoor",
        "clear sunny morning, blue sky, snow on the peaks",
        "bright warm sunlight, vivid saffron and orange, deep blue sky",
        "slow crane up from the hands on the rock to the shikhara, 35 mm lens",
        "people move calmly, marigolds sway",
        "temple bells, birds, chanting")),
])

# ---------------------------------------------------------------- 4 AFTERMATH
beat("కానీ చుట్టూ ఉన్న ఊరు మాత్రం... పూర్తిగా తుడిచిపెట్టుకుపోయింది.",
     "Kaani chuttu unna ooru maatram... poorthigaa thudichipettukupoyindi.", 4, [
    S("aftermath: Kedarnath valley buried under grey boulders and mud, broken buildings half buried, Indian soldiers "
      "in olive uniforms searching the rubble, overcast", "pan_right", video=vp(
        "the destroyed town",
        "soldiers in olive-green Indian Army uniforms climb carefully over boulders and broken concrete.",
        "one lifts a crushed tin sheet and looks under it; another signals with his hand.",
        "the camera reveals the whole valley floor covered in rubble to the snow line.",
        "Indian Army soldiers, NDRF rescuers in orange, ropes and helmets, tired and careful",
        f"{VALLEY_S}, now buried: half-buried lodges, snapped iron rods, boulders everywhere",
        "overcast, light drizzle",
        "flat grey light, desaturated, muddy browns",
        "slow lateral dolly right on a rubble ridge, 28 mm lens",
        "people move carefully over unstable ground, nothing explodes",
        "wind, distant helicopter, quiet voices",
        "bodies, gore, foreign uniforms")),
])
beat("కింద ఉన్న రాంబాడా అనే ఊరు అయితే... మ్యాప్ మీద నుంచే పూర్తిగా మాయమైపోయింది.",
     "Kinda unna Rambada ane ooru aithe... map meeda nunche poorthigaa maayamaipoyindi.", 4, [
    S("split comparison: a lively Himalayan trek market village with tin-roof shops by a river, versus the same spot "
      "as an empty riverbed of boulders", "pan_left", video=vp(
        "Rambada: there, and then gone",
        "a small trek market village of tin-roof shops and tea stalls on a riverbank, ponies tied, people walking.",
        "a brown flood fills the frame from the left and sweeps across the village.",
        "the water drains away leaving only a wide empty riverbed of boulders, no building left.",
        "pilgrims and pony men in woollen caps and shawls (first part only)",
        "Rambada, a halt on the Gaurikund-Kedarnath trek, Mandakini river gorge, steep green slopes",
        "first cloudy, then heavy rain, then grey mist",
        "natural muted colours, then grey",
        "static wide shot across the river, 35 mm lens, no camera move",
        "the flood moves downstream with the river; after it the riverbed is wider",
        "river roar")),
])
beat("ఆరు వేల మందికి పైగా... ఆ వరదలో ప్రాణాలు కోల్పోయారు.",
     "Aaru vela mandiki paiga... aa varadalo praanaalu kolpoyaaru.", 4, [
    S("thousands of small clay diyas burning in rows on stone ghat steps by a Himalayan river at dusk, a memorial, "
      "marigold petals, mist", "zoom_out", label="6,054", video=vp(
        "a memorial of lamps for the dead",
        "rows of small clay oil lamps flicker on wet stone steps by the river.",
        "a woman's hands in a white saree place one more lamp and fold together in prayer.",
        "the camera rises to show thousands of lamps fading into the mist along the river.",
        "a grieving Indian woman of about 50 in a white saree with her head covered (hands and back only)",
        "stone ghat steps by the Mandakini river, mountains in mist",
        "dusk, still, light mist",
        "warm orange lamp glow against deep blue dusk",
        "slow crane up and back, 35 mm lens",
        "flames flicker gently, petals float downstream",
        "river, soft bells, quiet",
        "bodies, crying faces in close-up")),
])
beat("ఆర్మీ, ఎయిర్ ఫోర్స్ కలిసి... లక్షా పది వేల మందికి పైగా ప్రజలను కాపాడాయి.",
     "Army, Air Force kalisi... laksha padi vela mandiki paiga prajalanu kaapaadaayi.", 4, [
    S("an Indian Air Force Mi-17 helicopter landing on a muddy Himalayan helipad in fog, soldiers helping elderly "
      "Indian pilgrims aboard, rotor wash", "zoom_in", hero=True, label="1,10,000+", video=vp(
        "the rescue: Indian Air Force Mi-17 lifts pilgrims out",
        "an olive-grey Indian Air Force Mi-17 helicopter descends out of fog onto a muddy helipad, rotor wash flattening "
        "puddles.",
        "Indian Army soldiers run forward, carrying an elderly woman in a saree on a chair, guiding a line of pilgrims.",
        "the helicopter lifts off with pilgrims waving from the open door; a soldier salutes.",
        "Indian Army soldiers in olive uniforms and IAF crew in flight suits; exhausted Indian pilgrims in dhotis, "
        "sarees and shawls, an old man in a woollen cap",
        "a muddy clearing used as a helipad in the Kedarnath valley, rubble around, mountains in fog",
        "fog, drizzle, wind from the rotor",
        "grey-white foggy light, olive and saffron colours",
        "handheld from the ground at the edge of the pad, 28 mm lens, shaking with rotor wash",
        "the helicopter moves slowly and heavily, rotor blur, clothes whipping in the wind",
        "loud rotor thump, shouting",
        "American or foreign helicopters or uniforms, numbers or text on the helicopter")),
    S("Indian soldiers forming a human chain across a raging mountain river, helping pilgrims cross on a rope", "pan_right",
      video=vp(
        "soldiers make a human chain across the river",
        "soldiers in olive uniforms stand waist-deep in a fast brown river, arms locked.",
        "a pilgrim man in a dhoti, holding a rope, is passed hand to hand across.",
        "he reaches the bank and is pulled up; the next pilgrim starts.",
        "Indian Army and ITBP soldiers with helmets; pilgrims in dhotis and sarees with shawls",
        "a river gorge below Kedarnath, a rope tied between rocks",
        "drizzle",
        "grey daylight, brown water",
        "static wide shot from the bank, 35 mm lens",
        "the current pushes hard against the soldiers' legs, everyone braces",
        "rushing river, shouts of encouragement")),
])
beat("జూన్ ఇరవై ఐదున, ఆ ప్రయత్నంలో ఒక హెలికాప్టర్ కూలి... ఇరవై మంది వీరులు అమరులయ్యారు.",
     "June iravai aiduna, aa prayathnamlo oka helicopter kooli... iravai mandi veerulu amarulayyaaru.", 4, [
    S("twenty Indian military caps and folded tricolour flags in a row on a stone platform in the mountains at dawn, "
      "a single lamp, a memorial, respectful", "zoom_in"),
])

# ---------------------------------------------------------------- 5 ENDING
beat("మరి ఆలయం ఎందుకు నిలిచింది? ఒకటి, ఆ రాయి. రెండు, దాని బలమైన రాతి నిర్మాణం.",
     "Mari aalayam enduku nilichindi? Okati, aa raayi. Rendu, daani balamaina raathi nirmaanam.", 5, [
    S(f"close-up of the huge thick grey granite slabs of {TEMPLE} fitted tightly together, rain, texture", "pan_left",
      video=vp(
        "the strength of the temple's stone",
        "the camera glides along the wall: huge thick grey granite slabs fitted tightly with no gaps.",
        "rain water runs down the joints between the stones.",
        "the camera tilts up the wall to the base of the shikhara.",
        NOBODY,
        f"the wall of {T}; ancient carvings worn smooth",
        "light rain",
        "soft grey light, the stone texture sharp, wet shine",
        "slow slider move along the wall then tilt up, 50 mm lens, close",
        "only water moves",
        "rain, a low drone")),
    S("the giant boulder and the temple seen together from the side, mist, strong backlight", "zoom_out"),
])
beat("కానీ ఆ రాయి సరిగ్గా అక్కడే ఎందుకు ఆగింది? దానికి జవాబు... ఎవరి దగ్గరా లేదు.",
     "Kaani aa raayi sariggaa akkade enduku aagindi? Daaniki javaabu... evari daggaraa ledu.", 5, [
    S(f"the giant grey boulder behind {TEMPLE} at dusk, deep blue sky, first stars, mist, a single oil lamp on the "
      f"rock", "zoom_in", video=vp(
        "the open question: why exactly there?",
        "dusk; a single oil lamp flickers on top of the boulder.",
        "mist rolls slowly between the boulder and the temple behind it.",
        "the first stars appear above the shikhara as the sky deepens.",
        NOBODY,
        f"the back of {T} with the boulder a few metres behind it; snow peaks",
        "calm, clear dusk, light mist",
        "deep blue dusk with a warm lamp glow, the temple rim-lit",
        "very slow push in toward the lamp, 50 mm lens",
        "only mist, flame and stars move",
        "wind, a distant bell, silence")),
])
beat("సైన్స్ దాన్ని ఒక యాదృచ్ఛికం అంటుంది. కానీ భక్తులు మాత్రం... అది ఆ శివుడి లీల అంటారు.",
     "Science daanni oka yaadruchchikam antundi. Kaani bhakthulu maatram... adi aa Shivudi leela antaaru.", 5, reveal=True, shots=[
    S(f"{TEMPLE} glowing golden at sunrise under snow peaks, the giant boulder behind it, pilgrims below with folded "
      f"hands, saffron flags, epic", "zoom_out", hero=True, video=vp(
        "final shot: the temple at sunrise",
        "sunrise light hits the snow peaks first, turning them gold.",
        "the gold light slides down onto the shikhara and the boulder; saffron flags lift in the wind.",
        "the camera pulls back and up to show pilgrims below raising folded hands, the whole valley in light.",
        PEOPLE_S + "; seen small, devoted",
        f"{T}; {VALLEY_S}, rebuilt, peaceful",
        "clear dawn, a few clouds lit pink",
        "golden hour, warm gold on stone, cool blue shadows, hopeful",
        "drone pull back and rise from 10 m to 120 m, 24 mm lens, smooth",
        "the light moves naturally; flags and clothes move in the wind",
        "a single conch, temple bells, rising music")),
])
beat("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం... సబ్‌స్క్రైబ్ చేసుకోండి.",
     "Prapancham daachina ilaanti asalu nijaala kosam... subscribe chesukondi.", 5, [
    S(f"{TEMPLE} at night under the Milky Way, snow peaks, a few lit oil lamps at the door", "zoom_out"),
])

board = {
    "topic": "Kedarnath 2013 flood: how one boulder (Bheem Shila) saved the temple",
    "angle": "the flood that split in two around a single rock",
    "title": "వరదను చీల్చిన ఒక్క రాయి! | How a Boulder Saved Kedarnath in 2013",
    "thumbnail_text": "ఆలయాన్ని కాపాడిన రాయి!",
    "thumbnail_visual": "a brown flood splitting into two streams around a giant boulder, the grey Kedarnath temple dry in "
                        "the middle, aerial, dramatic",
    "thumbnail_variants": [
        {"text": "6,054 మంది... కానీ ఆలయం?",
         "visual": "the intact grey temple standing alone in a destroyed valley of boulders and mud"},
        {"text": "ఈ రాయి వెనుక రహస్యం?",
         "visual": "close-up of the giant boulder smeared with sindoor and marigolds, the temple shikhara behind it"},
    ],
    "description": [
        "రెండు వేల పదమూడు కేదార్‌నాథ్ వరదల్లో ఊరు మొత్తం కొట్టుకుపోయింది, కానీ ఆలయం మాత్రం నిలిచింది. "
        "చోరాబారి సరస్సు ఎలా పగిలింది, వరద ఎలా దూసుకొచ్చిందో ఈ వీడియోలో చూడండి.",
        "భీమ శిల అనే ఒక పెద్ద బండరాయి వరదను ఎలా రెండు పాయలుగా చీల్చి ఆలయాన్ని కాపాడిందో తెలుసుకోండి.",
        "On 16-17 June 2013, extreme rain and the outburst of Chorabari Lake sent a flood of water and boulders through "
        "Kedarnath in Uttarakhand. The town was destroyed and more than 6,000 people died, but the ancient Kedarnath "
        "Temple survived: a large boulder (Bheem Shila) came to rest behind it and acted as a barrier.",
    ],
    "tags": ["Kedarnath", "Kedarnath flood 2013", "Bheem Shila", "Kedarnath temple", "Chorabari lake",
             "Uttarakhand flood", "Telugu facts", "Telugu mystery", "temple mystery", "Shiva temple",
             "Char Dham", "Telugu documentary"],
    "chapters": ["కేదార్‌నాథ్ అద్భుతం", "కుండపోత వర్షం", "పగిలిన సరస్సు", "భీమ శిల", "ఆ తర్వాత", "ఎందుకు నిలిచింది?"],
    "sources": [
        {"title": "Kedarnath Temple - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kedarnath_Temple"},
        {"title": "2013 North India floods - Wikipedia", "url": "https://en.wikipedia.org/wiki/2013_North_India_floods"},
        {"title": "Chorabari Lake - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chorabari_Lake"},
    ],
    "music_mood": "temple",
    "characters": {},
    "shorts": [
        {"from": 14, "to": 21, "title": "వరదను చీల్చిన రాయి! | The rock that split the Kedarnath flood"},
        {"from": 0, "to": 3, "title": "ఊరు పోయింది, ఆలయం నిలిచింది! | Kedarnath 2013"},
    ],
    "beats": beats,
}

out = Path(__file__).resolve().parents[1] / "boards" / f"{DAY}.json"
out.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
vids = [s for b in beats for s in b.get("shots", []) if s.get("video")]
words = sum(len(b["narration"].split()) for b in beats)
print(f"{out}: {len(beats)} beats, {words} Telugu words, {sum(len(b.get('shots', [])) for b in beats)} shots, "
      f"{len(vids)} clips ({sum(1 for s in vids if s.get('hero'))} hero), longest video_prompt "
      f"{max(len(s['video_prompt']) for s in vids)} chars, shortest {min(len(s['video_prompt']) for s in vids)}")
