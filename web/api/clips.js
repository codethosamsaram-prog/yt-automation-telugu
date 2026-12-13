// Pull-mode clip queue for the college GPU (owner 2026-11-30): the college network blocks tunnels, so the GPU
// never receives connections. It PULLS jobs from here and PUSHES finished clips back. The queue holds MANY videos
// (owner: the GPU is free ~8 h at a time, so it works through several scripts in a row).
// Every call needs header x-gpu-key: GPU_SECRET.
//   POST /api/clips            {board, jobs:[{id, prompt, negative, seconds, seed, hero, beat, mode, image?}]}  add/refresh a video
//   GET  /api/clips            -> {queue:[{board, jobs, done}]}  videos with clips still to make, oldest first
//                                 (+ board/jobs/done of the first one, for older workers)
//   GET  /api/clips?board=X    -> {board, jobs, done:{id: url}}   (the cloud render waits on this)
//   PUT  /api/clips?board=X&id=Y   body = mp4 bytes (< 4.5 MB)     (the GPU uploads a clip)
//   PUT  /api/clips?board=X&id=Y&kind=image   body = jpg -> {url}   (the render uploads an image+text clip's first
//                                 frame; the job then carries "image": url. Overwrites allowed.)
import crypto from "node:crypto";
import { put, list } from "@vercel/blob";
import { ok, rawBody } from "./_lib.js";

const secret = () => process.env.GPU_SECRET || "";
// fixed storage folder (CLIPS_ROOT), so changing the GPU key never loses the queue or made clips
const root = () => `clips/${process.env.CLIPS_ROOT ||
  crypto.createHmac("sha256", secret()).update("clips-root").digest("hex").slice(0, 20)}`;
const safe = (s) => /^[A-Za-z0-9_.-]{1,80}$/.test(s || "");
const JSON_OPTS = { access: "public", addRandomSuffix: false, allowOverwrite: true, contentType: "application/json" };

async function readJson(path) {
  const { blobs } = await list({ prefix: path });
  const b = blobs.find((x) => x.pathname === path);
  if (!b) return null;
  const r = await fetch(b.url + "?t=" + Date.now(), { cache: "no-store" });
  return r.ok ? r.json() : null;
}

async function state(board) {
  const jobs = (await readJson(`${root()}/${board}/jobs.json`)) || [];
  const { blobs } = await list({ prefix: `${root()}/${board}/`, limit: 1000 });
  const done = {};
  for (const b of blobs) {
    const m = b.pathname.match(/\/([A-Za-z0-9_-]+)\.mp4$/);
    if (m) done[m[1]] = b.url;
  }
  return { board, jobs, done };
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (!secret()) return res.status(503).json({ error: "GPU_SECRET not set" });
  if (!ok(req.headers["x-gpu-key"], secret())) return res.status(403).json({ error: "bad key" });

  if (req.method === "POST") {
    let b;
    try { b = JSON.parse((await rawBody(req)).toString("utf8")); } catch { return res.status(400).end(); }
    if (!safe(b.board) || !Array.isArray(b.jobs)) return res.status(400).json({ error: "need board + jobs" });
    await put(`${root()}/${b.board}/jobs.json`, JSON.stringify(b.jobs), JSON_OPTS);
    const queue = (await readJson(`${root()}/queue.json`)) || [];
    if (!queue.includes(b.board)) queue.push(b.board);
    await put(`${root()}/queue.json`, JSON.stringify(queue), JSON_OPTS);
    return res.json({ ok: true, jobs: b.jobs.length, position: queue.indexOf(b.board) + 1 });
  }

  if (req.method === "PUT") {
    const { board, id, kind } = req.query;
    if (!safe(board) || !/^[A-Za-z0-9_-]{4,40}$/.test(id || "")) return res.status(400).json({ error: "bad board/id" });
    if (kind === "image") {
      const img = await rawBody(req);
      if (img.length < 5000 || img.length > 4_000_000) return res.status(400).json({ error: "bad image size" });
      const r = await put(`${root()}/${board}/img/${id}.jpg`, img,
        { access: "public", addRandomSuffix: false, allowOverwrite: true, contentType: "image/jpeg" });
      return res.json({ ok: true, url: r.url });
    }
    const path = `${root()}/${board}/${id}.mp4`;
    const { blobs } = await list({ prefix: path });
    if (blobs.some((x) => x.pathname === path)) return res.status(409).json({ error: "clip already made" });  // no overwrites
    const body = await rawBody(req);
    if (body.length < 50000) return res.status(400).json({ error: "clip too small" });
    const r = await put(path, body,
      { access: "public", addRandomSuffix: false, allowOverwrite: true, contentType: "video/mp4" });
    return res.json({ ok: true, url: r.url });
  }

  const board = req.query.board;
  if (board) {
    if (!safe(board)) return res.status(400).json({ error: "bad board" });
    return res.json(await state(board));
  }
  // the GPU's view: every video that still has clips to make, oldest first (max 4 per answer)
  const queue = (await readJson(`${root()}/queue.json`)) || [];
  const pending = [];
  for (const q of queue) {
    const s = await state(q);
    if (s.jobs.some((j) => !s.done[j.id])) pending.push(s);
    if (pending.length >= 4) break;
  }
  const first = pending[0] || { board: null, jobs: [], done: {} };
  return res.json({ queue: pending, ...first });
}

export const config = { api: { bodyParser: false } };
