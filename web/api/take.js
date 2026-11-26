// POST /api/take?d=&k=&i=  body = the audio of one line (webm or mp4)
import { put, list, del } from "@vercel/blob";
import { checkDay, rawBody, takesDir } from "./_lib.js";

export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).end();
  const d = checkDay(req, res);
  if (!d) return;
  const i = parseInt(req.query.i, 10);
  if (!(i >= 0 && i < 200)) return res.status(400).json({ error: "bad line" });
  const body = await rawBody(req);
  if (body.length < 2000) return res.status(400).json({ error: "That take is empty. Record again." });
  const ext = (req.headers["content-type"] || "").includes("mp4") ? "m4a" : "webm";
  const name = `${takesDir(d)}beat_${String(i).padStart(2, "0")}`;
  const { blobs } = await list({ prefix: name + "." });          // a retake replaces the old file
  if (blobs.length) await del(blobs.map((b) => b.url));
  await put(`${name}.${ext}`, body, { access: "public", addRandomSuffix: false,
                                      contentType: req.headers["content-type"] || "audio/webm" });
  res.json({ ok: true, bytes: body.length });
}
