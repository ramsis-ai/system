// Rechen-Engine: bildet die Formeln des Sheets "Fortschritt" nach.
// Eingabe: Rohdaten (Log, Aufgaben, Ausgaben, Joker, Truhen). Ausgabe: Tabellen im Format, das die Oberfläche kennt.

import { kombos } from "./kombo.js?v=145";
export const DEFAULT_SETTINGS = {
  baseGold: 25, cap: 150,
  goals: { Training: 2, Lernblock: 3, Vortrag: 1, Planung: 4 },
  jokerPerMonth: 2,
  kontoStart: "2026-12", // ab diesem Monat sammelt sich Restgold im Gold-Konto
  carryStart: "2027-01", // Finanz-Chat 19.12.: Überziehung wird ab hier übertragen (Test)
  carryMax: 0.5,         // pro Monat höchstens 50 % des Monatsbudgets (cap) als Übertrag
  streakGold: { konsum: 3, mundart: 1, planung: 1, bewegung: 1 },
  start: "2026-11-02", kombiXP: 15,
  dynFrom: "2026-12-21", goalMin: { Training: 1, Lernblock: 2, Vortrag: 1, Planung: 2 }, goalMax: { Training: 4, Lernblock: 6, Vortrag: 2, Planung: 7 },
  task: { ontime: 20, late: 5, early: 30, frog: 2, moved: 5, min: 5, sub: 5, subBonus: 2, subBonusMax: 20 }
};

export const DEFAULT_ACTIONS = [
  ["Krafttraining", "Körper", "Training", 30, 0, "Jedes Training zählt, egal wie lang. Zählt fürs Wochenziel Trainings"],
  ["Ausdauertraining", "Körper", "Training", 30, 0, "Laufen, Rad, Schwimmen usw. Jedes Training zählt. Zählt fürs Wochenziel Trainings"],
  ["Sport gemacht", "Körper", "Training", 30, 0, "Jede andere Sporteinheit (Fußball, Ski, Klettern …). Zählt fürs Wochenziel Trainings"],
  ["Schrittziel erreicht", "Körper", "Schritte", 10, 0, "Garmin-Tagesziel oder mind. 8.000 Schritte (automatisch aus dem Sync)"],
  ["Dehnen (10 Min)", "Körper", "Dehnen", 10, 0, ""],
  ["Beckenboden & Atmung", "Körper", "Koerper", 5, 0, ""],
  ["Ernährungsgewohnheit gehalten", "Körper", "Ernaehrung", 10, 0, "Pro Tag, an dem die aktuelle Gewohnheit klappt"],
  ["Lernblock (30 Min)", "Geist", "Lernblock", 25, 0, "Zählt fürs Wochenziel Lernblöcke"],
  ["Vorlesung besucht", "Geist", "Vorlesung", 10, 0, "Ein Tipp pro Termin, vor Ort oder online dabei gewesen"],
  ["Probefragen / Karteikarten", "Geist", "Geist", 15, 0, ""],
  ["Prüfung geschrieben", "Geist", "Pruefung", 100, 0, "Zählt sofort nach der Prüfung, egal wie sie lief. Drei Punkte in der Prüfungsphase"],
  ["Abgabe eingereicht", "Geist", "Abgabe", 50, 0, "Bericht, Paper oder Projekt abgegeben. Schließt den Turm im Bereich Studium"],
  ["Schritt Auslandssemester", "Geist", "Geist", 40, 0, "Jeder konkrete Bewerbungsschritt"],
  ["Vortrag geübt + aufgenommen", "Auftreten", "Vortrag", 30, 0, "Laut geübt und aufgenommen, oder mit Claude 3× durchgesprochen. Zählt fürs Wochenziel Vortragsübungen"],
  ["Position in Diskussion vertreten", "Auftreten", "Auftreten", 20, 0, ""],
  ["Vortrag / Referat gehalten", "Auftreten", "Referat", 100, 0, "Vor echtem Publikum"],
  ["Tagesplanung gemacht", "Disziplin", "Planung", 10, 0, "Zählt fürs Wochenziel und den Planungs-Streak"],
  ["Tagesabschluss gemacht", "Disziplin", "Abschluss", 10, 0, "Abends Prioritäten abgehakt und 1 Satz Reflexion"],
  ["Treppe statt Rolltreppe/Lift", "Körper", "Treppe", 5, 0, "Pro Gelegenheit"],
  ["Pünktlich", "Disziplin", "Puenktlich", 5, 0, "Pro Termin"],
  ["Mundart (10 Min)", "Disziplin", "Mundart", 10, 0, "Zählt für den Mundart-Streak"],
  ["Impulskauf widerstanden", "Disziplin", "Widerstanden", 25, 2, "48-Stunden-Regel eingehalten"],
  ["Wochenrückblick (Bosskampf)", "Disziplin", "Boss", 50, 0, ""],
  ["Special Event", "Disziplin", "Event", 50, 5, "Besondere Leistung, im Rückblick festgelegt"],
  ["Abendroutine (Zähne, Zwischenräume, Gesicht)", "Körper", "Pflege", 10, 0, "Alles erledigt"],
  ["Kau-Impuls abgefangen", "Disziplin", "Naegel", 5, 0, "Gegenreaktion gemacht (Faust, Ball kneten, Cardistry)"],
  ["Tagesabschnitt ohne Nägelkauen", "Disziplin", "Naegel", 5, 0, "Morgens, mittags oder abends. Bis zu 3 am Tag"],
  ["Tag ohne Nägelkauen", "Disziplin", "Naegelfrei", 15, 0, "Abends ehrlich eintragen"],
  ["Scroll-Impuls abgefangen", "Disziplin", "Handy", 5, 0, "Handy weggelegt statt zu scrollen"],
  ["Impuls nachgegeben", "Disziplin", "Rueckfall", 0, 0, "Ehrlich notiert, keine Strafe. Danach die Recovery-Quest"],
  ["Recovery-Quest erledigt", "Disziplin", "Recovery", 10, 0, "Nach einem Rückfall direkt wieder eingestiegen"],
  ["Finanzen gelernt (30 Min)", "Geist", "Finanzen", 15, 0, "30 Minuten zu Budget, Sparen oder Anlegen gelernt"],
  ["Budget-Check gemacht", "Disziplin", "Finanzen", 10, 0, "Ausgaben und Gold der Woche angeschaut"],
  ["Jahresziel-Etappe erreicht", "Disziplin", "Jahresziele", 25, 0, "Eine Monats-Etappe eines Jahresziels geschafft"],
  ["WOOP-Briefing gemacht", "Disziplin", "WOOP", 5, 0, "Vor einem Block: Wunsch, Ergebnis, Hindernis, Wenn-Dann-Plan"],
  ["Automatik-Check gemacht", "Disziplin", "SRBAI", 10, 0, "4 Fragen zu einer Gewohnheit (alle 2 bis 4 Wochen)"],
  ["Pünktlich aufgestanden", "Disziplin", "Aufstehen", 10, 0, "Bis 15 Min nach deiner Zielzeit"],
  ["Pünktlich ins Bett", "Körper", "Schlaf", 10, 0, "Bis 15 Min nach deiner Zielzeit"],
  ["Schlafziel erreicht", "Körper", "Schlafziel", 10, 0, "Mindestens deine Ziel-Schlafdauer (Standard 8 Stunden)"],
  ["Handyfrei vor dem Schlafen (30 Min)", "Disziplin", "Handy", 10, 0, "Letzte 30 Min vor dem Schlafen ohne Handy"],
  ["Neue Strategie ausprobiert", "Geist", "Strategie", 15, 0, "Neue Lern-, Vortrags- oder Gewohnheitsstrategie getestet"],
  // v115 (Ramsis 29.12.2026): Hobbys zum Eintragen. Üben zählt je 30 Minuten, Testen und Spielen je Mal. Die Kategorien passen zu den Monatsbossen, das Haus dafür folgt
  ["Cardistry geübt (30 Min)", "Geist", "Cardistry", 15, 0, "Hobby. Pro 30 Minuten Üben, Anzahl = wie oft 30 Minuten"],
  ["Mentalism geübt (30 Min)", "Geist", "Mentalism", 15, 0, "Hobby. Pro 30 Minuten Üben, Anzahl = wie oft 30 Minuten"],
  ["Parfüm getestet", "Geist", "Parfum", 15, 0, "Hobby. Pro Mal, egal wie lange: riechen, vergleichen, dazulernen"],
  ["Brettspiel gespielt", "Geist", "Brettspiel", 15, 0, "Hobby. Pro Spiel, egal wie lange"],
  ["Podcast gehört", "Geist", "Podcast", 10, 0, "Pro Folge. Baut das Radio aus"],
  ["Hörbuch gehört (15 Min)", "Geist", "Hoerbuch", 10, 0, "Pro 15 Minuten, Anzahl = wie oft 15 Minuten. Baut das Radio aus"], // v111, Ramsis 28.12.2026: Das Radio zählt alles zum Hören, gemessen an der Hörzeit (10 XP je 15 Minuten)
  ["Einfach angefangen", "Disziplin", "Start", 5, 0, "Mindestens 5 Minuten an etwas gesessen, das du vor dir hergeschoben hast (Schnellstart der Session)"],
  ["Mini-Challenge", "Disziplin", "Mini", 5, 0, "Eine kleine Aufgabe von 1 bis 5 Minuten aus dem Fleißpfad, höchstens 2 am Tag"],
  ["News-Update (10 Min)", "Geist", "News", 10, 0, "Nachrichten bewusst gehört, gelesen oder geschaut. Baut das Radio aus. Ein News-Podcast zählt nur einmal: als News oder als Podcast"],
  ["active365-Einheit", "Körper", "Active", 5, 0, "Eine Einheit in der active365-App. Baut den Brunnen aus"],
  ["Ausgaben eingetragen", "Disziplin", "Finanzen", 5, 0, "Einmal am Tag hingeschaut, auch wenn du nichts ausgegeben hast. Baut die Bank aus"]
].map(([name, skill, type, xp, gold, hint]) => ({ name, skill, type, xp, gold, hint }));
// Nicht mehr im Angebot (v108: Arztberichte entfallen). Nur noch zum Rechnen da, damit alte Einträge ihre XP behalten. alt = wird nirgends mehr angezeigt
const ALT_ACTIONS = [["Arztbericht-Session (30 Min)", "Geist", "Arbeit", 20, 0, ""]].map(([name, skill, type, xp, gold, hint]) => ({ name, skill, type, xp, gold, hint, alt: true }));

export const DEFAULT_CHESTS = [
  ["Filmabend mit Snacks", 0], ["1 Stunde extra Gaming", 0], ["Neues Brettspiel ausprobieren", 0],
  ["Cardistry-Session ohne Zeitlimit", 0], ["Parfum-Recherche-Abend", 0], ["Lieblingsessen kochen", 0],
  ["Ausschlafen ohne Wecker", 0], ["Serien-Marathon (3 Folgen)", 0], ["+5 € Extra-Budget", 5]
].map(([name, gold]) => ({ name, gold }));

// Lootbox-Inhalte: rarity common | rare | epic | legendary; kind essenz | seelen | gold | titel | skin | deko | echt
export const DEFAULT_LOOT = [
  ["Essenz ×30", "common", "essenz", 30], ["Essenz ×50", "common", "essenz", 50],
  ["Deko: Laterne", "common", "deko", 1], ["Deko: Kirschbaum", "common", "deko", 1], ["Deko: Banner", "common", "deko", 1], ["Deko: Blumenbeet", "common", "deko", 1],
  ["Filmabend mit Snacks", "rare", "echt", 1], ["1 Stunde extra Gaming", "rare", "echt", 1], ["Neues Brettspiel ausprobieren", "rare", "echt", 1],
  ["Cardistry-Session ohne Zeitlimit", "rare", "echt", 1], ["Parfum-Recherche-Abend", "rare", "echt", 1], ["Lieblingsessen kochen", "rare", "echt", 1],
  ["Ausschlafen ohne Wecker", "rare", "echt", 1], ["Serien-Marathon (3 Folgen)", "rare", "echt", 1], ["Essenz ×120", "rare", "essenz", 120],
  ["Seelensteine ×3", "epic", "seelen", 3], ["Titel: Schattenläufer", "epic", "titel", 1],
  ["Titel: Jäger der Gewohnheit", "epic", "titel", 1], ["Gebäude-Skin: Obsidian-Rathaus", "epic", "skin", 1],
  ["Titel: Monarch der Schatten", "legendary", "titel", 1],
  ["Charakter-Skin: Schattenmantel", "legendary", "skin", 1], ["Seelensteine ×10", "legendary", "seelen", 10],
  ["Umhang: Purpurnacht", "rare", "skin", 1], ["Waffe: Schattendolche", "epic", "skin", 1], ["Aura: Eisblau", "rare", "skin", 1],
  ["Aura: Höllenfeuer", "epic", "skin", 1], ["Waffe: Kristallklinge", "rare", "skin", 1], ["Umhang: Königsrot", "epic", "skin", 1],
  ["Marvel-Abend: ein Film oder zwei Folgen", "rare", "echt", 1], ["Mentalist-Abend: zwei Folgen", "rare", "echt", 1] // neue Einträge immer ans Ende, die Nummern davor bleiben
].map(([name, rarity, kind, amount]) => ({ name, rarity, kind, amount }));
const LOOT4 = ["Marvel-Abend: ein Film oder zwei Folgen", "Mentalist-Abend: zwei Folgen"]; // Stand 4: Serien und Filme sind Gewinne statt Bosse

// Alltag: eigenes Monatsbudget in der Bank, kostet kein Gold und bricht keine konsumfreien Tage
export const ALLTAG = ["Essen (Einkauf)", "Mittagessen unterwegs", "Haushalt & Drogerie", "Mobilität", "Gesundheit", "Studium"];
export const DEFAULT_FACTORS = { "Energy & Getränke": 1, "Auswärts essen": 1, "Brettspiele": 1, "Kleidung": 1, "Parfum": 1, "Technik & Zubehör": 1, "In-App-Kauf": 1.5, "Sonstiges": 1 };

// Abzeichen wie im Tab "Erfolge": [Name, Bedingung, Messgröße, Ziel]
const BADGES = [
  ["Erster Schritt", "Ersten Eintrag im Log gemacht", m => m.logRows, 1],
  ["Eisenwille", "10 Trainings absolviert", m => m.type.Training, 10],
  ["Unaufhaltsam", "30 Trainings absolviert", m => m.type.Training, 30],
  ["Bücherwurm", "20 Lernblöcke geschafft", m => m.type.Lernblock, 20],
  ["Gelehrter", "60 Lernblöcke geschafft", m => m.type.Lernblock, 60],
  ["Stimme gefunden", "5 Vortragsübungen aufgenommen", m => m.type.Vortrag, 5],
  ["Bühnenheld", "Ersten Vortrag vor Publikum gehalten", m => m.type.Referat, 1],
  ["Froschkönig", "25 Frösche erledigt", m => m.frogsDone, 25],
  ["Widerstandskämpfer", "10 Impulskäufen widerstanden", m => m.type.Widerstanden, 10],
  ["Konsum-Mönch", "30 Tage am Stück konsumfrei", m => m.maxKonsum, 30],
  ["Mundart-Lehrling", "30 Mundart-Einheiten", m => m.type.Mundart, 30],
  ["Uhrwerk", "20-mal pünktlich", m => m.type.Puenktlich, 20],
  ["Bossbezwinger", "4 Bosskämpfe bestanden", m => m.bossWon, 4],
  ["Veteran", "Gesamtlevel 10 erreicht", m => m.level, 10],
  ["Kombi-Meister", "10 Tage mit Sport und Dehnen", m => m.kombiDays, 10],
  ["Termintreu", "25 Aufgaben erledigt", m => m.tasksDone, 25],
  ["In Bewegung", "21 Tage Bewegungs-Streak", m => m.maxBew, 21],
  ["Treppensteiger", "50-mal Treppe statt Rolltreppe", m => m.type.Treppe, 50],
  ["Gewohnheit verankert", "Erste Gewohnheit mit Automatik-Ø ab 5", m => m.srbai, 1],
  ["Gepflegte Hände", "21 Tage ohne Nägelkauen", m => m.type.Naegelfrei, 21],
  ["Entdecker", "10 neue Strategien ausprobiert", m => m.type.Strategie, 10]
];

// ---------- Hilfen ----------
const pad = n => String(n).padStart(2, "0");
export const isoOf = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
export const deOf = iso => iso ? `${iso.slice(8, 10)}.${iso.slice(5, 7)}.${iso.slice(0, 4)}` : "";
export const addDays = (iso, n) => { const [y, m, d] = iso.split("-").map(Number); return isoOf(new Date(y, m - 1, d + n)); };
const eur = v => (Math.round(v * 100) / 100).toFixed(2).replace(".", ",") + " €";
const fmt = v => String(Math.round(v * 100) / 100).replace(".", ",");
const bar10 = f => { const k = Math.max(0, Math.min(10, Math.floor(10 * f))); return "█".repeat(k) + "░".repeat(10 - k); };

// Standard-Aktionen plus eigene; gespeicherte Werte (z. B. geänderte XP) überschreiben den Standard
// Umbenennungen (21.12.2026): „(20+ Min)“ entfällt, jedes Training zählt
const RENAMED = { "Krafttraining (20+ Min)": "Krafttraining", "Ausdauertraining (20+ Min)": "Ausdauertraining" };
// v108 (Ramsis 27.12.2026): Folgen und Filme zu Hause geben künftig 5 XP statt 10, Kino bleibt bei 15 (ein Ausflug). Der neue Wert gilt ab der Saison 2027,
// ältere Einträge behalten ihre XP. xpAb = [Datum, XP]; 0 heißt: von Hand geändert, nicht wieder anfassen
export const FILM5 = ["Mentalist-Folge geschaut", "Marvel-Film oder -Folge geschaut", "Reihen-Film oder -Staffel geschaut"], FILM_AB = "2027-01-01";
export const xpAm = (a, d) => a.xpAb && d >= a.xpAb[0] ? a.xpAb[1] : a.xp;
function mergeActions(stored) {
  const st = (Array.isArray(stored) ? stored : []).map(a => RENAMED[a.name] ? { ...a, name: RENAMED[a.name] } : a).map(a => FILM5.includes(a.name) && a.xpAb === undefined && a.xp > 5 ? { ...a, xpAb: [FILM_AB, 5] } : a)
    .map(a => a.name === "Im Kino gewesen" && a.xpAb === undefined && a.xp === 15 ? { ...a, xpAb: ["2027-01-01", 20] } : a); // v111 (Ramsis 28.12.2026): Kinobesuch ab der Saison 2027 20 statt 15 XP, ältere Einträge behalten ihre XP
  const byName = Object.fromEntries(st.map(a => [a.name, a]));
  const base = DEFAULT_ACTIONS.map(a => byName[a.name] ? { ...a, xp: byName[a.name].xp ?? a.xp } : a);
  const alt = ALT_ACTIONS.map(a => byName[a.name] ? { ...a, xp: byName[a.name].xp ?? a.xp } : a), names = new Set([...DEFAULT_ACTIONS, ...ALT_ACTIONS].map(a => a.name));
  return [...base, ...alt, ...st.filter(a => !names.has(a.name)).map(a => ({ ...a, custom: true }))];
}

export function normalize(D) {
  D = D || {};
  return {
    v: 1,
    settings: { ...DEFAULT_SETTINGS, ...(D.settings || {}), goals: { ...DEFAULT_SETTINGS.goals, ...((D.settings || {}).goals || {}) },
      streakGold: { ...DEFAULT_SETTINGS.streakGold, ...((D.settings || {}).streakGold || {}) }, task: { ...DEFAULT_SETTINGS.task, ...((D.settings || {}).task || {}) } },
    actions: mergeActions(D.actions),
    log: (D.log || []).map(r => RENAMED[r.a] ? { ...r, a: RENAMED[r.a] } : r), tasks: D.tasks || [], spend: D.spend || [], jokers: D.jokers || [],
    chests: D.chests || [], chestList: D.chestList && D.chestList.length ? D.chestList : DEFAULT_CHESTS,
    spendFactors: { ...DEFAULT_FACTORS, ...(D.spendFactors || {}), ...Object.fromEntries(ALLTAG.map(k => [k, 0])) }, bank: { kurs: 0, fix: [], ein: [], bud: {}, ...(D.bank || {}) },
    identity: D.identity || "… dranbleibt, sich bewegt und bewusst konsumiert.",
    srbai: D.srbai || 0,
    srbaiLog: D.srbaiLog || [],
    // Fassung 2: Skins ergänzt. Fassung 3 (Ramsis 26.12.): keine Gold-Beträge mehr, sie arbeiten gegen das Sparziel
    loot: (L => (D.loot && D.loot.length && (D.lootV || 1) < 4) ? [...L, ...DEFAULT_LOOT.filter(x => LOOT4.includes(x.name) && !L.some(y => y.name === x.name)).map((x, i) => ({id: "v4" + i, ...x}))] : L)(!(D.loot && D.loot.length) ? DEFAULT_LOOT.map((x, i) => ({id: "d" + i, ...x}))
      : ((D.lootV || 1) < 2 ? [...D.loot, ...DEFAULT_LOOT.filter(x => x.kind === "skin" && !D.loot.some(y => y.name === x.name)).map((x, i) => ({id: "v2" + i, ...x}))] : D.loot).filter(x => (D.lootV || 1) >= 3 || x.kind !== "gold")),
    lootV: 4,
    boxes: D.boxes || [],
    inv: { essenz: 0, seelen: 0, titles: [], skins: [], deko: [], rewards: [], pets: [], extras: [], ...(D.inv || {}) },
    dorf: { s: {}, k: {}, w: {}, a: {}, ...(D.dorf || {}) },
    termine: { pruef: [], ab: "", ...(D.termine || {}) }, studium: { t: [], ...(D.studium || {}) }, ideen: Array.isArray(D.ideen) ? D.ideen : [],
    activeTitle: D.activeTitle || "",
    equip: { umhang: "", waffe: "", aura: "", pet: "", mount: "", ruest: "", zpet: "", zmount: "", ...(D.equip || {}) },
    buys: D.buys || [],
    recov: D.recov || [],
    woop: D.woop || [],
    yg: D.yg || {},
    skills: Array.isArray(D.skills) && D.skills.length ? D.skills : null, tb: D.tb || {}, rb: D.rb || {}, css: { stand: [], nach: {}, e: [], ...(D.css || {}) },
    rev: D.rev || 0,
    wid: D.wid || "", wids: D.wids || [], weg: Array.isArray(D.weg) ? D.weg : [],
    ui: { col: {}, order: [], ...(D.ui || {}) },
    coc: { accts: [], done: {}, events: [], warAnchor: "", warAt: 0, cwlAt: 0, cwlTo: 8, gamesFrom: 22, gamesTo: 28, ...(D.coc || {}) },
    cal: { ev: [], at: "", stale: 0, ...(D.cal || {}) },
    kinoNew: D.kinoNew || [], kinoSeen: D.kinoSeen || [],
    sleep: { days: {}, ...(D.sleep || {}), goal: { hours: 8, ...((D.sleep || {}).goal || {}) } },
    wish: { star: [], bought: {}, want: {}, price: {}, st: {}, custom: [], hidden: [], ...(D.wish || {}) },
    dq: D.dq || {}, ibosses: D.ibosses || [], wq: D.wq || {}, evDyn: D.evDyn || {}, evClaim: D.evClaim || {}, profile: D.profile || [], samm: { par: [], spi: [], ...(D.samm || {}) }, ess: { tage: {}, fav: [], ...(D.ess || {}), ziel: { ...((D.ess || {}).ziel || {}) } }, lib: D.lib || [], libGone: D.libGone || [], libUndo: D.libUndo || null, plans: D.plans || {}, reihen: D.reihen || {}, watch: { now: (D.watch || {}).now || [], next: (D.watch || {}).next || [] }, relics: D.relics || [],
    sync: { url: "", pub: "", priv: null, seen: [], plan: null, at: "", ...(D.sync || {}) },
    body: { weights: [], food: [], steps: [], at: "", ...(D.body || {}) }
  };
}

// v113: Laufbahn statt E bis S, je 10 Level ein Rang
export const RANKS = ["Anwärter", "Lehrling", "Geselle", "Meister", "Großmeister", "Legende"];
export function compute(Din, todayIso) {
  const D = normalize(Din), S = D.settings, T = S.task;
  const today = todayIso || isoOf(new Date());
  const act = Object.fromEntries(D.actions.map(a => [a.name, a]));
  const monthStart = today.slice(0, 7) + "-01";
  const inMonth = d => d && d.slice(0, 7) === today.slice(0, 7);

  // Log
  const log = D.log.filter(r => r.a).map(r => {
    const a = act[r.a], qty = (r.n === null || r.n === undefined || r.n === "") ? 1 : Number(r.n);
    // Relikt des Gelehrten: +10 % XP auf Lernblöcke ab dem Tag der Wahl
    const boost = a && a.type === "Lernblock" ? 1 + 0.1 * (D.relics || []).filter(x => x.id === "gelehrt" && r.d >= x.from).length : 1;
    return { ...r, qty, skill: a ? a.skill : "?", type: a ? a.type : "", xp: a ? Math.round(xpAm(a, r.d || "") * qty * boost) : 0, gold: a ? a.gold * qty : 0 };
  });
  const byDay = {};
  log.forEach(r => { (byDay[r.d] ||= []).push(r); });
  const has = (d, type) => (byDay[d] || []).some(r => r.type === type);

  // Aufgaben
  const tasks = D.tasks.filter(t => t.t).map(t => {
    let xp = 0, status;
    if (t.done) {
      const base = !t.due ? T.ontime : t.done < t.due ? T.early : t.done === t.due ? T.ontime : T.late;
      xp = Math.max(T.min, base - (t.moved || 0) * T.moved) * (t.frog ? T.frog : 1);
      if (t.subs && t.subs.length) xp += Math.min(T.subBonusMax ?? 20, (T.subBonus ?? 2) * t.subs.length); // Abschluss-Bonus für Aufgaben mit Unterzielen
      status = !t.due ? "✅ erledigt" : t.done < t.due ? "✅ früh ⭐" : t.done === t.due ? "✅ rechtzeitig" : "☑️ verspätet";
    } else if ((t.moved || 0) >= 3) status = "⚠️ zerlegen, terminieren oder streichen";
    else if (t.due && t.due < today) status = "🔴 überfällig";
    else status = "offen";
    const subDone = (t.subs || []).filter(x => x.d), subxp = subDone.length * (T.sub ?? 5);
    return { ...t, xp, status, subxp, subDone: subDone.map(x => x.d) };
  });
  const subXPin = f => tasks.reduce((s, t) => s + t.subDone.filter(f).length * (T.sub ?? 5), 0);

  // Ausgaben
  const spend = D.spend.map(s => ({ ...s, cost: (Number(s.amt) || 0) * (D.spendFactors[s.cat] ?? 1) }));
  const spentOn = {};
  spend.forEach(s => { if (!ALLTAG.includes(s.cat)) spentOn[s.d] = (spentOn[s.d] || 0) + (Number(s.amt) || 0); });

  // Tage (ab Startdatum bis heute)
  const jok = new Set(D.jokers);
  const days = [], alle = []; for (let d = S.start; d <= today; d = addDays(d, 1)) alle.push(d);
  const KB = kombos(byDay, tasks, alle);
  let p = { sk: 0, sm: 0, sp: 0, sb: 0 };
  for (let d = S.start; d <= today; d = addDays(d, 1)) {
    const mund = has(d, "Mundart") ? 1 : 0, kons = (spentOn[d] || 0) === 0 ? 1 : 0, plan = has(d, "Planung") ? 1 : 0, j = jok.has(d);
    const sport = has(d, "Training") ? 1 : 0, dehn = has(d, "Dehnen") ? 1 : 0, bew = sport + dehn > 0 ? 1 : 0, kombi = sport + dehn === 2 ? 1 : 0;
    const sk = kons ? p.sk + 1 : 0;
    const sm = mund ? p.sm + 1 : (j ? p.sm : 0);
    const sp = plan ? p.sp + 1 : (j ? p.sp : 0);
    const sb = bew ? p.sb + 1 : (j ? p.sb : 0);
    const g = (sk > 0 && sk % 7 === 0 ? S.streakGold.konsum : 0) + (sm > 0 && sm % 7 === 0 && mund ? S.streakGold.mundart : 0)
      + (sp > 0 && sp % 7 === 0 && plan ? S.streakGold.planung : 0) + (sb > 0 && sb % 7 === 0 && bew ? S.streakGold.bewegung : 0);
    days.push({ d, mund, kons, plan, j, sk, sm, sp, sb, g, sport, dehn, bew, kombi, kxp: KB[d].xp, kt: KB[d] });
    p = { sk, sm, sp, sb };
  }
  const dayOf = Object.fromEntries(days.map(x => [x.d, x]));

  // Wochen
  const weeks = [];
  for (let a = S.start; a <= today; a = addDays(a, 7)) {
    const b = addDays(a, 6);
    const inW = d => d >= a && d <= b;
    const cnt = type => log.filter(r => r.type === type && inW(r.d)).reduce((s, r) => s + r.qty, 0);
    const c = { Training: cnt("Training"), Lernblock: cnt("Lernblock"), Vortrag: cnt("Vortrag"), Planung: cnt("Planung") };
    // Ab dynFrom passen sich die Ziele an den Schnitt der letzten 4 Wochen an (+10 %, zwischen Mini und Maximum)
    let goals = { ...S.goals }, dyn = false;
    if (a >= S.dynFrom && weeks.length) {
      const prev = weeks.slice(-4); dyn = true;
      goals = Object.fromEntries(Object.keys(S.goals).map(k => [k, Math.min(S.goalMax[k] ?? 99, Math.max(S.goalMin[k] ?? 1, Math.round(prev.reduce((s, w) => s + w[k], 0) / prev.length * 1.1)))]));
    }
    const met = Object.keys(goals).filter(k => c[k] >= goals[k]).length;
    const xp = log.filter(r => inW(r.d)).reduce((s, r) => s + r.xp, 0) + tasks.filter(t => t.done && inW(t.done)).reduce((s, t) => s + t.xp, 0) + subXPin(inW) + days.filter(x => inW(x.d)).reduce((s, x) => s + x.kxp, 0);
    const boss = met === 4 ? "✅" : (b < today ? "❌" : "⏳");
    weeks.push({ a, b, ...c, goals, dyn, met, gold: met / 4 * S.baseGold, xp, boss });
  }

  // Charakter
  const kombiXP = days.reduce((s, x) => s + x.kxp, 0), taskXP = tasks.reduce((s, t) => s + t.xp + t.subxp, 0);
  const totalXP = log.reduce((s, r) => s + r.xp, 0) + kombiXP + taskXP;
  const L = Math.floor((1 + Math.sqrt(1 + 0.08 * totalXP)) / 2);
  const title = RANKS[Math.min(5, Math.floor(L / 10))]; // v114: Der Rang ersetzt die fünf Level-Titel (Novize bis Legende)
  const cur = totalXP - 50 * L * (L - 1), need = 100 * L;
  const skillXP = k => log.filter(r => r.skill === k).reduce((s, r) => s + r.xp, 0) + days.reduce((s, x) => s + (x.kt.teil[k] || 0), 0) + (k === "Disziplin" ? taskXP : 0);
  const skillRow = k => { const x = skillXP(k), l = Math.floor((1 + Math.sqrt(1 + 0.16 * x)) / 2); return [k, String(Math.round(x)), String(l), bar10((x - 25 * l * (l - 1)) / (50 * l))]; };

  // Gold im Monat
  // Gold eines Monats (ym = "2026-12"). Käufe aus dem Gold-Konto (Wunschliste, s.konto) zählen nicht ins Monatsbudget.
  const goldOf = ym => {
    const inM = d => d && d.slice(0, 7) === ym;
    const gBase = weeks.filter(w => inM(w.a)).reduce((s, w) => s + w.gold, 0);
    const gAct = log.filter(r => inM(r.d)).reduce((s, r) => s + r.gold, 0);
    const gStreak = days.filter(x => inM(x.d)).reduce((s, x) => s + x.g, 0);
    const gChest = D.chests.filter(c => inM(c.d)).reduce((s, c) => s + ((D.chestList.find(x => x.name === c.reward) || {}).gold || 0), 0)
      + D.boxes.filter(b => inM(b.d)).reduce((s, b) => s + (Number(b.gold) || 0), 0);
    return { gBase, gAct, gStreak, gChest, earned: Math.min(S.cap, gBase + gAct + gStreak + gChest), spent: spend.filter(s => inM(s.d) && !s.konto).reduce((s, x) => s + x.cost, 0) };
  };
  const { gBase, gAct, gStreak, gChest, earned, spent } = goldOf(today.slice(0, 7));
  // Gold-Konto: Restgold aller Monate ab kontoStart sammelt sich an, minus Käufe aus dem Konto
  let konto = 0;
  for (let ym = S.kontoStart; ym <= today.slice(0, 7); ym = (([y, m]) => m === 12 ? `${y + 1}-01` : `${y}-${String(m + 1).padStart(2, "0")}`)(ym.split("-").map(Number))) { const g = goldOf(ym); konto += g.earned - g.spent; }
  konto -= spend.filter(s => s.konto).reduce((s, x) => s + x.cost, 0);
  // Übertrag (Finanz-Chat 19.12., Test ab carryStart): Überziehung eines Monats wird in die Folgemonate übertragen,
  // pro Monat höchstens carryMax × cap, der Rest verteilt sich auf die Monate danach. Das Gold-Konto bleibt unberührt (sonst doppelt gezählt).
  // Serie „Monate im Budget“: abgeschlossene Monate in Folge, in denen die eigenen Ausgaben im verdienten Gold blieben (ohne Übertrag).
  const nextYm = ym => (([y, m]) => m === 12 ? `${y + 1}-01` : `${y}-${String(m + 1).padStart(2, "0")}`)(ym.split("-").map(Number));
  const curYm = today.slice(0, 7), carryOn = curYm >= S.carryStart, perMonth = (S.carryMax ?? 0.5) * S.cap;
  let debt = 0, budgetSerie = 0, carryIn = 0;
  for (let ym = S.carryStart; ym < curYm; ym = nextYm(ym)) {
    const g = goldOf(ym), cin = Math.min(debt, perMonth); debt -= cin;
    const rest = g.earned - g.spent - cin; if (rest < 0) debt += -rest;
    budgetSerie = g.earned - g.spent >= 0 ? budgetSerie + 1 : 0;
  }
  if (carryOn) { carryIn = Math.min(debt, perMonth); debt -= carryIn; }
  const restGold = earned - spent - carryIn;

  // Streaks
  const td = dayOf[today] || {}, yd = dayOf[addDays(today, -1)] || {};
  const curOr = k => (td[k] > 0 ? td[k] : (yd[k] || 0));
  const mx = k => days.reduce((m, x) => Math.max(m, x[k]), 0);

  // Abzeichen
  const typeSum = {};
  log.forEach(r => { typeSum[r.type] = (typeSum[r.type] || 0) + r.qty; });
  const m = {
    logRows: log.length, type: new Proxy(typeSum, { get: (o, k) => o[k] || 0 }),
    frogsDone: tasks.filter(t => t.frog && t.status.startsWith("✅")).length, maxKonsum: mx("sk"),
    bossWon: weeks.filter(w => w.boss === "✅").length, level: L, kombiDays: days.reduce((s, x) => s + x.kombi, 0),
    tasksDone: tasks.filter(t => t.status.startsWith("✅")).length, maxBew: mx("sb"), srbai: D.srbai
  };
  const badges = BADGES.map(([name, cond, f, goal]) => { const v = f(m); return { name, cond, v, goal, ok: v >= goal }; });
  const badgeOk = badges.filter(b => b.ok).length;
  const chestsAvail = (L - 1) + badgeOk - D.chests.length;
  const boxEarned = (L - 1) + badgeOk + m.bossWon;

  const open = tasks.filter(t => !t.done);
  const ch = [
    ["⚔️ Charakterbogen"],
    ["Identität: Ich bin jemand, der …", D.identity],
    ["Gesamtlevel", String(L), title],
    ["Gesamt-XP", String(Math.round(totalXP))],
    ["Bis zum nächsten Level", bar10(cur / need), `${Math.round(cur)} / ${need} XP`],
    [], ["🌳 Skillbäume"], ["Skill", "XP", "Level", "Fortschritt"],
    skillRow("Körper"), skillRow("Geist"), skillRow("Auftreten"), skillRow("Disziplin"),
    [], ["💰 Gold (Konsumbudget)"], ["Monat (änderbar)", today.slice(5, 7) + "." + today.slice(0, 4)],
    ["Basis-Gold aus Wochenzielen", eur(gBase)], ["Bonus aus Aktionen", eur(gAct)], ["Bonus aus Streaks", eur(gStreak)], ["Bonus aus Truhen", eur(gChest)],
    ["Verdient (max. Obergrenze)", eur(earned)], ["Ausgegeben", eur(spent)], ["Restgold", eur(restGold), restGold < 0 ? (carryOn ? "⚠️ Über Budget: geht in den nächsten Monat" : "⚠️ Über Budget") : "✅ Im Rahmen"], ["Gold-Konto", eur(konto)],
    ...(carryOn ? [["Übertrag aus Vormonaten", carryIn ? eur(-carryIn) : eur(0)], ["Noch offener Übertrag", eur(debt)], ["Serie: Monate im Budget", String(budgetSerie)]] : []),
    [], ["🔥 Streaks"], ["", "Aktuell", "Rekord"],
    ["Konsumfrei", String(td.sk || 0), String(mx("sk"))],
    ["Mundart", String(curOr("sm")), String(mx("sm"))],
    ["Tagesplanung", String(curOr("sp")), String(mx("sp"))],
    ["Bewegung (Sport oder Dehnen)", String(curOr("sb")), String(mx("sb"))],
    ["Joker genutzt diesen Monat", `${days.filter(x => x.j && inMonth(x.d)).length} / ${S.jokerPerMonth + (D.relics || []).filter(x => x.id === "joker").length + (D.buys || []).filter(b => b.id === "joker" && inMonth(b.d)).length}`],
    ["🏆 Erfolge & Truhen"],
    ["Abzeichen freigeschaltet", `${badgeOk} / ${badges.length}`],
    ["Bosskämpfe bestanden", String(m.bossWon)],
    ["Truhen verfügbar", String(chestsAvail)],
    [], ["📋 Aufgaben"],
    ["Offen", String(open.length)],
    ["Überfällig", String(tasks.filter(t => t.status.startsWith("🔴")).length)],
    ["3x verschoben (entscheiden!)", String(tasks.filter(t => t.status.startsWith("⚠️")).length)],
    ["Kombi-Tage (Sport + Dehnen)", String(m.kombiDays)]
  ];

  const wo = [["Montag", "Sonntag", "Trainings", "Lernblöcke", "Vortrags-übungen", "Tages-planungen", "Ziele erfüllt (von 4)", "Basis-Gold (€)", "XP der Woche", "Bosskampf"],
    ...weeks.map(w => [deOf(w.a), deOf(w.b), fmt(w.Training), fmt(w.Lernblock), fmt(w.Vortrag), fmt(w.Planung), String(w.met), fmt(w.gold), fmt(w.xp), w.boss])];

  const heRows = open.filter(t => t.due && t.due <= today)
    .sort((a, b) => a.due < b.due ? -1 : a.due > b.due ? 1 : (b.frog - a.frog))
    .map(t => [t.due < today ? "Überfällig" : "Heute", t.t, deOf(t.due), t.frog ? "x" : "", t.moved ? String(t.moved) : "", t.status]);
  const he = [["Wann", "Aufgabe", "Frist", "Frosch", "Verschoben", "Status"], ...heRows];

  const lo = log.map(r => [deOf(r.d), r.a, fmt(r.qty), r.note || "", r.skill, fmt(r.xp)]);
  const ta = days.map(x => { const r = new Array(15).fill(""); r[0] = deOf(x.d); r[14] = fmt(x.kxp); return r; });
  const au = tasks.map(t => [t.t, deOf(t.due), t.frog ? "x" : "", String(t.moved || ""), deOf(t.done), fmt(t.xp), t.status]);

  return { ch, wo, he, lo, ta, au, extra: { konto, carryIn, carryLeft: debt, budgetSerie, carryOn, log, tasks, spend, days, weeks, badges, chestsAvail, boxEarned, bossWon: m.bossWon, totalXP, level: L, today, taskSub: T.sub ?? 5, coctage: Object.keys((D.coc || {}).tage || {}), ligaAus: Object.keys((D.ui || {}).ligaAus || {}) } };
}

// Punkte eines Zeitraums [von, bis) für Rathaus, Gebäude und Chronik. extra = compute(...).extra
// Gleiche Zeiträume werden je Berechnung mehrfach gebraucht (Saison, Gebäude, Shop), deshalb einmal rechnen und merken
const ZC = new WeakMap();
export function zeitraum(extra, von = "", bis = "9999") { let m = ZC.get(extra); if (!m) ZC.set(extra, m = {}); const k = von + "|" + bis; return m[k] || (m[k] = zeitraumNeu(extra, von, bis)); }
function zeitraumNeu(extra, von, bis) {
  const inR = d => !!d && d >= von && d < bis, sums = {}, skill = {}, sub = (extra.taskSub ?? 5);
  let xp = 0; const plus = (k, x) => { xp += x; skill[k] = (skill[k] || 0) + x; };
  extra.log.forEach(r => { if (!inR(r.d)) return; sums[r.a] = (sums[r.a] || 0) + r.qty; plus(r.skill, r.xp); });
  extra.tasks.forEach(t => { if (t.done && inR(t.done)) plus("Disziplin", t.xp); (t.subDone || []).forEach(d => { if (inR(d)) plus("Disziplin", sub); }); });
  let lauf = 0, konsum = 0;
  extra.days.forEach(x => { if (!inR(x.d)) return; Object.entries((x.kt || {teil: {"Körper": x.kxp}}).teil).forEach(([k, n]) => plus(k, n)); if (x.d === extra.today) return; /* der laufende Tag zählt erst, wenn er vorbei ist */ lauf = x.kons ? lauf + 1 : 0; konsum = Math.max(konsum, lauf); });
  return { xp, sums, skill, konsum };
}
