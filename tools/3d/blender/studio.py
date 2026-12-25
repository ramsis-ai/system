# Studiolicht mit großen Leuchtflächen, damit Metall etwas zu spiegeln hat. Wird von szene(licht=...) unabhängig vorher aufgebaut.
from bl import *
def flaeche(p,ziel,b,h,e,c,sicht=False):
    l=bpy.data.lights.new('f','AREA');l.shape='RECTANGLE';l.size=b;l.size_y=h;l.energy=e;l.color=lin(c);o=bpy.data.objects.new('f',l);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=(V(ziel)-V(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=sicht;return o
def studio(z=(0,0,2.4),k=1,warm='#ffe2c0',kalt='#7aa0ff',akz='#7aa0ff'):
    flaeche((-5,-6,6.5),z,3.2,4.2,1300*k,warm);flaeche((5.5,-5.5,3),z,2.2,5,420*k,'#b8ccff');flaeche((-5.5,3.5,4.5),z,1.0,5,650*k,kalt);flaeche((5,4.5,4.5),z,1.2,5,900*k,akz);flaeche((0,-7,-.5+z[2]*.2),z,5,.8,170*k,'#8090b0')
def tusche(aus,tiefe,farbe=(16,8,14),st=1.0,stufen=0,breit=1.0):# Tuschelinien aus Tiefe und Falten, dazu leicht gestufte Schatten
    import cv2
    a=cv2.imread(aus);T=np.load(tiefe);H,W=T.shape;T=np.where(T>500,np.nan,T);far=np.nanmax(T)+1.2;T=np.where(np.isnan(T),far,T).astype(np.float32);px=1/H
    gx=cv2.Sobel(T,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(T,cv2.CV_32F,0,1,ksize=3)/8;L=np.abs(cv2.Laplacian(T,cv2.CV_32F,ksize=3))/4;g=np.hypot(gx,gy);e=np.clip((L-.010)/.03,0,1);e=cv2.GaussianBlur(e,(0,0),.55*breit*H/1000+.25)
    f=a.astype(np.float32)
    if stufen:
        b=a
        for _ in range(2):b=cv2.bilateralFilter(b,7,28,5)
        hsv=cv2.cvtColor(b.astype(np.float32)/255,cv2.COLOR_BGR2HSV);v=hsv[...,2];q=v*stufen;r=np.floor(q);t=np.clip((q-r-.5)*3.2+.5,0,1);t=t*t*(3-2*t);hsv[...,2]=np.clip((r+t)/stufen*.7+v*.3,0,1);hsv[...,1]=np.clip(hsv[...,1]*1.18,0,1);f=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)*255
    e=np.clip(e*1.3*st,0,1)[...,None];cv2.imwrite(aus,np.clip(f*(1-e)+np.array(farbe,np.float32)*e,0,255).astype(np.uint8))
