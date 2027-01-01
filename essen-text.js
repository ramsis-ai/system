// Essen aus einem Chat übernehmen (v142, Entscheidung Ramsis 01.01.2027: kein Google, das Foto geht in die Claude-App, die Antwort wird hier eingefügt).
// Rechnet nur, ohne Seite und ohne Netz. lies(text) liefert dieselbe Liste wie essen-ki.js: {n, g, k, e, c, f, b, z, s, x}.
export const VORLAGE = `Das ist mein Chat fürs Essen. Ich schicke dir Fotos oder schreibe, was ich gegessen habe. Schätze jedes Lebensmittel einzeln und gib mir immer genau einen Textblock zum Kopieren (Codeblock), eine Zeile je Lebensmittel, genau in dieser Form:

Lebensmittel | 150 g | 248 kcal | Eiweiß 46 | Kohlenhydrate 0 | Fett 5 | Ballaststoffe 0 | Zucker 0 | Gesättigt 1 | Salz 0,3

Regeln:
- Alle Werte gelten für die ganze geschätzte Menge, nicht für 100 g.
- Nur einzelne Zahlen, keine Spannen. Keine Summenzeile im Block.
- Öl, Butter und Soßen bekommen eine eigene Zeile, wenn sie wahrscheinlich dabei sind.
- Siehst du ein Etikett, nimm die Werte vom Etikett und rechne sie auf die gegessene Menge um.
- Ist etwas Wichtiges unklar, frag kurz nach und gib trotzdem schon den Block mit deiner besten Schätzung.
- Unter dem Block höchstens zwei Sätze: Was ist am unsichersten?`;
// Reihenfolge zählt: „gesättigt“ vor „Fett“, „davon Zucker“ vor „Kohlenhydrate“
const WORT = [["s", /gesättigt|gesaettigt|\bges\.?\s*fett/i], ["b", /ballast/i], ["z", /zucker/i], ["x", /salz/i], ["e", /eiwei|protein/i], ["c", /kohlenh|carbs|\bkh\b/i], ["f", /fett/i], ["k", /kcal|kalorien/i], ["g", /menge|gramm|portion/i]];
const welches = t => (WORT.find(([, r]) => r.test(t)) || [])[0];
// „1.250“ ist bei Gramm und kcal eine Tausenderzahl. Kommt doch eine Spanne, zählt die Mitte.
function wert(t, w){
  const L = (t.match(/\d+(?:[.,]\d+)*/g) || []).map(z => parseFloat((w === "g" || w === "k") && /^[1-9]\d{0,2}([.,]\d{3})+$/.test(z) ? z.replace(/[.,]/g, "") : z.replace(",", ".")));
  return !L.length ? null : L.length > 1 && /\d\s*(-|–|bis)\s*\d/.test(t) ? (L[0] + L[1]) / 2 : L[0];
}
export function lies(text){
  const aus = []; let spalten = null;
  for (const roh of String(text || "").split(/\r?\n/)) {
    if (!roh.includes("|")) continue;
    const Z = roh.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map(z => z.replace(/[*`_]/g, "").trim());
    if (Z.length < 2 || Z.every(z => /^[:\s-]*$/.test(z))) continue;
    if (!Z.slice(1).some(z => /\d/.test(z))) { spalten = Z.map(welches); continue; } // Kopfzeile einer Tabelle
    const n = Z[0].replace(/^(?:[-•]|\d+[.)])\s+/, "").slice(0, 80);
    if (!n || /^(lebensmittel|name|summe|gesamt|total|zusammen)\b/i.test(n)) continue;
    const o = {n};
    Z.slice(1).forEach((z, i) => { const w = welches(z) || spalten && spalten[i + 1] || (/^(ca\.?\s*)?[\d.,]+(\s*(-|–|bis)\s*[\d.,]+)?\s*(g|ml)\b/i.test(z) ? "g" : ""), v = w ? wert(z, w) : null; if (v != null && o[w] == null) o[w] = v; });
    if (o.k != null) aus.push(o); // ohne kcal ist es keine Zeile aus dem Block
  }
  return aus.slice(0, 30);
}
