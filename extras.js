// Dorf-Extras und Vollmond-Event (v106), reiner Rechen- und Textteil. Alles kommt aus Events und von Bossen, nichts davon gibt es im Shop (Ramsis 26.12.2026).
// D.inv.extras = ["s:mondlampen", "k:gold", "b:runa"], D.dorf = {s: {Gebäude: Schmuck}, k: {Gebäude: Skin}, w: {Tier-Id: Gebäude}}
import { addDays } from "./engine.js?v=120";
import { ATTR, punkte } from "./werte.js?v=120";

export const SCHMUCK = [ // Reihenfolge = Reihenfolge beim Vollmond, hinten wird es seltener; b = Breite im Dorf, r = Seltenheit
  {id: "mondlampen", n: "Mondlampen", b: 126, r: "rare"},
  {id: "wegweiser", n: "Wegweiser", b: 92, r: "common"},
  {id: "kristalle", n: "Kristallgarten", b: 92, r: "epic"},
  {id: "feuerschale", n: "Feuerschale", b: 92, r: "common"},
  {id: "runenstein", n: "Runenstein", b: 96, r: "epic"},
  {id: "rosenbogen", n: "Rosenbogen", b: 108, r: "epic"},
  {id: "spieltisch", n: "Spieltisch", b: 104, r: "legendary"},
  {id: "duftbrunnen", n: "Duftbrunnen", b: 100, r: "legendary"},
  {id: "wasserfall", n: "Kleiner Wasserfall", b: 104, r: "mythic"},
  {id: "drachenstatue", n: "Drachenstatue", b: 112, r: "divine"},
  {id: "lichterkette", n: "Lichterkette", b: 134, r: "rare", von: "Jahreswende"},
  {id: "schneemann", n: "Schneemann", b: 92, r: "rare", von: "Winterfest"}
];
// Farbverlauf je Skin: dunkel, mittel, hell. m = wie viel vom Original bleibt
export const HAUSSKIN = [
  {id: "kirsche", n: "Kirschblüte", v: ["#3a0c24", "#e87aa0", "#fff2f6"], m: .36, r: "rare"}, {id: "jade", n: "Jadeglanz", v: ["#04201a", "#2aa878", "#dcffe8"], m: .32, r: "rare"}, {id: "frost", n: "Frostkleid", v: ["#0a1a3a", "#5aa8e0", "#f4fcff"], m: .32, r: "epic"},
  {id: "schatten", n: "Schattengewand", v: ["#08040f", "#4a2c8a", "#c8b0ff"], m: .28, r: "legendary"}, {id: "glut", n: "Glutmantel", v: ["#180402", "#c8401a", "#ffd890"], m: .28, r: "mythic"}, {id: "gold", n: "Goldglanz", v: ["#2a1402", "#c8892a", "#fff2b8"], m: .30, r: "divine"},
  {id: "sonne", n: "Sonnenglut", v: ["#3a1402", "#ff8a2a", "#fff0b0"], m: .34, r: "legendary", von: "Sommer-Event"}, {id: "laub", n: "Herbstlaub", v: ["#2a0e02", "#c8641a", "#ffd9a0"], m: .36, r: "epic", von: "Herbst-Event"}
];
export const BEWOHNER = [ // f = Figur (geher_0 bis 3)
  {id: "tilda", n: "Tilda", r: "Schreiberin im Rathaus", start: 1, s: "common", f: 0}, {id: "bram", n: "Bram", r: "Trainer der Trainingshalle", start: 1, s: "common", f: 2}, {id: "runa", n: "Runa", r: "Hüterin der Bibliothek", s: "rare", f: 1}, {id: "senn", n: "Senn", r: "Meister im Dojo", s: "rare", f: 3},
  {id: "juno", n: "Juno", r: "Köchin auf der Farm", s: "epic", f: 1}, {id: "elio", n: "Elio", r: "Redner der Oper", s: "epic", f: 3}, {id: "marla", n: "Marla", r: "Händlerin vor der Bank", s: "legendary", f: 0}, {id: "koda", n: "Koda", r: "Nachtwächter", s: "legendary", f: 2},
  {id: "sora", n: "Sora", r: "Sternendeuterin", s: "mythic", f: 1}, {id: "aurel", n: "Aurel", r: "Hüter der Zeit", s: "divine", f: 0}
];
const POOL = {s: SCHMUCK, k: HAUSSKIN, b: BEWOHNER};
export const extraVon = x => { const [a, id] = String(x).split(":"), o = (POOL[a] || []).find(y => y.id === id); return o ? {...o, art: a, key: x, selt: a === "b" ? o.s : o.r} : null; };
export const ARTN = {s: "Schmuck", k: "Gebäude-Skin", b: "Bewohner"};
export const hatExtra = (inv, key) => inv.extras.includes(key) || !!(extraVon(key) || {}).start;
export const naechstes = (inv, art) => { const o = POOL[art].find(x => !x.von && !x.start && !inv.extras.includes(`${art}:${x.id}`)); return o ? `${art}:${o.id}` : ""; };

// Wo ein Tier wohnt, wenn Ramsis nichts anderes wählt: an dem Gebäude, dessen Taten es stärken
const HEIM = {echse: "arena", drachenkind: "rathaus", baer: "halle", eule: "bib", dampfross: "arena", krabbe: "brunnen", flug: "arena", drohne: "radio", panther: "dojo", welpe: "dojo", blutross: "halle", fledermaus: "schatz", knochen: "oper", knochenkatze: "brunnen", skorpion: "dojo", phoenix: "rathaus", tiger: "halle", yeti: "farm", geist: "oper", koloss: "festung", adler: "bib", wolf: "bib", feuerdrache: "halle", ross: "bib", fuchs: "radio", eisdrache: "arena"};
export const heim = (t, dorf) => (dorf.w || {})[t.id] ?? (HEIM[t.b] || "rathaus");

// ---------- Vollmond: Zeitpunkt nach Meeus, auf wenige Minuten genau ----------
function vollmondUTC(k){
  const T = k / 1236.85, r = Math.PI / 180, M = (2.5534 + 29.1053567 * k) * r, N = (201.5643 + 385.81693528 * k + .0107582 * T * T) * r, F = (160.7108 + 390.67050284 * k) * r, O = (124.7746 - 1.56375588 * k) * r, E = 1 - .002516 * T, s = Math.sin;
  const jd = 2451550.09766 + 29.530588861 * k + .00015437 * T * T - .40614 * s(N) + .17302 * E * s(M) + .01614 * s(2 * N) + .01043 * s(2 * F) + .00734 * E * s(N - M) - .00515 * E * s(N + M) + .00209 * E * E * s(2 * M) - .00111 * s(N - 2 * F) - .00057 * s(N + 2 * F) + .00056 * E * s(2 * N + M) - .00042 * s(3 * N) + .00042 * E * s(M + 2 * F) + .00038 * E * s(M - 2 * F) - .00024 * E * s(2 * N - M) - .00017 * s(O);
  return new Date((jd - 2440587.5) * 864e5 - 70000);
}
const lokal = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
export function vollmonde(ab, n = 3){ // die nächsten n Vollmonde, deren Event am Tag ab noch nicht vorbei ist
  const L = []; let k = Math.floor((Date.parse(ab) / 864e5 + 2440587.5 - 2451550.1) / 29.530588861) - 1.5;
  while (L.length < n) { const z = vollmondUTC(k), d = lokal(z); if (addDays(d, 1) >= ab) L.push({voll: d, uhr: z, von: addDays(d, -1), bis: addDays(d, 1), key: d}); k++; }
  return L;
}
export const MOND0 = "2027-01-01"; // erstes Event: Vollmond im Januar 2027
export const MSTUFEN = [3, 8, 13, 18, 23], MBOSS = 5;
// Der Bereich, der in den 4 Wochen vor dem Event am wenigsten bekommen hat
export function schwach(extra, von){ const P = punkte(extra).filter(x => x.d < von && x.d >= addDays(von, -28)), s = id => P.reduce((a, x) => a + (x.id === id ? x.p : 0), 0); return [...ATTR].sort((a, b) => s(a.id) - s(b.id))[0]; }
// Mondlicht: 1 je Tagesquest, 2 je Training, 2 je Tat im schwächsten Bereich (höchstens 3 davon am Tag)
export function mondlicht(ev, extra, quests){
  const S = schwach(extra, ev.von), Z = {quest: 0, train: 0, schwach: 0}; let treffer = 0;
  const E = extra.log.filter(r => r.d >= ev.von && r.d <= ev.bis);
  for (let d = ev.von; d <= ev.bis && d <= extra.today; d = addDays(d, 1)) {
    const L = E.filter(r => r.d === d), t = Math.min(3, L.filter(r => S.f(r)).reduce((s, r) => s + Math.min(3, r.qty || 1), 0));
    Z.quest += quests(d); Z.train += 2 * Math.min(2, L.filter(r => r.type === "Training").length); Z.schwach += 2 * t; treffer += t;
  }
  const n = Z.quest + Z.train + Z.schwach; return {n, Z, S, st: MSTUFEN.filter(m => n >= m).length, treffer, tot: treffer >= MBOSS};
}
// Belohnungen je Stufe. nr = wievielter Vollmond (0 = Januar 2027). inv entscheidet, was noch fehlt
const MFARBE = ["Umhang: Mondsilber", "Aura: Mondlicht", "Waffe: Mondklinge", "Umhang: Nachtblau", "Aura: Sternenstaub", "Waffe: Sternenstahl"];
export function mondLohn(stufe, nr, inv){
  if (stufe === 1) return {essenz: 40};
  if (stufe === 2) { const x = naechstes(inv, "s"); return x ? {extra: x} : {essenz: 80}; }
  if (stufe === 3) return {box: 1};
  if (stufe === 4) { const x = naechstes(inv, nr % 2 ? "k" : "b") || naechstes(inv, nr % 2 ? "b" : "k"); return x ? {extra: x} : {essenz: 120}; }
  if (nr === 0) return {tier: "e_geist"};
  const f = MFARBE.find(x => !inv.skins.includes(x)); return f ? {skin: f, seelen: 1} : {seelen: 3};
}
export const lohnText = (l, tn = x => x) => [l.essenz ? `${l.essenz} Essenz` : "", l.extra ? `${ARTN[l.extra[0]]}: ${extraVon(l.extra).n}` : "", l.box ? `${l.box} Lootbox` : "", l.tier ? tn(l.tier) : "", l.skin || "", l.titel ? `Titel „${l.titel}“` : "", l.seelen ? `${l.seelen} Seelenstein${l.seelen > 1 ? "e" : ""}` : ""].filter(Boolean).join(", ");

// ---------- Monatsboss: zwei Vorboten ab Februar 2027, Belohnung ab Januar ----------
// Die Lebenspunkte bleiben gleich, sie teilen sich nur auf: 20 % Kundschafter, 30 % Leibwache, der Rest gehört dem Boss.
export function phasen(b){ if (b.month < "2027-02" || b.hp < 4 || b.kind === "gewicht") return null; const a = Math.max(1, Math.round(b.hp * .2)), c = Math.max(1, Math.round(b.hp * .3)); return [["Kundschafter", a], ["Leibwache", c], ["", b.hp - a - c]]; }
export const VORBOTE = {essenz: 30};
// Samurai-Set: je besiegtem Monatsboss ein Teil, danach Bewohner und Skins. v120: Die Rüstung ist das vierte Teil
export const SET = ["Umhang: Samurai-Haori", "Waffe: Katana", "Aura: Kirschblüten", "Rüstung: Samurai"];
export function bossLohn(inv){
  if (!inv.pets.includes("e_boss")) return {tier: "e_boss", skin: SET.find(x => !inv.skins.includes(x)), seelen: 1};
  const s = SET.find(x => !inv.skins.includes(x)), b = naechstes(inv, "b"), k = naechstes(inv, "k"); return {...(s ? {skin: s} : {}), ...(s ? {} : b || k ? {extra: b || k} : {}), seelen: s ? 1 : 2};
}

// ---------- Was die Bewohner sagen. K = Kontext aus den echten Einträgen, jede Zeile kann wegfallen ----------
const tage = n => n === 1 ? "gestern" : `vor ${n} Tagen`;
const S = {
  tilda: K => [K.stolz && `Ich habe es in der Chronik notiert: „${K.stolz}“. Darauf darfst du stolz sein.`, K.naechst && `${K.naechst.n} wartet auf den Ausbau. Tipp auf den Pfeil, ich hole die Leute.`, !K.plan && K.uhr < 12 && "Der Tag hat noch keinen Plan. Drei Zeilen reichen mir.", K.plan && "Dein Plan für heute liegt schon auf meinem Pult. So arbeite ich gern.", K.mond <= 7 && K.mond > 0 && `Noch ${K.mond} ${K.mond === 1 ? "Tag" : "Tage"} bis zum Vollmond. Die Leute hängen schon Laternen auf.`, `Level ${K.level}. Ich weiß noch, wie hier nur ein Zelt stand.`, "Kleine Schritte füllen große Bücher. Ich muss es wissen, ich schreibe sie."],
  bram: K => [K.train === 0 && "Heute schon trainiert? Man sieht es dir an. Jetzt gut essen und schlafen.", K.train > 0 && K.train < 4 && `Letztes Training ${tage(K.train)}. Dein Körper ist wieder bereit.`, K.train >= 4 && "Die Halle steht offen. Zehn Minuten zählen auch, der Anfang ist das Schwerste.", K.konsum > 3 && `${K.konsum} Tage ohne Ausgaben? Das ist auch Training.`, `Deine Kraft liegt bei ${K.kraft}. Der nächste Punkt kommt mit der nächsten Einheit.`, "Ich zähle keine Wiederholungen. Ich zähle, wie oft du wiederkommst."],
  runa: K => [K.lernHeute > 0 && `${K.lernHeute} ${K.lernHeute === 1 ? "Lernblock" : "Lernblöcke"} heute. Die Kerzen haben sich gelohnt.`, K.lern > 2 && "Ein Buch liegt noch aufgeschlagen da. Lies nur die erste Seite, der Rest kommt oft von allein.", K.news > 3 && "Draußen ist viel passiert. Zehn Minuten Nachrichten, dann weißt du Bescheid.", "Erkläre es laut, als wäre ich neu hier. Dann merkst du, was noch fehlt.", "Leise, bitte. Die Eule denkt nach."],
  senn: K => [K.impuls > 0 && `${K.impuls} ${K.impuls === 1 ? "Impuls" : "Impulse"} abgefangen in dieser Woche. Der Schwertarm ist ruhig, weil der Kopf ruhig ist.`, K.plan === false && K.uhr >= 12 && "Auch ein halber Tag verdient einen Plan.", "Wenn der Impuls kommt, atme dreimal. Danach entscheidest du, nicht er.", "Disziplin ist kein Kampf gegen dich. Sie ist ein Versprechen an dich.", K.serie > 2 && `${K.serie} Tage in Folge geplant. So wächst eine Gewohnheit.`],
  elio: K => [K.vortrag >= 0 && K.vortrag < 7 && `Dein letzter Vortrag war ${K.vortrag ? tage(K.vortrag) : "heute"}. Die Bühne kennt dich inzwischen.`, (K.vortrag < 0 || K.vortrag >= 7) && "Die Bühne ist leer. Ein Satz laut gesprochen genügt für heute.", "Eine Pause vor dem wichtigsten Satz. Zähl bis zwei. Das Publikum lehnt sich vor.", "Lampenfieber? Das ist nur Energie, die noch keinen Platz gefunden hat.", K.mund > 5 && "Es Wort Mundart am Tag, und bald merkt es keiner mehr."],
  juno: K => [K.essen && "Du hast heute schon aufgeschrieben, was es gab. Das macht mir die Planung leicht.", !K.essen && K.uhr > 17 && "Was gab es heute? Trag es kurz ein, bevor du es vergisst.", K.wt === 0 && "Sonntag ist Kochtag. Was du heute vorbereitest, rettet dir den Mittwoch.", "Am Herd gilt: Erst schnippeln, dann anmachen. Beim Leben oft auch.", "Ich habe einen Topf Suppe aufgesetzt. Für alle, die heute fleißig waren."],
  marla: K => [K.konsum > 0 && `${K.konsum} ${K.konsum === 1 ? "Tag" : "Tage"} ohne Ausgaben. Schlecht für mein Geschäft, gut für deinen Beutel.`, K.geld && "Du hast heute in dein Haushaltsbuch geschaut. Das machen nur die Wenigsten.", !K.geld && "Schon ins Haushaltsbuch geschaut? Eine Minute, mehr braucht es nicht.", "Ein guter Händler fragt zweimal: Brauche ich es, und brauche ich es heute?", "Schlaf zwei Nächte über den Preis. Was du dann noch willst, ist es wert."],
  koda: K => [(K.uhr >= 22 || K.uhr < 5) && "Es ist spät. Ich halte Wache, du darfst schlafen.", K.schlaf && "Du hast dein Schlafziel erreicht. Dann war meine Runde ruhig.", K.uhr >= 20 && K.uhr < 22 && "Wenn die Fackeln brennen, darf das Handy ruhen.", K.mond === 0 && "Vollmond! Heute Nacht ist im Dorf etwas los.", "Tagsüber baust du. Nachts wächst es fest. So war es schon immer.", "Morgens Licht, abends Ruhe. Mehr Geheimnis steckt nicht dahinter."],
  sora: K => [K.mond === 0 ? "Heute steht er voll. Was du heute anfängst, hat gutes Licht." : `Der Mond ist in ${K.mond} ${K.mond === 1 ? "Tag" : "Tagen"} voll. Ich sehe ihn schon wachsen.`, K.schwach && `Ein Stern flackert: ${K.schwach}. Eine kleine Tat, und er leuchtet wieder.`, K.stark && `Dein hellster Stern heißt ${K.stark}. An ihm kannst du dich ausrichten, wenn es dunkel ist.`, "Ich deute keine Zukunft. Ich deute Gewohnheiten, das kommt aufs Gleiche heraus.", K.stolz && `Am Himmel steht ein kleiner Punkt, den nur wir sehen: „${K.stolz}“.`],
  aurel: K => [K.taten && `${K.taten} Taten habe ich seit Beginn gezählt. Keine einzige ist verloren gegangen.`, K.seit > 0 && `Seit ${K.seit} Tagen baust du an diesem Ort. Die Zeit arbeitet jetzt für dich.`, "Ein Jahr ist nur ein Tag, den du oft genug wiederholt hast.", "Wer heute zehn Minuten sät, erkennt sein Feld im Herbst nicht wieder.", `Level ${K.level}. Ich kannte dich schon, da stand hier eine Eins.`]
};
export const saetze = (id, K) => (S[id] ? S[id](K) : []).filter(Boolean);
// Farbfilter für Gebäude, liegt einmal in den defs des Dorfs
export const skinFilter = () => HAUSSKIN.map(s => { const c = i => s.v.map(h => (parseInt(h.slice(1 + i * 2, 3 + i * 2), 16) / 255).toFixed(3)).join(" "); return `<filter id="hs-${s.id}" color-interpolation-filters="sRGB" x="-5%" y="-5%" width="110%" height="110%"><feColorMatrix in="SourceGraphic" type="matrix" values=".33 .55 .12 0 0 .33 .55 .12 0 0 .33 .55 .12 0 0 0 0 0 1 0" result="g"/><feComponentTransfer in="g" result="t"><feFuncR type="table" tableValues="${c(0)}"/><feFuncG type="table" tableValues="${c(1)}"/><feFuncB type="table" tableValues="${c(2)}"/></feComponentTransfer><feComposite in="t" in2="SourceGraphic" operator="arithmetic" k2="${(1 - s.m).toFixed(2)}" k3="${s.m}"/></filter>`; }).join("");
