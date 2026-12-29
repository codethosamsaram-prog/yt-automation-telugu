import { z } from "zod";

/** Scene JSON contract. pipeline/build.py writes it; Remotion renders it. Times (`at`) are seconds from scene start. */

const LonLat = z.tuple([z.number(), z.number()]);

export const Photo = z.object({
  src: z.string(), // public/ path of the full image (fallback when no planes)
  planes: z.array(z.string()).optional(), // [far, mid, near] RGBA PNGs from depth_layers.py
  frame: z.enum(["full", "print"]).default("full"), // print = paper-cut photo with border + shadow on the background
  motion: z.enum(["push_in", "pull_out", "pan_left", "pan_right"]).default("push_in"),
  era: z.enum(["archival", "modern"]).default("modern"),
  caption: z.string().optional(), // small vector caption under a print, e.g. "Okinawa, 1968"
  video: z.string().optional(), // hero clip (public/ path): real motion instead of parallax planes
  videoSeconds: z.number().optional(),
  focus: z.tuple([z.number(), z.number()]).optional(), // subject point 0-1 (pipeline/saliency.py): push-ins zoom toward it
  videoRate: z.number().min(0.25).max(1).optional(), // fixed playback rate when a clip is split by a punch-in
  videoFrom: z.number().nonnegative().optional(), // seconds into the clip where this half starts
  realVideo: z.boolean().optional(), // a real (Commons/Pexels/Pixabay) clip, not an AI clip
  look: z.string().max(80).optional(), // CSS filter matching a real clip to the video's colour mood (build._video_look)
});

export const Highlight = z.object({
  x: z.number(), y: z.number(), w: z.number(), h: z.number(), // normalized 0-1 in document image space
  at: z.number(),
});

export const Document = z.object({
  src: z.string(),
  highlights: z.array(Highlight).default([]),
  dark: z.boolean().optional(), // our own dark proof card (fact_sheet.py); a real scan is light
  headline: z.string().optional(), // small amber title above the card
  aspect: z.number().positive().optional(), // width/height of the page image (a news clipping is wide): the card follows it
});

export const Route = z.object({
  from: LonLat, to: LonLat,
  color: z.string().default("#F97316"),
  dashed: z.boolean().default(false),
  at: z.number().default(0.4),
  label: z.string().optional(),
});

export const Pin = z.object({ at: z.number().default(0.2), lonlat: LonLat, label: z.string() });

export const MapSpec = z.object({
  routes: z.array(Route).default([]),
  pins: z.array(Pin).default([]),
  focus: z.array(LonLat).optional(), // extra points to fit the view to
});

export const Split = z.object({
  left: z.object({ src: z.string(), label: z.string() }),
  right: z.object({ src: z.string(), label: z.string() }),
  at: z.number().default(0.3),
});

export const Checklist = z.object({
  title: z.string(),
  items: z.array(z.object({ text: z.string(), ok: z.boolean(), at: z.number() })),
});

export const Chapter = z.object({
  number: z.number().int().positive(),
  title: z.string(), // Telugu or English chapter title
  kicker: z.string().optional(), // small English line above, e.g. "THE ESCAPE"
  preview: z.string().optional(), // public/ path: the chapter's first picture, blurred behind the card (build.py)
  of: z.number().int().positive().optional(), // chapters in the video: the card's progress bar (build.py)
});

export const Shot = z.object({
  photo: Photo, // the AI scene (or archive fallback) with its own parallax planes and camera move
  from: z.number().int().nonnegative(), // frame offset inside the scene (cut lands on a word boundary)
  label: z.string().optional(), // BIG keyword, e.g. "PROTOTYPE"
  labelSub: z.string().optional(), // its Telugu meaning, small under it (owner 2026-12-19)
  labelAt: z.number().int().nonnegative().optional(), // frames into the shot when the label pops (on its spoken word)
  ai: z.boolean().optional(), // AI picture: small "REPRESENTATIONAL" tag (ThinkDeep's base)
  quote: z.string().optional(),
  inset: z.object({ src: z.string(), label: z.string().optional(), mono: z.boolean().optional() }).optional(), // real photo as evidence
  punch: z.number().min(1).max(1.3).optional(), // punch-in: hard cut to a tighter crop of the previous shot's picture
});

export const Word = z.object({ w: z.string(), t: z.number(), e: z.number() });

export const Scene = z.object({
  id: z.string(),
  type: z.enum(["photo", "story", "document", "map", "split", "checklist", "chapter"]),
  durationInFrames: z.number().int().positive(), // written by build.py from the narration length
  background: z.enum(["grid", "desk", "topo", "none"]).default("grid"),
  transitionIn: z.enum(["cut", "whip", "focus", "burn", "fade"]).default("whip"),
  badge: z.string().max(32).optional(), // 2-4 English words, uppercase
  reveal: z.boolean().default(false), // bass hit at the start
  ambience: z.enum(["wind", "water", "rain", "fire", "night", "temple"]).optional(), // bed under the scene (sfx/amb_*.wav)
  energy: z.number().min(0.5).max(1.6).default(1), // act-level camera-move strength (Cutting 2016), see components/arc.ts
  tone: z.number().min(0.8).max(1.15).default(1), // act-level brightness: darker through the middle, brighter at the climax
  voice: z.string().optional(), // narration audio in public/
  words: z.array(Word).default([]), // caption timing, seconds from scene start
  photo: Photo.optional(),
  shots: z.array(Shot).optional(),
  document: Document.optional(),
  map: MapSpec.optional(),
  split: Split.optional(),
  checklist: Checklist.optional(),
  chapter: Chapter.optional(),
  backdrop: z.string().optional(), // public/ path: picture behind a document/checklist card (no text on a blank screen)
  roman: z.string().optional(), // the line in English letters, for RomanCaptions
});

export const DocumentaryProps = z.object({
  fps: z.number().default(60),
  transitionFrames: z.number().default(18),
  music: z.string().optional(),
  musicVolume: z.number().default(0.12), // level in the pauses
  musicDuck: z.number().default(0.45), // multiplier while the narrator speaks
  sfxVolume: z.number().default(0.35),
  ambienceVolume: z.number().default(0.03),
  // music per act (motion_engine._music_acts): track src from scene index; [] = the single "music" bed
  musicCues: z.array(z.object({ src: z.string(), scene: z.number().int().nonnegative(),
    onset: z.number().nonnegative().default(0) })).default([]), // onset: s of the track's first strong hit (motion_engine._first_hit) // place sound far under the voice (motion_engine._ambience)
  captionFont: z.string().default("Noto Sans Telugu"),
  captions: z.boolean().default(false), // ThinkDeep/LifeOrama burn in none: a cleaner cinematic frame
  romanCaptions: z.boolean().default(false), // ThinkDeep 2026-12: the line in English letters on some beats
  // channel opening (owner 2026-12-20): a fast "glimpse" of the video's best moving shots, then the logo sting,
  // then scene 0. Every scene plays `frames` later (Documentary wraps the timeline; motion_engine._scene_starts adds it)
  intro: z.object({
    frames: z.number().int().nonnegative(),
    at: z.number().int().nonnegative().default(0),   // main-timeline frame where it plays (2026-12-23: after the hook)
    glimpseFrames: z.number().int().nonnegative(),
    logo: z.string(),
    glimpse: z.array(z.object({ src: z.string(), video: z.string().optional(), videoFrom: z.number().nonnegative().optional(),
      label: z.string().optional(), len: z.number().int().positive().optional() })),   // len: frames, build.GLIMPSE_GRID
    bgm: z.string().optional(),                     // the channel's own montage + sting track (pipeline/intro_bgm.py)
    bgmSkip: z.number().int().nonnegative().optional(),   // no montage: start the track at its BRAAM
  }).optional(),
  // a small silent "subscribe" pill in the corner, once, about 80 s in (build._follow_hint, 2026-12-29); frames of the main timeline
  followHint: z.object({ from: z.number().int().nonnegative(), frames: z.number().int().positive(), logo: z.string() }).optional(),
  scenes: z.array(Scene),
  // ShortView only (ytauto/shorts.py): the part of the main timeline (no intro) drawn as a full-screen 9:16 Short
  short: z.object({ from: z.number().int().nonnegative(), len: z.number().int().positive() }).optional(),
});

export type SceneT = z.infer<typeof Scene>;
export type DocumentaryPropsT = z.infer<typeof DocumentaryProps>;
