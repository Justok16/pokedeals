"""Pages à lire, sur téléphone : jamais plus d un écran de suite sans bouton « démo » ou « appeler » (30/12/2026).
Servir une copie du site sur le port 4732 puis : python3 outils/controle_boutons.py /le-projet/,/metiers/ (ou BASE=https://dig16.fr)."""
import os, sys
from playwright.sync_api import sync_playwright
P=sys.argv[1].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for w,h in ((390,844),(320,568)):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w==390 else 1,is_mobile=True,has_touch=True); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:m.type=='error' and er.append(m.text))
        for u in P:
            n=u.strip('/'); pg.goto(os.environ.get("BASE", "http://127.0.0.1:4732")+u); pg.wait_for_timeout(500); H=pg.evaluate('document.documentElement.scrollHeight'); y=0; sans=0; pire=0; vis=0; doublon=0; shot=0
            while y<H-h:
                pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(330)
                r=pg.evaluate("""()=>{const B=document.getElementById('barre'),v=getComputedStyle(B).opacity>.9;const a=[...document.querySelectorAll('a[href$="#contact"],a[href^="tel:"]')].some(e=>{if(B.contains(e))return false;const r=e.getBoundingClientRect();return r.height&&r.top<innerHeight&&r.bottom>0});
                 const s=[...document.querySelectorAll('[data-suite]')].some(e=>{const r=e.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0});const f=document.querySelector('body>footer');return [v,a,s,!!f&&f.getBoundingClientRect().top<innerHeight]}""")
                vis+=r[0]; doublon+=r[0] and (r[1] or r[2] or r[3]); sans=0 if any(r) else sans+1; pire=max(pire,sans)
                if r[0] and vis==3 and w==390: pass
                y+=int(h*.7)
            print('OK ' if pire<=1 and not doublon and not er and pg.evaluate('document.documentElement.scrollWidth<=innerWidth') else 'ALERTE',w,u,'écrans sans bouton de suite:',pire,'barre vue',vis,'fois, en double',doublon,er)
    pg=b.new_page(viewport={'width':1440,'height':900}); pg.goto(os.environ.get("BASE", "http://127.0.0.1:4732")+P[0]); pg.evaluate('scrollTo(0,2000)'); pg.wait_for_timeout(400); print('PC barre affichée :',pg.locator('#barre').is_visible())
