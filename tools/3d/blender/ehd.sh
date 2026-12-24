# Endqualität Eiszeit (Zeitalter 9): im Arbeitsordner starten, macht nach Abbruch weiter. sh ehd.sh "rathaus dojo festung"
cd "$(dirname "$0")"; mkdir -p ehd; P=bl/bin/python; L=ehd.log
r(){ [ -f ehd/$1_$2.png ] || { $P eis.py $1 $2 ${PR:-18} 960 t >>$L 2>&1; mv e_$1_$2.png ehd/$1_$2.png; }; }
for n in $1; do case $n in bauplatz) r $n 1;; *) for s in 1 3 5; do r $n $s; done;; esac; done
