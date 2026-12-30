import sys,os,threading,http.server,re,itertools
from playwright.sync_api import sync_playwright
B=os.path.abspath('site');O=os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        r=super().translate_path(p.split('#')[0]); return r+'.html' if not os.path.exists(r) and os.path.exists(r+'.html') else r
ok=1
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    for i,(k,cas) in enumerate((('la-rochelle',[(('n-soir','1245,312'),('n-matin','1245,340')),(('n-soir','1245,340'),('n-matin','1245,312')),(('n-soir','100'),('n-matin','100')),(('n-soir','100,000'),('n-matin','100,001')),(('n-soir','1'),('n-matin','2'),('n-prix','2,3')),(('n-soir','100,000'),('n-matin','100,005'),('n-heures','7,5'))]),
      ('poitiers',[(('d-moy','90'),('d-fac','260')),(('d-moy','90'),('d-fac','170')),(('d-moy','90'),('d-fac','95')),(('d-moy','90'),('d-fac','180,3')),(('d-moy','90'),('d-fac','260'),('d-moy','x'))]))):
        d=B+'/recherche-fuite-'+k; s=http.server.ThreadingHTTPServer(('127.0.0.1',4781+i),lambda *a,d=d,**q:H(*a,directory=d,**q)); threading.Thread(target=s.serve_forever,daemon=True).start()
        u='http://127.0.0.1:%d/'%(4781+i)
        for w,m in itertools.product((320,360,390,768,1280),('light','dark')):
            c=b.new_context(viewport={'width':w,'height':844},color_scheme=m);p=c.new_page();e=[]
            p.on('console',lambda x:e.append(x.text) if x.type=='error' else None);p.on('pageerror',lambda x:e.append(str(x)));p.goto(u)
            o=p.evaluate("document.documentElement.scrollWidth-innerWidth")
            if o>0 or e: ok=0;print('ALERTE',k,w,m,o,e)
            c.close()
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);p=c.new_page();p.goto(u)
        for ca in cas:
            p.reload()
            for a,v in ca:p.fill('#'+a,v)
            print(k,ca,'=>',p.inner_text('.outil .resultat'),'|',(p.inner_text('.cadran').replace('\n',' ') if k!='poitiers' else p.evaluate("[...document.querySelectorAll('.rang b')].map(x=>x.style.width).join()")))
        n=p.locator('main [data-besoin], [data-besoin]').count()
        for j in range(n):
            l=p.locator('[data-besoin]').nth(j);v=l.get_attribute('data-besoin');l.click();
            if p.evaluate("(()=>{let s=document.getElementById('besoin');return s.options[s.selectedIndex].text})()")!=v: ok=0;print('ALERTE besoin',v)
        for h in p.evaluate("[...new Set([...document.querySelectorAll('a[href^=\"/\"]')].map(a=>a.getAttribute('href')))]"):
            if p.request.get(u.rstrip('/')+h).status!=200: ok=0;print('ALERTE lien',h)
        p.reload();ca=cas[0]
        for a,v in ca:p.fill('#'+a,v)
        p.wait_for_timeout(700);p.evaluate("document.activeElement.blur()")
        p.screenshot(path=O+'/tel-%s.png'%k,full_page=True)
        c=b.new_context(viewport={'width':1280,'height':800},device_scale_factor=1);p=c.new_page();p.goto(u)
        for a,v in ca:p.fill('#'+a,v)
        p.wait_for_timeout(700);p.screenshot(path=O+'/pc-%s.png'%k,full_page=True)
print('OK' if ok else 'A CORRIGER')
