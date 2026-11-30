import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { DocumentaryPropsT, SceneT } from "./schema";
import { sceneStarts, sfxCues, totalFrames, transitionOf } from "./timeline";
import { presentationFor } from "./transitions";
import { Background } from "./components/Background";
import { ParallaxPhoto } from "./components/ParallaxPhoto";
import { DocumentHighlight } from "./components/DocumentHighlight";
import { RouteMap } from "./components/RouteMap";
import { Story } from "./components/Story";
import { AnchorBadge, Captions, ChapterCard, Checklist, SplitCompare } from "./components/Overlays";

/** Layers A (surface) -> B (hero media) -> C (vector telemetry) -> D (anchor badge) + captions. */
const SceneView: React.FC<{ scene: SceneT; index: number; captions: boolean }> = ({ scene, index, captions }) => {
  const d = scene.durationInFrames;
  return (
    <AbsoluteFill>
      <Background kind={scene.type === "map" || scene.type === "story" || scene.photo?.frame === "full" ? "none" : scene.background} seed={index + 3} />
      {scene.type === "story" && scene.shots && <Story shots={scene.shots} duration={d} />}
      {scene.type === "photo" && scene.photo && <ParallaxPhoto photo={scene.photo} duration={d} />}
      {scene.type === "document" && scene.document && <DocumentHighlight doc={scene.document} duration={d} />}
      {scene.type === "map" && scene.map && <RouteMap map={scene.map} duration={d} />}
      {scene.type === "split" && scene.split && <SplitCompare split={scene.split} duration={d} />}
      {scene.type === "checklist" && scene.checklist && <Checklist list={scene.checklist} />}
      {scene.type === "chapter" && scene.chapter && <ChapterCard chapter={scene.chapter} duration={d} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.55) 100%)" }} />
      {scene.badge && scene.type !== "story" && scene.type !== "photo" && <AnchorBadge text={scene.badge} duration={d} />}
      {captions && <Captions words={scene.words} />}
    </AbsoluteFill>
  );
};

export const Documentary: React.FC<DocumentaryPropsT> = (props) => {
  const starts = sceneStarts(props);
  const total = totalFrames(props);
  const T = props.transitionFrames;
  // music ducks under the narration and swells back in the pauses (0.3 s ramps)
  const speech = props.scenes.flatMap((s, i) =>
    s.words.length ? [[starts[i] + s.words[0].t * props.fps, starts[i] + s.words[s.words.length - 1].e * props.fps]] : []);
  const ramp = props.fps * 0.3;
  const duck = (f: number) => {
    let inSpeech = 0;
    for (const [a, b] of speech) {
      inSpeech = Math.max(inSpeech, Math.min(1, (f - (a - ramp)) / ramp, ((b + ramp) - f) / ramp));
    }
    return 1 - (1 - props.musicDuck) * Math.max(0, inSpeech);
  };
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <TransitionSeries>
        {props.scenes.map((s, i) => {
          const tr = transitionOf(s, i, T);
          return (
            <React.Fragment key={s.id}>
              {tr > 0 && <TransitionSeries.Transition presentation={presentationFor(s.transitionIn)} timing={linearTiming({ durationInFrames: tr })} />}
              <TransitionSeries.Sequence durationInFrames={s.durationInFrames}>
                <SceneView scene={s} index={i} captions={props.captions} />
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

      {props.music && (
        <Audio src={staticFile(props.music)} loop
          volume={(f) => props.musicVolume * duck(f) * Math.min(1, f / (props.fps * 2.5), (total - f) / (props.fps * 2.5))} />
      )}

      {sfxCues(props).map((c, i) => (
        <Sequence key={`s${i}`} from={c.frame} durationInFrames={props.fps * 3}>
          <Audio src={staticFile(`sfx/${c.sfx}.wav`)} volume={props.sfxVolume * c.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
