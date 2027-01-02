# Géométrie de la maison (DIG16) : python3 maison.py <etat> <sortie.bin>   etats : 0 complet, 1 sans tuiles de dessus, 2 sans tuiles, 3 sans planches, 4 toit refait
import sys, json, numpy as np
from math import *
ETAT=int(sys.argv[1]); SORTIE=sys.argv[2]; NEUF=ETAT==4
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
# --- sol
quad([-90,-90,0],[90,-90,0],[90,90,0],[-90,90,0],0)
# --- murs
def mur(fx,a0,a1,z0,z1,trous,m=2):
    xs=sorted({a0,a1,*[t[0] for t in trous],*[t[1] for t in trous]}); zs=sorted({z0,z1,*[t[2] for t in trous],*[t[3] for t in trous]})
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            mx,mz=(xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2
            if any(t[0]<mx<t[1] and t[2]<mz<t[3] for t in trous): continue
            quad(fx(xs[i],zs[j]),fx(xs[i+1],zs[j]),fx(xs[i+1],zs[j+1]),fx(xs[i],zs[j+1]),m)
FEN=[(-4.35,-3.35,.95,2.35),(-1.95,-.95,.95,2.35),(2.35,3.35,.95,2.35)]; PORTE=(.35,1.45,0.02,2.3); OEIL=[(-4.1,-3.6,3.05,3.5),(-1.7,-1.2,3.05,3.5),(.65,1.15,3.05,3.5),(2.6,3.1,3.05,3.5)]
trous=FEN+[PORTE]+OEIL
mur(lambda x,z:(x,-W2,z),-LX,LX,0,HM,trous)
GFEN=[(-.55,.45,.95,2.35)]
mur(lambda y,z:(LX,y,z),-W2,W2,0,HM,GFEN); mur(lambda y,z:(-LX,-y,z),-W2,W2,0,HM,[]); mur(lambda x,z:(-x,W2,z),-LX,LX,0,HM,[])
for s in (-1,1):
    tri([[(s*LX,-W2*s,HM),(s*LX,W2*s,HM),(s*LX,0,HR-.02)]],[[(s,0,0)]*3],[[(0,0),(1,0),(.5,1)]],2,.5)
def baie(t,porte=False,face=0):
    x0,x1,z0,z1=t; xc=(x0+x1)/2
    def P(a,y,z): return (a,-W2+y,z) if face==0 else (LX-y,a,z)
    def B(a,y,z,ta,ty,tz,m,r=.5,lo=2):
        c=P(a,y,z); tt=(ta,ty,tz) if face==0 else (ty,ta,tz); boite(c,tt,m,r,long=lo)
    e=.15 if (z1-z0)>.6 else .11; pr=.035
    # encadrement en pierre de taille (saillie légère) + tableau
    B(x0-e/2,.02-pr,(z0+z1)/2,e,.10,z1-z0+2*e if not porte else z1-z0+e,3); B(x1+e/2,.02-pr,(z0+z1)/2,e,.10,z1-z0+2*e if not porte else z1-z0+e,3)
    B(xc,.02-pr,z1+e/2,x1-x0,.10,e,3)
    if not porte: B(xc,.0-pr,z0-e/2,x1-x0+2*e+.06,.20,e*.8,3)
    for xx in (x0,x1): B(xx+(.004 if xx==x0 else -.004),.10,(z0+z1)/2,.008,.2,z1-z0,3)
    B(xc,.10,z1-.004,x1-x0,.2,.008,3)
    if not porte: B(xc,.10,z0+.004,x1-x0,.2,.008,3)
    if porte:
        B(xc,.17,(z0+z1)/2,x1-x0,.05,z1-z0,9)
        for k in range(5): B(x0+(k+.5)*(x1-x0)/5,.14,(z0+z1-.5)/2,(x1-x0)/5-.014,.03,z1-z0-.55,9,R.random())
        B(xc,.14,z1-.26,x1-x0-.12,.02,.34,8); boite(P(xc,-.16,-.01+.06),(1.5,.42,.16),3)
        return
    B(xc,.19,(z0+z1)/2,x1-x0,.01,z1-z0,8)
    ep=.055
    for xx in (x0+ep/2,x1-ep/2): B(xx,.165,(z0+z1)/2,ep,.05,z1-z0,13)
    for zz in (z0+ep/2,z1-ep/2): B(xc,.165,zz,x1-x0,.05,ep,13)
    if z1-z0>.6:
        B(xc,.160,(z0+z1)/2,.07,.05,z1-z0,13)
        for q in (1/3,2/3): B(xc,.168,z0+(z1-z0)*q,x1-x0,.03,.028,13)
        # volets ouverts
        lv=(x1-x0)/2+.02; hz=z1-z0+.04
        for sg,xv in ((-1,x0-e-lv/2-.03),(1,x1+e+lv/2+.03)):
            n=4
            for k in range(n): B(xv+(k-(n-1)/2)*lv/n,-.035,(z0+z1)/2,lv/n-.006,.026,hz,9,R.random())
            for zz in (z0+.22,z1-.22): B(xv,-.060,zz,lv-.02,.022,.075,9,.3,lo=0)
for f in FEN: baie(f)
for f in OEIL: baie(f)
baie(PORTE,True); baie(GFEN[0],face=1)
# chaînes d'angle
for sx in (-1,1):
    for sy in (-1,1):
        z=0;k=0
        while z<HM-.05:
            h=min(.30,HM-z); a,b=(.52,.34) if k%2 else (.34,.52)
            boite((sx*(LX-a/2+.028),sy*(W2+.0),z+h/2),(a,.056,h-.006),3); boite((sx*(LX+.0),sy*(W2-b/2+.028),z+h/2),(.056,b,h-.006),3); z+=h;k+=1
# corniche
for sy in (-1,1):
    boite((0,sy*(W2+.05),HM-.10),(2*LX+.10,.14,.10),3); boite((0,sy*(W2+.10),HM+.00),(2*LX+.16,.24,.11),3)
# --- charpente
X0,X1=(.72,5.42)      # zone qui s'ouvre (versant avant)
ouvre=lambda x: ETAT in (1,2,3) and X0<x<X1
for s_,t_ in ((.12,(.2,.24)),(LS*.52,(.17,.22)),(LS*.905,(.17,.2))):
    for side in (-1,1):
        boite(S(side,s_,0.,-.24),(2*LX-.1,t_[0],t_[1]),5,R.random(),long=0)
for side in (-1,1):
    for x in np.arange(-LX+.12,LX,.47): boite(S(side,(LS-.02)/2+.03,x,-.075),(.075,LS-.08,.09),5,R.random(),axes(side),long=1)
    n=int(LS/.125)
    for k in range(n):
        s=(k+.5)*LS/n
        seg=[(-GX,GX)] if not (ETAT==3 and side==-1) else [(-GX,X0),(X1,GX)]
        for a,b in seg:
            # planches en plusieurs longueurs
            p=a
            while p<b-.01:
                q=min(b,p+1.9+1.4*R.random()); q=b if b-q<.5 else q
                boite(S(side,s,(p+q)/2,-.018),(q-p-.006,LS/n-.007,.022),5,R.random(),axes(side),long=0); p=q
# fermes et plancher de comble visibles quand le toit est ouvert
quad((-LX,-W2,HM-.12),(LX,-W2,HM-.12),(LX,W2,HM-.12),(-LX,W2,HM-.12),10)
for k in range(23): boite((-LX+.43+k*.47,0,HM-.09),(.44,2*W2-.1,.04),5,R.random(),long=1)
for x in (1.1,3.05,5.0):
    boite((x,0,HM+.10),(.18,2*W2-.6,.22),5,R.random(),long=1); boite((x,0,(HM+HR)/2+.05),(.17,.17,HR-HM-.2),5,R.random(),long=2)
    for side in (-1,1): boite(S(side,LS*.44,x,-.44),(.17,LS*.74,.18),5,R.random(),axes(side),long=1)
# --- tuiles
PAS=.232; NC=int(round(2*GX/PAS)); PAS=2*GX/NC; EXP=.335; L=.47; TM=11 if NEUF else 1
CHX,CHY,CW,CD=(-1.25,-.62,.92,.56)     # cheminée
def libre(side,s,x): 
    y=side*s*ca; return not (abs(x-CHX)<CW/2+.05 and abs(y-CHY)<CD/2+.05 and True)
j=(.3 if NEUF else 1)
rangs=int(ceil(LS/EXP))
GLISSE={(0,):0}
for side in (-1,1):
    for c in range(NC+1):
        x=-GX+c*PAS
        for k in range(rangs):
            bas=LS+.05-k*EXP; s0=bas-L
            if s0<-.12: continue
            # dessous (creuse)
            if c<NC:
                xc=x+PAS/2
                if libre(side,s0+L*.6,xc) and not(side==-1 and ouvre(xc) and ETAT>=2):
                    AX=tourne(axes(side),R.normal(0,.008*j)); tuile(S(side,s0+R.normal(0,.008*j),xc+R.normal(0,.003*j),.118),AX,.094,.076,L,-1,TM,R.random(),relev=.012)
            if libre(side,s0+L*.6,x) and not(side==-1 and ouvre(x) and ETAT>=1):
                ds=R.normal(0,.010*j); an=R.normal(0,.016*j); dh=abs(R.normal(0,.003*j)); dx=R.normal(0,.004*j)
                if not NEUF and side==-1:
                    col=round((x-2.55)/PAS); ligne=rangs-1-k
                    if (col,k)==(0,6): ds+=.27; an+=.20; dh+=.014
                    if (col,k)==(0,7): continue
                    if (col,k)==(1,5): ds+=.10; an-=.07
                    if (col,k)==(-2,8): ds+=.07; an+=.05
                AX=tourne(axes(side),an); tuile(S(side,s0+ds,x+dx,.058+dh),AX,.074,.094,L,1,TM,R.random(),relev=.020)
# morceau de tuile cassée, resté dans la rigole
if ETAT==0:
    AX=tourne(axes(-1),1.0); tuile(S(-1,LS*.80,2.66,.10),AX,.085,.092,.17,1,1,.2,ouv=pi*.7)
# faîtage
x=-GX-.02; k=0; AXF=np.array([[0,1,0],[1,0,0],[0,0,1.]])
while x<GX-.05:
    Lf=.44; casse=(not NEUF and 3.0<x<3.4)
    dz=.0; an=R.normal(0,.01*j)
    A=tourne(AXF,an)
    if casse: A=tourne(AXF,.26); dz=.018
    if abs(x+Lf/2-CHX)>CW/2+.14 or True:
        tuile(np.array([x+(.05 if casse else 0),(-.05 if casse else 0)+R.normal(0,.004*j),HR+.062+dz]),A,.108,.126,Lf,1,TM,R.random(),relev=.018)
    x+=.37; k+=1
# mortier sous les faîtières
for side in (-1,1):
    n=300; xs=np.linspace(-GX,GX,n); 
    prof=np.array([(.02,.155),(.075,.172),(.125,.150),(.165,.118),(.18,.07)])
    P=np.zeros((n,5,3)); 
    for i,xx in enumerate(xs):
        t=1+.10*sin(xx*13)+.08*sin(xx*31+2)
        trou=(not NEUF and side==-1 and 2.95<xx<3.75)
        for q,(s,h) in enumerate(prof): P[i,q]=S(side,s*(1 if not trou else .25)*t,xx,h*(1 if not trou else .55))
    N=np.zeros_like(P); du=np.gradient(P,axis=0); dv=np.gradient(P,axis=1); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12; N*=np.sign((N*np.array([0,side*sa,ca])).sum(-1,keepdims=True))
    grille(P,N,np.zeros((n,5,2)),7,.5)
# rives (mortier au bord des pignons)
for sx in (-1,1):
    for side in (-1,1): boite(S(side,LS/2,sx*(GX-.01),.035),(.05,LS,.085),7,.5,axes(side))
# --- cheminée
ZT=HR+1.18
boite((CHX,CHY,(HM+.3+ZT)/2),(CW,CD,ZT-HM-.3),3); boite((CHX,CHY,ZT+.03),(CW+.14,CD+.14,.09),3); boite((CHX,CHY,ZT+.10),(CW+.04,CD+.04,.07),3)
for dx in (-.2,.2):
    tuile(np.array([CHX+dx,CHY,ZT+.10]),np.array([[1,0,0],[0,0,1],[0,1,0.]]),.125,.098,.42,1,TM,R.random(),ep=.02,seg=20); tuile(np.array([CHX+dx,CHY,ZT+.10]),np.array([[-1,0,0],[0,0,1],[0,-1,0.]]),.125,.098,.42,1,TM,R.random(),ep=.02,seg=20)
# solin : bande de zinc relevée autour de la souche
def zsol(x,y,h=0): return HR-abs(y)/ca*sa+h  # surface du support
yb,yh=CHY-CD/2,CHY+CD/2
AX=axes(-1); sb=-yb/ca; sh=-yh/ca
def plaque(c,t,ax,m=4): boite(c,t,m,.5,ax)
# bavette avant (un coin décollé si ancien)
n=40; xs=np.linspace(CHX-CW/2-.17,CHX+CW/2+.17,n); vs=np.linspace(0,1,8); P=np.zeros((n,8,3))
for i,xx in enumerate(xs):
    lev=0 if NEUF else .19*max(0,(xx-(CHX+.10))/(CW/2+.07))**1.7
    for q,v in enumerate(vs): P[i,q]=S(-1,sb-.01+v*.30,xx,.196+lev*v**1.3+.008*sin(xx*2*pi/PAS)*v)
du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=-1,keepdims=True);N*=np.sign(N[...,2:3]); UV=np.stack(np.broadcast_arrays(xs[:,None],vs[None]),-1)
grille(P,N,UV,4,.5); grille(P-N*.004,-N,UV,4,.5)
boite((CHX,yb-.008,zsol(0,yb)+.235),(CW+.03,.012,.20),4)
if not NEUF: pass
boite((CHX,yb-.018,zsol(0,yb)+.345),(CW+.06 if NEUF else CW*.52,.04,.035),7) if NEUF else boite((CHX-CW*.25,yb-.018,zsol(0,yb)+.345),(CW*.55,.04,.035),7)
for sx in (-1,1):
    xx=CHX+sx*(CW/2+.008); m_=(S(-1,(sb+sh)/2,xx,.19)); boite(m_,(.012,sb-sh+.06,.22),4,.5,AX); boite(S(-1,(sb+sh)/2,CHX+sx*(CW/2+.085),.200),(.17,sb-sh+.10,.008),4,.5,AX); boite(S(-1,(sb+sh)/2,xx+sx*.01,.305),(.035,sb-sh+.02,.03),7,.5,AX)
boite(S(-1,sh-.07,CHX,.200),(CW+.34,.16,.01),4,.5,AX)
# --- gouttière zinc + descente
yg=-(W2+DEB)-.075; zg=HR-LS*sa+.0
def arc(cx0,cx1,cy,cz0,cz1,r,m,n=60,a0=pi,a1=2*pi,seg=18,ep=.004):
    xs=np.linspace(cx0,cx1,n); th=np.linspace(a0,a1,seg+1); cz=np.linspace(cz0,cz1,n)
    for d,sg in ((0,1),(-ep,-1)):
        P=np.stack([np.repeat(xs[:,None],seg+1,1),cy+(r+d)*np.cos(th)[None]*np.ones((n,1)),cz[:,None]+(r+d)*np.sin(th)[None]],-1); N=np.stack([np.zeros((n,seg+1)),sg*np.cos(th)[None]*np.ones((n,1)),sg*np.sin(th)[None]*np.ones((n,1))],-1)
        grille(P,N,np.stack(np.broadcast_arrays(xs[:,None],th[None]),-1),m,.5)
RG=.083
arc(-GX,GX,yg,zg+.02,zg-.02,RG,4)
def tube(pts,r,m,seg=18):
    pts=np.asarray(pts,float); n=len(pts); tg=np.gradient(pts,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); up=np.array([1,0,0.]); th=np.linspace(0,2*pi,seg+1); P=np.zeros((n,seg+1,3)); N=P.copy()
    for i in range(n):
        a=up-tg[i]*np.dot(up,tg[i]); 
        if np.linalg.norm(a)<1e-3: a=np.array([0,1,0.])
        a/=np.linalg.norm(a); b=np.cross(tg[i],a); N[i]=np.cos(th)[:,None]*a+np.sin(th)[:,None]*b; P[i]=pts[i]+r*N[i]
    grille(P,N,np.stack(np.broadcast_arrays(np.linspace(0,3,n)[:,None],th[None]),-1),m,.5)
tube([(x,yg-RG,zg+.02-.04*(x+GX)/(2*GX)+.004) for x in np.linspace(-GX,GX,60)],.011,4,10)      # ourlet
for sx in (-1,1):
    th=np.linspace(pi,2*pi,19); c=np.array([sx*GX,yg,zg-.02*sx]); P=np.stack([c+np.array([0,RG*cos(t),RG*sin(t)]) for t in th]); 
    for a,b in zip(P[:-1],P[1:]): tri([[c,a,b]],[[(sx,0,0)]*3],[[(0,0)]*3],4,.5)
for x in np.arange(-GX+.25,GX,.5):
    z=zg+.02-.04*(x+GX)/(2*GX); tube([(x,yg+(RG+.008)*cos(t),z+(RG+.008)*sin(t)) for t in np.linspace(pi*.97,2*pi+.1,16)]+[(x,yg+RG+.07,z+.06)],.007,4,6)
xd=5.28; zc=zg-.02-RG
tube([(xd,yg,zc+.03),(xd,yg,zc-.04),(xd,yg+.01,zc-.09),(xd,yg+.06,zc-.16),(xd,-W2-.16,zc-.34),(xd,-W2-.10,zc-.41),(xd,-W2-.085,zc-.48)]+[(xd,-W2-.085,z) for z in np.linspace(zc-.55,.16,10)]+[(xd,-W2-.10,.10),(xd,-W2-.17,.05)],.05,4)
for z in (.6,1.9,3.0): tube([(xd,-W2-.085,z-.02),(xd,-W2-.085,z+.02)],.058,4)
# naissance
tube([(xd,yg,zc+.05),(xd,yg,zc-.03)],.066,4)
if not NEUF:
    # feuilles et mousse dans la gouttière
    for i in range(620):
        x=R.choice([R.normal(3.55,.55),R.normal(5.0,.35),R.uniform(-GX,GX)],p=[.45,.33,.22]); 
        if abs(x)>GX-.05: continue
        d=.030*exp(-((x-3.5)/.7)**2)+.022*exp(-((x-5.05)/.4)**2); y=R.normal(0,.030); y=np.clip(y,-.06,.06); z=zg-.02-sqrt(max(0,RG**2-y*y))+.012+R.random()*(.02+d*2.2)
        a=R.random()*2*pi; n=np.array([R.normal(0,.5),R.normal(0,.5),1.]); n/=np.linalg.norm(n); t=np.cross(n,[cos(a),sin(a),0]); t/=np.linalg.norm(t); b=np.cross(n,t); c=np.array([x,yg+y,z]); l=.026+.022*R.random(); w=l*.48
        p=[c-t*l,c-t*l*.25+b*w+n*.005,c+t*l*.35+b*w*.75+n*.006,c+t*l,c+t*l*.35-b*w*.75+n*.004,c-t*l*.25-b*w+n*.006]
        for q in range(1,5): tri([[p[0],p[q],p[q+1]]],[[n]*3],[[(0,0)]*3],12,R.random())
# --- mousse : coussinets sur le versant avant
def vn(x,y,s):
    return .5+.25*(sin(x*2.1*s+1.3)+sin(y*2.7*s+x*.9*s))*.9
def densite(x,y):
    a=np.clip((-1.5-(x+.45*sin(y*2.3)+.25*sin(x*3.1+y)))/1.8,0,1); b=np.clip((-y-.15+.25*sin(x*2.4))/1.5,0,1); return a*a*(3-2*a)*b
phi=(1+sqrt(5))/2
ico=np.array([(-1,phi,0),(1,phi,0),(-1,-phi,0),(1,-phi,0),(0,-1,phi),(0,1,phi),(0,-1,-phi),(0,1,-phi),(phi,0,-1),(phi,0,1),(-phi,0,-1),(-phi,0,1)],float); ico/=np.linalg.norm(ico,axis=1,keepdims=True)
fac=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
def sub(v,f):
    v=list(map(tuple,v)); d={}; o=[]
    def m(a,b):
        k=(min(a,b),max(a,b))
        if k not in d: p=np.add(v[a],v[b]); p/=np.linalg.norm(p); d[k]=len(v); v.append(tuple(p))
        return d[k]
    for a,b,c in f: x,y,z=m(a,b),m(b,c),m(c,a); o+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
    return np.array(v),np.array(o)
i1=sub(ico,fac); i2=sub(*i1)
if not NEUF:
    A3=axes(-1); nb=0
    for _ in range(46000):
        x=R.uniform(-GX,.4); s=R.uniform(.15,LS); y=-s*ca
        q=.5+.5*sin(x*5.1+1.7*sin(y*3.3))*sin(y*4.7+1.3*sin(x*2.9)); q=q*.75+.25*R.random()
        if R.random()>.80*densite(x,y)**1.6*np.clip((q-.22)/.45,0,1): continue
        if not libre(-1,s,x): continue
        # place sur la tuile la plus proche : dessus arrondi ou creux
        c=(x+GX)/PAS; f=c-round(c); dx=f*PAS; creux=abs(dx)>.085
        bas=(LS+.05-s)/EXP; fr=bas-floor(bas)                      # position dans la rangée, 0 = bord bas
        if R.random()<.55: fr=abs(R.normal(0,.10)); s=LS+.05-(floor(bas)+fr)*EXP
        h=(.075+sqrt(max(0,.100**2-dx*dx))*.9+.018*(1-fr)) if not creux else .070
        r=min(.040,abs(R.normal(.013,.009))+.004)*(1.25 if creux else 1)
        v,f_=i2 if r>.019 else i1
        bruit=1+.20*np.sin(v@np.array([7.,3,5])+x*40)+.14*np.sin(v@np.array([-9.,12,4])+s*50)
        P=v*bruit[:,None]*np.array([r*R.uniform(.9,1.5),r*R.uniform(.9,1.7),r*R.uniform(.38,.68)]); N=v/np.array([1.2,1.3,.6]); N/=np.linalg.norm(N,axis=1,keepdims=True)
        P=P@A3+S(-1,s,x,h); N=N@A3; tri(P[f_],N[f_],np.zeros((len(f_),3,2)),6,R.random()); nb+=1
    print('mousse',nb)
# --- lucarne de toit (fenêtre de toit) à l'extrême gauche du haut : non, garder le versant lisible
D=np.concatenate(T).astype('<f4')
cam=(13.2,-25.5,16.6); vise=(-.15,-.55,2.72); fov=25.5
FOND=(0.7230,0.8070,0.8388)   # linéaire, environ #DCE8EC
hd=np.array([*cam,*vise,fov,-.86,-.52,.66,*FOND,4/3,0,0],'<f4')
with open(SORTIE,'wb') as f: f.write(np.array([len(D)],'<i4').tobytes()); f.write(hd.tobytes()); f.write(D.tobytes())
print(len(D),'triangles')
# repères projetés (u,v) pour la caméra de la page
cam=np.array(cam);fw=np.array(vise)-cam;fw/=np.linalg.norm(fw);rt=np.cross(fw,[0,0,1]);rt/=np.linalg.norm(rt);up=np.cross(rt,fw);tf=tan(radians(fov/2))
def uv(p): d=np.asarray(p,float)-cam;z=d@fw;return round(float(((d@rt)/(z*tf*4/3)+1)/2),4),round(float((1-(d@up)/(z*tf))/2),4)
print({'cheminee':uv((CHX,yb,zsol(0,yb)+.25)),'faitage':uv((3.2,0,HR+.1)),'glissee':uv(S(-1,LS*.6,2.55,.1)),'mousse':uv(S(-1,LS*.62,-4.1,.1)),'gouttiere':uv((4.6,yg,zg)),'couches':uv(S(-1,LS*.5,3.1,0)),'g0':uv(S(-1,0,X0,.1)),'g1':uv(S(-1,LS,X0,.1)),'d0':uv(S(-1,0,X1,.1)),'d1':uv(S(-1,LS,X1,.1))})
