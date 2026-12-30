// Charakter: Schattenjäger im Stil von Solo Leveling. Rüstung wächst mit dem Level, Skins für Umhang, Waffe und Aura.

import { MOUNTS } from "./tiere.js?v=131";

export const ARMOR = [
  {n: "Lederrüstung", from: 1, c: "#6b4a2e", d: "#4a3220", t: "#a87a4a"},
  {n: "Eisenrüstung", from: 5, c: "#6f7680", d: "#4a5059", t: "#c3c8cf"},
  {n: "Goldene Rüstung", from: 10, c: "#3a3f4a", d: "#262a33", t: "#e0b03a"},
  {n: "Kristallrüstung", from: 15, c: "#2a4f8a", d: "#1a3360", t: "#7fdcff"},
  {n: "Schattenrüstung", from: 20, c: "#2e1d47", d: "#1a1029", t: "#c084ff"}
];
export const armorOf = L => { let a = ARMOR[0]; ARMOR.forEach(x => { if (L >= x.from) a = x; }); return a; };

// Bekannte Skins. Unbekannte Namen bekommen ihren Platz aus dem Präfix (Umhang:, Waffe:, Aura:).
const KNOWN = {
  "Umhang: Purpurnacht": {slot: "umhang", c: "#5b2a86", d: "#3a1a58"},
  "Umhang: Königsrot": {slot: "umhang", c: "#9c1f2e", d: "#62121c", trim: "#e0b03a"},
  "Charakter-Skin: Schattenmantel": {slot: "umhang", c: "#1a1426", d: "#0b0812", hood: true, trim: "#c084ff"},
  "Waffe: Schattendolche": {slot: "waffe", kind: "twin", c: "#b084ff", glow: "#c084ff"},
  "Waffe: Kristallklinge": {slot: "waffe", kind: "long", c: "#bff0ff", glow: "#7fdcff"},
  "Aura: Eisblau": {slot: "aura", c: "#7fdcff"},
  "Aura: Höllenfeuer": {slot: "aura", c: "#ff5a2a"},
  // aus Vollmond-Events und von Monatsbossen (v106)
  "Umhang: Mondsilber": {slot: "umhang", c: "#c3cbe4", d: "#6a7398", trim: "#ffffff"}, "Umhang: Nachtblau": {slot: "umhang", c: "#1f2f86", d: "#0c1340", trim: "#cfd8ff"}, "Umhang: Samurai-Haori": {slot: "umhang", c: "#a01428", d: "#40060f", trim: "#e0b03a"}, "Rüstung: Samurai": {slot: "ruest", c: "#8f1f24", d: "#3a0a0c", trim: "#e0b03a"}, "Rüstung: Wolfsjäger": {slot: "ruest", c: "#6f7a5a", d: "#2c3324", trim: "#d9cfb4"}, "Rüstung: Löwengarde": {slot: "ruest", c: "#e9e4d6", d: "#1f3f9a", trim: "#e0b03a"}, "Rüstung: Luftkapitän": {slot: "ruest", c: "#6b4a2f", d: "#1b2440", trim: "#c9973f"}, "Rüstung: Neonläufer": {slot: "ruest", c: "#16181f", d: "#e040c8", trim: "#3fe0ff"}, "Rüstung: Mondschatten": {slot: "ruest", c: "#2a2140", d: "#120d20", trim: "#c9cfe6"}, "Rüstung: Blutritter": {slot: "ruest", c: "#1a1216", d: "#7a0f1c", trim: "#c9cfd6"}, "Rüstung: Seelenwächter": {slot: "ruest", c: "#5f7a62", d: "#27352c", trim: "#8dffb4"}, "Rüstung: Vulkanschmied": {slot: "ruest", c: "#3a2a22", d: "#17100d", trim: "#ff7a2a"}, "Rüstung: Nordlichtwächter": {slot: "ruest", c: "#1f6f78", d: "#0d3340", trim: "#cfe9f2"},
  "Waffe: Mondklinge": {slot: "waffe", kind: "long", c: "#fff6d0", glow: "#fff0b0"}, "Waffe: Sternenstahl": {slot: "waffe", kind: "long", c: "#d8c8ff", glow: "#b8a0ff"}, "Waffe: Katana": {slot: "waffe", kind: "long", c: "#f4f7ff", glow: "#ff6a78"},
  "Umhang: Moosgrün": {slot: "umhang", c: "#3c7a38", d: "#17361a"}, "Umhang: Phönixfeder": {slot: "umhang", c: "#e0601a", d: "#6a1c06", trim: "#ffd166"}, "Umhang: Sternenmantel": {slot: "umhang", c: "#2e1f6e", d: "#0d0830", trim: "#ffe99a"},
  "Waffe: Donnerklinge": {slot: "waffe", kind: "long", c: "#ffe680", glow: "#ffd23f"}, "Waffe: Drachenzahn": {slot: "waffe", kind: "long", c: "#fff0dc", glow: "#ff5a2a"},
  "Aura: Smaragd": {slot: "aura", c: "#3fe08a"}, "Aura: Blutmond": {slot: "aura", c: "#ff3a4a"}, "Aura: Göttlicher Glanz": {slot: "aura", c: "#ffe99a"},
  // aus den großen Events (v106)
  "Umhang: Gelehrtenrobe": {slot: "umhang", c: "#243a7a", d: "#0e1838", trim: "#d8b35a"}, "Umhang: Sommerwind": {slot: "umhang", c: "#ffb347", d: "#a04a10", trim: "#fff0b0"}, "Umhang: Winterpelz": {slot: "umhang", c: "#e8f0f8", d: "#8fa0b8", trim: "#bfe6ff"},
  "Waffe: Tintenklinge": {slot: "waffe", kind: "long", c: "#3a3a7a", glow: "#7a8aff"}, "Aura: Nordlicht": {slot: "aura", c: "#7dffd0"},
  // v118: je Denkmal ein Umhang für 12 von 12 Etappen eines Jahresziels. Sie überstehen den Neustart am Jahreswechsel (Ramsis 29.12.2026)
  "Umhang: Gipfelsturm": {slot: "umhang", c: "#5d7391", d: "#27364d", trim: "#ffffff"}, "Umhang: Goldlaub": {slot: "umhang", c: "#d4a418", d: "#6e4c06", trim: "#2f8f4e"}, "Umhang: Rampenlicht": {slot: "umhang", c: "#0e6a73", d: "#06303a", trim: "#ffe08a"},
  "Aura: Mondlicht": {slot: "aura", c: "#e4e9ff"}, "Aura: Sternenstaub": {slot: "aura", c: "#b8a0ff"}, "Aura: Kirschblüten": {slot: "aura", c: "#ff9ec4"}
};
const hashCol = s => { let h = 0; for (const ch of s) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return `hsl(${h % 360} 70% 55%)`; };
export function skinInfo(name){
  if (KNOWN[name]) return {name, ...KNOWN[name]};
  const m = name.match(/^(Umhang|Waffe|Aura)\s*:/i);
  if (m) { const slot = m[1].toLowerCase(); const c = hashCol(name); return {name, slot, c, d: c, glow: c, kind: "short"}; }
  return {name, slot: "sonst"};
}
export const SLOTS = [["umhang", "Umhang"], ["waffe", "Waffe"], ["aura", "Aura"]];

export function drawChar(level, equip){
  const A = armorOf(level);
  const U = equip.umhang ? skinInfo(equip.umhang) : {c: "#13284a", d: "#0b1a33"};
  const W = equip.waffe ? skinInfo(equip.waffe) : {kind: "short", c: "#c9d3de", glow: "#7fdcff"};
  const Au = equip.aura ? skinInfo(equip.aura).c : "#3fa9ff";
  const eye = equip.aura ? Au : "#7fdcff";
  const blade = (x, y, len, ang, col, glow, w) => `<g transform="translate(${x} ${y}) rotate(${ang})"><rect x="-3" y="-4" width="6" height="12" rx="2" fill="#3a2a1e"/><rect x="-9" y="7" width="18" height="4" rx="2" fill="${A.t}"/><path d="M-${w},11 L${w},11 L0,${11 + len} Z" fill="${col}" style="filter:drop-shadow(0 0 6px ${glow})"/><path d="M0,11 L0,${11 + len - 6}" stroke="#ffffff99" stroke-width="1.2"/></g>`;
  let weapon;
  if (W.kind === "twin") weapon = blade(140, 166, 46, -20, W.c, W.glow, 4) + blade(60, 166, 46, 20, W.c, W.glow, 4);
  else if (W.kind === "long") weapon = blade(140, 164, 92, -12, W.c, W.glow, 6);
  else weapon = blade(140, 166, 60, -16, W.c, W.glow || "#7fdcff", 5);
  const hood = U.hood, q = Math.random().toString(36).slice(2, 7);
  const M = MOUNTS[equip.mount], VB = M ? "0 0 300 290" : "0 0 200 290";
  return `<svg viewBox="${VB}" class="chr${M ? " riding" : ""}" role="img" aria-label="Dein Charakter mit ${A.n}${M ? " auf " + M.n : ""}">
<defs>
  <radialGradient id="auraG${q}" cx="50%" cy="55%" r="50%"><stop offset="0" stop-color="${Au}" stop-opacity=".55"/><stop offset=".55" stop-color="${Au}" stop-opacity=".18"/><stop offset="1" stop-color="${Au}" stop-opacity="0"/></radialGradient>
  <linearGradient id="armG${q}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${A.d}"/><stop offset=".5" stop-color="${A.c}"/><stop offset="1" stop-color="${A.d}"/></linearGradient>
  <linearGradient id="capeG${q}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${U.c}"/><stop offset="1" stop-color="${U.d}"/></linearGradient>
</defs>
${M ? `<ellipse cx="146" cy="269" rx="104" ry="10" fill="#00000088"/>` : ""}<g${M ? ' transform="translate(42 0)"' : ""}><ellipse class="aura" cx="100" cy="160" rx="95" ry="135" fill="url(#auraG${q})"/>
${[0,1,2,3,4,5].map(k => `<circle class="mote" style="animation-delay:${k * 0.7}s" cx="${40 + k * 24}" cy="${250 - (k % 3) * 30}" r="${1.6 + (k % 2)}" fill="${Au}"/>`).join("")}
${M ? "" : `<ellipse cx="100" cy="272" rx="52" ry="9" fill="#00000088"/>`}</g>
${M ? `<g class="ride">${M.back()}<g transform="translate(58 14) scale(.84)">` : ""}<g class="body">
  ${M ? `<path class="cape" d="M70,96 Q52,140 20,176 Q34,184 44,196 Q70,186 100,186 L130,96 Z" fill="url(#capeG${q})"/>${U.trim ? `<path class="cape" d="M20,176 Q34,184 44,196 Q70,186 100,186" stroke="${U.trim}" stroke-width="3" fill="none"/>` : ""}</g></g>${M.front()}<g transform="translate(58 14) scale(.84)"><g class="body">` : `<path class="cape" d="M70,96 Q60,180 52,262 Q76,252 100,266 Q124,252 148,262 Q140,180 130,96 Z" fill="url(#capeG${q})"/>
  ${U.trim ? `<path class="cape" d="M52,262 Q76,252 100,266 Q124,252 148,262" stroke="${U.trim}" stroke-width="3" fill="none"/>` : ""}
  <path d="M84,172 L80,246 L94,246 L99,176 Z" fill="#1b2230"/><path d="M116,172 L120,246 L106,246 L101,176 Z" fill="#161c28"/>
  <path d="M76,244 h20 v14 h-24 Z" fill="${A.d}"/><path d="M104,244 h20 l4,14 h-24 Z" fill="${A.d}"/>`}
  ${M ? `<path d="M88,170 L122,172 Q134,204 130,232 L112,232 Q112,206 92,186 Z" fill="#1b2230" stroke="#0a0e16" stroke-width="1.5"/><path d="M110,228 h22 l12,16 q0,5 -6,5 h-28 Z" fill="${A.d}" stroke="${A.t}" stroke-width="1.5"/>` : ""}
  <path d="M66,100 Q100,88 134,100 L126,176 L74,176 Z" fill="url(#armG${q})" stroke="${A.t}" stroke-width="1.5"/>
  <path d="M100,98 L100,170 M80,122 Q100,132 120,122 M78,146 Q100,154 122,146" stroke="${A.t}" stroke-width="1.6" fill="none" opacity=".8"/>
  <rect x="72" y="166" width="56" height="9" rx="2" fill="${A.d}" stroke="${A.t}" stroke-width="1.2"/><rect x="95" y="165" width="10" height="11" rx="2" fill="${A.t}"/>
  <path d="M66,100 L56,166 L66,170 L76,110 Z" fill="${A.d}"/><path d="M134,100 L144,166 L134,170 L124,110 Z" fill="${A.d}"/>
  <circle cx="61" cy="170" r="6" fill="#e2b48c"/><circle cx="139" cy="170" r="6" fill="#e2b48c"/>
  <ellipse cx="66" cy="102" rx="15" ry="10" fill="${A.c}" stroke="${A.t}" stroke-width="2"/><ellipse cx="134" cy="102" rx="15" ry="10" fill="${A.c}" stroke="${A.t}" stroke-width="2"/>
  ${weapon}
  <rect x="93" y="84" width="14" height="12" fill="#d9a882"/>
  <ellipse cx="100" cy="68" rx="19" ry="22" fill="#e8bf98"/>
  ${hood ? `<path d="M76,74 Q74,36 100,34 Q126,36 124,74 Q122,96 112,100 L112,78 Q100,70 88,78 L88,100 Q78,96 76,74 Z" fill="${U.c}" stroke="${U.trim || U.d}" stroke-width="1.5"/>`
         : `<path d="M80,64 Q78,40 100,40 Q124,40 121,66 Q116,52 104,54 Q96,47 88,56 Q84,60 80,64 Z" fill="#14161c"/><path d="M80,64 Q76,58 84,50" stroke="#14161c" stroke-width="5" fill="none"/>`}
  <g class="eyes"><ellipse cx="92" cy="70" rx="3.2" ry="2.2" fill="${eye}"/><ellipse cx="108" cy="70" rx="3.2" ry="2.2" fill="${eye}"/><ellipse cx="92" cy="70" rx="7" ry="4" fill="${eye}" opacity=".35"/><ellipse cx="108" cy="70" rx="7" ry="4" fill="${eye}" opacity=".35"/></g>
  <path d="M95,82 Q100,84 105,82" stroke="#8a5a40" stroke-width="1.5" fill="none"/>
</g>${M ? "</g></g>" : ""}
</svg>`;
}
