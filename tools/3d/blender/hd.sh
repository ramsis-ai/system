cd /home/claude/b3
for s in 1 2 3 4; do for n in rathaus festung bib oper halle arena dojo schatz farm brunnen bank radio kino; do [ -f hd/${n}_$s.png ] || { /home/claude/bl/bin/python wild.py $n $s 14 960 t >>hd.log 2>&1; mv w_${n}_$s.png hd/${n}_$s.png; }; done; done; echo FERTIG >>hd.log
