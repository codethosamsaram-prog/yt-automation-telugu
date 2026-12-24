// GET /api/publish?v=&s=  -> the "Yes, publish" button in the review email: private -> public
// owner 2026-12-23 (growth): &sh=id1,id2 -> those Shorts are scheduled into the next free 8 AM / 1 PM / 6 PM / 9 PM IST
// slots after it (also when the video was already made public by hand in Studio);
// &c=text -> the channel posts that question comment under the video (pin it in Studio; the API can't pin).
import { ok, sign } from "./_lib.js";

const page = (title, msg) => `<!doctype html><meta name=viewport content="width=device-width,initial-scale=1">
<title>${title}</title><body style="font:18px/1.5 system-ui;background:#111;color:#eee;display:grid;place-items:center;
min-height:90vh;text-align:center;padding:16px"><div><h1>${title}</h1><p>${msg}</p></div>`;

export const SLOTS_UTC = [[2, 30], [7, 30], [12, 30], [15, 30]];   // 08:00, 13:00, 18:00, 21:00 IST

/** The next n free slots, at least 30 min from now; taken = publishAt times already used by other Shorts. */
export function freeSlots(n, taken = [], now = new Date()) {
  const used = new Set(taken.map((t) => new Date(t).getTime())), out = [];
  for (let d = 0; out.length < n && d < 60; d++) {
    for (const [h, m] of SLOTS_UTC) {
      const t = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + d, h, m);
      if (out.length < n && t > now.getTime() + 30 * 60e3 && !used.has(t)) out.push(new Date(t));
    }
  }
  return out;
}

const ist = (t) => t.toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", hour: "numeric", minute: "2-digit" });

export default async function handler(req, res) {
  const { v, s } = req.query;
  const sh = req.query.sh || "", c = req.query.c || "";
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  // owner 2026-12-24: videos publish by themselves now (ytauto/autopublish.py). "pub2" = every older mail's link is dead, so a
  // rejected version (Kailasa, 24 Dec) can't go public by a tap on an old mail.
  const msg = `pub2:${v}:${sh}:${c}`;
  if (!/^[\w-]{11}$/.test(v || "") || !ok(s, sign(msg))) return res.status(403).send(page("Nothing to do", "This link is switched off. Checked videos now go public by themselves at 6 PM."));
  const shorts = sh.split(",").filter((x) => /^[\w-]{11}$/.test(x));
  try {
    const t = await (await fetch("https://oauth2.googleapis.com/token", {
      method: "POST",
      body: new URLSearchParams({ client_id: process.env.YT_CLIENT_ID, client_secret: process.env.YT_CLIENT_SECRET,
                                  refresh_token: process.env.YT_REFRESH_TOKEN, grant_type: "refresh_token" }),
    })).json();
    const H = { Authorization: `Bearer ${t.access_token}`, "Content-Type": "application/json" };
    const cur = await (await fetch(`https://www.googleapis.com/youtube/v3/videos?part=status&id=${v}`, { headers: H })).json();
    const st = cur.items?.[0]?.status;
    if (!st) throw new Error("video not found");
    const already = st.privacyStatus === "public";
    if (already && !shorts.length) return res.send(page("✅ Already public", `<a style="color:#8ab4ff" href="https://youtu.be/${v}">youtu.be/${v}</a>`));
    const setStatus = (id, cur, extra) => fetch("https://www.googleapis.com/youtube/v3/videos?part=status", {
      method: "PUT", headers: H,
      body: JSON.stringify({ id, status: { embeddable: cur.embeddable, license: cur.license,
        selfDeclaredMadeForKids: cur.selfDeclaredMadeForKids, containsSyntheticMedia: cur.containsSyntheticMedia, ...extra } }),
    });
    if (!already) {
      const r = await setStatus(v, st, { privacyStatus: "public" });
      if (!r.ok) throw new Error(await r.text());
    }
    const notes = [];
    // times already taken by earlier Shorts (the last 50 uploads); if this fails, only double-booking is possible
    let taken = [];
    if (shorts.length) {
      try {
        const yt = async (p) => (await fetch(`https://www.googleapis.com/youtube/v3/${p}`, { headers: H })).json();
        const up = (await yt("channels?part=contentDetails&mine=true")).items[0].contentDetails.relatedPlaylists.uploads;
        const ids = (await yt(`playlistItems?part=contentDetails&maxResults=50&playlistId=${up}`)).items.map((x) => x.contentDetails.videoId);
        taken = (await yt(`videos?part=status&id=${ids.join(",")}`)).items.map((x) => x.status.publishAt).filter(Boolean);
      } catch (e) { notes.push("Could not read the other scheduled Shorts."); }
    }
    const slots = freeSlots(shorts.length, taken);
    for (const [k, id] of shorts.entries()) {
      try {
        const cs = (await (await fetch(`https://www.googleapis.com/youtube/v3/videos?part=status&id=${id}`, { headers: H })).json()).items?.[0]?.status;
        if (!cs || cs.privacyStatus === "public" || cs.publishAt) continue;   // public or already scheduled: leave it
        const at = slots.shift();
        const rr = await setStatus(id, cs, { privacyStatus: "private", publishAt: at.toISOString() });
        notes.push(rr.ok ? `Short ${k + 1}: goes public ${ist(at)}` : `Short ${k + 1}: not scheduled (${rr.status})`);
      } catch (e) { notes.push(`Short ${k + 1}: not scheduled`); }
    }
    if (c && !already) {
      const cr = await fetch("https://www.googleapis.com/youtube/v3/commentThreads?part=snippet", {
        method: "POST", headers: H,
        body: JSON.stringify({ snippet: { videoId: v, topLevelComment: { snippet: { textOriginal: c } } } }),
      });
      notes.push(cr.ok ? "Question comment posted: pin it in YouTube Studio → Comments." : `Comment not posted (${cr.status}).`);
    }
    res.send(page("✅ Published!", `Your video is live: <a style="color:#8ab4ff" href="https://youtu.be/${v}">youtu.be/${v}</a>`
      + (notes.length ? "<br><br>" + notes.join("<br>") : "")));
  } catch (e) {
    res.status(500).send(page("⚠️ Could not publish", String(e).slice(0, 300) + "<br>Open YouTube Studio and set it to Public by hand."));
  }
}
