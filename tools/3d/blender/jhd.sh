# Endqualität Samurai-Welt: im Arbeitsordner starten (dort liegen alle Dateien aus tools/3d/blender, sdf.so und die Umgebung bl/). Macht nach Abbruch weiter. Nur Stufen 1, 3 und 5.
# sh jhd.sh "rathaus dojo"   einzelne Gebäude,   sh jhd.sh   alles samt Umgebung (rund 80 s je Gebäudebild bei 960 px)
cd "$(dirname "$0")"; mkdir -p jhd; P=${P:-../bl/bin/python}; L=jhd.log
r(){ [ -f jhd/$1_$2.png ] || { $P samurai.py $1 $2 ${PR:-14} 960 t >>$L 2>&1; mv j_$1_$2.png jhd/$1_$2.png; }; }
N=${1:-rathaus festung dojo schatz bib oper halle arena farm brunnen bank radio kino akad wunder}
for n in $N; do for s in 5 3 1; do r $n $s; done; done; r bauplatz 1; echo GEBAEUDE >>$L
[ -n "$1" ] && exit 0
d(){ [ -f $1 ] || $P dorfj.py $2 $3 $4 $5 >>$L 2>&1; }
d jleute_3.png leute; d jgeher_3.png geher; d jgel.png gelaende 0 28 2000; d jgel_vorn.png gelaende 1 28 2000; d buehne_samurai.png buehne 14 2200; echo FERTIG >>$L
