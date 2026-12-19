"""Detailed image + clip prompts from structured shot fields (owner's rule, 2026-11-30: every prompt 10+ lines).

The storyboard writer (the Cloud Routine) fills a shot's `still` (and `clip` for animated shots) with short fields;
ytauto.writer expands them here into the 11-line still prompt and the 13-line motion prompt. One description feeds
both, so the still is always the clip's first frame. No model is called.
"""

from __future__ import annotations

STYLE_IMG = ("STYLE: photoreal cinematic film still, documentary reconstruction, 16:9, razor-sharp detail, real textures, "
             "well-exposed with readable shadow detail, the key subject clearly lit and fully visible.")
STYLE_VID = "STYLE: photoreal Indian documentary reconstruction, natural physics, 24 fps motion blur."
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


def still(s: dict) -> str:
    extra = f", {s['avoid']}" if s.get("avoid") else ""
    return "\n".join([
        f"SUBJECT: {s['subject']}.",
        f"MOMENT: {s['moment']}.",
        f"PEOPLE: {s['people']}.",
        f"SETTING: {s['setting']}.",
        f"WEATHER: {s['weather']}.",
        f"LIGHT: {s['light']}.",
        f"CAMERA: {s['camera']}.",
        f"COLOUR GRADE: {s['grade']}.",
        f"DETAILS: {s['details']}.",
        STYLE_IMG,
        f"AVOID: {AVOID}{extra}.",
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
