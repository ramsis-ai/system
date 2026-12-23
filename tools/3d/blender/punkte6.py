# Lichtpunkte nur der Stufen 1, 3, 5. python punkte6.py <modul> <aus.json>
import sys,json,importlib;M=importlib.import_module(sys.argv[1]);from bl import *;import bl
out={}
for n in M.G:
    if n=='bauplatz':continue
    for q in(1,3,5):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];[bpy.data.meshes.remove(m) for m in list(bpy.data.meshes)];M.FL.clear();M.setze(M.G[n],q);bpy.context.view_layer.update();L=[]
        for x,y,z,s_,par in M.FL:v=(par.matrix_world if par else Matrix.Identity(4))@V((x,y,z));L.append([round((v.x+v.y)*.7071*28.76,1),round(((v.x-v.y)*.35355-v.z*.866)*28.76,1),s_])
        if L:out[f'{n}_{q}']=L
    print(n,flush=True)
json.dump(out,open(sys.argv[2],'w'),separators=(',',':'));print(len(out))
