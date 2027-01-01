// Auswertung (v145, Wunsch Ramsis 01.01.2027): Essen, Gewicht, Training und Schlaf gemeinsam, gerechnet im Gerät aus den eigenen Daten. Nichts wird gespeichert, es gibt keine Punkte.
// Zeitraum: die letzten vier vollen Wochen (Montag bis Sonntag). Dadurch ändert sich das Ergebnis nur montags und nicht jeden Tag.
// Höchstens drei Aussagen, jede nur bei genug Tagen und nur, wenn der Unterschied größer ist als die übliche Schwankung. Keine Diagnose, keine Empfehlung zum Abnehmen.
let X; const $ = s => document.querySelector(s);
const KCAL_KG = 7700; // Faustregel: rund 7.700 kcal je Kilogramm Körpermasse
export const MIN = {essen: 14, gewicht: 8, spanne: 14, gruppe: 5, teil: 800}; // teil: Tage darunter gelten als unvollständig eingetragen
const plus = (d, n) => { const t = new Date(d + "T12:00:00Z"); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); };
const nr = d => Math.round(Date.parse(d + "T12:00:00Z") / 864e5), mittel = L => L.reduce((a, b) => a + b, 0) / L.length, streu = (L, m = mittel(L)) => L.reduce((a, b) => a + (b - m) ** 2, 0) / (L.length - 1);
const de = (v, st = 0) => (Math.round(v * 10 ** st) / 10 ** st).toLocaleString("de-DE", {minimumFractionDigits: st, maximumFractionDigits: st}), tm = d => `${+d.slice(8)}.${+d.slice(5, 7)}.`;
const dauer = m => `${Math.floor(Math.round(m) / 60)} h ${String(Math.round(m) % 60).padStart(2, "0")}`;
// Letzte volle Woche endet am Sonntag vor heute
export function zeitraum(heute){ const wt = (new Date(heute + "T12:00:00Z").getUTCDay() + 6) % 7, bis = plus(heute, -wt - 1); return {von: plus(bis, -27), bis}; }
// Zwei Gruppen vergleichen: klar heißt, der Abstand ist größer als die Schwelle und als das Doppelte seines Standardfehlers
export function vergleich(A, B, schwelle){
  if (A.length < MIN.gruppe || B.length < MIN.gruppe) return {ok: false, a: A.length, b: B.length};
  const a = mittel(A), b = mittel(B), f = Math.sqrt(streu(A, a) / A.length + streu(B, b) / B.length); return {ok: true, a, b, na: A.length, nb: B.length, diff: a - b, klar: Math.abs(a - b) >= schwelle && Math.abs(a - b) > 2 * f};
}
// Gerade durch die Messungen: Steigung in kg je Tag mit Standardfehler
export function trend(W){
  const n = W.length, x = W.map(w => nr(w.d)), y = W.map(w => w.kg), mx = mittel(x), my = mittel(y), sxx = x.reduce((s, v) => s + (v - mx) ** 2, 0), k = x.reduce((s, v, i) => s + (v - mx) * (y[i] - my), 0) / sxx;
  return {k, se: Math.sqrt(x.reduce((s, v, i) => s + (y[i] - my - k * (v - mx)) ** 2, 0) / (n - 2) / sxx)};
}
export function rechne({heute, body, training, schlaf}){
  const Z = zeitraum(heute), in_ = x => x.d >= Z.von && x.d <= Z.bis, F = (body.food || []).filter(x => in_(x) && x.kcal >= MIN.teil), W = (body.weights || []).filter(x => in_(x) && x.kg > 0).sort((a, b) => a.d < b.d ? -1 : 1), T = new Set([...training].filter(d => in_({d})));
  const span = W.length ? nr(W[W.length - 1].d) - nr(W[0].d) : 0, wOk = W.length >= MIN.gewicht && span >= MIN.spanne, fOk = F.length >= MIN.essen, t = wOk ? trend(W) : null, kcal = F.length ? mittel(F.map(x => x.kcal)) : null;
  const wochen = [0, 1, 2, 3].map(i => { const a = plus(Z.von, i * 7), b = plus(a, 6), f = F.filter(x => x.d >= a && x.d <= b), w = W.filter(x => x.d >= a && x.d <= b); return {a, kcal: f.length ? mittel(f.map(x => x.kcal)) : null, n: f.length, kg: w.length ? mittel(w.map(x => x.kg)) : null}; });
  const verbrauch = t && fOk ? {v: kcal - t.k * KCAL_KG, pm: Math.max(200, 2 * t.se * KCAL_KG)} : null;
  const P = F.filter(x => x.protein > 0), eiweiss = vergleich(P.filter(x => T.has(x.d)).map(x => x.protein), P.filter(x => !T.has(x.d)).map(x => x.protein), 10);
  // Nacht nach dem Tag d = Aufwachtag d + 1. Nur eine Messart: Garmin, wenn es genug Nächte gibt, sonst die eingetragene Zeit im Bett
  const N = []; for (let d = Z.von; d <= Z.bis; d = plus(d, 1)) { const s = schlaf(plus(d, 1)); if (s && s.min) N.push({d, ...s}); }
  const gar = N.filter(x => x.src === "Garmin"), L = gar.length >= 2 * MIN.gruppe ? gar : N.filter(x => x.src !== "Garmin").length >= gar.length ? N.filter(x => x.src !== "Garmin") : gar;
  return {...Z, wochen, kcal, essen: F.length, messungen: W.length, span, wOk, fOk, t, verbrauch, training: T.size, eiweiss, naechte: L.length, art: L === gar ? "Garmin" : "Zeit im Bett", schlaf: vergleich(L.filter(x => T.has(x.d)).map(x => x.min), L.filter(x => !T.has(x.d)).map(x => x.min), 15)};
}
// ---------- Ansicht ----------
const karte = (ic, n, satz, innen, fuss) => `<section class="gaw-k"><h3>${ic} ${n}</h3><p class="gaw-s">${satz}</p>${innen}${fuss ? `<p class="gaw-f">${fuss}</p>` : ""}</section>`;
const stab = (n, wert, p, zusatz, kl = "") => `<div class="gaw-z ${kl}"><span>${n}</span><b>${wert}</b><em><i style="width:${Math.max(0, Math.min(100, p)).toFixed(0)}%"></i></em>${zusatz ? `<small>${zusatz}</small>` : ""}</div>`;
const fehlt = L => `<div class="gaw-o">${L.map(([n, ist, soll]) => `<div class="gaw-z${ist >= soll ? " da" : ""}"><span>${n}</span><b>${ist >= soll ? "✓ genug" : `${ist} von ${soll}`}</b><em><i style="width:${Math.min(100, ist / soll * 100).toFixed(0)}%"></i></em></div>`).join("")}</div>`;
function gewichtHtml(R){
  const n = "Gewicht und Kalorien";
  if (!R.wOk || !R.fOk) return karte("⚖️", n, "Dafür fehlen noch Tage.", fehlt([["Tage mit Essen", R.essen, MIN.essen], ["Messungen auf der Waage", R.messungen, MIN.gewicht]]), R.messungen >= MIN.gewicht && !R.wOk ? "Die Messungen liegen zu dicht beieinander. Es braucht mindestens zwei Wochen Abstand." : "");
  const wo = R.t.k * 7, ruhig = Math.abs(wo) < .1 || Math.abs(R.t.k) <= 2 * R.t.se, V = R.verbrauch, max = Math.max(...R.wochen.map(w => w.kcal || 0)), sinn = V.v > 1200 && V.v < 5000 && V.pm <= 600;
  return karte("⚖️", n, ruhig ? "Dein Gewicht ist ungefähr gleich geblieben." : `Dein Gewicht ist um ${de(Math.abs(wo), 1)} kg je Woche ${wo < 0 ? "gesunken" : "gestiegen"}.`,
    R.wochen.map(w => stab(`Woche ab ${tm(w.a)}`, w.kcal ? de(w.kcal) + " kcal am Tag" : "kein voller Tag", w.kcal ? w.kcal / max * 100 : 0, `${w.kg ? de(w.kg, 1) + " kg im Schnitt" : "nicht gewogen"}${w.kcal ? `, Essen an ${w.n} von 7 Tagen` : ""}`)).join("") +
    `<div class="gaw-v"><span>Geschätzter Verbrauch</span><b>${sinn ? `rund ${de(Math.round(V.v / 50) * 50)} kcal am Tag` : "noch nicht schätzbar"}</b><small>${sinn ? `Kann um ${de(Math.ceil(V.pm / 50) * 50)} kcal danebenliegen, und um mehr, wenn beim Essen etwas fehlt. Eingetragen hast du im Schnitt ${de(R.kcal)} kcal.` : "Das Gewicht schwankt noch zu stark, oder es fehlen Mahlzeiten."}</small></div>`);
}
function paar(ic, n, V, {mehr, gleich, a, b, fmt, na, nb, fuss, ziel}){
  if (!V.ok) return karte(ic, n, "Dafür fehlen noch Tage.", fehlt([[na, V.a, MIN.gruppe], [nb, V.b, MIN.gruppe]]));
  const max = Math.max(V.a, V.b, ziel || 0); return karte(ic, n, V.klar ? mehr(V.diff) : gleich, stab(a, fmt(V.a), V.a / max * 100, `aus ${V.na} ${na.startsWith("Nächte") ? "Nächten" : "Tagen"}`, "tr") + stab(b, fmt(V.b), V.b / max * 100, `aus ${V.nb} ${nb.startsWith("Nächte") ? "Nächten" : "Tagen"}`), fuss);
}
export function seite(){
  const B = $("#gawB"); if (!X || !B || !X.log) return;
  const R = rechne({heute: X.today, body: X.D.body, training: new Set(X.log.filter(r => r.type === "Training").map(r => r.d)), schlaf: X.schlaf}), ziel = +((X.D.ess || {}).ziel || {}).e || 0;
  $("#gawInfo").textContent = `${tm(R.von)} bis ${tm(R.bis)}`;
  const neu = `<div class="gaw-g">${gewichtHtml(R)}${paar("🥚", "Eiweiß und Training", R.eiweiss, {na: "Trainingstage mit Essen", nb: "Andere Tage mit Essen", a: "An Trainingstagen", b: "An anderen Tagen", fmt: v => de(v) + " g", ziel, fuss: ziel ? `Dein eigenes Ziel: ${de(ziel)} g.` : "", gleich: "Du isst an Trainingstagen ähnlich viel Eiweiß wie sonst.", mehr: d => `An Trainingstagen isst du ${de(Math.abs(d))} g ${d > 0 ? "mehr" : "weniger"} Eiweiß.`})}${paar("🌙", "Schlaf und Training", R.schlaf, {na: "Nächte nach Training", nb: "Nächte ohne Training", a: "Nach einem Training", b: "Ohne Training", fmt: dauer, fuss: R.art === "Garmin" ? "Gemessen von Garmin." : "Gerechnet mit der Zeit im Bett.", gleich: "Nach einem Training schläfst du ungefähr so lange wie sonst.", mehr: d => `Nach einem Training schläfst du ${de(Math.abs(d))} Minuten ${d > 0 ? "länger" : "kürzer"}.`})}</div>
    <p class="pnote">Die letzten vier vollen Wochen, neu jeden Montag. Tage unter ${de(MIN.teil)} kcal zählen nicht, weil dort meist Mahlzeiten fehlen. Zwei Dinge, die zusammen auftreten, müssen nichts miteinander zu tun haben. Das ist eine Rechnung aus deinen Einträgen, keine Diagnose.</p>`;
  if (B.innerHTML !== neu) B.innerHTML = neu;
}
export function start(ctx){ X = ctx; }
