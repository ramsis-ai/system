# Höhe jedes Gebäudebilds über seinem Standplatz (Einheiten der Dorfkarte), für Sterne und Pfeile: python hoehen.py <repo>  schreibt HOEHE in dorf.js
import glob,os,re,sys,json
from PIL import Image
R=sys.argv[1];Z={};G='rathaus bib akad wunder oper halle arena dojo schatz farm brunnen bank radio kino festung'.split()
for z in sorted(os.listdir(R+'/img')):
    for f in sorted(glob.glob(f'{R}/img/{z}/*_[1-5].webp')):
        n=os.path.basename(f)[:-5];i=Image.open(f)
        if n.split('_')[0] not in G:continue
        a=i.getchannel('A').point(lambda v:255 if v>190 else 0).crop((i.width*.2,0,i.width*.8,i.height)).getbbox()[1]/i.height;k=n.startswith('festung');s=(9.4*.92 if k else 7.7)*28.76*.88;dy=(2.75*.92 if k else 1.95)*.866*28.76*.88
        Z.setdefault(z,{})[n]=round(dy+s/2-a*s)
p=R+'/dorf.js';t=open(p).read();neu='const HOEHE = '+json.dumps(Z,separators=(',',':'))+';';t=re.sub(r'const HOEHE = .*;',neu,t);open(p,'w').write(t);print({k:len(v) for k,v in Z.items()})
