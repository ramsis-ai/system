# Lichtpunkte der Wunderkammer (Laternen) in allen neun Zeitaltern: python wkpunkte.py <aus.json>. Der Inhalt gehört nach FEUER in dorf.js, je Zeitalter unter "wunder_<stufe>".
import sys,json,importlib;from bl import *;import wk
Z=[('wild','wild',(1,3,4)),('koenig','koenig',(1,3,5)),('maschine','maschine',(1,3,5)),('neon','neon',(1,3,5)),('schatten','schatten',(1,3,5)),('blut','blut',(1,3,5)),('geister','geist',(1,3,5)),('lava','lava',(1,3,5)),('eis','eis',(1,3,5))]
out={}
for mod,zid,st in Z:
    M=importlib.import_module(mod)
    for q in st:
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];[bpy.data.meshes.remove(m) for m in list(bpy.data.meshes)];wk.LICHT.clear();M.setze(M.G['wunder'],q);L=wk.punkte(None)
        if L:out.setdefault(zid,{})[f'wunder_{q}']=L
    print(zid,out.get(zid),flush=True)
json.dump(out,open(sys.argv[1],'w'),separators=(',',':'))
