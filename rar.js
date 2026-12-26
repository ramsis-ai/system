// Seltenheit für alles Sammelbare (Ramsis 26.12.2026): Gewöhnlich grün, Selten blau, Episch lila, Legendär orange, Mystisch rot, Göttlich helles Gold mit Schimmer.
// Mystisch und Göttlich gibt es nur über Events, Bosse und die letzten Zeitalter, nie aus der Lootbox.
export const RAR = {common: "Gewöhnlich", rare: "Selten", epic: "Episch", legendary: "Legendär", mythic: "Mystisch", divine: "Göttlich"};
export const RCOL = {common: "#56d68a", rare: "#3fa9ff", epic: "#b97bff", legendary: "#ff9a3c", mythic: "#ff4a5e", divine: "#ffe99a"};
export const RSTUFE = Object.keys(RAR);
export const rarChip = r => `<span class="rch sr-${r}">${RAR[r]}</span>`;
