// Das Dorf in 3D: fertige Zeitalter mit vorgerenderten Bildern (Quelle: tools/3d/blender).
// Regel: Das Rathaus bestimmt das Zeitalter, das eigene Level die Ausbaustufe innerhalb des Zeitalters.
// Neues Zeitalter ergänzen: Bilder nach img/<id>/ legen (<gebäude>_<stufe>.webp, gelaende.webp, vorn.webp, boden.webp, bauplatz_1.webp), Zeile in ZEIT, Feuerstellen in FEUER.
export const ZEIT = [
  {id: "wild", n: "Wildnis", von: 1, max: 4, licht: "#ffb648", text: "Feuer, Holz und Knochen."}
];
export const KOMMT = [["Wildnis", 1], ["Königreich", 5], ["Maschinenzeit", 10], ["Neonstadt", 15], ["Schattenreich", 20]];
// Welches fertige Zeitalter gehört zu diesem Rathaus-Level?
export const zeitVon = town => { let a = 0; ZEIT.forEach((z, i) => { if (town >= z.von) a = i; }); return a; };
// Zielstufe eines Gebäudes im Zeitalter a: ein älteres Zeitalter gilt als voll ausgebaut
export const zielStufe = (lvl, a, town) => a < zeitVon(town) ? ZEIT[a].max : Math.max(1, Math.min(ZEIT[a].max, lvl - ZEIT[a].von + 1));
export const bildUrl = (a, name) => `img/${ZEIT[a].id}/${name}.webp?b=1`;
// 1 Baueinheit = 28,76 Einheiten der Dorfkarte (viewBox 1200 × 860). Gebäudebilder zeigen 7,7 Baueinheiten, die Festung 9,4 (im Dorf auf 92 %).
const E = 28.76;
export function bild(a, id, stufe, x, y, extra = ""){
  const f = id === "festung", s = (f ? 9.4 * .92 : 7.7) * E, dy = (f ? 2.75 * .92 : 1.95) * .866 * E;
  return `<image href="${bildUrl(a, id + "_" + stufe)}" x="${(x - s / 2).toFixed(1)}" y="${(y - dy - s / 2).toFixed(1)}" width="${s.toFixed(1)}" height="${s.toFixed(1)}" pointer-events="none" ${extra}/>`;
}
// Feuerstellen je Bild: [dx, dy, Größe] in Einheiten der Dorfkarte
export const FEUER = {wild: {"rathaus_1":[[34.5,12.3,0.9]],"rathaus_2":[[-38.8,-2.4,0.75],[38.8,-2.4,0.75]],"rathaus_3":[[-38.8,-2.4,0.75],[38.8,-2.4,0.75]],"rathaus_4":[[-38.8,-2.4,0.75],[38.8,-2.4,0.75]],"bib_4":[[-55.9,-17.8,0.7],[-24.4,2.0,0.7]],"oper_1":[[0.0,15.9,0.85],[34.5,-54.7,0.7]],"oper_2":[[0.0,15.9,0.85],[-46.0,-21.7,0.8],[46.0,-21.7,0.8]],"oper_3":[[0.0,15.9,0.85],[-46.0,-21.7,0.8],[46.0,-21.7,0.8]],"oper_4":[[0.0,15.9,0.85],[-46.0,-21.7,0.8],[46.0,-21.7,0.8]],"halle_1":[[-2.0,-8.0,0.8]],"halle_3":[[-38.6,-50.5,0.7]],"halle_4":[[-38.6,-50.5,0.7],[26.4,-0.7,0.7]],"arena_4":[[0.0,-37.4,1.5],[-30.8,-5.3,0.8],[30.8,-5.3,0.8]],"schatz_1":[[-31.6,-12.5,0.7],[31.6,-12.5,0.7]],"schatz_2":[[-38.8,-13.5,0.8],[38.8,-13.5,0.8]],"schatz_3":[[-38.8,-13.5,0.8],[38.8,-13.5,0.8]],"schatz_4":[[-38.8,-13.5,0.8],[38.8,-13.5,0.8]],"farm_4":[[-34.6,-10.9,0.7]],"bank_1":[[-43.1,-19.7,0.7]],"bank_2":[[-46.0,-13.7,0.7],[46.0,-13.7,0.7]],"bank_3":[[-46.0,-13.7,0.7],[46.0,-13.7,0.7]],"bank_4":[[-46.0,-13.7,0.7],[46.0,-13.7,0.7]],"radio_1":[[23.0,3.6,0.85]],"radio_2":[[35.9,10.1,0.75]],"radio_3":[[35.9,10.1,0.75]],"radio_4":[[35.9,10.1,0.75]],"kino_1":[[0.0,-4.3,0.6]],"kino_2":[[0.0,-4.3,0.6],[-47.5,-26.3,0.8],[47.5,-26.3,0.8]],"kino_3":[[0.0,-4.3,0.6],[-47.5,-26.3,0.8],[47.5,-26.3,0.8]],"kino_4":[[0.0,-4.3,0.6],[-47.5,-26.3,0.8],[47.5,-26.3,0.8]],"festung_1":[[0.0,23.9,0.9]],"festung_2":[[-20.7,17.7,0.75],[20.7,17.7,0.75],[0.0,23.9,0.9]],"festung_3":[[-20.7,17.7,0.75],[20.7,17.7,0.75],[0.0,23.9,0.9]],"festung_4":[[-20.7,17.7,0.75],[20.7,17.7,0.75],[0.0,23.9,0.9]]}};
