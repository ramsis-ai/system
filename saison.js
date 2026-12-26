// Große Events (v106, Konzept von Ramsis bestätigt 25. und 26.12.2026): mehrere Wochen, drei oder vier Stufen, am Ende ein Tier, das es nur dort gibt. Reine Rechnung.
// Der Semesterstart steht als feste Liste hier, weil er jedes Jahr anders liegt. Die Prüfungsphase richtet sich nach den Terminen, die Ramsis selbst einträgt (D.termine).
import { addDays } from "./engine.js?v=106";
import { naechstes } from "./extras.js?v=106";

const re = r => x => r.test(x.a), LERN = re(/^(Lernblock|Probefragen)/), GUT = re(/^(Schlafziel|Pünktlich ins Bett|Handyfrei|Krafttraining|Ausdauer|Sport gemacht|Schrittziel|Dehnen|Beckenboden|active365)/), WEG = re(/^(Krafttraining|Ausdauer|Sport gemacht|Schrittziel|Dehnen)/);
// Belohnungen je Stufe (Ramsis 26.12.2026, 17:44): vor allem Kleidung, Bewohner, Reittiere und Begleiter, zu Jahreszeiten auch ein Gebäude-Skin. Was man schon hat, wird ersetzt
const kleid = (name, sonst = {box: 1}) => inv => inv.skins.includes(name) ? sonst : {skin: name}, skin = (key, sonst = {box: 1}) => inv => inv.extras.includes(key) ? sonst : {extra: key};
const bewohner = (sonst = {box: 1}) => inv => { const x = naechstes(inv, "b"); return x ? {extra: x} : sonst; }, tier = id => inv => inv.pets.includes(id) ? {seelen: 4} : {tier: id}, fest = l => () => l;
// je = [was zählt, Bedingung(Einträge des Tages, Zahl der Tagesquests), Punkte (sonst 1)]
export const SAISON = [
  {id: "pruef", n: "Prüfungsphase", ic: "📖", c: "#8a6aff", tier: "e_wolf", eigen: 1, ab: [], lohn: [fest({essenz: 60}), kleid("Umhang: Gelehrtenrobe"), tier("e_wolf")],
    text: "Bewusst leicht: Lernen und Erholung zählen gleich viel. Wer in der Prüfungszeit schläft und sich bewegt, behält mehr.", je: [["Lernblock oder Karteikarten", L => L.some(LERN)], ["Schlafziel, Bewegung oder Dehnen", L => L.some(GUT)], ["Prüfung geschrieben", L => L.some(re(/^Prüfung geschrieben/)), 3]]},
  {id: "semf", n: "Semesterstart", ic: "🦅", c: "#4ac8ff", tier: "e_adler", T: [["2027-02-22", "2027-03-07"]], ab: [6, 12, 18], lohn: [fest({essenz: 60}), bewohner(), tier("e_adler")],
    text: "Ein guter Start macht den Rest leichter. Plane den Tag und mach einen Lernblock, mehr braucht es nicht.", je: [["Tagesplanung", L => L.some(re(/^Tagesplanung/))], ["Lernblock oder Karteikarten", L => L.some(LERN)]]},
  {id: "sommer", n: "Sommer", ic: "☀️", c: "#ff7a3a", tier: "e_feuer", von: "07-01", bis: "07-31", ab: [10, 20, 30, 40], lohn: [fest({box: 1}), kleid("Umhang: Sommerwind"), skin("k:sonne"), tier("e_feuer")],
    text: "Ein ganzer Monat Bewegung. Der Feuerdrache kommt nur zu dem, der dranbleibt.", je: [["Training, Schrittziel oder Dehnen", L => L.some(WEG)], ["mindestens 3 Tagesquests", (L, q) => q >= 3]]},
  {id: "semh", n: "Semesterstart", ic: "🐎", c: "#7a4aff", tier: "e_ross", T: [["2027-09-20", "2027-10-03"]], ab: [6, 12, 18], lohn: [fest({essenz: 60}), kleid("Waffe: Tintenklinge"), tier("e_ross")],
    text: "Neues Semester, gleicher Trick: Tag planen und einen Lernblock machen.", je: [["Tagesplanung", L => L.some(re(/^Tagesplanung/))], ["Lernblock oder Karteikarten", L => L.some(LERN)]]},
  {id: "herbst", n: "Herbst", ic: "🍂", c: "#ff9a3a", tier: "e_fuchs", von: "10-16", bis: "10-31", ab: [5, 10, 15], lohn: [fest({essenz: 60}), skin("k:laub"), tier("e_fuchs")],
    text: "Draußen wird es früh dunkel. Zeit für Geschichten und ruhige Abende.", je: [["News oder ein Podcast", L => L.some(re(/^(News|Podcast)/))], ["Abendroutine oder Tagesabschluss", L => L.some(re(/^(Abendroutine|Tagesabschluss)/))]]},
  {id: "winter", n: "Winterzauber", ic: "❄️", c: "#8ad8ff", tier: "e_eis", von: "12-01", bis: "12-26", ab: [9, 18, 27, 36], lohn: [fest({box: 1}), kleid("Umhang: Winterpelz"), kleid("Aura: Nordlicht"), tier("e_eis")],
    text: "Vom 1. Dezember bis zum zweiten Feiertag. Der Eisdrache ist das seltenste Tier des Jahres.", je: [["Training, Schrittziel oder Dehnen", L => L.some(WEG)], ["mindestens 3 Tagesquests", (L, q) => q >= 3]]}
];
const START = "2027-01-01";
// Prüfungen mit höchstens 45 Tagen Abstand gehören zu einer Phase. Sie beginnt am eingetragenen Tag (Ende der Vorlesungen), sonst 14 Tage vor der ersten Prüfung
export function pruefPhasen(t0){
  const t = t0 || {}, d = [...new Set((t.pruef || []).map(x => x.d).filter(Boolean))].sort(), G = []; d.forEach(x => { const g = G[G.length - 1]; if (g && x <= addDays(g[g.length - 1], 45)) g.push(x); else G.push([x]); });
  return G.map(g => { const ab = t.ab && t.ab < g[0] && t.ab >= addDays(g[0], -60) ? t.ab : addDays(g[0], -14), bis = g[g.length - 1], tage = Math.round((Date.parse(bis) - Date.parse(ab)) / 864e5) + 1; return {von: ab, bis, d: g, key: `sai:pruef:${bis.slice(0, 4)}-${+bis.slice(5, 7) < 5 ? 1 : +bis.slice(5, 7) < 9 ? 2 : 3}`, ab: [.3, .6, .95].map(f => Math.max(1, Math.round(tage * f)))}; });
}
// Alle Termine des Jahres und des Folgejahrs, nach Beginn sortiert
export function termine(heute, eigene){
  const j = +heute.slice(0, 4), L = []; SAISON.forEach(s => { if (s.eigen) { pruefPhasen(eigene).forEach(p => { if (p.bis >= START) L.push({...s, ...p}); }); return; } (s.T || [j - 1, j, j + 1].map(y => [`${y}-${s.von}`, `${y}-${s.bis}`])).forEach(([von, bis]) => { if (von >= START) L.push({...s, von, bis, key: `sai:${s.id}:${von}`}); }); });
  return L.sort((a, b) => a.von < b.von ? -1 : 1);
}
export function saisonStand(ev, extra, quests){
  const Z = ev.je.map(() => 0); let tage = 0;
  for (let d = ev.von; d <= ev.bis && d <= extra.today; d = addDays(d, 1)) { const L = extra.log.filter(r => r.d === d), q = quests(d); tage++; ev.je.forEach(([, f], i) => { if (f(L, q)) Z[i]++; }); }
  const n = Z.reduce((a, b, i) => a + b * (ev.je[i][2] || 1), 0); return {n, Z, tage, st: ev.ab.filter(a => n >= a).length};
}
export const saisonLohn = (ev, st, inv) => ev.lohn[st - 1](inv);
