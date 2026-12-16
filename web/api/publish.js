// GET /api/publish?v=&s=  -> the "Yes, publish" button in the review email: private -> public
// owner 2026-12-16 (growth): &sh=id1,id2 -> those Shorts are scheduled public one a day at 18:00 IST after it;
// &c=text -> the channel posts that question comment under the video (pin it in Studio; the API can't pin).
import { ok, sign } from "./_lib.js";

const page = (title, msg) => `<!doctype html><meta name=viewport content="width=device-width,initial-scale=1">
<title>${title}</title><body style="font:18px/1.5 system-ui;background:#111;color:#eee;display:grid;place-items:center;
min-height:90vh;text-align:center;padding:16px"><div><h1>${title}</h1><p>${msg}</p></div>`;

export default async function handler(req, res) {
  const { v, s } = req.query;
  const sh = req.query.sh || "", c = req.query.c || "";
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  const msg = sh || c ? `pub:${v}:${sh}:${c}` : "pub:" + v;
  if (!/^[\w-]{11}$/.test(v || "") || !ok(s, sign(msg))) return res.status(403).send(page("❌ Link not valid", ""));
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
    if (st.privacyStatus === "public") return res.send(page("✅ Already public", `<a style="color:#8ab4ff" href="https://youtu.be/${v}">youtu.be/${v}</a>`));
    const setStatus = (id, cur, extra) => fetch("https://www.googleapis.com/youtube/v3/videos?part=status", {
      method: "PUT", headers: H,
      body: JSON.stringify({ id, status: { embeddable: cur.embeddable, license: cur.license,
        selfDeclaredMadeForKids: cur.selfDeclaredMadeForKids, containsSyntheticMedia: cur.containsSyntheticMedia, ...extra } }),
    });
    const r = await setStatus(v, st, { privacyStatus: "public" });
    if (!r.ok) throw new Error(await r.text());
    const notes = [];
    // Shorts: one a day at 18:00 IST (12:30 UTC), starting tomorrow
    for (const [k, id] of shorts.entries()) {
      try {
        const cs = (await (await fetch(`https://www.googleapis.com/youtube/v3/videos?part=status&id=${id}`, { headers: H })).json()).items?.[0]?.status;
        if (!cs || cs.privacyStatus === "public") continue;
        const at = new Date(); at.setUTCDate(at.getUTCDate() + k + 1); at.setUTCHours(12, 30, 0, 0);
        const rr = await setStatus(id, cs, { privacyStatus: "private", publishAt: at.toISOString() });
        notes.push(rr.ok ? `Short ${k + 1}: goes public ${at.toISOString().slice(0, 10)}, 6 PM` : `Short ${k + 1}: not scheduled (${rr.status})`);
      } catch (e) { notes.push(`Short ${k + 1}: not scheduled`); }
    }
    if (c) {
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
