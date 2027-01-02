# Images définitives : léger débruitage, fond rendu exactement à la couleur de la page, AVIF + WebP.
import sys, numpy as np, os
from PIL import Image, ImageFilter
F=os.environ.get('TOIT3D_RENDUS','fin/'); O=os.environ.get('TOIT3D_IMAGES','images/'); os.makedirs(O,exist_ok=True)
FOND=np.array([0xdd,0xe8,0xec],float)
def lire(n):
    a=np.asarray(Image.open(F+n+'.ppm')).astype(float)
    # bilatéral 5x5 doux : enlève le grain du calcul sans toucher aux bords
    b=np.zeros_like(a); w=np.zeros(a.shape[:2]+(1,)); lum=a.mean(-1,keepdims=True); p=np.pad(a,((2,2),(2,2),(0,0)),'edge')
    for dy in range(-2,3):
        for dx in range(-2,3):
            q=p[2+dy:2+dy+a.shape[0],2+dx:2+dx+a.shape[1]]; d=((q-a)**2).sum(-1,keepdims=True); k=np.exp(-(dx*dx+dy*dy)/3.0-d/(2*9.0**2)); b+=k*q; w+=k
    b/=w
    return b
def fondre(a):
    # tout ce qui est à moins de 3 niveaux du fond devient le fond (bords et coins seulement)
    d=np.abs(a-FOND).max(-1,keepdims=True); t=np.clip((d-2)/3,0,1); a=FOND*(1-t)+a*t
    return a
def bord(a,px):
    h,w=a.shape[:2]; y=np.minimum(np.arange(h),np.arange(h)[::-1])[:,None]; x=np.minimum(np.arange(w),np.arange(w)[::-1])[None]; t=np.clip(np.minimum(x,y)/px,0,1)[...,None]; t=t*t*(3-2*t); return FOND*(1-t)+a*t
def ecrire(a,n,w=None,qa=52,qw=74):
    im=Image.fromarray(np.clip(a+.5,0,255).astype('uint8'))
    if w and w<im.width: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.avif',quality=qa,speed=3); im.save(O+n+'.webp',quality=qw,method=6)
    return os.path.getsize(O+n+'.avif')//1024,os.path.getsize(O+n+'.webp')//1024
def vign(a,n,x0,y0,x1,y1):
    h,w=a.shape[:2]; im=Image.fromarray(np.clip(a+.5,0,255).astype('uint8')).crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))).resize((360,240),Image.LANCZOS); im.save(O+n+'.webp',quality=70,method=6)
L=sys.argv[1:]
for n in L:
    a=lire(n)
    if n in('large','neuf'):
        a=bord(fondre(a),60); b={'large':'toit','neuf':'toit-neuf'}[n]; print(n,ecrire(a,b),ecrire(a,b+'-m',1200))
        if n=='large':
            ecrire(a[120:1380],'toit-large',1280); ecrire(a[120:1380],'toit-large-m',860); vign(a,'v-autre',.14,.14,.90,.816)
            im=Image.fromarray(np.clip(a+.5,0,255).astype('uint8')); im.save(F+'large.png')
    elif n.startswith('e_'):
        a=bord(fondre(a),40); print(n,ecrire(a,'m-'+{'mecanique':'mecanique'}.get(n[2:],n[2:]),None,50,74))
    elif n=='egout':
        im=Image.fromarray(np.clip(fondre(a)+.5,0,255).astype('uint8')); im.save(O+'egout.webp',quality=76,method=6); print(n,os.path.getsize(O+'egout.webp')//1024)
    else:
        print(n,ecrire(a,'toit-'+n),ecrire(a,'toit-'+n+'-m',860 if not n.startswith('couche') else 1080))
        if n=='cheminee': vign(a,'v-fuite',.16,.38,.84,.833); h=a[int(.30*1280):int(.30*1280)+660,200:1080]; ecrire(h,'m-zinc',None,50,74)
        if n=='faitage': vign(a,'v-reparation',.02,.45,.62,.85)
        if n=='mousse': vign(a,'v-mousse',.20,.30,.95,.80)
        if n=='gouttiere': vign(a,'v-gouttiere',.22,.28,.97,.78)
        if n=='couche3': vign(a,'v-renovation',.20,.20,.90,.97)
