import sys;from tierkit import *;import gegner3 as G
mt=mat('#b09a84',0,.6,.05,20)
def zeig(HA,x,reg=G.G_REG,s=1.42):
    h=MH.Mensch(reg,HA);v,f,_,_=h.teil();v=v*s+np.array((x,0,0));o=bpy.data.meshes.new('b');o.from_pydata(v.tolist(),[],f);o.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',np.ones(len(v)*4,'f'));fertig(o,mt,0,2,True,None,None,1);print(x,'kopf',np.round(h.kopf['head']*s,2),'hand L/R',round(h.kopf['wrist.L'][2]*s,2),round(h.kopf['wrist.R'][2]*s,2),'fuss',round(h.kopf['foot.L'][2]*s,2),round(h.kopf['foot.R'][2]*s,2))
basis={'jaw':(12,0,0),'foot.L':('welt',(0,0,24),1.3),'foot.R':('welt',(0,0,-34),1.3),**faust('L',(70,84,60)),**faust('R',(58,80,56))}
def var(b,kopf,arm,beinL,beinR,ks):
    return {**basis,'spine05':(b*.3,0,3),'spine04':(b*.25,0,3),'spine03':(b*.25,0,3),'spine02':(b*.2,0,3),'neck01':('welt',(b*.55,0,18),ks),'neck02':('welt',(b*.35,0,22)),'neck03':('welt',(b*.2,0,26)),'head':('welt',(kopf,0,30)),'upperleg01.L':(beinL[0]-b*0,0,30),'lowerleg01.L':(beinL[1],0,0),'upperleg01.R':(beinR[0],0,-34),'lowerleg01.R':(beinR[1],0,0),'upperarm01.L':('welt',(-8,24,0),arm),'lowerarm01.L':('welt',(-18,36,0),arm*1.08),'wrist.L':('welt',(-6,34,8),arm),'upperarm01.R':('welt',(-8,-24,0),arm),'lowerarm01.R':('welt',(-46,-30,10),arm*1.08)}
if __name__=='__main__':
    zeig(var(40,4,1.35,(-48,62),(-22,58),1.25),-3.6);zeig(var(55,0,1.5,(-58,74),(-30,70),1.4),0.2);zeig(var(66,-4,1.55,(-66,88),(-40,84),1.45),4.2);buehne(k=2,gross=1.4);szene((.3,0,2.2),13,1150,480,10,aus='pose.png',richt=(5,-10,1.6),persp=(85,30),himmel=.3)
