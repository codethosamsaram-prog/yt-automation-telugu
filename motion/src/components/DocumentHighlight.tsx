import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Document } from "../schema";
import { C, expoOut, marker, oswald, POP } from "../theme";

type D = z.infer<typeof Document>;

/** Layer B+C: a real document scan on the desk; yellow marker sweeps; the camera leans toward each highlight. */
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
  const zoom = 1 + (tall ? 0.03 : 0.06) * interpolate(frame, [0, duration], [0, 1], { easing: expoOut }) + (tall ? 0 : 0.22 * lean);

  const head = spring({ frame: frame - 6, fps, config: POP });

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div style={{ transform: `translate(${tall ? 0 : tx * lean}px, ${ty * lean}px) scale(${zoom}) rotate(-1.5deg)`, position: "relative" }}>
        <div style={{ width: W, height: H, background: C.paper, boxShadow: "0 40px 80px rgba(0,0,0,0.6), 0 8px 18px rgba(0,0,0,0.45)",
          position: "relative", overflow: "hidden" }}>
          <Img src={staticFile(doc.src)} style={{ width: "100%", height: "100%", objectFit: "contain", filter: "contrast(1.05)" }} />
          {doc.highlights.map((h, i) => {
            const prog = interpolate(t - h.at, [0, 0.45], [0, 1], { easing: marker, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            return (
              <div key={i} style={{
                position: "absolute", left: `${h.x * 100}%`, top: `${h.y * 100}%`, width: `${h.w * prog * 100}%`,
                height: `${h.h * 100}%`, background: C.marker, mixBlendMode: "multiply", borderRadius: 6,
                transform: "skewX(-6deg)",
              }} />
            );
          })}
        </div>
        {doc.headline && (
          <div style={{
            position: "absolute", top: -70, left: -40, padding: "14px 26px", background: C.ink, color: "#fff",
            fontFamily: oswald, fontWeight: 700, fontSize: 52, textTransform: "uppercase", letterSpacing: 1,
            transform: `rotate(-3deg) scale(${head})`, boxShadow: "0 18px 30px rgba(0,0,0,0.5)",
          }}>{doc.headline}</div>
        )}
      </div>
    </AbsoluteFill>
  );
};
