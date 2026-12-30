"""Detailed image + clip prompts from structured shot fields (owner's rule, 2026-11-30: every prompt 10+ lines).

The storyboard writer (the Cloud Routine) fills a shot's `still` (and `clip` for animated shots) with short fields;
ytauto.writer expands them here into the 11-line still prompt and the 13-line motion prompt. One description feeds
both, so the still is always the clip's first frame. No model is called.
"""

from __future__ import annotations

STYLE_IMG = ("STYLE: photoreal cinematic film still, documentary reconstruction, 16:9, razor-sharp detail, real textures, "
             "well-exposed with readable shadow detail, the key subject clearly lit and fully visible.")
# 2026-12-23: 13 of 37 finished clips had drifted into another scene (a motorbike and power poles in Kailasa, a lander
# falling apart), all from prompts asking for three big changes in 3.5 s. Hence the ONE SCENE line (ids don't change).
STYLE_VID = ("STYLE: photoreal Indian documentary reconstruction, natural physics, 24 fps motion blur. ONE SCENE: the "
             "place, people and objects of the first frame stay the same to the end; one small slow movement; solid "
             "things keep their exact shape; nothing new enters.")
AVOID = ("pagoda roofs, South Indian gopurams on North Indian temples, Western or Central Asian clothes or hats, any "
         "text, logo or watermark, CGI or cartoon look, deformed faces, extra limbs, water flowing uphill, "
         "modern electric poles, wires, cars, signboards or concrete in a historic scene, underexposed muddy shadows")

# Clip ids hash the clip prompt. These are the boilerplate texts the first clips were hashed with: gpu_pull swaps the
# current STYLE_VID / AVOID back to them before hashing, so editing the two lines above (the improve loop does) never
# orphans clips already made. 2026-12-19: 702b3c9 added to AVOID and Ramappa's 10 made clips counted 0/10, holding its
# re-render for hours. NEVER EDIT THESE TWO: edit STYLE_VID / AVOID instead.
STYLE_VID_ID = "STYLE: photoreal Indian documentary reconstruction, natural physics, 24 fps motion blur."
AVOID_ID = ("pagoda roofs, South Indian gopurams on North Indian temples, Western or Central Asian clothes or hats, any "
            "text, logo or watermark, CGI or cartoon look, deformed faces, extra limbs, water flowing uphill")


_OLD_ERA = __import__("re").compile(
    r"\b(1[0-8]\d\d|19[0-4]\d)s?\b|\b\d{1,2}(st|nd|rd|th)[- ]century\b|\bcentury (BCE?|AD|CE)\b|\b(BCE?|AD)\b|"
    r"\b(ancient|medieval|mughal|vijayanagara|kakatiya|chola|maurya|gupta|british raj|colonial|victorian|vedic|"
    r"epic|mahabharata|ramayana|stone age|bronze age|king|queen|emperor|nizam|sultan|maharaja)\b", 2)  # 2 = IGNORECASE
PERIOD = ("modern clothes on people of the past: business suits, neckties, jeans, T-shirts, hoodies, sneakers, "
          "wristwatches, modern eyeglasses, zips, plastic, phones, pencils or ballpoint pens (use palm-leaf and a "
          "reed or quill stylus), spiky, gelled or fashion haircuts (use long tied hair or a topknot), corrugated "
          "metal or tin roofs, steel or glass structures")


def period_avoid(s: dict) -> str:
    """Extra AVOID for a shot set before ~1950 with people in it (critic T11, 2026-12-19: '1890s Paris' got modern
    business suits). Stills only: clip prompts are hashed into clip ids (see AVOID_ID), so they never change here."""
    people = str(s.get("people", "")).lower()
    if not people or people.startswith("no people") or "no people visible" in people:
        return ""
    text = " ".join(str(s.get(k, "")) for k in ("subject", "moment", "people", "setting", "details"))
    return f", {PERIOD}" if _OLD_ERA.search(text) else ""


_FOREIGN = __import__("re").compile(
    r"\b(africa|kenya|egypt|sahara|savann?ah|australia|america|texas|arizona|europe|paris|london|rome|greece|peru|mexico|"
    r"china|japan|russia|arctic|antarctic|moon|mars|space|ocean|underwater|nepal|tibet|cambodia|angkor|persia|iran)\w*\b", 2)
INDIA_LAND = ("African savanna look, flat-topped acacia trees, baobabs, palm-fringed tropical beach, European or American "
              "countryside, generic fantasy landscape")


def land_avoid(s: dict) -> str:
    """Critic T11 (kailasa, 2026-12-22): a Deccan beat got 'African savannah' background trees. Stills of an Indian
    setting get the foreign landscapes in AVOID plus a hint to name real local vegetation. Stills only (clip ids)."""
    text = " ".join(str(s.get(k, "")) for k in ("subject", "moment", "setting", "details"))
    if _FOREIGN.search(text) or not str(s.get("setting", "")).strip():
        return ""
    return f", {INDIA_LAND}"


# Planet K2-18b, 2026-12-30: the space telescope and a far star stood above Indian temple towers, because AVOID names
# temples and gopurams and this picture model draws what it reads. In space nothing of that is named. Stills only (clip ids).
_IN_SPACE = __import__("re").compile(r"\b(black|deep|outer|empty) space\b|\b(earth|lunar|mars) orbit\b|\bground of a small comet\b", 2)
AVOID_SPACE = "any text, logo or watermark, CGI or cartoon look, underexposed muddy shadows"
ONLY_SPACE = "FRAME: the subject alone, empty black sky behind it from edge to edge."


def in_space(s: dict) -> bool:
    return bool(_IN_SPACE.search(str(s.get("setting", ""))))


def still(s: dict) -> str:
    extra = (f", {s['avoid']}" if s.get("avoid") else "") + period_avoid(s) + land_avoid(s)
    space = in_space(s)
    return "\n".join([
        f"SUBJECT: {s['subject']}.",
        f"MOMENT: {s['moment']}.",
        f"PEOPLE: {s['people']}.",
        f"SETTING: {s['setting']}.",
        f"WEATHER: {s['weather']}.",
        f"LIGHT: {s['light']}.",
        f"CAMERA: {s['camera']}.",
        f"COLOUR GRADE: {s['grade']}.",
        f"DETAILS: {s['details']}." + (f" {ONLY_SPACE}" if space else ""),
        STYLE_IMG,
        f"AVOID: {AVOID_SPACE if space else AVOID}{extra}.",
    ])


def clip(s: dict, c: dict) -> str:
    extra = f", {s['avoid']}" if s.get("avoid") else ""
    return "\n".join([
        f"SHOT: {s['subject']} (a 3.5 s cinematic video clip).",
        f"0.0-1.0 s: {c['t0']}",
        f"1.0-2.5 s: {c['t1']}",
        f"2.5-3.5 s: {c['t2']}",
        f"PEOPLE: {s['people']}.",
        f"SETTING: {s['setting']}.",
        f"WEATHER: {s['weather']}.",
        f"LIGHT AND GRADE: {s['light']}; {s['grade']}.",
        f"CAMERA: {c['camera']}.",
        f"PHYSICS: {c['physics']}.",
        f"SOUND (mood): {c['sound']}.",
        STYLE_VID,
        f"AVOID: {AVOID}, morphing, buildings changing shape{extra}.",
    ])
