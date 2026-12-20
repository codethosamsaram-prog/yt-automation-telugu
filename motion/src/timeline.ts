import { DocumentaryPropsT, SceneT } from "./schema";

/** One source of truth for timing: scene starts (with transition overlaps) and the SFX cue list. */

export const transitionOf = (s: SceneT, i: number, T: number) => (i === 0 || s.transitionIn === "cut" ? 0 : T);

export const sceneStarts = (props: DocumentaryPropsT): number[] => {
  const starts: number[] = [];
  let clock = 0;
  props.scenes.forEach((s, i) => {
    clock -= transitionOf(s, i, props.transitionFrames);
    starts.push(Math.max(0, clock));
    clock += s.durationInFrames;
  });
  return starts;
};

/** Frames of the main timeline (scene 0 .. end), WITHOUT the intro: sceneStarts/sfxCues are relative to scene 0
 *  because Documentary plays the whole timeline inside <Sequence from={introFrames}>. */
export const mainFrames = (props: DocumentaryPropsT): number => {
  const starts = sceneStarts(props);
  const last = props.scenes.length - 1;
  return last < 0 ? 1 : starts[last] + props.scenes[last].durationInFrames;
};

export const introFrames = (props: DocumentaryPropsT): number => props.intro?.frames ?? 0;

/** The whole video: intro (glimpse + sting) + main timeline. Python twin: motion_engine._scene_starts adds the intro. */
export const totalFrames = (props: DocumentaryPropsT): number => introFrames(props) + mainFrames(props);

export type Cue = { frame: number; sfx: string; volume: number };

const TRANSITION_SFX: Record<string, [string, number] | undefined> = {
  whip: undefined, paper: ["paper_slide", 0.9], burn: ["shutter", 0.8], fade: undefined, cut: undefined,
};

/** Every visual event gets its foley automatically, so picture and sound can't drift apart. */
export const sfxCues = (props: DocumentaryPropsT): Cue[] => {
  const fps = props.fps;
  const starts = sceneStarts(props);
  const cues: Cue[] = [];
  props.scenes.forEach((s, i) => {
    const t0 = starts[i];
    const at = (sec: number) => t0 + Math.round(sec * fps);
    const tr = i > 0 ? TRANSITION_SFX[s.transitionIn] : undefined;
    if (tr) cues.push({ frame: Math.max(0, t0 - 4), sfx: tr[0], volume: tr[1] });
    if (s.chapter) cues.push({ frame: t0 + props.transitionFrames, sfx: "bass_hit", volume: 0.55 });
    if (s.reveal) cues.push({ frame: t0 + props.transitionFrames, sfx: "bass_hit", volume: 1 });
    // the "wait for it" swell builds into every reveal after the hook and ends exactly on the bass hit
    if (s.reveal && i > 0) cues.push({ frame: Math.max(0, t0 + props.transitionFrames - Math.round(1.6 * fps)), sfx: "riser", volume: 0.45 });
    s.shots?.forEach((sh, k) => {
      if (sh.label) cues.push({ frame: t0 + sh.from + (sh.labelAt ?? 6), sfx: "ui_pop", volume: 0.6 }); // on its spoken word (build._sync_labels)
      if (sh.inset) cues.push({ frame: t0 + sh.from + 10, sfx: "paper_slide", volume: 0.5 });
    });
    if (s.badge && s.type !== "story") cues.push({ frame: t0 + 8, sfx: "ui_pop", volume: 0.6 });
    if (s.photo?.era === "archival") cues.push({ frame: t0 + 6, sfx: "shutter", volume: 0.5 });
    s.document?.highlights.forEach((h) => cues.push({ frame: at(h.at), sfx: "marker", volume: 0.7 }));
    if (s.document?.headline) cues.push({ frame: t0 + 6, sfx: "paper_slide", volume: 0.5 });
    s.map?.pins.forEach((p) => cues.push({ frame: at(p.at), sfx: "ui_pop", volume: 0.7 }));
    s.map?.routes.forEach((r) => cues.push({ frame: at(r.at), sfx: "whoosh_soft", volume: 0.6 }));
    if (s.split) cues.push({ frame: at(s.split.at), sfx: "whoosh_soft", volume: 0.7 });
    s.checklist?.items.forEach((it) => cues.push({ frame: at(it.at), sfx: it.ok ? "tick" : "tick_low", volume: 0.8 }));
  });
  return cues.sort((a, b) => a.frame - b.frame);
};
