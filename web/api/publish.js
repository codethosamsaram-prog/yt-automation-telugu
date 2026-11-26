// GET /api/publish?v=&s=  -> the "Yes, publish" button in the review email: private -> public
import { ok, sign } from "./_lib.js";

const page = (title, msg) => `<!doctype html><meta name=viewport content="width=device-width,initial-scale=1">
<title>${title}</title><body style="font:18px/1.5 system-ui;background:#111;color:#eee;display:grid;place-items:center;
min-height:90vh;text-align:center;padding:16px"><div><h1>${title}</h1><p>${msg}</p></div>`;

export default async function handler(req, res) {
  const { v, s } = req.query;
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  if (!/^[\w-]{11}$/.test(v || "") || !ok(s, sign("pub:" + v))) return res.status(403).send(page("❌ Link not valid", ""));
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
    const r = await fetch("https://www.googleapis.com/youtube/v3/videos?part=status", {
      method: "PUT", headers: H,
      body: JSON.stringify({ id: v, status: { privacyStatus: "public", embeddable: st.embeddable, license: st.license,
        selfDeclaredMadeForKids: st.selfDeclaredMadeForKids, containsSyntheticMedia: st.containsSyntheticMedia } }),
    });
    if (!r.ok) throw new Error(await r.text());
    res.send(page("✅ Published!", `Your video is live: <a style="color:#8ab4ff" href="https://youtu.be/${v}">youtu.be/${v}</a>`));
  } catch (e) {
    res.status(500).send(page("⚠️ Could not publish", String(e).slice(0, 300) + "<br>Open YouTube Studio and set it to Public by hand."));
  }
}
