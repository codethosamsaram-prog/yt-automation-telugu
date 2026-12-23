import React from "react";
import { AbsoluteFill, Img, interpolate, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Photo } from "../schema";
import { expoOut, inter, panOut } from "../theme";
import { FilmGrain, useGateWeave } from "./Background";
import { ArcCtx } from "./arc";

type P = z.infer<typeof Photo>;

/** Plane depth factors: how much of the camera move each plane receives. */
const DEPTH = [0.35, 0.7, 1.15];
const OVERSCAN = 1.12;

/** Layer B: one camera moving through far / mid / near planes cut from a depth map (true 2.5D). */
export const ParallaxPhoto: React.FC<{ photo: P; duration: number }> = ({ photo, duration }) => {
  const frame = useCurrentFrame();
  const { width, height, fps } = useVideoConfig();
  const energy = React.useContext(ArcCtx);
  const p = interpolate(frame, [0, duration], [0, 1], {
    easing: photo.motion.startsWith("pan") ? panOut : expoOut,
    extrapolateRight: "clamp",
  });
  const weave = useGateWeave(photo.era === "archival");
  const planes = photo.planes?.length ? photo.planes : [photo.src];
  // a full-screen Short shows a 9:16 window of the 16:9 picture: centre it on the subject (saliency.py)
  const tall = height > width && photo.frame === "full";
  const wide = height * (16 / 9);
  const objectPosition = tall
    ? `${(100 * Math.min(1, Math.max(0, ((photo.focus?.[0] ?? 0.5) * wide - width / 2) / (wide - width)))).toFixed(1)}% 50%` : undefined;

  const camera = (depth: number) => {
    const push = photo.motion === "push_in" ? p : photo.motion === "pull_out" ? 1 - p : 0.5;
    const pan = photo.motion === "pan_left" ? 1 - p : photo.motion === "pan_right" ? p : 0.5;
    const scale = OVERSCAN + 0.1 * push * depth * energy;      // OVERSCAN covers the edges up to energy 1.2
    const tx = (pan - 0.5) * 70 * depth * Math.min(energy, 1.2);
    const ty = -push * 14 * depth * energy;
    return `translate(${tx}px, ${ty}px) scale(${scale})`;
  };

  // hero clip: the AI image animated into real motion. Slowed (never sped up) to fill the shot, with a gentle push
  // so the frame keeps breathing; the first frame is the same still, so the cut from a still shot stays seamless.
  const rate = photo.videoRate ?? (photo.video && photo.videoSeconds
    ? Math.max(0.5, Math.min(1, (photo.videoSeconds * fps - 2) / Math.max(1, duration))) : 1);
  const stack = photo.video ? (
    <AbsoluteFill style={{ transform: `${weave} scale(${1.03 + 0.05 * p})` }}>
      <OffthreadVideo src={staticFile(photo.video)} muted playbackRate={rate}
        trimBefore={photo.videoFrom ? Math.round(photo.videoFrom * fps) : undefined}
        style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition, filter: photo.look }} />
      {photo.era === "archival" && (
        <AbsoluteFill style={{ filter: "none", background: "rgba(80,60,30,0.18)", mixBlendMode: "multiply" }} />
      )}
    </AbsoluteFill>
  ) : (
    <AbsoluteFill style={{ transform: weave }}>
      {planes.map((src, i) => (
        <AbsoluteFill key={src} style={{ transform: camera(planes.length === 1 ? 1 : DEPTH[i]),
          // push-in / pull-out scale around the subject (saliency.py), not the frame centre (Niklaus et al. 2019)
          transformOrigin: photo.focus && !photo.motion.startsWith("pan")
            ? `${tall ? 50 : photo.focus[0] * 100}% ${photo.focus[1] * 100}%` : "50% 50%" }}>
          <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition }} />
        </AbsoluteFill>
      ))}
      {photo.era === "archival" && (
        <AbsoluteFill style={{ filter: "none", background: "rgba(80,60,30,0.18)", mixBlendMode: "multiply" }} />
      )}
    </AbsoluteFill>
  );

  if (photo.frame === "full") {
    return (
      <AbsoluteFill style={{ filter: photo.era === "archival" ? "grayscale(0.85) contrast(1.08) sepia(0.25)" : "none" }}>
        {stack}
        {photo.era === "archival" && <FilmGrain />}
      </AbsoluteFill>
    );
  }

  // print: paper-cut photo lying on the background, slightly rotated, with a contact shadow
  const tilt = interpolate(p, [0, 1], [-2.2, -1.2]);
  const w = width * 0.62;
  const h = height * 0.66;
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div
        style={{
          width: w + 36, height: h + 36, background: "#EDE6D6", padding: 18,
          transform: `rotate(${tilt}deg) scale(${1 + 0.04 * p})`,
          boxShadow: "0 30px 60px rgba(0,0,0,0.55), 0 6px 14px rgba(0,0,0,0.45)",
        }}
      >
        <div style={{ width: w, height: h, overflow: "hidden", position: "relative",
          filter: photo.era === "archival" ? "grayscale(0.85) contrast(1.08) sepia(0.25)" : "none" }}>
          {stack}
          {photo.era === "archival" && <FilmGrain strength={0.8} />}
        </div>
        {false && photo.caption && (  /* owner: no captions on real photos */
          <div style={{ fontFamily: inter, fontWeight: 700, fontSize: 30, color: "#2B2B2B", marginTop: 16,
            letterSpacing: 1 }}>{photo.caption}</div>
        )}
      </div>
    </AbsoluteFill>
  );
};
