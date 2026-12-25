// Clay-style 3D render of the street-tree scene (signed-distance ray march).
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
typedef struct{float x,y,z;}V;
static V v(float a,float b,float c){V r={a,b,c};return r;}
static V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static float len(V a){return sqrtf(dot(a,a));}
static V norm(V a){return mul(a,1/len(a));}
static V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static float box(V p,V c,V h,float r){V q=v(fabsf(p.x-c.x)-h.x+r,fabsf(p.y-c.y)-h.y+r,fabsf(p.z-c.z)-h.z+r);
 V m=v(fmaxf(q.x,0),fmaxf(q.y,0),fmaxf(q.z,0));return len(m)+fminf(fmaxf(q.x,fmaxf(q.y,q.z)),0)-r;}
static float cap(V p,V a,V b,float r0,float r1){V pa=sub(p,a),ba=sub(b,a);float h=dot(pa,ba)/dot(ba,ba);h=h<0?0:h>1?1:h;return len(sub(pa,mul(ba,h)))-(r0+(r1-r0)*h);}
static float smin(float a,float b,float k){float h=fmaxf(k-fabsf(a-b),0)/k;return fminf(a,b)-h*h*k*.25f;}
static float cone(V p,V a,V b,float r){V ba=sub(b,a);float L=len(ba);V n=mul(ba,1/L);V q=sub(p,a);float h=dot(q,n);float rad=len(sub(q,mul(n,h)));float rr=r*(1-h/L);float d=(rad-rr)*.8f;return fmaxf(d,fmaxf(-h,h-L));}
static float map(V p,int*id){float d=1e9,t;int i=0;
 #define U(e,n) t=(e);if(t<d){d=t;i=n;}
 U(p.y+.02f,1)
 static const float B[4]={1.75,1.3,.92,.55};
 U(box(p,v(-3.3,.03,0),v(1.75,.05,.62),.04),2)
 for(int k=0;k<4;k++){U(box(p,v(-4.5+k*.8,B[k]/2+.08,0),v(.28,B[k]/2,.28),.09),3+k)}
 U(box(p,v(.75,.32,-.75),v(.85,.3,.42),.2),7) U(box(p,v(3.95,.32,-.75),v(.85,.3,.42),.2),8) U(box(p,v(2.35,.32,1.15),v(.85,.3,.42),.2),9)
 U(cap(p,v(1.8,.2,-.75),v(2.55,.2,-.75),.06,.06),10) U(cone(p,v(2.5,.2,-.75),v(2.95,.2,-.75),.17),10)
 U(cap(p,v(3.85,.2,-.1),v(3.55,.2,.6),.06,.06),10) U(cone(p,v(3.58,.2,.55),v(3.33,.2,.98),.17),10)
 U(cap(p,v(1.3,.2,.95),v(1.02,.2,.42),.06,.06),10) U(cone(p,v(1.05,.2,.48),v(.84,.2,.02),.17),10)
 *id=i;return d;}
static V nrm(V p){int i;float e=.0015;return norm(v(map(add(p,v(e,0,0)),&i)-map(sub(p,v(e,0,0)),&i),map(add(p,v(0,e,0)),&i)-map(sub(p,v(0,e,0)),&i),map(add(p,v(0,0,e)),&i)-map(sub(p,v(0,0,e)),&i)));}
static float shadow(V o,V d){float r=1,t=.03;int i;for(int k=0;k<60&&t<9;k++){float h=map(add(o,mul(d,t)),&i);if(h<.001)return 0;r=fminf(r,9*h/t);t+=h<.02?.02:h>.3?.3:h;}return r<0?0:r;}
static float ao(V p,V n){float s=0,w=1;int i;for(int k=1;k<=5;k++){float h=.07f*k;s+=w*(h-map(add(p,mul(n,h)),&i));w*=.7f;}s=1-1.35f*s;return s<0?0:s>1?1:s;}
int main(int c,char**a){int W=1200,H=450;unsigned char*o=malloc(W*H*3);
 V ro=v(-.2,5.6,11.5),ta=v(-.2,.42,.15),f=norm(sub(ta,ro)),r=norm(cross(f,v(0,1,0))),u=cross(r,f);V L=norm(v(-.62,.78,.5));
 static const float A[11][3]={{1,1,1},{.86,.87,.89},{.72,.74,.78},{.36,.66,.36},{.95,.72,.2},{.36,.58,.82},{.86,.36,.3},{.62,.78,.92},{.62,.82,.6},{.96,.82,.5},{.35,.4,.5}};
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float s[3]={0,0,0};
  for(int q=0;q<4;q++){float px=((x+.25f+.5f*(q&1))/W*2-1)*2.6667f,py=1-(y+.25f+.5f*(q>>1))/H*2;V d=norm(add(add(mul(r,px*.172f),mul(u,py*.172f)),f));
   float t=7;int id=0,hit=0;for(int k=0;k<140&&t<22;k++){float h=map(add(ro,mul(d,t)),&id);if(h<.0012f*t*.3f){hit=1;break;}t+=h*.85f;}
   float bg=1.06f;float C[3]={bg*.99f,bg*.985f,bg*.975f};
   if(hit){V p=add(ro,mul(d,t)),n=nrm(p);float df=fmaxf(dot(n,L),0),sh=df>0?shadow(add(p,mul(n,.01)),L):0,k=ao(p,n);float sk=.5f+.5f*n.y,rim=powf(1-fmaxf(-dot(n,d),0),3);
    float al[3]={A[id][0],A[id][1],A[id][2]};
    if(id==1&&p.y<-1.05f){al[0]*=.85f;al[1]*=.85f;al[2]*=.85f;}
    for(int j=0;j<3;j++){float sun=(j==0?1.0f:j==1?.95f:.86f),sky=(j==0?.5f:j==1?.54f:.62f);C[j]=al[j]*(1.05f*df*sh*sun+sky*k*(.55f+.45f*sk)+.1f*k)+.08f*rim;}
   }
   for(int j=0;j<3;j++)s[j]+=C[j]/4;}
  for(int j=0;j<3;j++){float g=powf(fminf(s[j],1),.92f);o[(y*W+x)*3+j]=(unsigned char)(255*g);}}
 FILE*F=fopen(a[1],"wb");fprintf(F,"P6\n%d %d\n255\n",W,H);fwrite(o,1,W*H*3,F);fclose(F);return 0;}
