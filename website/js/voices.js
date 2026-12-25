/* Reviews page: dotted globe that flies between client countries + topic filter for the reviews */
(() => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, D = Math.PI / 180;
  const LAND = "96:00000000000000000000|101:000000o00000000000000|106:000000c000000000000000|111:00000030000000040000000|116:0000001o0000000000000000|120:0000000c0000000000000008|125:0000000300000000000000004|129:00000001o00000000000000400|133:00000000u000000000000000008|137:00000000fo000000000000007g0g|140:000000007s000000000000001u00|144:000000001vg00000u0000001ofs00|147:000000000vs00000fg000000fvvo00|150:000000000fv000007u0000003vvu00|153:0000000007vg00003vg000000vvvo00|156:0000000003vs00000vu6000003vvu000|158:0000000001vvg0000fv1g00001vvv000|161:0000000000vvs00007voc000001vvs100|163:0000000000vvu00007vu60000007vs004|165:g000000001vvv00003vvhg000000vj000|166:0000000003vvvg0001vvo80000003h0000|168:0000000003vvvo0000fvs0000000080000|169:0000000003vvvs0000fvu0000000a01000|170:0000000003vvvu00007vu000000e00f0g0|171:0000000003vvvu00007vu0000000007t000|171:0000000003vvvs0000fvv000001gi1u0000|171:0000000003vvu00000vvvg00001ji300000|171:0000000003vvo00000vvvo000033r000000|171:0000000001vvo00000fvvs000071o000000|171:0000000001vvg00041vvvu000090o000000|170:0000000001vs0000vvvvvu002000100000|169:0000000005vg0001vvvvvu008090000000|168:0000000010g00007vvvvv400o030800000|167:000000003000000fvvvvv001g0f0000000|165:00000000v000000vvvvvjo0703s200000|163:0000000fo000000vvvvvfo0v0v0000000|161:0080001so300001vvvvtvo1u3sg000000|159:0000003o0g00007vvvvnvgfufv000000|157:0000007g0000007vvvvfu1vvvv800000|154:000001fg000000fvvvrvfvvvvu00000|151:000003v0800000fvvvfjvvvvvo00000|148:000003vtg00000fvvvvvvvvvu00000|145:00000fvvg00001vu87vvvvvvo0000|142:00001vvvg00001vg0fvvvvvu20000|138:00003vvv000004u07vvvvvvi4000|134:00007vvv00001o2nvjvvvvh1000|130:0000fvvu00007iefsvvvvuo800|126:0000vvvu0000v4s37vvvvu6000|122:0001vvvv0000fnhpvvvvvs000|117:0001vvvs8003vvnvvvvvug00|112:0007vvv3000fvvvvvvvv000|108:000fvvvs003vvvvvvvvs00|103:000vvvvg01bvvvvvvvo40|98:0g1vvjs0020vvvvvvo60|92:0c7vs7g00gjvvvvvo40|87:0svvgq000sfvvvvv00|82:1vvv10o03fvvvvvrg|76:0vvur310vvvvvvvg|70:rvvu8s43rvvvvv|64:jvqsjo0vvvvvu|59:3odefg30fvvg|53:02thu007vi0|47:0207g08s00|41:03ju02600|34:01fg000";

  const box = document.querySelector("[data-globe]");
  if (box) {
    const cv = box.querySelector("canvas"), c = cv.getContext("2d"), card = box.querySelector(".vo__q"), qt = card.querySelector("blockquote"), nm = card.querySelector("b"), ct = card.querySelector("span"), nav = document.querySelector(".vo__n"), btn = [...nav.querySelectorAll("button")];
    const pts = []; LAND.split("|").forEach((r, i) => { const [n, h] = r.split(":"), la = (-56 + i * 2.1) * D; for (let k = 0; k < n; k++) if (parseInt(h[k / 5 | 0], 32) >> (4 - k % 5) & 1) { const lo = (-180 + 360 * k / n) * D; pts.push(Math.cos(la) * Math.sin(lo), Math.sin(la), Math.cos(la) * Math.cos(lo)); } });
    const P = btn.map((b) => { const la = b.dataset.la * D, lo = b.dataset.lo * D; return { la, lo, v: [Math.cos(la) * Math.sin(lo), Math.sin(la), Math.cos(la) * Math.cos(lo)] }; });
    let W = 0, H = 0, dpr = 1, cur = 0, prev = -1, hop = 1, lo = P[0].lo - 1.6, la = .1, vlo = 0, vla = 0, tlo = P[0].lo, tla = 0, drag = null, spin = 0, hold = 0, user = false, seen = false, t0 = 0;
    const size = () => { W = cv.clientWidth; H = cv.clientHeight; dpr = Math.min(2, devicePixelRatio || 1); cv.width = W * dpr; cv.height = H * dpr; if (RM) draw(0, 0); };
    const aim = (i) => { let d = (P[i].lo - lo) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; tlo = lo + d; tla = clamp(P[i].la - .2, -.6, .75); };
    function go(i, byUser) {
      if (byUser) user = true; if (i !== cur) { prev = cur; cur = i; hop = 0; } hold = 0; spin = 0; aim(i); const b = btn[i];
      btn.forEach((x, k) => { x.classList.toggle("is-on", k === i); x.setAttribute("aria-pressed", k === i); });
      if (nav.scrollWidth > nav.clientWidth + 4) nav.scrollTo({ left: b.offsetLeft - (nav.clientWidth - b.offsetWidth) / 2, behavior: RM ? "auto" : "smooth" });
      const put = () => { qt.textContent = b.dataset.q; nm.textContent = b.dataset.n; ct.textContent = b.textContent; card.classList.remove("is-out"); };
      if (RM) { lo = tlo; la = tla; hop = 1; put(); draw(0, 0); } else { card.classList.add("is-out"); clearTimeout(go.t); go.t = setTimeout(put, 520); }
    }
    btn.forEach((b, i) => b.addEventListener("click", () => go(i, true)));
    box.addEventListener("pointerdown", (e) => { if (e.button || e.target.closest(".vo__q")) return; drag = { x: e.clientX, y: e.clientY }; user = true; box.classList.add("is-drag"); });
    addEventListener("pointermove", (e) => { if (!drag) return; const k = 1 / (W * .42), dx = (e.clientX - drag.x) * k, dy = (e.clientY - drag.y) * k; lo -= dx; if (e.pointerType === "mouse") la = clamp(la + dy, -.9, .9); spin = mix(spin, -dx * 60, .5); tlo = lo; tla = la; vlo = vla = 0; hop = 1; drag.x = e.clientX; drag.y = e.clientY; if (RM) draw(0, 0); }, { passive: true });
    const end = () => { if (drag) { drag = null; box.classList.remove("is-drag"); hold = -3; } }; addEventListener("pointerup", end); addEventListener("pointercancel", end);
    const slerp = (a, b, t) => { const w = Math.acos(clamp(a[0] * b[0] + a[1] * b[1] + a[2] * b[2], -1, 1)) || .001, s = Math.sin(w), x = Math.sin((1 - t) * w) / s, y = Math.sin(t * w) / s, h = 1 + Math.sin(t * Math.PI) * Math.min(.32, w * .22); return [0, 1, 2].map((i) => (a[i] * x + b[i] * y) * h); };
    function draw(t, dt) {
      if (dt) {
        if (!drag) { if (Math.abs(spin) > .02) { lo += spin * dt; spin *= Math.exp(-dt * 2.2); tlo = lo; } else { const k = 9, z = 2 * Math.sqrt(k); vlo += ((tlo - lo) * k - vlo * z) * dt; vla += ((tla - la) * k - vla * z) * dt; lo += vlo * dt; la += vla * dt; } hold += dt; }
        hop = Math.min(1, hop + dt / 1.15); if (hold > (user ? 9 : 5) && !drag) go((cur + 1) % P.length); t0 = Math.min(1, t0 + dt / 1.6);
      } else if (RM) t0 = 1;
      const R = Math.min(W, H) * .46 * mix(.82, 1, 1 - Math.pow(1 - t0, 3)), X = W / 2, Y = H / 2, sl = Math.sin(lo), cl = Math.cos(lo), sa = Math.sin(la), ca = Math.cos(la);
      const pr = (v) => { const x = v[0] * cl - v[2] * sl, z = v[0] * sl + v[2] * cl; return [X + x * R, Y - (v[1] * ca - z * sa) * R, v[1] * sa + z * ca]; };
      c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, W, H);
      const g = c.createRadialGradient(X - R * .3, Y - R * .45, R * .1, X, Y, R); g.addColorStop(0, "#1b1b1d"); g.addColorStop(.7, "#0c0c0d"); g.addColorStop(1, "#080808"); c.fillStyle = g; c.beginPath(); c.arc(X, Y, R, 0, 7); c.fill(); c.strokeStyle = "rgba(255,255,255,.2)"; c.lineWidth = 1; c.stroke();
      const s = clamp(R / 135, 1.35, 2.5);
      for (let i = 0; i < pts.length; i += 3) { const a = pts[i], b = pts[i + 1], d = pts[i + 2], x = a * cl - d * sl, z = a * sl + d * cl, q = b * sa + z * ca; if (q < .02) continue; c.fillStyle = `rgba(242,239,234,${(.2 + q * .8) * t0})`; c.fillRect(X + x * R - s / 2, Y - (b * ca - z * sa) * R - s / 2, s, s); }
      P.forEach((p, i) => { if (i === cur) return; const q = pr(p.v); if (q[2] < .05) return; c.fillStyle = `rgba(255,255,255,${.35 + q[2] * .65})`; c.beginPath(); c.arc(q[0], q[1], 3.2, 0, 7); c.fill(); c.strokeStyle = `rgba(255,255,255,${.25 * q[2]})`; c.beginPath(); c.arc(q[0], q[1], 7, 0, 7); c.stroke(); });
      if (prev >= 0 && hop < 1) { const e = hop < .5 ? 2 * hop * hop : 1 - Math.pow(-2 * hop + 2, 2) / 2, a = Math.max(0, e - .45); let l = null; for (let k = 0; k <= 34; k++) { const u = mix(a, e, k / 34), q = pr(slerp(P[prev].v, P[cur].v, u)); const vis = q[2] > -.1 || Math.hypot(q[0] - X, q[1] - Y) > R; if (l && vis) { c.strokeStyle = `rgba(255,255,255,${k / 34})`; c.lineWidth = 2; c.beginPath(); c.moveTo(l[0], l[1]); c.lineTo(q[0], q[1]); c.stroke(); } l = vis ? q : null; } if (l) { c.fillStyle = "#fff"; c.beginPath(); c.arc(l[0], l[1], 4.5, 0, 7); c.fill(); } }
      const q = pr(P[cur].v), on = clamp((hop - .8) / .2, 0, 1); if (q[2] > .05 && on) {
        for (let k = 0; k < 2; k++) { const u = RM ? .5 : (t * .55 + k / 2) % 1; c.strokeStyle = `rgba(255,255,255,${(1 - u) * .8 * on})`; c.lineWidth = 1.4; c.beginPath(); c.arc(q[0], q[1], 7 + u * 26, 0, 7); c.stroke(); }
        c.fillStyle = "#fff"; c.beginPath(); c.arc(q[0], q[1], 6.5, 0, 7); c.fill();
        const cy = card.offsetTop, cx = clamp(q[0], card.offsetLeft + 26, card.offsetLeft + card.offsetWidth - 26); if (cy > q[1] + 14 && !card.classList.contains("is-out")) { c.strokeStyle = `rgba(255,255,255,${.7 * on})`; c.lineWidth = 1; c.beginPath(); c.moveTo(q[0], q[1] + 8); c.lineTo(q[0], mix(q[1], cy, .5)); c.lineTo(cx, mix(q[1], cy, .5)); c.lineTo(cx, cy); c.stroke(); }
      }
    }
    aim(0); size(); new ResizeObserver(size).observe(cv);
    if (!RM) { let raf = 0, last = 0; const tick = (n) => { raf = 0; if (!seen || document.hidden) return; const dt = clamp((n - last) / 1000, .001, .04); last = n; draw(n / 1000, dt); raf = requestAnimationFrame(tick); }, wake = () => { if (seen && !raf && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(tick); } }; new IntersectionObserver((e) => { seen = e[0].isIntersecting; wake(); }).observe(box); document.addEventListener("visibilitychange", wake); }
  }

  /* ---------- topic filter ---------- */
  const grid = document.querySelector(".vth__c"); if (!grid) return;
  const cards = [...grid.children], fb = [...document.querySelectorAll(".vth__f button")], more = document.querySelector(".vth__more"), STEP = innerWidth < 760 ? 6 : 10; let f = "all", lim = STEP;
  const base = cards.map((k) => k.querySelector(".k"));
  function paint(from) {
    const vis = cards.filter((k) => f === "all" || k.dataset.g.split(" ").includes(f)); cards.forEach((k) => { k.hidden = true; });
    vis.slice(0, lim).forEach((k, i) => {
      k.hidden = false; const old = k.querySelector(".k"), orig = base[cards.indexOf(k)], has = (s) => s.dataset.t.split(" ").includes(f), pick = f === "all" || has(orig) ? orig : [...k.querySelectorAll("blockquote span")].find(has) || orig;
      if (old !== pick) { old.classList.remove("k"); pick.classList.add("k"); } const n = pick.textContent.length; k.classList.toggle("vc--l", n < 64); k.classList.toggle("vc--w", i % 5 === 0);
      if (i >= from && !RM) k.animate([{ opacity: 0, transform: "translateY(28px)" }, { opacity: 1, transform: "none" }], { duration: 650, delay: Math.min(i - from, 8) * 55, easing: "cubic-bezier(.16,1,.3,1)", fill: "backwards" });
    }); more.hidden = vis.length <= lim;
  }
  fb.forEach((b) => b.addEventListener("click", () => { f = b.dataset.f; lim = STEP; fb.forEach((x) => { const on = x === b; x.classList.toggle("is-on", on); x.setAttribute("aria-pressed", on); }); paint(0); const y = grid.getBoundingClientRect().top; if (y < 60) scrollTo({ top: y + scrollY - (innerWidth < 1000 ? 150 : 110), behavior: RM ? "auto" : "smooth" }); if (innerWidth < 1000) b.parentElement.scrollTo({ left: b.offsetLeft - 20, behavior: "smooth" }); }));
  more.addEventListener("click", () => { const a = lim; lim += STEP; paint(a); });
  grid.addEventListener("click", (e) => { const m = e.target.closest(".vc__m"); if (!m) return; const o = m.closest(".vc").classList.toggle("is-open"); m.setAttribute("aria-expanded", o); m.textContent = o ? "Show less" : "Read full review"; });
  grid.classList.add("is-js"); paint(999);
})();
