# Neues Viertel (v110) für Lava und Eiszeit: zusätzlich weicht der Graben an der Ostseite, die Ostbrücke entfällt. Einmalig benutzt am 28.12.2026.
import re,shutil
def lade(f):
    shutil.copy(f+'.py','/tmp/'+f+'_vor.py');return open(f+'.py',encoding='utf-8').read()
def rep(s,a,b,rx=False):
    if rx:
        s2,c=re.subn(a,b,s,count=1);assert c==1,a;return s2
    assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
ZU="zu=[bool(frei) and Q[i][0]==1 and frei[0]<I[i][1]<frei[1] for i in range(k)];"
for f,nr,w,g,gt,tor,ef,eb,weg,hf,hb in(
  ('dorfl','8','wall8',"1.25","1.3","turm8(L2,t,1.7,.42,.7)","turm8(L2,-L,2.1,.5)","turm8(L2,YB,2.7,.5)","pfad8({a},{b},.42,.004,False)","1.0","1.6"),
  ('dorfe','9','wall9',"1.25","1.3","turm9(L2,t,1.35,.42,1.0)","turm9(L2,-L,1.6,.5,1.1)","turm9(L2,YB,2.1,.5,1.1)","pfad9({a},{b},.42,.004,False)",".95","1.5")):
    s=lade(f)
    # Graben mit Lücke
    s=rep(s,r"(def ring%s\(L,a0,a1,welle=\.\d+(?:,seiten=None)?)\):"%nr,r"\1,frei=None):",True)
    s=rep(s,"k=len(Q);Netz().add([(*p,.03) for p in I+A_],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)])" if nr=='8' else "k=len(Q);Netz().add([(*p,.02) for p in I+A_],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)])","k=len(Q);"+ZU+("Netz().add([(*p,.03) for p in I+A_],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k) if not(zu[i] and zu[(i+1)%k])])" if nr=='8' else "Netz().add([(*p,.02) for p in I+A_],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k) if not(zu[i] and zu[(i+1)%k])])")+" # frei=(y0,y1): Lücke an der Ostseite für das neue Viertel (v110)")
    if nr=='8':
        s=rep(s,"hexs(None,[(p[0]+U(-.12,.12),p[1]+U(-.12,.12),U(.18,.32),U(.1,.42)) for R in(I,A_) for p in R],bas2,.02)","H_=[(p[0]+U(-.12,.12),p[1]+U(-.12,.12),U(.18,.32),U(.1,.42)) for R in(I,A_) for p in R];hexs(None,[h for n_,h in enumerate(H_) if not zu[n_%k]],bas2,.02)")
        s=rep(s,"hexs(None,[(p[0]*(1+u)+q[0]*0,p[1]*(1+u),U(.16,.3),U(.06,.24)) for p in A_ for q in((0,0),) for u in(U(.01,.04),)],bas,.02)","H_=[(p[0]*(1+u)+q[0]*0,p[1]*(1+u),U(.16,.3),U(.06,.24)) for p in A_ for q in((0,0),) for u in(U(.01,.04),)];hexs(None,[h for n_,h in enumerate(H_) if not zu[n_]],bas,.02)")
        s=rep(s,"        if min(abs(x),abs(y))>1.8:hexs(","        if min(abs(x),abs(y))>1.8 and not zu[i]:hexs(")
        s=rep(s,"ring8(L,1.5,4.9)","ring8(L,1.5,4.9,frei=(-L-.3,YB+.3))")
    else:
        s=rep(s,"    for R in(I,A_):[kugel((p[0]+U(-.1,.1),p[1]+U(-.1,.1),-.02),U(.26,.42),schnb,None,(1.25,1.25,U(.5,.75)),9) for p in R]","    for R in(I,A_):[kugel((p[0]+U(-.1,.1),p[1]+U(-.1,.1),-.02),U(.26,.42),schnb,None,(1.25,1.25,U(.5,.75)),9) for i,p in enumerate(R) if not zu[i]]")
        s=rep(s,"        if min(abs(x),abs(y))>2.2:[spitzen(","        if min(abs(x),abs(y))>2.2 and not zu[i]:[spitzen(")
        s=rep(s,"ring9(L,1.5,4.6)","ring9(L,1.5,4.6,frei=(-L-.3,YB+.3))")
    i0=s.index("D_=6.7;K=28.76;L=2.06*D_;dorf=");k_,s=s[:i0],s[i0:]
    s=rep(s,"L=2.06*D_;dorf=","L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=")
    zeile="    for i,(x,y,s) in enumerate(B_):\n" if nr=='8' else "    for i,(x,y) in enumerate(B_):\n"
    s=rep(s,zeile,"    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # die Felder weichen dem neuen Viertel vor dem Osttor (v110), der Rest bleibt, wie er war\n    for i,q in enumerate(B_):\n        if not q:continue\n        "+("x,y,s=q" if nr=='8' else "x,y=q")+"\n")
    s=rep(s,r"(\n        h=[^\n]*?;pt=lambda t,l=L:[^\n]*)\n",r"\1;ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels\n",True)
    s=rep(s,"for p,q in((-L,-%s),(%s,L)):"%(g,g),"for p,q in(((YB,L),) if ost else ((-L,-%s),(%s,L))):"%(g,g))
    s=rep(s,"for t in(-%s,%s):S(240"%(gt,gt),"for t in((YB,) if ost else (-%s,%s)):S(240"%(gt,gt))
    # Ostbrücke entfällt: Dort liegt jetzt das Viertel
    if nr=='8':s=rep(s,"        S(260+ax+s_);bruecke8(pt(0,L+1.0),pt(0,L+5.6));pfad8(pt(0,L+1.1),pt(0,L+5.5),.42,.235,False)","        S(260+ax+s_);ost or (bruecke8(pt(0,L+1.0),pt(0,L+5.6)),pfad8(pt(0,L+1.1),pt(0,L+5.5),.42,.235,False))")
    else:s=rep(s,"        S(260+ax+s_);bruecke9(pt(0,L+1.0),pt(0,L+5.2))","        S(260+ax+s_);ost or bruecke9(pt(0,L+1.0),pt(0,L+5.2))")
    neu=f"""    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[{w}((L2,p),(L2,q),{hf}) for p,q in((-L,-{g}),({g},YB))];[{tor} for t in(-{gt},{gt})]
    S(232);{w}((L,-L),(L2,-L),{hf});{ef}
    if not vorn:S(233);{w}((L,YB),(L2,YB),{hb});{eb}
"""
    s=rep(s,"    for x,y in ecke[:3]:\n",neu+"    for x,y in ecke[:3]:\n")
    s=rep(s,";S(200)\n",";S(200);"+weg.format(a='(2*D_,-2*D_)',b='(2*D_,1.0*D_)')+(";pfad9((2.12*D_,0),(L2+1.0,0),.42,.006,True)" if nr=='9' else "")+" # Weg, wo die alte Mauer stand"+(", und der Hauptweg durchs Viertel" if nr=='9' else "")+"\n")
    s=rep(s,r"(\(\(-e_,k_\*D_\),\()e_(,k_\*D_\))",r"\g<1>3.0*D_ if k_==-1 else e_\2",True)
    open(f+'.py','w',encoding='utf-8').write(k_+s);print(f,'ok')
