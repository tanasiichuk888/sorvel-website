/* Reviews as answers: a question list on the left, one real quote on the right. Accordion on phones. */
(() => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, wide = matchMedia("(min-width: 901px)"), DUR = 7500;
  document.querySelectorAll("[data-proof]").forEach((el) => {
    const items = [...el.querySelectorAll(".prf__i")], btn = items.map((i) => i.querySelector(".prf__q"));
    let cur = 0, timer = 0, seen = false, auto = !RM;
    items.forEach((it) => it.querySelectorAll("blockquote > span").forEach((w, k) => w.style.setProperty("--w", k)));
    el.classList.add("is-js");
    const run = () => { clearTimeout(timer); el.classList.toggle("is-auto", auto && seen && wide.matches); if (auto && seen && wide.matches) timer = setTimeout(() => open((cur + 1) % items.length), DUR); };
    function open(i) { cur = i; items.forEach((it, k) => { const on = k === i; it.classList.toggle("is-on", on); btn[k].setAttribute("aria-expanded", on); it.querySelector(".prf__a").inert = !on; }); run(); }
    btn.forEach((b, i) => b.addEventListener("click", () => { auto = false; const shut = !wide.matches && items[i].classList.contains("is-on"); open(i); if (shut) { items[i].classList.remove("is-on"); b.setAttribute("aria-expanded", "false"); } }));
    el.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") { clearTimeout(timer); el.classList.add("is-hold"); } });
    el.addEventListener("pointerleave", () => { if (el.classList.contains("is-hold")) { el.classList.remove("is-hold"); if (auto) open(cur); } });
    wide.addEventListener("change", run);
    new IntersectionObserver((e) => { seen = e[0].isIntersecting; el.classList.toggle("is-seen", seen || el.classList.contains("is-seen")); run(); }, { threshold: .35 }).observe(el);
    open(0);
  });
})();
