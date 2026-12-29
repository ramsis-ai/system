// Attribute und Fertigkeiten des Charakters, Rechnung ohne DOM (Ramsis 26.12.2026: 6 Attribute, darunter frei erweiterbare Fertigkeiten).
// Wert: aus allen Handlungen seit Beginn, sinkt nie. Form: letzte 4 Wochen gegen den eigenen Schnitt der 12 Wochen davor.
import { addDays } from "./engine.js?v=121";

const FREIZEIT = /Film|Kino|Folge|Staffel|Serie|Anime|Marvel|Reihen|Manga|Parf[uü]m|Spiel/i; // v115: „Parfüm getestet“ zählt wie die alte Parfum-Session zur Freizeit
export const ATTR = [
  {id: "kraft", ab: "KRA", n: "Kraft", ic: "💪", c: "#ff8a5a", f: r => /^(Krafttraining|Dehnen|Beckenboden)/.test(r.a), how: "Krafttraining, Dehnen, Beckenboden"},
  {id: "ausd", ab: "AUS", n: "Ausdauer", ic: "🏃", c: "#5dffc2", f: r => /^(Ausdauertraining|Sport gemacht|Schrittziel|Treppe)/.test(r.a), how: "Ausdauertraining, Sport, Schrittziel, Treppe"},
  {id: "char", ab: "CHA", n: "Ausstrahlung", ic: "🎤", c: "#ffd166", f: r => r.skill === "Auftreten" || /^Energizer/.test(r.a), how: "Vortrag üben und halten, Position vertreten"},
  {id: "erh", ab: "ERH", n: "Erholung", ic: "🌙", c: "#9db4ff", f: r => /^(Schlafziel|Handyfrei|Pünktlich ins Bett|Ernährungsgewohnheit|Abendroutine|active365)/.test(r.a), how: "Schlafziel, handyfrei am Abend, Ernährung, active365"},
  {id: "geist", ab: "INT", n: "Geist", ic: "🧠", c: "#7fdcff", f: r => r.skill === "Geist" && !FREIZEIT.test(r.a), how: "Lernblöcke, Karteikarten, Podcasts, News, Finanzen"},
  {id: "will", ab: "WIL", n: "Willenskraft", ic: "🔥", c: "#c084ff", f: r => r.skill === "Disziplin", how: "Planung, Impulse abfangen, Pünktlichkeit, Aufgaben, Tage ohne Ausgaben"}
];
export const ATTR_ORD = ["kraft", "ausd", "geist", "char", "will", "erh"];
const KLASSE = {"ausd kraft": "Kämpfer", "geist kraft": "Kampfgelehrter", "char kraft": "Anführer", "kraft will": "Kriegermönch", "erh kraft": "Wächter", "ausd geist": "Kundschafter", "ausd char": "Herold", "ausd will": "Waldläufer", "ausd erh": "Wanderer", "char geist": "Redner", "geist will": "Stratege", "erh geist": "Weiser", "char will": "Diplomat", "char erh": "Barde", "erh will": "Mönch"};

// Alle Punkte als Liste {d, id, p, a}: a = Handlung für „das hat am meisten beigetragen“
export function punkte(extra){
  const P = [];
  extra.log.forEach(r => { if (!r.d || !(r.xp > 0)) return; const t = ATTR.find(x => x.f(r)); if (t) P.push({d: r.d, id: t.id, p: r.xp, a: r.a.replace(/\s*\(.*\)$/, "")}); });
  extra.tasks.forEach(t => { if (t.done) P.push({d: t.done, id: "will", p: t.xp, a: "Aufgaben erledigt"}); });
  extra.days.forEach(x => { if (x.kons && x.d !== extra.today) P.push({d: x.d, id: "will", p: 5, a: "Tag ohne Ausgaben"}); });
  return P;
}
const stufe = p => Math.floor(Math.sqrt(Math.max(0, p)));
export function attribute(extra){
  const P = punkte(extra), h = extra.today, w4 = addDays(h, -27), w16 = addDays(h, -111), start = P.reduce((m, x) => x.d < m ? x.d : m, h);
  const vorTage = Math.min(84, Math.max(0, Math.round((Date.parse(w4) - Date.parse(start)) / 864e5)));
  const A = ATTR_ORD.map(id => {
    const t = ATTR.find(x => x.id === id), L = P.filter(x => x.id === id), sum = L.reduce((s, x) => s + x.p, 0), w = stufe(sum);
    const neu = L.reduce((s, x) => s + (x.d >= w4 ? x.p : 0), 0) / 4, alt = vorTage >= 14 ? L.reduce((s, x) => s + (x.d < w4 && x.d >= w16 ? x.p : 0), 0) / (vorTage / 7) : null;
    const form = alt === null ? "neu" : neu > alt * 1.12 + 1 ? "auf" : neu < alt * .85 - 1 ? "ab" : "gleich";
    return {...t, sum: Math.round(sum), w, rest: (w + 1) ** 2 - Math.floor(sum), pct: (sum - w * w) / (2 * w + 1) * 100, form, neu: Math.round(neu), alt: alt === null ? null : Math.round(alt)};
  });
  // Klasse aus den zwei stärksten Attributen, wechselt höchstens einmal im Monat (Stand am Monatsersten)
  const m0 = h.slice(0, 8) + "01", bis = P.filter(x => x.d < m0), Q = bis.length > 10 ? bis : P, s = id => Q.reduce((a, x) => a + (x.id === id ? x.p : 0), 0), top = [...ATTR_ORD].sort((a, b) => s(b) - s(a)).slice(0, 2);
  return {A, klasse: Q.length ? KLASSE[[...top].sort().join(" ")] : "", top, P};
}
export function verlauf(liste, heute, n = 6){ // Summe je Monat, ältester zuerst
  const out = []; let [y, m] = heute.split("-").map(Number);
  for (let i = 0; i < n; i++) { const k = `${y}-${String(m).padStart(2, "0")}`; out.unshift({k, p: Math.round(liste.reduce((s, x) => s + (x.d.startsWith(k) ? x.p : 0), 0))}); if (--m < 1) { m = 12; y--; } }
  return out;
}
export const beste = (liste, n = 3) => Object.entries(liste.reduce((o, x) => { o[x.a] = (o[x.a] || 0) + x.p; return o; }, {})).sort((a, b) => b[1] - a[1]).slice(0, n);

// ---------- Fertigkeiten ----------
export const SKILLS0 = [
  {id: "news", ic: "📰", n: "News", acts: ["News-Update (10 Min)"]}, {id: "podcast", ic: "🎧", n: "Podcasts", acts: ["Podcast gehört"]},
  {id: "mundart", ic: "🗣️", n: "Mundart", acts: ["Mundart (10 Min)"]}, {id: "finanz", ic: "📈", n: "Finanzwissen", acts: ["Finanzen gelernt (30 Min)"]},
  {id: "ern", ic: "🥗", n: "Ernährung", acts: ["Ernährungsgewohnheit gehalten", "__food"]}
];
const RANG = [[0, "noch offen"], [1, "Neuling"], [3, "Lehrling"], [5, "Geübt"], [8, "Könner"], [12, "Meister"], [18, "Großmeister"]];
export const skillRang = w => RANG.filter(([a]) => w >= a).pop()[1];
export function fertigkeiten(skills, extra, food){
  return (skills || SKILLS0).map(s => {
    const L = extra.log.filter(r => s.acts.includes(r.a)).map(r => ({d: r.d, p: r.qty || 1, a: r.a}));
    if (s.acts.includes("__food")) (food || []).forEach(f => { if (f.kcal > 0) L.push({d: f.d, p: 1, a: "Ernährung getrackt"}); });
    const sum = L.reduce((a, x) => a + x.p, 0), w = stufe(sum);
    return {...s, sum: Math.round(sum * 10) / 10, w, rest: Math.ceil((w + 1) ** 2 - sum), pct: (sum - w * w) / (2 * w + 1) * 100, rang: skillRang(w), L, zuletzt: L.reduce((m, x) => x.d > m ? x.d : m, "")};
  });
}
