// Fleißpfad, Fleiß-Bonus der Lootbox und Jäger-Liga (Wunsch Ramsis 26.12.2026: Seltenes durch Fleiß, dazu Ranglisten). Reine Rechnung, nichts wird gespeichert.
import { addDays } from "./engine.js?v=141";
import { naechstes } from "./extras.js?v=141";
import { montag } from "./ruhm.js?v=141";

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

// ---------- Jäger-Liga (v108, Ramsis 27.12.2026): Eine Saison dauert einen Monat, jede Woche ist ein Spieltag. Auf- und Abstieg nur am Monatsende ----------
// Acht Teilnehmer: du, bis zu drei Geister (deine eigenen früheren Wochen oder Monate) und vier erfundene Jäger, die sich nach deinem Schnitt richten
export const LSTART = "2027-01-04";
export const LIGEN = [{n: "Bronzeliga", r: "common", m: .80}, {n: "Silberliga", r: "rare", m: .92}, {n: "Goldliga", r: "epic", m: 1.04}, {n: "Platinliga", r: "legendary", m: 1.16}, {n: "Diamantliga", r: "mythic", m: 1.28}, {n: "Meisterliga", r: "divine", m: 1.4}];
export const RIVALEN = [ // k = Anteil je Wochentag, Montag zuerst
  {id: "kael", n: "Kael", t: "startet stark, lässt dann nach", k: [.25, .21, .17, .13, .10, .08, .06], bild: "koenig"}, {id: "nyra", n: "Nyra", t: "jeden Tag gleich viel", k: [.143, .143, .143, .143, .143, .143, .142], bild: "schatten"},
  {id: "torvin", n: "Torvin", t: "wacht erst am Wochenende auf", k: [.05, .07, .09, .12, .17, .25, .25], bild: "masch"}, {id: "mirell", n: "Mirell", t: "gibt mitten in der Woche alles", k: [.09, .15, .24, .22, .14, .09, .07], bild: "eis"}
];
const zufall = str => { let h = 2166136261; for (const c of str) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; }; };
export function tagesXP(extra){ const T = {}, plus = (d, x) => { if (d) T[d] = (T[d] || 0) + x; }, sub = extra.taskSub ?? 5; extra.log.forEach(r => plus(r.d, r.xp)); extra.tasks.forEach(t => { if (t.done) plus(t.done, t.xp); (t.subDone || []).forEach(d => plus(d, sub)); }); extra.days.forEach(x => plus(x.d, x.kxp)); return T; }
const DV = {}, davor = a => DV[a] || (DV[a] = addDays(a, -7));
// XP der 7 Tage einer Woche, gemerkt je Tagesliste
const WC = new WeakMap(); function wocheVon(T, a){ let m = WC.get(T); if (!m) WC.set(T, m = {}); return m[a] || (m[a] = Array.from({length: 7}, (_, i) => T[addDays(a, i)] || 0)); }
// XP einer Woche: m volle Tage, dazu der Anteil t des laufenden Tages
const wo = (T, a, m = 7, t = 0) => { const W = wocheVon(T, a); let s = 0; for (let i = 0; i < m; i++) s += W[i]; return s + (t && m < 7 ? W[m] * t : 0); };
// Saison = Monat. Dazu gehören die Wochen, deren Montag in diesem Monat liegt: 4 oder 5 Spieltage. ab = frühester Spieltag, der gewertet wird
export const saisonVon = mo => mo.slice(0, 7), vorMonat = k => addDays(k + "-01", -1).slice(0, 7), nachMonat = k => addDays(k + "-01", 32).slice(0, 7);
const ST = {}; export function spieltage(key, ab = ""){ let L = ST[key]; if (!L) { L = ST[key] = []; for (let d = montag(key + "-01"); d.slice(0, 7) <= key; d = addDays(d, 7)) if (d.slice(0, 7) === key) L.push(d); } return ab ? L.filter(d => d >= ab) : L; }
// Stärke der vier Jäger. Grundlage ist dein Schnitt der vier Wochen vor der Saison: Er steht den ganzen Monat fest, eine starke erste Woche macht die Gegner also nicht sofort stärker.
// Wer von den vieren diesen Monat vorn liegt, wird je Saison gelost, jede Woche schwankt nur leicht
const frei = (aus, a) => !(aus && aus.has(a)); // v115: Eine ausgesetzte Woche zählt nirgends, auch nicht als Geist oder für die Stärke der Jäger
const basis = (T, a, erster, aus) => { let s = 0, k = 0; for (let w = davor(a); w >= erster && k < 4; w = davor(w)) { if (!frei(aus, w)) continue; s += wo(T, w); k++; } return Math.max(120, k ? s / k : 0); };
const staerke = mo => { const rs = zufall("saison" + saisonVon(mo)), rw = zufall("liga" + mo); return [.74, .92, 1.06, 1.24].map(x => [rs(), x]).sort((x, y) => x[0] - y[0]).map(x => x[1] + (rw() - .5) * .14); };
const jaeger = (T, a, liga, m, t, erster, aus) => { const B = basis(T, spieltage(saisonVon(a))[0], erster, aus), f = staerke(a); return RIVALEN.map((v, i) => B * LIGEN[liga].m * f[i] * (v.k.slice(0, m).reduce((s, x) => s + x, 0) + (m < 7 ? v.k[m] * t : 0))); };
const ordne = L => { L.forEach(x => { x.xp = Math.round(x.xp); }); L.sort((a, b) => b.xp - a.xp || (a.du ? -1 : b.du ? 1 : 0)); L.forEach((x, i) => { x.p = i + 1; }); return L; };
// Tabelle eines Spieltags (einer Woche). n = volle Tage, teil = Anteil des laufenden Tages (0 bis 1)
export function tabelle(T, mo, liga, n, teil, erster, aus = null){
  const alt = []; for (let a = davor(mo), k = 0; a >= erster && k < 60; a = davor(a), k++) if (frei(aus, a)) alt.push({a, xp: wo(T, a)});
  const vier = alt.slice(0, 4), best = alt.reduce((b, x) => !b || x.xp > b.xp ? x : b, null), J = jaeger(T, mo, liga, n, teil, erster, aus);
  const L = [{id: "du", n: "Du", xp: wo(T, mo, n) + (n < 7 ? T[addDays(mo, n)] || 0 : 0), du: 1}];
  if (alt[0]) L.push({id: "g1", n: "Geist der letzten Woche", t: "du, vor einer Woche", xp: wo(T, alt[0].a, n, teil), geist: 1}); if (best && alt.length > 1 && best.a !== alt[0].a) L.push({id: "g2", n: "Geist deiner besten Woche", t: `du, ab ${+best.a.slice(8)}.${+best.a.slice(5, 7)}.`, xp: wo(T, best.a, n, teil), geist: 1});
  if (vier.length > 1) L.push({id: "g3", n: "Geist deines Schnitts", t: "du, Schnitt der letzten 4 Wochen", xp: vier.reduce((s, x) => s + wo(T, x.a, n, teil), 0) / vier.length, geist: 1});
  RIVALEN.forEach((v, i) => L.push({...v, xp: J[i], riv: 1}));
  return ordne(L);
}
// Tabelle einer Saison: alle XP der Spieltage bis jetzt. Die Geister sind deine früheren Monate, Spieltag für Spieltag zum gleichen Zeitpunkt.
// Hatte der alte Monat weniger Spieltage, zählt für den Rest sein Wochenschnitt. mo = laufende Woche (oder der Montag nach dem letzten Spieltag)
const MON = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
export function saisonTabelle(T, key, liga, mo, n, teil, erster, ab = "", aus = null){ // aus = Spieltage, die ausgesetzt wurden (v115)
  const tage = spieltage(key, ab), lauf = tage.filter(a => a <= mo && frei(aus, a)), stand = a => a < mo ? [7, 0] : [n, teil], alt = [];
  // Geist eines früheren Monats: derselbe Spieltag wie heute. Fehlt er dort oder war er ausgesetzt, zählt der Wochenschnitt jenes Monats
  const geist = x => lauf.reduce((s, a) => { const [m, t] = stand(a), g = x.G[tage.indexOf(a)]; return s + (g && frei(aus, g) ? wo(T, g, m, t) : x.schnitt * (m + t) / 7); }, 0);
  for (let k = vorMonat(key), z = 0; alt.length < 12 && z < 60; k = vorMonat(k), z++) { const G = spieltage(k); if (G[0] < erster) break; const F = G.filter(g => frei(aus, g)); if (F.length) alt.push({k, G, schnitt: F.reduce((x, g) => x + wo(T, g), 0) / F.length}); }
  const best = alt.reduce((b, x) => !b || x.schnitt > b.schnitt ? x : b, null), drei = alt.slice(0, 3), im = k => `du, im ${MON[+k.slice(5) - 1]}`;
  const L = [{id: "du", n: "Du", xp: lauf.reduce((s, a) => { const [m] = stand(a); return s + wo(T, a, m) + (m < 7 ? T[addDays(a, m)] || 0 : 0); }, 0), du: 1}];
  if (alt[0]) L.push({id: "g1", n: "Geist des letzten Monats", t: im(alt[0].k), xp: geist(alt[0]), geist: 1}); if (best && alt.length > 1 && best.k !== alt[0].k) L.push({id: "g2", n: "Geist deines besten Monats", t: im(best.k), xp: geist(best), geist: 1});
  if (drei.length > 1) L.push({id: "g3", n: "Geist deines Schnitts", t: `du, Schnitt der letzten ${drei.length} Monate`, xp: drei.reduce((s, x) => s + geist(x), 0) / drei.length, geist: 1});
  const J = RIVALEN.map(() => 0); lauf.forEach(a => { const [m, t] = stand(a); jaeger(T, a, liga, m, t, erster, aus).forEach((x, i) => { J[i] += x; }); }); RIVALEN.forEach((v, i) => L.push({...v, xp: J[i], riv: 1}));
  return ordne(L);
}
export const AUF = 2; // Plätze 1 und 2 der Saison steigen auf, der letzte Platz steigt ab
// v115 (Ramsis 29.12.2026): Liga von Hand pausieren. extra.ligaAus = Montage der ausgesetzten Wochen. Der Spieltag fällt aus: kein Platz, keine Essenz, keine Arena-Punkte,
// und für Auf- und Abstieg zählt die Woche bei niemandem. A = ausgesetzt je Spieltag dieser Saison, pause = die laufende Woche ist ausgesetzt
// V = fertige Spieltage (Essenz für Platz 1 bis 3), S = fertige Saisons (Auf- und Abstieg), L = Tabelle der laufenden Saison, W = Tabelle des laufenden Spieltags, P = dein Platz je Spieltag dieser Saison
export function liga(extra, stunde){
  const heute = extra.today, mo = montag(heute), T = tagesXP(extra), erster = montag((extra.days[0] || {}).d || heute), V = [], SA = [], key = saisonVon(mo), probe = mo < LSTART, aus = new Set(extra.ligaAus || []); let l = 0, hoch = 0;
  const tag = (a, k) => { const L = tabelle(T, a, l, 7, 0, erster, aus), du = L.find(x => x.du); return {mo: a, liga: l, p: du.p, von: L.length, xp: du.xp, s: k}; };
  for (let k = saisonVon(LSTART); k < key; k = nachMonat(k)) {
    const G = spieltage(k, LSTART); G.forEach(a => { if (!aus.has(a)) V.push(tag(a, k)); });
    const L = saisonTabelle(T, k, l, addDays(G[G.length - 1], 7), 0, 0, erster, LSTART, aus), du = L.find(x => x.du), auf = du.p <= AUF && du.xp > 0 && l < LIGEN.length - 1, ab = du.p === L.length && l > 0, neu = l + (auf ? 1 : ab ? -1 : 0);
    SA.push({key: k, liga: l, p: du.p, von: L.length, xp: du.xp, auf, ab, neu, erst: neu > hoch, tage: G.filter(a => !aus.has(a)).length}); hoch = Math.max(hoch, neu); l = neu;
  }
  const tage = spieltage(key, probe ? "" : LSTART), n = Math.round((Date.parse(heute) - Date.parse(mo)) / 864e5), teil = Math.min(1, stunde / 24), P = tage.map(a => a < mo && !aus.has(a) ? tag(a, key) : null);
  if (!probe) P.forEach(w => { if (w) V.push(w); });
  return {mo, key, liga: l, hoch, probe, tage, st: tage.indexOf(mo), P: P.map(w => w ? w.p : 0), A: tage.map(a => !probe && aus.has(a)), pause: !probe && aus.has(mo), L: saisonTabelle(T, key, l, mo, n, teil, erster, probe ? "" : LSTART, probe ? null : aus), W: tabelle(T, mo, l, n, teil, erster, probe ? null : aus), restW: 7 - n, rest: Math.round((Date.parse(tage[tage.length - 1]) - Date.parse(heute)) / 864e5) + 7, V, S: SA};
}
export const LIGAESSENZ = [40, 25, 15]; // bewusst klein: Es gibt sie an jedem Spieltag, und Essenz kommt schon aus vielen Quellen
// Lohn eines fertigen Spieltags: Platz 1 bis 3. Lohn einer fertigen Saison (erst, neu): einmalig für jede neu erreichte Liga
const NEU = [null, () => ({essenz: 80}), inv => E(inv, "s", {essenz: 120}), () => ({box: 1}), inv => E(inv, "k", {seelen: 3}), inv => S(inv, "Aura: Göttlicher Glanz", {seelen: 6})];
export function ligaLohn(w, inv){ const l = w.p <= 3 && w.xp > 0 ? {essenz: LIGAESSENZ[w.p - 1]} : {}; if (w.erst && NEU[w.neu]) { const x = NEU[w.neu](inv); if (x.essenz) l.essenz = (l.essenz || 0) + x.essenz; Object.assign(l, {...x, essenz: l.essenz || 0}); } return l; }
