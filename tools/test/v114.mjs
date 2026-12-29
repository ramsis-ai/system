// v114: Kino-Karte auf der Stufe des Rathauses, Rang statt Level-Titel, Neustart an jedem Jahreswechsel. node tools/test/v114.mjs (erfundene Daten)
import assert from "assert";
import { gebaeude, festung, STERNLOS } from "/home/claude/system/stand.js";
import { compute, normalize, RANKS } from "/home/claude/system/engine.js";
import { merge3, dedupe, sterneAusgleich, truheAusgleich, compareCopy } from "/home/claude/system/merge.js";
const c = x => JSON.parse(JSON.stringify(x)), tage = (von, n) => Array.from({length: n}, (_, i) => { const d = new Date(von + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + i); return d.toISOString().slice(0, 10); });
let k = 0; const e = (d, a, n = 1) => ({id: "e" + (k++), d, a, n});
const grund = tage("2026-11-02", 56).flatMap(d => [e(d, "Tagesplanung gemacht"), e(d, "Lernblock (30 Min)")]), fleiss = tage("2027-01-01", 28).flatMap(d => [e(d, "Tagesplanung gemacht", 3), e(d, "Lernblock (30 Min)", 4)]);
const rech = (heute, log) => compute(normalize({log: [...grund, ...log]}), heute), haus = (id, heute, log) => gebaeude(rech(heute, log).extra, "2027-01-01").find(b => b.id === id);

// 1) Kino auf der Stufe des Rathauses: kein Stern in Aussicht. Vorher stand dort "noch … bis Bronze 1". Seit v115 zeigt der Balken, was fürs nächste Level aufgespart ist (zum Start nichts)
{ const kino = haus("kino", "2027-01-02", []), fest = festung(rech("2027-01-02", []).extra, "2027-01-01"); console.log("Kino zum Start:", kino.lvl, kino.next, kino.pct);
  assert(STERNLOS.has("kino") && kino.voll && kino.sterne === 0 && kino.pct === 0, JSON.stringify(kino)); assert(/^Steht auf der Stufe des Rathauses/.test(kino.next) && !/Bronze/.test(kino.next), kino.next); assert.strictEqual(kino.next, fest.next, "Kino und Festung sagen dasselbe"); }
// Ein Gebäude mit Sternen sammelt auf der Stufe des Rathauses weiter auf Bronze 1
{ const dojo = haus("dojo", "2027-01-02", [e("2027-01-01", "Tagesplanung gemacht")]); assert(dojo.voll && /bis Bronze 1$/.test(dojo.next), dojo.next); }
// Unter der Stufe des Rathauses zählt das Kino auf das nächste Level
{ const kino = haus("kino", "2027-01-29", fleiss); assert(!kino.voll && /^noch .* XP bis Level 2$/.test(kino.next), kino.next); }

// 2) Die Statuszeile nennt den Rang, die fünf Level-Titel gibt es nicht mehr
{ const z = rech("2027-01-29", fleiss).ch.find(r => r[0] === "Gesamtlevel"), L = +z[1]; console.log("Gesamtlevel:", z.join(" | ")); assert.strictEqual(z[2], RANKS[Math.min(5, Math.floor(L / 10))]); assert(!["Novize", "Abenteurer", "Veteran"].includes(z[2])); assert.deepStrictEqual(RANKS, ["Anwärter", "Lehrling", "Geselle", "Meister", "Großmeister", "Legende"]); }

// 3) Neustart an jedem Jahreswechsel: Am 01.01.2028 packen zwei Geräte unabhängig das Jahr 2027, das Archiv von 2026 bleibt unberührt
const fuehre = (b, l, r) => truheAusgleich(b, l, r, sterneAusgleich(b, l, r, normalize(dedupe(merge3(b, l, r)))));
const pack = (D, j, d) => { const I = D.inv; D.ui = {...(D.ui || {}), truhe: {...((D.ui || {}).truhe || {}), [j]: {d, essenz: I.essenz, seelen: I.seelen, titles: I.titles, skins: I.skins, deko: I.deko, pets: I.pets, extras: I.extras, buys: D.buys, equip: {}, dorf: {s: {}, k: {}, w: {}}, title: ""}}}; D.inv = {...I, essenz: 0, seelen: 0, titles: [], skins: [], deko: [], pets: [], extras: []}; D.buys = []; return D; };
const B = normalize({inv: {essenz: 200, seelen: 5, titles: [], skins: ["Aura: Eisblau"], deko: ["Deko: Banner"], rewards: [], pets: ["p_ei"], extras: []}, buys: [{id: "p_ei", d: "2027-03-01", p: 4, cur: "seelen"}], ui: {truhe: {2026: {d: "2027-01-01", essenz: 430, seelen: 12, pets: ["m_echse"]}}}});
{ const R = pack(c(B), 2027, "2028-01-01"); R.inv.essenz = 30; R.inv.pets = ["p_eule"]; const L = pack(c(B), 2027, "2028-01-02"); L.inv.essenz = 10; L.inv.deko = ["Deko: Laterne"];
  const M = fuehre(B, L, R), T = M.ui.truhe;
  assert.strictEqual(M.inv.essenz, 40); assert.deepStrictEqual(M.inv.pets, ["p_eule"]); assert.deepStrictEqual(M.inv.deko, ["Deko: Laterne"]); assert(!M.inv.skins.length);
  assert(T[2027].d === "2028-01-01" && T[2027].essenz === 200 && T[2027].pets.length === 1 && T[2027].deko.length === 1, JSON.stringify(T[2027])); assert(T[2026].essenz === 430 && T[2026].pets[0] === "m_echse", JSON.stringify(T[2026])); }
// Nur ein Gerät packt 2027: kein Ausgleich nötig, alles wie beim ersten Neustart
{ const R = pack(c(B), 2027, "2028-01-01"), M = fuehre(B, c(B), R); assert(M.inv.essenz === 0 && !M.inv.pets.length && M.ui.truhe[2027].essenz === 200 && M.ui.truhe[2026].essenz === 430); }
// Sicherung vom Dezember 2027 gegen den Stand vom Januar 2028: Das Inventar von 2027 liegt im Archiv und gilt nicht als fehlend
{ const cur = pack(c(B), 2027, "2028-01-01"), V = compareCopy(cur, c(B)), D = c(cur); V.filter(x => x.on).forEach(x => x.fn(D)); assert(D.inv.essenz === 0 && !D.inv.pets.length && !D.inv.skins.length && !D.inv.deko.length && !D.buys.length, JSON.stringify(V.map(x => x.t)).slice(0, 300)); }
console.log("V114 OK");
