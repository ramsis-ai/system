// Entfernungsfelder: Rundkegel, Ellipsoid, Kasten, Halbraum; weich verschmolzen. gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC
#include <math.h>
typedef struct{float t,op,k,mir;float m[12];float p[8];}Pr; // op 0 vereinen,1 abziehen,2 schneiden
static inline float smin(float a,float b,float k){if(k<=0)return a<b?a:b;float h=k-fabsf(a-b);h=h>0?h/k:0;return (a<b?a:b)-h*h*k*.25f;}
static inline float pr(const Pr*q,float x,float y,float z){const float*m=q->m,*p=q->p;float X=m[0]*x+m[1]*y+m[2]*z+m[3],Y=m[4]*x+m[5]*y+m[6]*z+m[7],Z=m[8]*x+m[9]*y+m[10]*z+m[11];int t=(int)q->t;
 if(t==0){float dx=p[3]-p[0],dy=p[4]-p[1],dz=p[5]-p[2],L=dx*dx+dy*dy+dz*dz,ux=X-p[0],uy=Y-p[1],uz=Z-p[2];float s=L>1e-9f?(ux*dx+uy*dy+uz*dz)/L:0;s=s<0?0:s>1?1:s;ux-=dx*s;uy-=dy*s;uz-=dz*s;return sqrtf(ux*ux+uy*uy+uz*uz)-(p[6]+(p[7]-p[6])*s);}
 if(t==1){float a=X/p[0],b=Y/p[1],c=Z/p[2],k0=sqrtf(a*a+b*b+c*c);a/=p[0];b/=p[1];c/=p[2];float k1=sqrtf(a*a+b*b+c*c);return k1>1e-6f?k0*(k0-1)/k1:-p[0];}
 if(t==2){float r=p[3],a=fabsf(X)-p[0]+r,b=fabsf(Y)-p[1]+r,c=fabsf(Z)-p[2]+r;float mx=a>b?a:b;mx=mx>c?mx:c;a=a>0?a:0;b=b>0?b:0;c=c>0?c:0;return sqrtf(a*a+b*b+c*c)+(mx<0?mx:0)-r;}
 return X*p[0]+Y*p[1]+Z*p[2]-p[3];}
static inline float ev(const Pr*q,int n,float x,float y,float z){float r=1e3f;for(int i=0;i<n;i++){float X=q[i].mir>0?fabsf(x):x,d=pr(q+i,X,y,z);int o=(int)q[i].op;r=o==0?smin(r,d,q[i].k):o==1?-smin(-r,d,q[i].k):-smin(-r,-d,q[i].k);}return r;}
void grid(const Pr*q,int n,const float*b,float h,int nx,int ny,int nz,float*o){
#pragma omp parallel for schedule(dynamic,2)
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++)o[((long)i*ny+j)*nz+k]=ev(q,n,b[0]+i*h,b[1]+j*h,b[2]+k*h);}
void at(const Pr*q,int n,const float*P,int m,float*o){for(int i=0;i<m;i++)o[i]=ev(q,n,P[3*i],P[3*i+1],P[3*i+2]);}
