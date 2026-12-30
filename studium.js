// Studium (v108, Wunsch Ramsis 27.12.2026): Türme für Prüfungen, Abgaben, Vorträge und Deadlines über den ganzen Master.
// Ein Stockwerk ist ein Thema, ein Ziegel ein 30-Minuten-Block. Jeder Ziegel ist ein Eintrag im Log (Feld tu = Turm, th = Thema), es gibt also nur eine Quelle.
// Titel und Termine stehen nur in den eigenen Daten (D.studium), nie im Code. Oben die Rechnung (ohne DOM, einzeln testbar), unten die Oberfläche.
import { addDays, deOf } from "./engine.js?v=130";
import { zeig, kopf, zu, kopiere } from "./alltag.js?v=130";

export const ARTEN = {
  pruef: {n: "Prüfung", ic: "📖", c: "#a58aff", oben: "⚔️", fertig: "Prüfung geschrieben", akt: "Prüfung geschrieben"},
  abgabe: {n: "Abgabe", ic: "📝", c: "#4ad0a0", oben: "🚩", fertig: "Abgegeben", akt: "Abgabe eingereicht"},
  vortrag: {n: "Vortrag", ic: "🎤", c: "#ffb86a", oben: "🎤", fertig: "Vortrag gehalten", akt: "Vortrag / Referat gehalten"},
  frist: {n: "Deadline", ic: "⏰", c: "#5aa9ff", oben: "⏰", fertig: "Erledigt", akt: ""}
};
export const BLOCK = "Lernblock (30 Min)", PROBE = "Vortrag geübt + aufgenommen", JE = 5; // ohne Themen hat ein Stockwerk 5 Ziegel

// ---------- Einlesen: eine Zeile je Turm, Spalten mit | oder Tab getrennt ----------
// Art | Titel | Datum | Blöcke | Merkmale mit ; getrennt (eigene Frist TT.MM.JJJJ; ohne KI; Gruppe; offen; FS27 als Semester, wenn das Datum fehlt; sonst Notiz) | Themen: Name 6; Name 7
const DAT = /(\d{1,2})\.(\d{1,2})\.(\d{4}|\d{2})(?!\d)/;
export const iso = s => { const m = DAT.exec(s || ""); if (!m) return ""; const d = `${m[3].length === 2 ? "20" + m[3] : m[3]}-${m[2].padStart(2, "0")}-${m[1].padStart(2, "0")}`; return isNaN(Date.parse(d + "T12:00:00Z")) || new Date(d + "T12:00:00Z").toISOString().slice(0, 10) !== d ? "" : d; };
const artVon = s => /pr[üu]f|klausur|exam/i.test(s) ? "pruef" : /vortrag|referat|pr[äa]sentation|pitch/i.test(s) ? "vortrag" : /abgabe|bericht|paper|essay|arbeit/i.test(s) ? "abgabe" : /deadline|frist|termin/i.test(s) ? "frist" : "";
// Themen: "Name 6; Name 7" oder eine Zeile je Thema, auch "Name: 6", "Name = 6", "Name (6)" und "Name 6 Blöcke". Ohne Zahl bleibt die Blockzahl offen (0)
export function themen(text){
  return String(text || "").split(/[;\n]/).map(z => z.trim()).filter(Boolean).map(z => { const m = /^(.+?)[\s:=(]+(\d+)\s*\)?\s*(?:bl[öo]cke?n?)?$/i.exec(z); return m ? {n: m[1].replace(/[\s,:=(]+$/, "").slice(0, 60), bl: +m[2]} : {n: z.slice(0, 60), bl: 0}; });
}
export function einlesen(text){
  const T = [], unklar = [];
  String(text || "").split(/\r?\n/).map(z => z.trim().replace(/^\|\s*/, "").replace(/\s*\|$/, "")).filter(z => z && !/^(#|```|studium\b|art\s*[|\t])/i.test(z) && !/^[-|: \t]+$/.test(z)).forEach(z => {
    const S = z.split(/\s*[|\t]\s*/).map(x => x.trim()), art = artVon(S[0] || ""); if (!art || !S[1]) { unklar.push(z); return; }
    const t = {art, n: S[1], d: iso(S[2]), e: "", bl: parseInt(S[3]) > 0 ? parseInt(S[3]) : 0, th: [], ki: 0, gr: 0, off: 0, note: ""}, N = [];
    if (/\(?\bohne KI\b\)?/i.test(t.n)) { t.ki = 1; t.n = t.n.replace(/\s*\(?\bohne KI\b\)?/i, ""); } if (/\(Gruppe\)/i.test(t.n)) { t.gr = 1; t.n = t.n.replace(/\s*\(Gruppe\)/i, ""); } t.n = t.n.trim().slice(0, 80);
    if (S[2] && !t.d && !/^(offen|-|–|\?)$/i.test(S[2])) N.push(S[2]); // „Mitte Jan. 2027“ bleibt als Notiz stehen, geraten wird nichts
    S.slice(4).forEach(sp => {
      if (/^themen\s*:/i.test(sp)) { t.th = themen(sp.replace(/^themen\s*:/i, "")); return; }
      sp.split(/\s*;\s*/).filter(Boolean).forEach(m => { const e = /^(?:eigene frist|faktisch|intern)\D*(\d{1,2}\.\d{1,2}\.\d{2,4})/i.exec(m);
        if (e) t.e = iso(e[1]); else if (/^(FS|HS)\s?\d\d$/i.test(m)) t.sem = m.replace(/\s/, "").toUpperCase(); else if (/^ohne ki$/i.test(m)) t.ki = 1; else if (/^gruppe\b/i.test(m)) { t.gr = 1; if (m.length > 6) N.push(m); } else if (/^offen\b/i.test(m)) { t.off = 1; if (m.length > 5) N.push(m); } else if (!/^sicher$/i.test(m)) N.push(m); });
    });
    if (!t.bl && t.th.length) t.bl = t.th.reduce((s, x) => s + x.bl, 0);
    t.note = N.join(", ").slice(0, 200); T.push(t);
  });
  return {T, unklar};
}
// Eingelesene Türme übernehmen: gleicher Titel und gleiche Art wird aktualisiert (Themen behalten ihre Kennung), sonst kommt ein neuer Turm dazu. Gelöscht wird nichts
export function uebernimm(alt, neu, uid){
  const T = alt.map(t => ({...t})), kenn = (t, x, i) => (t.th || []).find(y => y.n.toLowerCase() === x.n.toLowerCase())?.k || `${uid()}${i}`;
  neu.forEach(x => { const i = T.findIndex(t => t.art === x.art && t.n.toLowerCase() === x.n.toLowerCase()), a = i < 0 ? {id: uid(), done: ""} : T[i], t = {...a, ...x, th: x.th.length ? x.th.map((y, j) => ({k: kenn(a, y, j), ...y})) : a.th || []}; if (i < 0) T.push(t); else T[i] = t; });
  return T;
}
// Prüfungs-Türme speisen die Prüfungsphase (D.termine.pruef). Von Hand eingetragene Termine bleiben, gleiche Tage kommen nicht doppelt
export function abgleich(D){
  const hand = D.termine.pruef.filter(p => !String(p.id).startsWith("st_"));
  D.termine.pruef = [...hand, ...D.studium.t.filter(t => t.art === "pruef" && t.d && !hand.some(p => p.d === t.d)).map(t => ({id: "st_" + t.id, d: t.d, n: t.n}))];
}

// ---------- Rechnung ----------
const menge = r => r.n === null || r.n === undefined || r.n === "" ? 1 : Number(r.n) || 0, tageBis = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);
export const frist = t => t.e || t.d; // woran sich die Rechnung richtet: die eigene Frist, sonst die offizielle
// Semester der FHNW grob nach Monat: März bis August ist das Frühlingssemester, September bis Februar das Herbstsemester (mit Prüfungen im Januar und Februar)
export const semVon = t => semester(frist(t)) || t.sem || ""; // das Datum entscheidet, ohne Datum das eingetragene Semester
export const semester = d => { if (!d) return ""; const m = +d.slice(5, 7), j = +d.slice(2, 4); return m >= 3 && m <= 8 ? "FS" + j : "HS" + (m <= 2 ? j - 1 : j); };
// Stand eines Turms: gemachte Blöcke gesamt und je Thema, Ziel, Stockwerke von unten nach oben
export function stand(t, log){
  const je = {}; let n = 0; log.forEach(r => { if (r.tu !== t.id) return; const q = menge(r); n += q; je[r.th || ""] = (je[r.th || ""] || 0) + q; });
  const th = t.th || [], sumTh = th.reduce((s, x) => s + x.bl, 0), ziel = Math.max(t.bl || 0, sumTh), S = [];
  if (th.length) {
    th.forEach(x => S.push({k: x.k, n: x.n, bl: x.bl, da: je[x.k] || 0}));
    const fremd = Object.keys(je).filter(k => !th.some(x => x.k === k)).reduce((s, k) => s + je[k], 0), rest = ziel - sumTh; // Blöcke ohne Thema oder zu einem gelöschten Thema
    if (rest > 0 || fremd > 0) S.push({k: "", n: rest > 0 ? "Weiteres" : "Ohne Thema", bl: Math.max(0, rest), da: fremd});
  } else { const stufen = Math.max(1, Math.ceil((ziel || n + 1) / JE)); for (let i = 0; i < stufen; i++) { const bl = ziel ? Math.min(JE, ziel - i * JE) : JE; S.push({k: "", n: "", bl, da: Math.max(0, Math.min(i === stufen - 1 ? Infinity : bl, n - i * JE)), auto: 1}); } }
  return {n, ziel, rest: Math.max(0, ziel - n), S, fertig: !!ziel && n >= ziel};
}
// Ehrliche Rechnung: Was ist bis zur Frist noch zu tun, und wie viel ist das am Tag? Bei Prüfungen zählt der Prüfungstag selbst nicht als Lerntag
export function tempo(t, st, heute){
  const f = frist(t); if (!f || !st.ziel || t.done) return null;
  const tage = tageBis(heute, f) + (t.art === "pruef" && !t.e ? 0 : 1); if (!st.rest) return {rest: 0, tage, amTag: 0, woche: 0};
  if (tage <= 0) return {rest: st.rest, tage: 0, amTag: st.rest, woche: st.rest, ueber: true};
  const lern = tage <= 5 ? tage : tage * 5 / 7, amTag = st.rest / lern;
  return {rest: st.rest, tage, amTag, woche: st.rest * Math.min(7, tage) / tage, eng: amTag > 6}; // mehr als 3 Stunden am Tag für einen einzigen Turm
}
// Alle offenen Türme zusammen: Bedarf der nächsten 7 Tage gegen das eigene Tempo der letzten 14 Tage (Lernblöcke je Woche)
export function lage(D, heute){
  const T = D.studium.t.filter(t => !t.done).map(t => { const st = stand(t, D.log); return {t, st, tp: tempo(t, st, heute)}; });
  const bedarf = T.reduce((s, x) => s + (x.tp ? x.tp.woche : 0), 0), ab = addDays(heute, -14), zuletzt = D.log.filter(r => r.a === BLOCK && r.d >= ab && r.d < heute).reduce((s, r) => s + menge(r), 0) / 2;
  return {T, bedarf, zuletzt, eng: bedarf > Math.max(zuletzt * 1.25, zuletzt + 4), ohne: T.filter(x => !x.st.ziel || !frist(x.t)).length};
}
const zahl = v => String(Math.round(v * 10) / 10).replace(".", ",");
export function tempoText(tp){
  if (!tp) return ""; if (!tp.rest) return "Alle Blöcke geschafft.";
  if (tp.ueber) return `Die Frist ist erreicht, es fehlen noch ${tp.rest} ${tp.rest === 1 ? "Block" : "Blöcke"}.`;
  return `Noch ${tp.rest} ${tp.rest === 1 ? "Block" : "Blöcke"} in ${tp.tage} ${tp.tage === 1 ? "Tag" : "Tagen"}: ${zahl(tp.amTag)} am Tag${tp.tage > 5 ? " an 5 Tagen pro Woche" : ""}.${tp.eng ? " Das ist sehr viel für einen Turm." : ""}`;
}
// Text für den Studium-Chat
export function exportText(D, heute){
  const z = [`STUDIUM-STAND (aus der App, ${deOf(heute)}). Ein Block sind 30 Minuten.`];
  [...D.studium.t].sort((a, b) => (frist(a) || "9") < (frist(b) || "9") ? -1 : 1).forEach(t => { const st = stand(t, D.log), tp = tempo(t, st, heute);
    z.push(`${ARTEN[t.art].n} | ${t.n} | ${t.d ? deOf(t.d) : "Datum offen"}${t.e ? ` (eigene Frist ${deOf(t.e)})` : ""} | ${st.n} von ${st.ziel || "?"} Blöcken${t.done ? " | abgeschlossen " + deOf(t.done) : tp && tp.rest ? ` | ${zahl(tp.amTag)} am Tag nötig` : ""}${(t.th || []).length ? " | Themen: " + st.S.filter(s => s.n).map(s => `${s.n} ${s.da}/${s.bl || "?"}`).join("; ") : ""}${t.ki ? " | ohne KI" : ""}${t.gr ? " | Gruppe" : ""}${t.off ? " | offen" : ""}${!t.d && t.sem ? " | " + t.sem : ""}${t.note ? " | " + t.note : ""}`); });
  const L = lage(D, heute); z.push("", `Bedarf der nächsten 7 Tage: rund ${Math.round(L.bedarf)} Blöcke. Mein Schnitt der letzten 14 Tage: ${zahl(L.zuletzt)} Lernblöcke pro Woche.`);
  return z.join("\n");
}

// ---------- Text-Eintrag (v109, Wunsch Ramsis 27.12.2026): „Fach, Thema, 90 Min“ wird zu Ziegeln am richtigen Turm ----------
// Dauer: Minuten durch 30, gerundet, ab 15 Minuten mindestens ein Ziegel. Turm und Thema kommen nur aus den Wörtern im Text (Titel der Türme, Namen der Themen).
// Geraten wird nie: Ist etwas nicht eindeutig, bleibt die Frage offen (offen) und die Oberfläche zeigt die Möglichkeiten zum Antippen.
export const VIEL = 12; // mehr als 6 Stunden in einem Eintrag: erst nachfragen (Tippfehler wie „900 min“)
export const norm = s => String(s || "").toLowerCase().replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss").normalize("NFD").replace(/[\u0300-\u036f]/g, "");
export const ziegelVon = min => min >= 15 ? Math.max(1, Math.round(min / 30)) : 0;
const STD = "(?:h|std\\.?|stunden?)", MIN = "(?:min(?:uten?|s)?\\.?|')", ZW = {ein: 1, eine: 1, zwei: 2, drei: 3, vier: 4, fuenf: 5, sechs: 6, sieben: 7, acht: 8};
// Dauer in einem (schon mit norm vereinfachten) Text: „90 min“, „1,5 h“, „1h30“, „2 Std 15 Min“, „14:00 bis 15:30“, „anderthalb Stunden“, „3 Blöcke“. Mehrere Angaben werden addiert
export function dauer(s){
  let min = 0; const nimm = (re, f) => { s = s.replace(re, (...m) => { const v = f(m); if (!(v > 0)) return m[0]; min += v; return " "; }); };
  nimm(/(\d{1,2}):(\d{2})\s*(?:uhr\s*)?(?:-|–|bis)\s*(\d{1,2}):(\d{2})(?:\s*uhr)?/g, m => (+m[3] * 60 + +m[4]) - (+m[1] * 60 + +m[2]));
  nimm(/(\d{1,2})\s*(?:uhr\s*)?(?:-|–|bis)\s*(\d{1,2})\s*uhr/g, m => (+m[2] - +m[1]) * 60);
  nimm(new RegExp(`(\\d+)\\s*${STD}\\s*(?:und\\s*)?(\\d{1,2})\\s*${MIN}(?![a-z])`, "g"), m => +m[1] * 60 + +m[2]);
  nimm(/(\d+)h(\d{1,2})(?![\d.,:a-z])/g, m => +m[1] * 60 + +m[2]);
  nimm(new RegExp(`(\\d+):(\\d{2})\\s*${STD}(?![a-z])`, "g"), m => +m[1] * 60 + +m[2]);
  nimm(new RegExp(`(\\d+(?:[.,]\\d+)?)\\s*${STD}(?![a-z])`, "g"), m => Math.round(parseFloat(m[1].replace(",", ".")) * 60));
  nimm(new RegExp(`(\\d+)\\s*${MIN}(?![a-z])`, "g"), m => +m[1]); nimm(/(\d+)m(?![a-z\d])/g, m => +m[1]);
  nimm(new RegExp(`(ein|zwei|drei|vier|fuenf)einhalb\\s*${STD}(?![a-z])`, "g"), m => ZW[m[1]] * 60 + 30); nimm(new RegExp(`anderthalb\\s*${STD}(?![a-z])`, "g"), () => 90);
  nimm(/dreiviertel\s*stunde(?![a-z])/g, () => 45); nimm(/viertel\s*stunde(?![a-z])/g, () => 15); nimm(/(?:eine\s+)?halbe\s+stunde(?![a-z])/g, () => 30);
  nimm(new RegExp(`(?:^|[^a-z])(${Object.keys(ZW).join("|")})\\s+stunden?(?![a-z])`, "g"), m => ZW[m[1]] * 60);
  nimm(/(\d+)\s*(?:bloecken?|block|ziegeln?)(?![a-z])/g, m => +m[1] * 30);
  return {min, rest: s};
}
// Tag im Text: Datum („26.12.“, „26.12.2026“), „gestern“, „vorgestern“, „heute“ oder ein Wochentag (der letzte davor, am selben Wochentag heute). zuk: liegt in der Zukunft
const WTN = ["sonntag", "montag", "dienstag", "mittwoch", "donnerstag", "freitag", "samstag"];
export function tagVon(s, heute){
  let d = "";
  s = s.replace(/(?:(kapitel|kap\.?|blatt|teil|abschnitt|lektion|uebung|aufgabe|modul|folie|sitzung|vorlesung|woche|thema|seite)\s*)?(\d{1,2})\.(\d{1,2})\.(\d{4}|\d{2})?(?!\d)/g, (m, vor, a, b, c) => { if (d || vor) return m; const j = +heute.slice(0, 4), nah = x => x && x >= addDays(heute, -60) && x <= addDays(heute, 60); // „Kapitel 1.2.“ ist kein Datum. Ohne Jahr gelten nur 60 Tage zurück oder voraus
    const x = c ? iso(`${a}.${b}.${c}`) : [iso(`${a}.${b}.${j}`), iso(`${a}.${b}.${j - 1}`), iso(`${a}.${b}.${j + 1}`)].find(nah); if (!x) return m; d = x; return " "; });
  if (!d) s = s.replace(/(?:^|[^a-z])(vorgestern|gestern|heute)(?![a-z])/, (m, w) => { d = addDays(heute, w === "heute" ? 0 : w === "gestern" ? -1 : -2); return " "; });
  if (!d) s = s.replace(new RegExp(`(?:^|[^a-z])(?:(?:am|letzten)\\s+)?(${WTN.join("|")})(?![a-z])`), (m, w) => { d = addDays(heute, -((new Date(heute + "T12:00:00Z").getUTCDay() - WTN.indexOf(w) + 7) % 7)); return " "; });
  return {d, rest: s, zuk: !!d && d > heute};
}
const STOP = new Set("und oder der die das den dem des ein eine einen einem einer fuer mit von vom zu zur zum im in am an auf bei aus ich habe hab hatte war bin wir haben gemacht gelernt dran noch mal nochmal dann danach uhr ca etwa rund knapp lang lange min minuten std stunde stunden".split(" "));
export const woerter = s => norm(s).split(/[^a-z0-9]+/).filter(w => w && !STOP.has(w));
const stamm = w => w.length > 5 ? w.replace(/(en|er|es|e|n|s)$/, "") : w;
// Zwei Wörter passen, wenn sie gleich sind oder (ab 4 Buchstaben) das eine mit dem anderen beginnt: „Probeklausur“ und „Probeklausuren“. Zahlen und kurze Kürzel müssen genau stimmen
export function passt(w, t){ if (w === t) return true; if (/^\d+$/.test(w) || /^\d+$/.test(t) || w.length < 4 || t.length < 4) return false; const a = stamm(w), b = stamm(t), k = a.length <= b.length ? a : b, l = k === a ? b : a; return k.length >= 4 && l.startsWith(k); }
const treff = (W, T) => W.reduce((s, w, i) => T.some(t => passt(w, t)) ? s.add(i) : s, new Set());
const artWort = s => /(?:^|[^a-z])(pruefung|klausur|examen)/.test(s) ? "pruef" : /(?:^|[^a-z])(vortrag|referat|praesentation|pitch)/.test(s) ? "vortrag" : /(?:^|[^a-z])(abgabe|bericht|paper|essay|hausarbeit)/.test(s) ? "abgabe" : /(?:^|[^a-z])(deadline|frist)(?![a-z])/.test(s) ? "frist" : "";
// Thema in einem Turm: "" = der Turm hat keine Themen, Kennung = genau ein Thema passt am besten, null = offen (TK nennt die gleich guten, sonst stehen alle zur Wahl)
export function themaIn(W, t){
  const TH = (t.th || []).map(h => ({k: h.k, s: treff(W, woerter(h.n)).size})), mx = Math.max(0, ...TH.map(h => h.s)), best = mx ? TH.filter(h => h.s === mx) : [];
  return {th: !TH.length ? "" : best.length === 1 ? best[0].k : null, TK: best.length > 1 ? best.map(h => h.k) : []};
}
// Turm über die Wörter: Der Titel zählt vor dem Thema. Es gewinnt der Turm mit den meisten Titelwörtern im Text. Steht kein Titelwort da, zählt nur ein Thema, dessen ganzer Name im Text steht
// („Kapitel A“, nicht bloß „Kapitel“). Bei Gleichstand entscheidet ein solches Thema, danach ein Wort wie „Prüfung“ oder „Abgabe“. Bleibt es gleich, ist es offen: tu = null, K nennt, was passen könnte (die gleich guten zuerst)
export function zuordnen(W, T, art = ""){
  const ganz = n => { const w = woerter(n); return w.length && w.every(x => W.some(y => passt(y, x))) ? w.length : 0; }, top = (K, f) => { const m = Math.max(...K.map(f)); return K.filter(r => f(r) === m); };
  const R = T.map(t => { const TH = t.th || []; return {t, ti: treff(W, woerter(t.n)).size, v: Math.max(0, ...TH.map(h => ganz(h.n))), s: Math.max(0, ...TH.map(h => treff(W, woerter(h.n)).size)), ...themaIn(W, t)}; }).filter(r => r.ti + r.s > 0);
  let K = R.some(r => r.ti) ? top(R, r => r.ti) : R.filter(r => r.v); if (K.length > 1) K = top(K, r => r.v);
  if (K.length > 1 && art) { const A = K.filter(r => r.t.art === art); if (A.length === 1) K = A; }
  return K.length === 1 ? {tu: K[0].t.id, th: K[0].th, TK: K[0].TK, K: []} : {tu: null, th: null, TK: [], K: [...K, ...R.filter(r => !K.includes(r))].map(r => ({tu: r.t.id, th: r.th}))};
}
// Ein Text, ein oder mehrere Einträge („Fach Eins 60 min, Fach Zwei 30 min“). Je Eintrag: roh, d (Tag), zuk, min, n (Ziegel), tu und th (null = noch offen, "" = ohne), K und TK (was zur Wahl steht), w (Wörter)
export function lies(text, D, heute){
  const T = offeneTuerme(D), roh = String(text || "").trim(); if (!roh) return [];
  const St = roh.replace(/(\d),(?=\d)/g, "$1.").split(/\s*(?:[;\n,+]|\s(?:und|dann|danach)\s)\s*/i).map(x => x.trim()).filter(Boolean), mit = St.map(x => dauer(tagVon(norm(x), heute).rest).min > 0), G = [];
  if (mit.filter(Boolean).length < 2) G.push([roh]); else { let g = []; St.forEach((x, i) => { g.push(x); if (mit[i]) { G.push(g); g = []; } }); if (g.length) G[G.length - 1].push(...g); } // die Dauer schließt einen Eintrag ab, was danach noch kommt, gehört zum letzten
  let tag = ""; const E = [];
  G.forEach(g => { const r = g.join(", "), tg = tagVon(norm(r), heute), du = dauer(tg.rest), w = woerter(du.rest); if (tg.d) tag = tg.d;
    if (!w.length && du.min && E.length) { const v = E[E.length - 1]; v.min += du.min; v.n = ziegelVon(v.min); v.roh += ", " + r; return; } // „…, plus 30 min“ ohne eigenes Fach zählt zum Eintrag davor
    const z = w.length ? zuordnen(w, T, artWort(du.rest)) : {tu: null, th: null, TK: [], K: []};
    E.push({roh: r, d: tag || heute, zuk: (tag || heute) > heute, min: du.min, n: ziegelVon(du.min), tu: z.tu, th: z.th, TK: z.TK, K: z.tu === null ? [...z.K, ...T.filter(t => !z.K.some(k => k.tu === t.id)).map(t => ({tu: t.id, th: themaIn(w, t).th}))] : [], w}); }); // zur Wahl stehen alle offenen Türme, die passenden zuerst
  return E;
}
export const offeneTuerme = D => D.studium.t.filter(t => !t.done).sort((a, b) => (frist(a) || "9") < (frist(b) || "9") ? -1 : 1);
// Was fehlt einem Eintrag noch? "" = kann eingetragen werden
export const offen = e => e.zuk ? "zukunft" : !e.min ? "dauer" : e.n < 1 ? "kurz" : e.tu === null ? "turm" : e.th === null ? "thema" : e.n > VIEL && !e.ja ? "viel" : "";
// Eine Antwort übernehmen: {min}, {tu, th}, {th}, {d} oder {ja}. Nach der Wahl des Turms wird das Thema neu über die Wörter gesucht
export function antwort(e, a, D){
  const x = {...e};
  if (a.min !== undefined) { x.min = Math.max(0, Math.round(a.min) || 0); x.n = ziegelVon(x.min); } if (a.d) { x.d = a.d; x.zuk = false; } if (a.ja) x.ja = 1;
  if (a.tu !== undefined) { const t = D.studium.t.find(y => y.id === a.tu); x.tu = t ? t.id : ""; x.K = []; const h = t ? themaIn(x.w, t) : {th: "", TK: []}; x.th = a.th != null && t && (t.th || []).some(y => y.k === a.th) ? a.th : h.th; x.TK = h.TK; }
  else if (a.th !== undefined) x.th = a.th || "";
  return x;
}
// Für die Session: Turm und Thema aus dem Ziel der Session, aber nur, wenn es eindeutig ist. Sonst null
export function ausZiel(text, D){ const w = woerter(dauer(norm(text)).rest); if (!w.length) return null; const z = zuordnen(w, offeneTuerme(D), artWort(norm(text))); return z.tu ? {tu: z.tu, th: z.th || ""} : null; }
// Auswahl für die Session: jeder offene Turm, darunter seine Themen. v ist "Turm|Thema"
export const ziele = D => offeneTuerme(D).flatMap(t => [{v: t.id + "|", n: t.n}, ...(t.th || []).map(h => ({v: t.id + "|" + h.k, n: t.n + ": " + h.n}))]);
// Felder für den Log-Eintrag einer Session, sofern es Turm und Thema noch gibt und der Turm offen ist
export function turmFelder(w, D){ const t = w && w.tu && D.studium.t.find(x => x.id === w.tu && !x.done); if (!t) return {}; const h = (t.th || []).find(x => x.k === w.th); return {tu: t.id, ...(h ? {th: h.k} : {})}; }

// ---------- Oberfläche: Bereich #studsec und das gemeinsame Fenster ----------
let X, tab = "", zeigAlt = false;
const $ = s => document.querySelector(s), WT = ["So", "Mo", "Di", "Mi", "Do", "Fr", "Sa"];
const tag = d => `${WT[new Date(d + "T12:00:00Z").getUTCDay()]} ${deOf(d).slice(0, 6)}`, inTagen = d => { const n = tageBis(X.today, d); return n < 0 ? `seit ${-n} ${n === -1 ? "Tag" : "Tagen"} vorbei` : n === 0 ? "heute" : n === 1 ? "morgen" : `in ${n} Tagen`; };
const turm = id => X.D.studium.t.find(t => t.id === id);
export function start(ctx){
  X = ctx;
  document.addEventListener("click", e => { const b = e.target.closest("[data-st]"); if (!b || !X.D) return; e.preventDefault(); const [k, ...v] = b.dataset.st.split(":"); klick(k, v, b); });
  $("#dlg").addEventListener("submit", e => { if (e.target.id !== "tmF" && e.target.id !== "tmE") return; e.preventDefault(); if (e.target.id === "tmF") speichern(e.target); else einfuegen(); });
  const F = $("#txF"); if (F) F.addEventListener("submit", e => { e.preventDefault(); txAb(); });
}
// ---------- Text-Eintrag: Feld #txF über den Türmen, Rückfragen und die letzte Zeile in #txR ----------
let warte = [], zuletzt = null, txNr = 0; // offene Rückfragen, der letzte Eintrag (zum Rückgängigmachen)
const bloecke = n => `${n} ${n === 1 ? "Block" : "Blöcke"}`, wann = d => d === X.today ? "" : d === addDays(X.today, -1) ? " (gestern)" : ` (${tag(d)})`, zeit = m => m <= 90 ? `${m} Min` : m % 60 ? `${Math.floor(m / 60)} Std ${m % 60} Min` : `${m / 60} Std`;
const wohin = (tu, th) => { const t = turm(tu); if (!t) return "ohne Turm"; const h = (t.th || []).find(x => x.k === th); return t.n + (h ? ": " + h.n : ""); };
function txAb(){
  const el = $("#txT"), E = lies(el.value, X.D, X.today); if (!E.length) { el.focus(); return; } el.value = "";
  const gleich = E.filter(e => !offen(e)); warte = [...warte, ...E.filter(e => offen(e)).map(e => ({...e, id: ++txNr}))].slice(-5);
  if (gleich.length) trag(gleich); else txZeig();
}
// Einträge ins Log: ein Eintrag je Text, n = Ziegel, mi = die echten Minuten. Ohne Turm bleibt es ein Lernblock mit dem Text als Notiz
function trag(E){
  const D = X.D, snap = JSON.stringify(D), act = D.actions.find(a => a.name === BLOCK), ids = []; let n = 0, fertig = "";
  E.forEach(e => { const t = turm(e.tu), h = t && (t.th || []).find(x => x.k === e.th), id = X.uid(); ids.push(id); n += e.n;
    D.log.push({id, d: e.d, a: BLOCK, n: e.n, mi: e.min, note: t ? `${t.n}${h ? ": " + h.n : ""}` : e.roh.slice(0, 80), ...(t ? {tu: t.id} : {}), ...(h ? {th: h.k} : {})});
    if (t) { const st = stand(t, D.log); if (st.fertig && st.n - e.n < st.ziel) fertig = t.n; } });
  const msg = E.length === 1 ? `${bloecke(n)} bei ${wohin(E[0].tu, E[0].th)}${wann(E[0].d)}` : `${E.length} Einträge, zusammen ${bloecke(n)}`;
  zuletzt = {ids, msg, mehr: E.length > 1 ? E.map(e => `${bloecke(e.n)} bei ${wohin(e.tu, e.th)}${wann(e.d)}`) : []};
  X.save(null, (act ? act.xp : 0) * n); X.offerUndo(fertig ? `Turm fertig gebaut: ${fertig}` : msg, snap);
}
const txKn = (e, was, wert, text, haupt) => `<button type="button"${haupt ? ` class="on"` : ""} data-st="tx:${e.id}:${was}:${X.esc(wert)}">${text}</button>`;
function txKarte(e){
  const f = offen(e), t = turm(e.tu), kopf_ = `<b>„${X.esc(e.roh)}“</b>${e.min ? ` <small>${zeit(e.min)}${e.n ? " = " + bloecke(e.n) : ""}${wann(e.d)}</small>` : ""}`;
  const fr = f === "dauer" ? [`Wie lange war das?`, [30, 45, 60, 90, 120].map(m => txKn(e, "min", m, zeit(m))).join("") + `<span class="txm"><input class="in" type="number" min="1" max="720" inputmode="numeric" id="txM${e.id}" aria-label="Minuten" placeholder="Min"><button type="button" data-st="tx:${e.id}:minE">OK</button></span>`]
    : f === "kurz" ? [`Unter 15 Minuten gibt es keinen Ziegel. Für „einfach angefangen“ ist die Session „Nur 5 Minuten“ da.`, ""]
    : f === "zukunft" ? [`Der Tag liegt in der Zukunft (${tag(e.d)}). Eintragen geht nur bis heute.`, txKn(e, "tag", X.today, "Für heute eintragen")]
    : f === "turm" ? [e.K.length ? `Welcher Turm?` : `Du hast noch keinen offenen Turm.`, e.K.map((k, i) => { const x = turm(k.tu); return x ? txKn(e, "tu", k.tu + "|" + (k.th || ""), `${ARTEN[x.art].ic} ${X.esc(wohin(k.tu, k.th))}`) : ""; }).join("") + txKn(e, "tu", "|", "ohne Turm")]
    : f === "thema" ? [`Welches Thema bei ${X.esc(t ? t.n : "")}?`, (t ? t.th || [] : []).filter(h => !e.TK.length || e.TK.includes(h.k)).map(h => txKn(e, "th", h.k, X.esc(h.n))).join("") + txKn(e, "th", "", "ohne Thema")]
    : [`Das sind ${bloecke(e.n)} (${zeit(e.min)}). Stimmt das?`, txKn(e, "ja", "", "Ja, eintragen")];
  return `<div class="txq"><p>${kopf_}</p><p class="txfr">${fr[0]}</p><div class="cbv">${fr[1]}<button type="button" class="txw" data-st="tx:${e.id}:weg">Verwerfen</button></div></div>`;
}
function txZeig(){
  const R = $("#txR"), F = $("#txF"); if (!R || !F) return; const D = X.D, da = D.studium.t.length > 0; F.hidden = !da; if ($("#txH")) $("#txH").hidden = !da;
  if (zuletzt && !zuletzt.ids.some(id => D.log.some(r => r.id === id))) zuletzt = null; // wurde über die Meldung unten schon zurückgenommen
  R.innerHTML = !da ? "" : (zuletzt ? `<p class="txok">✓ <b>${X.esc(zuletzt.msg)}</b>${zuletzt.mehr.length ? `<small>${zuletzt.mehr.map(X.esc).join(" · ")}</small>` : ""} <button type="button" class="btn sm" data-st="tx:0:zurueck">Rückgängig</button></p>` : "") + warte.map(txKarte).join("");
}
function txKlick(id, was, wert){
  const D = X.D;
  if (was === "zurueck") { if (!zuletzt) return; const snap = JSON.stringify(D), ids = zuletzt.ids; zuletzt = null; D.log = D.log.filter(r => !ids.includes(r.id)); X.save(null); X.offerUndo("Eintrag zurückgenommen", snap); return; }
  const i = warte.findIndex(e => String(e.id) === id); if (i < 0) return; let e = warte[i];
  if (was === "weg") { warte.splice(i, 1); txZeig(); return; }
  if (was === "minE") { const m = parseInt(($("#txM" + e.id) || {}).value); if (!(m > 0)) return; e = antwort(e, {min: Math.min(m, 720)}, D); }
  else if (was === "min") e = antwort(e, {min: +wert}, D); else if (was === "tag") e = antwort(e, {d: wert}, D); else if (was === "ja") e = antwort(e, {ja: 1}, D);
  else if (was === "tu") { const [tu, ...th] = wert.split("|"); e = antwort(e, {tu, th: th.join("|") || null}, D); } else if (was === "th") e = antwort(e, {th: wert}, D);
  if (offen(e)) { warte[i] = e; txZeig(); } else { warte.splice(i, 1); trag([e]); }
}
const ziegel = s => { const n = Math.max(s.bl, s.da); return Array.from({length: n}, (_, i) => `<i class="${i < s.da ? "da" : ""}${i >= s.bl ? " mehr" : ""}"></i>`).join(""); };
function turmHtml({t, st, tp}){
  const A = ARTEN[t.art], f = frist(t), S = st.S.slice().reverse(), vort = t.art === "vortrag", zu_ = !!t.done;
  const marken = [t.ki ? `<span class="ki">ohne KI</span>` : "", t.gr ? `<span>Gruppe: dein Anteil</span>` : "", t.off ? `<span class="off">noch offen</span>` : ""].join("");
  const stock = s => { const voll = s.bl > 0 && s.da >= s.bl, name = s.n || (s.auto ? "" : "Blöcke"); return `<div class="tsw${voll ? " voll" : ""}"><span class="tz" role="img" aria-label="${s.da} von ${s.bl || "offen"} Blöcken">${ziegel(s)}</span>${name ? `<span class="tn">${X.esc(name)} <small>${s.da}/${s.bl || "?"}</small></span>` : ""}${zu_ || s.auto ? "" : `<button type="button" class="tp" data-st="plus:${t.id}:${X.esc(s.k)}" aria-label="Einen Block eintragen${name ? ": " + X.esc(name) : ""}">＋</button>`}</div>`; };
  return `<article class="stt${zu_ ? " zu" : st.fertig ? " fertig" : ""}${tp && (tp.eng || tp.ueber) ? " eng" : ""}" style="--tc:${A.c}" id="st-${t.id}">
    <header><h3>${A.ic} ${X.esc(t.n)}</h3><p>${A.n}${t.d ? ` · <b>${tag(t.d)}</b> <small>${inTagen(t.d)}</small>` : ` · <small>Datum offen</small>`}${t.e ? `<br>Deine Frist: <b>${tag(t.e)}</b> <small>${inTagen(t.e)}</small>` : ""}</p>${marken ? `<div class="stm">${marken}</div>` : ""}</header>
    <div class="turm"><div class="tdach"><span>${zu_ ? "✓" : A.oben}</span><small>${zu_ ? "geschafft" : f ? deOf(f).slice(0, 6) : "offen"}</small></div>${S.map(stock).join("")}</div>
    <p class="stp"><b>${st.n} von ${st.ziel || "?"} Blöcken</b>${zu_ ? `. Abgeschlossen am ${deOf(t.done)}.` : tp ? `. ${tempoText(tp)}` : st.ziel ? "" : ". Blockzahl noch offen, die App zählt mit."}${t.note ? `<br><small>${X.esc(t.note)}</small>` : ""}</p>
    <div class="stb">${zu_ ? "" : `${st.S.some(s => !s.auto) ? "" : `<button type="button" class="btn sm main" data-st="plus:${t.id}:">＋ 1 Block</button>`}${vort ? `<button type="button" class="btn sm" data-st="probe:${t.id}">＋ Durchlauf geübt</button>` : ""}`}<button type="button" class="btn sm" data-st="turm:${t.id}">${zu_ ? "Ansehen" : "Ändern"}</button></div></article>`;
}
export function seite(){
  if (!X || !X.D || !$("#studBody")) return; txZeig(); const D = X.D, heute = X.today, L = lage(D, heute), fertig = D.studium.t.filter(t => t.done), jetzt = semester(heute);
  const sem = t => semVon(t) || jetzt, S = [...new Set([jetzt, ...D.studium.t.map(sem)])].sort((a, b) => (a.slice(2) + (a[0] === "F" ? "0" : "1")).localeCompare(b.slice(2) + (b[0] === "F" ? "0" : "1"))); if (!S.includes(tab)) tab = jetzt;
  const offen = L.T.filter(x => sem(x.t) === tab).sort((a, b) => (frist(a.t) || "9") < (frist(b.t) || "9") ? -1 : 1), naechste = L.T.filter(x => frist(x.t) && frist(x.t) >= heute).sort((a, b) => frist(a.t) < frist(b.t) ? -1 : 1), zu_ = fertig.filter(t => sem(t) === tab);
  $("#studInfo").textContent = D.studium.t.length ? `${L.T.length} offen${naechste[0] ? `, nächste Frist ${inTagen(frist(naechste[0].t))}` : ""}` : "";
  if (!D.studium.t.length) { $("#studBody").innerHTML = `<div class="bhin"><b>Deine Türme</b><p>Je Prüfung, Abgabe, Vortrag oder Deadline ein Turm. Ein Stockwerk ist ein Thema, ein Ziegel ein 30-Minuten-Block. Füg die Tabelle aus dem Studium-Chat ein oder leg einen Turm von Hand an.</p><div class="dlb"><button type="button" class="btn main" data-st="ein">Tabelle einfügen</button><button type="button" class="btn" data-st="neu">Turm von Hand</button></div></div>`; return; }
  const std = b => zahl(b / 2).replace(/,0$/, "");
  $("#studBody").innerHTML = `${naechste.length ? `<div class="stn">${naechste.slice(0, 3).map(({t, tp}) => `<button type="button" data-st="geh:${t.id}" style="--tc:${ARTEN[t.art].c}"><small>${ARTEN[t.art].ic} ${inTagen(frist(t))}</small><b>${X.esc(t.n)}</b><span>${tp ? tp.rest ? `${tp.rest} Blöcke offen` : "Blöcke geschafft" : "ohne Blockzahl"}</span></button>`).join("")}</div>` : ""}
    <div class="stl${L.eng ? " eng" : ""}"><b>Nächste 7 Tage: rund ${Math.round(L.bedarf)} Blöcke</b> <span>(${std(Math.round(L.bedarf))} Stunden). Dein Schnitt zuletzt: ${zahl(L.zuletzt)} Lernblöcke pro Woche.</span>${L.eng ? `<p>Das passt so nicht zusammen. Verschieb eine Frist, kürz eine Schätzung oder plane bewusst mehr Zeit ein, am besten im Studium-Chat.</p>` : ""}${L.ohne ? `<p class="pnote">${L.ohne} ${L.ohne === 1 ? "Turm hat" : "Türme haben"} noch kein Datum oder keine Blockzahl und ${L.ohne === 1 ? "fehlt" : "fehlen"} in dieser Rechnung.</p>` : ""}</div>
    ${S.length > 1 ? `<div class="ltabs" role="tablist">${S.map(s => `<button type="button" class="btn sm${s === tab ? " on" : ""}" role="tab" aria-selected="${s === tab}" data-st="tab:${s}">${s}</button>`).join("")}</div>` : ""}
    <div class="stg">${offen.map(turmHtml).join("") || `<p class="pnote">In ${tab} ist nichts offen.</p>`}</div>
    ${zu_.length ? `<details class="stz"${zeigAlt ? " open" : ""}><summary>Geschafft in ${tab} <small>${zu_.length}</small></summary><div class="stg">${zu_.map(t => turmHtml({t, st: stand(t, D.log), tp: null})).join("")}</div></details>` : ""}
    <div class="dlb"><button type="button" class="btn" data-st="neu">＋ Turm</button><button type="button" class="btn" data-st="ein">Tabelle einfügen</button><button type="button" class="btn" data-st="kop">Für den Studium-Chat kopieren</button></div>
    <p class="pnote">Ein Ziegel ist ein Lernblock von 30 Minuten (25 XP, zählt fürs Wochenziel). Die Zahlen sind Schätzungen aus dem Studium-Chat, du kannst sie jederzeit ändern. Prüfungs-Türme starten die Prüfungsphase von selbst.</p>`;
}
function block(id, k, akt = BLOCK, d = X.today){
  const t = turm(id); if (!t) return; const D = X.D, snap = JSON.stringify(D), th = (t.th || []).find(x => x.k === k), act = D.actions.find(a => a.name === akt);
  D.log.push({id: X.uid(), d, a: akt, n: 1, note: `${t.n}${th ? ": " + th.n : ""}`, tu: t.id, ...(th ? {th: th.k} : {})});
  X.save(null, act ? act.xp : 0); const st = stand(t, D.log); X.offerUndo(st.fertig && st.n === st.ziel ? `Turm fertig gebaut: ${t.n}` : `${akt === PROBE ? "Durchlauf" : "Block"} eingetragen: ${th ? th.n : t.n}`, snap);
}
function klick(k, v, b){
  const D = X.D, id = v[0];
  if (k === "tx") { txKlick(id, v[1], v.slice(2).join(":")); return; }
  if (k === "plus") block(id, v.slice(1).join(":")); else if (k === "probe") block(id, "", PROBE);
  else if (k === "tab") { tab = id; seite(); } else if (k === "turm") zeigTurm(id); else if (k === "neu") zeigTurm(""); else if (k === "ein") zeigEin();
  else if (k === "kop") kopiere(exportText(D, X.today), "Studium-Chat");
  else if (k === "geh") { const t = turm(id); if (t) { tab = semVon(t) || semester(X.today); seite(); const el = $("#st-" + id); if (el) el.scrollIntoView({behavior: "smooth", block: "center"}); } }
  else if (k === "weg") { const t = turm(id); if (!t || !confirm(`Turm „${t.n}“ löschen? Deine eingetragenen Lernblöcke und XP bleiben erhalten.`)) return; const snap = JSON.stringify(D); D.studium.t = D.studium.t.filter(x => x.id !== id); abgleich(D); zu(); X.save(null); X.offerUndo("Turm gelöscht", snap); }
  else if (k === "fertig") { const t = turm(id); if (!t) return; const snap = JSON.stringify(D), a = ARTEN[t.art].akt, act = a && D.actions.find(x => x.name === a); t.done = X.today; if (act) D.log.push({id: X.uid(), d: X.today, a, n: 1, note: t.n, tu2: t.id}); zu(); zeigAlt = true; X.save(null, act ? act.xp : 0); X.offerUndo(`${ARTEN[t.art].fertig}: ${t.n}`, snap); }
  else if (k === "wieder") { const t = turm(id); if (!t) return; const snap = JSON.stringify(D); t.done = ""; zu(); X.save(null); X.offerUndo("Turm wieder offen", snap); }
  else if (k === "zuord") { const r = D.log.find(x => x.id === v[1]), t = turm(id); if (!r || !t) return; const snap = JSON.stringify(D), th = ($("#tmZu") || {}).value || ""; r.tu = id; if (th) r.th = th; else delete r.th; X.save(null); X.offerUndo("Block zugeordnet", snap); zeigTurm(id); }
  else if (k === "tag") { const d = ($("#tmBd") || {}).value || X.today; block(id, ($("#tmBt") || {}).value || "", BLOCK, d > X.today ? X.today : d); zeigTurm(id); }
}
const feld = (l, h) => `<label class="dll">${l}${h}</label>`;
function zeigTurm(id){
  const D = X.D, neu = !id, t = turm(id) || {id: "", art: "pruef", n: "", d: "", e: "", bl: "", th: [], ki: 0, gr: 0, off: 0, note: "", done: ""}, A = ARTEN[t.art], st = neu ? null : stand(t, D.log);
  const frei = neu ? [] : D.log.filter(r => r.a === BLOCK && !r.tu && r.d >= addDays(X.today, -14)).slice(-6).reverse(), opt = (t.th || []).map(x => `<option value="${X.esc(x.k)}">${X.esc(x.n)}</option>`).join("");
  zeig(kopf(`${A.ic} ${neu ? "Neuer Turm" : X.esc(t.n)}`, neu ? "" : `${st.n} von ${st.ziel || "?"} Blöcken`) + `<form id="tmF" data-id="${X.esc(t.id)}">
    ${feld("Art", `<select class="in" id="tmA">${Object.entries(ARTEN).map(([k, a]) => `<option value="${k}"${k === t.art ? " selected" : ""}>${a.ic} ${a.n}</option>`).join("")}</select>`)}
    ${feld("Titel", `<input class="in" id="tmN" maxlength="80" required value="${X.esc(t.n)}" autocomplete="off">`)}
    <div class="stzwei">${feld("Offizielle Frist", `<input class="in" id="tmD" type="date" value="${X.esc(t.d)}">`)}${feld("Deine eigene Frist", `<input class="in" id="tmEf" type="date" value="${X.esc(t.e)}">`)}</div>
    ${feld("Geschätzte Blöcke zu je 30 Minuten (leer lassen, wenn offen)", `<input class="in" id="tmB" type="number" min="0" max="999" step="1" inputmode="numeric" value="${t.bl || ""}">`)}
    ${feld("Themen, eines je Zeile mit Blockzahl am Ende (freiwillig)", `<textarea class="in" id="tmT" rows="5" placeholder="Kapitel 1 6&#10;Probeklausuren 8">${X.esc((t.th || []).map(x => `${x.n}${x.bl ? " " + x.bl : ""}`).join("\n"))}</textarea>`)}
    <div class="stha"><label><input type="checkbox" id="tmK"${t.ki ? " checked" : ""}> ohne KI</label><label><input type="checkbox" id="tmG"${t.gr ? " checked" : ""}> Gruppe: nur mein Anteil</label><label><input type="checkbox" id="tmO"${t.off ? " checked" : ""}> noch offen</label></div>
    <div class="stzwei">${feld("Notiz", `<input class="in" id="tmNo" maxlength="200" value="${X.esc(t.note)}" autocomplete="off">`)}${feld("Semester, nur ohne Datum nötig", `<input class="in" id="tmS" maxlength="4" placeholder="z. B. FS27" value="${X.esc(t.sem || "")}" autocomplete="off">`)}</div>
    <div class="dlb"><button class="btn main" type="submit">Speichern</button>${neu ? "" : t.done ? `<button type="button" class="btn" data-st="wieder:${t.id}">Wieder öffnen</button>` : `<button type="button" class="btn" data-st="fertig:${t.id}">${A.fertig}</button>`}${neu ? "" : `<button type="button" class="btn" data-st="weg:${t.id}">Löschen</button>`}</div></form>
    ${neu || t.done ? "" : `<h3>Block für einen anderen Tag</h3><div class="stnach"><input class="in" type="date" id="tmBd" max="${X.today}" value="${X.today}" aria-label="Tag">${opt ? `<select class="in" id="tmBt" aria-label="Thema"><option value="">ohne Thema</option>${opt}</select>` : ""}<button type="button" class="btn" data-st="tag:${t.id}">Eintragen</button></div>`}
    ${frei.length && !t.done ? `<h3>Lernblöcke ohne Turm <small class="dimm">letzte 14 Tage</small></h3>${opt ? `<select class="in" id="tmZu" aria-label="Thema für die Zuordnung"><option value="">ohne Thema</option>${opt}</select>` : ""}<div class="cbv stfrei">${frei.map(r => `<button type="button" data-st="zuord:${t.id}:${X.esc(r.id)}">${deOf(r.d).slice(0, 6)}${menge(r) > 1 ? ` ×${menge(r)}` : ""}${r.note ? " " + X.esc(String(r.note).slice(0, 24)) : ""} <small>hierher</small></button>`).join("")}</div>` : ""}
    <p class="pnote">${t.art === "pruef" ? "Nach der Prüfung „Prüfung geschrieben“ antippen: 100 XP, egal wie sie lief." : t.art === "abgabe" ? "„Abgegeben“ trägt die Abgabe ein (50 XP) und schließt den Turm." : t.art === "vortrag" ? "Jeder laut geübte Durchlauf ist ein Ziegel. „Vortrag gehalten“ gibt 100 XP." : "Kleine Fristen brauchen oft nur einen Block."}</p>`, "studium", A.c);
  if (neu) setTimeout(() => { const el = $("#tmN"); if (el) el.focus(); }, 60);
}
function speichern(F){
  const D = X.D, id = F.dataset.id, n = $("#tmN").value.trim(); if (!n) return; const snap = JSON.stringify(D), alt = turm(id) || {id: X.uid(), done: "", th: []}, T = themen($("#tmT").value);
  const t = {...alt, art: $("#tmA").value, n, d: $("#tmD").value || "", e: $("#tmEf").value || "", bl: Math.max(0, parseInt($("#tmB").value) || 0), ki: $("#tmK").checked ? 1 : 0, gr: $("#tmG").checked ? 1 : 0, off: $("#tmO").checked ? 1 : 0, note: $("#tmNo").value.trim(), sem: /^(FS|HS)\d\d$/i.test($("#tmS").value.trim()) ? $("#tmS").value.trim().toUpperCase() : ""};
  t.th = T.map((x, i) => ({k: ((alt.th || []).find(y => y.n.toLowerCase() === x.n.toLowerCase()) || {}).k || `${X.uid()}${i}`, ...x})); if (!t.bl && t.th.length) t.bl = t.th.reduce((s, x) => s + x.bl, 0);
  D.studium.t = id ? D.studium.t.map(x => x.id === id ? t : x) : [...D.studium.t, t]; abgleich(D); tab = semVon(t) || tab; zu(); X.save(null); X.offerUndo(`${n} gespeichert`, snap);
}
function zeigEin(){
  zeig(kopf("🎓 Tabelle einfügen") + `<form id="tmE"><p class="pnote">Eine Zeile je Turm, so wie sie der Studium-Chat liefert: Art | Titel | Datum | Blöcke | Merkmale | Themen. Gleiche Titel werden aktualisiert, gelöscht wird nichts. Was nicht lesbar ist, wird übersprungen und genannt.</p><textarea class="in" id="tmEt" rows="12" placeholder="Prüfung | Fach | 15.06.2027 | 40 | | Themen: Kapitel 1 6; Probeklausuren 8&#10;Abgabe | Bericht | 30.05.2027 | 12 | eigene Frist 25.05.2027; Gruppe" aria-label="Tabelle"></textarea><div class="dlb"><button class="btn main" type="submit">Übernehmen</button><button type="button" class="btn" data-zu>Abbrechen</button></div></form>`, "studium", "#a58aff");
  setTimeout(() => { const el = $("#tmEt"); if (el) el.focus(); }, 60);
}
function einfuegen(){
  const E = einlesen($("#tmEt").value), D = X.D; if (!E.T.length) { X.toast("Ich konnte keine Zeile lesen."); return; }
  const snap = JSON.stringify(D); D.studium.t = uebernimm(D.studium.t, E.T, X.uid); abgleich(D); zu(); X.save(null);
  X.offerUndo(`${E.T.length} ${E.T.length === 1 ? "Turm" : "Türme"} übernommen${E.unklar.length ? `, ${E.unklar.length} nicht lesbar: ${E.unklar[0].slice(0, 30)}` : ""}`, snap);
}
