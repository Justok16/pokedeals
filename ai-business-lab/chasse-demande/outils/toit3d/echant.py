# Échantillons de couverture (DIG16) : python3 echant.py <canal|mecanique|ardoise|acier|fibro> <sortie.bin>
import sys, json, numpy as np
from math import *
QUOI=sys.argv[1]; SORTIE=sys.argv[2]; NEUF=False; ETAT=0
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

quad([-90,-90,0],[90,-90,0],[90,90,0],[-90,90,0],0)
HR=1.02; LG=1.42; DX=.80; A=axes(-1)
for x in (-.66,0,.66): boite(S(-1,LG/2,x,-.088),(.075,LG+.10,.095),5,R.random(),A,long=1)
if QUOI in ('canal','ardoise'):
    n=11
    for k in range(n): boite(S(-1,(k+.5)*LG/n,0,-.018),(2*DX,LG/n-.006,.022),5,R.random(),A,long=0)
else:
    for k in range(5): boite(S(-1,.12+k*.33,0,-.018),(2*DX,.06,.036),5,R.random(),A,long=0)
def nappe(f,xs,ss,m,r,ep=.003):
    P=np.stack([S(-1,np.array(ss),x,np.array([f(x,s) for s in ss])) for x in xs]); du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=-1,keepdims=True);N*=np.sign((N*A[2]).sum(-1,keepdims=True))
    UV=np.stack(np.meshgrid(xs,ss,indexing='ij'),-1); grille(P,N,UV,m,r); grille(P-N*ep,-N,UV,m,r)
    for Q,nn in ((P[:,-1],A[1]),(P[0],-A[0]),(P[-1],A[0]),(P[:,0],-A[1])):
        G=np.stack([Q,Q-A[2]*ep],1); grille(G,np.broadcast_to(nn,G.shape),np.zeros(G.shape[:2]+(2,)),m,r)
if QUOI=='canal':
    PAS=.232; nc=7
    for c in range(nc+1):
        x=-nc*PAS/2+c*PAS
        for k in range(5):
            s0=LG+.04-k*.335-.47
            if s0<-.3: continue
            if c<nc: tuile(S(-1,s0,x+PAS/2,.118),tourne(A,R.normal(0,.008)),.094,.076,.47,-1,1,R.random(),relev=.012,seg=22)
            tuile(S(-1,s0+R.normal(0,.008),x+R.normal(0,.003),.058),tourne(A,R.normal(0,.014)),.074,.094,.47,1,1,R.random(),relev=.020,seg=22)
elif QUOI=='mecanique':
    W=.232; E=.345
    def prof(t):  # profil en travers d'une tuile à emboîtement : onde à gauche, plat, petit emboîtement à droite
        o=.040*max(0,sin(pi*min(1,t/.46)))**.8 if t<.46 else 0
        return o+.006*(t>.93)
    for k in range(5):
        bas=LG+.03-k*E
        for c in range(7):
            x0=-7*W/2+c*W; r=R.random(); xs=x0+np.linspace(0,1,27)*(W-.003); ss=np.linspace(max(-.02,bas-E-.06),bas,6)
            nappe(lambda x,s:.030+prof((x-x0)/W)+.026*(1-(bas-s)/E),xs,ss,14,r,ep=.014)
elif QUOI=='ardoise':
    W=.20; E=.118; H=.30
    for k in range(12,-1,-1):
        bas=LG+.02-k*E
        for c in range(-5,6):
            x=(c+(.5 if k%2 else 0))*W; a,b=max(-DX,x-W/2),min(DX,x+W/2)
            if b-a<.03: continue
            ax=A.copy(); t=.040; d=A[1]*cos(t)+A[2]*sin(t); nn=A[2]*cos(t)-A[1]*sin(t); ax=np.array([tourne(A,R.normal(0,.004))[0],d,nn]); L=min(H,bas+.02)
            boite(S(-1,bas-L/2,(a+b)/2,.020-L/2*sin(t)+.006+R.random()*.002),(b-a-.003,L,.0055),15,R.random(),ax,long=1)
            tube_=[(x,0)]
            p=S(-1,bas+.004,x,.031); boite(p,(.004,.012,.014),4,.5,A); boite(S(-1,bas-.012,x,.0365),(.004,.034,.003),4,.5,A)
elif QUOI=='acier':
    def f(x,s):
        t=((x+DX)%.25)/.25; h=.040
        return .004+(h*np.clip((t-.06)/.10,0,1) if t<.5 else h*np.clip((.54-t)/.10,0,1)) if t<.60 else .004+.003*(abs(t-.8)<.03)
    xs=np.array(sorted(set(np.round(np.concatenate([[-DX+i*.25+q*.25 for q in (0,.06,.0601,.16,.1601,.44,.4401,.54,.5401,.76,.77,.83,.84)] for i in range(7)]),5)))); xs=xs[xs<=DX]
    # facettes nettes : normales par morceau
    for a,b in zip(xs[:-1],xs[1:]):
        if b-a>2e-4: nappe(f,np.linspace(a+1e-5,b-1e-5,3),np.linspace(-.02,LG+.05,4),16,.5)
    for s in (.12,.78,1.40):
        for i in range(6):
            boite(S(-1,s,-DX+.25*i+.075,.050),(.018,.018,.010),16,.5,A)
elif QUOI=='fibro':
    l=.177
    for hh,(a,b) in ((0,(.62,LG+.05)),(.009,(-.03,.80))):
        nappe(lambda x,s:.030+hh+.026*cos(2*pi*x/l),np.linspace(-DX,DX,240),np.linspace(a,b,5),17,.5,ep=.0065)
    for s in (.10,.72,1.36):
        for x in (-.531,-.177,.177,.531): boite(S(-1,s,x,.069 if s<.8 else .060),(.022,.022,.014),4,.5,A)
D=np.concatenate(T).astype('<f4'); cam=(3.1,-5.9,4.1); vise=(0,-.62,.74); fov=17.4
hd=np.array([*cam,*vise,fov,-.86,-.52,.66,.7230,.8070,.8388,4/3,0,0],'<f4')
with open(SORTIE,'wb') as f: f.write(np.array([len(D)],'<i4').tobytes()); f.write(hd.tobytes()); f.write(D.tobytes())
print(QUOI,len(D))
