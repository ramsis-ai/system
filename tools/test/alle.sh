#!/bin/sh
# Alle Testläufe nacheinander: sh tools/test/alle.sh
# Das Repo ($R) ergibt sich aus dem Ort dieses Skripts, der Arbeitsordner ($T) liegt daneben (Vorgabe <Repo>/../t, anders mit T=/pfad sh tools/test/alle.sh).
# In den Testdateien stehen die festen Pfade /home/claude/system und /home/claude/t. Beim Kopieren in den Arbeitsordner werden sie auf $R und $T umgeschrieben, die Dateien im Repo bleiben, wie sie sind.
# Während des Laufs kein Rendern nebenher (pkill -STOP -f "bl/bin/python", danach -CONT), sonst laufen einzelne Tests in die Zeitgrenze. Dauer etwa 45 Minuten.
R=${R:-$(cd "$(dirname "$0")/../.." && pwd)}; T=${T:-$(dirname "$R")/t}; mkdir -p "$T"
for f in "$R"/tools/test/*.py "$R"/tools/test/*.mjs; do sed "s#/home/claude/system#$R#g;s#/home/claude/t#$T#g" "$f" > "$T/$(basename "$f")"; done; cd "$T"; : > ergebnis.txt
lauf(){ n=$1; shift; timeout ${Z:-1200} python3 "$@" > "log_$n.txt" 2>&1; echo "$n -> $? $(tail -1 "log_$n.txt" | cut -c1-160)" >> ergebnis.txt; }
for t in verlust zeitalter ruhm schlaf trank ck weg watch boss alltag stufen dorfextras vorboten fleiss saison boss2 etappe fahrplan schnell schalter reitwolf rbspaet gewinn loot paare tiefe inv bereiche liga studium rubrik festung neustart e2e; do lauf $t $t.py; done
lauf klick klick.py $R; lauf year year.py $R; lauf hoch3 hoch.py 3; lauf hoch8 hoch.py 8; Z=3000 lauf komplett komplett.py
node unit.mjs > log_unit.txt 2>&1; echo "unit -> $? $(tail -1 log_unit.txt)" >> ergebnis.txt; node v108.mjs > log_v108.txt 2>&1; echo "v108 -> $? $(tail -1 log_v108.txt)" >> ergebnis.txt; node v109.mjs > log_v109.txt 2>&1; echo "v109 -> $? $(tail -1 log_v109.txt)" >> ergebnis.txt; node v110.mjs > log_v110.txt 2>&1; echo "v110 -> $? $(tail -1 log_v110.txt)" >> ergebnis.txt; node v111.mjs > log_v111.txt 2>&1; echo "v111 -> $? $(tail -1 log_v111.txt)" >> ergebnis.txt; node v112.mjs > log_v112.txt 2>&1; echo "v112 -> $? $(tail -1 log_v112.txt)" >> ergebnis.txt; node v113.mjs > log_v113.txt 2>&1; echo "v113 -> $? $(tail -1 log_v113.txt)" >> ergebnis.txt; node v114.mjs > log_v114.txt 2>&1; echo "v114 -> $? $(tail -1 log_v114.txt)" >> ergebnis.txt; echo FERTIG >> ergebnis.txt; cat ergebnis.txt
