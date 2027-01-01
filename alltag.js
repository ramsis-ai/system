// Alltag (v106): Attribute und Fertigkeiten, Tagesabschluss mit Tagebuch, Wochen- und Monatsrückblick, Brunnen (active365), Bank-Übersicht.
// Alles läuft in einem gemeinsamen Fenster (#dlg). X = Zugriff auf Daten und Helfer aus app.js.
// v108: Brunnen und Bank haben zusätzlich je einen eigenen Bereich auf der Seite (#brunsec, #banksec). Das Fenster bleibt als Abkürzung.
import { addDays, deOf, ALLTAG } from "./engine.js?v=142";
import { lage, hebel, sofort, einlesen, textFinanz, proMonat, RH, FIXG, CHF, CHF2 } from "./geld.js?v=142";
import { zaehle, montag } from "./ruhm.js?v=142";
import { ton } from "./ton.js?v=142";
import { attribute, verlauf, beste, fertigkeiten, skillRang, SKILLS0 } from "./werte.js?v=142";

let X, A = null, F = null, offen = "", ort = ""; // ort = "seite": zuletzt im Bereich auf der Seite bedient, sonst im Fenster
const $ = s => document.querySelector(s), MON = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"];
const zahl = v => String(Math.round(v * 10) / 10).replace(".", ",");
export function start(ctx){
  X = ctx;
  const D = $("#dlg"); D.addEventListener("click", klick); D.addEventListener("submit", absenden);
  document.addEventListener("keydown", e => { if (e.key === "Escape") zu(); });
  document.addEventListener("click", e => { const t = e.target.closest("[data-alltag]"); if (!t) return; e.preventDefault(); const [k, v] = t.dataset.alltag.split(":"); if (k === "brunnen" || k === "bank") ort = "fenster"; (OEFFNEN[k] || (() => {}))(v); });
  ["#brunsec", "#banksec"].forEach(s => { const el = $(s); if (!el) return; el.addEventListener("click", e => { if (!e.target.closest("[data-do]")) return; ort = "seite"; klick(e); seite(true); }); el.addEventListener("submit", e => { ort = "seite"; absenden(e); seite(true); }); });
}
export function zeig(html, name, farbe){ offen = name; const B = $("#dlgB"); B.style.setProperty("--dc", farbe || "#7fdcff"); B.innerHTML = html; $("#dlg").classList.add("on"); $("#dlg").scrollTop = 0; B.scrollTop = 0; const x = B.querySelector("[data-zu]"); if (x) x.focus({preventScroll: true}); }
export const zu = () => { offen = ""; $("#dlg").classList.remove("on"); };
export const istOffen = () => $("#dlg").classList.contains("on");
export const kopf = (t, u) => `<div class="dlk"><h2 id="dlgT">${t}${u ? ` <small>${u}</small>` : ""}</h2><button type="button" class="dlx" data-zu aria-label="Schließen">✕</button></div>`;

// ---------- Attribute und Fertigkeiten ----------
const PFEIL = {auf: ["▲", "stärker als dein Schnitt"], ab: ["▼", "schwächer als dein Schnitt"], gleich: ["●", "wie dein Schnitt"], neu: ["○", "Vergleich ab der 7. Woche"]};
export function rechne(){ const ex = X.state.extra; if (!ex) return; A = attribute(ex); F = fertigkeiten(X.D.skills, ex, (X.D.body || {}).food); }
export const klasse = () => A ? A.klasse : "";
export function attrHtml(){
  if (!A) return "";
  return `<div class="attr">${A.A.map(a => `<button type="button" class="at" data-alltag="attr:${a.id}" style="--ac:${a.c}" aria-label="${a.n}: ${a.w}, ${PFEIL[a.form][1]}"><span class="ai">${a.ic}</span><span class="an">${a.n}</span><b>${a.w}</b><i class="af ${a.form}">${PFEIL[a.form][0]}</i><span class="ab"><i style="width:${a.pct.toFixed(0)}%"></i></span></button>`).join("")}</div>`;
}
export function skillHtml(){
  if (!F) return "";
  return `<h3 class="ih">Fertigkeiten <small>wachsen mit jeder Übung</small></h3><div class="skl">${F.map(s => `<div class="sk"><button type="button" class="sm1" data-alltag="skill:${X.esc(s.id)}"><span class="ai">${X.esc(s.ic)}</span><span class="an">${X.esc(s.n)}</span><small>${s.rang}</small><b>${s.w}</b><span class="ab"><i style="width:${s.pct.toFixed(0)}%"></i></span></button><button type="button" class="sp" data-alltag="ueben:${X.esc(s.id)}" aria-label="${X.esc(s.n)}: heute geübt">＋</button></div>`).join("")}<button type="button" class="sneu" data-alltag="neu:">＋ Neue Fertigkeit</button></div>`;
}
const balken = (V, ein) => { const m = Math.max(1, ...V.map(x => x.p)); return `<div class="mbal">${V.map(x => `<span><b>${x.p || ""}</b><i style="height:${Math.max(3, x.p / m * 84).toFixed(0)}px"></i><small>${MON[+x.k.slice(5) - 1]}</small></span>`).join("")}</div><p class="pnote">${ein}</p>`; };
const top3 = (L, ein) => { const b = beste(L); return b.length ? `<ul class="top3">${b.map(([a, p]) => `<li><span>${X.esc(a)}</span><b>${zahl(p)}${ein}</b></li>`).join("")}</ul>` : ""; };
function zeigAttr(id){
  const a = A.A.find(x => x.id === id), L = A.P.filter(x => x.id === id); if (!a) return;
  zeig(kopf(`${a.ic} ${a.n}`, `Wert ${a.w}`) + `<p>${a.form === "neu" ? "Deine Form siehst du, sobald genug Wochen zum Vergleichen da sind." : `Form: <b class="af ${a.form}">${PFEIL[a.form][0]} ${PFEIL[a.form][1]}</b> (${a.neu} Punkte je Woche, vorher ${a.alt}).`} Noch ${a.rest} Punkte bis Wert ${a.w + 1}.</p>
    ${balken(verlauf(L, X.today), "Punkte je Monat")}<h3>Das hat am meisten beigetragen</h3>${top3(L, " P.") || `<p class="pnote">Noch nichts eingetragen.</p>`}
    <p class="pnote">Wächst durch: ${a.how}. Der Wert sinkt nie, die Form vergleicht dich nur mit dir selbst.</p>`, "attr", a.c);
}
function zeigSkill(id){
  const s = F.find(x => x.id === id); if (!s) return; const akt = s.acts.find(a => a !== "__food");
  zeig(kopf(`${X.esc(s.ic)} ${X.esc(s.n)}`, `Stufe ${s.w} · ${s.rang}`) + `<p>Noch ${s.rest} ${s.rest === 1 ? "Übung" : "Übungen"} bis Stufe ${s.w + 1}.${s.zuletzt ? ` Zuletzt am ${deOf(s.zuletzt).slice(0, 6)}` : " Die erste Übung bringt Stufe 1."}</p>
    ${balken(verlauf(s.L, X.today), "Übungen je Monat")}<p class="pnote">Zählt: ${s.acts.map(a => a === "__food" ? "Tage mit Einträgen in MyFitnessPal" : X.esc(a)).join(", ")}.</p>
    <div class="dlb">${akt ? `<button type="button" class="btn main" data-do="ueben" data-v="${X.esc(id)}">Heute geübt</button>` : ""}<button type="button" class="btn" data-do="skweg" data-v="${X.esc(id)}">Entfernen</button></div>`, "skill");
}
function zeigNeu(){
  const D = X.D, G = {}; D.actions.forEach(a => (G[a.skill] ||= []).push(a.name));
  zeig(kopf("Neue Fertigkeit") + `<form id="skF"><p>Was willst du lernen oder üben? Jede Übung zählt 1, Stufe 5 brauchst du nach 25 Übungen.</p>
    <div class="dlz"><input class="in" id="skI" maxlength="4" value="✨" aria-label="Symbol" style="width:64px;text-align:center"><input class="in" id="skN" maxlength="24" placeholder="Name, z. B. Cardistry" required style="flex:1"></div>
    <label class="dll">Was zählt als Übung?<select class="in" id="skA"><option value="">Neue Übung anlegen</option>${Object.entries(G).map(([k, L]) => `<optgroup label="${X.esc(k)}">${L.map(n => `<option>${X.esc(n)}</option>`).join("")}</optgroup>`).join("")}</select></label>
    <div id="skNeu" class="dlz"><input class="in" id="skU" maxlength="50" placeholder="z. B. Jonglieren geübt (30 Min)" style="flex:1"><select class="in" id="skS" aria-label="Bereich"><option>Geist</option><option>Körper</option><option>Auftreten</option><option>Disziplin</option></select></div>
    <p class="pnote">Eine neue Übung bringt 10 XP und steht danach auch unter „Eintragen“.</p>
    <div class="dlb"><button class="btn main" type="submit">Anlegen</button></div></form>`, "neu");
  $("#skA").onchange = () => { $("#skNeu").hidden = !!$("#skA").value; };
  $("#skN").oninput = () => { if (!$("#skU").dataset.u) $("#skU").value = $("#skN").value ? $("#skN").value + " geübt" : ""; }; $("#skU").oninput = () => { $("#skU").dataset.u = 1; }; $("#skN").focus();
}
const skListe = () => (X.D.skills || SKILLS0).map(s => ({...s, acts: [...s.acts]}));
function ueben(id){ const s = F.find(x => x.id === id), a = s && s.acts.find(a => a !== "__food"); if (a) X.addLog(a, X.today, 1, ""); }

// ---------- Tagesabschluss in einem Fenster, Tagebuch D.tb[Tag] = {m Stimmung 1–5, s: [Stolz], k: [Dank], f: MyFitnessPal erledigt} ----------
export const LAUNE = ["", "😞", "😕", "😐", "🙂", "😄"], LAUNE_T = ["", "schwer", "so lala", "okay", "gut", "richtig gut"];
const letzter = L => (L || [])[(L || []).length - 1] || "";
export function abendFenster(){ // öffnet sich ab 20 Uhr einmal von selbst
  const h = new Date().getHours(), P = X.D.plans[X.today]; let k = ""; try { k = localStorage.getItem("sys_abend"); } catch(e) {}
  if (h < 20 || k === X.today || X.D.settings.abendFenster === "aus" || (P && P.closed) || istOffen()) return false;
  try { localStorage.setItem("sys_abend", X.today); } catch(e) {} zeigAbend(); return true;
}
export function zeigAbend(){
  const D = X.D, T = X.today, P = D.plans[T], ex = X.state.extra, t = D.tb[T] || {}, rest = P && !P.noPlan && !P.closed ? P.ids.map(id => ex.tasks.find(x => x.id === id)).filter(x => x && !x.done) : [], abOff = P && !P.noPlan && !P.closed ? (P.ab || []).filter(a => !a.ok) : [], kcal = ((D.body || {}).food || []).find(f => f.d === T && f.kcal > 0);
  zeig(kopf("🌙 Tagesabschluss", "1 Minute") + `<form id="abF">
    ${rest.length ? `<h3>Noch offen von heute</h3>${rest.map(x => `<div class="abr"><span>${X.esc(x.t)}</span><select class="in" data-pc="${X.esc(x.id)}"><option value="tom">morgen weiter</option><option value="keep">offen lassen</option><option value="del">streichen</option></select></div>`).join("")}` : ""}
    ${abOff.length ? `<p class="pnote">Offen im Ablauf: ${abOff.map(a => X.esc(a.t)).join(" · ")}. Beim Plan für morgen holst du sie mit einem Tipp herüber.</p>` : ""}
    <h3 id="abLT">Wie war dein Tag?</h3><div class="laune" role="radiogroup" aria-labelledby="abLT">${[1, 2, 3, 4, 5].map(i => `<label title="${LAUNE_T[i]}"><input type="radio" name="laune" value="${i}"${t.m === i ? " checked" : ""}><span>${LAUNE[i]}</span><small>${LAUNE_T[i]}</small></label>`).join("")}</div>
    <label class="dll">✨ Worauf bist du stolz?<input class="in" id="dpRev" maxlength="240" value="${X.esc(letzter(t.s) || (P && P.review) || "")}" placeholder="1 Satz, auch Kleines zählt"></label>
    <label class="dll">🙏 Wofür bist du dankbar?<input class="in" id="abK" maxlength="240" value="${X.esc(letzter(t.k))}" placeholder="1 Satz"></label>
    <label class="abm"><input type="checkbox" id="abF1"${t.f ? " checked" : ""}><span><b>MyFitnessPal für heute abgeschlossen</b><small>${kcal ? `bisher übertragen: ${kcal.kcal} kcal` : "Alles eingetragen und dort auf „Tag abschließen“ getippt"}</small></span></label>
    <div class="dlb"><button class="btn main" type="submit" id="dpEnd">${P && P.closed ? "Speichern" : "Tag abschließen"}</button><button type="button" class="btn" data-alltag="tb:">📔 Tagebuch</button></div>
    <label class="pnote abs"><input type="checkbox" id="abAuto"${D.settings.abendFenster === "aus" ? "" : " checked"}> Ab 20 Uhr beim Öffnen zeigen</label></form>`, "abend", "#c084ff");
}
function abendEnde(){
  const D = X.D, T = X.today, tom = addDays(T, 1), m = +(($("#abF [name=laune]:checked") || {}).value || 0), s = $("#dpRev").value.trim(), k = $("#abK").value.trim(), snap = JSON.stringify(D), alt = D.tb[T] || {};
  document.querySelectorAll("#abF [data-pc]").forEach(e => {
    const t = D.tasks.find(x => x.id === e.dataset.pc); if (!t) return;
    if (e.value === "del") D.tasks = D.tasks.filter(x => x.id !== t.id);
    else if (e.value === "tom" && (!t.due || t.due <= T)) { if (t.due) t.moved = (t.moved || 0) + 1; t.due = tom; }
  });
  const neu = (L, v) => !v ? (L || []) : letzter(L) === v ? L : (L || []).length && offen === "abend" && alt.at ? [...L.slice(0, -1), v] : [...(L || []), v];
  D.tb[T] = {...alt, ...(m ? {m} : {}), s: neu(alt.s, s), k: neu(alt.k, k), f: $("#abF1").checked ? 1 : 0, at: new Date().toISOString()};
  D.settings.abendFenster = $("#abAuto").checked ? "an" : "aus";
  const P = D.plans[T]; if (P) { P.closed = true; P.review = s; } else D.plans[T] = {ids: [], closed: true, review: s, at: new Date().toISOString(), noPlan: true};
  const erst = !X.hasLog("Tagesabschluss gemacht", T); if (erst) D.log.push({id: X.uid(), d: T, a: "Tagesabschluss gemacht", n: 1, note: s});
  ton("abend"); zu(); X.save(null, erst ? 10 : 0); X.offerUndo("Tag abgeschlossen. Gute Nacht.", snap);
}
function zeigStolz(){
  zeig(kopf("✨ Stolz-Moment") + `<form id="stF"><p>Was hast du gerade gut gemacht? Es landet in deinem Tagebuch und im Wochenrückblick.</p><input class="in wide" id="stT" maxlength="240" required placeholder="z. B. In der Gruppe etwas gesagt"><div class="dlb"><button class="btn main" type="submit">Festhalten</button></div></form>`, "stolz", "#ffd166"); $("#stT").focus();
}
function zeigTagebuch(monat){
  const D = X.D, K = Object.keys(D.tb).filter(d => { const t = D.tb[d]; return t && (t.m || (t.s || []).length || (t.k || []).length); }).sort().reverse(), M = [...new Set(K.map(d => d.slice(0, 7)))], mo = monat && M.includes(monat) ? monat : M[0], L = K.filter(d => d.startsWith(mo || "?"));
  const n = mo ? new Date(+mo.slice(0, 4), +mo.slice(5), 0).getDate() : 0;
  zeig(kopf("📔 Tagebuch", K.length ? `${K.length} ${K.length === 1 ? "Tag" : "Tage"}` : "") + (K.length ? `<div class="tbm">${M.slice(0, 12).map(k => `<button type="button" class="btn sm${k === mo ? " on" : ""}" data-do="tbm" data-v="${k}">${MON[+k.slice(5) - 1]} ${k.slice(2, 4)}</button>`).join("")}</div>
    <div class="tbs" aria-label="Stimmung im Monat">${Array.from({length: n}, (_, i) => { const t = D.tb[`${mo}-${String(i + 1).padStart(2, "0")}`], m = t && t.m; return `<i class="${m ? "m" + m : ""}" title="${i + 1}.: ${m ? LAUNE_T[m] : "nichts eingetragen"}"></i>`; }).join("")}</div>
    <ul class="tbl">${L.map(d => { const t = D.tb[d]; return `<li><span class="tbd">${t.m ? `<b>${LAUNE[t.m]}</b>` : ""}<small>${deOf(d).slice(0, 6)}</small></span><div>${(t.s || []).map(s => `<p>✨ ${X.esc(s)}</p>`).join("")}${(t.k || []).map(s => `<p class="dk">🙏 ${X.esc(s)}</p>`).join("")}</div></li>`; }).join("")}</ul>` : `<p>Noch leer. Der erste Eintrag kommt mit dem Tagesabschluss oder einem Stolz-Moment zwischendurch.</p>`)
    + `<div class="dlb"><button type="button" class="btn main" data-alltag="stolz:">✨ Stolz-Moment festhalten</button></div>`, "tb", "#c084ff");
}

// ---------- Wochen- und Monatsrückblick: Zahlen aus der App, 3 Fragen, Text für den Planungs-Chat. D.rb["2026-12-21"] bzw. D.rb["M2026-12"] = {a, b, c, at} ----------
const FRAGE = {woche: [["a", "Was lief gut, und warum?"], ["b", "Was hat dich gebremst?"], ["c", "Eine Sache für nächste Woche: Wenn …, dann …"]], monat: [["a", "Worauf bist du diesen Monat stolz?"], ["b", "Was hast du über dich gelernt?"], ["c", "Was änderst du im nächsten Monat? Höchstens eine Sache."]]};
const naechster = m => { const [y, k] = m.split("-").map(Number); return k === 12 ? `${y + 1}-01` : `${y}-${String(k + 1).padStart(2, "0")}`; }, voriger = m => { const [y, k] = m.split("-").map(Number); return k === 1 ? `${y - 1}-12` : `${y}-${String(k - 1).padStart(2, "0")}`; };
const wochentag = iso => (new Date(iso + "T12:00:00Z").getUTCDay() + 6) % 7; // Mo = 0
const dieseWoche = () => { const mo = montag(X.today); return wochentag(X.today) <= 3 ? addDays(mo, -7) : mo; }; // Mo bis Do geht es um die letzte Woche, ab Freitag um die laufende
// v133: Stand aller Rückblicke für die Seite „Rückblick“ im neuen Layout. Liest nur, dieselben Zeiträume wie die Fenster selbst
export function rueckStand(){
  const D = X.D, T = X.today, P = D.plans[T], w = dieseWoche(), frueh = +T.slice(8) <= 10, m = frueh ? voriger(T.slice(0, 7)) : T.slice(0, 7), rb = D.rb || {}, mon = k => `${MON[+k.slice(5) - 1]} ${k.slice(0, 4)}`, wo = k => `${deOf(k).slice(0, 6)} bis ${deOf(addDays(k, 6)).slice(0, 6)}`;
  const da = k => !!(rb[k] && rb[k].at), st = (fertig, vorbei) => fertig ? "fertig" : vorbei ? "offen" : "läuft";
  const alt = Object.keys(rb).filter(k => da(k)).map(k => k[0] === "M" ? {zu: "monat:" + k.slice(1), n: "Monatsrückblick", z: mon(k.slice(1)), s: k.slice(1) + "-32"} : k[0] === "S" ? {zu: "check:" + k.slice(1), n: "System-Check", z: mon(k.slice(1)), s: k.slice(1) + "-33"} : /^\d{4}-\d\d-\d\d$/.test(k) ? {zu: "woche:" + k, n: "Wochenrückblick", z: wo(k), s: k} : null).filter(Boolean).sort((a, b) => a.s < b.s ? 1 : -1);
  return {tag: st(!!(P && P.closed), new Date().getHours() >= 17), woche: {zu: "woche:" + w, z: wo(w), st: st(da(w), true)}, monat: {zu: "monat:" + m, z: mon(m), st: st(da("M" + m), frueh)}, check: {zu: "check:" + m, z: mon(m), st: st(da("S" + m), frueh)}, alt};
}
let rbArt = "woche", rbZeit = "";
function zeitwerte(von, bis){ // [von, bis)
  const ex = X.state.extra, D = X.D, h = addDays(X.today, 1), b = bis < h ? bis : h, z = zaehle(ex, von, b, b > X.today ? X.today : b), tage = Object.keys(D.tb).filter(d => d >= von && d < bis), L = tage.map(d => D.tb[d].m).filter(Boolean);
  const ernTage = new Set([...((D.body || {}).food || []).filter(f => f.kcal > 0).map(f => f.d), ...ex.log.filter(r => /^Ernährungsgewohnheit/.test(r.a)).map(r => r.d)].filter(d => d >= von && d < bis)).size;
  return {XP: z.xp, Trainings: z.train, Lernblöcke: z.lern, Auftreten: z.auft, Tagesplanungen: z.plan, Ernährungstage: ernTage, Schrittziele: ex.log.filter(r => r.d >= von && r.d < bis && /^Schrittziel/.test(r.a)).length, "Tage ohne Ausgaben": z.kons, geld: ex.spend.filter(s => s.d >= von && s.d < bis && !ALLTAG.includes(s.cat)).reduce((s, x) => s + (Number(x.amt) || 0), 0), laune: L.length ? L.reduce((s, x) => s + x, 0) / L.length : 0, stolz: tage.sort().flatMap(d => (D.tb[d].s || []).map(t => [d, t]))};
}
const EUR = v => (Math.round(v * 100) / 100).toFixed(2).replace(".", ",") + " €";
function rbDaten(){
  const W = rbArt === "woche"; if (!rbZeit) rbZeit = W ? dieseWoche() : +X.today.slice(8) <= 10 ? voriger(X.today.slice(0, 7)) : X.today.slice(0, 7);
  const von = W ? rbZeit : rbZeit + "-01", bis = W ? addDays(rbZeit, 7) : naechster(rbZeit) + "-01", vVon = W ? addDays(rbZeit, -7) : voriger(rbZeit) + "-01";
  return {W, von, bis, z: zeitwerte(von, bis), v: zeitwerte(vVon, von), key: W ? rbZeit : "M" + rbZeit, titel: W ? `${deOf(von).slice(0, 6)} bis ${deOf(addDays(bis, -1)).slice(0, 6)}` : `${MON[+rbZeit.slice(5) - 1]} ${rbZeit.slice(0, 4)}`, laeuft: bis > X.today};
}
const RBZ = ["XP", "Trainings", "Lernblöcke", "Auftreten", "Tagesplanungen", "Ernährungstage", "Schrittziele", "Tage ohne Ausgaben"], RBI = {XP: "✨", Trainings: "💪", Lernblöcke: "📚", Auftreten: "🎤", Tagesplanungen: "🗓️", Ernährungstage: "🥗", Schrittziele: "👟", "Tage ohne Ausgaben": "💰"};
function zeigRueckblick(art, zeit){
  rbArt = art || "woche"; rbZeit = zeit || ""; const r = rbDaten(), D = X.D, a = D.rb[r.key] || {}, ziele = r.W ? X.zielWoche(r.von) : [], woo = r.W ? X.woWeek(r.von) : null, klemmt = r.W ? [] : X.ygKlemmt();
  const pf = (n, v) => n > v ? `<i class="af auf">▲</i>` : n < v ? `<i class="af ab">▼</i>` : `<i class="af gleich">●</i>`;
  zeig(kopf("📋 Rückblick", r.titel) + `<div class="tbm rbk"><button type="button" class="btn sm${r.W ? " on" : ""}" data-do="rb" data-v="woche">Woche</button><button type="button" class="btn sm${r.W ? "" : " on"}" data-do="rb" data-v="monat">Monat</button><span></span><button type="button" class="btn sm" data-do="rbz" data-v="${r.W ? addDays(rbZeit, -7) : voriger(rbZeit)}" aria-label="davor">◀</button><button type="button" class="btn sm" data-do="rbz" data-v="${r.W ? addDays(rbZeit, 7) : naechster(rbZeit)}" aria-label="danach"${r.laeuft ? " disabled" : ""}>▶</button></div>
    ${r.laeuft ? `<p class="pnote">${r.W ? "Die Woche" : "Der Monat"} läuft noch, die Zahlen sind ein Zwischenstand.</p>` : ""}
    <div class="rbz">${RBZ.map(k => `<div><span>${RBI[k]}</span><b>${zahl(r.z[k])}</b>${pf(r.z[k], r.v[k])}<small>${k}</small></div>`).join("")}</div>
    <p class="pnote">Der Pfeil vergleicht mit ${r.W ? "der Woche" : "dem Monat"} davor. Konsum: ${EUR(r.z.geld)}, davor ${EUR(r.v.geld)}.${r.z.laune ? ` Stimmung im Schnitt: ${LAUNE[Math.round(r.z.laune)]} ${LAUNE_T[Math.round(r.z.laune)]}.` : ""}</p>
    ${ziele.length ? `<h3>Jahresziele</h3><ul class="top3">${ziele.map(g => `<li><span>${X.esc(g.ic)} ${X.esc(g.t)}<small class="rbg">${g.text}</small></span><b>${g.ok ? g.joker ? "Joker ✓" : "✓" : r.laeuft ? "läuft" : "–"}</b></li>`).join("")}</ul>` : ""}
    ${klemmt.length ? `<p class="pnote warn">In 3 der letzten 4 Wochen verfehlt: ${klemmt.map(([g, t]) => `${X.esc(g.title)} (${X.esc(t)})`).join(", ")}. Passt das Ziel noch oder braucht es eine Anpassung?</p>` : ""}
    ${woo && woo.top.length ? `<p class="pnote">Häufigstes Hindernis in deinen Sessions: ${X.esc(woo.top[0][0])}${woo.came ? `, der Plan half ${woo.helped} von ${woo.came} Mal` : ""}.</p>` : ""}
    ${r.z.stolz.length ? `<h3>Darauf warst du stolz</h3><ul class="tbl kl">${r.z.stolz.slice(-6).map(([d, t]) => `<li><span class="tbd"><small>${deOf(d).slice(0, 6)}</small></span><div><p>✨ ${X.esc(t)}</p></div></li>`).join("")}</ul>` : ""}
    ${a.at ? `<p class="pnote rbsp">✓ Gespeichert am ${(d => `${String(d.getDate()).padStart(2, "0")}.${String(d.getMonth() + 1).padStart(2, "0")}.`)(new Date(a.at))} Du kannst deine Antworten jederzeit ändern.</p>` : r.laeuft ? "" : `<p class="pnote rbsp">Noch offen. Du kannst ihn jetzt nachholen.</p>`}
    <form id="rbF">${FRAGE[rbArt].map(([k, q]) => `<label class="dll">${q}<textarea class="in" id="rb_${k}" rows="2" maxlength="600">${X.esc(a[k] || "")}</textarea></label>`).join("")}
    <div class="dlb"><button class="btn main" type="submit">${a.at ? "Speichern" : "Rückblick abschließen"}</button><button type="button" class="btn" data-do="rbk">Für den Planungs-Chat kopieren</button>${r.W ? "" : `<button type="button" class="btn" data-alltag="check:${rbZeit}">Weiter zum System-Check</button>`}</div></form>`, "rb");
}
function rbText(){
  const r = rbDaten(), g = k => ($("#rb_" + k) || {}).value || "", ziele = r.W ? X.zielWoche(r.von) : [];
  return [`${r.W ? "Wochenrückblick" : "Monatsrückblick"} ${r.titel}${r.laeuft ? " (läuft noch)" : ""}`, RBZ.map(k => `${k}: ${zahl(r.z[k])} (davor ${zahl(r.v[k])})`).join("\n"), `Konsum: ${EUR(r.z.geld)} (davor ${EUR(r.v.geld)})`, r.z.laune ? `Stimmung im Schnitt: ${zahl(r.z.laune)} von 5` : "", ziele.length ? "Jahresziele:\n" + ziele.map(z => `- ${z.t}: ${z.ok ? z.joker ? "geschafft (Joker)" : "geschafft" : "nicht geschafft"} (${z.text})`).join("\n") : "", r.W ? X.woRevText(X.woWeek(r.von)) : "", r.z.stolz.length ? "Stolz auf:\n" + r.z.stolz.map(([d, t]) => `- ${deOf(d).slice(0, 6)} ${t}`).join("\n") : "", ...FRAGE[rbArt].map(([k, q]) => g(k) ? `${q}\n${g(k)}` : ""), "Bitte hilf mir, daraus die nächste Woche zu planen."].filter(Boolean).join("\n\n");
}
const rbKopieren = () => kopiere(rbText(), "Planungs-Chat");

// ---------- Brunnen: active365 der CSS. Stufen aus Ramsis' App abgelesen (26.12.2026), 10 activePoints = 1 Franken ----------
// D.css = {stand: [{id, d, p}], e: [{id, d, k, min, was, ap}], nach: {"2027-Q1-sport": Datum}}   k: t Aktivität, a Mental, k Wissen, m Mission, p Programm; min = gesammelte Bereichspunkte, ap = activePoints direkt
const CSSB = {t: {n: "Aktivität", ic: "🏃", c: "#ef6a9a", st: [[90, 2], [120, 4], [150, 6], [200, 9], [300, 12]], bo: 150, s: [15, 30, 60], was: "z. B. Krafttraining, Laufen"}, a: {n: "Mental", ic: "🧘", c: "#5fb4d8", st: [[15, 1], [30, 2], [40, 3], [60, 5], [90, 7]], bo: 40, s: [5, 10, 20], was: "z. B. Meditation, Atemübung"}, k: {n: "Wissen", ic: "📖", c: "#e8c25a", st: [[6, 1], [8, 2], [10, 3], [15, 4], [20, 5]], bo: 10, s: [2, 5, 10], was: "z. B. Artikel, Quiz"}};
const EXTRA = {m: ["Mission", "🎯", 15], p: ["Programm", "🛡️", 5]}, SERIE = [0, 1, 2, 4, 6, 9, 12, 16], SCHRITTP = 2, EINHEIT = "active365-Einheit";
const NACH = [["sport", "Sportverein oder Fitness", 80, 4], ["check", "Gesundheitscheck", 20, 2], ["vor", "Vorsorge", 20, 2], ["sozial", "Soziales Engagement", 20, 2]];
const cssWert = (k, m) => (CSSB[k].st.filter(([z]) => m >= z).pop() || [0, 0])[1] + (m >= CSSB[k].bo ? 2 : 0);
export function brunnenWoche(mo){ const E = X.D.css.e.filter(e => e.d >= mo && e.d <= addDays(mo, 6)); return {...Object.fromEntries(Object.keys(CSSB).map(k => { const m = E.filter(e => e.k === k).reduce((s, e) => s + (e.min || 0), 0); return [k, {m, p: cssWert(k, m)}]; })), x: {m: 0, p: E.reduce((s, e) => s + (e.ap || 0), 0)}}; }
function brunnenHtml(){
  const D = X.D, C = D.css, mo = montag(X.today), T = Array.from({length: 7}, (_, i) => addDays(mo, i)), ein = T.map(d => X.hasLog(EINHEIT, d)), st = T.map(d => ((D.body || {}).steps || []).some(s => s.d === d && s.steps >= 7500)), W = brunnenWoche(mo), chf = p => EUR(p / 10).replace("€", "CHF");
  const pkt = SERIE[ein.filter(Boolean).length] + st.filter(Boolean).length * SCHRITTP + Object.values(W).reduce((s, w) => s + w.p, 0), S = [...C.stand].sort((a, b) => a.d < b.d ? -1 : 1), jetzt = S[S.length - 1], J = X.today.slice(0, 4), m = +X.today.slice(5, 7), punkte = (L, name) => `<div class="cw"><span>${name}</span><div>${L}</div></div>`;
  const tage = (L, was) => T.map((d, i) => `<i class="${L[i] ? "ja" : ""}${d === X.today ? " jetzt" : ""}" title="${deOf(d).slice(0, 6)} ${was}${L[i] ? " ✓" : ""}">${"MDMDFSS"[i]}</i>`).join(""), liste = C.e.filter(e => e.d >= mo && e.d <= addDays(mo, 6)).slice().reverse(), vor = vorschlaege(mo), prog = C.e.filter(e => e.k === "p" && e.d.startsWith(X.today.slice(0, 7))).length;
  const bereich = k => { const b = CSSB[k], w = W[k], max = b.st[4][0], voll = b.st[4][1] + 2, nx = b.st.find(([z]) => w.m < z); return `<div class="bru${nx ? "" : " voll"}" style="--bc:${b.c}"><div class="cbk"><b>${b.ic} ${b.n}</b><span><b>${w.m}</b> von ${max}</span></div><div class="cbb"><i style="width:${Math.min(100, w.m / max * 100).toFixed(1)}%"></i>${b.st.slice(0, 4).map(([z]) => `<em class="${w.m >= z ? "da" : ""}" style="left:${(z / max * 100).toFixed(1)}%"></em>`).join("")}</div><small>${w.p} von ${voll} activePoints${nx ? `, noch ${nx[0] - w.m} bis zur nächsten Stufe (+${cssWert(k, nx[0]) - w.p})` : ", alles geholt ✓"}</small><div class="cbs">${b.s.map(n => `<button type="button" data-do="cssplus" data-v="${k}:${n}" aria-label="${n} Punkte ${b.n} eintragen">+${n}</button>`).join("")}<button type="button" class="frei" data-do="cssfrei" data-v="${k}">Andere</button></div></div>`; };
  return `<div class="cst"><div><small>Diese Woche</small><b>${pkt}</b><span>von rund 60 activePoints, also ${chf(pkt)}</span></div><div class="csr"><small>Dein Punktestand</small><span>${jetzt ? `<b class="kl">${zahl(jetzt.p)}</b>${chf(jetzt.p)}<br>Stand ${deOf(jetzt.d).slice(0, 6)}` : "noch nicht eingetragen"}</span></div></div>
    <h3>Was hast du gemacht? <small class="dimm">Punkte antippen, gilt für heute</small></h3><div class="cbw">${Object.keys(CSSB).map(bereich).join("")}</div>
    ${vor.length ? `<p class="pnote vorh">Schon in deinem Log, übernehmen?</p><div class="cbv">${vor.map(v => `<button type="button" data-do="cssfrei" data-v="${v.k}:${X.esc(v.id)}">${CSSB[v.k].ic} ${X.esc(v.a)} <small>${deOf(v.d).slice(0, 6)}</small></button>`).join("")}</div>` : ""}
    <div class="cbx"><button type="button" data-do="cssx" data-v="m">🎯 Mission geschafft <b>+15</b></button><button type="button" data-do="cssx" data-v="p"${prog >= 2 ? " disabled" : ""}>🛡️ Programm ${prog}/2 <b>+5</b></button></div>
    ${punkte(tage(ein, "aktiv"), "Aktive Tage")}${punkte(tage(st, "7.500 Schritte"), "7.500 Schritte")}
    ${liste.length ? `<h3>Einträge dieser Woche</h3><ul class="cel">${liste.map(e => `<li><span>${(CSSB[e.k] || {ic: EXTRA[e.k][1]}).ic} ${X.esc(e.was || (CSSB[e.k] || {n: EXTRA[e.k][0]}).n)} <small>${deOf(e.d).slice(0, 6)}</small></span><b>${e.ap ? "+" + e.ap + " aP" : e.min}</b><button type="button" class="x" data-do="cssweg" data-v="${X.esc(e.id)}" aria-label="Eintrag löschen">✕</button></li>`).join("")}</ul>` : ""}
    <h3>Punktestand aus der App</h3><form id="cssF" class="dlz"><input class="in" id="cssP" type="number" min="0" max="20000" step="1" inputmode="numeric" placeholder="activePoints" aria-label="Punktestand aus der active365-App"><button class="btn" type="submit">Eintragen</button></form>
    ${jetzt ? `<p class="pnote">${jetzt.p >= 300 ? `Ab 300 Punkten zahlt die CSS aus. Du könntest dir jetzt ${chf(jetzt.p)} holen.` : `Auszahlen geht laut CSS ab 300 Punkten, es fehlen noch ${300 - jetzt.p}.`}</p>` : ""}
    <h3>Nachweise ${J} <small class="dimm">bis zu 440 activePoints, also 44 CHF</small></h3><div class="cna">${NACH.map(([k, t, p, x]) => `<div><span>${t}<small>${p} Punkte je ${x === 4 ? "Quartal" : "Halbjahr"}</small></span><div>${Array.from({length: x}, (_, i) => { const id = `${J}-${x === 4 ? "Q" : "H"}${i + 1}-${k}`, da = C.nach[id], teil = Math.floor((m - 1) / (12 / x)); return `<button type="button" class="${da ? "ja" : i < teil ? "alt" : i === teil ? "jetzt" : ""}" data-do="nach" data-v="${id}" aria-pressed="${!!da}">${x === 4 ? "Q" : "H"}${i + 1}</button>`; }).join("")}</div></div>`).join("")}</div>
    <p class="pnote">Stufen aus deiner active365-App vom 26.12.2026, Nachweise laut <a href="https://css-active365.freshdesk.com/en/support/solutions/articles/79000130010-how-can-i-collect-activepoints-" target="_blank" rel="noopener">CSS-Hilfeseite</a>. Es zählt, was in der active365-App steht.</p>`;
}
function zeigBrunnen(){ zeig(kopf("⛲ Brunnen", "active365") + brunnenHtml(), "brunnen", "#3fa9ff"); }
// Nach einer Änderung: im Fenster neu zeigen. Kam der Klick aus dem Bereich auf der Seite, schließt sich nur das Hilfsfenster (die Seite zeichnet sich beim Speichern neu)
const brNeu = () => { if (ort === "seite") { if (istOffen()) zu(); } else zeigBrunnen(); }, bankNeu = () => { if (ort === "seite") { if (istOffen()) zu(); } else zeigBank(); };
const brunnenPunkte = () => { const D = X.D, mo = montag(X.today), T = Array.from({length: 7}, (_, i) => addDays(mo, i)); return SERIE[T.filter(d => X.hasLog(EINHEIT, d)).length] + T.filter(d => ((D.body || {}).steps || []).some(s => s.d === d && s.steps >= 7500)).length * SCHRITTP + Object.values(brunnenWoche(mo)).reduce((s, w) => s + w.p, 0); };
// Bereiche auf der Seite. zwang = auch dann neu zeichnen, wenn gerade ein Feld darin den Fokus hat
export function seite(zwang){
  if (!X || !X.state.extra) return;
  const mal = (sel, info, html, txt) => { const el = $(sel); if (!el) return; if ($(info)) $(info).textContent = txt; if (!zwang && el.contains(document.activeElement) && /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) return; el.innerHTML = html.replace('id="cssF"', 'id="cssFs"').replace('id="cssP"', 'id="cssPs"'); };
  mal("#brunBody", "#brunInfo", brunnenHtml(), `diese Woche ${brunnenPunkte()} activePoints`);
  mal("#bankBody", "#bankInfo", bankHtml(), mName(X.today.slice(0, 7)));
}
// Trainings und Meditationen dieser Woche, die schon im Log stehen, aber noch nicht im Brunnen
const VOR = [["t", r => r.type === "Training" || r.type === "Dehnen" || /training|sport|dehnen|joggen|laufen|yoga|beckenboden/i.test(r.a)], ["a", r => /meditation|achtsam|atem/i.test(r.a)]];
function vorschlaege(mo){ const da = new Set(X.D.css.e.map(e => e.ref).filter(Boolean)); return X.state.extra.log.filter(r => r.id && r.d >= mo && r.d <= X.today && !da.has(r.id)).map(r => { const v = VOR.find(([, f]) => f(r)); return v && {k: v[0], id: r.id, a: r.a, d: r.d}; }).filter(Boolean).slice(-4).reverse(); }
function cssPlus(k, min, was, d = X.today, ref){
  const D = X.D, x = EXTRA[k], n = x ? x[0] : CSSB[k].n, snap = JSON.stringify(D), davor = x ? 0 : brunnenWoche(montag(d))[k].p, neu = !X.hasLog(EINHEIT, d);
  D.css.e = [...D.css.e, x ? {id: X.uid(), d, k, ap: x[2], was: was || ""} : {id: X.uid(), d, k, min, was: was || "", ...(ref ? {ref} : {})}].slice(-1500); if (neu) D.log.push({id: X.uid(), d, a: EINHEIT, n: 1, note: was || n});
  const dazu = x ? x[2] : brunnenWoche(montag(d))[k].p - davor; X.save(null, neu ? 5 : 0); X.offerUndo(dazu ? `${n}: +${dazu} activePoints` : `${min} ${n} eingetragen`, snap); brNeu();
}
function zeigCssFrei(v){
  const [k, ref] = v.split(":"), q = ref && X.D.log.find(l => l.id === ref) || {a: "", d: X.today}, b = CSSB[k]; zeig(kopf(`${b.ic} ${b.n}`, "eintragen") + `<form id="cssE" data-k="${k}" data-ref="${X.esc(ref || "")}"><label class="dll">Was hast du gemacht?<input class="in" id="ceW" maxlength="60" placeholder="${b.was}" value="${X.esc(q.a)}"></label><label class="dll">Punkte, wie die App sie anzeigt<input class="in" id="ceM" type="number" min="1" max="600" step="1" inputmode="numeric" required></label><label class="dll">Tag<input class="in" id="ceD" type="date" max="${X.today}" value="${q.d}" required></label><div class="dlb"><button class="btn main" type="submit">Eintragen</button><button type="button" class="btn" data-do="brzur">Zurück</button></div></form>`, "brunnen", b.c); setTimeout(() => { const el = $(ref ? "#ceM" : "#ceW"); if (el) el.focus(); }, 60);
}

// ---------- Bank: Fixkosten, Alltag mit Budget, Konsum und feste Spar-Regeln (Rechenteil in geld.js). Keine Kontostände (Ramsis 26.12.2026) ----------
const mName = m => `${MON[+m.slice(5) - 1]} ${m.slice(0, 4)}`;
function bankHtml(){
  const D = X.D, B = D.bank, ex = X.state.extra, L = lage(B, ex.spend, X.today), ch = X.state.ch, g = k => (X.find(ch, k) || [])[1] || "–", leer = !B.fix.length && !B.ein.length, H = L.kurs ? hebel(B, ex.spend, X.today) : [], soll = L.tag / L.n * 100;
  const euroDa = ex.spend.some(s => s.chf == null), kein = !L.kurs && (euroDa || leer), teile = L.ein ? [["Fixkosten", L.fixS, "#5aa9ff"], ["Alltag", L.bud, "#4ad0a0"], [L.frei >= 0 ? "Frei" : "Lücke", Math.abs(L.frei), L.frei >= 0 ? "#ffd166" : "#ff6b6b"]] : [], ges = Math.max(L.ein, L.fixS + L.bud) || 1;
  const kons = [...new Set([...Object.keys(L.M[L.m0]), ...L.voll.flatMap(k => Object.keys(L.M[k]))])].filter(c => !ALLTAG.includes(c)).map(c => [c, L.M[L.m0][c] || 0, L.schnitt(c)]).filter(x => x[1] || x[2]).sort((a, b) => b[1] - a[1]).slice(0, 7), kmax = Math.max(1, ...kons.flatMap(x => [x[1], x[2] || 0]));
  const grp = FIXG.map(([n, ic]) => [n, ic, L.fix.filter(x => x.g === n).sort((a, b) => proMonat(b, L.kurs) - proMonat(a, L.kurs))]).filter(x => x[2].length), schritte = ex.log.filter(r => /^(Spar-|Budget-Check|Finanzen gelernt)/.test(r.a));
  return (kein ? `<div class="bhin"><b>Einmal einrichten</b><p>Füg deinen Block mit Kurs, Einnahmen und Fixkosten ein. Danach rechnet die Bank alles auf den Monat um.</p><div class="dlb"><button type="button" class="btn main" data-do="bein">Block einfügen</button><button type="button" class="btn" data-do="bpl">Von Hand eintragen</button></div></div>` : "") + (kein && leer ? "" : `<div class="bsp"><div>
    ${L.ein ? `<div class="bfl"><div class="bba" role="img" aria-label="${teile.map(([n, v]) => `${n} ${CHF(v)}`).join(", ")}">${teile.map(([, v, c]) => `<i style="width:${v / ges * 100}%;background:${c}"></i>`).join("")}</div><div class="bbl">${[["Einnahmen", L.ein, "#cfe6ff"], ...teile].map(([n, v, c]) => `<div><i style="background:${c}"></i><small>${n}</small><b>${n === "Lücke" ? "-" : ""}${CHF(v)}</b></div>`).join("")}</div><p class="pnote">${L.frei >= 0 ? "„Frei“ ist für Konsum und Sparen zusammen." : "So viel fehlt im Monat, bevor Konsum dazukommt."}</p></div>` : `<p class="pnote">Trag deine Einnahmen ein, dann siehst du, was im Monat frei bleibt.</p>`}
    ${H.length ? `<h3>Wenn es mein Geld wäre</h3><div class="bhe">${H.slice(0, 4).map(h => `<div class="${h.warn ? "warn" : ""}"><span>${h.ic}</span><div><b>${X.esc(h.t)}</b><p>${X.esc(h.txt)}</p></div></div>`).join("")}</div>` : ""}
    <h3>Alltag <small class="dimm">${CHF(L.alltag)}${L.bud ? ` von ${CHF(L.bud)}` : ""}</small></h3><div class="bal">${ALLTAG.filter(c => B.bud[c] || L.M[L.m0][c]).map(c => { const v = L.M[L.m0][c] || 0, b = +B.bud[c] || 0, zu_ = b && v > b, eng = b && !zu_ && v / b * 100 > soll + 12; return `<div class="${zu_ ? "zu" : eng ? "eng" : ""}"><span>${c}</span><b>${b ? `${CHF(v).replace(" CHF", "")} / ${CHF(b)}` : CHF(v)}</b><div><i style="width:${b ? Math.min(100, v / b * 100) : 0}%"></i>${b ? `<em style="left:${soll}%"></em>` : ""}</div></div>`; }).join("") || `<p class="pnote">Noch keine Budgets. Essen, Haushalt und Mobilität kosten kein Gold, sie haben hier ihr eigenes Budget.</p>`}</div>${L.bud ? `<p class="pnote">Der Strich zeigt, wo du heute im Monat stehst.</p>` : ""}
    <h3>Konsum <small class="dimm">${CHF(L.konsum)} · Gold übrig: ${X.esc(g("Restgold"))}</small></h3>${kons.length ? `<div class="bkat">${kons.map(([c, v, s]) => `<div><span>${X.esc(c)}</span><div><i style="width:${v / kmax * 100}%"></i>${s != null ? `<i class="v" style="width:${s / kmax * 100}%"></i>` : ""}</div><b>${CHF(v)}</b></div>`).join("")}</div>${L.voll.length ? `<p class="pnote">Hell: dieser Monat, dunkel: Schnitt der Vormonate.</p>` : ""}` : `<p class="pnote">Diesen Monat noch kein Konsum. Stark.</p>`}
    </div><div><h3>Fixkosten <small class="dimm">${CHF(L.fixS)} im Monat, ${CHF(L.fixS * 12)} im Jahr</small></h3>${grp.map(([n, ic, F_]) => `<div class="bfx"><h4>${ic} ${n}<b>${CHF(F_.reduce((s, x) => s + proMonat(x, L.kurs), 0))}</b></h4>${F_.map(x => `<button type="button" data-do="bfix" data-v="${X.esc(x.id)}"><span>${X.esc(x.n)}${x.ok ? ` <i title="Brauche ich so">📌</i>` : ""}<small>${zahl2(x.amt)} ${x.cur === "EUR" ? "€" : "CHF"} ${RH[x.r][0]}${x.ende ? `, endet ${deOf(x.ende)}` : ""}</small></span><b>${CHF2(proMonat(x, L.kurs))}</b></button>`).join("")}</div>`).join("") || `<p class="pnote">Noch keine Fixkosten eingetragen.</p>`}
    <div class="dlb"><button type="button" class="btn" data-do="bfix" data-v="">+ Fixkosten</button><button type="button" class="btn" data-do="bpl">Einnahmen und Budgets</button></div>
    <h3>Ausgaben je Monat</h3>${balken(L.ms.map(k => ({k, p: Math.round(Object.values(L.M[k]).reduce((s, v) => s + v, 0))})), "in CHF, Alltag und Konsum zusammen, ohne Fixkosten")}
    </div></div><div class="dlb"><button type="button" class="btn main" data-do="ausgabe">Ausgabe eintragen</button>${geldHeute() ? "" : `<button type="button" class="btn" data-do="nichts">Heute nichts ausgegeben</button>`}<button type="button" class="btn" data-do="bkop">Für den Finanz-Chat kopieren</button><button type="button" class="btn" data-do="check">Budget-Check gemacht</button></div>
    <p class="pnote">Spar- und Finanzschritte in diesem Jahr: ${schritte.filter(r => r.d.startsWith(L.m0.slice(0, 4))).length}, jeder baut die Bank aus. Monate im Budget: ${X.esc(String(g("Serie: Monate im Budget")))}. Die Hinweise folgen festen Regeln, sie sind keine Finanzberatung. <button type="button" class="tlk" data-do="bein">Block einfügen</button></p>`);
}
function zeigBank(){ zeig(kopf("🏦 Bank", mName(X.today.slice(0, 7))) + bankHtml(), "bank", "#ffd166"); }
const zahl2 = v => (Number(v) || 0).toLocaleString("de-DE", {minimumFractionDigits: Number.isInteger(+v) ? 0 : 2, maximumFractionDigits: 2});
const komma = v => { let z = String(v || "").trim().replace(/['’\s]/g, ""); if (/,/.test(z)) z = z.replace(/\./g, "").replace(",", "."); return parseFloat(z); };
const curSel = (id, c) => `<select class="in" id="${id}" aria-label="Währung"><option value="CHF"${c !== "EUR" ? " selected" : ""}>CHF</option><option value="EUR"${c === "EUR" ? " selected" : ""}>€</option></select>`;
function zeigFix(id, ein){ // ein = Einnahme statt Fixkosten
  const B = X.D.bank, x = (ein ? B.ein : B.fix).find(y => y.id === id) || {n: "", amt: "", cur: ein ? "EUR" : "CHF", r: "m", g: "Sonstiges", ende: ""};
  zeig(kopf(ein ? "💶 Einnahme" : "📌 Fixkosten", x.n ? "bearbeiten" : "neu") + `<form id="bfF" data-id="${X.esc(x.id || "")}" data-ein="${ein ? 1 : ""}"><label class="dll">Name<input class="in" id="bfN" maxlength="60" required value="${X.esc(x.n)}"></label><label class="dll">Betrag<span class="zwei"><input class="in" id="bfA" inputmode="decimal" required value="${x.amt === "" ? "" : zahl2(x.amt)}">${curSel("bfC", x.cur)}</span></label><label class="dll">Wie oft?<select class="in" id="bfR">${Object.entries(RH).map(([k, v]) => `<option value="${k}"${k === x.r ? " selected" : ""}>${v[0]}</option>`).join("")}</select></label>
    ${ein ? "" : `<label class="dll">Bereich<select class="in" id="bfG">${FIXG.map(([n]) => `<option${n === x.g ? " selected" : ""}>${n}</option>`).join("")}</select></label>`}<label class="dll">Endet am (leer lassen, wenn offen)<input class="in" id="bfE" type="date" value="${X.esc(x.ende || "")}"></label>
    ${ein ? "" : `<label class="abm"><input type="checkbox" id="bfO"${x.ok ? " checked" : ""}><span><b>Brauche ich so</b><small>Dann gibt es dazu keine Spar-Hinweise</small></span></label>`}
    <div class="dlb"><button class="btn main" type="submit">Speichern</button>${x.id ? `<button type="button" class="btn" data-do="bweg" data-v="${X.esc(x.id)}">Löschen</button>` : ""}<button type="button" class="btn" data-do="bzur">Zurück</button></div></form>`, "bank", "#ffd166");
}
function zeigPlan(){
  const B = X.D.bank;
  zeig(kopf("🏦 Einnahmen und Budgets") + `<h3>Einnahmen</h3><div class="bfx">${B.ein.map(x => `<button type="button" data-do="bein1" data-v="${X.esc(x.id)}"><span>${X.esc(x.n)}<small>${RH[x.r][0]}</small></span><b>${zahl2(x.amt)} ${x.cur === "EUR" ? "€" : "CHF"}</b></button>`).join("") || `<p class="pnote">Noch keine eingetragen.</p>`}</div><div class="dlb"><button type="button" class="btn" data-do="bein1" data-v="">+ Einnahme</button></div>
    <form id="bpF"><label class="dll">Kurs: 1 Euro ist so viel CHF<input class="in" id="bpK" inputmode="decimal" value="${B.kurs ? String(B.kurs).replace(".", ",") : ""}" placeholder="vom Kontoauszug"></label><h3>Budgets im Monat <small class="dimm">in CHF</small></h3>${ALLTAG.map((c, i) => `<label class="dll zeile">${c}<input class="in" id="bpB${i}" inputmode="decimal" value="${B.bud[c] ? zahl2(B.bud[c]) : ""}" placeholder="–"></label>`).join("")}<div class="dlb"><button class="btn main" type="submit">Speichern</button><button type="button" class="btn" data-do="bzur">Zurück</button></div></form>`, "bank", "#ffd166");
}
function zeigEin(){ zeig(kopf("🏦 Block einfügen") + `<form id="beF"><p class="pnote">Eine Zeile je Posten, zum Beispiel „Fix: Miete; Betrag CHF; monatlich; Wohnen“. Zeilen aus Excel gehen auch. Gleiche Namen werden aktualisiert, nichts wird gelöscht.</p><textarea class="in" id="beT" rows="11" placeholder="Hier einfügen" aria-label="Block"></textarea><div class="dlb"><button class="btn main" type="submit">Übernehmen</button><button type="button" class="btn" data-do="bzur">Zurück</button></div></form>`, "bank", "#ffd166"); }
function bankUebernehmen(){
  const E = einlesen($("#beT").value), D = X.D, B = D.bank, snap = JSON.stringify(D), n = E.fix.length + E.ein.length + Object.keys(E.bud).length + (E.kurs ? 1 : 0);
  if (!n) { X.toast("Ich konnte keine Zeile lesen."); return; }
  const rein = (L, N) => { const Z = L.slice(); N.forEach(x => { const i = Z.findIndex(y => y.n.toLowerCase() === x.n.toLowerCase()); if (i < 0) Z.push({id: X.uid(), ...x}); else Z[i] = {...Z[i], ...x}; }); return Z; };
  B.fix = rein(B.fix, E.fix); B.ein = rein(B.ein, E.ein); B.bud = {...B.bud, ...E.bud}; if (E.kurs) B.kurs = E.kurs;
  X.save(null); X.offerUndo(`${n} Zeilen übernommen${E.unklar.length ? `, ${E.unklar.length} nicht lesbar: ${E.unklar[0].slice(0, 30)}` : ""}`, snap); bankNeu();
}
export async function kopiere(t, wohin){ try { await navigator.clipboard.writeText(t); X.toast("Kopiert. Jetzt im " + wohin + " einfügen."); } catch(e) { const a = document.createElement("textarea"); a.className = "in wide"; a.rows = 8; a.value = t; a.readOnly = true; (istOffen() ? $("#dlgB") : $("#bankBody") || $("#dlgB")).append(a); a.focus(); a.select(); X.toast("Bitte von Hand kopieren."); } }
// Hinschauen zählt: höchstens einmal am Tag, mit oder ohne Ausgabe gleich viel (Ramsis 26.12.2026)
export const GELDLOG = "Ausgaben eingetragen";
export const geldHeute = () => X.D.log.some(l => l.a === GELDLOG && l.d === X.today);
export function geldLog(note){ if (geldHeute()) return 0; X.D.log.push({id: X.uid(), d: X.today, a: GELDLOG, n: 1, note: note || ""}); return 5; }
export function nichts(){ const snap = JSON.stringify(X.D), xp = geldLog("nichts ausgegeben"); if (!xp) return; X.save(null, xp); X.offerUndo("Heute nichts ausgegeben. Notiert.", snap); }
// Direkt nach dem Eintragen einer Ausgabe: ein Satz unter dem Formular
export function nachAusgabe(s){ const el = $("#spTipp"); if (!el) return; const B = X.D.bank, t = B.kurs || s.chf != null ? sofort(B, X.D.spend, X.today, s, (X.find(X.state.ch, "Restgold") || [])[1]) : ""; el.hidden = !t; el.innerHTML = t ? `<span>💡</span><p>${X.esc(t)} <button type="button" class="tlk" data-alltag="bank:">Bank öffnen</button></p>` : ""; }

// ---------- Bedienung ----------
const OEFFNEN = {attr: zeigAttr, skill: zeigSkill, neu: zeigNeu, ueben, abend: zeigAbend, tb: zeigTagebuch, stolz: zeigStolz, woche: v => zeigRueckblick("woche", v), monat: v => zeigRueckblick("monat", v), brunnen: zeigBrunnen, bank: zeigBank};
export const fenster = OEFFNEN;
let mehrKlick = () => false; // weitere Fenster (dorfui.js) nutzen dasselbe Fenster
export const erweitere = (auf, klickF) => { Object.assign(OEFFNEN, auf); mehrKlick = klickF; };
function klick(e){
  if (e.target.id === "dlg" || e.target.closest("[data-zu]")) { zu(); return; }
  const b = e.target.closest("[data-do]"); if (!b) return; const v = b.dataset.v, D = X.D;
  if (mehrKlick(b, v)) return;
  if (b.dataset.do === "ueben") { zu(); ueben(v); }
  else if (b.dataset.do === "tbm") zeigTagebuch(v);
  else if (b.dataset.do === "rb") zeigRueckblick(v); else if (b.dataset.do === "rbz") zeigRueckblick(rbArt, v); else if (b.dataset.do === "rbk") rbKopieren();
  else if (b.dataset.do === "cssplus") { const [k, n] = v.split(":"); cssPlus(k, +n); }
  else if (b.dataset.do === "cssfrei") zeigCssFrei(v); else if (b.dataset.do === "cssx") cssPlus(v); else if (b.dataset.do === "brzur") brNeu();
  else if (b.dataset.do === "cssweg") { const snap = JSON.stringify(D); D.css.e = D.css.e.filter(e => e.id !== v); X.save(null); X.offerUndo("Eintrag gelöscht", snap); brNeu(); }
  else if (b.dataset.do === "nichts") { nichts(); bankNeu(); }
  else if (b.dataset.do === "bfix") zeigFix(v); else if (b.dataset.do === "bein1") zeigFix(v, true); else if (b.dataset.do === "bpl") zeigPlan(); else if (b.dataset.do === "bein") zeigEin(); else if (b.dataset.do === "bzur") bankNeu();
  else if (b.dataset.do === "bweg") { const snap = JSON.stringify(D); D.bank.fix = D.bank.fix.filter(x => x.id !== v); D.bank.ein = D.bank.ein.filter(x => x.id !== v); X.save(null); X.offerUndo("Posten gelöscht", snap); bankNeu(); }
  else if (b.dataset.do === "bkop") kopiere(textFinanz(D.bank, X.state.extra.spend, X.today, mName(X.today.slice(0, 7))), "Finanz-Chat");
  else if (b.dataset.do === "nach") { if (D.css.nach[v]) delete D.css.nach[v]; else D.css.nach[v] = X.today; X.save(null); brNeu(); }
  else if (b.dataset.do === "check") { zu(); X.addLog("Budget-Check gemacht", X.today, 1, ""); }
  else if (b.dataset.do === "ausgabe") { zu(); const f = $("#spendForm"); if (f) { f.scrollIntoView({behavior: "smooth", block: "center"}); setTimeout(() => $("#sAmt").focus(), 500); } }
  else if (b.dataset.do === "skweg") { const s = F.find(x => x.id === v); if (!confirm(`„${s.n}“ entfernen? Deine Einträge und XP bleiben erhalten.`)) return; const snap = JSON.stringify(D); D.skills = skListe().filter(x => x.id !== v); if (!D.skills.length) D.skills = null; zu(); X.save(null); X.offerUndo("Fertigkeit entfernt", snap); }
}
function absenden(e){
  e.preventDefault(); const D = X.D, f = e.target.id;
  if (f === "abF") abendEnde();
  else if (f === "cssF" || f === "cssFs") { const p = parseInt(e.target.querySelector("input").value); if (!(p >= 0)) return; D.css.stand = [...D.css.stand.filter(s => s.d !== X.today), {id: X.uid(), d: X.today, p}].slice(-200); X.save("Punktestand gespeichert"); brNeu(); }
  else if (f === "cssE") { const m = parseInt($("#ceM").value), d = $("#ceD").value || X.today; if (!(m > 0)) return; cssPlus(e.target.dataset.k, m, $("#ceW").value.trim(), d > X.today ? X.today : d, e.target.dataset.ref); }
  else if (f === "beF") bankUebernehmen();
  else if (f === "bfF") { const F_ = e.target, ein = !!F_.dataset.ein, amt = komma($("#bfA").value), n = $("#bfN").value.trim(); if (!n || !(amt >= 0)) { X.toast("Bitte Name und Betrag angeben."); return; } const snap = JSON.stringify(D), x = {id: F_.dataset.id || X.uid(), n, amt, cur: $("#bfC").value, r: $("#bfR").value, ende: $("#bfE").value || ""}; if (!ein) { x.g = $("#bfG").value; x.ok = $("#bfO").checked ? 1 : 0; } const K = ein ? "ein" : "fix"; D.bank[K] = D.bank[K].some(y => y.id === x.id) ? D.bank[K].map(y => y.id === x.id ? x : y) : [...D.bank[K], x]; X.save(null); X.offerUndo(n + " gespeichert", snap); ein ? zeigPlan() : bankNeu(); }
  else if (f === "bpF") { const k = komma($("#bpK").value); if (k && !(k > .3 && k < 3)) { X.toast("Der Kurs sollte zwischen 0,3 und 3 liegen."); return; } const snap = JSON.stringify(D); if (k) D.bank.kurs = k; const b = {}; ALLTAG.forEach((c, i) => { const v = komma($("#bpB" + i).value); if (v > 0) b[c] = v; }); D.bank.bud = b; X.save(null); X.offerUndo("Budgets gespeichert", snap); bankNeu(); }
  else if (f === "rbF") {
    const r = rbDaten(), alt = D.rb[r.key] || {}, neu = Object.fromEntries(["a", "b", "c"].map(k => [k, $("#rb_" + k).value.trim()])); if (!neu.a && !neu.b && !neu.c) { X.toast("Beantworte mindestens eine Frage."); return; }
    const snap = JSON.stringify(D), log = r.W && !alt.at && r.von >= addDays(montag(X.today), -28) && !D.log.some(l => /^Wochenrückblick/.test(l.a) && !/^in der App/.test(l.note || "") && l.d >= addDays(r.von, 4) && l.d <= addDays(r.von, 10)); D.rb[r.key] = {...neu, at: new Date().toISOString()};
    if (log) D.log.push({id: X.uid(), d: X.today, a: "Wochenrückblick (Bosskampf)", n: 1, note: "in der App" + (r.bis <= X.today ? `, Woche ab ${deOf(r.von).slice(0, 6)}` : "")});
    zu(); X.save(null, log ? 50 : 0); X.offerUndo(r.W ? "Wochenrückblick abgeschlossen" : "Monatsrückblick gespeichert", snap);
  }
  else if (f === "stF") { const t = $("#stT").value.trim(); if (!t) return; const d = D.tb[X.today] || {}, snap = JSON.stringify(D); D.tb[X.today] = {...d, s: [...(d.s || []), t]}; zu(); X.save(null); X.offerUndo("Festgehalten. Stark.", snap); }
  else if (f === "skF") {
    const n = $("#skN").value.trim(), wahl = $("#skA").value, u = $("#skU").value.trim(); if (!n) return; if (!wahl && !u) { X.toast("Schreib kurz, was als Übung zählt."); return; }
    if (skListe().some(s => s.n.toLowerCase() === n.toLowerCase())) { X.toast("Diese Fertigkeit gibt es schon."); return; }
    const a = wahl || u; if (!D.actions.some(x => x.name === a)) D.actions.push({name: a, skill: $("#skS").value, type: "Fertigkeit", xp: 10, gold: 0, hint: `Fertigkeit ${n}`, custom: true});
    D.skills = [...skListe(), {id: X.uid(), ic: $("#skI").value.trim() || "✨", n, acts: [a]}]; zu(); X.save(`Neue Fertigkeit: ${n}`);
  }
}
