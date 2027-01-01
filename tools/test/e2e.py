import json,time,threading,http.server,functools,copy,datetime
from playwright.sync_api import sync_playwright
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/system')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(Q,directory='/home/claude/system'));threading.Thread(target=srv.serve_forever,daemon=True).start()
now=int(time.time()*1000)
def mk(full):
    d={"log":[{"id":"L%d"%i,"d":"2026-12-%02d"%(10+i%10),"a":"Mundart","n":1,"note":"n%d"%i} for i in range(30)],"tasks":[{"id":"t1","t":"Statistik lernen","due":"2026-12-22","done":""}],"inv":{"essenz":100}}
    if full:
        d["log"]+=[{"id":"V%d"%i,"d":"2026-12-21","a":"Vortrag geübt + aufgenommen","n":1,"t":"20:0%d"%i,"note":""} for i in range(3)]
        d["tasks"][0]["done"]="2026-12-21"
        d["coc"]={"accts":[{"id":"a1","name":"Testhaupt","main":True,"rankN":24,"league":22,"mods":{"bau":1,"rank":1},"plan":[{"t":"Inferno","g":5000000,"ty":"bau"}],"builders":[{"end":now+9e7,"what":"King","dur":3000},{"end":now-3600000,"what":"alt","dur":100}]+[{"end":0,"what":""}]*6}],"done":{},"events":[]}
    return d
S={"doc":{"data":json.dumps(mk(False)),"bak0":{"d":"2026-12-20","n":30,"data":json.dumps(mk(False))},"bak1":{"d":"2026-12-21","n":33,"data":json.dumps(mk(True))}},"ver":1}
DEL="__del__"
def st(op,arg=None,ver=None):
    if op=="get": return {"doc":S["doc"],"ver":S["ver"]}
    if op=="set":
        if ver is not None and ver!=S["ver"]: return False
        for k,v in arg.items():
            if v==DEL: S["doc"].pop(k,None)
            else: S["doc"][k]=v
        S["ver"]+=1; return True
APP='export const initializeApp=()=>({});'
AUTH='''export const getAuth=()=>({});export class GoogleAuthProvider{setCustomParameters(){}};export const signInWithPopup=async()=>{},signInWithRedirect=async()=>{},getRedirectResult=async()=>{},signOut=async()=>{};
export const onAuthStateChanged=(a,f)=>setTimeout(()=>f({uid:"u",email:"test"}),10);'''
FS='''const off=()=>window.__off;export const initializeFirestore=()=>({}),persistentLocalCache=()=>1,persistentMultipleTabManager=()=>1,doc=()=>({}),serverTimestamp=()=>1,deleteField=()=>"__del__",clearIndexedDbPersistence=async()=>{};
let cb,last=0;const snap=r=>({exists:()=>!!r.doc,data:()=>r.doc,metadata:{hasPendingWrites:false,fromCache:false}});
const poll=async()=>{if(cb&&!off()&&!window.__asleep){const r=await st("get");if(r.ver!==last&&!window.__asleep){last=r.ver;cb(snap(r));}}};setInterval(poll,60);
export const onSnapshot=(r,o,f)=>{cb=f;last=0;poll();return()=>{cb=null}};
export const setDoc=async(r,d)=>{await st("set",d)};
export const runTransaction=async(db,fn)=>{for(let i=0;i<5;i++){if(off())throw Object.assign(new Error("client is offline"),{code:"unavailable"});const r=await st("get");let w;await fn({get:async()=>snap(r),set:(x,d)=>{w=d}});await new Promise(z=>setTimeout(z,150));if(!w)return;if(await st("set",w,r.ver)){if(window.__ack){window.__ack=0;throw Object.assign(new Error("unavailable"),{code:"unavailable"})}return}}throw new Error("contention")};'''
errs=[]
def data(): return json.loads(S["doc"]["data"])
with sync_playwright() as p:
    b=p.chromium.launch()
    def dev(ls=None,**k):
        c=b.new_context(viewport={"width":390,"height":844},locale="de-DE",timezone_id="Europe/Zurich",service_workers="block",**k); c.expose_function("st",st)
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        c.add_init_script("try{localStorage.setItem('sys_abend',new Date().toLocaleDateString('sv-SE'))}catch(e){}")  # Tagesabschluss-Fenster (ab 20 Uhr) gilt als schon gezeigt, sonst hängen die Tests von der Uhrzeit ab
        if ls: c.add_init_script("if(!localStorage.sys_t){localStorage.sys_t=1;localStorage.sys_bak=%s}"%json.dumps(ls))
        c.clock.install(time="2026-12-30T12:00:00+01:00")  # feste Uhr, die weiterläuft: Die Testdaten sind aus dem Prolog, ab 01.01.2027 läge sonst das Fenster zum Saisonstart davor
        g=c.new_page(); g.on("pageerror",lambda e:errs.append(str(e))); g.on("dialog",lambda d:d.accept())
        g.goto("http://127.0.0.1:8123/index.html"); g.wait_for_timeout(1500); return g
    fr=mk(True); fr["spend"]=[{"id":"s1","d":"2026-12-21","what":"Monster","amt":2,"cat":"Sonstiges"}]
    A=dev(json.dumps({"d":"2026-12-21T22:00:00Z","n":33,"data":json.dumps(fr)}),user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)")
    B=dev()
    ks=[k for k in S["doc"] if k.startswith("dev_")]; print("dev copies",[S["doc"][k]["name"] for k in ks]); assert len(ks)==1
    assert [x["d"] for x in S["doc"]["rett"]["list"]]==["2026-12-20","2026-12-21"]
    print("baks",S["doc"]["bak0"]["d"],S["doc"]["bak1"]["d"]); assert S["doc"]["bak1"]["d"]=="2026-12-21"
    # schnell nacheinander tippen + gleichzeitig auf zweitem, schlafendem Geraet
    def add(g,t): g.evaluate("t=>{const f=document.querySelector('#tText')||document.querySelector('#taskForm input');f.value=t;f.form.requestSubmit()}",t)
    add(A,"A1");A.wait_for_timeout(60);add(A,"A2");A.wait_for_timeout(170);add(A,"A3");A.wait_for_timeout(1500)
    T=[t["t"] for t in data()["tasks"]];print(T);assert all(x in T for x in["A1","A2","A3"])
    B.wait_for_timeout(300);B.evaluate("window.__asleep=1");add(A,"A4");A.wait_for_timeout(800);add(B,"B1");B.wait_for_timeout(1200);B.evaluate("window.__asleep=0");B.wait_for_timeout(800)
    T=[t["t"] for t in data()["tasks"]];print(T);assert T.count("A4")==1 and T.count("B1")==1
    # offline, App zu, anderes Geraet speichert, wieder auf
    B.evaluate("window.__off=1");add(B,"Boff");B.wait_for_timeout(400);print(B.inner_text("#sync"));add(A,"A5");A.wait_for_timeout(700);B.reload();B.wait_for_timeout(2000)
    T=[t["t"] for t in data()["tasks"]];print(T);assert T.count("A5")==1 and T.count("Boff")==1
    # Schreiben kam an, Fehler gemeldet
    B.evaluate("window.__ack=1");add(B,"Back");B.wait_for_timeout(900);add(B,"B2");B.wait_for_timeout(1500);T=[t["t"] for t in data()["tasks"]];assert T.count("Back")==1 and T.count("B2")==1
    assert B.evaluate("localStorage.sys_pend")is None
    # Vergleichen
    det=B.locator("#restore").locator("xpath=ancestor::details");det.locator("summary").first.click();B.wait_for_timeout(700);print(B.inner_text("#restore"))
    det.scroll_into_view_if_needed();B.locator("#restore .cprow").first.scroll_into_view_if_needed();B.screenshot(path="/home/claude/t/1.png")
    B.locator("#restore .cprow",has_text="iPhone").locator("[data-cmp]").click();B.wait_for_timeout(300);print(B.inner_text("#restore"));B.locator(".cpt").scroll_into_view_if_needed();B.screenshot(path="/home/claude/t/2.png")
    n0=len(data()["log"]);B.locator("[data-cmpok]").click();B.wait_for_timeout(1500);d=data();T=[t["t"] for t in d["tasks"]]
    assert len(d["log"])==n0+3 and d["coc"]["accts"][0]["builders"][0]["what"]=="King" and len(d["spend"])==1 and all(x in T for x in["A1","A5","Boff","B2"]),(len(d["log"]),T)
    print(B.inner_text("#restore")[:900]);
    A.wait_for_timeout(400);assert "Testhaupt" in A.locator("#cocBody").text_content()
    # Accounts speichern behaelt Liga und Plan
    B.evaluate("document.querySelector('[data-cocset]').click();document.querySelector('[data-cocsetok]').click()");B.wait_for_timeout(1000);a=data()["coc"]["accts"][0];assert a["league"]==22 and len(a["plan"])==1
    # Rueckgaengig nimmt nur die eine Aenderung zurueck
    B.evaluate("document.querySelector('#cocBody [data-coctog],#cocBody [data-cocc]').click()");B.wait_for_timeout(500);add(A,"A6");A.wait_for_timeout(900);B.evaluate("document.querySelector('#undoBtn')?.click()");B.wait_for_timeout(1200)
    d=data();assert "A6" in [t["t"] for t in d["tasks"]];print("done",d["coc"]["done"],"size",len(json.dumps(S["doc"]))//1024)
    print("errs",errs);assert not errs;b.close();print("E2E OK")
