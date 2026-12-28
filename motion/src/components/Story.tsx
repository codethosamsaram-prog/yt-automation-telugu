import React from "react";
import { AbsoluteFill, Img, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Shot } from "../schema";
import { C, expoOut, inter, oswald, POP, telugu } from "../theme";
import { ParallaxPhoto } from "./ParallaxPhoto";

type ShotT = z.infer<typeof Shot>;
const XF = 6; // frames of cross-dissolve between shots inside one beat (a soft cut)

/** Big ThinkDeep-style keyword ("PROTOTYPE"): pops in top-centre, warm gradient, deep shadow. */
export const KeywordLabel: React.FC<{ text: string; sub?: string; duration: number; at?: number }> = ({ text, sub, duration, at = 6 }) => {
  const frame = useCurrentFrame() - (at - 6);   // `at`: pops on its spoken word (build._sync_labels)
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - 6, fps, config: POP });
  const out = interpolate(frame, [duration - 8, duration], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: 86, width: "100%", textAlign: "center", opacity: Math.min(s, out) }}>
      <span style={{
        display: "inline-block", transform: `scale(${0.7 + 0.3 * s})`, fontFamily: `${oswald}, ${telugu}`, fontWeight: 700,
        fontSize: 132, letterSpacing: 4, textTransform: "uppercase", lineHeight: 1,
        backgroundImage: "linear-gradient(180deg, #FFE27A 0%, #FACC15 45%, #F59E0B 100%)",
        WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent",
        filter: "drop-shadow(0 6px 0 rgba(0,0,0,0.85)) drop-shadow(0 0 28px rgba(0,0,0,0.75))",
      }}>{text}</span>
      {sub && (
        /* the Telugu meaning under the English keyword (owner 2026-12-19) */
        <div style={{ marginTop: 10, fontFamily: `${telugu}, ${inter}`, fontWeight: 700, fontSize: 46, color: "#fff",
          textShadow: "0 3px 0 #000, 0 0 18px rgba(0,0,0,0.9)", opacity: interpolate(frame, [12, 22], [0, 1],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>{sub}</div>
      )}
    </div>
  );
};

/** ThinkDeep's base: a tiny "REPRESENTATIONAL" tag top-right on AI pictures. */
const RepTag: React.FC = () => (
  <div style={{ position: "absolute", top: 34, right: 44, fontFamily: inter, fontWeight: 600, fontSize: 17,
    letterSpacing: 3, color: "rgba(255,255,255,0.62)", textShadow: "0 1px 3px rgba(0,0,0,0.9)" }}>REPRESENTATIONAL</div>
);

/** Quote card: big yellow quote marks, the line rising in beside the speaker. */
export const QuoteCard: React.FC<{ text: string; duration: number }> = ({ text, duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - 10, fps, config: { damping: 18, stiffness: 120 } });
  const out = interpolate(frame, [duration - 8, duration], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", right: 110, top: "38%", maxWidth: 820, opacity: Math.min(s, out),
      transform: `translateY(${(1 - s) * 40}px)`, fontFamily: `${telugu}, ${inter}`, fontWeight: 800, fontSize: 64,
      lineHeight: 1.15, color: C.badge, textShadow: "0 4px 0 #000, 0 0 30px rgba(0,0,0,0.9)" }}>
      <span style={{ fontFamily: oswald, fontSize: 120, verticalAlign: "-0.35em", marginRight: 8 }}>“</span>
      {text}
      <span style={{ fontFamily: oswald, fontSize: 120, verticalAlign: "-0.55em", marginLeft: 6 }}>”</span>
    </div>
  );
};

/** Evidence inset: a real archive photo in a thin clean frame that springs in on the right (no paper print, owner 2026-12-28). */
export const InsetCard: React.FC<{ src: string; label?: string; mono?: boolean; duration: number }> = ({ src, label, mono, duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const at = Math.min(Math.round(duration * 0.15), 12);
  const s = spring({ frame: frame - at, fps, config: POP });
  const out = interpolate(frame, [duration - 8, duration], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const drift = interpolate(frame, [at, duration], [1, 1.06], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const { width, height } = useVideoConfig();
  const tall = height > width;
  return (
    <div style={{ position: "absolute", right: tall ? 190 : 96, top: tall ? 600 : 170, width: tall ? 700 : 660, opacity: Math.min(s, out),
      transform: `scale(${0.6 + 0.4 * s})`, transformOrigin: "80% 20%" }}>
      <div style={{ background: "#10141B", borderRadius: 18, overflow: "hidden",
        boxShadow: "0 30px 70px rgba(0,0,0,0.7), 0 0 0 3px rgba(255,255,255,0.85)" }}>
        <div style={{ width: "100%", height: 400, overflow: "hidden" }}>
          <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${drift})`,
            // archive print look: old photos fully b/w, colour photos slightly aged so they read as evidence
            filter: mono ? "grayscale(1) contrast(1.12) brightness(1.02)" : "saturate(0.85) contrast(1.04) sepia(0.08)" }} />
        </div>
        {label && (
          <div style={{ fontFamily: oswald, fontWeight: 700, fontSize: 30, color: "#fff", letterSpacing: 2,
            padding: "8px 16px", textTransform: "uppercase" }}>{label}</div>
        )}
      </div>
    </div>
  );
};

/** One narration beat told with 1-3 AI shots: each shot gets its own parallax move and overlays. */
export const Story: React.FC<{ shots: ShotT[]; duration: number }> = ({ shots, duration }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const tall = height > width;   // a Short: only the picture and the evidence photo; the hook + captions come later
  return (
    <AbsoluteFill>
      {shots.map((sh, k) => {
        const end = k + 1 < shots.length ? shots[k + 1].from + XF : duration;
        const len = Math.max(1, end - sh.from);
        const fadeIn = k === 0 || sh.punch ? 1 : interpolate(frame - sh.from, [0, XF], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        return (
          <Sequence key={k} from={sh.from} durationInFrames={len}>
            <AbsoluteFill style={{ opacity: fadeIn }}>
              {sh.punch ? (
                /* punch-in (build._punch_ins): same picture, hard cut, tighter crop framed a little above centre */
                <AbsoluteFill style={{ transform: `scale(${sh.punch})`,
                  // tighter on the subject (pipeline/saliency.py), else a little above centre
                  transformOrigin: sh.photo.focus ? `${sh.photo.focus[0] * 100}% ${sh.photo.focus[1] * 100}%` : "50% 42%" }}>
                  <ParallaxPhoto photo={sh.photo} duration={len} />
                </AbsoluteFill>
              ) : (
                <ParallaxPhoto photo={sh.photo} duration={len} />
              )}
              <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,0.35) 0%, transparent 28%, transparent 70%, rgba(0,0,0,0.35) 100%)" }} />
              {sh.inset && <InsetCard src={sh.inset.src} mono={sh.inset.mono} duration={len} />  /* owner: no captions on real photos */}
              {sh.label && !tall && <KeywordLabel text={sh.label} sub={sh.labelSub} duration={len - (sh.labelAt ?? 6) + 6} at={sh.labelAt} />}
              {sh.ai && !sh.punch && <RepTag />}
              {sh.quote && !tall && <QuoteCard text={sh.quote} duration={len} />}
            </AbsoluteFill>
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
