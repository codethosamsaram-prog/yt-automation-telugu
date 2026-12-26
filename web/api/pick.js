// The owner's daily topic pick (2026-12-26; the mail comes from ytauto/picks.py).
// GET  /api/pick?d=&k=   -> that day's topics (data/picks/<d>.topics.json) + his choice, if any
// POST /api/pick?d=&k=   {picks: [id...], custom: "<his own title>", more: [id...], less: [id...], notes}
//                        -> writes data/picks/<d>.choice.json; the cloud script writer makes his picks next, in his order
import { gh, ok, rawBody, sign } from "./_lib.js";

const path = (d, kind) => `/contents/data/picks/${d}.${kind}.json`;

async function readFile(p) {
  const r = await fetch(`https://api.github.com/repos/${process.env.GH_REPO}${p}`, {
    cache: "no-store", headers: { Authorization: `Bearer ${process.env.GH_TOKEN}`, Accept: "application/vnd.github+json" } });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(`GitHub ${r.status}`);
  const j = await r.json();
  return { sha: j.sha, data: JSON.parse(Buffer.from(j.content, "base64").toString("utf8")) };
}

export default async function handler(req, res) {
  const { d, k } = req.query;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(d || "") || !ok(k, sign("pick:" + d))) {
    return res.status(403).json({ error: "This link is not valid. Open the newest email." });
  }
  res.setHeader("Cache-Control", "no-store");
  try {
    const [topics, old] = await Promise.all([readFile(path(d, "topics")), readFile(path(d, "choice"))]);
    if (!topics) return res.status(404).json({ error: "No topics for this day yet. Try again in a few minutes." });
    if (req.method === "GET") return res.json({ topics: topics.data.topics || [], choice: old?.data || null });
    if (req.method !== "POST") return res.status(405).end();

    let body;
    try { body = JSON.parse((await rawBody(req)).toString("utf8") || "{}"); } catch { body = {}; }
    const notes = String(body.notes || "").slice(0, 1000).trim();
    const known = new Map((topics.data.topics || []).map((t) => [t.id, t]));
    const list = (x) => [...new Set(Array.isArray(x) ? x : [])].map((id) => known.get(id)).filter(Boolean);
    const custom = typeof body.custom === "string" ? body.custom.trim().slice(0, 200) : "";
    const picks = list(body.picks), less = list(body.less).filter((t) => !picks.includes(t));
    const more = list(body.more).filter((t) => !less.includes(t));
    if (!picks.length && !more.length && !less.length && custom.length < 3) {
      return res.status(400).json({ error: "Choose a topic or type your own title." });
    }
    const choice = { picks, custom: custom.length >= 3 ? custom : "", more, less, notes, at: new Date().toISOString(),
                     ...(old?.data.cannot ? { cannot: old.data.cannot } : {}) };
    await gh(path(d, "choice"), {
      method: "PUT",
      body: JSON.stringify({
        message: `The owner chose topics (${d})`,
        content: Buffer.from(JSON.stringify(choice, null, 1) + "\n").toString("base64"),
        ...(old ? { sha: old.sha } : {}),
      }),
    });
    return res.json({ ok: true });
  } catch (e) {
    console.error(String(e).slice(0, 300));
    return res.status(502).json({ error: "Could not reach the storage. Please try again in a minute." });
  }
}
