// Fleißpfad, Fleiß-Bonus der Lootbox und Jäger-Liga (Wunsch Ramsis 26.12.2026: Seltenes durch Fleiß, dazu Ranglisten). Reine Rechnung, nichts wird gespeichert.
import { addDays } from "./engine.js?v=106";
import { naechstes } from "./extras.js?v=106";
import { montag } from "./ruhm.js?v=106";

// ---------- Fleißpfad: 1 Punkt je aktivem Tag (mindestens 3 Tagesquests), 2 bei allen fünf, dazu Wochen- und Rückkehr-Bonus. Beginnt am 01.01. jedes Jahres neu ----------
const S = (inv, name, sonst = null) => inv.skins.includes(name) ? sonst : {skin: name}, E = (inv, art, sonst = null) => { const x = naechstes(inv, art); return x ? {extra: x} : sonst; };
export const PFAD = [
  {ab: 10, r: "common", l: () => ({essenz: 60})}, {ab: 25, r: "common", l: inv => E(inv, "s", {essenz: 80})}, {ab: 45, r: "rare", w: inv => [S(inv, "Umhang: Moosgrün"), E(inv, "s"), {seelen: 2}]}, {ab: 70, r: "rare", l: inv => E(inv, "b", {essenz: 100})},
  {ab: 100, r: "epic", l: inv => ({...S(inv, "Aura: Smaragd", {essenz: 100}), titel: "Der Beharrliche"})}, {ab: 140, r: "epic", w: inv => [E(inv, "k"), E(inv, "b"), {seelen: 3}]}, {ab: 185, r: "legendary", l: inv => S(inv, "Waffe: Donnerklinge", {seelen: 2})}, {ab: 240, r: "legendary", l: inv => S(inv, "Umhang: Phönixfeder", {seelen: 3})},
  {ab: 300, r: "legendary", w: inv => [E(inv, "s"), E(inv, "k"), {seelen: 5}]}, {ab: 370, r: "mythic", l: inv => ({...S(inv, "Aura: Blutmond", {seelen: 3}), titel: "Unaufhaltsam"})}, {ab: 450, r: "mythic", l: inv => S(inv, "Waffe: Drachenzahn", {seelen: 4})}, {ab: 550, r: "divine", l: inv => ({...S(inv, "Umhang: Sternenmantel", {seelen: 6}), titel: "Legende des Fleißes"})}
];
// w = drei Belohnungen zur Wahl (was es nicht mehr gibt, fällt weg). Nach der letzten Stufe geht es alle 50 Punkte weiter
export const wahl = (x, inv) => x.w ? x.w(inv).filter(Boolean) : null;
export const stufe = i => i < PFAD.length ? PFAD[i] : {ab: PFAD[PFAD.length - 1].ab + 50 * (i - PFAD.length + 1), r: "divine", l: () => ({seelen: 3})};
// Dazu: 5 aktive Tage in einer Woche (Montag bis Sonntag) geben 2 Extrapunkte, der erste aktive Tag nach mindestens 3 Tagen Pause 1 Extrapunkt
export const WOCHE = {tage: 5, p: 2}, RUECK = {pause: 3, p: 1};
export function fleiss(extra, quests, jahr = extra.today.slice(0, 4)){
  let p = 0, aktiv = 0, voll = 0, wochen = 0, rueck = 0, pause = 0, wo = 0, i = 0;
  for (let d = jahr + "-01-01"; d <= extra.today && d.startsWith(jahr); d = addDays(d, 1)) {
    if (d === montag(d)) wo = 0; const q = quests(d); if (q < 3) { if (d < extra.today) pause++; continue; }
    aktiv++; p += q >= 5 ? 2 : 1; if (q >= 5) voll++; if (pause >= RUECK.pause && aktiv > 1) { p += RUECK.p; rueck++; } pause = 0; if (++wo === WOCHE.tage) { p += WOCHE.p; wochen++; }
  }
  while (stufe(i).ab <= p) i++;
  return {p, aktiv, voll, wochen, rueck, wo, pause, next: stufe(i), i};
}
// Lootbox: volle Tage der letzten 14 Tage (ohne heute) sichern eine Mindest-Seltenheit für eine der drei Karten
export const FBONUS = [[4, "rare"], [8, "epic"], [12, "legendary"]];
export function boxFleiss(today, voll){ let n = 0; for (let i = 1; i <= 14; i++) if (voll(addDays(today, -i))) n++; const s = FBONUS.filter(([m]) => n >= m).pop(), w = FBONUS.find(([m]) => n < m); return {n, min: s ? s[1] : "", next: w || null}; }

// ---------- Jäger-Liga: jede Woche 8 Teilnehmer. Drei Geister sind deine eigenen Wochen, vier Jäger sind erfunden und richten sich nach deinem Schnitt ----------
export const LSTART = "2027-01-04";
export const LIGEN = [{n: "Waldliga", r: "common", m: .80}, {n: "Königsliga", r: "rare", m: .92}, {n: "Eisenliga", r: "epic", m: 1.04}, {n: "Neonliga", r: "legendary", m: 1.16}, {n: "Schattenliga", r: "mythic", m: 1.28}, {n: "Götterliga", r: "divine", m: 1.4}];
export const RIVALEN = [ // k = Anteil je Wochentag, Montag zuerst
  {id: "kael", n: "Kael", t: "startet stark, lässt dann nach", k: [.25, .21, .17, .13, .10, .08, .06], bild: "koenig"}, {id: "nyra", n: "Nyra", t: "jeden Tag gleich viel", k: [.143, .143, .143, .143, .143, .143, .142], bild: "schatten"},
  {id: "torvin", n: "Torvin", t: "wacht erst am Wochenende auf", k: [.05, .07, .09, .12, .17, .25, .25], bild: "masch"}, {id: "mirell", n: "Mirell", t: "gibt mitten in der Woche alles", k: [.09, .15, .24, .22, .14, .09, .07], bild: "eis"}
];
const zufall = str => { let h = 2166136261; for (const c of str) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; }; };
export function tagesXP(extra){ const T = {}, plus = (d, x) => { if (d) T[d] = (T[d] || 0) + x; }, sub = extra.taskSub ?? 5; extra.log.forEach(r => plus(r.d, r.xp)); extra.tasks.forEach(t => { if (t.done) plus(t.done, t.xp); (t.subDone || []).forEach(d => plus(d, sub)); }); extra.days.forEach(x => plus(x.d, x.kxp)); return T; }
const DV = {}, davor = a => DV[a] || (DV[a] = addDays(a, -7));
// XP der 7 Tage einer Woche, gemerkt je Tagesliste
const WC = new WeakMap(); function wocheVon(T, a){ let m = WC.get(T); if (!m) WC.set(T, m = {}); return m[a] || (m[a] = Array.from({length: 7}, (_, i) => T[addDays(a, i)] || 0)); }
// Tabelle einer Woche. n = volle Tage, teil = Anteil des laufenden Tages (0 bis 1)
export function tabelle(T, mo, liga, n, teil, erster){
  const wo = (a, m = 7, t = 0) => { const W = wocheVon(T, a); let s = 0; for (let i = 0; i < m; i++) s += W[i]; return s + (t && m < 7 ? W[m] * t : 0); }, alt = []; for (let a = davor(mo); a >= erster && alt.length < 60; a = davor(a)) alt.push({a, xp: wo(a)});
  const vier = alt.slice(0, 4), B = Math.max(120, vier.length ? vier.reduce((s, x) => s + x.xp, 0) / vier.length : 0), best = alt.reduce((b, x) => !b || x.xp > b.xp ? x : b, null), r = zufall("liga" + mo), f = [.74, .92, 1.06, 1.24].map(x => [r(), x + (r() - .5) * .14]).sort((x, y) => x[0] - y[0]).map(x => x[1]);
  const L = [{id: "du", n: "Du", xp: wo(mo, n) + (n < 7 ? T[addDays(mo, n)] || 0 : 0), du: 1}];
  if (alt[0]) L.push({id: "g1", n: "Geist der letzten Woche", t: "du, vor einer Woche", xp: wo(alt[0].a, n, teil), geist: 1}); if (best && alt.length > 1 && best.a !== alt[0].a) L.push({id: "g2", n: "Geist deiner besten Woche", t: `du, ab ${+best.a.slice(8)}.${+best.a.slice(5, 7)}.`, xp: wo(best.a, n, teil), geist: 1});
  if (vier.length > 1) L.push({id: "g3", n: "Geist deines Schnitts", t: "du, Schnitt der letzten 4 Wochen", xp: vier.reduce((s, x) => s + wo(x.a, n, teil), 0) / vier.length, geist: 1});
  RIVALEN.forEach((v, i) => { const z = B * LIGEN[liga].m * f[i]; L.push({...v, xp: z * (v.k.slice(0, n).reduce((s, x) => s + x, 0) + (n < 7 ? v.k[n] * teil : 0)), riv: 1}); });
  L.forEach(x => { x.xp = Math.round(x.xp); }); L.sort((a, b) => b.xp - a.xp || (a.du ? -1 : b.du ? 1 : 0)); L.forEach((x, i) => { x.p = i + 1; }); return L;
}
export const AUF = 2; // Plätze 1 und 2 steigen auf, der letzte Platz steigt ab
export function liga(extra, stunde){
  const heute = extra.today, mo = montag(heute), T = tagesXP(extra), erster = montag((extra.days[0] || {}).d || heute), V = []; let l = 0, hoch = 0;
  for (let a = LSTART; a < mo; a = addDays(a, 7)) { const L = tabelle(T, a, l, 7, 0, erster), du = L.find(x => x.du), auf = du.p <= AUF && du.xp > 0 && l < LIGEN.length - 1, ab = du.p === L.length && l > 0, neu = l + (auf ? 1 : ab ? -1 : 0); V.push({mo: a, liga: l, p: du.p, von: L.length, xp: du.xp, auf, ab, neu, erst: neu > hoch}); hoch = Math.max(hoch, neu); l = neu; }
  const n = Math.round((Date.parse(heute) - Date.parse(mo)) / 864e5); return {mo, liga: l, hoch, probe: mo < LSTART, L: tabelle(T, mo, l, n, Math.min(1, stunde / 24), erster), rest: 7 - n, V};
}
export const LIGAESSENZ = [40, 25, 15]; // bewusst klein: Die Liga läuft jede Woche, und Essenz gibt es schon aus vielen Quellen
// Lohn einer fertigen Woche: Platz 1 bis 3, dazu einmalig für jede neu erreichte Liga
const NEU = [null, () => ({essenz: 80}), inv => E(inv, "s", {essenz: 120}), () => ({box: 1}), inv => E(inv, "k", {seelen: 3}), inv => S(inv, "Aura: Göttlicher Glanz", {seelen: 6})];
export function ligaLohn(w, inv){ const l = w.p <= 3 && w.xp > 0 ? {essenz: LIGAESSENZ[w.p - 1]} : {}; if (w.erst && NEU[w.neu]) { const x = NEU[w.neu](inv); if (x.essenz) l.essenz = (l.essenz || 0) + x.essenz; Object.assign(l, {...x, essenz: l.essenz || 0}); } return l; }
