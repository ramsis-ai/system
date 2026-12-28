// v113: Neustart am ersten Erwachen, die Rechnung dahinter (Ramsis 28.12.2026). node tools/test/v113.mjs
// Zwei Geräte packen unabhängig, und der Vergleich mit einer Sicherung von vor dem Neustart. Erfundene Daten.
import assert from "assert";
import { normalize } from "/home/claude/system/engine.js";
import { merge3, dedupe, sterneAusgleich, truheAusgleich, compareCopy, removed } from "/home/claude/system/merge.js";
const c = x => JSON.parse(JSON.stringify(x)), fuehre = (b, l, r) => truheAusgleich(b, l, r, sterneAusgleich(b, l, r, normalize(dedupe(merge3(b, l, r)))));
const INV = {essenz: 430, seelen: 12, titles: ["Der Sammler"], skins: ["Umhang: Purpurnacht"], deko: ["Deko: Laterne", "Deko: Laterne"], rewards: [{id: "r1", name: "Filmabend", d: "2026-12-20", used: false}], pets: ["p_ei", "m_echse"], extras: ["s:mondlampen"]};
const B = normalize({inv: c(INV), buys: [{id: "p_ei", d: "2026-12-01", p: 4, cur: "seelen"}, {id: "joker", d: "2026-12-05", p: 150, cur: "essenz"}], equip: {pet: "p_ei", umhang: "Umhang: Purpurnacht"}, activeTitle: "Der Sammler", dorf: {s: {bib: "mondlampen"}, k: {}, w: {m_echse: "arena"}}});
// So packt app.js (packTruhe), hier nachgebaut
const pack = (D, d) => { const I = D.inv; D.ui = {...(D.ui || {}), truhe: {2026: {d, essenz: I.essenz, seelen: I.seelen, titles: I.titles, skins: I.skins, deko: I.deko, pets: I.pets, extras: I.extras, buys: D.buys.filter(b => b.id !== "joker" && b.id !== "box"), equip: {pet: D.equip.pet, umhang: D.equip.umhang}, dorf: {s: D.dorf.s, k: D.dorf.k, w: D.dorf.w}, title: D.activeTitle}}};
  D.inv = {...I, essenz: 0, seelen: 0, titles: [], skins: [], deko: [], pets: [], extras: []}; D.buys = D.buys.filter(b => b.id === "joker" || b.id === "box"); D.equip = {...D.equip, pet: "", umhang: ""}; D.dorf = {...D.dorf, s: {}, k: {}, w: {}}; D.activeTitle = ""; return D; };
const leer = I => !I.pets.length && !I.skins.length && !I.titles.length && !I.extras.length && !I.deko.length;

// 1) Nur ein Gerät packt, das andere hat nichts geändert: Das Inventar ist danach überall leer, das Archiv steht einmal da
{ const R = pack(c(B), "2027-01-01"), M = fuehre(B, c(B), R); assert(leer(M.inv) && M.inv.essenz === 0 && M.ui.truhe[2026].essenz === 430 && M.inv.rewards.length === 1 && M.buys.length === 1 && M.equip.pet === "" && M.activeTitle === "", JSON.stringify(M.inv)); }

// 2) Das andere Gerät hat nach dem Packen 40 Essenz und ein Tier verdient, das eigene packt offline auf dem alten Stand: nichts geht verloren, nichts verdoppelt sich
{ const R = pack(c(B), "2027-01-01"); R.inv.essenz = 40; R.inv.seelen = 2; R.inv.pets = ["p_ei"]; R.buys.push({id: "p_ei", d: "2027-01-01", p: 4, cur: "seelen"});
  const L = pack(c(B), "2027-01-02"); L.inv.essenz = 15; L.inv.skins = ["Aura: Eisblau"]; L.inv.deko = ["Deko: Banner"];
  const roh = normalize(dedupe(merge3(B, L, R))); assert.strictEqual(roh.inv.essenz, 0, "ohne Ausgleich fiele das Guthaben auf 0, dafür gibt es truheAusgleich");
  const M = fuehre(B, L, R), T = M.ui.truhe[2026];
  assert.strictEqual(M.inv.essenz, 55); assert.strictEqual(M.inv.seelen, 2); assert.deepStrictEqual(M.inv.pets, ["p_ei"]); assert.deepStrictEqual(M.inv.skins, ["Aura: Eisblau"]); assert.deepStrictEqual(M.inv.deko, ["Deko: Banner"]); assert(!M.inv.titles.length && !M.inv.extras.length && M.inv.rewards.length === 1);
  assert(T.d === "2027-01-01" && T.essenz === 430 && T.seelen === 12 && T.deko.length === 2 && T.pets.length === 2 && T.buys.length === 1, JSON.stringify(T));
  assert.deepStrictEqual(M.buys.map(x => x.id + x.d).sort(), ["joker2026-12-05", "p_ei2027-01-01"]); }

// 3) Ohne doppeltes Packen greift der Ausgleich nicht: Guthaben werden wie immer verrechnet
{ const b = pack(c(B), "2027-01-01"), l = c(b), r = c(b); l.inv.essenz = 30; r.inv.essenz = 20; assert.strictEqual(fuehre(b, l, r).inv.essenz, 50); }

// 4) Sicherung von vor dem Neustart: Das alte Inventar gilt nicht als fehlend, auch nicht bei vielen Stücken. Anderes aus der Sicherung wird weiter angeboten
{ const viel = c(B); viel.inv.deko = Array.from({length: 90}, (_, i) => "Deko: Stück " + i); viel.log.push({id: "x1", d: "2026-12-30", a: "Tagesplanung gemacht", n: 1});
  const cur = pack(c(viel), "2027-01-01"); cur.log = cur.log.filter(x => x.id !== "x1");
  assert.strictEqual(removed(viel, pack(c(viel), "2027-01-01"), 1, "Test").length, 0, "das Packen selbst füllt das Protokoll des Entfernten nicht");
  const V = compareCopy(cur, viel), D = c(cur); V.filter(x => x.on).forEach(x => x.fn(D));
  assert(leer(D.inv) && D.inv.essenz === 0 && D.buys.length === 1 && D.equip.pet === "" && !Object.keys(D.dorf.s).length, JSON.stringify(V.map(x => x.t)).slice(0, 400));
  assert(D.log.some(x => x.id === "x1"), "der fehlende Eintrag aus der Sicherung wird weiter angeboten"); }
console.log("V113 OK");
