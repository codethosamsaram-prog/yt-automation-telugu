// The channel's website: one article per public video, built from data/site.json (ytauto/site.py). No tracking, no
// cookies, no personal names. / = all stories, /<slug> = one story, /sitemap.xml, /rss.xml, /robots.txt, /<key>.txt.
const DATA = "https://raw.githubusercontent.com/codethosamsaram-prog/yt-automation-telugu/main/data/site.json";
const KEY = "b7c1e64f0a9d4c2e8f35a1d27c90be46";
const HOST = "https://telugu-hidden-knowledge.vercel.app";
const NAME = "TeluguHiddenKnowledge";
const SUB = "https://www.youtube.com/channel/UCXIdEeUI2WZHloizHIJRRIQ?sub_confirmation=1";
const TAG = "గుడులు, మహాభారతం, అంతరిక్షం... దాగిన నిజాలు తెలుగులో, ఆధారాలతో.";

export const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const te = (t) => t.split("|")[0].trim();
const en = (t) => (t.split("|")[1] || "").trim();
const thumb = (id, big) => `https://i.ytimg.com/vi/${id}/${big ? "maxresdefault" : "hqdefault"}.jpg`;
const iso = (s) => `PT${Math.floor(s / 60)}M${s % 60}S`;
const json = (o) => JSON.stringify(o).replace(/</g, "\\u003c");

const CSS = `:root{--bg:#14100c;--card:#211a13;--ink:#f4ead9;--dim:#bfae95;--gold:#f0b429;--line:#3a2e21}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.85 "Noto Sans Telugu",system-ui,sans-serif}
a{color:var(--gold)}header,main,footer{max-width:760px;margin:auto;padding:0 18px}header{display:flex;justify-content:space-between;align-items:center;gap:12px;padding-top:16px;padding-bottom:16px}
.logo{font-weight:700;color:var(--ink);text-decoration:none;font-size:17px}.btn{display:inline-block;background:#d62828;color:#fff;text-decoration:none;font-weight:700;padding:8px 16px;border-radius:8px;font-size:16px;line-height:1.5}
.btn.alt{background:#1f7a4d}h1{font:400 34px/1.45 Ramabhadra,"Noto Sans Telugu",sans-serif;margin:10px 0 4px}h2{font:400 26px/1.5 Ramabhadra,"Noto Sans Telugu",sans-serif;color:var(--gold);margin:38px 0 6px}
.en{color:var(--dim);font-size:16px;line-height:1.6}.v{position:relative;aspect-ratio:16/9;margin:18px 0;border-radius:12px;overflow:hidden;background:#000}.v iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.k{color:var(--gold);margin:4px 0 0}.act{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0}.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));margin:18px 0}
.c{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none;color:var(--ink)}.c img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.c div{padding:12px 14px 14px;line-height:1.55}.c span{display:block;color:var(--dim);font-size:14px;margin-top:4px}
ul{padding-left:20px}li{overflow-wrap:anywhere;margin:4px 0}.small{font-size:15px;line-height:1.6}footer{border-top:1px solid var(--line);margin-top:48px;padding-top:18px;padding-bottom:40px;color:var(--dim);font-size:15px}
@media(max-width:480px){h1{font-size:28px}h2{font-size:23px}}`;

const shell = ({ title, desc, path, image, body, ld, type = "website" }) => `<!doctype html><html lang="te"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(title)}</title><meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${HOST}${path}"><link rel="alternate" type="application/rss+xml" title="${NAME}" href="${HOST}/rss.xml">
<meta property="og:type" content="${type}"><meta property="og:site_name" content="${NAME}"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:url" content="${HOST}${path}">
${image ? `<meta property="og:image" content="${esc(image)}"><meta name="twitter:card" content="summary_large_image">` : ""}<meta name="robots" content="max-image-preview:large,max-video-preview:-1">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;700&family=Ramabhadra&display=swap" rel="stylesheet">
<style>${CSS}</style>${(ld || []).map((o) => `<script type="application/ld+json">${json(o)}</script>`).join("")}</head><body>
<header><a class="logo" href="/">${NAME}</a><a class="btn" href="${SUB}">Subscribe</a></header><main>${body}</main>
<footer>${NAME} · ${esc(TAG)}<br><a href="/about">About us and how we use AI</a> · <a href="/privacy">Privacy</a></footer></body></html>`;

const card = (p) => `<a class="c" href="/${p.slug}"><img loading="lazy" src="${thumb(p.id)}" alt="${esc(te(p.title))}"><div>${esc(te(p.title))}<span>${esc(en(p.title))}</span></div></a>`;

export function home(d) {
  return shell({ title: `${NAME}: తెలుగులో దాగిన నిజాలు | Telugu Mystery Stories`, desc: `${TAG} Temple mysteries, Mahabharata and space stories in Telugu, with sources.`, path: "/",
    image: d.pages[0] && thumb(d.pages[0].id, true), ld: [{ "@context": "https://schema.org", "@type": "WebSite", name: NAME, url: HOST + "/", inLanguage: "te" }],
    body: `<h1>దాగిన నిజాలు, తెలుగులో</h1><p>${esc(TAG)}</p><div class="grid">${d.pages.map(card).join("")}</div>`
      + (d.shorts.length ? `<h2>ఒక్క నిమిషం కథలు</h2><ul>${d.shorts.map((s) => `<li><a href="https://www.youtube.com/shorts/${s.id}">${esc(te(s.title))}</a></li>`).join("")}</ul>` : "") });
}

export function story(d, p) {
  const url = `${HOST}/${p.slug}`, desc = (p.intro[0] || te(p.title)).slice(0, 155);
  const share = "https://wa.me/?text=" + encodeURIComponent(`${te(p.title)} ${url}`);
  const more = d.pages.filter((x) => x.id !== p.id).sort((a, b) => (b.category === p.category) - (a.category === p.category)).slice(0, 4);
  const act = `<div class="act"><a class="btn" href="${SUB}">YouTube లో Subscribe చేయండి</a><a class="btn alt" href="${esc(share)}">WhatsApp లో పంపండి</a></div>`;
  return shell({ title: p.search ? `${p.search} | ${te(p.title)}` : p.title, desc, path: "/" + p.slug, image: thumb(p.id, true), type: "article",
    ld: [{ "@context": "https://schema.org", "@type": "VideoObject", name: p.title, description: p.intro.join(" ") || te(p.title), thumbnailUrl: [thumb(p.id, true)],
      uploadDate: p.published, ...(p.seconds ? { duration: iso(p.seconds) } : {}), embedUrl: `https://www.youtube.com/embed/${p.id}`, inLanguage: "te" },
    { "@context": "https://schema.org", "@type": "Article", headline: te(p.title).slice(0, 110), ...(p.search ? { alternativeHeadline: p.search, keywords: p.search } : {}), image: [thumb(p.id, true)], datePublished: p.published, inLanguage: "te",
      mainEntityOfPage: url, author: { "@type": "Organization", name: NAME, url: HOST + "/" }, publisher: { "@type": "Organization", name: NAME } }],
    body: `<h1>${esc(te(p.title))}</h1>${p.search ? `<p class="k">${esc(p.search)}</p>` : ""}<p class="en">${esc(en(p.title))}</p>
<div class="v"><iframe src="https://www.youtube.com/embed/${p.id}" title="${esc(p.title)}" allow="accelerometer; encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
${p.intro.map((x) => `<p>${esc(x)}</p>`).join("")}${act}
${p.chapters.map((c) => `<h2>${esc(c.title)}</h2>${c.paras.map((x) => `<p>${esc(x)}</p>`).join("")}`).join("")}
${p.english ? `<h2>In English</h2><p class="en">${esc(p.english)}</p>` : ""}
${p.sources.length ? `<h2>ఆధారాలు</h2><ul class="small">${p.sources.map((s) => `<li><a rel="noopener" href="${esc(s.url)}">${esc(s.title)}</a></li>`).join("")}</ul>` : ""}
${act}${more.length ? `<h2>మరిన్ని కథలు</h2><div class="grid">${more.map(card).join("")}</div>` : ""}` });
}

export const about = () => shell({ title: `About ${NAME}`, desc: "Who makes these Telugu stories and how AI is used.", path: "/about", body: `<h1>మా గురించి</h1>
<p>${NAME} తెలుగు వాళ్ల కోసం గుడులు, మహాభారతం, చరిత్ర, అంతరిక్షం కథలు చెప్పే యూట్యూబ్ ఛానెల్. పురాణ కథని కథగానే, నిజాన్ని ఆధారంతో చెప్తాం. ప్రతి పేజీ చివర ఆధారాల లింకులు ఉంటాయి.</p>
<h2>AI ఎలా వాడతాం</h2><p>రీసెర్చ్, స్క్రిప్ట్, వాయిస్, కొన్ని బొమ్మలు AI సహాయంతో తయారవుతాయి. తప్పు కనిపిస్తే మాకు రాయండి, సరిచేస్తాం.</p>
<h2>In English</h2><p class="en">${NAME} is a Telugu YouTube channel about temples, epics, history and space. Research, scripts, narration and some pictures are made with the help of AI. The narrator is an AI voice. Legends are told as legends, and the sources are listed on each page. Found a mistake? Write to telugufiles07@gmail.com and we will correct it.</p>` });

export const privacy = () => shell({ title: `Privacy | ${NAME}`, desc: "This website collects nothing about you.", path: "/privacy", body: `<h1>Privacy</h1>
<div class="en"><p>This website has no accounts, no forms, no cookies of its own and no tracking. We do not collect, store or sell personal data.</p>
<p>Story pages show videos with the YouTube player and use Google Fonts. When a page loads them, Google may receive technical data such as your IP address and may set cookies in the player. Google's own privacy policy applies to that. Our web host keeps short technical logs to run the site.</p>
<p>Our posting tool only publishes our own videos to our own Facebook Page. It does not read, collect or store data about Facebook users, so there is no user data to delete.</p>
<p>Questions: telugufiles07@gmail.com</p></div>` });

export const sitemap = (d) => `<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>${HOST}/</loc></url><url><loc>${HOST}/about</loc></url>${d.pages.map((p) => `<url><loc>${HOST}/${p.slug}</loc><lastmod>${p.published.slice(0, 10)}</lastmod></url>`).join("")}</urlset>`;
export const rss = (d) => `<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>${NAME}</title><link>${HOST}/</link><description>${esc(TAG)}</description><language>te</language>${d.pages.slice(0, 20).map((p) => `<item><title>${esc(p.title)}</title><link>${HOST}/${p.slug}</link><guid>${HOST}/${p.slug}</guid><pubDate>${new Date(p.published).toUTCString()}</pubDate><description>${esc(p.intro[0] || "")}</description></item>`).join("")}</channel></rss>`;

export default async function handler(req, res) {
  const path = decodeURIComponent((req.url || "/").split("?")[0]).replace(/\/+$/, "") || "/";
  const send = (type, body, code = 200) => {
    res.setHeader("Content-Type", type + "; charset=utf-8");
    res.setHeader("Cache-Control", code === 200 ? "public, s-maxage=900, stale-while-revalidate=86400" : "public, s-maxage=60");
    return res.status(code).send(body);
  };
  if (path === `/${KEY}.txt`) return send("text/plain", KEY);
  // Google Search Console: proof that the site is ours; must stay
  if (path === "/google6a2c85d2a51db829.html") return send("text/html", "google-site-verification: google6a2c85d2a51db829.html");
  if (path === "/robots.txt") return send("text/plain", `User-agent: *\nAllow: /\nSitemap: ${HOST}/sitemap.xml\n`);
  if (path === "/about") return send("text/html", about());
  if (path === "/privacy") return send("text/html", privacy());
  let d;
  try {
    const r = await fetch(DATA);
    if (!r.ok) throw new Error(String(r.status));
    d = await r.json();
  } catch { return send("text/html", shell({ title: NAME, desc: TAG, path: "/", body: "<h1>కొద్దిసేపట్లో మళ్ళీ రండి</h1>" }), 503); }
  if (path === "/") return send("text/html", home(d));
  if (path === "/sitemap.xml") return send("application/xml", sitemap(d));
  if (path === "/rss.xml") return send("application/rss+xml", rss(d));
  const p = d.pages.find((x) => "/" + x.slug === path);
  return p ? send("text/html", story(d, p)) : send("text/html", shell({ title: NAME, desc: TAG, path: "/", body: `<h1>ఈ పేజీ దొరకలేదు</h1><p><a href="/">అన్ని కథలు చూడండి</a></p>` }), 404);
}
