import json,sys
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:4731'; ko=0
def ok(n,v,x=''):
    global ko; ko+=not v; print('OK ' if v else 'ALERTE',n,x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for nom,w,h,mob,calme in [('tel',390,844,1,0),('petit',320,568,1,1),('pc',1440,900,0,0)]:
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=bool(mob),has_touch=bool(mob),reduced_motion='reduce' if calme else 'no-preference'); pg=c.new_page(); env=[]; mode={'v':'ok'}; err=[]
        pg.on('pageerror',lambda e:err.append(str(e)))
        def api(r):
            env.append(json.loads(r.request.post_data)); r.abort() if mode['v']=='panne' else r.fulfill(status=200,body='{"success":"true"}',headers={'content-type':'application/json'})
        pg.route('**/api/contact',api); pg.goto(B+'/#contact'); pg.wait_for_timeout(2300)
        clic=lambda:(pg.click('#form button[type=submit]'),pg.wait_for_timeout(1700))
        vis=lambda s:pg.evaluate("s=>{const e=document.querySelector(s),r=e.getBoundingClientRect(),x=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return r.height>0&&r.top>=60&&r.bottom<=innerHeight&&!!x&&(e.contains(x)||x.contains(e))}",s)
        clic(); ok(nom+' vide retenu',not env and pg.locator('.erreur').count()==4 and vis('[name=nom]')); pg.screenshot(path=f'{nom}-1-vide.png')
        for k,v in dict(nom='Paul Essai',entreprise='Couverture Essai',commune='Ruffec').items(): pg.fill(f'[name={k}]',v)
        pg.fill('[name=contact]','06 12 34 5'); clic(); ok(nom+' numéro court',not env and vis('#erreur-contact'),pg.locator('#erreur-contact').inner_text()); pg.screenshot(path=f'{nom}-2-erreur.png')
        clic(); ok(nom+' insister envoie',len(env)==1 and env[0]['contact']=='06 12 34 5')
        pg.click('#recu-corriger'); pg.wait_for_timeout(900); ok(nom+' corriger garde tout',pg.input_value('[name=nom]')=='Paul Essai' and vis('[name=contact]'))
        mode['v']='panne'; pg.fill('[name=contact]','06.12.34.56.78'); clic(); ok(nom+' correction reliée','06 12 34 5' in env[-1]['message'],env[-1]['message']); ok(nom+' panne visible',vis('#panne') and pg.input_value('[name=nom]')=='Paul Essai' and 'Paul' in pg.get_attribute('#panne-mail','href')); pg.screenshot(path=f'{nom}-3-panne.png')
        mode['v']='ok'; pg.evaluate("document.querySelector('#form button[type=submit]').click();document.querySelector('#form button[type=submit]').click()") ; pg.wait_for_timeout(1700); ok(nom+' double clic = un envoi',len(env)==3,str(len(env))); ok(nom+' confirmation visible',vis('#recu-titre') and vis('#recu-contact') and pg.locator('#panne').is_hidden(),pg.locator('.rappel').inner_text().replace('\n',' | ')); pg.screenshot(path=f'{nom}-4-recu.png')
        ok(nom+' débordement/erreurs',pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err,str(err))
        if nom=='tel':
            pg.click('#recu-corriger'); 
            for v,bon in [('0612345678',1),('+33 6 12 34 56 78',1),('+33 (0)6 12 34 56 78',1),('0033612345678',1),('+32 470 12 34 56',1),('paul@orange.fr',1),('06 12 34 56 78 ou paul@orange.fr',1),('Paul 05.45.12.34.56 le soir',1),('0545123456 / 0612345678',1),('06-12-34-56-78',1),('05/45/12/34/56',1),('paul@gmail',0),('612345678',0),('06 12 34 56 7',0),('06 12 34 56 789',0),('appelez moi',0),('06 12 34 56 78 9h-18h',1),('06 12 34 56 78 (18h)',1),('0612345678 0545123456',1),('06 12 34 56 78 - 05 45 12 34 56',1),('33612345678',1),('06,12,34,56,78',1),('06–12–34–56–78',1),('+33 6 12 34 56 7',0),('1234567890',0)]:
                pg.fill('[name=contact]',v); pg.focus('[name=nom]'); pg.wait_for_timeout(30); ok('format '+v,(pg.locator('#erreur-contact').count()==0)==bool(bon),pg.locator('#erreur-contact').inner_text() if pg.locator('#erreur-contact').count() else '')
        c.close()
    b.close()
print('ALERTES',ko)
