cd /home/claude/b3; P=/home/claude/bl/bin/python
while ! grep -q FERTIG khd.log; do sleep 5; done
r(){ [ -f mhd/$1_$2.png ] || { $P maschine.py $1 $2 14 960 t >>mhd.log 2>&1; mv m_$1_$2.png mhd/$1_$2.png; }; }
for s in 5 1 2 3 4; do for n in rathaus festung dojo schatz bib oper halle arena farm brunnen bank radio kino; do r $n $s; done; [ $s = 5 ] && echo TEIL1 >>mhd.log; done; r bauplatz 1
$P dorfm.py buehne 14 2200 >>mhd.log 2>&1; $P dorfm.py gelaende 0 28 2000 >>mhd.log 2>&1; $P dorfm.py gelaende 1 28 2000 >>mhd.log 2>&1; $P dorfm.py dorf 5 20 1800 >>mhd.log 2>&1; mv mdorf_5.png mdorf_gut.png; echo FERTIG >>mhd.log
