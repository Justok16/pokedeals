#!/usr/bin/env python3
"""Fabrique la page d'étude avec la scène « cent lumières » et le bloc presse.
Usage : construire.py <page d'origine> <dossier de sortie> [AAAA-MM-JJ : date de mise à jour, aujourd'hui par défaut]"""
import datetime, re, shutil, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
src, sortie = Path(sys.argv[1]), Path(sys.argv[2])
jour = datetime.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else datetime.date.today()
t = src.read_text(encoding='utf-8')
if 'id="lumieres"' in t: sys.exit('page déjà transformée')

def un(t, a, b):
    if t.count(a) != 1: sys.exit(f'repère absent ou multiple ({t.count(a)}) : {a[:70]}')
    return t.replace(a, b)

options = re.search(r'<select id="dep">(.*?)</select>', t, re.S)[1]
SCENE = f'''<section class="nuit lumieres" aria-labelledby="lu-titre"><div class="cadre scene"><div class="t">
<h2 id="lu-titre"><span id="lu-ou">En France,</span> <span class="nb" id="lu-nb">57</span> professionnels RGE sur <span class="nb" id="lu-sur">100</span> n’indiquent aucun site à eux</h2>
<p class="detail" id="lu-detail">33&nbsp;665 établissements sur 58&nbsp;730, soit 57,3&nbsp;%.</p>
<p class="legende2"><span><i class="a"></i>un site à soi</span><span><i class="b"></i>aucun site indiqué</span></p>
<p class="place">Dans l’annuaire officiel. Un point vaut <span id="lu-place">1&nbsp;% des professionnels</span>, placé au hasard.</p>
</div><div class="g"><div class="choix"><label for="dep2">Voir votre département</label><select id="dep2">{options}</select></div>
<div class="gestes"><button type="button" id="lu-image">Enregistrer l’image</button><button type="button" id="lu-partage" hidden>Partager</button></div>
<p class="dit" id="lu-dit" role="status"></p>
</div><svg id="lumieres" role="img" aria-label="En France : sur cent points, 43 sont allumés." viewBox="0 0 1000 1000"></svg></div></section>
'''
t = un(t, '<div class="feuille"><div class="cadre grille">', SCENE + '<div class="feuille"><div class="cadre grille">')

PRESSE = '''<h2 id="presse">Journalistes, organismes&nbsp;: reprenez la carte</h2>
<p>La carte, les chiffres et l’image de chaque département sont libres de reprise, y compris dans un journal imprimé, avec la mention «&nbsp;Étude DIG16, décembre 2026, d’après les données ouvertes de l’ADEME&nbsp;».</p>
<div class="presse-dl"><a href="/etude-sites-artisans-rge-france/carte-rge-france.png" download>La carte de France<span>PNG, 3000 pixels</span></a>
<a href="/etude-sites-artisans-rge-france/carte-rge-france.pdf" download>La carte pour l’impression<span>PDF vectoriel</span></a>
<a href="/etude-sites-artisans-rge-france/donnees-departements.csv" download>Les chiffres par département<span>CSV</span></a>
<a href="#lu-titre">L’image de votre département<span>plus haut</span></a></div>
<p>Une question, un chiffre à vérifier&nbsp;? <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. Fond de carte&nbsp;: IGN, Admin Express (Licence Ouverte).</p>

'''
t = un(t, '<h2 id="questions">', PRESSE + '<h2 id="questions">')
t = un(t, '<li><a href="#questions">Questions fréquentes</a></li>', '<li><a href="#presse">Reprendre la carte</a></li>\n<li><a href="#questions">Questions fréquentes</a></li>')

# Précisions attendues par un journaliste : qui est compté, et pourquoi d'autres études donnent plus de sites
AFNIC = '''<h2 id="afnic">Beaucoup d’artisans ont un site. L’annuaire ne le montre pas toujours</h2>
<p>Dans une étude de l’<a href="https://www.afnic.fr/observatoire-ressources/actualites/les-professionnels-du-btp-font-preuve-dune-grande-maturite-quant-a-leur-presence-en-ligne/" rel="noopener">Afnic</a> publiée le 6 mars 2025, 79&nbsp;% des 1&nbsp;001 TPE et PME du BTP interrogées ont un site. Les deux chiffres ne mesurent pas la même chose&nbsp;: l’Afnic interroge des entreprises de tout le BTP, nous regardons ce que les professionnels RGE indiquent dans l’annuaire officiel. Une partie de l’écart vient sans doute de sites qui existent, mais que personne n’a déclarés. C’est souvent une seule ligne à compléter.</p>

'''
t = un(t, '<h2 id="verifier">', AFNIC + '<h2 id="verifier">')
t = un(t, 'La liste comprend aussi des bureaux d’études, des architectes et des agences de grands groupes.',
       'La liste comprend aussi des bureaux d’études, 4&nbsp;558 architectes et des agences de grands groupes. Les architectes ne gonflent pas le résultat&nbsp;: sans eux, la part monte à 58,3&nbsp;% (31&nbsp;602 établissements sur 54&nbsp;172).')
t = un(t, '<p><b>Limites&nbsp;:</b>', '<p><b>Notre intérêt&nbsp;:</b> DIG16 crée des sites internet pour les artisans. Les données et la méthode sont publiques pour que chacun puisse vérifier.</p>\n<p><b>Limites&nbsp;:</b>')
t = un(t, 'Nous avons analysé l’annuaire entier, département par département.', 'Nous avons analysé la liste entière publiée par l’ADEME, département par département.')
t = un(t, 'l’étude décrit ce que voit un client dans l’annuaire officiel, pas la réalité de chaque entreprise.', 'l’étude lit la liste officielle publiée par l’ADEME, pas la réalité de chaque entreprise. Sa présentation peut être différente sur le site France Rénov’.')
t = un(t, ' Certaines ont un site qu’elles n’ont pas déclaré', ' Certaines entreprises ont un site qu’elles n’ont pas déclaré')
t = un(t, 'Ce n’est pas le site de l’artisan.', 'Ce n’est pas le site de l’artisan. L’entreprise peut y ajouter un lien vers son site&nbsp;: nous n’avons pas compté combien l’ont fait.')
t = un(t, '<h3>Là où les sites manquent le plus</h3>', '<h3>Là où l’annuaire montre le moins de sites</h3>')
t = un(t, '<h3>Là où ils manquent le moins</h3>', '<h3>Là où il en montre le plus</h3>')
t = un(t, '<li><span>Haute-Corse</span><i style="width:69.7%"></i><b>69,7&nbsp;%</b></li></ol>', '<li><span>Orne</span><i style="width:69.7%"></i><b>69,7&nbsp;%</b></li></ol>')  # 69,737 % contre 69,697 % en Haute-Corse
t = un(t, '>svg-maps</a> (CC BY 4.0), tracé simplifié.', '>svg-maps</a>, Victor Cazanave (<a href="https://creativecommons.org/licenses/by/4.0/deed.fr" rel="noopener">CC BY 4.0</a>), tracé simplifié, aussi pour l’image de partage.')
# Date de mise à jour
MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
t = un(t, 'Mis à jour le 29 décembre 2026.', f'Mis à jour le {"1er" if jour.day == 1 else jour.day} {MOIS[jour.month - 1]} {jour.year}.')
t = un(t, '"dateModified": "2026-12-29"', f'"dateModified": "{jour}"')
t = un(t, 'article:modified_time" content="2026-12-29"', f'article:modified_time" content="{jour}"')
m = re.search(r'<script>\(function\(\)\{var D=(\{.*?\});var s=document\.getElementById.*?</script>', t, re.S)
if not m: sys.exit('données introuvables')
t = t.replace(m[0], f'<script>window.ETUDE_RGE={m[1]}</script>\n<script src="/etude-sites-artisans-rge-france/etude.js?v=20270101" defer></script>')
t = un(t, '<link rel="stylesheet" href="/moteur/guide.css?v=20261229">', '<link rel="stylesheet" href="/moteur/guide.css?v=20261229">\n<link rel="stylesheet" href="/etude-sites-artisans-rge-france/etude.css?v=20270101">')
sortie.mkdir(parents=True, exist_ok=True)
(sortie / 'index.html').write_text(t, encoding='utf-8')
for f in ('etude.js', 'etude.css'): shutil.copy(ICI / f, sortie / f)
shutil.copytree(ICI / 'contours', sortie / 'contours', dirs_exist_ok=True)
print('ok', len(t))
