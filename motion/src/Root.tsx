import React from "react";
import { Composition } from "remotion";
import { Documentary, ShortView } from "./Documentary";
import { DocumentaryProps, DocumentaryPropsT } from "./schema";
import { totalFrames } from "./timeline";

const empty: DocumentaryPropsT = {
  fps: 60, transitionFrames: 18, musicVolume: 0.12, musicDuck: 0.45, sfxVolume: 0.35, ambienceVolume: 0.03, musicCues: [], captionFont: "Noto Sans Telugu", captions: false, romanCaptions: false, scenes: [],
};

/** Always rendered with --props=<file> (pipeline/build.py writes it); duration comes from the scenes. */
export const Root: React.FC = () => (
  <>
    <Composition
      id="ShortView"
      component={ShortView}
      schema={DocumentaryProps}
      defaultProps={empty}
      width={1080}
      height={1920}
      fps={30}
      durationInFrames={60}
      calculateMetadata={({ props: raw }) => {
        const props = DocumentaryProps.parse(raw);
        return { props, durationInFrames: Math.max(1, props.short?.len ?? 1), fps: props.fps };
      }}
    />
  <Composition
    id="Documentary"
    component={Documentary}
    schema={DocumentaryProps}
    defaultProps={empty}
    width={1920}
    height={1080}
    fps={60}
    durationInFrames={60}
    calculateMetadata={({ props: raw }) => {
      // --props JSON is NOT run through the schema by Remotion, so zod defaults (route colour, pin
      // timing...) would silently be undefined. Parse once here: fills defaults, fails loudly on bad JSON.
      const props = DocumentaryProps.parse(raw);
      return { props, durationInFrames: Math.max(1, totalFrames(props)), fps: props.fps };
    }}
  />
  </>
);
