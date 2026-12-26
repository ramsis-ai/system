# Räumt die drei Plätze vorn im Dorf frei (Teich und zwei Haine), damit dort die Denkmäler der Jahresziele stehen. Rechnet nur den Ausschnitt neu und setzt ihn weich ins App-Bild.
# python denkplatz.py <zeit> <0|1> <Proben> <Breite>   0 = Gelände, 1 = was vor den Gebäuden steht  -> frei_<zeit>_<0|1>.png ; danach python denkplatz.py ein <repo> <repo mit den alten Bildern>
import sys,re,os
SK=dict(wild='wild67',koenig='dorfk',maschine='dorfm',neon='dorfn',schatten='dorfs',blut='dorfb',geist='dorfg',lava='dorfl',eis='dorfe')
PL=[(327.5,538.1),(463.75,606.2),(600,674.4)];X0,Y0,X1,Y1=185,360,790,790 # Karte 1200 x 860
if sys.argv[1]=='ein':
    import numpy as np,cv2
    from PIL import Image,ImageDraw
    R,ALT=sys.argv[2],sys.argv[3]
    for z in SK:
        for v,n,q in((0,'gelaende',78),(1,'vorn',80)):
            f=f'frei_{z}_{v}.png'
            if not os.path.exists(f):continue
            a=np.asarray(Image.open(f'{ALT}/img/{z}/{n}.webp').convert('RGBA')).astype(np.float32);b=np.asarray(Image.open(f).convert('RGBA').resize((a.shape[1],a.shape[0]),Image.LANCZOS)).astype(np.float32);k=a.shape[1]/1200
            M=Image.new('L',(a.shape[1],a.shape[0]),0);d=ImageDraw.Draw(M)
            for x,y in PL:d.polygon([((x+p)*k,(y+q_)*k) for p,q_ in((-112,4),(-104,-118),(0,-150),(112,-118),(140,-6),(8,60))],fill=255)
            m=cv2.GaussianBlur(np.asarray(M).astype(np.float32)/255,(0,0),7*k)[...,None];aa,ba=a[...,3:]/255,b[...,3:]/255;A=aa*(1-m)+ba*m;C=(a[...,:3]*aa*(1-m)+b[...,:3]*ba*m)/np.maximum(A,1e-3);o=Image.fromarray(np.clip(np.dstack([C,A*255]),0,255).astype(np.uint8));(o.convert('RGB') if n=='gelaende' else o).save(f'{R}/img/{z}/{n}.webp',quality=q,method=5);print(z,n)
    sys.exit()
z,v,PR,W=sys.argv[1:5];import bl,bpy
_sz=bl.szene
def szene(*a,**k):
    r=bpy.context.scene.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=X0/1200,X1/1200,1-Y1/860,1-Y0/860;k['aus']=f'frei_{z}_{v}.png';return _sz(*a,**k)
bl.szene=szene;t=open(SK[z]+'.py').read();t,n=re.subn(r'in\(\(2,3\),\(3,3\)\):','in():',t);L=t.split('\n');i=[j for j,x in enumerate(L) if x.strip().startswith('S(302)' if z=='eis' else 'S(320)')][-1];e=next(j for j in range(i,len(L)) if L[j].strip().startswith('S(220)'));t='\n'.join(L[:i]+L[e:]);assert n==(z!='eis')
sys.argv=[SK[z]+'.py']+(['dorf',v,PR,W] if z=='wild' else ['gelaende',v,PR,W]);exec(compile(t,SK[z],'exec'),dict(__name__='__main__',__file__=SK[z]+'.py'))
