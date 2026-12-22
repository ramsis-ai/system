import fs from "fs"; import assert from "assert";
const d="/home/claude/t/";for(const f of["merge","engine"])fs.copyFileSync(`/home/claude/system/${f}.js`,d+f+".mjs");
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
assert.equal(compareCopy(bak,bak).length,0);console.log("unit ok");
