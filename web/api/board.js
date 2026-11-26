// GET /api/board?d=&k=  -> today's lines + which ones are already recorded
import { list } from "@vercel/blob";
import { checkDay, gh, takesDir } from "./_lib.js";

export default async function handler(req, res) {
  const d = checkDay(req, res);
  if (!d) return;
  try {
    const r = await gh(`/contents/boards/${d}.json`, { headers: { Accept: "application/vnd.github.raw" } });
    const b = await r.json();
    const { blobs } = await list({ prefix: takesDir(d) });
    const have = new Set(blobs.map((x) => +(x.pathname.match(/beat_(\d+)\./) || [])[1]).filter((n) => !isNaN(n)));
    res.setHeader("Cache-Control", "no-store");
    res.json({
      title: b.title, chapters: b.chapters,
      beats: b.beats.map((x, i) => ({ text: x.narration, roman: x.narration_roman || "", chapter: x.chapter,
                                      done: have.has(i) })),
    });
  } catch (e) {
    res.status(404).json({ error: "No script for this day yet.", detail: String(e).slice(0, 200) });
  }
}
