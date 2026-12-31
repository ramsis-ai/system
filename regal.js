// Regale der Wunderkammer (v131): Parfüm und Brettspiele zum Stöbern. Der Bestand liegt in den Daten des Nutzers (D.samm), nie im Repo.
// v140: Im neuen Layout ist die Wunderkammer eine normale Seite der Sammlung (hier), im alten Layout weiter ein Fenster (auf und zu).
// Wünsche und Testlisten kommen aus wunsch.js, Käufe daraus wandern von selbst nach „Habe ich“. Bilder: img/samml/NNN.webp, ohne Bild zeichnet die App selbst.
let X, art = "par", fach = "hab", such = "", liste = [], an = -1, vor = null, neu = false, fest = false;
const $ = s => document.querySelector(s), ruhig = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const RART = {par: ["Parfüm", "🌸", "parfum", "proben"], spi: ["Brettspiele", "🎲", "brett", "testen"]};
const RFACH = {hab: "Habe ich", will: "Wunschliste", test: "Möchte ich testen"};
const RLEER = {hab: "Hier steht noch nichts.", will: "Deine Wunschliste ist leer.", test: "Nichts offen zum Testen."};
const norm = s => String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
const gleich = (a, b) => norm(a.b + " " + a.n) === norm(b.b + " " + b.n);

export function start(ctx){
  X = ctx;
  document.addEventListener("regal", e => auf(e.detail));
  document.addEventListener("click", e => { const t = e.target.closest("[data-regal]"); if (t) { e.preventDefault(); auf(t.dataset.regal); } });
  const R = $("#regal"); R.addEventListener("click", klick);
  R.addEventListener("input", e => { if (e.target.id === "regQ") { such = e.target.value; bretter(); } });
  R.addEventListener("submit", e => { e.preventDefault(); if (e.target.id === "regN") dazu(e.target); });
  $("#regF").addEventListener("change", e => { const f = e.target.files[0]; e.target.value = ""; if (f) datei(f); });
  document.addEventListener("keydown", e => {
    if (!R.classList.contains("on") || fest && an < 0) return;
    if (e.key === "Escape") { e.stopImmediatePropagation(); an >= 0 ? stueckZu() : zu(); }
    else if (an >= 0 && e.key === "ArrowRight") weiter(1); else if (an >= 0 && e.key === "ArrowLeft") weiter(-1);
    else if (e.key === "Tab") fang(e);
  }, true);
  let x0 = null; const B = $("#regS");
  B.addEventListener("touchstart", e => { x0 = e.touches.length === 1 ? [e.touches[0].clientX, e.touches[0].clientY] : null; }, {passive: true});
  B.addEventListener("touchend", e => { if (!x0) return; const t = e.changedTouches[0], dx = t.clientX - x0[0], dy = t.clientY - x0[1]; x0 = null; if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) weiter(dx < 0 ? 1 : -1); }, {passive: true});
}
// Tab bleibt im offenen Fenster
function fang(e){ const K = [...(an >= 0 ? $("#regS") : $("#regal")).querySelectorAll("button:not([disabled]),input,a[href]")].filter(x => x.offsetParent); if (!K.length) return; const a = document.activeElement, l = K[K.length - 1]; if (e.shiftKey && (a === K[0] || !K.includes(a))) { e.preventDefault(); l.focus(); } else if (!e.shiftKey && (a === l || !K.includes(a))) { e.preventDefault(); K[0].focus(); } }

const samm = () => X.D.samm;
// Alle Stücke eines Fachs, einheitlich als {id, n, b, y, img, …, w: Wunsch dahinter}
export function stuecke(a = art, f = fach){
  const [, , kauf, probe] = RART[a], W = X.D.wish, wunsch = (x, c) => ({id: x.id, n: x.n, b: x.b || "", y: x.y || "", typ: x.typ, zu: x.of, img: x.img, w: c}), rein = (L, x) => { if (!L.some(y => gleich(x, y))) L.push(x); };
  if (f === "hab") {
    const L = samm()[a].map(x => ({...x, eigen: true}));
    if (a === "par") X.D.lib.filter(x => x.cat === "parfum" && x.own === "Besitz").forEach(x => rein(L, {id: x.id, n: x.title, b: x.house || "", no: x.notes ? x.notes.split(/\s*[,;]\s*/).filter(Boolean) : [], r: x.rating ? [x.rating] : null}));
    [kauf, probe].forEach(c => X.wItems(c).forEach(x => { if (W.bought[x.id]) rein(L, wunsch(x, c)); }));
    return L.sort(ordne);
  }
  const hab = samm()[a];
  return X.wItems(f === "will" ? kauf : probe).filter(x => !W.bought[x.id] && !(f === "test" && /up|down/.test(W.st[x.id] || "")) && !hab.some(y => gleich({n: x.n, b: x.b || ""}, y))).map(x => wunsch(x, f === "will" ? kauf : probe)).sort(ordne);
}
const ordne = (x, y) => (x.b || "").localeCompare(y.b || "", "de") || x.n.localeCompare(y.n, "de", {numeric: true});

// ---------- Bild oder eigene Zeichnung ----------
const farbe = s => { let h = 7; for (const c of s) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };
function zeichne(x, a){
  const h = farbe(x.b + x.n), t = h % 360, k = X.esc, id = "rgf" + h.toString(36);
  if (a === "par") {
    const F = ["M34 66q0-8 8-8h36q8 0 8 8v64q0 8-8 8H42q-8 0-8-8z", "M60 56c24 0 34 18 34 42s-12 40-34 40-34-16-34-40 10-42 34-42z", "M44 58h32l14 16v56q0 8-8 8H38q-8 0-8-8V74z", "M40 58h40v72q0 8-8 8H48q-8 0-8-8z"][h >> 9 & 3];
    return `<svg viewBox="0 0 120 150" aria-hidden="true"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="hsl(${t} 60% 72%)"/><stop offset=".5" stop-color="hsl(${t} 55% 42%)"/><stop offset="1" stop-color="hsl(${(t + 30) % 360} 60% 22%)"/></linearGradient></defs><path d="${F}" fill="url(#${id})" stroke="hsl(${t} 60% 82%)" stroke-opacity=".6" stroke-width="1.5"/><path d="M44 70v52" stroke="#fff" stroke-opacity=".45" stroke-width="4" stroke-linecap="round"/><rect x="52" y="46" width="16" height="12" rx="2" fill="#b9c4d2"/><rect x="46" y="22" width="28" height="26" rx="5" fill="hsl(${t} 12% ${h >> 11 & 1 ? 20 : 74}%)" stroke="#fff" stroke-opacity=".25"/></svg>`;
  }
  const w = x.n.split(/\s+/), z = []; w.forEach(s => { const l = z[z.length - 1]; if (l !== undefined && (l + " " + s).length <= 11) z[z.length - 1] = l + " " + s; else z.push(s); });
  const zz = z.slice(0, 4), g = Math.min(15, 92 / Math.max(...zz.map(s => s.length)) * 1.7);
  return `<svg viewBox="0 0 120 150" aria-hidden="true"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="hsl(${t} 58% 46%)"/><stop offset="1" stop-color="hsl(${(t + 40) % 360} 62% 20%)"/></linearGradient></defs><path d="M12 32l6-6h92l-6 6z" fill="hsl(${t} 45% 60%)"/><path d="M104 32l6-6v106l-6 6z" fill="hsl(${t} 50% 14%)"/><rect x="12" y="32" width="92" height="106" rx="1.5" fill="url(#${id})"/><rect x="17" y="37" width="82" height="96" rx="2" fill="none" stroke="#ffe7b0" stroke-opacity=".45"/>${zz.map((s, i) => `<text x="58" y="${88 - (zz.length - 1) * g * .6 + i * g * 1.2}" text-anchor="middle" font-family="Rajdhani,sans-serif" font-weight="700" font-size="${g.toFixed(1)}" fill="#fff6dc">${k(s)}</text>`).join("")}</svg>`;
}
const bild = (x, a, gross) => x.img ? `<img src="./img/samml/${gross ? "g/" : ""}${String(x.img).padStart(3, "0")}.webp?b=1" alt="" width="${gross ? 640 : 280}" height="${gross ? 640 : 280}" loading="${gross ? "eager" : "lazy"}" decoding="async">` : zeichne(x, a);

// ---------- Raum ----------
export function auf(wohin){
  const [a, f] = String(wohin || "").split(":"); if (RART[a]) art = a; if (RFACH[f]) fach = f; else if (!stuecke(art, "hab").length && a) fach = "will";
  if (X.raum()) { if (!RFACH[f]) fach = "hab"; such = ""; neu = false; an = -1; zeichneRaum(); return; }
  such = ""; neu = false; an = -1; vor = document.activeElement;
  const R = $("#regal"); R.classList.add("on"); R.setAttribute("aria-hidden", "false"); document.documentElement.classList.add("regzu"); $("#regS").hidden = true;
  zeichneRaum(); $("#regW").scrollTop = 0; $("#regX").focus({preventScroll: true});
}
// Als Seite: Das Regal zieht in den Bereich wo ein, mit null wieder aus
export function hier(wo){
  const R = $("#regal"); if (!!wo === fest) return; fest = !!wo; an = -1; $("#regS").hidden = true; R.classList.toggle("hier", fest); R.classList.toggle("on", fest); R.setAttribute("aria-hidden", String(!fest));
  R.setAttribute("role", fest ? "region" : "dialog"); if (fest) R.removeAttribute("aria-modal"); else R.setAttribute("aria-modal", "true"); document.documentElement.classList.remove("regzu");
  if (!fest) { document.body.append(R); return; } wo.append(R); fach = "hab"; such = ""; neu = false; zeichneRaum();
}
export function zu(){ if (fest) { an = -1; $("#regS").hidden = true; return; } const R = $("#regal"); R.classList.remove("on"); R.setAttribute("aria-hidden", "true"); document.documentElement.classList.remove("regzu"); an = -1; if (vor && vor.isConnected) vor.focus({preventScroll: true}); }
function zeichneRaum(){
  $("#regT").innerHTML = Object.entries(RART).map(([k, [n, ic]]) => `<button type="button" class="regt${k === art ? " on" : ""}" data-rart="${k}" aria-pressed="${k === art}">${ic} ${n}</button>`).join("");
  $("#regFa").innerHTML = Object.entries(RFACH).map(([k, n]) => `<button type="button" class="regf${k === fach ? " on" : ""}" data-rfach="${k}" aria-pressed="${k === fach}">${n} <small>${stuecke(art, k).length}</small></button>`).join("");
  $("#regQ").value = such; $("#regQ").placeholder = art === "par" ? "🔍 Marke, Name oder Duftnote" : "🔍 Name des Spiels"; bretter();
}
function bretter(){
  const q = norm(such), alle = stuecke(); liste = q ? alle.filter(x => norm([x.b, x.n, x.zu, x.fa, ...(x.ko || []), ...(x.he || []), ...(x.ba || []), ...(x.no || [])].join(" ")).includes(q)) : alle;
  const e = X.esc;
  $("#regB").innerHTML = liste.map((x, i) => `<button type="button" class="regk" data-ri="${i}"><span class="regb">${bild(x, art)}</span><span class="regn"><b>${e(x.n)}</b><small>${e(x.b || x.typ || "")}${x.r ? ` <span class="gold">★ ${x.r[0]}</span>` : ""}</small></span></button>`).join("") || `<p class="regl">${q ? "Nichts gefunden." : fach === "hab" && !samm()[art].length ? `Hier steht noch nichts. Lies deine Sammlungsdatei einmal ein, dann stehen alle deine Stücke mit Bild im Regal, auf jedem Gerät.<br><button type="button" class="btn main" data-rdatei="1">📂 Sammlungsdatei auswählen</button>` : RLEER[fach]}</p>`;
  $("#regU").innerHTML = fach !== "hab" ? `<p class="pnote">Preise, Sparziele und Käufe stehen weiter in der Wunschliste. Was du kaufst, wandert von selbst nach „Habe ich“.</p>`
    : `${neu ? `<form id="regN" autocomplete="off">${art === "par" ? `<input class="in" name="b" placeholder="Marke" aria-label="Marke" maxlength="80">` : ""}<input class="in" name="n" placeholder="${art === "par" ? "Name des Dufts" : "Name des Spiels"}" aria-label="Name" maxlength="120" required><button class="btn main" type="submit">Ins Regal</button></form>` : ""}
      <div class="regu"><button type="button" class="btn sm" data-rneu="1">${neu ? "Abbrechen" : "＋ Neues Stück"}</button><button type="button" class="btn sm" data-rdatei="1">📂 Sammlung aus Datei ergänzen</button></div>`;
}

// ---------- Vorstellung eines Stücks ----------
const und = L => L.length > 1 ? L.slice(0, -1).join(", ") + " und " + L[L.length - 1] : L[0] || "";
// Kurztext aus den eigenen Angaben, nichts dazuerfunden
function satz(x){ const a = (x.ko || []).slice(0, 2), h = (x.he || []).slice(0, 2), b = (x.ba || []).slice(0, 2); if (!a.length || !b.length) return ""; return `Öffnet mit ${und(a)}${h.length ? `, zeigt im Herzen ${und(h)}` : ""} und klingt auf ${und(b)} aus.`; }
const bis = s => String(s).replace(/\s*[-–]\s*/g, " bis ");
const pille = (L, z) => L.map((n, i) => `<span class="regp" style="--i:${z + i}">${X.esc(n)}</span>`).join("");
function pyramide(x){
  const E = [["Kopf", "die ersten Minuten", x.ko], ["Herz", "die Stunden danach", x.he], ["Basis", "bleibt auf der Haut", x.ba]].filter(z => (z[2] || []).length);
  if (!E.length) return (x.no || []).length ? `<div class="regpy"><div class="regst" style="--s:0;--b:100%"><h4>Duftnoten</h4><div>${pille(x.no, 2)}</div></div></div>` : `<p class="pnote">Duftnoten folgen.</p>`;
  let z = 2; return `<div class="regpy">${E.map(([n, t, L], i) => { const h = `<div class="regst" style="--s:${i};--b:${[72, 86, 100][3 - E.length + i]}%"><h4>${n} <small>${t}</small></h4><div>${pille(L, z)}</div></div>`; z += L.length; return h; }).join("")}</div>`;
}
function inhalt(x){
  const e = X.esc, wert = x.r ? `<div class="regw">${["Duft", "Haltbarkeit", "Ausstrahlung"].slice(0, x.r.length).map((n, i) => `<span><b>${x.r[i]}</b><small>${n}</small></span>`).join("")}</div>` : "";
  const fam = art === "spi" ? stuecke("spi", "hab").filter(y => y.id !== x.id && (y.zu === x.n || x.zu && (y.n === x.zu || y.zu === x.zu))) : [];
  const fakt = art === "spi" ? [x.sp && ["👥", bis(x.sp) + " Personen"], x.da && ["⏳", bis(x.da) + " Minuten"], x.typ && ["🧩", x.typ]].filter(Boolean) : [x.y && ["📅", x.y], x.fa && ["🌿", x.fa]].filter(Boolean);
  const preis = x.w ? X.preis(x.id) : "";
  return `<div class="regv"><i class="reglicht"></i>${bild(x, art, true)}</div>
    <div class="regi"><p class="regm">${e(x.b || (x.zu ? "Gehört zu " + x.zu : ""))}</p><h3 id="regH">${e(x.n)}</h3>
    ${fakt.length ? `<div class="regfk">${fakt.map(([i, t]) => `<span>${i} ${e(t)}</span>`).join("")}</div>` : ""}${wert}
    ${x.k || art === "par" && satz(x) ? `<p class="regtx">${e(x.k || satz(x))}</p>` : art === "spi" && !x.k ? `<p class="pnote">Kurztext folgt.</p>` : ""}
    ${art === "par" ? pyramide(x) : ""}
    ${fam.length ? `<h4 class="regzh">Steht auch im Regal</h4><div class="regz">${fam.map(y => `<button type="button" class="regzk" data-rzu="${e(y.id)}">${bild(y, "spi")}<span>${e(y.n)}</span></button>`).join("")}</div>` : ""}
    ${preis ? `<p class="regpr">${preis}</p>` : ""}
    <div class="regu">${x.w && !X.D.wish.bought[x.id] ? `<button type="button" class="btn sm" data-rwunsch="${e(x.id)}">Zur Wunschliste</button>` : ""}${x.eigen ? `<button type="button" class="btn sm" data-rweg="${e(x.id)}">Aus dem Regal nehmen</button>` : ""}</div>
    ${x.ko || x.no && x.eigen ? `<p class="pnote">Noten aus einer Websuche, nicht einzeln geprüft. Bild gezeichnet, nicht das Original.</p>` : x.img ? `<p class="pnote">Bild gezeichnet, nicht das Original.</p>` : ""}</div>`;
}
function stueck(i, von){
  const x = liste[i]; if (!x) return; an = i;
  const B = $("#regS"), K = $("#regSk"), war = !B.hidden; B.hidden = false; K.innerHTML = inhalt(x); K.scrollTop = 0; B.classList.remove("zeig"); void B.offsetWidth; B.classList.add("zeig");
  $("#regL").disabled = i <= 0; $("#regR").disabled = i >= liste.length - 1; $("#regWeg").textContent = `${i + 1} von ${liste.length}`;
  // Das Stück fliegt von seinem Platz im Regal in die Mitte
  const z = K.querySelector(".regv > img,.regv > svg");
  if (z && z.animate && !ruhig()) {
    if (von && !war) { const a = von.getBoundingClientRect(), b = z.getBoundingClientRect(); if (b.width) z.animate([{transform: `translate(${a.left + a.width / 2 - b.left - b.width / 2}px,${a.top + a.height / 2 - b.top - b.height / 2}px) scale(${a.width / b.width})`}, {transform: "translateY(-10px) scale(1.06)", offset: .72}, {transform: "none"}], {duration: 720, easing: "cubic-bezier(.2,.8,.25,1)"}); }
    else z.animate([{opacity: 0, transform: `translateX(${war && von === -1 ? -60 : 60}px) scale(.92)`}, {opacity: 1, transform: "none"}], {duration: 380, easing: "ease-out"});
  }
  if (!war) $("#regZ").focus({preventScroll: true});
}
function stueckZu(){ const i = an; an = -1; $("#regS").hidden = true; const k = $(`#regB [data-ri="${i}"]`); if (k) { k.scrollIntoView({block: "nearest"}); k.focus({preventScroll: true}); } }
function weiter(d){ if (liste[an + d]) stueck(an + d, d); }

function klick(e){
  const t = e.target.closest("button"); if (e.target.id === "regS") return stueckZu(); if (!t) return; const d = t.dataset;
  if (t.id === "regX") zu(); else if (t.id === "regZ") stueckZu(); else if (t.id === "regL") weiter(-1); else if (t.id === "regR") weiter(1);
  else if (d.rart) { art = d.rart; such = ""; neu = false; zeichneRaum(); $("#regW").scrollTop = 0; } else if (d.rfach) { fach = d.rfach; such = ""; neu = false; zeichneRaum(); $("#regW").scrollTop = 0; }
  else if (d.ri) stueck(+d.ri, t.querySelector("img,svg"));
  else if (d.rzu) { let i = liste.findIndex(x => x.id === d.rzu); if (i < 0) { fach = "hab"; such = ""; zeichneRaum(); i = liste.findIndex(x => x.id === d.rzu); } stueck(i, 1); }
  else if (d.rneu) { neu = !neu; bretter(); if (neu) $("#regN input").focus(); }
  else if (d.rdatei) $("#regF").click();
  else if (d.rwunsch) { const id = d.rwunsch; zu(); X.zumWunsch(id); }
  else if (d.rweg) { const x = samm()[art].find(y => y.id === d.rweg); if (!x) return; const snap = JSON.stringify(X.D); X.D.samm = {...samm(), [art]: samm()[art].filter(y => y !== x)}; X.save(null); stueckZu(); zeichneRaum(); X.offerUndo(`Aus dem Regal genommen: ${x.n}`, snap); }
}
export const istAuf = () => $("#regal").classList.contains("on");
export function frisch(){ if (istAuf() && an < 0 && !neu && document.activeElement !== $("#regQ")) zeichneRaum(); } // nach dem Speichern, dem Rückgängig oder einer Änderung vom anderen Gerät
function dazu(f){
  const n = f.n.value.trim(), b = f.b ? f.b.value.trim() : ""; if (!n) return;
  if (stuecke(art, "hab").some(y => gleich({n, b}, y))) { X.toast("Steht schon im Regal."); return; }
  X.D.samm = {...samm(), [art]: [...samm()[art], {id: X.uid(), n, b}]}; neu = false; X.save("Steht im Regal: " + n); zeichneRaum();
}
// ---------- Einlesen: ergänzt nur, ersetzt und löscht nichts ----------
const kurz = (v, n) => String(v ?? "").trim().slice(0, n), reihe = v => Array.isArray(v) ? v.slice(0, 30).map(s => kurz(s, 60)).filter(Boolean) : undefined;
export function pruefe(j){
  if (!j || j.art !== "sammlung" || !Array.isArray(j.par) || !Array.isArray(j.spi)) return null;
  const T = (L, a) => L.slice(0, 1000).filter(x => x && typeof x === "object" && kurz(x.n, 120)).map(x => { const o = {id: kurz(x.id, 40) || X.uid(), n: kurz(x.n, 120), b: kurz(x.b, 80)}; const img = Math.floor(+x.img); if (img > 0 && img < 1000) o.img = img;
    if (a === "par") { ["ko", "he", "ba", "no"].forEach(k => { const r = reihe(x[k]); if (r && r.length) o[k] = r; }); if (x.y) o.y = kurz(x.y, 10); if (x.fa) o.fa = kurz(x.fa, 60); if (Array.isArray(x.r)) { const r = x.r.slice(0, 3).map(Number).filter(v => v > 0 && v <= 10); if (r.length) o.r = r; } }
    else ["typ", "zu", "sp", "da"].forEach(k => { if (x[k]) o[k] = kurz(x[k], 120); });
    if (x.k) o.k = kurz(x.k, 600); return o; });
  return {par: T(j.par, "par"), spi: T(j.spi, "spi")};
}
export function ergaenze(alt, dazu){
  let neuN = 0, mehr = 0; const eins = (A, N) => { const L = A.map(x => ({...x})); N.forEach(x => { const y = L.find(z => z.id === x.id || gleich(z, x)); if (!y) { L.push(x); neuN++; return; } let g = 0; Object.keys(x).forEach(k => { if (x[k] !== "" && (y[k] === undefined || y[k] === "")) { y[k] = x[k]; g = 1; } }); mehr += g; }); return L; };
  return {samm: {...alt, par: eins(alt.par, dazu.par), spi: eins(alt.spi, dazu.spi)}, neu: neuN, mehr};
}
async function datei(f){
  if (X.state.preview) { X.toast("In der Vorschau nicht möglich."); return; }
  try {
    const p = pruefe(JSON.parse(await f.text())); if (!p) { X.toast("Das ist keine Sammlungs-Datei."); return; }
    const r = ergaenze(samm(), p); if (!r.neu && !r.mehr) { X.toast("Alles steht schon im Regal."); return; }
    const snap = JSON.stringify(X.D); X.D.samm = r.samm; X.save(null); zeichneRaum(); X.offerUndo(`Im Regal: ${r.neu} neu${r.mehr ? `, ${r.mehr} ergänzt` : ""}`, snap);
  } catch (err) { X.toast("Datei nicht lesbar: " + err.message); }
}
