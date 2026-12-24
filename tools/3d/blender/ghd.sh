# Endqualität Geisterheer (Zeitalter 7): im Arbeitsordner starten, macht nach Abbruch weiter. sh ghd.sh "rathaus dojo festung"
cd "$(dirname "$0")"; mkdir -p ghd; P=bl/bin/python; L=ghd.log
r(){ [ -f ghd/$1_$2.png ] || { $P geister.py $1 $2 ${PR:-18} 960 t >>$L 2>&1; mv g_$1_$2.png ghd/$1_$2.png; }; }
for n in $1; do case $n in bauplatz) r $n 1;; *) for s in 1 3 5; do r $n $s; done;; esac; done
