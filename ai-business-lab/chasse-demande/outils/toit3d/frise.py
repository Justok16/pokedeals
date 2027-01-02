# Bord de toit répétable pour un pied de page (DIG16) : python3 frise.py <sortie.bin>
import sys, json, numpy as np
from math import *
SORTIE=sys.argv[1]; NEUF=False; ETAT=0
R=np.random.default_rng(16)
T=[]
def tri(P,N,UV,m,r): T.append(np.concatenate([np.asarray(P,float).reshape(-1,9),np.asarray(N,float).reshape(-1,9),np.asarray(UV,float).reshape(-1,6),np.full((len(P),1),m,float),np.broadcast_to(np.asarray(r,float).reshape(-1,1),(len(P),1))],1))
def grille(P,N,UV,m,r):
    """P,N : (a,b,3) ; UV : (a,b,2)"""
    a,b=P.shape[:2]; i,j=np.meshgrid(range(a-1),range(b-1),indexing='ij'); i=i.ravel(); j=j.ravel()
    q=lambda X:np.concatenate([np.stack([X[i,j],X[i+1,j],X[i+1,j+1]],1),np.stack([X[i,j],X[i+1,j+1],X[i,j+1]],1)])
    tri(q(P),q(N),q(UV),m,r)
def quad(a,b,c,d,m,r=.5,uv=None):
    a,b,c,d=map(lambda z:np.asarray(z,float),(a,b,c,d)); n=np.cross(b-a,d-a); n/=np.linalg.norm(n)+1e-12
    lu,lv=np.linalg.norm(b-a),np.linalg.norm(d-a); o=np.array([R.random()*9,R.random()*9]) if uv is None else np.array(uv,float)
    u=[o,o+[lu,0],o+[lu,lv],o+[0,lv]]
    tri([[a,b,c],[a,c,d]],[[n]*3]*2,[[u[0],u[1],u[2]],[u[0],u[2],u[3]]],m,r)
def boite(c,t,m,r=.5,ax=None,long=0):
    """c centre, t tailles, ax matrice 3x3 (lignes = axes), long = axe du fil du bois"""
    c=np.asarray(c,float); ax=np.eye(3) if ax is None else np.asarray(ax,float); h=np.asarray(t,float)/2
    for k in range(3):
        i,j=[q for q in range(3) if q!=k]
        if j==long: i,j=j,i
        for s in (-1,1):
            o=c+ax[k]*h[k]*s; A=ax[i]*h[i]; B=ax[j]*h[j]; p=[o-A-B,o+A-B,o+A+B,o-A+B]
            if np.dot(np.cross(p[1]-p[0],p[3]-p[0]),ax[k]*s)<0: 
                n=ax[k]*s; o2=np.array([R.random()*9,R.random()*9]); lu,lv=2*h[i],2*h[j]; u=[o2,o2+[lu,0],o2+[lu,lv],o2+[0,lv]]
                tri([[p[0],p[2],p[1]],[p[0],p[3],p[2]]],[[n]*3]*2,[[u[0],u[2],u[1]],[u[0],u[3],u[2]]],m,r)
            else: quad(*p,m,r)
# --- cotes
LX=5.6; W2=3.45; HM=3.95; PENTE=atan(.335); DEB=.34; HR=HM+.18+W2*tan(PENTE); ca,sa=cos(PENTE),sin(PENTE)
LS=(W2+DEB)/ca; GX=LX+.16
def S(side,s,x,h): return np.stack([np.broadcast_to(x,np.broadcast(s,x,h).shape),side*(np.asarray(s)*ca+np.asarray(h)*sa)+0*np.asarray(x),HR-np.asarray(s)*sa+np.asarray(h)*ca+0*np.asarray(x)],-1)
def axes(side): return np.array([[1,0,0],[0,side*ca,-sa],[0,side*sa,ca]])   # x, pente, normale
def tuile(O,AX,r0,r1,L,conv,m,r,ep=.013,seg=14,relev=.0,ouv=pi):
    """demi-cône ; O origine (haut, milieu), AX axes [lateral, long, normale] ; r0 rayon en haut, r1 en bas ; conv +1 bombée, -1 creuse"""
    lat,lon,nr=AX; th=np.linspace((pi-ouv)/2,pi-(pi-ouv)/2,seg+1); ls=np.array([0,.33,.66,1.])
    def surf(d):
        rr=(r0+(r1-r0)*ls)[None,:]+d; c,s=np.cos(th)[:,None],np.sin(th)[:,None]
        up=(rr*s*.92 if conv>0 else -rr*s*.92)+relev*ls[None,:]
        P=O+ (rr*c)[...,None]*lat+(np.broadcast_to(ls*L,rr.shape[:0]+(seg+1,4)))[...,None]*lon+up[...,None]*nr
        n=(np.broadcast_to(c,(seg+1,4)))[...,None]*lat+(np.broadcast_to(s*conv,(seg+1,4)))[...,None]*nr
        return P,n/np.linalg.norm(n,axis=-1,keepdims=True)
    UV=np.stack(np.broadcast_arrays((th/pi)[:,None],ls[None,:]),-1)
    Pe,Ne=surf(ep); Pi,Ni=surf(0)
    grille(Pe,Ne,UV,m,r); grille(Pi,-Ni,UV,m,r)
    for k,sg in ((0,-1),(-1,1)):
        P=np.stack([Pi[:,k],Pe[:,k]],1); N=np.broadcast_to(lon*sg,P.shape); grille(P,N,np.stack([UV[:,k]]*2,1),m,r)
    for k in (0,-1):
        P=np.stack([Pi[k],Pe[k]],0); nn=np.cross(P[0,1]-P[0,0],P[1,0]-P[0,0]); nn/=np.linalg.norm(nn); grille(P,np.broadcast_to(nn,P.shape),np.stack([UV[k]]*2,0),m,r)
def tourne(AX,ang):
    c,s=cos(ang),sin(ang); return np.array([AX[0]*c+AX[1]*s,AX[1]*c-AX[0]*s,AX[2]])
if __name__=='__main__' or True:
  pass
def arc(cx0,cx1,cy,cz0,cz1,r,m,n=60,a0=pi,a1=2*pi,seg=18,ep=.004):
    xs=np.linspace(cx0,cx1,n); th=np.linspace(a0,a1,seg+1); cz=np.linspace(cz0,cz1,n)
    for d,sg in ((0,1),(-ep,-1)):
        P=np.stack([np.repeat(xs[:,None],seg+1,1),cy+(r+d)*np.cos(th)[None]*np.ones((n,1)),cz[:,None]+(r+d)*np.sin(th)[None]],-1); N=np.stack([np.zeros((n,seg+1)),sg*np.cos(th)[None]*np.ones((n,1)),sg*np.sin(th)[None]*np.ones((n,1))],-1)
        grille(P,N,np.stack(np.broadcast_arrays(xs[:,None],th[None]),-1),m,.5)
def tube(pts,r,m,seg=18):
    pts=np.asarray(pts,float); n=len(pts); tg=np.gradient(pts,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); up=np.array([1,0,0.]); th=np.linspace(0,2*pi,seg+1); P=np.zeros((n,seg+1,3)); N=P.copy()
    for i in range(n):
        a=up-tg[i]*np.dot(up,tg[i]); 
        if np.linalg.norm(a)<1e-3: a=np.array([0,1,0.])
        a/=np.linalg.norm(a); b=np.cross(tg[i],a); N[i]=np.cos(th)[:,None]*a+np.sin(th)[:,None]*b; P[i]=pts[i]+r*N[i]
    grille(P,N,np.stack(np.broadcast_arrays(np.linspace(0,3,n)[:,None],th[None]),-1),m,.5)

PAS=.232; P_=40*PAS; HR=2.0; LS=1.30; EXP=.335; L=.47; RG=.083
for c in range(40):
    x=c*PAS
    for k in range(4):
        bas=LS+.05-k*EXP; s0=bas-L
        tuile(S(-1,s0+R.normal(0,.008),x+PAS/2,.118),tourne(axes(-1),R.normal(0,.008)),.094,.076,L,-1,1,R.random(),relev=.012,seg=18)
        tuile(S(-1,s0+R.normal(0,.010),x+R.normal(0,.004),.058+abs(R.normal(0,.003))),tourne(axes(-1),R.normal(0,.016)),.074,.094,L,1,1,R.random(),relev=.020,seg=18)
AXF=np.array([[0,1,0],[1,0,0],[0,0,1.]])
for k in range(25):
    tuile(np.array([k*P_/25,R.normal(0,.004),HR+.062]),tourne(AXF,R.normal(0,.012)),.108,.126,.44,1,1,R.random(),relev=.018,seg=18)
D1=np.concatenate(T); T.clear(); C=[]
for d in (-P_,0,P_):
    Q=D1.copy(); Q[:,[0,3,6]]+=d; C.append(Q)
xs=np.linspace(-P_,2*P_,600); prof=np.array([(.02,.155),(.075,.172),(.125,.150),(.165,.118),(.18,.07)]); P=np.zeros((600,5,3))
for i,xx in enumerate(xs):
    t=1+.10*sin(xx*2*pi/P_*19)+.08*sin(xx*2*pi/P_*46+2)
    for q,(s,h) in enumerate(prof): P[i,q]=S(-1,s*t,xx,h*t)
N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12; N*=np.sign((N*np.array([0,-sa,ca])).sum(-1,keepdims=True)); grille(P,N,np.zeros((600,5,2)),7,.5)
boite(S(-1,LS/2,P_/2,-.03),(3*P_,LS,.04),5,.5,axes(-1))
yg=-LS*ca-.075; zg=HR-LS*sa
arc(-P_,2*P_,yg,zg,zg,RG,4,n=90); tube([(x,yg-RG,zg+.004) for x in np.linspace(-P_,2*P_,90)],.011,4,10)
for k in range(-18,37): tube([(k*P_/18,yg+(RG+.008)*cos(t),zg+(RG+.008)*sin(t)) for t in np.linspace(pi*.97,2*pi+.1,16)],.007,4,6)
D=np.concatenate(C+T).astype('<f4')
el=radians(21); dist=120.; vz=HR-.10; vise=np.array([P_/2,-.62,0]); 
fw=np.array([0,cos(el),-sin(el)]); up=np.array([0,sin(el),cos(el)])
haut=np.array([0,0,HR+.22])@up; bas=np.array([0,yg,zg-RG-.012])@up
H_=haut-bas; mil=(haut+bas)/2; asp=P_/H_; c0=np.array([P_/2,0,0])+up*mil; cam=c0-fw*dist; fov=2*degrees(atan(H_/2/dist)); v=c0
hd=np.array([*cam,*v,fov,-.86,-.62,.66,.7230,.8070,.8388,asp,0,0],'<f4')
with open(SORTIE,'wb') as f: f.write(np.array([len(D)],'<i4').tobytes()); f.write(hd.tobytes()); f.write(D.tobytes())
print(len(D),'ratio',asp, '->', round(224*asp))
