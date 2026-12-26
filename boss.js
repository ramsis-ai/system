// Monatsboss, neue Regeln ab dem ersten Boss mit v: 2 (Ramsis 26.12.2026: „Bosse sind für mich noch nicht so klar“). Reine Rechnung.
// Alles zählt von selbst aus dem Log: Die Haupttat macht viel Schaden, kleine Taten und jeder aktive Tag ein wenig.
const NAGEL = b => /^Naegel/.test(b.type) || /Nägel/.test(b.act || "") || /Nägel/.test(b.name || "");
export const TAGMAX = 12; // so viele aktive Tage zählen im Monat, damit die Haupttat wichtig bleibt
// Treffer: s = Schaden, max = höchstens je Tag, f = passt der Log-Eintrag?
export function regeln(b){
  if (NAGEL(b)) return [
    {n: "Kau-Impuls abgefangen", s: 1, max: 3, f: r => /^Kau-Impuls/.test(r.a), act: "Kau-Impuls abgefangen"},
    {n: "Tagesabschnitt ohne Kauen", s: 1, max: 3, f: r => /^Tagesabschnitt ohne/.test(r.a), act: "Tagesabschnitt ohne Nägelkauen", wie: "morgens, mittags oder abends"},
    {n: "Ein ganzer Tag ohne Kauen", s: 3, max: 1, f: r => /^Tag ohne Nägel/.test(r.a), act: "Tag ohne Nägelkauen"}
  ];
  return [{n: b.act || b.type, s: 3, max: 4, f: r => r.type === b.type, act: b.act || ""}];
}
export const lebenNeu = b => NAGEL(b) ? 30 : b.hp * 3 + 9; // z. B. 5 Sitzungen und 9 aktive Tage
// {dmg, je: [{...Regel, n mal, dmg}], tage, L: [{d, n, s}]} für den Monat des Bosses
export function kampf(b, log, aktiv, heute){
  const L = [], M = log.filter(r => r.d.slice(0, 7) === b.month), je = regeln(b).map(x => ({...x, mal: 0, dmg: 0})), T = {};
  M.forEach(r => { const i = je.findIndex(x => x.f(r)); if (i < 0) return; const k = i + r.d, frei = je[i].max - (T[k] || 0), n = Math.min(Math.max(0, frei), Math.max(1, Math.round(r.qty || 1))); if (n <= 0) return; T[k] = (T[k] || 0) + n; je[i].mal += n; je[i].dmg += n * je[i].s; L.push({d: r.d, n: je[i].n, s: n * je[i].s}); });
  let tage = 0; const bis = heute < b.month + "-31" ? heute : b.month + "-31"; for (let i = 1; i <= 31 && tage < TAGMAX; i++) { const d = `${b.month}-${String(i).padStart(2, "0")}`; if (d > bis) break; if (aktiv(d)) { tage++; L.push({d, n: "Aktiver Tag", s: 1}); } }
  L.sort((x, y) => x.d < y.d ? 1 : x.d > y.d ? -1 : y.s - x.s); return {je, tage, L, dmg: je.reduce((s, x) => s + x.dmg, 0) + tage};
}
// Ehrliche Rechnung, was noch fehlt: Haupttaten und aktive Tage bis zum Monatsende
export function plan(b, k, heute){
  const rest = b.hp - k.dmg; if (rest <= 0) return null; const ende = new Date(+b.month.slice(0, 4), +b.month.slice(5), 0).getDate(), tage = Math.max(1, ende - +heute.slice(8) + 1), a = Math.min(TAGMAX - k.tage, Math.round(tage * .6), rest), h = k.je[k.je.length === 1 ? 0 : 1], n = Math.ceil(Math.max(0, rest - a) / h.s);
  return {rest, tage, a, n, h: h.n, geht: n <= tage * h.max};
}
