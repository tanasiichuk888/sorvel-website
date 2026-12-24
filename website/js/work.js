/* Work page: filters with animated reflow, "show all", quick look window */
(() => {
  const grid = document.querySelector(".wkg"); if (!grid) return;
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, cards = [...grid.querySelectorAll(".wkc[data-g]")], tail = grid.querySelector(".wkc--cta"), more = document.querySelector(".wk__more"), btns = [...document.querySelectorAll(".wkf button")];
  const FIRST = innerWidth < 760 ? 10 : 20; let f = "all", open = false;
  const list = () => cards.filter((c) => f === "all" || c.dataset.g.split(" ").includes(f));
  function layout(anim) {
    const before = new Map(cards.concat(tail).filter((c) => !c.hidden).map((c) => [c, c.getBoundingClientRect()]));
    const vis = list(), cut = f === "all" && !open ? FIRST : vis.length, pat = [3, 3, 2, 2, 2];
    cards.forEach((c) => { c.hidden = true; }); let used = 0;
    vis.slice(0, cut).forEach((c, i) => { c.hidden = false; const s = pat[i % 5]; c.style.setProperty("--s", s); used = (used + s) % 6; });
    tail.style.setProperty("--s", used ? 6 - used : 6); tail.classList.toggle("is-wide", !used); tail.hidden = cut < vis.length;
    more.hidden = cut >= vis.length;
    const b = btns.find((x) => x.dataset.f === f); tail.querySelector("h3").textContent = f === "all" ? "Your project could be next." : `Need ${/^[aeiou]/.test(b.dataset.t) ? "an" : "a"} ${b.dataset.t} project like these?`;
    tail.href = "contact.html" + (b.dataset.need ? "?need=" + b.dataset.need : "");
    if (!anim || RM || !grid.animate) return;
    let n = 0;
    cards.concat(tail).forEach((c) => {
      if (c.hidden) return; c.classList.add("in"); const a = before.get(c), r = c.getBoundingClientRect(); if (r.top > innerHeight * 1.4 || r.bottom < -200) return;
      const o = { duration: 700, easing: "cubic-bezier(.16,1,.3,1)" };
      if (a) c.animate([{ transform: `translate(${a.left - r.left}px,${a.top - r.top}px) scale(${a.width / r.width})`, transformOrigin: "0 0" }, { transform: "none", transformOrigin: "0 0" }], o);
      else c.animate([{ opacity: 0, transform: "translateY(40px) scale(.94)" }, { opacity: 1, transform: "none" }], { ...o, delay: Math.min(n++, 8) * 45, fill: "backwards" });
    });
  }
  const pick = (k) => { if (!btns.some((b) => b.dataset.f === k)) return; f = k; btns.forEach((b) => { const on = b.dataset.f === k; b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on); }); };
  btns.forEach((b) => b.addEventListener("click", () => { pick(b.dataset.f); layout(true); history.replaceState(null, "", f === "all" ? location.pathname : "#" + f); b.scrollIntoView({ block: "nearest", inline: "center", behavior: RM ? "auto" : "smooth" }); }));
  more.querySelector("button").addEventListener("click", () => { open = true; layout(true); });
  if (location.hash.length > 1) { const k = location.hash.slice(1); if (btns.some((b) => b.dataset.f === k)) { pick(k); addEventListener("load", () => document.getElementById("projects").scrollIntoView()); } }
  layout(false);

  /* card tilt */
  if (!RM && matchMedia("(hover:hover) and (pointer:fine)").matches) cards.forEach((c) => {
    const m = c.querySelector(".wkc__m");
    c.addEventListener("pointermove", (e) => { const r = m.getBoundingClientRect(); m.style.setProperty("--rx", ((.5 - (e.clientY - r.top) / r.height) * 5).toFixed(2) + "deg"); m.style.setProperty("--ry", (((e.clientX - r.left) / r.width - .5) * 7).toFixed(2) + "deg"); });
    c.addEventListener("pointerleave", () => { m.style.setProperty("--rx", "0deg"); m.style.setProperty("--ry", "0deg"); });
  });

  /* quick look */
  const dlg = document.getElementById("wkq"); if (!dlg || !dlg.showModal) return;
  const $ = (s) => dlg.querySelector(s); let cur = null;
  const quick = () => list().filter((c) => c.dataset.q !== undefined);
  function fill(c) {
    cur = c; const d = c.dataset, im = $(".wkq__img img"); im.src = d.img; im.alt = c.querySelector("h3").textContent + " design";
    $("h2").textContent = c.querySelector("h3").textContent; $(".wkq__line").textContent = d.line + " · " + d.kind; $(".wkq__text").textContent = d.text;
    const l = $(".wkq__live"); l.hidden = !d.url; if (d.url) l.href = d.url; $(".wkq__cta").href = "contact.html?need=" + (d.need || "Website");
    if (!RM) $(".wkq__img img").animate([{ opacity: 0, transform: "scale(1.04)" }, { opacity: 1, transform: "none" }], { duration: 600, easing: "cubic-bezier(.16,1,.3,1)" });
  }
  const shut = () => { dlg.close(); };
  const look = (c) => { fill(c); if (!dlg.open) dlg.showModal(); document.documentElement.style.overflow = "hidden"; };
  dlg.addEventListener("close", () => { document.documentElement.style.overflow = ""; });
  const step = (n) => { const q = quick(), i = q.indexOf(cur); fill(q[(i + n + q.length) % q.length]); };
  $(".wkq__x").addEventListener("click", shut); $(".wkq__p").addEventListener("click", () => step(-1)); $(".wkq__n").addEventListener("click", () => step(1));
  dlg.addEventListener("click", (e) => { if (e.target === dlg) shut(); });
  dlg.addEventListener("keydown", (e) => { if (e.key === "ArrowRight") step(1); if (e.key === "ArrowLeft") step(-1); });
  cards.forEach((c) => c.dataset.q !== undefined && c.addEventListener("click", (e) => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); look(c); }));
  if (location.hash.length > 1) { const c = cards.find((x) => x.dataset.s === location.hash.slice(1) && x.dataset.q !== undefined); if (c) look(c); }
  document.addEventListener("work:open", (e) => { const c = cards.find((x) => x.dataset.s === e.detail); if (!c) return; if (c.dataset.q !== undefined) look(c); else location.href = c.href; });
})();
