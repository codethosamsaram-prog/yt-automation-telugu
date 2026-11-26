import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { C } from "../theme";

/** Layer A: procedural surfaces (SVG filters), resolution-independent and never visibly repeating. */
export const Background: React.FC<{ kind: "grid" | "desk" | "topo" | "none"; seed: number }> = ({ kind, seed }) => {
  const frame = useCurrentFrame();
  const { width, height, fps } = useVideoConfig();
  if (kind === "none") return <AbsoluteFill style={{ background: C.bg }} />;
  const drift = (frame / fps) * 6; // the surface itself breathes a few px per second

  if (kind === "grid") {
    return (
      <AbsoluteFill style={{ background: C.bg }}>
        <AbsoluteFill
          style={{
            backgroundImage: `linear-gradient(${C.grid} 1px, transparent 1px), linear-gradient(90deg, ${C.grid} 1px, transparent 1px)`,
            backgroundSize: "64px 64px",
            backgroundPosition: `${drift}px ${drift * 0.5}px`,
          }}
        />
        <AbsoluteFill
          style={{
            backgroundImage: `linear-gradient(rgba(148,163,184,0.12) 1px, transparent 1px), linear-gradient(90deg, rgba(148,163,184,0.12) 1px, transparent 1px)`,
            backgroundSize: "320px 320px",
            backgroundPosition: `${drift}px ${drift * 0.5}px`,
          }}
        />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 35%, rgba(0,0,0,0.75) 100%)" }} />
      </AbsoluteFill>
    );
  }

  if (kind === "desk") {
    return (
      <AbsoluteFill>
        <svg width={width} height={height}>
          <filter id={`wood${seed}`}>
            <feTurbulence type="fractalNoise" baseFrequency="0.004 0.09" numOctaves={4} seed={seed} />
            <feColorMatrix
              type="matrix"
              values="0 0 0 0.38 0.20  0 0 0 0.22 0.11  0 0 0 0.12 0.05  0 0 0 0 1"
            />
          </filter>
          <rect width="100%" height="100%" filter={`url(#wood${seed})`} />
        </svg>
        {/* warm desk lamp from the top left, ambient shadow at the edges */}
        <AbsoluteFill style={{ background: "radial-gradient(ellipse at 28% 18%, rgba(255,214,150,0.28), transparent 55%)" }} />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 40%, rgba(0,0,0,0.7) 100%)" }} />
      </AbsoluteFill>
    );
  }

  // topo: contour bands from posterised turbulence, then edge-detected into thin lines
  return (
    <AbsoluteFill style={{ background: "#07090C" }}>
      <svg width={width} height={height} style={{ transform: `translate(${-drift}px, 0) scale(1.05)` }}>
        <filter id={`topo${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.0025" numOctaves={3} seed={seed} />
          <feComponentTransfer>
            <feFuncR type="discrete" tableValues="0 0.12 0.24 0.36 0.48 0.6 0.72 0.84 1" />
          </feComponentTransfer>
          <feColorMatrix type="matrix" values="1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1" />
          <feConvolveMatrix order="3" kernelMatrix="-1 -1 -1 -1 8 -1 -1 -1 -1" />
          <feColorMatrix type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.55  0 0 0 0 0.6  6 0 0 0 0" />
        </filter>
        <rect width="100%" height="100%" filter={`url(#topo${seed})`} opacity={0.5} />
      </svg>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 30%, rgba(0,0,0,0.8) 100%)" }} />
    </AbsoluteFill>
  );
};

/** 16 mm grain + gate weave + flicker for archival scenes. */
export const FilmGrain: React.FC<{ strength?: number }> = ({ strength = 1 }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const seed = frame % 97;
  const flicker = 0.92 + 0.08 * Math.sin(frame * 1.7) * Math.sin(frame * 0.37);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", mixBlendMode: "overlay", opacity: 0.55 * strength * flicker }}>
      <svg width={width} height={height}>
        <filter id={`grain${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} seed={seed} />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="100%" height="100%" filter={`url(#grain${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};

/** Gate weave: the whole archival frame jitters by a pixel or two, like a projector. */
export const useGateWeave = (on: boolean) => {
  const frame = useCurrentFrame();
  if (!on) return "none";
  const x = Math.sin(frame * 0.9) * 0.8 + Math.sin(frame * 2.3) * 0.4;
  const y = Math.cos(frame * 0.7) * 1.1;
  return `translate(${x}px, ${y}px)`;
};
