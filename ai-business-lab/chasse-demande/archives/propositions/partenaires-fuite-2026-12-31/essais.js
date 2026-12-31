const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let mal=0;
await Promise.all([+process.argv[2]].map(async port=>{
 for(const [w,h] of [[320,568],[360,622],[360,640],[412,732],[390,844],[768,1024],[1024,768],[1440,900],[1920,1080],[844,390]])for(const red of ['no-preference','reduce'])for(const cs of ['light','dark']){
  const c=await b.newContext({viewport:{width:w,height:h},isMobile:w<900,hasTouch:w<900,reducedMotion:red,colorScheme:cs});const p=await c.newPage();const e=[];
  p.on('pageerror',x=>e.push(x.message));p.on('response',r=>r.status()>399&&e.push(r.status()+' '+r.url()));
  await p.goto(`http://127.0.0.1:${port}/recherche-fuite-partenaire.html`);await p.waitForTimeout(250);
  const o=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(o>0)e.push('debord '+o);
  const t=await p.evaluate(()=>{const s=document.querySelector('.trajet');return[s.offsetTop,s.offsetHeight-innerHeight]});
  for(const q of [.2,.3,.6,.9]){await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),t[0]+t[1]*q);await p.waitForTimeout(420);
   const m=await p.evaluate(()=>{if(!document.documentElement.classList.contains('vit'))return[];const v=document.querySelector('.temps>.la .vue'),d=document.querySelector('.temps>.la .dit'),r=v.getBoundingClientRect(),z=d.getBoundingClientRect(),l=[];
    if(v.scrollHeight>v.clientHeight+1)l.push('ecran deborde de '+(v.scrollHeight-v.clientHeight));if(r.bottom>innerHeight)l.push('tel sort bas '+Math.round(r.bottom-innerHeight));if(innerWidth<900&&z.bottom>r.top-6)l.push('texte sur tel '+Math.round(z.bottom-r.top));if(z.right>innerWidth)l.push('texte sort');if(+getComputedStyle(v).opacity<.9)l.push('invisible');
    for(const x of v.querySelectorAll('p,li,span'))if(x.scrollWidth>x.clientWidth+1&&getComputedStyle(x).display!=='inline')l.push('coupe '+x.className);return l});
   if(m.length)e.push(q+': '+[...new Set(m)].join(', '))}
  if(e.length){mal++;console.log(port,w+'x'+h,red,cs,e.join(' | '))}
  await c.close()}
 // sans JavaScript
 const c=await b.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});const p=await c.newPage();await p.goto(`http://127.0.0.1:${port}/recherche-fuite-partenaire.html`);await p.screenshot({path:`x-sansjs-${port}.png`,fullPage:true});await c.close();
}));console.log('cas en défaut',mal);await b.close()})()
