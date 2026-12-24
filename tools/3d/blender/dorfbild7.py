# Ganzes Dorf aus den fertigen App-Bildern: python dorfbild7.py <repo> <zeit> <bildnummer> <aus.jpg>
import sys
from PIL import Image
R,z,nr,aus=sys.argv[1:];P=f'{R}/img/{z}/';S=2000/1200;D=6.7;E=28.76;K=.88
im=Image.open(P+'gelaende.webp').convert('RGBA')
L=dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1))
O=[]
for n,(i,j) in L.items():x,y=(i-1.5)*D,-(j-1.5)*D;O.append(((x-y),n,600+(x+y)*.7071*E,470+(x-y)*.35355*E))
for _,n,x,y in sorted(O):
    f=n=='festung';s=(9.4*.92 if f else 7.7)*E*K;dy=(2.75*.92 if f else 1.95)*.866*E*K;p=Image.open(f'{P}hd/{n}_{nr}.webp').convert('RGBA').resize((round(s*S),)*2,Image.LANCZOS);im.alpha_composite(p,(max(0,round((x-s/2)*S)),max(0,round((y-dy-s/2)*S))))
im.alpha_composite(Image.open(P+'vorn.webp').convert('RGBA'));im.convert('RGB').save(aus,quality=90)
