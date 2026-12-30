import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Document } from "../schema";
import { C, expoOut, marker, oswald, POP } from "../theme";

type D = z.infer<typeof Document>;

/** Layer B+C: a proof card (dark, straight, rounded: no paper look, owner 2026-12-28) or a real scan; yellow marker sweeps; the camera leans toward each highlight. */
export const DocumentHighlight: React.FC<{ doc: D; duration: number }> = ({ doc, duration }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  // the card has the page's own shape (highlight boxes are fractions of the image), at most 62% wide / 82% high
  const W = doc.aspect ? Math.min(width * 0.62, height * 0.82 * doc.aspect) : width * 0.5;
  const H = doc.aspect ? W / doc.aspect : height * 0.82;

  // camera target: the newest highlight that has started (else the page centre)
  const active = [...doc.highlights].reverse().find((h) => t >= h.at);
  const tx = active ? (0.5 - (active.x + active.w / 2)) * W * 0.55 : 0;
  const ty = active ? (0.5 - (active.y + active.h / 2)) * H * 0.55 : 0;
  const lean = active ? interpolate(t - active.at, [0, 0.8], [0, 1], { easing: expoOut, extrapolateRight: "clamp" }) : 0;
  // a Short: the card already fills ~84 % of the phone's width, so leaning in cut the ends of every line
  // (Kailasa Short 1, 2026-12-24). There it only drifts and moves up/down to the marked line.
  const tall = height > width;
  const wanted = 1 + (tall ? 0.03 : 0.06) * interpolate(frame, [0, duration], [0, 1], { easing: expoOut }) + (tall ? 0 : 0.22 * lean);
  // The card and its headline stay on screen. 2026-12-30: a tall card (82 % of the frame) zoomed to 1.28 was higher than the
  // frame, so the outlet's name, the date and the headline were cut off. `edge` leaves room for the scene's own slow push.
  const edge = height * 0.055;
  const above = doc.headline ? 78 : 0;
  // A Short has its own big title on top (down to ~30 % of the screen) and captions below (from ~68 %). 2026-12-30: the
  // card's headline was drawn under that title, two texts on top of each other (Gandikota's 2nd Short). There the card has
  // no headline and fits the band between them. SHORT_FIT is the scale Documentary.tsx puts around it.
  const SHORT_FIT = 1.35;
  const zoom = tall ? Math.min(wanted, (height * 0.365) / (H * SHORT_FIT))
    : Math.min(wanted, (height - 2 * edge) / (H + above), (width - 2 * edge) / W);
  const keep = (v: number, lo: number, hi: number) => Math.min(Math.max(v, lo), hi);
  const shiftX = tall ? 0 : keep(tx * lean, (W * zoom) / 2 + edge - width / 2, width / 2 - edge - (W * zoom) / 2);
  const shiftY = tall ? (height * -0.005) / SHORT_FIT : keep(ty * lean, (H / 2 + above) * zoom + edge - height / 2, height / 2 - edge - (H / 2) * zoom);

  const head = spring({ frame: frame - 6, fps, config: POP });

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div style={{ transform: `translate(${shiftX}px, ${shiftY}px) scale(${zoom})`, position: "relative" }}>
        <div style={{ width: W, height: H, background: doc.dark ? "#10141B" : C.paper, borderRadius: 22,
          boxShadow: "0 40px 90px rgba(0,0,0,0.65), 0 0 0 2px rgba(255,255,255,0.14)",
          position: "relative", overflow: "hidden" }}>
          <Img src={staticFile(doc.src)} style={{ width: "100%", height: "100%", objectFit: "contain", filter: "contrast(1.05)" }} />
          {doc.highlights.map((h, i) => {
            const prog = interpolate(t - h.at, [0, 0.45], [0, 1], { easing: marker, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            return (
              <div key={i} style={{
                position: "absolute", left: `${h.x * 100}%`, top: `${h.y * 100}%`, width: `${h.w * prog * 100}%`,
                height: `${h.h * 100}%`, background: doc.dark ? "rgba(250,204,21,0.36)" : C.marker,
                mixBlendMode: doc.dark ? "screen" : "multiply", borderRadius: 6,
              }} />
            );
          })}
        </div>
        {doc.headline && !tall && (
          <div style={{
            position: "absolute", top: -78, left: 4, color: C.badge,
            fontFamily: oswald, fontWeight: 700, fontSize: 52, textTransform: "uppercase", letterSpacing: 1,
            opacity: head, transform: `translateY(${(1 - head) * 16}px)`, textShadow: "0 3px 14px rgba(0,0,0,0.9)",
          }}>{doc.headline}</div>
        )}
      </div>
    </AbsoluteFill>
  );
};
