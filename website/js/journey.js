/* Process: one project travels from brief to live site while you scroll; launch date planner below */
(() => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, C = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), S = (t) => { t = C(t); return t * t * (3 - 2 * t); }, L = (a, b, t) => a + (b - a) * t;
  const root = document.querySelector("[data-pz]");
  if (root && RM) root.classList.add("is-static");
  if (root && !RM) {
    const q = (s) => root.querySelector(s), qa = (s) => [...root.querySelectorAll(s)];
    const area = q(".pz__a"), obj = q(".pz__o"), bar = q(".pz__br"), url = q(".pz__br span"), faces = [0, 1, 2, 3, 4].map((i) => q(".pz__f" + i)), steps = qa(".pz__s"), rail = qa(".pz__r button"), ty = q(".pz__ty"), text = ty.dataset.t, sd = q(".pz__sd"), ok = q(".pz__ok"), tl = q(".pz__tl"), cards = qa(".pz__bd span"), ds = q(".pz__ds"), cu = q(".pz__cu"), cm = qa(".pz__cm p"), d3 = q(".pz__3d"), d30 = q(".pz__30"), dots = qa(".pz__30 i"), N = 6, CUT = .76;
    let W = 0, H = 0, cur = -1, tgt = 0, raf = 0, on = -1, typed = -1, top = 0, span = 1;
    const size = () => { W = area.clientWidth; H = area.clientHeight; const r = root.getBoundingClientRect(); top = r.top + scrollY; span = root.offsetHeight - innerHeight; };
    const box = (i) => { const m = W < 560; if (i === 0) { const w = Math.min(W * (m ? .84 : .64), 450); return [w, Math.min(H * .9, w * 1.12), -3]; } if (i === 1) { const w = Math.min(W * (m ? .92 : .74), 520); return [w, Math.min(H * .96, w * 1.1), 2]; } const b = i > 3 ? 36 : 0, w = Math.min(W * (i === 2 ? .94 : 1), (H - b - (i === 5 ? 60 : 0)) * 1.6); return [w, i === 2 ? Math.min(H * .84, w * .66) : w / 1.6 + b, 0]; };
    /* where each board card sits: [column, row] at 0, 1/3, 2/3 and the end of the step */
    const PATH = [[[0,0],[1,0],[2,0],[2,0]], [[0,1],[0,0],[1,0],[2,1]], [[0,2],[1,1],[1,1],[2,2]], [[0,3],[0,1],[0,0],[1,0]], [[0,4],[0,2],[2,1],[2,3]]];
    function draw(p) {
      const x = C(p) * N, i = Math.min(N - 1, Math.floor(x)), f = i === N - 1 ? x - i : C((x - i) / CUT), t = i === N - 1 ? 0 : S((x - i - CUT) / (1 - CUT)), a = box(i), b = box(Math.min(N - 1, i + 1)), g = (k) => i > k ? 1 : i === k ? f : 0;
      obj.style.width = L(a[0], b[0], t) + "px"; obj.style.height = L(a[1], b[1], t) + "px"; obj.style.transform = `translate(-50%,-50%) rotate(${L(a[2], b[2], t)}deg)` + (t > 0 && t < 1 ? ` scale(${1 - Math.sin(t * Math.PI) * .04})` : "");
      const e = i + t; faces.forEach((el, k) => { const v = k === 4 ? S(e - 3.02) * 1 : k === 3 ? (e > 3.98 ? 0 : S((e - 2.35) / .45)) : 1 - S((Math.abs(e - k) - .1) / .45), show = k === 4 ? e >= 3.3 : v > .01; el.style.opacity = k === 4 ? (e >= 3.98 ? 1 : 0) : v; el.style.visibility = show ? "visible" : "hidden"; });
      const ch = S((e - 3.3) / .6); bar.style.height = ch * 36 + "px"; bar.style.opacity = ch;
      const n = Math.round(C(g(0) / .72) * text.length); if (n !== typed) { typed = n; ty.textContent = text.slice(0, n); ty.classList.toggle("is-end", n === text.length); } sd.classList.toggle("is-go", g(0) > .84);
      tl.style.setProperty("--p", C(g(1) / .55)); ok.classList.toggle("is-go", g(1) > .74); const oT = g(1) > .74 ? "Approved" : "Approve"; if (ok.textContent !== oT) ok.textContent = oT;
      const k2 = Math.min(3, Math.floor(g(2) * 3.6)); cards.forEach((c, k) => { const s = PATH[k][k2]; c.style.setProperty("--c", s[0]); c.style.setProperty("--r", s[1]); c.classList.toggle("is-done", s[0] === 2); });
      const w3 = S((g(3) - .06) / .54); ds.style.clipPath = `inset(0 ${(1 - w3) * 100}% 0 0)`; cu.style.left = w3 * 100 + "%"; cu.style.opacity = w3 > .005 && w3 < .995 ? 1 : 0; cm[0].classList.toggle("is-on", g(3) > .68); cm[1].classList.toggle("is-on", g(3) > .86);
      const o4 = i === 4 ? Math.sin(C(f / .92) * Math.PI) ** .7 : 0; d3.style.setProperty("--e", o4.toFixed(4)); obj.classList.toggle("is-3d", o4 > .001); if (o4) bar.style.opacity = ch * (1 - C(o4 * 4));
      const live = i === 5 && f > .12; obj.classList.toggle("is-live", live); const u = live ? "your-domain.com" : "preview link, private"; if (url.textContent !== u) url.textContent = u;
      d30.classList.toggle("is-on", i === 5 && f > .12); const lit = Math.round(C((g(5) - .16) / .64) * 30); dots.forEach((d, k) => d.classList.toggle("is-on", k < lit));
      const s = Math.min(N - 1, Math.floor(e + .5)); if (s !== on) { on = s; steps.forEach((el, k) => { el.classList.toggle("is-on", k === s); el.classList.toggle("is-past", k < s); }); rail.forEach((r, k) => r.toggleAttribute("aria-current", k === s)); }
      rail.forEach((r, k) => r.style.setProperty("--p", C(x - k)));
    }
    const tick = () => { cur += (tgt - cur) * .16; if (Math.abs(tgt - cur) < .0002) cur = tgt; draw(cur); raf = cur === tgt ? 0 : requestAnimationFrame(tick); };
    const kick = () => { tgt = C((scrollY - top) / span); if (cur < 0) cur = tgt; if (!raf) raf = requestAnimationFrame(tick); };
    root.classList.add("is-live-stage"); size(); kick(); addEventListener("scroll", kick, { passive: true }); addEventListener("resize", () => { size(); draw(cur); }); addEventListener("load", () => { size(); kick(); });
    new ResizeObserver(() => { size(); if (cur >= 0) draw(cur); }).observe(document.body);
    rail.forEach((r) => r.addEventListener("click", () => { size(); scrollTo({ top: top + span * (+r.dataset.go + (+r.dataset.go === 5 ? .9 : CUT * .92)) / N, behavior: "smooth" }); }));
  }

  /* launch date planner */
  const P = document.querySelector("[data-pdl]"); if (!P) return;
  const D = JSON.parse(P.querySelector("script").textContent), q = (s) => P.querySelector(s), rng = q("input"), strip = q(".pdl__b"), DAY = 864e5; let kind = "website.1";
  const fmt = (d) => d.toLocaleDateString("en-GB", { day: "numeric", month: "long" }), add = (d, n) => { const r = new Date(d); r.setDate(r.getDate() + n); return r; }, wd = (d) => { while (d.getDay() % 6 === 0) d = add(d, 1); return d; }, work = (d, n) => { while (n--) d = wd(add(d, 1)); return d; };
  const NB = innerWidth < 700 ? 60 : 120; strip.innerHTML = "<i></i>".repeat(NB); const bars = [...strip.children];
  function calc() {
    const off = +rng.value, t0 = new Date(); t0.setHours(12, 0, 0, 0); const send = add(t0, off), plan = work(send, 1), kick = work(plan, 2), [a, b, usd] = D[kind], l1 = wd(add(kick, a * 7)), l2 = wd(add(kick, b * 7)), fix = add(l2, 30);
    rng.style.setProperty("--v", off / 60); q("[data-when]").textContent = off === 0 ? "today" : off === 1 ? "tomorrow" : "on " + fmt(send);
    q("[data-live]").textContent = `${l1.getMonth() === l2.getMonth() ? l1.getDate() : fmt(l1)} and ${fmt(l2)}`; q('[data-d="plan"]').textContent = fmt(plan); q('[data-d="kick"]').textContent = fmt(kick); q('[data-d="fix"]').textContent = fmt(fix);
    const total = Math.max(120, (fix - t0) / DAY + 2), at = (d) => (d - t0) / DAY / total * NB, k = at(kick), x = at(l1), y = at(l2), z = at(fix), s = at(send); bars.forEach((el, i) => { el.className = i < s ? "" : i < k ? "a" : i < x ? "b" : i <= Math.max(y, x + 1) ? "c" : i < z ? "d" : ""; });
    q(".pdl__go a").href = `contact.html?est=${kind}#brief`;
  }
  P.addEventListener("click", (e) => { const b = e.target.closest("[data-kind]"); if (!b) return; kind = b.dataset.kind; P.querySelectorAll("[data-kind]").forEach((x) => { x.classList.toggle("is-on", x === b); x.setAttribute("aria-pressed", x === b); }); calc(); });
  rng.addEventListener("input", calc); calc();
})();
