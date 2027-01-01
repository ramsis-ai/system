// Essen (v142, Wunsch Ramsis 01.01.2027): Tagebuch fürs Essen in der App statt in MyFitnessPal. Foto, bearbeiten, gespeicherte Mahlzeiten, gestern nochmal.
// Alles steht in den Daten des Nutzers (D.ess = {ziel, tage, fav}), nie im Repo. Fotos werden nicht gespeichert, nur die Werte daraus.
// Einzelne Einträge bleiben 90 Tage, die Tagessumme wandert nach D.body.food (app: 1) und zählt dort wie bisher als getrackter Tag. Punkte und Regeln sind unverändert.
// v146 (Ramsis 01.01.2027): vorerst ausgeblendet, Essen bleibt in MyFitnessPal. Auf true stellen holt die Seite in beiden Layouts zurück. Einträge in D.ess bleiben liegen.
export const AN = false;
import * as ki from "./essen-ki.js?v=146";
import { lies, VORLAGE } from "./essen-text.js?v=146";
let X, tag = "", sicht = "tag", mz = "f", such = "", korb = [], neuId = "", foto = "", lage = "", merk = false, mehr = false, lauf = 0;
const $ = s => document.querySelector(s), TAGE = 90;
export const MZ = {f: ["Frühstück", "🥣"], m: ["Mittag", "🍽️"], a: ["Abend", "🌙"], s: ["Snacks", "🍎"]};
export const WERT = {k: ["Kalorien", "kcal", 0], e: ["Eiweiß", "g", 1], c: ["Kohlenhydrate", "g", 1], f: ["Fett", "g", 1], b: ["Ballaststoffe", "g", 1], z: ["Zucker", "g", 1], s: ["Gesättigtes Fett", "g", 1], x: ["Salz", "g", 2]};
const KERN = ["k", "e", "c", "f"], REST = ["b", "z", "s", "x"], ALLE = [...KERN, ...REST];
const zahl = v => { const n = parseFloat(String(v ?? "").replace(",", ".")); return Number.isFinite(n) && n >= 0 ? n : 0; };
const rund = (v, st = 1) => Math.round(v * 10 ** st) / 10 ** st, de = (v, st = 0) => rund(v, st).toLocaleString("de-DE"), feld = v => v === "" || v == null ? "" : String(v).replace(".", ",");
const norm = s => String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").trim();
const plus = (d, n) => { const t = new Date(d + "T12:00:00Z"); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); };
export const summe = L => Object.fromEntries(ALLE.map(w => [w, rund((L || []).reduce((n, i) => n + (+i[w] || 0), 0), WERT[w][2])]));
const E = () => X.D.ess, liste = (d = tag) => E().tage[d] || [], nach = (m, d = tag) => liste(d).filter(i => i.m === m);
// Mahlzeit nach Uhrzeit, nur als Vorschlag
const jetztM = () => { const h = new Date().getHours(); return h < 11 ? "f" : h < 15 ? "m" : h < 17 ? "s" : h < 22 ? "a" : "s"; };

export function start(ctx){
  X = ctx; const B = $("#essB"); $("#essen").hidden = !AN; if (!AN) return;
  B.addEventListener("click", klick); B.addEventListener("input", tippt);
  B.addEventListener("submit", e => { e.preventDefault(); fertig(); });
  B.addEventListener("change", e => { if (e.target.id === "essFoto") { const f = e.target.files[0]; e.target.value = ""; if (f) knips(f); } if (e.target.id === "essMerk") { merk = e.target.checked; zeig(); } });
}
// ---------- Speichern ----------
function buche(d, L, text){
  const snap = JSON.stringify(X.D), D = X.D;
  if (L.length) E().tage[d] = L; else delete E().tage[d];
  const grenze = plus(X.today, -TAGE); Object.keys(E().tage).forEach(k => { if (k < grenze) delete E().tage[k]; });
  const s = summe(L), rest = (D.body.food || []).filter(f => f.d !== d || !L.length && !f.app);
  D.body.food = L.length ? [...rest, {d, kcal: s.k, protein: s.e, carbs: s.c, fat: s.f, app: 1}].sort((a, b) => a.d < b.d ? -1 : 1).slice(-400) : rest;
  X.save(null); if (text) X.offerUndo(text, snap);
}
const kopie = (i, m) => ({...i, id: X.uid(), m: m || i.m});
const sauber = i => { const o = {id: i.id || X.uid(), m: i.m, n: String(i.n || "").trim().slice(0, 80) || "Ohne Namen"}; if (zahl(i.g)) o.g = rund(zahl(i.g)); ALLE.forEach(w => { const v = rund(zahl(i[w]), WERT[w][2]); if (v || w === "k") o[w] = v; }); return o; };
// Zuletzt und oft Gegessenes: gleiche Namen zusammen, die passende Mahlzeit zuerst
export function oft(tage, m, q){
  const M = new Map(); Object.keys(tage).sort().forEach(d => tage[d].forEach(i => { const k = norm(i.n), a = M.get(k) || {n: 0, p: 0}; M.set(k, {i, n: a.n + 1, p: a.p + (i.m === m ? 3 : 1), d}); }));
  const t = norm(q).split(/\s+/).filter(Boolean); return [...M.entries()].filter(([k]) => t.every(s => k.includes(s))).map(([, v]) => v).sort((a, b) => b.p - a.p || (a.d < b.d ? 1 : -1)).map(v => v.i);
}
// ---------- Ansicht ----------
export function seite(){ if (!X || !AN) return; if (!tag || sicht === "tag" && !$("#essB").dataset.hand) tag = X.today; if (sicht === "tag" || !$("#essB").innerHTML) zeig(); }
const tagN = d => d === X.today ? "Heute" : d === plus(X.today, -1) ? "Gestern" : new Date(d + "T12:00:00").toLocaleDateString("de-DE", {weekday: "short", day: "2-digit", month: "2-digit"});
const kurz = i => `${i.g ? de(i.g) + " g · " : ""}${de(i.k)} kcal${i.e ? " · " + de(i.e) + " g Eiweiß" : ""}`;
function balken(w, ist){
  const [n, u] = WERT[w], z = zahl(E().ziel[w]), p = z ? Math.min(100, ist / z * 100) : 0;
  return `<div class="ess-w ess-${w}"><span>${n}</span><b>${de(ist)}${z ? `<small> von ${de(z)} ${u}</small>` : `<small> ${u}</small>`}</b><em><i style="width:${p}%"></i></em></div>`;
}
function tagHtml(){
  const s = summe(liste()), g = plus(tag, -1), z = zahl(E().ziel.k), rest = z - s.k;
  return `<div class="ess-tag"><button type="button" class="btn" data-ess="tag:-1" aria-label="Ein Tag zurück">‹</button><b>${tagN(tag)}</b><button type="button" class="btn" data-ess="tag:1" aria-label="Ein Tag weiter"${tag >= X.today ? " disabled" : ""}>›</button></div>
    <div class="ess-sum"><div class="ess-k"><b>${de(s.k)}</b><span>kcal${z ? ` von ${de(z)}` : ""}</span>${z ? `<small>${rest >= 0 ? `noch ${de(rest)} kcal` : `${de(-rest)} kcal über deinem Richtwert`}</small>` : `<button type="button" class="btn sm" data-ess="ziel">Ziele eintragen</button>`}</div><div class="ess-ws">${["e", "c", "f"].map(w => balken(w, s[w])).join("")}</div></div>
    ${mehr ? `<div class="ess-mehr">${REST.map(w => `<span>${WERT[w][0]}<b>${de(s[w], 1)} g</b></span>`).join("")}</div>` : ""}
    <div class="ess-zl"><button type="button" class="lnk2" data-ess="mehr" aria-expanded="${mehr}">${mehr ? "Weniger Werte" : "Mehr Werte"}</button>${z ? `<button type="button" class="lnk2" data-ess="ziel">Ziele ändern</button>` : ""}</div>
    <div class="ess-los">${quelle()}<button type="button" class="btn" data-ess="neu">＋ Eintragen</button></div>
    ${Object.entries(MZ).map(([m, [n, ic]]) => { const L = nach(m), G = nach(m, g); return `<section class="ess-mz"><header><h3>${ic} ${n}</h3><span>${L.length ? de(summe(L).k) + " kcal" : ""}</span><button type="button" class="btn sm" data-ess="neu:${m}" aria-label="${n}: eintragen">＋</button></header>
      ${L.map(i => `<button type="button" class="ess-i" data-ess="auf:${X.esc(i.id)}"><b>${X.esc(i.n)}</b><small>${kurz(i)}</small></button>`).join("")}
      ${!L.length && G.length ? `<button type="button" class="ess-g" data-ess="gestern:${m}">🔁 Wie ${tag === X.today ? "gestern" : "am Vortag"}: ${X.esc(G.map(i => i.n).join(", "))}<small>${de(summe(G).k)} kcal</small></button>` : ""}
      ${L.length ? `<button type="button" class="lnk2" data-ess="merke:${m}">☆ Als Mahlzeit speichern</button>` : ""}</section>`; }).join("")}
    ${!liste().length && liste(g).length ? `<button type="button" class="btn ess-alles" data-ess="gestern">🔁 Den ganzen Vortag übernehmen</button>` : ""}`;
}
// Ohne eingerichtete Erkennung gibt es keinen Foto-Knopf, das Foto geht dann in den Chat und die Antwort kommt hier herein
const quelle = () => `${ki.bereit ? `<label class="btn main ess-foto">📷 Foto<input type="file" id="essFoto" accept="image/*"></label>` : ""}<button type="button" class="btn${ki.bereit ? "" : " main"}" data-ess="claude">📋 Aus Claude</button>`;
const wahl = () => `<div class="ess-chips" role="group" aria-label="Mahlzeit">${Object.entries(MZ).map(([m, [n]]) => `<button type="button" data-ess="mz:${m}" class="${m === mz ? "on" : ""}" aria-pressed="${m === mz}">${n}</button>`).join("")}</div>`;
const kopf = t => `<div class="ess-kopf"><button type="button" class="btn sm" data-ess="heim">‹ Zurück</button><h3>${t}</h3></div>`;
function trefferHtml(){
  const t = norm(such).split(/\s+/).filter(Boolean), F = E().fav.filter(f => t.every(s => norm(f.n + " " + f.L.map(i => i.n).join(" ")).includes(s))), O = oft(E().tage, mz, such).slice(0, 15);
  return `${F.length ? `<h4>Gespeicherte Mahlzeiten</h4>${F.map(f => `<div class="ess-fav"><button type="button" class="ess-i" data-ess="fav:${X.esc(f.id)}"><b>⭐ ${X.esc(f.n)}</b><small>${f.L.length} ${f.L.length === 1 ? "Teil" : "Teile"} · ${de(summe(f.L).k)} kcal</small></button><button type="button" class="btn sm" data-ess="favweg:${X.esc(f.id)}" aria-label="${X.esc(f.n)} löschen">✕</button></div>`).join("")}` : ""}
    ${O.length ? `<h4>Zuletzt und oft</h4>${O.map(i => `<button type="button" class="ess-i" data-ess="oft:${X.esc(norm(i.n))}"><b>${X.esc(i.n)}</b><small>${kurz(i)}</small></button>`).join("")}` : ""}
    ${!F.length && !O.length ? `<p class="pnote">${such ? "Nichts gefunden." : "Hier sammeln sich deine Sachen von selbst, sobald du etwas einträgst."}</p>` : ""}`;
}
const neuHtml = () => `${kopf("Eintragen")}${wahl()}<div class="ess-los">${quelle()}<button type="button" class="btn" data-ess="leer">✍️ Von Hand</button></div>
  <input class="in ess-q" id="essQ" type="search" placeholder="🔍 Gegessenes und Gespeichertes" aria-label="Suchen" value="${X.esc(such)}" autocomplete="off"><div id="essT">${trefferHtml()}</div>`;
const ein = (i, w, n, v) => `<label>${n}<input class="in" inputmode="decimal" data-ein="${i}:${w}" value="${feld(v)}"></label>`;
function korbHtml(){
  const s = summe(korb.map(sauber));
  return `${kopf(neuId ? "Bearbeiten" : foto ? "Foto prüfen" : lage ? "Werte prüfen" : "Eintragen")}${wahl()}${foto ? `<img class="ess-bild" src="${foto}" alt="Dein Foto">` : ""}${lage ? `<p class="ess-lage" role="status">${X.esc(lage)}</p>` : ""}
    <form id="essF">${korb.map((p, i) => `<fieldset class="ess-p"><div class="ess-pn"><input class="in" data-ein="${i}:n" value="${X.esc(p.n || "")}" placeholder="Was war es?" aria-label="Name" maxlength="80"><button type="button" class="btn sm" data-ess="raus:${i}" aria-label="Entfernen">✕</button></div>
      <div class="ess-pw ess-werte">${ein(i, "g", "Menge in g", p.g)}${KERN.map(w => ein(i, w, w === "c" ? "Kohlenh." : w === "k" ? "kcal" : WERT[w][0], p[w])).join("")}</div>
      <div class="ess-por" role="group" aria-label="Portion">${[["½", .5], ["¾", .75], ["1½", 1.5], ["2×", 2]].map(([t, x]) => `<button type="button" class="btn sm" data-ess="mal:${i}:${x}">${t}</button>`).join("")}</div>
      <details${p.auf ? " open" : ""}><summary>Mehr Werte</summary><div class="ess-pw">${REST.map(w => ein(i, w, WERT[w][0], p[w])).join("")}</div></details></fieldset>`).join("")}
    ${neuId ? "" : `<button type="button" class="btn sm" data-ess="dazu">＋ Noch etwas dazu</button><label class="ess-ml"><input type="checkbox" id="essMerk"${merk ? " checked" : ""}> Als Mahlzeit speichern</label>${merk ? `<input class="in" id="essMN" placeholder="Name der Mahlzeit" aria-label="Name der Mahlzeit" maxlength="60">` : ""}`}
    <div class="ess-ende"><span id="essS">${de(s.k)} kcal · ${de(s.e)} g Eiweiß</span>${neuId ? `<button type="button" class="btn" data-ess="weg">Löschen</button>` : ""}<button type="submit" class="btn main"${korb.length ? "" : " disabled"}>${neuId ? "Speichern" : "Eintragen"}</button></div></form>`;
}
const claudeHtml = () => `${kopf("Aus Claude einfügen")}${wahl()}${lage ? `<p class="ess-lage" role="status">${X.esc(lage)}</p>` : ""}
  <form id="essF"><button type="button" class="btn main ess-hol" data-ess="hol">📋 Kopierte Antwort einfügen</button><label class="ess-tl">Oder hier hineinkopieren<textarea class="in" id="essTxt" rows="4" placeholder="Reis, gekocht | 180 g | 234 kcal | …"></textarea></label><div class="ess-ende"><button type="submit" class="btn">Weiter</button></div></form>
  <section class="ess-mz ess-so"><h3>So geht es</h3><ol><li>Einmal: Text für den Chat kopieren und in der Claude-App in einen eigenen Chat schicken, zum Beispiel „Essen“.</li><li>Danach jedes Mal: Foto in diesen Chat, Textblock aus der Antwort kopieren, hier einfügen.</li></ol><button type="button" class="btn sm" data-ess="vorlage">Text für den Chat kopieren</button></section>`;
// Übernimmt nichts ungeprüft: Die Werte landen auf der Seite zum Prüfen, gebucht wird erst mit „Eintragen“
function nimm(t){
  const L = lies(t); if (!L.length) return false;
  korb = L.map(p => { const o = sauber(p); delete o.id; return o; }); neuId = ""; foto = ""; lage = "Geschätzt. Bitte kurz prüfen, vor allem die Menge."; geh("korb"); return true;
}
const NIX = "Darin steckt kein Textblock mit Nährwerten. Kopier in Claude den Block mit den Zeilen und versuch es noch einmal.";
async function hol(){
  const n = ++lauf; let t; try { t = await navigator.clipboard.readText(); } catch (e) { t = null; }
  if (n !== lauf || sicht !== "claude" || t != null && nimm(t)) return;
  lage = t == null ? "Das Gerät hat das Einfügen nicht erlaubt. Halte das Feld unten gedrückt und tippe auf „Einfügen“." : NIX; zeig(); if (t == null) $("#essTxt").focus();
}
async function vorlage(b){
  try { await navigator.clipboard.writeText(VORLAGE); X.toast("Kopiert. Jetzt in der Claude-App in den Chat „Essen“ einfügen."); }
  catch (e) { const a = document.createElement("textarea"); a.className = "in"; a.rows = 8; a.readOnly = true; a.value = VORLAGE; a.setAttribute("aria-label", "Text für den Chat"); b.replaceWith(a); a.focus(); a.select(); X.toast("Bitte von Hand kopieren."); }
}
const zielHtml = () => `${kopf("Deine Ziele")}<p class="pnote">Trag ein, was du erreichen willst. Leere Felder zeigen nur die Summe, ohne Balken.</p><form id="essF"><div class="ess-pw">${KERN.map(w => `<label>${WERT[w][0]} (${WERT[w][1]})<input class="in" inputmode="decimal" data-ziel="${w}" value="${feld(E().ziel[w])}"></label>`).join("")}</div><div class="ess-ende"><button type="submit" class="btn main">Speichern</button></div></form>`;
const merkHtml = () => `${kopf("Als Mahlzeit speichern")}<p class="pnote">${X.esc(nach(mz).map(i => i.n).join(", "))}</p><form id="essF"><input class="in ess-q" id="essMN" placeholder="Name, zum Beispiel: Frühstück wie immer" aria-label="Name der Mahlzeit" maxlength="60"><div class="ess-ende"><button type="submit" class="btn main">Speichern</button></div></form>`;
function zeig(hoch){
  const B = $("#essB"), s = summe(liste(X.today)); $("#essInfo").textContent = liste(X.today).length ? `heute ${de(s.k)} kcal` : "";
  B.innerHTML = {tag: tagHtml, neu: neuHtml, korb: korbHtml, ziel: zielHtml, claude: claudeHtml, merk: merkHtml}[sicht]();
  if (hoch) $("#essen").scrollIntoView({block: "start"});
}
const geh = v => { sicht = v; if (v === "tag") { korb = []; neuId = ""; foto = ""; lage = ""; merk = false; lauf++; } zeig(true); };
// ---------- Bedienen ----------
function klick(e){
  const b = e.target.closest("[data-ess]"); if (!b) return; const [was, a, c] = b.dataset.ess.split(":");
  if (was === "tag") { const t = plus(tag, +a); tag = t > X.today ? X.today : t; if (tag === X.today) delete $("#essB").dataset.hand; else $("#essB").dataset.hand = 1; zeig(); }
  else if (was === "mehr") { mehr = !mehr; zeig(); }
  else if (was === "heim") geh("tag");
  else if (was === "ziel") geh("ziel");
  else if (was === "claude") { if (sicht === "tag") mz = jetztM(); lage = ""; geh("claude"); }
  else if (was === "hol") hol();
  else if (was === "vorlage") vorlage(b);
  else if (was === "neu") { mz = a || jetztM(); such = ""; geh("neu"); }
  else if (was === "mz") { mz = a; if (sicht === "korb") b.parentElement.querySelectorAll("button").forEach(x => { const an = x === b; x.classList.toggle("on", an); x.setAttribute("aria-pressed", an); }); else zeig(); }
  else if (was === "leer") { korb = [{}]; foto = ""; lage = ""; geh("korb"); $('[data-ein="0:n"]').focus(); }
  else if (was === "dazu") { korb.push({}); zeig(); $(`[data-ein="${korb.length - 1}:n"]`).focus(); }
  else if (was === "raus") { korb.splice(+a, 1); zeig(); }
  else if (was === "mal") { const p = korb[+a]; ["g", ...ALLE].forEach(w => { if (zahl(p[w])) p[w] = rund(zahl(p[w]) * +c, w === "g" ? 0 : WERT[w][2]); }); delete p.je; fuell(+a); }
  else if (was === "auf") { const i = liste().find(x => x.id === a); if (!i) return; korb = [{...i}]; neuId = a; mz = i.m; geh("korb"); }
  else if (was === "weg") { const L = liste(), i = L.find(x => x.id === neuId); buche(tag, L.filter(x => x.id !== neuId), `${i ? i.n : "Eintrag"} gelöscht`); geh("tag"); }
  else if (was === "gestern") { const G = liste(plus(tag, -1)).filter(i => !a || i.m === a).map(i => kopie(i)); buche(tag, [...liste(), ...G], `${a ? MZ[a][0] : "Vortag"} übernommen: ${de(summe(G).k)} kcal`); zeig(); }
  else if (was === "oft") { const i = oft(E().tage, mz, "").find(x => norm(x.n) === b.dataset.ess.slice(4)); if (i) { buche(tag, [...liste(), kopie(i, mz)], `${i.n} eingetragen`); geh("tag"); } }
  else if (was === "fav") { const f = E().fav.find(x => x.id === a); if (f) { buche(tag, [...liste(), ...f.L.map(i => kopie(i, mz))], `${f.n} eingetragen`); geh("tag"); } }
  else if (was === "favweg") { const snap = JSON.stringify(X.D), f = E().fav.find(x => x.id === a); E().fav = E().fav.filter(x => x.id !== a); X.save(null); X.offerUndo(`${f.n} gelöscht`, snap); zeig(); }
  else if (was === "merke") { mz = a; geh("merk"); $("#essMN").focus(); }
}
const fuell = i => { const p = korb[i]; ["g", ...ALLE].forEach(w => { const el = $(`[data-ein="${i}:${w}"]`); if (el && el !== document.activeElement) el.value = feld(p[w]); }); stand(); };
const stand = () => { const s = summe(korb.map(sauber)); $("#essS").textContent = `${de(s.k)} kcal · ${de(s.e)} g Eiweiß`; };
function tippt(e){
  if (e.target.id === "essQ") { such = e.target.value; $("#essT").innerHTML = trefferHtml(); return; }
  if (e.target.id === "essTxt") { if (e.inputType === "insertFromPaste") nimm(e.target.value); return; }
  const t = e.target.dataset.ein; if (!t) return; const [i, w] = t.split(":"), p = korb[+i];
  if (w === "g") { // neue Menge: alle Werte gehen im gleichen Verhältnis mit
    if (!p.je && zahl(p.g)) p.je = {g: zahl(p.g), w: Object.fromEntries(ALLE.map(x => [x, zahl(p[x])]))};
    p.g = e.target.value; if (p.je && zahl(p.g)) { ALLE.forEach(x => { if (p.je.w[x]) p[x] = rund(p.je.w[x] * zahl(p.g) / p.je.g, WERT[x][2]); }); fuell(+i); }
  } else { p[w] = e.target.value; if (w !== "n") delete p.je; }
  stand();
}
function fertig(){
  if (sicht === "ziel") { const z = {}; document.querySelectorAll("#essB [data-ziel]").forEach(el => { const v = zahl(el.value); if (v) z[el.dataset.ziel] = v; }); E().ziel = z; X.save("Ziele gespeichert"); return geh("tag"); }
  if (sicht === "claude") { const t = $("#essTxt").value; if (!t.trim()) return hol(); if (!nimm(t)) { lage = NIX; zeig(); $("#essTxt").value = t; } return; }
  const name = (($("#essMN") || {}).value || "").trim();
  if (sicht === "merk") { if (!name) return $("#essMN").focus(); E().fav.push({id: X.uid(), n: name, L: nach(mz).map(i => kopie(i))}); X.save(`⭐ ${name} gespeichert`); return geh("tag"); }
  const L = korb.filter(p => String(p.n || "").trim() || ALLE.some(w => zahl(p[w]))).map(p => sauber({...p, m: mz})); if (!L.length) return X.toast("Trag zuerst einen Namen oder einen Wert ein");
  if (merk && !name) return $("#essMN").focus();
  if (neuId) buche(tag, liste().map(i => i.id === neuId ? L[0] : i), "Geändert");
  else { const neu = L.map(i => ({...i, id: X.uid()})); if (merk) E().fav.push({id: X.uid(), n: name, L: neu.map(i => kopie(i))}); buche(tag, [...liste(), ...neu], `${neu.length === 1 ? neu[0].n : MZ[mz][0]} eingetragen: ${de(summe(neu).k)} kcal`); }
  geh("tag");
}
// ---------- Foto ----------
// Verkleinert auf höchstens 1024 Punkte. Dabei fallen auch Ort und Kameradaten aus dem Bild.
async function klein(f){
  const u = URL.createObjectURL(f);
  try { const im = new Image(); im.src = u; await im.decode(); const k = Math.min(1, 1024 / Math.max(im.naturalWidth, im.naturalHeight)), c = document.createElement("canvas"); c.width = Math.round(im.naturalWidth * k); c.height = Math.round(im.naturalHeight * k); c.getContext("2d").drawImage(im, 0, 0, c.width, c.height); return c.toDataURL("image/jpeg", .82); }
  finally { URL.revokeObjectURL(u); }
}
async function knips(f){
  if (sicht === "tag") mz = jetztM(); const n = ++lauf;
  let b; try { b = await klein(f); } catch (e) { return X.toast("Das Bild ließ sich nicht öffnen"); }
  if (n !== lauf) return; foto = b; neuId = ""; korb = []; lage = ki.bereit ? "Ich schaue mir dein Essen an …" : ""; 
  if (!ki.bereit) { korb = [{}]; lage = "Die Erkennung ist noch nicht eingerichtet. Du kannst die Werte von Hand eintragen."; return geh("korb"); }
  geh("korb");
  try { const L = await ki.erkenne(b); if (n !== lauf) return; korb = L.length ? L.map(p => { const o = sauber(p); delete o.id; return o; }) : [{}]; lage = L.length ? "Geschätzt. Bitte kurz prüfen, vor allem die Menge." : "Ich habe kein Essen erkannt. Trag es von Hand ein."; }
  catch (e) { if (n !== lauf) return; korb = [{}]; lage = "Das hat gerade nicht geklappt. Trag es von Hand ein oder versuch es noch einmal."; }
  zeig();
}
