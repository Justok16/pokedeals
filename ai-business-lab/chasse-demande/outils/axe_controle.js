// Contrôle d'accessibilité WCAG 2.0/2.1/2.2 A et AA avec axe-core (MPL-2.0), installé le 09/12 (« oui axe »).
// Usage : AXE_JS=<chemin de axe.min.js> node outils/axe_controle.js <adresse> [adresse…]  (téléphone 390 px et PC 1280 px)
// Installation : npm install --ignore-scripts axe-core@4 dans un dossier de travail, puis AXE_JS=<dossier>/node_modules/axe-core/axe.min.js
const {chromium}=require('playwright');const fs=require('fs');
const axe=fs.readFileSync(process.env.AXE_JS || require.resolve('axe-core/axe.min.js'),'utf8');
(async()=>{const b=await chromium.launch();const out={};
for(const u of process.argv.slice(2)){for(const w of [390,1280]){
 const p=await b.newPage({viewport:{width:w,height:900}});await p.goto(u,{waitUntil:'networkidle'});
 await p.addScriptTag({content:axe});
 const r=await p.evaluate(async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}}));
 out[u+' @'+w]=r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,aide:v.help,ex:v.nodes.slice(0,2).map(n=>n.target.join(' '))}));
 await p.close();}}
console.log(JSON.stringify(out,null,1));await b.close();})();
