// v109: Text-Eintrag für Türme (Dauer, Tag, Turm und Thema über die Wörter, Rückfragen). node tools/test/v109.mjs (erfundene Fächer)
import assert from "assert";
import { dauer, tagVon, norm, woerter, passt, ziegelVon, lies, offen, antwort, ausZiel, ziele, turmFelder, zuordnen, VIEL } from "/home/claude/system/studium.js";
const H = "2026-12-27"; // ein Sonntag
// Dauer
for (const [s, m] of [["90 min", 90], ["90 Minuten", 90], ["90min", 90], ["90m", 90], ["1,5 h", 90], ["1.5 Std", 90], ["0,5h", 30], ["1h30", 90], ["1 h 30 min", 90], ["2 Std. und 15 Min.", 135], ["2 Std", 120], ["2 Stunden", 120], ["1:30 h", 90],
  ["14:00-15:30", 90], ["14:00 bis 15:30 Uhr", 90], ["von 14 bis 16 Uhr", 120], ["anderthalb Stunden", 90], ["eineinhalb Std", 90], ["zweieinhalb h", 150], ["eine halbe Stunde", 30], ["halbe Stunde", 30], ["eine Stunde", 60], ["drei Stunden", 180],
  ["dreiviertel Stunde", 45], ["Viertelstunde", 15], ["3 Blöcke", 90], ["1 Block", 30], ["2 Ziegel", 60], ["20'", 20], ["60 min + 30 min", 90],
  ["2 Hefte gelesen", 0], ["Kapitel 2", 0], ["um 14:30 angefangen", 0], ["Blatt 3", 0], ["16 bis 14 Uhr", 0], ["", 0]]) assert.equal(dauer(norm(s)).min, m, s);
assert.equal(dauer(norm("Kapitel 2 90 min")).rest.trim(), "kapitel 2"); assert.equal(dauer(norm("Prio 1 30 min")).rest.trim(), "prio 1");
assert.deepEqual([0, 14, 15, 30, 44, 45, 60, 74, 75, 90].map(ziegelVon), [0, 0, 1, 1, 1, 2, 2, 2, 3, 3]);
// Tag
const tg = s => { const t = tagVon(norm(s), H); return t.d + (t.zuk ? "!" : ""); };
assert.equal(tg("gestern Fach"), "2026-12-26"); assert.equal(tg("vorgestern"), "2026-12-25"); assert.equal(tg("heute Morgen"), "2026-12-27"); assert.equal(tg("am Montag gelernt"), "2026-12-21"); assert.equal(tg("Samstag"), "2026-12-26"); assert.equal(tg("Sonntag"), "2026-12-27");
assert.equal(tg("26.12. Fach"), "2026-12-26"); assert.equal(tg("26.12.2026"), "2026-12-26"); assert.equal(tg("5.12.26"), "2026-12-05"); assert.equal(tg("28.12."), "2026-12-28!"); assert.equal(tg("31.02."), ""); assert.equal(tg("15.03."), ""); assert.equal(tg("15.03.2026"), "2026-03-15");
assert.equal(tg("Kapitel 1.2. gelesen"), ""); assert.equal(tg("Fach"), ""); assert.equal(tagVon(norm("28.12. Fach"), "2027-01-05").d, "2026-12-28"); assert.equal(tagVon(norm("gestern Fach"), H).rest.trim(), "fach");
// Wörter
assert.deepEqual(woerter("Schwachstellen und Formeln (Prio 1)"), ["schwachstellen", "formeln", "prio", "1"]);
assert(passt("probeklausur", "probeklausuren") && passt("uebungen", "uebungsfragen") && passt("2", "2") && passt("a", "a") && passt("formel", "formeln"));
assert(!passt("kap", "kapitel") && !passt("1", "12") && !passt("a", "arbeit") && !passt("eins", "zwei"));
// Türme (erfunden)
const D = {studium: {t: [
  {id: "t1", art: "pruef", n: "Fach Eins", d: "2027-01-28", e: "", bl: 45, done: "", th: [{k: "a", n: "Kapitel A", bl: 6}, {k: "b", n: "Kapitel B", bl: 7}, {k: "u", n: "Übungsfragen", bl: 2}, {k: "p", n: "Probeklausuren", bl: 12}, {k: "s", n: "Schwachstellen und Formeln", bl: 10}]},
  {id: "t2", art: "pruef", n: "Fach Zwei (mit Unterlagen)", d: "2027-02-05", e: "", bl: 51, done: "", th: [{k: "p1", n: "Prio 1 sehr gut", bl: 16}, {k: "p2", n: "Prio 2 gut", bl: 17}, {k: "ba", n: "Basics", bl: 4}, {k: "ap", n: "Alte Prüfungen", bl: 8}]},
  {id: "t3", art: "abgabe", n: "Projektarbeit", d: "2027-01-12", e: "2027-01-07", bl: 22, done: "", th: []},
  {id: "t4", art: "vortrag", n: "Kurzvortrag", d: "2027-01-14", e: "", bl: 3, done: "", th: []},
  {id: "t5", art: "abgabe", n: "Reflexion", d: "2027-01-21", e: "", bl: 5, done: "", th: []},
  {id: "t6", art: "abgabe", n: "Fach Eins", d: "2027-01-20", e: "", bl: 4, done: "", th: []},
  {id: "t7", art: "frist", n: "Altes Formular", d: "2026-12-01", e: "", bl: 1, done: "2026-12-01", th: []}]}, log: []};
const kurz = s => lies(s, D, H).map(e => `${e.d.slice(5)} ${e.min} ${e.n} ${e.tu}/${e.th} ${offen(e) || "ok"}`).join(" | ");
const soll = (s, x) => { const k = kurz(s); console.log(JSON.stringify(s), "→", k); assert.equal(k, x, s); };
soll("Fach Eins, Kapitel A, 90 Min", "12-27 90 3 t1/a ok");
soll("Fach Eins Prüfung Kapitel B 1,5 h", "12-27 90 3 t1/b ok");
soll("fach eins abgabe 30 min", "12-27 30 1 t6/ ok"); // gleicher Titel: das Wort „Abgabe“ entscheidet
soll("Fach Eins 60 min", "12-27 60 2 null/null turm"); // zwei Türme heißen so: fragen
soll("Projektarbeit 2 Std", "12-27 120 4 t3/ ok");
soll("projektarbeit geschrieben, 45 min gestern", "12-26 45 2 t3/ ok");
soll("Fach Zwei Basics 30 min, Projektarbeit 1h", "12-27 30 1 t2/ba ok | 12-27 60 2 t3/ ok");
soll("gestern Fach Zwei Basics 30 min; Projektarbeit 1h", "12-26 30 1 t2/ba ok | 12-26 60 2 t3/ ok"); // der Tag gilt für beide
soll("Fach Eins, Kapitel A, 90 Min, Fach Zwei, Basics, 30 Min", "12-27 90 3 t1/a ok | 12-27 30 1 t2/ba ok");
soll("Kapitel A 60 min", "12-27 60 2 t1/a ok"); // das Thema gibt es nur in einem Turm
soll("Probeklausur 2 h", "12-27 120 4 t1/p ok");
soll("alte prüfungen 90 min", "12-27 90 3 t2/ap ok");
soll("Fach Zwei 60 min", "12-27 60 2 t2/null thema"); // Turm klar, Thema nicht: fragen
soll("Fach Zwei Kapitel A 60 min", "12-27 60 2 t2/null thema"); // der ganze Titel schlägt ein Thema aus einem anderen Turm
soll("Fach Zwei Prio 1 30 min", "12-27 30 1 t2/p1 ok");
soll("Fach Zwei Prio 45 min", "12-27 45 2 t2/null thema");
soll("Fach Eins Schwachstellen und Formeln 60 min", "12-27 60 2 t1/s ok");
soll("Fach Eins Kapitel A und Kapitel B 60 min", "12-27 60 2 t1/null thema");
soll("Reflexion", "12-27 0 0 t5/ dauer"); // ohne Dauer wird gefragt, nie 30 Minuten angenommen
soll("Reflexion 10 min", "12-27 10 0 t5/ kurz");
soll("irgendwas 60 min", "12-27 60 2 null/null turm");
soll("90 min", "12-27 90 3 null/null turm");
soll("Projektarbeit 900 min", "12-27 900 30 t3/ viel");
soll("Projektarbeit 60 min + 30 min", "12-27 90 3 t3/ ok");
soll("Projektarbeit 60 min am 28.12.", "12-28 60 2 t3/ zukunft");
soll("Kurzvortrag geübt 20 min", "12-27 20 1 t4/ ok");
soll("Altes Formular 30 min", "12-27 30 1 null/null turm"); // abgeschlossene Türme zählen nicht, und „alte“ allein reicht nicht für „Alte Prüfungen“
soll("Kapitel 60 min", "12-27 60 2 null/null turm"); // nur ein Teil eines Themas und kein Titel: fragen
soll("Fach Kapitel A 60 min", "12-27 60 2 t1/a ok"); // drei Türme mit „Fach“, aber „Kapitel A“ gibt es nur in einem
soll("Fach Eins Kapitel A 60 min", "12-27 60 2 t1/a ok");
soll("Fach alte 30 min", "12-27 30 1 null/null turm");
soll("Fach Zwei alte 30 min", "12-27 30 1 t2/ap ok"); // im schon klaren Turm reicht ein Teil des Themas, wenn nur eines passt
soll("", "");
assert(VIEL === 12);
// Was zur Wahl steht
let e = lies("Fach Eins 60 min", D, H)[0]; assert.deepEqual(e.K.map(k => k.tu), ["t6", "t1", "t2", "t3", "t4", "t5"]); // die beiden gleich guten zuerst, dann was sonst passt, dann der Rest
e = lies("Kapitel 60 min", D, H)[0]; assert.deepEqual(e.K.slice(0, 2), [{tu: "t1", th: null}, {tu: "t3", th: ""}]);
e = lies("irgendwas 60 min", D, H)[0]; assert.deepEqual(e.K.map(k => k.tu), ["t3", "t4", "t6", "t5", "t1", "t2"]); // nichts erkannt: alle offenen Türme, nächste Frist zuerst
e = lies("Fach Zwei Prio 45 min", D, H)[0]; assert.deepEqual(e.TK, ["p1", "p2"]);
// Antworten
e = antwort(lies("Reflexion", D, H)[0], {min: 45}, D); assert(e.n === 2 && offen(e) === "");
e = antwort(lies("Fach Eins 60 min", D, H)[0], {tu: "t1", th: null}, D); assert(e.tu === "t1" && e.th === null && offen(e) === "thema"); e = antwort(e, {th: "b"}, D); assert(e.th === "b" && offen(e) === "");
e = antwort(lies("Kapitel B irgendwo 60 min", D, H)[0], {tu: "t1"}, D); assert(e.tu === "t1" && e.th === "b" && offen(e) === ""); // nach der Wahl des Turms findet sich das Thema über die Wörter
e = antwort(lies("irgendwas 60 min", D, H)[0], {tu: ""}, D); assert(e.tu === "" && e.th === "" && offen(e) === ""); // ohne Turm
e = antwort(lies("irgendwas 60 min", D, H)[0], {tu: "t2"}, D); assert(offen(e) === "thema"); e = antwort(e, {th: ""}, D); assert(offen(e) === ""); // ohne Thema
e = antwort(lies("Projektarbeit 900 min", D, H)[0], {ja: 1}, D); assert(offen(e) === "");
e = antwort(lies("Projektarbeit 60 min am 28.12.", D, H)[0], {d: H}, D); assert(e.d === H && offen(e) === "");
e = antwort(lies("Fach Eins 60 min", D, H)[0], {tu: "gibtsnicht"}, D); assert(e.tu === "" && offen(e) === "");
// Session: Turm aus dem Ziel nur, wenn es eindeutig ist
assert.deepEqual(ausZiel("Fach Eins Kapitel A wiederholen", D), {tu: "t1", th: "a"}); assert.deepEqual(ausZiel("Projektarbeit Einleitung schreiben", D), {tu: "t3", th: ""}); assert.deepEqual(ausZiel("Fach Zwei lernen 30 min", D), {tu: "t2", th: ""});
assert.equal(ausZiel("Fach Eins lernen", D), null); assert.equal(ausZiel("Steuer sortieren", D), null); assert.equal(ausZiel("", D), null);
const Z = ziele(D); assert.equal(Z.length, 6 + 5 + 4); assert.deepEqual(Z[0], {v: "t3|", n: "Projektarbeit"}); assert(Z.some(z => z.v === "t1|a" && z.n === "Fach Eins: Kapitel A") && !Z.some(z => z.v.startsWith("t7")));
assert.deepEqual(turmFelder({tu: "t1", th: "a"}, D), {tu: "t1", th: "a"}); assert.deepEqual(turmFelder({tu: "t1", th: "weg"}, D), {tu: "t1"}); assert.deepEqual(turmFelder({tu: "t7"}, D), {}); assert.deepEqual(turmFelder({}, D), {}); assert.deepEqual(turmFelder({tu: "t3", th: ""}, D), {tu: "t3"});
assert.equal(zuordnen(["nichts"], D.studium.t).tu, null);
console.log("V109 OK");
