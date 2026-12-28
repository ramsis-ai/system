# Baut das neue Viertel vor dem Osttor (v110) in die Gelände-Skripte ein. Einmalig benutzt am 28.12.2026, bleibt als Nachweis liegen.
import re,sys,shutil
P=dict(
 dorfn=dict(w="wand({a},{b},{h})",hf=".85",hb="1.15",tor="wacht(L2,t,1.2,True)",ef="wacht(L2,-L,1.5,True,violett)",eb="wacht(L2,YB,2.1,True,violett)",weg="strasse({a},{b},.42,.004,False)"),
 dorfs=dict(w="wand({a},{b},{h})",hf=".85",hb="1.15",tor="wacht(L2,t,1.1,True)",ef="wacht(L2,-L,1.4,True)",eb="wacht(L2,YB,1.9,True)",weg="pfad5({a},{b},.42,.004,False)"),
 dorfb=dict(w="wand({a},{b},{h})",hf=".85",hb="1.15",tor="wacht(L2,t,1.1,True)",ef="wacht(L2,-L,1.4,True)",eb="wacht(L2,YB,1.9,True)",weg="pfad6({a},{b},.42,.004,False)"),
 dorfg=dict(w="rmauer(None,{a},{b},{h},3,.36,.5,1.0)",hf="1.0",hb="1.5",tor="turmr(L2,t,1.5,.46)",ef="turmr(L2,-L,1.9,.55)",eb="turmr(L2,YB,2.4,.55)",weg="pfad7({a},{b},.42,.004,False)"))
for f in sys.argv[1:]:
    p=P[f];s=open(f+'.py',encoding='utf-8').read();shutil.copy(f+'.py','/tmp/'+f+'_vor.py');i0=s.index("D_=6.7;K=28.76;L=2.06*D_;dorf=");k=s[:i0];s=s[i0:]
    def rep(a,b,n=1,rx=False):
        global s
        s,c=(re.subn(a,b,s,count=n) if rx else (s.replace(a,b,n),s.count(a)));assert c>=1,(f,a)
    rep("L=2.06*D_;dorf=","L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=")
    rep("    for i,(x,y,s) in enumerate(B_):\n","    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # der Wald weicht dem neuen Viertel vor dem Osttor (v110), der Rest bleibt, wie er war\n    for i,q in enumerate(B_):\n        if not q:continue\n        x,y,s=q\n")
    rep(r"(\n        h=[^\n]*?;pt=lambda t(?:,l=L)?:[^\n]*)\n",r"\1;ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels\n",1,True)
    rep(r"for p,q in\(\(-L,-(\d\.\d+)\),\(\1,L\)\):",r"for p,q in(((YB,L),) if ost else ((-L,-\1),(\1,L))):",1,True)
    g=re.search(r"\(\(-L,-(\d\.\d+)\),",s).group(1);j=s.index("if ost else ((-L,")
    s2,c=re.subn(r"for t in\(-(\d\.\d+),\1\):",r"for t in((YB,) if ost else (-\1,\1)):",s[j:],count=1);assert c==1;s=s[:j]+s2
    W=lambda a,b,h:p['w'].format(a=a,b=b,h=h)
    neu=f"""    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[{W('(L2,p)','(L2,q)',p['hf'])} for p,q in((-L,-{g}),({g},YB))];[{p['tor']} for t in(-{g},{g})]
    S(232);{W('(L,-L)','(L2,-L)',p['hf'])};{p['ef']}
    if not vorn:S(233);{W('(L,YB)','(L2,YB)',p['hb'])};{p['eb']}
"""
    a="    for x,y in((L,L),(L,-L),(-L,-L)):\n";assert s.count(a)==1;s=s.replace(a,neu+a)
    a="        S(200)\n";assert s.count(a)==1;s=s.replace(a,"        S(200);"+p['weg'].format(a='(2*D_,-2*D_)',b='(2*D_,1.0*D_)')+" # Weg, wo die alte Mauer stand\n")
    rep(r"(\(\(-e_,k_\*D_\),\()e_(,k_\*D_\))",r"\g<1>3.0*D_ if k_==-1 else e_\2",1,True)
    open(f+'.py','w',encoding='utf-8').write(k+s);print(f,'ok',g)
