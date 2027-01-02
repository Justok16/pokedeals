// Film du défilement au téléphone : node film.js <racine> <sortie> <part> <parts>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const [,,R,S,I,N]=process.argv,M={'.html':'text/html; charset=utf-8','.js':'text/javascript','.webp':'image/webp','.avif':'image/avif','.woff2':'font/woff2','.png':'image/png'};
const srv=http.createServer((q,r)=>{let p=q.url.split('?')[0];if(p=='/')p='/index.html';let f=path.join(R,p);if(!fs.existsSync(f))f+='.html';if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':M[path.extname(f)]||'text/plain'});r.end(fs.readFileSync(f))});
srv.listen(0,async()=>{const b=await chromium.launch(),c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true}),p=await c.newPage();await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForTimeout(500);
 const A=await p.evaluate(()=>{const H=innerHeight,l=[...document.querySelectorAll('.haltes>li')].slice(1).map(e=>{const r=e.firstElementChild.getBoundingClientRect();return Math.round(r.top+scrollY-(H-Math.min(r.height,H*.7)-40))});const d=document.querySelector('.formulaire,#demande-titre,form');return [0,...l,Math.round(d.getBoundingClientRect().top+scrollY-30)]});
 const F=[];const lisse=t=>t*t*(3-2*t);A.forEach((y,i)=>{if(i){const a=A[i-1],n=22;for(let k=1;k<=n;k++)F.push(Math.round(a+(y-a)*lisse(k/n)))}for(let k=0;k<(i?13:20);k++)F.push(y)});
 await p.evaluate(()=>scrollTo(0,300));await p.waitForTimeout(600);
 const d=Math.floor(F.length*I/N),f=Math.floor(F.length*(+I+1)/N);await p.evaluate(y=>scrollTo(0,y),F[Math.max(0,d-1)]);await p.waitForTimeout(600);
 for(let i=d;i<f;i++){await p.evaluate(y=>scrollTo(0,y),F[i]);await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));await p.screenshot({path:`${S}/f/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90})}
 console.log(I,F.length);await b.close();srv.close()});
