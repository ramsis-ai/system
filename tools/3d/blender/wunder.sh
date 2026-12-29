# Wunderkammer (v116) in Endqualität, alle neun Zeitalter: im Arbeitsordner starten, macht nach Abbruch weiter. sh wunder.sh  (27 Bilder, rund 15 Minuten auf 4 Kernen)
# Danach: Bilder aus whd/ als img/<zeit>/hd/wunder_<st>.webp (960, Qualität 80) und img/<zeit>/wunder_<st>.webp (480, Qualität 84) ablegen, python hoehen.py <repo>, python wkpunkte.py feuer_wunder.json
cd "$(dirname "$0")"; mkdir -p whd; P=${P:-../bl/bin/python}; L=whd.log
r(){ [ -f whd/$3_wunder_$4.png ] || { $P $1.py wunder $4 ${PR:-14} 960 t >>$L 2>&1; mv $2_wunder_$4.png whd/$3_wunder_$4.png; }; }
for s in 1 3 4; do r wild w wild $s; done
for z in "koenig k koenig" "maschine m maschine" "neon n neon" "schatten s schatten" "blut b blut" "geister g geist" "lava l lava" "eis e eis"; do set -- $z; for s in 1 3 5; do r $1 $2 $3 $s; done; done; echo FERTIG >>$L
