#!/bin/sh
# Alle Testläufe: sh tools/test/alle.sh
# Das Repo ($R) ergibt sich aus dem Ort dieses Skripts, der Arbeitsordner ($T) liegt daneben (Vorgabe <Repo>/../t, anders mit T=/pfad sh tools/test/alle.sh).
# Mehrere Läufe nebeneinander (N, Vorgabe 3; N=1 = alle nacheinander wie früher). Jeder Lauf bekommt einen eigenen Ordner $T/w/<name> und einen eigenen Port ab 8200, deshalb kommen sie sich nicht in die Quere.
# In den Testdateien stehen die festen Pfade /home/claude/system und /home/claude/t und der Port 8123. Beim Kopieren werden sie umgeschrieben, die Dateien im Repo bleiben, wie sie sind.
# Scheitert ein Lauf, wird er am Ende einmal allein wiederholt. Beide Ergebnisse stehen in ergebnis.txt, damit ein wackliger Test auffällt.
# Während des Laufs nichts rendern und nichts Rechenintensives nebenher, sonst laufen einzelne Tests in die Zeitgrenze.
R=${R:-$(cd "$(dirname "$0")/../.." && pwd)}; T=${T:-$(dirname "$R")/t}; N=${N:-3}; mkdir -p "$T/w"; export R T; A=$(date +%s)
cat > "$T/ein.sh" <<'X'
# ein.sh <Port> <Name> <Zeitgrenze> <Datei> [Argumente]
P=$1; n=$2; z=$3; f=$4; shift 4; W="$T/w/$n"; mkdir -p "$W"
for q in "$R"/tools/test/*.py "$R"/tools/test/*.mjs; do sed "s#/home/claude/system#$R#g;s#/home/claude/t#$W#g;s#8123#$P#g" "$q" > "$W/$(basename "$q")"; done; cd "$W" || exit 1
case $f in *.mjs) node "$f" "$@" > "$T/log_$n.txt" 2>&1;; *) timeout "$z" python3 "$f" "$@" > "$T/log_$n.txt" 2>&1;; esac; e=$?
echo "$n -> $e $(tail -1 "$T/log_$n.txt" | cut -c1-160)" >> "$T/ergebnis.txt"; exit 0
X
# Die langen Läufe zuerst, damit am Ende keiner allein übrig bleibt
L="komplett 3000 komplett.py
year 1200 year.py $R
klick 1200 klick.py $R
hoch3 1200 hoch.py 3
hoch8 1200 hoch.py 8"
for t in zeitalter studium rubrik v128 neustart v122 v121 inv v118 v132 boss2 v119 v126 dorfextras alltag saison fleiss v117 v123 v131 v116 v115 festung verlust ruhm schlaf trank ck weg watch boss stufen vorboten etappe fahrplan schnell schalter reitwolf rbspaet gewinn loot paare tiefe bereiche liga v120 v124 v125 v127 v129 v130 v133 v134 v147 v146 v145 v145b v144 v143 v143b v142 v141 v141a v140 v140l v139 v138 v137 v136 v135 e2e; do L="$L
$t 1200 $t.py"; done
for t in unit v108 v109 v110 v111 v112 v113 v114; do L="$L
$t 300 $t.mjs"; done
for t in v115 v116 v121; do L="$L
${t}m 300 $t.mjs"; done
: > "$T/ergebnis.txt"; echo "$L" | awk '{print 8200+NR, $0}' > "$T/liste.txt"
xargs -P "$N" -L 1 sh "$T/ein.sh" < "$T/liste.txt"
F=$(grep -v -- '-> 0 \|-> 0$' "$T/ergebnis.txt" | cut -d' ' -f1)
for n in $F; do echo "Wiederholung allein:" >> "$T/ergebnis.txt"; grep "^[0-9]* $n " "$T/liste.txt" | xargs -L 1 sh "$T/ein.sh"; done
echo "Dauer: $((($(date +%s)-A)/60)) Minuten mit $N nebeneinander" >> "$T/ergebnis.txt"; echo FERTIG >> "$T/ergebnis.txt"; cat "$T/ergebnis.txt"
