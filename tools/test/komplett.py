# Komplett-Test: bedient jeden sichtbaren Knopf und jedes Feld auf Laptop und Handy an mehreren Tagen, sucht Skriptfehler, kaputte Texte (undefined, NaN) und zu breite Bereiche.
# python komplett.py [max. Klicks je Lauf]   (nutzt e2e.py aus /home/claude/t)
import sys
MAXK=int(sys.argv[1]) if len(sys.argv)>1 else 900
src=open('/home/claude/t/e2e.py').read()
pre=src[:src.index('    fr=mk(True)')].replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True)
D0["log"]=[{"id":"Q%d"%i,"d":"2026-%s"%(["11-28","12-05","12-12","12-19","12-21","12-22"][i%6]),"a":["Lernblock (30 Min)","Krafttraining","Mundart (10 Min)","Tagesplanung gemacht","Dehnen (10 Min)","Podcast gehört","Vortrag geübt + aufgenommen"][i%7],"n":1+i%2,"t":"1%d:15"%(i%9),"note":["","Notiz"][i%2]} for i in range(170)]
D0["tasks"]+=[{"id":"u1","t":"Überfällig A","due":"2026-12-10","done":""},{"id":"u2","t":"Bücher","due":"2026-12-24","done":"","subs":[{"id":"s%d"%i,"t":"Buch %d"%i,"d":""} for i in range(3)]},{"id":"u3","t":"Blumen","due":"2026-12-23","rep":"1d","sched":"2026-12-23","done":""},{"id":"u4","t":"Ohne Frist","due":"","done":""}]
D0["inv"]={"essenz":2000,"seelen":60,"deko":["Deko: Laterne","Deko: Kirschbaum"],"pets":["p_katze","m_pferd"]};D0["spend"]=[{"id":"s1","d":"2026-12-20","what":"Monster","amt":2.5,"cat":"Sonstiges"}]
D0["coc"]["accts"][0]["mods"].update(ck=1,cwl=1);D0["coc"]["warAt"]=now-3600000
D0["kinoNew"]=[{"title":"Testfilm","start":"2026-12-24"}];D0["lib"]=[{"id":"l1","cat":"serie","title":"Serie A","status":"laufend","season":2,"ep":3},{"id":"l2","cat":"film","title":"Dune","status":"möchte","kino":"2026-12-26"},{"id":"l3","cat":"buch","title":"Buch X","status":"laufend","prog":"20"}]
D0["yg"]={"2027":{"from":"2026-12-21","goals":[{"id":"g1","ic":"💪","title":"Fit","area":"koerper","acts":["Krafttraining"],"target":3,"and":[{"acts":["__food"],"target":6}],"wk":{},"ms":[{"t":"E%d"%i,"d":""} for i in range(12)]}]}}
D0["body"]={"weights":[{"d":"2026-12-%02d"%i,"kg":70-i*.02} for i in range(10,22)],"food":[{"d":"2026-12-%02d"%i,"kcal":2100} for i in range(15,22)],"steps":[{"d":"2026-12-%02d"%i,"steps":7000+i*100,"goal":9000} for i in range(15,22)],"sleep":[{"d":"2026-12-22","start":"23:40","end":"07:10","min":440,"score":81}],"at":"2026-12-22"}
D0["cal"]={"ev":[{"d":"2026-12-23","t":"Termin","s":"14:00","e":"15:00","c":"Arbeit"}],"at":"2026-12-23","stale":0}
S={"doc":{"data":json.dumps(D0)''')
exec(pre+r'''
    START=json.dumps(S["doc"]);fehl=[]
    PRUEF="""()=>{const o=[],W=document.documentElement.clientWidth;if(document.documentElement.scrollWidth>W+1)o.push('Seite breiter als Bildschirm: '+document.documentElement.scrollWidth+'/'+W);
      const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode()){const t=w.currentNode.data,p=w.currentNode.parentElement;if(/\\bundefined\\b|\\bNaN\\b|\\[object Object\\]|Invalid Date/.test(t)&&!/SCRIPT|STYLE/.test(p.tagName)&&p.offsetParent)o.push('Text kaputt in #'+(p.closest('[id]')||{}).id+': '+t.trim().slice(0,80))}
      document.querySelectorAll('.band *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+3&&!e.closest('svg')&&e.offsetParent){let q=e.parentElement,ok=0;while(q&&q!==document.body){const s=getComputedStyle(q);if(/auto|scroll|hidden|clip/.test(s.overflowX)){ok=1;break}q=q.parentElement}if(!ok)o.push('ragt raus: '+e.tagName+'.'+e.className+' in #'+(e.closest('[id]')||{}).id)}});return [...new Set(o)].slice(0,8)}"""
    KLICK="""(done)=>{const vis=e=>e.offsetParent||e.closest('svg')&&e.getClientRects().length;const sig=e=>e.tagName+'#'+e.id+'|'+Object.entries(e.dataset).map(x=>x.join('=')).join(',').replace(/[0-9a-z]{9,}/g,'*')+'|'+(e.textContent||'').trim().slice(0,24).replace(/\\\\d+/g,'0');
      document.querySelectorAll('input,textarea').forEach(e=>{if(!e.offsetParent||e.value&&e.type!=='number')return;if(e.type==='number'||e.inputMode==='decimal'||e.inputMode==='numeric')e.value='5';else if(/^(text|search|)$/.test(e.type)||e.tagName==='TEXTAREA')e.value='Test'});
      const seen=new Set(done),L=[...document.querySelectorAll('button,summary,[role=button],[data-act],.tab,a[data-k],select,input[type=checkbox]')].filter(e=>vis(e)&&!e.disabled&&!e.dataset.rest&&!/outBtn|loginBtn|impBtn|expBtn/.test(e.id)&&!/abmelden|importieren|exportieren|Datei/i.test(e.textContent));
      const top=document.querySelector('#bau:not([hidden]),.modal.on,#awake.on');const M=top?L.filter(e=>top.contains(e)):L;const e=M.find(x=>!seen.has(sig(x)));if(!e)return null;const s=sig(e);
      if(e.tagName==='SELECT'){e.selectedIndex=(e.selectedIndex+1)%e.options.length;e.dispatchEvent(new Event('change',{bubbles:true}))}else e.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true}));return s}"""
    NUR=sys.argv[2:] ;
    for geraet,(w,h,k) in {"Laptop":(1280,800,{}),"Handy":(390,844,dict(is_mobile=True,has_touch=True,user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)")),"Tablet":(820,1180,dict(is_mobile=True,has_touch=True,user_agent="Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X)"))}.items():
        if (NUR and geraet not in NUR) or (not NUR and geraet=="Tablet"):continue  # Tablet nur auf Wunsch: python komplett.py 900 Tablet
        for zeit in("2026-12-23T11:00:00","2026-12-23T21:30:00","2027-01-01T09:00:00","2027-01-12T18:00:00"):
            S["doc"]=json.loads(START);S["ver"]+=1;errs.clear()
            c=b.new_context(viewport={"width":w,"height":h},locale="de-DE",timezone_id="Europe/Zurich",service_workers="block",**k);c.expose_function("st",st)
            c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
            c.add_init_script("(()=>{const D=Date,o=D.parse('%s+01:00')-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}};window.open=()=>null;navigator.clipboard&&(navigator.clipboard.writeText=async()=>{})})()"%zeit)
            g=c.new_page();letzt=[""];F=[]
            g.on("pageerror",lambda e:F.append(("Skriptfehler",letzt[0][:90],str(e)[:160])));g.on("dialog",lambda d:d.accept("5" if d.type=="prompt" else None))
            g.goto("http://127.0.0.1:8123/index.html");g.wait_for_timeout(1500)
            if zeit.startswith("2027") and g.locator("#awake.on").count():g.evaluate("document.querySelector('[data-relic]').click();document.querySelector('#awOk').click()");g.wait_for_timeout(400)
            for o in g.evaluate(PRUEF):F.append(("Anzeige","Start",o))
            if zeit.endswith("11:00:00"):g.screenshot(path=f"/home/claude/t/k_{geraet}.png",full_page=True)
            done=[];n=0;t0=time.time()
            while n<MAXK and time.time()-t0<150:
                s=g.evaluate(KLICK,done)
                if s is None:
                    if g.evaluate("()=>{const t=document.querySelector('#bau:not([hidden]),.modal.on,#awake.on');if(!t)return false;t.id==='bau'?t.hidden=true:t.classList.remove('on');return true}"):continue
                    break
                letzt[0]=s;done.append(s);n+=1;g.wait_for_timeout(35)
                if "data-bau" in s or "bau=" in s or g.locator("#bau:not([hidden])").count():
                    try:g.wait_for_selector("#bau:not(.lauf)",state="attached",timeout=15000);g.evaluate("document.querySelector('#bauX')?.click()")
                    except Exception as e:F.append(("Ausbau hängt",s,""))
                if n%12==0:
                    for o in g.evaluate(PRUEF):F.append(("Anzeige","nach "+s[:70],o))
            g.wait_for_timeout(900);d=data()
            if len(d["log"])<100:F.append(("Daten","",f"nur {len(d['log'])} Einträge"))
            if not g.evaluate("/Gespeichert/.test(document.querySelector('#sync').textContent)"):F.append(("Speichern","",g.inner_text("#sync")))
            if "2026-12-23T11" in zeit:g.screenshot(path=f"/home/claude/t/k2_{geraet}.png",full_page=True)
            U=[];[U.append(x) for x in F if (x[0],x[2]) not in [(y[0],y[2]) for y in U]];B_=sorted({x.split('|')[0].split('#')[-1] for x in done if '#' in x and x.split('|')[0].split('#')[-1]});print(f"{geraet} {zeit}: {n} Bedienungen, {len(d['log'])} Einträge, {len(U)} Befunde");[print("   ",x) for x in U[:14]];fehl+=U;c.close()
    b.close();print("KOMPLETT OK" if not fehl else f"BEFUNDE: {len(fehl)}")
''')
