#!/bin/sh
# Gelände mit neuem Viertel in Endqualität (v110): sh gq.sh <0|1>. Reihe 0 = Gelände, Reihe 1 = Vordergrund und danach die freien Denkmal-Plätze. Macht nach Abbruch weiter.
cd /home/claude/w; P=bl/bin/python; v=$1; mkdir -p gneu
for x in dorfm:m:28 dorfn:n:28 dorfs:s:28 dorfb:b:28 dorfg:g:28 dorfl:l:18 dorfe:e:18; do s=$(echo $x | cut -d: -f1); k=$(echo $x | cut -d: -f2); pr=$(echo $x | cut -d: -f3)
  if [ $v = 0 ]; then [ -f gneu/${k}gel.png ] || { $P $s.py gelaende 0 $pr 2000 > gq_${k}0.log 2>&1 && mv ${k}gel.png gneu/; }
  else [ -f gneu/${k}gel_vorn.png ] || { $P $s.py gelaende 1 $pr 2000 > gq_${k}1.log 2>&1 && mv ${k}gel_vorn.png gneu/; }; fi; done
if [ $v = 1 ]; then for x in maschine:28 neon:28 schatten:28 blut:28 geist:28 lava:18 eis:18; do z=${x%%:*}; pr=${x##*:}; for w in 1 0; do [ -f frei_${z}_$w.png ] || $P denkplatz.py $z $w $pr 2000 > dp_${z}_$w.log 2>&1; done; done; fi
echo FERTIG > gq_fertig$v
