# Lädt fertige Bilder von Higgsfield. python3 -I hol.py <Liste> <Zielordner> <Sitzungsprotokoll.jsonl>
# Die Liste hat je Zeile "<Dateiname ohne Endung> <Auftragsnummer>". Die Adressen der Ergebnisse stehen nach jobs_wait im Sitzungsprotokoll, von dort liest sie dieses Skript.
import re, subprocess, os, sys
p = sys.argv[3]; n = os.path.getsize(p); f = open(p, 'rb'); f.seek(max(0, n - 12_000_000)); t = f.read().decode('utf-8', 'ignore'); ok = 0
for z in open(sys.argv[1]):
    if z.startswith('#') or not z.strip(): continue
    name, j = z.split(); z2 = os.path.join(sys.argv[2], name + '.png')
    if not os.path.exists(z2):
        m = re.search(r'https://d8j0ntlcm91z4\.cloudfront\.net/[A-Za-z0-9_]+/hf_\d+_\d+_' + j + r'\.png', t)
        if not m: print('fehlt', name); continue
        subprocess.run(['curl', '-s', '-o', z2, m.group(0)], check=True)
    ok += os.path.getsize(z2) > 100000
print('geladen', ok)
