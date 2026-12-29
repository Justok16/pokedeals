// Captures des démos montrées sur dig16.fr et dans la plaquette (29/12/2026).
// Elles se périment quand une démo change (le 29/12, l'image du paysagiste montrait encore une note d'avis retirée) :
//   (cd site-dig && python3 -m http.server 8123) &   puis   node outils/vitrines.js http://localhost:8123 <dossier de sortie>
// Un mardi à 10 h (atelier ouvert), « Votre commune » remplacé par Ruffec, bandeau de démonstration et barre d'appel masqués.
const { chromium } = require('playwright');
const [, , base, sortie] = process.argv;
const VUES = { tel: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, pc: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1.5 } };
(async () => {
  const b = await chromium.launch();
  await Promise.all(['paysagiste', 'garage'].flatMap((n) => Object.entries(VUES).map(async ([v, vue]) => {
    const p = await b.newPage({ ...vue, timezoneId: 'Europe/Paris', locale: 'fr-FR' });
    await p.clock.setFixedTime(new Date('2027-01-12T10:00:00+01:00'));
    await p.goto(`${base}/demos/${n}/`, { waitUntil: 'load' });
    await p.waitForTimeout(2500);
    await p.evaluate(() => {
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let x = w.nextNode(); x; x = w.nextNode()) {
        x.data = x.data.replace('dans votre commune et les communes voisines', 'à Ruffec et dans les communes voisines').replace(/Votre commune/g, 'Ruffec').replace(/à votre commune/g, 'à Ruffec');
      }
      for (const e of document.querySelectorAll('.demo-fictive,.appel,.basbar')) if (e.matches('.demo-fictive,.basbar') || getComputedStyle(e).position === 'fixed') e.style.setProperty('display', 'none', 'important');
    });
    // l'ouverture remplit l'écran : pas de titre suivant coupé en deux au bas de l'image
    await p.addStyleTag({ content: '.heros{min-height:100svh!important}' });
    await p.waitForTimeout(500);
    await p.screenshot({ path: `${sortie}/vitrine-${n}-${v}.png` });
    await p.close();
  })));
  await b.close();
})();
