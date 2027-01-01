// Basis (isometrisches Dorf). Übernommen aus dem Artefakt „System Statusfenster“ (Basis v3).
import { WEIT, ZEIT, KOMMT, JE, BILDER, abLevel, zeitVon, ansicht, abzeichen, bild, bildUrl, hoeheVon, FEUER, DORFMASS, LOOK, WELT, lookNr, aussehen } from "./dorf.js?v=145";
import { denkBild, DENKNAME, stufenBild } from "./begleiter.js?v=145";
import { skinFilter } from "./extras.js?v=145";
import { RCOL, RSTUFE } from "./rar.js?v=145";
// Ring unter den Füßen in der Farbe der Seltenheit, je seltener, desto mehr Licht
const leuteRing = s => { const n = RSTUFE.indexOf(s), c = RCOL[s]; return `<g pointer-events="none"><ellipse cx="0" cy="1" rx="${12 + n}" ry="${5.4 + n * .5}" fill="${c}" fill-opacity="${(.16 + n * .07).toFixed(2)}" stroke="${c}" stroke-width="${(1.6 + n * .2).toFixed(1)}"/>${n > 2 ? `<ellipse class="flick" cx="0" cy="1" rx="${17 + n}" ry="${7.5 + n * .5}" fill="none" stroke="${c}" stroke-width="1" stroke-dasharray="4 5"/>` : ""}${n > 3 ? [-9, 0, 9].map((x, i) => `<circle class="flick" style="animation-delay:${i * .3}s" cx="${x}" cy="${-30 - i % 2 * 9}" r="1.7" fill="${c}"/>`).join("") : ""}</g>`; };
import { BUILD, imJahr, FARBEN, STERNLOS, sterneAus, farbeVon, sternName, sternTeile, umlandZiel, rekord, wimpel } from "./stand.js?v=145";
let ctx = null;
let state, find, num, blocks, season, esc, $, deko = [], bskin = "", coc = null, kino = null, pet = "", denk = [], ex = {s: {}, k: {}, w: {}, b: []};
const use = c => { ctx = c; ({state, find, num, blocks, season, esc, $} = c); deko = c.deko || []; bskin = c.bskin || ""; coc = c.coc || null; kino = c.kino || null; pet = c.pet || ""; denk = c.denk || []; ex = c.ex || {s: {}, k: {}, w: {}, b: []}; };
// Namensschild und Zähler für Kino und Kriegsfestung: liegen über Bäumen und Mauern, damit sie immer lesbar sind
function tags(x, y, name, L, cls, aria){
  const P = L.filter(p => p[0]).map(([t, col]) => ({t, col, w: 24 + [...t].length * 12})), W = P.reduce((a, p) => a + p.w + 6, -6); let cx = x - W / 2;
  const nw = name.length * 9.2 + 24;
  return `<g class="${cls}" style="cursor:pointer" aria-hidden="true">${P.map(p => { const o = `<rect x="${cx}" y="${y + 26}" width="${p.w}" height="32" rx="16" fill="${p.col}" stroke="#fff" stroke-width="2"/><text x="${cx + p.w / 2}" y="${y + 49}" text-anchor="middle" font-size="21" font-weight="700" fill="#fff" font-family="Rajdhani,sans-serif">${p.t}</text>`; cx += p.w + 6; return o; }).join("")}<g transform="translate(${x} ${y + (P.length ? 76 : 44)})"><rect x="${-nw / 2}" y="-14" width="${nw}" height="26" rx="13" fill="#0d1a2ee6" stroke="#5a6b80" stroke-width="1.5"/><text y="5" text-anchor="middle" class="pl">${name}</text></g></g>`;
}
// Kino: öffnet die Kino-Leiste der Bibliothek; gelb = neue Kinostarts zum Durchsehen, grün = Filme deiner Liste laufen gerade
function kinoHouse(x, y, c){
  return `<g class="kinob" role="button" tabindex="0" aria-label="Kino: neue Filme ansehen" style="cursor:pointer">
    <ellipse cx="${x+4}" cy="${y+6}" rx="58" ry="24" fill="#00000055"/>
    <path d="M${x-48},${y} L${x},${y+24} L${x+48},${y} L${x},${y-24} Z" fill="#3a2a3e"/>
    <path d="M${x-44},${y-4} L${x-44},${y-50} L${x},${y-28} L${x},${y+18} Z" fill="#7a2a3a"/><path d="M${x+44},${y-4} L${x+44},${y-50} L${x},${y-28} L${x},${y+18} Z" fill="#5a1d2b"/>
    <path d="M${x-44},${y-50} L${x},${y-72} L${x+44},${y-50} L${x},${y-28} Z" fill="#2a1a22"/>
    <path d="M${x-40},${y-46} L${x-2},${y-27} L${x-2},${y-12} L${x-40},${y-31} Z" fill="#ffd166"/><text x="${x-21}" y="${y-26}" text-anchor="middle" font-size="11" font-weight="700" fill="#7a2a3a" font-family="Rajdhani,sans-serif" transform="skewY(26.5) translate(0,${-(x-21)*0.5})">KINO</text>
    ${[0,1,2,3,4].map(k => `<circle class="flick" cx="${x-38+k*8}" cy="${y-49+k*4}" r="1.8" fill="#fff6c8"/>`).join("")}
    <rect x="${x+12}" y="${y-18}" width="16" height="20" rx="2" fill="#1d1013" transform="skewY(-26.5) translate(0,${(x+20)*0.5})"/>
    <path d="M${x-30},${y+2} l6,-14 h10 l6,14 Z" fill="#fff" stroke="#c0392b" stroke-width="1.5"/><circle cx="${x-25}" cy="${y-14}" r="4" fill="#fff6c8"/><circle cx="${x-19}" cy="${y-15}" r="4" fill="#fff6c8"/><circle cx="${x-22}" cy="${y-18}" r="4" fill="#fff6c8"/>
  </g>`;
}
// Kriegsfestung: öffnet die Clash-Zentrale, Abzeichen = freie Timer + offene Angriffe, leuchtet bei Kampf-/CWL-Tag oder wenn etwas frei ist
function cocFort(x, y, c){
  const n = c.n || 0, hot = c.hot;
  return `<g class="cocb" role="button" tabindex="0" aria-label="Kriegsfestung: Clash-Zentrale öffnen${n ? ", " + n + " offen" : ""}" style="cursor:pointer">
    <ellipse cx="${x+4}" cy="${y+6}" rx="58" ry="24" fill="#00000055"/>
    ${hot ? `<ellipse class="gl2" cx="${x}" cy="${y-20}" rx="80" ry="60" fill="#ff5a3c22" pointer-events="none"/>` : ""}
    <path d="M${x-46},${y} L${x},${y+22} L${x+46},${y} L${x},${y-22} Z" fill="#4a4f57"/>
    <path d="M${x-40},${y-6} L${x-40},${y-58} L${x},${y-40} L${x},${y+16} Z" fill="#5b616b"/><path d="M${x+40},${y-6} L${x+40},${y-58} L${x},${y-40} L${x},${y+16} Z" fill="#3d424a"/>
    ${[-40,-26,-12].map(dx => `<rect x="${x+dx-1}" y="${y-68 - (dx+40)*0.45}" width="9" height="11" fill="#6b717b"/>`).join("")}${[4,18,32].map(dx => `<rect x="${x+dx-1}" y="${y-62 + (dx-4)*0.45 - 14}" width="9" height="11" fill="#4a4f57"/>`).join("")}
    <rect x="${x-8}" y="${y-22}" width="16" height="26" rx="8" fill="#1d1f24"/>
    <rect x="${x-2}" y="${y-110}" width="4" height="62" fill="#3a2a1a"/>
    <path class="flag" d="M${x+2},${y-108} q16,5 30,0 l-5,10 l5,10 q-14,5 -30,0 Z" fill="#c0392b" stroke="#5a1a12" stroke-width="1"/>
    <path d="M${x+9},${y-101} l14,10 M${x+23},${y-101} l-14,10" stroke="#ffd166" stroke-width="2.4" stroke-linecap="round"/>
  </g>`;
}
// Deko aus Shop und Lootboxen: feste Plätze an den Wegrändern, in Kaufreihenfolge belegt (Rasterkoordinaten i, j). Seit v127 zuerst die acht Plätze auf den freien Feldern (1,3) bis (3,3), zwischen den hohen Häusern war vieles verdeckt
const DEKO_SPOTS = [[1.05,2.9],[2.1,2.85],[0.75,3.3],[1.8,3.25],[2.85,3.2],[3.2,2.85],[1.4,3.3],[2.35,3.3],[1.68,1.32],[1.32,1.68],[1.68,0.2],[0.2,1.68],[1.32,2.8],[2.8,1.32],[1.68,3.3],[3.3,1.68],[0.68,0.32],[0.32,0.68],[2.68,2.3],[2.32,3.2],[1.32,0.6],[0.6,1.32],[1.68,2.4],[2.4,1.68]];
function dekoSprite(n, x, y){
  const sh = (rx, ry) => `<ellipse cx="${x+3}" cy="${y+2}" rx="${rx}" ry="${ry}" fill="#00000050"/>`;
  if (/Laterne/.test(n)) return sh(7,3) + `<rect x="${x-1.5}" y="${y-30}" width="3" height="30" fill="#2a2a2a"/><rect x="${x-6}" y="${y-40}" width="12" height="11" rx="2" fill="#3a3a3a"/><rect x="${x-4}" y="${y-38}" width="8" height="7" fill="#ffd27a" class="flick"/><circle cx="${x}" cy="${y-34}" r="16" fill="url(#lamp)" pointer-events="none"/>`;
  if (/Blumenbeet/.test(n)) return `<ellipse cx="${x}" cy="${y}" rx="20" ry="9" fill="#6e4c2e"/><ellipse cx="${x}" cy="${y-1}" rx="17" ry="7" fill="#4f3420"/>` + [[-10,-3,"#ff8fa3"],[-4,1,"#ffd166"],[3,-4,"#ffffff"],[9,0,"#b18cff"],[0,-1,"#ff5a5a"],[-8,2,"#ffd166"],[12,-3,"#ff8fa3"]].map(([dx,dy,c]) => `<circle cx="${x+dx}" cy="${y+dy-3}" r="3" fill="${c}"/><circle cx="${x+dx}" cy="${y+dy-3}" r="1" fill="#7a4a10"/>`).join("");
  if (/Banner/.test(n)) return sh(6,3) + `<rect x="${x-1.5}" y="${y-52}" width="3" height="52" fill="#6b4226"/><circle cx="${x}" cy="${y-53}" r="3" fill="#e0b03a"/><path class="flag" d="M${x+1.5},${y-50} q12,4 24,0 l-4,9 l4,9 q-12,4 -24,0 Z" fill="#2f6fd0" stroke="#0d2a5a" stroke-width="1"/><path d="M${x+8},${y-44} l5,4 l5,-4 l-2,7 h-6 Z" fill="#ffd166"/>`;
  if (/Kirschbaum/.test(n)) return sh(16,7) + `<rect x="${x-3}" y="${y-16}" width="6" height="18" rx="2" fill="#5a3324"/><circle cx="${x}" cy="${y-28}" r="16" fill="#f29bb8"/><circle cx="${x-10}" cy="${y-33}" r="11" fill="#f7b7cb"/><circle cx="${x+9}" cy="${y-38}" r="11" fill="#f7b7cb"/><circle cx="${x-2}" cy="${y-42}" r="7" fill="#ffd6e2"/>` + [[-14,-6],[10,-2],[2,4]].map(([dx,dy]) => `<ellipse cx="${x+dx}" cy="${y+dy}" rx="2" ry="1.2" fill="#f7b7cb"/>`).join("");
  if (/Statue/.test(n)) return sh(14,6) + `<rect x="${x-12}" y="${y-10}" width="24" height="12" fill="#8b949e"/><rect x="${x-12}" y="${y-12}" width="24" height="3" fill="#b9c1ca"/><g class="gl2"><path d="M${x-5},${y-12} l-2,-20 l3,-8 h8 l3,8 l-2,20 Z" fill="#1d2a3a"/><circle cx="${x}" cy="${y-45}" r="5" fill="#1d2a3a"/><path d="M${x+6},${y-38} l10,-14" stroke="#7fdcff" stroke-width="2.5"/><circle cx="${x}" cy="${y-30}" r="18" fill="#7fdcff22"/></g>`;
  return sh(6,3) + `<circle cx="${x}" cy="${y-8}" r="7" fill="#e0b03a"/>`;
}

// Deko in 3D (img/dinge/dk_*.webp): Bild 4,2 Einheiten breit, Bodenmitte bei 76,9 % der Höhe
const DKB = [[/Laterne/, "laterne", 76], [/Blumenbeet/, "beet", 66], [/Banner/, "banner", 82], [/Kirschbaum/, "kirschbaum", 92], [/Statue/, "statue", 82], [/Totempfahl/, "totem", 104], [/Stoßzahn-Tor/, "tor", 98], [/Kriegstrommeln/, "trommeln", 78], [/Steinkreis/, "steinkreis", 92], [/Fellgestell/, "fellgestell", 84], [/Wappenfahnen/, "fahnen", 88], [/Rosentor/, "rosentor", 92], [/Ritterstatue/, "ritter", 100], [/Turnierzelt/, "zelt", 100], [/Katapult/, "katapult", 100], [/Uhrensäule/, "uhr", 96], [/Dampfkessel/, "kessel", 88], [/Blechwächter/, "waechter", 98], [/Luftschiff/, "luftschiff", 116], [/Dampflok/, "lok", 106], [/Neonpalme/, "palme", 100], [/Spielautomat/, "automat", 92], [/Roboterhund/, "robohund", 96], [/Hologramm-Wal/, "holowal", 104], [/Schwebetaxi/, "taxi", 104], [/Schattenfeuer/, "schattenfeuer", 92], [/Obsidiansplitter/, "splitter", 92], [/Nachtbaum/, "nachtbaum", 104], [/Klingenwächter/, "klingenwaechter", 104], [/Schattenportal/, "portal", 108]];
const dekoBild = (n, x, y) => { const d = DKB.find(([r]) => r.test(n)); return d ? `<image href="img/dinge/dk_${d[1]}.webp?b=1" x="${(x - d[2] / 2).toFixed(1)}" y="${(y - .769 * d[2]).toFixed(1)}" width="${d[2]}" height="${d[2]}"/>` : dekoSprite(n, x, y); };

const TW = 272.5, TH = 136.25, OX = 600, OY = 265.6; // 6,7 Baueinheiten Abstand (vorher 5,9)
const P = (i, j) => [(i - j) * TW / 2 + OX, (i + j) * TH / 2 + OY];
const pts = a => a.map(p => p.map(v => Math.round(v * 10) / 10).join(",")).join(" ");
const poly = (a, f, extra) => `<polygon points="${pts(a)}" fill="${f}" ${extra || ""}/>`;
const line = (p, q, c, w) => `<line x1="${p[0].toFixed(1)}" y1="${p[1].toFixed(1)}" x2="${q[0].toFixed(1)}" y2="${q[1].toFixed(1)}" stroke="${c}" stroke-width="${w||1.5}"/>`;

const MAT = [
  {n:"Wildnis", from:1, wall:["#9a6a40","#6a4226","#7f5431"], trim:"#3f2716", base:null, line:"#2a180c66", roof:["#8e3626","#b04a34"]},
  {n:"Königreich", from:4, wall:["#a9aeb6","#6b717a","#868c95"], trim:"#454a52", base:["#6b7079","#464b53","#575c65"], line:"#3a3f4766", roof:["#2f4f7a","#3d6598"]},
  {n:"Maschinenzeit", from:7, wall:["#f1e9d6","#b5aa90","#d6ccb2"], trim:"#c9982f", base:["#a89d84","#7d735e","#938973"], line:"#8a7f6644", roof:["#c18f26","#e6b84a"]},
  {n:"Neonstadt", from:10, wall:["#5279b5","#26406b","#3a5c90"], trim:"#7fdcff", base:["#22385c","#15253f","#1c2f4e"], line:"#9fe8ff44", roof:["#35a4ff","#8fe2ff"]},
  {n:"Schattenreich", from:13, wall:["#4a3768","#231735","#34254c"], trim:"#c084ff", base:["#20162e","#130d1c","#1a1226"], line:"#c084ff44", roof:["#6b3fa0","#9a63de"]}
];
const tierOf = L => { let t = 0; MAT.forEach((m, k) => { if (L >= m.from) t = k; }); return t; };

const fL = (x,y,a,b) => (u,v) => [x - a + a*u, y + b*u - v];
const fR = (x,y,a,b) => (u,v) => [x + a*u, y + b - b*u - v];
const quad = (f,u0,v0,u1,v1,c,ex) => poly([f(u0,v0), f(u1,v0), f(u1,v1), f(u0,v1)], c, ex);

function shadow(x,y,a,b){ return `<ellipse cx="${x+8}" cy="${y+6}" rx="${a*1.2}" ry="${b*1.2}" fill="#00000066"/>`; }
function walls(x,y,a,b,h,m){
  const [t,l,r] = m.wall;
  let s = poly([[x-a,y],[x,y+b],[x,y+b-h],[x-a,y-h]], l) + poly([[x,y+b],[x+a,y],[x+a,y-h],[x,y+b-h]], r) + poly([[x,y-b-h],[x+a,y-h],[x,y+b-h],[x-a,y-h]], t) + poly([[x-a,y],[x,y+b],[x,y+b-h],[x-a,y-h]], "url(#shade)") + poly([[x,y+b],[x+a,y],[x+a,y-h],[x,y+b-h]], "url(#shade)");
  const n = Math.max(2, Math.floor(h / 11)), L = fL(x,y,a,b), R = fR(x,y,a,b);
  for (let k = 1; k < n; k++){ const v = k * h / n; s += line(L(0,v), L(1,v), m.line, 1.2) + line(R(0,v), R(1,v), m.line, 1.2); }
  s += line([x,y+b],[x,y+b-h],"#ffffff30",2) + line([x-a,y-h],[x,y+b-h],"#ffffff40",1.5) + line([x,y+b-h],[x+a,y-h],"#ffffff25",1.5);
  return s;
}
function plinth(x,y,a,b,m,ph){ if (!m.base) return ""; return walls(x,y,a+8,b+4,ph,{wall:m.base,line:"#00000000"}); }
function windows(x,y,a,b,h,m,L,n){
  const R = fR(x,y,a,b), rows = h > 70 ? 2 : 1; let s = "";
  for (let rw = 0; rw < rows; rw++) for (let k = 0; k < n; k++){
    const u0 = 0.14 + k * (0.76 / n), u1 = u0 + 0.5 / n, v0 = h * (rows === 2 ? (rw ? 0.56 : 0.22) : 0.34), v1 = v0 + Math.min(18, h * 0.22);
    const lit = (k + rw + L) % 3 !== 0;
    s += quad(R,u0-0.02,v0-2,u1+0.02,v1+2,m.trim) + quad(R,u0,v0,u1,v1, lit ? "#ffd27a" : "#16263d");
    if (m.from >= 10) s += poly([R(u0-0.02,v1+2), R(u1+0.02,v1+2), R((u0+u1)/2, v1+9)], m.trim);
  }
  return s;
}
function door(x,y,a,b,h,m,w){
  const Lf = fL(x,y,a,b), u0 = 0.5 - (w||0.12), u1 = 0.5 + (w||0.12), v1 = Math.min(30, h*0.42);
  return quad(Lf,u0-0.03,0,u1+0.03,v1+3,m.trim) + quad(Lf,u0,0,u1,v1,"#2a1a10") + poly([Lf(u0-0.03,v1+3),Lf(u1+0.03,v1+3),Lf(0.5,v1+11)], m.trim) + line(Lf(0.5,0),Lf(0.5,v1),"#00000055",1.5);
}
function roofHip(x,y,a,b,h,rh,c,eave){
  const e = eave || 1.14, A = a*e, B = b*e, ap = [x, y - h - rh];
  const lp = [x-A, y-h], fp = [x, y+B-h], rp = [x+A, y-h];
  let s = poly([lp, fp, ap], c[0]) + poly([fp, rp, ap], c[1]);
  for (const t of [0.33, 0.66]){
    const m1 = (p) => [p[0] + (ap[0]-p[0])*t, p[1] + (ap[1]-p[1])*t];
    s += line(m1(lp), m1(fp), "#00000035", 1.5) + line(m1(fp), m1(rp), "#00000030", 1.5);
  }
  return s + line(fp, ap, "#ffffff55", 2) + line(lp, fp, "#00000055", 2) + line(fp, rp, "#00000044", 2);
}
function cone(x,y,r,h,c){ return `<path d="M${x-r},${y} L${x},${y-h} L${x},${y+r*0.5} Z" fill="${c[0]}"/><path d="M${x},${y+r*0.5} L${x},${y-h} L${x+r},${y} Z" fill="${c[1]}"/>`; }
function cylinder(x,y,rx,ry,h,c){ return `<path d="M${x-rx},${y} A${rx},${ry} 0 0 0 ${x+rx},${y} L${x+rx},${y-h} A${rx},${ry} 0 0 1 ${x-rx},${y-h} Z" fill="${c[1]}"/><path d="M${x},${y+ry} A${rx},${ry} 0 0 0 ${x+rx},${y} L${x+rx},${y-h} A${rx},${ry} 0 0 1 ${x},${y+ry-h} Z" fill="${c[2]}"/><ellipse cx="${x}" cy="${y-h}" rx="${rx}" ry="${ry}" fill="${c[0]}"/>`; }
function tower(x,y,r,h,m,rc){ return cylinder(x,y,r,r*0.5,h,m.wall) + `<rect x="${x+r*0.2}" y="${y-h*0.6}" width="4" height="10" fill="#16263d"/>` + cone(x,y-h,r+4,r*2.4,rc); }
function dome(x,y,rx,c,trim){ return `<path d="M${x-rx},${y} A${rx},${rx*0.95} 0 0 1 ${x+rx},${y} Z" fill="${c[0]}"/><path d="M${x},${y-rx*0.95} A${rx},${rx*0.95} 0 0 1 ${x+rx},${y} L${x},${y} Z" fill="${c[1]}"/><path d="M${x-rx*0.6},${y-rx*0.4} A${rx*0.7},${rx*0.6} 0 0 1 ${x-rx*0.1},${y-rx*0.85}" stroke="#ffffff88" stroke-width="3" fill="none"/>` + line([x,y-rx*0.95],[x,y-rx*0.95-16],trim,3) + `<circle cx="${x}" cy="${y-rx*0.95-18}" r="4" fill="${trim}"/>`; }
function columns(x,y,a,b,h,n,c){ const R = fR(x,y,a,b+6); let s = ""; for (let k = 0; k < n; k++){ const u = 0.1 + k*(0.8/(n-1)); s += quad(R,u,0,u+0.045,h*0.82,c) + quad(R,u-0.015,h*0.82,u+0.06,h*0.88,c); } return s; }
function banner(x,y,c,t){ return line([x,y],[x,y-34],"#d8e4f0",2.5) + `<path class="wave" d="M${x},${y-32} l16,4 l0,22 l-8,-5 l-8,5 Z" fill="${c}"/>` + (t ? `<circle cx="${x+8}" cy="${y-20}" r="3" fill="${t}"/>` : ""); }
function torch(x,y){ return line([x,y],[x,y-18],"#4a2e1a",3) + `<ellipse class="flick" cx="${x}" cy="${y-22}" rx="4" ry="7" fill="#ffb347"/><circle cx="${x}" cy="${y-21}" r="2" fill="#fff1c2"/>`; }
const rauch = (x, y) => [0,2.2].map(d => `<circle class="smoke fein" style="animation-delay:${d}s" cx="${x}" cy="${y}" r="8" fill="url(#dunst)"/>`).join("");
function smoke(x,y){ return [0,1.3,2.6].map(d => `<circle class="smoke" style="animation-delay:${d}s" cx="${x}" cy="${y}" r="6" fill="#c8d6e8"/>`).join(""); }
function flag(x,y,c){ return line([x,y],[x,y-38],"#d8e4f0",2.5) + `<path class="wave" d="M${x},${y-38} l24,6 l-24,8 Z" fill="${c}"/>`; }

const DRAW = {
  rathaus:(x,y,L)=>{ const m = MAT[tierOf(L)], ph = m.base ? 10 : 0, y0 = y - ph, a = 80, b = 40, h = 52 + Math.min(L,25)*1.5;
    let s = shadow(x,y,a,b) + plinth(x,y,a,b,m,ph) + walls(x,y0,a,b,h,m) + windows(x,y0,a,b,h,m,L,3) + door(x,y0,a,b,h,m,0.14);
    s += roofHip(x,y0,a,b,h,44,m.roof);
    s += tower(x-a,y0,15,h+14,m,m.roof) + tower(x+a,y0,15,h+14,m,m.roof);
    if (L >= 5) s += flag(x,y0-h-44,"#7fdcff");
    if (m.from >= 10){ const R = fR(x,y0,a,b); const p1 = R(0.3,h*0.95), p2 = R(0.7,h*0.95); s += banner(p1[0],p1[1]+30,"#c9982f","#fff1c2") + banner(p2[0],p2[1]+30,"#c9982f","#fff1c2"); }
    if (m.base){ const Lf = fL(x,y0,a,b); const d1 = Lf(0.3,0), d2 = Lf(0.7,0); s += torch(d1[0],d1[1]) + torch(d2[0],d2[1]); }
    return s; },
  bib:(x,y,L)=>{ const m = MAT[tierOf(L)], ph = m.base ? 8 : 0, y0 = y - ph, a = 64, b = 32, h = 40 + Math.min(L,25)*1.3;
    let s = shadow(x,y,a,b) + plinth(x,y,a,b,m,ph) + walls(x,y0,a,b,h,m) + windows(x,y0,a,b,h,m,L,3) + door(x,y0,a,b,h,m);
    if (m.base) s += columns(x,y0,a,b,h,4,m.wall[0]);
    s += walls(x,y0-h,a*0.9,b*0.9,6,{wall:[m.trim,m.trim,m.trim],line:"#0000"}) + dome(x,y0-h-6,30,["#2f8cff","#7fdcff"],m.trim);
    return s; },
  oper:(x,y,L)=>{ const m = MAT[tierOf(L)], ph = m.base ? 8 : 0, y0 = y - ph, a = 62, b = 31, h = 38 + Math.min(L,25)*1.3;
    let s = shadow(x,y,a,b) + plinth(x,y,a,b,m,ph) + walls(x,y0,a,b,h,m) + windows(x,y0,a,b,h,m,L,2) + door(x,y0,a,b,h,m,0.16);
    if (m.base) s += columns(x,y0,a,b,h,3,m.wall[0]);
    s += dome(x,y0-h,30,["#a8324b","#d4546e"],m.trim);
    const Lf = fL(x,y0+10,a+10,b+5); s += quad(Lf,0.3,0,0.7,6,m.wall[0]) + quad(Lf,0.34,6,0.66,12,m.wall[0]);
    if (L >= 5){ const R = fR(x,y0,a,b); const p = R(0.85,0); s += banner(p[0]+4,p[1],"#ffd166"); }
    return s; },
  halle:(x,y,L)=>{ const m = MAT[tierOf(L)], ph = m.base ? 8 : 0, y0 = y - ph, a = 68, b = 34, h = 34 + Math.min(L,25)*1.3;
    let s = shadow(x,y,a,b) + plinth(x,y,a,b,m,ph) + walls(x,y0,a,b,h,m) + windows(x,y0,a,b,h,m,L,2) + door(x,y0,a,b,h,m,0.2);
    s += walls(x+22,y0-h-6,8,4,22,{wall:["#6b4a3a","#4a3024","#5a3a2c"],line:"#0000"}) + roofHip(x,y0,a,b,h,30,["#7a3a22","#9c4e2e"]) + smoke(x+22,y0-h-34);
    s += cylinder(x-a*0.55,y+b*0.7+4,10,5,16,["#8a5a34","#5a3820","#6e4528"]) + `<rect x="${x-a*0.55-10}" y="${y+b*0.7-6}" width="20" height="2" fill="#2a180c"/>`;
    if (m.base){ const Lf = fL(x,y0,a,b); const d = Lf(0.25,0); s += torch(d[0],d[1]); }
    return s; },
  arena:(x,y,L)=>{ const m = MAT[tierOf(L)], h = 20 + Math.min(L,25)*1.1, rx = 82, ry = 41;
    let s = `<ellipse cx="${x+6}" cy="${y+6}" rx="${rx*1.1}" ry="${ry*1.1}" fill="#00000066"/>` + cylinder(x,y,rx,ry,h,m.wall);
    for (let k = 0; k < 9; k++){ const t = Math.PI*(0.08 + k*0.105); const px = x + rx*Math.cos(t)*0.98, py = y + ry*Math.sin(t) - h*0.55; s += `<rect x="${(px-4).toFixed(1)}" y="${(py-6).toFixed(1)}" width="8" height="11" rx="4" fill="#16263d"/>`; }
    s += `<ellipse cx="${x}" cy="${y-h}" rx="${rx-8}" ry="${ry-4}" fill="${m.wall[1]}"/><ellipse cx="${x}" cy="${y-h+3}" rx="${rx-22}" ry="${ry-11}" fill="#2f7a40"/><ellipse cx="${x}" cy="${y-h+3}" rx="${rx-32}" ry="${ry-16}" fill="none" stroke="#e4f2ff" stroke-width="2"/>` + line([x,y-h+3-(ry-11)],[x,y-h+3+(ry-11)],"#e4f2ff",1.5);
    [[-1,0],[1,0],[0,-1]].forEach(([cx,cy]) => { s += banner(x + cx*(rx-6), y - h + cy*(ry-4) + 2, L >= 5 ? "#ff5470" : "#ffd166"); });
    return s; },
  dojo:(x,y,L)=>{ const m = MAT[tierOf(L)], ph = m.base ? 8 : 0, y0 = y - ph, a = 52, b = 26, h = 26 + Math.min(L,25);
    const rc = m.from >= 10 ? ["#1f4a3a","#2c6a52"] : ["#1f3b2e","#2c5240"];
    let s = shadow(x,y,a,b) + plinth(x,y,a,b,m,ph) + walls(x,y0,a,b,h,{...m, wall:["#7a3a24","#4e2214","#622c1a"], line:"#00000044"}) + door(x,y0,a,b,h,m,0.16) + roofHip(x,y0,a,b,h,18,rc,1.4);
    const y1 = y0 - h - 10; s += walls(x,y1,32,16,20,{...m, wall:["#7a3a24","#4e2214","#622c1a"], line:"#00000044"}) + roofHip(x,y1,32,16,20,22,rc,1.5) + line([x,y1-42],[x,y1-58],m.trim,3) + `<circle cx="${x}" cy="${y1-60}" r="4" fill="${m.trim}"/>`;
    [[-a*1.25,0],[a*1.25,0]].forEach(([dx]) => { s += line([x+dx,y0-h],[x+dx,y0-h+10],"#2a180c",1.5) + `<ellipse class="flick" cx="${x+dx}" cy="${y0-h+15}" rx="5" ry="7" fill="#ff5a3c"/>`; });
    return s; },
  schatz:(x,y,L)=>{ const m = MAT[tierOf(L)], ph = m.base ? 8 : 0, y0 = y - ph, a = 54, b = 27, h = 30 + Math.min(L,25)*1.2;
    let s = shadow(x,y,a,b) + plinth(x,y,a,b,m,ph) + walls(x,y0,a,b,h,m) + windows(x,y0,a,b,h,m,L,2);
    const Lf = fL(x,y0,a,b); s += quad(Lf,0.32,0,0.68,h*0.55,"#3a3f47") + line(Lf(0.32,h*0.2),Lf(0.68,h*0.2),"#c9982f",3) + line(Lf(0.32,h*0.4),Lf(0.68,h*0.4),"#c9982f",3);
    s += dome(x,y0-h,26,["#c18f26","#f0c75a"],"#fff1c2");
    const cx = x - a*0.75, cy = y + b*0.75; s += walls(cx,cy,14,7,12,{wall:["#a0682e","#6a4220","#80522a"],line:"#0000"}) + line([cx-14,cy-6],[cx,cy+1],"#ffd166",2) + line([cx,cy+1],[cx+14,cy-6],"#ffd166",2);
    for (let k = 0; k < 3; k++) s += `<ellipse cx="${cx+26+k*4}" cy="${cy+4-k*4}" rx="10" ry="4" fill="${k%2?"#e6b84a":"#ffd166"}"/>`;
    return s; },
  farm:(x,y,L)=>{ const m = MAT[tierOf(L)];
    let s = poly([[x-96,y+4],[x-22,y+41],[x+30,y+15],[x-44,y-22]],"#4a7a30");
    for (let k = 1; k < 6; k++){ const t = k/6; s += line([x-96+74*t, y+4+37*t-0], [x-44+74*t, y-22+37*t], "#6aa83f", 4); }
    for (let k = 0; k <= 6; k++){ const t = k/6; const p = [x-96+74*t, y+4+37*t]; s += line(p,[p[0],p[1]-10],"#7a5232",2.5); }
    s += line([x-96,y-4],[x-22,y+33],"#7a5232",2);
    const bx = x + 30, by = y - 10; s += shadow(bx,by,38,19) + walls(bx,by,38,19,28 + Math.min(L,25),m) + door(bx,by,38,19,28,m,0.18) + roofHip(bx,by,38,19,28 + Math.min(L,25),26,["#8e2e24","#b23d30"],1.2);
    const wx = x + 62, wy = y - 34, wh = 54; s += cylinder(wx,wy,9,4.5,wh,["#d9cfb8","#a89d84","#c2b79e"]) + cone(wx,wy-wh,12,16,["#7a3a22","#9c4e2e"]);
    s += `<g class="spin" style="transform-origin:${wx}px ${wy-wh+4}px"><path d="M${wx},${wy-wh+4} l-4,-34 l8,0 Z M${wx},${wy-wh+4} l34,-4 l0,8 Z M${wx},${wy-wh+4} l4,34 l-8,0 Z M${wx},${wy-wh+4} l-34,4 l0,-8 Z" fill="#efe6d0" stroke="#7a5232" stroke-width="1.5"/></g><circle cx="${wx}" cy="${wy-wh+4}" r="3" fill="#4a2e1a"/>`;
    return s; },
  brunnen:(x,y,L)=>{ const m = MAT[tierOf(L||1)]; return cylinder(x,y,36,18,18,m.base || m.wall) + `<ellipse class="shim" cx="${x}" cy="${y-18}" rx="28" ry="14" fill="#3fa9ff"/>` + line([x-30,y-14],[x-30,y-60],"#7a5232",4) + line([x+30,y-14],[x+30,y-60],"#7a5232",4) + roofHip(x,y-58,34,17,0,20,["#7a3a22","#9c4e2e"]); },
  bank:(x,y)=>{ const m = MAT[2]; return walls(x,y,54,27,42,m) + columns(x,y,54,27,42,4,m.wall[0]) + roofHip(x,y,58,29,42,16,["#8a95a3","#a3aebb"]); },
  kino:(x,y)=>{ const m = MAT[1]; return walls(x,y,50,25,36,{...m,wall:["#5a3f80","#2f2048","#43305f"]}) + `<rect x="${x-20}" y="${y-62}" width="40" height="14" fill="#ffd166"/>`; },
  radio:(x,y)=>{ const m = MAT[1]; return walls(x,y,32,16,26,m) + line([x,y-42],[x,y-100],"#cfe6ff",3) + line([x-12,y-60],[x+12,y-60],"#cfe6ff",2) + line([x-8,y-78],[x+8,y-78],"#cfe6ff",2) + `<circle class="flick" cx="${x}" cy="${y-102}" r="5" fill="#ff5470"/>`; }
};
function scaffold(x,y){
  const c = "#8a5a34"; let s = poly([[x,y-TH/2+16],[x+TW/2-26,y],[x,y+TH/2-16],[x-TW/2+26,y]], "#00000033", 'stroke="#7fdcff" stroke-width="2" stroke-dasharray="8 6"');
  [[-60,0],[0,-28],[60,0],[0,28]].forEach(([dx,dy]) => { s += line([x+dx,y+dy],[x+dx,y+dy-56],c,4); });
  s += line([x-60,y-40],[x,y-68],c,3) + line([x,y-68],[x+60,y-40],c,3) + line([x-60,y-40],[x,y-12],c,3) + line([x,y-12],[x+60,y-40],c,3) + line([x-60,y-8],[x,y-56],"#6a4226",2);
  s += walls(x+30,y+22,12,6,12,{wall:["#a0682e","#6a4220","#80522a"],line:"#0000"});
  return s;
}

let selB = null, selT = 0;
// Vom Gebäude zur Rubrik (Ramsis 28.12.2026): Der erste Tipp wählt das Gebäude, es leuchtet. Der zweite Tipp aufs Gebäude oder auf seine Karte springt dorthin, wo man dafür einträgt.
export const RUBRIK = {rathaus: "Eintragen", bib: "Bibliothek", akad: "Studium", wunder: "Hobby eintragen", radio: "Podcast eintragen", oper: "Auftritt eintragen", halle: "Krafttraining eintragen", arena: "Ausdauer eintragen", dojo: "Tagesplan", schatz: "Gold", farm: "Ernährung eintragen", brunnen: "Brunnen", bank: "Bank", kino: "Kinoliste", festung: "Clash-Zentrale"};
const eintragen = id => document.dispatchEvent(new CustomEvent("rubrik", {detail: id}));
// Zweiter Tipp auf ein Gebäude oder seine Karte. Die Wunderkammer führt immer zu ihren Regalen, nie zu „Eintragen“ (Ramsis 01.01.2027), dafür hat sie einen eigenen Knopf
const zurRubrik = id => id === "wunder" ? document.dispatchEvent(new CustomEvent("regal")) : eintragen(id);

const baseData = () => ctx.geb;

function rng(seed){ let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function box(i0,i1,j0,j1,h,c,cls){
  const b = [P(i0,j0),P(i1,j0),P(i1,j1),P(i0,j1)], up = p => [p[0], p[1]-h];
  return `<g${cls?` class="${cls}"`:""}>` + poly([b[3],b[2],up(b[2]),up(b[3])], c[1]) + poly([b[1],b[2],up(b[2]),up(b[1])], c[2]) + poly(b.map(up), c[0]) + `</g>`;
}
const WALL = [
  {top:"#b07a48", l:"#6e4526", r:"#8a5a32", cap:"#c8955c"},
  {top:"#c3c8cf", l:"#6f757e", r:"#8c929b", cap:"#e2e6ea"},
  {top:"#f3ead2", l:"#a9997a", r:"#c9b994", cap:"#e0b03a"},
  {top:"#7fb2ff", l:"#2a4f8a", r:"#3c69ad", cap:"#b6ecff"},
  {top:"#7a5aa8", l:"#2e1d47", r:"#43306a", cap:"#d6a6ff"}
];
function wallRing(t, front){
  const w = WALL[t], R = 3.72, Lo = -0.72, d = 0.05, seg = 0.3, h = 14 + t*2;
  let s = "";
  const edges = front ? [["j",R],["i",R]] : [["j",Lo],["i",Lo]];
  edges.forEach(([ax, c]) => {
    for (let u = Lo; u < R - 0.01; u += seg){
      const u1 = Math.min(R, u + seg - 0.02);
      if (front && ax === "j" && u1 > 1.22 && u < 1.78) continue;
      const k = Math.round((u - Lo) / seg);
      const post = k % 3 === 0, hh = post ? h + 8 : h;
      const cols = [post ? w.cap : w.top, w.l, w.r];
      s += ax === "j" ? box(u, u1, c-d, c+d, hh, cols) : box(c-d, c+d, u, u1, hh, cols);
      if (t === 0 && !post){ const m = ax === "j" ? P((u+u1)/2, c) : P(c, (u+u1)/2); s += `<path d="M${m[0]-6},${m[1]-hh} l6,-7 l6,7" fill="${w.top}"/>`; }
    }
  });
  if (front){
    const g1 = box(1.12,1.24,R-0.09,R+0.09,h+30,[w.cap,w.l,w.r]), g2 = box(1.76,1.88,R-0.09,R+0.09,h+30,[w.cap,w.l,w.r]);
    const a = P(1.24,R), b = P(1.76,R);
    s += g1 + g2 + `<path d="M${a[0]},${a[1]-h-22} Q${(a[0]+b[0])/2},${(a[1]+b[1])/2-h-44} ${b[0]},${b[1]-h-22}" fill="none" stroke="${w.cap}" stroke-width="7"/>`;
    s += torch(a[0]-16, a[1]-h-26) + torch(b[0]+16, b[1]-h-26);
  }
  return s;
}
function road(i0,i1,j0,j1,r){
  let s = poly([P(i0,j0),P(i1,j0),P(i1,j1),P(i0,j1)], "#b89a6c") + poly([P(i0,j0),P(i1,j0),P(i1,j1),P(i0,j1)], "none", 'stroke="#8a6f48" stroke-width="2"');
  const n = Math.round(Math.max(i1-i0, j1-j0) * 14);
  for (let k = 0; k < n; k++){ const p = P(i0 + (i1-i0)*r(), j0 + (j1-j0)*r()); s += `<ellipse cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" rx="${(4+r()*4).toFixed(1)}" ry="${(2+r()*2).toFixed(1)}" fill="${r()<.5?"#cdb184":"#a3865b"}"/>`; }
  return s;
}
function tree(x,y,s,r){
  const k = s || 1, g = ["#2f8a3e","#3fa34c","#56bd5c"], col = r && r() < 0.25 ? ["#2c7a5a","#38946c","#4cb082"] : g;
  return `<ellipse cx="${x+5}" cy="${y+3}" rx="${18*k}" ry="${8*k}" fill="#00000055"/><rect x="${x-3*k}" y="${y-14*k}" width="${6*k}" height="${16*k}" rx="2" fill="#6b4226"/>` +
    `<circle cx="${x}" cy="${y-26*k}" r="${17*k}" fill="${col[0]}"/><circle cx="${x-9*k}" cy="${y-32*k}" r="${12*k}" fill="${col[1]}"/><circle cx="${x+7*k}" cy="${y-38*k}" r="${12*k}" fill="${col[1]}"/><circle cx="${x-4*k}" cy="${y-40*k}" r="${7*k}" fill="${col[2]}"/>`;
}
function pine(x,y,k){ return `<ellipse cx="${x+4}" cy="${y+2}" rx="${14*k}" ry="${6*k}" fill="#00000055"/><rect x="${x-2.5*k}" y="${y-10*k}" width="${5*k}" height="${12*k}" fill="#5a3b26"/>` + [0,1,2].map(n => `<path d="M${x-(18-n*4)*k},${y-(8+n*14)*k} L${x},${y-(34+n*14)*k} L${x+(18-n*4)*k},${y-(8+n*14)*k} Z" fill="${["#1f6b3a","#278045","#30964f"][n]}"/>`).join(""); }
function person(c, hat){
  return `<g class="walk"><ellipse cx="0" cy="1" rx="6" ry="2.5" fill="#00000055"/><g class="bob"><rect x="-3.5" y="-8" width="3" height="8" fill="#3a2a1e"/><rect x="0.5" y="-8" width="3" height="8" fill="#3a2a1e"/><rect x="-5" y="-19" width="10" height="12" rx="3" fill="${c}"/><circle cx="0" cy="-23" r="5" fill="#f1c9a0"/>${hat ? `<path d="M-6,-25 Q0,-34 6,-25 Z" fill="${hat}"/>` : `<path d="M-5,-25 Q0,-31 5,-25 Z" fill="#4a2e1a"/>`}</g></g>`;
}
// Bewohner je Zeitalter als gerenderte Figur (img/<zeit>/geher_0..3), Füße bei 85,6 % der Bildhöhe
const geher = (a, i, s = 46) => `<ellipse cx="0" cy="1" rx="${(s*.17).toFixed(1)}" ry="${(s*.07).toFixed(1)}" fill="#00000050"/><g class="bob"><image href="${bildUrl(a, "geher_" + i % 4)}" x="${-s/2}" y="${(-s*.856).toFixed(1)}" width="${s}" height="${s}"/></g>`;
const bauer = (a, x, y) => { const b = builder(0, 0), h = b.slice(b.indexOf('<g class="hammer"')); return `<g transform="translate(${x} ${y})">${geher(a, 2, 50)}<g transform="translate(6 2)">${h}</g>`; };
function builder(x,y){
  return `<g transform="translate(${x} ${y})"><ellipse cx="0" cy="1" rx="7" ry="3" fill="#00000055"/><rect x="-4" y="-9" width="3" height="9" fill="#3a2a1e"/><rect x="1" y="-9" width="3" height="9" fill="#3a2a1e"/><rect x="-6" y="-21" width="12" height="13" rx="3" fill="#2f6fd0"/><circle cx="0" cy="-26" r="5.5" fill="#f1c9a0"/><path d="M-7,-28 Q0,-38 7,-28 Z" fill="#ffd166"/><g class="hammer" style="transform-origin:5px -17px"><rect x="4" y="-19" width="3" height="14" fill="#7a5232" transform="rotate(-40 5 -17)"/><rect x="0" y="-29" width="10" height="6" rx="1" fill="#8c96a3" transform="rotate(-40 5 -17)"/></g><circle class="spark" cx="13" cy="-4" r="2" fill="#ffd166"/></g>`;
}
function bubble(x,y,kind){
  const t = kind === "cap" ? "Rathaus" : "▲";
  const w = kind === "cap" ? 64 : 30;
  return `<g class="bub" style="transform-origin:${x}px ${y}px"><path d="M${x-w/2},${y-30} h${w} a6,6 0 0 1 6,6 v12 a6,6 0 0 1 -6,6 h${-w/2+6} l-6,8 l-6,-8 h${-w/2+6} a6,6 0 0 1 -6,-6 v-12 a6,6 0 0 1 6,-6 Z" fill="#fffaf0" stroke="#1b1206" stroke-width="2"/><text x="${x}" y="${y-13}" text-anchor="middle" font-family="Rajdhani,sans-serif" font-weight="700" font-size="${kind==="cap"?15:17}" fill="${kind==="cap"?"#b23d30":"#1f9d55"}">${t}</text></g>`;
}
function plate(x,y,name,lvl,lock,full,a){
  if (lock && !full) return `<g class="plate" transform="translate(${x} ${y})"><circle r="12" fill="#0d1a2ecc" stroke="#5a6b80" stroke-width="2"/><path d="M-5,4 l8,-8 m-2,-2 l5,5" stroke="#ffd166" stroke-width="3" stroke-linecap="round"/></g>`;
  if (!full) return ""; // v140 (Wunsch Ramsis, 31.12.2026): Name und Stufe erscheinen nur am angetippten Gebäude. In der Chronik (jahresDorf) bleibt die Zahl stehen, dort kann man nichts antippen
  const w = name.length * 9.2 + (lock ? 22 : 62);
  return `<g class="plate"><g transform="translate(${x} ${y})"><rect x="${-w/2}" y="-14" width="${w}" height="28" rx="14" fill="#0d1a2ee6" stroke="${lock ? "#5a6b80" : "#e0b03a"}" stroke-width="2"/><text x="${lock ? 0 : 18}" y="5" text-anchor="middle" class="pl">${esc(name)}</text></g>${lock ? "" : abzeichen(a, lvl, x - w/2 + 16, y)}</g>`;
}
function dayPhase(){ const h = new Date().getHours() + new Date().getMinutes()/60; return h >= 20 || h < 6.5 ? "night" : (h >= 17.5 ? "dusk" : (h < 8 ? "dawn" : "day")); }

// ---------- Meistersterne: Schein und Rand liegen als eingefärbter Umriss hinter dem Gebäude, der Kreis auf dem Boden ----------
const REGEN = ["#ffd76a", "#fff6d8", "#ffc8ee", "#bfe6ff", "#ffe0f4", "#fff6d8", "#ffd76a"];
const strich = f => f === 4 ? "url(#regen)" : FARBEN[f].c;
const sternPfad = (x, y, r) => Array.from({length: 10}, (_, i) => { const w = i * Math.PI / 5, q = i % 2 ? r * .46 : r; return `${(x + Math.sin(w) * q).toFixed(1)},${(y - Math.cos(w) * q).toFixed(1)}`; }).join(" ");
// v138 (Ramsis 31.12.2026): Sterne und Bodenringe sind Bilder (img/rang, fünf Ränge von Bronze bis Göttlich), die Bewegung liegt in style.css (Klassen rg-…).
// Der Versatz hängt am Platz im Dorf, damit nicht alle Häuser im selben Takt blinken.
const RANGB = "?b=1", takt = x => (-(x * 7.3 % 60) / 10).toFixed(1);
const sternReihe = (n, x, y) => { const f = farbeVon(n), k = (n - 1) % 3 + 1, w = f === 4 ? 42 : 38, ab = f === 4 ? 33 : 29; return Array.from({length: k}, (_, i) => `<g transform="translate(${(x + (i - (k - 1) / 2) * ab).toFixed(1)} ${(y - (k === 3 && i === 1 ? 7 : 0)).toFixed(1)})"><image class="rg-s rg-s${f}" style="animation-delay:${(+takt(x) + i * .18).toFixed(2)}s" href="img/rang/stern_${f}.webp${RANGB}" x="${-w / 2}" y="${-w / 2}" width="${w}" height="${w}"/></g>`).join(""); };
// Ring in zwei Hälften, die hintere liegt hinter dem Haus. Darauf läuft ein Lichtpunkt einmal herum.
const RINGK = 88 / 620; // Bildpunkte der Vorlage (1536 breit, Mitte bei 768/595) in Einheiten der Dorfkarte
function kreis(f, x, y, vorn){
  const c = FARBEN[f].h, d = `animation-delay:${takt(x)}s`;
  return `<g class="mkr" pointer-events="none"><image href="img/rang/ring_${f}${vorn ? "v" : "h"}.webp${RANGB}" x="${(x - 768 * RINGK).toFixed(1)}" y="${(y - 595 * RINGK).toFixed(1)}" width="${(1536 * RINGK).toFixed(1)}" height="${(1152 * RINGK).toFixed(1)}"/>` +
    `<path class="rg-l rg-l${vorn ? "v" : "h"} rg-t${f}" style="${d}" pathLength="100" d="${vorn ? `M${x + 80},${y} A80,50.4 0 0 1 ${x - 80},${y}` : `M${x - 80},${y} A80,50.4 0 0 1 ${x + 80},${y}`}" fill="none" stroke="${c}" stroke-width="${f === 4 ? 7 : 5.5}" stroke-linecap="round"/></g>`;
}
const funkenBild = (f, x, y) => `<g pointer-events="none">${[[-72, 14], [-34, 40], [30, 42], [70, 18]].map(([dx, dy], i) => `<circle class="rg-f" style="animation-delay:${(+takt(x) - i * .9).toFixed(1)}s" cx="${x + dx}" cy="${y + dy}" r="${f > 2 ? 4 : 3.4}" fill="${FARBEN[f].h}" stroke="${FARBEN[f].c}" stroke-width="1.6"/>`).join("")}</g>`;
const hofCache = new Map();
// Umriss eines Gebäudebilds in Farbe: weicher Schein (f1) und fester Rand (f2). Einmal gemalt, dann nur noch kopiert.
function hof(a, name, f1, f2){
  const key = [a, name, f1, f2].join("|"); if (hofCache.has(key)) return hofCache.get(key);
  const p = new Promise(ok => { const im = new Image(); im.onerror = () => ok(""); im.onload = () => { try {
    const N = 360, neu = () => { const c = document.createElement("canvas"); c.width = c.height = N; return c; }, m = neu(), q = m.getContext("2d", {willReadFrequently: true}); q.drawImage(im, 0, 0, N, N);
    const d = q.getImageData(0, 0, N, N); for (let i = 3; i < d.data.length; i += 4) d.data[i] = d.data[i] > 190 ? 255 : 0; q.putImageData(d, 0, 0); // ohne Schatten
    const aus = neu(), o = aus.getContext("2d"), farbe = (c, f) => { const x = c.getContext("2d"); x.globalCompositeOperation = "source-in"; if (f === 4) { const g = x.createLinearGradient(N * .15, 0, N * .85, 0); REGEN.forEach((k, i) => g.addColorStop(i / 6, k)); x.fillStyle = g; } else x.fillStyle = FARBEN[f].c; x.fillRect(0, 0, N, N); return c; };
    if (f1 >= 0) { const s = neu(), x = s.getContext("2d"); [[N * .075, 1], [N * .03, 1], [N * .02, 1]].forEach(([b, n]) => { x.shadowColor = "#000"; x.shadowBlur = b; x.shadowOffsetX = N * 2; for (let i = 0; i < n; i++) x.drawImage(m, -N * 2, 0); }); o.drawImage(farbe(s, f1), 0, 0); }
    if (f2 >= 0) { const s = neu(), x = s.getContext("2d"); for (let i = 0; i < 16; i++) x.drawImage(m, Math.cos(i * Math.PI / 8) * 3.6, Math.sin(i * Math.PI / 8) * 3.6); o.drawImage(farbe(s, f2), 0, 0); }
    aus.toBlob(b => ok(b ? URL.createObjectURL(b) : ""), "image/png"); } catch (e) { ok(""); } }; im.src = bildUrl(a, name); });
  hofCache.set(key, p); p.then(u => hofCache.set(key, u)); return p;
}
function hoefe(root){ root.querySelectorAll("[data-hof]").forEach(e => { const [a, n, f1, f2] = e.dataset.hof.split("|"), u = hof(+a, n, +f1, +f2), set = v => { if (v) e.setAttribute("href", v); }; typeof u === "string" ? set(u) : u.then(set); }); }
// Ein Gebäude mit seinen Sternen: {hinten, haus, vorn, oben}
function gebaeudeBild(id, lvl, n, x, y, v = ansicht(lvl)){
  const t = sternTeile(n), top = hoeheVon(v.a, id + "_" + v.nr);
  const haus = (t && t.schein >= 0 ? bild(v.a, id, v.nr, x, y, `data-hof="${v.a}|${id}_${v.nr}|${t.schein}|-1" class="hof" style="animation-delay:${takt(x)}s"`).replace(/ href="[^"]*"/, "") : "") + bild(v.a, id, v.nr, x, y);
  return {v, top, haus, hinten: t ? kreis(t.kreis, x, y, false) : "", vorn: t ? kreis(t.kreis, x, y, true) + (t.funken >= 0 ? funkenBild(t.funken, x, y) : "") : "", oben: n ? sternReihe(n, x, y - top - 12) : ""};
}
const wimpelBild = (f, x, y) => `<g pointer-events="none"><rect x="${x - 1.5}" y="${y - 50}" width="3" height="50" fill="#5a3a1e"/><circle cx="${x}" cy="${y - 52}" r="3.4" fill="#ffe7a3" stroke="#5a3a1e"/><path class="flag" d="M${x + 1.5},${y - 48} h25 l-7,8 l7,8 h-25 Z" fill="${strich(f)}" stroke="#12142a" stroke-width="1.6"/></g>`;
export const sternSvg = n => `<svg class="sts" viewBox="-13 -13 26 26" aria-hidden="true"><image href="img/rang/stern_${farbeVon(n)}.webp${RANGB}" x="-16" y="-16" width="32" height="32"/></svg>`;
const abzSvg = (a, z) => `<svg class="abz" viewBox="-26 -33 52 61" aria-hidden="true">${abzeichen(a, z)}</svg>`;

// v108 (Wunsch Ramsis 27.12.2026): Zeitalter in der Legende antippen zeigt nur die Gebäude dieses Zeitalters, nochmal antippen zeigt wieder alle
let zeitF = -1;
document.addEventListener("click", e => { const b = e.target.closest("[data-uml]"); if (b) document.dispatchEvent(new CustomEvent("dorf-umland", {detail: +b.dataset.uml})); });
document.addEventListener("click", e => { const b = e.target.closest("[data-zf]"); if (!b || !ctx) return; const a = +b.dataset.zf; zeitF = a < 0 || a === zeitF ? -1 : a; cards(baseData().filter(x => x.id !== "kino")); });
function cards(bs){
  const rat = bs.find(b => b.id === "rathaus"), town = rat.lvl, C = ctx.chronik || {}, J = ctx.jahr;
  // Kino und Kriegsfestung sammeln keine Punkte, haben aber auch eine Karte (Ramsis 25.12.: Kino fehlte in der Liste)
  // v111: Ab der Saison 2027 zählt das Kino selbst (d = seine Werte aus stand.js)
  // v112: Auch die Kriegsfestung hat ab 2027 eine eigene Stufe, aus den Clash-Tagen (ctx.fest, festung in stand.js). Im Prolog wächst sie mit dem Rathaus
  const kd = (ctx.geb || []).find(b => b.id === "kino" && b.tempo), fd = ctx.fest || null, stufe = d => d ? d.lvl : town;
  const ohne = (id, name, area, txt, cls, knopf, d) => `<div class="bc${selB === id ? " sel" : ""}" data-id="${id}" id="bc-${id}"><div class="t">${abzSvg(ansicht(Math.min(stufe(d), BILDER())).a, Math.min(stufe(d), BILDER()))}<b>${name}</b><span class="s">Stufe ${stufe(d)}</span></div><div class="a">${area}</div>${d ? `<div class="bar"><i style="width:${Math.max(3, Math.min(100, d.pct))}%"></i></div>` : ""}<div class="h">${txt}<br>${d ? `${esc(d.next)}<br>Ausbau durch: ${esc(d.how)} · Dein Normaltempo: ${d.tempo} pro Woche` : "Wächst mit dem Rathaus, keine eigenen Punkte."}</div><div class="bkn"><button type="button" class="btn sm zrb ${cls}">${knopf}</button></div></div>`;
  const extra = ohne("kino", "Kino", kd ? "Filme und Serien" : "Filme (Anbau Bibliothek)", kino && (kino.neu || kino.lauft) ? [kino.neu ? `${kino.neu} neue Kinostarts zum Durchsehen` : "", kino.lauft ? `${kino.lauft} aus deiner Liste ${kino.lauft === 1 ? "läuft" : "laufen"} gerade` : ""].filter(Boolean).join(" · ") : "Neue Kinostarts und deine Kinoliste", "kinob", "🎬 Kinoliste öffnen", kd) + (coc ? ohne("festung", "Kriegsfestung", "Clash of Clans", "Bauarbeiter, Angriffe und Pläne deiner Accounts", "cocb", "⚔️ Clash-Zentrale öffnen", fd) : "");
  const imZ = lvl => zeitF < 0 || ansicht(lvl).a === zeitF, wahl = bs.filter(b => b.id !== "kino" && (zeitF < 0 || !b.lock && imZ(b.lvl))), festZ = imZ(Math.min(stufe(fd), BILDER())), kinoZ = imZ(Math.min(stufe(kd), BILDER()));
  // v111 und v112: Kino und Kriegsfestung haben ab 2027 eine eigene Stufe und gehören damit zu ihrem eigenen Zeitalter
  const [kinoK, festK] = (i => i < 0 ? [extra, ""] : [extra.slice(0, i), extra.slice(i)])(extra.indexOf('<div class="bc', 5));
  $("#bcards").innerHTML = (zeitF < 0 ? "" : `<p class="zfil"><span>Nur <b>${ZEIT[zeitF].n}</b>: ${wahl.length + (kinoZ ? 1 : 0) + (festZ && coc ? 1 : 0) || "keine"} Gebäude</span><button type="button" class="btn sm" data-zf="-1">Alle zeigen</button></p>`) + wahl.map(b => {
    const n = STERNLOS.has(b.id) ? 0 : b.sterne, v = b.lock ? null : ansicht(b.lvl), rek = b.lock ? null : rekord(C, b.id, J), wf = b.lock || b.coc || b.kino ? -1 : wimpel(C, b.id, J, n), voll = b.raw > b.lvl;
    const ziel = J > 2026 ? "" : n < 15 ? ` · Stern ${n + 1} (${sternName(n + 1)}) bei Level ${(n + 1) * 2}` : "";
    return `<div class="bc${b.lock?" lock":""}${selB===b.id?" sel":""}" data-id="${b.id}" id="bc-${b.id}"><div class="t">${v ? abzSvg(v.a, b.lvl) : ""}<b>${esc(b.name)}</b><span class="s">${b.lock ? "Bauplatz" : `Stufe ${b.lvl}` + (n ? ` · <span class="st" style="color:${FARBEN[farbeVon(n)].c}" title="${sternName(n)}">${sternSvg(n)} ${n}</span>` : "")}</span></div><div class="a">${esc(b.area)}${v ? " · " + ZEIT[v.a].n : ""}${n ? " · " + sternName(n) : ""}</div>${b.lock ? "" : `<div class="bar"><i style="width:${Math.max(3,Math.min(100,b.pct))}%${b.voll ? `;background:${FARBEN[Math.min(4, Math.floor(n / 3))].c}` : ""}"></i></div>`}<div class="h">${b.voll ? "<b class=\"mx\">Maximum erreicht, sammelt Sterne</b><br>" : ""}${esc(b.lock ? b.lock : b.next + ziel)}${voll ? `<br>Eigenes Level ${b.raw}: Das Aussehen wartet aufs Rathaus, die Sterne laufen weiter.` : ""}${rek ? `<br><span class="rek">🏅 Rekord ${rek.jahr}: Stufe ${rek.stufe}${rek.sterne ? ", " + sternName(rek.sterne) : ""}</span>` : ""}${wf >= 0 ? `<br>🚩 Fahne im Dorf: ${FARBEN[wf].n}, die beste Sternfarbe, die dieses Haus je hatte` : ""}${b.lock ? "" : `<br>Ausbau durch: ${esc(b.how)}${b.tempo ? ` · Dein Normaltempo: ${b.tempo} pro Woche` : ""}`}</div>${b.id === "rathaus" ? `<div class="bkn"><button type="button" class="btn sm zrb" data-rubrik="rathaus">✏️ Eintragen</button><button type="button" class="btn sm" data-chronik="1">📖 Chronik</button><button type="button" class="btn sm" data-ruhm="du">🏆 Ruhmeshalle</button><button type="button" class="btn sm" data-alltag="woche:">📋 Rückblick</button><button type="button" class="btn sm" data-alltag="dorf:">🏘️ Dorf gestalten</button></div>` : b.id === "brunnen" ? `<div class="bkn"><button type="button" class="btn sm zrb" data-alltag="brunnen:">⛲ Brunnen öffnen</button></div>` : b.id === "bank" ? `<div class="bkn"><button type="button" class="btn sm zrb" data-alltag="bank:">🏦 Bank öffnen</button></div>` : b.id === "arena" && J > 2026 ? `<div class="bkn"><button type="button" class="btn sm zrb" data-ruhm="liga">🏆 Liga öffnen</button></div>` : RUBRIK[b.id] ? `<div class="bkn">${b.id === "wunder" ? `<button type="button" class="btn sm zrb" data-regal="">🗄️ Regale ansehen</button>` : ""}<button type="button" class="btn sm zrb" data-rubrik="${b.id}">➜ ${RUBRIK[b.id]}</button></div>` : ""}</div>`; }).join("") + (kinoZ ? kinoK : "") + (festZ ? festK : "");
  // Legende: welches Abzeichen gehört zu welchem Zeitalter. Kino und Festung zählen beim Zeitalter des Rathauses mit
  const offen = bs.filter(b => !b.lock), el = $("#zeitL");
  if (el) el.innerHTML = ZEIT.map((z, a) => { const k = offen.filter(b => ansicht(b.lvl).a === a).length + (ansicht(Math.min(stufe(kd), BILDER())).a === a ? 1 : 0) + (coc && ansicht(Math.min(stufe(fd), BILDER())).a === a ? 1 : 0); return `<button type="button" class="${k ? "" : "leer"}${zeitF === a ? " an" : ""}" data-zf="${a}" aria-pressed="${zeitF === a}"${k ? "" : " disabled"} title="${k ? "Nur die Gebäude dieses Zeitalters zeigen" : ""}">${abzSvg(a, k || "")}<b>${z.n}</b><small>${k === 1 ? "1 Gebäude" : k ? k + " Gebäude" : "ab Stufe " + abLevel(a)}</small></button>`; }).join("");
  return town;
}
// ---------- Dorf in 3D ----------
let ohne3d = false, letztes = "";
{ const i = new Image(); i.onerror = () => { ohne3d = true; letztes = ""; renderBase(); }; i.src = bildUrl(0, "gelaende"); } // Bilder nicht erreichbar: altes gezeichnetes Dorf
const treffer = (x, y, h) => `<path d="M${x-78},${y} L${x-62},${y-h} L${x+62},${y-h} L${x+78},${y} L${x},${y+39} Z" fill="#000" fill-opacity="0" pointer-events="all"/>`;
// Ausbau verdient, aber das Rathaus ist zuerst dran: grauer Pfeil mit Schloss, nicht antippbar
const warteBlase = (x, y) => `<g pointer-events="none" opacity=".92"><path d="M${x-6},${y-4} h12 l-6,8 Z" fill="#8d99a8" stroke="#1c2430" stroke-width="2"/><circle cx="${x}" cy="${y-17}" r="15" fill="#8d99a8" stroke="#1c2430" stroke-width="2"/><path d="M${x-4.5},${y-18} v-4 a4.5,4.5 0 0 1 9,0 v4" fill="none" stroke="#1c2430" stroke-width="2.4"/><rect x="${x-7}" y="${y-18}" width="14" height="10" rx="2" fill="#1c2430"/></g>`;
function bauBlase(x, y, t){ // rund mit Pfeil, mit Text nur beim Zeitalter-Sprung
  if (!t) return `<g class="bub bau3" style="transform-origin:${x}px ${y}px"><circle cx="${x}" cy="${y-20}" r="34" fill="#000" fill-opacity="0"/><path d="M${x-8},${y-4} h16 l-8,11 Z" fill="#ffc52e" stroke="#3a1d04" stroke-width="2.5"/><circle cx="${x}" cy="${y-22}" r="21" fill="#ffc52e" stroke="#3a1d04" stroke-width="2.5"/><path d="M${x},${y-36} l13,14 h-7.5 v11 h-11 v-11 h-7.5 Z" fill="#3a1d04"/></g>`;
  const w = t.length * 12 + 30;
  return `<g class="bub bau3" style="transform-origin:${x}px ${y}px"><path d="M${x-9},${y-3} h18 l-9,12 Z" fill="#7fdcff" stroke="#04163c" stroke-width="2.5"/><rect x="${x-w/2}" y="${y-38}" width="${w}" height="37" rx="18" fill="#7fdcff" stroke="#04163c" stroke-width="2.5"/><text x="${x}" y="${y-13}" text-anchor="middle" font-family="Rajdhani,sans-serif" font-weight="700" font-size="21" fill="#04163c">${t}</text></g>`;
}
const funkeln = (x, y, h, c) => [[-46, .25], [-20, .8], [8, .5], [34, .95], [50, .4]].map(([dx, k], i) => `<path class="flick" style="animation-delay:${(i * .37).toFixed(2)}s" d="M${x + dx},${(y - h * k - 5).toFixed(1)} l1.6,4 l4,1.6 l-4,1.6 l-1.6,4 l-1.6,-4 l-4,-1.6 l4,-1.6 Z" fill="${c}" pointer-events="none"/>`).join("");
// ---------- Bewohner laufen durchs Dorf ----------
// Tiefe: Alles im Dorf ist nach seiner Bodenhöhe im Bild (data-y) sortiert. Läuft jemand an einem Gebäude vorbei, wandert er in der Reihenfolge mit:
// vor dem Gebäude ist er ganz zu sehen, dahinter wird er verdeckt. Beete (data-y -1) liegen flach am Boden.
const ROUTEN = [[[1.5,3.72],[1.5,1.5],[3.4,1.5]], [[-0.4,1.5],[1.5,1.5],[1.5,-0.4]], [[0.5,-0.4],[0.5,0.5],[-0.4,0.5]], [[2.5,3.4],[2.5,1.5],[0.5,1.5],[0.5,0.5]]]
  .flatMap((r, k) => [0, 1].map(n => strecke(r, 22 + k * 5 + n * 7, n * .5, k + n * 2, n ? 7 : -7)));
const PETWEG = strecke([[1.5,3.4],[1.5,-0.3]], 38, 0, 0, 0);
function strecke(r, dauer, start, f, quer){ // dauer = hin und zurück in Sekunden, quer = Versatz neben die Wegmitte
  const p = r.map(q => P(q[0], q[1])), l = [0]; for (let i = 1; i < p.length; i++) l.push(l[i-1] + Math.hypot(p[i][0] - p[i-1][0], p[i][1] - p[i-1][1]));
  return {p, l, dauer, start, f, quer};
}
function ort(w, t){ // Ort und Blickrichtung zur Zeit t
  const u = (t / w.dauer + w.start) % 1, hin = u < .5, s = (hin ? u * 2 : 2 - u * 2) * w.l[w.l.length - 1]; let i = 1; while (i < w.l.length - 1 && s > w.l[i]) i++;
  const [a, b] = [w.p[i-1], w.p[i]], k = (s - w.l[i-1]) / (w.l[i] - w.l[i-1]), dx = b[0] - a[0];
  return {x: a[0] + dx * k, y: a[1] + (b[1] - a[1]) * k + w.quer * .5, links: hin ? dx < 0 : dx > 0};
}
let laeuft = 0;
function gehen(svg){
  const lay = svg.querySelector("#v3a"), fest = [...lay.children].filter(e => e.dataset.y).map(e => [+e.dataset.y, e]).sort((p, q) => p[0] - q[0]); fest.forEach(([, e]) => lay.appendChild(e));
  const L = [...lay.querySelectorAll(".wk")].map(e => ({e, w: e.dataset.w === "pet" ? PETWEG : ROUTEN[+e.dataset.w], n: -1})), nr = ++laeuft, ruhig = matchMedia("(prefers-reduced-motion:reduce)").matches; let alt = 0;
  const schritt = ms => {
    if (nr !== laeuft || !lay.isConnected) return;
    if (ms - alt > 32) { alt = ms; const r = svg.getBoundingClientRect(); if (r.width && r.bottom > 0 && r.top < innerHeight || L[0] && L[0].n < 0) L.forEach(o => {
      const q = ort(o.w, ruhig ? 7 : ms / 1000); let n = 0; while (n < fest.length && fest[n][0] <= q.y) n++;
      if (n !== o.n) { o.n = n; lay.insertBefore(o.e, n < fest.length ? fest[n][1] : null); }
      o.e.setAttribute("transform", `translate(${q.x.toFixed(1)} ${q.y.toFixed(1)})${q.links ? " scale(-1 1)" : ""}`);
    }); }
    if (!ruhig || !alt) requestAnimationFrame(schritt);
  };
  schritt(performance.now());
}
export function renderBase(c){
  if (c) use(c);
  if (!ctx) return;
  if (ohne3d) return renderAlt();
  const bs = baseData().filter(b => b.id !== "kino"), town = cards(bs), phase = dayPhase(), dunkel = phase === "night" || phase === "dusk";
  // Handy (28.12.2026): Mit der Akademie reicht der Start-Ausschnitt etwas weiter nach rechts, sonst wäre sie am Rand angeschnitten. Nur solange niemand selbst verschoben hat
  if (svgEl && window.innerWidth < 700 && V.x === 116 && V.w === 968 && bs.some(b => b.id === "akad")) { V = {x: 116, y: 104, w: 1004, h: 0}; applyV(); }
  const st = ctx.dorf.s || {}, uMax = Math.min(ctx.dorf.u || 0, ZEIT.length - 1, bs.some(b => b.id === "akad") ? WEIT : 99), frei = ctx.frei || {g: {}, u: 0, welt: []}, uBest = Math.max(uMax, Math.min(frei.u || 0, ZEIT.length - 1)), uwN = typeof ctx.dorf.uw === "string" ? (frei.welt.includes(ctx.dorf.uw) ? lookNr(ctx.dorf.uw) : -1) : ctx.dorf.uw, a = uwN >= ZEIT.length ? uwN : uwN >= 0 ? Math.min(uwN, uBest) : uMax, Z = LOOK[a], zeigtVon = b => Math.min(b.lvl, BILDER(), st[b.id] || 1);
  // v121: Aussehen je Gebäude frei wählbar (ctx.look = {Gebäude: Kennung}), aus allen Zeitaltern, die es je erreicht hat, und aus den Welten im Besitz
  const lookVon = (b, zeigt) => aussehen(zeigt, frei.g[b.id], (ctx.look || {})[b.id], frei.welt);
  // Reihenfolge (Ramsis 23.12.): Erst das Rathaus sichtbar ausbauen, dann dürfen die anderen Gebäude auf dieselbe Stufe
  const ratB = bs.find(b => b.id === "rathaus"), ratZ = zeigtVon(ratB), offenBis = b => Math.min(b.lvl, BILDER(), b.id === "rathaus" ? 99 : ratZ), ratNeu = Math.min(ratB.lvl, BILDER()) > ratZ;
  // Umland zieht nach, sobald die Hälfte der Gebäude sichtbar so weit ist
  const zeiten = bs.filter(b => !b.lock).map(b => zeitVon(zeigtVon(b))), zieht = Math.min(umlandZiel(zeiten), ZEIT.length - 1, bs.some(b => b.id === "akad") ? WEIT : 99) > uMax;
  // Kino und Festung wachsen im Prolog mit dem Rathaus, ab 2027 haben sie eine eigene Stufe (v111, v112)
  const items = [...bs, {id: "kino", ij: [2,0], name: "Kino", lvl: ((ctx.geb || []).find(b => b.id === "kino" && b.tempo) || {lvl: town}).lvl, kino: 1}, {id: "festung", ij: [3,2], name: "Kriegsfestung", lvl: (ctx.fest || {lvl: town}).lvl, coc: 1}, ...deko.slice(0, DEKO_SPOTS.length).map((n, k) => ({dk: n, ij: DEKO_SPOTS[k]}))]
    .filter(b => !b.coc || coc).sort((p, q) => (p.ij[0]+p.ij[1]) - (q.ij[0]+q.ij[1]) || p.ij[0]-q.ij[0]);
  let g = "", lbl = "", gewaehlt = "", bub = "", glut = "";
  // Bewohner und Haustier: Bewegung und Tiefe übernimmt gehen(), hier entstehen nur die Figuren
  let wg = ROUTEN.map((r, k) => { const b = ex.b[k], i = b ? b.f : r.f; return `<g class="wk" data-w="${k}" data-bew="${b ? b.id : ""}" style="cursor:pointer">${b ? leuteRing(b.s) : ""}${geher(a, i)}<ellipse cx="0" cy="-18" rx="26" ry="32" fill="#000" fill-opacity="0" pointer-events="all"/></g>`; }).join("");
  // Schmuck und Tiere an ihren Gebäuden (Dorf-Extras, dorfui.js)
  const schmuck = (s, x, y) => `<g data-y="${(y + 42).toFixed(1)}" data-schm="${s.id}" pointer-events="none"><image href="img/dinge/dk_${s.id}.webp?b=1" x="${(x - s.b / 2 + 2).toFixed(1)}" y="${(y + 43 - .769 * s.b).toFixed(1)}" width="${s.b}" height="${s.b}"/></g>`;
  const wohnt = (L, x, y) => L.slice(0, 2).map((t, n) => { const w = t.kind === "mount" ? 74 : 50, X = x + (n ? -86 : t.kind === "mount" ? 60 : 54), Y = y + (n ? 12 : 40), flug = /drohne|fledermaus|geist/.test(t.b); return `<g data-y="${Y.toFixed(1)}"><g class="dtier" data-dtier="${t.id}" role="button" tabindex="0" aria-label="${esc(t.n)}" style="cursor:pointer"><ellipse cx="${X}" cy="${Y}" rx="${(w * .32).toFixed(1)}" ry="${(w * .13).toFixed(1)}" fill="#fff3c855" stroke="#fff3c8aa" stroke-width="1"/><g${flug ? ` class="bob"` : ""}><image href="img/tiere/${stufenBild(t)}_s.webp?b=4" x="${(X - w / 2).toFixed(1)}" y="${(Y - w * .94 - (flug ? 12 : 0)).toFixed(1)}" width="${w}" height="${w}" preserveAspectRatio="xMidYMax meet"/></g><rect x="${(X - w / 2).toFixed(1)}" y="${(Y - w * .9).toFixed(1)}" width="${w}" height="${w}" fill="#000" fill-opacity="0" pointer-events="all"/></g></g>`; }).join("");
  if (/data-sitzt="1"/.test(pet)) { const [x, y] = P(1.36, .62); g += `<g data-y="${y.toFixed(1)}" pointer-events="none"><ellipse cx="${x}" cy="${y}" rx="17" ry="7" fill="#00000050"/><g transform="translate(${x} ${y}) scale(.62) translate(-50 -92)">${pet}</g></g>`; }
  else if (pet) wg += `<g class="wk" data-w="pet"><g transform="scale(.42) translate(-50 -92)">${pet}</g></g>`;
  // Denkmäler der Jahresziele: Bild je Bauabschnitt, die Lichter am Sockel sind die geschafften Zielwochen
  denk.forEach(d => {
    const [x, y] = P(...d.ij), neu = d.n > d.zeigt, bau = ` data-bau="denk-${d.gid}:${d.zeigt}:${d.zeigt + 1}"`;
    g += `<g data-y="${y.toFixed(1)}">${denkmalBild(d, d.zeigt, x, y, `class="dkm g3" tabindex="0" role="button" aria-label="${esc(`${DENKNAME[d.art]}: ${d.titel}, ${d.n} von 12 Etappen, ${d.wo} von ${d.von} Wochen. ${neu ? "Ausbauen" : "Jahresziel öffnen"}`)}"${neu ? bau : ""} style="cursor:pointer"`)}</g>`;
    lbl += `<g class="dkm plate" style="cursor:pointer" aria-hidden="true" transform="translate(${x} ${y + 55})"><rect x="-33" y="-12" width="66" height="24" rx="12" fill="#0d1a2ee6" stroke="#ffd166" stroke-width="1.8"/><text y="5" text-anchor="middle" class="pl">${esc(d.ic)} ${d.n}/12</text></g>`;
    if (neu) bub += `<g${bau} style="cursor:pointer">${bauBlase(x, y - 62 - d.zeigt * 5)}</g>`;
  });
  items.forEach(b => {
    const [x, y] = P(b.ij[0], b.ij[1]);
    if (b.dk){ g += `<g class="dk" data-dk="${esc(b.dk)}" data-y="${/beet/i.test(b.dk) ? -1 : y.toFixed(1)}"><title>${esc(b.dk.replace(/^Deko:\s*/, ""))}</title>${dekoBild(b.dk, x, y)}</g>`; return; }
    const zeigt = b.lock ? 1 : zeigtVon(b), neu = !b.lock && offenBis(b) > zeigt, wartet = !b.lock && !neu && Math.min(b.lvl, BILDER()) > zeigt, n = b.lock || STERNLOS.has(b.id) ? 0 : b.sterne;
    const h = b.lock ? null : gebaeudeBild(b.id, zeigt, n, x, y, lookVon(b, zeigt)), bau = neu ? ` data-bau="${b.id}:${zeigt}:${zeigt+1}"` : "", hoch = b.lock ? 40 : h.top, wi = n >= 0 && !b.lock && !b.coc && !b.kino ? wimpel(ctx.chronik, b.id, ctx.jahr, n) : -1;
    const cls = b.coc ? "cocb" : b.kino ? "kinob" : "b" + (selB === b.id ? " sel" : ""), name = b.coc ? "Kriegsfestung: Clash-Zentrale öffnen" : b.kino ? "Kino: neue Filme ansehen" : b.name + (b.lock ? "" : `, Stufe ${b.lvl}, ${LOOK[h.v.a].n}` + (n ? `, Meisterstern ${sternName(n)}` : ""));
    const skin = b.id === "rathaus" && /Obsidian/.test(bskin);
    g += `<g data-y="${y.toFixed(1)}"><g class="${cls} g3" data-id="${b.id}"${bau} tabindex="0" role="button" aria-label="${esc(neu ? b.name + " ausbauen auf Stufe " + (zeigt+1) : name)}" style="cursor:pointer">` +
      (b.coc && coc.hot ? `<ellipse class="gl2" cx="${x}" cy="${y-10}" rx="110" ry="62" fill="#ff5a3c33" pointer-events="none"/>` : "") + (h ? h.hinten : "") + `<ellipse class="gl" cx="${x}" cy="${y}" rx="96" ry="48" fill="#fff6c822" stroke="#ffe08a" stroke-width="3" pointer-events="none"/>` +
      `<g class="bd${skin && !ex.k[b.id] ? " obsidian" : ""}" style="transform-origin:${x}px ${y+20}px">${b.lock ? bild(a, "bauplatz", 1, x, y) : ex.k[b.id] ? `<g filter="url(#hs-${ex.k[b.id].id})">${h.haus}</g>${funkeln(x, y, h.top, ex.k[b.id].v[2])}` : h.haus}</g>${h ? h.vorn : ""}${wi >= 0 ? wimpelBild(wi, x + 62, y + 16) : ""}${treffer(x, y, hoch)}</g>`;
    if (b.lock) g += bauer(a, x-34, y+22);
    g += `</g>`;
    if (ex.s[b.id]) g += schmuck(ex.s[b.id], x, y);
    if (ex.w[b.id]) g += wohnt(ex.w[b.id], x, y);
    if (h) ((FEUER[LOOK[h.v.a].id] || {})[b.id + "_" + h.v.nr] || []).forEach(([dx, dy, s], k) => { const f = (b.coc ? .92 : 1) * DORFMASS, X = (x+dx*f).toFixed(1), Y = (y+dy*f-6*s).toFixed(1); glut += `<circle class="flick" style="animation-delay:${(k*.13%.35).toFixed(2)}s" cx="${X}" cy="${Y}" r="${((dunkel ? 42 : 18)*s).toFixed(0)}" fill="url(#${(dunkel ? "schein" : "lamp") + (["", "", "", "N", "S", "", "G"][h.v.a] || "")})"/>`; if (k === 0 && h.v.a === 0 && /^(oper|radio|kino|halle|festung)$/.test(b.id)) glut += rauch(+X, +Y - 14); });
    if (b.coc) lbl += tags(x, y, "Kriegsfestung", [[coc.free ? "⚒ " + coc.free : "", "#2f8f5a"], [coc.atk ? "⚔ " + Math.min(99, coc.atk) : "", "#e84a3c"]], "cocb");
    else if (b.kino) lbl += tags(x + 60, y - 18, "Kino", kino ? [[kino.neu ? "🎬 " + kino.neu : "", "#d4a017"], [kino.lauft ? "▶ " + kino.lauft : "", "#2f8f5a"]] : [], "kinob");
    else { const s = plate(x, y + 44, b.name, zeigt >= BILDER() ? b.lvl : zeigt, b.lock, selB === b.id, h ? ansicht(zeigt).a : 0); if (selB === b.id) gewaehlt = s; else lbl += s; } // das Schild des gewählten Gebäudes liegt über allen Sternen
    if (h && h.oben) lbl += `<g pointer-events="none">${h.oben}</g>`;
    if (neu) bub += `<g data-bau="${b.id}:${zeigt}:${zeigt+1}" style="cursor:pointer">${bauBlase(x, y - hoch - (n ? 34 : 4))}</g>`;
    else if (wartet) bub += warteBlase(x, y - hoch - (n ? 34 : 4));
  });
  if (zieht) { const [x, y] = P(1.5, 1.5); bub += `<g data-bau="land:${uMax}:${uMax+1}" role="button" tabindex="0" aria-label="Neues Zeitalter fürs Umland" style="cursor:pointer">${bauBlase(x, y + 6, "Neues Zeitalter")}</g>`; }
  const ball = (x, y, rx, ry) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="url(#wk)"/>`;
  const wolkeN = (k, y, o) => `<g class="cloud ${k}"><ellipse cx="0" cy="${y + 310}" rx="180" ry="62" fill="url(#wks)"/><g class="wkk" opacity="${o}">${ball(-62, y + 10, 78, 34)}${ball(64, y + 8, 84, 34)}${ball(-18, y - 10, 70, 44)}${ball(34, y - 16, 62, 42)}${ball(0, y + 16, 124, 26)}</g></g>`;
  const wolke = wolkeN("", 110, 1) + wolkeN("c2", 40, .8);
  const vogel = ["blut", "geist", "lava", "eis"].includes(Z.id) ? `<g class="birds" fill="${{geist: "#a6f5cf", lava: "#ffa04a", eis: "#24405e"}[Z.id] || "#1a0c14"}">${[[0, 0, 1], [30, 17, .75]].map(([x, y, k]) => `<path transform="translate(${x} ${y}) scale(${k})" d="M0,0 Q7,-10 13,-3 L14.5,-7 L16,-4 L17.5,-7 L19,-3 Q25,-10 32,0 Q27,-1 25,3 Q21,0 16,7 Q11,0 7,3 Q5,-1 0,0 Z"/>`).join("")}</g>` : `<g class="birds"><path d="M0,0 q6,-6 12,0 q6,-6 12,0" fill="none" stroke="#1d2a3a" stroke-width="2"/><path d="M22,14 q5,-5 10,0 q5,-5 10,0" fill="none" stroke="#1d2a3a" stroke-width="2"/></g>`;
  const tint = {night:["#0a1a4f",.5], dusk:["#ff7a3c",.16], dawn:["#ffb36b",.12], day:["#000",0]}[phase]; let oben = "";
  if (tint[1]) oben += `<rect x="0" y="0" width="1200" height="860" fill="${tint[0]}" opacity="${tint[1]}" pointer-events="none"/>`;
  if (phase === "night"){ const r = rng(5); for (let k = 0; k < 26; k++){ const p = P(-0.5 + r()*4, -0.5 + r()*4); oben += `<circle class="fly" style="animation-delay:${(r()*3).toFixed(1)}s" cx="${p[0].toFixed(0)}" cy="${(p[1]-20-r()*40).toFixed(0)}" r="2.2" fill="#fff6a8" pointer-events="none"/>`; } }
  // v119 (Punkt 9): Umland frei wählen. Zur Wahl steht jedes Zeitalter, das das Umland schon erreicht hat. Das neueste zieht weiter mit dem Dorf mit.
  const uw = $("#umlW"), uL = [...ZEIT.slice(0, uBest + 1).map((_, i) => i), ...WELT.map((w, k) => frei.welt.includes(w.id) ? ZEIT.length + k : -1).filter(k => k >= 0)]; if (uw) { uw.hidden = uL.length < 2; uw.innerHTML = uL.length < 2 ? "" : `<span>Umland</span>${uL.map(i => `<button type="button" data-uml="${i}" class="${i === a ? "an" : ""}" aria-pressed="${i === a}" style="--zl:${LOOK[i].licht}">${LOOK[i].n}</button>`).join("")}<small>${a !== uMax ? "Fest gewählt. Die Gebäude behalten ihr eigenes Aussehen." : "Das neueste zieht weiter mit dem Dorf mit."}</small>`; }
  $("#baseInfo").textContent = (ratNeu && bs.some(b => !b.lock && b.id !== "rathaus" && Math.min(b.lvl, BILDER()) > zeigtVon(b) && offenBis(b) <= zeigtVon(b)) ? "🔒 Erst das Rathaus ausbauen · " : "") + `Umland: ${Z.n}` + (() => { const k = uMax + 1, da = zeiten.filter(z => z >= k).length; return !KOMMT[k] ? "" : !ZEIT[k] || k > WEIT && bs.some(b => b.id === "akad") ? ` · ${KOMMT[k]} ist im Bau` : zieht ? ` · ${KOMMT[k]} wartet in der Dorfmitte` : ` · ${KOMMT[k]} ab ${Math.ceil(zeiten.length / 2)} Gebäuden (jetzt ${da})`; })() + ` · ${{night:"Nacht",dusk:"Abend",dawn:"Morgen",day:"Tag"}[phase]}`;
  // Nur neu zeichnen, wenn sich etwas geändert hat (sonst flackern Bilder und Bewegungen); Gelände bleibt stehen
  const svg = $("#village"), flaeche = n => `<image href="${bildUrl(a, n)}" x="0" y="0" width="1200" height="860" preserveAspectRatio="none" pointer-events="none"/>`;
  if (svg.dataset.zeit !== Z.id || !svg.querySelector("#v3a")) { svg.dataset.zeit = Z.id; letztes = ""; svg.innerHTML = VDEFS + `<defs>${skinFilter()}</defs>` + `<g>${flaeche("gelaende")}</g><g id="v3a"></g><g>${flaeche("vorn")}</g><g id="v3b"></g><g>${vogel}${wolke}</g><g id="v3c"></g>`; }
  svg.dataset.phase = phase;
  lbl += gewaehlt;
  const neuS = g + wg + "§" + oben + glut + "§" + bub + lbl; if (neuS === letztes) return; letztes = neuS;
  svg.querySelector("#v3a").innerHTML = g + wg; hoefe(svg); gehen(svg); svg.querySelector("#v3b").innerHTML = oben + `<g pointer-events="none">${glut}</g>`; svg.querySelector("#v3c").innerHTML = bub + lbl;
}

// Denkmal: Bild wie ein Gebäude (7,7 Baueinheiten), davor ein Kranz aus Lichtern, eins je Woche
function denkmalBild(d, n, x, y, extra = ""){
  const s = 7.7 * 28.76 * .88, dy = 1.95 * .866 * 28.76 * .88, L = Array.from({length: d.von || 52}, (_, i) => { const w = Math.PI * (1.03 + .94 * i / ((d.von || 52) - 1)), an = i < d.wo; return `<circle cx="${(x - Math.cos(w) * 57).toFixed(1)}" cy="${(y - Math.sin(w) * 30.5 + 1).toFixed(1)}" r="${an ? 1.9 : 1.1}" fill="${an ? "#ffe08a" : "#0b1322"}"${an ? "" : ` opacity=".55"`}/>`; }).join("");
  return `<g ${extra}><ellipse class="gl" cx="${x}" cy="${y}" rx="72" ry="37" fill="#fff6c822" stroke="#ffe08a" stroke-width="3" pointer-events="none"/><image href="${denkBild(d.art, n)}" x="${(x - s / 2).toFixed(1)}" y="${(y - dy - s / 2).toFixed(1)}" width="${s.toFixed(1)}" height="${s.toFixed(1)}" pointer-events="none"/><g pointer-events="none">${L}</g><path d="M${x - 58},${y} L${x - 40},${y - 70 - n * 5} L${x + 40},${y - 70 - n * 5} L${x + 58},${y} L${x},${y + 31} Z" fill="#000" fill-opacity="0" pointer-events="all"/></g>`;
}
// Dorf eines abgeschlossenen Jahres als stehendes Bild für die Chronik (s = Seite aus stand.js)
export function jahresDorf(s, dm = []){
  const G = s.g, L = id => Math.min(G[id] ? G[id][0] : 1, s.mb || BILDER()), rat = L("rathaus"), a = Math.min(umlandZiel(Object.keys(G).filter(id => id !== "festung").map(id => zeitVon(L(id)))), ZEIT.length - 1, G.akad ? WEIT : 99); // die Festung zieht das Umland nicht, wie im Dorf selbst
  const fl = n => `<image href="${bildUrl(a, n)}" x="0" y="0" width="1200" height="860" preserveAspectRatio="none"/>`, B = [...BUILD.filter(b => b.id !== "kino" && imJahr(b, G)), {id: "kino", ij: [2,0]}, {id: "festung", ij: [3,2]}].sort((p, q) => (p.ij[0]+p.ij[1]) - (q.ij[0]+q.ij[1]) || p.ij[0]-q.ij[0]); let g = "", l = "";
  B.push(...dm.map(d => ({dm: d, ij: d.ij}))); B.sort((p, q) => (p.ij[0]+p.ij[1]) - (q.ij[0]+q.ij[1]) || p.ij[0]-q.ij[0]);
  B.forEach(b => { const [x, y] = P(...b.ij), da = G[b.id]; if (b.dm) { g += denkmalBild(b.dm, b.dm.n, x, y); return; } const frei = b.id === "kino" || b.id === "festung"; if (!da && !frei) { g += bild(a, "bauplatz", 1, x, y); return; }
    // v111, v112: Kennt die Seite Kino oder Festung (ab 2027), stehen sie auf ihrer eigenen Stufe
    const lv = frei && !G[b.id] ? rat : L(b.id), n = frei ? 0 : sterneAus(da), h = gebaeudeBild(b.id, lv, n, x, y); g += h.hinten + h.haus + h.vorn; l += h.oben + (frei ? "" : `<g class="plate">${abzeichen(h.v.a, da[0], x - 50, y + 36)}</g>`); });
  return `<svg class="jd" viewBox="${G.akad ? "70 45 1110 805" : "90 60 1020 740"}" role="img" aria-label="Dorf am Jahresende">${VDEFS}${fl("gelaende")}${g}${fl("vorn")}${l}</svg>`;
}
export const malHoefe = hoefe;
// Etwas im Dorf zeigen: hinscrollen, Ringe und Pfeil für ein paar Sekunden (Wunsch Ramsis 26.12.2026)
let findT = null;
export function zeigeImDorf(sel){
  const svg = $("#village"), L = svg ? [...svg.querySelectorAll(sel)] : [], lay = svg && svg.querySelector("#v3c"); if (!L.length || !lay) return false;
  if (svgEl && svg.classList.contains("zoomed")) { V = {...V0}; applyV(); }
  clearTimeout(findT); svg.querySelectorAll(".finde").forEach(x => x.remove());
  const h = L.map(e => { const b = e.getBBox(), x = b.x + b.width / 2, y = b.y + b.height * .78, o = b.y + Math.min(b.height * .1, 14); return `<g class="finde"><ellipse class="fr" cx="${x}" cy="${y}" rx="${Math.max(34, b.width * .5)}" ry="${Math.max(17, b.width * .25)}" fill="none" stroke="#ffd166" stroke-width="5"/><ellipse cx="${x}" cy="${y}" rx="${Math.max(30, b.width * .44)}" ry="${Math.max(15, b.width * .22)}" fill="#ffd16633" stroke="#fff3c8" stroke-width="2.5"/><path class="fp" d="M${x},${o} l-17,-22 h10 v-24 h14 v24 h10 Z" fill="#ffd166" stroke="#3a1d04" stroke-width="3" stroke-linejoin="round"/></g>`; }).join("");
  lay.insertAdjacentHTML("beforeend", h); svg.scrollIntoView({behavior: "smooth", block: "center"}); findT = setTimeout(() => svg.querySelectorAll(".finde").forEach(x => x.remove()), 6500); return true;
}

function renderAlt(){
  const bs = baseData(), town = cards(bs.filter(b => b.id !== "kino")), t = tierOf(town);
  const r = rng(7);
  const phase = dayPhase();
  const E = -1.0, F = 4.0;
  const C = [P(E,E), P(F,E), P(F,F), P(E,F)];
  let g = "";
  g += `<rect x="0" y="0" width="1200" height="860" fill="url(#sea)"/>`;
  for (let k = 0; k < 26; k++){ const x = r()*1200, y = 470 + r()*380; g += `<path class="wv" style="animation-delay:${(r()*4).toFixed(1)}s" d="M${x.toFixed(0)},${y.toFixed(0)} q10,-5 20,0 t20,0" fill="none" stroke="#bfe8ff" stroke-width="2" opacity=".5"/>`; }
  const dz = 34;
  g += poly([[C[3][0]-14,C[3][1]+4],[C[2][0],C[2][1]+18],[C[1][0]+14,C[1][1]+4],[C[1][0]+14,C[1][1]+dz+8],[C[2][0],C[2][1]+dz+30],[C[3][0]-14,C[3][1]+dz+8]],"#e9d49a");
  g += poly([C[3],C[2],[C[2][0],C[2][1]+dz],[C[3][0],C[3][1]+dz]],"url(#cliffL)") + poly([C[2],C[1],[C[1][0],C[1][1]+dz],[C[2][0],C[2][1]+dz]],"url(#cliffR)");
  for (let k = 0; k < 18; k++){ const u = r(), left = r() < .5; const a = left ? C[3] : C[2], b = left ? C[2] : C[1]; const x = a[0]+(b[0]-a[0])*u, y = a[1]+(b[1]-a[1])*u + 8 + r()*18; g += `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${(5+r()*8).toFixed(1)}" ry="${(3+r()*4).toFixed(1)}" fill="${left?"#6e5236":"#5b432c"}" opacity=".8"/>`; }
  g += poly(C, "url(#grass)");
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if ((i+j) % 2) g += poly([P(i-.5,j-.5),P(i+.5,j-.5),P(i+.5,j+.5),P(i-.5,j+.5)], "#ffffff0d");
  for (let k = 0; k < 260; k++){ const p = P(E + r()*(F-E), E + r()*(F-E)); const v = r();
    if (v < .62) g += `<path d="M${(p[0]-3).toFixed(1)},${p[1].toFixed(1)} l2,-6 l1,5 l2,-7 l1,8" fill="none" stroke="${v<.3?"#2e7a34":"#4f9e3e"}" stroke-width="1.6"/>`;
    else if (v < .8) g += `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="2.6" fill="${["#ffd166","#ff8fa3","#ffffff","#b18cff"][k%4]}"/><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="1" fill="#7a4a10"/>`;
    else if (v < .9) g += `<ellipse cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" rx="5" ry="3" fill="#8b949e"/><ellipse cx="${(p[0]-1).toFixed(1)}" cy="${(p[1]-1).toFixed(1)}" rx="3" ry="1.5" fill="#b9c1ca"/>`;
  }
  const rr = rng(11);
  g += road(1.44,1.56,-0.5,3.72,rr) + road(-0.5,3.5,1.44,1.56,rr) + road(0.44,0.56,-0.5,1.44,rr) + road(-0.5,1.44,0.44,0.56,rr) + road(2.44,2.56,1.56,3.5,rr);
  const tr = rng(21); let outer = [];
  for (let k = 0; k < 34; k++){ const side = k % 4, u = E + 0.05 + tr()*(F-E-0.1), w = -0.95 + tr()*0.15; const ij = side===0?[u,w]:side===1?[w,u]:side===2?[u,3.8+tr()*0.12]:[3.8+tr()*0.12,u]; outer.push(ij); }
  outer.sort((a,b) => (a[0]+a[1]) - (b[0]+b[1]));
  const back = outer.filter(o => o[0] < 3.7 && o[1] < 3.7), fore = outer.filter(o => !(o[0] < 3.7 && o[1] < 3.7));
  back.forEach(o => { const p = P(o[0],o[1]); g += tr() < .5 ? pine(p[0],p[1],0.9+tr()*0.3) : tree(p[0],p[1],0.8+tr()*0.3,tr); });
  g += wallRing(t, false);

  const used = new Set(bs.map(b => b.ij.join()));
  const free = []; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (!used.has(i+","+j)) free.push([i,j]);
  let prev = {}; try { prev = JSON.parse(localStorage.getItem("sys_base") || "{}"); } catch(e) {}
  const nowL = {};
  const dk = deko.slice(0, DEKO_SPOTS.length).map((n, k) => ({dk: n, ij: DEKO_SPOTS[k]}));
  const fort = coc && free.length ? [{coc: 1, ij: free.pop()}] : [];
  if (kino && free.length) fort.push({kino: 1, ij: free.shift()});
  const items = [...bs, ...free.map((f,k) => ({deco:k, ij:f})), ...dk, ...fort].sort((a,b) => (a.ij[0]+a.ij[1]) - (b.ij[0]+b.ij[1]) || a.ij[0]-b.ij[0]);
  let lbl = "", bub = "";
  items.forEach(b => {
    const [x,y] = P(b.ij[0], b.ij[1]);
    if (b.coc){ g += cocFort(x, y, coc); lbl += tags(x, y, "Kriegsfestung", [[coc.free ? "⚒ " + coc.free : "", "#2f8f5a"], [coc.atk ? "⚔ " + Math.min(99, coc.atk) : "", "#e84a3c"]], "cocb"); return; }
    if (b.kino){ g += kinoHouse(x, y, kino); lbl += tags(x, y, "Kino", [[kino.neu ? "🎬 " + kino.neu : "", "#d4a017"], [kino.lauft ? "▶ " + kino.lauft : "", "#2f8f5a"]], "kinob"); return; }
    if (b.dk){ g += `<g class="dk"><title>${esc(b.dk.replace(/^Deko:\s*/, ""))}</title>${dekoSprite(b.dk, x, y)}</g>`; return; }
    if (b.deco !== undefined){
      const kind = (b.ij[0]*3 + b.ij[1]) % 4;
      if (kind === 0){
        g += `<ellipse cx="${x}" cy="${y+4}" rx="70" ry="34" fill="#7a6a48"/><ellipse cx="${x}" cy="${y+2}" rx="64" ry="30" fill="url(#pond)"/><ellipse class="shim2" cx="${x-14}" cy="${y-6}" rx="18" ry="4" fill="#ffffff55"/>`;
        g += `<g class="duck"><ellipse cx="${x+18}" cy="${y+6}" rx="9" ry="5" fill="#fff"/><circle cx="${x+25}" cy="${y}" r="4" fill="#fff"/><path d="M${x+28},${y} l5,1 l-5,1z" fill="#ff9a3c"/></g>`;
        for (let k = 0; k < 6; k++){ const a = k/6*Math.PI*2; g += `<path d="M${(x+Math.cos(a)*66).toFixed(1)},${(y+Math.sin(a)*32).toFixed(1)} l-2,-12 l2,4 l3,-10 l0,12" fill="none" stroke="#3a7a2c" stroke-width="2"/>`; }
        g += tree(x+70, y-26, 0.8);
      } else if (kind === 1){
        g += `<ellipse cx="${x}" cy="${y}" rx="20" ry="10" fill="#5a5048"/>` + [0,1,2,3,4,5,6].map(k => { const a = k/7*Math.PI*2; return `<ellipse cx="${(x+Math.cos(a)*19).toFixed(1)}" cy="${(y+Math.sin(a)*9).toFixed(1)}" rx="5" ry="3.5" fill="#8b949e"/>`; }).join("");
        g += `<ellipse class="flick" cx="${x}" cy="${y-8}" rx="8" ry="14" fill="#ff7a2e"/><ellipse class="flick" style="animation-delay:.15s" cx="${x}" cy="${y-6}" rx="4.5" ry="8" fill="#ffd166"/>` + smoke(x, y-22);
        g += `<rect x="${x-50}" y="${y+12}" width="34" height="8" rx="3" fill="#7a5232"/><rect x="${x+18}" y="${y+16}" width="34" height="8" rx="3" fill="#7a5232"/>`;
        g += `<g transform="translate(${x-34} ${y+14})">${person("#c0392b")}</g><g transform="translate(${x+36} ${y+18})">${person("#2f6fd0","#2c2c2c")}</g>`;
        g += tree(x-70, y-20, 0.9) + pine(x+64, y-30, 1);
      } else {
        g += tree(x-50, y-14, 1.05, r) + pine(x+30, y-30, 1.1) + tree(x+56, y+16, 0.9, r) + tree(x-8, y+30, 0.85, r);
        g += `<g><circle cx="${x-24}" cy="${y+44}" r="3" fill="#e84a3c"/><rect x="${x-25}" y="${y+44}" width="2" height="4" fill="#fff"/><circle cx="${x+10}" cy="${y-6}" r="3.5" fill="#e84a3c"/><rect x="${x+9}" y="${y-6}" width="2" height="5" fill="#fff"/></g>`;
      }
      return;
    }
    nowL[b.id] = b.lvl;
    const up = prev[b.id] && b.lvl > prev[b.id] ? " up" : "";
    const glow = `<ellipse class="gl" cx="${x}" cy="${y}" rx="112" ry="56" fill="#7fdcff22" stroke="#bff0ff" stroke-width="3"/>`;
    const skin = !b.lock && b.id === "rathaus" && /Obsidian/.test(bskin);
    const body = b.lock ? `<g opacity=".25">${(DRAW[b.id] || DRAW.bib)(x,y,1)}</g>${scaffold(x,y)}${builder(x-34,y+20)}` : (skin ? `<g class="obsidian">${(DRAW[b.id] || DRAW.bib)(x,y,b.lvl)}</g><ellipse class="gl2" cx="${x}" cy="${y-30}" rx="90" ry="70" fill="#b18cff18" pointer-events="none"/>` : (DRAW[b.id] || DRAW.bib)(x,y,b.lvl));
    g += `<g class="b${up}${selB===b.id?" sel":""}" data-id="${b.id}" tabindex="0" role="button" aria-label="${esc(b.name)}${b.lock?"":", Stufe "+b.lvl}">${glow}<g class="bd" style="transform-origin:${x}px ${y+20}px"><g transform="translate(${x} ${y}) scale(0.96) translate(${-x} ${-y})">${body}</g></g></g>`;
    lbl += plate(x, y + 40, b.name, b.lvl, b.lock, selB === b.id, zeitVon(b.lvl || 1));
    if (!b.lock && b.pct >= 85) bub += bubble(x, y - 120, "up");
  });
  const routes = [
    [[1.5,3.72],[1.5,1.5],[3.4,1.5]], [[-0.4,1.5],[1.5,1.5],[1.5,-0.4]], [[0.5,-0.4],[0.5,0.5],[-0.4,0.5]], [[2.5,3.4],[2.5,1.5],[0.5,1.5],[0.5,0.5]]
  ];
  const cols = ["#c0392b","#27ae60","#8e44ad","#d35400","#2f6fd0"];
  routes.forEach((rt,k) => {
    const d = "M" + rt.map(q => P(q[0],q[1]).map(v => v.toFixed(1)).join(",")).join(" L");
    for (let n = 0; n < 2; n++){
      const dur = 22 + k*5 + n*7;
      g += `<g>${person(cols[(k*2+n)%5], n ? "#2c2c2c" : null)}<animateMotion dur="${dur}s" begin="${-(n*dur/2)}s" repeatCount="indefinite" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="linear" path="${d}"/></g>`;
    }
  });
  // Dein Haustier läuft durchs Dorf (dreht am Wegende um)
  if (pet){ const a = P(1.5, 3.4), b = P(1.5, -0.3); g += `<g><g transform="translate(0 0)"><g transform="scale(1)"><animateTransform attributeName="transform" type="scale" values="1 1;-1 1" keyTimes="0;0.5" calcMode="discrete" dur="38s" repeatCount="indefinite"/><g transform="scale(.42) translate(-50 -92)">${pet}</g></g></g><animateMotion dur="38s" repeatCount="indefinite" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="linear" path="M${a.map(v => v.toFixed(1)).join(",")} L${b.map(v => v.toFixed(1)).join(",")}"/></g>`; }
  g += wallRing(t, true);
  fore.forEach(o => { const p = P(o[0],o[1]); g += tr() < .5 ? pine(p[0],p[1],0.9+tr()*0.3) : tree(p[0],p[1],0.8+tr()*0.3,tr); });
  g += `<g class="birds"><path d="M0,0 q6,-6 12,0 q6,-6 12,0" fill="none" stroke="#1d2a3a" stroke-width="2"/><path d="M22,14 q5,-5 10,0 q5,-5 10,0" fill="none" stroke="#1d2a3a" stroke-width="2"/><path d="M-18,18 q5,-5 10,0 q5,-5 10,0" fill="none" stroke="#1d2a3a" stroke-width="2"/></g>`;
  g += `<g class="cloud"><ellipse cx="0" cy="430" rx="170" ry="60" fill="#00000018"/><g opacity=".85"><ellipse cx="0" cy="120" rx="90" ry="30" fill="#fff"/><ellipse cx="-50" cy="128" rx="55" ry="22" fill="#fff"/><ellipse cx="40" cy="104" rx="55" ry="30" fill="#fff"/><ellipse cx="0" cy="134" rx="100" ry="14" fill="#dfe9f5"/></g></g>`;
  g += `<g class="cloud c2"><ellipse cx="0" cy="560" rx="130" ry="48" fill="#00000014"/><g opacity=".7"><ellipse cx="0" cy="70" rx="70" ry="24" fill="#fff"/><ellipse cx="38" cy="58" rx="44" ry="22" fill="#fff"/><ellipse cx="-36" cy="76" rx="40" ry="16" fill="#fff"/></g></g>`;
  const tint = {night:["#0a1a4f",.5], dusk:["#ff7a3c",.16], dawn:["#ffb36b",.12], day:["#000",0]}[phase];
  if (tint[1]) g += `<rect x="0" y="0" width="1200" height="860" fill="${tint[0]}" opacity="${tint[1]}" pointer-events="none"/>`;
  if (phase === "night" || phase === "dusk"){
    const lamps = [P(1.5,3.6),P(1.5,1.5),P(0.5,0.5),P(-0.5,1.5),P(3.5,1.5),P(2.5,3.4)];
    lamps.forEach(p => { g += `<circle cx="${p[0]}" cy="${p[1]-26}" r="46" fill="url(#lamp)" pointer-events="none"/>` + line(p,[p[0],p[1]-24],"#2a2a2a",3) + `<circle cx="${p[0]}" cy="${p[1]-26}" r="5" fill="#ffe7a3"/>`; });
    if (phase === "night") for (let k = 0; k < 22; k++){ const p = P(-0.5 + r()*4, -0.5 + r()*4); g += `<circle class="fly" style="animation-delay:${(r()*3).toFixed(1)}s" cx="${p[0].toFixed(0)}" cy="${(p[1]-20-r()*40).toFixed(0)}" r="2.2" fill="#fff6a8" pointer-events="none"/>`; }
  }
  try { localStorage.setItem("sys_base", JSON.stringify(nowL)); } catch(e) {}
  $("#village").innerHTML = VDEFS + g + bub + lbl;
  const nextT = MAT[t+1];
  $("#baseInfo").textContent = `Epoche: ${MAT[t].n}` + (nextT ? ` · ${nextT.n} ab Rathaus ${nextT.from}` : "") + ` · ${bs.filter(b => b.lock).length} Bauplätze · ${{night:"Nacht",dusk:"Abend",dawn:"Morgen",day:"Tag"}[phase]}`;
}
const VDEFS = `<defs><radialGradient id="schein"><stop offset="0" stop-color="#ffb347" stop-opacity=".55"/><stop offset=".45" stop-color="#ff9a2e" stop-opacity=".14"/><stop offset="1" stop-color="#ff8a1e" stop-opacity="0"/></radialGradient><linearGradient id="regen" x1="0" x2="1" y1="0" y2="0">${REGEN.map((c, i) => `<stop offset="${(i / 6).toFixed(3)}" stop-color="${c}"/>`).join("")}</linearGradient><radialGradient id="dunst"><stop offset="0" stop-color="#dfe6ee" stop-opacity=".5"/><stop offset="1" stop-color="#dfe6ee" stop-opacity="0"/></radialGradient><radialGradient id="wk"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".55" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#f2f7ff" stop-opacity="0"/></radialGradient><radialGradient id="wks"><stop offset="0" stop-color="#000" stop-opacity=".2"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fb4e8"/><stop offset=".5" stop-color="#2f86c8"/><stop offset="1" stop-color="#1a5f9e"/></linearGradient>
<radialGradient id="grass" cx="45%" cy="35%" r="75%"><stop offset="0" stop-color="#8fd25a"/><stop offset=".6" stop-color="#6cbb44"/><stop offset="1" stop-color="#4f9a34"/></radialGradient>
<linearGradient id="cliffL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6440"/><stop offset=".35" stop-color="#6e4c2e"/><stop offset="1" stop-color="#4a3220"/></linearGradient>
<linearGradient id="cliffR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#755434"/><stop offset=".35" stop-color="#5b3f26"/><stop offset="1" stop-color="#3c2919"/></linearGradient>
<radialGradient id="pond" cx="40%" cy="40%" r="70%"><stop offset="0" stop-color="#7fd6ff"/><stop offset="1" stop-color="#2f86c8"/></radialGradient>
${[["N", "#4fe0ff"], ["S", "#a878ff"], ["G", "#5cffac"]].map(([k, c]) => `<radialGradient id="schein${k}"><stop offset="0" stop-color="${c}" stop-opacity=".5"/><stop offset=".45" stop-color="${c}" stop-opacity=".13"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient><radialGradient id="lamp${k}"><stop offset="0" stop-color="${c}" stop-opacity=".5"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`).join("")}
<radialGradient id="lamp"><stop offset="0" stop-color="#ffd27a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
</defs>`;

function pickB(id){
  // Zweiter Tipp auf dasselbe Gebäude: zur Rubrik. Zwei schnelle Tipps hintereinander bleiben das Doppeltippen zum Vergrößern.
  if (selB === id && performance.now() - selT > 600) return zurRubrik(id);
  selB = id; selT = performance.now(); renderBase();
  if (id === "wunder") return document.dispatchEvent(new CustomEvent("regal")); // die Wunderkammer öffnet ihre Regale (v131)
  const el = document.getElementById("bc-" + id);
  // immer sichtbar zur Karte springen, auch wenn sie schon am Rand zu sehen ist
  if (el) { el.scrollIntoView({block: el.closest("#rmGeb") ? "nearest" : "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"}); el.classList.add("ziel"); }
}
// ---------- Zoomen und Verschieben (Pinch, Ziehen, Doppeltippen, Knöpfe, Strg+Mausrad) ----------
const V0 = {x:0, y:0, w:1200, h:860};
let V = {...V0}, svgEl = null, moved = 0;
function applyV(){
  V.w = Math.min(V0.w, Math.max(V0.w / 5, V.w)); V.h = V.w * V0.h / V0.w;
  V.x = Math.min(V0.w - V.w, Math.max(0, V.x)); V.y = Math.min(V0.h - V.h, Math.max(0, V.y));
  svgEl.setAttribute("viewBox", `${V.x.toFixed(1)} ${V.y.toFixed(1)} ${V.w.toFixed(1)} ${V.h.toFixed(1)}`);
  svgEl.classList.toggle("zoomed", V.w < V0.w - 1);
}
function toSvg(cx, cy){ const r = svgEl.getBoundingClientRect(); return [V.x + (cx - r.left) / r.width * V.w, V.y + (cy - r.top) / r.height * V.h]; }
function zoomAt(f, px, py){
  const w = Math.min(V0.w, Math.max(V0.w / 5, V.w / f)), k = w / V.w;
  V.x = px - (px - V.x) * k; V.y = py - (py - V.y) * k; V.w = w; applyV();
}
function initZoom(q){
  svgEl = q("#village");
  const ptrs = new Map(); let last = null;
  const fang = e => { try { if (!svgEl.hasPointerCapture(e.pointerId)) svgEl.setPointerCapture(e.pointerId); } catch(_) {} };
  svgEl.addEventListener("pointerdown", e => {
    ptrs.set(e.pointerId, [e.clientX, e.clientY]); moved = 0;
    // 28.12.2026: Der Zeiger wird erst beim Ziehen festgehalten (fang), nicht schon beim Antippen. Sonst ging im vergrößerten Dorf jeder Klick an das Bild selbst
    // statt an das Gebäude, und Antippen tat nichts (Ramsis: „klappt nicht auf dem Handy“).
    last = null;
  });
  svgEl.addEventListener("pointermove", e => {
    if (!ptrs.has(e.pointerId)) return;
    const prev = ptrs.get(e.pointerId); ptrs.set(e.pointerId, [e.clientX, e.clientY]);
    if (ptrs.size === 2){
      fang(e);
      const [a, b] = [...ptrs.values()], d = Math.hypot(a[0]-b[0], a[1]-b[1]), mid = [(a[0]+b[0])/2, (a[1]+b[1])/2];
      if (last){ const [sx, sy] = toSvg(...mid); zoomAt(d / last.d, sx, sy); const r = svgEl.getBoundingClientRect(); V.x -= (mid[0]-last.m[0]) / r.width * V.w; V.y -= (mid[1]-last.m[1]) / r.height * V.h; applyV(); }
      last = {d, m: mid}; moved += 10; e.preventDefault();
    } else if (ptrs.size === 1 && svgEl.classList.contains("zoomed")){
      const r = svgEl.getBoundingClientRect(), dx = e.clientX - prev[0], dy = e.clientY - prev[1];
      moved += Math.abs(dx) + Math.abs(dy);
      if (moved > 6) { svgEl.classList.add("drag"); fang(e); }
      V.x -= dx / r.width * V.w; V.y -= dy / r.height * V.h; applyV(); e.preventDefault();
    }
  });
  const end = e => { ptrs.delete(e.pointerId); if (ptrs.size < 2) last = null; if (!ptrs.size) svgEl.classList.remove("drag"); };
  ["pointerup","pointercancel","pointerleave"].forEach(t => svgEl.addEventListener(t, end));
  svgEl.addEventListener("click", e => { if (moved > 8) { e.stopPropagation(); e.preventDefault(); } }, true);
  svgEl.addEventListener("dblclick", e => { const [sx, sy] = toSvg(e.clientX, e.clientY); zoomAt(V.w < V0.w / 2.5 ? 0.25 : 2, sx, sy); });
  svgEl.addEventListener("wheel", e => { if (!e.ctrlKey && !svgEl.classList.contains("zoomed")) return; e.preventDefault(); const [sx, sy] = toSvg(e.clientX, e.clientY); zoomAt(Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.002)), sx, sy); }, {passive: false});
  ["gesturestart","gesturechange"].forEach(t => svgEl.addEventListener(t, e => e.preventDefault()));
  const start = () => { V = window.innerWidth < 700 ? {x: 116, y: 104, w: 968, h: 0} : {...V0}; applyV(); };
  start();
}

export function initBase(q){
  initZoom(q);
  // Offener Ausbau: Antippen spielt die Animation ab (vor allen anderen Klicks)
  const bau = e => { const g = e.target.closest("[data-bau]"); if (!g || moved > 8) return false; e.preventDefault(); e.stopImmediatePropagation(); const [id, von, bis] = g.dataset.bau.split(":"); document.dispatchEvent(new CustomEvent("dorf-bau", {detail: {id, von: +von, bis: +bis}})); return true; };
  const leute = e => { const t = e.target.closest("[data-dtier],.wk[data-bew]"); if (!t) return; e.stopImmediatePropagation(); e.preventDefault(); document.dispatchEvent(new CustomEvent("dorfleute", {detail: t.dataset.dtier ? {tier: t.dataset.dtier} : {bew: t.dataset.bew}})); };
  q("#village").addEventListener("click", leute); q("#village").addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") leute(e); });
  q("#village").addEventListener("click", bau);
  q("#village").addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") bau(e); });
  q("#village").addEventListener("click", e => { const g = e.target.closest(".b"); if (g) pickB(g.dataset.id); else if (e.target.closest(".dkm")) document.dispatchEvent(new CustomEvent("denkmal")); });
  q("#village").addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.closest(".dkm")) { e.preventDefault(); document.dispatchEvent(new CustomEvent("denkmal")); } });
  q("#village").addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.closest(".b")) { e.preventDefault(); pickB(e.target.closest(".b").dataset.id); } });
  q("#bcards").addEventListener("click", e => { const c = e.target.closest(".bc"); if (e.target.closest("[data-rubrik]")) return eintragen(e.target.closest("[data-rubrik]").dataset.rubrik);
    if (c && !e.target.closest("[data-chronik],[data-ruhm],[data-alltag],[data-regal],.kinob,.cocb")) { if (selB === c.dataset.id) return zurRubrik(selB); selB = c.dataset.id; selT = performance.now(); renderBase(); } });
}
