// Fotoerkennung fürs Essen (v142). Kein Dienst eingerichtet: Ramsis will keine Fotos an Google geben (01.01.2027), der Weg läuft über die Claude-App und essen-text.js. Ohne Dienst zeigt die App keinen Foto-Knopf.
// Regel: Hier steht nie ein geheimer Schlüssel, das Repo ist öffentlich.
// Schnittstelle: erkenne(dataUrl) liefert eine Liste {n, g, k, e, c, f, b, z, s, x} (Name, Gramm, kcal, Eiweiß, Kohlenhydrate, Fett, Ballaststoffe, Zucker, gesättigtes Fett, Salz).
export const bereit = false;
export async function erkenne(){ throw new Error("nicht eingerichtet"); }
