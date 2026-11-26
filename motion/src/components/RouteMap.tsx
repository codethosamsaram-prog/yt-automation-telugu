import React, { useMemo } from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { geoGraticule10, geoInterpolate, geoNaturalEarth1, geoPath } from "d3-geo";
import { feature } from "topojson-client";
import type { FeatureCollection } from "geojson";
import world from "world-atlas/countries-110m.json";
import { z } from "zod";
import { MapSpec } from "../schema";
import { C, expoOut, inter, POP } from "../theme";

type M = z.infer<typeof MapSpec>;

const countries = feature(world as any, (world as any).objects.countries) as unknown as FeatureCollection;

/** Layer C: real geography (Natural Earth), great-circle routes drawn on with a glow, crisp vector labels. */
export const RouteMap: React.FC<{ map: M; duration: number }> = ({ map, duration }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;

  const { path, project } = useMemo(() => {
    const pts = [...map.routes.flatMap((r) => [r.from, r.to]), ...map.pins.map((p) => p.lonlat), ...(map.focus ?? [])];
    const fit = { type: "MultiPoint", coordinates: pts.length ? pts : [[-30, 0], [120, 40]] } as any;
    const proj = geoNaturalEarth1().fitExtent([[width * 0.18, height * 0.2], [width * 0.82, height * 0.8]], fit);
    return { path: geoPath(proj), project: proj };
  }, [map, width, height]);

  // slow expo push toward the action
  const zoom = 1 + 0.08 * interpolate(frame, [0, duration], [0, 1], { easing: expoOut });

  return (
    <AbsoluteFill style={{ background: C.sea }}>
      <svg width={width} height={height} style={{ transform: `scale(${zoom})` }}>
        <defs>
          <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="6" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
        </defs>
        <path d={path(geoGraticule10()) ?? ""} fill="none" stroke="rgba(148,163,184,0.08)" strokeWidth={1} />
        {countries.features.map((f, i) => (
          <path key={i} d={path(f) ?? ""} fill={C.land} stroke={C.landStroke} strokeWidth={0.8} />
        ))}
        {map.routes.map((r, i) => {
          const prog = interpolate(t - r.at, [0, 1.5], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          const interp = geoInterpolate(r.from, r.to);
          const steps = 64;
          const coords = Array.from({ length: Math.max(2, Math.round(steps * prog)) }, (_, k) => interp((k / steps) * Math.min(1, prog * 1.0001)));
          const line = path({ type: "LineString", coordinates: coords } as any) ?? "";
          const head = project(interp(Math.max(0.001, prog))) ?? [0, 0];
          return (
            <g key={i} filter="url(#glow)">
              <path d={line} fill="none" stroke={r.color} strokeWidth={5} strokeLinecap="round"
                strokeDasharray={r.dashed ? "14 12" : undefined} opacity={0.95} />
              {prog > 0 && prog < 1 && <circle cx={head[0]} cy={head[1]} r={9} fill="#fff" />}
            </g>
          );
        })}
        {map.pins.map((p, i) => {
          const s = spring({ frame: frame - Math.round(p.at * fps), fps, config: POP });
          const [x, y] = project(p.lonlat) ?? [0, 0];
          const pulse = ((t - p.at) % 1.6) / 1.6;
          return (
            <g key={i} transform={`translate(${x},${y}) scale(${s})`}>
              <circle r={10 + pulse * 26} fill="none" stroke={C.badge} strokeWidth={2} opacity={1 - pulse} />
              <circle r={9} fill={C.badge} stroke={C.ink} strokeWidth={3} />
              <line x1={0} y1={-12} x2={0} y2={-58} stroke="rgba(255,255,255,0.7)" strokeWidth={2} />
              <rect x={-8} y={-108} width={p.label.length * 19 + 32} height={50} rx={6} fill="rgba(9,9,11,0.82)" />
              <text x={8} y={-74} fill="#fff" fontFamily={inter} fontWeight={800} fontSize={30}>{p.label}</text>
            </g>
          );
        })}
      </svg>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 45%, rgba(0,0,0,0.7) 100%)" }} />
    </AbsoluteFill>
  );
};
