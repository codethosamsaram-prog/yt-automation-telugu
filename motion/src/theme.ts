import { Easing } from "remotion";
import { loadFont as loadOswald } from "@remotion/google-fonts/Oswald";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadTelugu } from "@remotion/google-fonts/NotoSansTelugu";

export const oswald = loadOswald("normal", { weights: ["600", "700"], subsets: ["latin"] }).fontFamily;
export const inter = loadInter("normal", { weights: ["500", "700", "800"], subsets: ["latin"] }).fontFamily;
export const telugu = loadTelugu("normal", { weights: ["600", "700"] }).fontFamily;

export const C = {
  ink: "#09090B",
  badge: "#FACC15",
  paper: "#F4EFE3",
  bg: "#0B0D10",
  grid: "rgba(148, 163, 184, 0.07)",
  land: "#161B22",
  landStroke: "#2A3340",
  sea: "#0A0E13",
  ok: "#22C55E",
  bad: "#EF4444",
  marker: "rgba(250, 204, 21, 0.55)",
  route: "#F97316",
};

/** Push-ins / settles: fast start, long expensive drift. */
export const expoOut = Easing.bezier(0.16, 1, 0.3, 1);
/** Lateral pans: no jolt at either end. */
export const sineInOut = Easing.bezier(0.45, 0, 0.55, 1);
/** Lateral pans that are already moving on the cut, settling at the end. Smith & Henderson 2008 (JEMR 2:2) and
 *  Smith & Martin-Portugues Santacreu 2017 (Media Psychology 20): motion right AFTER a cut makes the cut go unnoticed;
 *  removing it made cuts detected faster. sineInOut started every pan from a standstill. */
export const panOut = Easing.bezier(0.3, 0.45, 0.5, 1);
/** Marker strokes. */
export const marker = Easing.bezier(0.65, 0, 0.35, 1);

export const POP = { damping: 14, stiffness: 160, mass: 0.6 } as const;
