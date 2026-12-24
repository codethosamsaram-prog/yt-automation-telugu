import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { DocumentaryPropsT } from "../schema";
import { inter } from "../theme";

type IntroT = NonNullable<DocumentaryPropsT["intro"]>;
type GlimpseT = IntroT["glimpse"][number];

/** One montage cut (owner 2026-12-20 "next level: many clips swapped in milliseconds"). Trailer grammar on a beat grid
 *  (build.GLIMPSE_GRID, the music hits on every cut): a zoom PUNCH that eases out, a camera shake on the big hits, an
 *  RGB split + over-exposed first frame on the fast ones, a slammed keyword on the bar starts. */
const Cut: React.FC<{ g: GlimpseT; i: number }> = ({ g, i }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const len = g.len ?? 8;
  const big = len >= 12;
  const fast = len <= 4;
  const k = Math.min(1, frame / Math.max(1, len));
  const punch = (big ? 1.28 : 1.18) - (big ? 0.16 : 0.1) * (1 - Math.pow(1 - k, 3));
  const dir = i % 2 ? -1 : 1;
  const shakeAmt = big ? Math.max(0, 1 - frame / 6) * 22 : fast ? 8 : 4;
  const sx = (random(`x${i}-${frame}`) - 0.5) * shakeAmt, sy = (random(`y${i}-${frame}`) - 0.5) * shakeAmt;
  const rot = big ? dir * 1.2 * (1 - k) : 0;
  const exposure = frame === 0 ? (big ? 2.2 : 1.6) : frame === 1 ? 1.25 : 1;
  const split = fast || frame < 2 ? (fast ? 14 : 10) : 0;
  const media = (style: React.CSSProperties) => g.video ? (
    <OffthreadVideo src={staticFile(g.video)} muted playbackRate={big ? 1 : 1.5}
      trimBefore={g.videoFrom ? Math.round(g.videoFrom * fps) : undefined}
      style={{ width: "100%", height: "100%", objectFit: "cover", ...style }} />
  ) : (
    <Img src={staticFile(g.src)} style={{ width: "100%", height: "100%", objectFit: "cover", ...style }} />
  );
  const pop = spring({ frame, fps, config: { damping: 10, stiffness: 260, mass: 0.45 } });
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <AbsoluteFill style={{ transform: `translate(${sx + dir * 24 * k}px, ${sy}px) scale(${punch}) rotate(${rot}deg)`,
        filter: `brightness(${exposure}) contrast(1.18) saturate(1.15)` }}>
        {media({})}
        {/* RGB split: a red and a cyan copy pushed apart (stills only: three video decodes are too slow) */}
        {split > 0 && !g.video && (
          <>
            <AbsoluteFill style={{ mixBlendMode: "screen", opacity: 0.55, transform: `translateX(${split}px)`,
              filter: "sepia(1) saturate(8) hue-rotate(-50deg)" }}>{media({})}</AbsoluteFill>
            <AbsoluteFill style={{ mixBlendMode: "screen", opacity: 0.55, transform: `translateX(${-split}px)`,
              filter: "sepia(1) saturate(8) hue-rotate(150deg)" }}>{media({})}</AbsoluteFill>
          </>
        )}
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 30%, rgba(0,0,0,0.8) 100%)" }} />
      {g.label && big && (
        <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
          <div style={{ fontFamily: inter, fontWeight: 800, fontSize: 150, letterSpacing: 10 - 6 * pop, color: "#fff",
            textShadow: "0 0 40px rgba(245,158,11,0.65), 0 8px 30px rgba(0,0,0,0.95)",
            transform: `scale(${2.2 - 1.2 * pop})`, opacity: Math.min(1, pop * 1.4) }}>
            {g.label}
          </div>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

/** The channel sting: the emblem SLAMS in on the BRAAM: shockwave ring, spark burst, shake, glow, light sweep. */
const Sting: React.FC<{ logo: string; len: number }> = ({ logo, len }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const land = spring({ frame, fps, config: { damping: 15, stiffness: 240, mass: 0.6 } });   // a firm slam, small overshoot
  const size = 660;
  const shake = Math.max(0, 1 - frame / 9) * 26;
  const sx = (random(`sx${frame}`) - 0.5) * shake, sy = (random(`sy${frame}`) - 0.5) * shake;
  const flash = interpolate(frame, [0, 5], [0.9, 0], { extrapolateRight: "clamp" });
  const ring = interpolate(frame, [0, 22], [0.6, 2.6], { extrapolateRight: "clamp" });
  const ringO = interpolate(frame, [0, 22], [0.9, 0], { extrapolateRight: "clamp" });
  const sweep = interpolate(frame, [fps * 0.9, fps * 1.7], [-1.2, 1.4], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const glow = 0.6 + 0.4 * Math.sin((frame / fps) * Math.PI * 1.6);
  const push = 1 + 0.05 * (frame / len);
  const out = interpolate(frame, [len - 10, len], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const sparks = Array.from({ length: 70 }, (_, n) => ({ a: random(`a${n}`) * Math.PI * 2, v: 9 + random(`v${n}`) * 26,
    r: 1.5 + random(`r${n}`) * 3.5 }));
  const stars = Array.from({ length: 110 }, (_, n) => ({ x: random(`stx${n}`) * 1920, y: random(`sty${n}`) * 1080,
    r: 0.6 + random(`str${n}`) * 1.6, tw: random(`stw${n}`) * 6 }));
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, #24170a 0%, #050505 68%)", opacity: out }}>
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        {stars.map((s, n) => (
          <circle key={n} cx={960 + (s.x - 960) * push} cy={540 + (s.y - 540) * push} r={s.r} fill="#fde68a"
            opacity={0.2 + 0.35 * Math.abs(Math.sin(frame / 10 + s.tw))} />
        ))}
        {sparks.map((p, n) => {
          const d = p.v * frame * (1 - Math.min(1, frame / 40) * 0.5);
          return <circle key={`p${n}`} cx={960 + Math.cos(p.a) * (size / 2 * 0.9 + d)} cy={540 + Math.sin(p.a) * (size / 2 * 0.9 + d)}
            r={p.r} fill="#fbbf24" opacity={Math.max(0, 1 - frame / 34)} />;
        })}
        <circle cx={960} cy={540} r={(size / 2) * ring} fill="none" stroke="#fcd34d" strokeWidth={10 * ringO + 1} opacity={ringO} />
      </svg>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", transform: `translate(${sx}px, ${sy}px) scale(${push})` }}>
        <div style={{ width: size, height: size, borderRadius: "50%", position: "relative", overflow: "hidden",
          transform: `scale(${1.9 - 0.9 * land})`, opacity: Math.min(1, frame / 2),
          boxShadow: `0 0 ${70 + 60 * glow}px ${14 + 14 * glow}px rgba(245,158,11,${0.38 + 0.25 * glow})` }}>
          <Img src={staticFile(logo)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          <div style={{ position: "absolute", inset: 0,
            background: "linear-gradient(105deg, transparent 35%, rgba(255,244,214,0) 38%, rgba(255,244,214,0.75) 50%, rgba(255,244,214,0) 62%, transparent 65%)",
            transform: `translateX(${sweep * size}px)` }} />
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
    </AbsoluteFill>
  );
};

/** Cold-open montage (beat grid) -> black DROP -> channel sting, all on the channel's own track (intro_bgm.py). */
export const Intro: React.FC<{ intro: IntroT }> = ({ intro }) => {
  const frame = useCurrentFrame();
  const starts: number[] = [];
  intro.glimpse.reduce((at, g) => { starts.push(at); return at + (g.len ?? 8); }, 0);
  const G = intro.glimpseFrames;
  const stingLen = intro.frames - G;
  // cinematic 2.39:1 bars during the montage, opening as the logo lands
  const bar = G > 0 ? interpolate(frame, [G - 2, G + 6], [138, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {intro.glimpse.map((g, i) => (
        <Sequence key={i} from={starts[i]} durationInFrames={g.len ?? 8}>
          <Cut g={g} i={i} />
        </Sequence>
      ))}
      <Sequence from={G} durationInFrames={stingLen}>
        <Sting logo={intro.logo} len={stingLen} />
      </Sequence>
      <AbsoluteFill style={{ pointerEvents: "none" }}>
        <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: bar, background: "#000" }} />
        <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: bar, background: "#000" }} />
      </AbsoluteFill>
      {/* right after the hook (no montage) the logo hit was 3 dB louder than the narrator (render 49): half as loud there */}
      {intro.bgm && (
        <Sequence durationInFrames={intro.frames}>
          <Audio src={staticFile(intro.bgm)} trimBefore={intro.bgmSkip || undefined}
            volume={(f) => (G > 0 ? 0.95 : 0.5) * Math.max(0, Math.min(1, (intro.frames - f) / 12))} />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};
