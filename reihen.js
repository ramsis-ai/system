// Reihen: geordnete Listen. Fortschritt liegt in D.reihen[id] = {done: {Titel: Datum}}.
// Stränge mit eigener Zeitlinie werden getrennt gezeigt; "Als Nächstes" folgt der Hauptlinie.
export const REIHEN = [
  { id: "marvel", name: "Marvel", icon: "🦸", cats: ["film", "serie"], order: "chronologisch (Handlung)", act: "Marvel-Film oder -Folge geschaut",
    src: "TechRadar, Stand 06.08.2026 (nach offizieller Disney+-Zeitlinie); Avengers: Doomsday (Kinostart 16.12.2026) vorläufig ans Ende gesetzt",
    strands: [
      { name: "Hauptlinie: MCU und Netflix (Defenders)", main: true, items: ["Eyes of Wakanda", "Captain America: The First Avenger", "Captain Marvel", "Iron Man", "Iron Man 2", "Der unglaubliche Hulk", "Thor", "The Avengers", "Thor: The Dark World", "Iron Man 3", "Captain America: The Return of the First Avenger", "Guardians of the Galaxy", "Guardians of the Galaxy Vol. 2", "I Am Groot (Staffel 1 und 2)", "Daredevil (Staffel 1)", "Jessica Jones (Staffel 1)", "Avengers: Age of Ultron", "Ant-Man", "Daredevil (Staffel 2)", "Luke Cage (Staffel 1)", "Iron Fist (Staffel 1)", "The Defenders", "The First Avenger: Civil War", "Black Widow", "Black Panther", "Spider-Man: Homecoming", "The Punisher (Staffel 1)", "Doctor Strange", "Jessica Jones (Staffel 2)", "Luke Cage (Staffel 2)", "Iron Fist (Staffel 2)", "Daredevil (Staffel 3)", "Thor: Tag der Entscheidung", "The Punisher (Staffel 2)", "Jessica Jones (Staffel 3)", "Avengers: Infinity War", "Ant-Man and the Wasp", "Avengers: Endgame", "Loki (Staffel 1)", "Loki (Staffel 2)", "WandaVision", "Shang-Chi and the Legend of the Ten Rings", "Moon Knight", "The Falcon and the Winter Soldier", "Spider-Man: Far From Home", "She-Hulk: Die Anwältin", "Eternals", "Doctor Strange in the Multiverse of Madness", "Spider-Man: No Way Home", "Hawkeye", "Echo", "Black Panther: Wakanda Forever", "Ms. Marvel", "Thor: Love and Thunder", "Ironheart", "Werewolf by Night", "Guardians of the Galaxy Holiday Special", "Ant-Man and the Wasp: Quantumania", "Guardians of the Galaxy Vol. 3", "Secret Invasion", "The Marvels", "Deadpool & Wolverine", "Agatha All Along", "Daredevil: Born Again (Staffel 1)", "Captain America: Brave New World", "Thunderbolts*", "Daredevil: Born Again (Staffel 2)", "The Punisher: One Last Kill", "Wonder Man", "Spider-Man: Brand New Day", "Avengers: Doomsday"] },
      { name: "X-Men (eigene Zeitlinie von Fox)", items: ["X-Men: Erste Entscheidung", "X-Men Origins: Wolverine", "X-Men: Apocalypse", "X-Men: Dark Phoenix", "X-Men", "X-Men 2", "X-Men: Der letzte Widerstand", "Wolverine: Weg des Kriegers", "X-Men: Zukunft ist Vergangenheit", "The New Mutants", "Deadpool", "Deadpool 2", "Logan: The Wolverine"] },
      { name: "Sony (eigene Zeitlinien)", items: ["Spider-Man", "Spider-Man 2", "Spider-Man 3", "The Amazing Spider-Man", "The Amazing Spider-Man 2", "Madame Web", "Kraven the Hunter", "Morbius", "Venom", "Venom: Let There Be Carnage", "Venom: The Last Dance", "Spider-Man: A New Universe", "Spider-Man: Across the Spider-Verse"] },
      { name: "Nebenbei, jederzeit schaubar", items: ["The Fantastic Four: First Steps", "What If...? (Staffel 1 bis 3)", "Marvel Zombies", "X-Men '97", "Your Friendly Neighborhood Spider-Man"] }
    ] }
  ,
  { id: "warriorcats", name: "Warrior Cats", icon: "🐈", cats: ["buch"], seq: true, order: "Lesereihenfolge aus dem YouTube-Video (Staffeln nach Erscheinen, Zusatzbücher thematisch danach), alle Bücher", act: "Warrior-Cats-Buch gelesen",
    src: "YouTube-Transkript von Ramsis, deutsche Titel abgeglichen mit kino.de und Beltz-Verlagslisten (Stand 18.12.2026); einzelne Bände gibt es bisher nur auf Englisch",
    strands: [
      { name: "Staffel 1: Die Prophezeiungen beginnen", items: ["1.1 In die Wildnis", "1.2 Feuer und Eis", "1.3 Geheimnis des Waldes", "1.4 Vor dem Sturm", "1.5 Gefährliche Spuren", "1.6 Stunde der Finsternis"] },
      { name: "Nach Staffel 1", items: ["Feuersterns Mission", "Das Schicksal des WolkenClans", "Wolkensterns Reise", "Blausterns Prophezeiung", "Gänsefeders Fluch", "Tüpfelblatts Herz", "Kiefernsterns Entscheidung", "Rotschweifs Schuld", "Streifensterns Bestimmung", "Ahornschattens Vergeltung", "Gelbzahns Geheimnis", "Schwarzfuß' Abrechnung", "Tigerkralles Zorn", "Geißels Rache", "Rabenpfotes Weg (Graphic Novel)", "Der Dieb des DonnerClans", "Verbannung aus dem SchattenClan", "Die Prophezeiungen beginnen: Graphic Novel 1", "Die Prophezeiungen beginnen: Graphic Novel 2", "Die Prophezeiungen beginnen: Graphic Novel 3"] },
      { name: "Staffel 2: Die neue Prophezeiung", items: ["2.1 Mitternacht", "2.2 Mondschein", "2.3 Morgenröte", "2.4 Sternenglanz", "2.5 Dämmerung", "2.6 Sonnenuntergang"] },
      { name: "Nach Staffel 2", items: ["Riesensterns Rache", "Leopardensterns Ehre", "Das Gesetz der Krieger", "Tigerstern und Sasha", "Schatten über dem FlussClan", "Wind des Wandels", "Die neue Prophezeiung: Graphic Novel (sobald erschienen)"] },
      { name: "Staffel 3: Die Macht der drei", items: ["3.1 Der geheime Blick", "3.2 Fluss der Finsternis", "3.3 Verbannt", "3.4 Zeit der Dunkelheit", "3.5 Lange Schatten", "3.6 Sonnenaufgang"] },
      { name: "Nach Staffel 3", items: ["Blattsees Wunsch", "Graustreifs Weg zurück", "Der WolkenClan in Gefahr", "Die letzten Geheimnisse", "Von Helden und Verrätern"] },
      { name: "Staffel 4: Zeichen der Sterne", items: ["4.1 Der vierte Schüler", "4.2 Fernes Echo", "4.3 Stimmen der Nacht", "4.4 Spur des Mondes", "4.5 Der verschollene Krieger", "4.6 Die letzte Hoffnung"] },
      { name: "Nach Staffel 4", items: ["Taubenflugs Schicksal", "Brombeersterns Aufstieg", "Distelblatts Geschichte", "Rabenpfotes Abschied", "Krähenfeders Prüfung", "Nebelsterns Omen", "Mottenflügels Geheimnis", "Legendäre Kämpfe"] },
      { name: "Staffel 5: Der Ursprung der Clans", items: ["5.1 Der Sonnenpfad", "5.2 Donnerschlag", "5.3 Der erste Kampf", "5.4 Der leuchtende Stern", "5.5 Der geteilte Wald", "5.6 Der Sternenpfad"] },
      { name: "Nach Staffel 5", items: ["Mottenflugs Vision", "Riverstar's Home (bisher nur Englisch)", "Donnersterns Echo", "Schattensterns Leben", "The Ultimate Guide (2013, nur Englisch)"] },
      { name: "Staffel 6: Vision von Schatten", items: ["6.1 Die Mission des Schülers", "6.2 Donner und Schatten", "6.3 Zerrissene Wolken", "6.4 Dunkelste Nacht", "6.5 Fluss aus Feuer", "6.6 Wütender Sturm"] },
      { name: "Nach Staffel 6", items: ["Habichtschwinges Reise", "Tigerherz' Schatten", "Kurzsterns Bekenntnis", "Bernsteinpelz' Clan", "Kieselglanz' Junge", "Baums Wurzeln", "Eichhornschweifs Hoffnung"] },
      { name: "Staffel 7: Das gebrochene Gesetz", items: ["7.1 Verlorene Sterne", "7.2 Eisiges Schweigen", "7.3 Schleier aus Schatten", "7.4 Finsternis im Inneren", "7.5 Ort ohne Sterne", "7.6 Licht im Nebel"] },
      { name: "Nach Staffel 7", items: ["Graustreifs Versprechen", "Minkas Familie", "Punktfells Aufstand", "The Ultimate Guide (2023, nur Englisch)"] },
      { name: "Staffel 8: Ein sternenloser Clan", items: ["8.1 Fluss", "8.2 Wolken", "8.3 Schatten", "8.4 Donner", "8.5 Wind", "8.6 Sterne"] },
      { name: "Nach Staffel 8", items: ["Ivypool's Heart (bisher nur Englisch)", "Stormcloud's Flight (Titel?, bisher nur Englisch)"] },
      { name: "Staffel 9: Wolken im Wandel (erscheint noch)", items: ["9.1 Die Mission der Ältesten", "9.2 Verborgener Mond", "9.3", "9.4", "9.5", "9.6"] }
    ] }
  ,
  { id: "hdr", name: "Herr der Ringe", icon: "💍", cats: ["film", "serie"], seq: true, order: "nach Erscheinen (Hobbit und Serie sind neu für dich)", act: "Reihen-Film oder -Staffel geschaut",
    src: "Erscheinungsdaten; Ringe der Macht Staffel 3 seit 11.11.2026 (Netzwelt)",
    seen: {"Die Gefährten": "re", "Die zwei Türme": "re", "Die Rückkehr des Königs": "re"},
    strands: [
      { name: "Der Herr der Ringe (2001 bis 2003)", items: ["Die Gefährten", "Die zwei Türme", "Die Rückkehr des Königs"] },
      { name: "Der Hobbit (2012 bis 2014)", items: ["Der Hobbit: Eine unerwartete Reise", "Der Hobbit: Smaugs Einöde", "Der Hobbit: Die Schlacht der fünf Heere"] },
      { name: "Danach erschienen", items: ["Die Ringe der Macht (Staffel 1)", "Die Ringe der Macht (Staffel 2)", "Die Schlacht der Rohirrim (Animationsfilm)", "Die Ringe der Macht (Staffel 3)"] }
    ] },
  { id: "hp", name: "Harry Potter", icon: "⚡", cats: ["film", "serie"], seq: true, order: "nach Erscheinen", act: "Reihen-Film oder -Staffel geschaut",
    src: "Erscheinungsreihenfolge; HBO-Serie Staffel 1 startet am 25.12.2026 bei HBO Max (Serienjunkies), weitere Staffeln werden ergänzt",
    seen: {"Harry Potter und der Stein der Weisen": "skip", "Harry Potter und die Kammer des Schreckens": "skip", "Harry Potter und der Gefangene von Askaban": "skip", "Harry Potter und der Feuerkelch": "skip", "Harry Potter und der Orden des Phönix": "skip", "Harry Potter und der Halbblutprinz": "skip", "Harry Potter und die Heiligtümer des Todes (Teil 1)": "skip", "Harry Potter und die Heiligtümer des Todes (Teil 2)": "skip"},
    strands: [
      { name: "Harry Potter (2001 bis 2011)", items: ["Harry Potter und der Stein der Weisen", "Harry Potter und die Kammer des Schreckens", "Harry Potter und der Gefangene von Askaban", "Harry Potter und der Feuerkelch", "Harry Potter und der Orden des Phönix", "Harry Potter und der Halbblutprinz", "Harry Potter und die Heiligtümer des Todes (Teil 1)", "Harry Potter und die Heiligtümer des Todes (Teil 2)"] },
      { name: "Phantastische Tierwesen (2016 bis 2022)", items: ["Phantastische Tierwesen und wo sie zu finden sind", "Phantastische Tierwesen: Grindelwalds Verbrechen", "Phantastische Tierwesen: Dumbledores Geheimnisse"] },
      { name: "HBO-Serie (ab 25.12.2026, je Buch eine Staffel)", items: ["Harry Potter – Serie (Staffel 1: Der Stein der Weisen)"] }
    ] },
  { id: "got", name: "Game of Thrones", icon: "🐉", cats: ["serie"], seq: true, order: "nach Erscheinen", act: "Reihen-Film oder -Staffel geschaut",
    src: "Erscheinungsdaten; House of the Dragon Staffel 3 seit 22.06.2026 (Netzwelt), A Knight of the Seven Kingdoms Anfang 2026 (Filmstarts)",
    seen: Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8].map(n => [`Game of Thrones (Staffel ${n})`, "skip"])),
    strands: [
      { name: "Game of Thrones (2011 bis 2019)", items: [1, 2, 3, 4, 5, 6, 7, 8].map(n => `Game of Thrones (Staffel ${n})`) },
      { name: "Danach erschienen", items: ["House of the Dragon (Staffel 1)", "House of the Dragon (Staffel 2)", "A Knight of the Seven Kingdoms (Staffel 1)", "House of the Dragon (Staffel 3)"] }
    ] }
];
