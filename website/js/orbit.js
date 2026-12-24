/* Team: the founder in the centre, six disciplines travelling around him in 3D. Drag, tabs or auto. */
(() => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t;
  document.querySelectorAll("[data-orbit]").forEach((root) => {
    const stage = root.querySelector(".orb__stage"), cv = root.querySelector("canvas"), c = cv.getContext("2d"), me = root.querySelector(".orb__me"), cards = [...root.querySelectorAll(".orc")], N = cards.length;
    const texts = [...root.querySelectorAll(".ort")], tabs = [...root.querySelectorAll(".orb__tabs button")], bar = root.querySelector(".orb__tabs"), ST = Math.PI * 2 / N, P = 1400;
    root.classList.add("is-3d");
    let W = 0, H = 0, w = 0, dpr = 1, rx = 0, rz = 0, yb = 0, yf = 0, cy0 = 0, lift = 0;
    let pos = RM ? 0 : -2.4, vel = 0, target = 0, cur = -1, drag = null, moved = false, hold = 0, open = RM ? 1 : 0, seen = false, mx = 0, my = 0, tx = 0, ty = 0, over = false, clock = 0;
    const size = () => {
      W = stage.clientWidth; H = stage.clientHeight; dpr = Math.min(2, devicePixelRatio || 1); cv.width = W * dpr; cv.height = H * dpr;
      const ph = W < 700; w = ph ? Math.min(W * .7, 300) : clamp(W * .32, 320, 470); rx = ph ? W * .62 : Math.min(W * .4, 640); rz = ph ? 330 : 430; cy0 = H * .46; yf = H * (ph ? .27 : .262); yb = -H * (ph ? .25 : .2); lift = -H * (ph ? .13 : .155);
      cards.forEach((e) => { e.style.width = w + "px"; }); if (RM) draw(0, 0);
    };
    /* point on the orbit; r = how far cards have flown out of the portrait (0..1) */
    const at = (th, r) => { const s = Math.sin(th), z = Math.cos(th), Z = (z - 1) * rz - (1 - r) * 300, k = P / (P - Z), y = mix(yb, yf, (z + 1) / 2); return { s, z, Z, k, x: s * rx * r, y: y * r }; };
    const near = (i) => { const d = ((i - target) % N + N) % N; return target + (d > N / 2 ? d - N : d); };
    const show = (i) => { if (i === cur) return; cur = i; texts.forEach((t, k) => { t.classList.toggle("is-on", k === i); t.classList.toggle("is-past", k < i); }); cards.forEach((t, k) => t.classList.toggle("is-on", k === i));
      tabs.forEach((t, k) => { t.classList.toggle("is-on", k === i); t.setAttribute("aria-pressed", k === i); });
      const t = tabs[i]; if (bar.scrollWidth > bar.clientWidth + 4) bar.scrollTo({ left: t.offsetLeft - (bar.clientWidth - t.offsetWidth) / 2, behavior: RM ? "auto" : "smooth" }); };
    const go = (t) => { target = t; hold = 0; if (RM) { pos = t; draw(0, 0); } };
    tabs.forEach((b, i) => b.addEventListener("click", () => { go(near(i)); clock = 9; }));
    cards.forEach((b, i) => b.addEventListener("click", () => { if (!moved) { go(near(i)); clock = 9; } }));

    stage.addEventListener("pointerdown", (e) => { if (e.button) return; drag = { x: e.clientX, x0: e.clientX, p: pos, t: e.timeStamp, v: 0 }; moved = false; });
    addEventListener("pointermove", (e) => {
      mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5;
      if (!drag) return; if (!moved && Math.abs(e.clientX - drag.x0) > 8) { moved = true; drag.x0 = e.clientX; drag.p = pos; stage.classList.add("is-drag"); }
      if (moved) { const dt = Math.max(1, e.timeStamp - drag.t); drag.v = mix(drag.v, -(e.clientX - drag.x) / dt, .5); target = drag.p - (e.clientX - drag.x0) / (rx * .85); if (RM) { pos = target; draw(0, 0); } }
      drag.x = e.clientX; drag.t = e.timeStamp;
    }, { passive: true });
    const end = () => { if (!drag) return; const v = drag.v; drag = null; stage.classList.remove("is-drag"); if (moved) { go(Math.round(target + clamp(v * .7, -1.4, 1.4))); clock = 6; setTimeout(() => { moved = false; }, 0); } };
    addEventListener("pointerup", end); addEventListener("pointercancel", end);
    stage.addEventListener("pointerenter", (e) => { over = e.pointerType === "mouse"; }); stage.addEventListener("pointerleave", () => { over = false; });

    const dust = Array.from({ length: 70 }, (_, i) => ({ a: i * 2.399, r: .5 + ((i * 37) % 100) / 100 * .75, v: .03 + (i % 7) * .008, h: ((i * 53) % 100) / 100 - .5 }));
    function draw(t, dt) {
      if (!RM) {
        if (seen) open = Math.min(1, open + dt / 1.7);
        if (seen && !drag && !over) { clock -= dt; hold += dt; } if (hold > 4.6 && clock <= 0 && open >= 1) { target = Math.round(target) + 1; hold = 0; }
        const f = drag && moved ? 22 : 5.2, a = 60; if (drag && moved) { pos = mix(pos, target, 1 - Math.exp(-dt * f)); vel = 0; } else if (seen) { vel += ((target - pos) * a - vel * 2 * Math.sqrt(a) * .92) * dt * .55; pos += vel * dt; }
        tx = mix(tx, mx, 1 - Math.exp(-dt * 4)); ty = mix(ty, my, 1 - Math.exp(-dt * 4));
      }
      const r = 1 - Math.pow(1 - open, 4), i0 = ((Math.round(pos) % N) + N) % N; if (seen || RM) show(i0);
      tabs.forEach((b, k) => b.style.setProperty("--p", k === cur && !RM ? clamp(hold / 4.6, 0, 1).toFixed(3) : 0));
      const X = W / 2 - tx * 26, Y = cy0 - ty * 16, pts = [];
      cards.forEach((el, i) => {
        const th = (i - pos) * ST + (1 - r) * -1.2, q = at(th, r), f = clamp((q.z - .5) * 2, 0, 1), front = q.z > 0;
        el.style.transform = `translate3d(${X.toFixed(1)}px,${Y.toFixed(1)}px,0) translate(-50%,-50%) perspective(${P}px) translate3d(${q.x.toFixed(1)}px,${q.y.toFixed(1)}px,${q.Z.toFixed(1)}px) rotateY(${(-q.s * 26 + tx * 10).toFixed(2)}deg) rotateX(${(-ty * 8 - (1 - f) * 3).toFixed(2)}deg)`;
        el.style.zIndex = Math.round(50 + q.z * 40 + (front ? 1 : -1)); el.style.setProperty("--d", (mix(.72, 0, clamp((q.z + .75) / 1.75, 0, 1))).toFixed(3)); el.style.setProperty("--f", f.toFixed(3)); el.style.opacity = clamp(r * 1.6 - .1, 0, 1);
        pts.push({ x: X + q.x * q.k, y: Y + q.y * q.k, z: q.z, k: q.k, i });
      });
      me.style.transform = `translate3d(${(X + tx * 10).toFixed(1)}px,${(Y + lift * r).toFixed(1)}px,0) translate(-50%,-50%) scale(${mix(1.25, 1, r).toFixed(3)})`;

      c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, W, H); c.lineWidth = 1;
      for (const m of [1, 1.22, .72]) { /* orbit lines, fading at the back */
        let pv = null; for (let k = 0; k <= 90; k++) { const q = at(k / 90 * Math.PI * 2, r), p = [X + q.x * q.k * m, Y + q.y * q.k * m]; if (pv && !(m !== 1 && k % 2)) { c.strokeStyle = `rgba(255,255,255,${(m === 1 ? mix(.08, .34, (q.z + 1) / 2) : mix(.03, .14, (q.z + 1) / 2)) * r})`; c.beginPath(); c.moveTo(...pv); c.lineTo(...p); c.stroke(); } pv = p; }
      }
      for (const d of dust) { const q = at(d.a + t * d.v, r), sx = X + q.x * q.k * d.r * 1.25, sy = Y + (q.y + d.h * 150) * q.k; c.fillStyle = `rgba(255,255,255,${mix(.08, .5, (q.z + 1) / 2) * r})`; c.fillRect(sx, sy, 1.6 * q.k, 1.6 * q.k); }
      for (const p of pts) { /* threads from the lead to every discipline */
        const on = p.i === cur, qx = (X + p.x) / 2 + (p.x - X) * .12, L = Y + lift * r + 20, qy = Math.min(L, p.y) - 70, al = (on ? .6 : .26) * r;
        c.strokeStyle = `rgba(255,255,255,${al})`; c.beginPath(); c.moveTo(X, L); c.quadraticCurveTo(qx, qy, p.x, p.y); c.stroke();
        for (let n = 0; n < (on ? 3 : 1); n++) { const u = RM ? .6 : (t * (on ? .55 : .22) + p.i * .37 + n / 3) % 1, v = 1 - u; c.fillStyle = `rgba(255,255,255,${(on ? .95 : .45) * Math.sin(u * Math.PI) * r})`; c.beginPath(); c.arc(v * v * X + 2 * v * u * qx + u * u * p.x, v * v * L + 2 * v * u * qy + u * u * p.y, on ? 2.4 : 1.5, 0, 7); c.fill(); }
      }
    }
    size(); new ResizeObserver(size).observe(stage);
    if (RM) return;
    let vis = false, raf = 0, last = 0; const tick = (n) => { raf = 0; if (!vis || document.hidden) return; const dt = clamp((n - last) / 1000, 0, .04); last = n; draw(n / 1000, dt); raf = requestAnimationFrame(tick); }, wake = () => { if (vis && !raf && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(tick); } };
    new IntersectionObserver((e) => { vis = e[0].isIntersecting; root.classList.toggle("is-live", vis); wake(); }).observe(stage);
    new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { seen = true; o.disconnect(); } }, { threshold: .35 }).observe(stage);
    document.addEventListener("visibilitychange", wake);
  });
})();
