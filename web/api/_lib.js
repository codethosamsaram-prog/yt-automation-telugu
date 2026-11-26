// Shared helpers: signed links (same HMAC as ytauto/notify.py), GitHub, request bodies.
import crypto from "node:crypto";

export const sign = (msg) =>
  crypto.createHmac("sha256", process.env.LINK_SECRET).update(msg).digest("hex").slice(0, 32);

export const ok = (a, b) => typeof a === "string" && a.length === b.length &&
  crypto.timingSafeEqual(Buffer.from(a), Buffer.from(b));

// takes live under an unguessable folder per day
export const takesDir = (day) => `takes/${day}-${sign("dir:" + day).slice(0, 16)}/`;

export function checkDay(req, res) {
  const { d, k } = req.query;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(d || "") || !ok(k, sign("rec:" + d))) {
    res.status(403).json({ error: "This link is not valid. Open the newest email." });
    return null;
  }
  return d;
}

export async function gh(path, init = {}) {
  const r = await fetch(`https://api.github.com/repos/${process.env.GH_REPO}${path}`, {
    ...init,
    headers: { Authorization: `Bearer ${process.env.GH_TOKEN}`, "X-GitHub-Api-Version": "2022-11-28",
               Accept: "application/vnd.github+json", ...(init.headers || {}) },
  });
  if (!r.ok && r.status !== 204) throw new Error(`GitHub ${r.status}: ${await r.text()}`);
  return r;
}

export async function rawBody(req) {
  const chunks = [];
  for await (const c of req) chunks.push(c);
  return Buffer.concat(chunks);
}
