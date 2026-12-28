# Lichtpunkte der Akademie fürs Dorf (FEUER in dorf.js): bl/bin/python akfeuer.py <zeit>  -> akfeuer_<zeit>.json
import sys,json
Z=sys.argv[1];out={}
import bpy;from mathutils import Matrix,Vector as V
pr=lambda v:[round((v.x+v.y)*.7071*28.76,1),round(((v.x-v.y)*.35355-v.z*.866)*28.76,1)]
if Z=='wild':
    sys.argv=['akad3.py','b','1'];t=open('akad3.py').read();exec(compile(t[:t.index("if __name__=='__main__':")],'akad3.py','exec'));import kit
    for q in(1,3,4):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];kit.FEUER.clear();setze(E['b'],q);bpy.context.view_layer.update()
        L=[pr((par.matrix_world if par else Matrix.Identity(4))@V(p))+[round(s_,2)] for p,s_,par in kit.FEUER]
        if L:out[f'akad_{q}']=L
else:
    sys.argv=['akadb.py',Z,'1'];t=open('akadb.py').read();exec(compile(t[:t.index("if __name__=='__main__':")],'akadb.py','exec'))
    for q in(1,3,5):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];M.FL.clear();M.setze(akad,q);bpy.context.view_layer.update()
        L=[pr((par.matrix_world if par else Matrix.Identity(4))@V((x,y,z)))+[round(s_,2)] for x,y,z,s_,par in M.FL]
        if L:out[f'akad_{q}']=L
json.dump(out,open(f'akfeuer_{Z}.json','w'),separators=(',',':'));print(Z,{k:len(v) for k,v in out.items()})
