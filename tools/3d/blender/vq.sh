#!/bin/sh
# Vorschau der Gelände mit neuem Viertel: sh vq.sh <0|1> skript:kürzel ...
cd /home/claude/w; v=$1; shift
for x in "$@"; do s=${x%%:*}; k=${x##*:}; bl/bin/python $s.py gelaende $v 4 900 > v_$k$v.log 2>&1; if [ $v = 0 ]; then mv ${k}gel.png v_${k}gel.png; else mv ${k}gel_vorn.png v_${k}gel_vorn.png; fi; done; echo FERTIG > v_fertig$v
