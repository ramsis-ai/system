# Endqualität Blutmond (Zeitalter 6): im Arbeitsordner starten, macht nach Abbruch weiter. sh bhd.sh "rathaus dojo festung"
cd "$(dirname "$0")"; mkdir -p bhd; P=bl/bin/python; L=bhd.log
r(){ [ -f bhd/$1_$2.png ] || { $P blut.py $1 $2 ${PR:-14} 960 t >>$L 2>&1; mv b_$1_$2.png bhd/$1_$2.png; }; }
for n in $1; do case $n in bauplatz) r $n 1;; *) for s in 1 3 5; do r $n $s; done;; esac; done
