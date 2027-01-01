// Stand der Gebäude: eigene Level, Zeitalter, Meistersterne, Chronik. Reine Rechnung ohne DOM (Konzept vom 23.12.2026).
// Grundlage ist immer ein Zeitraum: ab 01.01. zählen nur Punkte der Saison. Das eigene Level (raw) läuft weiter, die Stufe (lvl) ist durchs Rathaus begrenzt.
import { zeitraum } from "./engine.js?v=145";
import { liga } from "./fleiss.js?v=145";

const triLvl = p => Math.floor((Math.sqrt(8 * Math.max(0, p) + 1) - 1) / 2) + 1, tri = n => n * (n + 1) / 2;
const skillLvl = x => Math.floor((1 + Math.sqrt(1 + .16 * Math.max(0, x))) / 2), skillXp = l => 25 * l * (l - 1);
export const townLvl = xp => Math.max(1, Math.floor((1 + Math.sqrt(1 + .08 * Math.max(0, xp))) / 2));
export const townXp = L => 50 * L * (L - 1);
const zahl = v => String(Math.round(v * 10) / 10).replace(".", ",");

// Akademie (v110, Ramsis 27.12.2026): eigenes Gebäude für Studium und Karriere, die Bibliothek wird Freizeit und Hobby-Bildung. Gilt ab der Saison 2027.
// Im alten Raster war kein Feld frei (12 Gebäude, Kriegsfestung, drei Denkmäler). Ramsis 28.12., 00:23: Das Radio bleibt, das Dorf wird erweitert.
// Das neue Viertel liegt vor dem Osttor: Felder (4,1) bis (4,3). Die Akademie steht auf (4,1). ab/bis = in welchen Saisons es ein Gebäude gibt.
export const AKAD_AB = "2027-01-01", AKAD = /^(Lernblock|Probefragen|Vorlesung besucht|Prüfung geschrieben|Abgabe eingereicht|Schritt Auslandssemester)/;
// Zählweise ab Saison 2027 (v111, Ramsis 28.12.2026): Jede Aktion zählt neben dem Rathaus in genau ein Gebäude.
// Bibliothek = Bücher, Schriftliches und Gelerntes, Radio = alles zum Hören, Kino = alles zum Schauen (eigene Punkte), Trainingshalle = jeder Sport,
// Arena = Liga und Bosskämpfe, Dojo = Disziplin und Routinen (auch Abendroutine und pünktlich ins Bett), Brunnen = Gesundheit (active365, Schrittziel, Schlafziel),
// Schatzkammer = Sparen (konsumfreie Tage und Spar-Aktionen), Bank = Überblick (Budget-Check, Ausgaben eintragen) ohne das Gelernte.
// Zugeordnet wird über die Kategorie der Aktion (type), damit auch eigene Aktionen passen. Der Prolog 2026 zählt weiter wie bisher (pts und skill in BUILD).
const LESEN = new Set(["Lesen", "Manga", "Buch", "Sachbuch"]), HOEREN = new Set(["Podcast", "Hoerbuch", "Hörbuch", "News"]), SCHAUEN = new Set(["Kino", "Anime", "Mentalist", "Marvel", "Film", "Serie"]), ROUTINE = new Set(["Pflege", "Schlaf"]), HOBBY = new Set(["Cardistry", "Mentalism", "Parfum", "Brettspiel"]), HOBBYNAME = /^(Cardistry|Mentalism|Parf[uü]m|Brettspiel)/; // HOBBYNAME: auch eigene Fertigkeiten wie „Cardistry geübt“ (Kategorie „Fertigkeit“) // das Schlafziel zählt in den Brunnen (Gesundheit)
export const ARENA_BOSS = 2, ARENA_MONAT = 4, ARENA_LIGA = [3, 2, 1]; // Punkte: bestandener Bosskampf der Woche, Platz 1 bis 3 am Spieltag der Liga (Annahme Claude, Ramsis prüft)
const LV = new WeakMap(), ligaV = e => { let v = LV.get(e); if (!v) { try { v = liga(e, 24).V; } catch (_) { v = []; } LV.set(e, v); } return v; };
const AREA27 = {bib: "Bücher und Wissen", radio: "Podcasts, Hörbücher und News", kino: "Filme und Serien", halle: "Sport", arena: "Liga und Bosskämpfe", dojo: "Disziplin und Routine", bank: "Finanzen im Blick", schatz: "Sparen", brunnen: "Gesundheit"};
const HOW27 = {bib: "Bücher, Sachbücher, Manga und Gelerntes wie Finanzwissen", radio: "Podcasts, Hörbücher und News-Updates (3 Einträge = 1 Punkt)", kino: "Filme, Serien, Anime und Kinobesuche", halle: "Krafttraining, Ausdauer, jeder andere Sport, Dehnen, Beckenboden, Treppe statt Lift (20 = 1 Punkt)",
  arena: "Bosskampf der Woche bestanden (2 Punkte), Monatsboss besiegt (4 Punkte), Liga-Spieltag auf Platz 1, 2 oder 3 (3, 2 oder 1 Punkt), drei verschiedene Combos in einer Woche (1 Punkt)", dojo: "Tagesplanung, Pünktlichkeit, Impulse, Rückblick, Aufgaben, Abendroutine, pünktlich ins Bett", bank: "Budget-Check, Ausgaben eintragen (5 = 1 Punkt)",
  schatz: "Jeder konsumfreie Tag, sobald er vorbei ist, und jede Spar-Aktion", brunnen: "active365-Einheit (1 Punkt, höchstens 1 am Tag), Schrittziel und Schlafziel erreicht (je 0,5 Punkte)"};
export const gibt = (b, von) => (!b.ab || (von || "") >= b.ab) && (!b.bis || (von || "") < b.bis);
// Jahresbild der Chronik: Ein Gebäude mit „ab“ steht nur dort, wenn die Seite es kennt, und ein älteres weicht dann vom selben Feld
export const imJahr = (b, G) => b.ab ? !!G[b.id] : !BUILD.some(x => x.ab && G[x.id] && String(x.ij) === String(b.ij));
// Was heute auf dem Feld eines Gebäudes steht, das es in dieser Saison nicht gibt (Tiere und Schmuck ziehen dann mit um). Zurzeit teilt sich niemand ein Feld
export const nachfolger = (id, von) => { const b = BUILD.find(x => x.id === id); return !b || gibt(b, von) ? id : (BUILD.find(x => gibt(x, von) && String(x.ij) === String(b.ij)) || {id}).id; };
// Wunderkammer (v116, Ramsis 29.12.2026): eigenes Gebäude für die Hobbys Cardistry, Mentalism, Parfüm und Brettspiele, ab der Saison 2027 auf dem Feld (4,2) im neuen Viertel.
// Sie zählt die XP aller Einträge dieser vier Kategorien (HOBBY), mit Meistersternen. Startwert 2 Einheiten zu 15 XP je Woche. Filme und Serien bleiben im Kino.
export const WUNDER_AB = "2027-01-01";
export const BUILD = [
  {id:"bib", ij:[1,0], name:"Bibliothek", area:"Geist und Lernen", skill:"Geist", how:"Lernblöcke, Probefragen, Schritte fürs Auslandssemester"},
  {id:"akad", ij:[4,1], ab:AKAD_AB, name:"Akademie", area:"Studium und Karriere", pts:()=>0, how:"Lernblöcke, Probefragen, Vorlesungen, Prüfungen, Abgaben, Schritte fürs Auslandssemester"},
  {id:"kino", ij:[2,0], name:"Kino", area:"Filme (Anbau Bibliothek)", lock:"Kommt mit deiner Watchlist"},
  {id:"radio", ij:[0,2], name:"Radio", area:"Podcasts (Anbau Bibliothek)", lock:"Trag deinen ersten Podcast, ein Hörbuch oder ein News-Update ein", unlock:c=>c("Podcast")+c("Hörbuch")+c("News")>0, pts:c=>c("Podcast")/3, how:"Podcasts gehört (3 = 1 Punkt)"},
  {id:"rathaus", ij:[0,0], name:"Rathaus", area:"Gesamtlevel", how:"Jede Aktion mit XP. Begrenzt die Stufe aller Gebäude."},
  {id:"oper", ij:[0,1], name:"Oper", area:"Auftreten", skill:"Auftreten", how:"Vortrag üben, Referate halten, Position vertreten"},
  {id:"halle", ij:[2,1], name:"Trainingshalle", area:"Kraft", pts:c=>c("Krafttraining")+0.5*c("Dehnen")+0.5*c("Beckenboden"), how:"Krafttraining, Dehnen, Beckenboden"},
  {id:"arena", ij:[3,1], name:"Arena", area:"Sport und Ausdauer", pts:c=>c("Ausdauertraining")+c("Treppe")/20, how:"Ausdauertraining, Uni-Sport, Treppe statt Lift (20 = 1 Punkt)"},
  {id:"dojo", ij:[1,2], name:"Dojo", area:"Disziplin", skill:"Disziplin", how:"Tagesplanung, pünktlich sein, Impulse widerstehen, Rückblick"},
  {id:"schatz", ij:[1,1], name:"Schatzkammer", area:"Gold und Konsum", pts:(c,z)=>z.konsum, how:"Dein Rekord an konsumfreien Tagen in dieser Saison"},
  {id:"farm", ij:[0,3], name:"Farm", area:"Ernährung", pts:c=>c("Ernährungsgewohnheit"), how:"Jeder Tag mit gehaltener Ernährungsgewohnheit"},
  {id:"brunnen", ij:[2,2], name:"Brunnen", area:"Gesundheit (active365)", lock:"Trag deine erste active365-Einheit ein", unlock:c=>c("active365")>0, pts:c=>c("active365"), how:"Einheiten in der active365-App (höchstens 1 am Tag)"},
  {id:"wunder", ij:[4,2], ab:WUNDER_AB, name:"Wunderkammer", area:"Hobbys", pts:()=>0, how:"Cardistry und Mentalism üben (je 30 Minuten), Parfüm testen, Brettspiele spielen"},
  {id:"bank", ij:[3,0], name:"Bank", area:"Vermögen", lock:"Trag deine erste Ausgabe ein oder mach einen Budget-Check", unlock:c=>c("Budget-Check")+c("Spar-")+c("Finanzen gelernt")+c("Ausgaben eingetragen")>0, pts:c=>c("Budget-Check")+c("Spar-")+c("Finanzen gelernt")+c("Ausgaben eingetragen")/5, how:"Budget-Check, Sparschritt, Finanzen gelernt oder 5 Tage Ausgaben eingetragen"}
];

// ---------- Ab Saison 2027 (Ramsis 23.12.): erst das Rathaus, dann das Gebäude bis zum Maximum, danach sammelt es Sterne ----------
// Jeder Punkt zählt genau einmal: solange das Gebäude unter dem Rathaus liegt fürs Level, sonst für den nächsten Stern.
// Preise in Wochen deines eigenen Normaltempos, für alle Gebäude gleich. Schwerer wird es mit jeder Farbe.
export const LEVEL_WO = .5, STERN_WO = [1, 2, 4, 6, 8];
// Startwerte je Woche, falls es noch zu wenig eigene Daten gibt. Grenzen fürs eigene Tempo: 0,5- bis 2,5-mal so viel.
// Akademie und Bibliothek teilen sich die bisherigen 220 XP der Bibliothek (Annahme Claude, beim System-Check am 01.02. prüfen). Das eigene Tempo der letzten Wochen geht ohnehin vor
// v111: neue Zählweise, alle Startwerte unten sind Schätzungen von Claude (Bibliothek nur noch Lesen und Gelerntes, Kino neu, Dojo mit Routinen, Halle mit allem Sport, Arena aus Boss und Liga)
const NORMAL = {bib: 45, akad: 130, wunder: 30, kino: 20, oper: 30, dojo: 260, halle: 3, arena: 3, farm: 5, radio: 2 / 3, schatz: 4, brunnen: 6, bank: 2, festung: 5};
// v115 (Ramsis 29.12.2026): Der besiegte Monatsboss bringt 4 Punkte in der Arena, ihr Startwert steigt dafür von 2,5 auf 3 (wieder die Hälfte des Möglichen)
const HOCH = 1.1, RUNTER = .8; // Anpassung je Vierteljahr: höchstens 10 % schwerer oder 20 % leichter
const tagPlus = (iso, n) => { const d = new Date(iso + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
// Punkte je Tag und Gebäude aus Log, Aufgaben und konsumfreien Tagen
// wu = XP der Hobbys (Wunderkammer), hob = dieselben XP je Fähigkeit, damit sie in Dojo und Oper nicht doppelt zählen
function tagwerk(extra){
  const T = new Map(), tag = d => { let t = T.get(d); if (!t) T.set(d, t = {xp: 0, skill: {}, sums: {}, kons: 0, ak: 0, bib: 0, hoer: 0, ki: 0, dfin: 0, rou: 0, ar: 0, fe: 0, wu: 0, hob: {}}); return t; }, plus = (d, k, x) => { const t = tag(d); t.xp += x; t.skill[k] = (t.skill[k] || 0) + x; }, sub = extra.taskSub ?? 5;
  extra.log.forEach(r => { if (!r.d) return; plus(r.d, r.skill, r.xp); const t = tag(r.d), s = t.sums; s[r.a] = (s[r.a] || 0) + r.qty; if (AKAD.test(r.a)) t.ak += r.xp; else if (LESEN.has(r.type) || r.type === "Finanzen" && r.skill === "Geist") t.bib += r.xp;
    if (HOEREN.has(r.type)) t.hoer += r.qty; if (SCHAUEN.has(r.type)) t.ki += r.xp; if (ROUTINE.has(r.type)) t.rou += r.xp; if (r.type === "Finanzen" && r.skill === "Disziplin") t.dfin += r.xp; if (HOBBY.has(r.type) || HOBBYNAME.test(r.a)) { t.wu += r.xp; t.hob[r.skill] = (t.hob[r.skill] || 0) + r.xp; } }); // ak = XP fürs Studium, dfin = Disziplin-XP der Finanz-Aktionen (zählen in die Bank), rou = Routinen aus „Körper“ (zählen ins Dojo)
  (extra.weeks || []).forEach(w => { if (w.boss === "✅" && w.b) tag(w.b > extra.today ? extra.today : w.b).ar += ARENA_BOSS; });
  (extra.bosstage || []).forEach(d => { if (d <= extra.today) tag(d).ar += ARENA_MONAT; }); // v115: Tag, an dem ein Monatsboss fiel (bossTag in app.js)
  ligaV(extra).forEach(w => { const n = w.xp > 0 ? ARENA_LIGA[w.p - 1] || 0 : 0; if (n) tag(tagPlus(w.mo, 6)).ar += n; });
  extra.tasks.forEach(t => { if (t.done) plus(t.done, "Disziplin", t.xp); (t.subDone || []).forEach(d => plus(d, "Disziplin", sub)); });
  extra.days.forEach(x => { plus(x.d, "Körper", x.kxp); /* zählt nur ins Rathaus: Combos machen Dojo und Akademie nicht leichter */ if (x.kt && x.kt.arena) tag(x.d).ar += x.kt.arena; if (x.kons && x.d !== extra.today) tag(x.d).kons = 1; });
  (extra.coctage || []).forEach(d => { if (d <= extra.today) tag(d).fe = 1; }); // v112: Clash-Tage für die Kriegsfestung, den Vermerk setzt die Clash-Zentrale (cocTag in app.js)
  const pre = q => p => Object.keys(q).filter(k => k.startsWith(p)).reduce((s, k) => s + q[k], 0);
  return [...T].sort((a, b) => a[0] < b[0] ? -1 : 1).map(([d, t]) => { const c = pre(t.sums), p = {}; BUILD.forEach(b => { if (NORMAL[b.id]) p[b.id] = b.id === "schatz" ? t.kons + c("Spar-") : b.id === "brunnen" ? b.pts(c) + .5 * c("Schrittziel") + .5 * c("Schlafziel") : b.id === "akad" ? t.ak : b.id === "wunder" ? t.wu : b.id === "bib" ? t.bib : b.id === "radio" ? t.hoer / 3 : b.id === "kino" ? t.ki : b.id === "arena" ? t.ar
      : b.id === "dojo" ? Math.max(0, (t.skill.Disziplin || 0) - t.dfin - (t.hob.Disziplin || 0)) + t.rou : b.id === "halle" ? c("Krafttraining") + c("Ausdauertraining") + c("Sport gemacht") + .5 * c("Dehnen") + .5 * c("Beckenboden") + c("Treppe") / 20
      : b.id === "bank" ? c("Budget-Check") + c("Ausgaben eingetragen") / 5 : b.skill ? Math.max(0, (t.skill[b.skill] || 0) - (t.hob[b.skill] || 0)) : b.pts(c); }); p.festung = t.fe; return {d, xp: t.xp, p}; });
}
// Eigenes Normaltempo je Vierteljahr: [{ab, w: {Gebäude: Punkte je Woche}}]
export function tempo(extra, jahr, T = tagwerk(extra)){
  const erster = (extra.days[0] || {}).d || jahr + "-01-01", schnitt = (id, von, bis) => { const a = von > erster ? von : erster, wo = (Date.parse(bis) - Date.parse(a)) / 6048e5; return wo < 2 ? null : T.reduce((s, t) => s + (t.d >= a && t.d < bis ? t.p[id] : 0), 0) / wo; };
  const V = ["01-01", "04-01", "07-01", "10-01"].map(x => jahr + "-" + x), L = [];
  V.forEach((ab, i) => { const w = {}; Object.keys(NORMAL).forEach(id => {
    const n = NORMAL[id], alt = i ? L[i - 1].w[id] : 0, s = ab > extra.today && i ? null : schnitt(id, tagPlus(ab, i ? -91 : -56), ab), eng = x => Math.max(n * .5, Math.min(n * 2.5, x));
    w[id] = !i ? (id === "arena" || (id === "festung" || id === "wunder") && jahr <= "2027" ? n : eng(s ?? n)) : s === null ? alt : eng(Math.min(alt * HOCH, Math.max(alt * RUNTER, s))); // Arena: vor dem 04.01.2027 gab es keine Liga, sie startet mit dem Startwert statt mit dem eigenen Tempo aus 2026
  }); L.push({ab, w}); });
  return L;
}
function saison(extra, von, bis, offen){
  const T = tagwerk(extra), Q = tempo(extra, von.slice(0, 4), T), S = {}, ids = Object.keys(NORMAL).filter(offen); let xp = 0, town = 1, w = Q[0].w;
  ids.forEach(id => { S[id] = {l: 1, p: 0, s: 0, q: 0}; });
  T.forEach(t => { if (t.d < von || t.d >= bis) return; Q.forEach(q => { if (q.ab <= t.d) w = q.w; }); xp += t.xp; town = townLvl(xp);
    ids.forEach(id => { const b = S[id], spart = STERNLOS.has(id); let x = t.p[id] / w[id];
      if (spart && b.l < town && b.p >= LEVEL_WO - 1e-9) { b.p = 0; b.l++; } // v115: Das aufgesparte Level kommt, sobald das Rathaus gestiegen ist
      while (x > 1e-9) { const st = b.l >= town; if (st && spart) { b.p = Math.min(LEVEL_WO, b.p + x); break; } if (st && b.s >= 15) break; const k = st ? "q" : "p", preis = st ? STERN_WO[Math.floor(b.s / 3)] : LEVEL_WO, n = Math.min(preis - b[k], x); b[k] += n; x -= n; if (b[k] >= preis - 1e-9) { b[k] = 0; st ? b.s++ : b.l++; } } }); });
  return {S, town, w};
}
// v114: Kino und Festung sammeln keine Sterne. Auf der Stufe des Rathauses stand beim Kino trotzdem "noch … bis Bronze 1"
const AM_RATHAUS = "Steht auf der Stufe des Rathauses, weiter geht es mit dem nächsten Rathaus-Level";
// v115 (Ramsis 29.12.2026): Kino und Festung sparen auf, was über die Stufe des Rathauses hinausgeht, höchstens für ein Level. Es zählt, sobald das Rathaus steigt (saison())
const gespart = (p, w, id) => p >= LEVEL_WO - 1e-9 ? "Das nächste Level ist aufgespart, es kommt mit dem nächsten Rathaus-Level" : p > 1e-9 ? `Steht auf der Stufe des Rathauses. Fürs nächste Level wird aufgespart: noch ${menge((LEVEL_WO - p) * w, id)}` : AM_RATHAUS + ". Was du jetzt sammelst, wird dafür aufgespart";
const WORT = {bib: "XP", akad: "XP", wunder: "XP", kino: "XP", oper: "XP", dojo: "XP", schatz: "Tage", festung: "Tage"}, menge = (x, id) => { const w = WORT[id] || "Punkte", z = w === "XP" ? String(Math.ceil(x - 1e-6)) : zahl(Math.max(.1, Math.ceil(x * 10 - 1e-6) / 10)); return `${z} ${z === "1" ? {Tage: "Tag", Punkte: "Punkt"}[w] || w : w}`; };
// Alle Gebäude für einen Zeitraum [von, bis). Freigeschaltet bleibt freigeschaltet (ganzes Log bis „bis“), nur die Punkte beginnen neu.
export function gebaeude(extra, von = "", bis = "9999"){
  const z = zeitraum(extra, von, bis), summe = q => pre => Object.keys(q).filter(k => k.startsWith(pre)).reduce((s, k) => s + q[k], 0);
  const neu = von >= "2027", c = summe(z.sums), immer = summe(von ? zeitraum(extra, "", bis).sums : z.sums), town = townLvl(z.xp), N = neu ? saison(extra, von, bis, id => { const b = BUILD.find(x => x.id === id); return !!b && gibt(b, von) && (id === "kino" || !b.lock || !!(b.unlock && b.unlock(immer))); }) : null;
  return BUILD.filter(b => gibt(b, von)).map(b => {
    if (neu && b.id === "kino") b = {...b, lock: undefined}; // ab 2027 zählt das Kino selbst, es wächst nicht mehr mit dem Rathaus
    if (b.lock && !(b.unlock && b.unlock(immer))) return {...b, lvl: 0, raw: 0, sterne: 0, pct: 0};
    if (b.lock) b = {...b, lock: undefined};
    if (neu && b.id !== "rathaus") {
      const q = N.S[b.id], voll = q.l >= town, w = N.w[b.id], spart = voll && STERNLOS.has(b.id), preis = voll && !spart ? STERN_WO[Math.min(4, Math.floor(q.s / 3))] : LEVEL_WO, da = voll && !spart ? q.q : q.p;
      if (AREA27[b.id]) b = {...b, area: AREA27[b.id], how: HOW27[b.id]};
      return {...b, lvl: q.l, raw: q.l, sterne: q.s, voll, tempo: menge(w, b.id), pct: voll && !spart && q.s >= 15 ? 100 : da / preis * 100,
        next: voll ? spart ? gespart(q.p, w, b.id) : q.s >= 15 ? "Alle Meistersterne gesammelt" : `noch ${menge((preis - da) * w, b.id)} bis ${sternName(q.s + 1)}` : `noch ${menge((preis - da) * w, b.id)} bis Level ${q.l + 1}`};
    }
    let raw, lo, hi, x, wort;
    if (b.id === "rathaus") { x = z.xp; raw = town; lo = townXp(raw); hi = townXp(raw + 1); wort = "XP"; }
    else if (b.skill) { x = z.skill[b.skill] || 0; raw = skillLvl(x); lo = skillXp(raw); hi = skillXp(raw + 1); wort = "XP"; }
    else { x = b.pts(c, z); raw = triLvl(x); lo = tri(raw - 1); hi = tri(raw); wort = b.id === "schatz" ? "Tage" : "Punkte"; }
    return {...b, lvl: Math.min(raw, town), raw, sterne: neu ? 0 : sterneVon(raw), pct: (x - lo) / (hi - lo) * 100, next: `noch ${zahl(hi - x)} ${zahl(hi - x) === "1" ? {Tage: "Tag", Punkte: "Punkt"}[wort] || wort : wort} bis Level ${raw + 1}`};
  });
}

// ---------- Kriegsfestung (v112, Ramsis 28.12.2026): ab Saison 2027 eigene Stufe aus den Clash-Tagen, 1 Punkt je Tag ----------
// Ein Clash-Tag: An dem Tag wurde eine Clash-Aufgabe abgehakt, und bei den Accounts mit Stern war nichts offen, das an dem Tag abläuft.
// Die Festung steht nicht in BUILD (base.js zeichnet sie selbst), deshalb hat sie hier ihre eigene Rechnung. Vorbild ist das Kino: eigene Stufe, keine Sterne.
// Im Prolog 2026 gibt es null zurück: Dort wächst sie weiter mit dem Rathaus.
export function festung(extra, von = "", bis = "9999"){
  if (von < "2027") return null;
  const N = saison(extra, von, bis, id => id === "festung"), q = N.S.festung, voll = q.l >= N.town, w = N.w.festung;
  return {id: "festung", name: "Kriegsfestung", area: "Clash of Clans", how: "Tage, an denen du Clash-Aufgaben abhakst und nichts verfallen lässt", lvl: q.l, raw: q.l, sterne: 0, voll, tempo: menge(w, "festung"), pct: q.p / LEVEL_WO * 100,
    next: voll ? gespart(q.p, w, "festung") : `noch ${menge((LEVEL_WO - q.p) * w, "festung")} bis Level ${q.l + 1}`};
}

// ---------- Meistersterne: höchstens 15 (5 Farben mal 3). Im Prolog 2026 gab es 1 Stern je 2 eigene Level, ab 2027 siehe saison() ----------
export const FARBEN = [
  {n: "Bronze", c: "#d68046", h: "#ffc48c", e: 10}, {n: "Silber", c: "#b0c0d6", h: "#ffffff", e: 20}, {n: "Gold", c: "#ffb820", h: "#fff0aa", e: 30},
  {n: "Diamant", c: "#3cd6ff", h: "#dcfcff", e: 40}, {n: "Göttlich", c: "#ffeebc", h: "#ffffff", e: 50}
];
export const STERNLOS = new Set(["kino", "festung"]);
export const sterneVon = raw => Math.max(0, Math.min(15, Math.floor(raw / 2)));
export const farbeVon = n => n ? Math.floor((n - 1) / 3) : -1;
export const sternName = n => n ? `${FARBEN[farbeVon(n)].n} ${(n - 1) % 3 + 1}` : "";
export const sternEssenz = n => FARBEN[farbeVon(n)].e; // Essenz je Stern, einmal je Saison
// Farbe von Schein, Rand und Kreis: Was der neue Stern noch nicht ersetzt hat, behält die alte Farbe (-1 = noch nichts)
// v138: Jeder Stern bringt etwas Neues ans Haus: der erste einer Farbe den Ring, der zweite dazu den Schein, der dritte dazu aufsteigende Funken
export const sternTeile = n => { const f = farbeVon(n), k = (n - 1) % 3; return n ? {kreis: f, schein: k > 0 ? f : -1, funken: k > 1 ? f : -1} : null; };

// ---------- Umland: zieht nach, sobald mindestens die Hälfte der freigeschalteten Gebäude so weit ist ----------
export function umlandZiel(zeiten){ let a = 0; while (zeiten.length && zeiten.filter(z => z > a).length * 2 >= zeiten.length) a++; return a; }

// ---------- Chronik: eine Seite je Jahr, aus dem Log gerechnet ----------
export const JAHR0 = 2026; // Prolog
export function seite(extra, jahr, bilder){ // bilder = so viele Stufen hatten damals ein eigenes Aussehen
  const von = jahr === JAHR0 ? "" : jahr + "-01-01", bis = (jahr + 1) + "-01-01", g = {};
  gebaeude(extra, von, bis).forEach(b => { if (!b.lock) g[b.id] = [b.lvl, b.raw, b.sterne]; });
  const f = festung(extra, von, bis); if (f) g.festung = [f.lvl, f.raw, 0]; // v112
  return {xp: Math.round(zeitraum(extra, von, bis).xp), mb: bilder, g};
}
// Seite: [Stufe, eigenes Level, Sterne]. Vergleichswert: erst Sterne, dann Stufe
export const sterneAus = x => x[2] ?? sterneVon(x[1]);
export const wert = (stufe, sterne) => sterne * 100 + stufe;
// Rekord eines Gebäudes aus den abgeschlossenen Jahren vor „jahr“. Der Prolog ist nur Erinnerung und zählt nicht.
export function rekord(chronik, id, jahr){
  let r = null; Object.keys(chronik || {}).forEach(j => { const x = (chronik[j].g || {})[id]; if (+j > JAHR0 && +j < jahr && x && (!r || wert(x[0], sterneAus(x)) > r.wert)) r = {jahr: +j, stufe: x[0], sterne: sterneAus(x), wert: wert(x[0], sterneAus(x))}; }); return r;
}
// Beste je erreichte Sternfarbe (abgeschlossene Jahre, auch der Prolog): weht als Wimpel am Gebäude
export function wimpel(chronik, id, jahr, jetzt){
  let n = 0; Object.keys(chronik || {}).forEach(j => { const x = (chronik[j].g || {})[id]; if (+j < jahr && x) n = Math.max(n, sterneAus(x)); });
  return n ? farbeVon(Math.max(n, jetzt || 0)) : -1;
}
