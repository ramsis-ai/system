#!/bin/bash
# halb.sh stop|weiter: hält nur die Render-Prozesse auf Kern 0 an (Maske 1), damit Tests einen Kern für sich haben
for p in $(pgrep -f "bl/bin/python"); do m=$(taskset -p $p | sed 's/.*: //'); [ "$m" = "1" ] && kill -$( [ "$1" = stop ] && echo STOP || echo CONT ) $p 2>/dev/null; done
