// Fahrplan des Monats und monatlicher System-Check (Wunsch Ramsis 26.12.2026, 17:36): Was kommt diesen Monat, was ist neu im System,
// und einmal im Monat wird das System selbst geprüft. Ideen landen bis dahin im Ideen-Speicher (D.ideen), umgebaut wird nach dem Check. Reine Rechnung.
import { addDays, zeitraum } from "./engine.js?v=119";
import { vollmonde, MOND0 } from "./extras.js?v=119";
import { termine } from "./saison.js?v=119";

// Wird beim monatlichen System-Check gepflegt: neu = seit diesem Monat dabei, kommt = als Nächstes geplant
export const SYSTEM = {
  "2026-12": {neu: ["Liga: jede Woche gegen deine eigenen Geister und vier Jäger", "Fleißpfad als Landkarte, mit Etappen, Mini-Aufgaben und Boss-Level", "Vollmond und große Events mit eigenen Tieren, Kleidung und Bewohnern", "Monatsboss mit klaren Regeln, Treffern von selbst und Vorschau der Beute", "Bank in CHF, Brunnen für active365, Tagesabschluss und Rückblicke", "Attribute, Fertigkeiten und Tier-Stufen", "Tagesplan mit Ablauf: freie Zeilen zum Abhaken, auch für alles, was keine Aufgabe ist", "Töne zum Einschalten: der Schalter 🔔 steht ganz oben", "Sammelbuch: Begleiter und Reittier desselben Zeitalters sind ein Paar, jedes volle Paar gibt 3 Seelensteine", "Ein Umhang für jedes vollendete Denkmal: 12 von 12 Etappen eines Jahresziels, er bleibt für immer", "Ruhmeshalle: Deine Denkmäler stehen als Bild bei ihren Etappen", "Wächter-Sammlung in der Ruhmeshalle: jeder besiegte Monatsboss als kleine Figur", "Monatsboss: Kundschafter und Leibwache haben eigene Bilder", "Dorf: Umland frei wählen, aus allen Zeitaltern, die es schon erreicht hat", "Deine Figur jubelt nach der vollen Tagesquest und verneigt sich nach einem Bosssieg"], kommt: ["Samurai-Rüstung als viertes Teil des Sets", "Was dein erster System-Check ergibt"]},
  "2027-01": {neu: ["Studium: Türme für Prüfungen, Abgaben, Vorträge und Deadlines, ein Ziegel je Lernblock", "Studium: Schreib, was du gelernt hast und wie lange, die App setzt die Ziegel in den passenden Turm", "Liga als Monatssaison: jede Woche ein Spieltag, Auf- und Abstieg am Monatsende", "Brunnen und Bank als eigene Bereiche auf der Seite", "Zeitalter unter dem Dorf antippen zeigt nur dessen Gebäude", "Gebäude oder seinen Namen antippen wählt es, nochmal antippen springt dorthin, wo du dafür einträgst", "Neue Zählweise: Bibliothek für Bücher und Gelerntes, Radio für alles zum Hören, Kino für alles zum Schauen mit eigener Stufe, Trainingshalle für jeden Sport, Arena für Liga und Bosskämpfe, Dojo auch für die Abendroutine, Brunnen für Gesundheit mit Schrittziel und Schlafziel, Schatzkammer fürs Sparen", "Neue Aktion: Hörbuch gehört, je 15 Minuten", "Akademie: der Baum des Wissens, ein eigenes Gebäude für Studium und Karriere", "Das Dorf wächst: ein neues Viertel vor dem Osttor mit drei Feldern, die Akademie steht auf dem ersten", "Kriegsfestung mit eigener Stufe: Sie wächst an jedem Tag, an dem du Clash-Aufgaben abhakst und nichts verfallen lässt", "Neustart: Dein Inventar aus dem Prolog liegt in der Chronik im Rathaus, die Saison beginnt leer", "Ränge heißen jetzt Anwärter, Lehrling, Geselle, Meister, Großmeister und Legende", "Der Rang ersetzt die Level-Titel Novize bis Legende", "Neustart an jedem Jahreswechsel: Was vor dem 01.01. zu Ende war, wandert beim Abholen ins Archiv", "Leiste ganz oben: Tagesplan, Tägliche Quest und Session auf einen Blick, Antippen springt hin", "Liga: Diese Woche aussetzen, der Spieltag fällt dann ohne Folgen aus", "Arena: Ein besiegter Monatsboss bringt 4 Punkte", "Kino und Kriegsfestung sparen auf, was über die Stufe des Rathauses hinausgeht, höchstens für ein Level", "Hobbys eintragen: Cardistry, Mentalism, Parfüm und Brettspiel", "Wunderkammer: ein eigenes Haus für deine Hobbys im neuen Viertel, mit Meistersternen", "Verdiente Belohnungen verfallen nicht mehr: Vollmond, Events und Boss-Beute bleiben abholbar", "Die Prüfungsphase zählt zur neuen Saison: Was du davon schon abgeholt hast, bleibt beim Neustart"], kommt: ["Tier-Aufstieg mit Balken und Combos", "Was dein System-Check am 1. Februar ergibt"]}
};
export const systemFuer = m => SYSTEM[Object.keys(SYSTEM).filter(k => k <= m).sort().pop()] || {neu: [], kommt: []};
const ende = m => addDays(addDays(m + "-01", 32).slice(0, 7) + "-01", -1), vor = m => addDays(m + "-01", -1).slice(0, 7);
export const MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"], monatName = m => `${MONATE[+m.slice(5) - 1]} ${m.slice(0, 4)}`;
// Alles, was in diesem Monat ansteht: [{von, bis, ic, n, t, wann: vorbei | jetzt | kommt}]
export function fahrplan(heute, D){
  const m = heute.slice(0, 7), a = m + "-01", z = ende(m), T = [], rein = (von, bis, ic, n, t, zu = "") => { if (von <= z && bis >= a) T.push({von, bis, ic, n, t, zu, wann: bis < heute ? "vorbei" : von <= heute ? "jetzt" : "kommt"}); };
  const boss = (D.ibosses || []).find(b => b.month === m);
  rein(a, addDays(a, 6), "📋", `Rückblick auf den ${MONATE[+vor(m).slice(5) - 1]} und System-Check`, (D.rb || {})["S" + vor(m)] ? "erledigt" : "10 Minuten, dann weißt du, was diesen Monat zählt", "check:" + vor(m));
  rein(a, z, "⚔️", boss ? `Monatsboss: ${boss.name}` : "Monatsboss wählen", boss ? "zählt von selbst mit jedem passenden Eintrag" : "drei Vorschläge warten im Bereich Interessen-Boss", "#iboss");
  vollmonde(a, 3).filter(e => e.voll >= MOND0).forEach(e => rein(e.von, e.bis, "🌕", "Vollmond über dem Dorf", "3 Tage, 5 Stufen, Schmuck und Bewohner", "mond:"));
  termine(heute, D.termine).forEach(e => rein(e.von, e.bis, e.ic, e.n, e.je.map(x => x[0]).slice(0, 2).join(" und "), "sai:vor"));
  ((D.termine || {}).pruef || []).forEach(p => rein(p.d, p.d, "✍️", p.n ? `Prüfung: ${p.n}` : "Prüfung", "danach „Prüfung geschrieben“ eintragen", "pruef:"));
  if (m.endsWith("-12")) { rein(m + "-24", m + "-26", "🎄", "Winterfest", "an 2 von 3 Tagen alle Tagesquests", "#events"); rein(m + "-29", z, "🎆", "Jahreswende", "Jahresziele fürs neue Jahr festlegen", "#ygsec"); }
  (((D.yg || {})[m.slice(0, 4)] || {}).goals || []).forEach(g => { const e = (g.ms || [])[+m.slice(5) - 1]; if (e && e.t) rein(z, z, g.ic || "🎯", `Etappe: ${e.t}`, e.d ? "geschafft" : g.title, "#ygsec"); });
  rein(addDays(z, -2), z, "💰", "Monatsfinale", "die letzten 3 Tage ohne Ausgabe", "#events");
  return {m, T: T.sort((x, y) => x.von < y.von ? -1 : x.von > y.von ? 1 : x.bis < y.bis ? -1 : 1)};
}
// Zahlen eines Monats für den System-Check: Wie wurde das System genutzt, wie steht die Spielwirtschaft?
export function bilanz(m, extra, D, quests, ligaV = []){
  const a = m + "-01", z = ende(m), b = addDays(z, 1), drin = d => !!d && d >= a && d <= z, L = extra.log.filter(r => drin(r.d)); let aktiv = 0, voll = 0;
  for (let d = a; d <= z && d <= extra.today; d = addDays(d, 1)) { const q = quests(d); if (q >= 3) aktiv++; if (q >= 5) voll++; }
  const zahl = {}; L.forEach(r => { zahl[r.a] = (zahl[r.a] || 0) + r.qty; }); const claims = Object.entries(D.evClaim || {}).filter(([, c]) => drin(c.d)), art = p => claims.filter(([k]) => k.startsWith(p)).length;
  const kauf = (D.buys || []).filter(x => drin(x.d) && x.p > 0), boxen = (D.boxes || []).filter(x => drin(x.d)), boss = (D.ibosses || []).find(x => x.month === m), wochen = ligaV.filter(w => drin(w.mo));
  return {m, tage: Math.min(+z.slice(8), extra.today < a ? 0 : extra.today > z ? 31 : +extra.today.slice(8)), aktiv, voll, eintraege: L.length, xp: Math.round(zeitraum(extra, a, b).xp), top: Object.entries(zahl).sort((x, y) => y[1] - x[1]).slice(0, 5),
    boxen: boxen.length, kaeufe: kauf.length, essenzAus: kauf.filter(x => x.cur === "essenz").reduce((s, x) => s + x.p, 0), seelenAus: kauf.filter(x => x.cur === "seelen").reduce((s, x) => s + x.p, 0), essenz: D.inv.essenz, seelen: D.inv.seelen,
    level: art("lv:"), pfad: art("pfad:"), mond: art("mond:"), gross: art("sai:"), liga: wochen.map(w => w.p), boss: boss ? boss.name : "", rueckblicke: Object.keys(D.rb || {}).filter(k => !/^[MS]/.test(k) && k >= a && k <= z).length, abende: Object.keys(D.tb || {}).filter(drin).length};
}
export const FRAGEN = [["a", "Was hat dir am meisten Spaß gemacht oder geholfen?"], ["b", "Was war unklar, nervig oder zu viel?"], ["c", "Was soll sich ändern? Höchstens drei Dinge."]];
export function checkText(B, antwort, ideen){
  const z = (n, t) => `${n} ${t}`; return [`Stand laden App. System-Check ${monatName(B.m)}:`, "",
    `Nutzung: ${z(B.aktiv, "aktive Tage")}, davon ${z(B.voll, "volle")} (von ${B.tage}), ${z(B.eintraege, "Einträge")}, ${z(B.xp, "XP")}, ${z(B.abende, "Tagesabschlüsse")}, ${z(B.rueckblicke, "Wochenrückblicke")}`,
    `Am häufigsten: ${B.top.map(([n, v]) => `${n} (${v})`).join(", ") || "nichts"}`,
    `Spielwirtschaft: ${z(B.boxen, "Lootboxen geöffnet")}, ${z(B.kaeufe, "Käufe")} (${B.essenzAus} Essenz, ${B.seelenAus} Seelensteine), Guthaben ${B.essenz} Essenz und ${B.seelen} Seelensteine`,
    `Abgeholt: Fleißpfad ${B.pfad}, Mini-Level ${B.level}, Vollmond ${B.mond}, große Events ${B.gross}. Liga-Plätze: ${B.liga.join(", ") || "noch keine Wertung"}. Monatsboss: ${B.boss || "keiner gewählt"}`,
    "", `Hilft beim Handeln (1 bis 5): ${antwort.h || "keine Angabe"}. Macht Spaß (1 bis 5): ${antwort.s || "keine Angabe"}.`, ...FRAGEN.map(([k, q]) => `${q}\n${antwort[k] || "(leer)"}`),
    "", ideen.length ? "Ideen aus dem Monat:\n" + ideen.map(i => `- ${i.t}`).join("\n") : "Keine Ideen notiert.", "", "Bitte prüfen: Was davon bauen wir, was lassen wir weg, und was sagt die Spielwirtschaft? Danach den Fahrplan für den Monat anpassen."].join("\n");
}
