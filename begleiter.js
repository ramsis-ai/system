// Begleiter und Reittiere in 3D, dazu der Schattenjäger im Charakterfenster. Bilder: tools/3d/blender (regung4.py, held4.py, app_tiere.py).
// Regel (Ramsis 25. und 26.12.2026): Je Zeitalter ein Reittier und ein Begleiter. Sie erscheinen im Shop, sobald das Rathaus das Zeitalter erreicht, und bleiben danach kaufbar.
// Besondere Tiere gibt es nur über Events und Bosse. Bilder: img/tiere/<b>.webp groß und bewegt, <b>_i.webp bewegtes Icon, <b>_s.webp Standbild (auch für den Umriss).
import { skinInfo } from "./char.js?v=147";

export const PREIS = {pet: 6, mount: 12}; // Seelensteine
// Startrabatt (Ramsis 26.12.2026): Die beiden Tiere der Wildnis kosten die Hälfte, damit der erste Kauf schnell klappt. alt = regulärer Preis
const T = (id, z, kind, n, b, say) => ({id, z, kind, n, b, say, p: z ? PREIS[kind] : PREIS[kind] / 2, alt: z ? 0 : PREIS[kind], cur: "seelen"});
export const TIERE = [
  T("m_echse", 0, "mount", "Kriegsechse", "echse", "stellt die Halskrause auf"), T("p_ei", 0, "pet", "Drachenkind", "drachenkind", "flattert vor Freude"),
  T("m_baer", 1, "mount", "Panzerbär", "baer", "brummt"), T("p_eule3", 1, "pet", "Weise Eule", "eule", "nickt weise"),
  T("m_dampf", 2, "mount", "Dampfross", "dampfross", "pfeift Dampf"), T("p_krabbe", 2, "pet", "Dampfkrabbe", "krabbe", "klappert mit den Scheren"),
  T("m_bike", 3, "mount", "Schwebe-Bike", "flug", "summt"), T("p_drohne", 3, "pet", "Neon-Drohne", "drohne", "piept fröhlich"),
  T("m_panther", 4, "mount", "Schattenpanther", "panther", "schnurrt tief"), T("p_welpe", 4, "pet", "Schattenwelpe", "welpe", "wedelt"),
  T("m_blutross", 5, "mount", "Blutross", "blutross", "scharrt mit dem Huf"), T("p_fleder", 5, "pet", "Fledermaus", "fledermaus", "flattert"),
  T("m_knochen", 6, "mount", "Knochendrache", "knochen", "klappert"), T("p_knochen", 6, "pet", "Knochenkatze", "knochenkatze", "rasselt mit dem Schwanz"),
  T("m_skorpion", 7, "mount", "Magma-Skorpion", "skorpion", "glüht auf"), T("p_phoenix", 7, "pet", "Phönixküken", "phoenix", "plustert sich auf"),
  T("m_tiger", 8, "mount", "Säbelzahntiger", "tiger", "faucht"), T("p_yeti", 8, "pet", "Baby-Yeti", "yeti", "wirft einen Schneeball")
];
// Nur über Events und Bosse, nie im Shop
const E = (id, kind, n, b, von, say) => ({id, kind, n, b, von, say, ev: true});
export const BESONDERE = [
  E("e_geist", "pet", "Laternengeist", "geist", "Erster Vollmond", "leuchtet auf"), E("e_boss", "pet", "Boss-Figur", "koloss", "Erster besiegter Monatsboss", "grollt leise"),
  E("e_adler", "mount", "Sturmadler", "adler", "Semesterstart im Frühling", "breitet die Flügel aus"), E("e_wolf", "mount", "Schattenwolf", "wolf", "Prüfungsphase", "heult"),
  E("e_feuer", "mount", "Feuerdrache", "feuerdrache", "Sommer", "schnaubt Glut"), E("e_ross", "mount", "Schattenross", "ross", "Semesterstart im Herbst", "wiehert"),
  E("e_fuchs", "pet", "Fuchs", "fuchs", "Herbst", "spitzt die Ohren"), E("e_eis", "mount", "Eisdrache", "eisdrache", "Winterzauber im Dezember", "haucht Frost")
];
// Seltenheit: bei Shop-Tieren nach Zeitalter, bei Event-Tieren einzeln
const ZSELT = ["common", "rare", "rare", "epic", "epic", "legendary", "legendary", "mythic", "mythic"], ESELT = {e_fuchs: "rare", e_geist: "epic", e_boss: "epic", e_wolf: "legendary", e_adler: "legendary", e_ross: "mythic", e_feuer: "divine", e_eis: "divine"};
export const tierSelt = t => t.ev ? ESELT[t.id] : ZSELT[t.z];
export const tierVon = id => TIERE.find(t => t.id === id) || BESONDERE.find(t => t.id === id);
// Welche Bilder liegen schon im Ordner? Wird beim Einbau gepflegt (tools/3d/blender/app_tiere.py): g = groß und bewegt, i = bewegtes Icon
export const DA = {"g": ["baer", "drachenkind", "echse", "eule"], "i": ["adler", "adler_s2", "adler_s3", "baer", "baer_s2", "baer_s3", "blutross", "blutross_s2", "blutross_s3", "dampfross", "dampfross_s2", "dampfross_s3", "drachenkind", "drachenkind_s2", "drachenkind_s3", "drohne", "drohne_s2", "drohne_s3", "echse", "echse_s2", "echse_s3", "eisdrache", "eisdrache_s2", "eisdrache_s3", "eule", "eule_s2", "eule_s3", "feuerdrache", "feuerdrache_s2", "feuerdrache_s3", "fledermaus", "fledermaus_s2", "fledermaus_s3", "flug", "flug_s2", "flug_s3", "fuchs", "fuchs_s2", "fuchs_s3", "geist", "geist_s2", "geist_s3", "knochen", "knochen_s2", "knochen_s3", "knochenkatze", "knochenkatze_s2", "knochenkatze_s3", "koloss", "koloss_s2", "koloss_s3", "krabbe", "krabbe_s2", "krabbe_s3", "panther", "panther_s2", "panther_s3", "phoenix", "phoenix_s2", "phoenix_s3", "ross", "ross_s2", "ross_s3", "skorpion", "skorpion_s2", "skorpion_s3", "tiger", "tiger_s2", "tiger_s3", "welpe", "welpe_s2", "welpe_s3", "wolf", "wolf_s2", "wolf_s3", "yeti", "yeti_s2", "yeti_s3"]};
// ---------- Tier-Stufen (Ramsis 26.12.2026): Stufe 2 nach 15, Stufe 3 nach 50 passenden Taten seit du das Tier hast. Höchstens eine am Tag, nicht käuflich. ----------
export const STUFEN = [0, 15, 50];
const typ = (...T) => r => T.includes(r.type), an = re => r => re.test(r.a);
const TAT = {
  echse: ["ein Training", typ("Training")], drachenkind: ["eine Tagesplanung", typ("Planung")], baer: ["Krafttraining oder Dehnen", an(/^(Krafttraining|Dehnen)/)], eule: ["ein Lernblock", typ("Lernblock")],
  dampfross: ["Schrittziel oder Ausdauer", an(/^(Schrittziel|Ausdauer)/)], krabbe: ["Treppe statt Lift oder Dehnen", an(/^(Treppe|Dehnen)/)], flug: ["dein Schrittziel", typ("Schritte")], drohne: ["News oder ein Podcast", an(/^(News|Podcast)/)],
  panther: ["pünktlich ins Bett", typ("Schlaf")], welpe: ["ein Tagesabschluss", typ("Abschluss")], blutross: ["ein Training", typ("Training")], fledermaus: ["dein Schlafziel", typ("Schlafziel")],
  knochen: ["ein geübter Vortrag oder eine vertretene Position", typ("Vortrag", "Auftreten", "Referat")], knochenkatze: ["die Abendroutine", typ("Pflege")], skorpion: ["ein abgefangener Impuls", an(/^(Impulskauf wid|Kau-Impuls|Scroll-Impuls|Tag ohne|Tagesabschnitt ohne)/)], phoenix: ["pünktlich aufgestanden", typ("Aufstehen")],
  tiger: ["ein Training", typ("Training")], yeti: ["ein Tag mit Ernährungsgewohnheit", typ("Ernaehrung")],
  geist: ["Mundart geübt", typ("Mundart")], koloss: ["eine Tagesplanung", typ("Planung")], adler: ["ein Lernblock", typ("Lernblock")], wolf: ["ein Lernblock", typ("Lernblock")], feuerdrache: ["ein Training", typ("Training")], ross: ["Karteikarten oder ein Lernblock", an(/^(Lernblock|Probefragen)/)], fuchs: ["News oder ein Podcast", an(/^(News|Podcast)/)], eisdrache: ["dein Schrittziel", typ("Schritte")]
};
export const TFARBE = {echse: "#58d838", drachenkind: "#28d8b0", baer: "#38b8ff", eule: "#a878ff", dampfross: "#ffa63a", krabbe: "#ffa63a", flug: "#ff4ad0", drohne: "#ff4ad0", panther: "#7a4aff", welpe: "#7a4aff", blutross: "#ff4a4a", fledermaus: "#ff4a4a", knochen: "#3affd0", knochenkatze: "#3affd0", skorpion: "#ff8a3a", phoenix: "#ff8a3a", tiger: "#4ac8ff", yeti: "#4ac8ff", geist: "#ffc24a", koloss: "#a878ff", adler: "#4ac8ff", wolf: "#7a4aff", feuerdrache: "#ff6a3a", ross: "#7a4aff", fuchs: "#ff9a3a", eisdrache: "#4ac8ff"};
// {s: Stufe, n: Tage mit passender Tat, ziel: nächste Schwelle oder 0, tat: Text}
export function tierStufe(t, buys, log){
  const k = buys.filter(b => b.id === t.id).map(b => b.d).sort()[0], [tat, f] = TAT[t.b] || ["eine Tat", () => false], n = k ? new Set(log.filter(r => r.d >= k && f(r)).map(r => r.d)).size : 0, s = n >= STUFEN[2] ? 3 : n >= STUFEN[1] ? 2 : 1;
  return {s, n, ziel: s < 3 ? STUFEN[s] : 0, tat, seit: k || ""};
}
let stufeVon = () => 1; // app.js trägt hier die echte Stufe ein
export const setzeStufe = f => { stufeVon = f; };
// Bild der höchsten Stufe, die schon gezeichnet ist: eule, eule_s2, eule_s3
export const stufenBild = (t, s = stufeVon(t)) => { for (let i = s; i > 1; i--) if (DA.i.includes(`${t.b}_s${i}`)) return `${t.b}_s${i}`; return t.b; };
const B = n => `img/tiere/${n}.webp?b=4`;
export const tierFertig = t => DA.i.includes(t.b);
export function tierBild(t, art = "i", stufe){ // art: gross | i (bewegt) | s (steht) | umriss
  if (!t || !tierFertig(t)) return `<span class="tfehlt" aria-hidden="true">?</span>`;
  const b = art === "umriss" ? t.b : stufenBild(t, stufe), n = art === "gross" && DA.g.includes(b) ? b : art === "gross" || art === "i" ? b + "_i" : b + "_s";
  return `<img class="tb${art === "umriss" ? " umriss" : ""}" src="${B(n)}" alt="${art === "umriss" ? "Umriss" : t.n}" loading="lazy" decoding="async">`;
}

// ---------- Der Schattenjäger: eine Rüstung je Zeitalter ----------
export const RUEST = ["Rüstung der Wildnis", "Ritterplatte", "Dampfpanzer", "Neonanzug", "Schattenpanzer", "Blutmond-Gewand", "Geisterpanzer", "Lavaplatte", "Eisharnisch", "Samurai-Rüstung", "Wolfsjäger", "Löwengarde", "Luftkapitän", "Neonläufer", "Mondschatten", "Blutritter", "Seelenwächter", "Vulkanschmied", "Nordlichtwächter"];
export const RK = ["wild", "koenig", "masch", "neon", "schatten", "blut", "geist", "lava", "eis", "samurai", "wild2", "koenig2", "masch2", "neon2", "schatten2", "blut2", "geist2", "lava2", "eis2"];
// v120: Nach den neun Rüstungen der Zeitalter kommen die aus Sets. Sie hängen nicht am Rathaus, sondern am Inventar (viertes Teil des Sets vom Monatsboss)
// v122: Ab RKAUF folgt die zweite Rüstung je Zeitalter aus dem Shop (RKAUF + Zeitalter). Auch sie hängt am Inventar
export const RZ = 9, RKAUF = 10, RSET = {9: "Rüstung: Samurai", 10: "Rüstung: Wolfsjäger", 11: "Rüstung: Löwengarde", 12: "Rüstung: Luftkapitän", 13: "Rüstung: Neonläufer", 14: "Rüstung: Mondschatten", 15: "Rüstung: Blutritter", 16: "Rüstung: Seelenwächter", 17: "Rüstung: Vulkanschmied", 18: "Rüstung: Nordlichtwächter"}, ruestNr = name => Object.keys(RSET).find(i => RSET[i] === name) || "";
export const HELD = {"blut": 0.596, "blut2": 0.74, "blut_adler": 0.758, "blut_baer": 0.633, "blut_blutross": 0.625, "blut_dampfross": 0.931, "blut_echse": 1.19, "blut_flug": 0.713, "blut_panther": 0.871, "blut_wolf": 0.624, "eis": 0.798, "eis2": 0.813, "eis_tiger": 0.965, "geist": 0.588, "geist2": 0.768, "geist_baer": 0.605, "geist_dampfross": 0.885, "geist_echse": 1.136, "geist_flug": 0.676, "geist_knochen": 1.141, "geist_panther": 0.835, "koenig": 0.742, "koenig2": 0.731, "koenig_adler": 0.873, "koenig_baer": 0.753, "koenig_dampfross": 0.856, "koenig_echse": 1.06, "koenig_eisdrache": 1.054, "koenig_feuerdrache": 1.081, "koenig_flug": 0.862, "koenig_ross": 0.869, "koenig_wolf": 0.935, "lava": 0.688, "lava2": 0.715, "lava_skorpion": 1.267, "masch": 0.638, "masch2": 0.711, "masch_adler": 0.958, "masch_baer": 0.856, "masch_dampfross": 0.982, "masch_echse": 1.294, "masch_eisdrache": 1.178, "masch_feuerdrache": 1.264, "masch_flug": 1.127, "masch_ross": 0.864, "masch_wolf": 0.947, "neon": 0.722, "neon2": 0.759, "neon_adler": 0.947, "neon_baer": 0.862, "neon_dampfross": 0.995, "neon_echse": 1.026, "neon_eisdrache": 1.02, "neon_feuerdrache": 1.044, "neon_flug": 1.125, "neon_ross": 0.838, "neon_wolf": 0.964, "samurai": 0.67, "schatten": 0.8, "schatten2": 0.718, "schatten_adler": 0.864, "schatten_baer": 0.867, "schatten_dampfross": 0.956, "schatten_echse": 1.102, "schatten_flug": 1.002, "schatten_panther": 1.188, "schatten_wolf": 0.92, "wild": 0.732, "wild2": 0.672, "wild_adler": 0.864, "wild_baer": 0.887, "wild_dampfross": 0.929, "wild_echse": 1.107, "wild_eisdrache": 1.185, "wild_feuerdrache": 1.3, "wild_flug": 0.945, "wild_ross": 0.902, "wild_wolf": 1.004}; // vorhandene Bilder mit Seitenverhältnis (Breite durch Höhe): "wild" = stehend, "wild_echse" = im Sattel
const H = n => `img/held/${n}.webp?b=8`;
export const ruestDa = z => { for (let i = Math.min(z, RZ - 1); i >= 0; i--) if (HELD[RK[i]]) return i; return -1; }; // neueste fertige Rüstung bis zu diesem Zeitalter
// Gewählte Rüstung: jede freigeschaltete geht, ohne Wahl trägt er die neueste (Wunsch Ramsis 26.12.2026)
// v121: Die Sammlung bleibt. BEST = höchstes Zeitalter, das das Rathaus je erreicht hat (auch in früheren Saisons). Bis dahin bleibt jede Rüstung wählbar, ohne Wahl trägt er die der laufenden Saison
let BEST = -1; export const setzeBest = z => { BEST = z; };
export const ruestAn = (z, equip) => { const n = ruestDa(z), w = parseInt(equip.ruest); return w >= 0 && (w <= Math.max(n, ruestDa(BEST)) || w >= RZ) && HELD[RK[w]] ? w : n; };
// Umhang und Klinge haben je eine Maske und lassen sich in der Farbe des Skins einfärben, die Aura leuchtet um den ganzen Umriss.
export function heldSzene(z, equip){
  const zi = ruestAn(z, equip); if (zi < 0) return "";
  const k = RK[zi], U = equip.umhang && skinInfo(equip.umhang), W = equip.waffe && skinInfo(equip.waffe), Au = equip.aura && skinInfo(equip.aura), m = equip.zmount === "0" ? null : tierVon(equip.mount), p = equip.zpet === "0" ? null : tierVon(equip.pet);
  const reitet = !!m && equip.zmount !== "n" && !!HELD[k + "_" + m.b], bild = reitet ? `${k}_${m.b}` : k, ar = HELD[bild];
  const farbe = (t, c, art) => `<i class="h3-f ${art}" style="-webkit-mask-image:url(${H(bild + "_" + t)});mask-image:url(${H(bild + "_" + t)});background:${c}"></i>`;
  return `<div class="held3d${Au ? " aura" : ""}${Au && /Kirschbl/.test(equip.aura) ? " bluete" : Au && /Stern|Mondlicht|Göttlich/.test(equip.aura) ? " stern" : ""}${reitet ? " reitet" : ""}${p && tierFertig(p) ? " mitpet" : ""}${m && !reitet && tierFertig(m) ? " mittier" : ""}" style="--au:${Au ? Au.c : "#3fa9ff"}"><i class="h3-licht"></i><i class="h3-boden"></i>${reitet && stufeVon(m) > 1 ? `<i class="h3-ring r${stufeVon(m)}" style="--rc:${TFARBE[m.b] || "#7fdcff"}"></i>` : ""}
    ${Au ? Array.from({length: 9}, (_, i) => `<i class="h3-funke" style="left:${14 + i * 9}%;animation-delay:${(-i * .73).toFixed(2)}s"></i>`).join("") : ""}
    ${m && !reitet && tierFertig(m) ? `<div class="h3-tier">${tierBild(m, "gross")}</div>` : ""}
    <div class="h3-k ${ar < 1 ? "hoch" : "breit"}" style="aspect-ratio:${ar}"><img src="${H(bild)}" alt="Schattenjäger, ${RUEST[zi]}${reitet ? ", reitet: " + m.n : ""}" decoding="async">${U ? farbe("u", U.c, "farbe") + farbe("u", U.c, "licht") : ""}${W ? farbe("k", W.glow || W.c, "farbe") + farbe("k", W.glow || W.c, "glanz") : ""}</div>
    ${p && tierFertig(p) ? `<button type="button" class="pet pet3" aria-label="${p.n} streicheln">${tierBild(p, "i")}</button>` : ""}</div>`;
}
// Schalter im Charakterfenster (Wunsch Ramsis 26.12.2026, 17:36): zmount "" = im Sattel, "n" = daneben, "0" = aus; zpet "" = zeigen, "0" = aus
export function zeigSchalter(z, equip){
  const m = tierVon(equip.mount), p = tierVon(equip.pet), zi = ruestAn(z, equip), geht = m && zi >= 0 && !!HELD[RK[zi] + "_" + m.b], zm = equip.zmount || "", zp = equip.zpet || "", g = (k, n, W, v) => `<div class="zsch" role="group" aria-label="${n}"><b>${n}</b>${W.map(([w, l]) => `<button type="button" class="${v === w ? "jetzt" : ""}" data-zeig="${k}:${w}" aria-pressed="${v === w}">${l}</button>`).join("")}</div>`;
  return (m ? g("zmount", "Reittier", geht ? [["", "Aufsitzen"], ["n", "Daneben"], ["0", "Aus"]] : [["n", "Daneben"], ["0", "Aus"]], geht || zm === "0" ? zm : "n") + (geht ? "" : `<small class="zhin">Im Sattel gibt es ${m.n} mit dieser Rüstung noch nicht.</small>`) : "") + (p ? g("zpet", "Begleiter", [["", "Zeigen"], ["0", "Aus"]], zp) : "");
}
// Rüstkammer: alle Rüstungen klein nebeneinander, die späteren als dunkler Umriss. Rüstungen aus dem Shop stehen hier erst, wenn sie gekauft sind
export const ruestkammer = (z, equip = {}, skins = []) => { const zu = i => i >= RZ ? !skins.includes(RSET[i]) : i > Math.max(z, BEST); const vorn = ([, i]) => i >= RZ && !zu(i) ? 0 : 1, da = RK.map((k, i) => [k, i]).filter(([k, i]) => HELD[k] && !(i >= RKAUF && zu(i))).sort((a, b) => vorn(a) - vorn(b)), an = ruestAn(z, equip), auto = !(parseInt(equip.ruest) >= 0); return da.length < 2 ? "" : `<p class="rktitel">Rüstkammer <small>Tippe eine Rüstung an, um sie anzulegen.</small></p><div class="rkammer" role="group" aria-label="Rüstungen">${ruestDa(Math.max(z, BEST)) > 0 ? `<button type="button" class="auto${auto ? " jetzt" : ""}" data-ruest="" aria-pressed="${auto}"><b>Auto</b><small>immer die neueste</small></button>` : ""}${da.map(([k, i]) => `<button type="button" class="${i === an ? "jetzt" : zu(i) ? "zu" : ""}" data-ruest="${i}" aria-pressed="${i === an}"${zu(i) ? " disabled" : ""} title="${RUEST[i]}${i >= RKAUF ? ", aus dem Shop" : i >= RZ ? ", viertes Teil des Sets" : ""}"><img src="${H(k + "_t")}" width="96" height="120" alt="" loading="lazy"><small>${i >= RZ ? zu(i) ? "vom Boss" : RUEST[i] : zu(i) ? "ab " + (i * 3 + 1) : RUEST[i].replace(/^Rüstung der /, "")}</small></button>`).join("")}</div>`; };

// ---------- Denkmäler für die Jahresziele: 3 Plätze vorn im Dorf, 1 geschaffte Monats-Etappe = 1 Bauabschnitt ----------
export const DENKPLATZ = [[1, 3], [2, 3], [3, 3]];
const DART = {koerper: "gipfel", finanz: "baum", auftritt: "redner"};
export const DENKNAME = {gipfel: "Berg", baum: "Goldbaum", redner: "Rednerbühne"};
// v118: 12 von 12 Etappen eines Jahresziels geben den Umhang seines Denkmals. Diese drei bleiben für immer, auch über den Jahreswechsel
export const DENKUMHANG = {gipfel: "Umhang: Gipfelsturm", baum: "Umhang: Goldlaub", redner: "Umhang: Rampenlicht"};
export function denkmaeler(ziele, wochen){ // ziele = D.yg[Jahr].goals, wochen(g) = Anzahl geschaffter Wochen und alle Wochen
  const frei = ["gipfel", "baum", "redner"], art = new Map(); ziele.slice(0, 3).forEach(g => { const a = DART[g.area]; if (a && frei.includes(a)) { art.set(g, a); frei.splice(frei.indexOf(a), 1); } });
  return ziele.slice(0, 3).map(g => { if (!art.has(g)) art.set(g, frei.shift()); const w = wochen(g); return {gid: g.id, art: art.get(g), n: Math.min(12, (g.ms || []).filter(m => m.t && m.d).length), titel: g.title, ic: g.ic || "🎯", wo: w.da, von: w.alle}; })
    .sort((a, b) => Object.keys(DENKNAME).indexOf(a.art) - Object.keys(DENKNAME).indexOf(b.art)).map((x, i) => ({...x, ij: DENKPLATZ[i]}));
}
export const denkBild = (art, n, gross) => `img/denk/${gross ? "hd/" : ""}${art}_${n}.webp?b=2`;
