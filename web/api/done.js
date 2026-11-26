// POST /api/done?d=&k=  -> zip the takes and start the cloud render (GitHub Actions)
import { list, put } from "@vercel/blob";
import { zipSync } from "fflate";
import { checkDay, gh, takesDir } from "./_lib.js";

export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).end();
  const d = checkDay(req, res);
  if (!d) return;
  const { blobs } = await list({ prefix: takesDir(d) });
  const files = {};
  for (const b of blobs) {
    const m = b.pathname.match(/(beat_\d+\.\w+)$/);
    if (m) files[m[1]] = new Uint8Array(await (await fetch(b.url)).arrayBuffer());
  }
  if (!Object.keys(files).length) return res.status(400).json({ error: "No lines recorded yet." });
  const zip = await put(`${takesDir(d)}takes-${Date.now()}.zip`, Buffer.from(zipSync(files, { level: 0 })),
                        { access: "public", addRandomSuffix: true, contentType: "application/zip" });
  await gh("/dispatches", {
    method: "POST",
    body: JSON.stringify({ event_type: "render",
                           client_payload: { storyboard: `boards/${d}.json`, takes_url: zip.url } }),
  });
  res.json({ ok: true, lines: Object.keys(files).length });
}
