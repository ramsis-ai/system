// Große Events (v106, Konzept von Ramsis bestätigt 25. und 26.12.2026): mehrere Wochen, drei Stufen, am Ende ein Tier, das es nur dort gibt. Reine Rechnung.
// Semester- und Prüfungsdaten stehen als feste Liste hier, weil sie jedes Jahr anders liegen. Fehlt ein Jahr, gibt es dort einfach kein Event.
import { addDays } from "./engine.js?v=106";

const re = r => x => r.test(x.a), LERN = re(/^(Lernblock|Probefragen)/), GUT = re(/^(Schlafziel|Pünktlich ins Bett|Handyfrei|Krafttraining|Ausdauer|Sport gemacht|Schrittziel|Dehnen|Beckenboden|active365)/), WEG = re(/^(Krafttraining|Ausdauer|Sport gemacht|Schrittziel|Dehnen)/);
// je = zwei Punkte sind am Tag möglich: [was zählt, Bedingung(Einträge des Tages, Zahl der Tagesquests)]
export const SAISON = [
  {id: "pruef", n: "Prüfungsphase", ic: "📖", c: "#8a6aff", tier: "e_wolf", T: [["2027-01-18", "2027-01-29"], ["2027-06-14", "2027-06-25"]], ab: [4, 8, 12],
    text: "Bewusst leicht: Lernen und Erholung zählen gleich viel. Wer in der Prüfungszeit schläft und sich bewegt, behält mehr.", je: [["Lernblock oder Karteikarten", L => L.some(LERN)], ["Schlafziel, Bewegung oder Dehnen", L => L.some(GUT)]]},
  {id: "semf", n: "Semesterstart", ic: "🦅", c: "#4ac8ff", tier: "e_adler", T: [["2027-02-22", "2027-03-07"]], ab: [6, 12, 18],
    text: "Ein guter Start macht den Rest leichter. Plane den Tag und mach einen Lernblock, mehr braucht es nicht.", je: [["Tagesplanung", L => L.some(re(/^Tagesplanung/))], ["Lernblock oder Karteikarten", L => L.some(LERN)]]},
  {id: "sommer", n: "Sommer", ic: "☀️", c: "#ff7a3a", tier: "e_feuer", von: "07-01", bis: "07-31", ab: [12, 24, 40],
    text: "Ein ganzer Monat Bewegung. Der Feuerdrache kommt nur zu dem, der dranbleibt.", je: [["Training, Schrittziel oder Dehnen", L => L.some(WEG)], ["mindestens 3 Tagesquests", (L, q) => q >= 3]]},
  {id: "semh", n: "Semesterstart", ic: "🐎", c: "#7a4aff", tier: "e_ross", T: [["2027-09-20", "2027-10-03"]], ab: [6, 12, 18],
    text: "Neues Semester, gleicher Trick: Tag planen und einen Lernblock machen.", je: [["Tagesplanung", L => L.some(re(/^Tagesplanung/))], ["Lernblock oder Karteikarten", L => L.some(LERN)]]},
  {id: "herbst", n: "Herbst", ic: "🍂", c: "#ff9a3a", tier: "e_fuchs", von: "10-16", bis: "10-31", ab: [5, 10, 15],
    text: "Draußen wird es früh dunkel. Zeit für Geschichten und ruhige Abende.", je: [["News oder ein Podcast", L => L.some(re(/^(News|Podcast)/))], ["Abendroutine oder Tagesabschluss", L => L.some(re(/^(Abendroutine|Tagesabschluss)/))]]},
  {id: "winter", n: "Winterzauber", ic: "❄️", c: "#8ad8ff", tier: "e_eis", von: "12-01", bis: "12-26", ab: [12, 24, 36],
    text: "Vom 1. Dezember bis zum zweiten Feiertag. Der Eisdrache ist das seltenste Tier des Jahres.", je: [["Training, Schrittziel oder Dehnen", L => L.some(WEG)], ["mindestens 3 Tagesquests", (L, q) => q >= 3]]}
];
const START = "2027-01-01";
// Alle Termine des Jahres und des Folgejahrs, nach Beginn sortiert
export function termine(heute){
  const j = +heute.slice(0, 4), L = []; SAISON.forEach(s => { (s.T || [j - 1, j, j + 1].map(y => [`${y}-${s.von}`, `${y}-${s.bis}`])).forEach(([von, bis]) => { if (von >= START) L.push({...s, von, bis, key: `sai:${s.id}:${von}`}); }); });
  return L.sort((a, b) => a.von < b.von ? -1 : 1);
}
export function saisonStand(ev, extra, quests){
  const Z = ev.je.map(() => 0); let tage = 0;
  for (let d = ev.von; d <= ev.bis && d <= extra.today; d = addDays(d, 1)) { const L = extra.log.filter(r => r.d === d), q = quests(d); tage++; ev.je.forEach(([, f], i) => { if (f(L, q)) Z[i]++; }); }
  const n = Z.reduce((a, b) => a + b, 0); return {n, Z, tage, st: ev.ab.filter(a => n >= a).length, max: 2 * (Math.round((Date.parse(ev.bis) - Date.parse(ev.von)) / 864e5) + 1)};
}
// Stufe 1 Essenz, Stufe 2 Lootbox, Stufe 3 das Tier. Wer es schon hat, bekommt Seelensteine
export const saisonLohn = (ev, st, inv) => st === 1 ? {essenz: 60} : st === 2 ? {box: 1} : inv.pets.includes(ev.tier) ? {seelen: 4} : {tier: ev.tier};
