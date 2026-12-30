import functools, http.server, sys, threading
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=sys.argv[1])); threading.Thread(target=s.serve_forever,daemon=True).start(); U=f"http://127.0.0.1:{s.server_port}/"
ok=lambda n,v:print('OK    ' if v else 'ALERTE',n)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    # rotation du téléphone
    c=b.new_context(viewport={"width":412,"height":915},has_touch=True,is_mobile=True); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.goto(U,wait_until="load"); g.wait_for_timeout(1200)
    ok('portrait : replié',g.evaluate("!garanties.open&&document.getElementById('faq').classList.contains('court')"))
    g.set_viewport_size({"width":915,"height":412}); g.wait_for_timeout(700); ok('tourné : tout ouvert, bouton parti',g.evaluate("garanties.open&&!document.getElementById('faq').classList.contains('court')&&document.getElementById('faq-tout').hidden"))
    g.set_viewport_size({"width":412,"height":915}); g.wait_for_timeout(700); ok('revenu droit : garanties touchables',g.evaluate("getComputedStyle(document.querySelector('#garanties summary')).pointerEvents==='auto'"))
    g.goto(U+'#100%',wait_until="load"); g.goto(U+'?x=1#100%',wait_until="load"); g.wait_for_timeout(1200); ok(f'ancre mal formée sans erreur {E}',not E); c.close()
    # retour arrière après avoir déplié les questions
    c=b.new_context(viewport={"width":390,"height":844},has_touch=True,is_mobile=True); g=c.new_page(); g.goto(U,wait_until="load"); g.wait_for_timeout(1000); g.locator('#faq-tout').tap(); g.wait_for_timeout(300); y=g.evaluate("scrollY"); g.goto(U+'le-projet/',wait_until="load"); g.go_back(wait_until="load"); g.wait_for_timeout(1800); ok(f'retour arrière : questions toujours dépliées, position {y:.0f} → {g.evaluate("scrollY"):.0f}',g.evaluate("!document.getElementById('faq').classList.contains('court')")); c.close()
    # ordinateur : les 4 cartes s'empilent dans l'ordre ; clavier
    for m in ('no-preference','reduce'):
        c=b.new_context(viewport={"width":1440,"height":900},reduced_motion=m); g=c.new_page(); g.goto(U,wait_until="load"); g.wait_for_timeout(1500)
        z=g.evaluate("[...document.querySelectorAll('.etape')].map(e=>[getComputedStyle(e).zIndex,getComputedStyle(e).top])"); ok(f'ordinateur {m} : cartes {z}',[x[0] for x in z]==['1','2','3','4'])
        g.evaluate("scrollTo({top:document.querySelector('.etapes').getBoundingClientRect().bottom+scrollY-900,behavior:'instant'})"); g.wait_for_timeout(1300); r=g.evaluate("(()=>{const e=document.querySelectorAll('.etape')[3].querySelector('h3').getBoundingClientRect(),t=document.elementFromPoint(e.left+20,e.top+e.height/2);return t&&t.textContent.trim().slice(0,30)})()"); ok(f'  étape 4 au-dessus : {r}',r and r.startswith('Je reste')); g.screenshot(path=f'etape4-{m}.png')
        ok('  garanties hors du parcours clavier, ouvertes',g.evaluate("document.querySelector('#garanties summary').tabIndex===-1&&garanties.open")); c.close()
    # arrivée directe : le titre est bien sous le menu, jamais caché
    for W,H in ((390,844),(1440,900)):
        for m in ('no-preference','reduce'):
            for h in ('garanties','methode','offres','contact','demos','faq'):
                c=b.new_context(viewport={"width":W,"height":H},has_touch=W<800,is_mobile=W<800,reduced_motion=m); g=c.new_page(); g.goto(U+'#'+h,wait_until="load"); g.wait_for_timeout(1300)
                r=g.evaluate("h=>{const e=document.getElementById(h),t=e.querySelector('h2,h3'),n=document.getElementById('nav').getBoundingClientRect().bottom;return [Math.round(t.getBoundingClientRect().top-n),t.textContent.trim().slice(0,30)]}",h); ok(f'{W} {m} #{h} : titre à {r[0]} px sous le menu',0<=r[0]<330); c.close()
    b.close()
