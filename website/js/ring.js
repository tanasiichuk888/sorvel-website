/* 3D project gallery in plain WebGL. [data-ring]: curved strip driven by scroll (home). [data-wall]: wall of every project around the visitor (work page). */
(() => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t;
  const ease = (t) => 1 - Math.pow(1 - clamp(t, 0, 1), 3);

  /* ---------- renderer ---------- */
  const VS = `attribute vec2 a;uniform vec2 S,V;uniform float A,R,B,Y,PU,F,CZ,FL,RZ,TX,WV;uniform vec3 O;varying vec2 u;varying float vy;
  void main(){u=vec2(a.x,1.-a.y);vec2 q=(a-.5)*S;float c=cos(RZ),s=sin(RZ);q=mat2(c,s,-s,c)*q;
  float sag=q.x*q.x/(2.*R)*B;sag+=sin((a.x+a.y)*3.14159)*WV;
  vec3 C=vec3(sin(A)*R,Y,-cos(A)*R),T=vec3(cos(A),0.,sin(A)),N=vec3(-sin(A),0.,cos(A));
  vec3 p=C+T*q.x+vec3(0.,q.y,0.)+N*(sag+PU)+O;p.y*=FL;p.y+=(FL<0.?TX:0.);p.z-=CZ;
  vy=a.y;float w=-p.z;gl_Position=vec4(p.x*F*2./V.x,p.y*F*2./V.y,(w-2000.)/20000.*w,w);if(w<8.)gl_Position=vec4(2.,2.,2.,1.);}`;
  const FS = `precision highp float;varying vec2 u;varying float vy;uniform sampler2D t;uniform vec2 S;uniform float D,AL,RAD,SH,FL,E;
  void main(){vec2 p=(u-.5)*S,q=abs(p)-S*.5+RAD;float d=length(max(q,0.))+min(max(q.x,q.y),0.)-RAD;
  float aa=E;float m=1.-smoothstep(-aa,aa*.2,d);if(m<.003)discard;
  vec3 c=texture2D(t,u).rgb;if(SH>.0002){c.r=texture2D(t,u+vec2(SH,0.)).r;c.b=texture2D(t,u-vec2(SH,0.)).b;}
  float line=smoothstep(-aa*2.6,-aa*.8,d);c=mix(c,vec3(1.),line*.16);c*=D;
  float al=m*AL;if(FL<0.)al*=pow(clamp(1.-vy*1.9,0.,1.),1.6);gl_FragColor=vec4(c*al,al);}`;

  function renderer(cv, maxDpr) {
    const gl = cv.getContext("webgl2", { alpha: true, antialias: true, premultipliedAlpha: true, powerPreference: "high-performance" });
    if (!gl) return null;
    const pr = gl.createProgram();
    for (const [k, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) {
      const s = gl.createShader(k); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(s)); return null; }
      gl.attachShader(pr, s);
    }
    gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return null;
    gl.useProgram(pr);
    const NX = 20, NY = 6, v = [];
    for (let y = 0; y < NY; y++) for (let x = 0; x < NX; x++) {
      const a = x / NX, b = (x + 1) / NX, c = y / NY, d = (y + 1) / NY; v.push(a, c, b, c, b, d, a, c, b, d, a, d);
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, "a"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    const U = {}; for (const n of ["S", "V", "A", "R", "B", "Y", "PU", "F", "CZ", "FL", "RZ", "TX", "WV", "O", "D", "AL", "RAD", "SH", "E"]) U[n] = gl.getUniformLocation(pr, n);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    const an = gl.getExtension("EXT_texture_filter_anisotropic");
    const r = { gl, W: 0, H: 0, lost: false,
      size() {
        const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return;
        const d = Math.min(devicePixelRatio || 1, maxDpr); r.W = w; r.H = h;
        if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); }
        gl.viewport(0, 0, cv.width, cv.height); gl.uniform2f(U.V, w, h);
      },
      tex(img) {
        const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, img); gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        if (an) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(8, gl.getParameter(an.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
        return t;
      },
      begin(F, CZ, R) { gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.uniform1f(U.F, F); gl.uniform1f(U.CZ, CZ); gl.uniform1f(U.R, R); r.F = F; r.CZ = CZ; r.R = R; },
      card(o) {
        gl.bindTexture(gl.TEXTURE_2D, o.tex); gl.uniform2f(U.S, o.w, o.h); gl.uniform1f(U.A, o.a); gl.uniform1f(U.B, o.bend); gl.uniform1f(U.Y, o.y || 0); gl.uniform1f(U.PU, o.push || 0);
        gl.uniform1f(U.RZ, o.rz || 0); gl.uniform3f(U.O, o.ox || 0, o.oy || 0, o.oz || 0); gl.uniform1f(U.D, o.dim); gl.uniform1f(U.AL, o.al); gl.uniform1f(U.RAD, o.rad); gl.uniform1f(U.SH, o.sh || 0);
        gl.uniform1f(U.WV, o.wave || 0); gl.uniform1f(U.FL, o.flip ? -1 : 1); gl.uniform1f(U.TX, o.flip || 0); gl.uniform1f(U.E, o.aa || 1);
        gl.drawArrays(gl.TRIANGLES, 0, v.length / 2);
      },
      /* screen corners of a card (flat approximation), for hit tests */
      quad(o) {
        const out = [];
        for (const [sx, sy] of [[-.5, .5], [.5, .5], [.5, -.5], [-.5, -.5]]) {
          const x = sx * o.w, y = sy * o.h, sag = x * x / (2 * r.R) * o.bend + (o.push || 0), s = Math.sin(o.a), c = Math.cos(o.a);
          const X = s * r.R + c * x - s * sag + (o.ox || 0), Y = (o.y || 0) + y + (o.oy || 0), Z = -c * r.R + s * x + c * sag + (o.oz || 0) - r.CZ;
          if (Z > -8) return null; out.push([r.W / 2 + X * r.F / -Z, r.H / 2 - Y * r.F / -Z]);
        }
        return out;
      } };
    cv.addEventListener("webglcontextlost", (e) => { e.preventDefault(); r.lost = true; cv.style.opacity = 0; });
    return r;
  }
  const inside = (p, x, y) => { let s = 0; for (let i = 0; i < 4; i++) { const a = p[i], b = p[(i + 1) % 4], c = (b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]); if (!c) continue; if (s && Math.sign(c) !== s) return false; s = Math.sign(c); } return true; };
  const load = (src, cb) => { const i = new Image(); i.decoding = "async"; i.onload = () => (i.decode ? i.decode().catch(() => {}) : Promise.resolve()).then(() => cb(i)); i.src = src; };
  /* runs only while on screen */
  function loop(el, frame) {
    let on = false, raf = 0, last = 0;
    const tick = (t) => { raf = 0; if (!on || document.hidden) return; const dt = clamp((t - last) / 1000, 0, .05); last = t; frame(t / 1000, dt); raf = requestAnimationFrame(tick); };
    const go = () => { if (on && !raf && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(tick); } };
    new IntersectionObserver((e) => { on = e[0].isIntersecting; go(); }, { rootMargin: "120px" }).observe(el);
    document.addEventListener("visibilitychange", go);
  }

  /* ---------- home: scroll-driven strip ---------- */
  document.querySelectorAll("[data-ring]").forEach((sec) => {
    if (RM) return;
    const cv = sec.querySelector("canvas"), items = [...sec.querySelectorAll(".rgp")], N = items.length, stage = sec.querySelector(".rg__stage"), hit = sec.querySelector(".rg__hit");
    const num = sec.querySelector(".rg__num b"), bar = sec.querySelector(".rg__bar i"), g = renderer(cv, 2);
    if (!g) return;
    sec.classList.add("is-gl");
    const T = items.map(() => ({ tex: null, al: 0 }));
    let pos = 0, vel = 0, cur = -1, top = 0, len = 1, enter = 1, mx = 0, my = 0, cx = 0, cy = 0, started = false;
    const start = () => { if (started) return; started = true; items.forEach((it, i) => load(it.dataset.img, (im) => { T[i].tex = g.tex(im); })); };
    new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { start(); o.disconnect(); } }, { rootMargin: "1400px" }).observe(sec);
    const measure = () => { g.size(); const r = sec.getBoundingClientRect(); top = r.top + scrollY; len = Math.max(1, r.height - innerHeight); };
    measure(); new ResizeObserver(measure).observe(document.body); addEventListener("resize", measure);
    const at = (i) => top + len * (i / (N - 1));
    const dwell = (p) => { const f = Math.floor(p), t = clamp((p - f - .16) / .68, 0, 1); return f + t * t * t * (t * (t * 6 - 15) + 10); };
    const show = (i) => {
      if (i === cur) return; cur = i;
      items.forEach((it, k) => { it.classList.toggle("is-on", k === i); it.classList.toggle("is-past", k < i); it.inert = k !== i; });
      hit.href = items[i].dataset.href; hit.target = items[i].dataset.href.startsWith("http") ? "_blank" : ""; hit.setAttribute("aria-label", items[i].querySelector("h3").textContent);
      num.textContent = String(i + 1).padStart(2, "0");
    };
    show(0);
    const go = (i) => scrollTo({ top: at(clamp(i, 0, N - 1)), behavior: "smooth" });
    sec.querySelector(".rg__prev").addEventListener("click", () => go(cur - 1)); sec.querySelector(".rg__next").addEventListener("click", () => go(cur + 1));
    addEventListener("pointermove", (e) => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });

    /* drag sideways = scroll through projects */
    let drag = null, moved = false, vx = 0;
    stage.addEventListener("pointerdown", (e) => { if (e.button) return; drag = { x: e.clientX, s: scrollY, lx: e.clientX, lt: e.timeStamp }; moved = false; vx = 0; });
    addEventListener("pointermove", (e) => {
      if (!drag) return; const dx = e.clientX - drag.x;
      if (!moved && Math.abs(dx) > 8) { moved = true; stage.classList.add("is-drag"); try { stage.setPointerCapture(e.pointerId); } catch (_) {} }
      if (moved) { const dt = e.timeStamp - drag.lt; if (dt > 0) vx = mix(vx, (e.clientX - drag.lx) / dt, .5); drag.lx = e.clientX; drag.lt = e.timeStamp;
        scrollTo({ top: clamp(drag.s - dx / (g.W * .62) * len / (N - 1), at(0), at(N - 1)), behavior: "instant" }); }
    }, { passive: true });
    const end = () => { if (!drag) return; drag = null; stage.classList.remove("is-drag"); if (moved) go(Math.round((scrollY - top) / len * (N - 1) - clamp(vx * .45, -1, 1))); };
    addEventListener("pointerup", end); addEventListener("pointercancel", end);
    stage.addEventListener("dragstart", (e) => e.preventDefault());
    let quads = [];
    stage.addEventListener("click", (e) => {
      if (moved) { e.preventDefault(); e.stopPropagation(); return; }
      if (e.target.closest(".rg__hit")) return;
      const b = cv.getBoundingClientRect(), k = quads.find((q) => q.p && inside(q.p, e.clientX - b.left, e.clientY - b.top)); if (k) go(k.i);
    }, true);

    const seed = items.map((_, i) => { const r = (n) => { const x = Math.sin((i + 1) * n) * 43758.5; return (x - Math.floor(x)) * 2 - 1; }; return [r(12.9), r(78.2), r(37.7), r(5.3)]; });
    loop(sec, (t, dt) => {
      if (g.lost) return;
      const raw = clamp((scrollY - top) / len, 0, 1) * (N - 1), k = 1 - Math.exp(-dt * 9), prev = pos;
      pos = mix(pos, dwell(raw), k); vel = mix(vel, (pos - prev) / Math.max(dt, .001), 1 - Math.exp(-dt * 10));
      enter = mix(enter, clamp((top - scrollY) / innerHeight, 0, 1), 1 - Math.exp(-dt * 7)); cx = mix(cx, mx, 1 - Math.exp(-dt * 5)); cy = mix(cy, my, 1 - Math.exp(-dt * 5));
      show(Math.round(clamp(dwell(raw), 0, N - 1))); bar.style.transform = `scaleX(${(raw / (N - 1)).toFixed(4)})`;
      const W = g.W, H = g.H, phone = W < 760, w = Math.min(W * (phone ? .88 : .62), (phone ? H * .42 : Math.max(180, H - 350)) * 1.6), h = w / 1.6;
      const R = w * 1.95, step = (w * 1.08) / R, F = w * (phone ? 2.2 : 1.45), CZ = F - R, y0 = phone ? H * .5 - 180 - h / 2 : H * .5 - 142 - h / 2, e = enter * enter;
      hit.style.width = w + "px"; hit.style.height = h + "px"; hit.style.transform = `translate(-50%,-50%) translateY(${-y0}px)`;
      g.begin(F, CZ, R);
      const V = clamp(vel, -4, 4), list = [];
      for (let i = 0; i < N; i++) {
        const d = i - pos; if (Math.abs(d) > 2.6 + e * 6 || !T[i].tex) continue; T[i].al = mix(T[i].al, 1, 1 - Math.exp(-dt * 5));
        const f = 1 - clamp(Math.abs(d), 0, 1), s = seed[i], sm = f * f * (3 - 2 * f);
        list.push({ i, tex: T[i].tex, w, h, a: d * step + cx * .05 * (1 - e), bend: 1 - sm * .9, y: y0 + cy * -14 * (1 + Math.abs(d)), push: mix(-w * .1, 0, sm),
          ox: e * s[0] * w * 1.1, oy: e * (s[1] * h * 1.1 - h * .5), oz: -e * (1.2 + s[2]) * w * 1.3, rz: e * s[3] * .9 + V * -.006 * d,
          dim: mix(.34, 1, sm), al: T[i].al * (1 - e * .35), rad: phone ? 12 : 16, sh: Math.abs(V) * .0022 * (1 - sm * .3), wave: V * w * .012, aa: 1.3 });
      }
      list.sort((a, b) => Math.abs(b.i - pos) - Math.abs(a.i - pos));
      if (!phone && e < .6) list.forEach((o) => g.card({ ...o, al: o.al * .2 * (1 - e / .6), flip: (y0 - h / 2 - 10) * 2, sh: 0 }));
      list.forEach((o) => g.card(o));
      quads = list.slice().reverse().map((o) => ({ i: o.i, p: g.quad(o) }));
    });
  });

  /* ---------- work page: a wall of projects all around ---------- */
  document.querySelectorAll("[data-wall]").forEach((sec) => {
    const cv = sec.querySelector("canvas"), tip = sec.querySelector(".wl__tip"), g = renderer(cv, 1.75); if (!g) return;
    const phone = innerWidth < 760, ROWS = phone ? 6 : 4, COLS = phone ? 7 : 12, all = JSON.parse(sec.querySelector("script[type='application/json']").textContent);
    const T = all.map(() => ({ tex: null, al: 0 })), cell = [], lift = [];
    for (let r = 0, n = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++, n++) { cell.push({ r, c, k: n % all.length }); lift.push(0); }
    sec.classList.add("is-gl");
    let spin = 0, sv = 0, auto = 0, mx = 0, my = 0, cx = 0, cy = 0, px = -1, py = -1, hov = -1, t0 = 0, quads = [], drag = null, moved = false;
    const queue = () => { let i = 0; const need = Math.min(all.length, cell.length); const next = () => { if (i >= need) return; const k = i++; load(all[k].i, (im) => {
        if (phone) { const c = document.createElement("canvas"); c.width = 448; c.height = 280; c.getContext("2d").drawImage(im, 0, 0, 448, 280); im = c; }
        T[k].tex = g.tex(im); if (RM) once(); next(); }); }; for (let j = 0; j < 6; j++) next(); };
    document.readyState === "complete" ? queue() : addEventListener("load", queue);
    g.size(); new ResizeObserver(() => { g.size(); if (RM) once(); }).observe(sec);
    addEventListener("pointermove", (e) => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });
    const free = (e) => !e.target.closest("a,button");
    sec.addEventListener("pointermove", (e) => { const b = cv.getBoundingClientRect(); if (e.pointerType === "mouse" && free(e)) { px = e.clientX - b.left; py = e.clientY - b.top; } else px = -1; });
    sec.addEventListener("pointerleave", () => { px = -1; });
    sec.addEventListener("pointerdown", (e) => { if (e.button || !free(e)) return; drag = { x: e.clientX, x0: e.clientX, t: e.timeStamp }; moved = false; });
    addEventListener("pointermove", (e) => {
      if (!drag) return; if (!moved && Math.abs(e.clientX - drag.x0) > 7) { moved = true; sec.classList.add("is-drag"); }
      if (moved) { const dx = e.clientX - drag.x, dt = Math.max(1, e.timeStamp - drag.t) / 1000, da = -dx / (g.F || 800); spin += da; sv = mix(sv, da / dt, .6); } drag.x = e.clientX; drag.t = e.timeStamp;
    }, { passive: true });
    const end = () => { drag = null; sec.classList.remove("is-drag"); }; addEventListener("pointerup", end); addEventListener("pointercancel", end);
    sec.addEventListener("click", (e) => {
      if (moved || !free(e)) return; const b = cv.getBoundingClientRect(), q = quads.find((o) => inside(o.p, e.clientX - b.left, e.clientY - b.top));
      if (q) document.dispatchEvent(new CustomEvent("work:open", { detail: all[cell[q.n].k].s }));
    });
    function draw(t, dt) {
      if (g.lost) return; if (!t0 && T[0].tex) t0 = t;
      const W = g.W, H = g.H, w = phone ? Math.max(200, H * .27) : Math.max(W * .205, H * .34), h = w / 1.6, gap = w * .06, R = COLS * (w + gap) / (Math.PI * 2);
      const out = clamp(scrollY / H, 0, 1), intro = RM ? 1 : ease((t - t0) / 2.4) * (t0 ? 1 : 0), F = R * (phone ? 2.1 : 1.42), CZ = F - R - out * R * .9;
      if (!drag && !RM) { spin += sv * dt; sv *= Math.exp(-dt * 2.1); auto += dt * .028; }
      cx = mix(cx, mx, 1 - Math.exp(-dt * 4)); cy = mix(cy, my, 1 - Math.exp(-dt * 4));
      g.begin(F, CZ, R); const st = Math.PI * 2 / COLS, list = [];
      cell.forEach((c, n) => {
        const o = T[c.k]; if (!o.tex) return; o.al = RM ? 1 : Math.min(1, o.al + dt * 1.6);
        let a = (c.c + (c.r % 2 ? .5 : 0)) * st - spin + (c.r % 2 ? auto : -auto) - cx * .12; a = ((a + Math.PI) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2) - Math.PI;
        if (Math.abs(a) > 1.75) return;
        const y = ((ROWS - 1) / 2 - c.r) * (h + gap) - cy * -h * .35, del = clamp(intro * 1.5 - Math.abs(a) * .22 - (n * 7 % 11) * .025, 0, 1), k = ease(del);
        lift[n] = mix(lift[n], hov === n ? 1 : 0, RM ? 1 : 1 - Math.exp(-dt * 9));
        list.push({ n, tex: o.tex, w, h, a, bend: 1, y: y * (1 + (1 - k) * .8), push: lift[n] * w * .16 - (1 - k) * R * 1.6, dim: mix(.62, 1, lift[n]), al: o.al * k, rad: w * .035, sh: clamp(Math.abs(sv) * .003, 0, .01), aa: 1.1 });
      });
      list.sort((x, y) => (x.push - y.push)); list.forEach((o) => g.card(o));
      quads = list.map((o) => ({ n: o.n, p: g.quad(o) })).filter((o) => o.p).reverse();
      const q = px >= 0 && !moved ? quads.find((o) => inside(o.p, px, py)) : null; hov = q ? q.n : -1;
      if (!drag) moved = false;
      tip.classList.toggle("is-on", hov >= 0 && out < .5); if (hov >= 0) { const a = all[cell[hov].k]; if (tip.dataset.s !== a.s) { tip.dataset.s = a.s; tip.firstChild.textContent = a.n; } tip.style.transform = `translate(${px + 16}px,${py + 18}px)`; }
      sec.style.cursor = hov >= 0 ? "pointer" : "";
    }
    const once = () => requestAnimationFrame((t) => draw(t / 1000, 0));
    if (!RM) loop(sec, draw);
  });
})();
