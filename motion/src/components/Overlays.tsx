import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Chapter as ChapterS, Checklist as ChecklistS, Split, Word } from "../schema";
import { C, expoOut, inter, oswald, POP, telugu } from "../theme";

/** Layer D: the yellow anchor pill: 2-4 English words that summarise the beat, for viewers on mute. */
export const AnchorBadge: React.FC<{ text: string; duration: number }> = ({ text, duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame: frame - 8, fps, config: POP });
  const out = interpolate(frame, [duration - 10, duration], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 96, bottom: 150, display: "flex", alignItems: "stretch",
      transform: `translateX(${(1 - inP) * -60 - out * 40}px)`, opacity: Math.min(inP, 1 - out) }}>
      <div style={{ width: 10, background: C.ink }} />
      <div style={{ background: C.badge, color: C.ink, fontFamily: `${oswald}, ${telugu}`, fontWeight: 700, fontSize: 46,
        textTransform: "uppercase", letterSpacing: 1.5, padding: "8px 26px 10px", borderRadius: "0 999px 999px 0",
        boxShadow: "0 12px 28px rgba(0,0,0,0.45)" }}>{text}</div>
    </div>
  );
};

/** A quiet request to follow, top right, no sound: by the spoken one in the middle only 16-28 % still watch (2026-12-29). */
export const FollowHint: React.FC<{ logo: string; duration: number }> = ({ logo, duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame, fps, config: POP });
  const out = interpolate(frame, [duration - 10, duration], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: 70, right: 70, display: "flex", alignItems: "center", gap: 20, padding: "12px 30px 12px 12px",
      borderRadius: 999, background: "rgba(9,9,11,0.82)", boxShadow: "0 12px 28px rgba(0,0,0,0.45)",
      opacity: Math.min(inP, 1 - out), transform: `translateX(${(1 - inP) * 60 + out * 40}px)` }}>
      <Img src={staticFile(logo)} style={{ width: 84, height: 84, borderRadius: "50%", objectFit: "cover" }} />
      <div style={{ color: "#fff", fontFamily: telugu, fontWeight: 700, fontSize: 34, lineHeight: 1.25 }}>
        ఇలాంటి నిజమైన కథల కోసం
        <div style={{ color: C.badge, fontFamily: oswald, fontSize: 40, letterSpacing: 2 }}>SUBSCRIBE</div>
      </div>
    </div>
  );
};

/** Split screen: then vs now, divider wipes in, labels pop. */
export const SplitCompare: React.FC<{ split: z.infer<typeof Split>; duration: number }> = ({ split, duration }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  // a Short: two tall halves showed only a narrow strip of each photo, and the labels sat under the hook title, so the
  // pictures go one above the other with both labels at the middle line (clear of the title above and the captions below)
  const tall = height > width;
  const wipe = interpolate(frame / fps - split.at, [0, 0.7], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const drift = interpolate(frame, [0, duration], [1.08, 1.14]);
  const label = (txt: string, side: "l" | "r", delay: number) => {
    const s = spring({ frame: frame - Math.round((split.at + delay) * fps), fps, config: POP });
    return (
      <div style={{ position: "absolute", ...(tall ? { top: height / 2 + (side === "l" ? -116 : 28), left: 60 }
        : { top: 90, [side === "l" ? "left" : "right"]: 80 }), transform: `scale(${s})`,
        background: side === "l" ? "rgba(9,9,11,0.85)" : C.badge, color: side === "l" ? "#fff" : C.ink,
        fontFamily: oswald, fontWeight: 700, fontSize: 54, padding: "6px 24px", letterSpacing: 2 }}>{txt}</div>
    );
  };
  const half = (src: string, gray: boolean) => (
    <div style={{ flex: 1, minHeight: 0, overflow: "hidden", position: "relative" }}>
      <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${drift})`,
        filter: gray ? "grayscale(0.9) sepia(0.2) contrast(1.1)" : "none" }} />
    </div>
  );
  return (
    <AbsoluteFill style={{ flexDirection: tall ? "column" : "row" }}>
      {half(split.left.src, true)}
      <div style={{ width: 0 }} />
      {half(split.right.src, false)}
      <div style={{ position: "absolute", ...(tall ? { left: 0, top: height / 2 - 3, width: `${wipe * 100}%`, height: 6 }
        : { left: width / 2 - 3, top: 0, width: 6, height: `${wipe * 100}%` }), background: C.badge,
        boxShadow: `0 0 24px ${C.badge}` }} />
      {label(split.left.label, "l", 0.35)}
      {label(split.right.label, "r", 0.55)}
    </AbsoluteFill>
  );
};

/** Decision card: items tick in with drawn check/cross marks. */
export const Checklist: React.FC<{ list: z.infer<typeof ChecklistS> }> = ({ list }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const card = spring({ frame, fps, config: { damping: 18, stiffness: 120 } });
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div style={{ minWidth: 960, maxWidth: 1500, marginBottom: 120, background: "rgba(10,12,16,0.6)", backdropFilter: "blur(8px)", border: "1px solid rgba(255,255,255,0.12)", borderRadius: 18,
        padding: "60px 76px", transform: `translateY(${(1 - card) * 60}px)`, opacity: card, boxShadow: "0 40px 90px rgba(0,0,0,0.6)" }}>
        <div style={{ fontFamily: oswald, fontWeight: 700, fontSize: 76, color: C.badge, textTransform: "uppercase",
          letterSpacing: 2, marginBottom: 26 }}>{list.title}</div>
        {list.items.map((it, i) => {
          const p = interpolate(t - it.at, [0, 0.35], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          const draw = interpolate(t - it.at - 0.1, [0, 0.3], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return (
            <div key={i} style={{ display: "flex", alignItems: "center", gap: 34, margin: "26px 0", opacity: p,
              transform: `translateX(${(1 - p) * -30}px)` }}>
              <svg width={76} height={76} viewBox="0 0 58 58">
                <circle cx={29} cy={29} r={26} fill="none" stroke={it.ok ? C.ok : C.bad} strokeWidth={4} />
                {it.ok ? (
                  <path d="M16 30 L26 40 L43 20" fill="none" stroke={C.ok} strokeWidth={6} strokeLinecap="round"
                    strokeDasharray={50} strokeDashoffset={50 * (1 - draw)} />
                ) : (
                  <path d="M19 19 L39 39 M39 19 L19 39" fill="none" stroke={C.bad} strokeWidth={6} strokeLinecap="round"
                    strokeDasharray={60} strokeDashoffset={60 * (1 - draw)} />
                )}
              </svg>
              <div style={{ fontFamily: `${telugu}, ${inter}`, fontWeight: 700, fontSize: 60, color: "#F1F5F9" }}>{it.text}</div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/** Telugu captions: 3-word chunks from the narration's word timings, active word in yellow. */
export const Captions: React.FC<{ words: z.infer<typeof Word>[] }> = ({ words }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (!words.length) return null;
  const chunks: z.infer<typeof Word>[][] = [];
  for (const w of words) {
    const cur = chunks[chunks.length - 1];
    if (cur && cur.length < 3 && w.t - cur[cur.length - 1].e < 0.5) cur.push(w);
    else chunks.push([w]);
  }
  const chunk = chunks.find((c, i) => t >= c[0].t && t < (chunks[i + 1]?.[0].t ?? c[c.length - 1].e + 0.4));
  if (!chunk) return null;
  return (
    <div style={{ position: "absolute", bottom: 120, width: "100%", textAlign: "center", fontFamily: telugu, fontWeight: 700,
      fontSize: 54, color: "#fff", textShadow: "0 3px 0 #000, 0 0 18px rgba(0,0,0,0.9)" }}>
      {chunk.map((w, i) => (
        <span key={i} style={{ color: t >= w.t && t < w.e + 0.05 ? C.badge : "#fff", margin: "0 10px" }}>{w.w}</span>
      ))}
    </div>
  );
};

/** ThinkDeep's base (2026-12-19): the line in English letters at the bottom, the word being spoken on a yellow block.
 *  The romanized line maps onto the Telugu word timings by position (same count = 1:1, else proportional). */
export const RomanCaptions: React.FC<{ roman: string; words: z.infer<typeof Word>[] }> = ({ roman, words }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const rw = roman.replace(/\.\.\.|…/g, " ").split(/\s+/).filter(Boolean);
  if (!words.length || !rw.length) return null;
  const timed = rw.map((w, i) => ({ ...words[Math.min(words.length - 1, Math.floor((i * words.length) / rw.length))], w }));
  const chunks: typeof timed[] = [];
  for (const w of timed) {
    const cur = chunks[chunks.length - 1];
    if (cur && cur.length < 4 && !/[.?!,]$/.test(cur[cur.length - 1].w)) cur.push(w);
    else chunks.push([w]);
  }
  const k = chunks.findIndex((c, i) => t >= c[0].t && t < (chunks[i + 1]?.[0].t ?? c[c.length - 1].e + 0.4));
  if (k < 0) return null;
  const chunk = chunks[k];
  const active = chunk.findIndex((w, i) => t >= w.t && t < (chunk[i + 1]?.t ?? w.e + 0.05));
  return (
    // 120 px (11 %) up: YouTube's progress bar + buttons cover the bottom ~11 % on hover/pause, and broadcast
    // title-safe keeps text in the central 90 % (EBU R95). It sat at 58 px, under the controls.
    <div style={{ position: "absolute", bottom: 120, width: "100%", textAlign: "center", fontFamily: inter, fontWeight: 700,
      fontSize: 50, color: "#fff", textShadow: "0 3px 0 #000, 0 0 16px rgba(0,0,0,0.9)" }}>
      {chunk.map((w, i) => (
        <span key={i} style={i === active ? { background: C.badge, color: C.ink, textShadow: "none", padding: "0 8px",
          margin: "0 4px", borderRadius: 4 } : { margin: "0 8px" }}>{w.w.replace(/[.,!?]+$/, "")}</span>
      ))}
    </div>
  );
};

/** Chapter break: big number, a yellow rule that draws on, the title rising in. ~2 s, no voice. */
export const ChapterCard: React.FC<{ chapter: z.infer<typeof ChapterS>; duration: number }> = ({ chapter, duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = spring({ frame: frame - 4, fps, config: { damping: 20, stiffness: 110 } });
  const rule = interpolate(frame, [6, 6 + fps * 0.6], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const out = interpolate(frame, [duration - fps * 0.35, duration], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const push = interpolate(frame, [0, duration], [1.12, 1.2]);
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: out }}>
      {chapter.preview && (
        /* a glimpse of the chapter's first picture: blurred, dark, slowly pushing in (2026-12-19: plain black cards) */
        <AbsoluteFill style={{ overflow: "hidden" }}>
          <Img src={staticFile(chapter.preview)} style={{ width: "100%", height: "100%", objectFit: "cover",
            transform: `scale(${push})`, filter: "brightness(0.5) saturate(0.95)" }} />
          <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 30%, rgba(0,0,0,0.65) 100%)" }} />
        </AbsoluteFill>
      )}
      {/* ThinkDeep-style: a small "CHAPTER 01" pill over the chapter's own picture, then the title (2026-12-19) */}
      <div style={{ fontFamily: oswald, fontWeight: 600, fontSize: 36, letterSpacing: 8, color: C.ink, background: C.badge,
        padding: "4px 22px", borderRadius: 6, opacity: inn, transform: `translateY(${(1 - inn) * 20}px)`, marginBottom: 22 }}>
        {(chapter.kicker || `CHAPTER ${String(chapter.number).padStart(2, "0")}`).toUpperCase()}</div>
      <div style={{ width: 520 * rule, height: 5, background: C.badge, borderRadius: 3, marginBottom: 30 }} />
      {/* typewriter title (Johnny Harris's "retro typer"): grapheme by grapheme, so Telugu clusters never split; it
          types left to right inside the finished title's box (no re-centring jitter). Long titles just rise in. */}
      {graphemes(chapter.title).length <= 30 ? (
        <div style={{ fontFamily: `${telugu}, ${oswald}`, fontWeight: 700, fontSize: 92, color: "#F8FAFC", opacity: inn,
          position: "relative", whiteSpace: "nowrap" }}>
          <span style={{ visibility: "hidden" }}>{chapter.title}</span>
          <span style={{ position: "absolute", left: 0, top: 0 }}>
            {typed(chapter.title, frame, fps)}
            {frame < fps * 0.85 && <span style={{ color: C.badge, opacity: Math.floor(frame / (fps * 0.12)) % 2 ? 0.2 : 1 }}>|</span>}
          </span>
        </div>
      ) : (
        <div style={{ fontFamily: `${telugu}, ${oswald}`, fontWeight: 700, fontSize: 92, color: "#F8FAFC", textAlign: "center",
          maxWidth: 1500, opacity: inn, transform: `translateY(${(1 - inn) * 40}px)` }}>{chapter.title}</div>
      )}
      {chapter.of && chapter.of > 1 && (
        /* progress (James Jani: puzzle pieces / countdowns give "a sense of progression"): one segment per chapter,
           the done ones solid, this one filling */
        <div style={{ display: "flex", gap: 10, marginTop: 44, opacity: inn }}>
          {Array.from({ length: chapter.of }, (_, k) => {
            const fill = k < chapter.number - 1 ? 1 : k === chapter.number - 1
              ? interpolate(frame, [fps * 0.3, fps * 1.1], [0, 1], { easing: expoOut, extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
            return (
              <div key={k} style={{ width: 86, height: 8, borderRadius: 4, background: "rgba(255,255,255,0.22)", overflow: "hidden" }}>
                <div style={{ width: `${fill * 100}%`, height: "100%", background: C.badge }} />
              </div>
            );
          })}
        </div>
      )}
      <FilmDust frame={frame} />
    </AbsoluteFill>
  );
};

/** The first part of `text` typed by `frame`: ~0.55 s for any title, by grapheme (Intl.Segmenter: Telugu-safe). */
const graphemes = (text: string): string[] => (Intl as any).Segmenter
  ? Array.from(new (Intl as any).Segmenter("te", { granularity: "grapheme" }).segment(text), (g: any) => g.segment as string)
  : Array.from(text);

const typed = (text: string, frame: number, fps: number): string => {
  const seg = graphemes(text);
  const n = Math.round(interpolate(frame, [fps * 0.15, fps * 0.7], [0, seg.length], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  return seg.slice(0, n).join("");
};

/** Film dust + grain (Johnny Harris's texture overlay), chapter cards only: SVG noise re-seeded every 2 frames. */
const FilmDust: React.FC<{ frame: number }> = ({ frame }) => (
  <AbsoluteFill style={{ pointerEvents: "none", mixBlendMode: "overlay", opacity: 0.22 }}>
    <svg width="100%" height="100%">
      <filter id="dust">
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={Math.floor(frame / 2) % 97} />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter="url(#dust)" />
    </svg>
  </AbsoluteFill>
);
