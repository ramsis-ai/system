cd /home/claude/b3; P=/home/claude/bl/bin/python
r(){ [ -f khd/$1_$2.png ] || { $P koenig.py $1 $2 14 960 t >>khd.log 2>&1; mv k_$1_$2.png khd/$1_$2.png; }; }
[ -f kdorf_gut.png ] || { $P dorfk.py dorf 5 22 1800 >>khd.log 2>&1; mv kdorf_5.png kdorf_gut.png; }
for s in 1 2 3 4 5; do r rathaus $s; done
for n in festung dojo schatz bib oper halle arena farm brunnen bank radio kino; do r $n 5; done; echo TEIL1 >>khd.log
pkill -CONT -f hd.sh; pkill -CONT -f "wild.py .* 960 t"; while ! grep -q FERTIG hd.log; do sleep 5; done
r radio 5; r bauplatz 1; for s in 1 2 3 4; do for n in festung bib oper halle arena dojo schatz farm brunnen bank radio kino; do r $n $s; done; done
$P dorfk.py buehne 14 2200 >>khd.log 2>&1; $P dorfk.py gelaende 0 28 2000 >>khd.log 2>&1; $P dorfk.py gelaende 1 28 2000 >>khd.log 2>&1; echo FERTIG >>khd.log
