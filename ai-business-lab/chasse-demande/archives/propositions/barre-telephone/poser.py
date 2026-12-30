"""Pose la barre sur les pages à lire : python3 poser.py <dossier du site>"""
import sys,shutil,os
R=sys.argv[1]; shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'barre.js'),R+'/moteur/barre.js')
for p in 'le-projet metiers site-internet-artisan facturation-electronique-artisans contrat-site-internet-artisan etude-sites-artisans-rge-france etude-sites-artisans-rge-charente creation-site-internet-charente'.split():
    f=f'{R}/{p}/index.html'; t=open(f,encoding='utf-8').read(); assert t.count('</body>')==1 and 'barre.js' not in t
    open(f,'w',encoding='utf-8').write(t.replace('</body>','<script src="/moteur/barre.js?v=20261230" defer></script>\n</body>'))
f=R+'/demos/menuisier/index.html'; t=open(f,encoding='utf-8').read()
a='<button type="button">Envoyer</button>'; assert t.count(a)==1 and t.count('onsubmit="event.preventDefault()"')==1
t=t.replace(a,'<button type="submit">Envoyer</button>').replace('onsubmit="event.preventDefault()"','onsubmit="event.preventDefault();document.getElementById(\'suite-envoi\').textContent=\'Ceci est une démonstration&nbsp;: rien n’a été envoyé. Sur votre site, la demande arrive dans votre boîte mail.\'"')
i=t.index('</form>',t.index('suite-envoi')); t=t[:i]+'<p id="suite-envoi" role="status" style="margin:0"></p>'+t[i:]
open(f,'w',encoding='utf-8').write(t)
