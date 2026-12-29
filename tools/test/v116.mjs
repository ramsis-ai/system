// v116 (Ramsis 29.12.2026): Wunderkammer, das Haus für die Hobbys Cardistry, Mentalism, Parfüm und Brettspiele. Ab der Saison 2027 auf dem Feld (4,2), zählt die XP der Hobbys,
// Startwert 2 Einheiten zu 15 XP je Woche, mit Meistersternen. node tools/test/v116.mjs (erfundene Daten)
import assert from "assert";
import fs from "fs";
import { BUILD, gibt, imJahr, gebaeude, seite, WUNDER_AB, STERNLOS } from "/home/claude/system/stand.js";
import { compute, normalize } from "/home/claude/system/engine.js";
import { ZEIT, hoeheVon, FEUER } from "/home/claude/system/dorf.js";
const tage = (von, n) => Array.from({length: n}, (_, i) => { const d = new Date(von + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + i); return d.toISOString().slice(0, 10); });
let k = 0; const e = (d, a, n = 1) => ({id: "e" + (k++), d, a, n}), by = (G, id) => G.find(b => b.id === id), wert = b => b.lvl * 1000 + b.sterne * 100 + b.pct;
const eigene = [["Parfum-Session (riechen, lernen, vergleichen)", "Geist", "Parfum", 15], ["Neues Brett- oder Kartenspiel gespielt", "Geist", "Brettspiel", 15], ["Cardistry geübt (15 Min)", "Disziplin", "Cardistry", 15], ["Cardistry geübt", "Körper", "Fertigkeit", 10],
  ["Mentalism vorgeführt", "Auftreten", "Mentalism", 15], ["Mentalist-Folge geschaut", "Geist", "Mentalist", 5]].map(([name, skill, type, xp]) => ({name, skill, type, xp, gold: 0, hint: "", custom: true}));
const grund = tage("2026-11-02", 56).flatMap(d => [e(d, "Tagesplanung gemacht"), e(d, "Lernblock (30 Min)")]);
const rech = (heute, log) => { const D = normalize({log: [...grund, ...log]}); eigene.forEach(a => { if (!D.actions.some(x => x.name === a.name)) D.actions.push(a); }); return compute(D, heute).extra; };
const haeuser = (heute, log) => gebaeude(rech(heute, log), "2027-01-01"), leer = haeuser("2027-01-03", []);

// 1) Das Gebäude: Feld (4,2) im neuen Viertel, kein Feld doppelt, erst ab der Saison 2027, mit Sternen
{ const w = BUILD.find(b => b.id === "wunder"), F = BUILD.map(b => String(b.ij)); assert(w && String(w.ij) === "4,2" && w.ab === WUNDER_AB && WUNDER_AB === "2027-01-01" && w.name === "Wunderkammer" && !w.lock);
  assert.equal(new Set(F).size, F.length, "Feld doppelt"); assert(!gibt(w, "") && !gibt(w, "2026-12-31") && gibt(w, "2027-01-01") && gibt(w, "2028-01-01")); assert(!STERNLOS.has("wunder"));
  assert(!by(gebaeude(rech("2026-12-30", []), "", "2027-01-01"), "wunder"), "im Prolog gibt es die Wunderkammer nicht");
  const o = by(leer, "wunder"); console.log("leer:", o.lvl, o.sterne, o.pct, o.tempo, "|", o.next, "|", o.area, "|", o.how); assert(o.lvl === 1 && o.sterne === 0 && o.pct === 0 && o.tempo === "30 XP" && o.area === "Hobbys" && /Cardistry.*Mentalism.*Parfüm.*Brettspiele/.test(o.how), JSON.stringify(o)); }

// 2) Was zählt: die vier Hobby-Aktionen, die alten Boss- und Bibliotheks-Aktionen und eigene Fertigkeiten mit passendem Namen. Die Serie „Mentalist“ gehört ins Kino
{ const zaehlt = ["Cardistry geübt (30 Min)", "Mentalism geübt (30 Min)", "Parfüm getestet", "Brettspiel gespielt", "Parfum-Session (riechen, lernen, vergleichen)", "Neues Brett- oder Kartenspiel gespielt", "Cardistry geübt (15 Min)", "Cardistry geübt", "Mentalism vorgeführt"];
  for (const a of zaehlt) { const G = haeuser("2027-01-03", [e("2027-01-02", a)]), w = by(G, "wunder"); assert(wert(w) > wert(by(leer, "wunder")), a + " zählt nicht in die Wunderkammer");
    G.forEach(b => { if (b.id !== "rathaus" && b.id !== "wunder") assert(Math.abs(wert(b) - wert(by(leer, b.id))) < 1e-6, `${a} zählt doppelt (${b.id})`); }); } // auch nicht im Dojo (Fähigkeit Disziplin) und nicht in der Oper (Auftreten)
  const M = haeuser("2027-01-03", [e("2027-01-02", "Mentalist-Folge geschaut", 3)]); assert(Math.abs(wert(by(M, "wunder")) - wert(by(leer, "wunder"))) < 1e-6 && wert(by(M, "kino")) > wert(by(leer, "kino")), "Mentalist ist eine Serie");
  // Eine Einheit (15 XP) ist ein halber Stern auf Bronze 1, zwei Einheiten sind der Stern: Das Gebäude steht am 01.01. schon auf der Stufe des Rathauses
  const eins = by(haeuser("2027-01-03", [e("2027-01-02", "Brettspiel gespielt")]), "wunder"), zwei = by(haeuser("2027-01-03", [e("2027-01-02", "Brettspiel gespielt", 2)]), "wunder"); console.log("1 Einheit:", eins.lvl, eins.sterne, eins.pct, eins.next, "| 2 Einheiten:", zwei.lvl, zwei.sterne, zwei.pct, zwei.next);
  assert(eins.voll && eins.sterne === 0 && Math.round(eins.pct) === 50 && /^noch 15 XP bis Bronze 1$/.test(eins.next) && zwei.sterne === 1 && /bis Bronze 2$/.test(zwei.next), JSON.stringify([eins, zwei])); }

// 3) Startwert im ersten Quartal 2027: 30 XP je Woche, egal wie viel oder wenig 2026 geübt wurde
{ const viel = tage("2026-11-10", 45).map(d => e(d, "Cardistry geübt (15 Min)", 4)); for (const alt of [[], viel]) assert.equal(by(haeuser("2027-01-03", alt), "wunder").tempo, "30 XP");
  // Ab dem zweiten Quartal gilt das eigene Tempo, höchstens 10 % schwerer oder 20 % leichter als davor
  const q2 = by(gebaeude(rech("2027-04-10", tage("2027-01-01", 95).map(d => e(d, "Brettspiel gespielt", 1))), "2027-01-01"), "wunder"); console.log("Tempo im 2. Quartal bei täglich einer Einheit:", q2.tempo); assert.equal(q2.tempo, "33 XP"); }

// 4) Mit dem Rathaus wachsen: Level kosten eine halbe Woche (15 XP), nie über dem Rathaus, Werte lesbar
{ const G = haeuser("2027-01-20", tage("2027-01-01", 19).flatMap(d => [e(d, "Lernblock (30 Min)", 8), e(d, "Mentalism geübt (30 Min)", 2)])), w = by(G, "wunder"), r = by(G, "rathaus"); console.log("viel geübt:", "Rathaus", r.lvl, "| Wunderkammer", w.lvl, w.sterne, Math.round(w.pct), w.next);
  assert(r.lvl > 3 && w.lvl === r.lvl && w.sterne > 0 && !/NaN|undefined/.test(JSON.stringify(w)), JSON.stringify(w)); G.forEach(b => assert(b.lock || b.lvl <= r.lvl, b.id)); }

// 5) Chronik: Die Seite 2027 kennt die Wunderkammer, die Seite 2026 nicht, und alte Seiten bekommen keinen Bauplatz dafür
{ const E = rech("2027-01-20", [e("2027-01-02", "Parfüm getestet")]), s26 = seite(E, 2026, 15), s27 = seite(E, 2027, 15), bild = S => BUILD.filter(x => x.id !== "kino" && imJahr(x, S.g)).map(x => x.id);
  assert(!s26.g.wunder && s27.g.wunder && !bild(s26).includes("wunder") && bild(s27).includes("wunder") && !bild({g: {rathaus: [1, 1, 0]}}).includes("wunder")); }

// 6) Bilder: je Zeitalter drei Stufen, klein (480) und groß (960), mit Höhe und Lichtpunkten im Dorf
{ const R = "/home/claude/system/img/"; ZEIT.forEach((z, a) => z.st.forEach(nr => { for (const p of [`${z.id}/wunder_${nr}.webp`, `${z.id}/hd/wunder_${nr}.webp`]) assert(fs.existsSync(R + p) && fs.statSync(R + p).size > 8000, p + " fehlt");
    const h = hoeheVon(a, "wunder_" + nr); assert(h >= 60 && h <= 140 && h !== 110, `Höhe ${z.id} wunder_${nr}: ${h}`); }));
  ZEIT.forEach(z => { const nr = z.st[2], L = (FEUER[z.id] || {})["wunder_" + nr]; assert(Array.isArray(L) && L.length === 2 && L.every(p => p.length === 3 && Math.abs(p[0]) < 110 && Math.abs(p[1]) < 110), `Lichtpunkte ${z.id} wunder_${nr}: ${JSON.stringify(L)}`); }); }
console.log("V116 OK");
