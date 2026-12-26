// Seltenheit für alles Sammelbare (Ramsis 26.12.2026): Gewöhnlich grün, Selten blau, Episch lila, Legendär orange, Mystisch rot, Göttlich helles Gold mit Schimmer.
// Mystisch und Göttlich gibt es nur über Events, Bosse und die letzten Zeitalter, nie aus der Lootbox.
export const RAR = {common: "Gewöhnlich", rare: "Selten", epic: "Episch", legendary: "Legendär", mythic: "Mystisch", divine: "Göttlich"};
export const RCOL = {common: "#56d68a", rare: "#3fa9ff", epic: "#b97bff", legendary: "#ff9a3c", mythic: "#ff4a5e", divine: "#ffe99a"};
export const RSTUFE = Object.keys(RAR);
export const rarChip = r => `<span class="rch sr-${r}">${RAR[r]}</span>`;
// Seltenheit von Umhängen, Waffen und Auren aus Events (Lootbox- und Shop-Teile haben ihre eigene)
export const SKINR = {"Umhang: Moosgrün": "rare", "Aura: Smaragd": "epic", "Waffe: Donnerklinge": "legendary", "Umhang: Phönixfeder": "legendary", "Aura: Blutmond": "mythic", "Waffe: Drachenzahn": "mythic", "Umhang: Sternenmantel": "divine", "Aura: Göttlicher Glanz": "divine", "Umhang: Mondsilber": "epic", "Aura: Mondlicht": "epic", "Waffe: Mondklinge": "legendary", "Umhang: Nachtblau": "legendary", "Aura: Sternenstaub": "mythic", "Waffe: Sternenstahl": "divine", "Umhang: Samurai-Haori": "legendary", "Waffe: Katana": "legendary", "Aura: Kirschblüten": "mythic", "Umhang: Purpurnacht": "rare", "Waffe: Kristallklinge": "rare", "Aura: Eisblau": "rare", "Umhang: Königsrot": "epic", "Waffe: Schattendolche": "epic", "Aura: Höllenfeuer": "epic", "Charakter-Skin: Schattenmantel": "legendary"};
