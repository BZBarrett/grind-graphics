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
static float map(V p,int*id){
 float d=1e9,t;int i=0;
 #define U(e,n) t=(e);if(t<d){d=t;i=n;}
 U(box(p,v(0,-.95,0),v(3.6,.8,1.5),.06),1)                       // soil
 U(box(p,v(0,-.1,0),v(3.6,.07,1.5),.04),2)                       // pavement
 U(box(p,v(2.55,1.45,-.35),v(.72,1.5,.8),.05),3)                 // building
 for(int r=0;r<4;r++)for(int c=0;c<2;c++){U(box(p,v(2.25+c*.6,.62+r*.62,.45),v(.17,.2,.04),.02),4)}
 float tr=cap(p,v(0,-.1,.2),v(0,1.5,.2),.17,.12);
 tr=smin(tr,cap(p,v(0,1.1,.2),v(-.5,1.8,.2),.09,.05),.12);tr=smin(tr,cap(p,v(0,1.2,.2),v(.5,1.9,.3),.09,.05),.12);
 U(tr,5)
 static const float C[9][4]={{0,2.35,.2,.78},{-.72,2.0,.25,.56},{.72,2.05,.2,.58},{-.35,2.85,.1,.5},{.4,2.85,.15,.5},{0,2.05,.75,.5},{-.45,2.35,.65,.42},{.5,2.4,.65,.42},{0,1.85,-.3,.5}};
 float cr=1e9;for(int k=0;k<9;k++)cr=smin(cr,len(sub(p,v(C[k][0],C[k][1],C[k][2])))-C[k][3],.09);
 if(cr<.3)cr+=.018f*sinf(17*p.x+1)*sinf(17*p.y)*sinf(17*p.z);
 U(cr,6)
 float ro=1e9;static const float Q[6][4]={{-1.25,-1.0,1.5,.03},{1.2,-.95,1.5,.03},{-.55,-1.45,1.5,.03},{.6,-1.5,1.5,.03},{0,-1.6,1.5,.03},{-1.9,-.65,1.5,.02}};
 for(int k=0;k<6;k++){V m=v(Q[k][0]*.45f,Q[k][1]*.42f-.12f,1.5);ro=smin(ro,cap(p,v(0,-.3,1.47),m,.09,.065),.05);ro=smin(ro,cap(p,m,v(Q[k][0],Q[k][1],Q[k][2]),.065,Q[k][3]),.04);}
 U(ro,7)
 U(len(sub(p,v(-2.75,3.15,-.2)))-.48,8)
 U(smin(cap(p,v(1.25,.1,.75),v(1.25,.5,.75),.14,.12),1e3,.1),9) U(len(sub(p,v(1.25,.8,.75)))-.15,10)
 *id=i;return d;}
static V nrm(V p){int i;float e=.0015;return norm(v(map(add(p,v(e,0,0)),&i)-map(sub(p,v(e,0,0)),&i),map(add(p,v(0,e,0)),&i)-map(sub(p,v(0,e,0)),&i),map(add(p,v(0,0,e)),&i)-map(sub(p,v(0,0,e)),&i)));}
static float shadow(V o,V d){float r=1,t=.03;int i;for(int k=0;k<60&&t<9;k++){float h=map(add(o,mul(d,t)),&i);if(i==8&&h<.05)break;if(h<.001)return 0;r=fminf(r,9*h/t);t+=h<.02?.02:h>.3?.3:h;}return r<0?0:r;}
static float ao(V p,V n){float s=0,w=1;int i;for(int k=1;k<=5;k++){float h=.07f*k;s+=w*(h-map(add(p,mul(n,h)),&i));w*=.7f;}s=1-1.35f*s;return s<0?0:s>1?1:s;}
int main(int c,char**a){int W=1440,H=960;unsigned char*o=malloc(W*H*3);
 V ro=v(-1.1,3.6,11.5),ta=v(0.02,.86,0),f=norm(sub(ta,ro)),r=norm(cross(f,v(0,1,0))),u=cross(r,f);V L=norm(v(-.62,.78,.5));
 static const float A[11][3]={{1,1,1},{.62,.44,.33},{.5,.51,.54},{.93,.86,.76},{.42,.6,.78},{.5,.33,.22},{.36,.66,.36},{.86,.7,.52},{1,.78,.2},{.85,.35,.3},{.93,.75,.62}};
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float s[3]={0,0,0};
  for(int q=0;q<4;q++){float px=((x+.25f+.5f*(q&1))/W*2-1)*1.5f,py=1-(y+.25f+.5f*(q>>1))/H*2;V d=norm(add(add(mul(r,px*.302f),mul(u,py*.302f)),f));
   float t=7;int id=0,hit=0;for(int k=0;k<140&&t<22;k++){float h=map(add(ro,mul(d,t)),&id);if(h<.0012f*t*.3f){hit=1;break;}t+=h*.85f;}
   float bg=.93f+.05f*py;float C[3]={bg*.99f,bg*.985f,bg*.975f};
   if(hit){V p=add(ro,mul(d,t)),n=nrm(p);float df=fmaxf(dot(n,L),0),sh=df>0?shadow(add(p,mul(n,.01)),L):0,k=ao(p,n);float sk=.5f+.5f*n.y,rim=powf(1-fmaxf(-dot(n,d),0),3);
    float al[3]={A[id][0],A[id][1],A[id][2]};
    if(id==1&&p.y<-1.05f){al[0]*=.85f;al[1]*=.85f;al[2]*=.85f;}
    for(int j=0;j<3;j++){float sun=(j==0?1.0f:j==1?.95f:.86f),sky=(j==0?.5f:j==1?.54f:.62f);C[j]=al[j]*(1.05f*df*sh*sun+sky*k*(.55f+.45f*sk)+.1f*k)+.08f*rim;if(id==8)C[j]=al[j]*(.92f+.14f*fmaxf(dot(n,L),0));}
   }
   for(int j=0;j<3;j++)s[j]+=C[j]/4;}
  for(int j=0;j<3;j++){float g=powf(fminf(s[j],1),.92f);o[(y*W+x)*3+j]=(unsigned char)(255*g);}}
 FILE*F=fopen(a[1],"wb");fprintf(F,"P6\n%d %d\n255\n",W,H);fwrite(o,1,W*H*3,F);fclose(F);return 0;}
