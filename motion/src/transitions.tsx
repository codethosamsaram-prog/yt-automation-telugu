import React from "react";
import { AbsoluteFill } from "remotion";
import type { TransitionPresentation, TransitionPresentationComponentProps } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";

type NoProps = Record<string, never>;

/** Whip-pan: both frames fly sideways with a velocity-scaled motion blur (jump in place or time). */
const Whip: React.FC<TransitionPresentationComponentProps<NoProps>> = ({ children, presentationProgress: p, presentationDirection }) => {
  const entering = presentationDirection === "entering";
  const x = entering ? (1 - p) * 100 : -p * 100;
  const speed = Math.sin(Math.PI * p); // fastest mid-whip
  return (
    <AbsoluteFill style={{ transform: `translateX(${x}%)`, filter: `blur(${speed * 22}px)` }}>{children}</AbsoluteFill>
  );
};

/** Focus pull into a proof card: the picture softens and the card comes sharp over it. Silent. Replaced the paper page
 *  flip (owner 2026-12-28: no paper editing). */
const Focus: React.FC<TransitionPresentationComponentProps<NoProps>> = ({ children, presentationProgress: p, presentationDirection }) =>
  presentationDirection === "exiting" ? (
    <AbsoluteFill style={{ filter: `blur(${14 * p}px) brightness(${1 - 0.4 * p})` }}>{children}</AbsoluteFill>
  ) : (
    <AbsoluteFill style={{ opacity: p, filter: `blur(${14 * (1 - p)}px)`, transform: `scale(${1.05 - 0.05 * p})` }}>{children}</AbsoluteFill>
  );

/** Film burn: warm light leak blooms over a crossfade (into an archival era). */
const Burn: React.FC<TransitionPresentationComponentProps<NoProps>> = ({ children, presentationProgress: p, presentationDirection }) => {
  const entering = presentationDirection === "entering";
  const flash = Math.sin(Math.PI * p);
  return (
    <AbsoluteFill style={{ opacity: entering ? p : 1 }}>
      {children}
      {entering && (
        <AbsoluteFill style={{ mixBlendMode: "screen", opacity: flash,
          background: "radial-gradient(ellipse at 70% 40%, rgba(255,170,60,0.95), rgba(255,80,20,0.6) 35%, transparent 70%)" }} />
      )}
    </AbsoluteFill>
  );
};

const make = (component: React.FC<TransitionPresentationComponentProps<NoProps>>): TransitionPresentation<NoProps> => ({
  component, props: {} as NoProps,
});

export const presentationFor = (kind: string): TransitionPresentation<any> => {
  switch (kind) {
    case "whip": return make(Whip);
    case "focus": return make(Focus);
    case "burn": return make(Burn);
    default: return fade();
  }
};
