# App-Einbau Zeitalter 9, Eiszeit (v104): einmal auf dem Zweig eiszeit ausführen, danach ein.py, hoehen.py und daempfen.py
import re,glob,json
R='/home/claude/system/'
def ed(f,L):
    t=open(R+f).read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:70]);t=t.replace(a,b)
    open(R+f,'w').write(t)
svg=open('/home/claude/w/abz9.svg.txt').read().strip()
t=open(R+'dorf.js').read()
a='''mitten im Vulkan."}\n];''';assert a in t
t=t.replace(a,a[:-3]+''',\n  {id: "eis", n: "Eiszeit", st: [1, 3, 5], licht: "#7fdcff", text: "Holz, Fell und blaues Eis unter dem Nordlicht."}\n];''').replace('"Geisterheer", "Lava"];','"Geisterheer", "Lava", "Eiszeit"];')
i=t.index('const FORM = [');j=t.index('`\n];',i);t=t[:j]+'`,\n  `'+svg+'`\n];'+t[j+4:]
L=json.dumps(json.load(open('/home/claude/w/efeuer.json')),separators=(',',':'));m=re.search(r'export const FEUER = \{',t);z=t.index('\n',m.end());zeile=t[m.start():z];assert zeile.rstrip().endswith('};'),zeile[-60:]
if 'eis:' not in zeile:t=t[:m.start()]+zeile.rstrip()[:-2]+', eis: '+L+'};'+t[z:]
open(R+'dorf.js','w').write(t)
ed('aufstieg.js',[
 ('lava: "#ff6a1e" };\n','lava: "#ff6a1e", eis: "#6fd2ff" };\n'),
 ('lava: "#8c7a74" }[this.art]','lava: "#8c7a74", eis: "#dcecf8" }[this.art]'),
 ('lava: 9 }[a]','lava: 9, eis: 12 }[a]'),
 ('// Glutfunken und Ascheflocken\n','''// Glutfunken und Ascheflocken
    else if (a === "eis") this.funken(1, () => Math.random() < .12 ? { x: rnd(-.5, .5), y: rnd(-.4, .3), vx: 0, vy: 0, g: 0, r: rnd(.003, .005), t: 0, d: rnd(.8, 1.6), f: "#bff0ff", licht: 1, sanft: 1 } : { x: rnd(-.75, .6), y: rnd(-.65, .05), vx: rnd(.02, .07), vy: rnd(.05, .11), g: 0, r: rnd(.003, .008), t: 0, d: rnd(4, 6), f: "#f4faff", al: .85, sanft: 1 }); // Schneeflocken und Eisglitzer
'''),
 ('lava: [[-4.3, -2.95], [4.3, -2.95], [4.5, -.45], [-4.5, -.45]] };','lava: [[-4.3, -2.95], [4.3, -2.95], [4.5, -.45], [-4.5, -.45]], eis: [[-4.3, -2.8], [4.3, -2.8], [4.5, -.3], [-4.5, -.3]] };'),
 ('lava: ["#ff7a2a"] };','lava: ["#ff7a2a"], eis: ["#ffc46a"] };'),
 ('else if (this.art === "lava") this.schlund = 0;','else if (this.art === "lava") this.schlund = 0; else if (this.art === "eis") this.polar = 0;'),
 ('if (art === "lava") this.schlund = 0;','if (art === "lava") this.schlund = 0; if (art === "eis") this.polar = 0;'),
 ('  // Flackern: Feuer am Gebäude','''  // Eiszeit: Beim Ausbau weht ein Nordlicht über das Dorf, dazu treibt eine Schneeböe durchs Bild
  nordlicht(dt) { if (this.polar == null || this.ruhig) return; const T = 5, t = this.polar += dt; if (t > T) { this.polar = null; return; } const c = this.c, s = this.s, k = Math.sin(t / T * Math.PI), B = this.w / s / 2 + .1, n = this.spar ? 36 : 72, b = B * 2 / n;
    this.vorhang ||= ["#4dffb8", "#4fd8ff", "#a07bff"].map(f => { const q = document.createElement("canvas"); q.width = 1; q.height = 64; const x = q.getContext("2d"), g = x.createLinearGradient(0, 0, 0, 64); g.addColorStop(0, f + "00"); g.addColorStop(.7, f + "aa"); g.addColorStop(.92, f); g.addColorStop(1, f + "00"); x.fillStyle = g; x.fillRect(0, 0, 1, 64); return q; });
    c.save(); c.globalCompositeOperation = "lighter"; for (let l = 0; l < (this.spar > 1 ? 1 : 3); l++) for (let i = 0; i < n; i++) { const x = -B + i * b, w = x * (3.1 + l) + t * (.9 + .25 * l) + l * 2, y = -.44 - .13 * l + .06 * Math.sin(w) + .025 * Math.sin(w * 2.7 + 1), h = .3 + .09 * Math.sin(x * 9 + t * 2.1 + l); c.globalAlpha = k * .34 * (.55 + .45 * Math.sin(x * 23 + t * 3 + l * 4) * Math.sin(x * 7 - t)); c.drawImage(this.vorhang[l], this.x + x * s, this.by + (y - h) * s, b * s + 1, h * s); } c.restore();
    if (Math.random() < dt * (this.spar ? 25 : 60) * k) this.funken(1, () => ({ x: rnd(-.9, .1), y: rnd(-.7, .2), vx: rnd(.5, .95), vy: rnd(.05, .2), g: 0, r: rnd(.003, .009), t: 0, d: rnd(1.4, 2.4), f: "#ffffff", al: .9, sanft: 1 })); }
  // Flackern: Feuer am Gebäude'''),
 ('this.ausbruch(dt);','this.ausbruch(dt); this.nordlicht(dt);'),
])
ed('base.js',[('["blut", "geist", "lava"].includes(Z.id)','["blut", "geist", "lava", "eis"].includes(Z.id)'),('{geist: "#a6f5cf", lava: "#ffa04a"}[Z.id]','{geist: "#a6f5cf", lava: "#ffa04a", eis: "#24405e"}[Z.id]')])
ed('style.css',[('#village[data-zeit=lava] .cloud{opacity:.22}','#village[data-zeit=lava] .cloud{opacity:.22}#village[data-zeit=eis] .cloud{opacity:.4}')])
for f in glob.glob(R+'*.js')+[R+'index.html']:
    t=open(f).read();n=t.replace('?v=103','?v=104');open(f,'w').write(n) if n!=t else 0
ed('app.js',[('const VERSION = "103";','const VERSION = "104";')]);v=open(R+'version.txt').read();assert '103' in v;open(R+'version.txt','w').write(v.replace('103','104'))
