cd /home/claude/w/helden
while pgrep -f "sh heldhd.sh" >/dev/null; do sleep 3; done
for i in 2 3 1; do ../bl/bin/python held2.py $i 40 1100 t; done
echo H23FERTIG
