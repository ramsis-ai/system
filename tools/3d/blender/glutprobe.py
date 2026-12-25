# Probe: Glutdrache mit echtem Volumenfeuer. python glutprobe.py bild <Proben> <Breite> | feuer <Breite> <h> <Schritte>
import sys
ZIEL=(.1,-.35,2.9);BR=11.2;RI=(10,-8.5,4.2)
if sys.argv[1]=='bild':
    from tiere3 import *
    PR,W=int(sys.argv[2]),int(sys.argv[3]);grossdrache('glut',False);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(mat('#23273a',0,.75,.5,5,.3,'#5a6488',.3),0)
    for m in bpy.data.materials:
        if m.name.startswith('m') and m.use_nodes and 'Principled BSDF' in m.node_tree.nodes:
            b=m.node_tree.nodes['Principled BSDF'];c=b.inputs['Emission Color'].default_value
            if 0<b.inputs['Emission Strength'].default_value<.5:b.inputs['Emission Strength'].default_value=.05
    for y,z,e,r in((-3.6,3.7,170,.25),(-4.6,3.6,330,.5),(-5.7,3.8,260,.6)):punktlicht((0,y,z),e,'#ff7a24',r)
    szene(ZIEL,BR,W,W,PR,himmel=.28,sonne=1.5,sr=(.35,-1,1.0),aus='gp_grund.png',richt=RI,rand=2.2,hc=('#5a70b8','#c8a890'),schein=.6,tiefe='gp_tiefe.npy')
else:
    import cv2,time;from feuer import *
    W,h,n=int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t0=time.time();g=cv2.imread('gp_grund.png');T=np.load('gp_tiefe.npy')
    if g.shape[0]!=W:g=cv2.resize(g,(W,W));T=cv2.resize(T,(W,W),interpolation=cv2.INTER_NEAREST)
    f=Feuer((-1.9,-8.6,1.0),(1.9,-2.75,6.6),h,auftrieb=6.5,wirbel=10,kuehl2=.55,kuehl1=.36,rauch=.55,unruhe=24,druck=10)
    q=lambda t:[(0,-3.1,3.84,.21,1.0*np.sin(t*9),-9,-1.5+.8*np.sin(t*13),1,2),(.05,-3.25,3.8,.17,2.2+np.sin(t*17),-8,-2.2,.95,2),(-.05,-3.25,3.8,.17,-2.2+np.sin(t*15),-8,-.6,.95,2)];f.lauf(q,n,funken=.5,it=14,dt=.011);print('Strömung',round(time.time()-t0),f.n)
    kam=kamera(ZIEL,RI);px=BR/W;o=f.bild(kam,W,W,px,T,dichte=10,rdichte=2.2);fu=f.funkenbild(kam,W,W,px,T);cv2.imwrite('gp.png',mischen(g,o,fu)[...,:3]);print(round(time.time()-t0),'s')
