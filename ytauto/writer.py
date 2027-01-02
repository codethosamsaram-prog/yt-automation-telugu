"""Storyboard contract between Stage 1 (Claude writes output/storyboard.json) and Stage 2 (this pipeline).

No model is called here. This module only defines the schema, validates a storyboard against it,
repairs harmless things (repeated motions, duplicate tags, backwards chapters) and refuses the rest
with a precise message Claude can act on.

    python -m ytauto.writer output/storyboard.json              # validate (exit 1 + reasons on failure)
    python -m ytauto.writer output/storyboard.json --minutes 1.5
    python -m ytauto.writer --schema                            # print the JSON schema
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator, model_validator

from . import runlog, settings

Motion = Literal["zoom_in", "zoom_out", "pan_left", "pan_right"]
VisualType = Literal["archive", "ai_video", "ai_image", "stock_video"]
SceneType = Literal["map", "document", "checklist", "split"]
MOTIONS: list[str] = ["zoom_in", "zoom_out", "pan_left", "pan_right"]


class Still(BaseModel):
    """Structured still-image description; ytauto.prompts expands it into the 11-line prompt (owner's rule 2026-11-30)."""
    subject: str = Field(min_length=15, max_length=300, description="What we see, e.g. 'a raging flood hitting a giant "
                         "boulder behind Kedarnath Temple and splitting into two streams'.")
    moment: str = Field(min_length=10, max_length=250, description="The exact instant the narration describes.")
    people: str = Field(min_length=5, max_length=500, description="Age, face, Indian clothing (dhoti, saree, tilak, "
                        "sindoor, uniforms), or 'no people visible'.")
    setting: str = Field(min_length=15, max_length=500, description="Place, region, architecture (name the style: "
                         "'North Indian Nagara stone temple'), era.")
    weather: str = Field(min_length=5, max_length=150)
    light: str = Field(min_length=5, max_length=150)
    camera: str = Field(min_length=5, max_length=150, description="Angle, distance, lens, composition.")
    grade: str = Field(min_length=5, max_length=150, description="Colour grade / mood.")
    details: str = Field(min_length=10, max_length=300, description="Textures, props, small things that sell realism.")
    avoid: str = Field(default="", max_length=200, description="Extra things to avoid for THIS shot.")


class Clip(BaseModel):
    """How the still moves (3.5 s); with `still` it becomes the 13-line `video_prompt`."""
    t0: str = Field(min_length=10, max_length=300, description="0.0-1.0 s: what happens first.")
    t1: str = Field(min_length=10, max_length=300, description="1.0-2.5 s: the main action, EXACTLY what the narration "
                    "says ('the flood hits the boulder and splits LEFT and RIGHT of the temple').")
    t2: str = Field(min_length=10, max_length=300, description="2.5-3.5 s: how it ends.")
    camera: str = Field(min_length=5, max_length=150, description="Camera move.")
    physics: str = Field(min_length=10, max_length=250, description="How things move (heavy things move heavily, water "
                         "flows downhill).")
    sound: str = Field(min_length=5, max_length=150, description="Sound mood.")


class Inset(BaseModel):
    search: str = Field(min_length=2, max_length=80, description="Archive photo search for the real evidence picture.")
    pick: int | None = Field(default=None, ge=1, le=12)
    label: str = Field(default="", max_length=32, description="Small caption under the inset, e.g. 'REAL PHOTO, 1966'.")


class Shot(BaseModel):
    prompt: str = Field(default="", max_length=2000, description=(
        "STILL IMAGE prompt, 10+ lines (owner's rule 2026-11-30): SUBJECT, MOMENT, PEOPLE (age, Indian clothing), SETTING, "
        "WEATHER, LIGHT, CAMERA (lens, angle, composition), COLOUR GRADE, DETAILS, STYLE, AVOID. "
        "English AI scene prompt showing what the words SAY: subject + action + setting + era + camera + light. "
        "Reference recurring characters as @id. No text in the image. Leave empty for a real photo (search)."))
    search: str = Field(default="", max_length=250, description="REAL archive photo for this shot instead of AI "
                        "(pick the number from the contact sheet). Use real photos for real people, places, objects.")
    pick: int | None = Field(default=None, ge=1, le=12)
    sources: list[str] | None = Field(default=None, description=(
        "Optional: only these photo sources, e.g. ['wikimedia']. Use it when the photos were checked by eye there: museum "
        "sites answer a space or science search with unrelated art."))
    footage: str = Field(default="", max_length=80, description=(
        "REAL VIDEO for this shot (owner 2026-12-19): a free-licensed clip from Wikimedia Commons / Pixabay "
        "found by this English query (`python -m ytauto.footage \"<query>\"` lists them). Needs 'search' too: the photo "
        "used if no footage is found. Real places and everyday Indian life only, never a person the story is about."))
    footage_pick: int | None = Field(default=None, ge=1, le=20, description="Number from the footage list.")
    motion: Motion = "zoom_in"
    label: str = Field(default="", max_length=26, description="Optional BIG keyword on screen, 1-3 UPPERCASE words.")
    label_te: str = Field(default="", max_length=30, description=(
        "Optional Telugu meaning shown small under the English label (owner 2026-12-19: important words in English, "
        "some with the Telugu meaning, some English only), e.g. label 'HIT LIST' + label_te 'చంపాల్సిన వాళ్ల జాబితా'."))
    cue: str = Field(default="", max_length=30, description=(
        "Optional, 2nd/3rd shot of a beat: the Telugu word in this beat's narration that this shot SHOWS; the cut "
        "lands 0.2 s before that word is spoken (B-Script, CHI 2019: experts start b-roll on the word it illustrates). "
        "Use the word as written in 'narration' (a prefix is fine: 'రథం' matches 'రథంలా')."))
    quote: str = Field(default="", max_length=80, description="Optional on-screen quote card (a real, sourced quote).")
    inset: Inset | None = Field(default=None, description="Optional real archive photo that pops in as evidence.")
    video: bool = Field(default=False, description=(
        "Hero clip: animate this shot's AI image into a real video clip (ytauto/clips.py). 25+ per video, owner 2026-12-16 (the Kaggle "
        "GPU makes them all; the free cloud GPUs only make the 'hero' ones). Falls back to the animated photo."))
    still: Still | None = Field(default=None, description="PREFERRED over a hand-written 'prompt': structured fields "
                                "that become the detailed 11-line still prompt.")
    clip: Clip | None = Field(default=None, description="Makes this shot a video clip (sets video: true) and becomes the "
                              "13-line video_prompt. 25+ per video (owner 2026-12-16).")
    video_prompt: str = Field(default="", max_length=2000, description=(
        "REQUIRED on every video: true shot. The MOTION prompt for the clip model, 10+ lines in English: what moves "
        "and how over the 3-5 s (the exact physical action the narration describes), each person's age/face/Indian "
        "clothing, setting + architecture, weather, light, colour grade, camera + lens + camera move, sound, style, "
        "and an AVOID line. Use @id for characters. The still image is the clip's first frame."))
    negative: str = Field(default="", max_length=400, description="Optional extra things the clip must avoid.")
    clip_from: Literal["text", "still", "photo"] = Field(default="text", description=(
        "How the college GPU starts the clip (owner 2026-12-13). 'text' = from the motion prompt only (big action: "
        "floods, crowds, battles). 'still' = image+text: the AI still is made first and the clip starts on it (exact "
        "place, recurring @characters, objects that must look right). 'photo' = image+text from a REAL archive photo "
        "(give 'search' + 'pick' + 'still' + 'clip'; places and objects only, NEVER a photo of a real person)."))
    hero: bool = Field(default=False, description=(
        "Top-priority clip (with video: true): the 6-8 most important (hook, biggest reveals, ending). Only these "
        "are animated when the college GPU is offline."))

    @field_validator("prompt", "label", "label_te", "cue", "quote", "search", "negative")
    @classmethod
    def _squash(cls, v: str) -> str:
        return re.sub(r"\s+", " ", v).strip()

    @model_validator(mode="after")
    def _one_source(self) -> "Shot":
        from . import prompts
        if self.clip_from == "photo":        # a real photo is the first frame: 'still' only describes it for the clip
            if not (self.search and self.clip and self.still):
                raise ValueError("clip_from 'photo' needs 'search' (+ 'pick'), 'still' and 'clip'")
            self.prompt = ""
        elif self.still and not self.prompt:   # structured fields -> detailed prompts
            self.prompt = prompts.still(self.still.model_dump())
        if self.clip:
            if not self.still:
                raise ValueError("'clip' needs 'still' (the clip's first frame)")
            self.video = True
            if not self.video_prompt:
                self.video_prompt = prompts.clip(self.still.model_dump(), self.clip.model_dump())
        if self.clip_from != "text" and not self.video:
            raise ValueError(f"clip_from '{self.clip_from}' is only for clip shots (give 'clip')")
        if self.footage and (self.video or self.prompt or not self.search):
            raise ValueError("a 'footage' shot needs 'search' (its fallback photo) and no prompt/still/clip")
        if not (self.prompt or self.search):
            raise ValueError("a shot needs 'prompt' (AI scene) or 'search' (real photo)")
        if self.prompt and self.search:
            raise ValueError("a shot takes 'prompt' OR 'search', not both")
        if self.prompt and len(self.prompt) < 10:
            raise ValueError("prompt too short")
        return self


class Beat(BaseModel):
    narration: str = Field(min_length=3, description="Spoken line in the channel language (6-10 s).")
    narration_roman: str = Field(default="", max_length=400, description=(
        "The same line in English letters (Telugu words, e.g. 'Kaani veyyi ella naati aa aalayam...') for the human "
        "narrator to read in the recorder. Display only; the take is matched to `narration`."))
    visual_type: VisualType = Field(default="archive", description=(
        "archive: a real photo from Wikimedia/NASA/Openverse found with `search` (motion engine default); "
        "ai_image/ai_video: FLUX/Wan (quota-limited); stock_video: b-roll."))
    visual: str = Field(min_length=10, max_length=700,
                        description="English prompt: a cinematic documentary shot of exactly what the line says. No text/logos.")
    search: str = Field(default="", max_length=80, description="2-4 English keywords for stock video / photo search.")
    motion: Motion = "zoom_in"
    chapter: int = Field(default=0, ge=0)
    callout: str = Field(default="", max_length=28,
                         description="Optional on-screen stat/hook card, e.g. 'మాక్ 3.2' or '32 విమానాలు'. 6-10 per video.")
    callout_sub: str = Field(default="", max_length=40, description="Optional small second line under the callout.")
    reveal: bool = Field(default=False, description="True on the 2-4 biggest reveals: adds a bass hit.")
    # ---- motion engine (engine="motion") ----
    badge: str = Field(default="", max_length=32,
                       description="2-4 word UPPERCASE English anchor pill for viewers on mute, e.g. 'OUTRUN THE MISSILE'.")
    pick: int | None = Field(default=None, ge=1, le=12,
                             description="Which archive candidate to use (the number on the contact sheet); default best.")
    era: Literal["modern", "archival"] = Field(default="modern", description="archival: grain, flicker, sepia, shutter SFX.")
    scene: dict | None = Field(default=None, description=(
        "Instead of a photo: {'type': 'map'|'document'|'checklist'|'split', ...spec} (see CLAUDE.md, Motion scenes)."))
    shots: list[Shot] = Field(default_factory=list, max_length=3, description=(
        "AI-scene-first: 1-3 cinematic AI shots that split this beat's narration evenly. `search` stays the "
        "archive fallback when the free image quota is used up."))

    cta: bool = Field(default=False, description="The mid-video request; added by `python -m ytauto.cta <board>`, not by hand.")
    seed_beat: int | None = Field(default=None, ge=0, description="Set by ytauto.cta: the beat number clip ids are hashed from.")

    @field_validator("scene")
    @classmethod
    def _scene(cls, v: dict | None) -> dict | None:
        if v is not None and v.get("type") not in ("map", "document", "checklist", "split"):
            raise ValueError("scene.type must be map, document, checklist or split")
        if v is not None and v["type"] not in v and not (v["type"] == "document" and "fact" in v):
            raise ValueError(f"scene needs a '{v['type']}' object" + (" or 'fact'" if v["type"] == "document" else ""))
        return v

    @field_validator("narration", "visual", "search", "callout", "callout_sub")
    @classmethod
    def _squash(cls, v: str) -> str:
        return re.sub(r"\s+", " ", v).strip()


# A Short is seen by strangers: 47% swiped ours away (YouTube Studio, 2026-12-23), and many were cut to open mid-story on
# "this stone...", "the other two...", "now let's go back to...", "there, some lingas..."
VAGUE_START = re.compile(r"(?:ఈ(?! రోజు)|ఆ|ఆమె|ఆయన|అతను|వాళ్ళు|అది|ఇది|అదే|మిగతా|సరే|ఇప్పుడు|అప్పుడే|తర్వాత|ఆ తర్వాత|ఇక్కడే|రెండో|అందులో|అంటే|అక్కడ|అప్పుడు|కానీ|అయితే|ఇంకో|ఇంకోసారి|ఈసారి)"
                         r"(?=[\s,.])")


# a Short whose first sentence is only a date ("Seventh century.") hides its hook behind it
DATE_START = re.compile(r"^[^.!?]*(?<![\u0c00-\u0c7f])(?:శతాబ్దం|జనవరి|ఫిబ్రవరి|మార్చి|ఏప్రిల్|మే|జూన్|జులై|జూలై|ఆగస్ట్|సెప్టెంబర్|అక్టోబర్|నవంబర్|డిసెంబర్|"
                        r"ఎయిటీన్|నైంటీన్|ట్వంటీ|ట్వెంటీ|రెండు వేల|వందల)(?=[\s,.])[^.!?]*[.]")


# How many people stayed instead of swiping, by the Short's first words (9 Shorts, ~1,000+ showings each, 2026-12-24):
# 63% "ISRO called. Called again. No answer came." / 61% "This rock is light. It floats on lava like cream." against
# 53% "OK, but they had to test on moon soil..." / 50% "Now see the real magic in these wheels..."
SHORT_OPENING = "the first sentence is 8 words or fewer and something HAPPENS in it; names, dates and places come after"


# "I will tell you at the end of the video": true in the full video, a broken promise in a Short cut from it (3 of 205 on 2 Jan 2027)
_PROMISE = re.compile(r"(?:చివర్లో|చివరి?లో)\s+(?:మీకే\s+)?(?:చెప్తా|చెబుతా|చూద్దాం|తెలుస్తుంది)|చివరి? వరకూ చూడండి")


def promise_beats(lines: list[str], a: int, z: int) -> list[int]:
    """Beats of a Short that promise an answer at the end of the video."""
    return [i for i in range(a, z + 1) if _PROMISE.search(lines[i])]


def extra_short_problems(lines: list[str], a: int, z: int) -> list[str]:
    """What is wrong with an extra Short (beats a-z): cut off before its last lines, or a first line no stranger can follow."""
    first, n, out = lines[a].strip(), sum(len(x.split()) for x in lines[a:z + 1]), []
    if n > 112:
        out.append(f"is about {n // 2} s long: it stops at 59 s, before its last lines; keep it under 110 words and end on the payoff")
    head = DATE_START.match(first)
    if head and len(head.group().split()) <= 5:
        out.append(f"opens on a date: \"{first[:60]}\"; say what happened first, the date after it")
    if VAGUE_START.match(first):
        out.append(f"opens on a line a stranger can't follow: \"{first[:60]}\"; name the person, place or thing, or start on another beat")
    if "?" not in lines[z]:   # 2026-12-31: 60 of the waiting extra Shorts ended on a finished line, only `shorts` were checked
        out.append(f"ends on a finished line: add a short open question to beat {z} (voice and caption) that the next beats answer")
    if late := promise_beats(lines, a, z):
        out.append(f"promises an answer \"at the end\" in beat {late}, which the Short never gives: make that line a plain question")
    return out


def shared_short_beats(shorts: list[dict], more: list[dict]) -> list[str]:
    """Extra Shorts that tell lines another Short of the video already tells (2026-12-30: three of them in two waiting scripts)."""
    out, seen = [], {i: f"shorts[{k}]" for k, sp in enumerate(shorts) for i in range(sp["from"], sp["to"] + 1)}
    for k, sp in enumerate(more):
        both = [i for i in range(sp["from"], sp["to"] + 1) if i in seen]
        if both:
            out.append(f"more_shorts[{k}] repeats beats {both[0]}-{both[-1]} of {seen[both[0]]}: give it lines of its own")
        seen.update({i: f"more_shorts[{k}]" for i in range(sp["from"], sp["to"] + 1) if i not in seen})
    return out


class ShortSpec(BaseModel):
    from_beat: int = Field(alias="from", ge=0)
    to_beat: int = Field(alias="to", ge=0)
    title: str = Field(min_length=5, max_length=95)
    comment: str = Field(default="", max_length=300, description="One Telugu question about THIS Short; the channel posts it under it.")

    model_config = {"populate_by_name": True}


class ThumbVariant(BaseModel):
    text: str = Field(min_length=2, max_length=40)
    visual: str = Field(min_length=10, max_length=700)


class ThumbPhoto(BaseModel):
    search: str = Field(min_length=3, description="Archive search (python -m pipeline.archive).")
    title_has: str = Field(min_length=3, description="Part of the chosen photo's exact title; no match = no card.")
    caption: str = Field(min_length=3, max_length=24, description="ENGLISH, only what the photo really shows.")


class ThumbDesign(BaseModel):
    """The owner-approved thumbnail (2026-12-22, ytauto/thumb_v3.py)."""
    # keep few_words, layout, scene_only, scene_photo, scene_seed: validate() dumps the board for the render, and
    # until 2026-12-31 these were silently lost there (the samples, made from the raw file, showed them)
    model_config = {"extra": "allow"}
    subject: str = Field(min_length=60, max_length=900, description=(
        "ONE huge close-up on the left (statue head, creature, skull, cobra, object), whole inside the frame with empty "
        "space around it, plain dark background. A real photograph in ordinary light, natural colours, no magic glow (CLAUDE.md rule 7, LEARNED). "
        "No shocked human faces, never a real person's likeness."))
    subject_style: Literal["photo", "creature", "figure"] = "photo"
    scene: str = Field(min_length=60, max_length=900, description="The real place as a realistic photo in ordinary light (no glow, beams or fire), a temple clearly recognisable, wide, open sky on the right.")
    big: list[tuple[str, Literal["white", "yellow"]]] = Field(min_length=1, max_length=3, description=(
        "The place's / hero's NAME in English, up to ~18 letters: [['KAILASA','white'],[' TEMPLE','yellow']]. "
        "A temple video: a short hook instead, another kind each time (400-YEAR CURSE, WHOSE SHADOW?, DO NOT OPEN), real age only."))
    label: str = Field(min_length=4, max_length=40, description="The curiosity question (Telugu, English words welcome), ends in ? (or a proud ! line, owner 2026-12-23)")
    tag: str = Field(default="", max_length=28, description="Yellow tag: place | century.")
    chips: list[tuple[str, str]] = Field(min_length=1, max_length=2, description="[[number, 'WORDS']], each proven by `claims`.")
    photos: list[ThumbPhoto] = Field(min_length=1, max_length=2, description="Real evidence photos.")
    glow: tuple[int, int, int] = (130, 180, 215)

    @model_validator(mode="after")
    def _fits(self) -> "ThumbDesign":
        if not self.label.rstrip().endswith(("?", "!")):
            raise ValueError("label must end in '?' or '!'")
        if sum(len(t) for t, _ in self.big) > 20:
            raise ValueError("big: at most 20 letters in all")
        if any(len(n) + len(t) > 28 for n, t in self.chips):
            raise ValueError("chips: number + words at most 28 letters")
        return self


class Source(BaseModel):
    title: str
    url: str


# ---- Proof rules (owner 2026-12-01: "search for strong proofs") -------------------------------------------
# LEAD-only sites never count as proof (follow their citations to the original instead).
WEAK_DOMAINS = ("wikipedia.org", "wikiwand.com", "blogspot.", "wordpress.", "medium.com", "quora.com", "reddit.com",
                "youtube.com", "youtu.be", "facebook.com", "instagram.com", "pinterest.", "twitter.com",
                "speakingtree.in", "templepurohit.com", "astrology", "astrosage", "tripadvisor.", "holidify.com",
                "thrillophilia.com", "scoopwhoop.com", "storypick.com", "boldsky.com", "zeenews", "aninews")
# STRONG = primary or scholarly: government/heritage bodies, museums, universities, journals, scholarly books,
# critical-edition texts, encyclopaedias with named experts.
STRONG_DOMAINS = ("unesco.org", "asi.nic.in", ".gov", ".gov.in", ".nic.in", ".edu", ".ac.in", ".ac.uk", ".ac.jp",
                  "britannica.com", "doi.org", "jstor.org", "ncbi.nlm.nih.gov", "nature.com", "science.org",
                  "springer.com", "tandfonline.com", "cambridge.org", "oup.com", "academic.oup.com",
                  "sciencedirect.com", "wiley.com", "archive.org", "books.google.", "sacred-texts.com",
                  "bori.ac.in", "britishmuseum.org", "metmuseum.org", "louvre.fr", "salarjungmuseum.in",
                  "nationalmuseumindia.gov.in", "indianmuseumkolkata.org", "vam.ac.uk", "si.edu", "loc.gov",
                  "worldhistory.org", "smithsonianmag.com", "nationalgeographic.com", "time.com", "content.time.com",
                  "imf.org", "worldbank.org", "forbes.com", "bloomberg.com", "britishlibrary", "bl.uk",
                  "rbi.org.in")   # Reserve Bank of India: the official issuer (banknote designs, monetary facts)
# MEDIUM = reputed news; counts as an independent second source, never as the strong one.
MEDIUM_DOMAINS = ("thehindu.com", "bbc.com", "bbc.co.uk", "indianexpress.com", "hindustantimes.com", "reuters.com",
                  "apnews.com", "theguardian.com", "nytimes.com", "economictimes", "livemint.com", "deccanherald.com",
                  "downtoearth.org.in", "scroll.in", "thewire.in", "frontline.thehindu.com", "theprint.in")


def source_tier(url: str) -> str:
    host = re.sub(r"^https?://(www\.)?", "", url.strip().lower()).split("/")[0]
    full = url.lower()
    if host == "x.com" or any(w in host for w in WEAK_DOMAINS):
        return "weak"
    if any(host.endswith(d.lstrip(".")) or d in host or (d.startswith("books.google") and d in full)
           for d in STRONG_DOMAINS):
        return "strong"
    if any(d in host for d in MEDIUM_DOMAINS):
        return "medium"
    return "other"


def _domain(url: str) -> str:
    host = re.sub(r"^https?://(www\.)?", "", url.strip().lower()).split("/")[0]
    return ".".join(host.split(".")[-2:])


class Claim(BaseModel):
    claim: str = Field(min_length=10, description="One checkable statement in English, as the video says it.")
    beats: list[int] = Field(min_length=1, description="Beat indexes where the narration says it.")
    status: Literal["fact", "legend", "disputed", "debunked"] = Field(description=(
        "fact = proven; legend = a belief/story (narration must say 'legend says' / 'they believe'); "
        "disputed = experts disagree (narration says so); debunked = popular myth the video corrects."))
    sources: list[str] = Field(min_length=1, description="URLs that PROVE it (for a legend: that document the legend).")
    quote: str = Field(default="", max_length=400, description="The exact sentence from the strongest source.")


class Storyboard(BaseModel):
    topic: str = Field(min_length=3, description="Short English topic name; checked against logs/history.json.")
    angle: str = ""
    remake: bool = Field(default=False, description="An old private video written again for the new voice (owner 2026-12-25): "
                         "its topic may stand in logs/history.json and it reuses its made clips.")
    pick_of: str = Field(default="", description="The owner's pick this script was written for, '<day>:<id>' as `python -m ytauto.picks open` prints it.")
    title: str = Field(min_length=10, max_length=100, description="'<Telugu hook!> | <English title>'")
    category: str = Field(default="", description="Topic mix id; also picks the YouTube playlist (it was lost here until "
                          "2026-12-23, so every video landed in History).")
    search_te: str = Field(default="", max_length=60, description="What Telugu people type into Google for this story: the name + "
                           "one word, e.g. 'గండికోట చరిత్ర, రహస్యం'. Title of the story's page on our website (ytauto/site.py)")
    title_b: str = Field(default="", max_length=100, description=(
        "Second title, tried once when few people click (ytauto/analytics.py): the same true story from another angle, "
        "with the words people type in YouTube search in the English half, e.g. '... | Barbarik Story in Telugu'."))
    thumbnail_text: str = Field(min_length=2, max_length=40, description=(
        "2-5 Telugu words: 'small setup|HUGE PAYOFF' (e.g. 'ఆ గుడి కింద|ఏముంది?'); without '|' the last 1-2 words are "
        "the big red payoff line."))
    thumbnail_visual: str = Field(min_length=10, max_length=700, description=(
        "The thumbnail's OWN AI image (not a video frame): the single most shocking moment, bright and saturated, "
        "subject huge in the upper two thirds, Indian faces showing shock/awe when people fit the story; if a pointer "
        "is used, say where the key detail sits (e.g. 'the glowing crack at the right-centre')."))
    thumbnail_design: ThumbDesign | None = Field(default=None, description=(
        "REQUIRED for every new board (owner 2026-12-22): the thumbnail. thumbnail_text/_visual are only the fallback."))
    thumbnail_pos: Literal["bottom", "top"] = Field(default="bottom", description="Where the text goes.")
    thumbnail_pointer: dict | None = Field(default=None, description=(
        "Optional red circle + arrow on the detail: {'x': 0-1, 'y': 0-1, 'r': 0.05-0.15} (fractions of the frame). "
        "Only where thumbnail_visual places that detail."))
    thumbnail_badge: str = Field(default="", max_length=24, description="Optional small top-left badge, e.g. "
                                 "'నిజమైన కథ' or 'డాక్యుమెంటరీ'.")
    description: list[str] = Field(min_length=3, max_length=3, description="3 keyword-rich paragraphs.")
    tags: list[str] = Field(min_length=10, max_length=20)
    chapters: list[str] = Field(min_length=4, max_length=8, description="Chapter titles; chapter 0 is the hook.")
    sources: list[Source] = Field(min_length=1, description="Where the facts came from (Wikipedia URLs etc.).")
    claims: list[Claim] = Field(default_factory=list, description=(
        "PROOF TABLE: every number, date, name, record, 'first/largest/richest' and mystery in the narration, each "
        "with its proof URLs. See CLAUDE.md 'PROOF RULES'."))
    music: str = Field(default="auto", description="Leave it out: every video gets its own music (ytauto/music.py). A track id "
                                                  "from assets/music/library.json forces the home theme.")
    characters: dict[str, str | dict] = Field(default_factory=dict, description=(
        "Recurring people/places, {id: fixed English look} or {id: {'look': ..., 'photo': {'search', 'pick'}}}. "
        "People: a look string (the same generated face is kept). Real places/objects: add a public-domain archive "
        "'photo' so every shot is drawn from the real thing. Use @id in shot prompts."))

    @field_validator("characters")
    @classmethod
    def _chars(cls, v: dict) -> dict:
        for k, spec in v.items():
            if isinstance(spec, dict) and not (isinstance(spec.get("look"), str) and
                                               (not spec.get("photo") or spec["photo"].get("search"))):
                raise ValueError(f"characters.{k}: needs 'look' (and 'photo': {{'search', 'pick'}} if given)")
        return v
    shorts: list[ShortSpec] = Field(default_factory=list, max_length=4, description=(
        "4 Shorts cut from the finished video (owner 2026-12-16: Shorts-first growth, one goes public per day): "
        "{from, to (beat indexes, inclusive), title}. 35-50 s each, a self-contained mini-story that opens on its own "
        "hook and ends on a cliffhanger the full video pays off. Its FIRST line must make sense to a stranger: a named "
        "person, a question or something happening, never 'this/that/then/the other two'. The first sentence is 8 words or "
        "fewer and something HAPPENS in it ('ISRO called. Called again. No answer.' kept the most viewers). "
        "ONE quest and ONE question from first line to last (will it answer? who found it?): never an explanation, a list of "
        "dates, or a last line about another subject. Missing ones are auto-cut around reveal beats."))
    comment: str = Field("", max_length=500, description=(
        "Optional: ONE Telugu question the channel posts under the video when it goes public (owner 2026-12-16), "
        "about this video's open mystery, so viewers answer in the comments."))
    thumbnail_variants: list[ThumbVariant] = Field(default_factory=list, max_length=3, description=(
        "2 alternative thumbnails (different angles) swapped in after 48 h if the click-through rate is low."))
    beats: list[Beat]


def limits(minutes: float | None = None) -> dict[str, tuple[int, int]]:
    """Targets from config.json, scaled when a shorter test video is requested."""
    sc = settings.CFG["script"]
    f = (minutes or sc["minutes"]) / sc["minutes"]
    out = {}
    for key in ("words", "beats", "ai_video", "ai_image", "stock_video", "clips", "hero"):
        lo, hi = sc[key][settings.LANG if settings.LANG in sc[key] else "en"] if isinstance(sc[key], dict) else sc[key]
        out[key] = (round(lo * f), max(1, round(hi * f)))
    out["beats"] = (max(4, out["beats"][0]), max(5, out["beats"][1]))
    return out


def validate(raw: dict, minutes: float | None = None, check_history: bool = True) -> dict:
    """Return the cleaned storyboard dict, or raise ValueError listing every problem."""
    try:
        sb = Storyboard.model_validate(raw)
    except ValidationError as exc:
        raise ValueError("schema: " + "; ".join(f"{'.'.join(map(str, e['loc']))}: {e['msg']}"
                                                for e in exc.errors()[:15])) from None
    lim = limits(minutes)
    problems: list[str] = []
    words = sum(len(b.narration.split()) for b in sb.beats)
    counts = {t: sum(b.visual_type == t for b in sb.beats) for t in ("ai_video", "ai_image", "stock_video")}
    if not lim["words"][0] <= words <= lim["words"][1]:
        problems.append(f"{words} narration words, need {lim['words'][0]}-{lim['words'][1]}")
    if not lim["beats"][0] <= len(sb.beats) <= lim["beats"][1]:
        problems.append(f"{len(sb.beats)} beats, need {lim['beats'][0]}-{lim['beats'][1]}")
    if counts["ai_video"] > lim["ai_video"][1]:
        problems.append(f"{counts['ai_video']} ai_video beats, max {lim['ai_video'][1]} (they are slow free GPU jobs)")
    if sb.beats[0].visual_type == "stock_video":
        problems.append("beat 0 is the hook: make it ai_video or ai_image, not stock_video")
    for i, b in enumerate(sb.beats):
        for sh in b.shots:
            for cid in re.findall(r"@([a-z0-9_]+)", sh.prompt):
                if cid not in sb.characters:
                    problems.append(f"beat {i}: shot uses @{cid} but 'characters' has no '{cid}'")
        if b.shots and b.scene:
            problems.append(f"beat {i}: give either 'shots' or 'scene', not both")
        for sh in b.shots:
            if sh.video and not sh.prompt and sh.clip_from != "photo":
                problems.append(f"beat {i}: 'video': true needs an AI 'prompt' shot, or clip_from 'photo' to animate "
                                "the real photo")
            if sh.clip_from == "photo" and not sh.pick:
                problems.append(f"beat {i}: clip_from 'photo' needs 'pick' (look at the contact sheet)")
    shots = [sh for b in sb.beats for sh in b.shots]
    n_clip, n_hero = sum(sh.video for sh in shots), sum(sh.video and sh.hero for sh in shots)
    lo, hi = lim["clips"]
    if not lo <= n_clip <= hi:
        problems.append(f"{n_clip} video clips, need {lo}-{hi} (owner's rule 2026-12-18 evening: only 5-10 per video, focus on editing)")
    if n_clip and not min(lim["hero"][0], n_clip) <= n_hero <= lim["hero"][1]:
        problems.append(f"{n_hero} hero clips, need {lim['hero'][0]}-{lim['hero'][1]}")
    for i, b in enumerate(sb.beats):
        for sh in b.shots:
            if sh.prompt and sh.prompt.count(":") < 8 and len(sh.prompt) < 500:
                problems.append(f"beat {i}: AI shot prompt is too short; give 'still' fields (10+ line prompt)")
            if sh.video and len(sh.video_prompt) < 500:
                problems.append(f"beat {i}: clip shot needs 'clip' fields (10+ line video_prompt)")
    for k, sp in enumerate(sb.shorts):
        if not sp.from_beat <= sp.to_beat < len(sb.beats):
            problems.append(f"shorts[{k}]: beats {sp.from_beat}-{sp.to_beat} are out of range")
    if max(b.chapter for b in sb.beats) >= len(sb.chapters):
        problems.append("a beat points at a chapter index that doesn't exist")
    problems += proof_problems(sb, minutes)
    if check_history and not sb.remake:
        done = {_norm(h.get("topic", "")) for h in runlog.history() if "failed" not in str(h.get("status", ""))}   # upload_failed (e.g. YouTube upload limit) = not made yet
        if _norm(sb.topic) in done:
            problems.append(f"topic '{sb.topic}' is already in logs/history.json")
    if problems:
        raise ValueError("; ".join(problems))

    board = sb.model_dump(by_alias=True)
    prev, last_ch = None, 0
    for b in board["beats"]:
        if b["motion"] == prev:
            b["motion"] = MOTIONS[(MOTIONS.index(prev) + 3) % len(MOTIONS)]
        prev = b["motion"]
        b["chapter"] = max(b["chapter"], last_ch)  # chapters only move forward
        last_ch = b["chapter"]
    seen, tags = set(), []
    for t in board["tags"]:
        t = re.sub(r"[<>\"]", "", t).strip()[:60]
        if t and t.lower() not in seen:
            seen.add(t.lower())
            tags.append(t)
    board["tags"] = tags[:15]
    board["est_words"] = words
    board["warnings"] = pacing_problems(sb) + ([f"{words} words lands under 10:30 with the Kiran voice (render 15, "
                                                "2026-12-18: 969 words = 8.3 min); write 1,300+"] if words < 1300 else [])
    board["visual_counts"] = counts
    classic = settings.CFG.get("engine", "motion") == "classic"  # the AI-visual mix only matters there
    board["warnings"] += [f"{t}: {counts[t]} beats (target {lim[t][0]}-{lim[t][1]})"
                         for t in ("ai_video", "ai_image", "stock_video")
                         if classic and not lim[t][0] <= counts[t] <= lim[t][1]]
    for i, b in enumerate(board["beats"]):  # spoken style: short sentences
        for sent in re.split(r"[.!?…]+", b["narration"]):
            if len(sent.split()) > 13:
                board["warnings"].append(f"beat {i}: a {len(sent.split())}-word sentence; keep sentences to 7-11 words")
    if "telugu" not in board["title"].lower():   # people search "<name> telugu" (2026-12-23)
        board["warnings"].append('title: put the word "Telugu" in its English half, that is how people search')
    board["warnings"] += spoken_problems([b["narration"] for b in board["beats"]])
    # the thumbnail question must belong to the title's hook (critic T12, gandikota 2026-12-30: "ఎలా పడింది?" over a title about
    # statues that do not melt = 4/10 "completely mismatches"). Warning only; shares a Telugu word stem with the title's Telugu half.
    td = board.get("thumbnail_design")
    if td:
        stop = {"ఎలా", "ఏంటి", "ఎందుకు", "నిజంగా", "అసలు", "కూడా", "అంటే"}
        stems = lambda t: {w[:4] for w in re.findall(r"[\u0C00-\u0C7F]+", t) if len(w) >= 4 and w not in stop}
        lab = td.label if hasattr(td, "label") else td.get("label", "")
        if stems(lab) and not stems(lab) & stems(board["title"].split("|")[0]):
            board["warnings"].append(f"thumbnail label {lab!r} shares no word with the title's hook: the picture must ask the same "
                                     "question the title asks (critic T12 rated a mismatch 4/10)")
    if td and board.get("category") == "temple":
        few = getattr(td, "few_words", None) if not isinstance(td, dict) else td.get("few_words")
        if not few:
            board["warnings"].append('thumbnail_design: a temple video gets "few_words": true (owner\'s yes 2026-12-31)')
    # "టైమ్ ప్రకారం" sounds like "according to the time": a board citing TIME must say "టైమ్ మేగజైన్" (2026-12-29)
    if any("time.com/" in s for c in board.get("claims") or [] for s in c.get("sources") or []):
        bare = [i for i, b in enumerate(board["beats"])
                if re.search(r"టైమ్ (?!మేగజైన్)(?:\S+ ){0,5}?(?:ప్రకారం|రాసింది)", b["narration"])]
        if bare:
            board["warnings"].append(f'beats {bare}: TIME the magazine is heard as "the time": say "టైమ్ మేగజైన్"')
    if len(leak := opening_leaks([b["narration"] for b in board["beats"]])) >= 2:
        board["warnings"].append(f"beats {leak}: directions, dates, dynasties or talk about sources in the first 90 s, where "
                                 "Konark lost half its viewers; keep the story moving there and tell those later")
    if sign := opening_signposts([b["narration"] for b in board["beats"]]):
        board["warnings"].append(f'beats {sign}: "first let us go / look" in the first 90 s; turn it into a clue or a question')
    if talk := opening_source_talk([b["narration"] for b in board["beats"]]):
        board["warnings"].append(f"beats {talk}: spoken talk about the source in the first 35 s, where viewers leave fastest; tell the "
                                 "next moment of the story there and name the source later")
    thinned = thin_labels(board["beats"])   # critic T9 (render 2026-12-19: 44% labelled, 3 back-to-back)
    if thinned:
        board["warnings"].append(f"thinned {thinned} on-screen labels (target: 25-35% of story beats, never two beats in a row)")
    # critic T9 (render 2027-01-02): labels stood on 12% of story beats (target 25-40%): thin_labels only removes, and the render
    # drops a label from every real-photo shot. Count beats that still have an AI/clip shot to carry one.
    carry = [b for b in board["beats"] if any(not (sh.get("search") or sh.get("footage")) or sh.get("clip") for sh in b.get("shots") or [])]
    if len(carry) >= 20 and sum(1 for b in carry if any(sh.get("label") for sh in b["shots"])) / len(carry) < 0.30:
        board["warnings"].append("on-screen labels on under 30% of the beats that can carry one (critic T9 wants 25-40% of all story beats "
                                 "and real photos show none): give a short English label to about 1 AI-picture beat in 3, never two in a row")
    cut = thin_cuts(board["beats"])
    if cut:
        board["warnings"].append(f"dropped {cut} plain 2nd shots on the shortest beats (median shot was under 2.6 s; critic T3)")
    te_labels = [sh["label"] for b in board["beats"] for sh in b["shots"]
                 if sh.get("label") and re.search(r"[\u0c00-\u0c7f]", sh["label"])]
    if te_labels:   # owner 2026-12-19: important words on screen in ENGLISH, the Telugu meaning small under it
        board["warnings"].append(f"{len(te_labels)} labels in Telugu script ({', '.join(te_labels[:3])}...): write the "
                                 "label in ENGLISH and put the Telugu in label_te")
    # re-hook rhythm (AIR long-form study 2026: top channels re-hook about every 2 min): a reveal, a chapter opening or
    # a question at least every ~300 words (~2.5 min of the Kiran voice)
    since, start = 0, 0
    for i, b in enumerate(board["beats"]):
        hook = b.get("reveal") or (i and b.get("chapter") != board["beats"][i - 1].get("chapter")) \
            or b["narration"].rstrip().endswith("?")
        if hook:
            if since > 300:
                board["warnings"].append(f"beats {start}-{i}: {since} words (~{since / 1.95 / 60:.1f} min) with no "
                                         "reveal, chapter opening or question: add a re-hook")
            since, start = 0, i
        since += len(b["narration"].split())
    # critic T10: every chapter under 3 min. ~1.95 words/s incl. cards, so keep a chapter under ~330 words
    words: dict[int, int] = {}
    for b in board["beats"]:
        words[b.get("chapter", 0)] = words.get(b.get("chapter", 0), 0) + len(b["narration"].split())
    for ch, n in sorted(words.items()):
        if n > 330:
            board["warnings"].append(f"chapter {ch}: {n} words (~{n / 1.95 / 60:.1f} min); critic T10 wants every "
                                     "chapter under 3 min: split it with another chapter (max 7)")
    nch = len(board.get("chapters") or [])
    if nch > 7:   # critic T10 wants 5-7 chapters; render 2026-12-27 (voyager1) had 8, and 3 queued boards do too
        board["warnings"].append(f"{nch} chapters; critic T10 wants 5-7: merge two neighbouring chapters")
    for i, b in enumerate(board["beats"]):   # cue words must be in the line, else the cut falls back to the split
        toks = [t.strip(" .,!?…'\"‘’“”") for t in b["narration"].split()]
        for sh in b["shots"][1:]:
            c = (sh.get("cue") or "").strip(" .,!?…'\"")
            if c and not any(t.startswith(c) or (len(c) >= 3 and c in t) for t in toks):
                board["warnings"].append(f"beat {i}: cue {c!r} is not a word of the narration; the cut falls back "
                                         "to the even split")
    all_shots = [sh for b in board["beats"] for sh in b["shots"]]
    real = sum(bool(sh["search"]) for sh in all_shots)
    if all_shots and not 0.3 <= real / len(all_shots) <= 0.6:
        board["warnings"].append(f"{real}/{len(all_shots)} shots are real photos; aim for 40-50% real, rest AI scenes")
    for i, b in enumerate(board["beats"]):   # Matsya 6000: an AI globe marked the Atlantic on the line about Belgium
        for sh in b["shots"]:
            subject = str((sh.get("still") or {}).get("subject", ""))
            if re.match(r"(an? |the )?([\w-]+ ){0,3}(map|globe)\b", subject, re.I):
                board["warnings"].append(f"beat {i}: an AI picture of a map or globe marks wrong places: use a 'map' scene "
                                         f"(true coordinates) or a real photo ({subject[:60]!r})")
    shown = [x["search"] for b in board["beats"] for x in [*(b.get("shots") or []), *((((b.get("scene") or {}).get("split")) or {}).values())]
             if isinstance(x, dict) and x.get("search") and not x.get("footage")]   # footage shots name a photo only as a fallback
    for i, b in enumerate(board["beats"]):   # 26 of 30 side-by-side scenes had only a vague search, 2026-12-26
        for side, v in ((((b.get("scene") or {}).get("split")) or {}).items()):
            if isinstance(v, dict) and v.get("search") and not v["search"].startswith("File:"):
                board["warnings"].append(f"beat {i}: split {side} searches {v['search']!r}: name one exact photo you looked at "
                                         "('File:Name.jpg', pick 1) that no other shot of this video uses")
            elif isinstance(v, dict) and v.get("search") and shown.count(v["search"]) > 1:   # never shown twice: the renderer takes another photo
                board["warnings"].append(f"beat {i}: split {side} photo {v['search'][5:60]!r} is also in another shot, so a different one "
                                         "would appear: use another photo or a close-up of it ('File:Name.jpg#12')")
    if not any(b["callout"] for b in board["beats"]):
        board["warnings"].append("no callout cards: add 'callout' to the key stat/hook beats")
    nums = lambda t: [float(n) for n in re.findall(r"\d+(?:\.\d+)?", t.replace(",", ""))]   # noqa: E731
    for i, b in enumerate(board["beats"]):   # Kailasa 2026-12-24: "84 x 47 m" badge beside an "~82 m, ~46 m" checklist
        card = ((b.get("scene") or {}).get("checklist") or {})
        big, items = nums(b.get("callout") or ""), [n for it in card.get("items", []) for n in nums(it["text"])]
        if big and items and not set(big) & {*items, sum(items), len(card["items"])}:
            board["warnings"].append(f"beat {i}: the callout {b['callout']!r} and its checklist show different numbers "
                                     "on one screen; use the figures of the claim's source in both, and in the narration")
    start = " ".join(b["narration"] for b in board["beats"][:7])   # owner 2026-12-24: interesting, humble, never the same line
    if re.search(r"(?:కథ|కథలు)\s+కాదు", start):
        board["warnings"].append("opening: 'this is not a made-up story' stood in 9 of 13 scripts; say it another way "
                                 "(e.g. show the source and let the viewer read it)")
    if not re.search(r"రండి|చూడండి|వినండి|మీతో|మనం|మీరే|ఆలోచించండి|గౌరవ|భక్తితో|నమ్మడం|కదా", start):
        board["warnings"].append("opening: no humble, warm line to the viewer in beats 1-6 (CLAUDE.md, Opening)")
    for k, sp in enumerate(board.get("shorts") or []):
        first = board["beats"][sp["from"]]["narration"]
        n = sum(len(b["narration"].split()) for b in board["beats"][sp["from"]:sp["to"] + 1])
        if n > 112:                                            # ~2 words a second; ytauto.shorts stops at 59 s
            board["warnings"].append(f"shorts[{k}] is about {n // 2} s long: it stops at 59 s, before its last lines; "
                                     "keep it under 110 words and end on the payoff")
        head = DATE_START.match(first.strip())
        if head and len(head.group().split()) <= 5:
            board["warnings"].append(f"shorts[{k}] opens on a date: \"{first[:60]}\"; say what happened first, the date after it")
        if VAGUE_START.match(first.strip()):
            board["warnings"].append(f"shorts[{k}] opens on a line a stranger can't follow: \"{first[:60]}\"; start it a few "
                                     "beats earlier or later, on a named person, a question or something happening")
        if len(re.split(r"[.!?]", first)[0].split()) > 8:      # stayed-to-watch, 2026-12-24: SHORT_OPENING below
            board["warnings"].append(f"shorts[{k}] starts slowly: \"{first[:60]}\"; {SHORT_OPENING}")
        if "?" not in board["beats"][sp["to"]]["narration"]:  # CLAUDE.md: a Short ends on a question the full video answers
            board["warnings"].append(f"shorts[{k}] ends on a finished line: add a short open question to beat {sp['to']} "
                                     "that the full video answers")
        if late := promise_beats([b["narration"] for b in board["beats"]], sp["from"], sp["to"]):
            board["warnings"].append(f"shorts[{k}] promises an answer \"at the end\" in beat {late}, which the Short never gives: make that line a plain question")
    if len(board.get("shorts") or []) < 4:
        board["warnings"].append(f"{len(board.get('shorts') or [])} shorts: write 4 (the rest are auto-cut around reveals)")
    for k, sp in enumerate(raw.get("more_shorts") or []):      # 2026-12-30: 6 of the 10 Shorts a day, and nobody checked their first line or length
        for w in extra_short_problems([b["narration"] for b in board["beats"]], sp["from"], sp["to"]):
            board["warnings"].append(f"more_shorts[{k}] {w}")
    board["warnings"] += shared_short_beats(raw.get("shorts") or [], raw.get("more_shorts") or [])
    if not raw.get("more_shorts"):
        board["warnings"].append("no 'more_shorts': add 4-6 further moments (6-8 for ISRO and space), else this video brings no extra Shorts")
    first: dict[str, int] = {}
    for i, b in enumerate(board["beats"]):
        for sh in b.get("shots") or []:
            name = sh.get("search") or ""
            if not name.startswith("File:") or sh.get("still") or sh.get("prompt") or sh.get("footage"):
                continue
            if name in first:   # the render never shows a photo twice: it would take some other one by itself
                board["warnings"].append(f"beat {i}: the photo {name[5:60]!r} is already in beat {first[name]}; name another "
                                         f"photo or another close-up of it (#NN)")
            first.setdefault(name, i)
    return board


# research/SPOKEN_TELUGU.md (owner 2026-12-19 "more perfect slang"; measured vs ThinkDeep's Greyhounds video)
BOOKISH = {"పేర్కొన్నారు": "చెప్పారు", "ప్రారంభించారు": "మొదలుపెట్టారు", "నిర్మించారు": "కట్టారు",
           "మరణించారు": "చనిపోయారు", "తదనంతరం": "తర్వాత", "అయినప్పటికీ": "అయినా", "కారణంగా": "వల్ల",
           "సుమారు": "దాదాపు", "వెల్లడించారు": "బయటపెట్టారు", "ఆశ్చర్యకరంగా": "షాకింగ్ ఏంటంటే", "కావున": "అందుకే",
           "ఈ నేపథ్యంలో": "(cut it)", "విశేషమేమిటంటే": "అసలు విషయం ఏంటంటే"}
PUNCH = ("అసలు కథ", "అడ్డం తిరిగ", "రివర్స్", "ఇక్కడితో ఆగలేదు", "అసలు ట్విస్ట్", "షాకింగ్", "లెక్క తప్ప",
         "ఉత్త చేతుల", "చుక్కలు చూపి", "ముచ్చెమట", "తల పట్టుకు", "నోరెళ్లబెట్ట", "అడ్డంగా దొరికి", "కుప్పకూలి",
         "బూడిదై", "మామూలు విషయం కాదు", "దిమ్మతిరిగే", "కళ్లు తిరిగే", "ఒక్క దెబ్బతో", "బద్దలు", "తేల్చి చెప్ప",
         "పక్కా", "ఒక్క మాటలో", "ఊహించండి", "నమ్మలేకపోతున్నారా", "మీరైతే")
# owner 2026-12-21: modern Telugu with a few English words where people say them in English (SPOKEN_TELUGU rule 7)
OLD_WORDS = {"శాస్త్రవేత్త": "సైంటిస్ట్", "ప్రణాళిక": "ప్లాన్", "సాంకేతికత": "టెక్నాలజీ", "పరిశోధన": "రీసెర్చ్",
             "ప్రయోగం": "ఎక్స్‌పెరిమెంట్", "సమాచారం": "డీటెయిల్స్", "ఖచ్చితంగా": "పక్కాగా / ఎగ్జాక్ట్‌గా",
             "అంతరిక్ష నౌక": "స్పేస్‌క్రాఫ్ట్", "ఉపగ్రహం": "శాటిలైట్", "వార్తాపత్రిక": "న్యూస్‌పేపర్",
             "కార్యకలాప": "ఆపరేషన్ / పని"}
HEDGES = ("అంటారు", "చెబుతారు", "చెప్తారు", "అని అంటారు")


def thin_labels(beats: list[dict], max_share: float = 0.35) -> int:
    """Enforce the T9 label rhythm at the source: drop the label (and label_te) on the 2nd of two labelled beats in a
    row, then on every other labelled beat that is not a reveal until at most `max_share` of the shot beats carry one.
    Returns how many labels were removed."""
    def has(b: dict) -> bool:
        return any(sh.get("label") for sh in b.get("shots") or [])

    def strip(b: dict) -> None:
        for sh in b["shots"]:
            sh["label"] = ""
            sh["label_te"] = ""

    shot_beats = [b for b in beats if b.get("shots")]
    removed = 0
    prev = False
    for b in beats:
        cur = has(b)
        if cur and prev:
            strip(b)
            removed += 1
            cur = False
        prev = cur
    cap = int(max_share * len(shot_beats))
    labelled = [b for b in shot_beats if has(b)]
    for b in labelled[1::2]:
        if len(labelled) - removed_extra(labelled, b) <= cap:
            break
        if not b.get("reveal"):
            strip(b)
            removed += 1
    return removed


def thin_cuts(beats: list[dict], min_median: float = 2.6, wps: float = 1.95, max_share: float = 0.2) -> int:
    """Critic T3 (render 2026-12-19: median shot 2.3 s, 121 of 141 beats had 2 shots): when the estimated median shot is
    under `min_median` s, drop the plain 2nd shot (no clip, label, inset, cue, footage) of the shortest 2-shot beats.
    Returns how many shots were dropped."""
    import statistics

    def est(b: dict) -> float:
        n = len(b.get("shots") or [])
        return len(b["narration"].split()) / wps / n if n else 99

    def plain(sh: dict) -> bool:
        return not any(sh.get(k) for k in ("clip", "video", "label", "label_te", "inset", "cue", "footage", "quote", "hero"))

    cand = sorted((b for b in beats if len(b.get("shots") or []) == 2 and plain(b["shots"][1])), key=est)
    dropped = 0
    limit = int(max_share * len(beats))
    for b in cand:
        lens = [est(x) for x in beats if x.get("shots")]
        if not lens or statistics.median(lens) >= min_median or dropped >= limit:
            break
        b["shots"] = b["shots"][:1]
        dropped += 1
    return dropped


def removed_extra(labelled: list[dict], upto: dict) -> int:
    """How many of `labelled` have already lost their label (cheap recount for the cap loop)."""
    return sum(not any(sh.get("label") for sh in b["shots"]) for b in labelled)


# Konark, measured 2026-12-24: 91% watching at the start, 53% at 1:07; 0:45-1:20 was the state, the dynasty, the king's years
# and an inscription
_LEAK = re.compile(r"జిల్లా|మండలం|కిలోమీటర్|రాజవంశం|వంశంలో|శాసనాల్లో|వందల [^ ]+ (?:నుంచి|వరకు|లో)|పాలించ|పాలిస్తూ|రికార్డులు|రిపోర్టులు|"
                   r"ఆధారాలతో|ఆధారంతో|ప్రూఫ్|గెజిటీర్|పేరుకు|ఇప్పుడే ఎందుకు|డిసెంబర్|బంగాళాఖాతం|"
                   r"అని అర్థం|శాంక్షన్|దగ్గర్లో ఉంది|దగ్గర్లో,|నుంచి (?:ఉత్తర|దక్షిణ|తూర్పు|పడమ)|ప్రధాని |ఎకరాల ప్రాంగణం")


def same_opening(lines: list[str], others: dict[str, list[str]]) -> list[str]:
    """Sentences of the first 8 beats that another waiting script says (almost) word for word (2026-12-30: "hard to
    believe... come" opened five waiting stories; a viewer who comes back hears a machine)."""
    import difflib
    cut = lambda ls: [(i, re.sub(r"[^\u0c00-\u0c7f ]", "", t).strip()) for i, x in enumerate(ls[:8]) for t in re.split(r"(?<=[.?!])\s+", x)]   # noqa: E731
    out = []
    for i, t in cut(lines):
        if len(t.split()) < 2 or len(t) < 12:
            continue
        for name, ls in others.items():
            if any(difflib.SequenceMatcher(None, t, u, autojunk=False).ratio() > 0.85 for _, u in cut(ls)):
                out.append(f"beat {i}: {t!r} also opens {name}; say it another way")
                break
    return out


def repeated_photos(beats: list[dict]) -> list[str]:
    """One exact photo file named twice, also behind `footage` (2026-12-30: the render never shows it twice, so the second line
    holds one picture for longer or gets an unrelated one; the 1971 call failed its checks twice)."""
    seen: dict[str, list[int]] = {}
    for i, x in enumerate(beats):
        for s in [] if x.get("cta") else x.get("shots") or []:
            if (q := str(s.get("search") or "")).lower().startswith("file:"):
                seen.setdefault(q.lower(), []).append(i)
    return [f"photo {q[5:65]!r} is named {len(v)} times (beats {', '.join(map(str, v))}): give each shot its own file"
            for q, v in seen.items() if len(v) > 1]


def lingam_clips(beats: list[dict]) -> list[str]:
    """AI video clips that draw a Shiva lingam (26 and 30 Dec 2026: the model made a pot of it, twice, with careful words too)."""
    out = []
    for i, x in enumerate(beats):
        for s in x.get("shots") or []:
            if not s.get("clip") or s.get("clip_from") == "photo":
                continue
            still = s.get("still") or {}
            text = " ".join(str(still.get(k, "")) for k in ("subject", "moment", "setting", "details")) + " " + " ".join(map(str, s["clip"].values()))
            if re.search(r"\b(?:shiva?[ -]?)?linga?m?s?\b", text, re.I):
                out.append(f"beat {i}: an AI lingam in a clip turns into a pot; show lamps, the wall, the tower, or a real photo of the lingam")
    return out


def opening_leaks(lines: list[str]) -> list[int]:
    """Beats between ~13 s (the hook ends) and ~90 s (1.95 words a second) that stop the story for facts a stranger does not need yet."""
    out, words = [], 0
    for i, x in enumerate(lines):
        if 26 <= words < 175 and _LEAK.search(x):
            out.append(i)
        words += len(x.split())
    return out


# "first let us go to / look at the place": the story stands still while a stranger is deciding (CLAUDE.md, 0:20-1:30)
_SIGNPOST = re.compile(r"(?:^|[.!?…] )(?:సరే, )?(?:దానికంటే )?ముందు[ ,][^.!?]*(?:చూద్దాం|వెళ్దాం|చూడాలి|తెలుసుకుందాం)")


def opening_signposts(lines: list[str]) -> list[int]:
    """Beats between ~13 s and ~90 s that only announce what comes next."""
    out, words = [], 0
    for i, x in enumerate(lines):
        if 26 <= words < 175 and _SIGNPOST.search(x):
            out.append(i)
        words += len(x.split())
    return out


# "do not take my word, see what this book wrote" stops the story at 0:10-0:35, where full videos lose viewers fastest. Not proved to be the cause (GROWTH_LOG 2 Jan 2027, 20:18)
_SOURCE_TALK = re.compile(r"మీరే చదవండి|ఇవే. మీరే చూడండి|మాట (?:మీరే )?చూడండి|నా మాట కాదు|నేను చెప్పడం కాదు|పుకారు కాదు|సైట్‌?\s?లోనే|"
                          r"(?:పుస్తక|గెజిటీర్|గెజెటీర్|మేగజైన్|పేపర్|రిపోర్ట్)\S*[^.!?]*(?:రాసింది|రాసాడు|రాశారు|అచ్చయింది|ఉన్నాయి|ఉంది)")


def opening_source_talk(lines: list[str]) -> list[int]:
    """Beats in the first ~35 s (1.95 words a second) that talk about the source instead of telling the story."""
    out, words = [], 0
    for i, x in enumerate(lines):
        if words < 68 and _SOURCE_TALK.search(x):
            out.append(i)
        words += len(x.split())
    return out


def spoken_problems(lines: list[str]) -> list[str]:
    """Warnings (not refusals) for robotic or bookish narration: '...' on every line, a hedge on every fact,
    newspaper words, no spoken punch. Our 2026-12-18 scripts: '...' on 95% of beats, 26 hedges; ThinkDeep: ~0 and 2."""
    out, text = [], " ".join(lines)
    dots = sum("..." in ln or "…" in ln for ln in lines)
    if lines and dots / len(lines) > 0.4:
        out.append(f"'...' on {dots}/{len(lines)} beats: keep it for reveals and turns, at most 1 beat in 3 "
                   "(research/SPOKEN_TELUGU.md rule 1)")
    hedges = sum(text.count(h) for h in HEDGES) - text.count("అని అంటారు")
    if hedges > 8:
        out.append(f"{hedges} hedges (అంటారు/చెబుతారు): state proven facts flatly, hedge each legend once (rule 2)")
    found = [f"{w} -> {r}" for w, r in BOOKISH.items() if w in text]
    if found:
        out.append("bookish words, say them the spoken way: " + "; ".join(found))
    old = [f"{w} -> {r}" for w, r in OLD_WORDS.items() if w in text]
    if old:
        out.append("old pure-Telugu words, say the modern (English) word people use: " + "; ".join(old)
                   + " (research/SPOKEN_TELUGU.md rule 7; keep English words few)")
    punch = sum(1 for p in PUNCH if p in text)
    if len(lines) >= 40 and punch < 8:
        out.append(f"only {punch} spoken punch phrases: use 8-15 from research/SPOKEN_TELUGU.md rule 4")
    out += ai_tells(lines)
    return out


def ai_tells(lines: list[str]) -> list[str]:
    """Patterns that give a script away as machine-written (owner 2026-12-19: "so perfect that no one can find out it is
    AI"; research/SPOKEN_TELUGU.md "Never sound like AI"): the same opener again and again, every line a '!' or '?',
    pet words, and lines all the same length (people speak in short-long-short)."""
    out: list[str] = []
    n = len(lines)
    if n < 40:
        return out
    firsts = [(ln.split() or [""])[0].strip(",.!?…") for ln in lines]
    for w in set(firsts):
        if w and firsts.count(w) / n > 0.12:
            out.append(f"{firsts.count(w)} lines start with '{w}': vary the openers (AI tell)")
    run = 1
    for a, b in zip(firsts, firsts[1:]):
        run = run + 1 if a and a == b else 1
        if run == 3:
            out.append(f"3 lines in a row start with '{a}' (AI tell)")
            break
    bang, ques = sum("!" in ln for ln in lines), sum("?" in ln for ln in lines)
    if bang / n > 0.25:
        out.append(f"'!' on {bang}/{n} lines: keep it for real shocks, at most 1 line in 4 (AI tell)")
    if ques / n > 0.22:
        out.append(f"'?' on {ques}/{n} lines: too many rhetorical questions (AI tell)")
    text = " ".join(lines)
    for w, cap in (("అసలు", 12), ("రహస్యం", 8), ("మీకు తెలుసా", 1), ("ఊహించండి", 2), ("ఈ వీడియో చివర్లో", 1),
                   ("అద్భుతం", 4), ("నమ్మశక్యం", 1)):
        if text.count(w) > cap:
            out.append(f"'{w}' {text.count(w)} times (max {cap}): a pet word is an AI tell")
    sents = [x for ln in lines for x in re.split(r"(?<!\.)[.!?](?!\.)", ln) if x.strip()]
    lens = [len(x.split()) for x in sents]
    mean = sum(lens) / len(lens)
    sd = (sum((x - mean) ** 2 for x in lens) / len(lens)) ** 0.5
    short = sum(x <= 5 for x in lens)
    if sd < 2.2 or short < len(lens) * 0.08:
        out.append(f"sentences all ~{mean:.0f} words (spread {sd:.1f}, {short} short ones): mix punches of 3-5 words "
                   "('లెక్క తప్పింది.') with longer lines, the way people talk (AI tell)")
    return out


LEGEND_MARKERS = ("అంటారు", "అని నమ్మ", "నమ్మకం", "ఐతిహ్యం", "పురాణ", "కథ", "చెబుతారు", "చెప్తారు", "legend", "అంటుంది")


def pacing_problems(sb: "Storyboard") -> list[str]:
    """Critic T5/T8 (render 2026-12-16): the proof scene came at 30 s (target <=25 s) and one run of 35 beats had no
    graphic scene. Spoken Telugu runs ~1.56 words/s plus ~0.4 s per beat of cuts/pauses."""
    out: list[str] = []
    t = 0.0
    for i, b in enumerate(sb.beats):
        if any(sh.inset for sh in b.shots):      # a proof card is not drawn any more (owner 2027-01-01)
            if t > 18:
                out.append(f"beat {i}: first proof (a real-photo inset) starts at ~{t:.0f} s; it must start "
                           "before ~18 s (beat 1-3) so it lands before 0:25")
            break
        t += len(b.narration.split()) / 1.56 + 0.4
    else:
        out.append("no real-photo 'inset' in the opening (enhance.proof_inset adds one when it finds a photo)")
    gap = 0
    for i, b in enumerate(sb.beats):
        if b.scene and b.scene.get("type") in ("map", "checklist", "split"):
            gap = 0
        else:
            gap += 1
            if gap > 20:
                out.append(f"beat {i}: {gap} beats in a row without a graphic scene (map/checklist/split); "
                           "add one at least every 20 beats")
                break
    return out


def proof_problems(sb: "Storyboard", minutes: float | None = None) -> list[str]:
    """Owner 2026-12-01: strong proofs only. Errors, not warnings."""
    out: list[str] = []
    n = len(sb.beats)
    # a short TEST render (--minutes 0.5-2) needs proportionally fewer claims; real boards always need 15+
    test_need = max(4, round(15 * float(minutes) / settings.CFG["script"]["minutes"])) if minutes else 15
    if len(sb.claims) < 15 and len(sb.claims) < test_need:
        out.append(f"only {len(sb.claims)} claims in the proof table; list every key fact (need {test_need}+)")
    covered: set[int] = set()
    for k, c in enumerate(sb.claims):
        tiers = [source_tier(u) for u in c.sources]
        doms = {_domain(u) for u, t in zip(c.sources, tiers) if t != "weak"}
        bad_beats = [b for b in c.beats if not 0 <= b < n]
        if bad_beats:
            out.append(f"claims[{k}]: beat {bad_beats} out of range")
        covered.update(b for b in c.beats if 0 <= b < n)
        if c.status in ("fact", "disputed", "debunked"):
            if "strong" not in tiers:
                out.append(f"claims[{k}] ({c.claim[:50]}): no STRONG source (gov/heritage body, museum, university, "
                           f"journal, scholarly book, critical-edition text); Wikipedia/blogs are leads, not proof")
            if len(doms) < 2:
                out.append(f"claims[{k}] ({c.claim[:50]}): needs 2 independent non-weak sources (different sites)")
        else:  # legend
            if not any(t in ("strong", "medium") for t in tiers):
                out.append(f"claims[{k}] ({c.claim[:50]}): a legend still needs a strong/news source that records it")
            text = " ".join(sb.beats[b].narration for b in c.beats if 0 <= b < n)
            if not any(m in text for m in LEGEND_MARKERS):
                out.append(f"claims[{k}]: legend told as fact in beat(s) {c.beats}; say 'అని నమ్మకం' / 'అంటారు' / 'కథ'")
    for i, b in enumerate(sb.beats):
        if b.callout and i not in covered:
            out.append(f"beat {i}: has a callout (a stat/claim card) but no proof-table claim covers it")
    return out


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def load(path: Path, minutes: float | None = None, check_history: bool = True) -> dict:
    return validate(json.loads(path.read_text(encoding="utf-8")), minutes, check_history)


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--schema" in args:
        print(json.dumps(Storyboard.model_json_schema(), indent=1))
        sys.exit(0)
    mins = float(args[args.index("--minutes") + 1]) if "--minutes" in args else None
    try:
        b = load(Path(args[0]), mins)
    except (ValueError, OSError, IndexError) as exc:
        print(f"INVALID: {exc}")
        sys.exit(1)
    if not b.get("thumbnail_design"):   # owner 2026-12-22; only here, so re-rendering an old board still works
        print("INVALID: thumbnail_design is missing (CLAUDE.md rule 7: the owner-approved thumbnail)")
        sys.exit(1)
    if hit := re.search(r"n[ai]{1,2}za+m|నిజాం|నిజాము|నైజాం", json.dumps(b, ensure_ascii=False), re.I):   # owner 2026-12-21: nowhere, not even in passing
        print(f"INVALID: '{hit[0]}' is in the script. The owner's rule: no Nizam anywhere (see CLAUDE.md)")
        sys.exit(1)
    from .autopublish import stale_captions   # the publish gate refuses these, so they are found here first
    if old := stale_captions(b["beats"]):
        print("INVALID: " + "; ".join(old) + " (narration_roman is on screen: write what the voice says)")
        sys.exit(1)
    if not mins and not any(x.get("cta") for x in b["beats"]):   # owner 2026-12-23: in every video
        print(f"INVALID: the mid-video subscribe request is missing: run python -m ytauto.cta {args[0]}")
        sys.exit(1)
    asks = {i for i, x in enumerate(b["beats"]) if x.get("cta")}   # 2026-12-30: an extra Short began on the subscribe request
    if hit := [s["title"] for s in (b.get("shorts") or []) + (b.get("more_shorts") or []) if asks & set(range(s["from"], s["to"] + 1))]:
        print(f"INVALID: a Short runs over the mid-video request (beats {min(asks)}-{max(asks)}): " + "; ".join(hit))
        sys.exit(1)
    print(f"OK: {len(b['beats'])} beats, {b['est_words']} words, visuals {b['visual_counts']}")
    if not mins and not any(x.get("cta") and "వాట్సాప్" in x["narration"] for x in b["beats"]):   # owner 2026-12-25
        print(f"warning: the line about sharing in stories is missing: run python -m ytauto.cta {args[0]}")
    others = {f.stem: [x.get("narration", "") for x in json.loads(f.read_text(encoding="utf-8"))["beats"][:8]]
              for f in sorted((settings.ROOT / "boards" / "queue").glob("*.json")) if f.stem != Path(args[0]).stem}
    b["warnings"] += same_opening([x["narration"] for x in b["beats"]], others)
    b["warnings"] += lingam_clips(json.loads(Path(args[0]).read_text(encoding="utf-8"))["beats"])
    b["warnings"] += repeated_photos(json.loads(Path(args[0]).read_text(encoding="utf-8"))["beats"])
    for w in b["warnings"]:
        print("warning:", w)
