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
    search: str = Field(default="", max_length=80, description="REAL archive photo for this shot instead of AI "
                        "(pick the number from the contact sheet). Use real photos for real people, places, objects.")
    pick: int | None = Field(default=None, ge=1, le=12)
    motion: Motion = "zoom_in"
    label: str = Field(default="", max_length=26, description="Optional BIG keyword on screen, 1-3 UPPERCASE words.")
    quote: str = Field(default="", max_length=80, description="Optional on-screen quote card (a real, sourced quote).")
    inset: Inset | None = Field(default=None, description="Optional real archive photo that pops in as evidence.")
    video: bool = Field(default=False, description=(
        "Hero clip: animate this shot's AI image into a real video clip (ytauto/clips.py). 25-30 per video (the college "
        "GPU makes them all; the free cloud GPUs only make the 'hero' ones). Falls back to the animated photo."))
    still: Still | None = Field(default=None, description="PREFERRED over a hand-written 'prompt': structured fields "
                                "that become the detailed 11-line still prompt.")
    clip: Clip | None = Field(default=None, description="Makes this shot a video clip (sets video: true) and becomes the "
                              "13-line video_prompt. 20-25 per video.")
    video_prompt: str = Field(default="", max_length=2000, description=(
        "REQUIRED on every video: true shot. The MOTION prompt for the clip model, 10+ lines in English: what moves "
        "and how over the 3-5 s (the exact physical action the narration describes), each person's age/face/Indian "
        "clothing, setting + architecture, weather, light, colour grade, camera + lens + camera move, sound, style, "
        "and an AVOID line. Use @id for characters. The still image is the clip's first frame."))
    negative: str = Field(default="", max_length=400, description="Optional extra things the clip must avoid.")
    hero: bool = Field(default=False, description=(
        "Top-priority clip (with video: true): the 6-8 most important (hook, biggest reveals, ending). Only these "
        "are animated when the college GPU is offline."))

    @field_validator("prompt", "label", "quote", "search", "negative")
    @classmethod
    def _squash(cls, v: str) -> str:
        return re.sub(r"\s+", " ", v).strip()

    @model_validator(mode="after")
    def _one_source(self) -> "Shot":
        from . import prompts
        if self.still and not self.prompt:   # structured fields -> detailed prompts
            self.prompt = prompts.still(self.still.model_dump())
        if self.clip:
            if not self.still:
                raise ValueError("'clip' needs 'still' (the clip's first frame)")
            self.video = True
            if not self.video_prompt:
                self.video_prompt = prompts.clip(self.still.model_dump(), self.clip.model_dump())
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


class ShortSpec(BaseModel):
    from_beat: int = Field(alias="from", ge=0)
    to_beat: int = Field(alias="to", ge=0)
    title: str = Field(min_length=5, max_length=95)

    model_config = {"populate_by_name": True}


class ThumbVariant(BaseModel):
    text: str = Field(min_length=2, max_length=40)
    visual: str = Field(min_length=10, max_length=700)


class Source(BaseModel):
    title: str
    url: str


class Storyboard(BaseModel):
    topic: str = Field(min_length=3, description="Short English topic name; checked against logs/history.json.")
    angle: str = ""
    title: str = Field(min_length=10, max_length=100, description="'<Telugu hook!> | <English title>'")
    thumbnail_text: str = Field(min_length=2, max_length=40, description="2-3 word hook in the channel language.")
    thumbnail_visual: str = Field(min_length=10, max_length=700)
    description: list[str] = Field(min_length=3, max_length=3, description="3 keyword-rich paragraphs.")
    tags: list[str] = Field(min_length=10, max_length=20)
    chapters: list[str] = Field(min_length=4, max_length=8, description="Chapter titles; chapter 0 is the hook.")
    sources: list[Source] = Field(min_length=1, description="Where the facts came from (Wikipedia URLs etc.).")
    music: Literal["auto", "krishna_flute", "pleasant_storytelling", "warm_mystery_piano"] = Field(
        default="auto", description="Background bed. auto = Krishna flute (bansuri + tanpura) for temple / Hindu "
                                    "stories, otherwise the day's piano bed.")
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
    shorts: list[ShortSpec] = Field(default_factory=list, max_length=3, description=(
        "2 Shorts cut from the finished video: {from, to (beat indexes, inclusive), title}. 35-50 s each, "
        "a self-contained mini-story whose last line loops back into its first."))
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
            if sh.video and not sh.prompt:
                problems.append(f"beat {i}: 'video': true needs an AI 'prompt' shot (real photos aren't animated)")
    shots = [sh for b in sb.beats for sh in b.shots]
    n_clip, n_hero = sum(sh.video for sh in shots), sum(sh.video and sh.hero for sh in shots)
    lo, hi = lim["clips"]
    if not lo <= n_clip <= hi:
        problems.append(f"{n_clip} video clips, need {lo}-{hi} (owner's rule: 20-25 per full video)")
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
    if check_history:
        done = {_norm(h.get("topic", "")) for h in runlog.history() if not str(h.get("status", "")).startswith("failed")}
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
    board["visual_counts"] = counts
    classic = settings.CFG.get("engine", "motion") == "classic"  # the AI-visual mix only matters there
    board["warnings"] = [f"{t}: {counts[t]} beats (target {lim[t][0]}-{lim[t][1]})"
                         for t in ("ai_video", "ai_image", "stock_video")
                         if classic and not lim[t][0] <= counts[t] <= lim[t][1]]
    for i, b in enumerate(board["beats"]):  # spoken style: short sentences
        for sent in re.split(r"[.!?…]+", b["narration"]):
            if len(sent.split()) > 13:
                board["warnings"].append(f"beat {i}: a {len(sent.split())}-word sentence; keep sentences to 7-11 words")
    all_shots = [sh for b in board["beats"] for sh in b["shots"]]
    real = sum(bool(sh["search"]) for sh in all_shots)
    if all_shots and not 0.3 <= real / len(all_shots) <= 0.6:
        board["warnings"].append(f"{real}/{len(all_shots)} shots are real photos; aim for 40-50% real, rest AI scenes")
    if not any(b["callout"] for b in board["beats"]):
        board["warnings"].append("no callout cards: add 'callout' to the key stat/hook beats")
    return board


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
    print(f"OK: {len(b['beats'])} beats, {b['est_words']} words, visuals {b['visual_counts']}")
    for w in b["warnings"]:
        print("warning:", w)
