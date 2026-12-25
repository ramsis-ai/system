cd /home/claude/w
while pgrep -f "sh ehd.sh" >/dev/null; do sleep 3; done
rm -f ehd/rathaus_5.png ehd/dojo_5.png ehd/festung_5.png ehd/bib_5.png
sh ehd.sh "rathaus dojo festung bib"
P=bl/bin/python
$P dorfe.py gelaende 0 18 2000 >umg9.log 2>&1
$P dorfe.py gelaende 1 18 2000 >>umg9.log 2>&1
$P dorfe.py leute 32 300 >>umg9.log 2>&1
$P dorfe.py geher 32 160 >>umg9.log 2>&1
$P dorfe.py buehne 18 2200 >>umg9.log 2>&1
echo FERTIG >>umg9.log
