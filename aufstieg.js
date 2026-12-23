// Aufstiegs-Animationen für die Dorf-Gebäude (Canvas, ohne Bibliothek).
// const b = new Buehne(canvas); b.zeige(img, zeitalter); await b.stufe(img2); await b.sprung(img2, zeitalter2)
(() => {
const TAU = Math.PI * 2, kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), rnd = (a, b) => a + Math.random() * (b - a);
const raus = t => 1 - Math.pow(1 - t, 3), rein = t => t * t * t, prall = t => { const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
const huepf = t => { if (t < .62) return (t / .62) ** 2; t = (t - .81) / .19; return t < 1 ? 1 - .085 * (1 - t * t) : 1; };
const LICHT = { wild: "#ffb648", koenig: "#5fc8ff", maschine: "#ff7a3a", neon: "#ff4fc4" };
class Buehne {
  constructor(cv, ton) { this.cv = cv; this.c = cv.getContext("2d"); this.teile = []; this.ringe = []; this.wackel = 0; this.art = "wild"; this.boden = {}; this.akt = null; this.ruhig = matchMedia("(prefers-reduced-motion:reduce)").matches; this.ton = ton || (() => {}); this.uhr = 0; this.last = 0;
    new ResizeObserver(() => this.mass()).observe(cv); this.mass(); const f = t => { if (!this.aus) this.frame(t); requestAnimationFrame(f); }; requestAnimationFrame(f); }
  mass() { if (!this.cv.clientWidth) return; const d = Math.min(2, devicePixelRatio || 1), r = this.cv.getBoundingClientRect(); this.w = r.width; this.h = r.height; this.cv.width = r.width * d; this.cv.height = r.height * d; this.d = d; this.s = Math.min(r.width * 1.06, r.height * .98, 640); this.x = r.width / 2; this.y = r.height * .5; }
  zeige(img, art) { this.img = img; if (art) this.art = art; this.akt = null; this.teile = []; this.ringe = []; }
  // Bild in unregelmäßige Scherben zerlegen; mit alt: nur die Stellen, die sich ändern
  scherben(img, alt) {
    const n = 15, g = 480, z = g / n, P = [], hole = i => { const k = document.createElement("canvas"); k.width = k.height = 120; const q = k.getContext("2d", { willReadFrequently: true }); q.drawImage(i, 0, 0, 120, 120); return q.getImageData(0, 0, 120, 120).data; }, A = hole(img), B = alt && hole(alt);
    for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) P.push([i * z + (i % n ? rnd(-.3, .3) * z : 0), j * z + (j % n ? rnd(-.3, .3) * z : 0)]);
    const L = [];
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const p = [P[j * (n + 1) + i], P[j * (n + 1) + i + 1], P[(j + 1) * (n + 1) + i + 1], P[(j + 1) * (n + 1) + i]]; let voll = 0, diff = 0, m = 0;
      for (let y = j * 8; y < j * 8 + 8; y += 2) for (let x = i * 8; x < i * 8 + 8; x += 2) { const o = (y * 120 + x) * 4; m++; if (A[o + 3] > 90) voll++; if (B && Math.abs(A[o] - B[o]) + Math.abs(A[o + 1] - B[o + 1]) + Math.abs(A[o + 2] - B[o + 2]) + Math.abs(A[o + 3] - B[o + 3]) > 70) diff++; }
      if (B ? diff < 2 : !voll) continue;
      const x0 = Math.floor(Math.min(...p.map(q => q[0]))) - 1, y0 = Math.floor(Math.min(...p.map(q => q[1]))) - 1, x1 = Math.ceil(Math.max(...p.map(q => q[0]))) + 1, y1 = Math.ceil(Math.max(...p.map(q => q[1]))) + 1, k = document.createElement("canvas"); k.width = x1 - x0; k.height = y1 - y0; const c = k.getContext("2d");
      c.beginPath(); p.forEach((q, a) => c[a ? "lineTo" : "moveTo"](q[0] - x0, q[1] - y0)); c.closePath(); c.save(); c.clip(); c.drawImage(img, -x0 * 1, -y0 * 1, g, g); c.restore();
      L.push({ k, p, cx: (x0 + x1) / 2 / g - .5, cy: (y0 + y1) / 2 / g - .5, w: k.width / g, h: k.height / g, r: rnd(-1, 1), z: Math.random() });
    }
    return L;
  }
  funken(n, o) { for (let i = 0; i < n && this.teile.length < 420; i++) this.teile.push(typeof o === "function" ? o(i) : { ...o }); }
  staub(kraft = 1) { const f = { wild: "#b98f5e", koenig: "#c9c7bd", maschine: "#a8a29a", neon: "#7f8cff" }[this.art]; this.funken(26 * kraft, i => { const a = i / 26 / kraft * TAU + rnd(-.1, .1); return { x: Math.cos(a) * .3, y: .23 + Math.sin(a) * .13, vx: Math.cos(a) * rnd(.25, .5), vy: Math.sin(a) * rnd(.1, .2) - .05, g: -.05, r: rnd(.02, .045), wr: 1.6, t: 0, d: rnd(.5, .95), f, al: .5 }; }); }
  glitzer(n, farbe, y = -.05) { this.funken(n, () => { const a = rnd(0, TAU), v = rnd(.3, 1.05); return { x: rnd(-.1, .1), y: y + rnd(-.1, .1), vx: Math.cos(a) * v * .8, vy: Math.sin(a) * v * .7 - .55, g: 1.35, r: rnd(.004, .011), t: 0, d: rnd(.7, 1.5), f: Math.random() < .35 ? "#fff" : farbe, licht: 1, stern: Math.random() < .5 }; }); }
  ring(farbe, d = .8, gross = 1) { this.ringe.push({ t: 0, d, f: farbe, g: gross }); }
  lauf(dauer, malen, marken = []) { if (this.ruhig) dauer = .5; return new Promise(ok => { this.akt = { t: 0, dauer, malen, marken: marken.map(m => [...m]), ok }; }); }
  // ---------- Level-Aufstieg: neue Bauteile fallen vom Himmel an ihren Platz ----------
  async stufe(neu, farbe) {
    const alt = this.img; farbe = farbe || "#ffd23f";
    if (this.ruhig) { await this.lauf(.5, (t, c) => { this.haus(alt, 1, 1, 1 - t); this.haus(neu, 1, 1, t); }); this.img = neu; return; }
    const S = this.scherben(neu, alt); S.forEach(s => { s.start = .42 + (.5 - s.cy) * .62 + s.z * .16; s.da = false; }); const letzte = Math.max(.9, ...S.map(s => s.start + .42)), ende = letzte + 1.0, unten = document.createElement("canvas"); unten.width = unten.height = 480; const u = unten.getContext("2d"); u.drawImage(alt, 0, 0, 480, 480);
    await this.lauf(ende, (t, c, T) => {
      let sx = 1, sy = 1; if (T < .36) { const k = Math.sin(kl(T / .36) * Math.PI * .5); sy = 1 - .1 * k; sx = 1 + .06 * k; } else if (T < .62) { const k = 1 - (T - .36) / .26; sy = 1 + .07 * Math.sin(k * Math.PI); sx = 1 - .04 * Math.sin(k * Math.PI); }
      if (T > letzte) { const k = (T - letzte) / .5; if (k < 1) { const w = Math.sin(k * Math.PI * 2.5) * (1 - k); sy = 1 + .055 * w; sx = 1 - .035 * w; } }
      if (T > letzte - .15) this.saeule(farbe, kl((T - letzte + .15) / .25) * (1 - kl((T - letzte - .35) / .6)), .34);
      this.haus(T > letzte ? neu : unten, sx, sy);
      if (T <= letzte) for (const s of S) { const k = kl((T - s.start) / .42); if (!k) continue; if (k >= 1 && !s.da) { s.da = true; u.save(); u.beginPath(); s.p.forEach((q, a) => u[a ? "lineTo" : "moveTo"](q[0], q[1])); u.closePath(); u.clip(); u.clearRect(0, 0, 480, 480); u.drawImage(neu, 0, 0, 480, 480); u.restore(); if (s.z < .3) this.funken(2, () => ({ x: s.cx, y: s.cy + s.h / 2, vx: rnd(-.2, .2), vy: rnd(-.15, 0), g: .4, r: rnd(.006, .014), t: 0, d: .4, f: "#e8c48a", al: .8 })); if (s.z < .12) this.ton("klopf"); this.wackel = Math.max(this.wackel, .003); continue; } if (k < 1) this.stueck(s, s.cx, s.cy - (1 - huepf(k)) * .75, s.r * (1 - k) * 1.2, 1, kl(k * 5)); }
    }, [[0, () => { this.ring(farbe, .5, .55); this.ton("spannen"); }], [.36, () => { this.staub(.7); this.wackel = .006; }], [letzte, () => { this.img = neu; this.staub(1.2); this.ring(farbe, .75, 1.15); this.ring("#ffffff", .55, .9); this.glitzer(70, farbe); this.wackel = .016; this.blitz = .35; this.ton("fertig"); this.beimLanden && this.beimLanden(); }]]);
    this.img = neu;
  }
  // ---------- Zeitalter-Sprung: aufladen, zerspringen, neu zusammensetzen ----------
  async sprung(neu, art) {
    const alt = this.img, f = LICHT[art];
    if (this.ruhig) { await this.lauf(.5, t => { this.haus(alt, 1, 1, 1 - t); this.haus(neu, 1, 1, t); }); this.img = neu; this.art = art; this.beimLanden && this.beimLanden(); return; }
    const A = this.scherben(alt), B = this.scherben(neu); A.forEach(s => { s.start = 1.7 + (.5 - s.cy) * .28 + s.z * .15; s.a = Math.atan2(s.cy, s.cx); }); B.forEach(s => { s.start = 2.95 + (.5 - s.cy) * .85 + s.z * .22; s.a = rnd(0, TAU); }); const letzte = Math.max(...B.map(s => s.start + .62));
    await this.lauf(letzte + 1.5, (t, c, T) => {
      const dunkel = kl(T / 1.1) * (1 - kl((T - letzte - .2) / .9)); this.dunkel = dunkel * .72; this.dunkelMalen();
      this.kreis(f, kl(T / .8) * (1 - kl((T - letzte) / .7)), T); this.saeule(f, kl((T - 1.5) / .4) * (1 - kl((T - letzte) / .8)), .42 + .05 * Math.sin(T * 30));
      if (T < 1.7 && Math.random() < .9) this.funken(3, () => { const a = rnd(0, TAU), r = rnd(.45, .7); return { zug: 1, a, rad: r, x: 0, y: 0, t: 0, d: rnd(.5, .8), r: rnd(.004, .009), f: Math.random() < .3 ? "#fff" : f, licht: 1 }; });
      if (T < 1.72) { const k = kl(T / 1.7), z = k * k * .012; c.save(); c.translate(rnd(-z, z) * this.s, rnd(-z, z) * this.s); this.haus(alt, 1, 1 + .03 * k); c.globalCompositeOperation = "lighter"; this.haus(alt, 1, 1 + .03 * k, k * k * .85); c.restore(); }
      else if (T < 2.95) for (const s of A) { const k = kl((T - s.start) / .95); if (k >= 1) continue; const q = raus(k), a = s.a + q * 2.6, r = Math.hypot(s.cx, s.cy) * (1 + q * .9) * (1 - rein(k) * .8); this.stueck(s, k ? Math.cos(a) * r : s.cx, k ? Math.sin(a) * r * .75 - rein(k) * 1.25 : s.cy, s.r * k * 6, 1 - .5 * k, 1 - rein(k), k ? f : 0); }
      if (T >= 2.95 && T < letzte) for (const s of B) { const k = kl((T - s.start) / .62); if (!k) continue; const e = raus(k), r = (1 - e) * .55, a = s.a + (1 - e) * 4; this.stueck(s, s.cx + Math.cos(a) * r, s.cy + Math.sin(a) * r * .5 - (1 - e) * .55, s.r * (1 - e) * 5, 1 + (1 - e) * .4, kl(k * 3), k < .97 ? f : 0); }
      if (T >= letzte) { const k = (T - letzte) / .7, w = k < 1 ? Math.sin(k * Math.PI * 3) * (1 - k) : 0; this.haus(neu, 1 - .045 * w, 1 + .07 * w); if (k < .6) { c.save(); c.globalCompositeOperation = "lighter"; this.haus(neu, 1 - .045 * w, 1 + .07 * w, (1 - k / .6) * .7); c.restore(); } }
    }, [[0, () => { this.ton("laden"); }], [1.7, () => { this.ring(f, .9, 1.5); this.wackel = .02; this.blitz = .5; this.glitzer(40, f); this.ton("bruch"); }], [2.75, () => { this.blitz = 1.15; this.art = art; this.neuerBoden = 1; this.beimWechsel && this.beimWechsel(); }], [letzte, () => { this.img = neu; this.ring("#fff", .7, 1.3); this.ring(f, 1.0, 1.9); this.ring(f, 1.4, 2.4); this.staub(2); this.glitzer(150, f); this.wackel = .034; this.blitz = .75; this.ton("zeitalter"); this.beimLanden && this.beimLanden(); }]]);
    this.img = neu; this.dunkel = 0;
  }
  // ---------- Malen ----------
  haus(img, sx = 1, sy = 1, al = 1) { if (!img) return; const c = this.c, s = this.s, fuss = .33; c.save(); c.globalAlpha *= al; c.translate(this.x, this.y + fuss * s); c.scale(sx, sy); c.drawImage(img, -s / 2, -s / 2 - fuss * s, s, s); c.restore(); }
  stueck(s, x, y, r, g = 1, al = 1, glut) { const c = this.c, S = this.s; c.save(); c.globalAlpha = al; c.translate(this.x + x * S, this.y + y * S); c.rotate(r); c.scale(g, g); if (glut) { c.globalCompositeOperation = "source-over"; } c.drawImage(s.k, -s.w * S / 2, -s.h * S / 2, s.w * S, s.h * S); if (glut) { c.globalCompositeOperation = "lighter"; c.globalAlpha = al * .55; c.drawImage(s.k, -s.w * S / 2, -s.h * S / 2, s.w * S, s.h * S); } c.restore(); }
  saeule(f, al, b) { if (al <= 0) return; const c = this.c, s = this.s, w = b * s, y = this.y + .25 * s; c.save(); c.globalCompositeOperation = "lighter"; c.globalAlpha = al * .75; const g = c.createLinearGradient(this.x - w, 0, this.x + w, 0); g.addColorStop(0, f + "00"); g.addColorStop(.32, f + "55"); g.addColorStop(.5, "#ffffff66"); g.addColorStop(.68, f + "55"); g.addColorStop(1, f + "00"); c.fillStyle = g; c.beginPath(); c.moveTo(this.x - w, -10); c.lineTo(this.x + w, -10); c.lineTo(this.x + w, y); c.ellipse(this.x, y, w, w * .45, 0, 0, Math.PI); c.closePath(); c.fill(); c.restore(); }
  kreis(f, al, T) { if (al <= 0) return; const c = this.c, s = this.s; c.save(); c.translate(this.x, this.y + .235 * s); c.scale(1, .5); c.globalCompositeOperation = "lighter"; c.strokeStyle = f; c.shadowColor = f; c.shadowBlur = 14; c.globalAlpha = al; const R = s * .49 * prall(al); [[1, 3], [.93, 1.5], [.7, 2]].forEach(([q, w]) => { c.lineWidth = w; c.beginPath(); c.arc(0, 0, R * q, 0, TAU); c.stroke(); });
    c.save(); c.rotate(T * .8); c.lineWidth = 2; for (const o of [0, TAU / 6]) { c.beginPath(); for (let i = 0; i < 4; i++) c[i ? "lineTo" : "moveTo"](Math.cos(o + i * TAU / 3) * R * .93, Math.sin(o + i * TAU / 3) * R * .93); c.stroke(); } c.restore();
    c.save(); c.rotate(-T * 1.1); for (let i = 0; i < 16; i++) { c.rotate(TAU / 16); c.beginPath(); const k = i % 4, y = -R * .815, h = R * .05; if (k === 0) { c.moveTo(-h, y); c.lineTo(0, y - h); c.lineTo(h, y); c.lineTo(0, y + h); c.closePath(); } else if (k === 1) { c.moveTo(-h, y + h); c.lineTo(0, y - h); c.lineTo(h, y + h); } else if (k === 2) { c.moveTo(0, y - h); c.lineTo(0, y + h); c.moveTo(-h, y); c.lineTo(h, y - h * .6); } else c.arc(0, y, h * .8, 0, 4.6); c.stroke(); } c.restore(); c.restore(); }
  dunkelMalen() { if (!this.dunkel) return; const c = this.c; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = `rgba(6,8,24,${this.dunkel})`; c.fillRect(0, 0, this.cv.width, this.cv.height); c.restore(); }
bodenMalen() { const c = this.c, b = this.boden[this.art]; if (!b) return; const s = this.s * 26 / 9.4, k = Math.max(s, this.w * 1.02, (this.h + this.s * .5) * 1.05), y = this.y + .235 * this.s; c.drawImage(b, this.x - k / 2, y - k / 2, k, k); } // 26 = Bildbreite des Bodens, 9.4 = der Gebäude, in Baueinheiten
  umgebung(dt) { const a = this.art; if (this.ruhig || !this.img) return; const p = dt * { wild: 5, koenig: 5, maschine: 6, neon: 8 }[a]; if (Math.random() > p) return;
    if (a === "wild") this.funken(1, () => ({ x: rnd(-.4, .4), y: rnd(0, .3), vx: rnd(-.03, .03), vy: rnd(-.14, -.05), g: 0, r: rnd(.003, .006), t: 0, d: rnd(1.5, 3), f: "#ffd070", licht: 1, sanft: 1 }));
    else if (a === "koenig") this.funken(1, () => ({ x: rnd(-.25, .25), y: rnd(-.2, .15), vx: rnd(-.03, .03), vy: rnd(-.1, -.03), g: 0, r: rnd(.003, .006), t: 0, d: rnd(1.5, 2.6), f: "#8fe0ff", licht: 1, sanft: 1 }));
    else if (a === "maschine") this.funken(1, () => ({ x: .1 + rnd(-.01, .01), y: -.29, vx: rnd(.02, .08), vy: rnd(-.16, -.1), g: 0, r: .016, wr: 3, t: 0, d: 1.8, f: "#e8e4dc", al: .4, sanft: 1 }));
    else this.funken(1, () => { const l = Math.random() < .5 ? 1 : -1; return { x: -.95 * l, y: rnd(-.42, .02), vx: l * rnd(.7, 1.1), vy: rnd(-.05, .05), g: 0, r: .006, t: 0, d: 2.2, f: Math.random() < .5 ? "#ff5fd0" : "#5fc8ff", licht: 1, spur: 1 }; }); }
  frame(ms) { const dt = Math.min(.05, (ms - this.last) / 1000 || 0); this.last = ms; this.schritt(dt); }
  schritt(dt) { const c = this.c, s = this.s; this.uhr += dt; c.setTransform(this.d, 0, 0, this.d, 0, 0); c.clearRect(0, 0, this.w, this.h); this.wackel *= Math.pow(.004, dt); if (this.wackel > .0005) c.translate(rnd(-1, 1) * this.wackel * s, rnd(-1, 1) * this.wackel * s);
    this.bodenMalen(); this.umgebung(dt);
    const vor = this.ringe; this.ringe = vor.filter(r => (r.t += dt) < r.d); const ringe = () => { for (const r of this.ringe) { const k = r.t / r.d, q = raus(k) * .62 * r.g * s; c.save(); c.globalCompositeOperation = "lighter"; c.globalAlpha = 1 - k; c.strokeStyle = r.f; c.lineWidth = (1 - k) * s * .035 + 1; c.beginPath(); c.ellipse(this.x, this.y + .235 * s, q, q * .5, 0, 0, TAU); c.stroke(); c.restore(); } };
    const a = this.akt; if (!a) { ringe(); this.haus(this.img); } else { a.t += dt; while (a.marken.length && a.t >= a.marken[0][0]) a.marken.shift()[1](); const t = kl(a.t / a.dauer); if (!(a.malen.length > 3)) { } ringe(); a.malen(t, c, a.t); if (a.t >= a.dauer) { this.akt = null; a.ok(); } }
    this.teile = this.teile.filter(p => (p.t += dt) < p.d); for (const p of this.teile) { const k = p.t / p.d; if (p.zug) { const r = p.rad * (1 - rein(k)), w = p.a + k * 2.4; p.x = Math.cos(w) * r; p.y = .1 + Math.sin(w) * r * .55 - k * .12; } else { p.vy += p.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; if (!p.licht) p.vx *= Math.pow(.12, dt); }
      const r = p.r * s * (1 + (p.wr || 0) * k), X = this.x + p.x * s, Y = this.y + p.y * s, al = (p.al || 1) * (p.sanft ? Math.sin(k * Math.PI) : 1 - k * k); c.globalAlpha = al; c.fillStyle = p.f; if (p.licht) c.globalCompositeOperation = "lighter";
      if (p.spur) { const g = c.createLinearGradient(X, Y, X - p.vx * s * .22, Y); g.addColorStop(0, p.f); g.addColorStop(1, p.f + "00"); c.fillStyle = g; c.fillRect(Math.min(X, X - p.vx * s * .22), Y - r / 2, Math.abs(p.vx * s * .22), r); c.fillStyle = "#fff"; c.fillRect(X - r, Y - r / 2, r * 2, r); }
      else if (p.stern) { c.beginPath(); const R = r * 2.4; for (let i = 0; i < 8; i++) { const q = i % 2 ? R * .28 : R, b = i * TAU / 8 + p.t * 3; c[i ? "lineTo" : "moveTo"](X + Math.cos(b) * q, Y + Math.sin(b) * q); } c.fill(); } else { c.beginPath(); c.arc(X, Y, r, 0, TAU); c.fill(); }
      if (p.licht && !p.spur) { c.globalAlpha = al * .22; c.beginPath(); c.arc(X, Y, r * 3, 0, TAU); c.fill(); } c.globalCompositeOperation = "source-over"; } c.globalAlpha = 1;
    if (this.blitz > .01) { c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = `rgba(255,255,255,${kl(this.blitz)})`; c.fillRect(0, 0, this.cv.width, this.cv.height); this.blitz *= Math.pow(.02, dt); this.blitz -= dt * .3; }
  }
}
// ---------- Klänge, direkt erzeugt ----------
function klaenge() { let ac = null, an = false; const los = () => ac || (ac = new (window.AudioContext || window.webkitAudioContext)());
  const tonne = (f0, f1, d, v, typ = "sine", w = 0) => { const t = ac.currentTime + w, o = ac.createOscillator(), g = ac.createGain(); o.type = typ; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + d); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .012); g.gain.exponentialRampToValueAtTime(.0008, t + d); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + d + .02); };
  const rausch = (d, v, f0, f1, w = 0) => { const t = ac.currentTime + w, n = ac.sampleRate * d, b = ac.createBuffer(1, n, ac.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1; const s = ac.createBufferSource(), q = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; q.type = "bandpass"; q.frequency.setValueAtTime(f0, t); q.frequency.exponentialRampToValueAtTime(f1, t + d); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0008, t + d); s.connect(q).connect(g).connect(ac.destination); s.start(t); };
  const S = { klopf: () => { tonne(rnd(150, 210), 70, .1, .16, "triangle"); }, spannen: () => rausch(.35, .1, 300, 1400), fertig: () => { tonne(110, 45, .35, .4); rausch(.3, .22, 500, 120); [523, 659, 784, 1047].forEach((f, i) => tonne(f, f, .7, .1, "triangle", .05 + i * .07)); }, laden: () => { tonne(60, 420, 1.7, .16, "sawtooth"); rausch(1.7, .12, 200, 3200); }, bruch: () => { rausch(.8, .4, 2600, 300); tonne(160, 35, .7, .45); }, zeitalter: () => { tonne(90, 30, 1.3, .55); rausch(.9, .35, 900, 90); [262, 392, 523, 659, 784, 1047].forEach((f, i) => tonne(f, f, 1.9, .085, "triangle", i * .055)); } };
  return { spiel: n => { if (an) try { S[n](); } catch (e) { } }, schalte: v => { an = v; if (v) los().resume(); } }; }
window.Buehne = Buehne; window.klaenge = klaenge; window.ZEITLICHT = LICHT;
})();
