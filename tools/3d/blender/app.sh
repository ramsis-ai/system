cd /home/claude/w
while pgrep -f "sh neu.sh" >/dev/null; do sleep 3; done
bl/bin/python heldapp.py 1,2,3,4,5 32 900
echo APPFERTIG
