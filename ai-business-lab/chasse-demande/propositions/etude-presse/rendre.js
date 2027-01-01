// Carte SVG -> PNG 3000 px et PDF vectoriel, avec les polices du site. Usage : node rendre.js <carte.svg> <carte.png> <dossier polices du site>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [svg, png, pol] = process.argv.slice(2), b64 = f => fs.readFileSync(path.join(pol, f)).toString('base64');
  const css = fs.readFileSync(path.join(pol, 'instrumentserif-geist-geistmono.css'), 'utf8').replace(/url\(([^)]+)\)/g, (m, u) => { const f = path.join(pol, path.basename(u.replace(/['"]/g, '').split('?')[0])); return fs.existsSync(f) ? `url(data:font/woff2;base64,${b64(path.basename(f))})` : m; });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1500, height: 1710 }, deviceScaleFactor: 2 });
  await p.setContent(`<style>${css} body{margin:0} svg{display:block}</style>${fs.readFileSync(svg, 'utf8')}`);
  await p.evaluate(() => Promise.all([document.fonts.load('400 88px "Instrument Serif"', 'é’'), document.fonts.load('400 25px Geist', 'é’'), document.fonts.load('600 25px Geist')]).then(() => document.fonts.ready));
  const trop = await p.evaluate(() => [...document.querySelectorAll('text')].filter(t => { const r = t.getBoundingClientRect(); return r.right > 1500 - 60 || r.left < 60; }).map(t => t.textContent));
  await p.screenshot({ path: png }); await p.pdf({ path: png.replace(/png$/, 'pdf'), width: '1500px', height: '1710px', printBackground: true, pageRanges: '1' }); console.log('textes trop larges :', JSON.stringify(trop)); await b.close();
})();
