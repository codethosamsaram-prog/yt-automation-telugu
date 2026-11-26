// GET  /api/pick?d=&k=   -> today's topic ideas (boards/<d>.topics.json) + the current choice, if any
// POST /api/pick?d=&k=   {pick: <index>} or {custom: "<topic>"}, optional {notes: "..."}
//                        -> writes boards/<d>.choice.json; the routine writes the script for it on its next run
import { gh, ok, rawBody, sign } from "./_lib.js";

const path = (d, kind) => `/contents/boards/${d}.${kind}.json`;

async function readJson(p) {
  try {
    const r = await gh(p, { headers: { Accept: "application/vnd.github.raw" } });
    return await r.json();
  } catch { return null; }
}

export default async function handler(req, res) {
  const { d, k } = req.query;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(d || "") || !ok(k, sign("pick:" + d))) {
    return res.status(403).json({ error: "This link is not valid. Open the newest email." });
  }
  res.setHeader("Cache-Control", "no-store");
  const topics = await readJson(path(d, "topics"));
  if (!topics) return res.status(404).json({ error: "No topic ideas for this day yet." });
  const written = await readJson(`/contents/boards/${d}.json`);

  if (req.method === "GET") {
    return res.json({ topics: topics.topics || [], choice: await readJson(path(d, "choice")), written: !!written });
  }
  if (req.method !== "POST") return res.status(405).end();
  if (written) return res.status(409).json({ error: "The script for this day is already written." });

  let body;
  try { body = JSON.parse((await rawBody(req)).toString("utf8") || "{}"); } catch { body = {}; }
  const notes = String(body.notes || "").slice(0, 1500).trim();
  let choice;
  if (Number.isInteger(body.pick) && topics.topics?.[body.pick]) {
    choice = { pick: body.pick, topic: topics.topics[body.pick], notes };
  } else if (typeof body.custom === "string" && body.custom.trim().length >= 3) {
    choice = { custom: body.custom.trim().slice(0, 300), notes };
  } else {
    return res.status(400).json({ error: "Choose a topic or type your own." });
  }
  choice.at = new Date().toISOString();

  // overwrite an earlier choice (the owner changed his mind before the script was written)
  let sha;
  try { sha = (await (await gh(path(d, "choice"))).json()).sha; } catch { sha = undefined; }
  await gh(path(d, "choice"), {
    method: "PUT",
    body: JSON.stringify({
      message: `choice: ${d} ${choice.custom ? "own topic" : "idea " + (choice.pick + 1)}`,
      content: Buffer.from(JSON.stringify(choice, null, 1)).toString("base64"),
      ...(sha ? { sha } : {}),
    }),
  });
  res.json({ ok: true });
}
