cd /home/claude/w/helden
while pgrep -f "sh held23.sh" >/dev/null; do sleep 3; done
P=../bl/bin/python
$P reiter2.py knochen 5 32 960 t
$P reiter2.py tiger 2 32 960 t
$P tiere4.py phoenix 32 960 t
$P held2.py 5 32 960 t feder
$P reiter2.py spinne 3 32 960 t
$P held2.py 3 32 960 t haut
$P tiere4.py knochen,tiger,spinne 28 960 t
echo NEUFERTIG
