// Bank, Rechenteil (v106): Fixkosten, Alltagsausgaben, Monatsbudgets und feste Spar-Regeln. Reine Funktionen, keine Beträge im Code.
// Gerechnet wird in CHF. Gold bleibt in Euro: Ein Eintrag in CHF trägt chf (Original) und amt (umgerechnet in Euro).
import { addDays, ALLTAG } from "./engine.js?v=106";
export const RH = {m: ["monatlich", 1], q: ["pro Quartal", 1 / 3], h: ["pro Halbjahr", 1 / 6], j: ["pro Jahr", 1 / 12], w: ["pro Woche", 52 / 12]};
export const FIXG = [["Wohnen", "🏠"], ["Gesundheit", "🩺"], ["Mobilität", "🚋"], ["Internet & Handy", "📶"], ["Abos", "🔁"], ["Versicherung", "🛡️"], ["Sparen", "🌱"], ["Sonstiges", "📦"]];
export const CHF = v => (Math.round(v) === 0 ? 0 : v).toLocaleString("de-DE", {minimumFractionDigits: 0, maximumFractionDigits: 0}) + " CHF";
export const CHF2 = v => v.toLocaleString("de-DE", {minimumFractionDigits: 2, maximumFractionDigits: 2}) + " CHF";
const num = v => Number(v) || 0;
export const inChf = (x, kurs) => x.cur === "EUR" ? num(x.amt) * kurs : num(x.amt);
export const proMonat = (x, kurs) => inChf(x, kurs) * (RH[x.r] || RH.m)[1];
export const laeuft = (x, tag) => !x.ende || x.ende >= tag;
export const ausChf = (s, kurs) => s.chf != null ? num(s.chf) : num(s.amt) * kurs;
const vorM = m => { const [y, k] = m.split("-").map(Number); return k === 1 ? `${y - 1}-12` : `${y}-${String(k - 1).padStart(2, "0")}`; };
const tageIn = m => { const [y, k] = m.split("-").map(Number); return new Date(y, k, 0).getDate(); };

export function lage(B, spend, today){
  const kurs = num(B.kurs), m0 = today.slice(0, 7), tag = +today.slice(8), n = tageIn(m0), fix = B.fix.filter(x => laeuft(x, today)), S = L => L.reduce((s, x) => s + x, 0);
  const je = m => { const o = {}; spend.forEach(s => { if (s.d.startsWith(m)) o[s.cat || "Sonstiges"] = (o[s.cat || "Sonstiges"] || 0) + ausChf(s, kurs); }); return o; };
  const M = {}, ms = []; let m = m0; for (let i = 0; i < 6; i++) { M[m] = je(m); ms.unshift(m); m = vorM(m); }
  const erster = spend.reduce((a, s) => s.d < a ? s.d : a, "9999").slice(0, 7), voll = ms.filter(k => k < m0 && k >= erster).slice(-3), schnitt = c => voll.length ? S(voll.map(k => M[k][c] || 0)) / voll.length : null;
  const ein = S(B.ein.filter(x => laeuft(x, today)).map(x => proMonat(x, kurs))), fixS = S(fix.map(x => proMonat(x, kurs))), bud = S(ALLTAG.map(c => num(B.bud[c])));
  const konsum = S(Object.entries(M[m0]).filter(([c]) => !ALLTAG.includes(c)).map(([, v]) => v)), alltag = S(Object.entries(M[m0]).filter(([c]) => ALLTAG.includes(c)).map(([, v]) => v));
  return {kurs, m0, tag, n, rest: n - tag + 1, fix, ein, fixS, bud, frei: ein - fixS - bud, M, ms, voll, schnitt, konsum, alltag, spend};
}

// Spar-Regeln: jede liefert höchstens einen Hinweis. jahr = was höchstens drin ist, in CHF pro Jahr. Keine Regel rät einen Betrag.
export function hebel(B, spend, today){
  const L = lage(B, spend, today), A = [], ab30 = addDays(today, -29), letzte = spend.filter(s => s.d >= ab30 && s.d <= today);
  if (L.ein && L.fixS && L.frei < 0) A.push({warn: 1, ic: "🕳️", t: `Dir fehlen ${CHF(-L.frei)} im Monat`, txt: `Fixkosten und Alltag kosten mehr, als reinkommt. Wäre es mein Geld, gäbe es keinen Wunschlisten-Kauf, bis die Lücke zu ist.`, jahr: 0});
  else if (L.ein && L.fixS && L.frei < L.ein * .05) A.push({warn: 1, ic: "⚖️", t: `Nur ${CHF(L.frei)} Luft im Monat`, txt: `Eine einzige unerwartete Rechnung frisst das auf. Ich würde Neues erst kaufen, wenn ein kleiner Puffer da ist.`, jahr: 0});
  const abos = L.fix.filter(x => x.g === "Abos" && !x.ok && !x.ende).map(x => [x, proMonat(x, L.kurs) * 12]).sort((a, b) => b[1] - a[1]), aboS = abos.reduce((s, x) => s + x[1], 0);
  if (abos.length) { const [x, j] = abos[0], teil = abos.length > 1 ? ` Diese ${abos.length} Abos zusammen: ${CHF(aboS)} im Jahr.` : ""; A.push({ic: "🔁", t: `Größtes Abo: ${x.n}`, txt: `Kostet ${CHF(j)} im Jahr. Ich würde prüfen, ob eine kleinere Stufe reicht oder ein Monat Pause geht.${teil}`, jahr: j}); }
  const bald = L.fix.filter(x => x.ende && x.ende <= addDays(today, 60)).sort((a, b) => a.ende < b.ende ? -1 : 1)[0];
  if (bald) { const j = proMonat(bald, L.kurs) * 12; A.push({ic: "⏳", t: `${bald.n} endet am ${+bald.ende.slice(8)}.${+bald.ende.slice(5, 7)}.`, txt: `Prüfe, dass es sich nicht verlängert. Das spart ${CHF(j)} im Jahr.`, jahr: j}); }
  // viele kleine Käufe derselben Art
  const K = {}; letzte.filter(s => !ALLTAG.includes(s.cat) || s.cat === "Mittagessen unterwegs").forEach(s => { const k = K[s.cat] = K[s.cat] || {n: 0, s: 0}; k.n++; k.s += ausChf(s, L.kurs); });
  const klein = Object.entries(K).filter(([, k]) => k.n >= 4).sort((a, b) => b[1].s - a[1].s)[0];
  if (klein) { const [c, k] = klein, j = k.s / 30 * 365; A.push({ic: c === "Mittagessen unterwegs" ? "🥪" : "🪙", t: `${c}: ${k.n} Mal in 30 Tagen`, txt: c === "Mittagessen unterwegs" ? `Zusammen ${CHF(k.s)}, aufs Jahr ${CHF(j)}. Jedes zweite Mal etwas mitnehmen spart bis zu ${CHF(j / 2)}, abzüglich Zutaten.` : `Zusammen ${CHF(k.s)}, aufs Jahr ${CHF(j)}. Jeden zweiten Kauf weglassen spart ${CHF(j / 2)}.`, jahr: j / 2}); }
  // Bereich deutlich über dem eigenen Schnitt oder über dem Budget
  const mehr = Object.entries(L.M[L.m0]).map(([c, v]) => [c, v, L.schnitt(c), num(B.bud[c])]).filter(([, v, s, b]) => b ? v > b : s > 0 && v > s * 1.25 && v - s > 15).map(([c, v, s, b]) => [c, v, b || s, !!b]).sort((a, b) => (b[1] - b[2]) - (a[1] - a[2]))[0];
  if (mehr) { const [c, v, s, b] = mehr; A.push({ic: "📈", t: `${c}: ${CHF(v - s)} über ${b ? "dem Budget" : "deinem Schnitt"}`, txt: `${CHF(v)} statt ${CHF(s)}. Für den Rest des Monats würde ich hier nur noch das Nötigste kaufen.`, jahr: (v - s) * 12}); }
  const gross = letzte.filter(s => !ALLTAG.includes(s.cat) && ausChf(s, L.kurs) >= 40).sort((a, b) => ausChf(b, L.kurs) - ausChf(a, L.kurs))[0];
  if (gross) A.push({ic: "🤔", t: `Größter Einzelkauf: ${gross.what || gross.cat}`, txt: `${CHF(ausChf(gross, L.kurs))}. Würdest du ihn heute noch einmal machen? Wenn nein, was hat ihn ausgelöst?`, jahr: 0, frage: 1});
  return A.sort((a, b) => (b.warn || 0) - (a.warn || 0) || (a.frage || 0) - (b.frage || 0) || b.jahr - a.jahr);
}

// Ein Satz direkt nach dem Eintragen
export function sofort(B, spend, today, s, restGold){
  const L = lage(B, spend, today), v = L.M[L.m0][s.cat] || 0, b = num(B.bud[s.cat]);
  if (!s.d.startsWith(L.m0)) return "";
  if (ALLTAG.includes(s.cat)) {
    if (!b) return `${s.cat}: ${CHF(v)} in diesem Monat. Leg in der Bank ein Budget fest, dann rechne ich mit.`;
    return v > b ? `${s.cat}: ${CHF(v - b)} über dem Budget von ${CHF(b)}. Wäre es mein Geld: erst Vorräte aufbrauchen, dann neu einkaufen.` : `${s.cat}: ${CHF(v)} von ${CHF(b)}. Es bleiben ${CHF2((b - v) / L.rest)} pro Tag bis Monatsende.`;
  }
  const L30 = spend.filter(x => x.cat === s.cat && x.d >= addDays(today, -29) && x.d <= today), su = L30.reduce((a, x) => a + ausChf(x, L.kurs), 0);
  if (L30.length >= 3) return `${s.cat}: der ${L30.length}. Kauf in 30 Tagen, zusammen ${CHF(su)}. Aufs Jahr gerechnet wären das ${CHF(su / 30 * 365)}.`;
  if (ausChf(s, L.kurs) >= 40) return `${CHF(ausChf(s, L.kurs))} auf einmal. Lag der Kauf 48 Stunden auf der Liste? Falls nein, merk dir den Auslöser fürs nächste Mal.`;
  return restGold ? `Noch ${restGold} Gold für diesen Monat.` : "";
}

// Zeilen einlesen: „Fix: Miete; 1000 CHF; monatlich; Wohnen“ oder aus Excel kopiert (Tabulator). Liefert auch, was nicht lesbar war.
export function einlesen(text){
  const E = {kurs: 0, fix: [], ein: [], bud: {}, unklar: []}, Z = t => { const m = String(t).match(/-?\d[\d.'’ ]*(?:,\d+)?/); if (!m) return NaN; let z = m[0].replace(/['’ ]/g, ""); z = /,\d+$/.test(z) ? z.replace(/\./g, "").replace(",", ".") : /^-?\d{1,3}(\.\d{3})+$/.test(z) ? z.replace(/\./g, "") : z; return parseFloat(z); };
  text.split(/\r?\n/).map(z => z.trim()).filter(z => z && !/^(bank|#)/i.test(z)).forEach(z => {
    let art = "fix"; const v = z.match(/^(kurs|fix|abo|einnahme|budget)\s*:\s*/i); if (v) { art = v[1].toLowerCase(); z = z.slice(v[0].length); }
    if (art === "kurs") { const k = Z(z); if (k > .3 && k < 3) E.kurs = k; else E.unklar.push(z); return; }
    const T = z.split(/\s*[;\t|]\s*/).filter(Boolean), n = T[0], R = T.slice(1), iA = R.findIndex(x => /\d/.test(x) && !/\d{1,2}\.\d{1,2}\.\d{2,4}|\d{4}-\d\d-\d\d/.test(x)); if (!n || iA < 0) { E.unklar.push(z); return; }
    const amt = Z(R[iA]), alles = " " + R.join(" ") + " ", cur = /chf|fr\b|franken/i.test(alles) ? "CHF" : /€|eur/i.test(alles) ? "EUR" : "CHF"; if (!(amt >= 0)) { E.unklar.push(z); return; }
    if (art === "budget") { const c = ALLTAG.find(a => a.toLowerCase() === n.toLowerCase()) || ALLTAG.find(a => a.toLowerCase().startsWith(n.toLowerCase().split(" ")[0])); if (c) E.bud[c] = amt; else E.unklar.push(z); return; }
    const r = /quartal|viertel/i.test(alles) ? "q" : /halb/i.test(alles) ? "h" : /jahr|jährlich|jaehrlich/i.test(alles) ? "j" : /woche|wöchentlich/i.test(alles) ? "w" : "m", d = alles.match(/(\d{1,2})\.(\d{1,2})\.(\d{2,4})/), iso = alles.match(/\d{4}-\d\d-\d\d/);
    const ende = iso ? iso[0] : d ? `${d[3].length === 2 ? "20" + d[3] : d[3]}-${d[2].padStart(2, "0")}-${d[1].padStart(2, "0")}` : "", ok = /brauche ich/i.test(alles) ? 1 : 0, g = art === "abo" ? "Abos" : (FIXG.find(([k]) => R.some(x => x.toLowerCase() === k.toLowerCase())) || ["Sonstiges"])[0];
    const x = {n, amt, cur, r, ende}; if (art === "einnahme") E.ein.push(x); else E.fix.push({...x, g, ok});
  });
  return E;
}

export function textFinanz(B, spend, today, mon){
  const L = lage(B, spend, today), z = [`BANK-EXPORT ${mon} (aus der App, alles in CHF pro Monat, Kurs 1 EUR = ${String(L.kurs).replace(".", ",")} CHF)`, `Einnahmen ${CHF(L.ein)}, Fixkosten ${CHF(L.fixS)}, Alltagsbudgets ${CHF(L.bud)}, bleibt ${CHF(L.frei)}`, "", "Fixkosten:"];
  L.fix.slice().sort((a, b) => proMonat(b, L.kurs) - proMonat(a, L.kurs)).forEach(x => z.push(`- ${x.n} (${x.g}): ${CHF2(proMonat(x, L.kurs))}${x.ende ? ", endet " + x.ende : ""}`));
  z.push("", "Ausgaben nach Bereich (dieser Monat | Schnitt der Vormonate | Budget):");
  Object.entries(L.M[L.m0]).sort((a, b) => b[1] - a[1]).forEach(([c, v]) => { const s = L.schnitt(c); z.push(`- ${c}: ${CHF2(v)} | ${s == null ? "–" : CHF2(s)} | ${B.bud[c] ? CHF(num(B.bud[c])) : "–"}`); });
  z.push("", "Auffällig laut App:"); hebel(B, spend, today).slice(0, 5).forEach(h => z.push(`- ${h.t}: ${h.txt}`));
  z.push("", "Bitte analysiere das, als wäre es dein eigenes Geld: Wo würdest du zuerst sparen, was würdest du lassen, was lohnt den Aufwand nicht? Höchstens 3 Schritte, mit Betrag pro Jahr. Widersprich mir, wenn etwas unklug ist.");
  return z.join("\n");
}
