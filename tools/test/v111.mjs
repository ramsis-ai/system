// v111: Zählweise ab Saison 2027 (Ramsis 28.12.2026). Jede Aktion zählt neben dem Rathaus in genau ein Gebäude. node tools/test/v111.mjs (erfundene Daten)
import assert from "assert";
import { BUILD, gebaeude, STERNLOS, ARENA_BOSS, ARENA_LIGA } from "/home/claude/system/stand.js";
import { compute, normalize, DEFAULT_ACTIONS } from "/home/claude/system/engine.js";
const tage = (von, n) => Array.from({length: n}, (_, i) => { const d = new Date(von + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + i); return d.toISOString().slice(0, 10); });
let k = 0; const e = (d, a, n = 1) => ({id: "e" + (k++), d, a, n}), by = (G, id) => G.find(b => b.id === id), waechst = b => b.lvl > 1 || b.sterne > 0 || b.pct > 0, steht = b => b.lvl === 1 && b.sterne === 0 && b.pct === 0;
// Eigene Aktionen wie aus der Rubrik Bibliothek: Kategorie (type) entscheidet
const eigene = [["Sachbuch gelesen (30 Min)", "Geist", "Lesen", 15], ["Manga-Kapitel gelesen", "Geist", "Manga", 5], ["Anime-Folge geschaut", "Geist", "Anime", 5], ["Im Kino gewesen", "Geist", "Kino", 15], ["Parfum-Session (riechen, lernen, vergleichen)", "Geist", "Parfum", 15]].map(([name, skill, type, xp]) => ({name, skill, type, xp, gold: 0, hint: "", custom: true}));
const grund = tage("2026-11-02", 56).flatMap(d => [e(d, "Tagesplanung gemacht"), e(d, "Lernblock (30 Min)")]), jan = tage("2027-01-01", 14);
const lauf = (L, heute = "2027-01-20") => { const D = normalize({log: [...grund, ...jan.map(d => e(d, "Tagesplanung gemacht", 3)), ...L]}); eigene.forEach(a => { if (!D.actions.some(x => x.name === a.name)) D.actions.push(a); }); return gebaeude(compute(D, heute).extra, "2027-01-01"); };
const nur = (akt, n = 2) => lauf(jan.map(d => e(d, akt, n))), andere = (G, ...ids) => G.filter(b => !["rathaus", "dojo", "arena", "schatz", ...ids].includes(b.id) && !b.lock).every(steht);
assert(DEFAULT_ACTIONS.some(a => a.name === "Hörbuch gehört (15 Min)" && a.type === "Hoerbuch"), "Aktion Hörbuch fehlt");
console.log("ohne alles:", lauf([]).filter(b => !b.lock).map(b => b.id + ":" + b.lvl + "/" + Math.round(b.pct)).join(" "));
// Bibliothek: Bücher, Manga und Gelerntes. Nachrichten zählen seit v124 ins Radio. Keine Podcasts, keine Filme, keine Lernblöcke
for (const a of ["Sachbuch gelesen (30 Min)", "Manga-Kapitel gelesen", "Finanzen gelernt (30 Min)"]) { const G = nur(a); assert(waechst(by(G, "bib")), a); assert(andere(G, "bib"), a + " zählt doppelt"); }
// Radio: Podcasts, Hörbücher und News, sonst nichts
for (const a of ["Podcast gehört", "Hörbuch gehört (15 Min)", "News-Update (10 Min)"]) { const G = nur(a, 3); assert(!by(G, "radio").lock && waechst(by(G, "radio")), a); assert(andere(G, "radio"), a + " zählt doppelt"); }
// Kino: alles zum Schauen, eigene Punkte, keine Sterne
{ const G = nur("Anime-Folge geschaut", 4), ki = by(G, "kino"); assert(!ki.lock && ki.lvl > 1 && ki.sterne === 0 && (ki.voll ? /Rathaus/ : /XP bis Level/).test(ki.next) && !/Bronze/.test(ki.next) && ki.area === "Filme und Serien", JSON.stringify(ki)); assert(andere(G, "kino")); assert(STERNLOS.has("kino"));
  const r = by(G, "rathaus"); assert(ki.lvl <= r.lvl); const V = nur("Im Kino gewesen", 30), kv = by(V, "kino"); assert(kv.lvl === by(V, "rathaus").lvl && kv.sterne === 0, "Kino bleibt am Rathaus stehen, ohne Sterne"); }
// Prolog 2026: Das Kino bleibt, wie es war
{ const D = normalize({log: grund}); assert(by(gebaeude(compute(D, "2026-12-28").extra, ""), "kino").lock, "Kino im Prolog"); }
// Trainingshalle: jeder Sport. Die Arena zählt keinen Sport mehr, sie lebt von Liga und Boss (siehe unten)
for (const a of ["Krafttraining", "Ausdauertraining", "Sport gemacht", "Dehnen (10 Min)"]) { const G = nur(a, 1); assert(waechst(by(G, "halle")), a); assert(andere(G, "halle"), a); }
// Dojo: Disziplin und Routinen (Abendroutine, Schlaf), aber nicht die Finanz-Aktionen
{ const o = by(lauf([]), "dojo"), m = by(nur("Abendroutine (Zähne, Zwischenräume, Gesicht)", 1), "dojo"), f = by(nur("Budget-Check gemacht", 1), "dojo"), wert = b => b.lvl * 1000 + b.sterne * 100 + b.pct;
  assert(wert(m) > wert(o), "Abendroutine zählt ins Dojo"); assert(Math.abs(wert(f) - wert(o)) < 1e-6, "Budget-Check zählt nicht ins Dojo"); assert(waechst(by(nur("Pünktlich ins Bett", 1), "dojo"))); assert(Math.abs(wert(by(nur("Schlafziel erreicht", 1), "dojo")) - wert(o)) < 1e-6, "Schlafziel zählt in den Brunnen, nicht ins Dojo"); }
// Brunnen = Gesundheit: active365 schaltet ihn frei und zählt 1, Schrittziel und Schlafziel je 0,5
{ const wert = b => b.lvl * 1000 + b.sterne * 100 + b.pct, a = jan.map(d => e(d, "active365-Einheit")), o = by(lauf(a), "brunnen"), s1 = by(lauf([...a, ...jan.map(d => e(d, "Schrittziel erreicht"))]), "brunnen"), s2 = by(lauf([...a, ...jan.map(d => e(d, "Schlafziel erreicht"))]), "brunnen");
  assert(!o.lock && waechst(o) && o.area === "Gesundheit" && /Schrittziel/.test(o.how)); assert(wert(s1) > wert(o) && wert(s2) > wert(o), "Schrittziel und Schlafziel zählen in den Brunnen"); }
// Schatzkammer = Sparen, Bank = Überblick: Die Bank zählt keine Spar-Aktionen mehr
{ const G = lauf([]), sch = by(G, "schatz"); assert(sch.area === "Sparen" && /Spar-Aktion/.test(sch.how)); assert(by(nur("Budget-Check gemacht", 1), "bank").area === "Finanzen im Blick"); }
// Bank: nur Finanzen, das Gelernte nicht
{ const G = nur("Budget-Check gemacht", 1); assert(!by(G, "bank").lock && waechst(by(G, "bank"))); const L = nur("Finanzen gelernt (30 Min)", 1), b = by(L, "bank"); assert(b.lock || steht(b), "Finanzen gelernt zählt nicht in die Bank"); }
// Parfum und andere Hobby-Sessions zählen seit v116 in die Wunderkammer und sonst nur ins Rathaus
{ const G = nur("Parfum-Session (riechen, lernen, vergleichen)"); assert(waechst(by(G, "wunder")), "Parfum zählt in die Wunderkammer"); assert(andere(G, "wunder"), "Parfum zählt doppelt"); }
// Arena: Liga und Bosskämpfe. Ohne Boss und Spieltag steht sie
{ const G = lauf([]), a = by(G, "arena"); assert(a.area === "Liga und Bosskämpfe" && /Bosskampf/.test(a.how)); assert(ARENA_BOSS === 2 && String(ARENA_LIGA) === "3,2,1");
  const viel = lauf(tage("2027-01-04", 14).flatMap(d => [e(d, "Lernblock (30 Min)", 12), e(d, "Krafttraining", 1)])), av = by(viel, "arena"); console.log("Arena nach zwei starken Wochen:", av.lvl, av.sterne, Math.round(av.pct), "| ohne:", a.lvl, Math.round(a.pct));
  assert(waechst(av) && waechst(a), "Liga-Spieltag zählt in die Arena");
  const frueh = by(lauf(tage("2027-01-01", 4).map(d => e(d, "Ausdauertraining", 2)), "2027-01-05"), "arena"); assert(steht(frueh), "vor dem ersten Spieltag und ohne Boss steht die Arena, auch mit Ausdauertraining"); }
// Akademie unverändert, Texte lesbar, nichts über dem Rathaus
{ const G = nur("Lernblock (30 Min)", 3), r = by(G, "rathaus"); assert(waechst(by(G, "akad")) && steht(by(G, "bib"))); G.forEach(x => { assert(x.lock || x.lvl <= r.lvl, x.id); assert(!/NaN|undefined/.test(JSON.stringify(x)), x.id); }); }
console.log("V111 OK");
