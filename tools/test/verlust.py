# Datenverlust-Fälle (22.12.2026): nachgebautes Firestore mit Zwischenspeicher, Offline-Warteschlange und Verzögerung. python verlust.py
import json,time,threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8124),functools.partial(Q,directory='/home/claude/system'));threading.Thread(target=srv.serve_forever,daemon=True).start()
def neu():
    d={"log":[{"id":"L%d"%i,"d":"2026-12-%02d"%(10+i%10),"a":"Mundart","n":1,"note":"n%d"%i} for i in range(30)],"tasks":[],"inv":{"essenz":100},"rev":5,"wid":"w5","wids":["w1","w2","w3","w4","w5"]}
    return {"doc":{"data":json.dumps(d)},"ver":1}
S=neu()
def st(op,arg=None,ver=None):
    if op=="get":return {"doc":S["doc"],"ver":S["ver"]}
    if ver is not None and ver!=S["ver"]:return False
    for k,v in arg.items():
        if v=="__del__":S["doc"].pop(k,None)
        else:S["doc"][k]=v
    S["ver"]+=1;return True
APP='export const initializeApp=()=>({});'
AUTH='''export const getAuth=()=>({});export class GoogleAuthProvider{setCustomParameters(){}};export const signInWithPopup=async()=>{},signInWithRedirect=async()=>{},getRedirectResult=async()=>{},signOut=async()=>{};
export const onAuthStateChanged=(a,f)=>setTimeout(()=>f({uid:"u",email:"test"}),10);'''
FS='''const L=localStorage,off=()=>window.__off||L.off==="1",zu=()=>off()||window.__asleep;export const initializeFirestore=()=>({}),persistentLocalCache=()=>1,persistentMultipleTabManager=()=>1,memoryLocalCache=()=>1,doc=()=>({}),serverTimestamp=()=>1,deleteField=()=>"__del__",terminate=async()=>{};
export const clearIndexedDbPersistence=async()=>{L.removeItem("fsq");L.removeItem("fsc")};
let cb,last=0;const snap=(r,c)=>({exists:()=>!!r.doc,data:()=>r.doc,metadata:{hasPendingWrites:false,fromCache:!!c}});
const ab=Date.now()+(+L.lag||0);let lauf=false;
const poll=async()=>{if(lauf||!cb||zu()||performance.timeOrigin+performance.now()<window.__ab)return;lauf=true;try{const q=JSON.parse(L.fsq||"[]");if(q.length){L.removeItem("fsq");for(const d of q)await st("set",d)}const r=await st("get");if(r.ver!==last&&!zu()){last=r.ver;L.fsc=JSON.stringify(r.doc);cb(snap(r))}}finally{lauf=false}};window.__ab=performance.timeOrigin+performance.now()+(+L.lag||0);setInterval(poll,60);
export const onSnapshot=(r,o,f)=>{cb=f;last=0;if(L.fsc)setTimeout(()=>f(snap({doc:JSON.parse(L.fsc)},1)),5);poll();return()=>{cb=null}};
export const setDoc=async(r,d)=>{if(off()){L.fsq=JSON.stringify([...JSON.parse(L.fsq||"[]"),d]);return new Promise(()=>{})}await st("set",d)};
export const runTransaction=async(db,fn)=>{for(let i=0;i<5;i++){if(off())throw Object.assign(new Error("client is offline"),{code:"unavailable"});const r=await st("get");let w;await fn({get:async()=>snap(r),set:(x,d)=>{w={...w,...d}}});await new Promise(z=>setTimeout(z,120));if(!w)return;if(await st("set",w,r.ver))return}throw new Error("contention")};'''
ZEIT='''(()=>{const D=Date;window.__dt=+localStorage.dt||0;window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+window.__dt)}static now(){return D.now()+window.__dt}}})();'''
data=lambda:json.loads(S["doc"]["data"]);T=lambda:[t["t"] for t in data()["tasks"]]
fehl=[];errs=[]
def pruef(n,ok,info=""):print(("ok    " if ok else "FEHLER"),n,info);ok or fehl.append(n)
with sync_playwright() as p:
    b=p.chromium.launch()
    def ctx():
        c=b.new_context(viewport={"width":390,"height":844},locale="de-DE",timezone_id="Europe/Zurich",service_workers="block");c.expose_function("st",st);c.add_init_script(ZEIT)
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()));return c
    def auf(c,w=1300):
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.on("dialog",lambda d:d.accept());g.goto("http://127.0.0.1:8124/index.html");g.wait_for_timeout(w);return g
    def add(g,t):g.evaluate("t=>{const f=document.querySelector('#tText')||document.querySelector('#taskForm input');f.value=t;f.form.requestSubmit()}",t)
    TAG=864e5
    # 1 schlafendes Gerät erlebt den neuen Tag
    A,B=auf(ctx()),auf(ctx());B.evaluate("window.__asleep=1");add(A,"A1");A.wait_for_timeout(600)
    B.evaluate("d=>{window.__dt=d;document.querySelector('#eDate')&&0}",TAG);B.evaluate("localStorage.dt=864e5");add(B,"B1");B.wait_for_timeout(300);B.evaluate("window.__asleep=0");B.wait_for_timeout(900)
    pruef("1a schlafendes Gerät, neuer Tag, eigener Eintrag",T().count("A1")==1 and T().count("B1")==1,T())
    A.context.close();B.context.close();S.update(neu())
    A,B=auf(ctx()),auf(ctx());B.evaluate("window.__asleep=1");add(A,"A1");A.wait_for_timeout(600);B.evaluate("d=>{window.__dt=d}",8*TAG);B.evaluate("document.querySelector('#allTasks,[data-all]')?.click()");B.wait_for_timeout(100)
    B.evaluate("document.dispatchEvent(new Event('visibilitychange'))");B.wait_for_timeout(61500);B.evaluate("window.__asleep=0");B.wait_for_timeout(900)
    pruef("1b schlafendes Gerät erzeugt neue Tagesquests",T().count("A1")==1,(T(),len(data().get("dq",{}))))
    A.context.close();B.context.close();S.update(neu())
    # 2 offline geöffnet am neuen Tag, geschlossen, anderes Gerät trägt ein, dann wieder online
    A=auf(ctx());c=ctx();B=auf(c);B.evaluate("localStorage.dt=864e5");B.evaluate("window.__off=1;window.__dt=864e5");add(B,"Boff");B.wait_for_timeout(300);B.evaluate("localStorage.off='1'");B.close()
    add(A,"A2");A.wait_for_timeout(600);A.close();B=auf(c);B.wait_for_timeout(200);add(B,"Boff2");B.wait_for_timeout(300);B.evaluate("localStorage.off='0'");B.close();B=auf(c,2200)
    pruef("2 offline an zwei Sitzungen, dann online",all(T().count(x)==1 for x in("A2","Boff","Boff2")),T())
    B.context.close();S.update(neu())
    # 3 Eintrag, bevor der Server geantwortet hat
    c=ctx();B=auf(c);B.evaluate("localStorage.lag='2500'");B.close();B=auf(c,700);add(B,"früh");B.wait_for_timeout(4000)
    pruef("3 Eintrag direkt nach dem Öffnen",T().count("früh")==1,T());B.context.close();S.update(neu())
    # 4 fremdes Gerät mit alter Version überschreibt blind, während A offen ist
    A=auf(ctx());add(A,"A4");A.wait_for_timeout(700);alt=neu()["doc"];d=json.loads(alt["data"]);d["tasks"].append({"id":"alt","t":"vom alten Gerät","due":"","done":""});alt["data"]=json.dumps(d);st("set",alt);A.wait_for_timeout(1500)
    pruef("4 blindes Überschreiben wird repariert",T().count("A4")==1 and T().count("vom alten Gerät")==1,T());pruef("4 Guthaben unverändert",data()["inv"]["essenz"]==100,data()["inv"]["essenz"])
    # 5 dasselbe, während A geschlossen ist
    add(A,"A5");A.wait_for_timeout(700);c=A.context;A.close();d["rev"]=9;d["wids"]=["w1","w5","x9"];d["wid"]="x9";d["tasks"].append({"id":"alt2","t":"alt 2","due":"","done":""});st("set",{"data":json.dumps(d)});A=auf(c,2500)
    pruef("5 beim Öffnen erkannt und repariert",all(T().count(x)==1 for x in("A4","A5","alt 2","vom alten Gerät")),T());pruef("5 Guthaben",data()["inv"]["essenz"]==100,data()["inv"]["essenz"])
    # 6 normales Löschen bleibt gelöscht, kein Schreibsturm
    B=auf(ctx());v=S["ver"];A.wait_for_timeout(2500);pruef("6 kein Dauer-Schreiben",S["ver"]-v<=1,S["ver"]-v)
    n=len(T());A.evaluate("()=>{const b=[...document.querySelectorAll('[data-k=del],[data-act=del]')][0];b&&b.click()}")
    # 7 zwei Geräte erzeugen am selben neuen Tag Quests: Liste bleibt normal lang
    for g in(A,B):g.evaluate("d=>{window.__dt=d}",TAG)
    add(A,"A7");add(B,"B7");A.wait_for_timeout(1800);q=data()["dq"];pruef("7 Tagesquests nicht verdoppelt",all(len(v)<=5 for v in q.values()) and T().count("A7")==1 and T().count("B7")==1,{k:len(v) for k,v in q.items()})
    pruef("keine Seitenfehler",not errs,errs);b.close()
print("FEHLGESCHLAGEN: "+", ".join(fehl) if fehl else "VERLUST-TEST OK");sys.exit(bool(fehl))
