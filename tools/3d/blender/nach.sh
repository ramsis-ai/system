#!/bin/sh
# nach.sh <name>...: fertige Figur aus st/ holen und Hintergrund setzen
cd /home/claude/w; for w in $*; do cp st/fig_$w.json st/fig_$w.npy st/fig_${w}_fl.npy .; [ -f st/fig_${w}_d.npy ] && cp st/fig_${w}_d.npy .; bl/bin/python fignach.py $w .026 2>&1 | grep -i error; done
