// v112: Die Kriegsfestung zählt ab Saison 2027 Clash-Tage, 1 Punkt je Tag, Startwert 5 je Woche, keine Sterne (Ramsis 28.12.2026). node tools/test/v112.mjs (erfundene Daten)
import assert from "assert";
import { festung, gebaeude, seite, STERNLOS, LEVEL_WO } from "/home/claude/system/stand.js";
import { compute, normalize } from "/home/claude/system/engine.js";
import { compareCopy, merge3 } from "/home/claude/system/merge.js";
const tage = (von, n) => Array.from({length: n}, (_, i) => { const d = new Date(von + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + i); return d.toISOString().slice(0, 10); });
let k = 0; const e = (d, a, n = 1) => ({id: "e" + (k++), d, a, n});
const grund = tage("2026-11-02", 56).flatMap(d => [e(d, "Tagesplanung gemacht"), e(d, "Lernblock (30 Min)")]), jan = tage("2027-01-01", 28), fleiss = jan.flatMap(d => [e(d, "Tagesplanung gemacht", 3), e(d, "Lernblock (30 Min)", 4)]);
const stand = (ct, heute = "2027-01-29", log = fleiss) => { const D = normalize({log: [...grund, ...log], coc: {tage: Object.fromEntries(ct.map(d => [d, 1]))}}); return compute(D, heute).extra; };
const fest = (ct, heute, log) => festung(stand(ct, heute, log), "2027-01-01"), wert = f => f.lvl * 1000 + f.pct;

// Der Vermerk überlebt normalize und kommt als Liste in der Rechnung an
assert.deepEqual(stand(["2027-01-05", "2027-01-06"]).coctage.sort(), ["2027-01-05", "2027-01-06"]);
// Prolog 2026: keine eigene Rechnung, die Festung wächst mit dem Rathaus
assert.strictEqual(festung(stand(["2026-12-20"], "2026-12-28"), ""), null);
// Saison 2027 ohne Clash-Tage: Stufe 1, nichts angefangen, Startwert 5 Tage je Woche (2026 gab es keine Clash-Tage, daraus darf kein kleineres Tempo werden)
{ const f = fest([]); console.log("ohne Clash-Tage:", JSON.stringify(f)); assert(f.lvl === 1 && f.pct === 0 && f.sterne === 0 && !f.voll); assert.strictEqual(f.tempo, "5 Tage"); assert(/noch 2,5 Tage bis Level 2/.test(f.next), f.next); assert(f.how && f.area && f.name === "Kriegsfestung"); }
// 1 Punkt je Tag: Ein Level kostet eine halbe Woche Normaltempo, also 2,5 Tage
{ const eins = fest(["2027-01-05"]), drei = fest(["2027-01-05", "2027-01-06", "2027-01-07"]);
  assert(Math.abs(eins.pct - 1 / (LEVEL_WO * 5) * 100) < 1e-6, "1 Tag = 40 % eines Levels: " + eins.pct); assert(/noch 1,5 Tage bis Level 2/.test(eins.next), eins.next);
  assert(drei.lvl === 2 && Math.abs(drei.pct - 20) < 1e-6, "3 Tage = Level 2 und 20 %: " + JSON.stringify(drei)); assert(wert(drei) > wert(eins)); }
// Tage aus 2026 und Tage in der Zukunft zählen nicht für die Saison 2027
assert.strictEqual(wert(fest(["2026-12-30", "2026-12-31"])), wert(fest([])), "Tage aus dem Prolog zählen nicht");
assert.strictEqual(wert(fest(["2027-01-05", "2027-02-20"])), wert(fest(["2027-01-05"])), "Tage nach heute zählen nicht");
assert(wert(fest(["2027-01-29"])) > wert(fest([])), "Der heutige Tag zählt sofort");
// Wie beim Kino: nie über das Rathaus hinaus, keine Sterne
{ const x = stand(jan, "2027-01-29", jan.map(d => e(d, "Tagesplanung gemacht"))), f = festung(x, "2027-01-01"), rat = gebaeude(x, "2027-01-01").find(b => b.id === "rathaus"); console.log("28 Clash-Tage:", JSON.stringify(f), "Rathaus", rat.lvl);
  assert(rat.lvl > 1, "Rathaus soll im Test über Stufe 1 liegen"); assert(f.lvl === rat.lvl && f.voll && f.sterne === 0 && f.pct === 100 && /Rathaus/.test(f.next), JSON.stringify(f)); assert(STERNLOS.has("festung")); }
// Ohne Fleiß bleibt das Rathaus auf 1 und die Festung wartet dort
{ const f = fest(jan, "2027-01-29", []); assert(f.lvl === 1 && f.voll, JSON.stringify(f)); }
// Die anderen Gebäude und das Rathaus merken von den Clash-Tagen nichts, die Festung steht nicht in der Liste
{ const a = gebaeude(stand([]), "2027-01-01"), b = gebaeude(stand(jan), "2027-01-01"); assert.deepStrictEqual(JSON.parse(JSON.stringify(b)), JSON.parse(JSON.stringify(a))); assert(!b.some(x => x.id === "festung")); }
// Chronik: ab 2027 steht die Festung mit ihrer eigenen Stufe auf der Seite, im Prolog nicht
{ const x = stand(["2027-01-05", "2027-01-06", "2027-01-07"]), s = seite(x, 2027, 9); assert.deepStrictEqual(s.g.festung, [2, 2, 0]); assert(!("festung" in seite(x, 2026, 9).g)); }
// Zweites Jahr: Dann gilt das eigene Tempo der letzten Wochen, in den Grenzen 0,5- bis 2,5-mal Startwert
{ const viel = tage("2027-11-06", 56), x = compute(normalize({log: grund, coc: {tage: Object.fromEntries(viel.map(d => [d, 1]))}}), "2028-01-10").extra, f = festung(x, "2028-01-01"); assert.strictEqual(f.tempo, "7 Tage", f.tempo); }
// Mehrere Geräte: Beide Änderungen bleiben, ein weggenommener Tag bleibt weg. Sicherung: Fehlende Clash-Tage lassen sich in einem Schritt zurückholen
{ const c = x => JSON.parse(JSON.stringify(x)), B = normalize({coc: {accts: [{id: "1", name: "M", mods: {rank: 1}, builders: []}], tage: {"2027-01-05": 1}}}), L = c(B), R = c(B), bak = c(B);
  L.coc.tage["2027-01-06"] = 1; delete R.coc.tage["2027-01-05"]; R.coc.tage["2027-01-08"] = 1; assert.deepStrictEqual(Object.keys(merge3(B, L, R).coc.tage).sort(), ["2027-01-06", "2027-01-08"]);
  bak.coc.tage["2027-01-06"] = 1; bak.coc.tage["2027-01-07"] = 1; const V = compareCopy(B, bak).filter(x => /Clash-Tage/.test(x.t)); assert(V.length === 1 && /^2 Clash-Tage/.test(V[0].t), JSON.stringify(V));
  const D = c(B); V[0].fn(D); assert.deepStrictEqual(Object.keys(D.coc.tage).sort(), ["2027-01-05", "2027-01-06", "2027-01-07"]); }
console.log("V112 OK");
