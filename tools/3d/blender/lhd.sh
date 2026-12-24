# Endqualität Lava (Zeitalter 8): im Arbeitsordner starten, macht nach Abbruch weiter. sh lhd.sh "rathaus dojo festung"
cd "$(dirname "$0")"; mkdir -p lhd; P=bl/bin/python; L=lhd.log
r(){ [ -f lhd/$1_$2.png ] || { $P lava.py $1 $2 ${PR:-18} 960 t >>$L 2>&1; mv l_$1_$2.png lhd/$1_$2.png; }; }
for n in $1; do case $n in bauplatz) r $n 1;; *) for s in 1 3 5; do r $n $s; done;; esac; done
