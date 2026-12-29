// v117 (Ramsis 29.12.2026): Töne. Kurze Klänge aus snd/*.mp3, erzeugt mit Higgsfield (Modell mirelo_text_to_sfx_2, je 2 Sekunden, zugeschnitten und in der Lautstärke angeglichen).
// Ein Schalter für alles: localStorage sys_ton, Vorgabe aus. Derselbe Schalter gilt für die Klänge im Ausbau-Fenster (aufstieg.js).
// Gespielt wird über einen AudioContext: Er wird beim ersten Antippen geweckt, danach dürfen Töne auch ohne Antippen folgen (Feiern nacheinander).
// Auf dem iPhone schweigt er mit dem Stumm-Schalter des Geräts.
const NAMEN = ["eintrag", "haken", "level", "beute", "truhe", "treffer", "sieg", "gong", "abend"];
// Fallen zwei Töne zusammen, gewinnt der wichtigere: Ein Level-Aufstieg übertönt den Eintrag, der ihn ausgelöst hat
const RANG = {eintrag: 0, haken: 1, treffer: 1, gong: 1, abend: 1, beute: 2, truhe: 2, level: 3, sieg: 3}, NAH = .4, LAUT = .55;
const puffer = {}, hoerer = [];
let ac = null, an = false, laedt = null, letzt = null;
try { an = localStorage.getItem("sys_ton") === "1"; } catch (e) {}
// Für Tests: was zuletzt gespielt wurde
export const gespielt = [];
const ctx = () => ac || (ac = new (window.AudioContext || window.webkitAudioContext)());
const wecke = () => { if (an && ac && ac.state !== "running") ac.resume().catch(() => {}); };
function lade(){
  return laedt || (laedt = Promise.all(NAMEN.map(n => fetch(`snd/${n}.mp3`).then(r => r.arrayBuffer()).then(b => new Promise((ok, no) => ctx().decodeAudioData(b, ok, no))).then(b => { puffer[n] = b; }).catch(() => {}))));
}
export const tonAn = () => an;
// f(an) wird bei jedem Umschalten gerufen
export const tonHoert = f => { hoerer.push(f); };
export function tonSchalte(v){
  an = !!v; try { localStorage.setItem("sys_ton", an ? "1" : "0"); } catch (e) {}
  if (an) { try { ctx().resume().catch(() => {}); } catch (e) {} lade().then(() => ton("eintrag")); }
  hoerer.forEach(f => { try { f(an); } catch (e) {} });
}
export function ton(n){
  if (!an || !(n in RANG)) return;
  try {
    const jetzt = performance.now() / 1000;
    if (letzt && jetzt - letzt.t < NAH) { if (RANG[n] <= RANG[letzt.n]) return; try { letzt.q && letzt.q.stop(); } catch (e) {} }
    const mich = letzt = {t: jetzt, n, q: null}; gespielt.push(n); if (gespielt.length > 30) gespielt.shift();
    if (!puffer[n]) { lade(); return; }
    const c = ctx(), spiel = () => { if (letzt !== mich) return; const q = c.createBufferSource(), g = c.createGain(); q.buffer = puffer[n]; g.gain.value = LAUT; q.connect(g).connect(c.destination); q.start(); mich.q = q; };
    // Schläft der AudioContext noch (vor dem ersten Antippen oder nach einer Pause der App), wird er geweckt. Der Ton folgt nur, wenn das sofort klappt, sonst käme er verspätet
    if (c.state === "running") spiel(); else c.resume().then(() => { if (performance.now() / 1000 - mich.t < .5) spiel(); }).catch(() => {});
  } catch (e) {}
}
// Für Tests: welche Dateien geladen und entschlüsselt sind
export const geladen = () => Object.keys(puffer);
if (an) lade();
// Die Rechentests laden dieses Modul ohne Browser (über alltag.js), deshalb die Abfrage
if (typeof addEventListener === "function") ["pointerdown", "keydown", "touchend"].forEach(e => addEventListener(e, wecke, {passive: true}));
