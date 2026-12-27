#!/bin/bash
# arbeitet jobs2/*.sh der Reihe nach ab, neue Aufträge jederzeit möglich
cd /home/claude/w; export FREI=1
while true; do j=$(ls jobs2/*.sh 2>/dev/null | head -1); if [ -z "$j" ]; then sleep 5; continue; fi
b=$(basename $j .sh); echo "START $b $(date +%H:%M:%S)" >> jobs2/log.txt; bash $j > jobs2/fertig/$b.log 2>&1; echo "ENDE $b $? $(date +%H:%M:%S)" >> jobs2/log.txt; mv $j jobs2/fertig/; done
