# Protokoll des Entfernten: gestrichene Aufgabe zählt danach nicht mehr als fehlend, Zusammenführen bleibt heil. python weg.py
src=open('/home/claude/t/e2e.py').read();pre=src[:src.index('    fr=mk(True)')]
exec(pre+'''
    A=dev(user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)");B=dev()
    def add(g,t): g.evaluate("t=>{const f=document.querySelector('#tText');f.value=t;f.form.requestSubmit()}",t)
    add(A,"Weg damit");A.wait_for_timeout(700);add(B,"bleibt");B.wait_for_timeout(700)
    id=[t["id"] for t in data()["tasks"] if t["t"]=="Weg damit"][0];alt=S["doc"]["data"]
    r=A.evaluate("""id=>{const b=[...document.querySelectorAll('[data-id],[data-t]')].filter(e=>e.outerHTML.includes(id));const x=document.querySelector(`[data-task="${id}"][data-k=del]`)||[...document.querySelectorAll('button')].find(e=>e.closest('li')&&/Weg damit/.test(e.closest('li').textContent)&&/✕/.test(e.textContent));x.click();return x.outerHTML}""",id);A.wait_for_timeout(900)
    d=data();print(r[:120],[t["t"] for t in d["tasks"]],d["weg"]);assert len(d["weg"])==1 and d["weg"][0]["dev"].startswith("iPhone") and "bleibt" in [t["t"] for t in d["tasks"]]
    add(B,"danach");B.wait_for_timeout(900);d=data();assert len(d["weg"])==1 and "danach" in [t["t"] for t in d["tasks"]]
    n=B.evaluate("async a=>{const m=await import('/merge.js?v=x');return m.compareCopy(a[0],a[1]).map(x=>[x.t,x.on,!!x.weg])}",[d,json.loads(alt)]);print(n);assert n and not n[0][1] and n[0][2]
    assert not errs,errs;b.close();print("WEG OK")
''')
