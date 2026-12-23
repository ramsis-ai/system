// Stand der Gebäude: eigene Level, Zeitalter, Meistersterne, Chronik. Reine Rechnung ohne DOM (Konzept vom 23.12.2026).
// Grundlage ist immer ein Zeitraum: ab 01.01. zählen nur Punkte der Saison. Das eigene Level (raw) läuft weiter, die Stufe (lvl) ist durchs Rathaus begrenzt.
import { zeitraum } from "./engine.js?v=93";

const triLvl = p => Math.floor((Math.sqrt(8 * Math.max(0, p) + 1) - 1) / 2) + 1, tri = n => n * (n + 1) / 2;
const skillLvl = x => Math.floor((1 + Math.sqrt(1 + .16 * Math.max(0, x))) / 2), skillXp = l => 25 * l * (l - 1);
export const townLvl = xp => Math.max(1, Math.floor((1 + Math.sqrt(1 + .08 * Math.max(0, xp))) / 2));
export const townXp = L => 50 * L * (L - 1);
const zahl = v => String(Math.round(v * 10) / 10).replace(".", ",");

export const BUILD = [
  {id:"bib", ij:[1,0], name:"Bibliothek", area:"Geist und Lernen", skill:"Geist", how:"Lernblöcke, Probefragen, Schritte fürs Auslandssemester"},
  {id:"kino", ij:[2,0], name:"Kino", area:"Filme (Anbau Bibliothek)", lock:"Kommt mit deiner Watchlist"},
  {id:"radio", ij:[0,2], name:"Radio", area:"Podcasts (Anbau Bibliothek)", lock:"Trag deinen ersten Podcast ein", unlock:c=>c("Podcast")>0, pts:c=>c("Podcast")/3, how:"Podcasts gehört (3 = 1 Punkt)"},
  {id:"rathaus", ij:[0,0], name:"Rathaus", area:"Gesamtlevel", how:"Jede Aktion mit XP. Begrenzt die Stufe aller Gebäude."},
  {id:"oper", ij:[0,1], name:"Oper", area:"Auftreten", skill:"Auftreten", how:"Vortrag üben, Referate halten, Position vertreten"},
  {id:"halle", ij:[2,1], name:"Trainingshalle", area:"Kraft", pts:c=>c("Krafttraining")+0.5*c("Dehnen")+0.5*c("Beckenboden"), how:"Krafttraining, Dehnen, Beckenboden"},
  {id:"arena", ij:[3,1], name:"Arena", area:"Sport und Ausdauer", pts:c=>c("Ausdauertraining")+c("Treppe")/20, how:"Ausdauertraining, Uni-Sport, Treppe statt Lift (20 = 1 Punkt)"},
  {id:"dojo", ij:[1,2], name:"Dojo", area:"Disziplin", skill:"Disziplin", how:"Tagesplanung, pünktlich sein, Impulse widerstehen, Rückblick"},
  {id:"schatz", ij:[1,1], name:"Schatzkammer", area:"Gold und Konsum", pts:(c,z)=>z.konsum, how:"Dein Rekord an konsumfreien Tagen in dieser Saison"},
  {id:"farm", ij:[0,3], name:"Farm", area:"Ernährung", pts:c=>c("Ernährungsgewohnheit"), how:"Jeder Tag mit gehaltener Ernährungsgewohnheit"},
  {id:"brunnen", ij:[2,2], name:"Brunnen", area:"Gesundheit (CSS)", lock:"Kommt mit deinen CSS-Punkten"},
  {id:"bank", ij:[3,0], name:"Bank", area:"Echtgeld", lock:"Kommt mit dem Echtgeld-Tracking"}
];

// Alle Gebäude für einen Zeitraum [von, bis). Freigeschaltet bleibt freigeschaltet (ganzes Log bis „bis“), nur die Punkte beginnen neu.
export function gebaeude(extra, von = "", bis = "9999"){
  const z = zeitraum(extra, von, bis), summe = q => pre => Object.keys(q).filter(k => k.startsWith(pre)).reduce((s, k) => s + q[k], 0);
  const c = summe(z.sums), immer = summe(von ? zeitraum(extra, "", bis).sums : z.sums), town = townLvl(z.xp);
  return BUILD.map(b => {
    if (b.lock && !(b.unlock && b.unlock(immer))) return {...b, lvl: 0, raw: 0, pct: 0};
    if (b.lock) b = {...b, lock: undefined};
    let raw, lo, hi, x, wort;
    if (b.id === "rathaus") { x = z.xp; raw = town; lo = townXp(raw); hi = townXp(raw + 1); wort = "XP"; }
    else if (b.skill) { x = z.skill[b.skill] || 0; raw = skillLvl(x); lo = skillXp(raw); hi = skillXp(raw + 1); wort = "XP"; }
    else { x = b.pts(c, z); raw = triLvl(x); lo = tri(raw - 1); hi = tri(raw); wort = b.id === "schatz" ? "Tage" : "Punkte"; }
    return {...b, lvl: Math.min(raw, town), raw, pct: (x - lo) / (hi - lo) * 100, next: `noch ${zahl(hi - x)} ${zahl(hi - x) === "1" ? {Tage: "Tag", Punkte: "Punkt"}[wort] || wort : wort} bis Level ${raw + 1}`};
  });
}

// ---------- Meistersterne: 1 Stern je 2 eigene Level, auch über dem Rathaus, höchstens 15 (5 Farben mal 3) ----------
export const FARBEN = [
  {n: "Bronze", c: "#d68046", h: "#ffc48c", e: 10}, {n: "Silber", c: "#b0c0d6", h: "#ffffff", e: 20}, {n: "Gold", c: "#ffb820", h: "#fff0aa", e: 30},
  {n: "Diamant", c: "#3cd6ff", h: "#dcfcff", e: 40}, {n: "Legende", c: "#ff5a8a", h: "#ffdc78", e: 50}
];
export const STERNLOS = new Set(["kino", "festung"]);
export const sterneVon = raw => Math.max(0, Math.min(15, Math.floor(raw / 2)));
export const farbeVon = n => n ? Math.floor((n - 1) / 3) : -1;
export const sternName = n => n ? `${FARBEN[farbeVon(n)].n} ${(n - 1) % 3 + 1}` : "";
export const sternEssenz = n => FARBEN[farbeVon(n)].e; // Essenz je Stern, einmal je Saison
// Farbe von Schein, Rand und Kreis: Was der neue Stern noch nicht ersetzt hat, behält die alte Farbe (-1 = noch nichts)
export const sternTeile = n => { const f = farbeVon(n), k = (n - 1) % 3; return n ? {schein: f, rand: k > 0 ? f : f - 1, kreis: k > 1 ? f : f - 1} : null; };

// ---------- Umland: zieht nach, sobald mindestens die Hälfte der freigeschalteten Gebäude so weit ist ----------
export function umlandZiel(zeiten){ let a = 0; while (zeiten.length && zeiten.filter(z => z > a).length * 2 >= zeiten.length) a++; return a; }

// ---------- Chronik: eine Seite je Jahr, aus dem Log gerechnet ----------
export const JAHR0 = 2026; // Prolog
export function seite(extra, jahr, bilder){ // bilder = so viele Stufen hatten damals ein eigenes Aussehen
  const von = jahr === JAHR0 ? "" : jahr + "-01-01", bis = (jahr + 1) + "-01-01", g = {};
  gebaeude(extra, von, bis).forEach(b => { if (!b.lock) g[b.id] = [b.lvl, b.raw]; });
  return {xp: Math.round(zeitraum(extra, von, bis).xp), mb: bilder, g};
}
// Rekord eines Gebäudes aus den abgeschlossenen Jahren vor „jahr“. Der Prolog ist nur Erinnerung und zählt nicht.
export function rekord(chronik, id, jahr){
  let r = null; Object.keys(chronik || {}).forEach(j => { const x = (chronik[j].g || {})[id]; if (+j > JAHR0 && +j < jahr && x && (!r || x[1] > r.raw)) r = {jahr: +j, raw: x[1]}; }); return r;
}
// Beste je erreichte Sternfarbe (abgeschlossene Jahre, auch der Prolog): weht als Wimpel am Gebäude
export function wimpel(chronik, id, jahr, jetzt){
  let n = 0; Object.keys(chronik || {}).forEach(j => { const x = (chronik[j].g || {})[id]; if (+j < jahr && x) n = Math.max(n, sterneVon(x[1])); });
  return n ? farbeVon(Math.max(n, jetzt || 0)) : -1;
}
