import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import { getAuth, GoogleAuthProvider, signInWithPopup, signInWithRedirect, getRedirectResult, onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
import { initializeFirestore, persistentLocalCache, persistentMultipleTabManager, doc, onSnapshot, setDoc, serverTimestamp, runTransaction, deleteField, clearIndexedDbPersistence } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";
import { firebaseConfig } from "./firebase-config.js";
import { compute, zeitraum, normalize, isoOf, deOf, addDays, ALLTAG, xpAm, RANKS } from "./engine.js?v=147";
import { renderBase, initBase, jahresDorf, malHoefe, sternSvg, zeigeImDorf } from "./base.js?v=147";
import { PETS, MOUNTS, petSvg, mountSvg } from "./tiere.js?v=147";
import { drawChar, armorOf, skinInfo, SLOTS } from "./char.js?v=147";
import { TIERE, BESONDERE, tierVon, tierFertig, tierBild, heldSzene, ruestDa, ruestkammer, setzeBest, zeigSchalter, RUEST, denkmaeler, denkBild, DENKNAME, DENKUMHANG, ruestAn, RK, RSET, RKAUF, ruestNr, tierStufe, setzeStufe, stufenBild, STUFEN, TFARBE, tierSelt } from "./begleiter.js?v=147";
import { makeKeys, fetchSync } from "./sync.js?v=147";
import { merge3, eq as sameData, dedupe, sterneAusgleich, truheAusgleich, compareCopy, removed, profileOf, fork } from "./merge.js?v=147";
import "./aufstieg.js?v=147";
import { ton, tonAn, tonSchalte, tonHoert } from "./ton.js?v=147";
import { ZEIT, FEUER, BILDER, bildUrl, zeitVon, ansicht, abzeichen, LOOK, WELT, lookNr, aussehen, lookWahl } from "./dorf.js?v=147";
import { gebaeude, sterneAus, wert, sternName, sternEssenz, STERNLOS, umlandZiel, farbeVon, FARBEN, JAHR0, seite, rekord, festung as festRechnung } from "./stand.js?v=147";
import { woche, monat, bestwerte, montag } from "./ruhm.js?v=147";
import * as alltag from "./alltag.js?v=147";
import * as dorfui from "./dorfui.js?v=147";
import * as studium from "./studium.js?v=147";
import * as essen from "./essen.js?v=147";
import * as kombo from "./kombo.js?v=147";
import * as analyse from "./analyse.js?v=147";
import * as regal from "./regal.js?v=147";
import * as raum from "./raum.js?v=147";
import { extraVon, SET } from "./extras.js?v=147";
import { boxFleiss } from "./fleiss.js?v=147";
import { termine } from "./saison.js?v=147";
import { RAR, RCOL, SKINR, rarChip } from "./rar.js?v=147";
import { REIHEN } from "./reihen.js?v=147";
import { WISSEN } from "./buecher.js?v=147";
import { PARFUM, PROBEN, BRETT, TESTEN, ERLEBNIS, EUR_PER_CHF } from "./wunsch.js?v=147";

const $ = s => document.querySelector(s);
const esc = v => String(v ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const num = v => parseFloat(String(v ?? "").replace(/\./g,"").replace(",", ".")) || 0;
const pad = n => String(n).padStart(2,"0");
const toDate = s => { const m = String(s||"").match(/(\d{1,2})\.(\d{1,2})\.(\d{4})/); return m ? new Date(+m[3], m[2]-1, +m[1]) : null; };
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
let now = new Date();
let todayIso = isoOf(now);
let today = deOf(todayIso);

const state = {ch: [], wo: [], he: [], lo: [], ta: [], au: [], extra: null, live: true, preview: false};
let D = normalize({});
let ref = null, user = null, loaded = false, showAllTasks = false, serverLogs = 0, serverSeen = false, remoteBaks = [];
// Schutz gegen Überschreiben zwischen Geräten: base = letzter Stand vom Server. Beim Speichern wird in einer Transaktion geprüft, ob der Server
// noch diesen Stand hat. Wenn nicht, werden beide Änderungen zusammengeführt (merge.js) statt eine zu verwerfen.
let baseRaw = null, base = null, dirty = false, inflight = null, flushing = null, pendTried = false;
// Rettungskopie: Die lokale Kopie dieses Geräts wird einmalig eingefroren, bevor irgendetwas gespeichert wird.
let holdLocal = false, rettInfo = null, devCopies = [];
try {
  const b = localStorage.getItem("sys_bak");
  if (!localStorage.getItem("sys_frz_v") && b) { localStorage.setItem("sys_frz", b); localStorage.setItem("sys_frz_v", "80"); }
  else if (!b) localStorage.setItem("sys_frz_v", "80");
} catch (e) { holdLocal = true; } // kein Platz für die Kopie: lokale Sicherung nicht mehr überschreiben, bis sie im Konto liegt
// ---------- Sicherungskopien ----------
// 1) Im Konto: zwei Plätze (bak0/bak1), einmal pro Tag abwechselnd. Normales Speichern fasst sie nie an.
// 2) Auf jedem Gerät: letzte gute Kopie im Browser.
// Sicherungen im Konto werden gzip-komprimiert (Feld z, Base64), damit Daten + 2 Sicherungen lange unter der 1-MB-Grenze eines Firestore-Dokuments bleiben.
async function gz(str){
  if (typeof CompressionStream === "undefined") return null;
  const buf = await new Response(new Blob([str]).stream().pipeThrough(new CompressionStream("gzip"))).arrayBuffer();
  let bin = ""; const u = new Uint8Array(buf); for (let i = 0; i < u.length; i += 32768) bin += String.fromCharCode.apply(null, u.subarray(i, i + 32768));
  return btoa(bin);
}
async function ungz(b64){
  const u = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
  return await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream("gzip"))).text();
}
async function bakRaw(b){ return b ? (b.z ? await ungz(b.z) : b.data || null) : null; }
const bakSize = b => b ? (b.z || b.data || "").length : 0;
async function dailyBackup(){
  if (!ref || D.log.length < 10) return;
  const today = isoOf(new Date());
  if (remoteBaks.some(b => b.d === today)) return;
  const slot = !bakSlots.bak0 ? "bak0" : !bakSlots.bak1 ? "bak1" : (bakSlots.bak0.d || "") <= (bakSlots.bak1.d || "") ? "bak0" : "bak1"; // immer die ältere ersetzen
  const raw = JSON.stringify(D); let z = null;
  try { z = await gz(raw); } catch(e) {}
  const b = z ? { d: today, n: D.log.length, z } : { d: today, n: D.log.length, data: raw };
  runTransaction(db, async tx => { const sn = await tx.get(ref), x = sn.exists() ? sn.data() : {}; if ([x.bak0, x.bak1].some(y => y && y.d >= today)) return; tx.set(ref, { [slot]: b }, { merge: true }); }).catch(() => {}); // nie offline vormerken
  remoteBaks = [...remoteBaks.filter(x => x.d !== today).sort((a, c) => (c.d || "").localeCompare(a.d || "")).slice(0, 1), b];
}
let bakSlots = {};
// Einmalig: die beiden Konto-Sicherungen und die eingefrorene Kopie dieses Geräts als eigene Felder ablegen, damit nichts sie überschreibt.
const devName = () => (/iPhone/.test(navigator.userAgent) ? "iPhone" : /iPad/.test(navigator.userAgent) || (/Mac/.test(navigator.platform || "") && navigator.maxTouchPoints > 1) ? "iPad" : "PC") + (navigator.standalone ? " (App)" : " (Browser)");
let rescuing = false, rescued = false; // rescued: erst dann darf die tägliche Sicherung wieder überschreiben
async function rescueCopies(raw){
  if (!ref || rescuing) return rescued; rescuing = true;
  try {
    const up = {}; let tot = JSON.stringify(raw).length;
    if (!raw.rett) { const list = [raw.bak0, raw.bak1].filter(Boolean); if (list.length && tot + list.reduce((a, b) => a + bakSize(b), 0) < 900 * 1024) { up.rett = { at: new Date().toISOString(), list }; tot += list.reduce((a, b) => a + bakSize(b), 0); } }
    let f = null, id = null;
    try { if (!localStorage.getItem("sys_frz_up")) f = JSON.parse(localStorage.getItem("sys_frz") || (holdLocal ? localStorage.getItem("sys_bak") : null) || "null"); id = localStorage.getItem("sys_dev"); if (!id) { id = uid(); localStorage.setItem("sys_dev", id); } } catch (e) {}
    if (f && f.data && id) { const z = await gz(f.data).catch(() => null), b = z ? { z } : { data: f.data }; if (tot + bakSize(b) < 900 * 1024) up["dev_" + id] = { name: devName(), d: f.d, n: f.n, ...b }; }
    if (Object.keys(up).length) { await setDoc(ref, up, { merge: true }); if (up["dev_" + id]) { try { localStorage.setItem("sys_frz_up", "1"); } catch (e) {} holdLocal = false; } }
    rescued = !!raw.rett || !!up.rett || !(raw.bak0 || raw.bak1);
  } catch (e) { rescuing = false; }
  return rescued;
}
let sizeWarned = false;
function storeInfo(){
  const main = JSON.stringify(D).length, baks = [...remoteBaks, ...((rettInfo || {}).list || []), ...devCopies].reduce((a, b) => a + bakSize(b), 0), tot = main + baks, kb = Math.round(tot / 1024);
  if (tot > 750 * 1024 && !sizeWarned) { sizeWarned = true; toast(`Speicher fast voll (${kb} KB von 1.024 KB). Bitte Datei exportieren und Claude Bescheid geben.`); }
  return { main, baks, tot, kb, pct: Math.min(100, Math.round(tot / 1048576 * 100)) };
}
function backupLocal(){
  if (holdLocal) return;
  try { const old = JSON.parse(localStorage.getItem("sys_bak") || "null"); if (!old || D.log.length >= old.n * 0.8) localStorage.setItem("sys_bak", JSON.stringify({ d: new Date().toISOString(), n: D.log.length, data: JSON.stringify(D), v: 84, uid: user && user.uid })); } catch(e) {}
}
// Schutz vor Datenverlust: nie einen Stand speichern, der deutlich weniger Einträge hat als der letzte Server-Stand
function safeToWrite(){
  if (!ref || !loaded) { toast("Daten werden noch geladen. Kurz warten, dann nochmal."); return false; }
  if (serverLogs >= 10 && D.log.length < serverLogs * 0.8) { toast("Speichern gestoppt: Es würden viele Einträge verloren gehen. Seite neu laden."); return false; }
  return true;
}

// ---------- Firebase ----------
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
let db;
try { db = initializeFirestore(app, { localCache: persistentLocalCache({ tabManager: persistentMultipleTabManager() }) }); }
catch (e) { db = initializeFirestore(app, {}); }
// Einmalig ab v84: Ältere Versionen konnten offline komplette alte Stände in Firestores Warteschlange legen, die Stunden später alles überschreiben. Diese Warteschlange verwerfen (eigene Änderungen liegen in sys_pend).
try { if (!localStorage.getItem("sys_q84")) { await Promise.race([clearIndexedDbPersistence(db), new Promise((_, no) => setTimeout(() => no(new Error("Zeit")), 4000))]); localStorage.setItem("sys_q84", "1"); } } catch (e) {}
const provider = new GoogleAuthProvider();
provider.setCustomParameters({ prompt: "select_account" });

getRedirectResult(auth).catch(e => { $("#gateErr").textContent = "Anmeldung fehlgeschlagen: " + (e.code || e.message); });
$("#loginBtn").onclick = async () => {
  $("#gateErr").textContent = "";
  try { await signInWithPopup(auth, provider); }
  catch (e) {
    // Als Home-Bildschirm-App (iOS) öffnet die Weiterleitung ein Safari-Fenster mit eigenem Speicher: dort scheitert sie mit „missing initial state“. Deshalb dort keine Weiterleitung.
    const standalone = navigator.standalone || (window.matchMedia && matchMedia("(display-mode: standalone)").matches);
    if (["auth/popup-blocked", "auth/operation-not-supported-in-this-environment", "auth/cancelled-popup-request"].includes(e.code)) {
      if (standalone) $("#gateErr").textContent = "Anmeldung im App-Modus blockiert. Bitte nochmal tippen oder die Seite einmal in Safari öffnen und dort anmelden.";
      else await signInWithRedirect(auth, provider);
    }
    else if (e.code !== "auth/popup-closed-by-user") $("#gateErr").textContent = "Anmeldung fehlgeschlagen: " + (e.code || e.message);
  }
};
$("#outBtn").onclick = () => signOut(auth);

let unsub = null;
onAuthStateChanged(auth, u => {
  user = u; serverSeen = false; loaded = false; base = baseRaw = null; dirty = false; inflight = null; pendTried = false; rescuing = rescued = false;
  if (unsub) { unsub(); unsub = null; }
  if (!u) { $("#gate").hidden = false; $("#sync").textContent = "Nicht angemeldet"; return; }
  $("#gate").hidden = true;
  $("#who2").textContent = "Angemeldet als " + (u.email || u.displayName || "Spieler");
  ref = doc(db, "users", u.uid);
  $("#sync").textContent = "Lade Daten …";
  unsub = onSnapshot(ref, { includeMetadataChanges: true }, snap => {
    const pend = snap.metadata.hasPendingWrites, cache = snap.metadata.fromCache;
    // Schutz: Ein leerer Zwischenspeicher ist kein echter Stand. Erst auf den Server warten, sonst nichts speichern.
    if (!snap.exists() && cache) { $("#sync").textContent = "Lade Daten vom Server …"; return; }
    if (cache && serverSeen) { $("#sync").textContent = dirty ? "Offline · auf diesem Gerät gemerkt, wird übertragen" : "Offline"; return; } // der eigene Stand ist mindestens so neu wie der Zwischenspeicher
    if (snap.exists()) {
      const raw = snap.data(), body = typeof raw.data === "string" ? raw.data : JSON.stringify(raw.data || {});
      try { if (!cache || !dirty) applyRemote(body, cache); }
      catch (e) { loaded = false; $("#sync").textContent = "Daten nicht lesbar, Speichern gesperrt"; return; }
    } else if (!dirty) { D = normalize({}); base = normalize({}); baseRaw = null; }
    if (!cache) {
      const raw = snap.exists() ? snap.data() : {};
      serverLogs = base.log.length; serverSeen = true; bakSlots = { bak0: raw.bak0, bak1: raw.bak1 }; remoteBaks = [raw.bak0, raw.bak1].filter(Boolean);
      rettInfo = raw.rett || null; devCopies = Object.keys(raw).filter(k => k.startsWith("dev_")).map(k => raw[k]);
      if (!pendTried) { pendTried = true; checkOwn(); loadPend(); }
      if (snap.exists() && !pend) rescueCopies(raw).then(ok => ok && dailyBackup());
      kinoNotice(); setTimeout(fensterBeimOeffnen, 1100); if (dirty) flush();
    }
    loaded = true;
    const t = new Date();
    $("#sync").innerHTML = pend ? "Speichere …" : cache ? "Offline · wird synchronisiert" : dirty ? "Speichere …" : `<b>● Gespeichert</b> · ${pad(t.getHours())}:${pad(t.getMinutes())}`;
    if (!snap.exists() && !cache) toast("Noch keine Daten. Unten: Daten importieren.");
    render();
  }, err => {
    $("#sync").textContent = "Fehler beim Laden: " + (err.code || err.message);
  });
});

// Neuer Stand vom Server: eigene, noch nicht gespeicherte Änderungen bleiben erhalten.
// Stammt er nicht von dem Stand ab, den dieses Gerät zuletzt kannte, hat ein Gerät mit altem Stand überschrieben (oder die Meldung ist veraltet):
// dann nicht übernehmen, sondern in flush() mit dem echten Server-Stand zusammenführen.
const hist = new Map(); // letzte bekannte Stände je Schreib-Kennung, als gemeinsamer Ausgangspunkt
const remember = R => { if (R && R.wid) { hist.delete(R.wid); hist.set(R.wid, JSON.stringify(R)); if (hist.size > 8) hist.delete(hist.keys().next().value); } };
let healed = false;
function heal(L, R){ // L = eigener Stand, R = Stand nach dem Überschreiben
  const k = [...(R.wids || [])].reverse().find(w => hist.has(w)); healed = true;
  if (k) return mergeIn(normalize(JSON.parse(hist.get(k))), L, R);
  const M = normalize(JSON.parse(JSON.stringify(L))); compareCopy(M, R).filter(x => x.on).forEach(x => { try { x.fn(M); } catch (e) {} }); return normalize(M);
}
// Beim Öffnen: Fehlt im Konto, was dieses Gerät zuletzt sicher gespeichert hatte?
function checkOwn(){
  try {
    const b = JSON.parse(localStorage.getItem("sys_bak") || "null"); if (!b || b.v !== 84 || !user || b.uid !== user.uid) return;
    const L = normalize(JSON.parse(b.data)); if (!fork(L, base)) return;
    const R = base; D = dirty ? mergeIn(R, D, heal(L, R)) : heal(L, R); D.rev = Math.max(L.rev || 0, R.rev || 0); dirty = true;
  } catch (e) {}
}
function applyRemote(body, cache){
  if (body === baseRaw) { if (!dirty) D = normalize(JSON.parse(body)); return; }
  const R = normalize(JSON.parse(body));
  if (base && !cache && !(inflight && (R.wids || []).includes(inflight.wid)) && fork(base, R)) { dirty = true; return; }
  remember(R);
  if (inflight && (R.wids || []).includes(inflight.wid)) { D = mergeIn(inflight.local, D, R); inflight = null; }
  else if (dirty && base) { D = mergeIn(base, D, R); if (inflight) { inflight.local = mergeIn(inflight.base, inflight.local, R); inflight.base = R; inflight.raw = body; } }
  else D = normalize(JSON.parse(body));
  base = R; baseRaw = body;
}
const TAB = uid();
const mergeIn = (b, l, r) => { const m = truheAusgleich(b, l, r, sterneAusgleich(b, l, r, normalize(dedupe(merge3(b, l, r))))); m.rev = r.rev; m.wid = r.wid; m.wids = r.wids; return m; };
// Noch nicht übertragene Änderungen liegen zusätzlich auf dem Gerät (offline, App sofort geschlossen) und werden beim nächsten Öffnen eingearbeitet.
// oldPend: Änderungen aus früheren Sitzungen, die noch nicht beim Server angekommen sind. Bleiben erhalten, auch wenn in dieser Sitzung weiter eingetragen wird.
let oldPend = null; try { oldPend = JSON.parse(localStorage.getItem("sys_pend") || "null"); } catch (e) {}
function storePend(){
  if (!dirty) { try { const p = JSON.parse(localStorage.getItem("sys_pend") || "null"); if (!p || p.tab === TAB || pendTried) localStorage.removeItem("sys_pend"); } catch (e) {} return; }
  const put = () => localStorage.setItem("sys_pend", JSON.stringify({ uid: user && user.uid, base, local: D, wid: inflight ? inflight.wid : "", sent: inflight ? inflight.local : null, tab: TAB, prev: oldPend }));
  // Gerätespeicher voll: erst entbehrliche Kopien löschen, die Änderungen selbst gehen vor
  for (const weg of [() => {}, () => { if (localStorage.getItem("sys_frz_up")) localStorage.removeItem("sys_frz"); }, () => { localStorage.removeItem("sys_bak"); localStorage.removeItem("sys_base"); }]) { try { weg(); put(); return; } catch (e) {} }
  $("#sync").textContent = "Gerätespeicher voll: Bitte online bleiben, bis „Gespeichert“ erscheint";
}
function loadPend(){
  try {
    const L = []; for (let p = oldPend; p; p = p.prev) if (user && p.uid === user.uid) L.unshift(p);
    oldPend = null; if (!L.length) return;
    let m = base; L.forEach(p => { const sent = p.wid && (base.wids || []).includes(p.wid); m = mergeIn(sent ? p.sent : p.base, p.local, m); });
    if (JSON.stringify(m) !== JSON.stringify(base)) { D = dirty ? mergeIn(base, D, m) : m; dirty = true; toast("Änderungen von diesem Gerät nachgetragen"); }
    storePend();
  } catch (e) {}
}
const sameBody = (x, y) => { const a = { ...x }, b = { ...y }; ["rev", "wid", "wids", "weg"].forEach(k => { delete a[k]; delete b[k]; }); return JSON.stringify(a) === JSON.stringify(b) || sameData(a, b); };
function flush(){
  if (flushing) return flushing;
  flushing = (async () => {
    while (dirty && ref && serverSeen) {
      const last = inflight, f = inflight = { wid: uid(), base, raw: baseRaw, local: JSON.parse(JSON.stringify(D)) }; let body = "", merged = false, back = false, skip = false;
      storePend();
      await runTransaction(db, async tx => {
        const sn = await tx.get(ref); let sv = null, sRaw = null;
        if (sn.exists() && sn.data().data !== undefined) { const r = sn.data().data; sRaw = typeof r === "string" ? r : JSON.stringify(r); if (sRaw !== f.raw) sv = normalize(JSON.parse(sRaw)); }
        // Kam ein früherer Versuch trotz Fehlermeldung an, gilt er als gespeichert (sonst würde Guthaben doppelt zählen).
        skip = !sv && !!f.base && f.raw !== null && sameBody(f.local, f.base); if (skip) return; // nur nachgesehen, nichts zu schreiben
        const done = sv && last && (sv.wids || []).includes(last.wid); merged = !!sv && !done; back = !!sv && !done && !!f.base && fork(f.base, sv);
        const out = !sv ? { ...f.local } : back ? heal(f.local, sv) : mergeIn(done ? last.local : f.base, f.local, sv), prev = sv || f.base || {};
        out.rev = Math.max(prev.rev || 0, (f.base || {}).rev || 0) + 1; out.wid = f.wid; out.wids = [...new Set([...(back ? f.base.wids || [] : []), ...(prev.wids || []), f.wid])].slice(-200);
        if (f.base && !back) { const R = removed(f.base, f.local, Date.now(), devName()); if (R.length) out.weg = [...(out.weg || []), ...R].slice(-300); }
        body = JSON.stringify(out);
        tx.set(ref, { data: body, updated: serverTimestamp(), v: 1 }, { merge: true });
      });
      if (skip) inflight = null;
      else if (inflight === f) { if (back) { base = normalize(JSON.parse(body)); baseRaw = body; D = mergeIn(f.local, D, base); inflight = null; remember(base); } else applyRemote(body); }
      dirty = !sameBody(D, base);
      if (!dirty) { D.rev = base.rev; D.wid = base.wid; D.wids = base.wids; D.weg = base.weg; }
      serverLogs = base.log.length; storePend(); backupLocal();
      if (merged || healed) { render(); toast(back || healed ? "Ein Gerät mit altem Stand hatte überschrieben. Automatisch repariert, nichts verloren." : "Änderungen von einem anderen Gerät übernommen und zusammengeführt"); healed = false; }
    }
    const t = new Date(); $("#sync").innerHTML = `<b>● Gespeichert</b> · ${pad(t.getHours())}:${pad(t.getMinutes())}`;
  })().catch(e => {
    storePend();
    if (!navigator.onLine || /unavailable|offline/i.test((e.code || "") + e.message)) { $("#sync").textContent = "Offline · auf diesem Gerät gemerkt, wird übertragen"; }
    else toast("Speichern fehlgeschlagen: " + (e.code || e.message));
  }).finally(() => { flushing = null; });
  return flushing;
}
window.addEventListener("online", () => { if (dirty) flush(); });
setInterval(() => { if (dirty) flush(); }, 30000);

async function save(msg, xp, force) {
  if (!ref) return;
  if (!force && !safeToWrite()) { render(); return; }
  stampTimes(); wTidy();
  const before = snapFx();
  render();
  if (sterneGutschreiben()) render();
  celebrate(before, snapFx(), xp);
  if (msg) toast(msg);
  dirty = true; storePend();
  if (!serverSeen) $("#sync").textContent = "Auf diesem Gerät gemerkt, wird gleich übertragen"; // der Server hat noch nicht geantwortet: Übertragung startet automatisch
  return flush();
}

let tt = null, undoFn = null;
function toast(t) { const el = $("#toast"); el.textContent = t; el.classList.remove("act"); undoFn = null; el.classList.add("on"); clearTimeout(tt); tt = setTimeout(() => el.classList.remove("on"), 2200); }
// Rückgängig: Stand vor der Änderung (snap = JSON von D) wird 6 Sekunden lang angeboten.
function offerUndo(msg, snap){
  const el = $("#toast");
  el.innerHTML = `<span>${esc(msg)}</span> <button type="button" class="btn sm" id="undoBtn">↶ Rückgängig</button>`;
  el.classList.add("on", "act"); clearTimeout(tt);
  const after = JSON.stringify(D);
  undoFn = () => { D = normalize(merge3(JSON.parse(after), normalize(JSON.parse(snap)), D)); save("Rückgängig gemacht"); }; // nur diese eine Änderung zurücknehmen
  tt = setTimeout(() => { el.classList.remove("on", "act"); undoFn = null; }, 6000);
}
$("#toast").addEventListener("click", e => { if (e.target.id === "undoBtn" && undoFn) { const f = undoFn; undoFn = null; f(); } });

// ---------- Erfolgs-Animationen ----------
let lastDaily = null;
const celeQ = [];
function snapFx(){
  if (!state.extra) return null;
  const ch = state.ch;
  return {
    level: num(find(ch, "Gesamtlevel")[1]),
    skills: Object.fromEntries(["Körper","Geist","Auftreten","Disziplin"].map(k => [k, num(find(ch, k)[2])])),
    badges: state.extra.badges.filter(b => b.ok).map(b => b.name),
    geb: Object.fromEntries((state.geb || []).filter(b => !b.lock).map(b => [b.id, wert(b.lvl, b.sterne)])), dDone: state.dDone || 0, kb: ((state.extra.days[state.extra.days.length - 1] || {}).kt || {da: []}).da, kd: todayIso, met: state.met || 0, ib: ibossWon().map(b => b.name), wqDone: !!(weekQuest() || {}).done,
    habits: Object.fromEntries(HABITS.map(([n]) => [n, habitStage(n)])), tiere: Object.fromEntries(D.inv.pets.filter(tierVon).map(id => [id, stufeT(tierVon(id)).s]))
  };
}
function fly(text, gold){
  ton(gold ? "beute" : "eintrag");
  const el = document.createElement("div"); el.className = "xpfly" + (gold ? " gold" : ""); el.textContent = text;
  $("#fx").appendChild(el); setTimeout(() => el.remove(), 1600);
}
function celebrate(a, b, xp){
  if (xp) fly(`+${String(xp).replace(".", ",")} XP`);
  if (!a || !b) return;
  if (b.level > a.level) celeQ.push([`LEVEL ${b.level}`, "Level aufgestiegen. Dein Rathaus wächst.", true]);
  for (const k in b.skills) if (b.skills[k] > a.skills[k]) celeQ.push([`${k} ${b.skills[k]}`, `Skill-Level aufgestiegen`, false]);
  if (!state.preview) for (const k in b.geb) { const x = rekord(D.ui.chronik, k, dorfK()); if (x && a.geb[k] <= x.wert && b.geb[k] > x.wert) celeQ.push(["Neuer Rekord", `${DORFN[k]}: Du bist weiter als ${x.jahr} (Stufe ${x.stufe}${x.sterne ? ", " + sternName(x.sterne) : ""}).`, true]); }
  b.badges.filter(n => !a.badges.includes(n)).forEach(n => celeQ.push(["Abzeichen", `„${n}“ freigeschaltet. +1 Truhe`, true]));
  if (a.kd === b.kd && b.kd >= kombo.KOMBO_AB) b.kb.filter(k => !a.kb.includes(k)).forEach(k => { const c = kombo.KOMBOS.find(x => x.id === k); celeQ.push([`Combo: ${c.n}`, k === "wieder" ? "Nach einer Pause wieder dran. Das zählt." : c.T.map(x => x[0]).join(" und ") + ".", false]); });
  if (b.dDone === DAILY_N && a.dDone < DAILY_N) { celeQ.push(["Quest erfüllt", "Alle täglichen Aufgaben geschafft.", false]); gesteWart = gesteWart || "jubel"; }
  b.ib.filter(n => !a.ib.includes(n)).forEach(n => { celeQ.push(["Boss besiegt", `${n} ist gefallen. +1 Lootbox und Titel „Bezwinger“.`, true]); gesteWart = "knie"; });
  if (b.wqDone && !a.wqDone) celeQ.push(["Zusatzquest", "Wochen-Zusatzquest geschafft. Hol dir die Essenz ab.", false]);
  if (b.met === 4 && a.met < 4) { celeQ.push(["Boss besiegt", `Bosskampf der Woche bestanden. +${D.settings.baseGold} € Gold`, true]); gesteWart = "knie"; }
  for (const k in b.tiere) if (a.tiere[k] && b.tiere[k] > a.tiere[k]) celeQ.push([`${tierVon(k).n}: Stufe ${b.tiere[k]}`, b.tiere[k] === 3 ? "Höchste Stufe erreicht. Das hast du dir erarbeitet." : "Dein Tier ist stärker geworden, durch deine Taten.", true]);
  for (const k in b.habits) if (b.habits[k] > a.habits[k] && b.habits[k] >= 0) celeQ.push([STAGES[b.habits[k]][0], `Gewohnheit „${k}“ erreicht eine neue Stufe.`, false]);
  if (!$("#cele").classList.contains("on") && !document.documentElement.classList.contains("bauoffen")) nextCele();
}
function nextCele(){
  const c = celeQ.shift(); const el = $("#cele");
  if (!c) { el.classList.remove("on"); gesteZeig(); return; }
  $("#celeT").textContent = c[0]; $("#celeS").textContent = c[1];
  ton(c[0] === "Boss besiegt" ? "sieg" : /^LEVEL /.test(c[0]) || c[1] === "Skill-Level aufgestiegen" ? "level" : c[2] ? "beute" : "haken");
  el.classList.toggle("gold", !!c[2]);
  const cols = c[2] ? ["#ffd166","#fff1c2","#ffb300","#7fdcff"] : ["#7fdcff","#3fa9ff","#5dffc2","#e4f2ff"];
  $("#confetti").innerHTML = Array.from({length: 70}, () => `<i style="left:${Math.random()*100}%;--c:${cols[Math.floor(Math.random()*cols.length)]};--d:${(1.6+Math.random()*1.8).toFixed(2)}s;--w:${(Math.random()*.6).toFixed(2)}s;--x:${(Math.random()*160-80).toFixed(0)}px;--r:${(Math.random()*900-450).toFixed(0)}deg"></i>`).join("");
  el.classList.remove("on"); void el.offsetWidth; el.classList.add("on");
  try { navigator.vibrate && navigator.vibrate([30, 40, 60]); } catch(e) {}
  clearTimeout(nextCele.t); nextCele.t = setTimeout(nextCele, 3200);
}
$("#cele").addEventListener("click", () => { clearTimeout(nextCele.t); nextCele(); });
// v119 (Punkt 8): Gesten der Figur, reine Bewegung der vorhandenen Bilder. Jubel nach der vollen Tagesquest, Verbeugung nach einem Bosssieg.
// Gespielt wird, sobald die Figur zu sehen ist: gleich nach der Feier oder beim nächsten Hinscrollen. An einem vollen Tag jubelt sie beim Hinsehen noch einmal.
let gesteWart = "", gesteZuletzt = 0;
const gesteSicht = () => { const b = $("#chrBox"), r = b && b.getBoundingClientRect(); return !!r && r.height > 0 && r.top < innerHeight * .8 && r.bottom > innerHeight * .2; };
function geste(art){ const el = $("#chrBox .held3d"); if (!el) return false; el.classList.remove("jubel", "knie"); void el.offsetWidth; el.classList.add(art); gesteZuletzt = Date.now(); clearTimeout(geste.t); geste.t = setTimeout(() => el.classList.remove("jubel", "knie"), 2900); return true; }
function gesteZeig(){ if ($("#cele").classList.contains("on") || !gesteSicht()) return; const art = gesteWart || (state.dDone >= DAILY_N && Date.now() - gesteZuletzt > 20000 ? "jubel" : ""); if (art && geste(art)) gesteWart = ""; }
if ("IntersectionObserver" in window) new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) gesteZeig(); }, {threshold: .6}).observe($("#chrBox"));

// ---------- Dorf: Ausbau antippen, Animation ansehen ----------
// D.ui.geb = {k: Saison, u: Zeitalter des Umlands, s: {Gebäude: gezeigte Stufe}}. Jede Saison beginnt wieder bei Stufe 1. In der Vorschau wird nichts gespeichert.
// Liegt unter ui (wie Sterne und Chronik), weil ältere App-Versionen dort unbekannte Felder stehen lassen. D.ui.dorf ist der alte Stand bis v92.
let dorfVor = null;
const dorfK = () => { const s = season(); return s.on ? 2026 + s.n : 0; };
function dorfStand(){
  if (state.preview && now < SEASON0) return dorfVor || (dorfVor = {k: "v", u: 0, s: {}});
  dorfVor = null; const k = dorfK(), d = D.ui.geb, alt = D.ui.dorf; if (d && d.k === k) return d;
  return (!d && (k === 0 || alt && alt.k === k)) ? umgestellt(k) : {k, u: 0, s: {}};
}
// v119 (Punkt 9): D.ui.geb.uw = fest gewähltes Umland (Zeitalter), -1 oder leer = das neueste. Neu erreichte Zeitalter stellen die Wahl zurück.
// v121 (Ramsis 29.12.2026): Die Sammlung bleibt. lookFrei = was an Aussehen frei ist: g = höchste Stufe je Gebäude aus früheren Saisons (Chronik, der Prolog zählt nicht),
// u = weitestes Umland früherer Saisons, welt = Welten, deren Set-Rüstung im Inventar liegt. Eine Welt als Umland steht in D.ui.geb.uw als Kennung ("samurai").
function lookFrei(){
  const C = D.ui.chronik || {}, J = now.getFullYear(), g = {}; let u = 0;
  if (season().on) Object.keys(C).forEach(j => { if (+j <= JAHR0 || +j >= J) return; const G = C[j].g || {}, K = Object.keys(G); K.forEach(id => { g[id] = Math.max(g[id] || 0, Math.min(G[id][0], BILDER())); }); u = Math.max(u, umlandZiel(K.filter(id => id !== "kino" && id !== "festung").map(id => zeitVon(G[id][0])))); });
  return {g, u: Math.min(u, ZEIT.length - 1), welt: WELT.filter(w => D.inv.skins.includes(w.set)).map(w => w.id)};
}
const umlandJetzt = () => { const d = dorfStand(), F = lookFrei(), u = Math.min(d.u || 0, ZEIT.length - 1); return typeof d.uw === "string" ? (F.welt.includes(d.uw) ? lookNr(d.uw) : u) : d.uw >= 0 ? Math.min(d.uw, Math.max(u, F.u)) : u; };
document.addEventListener("dorf-umland", e => { const d = dorfStand(), F = lookFrei(), u = Math.min(d.u || 0, ZEIT.length - 1), z = +e.detail, w = WELT[z - ZEIT.length], x = {...d, uw: w ? (F.welt.includes(w.id) ? w.id : -1) : z >= 0 && z <= Math.max(u, F.u) && z !== u ? z : -1}; if ((typeof d.uw === "string" || d.uw >= 0 ? d.uw : -1) === x.uw) return; if (dorfVor) { dorfVor = x; render(); } else { D.ui.geb = x; save(null); } });
// Aussehen eines Gebäudes, so wie es im Dorf steht (auch für „Dorf gestalten“)
const lookVon = id => { const s = dorfStand().s || {}, F = lookFrei(); return aussehen(Math.max(1, s[id] || 1), F.g[id], (D.dorf.a || {})[id], F.welt); };
// Umstellung von v92: Jedes Gebäude zeigt sofort sein eigenes Zeitalter, ohne eine Flut von Pfeilen
function umgestellt(k){
  const s = {}, m = BILDER(), rat = state.geb.find(b => b.id === "rathaus").lvl; state.geb.forEach(b => { if (!b.lock) s[b.id] = Math.min(b.lvl, m); });
  const u = Math.min(umlandZiel(Object.values(s).map(zeitVon)), ZEIT.length - 1); s.kino = s.festung = Math.min(rat, m); return {k, u, s};
}
// ---------- Meistersterne: Essenz gibt es je Stern einmal pro Saison. Vermerkt in D.ui.sterne = [{id: "2027-bib-3", e, d}] ----------
const sterneJetzt = () => { const k = dorfK(), L = []; (state.geb || []).forEach(b => { if (b.lock || STERNLOS.has(b.id)) return; for (let n = 1; n <= b.sterne; n++) L.push({id: `${k}-${b.id}-${n}`, b, n}); }); const da = new Set((D.ui.sterne || []).map(x => x.id)); return L.filter(x => !da.has(x.id)); };
function sterneGutschreiben(){
  if (!loaded || state.preview || !(D.ui.sterne || []).length) return false;
  const neu = sterneJetzt(); if (!neu.length) return false;
  let sum = 0; D.ui.sterne = [...D.ui.sterne, ...neu.map(x => { const e = addEssenz(sternEssenz(x.n)); sum += e; return {id: x.id, e, d: todayIso}; })];
  const hoch = {}; neu.forEach(x => { if (!hoch[x.b.id] || hoch[x.b.id].n < x.n) hoch[x.b.id] = x; });
  if (Object.keys(hoch).length > 2) celeQ.push([`⭐ ${neu.length} neue Sterne`, `Neue Meistersterne: ${Object.values(hoch).map(x => `${x.b.name} (${sternName(x.n)})`).join(", ")}. +${sum} Essenz`, true]);
  else Object.values(hoch).forEach(x => celeQ.push(["⭐ " + sternName(x.n), `Neuer Meisterstern: ${x.b.name}. +${neu.filter(y => y.b === x.b).reduce((q, y) => q + D.ui.sterne.find(z => z.id === y.id).e, 0)} Essenz`, true]));
  return true;
}
// ---------- Chronik: D.ui.chronik = {2026: Seite, 2027: Seite}, aus dem Log gerechnet. Bis 14.01. gleicht sie Nachträge noch ab, danach steht sie fest. ----------
function pflegeBasis(){
  if (!loaded || !serverSeen || state.preview) return;
  let neu = false; const k = dorfK();
  if (!D.ui.geb || D.ui.geb.k !== k) { D.ui.geb = dorfStand(); neu = true; }
  if (!D.ui.sterne) { D.ui.sterne = [{id: "start", e: 0, d: todayIso}, ...(k === 0 ? sterneJetzt().map(x => ({id: x.id, e: 0, d: todayIso})) : [])]; neu = true; } // vorhandene Sterne aus dem Prolog: ohne nachträgliche Essenz
  for (let j = JAHR0; j < now.getFullYear(); j++) { const C = D.ui.chronik || {}; if (C[j] && todayIso >= `${j + 1}-01-15`) continue; const s = seite(state.extra, j, (C[j] || {}).mb || BILDER()); if (!sameData(s, C[j])) { D.ui.chronik = {...C, [j]: s}; neu = true; } }
  if (seelenGutschreiben()) neu = true;
  if (paarGutschreiben()) neu = true;
  if (umhangGutschreiben()) neu = true;
  if (neu) dqDirty = true;
}
let chrJahr = null;
// v113: Was beim Neustart ins Archiv gewandert ist, steht auf der Seite des Jahres
function truheHtml(j){
  const t = (D.ui.truhe || {})[j]; if (!t) return "";
  const nm = n => String(n).replace(/^[^:]*:\s*/, ""), zahl = {}; (t.deko || []).forEach(n => { zahl[n] = (zahl[n] || 0) + 1; });
  const G = [["Tiere und Reittiere", (t.pets || []).map(id => (ware(id) || {}).n || id)], ["Kleidung und Skins", (t.skins || []).map(nm)], ["Dorf", [...(t.extras || []).map(k => (extraVon(k) || {}).n || k), ...Object.keys(zahl).map(n => nm(n) + (zahl[n] > 1 ? " ×" + zahl[n] : ""))]], ["Titel", t.titles || []]].filter(g => g[1].length);
  return `<div class="truhe"><h4>${+j === 2026 ? "Sammlung aus dem Prolog" : "Sammlung der Saison " + j}</h4><p class="chrk">${muenze("essenz", t.essenz || 0)} <small>Essenz</small> ${muenze("seele", t.seelen || 0)} <small>Seelensteine</small> · <span>seit dem ${deOf(t.d)} im Archiv, die Saison ${j + 1} begann leer</span></p>${t.mit ? `<p class="chrk"><span>In die Saison ${j + 1} mitgenommen, weil das Event erst dort endete: ${esc([t.mit.essenz ? t.mit.essenz + " Essenz" : "", t.mit.seelen ? t.mit.seelen + " Seelensteine" : "", ...t.mit.dinge.map(x => (ware(x) || {}).n || (extraVon(x) || {}).n || nm(x))].filter(Boolean).join(", "))}</span></p>` : ""}${G.map(([l, L]) => `<p><b>${l} (${L.length})</b> ${L.map(esc).join(", ")}</p>`).join("") || `<p class="chrk"><span>Das Inventar war leer.</span></p>`}</div>`;
}
function zeigeChronik(j){
  const jahr = now.getFullYear(), C = {...(D.ui.chronik || {})}; C[jahr] = seite(state.extra, jahr, BILDER()); // laufendes Jahr als Vorschau
  const J = Object.keys(C).map(Number).sort((a, b) => b - a), nm = y => y === JAHR0 ? "Prolog 2026" : "Saison " + y; chrJahr = C[j] ? j : jahr; const s = C[chrJahr], rat = s.g.rathaus[0], N = {...Object.fromEntries(state.geb.map(b => [b.id, b.name])), festung: DORFN.festung}, L = Object.keys(s.g).sort((a, b) => a === "rathaus" ? -1 : b === "rathaus" ? 1 : wert(s.g[b][0], sterneAus(s.g[b])) - wert(s.g[a][0], sterneAus(s.g[a])));
  const ges = L.reduce((q, id) => q + sterneAus(s.g[id]), 0);
  $("#chrB").innerHTML = `<div class="chrj">${J.map(y => `<button type="button" class="btn sm${y === chrJahr ? " on" : ""}" data-chrj="${y}">${nm(y)}</button>`).join("")}</div>${jahresDorf(s, denkJetzt(chrJahr))}<p class="chrk"><b>Rathaus ${rat}</b> · ${String(s.xp).replace(/\B(?=(\d{3})+$)/g, ".")} XP · ⭐ ${ges} ${ges === 1 ? "Meisterstern" : "Meistersterne"}${chrJahr === jahr ? ` · <span>läuft noch, wird am 31.12. zur Seite</span>` : ""}</p><div class="chrl">${L.map(id => { const l = s.g[id][0], v = ansicht(Math.min(l, s.mb)), n = sterneAus(s.g[id]); return `<div><svg class="abz" viewBox="-26 -33 52 61" aria-hidden="true">${abzeichen(v.a, l)}</svg><b>${esc(N[id] || id)}</b><small>${ZEIT[v.a].n}, Stufe ${l}</small><span style="color:${n ? FARBEN[farbeVon(n)].c : "var(--dim)"}">${n ? sternSvg(n) + " " + sternName(n) : "noch kein Stern"}</span></div>`; }).join("")}</div>${truheHtml(chrJahr)}`;
  $("#chronik").classList.add("on"); malHoefe($("#chrB")); $("#chrX").focus({preventScroll: true});
}
document.addEventListener("click", e => { const t = e.target.closest("[data-chronik],[data-chrj],#chrX"); if (!t) { if (e.target.id === "chronik") e.target.classList.remove("on"); return; } if (t.id === "chrX") $("#chronik").classList.remove("on"); else zeigeChronik(+t.dataset.chrj || now.getFullYear()); });
document.addEventListener("keydown", e => { if (e.key === "Escape") $("#chronik").classList.remove("on"); });
// ---------- Ruhmeshalle: „Du gegen dich“ und Siege. Nur Ansicht, speichert nichts. Rechnung in ruhm.js ----------
let ruTab = "du", ruZeit = "woche";
const EVNAME = [["mond:", "🌕", "Vollmond"], ["sai:", "🗓️", "Großes Event"], ["winter", "🎄", "Winterfest"], ["wende", "🎆", "Jahreswende"], ["finale", "💰", "Monatsfinale"], ["comeback", "⚔️", "Rückkehr des Kriegers"], ["momentum", "🔥", "Momentum"]];
const ruZ = (x, id) => id === "xp" ? String(Math.round(x)).replace(/\B(?=(\d{3})+$)/g, ".") : String(Math.round(x * 10) / 10).replace(".", ",");
const ruMon = iso => new Date(iso.slice(0, 7) + "-15T12:00:00").toLocaleDateString("de-DE", {month: "long"});
function ruDu(){
  const W = ruZeit === "woche", r = W ? woche(state.extra) : monat(state.extra), da = r.z.filter(x => !x.leer), gut = da.filter(x => x.u !== "unter").length, TG = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"];
  const kopf = !da.length ? (r.z.length ? "Hier steht noch nichts. Der erste Eintrag eröffnet den Vergleich." : W ? "Der Vergleich beginnt nach deiner ersten ganzen Woche." : "Der Vergleich beginnt mit deinem zweiten Monat.")
    : (gut === da.length ? (da.length === 1 ? "Auf oder über" : `In allen ${da.length} Bereichen auf oder über`) : `In ${gut} von ${da.length} Bereichen auf oder über`) + (W ? " deinem Schnitt" : " dem letzten Monat") + (gut * 2 < da.length ? ". Ruhigere Phasen gehören dazu." : "");
  const info = !r.z.length ? "" : W ? `${r.tage === 1 ? "Montag" : `Montag bis ${TG[r.tage - 1]}`}, verglichen mit den gleichen Tagen ${r.wochen === 1 ? "der letzten Woche" : `der letzten ${r.wochen} Wochen`}. Heute zählt schon mit.`
    : `1. bis ${r.tag}. ${ruMon(r.m0)}, verglichen mit ${r.kurz ? `dem ganzen ${ruMon(r.p0)} (${r.kurz} Tage)` : `den gleichen Tagen im ${ruMon(r.p0)}`}.${r.ab ? ` Deine Einträge beginnen am ${deOf(r.ab)}.` : ""} Heute zählt schon mit.`;
  const zeile = x => { const top = Math.max(x.jetzt, x.alt) * 1.08 || 1; return `<li class="${x.u}"><b>${x.ic} ${x.n}</b><span class="w">${ruZ(x.jetzt, x.id)}</span><div class="rub" aria-hidden="true"><i style="width:${(x.jetzt / top * 100).toFixed(1)}%"></i><u style="left:${(x.alt / top * 100).toFixed(1)}%"></u></div><small>${W ? `Schnitt ${ruZ(x.alt, x.id)} · letzte Woche ${ruZ(x.zuvor, x.id)}` : `${ruMon(r.p0)}: ${ruZ(x.alt, x.id)}`}</small><small class="s">${x.u === "ueber" ? `▲ ${ruZ(x.jetzt - x.alt, x.id)} mehr` : x.u === "gleich" ? "= gleichauf" : `noch ${ruZ(x.fehlt, x.id)}`}</small></li>`; };
  const leer = r.z.filter(x => x.leer).map(x => x.n), B = bestwerte(state.extra), mo = montag(todayIso);
  const wann = b => b.art === "tag" ? (b.d === todayIso ? "heute" : deOf(b.d)) : b.art === "woche" ? (b.d === mo ? "diese Woche, läuft noch" : `Woche ab ${deOf(b.d)}`) : b.art === "monat" ? (b.d === todayIso.slice(0, 7) ? "dieser Monat, läuft noch" : `${ruMon(b.d)} ${b.d.slice(0, 4)}`) : b.d >= addDays(todayIso, -1) ? "läuft gerade" : `bis ${deOf(b.d)}`;
  return `<div class="ruz" role="group" aria-label="Zeitraum">${[["woche", "Diese Woche"], ["monat", "Dieser Monat"]].map(([k, n]) => `<button type="button" class="btn sm${ruZeit === k ? " on" : ""}" aria-pressed="${ruZeit === k}" data-ruhmz="${k}">${n}</button>`).join("")}</div>
    <p class="ruk">${kopf}</p><small>${info}</small>${da.length ? `<ul class="ruz2">${da.map(zeile).join("")}</ul><p class="rul">Der weiße Strich ist ${W ? "dein Schnitt" : `der ${ruMon(r.p0)}`}.${leer.length ? ` Noch ohne Einträge: ${leer.join(", ")}.` : ""}</p>` : ""}
    ${B.length ? `<h3>Deine Bestwerte <small>über alle Jahre</small></h3><div class="rug">${B.map(b => `<div><span class="i">${b.ic}</span><b>${b.n}</b><small>${wann(b)}</small><span class="v">${ruZ(b.v, b.einheit === "XP" ? "xp" : "")}${b.einheit === "XP" ? " XP" : b.art === "serie" ? (b.v === 1 ? " Tag" : " Tage") : "×"}</span></div>`).join("")}</div>` : ""}`;
}
function ruSiege(){
  const ym = todayIso.slice(0, 7), ib = D.ibosses.map(b => ({...b, dmg: ibDamage(b)})).sort((a, b) => a.month < b.month ? 1 : -1), sieg = ib.filter(b => b.dmg >= b.hp), lauf = ib.find(b => b.month === ym && b.dmg < b.hp), rev = ib.filter(b => b.month < ym && b.dmg < b.hp);
  const karte = (ic, n, t, v, aus) => `<div class="${aus ? "aus" : ""}"><span class="i">${ic}</span><b>${esc(n)}</b><small>${esc(t)}</small><span class="v">${v}</span></div>`, mj = b => `${MNAME(b.month)} ${b.month.slice(0, 4)}`;
  const wb = state.extra.weeks.filter(w => w.boss === "✅").reverse(), wAlle = state.extra.weeks.filter(w => w.boss !== "⏳").length;
  const ev = EVNAME.map(([k, ic, n]) => { const L = [...new Map(Object.entries(D.evClaim).filter(([id]) => id.startsWith(k)).map(([id, c]) => [k.endsWith(":") ? id.replace(/:[^:]*$/, "") : id, c.d || ""])).values()].sort(); return {ic, n, z: L.length, d: L[L.length - 1]}; }).filter(e => e.z);
  const et = Object.keys(D.yg || {}).sort().reverse().flatMap(y => ((D.yg[y] || {}).goals || []).map(g => ({y, g, d: (g.ms || []).filter(m => m.t && m.d).length, n: (g.ms || []).filter(m => m.t).length}))).filter(x => x.n);
  // v118, Punkt 5 der Liste: Das Denkmal des Jahresziels steht als Bild bei seinen Etappen, im Bauabschnitt, den auch das Dorf zeigt
  const dkm = {}; Object.keys(D.yg || {}).forEach(y => denkJetzt(+y).forEach(x => { dkm[y + ":" + x.gid] = x; }));
  const C = D.ui.chronik || {}, sa = Object.keys(C).map(Number).filter(j => j < now.getFullYear()).sort((a, b) => b - a);
  // v118, Punkt 6 der Liste: Jeder besiegte Monatsboss steht als kleine Figur in der Sammlung, die übrigen als Umriss. sieg ist nach Monat absteigend sortiert
  const wAlle9 = Object.keys(BOSSNAME), wHat = new Map(); sieg.forEach(b => { const k = bossFigur(b); wHat.set(k, [...(wHat.get(k) || []), b]); });
  const teil = (t, k, inhalt, leer) => `<h3>${t}${k ? ` <small>${k}</small>` : ""}</h3>${inhalt ? `<div class="rug">${inhalt}</div>` : `<p class="pnote">${leer}</p>`}`;
  return teil("Monatsbosse", sieg.length ? `${sieg.length} besiegt` : "", (lauf ? karte(lauf.ic, lauf.name, "Kampf läuft", `${ruZ(lauf.dmg)}/${lauf.hp}`, 1) : "") + sieg.map(b => karte(b.ic, b.name, "besiegt im " + mj(b), "🏆")).join("") + rev.map(b => karte(b.ic, b.name, "Revanche möglich, " + mj(b), `${ruZ(b.dmg)}/${b.hp}`, 1)).join(""), "Noch kein Monatsboss gewählt. Den Kampf startest du unter Interessen-Boss.")
    + `<h3>Wächter-Sammlung <small>${wHat.size} von ${wAlle9.length}</small></h3><div class="ruwr">${wAlle9.map(k => { const L = wHat.get(k), n = BOSSNAME[k][0].toUpperCase() + BOSSNAME[k].slice(1); return `<figure${L ? ` title="${esc(n)}, zuletzt besiegt im ${mj(L[0])}"` : ` class="zu"`}><img class="ruw" src="img/boss/${k}_k.webp?b=1" width="72" height="72" alt="" loading="lazy"><figcaption><b>${L ? esc(n) : "???"}</b><small>${L ? `${L.length}× besiegt` : "noch offen"}</small></figcaption></figure>`; }).join("")}</div>`
    + teil("Wochenbosse", wAlle ? `${wb.length} von ${wAlle} Wochen` : "", wb.slice(0, 8).map(w => karte("⚔️", `Woche ab ${deOf(w.a)}`, `${ruZ(w.xp, "xp")} XP, alle 4 Ziele`, "✓")).join(""), "Der erste Sieg kommt mit einer Woche, in der alle 4 Wochenziele stehen.") + (wb.length > 8 ? `<p class="rul">und ${wb.length - 8} weitere davor</p>` : "")
    + teil("Events", ev.length ? `${ev.reduce((s, e) => s + e.z, 0)} geschafft` : "", ev.map(e => karte(e.ic, e.n, e.d ? "zuletzt " + deOf(e.d) : "geschafft", e.z + "×")).join(""), "Noch kein Event abgeholt.")
    + (et.length ? teil("Etappen der Jahresziele", "", et.map(x => { const m = dkm[x.y + ":" + x.g.id]; return karte(m ? `<img class="rudk" src="${denkBild(m.art, m.zeigt)}" width="56" height="56" alt="" loading="lazy">` : x.g.ic || "🎯", x.g.title, m ? `${DENKNAME[m.art]} · ${x.y}` : String(x.y), `${x.d}/${x.n}`, !x.d); }).join(""), "") : "")
    + (sa.length ? teil("Frühere Saisons", "", sa.map(j => { const s = C[j], st = Object.keys(s.g).reduce((q, id) => q + sterneAus(s.g[id]), 0); return karte("🏰", j === JAHR0 ? "Prolog 2026" : "Saison " + j, `Rathaus ${(s.g.rathaus || [1])[0]}, ${ruZ(s.xp, "xp")} XP`, `⭐ ${st}`); }).join(""), "") : "");
}
function zeigeRuhm(){
  if (!state.extra) return;
  $("#ruB").innerHTML = `<div class="chrj" role="group" aria-label="Bereich">${[["du", "Du gegen dich"], ["liga", "Liga"], ["pfad", "Fleißpfad"], ["siege", "Siege"]].map(([k, n]) => `<button type="button" class="btn sm${ruTab === k ? " on" : ""}" aria-pressed="${ruTab === k}" data-ruhm="${k}">${n}</button>`).join("")}</div>${ruTab === "du" ? ruDu() : ruTab === "liga" ? dorfui.ligaHtml() : ruTab === "pfad" ? dorfui.pfadHtml() : ruSiege()}`;
}
// v140 (Wunsch Ramsis, 31.12.2026): Im neuen Layout ist die Ruhmeshalle eine normale Seite der Arena. Liga und Fleißpfad haben dort eigene Reiter
const ruhmSeite = () => { const siege = ruTab === "siege"; return `<div class="chrj" role="group" aria-label="Bereich">${[["du", "Du gegen dich"], ["siege", "Siege"]].map(([k, n]) => `<button type="button" class="btn sm${siege === (k === "siege") ? " on" : ""}" aria-pressed="${siege === (k === "siege")}" data-ruhm="${k}">${n}</button>`).join("")}</div>${siege ? ruSiege() : ruDu()}`; };
document.addEventListener("click", e => {
  const R = $("#ruhm"), t = e.target.closest("[data-ruhm],[data-ruhmz],#ruX"); if (!t) { if (e.target === R) R.classList.remove("on"); return; }
  if (t.id === "ruX") { R.classList.remove("on"); document.querySelector("#bcards [data-ruhm]")?.focus({preventScroll: true}); return; }
  const neu = !R.classList.contains("on"); if (t.dataset.ruhmz) ruZeit = t.dataset.ruhmz; else ruTab = t.dataset.ruhm;
  zeigeRuhm(); R.classList.add("on"); if (neu) { R.scrollTop = 0; $("#ruX").focus({preventScroll: true}); } else R.querySelector(t.dataset.ruhmz ? `[data-ruhmz=${ruZeit}]` : `[data-ruhm=${ruTab}]`)?.focus({preventScroll: true});
});
document.addEventListener("keydown", e => { if (e.key === "Escape") $("#ruhm").classList.remove("on"); });
const DORFN = {rathaus: "Rathaus", bib: "Bibliothek", akad: "Akademie", wunder: "Wunderkammer", oper: "Oper", halle: "Trainingshalle", arena: "Arena", dojo: "Dojo", schatz: "Schatzkammer", farm: "Farm", brunnen: "Brunnen", bank: "Bank", radio: "Radio", kino: "Kino", festung: "Kriegsfestung"};
let buehne = null, bauLauf = false, bauWeiter = null, klang = null;
const dorfBild = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error("Bild fehlt")); i.src = u; });
// Große Fassung (img/<zeit>/hd) für den Vollbild-Ausbau. Fehlt sie oder dauert sie zu lange, reicht die Dorf-Fassung.
const dorfGross = (a, n) => Promise.race([dorfBild(bildUrl(a, "hd/" + n)), new Promise((_, no) => setTimeout(() => no(new Error("Zeit")), 6000))]).catch(() => dorfBild(bildUrl(a, n)));
const umweltBilder = {};
// Bühnenbild und Bewohner eines Zeitalters; alles davon ist Beiwerk, der Ausbau läuft auch ohne
async function ladeUmwelt(a){
  if (umweltBilder[a]) return umweltBilder[a];
  const leer = u => dorfBild(u).catch(() => null), [bo, ...leute] = await Promise.all([leer(bildUrl(a, "buehne")), ...[0, 1, 2, 3].map(i => leer(bildUrl(a, "leute_" + i)))]);
  const x = {bo: bo || await leer(bildUrl(a, "boden")), voll: !!bo, leute}; if (bo && leute.every(Boolean)) umweltBilder[a] = x; return x;
}
function bauFenster(){
  if ($("#bau")) return;
  const el = document.createElement("div"); el.id = "bau"; el.hidden = true; el.setAttribute("role", "dialog"); el.setAttribute("aria-modal", "true"); el.setAttribute("aria-label", "Ausbau");
  el.innerHTML = `<canvas></canvas><div class="bk"><div><b id="bauN"></b><span id="bauZ"></span></div><button type="button" id="bauTon" aria-pressed="false">Ton an</button></div><div id="bauS" aria-live="polite"></div><div id="bauF"><div><p>Neues Zeitalter</p><b></b><p></p></div></div><div class="bu"><button type="button" id="bauM" hidden></button><button type="button" id="bauX">Zum Dorf</button></div>`;
  document.body.appendChild(el);
  klang = klaenge();
  const tonB = v => { klang.schalte(v); $("#bauTon").textContent = v ? "Ton aus" : "Ton an"; $("#bauTon").setAttribute("aria-pressed", v); }; if (tonAn()) tonB(true); tonHoert(tonB);
  $("#bauTon").onclick = () => tonSchalte(!tonAn());
  $("#bauX").onclick = () => { if (bauLauf) return; el.hidden = true; buehne.aus = true; document.documentElement.classList.remove("bauoffen"); renderBase(); if (celeQ.length) nextCele(); };
  $("#bauM").onclick = () => { if (!bauLauf && bauWeiter) spielBau(bauWeiter); };
  el.addEventListener("keydown", e => { if (e.key === "Escape") $("#bauX").click(); });
}
const blinke = (el, t) => { el.textContent = t; el.classList.remove("an"); void el.offsetWidth; el.classList.add("an"); };
async function spielBau({id, von, bis}){ // Gebäude: von/bis = Stufen, id "land": von/bis = Zeitalter des Umlands
  if (bauLauf || !loaded) return; bauLauf = true; bauWeiter = null;
  if (id.startsWith("denk-")) return spielDenk(id.slice(5), von, bis);
  const land = id === "land", geb = land ? "rathaus" : id, d0 = dorfStand(), u0 = umlandJetzt(), u1 = land ? bis : u0;
  const A = ansicht(land ? d0.s.rathaus || 1 : von), B = land ? A : ansicht(bis), wechsel = A.a !== B.a;
  try {
    const nA = geb + "_" + A.nr, nB = geb + "_" + B.nr;
    const [alt, neu, uA, uB] = await Promise.all([dorfGross(A.a, nA), dorfGross(B.a, nB), ladeUmwelt(u0), ladeUmwelt(u1)]);
    bauFenster(); const el = $("#bau"); el.hidden = false; document.documentElement.classList.add("bauoffen"); el.classList.add("lauf"); $("#bauM").hidden = true;
    if (!buehne) buehne = new Buehne(el.querySelector("canvas"), n => klang.spiel(n)); buehne.aus = false; buehne.geb = geb; buehne.mass();
    const farbe = z => el.style.setProperty("--licht", LOOK[z].licht), zeile = (a, st) => { $("#bauZ").textContent = land ? "Umland: " + LOOK[a].n : `${LOOK[a].n}, Stufe ${st}`; }; farbe(land ? u0 : A.a);
    $("#bauN").textContent = land ? "Dein Dorf" : DORFN[geb]; zeile(land ? u0 : A.a, von); $("#bauS").classList.remove("an"); $("#bauF").classList.remove("an");
    [[u0, uA], [u1, uB]].forEach(([z, u]) => { const k = LOOK[z].id; (buehne.umwelt = buehne.umwelt || {})[k] = u.voll ? u.bo : null; buehne.boden[k] = u.bo; buehne.leute[k] = u.leute; }); buehne.feuer = (FEUER[LOOK[A.a].id] || {})[nA] || []; buehne.feuerArt = LOOK[A.a].id; buehne.zeige(alt, LOOK[u0].id);
    buehne.beimWechsel = () => farbe(land ? u1 : B.a);
    buehne.beimLanden = () => {
      const z = land ? u1 : B.a; buehne.feuer = (FEUER[LOOK[B.a].id] || {})[nB] || []; buehne.feuerArt = LOOK[B.a].id;
      if (land || wechsel) { const f = $("#bauF"), p = f.querySelectorAll("p"); p[0].textContent = land ? "Neues Zeitalter fürs Umland" : DORFN[geb] + ", Stufe " + bis; f.querySelector("b").textContent = LOOK[z].n; p[1].textContent = LOOK[z].text; f.classList.remove("an"); void f.offsetWidth; f.classList.add("an"); }
      else blinke($("#bauS"), "Stufe " + bis);
      zeile(z, bis);
      // Gezeigte Stufe merken: Stand frisch holen, falls inzwischen ein anderes Gerät gespeichert hat
      const d = dorfStand(), x = land ? {...d, u: Math.max(bis, d.u || 0), uw: -1} : {...d, s: {...d.s, [id]: Math.max(bis, d.s[id] || 1)}};
      if (dorfVor) { dorfVor = x; render(); } else { D.ui.geb = x; save(null); }
    };
    await new Promise(ok => setTimeout(ok, 350));
    await (land ? buehne.umland(LOOK[u1].id) : wechsel ? buehne.sprung(neu, LOOK[B.a].id, true) : buehne.stufe(neu));
    const n = document.querySelector('#village [data-bau^="rathaus:"]') || document.querySelector(`#village [data-bau^="${id}:"]`) || document.querySelector('#village [data-bau^="land:"]') || document.querySelector("#village [data-bau]");
    if (n) { const [i, v, b] = n.dataset.bau.split(":"); bauWeiter = {id: i, von: +v, bis: +b}; $("#bauM").textContent = i === "land" ? "Neues Zeitalter fürs Umland" : i === id ? "Weiter ausbauen" : `Nächstes: ${DORFN[i]}`; $("#bauM").hidden = false; }
  } catch (e) { toast("Bild konnte nicht geladen werden. Bitte später nochmal."); }
  finally { bauLauf = false; const el = $("#bau"); if (el) { el.classList.remove("lauf"); if (!el.hidden) (bauWeiter ? $("#bauM") : $("#bauX")).focus({preventScroll: true}); } }
}
// Denkmal: je geschaffter Monats-Etappe ein Bauabschnitt, gleiche Bühne wie bei den Gebäuden
async function spielDenk(gid, von, bis){
  const x = denkJetzt().find(q => q.gid === gid), u0 = umlandJetzt(), hol = n => dorfBild(denkBild(x.art, n, true)).catch(() => dorfBild(denkBild(x.art, n)));
  try {
    const [alt, neu, u] = await Promise.all([hol(von), hol(bis), ladeUmwelt(u0)]);
    bauFenster(); const el = $("#bau"), k = LOOK[u0].id; el.hidden = false; document.documentElement.classList.add("bauoffen"); el.classList.add("lauf"); $("#bauM").hidden = true;
    if (!buehne) buehne = new Buehne(el.querySelector("canvas"), n => klang.spiel(n)); buehne.aus = false; buehne.geb = "rathaus"; buehne.mass(); el.style.setProperty("--licht", "#ffd166");
    $("#bauN").textContent = DENKNAME[x.art]; $("#bauZ").textContent = `${x.titel}, Etappe ${von} von 12`; $("#bauS").classList.remove("an"); $("#bauF").classList.remove("an");
    (buehne.umwelt = buehne.umwelt || {})[k] = u.voll ? u.bo : null; buehne.boden[k] = u.bo; buehne.leute[k] = u.leute; buehne.feuer = []; buehne.feuerArt = k; buehne.zeige(alt, k); buehne.beimWechsel = () => {};
    buehne.beimLanden = () => { blinke($("#bauS"), `Etappe ${bis} von 12`); $("#bauZ").textContent = `${x.titel}, Etappe ${bis} von 12`; const j = denkJahr(), d = D.ui.denk || {}; D.ui.denk = {...d, [j]: {...d[j], [gid]: Math.max(bis, (d[j] || {})[gid] || 0)}}; save(null); };
    await new Promise(ok => setTimeout(ok, 350)); await buehne.stufe(neu);
    const n = document.querySelector("#village [data-bau]"); if (n) { const [i, v, b] = n.dataset.bau.split(":"); bauWeiter = {id: i, von: +v, bis: +b}; $("#bauM").textContent = "Weiter ausbauen"; $("#bauM").hidden = false; }
  } catch (e) { toast("Bild konnte nicht geladen werden. Bitte später nochmal."); }
  finally { bauLauf = false; const el = $("#bau"); if (el) { el.classList.remove("lauf"); if (!el.hidden) (bauWeiter ? $("#bauM") : $("#bauX")).focus({preventScroll: true}); } }
}
document.addEventListener("dorf-bau", e => spielBau(e.detail));
document.addEventListener("denkmal", () => $("#ygsec").scrollIntoView({behavior: "smooth", block: "start"}));
// Vom Gebäude zur Rubrik (Ramsis 28.12.2026): zweiter Tipp aufs Gebäude oder auf seine Karte, oder der Knopf in der Karte.
// [Bereich der Seite, Anfang der Aktion in „Eintragen“]. Fehlt die Aktion (umbenannt oder gelöscht), bleibt es beim Bereich.
const RUBZIEL = {rathaus: ["entry"], bib: ["lib"], akad: ["studsec"], wunder: ["entry", "Cardistry geübt"], dojo: ["dayplan"], schatz: ["inv"], radio: ["entry", "Podcast"], oper: ["entry", "Vortrag geübt"], halle: ["entry", "Krafttraining"], arena: ["entry", "Ausdauertraining"], farm: ["entry", "Ernährungsgewohnheit"], festung: ["cocsec"], brunnen: ["brunsec"], bank: ["banksec"]};
let zielUhr = 0;
function zurRubrik(id){
  if (id === "kino") return openKino();
  if (id === "schatz" && raum.an()) return raum.geh("geld", "gold", {tief: true}); // in den Raum Geld, nicht zu „Eintragen“
  const fenster = (id === "brunnen" || id === "bank") && $(`#bc-${id} [data-alltag]`) || id === "arena" && $("#bc-arena [data-ruhm]"); if (fenster) return fenster.click(); // Arena ab 2027: Liga in der Ruhmeshalle
  const [sek, akt] = RUBZIEL[id] || [], el = sek && $("#" + sek); if (!el) return;
  const u = layUnits().find(x => x.sec === el); if (u && D.ui.col[u.key]) { layOpen(u.key, true); save(null); }
  if (id === "festung") renderCoc();
  const knopf = akt && [...el.querySelectorAll(".abtn")].find(x => (x.dataset.a || "").startsWith(akt)), sanft = matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
  (knopf || el).scrollIntoView({behavior: sanft, block: knopf ? "center" : "start"});
  if (knopf) { knopf.classList.add("ziel"); clearTimeout(zielUhr); zielUhr = setTimeout(() => document.querySelectorAll(".abtn.ziel").forEach(x => x.classList.remove("ziel")), 2600); }
}
document.addEventListener("rubrik", e => zurRubrik(e.detail));

// ---------- Heute dran: Fenster beim Öffnen (Wunsch Ramsis 26.12.) ----------
// Standard: beim ersten Öffnen am Tag auf jedem Gerät. Umschaltbar auf jedes Öffnen (D.settings.heuteFenster = "tag" | "immer" | "aus").
let heuteWeg = 0, fensterVersuch = 0;
const heuteArt = () => D.settings.heuteFenster || "tag";
function fensterBeimOeffnen(){ // ab 20 Uhr der Tagesabschluss, sonst die Aufgaben von heute
  // Läuft gerade eine Feier, das Erwachen oder ein Ausbau, kommt das Fenster gleich danach
  if (document.querySelector("#awake.on,#cele.on,#loot.on,#bau:not([hidden])")) { if (fensterVersuch++ < 60) setTimeout(fensterBeimOeffnen, 3000); return; }
  fensterVersuch = 0;
  if (loaded && serverSeen && !state.preview && state.extra && !document.querySelector("#awake.on,#cele.on,#loot.on,#bau:not([hidden])") && alltag.abendFenster()) return;
  heuteFenster();
}
function heuteFenster(){
  if (!loaded || !serverSeen || state.preview || !state.extra || heuteArt() === "aus" || document.querySelector("#awake.on,#heute.on,#cele.on,#loot.on,#bau:not([hidden])")) return;
  if (heuteArt() === "tag") { try { if (localStorage.getItem("sys_heute") === todayIso) return; } catch (e) {} }
  const L = state.extra.tasks.filter(t => !t.done && t.due && t.due <= todayIso); if (!L.length && !dorfui.mondZeile() && !dorfui.saisonZeile()) return;
  try { localStorage.setItem("sys_heute", todayIso); } catch (e) {}
  zeigeHeute(); $("#heute").classList.add("on"); $("#heuteX").focus({preventScroll: true});
}
function zeigeHeute(){
  const off = state.extra.tasks.filter(t => !t.done && t.due && t.due <= todayIso), heute = off.filter(t => t.due === todayIso).sort((a, b) => b.frog - a.frog), alt = off.filter(t => t.due < todayIso).sort((a, b) => b.due.localeCompare(a.due)), P = D.plans[todayIso];
  const zeile = (t, cls) => `<li class="${cls}"><button type="button" class="hk" data-hd="${esc(t.id)}" aria-label="Erledigt: ${esc(t.t)}"></button><span>${t.frog ? "🐸 " : ""}${esc(t.t)}${cls === "od" ? `<small>seit ${deOf(t.due).slice(0, 6)}</small>` : t.rep ? `<small>🔁 ${esc(repTxt(t))}</small>` : ""}</span></li>`;
  const ev = ((D.cal || {}).ev || []).filter(x => x.d === todayIso && !x.canceled && !x.all).sort((a, b) => (a.s || "").localeCompare(b.s || "")).slice(0, 4);
  $("#heT").textContent = new Date(todayIso + "T12:00:00").toLocaleDateString("de-DE", {weekday: "long", day: "numeric", month: "long"});
  $("#heB").innerHTML = dorfui.saisonZeile() + dorfui.mondZeile() + (heute.length ? `<h3>Heute dran <small>${heute.length}</small></h3><ul>${heute.map(t => zeile(t, "hd")).join("")}</ul>` : `<p class="heok">Für heute ist alles abgehakt. 🎉</p>`)
    + (ev.length ? `<h3>Termine</h3><ul class="hev">${ev.map(x => `<li><b>${esc(x.s)}</b><span>${esc(x.t)}</span></li>`).join("")}</ul>` : "")
    + (alt.length ? `<details${heute.length ? "" : " open"}><summary>Überfällig <small>${alt.length}</small></summary><ul>${alt.slice(0, 8).map(t => zeile(t, "od")).join("")}</ul>${alt.length > 8 ? `<p class="pnote">und ${alt.length - 8} weitere in der Aufgabenliste</p>` : ""}</details>` : "")
    + `<label class="hesel">Zeigen <select class="in" id="heArt"><option value="tag">beim ersten Öffnen am Tag</option><option value="immer">bei jedem Öffnen</option><option value="aus">nie</option></select></label>`;
  $("#heArt").value = heuteArt(); $("#hePlan").textContent = P && !P.noPlan ? "Zum Tagesplan" : "🐸 Tagesplan machen";
}
$("#heute").addEventListener("click", e => {
  if (e.target.closest("[data-alltag]")) { $("#heute").classList.remove("on"); return; }
  const zu = () => $("#heute").classList.remove("on"), hd = e.target.closest("[data-hd]");
  if (hd) { const t = D.tasks.find(x => x.id === hd.dataset.hd); if (t) { hd.closest("li").classList.add("weg"); hd.disabled = true; setTimeout(() => { completeTask(t); zeigeHeute(); }, 280); } return; }
  if (e.target.id === "hePlan") { zu(); $("#dayplan").scrollIntoView({behavior: "smooth", block: "start"}); }
  else if (e.target.id === "heuteX" || e.target.id === "heute") zu();
});
$("#heute").addEventListener("change", e => { if (e.target.id === "heArt") { D.settings.heuteFenster = e.target.value; save("Gespeichert"); } });
document.addEventListener("keydown", e => { if (e.key === "Escape") $("#heute").classList.remove("on"); });
// „Bei jedem Öffnen“ heißt auch: nach mindestens 20 Minuten Pause zurück in die App
document.addEventListener("visibilitychange", () => { if (document.hidden) heuteWeg = Date.now(); else if (heuteWeg && (Date.now() - heuteWeg > 12e5 || heuteArt() === "tag")) setTimeout(fensterBeimOeffnen, 700); });

// ---------- Saison und Erwachen ----------
const SEASON0 = new Date(2027, 0, 1);
const lvOf = xp => Math.max(1, Math.floor((1 + Math.sqrt(1 + 0.08 * Math.max(0, xp))) / 2));
const xpFor = L => 50 * L * (L - 1);
const ROMAN = ["","I","II","III","IV","V","VI","VII","VIII","IX","X"];
const find = (rows, label) => rows.find(r => (r[0]||"").trim() === label) || [];
const blocks = s => { const t = String(s||""); const f = (t.match(/█/g)||[]).length; const all = t.length || 10; return Math.round(f / all * 100); };
const RANGZ = ["I","II","III","IV","V","VI"]; // v113: Laufbahn statt E bis S (Ramsis 28.12.2026), je 10 Level ein Rang. Die Namen stehen in engine.js (RANKS)
const ALT_TITEL = new Set(["Novize", "Abenteurer", "Veteran", "Meister", "Legende"]); // v114: gestrichene Level-Titel, zwei davon hießen wie Ränge

function season(){
  const real = now >= SEASON0;
  const on = real || state.preview;
  const n = real ? now.getFullYear() - 2026 : (state.preview ? 1 : 0);
  const von = n ? (2026 + n) + "-01-01" : "", total = num(find(state.ch, "Gesamt-XP")[1]);
  const preXP = zeitraum(state.extra, "", "2027-01-01").xp;
  const xp = Math.round(on ? zeitraum(state.extra, von).xp : total);
  const L = lvOf(xp);
  const vorLv = n >= 2 ? lvOf(zeitraum(state.extra, (2025 + n) + "-01-01", von).xp) : lvOf(preXP), vorName = n >= 2 ? "Saison " + (2025 + n) : "Prolog";
  return {on, real, n, von, xp, L, cur: xp - xpFor(L), need: xpFor(L + 1) - xpFor(L), prologLv: lvOf(preXP), vorLv, vorName};
}
function renderSeason(){
  const s = season();
  const days = Math.ceil((SEASON0 - new Date(now.getFullYear(), now.getMonth(), now.getDate())) / 864e5);
  $("#sName").textContent = s.on ? `Saison ${2026 + s.n}` : "Prolog";
  $("#sInfo").textContent = s.on ? `Erwachen ${ROMAN[s.n] || s.n}${state.preview && !s.real ? " · Vorschau" : ""}` : `Testphase · noch ${days} Tage bis zum ersten Erwachen`;
  $("#sLv").textContent = (s.on ? "Saison-Level " : "Prolog-Level ") + s.L;
  $("#sXp").textContent = `${s.cur} / ${s.need} XP bis Level ${s.L + 1}`;
  $("#sBar").style.width = Math.min(100, s.cur / s.need * 100) + "%";
  $("#sNote").textContent = s.on
    ? "Das Saison-Level ist dein Rathaus und begrenzt alle Gebäude. Gesamtlevel, Gewohnheitstage und Errungenschaften laufen lebenslang weiter."
    : "Bis 31.12. testest du das System. Am 01.01.2027 beginnt die erste Saison bei Rathaus 1. Dein Prolog-Level wird dann zum ersten Prestige.";
  const stars = s.n;
  $("#pStars").innerHTML = "★".repeat(stars) + "<s>" + "★".repeat(Math.max(0, 3 - stars)) + "</s>";
  $("#pNote").textContent = s.on
    ? `${s.vorName} abgeschlossen mit Level ${s.vorLv}. Titel: „Der Erwachte“. Jedes Jahresende ein weiteres Erwachen.${(D.relics || []).length ? " Relikte: " + relicLine() + "." : ""}`
    : `Prolog-Level jetzt: ${s.prologLv}. Am 01.01. wird es zu Prestige-Stern 1 und dem Titel „Der Erwachte“, dazu wählst du ein erstes Relikt (dauerhafter Bonus).`;
  $("#pvBtn").hidden = s.real;
  $("#pvBtn").textContent = state.preview ? "Vorschau beenden" : "Vorschau: Erwachen ansehen";
  const key = "sys_awake_" + (2026 + s.n);
  let seen = false; try { seen = !!localStorage.getItem(key); } catch(e) {}
  if (s.real && loaded && serverSeen && !$("#awake").classList.contains("on") && (!seen || !(D.relics || []).some(r => r.year === 2026 + s.n) || truheBereit())) showAwake(s, key);
  return s;
}
// Relikte: dauerhafte Boni, je Erwachen eins wählbar
const RELICS = {
  joker: ["Relikt der Beständigkeit", "🕯️", "+1 Joker pro Monat für deine Streaks"],
  gelehrt: ["Relikt des Gelehrten", "📜", "+10 % XP auf Lernblöcke"],
  haendler: ["Relikt des Händlers", "⚖️", "+20 % Essenz aus allen Quellen"]
};
const relicN = id => (D.relics || []).filter(r => r.id === id).length;
function addEssenz(n, I = D.inv){ const got = Math.round(n * (1 + 0.2 * relicN("haendler"))); I.essenz = (I.essenz || 0) + got; return got; }
// v114: Ein Event gehört zu dem Jahr, in dem es endet (Entscheidung Ramsis). War es vor dem Jahreswechsel zu Ende und wird erst nach dem Neustart abgeholt, wandert die Belohnung ins Archiv des Vorjahres.
// Lootboxen zählen über D.evClaim und bleiben wie alle ungeöffneten Boxen. bis = letzter Tag des Events, ohne Angabe gilt das Inventar.
function lohnZiel(bis){ const j = todayIso.slice(0, 4), T = (D.ui.truhe || {})[j - 1]; if (!T || !bis || bis >= j + "-01-01") return D.inv; ["titles", "skins", "deko", "pets", "extras"].forEach(k => { T[k] = T[k] || []; }); return T; }
function relicLine(){ return (D.relics || []).map(r => RELICS[r.id] ? `${RELICS[r.id][1]} ${RELICS[r.id][0]} (${r.year})` : "").filter(Boolean).join(" · "); }
// v113: Neustart am ersten Erwachen (Ramsis 28.12.2026). Alles Erspielte aus dem Prolog wandert ins Archiv, D.ui.truhe = {2026: {d, essenz, seelen, titles, skins, deko, pets, extras, buys, equip, title}}.
// Gepackt wird nur mit Netz: Ein Gerät ohne Verbindung kann einen alten Stand im Speicher haben, auf dem ein anderes Gerät schon gepackt hat (für den Rest sorgt truheAusgleich in merge.js).
// Nichts wird gelöscht. Es bleiben Relikte, errechnete Titel, Belohnungen (D.inv.rewards), ungeöffnete Lootboxen sowie Joker- und Box-Käufe.
// v114: Der Neustart galt an jedem Jahreswechsel. v121 (Ramsis 29.12.2026): Die Sammlung bleibt. Gepackt wird nur noch einmal, der Prolog nach D.ui.truhe[2026].
// Ab 2028 wächst nur das Dorf neu (Stufen und Meistersterne), Tiere, Rüstungen, Kleidung, Deko, Titel, Essenz und Seelensteine bleiben im Inventar.
const TRUHE_BLEIBT = new Set(["joker", "box"]), TRUHE_PLATZ = ["umhang", "waffe", "aura", "pet", "mount", "bskin"], truheJahr = () => JAHR0;
const truheOffen = () => now >= SEASON0 && !(D.ui.truhe || {})[truheJahr()], truheBereit = () => truheOffen() && navigator.onLine !== false;
// v115 (Ramsis 29.12.2026): Ein Event zählt in das Jahr, in dem es endet. Läuft ein großes Event über den Jahreswechsel (die Prüfungsphase), bleibt in der neuen Saison,
// was davon schon abgeholt wurde. Rückgabe: die Belohnungen dieser Stufen, so wie sie gebucht wurden (D.evClaim)
function ueberJahr(){
  const j = todayIso.slice(0, 4) + "-01-01", L = [];
  try { termine(todayIso, D.termine).forEach(ev => { if (ev.von < j && ev.bis >= j) ev.ab.forEach((_, i) => { const c = D.evClaim[`${ev.key}:${i + 1}`]; if (c && c.l) L.push(c.l); }); }); } catch (e) {}
  return L;
}
function packTruhe(){
  if (!truheBereit()) return false;
  const I = D.inv, eigen = I.titles.includes(D.activeTitle), fest = new Set(Object.values(DENKUMHANG)), bleibt = I.skins.filter(s => fest.has(s)); // v118: Denkmal-Umhänge bleiben
  D.ui.truhe = {...(D.ui.truhe || {}), [truheJahr()]: {d: todayIso, essenz: I.essenz, seelen: I.seelen, titles: I.titles, skins: I.skins.filter(s => !fest.has(s)), deko: I.deko, pets: I.pets, extras: I.extras, buys: D.buys.filter(b => !TRUHE_BLEIBT.has(b.id)), equip: Object.fromEntries(TRUHE_PLATZ.map(k => [k, fest.has(D.equip[k]) ? "" : D.equip[k] || ""])), dorf: {s: D.dorf.s, k: D.dorf.k, w: D.dorf.w}, title: eigen ? D.activeTitle : ""}};
  D.inv = {...I, essenz: 0, seelen: 0, titles: [], skins: bleibt, deko: [], pets: [], extras: []};
  D.buys = D.buys.filter(b => TRUHE_BLEIBT.has(b.id));
  TRUHE_PLATZ.forEach(k => { if (!fest.has(D.equip[k])) D.equip[k] = ""; }); if (RSET[D.equip.ruest]) D.equip.ruest = ""; D.dorf = {...D.dorf, s: {}, k: {}, w: {}}; // auch die Plätze von Schmuck, Haus-Skins und Tieren im Dorf
  const T = D.ui.truhe[truheJahr()], N = D.inv, mit = {essenz: 0, seelen: 0, dinge: []}; // v115: Belohnungen aus einem Event über den Jahreswechsel bleiben in der neuen Saison
  ueberJahr().forEach(l => {
    ["essenz", "seelen"].forEach(k => { const n = Math.min(l[k] || 0, T[k] || 0); if (n > 0) { T[k] -= n; N[k] = (N[k] || 0) + n; mit[k] += n; } });
    [["skin", "skins"], ["extra", "extras"], ["titel", "titles"], ["tier", "pets"]].forEach(([k, liste]) => { const x = l[k]; if (!x || !T[liste].includes(x)) return; T[liste] = T[liste].filter(y => y !== x); N[liste].push(x); mit.dinge.push(x); TRUHE_PLATZ.forEach(p => { if (T.equip[p] === x) D.equip[p] = x; }); });
    if (l.tier) { D.buys.push(...T.buys.filter(b => b.id === l.tier)); T.buys = T.buys.filter(b => b.id !== l.tier); }
  });
  if (mit.essenz || mit.seelen || mit.dinge.length) T.mit = mit;
  if (eigen && !D.inv.titles.includes(D.activeTitle)) D.activeTitle = ""; // ein mitgenommener Titel bleibt angelegt
  return true;
}
function showAwake(s, key){
  const year = 2026 + s.n, has = (D.relics || []).some(r => r.year === year), woher = year === 2027 ? "aus dem Prolog" : "aus der Zeit davor";
  const offer = Object.keys(RELICS);
  let pick = null;
  $("#awBody").innerHTML = `<p class="sys" style="color:var(--ice);font-size:20px">[System] Saison ${year} beginnt.</p><p>${s.vorName} abgeschlossen: <b>Level ${s.vorLv}</b>.</p><p>Belohnung: <b style="color:var(--gold)">Prestige-Stern ${s.n}</b>${year === 2027 ? " und der Titel <b>„Der Erwachte“</b>" : ""}.</p>` +
    (has ? `<p>Gewähltes Relikt: <b>${esc(relicLine())}</b></p>` : `<p><b>Wähle ein Relikt.</b> Es wirkt dauerhaft; mit jedem Erwachen kommt eins dazu.</p><div class="relics">${offer.map(id => `<button type="button" class="relic" data-relic="${id}"><span class="ri">${RELICS[id][1]}</span><b>${RELICS[id][0]}</b><small>${RELICS[id][2]}${relicN(id) ? " · hast du schon " + relicN(id) + "x" : ""}</small></button>`).join("")}</div>${key ? "" : `<p style="color:var(--dim)">Vorschau: Die Wahl wird erst am 01.01. gespeichert.</p>`}`) +
    (!(D.ui.truhe || {})[JAHR0] ? key && navigator.onLine === false ? `<p style="color:var(--dim)"><b>Neustart:</b> Du bist gerade offline. Dein Inventar ${woher} bleibt liegen, bis die App wieder verbunden ist. Dann kommt dieses Fenster noch einmal.</p>` : `<p style="color:var(--dim)"><b>Neustart:</b> Mit dem Annehmen wandert dein Inventar ${woher} in die Chronik (Tiere, Kleidung, Dorf-Extras, Deko, gekaufte und gewonnene Titel, Essenz, Seelensteine). Die Saison beginnt leer, nichts wird gelöscht. Offene Belohnungen und ungeöffnete Lootboxen bleiben.${ueberJahr().length ? " Was du in der laufenden Prüfungsphase schon abgeholt hast, bleibt auch: Sie endet erst im neuen Jahr und zählt deshalb zur neuen Saison." : ""}</p>` : year > 2027 ? `<p style="color:var(--dim)"><b>Deine Sammlung bleibt:</b> Tiere, Rüstungen, Kleidung, Deko, Titel, Essenz und Seelensteine nimmst du mit in die Saison ${year}. Jedes Zeitalter, das ein Gebäude schon erreicht hat, bleibt als Aussehen wählbar.</p>` : "") +
    `<p style="color:var(--dim)">Rathaus, Gebäude und Meistersterne beginnen neu bei 1. Dein altes Dorf steht in der Chronik im Rathaus. Gewohnheitstage, Errungenschaften, dein Gesamtlevel und dein Rang bleiben erhalten: Sie zählen über alle Jahre.</p>`;
  const ok = $("#awOk");
  ok.disabled = !has && !!key;
  $("#awBody").querySelectorAll("[data-relic]").forEach(b => b.onclick = () => {
    pick = b.dataset.relic;
    $("#awBody").querySelectorAll("[data-relic]").forEach(x => x.classList.toggle("on", x === b));
    ok.disabled = false;
  });
  $("#awake").classList.add("on");
  ok.onclick = () => {
    const neu = key && pick && !(D.relics || []).some(r => r.year === year);
    if (neu) D.relics = [...(D.relics || []), {id: pick, year, from: todayIso}];
    const leer = !!key && (has || !!pick) && packTruhe(); // v113: erst mit dem Annehmen, nie in der Vorschau
    if (neu || leer) save(neu ? RELICS[pick][0] + " gewählt" : "Dein Inventar liegt jetzt in der Chronik");
    $("#awake").classList.remove("on");
    if (key && (has || pick)) { try { localStorage.setItem(key, "1"); } catch(e) {} }
  };
  ok.focus();
}
$("#pvBtn").addEventListener("click", () => {
  dorfVor = null;
  state.preview = !state.preview;
  try { localStorage.removeItem("sys_base"); } catch(err) {}
  render();
  if (state.preview) showAwake(season(), null);
});

// ---------- Hauptanzeige ----------
const STATS = [["Körper","STR"],["Geist","INT"],["Auftreten","CHA"],["Disziplin","WIL"]];
// Tägliche Quests: 2 feste, 3 wechselnde. Bevorzugt kommt dran, was am längsten nicht gemacht wurde.
// v144: „Sport gemacht“ und eigene Aktionen der Kategorie Training zählen überall als Training (fehlte bei der Quest „Bewegung“)
const sportFrei = a => /^Sport gemacht/.test(a) || !/^(Krafttraining|Ausdauertraining)$/.test(a) && D.actions.some(x => x.name === a && x.type === "Training");
const QPOOL = {
  bew: ["Bewegung: Training oder Dehnen", a => /training|Dehnen/i.test(a) || sportFrei(a), "Dehnen (10 Min)", true],
  plan: ["Tagesplanung gemacht", a => a === "Tagesplanung gemacht", "Tagesplanung gemacht", true],
  lern: ["Ein Lernblock (30 Min)", a => a.startsWith("Lernblock"), "Lernblock (30 Min)"],
  ern: ["Ernährungsgewohnheit gehalten", a => a.startsWith("Ernährungsgewohnheit"), "Ernährungsgewohnheit gehalten"],
  abend: ["Abendroutine", a => a.startsWith("Abendroutine"), "Abendroutine (Zähne, Zwischenräume, Gesicht)"],
  pod: ["Einen Podcast hören", a => a.startsWith("Podcast"), "Podcast gehört"],
  nagel: ["Ein Tagesabschnitt ohne Nägelkauen", a => /^(Tagesabschnitt|Tag) ohne Nägelkauen/.test(a), "Tagesabschnitt ohne Nägelkauen"], // Ramsis 26.12.2026: ein ganzer Tag ist zu hoch angesetzt
  anki: ["Karteikarten / Anki", a => a.startsWith("Probefragen"), "Probefragen / Karteikarten"],
  vort: ["Vortrag laut üben", a => a.startsWith("Vortrag geübt"), "Vortrag geübt + aufgenommen"],
  trep: ["Treppe statt Lift", a => a.startsWith("Treppe"), "Treppe statt Rolltreppe/Lift"],
  mund: ["10 Minuten Mundart", a => a.startsWith("Mundart"), "Mundart (10 Min)"],
  kau: ["Einen Kau-Impuls abfangen", a => a.startsWith("Kau-Impuls"), "Kau-Impuls abgefangen"],
  wr: ["Wochenrückblick (Bosskampf)", a => a.startsWith("Wochenrückblick"), "Wochenrückblick (Bosskampf)", true]
};
const LEGACY_DQ = ["bew", "plan", "lern", "ern", "abend"];
const DAILY_N = 5;
const seeded = str => { let h = 2166136261; for (const c of str) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; }; };
let dqDirty = false;
function dailyKeys(date, create){
  if (D.dq[date]) return D.dq[date];
  if (!create || date < "2026-12-18") return LEGACY_DQ;
  const r = seeded("dq" + date), last = {};
  (state.extra ? state.extra.log : []).forEach(x => { for (const k in QPOOL) if (QPOOL[k][1](x.a) && x.d < date && (!last[k] || x.d > last[k])) last[k] = x.d; });
  const gap = k => last[k] ? Math.min(14, Math.round((new Date(date) - new Date(last[k])) / 864e5)) : 10;
  const monday = new Date(date + "T12:00:00").getDay() === 1;
  const pick = Object.keys(QPOOL).filter(k => !QPOOL[k][3]).map(k => [k, gap(k) + r() * 6]).sort((a, b) => b[1] - a[1]).slice(0, monday ? 2 : 3).map(x => x[0]);
  D.dq[date] = monday ? ["bew", "plan", "wr", ...pick] : ["bew", "plan", ...pick]; dqDirty = true;
  return D.dq[date];
}
const dailyFor = (date, create) => dailyKeys(date, create).map(k => QPOOL[k] ? [QPOOL[k][0], QPOOL[k][1], QPOOL[k][2], !!QPOOL[k][3], k] : null).filter(Boolean);

function render(){
  now = new Date(); todayIso = isoOf(now); today = deOf(todayIso);
  const r = compute(D, todayIso);
  Object.assign(state, {ch: r.ch, wo: r.wo, he: r.he, lo: r.lo, ta: r.ta, au: r.au, extra: r.extra});
  state.extra.bosstage = bossTage(); // v115: besiegte Monatsbosse zählen in der Arena
  const ch = state.ch;
  const lv = find(ch,"Gesamtlevel"), xp = find(ch,"Gesamt-XP"), nx = find(ch,"Bis zum nächsten Level");
  const level = parseInt(lv[1]) || 0;
  const ri = Math.min(5, Math.floor(level/10)), rank = RANKS[ri];
  if (loaded && serverSeen && ALT_TITEL.has(D.activeTitle) && !r.extra.badges.some(b => b.ok && b.name === D.activeTitle) && !D.inv.titles.includes(D.activeTitle)) { D.activeTitle = ""; dqDirty = true; } // v114
  const [cur, need] = String(nx[2]||"0 / 1").split("/").map(num);
  const pct = need ? Math.min(100, cur/need*100) : 0;
  $("#rank").textContent = RANGZ[ri]; $("#rank").setAttribute("font-size", [110, 104, 88][RANGZ[ri].length - 1]); $("#rangName").textContent = rank.toUpperCase(); // v113: Ziffer im Wappen, Name darunter
  $("#lvl").textContent = "LV " + level;
  const C = 2*Math.PI*138;
  $("#ring").setAttribute("stroke-dasharray", `${C*pct/100} ${C}`);
  $("#title").textContent = [D.activeTitle, rank].filter(Boolean).join(" · ");
  $("#ident").textContent = (find(ch,"Identität: Ich bin jemand, der …")[1]||"").replace(/^…\s*/,"Ich bin jemand, der ");
  $("#xpTot").textContent = xp[1] || "–";
  $("#xpNext").textContent = `${cur} / ${need} XP · noch ${Math.max(0,need-cur)} bis LV ${level+1}`;
  $("#xpBar").style.width = pct + "%";

  $("#stats").innerHTML = STATS.map(([k,ab]) => {
    const row = find(ch,k);
    return `<div class="panel stat"><div class="k">${ab} · ${esc(k)}</div><div class="v"><b>${esc(row[2]||"–")}</b><span>${esc(row[1]||0)} XP</span></div><div class="bar"><i style="width:${blocks(row[3])}%"></i></div></div>`;
  }).join("");

  // Tägliche Quest (antippen = eintragen)
  const todays = state.lo.filter(x => (x[0]||"").trim() === today).map(x => (x[1]||"").trim());
  const DQ = dailyFor(todayIso, loaded);
  const dq = DQ.map(([t,f,a,fix,k]) => [t, todays.some(f), a, fix]); dqNow = DQ;
  const dDone = dq.filter(d => d[1]).length;
  const just = new Set(dq.filter((d, i) => d[1] && lastDaily && !lastDaily[i]).map(d => d[0]));
  lastDaily = dq.map(d => d[1]);
  state.dDone = dDone;
  { const x = state.extra.days[state.extra.days.length - 1], auf = $("#kbo details"), h = todayIso >= kombo.KOMBO_AB || state.preview ? kombo.html(x, esc) : ""; if ($("#kbo").dataset.h !== h) { const o = auf && auf.open; $("#kbo").innerHTML = h; $("#kbo").dataset.h = h; if (o && $("#kbo details")) $("#kbo details").open = true; } }
  $("#dqDate").textContent = today;
  $("#daily").innerHTML = dq.map(([t,ok,a,fix], i) => `<li class="${ok?"done":""}${just.has(t)?" just":""}" data-a="${esc(a)}" data-i="${i}" role="button" tabindex="0" title="${ok ? "Antippen zum Zurücknehmen" : "Antippen zum Abhaken"}"><span class="c">${ok?"✓":""}</span><span class="t">${esc(t)}${fix ? "" : ` <small class="rot">heute</small>`}</span><span class="n">${ok?"1/1":"0/1"}</span></li>`).join("");
  $("#dqNote").innerHTML = dDone === DAILY_N ? "<b>Quest abgeschlossen.</b> Alle täglichen Aufgaben erledigt." : `${dDone} von ${DAILY_N} erledigt. Zwei Quests sind fest, drei wechseln täglich (bevorzugt, was länger liegen geblieben ist). Antippen zum Abhaken, Erledigtes antippen zum Zurücknehmen.`;

  // Bosskampf
  const wk = state.wo.slice(1).find(x => { const a = toDate(x[0]), b = toDate(x[1]); const d = new Date(now.getFullYear(), now.getMonth(), now.getDate()); return a && b && d >= a && d <= b; }) || [];
  const cw = state.extra.weeks.find(w => w.a <= todayIso && todayIso <= w.b);
  const G = cw ? cw.goals : D.settings.goals;
  const goals = [["Trainings",G.Training,wk[2]],["Lernblöcke",G.Lernblock,wk[3]],["Vortragsübung",G.Vortrag,wk[4]],["Tagesplanungen",G.Planung,wk[5]]];
  const met = goals.filter(g => num(g[2]) >= g[1]).length;
  state.met = met;
  $("#bkDate").textContent = wk[0] ? `${wk[0].slice(0,6)} bis ${wk[1].slice(0,6)}` : "";
  $("#boss").innerHTML = goals.map(([t,g,v]) => {
    const n = num(v), ok = n >= g;
    return `<li class="${ok?"done":""}"><span class="c">${ok?"✓":""}</span><span class="t">${esc(t)}</span><span class="n">${esc(String(v??0))}/${g}</span><div class="mini bar"><i style="width:${Math.min(100,n/g*100)}%"></i></div></li>`;
  }).join("");
  $("#bkNote").innerHTML = `${met} von 4 Zielen erreicht. Die Balken füllen sich von selbst mit deinen Einträgen, du musst hier nichts antippen. Besiegt ist der Boss, wenn alle 4 stehen. Belohnung beim Wochenrückblick: bis zu <b>${D.settings.baseGold} € Gold</b>, eine Lootbox und 50 XP.` + (cw && cw.dyn ? `<br><small>Ziele passen sich an deine letzten 4 Wochen an (Schnitt + 10 %).</small>` : `<br><small>Ab 21.12. passen sich die Ziele an deine letzten 4 Wochen an.</small>`);
  renderWeekly(); renderIBoss(); renderEvents();

  // Inventar
  $("#gold").textContent = find(ch,"Restgold")[1] || "–";
  $("#goldRows").innerHTML = [["Verdient","Verdient (max. Obergrenze)"],["Ausgegeben","Ausgegeben"],["Aus Streaks","Bonus aus Streaks"],["Gold-Konto","Gold-Konto"],["Übertrag","Übertrag aus Vormonaten"],["Noch offen","Noch offener Übertrag"],["Serie: Monate im Budget","Serie: Monate im Budget"]].filter(([l,k]) => find(ch,k)[1] != null).map(([l,k]) => `<div class="row"><span>${l}</span><b>${esc(find(ch,k)[1]||"–")}</b></div>`).join("");
  $("#streaks").innerHTML = [["Konsumfrei","Konsumfrei"],["Bewegung","Bewegung (Sport oder Dehnen)"],["Tagesplanung","Tagesplanung"],["Mundart","Mundart"]].map(([l,k]) => { const x = find(ch,k); return `<div class="row"><span>${l}</span><b>${esc(x[1]||0)} Tage <span style="font-size:14px">· Rekord ${esc(x[2]||0)}</span></b></div>`; }).join("") + `<div class="row"><span>Joker</span><b>${esc(find(ch,"Joker genutzt diesen Monat")[1]||"–")}</b></div>`;
  $("#items").innerHTML = `<div class="row"><span>Essenz</span><b>✦ ${D.inv.essenz}</b></div><div class="row"><span>Seelensteine</span><b>◆ ${D.inv.seelen}</b></div>` + [["Abzeichen","Abzeichen freigeschaltet"],["Bosskämpfe bestanden","Bosskämpfe bestanden"]].map(([l,k]) => `<div class="row"><span>${l}</span><b>${esc(find(ch,k)[1]||"–")}</b></div>`).join("");

  // Systemnachricht
  const odn = num(find(ch,"Überfällig")[1]);
  const left = goals.filter(g => num(g[2]) < g[1]).map(g => `${g[0]} (${Math.round((g[1]-num(g[2]))*10)/10} fehlen)`);
  let m;
  if (!D.log.length) m = "Noch keine Daten geladen. Importiere unten deine Sheet-Daten.";
  else if (dDone === 0) m = "Tägliche Quest offen. Fang mit der kleinsten an: 2 Minuten Dehnen zählen.";
  else if (left.length) m = "Bosskampf läuft. Noch offen: " + left.join(", ") + ".";
  else m = "Bosskampf bestanden. Belohnung beim Wochenrückblick abholen.";
  if (odn > 20) m += ` ${odn} Aufgaben überfällig.`;
  $("#msg").textContent = "[System] " + m;

  state.geb = gebaeude(state.extra, season().von); state.fest = festRechnung(state.extra, season().von); setzeBest(tierZeit()); pflegeBasis(); alltag.rechne();
  renderSeason();
  renderBase({geb: state.geb, chronik: D.ui.chronik || {}, jahr: season().on ? 2026 + season().n : JAHR0, dorf: dorfStand(), frei: lookFrei(), look: D.dorf.a || {}, pet: petDorf(), denk: denkJetzt(), ex: dorfui.fuersDorf(), state, find, num, blocks, season, esc, $, deko: D.inv.deko, bskin: D.equip.bskin || "", coc: cocFortInfo(), fest: state.fest, kino: {neu: (D.kinoNew || []).length, lauft: kinoList().filter(x => x.kino <= todayIso).length}});
  renderPath();
  renderEntry();
  renderPlan();
  renderTasks();
  renderWish(); regal.frisch();
  renderSpend();
  alltag.seite();
  studium.seite();
  essen.seite(); analyse.seite();
  renderTrig();
  renderWoop();
  renderHbar();
  renderYG();
  renderCoc();
  applyLayout();
  renderSleep();
  renderForms();
  renderLoot();
  renderTitles();
  renderBody();
  renderConn();
  renderRestore();
  renderLib();
  raum.zeichne();
  if (!lastSync && loaded && D.sync.url) setTimeout(() => syncNow(false), 500);
  // Neue Tages-/Wochenquests: immer über den geprüften Weg speichern, nie blind (das hat bis v83 Einträge anderer Geräte überschrieben)
  if (dqDirty && serverSeen && loaded) { dqDirty = false; dirty = true; storePend(); setTimeout(flush, 0); }
}

// ---------- Gewohnheitspfad und Errungenschaften ----------
const STAGES = [["Funke",7,"#ffd27a"],["Flamme",21,"#ff9a3c"],["Glut",40,"#ff5a3c"],["Automatik",66,"#5dffc2"],["Meister",100,"#7fdcff"],["Legende",180,"#c084ff"],["Mythos",254,"#ffd166"]];
const HABITS = [
  ["Bewegung","Training, Dehnen oder Beckenboden", a => /training|Dehnen|Beckenboden/i.test(a) || sportFrei(a)],
  ["Tagesplanung","Tagesplanung gemacht", a => a.startsWith("Tagesplanung")],
  ["Lernen","Mindestens ein Lernblock", a => a.startsWith("Lernblock")],
  ["Ernährung","Ernährungsgewohnheit gehalten", a => a.startsWith("Ernährungsgewohnheit")],
  ["Abendroutine","Abendroutine erledigt", a => a.startsWith("Abendroutine")],
  ["Nägel","Tag ohne Nägelkauen", a => a.startsWith("Tag ohne Nägelkauen")],
  ["Schlaf","Schlafziel erreicht", a => a.startsWith("Schlafziel erreicht")]
];
function habitStage(name){
  const h = HABITS.find(x => x[0] === name); if (!h) return -1;
  const days = new Set(state.lo.filter(r => h[2]((r[1]||"").trim())).map(r => r[0]));
  return stageOf(days.size).k;
}
const ACH = [
  ["Eisenwille","Krafttraining-Einheiten",[10,25,50], c => c(/^Krafttraining/)],
  ["Bücherwurm","Lernblöcke",[10,30,60], c => c(/^Lernblock/)],
  ["Stimme","Vortragsübungen",[5,15,30], c => c(/Vortrag/i)],
  ["Gipfelstürmer","Treppe statt Lift",[100,250,500], c => c(/^Treppe/)],
  ["Stratege","Tagesplanungen",[7,21,50], c => c(/^Tagesplanung/)],
  ["Bossjäger","Bosskämpfe bestanden",[1,4,10], () => num(find(state.ch,"Bosskämpfe bestanden")[1])],
  ["Asket","Rekord konsumfreie Tage",[7,30,60], () => num(find(state.ch,"Konsumfrei")[2])]
];
function stageOf(d){
  let k = -1; STAGES.forEach((s,i) => { if (d >= s[1]) k = i; });
  if (k === 6){ const st = Math.floor((d-254)/100), lo = 254 + st*100; return {k, stars:st, lo, nextName:"Mythos-Stern " + (st+1), hi: lo + 100}; }
  return {k, stars:0, lo: k >= 0 ? STAGES[k][1] : 0, nextName: STAGES[k+1][0], hi: STAGES[k+1][1]};
}
function achState(v, t){
  let r = 0; while (v >= t[2] * 2**r) r++;
  const m = 2**r, stars = t.filter(x => v >= x*m).length;
  const hi = t.find(x => v < x*m) * m, lo = stars ? t[stars-1]*m : (r ? t[2]*2**(r-1) : 0);
  return {r, stars, hi, lo};
}
function renderPath(){
  const rows = state.lo.map(r => [toDate(r[0]), (r[1]||"").trim(), r[2]]).filter(r => r[1]);
  const key = d => d.getFullYear()*10000 + d.getMonth()*100 + d.getDate();
  const t0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  $("#habits").innerHTML = HABITS.map(([name, desc, f]) => {
    const days = new Set(rows.filter(r => r[0] && f(r[1])).map(r => key(r[0])));
    const n = days.size, s = stageOf(n);
    let streak = 0, d = new Date(t0); if (!days.has(key(d))) d.setDate(d.getDate()-1);
    while (days.has(key(d))) { streak++; d.setDate(d.getDate()-1); }
    const col = s.k >= 0 ? STAGES[s.k][2] : "var(--dim)";
    const label = s.k >= 0 ? STAGES[s.k][0] + (s.stars ? " " + "★".repeat(Math.min(s.stars,5)) + (s.stars > 5 ? "+" : "") : "") : "Noch kein Funke";
    const pct = Math.min(100, (n - s.lo) / (s.hi - s.lo) * 100);
    const pips = STAGES.map((st,i) => `<i class="${i <= s.k ? "on" : ""}" style="--c:${st[2]}" title="${st[0]} ab ${st[1]} Tagen"></i>`).join("");
    return `<div class="hb"><div class="t"><b>${esc(name)}</b><span class="st" style="color:${col}">${esc(label)} · ${n} Tage</span></div><div class="pips">${pips}</div><div class="bar"><i style="width:${Math.max(2,pct)}%"></i></div><div class="h">${esc(desc)} · noch ${s.hi - n} Tage bis ${esc(s.nextName)}${streak ? " · Serie " + streak + " Tage" : ""}</div>${srbaiBox(name, n)}</div>`;
  }).join("");
  const due = HABITS.filter(([h]) => srbaiDue(h, habitDays(h))).length;
  $("#srbaiDue").textContent = due ? `🧠 ${due} Automatik-Check${due > 1 ? "s" : ""} fällig` : "";
  $("#hNote").textContent = "Automatik-Check (SRBAI, Gardner et al. 2012): 4 Fragen, alle 2 bis 4 Wochen, sobald eine Gewohnheit 7 Tage hat. 📊 zeigt daneben, was deine Daten sagen (Konstanz, Wochenende, Stresstage, Uhrzeit). Stufen: Funke 7, Flamme 21, Glut 40, Automatik 66, Meister 100, Legende 180, Mythos 254 Tage, danach alle 100 Tage ein Stern. Die Serie ist nur ein Extra: Ein Aussetzer kostet keine Tage.";
  const c = re => rows.filter(r => re.test(r[1])).reduce((s,r) => s + (num(r[2]) || 1), 0);
  let tot = 0;
  $("#achs").innerHTML = ACH.map(([name, desc, t, f]) => {
    const v = f(c), a = achState(v, t); tot += a.r*3 + a.stars;
    const stars = "★".repeat(a.stars) + "<s>" + "★".repeat(3 - a.stars) + "</s>";
    const pct = Math.min(100, (v - a.lo) / (a.hi - a.lo) * 100);
    return `<div class="ach"><b>${esc(name)}${a.r ? ` <span style="font-size:14px;color:var(--ice)">Runde ${a.r+1}</span>` : ""}</b><span class="stars">${stars}</span><span class="d">${esc(desc)}: ${Math.round(v*10)/10} / ${a.hi}</span><span></span><div class="bar"><i style="width:${Math.max(2,pct)}%"></i></div></div>`;
  }).join("");
  $("#achTot").textContent = tot + " Sterne gesamt";
}

// ---------- Eintragen ----------
const SKILLS = ["Körper","Geist","Auftreten","Disziplin"];
$("#eDate").value = todayIso;
function eDate(){ return $("#eDate").value || todayIso; }
function renderEntry(){
  const d = eDate();
  const akey = D.actions.map(a => a.name + xpAm(a, d)).join("|");
  if ($("#agroups").dataset.built !== akey) {
    $("#agroups").innerHTML = SKILLS.map(s => {
      const list = D.actions.filter(a => a.skill === s && !a.alt);
      if (!list.length) return "";
      return `<div class="agrp"><h3>${esc(s)}</h3><div class="agrid">${list.map(a => `<button type="button" class="abtn" data-a="${esc(a.name)}" title="${esc(a.hint||"")}"><span>${esc(a.name)}</span><b>+${xpAm(a, d)}</b></button>`).join("")}</div></div>`;
    }).join("");
    $("#agroups").dataset.built = akey;
    $("#aTypes").innerHTML = [...new Set(D.actions.map(a => a.type))].map(t => `<option value="${esc(t)}">`).join("");
    $("#actRows").innerHTML = D.actions.map((a, i) => a.alt ? "" : `<div class="arow" data-i="${i}"><span>${esc(a.name)} <small>· ${esc(a.skill)} · ${esc(a.type)}${a.xpAb ? ` · ab ${deOf(a.xpAb[0])} ${a.xpAb[1]} XP` : ""}</small></span><small>XP</small><input class="in" type="number" min="0" step="1" value="${a.xp}" data-axp="${i}" aria-label="XP"><span>${a.custom ? `<button class="x" data-adel="${i}" aria-label="Aktion löschen">✕</button>` : ""}</span></div>`).join("");
  }
  const ex = state.extra;
  const list = ex ? ex.log.filter(r => r.d === d) : [];
  const xp = list.reduce((s, r) => s + r.xp, 0);
  $("#entryInfo").textContent = (d === todayIso ? "Heute" : deOf(d)) + ` · ${list.length} Einträge · +${Math.round(xp)} XP`;
  $("#dayList").innerHTML = list.map(r => r.id === logEdit
    ? `<li class="ed"><span>${esc(r.a)}</span><input class="in qty" type="number" min="0" step="0.5" value="${r.qty}" data-lq aria-label="Anzahl"><input class="in" data-ln value="${esc(r.note || "")}" placeholder="Notiz" aria-label="Notiz"><button class="btn sm" data-lsave="${esc(r.id)}">Speichern</button><button class="x" data-lcancel="1" aria-label="Abbrechen">✕</button></li>`
    : `<li><span>${esc(r.a)}${r.qty !== 1 ? " ×" + String(r.qty).replace(".", ",") : ""}${r.note ? ` <small>· ${esc(r.note)}</small>` : ""}</span><b>+${Math.round(r.xp*10)/10}</b><span class="lacts"><button class="x" data-ledit="${esc(r.id)}" title="Bearbeiten" aria-label="Eintrag bearbeiten">✏️</button><button class="x" data-del="${esc(r.id)}" title="Eintrag löschen" aria-label="Eintrag löschen">✕</button></span></li>`).join("");
  $("#eJoker").checked = D.jokers.includes(d);
}
$("#actForm").addEventListener("submit", e => {
  e.preventDefault();
  const name = $("#aName").value.trim(); if (!name) return;
  if (D.actions.some(a => a.name.toLowerCase() === name.toLowerCase())) { toast("Diese Aktion gibt es schon"); return; }
  D.actions.push({name, skill: $("#aSkill").value, type: $("#aType").value.trim() || name, xp: parseFloat($("#aXp").value) || 0, gold: 0, hint: "Eigene Aktion", custom: true});
  $("#aName").value = ""; $("#aType").value = "";
  save("Aktion angelegt: " + name);
});
$("#actRows").addEventListener("change", e => {
  const i = e.target.dataset.axp; if (i === undefined) return;
  D.actions[+i].xp = parseFloat(e.target.value) || 0; if (D.actions[+i].xpAb !== undefined) D.actions[+i].xpAb = 0; save("XP geändert"); // eigener Wert gilt für alle Einträge
});
$("#actRows").addEventListener("click", e => {
  const i = e.target.dataset.adel; if (i === undefined) return;
  const a = D.actions[+i], used = D.log.filter(r => r.a === a.name).length;
  if (confirm(`Aktion „${a.name}“ löschen?${used ? `\n${used} Einträge damit bringen dann keine XP mehr.` : ""}`)) { D.actions.splice(+i, 1); save("Aktion gelöscht"); }
});
function addLog(a, d, n, note){
  const act = D.actions.find(x => x.name === a);
  const xp = Math.round((act ? xpAm(act, d) : 0) * (n || 1) * 10) / 10, snap = JSON.stringify(D);
  D.log.push({id: uid(), d, a, n, note: note || ""});
  save(null, xp); offerUndo(a + " eingetragen", snap);
}
$("#agroups").addEventListener("click", e => {
  const b = e.target.closest(".abtn"); if (!b) return;
  const n = parseFloat($("#eQty").value) || 1;
  addLog(b.dataset.a, eDate(), n, $("#eNote").value.trim());
  $("#eQty").value = 1; $("#eNote").value = "";
});
let logEdit = null;
$("#dayList").addEventListener("click", e => {
  const t = e.target;
  if (t.dataset.ledit) { logEdit = t.dataset.ledit; renderEntry(); const q = document.querySelector("#dayList [data-ln]"); if (q) q.focus(); return; }
  if (t.dataset.lcancel) { logEdit = null; renderEntry(); return; }
  if (t.dataset.lsave) {
    const r = D.log.find(x => x.id === t.dataset.lsave), li = t.closest("li"); if (!r) return;
    const n = parseFloat(li.querySelector("[data-lq]").value.replace(",", ".")); if (!(n > 0)) { toast("Anzahl muss größer als 0 sein."); return; }
    const snap = JSON.stringify(D); r.n = n; r.note = li.querySelector("[data-ln]").value.trim(); logEdit = null;
    save(null); offerUndo("Eintrag geändert", snap); return;
  }
  const id = t.dataset.del; if (!id) return;
  const r = D.log.find(x => x.id === id);
  if (r && confirm(`Eintrag „${r.a}“ löschen?`)) { const snap = JSON.stringify(D); D.log = D.log.filter(x => x.id !== id); save(null); offerUndo("Eintrag gelöscht", snap); }
});
$("#eDate").addEventListener("change", renderEntry);
$("#eJoker").addEventListener("change", e => {
  const d = eDate();
  D.jokers = e.target.checked ? [...new Set([...D.jokers, d])] : D.jokers.filter(x => x !== d);
  save(e.target.checked ? "Joker gesetzt" : "Joker entfernt");
});
let dqNow = [];
const dailyHit = e => {
  const li = e.target.closest("li[data-a]"); if (!li) return;
  if (li.classList.contains("done")) {
    const q = dqNow[+li.dataset.i]; if (!q) return;
    const hits = D.log.filter(l => l.d === todayIso && q[1](l.a));
    if (!hits.length) { toast("Kein Eintrag von heute gefunden. Im Tagesprotokoll unter „Eintragen“ prüfen."); return; }
    const last = hits[hits.length - 1];
    if (!confirm(`„${q[0]}“ zurücknehmen?\nGelöscht wird der Eintrag „${last.a}“ von heute.`)) return;
    const snap = JSON.stringify(D); D.log = D.log.filter(l => l.id !== last.id); save(null); offerUndo("Zurückgenommen: " + last.a, snap); return;
  }
  if (/^Wochenrückblick/.test(li.dataset.a)) { alltag.fenster.woche(); return; }
  if (li.dataset.a === "Tagesplanung gemacht") { $("#dayplan").scrollIntoView({behavior: "smooth", block: "start"}); const f = $("#dpF0"); if (f) setTimeout(() => f.focus(), 400); return; }
  addLog(li.dataset.a, todayIso, 1, "");
};
$("#daily").addEventListener("click", dailyHit);
$("#daily").addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); dailyHit(e); } });

// ---------- Aufgaben ----------
function renderTasks(){
  const ex = state.extra; if (!ex) return;
  // Reihenfolge: heute fällig (gelb) zuerst, dann überfällig (rot), dann kommende, zuletzt ohne Frist
  const grp = t => t.done ? 4 : t.due === todayIso ? 0 : t.due && t.due < todayIso ? 1 : t.due ? 2 : 3;
  const open = ex.tasks.filter(t => !t.done).sort((a, b) => grp(a) - grp(b) || (a.due || "").localeCompare(b.due || "") || (b.frog - a.frog));
  const od = open.filter(t => t.status.startsWith("🔴"));
  const doneToday = ex.tasks.filter(t => t.done === todayIso).length;
  const heute = open.filter(t => grp(t) === 0).length;
  $("#odCount").textContent = `${heute ? `heute dran: ${heute} · ` : ""}${od.length} überfällig · ${open.length} offen · heute ${doneToday} erledigt`;
  const frog = open.find(t => t.frog);
  $("#frog").innerHTML = frog ? `<b>Hauptquest (Frosch):</b> ${esc(frog.t)} <span style="color:var(--dim)">· Frist ${esc(deOf(frog.due) || "keine")}</span> <button class="btn sm main" data-sesstask="${esc(frog.id)}">▶ Session</button>` : `<b>Kein Frosch gesetzt.</b> <span style="color:var(--dim)">Wähl bei der Tagesplanung eine Hauptquest.</span>`;
  const q = $("#tSearch").value.trim().toLowerCase();
  const hits = q ? [...open.filter(t => t.t.toLowerCase().includes(q)), ...ex.tasks.filter(t => t.done && t.t.toLowerCase().includes(q)).sort((a, b) => b.done.localeCompare(a.done))].slice(0, 40) : null;
  const shown = hits || (showAllTasks ? open : open.slice(0, 12));
  const repSel = (v, bis) => `<span class="rp">${repPicker(v, bis)}</span>`;
  const panel = t => {
    if (!taskUi || taskUi.id !== t.id) return "";
    const i = esc(t.id);
    if (taskUi.mode === "move") return `<div class="tui">Verschieben um <button class="btn sm" data-t="mv" data-n="1" data-id="${i}">1 Tag</button><button class="btn sm" data-t="mv" data-n="3" data-id="${i}">3</button><button class="btn sm" data-t="mv" data-n="7" data-id="${i}">7</button><input class="in qty" type="number" min="1" step="1" value="2" data-mvn aria-label="Anzahl Tage"><button class="btn sm" data-t="mv" data-id="${i}">Tage OK</button><button class="x" data-t="close" data-id="${i}" aria-label="Schließen">✕</button></div>`;
    if (taskUi.mode === "edit") return `<div class="tui"><input class="in t" data-et value="${esc(t.t)}" aria-label="Aufgabe"><input class="in" type="date" data-ed value="${esc(t.due || "")}" aria-label="Frist"><textarea class="in subta" data-es rows="2" placeholder="Unterziele hinzufügen: eins pro Zeile, z. B. „Buch des Bauens x8“"></textarea><button class="btn sm" data-t="esave" data-id="${i}">Speichern</button><button class="x" data-t="close" data-id="${i}" aria-label="Schließen">✕</button></div>`;
    if (taskUi.mode === "rep") return `<div class="tui">Wiederholen: ${repSel(t.rep, t.repBis)}<button class="btn sm" data-t="setrep" data-id="${i}">Speichern</button><button class="x" data-t="close" data-id="${i}" aria-label="Schließen">✕</button></div>`;
    if (taskUi.mode === "del") return `<div class="tui">Wiederkehrende Aufgabe: <button class="btn sm" data-t="skip" data-id="${i}">Nur diesmal auslassen</button><button class="btn sm" data-t="delall" data-id="${i}">Ganze Serie löschen</button><button class="x" data-t="close" data-id="${i}" aria-label="Schließen">✕</button></div>`;
    return "";
  };
  const GT = ["Heute dran", "Überfällig", "Kommt noch", "Ohne Frist", "Erledigt"], kopf = (t, i) => i && grp(shown[i - 1]) === grp(t) ? "" : `<li class="tgk g${grp(t)}">${GT[grp(t)]}</li>`;
  $("#taskList").innerHTML = shown.map((t, i) => kopf(t, i) + (t.done ? `<li class="dn"><div><div class="tt">${esc(t.t)}</div><div class="m">erledigt am ${deOf(t.done)} · ${esc(t.status)}${t.subs && t.subs.length ? ` · ${t.subs.filter(x => x.d).length}/${t.subs.length} Unterziele` : ""}</div></div><div class="acts"><button class="btn sm" data-t="reopen" data-id="${esc(t.id)}" title="Wieder öffnen">↺ Wieder öffnen</button></div></li>` : `<li class="${t.status.startsWith("🔴") ? "od" : grp(t) === 0 ? "hd" : ""}"><div><div class="tt${t.frog ? " frog" : ""}">${esc(t.t)}${t.rep ? ` <small class="rep">🔁 ${esc(repTxt(t))}</small>` : ""}</div><div class="m">${t.due ? "Frist " + deOf(t.due) : "ohne Frist"}${t.moved ? " · " + t.moved + "x verschoben" : ""} · ${esc(t.status)}</div></div><div class="acts"><button class="btn sm" data-t="done" data-id="${esc(t.id)}" title="Erledigt">✓</button><button class="btn sm" data-sesstask="${esc(t.id)}" title="Session dafür starten" aria-label="Session starten">▶</button><button class="btn sm" data-t="move" data-id="${esc(t.id)}" title="Verschieben">Verschieben</button><button class="btn sm" data-t="rep" data-id="${esc(t.id)}" title="Wiederholen" aria-label="Wiederholen">🔁</button><button class="btn sm" data-t="edit" data-id="${esc(t.id)}" title="Bearbeiten" aria-label="Aufgabe bearbeiten">✏️</button><button class="x" data-t="del" data-id="${esc(t.id)}" title="Streichen" aria-label="Streichen">✕</button></div>${subsHtml(t, taskUi && taskUi.id === t.id && taskUi.mode === "edit")}${panel(t)}</li>`)).join("") || `<li><div class="m">${q ? "Keine Aufgabe gefunden." : "Keine offenen Aufgaben."}</div></li>`;
  const nTidy = tidyGroups().length;
  $("#tidyBtn").hidden = !nTidy;
  $("#tidyBtn").textContent = `🧹 Aufräumen · ${nTidy} ${nTidy === 1 ? "Karte" : "Karten"}`;
  $("#taskMore").hidden = !!q || open.length <= 12;
  $("#taskMore").textContent = showAllTasks ? "Weniger anzeigen" : `Alle ${open.length} anzeigen`;
}
$("#tSearch").addEventListener("input", () => renderTasks());
$("#taskMore").onclick = () => { showAllTasks = !showAllTasks; renderTasks(); };
let taskUi = null;
const addMonths = (iso, n) => { const [y, m, d] = iso.split("-").map(Number); const last = new Date(y, m - 1 + n + 1, 0).getDate(); return isoOf(new Date(y, m - 1 + n, Math.min(d, last))); };
// Wiederholung wie im Kalender: „Nd“, „Nw“, „Nm“, „Ny“, Wochentage „Nw:1,3,5“ (0 = So … 6 = Sa)
const dowOf = iso => new Date(iso + "T12:00:00").getDay();
const monOf = iso => addDays(iso, -((dowOf(iso) + 6) % 7));
const stepRep = (iso, rep) => {
  const [base, days] = String(rep).split(":"), n = parseInt(base) || 1, u = base.slice(-1);
  if (days) {
    const set = days.split(",").map(Number), m0 = monOf(iso);
    for (let k = 1; k <= 7 * n + 7; k++) { const d = addDays(iso, k), w = Math.round((new Date(monOf(d)) - new Date(m0)) / 6048e5); if (w % n === 0 && set.includes(dowOf(d))) return d; }
    return addDays(iso, 7 * n);
  }
  return u === "y" ? addMonths(iso, 12 * n) : u === "m" ? addMonths(iso, n) : addDays(iso, u === "w" ? 7 * n : n);
};
const firstRep = (iso, rep) => { const days = String(rep).split(":")[1]; if (!days) return iso; const set = days.split(",").map(Number); for (let k = 0; k < 7; k++) { const d = addDays(iso, k); if (set.includes(dowOf(d))) return d; } return iso; };
const WD = ["So", "Mo", "Di", "Mi", "Do", "Fr", "Sa"];
const REP_PRESETS = [["", "einmalig"], ["1d", "täglich"], ["2d", "jeden 2. Tag"], ["1w:1,2,3,4,5", "werktags (Mo–Fr)"], ["1w", "wöchentlich"], ["2w", "alle 2 Wochen"], ["1m", "monatlich"], ["1y", "jährlich"]];
function repLabel(rep){
  if (!rep) return "";
  const p = REP_PRESETS.find(x => x[0] === rep); if (p) return p[1];
  const [base, days] = String(rep).split(":"), n = parseInt(base) || 1, u = base.slice(-1);
  const U = {d: ["täglich", `alle ${n} Tage`], w: ["wöchentlich", `alle ${n} Wochen`], m: ["monatlich", `alle ${n} Monate`], y: ["jährlich", `alle ${n} Jahre`]}[u] || ["", ""];
  if (days) { const dl = days.split(",").map(Number).sort((a, b) => ((a + 6) % 7) - ((b + 6) % 7)).map(d => WD[d]).join(", "); return n > 1 ? `alle ${n} Wochen: ${dl}` : dl; }
  return n === 1 ? U[0] : U[1];
}
// v143 (Wunsch Ramsis 01.01.2027): Eine Serie kann ein Enddatum haben, t.repBis = letzter Tag, der noch zählt (zum Beispiel die CWL-Woche). Ohne Datum läuft sie weiter wie bisher.
const repTxt = t => repLabel(t.rep) + (t.repBis ? ` bis ${deOf(t.repBis).slice(0, 6)}` : "");
// Enddatum aus der Auswahl: "" = ohne Ende, null = liegt vor dem ersten Termin (dann bleibt die Auswahl offen)
function readBis(root, rep, start){
  const v = rep ? (root.querySelector("[data-rbis]") || {}).value || "" : ""; if (!v || v >= start && v >= todayIso) return v;
  toast(v < todayIso ? "Das Enddatum liegt schon in der Vergangenheit." : "Das Enddatum liegt vor dem ersten Termin am " + deOf(start) + "."); return null;
}
const setBis = (t, v) => { if (v) t.repBis = v; else delete t.repBis; };
function repPicker(v, bis){
  v = v || ""; const pre = REP_PRESETS.some(x => x[0] === v), custom = !pre;
  const [base, days] = (custom ? v : "1w").split(":"), n = parseInt(base) || 1, u = base.slice(-1), set = days ? days.split(",").map(Number) : [];
  return `<select class="in" data-rp aria-label="Wiederholen">${REP_PRESETS.map(([k, l]) => `<option value="${k}"${k === v ? " selected" : ""}>${l}</option>`).join("")}<option value="custom"${custom ? " selected" : ""}>${custom ? "🔧 " + esc(repLabel(v)) : "Benutzerdefiniert …"}</option></select>
    <span class="rpc"${custom ? "" : " hidden"}>alle <input class="in qty" type="number" min="1" max="99" data-rn value="${n}" aria-label="Anzahl"> <select class="in" data-ru aria-label="Einheit">${[["d", "Tage"], ["w", "Wochen"], ["m", "Monate"], ["y", "Jahre"]].map(([k, l]) => `<option value="${k}"${k === u ? " selected" : ""}>${l}</option>`).join("")}</select>
    <span class="rpd"${u === "w" ? "" : " hidden"}>${[1, 2, 3, 4, 5, 6, 0].map(d => `<button type="button" class="rday${set.includes(d) ? " on" : ""}" data-rday="${d}">${WD[d]}</button>`).join("")}</span></span>
    <label class="rpb"${v ? "" : " hidden"}>bis <input class="in" type="date" data-rbis value="${esc(bis || "")}" aria-label="Wiederholen bis, letzter Tag (leer = ohne Ende)"></label>`;
}
function readRep(root){
  const sel = root.querySelector("[data-rp]"); if (!sel) return "";
  if (sel.value !== "custom") return sel.value;
  const n = Math.max(1, Math.min(99, parseInt(root.querySelector("[data-rn]").value) || 1)), u = root.querySelector("[data-ru]").value;
  const days = u === "w" ? [...root.querySelectorAll(".rday.on")].map(b => b.dataset.rday) : [];
  return `${n}${u}${days.length ? ":" + days.join(",") : ""}`;
}
document.addEventListener("change", e => {
  const r = e.target.closest(".rp"); if (!r) return;
  if (e.target.matches("[data-rp]")) { r.querySelector(".rpc").hidden = e.target.value !== "custom"; r.querySelector(".rpb").hidden = !e.target.value; }
  if (e.target.matches("[data-ru]")) r.querySelector(".rpd").hidden = e.target.value !== "w";
});
document.addEventListener("click", e => { const b = e.target.closest("[data-rday]"); if (b) b.classList.toggle("on"); });
const resetRepBox = () => { $("#tRepBox").innerHTML = repPicker(""); };
resetRepBox();
// Wiederkehrend: Es gibt immer nur die nächste Aufgabe. Beim Erledigen oder Auslassen entsteht die folgende.
// Unterziele: „Name x8“ / „8x Name“ ergibt Name 1 bis 8
function parseSubs(txt){
  const out = [];
  String(txt || "").split("\n").map(l => l.trim()).filter(Boolean).forEach(l => {
    let m = l.match(/^(.*?)\s*[x×]\s*(\d{1,2})$/i), name, n;
    if (m && m[1]) { name = m[1].trim(); n = +m[2]; } else if ((m = l.match(/^(\d{1,2})\s*[x×]\s+(.+)$/i))) { name = m[2].trim(); n = +m[1]; }
    if (name && n > 1) for (let k = 1; k <= Math.min(n, 30); k++) out.push({id: uid(), t: `${name} ${k}`, d: ""});
    else out.push({id: uid(), t: l, d: ""});
  });
  return out;
}
function subsHtml(t, editing){
  const S = t.subs || []; if (!S.length) return "";
  const n = S.filter(x => x.d).length;
  return `<div class="subs"><div class="subp"><i style="width:${Math.round(n / S.length * 100)}%"></i><span>${n}/${S.length} Unterziele${t.done ? "" : ` · +5 XP je Ziel, Abschluss +${Math.min(20, 2 * S.length)}`}</span></div>
    <div class="subc">${S.map(x => `<button type="button" class="sub${x.d ? " on" : ""}" data-sub="${esc(x.id)}" data-tid="${esc(t.id)}"${t.done ? " disabled" : ""}>${x.d ? "✓" : "○"} ${esc(x.t)}${editing ? `<span class="subx" data-subdel="${esc(x.id)}" data-tid="${esc(t.id)}" aria-label="Unterziel löschen">✕</span>` : ""}</button>`).join("")}</div></div>`;
}
function nextOf(t){
  if (!t.rep) return;
  // Die von gestern abgehakt: Die von heute bleibt stehen (Ramsis 26.12.). Wer die heutige selbst erledigt, bekommt die nächste.
  const heuteOk = (t.due || t.sched || todayIso) < todayIso; let d = stepRep(t.sched || t.due || todayIso, t.rep);
  while (d < todayIso || d === todayIso && !heuteOk) d = stepRep(d, t.rep);
  if (t.repBis && d > t.repBis) { t.rep = ""; delete t.repBis; return true; } // letzter Termin war dran, die Serie ist zu Ende
  D.tasks.push({id: uid(), t: t.t, due: d, sched: d, rep: t.rep, ...(t.repBis ? {repBis: t.repBis} : {}), frog: false, moved: 0, done: "", ...(t.subs && t.subs.length ? {subs: t.subs.map(x => ({id: uid(), t: x.t, d: ""}))} : {})});
  t.rep = ""; delete t.repBis;
}
function completeTask(t){
  ton("haken");
  const snap = JSON.stringify(D);
  t.done = todayIso; const aus = nextOf(t);
  save(null); offerUndo(`Erledigt: ${t.t}${aus ? ". Die Serie ist zu Ende" : ""}`, snap);
  const nt = state.extra.tasks.find(x => x.id === t.id); if (nt) fly(`+${nt.xp} XP`);
}
$("#taskForm").addEventListener("submit", e => {
  e.preventDefault();
  const t = $("#tText").value.trim(); if (!t) return;
  const rep = readRep($("#tRepBox")), due = $("#tDue").value || (rep ? firstRep(todayIso, rep) : "");
  const bis = readBis($("#tRepBox"), rep, due); if (bis === null) return;
  const subs = parseSubs($("#tSubs").value);
  D.tasks.push({id: uid(), t, due, sched: rep ? due : "", rep, ...(bis ? {repBis: bis} : {}), frog: $("#tFrog").checked, moved: 0, done: "", ...(subs.length ? {subs} : {})});
  $("#tSubs").value = ""; $("#tSubs").hidden = true; $("#tText").value = ""; $("#tDue").value = ""; $("#tFrog").checked = false; resetRepBox();
  save(subs.length ? `Aufgabe mit ${subs.length} Unterzielen angelegt` : rep ? `Wiederkehrende Aufgabe angelegt${bis ? ", bis " + deOf(bis) : ""}` : "Aufgabe hinzugefügt");
});
$("#tSubBtn").onclick = () => { $("#tSubs").hidden = !$("#tSubs").hidden; if (!$("#tSubs").hidden) $("#tSubs").focus(); };
// Session direkt aus einer Aufgabe oder dem Frosch starten
function guessKind(t){ return /vortrag|referat|präsentation|praesentation/i.test(t) ? "vort" : /lern|statistik|vorlesung|übung|uebung|prüfung|pruefung|lesen|kapitel|anki|zusammenfass|modul|seminar|studium|bericht|paper|essay|abgabe/i.test(t) ? "lern" : "sonst"; }
document.addEventListener("click", e => {
  const b = e.target.closest("[data-sesstask]"); if (!b) return;
  const t = D.tasks.find(x => x.id === b.dataset.sesstask); if (!t) return;
  if (D.woop.some(w => !w.res && w.d === todayIso)) { toast("Es läuft schon eine Session."); $("#woop").scrollIntoView({behavior: "smooth", block: "center"}); return; }
  woK = guessKind(t.t); woForm = true; woTask = t.id; woTuHand = false; renderWoop();
  $("#woW").value = t.t; woTuAuto(); $("#woop").scrollIntoView({behavior: "smooth", block: "start"});
});
$("#taskList").addEventListener("click", e => {
  const sd = e.target.closest("[data-subdel]"), sb = e.target.closest("[data-sub]");
  if (sd || sb) {
    const t = D.tasks.find(x => x.id === (sd || sb).dataset.tid); if (!t || t.done) return;
    const snap = JSON.stringify(D);
    if (sd) { const s = t.subs.find(x => x.id === sd.dataset.subdel); t.subs = t.subs.filter(x => x !== s); if (!t.subs.length) delete t.subs; save(null); offerUndo("Unterziel gelöscht", snap); return; }
    const s = t.subs.find(x => x.id === sb.dataset.sub); if (!s) return;
    s.d = s.d ? "" : todayIso;
    if (s.d && t.subs.every(x => x.d)) { t.done = todayIso; nextOf(t); save(null, 5); offerUndo(`Alle Unterziele geschafft! Erledigt: ${t.t}`, snap); const nt = state.extra.tasks.find(x => x.id === t.id); if (nt) fly(`+${nt.xp + 5} XP`); return; }
    save(null, s.d ? 5 : 0); offerUndo(s.d ? `${s.t} ✓ · ${t.subs.filter(x => x.d).length}/${t.subs.length}` : `${s.t} wieder offen`, snap); if (s.d) fly("+5 XP");
    return;
  }
  const b = e.target.closest("[data-t]"); if (!b) return;
  const t = D.tasks.find(x => x.id === b.dataset.id); if (!t) return;
  const k = b.dataset.t, li = b.closest("li");
  if (k === "done") { const open = (t.subs || []).filter(x => !x.d).length; if (open && !confirm(`Noch ${open} Unterziel${open > 1 ? "e" : ""} offen. Aufgabe trotzdem erledigen?`)) return; taskUi = null; completeTask(t); }
  else if (k === "reopen") { t.done = ""; save("Wieder offen: " + t.t); }
  else if (k === "esave") {
    const txt = li.querySelector("[data-et]").value.trim(), due = li.querySelector("[data-ed]").value; if (!txt) { toast("Die Aufgabe braucht einen Text."); return; }
    const snap = JSON.stringify(D); t.t = txt;
    const ns = parseSubs((li.querySelector("[data-es]") || {}).value); if (ns.length) t.subs = [...(t.subs || []), ...ns];
    if (due !== (t.due || "")) { t.due = due; if (t.rep) t.sched = due; }
    taskUi = null; save(null); offerUndo("Aufgabe geändert", snap);
  }
  else if (k === "move" || k === "rep" || k === "edit") { taskUi = taskUi && taskUi.id === t.id && taskUi.mode === k ? null : {id: t.id, mode: k}; renderTasks(); }
  else if (k === "close") { taskUi = null; renderTasks(); }
  else if (k === "mv") {
    const n = parseInt(b.dataset.n || li.querySelector("[data-mvn]").value); if (!(n >= 1)) return;
    const base = t.due && t.due > todayIso ? t.due : todayIso; t.due = addDays(base, n); t.moved = (t.moved || 0) + 1; taskUi = null;
    save("Verschoben auf " + deOf(t.due));
  }
  else if (k === "setrep") { const rp = li.querySelector(".rp"), v = readRep(rp), bis = readBis(rp, v, t.due || firstRep(todayIso, v)); if (bis === null) return; t.rep = v; setBis(t, bis); if (v) { if (!t.due) t.due = firstRep(todayIso, v); t.sched = t.due; } taskUi = null; save(v ? `Wird jetzt wiederholt${bis ? ", bis " + deOf(bis) : ""}` : "Wiederholung beendet"); }
  else if (k === "ren") { const c = w.custom.find(x => x.id === id), v = prompt("Neuer Name:", it.n); if (!c || v === null || !v.trim()) return; const snap = JSON.stringify(D); c.n = v.trim(); save(null); offerUndo("Umbenannt", snap); }
  else if (k === "del") {
    if (t.rep) { taskUi = {id: t.id, mode: "del"}; renderTasks(); }
    else if (confirm(`„${t.t}“ streichen?`)) { const snap = JSON.stringify(D); D.tasks = D.tasks.filter(x => x.id !== t.id); save(null); offerUndo("Gestrichen: " + t.t, snap); }
  }
  else if (k === "skip") { const aus = nextOf(t); D.tasks = D.tasks.filter(x => x.id !== t.id); taskUi = null; save(aus ? "Ausgelassen, die Serie ist zu Ende" : "Diesmal ausgelassen"); }
  else if (k === "delall") { D.tasks = D.tasks.filter(x => x.id !== t.id); taskUi = null; save("Serie gelöscht"); }
});

// ---------- Aufräumen: überfällige Aufgaben als Karten ----------
// Gleiche Aufgaben (gleicher Text) bilden eine Karte. Jede Wahl gilt für alle, danach bleibt höchstens eine.
const REPL = {"1d": "täglich", "1w": "wöchentlich", "2w": "alle 2 Wochen", "1m": "monatlich"};
let tidy = null; // {q: [[ids]], i, sub, undo: [], st: {done, due, rep, del, skip}}
function tidyGroups(){
  const ex = state.extra; if (!ex) return [];
  const g = new Map();
  ex.tasks.filter(t => !t.done && (t.due ? t.due < todayIso : t.status.startsWith("⚠️")))
    .sort((a, b) => (a.due || "9999").localeCompare(b.due || "9999"))
    .forEach(t => { const k = t.t.trim().toLowerCase(); if (!g.has(k)) g.set(k, []); g.get(k).push(t.id); });
  return [...g.values()].sort((a, b) => b.length - a.length);
}
const tidyTasks = ids => ids.map(id => D.tasks.find(t => t.id === id)).filter(t => t && !t.done);
function openTidy(){
  const q = tidyGroups(); if (!q.length) { toast("Nichts überfällig."); return; }
  tidy = {q, i: 0, sub: "", undo: [], st: {done: 0, due: 0, rep: 0, del: 0, skip: 0}};
  $("#tidy").classList.add("on"); renderTidy();
}
function closeTidy(){ tidy = null; $("#tidy").classList.remove("on"); renderTasks(); }
function renderTidy(){
  if (!tidy) return;
  while (tidy.i < tidy.q.length && !tidyTasks(tidy.q[tidy.i]).length) tidy.i++;
  const n = tidy.q.length, foot = (extra = "") => `<div class="tfoot">${tidy.undo.length ? `<button class="btn sm" data-ty="undo">↶ Rückgängig</button>` : "<span></span>"}${extra}<button class="btn sm" data-ty="close">Fertig</button></div>`;
  if (tidy.i >= n) {
    const s = tidy.st, left = tidyGroups().length;
    $("#tidyCard").innerHTML = `<div class="tcard"><h3>Aufgeräumt ✓</h3><ul class="tsum">${[["✓ erledigt", s.done], ["📅 neue Frist", s.due], ["🔁 wiederkehrend", s.rep], ["✕ gestrichen", s.del], ["⏭ später", s.skip]].filter(x => x[1]).map(x => `<li>${x[0]}: <b>${x[1]}</b></li>`).join("")}</ul><p class="pnote">${left ? `Noch ${left} überfällig (übersprungen).` : "Keine überfälligen Aufgaben mehr. Die Frosch-Auswahl ist jetzt übersichtlich."}</p>${foot()}</div>`;
    return;
  }
  const ts = tidyTasks(tidy.q[tidy.i]), t = ts[ts.length - 1], first = ts[0];
  const since = first.due ? Math.round((new Date(todayIso) - new Date(first.due)) / 864e5) : 0;
  const moved = Math.max(...ts.map(x => x.moved || 0)), anyRep = ts.some(x => x.rep);
  const sub = tidy.sub === "due" ? `<div class="tsub">Neue Frist: <button class="btn sm" data-ty="due" data-n="1">Morgen</button><button class="btn sm" data-ty="due" data-n="3">In 3 Tagen</button><button class="btn sm" data-ty="due" data-n="7">In 1 Woche</button><input class="in" type="date" id="tyDate" min="${addDays(todayIso, 1)}" aria-label="Datum"><button class="btn sm" data-ty="due">OK</button></div>`
    : tidy.sub === "rep" ? `<div class="tsub">Wiederholen: <span class="rp" id="tyRep">${repPicker(t.rep || "1d", t.repBis).replace('<option value="" selected>einmalig</option>', "").replace('<option value="">einmalig</option>', "")}</span> ab <input class="in" type="date" id="tyStart" value="${todayIso}" aria-label="Start"><button class="btn sm" data-ty="rep">OK</button></div>`
    : tidy.sub === "del" ? `<div class="tsub">Wiederkehrende Aufgabe: <button class="btn sm" data-ty="skipone">Nur diesmal auslassen</button><button class="btn sm" data-ty="delall">Ganze Serie löschen</button></div>` : "";
  $("#tidyCard").innerHTML = `<div class="tcard">
    <div class="tprog"><span>Karte ${tidy.i + 1} von ${n}</span><span>${tidy.st.done + tidy.st.due + tidy.st.rep + tidy.st.del} entschieden</span></div><div class="bar"><i style="width:${tidy.i / n * 100}%"></i></div>
    <h3>${esc(t.t)}${t.rep ? ` <small class="rep">🔁 ${esc(repTxt(t))}</small>` : ""}</h3>
    <p class="m">${first.due ? `Frist ${deOf(first.due)} · seit ${since} ${since === 1 ? "Tag" : "Tagen"} überfällig` : "ohne Frist"}${moved ? ` · ${moved}x verschoben` : ""}</p>
    ${ts.length > 1 ? `<p class="pnote">⚠️ ${ts.length} gleiche Einträge. Deine Wahl gilt für alle, danach bleibt höchstens einer.${ts.length >= 3 && !anyRep ? " Tipp: wiederkehrend machen, dann staut sich das nicht mehr." : ""}</p>` : ""}
    ${moved >= 3 ? `<p class="pnote">3x verschoben: Erledigen, kleiner machen oder streichen ist meist besser als noch eine Frist.</p>` : ""}
    <div class="tacts"><button class="btn" data-ty="done">✓ Erledigt</button><button class="btn" data-ty="sub" data-s="due">📅 Neue Frist</button><button class="btn" data-ty="sub" data-s="rep">🔁 Wiederkehrend</button><button class="btn" data-ty="${anyRep ? "sub" : "del"}" data-s="del">✕ Streichen</button></div>
    ${sub}${foot(`<button class="btn sm" data-ty="skip">⏭ Später</button>`)}</div>`;
}
$("#tidyBtn").onclick = openTidy;
$("#tidy").addEventListener("keydown", e => { if (e.key === "Escape") closeTidy(); });
$("#tidy").addEventListener("click", e => {
  const b = e.target.closest("[data-ty]"); if (!b || !tidy) return;
  const k = b.dataset.ty;
  if (k === "close") return closeTidy();
  if (k === "sub") { tidy.sub = tidy.sub === b.dataset.s ? "" : b.dataset.s; return renderTidy(); }
  if (k === "skip") { tidy.st.skip++; tidy.i++; tidy.sub = ""; return renderTidy(); }
  if (k === "undo") {
    const u = tidy.undo.pop(); if (!u) return;
    D.tasks = JSON.parse(u.tasks); tidy.i = u.i; tidy.st = u.st; tidy.sub = "";
    save("Rückgängig"); return renderTidy();
  }
  const ts = tidyTasks(tidy.q[tidy.i]); if (!ts.length) return;
  const t = ts[ts.length - 1], rest = new Set(ts.slice(0, -1).map(x => x.id));
  let due = "";
  if (k === "due") { const n = parseInt(b.dataset.n); due = n ? addDays(todayIso, n) : $("#tyDate").value; if (!due || due <= todayIso) { toast("Bitte ein Datum ab morgen wählen."); return; } }
  if (k === "rep" && !$("#tyStart").value) { toast("Bitte ein Startdatum wählen."); return; }
  const tyBis = k === "rep" ? readBis($("#tyRep"), "1d", firstRep($("#tyStart").value, readRep($("#tyRep")) || "1d")) : ""; if (tyBis === null) return;
  tidy.undo.push({tasks: JSON.stringify(D.tasks), i: tidy.i, st: {...tidy.st}});
  const drop = ids => { D.tasks = D.tasks.filter(x => !ids.has(x.id)); };
  let msg = "", xp = 0;
  if (k === "done") { t.done = todayIso; nextOf(t); drop(rest); tidy.st.done++; msg = "Erledigt: " + t.t; }
  else if (k === "due") { t.due = due; t.moved = (t.moved || 0) + 1; drop(rest); tidy.st.due++; msg = "Neue Frist " + deOf(due); }
  else if (k === "rep") { const v = readRep($("#tyRep")) || "1d", st0 = $("#tyStart").value || todayIso, st = firstRep(st0, v); t.rep = v; setBis(t, tyBis); t.due = st; t.sched = st; t.moved = 0; drop(rest); tidy.st.rep++; msg = `Jetzt ${repTxt(t)} ab ${deOf(st)}`; }
  else if (k === "del" || k === "delall") { rest.add(t.id); drop(rest); tidy.st.del++; msg = k === "delall" ? "Serie gelöscht" : "Gestrichen"; }
  else if (k === "skipone") { nextOf(t); rest.add(t.id); drop(rest); tidy.st.del++; msg = "Diesmal ausgelassen"; }
  else return;
  tidy.i++; tidy.sub = "";
  save(msg);
  if (k === "done") { const nt = state.extra.tasks.find(x => x.id === t.id); if (nt) fly(`+${nt.xp} XP`); }
  renderTidy();
});

// Uhrzeit neuer Einträge (ab v43): Einträge von heute ohne Uhrzeit bekommen beim Speichern die aktuelle Zeit.
// Grundlage für die Kennzahl „feste Uhrzeit“ im Automatik-Check. Nachgetragene Tage (Datum ≠ heute) bleiben ohne Uhrzeit.
function stampTimes(){
  const n = new Date(), hm = String(n.getHours()).padStart(2, "0") + ":" + String(n.getMinutes()).padStart(2, "0");
  D.log.forEach(l => { if (l.t === undefined && l.d === todayIso) l.t = hm; });
}
// Datenbasierte Kennzahlen je Gewohnheit (letzte 28 Tage): Konstanz, Robustheit (Wochenende, Stresstage), feste Uhrzeit, Zeitachse
function habitData(h){
  const H = HABITS.find(x => x[0] === h); if (!H) return null;
  const ent = D.log.filter(l => H[2]((l.a || "").trim()));
  if (!ent.length) return null;
  const first = ent.reduce((m, l) => l.d < m ? l.d : m, ent[0].d), from = [addDays(todayIso, -27), first].sort()[1];
  const span = Math.round((new Date(todayIso) - new Date(from)) / 864e5) + 1, dayN = Math.round((new Date(todayIso) - new Date(first)) / 864e5) + 1;
  const done = new Set(ent.filter(l => l.d >= from).map(l => l.d));
  const days = Array.from({length: span}, (_, i) => addDays(from, i)), wkd = d => [0, 6].includes(new Date(d).getDay());
  const rate = list => list.length ? list.filter(d => done.has(d)).length / list.length : null;
  const stressDays = new Set(D.log.filter(l => l.d >= from && (l.a === "Impuls nachgegeben" || /Auslöser: Stress/.test(l.note || ""))).map(l => l.d));
  const timed = ent.filter(l => l.d >= from && l.t).map(l => +l.t.slice(0, 2) + (+l.t.slice(3, 5)) / 60).sort((a, b) => a - b);
  let time = null;
  if (timed.length >= 5) { const med = timed[Math.floor(timed.length / 2)], inWin = timed.filter(x => Math.abs(x - med) <= 1).length / timed.length; time = {from: Math.floor(med), to: Math.min(24, Math.floor(med) + 1), share: inWin}; }
  return {cons: rate(days), weekend: rate(days.filter(wkd)), weekday: rate(days.filter(d => !wkd(d))), stress: stressDays.size >= 2 ? rate([...stressDays]) : null, time, timedN: timed.length, span, dayN};
}
const pc = v => v == null ? "–" : Math.round(v * 100) + " %";
function habitDataLine(h, srAvg){
  const x = habitData(h); if (!x || x.dayN < 7) return "";
  const parts = [`${pc(x.cons)} der letzten ${x.span} Tage`];
  if (x.weekend != null && x.weekday != null) parts.push(`Wochenende ${pc(x.weekend)}${x.weekend < x.weekday * 0.8 ? " ⚠️" : ""}`);
  if (x.stress != null) parts.push(`an Stresstagen ${pc(x.stress)}`);
  parts.push(x.time ? `meist ${String(x.time.from).padStart(2, "0")}–${String(x.time.to).padStart(2, "0")} Uhr (${pc(x.time.share)} im selben Zeitfenster)` : `Uhrzeit: wird gesammelt (${x.timedN}/5)`);
  parts.push(`Tag ${x.dayN}${x.dayN < 66 ? " (Plateau im Mittel nach ca. 66 Tagen, sehr unterschiedlich)" : ""}`);
  let hint = "";
  if (srAvg != null && srAvg >= 5.5 && x.cons < 0.6) hint = "Deine Einschätzung ist höher als die Daten. Lücken ehrlich prüfen, bevor die nächste Gewohnheit startet.";
  else if (srAvg != null && srAvg < 4 && x.cons >= 0.85) hint = "Du machst es zuverlässiger, als es sich anfühlt. Das spricht für wachsende Automatik.";
  else if (x.weekend != null && x.weekday != null && x.weekend < x.weekday * 0.8) hint = "Am Wochenende bricht es ein: ein fester Auslöser fürs Wochenende hilft.";
  return `<div class="h srd">📊 ${parts.map(esc).join(" · ")}${hint ? `<br><b>${esc(hint)}</b>` : ""}</div>`;
}
// ---------- Automatik-Check (SRBAI: Self-Report Behavioural Automaticity Index, Gardner et al. 2012) ----------
// 4 Aussagen, Zustimmung 1 bis 7. Die Grenzen 5,5 / 4 sind eine App-Regel zur Orientierung, kein offizieller Schwellenwert.
const SRBAI_Q = ["mache ich automatisch.", "mache ich, ohne bewusst daran denken zu müssen.", "mache ich, ohne nachzudenken.", "habe ich schon angefangen, bevor mir klar wird, dass ich es tue."];
let srbaiOpen = null, srbaiAns = [];
const habitDays = h => { const x = HABITS.find(y => y[0] === h); return x ? new Set(state.lo.filter(r => x[2]((r[1] || "").trim())).map(r => r[0])).size : 0; };
const srbaiLast = h => D.srbaiLog.filter(x => x.h === h).sort((a, b) => a.d.localeCompare(b.d));
const srbaiDue = (h, n) => { const l = srbaiLast(h); return n >= 7 && (!l.length || l[l.length - 1].d <= addDays(todayIso, -14)); };
const srbaiTxt = a => a >= 5.5 ? ["läuft weitgehend automatisch", "#5dffc2"] : a >= 4 ? ["auf dem Weg", "#ffd27a"] : ["braucht noch Aufmerksamkeit", "#ff9a3c"];
function srbaiBox(h, n){
  const l = srbaiLast(h), last = l[l.length - 1], prev = l[l.length - 2], due = srbaiDue(h, n);
  if (srbaiOpen === h) {
    return `<div class="srb"><div class="tg">AUTOMATIK-CHECK · ${esc(h).toUpperCase()}</div><small>1 = stimme gar nicht zu, 7 = stimme voll zu</small>${SRBAI_Q.map((q, i) => `<div class="srq"><span>${esc(h)}: ${esc(q)}</span><div class="srs">${[1,2,3,4,5,6,7].map(v => `<button type="button" class="${srbaiAns[i] === v ? "on" : ""}" data-srq="${i}" data-srv="${v}">${v}</button>`).join("")}</div></div>`).join("")}
      <div class="dpbtns"><button class="btn sm main" data-srsave="${esc(h)}"${srbaiAns.filter(Boolean).length === 4 ? "" : " disabled"}>Auswerten</button><button class="btn sm" data-srx="1">Abbrechen</button></div></div>`;
  }
  if (!last && !due) return n >= 1 ? `<div class="h srh">🧠 Automatik-Check ab 7 Tagen (noch ${Math.max(0, 7 - n)})</div>` + habitDataLine(h, null) : "";
  const res = last ? srbaiTxt(last.avg) : null, tr = last && prev ? (last.avg > prev.avg ? " ↑" : last.avg < prev.avg ? " ↓" : " →") : "";
  return `<div class="h srh">${last ? `🧠 Automatik Ø <b style="color:${res[1]}">${String(last.avg).replace(".", ",")}</b>${tr} · ${res[0]} (${deOf(last.d)})` : "🧠 Noch kein Automatik-Check"}${due ? ` <button class="btn sm" data-sropen="${esc(h)}">Check jetzt (1 Min)</button>` : ` <button class="x" data-sropen="${esc(h)}" title="Check vorziehen" aria-label="Automatik-Check vorziehen">↻</button>`}</div>` + habitDataLine(h, last ? last.avg : null);
}
$("#habits").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.sropen) { srbaiOpen = b.dataset.sropen; srbaiAns = []; renderPath(); return; }
  if (b.dataset.srx) { srbaiOpen = null; renderPath(); return; }
  if (b.dataset.srq) { srbaiAns[+b.dataset.srq] = +b.dataset.srv; renderPath(); return; }
  if (b.dataset.srsave) {
    const h = b.dataset.srsave, avg = Math.round(srbaiAns.reduce((a, v) => a + v, 0) / 4 * 10) / 10, snap = JSON.stringify(D);
    const hd = habitData(h);
    D.srbaiLog.push({d: todayIso, h, s: srbaiAns.slice(), avg, cons: hd && hd.cons != null ? Math.round(hd.cons * 100) / 100 : null});
    D.srbai = Math.max(D.srbai || 0, avg);
    D.log.push({id: uid(), d: todayIso, a: "Automatik-Check gemacht", n: 1, note: `${h}: Ø ${String(avg).replace(".", ",")}`});
    srbaiOpen = null; srbaiAns = [];
    const [txt] = srbaiTxt(avg);
    save(null, 10); offerUndo(`${h}: Ø ${String(avg).replace(".", ",")}, ${txt}${avg >= 5.5 && h === "Ernährung" ? ". Die nächste Ernährungsgewohnheit kann starten." : avg < 4 ? ". Tipp: Wenn-Dann-Plan prüfen." : ""}`, snap);
  }
});
// ---------- Schlaf & Aufstehen ----------
// Hauptziel: Schlafdauer (D.sleep.goal.hours, Standard 8, Wunsch Ramsis: flexible Tage). Feste Zeiten (goal.wake/goal.bed) sind optional.
// Knöpfe speichern die echte Uhrzeit (D.sleep.days[d] = {wake, bed}); „Ins Bett“ vor 5 Uhr zählt zum Vortag.
// Dauer: Garmin-Schlaf (D.body.sleep, echte Schlafzeit) hat Vorrang, sonst Zeit im Bett aus den Knöpfen (Bett Vortag → Aufstehen).
// „Zeiten eintragen“ (slForm, Wunsch Ramsis 24.12.2026): Bett- und Aufstehzeit einer Nacht von Hand, auch nachträglich oder zum Korrigieren.
// Schlafziel erreicht ab Zielstunden minus 15 Min. Pünktlich-Aktionen nur, wenn Zielzeiten gesetzt sind.
let slEdit = false, slManual = false, slForm = null; // slForm = {d: Aufwachtag, bed, wake}
const hm2m = t => t ? (+t.slice(0, 2)) * 60 + (+t.slice(3, 5)) : null;
const m2hm = m => m == null ? "–" : String(Math.floor(((m % 1440) + 1440) % 1440 / 60)).padStart(2, "0") + ":" + String(Math.round(((m % 60) + 60) % 60)).padStart(2, "0");
const bedM = t => { const m = hm2m(t); return m != null && m < 720 ? m + 1440 : m; }; // vor 12 Uhr ins Bett zählt noch zur Nacht davor
const durTxt = m => m == null ? "–" : `${Math.floor(m / 60)} h ${String(Math.round(m % 60)).padStart(2, "0")}`;
function sleepMin(d){ // Schlafdauer der Nacht, die am Tag d endet (Aufwachtag)
  const g = (D.body.sleep || []).find(x => x.d === d && x.min); if (g) return {min: g.min, src: "Garmin"};
  const w = (D.sleep.days[d] || {}).wake, bd = (D.sleep.days[addDays(d, -1)] || {}).bed;
  if (w && bd) { const m = hm2m(w) + 1440 - bedM(bd); if (m > 120 && m < 1000) return {min: m, src: "im Bett"}; }
  return null;
}
const slNight = d => ({d, bed: (D.sleep.days[addDays(d, -1)] || {}).bed || "", wake: (D.sleep.days[d] || {}).wake || ""});
const slDur = f => { if (!f.bed || !f.wake) return null; const m = hm2m(f.wake) + 1440 - bedM(f.bed); return m > 120 && m < 1000 ? m : -1; };
function slHint(){
  const m = slDur(slForm), g = (D.body.sleep || []).find(x => x.d === slForm.d && x.min);
  return (m == null ? "Trag beide Zeiten ein, dann rechnet die App die Dauer aus." : m < 0 ? "⚠️ Das passt nicht zusammen: Die Nacht muss zwischen 2 und 16 Stunden lang sein." : `${durTxt(m)} im Bett`) + (g ? ` · Für diese Nacht hat Garmin ${durTxt(g.min)} Schlaf gemessen, das zählt fürs Schlafziel.` : "");
}
// Speichern und die automatischen Einträge dieser Nacht neu bewerten (Korrektur nach unten nimmt sie wieder weg)
function slStore(){
  const {d, bed, wake} = slForm, pd = addDays(d, -1), G = D.sleep.goal, snap = JSON.stringify(D); let xp = 0;
  const setz = (day, k, v) => { const x = D.sleep.days[day] ||= {}; if (v) x[k] = v; else delete x[k]; };
  setz(pd, "bed", bed); setz(d, "wake", wake);
  const x = sleepMin(d);
  if (!x || x.min < G.hours * 60 - 15) { const n = D.log.length; D.log = D.log.filter(l => !(l.d === d && l.a === "Schlafziel erreicht" && /\(im Bett/.test(l.note || ""))); if (D.log.length < n) xp -= 10; }
  const goal = checkSleepGoal(d, "nachgetragen"); if (goal) xp += 10;
  [["Pünktlich aufgestanden", d, wake, G.wake && wake && hm2m(wake) <= hm2m(G.wake) + 15], ["Pünktlich ins Bett", pd, bed, G.bed && bed && bedM(bed) <= bedM(G.bed) + 15]].forEach(([a, day, hm, ok]) => {
    if (ok && !hasLog(a, day)) { D.log.push({id: uid(), d: day, a, n: 1, note: hm + " (nachgetragen)"}); xp += 10; }
    else if (!ok) { const n = D.log.length; D.log = D.log.filter(l => !(l.d === day && l.a === a && /^\d\d:\d\d/.test(l.note || ""))); if (D.log.length < n) xp -= 10; }
  });
  slForm = null; save(null, Math.max(0, xp)); offerUndo(`Nacht auf ${deOf(d)} gespeichert${x ? ": " + durTxt(x.min) + (x.src === "Garmin" ? " Schlaf (Garmin)" : " im Bett") : ""}${goal ? ". Schlafziel erreicht!" : ""}`, snap);
}
function checkSleepGoal(d, note){
  const x = sleepMin(d), need = D.sleep.goal.hours * 60 - 15;
  if (x && x.min >= need && !D.log.some(l => l.d === d && l.a === "Schlafziel erreicht")) { D.log.push({id: uid(), d, a: "Schlafziel erreicht", n: 1, note: `${durTxt(x.min)} (${x.src}${note ? ", " + note : ""})`}); return true; }
  return false;
}
function renderSleep(){
  if (!state.extra) return;
  if (slForm && $("#slBody").contains(document.activeElement) && document.activeElement.matches("input")) return; // Tippen nicht unterbrechen
  const G = D.sleep.goal, days = D.sleep.days, from7 = addDays(todayIso, -6);
  const nights = Array.from({length: 7}, (_, i) => addDays(todayIso, -i)).map(sleepMin).filter(Boolean);
  const avgDur = nights.length ? Math.round(nights.reduce((a, x) => a + x.min, 0) / nights.length) : null;
  const okN = nights.filter(x => x.min >= G.hours * 60 - 15).length, src = nights.some(x => x.src === "Garmin") ? "Garmin" : "Zeit im Bett";
  const last7 = Object.entries(days).filter(([d]) => d >= from7), avg = arr => arr.length ? Math.round(arr.reduce((a, b) => a + b, 0) / arr.length) : null;
  const wk = last7.map(([, x]) => hm2m(x.wake)).filter(x => x != null), bd = last7.map(([, x]) => bedM(x.bed)).filter(x => x != null);
  const gSc = avg((D.body.sleep || []).filter(x => x.d >= from7).map(x => x.score).filter(Boolean));
  $("#slInfo").textContent = `Ziel: ${String(G.hours).replace(".", ",")} h Schlaf${G.wake ? " · auf " + G.wake : ""}${G.bed ? " · Bett " + G.bed : ""}`;
  if (slEdit) {
    $("#slBody").innerHTML = `<div class="slset"><label>😴 Schlafdauer (Stunden) <input class="in" type="number" min="5" max="11" step="0.5" id="slH" value="${G.hours}"></label><label>☀️ Aufstehen (optional) <input class="in" type="time" id="slW" value="${esc(G.wake || "")}"></label><label>🌙 Ins Bett (optional) <input class="in" type="time" id="slB" value="${esc(G.bed || "")}"></label></div><p class="pnote">Feste Zeiten nur, wenn du sie willst. Bei flexiblen Tagen reicht die Schlafdauer.</p><div class="dpbtns"><button class="btn sm main" id="slSave" type="button">Speichern</button><button class="btn sm" id="slCancel" type="button">Abbrechen</button></div>`;
    return;
  }
  if (slForm) {
    $("#slBody").innerHTML = `<div class="slset"><label>📅 Nacht auf (Aufwachtag) <input class="in" type="date" id="slFD" max="${todayIso}" value="${esc(slForm.d)}"></label><label>🌙 Schlafen ab <input class="in" type="time" id="slFB" value="${esc(slForm.bed)}"></label><label>☀️ Aufgestanden <input class="in" type="time" id="slFW" value="${esc(slForm.wake)}"></label></div><p class="pnote" id="slFH" aria-live="polite">${esc(slHint())}</p><div class="dpbtns"><button class="btn sm main" id="slFS" type="button">Speichern</button><button class="btn sm" id="slFX" type="button">Abbrechen</button></div>`;
    return;
  }
  const t = days[todayIso] || {}, h = new Date().getHours(), bedDay = h < 5 ? addDays(todayIso, -1) : todayIso, bedDone = (days[bedDay] || {}).bed;
  const phone = hasLog("Handyfrei vor dem Schlafen (30 Min)", bedDay), last = sleepMin(todayIso);
  // Mit Garmin-Daten der letzten 3 Tage sind die Knöpfe überflüssig: eingeklappt, für Nächte ohne Uhr per Link
  const garminOn = (D.body.sleep || []).some(x => x.d >= addDays(todayIso, -2) && x.min), showBtns = !garminOn || slManual;
  $("#slBody").innerHTML = `<div class="slbtns">
      ${showBtns ? `<button class="btn${t.wake ? "" : " main"}" id="slWake" type="button"${t.wake ? " disabled" : ""}>☀️ ${t.wake ? "Aufgestanden " + t.wake : "Jetzt aufgestanden"}</button>
      <button class="btn${bedDone ? "" : " main"}" id="slBed" type="button"${bedDone ? " disabled" : ""}>🌙 ${bedDone ? "Ins Bett " + bedDone : "Jetzt ins Bett"}</button>` : ""}
 <button class="btn sm" id="slTimes" type="button">✏️ Zeiten eintragen</button>
      <button class="btn sm" id="slPhone" type="button"${phone ? " disabled" : ""}>📵 ${phone ? "Handyfrei ✓" : "Handyfrei vor dem Schlafen"}</button>
      ${garminOn && !slManual ? `<button class="x" id="slMan" type="button" title="Ohne Uhr geschlafen? Zeiten selbst eintragen">Ohne Uhr geschlafen?</button>` : ""}</div>
    <div class="slstat"><div><span>Letzte Nacht</span><b>${durTxt(last ? last.min : null)}</b><small>${last ? last.src : "noch keine Daten"}</small></div>
      <div><span>Schlaf Ø 7 Tage</span><b>${durTxt(avgDur)}</b><small>${nights.length ? `${okN} von ${nights.length} Nächten im Ziel · ${src}` : "kommt mit Garmin oder den Knöpfen"}${gSc ? " · Score Ø " + gSc : ""}</small></div>
      <div><span>Rhythmus Ø 7 Tage</span><b>${m2hm(avg(bd))} → ${m2hm(avg(wk))}</b><small>Bett → Aufstehen</small></div></div>
    <p class="pnote">${garminOn ? "Die Schlafdauer kommt automatisch von deiner Garmin-Uhr." : "Die Schlafdauer kommt von Garmin, sobald die Synchronisation sie liefert, sonst aus „Ins Bett“ und „Aufgestanden“."} <button class="x" id="slEditB" type="button" title="Ziele ändern" aria-label="Schlafziele ändern">⚙️</button></p>`;
}
$("#slBody").addEventListener("click", e => {
  const id = e.target.id, now = new Date(), hm = String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
  if (id === "slEditB") { slEdit = true; renderSleep(); return; }
  if (id === "slTimes") { slForm = slNight(todayIso); renderSleep(); return; }
  if (id === "slFX") { slForm = null; renderSleep(); return; }
  if (id === "slFS") {
    if (!slForm.bed && !slForm.wake) { toast("Trag mindestens eine Uhrzeit ein."); return; }
    if (slDur(slForm) === -1) { toast("Die Nacht muss zwischen 2 und 16 Stunden lang sein."); return; }
    slStore(); return;
  }
  if (id === "slMan") { slManual = true; renderSleep(); return; }
  if (id === "slCancel") { slEdit = false; renderSleep(); return; }
  if (id === "slSave") { const hrs = parseFloat($("#slH").value); if (!(hrs >= 5 && hrs <= 11)) { toast("Schlafdauer zwischen 5 und 11 Stunden."); return; } const snap = JSON.stringify(D); D.sleep.goal = {hours: hrs, wake: $("#slW").value, bed: $("#slB").value}; slEdit = false; save(null); offerUndo("Schlafziele gespeichert", snap); return; }
  if (id === "slWake") {
    const snap = JSON.stringify(D); (D.sleep.days[todayIso] ||= {}).wake = hm;
    const goal = checkSleepGoal(todayIso, ""), on = D.sleep.goal.wake && hm2m(hm) <= hm2m(D.sleep.goal.wake) + 15;
    if (on && !hasLog("Pünktlich aufgestanden", todayIso)) D.log.push({id: uid(), d: todayIso, a: "Pünktlich aufgestanden", n: 1, note: hm});
    const x = sleepMin(todayIso);
    save(null, (goal ? 10 : 0) + (on ? 10 : 0)); offerUndo(`Guten Morgen (${hm})${x ? ", " + durTxt(x.min) + " Schlaf" : ""}${goal ? ". Schlafziel erreicht!" : ""}`, snap); return;
  }
  if (id === "slBed") {
    const d = now.getHours() < 5 ? addDays(todayIso, -1) : todayIso, snap = JSON.stringify(D); (D.sleep.days[d] ||= {}).bed = hm;
    const on = D.sleep.goal.bed && bedM(hm) <= bedM(D.sleep.goal.bed) + 15;
    if (on && !hasLog("Pünktlich ins Bett", d)) D.log.push({id: uid(), d, a: "Pünktlich ins Bett", n: 1, note: hm});
    const wake = m2hm(bedM(hm) + D.sleep.goal.hours * 60);
    save(null, on ? 10 : 0); offerUndo(`Gute Nacht (${hm}). Für ${String(D.sleep.goal.hours).replace(".", ",")} h: Wecker auf ${wake}`, snap); return;
  }
  if (id === "slPhone") { const d = now.getHours() < 5 ? addDays(todayIso, -1) : todayIso; addLog("Handyfrei vor dem Schlafen (30 Min)", d, 1, ""); }
});
$("#slBody").addEventListener("input", e => {
  if (!slForm) return; const {id, value} = e.target;
  if (id === "slFD") { if (!value || value > todayIso) return; slForm = slNight(value); $("#slFB").value = slForm.bed; $("#slFW").value = slForm.wake; }
  else if (id === "slFB") slForm.bed = value; else if (id === "slFW") slForm.wake = value; else return;
  $("#slFH").textContent = slHint();
});
// ---------- Trigger-Quests (Impuls abgefangen = Sieg, nachgegeben = Recovery-Quest statt Strafe) ----------
const TRIG = {
  nagel: {ic: "💅", n: "Nägelkauen", ok: "Kau-Impuls abgefangen", tip: "Faust machen, Ball kneten oder Cardistry", rec: "Hände eincremen und Nägel feilen (2 Min)"},
  handy: {ic: "📱", n: "Handy/Scrollen", ok: "Scroll-Impuls abgefangen", tip: "Handy umdrehen oder in einen anderen Raum legen", rec: "Handy 30 Min in einen anderen Raum legen"},
  kauf: {ic: "🛒", n: "Kaufimpuls", ok: "Impulskauf widerstanden", tip: "48-Stunden-Regel: auf die Wunschliste statt kaufen", rec: "Kauf unter Gold eintragen und nächstes Mal zuerst auf die Wunschliste setzen"}
};
const TRIGGERS = ["Stress", "Langeweile", "Müdigkeit", "Nervosität", "Gewohnheit"];
let trSel = null; // {k, ok}
function renderTrig(){
  if (!state.extra) return;
  const wk = addDays(todayIso, -((new Date(todayIso).getDay() + 6) % 7)), from14 = addDays(todayIso, -13);
  const okN = k => D.log.filter(l => l.d >= wk && l.a === TRIG[k].ok).reduce((a, l) => a + (Number(l.n) || 1), 0);
  const failN = k => D.log.filter(l => l.d >= wk && l.a === "Impuls nachgegeben" && (l.note || "").startsWith(TRIG[k].n)).length;
  const trig = {}; D.log.filter(l => l.d >= from14 && /Auslöser: /.test(l.note || "")).forEach(l => { const t = l.note.split("Auslöser: ")[1]; trig[t] = (trig[t] || 0) + 1; });
  const top = Object.entries(trig).sort((a, b) => b[1] - a[1])[0];
  const open = D.recov.filter(r => !r.done && r.d >= addDays(todayIso, -1));
  $("#trInfo").textContent = top ? `häufigster Auslöser (14 Tage): ${top[0]}` : "";
  $("#trBody").innerHTML = (open.length ? `<div class="trrec"><div class="tg">RECOVERY-QUEST</div>${open.map(r => `<div class="trrow"><span>${TRIG[r.k].ic} ${esc(TRIG[r.k].rec)}</span><button class="btn sm main" data-trrec="${esc(r.id)}">Erledigt +10 XP</button></div>`).join("")}</div>` : "")
    + Object.entries(TRIG).map(([k, t]) => `<div class="trc${trSel && trSel.k === k ? " on" : ""}"><div class="trh"><span class="e">${t.ic}</span><b>${t.n}</b><small>diese Woche: ${okN(k)} abgefangen · ${failN(k)} nachgegeben</small></div>
      ${trSel && trSel.k === k
        ? `<div class="trq"><span>${trSel.ok ? "Stark! Was war der Auslöser?" : "Ehrlich, gut. Was war der Auslöser?"}</span><div class="trch">${TRIGGERS.map(x => `<button class="btn sm" data-trlog="${x}">${x}</button>`).join("")}<button class="btn sm" data-trlog="">ohne Angabe</button><button class="x" data-trx="1" aria-label="Abbrechen">✕</button></div>${trSel.ok ? "" : `<small>Danach wartet eine Recovery-Quest: ${esc(t.rec)}.</small>`}</div>`
        : `<div class="trb"><button class="btn sm main" data-trk="${k}" data-tok="1">✓ Abgefangen</button><button class="btn sm" data-trk="${k}" data-tok="0">Nachgegeben</button></div><small class="tip">Tipp: ${esc(t.tip)}</small>`}</div>`).join("");
}
$("#trBody").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.trk) { trSel = {k: b.dataset.trk, ok: b.dataset.tok === "1"}; renderTrig(); return; }
  if (b.dataset.trx) { trSel = null; renderTrig(); return; }
  if (b.dataset.trlog !== undefined && trSel) {
    const t = TRIG[trSel.k], why = b.dataset.trlog, note = why ? "Auslöser: " + why : "";
    if (trSel.ok) { trSel = null; addLog(t.ok, todayIso, 1, note); return; }
    const snap = JSON.stringify(D);
    D.log.push({id: uid(), d: todayIso, a: "Impuls nachgegeben", n: 1, note: t.n + (why ? " · Auslöser: " + why : "")});
    D.recov.push({id: uid(), d: todayIso, k: trSel.k, done: false});
    trSel = null; save(null); offerUndo("Notiert. Recovery-Quest wartet.", snap); return;
  }
  if (b.dataset.trrec) {
    const r = D.recov.find(x => x.id === b.dataset.trrec); if (!r) return;
    const snap = JSON.stringify(D); r.done = todayIso;
    D.log.push({id: uid(), d: todayIso, a: "Recovery-Quest erledigt", n: 1, note: TRIG[r.k].rec});
    save(null, 10); offerUndo("Zurück im Spiel. +10 XP", snap);
  }
});
// ---------- Quest-Briefing (WOOP, Oettingen: Wunsch, Ergebnis, Hindernis, Plan) ----------
const WOOP_OB = {
  "Handy": "lege ich es in einen anderen Raum",
  "Müdigkeit": "stehe ich auf, trinke Wasser und bewege mich 2 Minuten",
  "Weiß nicht, wo anfangen": "mache ich nur den kleinsten ersten Schritt (5 Minuten)",
  "Gedanken schweifen ab": "schreibe ich den Gedanken auf und mache weiter",
  "Perfektionismus": "schreibe ich bewusst eine schlechte erste Version",
  "Keine Lust": "stelle ich einen 10-Minuten-Timer und fange einfach an"
};
// Drittes Feld = entfallen (v108: Arztberichte). Bleibt nur, damit alte Sessions in den Rückblicken lesbar sind, zur Auswahl steht es nicht mehr
const WOOP_KIND = { lern: ["📚 Lernblock", "Lernblock (30 Min)"], arzt: ["🩺 Arztbericht", "Arztbericht-Session (30 Min)", 1], vort: ["🎤 Vortrag", "Vortrag geübt + aufgenommen"], sonst: ["✦ Anderes", ""] };
const WOOP_PH = { lern: "z. B. Statistik Übung 3 lösen", arzt: "z. B. 1 Arztbericht fertig", vort: "z. B. Referat einmal laut durchsprechen", sonst: "z. B. Steuerunterlagen sortieren" };
let woK = "lern";
let woForm = false, woDeb = null, woN = null, woRev = null, woTask = null, woTaskDone = true, woTuHand = false;
// Turm und Thema für eine Session (v109): Die Blöcke landen am Ende von selbst im Turm. Die Auswahl kommt aus dem Bereich Studium, vorbelegt wird nur, wenn das Ziel eindeutig zu einem Turm passt
function woTuHtml(sel, id){ const Z = studium.ziele(D); return Z.length ? `<select class="in" id="${id}" aria-label="Turm und Thema"><option value="">ohne Turm</option>${Z.map(z => `<option value="${esc(z.v)}"${z.v === sel ? " selected" : ""}>${esc(z.n)}</option>`).join("")}</select>` : ""; }
function woTuAuto(){ const s = $("#woTu"), w = $("#woW"); if (!s || !w || woTuHand) return; const z = studium.ausZiel(w.value, D); s.value = z ? z.tu + "|" + z.th : ""; }
const woTuVon = v => { const [tu, ...th] = String(v || "").split("|"); return tu ? {tu, th: th.join("|")} : {}; };
// Session-Rückblick je Woche (Mo bis So)
function woWeek(mon){
  const end = addDays(mon, 6), L = D.woop.filter(w => w.d >= mon && w.d <= end && w.res);
  const done = L.filter(w => w.res !== "ab"), per = {};
  done.forEach(w => { if (w.kurz && !w.n) return; per[w.k] = per[w.k] || {s: 0, n: 0}; per[w.k].s++; per[w.k].n += w.n || 1; });
  const obc = {}; L.forEach(w => { if (w.ob) obc[w.ob] = (obc[w.ob] || 0) + 1; });
  const came = done.filter(w => w.res === "half" || w.res === "nicht");
  return {mon, end, all: L.length, done: done.length, ab: L.length - done.length, per, min: done.reduce((a, w) => a + (w.kurz && !w.n ? 0 : w.n || 1) * 30, 0),
    top: Object.entries(obc).sort((a, b) => b[1] - a[1]).slice(0, 2), came: came.length, helped: came.filter(w => w.res === "half").length,
    noOb: done.filter(w => w.res === "nein").length};
}
function woRevHtml(W, P){
  const kinds = Object.entries(WOOP_KIND).filter(([k]) => W.per[k] || (P && P.per[k]));
  const diff = (a, b) => b === undefined ? "" : a > b ? ` <span class="up">▲${a - b}</span>` : a < b ? ` <span class="dn">▼${b - a}</span>` : "";
  if (!W.all) return `<p class="pnote">Noch keine abgeschlossene Session in dieser Woche.</p>`;
  return `<div class="worev"><div class="wrh">${deOf(W.mon)} bis ${deOf(W.end)}</div>
    ${kinds.map(([k, v]) => { const c = W.per[k] || {s: 0, n: 0}; return `<div class="wrr"><span>${v[0]}</span><b>${c.n} × 30 Min${diff(c.n, P && P.per[k] ? P.per[k].n : (P ? 0 : undefined))}</b></div>`; }).join("")}
    <div class="wrr"><span>⏱ Gesamt</span><b>${Math.floor(W.min / 60)} h ${W.min % 60} Min${P ? (W.min > P.min ? ` <span class="up">▲${W.min - P.min} Min</span>` : W.min < P.min ? ` <span class="dn">▼${P.min - W.min} Min</span>` : "") : ""}</b></div>
    ${W.ab ? `<div class="wrr"><span>Abgebrochen</span><b>${W.ab}</b></div>` : ""}
    <div class="wrr"><span>Hindernis</span><b>${W.top.length ? W.top.map(([o, c]) => `${esc(o)} (${c}×)`).join(", ") : "–"}</b></div>
    <div class="wrr"><span>Plan half</span><b>${W.came ? `${W.helped} von ${W.came}` : "Hindernis kam nie"}${W.noOb ? ` · ${W.noOb}× ohne Hindernis` : ""}</b></div>
    ${W.came >= 2 && W.helped / W.came < 0.5 && W.top[0] ? `<p class="pnote">Der Plan gegen „${esc(W.top[0][0])}“ hilft selten. Ein anderer Wenn-Dann-Plan könnte besser passen.</p>` : ""}
    <div class="trb"><button class="btn sm" data-wocopy="${W.mon}">Für den Wochenrückblick kopieren</button></div></div>`;
}
function woRevText(W){
  const k = Object.entries(WOOP_KIND).filter(([x]) => W.per[x]).map(([x, v]) => `${v[0].replace(/^\S+\s/, "")} ${W.per[x].n}×30 Min`).join(", ");
  return `Sessions ${deOf(W.mon)} bis ${deOf(W.end)}: ${W.done} abgeschlossen${W.ab ? ", " + W.ab + " abgebrochen" : ""} (${k || "keine"}), gesamt ${Math.floor(W.min / 60)} h ${W.min % 60} Min. Häufigstes Hindernis: ${W.top.length ? W.top.map(([o, c]) => o + " " + c + "×").join(", ") : "keins"}. Plan half ${W.came ? W.helped + " von " + W.came + " Mal" : "–"}.`;
}
function woTick(){
  const el = document.getElementById("woTime"); if (!el) return;
  const act = D.woop.find(w => !w.res && w.d === todayIso); if (!act || !act.ts) { el.textContent = ""; return; }
  const m = Math.floor((Date.now() - act.ts) / 60000), blk = m % 30, done = Math.floor(m / 30);
  el.innerHTML = `<span>⏱ ${m} Min${done ? ` · ${done} × 30 Min geschafft` : ""}</span><i style="width:${(blk / 30 * 100).toFixed(0)}%"></i>`;
  if (act.kurz && m >= 5 && m < 30 && !act.f5) { act.f5 = 1; toast("5 Minuten geschafft. Weiter oder fertig? Beides zählt."); try { navigator.vibrate && navigator.vibrate(200); } catch(e) {} }
  if (done > (act.rung || 0)) { act.rung = done; toast(done === 1 ? "30 Minuten geschafft! Pause oder weiter?" : `${done * 30} Minuten am Stück. Stark!`); try { navigator.vibrate && navigator.vibrate([200, 100, 200]); } catch(e) {} }
}
setInterval(woTick, 20000);
// ---------- v115 (Ramsis 29.12.2026): Leiste ganz oben. Tagesplan, Tägliche Quest und Session auf einen Blick, Antippen springt zum Bereich. Bewusst ohne Belohnung ----------
function renderHbar(){
  const el = $("#hbar"); if (!el || !state.extra) return;
  const P = D.plans[todayIso], tk = P && !P.noPlan ? P.ids.map(id => state.extra.tasks.find(t => t.id === id)).filter(Boolean) : [], ab = abVon(P), nd = tk.filter(t => t.done).length + ab.filter(a => a.ok).length, nAlle = tk.length + ab.length;
  const lauf = D.woop.find(w => !w.res && w.d === todayIso), fertig = D.woop.filter(w => w.d === todayIso && w.res && w.res !== "ab").length, dq = state.dDone || 0;
  const F = [["dayplan", "Tagesplan", !P ? "offen" : P.closed ? "✓ fertig" : nAlle ? `${nd} von ${nAlle}` : "geplant", !P ? "" : P.closed || nAlle && nd === nAlle ? "ok" : "teil", !P ? "noch nicht geplant" : P.closed ? "Tag abgeschlossen" : `${nd} von ${nAlle} ${ab.length ? "Punkten" : "Prioritäten"} erledigt`],
    ["quests", "Tägliche Quest", (dq === DAILY_N ? "✓ " : "") + `${dq} von ${DAILY_N}`, dq === DAILY_N ? "ok" : dq ? "teil" : "", `${dq} von ${DAILY_N} erledigt`],
    ["woop", "Session", lauf ? "läuft" : fertig ? `✓ ${fertig} heute` : "keine", lauf ? "teil" : fertig ? "ok" : "", lauf ? "läuft gerade" : fertig ? `${fertig} heute geschafft` : "heute noch keine"]];
  el.innerHTML = F.map(([z, n, t, k, lang]) => `<button type="button" class="hbf${k ? " " + k : ""}" data-hziel="${z}" aria-label="${n}: ${lang}. Antippen springt hin"><small>${n}</small><b>${t}</b></button>`).join("");
}
$("#hbar").addEventListener("click", e => {
  const b = e.target.closest("[data-hziel]"); if (!b) return;
  const z = b.dataset.hziel, U = layUnits(), u = U.find(x => x.unit.id === z) || U.find(x => x.sec.id === z), el = u ? u.unit : $("#" + z); if (!el) return;
  if (u && D.ui.col[u.key]) { layOpen(u.key, true); save(null); }
  el.scrollIntoView({behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start"});
});
function renderWoop(){
  if (!state.extra) return;
  const act = D.woop.find(w => !w.res && w.d === todayIso);
  const from = addDays(todayIso, -13), last = D.woop.filter(w => w.d >= from);
  const obc = {}; last.forEach(w => { if (w.ob) obc[w.ob] = (obc[w.ob] || 0) + 1; });
  const top = Object.entries(obc).sort((a, b) => b[1] - a[1])[0];
  const came = last.filter(w => w.res === "half" || w.res === "nicht"), helped = came.filter(w => w.res === "half").length;
  $("#woInfo").textContent = last.length ? `14 Tage: ${last.length} Session${last.length === 1 ? "" : "s"}${top ? " · häufigstes Hindernis: " + top[0] : ""}${came.length ? ` · Plan half ${helped}/${came.length}` : ""}` : "";
  let h = "";
  if (act) {
    h = `<div class="wocard"><div class="tg">LAUFENDE SESSION · ${esc(WOOP_KIND[act.k] ? WOOP_KIND[act.k][0] : "")} · seit ${esc(act.t || "")}</div>
      <div class="wotime" id="woTime"></div>
      <div class="worow"><b>Ziel</b><span>${esc(act.w)}</span></div>
      ${act.o ? `<div class="worow"><b>Davon hast du</b><span>${esc(act.o)}</span></div>` : ""}
      ${act.kurz ? `<div class="worow art"><b>Woran</b><span class="trch">${Object.entries(WOOP_KIND).filter(([k, v]) => !v[2] || act.k === k).map(([k, v]) => `<button class="btn sm${act.k === k ? " main" : ""}" data-woart="${k}">${v[0]}</button>`).join("")}</span></div>` : `<div class="worow"><b>Hindernis</b><span>${esc(act.ob)}</span></div>
      <div class="worow plan"><b>Plan</b><span>Wenn ${esc(act.ob.toLowerCase().startsWith("weiß") ? "ich nicht weiß, wo ich anfangen soll" : act.ob)} kommt, dann ${esc(act.p)}.</span></div>`}`;
    if (WOOP_KIND[act.k] && WOOP_KIND[act.k][1] && !WOOP_KIND[act.k][2]) { const tu = studium.turmFelder(act, D), sel = woTuHtml(tu.tu ? tu.tu + "|" + (tu.th || "") : "", "woTuL"); if (sel) h += `<div class="worow art wotu"><b>Turm <small>(die Blöcke landen am Ende dort)</small></b>${sel}</div>`; }
    const mins = act.ts ? Math.round((Date.now() - act.ts) / 60000) : 30, kannKurz = !!act.kurz, units = WOOP_KIND[act.k] && WOOP_KIND[act.k][1] ? Math.min(6, Math.max(kannKurz && mins < 20 ? 0 : 1, Math.round(mins / 30))) : 0;
    if (woDeb && woN === null) woN = units;
    h += woDeb ? `<div class="woq">${units || kannKurz && WOOP_KIND[act.k] && WOOP_KIND[act.k][1] ? `<span>Wie lange warst du dran?</span><div class="trch">${[...(kannKurz ? [0] : []), 1,2,3,4].map(n => `<button class="btn sm${woN === n ? " main" : ""}" data-won="${n}">${n ? n * 30 + " Min" : "unter 20 Min"}</button>`).join("")}</div>` : ""}${act.task && D.tasks.some(t => t.id === act.task && !t.done) ? `<label class="wok"><input type="checkbox" id="woTD"${woTaskDone ? " checked" : ""}> Aufgabe „${esc(D.tasks.find(t => t.id === act.task).t)}“ ist damit erledigt</label>` : ""}${act.kurz ? `<div class="trch"><button class="btn sm main" data-wores="kurz">Eintragen</button><button class="x" data-wox="1" aria-label="Zurück">✕</button></div></div>` : `<span>Kam das Hindernis?</span><div class="trch"><button class="btn sm" data-wores="nein">Nein</button><button class="btn sm main" data-wores="half">Ja, Plan half</button><button class="btn sm" data-wores="nicht">Ja, Plan half nicht</button><button class="x" data-wox="1" aria-label="Zurück">✕</button></div></div>`}`
      : `<div class="trb"><button class="btn sm main" data-wodone="1">✓ ${act.kurz ? "Fertig" : "Geschafft"}${WOOP_KIND[act.k] && WOOP_KIND[act.k][1] && !act.kurz ? " (trägt " + esc(WOOP_KIND[act.k][0].slice(2)) + " ein)" : ""}</button><button class="btn sm" data-wodrop="1">Abgebrochen</button></div>`;
    h += `</div>`;
  } else if (woForm) {
    const frog = (D.tasks.find(t => !t.done && t.frog) || {}).t || "";
    h = `<div class="woform"><div>Wofür ist die Session?</div><div class="trch" id="woKs">${Object.entries(WOOP_KIND).filter(([, v]) => !v[2]).map(([k, v]) => `<button class="btn sm${woK === k ? " main" : ""}" data-wok="${k}">${v[0]}</button>`).join("")}</div>
      <label>Ziel: Was willst du in dieser Session schaffen?<input class="in" id="woW" placeholder="${WOOP_PH[woK]}"></label>${frog ? `<div class="trch"><button class="btn sm" data-wofrog="1">🐸 Frosch übernehmen: ${esc(frog.length > 40 ? frog.slice(0, 40) + "…" : frog)}</button></div>` : ""}
      ${woK !== "sonst" && studium.ziele(D).length ? `<label class="wotu">Für welchen Turm? <small>(freiwillig: Die Blöcke landen am Ende von selbst dort)</small>${woTuHtml("", "woTu")}</label>` : ""}
      <label>Was hast du davon? <small>(optional)</small><input class="in" id="woO" placeholder="z. B. Thema verstanden, Abend frei"></label>
      <div>Hindernis: Was in <b>dir</b> könnte dich aufhalten?</div>
      <div class="trch" id="woObs">${Object.keys(WOOP_OB).map(o => `<button class="btn sm" data-woob="${esc(o)}">${esc(o)}</button>`).join("")}</div>
      <input class="in" id="woOb" placeholder="oder eigenes Hindernis">
      <label>Plan: Wenn das Hindernis kommt, dann …<input class="in" id="woP" placeholder="z. B. lege ich das Handy weg"></label>
      ${woTask && D.tasks.some(t => t.id === woTask && !t.done) ? `<small class="pnote">Verknüpft mit Aufgabe: ${esc(D.tasks.find(t => t.id === woTask).t)}</small>` : ""}
      <div class="trb"><button class="btn sm main" data-wosave="1">Session starten +5 XP</button><button class="btn sm" data-wox="1">Abbrechen</button></div></div>`;
  } else {
    h = `<div class="wofix"><button class="btn main" data-woschnell="1">⚡ Nur 5 Minuten</button><small>Ohne Formular: Du fängst an, die Uhr läuft. Nach 5 Minuten entscheidest du, ob du weitermachst. Beides zählt.</small></div><p class="pnote">Oder mit Plan: Bevor du loslegst, 1 Minute: Wofür ist die Session, was willst du schaffen, was könnte dich aufhalten, was machst du dann? Am Ende trägt die App die Session automatisch ein.</p><div class="trb">${Object.entries(WOOP_KIND).map(([k, v]) => `<button class="btn sm${k === "lern" ? " main" : ""}" data-wonew="${k}">${v[0]}</button>`).join("")}</div>`;
  }
  const mon = addDays(todayIso, -((new Date(todayIso).getDay() + 6) % 7)), lastMon = addDays(mon, -7);
  if (woRev === null && new Date(todayIso).getDay() === 1 && D.woop.some(w => w.d >= lastMon && w.d < mon)) woRev = "last";
  if (D.woop.some(w => w.res)) {
    const W = woRev === "last" ? woWeek(lastMon) : woWeek(mon), P = woRev === "last" ? woWeek(addDays(lastMon, -7)) : woWeek(lastMon);
    h += `<div class="wotabs"><button class="ls${woRev === "this" ? " on" : ""}" data-worev="this">📊 Diese Woche</button><button class="ls${woRev === "last" ? " on" : ""}" data-worev="last">Letzte Woche</button>${woRev ? `<button class="ls" data-worev="">✕</button>` : ""}</div>` + (woRev ? woRevHtml(W, P.all ? P : null) : "");
  }
  $("#woBody").innerHTML = h;
  woTick();
}
$("#woBody").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.worev !== undefined) { woRev = b.dataset.worev || false; renderWoop(); return; }
  if (b.dataset.wocopy) { const t = woRevText(woWeek(b.dataset.wocopy)); navigator.clipboard.writeText(t).then(() => toast("Kopiert. Im Planungs-Chat beim Wochenrückblick einfügen."), () => prompt("Kopieren:", t)); return; }
  if (b.dataset.wonew) { woK = b.dataset.wonew; woForm = true; woTuHand = false; renderWoop(); $("#woW").focus(); return; }
  if (b.dataset.wok) { const w = $("#woW").value, o = $("#woO").value, ob = $("#woOb").value, p = $("#woP").value, tu = ($("#woTu") || {}).value || ""; woK = b.dataset.wok; renderWoop(); $("#woW").value = w; $("#woO").value = o; $("#woOb").value = ob; $("#woP").value = p; if ($("#woTu")) $("#woTu").value = tu; return; }
  if (b.dataset.wox) { woForm = false; woDeb = null; woTask = null; woTuHand = false; renderWoop(); return; }
  if (b.dataset.wofrog) { $("#woW").value = (D.tasks.find(t => !t.done && t.frog) || {}).t || ""; woTuAuto(); return; }
  if (b.dataset.woob) {
    $("#woOb").value = b.dataset.woob;
    document.querySelectorAll("#woObs button").forEach(x => x.classList.toggle("main", x === b));
    if (!$("#woP").value || Object.values(WOOP_OB).includes($("#woP").value)) $("#woP").value = WOOP_OB[b.dataset.woob];
    return;
  }
  if (b.dataset.wosave) {
    const w = $("#woW").value.trim(), ob = $("#woOb").value.trim(), p = $("#woP").value.trim().replace(/\.$/, "");
    if (!w) { toast("Was willst du in dieser Session schaffen?"); return; }
    if (!ob || !p) { toast("Hindernis und Plan fehlen noch."); return; }
    const k = woK;
    const snap = JSON.stringify(D), now = new Date();
    ton("gong"); D.woop.push({id: uid(), task: woTask && D.tasks.some(t => t.id === woTask && !t.done) ? woTask : "", ts: now.getTime(), d: todayIso, t: String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0"), k, w, o: $("#woO").value.trim(), ob, p, res: "", ...woTuVon(($("#woTu") || {}).value)});
    D.log.push({id: uid(), d: todayIso, a: "WOOP-Briefing gemacht", n: 1, note: w});
    woForm = false; woTask = null; woTuHand = false; save(null, 5); offerUndo("Session gestartet. +5 XP", snap); return;
  }
  if (b.dataset.woschnell) { // Schnellstart ohne Briefing (Vorschlag 26.12.2026): Anfangen ist die Hürde, also ein einziger Tipp
    if (D.woop.some(w => !w.res && w.d === todayIso)) return; const snap = JSON.stringify(D), now = new Date(), letzte = [...D.woop].reverse().find(w => WOOP_KIND[w.k] && !WOOP_KIND[w.k][2]);
    ton("gong"); D.woop.push({id: uid(), task: "", ts: now.getTime(), d: todayIso, t: String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0"), k: letzte ? letzte.k : "lern", w: "Nur 5 Minuten anfangen", o: "", ob: "", p: "", res: "", kurz: 1});
    save(null); offerUndo("Die Uhr läuft. Nur 5 Minuten.", snap); return;
  }
  const act = D.woop.find(w => !w.res && w.d === todayIso); if (!act) return;
  if (b.dataset.woart) { act.k = b.dataset.woart; save(null); return; }
  if (b.dataset.wodone) { woDeb = act.id; woN = null; renderWoop(); return; }
  if (b.dataset.won) { const c = document.getElementById("woTD"); if (c) woTaskDone = c.checked; woN = Number(b.dataset.won); renderWoop(); return; }
  if (b.dataset.wodrop) { const snap = JSON.stringify(D); act.res = "ab"; save(null); offerUndo("Session geschlossen. Nächstes Mal klappt's.", snap); return; }
  if (b.dataset.wores) {
    const snap = JSON.stringify(D), kind = WOOP_KIND[act.k], a = kind && kind[1];
    act.res = b.dataset.wores; woDeb = null;
    let xp = 0;
    const n = act.kurz && woN === 0 ? 0 : woN || 1; act.n = n; woN = null;
    const tk = act.task && document.getElementById("woTD") && document.getElementById("woTD").checked ? D.tasks.find(t => t.id === act.task && !t.done) : null;
    if (tk) { tk.done = todayIso; nextOf(tk); act.taskDone = true; }
    const tf = a && n ? studium.turmFelder(act, D) : {}, tn = tf.tu ? D.studium.t.find(t => t.id === tf.tu).n : "";
    if (a && n) { const ac = D.actions.find(x => x.name === a); xp = (ac ? ac.xp : 0) * n; D.log.push({id: uid(), d: todayIso, a, n, note: "Session: " + act.w, ...tf}); }
    else if (act.kurz) { xp = 5; D.log.push({id: uid(), d: todayIso, a: "Einfach angefangen", n: 1, note: WOOP_KIND[act.k] ? WOOP_KIND[act.k][0].replace(/^\S+\s/, "") : ""}); }
    save(null, xp); offerUndo((a && n ? (n > 1 ? n + " × " : "") + a + " eingetragen" + (tn ? " bei " + tn : "") : act.kurz ? "Angefangen zählt. +5 XP" : "Session abgeschlossen") + (tk ? " · Aufgabe erledigt" : ""), snap);
  }
});
$("#woBody").addEventListener("input", e => { if (e.target.id === "woW") woTuAuto(); });
$("#woBody").addEventListener("change", e => {
  if (e.target.id === "woTu") { woTuHand = true; return; }
  if (e.target.id !== "woTuL") return; const act = D.woop.find(w => !w.res && w.d === todayIso); if (!act) return;
  const z = woTuVon(e.target.value); if (z.tu) { act.tu = z.tu; act.th = z.th; } else { delete act.tu; delete act.th; } save(null);
});
// ---------- Jahresziele (max. 3; 52 Wochen-Kästchen aus dem Log, 12 Monats-Etappen) ----------
// Harkin et al. 2016 (Fortschritt sichtbar machen), Koo & Fishbach 2012 (ab Jahresmitte „noch übrig“), Dai et al. 2014 (Neustart-Tage)
const MON = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"];
const ygYear = () => { const y = +todayIso.slice(0, 4); return todayIso.slice(5, 7) === "12" ? y + 1 : y; };
const w1Mon = Y => { const j4 = `${Y}-01-04`; return addDays(j4, -((dowOf(j4) + 6) % 7)); };
const ygWeeks = Y => Math.round((new Date(w1Mon(Y + 1)) - new Date(w1Mon(Y))) / 6048e5);
// Bedingung = {acts, target}; „__food“ zählt Tage mit Ernährungs-Tracking (MyFitnessPal über den Sync)
const YG_FOOD = "__food", ygActName = a => a === YG_FOOD ? "Ernährung getrackt (Tage)" : a === "Schrittziel erreicht" ? "Schrittziel erreicht (Tage)" : a;
function ygCount(c, from, to){
  const acts = (c.acts || []).filter(a => a !== YG_FOOD);
  let n = D.log.filter(r => r.d >= from && r.d <= to && acts.some(p => r.a === p || r.a.startsWith(p))).reduce((s, r) => s + (Number(r.n) || 1), 0);
  if ((c.acts || []).includes(YG_FOOD)) n += new Set(((D.body || {}).food || []).filter(f => f.d >= from && f.d <= to && f.kcal > 0).map(f => f.d)).size;
  return n;
}
const ygConds = g => [g, ...[].concat(g.and || [])].filter(c => c && (c.acts || []).length);
function ygCells(g, Y){
  const W = ygWeeks(Y), m0 = w1Mon(Y), out = [];
  for (let k = 1; k <= W; k++) {
    const a = addDays(m0, 7 * (k - 1)), b = addDays(a, 6), CC = ygConds(g), cnt = CC.map(c => ygCount(c, a, b)), auto = cnt[0] || 0;
    const ov = (g.wk || {})[k], done = ov === 1 ? true : ov === 0 ? false : CC.length ? CC.every((c, i) => cnt[i] >= (c.target || 1)) : false;
    const months = new Set([a.slice(5, 7), b.slice(5, 7)]); const restart = k === 1 || [...Array(7)].some((_, i) => addDays(a, i).slice(8) === "01");
    out.push({k, a, b, auto, cnt, done, ov, fehlt: CC.map((c, i) => cnt[i] >= (c.target || 1) ? -1 : i).filter(i => i >= 0), cur: a <= todayIso && todayIso <= b, fut: a > todayIso, restart, mon: a.slice(0, 7)});
  }
  // Joker-Woche (Ramsis 25.12.): Einmal im Monat zählt eine abgeschlossene Woche mit 2 von 3 Bedingungen. Der Monat ist der des Montags.
  if (ygConds(g).length === 3) { const weg = new Set(); out.forEach(c => { if (!c.done && c.ov === undefined && c.b < todayIso && c.fehlt.length === 1 && !weg.has(c.mon)) { weg.add(c.mon); c.done = c.joker = true; } }); }
  return out;
}
// Dieselbe Bedingung in 3 der letzten 4 Wochen verfehlt: Hinweis für den Monatsrückblick, sie anzupassen
function ygKlemmt(g, C){
  const L = C.filter(c => c.b < todayIso).slice(-4), CC = ygConds(g); if (L.length < 4) return "";
  const i = CC.findIndex((_, i) => L.filter(c => c.fehlt.includes(i)).length >= 3); return i < 0 ? "" : `${CC[i].target}× ${CC[i].acts.map(ygActName).join(" / ")}`;
}
// Seelensteine aus den Jahreszielen (Ramsis 25.12.): 1 je geschaffter Zielwoche, 3 je Monats-Etappe. D.ui.seelen = {"2027:zielId:w5": 1}, damit nichts doppelt zählt.
const SEELE = {w: 1, m: 3};
function seelenGutschreiben(){
  const Y = +todayIso.slice(0, 4), G = (D.yg[Y] || {}).goals || []; if (!loaded || state.preview || !G.length) return false;
  const da = D.ui.seelen || {}, neu = [];
  G.forEach(g => { ygCells(g, Y).forEach(c => { const id = `${Y}:${g.id}:w${c.k}`; if (c.done && c.b < todayIso && !da[id]) neu.push([id, SEELE.w]); }); (g.ms || []).forEach((m, i) => { const id = `${Y}:${g.id}:m${i}`; if (m.t && m.d && !da[id]) neu.push([id, SEELE.m]); }); });
  if (!neu.length) return false;
  const n = neu.reduce((s, x) => s + x[1], 0), w = neu.filter(x => /:w/.test(x[0])).length, m = neu.length - w; D.ui.seelen = {...da, ...Object.fromEntries(neu)}; D.inv.seelen += n;
  celeQ.push([`+${n} ◆ Seelensteine`, `Aus deinen Jahreszielen: ${[w ? `${w} ${w === 1 ? "Zielwoche" : "Zielwochen"}` : "", m ? `${m} ${m === 1 ? "Etappe" : "Etappen"}` : ""].filter(Boolean).join(" und ")}. Damit kaufst du Begleiter und Reittiere.`, true]);
  return true;
}
// v118, Punkt 3 der Liste (Ramsis 29.12.2026): Begleiter und Reittier desselben Zeitalters sind ein Paar. Jedes volle Paar gibt einmal 3 Seelensteine (bis v120 je Saison, seit v121 einmal im Prolog und einmal in der Sammlung ab 2027).
// Gemerkt in D.ui.seelen = {"2027:paar:3": 3}. Solange das Vorjahr noch nicht gepackt ist, zählt nichts: Sonst gäbe es die Tiere von gestern am 01.01. doppelt.
const PAAR = 3;
function paare(){ const hab = new Set(D.inv.pets), Z = {}; TIERE.filter(tierFertig).forEach(t => { (Z[t.z] = Z[t.z] || []).push(t); }); return Object.keys(Z).map(Number).sort((a, b) => a - b).map(z => ({z, L: Z[z], voll: Z[z].every(t => hab.has(t.id))})).filter(p => p.L.some(t => t.kind === "pet") && p.L.some(t => t.kind === "mount")); }
function paarGutschreiben(){
  if (!loaded || state.preview || truheOffen()) return false;
  const Y = todayIso.slice(0, 4), da = D.ui.seelen || {}, seit = k => +k.slice(0, 4) > truheJahr(), schon = new Set(Object.keys(da).filter(k => /:paar:/.test(k) && seit(k) === seit(Y)).map(k => k.split(":paar:")[1])), neu = paare().filter(p => p.voll && !schon.has(String(p.z))); if (!neu.length) return false; // v121: jedes Paar zählt einmal, nicht mehr je Saison. Der Prolog zählt für sich, seine Tiere und Seelensteine liegen in der Truhe
  D.ui.seelen = {...da, ...Object.fromEntries(neu.map(p => [`${Y}:paar:${p.z}`, PAAR]))}; D.inv.seelen += PAAR * neu.length;
  celeQ.push([`+${PAAR * neu.length} ◆ Seelensteine`, `Sammelbuch: ${neu.map(p => p.L.map(t => t.n).join(" und ")).join(", ")} ${neu.length === 1 ? "sind ein volles Paar" : "sind volle Paare"}.`, true]);
  return true;
}
// v118, Punkt 4 der Liste (Ramsis 29.12.2026): 12 von 12 Etappen eines Jahresziels geben den Umhang seines Denkmals, er bleibt für immer. Gemerkt in D.ui.dku = {"2027:gipfel": "2027-12-20"}
function umhangGutschreiben(){
  if (!loaded || state.preview) return false;
  const da = D.ui.dku || {}, neu = []; Object.keys(D.yg || {}).forEach(y => denkJetzt(+y).forEach(x => { if (x.n >= 12 && DENKUMHANG[x.art] && !da[`${y}:${x.art}`]) neu.push([`${y}:${x.art}`, x]); })); if (!neu.length) return false;
  D.ui.dku = {...da, ...Object.fromEntries(neu.map(([id]) => [id, todayIso]))};
  neu.forEach(([, x]) => { const u = DENKUMHANG[x.art], n = u.replace(/^[^:]*:\s*/, ""), hat = D.inv.skins.includes(u); if (!hat) D.inv.skins.push(u); celeQ.push([hat ? "12 von 12, wieder geschafft" : "Neuer Umhang: " + n, `${DENKNAME[x.art]} vollendet, alle 12 Etappen von „${x.titel}“. ${hat ? `Der Umhang ${n} gehört dir schon.` : `Der Umhang ${n} liegt bei deiner Rüstung und bleibt für immer.`}`, true]); });
  return true;
}
// Denkmäler im Dorf: gezeigter Bauabschnitt in D.ui.denk = {2027: {zielId: n}}
const denkJahr = () => ((D.yg[+todayIso.slice(0, 4)] || {}).goals || []).length ? +todayIso.slice(0, 4) : ygYear();
function denkJetzt(jahr = denkJahr()){
  const G = (D.yg[jahr] || {}).goals || [], stand = (D.ui.denk || {})[jahr] || {};
  return denkmaeler(G, g => { const C = ygCells(g, jahr); return {da: C.filter(c => c.done && !c.fut).length, alle: C.length}; }).map(x => ({...x, zeigt: jahr === denkJahr() ? Math.min(x.n, stand[x.gid] || 0) : x.n}));
}
const YG_TPL = [
  {ic: "💪", title: "Fitter werden (Ski, Ausdauer, Kraft)", area: "koerper", acts: ["Krafttraining", "Ausdauertraining", "Sport gemacht"], target: 2, and: [{acts: [YG_FOOD], target: 5}, {acts: ["Schrittziel erreicht"], target: 5}], why: ""},
  {ic: "📚", title: "Studium mit festen Lernblöcken", area: "studium", acts: ["Lernblock"], target: 3, why: ""},
  {ic: "🎤", title: "Sicher präsentieren und argumentieren", area: "auftritt", acts: ["Vortrag"], target: 1, why: ""},
  {ic: "📈", title: "Vermögen aufbauen", area: "finanz", acts: ["Spar- oder Investitionsschritt", "Finanzen gelernt", "Budget-Check"], target: 1, why: ""}
];
let ygEdit = null, ygSel = null, ygImp = false;
// Import: Ziele als Text aus dem App-Chat einfügen (bleibt privat, nichts davon steht im öffentlichen Code)
function ygImport(txt){
  let o; try { o = JSON.parse(txt.trim().replace(/^```(json)?|```$/g, "")); } catch(e) { toast("Text nicht lesbar. Bitte den ganzen Block aus dem Chat kopieren."); return; }
  const Y = +(o.year || ygYear()), L = Array.isArray(o.goals) ? o.goals : [];
  if (!L.length) { toast("Im Text ist kein Ziel."); return; }
  const cond = c => ({acts: [].concat(c.acts || []).map(String).slice(0, 3), target: Math.max(1, Math.min(50, parseInt(c.target) || 1))});
  // Zusammenführen: gleicher Titel = nur die mitgeschickten Felder ändern; neuer Titel = hinzufügen (max. 3); andere Ziele bleiben
  const old = JSON.parse(JSON.stringify((D.yg[Y] || {}).goals || [])), goals = old.slice(); let upd = 0, add = 0;
  for (const g of L) {
    const title = String(g.title || "").slice(0, 80); if (!title) continue;
    const m = goals.find(x => x.title === title);
    const ms = Array.isArray(g.ms) && g.ms.some(Boolean) ? MON.map((_, i) => { const t = String((g.ms[i] || "")).slice(0, 80), om = m && (m.ms || [])[i]; return {t, d: om && om.d && om.t === t ? om.d : ""}; }) : null;
    if (m) {
      if (g.ic) m.ic = String(g.ic).slice(0, 4); if (g.area && AREAS[g.area]) m.area = g.area; if (g.why) m.why = String(g.why).slice(0, 200);
      if (g.acts) Object.assign(m, cond(g)); if (g.and) m.and = [].concat(g.and).slice(0, 2).map(cond).filter(c => c.acts.length);
      if (ms) m.ms = ms; upd++;
    } else {
      if (goals.length >= 3) { toast(`Höchstens 3 Jahresziele: „${title}“ nicht übernommen.`); continue; }
      goals.push({id: uid(), ic: String(g.ic || "🎯").slice(0, 4), title, area: AREAS[g.area] ? g.area : "diszi", why: String(g.why || "").slice(0, 200), ...cond(g),
        ...(g.and ? {and: [].concat(g.and).slice(0, 2).map(cond).filter(c => c.acts.length)} : {}), ms: ms || MON.map(() => ({t: "", d: ""})), wk: {}}); add++;
    }
  }
  if (!upd && !add) return;
  const snap = JSON.stringify(D); D.yg[Y] = {...(D.yg[Y] || {}), goals, from: (D.yg[Y] || {}).from || todayIso};
  const first = !D.log.some(r => r.a === "Jahresziele festgelegt" && r.d >= `${Y - 1}-12-01`);
  if (first) { if (!D.actions.some(x => x.name === "Jahresziele festgelegt")) D.actions.push({name: "Jahresziele festgelegt", skill: "Disziplin", type: "Jahresziele", xp: 50, gold: 0, hint: "Event Jahreswende", custom: true}); D.log.push({id: uid(), d: todayIso, a: "Jahresziele festgelegt", n: 1, note: String(Y)}); }
  ygImp = false; save(null, first ? 50 : 0); offerUndo(`${Y}: ${add ? add + " Ziel" + (add > 1 ? "e" : "") + " neu" : ""}${add && upd ? ", " : ""}${upd ? upd + " aktualisiert" : ""}${first ? " · +50 XP" : ""}`, snap);
}
function ygDraft(g){ return JSON.parse(JSON.stringify(g || {id: uid(), ic: "🎯", title: "", area: "diszi", acts: [], target: 1, why: "", ms: MON.map(() => ({t: "", d: ""})), wk: {}})); }
function renderYG(){
  const Y = ygYear(), yd = D.yg[Y] || {goals: []}, G = yd.goals;
  $("#ygYear").textContent = Y;
  const startIn = Math.round((new Date(w1Mon(Y)) - new Date(todayIso)) / 864e5);
  $("#ygInfo").textContent = G.length ? (startIn > 0 ? `startet in ${startIn} Tagen (Woche 1 ab ${deOf(w1Mon(Y))})` : "") : "";
  let h = "";
  if (ygEdit) {
    const e = ygEdit, actOpts = [...new Set(D.actions.map(a => a.name))].sort((a, b) => a.localeCompare(b, "de"));
    const opts = [YG_FOOD, ...actOpts];
    const sel = (v, i, k) => `<select class="in" data-${k}="${i}"><option value="">– keine –</option>${(v && !opts.includes(v) ? [v] : []).concat(opts).map(n => `<option value="${esc(n)}"${n === v ? " selected" : ""}>${esc(ygActName(n))}${opts.includes(n) ? "" : " (alle Arten)"}</option>`).join("")}</select>`;
    const AN = [].concat(e.g.and || []); while (AN.length < 2) AN.push({acts: [], target: 1});
    h = `<div class="ygform">
      ${!e.id0 && G.length < 3 ? `<div class="pnote">Vorlage aus deinen Fokuszielen (danach frei anpassbar):</div><div class="trch">${YG_TPL.filter(t => !G.some(g => g.title === t.title)).map((t, i) => `<button type="button" class="btn sm" data-ygtpl="${YG_TPL.indexOf(t)}">${t.ic} ${esc(t.title)}</button>`).join("")}</div>` : ""}
      <div class="ygr"><input class="in ygic" data-yf="ic" value="${esc(e.g.ic)}" maxlength="4" aria-label="Symbol"><input class="in" data-yf="title" value="${esc(e.g.title)}" placeholder="Ziel, z. B. Fitter werden für den Skiurlaub"></div>
      <label>Warum ist dir das wichtig? <small>(1 Satz, hilft an schwachen Tagen)</small><input class="in" data-yf="why" value="${esc(e.g.why)}"></label>
      <label>Bereich <select class="in" data-yf="area">${Object.entries(AREAS).map(([k, a]) => `<option value="${k}"${k === e.g.area ? " selected" : ""}>${a[1]} ${esc(a[0])}</option>`).join("")}</select></label>
      <div>Woche geschafft, wenn im Log steht: <small class="pnote">(leer lassen = Kästchen selbst abhaken)</small></div>
      <div class="ygacts">${[0, 1, 2].map(i => sel((e.g.acts || [])[i] || "", i, "yga")).join("")}</div>
      <label class="ygt">… mindestens <input class="in qty" type="number" min="1" max="50" data-yf="target" value="${e.g.target || 1}"> Mal pro Woche</label>
      ${AN.map((an, j) => `<details${(an.acts || []).length ? " open" : ""}><summary>UND zusätzlich (${j + 2}. Bedingung, optional)</summary><div class="ygacts" style="margin-top:6px">${[0, 1, 2].map(i => sel((an.acts || [])[i] || "", i, "ygb" + j)).join("")}</div>
      <label class="ygt">… mindestens <input class="in qty" type="number" min="1" max="50" data-ygbt="${j}" value="${an.target || 1}"> Mal pro Woche</label></details>`).join("")}
      <details${(e.g.ms || []).some(m => m.t) ? " open" : ""}><summary>12 Monats-Etappen (Ergebnis, optional)</summary><div class="ygms">${MON.map((m, i) => `<label><span>${m}</span><input class="in" data-ygm="${i}" value="${esc(((e.g.ms || [])[i] || {}).t || "")}" placeholder="${i === 2 ? "z. B. 10 km am Stück laufen" : ""}"></label>`).join("")}</div></details>
      <div class="trb"><button class="btn sm main" data-ygsave="1">Speichern</button>${e.id0 ? `<button class="btn sm" data-ygdel="1">Ziel löschen</button>` : ""}<button class="btn sm" data-ygx="1">Abbrechen</button></div></div>`;
  } else if (!G.length) {
    h = `<p class="pnote">Höchstens 3 Ziele fürs Jahr ${Y}. Jedes bekommt 52 Wochen-Kästchen, die sich aus deinen Einträgen füllen (z. B. 2 Trainings pro Woche), und 12 Monats-Etappen. Bis Juni siehst du, was du geschafft hast, ab Juli, was noch übrig ist. Neustart-Wochen (Monatsanfang) sind markiert: Eine verpasste Woche ist nur ein Kästchen.</p><div class="trb"><button class="btn sm main" data-ygnew="1">🎯 Erstes Ziel festlegen</button></div>`;
  } else {
    const half = todayIso >= `${Y}-07-01`, dkA = Object.fromEntries(denkJetzt(+Y).map(x => [x.gid, x.art])), uName = g => (DENKUMHANG[dkA[g.id]] || "").replace(/^[^:]*:\s*/, "");
    h = G.map(g => {
      const C = ygCells(g, Y), past = C.filter(c => !c.fut), done = C.filter(c => c.done).length, cur = C.find(c => c.cur);
      const msDone = (g.ms || []).filter(m => m.t && m.d).length, msAll = (g.ms || []).filter(m => m.t).length;
      const jk = C.filter(c => c.joker).length, klemmt = ygKlemmt(g, C), head = half ? `noch ${C.length - past.length} Wochen übrig · ${done} geschafft` : `${done} von ${C.length} Wochen geschafft`;
      const months = MON.map((m, i) => { const ms = (g.ms || [])[i] || {}; return `<button type="button" class="ygm${ms.d ? " on" : ""}${ms.t ? "" : " empty"}${+todayIso.slice(5, 7) === i + 1 && todayIso.startsWith(Y) ? " now" : ""}" data-ygms="${g.id}:${i}" title="${esc(ms.t || "keine Etappe")}">${m}</button>`; }).join("");
      const sm = ygSel && ygSel.g === g.id ? (g.ms || [])[ygSel.i] : null;
      return `<div class="ygc"><div class="ygh"><span class="ygi">${esc(g.ic || "🎯")}</span><div><b>${esc(g.title)}</b><small>${esc(AREAS[g.area] ? AREAS[g.area][0] : "")}${ygConds(g).length ? " · pro Woche: " + ygConds(g).map(c => `${c.target}× ${esc(c.acts.map(ygActName).join(" / "))}`).join(" UND ") : " · selbst abhaken"}</small>${g.why ? `<i>„${esc(g.why)}“</i>` : ""}</div><button class="x" data-ygedit="${g.id}" aria-label="Ziel bearbeiten">✏️</button></div>
        <div class="ygbar"><span>${head}</span>${cur && ygConds(g).length ? `<span>Diese Woche: ${ygConds(g).map((c, i) => `${cur.cnt[i]}/${c.target}`).join(" + ")}${cur.done ? " ✓" : ""}</span>` : ""}</div>
        <div class="yggrid">${C.map(c => `<button type="button" class="ygw${c.joker ? " jk" : c.done ? " on" : c.fut ? " fut" : c.cur ? "" : " miss"}${c.cur ? " cur" : ""}${c.restart ? " rs" : ""}${c.ov !== undefined ? " ov" : ""}" data-ygw="${g.id}:${c.k}" title="Woche ${c.k} (${deOf(c.a)}–${deOf(c.b)})${ygConds(g).length ? ": " + ygConds(g).map((x, i) => `${c.cnt[i]}/${x.target}`).join(" + ") : ""}${c.joker ? " · Joker-Woche: 2 von 3 Bedingungen" : ""}${c.restart ? " · Neustart" : ""}"${c.fut ? " disabled" : ""}></button>`).join("")}</div>
        ${ygConds(g).length === 3 ? `<small class="pnote ygjk"><i class="ygw jk"></i> Joker-Woche: Einmal im Monat reichen 2 von 3 Bedingungen.${jk ? ` Bisher ${jk}.` : ""}</small>` : ""}${klemmt ? `<small class="pnote ygkl">„${esc(klemmt)}“ hat in 3 der letzten 4 Wochen gefehlt. Vorschlag: im Monatsrückblick anpassen, statt dich zu quälen.</small>` : ""}
        <div class="ygmonths">${months}</div>
        ${sm ? `<div class="ygmsd"><b>${MON[ygSel.i]}:</b> ${esc(sm.t || "keine Etappe eingetragen")}${sm.t ? ` <button class="btn sm${sm.d ? "" : " main"}" data-ygmsdone="${g.id}:${ygSel.i}">${sm.d ? "↺ Wieder offen" : "✓ Etappe geschafft +25 XP, +3 ◆"}</button>` : ` <button class="btn sm" data-ygedit="${g.id}">Etappe eintragen</button>`}</div>` : msAll ? `<small class="pnote">Etappen: ${msDone}/${msAll} · Monat antippen für Details${uName(g) ? (D.ui.dku || {})[`${Y}:${dkA[g.id]}`] ? ` · Umhang ${uName(g)} verdient` : ` · 12 von 12 geben den Umhang ${uName(g)}` : ""}</small>` : ""}
      </div>`;
    }).join("") + `<div class="trb">${G.length < 3 ? `<button class="btn sm" data-ygnew="1">+ Ziel hinzufügen (${G.length}/3)</button>` : ""}</div><p class="pnote">Kästchen: gefüllt = Woche geschafft, gold = Joker-Woche, rot umrandet = verpasst, heller Strich = Neustart-Woche. Antippen setzt eine Woche von Hand (z. B. Training ohne Uhr).</p>`;
  }
  if (!ygEdit) h += ygImp ? `<div class="ygform"><label>Ziele aus dem App-Chat einfügen<textarea class="in" id="ygImpT" rows="5" placeholder="Den Block aus dem Chat hier einfügen"></textarea></label><div class="trb"><button class="btn sm main" data-ygimpok="1">Übernehmen</button><button class="btn sm" data-ygimp="1">Abbrechen</button></div></div>` : `<div class="trb"><button class="btn sm" data-ygimp="1">📋 Ziele aus dem Chat einfügen</button></div>`;
  $("#ygBody").innerHTML = h;
}
function ygReadForm(){
  const e = ygEdit, r = $("#ygBody");
  r.querySelectorAll("[data-yf]").forEach(i => { e.g[i.dataset.yf] = i.dataset.yf === "target" ? Math.max(1, parseInt(i.value) || 1) : i.value.trim(); });
  e.g.acts = [...r.querySelectorAll("[data-yga]")].map(s => s.value).filter(Boolean);
  const AND = [0, 1].map(j => ({acts: [...r.querySelectorAll(`[data-ygb${j}]`)].map(s => s.value).filter(Boolean), target: Math.max(1, parseInt((r.querySelector(`[data-ygbt="${j}"]`) || {}).value) || 1)})).filter(c => c.acts.length);
  if (AND.length) e.g.and = AND; else delete e.g.and;
  e.g.ms = MON.map((_, i) => ({t: (r.querySelector(`[data-ygm="${i}"]`) || {}).value ? r.querySelector(`[data-ygm="${i}"]`).value.trim() : "", d: ((e.g.ms || [])[i] || {}).d || ""}));
}
$("#ygBody").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  const Y = ygYear();
  if (b.dataset.ygimp) { ygImp = !ygImp; renderYG(); if (ygImp) $("#ygImpT").focus(); return; }
  if (b.dataset.ygimpok) { ygImport($("#ygImpT").value); return; }
  if (b.dataset.ygnew) { ygEdit = {g: ygDraft()}; renderYG(); $("#ygBody [data-yf=title]").focus(); return; }
  if (b.dataset.ygedit) { const g = D.yg[Y].goals.find(x => x.id === b.dataset.ygedit); ygEdit = {g: ygDraft(g), id0: g.id}; ygSel = null; renderYG(); return; }
  if (b.dataset.ygx) { ygEdit = null; renderYG(); return; }
  if (b.dataset.ygtpl) { ygReadForm(); const t = YG_TPL[+b.dataset.ygtpl]; Object.assign(ygEdit.g, {ic: t.ic, title: t.title, area: t.area, acts: t.acts.slice(), target: t.target}); if (t.and) ygEdit.g.and = JSON.parse(JSON.stringify(t.and)); else delete ygEdit.g.and; renderYG(); return; }
  if (b.dataset.ygsave) {
    ygReadForm(); const g = ygEdit.g;
    if (!g.title) { toast("Wie heißt dein Ziel?"); return; }
    const snap = JSON.stringify(D); D.yg[Y] = D.yg[Y] || {goals: [], from: todayIso};
    const L = D.yg[Y].goals, i = L.findIndex(x => x.id === g.id);
    if (i >= 0) L[i] = g; else { if (L.length >= 3) { toast("Höchstens 3 Jahresziele."); return; } L.push(g); }
    const first = !D.log.some(r => r.a === "Jahresziele festgelegt" && r.d >= `${Y - 1}-12-01`);
    ygEdit = null;
    if (first) { if (!D.actions.some(x => x.name === "Jahresziele festgelegt")) D.actions.push({name: "Jahresziele festgelegt", skill: "Disziplin", type: "Jahresziele", xp: 50, gold: 0, hint: "Event Jahreswende", custom: true}); D.log.push({id: uid(), d: todayIso, a: "Jahresziele festgelegt", n: 1, note: String(Y)}); }
    save(null, first ? 50 : 0); offerUndo(first ? `Erstes Jahresziel steht! +50 XP` : "Jahresziel gespeichert", snap); return;
  }
  if (b.dataset.ygdel) { if (!confirm("Dieses Jahresziel löschen?")) return; const snap = JSON.stringify(D); D.yg[Y].goals = D.yg[Y].goals.filter(x => x.id !== ygEdit.id0); ygEdit = null; save(null); offerUndo("Jahresziel gelöscht", snap); return; }
  if (b.dataset.ygw) {
    const [gid, k] = b.dataset.ygw.split(":"), g = D.yg[Y].goals.find(x => x.id === gid), c = ygCells(g, Y)[+k - 1];
    const snap = JSON.stringify(D); g.wk = g.wk || {};
    // Kreislauf: automatisch → von Hand geschafft → von Hand offen → automatisch (ohne Aktionen: geschafft ↔ offen)
    if (!ygConds(g).length) { if (g.wk[k] === 1) delete g.wk[k]; else g.wk[k] = 1; }
    else if (g.wk[k] === undefined) g.wk[k] = c.done ? 0 : 1; else delete g.wk[k];
    save(null); offerUndo(`Woche ${k}: ${ygCells(g, Y)[+k - 1].done ? "geschafft" : "offen"}${g.wk[k] === undefined ? " (automatisch)" : " (von Hand)"}`, snap); return;
  }
  if (b.dataset.ygms) { const [gid, i] = b.dataset.ygms.split(":"); ygSel = ygSel && ygSel.g === gid && ygSel.i === +i ? null : {g: gid, i: +i}; renderYG(); return; }
  if (b.dataset.ygmsdone) {
    const [gid, i] = b.dataset.ygmsdone.split(":"), g = D.yg[Y].goals.find(x => x.id === gid), m = g.ms[+i], snap = JSON.stringify(D);
    if (m.d) { m.d = ""; const li = D.log.map(r => r.a === "Jahresziel-Etappe erreicht" && r.note === `${g.title}: ${MON[+i]}`).lastIndexOf(true); if (li >= 0) D.log.splice(li, 1); const sid = `${Y}:${gid}:m${i}`; if ((D.ui.seelen || {})[sid]) { D.inv.seelen = Math.max(0, D.inv.seelen - D.ui.seelen[sid]); delete D.ui.seelen[sid]; } save(null); offerUndo("Etappe wieder offen", snap); }
    else { m.d = todayIso; D.log.push({id: uid(), d: todayIso, a: "Jahresziel-Etappe erreicht", n: 1, note: `${g.title}: ${MON[+i]}`}); save(null, 25); offerUndo(`Etappe ${MON[+i]} geschafft! +25 XP`, snap); }
  }
});
// ---------- Clash-Zentrale (ohne XP): Bauarbeiter-Timer, Liga, CK/CWL, Clanstadt, Clanspiele, Goldpass, Events ----------
const COC_MODS = {bau: "Bauarbeiter", rank: "Liga-Angriffe", ck: "Clankrieg", cwl: "CWL", raid: "Clanstadt", games: "Clanspiele", gold: "Goldpass", events: "Events"};
let cocUi = null; // {a: acctId, b: builderIndex} oder {set: true}
// Ranked-Ligen: 1–33, danach Legende III, II, I (Index 34–36)
const LG_MAX = 36, lgName = i => !i ? "–" : i <= 33 ? "Liga " + i : "Legende " + ["III", "II", "I"][i - 34];
function lgParse(r){ r = String(r || "").trim().toLowerCase(); let m; if ((m = r.match(/^(l|legende)\s*(i{1,3}|[123])$/))) { const v = {i: 1, ii: 2, iii: 3}[m[2]] || +m[2]; return 37 - v; } const n = parseInt(r); return n >= 1 && n <= 33 ? n : 0; }
const COC_SLOTS = ["⚒️ 1", "⚒️ 2", "⚒️ 3", "⚒️ 4", "⚒️ 5", "⚒️ 6", "🧪 Labor", "🐾 Tierhaus"];
const slotName = i => i < 6 ? "Bauarbeiter " + (i + 1) : i === 6 ? "Labor" : "Tierhaus";
const cocSlots = ac => { ac.builders = ac.builders || []; while (ac.builders.length < COC_SLOTS.length) ac.builders.push({end: 0, what: ""}); return ac.builders; };
const cocNow = () => Date.now();
const P_wk = () => cocMon(todayIso);
const cocMon = iso => addDays(iso, -((new Date(iso + "T12:00:00").getDay() + 6) % 7));
// Clankrieg: ab C.warAt (Start des Kampftags) 24 h Kampf, 24 h Vorbereitung im Wechsel. CWL: ab C.cwlAt 7 Kampftage zu je 24 h.
// Mit dem CWL-Start endet der Clankrieg-Rhythmus und muss danach neu gestartet werden.
const DAY = 864e5, CWL_DAYS = 7;
function cocWar(now){
  const C = D.coc, W = C.warAt || 0, L = C.cwlAt || 0, ck = {set: false, on: false, start: 0, end: 0, next: 0}, cw = {on: false, soon: L > now, start: L, day: 0, end: 0, over: false};
  if (L && now >= L) { const i = Math.floor((now - L) / DAY); if (i < CWL_DAYS) { cw.on = true; cw.day = i + 1; cw.start = L + i * DAY; cw.end = cw.start + DAY; } else cw.over = true; }
  if (W && !(L && W < L && now >= L)) {
    ck.set = true;
    if (now < W) ck.next = W;
    else { const st = W + Math.floor((now - W) / (2 * DAY)) * 2 * DAY; ck.start = st; ck.end = st + DAY; ck.on = !cw.on && now < ck.end; ck.next = st + 2 * DAY; }
  }
  return {ck, cw};
}
const fmtAt = t => new Date(t).toLocaleString("de-DE", {weekday: "short", day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit"});
const warKey = t => "ck:" + isoOf(new Date(t)), locVal = t => { const d = new Date(t); return `${isoOf(d)}T${pad(d.getHours())}:${pad(d.getMinutes())}`; };
function warLine(P){
  const {ck, cw} = P, now = cocNow(), out = [], dom = +todayIso.slice(8);
  if (cw.on) out.push(`🏆 CWL Kampftag ${cw.day} von ${CWL_DAYS}, noch ${fmtLeft(cw.end - now)}.`);
  else {
    if (cw.soon) out.push(`🏆 CWL ab ${fmtAt(D.coc.cwlAt)}.`);
    else if (dom <= 12 && !(D.coc.cwlAt && isoOf(new Date(D.coc.cwlAt)) >= addDays(todayIso.slice(0, 7) + "-01", -3))) out.push("🏆 CWL noch nicht gestartet.");
    if (ck.on) out.push(`⚔️ Kampftag läuft, noch ${fmtLeft(ck.end - now)} (bis ${fmtAt(ck.end)}).`);
    else if (ck.set) out.push(`🛡️ Kampftag ab ${fmtAt(ck.next)} (in ${fmtLeft(ck.next - now)}).`);
    else out.push(cw.over && D.coc.warAt ? "⚔️ CWL vorbei: Clankrieg neu starten, sobald der nächste Krieg feststeht." : D.coc.warAnchor && !D.coc.warAt ? "⚔️ Neu: Trag einmal ein, um wie viel Uhr der Kampftag startet." : "⚔️ Kein Clankrieg eingetragen.");
  }
  return out.join(" ");
}
function warForm(){
  if (!cocUi || !cocUi.war) return "";
  const cwl = cocUi.war === "cwl", {ck, cw} = cocWar(cocNow()), cur = cwl ? (cw.on || cw.soon ? D.coc.cwlAt : 0) : ck.on ? ck.start : ck.set ? ck.next : 0;
  return `<div class="cbed"><b>${cwl ? "Wann startet der erste CWL-Kampftag?" : "Wann startet der Kampftag?"}</b><small class="pnote">${cwl ? "Danach zählt die App 7 Kampftage zu je 24 Stunden. Der Clankrieg endet dann und wird nach der CWL neu gestartet." : "Ab dann 24 Stunden Kampf, 24 Stunden Vorbereitung, im Wechsel. Startet ein Krieg später, hier einfach die Zeit korrigieren."}</small><div class="trb">${cwl ? `<span class="pnote" style="margin:0;align-self:center">startet in</span>` : `<select class="in" id="cocWarM" style="max-width:130px" aria-label="Startet oder endet"><option value="s"${ck.on ? "" : " selected"}>startet in</option><option value="e"${ck.on ? " selected" : ""}>endet in</option></select>`}<input class="in" id="cocWarIn" placeholder="z. B. 8h 52m" autocomplete="off" style="max-width:150px"></div><small class="pnote">oder genaue Startzeit:</small><div class="trb"><input class="in" type="datetime-local" id="cocWarT" value="${locVal(cur || cocNow())}" style="max-width:230px"><button class="btn sm" data-cocwarnow="1">Jetzt</button></div><div class="trb"><button class="btn sm main" data-cocwarok="1">Speichern</button>${cur ? `<button class="btn sm" data-cocwarend="1">${cwl ? "CWL" : "Clankrieg"} beenden</button>` : ""}<button class="btn sm" data-cocx="1">Abbrechen</button></div></div>`;
}
// „startet in 8h 52m“ bzw. „endet in 5h 10m“ (wie im Spiel angezeigt) → Startzeit ausrechnen und ins Datumsfeld schreiben
function warRel(){
  const min = parseDur($("#cocWarIn").value); if (!min) return false;
  $("#cocWarT").value = locVal(cocNow() + min * 60000 - ($("#cocWarM") && $("#cocWarM").value === "e" ? DAY : 0)); return true;
}
function cocPeriod(){
  const C = D.coc, dom = +todayIso.slice(8), dow = new Date(todayIso + "T12:00:00").getDay();
  const {ck, cw} = cocWar(cocNow()), cwl = cw.on, ckDay = ck.on;
  const raid = dow === 5 || dow === 6 || dow === 0, fri = addDays(todayIso, -((dow + 2) % 7));
  const games = dom >= (C.gamesFrom || 22) && dom <= (C.gamesTo || 28);
  return {ck, cw, cwl, ckDay, raid, games, wk: cocMon(todayIso), fri, ym: todayIso.slice(0, 7)};
}
const cocGet = (a, k) => ((D.coc.done[a] || {})[k]) || 0;
function cocSet(a, k, v){ D.coc.done[a] = D.coc.done[a] || {}; if (v) D.coc.done[a][k] = v; else delete D.coc.done[a][k]; }
function cocItems(ac){
  const P = cocPeriod(), m = ac.mods || {}, out = [];
  if (m.rank) out.push(ac.rankDay ? {k: "rkd:" + todayIso, l: "Liga", n: ac.rankN || 8, unit: "Angriffe heute"} : {k: "rk:" + P.wk, l: "Liga", n: ac.rankN || 8, unit: "Angriffe/Woche"});
  if (m.cwl && P.cwl && ac.inCwl !== false) out.push({k: "cwl:" + isoOf(new Date(P.cw.start)), l: "CWL", n: 1, unit: "noch " + fmtLeft(P.cw.end - cocNow())});
  if (m.ck && !P.cwl && P.ckDay && ac.inCk !== false) out.push({k: warKey(P.ck.start), l: "Clankrieg", n: 2, unit: "noch " + fmtLeft(P.ck.end - cocNow())});
  if (m.raid && !P.raid && new Date(todayIso + "T12:00:00").getDay() === 4) out.push({k: "raidpre", l: "Clanstadt", n: 0, unit: "ab morgen", pre: true});
  if (m.raid && P.raid) out.push({k: "raid:" + P.fri, l: "Clanstadt", n: 6, unit: "Angriffe"});
  if (m.games && P.games) out.push(ac.gamesGoal ? {k: "cg:" + P.ym, l: "Clanspiele", n: ac.gamesGoal, unit: "Punkte", pts: true} : {k: "cg:" + P.ym, l: "Clanspiele", n: 1, unit: "Aufgabe"});
  if (m.gold) out.push({k: "gp:" + P.wk, l: "Goldpass", n: 1, unit: "diese Woche"});
  if (m.events) (D.coc.events || []).filter(e => e.end >= todayIso).forEach(e => out.push({k: "ev:" + e.id, l: e.t, n: 1, unit: "bis " + deOf(e.end), ev: true}));
  return out;
}
function parseDur(s){
  s = String(s || "").toLowerCase().replace(",", "."); let m, min = 0;
  if ((m = s.match(/^\s*(\d+):(\d{1,2})\s*$/))) return (+m[1]) * 60 + (+m[2]);
  for (const [, n, u] of s.matchAll(/(\d+(?:\.\d+)?)\s*(t|d|tag|tage|h|std|stunden?|m|min)/g)) min += +n * (/^(t|d)/.test(u) ? 1440 : /^(h|s)/.test(u) ? 60 : 1);
  return Math.round(min);
}
const fmtLeft = ms => { const m = Math.max(0, Math.round(ms / 60000)), d = Math.floor(m / 1440), h = Math.floor(m % 1440 / 60), mm = m % 60; return d ? `${d}T ${h}h` : h ? `${h}h ${mm}m` : `${mm}m`; };
// Tränke: 1 Stunde lang arbeiten Bauarbeiter 10x, Labor und Tierhaus 24x so schnell. Mehrere Tränke verlängern die Dauer, nicht das Tempo.
const TRANK = {bau: [10, "Bauarbeitertrank", "⚒️", [0, 1, 2, 3, 4, 5]], lab: [24, "Forschungstrank", "🧪", [6]], pet: [24, "Haustiertrank", "🐾", [7]]}, STD = 36e5;
const slotTy = i => i < 6 ? "bau" : i === 6 ? "lab" : "pet";
const boostW = (ac, ty, now) => Math.max(0, ((ac.boost || {})[ty] || 0) - now);           // restliche Trankzeit
// Helfer (Bauarbeiter-Gehilfe, Laborassistent): 1 Stunde pro Einsatz, jedes Level nimmt 1 Stunde zusätzlich vom Timer. Tränke wirken nicht auf sie, beides addiert sich.
const HELFER = {bau: ["Gehilfe", "👷"], lab: ["Laborassistent", "🧑‍🔬"]}, HELP_CD = 23 * STD;
// Tempo eines Platzes zum Zeitpunkt t; Abschnitte bis zum Ende von Trank bzw. Helfer
const speedAt = (ac, i, t) => { const ty = slotTy(i), h = ((ac.builders || [])[i] || {}).help; return (t < ((ac.boost || {})[ty] || 0) ? TRANK[ty][0] : 1) + (h && t < h.until ? h.lv : 0); };
const cuts = (ac, i, now) => [(ac.boost || {})[slotTy(i)] || 0, (((ac.builders || [])[i] || {}).help || {}).until || 0].filter(x => x > now).sort((a, b) => a - b);
function endAt(ac, i, now, work){ let t = now; for (const c of cuts(ac, i, now)) { const v = speedAt(ac, i, t), w = (c - t) * v; if (work <= w) return Math.round(t + work / v); work -= w; t = c; } return Math.round(t + work); }
function workOf(ac, i, now, end){ let t = now, work = 0; for (const c of [...cuts(ac, i, now), Infinity]) { const e = Math.min(c, end); if (e > t) { work += (e - t) * speedAt(ac, i, t); t = e; } } return work; }
function useTrank(ac, ty){
  const now = cocNow(), S = cocSlots(ac), run = TRANK[ty][3].filter(i => S[i].end > now), work = run.map(i => workOf(ac, i, now, S[i].end)); let best = 0;
  (ac.boost = ac.boost || {})[ty] = now + boostW(ac, ty, now) + STD;
  run.forEach((i, k) => { const e = endAt(ac, i, now, work[k]); best = Math.max(best, S[i].end - e); S[i].end = e; }); return {n: run.length, best};
}
function useHelp(ac, i){
  const now = cocNow(), ty = slotTy(i), b = cocSlots(ac)[i], work = workOf(ac, i, now, b.end), old = b.end;
  b.help = {until: now + STD, lv: (ac.helpLv || {})[ty] || 1}; b.end = endAt(ac, i, now, work); (ac.helpAt = ac.helpAt || {})[ty] = now; return old - b.end;
}
const helpReady = (ac, ty) => ((ac.helpAt || {})[ty] || 0) + HELP_CD;
function cocIcs(ac, i){
  const b = ac.builders[i], end = new Date(b.end), z = d => d.toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
  const ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//System Statusfenster//DE", "BEGIN:VEVENT", "UID:" + ac.id + "-" + i + "-" + b.end + "@system", "DTSTAMP:" + z(new Date()), "DTSTART:" + z(end), "DTEND:" + z(new Date(b.end + 15 * 60000)),
    "SUMMARY:" + (i < 6 ? "⚒️ " : i === 6 ? "🧪 " : "🐾 ") + ac.name + ": " + slotName(i) + " frei", "DESCRIPTION:" + (b.what || "Upgrade fertig").replace(/[,;\n]/g, " "), "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + slotName(i) + " frei", "TRIGGER:PT0M", "END:VALARM", "END:VEVENT", "END:VCALENDAR"].join("\r\n");
  const url = URL.createObjectURL(new Blob([ics], {type: "text/calendar"})), a = document.createElement("a");
  a.href = url; a.download = `${slotName(i)} ${ac.name.replace(/[^\w ]/g, "")}.ics`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 5000);
}
function cocCounts(ac){
  const now = cocNow(), m = ac.mods || {}, c = {free: 0, rank: 0, war: 0, raid: 0, other: 0};
  if (m.bau) cocSlots(ac).forEach(b => { if (!b.maxed && (!b.end || b.end <= now)) c.free++; });
  cocItems(ac).forEach(it => { if (it.pre) return; const left = Math.max(0, it.n - cocGet(ac.id, it.k)); if (!left) return; const t = it.k.split(":")[0];
    if (t === "rk" || t === "rkd") c.rank += left; else if (t === "ck" || t === "cwl") c.war += left; else if (t === "raid") c.raid += left; else c.other += it.pts ? 1 : left; });
  return c;
}
// v112: Clash-Tag für die Kriegsfestung (Ramsis 28.12.2026), vermerkt in D.coc.tage = {"2027-01-05": 1}. Ab Saison 2027 gibt jeder Clash-Tag 1 Punkt (festung in stand.js).
// Ein Tag zählt, wenn an ihm eine Aufgabe abgehakt wurde und bei den Accounts mit Stern nichts offen ist, das heute abläuft. Ist kein Account markiert, entscheiden alle.
// Heute läuft ab: Liga pro Tag immer. Clankrieg und CWL, wenn der Kampftag heute endet. Liga pro Woche, Clanstadt und Goldpass am Sonntag. Clanspiele am letzten Tag. Events am Enddatum.
// Freie Bauarbeiter zählen nicht. Geprüft wird beim Abhaken, nicht im Nachhinein: Die Zähler in D.coc.done kennen keinen Tagesverlauf.
function cocFaellig(it, P){
  if (it.pre) return false;
  const t = it.k.split(":")[0], so = new Date(todayIso + "T12:00:00").getDay() === 0, heute = ms => isoOf(new Date(ms)) === todayIso;
  return t === "rkd" || (t === "rk" || t === "gp" || t === "raid") && so || t === "ck" && heute(P.ck.end) || t === "cwl" && heute(P.cw.end)
    || t === "cg" && +todayIso.slice(8) >= (D.coc.gamesTo || 28) || t === "ev" && ((D.coc.events || []).find(e => "ev:" + e.id === it.k) || {}).end === todayIso;
}
function cocOffenHeute(){ const A = D.coc.accts || [], H = A.filter(a => a.main), P = cocPeriod(); return (H.length ? H : A).some(ac => cocItems(ac).some(it => cocFaellig(it, P) && cocGet(ac.id, it.k) < it.n)); }
function cocTag(mehr){ const T = D.coc.tage = D.coc.tage || {}; if (cocOffenHeute()) delete T[todayIso]; else if (mehr) T[todayIso] = 1; } // mehr = der Zähler ist gerade gestiegen
function cocFortInfo(){
  const A = (D.coc || {}).accts || []; if (!A.length) return null;
  const P = cocPeriod(), T = {free: 0, rank: 0, war: 0, raid: 0, other: 0}; A.forEach(ac => { const c = cocCounts(ac); for (const k in T) T[k] += c[k]; });
  return {free: T.free, atk: T.rank + T.war + T.raid, n: T.free + T.rank + T.war + T.raid + T.other, hot: T.free > 0 || T.war > 0};
}
// In-Game-Datenexport (Einstellungen → Weitere Einstellungen → Datenexport → Kopieren) einlesen: Timer = Sekunden ab „timestamp“
const COC_NAMES = {1000001: "Rathaus",
  28000000: "Barbarenkönig", 28000001: "Bogenschützenkönigin", 28000002: "Großer Wächter", 28000004: "Royaler Champion", 28000006: "Lakaienprinz",
  4000000: "Barbar", 4000001: "Bogenschützin", 4000002: "Kobold", 4000003: "Riese", 4000004: "Mauerbrecher", 4000005: "Ballon", 4000006: "Magier", 4000007: "Heiler", 4000008: "Drache", 4000009: "P.E.K.K.A"};
function cocParseExport(txt){
  let o; try { o = JSON.parse(String(txt).trim()); } catch(e) { return null; }
  if (!o || !o.timestamp || !Array.isArray(o.buildings)) return null;
  const t0 = o.timestamp * 1000, it = (x, kind) => ({end: t0 + x.timer * 1000, what: `${COC_NAMES[x.data] || kind} → ${(x.lvl || 0) + 1}`, dur: Math.round(x.timer / 60)});
  const bau = [...o.buildings.filter(x => x.timer), ...(o.heroes || []).filter(x => x.timer)].map(x => it(x, (o.heroes || []).includes(x) ? "Held" : x.lvl ? "Gebäude" : "Neubau")).sort((a, b) => a.end - b.end).slice(0, 6);
  const lab = [...(o.units || []), ...(o.spells || []), ...(o.siege_machines || [])].filter(x => x.timer).map(x => it(x, (o.spells || []).includes(x) ? "Zauber" : "Truppe"))[0] || null;
  const pet = (o.pets || []).filter(x => x.timer).map(x => it(x, "Tier"))[0] || null;
  return {tag: o.tag || "", at: t0, bau, lab, pet};
}
function cocApplyExport(ac, R){
  const S = cocSlots(ac);
  const fill = (b, v) => { if (!v || (b.help && (b.what !== v.what || b.help.until <= R.at))) delete b.help; b.end = v ? endAt(ac, S.indexOf(b), R.at, v.end - R.at) : 0; b.what = v ? v.what : ""; b.dur = v ? v.dur : 0; if (v) b.maxed = false; };
  const lanes = S.slice(0, 6).map((b, i) => i); let k = 0;
  lanes.forEach(i => { if (S[i].maxed && !R.bau[k]) return; fill(S[i], R.bau[k++] || null); });
  if (R.lab || !S[6].maxed) fill(S[6], R.lab); if (R.pet || !S[7].maxed) fill(S[7], R.pet);
  ac.tag = R.tag || ac.tag; ac.expAt = R.at;
}
// Upgrade-Plan pro Haupt-Account: Liste mit Ressourcen (Gold, Elixier, Dunkles Elixier), Summe oben
function resParse(v){ v = String(v || "").trim().toLowerCase().replace(/\s/g, ""); if (!v) return 0; const m = v.match(/^([\d.,]+)(mio|m|k|tsd)?$/); if (!m) return 0;
  let n = m[1]; if (m[2]) n = n.replace(",", "."); else n = n.replace(/[.,](?=\d{3}(\D|$))/g, "").replace(",", "."); n = parseFloat(n) || 0; return Math.round(n * (m[2] === "k" || m[2] === "tsd" ? 1e3 : m[2] ? 1e6 : 1)); }
const resFmt = n => n >= 1e6 ? String(Math.round(n / 1e5) / 10).replace(".", ",") + " Mio" : n >= 1e3 ? Math.round(n / 1e3) + "k" : String(n || 0);
const RES = [["g", "Gold", "🟡"], ["e", "Elixier", "🟣"], ["d", "Dunkles", "⚫"]];
let cocPlanOpen = {};
let cocPlanTab = {};
const PTY = [["bau", "⚒️ Bau"], ["lab", "🧪 Labor"], ["pet", "🐾 Tiere"]];
function planHtml(ac){
  const A = (ac.plan || []).map((x, j) => ({...x, j, ty: x.ty || "bau"})), tab = cocPlanTab[ac.id] || "bau", L = A.filter(x => x.ty === tab), open = cocPlanOpen[ac.id];
  const tot = RES.map(([k, l, ic]) => [ic, l, A.reduce((s, x) => s + (x[k] || 0), 0)]).filter(x => x[2]);
  const head = `<button type="button" class="planh" data-cocplan="${ac.id}">${open ? "▾" : "▸"} 📋 Plan ${A.length ? `(${A.length})` : ""}${tot.length ? ` · ${tot.map(t => t[0] + " " + resFmt(t[2])).join(" · ")}` : ""}</button>`;
  if (!open) return head;
  // Wann wird was gebraucht: Einträge der Reihe nach auf die frühesten freien Plätze dieses Typs verteilt
  const S = cocSlots(ac), now = cocNow(), idxs = tab === "lab" ? [6] : tab === "pet" ? [7] : [0, 1, 2, 3, 4, 5];
  const avail = idxs.filter(i => !S[i].maxed).map(i => Math.max(now, S[i].end || 0)).sort((a, b) => a - b);
  const when = q => q < avail.length ? avail[q] : null;
  const fmtW = t => t === null ? "danach" : t <= now + 60000 ? "jetzt" : new Date(t).toLocaleString("de-DE", {weekday: "short", hour: "2-digit", minute: "2-digit"}) + " Uhr";
  const nxt = L[0] ? `<div class="pnext">⏰ Als Nächstes: <b>${esc(L[0].t)}</b> ${fmtW(when(0)) === "jetzt" ? "<span class='now'>jetzt</span>" : "ab " + fmtW(when(0))}${RES.filter(r => L[0][r[0]]).length ? " · " + RES.filter(r => L[0][r[0]]).map(r => r[2] + " " + resFmt(L[0][r[0]])).join(" · ") : ""}</div>` : "";
  const tabs = `<div class="ptabs">${PTY.map(([k, l]) => { const n = A.filter(x => x.ty === k).length; return `<button type="button" class="ls${tab === k ? " on" : ""}" data-pltab="${ac.id}:${k}">${l}${n ? " " + n : ""}</button>`; }).join("")}</div>`;
  return head + `<div class="plan">${tabs}${nxt}${L.map((x, q) => `<div class="pli"><span><b>${esc(x.t)}</b><small>${RES.filter(r => x[r[0]]).map(r => r[2] + " " + resFmt(x[r[0]])).join(" · ") || "ohne Kosten"} · <span class="${fmtW(when(q)) === "jetzt" ? "now" : ""}">⏰ ${fmtW(when(q))}</span></small></span><span class="pla"><button type="button" class="x" data-plgo="${ac.id}:${x.j}" title="Starten">▶</button>${q ? `<button type="button" class="x" data-plup="${ac.id}:${x.j}:${L[q - 1].j}" title="Nach oben">▲</button>` : ""}<button type="button" class="x" data-pldel="${ac.id}:${x.j}" title="Erledigt/entfernen">✓</button></span></div>`).join("") || `<small class="pnote">Noch nichts geplant.</small>`}
    <div class="pladd"><input class="in" id="plT_${ac.id}" placeholder="${tab === "bau" ? "Was? z. B. Inferno-Turm → 11" : tab === "lab" ? "Was? z. B. Drache → 12" : "Was? z. B. Einhorn → 8"}"><div class="plres">${RES.map(([k, l, ic]) => `<input class="in" id="pl${k}_${ac.id}" placeholder="${ic} ${l}" inputmode="decimal">`).join("")}</div><button type="button" class="btn sm main" data-pladd="${ac.id}">+ Hinzufügen</button></div>
    <small class="pnote">Mengen wie 12,5m, 800k oder 250000. ▶ startet das Upgrade, sobald ${tab === "bau" ? "ein Bauarbeiter" : tab === "lab" ? "das Labor" : "das Tierhaus"} frei ist.</small></div>`;
}
function renderCoc(){
  const C = D.coc, A = C.accts || [], now = cocNow(), P = cocPeriod();
  let free = 0, open = 0, next = null;
  A.forEach(ac => { if ((ac.mods || {}).bau) cocSlots(ac).forEach(b => { if (b.maxed) return; if (!b.end || b.end <= now) free++; else if (!next || b.end < next.end) next = {end: b.end, n: ac.name}; }); cocItems(ac).forEach(it => { if (!it.pre && cocGet(ac.id, it.k) < it.n) open++; }); });
  $("#cocInfo").textContent = A.length ? `${free} frei (Bau/Labor/Tiere) · ${open} offen${next ? ` · nächster: ${next.n} in ${fmtLeft(next.end - now)}` : ""}${!state.fest ? "" : (C.tage || {})[todayIso] ? " · 🏰 Clash-Tag ✓" : cocOffenHeute() ? " · 🏰 heute läuft noch etwas ab" : ""}` : ""; // v112: zählt der heutige Tag schon für die Kriegsfestung?
  if (!A.length || (cocUi && cocUi.set)) {
    $("#cocBody").innerHTML = `<div class="ygform"><label>Deine Accounts, einer pro Zeile. Haupt-Accounts mit * am Anfang (alles: Bauarbeiter, Labor, Tierhaus, Liga, CK/CWL, Clanstadt, Clanspiele 4000, Goldpass, Events). Ohne * nur Liga, CK/CWL, Clanstadt und 1 Clanspiele-Aufgabe.<textarea class="in" id="cocSetT" rows="7" placeholder="*Hauptaccount&#10;*Zweitaccount&#10;Nebenaccount">${A.map(a => (a.main ? "*" : "") + a.name).join("\n")}</textarea></label>
      <div class="trb"><button class="btn sm main" data-cocsetok="1">Speichern</button>${A.length ? `<button class="btn sm" data-cocsetx="1">Abbrechen</button>` : ""}</div></div>`;
    return;
  }
  const CC = A.map(ac => [ac, cocCounts(ac)]), TT = CC.reduce((t, [, c]) => { for (const k in c) t[k] = (t[k] || 0) + c[k]; return t; }, {});
  const cell = v => v ? `<b>${v}</b>` : `<span class="z">–</span>`;
  const ovw = `<table class="covw"><thead><tr><th></th><th title="Frei: Bauarbeiter, Labor, Tierhaus">⚒️ frei</th><th>Liga</th><th>${P.cwl ? "CWL" : "CK"}</th><th>🏰</th><th>Rest</th></tr></thead><tbody>${CC.map(([ac, c]) => `<tr><td>${esc(ac.name)}</td><td>${(ac.mods || {}).bau ? cell(c.free) : ""}</td><td>${cell(c.rank)}</td><td>${cell(c.war)}</td><td>${cell(c.raid)}</td><td>${cell(c.other)}</td></tr>`).join("")}<tr class="tot"><td>Gesamt</td><td>${cell(TT.free)}</td><td>${cell(TT.rank)}</td><td>${cell(TT.war)}</td><td>${cell(TT.raid)}</td><td>${cell(TT.other)}</td></tr></tbody></table>`;
  const P2 = ovw + `<p class="pnote">${warLine(P)}${P.raid ? " 🏰 Clanstadt-Wochenende." : ""}${P.games ? " 🎲 Clanspiele laufen." : ""}</p>` + cocTestHtml() + warForm();
  const body = A.map(ac => {
    const m = ac.mods || {}, its = cocItems(ac);
    const bau = m.bau ? `<div class="cbau">${(() => { const S = cocSlots(ac), idx = [0, 1, 2, 3, 4, 5].sort((x, y) => { const f = j => S[j].maxed ? 3 : (!S[j].end || S[j].end <= now) ? 2 : 1; return f(x) - f(y) || (f(x) === 1 ? S[x].end - S[y].end : x - y); }); return [...idx, 6, 7].map(i => [S[i], i]); })().map(([b, i]) => { const busy = b.end && b.end > now, tot = b.dur ? b.dur * 60000 : 0; if (b.maxed) return `<button type="button" class="cb maxed${cocUi && cocUi.a === ac.id && cocUi.b === i ? " sel" : ""}" data-cocb="${ac.id}:${i}"><b>max</b><small>${COC_SLOTS[i]}</small></button>`;
      return `<button type="button" class="cb${busy ? "" : " free"}${cocUi && cocUi.a === ac.id && cocUi.b === i ? " sel" : ""}" data-cocb="${ac.id}:${i}" title="${esc(b.what || "")}">${busy ? `<b>${fmtLeft(b.end - now)}</b>${tot ? `<i style="width:${Math.min(100, 100 - (b.end - now) / tot * 100).toFixed(0)}%"></i>` : ""}` : "<b>frei</b>"}<small>${busy && b.what ? esc(b.what.slice(0, 14)) : COC_SLOTS[i]}</small></button>`; }).join("")}</div>` : "";
    let ed = cocUi && cocUi.exp === ac.id ? `<div class="cbed"><b>Datenexport einfügen</b><small class="pnote">Im Spiel: Einstellungen → Weitere Einstellungen → Datenexport → Kopieren. Dann hier einfügen.</small><textarea class="in" id="cocExpT" rows="3" placeholder='{"tag":"#…","timestamp":…'></textarea><div class="trb"><button class="btn sm main" data-cocexpok="${ac.id}">Timer übernehmen</button><button class="btn sm" data-cocx="1">Abbrechen</button></div></div>` : "";
    if (cocUi && cocUi.a === ac.id && cocUi.b !== undefined) {
      const b = ac.builders[cocUi.b], busy = b.end && b.end > now;
      ed = `<div class="cbed"><b>${slotName(cocUi.b)}</b>${busy ? ` · fertig ${new Date(b.end).toLocaleString("de-DE", {weekday: "short", day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit"})}` : ""}
        <div class="trb"><input class="in" id="cocDur" placeholder="Dauer, z. B. 3T 4h" style="max-width:140px"><input class="in" id="cocWhat" placeholder="Was? (optional)" value="${busy ? esc(b.what || "") : ""}" style="max-width:160px"></div>
        <div class="trb"><button class="btn sm main" data-cocstart="1">${busy ? "Neu setzen" : "Upgrade starten"}</button>${busy ? `<button class="btn sm" data-cocics="1">📅 Erinnern</button><button class="btn sm" data-cocfree="1">Jetzt frei</button>` : ""}<button class="btn sm" data-cocmax="1">${b.maxed ? "Nicht mehr maxed" : "✓ Maxed"}</button><button class="btn sm" data-cocx="1">Schließen</button></div></div>`;
    }
    if (cocUi && cocUi.tr === ac.id) ed = `<div class="cbed"><b>Tränke und Helfer</b><small class="pnote">Wirken 1 Stunde ab jetzt. Die Fertig-Zeiten werden sofort neu berechnet. Tippe erst, wenn du sie im Spiel einsetzt.</small><div class="trb">${Object.entries(TRANK).map(([ty, [f, l, ic]]) => `<button class="btn sm main" data-coctrok="${ac.id}:${ty}">${ic} ${l} (${f}x)</button>`).join("")}</div>${Object.entries(HELFER).map(([ty, [l, ic]]) => { const lv = (ac.helpLv || {})[ty] || "", rdy = helpReady(ac, ty), run = TRANK[ty][3].filter(i => ac.builders[i] && ac.builders[i].end > now); return `<div class="hlp"><b>${ic} ${l}</b><label>Level <input class="in" type="number" inputmode="numeric" min="1" max="20" value="${lv}" data-hlv="${ac.id}:${ty}"></label><small class="pnote">${lv ? `nimmt ${lv} Std. zusätzlich vom Timer · ${rdy > now ? "wieder bereit " + fmtAt(rdy) : "bereit"}` : "Level einmal eintragen"}</small><div class="trb">${run.map(i => `<button class="btn sm" data-cochelp="${ac.id}:${i}">${COC_SLOTS[i]}${ac.builders[i].what ? " " + esc(ac.builders[i].what.slice(0, 18)) : ""} · ${fmtLeft(ac.builders[i].end - now)}</button>`).join("") || `<small class="pnote">Gerade läuft hier nichts.</small>`}</div></div>`; }).join("")}<div class="trb"><button class="btn sm" data-cocx="1">Schließen</button></div></div>`;
    const bst = m.bau ? Object.entries(TRANK).filter(([ty]) => boostW(ac, ty, now)).map(([ty, [f, l]]) => `<span>⚗️ ${l} (${f}x) noch ${fmtLeft(boostW(ac, ty, now))}</span>`).join("") + Object.entries(HELFER).map(([ty, [l, ic]]) => { if (!(ac.helpLv || {})[ty]) return ""; const run = TRANK[ty][3].filter(i => ac.builders[i] && ac.builders[i].end > now), a = run.find(i => (ac.builders[i].help || {}).until > now); return a !== undefined ? `<span>${ic} ${l} an ${COC_SLOTS[a]} noch ${fmtLeft(ac.builders[a].help.until - now)}</span>` : run.length && helpReady(ac, ty) <= now ? `<span class="rdy">${ic} ${l} bereit</span>` : ""; }).join("") : "";
    const plan = (bst ? `<div class="bst">${bst}</div>` : "") + (m.bau ? planHtml(ac) : "");
    const lgAsk = m.rank && ac.league && ac.lgWk !== P.wk && ac.lgSince && ac.lgSince < P.wk ? `<div class="lgask"><span>Liga-Woche vorbei (${lgName(ac.league)}):</span><button class="btn sm" data-coclg="${ac.id}:1">▲ Aufgestiegen</button><button class="btn sm" data-coclg="${ac.id}:0">= Geblieben</button><button class="btn sm" data-coclg="${ac.id}:-1">▼ Abgestiegen</button></div>` : "";
    const chips = its.map(it => { if (it.pre) return `<span class="cc pre">🏰 ${esc(it.l)} <small>${esc(it.unit)}</small></span>`; const v = cocGet(ac.id, it.k), done = v >= it.n; return `<button type="button" class="cc${done ? " on" : ""}" data-cocc="${ac.id}|${it.k}|${it.n}|${it.pts ? 1 : 0}">${done ? "✓ " : ""}${esc(it.l)} <span>${it.pts ? `${v}/${it.n}` : it.n > 1 ? `${v}/${it.n}` : done ? "" : "offen"}</span><small>${esc(it.unit)}</small></button>`; }).join("");
    return `<div class="cac"><div class="cah"><b>${esc(ac.name)}</b>${m.bau ? `<button class="x" data-cocexp="${ac.id}" title="Datenexport aus dem Spiel einfügen">📋</button><button class="x" data-coctr="${ac.id}" title="Trank oder Helfer einsetzen">⚗️</button>` : ""}<span class="cat">${m.ck ? `<button class="x${ac.inCk === false ? " off" : ""}" data-coctog="${ac.id}:inCk" title="Ist der Account im aktuellen Clankrieg?">CK ${ac.inCk === false ? "–" : "✓"}</button>` : ""}${m.cwl ? `<button class="x${ac.inCwl === false ? " off" : ""}" data-coctog="${ac.id}:inCwl" title="Ist der Account in der CWL?">CWL ${ac.inCwl === false ? "–" : "✓"}</button>` : ""}</span>${m.rank ? `<button class="x" data-cocrank="${ac.id}" title="Liga und Angriffe einstellen">${ac.league ? lgName(ac.league) + " · " : "Liga: "}${ac.rankN || 8}/${ac.rankDay ? "Tag" : "Wo"} ✏️</button>` : ""}</div>${bau}${ed}${plan}${lgAsk}<div class="ccs">${chips || `<small class="pnote">Heute nichts offen.</small>`}</div></div>`;
  }).join("");
  const evs = (C.events || []).filter(e => e.end >= todayIso);
  $("#cocBody").innerHTML = P2 + body + `<div class="cocfoot"><div class="trb">${!P.cwl ? `<button class="btn sm" data-cocwar="ck">⚔️ ${P.ck.set ? "Kampftag ändern" : "Kampftag starten"}</button>` : ""}${P.cwl || P.cw.soon || +todayIso.slice(8) <= 12 || +todayIso.slice(8) >= 29 ? `<button class="btn sm" data-cocwar="cwl">🏆 ${P.cwl || P.cw.soon ? "CWL ändern" : "CWL starten"}</button>` : ""}<button class="btn sm" data-cocev="1">+ Event</button><button class="btn sm" data-cocset="1">Accounts</button></div>
    ${evs.length ? `<small class="pnote">Events: ${evs.map(e => `${esc(e.t)} bis ${deOf(e.end)} <span class="x" data-cocevdel="${e.id}">✕</span>`).join(" · ")}</small>` : ""}
    <small class="pnote">Tippen zählt hoch (voll → nochmal tippen setzt zurück). Liga pro Woche ab Montag oder pro Tag (✏️), Clanstadt Fr–So, Clanspiele ${C.gamesFrom}.–${C.gamesTo}. Keine XP. Ab Saison 2027 wächst die Kriegsfestung mit jedem Clash-Tag: eine Aufgabe abhaken, und bei den Accounts mit * darf nichts offen sein, das heute abläuft. 📋 beim Account liest den Datenexport aus dem Spiel und setzt alle Timer.</small></div>`;
}
// v142 (Wunsch Ramsis 01.01.2027): „Bases testen“ zählt höchstens einmal am Tag, es geht ums Üben und nicht um die Menge. Vermerk in D.coc.test = {"2027-01-05": 1}. Keine XP, kein Einfluss auf Clash-Tag und Kriegsfestung.
function cocTestHtml(){
  const T = D.coc.test || {}, an = !!T[todayIso], L = [6, 5, 4, 3, 2, 1, 0].map(n => addDays(todayIso, -n)), n = L.filter(d => T[d]).length;
  return `<div class="cueb"><button type="button" class="cc${an ? " on" : ""}" data-coctest="1" aria-pressed="${an}">${an ? "✓ " : "🧪 "}Bases testen<small>${an ? "heute geübt" : "heute noch offen"}</small></button><div><span aria-hidden="true">${L.map(d => `<i class="${T[d] ? "an" : ""}${d === todayIso ? " h" : ""}"></i>`).join("")}</span><small>${n} von 7 Tagen</small></div></div>`;
}
let fortSig = "";
setInterval(() => {
  if (D && D.ui && !D.ui.col["cocsec:0"] && !cocUi) renderCoc();
  const g = JSON.stringify(cocFortInfo()), ae = document.activeElement; // Kampftag beginnt/endet oder Timer läuft ab: Abzeichen im Dorf nachziehen
  if (g !== fortSig && !cocUi && !(ae && ae.matches("input,textarea,select"))) { if (fortSig) render(); fortSig = g; }
}, 60000);
function doImp(ac, R){
  const other = D.coc.accts.find(a => a.tag && a.tag === R.tag && a.id !== ac.id);
  if (other && !confirm(`Dieser Export gehört zu ${other.name}. Trotzdem bei ${ac.name} eintragen?`)) return;
  if (ac.tag && R.tag && ac.tag !== R.tag && !other && !confirm(`Der Export hat einen anderen Spieler-Tag (${R.tag}) als ${ac.name}. Trotzdem übernehmen?`)) return;
  const age = Math.round((cocNow() - R.at) / 60000), snap = JSON.stringify(D);
  cocApplyExport(ac, R); cocUi = null; save(null);
  offerUndo(`${ac.name}: ${R.bau.length} Bauarbeiter${R.lab ? ", Labor" : ""}${R.pet ? ", Tierhaus" : ""} übernommen${age > 30 ? ` (Export ${fmtLeft(age * 60000)} alt)` : ""}`, snap);
}
const openKino = () => { layOpen("lib:0", true); save(null); libCat = "film"; libOpen = null; renderLib(); $("#libKino").scrollIntoView({behavior: "smooth", block: "start"}); };
for (const el of [$("#base"), $("#bcards")]) el.addEventListener("click", e => { if ((el.id === "bcards") !== !!e.target.closest("#base") && e.target.closest(".kinob")) openKino(); });
$("#village").addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.closest(".kinob")) { e.preventDefault(); openKino(); } });
for (const el of [$("#base"), $("#bcards")]) el.addEventListener("click", e => { if ((el.id === "bcards") !== !!e.target.closest("#base") && e.target.closest(".cocb")) { layOpen("cocsec:0", true); save(null); renderCoc(); $("#cocsec").scrollIntoView({behavior: "smooth", block: "start"}); } });
$("#village").addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.closest(".cocb")) { e.preventDefault(); layOpen("cocsec:0", true); save(null); renderCoc(); $("#cocsec").scrollIntoView({behavior: "smooth", block: "start"}); } });
$("#cocBody").addEventListener("change", e => { const k = e.target.dataset.hlv; if (!k) return; const [id, ty] = k.split(":"), ac = D.coc.accts.find(a => a.id === id), v = Math.max(0, Math.min(20, parseInt(e.target.value) || 0)); (ac.helpLv = ac.helpLv || {})[ty] = v; save(`${HELFER[ty][0]}: Level ${v || "gelöscht"}`); });
["input", "change"].forEach(ev => $("#cocBody").addEventListener(ev, e => { if (e.target.id === "cocWarIn" || e.target.id === "cocWarM") warRel(); else if (e.target.id === "cocWarT") $("#cocWarIn").value = ""; }));
$("#cocBody").addEventListener("click", e => {
  const b = e.target.closest("button, [data-cocevdel]"); if (!b) return;
  const C = D.coc, ds = b.dataset, find = id => C.accts.find(a => a.id === id);
  if (ds.cocset) { cocUi = {set: true}; renderCoc(); return; }
  if (ds.cocsetx) { cocUi = null; renderCoc(); return; }
  if (ds.cocsetok) {
    const lines = $("#cocSetT").value.split("\n").map(l => l.trim()).filter(Boolean); if (!lines.length) { toast("Mindestens ein Account."); return; }
    const snap = JSON.stringify(D), old = C.accts, nm = l => l.replace(/^\*\s*/, "").slice(0, 40), names = lines.map(nm), frei = lines.length === old.length ? old.filter(a => !names.includes(a.name)) : [];
    // Umbenannt (gleiche Anzahl Zeilen): Der neue Name übernimmt Timer, Liga und Plan des alten Accounts
    C.accts = lines.map(l => { const main = l.startsWith("*"), name = nm(l), o = old.find(a => a.name === name) || frei.shift() || {};
      return {...o, id: o.id || uid(), name, main, rankN: o.rankN || 8, gamesGoal: main ? (o.gamesGoal || 4000) : 0,
        mods: main ? {bau: 1, rank: 1, ck: 1, cwl: 1, raid: 1, games: 1, gold: 1, events: 1} : {rank: 1, ck: 1, cwl: 1, raid: 1, games: 1},
        builders: o.builders || Array.from({length: COC_SLOTS.length}, () => ({end: 0, what: ""}))}; });
    cocUi = null; save(null); offerUndo(`${C.accts.length} Accounts gespeichert`, snap); return;
  }
  if (ds.cocb) { const [a, i] = ds.cocb.split(":"); cocUi = cocUi && cocUi.a === a && cocUi.b === +i ? null : {a, b: +i}; renderCoc(); if (cocUi) $("#cocDur").focus(); return; }
  if (ds.cocx) { cocUi = null; renderCoc(); return; }
  if (ds.cocstart || ds.cocfree || ds.cocics) {
    const ac = find(cocUi.a), bl = ac.builders[cocUi.b];
    if (ds.cocics) { cocIcs(ac, cocUi.b); return; }
    const snap = JSON.stringify(D);
    if (ds.cocfree) { const sn = slotName(cocUi.b); bl.end = 0; bl.what = ""; bl.dur = 0; cocUi = null; save(null); offerUndo(sn + " frei", snap); return; }
    const min = parseDur($("#cocDur").value); if (!min) { toast("Dauer z. B. als 3T 4h, 5h 30m oder 1:30"); return; }
    delete bl.help; bl.end = endAt(ac, cocUi.b, cocNow(), min * 60000); bl.dur = min; bl.what = $("#cocWhat").value.trim().slice(0, 40);
    if (cocUi.plan !== undefined && ac.plan && ac.plan[cocUi.plan]) { ac.plan.splice(cocUi.plan, 1); cocUi.plan = undefined; }
    save(null); offerUndo(`${ac.name}: fertig in ${fmtLeft(bl.end - cocNow())}`, snap); renderCoc(); return;
  }
  if (ds.cocc) {
    const [a, k, n, pts] = ds.cocc.split("|"), N = +n, v = cocGet(a, k), snap = JSON.stringify(D);
    if (+pts) { const r = prompt(`Clanspiele-Punkte (Ziel ${N}):`, v || ""); if (r === null) return; cocSet(a, k, Math.max(0, parseInt(r) || 0)); }
    else cocSet(a, k, v >= N ? 0 : v + 1);
    cocTag(cocGet(a, k) > v);
    save(null); offerUndo(`${find(a).name}: ${k.split(":")[0] === "cg" && +pts ? cocGet(a, k) + " Punkte" : cocGet(a, k) >= N ? "erledigt" : cocGet(a, k) + "/" + N}`, snap); return;
  }
  if (ds.coctest) {
    const T = D.coc.test = D.coc.test || {}, snap = JSON.stringify(D), alt = addDays(todayIso, -400);
    if (T[todayIso]) delete T[todayIso]; else T[todayIso] = 1;
    Object.keys(T).forEach(d => { if (d < alt) delete T[d]; });
    save(null); offerUndo(T[todayIso] ? "Bases testen: heute geübt" : "Bases testen: für heute zurückgenommen", snap); return;
  }
  if (ds.coctr) { cocUi = cocUi && cocUi.tr === ds.coctr ? null : {tr: ds.coctr}; renderCoc(); return; }
  if (ds.coctrok) {
    const [id, ty] = ds.coctrok.split(":"), ac = find(id), snap = JSON.stringify(D), r = useTrank(ac, ty);
    if (!r.n) { Object.assign(D, JSON.parse(snap)); toast(ty === "bau" ? "Gerade baut kein Bauarbeiter." : ty === "lab" ? "Im Labor läuft gerade nichts." : "Im Tierhaus läuft gerade nichts."); return; }
    cocUi = null; save(null); offerUndo(`${ac.name}: ${TRANK[ty][1]} wirkt, bis zu ${fmtLeft(r.best)} gespart`, snap); return;
  }
  if (ds.cochelp) {
    const [id, i] = ds.cochelp.split(":"), ac = find(id), ty = slotTy(+i), rdy = helpReady(ac, ty);
    if (!(ac.helpLv || {})[ty]) { toast("Trag zuerst das Level des Helfers ein."); return; }
    if (rdy > cocNow() && !confirm(`${HELFER[ty][0]} ist laut App erst ab ${fmtAt(rdy)} wieder bereit. Trotzdem eintragen?`)) return;
    const snap = JSON.stringify(D), g = useHelp(ac, +i); cocUi = null; save(null); offerUndo(`${ac.name}: ${HELFER[ty][0]} hilft, ${fmtLeft(g)} gespart`, snap); return;
  }
  if (ds.cocexp) {
    const ac = find(ds.cocexp);
    const go = txt => { const R = cocParseExport(txt); if (!R) { cocUi = {exp: ac.id}; renderCoc(); return; } doImp(ac, R); };
    if (navigator.clipboard && navigator.clipboard.readText) navigator.clipboard.readText().then(go, () => { cocUi = {exp: ac.id}; renderCoc(); }); else { cocUi = {exp: ac.id}; renderCoc(); }
    return;
  }
  if (ds.cocexpok) { const R = cocParseExport($("#cocExpT").value); if (!R) { toast("Das ist kein Datenexport. Im Spiel nochmal auf Kopieren tippen."); return; } doImp(find(ds.cocexpok), R); return; }
  if (ds.pltab) { const [id, k] = ds.pltab.split(":"); cocPlanTab[id] = k; renderCoc(); return; }
  if (ds.cocplan) { cocPlanOpen[ds.cocplan] = !cocPlanOpen[ds.cocplan]; renderCoc(); return; }
  if (ds.pladd) { const id = ds.pladd, ac = find(id), t = $("#plT_" + id).value.trim(); if (!t) { toast("Was willst du upgraden?"); return; }
    const it = {t: t.slice(0, 50), ty: cocPlanTab[id] || "bau"}; RES.forEach(([k]) => { const v = resParse($("#pl" + k + "_" + id).value); if (v) it[k] = v; });
    const snap = JSON.stringify(D); (ac.plan = ac.plan || []).push(it); save(null); offerUndo(`Geplant: ${it.t}`, snap); return; }
  if (ds.plup || ds.pldel || ds.plgo) { const [id, j, k] = (ds.plup || ds.pldel || ds.plgo).split(":"), ac = find(id), J = +j;
    if (ds.plgo) { const S = cocSlots(ac), ty = ac.plan[J].ty || "bau", free = i => !S[i].maxed && (!S[i].end || S[i].end <= cocNow());
      const fi = ty === "lab" ? (free(6) ? 6 : undefined) : ty === "pet" ? (free(7) ? 7 : undefined) : [0, 1, 2, 3, 4, 5].find(free);
      if (fi === undefined) { toast(ty === "lab" ? "Das Labor forscht gerade." : ty === "pet" ? "Das Tierhaus ist gerade belegt." : "Gerade ist kein Bauarbeiter frei."); return; }
      cocUi = {a: id, b: fi, plan: J}; renderCoc(); $("#cocWhat").value = ac.plan[J].t; $("#cocDur").focus(); return; }
    const snap = JSON.stringify(D); if (ds.plup) { const K = +k; [ac.plan[K], ac.plan[J]] = [ac.plan[J], ac.plan[K]]; } else ac.plan.splice(J, 1);
    save(null); offerUndo(ds.plup ? "Reihenfolge geändert" : "Aus dem Plan genommen", snap); return; }
  if (ds.cocmax) { const ac = find(cocUi.a), bl = ac.builders[cocUi.b], snap = JSON.stringify(D), sn = slotName(cocUi.b); bl.maxed = !bl.maxed; if (bl.maxed) { bl.end = 0; bl.what = ""; } cocUi = null; save(null); offerUndo(`${ac.name}: ${sn} ${bl.maxed ? "maxed" : "wieder aktiv"}`, snap); return; }
  if (ds.coctog) { const [id, f] = ds.coctog.split(":"), ac = find(id), snap = JSON.stringify(D); ac[f] = ac[f] === false ? true : false; save(null); offerUndo(`${ac.name}: ${f === "inCk" ? "Clankrieg" : "CWL"} ${ac[f] ? "dabei" : "nicht dabei"}`, snap); return; }
  if (ds.cocrank) {
    const ac0 = find(ds.cocrank), lr = prompt(`Liga von ${ac0.name}: Zahl 1–33 oder L3, L2, L1 für Legende (leer lassen = unverändert):`, ac0.league ? (ac0.league <= 33 ? ac0.league : "L" + (37 - ac0.league)) : "");
    if (lr === null) return; const lg = lgParse(lr);
    if (lg && lg !== ac0.league) { ac0.league = lg; ac0.lgSince = P_wk(); ac0.lgWk = P_wk(); const mem = (D.coc.lgN || {})[lg]; if (mem) { ac0.rankN = mem.n; ac0.rankDay = mem.day; } }
    const ac = ac0, r = prompt(`Liga-Angriffe für ${ac.name}: Zahl = pro Woche (z. B. 24), mit „/Tag“ = pro Tag (z. B. 8/Tag für Legende 1):`, (ac.rankN || 8) + (ac.rankDay ? "/Tag" : "")); if (r === null) return;
    const snap = JSON.stringify(D); ac.rankN = Math.max(1, Math.min(40, parseInt(r) || 8)); ac.rankDay = /tag|t\b|\/t|d/i.test(r.replace(/^\s*\d+\s*/, ""));
    if (ac.league) { D.coc.lgN = D.coc.lgN || {}; D.coc.lgN[ac.league] = {n: ac.rankN, day: ac.rankDay}; }
    save(null); offerUndo(`${ac.name}: ${ac.league ? lgName(ac.league) + ", " : ""}${ac.rankN} Angriffe pro ${ac.rankDay ? "Tag" : "Woche"}`, snap); return;
  }
  if (ds.coclg) {
    const [id, d] = ds.coclg.split(":"), ac = find(id), snap = JSON.stringify(D), from = ac.league, to = Math.max(1, Math.min(LG_MAX, from + +d));
    ac.league = to; ac.lgWk = P_wk(); (ac.lgHist = ac.lgHist || []).push({wk: P_wk(), from, to}); ac.lgHist = ac.lgHist.slice(-30);
    const mem = (D.coc.lgN || {})[to]; if (mem) { ac.rankN = mem.n; ac.rankDay = mem.day; }
    save(null); offerUndo(`${ac.name}: ${+d > 0 ? "Aufgestiegen in " : +d < 0 ? "Abgestiegen in " : "Bleibt in "}${lgName(to)}${mem ? ` (${mem.n}/${mem.day ? "Tag" : "Woche"})` : to !== from ? ". Angriffe pro Woche ggf. mit ✏️ anpassen" : ""}`, snap); return;
  }
  if (ds.cocwar) { cocUi = {war: ds.cocwar}; renderCoc(); $("#cocWarIn").focus(); $("#cocWarT").scrollIntoView({block: "center"}); return; }
  if (ds.cocwarnow) { $("#cocWarIn").value = ""; $("#cocWarT").value = locVal(cocNow()); return; }
  if (ds.cocwarend) { const snap = JSON.stringify(D), cwl = cocUi.war === "cwl"; if (cwl) C.cwlAt = 0; else { C.warAt = 0; C.warAnchor = ""; } cocUi = null; save(null); offerUndo(cwl ? "CWL beendet" : "Clankrieg beendet", snap); return; }
  if (ds.cocwarok) {
    const rel = $("#cocWarIn").value.trim(); if (rel && !warRel()) { toast("Zeit z. B. als 8h 52m oder 1T 3h"); return; }
    const t = new Date($("#cocWarT").value).getTime(); if (!t) { toast("Bitte Datum und Uhrzeit wählen."); return; }
    const snap = JSON.stringify(D), old = cocWar(cocNow()).ck, cwl = cocUi.war === "cwl";
    if (cwl) C.cwlAt = t;
    else {
      // Nur die Uhrzeit des laufenden Kriegs korrigiert: schon gezählte Angriffe mitnehmen
      const a = old.on ? warKey(old.start) : "", b = warKey(t);
      if (a && a !== b && Math.abs(t - old.start) < DAY) C.accts.forEach(x => { const v = cocGet(x.id, a); if (v) { cocSet(x.id, b, v); cocSet(x.id, a, 0); } });
      C.warAt = t; C.warAnchor = "";
    }
    cocUi = null; save(null); offerUndo(`${cwl ? "CWL" : "Kampftag"} ab ${fmtAt(t)}`, snap); return;
  }
  if (ds.cocev) { const t = prompt("Name des Events:"); if (!t) return; const d = prompt("Bis wann? (TT.MM.)"); const m = String(d || "").match(/(\d{1,2})\.(\d{1,2})/); if (!m) { toast("Datum als TT.MM."); return; }
    let y = +todayIso.slice(0, 4); const iso = `${y}-${m[2].padStart(2, "0")}-${m[1].padStart(2, "0")}`; const snap = JSON.stringify(D); C.events.push({id: uid(), t: t.slice(0, 40), end: iso < todayIso ? `${y + 1}${iso.slice(4)}` : iso}); save(null); offerUndo("Event angelegt", snap); return; }
  if (ds.cocevdel) { const snap = JSON.stringify(D); C.events = C.events.filter(x => x.id !== ds.cocevdel); save(null); offerUndo("Event entfernt", snap); }
});
// ---------- Layout: Bereiche einklappen (Titel antippen) und Reihenfolge ändern (↕ Anordnen) ----------
const LAY_FIXED = new Set(["top", "hero", "stats"]);
let layDefault = null, layReady = false;
function layUnits(){
  const out = [];
  document.querySelectorAll("section.band").forEach(sec => {
    if (LAY_FIXED.has(sec.id)) return;
    sec.querySelectorAll("h2").forEach(h => {
      if (h.closest("#awake, #layOv")) return;
      const unit = h.closest(".panel") || sec; if (out.some(u => u.unit === unit)) return;
      let head = h; while (head.parentElement && head.parentElement !== unit) head = head.parentElement;
      const idx = [...sec.querySelectorAll("h2")].indexOf(h);
      out.push({unit, head, h, key: unit.id || sec.id + ":" + idx, sec});
    });
  });
  return out;
}
function laySections(){ return [...document.querySelectorAll("section.band")].filter(s => s.id && !LAY_FIXED.has(s.id)); }
const layLabel = sec => { const h = sec.querySelector("h2"); return h ? h.cloneNode(true) : null; };
function layName(sec){ const h = layLabel(sec); if (!h) return sec.id; h.querySelectorAll("small, button").forEach(x => x.remove()); return h.textContent.trim().replace(/\s+/g, " ") || sec.id; }
function applyLayout(){
  if (!D || !D.ui) return;
  const secs = laySections(), parent = secs[0] && secs[0].parentElement;
  if (!layDefault) layDefault = secs.map(s => s.id);
  if (parent && D.ui.order && D.ui.order.length) {
    const anchor = document.getElementById("stats") || null, ord = D.ui.order.filter(id => layDefault.includes(id));
    layDefault.forEach((id, i) => { if (ord.includes(id)) return; const vor = layDefault.slice(0, i).reverse().find(x => ord.includes(x)); ord.splice(vor ? ord.indexOf(vor) + 1 : 0, 0, id); }); // neue Bereiche (v108: Brunnen, Bank) landen hinter ihrem üblichen Nachbarn statt ganz unten
    const first = secs[0], before = first.previousElementSibling; let ref = before;
    ord.forEach(id => { const el = document.getElementById(id); if (!el) return; if (ref) ref.after(el); else parent.prepend(el); ref = el; });
  }
  layUnits().forEach(u => {
    u.unit.classList.add("cxu"); u.head.classList.add("cxh"); u.h.classList.add("cxt");
    u.unit.classList.toggle("cx", !!D.ui.col[u.key] && !raum.an()); u.h.dataset.lay = u.key; // v132: Im neuen Layout ist jeder Bereich offen, dort gibt es Räume statt Einklappen
  });
  laySections().forEach(sec => { const h = sec.querySelector("h2.cxt"); if (h && !h.querySelector(".drg")) h.insertAdjacentHTML("beforeend", `<span class="drg" data-drg="${sec.id}" role="button" aria-label="Bereich verschieben" title="Gedrückt halten und ziehen">☰</span>`); });
  layReady = true;
}
function layOpen(key, open){ D.ui.col[key] = !open; if (open) delete D.ui.col[key]; applyLayout(); }
document.addEventListener("click", e => {
  const h = e.target.closest("h2.cxt"); if (!h || e.target.closest("button, a, input, select, .x, .drg, [data-yg], #srbaiDue")) return;
  const k = h.dataset.lay; if (!k || raum.an()) return;
  layOpen(k, !!D.ui.col[k]); save(null);
  if (!D.ui.col[k] && k === "cocsec:0") renderCoc();
});
// Ziehen am ☰: Bereich gedrückt halten und an eine neue Stelle schieben
let drg = null;
document.addEventListener("pointerdown", e => {
  const hd = e.target.closest(".drg"); if (!hd) return;
  e.preventDefault(); const sec = document.getElementById(hd.dataset.drg); if (!sec) return;
  drg = {sec, y: e.clientY, id: e.pointerId, moved: false, raf: 0};
  try { hd.setPointerCapture(e.pointerId); } catch(err) {}
  sec.classList.add("dragging"); document.body.classList.add("dragmode");
  const loop = () => { if (!drg) return; const m = 70, y = drg.y; if (y < m) scrollBy(0, -Math.ceil((m - y) / 4)); else if (y > innerHeight - m) scrollBy(0, Math.ceil((y - innerHeight + m) / 4)); drgMove(); drg.raf = requestAnimationFrame(loop); };
  drg.raf = requestAnimationFrame(loop);
});
function drgMove(){
  if (!drg) return;
  const others = laySections().filter(s => s !== drg.sec);
  for (const o of others) { const r = o.getBoundingClientRect(); if (drg.y >= r.top && drg.y <= r.bottom) { const before = drg.y < r.top + r.height / 2; if (before && o.previousElementSibling !== drg.sec) { o.before(drg.sec); drg.moved = true; } else if (!before && o.nextElementSibling !== drg.sec) { o.after(drg.sec); drg.moved = true; } break; } }
}
document.addEventListener("pointermove", e => { if (drg && e.pointerId === drg.id) { drg.y = e.clientY; e.preventDefault(); } }, {passive: false});
const drgEnd = e => {
  if (!drg || (e && e.pointerId !== drg.id)) return;
  cancelAnimationFrame(drg.raf); drg.sec.classList.remove("dragging"); document.body.classList.remove("dragmode");
  const moved = drg.moved; drg = null;
  if (moved) { D.ui.order = laySections().map(s => s.id); save(null); toast("Reihenfolge gespeichert"); }
};
document.addEventListener("pointerup", drgEnd); document.addEventListener("pointercancel", drgEnd);
function renderLay(){
  const secs = laySections(), ord = secs.map(s => s.id);
  $("#layList").innerHTML = ord.map((id, i) => { const sec = document.getElementById(id), keys = layUnits().filter(u => u.sec === sec).map(u => u.key), col = keys.length && keys.every(k => D.ui.col[k]);
    return `<div class="layr"><span>${esc(layName(sec))}</span><span><button type="button" class="x" data-lc="${id}" title="Ein-/Ausklappen">${col ? "▸" : "▾"}</button><button type="button" class="x" data-lu="${i}"${i ? "" : " disabled"}>▲</button><button type="button" class="x" data-ld="${i}"${i < ord.length - 1 ? "" : " disabled"}>▼</button></span></div>`; }).join("");
}
$("#layBtn").onclick = () => { $("#layOv").hidden = false; renderLay(); };
// v117: Ton-Schalter im Kopf. Gilt für dieses Gerät, Vorgabe aus
{ const b = $("#tonBtn"), zeig = v => { b.textContent = v ? "🔔 Ton an" : "🔕 Ton aus"; b.setAttribute("aria-pressed", v); }; zeig(tonAn()); tonHoert(zeig); b.onclick = () => tonSchalte(!tonAn()); }
$("#layX").onclick = () => { $("#layOv").hidden = true; };
$("#layOv").addEventListener("click", e => {
  if (e.target.id === "layOv") { $("#layOv").hidden = true; return; }
  const b = e.target.closest("button"); if (!b) return;
  const ord = laySections().map(s => s.id), ds = b.dataset;
  if (ds.lu || ds.ld) { const i = +(ds.lu || ds.ld), j = ds.lu ? i - 1 : i + 1; [ord[i], ord[j]] = [ord[j], ord[i]]; D.ui.order = ord; }
  else if (ds.lc) { const sec = document.getElementById(ds.lc), keys = layUnits().filter(u => u.sec === sec).map(u => u.key), col = keys.every(k => D.ui.col[k]); keys.forEach(k => { if (col) delete D.ui.col[k]; else D.ui.col[k] = true; }); }
  else if (b.id === "layAllC") layUnits().forEach(u => D.ui.col[u.key] = true);
  else if (b.id === "layAllO") D.ui.col = {};
  else if (b.id === "layReset") D.ui.order = layDefault ? layDefault.slice() : [];
  else return;
  applyLayout(); renderLay(); save(null);
});
// ---------- Ausgabenliste (bearbeiten, löschen) ----------
let spEdit = null, spAll = false;
function renderSpend(){
  const ym = todayIso.slice(0, 7), cats = Object.keys(D.spendFactors);
  const rows = D.spend.slice().sort((a, b) => (b.d || "").localeCompare(a.d || ""));
  const list = spAll ? rows : rows.filter(x => (x.d || "").slice(0, 7) === ym);
  const allt = rows.filter(x => (x.d || "").slice(0, 7) === ym && ALLTAG.includes(x.cat)).reduce((a, x) => a + (Number(x.amt) || 0), 0), sum = rows.filter(x => (x.d || "").slice(0, 7) === ym && !x.konto && !ALLTAG.includes(x.cat)).reduce((a, x) => a + (Number(x.amt) || 0), 0), bet = x => x.chf != null ? `${Number(x.chf).toLocaleString("de-DE", {minimumFractionDigits: 2, maximumFractionDigits: 2})} CHF` : eur2(Number(x.amt) || 0);
  const byCat = {}; rows.filter(x => (x.d || "").slice(0, 7) === ym && !x.konto).forEach(x => byCat[x.cat || "Sonstiges"] = (byCat[x.cat || "Sonstiges"] || 0) + (Number(x.amt) || 0));
  $("#spSum").textContent = `${eur2(sum)} Konsum${allt ? `, ${eur2(allt)} Alltag` : ""}`;
  $("#spCats").innerHTML = Object.entries(byCat).sort((a, b) => b[1] - a[1]).map(([c, v]) => `<span class="chip">${esc(c)} <b>${eur2(v)}</b></span>`).join("");
  $("#spList").innerHTML = list.map(x => x.id === spEdit
    ? `<li class="ed"><input class="in" type="date" data-sd value="${esc(x.d)}" aria-label="Datum"><input class="in" data-sw value="${esc(x.what || "")}" aria-label="Was"><select class="in" data-sc aria-label="Kategorie">${[...new Set([...cats, x.cat || "Sonstiges"])].map(c => `<option${c === x.cat ? " selected" : ""}>${esc(c)}</option>`).join("")}</select><input class="in" type="number" step="0.01" min="0" data-sa value="${x.chf != null ? x.chf : x.amt}" aria-label="Betrag in ${x.chf != null ? "CHF" : "Euro"}"><button class="btn sm" data-ssave="${esc(x.id)}">Speichern</button><button class="x" data-scancel="1" aria-label="Abbrechen">✕</button></li>`
    : `<li><span>${esc(x.what || "–")} <small>· ${deOf(x.d)} · ${esc(x.cat || "")}${x.konto ? " · vom Gold-Konto" : ""}</small></span><b>${bet(x)}</b><span class="lacts">${x.wid ? "" : `<button class="x" data-sedit="${esc(x.id)}" aria-label="Bearbeiten" title="Bearbeiten">✏️</button>`}<button class="x" data-sdel="${esc(x.id)}" aria-label="Löschen" title="Löschen">✕</button></span></li>`).join("")
    || `<li><span><small>${spAll ? "Noch keine Ausgaben." : "Diesen Monat noch keine Ausgaben."}</small></span></li>`;
  $("#spNix").hidden = alltag.geldHeute();
  $("#spMore").hidden = rows.length === list.length && !spAll;
  $("#spMore").textContent = spAll ? "Nur diesen Monat" : `Ältere anzeigen (${rows.length - list.length})`;
}
$("#spNix").onclick = () => alltag.nichts();
$("#spMore").onclick = () => { spAll = !spAll; renderSpend(); };
$("#spList").addEventListener("click", e => {
  const t = e.target;
  if (t.dataset.sedit) { spEdit = t.dataset.sedit; renderSpend(); return; }
  if (t.dataset.scancel) { spEdit = null; renderSpend(); return; }
  if (t.dataset.ssave) {
    const x = D.spend.find(y => y.id === t.dataset.ssave), li = t.closest("li"); if (!x) return;
    const amt = parseFloat(li.querySelector("[data-sa]").value), d = li.querySelector("[data-sd]").value;
    if (!(amt >= 0) || !d) { toast("Bitte Datum und Betrag angeben."); return; }
    const snap = JSON.stringify(D);
    x.d = d; x.what = li.querySelector("[data-sw]").value.trim(); x.cat = li.querySelector("[data-sc]").value; if (x.chf != null) { x.amt = x.chf ? x.amt * amt / x.chf : D.bank.kurs ? Math.round(amt / D.bank.kurs * 100) / 100 : amt; x.chf = amt; } else x.amt = amt; spEdit = null;
    save(null); offerUndo("Ausgabe geändert", snap); return;
  }
  if (t.dataset.sdel) {
    const x = D.spend.find(y => y.id === t.dataset.sdel); if (!x) return;
    if (!confirm(`Ausgabe „${x.what || "–"}“ (${eur2(Number(x.amt) || 0)}) löschen?${x.wid ? "\nDer Wunsch gilt dann wieder als nicht gekauft." : ""}`)) return;
    const snap = JSON.stringify(D);
    D.spend = D.spend.filter(y => y.id !== x.id); if (x.wid) delete D.wish.bought[x.wid];
    save(null); offerUndo("Ausgabe gelöscht", snap);
  }
});
// ---------- Wunschliste mit Gold-Konto ----------
// Kategorien: Parfums (kaufen), Proben (Merkliste: erst testen), Brettspiele (kaufen), Testen (erst anspielen), Erlebnisse und Eigenes.
const WCAT = {star: ["Sparziele", "⭐"], parfum: ["Parfums", "🌸"], proben: ["Proben", "🧪"], brett: ["Brettspiele", "🎲"], testen: ["Testen", "🧩"], manga: ["Mangas", "📚"], kleidung: ["Kleidung", "🧥"], mehr: ["Erlebnisse & Eigenes", "🎿"]};
const WBASE = {parfum: PARFUM, proben: PROBEN, brett: BRETT, testen: TESTEN, mehr: ERLEBNIS};
let wishCat = "star", wishN = 60, wishSort = "";
const WSORT = {"": "Standard", name: "Name A–Z", brand: "Marke/Firma A–Z", pa: "Preis ↑", pd: "Preis ↓"};
const wItems = c => [...(WBASE[c] || []), ...D.wish.custom.filter(x => x.cat === c)].filter(x => !(D.wish.hidden || []).includes(x.id));
const wHidden = c => (WBASE[c] || []).filter(x => (D.wish.hidden || []).includes(x.id));
const wAll = () => Object.fromEntries(["parfum", "proben", "brett", "testen", "manga", "kleidung", "mehr"].flatMap(c => wItems(c).map(x => [x.id, {...x, cat: c}])));
const wPrice = it => it.id in D.wish.price ? D.wish.price[it.id] : it.eur != null ? it.eur : it.chf != null ? Math.round(it.chf * EUR_PER_CHF * 100) / 100 : null;
const wTier = p => p == null ? "" : p < 20 ? "klein" : p <= 60 ? "mittel" : "groß";
const eur2 = v => (Math.round(v * 100) / 100).toLocaleString("de-DE", {minimumFractionDigits: 2, maximumFractionDigits: 2}) + " €";
const W48 = 48 * 3600e3;
function wRow(it, extra){
  const p = wPrice(it), t = wTier(p), w = D.wish, bought = w.bought[it.id], star = w.star.includes(it.id), id = esc(it.id);
  const sub = it.cat === "brett" || it.cat === "testen"
    ? [it.of ? "Erweiterung zu " + it.of : it.typ, it.chf != null ? "CHF " + it.chf.toFixed(2) : "", it.fit ? "Passung " + it.fit + "/5" : "", it.blind ? "blind kaufen" : ""]
    : [it.b, it.y, it.sz, it.src && it.eur != null ? "Preis: " + it.src : it.src];
  let acts = "";
  if (bought) acts = `<small>✓ gekauft ${deOf(bought)}</small><button class="btn sm" data-w="unbuy" data-id="${id}" title="Kauf zurücknehmen">↺</button>`;
  else if (it.cat === "proben" || it.cat === "testen") {
    const st = w.st[it.id] || "", lbl = it.cat === "proben" ? {"": "Probe?", order: "📦 bestellt", up: "👍 getestet", down: "👎 getestet"} : {"": "Gespielt?", up: "👍 gespielt", down: "👎 gespielt"};
    acts = `<button class="btn sm" data-w="st" data-id="${id}">${lbl[st]}</button>` + (st === "up" ? `<button class="btn sm" data-w="promote" data-id="${id}">→ ${it.cat === "proben" ? "Wunschliste" : "Kaufen"}</button>` : "");
  } else {
    acts = `<button class="btn sm" data-w="star" data-id="${id}" title="${star ? "Kein Sparziel mehr" : "Als Sparziel"}">${star ? "⭐" : "☆"}</button>`;
    const want = w.want[it.id];
    if (t === "groß" && !want) acts += `<button class="btn sm" data-w="want" data-id="${id}" title="48-Stunden-Regel starten">🛒 Kaufwunsch</button>`;
    else if (t === "groß" && Date.now() - want < W48) acts += `<button class="btn sm" disabled>⏳ noch ${Math.ceil((W48 - (Date.now() - want)) / 3600e3)} h</button><button class="x" data-w="unwant" data-id="${id}" title="Kaufwunsch zurückziehen" aria-label="Kaufwunsch zurückziehen">✕</button>`;
    else acts += `<button class="btn sm" data-w="buy" data-id="${id}">✓ Gekauft</button>`;
  }
  if (it.custom) acts += `<button class="x" data-w="ren" data-id="${id}" aria-label="Umbenennen" title="Umbenennen">✏️</button>`;
  acts += `<button class="x" data-w="del" data-id="${id}" aria-label="Löschen" title="Von der Liste löschen">✕</button>`;
  return `<li class="wi${star && !bought ? " st" : ""}${bought ? " bt" : ""}"><div class="wm${it.of ? " ex" : ""}"><b>${it.of ? "↳ " : ""}${esc(it.n)}</b><small>${esc(sub.filter(Boolean).join(" · "))}</small></div>
    <div class="wa"><span><button type="button" class="pr${p == null ? " none" : ""}" data-w="price" data-id="${id}">${p == null ? "Preis?" : eur2(p)}</button><span class="tier">${t}</span></span>${acts}</div>${extra || ""}</li>`;
}
// Aus dem Regal der Wunderkammer zum Eintrag in der Wunschliste
function zumWunsch(id){
  const it = wAll()[id], el = $("#wishsec"); if (!it) return;
  const u = layUnits().find(x => x.sec === el); if (u && D.ui.col[u.key]) { layOpen(u.key, true); save(null); }
  wishCat = it.cat; wishN = 60; $("#wishQ").value = it.n; renderWish(); el.scrollIntoView({behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start"});
}
function renderWish(){
  if (!state.extra) return;
  const w = D.wish, all = wAll(), konto = state.extra.konto || 0;
  const rest = find(state.ch, "Restgold")[1] || "–";
  $("#wishKonto").innerHTML = `<span>🪙 Gold-Konto</span><span class="big2">${eur2(konto)}</span><span>Restgold diesen Monat: ${esc(rest)}</span><small>Übriges Gold sammelt sich ab Dezember 2026 hier an. Zusatz-Sparregel fürs Vermögen (je mehr ausgegeben, desto mehr sparen): noch offen, wird im Finanz-Chat festgelegt.</small>`;
  const cnt = c => c === "star" ? w.star.filter(id => all[id] && !w.bought[id]).length : wItems(c).length;
  $("#wishTabs").innerHTML = Object.entries(WCAT).map(([k, [n, ic]]) => `<button type="button" class="lt${k === wishCat ? " on" : ""}" data-wc="${k}">${ic} ${n} <small>${cnt(k)}</small></button>`).join("");
  $("#wishSort").hidden = wishCat === "star";
  if (!$("#wishSort").options.length) $("#wishSort").innerHTML = Object.entries(WSORT).map(([k, l]) => `<option value="${k}">${l}</option>`).join("");
  const q = $("#wishQ").value.trim().toLowerCase();
  const match = it => !q || [it.n, it.b, it.of].filter(Boolean).join(" ").toLowerCase().includes(q);
  let html = "";
  if (wishCat === "star") {
    let left = konto;
    const goals = w.star.map(id => all[id]).filter(it => it && !w.bought[it.id] && match(it));
    html = goals.map((it, i) => {
      const p = wPrice(it), have = p ? Math.max(0, Math.min(p, left)) : 0; left -= have;
      const bar = p ? `<div class="bar"><i style="width:${have / p * 100}%"></i></div><small>${have >= p ? "✓ Gold-Konto reicht" : `${eur2(have)} von ${eur2(p)} · fehlen ${eur2(p - have)}`} · Priorität ${i + 1} <button class="btn sm" data-w="up" data-id="${esc(it.id)}" aria-label="Höher priorisieren">▲</button><button class="btn sm" data-w="down" data-id="${esc(it.id)}" aria-label="Niedriger priorisieren">▼</button></small>` : `<small>Ohne Preis kein Balken: Preis antippen.</small>`;
      return wRow(it, bar);
    }).join("") || `<li class="wi"><div class="wm"><b>Noch keine Sparziele.</b><small>In den anderen Tabs mit ☆ markieren. Das Gold-Konto füllt die Ziele der Reihe nach.</small></div></li>`;
    $("#wishMore").hidden = true;
  } else {
    const col = new Intl.Collator("de"), pk = (it, hi) => { const p = wPrice(it); return p == null ? (hi ? -1 : Infinity) : p; };
    const cmp = {name: (a, b) => col.compare(a.n, b.n), brand: (a, b) => col.compare(a.b || a.of || a.n, b.b || b.of || b.n) || col.compare(a.n, b.n), pa: (a, b) => pk(a) - pk(b), pd: (a, b) => pk(b, 1) - pk(a, 1)}[wishSort] || (() => 0);
    const list = wItems(wishCat).map(x => ({...x, cat: wishCat})).filter(match).sort((a, b) => (!!w.bought[a.id] - !!w.bought[b.id]) || cmp(a, b));
    html = list.slice(0, wishN).map(it => wRow(it)).join("") || `<li class="wi"><div class="wm"><b>Nichts gefunden.</b></div></li>`;
    const hid = wHidden(wishCat).length;
    if (hid) html += `<li class="wi"><div class="wm"><small>${hid} gelöscht</small></div><div class="wa"><button class="btn sm" data-wunhide="${wishCat}">↺ wieder anzeigen</button></div></li>`;
    $("#wishMore").hidden = list.length <= wishN;
    $("#wishMore").textContent = `Weitere ${Math.min(60, list.length - wishN)} anzeigen (${list.length} insgesamt)`;
  }
  $("#wishList").innerHTML = html;
  const open = Object.values(all).filter(it => w.star.includes(it.id) && !w.bought[it.id]);
  $("#wishInfo").textContent = `${open.length} Sparziele · ${Object.keys(w.bought).length} gekauft`;
}
$("#wishTabs").addEventListener("click", e => { const b = e.target.closest("[data-wc]"); if (!b) return; wishCat = b.dataset.wc; wishN = 60; renderWish(); });
$("#wishQ").addEventListener("input", () => { wishN = 60; renderWish(); });
$("#wishSort").addEventListener("change", e => { wishSort = e.target.value; wishN = 60; renderWish(); });
$("#wishMore").onclick = () => { wishN += 60; renderWish(); };
$("#wishAdd").addEventListener("submit", e => {
  e.preventDefault();
  const n = $("#waN").value.trim(); if (!n) return;
  const p = parseFloat($("#waP").value), cat = $("#waC").value;
  D.wish.custom.push({id: "c-" + uid(), cat, n, eur: p >= 0 ? p : null, src: "eigener Eintrag", custom: true});
  $("#waN").value = ""; $("#waP").value = "";
  wishCat = cat; save("Wunsch hinzugefügt");
});
$("#wishList").addEventListener("click", e => {
  const u = e.target.closest("[data-wunhide]"); if (u) { const snap = JSON.stringify(D), ids = wHidden(u.dataset.wunhide).map(x => x.id); D.wish.hidden = D.wish.hidden.filter(x => !ids.includes(x)); save(null); offerUndo(`${ids.length} wieder auf der Liste`, snap); return; }
  const b = e.target.closest("[data-w]"); if (!b || b.disabled) return;
  const w = D.wish, it = wAll()[b.dataset.id]; if (!it) return;
  const k = b.dataset.w, id = it.id;
  if (k === "star") { w.star = w.star.includes(id) ? w.star.filter(x => x !== id) : [...w.star, id]; save(w.star.includes(id) ? "Sparziel: " + it.n : "Kein Sparziel mehr"); }
  else if (k === "up" || k === "down") { const i = w.star.indexOf(id), j = k === "up" ? i - 1 : i + 1; if (i < 0 || j < 0 || j >= w.star.length) return; [w.star[i], w.star[j]] = [w.star[j], w.star[i]]; save(null); }
  else if (k === "price") {
    const cur = wPrice(it), v = prompt(`Preis für „${it.n}“ in Euro:`, cur != null ? String(cur).replace(".", ",") : ""); if (v === null) return;
    const n = parseFloat(v.replace(",", ".")); if (v.trim() === "") delete w.price[id]; else if (n >= 0) w.price[id] = n; else return;
    save("Preis gespeichert");
  }
  else if (k === "want") { w.want[id] = Date.now(); save("48 Stunden Bedenkzeit läuft. Danach kannst du kaufen."); }
  else if (k === "unwant") { delete w.want[id]; save("Kaufwunsch zurückgezogen. Gut entschieden oder nur verschoben?"); }
  else if (k === "buy") {
    const p = wPrice(it), v = prompt(`Was hast du für „${it.n}“ bezahlt (€)?`, p != null ? String(p).replace(".", ",") : ""); if (v === null) return;
    const amt = parseFloat(v.replace(",", ".")); if (!(amt >= 0)) return;
    const konto = state.extra.konto || 0;
    if (amt > konto && !confirm(`Dein Gold-Konto hat nur ${eur2(konto)}. Es fehlen ${eur2(amt - konto)}. Trotzdem als gekauft eintragen?`)) return;
    const snap = JSON.stringify(D);
    D.spend.push({id: uid(), d: todayIso, what: it.n, cat: {parfum: "Parfum", brett: "Brettspiele", kleidung: "Kleidung"}[it.cat] || "Sonstiges", amt, konto: true, wid: id});
    w.bought[id] = todayIso; w.star = w.star.filter(x => x !== id); delete w.want[id];
    save(null); offerUndo("Gekauft: " + it.n + " (vom Gold-Konto)", snap);
  }
  else if (k === "unbuy") { if (!confirm(`Kauf von „${it.n}“ zurücknehmen? Das Geld geht zurück aufs Gold-Konto.`)) return; delete w.bought[id]; D.spend = D.spend.filter(s => s.wid !== id); save("Kauf zurückgenommen"); }
  else if (k === "st") { const seq = it.cat === "proben" ? ["", "order", "up", "down"] : ["", "up", "down"], cur = w.st[id] || ""; w.st[id] = seq[(seq.indexOf(cur) + 1) % seq.length]; if (!w.st[id]) delete w.st[id]; save(null); }
  else if (k === "promote") {
    const cat = it.cat === "proben" ? "parfum" : "brett", nid = "c-" + id;
    if (w.custom.some(x => x.id === nid)) { toast("Steht schon drauf."); return; }
    w.custom.push({id: nid, cat, n: it.n, b: it.b, y: it.y, typ: it.typ, chf: it.chf, of: it.of, fit: it.fit, eur: null, src: it.cat === "proben" ? "von der Merkliste, Preis offen" : "", custom: true});
    save(`„${it.n}“ steht jetzt bei ${cat === "parfum" ? "Parfums" : "Brettspiele"}`);
  }
  else if (k === "del") { const snap = JSON.stringify(D); if (it.custom) w.custom = w.custom.filter(x => x.id !== id); else w.hidden = [...new Set([...(w.hidden || []), id])]; w.star = w.star.filter(x => x !== id); delete w.want[id]; save(null); offerUndo(`Gelöscht: ${it.n}`, snap); }
});

// ---------- Reihen (geordnete Listen, z. B. Marvel) ----------
let reiheOpen = null;
// Gesehen-Status je Titel: "re" = schon gesehen, nochmal schauen; "skip" = schon gesehen, überspringen
const SEEN = {"": ["", ""], re: ["🔁", "nochmal"], skip: ["⏭", "gesehen"]};
const seenOf = (R, t) => { const st = (D.reihen[R.id] || {}).seen || {}; return t in st ? st[t] : (R.seen || {})[t] || ""; };
// v143: Wissensbücher als Vorschläge, und Reihen stehen bei den Büchern auch in der Liste (vorher nur als kleiner Knopf über der Suche)
const wBuch = t => { const k = t.replace(/^… /, "").toLowerCase(); return D.lib.find(x => x.cat === "buch" && x.title.toLowerCase().includes(k)); };
const wAlle = WISSEN.flatMap(g => g.L);
function wissenHtml(zu){
  return `<div class="reihe wbuch"><div class="rh"><b>🎓 Wissensbücher</b><span>${wAlle.filter(b => wBuch(b[0])).length}/${wAlle.length}</span><small>Vorschläge zum Auswählen. ＋ legt ein Buch auf deine Liste.${zu}</small></div>${WISSEN.map(g => `<h3 class="sq">${g.ic} ${esc(g.n)}</h3>${g.L.map(([t, a, w]) => { const x = wBuch(t); return `<div class="wbz"><span><b>${esc(t)}</b><small>${esc(a)}</small><em>${esc(w)}</em></span>${x ? `<i>✓ ${esc(LIBST[x.status] || "")}</i>` : `<button type="button" class="btn sm" data-wneu="${esc(t)}" aria-label="${esc(t)} auf meine Liste">＋</button>`}</div>`; }).join("")}`).join("")}</div>`;
}
function buchReihen(){
  if (libCat !== "buch" || libSt === "rank") return "";
  const zeile = (id, ic, n, sub, zahl) => `<li class="li lrr" data-ro="${id}" role="button" tabindex="0"><div class="lr"><span class="lrk">${ic}</span><div class="lt2"><b>${esc(n)}</b><small>${esc(sub)}</small></div><span class="lp">${zahl}</span><span class="lrp">›</span></div></li>`;
  const R = REIHEN.filter(R => (R.cats || []).includes("buch")).map(R => {
    const done = (D.reihen[R.id] || {}).done || {}, act = R.strands.flatMap(s => s.items).filter(t => seenOf(R, t) !== "skip"), n = act.filter(t => done[t]).length, next = reiheNext(R), st = !next ? "fertig" : n ? "dabei" : "plan";
    return (libSt && libSt !== st) || (libQ && !(R.name + " " + act.join(" ")).toLowerCase().includes(libQ)) ? "" : zeile(R.id, R.icon, R.name, `Reihe · ${LIBST[st]}${next ? " · als Nächstes " + next : ""}`, `${n}/${act.length}`);
  }).join("");
  const frei = wAlle.filter(b => !wBuch(b[0])), treffer = libQ ? frei.filter(b => b.join(" ").toLowerCase().includes(libQ)) : frei;
  return R + ((libSt && libSt !== "plan") || !treffer.length ? "" : zeile("wissen", "🎓", "Wissensbücher", libQ ? "Vorschlag: " + treffer.map(b => b[0]).slice(0, 2).join(", ") : "Vorschläge zum Auswählen", treffer.length));
}
function renderReihen(){
  const list = REIHEN.filter(R => (R.cats || ["film", "serie"]).includes(libCat));
  if (!list.length) { $("#reihen").innerHTML = ""; return; }
  const prog = R => { const done = (D.reihen[R.id] || {}).done || {}, all = R.strands.flatMap(s => s.items), act = all.filter(t => seenOf(R, t) !== "skip"); return [done, all, act, act.filter(t => done[t]).length]; };
  const chips = libCat === "buch" ? "" : `<div class="rchips"><span>Reihen:</span>${list.map(R => { const [, , act, n] = prog(R); return `<button type="button" class="ls${reiheOpen === R.id ? " on" : ""}" data-ro="${R.id}">${R.icon} ${esc(R.name)} <small>${n}/${act.length}</small></button>`; }).join("")}</div>`, zu = libCat === "buch" ? ` <button type="button" class="btn sm" data-ro="${esc(reiheOpen || "")}">Schließen</button>` : ""; // v143: Bei den Büchern stehen die Reihen in der Liste, dafür gibt es hier „Schließen“
  if (libCat === "buch" && reiheOpen === "wissen") { $("#reihen").innerHTML = wissenHtml(zu); return; }
  const R = list.find(x => x.id === reiheOpen);
  if (!R) { $("#reihen").innerHTML = chips; return; }
  const [done, all, act, n] = prog(R);
  const main = R.strands.find(s => s.main) || R.strands[0], next = (R.seq ? act : main.items.filter(t => act.includes(t))).find(t => !done[t]);
  const verb = R.cats && R.cats.includes("buch") ? "Gelesen" : "Geschaut";
  $("#reihen").innerHTML = chips + `<div class="reihe"><div class="rh"><b>${R.icon} ${esc(R.name)}</b><span>${n}/${act.length}</span><div class="mini bar"><i style="width:${act.length ? n / act.length * 100 : 100}%"></i></div>${wBtn("r:" + R.id, R.name)}<small>${next ? `Als Nächstes: <b>${esc(next)}</b>${seenOf(R, next) === "re" ? " <em>(nochmal)</em>" : ""} <button class="btn sm" data-rd="${esc(R.id)}" data-t="${esc(next)}">${verb} ✓</button>` : "Geschafft!"}${zu}</small></div>
    <p class="pnote">Reihenfolge: ${esc(R.order)}. Quelle: ${esc(R.src)}. Mit dem kleinen Knopf rechts markierst du, was du schon kennst: 🔁 nochmal schauen, ⏭ überspringen.</p>` + R.strands.map(s => `<h3 class="sq">${esc(s.name)} <small>${s.items.filter(t => done[t]).length}/${s.items.length}</small></h3><ol class="rl">${s.items.map(t => { const sv = seenOf(R, t); return `<li class="${done[t] ? "done" : ""}${sv === "skip" && !done[t] ? " skip" : ""}${t === next ? " nx" : ""}" data-rd="${esc(R.id)}" data-t="${esc(t)}" role="button" tabindex="0"><span class="c">${done[t] ? "✓" : ""}</span><span class="rt">${esc(t)}</span><button type="button" class="rs" data-rs="${esc(R.id)}" data-t="${esc(t)}" title="Schon gesehen?" aria-label="Gesehen-Status ändern">${SEEN[sv][0] ? SEEN[sv][0] + " " + SEEN[sv][1] : "👁"}</button></li>`; }).join("")}</ol>`).join("") + `</div>`;
}
function reiheAb(R, t){
  const st = D.reihen[R.id] ||= {done: {}}; st.done ||= {}; if (st.done[t]) return;
  st.done[t] = todayIso; ensureAct(R.act); D.log.push({id: uid(), d: todayIso, a: R.act, n: 1, note: t});
  const act = D.actions.find(a => a.name === R.act); save((R.cats && R.cats.includes("buch") ? "Gelesen: " : "Geschaut: ") + t, act ? act.xp : 0);
}
// Nächster offener Titel einer Reihe (gleiche Regel wie in der Reihen-Ansicht)
function reiheNext(R){
  const done = (D.reihen[R.id] || {}).done || {}, ok = t => seenOf(R, t) !== "skip" && !done[t], main = R.strands.find(s => s.main) || R.strands[0];
  return (R.seq ? R.strands.flatMap(s => s.items) : main.items).find(ok);
}
$("#reihen").addEventListener("click", e => {
  const w = e.target.closest("[data-wstar]"); if (w) { e.stopPropagation(); wStar(w.dataset.wstar); return; }
  const r = e.target.closest("[data-rs]");
  if (r) {
    e.stopPropagation();
    const R = REIHEN.find(x => x.id === r.dataset.rs), t = r.dataset.t, st = D.reihen[R.id] ||= {done: {}};
    st.seen ||= {}; const cur = seenOf(R, t); st.seen[t] = cur === "" ? "re" : cur === "re" ? "skip" : "";
    save(st.seen[t] === "re" ? "Schon gesehen, kommt nochmal dran" : st.seen[t] === "skip" ? "Schon gesehen, wird übersprungen" : "Als neu markiert"); return;
  }
  const d = e.target.closest("[data-rd]");
  if (d) {
    e.stopPropagation();
    const R = REIHEN.find(x => x.id === d.dataset.rd), t = d.dataset.t;
    const st = D.reihen[R.id] ||= {done: {}}; st.done ||= {};
    if (st.done[t]) { if (!confirm(`„${t}“ wieder als ungeschaut markieren?`)) return; delete st.done[t]; const i = D.log.findIndex(l => l.a === R.act && l.note === t); if (i >= 0) D.log.splice(i, 1); save("Zurückgesetzt"); return; }
    reiheAb(R, t); return;
  }
  const nb = e.target.closest("[data-wneu]");
  if (nb) { const b = wAlle.find(x => x[0] === nb.dataset.wneu); if (b && !wBuch(b[0])) { D.lib.push({id: uid(), cat: "buch", title: b[0], status: "plan", prog: 0, total: 0, rating: 0, note: b[1], added: todayIso}); save("Auf deiner Liste: " + b[0]); } return; }
  const h = e.target.closest("[data-ro]"); if (h) { reiheOpen = reiheOpen === h.dataset.ro ? null : h.dataset.ro; renderReihen(); }
});

// ---------- Tagesplan (Morgenplanung und Tagesabschluss) ----------
let dpEdit = false, dpTom = false;
const hasLog = (a, d) => D.log.some(x => x.a === a && x.d === d);
function planOpts(sel, day){
  const ex = state.extra; if (!ex) return "";
  const rank = t => t.status.startsWith("⚠️") ? 0 : t.status.startsWith("🔴") ? 1 : t.due === (day || todayIso) ? 2 : 3;
  const open = ex.tasks.filter(t => !t.done).sort((a, b) => rank(a) - rank(b) || (a.due || "9999").localeCompare(b.due || "9999"));
  return `<option value="">aus Aufgaben wählen …</option>` + open.slice(0, 40).map(t => `<option value="${esc(t.id)}"${t.id === sel ? " selected" : ""}>${rank(t) === 0 ? "⚠️ " : rank(t) === 1 ? "🔴 " : ""}${esc(t.t)}${t.due ? " · " + deOf(t.due).slice(0, 6) : ""}</option>`).join("");
}
// ---------- Mein Tag: Apple-Kalender (über den Sync), Fristen, freie Zeitfenster ----------
const hm2min = t => { const [h, m] = String(t).split(":").map(Number); return h * 60 + (m || 0); };
const min2hm = m => String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0");
const DAY_FROM = 7 * 60, DAY_TO = 22 * 60, CAL_IC = {"Arbeit": "💼", "Freizeit": "🎉", "Erledigungen": "🧺", "Sport": "🏃", "Urlaub": "🏖️", "Schweizerische Feiertage": "🇨🇭"};
function freeSlots(day){
  const ev = (D.cal.ev || []).filter(x => x.d === day && !x.all && !x.free && !x.canceled && x.s && x.e).map(x => [hm2min(x.s), x.e < x.s ? 24 * 60 : hm2min(x.e)]).sort((a, b) => a[0] - b[0]);
  let cur = DAY_FROM; if (day === todayIso) { const n = new Date(); cur = Math.max(cur, Math.ceil((n.getHours() * 60 + n.getMinutes()) / 15) * 15); }
  const out = [];
  for (const [a, b] of ev) { if (a - cur >= 30) out.push([cur, Math.min(a, DAY_TO)]); cur = Math.max(cur, b); if (cur >= DAY_TO) break; }
  if (DAY_TO - cur >= 30) out.push([cur, DAY_TO]);
  return out.filter(([a, b]) => b - a >= 30);
}
function renderMyDay(){
  const el = $("#myDay"); if (!el || !state.extra) return;
  const day = dpTom ? addDays(todayIso, 1) : todayIso, C = D.cal || {};
  const ev = (C.ev || []).filter(x => x.d === day && !x.canceled).sort((a, b) => (a.all ? "" : a.s || "").localeCompare(b.all ? "" : b.s || ""));
  const due = state.extra.tasks.filter(t => !t.done && t.due === day), dueTom = dpTom ? [] : state.extra.tasks.filter(t => !t.done && t.due === addDays(day, 1));
  const slots = freeSlots(day), big = slots.find(([a, b]) => b - a >= 45);
  const sug = $("#dpSug"); if (sug) sug.innerHTML = big ? `<button type="button" class="btn sm" data-sug="${min2hm(big[0])}" title="Erstes freies Fenster ab 45 Min">⏱ ${min2hm(big[0])}</button>` : "";
  if (!C.at && !due.length) { el.innerHTML = ""; return; }
  const dur = m => m >= 60 ? `${Math.floor(m / 60)} h${m % 60 ? " " + (m % 60) : ""}` : `${m} Min`;
  const stale = C.stale >= 2 ? `<p class="pnote warn">⚠️ Kalender zuletzt vor ${C.stale} Tagen vom Handy übertragen. Öffne kurz die athletedata-App am iPhone, dann kommt der aktuelle Stand mit dem nächsten Sync.</p>` : "";
  el.innerHTML = `<details class="myday"${dpEdit || !D.plans[day] || dpTom ? " open" : ""}><summary>📅 Mein Tag ${dpTom ? "morgen" : "heute"} <small>${ev.length ? ev.length + " Termin" + (ev.length > 1 ? "e" : "") : C.at ? "keine Termine" : ""}${due.length ? ` · ${due.length} Frist${due.length > 1 ? "en" : ""}` : ""}${slots.length ? ` · frei ab ${min2hm(slots[0][0])}` : ""}</small></summary>
    ${stale}
    ${ev.length ? `<ul class="mdl">${ev.map(x => `<li class="${x.free ? "fr" : ""}"><span class="tm">${x.all ? "ganztägig" : esc(x.s) + "–" + esc(x.e)}</span><span>${CAL_IC[x.cal] || "📌"} ${esc(x.t)}</span></li>`).join("")}</ul>` : C.at ? `<p class="pnote">Keine Termine im Kalender.</p>` : ""}
    ${due.length ? `<p class="mdd">⏰ Frist ${dpTom ? "morgen" : "heute"}: ${due.map(t => esc(t.t)).join(" · ")}</p>` : ""}${dueTom.length ? `<p class="mdd soft">Morgen fällig: ${dueTom.map(t => esc(t.t)).join(" · ")}</p>` : ""}
    ${slots.length ? `<div class="mds">${slots.map(([a, b]) => `<span>${min2hm(a)}–${min2hm(b)} <small>${dur(b - a)}</small></span>`).join("")}</div><p class="pnote">Freie Fenster zwischen 7 und 22 Uhr (ab 30 Min).${big ? ` Für den Frosch passt ${min2hm(big[0])} Uhr.` : ""}</p>` : `<p class="pnote">Kein freies Fenster ab 30 Minuten zwischen 7 und 22 Uhr.</p>`}
  </details>`;
}
// v117 (Ramsis 29.12.2026): Ablauf im Tagesplan. Freie Zeilen zum Abhaken unter den drei Prioritäten, für alles, was keine Aufgabe ist. Bewusst ohne XP,
// sonst zählte ein Lernblock doppelt (als Haken und als Eintrag). D.plans[Tag].ab = [{id, t, ok: Zeitpunkt oder ""}]
const AB_MAX = 12, AB_LANG = 80;
const abVon = P => P && !P.noPlan && Array.isArray(P.ab) ? P.ab : [];
const abZeilen = txt => [...new Set(String(txt).split("\n").map(s => s.trim().slice(0, AB_LANG)).filter(Boolean))].slice(0, AB_MAX);
// Was am Vortag im Ablauf offen blieb und im Plan dieses Tages noch nicht steht
const abRest = day => { const da = new Set(abVon(D.plans[day]).map(a => a.t)); return abVon(D.plans[addDays(day, -1)]).filter(a => !a.ok && !da.has(a.t)); };
function renderPlan(){
  renderMyDay();
  const ex = state.extra; if (!ex) return;
  const hour = new Date().getHours(), tomIso = addDays(todayIso, 1), PT = D.plans[tomIso];
  const day = dpTom ? tomIso : todayIso, P = D.plans[day];
  $("#dpDate").textContent = dpTom ? "für morgen, " + deOf(tomIso) : today;
  if (!P || dpEdit || dpTom) {
    const ids = P ? P.ids : [], warn = ex.tasks.filter(t => !t.done && t.status.startsWith("⚠️")).length;
    const row = (i, lbl) => `<div class="dprow"><b>${lbl}</b><select class="in" id="dpF${i}" aria-label="Priorität ${i + 1}">${planOpts(ids[i], day)}</select><input class="in" id="dpN${i}" placeholder="oder neue Aufgabe für ${dpTom ? "morgen" : "heute"}"></div>`;
    const closedToday = hasLog("Tagesabschluss gemacht", todayIso);
    const extra = dpTom ? `<button class="btn sm" type="button" id="dpTomX">Abbrechen</button>`
      : (P ? `<button class="btn sm" type="button" id="dpCancel">Abbrechen</button>` : "") + (!P && hour >= 15 ? (closedToday ? "" : `<button class="btn sm" type="button" id="dpClose">Tagesabschluss ohne Plan</button>`) + `<button class="btn sm" type="button" id="dpTomB">${PT ? "Plan für morgen ansehen" : "Morgen planen"}</button>` : "");
    $("#dpBody").innerHTML = `<p class="pnote">${dpTom ? "Plan für morgen: Am Abend planen entlastet den Kopf. Morgen früh steht er hier und du startest direkt." : (hour < 12 ? "Guten Morgen. " : "") + "2 Minuten: ein Frosch reicht, zwei weitere Prioritäten sind optional."}</p>
      ${row(0, "🐸 Frosch")}
      <div class="dprow sub"><input class="in" id="dpStep" placeholder="Mini-Startschritt, z. B. Datei öffnen und 1 Satz schreiben" value="${esc(P ? P.step : "")}"><label>um <input class="in" type="time" id="dpTime" value="${esc(P ? P.time : "")}"></label><span id="dpSug"></span></div>
      ${row(1, "2.")}${row(2, "3.")}
      <label class="dpabl" for="dpAb"><b>Ablauf</b><small>Freiwillig: eine Zeile je Punkt, auch was keine Aufgabe ist (Lernen, Telefonat, Packen). Zum Abhaken, ohne XP.</small></label>
      <textarea class="in" id="dpAb" rows="4" maxlength="${AB_MAX * (AB_LANG + 1)}" placeholder="Lernen&#10;Telefonat&#10;Packen">${esc(abVon(P).map(a => a.t).join("\n"))}</textarea>
      ${abRest(day).length ? `<button class="btn sm" type="button" id="dpAbV">Offenes von ${dpTom ? "heute" : "gestern"} übernehmen (${abRest(day).length})</button>` : ""}
      ${warn ? `<p class="pnote">⚠️ ${warn} ${warn === 1 ? "Aufgabe wurde" : "Aufgaben wurden"} 3x verschoben. Nimm eine als Frosch, zerleg sie oder streich sie.</p>` : ""}
      <div class="dpbtns"><button class="btn main" type="button" id="dpGo">${P ? "Plan speichern" : dpTom ? "Plan für morgen festlegen" : "Plan festlegen"}</button>${extra}</div>`;
    renderMyDay();
    return;
  }
  const tk = P.ids.map(id => ex.tasks.find(t => t.id === id)).filter(Boolean);
  const nDone = tk.filter(t => t.done).length;
  const li = (t, i) => `<li class="${t.done ? "done" : ""}"><span class="c">${t.done ? "✓" : ""}</span><span class="t">${i === 0 ? "🐸 " : ""}${esc(t.t)}${i === 0 && (P.step || P.time) ? `<br><small>Start: ${esc(P.step || "anfangen")}${P.time ? " · " + esc(P.time) + " Uhr" : ""}</small>` : ""}</span>${t.done ? `<span class="n">+${t.xp} XP</span>` : P.closed ? `<span class="n">${t.due > todayIso ? "→ " + deOf(t.due).slice(0, 6) : "offen"}</span>` : `<button class="btn sm" data-pd="${esc(t.id)}">Erledigt</button>`}</li>`;
  const ab = abVon(P), abDone = ab.filter(a => a.ok).length, nAlle = tk.length + ab.length, nFertig = nDone + abDone;
  const ali = a => `<li class="${a.ok ? "done" : ""}"><span class="c">${a.ok ? "✓" : ""}</span><span class="t">${esc(a.t)}</span>${P.closed ? (a.ok ? "" : `<span class="n">offen</span>`) : `<button class="btn sm" data-ab="${esc(a.id)}">${a.ok ? "Zurück" : "Erledigt"}</button>`}</li>`;
  let html = P.noPlan ? "" : (P.ids.length || !ab.length ? `<ul class="q">${tk.map(li).join("") || `<li><span class="c"></span><span class="t">Die geplanten Aufgaben gibt es nicht mehr.</span></li>`}</ul>` : "") + (ab.length ? `<p class="dpabh">Ablauf</p><ul class="q">${ab.map(ali).join("")}</ul>` : "");
  if (P.closed) html += `<p class="reward"><b>Tag abgeschlossen${(D.tb[todayIso] || {}).m ? " " + alltag.LAUNE[D.tb[todayIso].m] : ""}.</b> ${P.noPlan ? "" : `${nFertig} von ${nAlle} erledigt.`}${P.review ? ` „${esc(P.review)}“` : ""}</p><div class="dpbtns"><button class="btn sm" type="button" data-alltag="abend:">Ändern</button><button class="btn${PT ? " sm" : " main"}" type="button" id="dpTomB">${PT ? "Plan für morgen ansehen" : "Morgen planen"}</button></div>`;
  else {
    html += `<p class="reward">${nFertig} von ${nAlle} erledigt.</p><div class="dpbtns"><button class="btn${hour >= 17 ? " main" : ""}" type="button" id="dpClose">Tagesabschluss${hour >= 17 ? " (jetzt dran)" : ""}</button><button class="btn sm" type="button" id="dpEditB">Plan ändern</button>${hour >= 15 ? `<button class="btn sm" type="button" id="dpTomB">${PT ? "Plan für morgen ansehen" : "Morgen planen"}</button>` : ""}</div>`;
  }
  $("#dpBody").innerHTML = html;
  renderMyDay();
}
$("#dpBody").addEventListener("click", e => {
  if (e.target.dataset.sug) { $("#dpTime").value = e.target.dataset.sug; return; }
  const id = e.target.id, pd = e.target.dataset.pd, abId = e.target.dataset.ab;
  if (pd) { const t = D.tasks.find(x => x.id === pd); if (t) completeTask(t); return; }
  if (abId) { const a = abVon(D.plans[todayIso]).find(x => x.id === abId); if (a) { a.ok = a.ok ? "" : new Date().toISOString(); if (a.ok) ton("haken"); save(null); } return; }
  if (id === "dpAbV") { const f = $("#dpAb"), day = dpTom ? addDays(todayIso, 1) : todayIso; f.value = abZeilen([f.value, ...abRest(day).map(a => a.t)].join("\n")).join("\n"); e.target.remove(); return; }
  if (id === "dpEditB") { dpEdit = true; renderPlan(); }
  else if (id === "dpCancel") { dpEdit = false; renderPlan(); }
  else if (id === "dpClose") alltag.zeigAbend();
  else if (id === "dpTomB") { dpTom = true; renderPlan(); $("#dayplan").scrollIntoView({behavior: "smooth", block: "start"}); }
  else if (id === "dpTomX") { dpTom = false; renderPlan(); }
  else if (id === "dpGo") {
    const ids = [], day = dpTom ? addDays(todayIso, 1) : todayIso, abAlt = abVon(D.plans[day]), ab = abZeilen($("#dpAb").value).map(t => abAlt.find(a => a.t === t) || {id: uid(), t, ok: ""});
    for (let i = 0; i < 3; i++) {
      const txt = $("#dpN" + i).value.trim(), sel = $("#dpF" + i).value;
      if (txt) { const t = {id: uid(), t: txt, due: day, frog: false, moved: 0, done: ""}; D.tasks.push(t); ids.push(t.id); }
      else if (sel && !ids.includes(sel)) ids.push(sel);
      if (i === 0 && !ids.length && !ab.length) { toast("Wähl zuerst einen Frosch oder schreib deinen Ablauf."); $("#dpF0").focus(); return; }
    }
    D.tasks.forEach(t => { if (!t.done && t.frog && t.id !== ids[0]) t.frog = false; });
    const f = D.tasks.find(t => t.id === ids[0]); if (f) f.frog = true;
    // Geplante Aufgaben ohne Frist (oder mit späterer) bekommen den Plantag als Frist
    ids.forEach(x => { const t = D.tasks.find(y => y.id === x); if (t && (!t.due || t.due > day)) t.due = day; });
    const first = !D.plans[day], wasTom = dpTom;
    D.plans[day] = {...(D.plans[day] || {}), ids, ab, step: $("#dpStep").value.trim(), time: $("#dpTime").value, at: new Date().toISOString()};
    dpEdit = false; dpTom = false;
    // Die Planung zählt für den geplanten Tag (Abendplanung = Tagesplanung für morgen)
    if (!hasLog("Tagesplanung gemacht", day)) { D.log.push({id: uid(), d: day, a: "Tagesplanung gemacht", n: 1, note: wasTom ? "am Vorabend geplant" : "Tagesplan in der App"}); save(wasTom ? "Plan für morgen steht. Gute Nacht." : "Tagesplan steht", 10); }
    else save(first ? "Tagesplan steht" : "Plan gespeichert");
  }
});

// ---------- Gold und Truhen ----------
function renderForms(){
  const cats = Object.keys(D.spendFactors);
  if (!$("#sDate").value) { $("#sDate").value = todayIso; try { $("#sCur").value = localStorage.getItem("sys_cur") || "EUR"; } catch(e) {} }
  if ($("#sCat").options.length !== cats.length + 1) $("#sCat").innerHTML = `<optgroup label="Alltag (kostet kein Gold)">${ALLTAG.map(c => `<option>${esc(c)}</option>`).join("")}</optgroup><optgroup label="Konsum (kostet Gold)">${cats.filter(c => !ALLTAG.includes(c)).map(c => `<option${c === "Sonstiges" ? " selected" : ""}>${esc(c)}</option>`).join("")}</optgroup>` + `<option value="__neu">+ Neue Kategorie …</option>`;
}
$("#sCat").addEventListener("change", e => {
  if (e.target.value !== "__neu") return;
  const n = (prompt("Name der neuen Kategorie (z. B. Bücher):") || "").trim();
  if (!n || D.spendFactors[n] != null) { e.target.value = n && D.spendFactors[n] != null ? n : "Sonstiges"; return; }
  D.spendFactors[n] = 1; save("Kategorie „" + n + "“ angelegt"); renderForms(); $("#sCat").value = n;
});
$("#spendForm").addEventListener("submit", e => {
  e.preventDefault();
  const amt = parseFloat($("#sAmt").value); if (!(amt >= 0)) return;
  const snap = JSON.stringify(D);
  const d = $("#sDate").value || todayIso;
  if (d > todayIso && !confirm("Das Datum liegt in der Zukunft. Trotzdem speichern?")) return;
  const cur = $("#sCur").value, s = {id: uid(), d, what: $("#sWhat").value.trim(), cat: $("#sCat").value, amt};
  if (cur === "CHF") {
    if (!D.bank.kurs) { const k = parseFloat(String(prompt("Einmalig: Wie viel CHF ist 1 Euro gerade wert? Du findest den Kurs in deiner Banking-App. Ändern geht in der Bank.") || "").replace(",", ".")); if (!(k > .3 && k < 3)) { toast("Ohne Kurs kann ich CHF nicht umrechnen."); return; } D.bank.kurs = k; }
    s.chf = amt; s.amt = Math.round(amt / D.bank.kurs * 100) / 100;
  }
  try { localStorage.setItem("sys_cur", cur); } catch(e) {}
  D.spend.push(s); const gx = alltag.geldLog("");
  $("#sDate").value = todayIso;
  $("#sWhat").value = ""; $("#sAmt").value = "";
  save(null, gx); offerUndo("Ausgabe gespeichert", snap); alltag.nachAusgabe(s);
});
// ---------- Shop: Essenz und Seelensteine ausgeben ----------
// Echte Belohnungen (Filmabend, Gaming) sind bewusst nicht kaufbar: die bleiben Lootbox-Glück.
const SHOP = [
  {id: "joker", grp: "Hilfen", cur: "essenz", p: 150, ic: "🃏", n: "Joker", d: "+1 Joker diesen Monat (max. 1 pro Monat)"},
  {id: "box", grp: "Hilfen", cur: "essenz", p: 300, ic: "📦", n: "Extra-Lootbox", d: "zählt ins Limit von 5 pro Woche"},
  {id: "d_laterne", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🏮", n: "Laterne", deko: "Deko: Laterne"},
  {id: "d_beet", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🌷", n: "Blumenbeet", deko: "Deko: Blumenbeet"},
  {id: "d_banner", grp: "Deko fürs Dorf", cur: "essenz", p: 80, ic: "🚩", n: "Banner", deko: "Deko: Banner"},
  {id: "d_kirsch", grp: "Deko fürs Dorf", cur: "essenz", p: 120, ic: "🌸", n: "Kirschbaum", deko: "Deko: Kirschbaum"},
  {id: "d_statue", grp: "Deko fürs Dorf", cur: "essenz", p: 200, ic: "🗿", n: "Jäger-Statue", deko: "Deko: Jäger-Statue"},
  // v124: Deko der Wildnis (Ramsis 30.12.2026), Preise wie bei der vorhandenen Deko
  {id: "d_trommel", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🥁", n: "Kriegstrommeln", deko: "Deko: Kriegstrommeln"},
  {id: "d_fell", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🦌", n: "Fellgestell", deko: "Deko: Fellgestell"},
  {id: "d_totem", grp: "Deko fürs Dorf", cur: "essenz", p: 80, ic: "🪵", n: "Totempfahl", deko: "Deko: Totempfahl"},
  {id: "d_kreis", grp: "Deko fürs Dorf", cur: "essenz", p: 120, ic: "🪨", n: "Steinkreis", deko: "Deko: Steinkreis"},
  {id: "d_tor", grp: "Deko fürs Dorf", cur: "essenz", p: 200, ic: "🐘", n: "Stoßzahn-Tor", deko: "Deko: Stoßzahn-Tor"},
  // v127: Deko des Königreichs (Ramsis 30.12.2026). Rosentor statt Rosenbogen, weil es einen Rosenbogen schon als Fundstück gibt
  {id: "d_fahnen", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🏳️", n: "Wappenfahnen", deko: "Deko: Wappenfahnen"},
  {id: "d_rosen", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🌹", n: "Rosentor", deko: "Deko: Rosentor"},
  {id: "d_ritter", grp: "Deko fürs Dorf", cur: "essenz", p: 80, ic: "🛡️", n: "Ritterstatue", deko: "Deko: Ritterstatue"},
  {id: "d_zelt", grp: "Deko fürs Dorf", cur: "essenz", p: 120, ic: "🎪", n: "Turnierzelt", deko: "Deko: Turnierzelt"},
  {id: "d_katapult", grp: "Deko fürs Dorf", cur: "essenz", p: 200, ic: "🎯", n: "Katapult", deko: "Deko: Katapult"},
  // v129: Deko der Maschinenzeit (Ramsis 30.12.2026)
  {id: "d_uhr", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🕰️", n: "Uhrensäule", deko: "Deko: Uhrensäule"},
  {id: "d_kessel", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "♨️", n: "Dampfkessel", deko: "Deko: Dampfkessel"},
  {id: "d_waechter", grp: "Deko fürs Dorf", cur: "essenz", p: 80, ic: "🤖", n: "Blechwächter", deko: "Deko: Blechwächter"},
  {id: "d_luftschiff", grp: "Deko fürs Dorf", cur: "essenz", p: 120, ic: "🎈", n: "Luftschiff", deko: "Deko: Luftschiff"},
  {id: "d_lok", grp: "Deko fürs Dorf", cur: "essenz", p: 200, ic: "🚂", n: "Dampflok", deko: "Deko: Dampflok"},
  // v137: Deko der Neonstadt (Ramsis 31.12.2026)
  {id: "d_palme", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🌴", n: "Neonpalme", deko: "Deko: Neonpalme"},
  {id: "d_automat", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🕹️", n: "Spielautomat", deko: "Deko: Spielautomat"},
  {id: "d_robohund", grp: "Deko fürs Dorf", cur: "essenz", p: 80, ic: "🐶", n: "Roboterhund", deko: "Deko: Roboterhund"},
  {id: "d_holowal", grp: "Deko fürs Dorf", cur: "essenz", p: 120, ic: "🐋", n: "Hologramm-Wal", deko: "Deko: Hologramm-Wal"},
  {id: "d_taxi", grp: "Deko fürs Dorf", cur: "essenz", p: 200, ic: "🚕", n: "Schwebetaxi", deko: "Deko: Schwebetaxi"},
  // v140: Deko des Schattenreichs (Ramsis 31.12.2026)
  {id: "d_sfeuer", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🔥", n: "Schattenfeuer", deko: "Deko: Schattenfeuer"},
  {id: "d_splitter", grp: "Deko fürs Dorf", cur: "essenz", p: 50, ic: "🔮", n: "Obsidiansplitter", deko: "Deko: Obsidiansplitter"},
  {id: "d_nachtbaum", grp: "Deko fürs Dorf", cur: "essenz", p: 80, ic: "🌳", n: "Nachtbaum", deko: "Deko: Nachtbaum"},
  {id: "d_klingenw", grp: "Deko fürs Dorf", cur: "essenz", p: 120, ic: "⚔️", n: "Klingenwächter", deko: "Deko: Klingenwächter"},
  {id: "d_portal", grp: "Deko fürs Dorf", cur: "essenz", p: 200, ic: "🌀", n: "Schattenportal", deko: "Deko: Schattenportal"},
  {id: "s_purpur", grp: "Skins", cur: "seelen", p: 3, ic: "🧥", n: "Umhang Purpurnacht", skin: "Umhang: Purpurnacht"},
  {id: "s_eis", grp: "Skins", cur: "seelen", p: 4, ic: "🔥", n: "Aura Eisblau", skin: "Aura: Eisblau"},
  {id: "s_kristall", grp: "Skins", cur: "seelen", p: 6, ic: "🗡️", n: "Kristallklinge", skin: "Waffe: Kristallklinge"},
  {id: "s_koenig", grp: "Skins", cur: "seelen", p: 8, ic: "🧥", n: "Umhang Königsrot", skin: "Umhang: Königsrot"},
  {id: "s_hoelle", grp: "Skins", cur: "seelen", p: 10, ic: "🔥", n: "Aura Höllenfeuer", skin: "Aura: Höllenfeuer"},
  {id: "t_sammler", grp: "Titel", cur: "seelen", p: 3, ic: "👑", n: "Der Sammler", title: "Der Sammler"},
  {id: "t_unermuedlich", grp: "Titel", cur: "seelen", p: 5, ic: "👑", n: "Der Unermüdliche", title: "Der Unermüdliche"},
  {id: "t_monarch", grp: "Titel", cur: "seelen", p: 10, ic: "👑", n: "Schattenmonarch", title: "Schattenmonarch"},
  // Gezeichnete Tiere bis v104: nicht mehr im Shop (Ramsis 26.12.), wer eins hat, behält es
  {id: "p_katze", grp: "alt", cur: "seelen", p: 4, ic: "🐈‍⬛", n: "Schattenkater", kind: "pet"},
  {id: "p_eule", grp: "alt", cur: "seelen", p: 5, ic: "🦉", n: "Weise Eule", kind: "pet"},
  {id: "p_wolf", grp: "alt", cur: "seelen", p: 7, ic: "🐺", n: "Schattenwolf", kind: "pet"},
  {id: "p_drache", grp: "alt", cur: "seelen", p: 10, ic: "🐉", n: "Babydrache", kind: "pet"},
  {id: "m_pferd", grp: "alt", cur: "seelen", p: 6, ic: "🐎", n: "Schattenross", kind: "mount"},
  {id: "m_wolf", grp: "alt", cur: "seelen", p: 9, ic: "🐺", n: "Riesenwolf", kind: "mount"},
  {id: "m_greif", grp: "alt", cur: "seelen", p: 12, ic: "🦅", n: "Greif", kind: "mount"},
  // v122: zweite Rüstung je Zeitalter. Sie kostet so viel wie das Reittier des Zeitalters (Entscheidung Ramsis 29.12.2026) und steht im Shop bei den Tieren
  ...RK.slice(RKAUF).map((k, i) => ({id: "r_" + k, grp: "ruest", cur: "seelen", p: TIERE.find(t => t.z === i && t.kind === "mount").p, z: i, ic: "🛡️", n: RUEST[RKAUF + i], skin: RSET[RKAUF + i]}))
];
const CUR = {essenz: "✦", seelen: "◆"};
const ware = id => SHOP.find(x => x.id === id) || tierVon(id), ruestWare = z => SHOP.find(x => x.grp === "ruest" && x.z === z);
// Zeitalter, das dein Rathaus schon erreicht hat (ab Saison 2027, auch in früheren Jahren). Danach richten sich Tiere und Rüstung.
const ratZeit = () => zeitVon(((state.geb || []).find(b => b.id === "rathaus") || {lvl: 1}).lvl);
function tierZeit(){
  let a = season().on ? ratZeit() : 0; const C = D.ui.chronik || {};
  Object.keys(C).forEach(j => { if (+j > JAHR0 && C[j].g.rathaus) a = Math.max(a, zeitVon(C[j].g.rathaus[0])); });
  return a;
}
// Tier-Stufen: nur durch passende Taten seit dem Kauf, je Stand einmal gerechnet
let stC = {}, stK = null;
function stufeT(t){ const log = (state.extra || {}).log || []; if (stK !== log) { stK = log; stC = {}; } return stC[t.id] = stC[t.id] || (D.inv.pets.includes(t.id) ? tierStufe(t, D.buys, log) : {s: 1, n: 0, ziel: STUFEN[1], tat: tierStufe(t, [], []).tat, seit: ""}); }
setzeStufe(t => D && t ? stufeT(t).s : 1);
const stPunkte = s => `<span class="tst" aria-label="Stufe ${s} von 3">${[1, 2, 3].map(i => `<i class="${i <= s ? "an" : ""}"></i>`).join("")}</span>`;
function stufenHtml(t){
  const s = stufeT(t), own = D.inv.pets.includes(t.id), c = TFARBE[t.b] || "#7fdcff";
  if (!own) return `<p class="pnote">Wächst mit dir: Ein Tag zählt durch ${esc(s.tat)}. Stufe 2 nach ${STUFEN[1]}, Stufe 3 nach ${STUFEN[2]} solchen Tagen.</p>`;
  return `<div class="tstf" style="--rc:${c}"><div><b>Stufe ${s.s} von 3</b><span>${s.ziel ? `${s.n} von ${s.ziel} Tagen` : `${s.n} Tage, höchste Stufe`}</span></div><div class="bar"><i style="width:${s.ziel ? Math.min(100, s.n / s.ziel * 100) : 100}%"></i></div><p class="pnote">Zählt: ${esc(s.tat)}, höchstens einmal am Tag.</p></div>`;
}
const petDorf = () => { const t = tierVon(D.equip.pet); if (t) return tierFertig(t) ? `<g data-sitzt="${/drohne|fledermaus|geist/.test(t.b) ? "" : 1}" transform="translate(100 0) scale(-1 1)"><image href="img/tiere/${stufenBild(t)}_i.webp?b=4" width="100" height="100" preserveAspectRatio="xMidYMax meet"/></g>` : ""; return PETS[D.equip.pet] ? PETS[D.equip.pet].draw() : ""; };
function shopOwned(it){
  if (it.skin) return D.inv.skins.includes(it.skin);
  if (it.title) return D.inv.titles.includes(it.title);
  if (it.kind) return D.inv.pets.includes(it.id);
  return false;
}
function shopBlock(it){
  if (shopOwned(it)) return "hast du";
  if (it.z > tierZeit()) return `ab Rathaus ${it.z * 3 + 1}`;
  if (it.id === "joker" && D.buys.some(b => b.id === "joker" && b.d.slice(0, 7) === todayIso.slice(0, 7))) return "diesen Monat gekauft";
  if (it.id === "box") { const b = boxState(); if (b.week + b.avail >= b.cap) return "Wochenlimit voll"; }
  if (D.inv[it.cur] < it.p) return `noch ${it.p - D.inv[it.cur]} ${CUR[it.cur]}`;
  return "";
}
const shopKarte = it => { const bl = shopBlock(it), own = bl === "hast du"; return `<button type="button" class="si${own ? " own" : ""}" data-buy="${it.id}"${bl ? " disabled" : ""}><span class="ic">${artOf(it)}</span><b>${esc(it.n)}</b><small>${own ? "✓ hast du" : `<span class="pr">${it.p} ${CUR[it.cur]}</span>${bl ? " · " + esc(bl) : it.d ? " · " + esc(it.d) : ""}`}</small></button>`; };
// Tiere nach Zeitaltern: das aktuelle groß, frühere darunter, vom nächsten nur die Umrisse
function shopTiere(){
  const z = tierZeit(), karte = t => { const bl = shopBlock(t), own = bl === "hast du", zu = t.z > z; return `<button type="button" class="tk${own ? " own" : ""}${zu ? " zu" : ""}" data-tier="${t.id}"${zu ? " disabled" : ""}><span class="tr">${t.kind === "mount" ? "Reittier" : "Begleiter"}</span>${tierBild(t, zu ? "umriss" : "i")}<b>${zu ? "???" : esc(t.n)}</b>${rarChip(tierSelt(t))}<small>${own ? "✓ hast du" : zu ? `ab Rathaus ${t.z * 3 + 1}` : `${t.alt ? `<s>${t.alt}</s> ` : ""}<span class="pr">${t.p} ◆</span>${t.alt ? " Startpreis" : ""}${bl ? " · " + esc(bl) : ""}`}</small></button>`; };
  const da = TIERE.filter(tierFertig), reihe = a => da.filter(t => t.z === a), jetzt = [...Array(z + 1)].map((_, i) => z - i).filter(a => reihe(a).length), kommt = reihe(z + 1);
  const rk = a => { const it = ruestWare(a); if (!it) return ""; const bl = shopBlock(it), own = bl === "hast du", zu = a > z; return `<button type="button" class="tk rkt${own ? " own" : ""}${zu ? " zu" : ""}" data-rshop="${it.id}" data-buy="${it.id}"${zu ? " disabled" : ""}><span class="tr">Rüstung</span><img class="tb${zu ? " umriss" : ""}" src="img/held/${RK[RKAUF + a]}_s.webp?b=8" alt="${zu ? "Umriss" : esc(it.n)}" loading="lazy" decoding="async"><b>${zu ? "???" : esc(it.n)}</b>${rarChip(rarityOf(it.skin))}<small>${own ? "✓ hast du" : zu ? `ab Rathaus ${a * 3 + 1}` : `<span class="pr">${it.p} ◆</span>${bl ? " · " + esc(bl) : ""}`}</small></button>`; };
  const zeile = (a, T) => `<div class="tkr${rk(a) ? " tkr3" : ""}">${T.map(karte).join("")}${rk(a)}</div>`;
  return jetzt.map((a, i) => `<div class="sgrp zt" style="--zl:${ZEIT[a].licht}"><h4>${ZEIT[a].n}${i ? "" : ` <small>${season().on ? "dein Zeitalter" : "dein Zeitalter ab 01.01."}</small>`}</h4>${zeile(a, reihe(a))}</div>`).join("")
    + (kommt.length ? `<div class="sgrp zt kommt" style="--zl:${ZEIT[z + 1].licht}"><h4>Als Nächstes: ${ZEIT[z + 1].n}</h4>${zeile(z + 1, kommt)}</div>` : "");
}
function renderShop(){
  $("#shopInfo").innerHTML = `${muenze("essenz", D.inv.essenz)} ${muenze("seele", D.inv.seelen)}`;
  const grps = [...new Set(SHOP.map(x => x.grp))].filter(g => g !== "alt" && g !== "ruest");
  $("#shop").innerHTML = shopTiere() + `<p class="pnote">◆ Seelensteine gibt es für deine Jahresziele: 1 je geschaffter Zielwoche, 3 je Monats-Etappe. Neue Tiere und eine zweite Rüstung erscheinen, wenn dein Rathaus ein neues Zeitalter erreicht. Besondere Tiere gibt es nur bei Events und Bossen.</p>`
    + grps.map(g => `<div class="sgrp"><h4>${g}</h4><div class="sgrid">${SHOP.filter(x => x.grp === g).map(shopKarte).join("")}</div></div>`).join("")
    + `<p class="pnote">Echte Belohnungen (Filmabend, Gaming) gibt es nur aus Lootboxen, damit Essenz kein echtes Geld wird. Deko erscheint im Dorf.</p>`;
}
// Große Vorschau eines Tieres, hier wird gekauft und angelegt
function zeigeTier(id){
  const t = tierVon(id); if (!t || !tierFertig(t)) return;
  const own = D.inv.pets.includes(t.id), an = D.equip[t.kind] === t.id, bl = own || t.ev ? "" : shopBlock(t), rest = D.inv.seelen - t.p, z = ZEIT[t.z ?? 0];
  $("#tvB").style.setProperty("--zl", t.ev ? "#ffd166" : z.licht); $("#tvB").dataset.id = t.id;
  $("#tvB").innerHTML = `<div class="tvbild">${tierBild(t, "gross")}</div><h2 id="tvN">${esc(t.n)}</h2><p class="tva">${t.kind === "mount" ? "Reittier" : "Begleiter"} · ${t.ev ? esc(t.von) : z.n} ${rarChip(tierSelt(t))}</p>
    <p>${t.kind === "mount" ? "Dein Reittier im Charakterfenster." : "Begleitet dich im Charakterfenster und lebt in deinem Dorf. Antippen: es " + esc(t.say) + "."}</p>
    ${stufenHtml(t)}
    ${own ? "" : t.ev ? `<p class="pnote">Gibt es nur bei diesem Event, nicht im Shop.</p>` : `<p class="pnote">Du hast ${muenze("seele", D.inv.seelen)}. ${rest >= 0 ? `Danach bleiben ${rest}.` : `Es fehlen noch ${-rest}: 1 je geschaffter Zielwoche, 3 je Monats-Etappe.`}</p>`}
    <div class="hebtn">${own ? `<button type="button" class="btn main" data-tv="an">${an ? "Ablegen" : "Anlegen"}</button>${document.querySelector(`#village [data-dtier="${t.id}"]`) ? `<button type="button" class="btn" data-tv="dorf">Im Dorf zeigen</button>` : ""}` : t.ev ? "" : `<button type="button" class="btn main" data-tv="kauf"${bl ? " disabled" : ""}>Kaufen für ${t.p} ◆</button>`}<button type="button" class="btn" data-tv="zu">Schließen</button></div>`;
  $("#tierV").classList.add("on"); $("#tvB [data-tv=zu]").focus({preventScroll: true});
}
// v122: Große Vorschau einer Rüstung aus dem Shop, im selben Fenster wie die Tiere
function zeigeRuest(id){
  const it = ware(id); if (!it || it.grp !== "ruest") return;
  const nr = ruestNr(it.skin), own = D.inv.skins.includes(it.skin), an = D.equip.ruest === nr, bl = own ? "" : shopBlock(it), rest = D.inv.seelen - it.p, z = ZEIT[it.z];
  $("#tvB").style.setProperty("--zl", z.licht); $("#tvB").dataset.id = it.id;
  $("#tvB").innerHTML = `<div class="tvbild"><img class="tb" src="img/held/${RK[+nr]}.webp?b=8" alt="${esc(it.n)}" decoding="async"></div><h2 id="tvN">${esc(it.n)}</h2><p class="tva">Rüstung · ${z.n} ${rarChip(rarityOf(it.skin))}</p>
    <p>Eine zweite Rüstung für deine Figur im Charakterfenster. Umhang und Klinge färbst du weiter mit deinen Skins.</p>
    ${own ? "" : `<p class="pnote">Du hast ${muenze("seele", D.inv.seelen)}. ${rest >= 0 ? `Danach bleiben ${rest}.` : `Es fehlen noch ${-rest}: 1 je geschaffter Zielwoche, 3 je Monats-Etappe.`}</p>`}
    <div class="hebtn">${own ? `<button type="button" class="btn main" data-rv="an">${an ? "Ablegen" : "Anlegen"}</button>` : `<button type="button" class="btn main" data-rv="kauf"${bl ? " disabled" : ""}>Kaufen für ${it.p} ◆</button>`}<button type="button" class="btn" data-rv="zu">Schließen</button></div>`;
  $("#tierV").classList.add("on"); $("#tvB [data-rv=zu]").focus({preventScroll: true});
}
$("#tierV").addEventListener("click", e => {
  const b = e.target.closest("[data-rv]"); if (!b) return; const it = ware($("#tvB").dataset.id), was = b.dataset.rv; $("#tierV").classList.remove("on"); if (!it || it.grp !== "ruest") return;
  if (was === "kauf" && !shopBlock(it)) kaufe(it);
  if (was === "an") { const nr = ruestNr(it.skin); D.equip.ruest = D.equip.ruest === nr ? "" : nr; save(D.equip.ruest ? "Angelegt: " + it.n : "Rüstung: immer die neueste"); }
});
$("#tierV").addEventListener("click", e => {
  const b = e.target.closest("[data-tv]"), zu = () => $("#tierV").classList.remove("on"); if (!b) { if (e.target.id === "tierV") zu(); return; }
  const t = tierVon($("#tvB").dataset.id), was = b.dataset.tv; zu(); if (was === "kauf" && !shopBlock(t)) kaufe(t);
  if (was === "dorf") zeigeImDorf(`[data-dtier="${t.id}"]`);
  if (was === "an") { D.equip[t.kind] = D.equip[t.kind] === t.id ? "" : t.id; save(D.equip[t.kind] ? `${t.kind === "pet" ? "Begleitet dich jetzt" : "Aufgesessen"}: ${t.n}` : "Abgelegt"); }
});
document.addEventListener("keydown", e => { if (e.key === "Escape") $("#tierV").classList.remove("on"); });
function kaufe(it){
  const snap = JSON.stringify(D);
  D.inv[it.cur] -= it.p;
  D.buys.push({id: it.id, d: todayIso, p: it.p, cur: it.cur});
  if (it.deko) D.inv.deko.push(it.deko);
  if (it.skin) D.inv.skins.push(it.skin);
  if (it.grp === "ruest") D.equip.ruest = ruestNr(it.skin);
  if (it.title) D.inv.titles.push(it.title);
  if (it.kind) { D.inv.pets.push(it.id); if (!D.equip[it.kind]) D.equip[it.kind] = it.id; }
  save(null); offerUndo(`Gekauft: ${it.n}`, snap);
}
$("#shop").addEventListener("click", e => {
  const tk = e.target.closest("[data-tier]"); if (tk) { if (!tk.disabled) zeigeTier(tk.dataset.tier); return; }
  const rs = e.target.closest("[data-rshop]"); if (rs) { if (!rs.disabled) zeigeRuest(rs.dataset.rshop); return; }
  const b = e.target.closest("[data-buy]"); if (!b || b.disabled) return;
  const it = ware(b.dataset.buy); if (!it || shopBlock(it)) return;
  if (confirm(`${it.n} für ${it.p} ${CUR[it.cur]} kaufen?`)) kaufe(it);
});

// ---------- Lootbox ----------
const RORD = ["legendary", "epic", "rare", "common"];
const KIND = {essenz: ["Essenz","✦"], seelen: ["Seelensteine","◆"], titel: ["Titel","👑"], skin: ["Skin","🎭"], deko: ["Deko","🏮"], echt: ["Echte Belohnung","🎁"]};
const WEEK_CAP = 5;
const weekStart = iso => { const [y, m, d] = iso.split("-").map(Number); const dt = new Date(y, m-1, d); return isoOf(new Date(y, m-1, d - (dt.getDay()+6)%7)); };
const titleName = n => n.replace(/^Titel:\s*/, "");
function boxState(){
  const ex = state.extra; if (!ex) return {avail: 0, week: 0, cap: WEEK_CAP, full: 0};
  const byDay = {}; ex.log.forEach(r => (byDay[r.d] ||= []).push(r.a));
  const full = Object.entries(byDay).filter(([d, as]) => dailyFor(d, false).every(([, f]) => as.some(f))).length;
  const earned = ex.boxEarned + Math.floor(full / 5) + ibossWon().length + evBoxes() + D.buys.filter(x => x.id === "box").length;
  const avail = Math.max(0, earned - D.chests.length - D.boxes.length);
  const week = D.boxes.filter(b => b.d >= weekStart(todayIso)).length;
  return {avail, week, cap: WEEK_CAP, full};
}
function rarityOf(name){ if (SKINR[name]) return SKINR[name]; const x = D.loot.find(l => l.name === name) || D.boxes.find(b => b.name === name); return x ? x.rarity : "common"; }
function renderLoot(){
  const b = boxState();
  const full5 = 5 - (b.full % 5);
  $("#boxInfo").innerHTML = `${DINGDA.has("kiste") ? `<img class="kst" src="img/dinge/kiste.webp?b=1" alt="" decoding="async">` : ""}<b>${b.avail}</b> Lootboxen · diese Woche ${b.week}/${b.cap}<br><span>Neue: Level-Up, Abzeichen, Boss, je 5 volle Tagesquests (noch ${full5})</span>${(f => `<br><span class="flb">Fleiß: ${f.n} volle ${f.n === 1 ? "Tag" : "Tage"} in 14 Tagen${f.min ? `, mindestens eine Karte ${rarChip(f.min)}` : ""}${f.next ? `, ab ${f.next[0]} ${rarChip(f.next[1])}` : ""}</span>`)(boxFleiss(todayIso, fullDay))}`;
  $("#boxBtn").disabled = b.avail <= 0 || b.week >= b.cap;
  $("#boxBtn").textContent = b.week >= b.cap ? "Wochenlimit erreicht" : b.avail <= 0 ? "Keine Box" : "Lootbox öffnen";
  // v120: erst aufräumen, dann zeichnen. Eine Set-Rüstung trägt nur, wer sie im Inventar hat
  for (const [k] of SLOTS) if (D.equip[k] && !D.inv.skins.includes(D.equip[k])) D.equip[k] = "";
  if (RSET[D.equip.ruest] && !D.inv.skins.includes(RSET[D.equip.ruest])) D.equip.ruest = "";
  // Charakter: 3D-Bild je Zeitalter, sonst (ohne Netz oder mit altem Reittier) die Zeichnung
  const ex = state.extra, L = ex ? ex.level : 1, z = ratZeit(), altesTier = !!MOUNTS[D.equip.mount], held = altesTier ? "" : heldSzene(z, D.equip);
  const altPet = PETS[D.equip.pet] && D.equip.zpet !== "0" ? `<button type="button" class="pet${PETS[D.equip.pet].fly ? " fly" : ""}" aria-label="${PETS[D.equip.pet].n} streicheln">${petSvg(D.equip.pet)}</button>` : "", bild = (held || drawChar(L, D.equip)) + altPet, box = $("#chrBox");
  if (box.dataset.b !== bild) { box.dataset.b = bild; box.innerHTML = bild; box.style.setProperty("--zl", (ZEIT[(i => i >= RKAUF ? i - RKAUF : i)(Math.max(0, ruestAn(z, D.equip)))] || {licht: "#e0b03a"}).licht); box.classList.toggle("d3", !!held); }
  const hb = $("#chrBox .h3-k img"); if (hb) hb.onerror = () => { box.classList.remove("d3"); box.innerHTML = drawChar(L, {...D.equip, mount: ""}) + altPet; };
  const rank = RANKS[Math.min(5, Math.floor(L / 10))], name = n => n.replace(/^[^:]*:\s*/, "");
  $("#chrName").innerHTML = `<div class="nm">Ramsis</div><div class="tl">${esc(D.activeTitle || "")}</div><div class="rk">${rank} · Level ${L}${alltag.klasse() ? ` · <b class="kl">${alltag.klasse()}</b>` : ""}</div>${alltag.attrHtml()}`; $("#skills").innerHTML = alltag.skillHtml();
  $("#chrInfo").textContent = held ? RUEST[ruestAn(z, D.equip)] : armorOf(L).n;
  // Ausrüstungsplätze: antippen öffnet das passende Fach im Inventar
  const platz = (k, l, v, ic, tab) => `<button type="button" class="gslot${v ? " on" : ""}" data-fach="${tab}"><span class="gi">${ic}</span><span class="k">${l}</span><span class="v">${esc(v || "leer")}</span></button>`, tier = k => { const it = ware(D.equip[k]); return it ? [it.n, artOf(it)] : ["", fachBild(k === "pet" ? "pets" : "mounts")]; };
  $("#gear").innerHTML = SLOTS.map(([k, l]) => platz(k, l, D.equip[k] ? name(D.equip[k]) : "", ding(D.equip[k] || {umhang: "Umhang: Standard", waffe: "Waffe: Standard", aura: "Aura: Standard"}[k]), "ruest")).join("") + [["pet", "Begleiter", "pets"], ["mount", "Reittier", "mounts"]].map(([k, l, tab]) => { const [n, ic] = tier(k); return platz(k, l, n, ic, tab); }).join("") + zeigSchalter(z, D.equip) + ruestkammer(z, D.equip, D.inv.skins);
  renderInv();
  renderShop();
  const used = D.inv.rewards.filter(r => r.used).length; $("#vaultInfo").innerHTML = `${muenze("essenz", D.inv.essenz)} <small>Essenz</small> ${muenze("seele", D.inv.seelen)} <small>Seelensteine</small>`; $("#boxInfo").title = `${D.boxes.length} Boxen geöffnet${used ? `, ${used} Belohnungen eingelöst` : ""}`;
  if (!$("#lootEdit").contains(document.activeElement)) {
    $("#lootRows").innerHTML = D.loot.map((x, i) => `<div class="lrow" data-i="${i}"><input class="in" data-f="name" value="${esc(x.name)}" aria-label="Belohnung"><select class="in" data-f="rarity" aria-label="Seltenheit">${Object.entries(RAR).filter(([k]) => RORD.includes(k)).map(([k, v]) => `<option value="${k}"${x.rarity === k ? " selected" : ""}>${v}</option>`).join("")}</select><select class="in kd" data-f="kind" aria-label="Art">${Object.entries(KIND).map(([k, v]) => `<option value="${k}"${x.kind === k ? " selected" : ""}>${v[0]}</option>`).join("")}</select><input class="in am" data-f="amount" type="number" min="0" step="1" value="${x.amount}" aria-label="Menge"><button class="x" data-ldel="${i}" aria-label="Entfernen">✕</button></div>`).join("");
  }
}
// ---------- Inventar mit Fächern ----------
let invTab = "pets";
const FACH = [["pets", "🐾", "Begleiter", "tiere/drachenkind_s"], ["mounts", "🐎", "Reittiere", "tiere/echse_s"], ["ruest", "⚔️", "Rüstung", "dinge/dolche"], ["deko", "🏮", "Deko", "dinge/laterne"], ["gewinne", "🎁", "Gewinne", "dinge/geschenk"]], fachBild = k => { const f = FACH.find(x => x[0] === k), n = f[3].split("/")[1]; return (n.endsWith("_s") ? tierFertig({b: n.slice(0, -2)}) : DINGDA.has(n)) ? `<img src="img/${f[3]}.webp?b=4" alt="" decoding="async">` : f[1]; };
const SLOTBILD = {umhang: "umhang", waffe: "klinge", aura: "aura"}, DINGDA = new Set(["aura", "schattenfeuer", "dk_schattenfeuer", "splitter", "dk_splitter", "nachtbaum", "dk_nachtbaum", "klingenwaechter", "dk_klingenwaechter", "portal", "dk_portal", "banner", "beet", "brettspiel", "dk_banner", "dk_beet", "dk_drachenstatue", "dk_duftbrunnen", "dk_feuerschale", "dk_kirschbaum", "dk_kristalle", "dk_laterne", "dk_lichterkette", "dk_mondlampen", "dk_rosenbogen", "dk_runenstein", "dk_schneemann", "dk_spieltisch", "dk_statue", "dk_wasserfall", "dk_wegweiser", "dk_totem", "dk_tor", "dk_trommeln", "dk_steinkreis", "dk_fellgestell", "dk_fahnen", "dk_rosentor", "dk_ritter", "dk_zelt", "dk_katapult", "fahnen", "rosentor", "ritter", "zelt", "katapult", "dk_uhr", "dk_kessel", "dk_waechter", "dk_luftschiff", "dk_lok", "uhr", "kessel", "waechter", "luftschiff", "lok", "dk_palme", "dk_automat", "dk_robohund", "dk_holowal", "dk_taxi", "palme", "automat", "robohund", "holowal", "taxi", "totem", "tor", "trommeln", "steinkreis", "fellgestell", "dolche", "drachenstatue", "duftbrunnen", "essen", "essenz", "feuerschale", "film", "geschenk", "joker", "karten", "kirschbaum", "kiste", "klinge", "kristalle", "krone", "laterne", "lichterkette", "mondlampen", "obsidian", "parfum", "rosenbogen", "runenstein", "schlaf", "schneemann", "seele", "spiel", "spieltisch", "statue", "umhang", "wasserfall", "wegweiser"]); // gerenderte Gegenstände in img/dinge
const DINGWORT = [[/^Deko: Totem/, "totem"], [/^Deko: Stoßzahn/, "tor"], [/^Deko: Kriegstrommeln/, "trommeln"], [/^Deko: Steinkreis/, "steinkreis"], [/^Deko: Fellgestell/, "fellgestell"], [/^Deko: Wappenfahnen/, "fahnen"], [/^Deko: Rosentor/, "rosentor"], [/^Deko: Ritterstatue/, "ritter"], [/^Deko: Turnierzelt/, "zelt"], [/^Deko: Katapult/, "katapult"], [/^Deko: Uhrensäule/, "uhr"], [/^Deko: Dampfkessel/, "kessel"], [/^Deko: Blechwächter/, "waechter"], [/^Deko: Luftschiff/, "luftschiff"], [/^Deko: Dampflok/, "lok"], [/^Deko: Neonpalme/, "palme"], [/^Deko: Spielautomat/, "automat"], [/^Deko: Roboterhund/, "robohund"], [/^Deko: Hologramm-Wal/, "holowal"], [/^Deko: Schwebetaxi/, "taxi"], [/^Deko: Schattenfeuer/, "schattenfeuer"], [/^Deko: Obsidiansplitter/, "splitter"], [/^Deko: Nachtbaum/, "nachtbaum"], [/^Deko: Klingenwächter/, "klingenwaechter"], [/^Deko: Schattenportal/, "portal"], [/^Deko: Laterne/, "laterne"], [/^Deko: Blumenbeet/, "beet"], [/^Deko: Banner/, "banner"], [/^Deko: Kirschbaum/, "kirschbaum"], [/^Deko: .*Statue/, "statue"], [/dolch/i, "dolche"], [/Rathaus|Obsidian/, "obsidian"], [/^Titel/, "krone"], [/^Essenz/, "essenz"], [/^Seelenstein/, "seele"], [/^Joker/, "joker"], [/Lootbox/, "kiste"], [/Brettspiel/i, "brettspiel"], [/Film|Serie|Kino/i, "film"], [/Gam|Zock/i, "spiel"], [/Cardistry|Karten/i, "karten"], [/Parfum|Duft/i, "parfum"], [/essen|koch|Snack/i, "essen"], [/schlaf/i, "schlaf"]];
function ding(n){ // Bild zu einem Gegenstand, eingefärbt nach Skin; ohne Bild ein Zeichen
  if (ruestNr(n)) return `<span class="dg dgr"><img src="img/held/${RK[+ruestNr(n)]}_t.webp?b=8" alt="" loading="lazy" decoding="async"></span>`; // v120: eine Set-Rüstung zeigt sich selbst
  const si = skinInfo(n), w = DINGWORT.find(([r]) => r.test(n)), k = w ? w[1] : SLOTBILD[si.slot] || "geschenk", farbe = SLOTBILD[si.slot] && si.c && !/Standard/.test(n);
  if (DINGDA.has(k)) return `<span class="dg${si.slot === "umhang" ? " st" : si.slot === "aura" ? " au" : ""}"${farbe ? ` style="--dc:${si.slot === "waffe" ? si.glow || si.c : si.c};--dm:url(img/dinge/${k}_m.webp?b=1)"` : ""}><img src="img/dinge/${k}.webp?b=1" alt="" loading="lazy" decoding="async"></span>`;
  return si.slot === "waffe" ? "🗡️" : si.slot === "aura" ? "🔥" : si.slot === "umhang" ? "🧥" : /^Deko/.test(n) ? "🏮" : /Skin/.test(n) ? "🎭" : /^Titel/.test(n) ? "👑" : "🎁";
}
const muenze = (k, n) => DINGDA.has(k) ? `<img class="mz" src="img/dinge/${k}.webp?b=1" alt="" decoding="async">${n}` : `${k === "essenz" ? "✦" : "◆"} ${n}`; // kleine Währungsbilder
// Inhalt eines Fachs: was du hast (eigen), was es noch gibt (fehlt) und der Hinweis darunter
function fachInhalt(tab){
  const name = n => n.replace(/^[^:]*:\s*/, ""), dk = {}; D.inv.deko.forEach(n => dk[n] = (dk[n] || 0) + 1);
  const offen = D.inv.rewards.filter(r => !r.used); let h = "", f = "", note = "";
  if (tab === "pets" || tab === "mounts") {
    const kind = tab === "pets" ? "pet" : "mount", z = tierZeit(), da = D.inv.pets.map(ware).filter(x => x && x.kind === kind), hab = new Set(D.inv.pets);
    const eigen = da.map(it => `<button type="button" class="it tier3 ${tierVon(it.id) ? tierSelt(it) : "epic"}${D.equip[it.kind] === it.id ? " eq" : ""}" data-pet="${it.id}" aria-label="${esc(it.n)} ansehen"><span class="ic">${artOf(it)}</span><span class="nm">${esc(it.n)}</span>${tierVon(it.id) ? stPunkte(stufeT(it).s) : ""}</button>`).join("");
    // Sammelbuch: alles, was noch fehlt, als Umriss mit dem Weg dorthin
    const fehlt = [...TIERE, ...BESONDERE].filter(t => t.kind === kind && tierFertig(t) && !hab.has(t.id)), im = t => !t.ev && t.z <= z;
    h = (eigen || `<p class="pnote leer">Noch ${kind === "pet" ? "kein Begleiter" : "kein Reittier"}. ${kind === "pet" ? "Der erste wartet" : "Das erste wartet"} ${raum.an() ? "" : "unten "}im Shop.</p>`); f = (fehlt.length ? `<h4 class="sb">Sammelbuch <small>${da.filter(x => tierVon(x.id)).length} von ${[...TIERE, ...BESONDERE].filter(t => t.kind === kind && tierFertig(t)).length}</small></h4>` + fehlt.map(t => `<div class="it tier3 zu ${tierSelt(t)}${im(t) ? " shop" : ""}"${im(t) ? ` data-zeig="${t.id}" role="button" tabindex="0"` : ""}><span class="ic">${tierBild(t, im(t) ? "s" : "umriss")}</span><span class="nm">${im(t) ? esc(t.n) : "???"}</span><small>${im(t) ? `im Shop, ${t.p} ◆` : t.ev ? esc(t.von) : `ab Rathaus ${t.z * 3 + 1}`}</small></div>`).join("") : "");
    const P = paare(); note = `Antippen zum Ansehen und Anlegen. Deine Tiere steigen durch passende Taten auf.${raum.an() ? "" : " Umrisse zeigen, was es noch gibt und wie du es bekommst."}${P.length ? ` Begleiter und Reittier desselben Zeitalters sind ein Paar: Jedes volle Paar gibt ${PAAR} ◆. Bisher ${P.filter(p => p.voll).length} von ${P.length}.` : ""}`;
  } else if (tab === "ruest") {
    const ORD = ["ruest", "umhang", "waffe", "aura", "sonst"], ART = {ruest: "Rüstung", umhang: "Umhang", waffe: "Waffe", aura: "Aura", sonst: "Dorf"}, slot = n => skinInfo(n).slot, sort = (a, b) => ORD.indexOf(slot(a)) - ORD.indexOf(slot(b)) || a.localeCompare(b, "de"), kachel = n => `<span class="ic">${ding(n)}</span><span class="nm">${esc(name(n))}</span>`;
    h = [...D.inv.skins].sort(sort).map(n => { const eq = slot(n) === "ruest" ? D.equip.ruest === ruestNr(n) : slot(n) !== "sonst" ? D.equip[slot(n)] === n : D.equip.bskin === n; return `<button type="button" class="it tier3 ${rarityOf(n)}${eq ? " eq" : ""}" data-skin="${esc(n)}" aria-pressed="${eq}">${kachel(n)}<small>${ART[slot(n)]}</small></button>`; }).join("") || `<p class="pnote leer">Noch keine Skins. Es gibt sie im Shop, aus Lootboxen und später bei Events.</p>`;
    // Was es noch gibt: Shop und Lootbox
    const kauf = SHOP.filter(x => x.skin && !D.inv.skins.includes(x.skin)), box = D.loot.filter(x => x.kind === "skin" && !D.inv.skins.includes(x.name) && !kauf.some(k => k.skin === x.name)).map(x => x.name);
    const dku = Object.keys(DENKUMHANG).filter(a => !D.inv.skins.includes(DENKUMHANG[a])); // v118: die drei Umhänge der Denkmäler
    const sset = SET.filter(n => !D.inv.skins.includes(n)); // v120: was vom Samurai-Set noch fehlt
    if (kauf.length + box.length + dku.length + sset.length) f = `<h4 class="sb">Noch zu holen</h4>` + dku.map(a => `<div class="it tier3 zu">${kachel(DENKUMHANG[a])}<small>${DENKNAME[a]}: 12 von 12 Etappen</small></div>`).join("") + sset.map(n => `<div class="it tier3 zu">${kachel(n)}<small>Samurai-Set, Teil ${SET.indexOf(n) + 1} von ${SET.length}: vom Monatsboss</small></div>`).join("") + kauf.sort((x, y) => ORD.indexOf(slot(x.skin)) - ORD.indexOf(slot(y.skin)) || (x.z || 0) - (y.z || 0) || x.skin.localeCompare(y.skin, "de")).map(x => x.z > tierZeit() ? `<div class="it tier3 zu"><span class="ic um">${ding(x.skin)}</span><span class="nm">???</span><small>ab Rathaus ${x.z * 3 + 1}</small></div>` : `<div class="it tier3 zu shop" data-zeig="${x.id}" role="button" tabindex="0">${kachel(x.skin)}<small>im Shop, ${x.p} ◆</small></div>`).join("") + box.sort(sort).map(n => `<div class="it tier3 zu">${kachel(n)}<small>aus der Lootbox</small></div>`).join("");
    note = "Skins färben Umhang und Klinge deiner Rüstung, Auren leuchten um die Figur. Die Rüstung selbst kommt mit dem Zeitalter deines Rathauses, eine zweite je Zeitalter gibt es im Shop, die Samurai-Rüstung als viertes Teil des Sets vom Monatsboss.";
  } else if (tab === "deko") {
    h = Object.entries(dk).map(([n, c]) => `<button type="button" class="it ${rarityOf(n)}" data-deko="${esc(n)}"><span class="ic">${ding(n)}</span><span class="nm">${esc(name(n))}</span>${c > 1 ? `<span class="ct">${c}</span>` : ""}</button>`).join("") || `<p class="pnote leer">Noch keine Deko. Sie kostet Essenz und steht danach an den Wegen in deinem Dorf.</p>`;
    note = "Deko steht automatisch im Dorf. Antippen springt hin und zeigt dir, wo.";
  } else {
    const alt = D.inv.rewards.filter(r => r.used).slice(-6).reverse();
    h = offen.map(r => `<button type="button" class="it ${rarityOf(r.name)}" data-redeem="${esc(r.id)}"><span class="ic">${ding(r.name)}</span><span class="nm">${esc(r.name)}</span></button>`).join("") || `<p class="pnote leer">Gerade keine offenen Gewinne. Sie kommen aus Lootboxen.</p>`;
    if (alt.length) h += `<h4 class="sb">Zuletzt eingelöst</h4><p class="pnote leer">${alt.map(r => esc(r.name) + (r.usedOn ? ` (${deOf(r.usedOn).slice(0, 6)})` : "")).join(" · ")}</p>`;
    note = "Antippen, wenn du einen Gewinn einlöst.";
  }
  return {eigen: h, fehlt: f, note};
}
function renderInv(){
  const offen = D.inv.rewards.filter(r => !r.used), hat = k => D.inv.pets.map(ware).filter(x => x && x.kind === k), Z = {pets: hat("pet").length, mounts: hat("mount").length, ruest: D.inv.skins.length, deko: D.inv.deko.length, gewinne: offen.length};
  $("#invTabs").innerHTML = FACH.map(([k, , l]) => `<button type="button" role="tab" aria-selected="${invTab === k}" class="${invTab === k ? "on" : ""}" data-fach="${k}"><span>${fachBild(k)}</span>${l}<b>${Z[k] || ""}</b></button>`).join("");
  const {eigen, fehlt, note} = fachInhalt(invTab), h = eigen + (raum.an() ? fehlt ? `<p class="pnote leer"><button type="button" class="btn sm" data-rmgeh="held:buch">📖 Sammelbuch öffnen</button></p>` : "" : fehlt); // v140: Im neuen Layout ist das Sammelbuch eine eigene Seite
  const el = $("#invGrid"); if (el.dataset.b !== h) { el.dataset.b = h; el.innerHTML = h; } $("#invNote").textContent = note;
}
// v140 (Wunsch Ramsis, 31.12.2026): Das Sammelbuch als eigene Seite beim Helden, im neuen Layout. Begleiter, Reittiere, volle Paare, Rüstung und Deko, was fehlt als Umriss mit dem Weg dorthin
function buchHtml(){
  const alle = [...TIERE, ...BESONDERE].filter(tierFertig), z = tierZeit(), P = paare(), im = t => D.inv.pets.includes(t.id), dekoAlle = SHOP.filter(x => x.deko), dekoHat = dekoAlle.filter(x => D.inv.deko.includes(x.deko));
  const ohneLeer = h => h.includes("pnote leer") ? "" : h;
  const teil = (n, ist, von, innen) => `<section class="sbt"><h3>${n} <small>${ist} von ${von}</small></h3><div class="bar"><i style="width:${von ? Math.round(ist / von * 100) : 0}%"></i></div><div class="sbgrid">${innen}</div></section>`;
  const tiere = (n, tab, kind) => { const L = alle.filter(t => t.kind === kind), I = fachInhalt(tab); return teil(n, L.filter(im).length, L.length, ohneLeer(I.eigen) + I.fehlt.replace(/<h4 class="sb">.*?<\/h4>/, "")); };
  const R = fachInhalt("ruest"), rN = D.inv.skins.length, rF = (R.fehlt.match(/class="it /g) || []).length, wann = t => !im(t) && t.z > z;
  const deko = dekoAlle.map(x => { const da = dekoHat.includes(x), sp = !da && x.z > z; return `<div class="it tier3${da ? "" : " zu"}"><span class="ic${sp ? " um" : ""}">${ding(x.deko)}</span><span class="nm">${sp ? "???" : esc(x.n)}</span><small>${da ? "steht im Dorf" : sp ? `ab Rathaus ${x.z * 3 + 1}` : `im Shop, ${x.p} ✦`}</small></div>`; }).join("");
  return tiere("Begleiter", "pets", "pet") + tiere("Reittiere", "mounts", "mount")
    + `<section class="sbt"><h3>Volle Paare <small>${P.filter(p => p.voll).length} von ${P.length}</small></h3><p class="pnote">Begleiter und Reittier desselben Zeitalters sind ein Paar. Jedes volle Paar gibt ${PAAR} ◆.</p><ul class="sbp">${P.map(p => `<li class="${p.voll ? "voll" : ""}"><i>${p.voll ? "✓" : p.L.filter(im).length + "/" + p.L.length}</i><span>${p.L.map(t => wann(t) ? "???" : esc(t.n)).join(" + ")}</span></li>`).join("")}</ul></section>`
    + teil("Rüstung, Umhänge und mehr", rN, rN + rF, ohneLeer(R.eigen) + R.fehlt.replace(/<h4 class="sb">.*?<\/h4>/, "")) + teil("Deko fürs Dorf", dekoHat.length, dekoAlle.length, deko);
}
document.addEventListener("click", e => { const t = e.target.closest("[data-zeig]"); if (!t || !t.dataset.zeig.includes(":")) return; const [k, v] = t.dataset.zeig.split(":"); D.equip[k] = v; save(null); });
document.addEventListener("click", e => { const t = e.target.closest("[data-ruest]"); if (!t || t.disabled) return; D.equip.ruest = t.dataset.ruest; save(t.dataset.ruest === "" ? "Rüstung: immer die neueste" : "Angelegt: " + RUEST[+t.dataset.ruest]); });
document.addEventListener("click", e => { const t = e.target.closest("[data-fach]"); if (!t) return; invTab = t.dataset.fach; renderInv(); if (t.classList.contains("gslot")) $("#invTabs").scrollIntoView({behavior: "smooth", block: "start"}); else $(`#invTabs [data-fach="${invTab}"]`).focus({preventScroll: true}); });
const invKlick = e => {
  const t = e.target.closest(".it"); if (!t) return;
  if (t.dataset.zeig) { if (tierVon(t.dataset.zeig)) { zeigeTier(t.dataset.zeig); return; } const k = $(`#shop [data-buy="${t.dataset.zeig}"]`); if (k) { k.scrollIntoView({behavior: "smooth", block: "center"}); k.classList.add("ziel"); setTimeout(() => k.classList.remove("ziel"), 1600); } return; }
  if (t.dataset.skin) {
    const si = skinInfo(t.dataset.skin);
    if (si.slot === "ruest") { const nr = ruestNr(si.name); D.equip.ruest = D.equip.ruest === nr ? "" : nr; save(D.equip.ruest ? "Angelegt: " + RUEST[+nr] : "Rüstung: immer die neueste"); return; }
    if (si.slot === "sonst") {
      if (!/^Gebäude-Skin/.test(t.dataset.skin)) { toast("Dieser Skin kommt mit dem Feinschliff."); return; }
      D.equip.bskin = D.equip.bskin === t.dataset.skin ? "" : t.dataset.skin;
      save(D.equip.bskin ? "Im Dorf angewendet: " + t.dataset.skin.replace(/^[^:]*:\s*/, "") : "Gebäude-Skin abgelegt"); return;
    }
    D.equip[si.slot] = D.equip[si.slot] === si.name ? "" : si.name;
    save(D.equip[si.slot] ? "Angelegt: " + si.name : "Abgelegt");
  } else if (t.dataset.pet) {
    const it = ware(t.dataset.pet); if (!it) return; if (tierVon(it.id) && tierFertig(it)) { zeigeTier(it.id); return; }
    D.equip[it.kind] = D.equip[it.kind] === it.id ? "" : it.id;
    save(D.equip[it.kind] ? `${it.kind === "pet" ? "Begleitet dich jetzt" : "Aufgesessen"}: ${it.n}` : "Abgelegt");
  } else if (t.dataset.redeem) {
    const r = D.inv.rewards.find(x => x.id === t.dataset.redeem);
    if (r && confirm(`„${r.name}“ jetzt einlösen?`)) { r.used = true; r.usedOn = todayIso; save("Eingelöst: " + r.name); }
  } else if (t.dataset.deko) { if (!zeigeImDorf(`[data-dk="${CSS.escape(t.dataset.deko)}"]`)) toast("Im Dorf ist gerade kein Platz mehr frei dafür."); }
};
$("#invGrid").addEventListener("click", invKlick);
$("#lootRows").addEventListener("change", e => {
  const row = e.target.closest(".lrow"), f = e.target.dataset.f; if (!row || !f) return;
  const x = D.loot[+row.dataset.i]; x[f] = f === "amount" ? (parseFloat(e.target.value) || 0) : e.target.value;
  e.target.blur(); save("Lootbox-Inhalt gespeichert");
});
$("#lootRows").addEventListener("click", e => {
  const i = e.target.dataset.ldel; if (i === undefined) return;
  if (confirm(`„${D.loot[+i].name}“ aus den Lootboxen entfernen?`)) { D.loot.splice(+i, 1); save("Entfernt"); }
});
$("#lootAdd").onclick = () => { D.loot.push({id: uid(), name: "Neue Belohnung", rarity: "rare", kind: "echt", amount: 1}); save(); };

function rollRarity(){ const x = Math.random() * 100; return x < 3 ? "legendary" : x < 15 ? "epic" : x < 40 ? "rare" : "common"; }
function pickFrom(rar, used){
  const owned = new Set(D.inv.titles);
  for (let k = RORD.indexOf(rar); k < RORD.length; k++) {
    const pool = D.loot.filter(x => x.rarity === RORD[k] && !used.has(x.name) && !(x.kind === "titel" && owned.has(titleName(x.name))));
    if (pool.length) return pool[Math.floor(Math.random() * pool.length)];
  }
  return D.loot.find(x => !used.has(x.name)) || D.loot[0];
}
function drawCards(){
  let since = 0; for (let i = D.boxes.length - 1; i >= 0 && !["epic","legendary"].includes(D.boxes[i].rarity); i--) since++;
  const rs = [rollRarity(), rollRarity(), rollRarity()], fl = boxFleiss(todayIso, fullDay).min; // Fleiß sichert eine Mindest-Seltenheit
  if (fl && !rs.some(r => RORD.indexOf(r) <= RORD.indexOf(fl))) rs[Math.floor(Math.random() * 3)] = fl;
  const pity = since >= 9 && !rs.some(r => r === "epic" || r === "legendary");
  if (pity) rs[Math.floor(Math.random() * 3)] = Math.random() < 0.2 ? "legendary" : "epic";
  const used = new Set();
  return rs.map(r => { const x = pickFrom(r, used); used.add(x.name); return x; });
}
let deal = null, flipping = false;
$("#boxBtn").onclick = () => {
  const b = boxState(); if (b.avail <= 0 || b.week >= b.cap || !D.loot.length) return;
  deal = drawCards();
  const best = RORD.find(r => deal.some(x => x.rarity === r));
  $("#loot").style.setProperty("--glow", RCOL[best === "common" ? "rare" : best]);
  $("#chest").className = ""; $("#chest").hidden = false;
  $("#cards").innerHTML = ""; $("#lootNote").textContent = "";
  $("#loot").classList.add("on");
};
const openChest = () => {
  const ch = $("#chest"); if (!deal || ch.classList.contains("charge") || ch.classList.contains("open")) return;
  ch.classList.add("charge"); ton("truhe");
  try { navigator.vibrate && navigator.vibrate([20, 60, 20, 60, 20]); } catch(e) {}
  setTimeout(() => {
    ch.classList.remove("charge"); ch.classList.add("open");
    const f = $("#lflash"); f.classList.remove("on"); void f.offsetWidth; f.classList.add("on");
    try { navigator.vibrate && navigator.vibrate(80); } catch(e) {}
  }, 1100);
  setTimeout(() => {
    ch.hidden = true; flipping = true;
    $("#cards").innerHTML = deal.map((x, i) => `<div class="card ${x.rarity}" data-i="${i}" role="button" tabindex="0" style="--rc:${RCOL[x.rarity]};animation-delay:${i * .15}s"><div class="ci"><div class="bk"><b>?</b></div><div class="fc"><div class="r">${RAR[x.rarity]}</div><div class="ic">${ding(x.name)}</div><div class="n">${esc(x.name)}</div><div class="k">${KIND[x.kind] ? KIND[x.kind][0] : ""}</div></div></div></div>`).join("");
    $("#lootNote").textContent = "";
    deal.forEach((x, i) => setTimeout(() => {
      const c = document.querySelector(`#cards .card[data-i="${i}"]`); if (c) c.classList.add("flip");
      if (x.rarity === "legendary" || x.rarity === "epic") { const f = $("#lflash"); $("#loot").style.setProperty("--glow", RCOL[x.rarity]); f.classList.remove("on"); void f.offsetWidth; f.classList.add("on"); try { navigator.vibrate && navigator.vibrate(x.rarity === "legendary" ? [60, 40, 120] : 50); } catch(e) {} }
      if (i === deal.length - 1) setTimeout(() => { flipping = false; $("#lootNote").textContent = "Wähle eine Karte."; }, 500);
    }, 900 + i * 650));
  }, 1500);
};
$("#chest").addEventListener("click", openChest);
$("#chest").addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openChest(); } });
$("#cards").addEventListener("click", e => {
  const c = e.target.closest(".card"); if (!c || !deal || flipping) return;
  const x = deal[+c.dataset.i]; deal = null;
  document.querySelectorAll("#cards .card").forEach(el => el.classList.add(el === c ? "pick" : "gone"));
  $("#lootNote").textContent = "Erhalten: " + x.name;
  setTimeout(() => { $("#loot").classList.remove("on"); claim(x); }, 1100);
});
function claim(x){
  const e = {id: uid(), d: todayIso, name: x.name, rarity: x.rarity, kind: x.kind, amount: x.amount};
  let note = x.name;
  if (x.kind === "essenz") addEssenz(Number(x.amount) || 0);
  else if (x.kind === "seelen") D.inv.seelen += Number(x.amount) || 0;
  else if (x.kind === "gold") e.gold = Number(x.amount) || 0;
  else if (x.kind === "titel") { const t = titleName(x.name); if (D.inv.titles.includes(t)) { D.inv.seelen += 2; note = `${t} (doppelt, +2 Seelensteine)`; } else D.inv.titles.push(t); }
  else if (x.kind === "skin") { if (D.inv.skins.includes(x.name)) { D.inv.seelen += 1; note += " (doppelt, +1 Seelenstein)"; } else D.inv.skins.push(x.name); }
  else if (x.kind === "deko") D.inv.deko.push(x.name);
  else D.inv.rewards.push({id: uid(), name: x.name, d: todayIso, used: false});
  D.boxes.push(e);
  save(null);
  if (x.rarity === "epic" || x.rarity === "legendary") { celeQ.push([RAR[x.rarity], note, x.rarity === "legendary"]); if (!$("#cele").classList.contains("on")) nextCele(); }
  else fly(note, x.kind === "gold");
}



// ---------- Regisseur: Zielbereiche und Balance ----------
const AREAS = {
  koerper: ["Körper", "💪", 6, a => /^(Krafttraining|Ausdauertraining|Sport gemacht|Dehnen|Beckenboden|Ernährungsgewohnheit|Treppe)/.test(a)],
  studium: ["Studium", "📚", 10, a => /^(Lernblock|Probefragen|Schritt Auslandssemester|Neue Strategie|Vorlesung besucht)/.test(a)],
  auftritt: ["Auftreten", "🎤", 4, a => /^(Vortrag|Position|Mundart|Energizer)/.test(a)],
  diszi: ["Disziplin", "🥋", 8, a => /^(Tagesplanung|Tagesabschluss|Pünktlich|Tag ohne Nägelkauen|Tagesabschnitt ohne|Kau-Impuls|Scroll-Impuls|Recovery-Quest|Abendroutine|Wochenrückblick)/.test(a)],
  finanz: ["Finanzen", "🪙", 10, null],
  frei: ["Freizeit", "🎲", 6, a => /^(Podcast|Parfum|Cardistry|KI- oder|Marvel|Mentalist|Neues Brett)/.test(a)]
};
const BOSS_AREA = {Parfum: "frei", Cardistry: "frei", KI: "frei", Marvel: "frei", Mentalist: "frei", Mentalism: "frei", Brettspiel: "frei", Energizer: "auftritt", Gewicht: "koerper"};
const AREA_OF = {"Körper": "koerper", "Studium": "studium", "Auftreten": "auftritt", "Disziplin": "diszi", "Finanzen": "finanz", "Freizeit": "frei"};
const profActive = () => (D.profile || []).filter(p => p.thema && !/geparkt/i.test(p.status || ""));
const typeArea = () => Object.fromEntries(profActive().filter(p => p.type).map(p => [p.type, AREA_OF[p.bereich] || "frei"]));
// Serien und Filme sind Gewinne aus der Lootbox, keine Gegner (Entscheidung Ramsis 26.12.2026): Schauen soll Belohnung bleiben und nicht zur Aufgabe werden
const istGewinn = b => !!b && (/^(Marvel|Mentalist|Anime|Film|Filme|Serie|Serien|Kino)$/i.test(b.type || "") || /(Film|Folge|Serie|Staffel)[^,.]*(geschaut|gesehen)/i.test(b.act || ""));
function bossPool(){
  const pr = profActive().filter(p => p.boss).map(p => ({name: p.boss, ic: p.ic || "⚔️", type: p.type || p.thema, act: p.act || "", skill: p.skill || "Geist", xp: Number(p.xp) || 10, hp: p.type === "Gewicht" ? 4 : (Number(p.prio) === 1 ? 6 : Number(p.prio) === 3 ? 4 : 5), kind: p.type === "Gewicht" ? "gewicht" : "log", area: AREA_OF[p.bereich] || "frei"})).filter(b => !istGewinn(b));
  return pr.length ? pr : IB_POOL.filter(b => !istGewinn(b));
}
const gewinnBosse = () => [...new Set([...profActive().filter(p => p.boss).map(p => ({type: p.type || p.thema, act: p.act || "", thema: p.thema})), ...IB_POOL].filter(istGewinn).map(b => b.thema || b.type))];
function curBoss(){ const b = D.ibosses.find(x => x.month === todayIso.slice(0, 7)); return b ? {...b, area: b.area || typeArea()[b.type] || BOSS_AREA[b.type] || "frei"} : null; }
function areaBalance(){
  const from = addDays(todayIso, -13), out = {};
  const log = state.extra ? state.extra.log.filter(x => x.d >= from && x.d <= todayIso) : [];
  for (const [k, [name, ic, goal, f]] of Object.entries(AREAS)) {
    let v;
    if (k === "finanz") v = (state.extra ? state.extra.days.filter(x => x.d >= from && x.kons).length : 0) + log.filter(x => x.a.startsWith("Impulskauf")).reduce((s, x) => s + x.qty, 0);
    else { const ta = typeArea(); v = log.filter(x => f(x.a) || ta[x.type] === k || BOSS_AREA[x.type] === k).reduce((s, x) => s + Math.min(x.qty, 3), 0); }
    out[k] = {name, ic, v, goal, pct: Math.min(100, Math.round(v / goal * 100))};
  }
  return out;
}

// ---------- Events ----------
// Kalender-Events plus dynamische (Comeback, Momentum). Belohnung: Essenz, Lootbox, Titel.
// Aktionen eines Tages, einmal je Berechnung nach Tagen sortiert (sonst sucht der Fleißpfad im Dezember 365-mal das ganze Log ab)
let namenC = {}; function namenAm(d) { const L = state.extra ? state.extra.log : null; if (!L) return []; if (namenC.L !== L || namenC.n !== L.length) { const T = {}; L.forEach(x => (T[x.d] = T[x.d] || []).push(x.a)); namenC = {L, n: L.length, T}; } return namenC.T[d] || []; }
function fullDay(d) { const as = namenAm(d); return dailyFor(d, false).every(([, f]) => as.some(f)); }
const countIn = (re, a, b) => (state.extra ? state.extra.log : []).filter(x => x.d >= a && x.d <= b && re.test(x.a)).reduce((s, x) => s + x.qty, 0);
const EV0 = "2026-12"; // ab diesem Monat bleiben verdiente Belohnungen der Kalender-Events abholbar
function eventList(){
  const ev = [], y = todayIso.slice(0, 4), m = todayIso.slice(0, 7);
  // v116 (Ramsis 29.12.2026): Verdientes verfällt nicht. Abgelaufene Kalender-Events bleiben ab EV0 in der Liste, gezeigt wird davon nur, was verdient und noch nicht abgeholt ist (vorher 7 Tage)
  const calEv = (y, m) => {
  const ev = [], lastDay = addDays(addDays(m + "-01", 32).slice(0, 7) + "-01", -1);
  ev.push({id: "winter" + y, ic: "🎄", name: "Winterfest", from: y + "-12-24", to: y + "-12-26", area: "diszi",
    desc: "An 2 der 3 Feiertage die Tagesquest komplett schaffen.", need: 2, have: (a, b) => { let n = 0; for (let d = a; d <= b; d = addDays(d, 1)) if (d <= todayIso && fullDay(d)) n++; return n; }, reward: {box: 1, essenz: 100, extra: "s:schneemann"}});
  ev.push({id: "wende" + y, ic: "🎆", name: "Jahreswende", from: y + "-12-29", to: (+y + 1) + "-01-01", area: "diszi",
    desc: "Jahresziele fürs neue Jahr festlegen und eintragen („Jahresziele festgelegt“).", need: 1, have: (a, b) => Math.max(countIn(/^Jahresziele festgelegt/, a, b), ((D.yg[+y + 1] || {}).goals || []).length ? 1 : 0), reward: {box: 1, title: "Visionär", extra: "s:lichterkette"}, act: "Jahresziele festgelegt"});
  ev.push({id: "finale" + m, ic: "💰", name: "Monatsfinale", from: addDays(lastDay, -2), to: lastDay, area: "finanz",
    desc: "Die letzten 3 Tage des Monats ohne Ausgabe.", need: 3, have: (a, b) => state.extra.days.filter(x => x.d >= a && x.d <= b && x.kons).length, reward: {essenz: 150}});
  return ev; };
  const ids = new Set(), alt = [];
  for (let mm = addDays(m + "-01", -1).slice(0, 7); mm >= EV0; mm = addDays(mm + "-01", -1).slice(0, 7)) alt.unshift(...calEv(mm.slice(0, 4), mm));
  [...alt, ...calEv(y, m)].forEach(e => { if (!ids.has(e.id)) { ids.add(e.id); ev.push(e); } });
  // Comeback: 7 Tage kein Training, startet automatisch und läuft 4 Tage
  const lastTrain = (state.extra ? state.extra.log : []).filter(x => /^(Krafttraining|Ausdauertraining|Sport gemacht)/.test(x.a)).map(x => x.d).sort().pop();
  const cbId = "comeback" + (lastTrain || "x");
  if (D.evDyn[cbId] || (lastTrain && lastTrain <= addDays(todayIso, -7))) {
    if (!D.evDyn[cbId] && loaded && serverSeen) { D.evDyn[cbId] = {from: todayIso, to: addDays(todayIso, 3)}; dqDirty = true; }
    const w = D.evDyn[cbId] || {from: todayIso, to: addDays(todayIso, 3)};
    ev.push({id: cbId, ic: "⚔️", name: "Rückkehr des Kriegers", from: w.from, to: w.to, area: "koerper",
      desc: "Eine Woche ohne Training. Ein einziges Training (auch 10 Minuten) bringt dich zurück.", need: 1, have: (a, b) => countIn(/^(Krafttraining|Ausdauertraining|Sport gemacht)/, a, b), reward: {box: 1}});
  }
  // Momentum: 3 volle Tage in Folge
  let streak = 0; for (let d = todayIso; fullDay(d); d = addDays(d, -1)) streak++;
  if (streak >= 3) ev.push({id: "momentum" + addDays(todayIso, -(streak - 1)), ic: "🔥", name: "Momentum", from: addDays(todayIso, -(streak - 1)), to: todayIso, area: "diszi",
    desc: `${streak} Tage in Folge alle Tagesquests. Bei 3 Tagen Essenz, bei 7 Tagen eine Lootbox.`, need: 3, have: () => streak, reward: streak >= 7 ? {essenz: 100, box: 1} : {essenz: 50}});
  return ev.map(e => ({...e, active: e.from <= todayIso && todayIso <= e.to, past: e.to < todayIso, n: Math.min(e.need, e.have(e.from, e.to)), claimed: !!D.evClaim[e.id]}));
}
const evBoxes = () => Object.values(D.evClaim).reduce((s, c) => s + (c.box || 0), 0);
function renderEvents(){
  if (loaded && serverSeen && D.evClaim.winter2026 && !D.inv.extras.includes("s:schneemann") && !(D.ui.truhe || {})[2026]) { D.inv.extras.push("s:schneemann"); dqDirty = true; } // Winterfest 2026 wurde schon vor v106 abgeholt
  const ev = eventList(), act = ev.filter(e => e.active || (!e.claimed && e.past && e.n >= e.need)), next = ev.filter(e => e.from > todayIso).sort((a, b) => a.from < b.from ? -1 : 1)[0];
  $("#evList").innerHTML = dorfui.saisonKarte() + dorfui.mondKarte() + act.map(e => {
    const done = e.n >= e.need;
    const rw = [e.reward.box ? `${e.reward.box} Lootbox` : "", e.reward.essenz ? `${e.reward.essenz} ✦ Essenz` : "", e.reward.title ? `Titel „${e.reward.title}“` : "", e.reward.extra ? `${extraVon(e.reward.extra).n} fürs Dorf` : ""].filter(Boolean).join(", ");
    return `<div class="evc${done ? " done" : ""}"><div class="ei">${e.ic}</div><div><b>${esc(e.name)}</b> <small>${e.active ? dorfui.bisText(e.to) : "beendet am " + deOf(e.to).slice(0, 6)} · ${esc(AREAS[e.area][0])}</small><p>${esc(e.desc)}</p><div class="bar"><i style="width:${Math.min(100, e.n / e.need * 100)}%"></i></div><small>${e.n}/${e.need} · Belohnung: ${rw}</small><div class="eb">${e.claimed ? `<small style="color:var(--ok)">Belohnung abgeholt</small>` : done ? `<button class="btn sm main" data-evclaim="${esc(e.id)}">Belohnung abholen</button>` : e.act ? `<button class="btn sm" data-evact="${esc(e.act)}">${esc(e.act)}</button>` : ""}</div></div></div>`;
  }).join("") + (act.length || dorfui.mondEvent().jetzt || dorfui.saisonJetzt() ? "" : `<p class="pnote">Gerade läuft kein anderes Event.</p>`);
  $("#fleissK").innerHTML = dorfui.fleissKarte();
  if (!$("#road").contains(document.activeElement)) { $("#road").innerHTML = dorfui.fahrplanHtml(); $("#roadInfo").textContent = new Date(todayIso + "T12:00:00").toLocaleDateString("de-DE", {month: "long", year: "numeric"}); }
  $("#evNext").textContent = next ? `Nächstes Event: ${next.ic} ${next.name} ab ${deOf(next.from)}` : "";
  // Interessen und Ziele
  const P = D.profile || [];
  $("#profil").innerHTML = P.length ? Object.keys(AREA_OF).map(bk => { const rows = P.filter(p => p.bereich === bk); if (!rows.length) return ""; return `<div class="pg"><b>${esc(AREAS[AREA_OF[bk]][1])} ${esc(bk)}</b>${rows.map(p => `<span class="pc${/geparkt/i.test(p.status || "") ? " park" : ""}" title="${esc(p.note || "")}">${"★".repeat(Math.max(1, 4 - (Number(p.prio) || 2)))} ${esc(p.thema)}${p.boss ? ` <small>${esc(p.ic || "")}</small>` : ""}</span>`).join("")}</div>`; }).join("") : `<p class="pnote">Kommt mit dem nächsten Abgleich.</p>`;
  $("#profilN").textContent = P.length ? `${profActive().length} aktiv` : "";
  // Zielbalance
  const bal = areaBalance(), boss = curBoss(), wq = D.wq[weekStart(todayIso)];
  $("#balance").innerHTML = Object.entries(bal).map(([k, b]) => `<div class="bl" title="${b.v} von ${b.goal}"><span>${b.ic} ${esc(b.name)}</span><div class="bar"><i style="width:${Math.max(3, b.pct)}%;${b.pct < 34 ? "background:var(--red);box-shadow:none" : ""}"></i></div><small>${[boss && boss.area === k ? "Monatsboss" : "", wq && wq.area === k ? "Zusatzquest" : "", ev.some(e => e.active && e.area === k) ? "Event" : ""].filter(Boolean).join(" · ") || "&nbsp;"}</small></div>`).join("");
}
$("#evList").addEventListener("click", e => {
  const id = e.target.dataset.evclaim, a = e.target.dataset.evact;
  if (a) { if (!D.actions.some(x => x.name === a)) D.actions.push({name: a, skill: "Disziplin", type: "Jahresziele", xp: 50, gold: 0, hint: "Event Jahreswende", custom: true}); addLog(a, todayIso, 1, ""); return; }
  if (!id) return;
  const ev = eventList().find(x => x.id === id); if (!ev || ev.claimed || ev.n < ev.need) return;
  const I = lohnZiel(ev.to); // v114: nach dem Neustart wandert die Belohnung eines Events aus dem alten Jahr ins Archiv
  D.evClaim[id] = {d: todayIso, ...ev.reward};
  if (ev.reward.essenz) addEssenz(ev.reward.essenz, I);
  if (ev.reward.extra && !I.extras.includes(ev.reward.extra)) I.extras.push(ev.reward.extra);
  if (ev.reward.title && !I.titles.includes(ev.reward.title)) I.titles.push(ev.reward.title);
  save(null);
  celeQ.push([ev.name, "Event geschafft: " + [ev.reward.box ? ev.reward.box + " Lootbox" : "", ev.reward.essenz ? ev.reward.essenz + " Essenz" : "", ev.reward.title ? "Titel „" + ev.reward.title + "“" : ""].filter(Boolean).join(", ") + (I !== D.inv ? ". Das Event gehört zum alten Jahr, die Belohnung liegt im Archiv in der Chronik" : ""), true]);
  if (!$("#cele").classList.contains("on") && !document.documentElement.classList.contains("bauoffen")) nextCele();
});

// ---------- Zusatzquest der Woche ----------
const WQ = {
  pod5: ["5 Podcasts hören", "Podcast", 5, "frei"], str1: ["1 neue Strategie ausprobieren", "Neue Strategie", 1, "studium"], pue3: ["3x pünktlich", "Pünktlich", 3, "diszi"],
  tre20: ["20x Treppe statt Lift", "Treppe", 20, "koerper"], anki3: ["3x Karteikarten / Anki", "Probefragen", 3, "studium"], dehn3: ["3x Dehnen", "Dehnen", 3, "koerper"],
  wid2: ["2 Impulskäufen widerstehen", "Impulskauf", 2, "finanz"], nae3: ["5 Tagesabschnitte ohne Nägelkauen", "Tagesabschnitt ohne Nägelkauen|Tag ohne Nägelkauen", 5, "diszi"], mund3: ["3x Mundart", "Mundart", 3, "auftritt"],
  vort2: ["2x Vortrag laut üben", "Vortrag geübt", 2, "auftritt"], lern5: ["5 Lernblöcke", "Lernblock", 5, "studium"], trai2: ["2 Trainings (Kraft, Ausdauer oder Sport)", "Krafttraining|Ausdauertraining|Sport gemacht", 2, "koerper"]
};
const WQ_REWARD = 150;
function weekQuest(){
  const ws = weekStart(todayIso);
  if (!D.wq[ws] && loaded && serverSeen) {
    // Regisseur: Zusatzquest aus dem schwächsten Bereich der letzten 14 Tage, nicht aus dem Bereich des Monatsbosses
    const bal = areaBalance(), bossArea = (curBoss() || {}).area, r = seeded("wq" + ws);
    const order = Object.keys(AREAS).filter(a => a !== bossArea).sort((a, b) => bal[a].pct - bal[b].pct);
    const pool = Object.keys(WQ).filter(k => WQ[k][3] === order[0]);
    const keys = pool.length ? pool : Object.keys(WQ);
    D.wq[ws] = {k: keys[Math.floor(r() * keys.length)], claimed: false, area: order[0]}; dqDirty = true;
  }
  const q = D.wq[ws]; if (!q || !WQ[q.k]) return null;
  const [t, pre, n] = WQ[q.k], re = new RegExp("^(" + pre + ")");
  const have = state.extra.log.filter(x => x.d >= ws && x.d <= addDays(ws, 6) && re.test(x.a)).reduce((s, x) => s + x.qty, 0);
  return {ws, q, t, n, have, done: have >= n};
}
function renderWeekly(){
  const w = weekQuest();
  if (!w) { $("#wq").innerHTML = ""; return; }
  const h = Math.round(w.have * 10) / 10;
  $("#wq").innerHTML = `<li class="${w.done ? "done" : ""}"><span class="c">${w.done ? "✓" : ""}</span><span class="t">${esc(w.t)}</span><span class="n">${h}/${w.n}</span><div class="mini bar"><i style="width:${Math.min(100, w.have / w.n * 100)}%"></i></div>${w.done && !w.q.claimed ? `<button class="btn sm main" data-wqclaim="1">Belohnung abholen: +${WQ_REWARD} ✦ Essenz</button>` : w.q.claimed ? `<small class="mini" style="color:var(--dim)">Belohnung abgeholt</small>` : `<small class="mini" style="color:var(--dim)">Belohnung: ${WQ_REWARD} ✦ Essenz</small>`}</li>`;
}
$("#wq").addEventListener("click", e => {
  if (!e.target.dataset.wqclaim) return;
  const w = weekQuest(); if (!w || !w.done || w.q.claimed) return;
  w.q.claimed = true; const got = addEssenz(WQ_REWARD); save(null); fly(`+${got} ✦ Essenz`, true);
});

// ---------- Interessen-Boss des Monats ----------
const IB_POOL = [
  ["Der Parfumeur", "🧪", "Parfum", "Parfum-Session (riechen, lernen, vergleichen)", "Geist", 15, 5],
  ["Der Kartenmagier", "🃏", "Cardistry", "Cardistry geübt (30 Min)", "Geist", 15, 6], // v116 (Ramsis 29.12.2026): nur noch die neue Regel, 15 XP je 30 Minuten (vorher 15 Minuten)
  ["Der KI-Architekt", "🤖", "KI", "KI- oder Claude-Session (lernen oder bauen)", "Geist", 15, 5],
  ["Der Multiversum-Wächter", "🛡️", "Marvel", "Marvel-Film oder -Folge geschaut", "Geist", 5, 6],
  ["Der Mentalist", "🎩", "Mentalist", "Mentalist-Folge geschaut", "Geist", 5, 6],
  ["Der Netzwerker", "🤝", "Energizer", "Energizer-Moment (bewusst Energie gegeben)", "Auftreten", 20, 5],
  ["Der Spielemeister", "🎲", "Brettspiel", "Neues Brett- oder Kartenspiel gespielt", "Geist", 15, 3],
  ["Der Koloss", "🗿", "Gewicht", "", "Körper", 0, 4, "gewicht"]
].map(([name, ic, type, act, skill, xp, hp, kind]) => ({name, ic, type, act, skill, xp, hp, kind: kind || "log"}));
// Gewicht: Wochenschnitt von Renpho. 1 Lebenspunkt = 0,5 kg, höchstens 1 pro angefangener Woche (gesundes Tempo).
const avg = a => a.length ? a.reduce((s, x) => s + x, 0) / a.length : null;
function weightAvg(from, to){ return avg(D.body.weights.filter(w => w.d >= from && w.d <= to).map(w => w.kg)); }
function weightDamage(b, heute = todayIso){
  const m0 = b.month + "-01", start = weightAvg(addDays(m0, -7), addDays(m0, 6)), endD = heute.slice(0, 7) === b.month ? heute : addDays(addDays(m0, 32).slice(0, 7) + "-01", -1);
  const end = weightAvg(addDays(endD, -6), endD);
  if (start === null || end === null) return 0;
  const weeks = Math.ceil((Math.min(new Date(endD), new Date(endD)) - new Date(m0)) / 864e5 / 7) || 1;
  return Math.max(0, Math.min(weeks, Math.floor((start - end) / 0.5 + 1e-9)));
}
const ibDamage = b => b.kind === "gewicht" ? weightDamage(b) : b.v === 2 ? (state.extra ? dorfui.bossKampf(b).dmg : 0) : (state.extra ? state.extra.log : []).filter(x => x.d.slice(0, 7) === b.month && x.type === b.type).reduce((s, x) => s + x.qty, 0);
const ibossWon = () => D.ibosses.filter(b => ibDamage(b) >= b.hp);
// v115 (Ramsis 29.12.2026): Tag, an dem ein Monatsboss fiel. Er bringt 4 Punkte in der Arena (ARENA_MONAT in stand.js). Aus dem Log gerechnet, damit es auf jedem Gerät gleich ist
function bossTag(b){
  if (!(ibDamage(b) >= b.hp)) return ""; // auch ein Eintrag ohne hp gilt nicht als besiegt
  const ende = addDays(addDays(b.month + "-01", 32).slice(0, 7) + "-01", -1), letzter = todayIso < ende ? todayIso : ende;
  if (b.kind === "gewicht") { for (let d = b.month + "-01"; d <= letzter; d = addDays(d, 1)) if (weightDamage(b, d) >= b.hp) return d; return letzter; }
  const L = b.v === 2 ? dorfui.bossKampf(b).L.map(x => [x.d, x.s]) : state.extra.log.filter(x => x.d.slice(0, 7) === b.month && x.type === b.type).map(x => [x.d, x.qty]);
  let n = 0; for (const [d, x] of L.sort((a, c) => a[0] < c[0] ? -1 : a[0] > c[0] ? 1 : 0)) { n += x; if (n >= b.hp) return d; }
  return letzter;
}
const bossTage = () => { try { return D.ibosses.map(bossTag).filter(Boolean); } catch (e) { return []; } };
// Vorschläge: 3 Bosse mit Begründung, aus Zielbalance, letzter Aktivität, Profil-Priorität und bisherigen Kämpfen
const MNAME = ym => new Date(ym + "-15").toLocaleDateString("de-DE", {month: "long"});
// v116 (Ramsis 29.12.2026): Verdientes verfällt nicht. Beute von Bossen und Vorboten früherer Monate bleibt abholbar (vorher nur im laufenden Monat)
const ibAltHtml = () => state.extra ? dorfui.bossAlt(D.ibosses, ibDamage).map(b => `<div class="ibalt"><span>${esc(b.ic || "")} <b>${esc(b.name)}</b><small>${MNAME(b.month)} ${b.month.slice(0, 4)}: Deine Beute liegt noch bereit</small></span><button class="btn sm main" type="button" data-ibhol="${b.month}">Abholen</button></div>`).join("") : "";
function ibSuggest(ym){
  const bal = areaBalance(), log = state.extra ? state.extra.log : [], prevYm = (([y, m]) => m === 1 ? `${y - 1}-12` : `${y}-${String(m - 1).padStart(2, "0")}`)(ym.split("-").map(Number));
  const r = seeded("ib" + ym);
  return bossPool().map((b, i) => {
    const area = b.area || typeArea()[b.type] || BOSS_AREA[b.type] || "frei", why = []; let sc = r() * 0.5;
    const bl = bal[area];
    if (bl && bl.pct < 50) { sc += 3; why.push(`${bl.ic} ${bl.name} lag in den letzten 14 Tagen nur bei ${bl.pct} %, der Boss zieht den Bereich hoch.`); }
    const past = D.ibosses.filter(x => x.name === b.name), last = past[past.length - 1];
    if (!past.length) { sc += 2; why.push("Gegen ihn hast du noch nie gekämpft."); }
    else if (last.month === prevYm) { sc -= 5; why.push(`War schon im ${MNAME(prevYm)} dran, Abwechslung hält die Motivation.`); }
    if (last && last.month < ym && ibDamage(last) < last.hp && last.month !== prevYm) { sc += 1; why.push(`Revanche: im ${MNAME(last.month)} nicht besiegt.`); }
    if (b.kind === "gewicht") {
      const recent = D.body.weights.some(w => w.d >= addDays(todayIso, -14));
      if (recent) { sc += 1; why.push("Zählt automatisch über die Renpho-Waage, du musst nichts eintragen."); } else { sc -= 3; why.push("Ohne aktuelle Waagedaten macht er keinen Schaden."); }
    } else {
      const hits = log.filter(x => x.type === b.type), lastD = hits.length ? hits[hits.length - 1].d : null, n14 = hits.filter(x => x.d >= addDays(todayIso, -13)).length;
      if (!lastD) { sc += 1.5; why.push("Noch nie eingetragen: ein guter Anlass, das Thema anzufangen."); }
      else if (lastD < addDays(todayIso, -21)) { sc += 2; why.push(`Zuletzt am ${deOf(lastD)} dabei, das Thema ist eingeschlafen.`); }
      else if (n14 >= 3) { sc += 1; why.push(`Läuft gerade (${n14}× in 14 Tagen): realistischer Sieg, gut für Schwung.`); }
    }
    const pr = profActive().find(p => p.boss === b.name || p.type === b.type || p.thema === b.type);
    if (pr && Number(pr.prio) === 1) { sc += 2; why.push("Im Profil hohe Priorität."); }
    return {b, i, sc, why: why.slice(0, 3)};
  }).sort((x, y) => y.sc - x.sc).slice(0, 3);
}
const ibPreview = b => b.kind === "gewicht" ? `<small>0,5 kg weniger im Wochenschnitt (Renpho) ist ein Treffer, höchstens einer pro Woche. ${b.hp} Leben.</small>` : dorfui.bossVorschau(b);
// Monatsboss als 3D-Bild: Die Figur richtet sich nach dem Thema, sonst nach dem Lebensbereich (tools/3d/blender/bosse.py), das Symbol des Bosses bleibt als Zeichen daran
const BOSSBILD = {koerper: "koloss", studium: "wyrm", auftritt: "maske", diszi: "stunde", finanz: "schlund", frei: "gaukler"};
const BOSSTYP = [[/parfum|duft/i, "flakon"], [/\bki\b|claude|architekt/i, "kern"], [/marvel|multivers/i, "waechter"], [/cardistry|karten|brett|spiel/i, "gaukler"], [/mentalis|mental/i, "maske"], [/gewicht/i, "koloss"]];
const BOSSNAME = {koloss: "Eisenkoloss", wyrm: "Tintenwyrm", maske: "Maskenfürst", stunde: "Stundenschemen", schlund: "Goldschlund", gaukler: "Kartengaukler", flakon: "lebender Flakon", kern: "Rechenkern", waechter: "Wächter der Welten"};
const bossArea = b => b.area || typeArea()[b.type] || BOSS_AREA[b.type] || "frei";
const bossFigur = b => (BOSSTYP.find(([re]) => re.test(b.type || "") || re.test(b.name || "")) || [0, BOSSBILD[bossArea(b)] || "gaukler"])[1];
const bossBild = (b, klein) => { const f = bossFigur(b); return `<img class="ibimg${klein ? " klein" : ""}" src="img/boss/${f}${klein ? "_k" : ""}.webp?b=1" width="${klein ? 160 : 720}" height="${klein ? 160 : 720}" alt="${klein ? "" : BOSSNAME[f]}" decoding="async"${klein ? ` loading="lazy"` : ""}>`; };
// v119 (Punkt 11): Kundschafter und Leibwache haben eigene Bilder (Higgsfield, im Stil der Bosse). Die Leibwache steht zu zweit da.
const vorBild = (b, zwei) => { const f = bossFigur(b), bild = k => `<img class="ibimg ibbote${k ? " ibduo" : ""}" src="img/boss/${f}_v.webp?b=1" width="560" height="560" alt="${k ? "" : (zwei ? "Leibwache von " : "Kundschafter von ") + BOSSNAME[f]}" decoding="async">`; return bild(0) + (zwei ? bild(1) : ""); };
let ibPick = null;
let lastIbDmg = null;
function renderIBoss(){
  const month = todayIso.slice(0, 7), cur = D.ibosses.find(b => b.month === month);
  const mName = new Date(todayIso).toLocaleDateString("de-DE", {month: "long", year: "numeric"});
  $("#ibInfo").textContent = mName + (ibossWon().length ? ` · ${ibossWon().length} besiegt` : "");
  if (!cur) {
    lastIbDmg = null;
    const plan = D.sync.plan && D.sync.plan.month === month && D.sync.plan.boss && !istGewinn(D.sync.plan.boss) ? D.sync.plan : null, gw = gewinnBosse();
    const rec = plan ? `<div class="ibrec"><div class="tg">EMPFEHLUNG DES SYSTEMS</div><div class="ibname" style="color:var(--gold)">${esc(plan.boss.ic || "")} ${esc(plan.boss.name)}</div><ul>${(plan.why || []).map(w => `<li>${esc(w)}</li>`).join("")}</ul><button class="btn main" data-ibplan="1">Herausfordern</button></div>` : "";
    const sug = ibSuggest(month), pool = bossPool(), pk = ibPick !== null ? pool[ibPick] : null;
    $("#ibBody").innerHTML = ibAltHtml() + rec + `<p class="ibnote">Wähle einen Gegner für den Monat. Du kämpfst nicht mit Knöpfen, sondern mit dem, was du tust: Jeder passende Eintrag im Log ist ein Treffer.</p>${gw.length ? `<p class="ibnote ibgw">🎁 ${esc(gw.join(" und "))}: Schauen ist jetzt ein Gewinn aus der Lootbox und kein Gegner mehr.</p>` : ""}<div class="ibsug"><div class="tg">3 VORSCHLÄGE FÜR ${MNAME(month).toUpperCase()}</div>${sug.map(x => `<div class="ibs"><div class="e">${bossBild(x.b, 1)}</div><div><b>${x.b.ic} ${esc(x.b.name)}</b>${ibPreview(x.b)}<ul>${x.why.map(w => `<li>${esc(w)}</li>`).join("")}</ul><button class="btn sm main" data-ib="${x.i}" data-go="1">${esc(x.b.name)} wählen</button></div></div>`).join("")}</div>
      <details class="iball"${pk ? " open" : ""}><summary>Alle Bosse ansehen</summary><div class="ibgrid">${pool.map((b, i) => `<div class="ibc${i === ibPick ? " on" : ""}" data-ib="${i}" role="button" tabindex="0"><div class="e">${bossBild(b, 1)}</div><b>${b.ic} ${esc(b.name)}</b><small>${esc(b.type)}</small></div>`).join("")}</div>
      ${pk ? `<div class="ibprev"><b>${pk.ic} ${esc(pk.name)}</b>${ibPreview(pk)}<button class="btn sm main" data-ib="${ibPick}" data-go="1">Herausfordern</button></div>` : `<p class="ibnote">Antippen für eine Vorschau.</p>`}</details>`;
    return;
  }
  const dmg = ibDamage(cur), left = Math.max(0, cur.hp - dmg), dead = left === 0;
  const hit = lastIbDmg !== null && dmg > lastIbDmg; lastIbDmg = dmg;
  if (hit && !dead) ton("treffer");
  const ph = dorfui.bossAbschnitt(cur, dmg), vor = ph && ph.i < 2 ? ph : null, neu = cur.v === 2, H = ph ? ph.hp : cur.hp, G = Math.min(H, ph ? ph.dmg : dmg); // Vorboten ab Februar 2027
  $("#ibBody").innerHTML = ibAltHtml() + `<div class="ibfight"><div class="ibarena${vor ? " vor v" + (vor.i + 1) : ""}${dead ? " dead" : hit ? " hit" : ""}" style="--w:${(vor ? vor.dmg / vor.hp * .6 : 1 - left / cur.hp).toFixed(2)}"><i class="ibglut"></i><div class="ibmon">${vor ? vorBild(cur, vor.i === 1) : bossBild(cur)}</div>${hit ? `<b class="ibtreff">Treffer!</b>` : ""}${dead ? `<b class="ibsieg">Besiegt</b>` : ""}<span class="ibzei">${cur.ic}</span></div><div><div class="ibname">${esc(vor ? vor.name : cur.name)}</div>${neu ? `<div class="hpb" role="img" aria-label="${H - G} von ${H} Leben"><i style="width:${(H - G) / H * 100}%"></i><b>${H - G} / ${H} Leben</b></div>` : `<div class="hp">${Array.from({length: H}, (_, i) => `<i class="${i < H - G ? "" : "off"}"></i>`).join("")}</div>`}<p class="ibnote">${dead ? `Besiegt. Titel „Bezwinger: ${esc(cur.name)}“ freigeschaltet und eine Lootbox verdient.` : cur.kind === "gewicht" ? `Noch ${left} von ${cur.hp} Leben. Jeder Punkt sind 0,5 kg weniger im Wochenschnitt (Renpho), höchstens ein Punkt pro Woche. Das zählt von selbst. Schneller abnehmen bringt hier nichts extra.` : `${vor ? vor.i ? `Die Leibwache steht noch vor „${esc(cur.name)}“. ` : `Vorbote von „${esc(cur.name)}“. Danach kommen die Leibwache und der Boss. ` : ""}${neu ? "" : `Noch ${left} von ${cur.hp} Leben. Jeder Eintrag „${esc(cur.act)}“ ist von selbst ein Treffer.`}`}</p>${dead || cur.kind === "gewicht" || neu ? "" : `<button class="btn main" data-ibhit="1">Eintragen: ${esc(cur.act)}</button>`}</div></div>${neu ? dorfui.bossErklaert(cur) : ""}${dmg === 0 ? `<button class="btn sm" data-ibswap="1">Anderen Boss wählen</button>` : ""}${dorfui.bossLeiste(cur, dmg, bossFigur(cur))}` + (() => {
    const [y, m] = month.split("-").map(Number), nx = m === 12 ? `${y + 1}-01` : `${y}-${String(m + 1).padStart(2, "0")}`;
    if (todayIso < addDays(nx + "-01", -5)) return "";
    return `<div class="ibsug small"><div class="tg">VORSCHAU ${MNAME(nx).toUpperCase()}</div>${ibSuggest(nx).map(x => `<div class="ibs"><div class="e">${bossBild(x.b, 1)}</div><div><b>${x.b.ic} ${esc(x.b.name)}</b><small>${esc(x.why[0] || "")}</small></div></div>`).join("")}<p class="ibnote">Am 1. wählst du aus diesen Vorschlägen (Stand der Daten von heute).</p></div>`;
  })();
}
$("#ibBody").addEventListener("click", e => {
  if (e.target.closest("[data-ibhol]")) { const mo = e.target.closest("[data-ibhol]").dataset.ibhol, c = D.ibosses.find(x => x.month === (mo.length === 7 ? mo : todayIso.slice(0, 7))); if (c) dorfui.bossHolen(c, ibDamage(c)); return; }
  const c = e.target.closest("[data-ib]"), pl = e.target.closest("[data-ibplan]");
  if (e.target.closest("[data-ibswap]")) {
    const cur = D.ibosses.find(x => x.month === todayIso.slice(0, 7)); if (!cur || ibDamage(cur) > 0) return;
    if (!confirm(`${cur.name} abwählen und einen anderen Boss aussuchen?`)) return;
    const snap = JSON.stringify(D); D.ibosses = D.ibosses.filter(x => x.id !== cur.id); ibPick = null; save(null); offerUndo("Boss abgewählt", snap); return;
  }
  if (c && !c.dataset.go) { ibPick = ibPick === +c.dataset.ib ? null : +c.dataset.ib; renderIBoss(); return; }
  if (c || pl) {
    const b = pl ? {kind: "log", ic: "⚔️", skill: "Geist", xp: 15, ...D.sync.plan.boss} : bossPool()[+c.dataset.ib]; if (!b || istGewinn(b)) return;
    if (!confirm(`${b.name} als Boss für diesen Monat herausfordern?`)) return;
    D.ibosses.push({id: uid(), month: todayIso.slice(0, 7), name: b.name, ic: b.ic, type: b.type, act: b.act, hp: b.hp, xp: b.xp, kind: b.kind || "log", ...(b.kind === "gewicht" ? {} : dorfui.bossNeu(b)), area: b.area || typeArea()[b.type] || BOSS_AREA[b.type] || "frei"});
    if (b.kind !== "gewicht" && b.act && !D.actions.some(a => a.name === b.act)) D.actions.push({name: b.act, skill: b.skill, type: b.type, xp: b.xp, gold: 0, hint: "Interessen-Boss " + b.name, custom: true});
    ibPick = null; save("Boss herausgefordert: " + b.name);
    return;
  }
  const ak = e.target.closest("[data-ibact]"); if (ak) { addLog(ak.dataset.ibact, todayIso, 1, ""); return; }
  if (e.target.dataset.ibhit) { const cur = D.ibosses.find(x => x.month === todayIso.slice(0, 7)); if (cur) addLog(cur.act, todayIso, 1, ""); }
});

// ---------- Körperdaten ----------
// v147 (Ramsis 02.01.2027): Das Zielgewicht trägt der Nutzer selbst ein (D.body.zielKg), es steht nirgends im Code. Ohne Wert fragt die Kachel danach.
let zgAuf = false;
function zielZelle(a7, fmt1){
  const z = Number(D.body.zielKg) || 0;
  if (zgAuf) return `<form class="bcell zgk" id="zgF" autocomplete="off"><label class="k" for="zgI">Zielgewicht in kg</label><input class="in" id="zgI" inputmode="decimal" value="${z ? String(z).replace(".", ",") : ""}"><div class="zgb"><button type="submit" class="btn sm main">Speichern</button><button type="button" class="btn sm" data-zg="zu">Abbrechen</button></div>${z ? `<div class="s">Leer lassen nimmt das Ziel weg.</div>` : ""}</form>`;
  if (!z) return `<div class="bcell zgk"><div class="k">Zielgewicht</div><div class="s">Steht nur in deinen privaten Daten.</div><button type="button" class="btn sm" data-zg="auf">Eintragen</button></div>`;
  const r = a7 === null ? null : Math.round((a7 - z) * 10) / 10, w = r === null ? "Sobald du dich wiegst, steht hier der Abstand." : Math.abs(r) < .3 ? "Du bist da." : r > 0 ? `noch, bei 0,5 kg je Woche etwa ${Math.ceil(r / .5)} ${Math.ceil(r / .5) === 1 ? "Woche" : "Wochen"}` : "unter deinem Ziel";
  return `<div class="bcell zgk"><div class="k">Ziel ${fmt1(z)} kg</div><div class="v">${r === null ? "–" : fmt1(Math.abs(r)) + " kg"}</div><div class="s">${w}</div><button type="button" class="btn sm" data-zg="auf">Ändern</button></div>`;
}
$("#bodyView").addEventListener("click", e => { const b = e.target.closest("[data-zg]"); if (!b) return; zgAuf = b.dataset.zg === "auf"; renderBody(true); if (zgAuf) $("#zgI").focus(); });
$("#bodyView").addEventListener("submit", e => {
  e.preventDefault(); const txt = $("#zgI").value.trim().replace(",", "."), n = Number(txt);
  if (txt && !(n >= 30 && n <= 300)) { toast("Bitte ein Gewicht zwischen 30 und 300 kg eintragen."); return; }
  const snap = JSON.stringify(D); if (txt) D.body.zielKg = Math.round(n * 10) / 10; else delete D.body.zielKg;
  zgAuf = false; save(null); renderBody(true); offerUndo(txt ? "Zielgewicht gespeichert" : "Zielgewicht entfernt", snap);
});
function renderBody(neu){
  if (!neu && zgAuf && $("#zgF")) return; // Tippen nicht unterbrechen
  const W = [...D.body.weights].sort((a, b) => a.d < b.d ? -1 : 1), F = D.body.food || [];
  if (!W.length && !F.length && !(D.body.steps || []).length) { $("#bodyInfo").textContent = ""; $("#bodyView").innerHTML = `<p class="pnote">Noch keine Daten. Sobald die Verbindung zu athletedata steht (unten auf der Seite), erscheinen hier Gewicht, Ernährung und deine Garmin-Trainings.</p>`; return; }
  const last = W[W.length - 1], a7 = weightAvg(addDays(todayIso, -6), todayIso), a28 = weightAvg(addDays(todayIso, -34), addDays(todayIso, -28));
  const f7 = F.filter(x => x.d >= addDays(todayIso, -6) && x.kcal > 0);
  const fmt1 = v => v === null ? "–" : String(Math.round(v * 10) / 10).replace(".", ",");
  $("#bodyInfo").textContent = D.body.at ? "Stand " + new Date(D.body.at).toLocaleString("de-DE", {day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit"}) : "";
  const pts = W.slice(-35).map(w => [w.d, weightAvg(addDays(w.d, -6), w.d)]).filter(x => x[1] !== null);
  let svg = "";
  if (pts.length > 1) {
    const ys = pts.map(p => p[1]), lo = Math.min(...ys) - .3, hi = Math.max(...ys) + .3, X = i => 10 + i * 580 / (pts.length - 1), Y = v => 90 - (v - lo) / (hi - lo) * 80;
    svg = `<svg viewBox="0 0 600 100" aria-label="Gewichtstrend (7-Tage-Schnitt)"><polyline points="${pts.map((p, i) => X(i).toFixed(1) + "," + Y(p[1]).toFixed(1)).join(" ")}" fill="none" stroke="#7fdcff" stroke-width="3" stroke-linejoin="round"/><text x="10" y="98" font-size="11" fill="#8aa6c4">${deOf(pts[0][0])}</text><text x="590" y="98" font-size="11" fill="#8aa6c4" text-anchor="end">7-Tage-Schnitt</text></svg>`;
  }
  $("#bodyView").innerHTML = `<div class="bgrid">
    <div class="bcell"><div class="k">Gewicht (letzte Messung)</div><div class="v">${last ? fmt1(last.kg) + " kg" : "–"}</div><div class="s">${last ? deOf(last.d) : ""}</div></div>
    <div class="bcell"><div class="k">7-Tage-Schnitt</div><div class="v">${fmt1(a7)} kg</div><div class="s">${a28 !== null && a7 !== null ? (a7 - a28 <= 0 ? "" : "+") + fmt1(a7 - a28) + " kg zu vor 4 Wochen" : "Vergleich folgt"}</div></div>
    ${zielZelle(a7, fmt1)}
    ${(() => { const S7 = (D.body.steps || []).filter(x => x.d >= addDays(todayIso, -6)), t = S7.find(x => x.d === todayIso); return S7.length ? `<div class="bcell"><div class="k">Schritte</div><div class="v">${t ? t.steps.toLocaleString("de-DE") : "–"}</div><div class="s">heute, Ziel ${t ? stepNeed(t).toLocaleString("de-DE") : "–"} · ${S7.filter(x => x.steps >= stepNeed(x)).length}/7 Tage erreicht</div></div>` : ""; })()}
    <div class="bcell"><div class="k">Ernährung (7 Tage)</div><div class="v">${f7.length ? Math.round(avg(f7.map(x => x.kcal))) + " kcal" : "–"}</div><div class="s">${f7.length ? `Ø ${Math.round(avg(f7.map(x => x.protein || 0)))} g Eiweiß · ${f7.length}/7 Tage getrackt` : "keine Einträge"}</div></div>
  </div>${svg}`;
}

// ---------- Verbindung athletedata ----------
const STEP_MIN = 8000; // Paluch et al. 2022: unter 60 Jahren sinkt das Sterberisiko bis ca. 8.000–10.000 Schritte/Tag
const stepNeed = s => Math.min(s.goal || STEP_MIN, STEP_MIN);
// v144: Selbst eingetragen und dann noch von Garmin gemessen ist ein Training, kein zweites. Ein Eintrag von Hand deckt eine Aktivität dieses Tages ab (Vermerk g = Kennung der Aktivität).
// Gleicher Name geht vor. „Sport gemacht“ und eigene Trainings sind allgemein und decken auch Kraft oder Ausdauer ab. Kraft von Hand und ein Lauf von Garmin bleiben zwei Trainings.
const vonHand = (d, a) => { const L = D.log.filter(x => x.d === d && !x.g && !/automatisch/.test(x.note || "")); return L.find(x => x.a === a) || (/^(Krafttraining|Ausdauertraining)$/.test(a) ? L.find(x => sportFrei(x.a)) : null); };
const GARMIN = [[/strength|hiit|cardio|fitness_equipment|crossfit|boxing|functional/i, "Krafttraining", 0], [/walk|hik|stair/i, "Ausdauertraining", 20], [/run|cycl|bik|swim|row|elliptic|volley|soccer|football|tennis|basket|ski/i, "Ausdauertraining", 5], [/yoga|pilates|stretch|mobility|breath/i, "Dehnen (10 Min)", 10]];
function renderConn(){
  const S = D.sync;
  $("#connStatus").innerHTML = !S.pub ? "Schritt 1: Schlüssel erzeugen und den öffentlichen Schlüssel an Claude im App-Chat schicken." : !S.url ? "Schritt 2: Den veröffentlichten CSV-Link vom Tab „Sync“ unten einfügen." : S.at ? `Verbunden. Letzter Abruf ${new Date(S.at).toLocaleString("de-DE", {day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit"})}${S.err ? ` · <span style="color:var(--red)">${esc(S.err)}</span>` : ""}` : "Bereit. Daten erscheinen nach dem ersten Lauf der Sync-Aufgabe.";
  $("#connKey").innerHTML = S.pub ? `<textarea readonly id="pubKey" aria-label="Öffentlicher Schlüssel">${esc(S.pub)}</textarea><button class="btn sm" type="button" id="pubCopy">Öffentlichen Schlüssel kopieren</button>` : `<button class="btn sm main" type="button" id="keyMake">Schlüssel erzeugen</button>`;
  if (document.activeElement !== $("#connUrl")) $("#connUrl").value = S.url || "";
}
$("#connKey").addEventListener("click", async e => {
  if (e.target.id === "keyMake") { const k = await makeKeys(); D.sync.priv = k.priv; D.sync.pub = k.pub; save("Schlüssel erzeugt"); }
  if (e.target.id === "pubCopy") { try { await navigator.clipboard.writeText(D.sync.pub); toast("Kopiert"); } catch(err) { $("#pubKey").select(); } }
});
$("#connSave").onclick = () => { D.sync.url = $("#connUrl").value.trim(); save("Link gespeichert"); syncNow(true); };
$("#connNow").onclick = () => syncNow(true);
let syncing = false, lastSync = 0;
async function syncNow(manual){
  const S = D.sync; if (syncing || !S.url || !S.priv || !ref || !loaded) return;
  syncing = true; lastSync = Date.now();
  try {
    const r = await fetchSync(S.url, S.priv);
    let added = 0;
    if (r.data) {
      const byD = {}; [...D.body.weights, ...(r.data.weights || [])].forEach(w => byD[w.d] = w);
      D.body.weights = Object.values(byD).sort((a, b) => a.d < b.d ? -1 : 1).slice(-400);
      const byF = {}; [...D.body.food, ...(r.data.food || [])].forEach(f => { if (!essen.AN || !(byF[f.d] || {}).app) byF[f.d] = f; }); // v142: Ein in der App eingetragener Tag geht vor, v146: nur solange die Seite „Essen“ an ist
      D.body.food = Object.values(byF).sort((a, b) => a.d < b.d ? -1 : 1).slice(-400);
      D.body.at = r.data.at || new Date().toISOString();
      if (Array.isArray(r.data.sleep)) {
        const byS = {}; [...(D.body.sleep || []), ...r.data.sleep].forEach(x => byS[x.d] = x);
        D.body.sleep = Object.values(byS).sort((a, b) => a.d < b.d ? -1 : 1).slice(-400);
        r.data.sleep.forEach(x => {
          if (!x.d) return; const day = D.sleep.days[x.d] ||= {};
          if (!day.wake && x.end) day.wake = x.end.slice(0, 5);
          if (x.start) { const pd = addDays(x.d, -1), pday = D.sleep.days[pd] ||= {}; if (!pday.bed) pday.bed = x.start.slice(0, 5); }
          if (checkSleepGoal(x.d, "automatisch")) added++;
          if (D.sleep.goal.wake && day.wake && hm2m(day.wake) <= hm2m(D.sleep.goal.wake) + 15 && !D.log.some(l => l.d === x.d && l.a === "Pünktlich aufgestanden")) { D.log.push({id: uid(), d: x.d, a: "Pünktlich aufgestanden", n: 1, note: day.wake + " (Garmin, automatisch)"}); added++; }
        });
      }
      if (Array.isArray(r.data.cal)) { D.cal = {ev: r.data.cal.filter(x => x && x.d).map(x => ({d: x.d, s: x.s || "", e: x.e || "", t: String(x.t || "").slice(0, 120), cal: x.cal || "", all: !!x.all, free: !!x.free, canceled: !!x.canceled})), at: r.data.at || new Date().toISOString(), stale: Number(r.data.calStale) || 0}; }
      if (Array.isArray(r.data.steps) && r.data.steps.length) {
        const byS = {}; [...(D.body.steps || []), ...r.data.steps].forEach(x => { if (x && x.d) byS[x.d] = {d: x.d, steps: Math.round(x.steps || 0), goal: Math.round(x.goal || 0)}; });
        D.body.steps = Object.values(byS).sort((a, b) => a.d < b.d ? -1 : 1).slice(-400);
        D.body.steps.forEach(x => { if (x.steps >= stepNeed(x) && x.steps > 0 && !D.log.some(l => l.d === x.d && l.a === "Schrittziel erreicht")) { D.log.push({id: uid(), d: x.d, a: "Schrittziel erreicht", n: 1, note: `${x.steps.toLocaleString("de-DE")} Schritte${x.goal ? " (Garmin-Ziel " + x.goal.toLocaleString("de-DE") + ")" : ""}, automatisch`}); added++; } });
      }
      const seen = new Set(S.seen);
      (r.data.workouts || []).forEach(w => {
        const id = String(w.id || w.d + w.type + w.min); if (seen.has(id)) return; seen.add(id);
        const m = GARMIN.find(([re]) => re.test(w.type || "") || re.test(w.name || "")); if (!m || (w.min || 0) < m[2]) return;
        const hand = vonHand(w.d, m[1]); if (hand) { hand.g = id; return; }
        if (D.log.some(x => x.d === w.d && x.a === m[1])) return;
        D.log.push({id: uid(), d: w.d, a: m[1], n: 1, note: `${w.name || w.type}, ${Math.round(w.min || 0)} Min (Garmin, automatisch)`}); added++;
      });
      S.seen = [...seen].slice(-500);
      if (Array.isArray(r.data.kino) && r.data.kino.length) {
        const seen = new Set([...(D.kinoSeen || []), ...D.lib.filter(x => x.cat === "film").map(x => x.title.trim().toLowerCase())]);
        D.kinoNew = D.kinoNew || []; let nk = 0;
        r.data.kino.forEach(k => { const key = String(k.title || "").trim().toLowerCase(); if (!key || seen.has(key) || D.kinoNew.some(x => x.title.toLowerCase() === key)) return; D.kinoNew.push({title: k.title.trim(), start: k.start || "", genre: k.genre || "", info: k.info || "", url: k.url || ""}); nk++; });
        if (nk) toast(`🎟️ ${nk} neue Kinostarts zum Durchsehen`);
      }
      if (Array.isArray(r.data.watch) && r.data.watch.length) { const nw = mergeWatch(r.data.watch); if (nw) added += 0, toast(nw + " Titel in die Bibliothek übernommen"); }
      if (Array.isArray(r.data.profile) && r.data.profile.length) {
        D.profile = r.data.profile;
        profActive().forEach(p => { if (p.act && p.type !== "Gewicht" && !D.actions.some(a => a.name === p.act)) D.actions.push({name: p.act, skill: p.skill || "Geist", type: p.type || p.thema, xp: Number(p.xp) || 10, gold: 0, hint: "Interesse: " + p.thema, custom: true}); });
      }
    }
    if (r.plan) S.plan = r.plan;
    S.at = new Date().toISOString(); S.err = "";
    save(added ? `Garmin: ${added} ${added > 1 ? "Einträge" : "Eintrag"} übernommen` : manual ? "Daten aktualisiert" : null);
  } catch (err) { S.err = err.message; if (manual) toast(err.message); renderConn(); }
  syncing = false;
}
setInterval(() => { if (Date.now() - lastSync > 30 * 60000) syncNow(false); }, 60000);
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible" && Date.now() - lastSync > 10 * 60000) syncNow(false); });


// Zeichnung statt Emoji für Haustiere und Reittiere (Shop, Inventar)
function artOf(it){ if (it.b) return tierBild(it, "i"); if (it.skin || it.deko || it.title || it.grp === "Hilfen") return ding(it.skin || it.deko || (it.title ? "Titel: " + it.title : it.n)); return (it.kind === "pet" ? petSvg(it.id, true) : it.kind === "mount" ? mountSvg(it.id, true) : "") || it.ic; }
// Haustier streicheln: hüpft, Herzen steigen auf
$("#chrBox").addEventListener("click", e => {
  const b = e.target.closest(".pet"); if (!b) return;
  b.classList.remove("hop"); void b.offsetWidth; b.classList.add("hop");
  for (let i = 0; i < 4; i++) { const h = document.createElement("i"); h.className = "herz"; h.textContent = "♥"; h.style.left = 15 + Math.random() * 70 + "%"; h.style.animationDelay = i * .12 + "s"; b.appendChild(h); setTimeout(() => h.remove(), 1700); }
  const p = tierVon(D.equip.pet) || PETS[D.equip.pet]; if (p) toast(`${p.n} ${p.say}`);
});

// ---------- Bibliothek ----------
const LIBCAT = {anime: ["Anime", "🍥", "Folge"], manga: ["Manga", "📕", "Kapitel"], serie: ["Serien", "📺", "Folge"], film: ["Filme", "🎬", ""], buch: ["Bücher", "📖", "Sitzung"], parfum: ["Parfums", "🧪", ""], spiel: ["Spiele", "🎲", "Partie"]};
const LIBST = {plan: "Möchte", dabei: "Dabei", fertig: "Fertig", pause: "Pausiert", ab: "Abgebrochen"};
let libCat = "watch", libSt = "", libQ = "", libSort = "titel", libOpen = null;
const libKey = (c, t) => c + "|" + String(t).trim().toLowerCase();
function libAct(it){
  if (it.cat === "anime") return "Anime-Folge geschaut";
  if (it.cat === "manga") return "Manga-Kapitel gelesen";
  if (it.cat === "buch") return "Sachbuch gelesen (30 Min)";
  if (/mentalist/i.test(it.title)) return "Mentalist-Folge geschaut";
  if (it.cat === "film") return "Film geschaut"; // jeder Film zu Hause, auch Marvel
  if (/marvel|avengers|iron man|thor|captain america|loki|wanda|spider-man|guardians/i.test(it.title + " " + (it.note || ""))) return "Marvel-Film oder -Folge geschaut";
  if (it.cat === "serie") return "Serien-Folge geschaut";
  if (it.cat === "spiel") return "Neues Brett- oder Kartenspiel gespielt";
  return null;
}
// v111 (Ramsis 28.12.2026): Folge 5, Film zu Hause 15, Kinobesuch 20
const LIBXP = {"Im Kino gewesen": ["Kino", 20, "Geist"], "Film geschaut": ["Film", 15, "Geist"], "Serien-Folge geschaut": ["Serie", 5, "Geist"], "Anime-Folge geschaut": ["Anime", 5, "Geist"], "Manga-Kapitel gelesen": ["Manga", 5, "Geist"], "Sachbuch gelesen (30 Min)": ["Lesen", 15, "Geist"], "Mentalist-Folge geschaut": ["Mentalist", 5, "Geist"], "Marvel-Film oder -Folge geschaut": ["Marvel", 5, "Geist"], "Warrior-Cats-Buch gelesen": ["Lesen", 30, "Geist"], "Reihen-Film oder -Staffel geschaut": ["Film", 5, "Geist"], "Neues Brett- oder Kartenspiel gespielt": ["Brettspiel", 15, "Geist"], "Parfum-Session (riechen, lernen, vergleichen)": ["Parfum", 15, "Geist"]};
function ensureAct(a){ if (a && !D.actions.some(x => x.name === a) && LIBXP[a]) D.actions.push({name: a, skill: LIBXP[a][2], type: LIBXP[a][0], xp: LIBXP[a][1], gold: 0, hint: "Bibliothek", custom: true}); return a; }
function mergeWatch(rows){
  const have = new Set([...D.lib.map(x => libKey(x.cat, x.title)), ...(D.libGone || [])]); let n = 0;
  rows.forEach(r => {
    if (!r.title || have.has(libKey(r.cat, r.title))) return;
    const rs = r.status || "";
    const st = /möchte|prüfen|wunsch/i.test(rs) || !rs ? "plan" : /abgebrochen/i.test(rs) ? "ab" : /pausiert/i.test(rs) ? "pause" : /gelesen|gesehen|fertig/i.test(rs) ? "fertig" : /schaue|lese|dabei/i.test(rs) ? "dabei" : "plan";
    D.lib.push({id: uid(), cat: r.cat, title: r.title.trim(), status: st, prog: Number(r.prog) || 0, total: Number(r.total) || 0, rating: Number(r.rating) || 0, mood: r.mood || "", where: r.where || "", note: [r.note, /prüfen/i.test(r.status || "") ? "prüfen" : ""].filter(Boolean).join(" · "), added: todayIso});
    have.add(libKey(r.cat, r.title)); n++;
  });
  return n;
}
function renderLib(){
  const ae = document.activeElement;
  if (ae && $("#libList").contains(ae) && ae.matches("input,select")) return; // nicht neu zeichnen, während du tippst
  const all = D.lib, cnt = c => all.filter(x => x.cat === c).length;
  const W = libCat === "watch"; ["libSt", "libAdd", "libAsk"].forEach(i => { $("#" + i).hidden = W; });
  $("#libTabs").innerHTML = `<button type="button" class="lt${W ? " on" : ""}" data-lc="watch">🎯 Watchliste <small>${D.watch.now.length + D.watch.next.length}</small></button>` + Object.entries(LIBCAT).map(([k, [n, ic]]) => `<button type="button" class="lt${k === libCat ? " on" : ""}" data-lc="${k}">${ic} ${n} <small>${cnt(k) + (k === "buch" ? REIHEN.filter(R => (R.cats || []).includes(k)).length : 0)}</small></button>`).join("");
  $("#libSt").innerHTML = [["", "Alle"], ...Object.entries(LIBST), ["rank", "Rangliste"]].map(([k, n]) => `<button type="button" class="ls${k === libSt ? " on" : ""}" data-ls="${k}">${n}</button>`).join("");
  renderWatch(); if (W) { $("#libList").innerHTML = ""; renderReihen(); renderKino(); $("#libInfo").textContent = `${all.length} Einträge · Watchliste: ${D.watch.now.length} jetzt dran, ${D.watch.next.length} als Nächstes`; return; }
  let L = all.filter(x => x.cat === libCat);
  if (libSt === "rank") L = L.filter(x => x.rating > 0).sort((a, b) => b.rating - a.rating || a.title.localeCompare(b.title));
  else { if (libSt) L = L.filter(x => x.status === libSt); L.sort((a, b) => (a.status === "dabei" ? -1 : 0) - (b.status === "dabei" ? -1 : 0) || (libSort === "note" ? b.rating - a.rating : a.title.localeCompare(b.title))); }
  if (libQ) L = L.filter(x => (x.title + " " + (x.note || "")).toLowerCase().includes(libQ));
  const unit = LIBCAT[libCat][2];
  const br = buchReihen(); $("#libList").innerHTML = (br + L.slice(0, 150).map((x, i) => {
    const open = libOpen === x.id;
    return `<li class="li${open ? " open" : ""}" data-id="${esc(x.id)}">
      <div class="lr"><span class="lrk">${libSt === "rank" ? (i + 1) + "." : ""}${x.cat === "parfum" ? "" : wBtn(x.id, x.title)}</span><div class="lt2"><b>${esc(x.title)}</b><small>${esc(LIBST[x.status] || "")}${x.mood ? " · " + esc(x.mood) : ""}${x.where ? " · " + esc(x.where) : ""}${x.rating ? ` · <span class="gold">★ ${x.rating}</span>` : ""}</small></div>
      ${unit ? `<span class="lp">${hasSE(x) ? `S${x.season || 1}${x.seasons ? `<small>/${x.seasons}</small>` : ""} E${x.ep || 0}${seTotal(x) ? `<small> · ${Math.round(seIndex(x) / seTotal(x) * 100)}%</small>` : ""}` : `${x.prog || 0}${x.total ? "/" + x.total : ""}`}</span><button type="button" class="btn sm" data-plus="1" title="+1 ${unit}">+1</button>` : `<span></span><span></span>`}</div>
      ${open ? `<div class="led">
        <label>Status <select class="in" data-f="status">${Object.entries(LIBST).map(([k, n]) => `<option value="${k}"${x.status === k ? " selected" : ""}>${n}</option>`).join("")}</select></label>
        ${seCat(x) ? sePanel(x)
          : unit ? `<label>${unit} <input class="in" type="number" min="0" data-f="prog" value="${x.prog || 0}"></label><label>Gesamt <input class="in" type="number" min="0" data-f="total" value="${x.total || ""}"></label>` : ""}
        <label>Bewertung <select class="in" data-f="rating"><option value="0">–</option>${[10,9,8,7,6,5,4,3,2,1].map(r => `<option${x.rating === r ? " selected" : ""}>${r}</option>`).join("")}</select></label>
        ${x.cat === "parfum" ? `<label>Haus <input class="in" data-f="house" value="${esc(x.house || "")}"></label><label>Duftnoten <input class="in" data-f="notes" value="${esc(x.notes || "")}"></label><label>Besitz <select class="in" data-f="own">${["Wunsch", "Probe", "Besitz"].map(o => `<option${x.own === o ? " selected" : ""}>${o}</option>`).join("")}</select></label>` : `<label>Wo <input class="in" data-f="where" value="${esc(x.where || "")}"></label>`}
        ${x.cat === "film" ? `<label>Kinostart <input class="in" type="date" data-f="kino" value="${esc(x.kino || "")}"></label>` : ""}
        <label class="full">Notiz <input class="in" data-f="note" value="${esc(x.note || "")}"></label>
        <div class="full ledb">${(libAct(x) && !seCat(x)) || x.cat === "parfum" ? `<button type="button" class="btn sm" data-sess="1">${x.cat === "parfum" ? "Parfum-Session eintragen" : "Session eintragen ohne Fortschritt"}</button>` : ""}<button type="button" class="x" data-libdel="1">Entfernen</button></div>
      </div>` : ""}</li>`;
  }).join("")) || `<li class="li"><small class="pnote">Nichts gefunden.</small></li>`;
  const done = all.filter(x => x.cat === libCat && x.status === "fertig").length, dabei = all.filter(x => x.cat === libCat && x.status === "dabei").length;
  renderReihen(); renderKino();
  $("#libInfo").textContent = `${all.length} Einträge · ${LIBCAT[libCat][0]}: ${dabei} dabei, ${done} fertig`;
}
// ---------- Watchliste: Jetzt dran (höchstens 3), Im Kino (automatisch), Als Nächstes (höchstens 7, eigene Reihenfolge) ----------
// D.watch = {now: [{id, t}], next: [...]}. id = Titel in der Bibliothek oder "r:<Reihe>" (zeigt immer den nächsten offenen Titel der Reihe).
const W_NOW = 3, W_NEXT = 7, W_MIN = {anime: 25, serie: 50, film: 120, manga: 20, buch: 30, spiel: 90};
let wTipp = null;
const wHas = id => D.watch.now.some(x => x.id === id) || D.watch.next.some(x => x.id === id);
const wBtn = (id, t) => { const on = wHas(id); return `<button type="button" class="wst${on ? " on" : ""}" data-wstar="${esc(id)}" aria-pressed="${on}" aria-label="${esc(t)}: ${on ? "von der Watchliste nehmen" : "auf die Watchliste"}">${on ? "★" : "☆"}</button>`; };
function wInfo(w){
  if (w.id.startsWith("r:")) {
    const R = REIHEN.find(x => x.id === w.id.slice(2)), t = R && reiheNext(R); if (!R || !t) return null;
    return {w, R, title: t, sub: `${R.icon} ${R.name}, nächster Titel der Reihe`, min: /Staffel|\(S\d/.test(t) ? 50 : (R.cats || []).includes("buch") ? 30 : 120, buch: (R.cats || []).includes("buch")};
  }
  const it = D.lib.find(x => x.id === w.id); if (!it || it.status === "ab" || (it.status === "fertig" && it.rating)) return null;
  const [n, ic] = LIBCAT[it.cat] || ["", ""], st = hasSE(it) ? `S${it.season || 1} E${it.ep || 0}` : it.prog ? `${it.prog}${it.total ? "/" + it.total : ""}` : "";
  return {w, it, title: it.title, sub: [`${ic} ${n}`, st, it.where].filter(Boolean).join(" · "), min: W_MIN[it.cat] || 60, rate: it.status === "fertig"};
}
// Fertig bewertete und entfernte Titel verlassen die Liste, der nächste rückt nach. Läuft vor jedem Speichern.
function wTidy(){
  const seen = new Set(), ok = x => x && x.id && !seen.has(x.id) && seen.add(x.id) && wInfo(x), w = D.watch, n0 = w.now.length, now = w.now.filter(ok), next = w.next.filter(ok);
  let weg = n0 - now.length; while (weg-- > 0 && now.length < W_NOW && next.length) now.push(next.shift());
  while (now.length > W_NOW) next.unshift(now.pop());
  if (now.length !== w.now.length || next.length !== w.next.length || now.some((x, i) => x !== w.now[i])) D.watch = {now, next};
}
function wStar(id){
  const snap = JSON.stringify(D), w = D.watch, R = id.startsWith("r:") && REIHEN.find(x => x.id === id.slice(2)), it = !R && D.lib.find(x => x.id === id), t = R ? R.name : it && it.title; if (!t) return;
  if (wHas(id)) { w.now = w.now.filter(x => x.id !== id); w.next = w.next.filter(x => x.id !== id); save(null); offerUndo(`Von der Watchliste genommen: ${t}`, snap); return; }
  if (R ? !reiheNext(R) : it.status === "fertig" || it.status === "ab") { toast(R ? "Diese Reihe ist schon geschafft." : `„${t}“ ist ${LIBST[it.status].toLowerCase()}. Für einen zweiten Durchgang erst den Status ändern.`); return; }
  const jetzt = it && it.status === "dabei" && w.now.length < W_NOW;
  if (!jetzt && w.next.length >= W_NEXT) { toast(`„Als Nächstes“ ist voll (${W_NEXT}). Nimm erst einen Titel herunter.`); return; }
  (jetzt ? w.now : w.next).push({id, t}); save(null); offerUndo(`${jetzt ? "Jetzt dran" : "Als Nächstes"}: ${t}`, snap);
}
// Vorschlag für heute: erst Angefangenes, dann Kino-unabhängig die eigene Reihenfolge. Passt die Zeit nicht, wird das gesagt.
function wPick(min){
  const L = [...D.watch.now, ...D.watch.next].map(wInfo).filter(x => x && !x.rate && x.min <= min); if (!L.length) return {min, leer: true};
  const i = wTipp && wTipp.min === min && !wTipp.leer ? (L.findIndex(x => x.w.id === wTipp.id) + 1) % L.length : 0; return {min, id: L[i].w.id, mehr: L.length > 1};
}
function renderWatch(){
  const el = $("#libWatch"); if (libCat !== "watch") { el.innerHTML = ""; return; }
  const zeile = (x, i, now, n) => { const id = esc(x.w.id), it = x.it, unit = it && LIBCAT[it.cat][2];
    const tun = x.rate ? `<label class="wrate">Wie war’s? <select class="in" data-wrate="${id}"><option value="0">Bewerten</option>${[10,9,8,7,6,5,4,3,2,1].map(r => `<option value="${r}">★ ${r}</option>`).join("")}</select></label>`
      : now ? unit ? `<button type="button" class="btn sm main" data-wplus="${id}">+1 ${unit}</button>` : `<button type="button" class="btn sm main" data-wdone="${id}">${x.buch ? "Gelesen" : "Gesehen"} ✓</button>`
      : `<button type="button" class="btn sm" data-wnow="${id}"${n ? " disabled" : ""} aria-label="Jetzt dran">▶<span> Jetzt dran</span></button><button type="button" class="x" data-wup="${id}"${i ? "" : " disabled"} aria-label="Weiter nach vorn">▲</button>`;
    return `<div class="wz${now ? " jetzt" : ""}" data-w="${id}"><span class="wt"><b>${now ? "" : `<i>${i + 1}</i>`}${esc(x.title)}</b><small>${esc(x.sub)}</small></span><span class="wa">${tun}<button type="button" class="x" data-wstar="${id}" aria-label="Von der Watchliste nehmen">✕</button></span></div>`; };
  if (libQ) {
    const T = D.lib.filter(x => x.cat !== "parfum" && x.title.toLowerCase().includes(libQ)).slice(0, 20);
    el.innerHTML = `<div class="wl"><div class="kh">Suche in allen Listen</div>${T.map(x => `<div class="wz"><span class="wt"><b>${esc(x.title)}</b><small>${LIBCAT[x.cat][1]} ${LIBCAT[x.cat][0]} · ${LIBST[x.status] || ""}</small></span>${wBtn(x.id, x.title)}</div>`).join("") || `<p class="pnote">Nichts gefunden. Neue Titel legst du im passenden Reiter an.</p>`}</div>`; return;
  }
  const A = D.watch.now.map(wInfo).filter(Boolean), B = D.watch.next.map(wInfo).filter(Boolean), K = kinoList(), tp = wTipp && !wTipp.leer && [...A, ...B].find(x => x.w.id === wTipp.id), rs = REIHEN.filter(R => !wHas("r:" + R.id) && reiheNext(R));
  el.innerHTML = `<div class="wl wtip"><div class="kh">Was schaue ich heute?</div><div class="wmin">${[[30, "30 Min"], [60, "1 Std."], [150, "Filmabend"]].map(([m, n]) => `<button type="button" class="ls${wTipp && wTipp.min === m ? " on" : ""}" data-wmin="${m}">${n}</button>`).join("")}</div>${tp ? `<div class="wtp"><b>${esc(tp.title)}</b><small>${esc(tp.sub)} · etwa ${tp.min} Min</small>${wTipp.mehr ? `<button type="button" class="btn sm" data-wmin="${wTipp.min}">Anderer Vorschlag</button>` : ""}</div>` : wTipp ? `<p class="pnote">Für diese Zeit steht nichts Passendes auf deiner Watchliste.</p>` : ""}</div>
    <div class="wl"><div class="kh">Jetzt dran <small>${A.length} von ${W_NOW}</small></div>${A.map((x, i) => zeile(x, i, true)).join("") || `<p class="pnote">Noch leer. Tippe unten auf ▶ oder bei einem Titel auf ☆.</p>`}</div>
    ${K.length ? `<div class="wl"><div class="kh">Im Kino <small>kommt von selbst aus deiner Kinoliste</small></div>${K.map(x => { const d = dDiff(x.kino, todayIso); return `<div class="wz"><span class="wt"><b>${esc(x.title)}</b><small class="${d <= 0 ? "lauf" : d <= 7 ? "bald" : ""}">${kinoTxt(x)}</small></span>${d <= 0 ? `<span class="wa"><button type="button" class="btn sm" data-kseen="${esc(x.id)}">Im Kino gesehen</button></span>` : ""}</div>`; }).join("")}</div>` : ""}
    <div class="wl"><div class="kh">Als Nächstes <small>${B.length} von ${W_NEXT}, deine Reihenfolge</small></div>${B.map((x, i) => zeile(x, i, false, A.length >= W_NOW)).join("") || `<p class="pnote">Noch leer. Suche oben nach einem Titel oder tippe in den Listen auf ☆.</p>`}
      ${rs.length ? `<div class="wrs"><small>Eine Reihe reiht ihren nächsten Titel von selbst ein:</small>${rs.map(R => `<button type="button" class="ls" data-wstar="r:${R.id}">＋ ${R.icon} ${esc(R.name)}</button>`).join("")}</div>` : ""}</div>`;
}
$("#libWatch").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return; const ds = b.dataset, w = D.watch, snap = JSON.stringify(D);
  if (ds.wstar) { wStar(ds.wstar); return; }
  if (ds.wmin) { wTipp = wPick(+ds.wmin); renderWatch(); return; }
  if (ds.kseen) { kinoSeen(ds.kseen); return; }
  if (ds.wnow) { const x = w.next.find(y => y.id === ds.wnow); if (!x || w.now.length >= W_NOW) return; w.next = w.next.filter(y => y !== x); w.now.push(x); save(null); offerUndo(`Jetzt dran: ${wInfo(x).title}`, snap); return; }
  if (ds.wup) { const i = w.next.findIndex(y => y.id === ds.wup); if (i > 0) { [w.next[i - 1], w.next[i]] = [w.next[i], w.next[i - 1]]; save(null); } return; }
  const x = w.now.find(y => y.id === (ds.wplus || ds.wdone)), f = x && wInfo(x); if (!f) return;
  if (ds.wplus) { watchEps(f.it, 1); return; }
  if (f.R) { reiheAb(f.R, f.title); return; }
  f.it.status = "fertig"; const a = libAct(f.it); if (a) { ensureAct(a); D.log.push({id: uid(), d: todayIso, a, n: 1, note: f.it.title}); }
  save(null, a ? (D.actions.find(y => y.name === a) || {}).xp || 0 : 0); offerUndo(`${f.it.title}: gesehen! Vergib eine Bewertung, dann rückt der nächste Titel nach.`, snap);
});
$("#libWatch").addEventListener("change", e => {
  const id = e.target.dataset.wrate, it = id && D.lib.find(x => x.id === id), v = +e.target.value; if (!it || !v) return; e.target.blur();
  const snap = JSON.stringify(D); it.rating = v; const auf = D.watch.next[0], f = auf && wInfo(auf); save(null); offerUndo(`★ ${v} für ${it.title}${f && wHas(auf.id) && D.watch.now.some(x => x.id === auf.id) ? `. Jetzt dran: ${f.title}` : ""}`, snap);
});
// ---------- Kino: Filme mit Kinostart (Feld kino), Leiste im Tab Filme, Hinweis 1x am Tag ----------
const kinoList = () => D.lib.filter(x => x.cat === "film" && x.kino && x.status !== "fertig" && x.status !== "ab" && x.kino >= addDays(todayIso, -KINO_RUN)).sort((a, b) => a.kino.localeCompare(b.kino));
const KINO_RUN = 42; // so lange läuft ein Film in Basel meist im Kino, danach gilt er als verpasst
function kinoMissed(){
  let n = 0;
  D.lib.forEach(x => { if (x.cat === "film" && x.kino && x.status === "plan" && !x.kinoMissed && x.kino < addDays(todayIso, -KINO_RUN)) { x.kinoMissed = true; x.note = [x.note, "im Kino verpasst, später streamen"].filter(Boolean).join(" · "); n++; } });
  if (D.kinoNew && D.kinoNew.some(k => k.start && k.start < addDays(todayIso, -21))) { D.kinoNew = D.kinoNew.filter(k => !k.start || k.start >= addDays(todayIso, -21)); n = n || 0.5; }
  return n;
}
const dDiff = (a, b) => Math.round((new Date(a) - new Date(b)) / 864e5);
function kinoTxt(x){ const d = dDiff(x.kino, todayIso); return d > 1 ? `in ${d} Tagen (${deOf(x.kino)})` : d === 1 ? "ab morgen" : d === 0 ? "ab heute im Kino" : `läuft seit ${-d} Tag${d === -1 ? "" : "en"}`; }
function renderKino(){
  const el = $("#libKino"); if (!el) return;
  const L = kinoList();
  if (libCat !== "film") { el.innerHTML = ""; return; }
  const N = (D.kinoNew || []).slice().sort((a, b) => (a.start || "").localeCompare(b.start || ""));
  const newH = N.length ? `<div class="kh">Neu im Kino (Basel) <small>${N.length} zum Durchsehen</small></div>${N.map((k, i) => `<div class="kn"><span><b>${esc(k.title)}</b><small>${k.start ? "ab " + deOf(k.start) : ""}${k.genre ? " · " + esc(k.genre) : ""}${k.info ? " · " + esc(k.info) : ""}${k.url ? ` · <a href="${esc(k.url)}" target="_blank" rel="noopener">Info</a>` : ""}</small></span><span class="knb"><button type="button" class="btn sm main" data-kwant="${esc(k.title)}">👍 Will ich sehen</button><button type="button" class="x" data-kno="${esc(k.title)}" aria-label="Nicht interessiert">✕</button></span></div>`).join("")}` : "";
  el.innerHTML = `<div class="kino">${newH}<div class="kh">🎟️ Meine Kinoliste <small>${L.length ? "" : "Antippen bei „Neu im Kino“ oder Kinostart beim Film eintragen."}</small></div>${L.map(x => { const d = dDiff(x.kino, todayIso); return `<div class="kr${d <= 0 ? " now" : d <= 7 ? " soon" : ""}" data-id="${esc(x.id)}"><span><b>${esc(x.title)}</b><small>${kinoTxt(x)}</small></span>${d <= 0 ? `<button type="button" class="btn sm main" data-kseen="${esc(x.id)}">Im Kino gesehen</button>` : ""}</div>`; }).join("")}</div>`;
}
function kinoNotice(){
  const m0 = kinoMissed(), m = Math.floor(m0); if (m0) save(null); if (m) { setTimeout(() => toast(`${m} Film${m > 1 ? "e" : ""} im Kino verpasst, jetzt unter Filme → Möchte`), 4500); }
  const nn = (D.kinoNew || []).length; if (nn && new Date(todayIso).getDay() === 4) setTimeout(() => toast(`🎟️ Donnerstag: ${nn} neue Kinostarts in der Bibliothek`), 2500);
  const soon = kinoList().filter(x => { const d = dDiff(x.kino, todayIso); return d >= 0 && d <= 7; });
  if (!soon.length) return;
  try { if (localStorage.getItem("sys_kino") === todayIso) return; localStorage.setItem("sys_kino", todayIso); } catch(e) {}
  const x = soon[0]; setTimeout(() => toast(`🎟️ ${x.title}: ${kinoTxt(x)}`), 2500);
}
const seCat = x => x.cat === "anime" || x.cat === "serie";
const hasSE = x => seCat(x) && (x.season || x.ep || x.seasons);
// Folgen schauen: zählt Folge in der Staffel hoch, trägt XP ein (n Folgen)
const seEps = it => (it.meta && it.meta.seasonEps && it.meta.seasonEps.length) ? it.meta.seasonEps : null;
const seTotal = it => { const e = seEps(it); return e ? e.reduce((a, b) => a + b, 0) : 0; };
const seIndex = it => { const e = seEps(it); if (!e) return it.prog || 0; let n = 0; for (let k = 0; k < (it.season || 1) - 1; k++) n += e[k] || 0; return n + (it.ep || 0); };
function setFromIndex(it, idx){ const e = seEps(it); if (!e) return; let s = 1; while (s < e.length && idx > e[s - 1]) { idx -= e[s - 1]; s++; } it.season = s; it.ep = Math.max(0, Math.min(idx, e[s - 1])); }
function snapUndo(it){ D.libUndo = {id: it.id, before: JSON.stringify(it), logIds: []}; }
function sePanel(x){
  const e = seEps(x), tot = seTotal(x), idx = seIndex(x), s = x.season || 1;
  const pos = e ? `<label>Staffel <select class="in" data-pos="season">${e.map((n, k) => `<option value="${k + 1}"${s === k + 1 ? " selected" : ""}>Staffel ${k + 1} (${n} Folgen)</option>`).join("")}</select></label>
      <label>Zuletzt gesehene Folge <select class="in" data-pos="ep">${Array.from({length: (e[s - 1] || 0) + 1}, (_, k) => `<option value="${k}"${(x.ep || 0) === k ? " selected" : ""}>${k ? "Folge " + k : "noch keine"}</option>`).join("")}</select></label>`
    : `<label>Staffel <input class="in" type="number" min="1" data-pos="season" value="${s}"></label><label>Zuletzt gesehene Folge <input class="in" type="number" min="0" data-pos="ep" value="${x.ep || 0}"></label>`;
  const src = (x.meta ? `<a href="${esc(x.meta.url || "#")}" target="_blank" rel="noopener">${esc(x.meta.src)}: ${esc(x.meta.name || "")}</a>` : (x.metaTried ? "keine Daten gefunden" : "lade Staffeldaten …"))
    + (x.meta || x.metaTried ? ` <button type="button" class="btn sm" data-research="1" title="Mit anderem Suchtitel neu suchen">🔍 ${x.meta ? "Falsche Serie?" : "Nochmal suchen"}</button>` : "");
  return `<div class="full sebox"><div class="seh">Wo bist du gerade? <small>${tot ? `Folge ${idx} von ${tot}` : ""} · Quelle: ${src}</small></div>${tot ? `<div class="bar"><i style="width:${Math.min(100, idx / tot * 100)}%"></i></div>` : ""}<div class="sepos">${pos}</div><small class="pnote">Stand einstellen gibt keine XP. Nutze es, wenn du ungezählt weitergeschaut hast.</small></div>
    <div class="full sebox"><div class="seh">Geschaut <small>gibt XP</small></div><div class="sew"><button type="button" class="btn sm main" data-watch="1">+1 Folge</button><button type="button" class="btn sm" data-watch="2">+2</button><button type="button" class="btn sm" data-watch="3">+3</button><input class="in" type="number" min="1" placeholder="Anzahl" data-many="1"><button type="button" class="btn sm" data-addmany="1">Eintragen</button></div></div>
    ${D.libUndo && D.libUndo.id === x.id ? `<div class="full"><button type="button" class="btn sm" data-undo="1">↶ Letzte Änderung rückgängig</button></div>` : ""}`;
}
async function libMeta(it){
  if (!seCat(it) || it.meta || it.metaTried === todayIso) return;
  it.metaTried = todayIso;
  try {
    const q = encodeURIComponent((it.metaQ || it.title).replace(/\(.*?\)/g, "").trim());
    if (it.cat === "serie") {
      const j = await (await fetch(`https://api.tvmaze.com/singlesearch/shows?q=${q}&embed=episodes`)).json();
      const eps = (j._embedded && j._embedded.episodes || []).filter(x => x.number), per = {};
      eps.forEach(x => per[x.season] = Math.max(per[x.season] || 0, x.number));
      const seasonEps = Object.keys(per).map(Number).sort((a, b) => a - b).map(k => per[k]);
      if (seasonEps.length) it.meta = {src: "TVmaze", name: j.name, url: j.url, seasonEps};
    } else {
      const j = await (await fetch(`https://api.jikan.moe/v4/anime?q=${q}&limit=1`)).json();
      const a = j.data && j.data[0];
      if (a && a.episodes) it.meta = {src: "MyAnimeList", name: a.title, url: a.url, seasonEps: [a.episodes]};
    }
  } catch (err) {}
  if (it.meta) { it.seasons = it.meta.seasonEps.length; it.total = seTotal(it); }
  save(null);
}
function watchEps(it, n){
  snapUndo(it);
  if (seCat(it)) {
    if (seEps(it)) setFromIndex(it, seIndex(it) + n); else { it.season = it.season || 1; it.ep = (it.ep || 0) + n; }
  }
  it.prog = (it.prog || 0) + n;
  if (it.status === "plan" || it.status === "pause") it.status = "dabei";
  const tot = seCat(it) ? seTotal(it) : it.total;
  const fin = tot && (seCat(it) ? seIndex(it) : it.prog) >= tot; if (fin) it.status = "fertig";
  const a = ensureAct(libAct(it));
  if (a && D.actions.some(x => x.name === a)) { const id = uid(); D.log.push({id, d: todayIso, a, n, note: it.title + (seCat(it) ? ` S${it.season} E${it.ep}` : "")}); D.libUndo.logIds.push(id); }
  save(fin ? `Fertig: ${it.title}` : `${it.title}: ${hasSE(it) ? `S${it.season} E${it.ep}` : it.prog + (it.total ? "/" + it.total : "")}`, a ? (D.actions.find(x => x.name === a) || {}).xp * n : 0);
  if (fin) { libOpen = it.id; toast("Fertig! Vergib eine Bewertung."); }
}
function libItem(el){ const li = el.closest(".li"); return li ? D.lib.find(x => x.id === li.dataset.id) : null; }
$("#libKino").addEventListener("click", e => {
  const kw = e.target.closest("[data-kwant],[data-kno]");
  if (kw) {
    const t = kw.dataset.kwant || kw.dataset.kno, k = (D.kinoNew || []).find(x => x.title === t); if (!k) return;
    const snap = JSON.stringify(D);
    D.kinoNew = D.kinoNew.filter(x => x !== k); D.kinoSeen = [...(D.kinoSeen || []), t.toLowerCase()].slice(-500);
    if (kw.dataset.kwant) {
      if (!D.lib.some(x => libKey(x.cat, x.title) === libKey("film", t))) D.lib.push({id: uid(), cat: "film", title: t, status: "plan", prog: 0, total: 0, rating: 0, kino: k.start || todayIso, note: k.genre || "", added: todayIso});
      save(null); offerUndo(`${t} auf deiner Kinoliste`, snap);
    } else { save(null); offerUndo(`${t} ausgeblendet`, snap); }
    return;
  }
  const b = e.target.closest("[data-kseen]");
  if (!b) { const r = e.target.closest(".kr"); if (r) { libOpen = r.dataset.id; libSt = ""; renderLib(); const li = document.querySelector(`#libList .li[data-id="${r.dataset.id}"]`); if (li) li.scrollIntoView({block: "center", behavior: "smooth"}); } return; }
  kinoSeen(b.dataset.kseen);
});
function kinoSeen(id){
  const it = D.lib.find(x => x.id === id); if (!it) return;
  const snap = JSON.stringify(D), a = ensureAct("Im Kino gewesen");
  it.status = "fertig"; it.seenKino = todayIso; libOpen = it.id;
  D.log.push({id: uid(), d: todayIso, a, n: 1, note: it.title});
  // v111: Der Kinobesuch zählt statt des Films zu Hause, nicht zusätzlich
  const m0 = libAct(it), m = m0 === "Film geschaut" ? null : m0; if (m && m !== a) { ensureAct(m); D.log.push({id: uid(), d: todayIso, a: m, n: 1, note: it.title + " (Kino)"}); }
  const xp = (D.actions.find(x => x.name === a) || {}).xp + (m ? (D.actions.find(x => x.name === m) || {}).xp || 0 : 0);
  save(null, xp); offerUndo(`${it.title}: gesehen! Vergib unten eine Bewertung.`, snap);
}
$("#libTabs").addEventListener("click", e => { const b = e.target.closest("[data-lc]"); if (b) { libCat = b.dataset.lc; libOpen = null; renderLib(); } });
$("#libSt").addEventListener("click", e => { const b = e.target.closest("[data-ls]"); if (b) { libSt = b.dataset.ls; renderLib(); } });
$("#libQ").addEventListener("input", e => { libQ = e.target.value.trim().toLowerCase(); renderLib(); });
$("#libList").addEventListener("click", e => {
  const ro = e.target.closest("[data-ro]"); if (ro) { reiheOpen = ro.dataset.ro; renderReihen(); $("#reihen").scrollIntoView({block: "start", behavior: "smooth"}); return; } // v143: Reihe oder Wissensbücher aus der Liste öffnen
  const it = libItem(e.target); if (!it) return;
  if (e.target.closest("[data-wstar]")) { wStar(it.id); return; }
  if (e.target.dataset.plus) { watchEps(it, 1); return; }
  if (e.target.dataset.research) {
    const v = prompt("Suchtitel (am besten der englische Originaltitel):", it.metaQ || it.title); if (v === null || !v.trim()) return;
    it.metaQ = v.trim(); delete it.meta; it.metaTried = null; libMeta(it); return;
  }
  if (e.target.dataset.watch) { watchEps(it, +e.target.dataset.watch); return; }
  if (e.target.dataset.undo) {
    const u = D.libUndo; if (!u || u.id !== it.id) return;
    const before = JSON.parse(u.before); Object.keys(it).forEach(k => delete it[k]); Object.assign(it, before);
    D.log = D.log.filter(l => !u.logIds.includes(l.id)); D.libUndo = null; save("Rückgängig gemacht"); return;
  }
  if (e.target.dataset.addmany) { if (document.activeElement) document.activeElement.blur(); const n = Math.max(1, parseInt(e.target.closest(".led").querySelector("[data-many]").value) || 1); watchEps(it, n); return; }
  if (e.target.dataset.nextseason) {
    it.season = (it.season || 1) + 1; it.ep = 0;
    if (it.seasons && it.season > it.seasons) { it.season = it.seasons; it.status = "fertig"; save("Fertig: " + it.title); toast("Fertig! Vergib eine Bewertung."); }
    else save(`${it.title}: Staffel ${it.season}`);
    return;
  }
  if (e.target.dataset.sess) { const a = ensureAct(it.cat === "parfum" ? "Parfum-Session (riechen, lernen, vergleichen)" : libAct(it)); if (a) addLog(a, todayIso, 1, it.title); return; }
  if (e.target.dataset.libdel) { if (confirm(`„${it.title}“ aus der Bibliothek entfernen?`)) { D.lib = D.lib.filter(x => x !== it); D.libGone = [...(D.libGone || []), libKey(it.cat, it.title)]; save("Entfernt"); } return; }
  if (e.target.closest(".led")) return;
  libOpen = libOpen === it.id ? null : it.id; renderLib();
  if (libOpen === it.id) libMeta(it);
});
$("#libList").addEventListener("change", e => {
  const pit = libItem(e.target), pf = e.target.dataset.pos;
  if (pit && pf) {
    snapUndo(pit);
    if (pf === "season") { pit.season = Math.max(1, Number(e.target.value) || 1); pit.ep = 0; } else pit.ep = Math.max(0, Number(e.target.value) || 0);
    if (pit.status === "plan" && (pit.ep || pit.season > 1)) pit.status = "dabei";
    if (seTotal(pit) && seIndex(pit) >= seTotal(pit)) pit.status = "fertig";
    e.target.blur(); setTimeout(() => save(`${pit.title}: S${pit.season} E${pit.ep}`), 0); return;
  }
  const it = libItem(e.target), f = e.target.dataset.f; if (!it || !f) return;
  if (e.target.dataset.many) return;
  it[f] = ["prog", "total", "rating", "season", "ep", "seasons"].includes(f) ? (Number(e.target.value) || 0) : e.target.value;
  if (f === "status" && e.target.value === "fertig" && it.total) it.prog = it.total;
  const msg = f === "rating" && it.rating ? `★ ${it.rating} für ${it.title}` : "Gespeichert";
  if (f === "status" || f === "rating") e.target.blur();
  setTimeout(() => save(msg), 0);
});
$("#libAdd").addEventListener("submit", e => {
  e.preventDefault(); const t = $("#libT").value.trim(); if (!t) return;
  if (D.lib.some(x => libKey(x.cat, x.title) === libKey(libCat, t))) { toast("Steht schon in der Liste"); return; }
  const it = {id: uid(), cat: libCat, title: t, status: "plan", prog: 0, total: 0, rating: 0, added: todayIso};
  D.lib.push(it); libOpen = it.id; $("#libT").value = ""; save("Hinzugefügt: " + t);
});
$("#libAsk").onclick = async () => {
  const top = D.lib.filter(x => x.cat === libCat && x.rating >= 8).sort((a, b) => b.rating - a.rating).slice(0, 8).map(x => `${x.title} (${x.rating})`);
  const cur = D.lib.filter(x => x.cat === libCat && x.status === "dabei").map(x => x.title).slice(0, 5);
  const q = `Themen-Chat: Empfiehl mir 5 ${LIBCAT[libCat][0]}, die zu mir passen.${top.length ? " Am besten bewertet: " + top.join(", ") + "." : ""}${cur.length ? " Gerade dabei: " + cur.join(", ") + "." : ""} Bitte nichts, was schon in meiner Liste steht, und trag gute Vorschläge nach Rückfrage in meine Watchlist ein.`;
  try { await navigator.clipboard.writeText(q); toast("Frage kopiert. Im Themen-Chat einfügen."); } catch(err) { prompt("Frage kopieren:", q); }
};

// ---------- Wiederherstellen ----------
let cmp = null, cmpFile = null, restSig = "";
const cmpCache = new Map();
function copyList(){
  const L = [], ls = k => { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } };
  ((rettInfo || {}).list || []).forEach((b, i) => L.push({k: "s" + i, src: "Konto, eingefroren", b}));
  devCopies.forEach((b, i) => L.push({k: "d" + i, src: b.name + ", eingefroren", b}));
  remoteBaks.forEach((b, i) => { if (!L.some(x => bakSize(x.b) === bakSize(b) && (x.b.z || x.b.data) === (b.z || b.data))) L.push({k: "r" + i, src: "Konto", b}); });
  const f = ls("sys_frz"), l = ls("sys_bak"), p = ls("sys_pre");
  let up = false; try { up = !!localStorage.getItem("sys_frz_up"); } catch (e) {}
  if (f && !up) L.push({k: "f", src: "dieses Gerät, eingefroren", b: f});
  if (l && !(f && f.data === l.data)) L.push({k: "l", src: "dieses Gerät", b: l});
  if (p) L.push({k: "p", src: "vor dem Zusammenführen", b: p});
  if (cmpFile) L.push({k: "x", src: "Datei " + cmpFile.name, b: cmpFile});
  return L;
}
async function copyData(c){
  const id = (c.b.z || c.b.data || "").slice(-60) + bakSize(c.b); if (!cmpCache.has(id)) cmpCache.set(id, await bakRaw(c.b));
  const raw = cmpCache.get(id); return raw ? normalize(JSON.parse(raw)) : null;
}
const cocLine = p => p.coc.accts ? `${p.coc.accts} Clash-Accounts, ⚒️ ${p.coc.run} laufen, ${p.coc.exp} abgelaufen${p.coc.lastEnd ? ` (zuletzt ${new Date(p.coc.lastEnd).toLocaleString("de-DE", {day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit"})})` : ""}, ${p.coc.empty} leer` : "keine Clash-Accounts";
const lastLine = p => p.last ? `letzter Eintrag ${deOf(p.last.slice(0, 10))}${p.last.slice(10)}` : "";
async function renderRestore(){
  const box = $("#restore"), det = box.closest("details"), si = storeInfo(); if (cmp || !det.open) return;
  const L = copyList(), sig = (baseRaw || "").length + "|" + D.rev + "|" + L.map(c => c.k + bakSize(c.b)).join(); if (sig === restSig) return; restSig = sig;
  const P = profileOf(D), rows = [];
  for (const c of L) { let n = null, m = 0, p = null; try { n = await copyData(c); } catch (e) {} if (n) { m = compareCopy(D, n).filter(x => x.on).length; p = profileOf(n); } rows.push({c, n, m, p}); }
  if (cmp || sig !== restSig) return;
  const max = Math.max(0, ...rows.map(r => r.m));
  box.innerHTML = `<div class="stinfo${si.pct >= 70 ? " warn" : ""}"><span>Speicher im Konto: ${si.kb} KB von 1.024 KB (${si.pct} %) · Daten ${Math.round(si.main / 1024)} KB, Sicherungen ${Math.round(si.baks / 1024)} KB</span><i style="width:${si.pct}%"></i></div>
    <div class="cprow now"><b>Aktueller Stand</b><small>${P.log} Einträge · ${P.tasks} Aufgaben · ${lastLine(P)}<br>${cocLine(P)}</small></div>` +
    (rows.length ? rows.map(({c, n, m, p}) => `<div class="cprow"><b>${esc(c.src)} · ${deOf(String(c.b.d || "").slice(0, 10)) || "ohne Datum"}${m && m === max ? " ⭐" : ""}</b>${n ? `<small>${p.log} Einträge · ${p.tasks} Aufgaben · ${lastLine(p)}<br>${cocLine(p)}</small><span class="${m ? "cpm" : "cpo"}">${m ? `${m} ${m === 1 ? "Unterschied" : "Unterschiede"}: fehlt oder selbst entfernt` : "Nichts daraus fehlt"}</span>` : "<small>nicht lesbar</small>"}<div class="trb"><button class="btn sm${m ? " main" : ""}" type="button" data-cmp="${c.k}"${n ? "" : " disabled"}>Vergleichen</button><button class="btn sm" type="button" data-rest="${c.k}"${n ? "" : " disabled"}>Komplett ersetzen</button></div></div>`).join("") : `<p class="pnote">Noch keine Sicherung. Die erste entsteht beim nächsten Öffnen mit Daten.</p>`) +
    `<div class="trb"><button class="btn sm" type="button" data-cmpfile="1">Datei vergleichen</button>${rettInfo || devCopies.length ? `<button class="btn sm" type="button" data-cmpdrop="1">Eingefrorene Kopien löschen</button>` : ""}</div><p class="pnote">⭐ = größter Unterschied. Selbst gestrichene Aufgaben und gestartete Clash-Pläne zählen bei Kopien von vor dem 23.12. noch mit; ab jetzt merkt sich die App, was wann auf welchem Gerät entfernt wurde. „Vergleichen“ ergänzt nur, was fehlt. Neuere Einträge bleiben.</p>`;
}
$("#restore").closest("details").addEventListener("toggle", () => { restSig = ""; renderRestore(); });
function renderCmp(){
  const G = {}; cmp.items.forEach((x, i) => (G[x.g] = G[x.g] || []).push([x, i]));
  $("#restore").innerHTML = `<b class="cpt">${esc(cmp.src)}: steht dort, fehlt jetzt oder ist anders</b>${cmp.items.length ? "" : `<p class="pnote">Aus dieser Kopie fehlt nichts.</p>`}` + Object.entries(G).map(([g, L]) => `<details class="cpg"${L.length <= 25 ? " open" : ""}><summary>${esc(g)} (${L.length})</summary><button class="x" type="button" data-cmpall="${esc(g)}">alle an/aus</button>${L.map(([x, i]) => `<label class="cpi"><input type="checkbox" data-ci="${i}"${x.on ? " checked" : ""}><span>${esc(x.t)}${x.weg ? `<small>entfernt oder ersetzt am ${new Date(x.weg.at).toLocaleString("de-DE", {day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit"})}, ${esc(x.weg.dev)}</small>` : ""}</span></label>`).join("")}</details>`).join("") +
    `<p class="pnote">Hast du etwas absichtlich gelöscht, nimm den Haken weg. Ohne Haken = der aktuelle Wert bleibt.</p><div class="trb">${cmp.items.length ? `<button class="btn sm main" type="button" data-cmpok="1">Ausgewähltes ergänzen (${cmp.items.filter(x => x.on).length})</button>` : ""}<button class="btn sm" type="button" data-cmpx="1">Zurück</button></div>`;
}
$("#restore").addEventListener("change", e => { const i = e.target.dataset.ci; if (i === undefined) return; cmp.items[+i].on = e.target.checked; const b = $("#restore [data-cmpok]"); if (b) b.textContent = `Ausgewähltes ergänzen (${cmp.items.filter(x => x.on).length})`; });
const cmpBack = () => { cmp = null; restSig = ""; renderRestore(); };
const keepPre = () => { try { localStorage.setItem("sys_pre", JSON.stringify({ d: new Date().toISOString(), n: D.log.length, data: JSON.stringify(D) })); return true; } catch (e) { return confirm("Der Stand davor lässt sich auf diesem Gerät nicht zwischenspeichern. Trotzdem fortfahren?"); } };
$("#restore").addEventListener("click", async e => {
  const ds = e.target.dataset, pick = async k => { const c = copyList().find(x => x.k === k); try { return c && [c, await copyData(c)]; } catch (err) { return null; } };
  if (ds.cmp) { const r = await pick(ds.cmp); if (!r || !r[1]) { toast("Kopie nicht lesbar"); return; } cmp = {src: `${r[0].src} · ${deOf(String(r[0].b.d || "").slice(0, 10))}`, items: compareCopy(D, r[1])}; renderCmp(); return; }
  if (ds.cmpx) return cmpBack();
  if (ds.cmpall) { const L = cmp.items.filter(x => x.g === ds.cmpall), on = !L.every(x => x.on); L.forEach(x => x.on = on); renderCmp(); return; }
  if (ds.cmpok) {
    const L = cmp.items.filter(x => x.on); if (!L.length) { toast("Nichts ausgewählt"); return; }
    if (!safeToWrite() || !keepPre()) return;
    const snap = JSON.stringify(D); let n = 0; L.forEach(x => { try { x.fn(D); n++; } catch (err) {} });
    D = normalize(D); const bad = L.length - n; cmpBack(); await save(null, 0, true); offerUndo(`${n} Dinge ergänzt${bad ? `, ${bad} gingen nicht` : ""}`, snap); return;
  }
  if (ds.cmpfile) { const i = document.createElement("input"); i.type = "file"; i.accept = ".json,application/json"; i.onchange = async () => { const f = i.files[0]; if (!f) return; try { const t = await f.text(), n = normalize(JSON.parse(t)); cmpFile = {name: f.name, d: isoOf(new Date(f.lastModified)), n: n.log.length, data: t}; restSig = ""; renderRestore(); } catch (err) { toast("Datei nicht lesbar"); } }; i.click(); return; }
  if (ds.cmpdrop) {
    if (!confirm("Alle eingefrorenen Kopien im Konto löschen? Erst machen, wenn alles wiederhergestellt ist. Das geht nicht rückgängig.")) return;
    try { await runTransaction(db, async tx => { const sn = await tx.get(ref), up = { rett: { at: new Date().toISOString(), list: [] } }; Object.keys(sn.data() || {}).filter(k => k.startsWith("dev_")).forEach(k => up[k] = deleteField()); tx.set(ref, up, { merge: true }); }); try { localStorage.removeItem("sys_frz"); } catch (err) {} toast("Eingefrorene Kopien gelöscht"); restSig = ""; renderRestore(); } catch (err) { toast("Löschen fehlgeschlagen: " + (err.code || err.message)); }
    return;
  }
  if (!ds.rest) return;
  const r = await pick(ds.rest), n = r && r[1]; if (!n) { toast("Kopie nicht lesbar"); return; }
  if (!confirm(`Diese Sicherung mit ${n.log.length} Einträgen wiederherstellen? Der aktuelle Stand (${D.log.length} Einträge) wird ersetzt. Sicherer ist „Vergleichen“.`)) return;
  if (!keepPre()) return;
  if (!(n.sync && n.sync.priv) && D.sync.priv) n.sync = D.sync;
  D = n; serverLogs = n.log.length; restSig = ""; save("Sicherung wiederhergestellt", 0, true);
});

// ---------- Titel ----------
function titleList(){
  const ex = state.extra; if (!ex) return [];
  const out = [];
  out.push({n: "Der Erwachte", ok: now >= SEASON0, how: "erstes Erwachen am 01.01.2027"});
  ex.badges.forEach(b => out.push({n: b.name, ok: b.ok, how: b.cond}));
  HABITS.forEach(([h]) => { const k = habitStage(h); for (let i = 1; i <= Math.min(6, Math.max(1, k + 1)); i++) out.push({n: `${h}: ${STAGES[i][0]}`, ok: i <= k, how: `Gewohnheit ${h}, ${STAGES[i][1]} Tage`}); });
  D.inv.titles.forEach(t => out.push({n: t, ok: true, how: "aus Lootbox"}));
  D.ibosses.forEach(b => out.push({n: "Bezwinger: " + b.name, ok: ibDamage(b) >= b.hp, how: "Interessen-Boss besiegen"}));
  D.loot.filter(x => x.kind === "titel" && !D.inv.titles.includes(titleName(x.name))).forEach(x => out.push({n: titleName(x.name), ok: false, how: `aus Lootbox (${RAR[x.rarity]})`}));
  return out;
}
function renderTitles(){
  const seen = new Set(), L = titleList().filter(t => { if (t.ok) seen.add(t.n); return true; }).filter((t, i, a) => t.ok ? a.findIndex(x => x.n === t.n && x.ok) === i : !seen.has(t.n) && a.findIndex(x => x.n === t.n) === i);
  const got = L.filter(t => t.ok), lock = L.filter(t => !t.ok);
  $("#titleInfo").textContent = `${got.length} von ${L.length} freigeschaltet`;
  $("#titles").innerHTML = [...got, ...(showAllTitles ? lock : lock.slice(0, 6))].map(t => `<button type="button" class="tt2${t.ok ? "" : " lock"}${D.activeTitle === t.n ? " on" : ""}" ${t.ok ? `data-title="${esc(t.n)}"` : "disabled"} title="${esc(t.how)}">${t.ok ? "" : "🔒 "}${esc(t.n)}${t.ok ? "" : `<small>${esc(t.how)}</small>`}</button>`).join("") + (lock.length > 6 ? `<button type="button" class="tt2" data-more="1">${showAllTitles ? "Weniger" : `🔒 ${lock.length - 6} weitere anzeigen`}</button>` : "");
}
let showAllTitles = false;
$("#titles").addEventListener("click", e => {
  if (e.target.closest("[data-more]")) { showAllTitles = !showAllTitles; renderTitles(); return; }
  const b = e.target.closest("[data-title]"); if (!b) return;
  D.activeTitle = D.activeTitle === b.dataset.title ? "" : b.dataset.title;
  save(D.activeTitle ? "Titel: " + D.activeTitle : "Titel abgelegt");
});

// ---------- Import / Export ----------
$("#expBtn").onclick = () => {
  const blob = new Blob([JSON.stringify(D, null, 1)], {type: "application/json"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob); a.download = `system-backup-${todayIso}.json`;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
};
$("#impBtn").onclick = () => $("#impFile").click();
$("#impFile").addEventListener("change", async e => {
  const f = e.target.files[0]; e.target.value = ""; if (!f) return;
  try {
    const j = JSON.parse(await f.text());
    const n = normalize(j);
    if (!confirm(`Import: ${n.log.length} Log-Einträge, ${n.tasks.length} Aufgaben, ${n.spend.length} Ausgaben.\nDas ersetzt alle aktuellen Daten in der App. Fortfahren?`)) return;
    const keep = D.sync;
    if (!(j.sync && j.sync.priv) && keep && keep.priv) n.sync = keep;
    D = n; serverLogs = n.log.length; save("Import fertig", 0, true);
  } catch (err) { toast("Datei nicht lesbar: " + err.message); }
});

// ---------- Automatisch aktualisieren ----------
const VERSION = "147";
$("#ver").textContent = "Version " + VERSION;
$("#nachOben").addEventListener("click", () => window.scrollTo({top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"}));
async function checkUpdate(){
  try {
    const v = (await (await fetch("version.txt?t=" + Date.now(), {cache: "no-store"})).text()).trim();
    if (v && v !== VERSION && !document.querySelector("#cele.on")) location.reload();
  } catch(e) {}
}
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") checkUpdate(); });
setInterval(checkUpdate, 5 * 60000);

// ---------- Start ----------
initBase($);
dorfui.start({ding, imDorf: zeigeImDorf, ratZeit, ruestK: () => RK[Math.max(0, ruestAn(ratZeit(), D.equip))], zahl: x => ruZ(x, "xp"), ruhmNeu: () => { if ($("#ruhm").classList.contains("on")) zeigeRuhm(); raum.zeichne(); }, get D(){ return D; }, state, get today(){ return todayIso; }, save, toast, offerUndo, esc, uid, addEssenz, lohnZiel, zeigeTier,
  questsAm: d => { const as = namenAm(d); return as.length ? dailyFor(d, false).filter(([, f]) => as.some(f)).length : 0; },
  umland: umlandJetzt, baubar: b => !b.lock && Math.min(b.lvl, BILDER()) > ((dorfStand().s || {})[b.id] || 1),
  hausUrl: (h, wahl) => { const s = dorfStand().s || {}, F = lookFrei(), v = aussehen(Math.max(1, s[h] || s.rathaus || 1), F.g[h], wahl === undefined ? (D.dorf.a || {})[h] : wahl, F.welt); return bildUrl(v.a, h + "_" + v.nr); },
  lookListe: h => { const s = dorfStand().s || {}, F = lookFrei(); return lookWahl(Math.max(1, s[h] || 1), F.g[h], F.welt).map(k => LOOK[k]); }, lookJetzt: h => lookVon(h),
  feiere: L => { celeQ.push(...L); if (!$("#cele").classList.contains("on") && !document.documentElement.classList.contains("bauoffen")) nextCele(); }});
alltag.start({get D(){ return D; }, state, get today(){ return todayIso; }, save, addLog, toast, offerUndo, esc, uid, hasLog, season, find, num, woWeek, woRevText, zielWoche, ygKlemmt: () => (D.yg[+todayIso.slice(0, 4)] || {goals: []}).goals.map(g => [g, ygKlemmt(g, ygCells(g, +todayIso.slice(0, 4)))]).filter(x => x[1])});
regal.start({get D(){ return D; }, state, save, toast, offerUndo, esc, uid, wItems, preis: id => { const it = wAll()[id], p = it && wPrice(it); return p != null ? eur2(p) : ""; }, zumWunsch, raum: () => { if (!raum.an()) return false; raum.geh("samm", "kammer", {tief: true}); return true; }});
analyse.start({get D(){ return D; }, get today(){ return todayIso; }, get log(){ return state.extra ? state.extra.log : null; }, schlaf: sleepMin});
essen.start({get D(){ return D; }, get today(){ return todayIso; }, save, toast, offerUndo, esc, uid});
studium.start({get D(){ return D; }, get today(){ return todayIso; }, save, toast, offerUndo, esc, uid});
// v132 (Entwurf): das neue Layout mit Räumen, Leiste und Menü. Schalter je Gerät, Vorgabe aus
raum.start({get D(){ return D; }, state, get today(){ return todayIso; }, N: DAILY_N, ruestK: () => RK[Math.max(0, ruestAn(ratZeit(), D.equip))], hausUrl: h => { const s = dorfStand().s || {}, F = lookFrei(), v = aussehen(Math.max(1, s[h] || s.rathaus || 1), F.g[h], (D.dorf.a || {})[h], F.welt); return bildUrl(v.a, h + "_" + v.nr); }, ligaHtml: dorfui.ligaHtml, pfadHtml: dorfui.pfadHtml, buchHtml, invKlick, ruhmSeite, ruhmWahl: (tab, zeit) => { if (tab) ruTab = tab; if (zeit) ruZeit = zeit; }, kammer: regal.hier, rueckStand: alltag.rueckStand, neu: () => render()});
$("#layNeu").addEventListener("click", () => raum.schalte(true));
// Jahresziele einer Woche (Montag mo) für den Rückblick
function zielWoche(mo){ const out = []; for (const Y of [+mo.slice(0, 4), +addDays(mo, 6).slice(0, 4)]) for (const g of (D.yg[Y] || {}).goals || []) { const c = ygCells(g, Y).find(x => x.a === mo); if (c && !out.some(o => o.id === g.id)) out.push({id: g.id, ic: g.ic || "🎯", t: g.title, ok: c.done, joker: !!c.joker, text: ygConds(g).map((k, i) => `${c.cnt[i]}/${k.target || 1}`).join(" · ")}); } return out; }
render();
setInterval(() => { if (isoOf(new Date()) !== todayIso) { $("#eDate").value = isoOf(new Date()); render(); } }, 60000);
$("#loot").addEventListener("click", e => { if (e.target.id === "loot" && !$("#chest").classList.contains("open")) { $("#loot").classList.remove("on"); deal = null; } });
