#!/bin/sh
# Akademie in Endqualität, freigestellt: sh akhd.sh   (macht nach Abbruch weiter). Ziel akhd/<zeit>/akad_<stufe>.png
cd "$(dirname "$0")"; P=bl/bin/python; L=akhd.log
r(){ z=$1; st=$2; mkdir -p akhd/$z; [ -f akhd/$z/akad_$st.png ] && return; if [ $z = wild ]; then $P akad3.py b $st ${PR:-14} 960 t >>$L 2>&1 && mv ak_b_$st.png akhd/$z/akad_$st.png; else $P akadb.py $z $st ${PR:-14} 960 t >>$L 2>&1 && mv ak_${z}_$st.png akhd/$z/akad_$st.png; fi; echo "$z $st $(date +%H:%M:%S)" >> akhd.fertig; }
for st in 1 3 4; do r wild $st; done
for z in ${ZEITEN:-koenig maschine neon schatten blut geist lava eis}; do for st in 1 3 5; do r $z $st; done; done; echo ENDE >> akhd.fertig
