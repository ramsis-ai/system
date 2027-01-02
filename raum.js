// v132 (Entwurf, Wunsch Ramsis 30.12.2026): das neue Layout. Statt einer langen Seite gibt es Räume, jeder mit eigener Farbe.
// Unten (am Laptop links) steht eine Leiste mit Dorf, Heute, Eintragen, Aufgaben und Menü. Im Menü ist jeder Bereich aufgelistet.
// Oben steht immer, wo man ist und wohin „Zurück“ führt. Geschaltet wird je Gerät: localStorage sys_lay = "neu", Vorgabe aus.
// Ohne den Schalter bleibt die Seite, wie sie war. Die Bereiche selbst (Regeln, Punkte, Texte) fasst dieses Modul nicht an:
// Es blendet nur ein und aus, was zum gewählten Raum gehört, und setzt die Reihenfolge.
import { AN as ESSEN_AN } from "./essen.js?v=147";
let X = null, ort = {r: "dorf", s: "dorf"}, weg = [], rollen = {}, tiefe = 0, beob = null, fertig = false;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)], H = document.documentElement, KEY = "sys_lay";
export const an = () => H.classList.contains("neu");
const breit = () => matchMedia("(min-width:1000px)").matches, esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));

// Zeichen für Räume ohne Gebäude
const abz = innen => `<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="5" y="5" width="54" height="54" rx="16" style="fill:color-mix(in srgb,var(--rf) 78%,#101828);stroke:color-mix(in srgb,var(--rf) 35%,#05080f)" stroke-width="3"/><path d="M11 24c0-8 5-13 13-13h16c8 0 13 5 13 13v2c-11-5-31-5-42 0z" fill="#fff" opacity=".2"/>${innen}</svg>`;
const Z = {
  plus: `<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="29" fill="#ffd166" stroke="#7a4a08" stroke-width="3"/><circle cx="32" cy="29" r="24" fill="#ffe7a3" opacity=".55"/><path d="M32 17v30M17 32h30" stroke="#5a3404" stroke-width="8" stroke-linecap="round"/></svg>`,
  liste: `<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="9" y="6" width="46" height="52" rx="9" fill="#f6e7c4" stroke="#7a5a2a" stroke-width="3"/><path d="M20 22l4 4 7-8M20 38l4 4 7-8" fill="none" stroke="#2f9e5b" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M37 23h10M37 39h10" stroke="#7a5a2a" stroke-width="5" stroke-linecap="round"/></svg>`,
  // Abzeichen in der Farbe des Raums (--rf), die Zeichnung darauf in Creme
  haus: abz(`<path d="M13 33 32 16l19 17" fill="none" stroke="#fff8e6" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M19 32v16h26V32L32 21z" fill="#fff8e6"/><rect x="28" y="38" width="8" height="10" rx="2" fill="#1a2233"/>`),
  sonne: abz(`<circle cx="32" cy="32" r="9" fill="#fff8e6"/><g stroke="#fff8e6" stroke-width="4.5" stroke-linecap="round">${[0, 1, 2, 3, 4, 5, 6, 7].map(i => `<path d="M32 17v-4" transform="rotate(${i * 45} 32 32)"/>`).join("")}</g>`),
  fahne: abz(`<path d="M22 16v33M16 49h12" fill="none" stroke="#fff8e6" stroke-width="4.5" stroke-linecap="round"/><path d="M24 18h22l-6 7.5 6 7.5H24z" fill="#fff8e6"/>`),
  pokal: abz(`<path d="M22 16h20v9c0 8-4 13-10 13s-10-5-10-13z" fill="#fff8e6"/><path d="M22 19h-6c0 7 3 10.5 8 10.5M42 19h6c0 7-3 10.5-8 10.5M32 38v6M24 48h16" fill="none" stroke="#fff8e6" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>`),
  podest: abz(`<g fill="#fff8e6"><rect x="15" y="31" width="10.5" height="18" rx="2"/><rect x="26.75" y="21" width="10.5" height="28" rx="2"/><rect x="38.5" y="36" width="10.5" height="13" rx="2"/></g><circle cx="32" cy="15" r="3.5" fill="#fff8e6"/>`),
  stufen: abz(`<path d="M14 48h9v-8h9v-8h9v-8h9" fill="none" stroke="#fff8e6" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M41 15l1.8 3.7 4 .6-2.900 2.8.7 4L41 24.2l-3.6 1.900.7-4-2.900-2.8 4-.6z" fill="#fff8e6"/>`),
  figur: abz(`<circle cx="32" cy="24" r="8.5" fill="#fff8e6"/><path d="M16 50c0-10 7-15 16-15s16 5 16 15z" fill="#fff8e6"/>`),
  buch: abz(`<path d="M32 22c-5-4-11-4.5-17-3.5v25c6-1 12-.5 17 3.5 5-4 11-4.5 17-3.5v-25c-6-1-12-.5-17 3.5z" fill="#fff8e6"/><path d="M32 22v25" stroke="#1a2233" stroke-width="2.5"/>`),
  muenze: abz(`<circle cx="32" cy="32" r="16" fill="#fff8e6"/><circle cx="32" cy="32" r="10.5" fill="none" stroke="#1a2233" stroke-width="2.5" opacity=".75"/><path d="M32 26.5v11" stroke="#1a2233" stroke-width="3" stroke-linecap="round" opacity=".75"/>`),
  herz: abz(`<path d="M32 49C19 40 14 33 14 26.5 14 21 18 17 23 17c3.5 0 6.5 2 9 5.5C34.5 19 37.5 17 41 17c5 0 9 4 9 9.5C50 33 45 40 32 49z" fill="#fff8e6"/>`),
  turm: abz(`<path d="M20 49V29h-3V16h6v5h5v-5h8v5h5v-5h6v13h-3v20z" fill="#fff8e6"/><path d="M27.5 49v-8a4.5 4.5 0 0 1 9 0v8z" fill="#1a2233"/>`),
  rad: abz(`<g fill="#fff8e6">${[0, 1, 2, 3, 4, 5, 6, 7].map(i => `<rect x="28.5" y="13" width="7" height="10" rx="2" transform="rotate(${i * 45} 32 32)"/>`).join("")}<circle cx="32" cy="32" r="13"/></g><circle cx="32" cy="32" r="5.5" fill="#1a2233"/>`),
  menu: `<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="#cdbfff" stroke="#3b2a78" stroke-width="3">${[0, 1, 2, 3].map(i => `<rect x="${8 + i % 2 * 26}" y="${8 + (i >> 1) * 26}" width="22" height="22" rx="6"/>`).join("")}</g></svg>`
};
// Räume. S = Seiten: id, n = Name, E = Einheiten [Selektor, Spalte am Laptop, "b" = nur am Laptop], br = Spaltenbreiten in Zwölfteln,
// aus = Teile, die auf dieser Seite fehlen, w = Suchwörter fürs Menü, i = eigenes Zeichen für die Kachel
const RAUM = {
  dorf: {n: "Dorf", z: "haus", haus: "rathaus", f: "#6fdc8c", t: "d", k: "Deine Basis und ihre Gebäude", S: [
    {id: "dorf", n: "Dorf", E: [["#base", 0], ["#rmJetzt", 1], ["#rmGeb", 1, "b"], ["#hbar", 0], ["#events", 0, "b"]], br: [8, 4], w: "Basis Gebäude Zeitalter Umland Deko Bewohner Rathaus Ausbau"}]},
  heute: {n: "Heute", z: "sonne", haus: "dojo", f: "#ffb26b", t: "h", k: "Tagesplan, Quests, Gewohnheiten und Rückblick", S: [
    {id: "plan", n: "Plan", E: [["#hbar", 0], ["#dayplan", 0], ["#quests>.panel:nth-child(1)", 1], ["#woop", 1]], br: [7, 5], w: "Tagesplan Tägliche Quest Session Frosch Prioritäten Ablauf Stolz Tagebuch"},
    {id: "woche", n: "Woche", E: [["#quests>.panel:nth-child(2)", 0], ["#events", 1]], br: [6, 6], w: "Bosskampf der Woche Zusatzquest Events Zielbalance"},
    {id: "gewohn", n: "Gewohnheiten", E: [["#path>.panel:nth-child(1)", 0], ["#sleep", 1], ["#trig", 1]], br: [7, 5], w: "Gewohnheitspfad Automatik Schlaf Aufstehen Trigger Impuls Recovery"},
    {id: "rueck", n: "Rückblick", E: [["#rmRb", 0]], w: "Rückblick Tagesabschluss Wochenrückblick Monatsrückblick System-Check Tagebuch Stolz Chronik"}]},
  ein: {n: "Eintragen", z: "plus", f: "#5fe0c8", t: "e", k: "Alles, was du festhältst", S: [
    {id: "akt", n: "Aktionen", E: [["#rmGrp", 0], ["#entry", 0]], w: "Eintragen Aktion Training Lernblock Log XP Joker Notiz eigene Aktion"},
    {id: "koerper", n: "Körper", E: [["#body", 0], ["#brunsec", 1], ["#sleep", 1]], br: [7, 5], w: "Gewicht Körperdaten Garmin Brunnen activePoints Schlaf"},
    {id: "geld", n: "Ausgaben", E: [["#inv>.panel:nth-child(1)", 0], ["#banksec", 1]], br: [6, 6], w: "Ausgabe Gold Budget Betrag Bank"}]},
  auf: {n: "Aufgaben", z: "liste", f: "#6fb6ff", t: "a", k: "Was zu tun ist", S: [
    {id: "auf", n: "Aufgaben", E: [["#taskp", 0], ["#dayplan", 1, "b"]], br: [7, 5], w: "Aufgabe Frist Frosch Unterziele suchen wiederholen erledigt"}]},
  menu: {n: "Menü", z: "menu", f: "#b9a8ff", t: "m", k: "Alle Bereiche auf einen Blick", S: [{id: "menu", n: "Menü", E: [["#rmMenu", 0]], w: ""}]},
  ziele: {n: "Ziele", z: "fahne", bild: "img/denk/gipfel_8.webp?b=2", f: "#ffd166", t: "z", k: "Jahresziele, Studium und Fahrplan", S: [
    {id: "jahr", n: "Jahresziele", E: [["#ygsec", 0]], w: "Jahresziele Etappen Denkmal Baum Berg Rednerbühne Wochen Kästchen"},
    {id: "stud", n: "Studium", E: [["#studsec", 0]], w: "Studium Türme Lernen Ziegel Fach Thema Prüfung Abgabe Vortrag Deadline"},
    {id: "fahr", n: "Fahrplan", E: [["#roadsec", 0]], w: "Fahrplan Termine Neu im System Ideen"}]},
  arena: {n: "Arena", z: "pokal", haus: "arena", f: "#ff7a8a", t: "k", k: "Bosse, Liga, Fleißpfad und Events", S: [
    {id: "kampf", n: "Bosse", E: [["#iboss", 0], ["#quests>.panel:nth-child(2)", 1]], br: [7, 5], w: "Monatsboss Interessen-Boss Wochenboss Bosskampf Revanche"},
    {id: "liga", n: "Liga", i: "podest", E: [["#rmLiga", 0]], w: "Liga Tabelle Spieltag Aufstieg Geister Platz aussetzen"},
    {id: "pfad", n: "Fleißpfad", i: "stufen", E: [["#rmPfad", 0]], w: "Fleißpfad Punkte Belohnung Etappe Level Stufe"},
    {id: "events", n: "Events", E: [["#events", 0]], w: "Events Vollmond Monatsfinale Saison Zielbalance Interessen"},
    {id: "ruhm", n: "Ruhmeshalle", E: [["#rmRuhm", 0]], w: "Ruhmeshalle Du gegen dich Siege Bestwerte Rekorde"}]},
  held: {n: "Held", z: "figur", held: 1, f: "#c79bff", t: "c", k: "Charakter, Werte, Inventar und Shop", S: [
    {id: "char", n: "Charakter", E: [["#hq", 0]], aus: ["#hq .panel>h3", "#skills", "#invTabs", "#invGrid", "#invNote", "#shop", "#lootEdit"], w: "Charakter Rüstung Rüstkammer Lootbox Aussehen Umhang Waffe"},
    {id: "titel", n: "Titel", E: [["#titlesec", 0]], w: "Titel tragen Name Anrede"},
    {id: "werte", n: "Werte", E: [["#hero", 0], ["#hq", 0], ["#stats", 1], ["#season", 1]], br: [6, 6], aus: ["#hq .panel>h2", "#hq .hqgrid", "#hq .panel>h3", "#invTabs", "#invGrid", "#invNote", "#shop", "#lootEdit"], w: "Werte Fertigkeiten Level Rang XP Saison Prestige Statistik"},
    {id: "inv", n: "Inventar", E: [["#hq", 0]], aus: ["#hq .panel>h2", "#hq .hqgrid", "#skills", "#hq .panel>h3:nth-of-type(2)", "#shop", "#lootEdit"], w: "Inventar Begleiter Reittiere Tiere Deko Skins Gewinne"},
    {id: "buch", n: "Sammelbuch", i: "buch", E: [["#rmBuch", 0]], w: "Sammelbuch Begleiter Reittiere Tiere Paare fehlt Umriss Rüstung Deko"},
    {id: "shop", n: "Shop", E: [["#hq", 0]], aus: ["#hq .panel>h2", "#hq .hqgrid", "#skills", "#hq .panel>h3:nth-of-type(1)", "#invTabs", "#invGrid", "#invNote"], w: "Shop Essenz Seelensteine kaufen Tiere Deko Rüstung Lootbox-Inhalte"},
    {id: "erfolg", n: "Erfolge", E: [["#path>.panel:nth-child(2)", 0], ["#inv>.panel:nth-child(2)", 1], ["#inv>.panel:nth-child(3)", 1]], br: [7, 5], w: "Errungenschaften Sterne Streaks Erfolge Abzeichen Rekord"}]},
  samm: {n: "Sammlung", z: "buch", haus: "wunder", f: "#ff9bd6", t: "s", k: "Bibliothek, Wunschliste, Wunderkammer", S: [
    {id: "bib", n: "Bibliothek", E: [["#lib", 0]], w: "Bibliothek Watchliste Anime Manga Serien Filme Bücher Kino Reihen"},
    {id: "wunsch", n: "Wunschliste", E: [["#wishsec", 0]], w: "Wunschliste Sparziele Parfum Brettspiel Kleidung kaufen 48 Stunden"},
    {id: "kammer", n: "Wunderkammer", E: [["#rmKam", 0]], w: "Wunderkammer Regal Parfüm Brettspiele Duft Flakon"}]},
  geld: {n: "Geld", z: "muenze", haus: "schatz", f: "#c9e265", t: "g", k: "Gold, Ausgaben und Bank", S: [
    {id: "gold", n: "Gold", E: [["#inv>.panel:nth-child(1)", 0], ["#banksec", 1]], br: [6, 6], w: "Gold Ausgaben Budget Monat Bank Konto Fixkosten"},
    {id: "wunsch", n: "Wunschliste", E: [["#wishsec", 0]], w: "Wunschliste Gold-Konto sparen"}]},
  koerper: {n: "Körper", z: "herz", haus: "halle", f: "#6fe3ff", t: "b", k: ESSEN_AN ? "Essen, Körperdaten, Auswertung und Schlaf" : "Körperdaten, Auswertung und Schlaf", S: [
    {id: "essen", n: "Essen", E: [["#essen", 0]], w: "Essen Ernährung Kalorien Eiweiß Makros Mahlzeit Frühstück Mittag Abend Snack Foto MyFitnessPal"},
    {id: "daten", n: "Körperdaten", E: [["#body", 0], ["#brunsec", 1]], br: [7, 5], w: "Körperdaten Gewicht Ernährung Training Garmin Renpho Brunnen activePoints Schritte"},
    {id: "ausw", n: "Auswertung", E: [["#auswertung", 0]], w: "Auswertung Analyse Gesundheit Verbrauch Kalorien Gewicht Eiweiß Schlaf Training Trend Zusammenhang"},
    {id: "schlaf", n: "Schlaf", E: [["#sleep", 0], ["#trig", 1]], br: [6, 6], w: "Schlaf Aufstehen Bett Handyfrei Trigger"}]},
  clash: {n: "Clash", z: "turm", haus: "festung", f: "#e3b07a", t: "x", k: "Clash-Zentrale", S: [{id: "clash", n: "Clash-Zentrale", E: [["#cocsec", 0]], w: "Clash Kriegsfestung Bauarbeiter Clankrieg CWL Liga Angriffe Events"}]},
  system: {n: "System", z: "rad", haus: "radio", f: "#a9b7c9", t: "y", k: "Einstellungen, Backup und Neues", S: [
    {id: "sys", n: "System", E: [["#rmSys", 0], ["footer.band", 0], ["#roadsec", 1]], br: [6, 6], w: "Einstellungen Layout Ton Backup Import Abmelden Verbindung Sicherungen Version Chronik Neu im System"},
    {id: "start", n: "Startseite", E: [["#rmAnp", 0]], w: "Startseite Home Bildschirm bearbeiten anpassen Kacheln Leiste Reihenfolge"}]}
};
if (!ESSEN_AN) RAUM.koerper.S = RAUM.koerper.S.filter(s => s.id !== "essen"); // v146
const LEISTE = ["dorf", "heute", "ein", "auf", "menu"], MEHR = ["ziele", "arena", "held", "samm", "geld", "koerper", "clash", "system"], ALLE = [...LEISTE, ...MEHR];
export const plan = () => RAUM; // für Tests: Jeder Bereich der Seite muss in einem Raum stehen
const seiteVon = o => RAUM[o.r].S.find(s => s.id === o.s) || RAUM[o.r].S[0];
// Startseite zum Selberbauen (v140, Wunsch Ramsis 31.12.2026): welche Kacheln im Dorf stehen, welche Räume in der Leiste und was die Tagesleiste zeigt. Je Gerät gemerkt, localStorage sys_start
const ORTE = ALLE.filter(r => r !== "menu").flatMap(r => RAUM[r].S.map(s => r + ":" + s.id)).filter(z => !["dorf:dorf", "geld:wunsch", "system:start"].includes(z)), VORGABE = {k: ["ziele:jahr", "arena:liga", "arena:pfad", "held:char"], l: LEISTE.slice(0, 4), h: []}, HB = [["dayplan", "Tagesplan"], ["quests", "Tägliche Quest"], ["woop", "Session"]], KMAX = 8, LMAX = 4;
const seite = z => { const [r, s] = z.split(":"), R = RAUM[r], S = R.S.find(x => x.id === s); return {f: R.f, bild: Z[S.i || R.z], n: z === "held:char" ? "Held" : z === "heute:plan" ? "Tagesplan" : R.S.length > 1 ? S.n : R.n, raum: R.n}; };
let eigenW = null;
function wahl(){
  if (eigenW) return eigenW; let x = {}; try { x = JSON.parse(localStorage.getItem("sys_start") || "{}") || {}; } catch (e) {}
  const rein = (L, da, max, vor) => Array.isArray(L) ? [...new Set(L)].filter(y => da.includes(y)).slice(0, max) : vor;
  return eigenW = {k: rein(x.k, ORTE, KMAX, VORGABE.k), l: rein(x.l, ALLE.filter(r => r !== "menu"), LMAX, VORGABE.l), h: rein(x.h, HB.map(y => y[0]), 3, VORGABE.h)};
}
const leisteJ = () => [...wahl().l, "menu"];
function merke(neu){ eigenW = neu; try { if (neu) localStorage.setItem("sys_start", JSON.stringify(neu)); else localStorage.removeItem("sys_start"); } catch (e) {} leiste(); stell(); zeichne(); }
const bild = r => Z[RAUM[r].z] || "";
function platz(r){
  const R = RAUM[r];
  let u = R.bild || ""; try { if (R.haus) u = X.hausUrl(R.haus); else if (R.held) u = `img/held/${X.ruestK()}_t.webp?b=8`; } catch (e) {}
  return u ? `<img src="${esc(u)}" alt=""${R.haus ? ' class="rm-haus"' : ""}>` : bild(r);
}

// ---------- Gerüst: Kopf, Leiste, Raumkopf, Reiter und die eigenen Bereiche. Steht immer im Dokument, sichtbar nur im neuen Layout ----------
function baue(){
  if (fertig) return; fertig = true;
  document.body.insertAdjacentHTML("beforeend", `
<header id="rmKopf" class="rm-nur"><button type="button" id="rmZur" data-rmzur hidden></button><button type="button" id="rmIch" data-rmgeh="held:char" aria-label="Zum Helden"><i></i><b></b></button><span id="rmWo"></span><span id="rmGeld"></span><em id="rmXp" role="img"><u></u></em></header>
<nav id="rmDock" class="rm-nur" aria-label="Bereiche"><div class="rm-rk"><button type="button" data-rmgeh="held:char"><i></i><span><b></b><small></small><em><u></u></em></span></button></div><div class="rm-d5"></div><div class="rm-dm"></div><div class="rm-rf"></div></nav>
<div class="band rm-nur rmb" id="rmBanner"></div>
<nav class="band rm-nur rmb" id="rmTabs" aria-label="Seiten in diesem Raum"></nav>
<div class="band rm-nur rmb" id="rmJetzt"></div>
<div class="band rm-nur rmb" id="rmGeb"><h3 class="rm-h">Gebäude <small>Klick zeigt mehr, der Pfeil führt hin</small></h3></div>
<nav class="band rm-nur rmb" id="rmGrp" aria-label="Aktionen eingrenzen"></nav>
<div class="band rm-nur rmb" id="rmMenu"><div class="rm-held"></div><input class="in" id="rmSuch" type="search" placeholder="🔍 Wohin? Zum Beispiel Gewicht, Boss oder Backup" aria-label="Bereich suchen" autocomplete="off"><div id="rmFund" hidden></div><div class="rm-kacheln"></div></div>
<div class="band rm-nur rmb" id="rmLiga"><div class="panel"><div id="rmLigaB"></div></div></div>
<div class="band rm-nur rmb" id="rmPfad"><div class="panel"><div id="rmPfadB"></div></div></div>
<div class="band rm-nur rmb" id="rmRb"></div>
<div class="band rm-nur rmb" id="rmRuhm"><div class="panel"><div id="rmRuhmB"></div></div></div>
<div class="band rm-nur rmb" id="rmBuch"><div class="panel"></div></div>
<div class="band rm-nur rmb" id="rmKam"></div>
<div class="band rm-nur rmb" id="rmAnp"><div class="panel"></div></div>
<div class="band rm-nur rmb" id="rmSys"><div class="panel"><h3 class="rm-h">Einstellungen</h3><div class="rm-sy"></div></div></div>`);
  document.addEventListener("click", e => {
    const an_ = e.target.closest("[data-rman]"); if (an_) { anpass(an_.dataset.rman); return; }
    const g = e.target.closest("[data-rmgeh]"); if (g) { const [r, s] = g.dataset.rmgeh.split(":"); geh(r, s, {oben: !!g.closest("#rmDock"), tief: !!g.closest(".rm-j")}); return; }
    if (e.target.closest("[data-rmzur]")) { zurueck(); return; }
    const l = e.target.closest("[data-rmlay]"); if (l) { schalte(l.dataset.rmlay === "1"); return; }
    if (e.target.closest("[data-rmton]")) { const b = $("#tonBtn"); if (b) b.click(); zeichne(); return; }
    if (e.target.closest("[data-rmalle]")) { H.classList.toggle("rm-alleb"); zeichne(); return; }
    const gr = e.target.closest("[data-rmgrp]"); if (gr) { grp = gr.dataset.rmgrp; grpVor = ""; zeichne(); }
  });
  // Bank und Brunnen (v141): im neuen Layout ihr Bereich auf der Seite statt des Fensters
  document.addEventListener("click", e => {
    if (!an()) return; const t = e.target.closest('[data-alltag="bank:"],[data-alltag="brunnen:"]'); if (!t) return; e.stopPropagation(); e.preventDefault();
    const bank = t.dataset.alltag === "bank:", el = $(bank ? "#banksec" : "#brunsec"), rollen = () => el.scrollIntoView({block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"});
    if ($("#dlg").contains(t)) $("#dlg").classList.remove("on"); if (!el.getClientRects().length) geh(bank ? "geld" : "koerper", bank ? "gold" : "daten", {tief: true}); rollen();
  }, true);
  // Liga, Fleißpfad und (v140) die Ruhmeshalle sind im neuen Layout eigene Seiten der Arena, nicht mehr ein Fenster
  document.addEventListener("click", e => {
    if (!an()) return; const t = e.target.closest("[data-ruhm],[data-ruhmz]"); if (!t) return; e.stopPropagation(); e.preventDefault(); const k = t.dataset.ruhm, im = !!t.closest("#rmRuhm");
    if (k === "liga" || k === "pfad") { geh("arena", k, {tief: true}); return; }
    X.ruhmWahl(k, t.dataset.ruhmz); if (!im) { geh("arena", "ruhm", {tief: true}); return; } zeichne(); const n = $("#rmRuhmB " + (k ? `[data-ruhm=${k}]` : `[data-ruhmz=${t.dataset.ruhmz}]`)); if (n) n.focus({preventScroll: true});
  }, true);
  $("#rmBuch").addEventListener("click", e => X.invKlick(e)); leiste();
  $("#rmSuch").addEventListener("input", suche);
  addEventListener("popstate", e => { const z = e.state && e.state.rm; if (!z || !an() || !RAUM[z.r]) return; rollen[ort.r + ":" + ort.s] = scrollY; ort = z; weg = e.state.weg || []; tiefe = e.state.n || 0; stell(); zeichne(); scrollTo(0, rollen[ort.r + ":" + ort.s] || 0); });
  document.addEventListener("keydown", e => {
    if (!an() || !breit() || e.ctrlKey || e.metaKey || e.altKey || e.key.length !== 1) return;
    if (e.target.closest && e.target.closest("input,textarea,select,[contenteditable]")) return;
    if (H.classList.contains("bauoffen") || $$("#dlg,#ruhm,#chronik,#regal:not(.hier),#regS,#tierV,#heute,#awake,#cele,#loot,#tidy,#gate").some(x => x.getClientRects().length)) return;
    const k = e.key.toLowerCase(), r = ALLE.find(x => RAUM[x].t === k); if (r) { e.preventDefault(); geh(r, "", {oben: true}); return; }
    const T = RAUM[ort.r].S; if (/[1-9]/.test(k) && T[+k - 1]) { e.preventDefault(); geh(ort.r, T[+k - 1].id); }
  });
  // Springt die App zu einem Bereich, der gerade nicht zu sehen ist, wechselt erst der Raum
  const alt = Element.prototype.scrollIntoView;
  Element.prototype.scrollIntoView = function(o){ if (an() && !this.getClientRects().length) { const z = ortVon(this); if (z) geh(z.r, z.s, {tief: true}); zeigGruppe(this); } return alt.call(this, o); };
  if (window.ResizeObserver) beob = new ResizeObserver(() => mauer());
  let war = breit(); addEventListener("resize", () => { if (an() && war !== breit()) { war = breit(); stell(); zeichne(); return; } mauer(); if (an()) kopf(); });
  const sy = $("#sync"); if (sy && window.MutationObserver) new MutationObserver(() => { if (an()) kopf(); }).observe(sy, {childList: true, characterData: true, subtree: true});
}
// In welchem Raum steht ein Element? Der aktuelle Raum zuerst, dann die Leiste, dann der Rest
function ortVon(el){
  for (const r of [ort.r, ...ALLE.filter(x => x !== ort.r)]) for (const S of RAUM[r].S) {
    if (S.E.some(([sel, , nur]) => { const u = !nur && $(sel); return u && (u.contains(el) || el.contains(u) && el.matches("section")); }) && !(S.aus || []).some(a => $$(a).some(x => x.contains(el)))) return {r, s: S.id};
  }
  return null;
}

// ---------- Wechsel ----------
export function geh(r, s, o = {}){
  const R = RAUM[r]; if (!R || !X) return; const S = R.S.find(x => x.id === s) || R.S[0];
  if (!an()) return;
  const vor = ort, gleich = vor.r === r && vor.s === S.id; rollen[vor.r + ":" + vor.s] = scrollY;
  if (o.oben || leisteJ().includes(r) && !o.tief) weg = []; else if (vor.r !== r) weg = [...weg.filter(z => z.r !== r), vor];
  ort = {r, s: S.id}; stell(); zeichne(); if (!gleich) { scrollTo(0, 0); H.classList.remove("rm-wechsel"); void H.offsetWidth; H.classList.add("rm-wechsel"); }
  try { if (vor.r === r) history.replaceState({rm: ort, weg, n: tiefe}, ""); else history.pushState({rm: ort, weg, n: ++tiefe}, ""); } catch (e) {}
}
function zurueck(){
  if (weg.length && tiefe > 0 && history.state && history.state.rm) { history.back(); return; }
  const z = weg.pop() || {r: "menu", s: "menu"}; rollen[ort.r + ":" + ort.s] = scrollY; ort = z; stell(); zeichne(); scrollTo(0, rollen[z.r + ":" + z.s] || 0);
  try { history.replaceState({rm: ort, weg, n: tiefe}, ""); } catch (e) {}
}
// Setzt, was im aktuellen Raum zu sehen ist, und in welcher Reihenfolge
function stell(){
  $$(".rm-an,.rm-teil,.rm-aus,.rm-breit").forEach(e => { e.classList.remove("rm-an", "rm-teil", "rm-aus", "rm-breit"); ["order", "--rms", "--rmw", "--rmr"].forEach(p => e.style.removeProperty(p)); });
  if (beob) beob.disconnect();
  // Am Laptop steht die Übersicht der Gebäude neben dem Dorf, sonst (und im alten Layout) darunter wie bisher. Die Wunderkammer zieht als Seite ein
  const karten = $("#bcards"), da = an() && breit() ? $("#rmGeb") : $("#base"); if (karten.parentElement !== da) da.append(karten); X.kammer(an() && ort.r === "samm" && ort.s === "kammer" ? $("#rmKam") : null);
  if (!an()) { ["raum", "rmseite", "rmweg"].forEach(k => delete H.dataset[k]); return; }
  const R = RAUM[ort.r], S = seiteVon(ort), br = S.br || [12], ab = [1, 1 + br[0]], T = R.S.length > 1;
  H.dataset.raum = ort.r; H.dataset.rmseite = ort.r + "-" + S.id; H.style.setProperty("--rf", R.f); H.dataset.rmweg = wahl().h.join(" ");
  let i = 0; const setz = (el, sp, nur) => { const oben = el.parentElement === document.body; el.classList.add("rm-an"); if (!oben) el.parentElement.classList.add("rm-an", "rm-teil"); if (nur) el.classList.add("rm-breit"); el.style.order = ++i; el.style.setProperty("--rms", ab[sp] || 1); el.style.setProperty("--rmw", br[sp] || 12); if (beob) beob.observe(el); };
  if (ort.r !== "dorf" && ort.r !== "menu") setz($("#rmBanner"), 9); if (T) setz($("#rmTabs"), 9);
  S.E.forEach(([sel, sp, nur]) => { const el = $(sel); if (el) setz(el, sp || 0, nur); });
  (S.aus || []).forEach(sel => $$(sel).forEach(e => e.classList.add("rm-aus")));
  $("#rmTabs").innerHTML = T ? R.S.map((s, k) => `<button type="button" data-rmgeh="${ort.r}:${s.id}" class="${s.id === S.id ? "on" : ""}"${s.id === S.id ? ' aria-current="page"' : ""}>${esc(s.n)}<kbd>${k + 1}</kbd></button>`).join("") : "";
  $$("#rmDock [data-rmr]").forEach(b => { const hier = b.dataset.rmr === ort.r || b.dataset.rmr === "menu" && !leisteJ().includes(ort.r) && !breit(); b.classList.toggle("on", hier); if (hier) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current"); });
  mauer();
}
// Am Laptop stehen die Bereiche in Spalten. Jede Spalte stapelt für sich, dafür braucht das Raster die Höhe jedes Bereichs
function mauer(){
  if (!an()) return;
  $$(".rm-an").forEach(el => { if (el.classList.contains("rm-teil")) return; if (!breit()) { el.style.removeProperty("--rmr"); return; } const h = el.getBoundingClientRect().height; if (h) el.style.setProperty("--rmr", Math.ceil((h + 18) / 4)); });
}

// ---------- Inhalte: Kopf, nächster Schritt, Menü, Liga, Fleißpfad, Einstellungen ----------
const txt = s => { const e = $(s); return e ? e.textContent.trim() : ""; };
function schritt(){
  const D = X.D, t = X.today, P = (D.plans || {})[t], dq = X.state.dDone || 0, N = X.N, T = X.state.extra && X.state.extra.tasks || [], heute = T.filter(a => !a.done && a.due && a.due <= t).length;
  if (!P) return ["heute:plan", "heute", "Tagesplan schreiben", "Der Plan für heute fehlt noch."];
  if (dq < N) return ["heute:plan", "heute", `Tägliche Quest: ${dq} von ${N}`, dq ? "Weiter mit der nächsten kleinen Aufgabe." : "Fang mit der kleinsten an."];
  if (heute) return ["auf:auf", "auf", heute === 1 ? "1 Aufgabe ist heute dran" : `${heute} Aufgaben sind heute dran`, "Die Hauptquest zuerst."];
  if (!P.closed && !P.noPlan) return ["heute:plan", "heute", "Tag abschließen", "Quest und Aufgaben sind erledigt."];
  return ["arena:pfad", "arena", "Für heute ist alles geschafft", "Schau, wie weit du auf dem Fleißpfad bist."];
}
function kopf(){
  const lv = txt("#lvl").replace(/^LV\s*/, ""), rang = txt("#rangName"), w = ($("#xpBar") || {style: {}}).style.width || "0%", inv = X.D && X.D.inv || {}, R = RAUM[ort.r], S = seiteVon(ort);
  let kb = ""; try { kb = `url(img/held/${X.ruestK()}_t.webp?b=8)`; } catch (e) {}
  const zl = n => Number(n || 0).toLocaleString("de-DE"), geld = `<b title="Essenz">✦ ${zl(inv.essenz)}</b><b title="Seelensteine">◆ ${zl(inv.seelen)}</b>`, sync = txt("#sync");
  const ich = $("#rmIch"); ich.querySelector("i").style.backgroundImage = kb; ich.querySelector("b").textContent = lv; $("#rmXp u").style.width = w; $("#rmXp").setAttribute("aria-label", `Level ${lv}, ${txt("#xpNext")}`);
  const rk = $(".rm-rk button"); rk.querySelector("i").style.backgroundImage = kb; rk.querySelector("b").textContent = txt("#who h1"); rk.querySelector("small").textContent = `Level ${lv} · ${rang.charAt(0) + rang.slice(1).toLowerCase()}`; rk.querySelector("u").style.width = w;
  $("#rmGeld").innerHTML = geld + `<i class="rm-sync${/Gespeichert/.test(sync) ? " ok" : ""}" title="${esc(sync)}"></i>`; $(".rm-rf").innerHTML = `<span>${geld}</span><small>${esc(sync)}</small>`;
  const vor = weg.length ? RAUM[weg[weg.length - 1].r] : leisteJ().includes(ort.r) || breit() ? null : RAUM.menu, z = $("#rmZur");
  z.hidden = !vor; if (vor) { z.innerHTML = `<i>‹</i> ${esc(vor.n)}`; z.setAttribute("aria-label", `Zurück zu ${vor.n}`); }
  H.classList.toggle("rm-tief", !!vor);
  $("#rmWo").innerHTML = `<b>${esc(R.n)}</b>${R.S.length > 1 ? `<small>${esc(S.n)}</small>` : ""}`;
  // Raumkopf: woher, wo, was es hier gibt
  const stand = ort.r === "heute" ? `${txt("#hbar .hbf:nth-child(2) b") ? "Quest " + txt("#hbar .hbf:nth-child(2) b") : R.k}` : ort.r === "auf" ? txt("#odCount") || R.k : R.k;
  $("#rmBanner").innerHTML = `<span class="rm-bi" style="--rf:${R.f}">${platz(ort.r)}</span><div><small>${vor ? esc(vor.n) + " › " : ""}${esc(R.n)}${R.S.length > 1 ? " › " + esc(S.n) : ""}</small><b>${esc(R.S.length > 1 && !LEISTE.includes(ort.r) ? S.n : R.n)}</b><span>${esc(stand)}</span></div>`;
}
function suche(){
  const q = $("#rmSuch").value.trim().toLowerCase(), F = $("#rmFund"); F.hidden = !q; $(".rm-kacheln").hidden = !!q; if (!q) return;
  const L = []; ALLE.forEach(r => RAUM[r].S.forEach(s => { if (r !== "menu" && `${RAUM[r].n} ${s.n} ${s.w || ""}`.toLowerCase().includes(q)) L.push([r, s]); }));
  F.innerHTML = L.length ? L.map(([r, s]) => `<button type="button" data-rmgeh="${r}:${s.id}" style="--rf:${RAUM[r].f}"><span class="rm-i">${bild(r)}</span><span><b>${esc(s.n)}</b><small>${esc(RAUM[r].n)}</small></span></button>`).join("") : `<p class="pnote">Nichts gefunden. Probier ein anderes Wort.</p>`;
}
function menu(){
  let voll = ""; try { voll = `img/held/${X.ruestK()}.webp?b=6`; } catch (e) {}
  $(".rm-held").innerHTML = `${voll ? `<img src="${voll}" alt="">` : ""}<div><small>${esc(txt("#title"))}</small><b>${esc(txt("#who h1"))}</b><span>${esc(txt("#lvl").replace("LV", "Level"))} · ${esc(txt("#xpNext"))}</span><em><u style="width:${($("#xpBar") || {style: {}}).style.width || 0}"></u></em><button type="button" class="btn sm" data-rmgeh="held:char">Zum Helden</button></div>`;
  const j = schritt();
  $(".rm-kacheln").innerHTML = ALLE.filter(r => r !== "menu").map(r => { const R = RAUM[r], st = r === j[1] ? j[2] : R.k; return `<div class="rm-k" style="--rf:${R.f}"><button type="button" class="rm-kh" data-rmgeh="${r}"><span class="rm-i">${bild(r)}</span><span><b>${R.n}</b><small>${esc(st)}</small></span><kbd>${R.t.toUpperCase()}</kbd></button>${R.S.length > 1 ? `<div class="rm-kl">${R.S.map(s => `<button type="button" data-rmgeh="${r}:${s.id}">${esc(s.n)}</button>`).join("")}</div>` : ""}</div>`; }).join("");
}
// Eintragen: Welche Aktionen hast du in den letzten 30 Tagen am häufigsten eingetragen? Die Ansicht zeigt nur vorhandene Knöpfe, sie trägt selbst nichts ein
let grp = "", grpVor = "";
// Springt ein Gebäude zu einer Aktion, die gerade ausgeblendet ist (zum Beispiel unter „Oft genutzt“), geht ihre Gruppe auf. Beim nächsten Besuch gilt wieder die alte Auswahl (v141)
function zeigGruppe(el){
  const g = el.closest("#agroups .agrp"); if (!g || el.getClientRects().length) return;
  grpVor = grpVor || grp; grp = "g" + ($$("#agroups .agrp").indexOf(g) + 1); gruppen();
}
function gruppen(){
  const nav = $("#rmGrp"), G = $$("#agroups .agrp"); if (!(ort.r === "ein" && ort.s === "akt") || !G.length) { delete H.dataset.rmgrp; if (grpVor) { grp = grpVor; grpVor = ""; } return; }
  const ab = new Date(Date.parse(X.today) - 30 * 864e5).toISOString().slice(0, 10), Z = {}; (X.D.log || []).forEach(e => { if (e.d >= ab && e.d <= X.today) Z[e.a] = (Z[e.a] || 0) + (e.n || 1); });
  const B = $$("#agroups .abtn"), oft = B.filter(b => Z[b.dataset.a]).sort((a, b) => Z[b.dataset.a] - Z[a.dataset.a]).slice(0, 8);
  B.forEach(b => b.classList.toggle("rm-oft", oft.includes(b)));
  if (!grp) grp = oft.length >= 4 ? "oft" : "alle"; if (grp === "oft" && !oft.length) grp = "alle";
  H.dataset.rmgrp = grp;
  const k = (id, n, z) => `<button type="button" data-rmgrp="${id}" class="${grp === id ? "on" : ""}" aria-pressed="${grp === id}">${esc(n)}${z ? `<small>${z}</small>` : ""}</button>`;
  nav.innerHTML = (oft.length ? k("oft", "Oft genutzt", oft.length) : "") + G.map((g, i) => k("g" + (i + 1), g.querySelector("h3").textContent, g.querySelectorAll(".abtn").length)).join("") + k("alle", "Alle", B.length);
}
// Rückblick (v133): alle Rückblicke auf einer Seite, offene zuerst sichtbar an der Marke. Die Knöpfe öffnen die vorhandenen Fenster
function rueck(){
  const R = X.rueckStand(), M = {fertig: "✓ Erledigt", offen: "Offen", "läuft": "Läuft noch"};
  const z = (zu, ic, n, t, st) => `<button type="button" class="rm-rr${st ? " " + ({fertig: "fertig", offen: "offen"}[st] || "") : ""}" data-alltag="${zu}"><i>${ic}</i><span><b>${n}</b><small>${esc(t)}</small></span>${st ? `<em>${M[st]}</em>` : ""}</button>`;
  const E = (X.D.log || []).filter(e => /^\d{4}-\d\d-\d\d$/.test(e.d) && e.d <= X.today), ab = E.reduce((m, e) => e.d < m ? e.d : m, X.today), T = Math.round((Date.parse(X.today) - Date.parse(ab)) / 864e5) + 1;
  const seit = E.length ? `<p class="pnote rm-seit">Dabei seit ${ab.split("-").reverse().join(".")} · heute ist Tag ${T.toLocaleString("de-CH")} · ${E.length.toLocaleString("de-CH")} ${E.length === 1 ? "Eintrag" : "Einträge"}</p>` : ""; // v141: Tag des ersten Eintrags
  return `<div class="panel"><h3 class="rm-h">Rückblicke</h3>${seit}<div class="rm-rl">${z("abend:", "🌙", "Tagesabschluss", "Heute, 1 Minute", R.tag)}${z(R.woche.zu, "📋", "Wochenrückblick", R.woche.z, R.woche.st)}${z(R.monat.zu, "🗓️", "Monatsrückblick", R.monat.z, R.monat.st)}${z(R.check.zu, "🧭", "System-Check", R.check.z + ", 10 Minuten", R.check.st)}</div></div>
<div class="panel"><h3 class="rm-h">Festhalten und nachlesen</h3><div class="rm-rl">${z("tb:", "📔", "Tagebuch", "Stimmung, Stolz und Dank")}${z("stolz:", "✨", "Stolz-Moment", "Kurz festhalten")}<button type="button" class="rm-rr" data-chronik="1"><i>📖</i><span><b>Chronik</b><small>Vergangene Saisons</small></span></button><button type="button" class="rm-rr" data-ruhm="du"><i>🏆</i><span><b>Ruhmeshalle</b><small>Du gegen dich, Siege und Bestwerte</small></span></button></div></div>
<div class="panel rm-ra"><h3 class="rm-h">Abgeschlossen</h3>${R.alt.length ? `<div class="rm-rl">${R.alt.slice(0, 12).map(a => z(a.zu, "✓", a.n, a.z)).join("")}</div>` : `<p class="pnote">Noch kein Rückblick abgeschlossen. Fertige Rückblicke stehen später hier zum Nachlesen.</p>`}</div>`;
}
// Leiste: am Handy unten die gewählten Räume und das Menü, am Laptop links zuerst die gewählten, darunter alle übrigen
function leiste(){
  const knopf = r => `<button type="button" data-rmgeh="${r}" data-rmr="${r}" style="--rf:${RAUM[r].f}"><span class="rm-i">${bild(r)}<u hidden></u></span><b>${RAUM[r].n}</b><kbd>${RAUM[r].t.toUpperCase()}</kbd></button>`, L = leisteJ();
  $(".rm-d5").innerHTML = L.map(knopf).join(""); $(".rm-d5").style.setProperty("--rmn", L.length); $(".rm-dm").innerHTML = `<small>Bereiche</small>` + ALLE.filter(r => !L.includes(r)).map(knopf).join("");
}
const kacheln = () => wahl().k.length ? `<nav class="rm-sw" aria-label="Kurze Wege">${wahl().k.map(z => { const s = seite(z); return `<button type="button" data-rmgeh="${z}" style="--rf:${s.f}"><span class="rm-i">${s.bild}</span><b lang="de">${esc(s.n)}</b></button>`; }).join("")}</nav>` : "";
// Seite „Startseite“: Reihenfolge mit Pfeilen, ✕ nimmt weg, ein Tipp auf einen Vorschlag fügt hinzu. Gilt sofort
function anpassHtml(){
  const W = wahl(), raum = r => ({f: RAUM[r].f, bild: bild(r), n: RAUM[r].n, raum: RAUM[r].k}), nr = breit() ? "links" : "unten";
  const teil = (k, titel, text, max, was, alle) => { const L = W[k], voll = L.length >= max; return `<section class="rm-an1"><h3 class="rm-h">${titel} <small>${L.length} von ${max}</small></h3><p class="pnote">${text}</p><ol>${L.map((z, i) => { const s = was(z); return `<li style="--rf:${s.f}"><span class="rm-i">${s.bild}</span><span><b>${esc(s.n)}</b><small>${esc(s.raum)}</small></span><button type="button" data-rman="${k}:hoch:${z}" aria-label="${esc(s.n)} nach vorn"${i ? "" : " disabled"}>▲</button><button type="button" data-rman="${k}:runter:${z}" aria-label="${esc(s.n)} nach hinten"${i < L.length - 1 ? "" : " disabled"}>▼</button><button type="button" data-rman="${k}:weg:${z}" aria-label="${esc(s.n)} entfernen">✕</button></li>`; }).join("") || `<li class="leer">Noch nichts gewählt.</li>`}</ol>
    <h4>${voll ? "Alle Plätze sind belegt. Nimm oben etwas weg, um zu tauschen." : "Antippen fügt hinzu"}</h4><div class="rm-vor">${alle.filter(z => !L.includes(z)).map(z => { const s = was(z); return `<button type="button" data-rman="${k}:dazu:${z}" style="--rf:${s.f}"${voll ? " disabled" : ""}><span class="rm-i">${s.bild}</span>${esc(s.n)}</button>`; }).join("")}</div></section>`; };
  return `<p class="pnote">Baue dir die Startseite, wie du sie brauchst. Jede Änderung gilt sofort und nur für dieses Gerät. Weg ist dabei nichts, im Menü steht immer alles.</p><div class="rm-an2">`
    + teil("k", "Kacheln", "Kurze Wege auf der Startseite, unter „Jetzt dran“.", KMAX, seite, ORTE) + `<div>` + teil("l", `Leiste ${nr}`, breit() ? "Diese Räume stehen links ganz oben, die übrigen darunter." : "Vier Räume deiner Wahl, das Menü bleibt immer rechts.", LMAX, raum, ALLE.filter(r => r !== "menu"))
    + `<section class="rm-an1"><h3 class="rm-h">Heute im Blick</h3><p class="pnote">Die drei Felder zum Tag auf der Startseite.</p><div class="rm-vor">${HB.map(([k, n]) => { const da = !W.h.includes(k); return `<button type="button" class="${da ? "on" : ""}" data-rman="h:um:${k}" aria-pressed="${da}">${da ? "✓ " : ""}${n}</button>`; }).join("")}</div></section></div></div>
    <div class="rm-syk"><button type="button" class="btn main" data-rmgeh="dorf">Fertig</button><button type="button" class="btn" data-rman="alles:vorgabe:">Zurück zur Vorgabe</button></div>`;
}
function anpass(was){
  const [k, tu, ...r] = was.split(":"), z = r.join(":"); if (tu === "vorgabe") { merke(null); return; }
  const W = wahl(), L = [...W[k]], i = L.indexOf(z), t = (a, b) => { [L[a], L[b]] = [L[b], L[a]]; };
  if (tu === "hoch" && i > 0) t(i, i - 1); else if (tu === "runter" && i >= 0 && i < L.length - 1) t(i, i + 1); else if (tu === "weg" && i >= 0) L.splice(i, 1); else if (tu === "dazu" && i < 0 && L.length < (k === "k" ? KMAX : LMAX)) L.push(z); else if (tu === "um") i < 0 ? L.push(z) : L.splice(i, 1);
  merke({...W, [k]: L}); const n = [...$$("#rmAnp [data-rman]")].find(b => b.dataset.rman === was && !b.disabled); if (n) n.focus({preventScroll: true});
}
export function zeichne(){
  if (!X || !fertig) return;
  const b = $("#layNeu"); if (b) b.hidden = an();
  if (!an() || !X.state.extra) return;
  kopf();
  $$("#rmDock [data-rmr]").forEach(b => { const i = b.querySelector(".rm-i"), u = i.querySelector("u"), h = bild(b.dataset.rmr); if (i.dataset.b !== h) { i.dataset.b = h; i.innerHTML = h; i.append(u); } });
  const j = schritt(), T = X.state.extra.tasks || [], n = T.filter(a => !a.done && a.due && a.due <= X.today).length, ab = $('#rmDock [data-rmr="auf"] u'); if (ab) { ab.hidden = !n; ab.textContent = n; }
  if (ort.r === "dorf") $("#rmJetzt").innerHTML = `<button type="button" class="rm-j" data-rmgeh="${j[0]}" style="--rf:${RAUM[j[1]].f}"><span class="rm-i">${bild(j[1])}</span><span><small>Jetzt dran</small><b>${esc(j[2])}</b><em>${esc(j[3])}</em></span><i>Los</i></button><div class="rm-jz"><span>Tippe ein Gebäude an, um seinen Bereich zu öffnen.</span><button type="button" class="btn sm" data-rmalle aria-pressed="${H.classList.contains("rm-alleb")}">${H.classList.contains("rm-alleb") ? "Nur das gewählte" : "Alle Gebäude"}</button></div>${kacheln()}<button type="button" class="rm-be" data-rmgeh="system:start">✏️ Startseite bearbeiten</button>`;
  if (ort.r === "menu" && document.activeElement !== $("#rmSuch")) menu();
  if (ort.r === "arena" && ort.s === "liga") $("#rmLigaB").innerHTML = X.ligaHtml();
  if (ort.r === "arena" && ort.s === "pfad") { const alt = $("#rmPfadB .pfroll"), oben = alt ? alt.scrollTop : -1; $("#rmPfadB").innerHTML = X.pfadHtml(); const r = $("#rmPfadB .pfroll"), ich = $("#rmPfadB .pfi"); if (r && ich) r.scrollTop = oben >= 0 ? oben : ich.offsetTop - r.clientHeight * .68; } else if ($("#rmPfadB").firstChild) $("#rmPfadB").textContent = "";
  if (ort.r === "heute" && ort.s === "rueck") $("#rmRb").innerHTML = rueck();
  gruppen();
  if (ort.r === "arena" && ort.s === "ruhm") $("#rmRuhmB").innerHTML = X.ruhmSeite();
  if (ort.r === "held" && ort.s === "buch") $("#rmBuch>.panel").innerHTML = X.buchHtml();
  if (ort.r === "system" && ort.s === "start") $("#rmAnp>.panel").innerHTML = anpassHtml();
  if (ort.r === "system") $(".rm-sy").innerHTML = `<p class="pnote">Du siehst das neue Layout (Entwurf). Es gilt nur für dieses Gerät, deine Daten bleiben dieselben.</p><div class="rm-syk"><button type="button" class="btn" data-rmlay="0">Zurück zum alten Layout</button><button type="button" class="btn" data-rmton>${esc(txt("#tonBtn"))}</button><button type="button" class="btn" data-chronik="1">📖 Chronik</button><button type="button" class="btn" data-ruhm="du">🏆 Ruhmeshalle</button><button type="button" class="btn" data-rmgeh="system:start">✏️ Startseite bearbeiten</button></div>${breit() ? `<p class="pnote">Tasten: ${ALLE.map(r => `<kbd>${RAUM[r].t.toUpperCase()}</kbd> ${RAUM[r].n}`).join(" · ")}. Mit <kbd>1</kbd> bis <kbd>9</kbd> wechselst du die Seite im Raum.</p>` : ""}`;
  mauer();
}
export function schalte(v){
  try { if (v) localStorage.setItem(KEY, "neu"); else localStorage.removeItem(KEY); } catch (e) {}
  H.classList.toggle("neu", !!v); if (v) { ort = {r: "dorf", s: "dorf"}; weg = []; try { history.replaceState({rm: ort, weg, n: tiefe}, ""); } catch (e) {} }
  stell(); if (X.neu) X.neu(); zeichne(); scrollTo(0, 0);
}
export function start(ctx){
  X = ctx; baue(); let v = false; try { v = localStorage.getItem(KEY) === "neu"; } catch (e) {}
  H.classList.toggle("neu", v); if (v) { try { history.replaceState({rm: ort, weg, n: 0}, ""); } catch (e) {} }
  stell();
}
