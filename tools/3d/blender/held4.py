# Schattenjäger in Zeitalter-Rüstung für die App, freigestellt samt Masken für Umhang (rot) und Klinge (grün), damit gekaufte Farben passen.
# FREI=1 python held4.py <rüstung> <stand|echse|baer|dampfross|flug|panther|tiger|blutross|knochen|skorpion|wolf|ross|adler|eisdrache|feuerdrache> <Proben> <Länge der langen Seite>   -> held/<rüstung>_<art>.png, held/<rüstung>_<art>_m.png
import sys,time,os;_a=list(sys.argv);t0=time.time();wer,wie,PR,W=_a[1],_a[2],int(_a[3]),int(_a[4])
from tierkit import *;import figA
os.makedirs('held',exist_ok=True);fein=W>=800
if wie=='stand':
    f=figA.figur_a(.022 if fein else .03,wer);richt=(2.4,-10,1.4);linse=85
else:
    h_=.022 if fein else .03
    def bau():# Reittier, Sattelpunkt, Beinwinkel, Zusätze
        if wie=='echse':import echse3;q=echse3.echse3(.023 if fein else .03);return q.sitz,54,{}
        if wie=='baer':import entwurf6;q=entwurf6.baer()[0];return (0,.28,2.72),56,{}
        if wie=='dampfross':import gefaehrt3;q=gefaehrt3.gefaehrt3();return q.sitz,26,dict(lenker=True)
        if wie=='flug':import entwurf5;entwurf5.flug();return (0,.42,2.46),26,dict(lenker=True)
        if wie in('panther','tiger'):import katze3;q=katze3.katze3(.023 if fein else .03,art=wie);return (q.sitz[0],q.sitz[1]+.12,q.sitz[2]+.10),46,{}
        if wie=='blutross':import entwurf5;entwurf5.blutross();return (0,.06,3.0),44,{}
        if wie=='knochen':import knochen3;knochen3.knochen3();return (0,.22,3.12),44,{}
        if wie=='skorpion':import entwurf6;q=entwurf6.skorpion()[0];return q.sitz,54,{}
        if wie=='wolf':import wolf3;q=wolf3.wolf3(.024 if fein else .03);return q.sitz,56,{}# Event-Tiere (26.12.2026)
        if wie=='ross':import pferd3;q=pferd3.pferd3(.024 if fein else .03);return q.sitz,44,{}
        if wie=='adler':import vogel3;q=vogel3.vogel3(.026 if fein else .03);return q.sitz,46,{}
        if wie in('eisdrache','feuerdrache'):import drache3;q=drache3.drache3(wie[:-6],.030 if fein else .034);return q.sitz,46,{}
    s_,br_,kw=bau();f=reiter_auf(s_,.62 if wie=='skorpion' else .80,h_,br_,0,wer,**kw);richt=(9,-10,3.4);linse=70
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();P=[]
for o in bpy.data.objects:
    if o.type not in('MESH','CURVES') or o.hide_render:continue
    M=np.array(o.matrix_world)
    if o.type=='CURVES':n=len(o.data.points);c=np.empty(n*3,'f');o.data.attributes['position'].data.foreach_get('vector',c)
    else:m=o.evaluated_get(dg).to_mesh();n=len(m.vertices);c=np.empty(n*3,'f');m.vertices.foreach_get('co',c)
    if n:P.append((c.reshape(-1,3)[::max(1,n//400)])@M[:3,:3].T+M[:3,3])
Z,B,V_=rahmen(np.vstack(P),richt,linse,.06,.6,1.7);BW,BH=(W,round(W*V_/2)*2) if V_<1 else (round(W/V_/2)*2,W);print('gebaut',round(time.time()-t0),BW,BH,flush=True)
if wie=='stand':
    from studio import studio
    studio(k=1.45*getattr(f,'licht',1.15)/1.35,akz=getattr(f,'akz','#5a90ff'));bod=Netz().add([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]).ob(mat('#1a1c24',0,.9,.5,3,.3,'#5a6488',.3),0);bod.is_shadow_catcher=True
else:LI=dict(wild=('#b0c8a0','#90b0a8','#fff0d0'),koenig=('#8ab0ff','#a0b4e0','#ffeedd'),masch=('#ffb870','#a0b0d8','#fff0dc'),neon=('#ff5ad0','#90b0ff','#fff0f8'),schatten=('#8a68ff','#9088e8','#ffe4dc'),blut=('#ff5a50','#a08ac8','#ffe4dc'),geist=('#5ae0b8','#8ab0d0','#ffecd8'),lava=('#ff9a50','#a898c0','#ffe8d0'),eis=('#7ab8ff','#9ab8f0','#f4f8ff'))[wer];bod=buehne(LI[0],k=1.85,gross=1.2,kalt=LI[1],warm=LI[2])
aus=f'held/{wer}_{wie}.png';foto(aus,Z,B,PR,BW,BH,richt=richt,linse=linse,bel=.12);print('Bild',round(time.time()-t0),flush=True)
def em(c):
    m=bpy.data.materials.new('em');m.use_nodes=True;N=m.node_tree.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);m.node_tree.links.new(e.outputs[0],o.inputs[0]);return m
F=dict(U=em((1,0,0)),K=em((0,1,0)),n=em((0,0,0)));bpy.data.objects.remove(bod)
for o in list(bpy.data.objects):
    if o.type=='LIGHT':bpy.data.objects.remove(o);continue
    if o.type not in('MESH','CURVES'):continue
    q=F[o['maske']] if 'maske' in o else F['n'];o.data.materials.clear();o.data.materials.append(q)
    if o.type=='MESH':[setattr(p,'material_index',0) for p in o.data.polygons] if len(o.data.materials)>1 else 0
    for md in o.modifiers:
        if md.type=='SOLIDIFY':md.material_offset=0
s=bpy.context.scene;s.cycles.samples=24;s.cycles.use_denoising=False;v=s.view_settings;v.view_transform='Standard';v.look='None';v.exposure=0;v.gamma=1;s.render.film_transparent=True;s.render.filepath=os.path.abspath(aus[:-4]+'_m.png');s.world.use_nodes=False;s.world.color=(0,0,0);bpy.ops.render.render(write_still=True);print('Maske',round(time.time()-t0),'s',flush=True)
