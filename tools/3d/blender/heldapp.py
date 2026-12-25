# Schattenjäger für die App (Hochformat) samt Masken zum Umfärben von Umhang (rot) und Klinge (grün): python heldapp.py 1,2,.. <Proben> <Breite>   Ausgabe app_held<stufe>.png, app_maske<stufe>.png
import held2 as H2;from held2 import *;import sys,time
H2.POSE.update(sw=(-.34,-.5,-.8),haR=H2.POSE['haR'])
for w in sys.argv[1].split(','):
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);h_=round(W*1.25)
    kw=H2.held2(int(w));kw=dict(ziel=(-.27,.05,2.1),breite=float(sys.argv[4]) if len(sys.argv)>4 else 4.5);bod=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde,0);bod.is_shadow_catcher=True
    K_=dict(W=W,H=h_,richt=(4.5,-10,2.6),trans=True,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(-.5,-1,1.1),schein=.45,**kw)
    szene(proben=PR,aus=f'app_held{w}.png',**K_)
    def em(c):
        m=bpy.data.materials.new('em');m.use_nodes=True;N=m.node_tree.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);m.node_tree.links.new(e.outputs[0],o.inputs[0]);return m
    rot,gruen,schw=em((1,0,0)),em((0,1,0)),em((0,0,0));bpy.data.objects.remove(bod)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o);continue
        if o.type!='MESH':continue
        for i,s in enumerate(o.material_slots):n_=s.material.name if s.material else '';s.material=rot if n_.startswith('UMHANG') else gruen if n_.startswith('KLINGE') else schw
    sc=bpy.context.scene;sc.cycles.samples=16;sc.cycles.use_denoising=False;sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=0;sc.view_settings.gamma=1;sc.use_nodes=False;sc.render.filepath=os.path.abspath(f'app_maske{w}.png');sc.world.use_nodes=False;sc.world.color=(0,0,0);bpy.ops.render.render(write_still=True);print(w,round(time.time()-t0),'s',flush=True)
