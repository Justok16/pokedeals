from playwright.sync_api import sync_playwright
U='http://127.0.0.1:4762/demarchage-toiture-vos-droits'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for w,h in [(320,640),(390,844),(768,1024),(1280,800),(1920,1080)]:
        for cs in ('light','dark'):
            c=b.new_context(viewport={'width':w,'height':h},color_scheme=cs,device_scale_factor=2 if w in(390,1280) else 1,has_touch=w<800); g=c.new_page(); err=[]
            g.on('pageerror',lambda e:err.append(str(e))); g.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
            g.goto(U); o=g.evaluate("[document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).length]")
            g.fill('#signe','2026-12-28'); print(w,cs,'débord',o,g.inner_text('#d7'),'|',g.inner_text('#d14'),'|',g.inner_text('#etat'),err)
            if w in(390,1280): g.screenshot(path=f'v-{w}-{cs}.png',full_page=True)
            c.close()
    c=b.new_context(viewport={'width':390,'height':844},permissions=['clipboard-read','clipboard-write']); g=c.new_page(); g.goto(U)
    # horloge fixée pour les cas limites
    g.clock.set_fixed_time('2027-06-15T10:00:00'); g.reload()
    for s,a in [('2027-01-04','lundi 18 janvier 2027'),('2026-12-18','lundi 4 janvier 2027'),('2027-03-13','mardi 30 mars 2027'),('2027-04-17','lundi 3 mai 2027'),('2027-04-22','vendredi 7 mai 2027'),('2027-04-24','lundi 10 mai 2027'),('2027-05-03','mardi 18 mai 2027'),('2027-06-10','jeudi 24 juin 2027')]:
        g.fill('#signe',s); t=g.inner_text('#d14'); print('OK' if a in t else 'ALERTE',s,t,'|',g.inner_text('#d7'),'|',g.inner_text('#etat')[:50])
    g.fill('#signe','2027-08-01'); print(g.inner_text('#etat')); g.fill('#signe',''); print(g.inner_text('#d14'),g.is_visible('#etat'))
    g.click('#copier'); g.wait_for_timeout(200); print(g.inner_text('#copie'),'|',repr(g.evaluate('navigator.clipboard.readText()')[:90]))
    for h in g.eval_on_selector_all('a[href^="/"],a[href^="#"]','e=>[...new Set(e.map(x=>x.href))]'):
        r=g.request.get(h.split('#')[0]); 
        if r.status!=200: print('LIEN',h,r.status)
    g.goto('http://127.0.0.1:4762/#demande'); print('formulaire',g.locator('#demande').count())
    b.close()
