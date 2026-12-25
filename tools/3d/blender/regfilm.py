# Einzelbilder aus regung/ zu einer endlosen Schleife: python regfilm.py <tier> [Güte] -> <tier>_regung.webp ; Zwischenbilder über Bewegungsschätzung (24 je Sekunde)
import sys,glob,os,subprocess,shutil
from PIL import Image
t=sys.argv[1];q=int(sys.argv[2]) if len(sys.argv)>2 else 72;F=sorted(glob.glob(f'st/regung/{t}_*.png'));n=len(F);d='/tmp/rf';shutil.rmtree(d,True);os.makedirs(d+'/a');os.makedirs(d+'/b')
for r in range(3):[os.symlink(os.path.abspath(f),f'{d}/a/{r*n+i:04d}.png') for i,f in enumerate(F)]
subprocess.run(['ffmpeg','-v','error','-y','-framerate','12','-i',d+'/a/%04d.png','-vf','minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1','-start_number','0',d+'/b/%04d.png'],check=True)
B=sorted(glob.glob(d+'/b/*.png'));B=B[2*n:4*n];im=[Image.open(b).convert('RGB') for b in B];im[0].save(f'{t}_regung.webp',save_all=True,append_images=im[1:],duration=42,loop=0,quality=q,method=4);print(n,len(im),im[0].size,os.path.getsize(f'{t}_regung.webp')//1024,'KB')
im[len(im)//4].save('/tmp/rf/c.png')
