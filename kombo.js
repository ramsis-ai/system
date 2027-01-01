// Combos (v145, Wahl Ramsis 01.01.2027): Wer zwei Dinge verbindet, bekommt einen kleinen Bonus, jede Combo einmal am Tag, zusammen höchstens MAX XP.
// „Körper“ (Sport und Dehnen) gab es schon immer und zählt auch davor. Alle anderen zählen ab KOMBO_AB, dem ersten Tag der ersten vollen Woche der Saison 2027, damit sich Altes nicht ändert.
// Gerechnet aus dem Log und den Aufgaben, nichts wird gespeichert. Nimmt man einen Eintrag zurück, ist auch die Combo wieder offen.
export const KOMBO_AB = "2027-01-04", KOMBO_MAX = 30, KOMBO_ARENA = 3, PAUSE = 7; // ARENA: so viele verschiedene Combos in einer Woche geben 1 Arena-Punkt
const log = (n, re, typ) => [n, t => t.log.some(r => typ ? r.type === typ : re.test(r.a))];
export const KOMBOS = [
  {id: "koerper", ic: "💪", n: "Körper", xp: 15, s: "Körper", T: [log("Sport", null, "Training"), log("Dehnen", null, "Dehnen")]},
  {id: "start", ic: "🌅", n: "Guter Start", xp: 10, s: "Disziplin", T: [log("Pünktlich aufgestanden", /^Pünktlich aufgestanden/), log("Tag geplant", null, "Planung")]},
  {id: "lernen", ic: "📚", n: "Lernen", xp: 10, s: "Geist", T: [log("Lernblock", null, "Lernblock"), log("Karteikarten", /^Probefragen/)]},
  {id: "drei", ic: "✅", n: "Dreierpack", xp: 10, s: "Disziplin", T: [["Drei Aufgaben", t => t.auf.length >= 3, t => `${Math.min(3, t.auf.length)} von 3 Aufgaben`], ["Der Frosch dabei", t => t.auf.some(x => x.frog)]]},
  {id: "abend", ic: "🌙", n: "Ruhiger Abend", xp: 10, s: "Disziplin", T: [log("Abendroutine", /^Abendroutine/), log("30 Minuten handyfrei", /^Handyfrei vor dem Schlafen/)]},
  {id: "wieder", ic: "🔁", n: "Wieder da", xp: 10, s: "Disziplin", T: [["Etwas, das 7 Tage liegen blieb", t => !!t.wieder, t => t.wieder ? `Wieder geschafft: ${t.wieder}` : "Etwas, das 7 Tage liegen blieb"]]}
];
// „Wieder da“ zählt nur für Dinge, die guttun und die man öfter vorhat. Kein Kino, keine Serie, keine Prüfung, kein Rückfall, und nichts mit festem Wochentakt (Vorlesung, Wochenrückblick), sonst käme der Bonus jede Woche von selbst
const GUT = new Set(["Training", "Dehnen", "Koerper", "Ernaehrung", "Lernblock", "Vortrag", "Auftreten", "Planung", "Abschluss", "Mundart", "Pflege", "Naegelfrei", "Finanzen", "Aufstehen", "Schlaf", "Schlafziel", "Handy", "Podcast", "Hoerbuch", "Cardistry", "Mentalism", "Active"]);
const num = d => Math.round(Date.parse(d + "T12:00:00Z") / 864e5), montag = d => { const t = new Date(d + "T12:00:00Z"); t.setUTCDate(t.getUTCDate() - (t.getUTCDay() + 6) % 7); return t.toISOString().slice(0, 10); };
// Alle Tage auf einmal: gibt je Tag {da: [Kennungen], xp, teil: {Fähigkeit: XP}, arena}
export function kombos(byDay, tasks, tage){
  const auf = {}, last = {}, woche = {}, R = {}; tasks.forEach(t => { if (t.done) (auf[t.done] ||= []).push(t); });
  // Einträge vor dem ersten Tag der Zählung zählen als „schon einmal gemacht“
  const merke = d => { (byDay[d] || []).forEach(r => { if (GUT.has(r.type)) last[r.type] = d; }); };
  Object.keys(byDay).filter(d => d < (tage[0] || "")).sort().forEach(merke);
  for (const d of tage) {
    const L = byDay[d] || [], w = L.find(r => GUT.has(r.type) && last[r.type] && num(d) - num(last[r.type]) > PAUSE), t = {log: L, auf: auf[d] || [], wieder: w ? w.a : ""}, neu = d >= KOMBO_AB;
    const da = KOMBOS.filter(k => (neu || k.id === "koerper") && k.T.every(x => x[1](t))); let rest = neu ? KOMBO_MAX : 99; const teil = {};
    da.forEach(k => { const x = Math.min(rest, k.xp); rest -= x; if (x) teil[k.s] = (teil[k.s] || 0) + x; });
    let arena = 0; if (neu && da.length) { const W = woche[montag(d)] ||= new Set(), vor = W.size; da.forEach(k => W.add(k.id)); arena = vor < KOMBO_ARENA && W.size >= KOMBO_ARENA ? 1 : 0; }
    R[d] = {da: da.map(k => k.id), xp: Object.values(teil).reduce((a, b) => a + b, 0), teil, arena, t, woche: (woche[montag(d)] || new Set()).size}; merke(d);
  }
  return R;
}
// Anzeige unter der Täglichen Quest: Geschafftes und Angefangenes sofort, der Rest zum Aufklappen
export function html(x, esc){
  if (!x || !x.kt) return ""; const K = x.kt, zeile = k => { const fertig = K.da.includes(k.id); return `<li class="${fertig ? "da" : ""}"><span class="kbo-i">${k.ic}</span><div><b>${k.n}</b><small>${k.T.map(p => `<span class="${p[1](K.t) ? "ok" : ""}">${p[1](K.t) ? "✓" : "○"} ${esc(p[2] ? p[2](K.t) : p[0])}</span>`).join("")}</small></div><em>${fertig ? "✓ " : ""}+${k.xp} XP</em></li>`; };
  const zeigen = KOMBOS.filter(k => K.da.includes(k.id) || k.T.length > 1 && (k.T.some(p => p[1](K.t)) || k.id === "drei" && K.t.auf.length)), rest = KOMBOS.filter(k => !zeigen.includes(k));
  return `<h3>Combos <small>${K.xp} von ${KOMBO_MAX} XP heute</small></h3>${zeigen.length ? `<ul>${zeigen.map(zeile).join("")}</ul>` : `<p class="pnote">Heute ist noch keine angefangen.</p>`}${rest.length ? `<details><summary>${zeigen.length ? "Weitere Combos" : "Alle Combos"} (${rest.length})</summary><ul>${rest.map(zeile).join("")}</ul></details>` : ""}<p class="pnote">Diese Woche ${Math.min(KOMBO_ARENA, K.woche)} von ${KOMBO_ARENA} verschiedenen Combos${K.woche >= KOMBO_ARENA ? ": 1 Arena-Punkt ist sicher." : " für 1 Arena-Punkt."}</p>`;
}
