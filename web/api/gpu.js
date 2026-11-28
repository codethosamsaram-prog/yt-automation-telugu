// The college GPU worker's current tunnel address.
//   POST /api/gpu  {url, ts, sig}   from gpu_worker/run.py every 5 min; sig = HMAC-SHA256(GPU_SECRET, "url|ts")
//   GET  /api/gpu  header x-gpu-key: GPU_SECRET   -> {url, ts, age_s}   (the cloud render asks before using it)
import crypto from "node:crypto";
import { put, list } from "@vercel/blob";
import { ok, rawBody } from "./_lib.js";

const secret = () => process.env.GPU_SECRET || "";
const file = () => `gpu/${crypto.createHmac("sha256", secret()).update("gpu-file").digest("hex").slice(0, 20)}.json`;

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (!secret()) return res.status(503).json({ error: "GPU_SECRET not set" });
  if (req.method === "POST") {
    let b;
    try { b = JSON.parse((await rawBody(req)).toString("utf8")); } catch { return res.status(400).end(); }
    const want = crypto.createHmac("sha256", secret()).update(`${b.url}|${b.ts}`).digest("hex");
    const fresh = Math.abs(Date.now() / 1000 - Number(b.ts)) < 600;
    if (!ok(b.sig, want) || !fresh || !/^https:\/\/[a-z0-9-]+\.trycloudflare\.com$/.test(b.url || ""))
      return res.status(403).json({ error: "bad signature" });
    await put(file(), JSON.stringify({ url: b.url, ts: Number(b.ts) }),
              { access: "public", addRandomSuffix: false, contentType: "application/json" });
    return res.json({ ok: true });
  }
  if (!ok(req.headers["x-gpu-key"], secret())) return res.status(403).json({ error: "bad key" });
  const { blobs } = await list({ prefix: file() });
  if (!blobs.length) return res.status(404).json({ error: "the GPU worker has never registered" });
  const r = await fetch(blobs[0].url + "?t=" + Date.now(), { cache: "no-store" });
  const g = await r.json();
  res.json({ ...g, age_s: Math.round(Date.now() / 1000 - g.ts) });
}
