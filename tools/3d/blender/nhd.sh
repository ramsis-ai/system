cd /home/claude/w/nq; P=../bl/bin/python
r(){ [ -f nhd/$1_$2.png ] || { $P neon.py $1 $2 14 960 t >>nhd.log 2>&1; mv n_$1_$2.png nhd/$1_$2.png; }; }
[ -f ndorf_gut.png ] || { $P dorfn.py dorf 5 20 1800 >>nhd.log 2>&1; mv ndorf_5.png ndorf_gut.png; }
for n in rathaus festung dojo schatz bib oper halle arena farm brunnen bank radio kino; do r $n 5; done; for s in 1 2 3 4; do r rathaus $s; done; echo TEIL1 >>nhd.log
r bauplatz 1; for s in 1 2 3 4; do for n in festung dojo schatz bib oper halle arena farm brunnen bank radio kino; do r $n $s; done; done
$P dorfn.py leute >>nhd.log 2>&1; $P dorfn.py geher >>nhd.log 2>&1; $P dorfn.py buehne 14 2200 >>nhd.log 2>&1; $P dorfn.py gelaende 0 28 2000 >>nhd.log 2>&1; $P dorfn.py gelaende 1 28 2000 >>nhd.log 2>&1; $P neon.py punkte >>nhd.log 2>&1; echo FERTIG >>nhd.log
