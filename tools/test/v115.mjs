// v115 (Ramsis 29.12.2026): Kino und Festung sparen auf, Monatsboss in der Arena, Liga pausieren, Hobby-Aktionen, Mitnahme aus einem Event über den Jahreswechsel. node tools/test/v115.mjs (erfundene Daten)
import assert from "assert";
import { gebaeude, festung, ARENA_MONAT } from "/home/claude/system/stand.js";
import { compute, normalize, DEFAULT_ACTIONS } from "/home/claude/system/engine.js";
import { liga } from "/home/claude/system/fleiss.js";
import { merge3, dedupe, sterneAusgleich, truheAusgleich } from "/home/claude/system/merge.js";
import { punkte } from "/home/claude/system/werte.js";
const c = x => JSON.parse(JSON.stringify(x)), tage = (von, n) => Array.from({length: n}, (_, i) => { const d = new Date(von + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + i); return d.toISOString().slice(0, 10); });
let k = 0; const e = (d, a, n = 1) => ({id: "e" + (k++), d, a, n}), by = (G, id) => G.find(b => b.id === id), wert = b => b.lvl * 1000 + b.sterne * 100 + b.pct;
const anime = {name: "Anime-Folge geschaut", skill: "Geist", type: "Anime", xp: 5, gold: 0, hint: "", custom: true};
const grund = tage("2026-11-02", 56).flatMap(d => [e(d, "Tagesplanung gemacht"), e(d, "Lernblock (30 Min)")]);
const rech = (heute, log, mehr = {}) => { const D = normalize({log: [...grund, ...log], ...mehr}); D.actions.push(anime); return compute(D, heute).extra; };
const haus = (id, heute, log, mehr) => by(gebaeude(rech(heute, log, mehr), "2027-01-01"), id), rat = (heute, log) => by(gebaeude(rech(heute, log), "2027-01-01"), "rathaus").lvl;

// 1) Kino auf der Stufe des Rathauses spart auf, höchstens für ein Level. Ein Level kostet hier 5 XP (halbe Woche bei 10 XP je Woche)
{ const leer = haus("kino", "2027-01-01", []); assert(leer.voll && leer.pct === 0 && /^Steht auf der Stufe des Rathauses/.test(leer.next) && /aufgespart/.test(leer.next), leer.next);
  const viel = [e("2027-01-01", "Anime-Folge geschaut", 6)], k1 = haus("kino", "2027-01-01", viel); console.log("Kino spart:", k1.lvl, Math.round(k1.pct), k1.next);
  assert(rat("2027-01-01", viel) === 1 && k1.lvl === 1 && k1.voll && k1.pct === 100 && /^Das nächste Level ist aufgespart/.test(k1.next) && k1.sterne === 0, JSON.stringify(k1));
  // Das Rathaus steigt am 02.01. auf Level 2 (100 XP): Das aufgesparte Level kommt, der Rest über ein Level hinaus ist verfallen
  const dann = [...viel, e("2027-01-02", "Lernblock (30 Min)", 4)], k2 = haus("kino", "2027-01-02", dann); console.log("Kino nach Rathaus 2:", k2.lvl, Math.round(k2.pct), k2.next);
  assert(rat("2027-01-02", dann) === 2 && k2.lvl === 2 && k2.voll && k2.pct === 0, JSON.stringify(k2));
  // Ohne Vorrat bleibt das Kino stehen, wenn das Rathaus steigt
  const ohne = haus("kino", "2027-01-02", [e("2027-01-02", "Lernblock (30 Min)", 4)]); assert(ohne.lvl === 1 && !ohne.voll, JSON.stringify(ohne)); }
// Festung: 1 Punkt je Clash-Tag bei 5 Tagen je Woche. Ein Tag spart 0,2 von 0,5 Wochen auf, es fehlen 1,5 Tage. Fünf Tage füllen genau ein Level, mehr geht nicht
{ const f1 = festung(rech("2027-01-01", [], {coc: {tage: {"2027-01-01": 1}}}), "2027-01-01"); console.log("Festung spart:", f1.lvl, Math.round(f1.pct), f1.next);
  assert(f1.voll && Math.round(f1.pct) === 40 && /aufgespart: noch 1,5 Tage$/.test(f1.next), JSON.stringify(f1));
  const T5 = Object.fromEntries(tage("2027-01-01", 5).map(d => [d, 1])), f5 = festung(rech("2027-01-05", [], {coc: {tage: T5}}), "2027-01-01"); assert(f5.lvl === 1 && f5.pct === 100 && /^Das nächste Level ist aufgespart/.test(f5.next), JSON.stringify(f5));
  const f6 = festung(rech("2027-01-06", [e("2027-01-06", "Lernblock (30 Min)", 4)], {coc: {tage: T5}}), "2027-01-01"); assert(f6.lvl === 2 && f6.voll && f6.pct === 0, JSON.stringify(f6)); }
// Ein Gebäude mit Sternen sammelt weiter auf Bronze 1, daran ändert sich nichts
{ const dojo = haus("dojo", "2027-01-02", [e("2027-01-01", "Tagesplanung gemacht")]); assert(dojo.voll && /bis Bronze 1$/.test(dojo.next), dojo.next); }

// 2) Monatsboss: 4 Punkte in der Arena am Tag des Sieges, Startwert 3 Punkte je Woche
{ const log = tage("2027-01-01", 20).map(d => e(d, "Lernblock (30 Min)", 4)), ohne = rech("2027-01-20", log), mit = rech("2027-01-20", log); mit.bosstage = ["2027-01-15"];
  const a0 = by(gebaeude(ohne, "2027-01-01"), "arena"), a1 = by(gebaeude(mit, "2027-01-01"), "arena"); console.log("Arena ohne/mit Monatsboss:", a0.lvl, a0.sterne, Math.round(a0.pct), "|", a1.lvl, a1.sterne, Math.round(a1.pct), "| Tempo", a1.tempo);
  assert(ARENA_MONAT === 4 && a1.tempo === "3 Punkte" && /Monatsboss besiegt \(4 Punkte\)/.test(a1.how), JSON.stringify(a1)); assert(wert(a1) > wert(a0), "Monatsboss zählt in die Arena");
  const morgen = rech("2027-01-20", log); morgen.bosstage = ["2027-01-21"]; assert(Math.abs(wert(by(gebaeude(morgen, "2027-01-01"), "arena")) - wert(a0)) < 1e-6, "ein Tag in der Zukunft zählt nicht"); }

// 3) Liga pausieren: Der Spieltag fällt aus. Kein Platz, keine Essenz (fehlt in V), keine Arena-Punkte, und in der Saison-Tabelle zählt die Woche bei niemandem
{ const log = tage("2027-01-04", 21).flatMap(d => [e(d, "Lernblock (30 Min)", 12), e(d, "Krafttraining", 1)]), heute = "2027-01-20";
  const frei = rech(heute, log), l0 = liga(frei, 12); assert(!l0.probe && l0.tage.join() === "2027-01-04,2027-01-11,2027-01-18,2027-01-25" && l0.st === 2 && !l0.pause && l0.A.every(x => !x), JSON.stringify(l0.tage));
  assert(l0.V.map(w => w.mo).join() === "2027-01-04,2027-01-11", JSON.stringify(l0.V));
  const E = rech(heute, log, {ui: {ligaAus: {"2027-01-11": 1}}}); assert.deepStrictEqual(E.ligaAus, ["2027-01-11"]);
  const l1 = liga(E, 12), du0 = l0.L.find(x => x.du), du1 = l1.L.find(x => x.du); console.log("Liga ohne/mit Pause: XP", du0.xp, du1.xp, "| Spieltage gewertet", l0.V.length, l1.V.length, "| Plätze", l1.P.join());
  assert(l1.V.map(w => w.mo).join() === "2027-01-04" && l1.A.join() === "false,true,false,false" && l1.P[1] === 0 && !l1.pause, JSON.stringify([l1.V, l1.A, l1.P]));
  assert(du1.xp < du0.xp && l1.L.every((x, i) => x.xp <= l0.L.find(y => y.id === x.id).xp), "die ausgesetzte Woche zählt bei niemandem");
  const a0 = by(gebaeude(frei, "2027-01-01"), "arena"), a1 = by(gebaeude(E, "2027-01-01"), "arena"); assert(l0.V[1].p > 3 || wert(a1) < wert(a0), "ausgesetzter Spieltag bringt keine Arena-Punkte");
  // Laufende Woche ausgesetzt
  const l2 = liga(rech(heute, log, {ui: {ligaAus: {"2027-01-18": 1}}}), 12); assert(l2.pause && l2.A[2] && l2.V.length === 2 && l2.L.find(x => x.du).xp < du0.xp, JSON.stringify([l2.pause, l2.A]));
  // Ganzer Monat ausgesetzt: kein Auf- und kein Abstieg
  const alle = Object.fromEntries(["2027-01-04", "2027-01-11", "2027-01-18", "2027-01-25"].map(d => [d, 1])), l3 = liga(rech("2027-02-03", log, {ui: {ligaAus: alle}}), 12), s = l3.S[0];
  assert(s && s.key === "2027-01" && !s.auf && !s.ab && s.tage === 0 && s.xp === 0 && l3.liga === 0 && !l3.V.length, JSON.stringify(s)); }
// Geister am gleichen Spieltag: Ist im Februar Spieltag 2 ausgesetzt, tritt der Geist des Januars mit seinen Wochen 1 und 3 an, nicht mit 1 und 2
{ const jan = tage("2027-01-04", 28).map((d, i) => e(d, "Lernblock (30 Min)", 2 + 3 * Math.floor(i / 7))), feb = tage("2027-02-01", 21).map(d => e(d, "Lernblock (30 Min)", 4)), heute = "2027-02-22";
  const a = liga(rech(heute, [...jan, ...feb]), 0), b = liga(rech(heute, [...jan, ...feb], {ui: {ligaAus: {"2027-02-08": 1}}}), 0), g = l => l.L.find(x => x.id === "g1").xp, w = mo => a.V.find(x => x.mo === mo).xp;
  console.log("Geist des Januars ohne/mit Pause am 2. Spieltag:", g(a), g(b), "| Januar-Wochen", ["2027-01-04", "2027-01-11", "2027-01-18"].map(w).join());
  assert(a.key === "2027-02" && a.st === 3 && g(a) === w("2027-01-04") + w("2027-01-11") + w("2027-01-18") && g(b) === w("2027-01-04") + w("2027-01-18"), JSON.stringify([g(a), g(b)])); }
// Eine ausgesetzte Woche zählt nirgends: nicht als Geist der letzten Woche und nicht für die Stärke der vier Jäger in der nächsten Saison
{ const viel = d => e(d, "Lernblock (30 Min)", 10), log = [...tage("2026-12-28", 14).map(viel), ...tage("2027-01-18", 21).map(viel)], P = {ui: {ligaAus: {"2027-01-11": 1}}}; // die Woche ab 11.01. ist fast leer
  const g1 = l => l.W.find(x => x.id === "g1").xp, a = liga(rech("2027-01-20", log), 12), b = liga(rech("2027-01-20", log, P), 12); console.log("Geist der letzten Woche ohne/mit Pause:", g1(a), g1(b));
  assert(g1(b) > g1(a), "die ausgesetzte schwache Woche ist kein Geist");
  const riv = l => l.W.filter(x => x.riv).reduce((s, x) => s + x.xp, 0), c = liga(rech("2027-02-03", log), 12), d = liga(rech("2027-02-03", log, P), 12); console.log("Jäger im Februar ohne/mit Pause im Januar:", riv(c), riv(d), "| Liga", c.liga, d.liga);
  assert(c.liga !== d.liga || riv(d) > riv(c), "die ausgesetzte schwache Woche macht die Jäger nicht leichter"); }

// 4) Hobby-Aktionen: Üben je 30 Minuten, Testen und Spielen je Mal, alle 15 XP. Sie zählen ins Rathaus und seit v116 in die Wunderkammer, sonst nirgends
{ const H = [["Cardistry geübt (30 Min)", "Cardistry"], ["Mentalism geübt (30 Min)", "Mentalism"], ["Parfüm getestet", "Parfum"], ["Brettspiel gespielt", "Brettspiel"]];
  H.forEach(([n, t]) => { const a = DEFAULT_ACTIONS.find(x => x.name === n); assert(a && a.xp === 15 && a.type === t && a.skill === "Geist", n); });
  const X = rech("2027-01-03", H.map(([n]) => e("2027-01-02", n, 2))), L = X.log.filter(r => r.d === "2027-01-02"); assert(L.length === 4 && L.every(r => r.xp === 30), JSON.stringify(L.map(r => r.xp)));
  const G = gebaeude(X, "2027-01-01"), o = gebaeude(rech("2027-01-03", []), "2027-01-01"); G.forEach(b => { if (b.id !== "rathaus" && b.id !== "wunder") assert(Math.abs(wert(b) - wert(by(o, b.id))) < 1e-6, b.id + " zählt Hobbys mit"); }); assert(wert(by(G, "rathaus")) > wert(by(o, "rathaus")) && wert(by(G, "wunder")) > wert(by(o, "wunder")));
  // Attribut Geist: Üben zählt, Parfüm und Brettspiel sind Freizeit wie die alte Parfum-Session und zählen dort nicht
  const A = punkte(X).filter(p => p.d === "2027-01-02" && p.id === "geist").map(p => p.a).sort(); assert.deepStrictEqual(A, ["Cardistry geübt", "Mentalism geübt"], JSON.stringify(A)); }

// 5) Zwei Geräte packen unabhängig, beide haben 60 Essenz aus der Prüfungsphase mitgenommen: Die 60 zählen nur einmal
{ const fuehre = (b, l, r) => truheAusgleich(b, l, r, sterneAusgleich(b, l, r, normalize(dedupe(merge3(b, l, r)))));
  const B = normalize({inv: {essenz: 430, seelen: 5, titles: [], skins: ["Umhang: Gelehrtenrobe", "Aura: Eisblau"], deko: [], rewards: [], pets: [], extras: []}});
  const pack = (D, d) => { const I = D.inv; D.ui = {...D.ui, truhe: {2026: {d, essenz: 370, seelen: 5, titles: [], skins: ["Aura: Eisblau"], deko: [], pets: [], extras: [], buys: [], equip: {}, dorf: {s: {}, k: {}, w: {}}, title: "", mit: {essenz: 60, seelen: 0, dinge: ["Umhang: Gelehrtenrobe"]}}}}; D.inv = {...I, essenz: 60, seelen: 0, titles: [], skins: ["Umhang: Gelehrtenrobe"], deko: [], pets: [], extras: []}; return D; };
  const L = pack(c(B), "2027-01-01"); L.inv.essenz += 10; const R = pack(c(B), "2027-01-02"); R.inv.essenz += 25; const M = fuehre(B, L, R);
  assert.strictEqual(M.inv.essenz, 95); assert.deepStrictEqual(M.inv.skins, ["Umhang: Gelehrtenrobe"]); assert(M.ui.truhe[2026].essenz === 370 && M.ui.truhe[2026].mit.essenz === 60, JSON.stringify(M.ui.truhe[2026]));
  // Geben beide Geräte die mitgenommene Essenz aus (50 und 40 von 60), fällt das Guthaben nicht unter 0
  const L2 = pack(c(B), "2027-01-01"); L2.inv.essenz = 10; const R2 = pack(c(B), "2027-01-02"); R2.inv.essenz = 20; assert.strictEqual(fuehre(B, L2, R2).inv.essenz, 0); }
console.log("V115 OK");
