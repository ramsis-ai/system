#!/bin/bash
# Exportiert alles Fertige, das noch nicht in der App liegt: Tier-Stufen (36 Bilder vollständig) und Reitbilder. Aufruf: bash export_neu.sh
cd /home/claude/w; R=/home/claude/system; neu=""
for f in bewegt/*_s[23]_035.png; do [ -f "$f" ] || continue; t=$(basename $f _035.png); n=$(ls bewegt/${t}_[0-9][0-9][0-9].png | wc -l)
  if [ "$n" -eq 36 ] && [ ! -f $R/img/tiere/${t}_i.webp ]; then nice python3 app_tiere.py $t $R > /dev/null 2>&1 && neu="$neu $t"; fi; done
for f in held/*_m.png; do n=$(basename $f _m.png); k=${n/_stand/}; [ -f held/$n.png ] || continue
  if [ ! -f $R/img/held/$k.webp ] && [ $(( $(date +%s) - $(stat -c %Y $f) )) -gt 20 ]; then nice python3 app_held.py $R $n > /dev/null 2>&1 && neu="$neu $k"; fi; done
[ -n "$neu" ] && python3 app_liste.py $R > /dev/null; echo "neu:$neu"
