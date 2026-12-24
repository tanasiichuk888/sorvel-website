// Sorvel site worker
// 1. www.sorvel.agency -> sorvel.agency (301)
// 2. POST /api/e        -> anonymous visit events (page views, scroll, time, clicks, lead actions) into a Durable Object
// 3. /scoreboard        -> private growth dashboard (behind Cloudflare Access), data from /scoreboard/api
//    /stats             -> same dashboard for the phone: private link sorvel.agency/stats?key=SCOREBOARD_KEY, remembered 90 days
// 4. everything else    -> the static site in ./website
//
// Secrets (Workers > sorvel-website > Settings > Variables and Secrets):
//   CF_ACCOUNT_ID   Cloudflare account id
//   CF_API_TOKEN    API token with "Account Analytics: Read"
//   ACCESS_TEAM     Zero Trust team domain, e.g. sorvel.cloudflareaccess.com
//   ACCESS_AUD      Access application audience (AUD) tag for /scoreboard
//   GSC_KEY         Google service account JSON key (Search Console read access), optional
//   SCOREBOARD_KEY  long random secret for the /stats private link (optional; /stats stays closed without it)
//   TG_BOT_TOKEN    Telegram bot token from @BotFather (optional: hot-visitor alerts)
//   TG_CHAT_ID      your Telegram chat id, e.g. from @userinfobot (optional)

import { DurableObject } from "cloudflare:workers";
import DASHBOARD from "./scoreboard.html";

const HOST = "sorvel.agency";
const EVENT_TYPES = new Set(["brief_start", "brief", "audit", "telegram", "whatsapp", "email", "view", "scroll", "click", "time", "field", "form_seen"]);
const HOT = 6;  // visit score that counts as a hot lead (and triggers a Telegram alert)
const TARGET = new Set(["United States", "United Kingdom", "Canada", "Australia", "Ireland", "Germany", "Netherlands", "Switzerland",
  "Sweden", "Norway", "Denmark", "France", "Belgium", "Austria", "Finland", "Spain", "Italy", "Israel", "United Arab Emirates", "Singapore", "New Zealand"]);

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname === "www." + HOST) {
      url.hostname = HOST;
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === "/api/e") return collect(request, env);
    if (url.pathname === "/scoreboard" || url.pathname.startsWith("/scoreboard/")) return scoreboard(request, env, url, "access");
    if (url.pathname === "/stats" || url.pathname.startsWith("/stats/")) return scoreboard(request, env, url, "key");
    return env.ASSETS.fetch(request);
  },
  // hourly: ask Search Console for new searches, so "spotted 3 h ago" is right even when nobody opens the dashboard
  async scheduled(event, env, ctx) {
    if (env.GSC_KEY && env.LEADS) ctx.waitUntil(searchConsole(env, ranges(7)).catch(() => {}));
    if (env.LEADS) ctx.waitUntil(indexNow(env).catch(() => {}));
  },
};

/* ------------------------------------------------------ AI search visibility */
// Weekly manual check: is Sorvel named or sorvel.agency linked in the ChatGPT / Perplexity answer?
const AI_PROMPTS = [{"g": "Recommend a provider", "q": ["Best Webflow agency for SaaS startups", "Best Webflow agency for small businesses", "Best Webflow design agency in Europe", "Recommend a Framer website designer", "Best Framer agency for startups", "Who can migrate my WordPress site to Webflow?", "WordPress to Webflow migration agency", "Wix to Webflow migration service", "Best web design agency for fintech companies", "Web designer for an AI startup website", "Website design agency for SaaS companies", "Affordable B2B website design agency", "Landing page designer for a product launch", "Freelance Webflow designer with a fixed price", "Web design agency that gives a fixed quote", "Figma to Webflow developer", "Website redesign agency for a startup", "Web design agency for dental practices", "Website designer for therapists and psychologists", "Website designer for vacation rentals with direct booking", "Restaurant website design agency", "Construction company website designer", "Law firm website design agency", "Travel and tourism website design company", "Shopify store designer for a redesign", "Real estate website design agency", "Website designer for consulting firms", "Website design for a medical clinic", "Web designer for a nonprofit website", "Website designer for an online course business", "Web design agency for home services companies", "Website designer for a beauty salon", "Product UI designer for a SaaS dashboard", "UX audit service for a website", "Brand identity and website design for a startup"]}, {"g": "Explain or price (your articles)", "q": ["How much does a Webflow website cost?", "Webflow pricing explained", "Is Webflow worth it for a small business?", "How much does a SaaS website cost?", "How much does a landing page cost?", "How much does a website redesign cost?", "How much does a Framer website cost?", "How much does a website cost for a small business in 2026?", "WordPress to Webflow migration cost", "How to migrate WordPress to Webflow without losing SEO", "How to move a website from Wix to Webflow", "Can I export my Wix site to Webflow?", "Webflow vs Framer: which is better?", "Webflow vs WordPress for a business website", "Webflow vs Wix", "Framer vs WordPress", "Web design agency vs freelancer: which to hire?", "How to choose a web design agency", "What should a website brief include?", "Dental website design cost", "What does a dental practice website need?", "What does a therapist website need?", "Therapist website cost", "How to get direct bookings for a vacation rental", "Best booking engine for a vacation rental website", "Restaurant website must-haves", "Restaurant website cost", "Construction company website cost", "What should a construction company website include?", "Law firm website design cost", "What should a law firm website include?", "Travel agency website design tips", "B2B website design best practices", "Shopify store design cost", "Shopify store redesign checklist", "Website design for AI startups", "What makes a good SaaS homepage?", "How long does it take to build a Webflow website?", "How to get my website cited by ChatGPT", "What is GEO (generative engine optimization)?", "How to make a website rank in AI search", "Do I need a custom website or a template?", "How to redesign a website without losing SEO", "What is a good landing page conversion rate?", "Webflow agency or in-house designer?"]}];
const aiWeek = (t = Date.now()) => { const d = new Date(t); d.setUTCHours(0, 0, 0, 0); d.setUTCDate(d.getUTCDate() - ((d.getUTCDay() + 6) % 7)); return d.toISOString().slice(0, 10); };

/* --------------------------------------------------------------- IndexNow */
// Tells Bing (which ChatGPT search uses), Yandex, Seznam and Naver about new pages in sitemap.xml.
// Runs hourly with the cron; each URL is sent once. The key file lives at /<key>.txt in ./website.
const INDEXNOW_KEY = "af80ac1f851802426b01270fe166be42";
async function indexNow(env) {
  const res = await env.ASSETS.fetch(new Request("https://sorvel.agency/sitemap.xml"));
  if (!res.ok) return;
  const urls = [...(await res.text()).matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());
  const store = leadStore(env);
  const fresh = await store.unsentUrls(urls);
  if (!fresh.length) return;
  const r = await fetch("https://api.indexnow.org/indexnow", {
    method: "POST",
    headers: { "content-type": "application/json; charset=utf-8" },
    body: JSON.stringify({ host: "sorvel.agency", key: INDEXNOW_KEY, keyLocation: `https://sorvel.agency/${INDEXNOW_KEY}.txt`, urlList: fresh.slice(0, 10000) }),
  });
  if (r.status === 200 || r.status === 202) await store.markUrlsSent(fresh);
}

/* ------------------------------------------------------------------ events */

async function collect(request, env) {
  if (request.method !== "POST") return new Response(null, { status: 405 });
  const ok = new Response(null, { status: 204 });
  const ua = request.headers.get("user-agent") || "";
  if (/bot|crawl|spider|headless|lighthouse/i.test(ua) || (request.cf && request.cf.botManagement && request.cf.botManagement.verifiedBot)) return ok;
  let b;
  try { b = JSON.parse((await request.text()).slice(0, 2000)); } catch { return ok; }
  if (!b || !EVENT_TYPES.has(b.t) || !env.LEADS) return ok;
  const clip = (v, n = 120) => String(v || "").replace(/[^\w\-./:@ ]/g, "").slice(0, n);
  const v = Number.isFinite(+b.v) ? Math.max(0, Math.min(1800, Math.round(+b.v))) : null;
  const k = b.t === "click" ? String(b.k || "").replace(/[<>\u0000-\u001f]/g, "").slice(0, 110) : b.t === "scroll" ? clip(b.k, 3) : b.t === "field" ? clip(b.k, 24) : "";
  // page views also carry coarse, anonymous context: device type, browser, city and the network's name (never the IP address)
  const cf = request.cf || {};
  const ctx = b.t === "view" ? { dv: device(ua), ct: [cf.city, cf.region].filter(Boolean).filter((x, i, a) => a.indexOf(x) === i).join(", ").slice(0, 60), org: String(cf.asOrganization || "").slice(0, 60) } : {};
  const path = (x) => (clip(x).replace(/\.html$/, "").replace(/\/index$/, "/") || "/");
  await leadStore(env).add({ t: b.t, p: path(b.p), s: clip(b.s, 60) || "direct", c: (request.cf && request.cf.country) || "", l: path(b.l),
    i: String(b.i || "").replace(/[^a-z0-9]/g, "").slice(0, 16), k, v: b.t === "time" ? v : null, ...ctx });
  return ok;
}
const leadStore = (env) => env.LEADS.get(env.LEADS.idFromName("leads"));

/* "Mobile · iPhone · Safari" from the user-agent string */
function device(ua) {
  const type = /iPad|Tablet|PlayBook|Silk|(Android(?!.*Mobile))/i.test(ua) ? "Tablet" : /Mobi|iPhone|iPod|Android.*Mobile|Windows Phone/i.test(ua) ? "Mobile" : "Desktop";
  const os = /iPhone|iPad|iPod/.test(ua) ? "iOS" : /Android/.test(ua) ? "Android" : /Mac OS X/.test(ua) ? "macOS" : /Windows/.test(ua) ? "Windows" : /CrOS/.test(ua) ? "ChromeOS" : /Linux/.test(ua) ? "Linux" : "";
  const br = /Edg\//.test(ua) ? "Edge" : /OPR\/|Opera/.test(ua) ? "Opera" : /SamsungBrowser/.test(ua) ? "Samsung" : /Firefox|FxiOS/.test(ua) ? "Firefox"
    : /LinkedInApp/.test(ua) ? "LinkedIn app" : /Instagram/.test(ua) ? "Instagram app" : /FBAN|FBAV/.test(ua) ? "Facebook app" : /Telegram/.test(ua) ? "Telegram app"
    : /CriOS|Chrome\//.test(ua) ? "Chrome" : /Safari\//.test(ua) ? "Safari" : "";
  return [type, os, br].filter(Boolean).join(" · ");
}

/* group raw events into visits; shared by the dashboard and the hot-visit alert */
function visits(ev) {
  const S = new Map();
  for (const e of ev) {
    let x = S.get(e.i);
    if (!x) S.set(e.i, x = { i: e.i, start: e.ts, end: e.ts, s: e.s, c: e.c, l: e.l, dv: "", ct: "", org: "", pages: [], secs: 0, brief: 0, audit: 0, start_b: 0, contact: 0, seen: 0, fields: [], clicks: [] });
    x.end = e.ts;
    if (e.t === "view") { x.pages.push({ p: e.p, ts: e.ts, secs: 0, depth: 0 }); if (!x.dv && e.dv) { x.dv = e.dv; x.ct = e.ct || ""; x.org = e.org || ""; } }
    if (e.t === "time") { x.secs += e.v || 0; const pg = [...x.pages].reverse().find((q) => q.p === e.p); if (pg) pg.secs += e.v || 0; }
    if (e.t === "scroll") { const pg = [...x.pages].reverse().find((q) => q.p === e.p); if (pg) pg.depth = Math.max(pg.depth, +e.k || 0); }
    if (e.t === "brief") x.brief = 1;
    if (e.t === "audit") x.audit = 1;
    if (e.t === "brief_start") x.start_b = 1;
    if (e.t === "form_seen") x.seen = 1;
    if (e.t === "field" && e.k) { x.fields = x.fields.filter((f) => f !== e.k); x.fields.push(e.k); }
    if (e.t === "telegram" || e.t === "whatsapp" || e.t === "email") x.contact = 1;
    if (e.t === "click" && x.clicks.length < 12) x.clicks.push(e.k);
  }
  for (const x of S.values()) x.score = score(x);
  return [...S.values()].filter((x) => x.pages.length);
}
/* how interested a visit looks: pricing and contact pages, case studies, time, form and contact actions */
function score(x) {
  const has = (re) => x.pages.some((q) => re.test(q.p));
  let n = 0;
  if (has(/^\/pricing/)) n += 3;
  if (has(/^\/contact/)) n += 2;
  n += Math.min(2, new Set(x.pages.filter((q) => /^\/work\/./.test(q.p)).map((q) => q.p)).size);
  if (has(/^\/(services|solutions)\//)) n += 1;
  if (has(/^\/blog/)) n += 1;
  if (x.pages.length >= 3) n += 1;
  if (x.secs >= 60) n += 1;
  if (x.secs >= 180) n += 2;
  if (x.fields.length) n += 2;
  if (x.start_b) n += 5;
  if (x.contact) n += 5;
  if (x.brief) n += 10;
  if (x.audit) n += 10;
  return n;
}

/* One SQLite-backed Durable Object keeps every lead event (a few per day, tiny). */
export class LeadStore extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS ev (ts INTEGER NOT NULL, t TEXT NOT NULL, p TEXT, s TEXT, c TEXT, l TEXT)`);
    this.sql.exec(`CREATE INDEX IF NOT EXISTS ev_ts ON ev (ts)`);
    // v2: visit id (i), detail (k: click label or scroll mark), number (v: seconds on page)
    const cols = this.sql.exec(`PRAGMA table_info(ev)`).toArray().map((r) => r.name);
    for (const [c, ty] of [["i", "TEXT"], ["k", "TEXT"], ["v", "INTEGER"], ["dv", "TEXT"], ["ct", "TEXT"], ["org", "TEXT"]]) if (!cols.includes(c)) this.sql.exec(`ALTER TABLE ev ADD COLUMN ${c} ${ty}`);
    this.sql.exec(`CREATE INDEX IF NOT EXISTS ev_i ON ev (i)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS alerted (i TEXT PRIMARY KEY, ts INTEGER)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS gq (k TEXT PRIMARY KEY, ts INTEGER NOT NULL)`);   // Google searches: when the dashboard first saw each one
  }
  /* AI search visibility: one row per prompt per week (yes 1 / no 0; null clears) */
  aiTable() { this.sql.exec(`CREATE TABLE IF NOT EXISTS aiw (wk TEXT NOT NULL, q TEXT NOT NULL, yes INTEGER NOT NULL, PRIMARY KEY (wk, q))`); }
  aiSet(wk, q, yes) {
    this.aiTable();
    if (yes == null) this.sql.exec(`DELETE FROM aiw WHERE wk = ? AND q = ?`, wk, q);
    else this.sql.exec(`INSERT OR REPLACE INTO aiw (wk, q, yes) VALUES (?, ?, ?)`, wk, q, yes);
  }
  aiGet(wk) {
    this.aiTable();
    const checks = {}, last = {};
    for (const r of this.sql.exec(`SELECT q, yes FROM aiw WHERE wk = ?`, wk)) checks[r.q] = r.yes;
    const prevWk = this.sql.exec(`SELECT MAX(wk) AS w FROM aiw WHERE wk < ?`, wk).one().w;
    let prev = null;
    if (prevWk) {
      prev = { week: prevWk, yes: 0, checked: 0 };
      for (const r of this.sql.exec(`SELECT q, yes FROM aiw WHERE wk = ?`, prevWk)) { last[r.q] = r.yes; prev.checked++; prev.yes += r.yes; }
    }
    const hist = this.sql.exec(`SELECT wk, SUM(yes) AS yes, COUNT(*) AS n FROM aiw GROUP BY wk ORDER BY wk DESC LIMIT 12`).toArray().reverse();
    return { checks, last, prev, hist };
  }
  /* IndexNow: sitemap URLs not yet sent to search engines */
  unsentUrls(urls) {
    this.sql.exec(`CREATE TABLE IF NOT EXISTS ix (u TEXT PRIMARY KEY, ts INTEGER NOT NULL)`);
    const sent = new Set(this.sql.exec(`SELECT u FROM ix`).toArray().map((r) => r.u));
    return urls.filter((u) => !sent.has(u));
  }
  markUrlsSent(urls) {
    for (const u of urls) this.sql.exec(`INSERT OR IGNORE INTO ix (u, ts) VALUES (?, ?)`, u, Date.now());
  }
  /* records the searches not seen before and returns {query: first-seen ms}; 0 = already there when tracking started */
  seenQueries(keys) {
    const first = this.sql.exec(`SELECT COUNT(*) AS n FROM gq`).one().n === 0, now = first ? 0 : Date.now();
    for (const k of keys) this.sql.exec(`INSERT OR IGNORE INTO gq (k, ts) VALUES (?, ?)`, k, now);
    const out = {};
    for (const r of this.sql.exec(`SELECT k, ts FROM gq`)) out[r.k] = r.ts;
    return out;
  }
  add(e) {
    // keep 13 months of statistics (privacy policy promise); prune now and then
    if (Math.random() < 0.02) this.sql.exec(`DELETE FROM ev WHERE ts < ?`, Date.now() - 396 * 864e5);
    this.sql.exec(`INSERT INTO ev (ts, t, p, s, c, l, i, k, v, dv, ct, org) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`, Date.now(), e.t, e.p, e.s, e.c, e.l, e.i || "", e.k || "", e.v, e.dv || null, e.ct || null, e.org || null);
    if (e.i && e.t !== "scroll") return this.hotCheck(e.i);
  }
  /* once a visit crosses the hot score, send one Telegram message about it */
  async hotCheck(i) {
    if (!this.env.TG_BOT_TOKEN || !this.env.TG_CHAT_ID) return;
    if (this.sql.exec(`SELECT 1 FROM alerted WHERE i = ?`, i).toArray().length) return;
    const ev = this.sql.exec(`SELECT ts, t, p, s, c, l, i, k, v, dv, ct, org FROM ev WHERE i = ? ORDER BY ts LIMIT 400`, i).toArray();
    const x = visits(ev)[0];
    if (!x || x.score < HOT) return;
    this.sql.exec(`INSERT OR IGNORE INTO alerted (i, ts) VALUES (?, ?)`, i, Date.now());
    if (Math.random() < 0.05) this.sql.exec(`DELETE FROM alerted WHERE ts < ?`, Date.now() - 30 * 864e5);
    await telegram(this.env, hotText(x));
  }
  async testAlert() {
    return telegram(this.env, "✅ <b>Sorvel alerts are on.</b>\nYou will get a message here when a hot visitor is on sorvel.agency.");
  }
  /* What people do on the site: funnel, pages (time, scroll), clicks, exits, recent visits */
  behavior(a, b) {
    const ev = this.sql.exec(`SELECT ts, t, p, s, c, l, i, k, v, dv, ct, org FROM ev WHERE ts >= ? AND ts < ? AND i != '' ORDER BY ts LIMIT 80000`, a, b).toArray();
    const sess = visits(ev);
    const isCase = (p) => /^\/work\/[^/]+/.test(p);
    const f = (fn) => sess.filter(fn).length;
    const funnel = [
      ["Visited the site", sess.length],
      ["Opened a case study", f((x) => x.pages.some((q) => isCase(q.p)))],
      ["Opened pricing", f((x) => x.pages.some((q) => /^\/pricing/.test(q.p)))],
      ["Started a brief", f((x) => x.start_b)],
      ["Sent a brief", f((x) => x.brief)],
      ["Asked for a mini-audit", f((x) => x.audit)],
      ["Clicked WhatsApp, Telegram or email", f((x) => x.contact)],
    ].map(([k, v]) => ({ k, v }));
    const P = new Map();
    for (const x of sess) for (const q of x.pages) {
      let r = P.get(q.p); if (!r) P.set(q.p, r = { k: q.p, views: 0, secs: 0, timed: 0, deep: 0, depthSum: 0, r25: 0, r50: 0, r75: 0, r100: 0 });
      r.views++; r.secs += q.secs; if (q.secs) r.timed++; if (q.depth >= 75) r.deep++; r.depthSum += q.depth;
      if (q.depth >= 25) r.r25++; if (q.depth >= 50) r.r50++; if (q.depth >= 75) r.r75++; if (q.depth >= 100) r.r100++;
    }
    const pages = [...P.values()].sort((x, y) => y.views - x.views).slice(0, 20)
      .map((r) => ({ k: r.k, views: r.views, avg: r.timed ? Math.round(r.secs / r.timed) : null, deep: r.views ? r.deep / r.views : 0, depth: r.views ? Math.round(r.depthSum / r.views) : 0,
        reach: [r.r25, r.r50, r.r75, r.r100].map((n) => (r.views ? n / r.views : 0)) }));
    const top = (m, n = 10) => [...m].sort((x, y) => y[1] - x[1]).slice(0, n).map(([k, v]) => ({ k, v }));
    const count = (fn) => { const m = new Map(); for (const x of sess) { const k = fn(x); if (k) m.set(k, (m.get(k) || 0) + 1); } return m; };
    const C = new Map(); for (const e of ev) if (e.t === "click" && e.k) C.set(e.k, (C.get(e.k) || 0) + 1);
    const clicks = top(C, 15);
    const exits = top(count((x) => x.pages[x.pages.length - 1].p));
    const single = f((x) => x.pages.length === 1 && x.secs < 10);
    const secsAll = sess.map((x) => x.secs).sort((m, n) => m - n);
    const median = secsAll.length ? secsAll[Math.floor(secsAll.length / 2)] : 0;
    // who: devices, cities, networks
    const devType = top(count((x) => (x.dv || "").split(" · ")[0]), 4);
    const browsers = top(count((x) => (x.dv || "").split(" · ").slice(1).join(" · ")), 8);
    const cities = top(count((x) => x.ct ? x.ct + (x.c ? " · " + x.c : "") : ""), 10);
    // AI assistants: ChatGPT, Claude, Perplexity, Gemini, Copilot (referrer host or utm_source)
    const AI = [["chatgpt", /chatgpt|openai/], ["Claude", /claude/], ["Perplexity", /perplexity/], ["Gemini", /gemini|bard/], ["Copilot", /copilot|bing\.com\/chat/], ["Other AI", /you\.com|phind|grok|deepseek|meta\.ai|mistral/]];
    const aiOf = (src) => { for (const [n, re] of AI) if (re.test(src || "")) return n === "chatgpt" ? "ChatGPT" : n; return ""; };
    const aiSess = sess.filter((x) => aiOf(x.s));
    const ai = { visits: aiSess.length, hot: aiSess.filter((x) => x.score >= HOT).length, leads: aiSess.filter((x) => x.brief || x.audit || x.contact || x.start_b).length,
      by: top(count((x) => aiOf(x.s)), 6), pages: top(count((x) => aiOf(x.s) ? x.pages[0].p : ""), 6) };
    const orgs = top(count((x) => x.org), 10);
    // where people drop off: the brief form, step by step
    const form = { seen: f((x) => x.seen), touched: f((x) => x.fields.length), step1: f((x) => x.start_b), sent: f((x) => x.brief),
      lastField: top(count((x) => (x.fields.length && !x.brief ? x.fields[x.fields.length - 1] : "")), 8) };
    // sources and entry pages: which ones bring interested people
    const qual = (key) => {
      const m = new Map();
      for (const x of sess) { const k = key(x); let r = m.get(k); if (!r) m.set(k, r = { k, visits: 0, hot: 0, leads: 0, bounce: 0 });
        r.visits++; if (x.score >= HOT) r.hot++; if (x.brief || x.audit || x.contact || x.start_b) r.leads++; if (x.pages.length === 1 && x.secs < 10) r.bounce++; }
      return [...m.values()].sort((p, q) => q.visits - p.visits).slice(0, 10);
    };
    const sources = qual((x) => x.s || "direct");
    const entries = qual((x) => x.pages[0].p);
    // when: weekday x hour, in the studio's time zone
    const fmtW = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Madrid", weekday: "short", hour: "2-digit", hourCycle: "h23" });
    const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
    const heat = DAYS.map(() => Array(24).fill(0));
    for (const x of sess) { const parts = Object.fromEntries(fmtW.formatToParts(new Date(x.start)).map((p) => [p.type, p.value])); const d = DAYS.indexOf(parts.weekday); if (d >= 0) heat[d][+parts.hour % 24]++; }
    const hot = f((x) => x.score >= HOT), warm = f((x) => x.score >= 3 && x.score < HOT);
    const recent = sess.slice().sort((x, y) => y.start - x.start).slice(0, 60)
      .map((x) => ({ at: x.start, s: x.s, c: x.c, ct: x.ct, org: x.org, dv: x.dv, score: x.score, secs: x.secs, brief: x.brief, audit: x.audit, started: x.start_b, contact: x.contact,
        pages: x.pages.slice(0, 30).map((q) => ({ p: q.p, secs: q.secs, depth: q.depth })), clicks: x.clicks }));
    return { sessions: sess.length, bounce: sess.length ? single / sess.length : 0, median, hot, warm, hotAt: HOT, funnel, pages, clicks, exits, recent,
      devType, browsers, cities, orgs, form, sources, entries, heat, ai };
  }
  report(a, b, withGroups) {
    const rows = this.sql.exec(`SELECT t, strftime('%Y-%m-%d', ts / 1000, 'unixepoch') AS d, COUNT(*) AS n FROM ev WHERE ts >= ? AND ts < ? GROUP BY t, d ORDER BY d`, a, b).toArray();
    if (!withGroups) return { rows: rows.filter((r) => ["brief", "brief_start", "telegram", "whatsapp", "email"].includes(r.t)) };
    const grp = (col) => this.sql.exec(`SELECT ${col} AS k, COUNT(*) AS v FROM ev WHERE ts >= ? AND ts < ? AND t IN ('brief','audit','telegram','whatsapp','email') GROUP BY k ORDER BY v DESC LIMIT 10`, a, b).toArray();
    // lead chart keeps to lead actions only
    rows.splice(0, rows.length, ...rows.filter((r) => ["brief", "brief_start", "telegram", "whatsapp", "email"].includes(r.t)));
    return { rows, src: grp("s"), land: grp("l") };
  }
}

/* ------------------------------------------------------------- scoreboard */

async function scoreboard(request, env, url, mode) {
  if (mode === "key" && url.searchParams.has("key")) return keyLogin(env, url);
  const who = mode === "key" ? await keyUser(request, env) : await accessUser(request, env);
  if (!who.ok) {
    return new Response(`<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Private</title>
<body style="font:16px/1.6 system-ui;background:#0B0C0F;color:#F2EFEA;display:grid;place-items:center;min-height:100vh;margin:0">
<div style="max-width:440px;padding:24px"><h1 style="font-size:22px">This page is private</h1><p style="color:#8E9099">${who.why}</p></div>`,
      { status: 403, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
  }
  const sec = { "cache-control": "no-store", "x-robots-tag": "noindex, nofollow", "x-frame-options": "DENY", "referrer-policy": "no-referrer" };
  if (url.pathname.endsWith("/api/tgtest") && request.method === "POST") {
    const ok = env.LEADS && env.TG_BOT_TOKEN && env.TG_CHAT_ID ? await leadStore(env).testAlert() : false;
    return new Response(JSON.stringify({ ok, configured: !!(env.TG_BOT_TOKEN && env.TG_CHAT_ID) }), { headers: { ...sec, "content-type": "application/json" } });
  }
  if (url.pathname.endsWith("/api/ai")) {
    if (!env.LEADS) return new Response(JSON.stringify({ off: true }), { headers: { ...sec, "content-type": "application/json" } });
    const st = leadStore(env), wk = aiWeek();
    if (request.method === "POST") {
      const b = await request.json().catch(() => ({}));
      if (AI_PROMPTS.some((g) => g.q.includes(b.q))) await st.aiSet(wk, b.q, b.yes == null ? null : b.yes ? 1 : 0);
    }
    const d = await st.aiGet(wk);
    return new Response(JSON.stringify({ groups: AI_PROMPTS, week: wk, ...d }), { headers: { ...sec, "content-type": "application/json" } });
  }
  if (url.pathname.endsWith("/api")) {
    const days = url.searchParams.get("days") === "28" ? 28 : 7;
    const data = await stats(env, days);
    return new Response(JSON.stringify(data), { headers: { ...sec, "content-type": "application/json" } });
  }
  return new Response(DASHBOARD, { headers: { ...sec, "content-type": "text/html; charset=utf-8" } });
}

/* Private phone link: /stats?key=SCOREBOARD_KEY once, then an HttpOnly cookie (a hash of the key) for 90 days.
   Changing SCOREBOARD_KEY in Cloudflare logs every device out. */
const DASH_COOKIE = "sv_dash";
async function keyHash(env) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(env.SCOREBOARD_KEY), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64url(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode("sorvel-dash-v1")));
}
function sameText(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
async function keyLogin(env, url) {
  const ok = env.SCOREBOARD_KEY && env.SCOREBOARD_KEY.length >= 24 && sameText(url.searchParams.get("key") || "", env.SCOREBOARD_KEY);
  if (!ok) return new Response("Not found", { status: 404, headers: { "cache-control": "no-store", "x-robots-tag": "noindex" } });
  return new Response(null, { status: 303, headers: { location: "/stats", "cache-control": "no-store", "referrer-policy": "no-referrer",
    "set-cookie": `${DASH_COOKIE}=${await keyHash(env)}; Path=/stats; Max-Age=7776000; HttpOnly; Secure; SameSite=Lax` } });
}
async function keyUser(request, env) {
  if (env.DEV_OPEN === "1") return { ok: true, email: "dev" };
  if (!env.SCOREBOARD_KEY || env.SCOREBOARD_KEY.length < 24) return { ok: false, why: "The phone link isn't set up yet (SCOREBOARD_KEY is missing)." };
  const c = (request.headers.get("cookie") || "").split(/;\s*/).find((x) => x.startsWith(DASH_COOKIE + "="));
  if (c && sameText(c.slice(DASH_COOKIE.length + 1), await keyHash(env))) return { ok: true, email: "owner" };
  return { ok: false, why: "Open your private link once on this device to see the dashboard." };
}

/* Cloudflare Access: verify the signed JWT the Access proxy adds to every request. Fails closed. */
let certCache = { at: 0, keys: [] };
async function accessUser(request, env) {
  if (env.DEV_OPEN === "1") return { ok: true, email: "dev" };
  if (!env.ACCESS_TEAM || !env.ACCESS_AUD) return { ok: false, why: "Turn on Cloudflare Access for this page first (ACCESS_TEAM and ACCESS_AUD are not set)." };
  const jwt = request.headers.get("cf-access-jwt-assertion");
  if (!jwt) return { ok: false, why: "Sign in through Cloudflare Access to see this page." };
  try {
    const [h, p, s] = jwt.split(".");
    const head = JSON.parse(b64urlText(h)), body = JSON.parse(b64urlText(p));
    const auds = Array.isArray(body.aud) ? body.aud : [body.aud];
    if (!auds.includes(env.ACCESS_AUD)) return { ok: false, why: "Wrong Access application." };
    if (!body.exp || body.exp * 1000 < Date.now()) return { ok: false, why: "Your sign-in expired. Reload to sign in again." };
    if (Date.now() - certCache.at > 3600e3 || !certCache.keys.some((k) => k.kid === head.kid)) {
      const r = await fetch(`https://${env.ACCESS_TEAM}/cdn-cgi/access/certs`);
      certCache = { at: Date.now(), keys: (await r.json()).keys || [] };
    }
    const jwk = certCache.keys.find((k) => k.kid === head.kid);
    if (!jwk) return { ok: false, why: "Unknown signing key." };
    const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
    const valid = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64urlBytes(s), new TextEncoder().encode(h + "." + p));
    return valid ? { ok: true, email: body.email } : { ok: false, why: "Invalid sign-in token." };
  } catch (e) {
    return { ok: false, why: "Could not check your sign-in." };
  }
}
const b64urlBytes = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/").padEnd(Math.ceil(s.length / 4) * 4, "=")), (c) => c.charCodeAt(0));
const b64urlText = (s) => new TextDecoder().decode(b64urlBytes(s));
const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");

/* ------------------------------------------------------------------ stats */

const day = (d) => d.toISOString().slice(0, 10);
function ranges(days) {
  const end = new Date(); end.setUTCHours(0, 0, 0, 0); end.setUTCDate(end.getUTCDate() + 1);      // tomorrow 00:00 UTC (today included)
  const start = new Date(end); start.setUTCDate(start.getUTCDate() - days);
  const pstart = new Date(start); pstart.setUTCDate(pstart.getUTCDate() - days);
  const list = []; for (let d = new Date(start); d < end; d.setUTCDate(d.getUTCDate() + 1)) list.push(day(d));
  return { cur: [start, end], prev: [pstart, start], days: list };
}

async function stats(env, days) {
  const r = ranges(days);
  if (env.DEV_MOCK === "1") return mock(r, days);
  const errors = [];
  const safe = (name, p) => p.catch((e) => { if (!/not connected/.test(e.message)) errors.push(name + ": " + String(e.message || e).slice(0, 300)); return null; });
  const [rumCur, rumPrev, leadsCur, leadsPrev, behavior, behaviorPrev, gsc, ga] = await Promise.all([
    safe("Web Analytics", rum(env, r.cur, true)),
    safe("Web Analytics (previous)", rum(env, r.prev, false)),
    safe("Leads", leadReport(env, r.cur, true)),
    safe("Leads (previous)", leadReport(env, r.prev, false)),
    safe("Behaviour", env.LEADS ? leadStore(env).behavior(r.cur[0].getTime(), r.cur[1].getTime()) : Promise.reject(new Error("not connected"))),
    safe("Behaviour (previous)", env.LEADS ? leadStore(env).behavior(r.prev[0].getTime(), r.prev[1].getTime()).then((x) => ({ sessions: x.sessions, bounce: x.bounce, median: x.median, funnel: x.funnel })) : Promise.reject(new Error("not connected"))),
    env.GSC_KEY ? safe("Search Console", searchConsole(env, r)) : Promise.resolve(null),
    env.GSC_KEY && env.GA_PROPERTY ? safe("Google Analytics", ga4(env, r)) : Promise.resolve(null),
  ]);
  return {
    days, list: r.days, start: day(r.cur[0]), end: day(new Date(r.cur[1] - 864e5)),
    rum: rumCur, rumPrev, leads: leadsCur && leadsCur.rows, leadsPrev: leadsPrev && leadsPrev.rows,
    leadSrc: leadsCur && leadsCur.src, leadLand: leadsCur && leadsCur.land, gsc, ga, behavior, behaviorPrev,
    connected: { analytics: !!(env.CF_API_TOKEN && env.CF_ACCOUNT_ID), events: !!env.LEADS, gsc: !!env.GSC_KEY, ga: !!(env.GSC_KEY && env.GA_PROPERTY), telegram: !!(env.TG_BOT_TOKEN && env.TG_CHAT_ID) },
    errors, at: new Date().toISOString(),
  };
}

/* Cloudflare Web Analytics (RUM) through the GraphQL Analytics API */
async function cfgql(env, query) {
  if (!env.CF_API_TOKEN || !env.CF_ACCOUNT_ID) throw new Error("not connected");
  const res = await fetch("https://api.cloudflare.com/client/v4/graphql", {
    method: "POST", headers: { authorization: "Bearer " + env.CF_API_TOKEN, "content-type": "application/json" },
    body: JSON.stringify({ query }),
  });
  const j = await res.json();
  if (j.errors && j.errors.length) throw new Error(j.errors.map((e) => e.message).join("; "));
  return j.data.viewer.accounts[0] || {};
}

async function rum(env, [a, b], full) {
  const run = async (withBot, noDash = true) => {
    // leave the private dashboard itself out of the site numbers
    const f = `{AND:[{datetime_geq:"${a.toISOString()}"},{datetime_lt:"${b.toISOString()}"},{requestHost_in:["${HOST}","www.${HOST}"]}${noDash ? ',{requestPath_notlike:"/scoreboard%"},{requestPath_notlike:"/stats%"}' : ""}${withBot ? ",{bot:0}" : ""}]}`;
    const g = (alias, dim, n, order = "count_DESC") => `${alias}: rumPageloadEventsAdaptiveGroups(filter:${f},limit:${n},orderBy:[${order}]){count sum{visits} dimensions{${dim}}}`;
    const q = `{viewer{accounts(filter:{accountTag:"${env.CF_ACCOUNT_ID}"}){
      total: rumPageloadEventsAdaptiveGroups(filter:${f},limit:1){count sum{visits}}
      ${g("countries", "countryName", 60, "sum_visits_DESC")}
      ${full ? `${g("byDay", "date", 100, "date_ASC")}
      ${g("refs", "refererHost", 12, "sum_visits_DESC")}
      ${g("paths", "requestPath", 15)}
      ${g("devices", "deviceType", 5, "sum_visits_DESC")}` : ""}
      vitals: rumWebVitalsEventsAdaptiveGroups(filter:${f},limit:5){count quantiles{largestContentfulPaintP75} dimensions{deviceType}}
    }}}`;
    return cfgql(env, q);
  };
  let d;
  try { d = await run(true); } catch (e) {
    if (/bot/i.test(e.message)) { try { d = await run(false); } catch (e2) { if (/requestPath/i.test(e2.message)) d = await run(false, false); else throw e2; } }
    else if (/requestPath/i.test(e.message)) d = await run(true, false);
    else throw e;
  }
  if (d.paths) d.paths = d.paths.filter((x) => !String(x.dimensions.requestPath || "").startsWith("/scoreboard") && !String(x.dimensions.requestPath || "").startsWith("/stats"));
  const n = (x) => (x && x[0] ? x[0] : null);
  const tot = n(d.total);
  const visits = tot ? tot.sum.visits : 0, views = tot ? tot.count : 0;
  // Web Analytics returns ISO country codes ("US"); show full names
  const countries = (d.countries || []).map((x) => ({ k: countryName(x.dimensions.countryName), v: x.sum.visits }));
  // country rows are counted separately from the total and can add up to a little more; share is out of the country sum
  const ctotal = countries.reduce((s, c) => s + c.v, 0);
  const target = countries.filter((c) => TARGET.has(c.k)).reduce((s, c) => s + c.v, 0);
  const share = Math.min(1, ctotal ? target / ctotal : 0);
  const vit = {}; (d.vitals || []).forEach((x) => { vit[(x.dimensions.deviceType || "other").toLowerCase()] = { p75: lcpMs(x.quantiles.largestContentfulPaintP75), n: x.count }; });
  const out = { visits, views, countries, target: Math.min(target, visits || target), targetShare: share, lcp: vit };
  if (full) {
    out.byDay = (d.byDay || []).map((x) => ({ d: x.dimensions.date, visits: x.sum.visits, views: x.count }));
    out.refs = (d.refs || []).map((x) => ({ k: x.dimensions.refererHost || "Direct", v: x.sum.visits }));
    out.paths = (d.paths || []).map((x) => ({ k: x.dimensions.requestPath || "/", v: x.count }));
    out.devices = (d.devices || []).map((x) => ({ k: x.dimensions.deviceType || "other", v: x.sum.visits }));
  }
  return out;
}

let regionNames = null;
function countryName(v) {
  if (!v) return "Unknown";
  if (/^[A-Z]{2}$/.test(v)) {
    try { regionNames = regionNames || new Intl.DisplayNames(["en"], { type: "region" }); return regionNames.of(v) || v; } catch { return v; }
  }
  return v;
}
/* LCP comes back in microseconds; keep milliseconds */
const lcpMs = (v) => Math.round((Number(v) || 0) / 1000);

/* Lead events from the LeadStore Durable Object */
async function leadReport(env, [a, b], withGroups) {
  if (!env.LEADS) throw new Error("not connected");
  const r = await leadStore(env).report(a.getTime(), b.getTime(), withGroups);
  const num = (rows) => (rows || []).map((x) => ({ ...x, n: x.n != null ? Number(x.n) : undefined, v: x.v != null ? Number(x.v) : undefined }));
  return { rows: num(r.rows), src: num(r.src), land: num(r.land) };
}

/* Google Search Console (service account, read-only) */
let gToken = { at: 0, tok: "" };
async function googleToken(env) {
  if (gToken.tok && Date.now() < gToken.at) return gToken.tok;
  const sa = JSON.parse(env.GSC_KEY);
  const now = Math.floor(Date.now() / 1000);
  const enc = (o) => b64url(new TextEncoder().encode(JSON.stringify(o)));
  const unsigned = enc({ alg: "RS256", typ: "JWT" }) + "." + enc({ iss: sa.client_email, scope: "https://www.googleapis.com/auth/webmasters.readonly https://www.googleapis.com/auth/analytics.readonly", aud: "https://oauth2.googleapis.com/token", iat: now, exp: now + 3600 });
  const pem = sa.private_key.replace(/-----[^-]+-----/g, "").replace(/\s+/g, "");
  const key = await crypto.subtle.importKey("pkcs8", Uint8Array.from(atob(pem), (c) => c.charCodeAt(0)), { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(unsigned));
  const res = await fetch("https://oauth2.googleapis.com/token", { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion: unsigned + "." + b64url(sig) }) });
  const j = await res.json();
  if (!j.access_token) throw new Error(j.error_description || j.error || "Google sign-in failed");
  gToken = { tok: j.access_token, at: Date.now() + 3000e3 };
  return gToken.tok;
}
/* Google Analytics 4 (Data API) with the same service account; it needs Viewer access on the GA property */
async function ga4(env, r) {
  const tok = await googleToken(env);
  const d = ([a, b]) => ({ startDate: day(a), endDate: day(new Date(b - 864e5)) });
  const cur = d(r.cur), prev = d(r.prev);
  const req = (o) => ({ dateRanges: [cur], keepEmptyRows: false, ...o });
  const res = await fetch(`https://analyticsdata.googleapis.com/v1beta/properties/${env.GA_PROPERTY}:batchRunReports`, {
    method: "POST", headers: { authorization: "Bearer " + tok, "content-type": "application/json" },
    body: JSON.stringify({ requests: [
      { dateRanges: [cur, prev], metrics: ["activeUsers", "sessions", "screenPageViews", "engagementRate"].map((name) => ({ name })) },
      req({ dimensions: [{ name: "sessionDefaultChannelGroup" }], metrics: [{ name: "sessions" }], limit: 10, orderBys: [{ metric: { metricName: "sessions" }, desc: true }] }),
      req({ dimensions: [{ name: "pagePath" }], metrics: [{ name: "screenPageViews" }], limit: 10, orderBys: [{ metric: { metricName: "screenPageViews" }, desc: true }] }),
      req({ dimensions: [{ name: "eventName" }], metrics: [{ name: "eventCount" }], dimensionFilter: { filter: { fieldName: "eventName", inListFilter: { values: ["generate_lead", "contact_click", "form_start"] } } } }),
      req({ dimensions: [{ name: "sessionSource" }], metrics: [{ name: "sessions" }], limit: 10, orderBys: [{ metric: { metricName: "sessions" }, desc: true }] }),
    ] }),
  });
  const j = await res.json();
  if (!res.ok) throw new Error((j.error && j.error.message) || "Google Analytics request failed");
  const [tot, ch, pg, ev, src] = j.reports || [];
  const rows = (rep) => (rep && rep.rows) || [];
  const totals = { cur: {}, prev: {} };
  const names = ["users", "sessions", "views", "engagement"];
  rows(tot).forEach((x) => { const which = x.dimensionValues && x.dimensionValues[0] && x.dimensionValues[0].value === "date_range_1" ? "prev" : "cur"; x.metricValues.forEach((m, i) => { totals[which][names[i]] = Number(m.value); }); });
  if (rows(tot).length === 1 && !rows(tot)[0].dimensionValues) names.forEach((n, i) => { totals.cur[n] = Number(rows(tot)[0].metricValues[i].value); });
  const kv = (rep) => rows(rep).map((x) => ({ k: x.dimensionValues[0].value, v: Number(x.metricValues[0].value) }));
  const evs = Object.fromEntries(kv(ev).map((x) => [x.k, x.v]));
  return { ...totals, channels: kv(ch), pages: kv(pg), sources: kv(src), leads: evs.generate_lead || 0, contacts: evs.contact_click || 0, formStarts: evs.form_start || 0 };
}
let gscSite = null;   // "sc-domain:sorvel.agency" (Domain property) or "https://sorvel.agency/" (URL-prefix property)
async function searchConsole(env, r) {
  const tok = await googleToken(env);
  if (!gscSite) {
    const res = await fetch("https://www.googleapis.com/webmasters/v3/sites", { headers: { authorization: "Bearer " + tok } });
    const j = await res.json();
    const sites = (j.siteEntry || []).map((x) => x.siteUrl);
    gscSite = ["sc-domain:" + HOST, `https://${HOST}/`, `https://www.${HOST}/`].find((x) => sites.includes(x));
    if (!gscSite) throw new Error("The service account can't see sorvel.agency yet. Add its email as a user in Search Console (Settings, Users and permissions).");
  }
  const q = async ([a, b], dims, limit = 1000) => {
    const res = await fetch(`https://www.googleapis.com/webmasters/v3/sites/${encodeURIComponent(gscSite)}/searchAnalytics/query`, {
      method: "POST", headers: { authorization: "Bearer " + tok, "content-type": "application/json" },
      body: JSON.stringify({ startDate: day(a), endDate: day(new Date(b - 864e5)), dimensions: dims, rowLimit: limit, dataState: "all" }) });
    const j = await res.json();
    if (j.error) throw new Error(j.error.message);
    return j.rows || [];
  };
  // query × date over the last 120 days: tells when each search first showed up, for the "New" badge
  const histEnd = Date.now() + 864e5, histStart = histEnd - 121 * 864e5;
  const [daysCur, daysPrev, qCur, qPrev, pages, qPage, hist] = await Promise.all([q(r.cur, ["date"]), q(r.prev, ["date"]), q(r.cur, ["query"]), q(r.prev, ["query"]), q(r.cur, ["page"], 15), q(r.cur, ["query", "page"], 5000).catch(() => []),
    q([new Date(histStart), new Date(histEnd)], ["query", "date"], 25000).catch(() => [])]);
  const first = new Map(); let lastDay = "";
  for (const x of hist) { const [k, d] = x.keys; if (!first.has(k) || d < first.get(k)) first.set(k, d); if (d > lastDay) lastDay = d; }
  const seen = env.LEADS ? await leadStore(env).seenQueries([...new Set([...first.keys(), ...qCur.map((x) => x.keys[0])])]).catch(() => ({})) : {};
  const spotted = (k) => seen[k] || 0;                                   // ms when it first appeared here, 0 = before tracking
  const isNew = (k) => spotted(k) > Date.now() - 7 * 864e5;
  const sum = (rows, k) => rows.reduce((s, x) => s + (x[k] || 0), 0);
  const brand = (s) => /sorvel/i.test(s);
  const nb = (rows) => rows.filter((x) => !brand(x.keys[0]));
  return {
    clicks: sum(daysCur, "clicks"), impressions: sum(daysCur, "impressions"),
    prevClicks: sum(daysPrev, "clicks"), prevImpressions: sum(daysPrev, "impressions"),
    nbClicks: sum(nb(qCur), "clicks"), prevNbClicks: sum(nb(qPrev), "clicks"),
    byDay: daysCur.map((x) => ({ d: x.keys[0], clicks: x.clicks, impressions: x.impressions })),
    queries: (() => {   // searches new in the last 24 h first, then the top 30 by impressions, plus any other new searches
      const prevPos = new Map(qPrev.map((x) => [x.keys[0], x.position]));
      const topPage = new Map();   // the page Google showed most for each search
      for (const x of qPage) { const [k, p] = x.keys, c = topPage.get(k); if (!c || x.impressions > c.i) topPage.set(k, { p, i: x.impressions }); }
      const fresh = (k) => spotted(k) > Date.now() - 864e5;
      const s = qCur.slice().sort((x, y) => y.impressions - x.impressions);
      const pick = [...s.filter((x) => fresh(x.keys[0])), ...s.filter((x) => !fresh(x.keys[0])).slice(0, 30)];
      const extra = s.filter((x) => !pick.includes(x) && isNew(x.keys[0])).slice(0, 20);
      return [...pick, ...extra].map((x) => { const k = x.keys[0], pp = prevPos.get(k), pg = topPage.get(k);
        return { k, clicks: x.clicks, impressions: x.impressions, pos: Math.round(x.position * 10) / 10, prevPos: pp == null ? null : Math.round(pp * 10) / 10,
          page: pg ? pg.p.replace(/^https?:\/\/[^/]+/, "") || "/" : "", brand: brand(k), isNew: isNew(k), spotted: spotted(k), first: first.get(k) || "" }; });
    })(),
    newCount: qCur.filter((x) => spotted(x.keys[0]) > Date.now() - 864e5).length,   // last 24 hours
    pages: pages.map((x) => ({ k: x.keys[0].replace(/^https?:\/\/[^/]+/, "") || "/", clicks: x.clicks, impressions: x.impressions })),
  };
}

/* local preview only (.dev.vars DEV_MOCK=1): believable sample data, never used in production */
function mock(r, days) {
  const rnd = (a, b) => Math.round(a + Math.random() * (b - a));
  const leads = []; r.days.forEach((d) => { leads.push({ t: "brief", d, n: rnd(0, 2) }, { t: "telegram", d, n: rnd(0, 3) }, { t: "email", d, n: rnd(0, 1) }, { t: "brief_start", d, n: rnd(1, 4) }); });
  const byDay = r.days.map((d) => { const v = rnd(18, 70); return { d, visits: v, views: Math.round(v * 2.3) }; });
  const visits = byDay.reduce((s, x) => s + x.visits, 0);
  const countries = [["United States", .34], ["United Kingdom", .14], ["Spain", .1], ["Germany", .08], ["Ukraine", .07], ["India", .06], ["Canada", .05], ["Australia", .04]].map(([k, f]) => ({ k, v: Math.round(visits * f) }));
  const target = countries.filter((c) => TARGET.has(c.k)).reduce((s, c) => s + c.v, 0);
  const rumObj = (scale) => ({ visits: Math.round(visits * scale), views: Math.round(visits * 2.3 * scale), countries, target: Math.round(target * scale), targetShare: target / visits * (scale < 1 ? .93 : 1),
    lcp: { mobile: { p75: scale < 1 ? 2840 : 2210, n: 140 }, desktop: { p75: 1180, n: 210 } } });
  return { days, list: r.days, start: day(r.cur[0]), end: day(new Date(r.cur[1] - 864e5)),
    rum: { ...rumObj(1), byDay, refs: [{ k: "Direct", v: 120 }, { k: "www.google.com", v: 64 }, { k: "www.linkedin.com", v: 31 }, { k: "www.behance.net", v: 18 }, { k: "dribbble.com", v: 9 }],
      paths: [{ k: "/", v: 300 }, { k: "/work", v: 120 }, { k: "/pricing", v: 90 }, { k: "/work/valhalla-capital", v: 44 }, { k: "/services/websites", v: 38 }, { k: "/contact", v: 30 }],
      devices: [{ k: "desktop", v: 210 }, { k: "mobile", v: 140 }, { k: "tablet", v: 6 }] },
    rumPrev: rumObj(.8), leads, leadsPrev: leads.map((x) => ({ ...x, n: Math.max(0, x.n - 1) })),
    leadSrc: [{ k: "www.google.com", v: 6 }, { k: "direct", v: 4 }, { k: "www.linkedin.com", v: 3 }], leadLand: [{ k: "/", v: 6 }, { k: "/pricing", v: 4 }, { k: "/work/serverscamp", v: 2 }],
    gsc: { clicks: 41, impressions: 5071, prevClicks: 30, prevImpressions: 2035, nbClicks: 6, prevNbClicks: 5,
      byDay: r.days.map((d) => ({ d, clicks: rnd(0, 6), impressions: rnd(80, 400) })),
      newCount: 1, queries: [{ k: "sorvel agency", clicks: 22, impressions: 60, pos: 1.1, brand: true }, { k: "webflow agency for saas", clicks: 3, impressions: 820, pos: 18.4, brand: false, isNew: true, spotted: Date.now() - 3 * 36e5, first: "2026-10-30", page: "/blog/webflow-pricing.html", prevPos: 31.2 }, { k: "fintech website design", clicks: 2, impressions: 610, pos: 22.7, brand: false }],
      pages: [{ k: "/", clicks: 30, impressions: 2100 }, { k: "/services/websites", clicks: 6, impressions: 900 }] },
    behavior: mockBehavior(r), behaviorPrev: { sessions: 61, bounce: .48, median: 41, funnel: [] },
    connected: { analytics: true, events: true, gsc: true }, errors: [], at: new Date().toISOString() };
}

function mockBehavior(r) {
  const now = Date.now(), m = (min) => now - min * 60e3;
  return { sessions: 74, bounce: .41, median: 52,
    funnel: [{ k: "Visited the site", v: 74 }, { k: "Opened a case study", v: 29 }, { k: "Opened pricing", v: 17 }, { k: "Started a brief", v: 4 }, { k: "Sent a brief", v: 2 }, { k: "Clicked WhatsApp, Telegram or email", v: 5 }],
    pages: [{ k: "/", views: 70, avg: 48, deep: .38, depth: 61 }, { k: "/work", views: 31, avg: 35, deep: .52, depth: 70 }, { k: "/pricing", views: 19, avg: 64, deep: .63, depth: 78 },
      { k: "/work/valhalla-capital", views: 14, avg: 92, deep: .57, depth: 72 }, { k: "/services/saas-website-design", views: 9, avg: 41, deep: .33, depth: 55 }, { k: "/contact", views: 8, avg: 71, deep: .75, depth: 88 }],
    clicks: [{ k: "Start a project → /contact", v: 21 }, { k: "Work → /work", v: 18 }, { k: "Valhalla Capital → /work/valhalla-capital", v: 11 }, { k: "Pricing → /pricing", v: 9 }, { k: "Telegram → t.me", v: 3 }],
    exits: [{ k: "/", v: 33 }, { k: "/work", v: 12 }, { k: "/pricing", v: 9 }, { k: "/contact", v: 6 }],
    recent: [
      { at: m(12), s: "www.linkedin.com", c: "GB", secs: 214, brief: 1, started: 1, contact: 0, pages: [{ p: "/", secs: 40, depth: 75 }, { p: "/work/valhalla-capital", secs: 96, depth: 100 }, { p: "/pricing", secs: 38, depth: 75 }, { p: "/contact", secs: 40, depth: 100 }], clicks: ["Valhalla Capital → /work/valhalla-capital", "Pricing → /pricing", "Start a project → /contact"] },
      { at: m(47), s: "www.google.com", c: "US", secs: 58, brief: 0, started: 0, contact: 0, pages: [{ p: "/services/saas-website-design", secs: 41, depth: 50 }, { p: "/work", secs: 17, depth: 25 }], clicks: ["Work → /work"] },
      { at: m(130), s: "direct", c: "DE", secs: 6, brief: 0, started: 0, contact: 0, pages: [{ p: "/", secs: 6, depth: 25 }], clicks: [] },
      { at: m(300), s: "www.behance.net", c: "CA", secs: 133, brief: 0, started: 0, contact: 1, pages: [{ p: "/", secs: 70, depth: 100 }, { p: "/about", secs: 63, depth: 75 }], clicks: ["Telegram → t.me"] },
    ] };
}

/* ---------------------------------------------------------------- alerts */

const COUNTRY = new Intl.DisplayNames(["en"], { type: "region" });
const escH = (t) => String(t || "").replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" })[c]);
const mmss = (s) => (s >= 60 ? Math.floor(s / 60) + "m " + (s % 60) + "s" : s + "s");
function hotText(x) {
  let country = x.c; try { country = x.c ? COUNTRY.of(x.c) : ""; } catch (e) {}
  const where = [x.ct, country].filter(Boolean).join(", ");
  const name = (p) => (p === "/" ? "Home" : p.replace(/^\/(work|services|solutions|blog)\//, "").replace(/^\//, "").replace(/-/g, " "));
  const done = [x.brief ? "sent a brief" : x.start_b ? "started a brief" : "", x.audit ? "asked for a mini-audit" : "", x.contact ? "clicked WhatsApp/Telegram/email" : ""].filter(Boolean).join(", ");
  return [
    `🔥 <b>Hot visitor on sorvel.agency</b> (score ${x.score})`,
    where && `📍 ${escH(where)}`,
    x.org && `🏢 ${escH(x.org)}`,
    x.dv && `💻 ${escH(x.dv)}`,
    `↪️ From: ${escH(x.s || "direct")}`,
    `🧭 ${escH(x.pages.slice(0, 8).map((q) => name(q.p) + (q.secs ? " " + mmss(q.secs) : "")).join(" → "))}`,
    `⏱ ${mmss(x.secs)} on site` + (done ? ` · ✅ ${escH(done)}` : ""),
  ].filter(Boolean).join("\n");
}
async function telegram(env, text) {
  try {
    const r = await fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/sendMessage`, {
      method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ chat_id: env.TG_CHAT_ID, text, parse_mode: "HTML", disable_web_page_preview: true }),
    });
    return r.ok;
  } catch (e) { return false; }
}
