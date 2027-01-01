import json,re,html,csv,io,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import guides,typographie_fr  # mise en page commune des guides (29/12/2026) : appliquée à la fin
S='/tmp/claude-0/s/918619971127/scratchpad/rge29/';SITE='/home/user/pokedeals/ai-business-lab/chasse-demande/site-dig/'
D=json.load(open(S+'dep.json'))
js=open(S+'carte/package/index.js').read();M=json.loads(js[js.index('{'):js.rindex('}')+1])
NOM={l['id']:l['name'] for l in M['locations']};NOM.update({'971':'Guadeloupe','972':'Martinique','973':'Guyane','974':'La Réunion','976':'Mayotte'})
ordre=sorted(NOM,key=lambda d:(len(d)>2,d.replace('A','.1').replace('B','.2') if d[0]=='2' and d[1] in 'AB' else d))
ordre=sorted(NOM,key=lambda d:(len(d)>2,20.1 if d=='2A' else 20.2 if d=='2B' else float(d)))
assert set(D)-set(NOM)=={'??','FR'},set(D)^set(NOM)
def p(x): return f'{x:.1f}'.replace('.',',')
def m(x): return f'{x:,}'.replace(',','\u202f')
# d,n,aucun,annuaire,reseau,sans,%,mort,%tot,gratuit,vivant
def pal(v): return sum(v>=t for t in (50,55,60,65))
PAL=['#3b3022','#5e4b31','#84693f','#ad8a55','#e2c18c']
def simp(path):
    t=re.findall(r'[a-zA-Z]|-?\d*\.?\d+(?:e-?\d+)?',path);out='';x=y=rx=ry=sx=sy=0.;i=0;c='';first=False
    while i<len(t):
        if t[i].isalpha():
            c=t[i];i+=1
            if c in 'zZ': out+='z';x,y=sx,sy;continue
            first=c in 'mM'
        a,b=float(t[i]),float(t[i+1]);i+=2
        if c in 'mlt': x+=a;y+=b
        elif c in 'ML': x,y=a,b
        else: raise SystemExit('commande '+c)
        X,Y=round(x,1),round(y,1)
        if first: out+=f'M{X:g} {Y:g}';sx,sy=x,y;first=False;rx,ry=X,Y
        elif abs(X-rx)+abs(Y-ry)>=.5: out+=f'l{round(X-rx,1):g} {round(Y-ry,1):g}';rx,ry=X,Y
    return out
svg=''.join(f'<path data-d="{l["id"]}" fill="{PAL[pal(D[l["id"]][6])]}" d="{simp(l["path"])}"><title>{html.escape(l["name"])} : {p(D[l["id"]][6])} %</title></path>' for l in M['locations'])
FR=D['FR'];C=D['16']
old=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'modele-page.html'),encoding='utf-8').read()  # ancien gabarit, converti ensuite par guides.convertir
def faq(L): return ''.join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q,a in L)
nu=lambda s:html.unescape(re.sub('<[^>]+>','',s)).replace('\xa0',' ').replace('\u202f',' ')
def page(slug,titre,desc,h1,corps,FAQ,pub,extra,fil,css='',script='',pied=None):
    u=f'https://dig16.fr/{slug}/';t=old
    t=re.sub(r'<title>.*?</title>',lambda _:f'<title>{titre}</title>',t)
    t=t.replace('https://dig16.fr/etude-sites-artisans-rge-charente/',u)
    t=re.sub(r'(<meta name="description" content=")[^"]*',lambda k:k[1]+desc,t)
    t=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda k:k[1]+desc,t)
    t=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda k:k[1]+nu(titre),t)
    t=re.sub(r'(published_time" content=")[^"]*',lambda k:k[1]+pub,t);t=re.sub(r'(modified_time" content=")[^"]*',lambda k:k[1]+'2026-12-29',t)
    org={"@id":"https://dig16.fr/#organisation"}
    art={"@type":"Article","@id":u+"#article","headline":nu(h1),"description":nu(desc),"inLanguage":"fr-FR","datePublished":pub,"dateModified":"2026-12-29","author":org,"publisher":org,"isPartOf":{"@id":"https://dig16.fr/#site"},"mainEntityOfPage":u,"image":"https://dig16.fr/img/apercu-dig16-v3.jpg","isBasedOn":"https://data.ademe.fr/datasets/liste-des-entreprises-rge-2","spatialCoverage":{"@type":"Place","name":extra['lieu']}}
    g=[art]+extra['ld']+[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":a,"item":b} for i,(a,b) in enumerate(fil+[(nu(h1),u)])]},{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":nu(q),"acceptedAnswer":{"@type":"Answer","text":nu(a)}} for q,a in FAQ]}]
    ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)+'</script>'
    t=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda _:ld,t,flags=re.S)
    if 'france' in slug: t=t.replace('https://dig16.fr/img/apercu-dig16-v3.jpg','https://dig16.fr/img/etude-rge-france.jpg').replace('og:image:width" content="2400','og:image:width" content="1200').replace('og:image:height" content="1260','og:image:height" content="630')
    if css: t=t.replace('.maj{font-size',css+'\n.maj{font-size',1)
    a,b=t.index('<article>')+9,t.index('</article>')
    t=t[:a]+f'\n<h1>{h1}</h1>\n'+corps+'\n'+t[b:]
    if pied: t=t.replace('<a href="/facturation-electronique-artisans/">Facturation',pied+'<a href="/facturation-electronique-artisans/">Facturation',1)
    if script: t=t.replace('<script src="/mesure.js" defer>',script+'\n<script src="/mesure.js" defer>',1)
    t=typographie_fr.passer(guides.convertir(t,slug+'/index.html'),True)[0]
    os.makedirs(SITE+slug,exist_ok=True);open(SITE+slug+'/index.html','w').write(t)
    print(slug,len(t)//1024,'ko',len(nu(corps).split()),'mots, titre',len(nu(titre)),'desc',len(nu(desc)))
SRC='''<li>ADEME, «&nbsp;Liste des entreprises RGE&nbsp;», <a href="https://data.ademe.fr/datasets/liste-des-entreprises-rge-2" rel="noopener">data.ademe.fr</a>, Licence Ouverte, données mises à jour le 28 décembre 2026, lues le 29 décembre 2026.</li>
<li>Existence des noms de domaine&nbsp;: résolveur DNS ouvert de Google (dns.google), interrogé par DIG16 le 29 décembre 2026, deux fois pour les noms sans réponse normale.</li>'''
VERIF='''<ul class="verif">
<li>Cherchez votre entreprise dans l’annuaire <a href="https://france-renov.gouv.fr/annuaires-professionnels/artisan-rge-architecte" rel="noopener">France Rénov’</a> ou dans les <a href="https://data.ademe.fr/datasets/liste-des-entreprises-rge-2" rel="noopener">données ouvertes de l’ADEME</a>, et regardez l’adresse de site indiquée.</li>
<li>Ouvrez-la depuis votre téléphone&nbsp;: arrive-t-on bien sur votre site, et votre numéro s’appelle-t-il d’un geste&nbsp;?</li>
<li>Adresse absente, fausse ou remplacée par une fiche d’annuaire&nbsp;? Demandez la correction, en principe à l’organisme qui a délivré votre qualification (Qualibat, Qualit’EnR, Qualifelec…).</li>
<li>Pas de site du tout&nbsp;? Vérifiez au moins votre fiche Google&nbsp;: c’est souvent elle que vos clients voient en premier.</li>
</ul>'''
# ---- France
opts='<option value="FR">France entière</option>'+''.join(f'<option value="{d}">{d} – {html.escape(NOM[d])}</option>' for d in ordre)
def tr(d):
    l=D[d];return f'<tr><td data-label="Département">{d} {html.escape(NOM[d])}</td><td data-label="Établissements RGE">{m(l[1])}</td><td data-label="Sans site à eux">{m(l[5])}</td><td data-label="Part">{p(l[6])} %</td><td data-label="Domaine introuvable">{l[7]}</td></tr>'
rang=sorted([d for d in NOM if D[d][1]>=100],key=lambda d:-D[d][5]/D[d][1]);h3,b3=rang[:5],rang[-5:][::-1];print(h3,b3,len(rang))
barre=lambda L:'<ol class="barres">'+''.join(f'<li><span>{html.escape(NOM[d])}</span><i style="width:{D[d][6]:.1f}%"></i><b>{p(D[d][6])}&nbsp;%</b></li>' for d in L)+'</ol>'
F1=[('Combien d’artisans RGE n’ont pas de site internet en France&nbsp;?',f'Dans l’annuaire officiel publié par l’ADEME (données du 28 décembre 2026), {m(FR[5])} des {m(FR[1])} établissements RGE, soit {p(FR[6])} %, n’indiquent aucun site à eux&nbsp;: {m(FR[2])} n’indiquent rien, {m(FR[3])} renvoient vers une fiche d’annuaire et {m(FR[4])} vers une page de réseau social ou une adresse inutilisable. Certains ont pourtant un site qu’ils n’ont pas déclaré.'),
('Pourquoi une fiche Qualit’EnR n’est-elle pas comptée comme un site&nbsp;?','Parce que c’est une page de l’organisme de qualification, au même modèle pour tous, avec le métier, le certificat et les coordonnées. L’artisan peut la compléter et elle est utile, mais ce n’est ni son adresse ni son site.'),
('Comment corriger l’adresse de mon site dans l’annuaire RGE&nbsp;?','En principe auprès de l’organisme qui a délivré la qualification (Qualibat, Qualit’EnR, Qualifelec…)&nbsp;: c’est lui qui transmet les informations. Vérifiez ensuite le résultat dans l’annuaire France Rénov’.'),
('Puis-je réutiliser ces chiffres&nbsp;?','Oui, librement, avec la mention «&nbsp;Étude DIG16, décembre 2026, d’après les données ouvertes de l’ADEME&nbsp;» et un lien vers cette page. Le tableau par département se télécharge au format CSV.')]
corps=f'''<p class="date">Étude publiée le 29 décembre 2026 · DIG16, Ruffec (Charente)</p>
<p class="chapo">Pour une rénovation énergétique, un particulier peut choisir son artisan dans l’annuaire officiel des professionnels RGE. Que voit-il quand il cherche leur site&nbsp;? Nous avons analysé l’annuaire entier, département par département.</p>

<div class="reponse"><p><b>En résumé&nbsp;:</b> sur <b>{m(FR[1])} établissements RGE</b>, <b>{m(FR[5])} ({p(FR[6])} %) n’indiquent aucun site à eux</b>. Plus d’un tiers n’indiquent rien, et un sur cinq renvoie vers une simple fiche d’annuaire. S’y ajoutent {m(FR[7])} établissements dont le nom de domaine est introuvable.</p></div>

<div class="chiffres">
<div><b>{p(FR[6])}&nbsp;%</b><span>n’indiquent aucun site à eux</span></div>
<div><b>{p(100*FR[2]/FR[1])}&nbsp;%</b><span>n’indiquent aucune adresse ({m(FR[2])})</span></div>
<div><b>{p(100*FR[3]/FR[1])}&nbsp;%</b><span>renvoient vers une fiche d’annuaire ({m(FR[3])})</span></div>
<div><b>{m(FR[7])}</b><span>établissements dont le nom de domaine est introuvable</span></div>
</div>

<h2 id="carte">La carte, département par département</h2>
<p>Part des établissements RGE qui n’indiquent aucun site à eux. Touchez un département ou choisissez-le dans la liste.</p>
<div class="choix"><label for="dep">Votre département</label><select id="dep">{opts}</select></div>
<div class="fiche-dep" id="fiche" aria-live="polite"><b id="fd-n">France entière</b><span id="fd-t">{p(FR[6])} % des {m(FR[1])} établissements RGE n’indiquent aucun site à eux.</span></div>
<figure class="carte-fr"><svg viewBox="{M['viewBox']}" role="img" aria-label="Carte de France : part des établissements RGE sans site à eux. Les chiffres sont dans le tableau plus bas.">{svg}</svg>
<figcaption><span class="legende">{''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c,t in zip(PAL,['moins de 50 %','50 à 55 %','55 à 60 %','60 à 65 %','65 % et plus']))}</span>Fond de carte&nbsp;: <a href="https://github.com/VictorCazanave/svg-maps" rel="noopener">svg-maps</a>, Victor Cazanave (<a href="https://creativecommons.org/licenses/by/4.0/deed.fr" rel="noopener">CC BY 4.0</a>), tracé simplifié. Outre-mer&nbsp;: dans la liste et le tableau.</figcaption></figure>

<h2 id="ecarts">De 46 % à 77 % selon les départements</h2>
<p>Parmi les {len(rang)} départements qui comptent au moins 100 établissements RGE, la part va de 45,9 % dans les Hauts-de-Seine à 77,2 % dans le Cantal.</p>
<h3>Là où les sites manquent le plus</h3>{barre(h3)}
<h3>Là où ils manquent le moins</h3>{barre(b3)}
<details><summary>Voir le tableau complet ({len(NOM)} départements)</summary><div class="tab-dep"><table>
<thead><tr><th>Département</th><th>Établissements RGE</th><th>Sans site à eux</th><th>Part</th><th>Domaine introuvable</th></tr></thead><tbody>{''.join(tr(d) for d in ordre)}</tbody></table></div></details>
<div class="liens"><a href="/etude-sites-artisans-rge-france/donnees-departements.csv" download>Télécharger les chiffres (CSV)</a><a href="/etude-sites-artisans-rge-charente/">Le détail pour la Charente</a></div>

<h2 id="fiche-annuaire">Près d’un site indiqué sur trois n’en est pas un</h2>
<p>C’est la surprise de cette étude. À première vue, près des deux tiers des établissements indiquent une adresse. Mais pour {m(FR[3])} d’entre eux, elle mène à une fiche d’annuaire, presque toujours celle de l’organisme de qualification Qualit’EnR. Le client y trouve les qualifications, le certificat et les coordonnées, sur une page au même modèle pour tous. Ce n’est pas le site de l’artisan.</p>
<p>Deuxième piège&nbsp;: {m(FR[7])} établissements indiquent un nom de domaine qui n’existe pas, ou plus. Le client clique et tombe sur une erreur. C’est le cas le plus simple à régler&nbsp;: un nom non renouvelé peut parfois être repris, et une faute de frappe se corrige.</p>

<h2 id="verifier">Artisans&nbsp;: vérifiez votre fiche en 2 minutes</h2>
{VERIF}

<h2 id="methode">Méthode et limites</h2>
<p><b>Source&nbsp;:</b> «&nbsp;Liste des entreprises RGE&nbsp;», ADEME, données ouvertes mises à jour le 28 décembre 2026. Une entreprise y figure sur plusieurs lignes quand elle a plusieurs qualifications&nbsp;: chaque numéro SIRET est compté une seule fois, et la fiche d’annuaire n’est retenue que si aucune de ses lignes ne donne une autre adresse. La liste comprend aussi des bureaux d’études, des architectes et des agences de grands groupes.</p>
<p><b>Classement&nbsp;:</b> «&nbsp;sans site à eux&nbsp;» réunit les établissements sans adresse, ceux dont l’adresse mène à une fiche d’annuaire (Qualit’EnR, Ordre des architectes, PagesJaunes…) et ceux qui indiquent un réseau social ou une adresse inutilisable. Les pages gratuites d’hébergeurs ({FR[9]} cas repérés) sont comptées comme des sites. Le classement est automatique&nbsp;: quelques cas isolés peuvent être mal rangés. Le département est déduit du code postal.</p>
<p><b>Noms de domaine&nbsp;:</b> {m(22514)} noms différents ont été vérifiés, et une seconde fois tous ceux qui ne répondaient pas normalement. Un nom est dit «&nbsp;introuvable&nbsp;» seulement si le nom et sa version en «&nbsp;www&nbsp;» sont tous deux déclarés inexistants. Nous n’avons pas ouvert chaque site&nbsp;: d’autres peuvent être en panne.</p>
<p><b>Limites&nbsp;:</b> l’étude décrit ce que voit un client dans l’annuaire officiel, pas la réalité de chaque entreprise. Certaines ont un site qu’elles n’ont pas déclaré&nbsp;: leurs clients ne le trouvent donc pas depuis l’annuaire. {D['??'][1]} établissements sans code postal exploitable sont comptés dans le total national, pas dans les départements. Aucun nom d’entreprise n’est publié.</p>

<h2 id="questions">Questions fréquentes</h2>
{faq(F1)}

<div class="appel">
<p><b>Votre fiche ne mène à aucun site à vous&nbsp;?</b> DIG16 refait gratuitement la page d’accueil de votre entreprise, partout en France. Vous regardez, puis vous décidez, à tête reposée.</p>
<a class="btn" href="/#contact">Demander ma démo gratuite</a>
<div class="liens"><a href="/site-internet-artisan/">Le guide pour artisans</a><a href="/contrat-site-internet-artisan/">4 questions avant de signer</a><a href="/test-du-pouce/">Le test du pouce</a></div>
</div>

<h2>Sources</h2>
<ul class="sources">
{SRC}
</ul>
<p class="maj">Mis à jour le 29 décembre 2026.</p>'''
css='''.choix{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem .9rem;margin:1.2rem 0 .8rem}.choix label{color:#fff;font-weight:500}.choix select{font:inherit;font-size:1rem;min-height:48px;max-width:100%;padding:.5rem .9rem;border-radius:12px;border:1px solid rgba(200,164,110,.45);background:#181613;color:#efe9df}
.fiche-dep{min-height:6.6rem;background:rgba(200,164,110,.1);border:1px solid rgba(200,164,110,.35);border-radius:14px;padding:.9rem 1.1rem}.fiche-dep b{display:block;font-family:'Instrument Serif','Instrument Serif Fallback',Georgia,serif;font-weight:400;font-size:1.5rem;line-height:1.2}.fiche-dep span{color:var(--encre)}
.carte-fr{margin:1.2rem 0}.carte-fr svg{display:block;width:100%;height:auto;max-height:620px}.carte-fr path{stroke:#0f0e0c;stroke-width:1.2;stroke-linejoin:round;cursor:pointer}.carte-fr path.choisi{stroke:#fff;stroke-width:2.4}
@media (hover:hover) and (pointer:fine){.carte-fr path:hover{stroke:#fff;stroke-width:1.8}}
.carte-fr figcaption a{display:inline-block;padding:.75rem .2rem;margin:-.5rem 0}
.carte-fr figcaption{font-size:.85rem;color:var(--doux)}.legende{display:flex;flex-wrap:wrap;gap:.4rem 1.1rem;margin:.6rem 0}.legende span{display:inline-flex;align-items:center;gap:.45rem;color:var(--encre)}.legende i{width:1rem;height:1rem;border-radius:4px;border:1px solid rgba(239,233,223,.25)}
.barres{list-style:none;padding:0}.barres li{display:grid;grid-template-columns:9.5rem 1fr 4.2rem;align-items:center;gap:.7rem;margin:.5rem 0}.barres span{color:var(--encre);line-height:1.25}.barres i{height:.7rem;background:#ad8a55;border-radius:0 4px 4px 0}.barres b{text-align:right;font-variant-numeric:tabular-nums}
.tab-dep{padding:0 0 .9rem!important;overflow-x:auto}.tab-dep td:not(:first-child),.tab-dep th:not(:first-child){text-align:right;font-variant-numeric:tabular-nums}
@media (max-width:640px){.barres li{grid-template-columns:7rem 1fr 4rem}.tab-dep thead{display:none}.tab-dep table,.tab-dep tbody{display:block}.tab-dep tr{display:grid;grid-template-columns:1fr auto;padding:.7rem 0;border-bottom:1px solid var(--ligne)}.tab-dep td{border:0;padding:.12rem 0;font-size:.86rem;display:flex;gap:.5rem;justify-content:space-between;grid-column:1/-1}.tab-dep td:not(:first-child)::before{content:attr(data-label)}.tab-dep td:first-child{color:#fff;font-size:1rem}}'''
J={d:[NOM.get(d,'France entière')]+[D[d][i] for i in (1,2,3,5,6,7)] for d in ordre+['FR']}
script='<script>(function(){var D='+json.dumps(J,ensure_ascii=False,separators=(',',':'))+''';var s=document.getElementById('dep'),n=document.getElementById('fd-n'),t=document.getElementById('fd-t'),P=document.querySelectorAll('.carte-fr path');
function f(x){return x.toLocaleString('fr-FR')}
function voir(d){var v=D[d];if(!v)return;n.textContent=v[0];t.textContent=v[5].toLocaleString('fr-FR',{minimumFractionDigits:1})+' % n’indiquent aucun site à eux : '+f(v[4])+' établissements RGE sur '+f(v[1])+' ('+f(v[2])+' sans adresse, '+f(v[3])+' avec une fiche d’annuaire). Nom de domaine introuvable : '+f(v[6])+'.';
P.forEach(function(p){var c=p.getAttribute('data-d')===d;p.classList.toggle('choisi',c);if(c)p.parentNode.appendChild(p)});s.value=d}
s.addEventListener('change',function(){voir(s.value)});P.forEach(function(p){p.addEventListener('click',function(){voir(p.getAttribute('data-d'))})})})()</script>'''
o=io.StringIO();w=csv.writer(o,delimiter=';',lineterminator='\n');w.writerow(['code','departement','etablissements_rge','aucune_adresse','fiche_annuaire','reseau_social_ou_adresse_inutilisable','sans_site_a_eux','part_sans_site_a_eux_pct','nom_de_domaine_introuvable'])
for d in ordre: w.writerow([d,NOM[d]]+[D[d][i] for i in (1,2,3,4,5)]+[p(D[d][6]),D[d][7]])
w.writerow(['FR','France entière (dont codes postaux non exploitables)']+[FR[i] for i in (1,2,3,4,5)]+[p(FR[6]),FR[7]])
ds={"@type":"Dataset","@id":"https://dig16.fr/etude-sites-artisans-rge-france/#donnees","name":"Présence d’un site internet chez les entreprises RGE, par département (décembre 2026)","description":"Nombre d’établissements RGE par département français, nombre et part de ceux qui n’indiquent aucun site internet à eux dans l’annuaire officiel de l’ADEME, et nombre de noms de domaine introuvables.","inLanguage":"fr-FR","datePublished":"2026-12-29","temporalCoverage":"2026-12-28","creator":{"@id":"https://dig16.fr/#organisation"},"license":"https://www.etalab.gouv.fr/licence-ouverte-open-licence/","isAccessibleForFree":True,"isBasedOn":"https://data.ademe.fr/datasets/liste-des-entreprises-rge-2","spatialCoverage":{"@type":"Place","name":"France"},"distribution":[{"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":"https://dig16.fr/etude-sites-artisans-rge-france/donnees-departements.csv"}]}
page('etude-sites-artisans-rge-france','Artisans RGE&nbsp;: 57 % n’indiquent aucun site à eux (carte)',f'Étude DIG16 sur les {m(FR[1]).replace(chr(8239)," ")} établissements RGE de France : {p(FR[6])} % n’indiquent aucun site à eux dans l’annuaire officiel. Carte et chiffres par département.','Artisans RGE de France&nbsp;: 57&nbsp;% n’indiquent aucun site à eux',corps,F1,'2026-12-29',{'lieu':'France','ld':[ds]},[('Accueil','https://dig16.fr/')],css,script,'<a href="/etude-sites-artisans-rge-charente/">Étude&nbsp;: les artisans RGE de Charente</a>')
open(SITE+'etude-sites-artisans-rge-france/donnees-departements.csv','w',encoding='utf-8-sig').write(o.getvalue())
# ---- Charente
F2=[('Combien d’entreprises RGE de Charente n’ont pas de site internet&nbsp;?',f'Dans l’annuaire officiel publié par l’ADEME (données du 28 décembre 2026), {C[5]} des {C[1]} établissements RGE de Charente, soit {p(C[6])} %, n’indiquent aucun site à eux&nbsp;: {C[2]} n’indiquent rien, {C[3]} renvoient vers une fiche d’annuaire et {C[4]} vers un réseau social. Certains ont pourtant un site qu’ils n’ont pas déclaré.'),
('Pourquoi un site indiqué peut-il ne mener nulle part&nbsp;?',f'Deux causes sont possibles&nbsp;: un nom de domaine qui n’a pas été renouvelé, ou une adresse mal saisie. C’est le cas de {C[7]} établissements de Charente.'),
F1[2],F1[3][:1]+('Oui, librement, avec la mention «&nbsp;Étude DIG16, décembre 2026, d’après les données ouvertes de l’ADEME&nbsp;» et un lien vers cette page.',)]
T=lambda a,b,c:f'<tr><td data-label="Mesure">{a}</td><td data-label="Nombre">{b}</td><td data-label="Part">{c}</td></tr>'
corps2=f'''<p class="date">Étude publiée le 7 décembre 2026, corrigée le 29 décembre 2026 · DIG16, Ruffec (Charente)</p>
<p class="chapo">Quand un particulier cherche un artisan pour une rénovation énergétique, l’annuaire officiel des professionnels RGE est l’un des outils mis à sa disposition par l’État. En Charente, plus de six établissements sur dix n’y indiquent aucun site internet à eux.</p>

<div class="reponse"><p><b>En résumé&nbsp;:</b> sur les <b>{C[1]} établissements RGE de Charente</b>, <b>{C[5]} ({p(C[6])} %) n’indiquent aucun site à eux</b>&nbsp;: {C[2]} n’indiquent rien, {C[3]} renvoient vers une fiche d’annuaire et {C[4]} vers un réseau social. {C[7]} autres indiquent un nom de domaine introuvable. Pour la France entière, la part est de {p(FR[6])} %.</p></div>

<div class="chiffres">
<div><b>{p(C[6])}&nbsp;%</b><span>n’indiquent aucun site à eux ({C[5]} sur {C[1]})</span></div>
<div><b>{C[2]}</b><span>n’indiquent aucune adresse</span></div>
<div><b>{C[3]}</b><span>renvoient vers une simple fiche d’annuaire</span></div>
<div><b>{C[7]}</b><span>ont un nom de domaine introuvable</span></div>
</div>

<div class="liens"><a href="/etude-sites-artisans-rge-france/">Comparer avec les autres départements&nbsp;: la carte de France</a></div>

<h2 id="correction">Ce que nous avons corrigé</h2>
<p>La première version, du 7 décembre, annonçait 35,2 % d’entreprises sans site qui s’ouvre. Elle comptait comme des sites les fiches de l’annuaire Qualit’EnR&nbsp;: elles s’ouvrent bien, mais ce ne sont pas les sites des artisans. Nous avons repris le calcul sur les données du 28 décembre, avec la même règle que pour l’étude nationale. Le nombre d’entreprises sans adresse, lui, n’a presque pas bougé (104, puis {C[2]}).</p>

<h2 id="resultats">Les résultats en détail</h2>
<div class="defile"><table>
<thead><tr><th>Ce que nous avons mesuré</th><th>Nombre</th><th>Part</th></tr></thead>
<tbody>
{T('Établissements RGE de Charente (code postal en 16)',C[1],'100 %')}
{T('Aucune adresse de site',C[2],p(100*C[2]/C[1])+' %')}
{T('Adresse qui mène à une fiche d’annuaire',C[3],p(100*C[3]/C[1])+' %')}
{T('Adresse qui mène à un réseau social',C[4],p(100*C[4]/C[1])+' %')}
{T('<b>Total sans site à eux</b>',f'<b>{C[5]}</b>',f'<b>{p(C[6])} %</b>')}
{T('Site indiqué, mais nom de domaine introuvable',C[7],p(100*C[7]/C[1])+' %')}
{T('Site indiqué, sans nom de domaine introuvable',C[9]+C[10],p(100*(C[9]+C[10])/C[1])+' %')}
</tbody>
</table></div>
<p>Nous ne publions aucun nom&nbsp;: le but est d’aider, pas de pointer du doigt.</p>

<h2 id="pourquoi">Pourquoi cela peut coûter des clients</h2>
<p>Un client qui compare plusieurs artisans RGE clique sur les sites proposés. S’il n’y a pas de lien, ou s’il ne s’ouvre pas, il peut passer au suivant, celui dont il voit les réalisations et le numéro en un geste. Un site qui ne s’ouvre plus peut aussi faire douter&nbsp;: l’entreprise est-elle toujours en activité&nbsp;?</p>

<h2 id="verifier">Artisans&nbsp;: vérifiez votre fiche en 2 minutes</h2>
{VERIF}

<h2 id="methode">Méthode et limites</h2>
<p><b>Source&nbsp;:</b> «&nbsp;Liste des entreprises RGE&nbsp;», ADEME, données ouvertes sous Licence Ouverte, mises à jour le 28 décembre 2026. Chaque numéro SIRET est compté une seule fois, et la fiche d’annuaire n’est retenue que si aucune de ses lignes ne donne une autre adresse. La liste comprend aussi des architectes et des bureaux d’études.</p>
<p><b>Noms de domaine&nbsp;:</b> un nom est dit «&nbsp;introuvable&nbsp;» seulement si le nom et sa version en «&nbsp;www&nbsp;» sont tous deux déclarés inexistants, lors de deux vérifications.</p>
<p><b>Limites&nbsp;:</b> l’étude décrit ce que voit un client dans l’annuaire officiel, pas la réalité de chaque entreprise. Certaines ont un site qu’elles n’ont pas déclaré, et un site dont le nom existe peut être en panne.</p>

<h2 id="questions">Questions fréquentes</h2>
{faq(F2)}

<div class="appel">
<p><b>Vous êtes artisan en Charente et votre fiche ne mène à aucun site à vous&nbsp;?</b> DIG16 refait gratuitement la page d’accueil de votre entreprise. Vous regardez, puis vous décidez, à tête reposée.</p>
<a class="btn" href="/#contact">Demander ma démo gratuite</a>
<div class="liens"><a href="/creation-site-internet-charente/">Création de site en Charente</a><a href="/site-internet-artisan/">Le guide pour artisans</a><a href="/contrat-site-internet-artisan/">4 questions avant de signer</a></div>
</div>

<h2>Sources</h2>
<ul class="sources">
{SRC}
<li>Première version référencée comme réutilisation du jeu de données de l’ADEME sur <a href="https://www.data.gouv.fr/reuses/sites-internet-des-entreprises-rge-de-charente-combien-souvrent-depuis-lannuaire-officiel-decembre-2026" rel="noopener">data.gouv.fr</a>, le 7 décembre 2026.</li>
</ul>
<p class="maj">Mis à jour le 29 décembre 2026.</p>'''
page('etude-sites-artisans-rge-charente','RGE Charente&nbsp;: 6 artisans sur 10 n’indiquent aucun site à eux',f'Étude DIG16 (décembre 2026) : {C[5]} des {C[1]} établissements RGE de Charente, soit {p(C[6])} %, n’indiquent aucun site à eux dans l’annuaire officiel.','Artisans RGE de Charente&nbsp;: six sur dix n’indiquent aucun site à eux',corps2,F2,'2026-12-07',{'lieu':'Charente (16), France','ld':[]},[('Accueil','https://dig16.fr/'),('Création de site internet en Charente','https://dig16.fr/creation-site-internet-charente/')],pied='<a href="/etude-sites-artisans-rge-france/">Étude&nbsp;: la carte de France des artisans RGE</a>')
