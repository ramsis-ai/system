// v110: Akademie (Studium und Karriere) ab der Saison 2027 im neuen Viertel (Feld 4,1), das Radio bleibt, Bibliothek ohne die Lern-Aktionen. node tools/test/v110.mjs (erfundene Daten)
import assert from "assert";
import { BUILD, gibt, nachfolger, imJahr, gebaeude, seite, AKAD, AKAD_AB } from "/home/claude/system/stand.js";
import { compute, normalize } from "/home/claude/system/engine.js";
import { WEIT, ZEIT } from "/home/claude/system/dorf.js";
const ids = von => BUILD.filter(b => gibt(b, von)).map(b => b.id);
assert(ids("").includes("radio") && !ids("").includes("akad")); assert(ids("2027-01-01").includes("akad") && ids("2027-01-01").includes("radio")); // das Radio bleibt, die Akademie kommt dazu
assert.equal(ids("").length, 12); assert.equal(ids("2027-01-01").length, 14); // v116: dazu die Wunderkammer
{ const F = BUILD.map(b => String(b.ij)); assert.equal(new Set(F).size, F.length, "Feld doppelt"); assert(!F.includes("3,2") && !F.includes("1,3") && !F.includes("2,3") && !F.includes("3,3"), "Festung und Denkmäler bleiben frei"); assert.equal(String(BUILD.find(b => b.id === "akad").ij), "4,1"); }
assert.equal(nachfolger("radio", "2027-01-01"), "radio"); assert.equal(nachfolger("akad", "2027-01-01"), "akad"); assert.equal(nachfolger("akad", ""), "akad"); assert.equal(nachfolger("gibtsnicht", ""), "gibtsnicht");
assert(AKAD.test("Lernblock (30 Min)") && AKAD.test("Probefragen / Karteikarten") && AKAD.test("Vorlesung besucht") && AKAD.test("Prüfung geschrieben") && AKAD.test("Abgabe eingereicht") && AKAD.test("Schritt Auslandssemester"));
assert(!AKAD.test("Podcast gehört") && !AKAD.test("Vortrag geübt + aufgenommen") && !AKAD.test("Finanzen gelernt (30 Min)") && !AKAD.test("Sachbuch gelesen (30 Min)"));
// Daten: im Dezember 2026 Podcasts und Lernblöcke, im Januar 2027 in Woche 1 nur Lernen, in Woche 2 nur Podcasts
const tage = (von, n) => Array.from({length: n}, (_, i) => { const d = new Date(von + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + i); return d.toISOString().slice(0, 10); });
let k = 0; const log = [];
tage("2026-11-02", 56).forEach((d, i) => { log.push({id: "p" + (k++), d, a: "Podcast gehört", n: 1}); if (i % 2 === 0) log.push({id: "l" + (k++), d, a: "Lernblock (30 Min)", n: 1}); log.push({id: "m" + (k++), d, a: "Tagesplanung gemacht", n: 1}); });
const mit = L => compute(normalize({log: [...log, ...L]}), "2027-01-20").extra;
const lern = tage("2027-01-01", 7).flatMap(d => [0, 1, 2, 3].map(() => ({id: "x" + (k++), d, a: "Lernblock (30 Min)", n: 1}))), pod = tage("2027-01-08", 7).flatMap(d => [0, 1, 2, 3].map(() => ({id: "y" + (k++), d, a: "Podcast gehört", n: 1}))), plan = tage("2027-01-01", 14).map(d => ({id: "z" + (k++), d, a: "Tagesplanung gemacht", n: 1}));
// Prolog 2026: Radio da, Akademie gibt es nicht, die Bibliothek zählt wie bisher alles aus „Geist“
let E = mit([]), P = gebaeude(E, ""), by = (G, id) => G.find(b => b.id === id);
assert(by(P, "radio") && !by(P, "radio").lock && !by(P, "akad")); assert(by(P, "bib").area === "Geist und Lernen" && by(P, "bib").raw > 1);
// Saison 2027, nur gelernt: die Akademie wächst, die Bibliothek bleibt stehen
E = mit([...lern, ...plan]); let G = gebaeude(E, "2027-01-01"), a = by(G, "akad"), b = by(G, "bib");
console.log("nur gelernt:", "akad", a.lvl, a.sterne, Math.round(a.pct), a.next, "| bib", b.lvl, b.sterne, Math.round(b.pct), b.next, "| Tempo", a.tempo, b.tempo);
assert(a && !a.lock && by(G, "radio")); assert(a.lvl > 1 || a.sterne > 0 || a.pct > 0, "Akademie zählt Lernblöcke"); assert(b.lvl === 1 && b.sterne === 0 && b.pct === 0, "Bibliothek zählt keine Lernblöcke mehr");
assert(b.area === "Bücher und Wissen" && a.area === "Studium und Karriere" && /XP/.test(a.next) && /XP/.test(a.tempo));
// nur Podcasts: seit v111 wächst nur das Radio, Bibliothek und Akademie bleiben stehen
E = mit([...pod, ...plan]); G = gebaeude(E, "2027-01-01"); a = by(G, "akad"); b = by(G, "bib");
console.log("nur Podcasts:", "akad", a.lvl, a.sterne, Math.round(a.pct), "| bib", b.lvl, b.sterne, Math.round(b.pct));
assert(a.lvl === 1 && a.sterne === 0 && a.pct === 0, "Akademie zählt keine Podcasts"); assert(b.lvl === 1 && b.sterne === 0 && b.pct === 0, "Bibliothek zählt seit v111 keine Podcasts"); { const ra = by(G, "radio"); assert(ra.lvl > 1 || ra.sterne > 0 || ra.pct > 0, "Radio zählt Podcasts"); }
// kein Gebäude über dem Rathaus, Werte lesbar
E = mit([...lern, ...pod, ...plan]); G = gebaeude(E, "2027-01-01"); const r = by(G, "rathaus"); G.forEach(x => { assert(x.lock || x.lvl <= r.lvl, x.id); assert(!/NaN|undefined/.test(JSON.stringify(x)), x.id); });
// Chronik: 2026 mit Radio und ohne Akademie, 2027 mit beiden. Das Jahresbild zeigt die Akademie nur, wenn die Seite sie kennt
const s26 = seite(E, 2026, 15), s27 = seite(E, 2027, 15); assert(s26.g.radio && !s26.g.akad && s27.g.akad && s27.g.radio);
const bild = S => BUILD.filter(x => x.id !== "kino" && imJahr(x, S.g)).map(x => x.id); assert(bild(s26).includes("radio") && !bild(s26).includes("akad") && bild(s27).includes("akad") && bild(s27).includes("radio"));
assert(bild({g: {rathaus: [1, 1, 0]}}).includes("radio") && !bild({g: {rathaus: [1, 1, 0]}}).includes("akad")); // alte Seiten: kein Bauplatz für die Akademie
assert(WEIT >= 0 && WEIT < ZEIT.length);
// Jedes Gebäude hat in jedem Zeitalter alle drei Bilder, klein und groß (28.12.2026: Dem Radio im Königreich fehlte das dritte, die Datei hieß k_radio_5.webp)
import { existsSync } from "fs";
const fehlt = []; ZEIT.forEach(z => BUILD.concat([{id: "festung"}]).forEach(b => z.st.forEach(n => ["", "hd/"].forEach(d => { const f = `/home/claude/system/img/${z.id}/${d}${b.id}_${n}.webp`; if (!existsSync(f)) fehlt.push(f); }))));
assert.deepEqual(fehlt, []);
// Gelände und Vordergrund für jedes Zeitalter
ZEIT.forEach(z => ["gelaende", "vorn"].forEach(n => assert(existsSync(`/home/claude/system/img/${z.id}/${n}.webp`), z.id + " " + n)));
console.log("V110 OK");
