import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { DocumentaryPropsT } from "../schema";
import { inter } from "../theme";

type IntroT = NonNullable<DocumentaryPropsT["intro"]>;
type GlimpseT = IntroT["glimpse"][number];

/** One glimpse shot: a fast push-in, a white flash on the cut, its keyword slammed on (trailer grammar). */
const GlimpseShot: React.FC<{ g: GlimpseT; len: number; i: number }> = ({ g, len, i }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const k = frame / Math.max(1, len);
  const scale = 1.06 + 0.12 * k;
  const dx = (i % 2 ? -1 : 1) * 30 * k;
  const flash = interpolate(frame, [0, 4], [0.85, 0], { extrapolateRight: "clamp" });
  const pop = spring({ frame: frame - 4, fps, config: { damping: 11, stiffness: 220, mass: 0.5 } });
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <AbsoluteFill style={{ transform: `scale(${scale}) translateX(${dx}px)` }}>
        {g.video ? (
          <OffthreadVideo src={staticFile(g.video)} muted
            trimBefore={g.videoFrom ? Math.round(g.videoFrom * fps) : undefined}
            style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        ) : (
          <Img src={staticFile(g.src)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        )}
      </AbsoluteFill>
      {/* teaser grade: crushed, slightly desaturated, heavy vignette */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 35%, rgba(0,0,0,0.78) 100%)" }} />
      {g.label && (
        <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 170 }}>
          <div style={{ fontFamily: inter, fontWeight: 800, fontSize: 104, letterSpacing: 6, color: "#fff",
            textShadow: "0 6px 30px rgba(0,0,0,0.9)", transform: `scale(${1.5 - 0.5 * pop})`, opacity: pop }}>
            {g.label}
          </div>
        </AbsoluteFill>
      )}
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
    </AbsoluteFill>
  );
};

/** The channel sting: the emblem lands out of a star field with a bass hit, a light sweep crosses it, then black. */
const Sting: React.FC<{ logo: string; len: number }> = ({ logo, len }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const land = spring({ frame, fps, config: { damping: 13, stiffness: 120, mass: 0.8 } });
  const size = 640;
  const sweep = interpolate(frame, [fps * 0.7, fps * 1.6], [-1.2, 1.4], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const glow = 0.55 + 0.45 * Math.sin((frame / fps) * Math.PI * 1.4);
  const out = interpolate(frame, [len - 10, len], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const stars = Array.from({ length: 90 }, (_, n) => ({
    x: random(`sx${n}`) * 1920, y: random(`sy${n}`) * 1080, r: 0.6 + random(`sr${n}`) * 1.8, tw: random(`st${n}`) * 6,
  }));
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, #1a1208 0%, #050505 70%)", opacity: out }}>
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        {stars.map((s, n) => (
          <circle key={n} cx={s.x} cy={s.y - frame * 0.25 * s.r} r={s.r} fill="#fde68a"
            opacity={0.25 + 0.35 * Math.abs(Math.sin(frame / 12 + s.tw))} />
        ))}
      </svg>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
        <div style={{ width: size, height: size, borderRadius: "50%", position: "relative", overflow: "hidden",
          transform: `scale(${0.55 + 0.45 * land}) rotate(${(1 - land) * -8}deg)`,
          filter: `blur(${(1 - land) * 14}px)`, opacity: Math.min(1, land * 1.6),
          boxShadow: `0 0 ${60 + 50 * glow}px ${10 + 12 * glow}px rgba(245,158,11,${0.35 + 0.25 * glow})` }}>
          <Img src={staticFile(logo)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          {/* light sweep across the emblem */}
          <div style={{ position: "absolute", inset: 0,
            background: "linear-gradient(105deg, transparent 35%, rgba(255,244,214,0.0) 38%, rgba(255,244,214,0.75) 50%, rgba(255,244,214,0.0) 62%, transparent 65%)",
            transform: `translateX(${sweep * size}px)` }} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** Glimpse (a few of the video's best moving shots, fast) -> channel sting. Sound: whooshes on the cuts, a riser
 *  into the logo, the bass hit as it lands, the music bed under it all. */
export const Intro: React.FC<{ intro: IntroT; music?: string; musicVolume: number; sfxVolume: number }> = ({ intro, music, musicVolume, sfxVolume }) => {
  const { fps } = useVideoConfig();
  const n = intro.glimpse.length;
  const G = n ? intro.glimpseFrames : 0;
  const per = n ? Math.floor(G / n) : 0;
  const stingLen = intro.frames - G;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {intro.glimpse.map((g, i) => (
        <Sequence key={i} from={i * per} durationInFrames={i === n - 1 ? G - i * per : per}>
          <GlimpseShot g={g} len={per} i={i} />
          <Audio src={staticFile("sfx/whoosh_soft.wav")} volume={sfxVolume * 0.8} />
        </Sequence>
      ))}
      {G > fps * 1.6 && (
        <Sequence from={G - Math.round(fps * 1.6)} durationInFrames={fps * 3}>
          <Audio src={staticFile("sfx/riser.wav")} volume={sfxVolume * 0.6} />
        </Sequence>
      )}
      <Sequence from={G} durationInFrames={stingLen}>
        <Sting logo={intro.logo} len={stingLen} />
        <Audio src={staticFile("sfx/bass_hit.wav")} volume={sfxVolume * 1.1} />
        <Audio src={staticFile("sfx/whoosh.wav")} volume={sfxVolume * 0.6} />
      </Sequence>
      {music && (
        <Sequence durationInFrames={intro.frames}>
          <Audio src={staticFile(music)} volume={(f) => musicVolume * 1.8 *
            Math.max(0, Math.min(1, f / (fps * 0.4), (intro.frames - f) / (fps * 0.6)))} />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};
