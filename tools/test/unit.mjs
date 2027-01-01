import fs from "fs"; import assert from "assert";
const d="/home/claude/t/";for(const f of["merge","engine"])fs.copyFileSync(`/home/claude/system/${f}.js`,d+f+".mjs");fs.copyFileSync("/home/claude/system/kombo.js",d+"kombo.js"); // engine.js lädt die Combos (v145)
const {merge3,compareCopy}=await import(d+"merge.mjs"),{normalize}=await import(d+"engine.mjs");
const c=x=>JSON.parse(JSON.stringify(x));
const B=normalize({log:[{id:"a",d:"2026-12-20",a:"Mundart",n:1},{id:"b",d:"2026-12-20",a:"X"}],inv:{essenz:100,seelen:0,deko:["Laterne"]},jokers:["2026-12-01"],tasks:[{id:"t",t:"T",due:"2026-12-22",done:""}],
 coc:{accts:[{id:"1",name:"M",mods:{bau:1},builders:[{end:0,what:""},{end:0,what:""}],plan:[]}]}});
const L=c(B),R=c(B);L.log.push({id:"l"});L.log=L.log.filter(x=>x.id!="b");L.inv.essenz=150;L.coc.accts[0].builders[0].end=5;L.tasks[0].done="2026-12-22";L.inv.deko.push("Laterne");L.jokers.push("2026-12-22");
R.log.push({id:"r"});R.inv.essenz=70;R.coc.accts[0].builders[1].end=9;R.tasks[0].due="2026-12-23";R.inv.deko.push("Banner");R.jokers.push("2026-12-22");
const M=merge3(B,L,R);
assert.deepEqual(M.log.map(x=>x.id).sort(),["a","l","r"]);assert.equal(M.inv.essenz,120);assert.deepEqual(M.coc.accts[0].builders.map(b=>b.end),[5,9]);
assert.equal(M.tasks[0].done,"2026-12-22");assert.equal(M.tasks[0].due,"2026-12-23");assert.equal(M.inv.deko.length,3);assert.equal(M.jokers.length,2);
// Vergleich: Sicherung voll, aktueller Stand verloren + neu
const now=Date.now(),bak=c(B);bak.log.push({id:"n",d:"2026-12-21",t:"20:00",a:"Vortrag",n:1,note:"x"});bak.coc.accts[0]={...bak.coc.accts[0],league:20,rankN:24,plan:[{t:"Inferno",g:5}],builders:[{end:now+9e7,what:"King"},{end:now-1000,what:"alt"}]};bak.coc.done={1:{"rk:2026-12-21":4}};
bak.spend=[{id:"s",d:"2026-12-21",what:"Monster",amt:2,cat:"Sonstiges"}];bak.yg={2027:{goals:[{id:"g",title:"Fit",ms:Array.from({length:12},(_,i)=>({t:"e"+i,d:""})),wk:{}}],from:"2026-12-21"}};bak.wish={...bak.wish,star:["p1"],price:{p1:20}};bak.sleep={...bak.sleep,days:{"2026-12-21":{wake:"07:00"}}};bak.tasks[0].done="2026-12-21";bak.plans={"2026-12-21":{ids:[]}};bak.buys=[{id:"j",d:"2026-12-21",p:150}];bak.srbaiLog=[{d:"2026-12-21",h:"Schlaf",s:[5,5,6,7],avg:5.7}];
const cur=c(B);cur.log.push({id:"new",d:"2026-12-22",a:"Neu"});cur.coc.done={1:{"ck:2026-12-22":1}};
const it=compareCopy(cur,normalize(bak));console.log(it.map(x=>[x.on?"x":" ",x.g,x.t].join(" | ")).join("\n"));
it.filter(x=>x.on).forEach(x=>x.fn(cur));
assert(cur.log.some(x=>x.id=="new")&&cur.log.some(x=>x.id=="n"));assert.equal(cur.coc.done[1]["ck:2026-12-22"],1);assert.equal(cur.coc.accts[0].builders[0].what,"King");
assert.equal(compareCopy(cur,normalize(bak)).filter(x=>x.on).length,0);assert.equal(cur.yg[2027].goals[0].ms.length,12);assert.equal(cur.coc.accts[0].league,20);
assert.equal(compareCopy(bak,bak).length,0);
// Dorf: gezeigte Stufen und Meistersterne bei zwei Geräten (v93)
const m2=await import(d+"merge.mjs"),G=(k,u,s)=>{const x=c(B);x.ui={...x.ui,geb:{k,u,s}};return x};
assert.deepEqual(m2.merge3(G(2027,0,{bib:2}),G(2027,0,{bib:4,oper:2}),G(2027,1,{bib:3,farm:2})).ui.geb,{k:2027,u:1,s:{bib:4,oper:2,farm:2}});
assert.deepEqual(m2.merge3(G(0,2,{bib:7}),G(0,2,{bib:8}),G(2027,0,{})).ui.geb,{k:2027,u:0,s:{}});
const st=(L,e)=>{const x=c(B);x.ui={...x.ui,sterne:L};x.inv.essenz=e;return x},s1={id:"2027-bib-1",e:10,d:"x"},s2={id:"2027-bib-2",e:10,d:"x"},b0=st([],100),l0=st([s1,s2],120),r0=st([s1],110),mm=m2.sterneAusgleich(b0,l0,r0,m2.merge3(b0,l0,r0));
assert.equal(mm.inv.essenz,120);assert.equal(mm.ui.sterne.length,2);
// Zeitraum: Summe der Jahre ergibt alles, Unterziele zählen mit
fs.writeFileSync(d+"stand.mjs",fs.readFileSync("/home/claude/system/stand.js","utf8").replace(/\.\/engine\.js\?v=\d+/,"./engine.mjs").replace(/\.\/fleiss\.js\?v=\d+/,"/home/claude/system/fleiss.js"));const S=await import(d+"stand.mjs"),E=await import(d+"engine.mjs");
const D=normalize({log:[...Array(40)].map((_,i)=>({id:"x"+i,d:i<25?"2026-12-10":"2027-01-05",a:i%2?"Lernblock (30 Min)":"Krafttraining",n:1})),tasks:[{id:"t",t:"T",due:"2027-01-04",done:"2027-01-04",subs:[{id:"s",t:"x",d:"2026-12-31"}]}]});
const X=E.compute(D,"2027-01-12").extra,z=(a,b)=>E.zeitraum(X,a,b).xp;assert.equal(Math.round(z("","2027-01-01")+z("2027-01-01")),Math.round(X.totalXP));
const g=S.gebaeude(X,"2027-01-01"),f=id=>g.find(b=>b.id===id);assert(f("bib").raw>=1&&f("bib").lvl<=f("rathaus").lvl);assert.equal(f("schatz").raw,S.gebaeude(X,"2027-01-01").find(b=>b.id==="schatz").raw);
assert.deepEqual([0,1,2,3,4,6,7,15,30,99].map(S.sterneVon),[0,0,1,1,2,3,3,7,15,15]);assert.deepEqual([4,5,6].map(S.sternTeile),[{kreis:1,schein:-1,funken:-1},{kreis:1,schein:1,funken:-1},{kreis:1,schein:1,funken:1}]);assert.equal(S.sternName(15),"Göttlich 3");assert.equal(S.FARBEN.length*3,15);assert.equal(S.sternName(12),"Diamant 3");
assert.equal(S.umlandZiel([1,1,0,0]),1);assert.equal(S.umlandZiel([2,2,1,0]),2);assert.equal(S.umlandZiel([1,0,0]),0);assert.equal(S.umlandZiel([]),0);
const C={2026:{g:{bib:[7,9]}},2027:{g:{bib:[5,14]}},2028:{g:{bib:[5,8]}}};assert.deepEqual(S.rekord(C,"bib",2028),{jahr:2027,stufe:5,sterne:7,wert:705});assert.equal(S.rekord(C,"bib",2027),null);assert.equal(S.wimpel(C,"bib",2027,0),1);

// Ab 2027: erst Rathaus, dann Maximum, dann Sterne. Preise nach eigenem Tempo.
const jahr=(f,extraA=[])=>{const L=[];let i=0;const d0=new Date("2026-11-02T12:00:00Z");for(let t=0;t<424;t++){const d=new Date(+d0+t*864e5).toISOString().slice(0,10),k=d<"2027"?1:f;
 const add=(a,n)=>L.push({id:"y"+i++,d,a,n});add("Lernblock (30 Min)",1.25*k);if(t%4==0)add("Krafttraining",k);if(t%8==3)add("Ausdauertraining",k);if(t%4)add("Ernährungsgewohnheit gehalten",k);if(t%7==2)add("Vortrag geübt + aufgenommen",k);add("Tagesplanung gemacht",2.5*k);if(t%4==1)add("Podcast gehört",k)}
 return E.compute(normalize({log:L}),"2027-12-31").extra},zeile=x=>S.gebaeude(x,"2027-01-01","2028-01-01").filter(b=>!b.lock);
for(const f of[.5,1,1.5]){const G=zeile(jahr(f)),r=G.find(b=>b.id==="rathaus");console.log("Tempo",f,G.map(b=>b.id+" "+b.lvl+"/"+b.sterne).join(", "));G.forEach(b=>{assert(b.lvl<=r.lvl);assert(b.sterne>=0&&b.sterne<=15);assert(!(b.sterne===0&&b.voll&&b.pct<0))});assert.equal(r.sterne,0)}
const n1=zeile(jahr(1)).find(b=>b.id==="halle").sterne,n5=zeile(jahr(.5)).find(b=>b.id==="halle").sterne,n15=zeile(jahr(1.5)).find(b=>b.id==="halle").sterne;assert(n5<n1&&n1<n15&&n1>=10);
// Unter dem Rathaus gibt es keine Sterne: nur Lernen, dann bleibt die Halle bei 0
const nur=E.compute(normalize({log:[...Array(200)].map((_,i)=>({id:"z"+i,d:"2027-01-"+String(1+i%28).padStart(2,"0"),a:"Lernblock (30 Min)",n:1}))}),"2027-02-01").extra,GN=S.gebaeude(nur,"2027-01-01");assert.equal(GN.find(b=>b.id==="halle").sterne,0);assert.equal(GN.find(b=>b.id==="halle").lvl,1);assert(GN.find(b=>b.id==="bib").lvl<=GN.find(b=>b.id==="rathaus").lvl);
// v106: neue Felder dürfen zwischen zwei Geräten nichts verlieren (Prüfungstermine, Ideen, Schalter, abgeholte Belohnungen)
{const N=x=>normalize(x),b1=N({}),l1=N({termine:{pruef:[{id:"a",d:"2027-01-25",n:"A"}],ab:"2027-01-14"},ideen:[{id:"i1",d:"2027-01-02",t:"eins"}],equip:{zmount:"n"},evClaim:{"lv:2027:1":{d:"2027-01-02",t:"x"}}}),r1=N({termine:{pruef:[{id:"b",d:"2027-02-03",n:""}],ab:""},ideen:[{id:"i2",d:"2027-01-03",t:"zwei"}],equip:{zpet:"0"},evClaim:{"pfad:2027:1":{d:"2027-01-03",l:{essenz:60}}}}),m1=m2.merge3(b1,l1,r1);
assert.deepEqual(m1.termine.pruef.map(p=>p.id).sort(),["a","b"]);assert.equal(m1.termine.ab,"2027-01-14");assert.deepEqual(m1.ideen.map(i=>i.t).sort(),["eins","zwei"]);assert.equal(m1.equip.zmount,"n");assert.equal(m1.equip.zpet,"0");assert.deepEqual(Object.keys(m1.evClaim).sort(),["lv:2027:1","pfad:2027:1"]);
const alt=N({equip:{pet:"p_ei"}});assert.equal(alt.equip.zpet,"");assert.deepEqual(alt.termine,{pruef:[],ab:""});assert.deepEqual(alt.ideen,[]);}
console.log("unit ok");
