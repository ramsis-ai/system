# warte.sh <Muster>: warten, bis der laufende Auftrag nicht mehr passt (höchstens 9,5 Minuten)
for i in $(seq 1 57); do tail -1 /home/claude/w/fertig.txt | grep -q "START.*$1" || break; sleep 10; done; tail -2 /home/claude/w/fertig.txt; date +%H:%M
