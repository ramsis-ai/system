# App-Einbau Zeitalter 8, Lava (v103): einmal auf dem Zweig lava ausführen, danach hoehen.py und Lichtpunkte
import re,glob,json
R='/home/claude/system/'
def ed(f,L):
    t=open(R+f).read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:70]);t=t.replace(a,b)
    open(R+f,'w').write(t)
svg=open('/home/claude/w/abz8.svg.txt').read().strip()
t=open(R+'dorf.js').read()
a='''text: "Das vergessene Heer kehrt als Licht zurück."}\n];''';assert a in t
t=t.replace(a,a[:-3]+''',\n  {id: "lava", n: "Lava", st: [1, 3, 5], licht: "#ff7a2a", text: "Eine Schmiedeburg aus Basalt, mitten im Vulkan."}\n];''')
i=t.index('const FORM = [');j=t.index('`\n];',i);t=t[:j]+'`,\n  `'+svg+'`\n];'+t[j+4:]
L=json.dumps(json.load(open('/home/claude/w/lfeuer.json')),separators=(',',':'));m=re.search(r'export const FEUER = \{',t);z=t.index('\n',m.end());zeile=t[m.start():z];assert zeile.rstrip().endswith('};'),zeile[-60:]
if 'lava:' not in zeile:t=t[:m.start()]+zeile.rstrip()[:-2]+', lava: '+L+'};'+t[z:]
open(R+'dorf.js','w').write(t)
ed('aufstieg.js',[
 ('geist: "#5cffac" };\n','geist: "#5cffac", lava: "#ff6a1e" };\n'),
 ('geist: "#93a8a0" }[this.art]','geist: "#93a8a0", lava: "#8c7a74" }[this.art]'),
 ('blut: 7, geist: 7 }[a]','blut: 7, geist: 7, lava: 9 }[a]'),
 ('// Nebelschwaden und Geisterlichter\n','''// Nebelschwaden und Geisterlichter
    else if (a === "lava") this.funken(1, () => Math.random() < .25 ? { x: rnd(-.6, .6), y: rnd(-.5, -.1), vx: rnd(.01, .06), vy: rnd(.03, .07), g: 0, r: rnd(.003, .006), t: 0, d: rnd(3, 5), f: "#b8aaa6", al: .5, sanft: 1 } : { x: rnd(-.5, .5), y: rnd(-.05, .35), vx: rnd(-.05, .05), vy: rnd(-.2, -.07), g: 0, r: rnd(.003, .007), t: 0, d: rnd(1.4, 2.8), f: Math.random() < .3 ? "#ffe08a" : "#ff7a2a", licht: 1, sanft: 1 }); // Glutfunken und Ascheflocken
'''),
 ('geist: [[-3.86, -2.2], [3.96, -2.2], [4.02, -.02], [-3.9, -.02]] };','geist: [[-3.86, -2.2], [3.96, -2.2], [4.02, -.02], [-3.9, -.02]], lava: [[-4.3, -2.95], [4.3, -2.95], [4.5, -.45], [-4.5, -.45]] };'),
 ('geist: ["#5cffac"] };','geist: ["#5cffac"], lava: ["#ff7a2a"] };'),
 ('else if (this.art === "geist") this.heer = 0;','else if (this.art === "geist") this.heer = 0; else if (this.art === "lava") this.schlund = 0;'),
 ('if (art === "geist") this.heer = 0;','if (art === "geist") this.heer = 0; if (art === "lava") this.schlund = 0;'),
 ('  // Flackern: Feuer am Gebäude','''  // Lava: Beim Ausbau spuckt der Vulkan hinter dem Gebäude Glut und Rauch
  ausbruch(dt) { if (this.schlund == null || this.ruhig) return; const t = this.schlund += dt; if (t > 2.6) { this.schlund = null; return; } const k = Math.sin(Math.min(1, t / 2.6) * Math.PI), n = Math.random() < dt * (this.spar ? 40 : 95) * k ? 2 : 0; this.funken(n, () => { const l = Math.random() < .5 ? -1 : 1; return { x: l * rnd(.3, .38), y: rnd(-.06, 0), vx: rnd(-.22, .22), vy: rnd(-1.25, -.7) * (.6 + .4 * k), g: 1.3, r: rnd(.005, .013), t: 0, d: rnd(.9, 1.7), f: Math.random() < .35 ? "#ffe9a0" : Math.random() < .5 ? "#ff9a2a" : "#ff4a14", licht: 1 }; }); if (Math.random() < dt * 9 * k) this.funken(1, () => ({ x: (Math.random() < .5 ? -1 : 1) * rnd(.3, .4), y: rnd(-.35, -.2), vx: rnd(.01, .05), vy: rnd(-.16, -.08), g: 0, r: rnd(.04, .07), wr: 2.2, t: 0, d: 2.2, f: "#5a4e52", al: .3, sanft: 1 })); }
  // Flackern: Feuer am Gebäude'''),
 ('this.marsch(dt);','this.marsch(dt); this.ausbruch(dt);'),
])
ed('base.js',[
 ('Z.id === "blut" || Z.id === "geist" ? `<g class="birds" fill="${Z.id === "geist" ? "#a6f5cf" : "#1a0c14"}">','["blut", "geist", "lava"].includes(Z.id) ? `<g class="birds" fill="${{geist: "#a6f5cf", lava: "#ffa04a"}[Z.id] || "#1a0c14"}">'),
])
ed('style.css',[('#village[data-zeit=geist] .cloud{opacity:.3}','#village[data-zeit=geist] .cloud{opacity:.3}#village[data-zeit=lava] .cloud{opacity:.22}')])
for f in glob.glob(R+'*.js')+[R+'index.html']:
    t=open(f).read();n=t.replace('?v=102','?v=103');open(f,'w').write(n) if n!=t else 0
ed('app.js',[('const VERSION = "102";','const VERSION = "103";')]);v=open(R+'version.txt').read();assert '102' in v;open(R+'version.txt','w').write(v.replace('102','103'))
