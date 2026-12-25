/* Home hero: a deck of real projects. The front card decides the first word of the headline. */
(() => {
  const root = document.querySelector("[data-hx]"); if (!root) return;
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, q = (s) => root.querySelector(s), qa = (s) => [...root.querySelectorAll(s)];
  const cards = qa(".hx-c"), words = qa(".hx-w b"), tabs = qa(".hx-b button"), deck = q(".hx-d"), view = q(".hx-v"), cap = q(".hx-f p"), N = cards.length, DUR = 3000;
  let cur = 0, auto = !RM, hold = false, left = DUR, last = 0, busy = false, seen = true;
  const load = (i) => { const im = cards[(i + N) % N].querySelector("img"); if (im.dataset.srcset) { im.srcset = im.dataset.srcset; im.src = im.dataset.srcset.split(" ")[0]; delete im.dataset.srcset; if (im.decode) im.decode().catch(() => {}); } };
  const place = () => cards.forEach((c, i) => { const k = (i - cur + N) % N; c.style.setProperty("--k", k); c.style.zIndex = N - k; c.setAttribute("aria-hidden", k !== 0); });
  function label() {
    const c = cards[cur], g = +c.dataset.g;
    words.forEach((w) => { const i = +w.dataset.g; const was = w.classList.contains("is-on"); if (i === g) { w.classList.remove("hx-old"); w.classList.add("is-on"); } else { w.classList.remove("is-on"); w.classList.toggle("hx-old", was); if (was) setTimeout(() => { w.classList.remove("hx-old"); }, 1150); } });
    tabs.forEach((t, i) => { const on = i === g; t.classList.remove("is-on"); if (on) { void t.offsetWidth; t.classList.add("is-on"); } t.setAttribute("aria-pressed", on); });
    q(".hx-n").textContent = c.dataset.n; q(".hx-k").textContent = c.dataset.d; cap.classList.remove("is-sw"); void cap.offsetWidth; cap.classList.add("is-sw");
  }
  function next(to) {
    if (busy) return; const from = cur, n = to === undefined ? (cur + 1) % N : to; if (n === from) return; busy = true; left = DUR;
    for (let k = 0; k < 6; k++) load(n + k);
    cards[from].classList.add("is-out"); cur = n; place(); cards[from].style.zIndex = N + 1; label();
    setTimeout(() => { const c = cards[from]; c.classList.add("is-jump"); c.classList.remove("is-out"); place(); void c.offsetWidth; c.classList.remove("is-jump"); busy = false; }, RM ? 0 : 1120);
  }
  const setHold = (v) => { hold = v; root.classList.toggle("is-hold", v); };
  tabs.forEach((t) => t.addEventListener("click", () => { const g = +t.dataset.g; let to = cur; do { to = (to + 1) % N; } while (+cards[to].dataset.g !== g); if (!busy) next(to); }));
  /* keyboard users: the timer waits while a tab has focus */
  q(".hx-b").addEventListener("focusin", (e) => e.target.matches(":focus-visible") && setHold(true)); q(".hx-b").addEventListener("focusout", () => setHold(false));
  /* drag or tap to bring the next one */
  let x0 = null, dx = 0; view.addEventListener("pointerdown", (e) => { x0 = e.clientX; dx = 0; deck.style.transition = "none"; if (e.pointerType === "mouse") view.setPointerCapture(e.pointerId); });
  view.addEventListener("pointermove", (e) => { if (x0 !== null) { dx = e.clientX - x0; deck.style.setProperty("--drag", dx * .35 + "px"); } });
  const up = (e) => { if (x0 === null) return; x0 = null; deck.style.transition = "transform .7s cubic-bezier(.2,.9,.2,1)"; deck.style.setProperty("--drag", "0px"); if (e.type !== "pointercancel" && (Math.abs(dx) > 36 || Math.abs(dx) < 5)) next(); };
  view.addEventListener("pointerup", up); view.addEventListener("pointercancel", up); view.addEventListener("dragstart", (e) => e.preventDefault());
  /* the deck leans towards the cursor */
  if (!RM && matchMedia("(hover: hover) and (min-width: 1001px)").matches) { let mx = 0, my = 0, tx = 0, ty = 0, raf = 0; const tick = () => { mx += (tx - mx) * .07; my += (ty - my) * .07; deck.style.setProperty("--mx", mx.toFixed(3)); deck.style.setProperty("--my", my.toFixed(3)); raf = Math.abs(tx - mx) + Math.abs(ty - my) > .003 ? requestAnimationFrame(tick) : 0; }; root.addEventListener("pointermove", (e) => { if (x0 === null) deck.style.transition = "none"; tx = e.clientX / innerWidth * 2 - 1; ty = e.clientY / innerHeight * 2 - 1; if (!raf) raf = requestAnimationFrame(tick); }, { passive: true }); }
  place(); const start = () => { for (let k = 1; k < 5; k++) load(k); root.classList.add("is-deal"); requestAnimationFrame(() => requestAnimationFrame(() => root.classList.add("is-in"))); setTimeout(() => { for (let k = 5; k < N; k++) load(k); root.classList.remove("is-deal"); last = performance.now(); if (auto) { root.style.setProperty("--dur", DUR + "ms"); root.classList.add("is-auto"); setInterval(() => { const n = performance.now(), d = n - last; last = n; if (!auto || hold || !seen || document.hidden || x0 !== null) return; left -= d; if (left <= 0) next(); }, 100); } }, 1500); };
  start(); new IntersectionObserver((e) => { seen = e[0].isIntersecting; if (!hold) root.classList.toggle("is-hold", !seen); }).observe(view);
})();
