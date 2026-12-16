import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import { getAuth, GoogleAuthProvider, signInWithPopup, signInWithRedirect, getRedirectResult, onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
import { initializeFirestore, persistentLocalCache, persistentMultipleTabManager, doc, onSnapshot, setDoc, serverTimestamp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";
import { firebaseConfig } from "./firebase-config.js";
import { compute, normalize, isoOf, deOf, addDays } from "./engine.js?v=4";
import { renderBase, initBase } from "./base.js?v=4";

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
let ref = null, user = null, loaded = false, showAllTasks = false;

// ---------- Firebase ----------
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
let db;
try { db = initializeFirestore(app, { localCache: persistentLocalCache({ tabManager: persistentMultipleTabManager() }) }); }
catch (e) { db = initializeFirestore(app, {}); }
const provider = new GoogleAuthProvider();
provider.setCustomParameters({ prompt: "select_account" });

getRedirectResult(auth).catch(e => { $("#gateErr").textContent = "Anmeldung fehlgeschlagen: " + (e.code || e.message); });
$("#loginBtn").onclick = async () => {
  $("#gateErr").textContent = "";
  try { await signInWithPopup(auth, provider); }
  catch (e) {
    if (["auth/popup-blocked", "auth/operation-not-supported-in-this-environment", "auth/cancelled-popup-request"].includes(e.code)) await signInWithRedirect(auth, provider);
    else if (e.code !== "auth/popup-closed-by-user") $("#gateErr").textContent = "Anmeldung fehlgeschlagen: " + (e.code || e.message);
  }
};
$("#outBtn").onclick = () => signOut(auth);

let unsub = null;
onAuthStateChanged(auth, u => {
  user = u;
  if (unsub) { unsub(); unsub = null; }
  if (!u) { $("#gate").hidden = false; $("#sync").textContent = "Nicht angemeldet"; return; }
  $("#gate").hidden = true;
  $("#who2").textContent = "Angemeldet als " + (u.email || u.displayName || "Spieler");
  ref = doc(db, "users", u.uid);
  $("#sync").textContent = "Lade Daten …";
  unsub = onSnapshot(ref, { includeMetadataChanges: true }, snap => {
    if (snap.exists()) {
      const raw = snap.data();
      try { D = normalize(typeof raw.data === "string" ? JSON.parse(raw.data) : raw.data); } catch (e) { D = normalize({}); }
    } else D = normalize({});
    loaded = true;
    const pend = snap.metadata.hasPendingWrites, cache = snap.metadata.fromCache;
    const t = new Date();
    $("#sync").innerHTML = pend ? "Speichere …" : cache ? "Offline · wird synchronisiert" : `<b>● Gespeichert</b> · ${pad(t.getHours())}:${pad(t.getMinutes())}`;
    if (!snap.exists() && !cache) toast("Noch keine Daten. Unten: Daten importieren.");
    render();
  }, err => {
    $("#sync").textContent = "Fehler beim Laden: " + (err.code || err.message);
  });
});

async function save(msg, xp) {
  if (!ref) return;
  const before = snapFx();
  render();
  celebrate(before, snapFx(), xp);
  if (msg) toast(msg);
  try { await setDoc(ref, { data: JSON.stringify(D), updated: serverTimestamp(), v: 1 }); }
  catch (e) { toast("Speichern fehlgeschlagen: " + (e.code || e.message)); }
}

let tt = null;
function toast(t) { const el = $("#toast"); el.textContent = t; el.classList.add("on"); clearTimeout(tt); tt = setTimeout(() => el.classList.remove("on"), 2200); }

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
    dDone: state.dDone || 0, met: state.met || 0,
    habits: Object.fromEntries(HABITS.map(([n]) => [n, habitStage(n)]))
  };
}
function fly(text, gold){
  const el = document.createElement("div"); el.className = "xpfly" + (gold ? " gold" : ""); el.textContent = text;
  $("#fx").appendChild(el); setTimeout(() => el.remove(), 1600);
}
function celebrate(a, b, xp){
  if (xp) fly(`+${String(xp).replace(".", ",")} XP`);
  if (!a || !b) return;
  if (b.level > a.level) celeQ.push([`LEVEL ${b.level}`, "Level aufgestiegen. Dein Rathaus wächst.", true]);
  for (const k in b.skills) if (b.skills[k] > a.skills[k]) celeQ.push([`${k} ${b.skills[k]}`, `Skill-Level aufgestiegen`, false]);
  b.badges.filter(n => !a.badges.includes(n)).forEach(n => celeQ.push(["Abzeichen", `„${n}“ freigeschaltet. +1 Truhe`, true]));
  if (b.dDone === DAILY.length && a.dDone < DAILY.length) celeQ.push(["Quest erfüllt", "Alle täglichen Aufgaben geschafft.", false]);
  if (b.met === 4 && a.met < 4) celeQ.push(["Boss besiegt", `Bosskampf der Woche bestanden. +${D.settings.baseGold} € Gold`, true]);
  for (const k in b.habits) if (b.habits[k] > a.habits[k] && b.habits[k] >= 0) celeQ.push([STAGES[b.habits[k]][0], `Gewohnheit „${k}“ erreicht eine neue Stufe.`, false]);
  if (!$("#cele").classList.contains("on")) nextCele();
}
function nextCele(){
  const c = celeQ.shift(); const el = $("#cele");
  if (!c) { el.classList.remove("on"); return; }
  $("#celeT").textContent = c[0]; $("#celeS").textContent = c[1];
  el.classList.toggle("gold", !!c[2]);
  const cols = c[2] ? ["#ffd166","#fff1c2","#ffb300","#7fdcff"] : ["#7fdcff","#3fa9ff","#5dffc2","#e4f2ff"];
  $("#confetti").innerHTML = Array.from({length: 70}, () => `<i style="left:${Math.random()*100}%;--c:${cols[Math.floor(Math.random()*cols.length)]};--d:${(1.6+Math.random()*1.8).toFixed(2)}s;--w:${(Math.random()*.6).toFixed(2)}s;--x:${(Math.random()*160-80).toFixed(0)}px;--r:${(Math.random()*900-450).toFixed(0)}deg"></i>`).join("");
  el.classList.remove("on"); void el.offsetWidth; el.classList.add("on");
  try { navigator.vibrate && navigator.vibrate([30, 40, 60]); } catch(e) {}
  clearTimeout(nextCele.t); nextCele.t = setTimeout(nextCele, 3200);
}
$("#cele").addEventListener("click", () => { clearTimeout(nextCele.t); nextCele(); });

// ---------- Saison und Erwachen ----------
const SEASON0 = new Date(2027, 0, 1);
const lvOf = xp => Math.max(1, Math.floor((1 + Math.sqrt(1 + 0.08 * Math.max(0, xp))) / 2));
const xpFor = L => 50 * L * (L - 1);
const ROMAN = ["","I","II","III","IV","V","VI","VII","VIII","IX","X"];
const find = (rows, label) => rows.find(r => (r[0]||"").trim() === label) || [];
const blocks = s => { const t = String(s||""); const f = (t.match(/█/g)||[]).length; const all = t.length || 10; return Math.round(f / all * 100); };
const RANKS = ["E","D","C","B","A","S"];

function season(){
  const real = now >= SEASON0;
  const on = real || state.preview;
  const n = real ? now.getFullYear() - 2026 : (state.preview ? 1 : 0);
  const start = n ? new Date(2026 + n, 0, 1) : null;
  const rows = [];
  state.lo.forEach(r => rows.push([toDate(r[0]), num(r[5])]));
  state.ta.forEach(r => rows.push([toDate(r[0]), num(r[14])]));
  state.au.forEach(r => rows.push([toDate(r[4]), num(r[5])]));
  const sxp = start ? rows.filter(r => r[0] && r[0] >= start).reduce((s, r) => s + r[1], 0) : 0;
  const total = num(find(state.ch, "Gesamt-XP")[1]);
  const preXP = rows.filter(r => r[0] && r[0] < SEASON0).reduce((s, r) => s + r[1], 0) || total;
  const xp = on ? sxp : total;
  const L = lvOf(xp);
  return {on, real, n, xp, L, cur: xp - xpFor(L), need: xpFor(L + 1) - xpFor(L), prologLv: lvOf(preXP)};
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
    ? `Prolog abgeschlossen mit Level ${s.prologLv}. Titel: „Der Erwachte“. Jedes Jahresende ein weiteres Erwachen.`
    : `Prolog-Level jetzt: ${s.prologLv}. Am 01.01. wird es zu Prestige-Stern 1 und dem Titel „Der Erwachte“.`;
  $("#pvBtn").hidden = s.real;
  $("#pvBtn").textContent = state.preview ? "Vorschau beenden" : "Vorschau: Erwachen ansehen";
  const key = "sys_awake_" + (2026 + s.n);
  let seen = false; try { seen = !!localStorage.getItem(key); } catch(e) {}
  if (s.real && !seen) showAwake(s, key);
  return s;
}
function showAwake(s, key){
  $("#awBody").innerHTML = `<p class="sys" style="color:var(--ice);font-size:20px">[System] Saison ${2026 + s.n} beginnt.</p><p>Prolog abgeschlossen: <b>Level ${s.prologLv}</b>.</p><p>Belohnung: <b style="color:var(--gold)">Prestige-Stern ${s.n}</b> und der Titel <b>„Der Erwachte“</b>.</p><p style="color:var(--dim)">Deine Basis beginnt neu bei Rathaus 1. Gewohnheitstage, Errungenschaften und dein Gesamtlevel bleiben erhalten.</p>`;
  $("#awake").classList.add("on");
  $("#awOk").onclick = () => { $("#awake").classList.remove("on"); if (key) { try { localStorage.setItem(key, "1"); } catch(e) {} } };
  $("#awOk").focus();
}
$("#pvBtn").addEventListener("click", () => {
  state.preview = !state.preview;
  try { localStorage.removeItem("sys_base"); } catch(err) {}
  render();
  if (state.preview) showAwake(season(), null);
});

// ---------- Hauptanzeige ----------
const STATS = [["Körper","STR"],["Geist","INT"],["Auftreten","CHA"],["Disziplin","WIL"]];
const DAILY = [
  ["Bewegung: Training oder Dehnen", a => /training|Dehnen/i.test(a), "Dehnen (10 Min)"],
  ["Tagesplanung gemacht", a => a === "Tagesplanung gemacht", "Tagesplanung gemacht"],
  ["Ein Lernblock (30 Min)", a => a.startsWith("Lernblock"), "Lernblock (30 Min)"],
  ["Ernährungsgewohnheit gehalten", a => a.startsWith("Ernährungsgewohnheit"), "Ernährungsgewohnheit gehalten"],
  ["Abendroutine", a => a.startsWith("Abendroutine"), "Abendroutine (Zähne, Zwischenräume, Gesicht)"]
];

function render(){
  now = new Date(); todayIso = isoOf(now); today = deOf(todayIso);
  const r = compute(D, todayIso);
  Object.assign(state, {ch: r.ch, wo: r.wo, he: r.he, lo: r.lo, ta: r.ta, au: r.au, extra: r.extra});
  const ch = state.ch;
  const lv = find(ch,"Gesamtlevel"), xp = find(ch,"Gesamt-XP"), nx = find(ch,"Bis zum nächsten Level");
  const level = parseInt(lv[1]) || 0;
  const rank = RANKS[Math.min(5, Math.floor(level/10))];
  const [cur, need] = String(nx[2]||"0 / 1").split("/").map(num);
  const pct = need ? Math.min(100, cur/need*100) : 0;
  $("#rank").textContent = rank;
  $("#lvl").textContent = "LV " + level;
  const C = 2*Math.PI*138;
  $("#ring").setAttribute("stroke-dasharray", `${C*pct/100} ${C}`);
  $("#title").textContent = (lv[2] || "") + " · Rang " + rank;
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
  const dq = DAILY.map(([t,f,a]) => [t, todays.some(f), a]);
  const dDone = dq.filter(d => d[1]).length;
  const just = new Set(dq.filter((d, i) => d[1] && lastDaily && !lastDaily[i]).map(d => d[0]));
  lastDaily = dq.map(d => d[1]);
  state.dDone = dDone;
  $("#dqDate").textContent = today;
  $("#daily").innerHTML = dq.map(([t,ok,a]) => `<li class="${ok?"done":""}${just.has(t)?" just":""}" data-a="${esc(a)}" ${ok?"":`role="button" tabindex="0" title="Antippen zum Abhaken"`}><span class="c">${ok?"✓":""}</span><span class="t">${esc(t)}</span><span class="n">${ok?"1/1":"0/1"}</span></li>`).join("");
  $("#dqNote").innerHTML = dDone === DAILY.length ? "<b>Quest abgeschlossen.</b> Alle täglichen Aufgaben erledigt." : `${dDone} von ${DAILY.length} erledigt. Antippen zum Abhaken. Jede Quest zählt, auch die Mini-Version.`;

  // Bosskampf
  const wk = state.wo.slice(1).find(x => { const a = toDate(x[0]), b = toDate(x[1]); const d = new Date(now.getFullYear(), now.getMonth(), now.getDate()); return a && b && d >= a && d <= b; }) || [];
  const G = D.settings.goals;
  const goals = [["Trainings",G.Training,wk[2]],["Lernblöcke",G.Lernblock,wk[3]],["Vortragsübung",G.Vortrag,wk[4]],["Tagesplanungen",G.Planung,wk[5]]];
  const met = goals.filter(g => num(g[2]) >= g[1]).length;
  state.met = met;
  $("#bkDate").textContent = wk[0] ? `${wk[0].slice(0,6)} bis ${wk[1].slice(0,6)}` : "";
  $("#boss").innerHTML = goals.map(([t,g,v]) => {
    const n = num(v), ok = n >= g;
    return `<li class="${ok?"done":""}"><span class="c">${ok?"✓":""}</span><span class="t">${esc(t)}</span><span class="n">${esc(String(v??0))}/${g}</span><div class="mini bar"><i style="width:${Math.min(100,n/g*100)}%"></i></div></li>`;
  }).join("");
  $("#bkNote").innerHTML = `${met} von 4 Zielen erreicht. Belohnung: bis zu <b>${D.settings.baseGold} € Gold</b> und 50 XP für den Rückblick.`;

  // Inventar
  $("#gold").textContent = find(ch,"Restgold")[1] || "–";
  $("#goldRows").innerHTML = [["Verdient","Verdient (max. Obergrenze)"],["Ausgegeben","Ausgegeben"],["Aus Streaks","Bonus aus Streaks"]].map(([l,k]) => `<div class="row"><span>${l}</span><b>${esc(find(ch,k)[1]||"–")}</b></div>`).join("");
  $("#streaks").innerHTML = [["Konsumfrei","Konsumfrei"],["Bewegung","Bewegung (Sport oder Dehnen)"],["Tagesplanung","Tagesplanung"],["Mundart","Mundart"]].map(([l,k]) => { const x = find(ch,k); return `<div class="row"><span>${l}</span><b>${esc(x[1]||0)} Tage <span style="font-size:14px">· Rekord ${esc(x[2]||0)}</span></b></div>`; }).join("") + `<div class="row"><span>Joker</span><b>${esc(find(ch,"Joker genutzt diesen Monat")[1]||"–")}</b></div>`;
  $("#items").innerHTML = [["Truhen verfügbar","Truhen verfügbar"],["Abzeichen","Abzeichen freigeschaltet"],["Bosskämpfe bestanden","Bosskämpfe bestanden"],["Offene Aufgaben","Offen"]].map(([l,k]) => `<div class="row"><span>${l}</span><b>${esc(find(ch,k)[1]||"–")}</b></div>`).join("");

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

  renderSeason();
  renderBase({state, find, num, blocks, season, esc, $});
  renderPath();
  renderEntry();
  renderTasks();
  renderForms();
}

// ---------- Gewohnheitspfad und Errungenschaften ----------
const STAGES = [["Funke",7,"#ffd27a"],["Flamme",21,"#ff9a3c"],["Glut",40,"#ff5a3c"],["Automatik",66,"#5dffc2"],["Meister",100,"#7fdcff"],["Legende",180,"#c084ff"],["Mythos",254,"#ffd166"]];
const HABITS = [
  ["Bewegung","Training, Dehnen oder Beckenboden", a => /training|Dehnen|Beckenboden/i.test(a)],
  ["Tagesplanung","Tagesplanung gemacht", a => a.startsWith("Tagesplanung")],
  ["Lernen","Mindestens ein Lernblock", a => a.startsWith("Lernblock")],
  ["Ernährung","Ernährungsgewohnheit gehalten", a => a.startsWith("Ernährungsgewohnheit")],
  ["Abendroutine","Abendroutine erledigt", a => a.startsWith("Abendroutine")],
  ["Nägel","Tag ohne Nägelkauen", a => a.startsWith("Tag ohne Nägelkauen")]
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
    const auto = s.k >= 3 ? " · Automatik-Check (SRBAI) noch nicht erfasst" : "";
    return `<div class="hb"><div class="t"><b>${esc(name)}</b><span class="st" style="color:${col}">${esc(label)} · ${n} Tage</span></div><div class="pips">${pips}</div><div class="bar"><i style="width:${Math.max(2,pct)}%"></i></div><div class="h">${esc(desc)} · noch ${s.hi - n} Tage bis ${esc(s.nextName)}${streak ? " · Serie " + streak + " Tage" : ""}${auto}</div></div>`;
  }).join("");
  $("#hNote").textContent = "Stufen: Funke 7, Flamme 21, Glut 40, Automatik 66, Meister 100, Legende 180, Mythos 254 Tage, danach alle 100 Tage ein Stern. Die Serie ist nur ein Extra: Ein Aussetzer kostet keine Tage.";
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
  if (!$("#agroups").dataset.built || $("#agroups").dataset.built !== String(D.actions.length)) {
    $("#agroups").innerHTML = SKILLS.map(s => {
      const list = D.actions.filter(a => a.skill === s);
      if (!list.length) return "";
      return `<div class="agrp"><h3>${esc(s)}</h3><div class="agrid">${list.map(a => `<button type="button" class="abtn" data-a="${esc(a.name)}" title="${esc(a.hint||"")}"><span>${esc(a.name)}</span><b>+${a.xp}</b></button>`).join("")}</div></div>`;
    }).join("");
    $("#agroups").dataset.built = String(D.actions.length);
  }
  const ex = state.extra;
  const list = ex ? ex.log.filter(r => r.d === d) : [];
  const xp = list.reduce((s, r) => s + r.xp, 0);
  $("#entryInfo").textContent = (d === todayIso ? "Heute" : deOf(d)) + ` · ${list.length} Einträge · +${Math.round(xp)} XP`;
  $("#dayList").innerHTML = list.map(r => `<li><span>${esc(r.a)}${r.qty !== 1 ? " ×" + String(r.qty).replace(".", ",") : ""}${r.note ? ` <small>· ${esc(r.note)}</small>` : ""}</span><b>+${Math.round(r.xp*10)/10}</b><button class="x" data-del="${esc(r.id)}" title="Eintrag löschen" aria-label="Eintrag löschen">✕</button></li>`).join("");
  $("#eJoker").checked = D.jokers.includes(d);
}
function addLog(a, d, n, note){
  const act = D.actions.find(x => x.name === a);
  const xp = Math.round((act ? act.xp : 0) * (n || 1) * 10) / 10;
  D.log.push({id: uid(), d, a, n, note: note || ""});
  save(a, xp);
}
$("#agroups").addEventListener("click", e => {
  const b = e.target.closest(".abtn"); if (!b) return;
  const n = parseFloat($("#eQty").value) || 1;
  addLog(b.dataset.a, eDate(), n, $("#eNote").value.trim());
  $("#eQty").value = 1; $("#eNote").value = "";
});
$("#dayList").addEventListener("click", e => {
  const id = e.target.dataset.del; if (!id) return;
  const r = D.log.find(x => x.id === id);
  if (r && confirm(`Eintrag „${r.a}“ löschen?`)) { D.log = D.log.filter(x => x.id !== id); save("Eintrag gelöscht"); }
});
$("#eDate").addEventListener("change", renderEntry);
$("#eJoker").addEventListener("change", e => {
  const d = eDate();
  D.jokers = e.target.checked ? [...new Set([...D.jokers, d])] : D.jokers.filter(x => x !== d);
  save(e.target.checked ? "Joker gesetzt" : "Joker entfernt");
});
const dailyHit = e => {
  const li = e.target.closest("li[data-a]"); if (!li || li.classList.contains("done")) return;
  addLog(li.dataset.a, todayIso, 1, "");
};
$("#daily").addEventListener("click", dailyHit);
$("#daily").addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); dailyHit(e); } });

// ---------- Aufgaben ----------
function renderTasks(){
  const ex = state.extra; if (!ex) return;
  const open = ex.tasks.filter(t => !t.done).sort((a, b) => (a.due || "9999") < (b.due || "9999") ? -1 : (a.due || "9999") > (b.due || "9999") ? 1 : (b.frog - a.frog));
  const od = open.filter(t => t.status.startsWith("🔴"));
  const doneToday = ex.tasks.filter(t => t.done === todayIso).length;
  $("#odCount").textContent = `${open.length} offen · ${od.length} überfällig · heute ${doneToday} erledigt`;
  const frog = open.find(t => t.frog);
  $("#frog").innerHTML = frog ? `<b>Hauptquest (Frosch):</b> ${esc(frog.t)} <span style="color:var(--dim)">· Frist ${esc(deOf(frog.due) || "keine")}</span>` : `<b>Kein Frosch gesetzt.</b> <span style="color:var(--dim)">Wähl bei der Tagesplanung eine Hauptquest.</span>`;
  const shown = showAllTasks ? open : open.slice(0, 12);
  $("#taskList").innerHTML = shown.map(t => `<li class="${t.status.startsWith("🔴") ? "od" : ""}"><div><div class="tt${t.frog ? " frog" : ""}">${esc(t.t)}</div><div class="m">${t.due ? "Frist " + deOf(t.due) : "ohne Frist"}${t.moved ? " · " + t.moved + "x verschoben" : ""} · ${esc(t.status)}</div></div><div class="acts"><button class="btn sm" data-t="done" data-id="${esc(t.id)}" title="Erledigt">✓</button><button class="btn sm" data-t="move" data-id="${esc(t.id)}" title="Auf morgen verschieben">+1 Tag</button><button class="x" data-t="del" data-id="${esc(t.id)}" title="Streichen" aria-label="Streichen">✕</button></div></li>`).join("") || `<li><div class="m">Keine offenen Aufgaben.</div></li>`;
  $("#taskMore").hidden = open.length <= 12;
  $("#taskMore").textContent = showAllTasks ? "Weniger anzeigen" : `Alle ${open.length} anzeigen`;
}
$("#taskMore").onclick = () => { showAllTasks = !showAllTasks; renderTasks(); };
$("#taskForm").addEventListener("submit", e => {
  e.preventDefault();
  const t = $("#tText").value.trim(); if (!t) return;
  D.tasks.push({id: uid(), t, due: $("#tDue").value || "", frog: $("#tFrog").checked, moved: 0, done: ""});
  $("#tText").value = ""; $("#tDue").value = ""; $("#tFrog").checked = false;
  save("Aufgabe hinzugefügt");
});
$("#taskList").addEventListener("click", e => {
  const b = e.target.closest("[data-t]"); if (!b) return;
  const t = D.tasks.find(x => x.id === b.dataset.id); if (!t) return;
  if (b.dataset.t === "done") { t.done = todayIso; save("Erledigt: " + t.t); const nt = state.extra.tasks.find(x => x.id === t.id); if (nt) fly(`+${nt.xp} XP`); }
  else if (b.dataset.t === "move") { const base = t.due && t.due > todayIso ? t.due : todayIso; t.due = addDays(base, 1); t.moved = (t.moved || 0) + 1; save("Verschoben auf " + deOf(t.due)); }
  else if (b.dataset.t === "del" && confirm(`„${t.t}“ streichen?`)) { D.tasks = D.tasks.filter(x => x.id !== t.id); save("Gestrichen"); }
});

// ---------- Gold und Truhen ----------
function renderForms(){
  const cats = Object.keys(D.spendFactors);
  if ($("#sCat").options.length !== cats.length) $("#sCat").innerHTML = cats.map(c => `<option>${esc(c)}</option>`).join("");
  const avail = state.extra ? state.extra.chestsAvail : 0;
  $("#cPick").innerHTML = D.chestList.map(c => `<option value="${esc(c.name)}">${esc(c.name)}${c.gold ? ` (+${c.gold} €)` : ""}</option>`).join("");
  $("#chestForm button").disabled = avail <= 0;
}
$("#spendForm").addEventListener("submit", e => {
  e.preventDefault();
  const amt = parseFloat($("#sAmt").value); if (!(amt >= 0)) return;
  D.spend.push({id: uid(), d: todayIso, what: $("#sWhat").value.trim(), cat: $("#sCat").value, amt});
  $("#sWhat").value = ""; $("#sAmt").value = "";
  save("Ausgabe gespeichert");
});
$("#chestForm").addEventListener("submit", e => {
  e.preventDefault();
  const reward = $("#cPick").value;
  if (!confirm(`Truhe öffnen: „${reward}“?`)) return;
  D.chests.push({d: todayIso, reward});
  save("Truhe geöffnet: " + reward);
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
    D = n; save("Import fertig");
  } catch (err) { toast("Datei nicht lesbar: " + err.message); }
});

// ---------- Automatisch aktualisieren ----------
const VERSION = "4";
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
render();
setInterval(() => { if (isoOf(new Date()) !== todayIso) { $("#eDate").value = isoOf(new Date()); render(); } }, 60000);
