import json,sys,glob,re,collections
D,S=sys.argv[1:]
def L(p):
    j=json.loads(json.load(open(glob.glob(f'{D}/*{p}.json')[0]))['rawHtml']);return j
R={}
for p in ['vineey','acgsxo','xjalnu','5bs8hw','ppbxol','mx4mk3','yvg42g','06208h']:
    for x in L(p)['results']: R[x['siret']]=((x.get('code_postal') or ''),(x.get('site_internet') or '').strip())
N={}
for p in ['z270bn','pxb71n','grueg3']:
    j=L(p);print(p,j['totalCollapse'],len(j['results']))
    for x in j['results']: N[x['siret']]=x['site_internet'].strip()
def host(u):
    u=re.sub(r'^\s*(https?:/*)+','',u.lower()).split('/')[0].split('?')[0].split('#')[0].split(':')[0]
    if '@' in u: return 'EMAIL'
    return re.sub(r'^www\d?\.','',u).strip('. ')
SOC=('facebook.com','instagram.com','linkedin.com','youtube.com','tiktok.com','fb.com','twitter.com','x.com','pinterest.','linktr.ee','facebook.fr')
ANN=('qualit-enr.org','architectes-pour-tous.fr','architectes.org','pagesjaunes.fr','qualibat.com','qualibat.fr','share.google','business.google.com','g.page','meilleur-artisan.com','qualifelec.fr','societe.com','mappy.com','houzz.fr','travaux.com','europages.fr','verif.com','annuaire','google.com/maps','quelleenergie.fr','faire.gouv.fr','france-renov.gouv.fr','goo.gl','kompass.com')
FREE=('wixsite.com','jimdo','site-solocal.com','solocal','e-monsite.com','webnode','business.site','sites.google.com','wordpress.com','weebly.com','blogspot.','overblog','over-blog','wix.com','eatbu','odoo.com','strikingly.com','site123.me','pagesperso-orange.fr','pagesperso','free.fr','wanadoo.fr')
def end(h,L): return any(h==l or h.endswith('.'+l) or (l.endswith('.') and l in h) or ('.' not in l and l in h) for l in L)
def cat(s):
    u=N.get(s) or R[s][1]
    if not u: return 'aucun',''
    h=host(u)
    if end(h,SOC): return 'reseau',h
    if end(h,ANN): return 'annuaire',h
    if h=='EMAIL' or not re.fullmatch(r'([a-z0-9à-ÿ_-]+\.)+[a-zà-ÿ]{2,}',h): return 'invalide',h
    if end(h,FREE): return 'gratuit',h
    return 'propre',h
C={s:cat(s) for s in R}
json.dump({s:(R[s][0],)+C[s] for s in R},open(S+'/cat.json','w'))
def show(t,sel):
    c=collections.Counter(C[s][0] for s in sel);n=len(sel);print(t,n,{k:(v,round(100*v/n,1)) for k,v in c.most_common()})
show('France',list(R));show('Charente',[s for s in R if R[s][0][:2]=='16'])
print('dans N mais pas R',len(set(N)-set(R)))
print(collections.Counter(C[s][1] for s in R if C[s][0] in('annuaire','reseau','invalide')).most_common(30))
print(collections.Counter(C[s][1] for s in R if C[s][0]=='propre').most_common(60))
print('hotes propres',len({C[s][1] for s in R if C[s][0]=='propre'}))
