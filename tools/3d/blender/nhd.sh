# Endqualität neon: im Arbeitsordner starten (dort liegen alle Dateien aus tools/3d/blender, sdf.so und die Umgebung bl/). Macht nach Abbruch weiter. Nur Stufen 1, 3 und 5: seit 23.12. gibt es 3 Level je Zeitalter.
cd "$(dirname "$0")"; mkdir -p nhd; P=bl/bin/python; L=nhd.log
r(){ [ -f nhd/$1_$2.png ] || { $P neon.py $1 $2 14 960 t >>$L 2>&1; mv n_$1_$2.png nhd/$1_$2.png; }; }
for n in rathaus festung dojo schatz bib oper halle arena farm brunnen bank radio kino; do r $n 5; done; for s in 1 3; do r rathaus $s; done; echo TEIL1 >>$L
r bauplatz 1; for s in 1 3; do for n in festung dojo schatz bib oper halle arena farm brunnen bank radio kino; do r $n $s; done; done
d(){ [ -f $1 ] || $P dorfn.py $2 $3 $4 $5 >>$L 2>&1; }
d nleute_3.png leute; d ngeher_3.png geher; d buehne_neon.png buehne 14 2200; d ngel.png gelaende 0 28 2000; d ngel_vorn.png gelaende 1 28 2000; $P neon.py punkte >>$L 2>&1; echo FERTIG >>$L
