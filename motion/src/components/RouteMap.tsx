import React, { useMemo } from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { geoContains, geoGraticule10, geoInterpolate, geoNaturalEarth1, geoPath } from "d3-geo";
import { feature } from "topojson-client";
import type { FeatureCollection } from "geojson";
import world from "world-atlas/countries-110m.json";
import india from "../geo/india.json"; // states, rivers, India outline (Natural Earth 10m; research/build_geo.py)
import { z } from "zod";
import { MapSpec } from "../schema";
import { C, expoOut, inter, POP } from "../theme";

type M = z.infer<typeof MapSpec>;

// India (id 356) is drawn from the 10m India-point-of-view outline instead of the coarse 110m world shape
const countries = (feature(world as any, (world as any).objects.countries) as unknown as FeatureCollection).features
  .filter((f) => String(f.id) !== "356");
const IN = (india as unknown as FeatureCollection).features;
const outline = IN.filter((f) => f.properties?.kind === "country");
const states = IN.filter((f) => f.properties?.kind === "state");
const rivers = IN.filter((f) => f.properties?.kind === "river");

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

  // the state the story is in (first pin) and readable names for the states that fill enough of the frame
  const { home, stateNames } = useMemo(() => {
    const first = map.pins[0]?.lonlat ?? map.routes[0]?.from;
    const home = first ? states.find((f) => geoContains(f as any, first as [number, number])) : undefined;
    const pins = map.pins.map((p) => project(p.lonlat as [number, number]) ?? [-999, -999]);
    const stateNames = states.flatMap((f) => {
      const [[x0, y0], [x1, y1]] = path.bounds(f as any);
      const w = x1 - x0, h = y1 - y0;
      const [x, y] = path.centroid(f as any);
      const name = String(f.properties?.name ?? "");
      const size = Math.min(34, Math.max(18, w / (name.length * 0.9)));
      const onScreen = x > 80 && x < width - 80 && y > 80 && y < height - 60;
      const clear = pins.every(([px, py]) => Math.hypot(px - x, py - y) > 140);   // never under a pin label
      return w > 220 && h > 120 && onScreen && clear && name ? [{ name, x, y, size }] : [];
    });
    return { home, stateNames };
  }, [map, path, project, width, height]);

  // the highlighted region: the pinned Indian state, or the pinned foreign country (world 110m)
  const region = useMemo(() => {
    if (home) return home;
    const first = map.pins[0]?.lonlat ?? map.routes[0]?.from;
    return first ? countries.find((f) => geoContains(f as any, first as [number, number])) : undefined;
  }, [home, map]);
  const wipeBox = useMemo(() => {
    if (!region) return [0, 0];
    const [[x0], [x1]] = path.bounds(region as any);
    return [x0 - 4, x1 + 4];
  }, [region, path]);
  const t0 = Math.max(0.15, (map.pins[0]?.at ?? map.routes[0]?.at ?? 0.6) - 0.55);   // seconds
  const regionDraw = interpolate(t, [t0, t0 + 0.6], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const regionFill = interpolate(t, [t0 + 0.25, t0 + 0.85], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  // where each pin's name goes: above the pin; if it would cover another name or pin, higher, else below the pin.
  // (12 of 60 maps in the coming scripts had one name on top of another, 2026-12-26.) Lowest pin first, so lines go up.
  // A name near the right edge slides left so it stays on screen: in a Short "DEFENCE COLONY: THE MONEY" showed as
  // "DEFENCE COLO" (2026-12-28). The edges allow for both slow zooms (the map's 8 % and the scene's 6 %) and its drift.
  const labels = useMemo(() => {
    const edge = (width / 2) * (1 - 1 / 1.145) + 20;
    const at = map.pins.map((p) => project(p.lonlat as [number, number]) ?? [0, 0]);
    const taken = at.map(([x, y]) => [x - 10, y - 10, x + 10, y + 10]);   // the pin dots
    const top: number[] = [];                                              // box top, relative to its pin
    const left = map.pins.map((p, i) => Math.max(edge - at[i][0], Math.min(-8, width - edge - at[i][0] - (p.label.length * 19 + 32))));
    map.pins.map((_, i) => i).sort((a, b) => at[b][1] - at[a][1]).forEach((i) => {
      const [x, y] = at[i];
      const box = (dy: number) => [x + left[i], y + dy, x + left[i] + map.pins[i].label.length * 19 + 32, y + dy + 50];
      const free = (dy: number) => {
        const [x0, y0, x1, y1] = box(dy);
        return y0 > 60 && y1 < height - 40 && taken.every(([a, b, c, d]) => x1 <= a || c <= x0 || y1 <= b || d <= y0);
      };
      top[i] = [-108, -166, -224, 30, 88, -282].find(free) ?? -108;
      taken.push(box(top[i]));
    });
    return { top, left };
  }, [map, project, width, height]);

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
        {countries.map((f, i) => (
          <path key={i} d={path(f) ?? ""} fill={C.land} stroke={C.landStroke} strokeWidth={0.8} />
        ))}
        {outline.map((f, i) => <path key={`o${i}`} d={path(f) ?? ""} fill={C.land} stroke="none" />)}
        {/* state map (test render 2026-12-18: a Telangana map was an empty dark frame): borders, the pinned state
            tinted, rivers, then the coast on top so it stays crisp */}
        {states.map((f, i) => f === home ? null : (
          <path key={`s${i}`} d={path(f) ?? ""} fill="rgba(255,255,255,0.025)"
            stroke="rgba(148,163,184,0.32)" strokeWidth={1.1} strokeDasharray="6 5" />
        ))}
        {region && (
          /* Johnny Harris-style region highlight: the border draws itself on, then the fill wipes in left to right,
             landing just before the first pin (which drops on the spoken place name, build._sync_pins) */
          <g>
            <clipPath id="regionWipe">
              <rect x={wipeBox[0]} y={0} height={height} width={Math.max(0, (wipeBox[1] - wipeBox[0]) * regionFill)} />
            </clipPath>
            <path d={path(region) ?? ""} fill="rgba(245,158,11,0.26)" stroke="none" clipPath="url(#regionWipe)" />
            <path d={path(region) ?? ""} fill="none" stroke="rgba(245,158,11,0.9)" strokeWidth={3}
              pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - regionDraw} filter="url(#glow)" />
          </g>
        )}
        {rivers.map((f, i) => (
          <path key={`r${i}`} d={path(f) ?? ""} fill="none" stroke="rgba(56,140,230,0.55)" strokeWidth={2.2}
            strokeLinecap="round" />
        ))}
        {outline.map((f, i) => <path key={`c${i}`} d={path(f) ?? ""} fill="none" stroke="rgba(203,213,225,0.55)" strokeWidth={1.6} />)}
        {stateNames.map((n) => (
          <text key={n.name} x={n.x} y={n.y} textAnchor="middle" fill="rgba(203,213,225,0.38)" fontFamily={inter}
            fontWeight={700} fontSize={n.size} letterSpacing={6}>{n.name.toUpperCase()}</text>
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
        {/* all lines and dots first, then all names, so no line runs through a name */}
        {[false, true].map((names) => map.pins.map((p, i) => {
          const s = spring({ frame: frame - Math.round(p.at * fps), fps, config: POP });
          const [x, y] = project(p.lonlat) ?? [0, 0];
          const pulse = ((t - p.at) % 1.6) / 1.6;
          const top = labels.top[i], left = labels.left[i];
          return (
            <g key={`${names}${i}`} transform={`translate(${x},${y}) scale(${s})`}>
              {names ? (
                <>
                  <rect x={left} y={top} width={p.label.length * 19 + 32} height={50} rx={6} fill="rgba(9,9,11,0.82)" />
                  <text x={left + 16} y={top + 34} fill="#fff" fontFamily={inter} fontWeight={800} fontSize={30}>{p.label}</text>
                </>
              ) : (
                <>
                  <circle r={10 + pulse * 26} fill="none" stroke={C.badge} strokeWidth={2} opacity={1 - pulse} />
                  <circle r={9} fill={C.badge} stroke={C.ink} strokeWidth={3} />
                  <line x1={0} y1={top < 0 ? -12 : 12} x2={0} y2={top < 0 ? top + 50 : top} stroke="rgba(255,255,255,0.7)" strokeWidth={2} />
                </>
              )}
            </g>
          );
        }))}
      </svg>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 45%, rgba(0,0,0,0.7) 100%)" }} />
    </AbsoluteFill>
  );
};
