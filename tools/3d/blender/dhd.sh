# Denkmäler in Endqualität, Stufen 0 bis 12, freigestellt: sh dhd.sh "gipfel baum redner" (macht nach Abbruch weiter, Ziel dhd/)
cd "$(dirname "$0")"; mkdir -p dhd; P=bl/bin/python; L=dhd.log
for n in $1; do for s in ${2:-0 1 2 3 4 5 6 7 8 9 10 11 12}; do [ -f dhd/${n}_$s.png ] || { $P denkmal.py $n $s ${PR:-18} 960 t >>$L 2>&1; mv d_${n}_$s.png dhd/${n}_$s.png; }; done; done
