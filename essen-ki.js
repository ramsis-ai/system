// Fotoerkennung fürs Essen (v142). Noch nicht eingerichtet: Der Nutzer entscheidet erst, welcher Dienst das Foto ansehen darf (Kosten, Datenschutz).
// Regel: Hier steht nie ein geheimer Schlüssel, das Repo ist öffentlich.
// Schnittstelle: erkenne(dataUrl) liefert eine Liste {n, g, k, e, c, f, b, z, s, x} (Name, Gramm, kcal, Eiweiß, Kohlenhydrate, Fett, Ballaststoffe, Zucker, gesättigtes Fett, Salz).
export const bereit = false;
export async function erkenne(){ throw new Error("nicht eingerichtet"); }
