/* Pricing: pick items, the receipt prints itself, one click sends the whole estimate to the brief */
(() => {
  const root = document.querySelector("[data-est]"); if (!root) return;
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, D = JSON.parse(document.getElementById("est-data").textContent), $ = (n) => "$" + n.toLocaleString("en-US"), q = (s) => root.querySelector(s), qa = (s) => [...root.querySelectorAll(s)];
  const sel = { p: new Map([["website", { o: 0, q: 1 }]]), m: new Map() }; let mode = "p", last = 0, touched = false;
  const list = q(".rc__l"), num = q(".rc__n"), paper = q(".rc__p"), go = q(".rc__go"), dock = q(".es__dock"), rows = Object.fromEntries(qa(".es__i").map((e) => [e.dataset.id, e])), cp = q(".rc__cp");
  const code = () => [...sel[mode]].map(([id, s]) => id + "." + s.o + (s.q > 1 ? "." + s.q : "")).join(",");
  const price = (id, s) => D[id].o[s.o][1] + (D[id].x ? D[id].x * (s.q - 1) : 0);

  function roll(v) { /* odometer */
    const t = $(v); num.setAttribute("aria-label", t); const old = [...num.children].map((c) => c.dataset.c || "").join("").padStart(t.length, " "); num.replaceChildren();
    [...t].forEach((ch, i) => { const s = document.createElement("span"); s.dataset.c = ch; s.setAttribute("aria-hidden", "true"); if (/\d/.test(ch)) { const from = /\d/.test(old[old.length - t.length + i]) ? +old[old.length - t.length + i] : 0, w = document.createElement("i"); w.textContent = "0123456789"; w.style.setProperty("--n", RM ? +ch : from); s.className = "d"; s.append(w); if (!RM) requestAnimationFrame(() => requestAnimationFrame(() => { w.style.transitionDelay = (t.length - i) * 35 + "ms"; w.style.setProperty("--n", +ch); })); } else s.textContent = ch; num.append(s); });
  }
  const weeks = (t) => { const m = t.match(/(\d+)(?: to (\d+))? (day|week)/); if (!m) return null; const k = m[3] === "day" ? .2 : 1; return [m[1] * k, (m[2] || m[1]) * k, t]; };
  function render(init) {
    const S = sel[mode], keep = new Map([...list.children].map((l) => [l.dataset.id, l])), want = []; let sum = 0, exact = true, long = null;
    Object.entries(rows).forEach(([id, el]) => { const s = S.get(id), on = !!s && D[id].m === mode; el.classList.toggle("is-on", on); el.querySelector(".es__h").setAttribute("aria-pressed", on); el.querySelector(".es__b").inert = !on; if (on) { el.querySelectorAll("[data-o]").forEach((b) => { const k = +b.dataset.o === s.o; b.classList.toggle("is-on", k); b.setAttribute("aria-pressed", k); }); const qn = el.querySelector(".es__qty b"); if (qn) qn.textContent = s.q + (s.q > 1 ? " pages" : " page"); el.querySelector("strong").lastChild; } });
    S.forEach((s, id) => { const d = D[id], o = d.o[s.o], v = price(id, s); sum += v; if (!d.e) exact = false; const w = weeks(o[2]); if (w && (!long || w[1] > long[1])) long = w; want.push([id, d.n, [o[0], s.q > 1 ? s.q + " pages" : "", o[2]].filter(Boolean).join(" · "), $(v)]); });
    if (mode === "p" && S.has("audit") && S.size > 1) { sum -= 750; want.push(["credit", "UX audit credit", "Credited when you continue", "−$750"]); }
    want.forEach(([id, n, sub, v], i) => {
      let li = keep.get(id); if (!li) { li = document.createElement("li"); li.dataset.id = id; li.innerHTML = "<div><p><b></b><span></span></p><strong></strong></div>"; if (!init && !RM) { li.className = "is-new"; li.addEventListener("animationend", () => li.classList.remove("is-new"), { once: true }); } }
      keep.delete(id); li.querySelector("b").textContent = n; li.querySelector("span").textContent = sub; li.querySelector("strong").textContent = v; if (list.children[i] !== li) list.insertBefore(li, list.children[i] || null);
    });
    keep.forEach((li) => { if (RM || init) li.remove(); else { li.classList.add("is-gone"); li.dataset.id = ""; setTimeout(() => li.remove(), 320); } });
    const none = !S.size; root.classList.toggle("is-none", none); q(".rc__tl").textContent = none ? "Nothing picked yet" : (exact ? "Total" : "Total from") + (mode === "m" && !(S.size === 1 && S.has("hours")) ? ", per month" : "");
    if (sum !== last || init) roll(sum); last = sum;
    q(".rc__w").textContent = none ? "Choose something on the left to start." : mode === "m" ? "Billed monthly. Pause or cancel anytime." : (long ? (S.size > 1 ? "Longest part takes " : "Takes ") + long[2] + ". " : "") + (S.size === 1 && S.has("audit") ? "Credited if you continue." : "Paid in two milestones.");
    const href = none ? "contact.html#brief" : "contact.html?est=" + code() + "#brief"; go.href = href; dock.querySelector("a").href = href; q(".es__dt").textContent = none ? "$0" : $(sum) + (mode === "m" ? " / mo" : ""); q(".es__dn").textContent = none ? "Nothing picked" : S.size > 1 ? S.size + " items, " + (exact ? "total" : "from") : D[[...S.keys()][0]].n + (exact ? "" : ", from");
    qa("[data-set]").forEach((b) => b.classList.toggle("is-on", b.dataset.set === [...S].map(([i, s]) => i + "." + s.o).join(",")));
    bars(); if (!init && !RM) { paper.classList.remove("is-feed"); void paper.offsetWidth; paper.classList.add("is-feed"); }
    if (touched) try { history.replaceState(null, "", none ? location.pathname : "#e=" + code()); } catch (e) {}
  }
  function bars() { let h = 7; for (const ch of code()) h = (h * 31 + ch.charCodeAt(0)) >>> 0; let x = 0, g = []; while (x < 100) { h = (h * 1103515245 + 12345) >>> 0; const w = .5 + (h >> 16) % 4 * .45, s = .5 + (h >> 20) % 3 * .5; g.push(`#0A0A0A ${x}% ${x + w}%`, `transparent ${x + w}% ${x + w + s}%`); x += w + s; } q(".rc__bar").style.background = `linear-gradient(90deg,${g.join(",")})`; }
  function setMode(m) { mode = m; qa("[data-m]").forEach((b) => { const on = b.dataset.m === m; b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on); }); qa("[data-mode]").forEach((e) => { e.hidden = e.dataset.mode !== m; }); q("[data-set-row]").hidden = m !== "p"; if (m === "m" && !sel.m.size) sel.m.set("plan-full", { o: 0, q: 1 }); }
  function add(id, o, n) { const d = D[id]; if (!d) return; const S = sel[d.m]; if (d.r) [...S.keys()].forEach((k) => D[k].r && S.delete(k)); S.set(id, { o: d.o[o] ? o : 0, q: d.x ? clampQ(n) : 1 }); }
  const clampQ = (n) => Math.min(20, Math.max(1, n || 1));

  root.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return; const it = b.closest(".es__i"), id = it && it.dataset.id;
    if (b.dataset.m) { touched = true; setMode(b.dataset.m); render(); }
    else if (b.dataset.set) { touched = true; sel.p.clear(); b.dataset.set.split(",").forEach((c) => { const [i, o] = c.split("."); add(i, +o); }); render(); }
    else if (b.dataset.o) { touched = true; sel[mode].get(id).o = +b.dataset.o; render(); }
    else if (b.dataset.q) { touched = true; const s = sel[mode].get(id); s.q = clampQ(s.q + +b.dataset.q); render(); }
    else if (b.classList.contains("es__h")) { touched = true; const S = sel[mode]; S.has(id) ? S.delete(id) : add(id, 0); render(); }
    else if (b === cp) { const u = location.origin + location.pathname + "#e=" + code(); (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(() => { cp.textContent = "Link copied"; }, () => { cp.textContent = u; }); setTimeout(() => { cp.textContent = "Copy a link to this estimate"; }, 2400); }
  });
  go.addEventListener("click", (e) => { if (RM || e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); paper.classList.add("is-torn"); setTimeout(() => { location.href = go.href; }, 520); });
  addEventListener("pageshow", () => paper.classList.remove("is-torn"));

  /* links: #audit, #plan-full or a shared #e=website.1,brand.0 */
  function fromHash() { const h = decodeURIComponent(location.hash.slice(1)); if (h.startsWith("e=")) { const c = h.slice(2).split(",").map((x) => x.split(".")).filter(([i]) => D[i]); if (!c.length) return; const m = D[c[0][0]].m; sel[m].clear(); c.forEach(([i, o, n]) => D[i].m === m && add(i, +o || 0, +n)); setMode(m); } else if (D[h]) { sel[D[h].m].clear(); add(h, 0); setMode(D[h].m); } }
  fromHash(); render(true); addEventListener("hashchange", () => { fromHash(); render(); });
  requestAnimationFrame(() => root.classList.add("is-ready"));
  new IntersectionObserver((e) => dock.classList.toggle("is-on", e[0].isIntersecting && innerWidth < 1000)).observe(q(".es__c"));
  new IntersectionObserver((e) => dock.classList.toggle("is-off", e[0].isIntersecting), { rootMargin: "0px 0px -120px 0px" }).observe(go);
})();
