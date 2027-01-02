// node v.js <racine> <page> <sortie> <largeur> <hauteur> <reduit 0/1> <nb vues> [debut] [fin]  : vues successives pendant le défilement
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [,,R,P,O,W,H,RD,N,D='0',F='1']=process.argv;
const T={'.html':'text/html; charset=utf-8','.css':'text/css','.svg':'image/svg+xml','.jpg':'image/jpeg','.mp4':'video/mp4','.js':'text/javascript','.avif':'image/avif','.webp':'image/webp','.woff2':'font/woff2','.png':'image/png'};
const s=http.createServer((q,r)=>{let u=decodeURIComponent(q.url.split('?')[0]);let f=path.join(R,u==='/'?'index.html':u);if(!path.extname(f))f+='.html';fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':T[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,async()=>{
const b=await chromium.launch();const c=await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:1,hasTouch:+W<900,isMobile:+W<900,reducedMotion:+RD?'reduce':'no-preference'});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()==='error'&&er.push(m.text()));
await p.goto('http://localhost:'+s.address().port+P,{waitUntil:'networkidle'});await p.waitForTimeout(800);
const h=await p.evaluate(()=>{const v=document.querySelector('.visite');return [document.documentElement.scrollHeight,v?v.offsetHeight+v.offsetTop:0,document.documentElement.scrollWidth]});
console.log('hauteur',h.join(' '),'erreurs',er.length,er.slice(0,3).join(' | '));
const max=(h[1]||h[0])-H;for(let i=0;i<N;i++){const y=max*(+D+(+F-+D)*i/Math.max(1,N-1));await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await p.waitForTimeout(+RD?250:350);await p.screenshot({path:`${O}-${String(i).padStart(2,'0')}.png`})}
await b.close();s.close()});
