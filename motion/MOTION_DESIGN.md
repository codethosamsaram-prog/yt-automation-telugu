# Motion design: why the hybrid documentary style holds viewers, and how this engine improves on it

## 1. Critique of the reference style

The format works because the picture **never stops answering the narration**. Every 2.5–3.5 s the
viewer gets a new piece of evidence (photo, clipping, map, a ticked box) and a small reward: motion
resolves, a sound lands, a label appears. Retention comes from **predictable micro-rewards plus
unpredictable content**. The rhythm is steady and the reveals vary.

What holds viewers, layer by layer:

| Layer | What it does for retention | Where the reference falls short | Our fix |
|---|---|---|---|
| A, textured surface (grid, desk, topo map) | Gives every shot one "world", so cutting between a photo and a map doesn't feel like a channel change | Backgrounds are stock JPEGs that repeat visibly | Procedural SVG surfaces (turbulence wood grain, live grid, contour bands) that never repeat and scale to any resolution |
| B, hero media | The evidence. Archival photos signal "real", AI scenes fill the gaps | Flat Ken Burns on a single plane, AI watermarks and artefacts, garbled AI text in signs and maps | Depth-Anything planes (far / mid / near) moved at different speeds = true 2.5D; AI images generated **without text**; all words are added afterwards as vector |
| C, vector telemetry (routes, connectors, decision trees, highlighter) | Turns the narration into a visible argument, so viewers can follow cause and effect | Often baked into the video edit by hand; maps are AI-drawn with wrong borders and misspelt labels | Real geography (Natural Earth via `world-atlas` + d3-geo), great-circle routes from lat/lon, crisp label text; highlighter boxes in document coordinates |
| D, anchor badge (yellow pill lower third) | A 2–4 word English anchor for a Telugu/Tanglish voice-over: a second channel of meaning that viewers skimming on mute still get | Static, appears and disappears with no rhythm | Spring-in on the beat, one SFX "pop", holds through the beat, exits with the transition |

## 2. The motion principles in this engine

**Easing.** Linear motion reads as mechanical. Everything here has a curve:
- *Push-ins and pans*: `cubic-bezier(0.16, 1, 0.3, 1)` (expo-out). Fast start, long settle. The eye
  arrives early and then gets a slow, "expensive" drift.
- *Lateral pans across a scene*: `cubic-bezier(0.45, 0, 0.55, 1)` (sine in-out), so the frame doesn't jolt at the cut.
- *UI elements (badge, pins, checkmarks)*: `spring({damping: 14, stiffness: 160, mass: 0.6})`, a 4–6 %
  overshoot, which is what makes an element "pop" rather than "appear".
- *Highlighter sweep*: ease-in-out over 0.45 s, the speed of a real marker stroke.
- *Route draw-on*: expo-out over 1.2–1.8 s with a leading glow dot; a constant speed would look like a loading bar.

**Z-space parallax (OFF by default since 2026-12-18: planes tore apart along the depth cuts, visible as vertical seams; set MOTION_PARALLAX=on to test a better cutter).** One camera, three planes. Plane offset = camera move × depth factor:
`far 0.35, mid 0.7, near 1.15`, with scale growing faster on the near plane during push-ins. Over
3 s the near plane travels about 40 px more than the far plane at 1080p. That's enough for the brain to
read depth, and not enough to expose the inpainted area behind the subject. Every plane is overscanned 8–12 % so no
edge ever shows.

**Visual resets every 2.5–3.5 s** happen inside a scene too (pin drops, highlight sweeps, checklist
items), so a 9 s map shot still has three micro-events. This is the main thing that keeps a 12-minute video moving.

**Transitions carry meaning.** Whip-pan = jump in place or time. Focus pull (never a paper flip, owner 2026-12-28) = a new document or
evidence. Film burn = into an archival era. Fade = reflective beat. The audience learns the
grammar within a minute and anticipates it.

**Sound design is the glue.** A visual event may have a sound, scaled to its importance. **Never a
whoosh, a rising swell or a paper slide (owner 2026-12-28).** Shutter (archival photo lands), UI pop (badge/pin), typewriter tick
(checklist item), marker squeak-tick (highlighter), deep bass hit (reveal), all 12–20 dB under the
voice. The cue list is **derived from the scene JSON**, not edited by hand, so picture and sound can never
drift apart.

**Grain and era signalling.** Archival scenes get animated 16 mm grain + gate weave + slight flicker;
modern scenes stay clean. That contrast tells the viewer "then vs now" without a word.

## 3. 0:00–12:00 retention plan (how the engine is meant to be used)

- **0:00–0:08 hook:** a parallax hero image, a bass hit on the paradox line, and a badge carrying the question.
- **0:08–0:45:** the promise. Map or document evidence that sets the stakes; resets every ~3 s.
- **Each chapter (~2 min):** open on a focus pull into a document highlight. Middle: map routes and
  a split comparison. Close: a checklist or reveal with a bass hit and a whip into the next chapter.
- **Every 60–90 s:** a pattern change of scene type, so no two adjacent scenes share a layout.
- **Last 30 s:** callback to the hook image (same parallax planes, reversed move) for closure.
