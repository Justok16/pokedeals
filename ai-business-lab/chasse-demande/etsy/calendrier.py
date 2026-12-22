# Calendrier 2027 imprimable : vacances scolaires (zones A, B, C) et jours fériés (France métropolitaine).
# Données : data.education.gouv.fr (fr-en-calendrier-scolaire), lues le 11/12/2026 ; jours fériés : Code du travail L3133-1.
import json, sys, datetime as dt
from dateutil.easter import easter
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white

F='/usr/share/fonts/truetype/crosextra/'
for n,f in [('Corps','Carlito-Regular'),('CorpsB','Carlito-Bold'),('Titre','Caladea-Bold'),('TitreI','Caladea-Italic')]:
    pdfmetrics.registerFont(TTFont(n,F+f+'.ttf'))
AN=2027
ENCRE=HexColor('#1f2933'); GRIS=HexColor('#7b8794'); FILET=HexColor('#d9e2ec'); FOND=HexColor('#f5f7fa')
ZC={'A':HexColor('#2a9d8f'),'B':HexColor('#e9a23b'),'C':HexColor('#7b5ea7')}; ROUGE=HexColor('#c0392b')
MOIS=['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre','Novembre','Décembre']
JOURS=['Lun','Mar','Mer','Jeu','Ven','Sam','Dim']

def feries(a):
    p=easter(a); d=dt.date
    return {d(a,1,1):"Jour de l'an", p+dt.timedelta(1):'Lundi de Pâques', d(a,5,1):'Fête du Travail', d(a,5,8):'Victoire 1945',
            p+dt.timedelta(39):'Ascension', p+dt.timedelta(50):'Lundi de Pentecôte', d(a,7,14):'Fête nationale',
            d(a,8,15):'Assomption', d(a,11,1):'Toussaint', d(a,11,11):'Armistice 1918', d(a,12,25):'Noël'}
FER=feries(AN)

def locale(s):  # horodatage UTC du jeu de données -> date à Paris
    t=dt.datetime.fromisoformat(s.replace('Z','+00:00')); return (t+dt.timedelta(hours=2 if 4<=t.month<=10 else 1)).date()
VAC={z:set() for z in 'ABC'}; PONT={z:set() for z in 'ABC'}; PERIODES=[]
for r in json.load(open(sys.argv[1]))['results']:
    z=r['zones'][-1]
    if r['zones'] not in ('Zone A','Zone B','Zone C') or r['population'] not in ('-','Élèves'): continue
    a,b=locale(r['start_date']),locale(r['end_date'])
    if 'Pont' in r['description']:
        PONT[z].add(a); continue
    if 'Début' in r['description']: continue
    d=a
    while d<b: VAC[z].add(d); d+=dt.timedelta(1)    # b = jour de reprise des cours
    PERIODES.append((r['description'],z,a,b))
def zones(d): return [z for z in 'ABC' if d in VAC[z] or d in PONT[z]]

def pied(c,W):
    c.setFont('Corps',7); c.setFillColor(GRIS)
    c.drawString(28,24,"Dates : ministère de l'Éducation nationale (data.education.gouv.fr, calendrier scolaire officiel, lu le 11/12/2026) ; jours fériés : Code du travail, art. L3133-1.")
    c.drawString(28,14,"Mise en page réalisée avec des outils informatiques, dont l'IA. Fichier pour un usage personnel.")

def annuel(c):
    W,H=landscape(A4); c.setPageSize((W,H))
    c.setFillColor(ENCRE); c.setFont('Titre',26); c.drawString(28,H-46,f'Calendrier {AN}')
    c.setFont('TitreI',12); c.setFillColor(GRIS); c.drawString(30,H-64,'Vacances scolaires (zones A, B, C) et jours fériés — France métropolitaine (hors Corse)')
    lx=W-330
    for i,z in enumerate('ABC'):
        c.setFillColor(ZC[z]); c.rect(lx+i*80,H-52,14,6,stroke=0,fill=1); c.setFillColor(ENCRE); c.setFont('Corps',9); c.drawString(lx+i*80+18,H-52,f'Zone {z}')
    c.setFillColor(ROUGE); c.setFont('CorpsB',9); c.drawString(lx+240,H-52,'12 = férié')
    gx,gy,cw,ch=28,H-80,(W-56)/4,(H-120)/3
    for m in range(12):
        x=gx+(m%4)*cw; y=gy-(m//4)*ch
        c.setFillColor(ENCRE); c.setFont('Titre',12); c.drawString(x+6,y-14,MOIS[m])
        dw=(cw-16)/7; c.setFont('Corps',6.5); c.setFillColor(GRIS)
        for j,n in enumerate(JOURS): c.drawCentredString(x+8+dw*j+dw/2,y-26,n[0] if j<5 else n[0])
        d=dt.date(AN,m+1,1); row=0
        while d.month==m+1:
            j=d.weekday(); cx=x+8+dw*j; cy=y-40-row*((ch-50)/6)
            if j>=5: c.setFillColor(FOND); c.rect(cx+1,cy-4,dw-2,13,stroke=0,fill=1)
            f=d in FER; c.setFillColor(ROUGE if f else ENCRE); c.setFont('CorpsB' if f else 'Corps',8)
            c.drawCentredString(cx+dw/2,cy,str(d.day))
            for k,z in enumerate('ABC'):
                if z in zones(d): c.setFillColor(ZC[z]); c.rect(cx+3+k*(dw-6)/3,cy-3.5,(dw-6)/3-0.6,2.2,stroke=0,fill=1)
            if j==6: row+=1
            d+=dt.timedelta(1)
    pied(c,W); c.showPage()

def mensuel(c,m):
    W,H=A4; c.setPageSize((W,H))
    c.setFillColor(ENCRE); c.setFont('Titre',30); c.drawString(36,H-62,MOIS[m]); c.setFont('TitreI',14); c.setFillColor(GRIS); c.drawRightString(W-36,H-58,str(AN))
    top=H-96; gw=(W-72)/7; d0=dt.date(AN,m+1,1); nrow=((d0.weekday()+(dt.date(AN+(m==11),(m+1)%12+1,1)-d0).days-1)//7)+1
    rh=(top-150)/nrow
    c.setFont('CorpsB',9); c.setFillColor(GRIS)
    for j,n in enumerate(JOURS): c.drawString(36+gw*j+4,top+6,n.upper())
    d=d0; row=0
    while d.month==m+1:
        j=d.weekday(); x=36+gw*j; y=top-row*rh
        c.setStrokeColor(FILET); c.setFillColor(FOND if j>=5 else white); c.rect(x,y-rh,gw,rh,stroke=1,fill=1)
        f=d in FER; c.setFillColor(ROUGE if f else ENCRE); c.setFont('Titre' if f else 'CorpsB',14); c.drawString(x+5,y-17,str(d.day))
        if f: c.setFont('Corps',7); c.drawString(x+5,y-27,FER[d][:22])
        zs=zones(d)
        for k,z in enumerate('ABC'):
            if z in zs: c.setFillColor(ZC[z]); c.rect(x+gw-8-(2-k)*7,y-14,5,9,stroke=0,fill=1)
        if j==6: row+=1
        d+=dt.timedelta(1)
    # repères du mois
    c.setFont('CorpsB',9); c.setFillColor(ENCRE); yb=118; c.drawString(36,yb,'Ce mois-ci')
    c.setFont('Corps',8.5); lignes=[]
    for dd,n in sorted(FER.items()):
        if dd.month==m+1: lignes.append(f"{dd.day} {MOIS[m].lower()} : {n} (férié)")
    for desc,z,a,b in sorted(PERIODES,key=lambda p:(p[2],p[1])):
        fin=b-dt.timedelta(1)
        if a<=dt.date(AN+(m==11),(m+1)%12+1,1)-dt.timedelta(1) and b>dt.date(AN,m+1,1): lignes.append(f"Zone {z} : {desc[0].lower()+desc[1:]} du {a.day}/{a.month:02d}/{a.year} au {fin.day}/{fin.month:02d}/{fin.year} (reprise le {b.day}/{b.month:02d})")
    for z in 'ABC':
        for p in PONT[z]:
            if p.month==m+1 and p.year==AN: lignes.append(f"Zone {z} : pont de l'Ascension le {p.day}/{p.month:02d} (pas de cours)")
    for i,t in enumerate(lignes[:8]): c.drawString(36+(i//4)*(W-72)*0.46,yb-14-(i%4)*12,t)
    c.setFillColor(GRIS); c.setFont('Corps',7)
    for i,z in enumerate('ABC'): c.setFillColor(ZC[z]); c.rect(W-200+i*55,yb,5,9,stroke=0,fill=1); c.setFillColor(ENCRE); c.drawString(W-192+i*55,yb+1,f'Zone {z}')
    pied(c,W); c.showPage()

c=canvas.Canvas(sys.argv[2]); c.setTitle(f'Calendrier {AN} – vacances scolaires et jours fériés'); c.setAuthor('DIG16')
annuel(c)
for m in range(12): mensuel(c,m)
c.save()
print('ok', sorted((d.isoformat(),n) for d,n in FER.items())[:3], {z:len(VAC[z]) for z in VAC})
