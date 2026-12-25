cd /home/claude/w/helden
while pgrep -f "sh boss3.sh" >/dev/null; do sleep 3; done
../bl/bin/python tiere4.py phoenix 30 960 t
echo PFERTIG
