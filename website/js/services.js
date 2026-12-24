/* "What we do": scroll position opens a service and plays its 3D scene. One particle field (WebGL) re-forms for every service. */
(function () {
  const root = document.querySelector(".svc3"); if (!root) return;
  const items = [...root.querySelectorAll(".svc3__item")], segs = [...root.querySelectorAll(".svc3__seg button")];
  const stage = root.querySelector(".svc3__stage"), art = root.querySelector(".svc3__art"), cv = root.querySelector(".svc3__fx"), pin = root.querySelector(".svc3__pin");
  const CALM = matchMedia("(prefers-reduced-motion: reduce)").matches, N = items.length;
  const pinMQ = matchMedia("(min-height: 560px) and (prefers-reduced-motion: no-preference)"), narrow = matchMedia("(max-width: 1000px)");

  /* ---------- easing ---------- */
  const cl = (x) => (x < 0 ? 0 : x > 1 ? 1 : x), mix = (a, b, k) => a + (b - a) * k;
  const out = (x) => 1 - Math.pow(1 - x, 4), io = (x) => (x < .5 ? 8 * x * x * x * x : 1 - Math.pow(-2 * x + 2, 4) / 2);
  const back = (x) => 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2);
  const seg = (t, a, d, e) => (e || out)(cl((t - a) / d));
  const css = (el, x, y, z, rx, ry, rz, s, o) => {
    el.style.transform = `translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,${z.toFixed(2)}px) rotateX(${(rx || 0).toFixed(2)}deg) rotateY(${(ry || 0).toFixed(2)}deg) rotateZ(${(rz || 0).toFixed(2)}deg) scale(${(s === undefined ? 1 : s).toFixed(4)})`;
    if (o !== undefined) el.style.opacity = o.toFixed(3);
  };
  // every layer is placed by its centre: l(w,h) puts the element so that translate(0,0) is the middle of the stage
  const box = (el, w, h) => { el.style.marginLeft = -w / 2 + "px"; el.style.marginTop = -h / 2 + "px"; return el; };
  const S = "M139 35 H68 C44 35 31 49 31 67 C31 86 44 96 68 96 H99 C122 96 137 108 137 126 C137 145 121 157 97 157 H26";
  const mark = (c) => `<svg class="${c || ""}" viewBox="14 24 138 146"><path d="${S}"/></svg>`;
  const dash = (path, k) => { if (!path._l) { path._l = path.getTotalLength(); path.style.strokeDasharray = path._l; } path.style.strokeDashoffset = (path._l * (1 - k)).toFixed(1); };

  /* ---------- scenes: build() returns render(t, mouseX, mouseY) ---------- */
  const make = (html) => { const s = document.createElement("div"); s.className = "s3"; s.innerHTML = `<div class="s3c"><div class="s3w">${html}</div></div>`; art.append(s); return s; };
  const q = (s, c) => s.querySelector(c), qa = (s, c) => [...s.querySelectorAll(c)];
  const CUR = '<svg viewBox="0 0 22 24"><path d="M2 2l17 8.4-7.3 2.1-3.4 7z"/></svg>';

  const build = [
    // 0 websites: the page floats apart in layers, then snaps together next to its mobile version
    () => {
      const ic = ['<path d="M8 1.5 14 4v4c0 4-3 6-6 7-3-1-6-3-6-7V4z"/>', '<path d="M9 1 3 9h4l-1 6 7-9H8z"/>', '<path d="M2 5h12l-3-3M14 11H2l3 3"/>', '<path d="M2 10V8a6 6 0 0 1 12 0v2M2 9h2v4H2zM12 9h2v4h-2z"/>'];
      const cards = [["Secure & Reliable", "Built with safeguards to protect every transaction."], ["Instant Payments", "Send money and top up in seconds, no waiting."], ["ZW–SA Corridor", "Move money between countries with confidence."], ["24/7 Support", "A real team here to help whenever you need."]];
      const s = make(`<div class="l d-base"><i style="left:42px;top:14px;width:636px;height:30px"></i><i style="left:42px;top:122px;width:330px;height:196px"></i><i style="left:380px;top:84px;width:302px;height:269px"></i>${[0, 1, 2, 3].map((i) => `<i style="left:${42 + i * 163}px;top:378px;width:147px;height:88px"></i>`).join("")}</div>
        <div class="l d-nav"><span class="lg">Dolphin <em>Pay</em></span><span class="mn"><span>Home</span><span>About Us</span><span>Features</span><span>Fees</span><span>Security</span></span><span class="d-cta">Get Started</span></div>
        <div class="l d-copy"><small>Part of Dolphin Technologies Group</small><h4>Your Financial World. Connected.</h4><p>Fund your wallet, then top up airtime, pay for what you need, and send money in seconds.</p></div>
        <div class="l d-btns"><span>Get Started</span><span>See What You Can Do</span></div>
        <div class="l d-glass"><img src="img/svc/glass.webp" alt=""></div>
        ${cards.map((c, i) => `<div class="l d-card"><svg viewBox="0 0 16 16">${ic[i]}</svg><b>${c[0]}</b><small>${c[1]}</small></div>`).join("")}
        <div class="l d-tag">Layout</div><div class="l d-tag">Copy</div><div class="l d-tag">Visuals</div>
        <div class="l d-ph"><div><span class="lg">Dolphin <em>Pay</em></span><h5>Your Financial World. Connected.</h5><p>Fund your wallet, top up airtime and send money in seconds.</p><u>Get Started</u><img src="img/svc/glass.webp" alt=""></div></div>`);
      const w = q(s, ".s3w"), base = box(q(s, ".d-base"), 720, 479), nav = box(q(s, ".d-nav"), 636, 30), copy = box(q(s, ".d-copy"), 330, 196), btn = box(q(s, ".d-btns"), 280, 32), gl = box(q(s, ".d-glass"), 302, 269), ph = box(q(s, ".d-ph"), 138, 286);
      gl.style.width = "302px"; gl.style.height = "269px";
      const cd = qa(s, ".d-card").map((c) => box(c, 147, 88)), tg = qa(s, ".d-tag"), dl = qa(s, ".d-base i");
      // layer: x, y in the page, exploded height, resting height, delay
      const L = [[nav, 0, -211, 230, 14, .15], [copy, -153, -20, 165, 24, .28], [btn, -178, 69, 95, 40, .4], [gl, 171, -21, 320, 62, .5]];
      return (t, mx, my) => {
        const k = seg(t, 1.75, 1.5, io), idle = Math.sin(t * .7);
        const sc = mix(.7, .8, k) * mix(.86, 1, seg(t, 0, 1.2));
        css(w, mix(6, -22, k), mix(74, -6, k), 0, mix(56, 7, k) - my * 8 + idle * k, mix(0, 17, k) + mx * 13 + idle * 1.6 * k, mix(-36 + t * 3, 0, k), sc);
        css(base, 0, 0, 0, 0, 0, 0, 1, seg(t, 0, .7));
        dl.forEach((d, i) => { d.style.opacity = (seg(t, .1 + i * .06, .5) * (1 - k)).toFixed(3); });
        copy.style.setProperty("--card", (1 - k).toFixed(3)); nav.style.setProperty("--card", (1 - k).toFixed(3));
        L.forEach(([el, x, y, hi, lo, d]) => { const a = seg(t, d, 1.05); css(el, x, y, mix(mix(560, hi, a), lo, k) + Math.sin(t * 1.4 + x) * 5, 0, 0, 0, 1, seg(t, d, .45)); });
        cd.forEach((c, i) => { const a = seg(t, .5 + i * .08, 1), kk = seg(t, 1.9 + i * .08, 1.2, io); css(c, -244.5 + i * 163, 182.5, mix(mix(520, 90 + i * 34, a), 20 + (i % 2) * 8, kk), 0, 0, 0, 1, seg(t, .5 + i * .08, .4)); });
        [[372, -211, 230], [-372, 10, 165], [372, -60, 320]].forEach((p, i) => { const o = seg(t, .8 + i * .14, .5) * (1 - seg(t, 1.7, .4)); css(tg[i], p[0], p[1], p[2], 0, 0, 36 - t * 3, 1 / .7, o); });
        const p = seg(t, 2.75, 1.1, back); css(ph, 316, mix(420, 92, p) + idle * 6, 150, 0, 0, 0, 1.12, seg(t, 2.75, .35));
      };
    },
    // 1 product design: the dashboard stands up, its cards rise, the app slides in
    () => {
      const kp = [["blue", "Total requests", 1.24, 2, "M", "", "M0 18C10 14 16 20 26 12S44 14 54 8 76 14 86 6 100 8 107 2"], ["", "Tokens processed", 41.8, 1, "M", "", "M0 20C14 18 20 10 34 14S56 6 70 10 92 4 107 3"], ["gd", "Success rate", 99.94, 2, "%", "", "M0 12C12 14 20 9 34 12S60 8 74 12 96 8 107 9"], ["or", "Total cost", 1842, 0, "", "$", "M0 8C16 6 22 16 36 12S62 18 76 10 94 14 107 5"]];
      const line = "M0 118C24 112 38 96 62 100S104 86 126 66 168 78 190 56 226 28 250 40 300 60 340 20";
      const s = make(`<div class="l h-base"><div class="h-side"><b>helix</b><span class="on">Overview</span><span>Request log</span><span>Spend</span><span>Incidents</span><span>Models</span><span>Routing rules</span><span>Evaluations</span><span>API keys</span></div><div class="h-head"><small>GATEWAY / OVERVIEW</small><b>A clear view of every request.</b></div><span class="h-exp">Export report</span></div>
        ${kp.map((k) => `<div class="l h-kpi ${k[0]}"><small>${k[1]}</small><b></b><svg width="107" height="22" viewBox="0 0 107 22"><path d="${k[6]}"/></svg></div>`).join("")}
        <div class="l h-chart"><small>Token throughput</small><b>41.8M</b><svg width="340" height="130" viewBox="0 0 340 130" style="margin-top:12px"><defs><linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#2257E6" stop-opacity=".26"/><stop offset="1" stop-color="#2257E6" stop-opacity="0"/></linearGradient></defs><g stroke="#E9EDF5"><path d="M0 10H340M0 50H340M0 90H340M0 130H340"/></g><path class="ar" d="${line}V130H0Z" fill="url(#hg)"/><path class="ln" d="${line}" fill="none" stroke="#2257E6" stroke-width="2.8" stroke-linecap="round"/></svg></div>
        <div class="l h-don"><small>Model distribution</small><svg width="144" height="160" viewBox="0 0 144 160" fill="none" stroke-width="17">${[["#2257E6", 0, .4], ["#E8743B", .4, .27], ["#2FAF7A", .67, .19], ["#C79A24", .86, .14]].map((d) => `<circle cx="72" cy="86" r="52" stroke="${d[0]}" data-a="${d[1]}" data-l="${d[2]}" transform="rotate(${d[1] * 360 - 90} 72 86)"/>`).join("")}<text x="72" y="92" text-anchor="middle" fill="#0E1A33" font-size="18" font-weight="700">1.24M</text></svg></div>
        <div class="l h-tip">42.1M tokens</div>
        <div class="l h-ph"><img src="img/svc/phone-2.webp" alt=""></div><div class="l h-ph"><img src="img/svc/phone-1.webp" alt=""></div>`);
      const w = q(s, ".s3w"), base = box(q(s, ".h-base"), 720, 470), ks = qa(s, ".h-kpi").map((c) => box(c, 131, 86)), nums = ks.map((c) => q(c, "b")), sp = ks.map((c) => q(c, "path")), ch = box(q(s, ".h-chart"), 372, 226), ln = q(ch, ".ln"), ar = q(ch, ".ar"), don = box(q(s, ".h-don"), 172, 226), rings = qa(don, "circle"), tip = box(q(s, ".h-tip"), 86, 25), ph = qa(s, ".h-ph").map((p) => box(p, 180, 382));
      return (t, mx, my) => {
        const k = seg(t, .9, 1.9, io), idle = Math.sin(t * .7);
        css(w, mix(0, -56, k), mix(60, -14, k), 0, mix(64, 9, k) - my * 8 + idle, mix(0, -19, k) + mx * 13 + idle * 1.4, mix(34 - t * 4, 0, k), mix(.72, .8, k) * mix(.84, 1, seg(t, 0, 1)));
        css(base, 0, 0, 0, 0, 0, 0, 1, seg(t, 0, .6));
        ks.forEach((c, i) => {
          const d = .35 + i * .13, a = seg(t, d, .9, back), n = seg(t, d + .2, 1.6);
          css(c, -153 + i * 143, -106, mix(0, mix(130, 34 + (i % 2) * 14, k), a) + Math.sin(t * 1.5 + i) * 4 * a, 0, 0, 0, mix(.7, 1, a), seg(t, d, .3));
          const v = kp[i][2] * n; nums[i].textContent = kp[i][5] + (kp[i][3] ? v.toFixed(kp[i][3]) : Math.round(v).toLocaleString("en-US")) + kp[i][4];
          dash(sp[i], seg(t, d + .3, 1.2));
        });
        const a = seg(t, .75, 1, out), b = seg(t, .95, 1, out);
        css(ch, -33, 62, mix(0, mix(80, 24, k), a), 0, 0, 0, 1, seg(t, .75, .4)); css(don, 251, 62, mix(0, mix(110, 40, k), b), 0, 0, 0, 1, seg(t, .95, .4));
        const g = seg(t, 1.5, 1.7, io); dash(ln, g); ar.style.opacity = seg(t, 2.6, .8).toFixed(3);
        rings.forEach((r) => { const C = 326.7, l = +r.dataset.l * seg(t, 1.6 + +r.dataset.a * .9, .8); r.style.strokeDasharray = `${Math.max(0, C * l - 3)} ${C}`; });
        css(tip, 48, 24, 62, 0, 0, 0, mix(.6, 1, seg(t, 3, .5, back)), seg(t, 3, .25));
        const p1 = seg(t, 2, 1.25, out), p2 = seg(t, 2.25, 1.25, out);
        css(ph[0], mix(360, 306, p1), mix(470, 84, p1) + idle * 5, 96, 0, mix(50, 10, p1), mix(20, 4, p1), .84, seg(t, 2, .3)); css(ph[1], mix(470, 404, p2), mix(520, 112, p2) - idle * 6, 190, 0, mix(60, 14, p2), mix(28, 8, p2), .9, seg(t, 2.25, .3));
      };
    },
    // 2 brand: particles build the symbol, then it becomes a poster, cards and an icon
    () => {
      const s = make(`<div class="l b-mark"><svg viewBox="14 24 138 146"><g><circle cx="84" cy="66" r="42.5"/><circle cx="84" cy="126.500" r="42.5"/><path d="M-20 35H190M-20 96H190M-20 157H190M31 -10V200M137 -10V200M-10 10 180 182M180 10-10 182"/></g><path class="m" d="${S}"/></svg></div>
        <div class="l b-poster">${mark()}<span style="left:14px;top:13px">Sorvel</span><span style="right:14px;top:13px">2027</span><span style="right:14px;bottom:13px">Design that sells</span></div>
        <div class="l b-type"><b>Aa</b><small>Hanken Grotesk<br>Inter</small></div>
        <div class="l b-card wh">${mark()}</div>
        <div class="l b-card"><img src="img/brand/logo.svg" alt=""><span>Mykola Tanasiichuk<br>sorvel.agency</span></div>
        <div class="l b-icon">${mark()}</div>`);
      const w = q(s, ".s3w"), mk = box(q(s, ".b-mark"), 300, 318), g = qa(mk, "g > *"), m = q(mk, ".m"), po = box(q(s, ".b-poster"), 232, 310), ty = box(q(s, ".b-type"), 172, 108), cs = qa(s, ".b-card").map((c) => box(c, 252, 150)), ic = box(q(s, ".b-icon"), 118, 118);
      const fly = [[po, 70, -52, -60, 5, 0], [ty, 214, -196, 40, 9, .22], [cs[0], -168, -130, 30, -8, .12], [cs[1], -128, 160, 130, -4, .3], [ic, 208, 138, 190, 9, .42]];
      return (t, mx, my) => {
        const k = seg(t, 2.5, 1.2, io), idle = Math.sin(t * .7);
        css(w, 0, 0, 0, mix(0, 12, k) - my * 9 + idle, mix(0, -16, k) + mx * 15 + idle * 2, 0, mix(1, .98, k));
        css(mk, 0, 0, 0, 0, mix(0, 60, k), 0, mix(1, .55, k), 1 - seg(t, 2.45, .5));
        g.forEach((e, i) => dash(e, seg(t, .7 + i * .12, 1.1, io)));
        m.style.opacity = seg(t, 1.75, .5).toFixed(3);
        fly.forEach(([el, x, y, z, r, d], i) => { const a = seg(t, 2.5 + d, 1.25), b = seg(t, 2.5 + d, 1.4, back); css(el, x * b, y * b + Math.sin(t * 1.1 + i * 1.7) * 6, mix(-420, z, a), mix(70, 0, a), mix(-110, 0, a), mix(-30, r, a), mix(.4, 1, a), seg(t, 2.5 + d, .3)); });
      };
    },
    // 3 landing pages: visitors and a heatmap, then the page splits into an A/B test and one version wins
    () => {
      const page = (c, x) => `<div class="l c-page ${c}"><div class="bar"><i></i><i></i><i></i></div><img src="img/home/glitz.webp" alt="">${x || ""}</div>`;
      const s = make(`${page("a")}${page("b", '<canvas width="220" height="146"></canvas>')}${`<div class="l c-cur">${CUR}</div>`.repeat(6)}
        <div class="l c-graph"><small>Example A/B test: sign-up rate</small><div class="r"><span></span><span></span></div><svg width="464" height="92" viewBox="0 0 464 92" style="margin-top:12px"><path d="M0 91H464" style="stroke:rgba(255,255,255,.14);stroke-width:1"/><path class="pa" d="M0 80C50 76 90 78 140 74S230 72 280 69 390 68 464 64"/><path class="pb" d="M0 80C40 78 70 76 110 66S180 60 230 44 320 38 370 20 430 14 464 6"/></svg></div>
        <div class="l c-lab">Version A</div><div class="l c-lab win">Version B wins</div>`);
      const w = q(s, ".s3w"), A = box(q(s, ".a"), 440, 312), B = box(q(s, ".b"), 440, 312), hc = q(s, "canvas"), hx = hc.getContext("2d"), cur = qa(s, ".c-cur").map((c) => box(c, 22, 24)), gr = box(q(s, ".c-graph"), 500, 152), r = qa(gr, ".r span"), pa = q(gr, ".pa"), pb = q(gr, ".pb"), lab = qa(s, ".c-lab").map((l, i) => box(l, i ? 130 : 90, 33));
      // heat spots on the page (0..1), strength, delay
      const H = [[.155, .755, 1, .5], [.3, .32, .8, .3], [.2, .5, .6, .5], [.78, .5, .75, .7], [.92, .05, .5, .9], [.36, .755, .5, .8], [.62, .8, .4, 1]];
      const lut = document.createElement("canvas"); lut.width = 256; lut.height = 1; const lx = lut.getContext("2d"), lg = lx.createLinearGradient(0, 0, 256, 0);
      [[0, "#fff"], [.1, "#fff"], [.26, "#C9D4FF"], [.42, "#8DE3C9"], [.62, "#FFE27A"], [.82, "#FF9A4D"], [1, "#FF4B3E"]].forEach((c) => lg.addColorStop(c[0], c[1])); lx.fillStyle = lg; lx.fillRect(0, 0, 256, 1);
      const pal = lx.getImageData(0, 0, 256, 1).data; let last = -1;
      const heat = (t) => {
        const step = Math.min(24, Math.floor(t * 12)); if (step === last) return; last = step;
        hx.clearRect(0, 0, 220, 146);
        H.forEach(([x, y, a, d]) => { const k = cl((step / 12 - d) / .9); if (!k) return; const R = 20 + 26 * a, g = hx.createRadialGradient(x * 220, y * 146, 0, x * 220, y * 146, R); g.addColorStop(0, `rgba(0,0,0,${a * k})`); g.addColorStop(1, "rgba(0,0,0,0)"); hx.fillStyle = g; hx.fillRect(0, 0, 220, 146); });
        const im = hx.getImageData(0, 0, 220, 146), d = im.data; for (let i = 0; i < d.length; i += 4) { const v = d[i + 3] * 4; d[i] = pal[v]; d[i + 1] = pal[v + 1]; d[i + 2] = pal[v + 2]; d[i + 3] = v ? 255 : 0; } hx.putImageData(im, 0, 0);
      };
      const from = [[-300, -60], [280, -190], [-90, 240], [310, 90], [40, -250], [-260, 190]], to = [[-138, 84], [-72, -40], [-160, 98], [118, 20], [-118, 100], [-60, 92]];
      return (t, mx, my) => {
        const k = seg(t, 2.3, 1.3, io), win = seg(t, 4.1, .9), idle = Math.sin(t * .7);
        css(w, 0, mix(0, -48, k), 0, mix(24, 8, seg(t, 0, 1.8)) - my * 8 + idle, mix(-26, 0, seg(t, 0, 2)) + mx * 14 + idle * 1.6, 0, mix(.8, 1, seg(t, 0, 1.2)));
        css(A, mix(0, -118, k), mix(0, -52, k), mix(-2, -170, k) - win * 60, 0, mix(0, 24, k), 0, mix(1, .86, k), seg(t, 0, .4) * (1 - win * .45));
        css(B, mix(0, 96, k), mix(0, -28, k), mix(0, 40, k) + win * 50, 0, mix(0, -13, k), 0, mix(1, .86, k), seg(t, 0, .4));
        heat(t); hc.style.opacity = (.85 * (1 - seg(t, 2.2, .6))).toFixed(3);
        cur.forEach((c, i) => { const a = seg(t, .2 + i * .12, 1.7, io), o = seg(t, .2 + i * .12, .3) * (1 - seg(t, 2.15, .4)), tap = Math.max(0, Math.sin(cl((t - 1.75 - i * .05) / .3) * Math.PI)); css(c, mix(from[i][0], to[i][0], a) + Math.sin(a * 5 + i) * 24 * (1 - a), mix(from[i][1], to[i][1], a) + Math.cos(a * 4 + i) * 20 * (1 - a), 46, 0, 0, 0, 1.15 - tap * .28, o); });
        const gk = seg(t, 2.8, 1); css(gr, 0, mix(330, 226, gk), 120, 0, 0, 0, 1, seg(t, 2.8, .4));
        const l = seg(t, 3.1, 1.7, io); dash(pa, l); dash(pb, l); r[0].textContent = "A " + mix(1, 2.1, l).toFixed(1) + "%"; r[1].textContent = "B " + mix(1, 4.8, l).toFixed(1) + "%";
        css(lab[0], -240, -212, 20, 0, 0, 0, 1, seg(t, 3, .4) * (1 - win * .4)); css(lab[1], 222, -192, 150, 0, 0, 0, mix(.5, 1, seg(t, 4.2, .6, back)), seg(t, 4.2, .2));
      };
    },
    // 4 migrations: old pages fly over, flip in the air and land as the new site
    () => {
      const im = ["vyra", "helix", "mutmachbuch", "visit-pemba", "dolphin-pay", "skyli", "glitz", "myinstantai", "franchise-octopus", "vibz", "dlx-site", "dlx-dashboard"];
      const s = make(im.map((n) => `<div class="l m-tile"><div class="m-new"><img src="img/home/${n}.webp" alt=""></div><div class="m-old"><b></b><i></i><i></i><i></i><i></i><u></u></div></div>`).join("") + `<div class="l m-map"><small>Every old URL redirected</small>${[["/about-us", "/about"], ["/our-services", "/services"], ["/2019/06/news", "/blog/news"], ].map((u) => `<div><em>${u[0]}</em>→ ${u[1]}<i>301</i></div>`).join("")}</div>
        <div class="l m-map"><small>Organic traffic, example</small><svg width="230" height="92" viewBox="0 0 230 92"><line x1="112" y1="4" x2="112" y2="76"/><text x="112" y="90" text-anchor="middle">Launch day</text><path d="M0 56C18 50 28 58 46 50S74 46 92 48 116 42 132 40 158 34 174 28 206 22 230 10"/></svg></div>`);
      const w = q(s, ".s3w"), ti = qa(s, ".m-tile").map((e) => box(e, 142, 95)), mp = qa(s, ".m-map").map((e) => box(e, 262, 142)), rows = qa(mp[0], "div"), tl = q(mp[1], "path"), order = [5, 0, 9, 2, 7, 4, 11, 1, 6, 3, 10, 8];
      return (t, mx, my) => {
        const k = seg(t, .6, 2.6, io), idle = Math.sin(t * .7);
        css(w, 0, mix(20, 0, k), mix(-60, 0, k), mix(22, 9, k) - my * 8 + idle, mix(-30, 13, k) + mx * 14 + idle * 1.6, 0, mix(.86, .98, seg(t, 0, 1.2)));
        ti.forEach((e, i) => {
          const o = order[i], a = seg(t, .55 + o * .13, 1.35, io), arc = Math.sin(a * Math.PI), gx = -231 + (i % 4) * 154, gy = -200 + Math.floor(i / 4) * 107;
          const px = -190 + (o % 3) * 8, py = 170 - o * 13;
          css(e, mix(px, gx, a) + arc * 60, mix(py, gy, a) - arc * 90, mix(o * 3, Math.sin(t * 1.2 + i) * 7, a) + arc * 300, mix(64, 0, a), mix(180, 0, a), mix(-24 + o * 4, 0, a) + arc * 14, mix(1.06, 1, a), seg(t, .02 * o, .4));
        });
        [[-140, 2.7], [146, 2.95]].forEach((p, i) => { const a = seg(t, p[1], 1); css(mp[i], p[0], mix(330, 206, a), 70, 0, 0, 0, 1, seg(t, p[1], .4)); });
        rows.forEach((r, i) => { const a = seg(t, 3.15 + i * .2, .5); r.style.opacity = a.toFixed(3); r.style.transform = `translateX(${((1 - a) * -14).toFixed(1)}px)`; });
        dash(tl, seg(t, 3.3, 1.6, io));
      };
    },
  ];

  /* ---------- particle field: one set of points, five shapes ---------- */
  const P = 1300, small = Math.min(innerWidth, innerHeight) < 700, M = small ? 1300 : 2800;
  let gl = null, prog, buf, uni, pos, seed, logoPts = [];
  const initGL = () => {
    try { gl = cv.getContext("webgl", { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: "low-power" }); } catch (e) {}
    if (!gl) return;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
    prog = gl.createProgram();
    gl.attachShader(prog, sh(gl.VERTEX_SHADER, "attribute vec4 a;uniform vec3 u;varying float v;void main(){float s=1300./(1300.-a.z);gl_Position=vec4(a.x*s*u.x,-a.y*s*u.y,0.,1.);gl_PointSize=max(1.,u.z*s*(1.+a.w*.8));v=a.w;}"));
    gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, "precision mediump float;varying float v;void main(){float d=length(gl_PointCoord-.5);float a=smoothstep(.5,.2,d)*v;gl_FragColor=vec4(a);}"));
    gl.linkProgram(prog); if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { gl = null; return; }
    gl.useProgram(prog); buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    const loc = gl.getAttribLocation(prog, "a"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 4, gl.FLOAT, false, 0, 0);
    uni = gl.getUniformLocation(prog, "u"); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    pos = new Float32Array(M * 4); seed = new Float32Array(M * 3);
    for (let i = 0; i < M; i++) { seed[i * 3] = Math.random(); seed[i * 3 + 1] = Math.random(); seed[i * 3 + 2] = Math.random(); pos[i * 4] = (Math.random() - .5) * 900; pos[i * 4 + 1] = (Math.random() - .5) * 700; pos[i * 4 + 2] = (Math.random() - .5) * 500; }
    // sample the symbol
    const c = document.createElement("canvas"); c.width = 138; c.height = 146; const x = c.getContext("2d", { willReadFrequently: true }); x.translate(-14, -24); x.lineWidth = 22; x.lineJoin = "round"; x.stroke(new Path2D(S));
    const d = x.getImageData(0, 0, 138, 146).data; for (let j = 0; j < 146; j++) for (let i = 0; i < 138; i++) if (d[(j * 138 + i) * 4 + 3] > 120) logoPts.push([(i - 69) * 2.174, (j - 73) * 2.174]);
  };
  const cols = small ? 44 : 70, T4 = [0, 0, 0, 0];
  const target = (n, i, t, a, b, c) => {
    const o = T4;
    if (n === 0 || n === 1) { // a slow wave of dots under the screens
      const r = Math.floor(i / cols), g = i % cols, X = (g / (cols - 1) - .5) * 1150, Z = (r / (M / cols) - .5) * 900, h = Math.sin(X * .008 + t * .9) * Math.cos(Z * .009 + t * .6) * (n ? 34 : 15);
      o[0] = X; o[1] = 232 + h + Z * .1; o[2] = Z - 160; o[3] = (.1 + .34 * cl((h + 30) / 60)) * (1 - Math.abs(X) / 700);
    } else if (n === 2) {
      if (t < 2.55) { const p = logoPts[(i * 7919) % logoPts.length], k = Math.min(1, t / 1.5), sw = (1 - k) * 2.6; const X = p[0] * Math.cos(sw) - p[1] * Math.sin(sw), Y = p[0] * Math.sin(sw) + p[1] * Math.cos(sw), e = 1 + (1 - k) * 1.3; o[0] = X * e; o[1] = Y * e; o[2] = (c - .5) * (18 + 420 * (1 - k)); o[3] = .4 + b * .55; }
      else { const A = a * 6.283 + t * (.1 + b * .08), R = 300 + (b - .5) * 90; o[0] = Math.cos(A) * R * 1.12; o[1] = Math.sin(A) * R * .3 + 20 + (c - .5) * 26; o[2] = Math.sin(A) * R; o[3] = .12 + c * .4; }
    } else if (n === 3) { // visitors: wide at the top, one stream at the page, more of them leave through B
      const u = (a + t * (.07 + b * .06)) % 1, B = c > .28;
      if (u < .5) { const k = u * 2, e = k * k * (3 - 2 * k); o[0] = mix((b - .5) * 1050, (b - .5) * 150, e); o[1] = mix(-370, 0, k); o[2] = -220 + (c - .5) * 160; }
      else { const k = (u - .5) * 2, e = k * k * (3 - 2 * k); o[0] = mix((b - .5) * 150, (B ? 230 : -230) + (b - .5) * (B ? 190 : 90), e); o[1] = mix(0, 370, k); o[2] = -220 + (c - .5) * 160; }
      o[3] = (B || u < .5 ? .5 : .18) * Math.sin(u * 3.14159) * (.4 + b * .6);
    } else { // arcs from the old site to the new one
      const u = (a + t * (.1 + b * .08)) % 1, L = Math.floor(b * 9) / 9, y1 = -190 + L * 300;
      o[0] = mix(-400, 380, u); o[1] = mix(230, y1, u) - Math.sin(u * 3.14159) * (120 + L * 60) + (c - .5) * 7; o[2] = -180 + Math.sin(u * 3.14159) * 190; o[3] = Math.sin(u * 3.14159) * (.16 + c * .5);
    }
    return o;
  };
  let K = 1, W = 0, Hh = 0;
  const draw = (n, t, dt, mx, my) => {
    if (!gl) return;
    const cy = Math.cos(mx * .22), sy = Math.sin(mx * .22), cx = Math.cos(-my * .14), sx = Math.sin(-my * .14);
    if (!draw.v) draw.v = new Float32Array(M * 4); const v = draw.v;
    for (let i = 0, j = 0, s = 0; i < M; i++, j += 4, s += 3) {
      const o = target(n, i, t, seed[s], seed[s + 1], seed[s + 2]);
      let k = 1 - Math.exp(-dt * (2.6 + seed[s + 1] * 5));
      if (n > 2 && Math.abs(o[1] - pos[j + 1]) > 560) k = 1; // a point that starts its path again jumps, it does not fly back
      pos[j] += (o[0] - pos[j]) * k; pos[j + 1] += (o[1] - pos[j + 1]) * k; pos[j + 2] += (o[2] - pos[j + 2]) * k; pos[j + 3] += (o[3] - pos[j + 3]) * k;
      const x = pos[j], y = pos[j + 1], z = pos[j + 2], x1 = x * cy + z * sy, z1 = z * cy - x * sy; v[j] = x1; v[j + 1] = y * cx - z1 * sx; v[j + 2] = Math.min(900, z1 * cx + y * sx); v[j + 3] = pos[j + 3];
    }
    gl.bufferData(gl.ARRAY_BUFFER, v, gl.DYNAMIC_DRAW); gl.uniform3f(uni, 2 * K / W, 2 * K / Hh, (small ? 2 : 2.1) * K * (cv.width / W)); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.POINTS, 0, M);
  };

  /* ---------- layout ---------- */
  const fit = () => {
    const r = stage.getBoundingClientRect(); if (!r.width) return;
    K = narrow.matches ? Math.min(r.width / 680, r.height / 560) : Math.min(r.width / 650, r.height / 590, 1.25);
    art.style.setProperty("--k", K.toFixed(4));
    W = r.width * 1.22; Hh = r.height * 1.2;
    if (gl) { const d = Math.min(devicePixelRatio || 1, small ? 2 : 1.75); cv.width = Math.round(W * d); cv.height = Math.round(Hh * d); gl.viewport(0, 0, cv.width, cv.height); }
    let h = 0; root.querySelectorAll(".svc3__in").forEach((e) => { h = Math.max(h, e.offsetHeight); }); root.style.setProperty("--bh", h + "px");
  };

  /* ---------- state ---------- */
  let cur = -1, scenes = null, t0 = 0, raf = 0, near = false, prev = 0, tx = 0, ty = 0, mx = 0, my = 0, jump = null;
  const vis = new Array(N).fill(0);
  const open = (n) => {
    if (n === cur) return; cur = n; t0 = performance.now();
    items.forEach((it, i) => { it.classList.toggle("is-active", i === n); it.querySelector("button").setAttribute("aria-expanded", String(i === n)); });
    if (CALM && scenes) still();
  };
  const still = () => { scenes.forEach(([el, r], i) => { el.style.opacity = i === cur ? 1 : 0; el.style.visibility = i === cur ? "visible" : "hidden"; if (i === cur) r(60, 0, 0); }); };
  const span = () => { const r = root.getBoundingClientRect(); return { top: r.top + scrollY, len: Math.max(1, r.height - pin.offsetHeight) }; };
  const onScroll = () => {
    if (!pinMQ.matches) return;
    const { top, len } = span(), p = cl((scrollY - top) / len) * N, n = Math.min(N - 1, Math.floor(p));
    if (jump !== null) { if (n === jump) jump = null; } else open(n);
    const show = jump === null ? n : jump;
    items.forEach((it, i) => { const v = i === show && jump === null ? cl(p - i) : 0; it.style.setProperty("--p", v.toFixed(3)); if (segs[i]) segs[i].style.setProperty("--p", i < show ? 1 : v.toFixed(3)); });
  };
  const go = (n) => {
    if (!pinMQ.matches) { open(n); return; }
    const { top, len } = span(); jump = n; open(n);
    scrollTo({ top: top + (len * (n + .12)) / N, behavior: "smooth" }); clearTimeout(go.t); go.t = setTimeout(() => { jump = null; onScroll(); }, 1400);
  };
  items.forEach((it, i) => it.querySelector("button").addEventListener("click", () => go(i))); segs.forEach((b, i) => b.addEventListener("click", () => go(i)));
  addEventListener("wheel", () => { jump = null; }, { passive: true }); addEventListener("touchstart", () => { jump = null; }, { passive: true });

  const frame = (now) => {
    raf = 0; if (!near) return;
    const dt = Math.max(0, Math.min(.05, (now - prev) / 1000 || .016)); prev = now;
    mx += (tx - mx) * (1 - Math.exp(-dt * 5)); my += (ty - my) * (1 - Math.exp(-dt * 5));
    const t = Math.max(0, (now - t0) / 1000);
    scenes.forEach(([el, render], i) => {
      const on = i === cur;
      vis[i] = on ? 1 : Math.max(0, vis[i] - dt / .38);
      if (!vis[i]) { if (el.style.visibility !== "hidden") el.style.visibility = "hidden"; return; }
      el.style.visibility = "visible"; el.style.opacity = vis[i].toFixed(3);
      const k = 1 - vis[i]; el.firstChild.style.transform = on ? "none" : `translate3d(0,${(-90 * k).toFixed(1)}px,${(-520 * k).toFixed(1)}px) rotateX(${(16 * k).toFixed(1)}deg)`;
      if (on) render(t, mx, my);
    });
    draw(cur, t, dt, mx, my);
    raf = requestAnimationFrame(frame);
  };
  const wake = () => { if (near && !raf && !document.hidden) { prev = performance.now(); raf = requestAnimationFrame(frame); } };
  if (matchMedia("(hover: hover)").matches) addEventListener("pointermove", (e) => { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; }, { passive: true });

  // build the scenes only when the section is close, play them only while it is on screen
  const prep = () => {
    if (scenes) return;
    if (!CALM) initGL();
    scenes = build.map((b) => { const before = art.children.length, r = b(); return [art.children[before], r]; });
    fit(); if (cur < 0) open(0); onScroll(); if (CALM) still();
  };
  new IntersectionObserver(([e], o) => { if (e.isIntersecting) { prep(); o.disconnect(); } }, { rootMargin: "900px 0px" }).observe(root);
  let seen = false;
  new IntersectionObserver(([e]) => { near = e.isIntersecting && !CALM; if (near) { prep(); if (!seen) { seen = true; t0 = performance.now(); } wake(); } }, { threshold: .12 }).observe(stage);
  document.addEventListener("visibilitychange", wake);
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", () => { fit(); onScroll(); if (CALM && scenes) still(); });
  document.fonts && document.fonts.ready.then(() => { fit(); });
  fit(); onScroll(); if (cur < 0) open(0);
})();
