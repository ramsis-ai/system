// v121 (Ramsis 29.12.2026): Die Sammlung bleibt, Aussehen frei wählbar. Regeln in dorf.js: Jedes Zeitalter, das ein Gebäude einmal erreicht hat, bleibt wählbar.
// Welten aus Sets sind ein Aussehen, kein Zeitalter der Stufen. node tools/test/v121.mjs (erfundene Daten)
import assert from "assert";
import fs from "fs";
import { ZEIT, WELT, LOOK, lookNr, lookWahl, aussehen, ansicht, bildUrl, hoeheVon, BILDER, JE, zeitVon } from "/home/claude/system/dorf.js";
import { ruestAn, ruestkammer, setzeBest, RZ } from "/home/claude/system/begleiter.js";
const R = "/home/claude/system/";
// 1) Welten hängen hinter den Zeitaltern, die Stufen kennen sie nicht
assert.equal(LOOK.length, ZEIT.length + WELT.length); assert.equal(lookNr("samurai"), ZEIT.length); assert.equal(lookNr("gibtsnicht"), -1); assert.equal(BILDER(), ZEIT.length * JE); assert.equal(zeitVon(99), ZEIT.length - 1);
assert.equal(WELT[0].set, "Rüstung: Samurai"); assert.match(bildUrl(lookNr("samurai"), "rathaus_3"), /^img\/samurai\/rathaus_3\.webp\?b=\d+$/); assert.equal(new Set(LOOK.map(z => z.id)).size, LOOK.length, "Kennung doppelt");
// 2) Ohne Wahl gilt die Stufe, eine ungültige Wahl auch
assert.deepEqual(aussehen(7, 0, "", []), ansicht(7)); assert.deepEqual(aussehen(7, 0, "lava", []), ansicht(7), "Lava ist noch nicht erreicht"); assert.deepEqual(aussehen(7, 0, "samurai", []), ansicht(7), "Welt ohne Set");
assert.deepEqual(aussehen(7, 0, "quatsch", ["samurai"]), ansicht(7));
// 3) Früheres Zeitalter: größter Ausbau. Das höchste: der Ausbau, den das Gebäude dort erreicht hat
assert.deepEqual(lookWahl(7, 0, []), [0, 1, 2]); assert.deepEqual(aussehen(7, 0, "wild", []), {a: 0, i: 2, nr: ZEIT[0].st[2], wahl: "wild"}); assert.deepEqual(aussehen(7, 0, "koenig", []), {a: 1, i: 2, nr: ZEIT[1].st[2], wahl: "koenig"});
assert.deepEqual(aussehen(7, 0, "maschine", []), ansicht(7), "das eigene Zeitalter ist keine Wahl");
// 4) Neue Saison: Stufe 1, aber früher schon Stufe 23 (Lava, zweiter Ausbau). Alles bis Lava bleibt wählbar
assert.deepEqual(lookWahl(1, 23, []), [0, 1, 2, 3, 4, 5, 6, 7]); assert.deepEqual(aussehen(1, 23, "lava", []), {a: 7, i: 1, nr: ZEIT[7].st[1], wahl: "lava"}); assert.deepEqual(aussehen(1, 23, "neon", []), {a: 3, i: 2, nr: ZEIT[3].st[2], wahl: "neon"});
assert.deepEqual(aussehen(1, 23, "eis", []), ansicht(1), "Eiszeit war nie erreicht"); assert.deepEqual(aussehen(1, 23, "", []), ansicht(1), "ohne Wahl beginnt die Saison in der Wildnis");
assert.deepEqual(aussehen(1, 99, "eis", []).nr, ZEIT[8].st[2]);
// 5) Welt: mit dem Set wählbar, wächst in drei Schritten mit der höchsten Stufe (bis 9, bis 18, darüber)
assert.deepEqual(lookWahl(1, 0, ["samurai"]), [0, 9]); [[1, 1], [9, 1], [10, 3], [18, 3], [19, 5], [27, 5], [40, 5]].forEach(([l, nr]) => assert.equal(aussehen(l, 0, "samurai", ["samurai"]).nr, nr, "Stufe " + l));
assert.equal(aussehen(2, 20, "samurai", ["samurai"]).nr, 5, "frühere Saison zählt mit"); assert.equal(aussehen(2, 20, "samurai", ["samurai"]).a, 9);
// 6) Bilder der Samurai-Welt: 15 Gebäude in drei Stufen, groß und klein, dazu Umgebung. Jedes Gebäude hat eine Höhe
const G = "rathaus bib akad wunder oper halle arena dojo schatz farm brunnen bank radio kino festung".split(" ");
G.forEach(g => [1, 3, 5].forEach(s => { assert(fs.existsSync(`${R}img/samurai/${g}_${s}.webp`), `${g}_${s}`); assert(fs.existsSync(`${R}img/samurai/hd/${g}_${s}.webp`), `hd/${g}_${s}`); assert.notEqual(hoeheVon(9, `${g}_${s}`), 110, `Höhe ${g}_${s}`); }));
["bauplatz_1", "gelaende", "vorn", "buehne", ...[0, 1, 2, 3].flatMap(i => ["leute_" + i, "geher_" + i])].forEach(n => assert(fs.existsSync(`${R}img/samurai/${n}.webp`), n));
// 7) Rüstungen: Was das Rathaus in einer früheren Saison erreicht hat, bleibt wählbar. Ohne Wahl trägt er die der laufenden Saison
setzeBest(-1); assert.equal(ruestAn(0, {ruest: "5"}), 0); assert(/data-ruest="5"[^>]*disabled/.test(ruestkammer(0, {ruest: ""}, [])));
setzeBest(5); assert.equal(ruestAn(0, {ruest: "5"}), 5); assert.equal(ruestAn(0, {ruest: ""}), 0); assert.equal(ruestAn(0, {ruest: "6"}), 0);
{ const h = ruestkammer(0, {ruest: "5"}, []); assert(!/data-ruest="5"[^>]*disabled/.test(h) && /data-ruest="6"[^>]*disabled/.test(h) && /class="auto"/.test(h) && /data-ruest="9"[^>]*disabled/.test(h), h.slice(0, 300)); assert(!/ab 16/.test(h) && /ab 19/.test(h)); }
setzeBest(-1); assert.equal(ruestAn(0, {ruest: "9"}), 9, "Set-Rüstung hängt am Inventar, das prüft die App"); assert(RZ === 9);
console.log("V121 OK");
