// Dorf gestalten, Bewohner und Vollmond-Event (v106): Fenster und Karten. Rechnung und Texte in extras.js, gemeinsames Fenster aus alltag.js.
import { addDays, deOf } from "./engine.js?v=141";
import { attribute } from "./werte.js?v=141";
import { SCHMUCK, HAUSSKIN, BEWOHNER, ARTN, extraVon, hatExtra, heim, saetze, vollmonde, MOND0, MSTUFEN, MBOSS, mondlicht, mondLohn, lohnText, phasen, bossLohn, VORBOTE } from "./extras.js?v=141";
import { PFAD, stufe, wahl, WOCHE, RUECK, fleiss, liga, ligaLohn, LIGEN, AUF, LSTART, LIGAESSENZ } from "./fleiss.js?v=141";
import { etappe, level, AM_TAG } from "./etappe.js?v=141";
import { fahrplan, bilanz, systemFuer, monatName, FRAGEN, checkText } from "./fahrplan.js?v=141";
import { regeln, kampf, plan, lebenNeu, TAGMAX } from "./boss.js?v=141";
import { termine, saisonStand, saisonLohn } from "./saison.js?v=141";
import { TIERE, BESONDERE, tierVon, tierFertig, tierBild, tierSelt, heldSzene } from "./begleiter.js?v=141";
import { zeig, kopf, erweitere, zu, kopiere } from "./alltag.js?v=141";
import { bildUrl, lookNr } from "./dorf.js?v=141";
import { RAR, SKINR, rarChip } from "./rar.js?v=141";

import { nachfolger, AKAD_AB } from "./stand.js?v=141";
let X; const $ = s => document.querySelector(s);
const HAUS = [["rathaus", "Rathaus"], ["bib", "Bibliothek"], ["akad", "Akademie"], ["wunder", "Wunderkammer"], ["radio", "Radio"], ["oper", "Oper"], ["halle", "Trainingshalle"], ["arena", "Arena"], ["dojo", "Dojo"], ["schatz", "Schatzkammer"], ["farm", "Farm"], ["brunnen", "Brunnen"], ["bank", "Bank"], ["kino", "Kino"], ["festung", "Kriegsfestung"]];
const hname = id => (HAUS.find(h => h[0] === id) || [0, ""])[1];
// Zur Wahl stehen nur Gebäude, die es in dieser Saison gibt (ab 2027 die Akademie statt des Radios). Was am alten Feld hing, zieht mit um (nachfolger)
const haeuser = () => { const G = X.state && X.state.geb; return G ? HAUS.filter(([h]) => h === "festung" || G.some(b => b.id === h)) : HAUS; }, jetzt = id => X.state && X.state.geb && id ? nachfolger(id, X.state.geb.some(b => b.id === "akad") ? AKAD_AB : "") : id;
export function start(ctx){
  X = ctx; erweitere({dorf: zeigDorf, bew: sprich, wohin: zeigWohin, mond: zeigMond, sai: holSaison, pruef: zeigPruef, liga: holLiga, pfad: holPfad, etp: etpKlick, check: zeigCheck}, klick);
  document.addEventListener("dorfleute", e => { const d = e.detail; if (d.tier) X.zeigeTier(d.tier); else sprich(d.bew, true); });
}
// Was das Dorf zum Zeichnen braucht (base.js): Schmuck, Skins, Tiere an ihren Gebäuden, Namen der Bewohner
export function fuersDorf(){
  const D = X.D, w = {}; D.inv.pets.map(tierVon).filter(t => t && tierFertig(t) && D.equip.pet !== t.id).forEach(t => { const h = jetzt(heim(t, D.dorf)); if (h) (w[h] = w[h] || []).push(t); });
  return {s: Object.fromEntries(Object.entries(D.dorf.s).filter(([, k]) => k && hatExtra(D.inv, "s:" + k)).map(([h, k]) => [jetzt(h), SCHMUCK.find(x => x.id === k)])), k: Object.fromEntries(Object.entries(D.dorf.k).filter(([, k]) => k && hatExtra(D.inv, "k:" + k)).map(([h, k]) => [jetzt(h), HAUSSKIN.find(x => x.id === k)])), w, b: unterwegs()};
}

// 8 Wege, bis zu 10 Bewohner: Wer da ist, geht zuerst. Sind es mehr als 8, wechseln sie täglich, die seltenen sind immer dabei
function unterwegs(){ const da = BEWOHNER.filter(b => hatExtra(X.D.inv, "b:" + b.id)), n = Math.round(Date.parse(X.today) / 864e5), oft = da.slice(0, -4), fest = da.slice(-4), L = da.length <= 8 ? da : [...fest, ...oft.map((_, i) => oft[(i + n) % oft.length]).slice(0, 4)]; return Array.from({length: 8}, (_, i) => L[i] || null); }
// ---------- Bewohner sprechen ----------
function kontext(){
  const ex = X.state.extra, L = ex.log, h = X.today, seit = f => { const d = L.filter(f).reduce((m, r) => r.d > m ? r.d : m, ""); return d ? Math.round((Date.parse(h) - Date.parse(d)) / 864e5) : -1; }, am = (d, re) => L.some(r => r.d === d && re.test(r.a)), wo = addDays(h, -6);
  const st = Object.entries(X.D.tb || {}).filter(([d, t]) => d >= addDays(h, -30) && (t.s || []).length).flatMap(([, t]) => t.s), A = attribute(ex).A, z = vollmonde(h, 1)[0], j = (X.state.geb || []).find(b => X.baubar && X.baubar(b));
  const tag = ex.days[ex.days.length - 1] || {};
  return {uhr: new Date().getHours(), wt: new Date(h + "T12:00:00").getDay(), level: ex.level, stolz: st.length ? st[Math.floor(Math.random() * st.length)] : "", naechst: j ? {n: j.name} : null, plan: am(h, /^Tagesplanung/), train: seit(r => r.type === "Training"), konsum: tag.sk || 0, serie: tag.sp || 0, kraft: (A.find(a => a.id === "kraft") || {}).w || 0, schwach: ([...A].sort((a, b) => a.neu - b.neu)[0] || {}).n || "", stark: ([...A].sort((a, b) => b.w - a.w)[0] || {}).n || "", taten: L.length, seit: ex.days.length,
    lernHeute: L.filter(r => r.d === h && r.type === "Lernblock").reduce((s, r) => s + r.qty, 0), lern: seit(r => r.type === "Lernblock"), news: seit(r => /^News/.test(r.a)), impuls: L.filter(r => r.d >= wo && /^(Impulskauf wid|Kau-Impuls|Scroll-Impuls)/.test(r.a)).reduce((s, r) => s + r.qty, 0), vortrag: seit(r => /^Vortrag/.test(r.a)), mund: L.filter(r => /^Mundart/.test(r.a)).length,
    essen: ((X.D.body || {}).food || []).some(f => f.d === h && f.kcal > 0), geld: am(h, /^(Ausgaben eingetragen|Budget-Check)/), schlaf: am(h, /^Schlafziel/), mond: z ? Math.round((Date.parse(z.voll) - Date.parse(h)) / 864e5) : 99};
}
const gesagt = {};
const portrait = b => `<span class="bwp sr-${b.s}"><img src="${bildUrl(X.umland(), "geher_" + b.f)}" alt="" width="92" height="92"></span>`;
function satz(id){ const L = saetze(id, kontext()), i = gesagt[id] = ((gesagt[id] ?? -1) + 1) % L.length; return L[i]; }
let bT = null;
function sprich(id, klein){
  const b = BEWOHNER.find(x => x.id === id), k = $("#bewK"); if (!k) return; clearTimeout(bT);
  const da = b && hatExtra(X.D.inv, "b:" + b.id);
  k.innerHTML = da ? `${portrait(b)}<div><b>${b.n}</b> <small>${b.r}</small> ${rarChip(b.s)}<p>${X.esc(satz(id))}</p></div><button type="button" class="dlx" data-bewzu aria-label="Schließen">✕</button>` : `<div><b>Ein Reisender</b><p>„Ich bin nur auf der Durchreise. Beim nächsten Vollmond überlege ich, ob ich bleibe.“</p></div><button type="button" class="dlx" data-bewzu aria-label="Schließen">✕</button>`;
  if (!klein) { zu(); setTimeout(() => k.scrollIntoView({behavior: "smooth", block: "center"}), 60); }
  k.dataset.bew = id || ""; k.className = "on" + (da ? " sr-" + b.s : ""); bT = setTimeout(() => k.classList.remove("on"), 9000);
}
document.addEventListener("click", e => { const k = $("#bewK"); if (!k || !k.contains(e.target)) return; if (e.target.closest("[data-bewzu]")) { k.classList.remove("on"); return; } if (k.dataset.bew) sprich(k.dataset.bew, true); });

// ---------- Dorf gestalten ----------
const schmuckBild = s => `<img src="img/dinge/${s.id}.webp?b=1" alt="" width="120" height="120" loading="lazy">`;
const hausBild = (h, skin, wahl) => { const g = (X.state.geb || []).find(b => b.id === h) || {}; return `<svg viewBox="0 0 100 100" class="hsb" aria-hidden="true"><image href="${X.hausUrl(h, wahl)}" width="100" height="100" preserveAspectRatio="xMidYMid meet"${skin ? ` filter="url(#hs-${skin})"` : ""}/></svg>`; };
const ort = (obj, id) => Object.entries(obj).filter(([, k]) => k === id).map(([h]) => hname(h)).join(", ");
function zeigDorf(){
  const D = X.D, inv = D.inv, da = L => L.filter(x => hatExtra(inv, x)).length, tiere = inv.pets.map(tierVon).filter(t => t && tierFertig(t));
  const zeile = (L, art, bild, obj) => `<div class="dxg">${L.map(s => { const h = hatExtra(inv, `${art}:${s.id}`), o = h && ort(obj, s.id); return `<button type="button" class="dx sr-${s.r}${h ? "" : " zu"}${o ? " steht" : ""}"${h ? ` data-do="dxwahl" data-v="${art}:${s.id}"` : " disabled"}>${bild(s)}<b>${h ? s.n : "???"}</b><small>${h ? o || "noch nicht aufgestellt" : s.von || (art === "s" ? "Vollmond" : "Vollmond oder Boss")}</small>${rarChip(s.r)}</button>`; }).join("")}</div>`;
  zeig(kopf("🏘️ Dein Dorf", "gestalten") + `<p class="pnote">Alles hier kommt aus Events und von Bossen, also durch deine Taten.</p>
    <h3>Bewohner <small class="dimm">${da(BEWOHNER.map(b => "b:" + b.id))} von ${BEWOHNER.length}</small></h3><div class="dxb">${BEWOHNER.map(b => { const h = hatExtra(inv, "b:" + b.id); return `<button type="button" class="sr-${b.s}${h ? "" : " zu"}"${h ? ` data-do="dxbew" data-v="${b.id}"` : " disabled"}>${portrait(b)}<span><b>${h ? b.n : "???"}</b><small>${h ? b.r : "zieht nach einem Event ein"}</small></span>${rarChip(b.s)}</button>`; }).join("")}</div>
    <h3>Schmuck <small class="dimm">${da(SCHMUCK.map(b => "s:" + b.id))} von ${SCHMUCK.length}</small></h3>${zeile(SCHMUCK, "s", schmuckBild, D.dorf.s)}
    <h3>Gebäude-Skins <small class="dimm">${da(HAUSSKIN.map(b => "k:" + b.id))} von ${HAUSSKIN.length}</small></h3>${zeile(HAUSSKIN, "k", s => hausBild("rathaus", s.id), D.dorf.k)}
    ${lookTeil()}
    ${tiere.length ? `<h3>Tiere und ihr Zuhause</h3><div class="dxt">${tiere.map(t => `<label><span>${tierBild(t, "s")}</span><b>${X.esc(t.n)}</b><select class="in" data-heim="${t.id}" aria-label="Zuhause von ${X.esc(t.n)}">${D.equip.pet === t.id ? `<option>begleitet dich gerade</option>` : [["", "nicht im Dorf"], ...haeuser()].map(([h, n]) => `<option value="${h}"${jetzt(heim(t, D.dorf)) === h ? " selected" : ""}>${n}</option>`).join("")}</select></label>`).join("")}</div>` : ""}`, "dorf", "#7dffb0");
}
// v121 (Ramsis 29.12.2026): Aussehen je Gebäude. Zur Wahl steht jedes Zeitalter, das ein Gebäude einmal erreicht hat, dazu die Welten aus Sets. D.dorf.a = {Gebäude: Kennung}, leer = wie die Stufe
const lookHaeuser = () => haeuser().filter(([h]) => !((X.state.geb || []).find(b => b.id === h) || {}).lock).map(([h, n]) => [h, n, X.lookListe(h)]);
function lookTeil(){
  const H = lookHaeuser().filter(x => x[2].length > 1 || x[2].some(z => z.set)), a = X.D.dorf.a || {}, alle = []; if (!H.length) return "";
  H.forEach(x => x[2].forEach(z => { if (!alle.some(y => y.id === z.id)) alle.push(z); })); alle.sort((p, q) => lookNr(p.id) - lookNr(q.id));
  const opt = (L, an) => L.map(z => `<option value="${z.id}"${an === z.id ? " selected" : ""}>${z.n}</option>`).join("");
  return `<h3>Aussehen der Gebäude <small class="dimm">${H.filter(([h, , L]) => a[h] && L.some(z => z.id === a[h])).length} von ${H.length} gewählt</small></h3><p class="pnote">Jedes Zeitalter, das ein Gebäude einmal erreicht hat, bleibt wählbar. Welten kommen mit dem vierten Teil eines Sets. Die Stufe zählt weiter wie bisher.</p><div class="dxt dxa"><label><span class="dxai">🏘️</span><b>Ganzes Dorf</b><select class="in" data-look="*" aria-label="Aussehen für das ganze Dorf"><option value="">einzeln wählen</option><option value="-">alles wie die Stufe</option>${opt(alle, "")}</select></label>${H.map(([h, n, L]) => { const w = a[h] && L.some(z => z.id === a[h]) ? a[h] : ""; return `<label><span>${hausBild(h)}</span><b>${n}</b><select class="in" data-look="${h}" aria-label="Aussehen: ${n}"><option value="">wie die Stufe</option>${opt(L, w)}</select></label>`; }).join("")}</div>`;
}
document.addEventListener("change", e => { const h = e.target.dataset && e.target.dataset.look; if (!h || !X) return; const D = X.D, snap = JSON.stringify(D), v = e.target.value, a = {...(D.dorf.a || {})};
  if (h === "*") { if (!v) return; lookHaeuser().forEach(([id, , L]) => { if (v === "-") a[id] = ""; else if (L.some(z => z.id === v)) a[id] = v; }); document.dispatchEvent(new CustomEvent("dorf-umland", {detail: v === "-" ? -1 : lookNr(v)})); }
  else a[h] = v;
  D.dorf.a = a; X.save(null); X.offerUndo(h === "*" ? "Aussehen: ganzes Dorf" : `Aussehen: ${hname(h)}`, snap); zeigDorf(); });
function zeigWohin(key){
  const e = extraVon(key), D = X.D, obj = D.dorf[e.art];
  zeig(kopf(e.n, ARTN[e.art]) + `<div class="dxv sr-${e.selt}">${e.art === "s" ? schmuckBild(e) : hausBild("rathaus", e.id)}</div><p>An welches Gebäude? ${e.art === "s" ? "Jedes Gebäude hat Platz für ein Schmuckstück." : "Ein Skin passt an genau ein Gebäude."} ${rarChip(e.selt)}</p><div class="dxh">${haeuser().filter(([h]) => e.art === "s" || h !== "festung").map(([h, n]) => `<button type="button" class="${obj[h] === e.id ? "steht" : ""}" data-do="dxort" data-v="${key}:${h}">${n}${obj[h] && obj[h] !== e.id ? `<small>jetzt ${extraVon(e.art + ":" + obj[h]).n}</small>` : ""}</button>`).join("")}</div><div class="dlb">${ort(obj, e.id) ? `<button type="button" class="btn main" data-do="dxzeig" data-v="${key}">Im Dorf zeigen</button>` : ""}<button type="button" class="btn" data-do="dxort" data-v="${key}:">Einpacken</button><button type="button" class="btn" data-do="dxzur">Zurück</button></div>`, "dorf", "#7dffb0");
}
function klick(b, v){
  const D = X.D;
  if (b.dataset.do === "dxbew") sprich(v); else if (b.dataset.do === "dxwahl") zeigWohin(v); else if (b.dataset.do === "dxzur") zeigDorf(); else if (b.dataset.do === "dxzeig") { const [art, id] = v.split(":"); zu(); X.imDorf(art === "s" ? `[data-schm="${id}"]` : `.g3[data-id="${Object.keys(D.dorf.k).find(h => D.dorf.k[h] === id)}"]`); }
  else if (b.dataset.do === "dxort") { const [art, id, h] = v.split(":"), snap = JSON.stringify(D), o = D.dorf[art]; Object.keys(o).forEach(k => { if (o[k] === id) o[k] = ""; }); if (h) o[h] = id; X.save(null); X.offerUndo(h ? `${extraVon(art + ":" + id).n}: ${hname(h)}` : "Eingepackt", snap); zeigDorf(); }
  else if (b.dataset.do === "mondhol") holMond(v);
  else if (b.dataset.do === "scS" || b.dataset.do === "scK") { const m = v, alt = D.rb["S" + m] || {}, neu = {...Object.fromEntries(FRAGEN.map(([k]) => [k, $("#sc_" + k).value.trim()])), h: +(document.querySelector("input[name=sc_h]:checked") || {}).value || 0, s: +(document.querySelector("input[name=sc_s]:checked") || {}).value || 0};
    if (b.dataset.do === "scK") { kopiere(checkText(bilanz(m, X.state.extra, D, X.questsAm, LG().V), neu, D.ideen), "App-Chat"); return true; }
    const snap = JSON.stringify(D); D.rb["S" + m] = {...alt, ...neu, at: new Date().toISOString()}; zu(); X.save(null); X.offerUndo("System-Check gespeichert", snap); }
  else if (b.dataset.do === "idweg") { const snap = JSON.stringify(D); D.ideen = D.ideen.filter(i => i.id !== v); X.save(null); X.offerUndo("Idee gelöscht", snap); if ($("#dlg").classList.contains("on")) zeigCheck($("#scM") ? $("#scM").value : ""); }
  else if (b.dataset.do === "prneu") { const d = $("#prD").value, n = $("#prN").value.trim(); if (!/^20\d\d-\d\d-\d\d$/.test(d)) { $("#prD").focus(); return true; } D.termine.pruef.push({id: "p" + Date.now().toString(36), d, n}); X.save(null); zeigPruef(); }
  else if (b.dataset.do === "prweg") { const snap = JSON.stringify(D); D.termine.pruef = D.termine.pruef.filter(p => p.id !== v); X.save(null); X.offerUndo("Prüfung gelöscht", snap); zeigPruef(); }
  else return false; return true;
}
document.addEventListener("change", e => { const t = e.target.dataset && e.target.dataset.heim; if (!t || !X) return; X.D.dorf.w[t] = e.target.value; X.save("Umgezogen"); zeigDorf(); });

// v117, Punkt 2 der Liste (Ramsis 29.12.2026): Events ohne Zeitdruck. Statt „noch 2 Tage“ und „letzter Tag“ steht da, bis wann etwas läuft
export const bisText = bis => { const t = Math.round((Date.parse(bis) - Date.parse(X.today)) / 864e5); return "läuft bis " + (t <= 0 ? "heute Abend" : t === 1 ? "morgen Abend" : (t < 7 ? new Date(bis + "T12:00:00").toLocaleDateString("de-DE", {weekday: "long"}) + ", " : "") + deOf(bis).slice(0, 6)); };
// Teure Rechnungen nur einmal je Stand der Daten (state.extra ist nach jeder Änderung neu)
const EC = new WeakMap(); function einmal(k, f){ const e = X.state.extra; let m = EC.get(e); if (!m) EC.set(e, m = {}); return k in m ? m[k] : (m[k] = f()); }
// ---------- Belohnungen gutschreiben ----------
export function gib(l, I = X.D.inv){ // v114: I ist das Archiv des Vorjahres, wenn das Event vor dem Jahreswechsel zu Ende war (lohnZiel in app.js)
  const D = X.D, alt = I !== D.inv; if (l.essenz) X.addEssenz(l.essenz, I); if (l.seelen) I.seelen = (I.seelen || 0) + l.seelen;
  if (l.extra && !I.extras.includes(l.extra)) I.extras.push(l.extra); if (l.skin && !I.skins.includes(l.skin)) I.skins.push(l.skin);
  if (l.titel && !I.titles.includes(l.titel)) I.titles.push(l.titel);
  if (l.tier && !I.pets.includes(l.tier)) { I.pets.push(l.tier); if (alt) I.buys = [...(I.buys || []), {id: l.tier, d: X.today, p: 0, cur: "seelen"}]; else { D.buys.push({id: l.tier, d: X.today, p: 0, cur: "seelen"}); const t = tierVon(l.tier); if (t && !D.equip[t.kind]) D.equip[t.kind] = l.tier; } }
}
const tn = id => (tierVon(id) || {n: id}).n;

// ---------- Vorschau: jede Belohnung als kleines Bild, Antippen zeigt sie groß und bewegt (Wunsch Ramsis 26.12.2026) ----------
const lohnSelt = l => l.extra ? extraVon(l.extra).selt : l.tier ? tierSelt(tierVon(l.tier)) : l.skin ? SKINR[l.skin] || "" : l.box ? "rare" : "";
const dingBild = (n, g) => `<img src="img/dinge/${n}.webp?b=1" alt="" width="${g || 60}" height="${g || 60}">`;
const lohnBild = l => l.extra ? l.extra[0] === "s" ? dingBild(l.extra.slice(2)) : l.extra[0] === "b" ? portrait(BEWOHNER.find(b => "b:" + b.id === l.extra)) : hausBild("rathaus", l.extra.slice(2)) : l.tier ? (tierFertig(tierVon(l.tier)) ? tierBild(tierVon(l.tier), "s", 1) : "🐾") : l.box ? dingBild("kiste") : l.skin ? X.ding(l.skin) : l.seelen ? dingBild("seele") : l.titel && !l.essenz ? dingBild("krone") : dingBild("essenz");
export const lohnKnopf = (l, klasse = "") => `<button type="button" class="lk ${klasse}${lohnSelt(l) ? " sr-" + lohnSelt(l) : ""}" data-lohn="${X.esc(JSON.stringify(l))}" aria-label="${X.esc(lohnText(l, tn))} ansehen">${lohnBild(l)}</button>`;
const einzeln = l => [l.tier && {tier: l.tier}, l.skin && {skin: l.skin}, l.extra && {extra: l.extra}, l.box && {box: l.box}, l.titel && {titel: l.titel}, l.seelen && {seelen: l.seelen}, l.essenz && {essenz: l.essenz}].filter(Boolean);
export const lohnKnoepfe = l => einzeln(l).map(x => `<span class="lkz">${lohnKnopf(x)}<small>${X.esc(lohnText(x, tn))}</small></span>`).join("");
function buehneLohn(l){
  const funken = `<i class="lvs"></i>${Array.from({length: 10}, (_, i) => `<i class="lvf" style="left:${8 + i * 9}%;animation-delay:${(-i * .57).toFixed(2)}s"></i>`).join("")}`, E = l.extra && extraVon(l.extra), hat = l.tier ? X.D.inv.pets.includes(l.tier) : l.skin ? X.D.inv.skins.includes(l.skin) : l.extra ? hatExtra(X.D.inv, l.extra) : false;
  const [bild, art, text] = l.tier ? (t => [tierFertig(t) ? `<div class="lvt">${tierBild(t, "gross", 1)}</div>` : `<div class="lvg">🐾</div>`, t.kind === "mount" ? "Reittier" : "Begleiter", tierFertig(t) ? `${t.von ? `Nur hier: ${t.von}. ` : ""}Wächst mit deinen Taten in drei Stufen.` : "Wird gerade noch gezeichnet."])(tierVon(l.tier))
    : l.skin ? [`<div class="lvh">${heldSzene(X.ratZeit(), {...X.D.equip, zmount: "0", zpet: "0", [l.skin.split(":")[0].toLowerCase()]: l.skin})}</div>`, l.skin.split(":")[0], "So sieht es an dir aus, mit deiner jetzigen Rüstung."]
    : E && E.art === "s" ? [`<div class="lvd">${dingBild(E.id, 240)}</div>`, "Schmuck fürs Dorf", "Du stellst ihn an ein Gebäude deiner Wahl. Im Dorf leuchtet er."]
    : E && E.art === "k" ? [`<div class="lvk">${["rathaus", "bib", "halle"].map(h => `<span>${hausBild(h, E.id)}</span>`).join("")}</div>`, "Gebäude-Skin", "Färbt ein Gebäude deiner Wahl. Hier an Rathaus, Bibliothek und Trainingshalle."]
    : E ? (b => [`<div class="lvb">${portrait(b)}</div>`, b.r, `„${X.esc(satz(b.id))}“`])(BEWOHNER.find(b => b.id === E.id))
    : l.box ? [`<div class="lvd kipp">${dingBild("kiste", 240)}</div>`, "Lootbox", "Drei Karten, eine darfst du behalten. Volle Tage heben die Mindest-Seltenheit an."]
    : l.titel ? [`<div class="lvti"><small>Titel</small><b>${X.esc(l.titel)}</b></div>`, "Titel", "Steht unter deinem Namen, wenn du ihn trägst."]
    : l.seelen ? [`<div class="lvd">${dingBild("seele", 220)}</div>`, "Seelensteine", "Damit kaufst du Begleiter (6) und Reittiere (12)."] : [`<div class="lvd">${dingBild("essenz", 220)}</div>`, "Essenz", "Damit kaufst du Umhänge, Waffen, Auren und Deko."];
  return `<div class="lv sr-${lohnSelt(l) || "common"}"><div class="lvb0">${funken}${bild}</div><b class="lvn">${X.esc(lohnText(l, tn).replace(/^(Schmuck|Gebäude-Skin|Bewohner|Umhang|Waffe|Aura): /, ""))}</b><p>${lohnSelt(l) ? rarChip(lohnSelt(l)) + " " : ""}${art}${hat ? ", gehört dir schon" : ""}</p><p class="pnote">${text}</p></div>`;
}
function zeigLohn(l, n = 0){ const L = einzeln(l), k = Math.min(n, L.length - 1); if (!L.length) return; zeig(kopf("Vorschau", "") + buehneLohn(L[k]) + (L.length > 1 ? `<div class="lvw">${L.map((x, i) => `<button type="button" class="lk${i === k ? " jetzt" : ""}" data-lohn="${X.esc(JSON.stringify(l))}" data-n="${i}" aria-label="${X.esc(lohnText(x, tn))}">${lohnBild(x)}</button>`).join("")}</div>` : ""), "lohn", "#ffd98a"); }
document.addEventListener("click", e => { const b = e.target.closest("[data-lohn]"); if (!b || !X) return; e.preventDefault(); e.stopPropagation(); try { zeigLohn(JSON.parse(b.dataset.lohn), +b.dataset.n || 0); } catch (x) { console.warn(x); } }, true);

// ---------- Vollmond ----------
const mondNr = ev => Math.round((Date.parse(ev.voll) - Date.parse("2027-01-22")) / 864e5 / 29.53);
// v116 (Ramsis 29.12.2026): Verdientes verfällt nicht. Ein vergangener Vollmond bleibt, solange eine verdiente Stufe noch nicht abgeholt ist (vorher 7 Tage). Der laufende geht vor, danach kommt der älteste offene
const mondFertig = ev => MSTUFEN.every((m, i) => hatSt(ev, i + 1)) && hatSt(ev, "b");
const mondAlt = () => einmal("mAlt" + X.today, () => { const n = Math.ceil((Date.parse(X.today) - Date.parse(MOND0)) / 864e5 / 29.5) + 2; return n > 0 ? vollmonde(MOND0, n).filter(e => e.voll >= MOND0 && e.bis < X.today && !mondFertig(e) && offen(e)) : []; });
export const mondEvent = () => { const v = vollmonde(X.today, 3).filter(e => e.voll >= MOND0), a = v.find(e => e.von <= X.today && X.today <= e.bis) || mondAlt()[0]; return {jetzt: a || null, next: v.find(e => e.von > X.today) || null}; };
const stand = ev => einmal("m" + ev.key, () => mondlicht(ev, X.state.extra, X.questsAm)), hatSt = (ev, i) => !!X.D.evClaim[`mond:${ev.key}:${i}`];
const offen = ev => { const s = stand(ev); return MSTUFEN.some((m, i) => s.n >= m && !hatSt(ev, i + 1)) || s.tot && !hatSt(ev, "b"); };
// Vorschau der noch offenen Stufen: Schmuck und Bewohner werden der Reihe nach vergeben
function lohnListe(ev){ const D = X.D, inv = {...D.inv, extras: [...D.inv.extras], skins: [...D.inv.skins]}; return MSTUFEN.map((m, i) => { const c = D.evClaim[`mond:${ev.key}:${i + 1}`]; if (c) return c.l || {}; const l = mondLohn(i + 1, mondNr(ev), inv); if (l.extra) inv.extras.push(l.extra); if (l.skin) inv.skins.push(l.skin); return l; }); }
export function mondKarte(){
  const {jetzt: ev, next} = mondEvent(); if (!ev) return next ? `<button type="button" class="mvor" data-alltag="mond:"><i class="mm"></i><span><b>Nächster Vollmond: ${deOf(next.voll).slice(0, 6)}</b><small>Event vom ${deOf(next.von).slice(0, 6)} bis ${deOf(next.bis).slice(0, 6)}, 5 Stufen</small></span></button>` : "";
  const s = stand(ev), L = lohnListe(ev), rest = Math.round((Date.parse(ev.bis) - Date.parse(X.today)) / 864e5), vor = MSTUFEN.find(m => s.n < m), hol = offen(ev);
  return `<div class="mond"><i class="msterne"></i><div class="mk"><i class="mm gross"></i><div><h3>Vollmond über dem Dorf</h3><small>${rest < 0 ? "beendet" : bisText(ev.bis)} · Mondlicht <b>${s.n}</b>${vor ? `, noch ${vor - s.n} bis Stufe ${s.st + 1}` : ", alle Stufen geschafft"}</small></div></div>
    <div class="ml"><i class="mlb"><b style="width:${Math.min(100, s.n / MSTUFEN[4] * 100)}%"></b></i>${MSTUFEN.map((m, i) => { const c = hatSt(ev, i + 1), d = s.n >= m; return `<span class="${c ? "hat" : d ? "da" : ""}" title="${X.esc(lohnText(L[i], tn))}">${lohnKnopf(L[i])}<b>${c ? "✓" : m}</b></span>`; }).join("")}</div>
    <div class="mb2"><div class="mbf${s.tot ? " tot" : ""}"><img src="img/boss/stunde_k.webp?b=1" alt="" width="72" height="72" loading="lazy"></div><div><b>Mondschatten</b> <small>${s.tot ? "besiegt" : `${MBOSS - s.treffer} von ${MBOSS} Leben`}</small><div class="bar"><i style="width:${s.tot ? 0 : (MBOSS - s.treffer) / MBOSS * 100}%"></i></div><small>Seine Schwäche: ${s.S.ic} <b>${s.S.n}</b>, dein stillster Bereich der letzten 4 Wochen. Zählt: ${X.esc(s.S.how)}.</small></div></div>
    <p class="pnote">1 Mondlicht je Tagesquest, 2 je Training, 2 je Tat für ${s.S.n}.</p><div class="dlb">${hol ? `<button type="button" class="btn main" data-alltag="mond:hol">Belohnung abholen</button>` : ""}<button type="button" class="btn" data-alltag="mond:">Alle Stufen ansehen</button></div></div>`;
}
// Zeile im Fenster „Heute dran“, solange der Vollmond läuft oder etwas abzuholen ist
export function mondZeile(){ if (!X || !X.state.extra) return ""; const {jetzt: ev} = mondEvent(); if (!ev) return ""; const s = stand(ev), vor = MSTUFEN.find(m => s.n < m), rest = Math.round((Date.parse(ev.bis) - Date.parse(X.today)) / 864e5); if (rest < 0 && !offen(ev)) return ""; return `<button type="button" class="mvor" data-alltag="mond:"><i class="mm"></i><span><b>Vollmond${rest >= 0 ? ", " + bisText(ev.bis) : " vorbei"}</b><small>${offen(ev) ? "Eine Belohnung wartet auf dich" : vor ? `Mondlicht ${s.n}, noch ${vor - s.n} bis Stufe ${s.st + 1}` : "alle Stufen geschafft"}</small></span></button>`; }
function zeigMond(v){
  const {jetzt, next} = mondEvent(), ev = jetzt || next; if (!ev) return; if (v === "hol" && jetzt) { holMond(ev.key); return; }
  const L = lohnListe(ev), s = stand(ev);
  zeig(kopf("🌕 Vollmond", `${deOf(ev.von).slice(0, 6)} bis ${deOf(ev.bis).slice(0, 6)}`) + `<p>Drei Tage lang sammelst du Mondlicht mit echten Taten. Verpasst ist nichts: Der nächste Vollmond kommt in vier Wochen, und was du noch nicht hast, bleibt in der Reihe.</p><div class="mst">${L.map((l, i) => `<div class="${hatSt(ev, i + 1) ? "hat" : jetzt && s.n >= MSTUFEN[i] ? "da" : ""}">${lohnKnopf(l)}<div><small>Stufe ${i + 1}, ab ${MSTUFEN[i]} Mondlicht</small><b>${X.esc(lohnText(l, tn))}</b>${lohnSelt(l) ? rarChip(lohnSelt(l)) : ""}</div></div>`).join("")}<div class="${hatSt(ev, "b") ? "hat" : jetzt && s.tot ? "da" : ""}"><i><img src="img/boss/stunde_k.webp?b=1" alt="" width="60" height="60"></i><div><small>Mondschatten besiegt (${MBOSS} Taten im schwächsten Bereich)</small><b>1 Seelenstein, 50 Essenz</b></div></div></div>
    <h3>So sammelst du</h3><p>1 Mondlicht je erledigter Tagesquest. 2 je Training, höchstens zwei am Tag. 2 je Tat in dem Bereich, der zuletzt am wenigsten bekommen hat, höchstens drei am Tag. Sie treffen auch den Mondschatten.</p>${jetzt && offen(ev) ? `<div class="dlb"><button type="button" class="btn main" data-do="mondhol">Belohnung abholen</button></div>` : ""}`, "mond", "#cfd8ff");
}
function holMond(){
  const {jetzt: ev} = mondEvent(); if (!ev) return; const D = X.D, s = stand(ev), snap = JSON.stringify(D), T = [], I = X.lohnZiel(ev.bis); // ein Vollmond aus dem alten Jahr wandert nach dem Neustart ins Archiv
  const nimm = (i, l) => { D.evClaim[`mond:${ev.key}:${i}`] = {d: X.today, l, ...(l.box ? {box: l.box} : {})}; gib(l, I); T.push(lohnText(l, tn)); };
  MSTUFEN.forEach((m, i) => { if (s.n >= m && !hatSt(ev, i + 1)) nimm(i + 1, mondLohn(i + 1, mondNr(ev), I)); }); if (s.tot && !hatSt(ev, "b")) nimm("b", {seelen: 1, essenz: 50});
  if (!T.length) return; zu(); X.save(null); X.feiere([["Vollmond", T.join(", "), true]]); X.offerUndo("Belohnung abgeholt", snap);
}

// ---------- Große Events (Rechnung in saison.js) ----------
const saiHat = (ev, i) => X.D.evClaim[`${ev.key}:${i}`], saiSt = ev => einmal(ev.key, () => saisonStand(ev, X.state.extra, X.questsAm)), saiOffen = ev => { const s = saiSt(ev); return ev.ab.some((a, i) => s.n >= a && !saiHat(ev, i + 1)); };
// Läuft gerade, oder ist vorbei und es liegt noch etwas Verdientes bereit. v116 (Ramsis 29.12.2026): ohne Frist, vorher 14 Tage. Laufende Events stehen vorn
const saiFertig = ev => ev.ab.every((a, i) => saiHat(ev, i + 1));
export const saisonAlle = () => { const T = termine(X.today, X.D.termine).filter(e => e.von <= X.today); return [...T.filter(e => X.today <= e.bis), ...T.filter(e => X.today > e.bis && !saiFertig(e) && saiOffen(e))]; }, saisonJetzt = () => saisonAlle()[0] || null;
const saisonNext = () => termine(X.today, X.D.termine).find(e => e.von > X.today) || null, spanne = e => `${deOf(e.von).slice(0, 6)} bis ${deOf(e.bis).slice(0, 6)}`;
const saiTier = (ev, gross) => { const t = tierVon(ev.tier); return `<button type="button" class="saib${tierFertig(t) ? "" : " leer"}" data-lohn="${X.esc(JSON.stringify({tier: ev.tier}))}" aria-label="${X.esc(t.n)} ansehen">${tierFertig(t) ? tierBild(t, gross ? "i" : "s", 1) : ev.ic}</button>`; };
const kurz = s => s.replace(/(Schmuck|Gebäude-Skin|Bewohner|Umhang|Waffe|Aura): /g, "");
// Wie weit der Balken ist, wenn die Stufen gleich weit auseinander liegen
const saiPos = (ev, n) => { const A = ev.ab, i = A.filter(a => n >= a).length; if (i >= A.length) return 100; const u = i ? A[i - 1] : 0, f = (n - u) / (A[i] - u); return (i ? i - .5 + f : f * .5) / A.length * 100; }; // die Stufen stehen in der Mitte gleich breiter Spalten
export function saisonKarte(){
  const A = saisonAlle(), nx = saisonNext(), vor = nx ? `<button type="button" class="mvor sai" style="--rc:${nx.c}" data-alltag="sai:vor"><span class="saim">${nx.ic}</span><span><b>Nächstes großes Event: ${nx.n}</b><small>${spanne(nx)}, am Ende wartet: ${X.esc(tn(nx.tier))}</small></span></button>` : "", kommt = pruefungen().filter(p => p.d >= X.today);
  // v108: Die Prüfungstermine stehen immer oben bei den Events, auch wenn gerade ein anderes Event läuft (vorher nur ohne Termine und ohne laufendes Event)
  const frag = A.some(ev => ev.eigen) ? "" : `<button type="button" class="mvor sai prz" style="--rc:#8a6aff" data-alltag="pruef:"><span class="saim">📖</span><span><b>${kommt.length ? `Deine Prüfungen: ${kommt.map(p => deOf(p.d).slice(0, 6)).join(", ")}` : "Wann sind deine Prüfungen?"}</b><small>${kommt.length ? `Die nächste ist ${inTagen(kommt[0].d)}${kommt[0].n ? ": " + X.esc(kommt[0].n) : ""}. Antippen zum Ändern` : "Trag sie ein, dann startet die Prüfungsphase von selbst"}</small></span></button>`; if (!A.length) return frag + vor;
  return frag + A.map(ev => { const s = saiSt(ev), z = ev.ab.find(a => s.n < a), rest = Math.round((Date.parse(ev.bis) - Date.parse(X.today)) / 864e5), t = tierVon(ev.tier); return `<div class="saik" style="--rc:${ev.c}"><div class="saio">${saiTier(ev, true)}<div><small>Großes Event · ${rest < 0 ? "beendet" : bisText(ev.bis)}</small><h3>${ev.n}</h3><p>${ev.text}</p></div></div>
    <div class="sail" style="--n:${ev.ab.length}"><i><b style="width:${saiPos(ev, s.n)}%"></b></i>${ev.ab.map((a, i) => { const c = saiHat(ev, i + 1), l = c ? c.l : saisonLohn(ev, i + 1, X.D.inv); return `<span class="${c ? "hat" : s.n >= a ? "da" : ""}"><i class="lz">${lohnKnopf(l)}</i><b>${c ? "✓" : a}</b><small>${X.esc(kurz(lohnText(l, tn)))}</small></span>`; }).join("")}</div>
    <p class="saiz"><b>${s.n} Punkte</b>${z ? `, noch ${z - s.n} bis zur nächsten Stufe` : ", alles geschafft"}. Je Tag und Zeile zählt es einmal:</p><ul>${ev.je.map(([n, , w], i) => `<li>${n}${w ? `, ${w} Punkte` : ""} <small>${s.Z[i]} ${s.Z[i] === 1 ? "Tag" : "Tage"}</small></li>`).join("")}</ul>
    ${ev.eigen ? pruefListe(ev) : ""}${saiOffen(ev) || ev.eigen ? `<div class="dlb">${saiOffen(ev) ? `<button type="button" class="btn main" data-alltag="sai:hol">Belohnung abholen</button>` : ""}${ev.eigen ? `<button type="button" class="btn" data-alltag="pruef:">Termine ändern</button>` : ""}</div>` : ""}</div>`; }).join("");
}
export function saisonZeile(){ if (!X || !X.state.extra) return ""; const A = saisonAlle(), ev = A.find(saiOffen) || A[0]; if (!ev) return ""; const s = saiSt(ev), z = ev.ab.find(a => s.n < a), h = X.state.extra.log.filter(r => r.d === X.today), q = X.questsAm(X.today), off = ev.je.filter(([, f]) => !f(h, q)).map(([n]) => n); return `<button type="button" class="mvor sai" style="--rc:${ev.c}" data-alltag="sai:${saiOffen(ev) ? "hol" : "vor"}"><span class="saim">${ev.ic}</span><span><b>${ev.n}: ${s.n} Punkte</b><small>${saiOffen(ev) ? "Eine Belohnung wartet auf dich" : X.today > ev.bis ? "beendet" : off.length ? `Heute möglich: ${off.join(", ")}` : z ? `Für heute alles geholt, noch ${z - s.n} bis zur nächsten Stufe` : "alle Stufen geschafft"}</small></span></button>`; }
// Prüfungstermine stehen nur in den eigenen Daten, nie im Code
const inTagen = d => { const n = Math.round((Date.parse(d) - Date.parse(X.today)) / 864e5); return n < 0 ? "vorbei" : n === 0 ? "heute" : n === 1 ? "morgen" : `in ${n} Tagen`; };
const pruefungen = () => [...X.D.termine.pruef].sort((a, b) => a.d < b.d ? -1 : 1);
const pruefListe = ev => `<div class="prl">${pruefungen().filter(p => p.d >= ev.von && p.d <= ev.bis).map(p => `<span class="${p.d < X.today ? "vorbei" : ""}"><b>${deOf(p.d).slice(0, 6)}</b> ${X.esc(p.n || "Prüfung")} <small>${inTagen(p.d)}</small></span>`).join("")}</div>`;
function zeigPruef(){
  const L = pruefungen(), P = termine(X.today, X.D.termine).filter(e => e.eigen && e.bis >= X.today);
  zeig(kopf("📖 Prüfungen", "deine Termine") + `<p class="pnote">Nur du siehst sie. Daraus wird die Prüfungsphase: bewusst leicht, mit dem Schattenwolf am Ende.</p>
    ${L.length ? `<div class="prt">${L.map(p => `<div><b>${deOf(p.d)}</b><span>${X.esc(p.n || "Prüfung")}</span><small>${inTagen(p.d)}</small><button type="button" class="x" data-do="prweg" data-v="${p.id}" aria-label="Prüfung am ${deOf(p.d)} löschen">✕</button></div>`).join("")}</div>` : ""}
    <div class="prf"><label>Datum<input class="in" type="date" id="prD"></label><label>Fach (freiwillig)<input class="in" id="prN" maxlength="40" autocomplete="off"></label><button type="button" class="btn main" data-do="prneu">Hinzufügen</button></div>
    <label class="prv">Lernphase beginnt am <input class="in" type="date" id="prAb" value="${X.D.termine.ab || ""}"> <small>am besten der Tag nach deiner letzten Vorlesung. Leer heißt: 14 Tage vor der ersten Prüfung.</small></label>
    ${P.map(e => `<p class="prp">Event: <b>${spanne(e)}</b>, Stufen bei ${e.ab.join(", ")} Punkten</p>`).join("")}`, "pruef", "#a58aff");
}
document.addEventListener("change", e => { if (e.target.id !== "prAb" || !X) return; X.D.termine.ab = e.target.value; X.save(null); zeigPruef(); });
function holSaison(v){
  const A = saisonAlle().filter(saiOffen); if (v !== "hol" || !A.length) { zeigSaison(); return; } zu();
  buchen(A.flatMap(ev => { const s = saiSt(ev); return ev.ab.map((a, i) => [a, i + 1]).filter(([a, i]) => s.n >= a && !saiHat(ev, i)).map(([, i]) => [`${ev.key}:${i}`, inv => saisonLohn(ev, i, inv), ev.bis]); }), A[0].n);
}
function zeigSaison(){
  const A = termine(X.today, X.D.termine).filter(e => e.bis >= X.today && e.von < addDays(X.today, 372)), L = A.filter((e, i) => A.findIndex(x => x.id === e.id) === i), wann = e => A.filter(x => x.id === e.id).map(spanne).join(" und ");
  zeig(kopf("🗓️ Große Events", X.today.slice(0, 4) < "2027" ? "2027" : "") + `<p class="pnote">Je Event ein Tier, das es nur dort gibt, davor Kleidung, Bewohner oder ein Gebäude-Skin. Je Tag und Zeile gibt es einen Punkt. Unter jedem Bild steht, ab wie vielen Punkten du es bekommst. Verpasst ist nicht verloren: Jedes Event kommt im nächsten Jahr wieder.</p><button type="button" class="mvor sai" style="--rc:#8a6aff" data-alltag="pruef:"><span class="saim">📖</span><span><b>${X.D.termine.pruef.length ? "Prüfungstermine ändern" : "Wann sind deine Prüfungen?"}</b><small>${X.D.termine.pruef.length ? pruefungen().filter(p => p.d >= X.today).map(p => deOf(p.d).slice(0, 6)).join(", ") || "alle vorbei" : "Trag sie ein, dann startet die Prüfungsphase von selbst"}</small></span></button><div class="sail2">${L.map(e => `<div style="--rc:${e.c}">${saiTier(e)}<div><b>${e.ic} ${e.n}</b><small>${wann(e)}${e.von <= X.today ? ", läuft gerade" : ""}</small><p>${X.esc(tn(e.tier))} ab ${e.ab[e.ab.length - 1]} Punkten</p><ul>${e.je.map(([n]) => `<li>${n}</li>`).join("")}</ul><div class="sair">${e.ab.map((a, i) => `<span>${lohnKnopf(saiHat(e, i + 1) ? saiHat(e, i + 1).l : saisonLohn(e, i + 1, X.D.inv))}<small>${a}</small></span>`).join("")}</div>${rarChip(tierSelt(tierVon(e.tier)))}</div></div>`).join("")}</div>`, "sai", "#ffb86a");
}

// ---------- Monatsboss: Vorboten und Belohnung ----------
const ibKey = (b, k) => `ib:${b.month}:${k}`, ibHat = (b, k) => !!X.D.evClaim[ibKey(b, k)];
// Aktueller Abschnitt des Kampfes: {i, name, hp, dmg, P}
export function bossAbschnitt(b, dmg){ const P = phasen(b); if (!P) return null; let r = dmg, i = 0; while (i < 2 && r >= P[i][1]) r -= P[i++][1]; return {i, name: P[i][0] ? `Der ${P[i][0]}`.replace("Der Leib", "Die Leib") : b.name, hp: P[i][1], dmg: Math.min(P[i][1], r), P}; }
const ibOffen = (b, dmg) => { const a = bossAbschnitt(b, dmg), L = []; if (a) [1, 2].forEach(k => { if ((a.i >= k) && !ibHat(b, k)) L.push(k); }); if (b.month >= "2027-01" && dmg >= b.hp && !ibHat(b, "b")) L.push("b"); return L; };
export function bossLeiste(b, dmg, fig){
  const a = bossAbschnitt(b, dmg), offen = ibOffen(b, dmg), l = b.month >= "2027-01" ? (X.D.evClaim[ibKey(b, "b")] || {}).l || bossLohn(X.D.inv) : null, teil = (n, k, t, da) => `<span class="${ibHat(b, k) ? "hat" : da ? "da" : ""}">${fig ? `<img class="ibsb" src="img/boss/${fig}_${k === "b" ? "k" : "vk"}.webp?b=1" alt="" width="40" height="40" loading="lazy">` : ""}<b>${n}</b><small>${X.esc(t)}${ibHat(b, k) ? " ✓" : ""}</small></span>`;
  return (a ? `<div class="ibst${fig ? " ibsf" : ""}">${teil("Kundschafter", 1, lohnText(VORBOTE), a.i >= 1) + teil("Leibwache", 2, lohnText(VORBOTE), a.i >= 2) + teil("Boss", "b", "die ganze Beute", dmg >= b.hp)}</div>` : "") + `<h3 class="ibh">Das bekommst du</h3><div class="ibbeute">${lohnKnoepfe({box: 1, titel: "Bezwinger: " + b.name, ...(l || {})})}</div><small class="dimm">Antippen zeigt die Beute groß.</small>` + (offen.length ? ` <button class="btn main" type="button" data-ibhol="1">Belohnung abholen</button>` : "");
}
// v116: Beute aus früheren Monaten bleibt abholbar. bosse = D.ibosses, dmgF = Schaden je Boss (app.js)
export const bossAlt = (bosse, dmgF) => einmal("ibAlt" + X.today, () => bosse.filter(b => b.month < X.today.slice(0, 7) && !["b", 1, 2].every(k => ibHat(b, k)) && ibOffen(b, dmgF(b)).length));
export function bossHolen(b, dmg){
  const L = ibOffen(b, dmg); if (!L.length) return; const D = X.D, snap = JSON.stringify(D), T = [], I = X.lohnZiel(b.month + "-28"); // Beute aus dem alten Jahr wandert nach dem Neustart ins Archiv
  L.forEach(k => { const l = k === "b" ? bossLohn(I) : VORBOTE; D.evClaim[ibKey(b, k)] = {d: X.today, l}; gib(l, I); T.push(lohnText(l, tn)); }); X.save(null); X.feiere([[L.includes("b") ? "Beute" : "Vorbote besiegt", T.join(", "), true]]); X.offerUndo("Belohnung abgeholt", snap);
}

// ---------- Fleißpfad und Liga (Rechnung in fleiss.js) ----------
const neuLay = () => document.documentElement.classList.contains("neu"); // v132: neues Layout (raum.js)
const pfadKey = i => `pfad:${X.today.slice(0, 4)}:${i + 1}`, pfadHat = i => !!X.D.evClaim[pfadKey(i)], jahrDa = () => X.today >= "2027-01-01";
const pfadOffen = f => jahrDa() ? Array.from({length: f.i}, (_, i) => i).filter(i => !pfadHat(i)) : [];
const FL = () => einmal("fl", () => fleiss(X.state.extra, X.questsAm)), LG = () => einmal("lg", () => liga(X.state.extra, new Date().getHours() + new Date().getMinutes() / 60)), ligaKey = w => `liga:${w.mo}`;
// Offene Belohnungen der Liga (v108): Essenz für Platz 1 bis 3 je Spieltag (Schlüssel liga:Montag, wie bisher), dazu am Ende der Saison einmalig je neu erreichter Liga (Schlüssel liga:s:Monat)
const ligaOffen = l => [...l.V.filter(w => w.p <= 3 && w.xp > 0).map(w => [ligaKey(w), inv => ligaLohn(w, inv)]), ...l.S.filter(s => s.erst).map(s => [`liga:s:${s.key}`, inv => ligaLohn({p: 9, xp: 0, erst: true, neu: s.neu}, inv)])].filter(([k]) => !X.D.evClaim[k]);
// Der Pfad als Landkarte: 100 breit, je Stufe 118 hoch, Kurven zwischen den Stufen. Die Figur steht genau dort, wo die Punkte stehen
const PH = 118, PX = i => i < 0 ? 50 : [27, 73][i % 2], PY = i => i < 0 ? 44 : 128 + i * PH, misch = (a, b, t) => a + (b - a) * t;
const kurve = i => [[PX(i - 1), PY(i - 1)], [PX(i - 1), misch(PY(i - 1), PY(i), .55)], [PX(i), misch(PY(i - 1), PY(i), .45)], [PX(i), PY(i)]];
function teile(K, t){ const m = (a, b) => [misch(a[0], b[0], t), misch(a[1], b[1], t)], [a, b, c, d] = K, e = m(a, b), f = m(b, c), g = m(c, d), h = m(e, f), k = m(f, g); return [a, e, h, m(h, k)]; }
const svgK = K => `M${K[0].map(v => v.toFixed(2)).join(" ")}C${K.slice(1).map(q => q.map(v => v.toFixed(2)).join(" ")).join(",")}`;
export function pfadHtml(){
  const f = FL(), da = jahrDa(), inv = {...X.D.inv, extras: [...X.D.inv.extras], skins: [...X.D.inv.skins]}, off = pfadOffen(f), frei = off.filter(i => !stufe(i).w), n = Math.min(f.i, PFAD.length), p = da ? f.p : 0, H = PY(PFAD.length - 1) + 92;
  const hoch = neuLay(), Y = y => hoch ? H - y : y, sp = K => K.map(q => [q[0], Y(q[1])]); // v132: Im neuen Layout beginnt der Pfad unten, das Ziel liegt oben
  const a = n < PFAD.length ? kurve(n) : null, u = n ? PFAD[n - 1].ab : 0, t = a ? Math.max(0, Math.min(1, (p - u) / (PFAD[n].ab - u))) : 1, T = a ? teile(a, t) : null, ich = a ? T[3] : [PX(PFAD.length - 1), PY(PFAD.length - 1) + 40];
  const knoten = PFAD.map((x, i) => {
    const c = X.D.evClaim[pfadKey(i)], W = !c && wahl(x, inv), l = c ? c.l || {} : W ? W[0] : x.l(inv), da_ = i < f.i && da && !c, li = PX(i) < 50; if (!c && !W) { if (l.extra) inv.extras.push(l.extra); if (l.skin) inv.skins.push(l.skin); }
    const innen = `<i>${W ? "🎁" : lohnBild(l)}</i>${c ? `<u>✓</u>` : ""}`, text = `<b>${W ? "Du wählst: 1 aus " + W.length : X.esc(lohnText(l, tn))}</b><small>${x.ab} Punkte${c ? "" : ", " + RAR[x.r]}</small>`;
    return `<div class="pk sr-${x.r}${c ? " hat" : da_ ? " da" : ""}${li ? "" : " re"}" style="left:${PX(i)}%;top:${Y(PY(i))}px">${da_ ? `<button type="button" data-alltag="pfad:${W ? "w" + i : "hol"}" aria-label="Belohnung abholen">${innen}</button>` : W ? `<button type="button" class="ruhig" data-alltag="pfad:v${i}" aria-label="Auswahl ansehen">${innen}</button>` : `<button type="button" class="ruhig" data-lohn="${X.esc(JSON.stringify(l))}" aria-label="${X.esc(lohnText(l, tn))} ansehen">${innen}</button>`}<div>${text}</div></div>`;
  }).join("");
  const tage = Array.from({length: WOCHE.tage}, (_, i) => `<i class="${i < f.wo ? "da" : ""}"></i>`).join("");
  return `<div class="lgk sr-${f.next.r}"><span class="lgw">${p}</span><div><h3>Fleißpfad ${da ? X.today.slice(0, 4) : 2027}</h3><p>${da ? `Noch ${f.next.ab - f.p} bis zur nächsten Stufe` : "Beginnt am 1. Januar"}</p></div></div>
    <div class="pfw"><span>Diese Woche</span><span class="pft" role="img" aria-label="${Math.min(f.wo, WOCHE.tage)} von ${WOCHE.tage} aktiven Tagen">${tage}</span><b>${f.wo >= WOCHE.tage ? `+${WOCHE.p} geschafft` : `noch ${WOCHE.tage - f.wo} für +${WOCHE.p}`}</b></div>${f.pause >= RUECK.pause && f.aktiv ? `<p class="pfr">Willkommen zurück. Dein nächster aktiver Tag bringt ${RUECK.p} Punkt extra.</p>` : ""}
    ${etpHtml()}
    ${frei.length || off.length ? `<div class="dlb"><button type="button" class="btn main" data-alltag="pfad:${frei.length ? "hol" : "w" + off[0]}">${frei.length ? "Belohnung abholen" : "Belohnung aussuchen"}</button></div>` : ""}
    ${hoch ? `<div class="pfroll">` : ""}<div class="pfk${hoch ? " hoch" : ""}" style="height:${H}px"><svg viewBox="0 0 100 ${H}" preserveAspectRatio="none" aria-hidden="true">${PFAD.map((_, i) => `<path class="w0" d="${svgK(sp(kurve(i)))}"/>`).join("")}${PFAD.map((_, i) => `<path class="w1" d="${svgK(sp(kurve(i)))}"/>`).join("")}${PFAD.slice(0, n).map((_, i) => `<path class="w2" d="${svgK(sp(kurve(i)))}"/>`).join("")}${T && t > 0 ? `<path class="w2" d="${svgK(sp(T))}"/>` : ""}</svg><b class="pfs"${hoch ? ` style="top:${H - 52}px"` : ""}>Start</b>${hoch ? `<b class="pfs pfz">Ziel</b>` : ""}${knoten}<div class="pfi" style="left:${ich[0]}%;top:${Y(ich[1])}px"><img src="img/held/${X.ruestK()}_t.webp?b=8" alt="Du stehst hier" width="96" height="120"></div></div>${hoch ? "</div>" : ""}
    <p class="pnote">${da ? `${f.aktiv} aktive Tage, davon ${f.voll} volle, ${f.wochen}-mal der Wochenbonus${f.rueck ? `, ${f.rueck}-mal zurückgekommen` : ""}. ` : ""}1 Punkt für einen Tag mit mindestens 3 Tagesquests, 2 Punkte, wenn du alle 5 schaffst. ${WOCHE.tage} aktive Tage in einer Woche bringen ${WOCHE.p} extra, der erste aktive Tag nach ${RUECK.pause} oder mehr Tagen Pause ${RUECK.p} extra. Kein Glück, kein Kauf. Nach der letzten Stufe geht es alle 50 Punkte mit 3 Seelensteinen weiter.</p>`;
}
// ---------- Etappen: 4 kurze Level, dann ein Boss-Level (Rechnung in etappe.js) ----------
let etTausch = {};
const ET = () => etappe(X.D.evClaim, X.today, X.questsAm, etTausch[X.today.slice(0, 4) + ":" + Object.keys(X.D.evClaim).filter(k => k.startsWith("lv:" + X.today.slice(0, 4))).length] || 0);
const tagName = (d, i) => ["heute", "gestern", "vorgestern"][i];
function etpHtml(){
  const e = ET(), L = e.L, hat = n => !!X.D.evClaim[`lv:${e.jahr}:${n}`];
  const kette = e.kette.map((n, p) => { const b = p === 4, da = hat(n), jetzt = n === e.n; return `<span class="${da ? "hat" : jetzt ? "jetzt" : ""}${b ? " boss" : ""}">${b ? `<img src="img/boss/${level(e.jahr, n).bild}_k.webp?b=1" alt="" width="60" height="60">` : da ? "✓" : n}</span>`; }).join(`<i></i>`);
  const karte = L.boss ? `<div class="etb"><img src="img/boss/${L.bild}_k.webp?b=1" alt="" width="110" height="110"><div><small>Boss-Level ${L.n}</small><b>${L.name}</b><div class="hpb klein" role="img" aria-label="${L.hp} Leben"><i style="width:100%"></i><b>${L.hp} Leben</b></div><p>Deine Stärke: <b class="${e.kann ? "gut" : ""}">${e.S.n}</b> <small>${e.S.T.map((x, i) => `${tagName(x.d, i)} ${x.q}`).join(", ")}</small></p></div></div><p class="pnote">Jede erledigte Tagesquest der letzten 3 Tage ist ein Treffer. Tippen allein reicht nicht.</p>${e.kann ? `<div class="dlb"><button type="button" class="btn main" data-alltag="etp:kampf">Kämpfen</button></div>` : `<p class="etf">Dir fehlen noch <b>${L.hp - e.S.n}</b> Treffer. Jede Tagesquest von heute zählt sofort.</p>`}<div class="etlohn">${lohnKnoepfe(L.l)}</div>`
    : e.voll ? `<p class="etf">Für heute reicht es: ${AM_TAG} Level am Tag. Morgen wartet Level ${L.n}.</p>`
    : `<div class="etc"><small>Level ${L.n} · ${L.bereich[2]} ${L.bereich[1]} · etwa ${L.min} Min</small><b>${X.esc(L.t)}</b><div class="dlb"><button type="button" class="btn main" data-alltag="etp:ok">Geschafft</button><button type="button" class="btn" data-alltag="etp:neu">Andere Aufgabe</button></div></div>`;
  return `<div class="etp"><div class="etk"><b>Etappe ${L.e + 1}</b><small>4 kurze Aufgaben aus dem echten Leben, dann ein Boss${X.today < "2027-01-01" ? ". Probe: Am 1. Januar beginnt Etappe 1 neu" : ""}</small></div><div class="etl">${kette}</div>${karte}</div>`;
}
// Eine Zeile unter Events, damit das nächste Level nicht in der Ruhmeshalle versteckt bleibt
function etpZeile(){ const e = ET(), L = e.L; return `<button type="button" class="etz${e.kann ? " kann" : ""}" data-ruhm="pfad"><span>${L.boss ? "⚔️" : L.bereich[2]}</span><span><b>${L.boss ? `Boss-Level ${L.n}: ${L.name}` : `Etappe ${L.e + 1}, Level ${L.n}`}</b><small>${L.boss ? (e.kann ? "Deine Stärke reicht. Jetzt kämpfen" : `Dir fehlen noch ${L.hp - e.S.n} Treffer, jede Tagesquest zählt`) : e.voll ? "Für heute geschafft, morgen geht es weiter" : `${X.esc(L.t)} · etwa ${L.min} Min`}</small></span></button>`; }
function etpKlick(v){
  const e = ET(), L = e.L, D = X.D, tk = e.jahr + ":" + (e.n - 1);
  if (v === "neu") { etTausch[tk] = (etTausch[tk] || 0) + 1; X.ruhmNeu(); return; }
  if (v === "ok" && !L.boss && e.kann) { const snap = JSON.stringify(D); D.evClaim[e.key] = {d: X.today, t: L.t}; D.log.push({id: X.uid(), d: X.today, a: "Mini-Challenge", n: 1, note: L.t}); X.save(null, 5); X.ruhmNeu(); X.offerUndo(`Level ${L.n} geschafft`, snap); return; }
  if (v === "kampf" && L.boss && e.kann) {
    const snap = JSON.stringify(D), n = Math.min(L.hp, 8); D.evClaim[e.key] = {d: X.today, l: L.l, ...(L.l.box ? {box: L.l.box} : {})}; gib(L.l); X.save(null); X.ruhmNeu();
    zeig(kopf("⚔️ Boss-Level", `Etappe ${L.e + 1}`) + `<div class="etkampf" style="--n:${n};--t:${(n * .32).toFixed(2)}s"><div class="etarena"><img src="img/boss/${L.bild}.webp?b=1" alt="${L.name}" width="720" height="720">${Array.from({length: n}, (_, i) => `<b class="ethit" style="left:${18 + (i * 37) % 64}%;top:${22 + (i * 23) % 46}%;animation-delay:${(i * .32).toFixed(2)}s">−${i === n - 1 ? L.hp - Math.floor(L.hp / n) * (n - 1) : Math.floor(L.hp / n)}</b>`).join("")}<b class="etsieg">Besiegt</b></div><div class="hpb"><i></i><b>${L.name}</b></div><div class="etbeute"><p>Deine Taten der letzten 3 Tage haben gereicht. Das gehört dir:</p><div class="ibbeute">${lohnKnoepfe(L.l)}</div></div></div>`, "etp", "#ff8aa0");
    X.offerUndo("Boss-Level geschafft", snap);
  }
}
function zeigWahl(i, nurSchau){
  const x = stufe(i), W = wahl(x, X.D.inv); if (!W || !nurSchau && (pfadHat(i) || !pfadOffen(FL()).includes(i))) return;
  zeig(kopf("🎁 Du wählst", `Fleißpfad, ${x.ab} Punkte`) + `<p>${nurSchau ? `Ab ${x.ab} Punkten suchst du dir eine davon aus. Antippen zeigt sie groß.` : "Such dir eine Belohnung aus. Die anderen kommen auf anderen Wegen wieder."}</p><div class="pfwahl sr-${x.r}">${W.map((l, k) => `<button type="button" ${nurSchau ? `data-lohn="${X.esc(JSON.stringify(l))}"` : `data-alltag="pfad:n${i}.${k}"`} class="sr-${lohnSelt(l) || x.r}"><i>${lohnBild(l)}</i><b>${X.esc(lohnText(l, tn))}</b>${lohnSelt(l) ? rarChip(lohnSelt(l)) : ""}</button>`).join("")}</div>`, "pfad", "#7dffb0");
}
// Liga-Leiter: alle sechs Ligen von oben nach unten, mit Stärke der Gegner und der einmaligen Belohnung (Frage Ramsis 26.12.2026: „Was bringt mir das?“)
export function ligaLeiter(l){
  const zeile = (x, i) => { const L = i ? einzeln(ligaLohn({p: 9, xp: 0, erst: true, neu: i}, X.D.inv)) : [], hier = i === l.liga, war = i <= l.hoch;
    return `<li class="sr-${x.r}${hier ? " hier" : war ? " war" : ""}"><span class="lgn"><b>${x.n}</b><small>Gegner bei ${Math.round(x.m * 100)} % deines Schnitts</small></span><span class="lgb">${hier ? `<em>Du bist hier</em>` : ""}${!i ? (hier ? "" : `<small>Start</small>`) : war ? (hier ? "" : `<small>✓ erreicht</small>`) : `${L.map(y => lohnKnopf(y, "kl")).join("")}<small>${X.esc(L.map(y => lohnText(y, tn)).join(" und "))}</small>`}</span></li>`; };
  return `<h3 class="lglh">Die sechs Ligen</h3><p class="pnote lglp">Aufstieg bringt einmalig die Belohnung rechts und stärkere Gegner. Platz 1 bis 3 bringen an jedem Spieltag ${LIGAESSENZ.join(", ").replace(/, (\d+)$/, " und $1")} Essenz.</p><ol class="lgl">${LIGEN.map((x, i) => [x, i]).reverse().map(([x, i]) => zeile(x, i)).join("")}</ol>`;
}
export function ligaHtml(){
  const l = LG(), L = LIGEN[l.liga], du = l.L.find(x => x.du), duW = l.W.find(x => x.du), off = ligaOffen(l), vor = du.p > 1 ? l.L[du.p - 2] : null, zp = X.zahl, letzte = l.V.slice(-5).reverse(), mon = monatName(l.key).split(" ")[0], oben = l.liga < LIGEN.length - 1, leer = !l.probe && l.st >= 0 && !l.tage.some((a, i) => i <= l.st && !l.A[i]); // leer = bisher ist jeder Spieltag der Saison ausgesetzt
  const bild = x => x.riv ? `<img src="img/held/${x.bild}_t.webp?b=8" alt="">` : `<img src="img/held/${X.ruestK()}_t.webp?b=8" alt="">`;
  const tab = (T, saison) => `<ol class="lgtab sr-${L.r}">${T.map(x => `<li class="${x.du ? "du" : x.geist ? "geist" : ""}${saison && !leer && x.p <= AUF && oben ? " hoch" : saison && !leer && x.p === T.length && l.liga ? " runter" : ""}"><b>${x.p}</b><span class="p">${bild(x)}</span><span><b>${x.n}</b>${x.t ? `<small>${x.t}</small>` : ""}</span><span class="x">${zp(x.xp)}<small>XP</small></span></li>`).join("")}</ol>`;
  // Spieltage der Saison: fertige mit deinem Platz, der laufende hervorgehoben
  const tage = `<div class="lgs sr-${L.r}" role="list" aria-label="Spieltage der Saison">${l.tage.map((a, i) => { const p = l.P[i]; if (l.A[i]) return `<span role="listitem" class="paus${i === l.st ? " hier" : ""}" aria-label="Spieltag ${i + 1}: ausgesetzt"><small>Spieltag ${i + 1}</small><b>⏸</b><i>setzt aus</i></span>`; return `<span role="listitem" class="${i === l.st ? "hier" : p ? "war" : ""}" aria-label="Spieltag ${i + 1}: ${p ? "Platz " + p : i === l.st ? "läuft, gerade Platz " + duW.p : "ab " + deOf(a).slice(0, 6)}"><small>Spieltag ${i + 1}</small><b>${p ? (p <= 3 ? ["🥇", "🥈", "🥉"][p - 1] : "") + ` ${p}.` : i === l.st ? `${duW.p}.` : deOf(a).slice(0, 6)}</b><i>${p ? "Platz" : i === l.st ? "läuft" : "kommt"}</i></span>`; }).join("")}</div>`;
  const figur = x => `<img src="img/held/${x.riv ? x.bild : X.ruestK()}.webp?b=7" alt="" loading="lazy"${x.geist ? ' class="geist"' : ""}>`, P3 = [l.L[1], l.L[0], l.L[2]].filter(Boolean);
  const podest = neuLay() && l.L.length >= 3 ? `<div class="rmpod sr-${L.r}" role="img" aria-label="Die ersten drei: ${l.L.slice(0, 3).map(x => `Platz ${x.p} ${x.n}`).join(", ")}">${P3.map(x => `<div class="rmpp p${x.p}${x.du ? " du" : ""}"><span class="rmpf">${figur(x)}</span><span class="rmps"><b>${x.p}</b><em>${x.n}</em><small>${zp(x.xp)} XP</small></span></div>`).join("")}</div><p class="rmpn">${leer ? "Bisher ist jeder Spieltag ausgesetzt." : vor ? `Noch <b>${zp(vor.xp - du.xp + 1)} XP</b> bis ${vor.n} auf Platz ${vor.p}.` : "Du führst die Tabelle an."}</p>` : "";
  return `<div class="lgk sr-${L.r}"><span class="lgw">${leer ? "⏸" : du.p}</span><div><h3>${L.n}</h3><p>${l.probe ? `Probe-Saison ${mon}. Die erste Wertung beginnt am Montag, ${deOf(LSTART).slice(0, 6)}` : `Saison ${mon}, Spieltag ${l.st + 1} von ${l.tage.length}. Noch ${l.rest} ${l.rest === 1 ? "Tag" : "Tage"}. ${leer ? "Bisher ist jeder Spieltag ausgesetzt" : vor ? `${zp(vor.xp - du.xp + 1)} XP bis Platz ${du.p - 1}` : "Du führst"}`}</p></div></div>
    ${off.length ? `<div class="dlb"><button type="button" class="btn main" data-alltag="liga:hol">Belohnung abholen</button></div>` : ""}
    ${podest}${tage}
    ${l.probe || l.st < 0 ? "" : `<div class="lgaus${l.pause ? " lgaus-an" : ""}"><span>${l.pause ? "Du setzt diese Woche aus. Der Spieltag fällt aus: kein Platz, keine Essenz, keine Punkte für die Arena, und für Auf- und Abstieg zählt die Woche nicht." : "Passt es diese Woche nicht? Dann fällt der Spieltag aus, ohne Folgen."}</span><button type="button" class="btn sm" data-alltag="liga:${l.pause ? "an" : "aus"}">${l.pause ? "Doch mitspielen" : "Diese Woche aussetzen"}</button></div>`}
    ${oben && l.hoch <= l.liga ? `<div class="lgauf sr-${LIGEN[l.liga + 1].r}"><span>Beim ersten Aufstieg in die <b>${LIGEN[l.liga + 1].n}</b></span>${lohnKnoepfe(ligaLohn({p: 9, xp: 0, erst: true, neu: l.liga + 1}, X.D.inv))}</div>` : ""}
    <h3 class="lgsh">Tabelle der Saison <small>alle XP im ${mon}</small></h3>${tab(l.L, true)}
    <p class="pnote">Eine Saison dauert einen Monat, jede Woche ist ein Spieltag. ${oben ? "Die ersten zwei steigen am Monatsende auf" : "Du bist in der höchsten Liga"}${l.liga ? ", der letzte Platz steigt ab" : ""}. Die Geister sind deine echten früheren Monate zum gleichen Zeitpunkt. Kael, Nyra, Torvin und Mirell sind erfunden und richten sich nach deinem Schnitt der vier Wochen vor der Saison: Du misst dich immer an dir selbst.</p>
    <details class="lgd"><summary>Dieser Spieltag <small>Woche ab ${deOf(l.mo).slice(0, 6)}, ${l.pause ? "ausgesetzt, die Tabelle zählt nicht" : `Platz ${duW.p} von ${l.W.length}, noch ${l.restW} ${l.restW === 1 ? "Tag" : "Tage"}`}</small></summary>${tab(l.W, false)}<p class="pnote">Platz 1 bis 3 am Sonntagabend bringen ${LIGAESSENZ.join(", ").replace(/, (\d+)$/, " und $1")} Essenz. Die Geister des Spieltags sind deine früheren Wochen zur gleichen Uhrzeit.</p></details>
    ${ligaLeiter(l)}
    ${l.S.length ? `<h3>Letzte Saisons</h3><div class="rug">${l.S.slice(-4).reverse().map(s => `<div><span class="i">${s.tage === 0 ? "⏸" : s.auf ? "⬆️" : s.ab ? "⬇️" : "⚔️"}</span><b>${s.tage === 0 ? "Ausgesetzt" : `Platz ${s.p} von ${s.von}`}</b><small>${monatName(s.key)}, ${LIGEN[s.liga].n}${s.auf ? ", Aufstieg" : s.ab ? ", Abstieg" : ""}</small><span class="v">${s.tage === 0 ? "" : zp(s.xp) + " XP"}</span></div>`).join("")}</div>` : ""}
    ${letzte.length ? `<h3>Letzte Spieltage</h3><div class="rug">${letzte.map(w => `<div><span class="i">${w.p <= 3 ? ["🥇", "🥈", "🥉"][w.p - 1] : "⚔️"}</span><b>Platz ${w.p} von ${w.von}</b><small>Woche ab ${deOf(w.mo).slice(0, 6)}, ${LIGEN[w.liga].n}</small><span class="v">${zp(w.xp)} XP</span></div>`).join("")}</div>` : ""}`;
}
export function fleissKarte(){ if (!X || !X.state.extra) return ""; const f = FL(), l = LG(), du = l.L.find(x => x.du), po = pfadOffen(f).length, lo = ligaOffen(l).length; return `<div class="flk"><button type="button" class="sr-${f.next.r}${po ? " hol" : ""}" data-ruhm="pfad"><span class="lgw">${jahrDa() ? f.p : 0}</span><span><b>Fleißpfad</b><small>${po ? "Belohnung wartet" : !jahrDa() ? "beginnt am 1. Januar" : `noch ${f.next.ab - f.p} bis ${RAR[f.next.r]}`}</small></span></button><button type="button" class="sr-${LIGEN[l.liga].r}${lo ? " hol" : ""}" data-ruhm="liga"><span class="lgw">${du.p}</span><span><b>${LIGEN[l.liga].n}</b><small>${lo ? "Belohnung wartet" : `Platz ${du.p} von ${l.L.length}, ${l.probe ? "Probe-Saison" : l.pause ? "diese Woche ausgesetzt" : `Spieltag ${l.st + 1} von ${l.tage.length}`}`}</small></span></button></div>${etpZeile()}`; }
function buchen(L, titel){ const D = X.D, snap = JSON.stringify(D), T = []; L.forEach(([k, f, bis]) => { const I = X.lohnZiel(bis), l = f(I); D.evClaim[k] = {d: X.today, l, ...(l.box ? {box: l.box} : {})}; gib(l, I); T.push(lohnText(l, tn) + (I !== D.inv ? " (liegt im Archiv)" : "")); }); if (!T.length) return; X.save(null); X.ruhmNeu(); X.feiere([[titel, T.filter(Boolean).join(", "), true]]); X.offerUndo("Belohnung abgeholt", snap); }
function holPfad(v){
  const m = /^n(\d+)\.(\d)$/.exec(v || ""), O = pfadOffen(FL()); if (/^[wv]\d+$/.test(v || "")) { zeigWahl(+v.slice(1), v[0] === "v"); return; }
  if (m) { const i = +m[1], l = O.includes(i) && (wahl(stufe(i), X.D.inv) || [])[+m[2]]; zu(); if (l) buchen([[pfadKey(i), () => l]], "Fleißpfad"); return; }
  buchen(O.filter(i => !stufe(i).w).map(i => [pfadKey(i), stufe(i).l]), "Fleißpfad");
}
function holLiga(v){
  if (v === "aus" || v === "an") { // v115: laufende Woche aussetzen oder doch mitspielen. Vermerk je Montag in D.ui.ligaAus
    const D = X.D, l = LG(); if (l.probe) return; const snap = JSON.stringify(D), A = {...(D.ui.ligaAus || {})}; if (v === "aus") A[l.mo] = 1; else delete A[l.mo]; D.ui.ligaAus = A;
    X.save(null); X.ruhmNeu(); X.offerUndo(v === "aus" ? "Spieltag ausgesetzt" : "Du spielst wieder mit", snap); return;
  }
  buchen(ligaOffen(LG()), "Liga");
}

// ---------- Monatsboss erklärt sich selbst: womit, wie viel, was fehlt (Rechnung in boss.js) ----------
export const bossNeu = b => ({v: 2, hp: lebenNeu(b)});
export const bossKampf = b => einmal("boss" + b.id + b.month, () => kampf(b, X.state.extra.log, d => X.questsAm(d) >= 3, X.today));
export function bossErklaert(b){
  const k = bossKampf(b), p = plan(b, k, X.today), tot = k.dmg >= b.hp;
  return `<h3 class="ibh">So triffst du ihn</h3><p class="dimm">Von selbst: Was du einträgst, trifft sofort. Hier geht es nur schneller.</p><ul class="ibr">${k.je.map(x => `<li><b class="ibs1">−${x.s}</b><span>${X.esc(x.n)}<small>${x.wie ? x.wie + ", " : ""}${x.max > 1 ? `bis ${x.max}-mal am Tag, ` : ""}bisher ${x.mal}-mal</small></span>${x.act && !tot ? `<button type="button" class="btn sm" data-ibact="${X.esc(x.act)}">Eintragen</button>` : ""}</li>`).join("")}<li><b class="ibs1">−1</b><span>Jeder aktive Tag<small>mindestens 3 Tagesquests, ${k.tage} von höchstens ${TAGMAX} im Monat</small></span></li></ul>
    ${p ? `<p class="ibplan">Noch <b>${p.rest} Leben</b>, noch ${p.tage} ${p.tage === 1 ? "Tag" : "Tage"}. ${p.geht ? `Zum Beispiel ${p.a ? `${p.a} aktive Tage` : ""}${p.a && p.n ? " und " : ""}${p.n ? `${p.n}-mal „${X.esc(p.h)}“` : ""}.` : "Das wird diesen Monat eng. Jeder Treffer zählt trotzdem für die Vorboten und dein Log."}</p>` : ""}
    ${k.L.length ? `<details class="ibl"><summary>Deine Treffer (${k.L.length})</summary><ul>${k.L.slice(0, 14).map(x => `<li><small>${deOf(x.d).slice(0, 6)}</small> ${X.esc(x.n)} <b>−${x.s}</b></li>`).join("")}</ul></details>` : ""}`;
}
export const bossVorschau = b => { const hp = lebenNeu(b), R = regeln(b); return `<span class="ibv">${R.map(x => `<span><b>−${x.s}</b> ${X.esc(x.n)}</span>`).join("")}<span><b>−1</b> jeder aktive Tag</span></span><small>${hp} Leben. Alles zählt von selbst aus dem Log.</small>`; };

// ---------- Fahrplan des Monats, Ideen-Speicher und System-Check (Rechnung in fahrplan.js) ----------
const checkMonat = () => +X.today.slice(8) <= 10 ? addDays(X.today.slice(0, 8) + "01", -1).slice(0, 7) : X.today.slice(0, 7);
const tagKurz = (a, b) => a === b ? deOf(a).slice(0, 6) : `${deOf(a).slice(0, 6)} bis ${deOf(b).slice(0, 6)}`;
export function fahrplanHtml(){
  if (!X || !X.state.extra) return ""; const D = X.D, F = fahrplan(X.today, D), S = systemFuer(F.m), cm = checkMonat(), offen = cm < F.m && !D.rb["S" + cm];
  return `${offen ? `<button type="button" class="mvor sai" style="--rc:#ffb86a" data-alltag="check:${cm}"><span class="saim">🧭</span><span><b>System-Check für ${monatName(cm)} ist offen</b><small>10 Minuten: Was hat geholfen, was nervt, was kommt als Nächstes?</small></span></button>` : ""}
    <ol class="fpl">${F.T.map(e => `<li class="${e.wann}"${e.zu ? ` role="button" tabindex="0" ${e.zu[0] === "#" ? `data-hin="${e.zu}"` : `data-alltag="${e.zu}"`}` : ""}><small>${tagKurz(e.von < F.m + "-01" ? F.m + "-01" : e.von, e.bis.slice(0, 7) > F.m ? addDays(addDays(F.m + "-01", 32).slice(0, 7) + "-01", -1) : e.bis)}</small><span>${e.ic}</span><div><b>${X.esc(e.n)}</b><small>${X.esc(e.t)}</small></div></li>`).join("")}</ol>
    <div class="fpn"><div><h3>Neu im System</h3><ul>${S.neu.map(x => `<li>${x}</li>`).join("")}</ul></div><div><h3>Als Nächstes geplant</h3><ul>${S.kommt.map(x => `<li>${x}</li>`).join("")}</ul></div></div>
    <h3>Ideen-Speicher <small class="dimm">${D.ideen.length ? D.ideen.length + " notiert" : ""}</small></h3><p class="pnote">Eine Idee fürs System? Hier parken und weitermachen. Umgebaut wird einmal im Monat, nach dem System-Check.</p>
    <div class="fpi"><input class="in" id="fpIdee" maxlength="200" placeholder="Idee in einem Satz" aria-label="Idee fürs System" autocomplete="off"><button type="button" class="btn" id="fpMerk">Merken</button></div>${D.ideen.length ? `<ul class="fpid">${D.ideen.slice(-3).reverse().map(i => `<li>${X.esc(i.t)} <small>${deOf(i.d).slice(0, 6)}</small></li>`).join("")}</ul>` : ""}
    <div class="dlb"><button type="button" class="btn" data-alltag="check:">System-Check öffnen</button><button type="button" class="btn" data-alltag="monat:">Monatsrückblick</button></div>`;
}
document.addEventListener("click", e => { const t = e.target.closest("[data-hin]"); if (!t) return; const z = $(t.dataset.hin); if (z) z.scrollIntoView({behavior: "smooth", block: "start"}); });
document.addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.matches && e.target.matches(".fpl li[role=button]")) { e.preventDefault(); e.target.click(); } });
document.addEventListener("click", e => { if (e.target.id !== "fpMerk" || !X) return; const f = $("#fpIdee"), t = f.value.trim(); if (!t) { f.focus(); return; } const snap = JSON.stringify(X.D); X.D.ideen.push({id: X.uid(), d: X.today, t}); f.value = ""; if (document.activeElement) document.activeElement.blur(); X.save(null); X.offerUndo("Idee geparkt. Zurück zum Tag.", snap); });
document.addEventListener("keydown", e => { if (e.key === "Enter" && e.target.id === "fpIdee") { e.preventDefault(); $("#fpMerk").click(); } });
function zeigCheck(v){
  const D = X.D, m = /^20\d\d-\d\d$/.test(v || "") ? v : checkMonat(), B = bilanz(m, X.state.extra, D, X.questsAm, LG().V), a = D.rb["S" + m] || {}, K = (n, t) => `<div><b>${n}</b><small>${t}</small></div>`;
  const skala = (k, frage) => `<fieldset class="scr"><legend>${frage}</legend><div>${[1, 2, 3, 4, 5].map(n => `<label><input type="radio" name="sc_${k}" value="${n}"${a[k] === n ? " checked" : ""}><span>${n}</span></label>`).join("")}<small>1 = gar nicht, 5 = sehr</small></div></fieldset>`;
  zeig(kopf("🧭 System-Check", monatName(m)) + `<input type="hidden" id="scM" value="${m}"><p class="pnote">Einmal im Monat schaust du auf das System selbst. Was du hier schreibst, bringst du in den App-Chat, und dort wird umgebaut. Dazwischen bleibt das System, wie es ist.</p>
    <h3>So lief der Monat im System</h3><div class="scz">${K(`${B.aktiv} / ${B.tage}`, "aktive Tage") + K(B.voll, "volle Tage") + K(B.eintraege, "Einträge") + K(B.boxen, "Lootboxen") + K(B.kaeufe, "Käufe") + K(B.level, "Mini-Level") + K(B.essenz, "Essenz jetzt") + K(B.seelen, "Seelensteine jetzt")}</div>
    <p class="pnote">Am häufigsten: ${B.top.map(([n, z]) => `${X.esc(n)} (${z})`).join(", ") || "noch nichts"}.${B.liga.length ? ` Liga-Plätze: ${B.liga.join(", ")}.` : ""}${B.boss ? ` Monatsboss: ${X.esc(B.boss)}.` : ""}</p>
    ${skala("h", "Hilft dir das System beim Handeln?") + skala("s", "Macht es Spaß?")}
    ${FRAGEN.map(([k, q]) => `<label class="dll">${q}<textarea class="in" id="sc_${k}" rows="2" maxlength="600">${X.esc(a[k] || "")}</textarea></label>`).join("")}
    <h3>Ideen aus dem Monat <small class="dimm">${D.ideen.length}</small></h3>${D.ideen.length ? `<ul class="fpid lang">${D.ideen.map(i => `<li>${X.esc(i.t)} <small>${deOf(i.d).slice(0, 6)}</small><button type="button" class="x" data-do="idweg" data-v="${i.id}" aria-label="Idee löschen">✕</button></li>`).join("")}</ul>` : `<p class="pnote">Noch keine. Du kannst sie unten auf der Seite im Fahrplan parken.</p>`}
    <div class="dlb"><button type="button" class="btn main" data-do="scS" data-v="${m}">${a.at ? "Speichern" : "System-Check abschließen"}</button><button type="button" class="btn" data-do="scK" data-v="${m}">Für den App-Chat kopieren</button></div>`, "check", "#ffb86a");
}
