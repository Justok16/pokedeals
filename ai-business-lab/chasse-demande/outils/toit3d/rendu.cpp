// Petit traceur de chemins (DIG16, 02/01/2027) : lumière du ciel + soleil, matières procédurales, ombres sur fond uni.
// g++ -O3 -march=native -ffast-math -pthread rendu.cpp -o rendu
// ./rendu scene.bin sortie.ppm largeur hauteur u0 v0 u1 v1 passes neuf(0/1)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <algorithm>
#include <cstring>
using namespace std; typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}V operator+(V o)const{return V(x+o.x,y+o.y,z+o.z);}V operator-(V o)const{return V(x-o.x,y-o.y,z-o.z);}V operator*(F s)const{return V(x*s,y*s,z*s);}V operator*(V o)const{return V(x*o.x,y*o.y,z*o.z);}V operator-()const{return V(-x,-y,-z);}F operator[](int i)const{return i==0?x:i==1?y:z;}};
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V nor(V a){return a*(1.f/sqrtf(max(1e-20f,dot(a,a))));}static inline V mix(V a,V b,F t){return a*(1-t)+b*t;}static inline F mixf(F a,F b,F t){return a+(b-a)*t;}
static inline F cl(F x){return x<0?0:x>1?1:x;}static inline F ss(F a,F b,F x){F t=cl((x-a)/(b-a));return t*t*(3-2*t);}
struct Rng{uint64_t s;Rng(uint64_t a):s(a*0x9E3779B97F4A7C15ull+0x1234567){for(int i=0;i<3;i++)f();}F f(){s^=s>>12;s^=s<<25;s^=s>>27;return ((s*0x2545F4914F6CDD1Dull)>>40)*(1.f/16777216.f);}};
// --- bruit
static inline uint32_t hh(int x,int y,int z){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u+(uint32_t)z*2147483647u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static inline F h1(int x,int y,int z){return (hh(x,y,z)&0xffffff)*(1.f/16777216.f);}
static F vn(V p){int x=(int)floorf(p.x),y=(int)floorf(p.y),z=(int)floorf(p.z);F fx=p.x-x,fy=p.y-y,fz=p.z-z;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);
 F a=mixf(mixf(h1(x,y,z),h1(x+1,y,z),fx),mixf(h1(x,y+1,z),h1(x+1,y+1,z),fx),fy),b=mixf(mixf(h1(x,y,z+1),h1(x+1,y,z+1),fx),mixf(h1(x,y+1,z+1),h1(x+1,y+1,z+1),fx),fy);return mixf(a,b,fz);}
static F fbm(V p,int o){F s=0,a=.5,t=0;for(int i=0;i<o;i++){s+=a*vn(p);t+=a;a*=.5;p=p*2.03f+V(17.1,3.7,9.2);}return s/t;}
// cellules 2D : F1, F2 et identifiant
static void cell(F u,F v,F&f1,F&f2,F&id){int x=(int)floorf(u),y=(int)floorf(v);f1=f2=9;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){F cx=x+i+.15f+.7f*h1(x+i,y+j,1),cy=y+j+.22f+.56f*h1(x+i,y+j,2);F d=sqrtf((cx-u)*(cx-u)+(cy-v)*(cy-v));if(d<f1){f2=f1;f1=d;id=h1(x+i,y+j,3);}else if(d<f2)f2=d;}}
// --- scène
struct Tri{V a,e1,e2;};struct Att{V n[3];F uv[6];int m;F r;};
vector<Tri>T;vector<Att>A;struct N{F lo[3];int l;F hi[3];int n;};vector<N>B;vector<int>I;
V CAM,FW,RT,UP;F FOV;V SUN;int NEUF=0;V FOND;
static int build(vector<V>&lo,vector<V>&hi,int s,int e){int id=B.size();B.push_back(N());F l[3]={1e9,1e9,1e9},h[3]={-1e9,-1e9,-1e9},cl_[3]={1e9,1e9,1e9},ch[3]={-1e9,-1e9,-1e9};
 for(int i=s;i<e;i++)for(int k=0;k<3;k++){F a=lo[I[i]][k],b=hi[I[i]][k],c=(a+b)*.5f;l[k]=min(l[k],a);h[k]=max(h[k],b);cl_[k]=min(cl_[k],c);ch[k]=max(ch[k],c);}
 N n;memcpy(n.lo,l,12);memcpy(n.hi,h,12);int c=e-s;if(c<=3){n.l=s;n.n=c;B[id]=n;return id;}
 F best=1e30;int bx=-1,bs=0;const int K=16;for(int k=0;k<3;k++){F w=ch[k]-cl_[k];if(w<1e-7)continue;int cn[K]={0};F bl[K][3],bh[K][3];for(int b=0;b<K;b++)for(int q=0;q<3;q++){bl[b][q]=1e9;bh[b][q]=-1e9;}
  for(int i=s;i<e;i++){F cc=(lo[I[i]][k]+hi[I[i]][k])*.5f;int b=min(K-1,(int)((cc-cl_[k])/w*K));cn[b]++;for(int q=0;q<3;q++){bl[b][q]=min(bl[b][q],lo[I[i]][q]);bh[b][q]=max(bh[b][q],hi[I[i]][q]);}}
  F ar[K];int ac[K];F tl[3]={1e9,1e9,1e9},th[3]={-1e9,-1e9,-1e9};int t=0;for(int b=K-1;b>0;b--){for(int q=0;q<3;q++){tl[q]=min(tl[q],bl[b][q]);th[q]=max(th[q],bh[b][q]);}t+=cn[b];F x=th[0]-tl[0],y=th[1]-tl[1],z=th[2]-tl[2];ar[b]=x*y+y*z+z*x;ac[b]=t;}
  F ul[3]={1e9,1e9,1e9},uh[3]={-1e9,-1e9,-1e9};t=0;for(int b=0;b<K-1;b++){for(int q=0;q<3;q++){ul[q]=min(ul[q],bl[b][q]);uh[q]=max(uh[q],bh[b][q]);}t+=cn[b];if(!t||!ac[b+1])continue;F x=uh[0]-ul[0],y=uh[1]-ul[1],z=uh[2]-ul[2];F co=(x*y+y*z+z*x)*t+ar[b+1]*ac[b+1];if(co<best){best=co;bx=k;bs=b;}}}
 int m;if(bx<0)m=(s+e)/2;else{F w=ch[bx]-cl_[bx];m=partition(I.begin()+s,I.begin()+e,[&](int i){F cc=(lo[i][bx]+hi[i][bx])*.5f;return min(K-1,(int)((cc-cl_[bx])/w*K))<=bs;})-I.begin();if(m==s||m==e)m=(s+e)/2;}
 build(lo,hi,s,m);int r=build(lo,hi,m,e);n.l=r;n.n=0;B[id]=n;return id;}
struct H{F t,u,v;int i;};
static bool hit(V o,V d,F tm,H&h,bool any){V iv(1/(fabsf(d.x)<1e-9f?1e-9f:d.x),1/(fabsf(d.y)<1e-9f?1e-9f:d.y),1/(fabsf(d.z)<1e-9f?1e-9f:d.z));h.t=tm;h.i=-1;int st[64],sp=0;st[sp++]=0;
 while(sp){int q=st[--sp];for(;;){const N&n=B[q];F a=(n.lo[0]-o.x)*iv.x,b=(n.hi[0]-o.x)*iv.x,c=(n.lo[1]-o.y)*iv.y,e=(n.hi[1]-o.y)*iv.y,f=(n.lo[2]-o.z)*iv.z,g=(n.hi[2]-o.z)*iv.z;F t0=max(max(min(a,b),min(c,e)),max(min(f,g),0.f)),t1=min(min(max(a,b),max(c,e)),min(max(f,g),h.t));if(t0>t1)break;
  if(n.n){for(int k=0;k<n.n;k++){int i=I[n.l+k];const Tri&t=T[i];V p=cross(d,t.e2);F det=dot(t.e1,p);if(fabsf(det)<1e-12f)continue;F in=1/det;V s=o-t.a;F u=dot(s,p)*in;if(u<0||u>1)continue;V qv=cross(s,t.e1);F v=dot(d,qv)*in;if(v<0||u+v>1)continue;F tt=dot(t.e2,qv)*in;if(tt>1e-5f&&tt<h.t){h.t=tt;h.u=u;h.v=v;h.i=i;if(any)return true;}}break;}
  int ax=0;V cd=d;F w=0;{const N&L=B[q+1],&R=B[n.l];F m=0;for(int k=0;k<3;k++){F df=(R.lo[k]+R.hi[k])-(L.lo[k]+L.hi[k]);if(fabsf(df)>fabsf(m)){m=df;ax=k;}}w=m*cd[ax];}
  if(w>=0){st[sp++]=n.l;q=q+1;}else{st[sp++]=q+1;q=n.l;}}}
 return h.i>=0;}
static V sky(V d){F t=cl(d.z*.9f+.1f);V c=mix(V(.95f,.97f,1.0f),V(.50f,.68f,.98f),powf(t,.6f));F s=max(0.f,dot(d,SUN));return c*1.05f+V(1.0f,.80f,.55f)*(powf(s,12)*.55f);}
// --- matières : couleur, rugosité métal, relief
struct M{V c;F met,ro;};
static F pierre(F u,F v,F&id,V p){u+=.10f*(vn(V(p.x*2.1f,p.y*2.1f,p.z*2.1f))-.5f);v+=.10f*(vn(V(p.z*2.7f+9,p.x*2.7f,p.y*2.7f))-.5f);F a,b;cell(u/.25f,v/.135f,a,b,id);return ss(.02f,.20f,b-a);}
static F taille(F u,F v,F&id){F hh_=.30f;F r=floorf(v/hh_);F off=h1((int)r,5,1)*.5f;F w=.52f;F c=floorf((u+off)/w);id=h1((int)r,(int)c,7);F du=fabsf((u+off)/w-c-.5f)*w,dv=fabsf(v/hh_-r-.5f)*hh_;F e=min(w*.5f-du,hh_*.5f-dv);return ss(.002f,.009f,e);}
static F mousse(V p){if(NEUF||p.y>-.15f)return 0;F g=ss(-1.5f,-3.3f,p.x+.9f*(vn(p*1.3f)-.5f))*ss(.1f,1.6f,-p.y+.6f*(vn(p*1.7f+V(4,4,4))-.5f));return g;}
static F relief(int m,V p,V n,F u,F v){F id;switch(m){
 case 1:case 11:return .0045f*fbm(p*26,3)+.0012f*fbm(p*130,2);
 case 2:{F a=fabsf(n.x)>.7f?p.y:p.x;return .009f*pierre(a,p.z,id,p)+.011f*fbm(p*16,4);}
 case 3:{F a=fabsf(n.x)>.7f?p.y:p.x;return .003f*taille(a,p.z,id)+.003f*fbm(p*34,3);}
 case 4:return .0016f*fbm(p*5,2);
 case 5:{return .0022f*fbm(V(u*3,v*60,p.y*1),3);}
 case 6:return .010f*fbm(p*95,3);case 7:return .012f*fbm(p*32,4);case 16:return .0004f*fbm(p*9,2);case 17:return .0018f*fbm(p*60,3);case 15:return .0022f*fbm(V(p.x*12,p.y*40,p.z*40),3);case 14:return .0012f*fbm(p*50,2);default:return 0;}}
static M matiere(int m,V p,V n,F u,F v,F r,bool fin){M o;o.met=0;o.ro=.5f;F id=0;switch(m){
 case 0:o.c=V(.58f,.60f,.60f);break;
 case 1:case 11:{V pal[6]={V(.60f,.275f,.150f),V(.66f,.365f,.215f),V(.52f,.215f,.118f),V(.70f,.450f,.290f),V(.45f,.215f,.135f),V(.62f,.315f,.185f)};F q=r*6;int i=(int)q;if(i>5)i=5;V c=mix(pal[i],pal[(i+1)%6],q-i);
  if(m==11||NEUF){c=mix(V(.62f,.285f,.155f),c,.34f);o.c=c*(.90f+.2f*fbm(p*18,2));break;}
  F a=fbm(p*7+V(r*40,0,0),3),b=fbm(p*33,3);c=c*(.62f+.72f*a);c=mix(c,V(.30f,.25f,.20f),.55f*ss(.50f,.74f,b));
  F g0=fbm(p*6.5f+V(21,5,8),3),g1=fbm(p*48+V(r*9,2,2),3),g2=fbm(p*31+V(2,r*7,5),3);F k1=ss(.50f,.66f,g0),k2=ss(.52f,.68f,fbm(p*5+V(1,31,4),2));c=mix(c,V(.60f,.59f,.50f),.62f*k1*ss(.57f,.68f,g1));c=mix(c,V(.58f,.43f,.15f),.55f*k2*ss(.62f,.71f,g2));
  F mo=mousse(p);F t=cl(mo*1.25f)*ss(.30f,.62f,fbm(p*9+V(3,1,2),3)+.34f*mo);c=mix(c,V(.085f,.085f,.060f),.80f*t);c=mix(c,V(.13f,.17f,.045f),.55f*mo*ss(.52f,.70f,fbm(p*21,3)));o.c=c;break;}
 case 2:{F a=fabsf(n.x)>.7f?p.y:p.x;F j=pierre(a,p.z,id,p);V s=mix(V(.70f,.60f,.44f),V(.80f,.74f,.61f),id);s=s*(.72f+.5f*fbm(p*9,3));if(id>.8f)s=s*V(.90f,.84f,.76f);o.c=mix(V(.74f,.69f,.58f)*(.84f+.3f*fbm(p*40,2)),s,j);
   if(!NEUF&&fabsf(n.y)>.7f&&p.y<0){F x=p.x-3.55f-.10f*(vn(V(p.z*3,1,1))-.5f);F c=ss(.42f,.03f,fabsf(x))*ss(.1f,3.4f,p.z)*(.45f+.95f*fbm(V(p.x*20,0,p.z*1.3f),3));o.c=mix(o.c,V(.17f,.17f,.125f),cl(.95f*c));}
   F bas=ss(.55f,.0f,p.z)*.35f;o.c=mix(o.c,V(.40f,.38f,.32f),bas);break;}
 case 3:{F a=fabsf(n.x)>.7f?p.y:p.x;F j=taille(a,p.z,id);o.c=mix(V(.58f,.54f,.46f),V(.83f,.77f,.64f)*(.84f+.16f*id)*(.80f+.36f*fbm(p*12,3)),j);
   if(!NEUF&&p.z>5.0f){F t=ss(.42f,.70f,fbm(V(p.x*5,p.y*5,p.z*1.7f),3));o.c=mix(o.c,V(.25f,.24f,.20f),.62f*t);}break;}
 case 4:{F t=fbm(p*4,3);o.c=V(.52f,.56f,.60f)*(NEUF?1.12f:(.72f+.44f*t));o.met=.62f;o.ro=.34f;if(!NEUF){F b=ss(.56f,.72f,fbm(p*12,3));o.c=mix(o.c,V(.62f,.63f,.62f),.5f*b);}break;}
 case 5:{F g=fbm(V(u*2.2f,v*46+r*30,r*9),3);V a=mix(V(.50f,.34f,.20f),V(.66f,.49f,.31f),r);o.c=a*(.62f+.72f*g);break;}
 case 6:{F t=fbm(p*38,2),g=fbm(p*2.3f+V(7,7,7),2);V a=mix(V(.050f,.060f,.020f),V(.150f,.165f,.045f),cl(.15f+.85f*r*t*1.8f));a=mix(a,V(.215f,.190f,.085f),.75f*ss(.45f,.72f,g));o.c=a;break;}
 case 7:o.c=V(.66f,.60f,.49f)*(.66f+.6f*fbm(p*14,3));break;
 case 8:o.c=V(.05f,.07f,.08f);o.met=1;o.ro=.04f;break;
 case 9:o.c=V(.205f,.330f,.375f)*(.88f+.24f*fbm(V(u*3,v*40,1),2));break;
 case 10:o.c=V(.30f,.25f,.19f);break;
 case 12:o.c=mix(V(.30f,.15f,.045f),V(.44f,.33f,.10f),r);break;
 case 13:o.c=V(.80f,.80f,.76f);break;
 case 14:{V a=mix(V(.52f,.19f,.10f),V(.60f,.26f,.14f),r);o.c=a*(.84f+.3f*fbm(p*16,2));break;}
 case 15:{o.c=mix(V(.085f,.105f,.130f),V(.190f,.215f,.245f),r)*(.80f+.4f*fbm(p*14,3));o.met=.18f;o.ro=.42f;break;}
 case 16:o.c=V(.235f,.275f,.300f)*(.94f+.12f*fbm(p*4,2));o.met=.22f;o.ro=.38f;break;
 case 17:{F t=fbm(p*6,4);o.c=V(.33f,.335f,.32f)*(.45f+.95f*t);o.c=mix(o.c,V(.11f,.11f,.095f),.5f*ss(.50f,.72f,fbm(p*11+V(5,5,5),3)));F l1,l2,li;cell(p.x*15,p.y*15,l1,l2,li);if(li>.62f)o.c=mix(o.c,V(.58f,.57f,.42f),.6f*ss(.34f,.18f,l1+.3f*(fbm(p*60,2)-.5f)));break;}
 default:o.c=V(.5f,.5f,.5f);}return o;}
static void base(V n,V&t,V&b){F s=n.z>=0?1:-1,a=-1/(s+n.z),c=n.x*n.y*a;t=V(1+s*n.x*n.x*a,s*c,-s*n.x);b=V(c,s+n.y*n.y*a,-n.y);}
static V cosd(V n,Rng&g){F a=6.2831853f*g.f(),r=g.f(),q=sqrtf(r);V t,b;base(n,t,b);return nor(t*(q*cosf(a))+b*(q*sinf(a))+n*sqrtf(max(0.f,1-r)));}
static const V SOL(4.15f,3.55f,2.70f);// éclairement du soleil
static V trace(V o,V d,Rng&g,bool&sol){V L,W(1,1,1);sol=false;
 for(int b=0;b<5;b++){H h;if(!hit(o,d,1e9,h,false)){if(b==0){sol=true;return V(1,1,1);}V s=sky(d);F m=max(s.x,max(s.y,s.z));if(m>6)s=s*(6/m);L=L+W*s;break;}
  const Tri&t=T[h.i];const Att&a=A[h.i];V p=o+d*h.t;V ng=nor(cross(t.e1,t.e2));F w=1-h.u-h.v;V n=nor(a.n[0]*w+a.n[1]*h.u+a.n[2]*h.v);if(dot(ng,d)>0)ng=-ng;if(dot(n,ng)<0)n=-n;
  F u=a.uv[0]*w+a.uv[2]*h.u+a.uv[4]*h.v,v=a.uv[1]*w+a.uv[3]*h.u+a.uv[5]*h.v;
  if(a.m==0&&b==0)sol=true;
  M m=matiere(a.m,p,ng,u,v,a.r,b==0);
  if(b<2&&a.m!=0){V tt,bb;base(n,tt,bb);F e=.0022f;F r0=relief(a.m,p,ng,u,v);F r1=relief(a.m,p+tt*e,ng,u+dot(tt,V(1,0,0))*e,v+dot(tt,V(0,1,0))*e),r2=relief(a.m,p+bb*e,ng,u+dot(bb,V(1,0,0))*e,v+dot(bb,V(0,1,0))*e);F gx=(r1-r0)/e,gy=(r2-r0)/e;F mg=sqrtf(gx*gx+gy*gy);if(mg>1.1f){gx*=1.1f/mg;gy*=1.1f/mg;}V nn=nor(n-tt*gx-bb*gy);if(dot(nn,ng)>.05f&&dot(nn,d)<0)n=nn;}
  V q=p+ng*2e-4f;
  // soleil
  {V st,sb;base(SUN,st,sb);F an=6.2831853f*g.f(),rr=.022f*sqrtf(g.f());V l=nor(SUN+st*(rr*cosf(an))+sb*(rr*sinf(an)));F c=dot(n,l),cg=dot(ng,l);
   if(c>0&&cg>0){H s;if(!hit(q,l,1e9,s,true)){V f=m.c*((1-m.met)*.31831f);if(m.met>0){V hv=nor(l-d);F nh=max(0.f,dot(n,hv)),al=m.ro*m.ro,a2=al*al,dd=nh*nh*(a2-1)+1;F D=a2/(3.14159f*dd*dd);F nv=max(.05f,-dot(n,d)),k=al*.5f;F G=1/((c*(1-k)+k)*(nv*(1-k)+k)*4);F fr=powf(1-max(0.f,-dot(hv,d)),5);V F0=a.m==8?V(.05f,.05f,.05f):m.c;V ff=F0+(V(1,1,1)-F0)*fr;f=f+ff*(min(D*G,8.f)*m.met);}L=L+W*f*SOL*c;}}}
  // rebond
  if(m.met>0&&g.f()<m.met){F r1=g.f(),r2=g.f(),al=m.ro*m.ro;F ct=sqrtf((1-r1)/(1+(al*al-1)*r1)),sn=sqrtf(max(0.f,1-ct*ct)),an=6.2831853f*r2;V tt,bb;base(n,tt,bb);V hv=nor(tt*(sn*cosf(an))+bb*(sn*sinf(an))+n*ct);V nd=d-hv*(2*dot(d,hv));if(dot(nd,ng)<=0)break;F fr=powf(1-max(0.f,-dot(hv,d)),5);V F0=a.m==8?V(.10f,.12f,.13f):m.c;W=W*(F0+(V(1,1,1)-F0)*fr);d=nor(nd);o=q;}
  else{V nd=cosd(n,g);if(dot(nd,ng)<=0)break;if(m.met>0)W=W*m.c;else W=W*m.c;d=nd;o=q;}
  if(b>1){F pr=min(.95f,max(W.x,max(W.y,W.z)));if(g.f()>pr)break;W=W*(1/pr);}}
 return L;}
static F ton(F x){x*=.80f;F a=x*(x*2.35f+.05f)/(x*(x*2.25f+.66f)+.13f);return cl(a);}
static F srgb(F x){return x<.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");int n;F hd[16];if(!f||fread(&n,4,1,f)!=1||fread(hd,4,16,f)!=16)return 1;
 CAM=V(hd[0],hd[1],hd[2]);V at(hd[3],hd[4],hd[5]);FOV=hd[6];SUN=nor(V(hd[7],hd[8],hd[9]));FOND=V(hd[10],hd[11],hd[12]);FW=nor(at-CAM);RT=nor(cross(FW,V(0,0,1)));UP=cross(RT,FW);
 T.resize(n);A.resize(n);vector<F>b(n*26);if(fread(b.data(),4,(size_t)n*26,f)!=(size_t)n*26)return 2;fclose(f);vector<V>lo(n),hi(n);I.resize(n);
 for(int i=0;i<n;i++){F*q=&b[i*26];V p[3];for(int k=0;k<3;k++){p[k]=V(q[k*3],q[k*3+1],q[k*3+2]);A[i].n[k]=V(q[9+k*3],q[10+k*3],q[11+k*3]);A[i].uv[k*2]=q[18+k*2];A[i].uv[k*2+1]=q[19+k*2];}A[i].m=(int)q[24];A[i].r=q[25];T[i].a=p[0];T[i].e1=p[1]-p[0];T[i].e2=p[2]-p[0];lo[i]=V(min(p[0].x,min(p[1].x,p[2].x)),min(p[0].y,min(p[1].y,p[2].y)),min(p[0].z,min(p[1].z,p[2].z)));hi[i]=V(max(p[0].x,max(p[1].x,p[2].x)),max(p[0].y,max(p[1].y,p[2].y)),max(p[0].z,max(p[1].z,p[2].z)));I[i]=i;}
 B.reserve(2*n);build(lo,hi,0,n);
 int w=atoi(v[3]),h=atoi(v[4]);F u0=atof(v[5]),v0=atof(v[6]),u1=atof(v[7]),v1=atof(v[8]);int sp=atoi(v[9]);NEUF=atoi(v[10]);F asp=hd[13];
 // éclairement d'un sol dégagé (référence des ombres)
 V ref;{Rng g(99);V s;int K=60000;for(int i=0;i<K;i++)s=s+sky(cosd(V(0,0,1),g));ref=s*(1.f/K)+SOL*(SUN.z*.31831f);ref=ref*V(.58f,.60f,.60f);}
 vector<V>img(w*h);atomic<int>row(0);F tf=tanf(FOV*.5f*3.14159f/180);auto job=[&](){int y;while((y=row++)<h)for(int x=0;x<w;x++){Rng g((uint64_t)y*w+x+1);V s;for(int k=0;k<sp;k++){F jx=g.f()+g.f()-1,jy=g.f()+g.f()-1;F px=u0+(u1-u0)*((x+.5f+jx*.75f)/w),py=v0+(v1-v0)*((y+.5f+jy*.75f)/h);V d=nor(FW+RT*((px*2-1)*tf*asp)+UP*((1-py*2)*tf));bool so;V L=trace(CAM,d,g,so);V cc;if(so){F q=1;if(L.x!=1||L.y!=1||L.z!=1){V r(L.x/ref.x,L.y/ref.y,L.z/ref.z);F mq=(r.x+r.y+r.z)/3;q=mq;V tt=mix(V(mq,mq,mq),r,.35f);cc=V(FOND.x*min(1.25f,tt.x),FOND.y*min(1.25f,tt.y),FOND.z*min(1.25f,tt.z));}else cc=FOND;cc=V(min(cc.x,1.f),min(cc.y,1.f),min(cc.z,1.f));}else cc=V(ton(L.x),ton(L.y),ton(L.z));s=s+cc;}img[y*w+x]=s*(1.f/sp);}};
 vector<thread>th;int nt=max(1u,thread::hardware_concurrency());for(int i=0;i<nt;i++)th.emplace_back(job);for(auto&t:th)t.join();
 FILE*o=fopen(v[2],"wb");fprintf(o,"P6\n%d %d\n255\n",w,h);for(auto&p:img){unsigned char q[3]={(unsigned char)(255*srgb(cl(p.x))+.5f),(unsigned char)(255*srgb(cl(p.y))+.5f),(unsigned char)(255*srgb(cl(p.z))+.5f)};fwrite(q,1,3,o);}fclose(o);fprintf(stderr,"%d triangles, %dx%d, %d passes\n",n,w,h,sp);}
