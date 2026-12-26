cd /home/claude/w
for t in drachenkind echse baer eule dampfross krabbe geist koloss flug drohne wolf panther welpe blutross fledermaus knochen knochenkatze skorpion phoenix tiger yeti adler feuerdrache ross fuchs eisdrache; do for s in 2 3; do FREI=1 STUFE=$s bl/bin/python regung4.py $t 36 12 400 >> jobs/log_stufen.txt 2>&1; echo "FERTIG $t s$s $(date +%H:%M)" >> jobs/log_stufen.txt; done; done
