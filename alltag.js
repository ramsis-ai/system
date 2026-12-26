// Alltag (v106): Attribute und Fertigkeiten, Tagesabschluss mit Tagebuch, Wochen- und Monatsrückblick, Brunnen (active365), Bank-Übersicht.
// Alles läuft in einem gemeinsamen Fenster (#dlg). X = Zugriff auf Daten und Helfer aus app.js.
import { addDays, deOf } from "./engine.js?v=106";
import { zaehle, montag } from "./ruhm.js?v=106";
import { attribute, verlauf, beste, fertigkeiten, skillRang, SKILLS0 } from "./werte.js?v=106";

let X, A = null, F = null, offen = "";
const $ = s => document.querySelector(s), MON = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"];
const zahl = v => String(Math.round(v * 10) / 10).replace(".", ",");
export function start(ctx){
  X = ctx;
  const D = $("#dlg"); D.addEventListener("click", klick); D.addEventListener("submit", absenden);
  D.addEventListener("change", e => { const k = e.target.dataset.css; if (!k) return; const mo = montag(X.today), d = X.D; d.css.w[mo] = {...(d.css.w[mo] || {}), [k]: e.target.checked ? 1 : 0}; X.save(null); zeigBrunnen(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape") zu(); });
  document.addEventListener("click", e => { const t = e.target.closest("[data-alltag]"); if (!t) return; e.preventDefault(); const [k, v] = t.dataset.alltag.split(":"); (OEFFNEN[k] || (() => {}))(v); });
}
function zeig(html, name, farbe){ offen = name; const B = $("#dlgB"); B.style.setProperty("--dc", farbe || "#7fdcff"); B.innerHTML = html; $("#dlg").classList.add("on"); $("#dlg").scrollTop = 0; B.scrollTop = 0; const x = B.querySelector("[data-zu]"); if (x) x.focus({preventScroll: true}); }
export const zu = () => { offen = ""; $("#dlg").classList.remove("on"); };
export const istOffen = () => $("#dlg").classList.contains("on");
const kopf = (t, u) => `<div class="dlk"><h2 id="dlgT">${t}${u ? ` <small>${u}</small>` : ""}</h2><button type="button" class="dlx" data-zu aria-label="Schließen">✕</button></div>`;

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
    <div id="skNeu" class="dlz"><input class="in" id="skU" maxlength="50" placeholder="z. B. Cardistry geübt (15 Min)" style="flex:1"><select class="in" id="skS" aria-label="Bereich"><option>Geist</option><option>Körper</option><option>Auftreten</option><option>Disziplin</option></select></div>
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
  const D = X.D, T = X.today, P = D.plans[T], ex = X.state.extra, t = D.tb[T] || {}, rest = P && !P.noPlan && !P.closed ? P.ids.map(id => ex.tasks.find(x => x.id === id)).filter(x => x && !x.done) : [], kcal = ((D.body || {}).food || []).find(f => f.d === T && f.kcal > 0);
  zeig(kopf("🌙 Tagesabschluss", "1 Minute") + `<form id="abF">
    ${rest.length ? `<h3>Noch offen von heute</h3>${rest.map(x => `<div class="abr"><span>${X.esc(x.t)}</span><select class="in" data-pc="${X.esc(x.id)}"><option value="tom">morgen weiter</option><option value="keep">offen lassen</option><option value="del">streichen</option></select></div>`).join("")}` : ""}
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
  zu(); X.save(null, erst ? 10 : 0); X.offerUndo("Tag abgeschlossen. Gute Nacht.", snap);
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
let rbArt = "woche", rbZeit = "";
function zeitwerte(von, bis){ // [von, bis)
  const ex = X.state.extra, D = X.D, h = addDays(X.today, 1), b = bis < h ? bis : h, z = zaehle(ex, von, b, b > X.today ? X.today : b), tage = Object.keys(D.tb).filter(d => d >= von && d < bis), L = tage.map(d => D.tb[d].m).filter(Boolean);
  const ernTage = new Set([...((D.body || {}).food || []).filter(f => f.kcal > 0).map(f => f.d), ...ex.log.filter(r => /^Ernährungsgewohnheit/.test(r.a)).map(r => r.d)].filter(d => d >= von && d < bis)).size;
  return {XP: z.xp, Trainings: z.train, Lernblöcke: z.lern, Auftreten: z.auft, Tagesplanungen: z.plan, Ernährungstage: ernTage, Schrittziele: ex.log.filter(r => r.d >= von && r.d < bis && /^Schrittziel/.test(r.a)).length, "Tage ohne Ausgaben": z.kons, geld: ex.spend.filter(s => s.d >= von && s.d < bis).reduce((s, x) => s + (Number(x.amt) || 0), 0), laune: L.length ? L.reduce((s, x) => s + x, 0) / L.length : 0, stolz: tage.sort().flatMap(d => (D.tb[d].s || []).map(t => [d, t]))};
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
    <p class="pnote">Der Pfeil vergleicht mit ${r.W ? "der Woche" : "dem Monat"} davor. Ausgaben: ${EUR(r.z.geld)}, davor ${EUR(r.v.geld)}.${r.z.laune ? ` Stimmung im Schnitt: ${LAUNE[Math.round(r.z.laune)]} ${LAUNE_T[Math.round(r.z.laune)]}.` : ""}</p>
    ${ziele.length ? `<h3>Jahresziele</h3><ul class="top3">${ziele.map(g => `<li><span>${X.esc(g.ic)} ${X.esc(g.t)}<small class="rbg">${g.text}</small></span><b>${g.ok ? g.joker ? "Joker ✓" : "✓" : r.laeuft ? "läuft" : "–"}</b></li>`).join("")}</ul>` : ""}
    ${klemmt.length ? `<p class="pnote warn">In 3 der letzten 4 Wochen verfehlt: ${klemmt.map(([g, t]) => `${X.esc(g.title)} (${X.esc(t)})`).join(", ")}. Passt das Ziel noch oder braucht es eine Anpassung?</p>` : ""}
    ${woo && woo.top.length ? `<p class="pnote">Häufigstes Hindernis in deinen Sessions: ${X.esc(woo.top[0][0])}${woo.came ? `, der Plan half ${woo.helped} von ${woo.came} Mal` : ""}.</p>` : ""}
    ${r.z.stolz.length ? `<h3>Darauf warst du stolz</h3><ul class="tbl kl">${r.z.stolz.slice(-6).map(([d, t]) => `<li><span class="tbd"><small>${deOf(d).slice(0, 6)}</small></span><div><p>✨ ${X.esc(t)}</p></div></li>`).join("")}</ul>` : ""}
    <form id="rbF">${FRAGE[rbArt].map(([k, q]) => `<label class="dll">${q}<textarea class="in" id="rb_${k}" rows="2" maxlength="600">${X.esc(a[k] || "")}</textarea></label>`).join("")}
    <div class="dlb"><button class="btn main" type="submit">${a.at ? "Speichern" : "Rückblick abschließen"}</button><button type="button" class="btn" data-do="rbk">Für den Planungs-Chat kopieren</button></div></form>`, "rb");
}
function rbText(){
  const r = rbDaten(), g = k => ($("#rb_" + k) || {}).value || "", ziele = r.W ? X.zielWoche(r.von) : [];
  return [`${r.W ? "Wochenrückblick" : "Monatsrückblick"} ${r.titel}${r.laeuft ? " (läuft noch)" : ""}`, RBZ.map(k => `${k}: ${zahl(r.z[k])} (davor ${zahl(r.v[k])})`).join("\n"), `Ausgaben: ${EUR(r.z.geld)} (davor ${EUR(r.v.geld)})`, r.z.laune ? `Stimmung im Schnitt: ${zahl(r.z.laune)} von 5` : "", ziele.length ? "Jahresziele:\n" + ziele.map(z => `- ${z.t}: ${z.ok ? z.joker ? "geschafft (Joker)" : "geschafft" : "nicht geschafft"} (${z.text})`).join("\n") : "", r.W ? X.woRevText(X.woWeek(r.von)) : "", r.z.stolz.length ? "Stolz auf:\n" + r.z.stolz.map(([d, t]) => `- ${deOf(d).slice(0, 6)} ${t}`).join("\n") : "", ...FRAGE[rbArt].map(([k, q]) => g(k) ? `${q}\n${g(k)}` : ""), "Bitte hilf mir, daraus die nächste Woche zu planen."].filter(Boolean).join("\n\n");
}
async function rbKopieren(){
  const t = rbText(); try { await navigator.clipboard.writeText(t); X.toast("Kopiert. Jetzt im Planungs-Chat einfügen."); }
  catch(e) { const a = document.createElement("textarea"); a.className = "in wide"; a.rows = 8; a.value = t; a.readOnly = true; $("#rbF").append(a); a.focus(); a.select(); X.toast("Bitte von Hand kopieren."); }
}

// ---------- Brunnen: active365 der CSS. Punkte laut CSS-Hilfeseite (gelesen 26.12.2026), 10 Punkte = 1 Franken, höchstens 4.000 im Jahr. D.css = {stand: [{id, d, p}], w: {Montag: {t, a, k}}, nach: {"2027-Q1-sport": Datum}} ----------
const CSSP = {serie: [0, 1, 2, 4, 6, 9, 12, 16], schritt: 2, t: ["Training", 300, 12, 150], a: ["Achtsamkeit", 90, 7, 40], k: ["Wissen", 20, 5, 10]}, EINHEIT = "active365-Einheit";
const NACH = [["sport", "Sportverein oder Fitness", 80, 4], ["check", "Gesundheitscheck", 20, 2], ["vor", "Vorsorge", 20, 2], ["sozial", "Soziales Engagement", 20, 2]];
function zeigBrunnen(){
  const D = X.D, C = D.css, mo = montag(X.today), T = Array.from({length: 7}, (_, i) => addDays(mo, i)), ein = T.map(d => X.hasLog(EINHEIT, d)), st = T.map(d => ((D.body || {}).steps || []).some(s => s.d === d && s.steps >= 7500)), w = C.w[mo] || {}, n = ein.filter(Boolean).length;
  const pkt = CSSP.serie[n] + st.filter(Boolean).length * CSSP.schritt + ["t", "a", "k"].reduce((s, k) => s + (w[k] ? CSSP[k][2] + 2 : 0), 0), S = [...C.stand].sort((a, b) => a.d < b.d ? -1 : 1), jetzt = S[S.length - 1], J = X.today.slice(0, 4), m = +X.today.slice(5, 7), punkte = (L, name) => `<div class="cw"><span>${name}</span><div>${L}</div></div>`;
  const tage = (L, was) => T.map((d, i) => `<i class="${L[i] ? "ja" : ""}${d === X.today ? " jetzt" : ""}" title="${deOf(d).slice(0, 6)} ${was}${L[i] ? " ✓" : ""}">${"MDMDFSS"[i]}</i>`).join("");
  zeig(kopf("⛲ Brunnen", "active365") + `<div class="cst"><div><small>Dein Punktestand</small><b>${jetzt ? zahl(jetzt.p) : "–"}</b><span>${jetzt ? `= ${zahl(jetzt.p / 10)} CHF · Stand ${deOf(jetzt.d).slice(0, 6)}` : "noch nicht eingetragen"}</span></div><form id="cssF" class="dlz"><input class="in" id="cssP" type="number" min="0" max="20000" step="1" inputmode="numeric" placeholder="Punkte aus der App" aria-label="Punktestand aus der active365-App"><button class="btn" type="submit">Eintragen</button></form></div>
    ${jetzt ? `<p class="pnote">${jetzt.p >= 300 ? "Ab 300 Punkten kannst du dir laut CSS Geld auszahlen lassen: Das geht jetzt." : `Auszahlen geht laut CSS ab 300 Punkten, es fehlen noch ${300 - jetzt.p}.`}</p>` : ""}
    <h3>Diese Woche <small class="dimm">rund ${pkt} von 60 Punkten</small></h3>${punkte(tage(ein, "Einheit"), "Tägliche Einheit")}${punkte(tage(st, "7.500 Schritte"), "7.500 Schritte")}
    <div class="cwz">${["t", "a", "k"].map(k => `<label class="abm"><input type="checkbox" data-css="${k}"${w[k] ? " checked" : ""}><span><b>${CSSP[k][0]}: ${CSSP[k][1]} Min in der Woche</b><small>${CSSP[k][2]} Punkte, dazu 2 fürs Wochenziel (${CSSP[k][3]} Min)</small></span></label>`).join("")}</div>
    <div class="dlb"><button type="button" class="btn main" data-do="einheit"${X.hasLog(EINHEIT, X.today) ? " disabled" : ""}>${X.hasLog(EINHEIT, X.today) ? "Heute erledigt ✓" : "Einheit von heute eintragen"}</button></div>
    <h3>Nachweise ${J} <small class="dimm">bis zu 440 Punkte = 44 CHF</small></h3><div class="cna">${NACH.map(([k, t, p, x]) => `<div><span>${t}<small>${p} Punkte je ${x === 4 ? "Quartal" : "Halbjahr"}</small></span><div>${Array.from({length: x}, (_, i) => { const id = `${J}-${x === 4 ? "Q" : "H"}${i + 1}-${k}`, da = C.nach[id], teil = Math.floor((m - 1) / (12 / x)); return `<button type="button" class="${da ? "ja" : i < teil ? "alt" : i === teil ? "jetzt" : ""}" data-do="nach" data-v="${id}" aria-pressed="${!!da}">${x === 4 ? "Q" : "H"}${i + 1}</button>`; }).join("")}</div></div>`).join("")}</div>
    <p class="pnote">Punkte laut <a href="https://css-active365.freshdesk.com/en/support/solutions/articles/79000130010-how-can-i-collect-activepoints-" target="_blank" rel="noopener">CSS-Hilfeseite</a>, die Regeln können sich ändern. Es zählt, was in deiner active365-App steht. Einzahlen kommt automatisch: Jede Einheit baut den Brunnen aus.</p>`, "brunnen", "#3fa9ff");
}

// ---------- Bank: nur Übersicht aus dem, was schon in der App steht. Keine Kontostände (Ramsis 26.12.2026) ----------
function zeigBank(){
  const ex = X.state.extra, ch = X.state.ch, g = k => (X.find(ch, k) || [])[1] || "–", m0 = X.today.slice(0, 7), vm = voriger(m0), im = m => ex.spend.filter(s => s.d.startsWith(m)), sum = L => L.reduce((s, x) => s + (Number(x.amt) || 0), 0), kat = L => L.reduce((o, x) => { o[x.cat] = (o[x.cat] || 0) + (Number(x.amt) || 0); return o; }, {});
  const A = kat(im(m0)), B = kat(im(vm)), K = [...new Set([...Object.keys(A), ...Object.keys(B)])].sort((a, b) => (A[b] || 0) - (A[a] || 0)).slice(0, 7), max = Math.max(1, ...K.flatMap(k => [A[k] || 0, B[k] || 0])), schritte = ex.log.filter(r => /^(Spar-|Budget-Check|Finanzen gelernt)/.test(r.a)), M = []; let m = m0; for (let i = 0; i < 6; i++) { M.unshift({k: m, p: Math.round(sum(im(m)))}); m = voriger(m); }
  zeig(kopf("🏦 Bank", `${MON[+m0.slice(5) - 1]} ${m0.slice(0, 4)}`) + `<div class="rbz bk"><div><span>🪙</span><b>${X.esc(g("Verdient (max. Obergrenze)"))}</b><small>Verdientes Gold</small></div><div><span>🧾</span><b>${EUR(sum(im(m0)))}</b><small>Ausgegeben</small></div><div><span>💰</span><b>${X.esc(g("Restgold"))}</b><small>Noch übrig</small></div><div><span>📅</span><b>${X.esc(String(g("Serie: Monate im Budget")))}</b><small>Monate im Budget</small></div></div>
    <h3>Ausgaben je Monat</h3>${balken(M, "in Euro, aus deiner Ausgabenliste")}
    ${K.length ? `<h3>Wofür? <small class="dimm">hell: ${MON[+m0.slice(5) - 1]}, dunkel: ${MON[+vm.slice(5) - 1]}</small></h3><div class="bkat">${K.map(k => `<div><span>${X.esc(k)}</span><div><i style="width:${(A[k] || 0) / max * 100}%"></i><i class="v" style="width:${(B[k] || 0) / max * 100}%"></i></div><b>${EUR(A[k] || 0)}</b></div>`).join("")}</div>` : `<p class="pnote">Noch keine Ausgaben eingetragen.</p>`}
    <h3>Vermögen aufbauen</h3><p>${schritte.filter(r => r.d.startsWith(m0)).length} Schritte in diesem Monat, ${schritte.filter(r => r.d.startsWith(m0.slice(0, 4))).length} in diesem Jahr. Jeder Schritt baut die Bank aus.</p>
    <div class="dlb"><button type="button" class="btn main" data-do="check">Budget-Check gemacht</button><button type="button" class="btn" data-do="ausgabe">Ausgabe eintragen</button></div>
    <p class="pnote">Kontostände, Abos und Fixkosten bleiben in deiner Excel-Datei, damit nichts doppelt gepflegt wird.</p>`, "bank", "#ffd166");
}

// ---------- Bedienung ----------
const OEFFNEN = {attr: zeigAttr, skill: zeigSkill, neu: zeigNeu, ueben, abend: zeigAbend, tb: zeigTagebuch, stolz: zeigStolz, woche: v => zeigRueckblick("woche", v), monat: v => zeigRueckblick("monat", v), brunnen: zeigBrunnen, bank: zeigBank};
export const fenster = OEFFNEN;
function klick(e){
  if (e.target.id === "dlg" || e.target.closest("[data-zu]")) { zu(); return; }
  const b = e.target.closest("[data-do]"); if (!b) return; const v = b.dataset.v, D = X.D;
  if (b.dataset.do === "ueben") { zu(); ueben(v); }
  else if (b.dataset.do === "tbm") zeigTagebuch(v);
  else if (b.dataset.do === "rb") zeigRueckblick(v); else if (b.dataset.do === "rbz") zeigRueckblick(rbArt, v); else if (b.dataset.do === "rbk") rbKopieren();
  else if (b.dataset.do === "einheit") { X.addLog(EINHEIT, X.today, 1, ""); zeigBrunnen(); }
  else if (b.dataset.do === "nach") { if (D.css.nach[v]) delete D.css.nach[v]; else D.css.nach[v] = X.today; X.save(null); zeigBrunnen(); }
  else if (b.dataset.do === "check") { zu(); X.addLog("Budget-Check gemacht", X.today, 1, ""); }
  else if (b.dataset.do === "ausgabe") { zu(); const f = $("#spendForm"); if (f) { f.scrollIntoView({behavior: "smooth", block: "center"}); setTimeout(() => $("#sAmt").focus(), 500); } }
  else if (b.dataset.do === "skweg") { const s = F.find(x => x.id === v); if (!confirm(`„${s.n}“ entfernen? Deine Einträge und XP bleiben erhalten.`)) return; const snap = JSON.stringify(D); D.skills = skListe().filter(x => x.id !== v); if (!D.skills.length) D.skills = null; zu(); X.save(null); X.offerUndo("Fertigkeit entfernt", snap); }
}
function absenden(e){
  e.preventDefault(); const D = X.D, f = e.target.id;
  if (f === "abF") abendEnde();
  else if (f === "cssF") { const p = parseInt($("#cssP").value); if (!(p >= 0)) return; D.css.stand = [...D.css.stand.filter(s => s.d !== X.today), {id: X.uid(), d: X.today, p}].slice(-200); X.save("Punktestand gespeichert"); zeigBrunnen(); }
  else if (f === "rbF") {
    const r = rbDaten(), alt = D.rb[r.key] || {}, neu = Object.fromEntries(["a", "b", "c"].map(k => [k, $("#rb_" + k).value.trim()])); if (!neu.a && !neu.b && !neu.c) { X.toast("Beantworte mindestens eine Frage."); return; }
    const snap = JSON.stringify(D), log = r.W && !alt.at && !D.log.some(l => /^Wochenrückblick/.test(l.a) && l.d >= addDays(r.von, 4) && l.d <= addDays(r.von, 10)); D.rb[r.key] = {...neu, at: new Date().toISOString()};
    if (log) D.log.push({id: X.uid(), d: X.today, a: "Wochenrückblick (Bosskampf)", n: 1, note: "in der App"});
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
