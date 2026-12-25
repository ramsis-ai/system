# Endqualität Ägypten (Stilprobe, nur Stufe 5): sh aehd.sh "rathaus dojo ..."
cd /home/claude/w/st; mkdir -p ../aehd; for n in $1; do bl/bin/python aegypt.py $n 5 18 960 t >/dev/null 2>&1 && mv ae_${n}_5.png ../aehd/${n}_5.png; done
