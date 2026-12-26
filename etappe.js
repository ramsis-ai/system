// Etappen im Fleißpfad (Wunsch Ramsis 26.12.2026): wie in Handyspielen 4 kurze Level, dann ein Boss-Level.
// Ein Level ist eine echte Mini-Aufgabe von 1 bis 5 Minuten. Den Boss schlägt man nicht durch Tippen: Die Stärke kommt aus den Tagesquests der letzten 3 Tage.
// Stand in D.evClaim: "lv:<Jahr>:<Nr>" = {d, t} oder beim Boss {d, l}. Reine Rechnung.
import { addDays } from "./engine.js?v=106";

export const BEREICH = [["koerper", "Körper", "💪"], ["geist", "Geist", "🧠"], ["auftritt", "Auftreten", "🎤"], ["diszi", "Disziplin", "🔥"], ["frei", "Freizeit", "🎲"], ["finanz", "Finanzen", "🪙"]];
export const POOL = { // [Aufgabe, Minuten]
  koerper: [["10 Kniebeugen", 1], ["30 Sekunden Unterarmstütz", 1], ["2 Minuten die Hüfte dehnen", 2], ["10 tiefe Atemzüge in den Bauch, den Beckenboden dabei anspannen und lösen", 2], ["20 Sekunden auf einem Bein stehen, dann wechseln", 1], ["Ein großes Glas Wasser trinken", 1], ["15 Wadenheber an einer Treppenstufe", 1], ["1 Minute Schultern und Nacken kreisen", 1], ["5 Liegestütze, gern auf den Knien", 1], ["Einmal um den Block gehen", 5]],
  geist: [["Eine Karteikarte laut erklären, als wäre jemand neu im Fach", 2], ["Die wichtigste Idee der letzten Vorlesung in einem Satz aufschreiben", 2], ["Eine Frage notieren, die du in der nächsten Vorlesung stellst", 2], ["5 Karteikarten wiederholen", 3], ["Eine Schlagzeile von heute lesen und in einem Satz wiedergeben", 2], ["Einen Fachbegriff nachschlagen, der dir zuletzt unklar war", 3], ["Den Stoff von gestern 2 Minuten lang aus dem Kopf aufschreiben", 2], ["Die erste Seite des nächsten Textes lesen", 5]],
  auftritt: [["Einen Satz laut in Mundart sprechen", 1], ["30 Sekunden laut über deinen Tag sprechen, im Stehen", 1], ["Aufrecht hinstellen, Schultern zurück, 5 ruhige Atemzüge", 1], ["Den ersten Satz deines nächsten Vortrags laut sprechen", 1], ["Vor dem Spiegel 20 Sekunden den Blick halten und lächeln", 1], ["Heute jemandem ein ehrliches Kompliment machen", 1], ["Einen Zungenbrecher dreimal laut und deutlich sprechen", 1], ["Eine Meinung laut in zwei Sätzen begründen", 2]],
  diszi: [["Den Schreibtisch 2 Minuten aufräumen", 2], ["Die eine Aufgabe für morgen aufschreiben", 1], ["Das Handy 5 Minuten in einen anderen Raum legen", 5], ["Die Hände eincremen", 1], ["Eine überfällige Aufgabe öffnen und den ersten Schritt aufschreiben", 3], ["Die Tasche für morgen packen", 3], ["Drei Dinge wegräumen, die herumliegen", 2], ["Den Wecker für morgen stellen und das Handy weglegen", 1]],
  frei: [["Eine Cardistry-Bewegung 2 Minuten üben", 2], ["An einem Parfum riechen und drei Noten benennen", 2], ["Ein Lied hören und dabei nichts anderes tun", 4], ["Drei Dinge aufschreiben, auf die du dich diese Woche freust", 2], ["Einem Menschen schreiben, an den du lange nicht gedacht hast", 3], ["5 Minuten ans Fenster oder vor die Tür, ohne Handy", 5]],
  finanz: [["Den Kontostand ansehen", 1], ["Die Ausgaben von heute eintragen", 2], ["Ein Abo prüfen: Brauchst du es noch?", 3], ["Einen Wunsch auf die Wunschliste setzen statt ihn zu kaufen", 1], ["Den nächsten festen Abzug im Kalender nachsehen", 2]]
};
export const AM_TAG = 2; // so viele kurze Level gehen an einem Tag, damit sie nicht zur Ausweichbeschäftigung werden
const WAECHTER = [["gaukler", "Der Kartengaukler"], ["stunde", "Der Stundenschemen"], ["wyrm", "Der Tintenwyrm"], ["maske", "Der Maskenfürst"], ["schlund", "Der Goldschlund"], ["koloss", "Der Eisenkoloss"], ["flakon", "Der lebende Flakon"], ["kern", "Der Rechenkern"], ["waechter", "Der Wächter der Welten"]];
const hash = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; };
// Beute je Etappe, bewusst klein, weil bis zu 12 Etappen im Monat möglich sind: immer Essenz, jede dritte ein Seelenstein, jede sechste dazu eine Lootbox
export const lohn = e => ({essenz: 20, ...(e % 3 === 2 ? {seelen: 1} : {}), ...(e % 6 === 5 ? {box: 1} : {})});
const key = (jahr, n) => `lv:${jahr}:${n}`;
// Level n (ab 1): jedes fünfte ist ein Boss. tausch = wie oft „Andere Aufgabe“ getippt wurde
export function level(jahr, n, tausch = 0){
  const e = Math.floor((n - 1) / 5), p = (n - 1) % 5; if (p === 4) { const w = WAECHTER[e % WAECHTER.length]; return {n, e, p, boss: 1, bild: w[0], name: w[1], hp: [6, 8, 10, 12][Math.min(3, e)], l: lohn(e)}; }
  const b = BEREICH[(e * 4 + p) % BEREICH.length], L = POOL[b[0]], a = L[(hash(jahr + ":" + n) + tausch) % L.length]; return {n, e, p, bereich: b, t: a[0], min: a[1]};
}
// Stärke gegen den Boss: jede erledigte Tagesquest von heute, gestern und vorgestern ist ein Treffer
export function staerke(heute, quests){ const T = [0, 1, 2].map(i => { const d = addDays(heute, -i); return {d, q: quests(d)}; }); return {T, n: T.reduce((s, x) => s + x.q, 0)}; }
export function etappe(evClaim, heute, quests, tausch = 0){
  const jahr = heute.slice(0, 4); let n = 1; while (evClaim[key(jahr, n)]) n++;
  const L = level(jahr, n, tausch), heuteN = Object.entries(evClaim).filter(([k, c]) => k.startsWith(`lv:${jahr}:`) && c.d === heute && !c.l).length, S = L.boss ? staerke(heute, quests) : null;
  return {jahr, n, key: key(jahr, n), L, heuteN, voll: !L.boss && heuteN >= AM_TAG, S, kann: L.boss ? S.n >= L.hp : heuteN < AM_TAG, kette: [0, 1, 2, 3, 4].map(p => L.e * 5 + p + 1)};
}
