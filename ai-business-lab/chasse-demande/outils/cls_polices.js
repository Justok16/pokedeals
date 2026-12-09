// Décalage de mise en page (CLS, seuil « bon » de Google : 0,1, web.dev/articles/vitals lu le 09/12/2026)
// quand les polices arrivent en retard (1,5 s : réseau lent). Polices de secours, largeurs « ch », exposants : tout saut est mesuré.
// Usage : servir le dossier du site (python3 -m http.server 8731), puis
//   node outils/cls_polices.js http://localhost:8731 / /page-2/        (largeurs téléphone par défaut)
//   L=768,1024,1280,1440 node outils/cls_polices.js http://localhost:8731 /   (tablette et ordinateur)
// Une ligne « ALERTE » = CLS > 0,1 : corriger avant publication (voir connaissances/standards-internationaux.md).
const { chromium, devices } = require('playwright');
const base = process.argv[2]; const chemins = process.argv.slice(3);
(async () => { const b = await chromium.launch(); let tot=0;
 for (const ch of chemins) for (const w of (process.env.L||'320,360,375,390,412,430').split(',').map(Number)) {
  const ctx = await b.newContext({ ...devices['Moto G4'], viewport:{width:w,height:w>700?800:Math.round(w*1.9)}, isMobile:w<700, deviceScaleFactor:w<700?3:1, reducedMotion:'reduce' }); const p = await ctx.newPage();
  await p.route(/\.woff2/, async r => { await new Promise(s=>setTimeout(s,1500)); await r.continue(); });
  await p.addInitScript(()=>{window.__c=0;window.__src=[];new PerformanceObserver(l=>{for(const e of l.getEntries()) if(!e.hadRecentInput){window.__c+=e.value; for(const s of e.sources) if(s.node) window.__src.push((s.node.nodeType===3?s.node.parentElement:s.node).className||(s.node.parentElement||{}).tagName)}}).observe({type:'layout-shift',buffered:true});});
  await p.goto(base+ch,{waitUntil:'load'}); await p.waitForTimeout(800);
  const r = await p.evaluate(()=>({c:window.__c, s:[...new Set(window.__src)].slice(0,5)})); tot+=r.c;
  console.log(ch, w, 'CLS', r.c.toFixed(3), r.c>0.1?'ALERTE':'', JSON.stringify(r.s)); await ctx.close(); }
 console.log('somme', tot.toFixed(3)); await b.close(); })();
