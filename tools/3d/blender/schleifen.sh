#!/bin/sh
# Bewegte Tiere in scharf (Rückmeldung 25.12.: 480 bis 600 px wirkten verpixelt). Aufruf im Arbeitsordner: sh schleifen.sh [tier ...]
# Dauer auf 2 Kernen, gemessen am Einzelbild: Laternengeist rund 100 s, Eisdrache rund 115 s je Bild, je 36 Bilder. Wolf, Knochendrache und Fuchs sind nicht gemessen.
# Bricht der Lauf ab, einfach neu starten: fertige Einzelbilder werden übersprungen.
sh stand.sh; mkdir -p st/regung
for t in ${*:-eisdrache geist wolf knochen fuchs}; do
  case $t in eisdrache) a="22 1100";; geist) a="26 960";; wolf) a="24 1000";; knochen) a="20 1100";; *) a="24 960";; esac
  (cd st && bl/bin/python regung3.py $t 36 $a) > /tmp/$t.log 2>&1; bl/bin/python regfilm.py $t 90; date +%H:%M
done
