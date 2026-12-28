// v108: Liga als Monatssaison, Studium (Einlesen, Stand, Tempo), XP ab einem Datum. node tools/test/v108.mjs (erfundene Daten)
import { liga, spieltage, tabelle, saisonTabelle, LIGEN, ligaLohn } from "/home/claude/system/fleiss.js";
import assert from "assert";
import { einlesen, themen, uebernimm, stand, tempo, tempoText, lage, semester, iso, abgleich, exportText } from "/home/claude/system/studium.js";
import { compute, normalize, xpAm } from "/home/claude/system/engine.js";
{
assert.deepEqual(spieltage("2027-01"), ["2027-01-04","2027-01-11","2027-01-18","2027-01-25"]);
assert.deepEqual(spieltage("2027-03"), ["2027-03-01","2027-03-08","2027-03-15","2027-03-22","2027-03-29"]);
assert.deepEqual(spieltage("2026-12"), ["2026-12-07","2026-12-14","2026-12-21","2026-12-28"]);
assert.deepEqual(spieltage("2027-01","2027-01-11").length, 3);
// künstliche Daten: ab 02.11.2026 jeden Tag XP, mit Steigerung f
const add=(d,n)=>{const x=new Date(d+"T12:00:00Z");x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)};
function mk(heute, f){ const log=[], days=[]; for(let d="2026-11-02", i=0; d<=heute; d=add(d,1), i++){ days.push({d,kxp:0}); log.push({d, xp: Math.round(f(d,i))}); } return {today: heute, log, tasks: [], days}; }
// gleichmäßig 100 XP am Tag
let L = liga(mk("2026-12-27", ()=>100), 12);
console.log("Probe", L.probe, L.key, L.tage, "st", L.st, "rest", L.rest, "restW", L.restW, "P", L.P);
console.log(L.L.map(x=>`${x.p}. ${x.n} ${x.xp}`).join(" | "));
console.log(L.W.map(x=>`${x.p}. ${x.n} ${x.xp}`).join(" | "));
assert(L.probe && L.V.length===0 && L.S.length===0 && L.tage.length===4 && L.st===2);
// Mitte Januar
L = liga(mk("2027-01-20", ()=>100), 18);
console.log("Jan", L.probe, L.key, "st", L.st, "rest", L.rest, "P", L.P, "V", L.V.map(w=>w.mo+":"+w.p));
console.log(L.L.map(x=>`${x.p}. ${x.n} ${x.xp}`).join(" | "));
assert(!L.probe && L.liga===0 && L.V.length===2 && L.st===2 && L.rest===12);
// stetige Steigerung: 1 % mehr je Tag → Aufstiege
for (const [name, f] of [["gleich", ()=>100], ["plus 0,5 % je Tag", (d,i)=>100*Math.pow(1.005,i)], ["plus 1 % je Tag", (d,i)=>100*Math.pow(1.01,i)], ["Wechsel gut/schwach je Monat", (d)=> (+d.slice(5,7))%2 ? 130 : 90]]) {
  L = liga(mk("2027-09-15", f), 12);
  console.log(name, "→ Liga", LIGEN[L.liga].n, "hoch", L.hoch, "Saisons:", L.S.map(s=>`${s.key.slice(5)}:${LIGEN[s.liga].n.slice(0,3)} P${s.p}${s.auf?"↑":s.ab?"↓":""}`).join(" "));
}
// Lohn
assert.deepEqual(ligaLohn({p:1,xp:10},{skins:[],extras:[]}), {essenz:40});
assert.deepEqual(ligaLohn({p:9,xp:0,erst:true,neu:1},{skins:[],extras:[]}), {essenz:80});
console.log("LIGA OK");
}
{
assert.equal(iso("28.01.2027"), "2027-01-28"); assert.equal(iso("5.2.27"), "2027-02-05"); assert.equal(iso("Anfang März"), ""); assert.equal(iso("31.02.2027"), "");
assert.deepEqual(themen("Kapitel A 6; Blätter K2–6 8; 3 Probeklausuren 12; Formeln (10); Rest: 4; Offenes"), [{n:"Kapitel A",bl:6},{n:"Blätter K2–6",bl:8},{n:"3 Probeklausuren",bl:12},{n:"Formeln",bl:10},{n:"Rest",bl:4},{n:"Offenes",bl:0}]);
const E = einlesen(`Art | Titel | Datum | Blöcke | Status
---|---|---|---|---
Prüfung | Fach Eins | 28.01.2027 | 45 | sicher (Datum), Blöcke grob | Themen: Kapitel A 6; Kapitel B 7; Übungen 2; Blätter 8; Probeklausuren 12; Formeln 10
Abgabe | Reflexion (ohne KI) | 21.01.2027 | 5 | sicher (Datum), Blöcke grob
Abgabe | Projektarbeit | 12.01.2027 | 22 | eigene Frist 07.01.2027; Gruppe
| Vortrag | Kurzvortrag (Gruppe) | 14.01.2027 | 3 | sicher |
Deadline | Auslandsplan | Anfang März | offen | offen
Deadline | Termin buchen | offen | 1 | offen
Quatsch ohne Spalten
Sonstwas | X | 1.1.2027 | 2 | a`);
console.log(JSON.stringify(E.T.map(t=>[t.art,t.n,t.d,t.e,t.bl,t.th.length,t.ki,t.gr,t.off,t.note])), E.unklar);
assert.equal(E.T.length, 6); assert.equal(E.unklar.length, 2);
const [p, b2, ev, po, pr, co] = E.T;
assert(p.art==="pruef" && p.d==="2027-01-28" && p.bl===45 && p.th.length===6 && p.note==="sicher (Datum), Blöcke grob");
assert(b2.ki===1 && b2.n==="Reflexion" && ev.e==="2027-01-07" && ev.gr===1 && po.art==="vortrag" && po.gr===1 && po.n==="Kurzvortrag");
assert(pr.d==="" && pr.bl===0 && pr.off===1 && pr.note==="Anfang März" && co.d==="" && co.bl===1 && co.off===1);
let n=0; const uid=()=>"u"+(++n);
let T = uebernimm([], E.T, uid); assert.equal(T.length, 6); const k0 = T[0].th[0].k;
T = uebernimm(T, einlesen("Prüfung | Fach Eins | 29.01.2027 | 50 | | Themen: Kapitel A 8; Neu 3").T, uid); assert.equal(T.length, 6); assert(T[0].d==="2027-01-29" && T[0].bl===50 && T[0].th[0].k===k0 && T[0].th.length===2);
// Stand und Tempo
const t = T[0], log = [{id:"1",d:"2026-12-28",a:"Lernblock (30 Min)",n:1,tu:t.id,th:k0},{id:"2",d:"2026-12-28",a:"Lernblock (30 Min)",n:2,tu:t.id,th:k0},{id:"3",d:"2026-12-29",a:"Lernblock (30 Min)",n:1,tu:t.id},{id:"4",d:"2026-12-29",a:"Lernblock (30 Min)",n:1}];
let st = stand(t, log); console.log(st.n, st.ziel, st.rest, st.S.map(s=>`${s.n}:${s.da}/${s.bl}`).join(" "));
assert(st.n===4 && st.ziel===50 && st.rest===46 && st.S.length===3 && st.S[0].da===3 && st.S[2].n==="Weiteres" && st.S[2].bl===39 && st.S[2].da===1);
let tp = tempo(t, st, "2027-01-01"); console.log(tp, tempoText(tp)); assert(tp.tage===28 && Math.abs(tp.amTag-2.3)<.01);
// ohne Themen: Stockwerke zu je 5
const ev2 = T.find(x=>x.n==="Projektarbeit"); st = stand(ev2, [{tu:ev2.id,n:7}]); console.log(st.S.map(s=>`${s.da}/${s.bl}`).join(" ")); assert(st.S.length===5 && st.S[0].da===5 && st.S[1].da===2 && st.S[4].bl===2);
tp = tempo(ev2, st, "2027-01-05"); console.log(tempoText(tp)); assert(tp.tage===3 && tp.rest===15 && tp.amTag===5);
tp = tempo(ev2, st, "2027-01-08"); assert(tp.ueber); console.log(tempoText(tp));
st = stand(co2(), []); function co2(){ return T.find(x=>x.n==="Termin buchen"); } assert(tempo(co2(), st, "2027-01-01")===null);
// offene Blockzahl wächst mit
const pr2 = T.find(x=>x.n==="Auslandsplan"); st = stand(pr2, [{tu:pr2.id,n:6}]); assert(st.ziel===0 && st.S.length===2 && st.S[1].da===1);
{ const e = einlesen("Prüfung | Fach Vier | KW 25 (21. bis 25.06.) | offen | FS27; offen, Tag noch nicht bekannt").T[0]; assert(e.d==="" && e.sem==="FS27" && e.off===1 && e.note==="KW 25 (21. bis 25.06.), offen, Tag noch nicht bekannt", JSON.stringify(e)); }
assert.equal(semester("2027-01-28"),"HS26"); assert.equal(semester("2027-03-01"),"FS27"); assert.equal(semester("2027-09-20"),"HS27"); assert.equal(semester("2028-02-10"),"HS27");
const D = {studium:{t:T}, termine:{pruef:[{id:"p1",d:"2027-01-29",n:"von Hand"},{id:"st_alt",d:"2027-03-03",n:"alt"}],ab:""}, log};
abgleich(D); console.log(D.termine.pruef); assert.equal(D.termine.pruef.length, 1);
T.push({id:"x9",art:"pruef",n:"Fach Drei",d:"2027-02-10",e:"",bl:34,th:[],done:""}); abgleich(D); assert(D.termine.pruef.length===2 && D.termine.pruef[1].id==="st_x9");
const L = lage(D, "2026-12-30"); console.log("Bedarf", Math.round(L.bedarf), "zuletzt", L.zuletzt, "eng", L.eng, "ohne", L.ohne);
console.log(exportText(D, "2026-12-30").split("\n").slice(0,4).join("\n"));
console.log("STUDIUM OK");
}
{
const D = normalize({actions:[{name:"Mentalist-Folge geschaut",skill:"Geist",type:"Mentalist",xp:10,gold:0,custom:true},{name:"Im Kino gewesen",skill:"Geist",type:"Kino",xp:15,gold:0,custom:true}],
  log:[{id:"1",d:"2026-12-20",a:"Mentalist-Folge geschaut",n:2},{id:"2",d:"2027-01-02",a:"Mentalist-Folge geschaut",n:2},{id:"3",d:"2027-01-02",a:"Im Kino gewesen",n:1},{id:"4",d:"2027-01-02",a:"Vorlesung besucht",n:1}]});
const m = D.actions.find(a=>a.name.startsWith("Mentalist")); assert.deepEqual(m.xpAb,["2027-01-01",5]); assert.equal(xpAm(m,"2026-12-31"),10); assert.equal(xpAm(m,"2027-01-01"),5);
const c = compute(D,"2027-01-03"); const x = Object.fromEntries(c.extra.log.map(r=>[r.id,r.xp])); console.log(x); assert.deepEqual(x,{1:20,2:10,3:20,4:10}); // v111: Kinobesuch ab 2027 20 XP (vorher 15)
{ const k = D.actions.find(a => a.name === "Im Kino gewesen"); assert.deepEqual(k.xpAb, ["2027-01-01", 20]); assert.equal(xpAm(k, "2026-12-31"), 15); }
// von Hand geändert: gilt für alle, bleibt so
const D2 = normalize({...D, actions: D.actions.map(a=>a.name.startsWith("Mentalist")?{...a,xp:8,xpAb:0}:a)}); assert.equal(xpAm(D2.actions.find(a=>a.name.startsWith("Mentalist")),"2027-02-01"),8);
console.log("XP OK");
}
console.log("V108 OK");
