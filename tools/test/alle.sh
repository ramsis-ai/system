#!/bin/sh
# Alle Testläufe nacheinander: sh tools/test/alle.sh   (Repo unter /home/claude/system, Arbeitsordner /home/claude/t)
# Während des Laufs kein Rendern nebenher (pkill -STOP -f "bl/bin/python", danach -CONT), sonst laufen einzelne Tests in die Zeitgrenze. Dauer etwa 45 Minuten.
R=/home/claude/system; mkdir -p /home/claude/t; cp $R/tools/test/*.py /home/claude/t/; cd /home/claude/t; : > ergebnis.txt
lauf(){ n=$1; shift; timeout ${Z:-1200} python3 "$@" > "log_$n.txt" 2>&1; echo "$n -> $? $(tail -1 "log_$n.txt" | cut -c1-160)" >> ergebnis.txt; }
for t in verlust zeitalter ruhm schlaf trank ck weg watch boss alltag stufen dorfextras vorboten fleiss saison boss2 etappe fahrplan schnell schalter reitwolf rbspaet gewinn loot paare tiefe inv bereiche liga studium rubrik e2e; do lauf $t $t.py; done
lauf klick klick.py $R; lauf year year.py $R; lauf hoch3 hoch.py 3; lauf hoch8 hoch.py 8; Z=3000 lauf komplett komplett.py
node $R/tools/test/unit.mjs > log_unit.txt 2>&1; echo "unit -> $? $(tail -1 log_unit.txt)" >> ergebnis.txt; node $R/tools/test/v108.mjs > log_v108.txt 2>&1; echo "v108 -> $? $(tail -1 log_v108.txt)" >> ergebnis.txt; node $R/tools/test/v109.mjs > log_v109.txt 2>&1; echo "v109 -> $? $(tail -1 log_v109.txt)" >> ergebnis.txt; node $R/tools/test/v110.mjs > log_v110.txt 2>&1; echo "v110 -> $? $(tail -1 log_v110.txt)" >> ergebnis.txt; node $R/tools/test/v111.mjs > log_v111.txt 2>&1; echo "v111 -> $? $(tail -1 log_v111.txt)" >> ergebnis.txt; echo FERTIG >> ergebnis.txt; cat ergebnis.txt
