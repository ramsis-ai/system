// Ruhmeshalle, Rechnung ohne DOM: „Du gegen dich“ (Woche gegen den eigenen 4-Wochen-Schnitt, Monat gegen den letzten) und Bestwerte.
// Laufende Zeiträume werden nur bis zum gleichen Wochentag oder Monatstag verglichen. Hier wird nur gelesen, nichts gespeichert.
import { zeitraum, addDays } from "./engine.js?v=106";

export const WERTE = [
  {id: "xp", ic: "✨", n: "XP"}, {id: "train", ic: "💪", n: "Trainings"}, {id: "lern", ic: "📚", n: "Lernblöcke"}, {id: "auft", ic: "🎤", n: "Auftreten"},
  {id: "plan", ic: "🗓️", n: "Tagesplanungen"}, {id: "ern", ic: "🥗", n: "Ernährungstage"}, {id: "kons", ic: "💰", n: "Tage ohne Ausgaben"}
];
// Zählt [von, bis). Tage ohne Ausgaben enden einen Tag früher, weil der laufende Tag noch nicht vorbei ist (kBis).
export function zaehle(extra, von, bis, kBis = addDays(bis, -1)){
  const L = extra.log.filter(r => r.d >= von && r.d < bis), typ = (...t) => L.reduce((s, r) => s + (t.includes(r.type) ? r.qty : 0), 0);
  return {xp: Math.round(zeitraum(extra, von, bis).xp), train: typ("Training"), lern: typ("Lernblock"), auft: typ("Vortrag", "Auftreten", "Referat"), plan: typ("Planung"), ern: typ("Ernaehrung"), kons: extra.days.filter(x => x.d >= von && x.d < kBis && x.kons).length};
}
export const montag = iso => addDays(iso, -((new Date(iso + "T12:00:00Z").getUTCDay() + 6) % 7));
// Urteil: über dem Vergleich, gleichauf (weniger als ein halber Punkt, bei XP 10 %) oder darunter
function urteil(id, jetzt, alt){ const eng = id === "xp" ? alt * .1 : .499; return Math.abs(jetzt - alt) <= eng ? "gleich" : jetzt > alt ? "ueber" : "unter"; }
function zeilen(jetzt, alt, zuvor, ohneKons){
  return WERTE.filter(w => !(w.id === "kons" && ohneKons)).map(w => { const j = jetzt[w.id], a = alt[w.id], leer = !j && !a; return {...w, jetzt: j, alt: a, zuvor: zuvor ? zuvor[w.id] : null, leer, u: leer ? "" : urteil(w.id, j, a), fehlt: leer ? 0 : Math.max(0, w.id === "xp" ? Math.ceil((a - j) / 5) * 5 : Math.ceil(a - j - 1e-9))}; });
}
export function woche(extra){
  const heute = extra.today, mo = montag(heute), n = Math.round((Date.parse(heute) - Date.parse(mo)) / 864e5) + 1, erster = (extra.days[0] || {}).d || heute, V = [];
  for (let i = 1; i <= 4; i++) { const a = addDays(mo, -7 * i); if (a >= erster) V.push(zaehle(extra, a, addDays(a, n))); }
  if (!V.length) return {mo, tage: n, wochen: 0, z: []};
  const schnitt = Object.fromEntries(WERTE.map(w => [w.id, V.reduce((s, x) => s + x[w.id], 0) / V.length]));
  return {mo, tage: n, wochen: V.length, z: zeilen(zaehle(extra, mo, addDays(heute, 1)), schnitt, V[0], n === 1)};
}
export function monat(extra){
  const heute = extra.today, m0 = heute.slice(0, 8) + "01", tag = +heute.slice(8), p0 = addDays(m0, -1).slice(0, 8) + "01", erster = (extra.days[0] || {}).d || heute;
  const ende = addDays(p0, tag) < m0 ? addDays(p0, tag) : m0, lang = Math.round((Date.parse(m0) - Date.parse(p0)) / 864e5);
  if (ende <= erster) return {m0, p0, tag, da: false, z: []};
  // letzter Monat kürzer: dort zählt der ganze Monat, dann auch alle Tage ohne Ausgaben
  return {m0, p0, tag, da: true, kurz: tag > lang ? lang : 0, ab: erster > p0 ? erster : "", z: zeilen(zaehle(extra, m0, addDays(heute, 1)), zaehle(extra, p0, ende, tag > lang ? m0 : undefined), null, tag === 1)};
}
// Bestwerte über alle Jahre: [{ic, n, v, einheit, art, d}] art: tag, woche, monat, serie (d = Tag, Montag, Monat oder letzter Tag)
export function bestwerte(extra){
  const T = {}, plus = (d, x) => { if (d) T[d] = (T[d] || 0) + x; }, sub = extra.taskSub ?? 5;
  extra.log.forEach(r => plus(r.d, r.xp)); extra.tasks.forEach(t => { if (t.done) plus(t.done, t.xp); (t.subDone || []).forEach(d => plus(d, sub)); }); extra.days.forEach(x => plus(x.d, x.kxp));
  const M = {}; Object.keys(T).forEach(d => { M[d.slice(0, 7)] = (M[d.slice(0, 7)] || 0) + T[d]; });
  const max = O => Object.keys(O).sort().reduce((b, k) => O[k] > b.v + 1e-9 ? {v: O[k], d: k} : b, {v: 0, d: ""}), wo = k => max(Object.fromEntries(extra.weeks.map(w => [w.a, w[k]])));
  const serie = (k, ohneHeute) => max(Object.fromEntries(extra.days.filter(x => !(ohneHeute && x.d === extra.today)).map(x => [x.d, x[k]])));
  return [
    {ic: "⚡", n: "Bester Tag", ...max(T), einheit: "XP", art: "tag"}, {ic: "✨", n: "Beste Woche", ...wo("xp"), einheit: "XP", art: "woche"}, {ic: "🌙", n: "Bester Monat", ...max(M), einheit: "XP", art: "monat"},
    {ic: "💪", n: "Meiste Trainings", ...wo("Training"), einheit: "in einer Woche", art: "woche"}, {ic: "📚", n: "Meiste Lernblöcke", ...wo("Lernblock"), einheit: "in einer Woche", art: "woche"},
    {ic: "💰", n: "Längste Serie ohne Ausgaben", ...serie("sk", true), einheit: "Tage", art: "serie"}, {ic: "🏃", n: "Längste Bewegungsserie", ...serie("sb"), einheit: "Tage", art: "serie"}, {ic: "🗓️", n: "Längste Planungsserie", ...serie("sp"), einheit: "Tage", art: "serie"}
  ].filter(x => x.v > 0);
}
