import React from "react";
import { AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { DocumentaryPropsT, SceneT } from "./schema";
import { introFrames, mainFrames, sceneStarts, sfxCues, transitionOf } from "./timeline";
import { Intro } from "./components/Intro";
import { presentationFor } from "./transitions";
import { Background } from "./components/Background";
import { ParallaxPhoto } from "./components/ParallaxPhoto";
import { DocumentHighlight } from "./components/DocumentHighlight";
import { RouteMap } from "./components/RouteMap";
import { Story } from "./components/Story";
import { AnchorBadge, Captions, ChapterCard, Checklist, RomanCaptions, SplitCompare } from "./components/Overlays";
import { ArcCtx } from "./components/arc";

/** Layers A (surface) -> B (hero media) -> C (vector telemetry) -> D (anchor badge) + captions. */
const SceneView: React.FC<{ scene: SceneT; index: number; captions: boolean; roman: boolean }> = ({ scene, index, captions, roman }) => {
  const d = scene.durationInFrames;
  const frame = useCurrentFrame();
  const still = scene.type !== "story" && scene.type !== "photo";
  const k = interpolate(frame, [0, Math.max(1, d)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const push = 1 + 0.06 * scene.energy * k;
  const dx = (index % 2 ? -1 : 1) * 18 * k, dy = -10 * k;
  return (
    <ArcCtx.Provider value={scene.energy}>
    <AbsoluteFill style={{ filter: scene.tone !== 1 ? `brightness(${scene.tone})` : undefined }}>
      {/* QA b_motion (2026-12-16): graphic scenes held a still frame > 2 s after their build-in. A slow camera push
          (0 -> 6 % zoom + drift) over the whole scene keeps every frame moving; story/photo scenes move on their own. */}
      <AbsoluteFill style={{ transform: still ? `scale(${push}) translate(${dx}px, ${dy}px)` : undefined }}>
        {scene.backdrop ? (
          /* no text on a blank screen (owner 2026-12-19): the card sits on the story's own picture */
          <AbsoluteFill style={{ overflow: "hidden" }}>
            <Img src={staticFile(scene.backdrop)} style={{ width: "100%", height: "100%", objectFit: "cover",
              filter: "brightness(0.42) saturate(0.9)" }} />
          </AbsoluteFill>
        ) : (
          <Background kind={scene.type === "map" || scene.type === "story" || scene.photo?.frame === "full" ? "none" : scene.background} seed={index + 3} />
        )}
        {scene.type === "story" && scene.shots && <Story shots={scene.shots} duration={d} />}
        {scene.type === "photo" && scene.photo && <ParallaxPhoto photo={scene.photo} duration={d} />}
        {scene.type === "document" && scene.document && <DocumentHighlight doc={scene.document} duration={d} />}
        {scene.type === "map" && scene.map && <RouteMap map={scene.map} duration={d} />}
        {scene.type === "split" && scene.split && <SplitCompare split={scene.split} duration={d} />}
        {scene.type === "checklist" && scene.checklist && <Checklist list={scene.checklist} />}
        {scene.type === "chapter" && scene.chapter && <ChapterCard chapter={scene.chapter} duration={d} />}
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.55) 100%)" }} />
      {scene.badge && scene.type !== "story" && scene.type !== "photo" && <AnchorBadge text={scene.badge} duration={d} />}
      {captions && <Captions words={scene.words} />}
      {/* ThinkDeep shows the English-letter line on some beats, not all: every 3rd story/photo beat + every reveal */}
      {!captions && roman && scene.roman && (scene.type === "story" || scene.type === "photo") && (scene.reveal || index % 3 === 0)
        && <RomanCaptions roman={scene.roman} words={scene.words} />}
    </AbsoluteFill>
    </ArcCtx.Provider>
  );
};

/** Consecutive scenes with the same ambience bed play as ONE looping track (no restart at every cut). */
const AMB_GAIN: Record<string, number> = { fire: 2.4, temple: 0.9, water: 0.9 };
const ambienceRuns = (props: DocumentaryPropsT, starts: number[]) => {
  const runs: { bed: string; from: number; len: number }[] = [];
  props.scenes.forEach((s, i) => {
    const end = starts[i] + s.durationInFrames;
    const last = runs[runs.length - 1];
    if (s.ambience && last && last.bed === s.ambience && last.from + last.len >= starts[i] - 2) {
      last.len = end - last.from;
    } else if (s.ambience) {
      runs.push({ bed: s.ambience, from: starts[i], len: s.durationInFrames });
    }
  });
  return runs;
};

export const Documentary: React.FC<DocumentaryPropsT> = (props) => {
  const starts = sceneStarts(props);
  const total = mainFrames(props);   // local frames: everything below plays inside the intro offset
  const I = introFrames(props);
  const T = props.transitionFrames;
  // music ducks under the narration and swells back in the pauses (0.3 s ramps)
  const speech = props.scenes.flatMap((s, i) =>
    s.words.length ? [[starts[i] + s.words[0].t * props.fps, starts[i] + s.words[s.words.length - 1].e * props.fps]] : []);
  const ramp = props.fps * 0.3;
  const energyAt = (f: number) => {
    let e = 1;
    for (let i = 0; i < starts.length && starts[i] <= f; i++) e = props.scenes[i].energy ?? 1;
    return e;
  };
  const duck = (f: number) => {
    let inSpeech = 0;
    for (const [a, b] of speech) {
      inSpeech = Math.max(inSpeech, Math.min(1, (f - (a - ramp)) / ramp, ((b + ramp) - f) / ramp));
    }
    const talk = Math.max(0, inSpeech);
    // the pauses of high-energy scenes (hook, climax: motion_engine._arc >= 1) swell up to +2.5 dB; under the voice
    // the level never changes, so voice-over-music QA holds. Calm stretches keep the low bed (AIR Media-Tech's
    // long-form study: calm sections low, builds louder; Cutting 2016: intensity rises with the climax)
    const lift = 1 + 0.33 * Math.max(0, Math.min(1, (energyAt(f) - 1) / 0.4)) * (1 - talk);
    return (1 - (1 - props.musicDuck) * talk) * lift * revealDip(f);
  };
  // "silence before the payoff": the music drops to 20 % over the 0.7 s before each reveal lands (under the riser),
  // then returns over 0.4 s with the hit. Tense music drives suspense arousal (Bente et al. 2022, skin conductance);
  // the drop makes the reveal's hit the loudest moment around it.
  const reveals = props.scenes.flatMap((s, i) => (s.reveal && i > 0 ? [starts[i] + T] : []));
  const revealDip = (f: number) => {
    let m = 1;
    for (const r of reveals) {
      const pre = props.fps * 0.7, post = props.fps * 0.4;
      if (f > r - pre - 6 && f < r + post) {
        const down = Math.min(1, Math.max(0, (f - (r - pre - 6)) / 6));        // 0.1 s fade down
        const up = f < r ? 0 : Math.min(1, (f - r) / post);                    // back up after the hit
        m = Math.min(m, 1 - 0.8 * down * (1 - up));
      }
    }
    return m;
  };
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {props.intro && I > 0 && (
        <Sequence durationInFrames={I}>
          <Intro intro={props.intro} music={props.music ?? props.musicCues[0]?.src} musicVolume={props.musicVolume}
            sfxVolume={props.sfxVolume} />
        </Sequence>
      )}
      <Sequence from={I}>
      <TransitionSeries>
        {props.scenes.map((s, i) => {
          const tr = transitionOf(s, i, T);
          return (
            <React.Fragment key={s.id}>
              {tr > 0 && <TransitionSeries.Transition presentation={presentationFor(s.transitionIn)} timing={linearTiming({ durationInFrames: tr })} />}
              <TransitionSeries.Sequence durationInFrames={s.durationInFrames}>
                <SceneView scene={s} index={i} captions={props.captions} roman={props.romanCaptions} />
              </TransitionSeries.Sequence>
            </React.Fragment>
          );
        })}
      </TransitionSeries>

      {/* narration: each scene's voice starts once its transition has landed */}
      {props.scenes.map((s, i) =>
        s.voice ? (
          <Sequence key={`v${s.id}`} from={starts[i] + transitionOf(s, i, T)} durationInFrames={s.durationInFrames}>
            <Audio src={staticFile(s.voice)} />
          </Sequence>
        ) : null,
      )}

      {props.music && props.musicCues.length < 2 && (
        <Audio src={staticFile(props.music)} loop
          volume={(f) => props.musicVolume * duck(f) * Math.min(1, f / (props.fps * 2.5), (total - f) / (props.fps * 2.5))} />
      )}
      {props.musicCues.length > 1 && props.musicCues.map((c, k) => {
        // each act's track crossfades over XF frames centred on its chapter card; duck/dip use the global frame
        const XF = props.fps * 2.5;
        const from = k === 0 ? 0 : Math.max(0, starts[c.scene] - XF / 2);
        const to = k + 1 < props.musicCues.length ? starts[props.musicCues[k + 1].scene] + XF / 2 : total;
        const len = Math.max(1, Math.round(to - from));
        return (
          <Sequence key={`m${k}`} from={Math.round(from)} durationInFrames={len}>
            {/* the act's first strong hit lands as the chapter title appears (card start + transition) */}
            <Audio src={staticFile(c.src)} loop
              trimBefore={k > 0 && c.onset > 0
                ? Math.max(0, Math.round(c.onset * props.fps - (starts[c.scene] + T - from))) : undefined}
              volume={(f) => {
                const g = f + from;
                const fin = k === 0 ? Math.min(1, g / XF) : Math.min(1, f / XF);
                const fout = k + 1 < props.musicCues.length ? Math.min(1, (len - f) / XF) : Math.min(1, (total - g) / XF);
                return props.musicVolume * duck(g) * Math.max(0, Math.min(fin, fout));
              }} />
          </Sequence>
        );
      })}

      {ambienceRuns(props, starts).map((r) => (
        /* J-cut: the bed starts 0.4 s before its picture, so the sound leads the cut (Smith & Martin-Portugues
           Santacreu 2017: edit blindness mostly disappeared without audio; continuous sound carries the cut) */
        <Sequence key={`a${r.from}`} from={Math.max(0, r.from - Math.round(props.fps * 0.4))}
          durationInFrames={r.len + Math.min(r.from, Math.round(props.fps * 0.4))}>
          <Audio src={staticFile(`sfx/amb_${r.bed}.wav`)} loop
            volume={(f) => props.ambienceVolume * (AMB_GAIN[r.bed] ?? 1) *
              Math.min(1, f / (props.fps * 0.8), (r.len - f) / (props.fps * 0.8))} />
        </Sequence>
      ))}

      {sfxCues(props).map((c, i) => (
        <Sequence key={`s${i}`} from={c.frame} durationInFrames={props.fps * 3}>
          <Audio src={staticFile(`sfx/${c.sfx}.wav`)} volume={props.sfxVolume * c.volume} />
        </Sequence>
      ))}
      </Sequence>
    </AbsoluteFill>
  );
};
