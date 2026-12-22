cd /home/claude/b3; mkdir -p frei
for s in 1 2 3 4; do for n in rathaus bib oper halle arena dojo schatz farm brunnen bank radio kino festung; do [ -f frei/${n}_$s.png ] || { /home/claude/bl/bin/python wild.py $n $s 28 480 t >>nacht.log 2>&1; mv w_${n}_$s.png frei/${n}_$s.png; }; done; done
for x in c b d; do [ -f frei/fest_${x}_1.png ] || { /home/claude/bl/bin/python wild.py fest_$x 1 28 480 t >>nacht.log 2>&1; mv w_fest_${x}_1.png frei/fest_${x}_1.png; }; done
/home/claude/bl/bin/python wild.py dorf 4 56 1500 >>nacht.log 2>&1; cp dorf_4.png frei/dorf_4.png; /home/claude/bl/bin/python wild.py dorf 1 56 1500 >>nacht.log 2>&1; echo FERTIG >>nacht.log
