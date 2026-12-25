// Echtes Volumenfeuer: Stroemungsrechnung (MAC-Gitter, MacCormack, Wirbelverstaerkung) und Durchleuchtung entlang der Kamerastrahlen.
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{int nx,ny,nz;float h,ox,oy,oz;float *u,*v,*w,*T,*S,*p,*a,*b,*c;float t;unsigned rs;}Sim;
static inline float lerp_(float a,float b,float t){return a+(b-a)*t;}
static inline int cl(int i,int n){return i<0?0:i>=n?n-1:i;}
static inline float smp(const float*f,int nx,int ny,int nz,float x,float y,float z){ // x..z in Zellen, Wert an ganzzahligen Punkten
  x=x<0?0:x>nx-1.001f?nx-1.001f:x;y=y<0?0:y>ny-1.001f?ny-1.001f:y;z=z<0?0:z>nz-1.001f?nz-1.001f:z;
  int i=(int)x,j=(int)y,k=(int)z;x-=i;y-=j;z-=k;const float*q=f+((size_t)i*ny+j)*nz+k;size_t X=(size_t)ny*nz,Y=nz;
  return lerp_(lerp_(lerp_(q[0],q[1],z),lerp_(q[Y],q[Y+1],z),y),lerp_(lerp_(q[X],q[X+1],z),lerp_(q[X+Y],q[X+Y+1],z),y),x);}
static inline float mnmx(const float*f,int nx,int ny,int nz,float x,float y,float z,float v){
  int i=cl((int)x,nx-1),j=cl((int)y,ny-1),k=cl((int)z,nz-1);const float*q=f+((size_t)i*ny+j)*nz+k;size_t X=(size_t)ny*nz,Y=nz;float a=q[0],b=q[0];
  float L[7]={q[1],q[Y],q[Y+1],q[X],q[X+1],q[X+Y],q[X+Y+1]};for(int m=0;m<7;m++){a=fminf(a,L[m]);b=fmaxf(b,L[m]);}return v<a?a:v>b?b:v;}
#define N(s) ((size_t)(s)->nx*(s)->ny*(s)->nz)
Sim*neu(int nx,int ny,int nz,float h,float ox,float oy,float oz){Sim*s=calloc(1,sizeof(Sim));s->nx=nx;s->ny=ny;s->nz=nz;s->h=h;s->ox=ox;s->oy=oy;s->oz=oz;size_t n=N(s);
  float**f[]={&s->u,&s->v,&s->w,&s->T,&s->S,&s->p,&s->a,&s->b,&s->c};for(int i=0;i<9;i++)*f[i]=calloc(n,4);s->rs=7;return s;}
void weg(Sim*s){free(s->u);free(s->v);free(s->w);free(s->T);free(s->S);free(s->p);free(s->a);free(s->b);free(s->c);free(s);}
float*feld(Sim*s,int i){return i==0?s->T:i==1?s->S:i==2?s->u:i==3?s->v:s->w;}
// Geschwindigkeit liegt auf Zellflaechen: u bei (i-.5,j,k) usw., Skalare in der Zellmitte
static inline void vel(const Sim*s,float x,float y,float z,float*o){o[0]=smp(s->u,s->nx,s->ny,s->nz,x+.5f,y,z);o[1]=smp(s->v,s->nx,s->ny,s->nz,x,y+.5f,z);o[2]=smp(s->w,s->nx,s->ny,s->nz,x,y,z+.5f);}
static void adv(const Sim*s,const float*f,float*out,float*tmp,float dt,float ox,float oy,float oz,int mac){
  int nx=s->nx,ny=s->ny,nz=s->nz;float q=dt/s->h;
  #pragma omp parallel for schedule(static)
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){float o[3],x=i-ox,y=j-oy,z=k-oz;vel(s,x,y,z,o);float mx=x-.5f*q*o[0],my=y-.5f*q*o[1],mz=z-.5f*q*o[2];vel(s,mx,my,mz,o);
    tmp[((size_t)i*ny+j)*nz+k]=smp(f,nx,ny,nz,i-q*o[0],j-q*o[1],k-q*o[2]);}
  if(!mac){memcpy(out,tmp,N(s)*4);return;}
  #pragma omp parallel for schedule(static)
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){size_t e=((size_t)i*ny+j)*nz+k;float o[3];vel(s,i-ox,j-oy,k-oz,o);
    if(fabsf(o[0])+fabsf(o[1])+fabsf(o[2])<1e-4f){out[e]=tmp[e];continue;}
    float r=smp(tmp,nx,ny,nz,i+q*o[0],j+q*o[1],k+q*o[2]);float v=tmp[e]+.5f*(f[e]-r);out[e]=mnmx(f,nx,ny,nz,i-q*o[0],j-q*o[1],k-q*o[2],v);}
}
static inline float hs(int x,int y,int z,int t){unsigned h=x*374761393u+y*668265263u+z*2147483647u+t*1274126177u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffff)/32767.5f-1;}
static float rausch(float x,float y,float z,int t){int i=floorf(x),j=floorf(y),k=floorf(z);x-=i;y-=j;z-=k;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
  #define H(a,b,c) hs(i+a,j+b,k+c,t)
  return lerp_(lerp_(lerp_(H(0,0,0),H(0,0,1),z),lerp_(H(0,1,0),H(0,1,1),z),y),lerp_(lerp_(H(1,0,0),H(1,0,1),z),lerp_(H(1,1,0),H(1,1,1),z),y),x);}
// Quellen je 9 Werte: x,y,z,Radius, vx,vy,vz, Hitze, Flackern.  P: Auftrieb, Wirbel, Abkuehlung quadr., linear, Rauchbildung, Rauchzerfall, Unruhe, Daempfung
void schritt(Sim*s,float dt,const float*Q,int nq,const float*P,int it){
  int nx=s->nx,ny=s->ny,nz=s->nz;float h=s->h;size_t X=(size_t)ny*nz,Y=nz;s->t+=dt;
  #pragma omp parallel for schedule(static)
  for(int i=1;i<nx-1;i++)for(int j=1;j<ny-1;j++)for(int k=1;k<nz-1;k++){size_t e=i*X+j*Y+k;float x=s->ox+i*h,y=s->oy+j*h,z=s->oz+k*h;
    for(int m=0;m<nq;m++){const float*q=Q+9*m;float dx=x-q[0],dy=y-q[1],dz=z-q[2],r=q[3];if(fabsf(dx)>r*1.6f||fabsf(dy)>r*1.6f||fabsf(dz)>r*1.6f)continue;
      float a=rausch(x/r*1.7f,y/r*1.7f,z/r*1.7f-s->t*q[8]*2.f,m*7+(int)0),b=rausch(x/r*2.3f+9,y/r*2.3f-s->t*q[8]*3.f,z/r*2.3f,m*7+3);float d=sqrtf(dx*dx+dy*dy+dz*dz)/r+.38f*a;if(d>1)continue;float g=fminf(1,(1-d)*2.5f);
      s->T[e]=fmaxf(s->T[e],q[7]*g*(.82f+.25f*b));float f=g*.65f;s->u[e]+=(q[4]*(1+.3f*b)-s->u[e])*f;s->v[e]+=(q[5]*(1+.3f*b)-s->v[e])*f;s->w[e]+=(q[6]*(1+.3f*b)-s->w[e])*f;}
    float T=s->T[e],S=s->S[e];s->w[e]+=dt*P[0]*(.5f*(T+s->T[e-1])*(1.f)+.12f*S);
    if(T>.03f){float q=1/(h*7),tt=s->t*3;int ti=(int)floorf(tt);float c=P[6]*dt*fminf(1,T*3);s->u[e]+=c*rausch(x*q,y*q,z*q-tt,1);s->v[e]+=c*rausch(x*q+31,y*q,z*q-tt,2);s->w[e]+=c*.6f*rausch(x*q,y*q+17,z*q-tt,3);}
  }
  // Wirbelverstaerkung
  float*cx=s->a,*cy=s->b,*cz=s->c;
  #pragma omp parallel for schedule(static)
  for(int i=1;i<nx-1;i++)for(int j=1;j<ny-1;j++)for(int k=1;k<nz-1;k++){size_t e=i*X+j*Y+k;const float*u=s->u,*v=s->v,*w=s->w;
    cx[e]=((w[e+Y]-w[e-Y])-(v[e+1]-v[e-1]))/(2*h);cy[e]=((u[e+1]-u[e-1])-(w[e+X]-w[e-X]))/(2*h);cz[e]=((v[e+X]-v[e-X])-(u[e+Y]-u[e-Y]))/(2*h);}
  #define LN(e) sqrtf(cx[e]*cx[e]+cy[e]*cy[e]+cz[e]*cz[e])
  #pragma omp parallel for schedule(static)
  for(int i=2;i<nx-2;i++)for(int j=2;j<ny-2;j++)for(int k=2;k<nz-2;k++){size_t e=i*X+j*Y+k;float gx=LN(e+X)-LN(e-X),gy=LN(e+Y)-LN(e-Y),gz=LN(e+1)-LN(e-1),l=sqrtf(gx*gx+gy*gy+gz*gz)+1e-3f;gx/=l;gy/=l;gz/=l;float c=P[1]*h*dt*(.15f+fminf(1,s->T[e]*2.f+s->S[e]));
    s->u[e]+=c*(gy*cz[e]-gz*cy[e]);s->v[e]+=c*(gz*cx[e]-gx*cz[e]);s->w[e]+=c*(gx*cy[e]-gy*cx[e]);}
  // Druck
  float*d=s->a,*p=s->p;
  #pragma omp parallel for schedule(static)
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){size_t e=i*X+j*Y+k;if(i==nx-1||j==ny-1||k==nz-1||!i||!j||!k){d[e]=0;p[e]=0;continue;}d[e]=(s->u[e+X]-s->u[e]+s->v[e+Y]-s->v[e]+s->w[e+1]-s->w[e])-(.9f*h)*fmaxf(0,s->T[e]-.75f)*P[7];}
  for(int q=0;q<it*2;q++){
    #pragma omp parallel for schedule(static)
    for(int i=1;i<nx-1;i++)for(int j=1;j<ny-1;j++)for(int k=1+((i+j+q)&1);k<nz-1;k+=2){size_t e=i*X+j*Y+k;float r=(p[e+X]+p[e-X]+p[e+Y]+p[e-Y]+p[e+1]+p[e-1]-d[e])/6;p[e]+=1.7f*(r-p[e]);}}
  #pragma omp parallel for schedule(static)
  for(int i=1;i<nx;i++)for(int j=1;j<ny;j++)for(int k=1;k<nz;k++){size_t e=i*X+j*Y+k;s->u[e]-=p[e]-p[e-X];s->v[e]-=p[e]-p[e-Y];s->w[e]-=p[e]-p[e-1];}
  size_t n=N(s);float*tmp=malloc(n*4),*o1=malloc(n*4),*o2=malloc(n*4),*o3=malloc(n*4),*o4=malloc(n*4),*o5=malloc(n*4);
  adv(s,s->u,o1,tmp,dt,.5f,0,0,1);adv(s,s->v,o2,tmp,dt,0,.5f,0,1);adv(s,s->w,o3,tmp,dt,0,0,.5f,1);adv(s,s->T,o4,tmp,dt,0,0,0,1);adv(s,s->S,o5,tmp,dt,0,0,0,1);
  #pragma omp parallel for schedule(static)
  for(size_t e=0;e<n;e++){float T=o4[e],S=o5[e];s->u[e]=o1[e]*.998f;s->v[e]=o2[e]*.998f;s->w[e]=o3[e]*.998f;float dT=dt*(P[2]*T*T+P[3]*(T>0));T=T-dT;if(T<0)T=0;
    S+=dt*P[4]*(T>.04f&&T<.42f?T*(.42f-T)*22:0);S*=1-dt*P[5];s->T[e]=T;s->S[e]=S>2?2:S;}
  // Rand offen, aber leer
  #pragma omp parallel for schedule(static)
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){int m=i<j?i:j;if(k<m)m=k;if(nx-1-i<m)m=nx-1-i;if(ny-1-j<m)m=ny-1-j;if(nz-1-k<m)m=nz-1-k;if(m<6){size_t e=i*X+j*Y+k;float f=m/6.f;s->T[e]*=f;s->S[e]*=f;}}
  free(tmp);free(o1);free(o2);free(o3);free(o4);free(o5);
}
// Funken mitschwimmen lassen: x,y,z in Weltkoordinaten
void funken(Sim*s,float*F,int n,float dt,float fall){for(int i=0;i<n;i++){float*f=F+7*i,o[3];vel(s,(f[0]-s->ox)/s->h,(f[1]-s->oy)/s->h,(f[2]-s->oz)/s->h,o);for(int a=0;a<3;a++)f[3+a]+=(o[a]*1.05f-f[3+a])*fminf(1,dt*5);f[5]-=fall*dt;for(int a=0;a<3;a++)f[a]+=f[3+a]*dt;f[6]-=dt;}}
// Durchleuchten. K: Ursprung(3), Rechts(3), Hoch(3), Blick(3) ; ortho mit Weltbreite je Pixel px. tiefe: Abstand vom Ursprung entlang Blick. out: RGBA (Licht vormultipliziert, Deckung)
// F: Farbtafel 64x3 (Farbe je Hitze), par: Dichte Feuer, Dichte Rauch, Rauchfarbe(3), Umgebungslicht, Lichtschein
void bild(Sim*s,const float*K,int W,int Hh,float px,const float*tiefe,const float*F,const float*par,float*out){
  int nx=s->nx,ny=s->ny,nz=s->nz;float h=s->h;const int q=4;int gx=nx/q+1,gy=ny/q+1,gz=nz/q+1;size_t gn=(size_t)gx*gy*gz;float*G=calloc(gn*3,4),*B=malloc(gn*4);unsigned char*occ=calloc(gn,1);
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){size_t e=((size_t)i*ny+j)*nz+k,g=((size_t)(i/q)*gy+j/q)*gz+k/q;float T=s->T[e];if(T>.04f){float a=fminf(1,(T-.04f)*3);const float*c=F+3*(int)(fminf(T,.999f)*63);for(int m=0;m<3;m++)G[g+gn*m]+=c[m]*a/64;}
    if(T>.03f||s->S[e]>.01f)for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++)occ[((size_t)cl(i/q+a,gx)*gy+cl(j/q+b,gy))*gz+cl(k/q+c,gz)]=1;}
  for(int m=0;m<3;m++)for(int r=0;r<5;r++){float*g=G+gn*m;for(int ax=0;ax<3;ax++){size_t st=ax==0?(size_t)gy*gz:ax==1?gz:1;int na=ax==0?gx:ax==1?gy:gz;memcpy(B,g,gn*4);
      for(int i=0;i<gx;i++)for(int j=0;j<gy;j++)for(int k=0;k<gz;k++){size_t e=((size_t)i*gy+j)*gz+k;int c=ax==0?i:ax==1?j:k;g[e]=(B[e]*2+(c?B[e-st]:0)+(c<na-1?B[e+st]:0))*.25f*1.0f;}}}
  float R=h*.6f;
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){float*o=out+4*((size_t)y*W+x);o[0]=o[1]=o[2]=o[3]=0;float a=(x+.5f-W*.5f)*px,b=(Hh*.5f-y-.5f)*px,O[3],D[3];for(int m=0;m<3;m++){float v=K[3+m]*a+K[6+m]*b;if(K[12]>0){O[m]=K[m];D[m]=K[9+m]+v;}else{O[m]=K[m]+v;D[m]=K[9+m];}}
    float t0=0,t1=tiefe[(size_t)y*W+x];float lo[3]={s->ox,s->oy,s->oz},hi[3]={s->ox+(nx-1)*h,s->oy+(ny-1)*h,s->oz+(nz-1)*h};
    for(int m=0;m<3;m++){float d=D[m];if(fabsf(d)<1e-5f){if(O[m]<lo[m]||O[m]>hi[m])t1=-1;continue;}float p=(lo[m]-O[m])/d,r=(hi[m]-O[m])/d;if(p>r){float c=p;p=r;r=c;}if(p>t0)t0=p;if(r<t1)t1=r;}
    if(t1<=t0)continue;float tr=1;float j=(hs(x,y,3,5)+1)*.5f;
    for(float t=t0+j*R;t<t1&&tr>.012f;t+=R){float X=(O[0]+D[0]*t-lo[0])/h,Y=(O[1]+D[1]*t-lo[1])/h,Z=(O[2]+D[2]*t-lo[2])/h;size_t g=((size_t)cl((int)X/q,gx)*gy+cl((int)Y/q,gy))*gz+cl((int)Z/q,gz);if(!occ[g]){t+=h*1.2f;continue;}
      float T=smp(s->T,nx,ny,nz,X,Y,Z),S=smp(s->S,nx,ny,nz,X,Y,Z);if(T<.02f&&S<.005f)continue;
      float e=(T-.05f)/.4f;e=e<0?0:e>1?1:e;e=e*e*(3-2*e);float df=e*par[0],ds=S*par[1],dd=df+ds;if(dd<1e-4f)continue;float al=1-expf(-dd*R),fi=fminf(T,.999f)*63;int ii=(int)fi;fi-=ii;if(ii>62)ii=62;
      for(int m=0;m<3;m++){float c=lerp_(F[3*ii+m],F[3*ii+3+m],fi);float gl=smp(G+gn*m,gx,gy,gz,X/q-.4f,Y/q-.4f,Z/q-.4f);o[m]+=tr*al*(c*df+par[2+m]*(par[5]+gl*par[6])*ds)/dd;}
      tr*=1-al;}
    o[3]=1-tr;}
  free(G);free(B);free(occ);}
