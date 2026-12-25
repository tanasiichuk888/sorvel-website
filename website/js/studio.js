/* About page: turning wall, scroll-lit story, "leave it out" scene, calendar */
(() => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  /* ---------- a billboard of three-sided slats ---------- */
  const tri = document.querySelector("[data-tri]");
  if (tri && !RM) {
    const shots = [...document.querySelectorAll(".tri__l li")].map((l) => l.dataset), cap = document.querySelector(".tri__c"), N = innerWidth < 700 ? 7 : 13, slats = [];
    let cur = 0, face = 0, busy = false, timer = 0, seen = false, hold = false;
    const wall = document.createElement("span"); wall.className = "tri__w";
    for (let i = 0; i < N; i++) { const s = document.createElement("span"); s.className = "tri__s"; for (let k = 0; k < 3; k++) { const f = document.createElement("i"); f.style.setProperty("--k", k); s.append(f); } wall.append(s); slats.push(s); }
    const paint = (k, src) => slats.forEach((s) => { s.children[k].style.backgroundImage = `url("${src}")`; });
    const size = () => { const W = tri.clientWidth, w = W / N; tri.style.setProperty("--w", w + "px"); tri.style.setProperty("--z", w / 2 / Math.tan(Math.PI / 3) + "px"); tri.style.setProperty("--W", W + "px"); slats.forEach((s, i) => { s.style.left = i * w + "px"; s.style.setProperty("--x", -i * w + "px"); }); };
    const load = (src) => new Promise((r) => { const m = new Image(); m.onload = () => (m.decode ? m.decode().then(r, r) : r()); m.onerror = r; m.src = src; });
    const queue = () => { clearTimeout(timer); if (seen && !hold) timer = setTimeout(() => turn(), 4200); };
    async function turn(from) {
      if (busy) return; busy = true; clearTimeout(timer); const n = (cur + 1) % shots.length, k = (((face + 1) % 3) + 3) % 3; await load(shots[n].src); paint(k, shots[n].src); face++;
      slats.forEach((s, i) => { s.style.transitionDelay = (from == null ? i * 55 : Math.abs(i - from) * 60) + "ms"; s.style.setProperty("--a", -120 * face + "deg"); });
      cap.classList.add("is-out"); setTimeout(() => { cap.querySelector("b").textContent = shots[n].n; cap.querySelector("p span").textContent = shots[n].l; cap.querySelector(".tri__n").textContent = `${n + 1} / ${shots.length}`; cap.classList.remove("is-out"); }, 500);
      cur = n; setTimeout(() => { busy = false; load(shots[(cur + 1) % shots.length].src); queue(); }, 1100 + N * 60);
    }
    load(shots[0].src).then(() => { paint(0, shots[0].src); size(); tri.append(wall); tri.classList.add("is-on"); new ResizeObserver(size).observe(tri); });
    tri.addEventListener("click", (e) => { const r = tri.getBoundingClientRect(); turn(e.clientX ? Math.floor((e.clientX - r.left) / r.width * N) : 0); });
    new IntersectionObserver((e) => { seen = e[0].isIntersecting; seen ? queue() : clearTimeout(timer); }, { threshold: .3 }).observe(tri);
    document.addEventListener("visibilitychange", () => { hold = document.hidden; hold ? clearTimeout(timer) : queue(); });
  }

  /* ---------- scroll-driven parts share one listener ---------- */
  const jobs = [];
  const lit = document.querySelector("[data-lit]");
  if (lit && !RM) { const w = [...lit.children]; lit.classList.add("is-js"); let last = -1; jobs.push(() => { const r = lit.getBoundingClientRect(), p = clamp((innerHeight * .82 - r.top) / (r.height + innerHeight * .32), 0, 1), n = Math.round(p * w.length); if (n === last) return; last = n; w.forEach((s, i) => s.classList.toggle("on", i < n)); }); }

  const lo = document.querySelector("[data-leave]");
  if (lo && !RM) {
    const jk = [...lo.querySelectorAll(".jk")], num = lo.querySelector(".lo__n b"), win = lo.querySelector(".lo__w"), N = jk.length; lo.classList.add("is-js");
    jobs.push(() => {
      const r = lo.getBoundingClientRect(); if (r.bottom < -100 || r.top > innerHeight + 100) return;
      const p = clamp(-r.top / (r.height - innerHeight), 0, 1), q = clamp((p - .08) / .72, 0, 1) * (N + 1); let left = N;
      jk.forEach((el, i) => { const t = clamp((q - i) / 1.7, 0, 1); if (t > .35) left--; const u = t * t; el.style.transform = `translate(${(+el.dataset.x * t).toFixed(1)}px, ${(-46 * t + 620 * u).toFixed(1)}px) rotate(${(+el.dataset.r * t * 1.4).toFixed(1)}deg)`; el.style.opacity = clamp((1 - t) * 2.4, 0, 1); el.style.visibility = t >= 1 ? "hidden" : ""; });
      num.textContent = left + 5; lo.classList.toggle("is-half", p > .42); lo.classList.toggle("is-clean", left === 0); win.style.transform = `scale(${(.94 + p * .06).toFixed(4)})`;
    });
  } else if (lo) lo.classList.add("is-still");
  if (jobs.length) { let raf = 0; const run = () => { raf = 0; jobs.forEach((j) => j()); }; const ask = () => { if (!raf) raf = requestAnimationFrame(run); }; addEventListener("scroll", ask, { passive: true }); addEventListener("resize", ask); run(); }

  /* ---------- calendar ---------- */
  const cal = document.querySelector("[data-cal]");
  if (cal) {
    const b = [...cal.querySelectorAll("button")], k = cal.querySelector(".cal__k"); let touched = false;
    const set = (v) => { cal.classList.toggle("is-calls", !v); b.forEach((x) => { const on = +x.dataset.v === v; x.classList.toggle("is-on", on); x.setAttribute("aria-pressed", on); }); k.innerHTML = v ? "<b>4 min</b> of your time in this example week" : "<b>11.5 h</b> of your time in this example week"; };
    b.forEach((x) => x.addEventListener("click", () => { touched = true; set(+x.dataset.v); }));
    if (!RM) { set(0); new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { o.disconnect(); setTimeout(() => { if (!touched) set(1); }, 1500); } }, { threshold: .55 }).observe(cal); }
  }
})();
