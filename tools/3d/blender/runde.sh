#!/bin/bash
# Eine Runde der Nachtwache: Läufer prüfen (bei Bedarf neu starten), Fertiges exportieren, committen, pushen, Stand zeigen
cd /home/claude/w
pgrep -f "bash laeufer.sh" >/dev/null || { (nohup setsid nice -n 19 taskset -c 1 bash laeufer.sh >/dev/null 2>&1 &); echo "Läufer 1 neu gestartet"; }
pgrep -f "bash laeufer2.sh" >/dev/null || { (nohup setsid nice -n 19 taskset -c 0 bash laeufer2.sh >/dev/null 2>&1 &); echo "Läufer 2 neu gestartet"; }
n=$(bash export_neu.sh); echo "$n"
cd /home/claude/system
if [ -n "$(git status --short)" ]; then node --check begleiter.js && node --check app.js && git add -A && git commit -qm "Fertig gerendert:${n#neu:}"; git log -1 --oneline; fi
[ "$(git rev-parse HEAD)" != "$(git rev-parse origin/alltag 2>/dev/null)" ] && { timeout 90 git push -q origin alltag 2>&1 | grep -i error; git fetch -q origin alltag 2>/dev/null; }
echo "offen: $(ls /home/claude/w/jobs/*.sh /home/claude/w/jobs2/*.sh 2>/dev/null | wc -l) Aufträge · $(tail -1 /home/claude/w/jobs/log_stufen.txt | cut -c1-40) · $(date +%H:%M)"
