#!/usr/bin/env python3
"""Génère les visuels 1080x1350 des publications de décembre (charte DIG16)."""
import json, os

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, "html")
os.makedirs(OUT, exist_ok=True)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'Geist',sans-serif;position:relative;padding:96px 92px 0}
body.sombre{background:radial-gradient(900px 700px at 85% 8%,#3a2f22 0%,rgba(58,47,34,0) 70%),radial-gradient(700px 600px at 0% 100%,#2a2219 0%,rgba(42,34,25,0) 70%),#0f0e0c;color:#efe9df}
body.clair{background:radial-gradient(900px 700px at 90% 0%,#f7efe0 0%,rgba(247,239,224,0) 70%),#efe9df;color:#1a1814}
.logo{width:96px;height:96px;border:2px solid #c8a46e;border-radius:22px;display:flex;align-items:center;justify-content:center;font-family:'Instrument Serif',serif;color:#c8a46e;font-size:64px;line-height:1}
.logo i{font-size:30px;margin-left:2px;margin-top:26px}
.clair .logo{color:#7a5a2c;border-color:#7a5a2c}
.kicker{font-family:'Geist Mono',monospace;letter-spacing:.22em;font-size:25px;text-transform:uppercase;color:#c8a46e;margin:58px 0 26px}
.clair .kicker{color:#7a5a2c}
h1{font-family:'Instrument Serif',serif;font-weight:400;font-size:104px;line-height:1.02;letter-spacing:-.01em}
h1 em{color:#d9bb8a}
.clair h1 em{color:#7a5a2c}
h1.moyen{font-size:84px}
.sous{font-size:36px;line-height:1.38;margin-top:40px;color:#cfc6b8;max-width:880px}
.clair .sous{color:#3b362e}
ul{list-style:none;margin-top:44px}
li{font-size:34px;line-height:1.32;padding:22px 0 22px 64px;position:relative;border-top:1px solid rgba(200,164,110,.28)}
.clair li{border-top-color:rgba(122,90,44,.25)}
li:last-child{border-bottom:1px solid rgba(200,164,110,.28)}
.clair li:last-child{border-bottom-color:rgba(122,90,44,.25)}
li .n{position:absolute;left:0;top:20px;font-family:'Instrument Serif',serif;font-size:46px;color:#c8a46e;line-height:1}
.clair li .n{color:#7a5a2c}
li b{font-weight:600;color:#fff}
.clair li b{color:#0f0e0c}
li small{display:block;font-size:27px;color:#a8a093;margin-top:4px}
.clair li small{color:#5e574c}
.dom{font-family:'Geist Mono',monospace;font-size:28px;color:#d9bb8a;white-space:nowrap}
.clair .dom{color:#7a5a2c}
.groupe{margin-top:30px}
.groupe h3{font-family:'Geist Mono',monospace;font-weight:500;font-size:23px;letter-spacing:.18em;text-transform:uppercase;color:#a8a093;margin-bottom:8px}
.clair .groupe h3{color:#5e574c}
.groupe p{font-family:'Geist Mono',monospace;font-size:30px;line-height:1.45;color:#efe9df}
.clair .groupe p{color:#1a1814}
.note{position:absolute;left:92px;right:92px;bottom:150px;font-size:26px;line-height:1.4;color:#a8a093}
.clair .note{color:#5e574c}
.pied{position:absolute;left:92px;right:92px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-family:'Geist Mono',monospace;font-size:24px;letter-spacing:.08em;color:#a8a093}
.clair .pied{color:#5e574c}
.pied .suite{color:#c8a46e}
.clair .pied .suite{color:#7a5a2c}
.cartes{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:48px}
.carte{border:1px solid rgba(200,164,110,.4);border-radius:22px;padding:30px 30px 28px;background:rgba(255,255,255,.03)}
.carte .gros{font-family:'Instrument Serif',serif;font-size:76px;line-height:1;color:#d9bb8a}
.carte .txt{font-size:28px;line-height:1.3;margin-top:12px;color:#efe9df}
.alerte{margin-top:36px;border-left:6px solid #b4462f;background:rgba(180,70,47,.08);padding:26px 30px;font-size:31px;line-height:1.38;border-radius:0 16px 16px 0}
.alerte b{color:#8f2f1c}
"""

def page(classe, corps, num, total, pied_gauche="DIG16"):
    suite = "Faites défiler →" if num < total else ""
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{classe}">{corps}
<div class="pied"><span>{pied_gauche}</span><span class="suite">{suite}</span><span>{num}/{total}</span></div>
</body></html>"""

LOGO = '<div class="logo">D<i>16</i></div>'

def L(items):
    out = "<ul>"
    for i, (t, s) in enumerate(items, 1):
        out += f'<li><span class="n">{i}</span>{t}' + (f"<small>{s}</small>" if s else "") + "</li>"
    return out + "</ul>"

def LP(items):  # liste à puces dorées (sans numéro)
    out = "<ul>"
    for t, s in items:
        out += f'<li><span class="n">✦</span>{t}' + (f"<small>{s}</small>" if s else "") + "</li>"
    return out + "</ul>"

V = {}

# ---------- P1 : 6 décembre — DIG16 en clair ----------
V["p1"] = [
 ("sombre", LOGO + '<div class="kicker">DIG16 · Ruffec, Charente</div><h1>Ce que je fais,<br><em>en clair.</em></h1>'
  '<p class="sous">Je construis des sites internet. Voici tout ce que j\'ai lancé, et ce que chacun peut vous apporter.</p>'),
 ("sombre", '<div class="kicker">1 · Vous êtes artisan ou commerçant</div><h1 class="moyen">Votre site internet,<br><em>clé en main.</em></h1>'
  + LP([("<b>0 € de création</b>, puis dès 49 € par mois", "Hébergement, modifications et suivi compris."),
        ("Je rédige les textes <b>avec vous</b>", None),
        ("Pensé pour le <b>téléphone</b>, là où vos clients vous cherchent", None),
        ("Votre <b>nom de domaine reste à vous</b>", None)])
  + '<p class="note"><span class="dom">dig16.fr</span> · votre page d\'accueil refaite gratuitement, pour voir avant de décider.</p>'),
 ("sombre", '<div class="kicker">2 · Pour tout le monde</div><h1 class="moyen">Des outils <em>gratuits,</em><br>sans inscription.</h1>'
  + LP([('<span class="dom">syllabeo.com</span>', "Compter les syllabes, trouver une rime, écrire un haïku, calculer un pourcentage ou la TVA."),
        ('<span class="dom">feriado.app</span>', "Jours fériés, ponts et vacances scolaires 2026, 2027 et 2028. À ajouter à votre agenda."),
        ('<span class="dom">matcalcs.com</span>', "Calculateurs de béton, peinture, gravier… En anglais, pour les bricoleurs américains.")])),
 ("sombre", '<div class="kicker">3 · Besoin d\'un artisan ?</div><h1 class="moyen">Un service gratuit<br>de <em>mise en relation.</em></h1>'
  '<div class="groupe"><h3>Toiture</h3><p>couvreurs-charente.com</p></div>'
  '<div class="groupe"><h3>Plomberie</h3><p>angouleme-plombier.com<br>la-rochelle-plombier.com<br>poitiers-plombier.com<br>limoges-plombier.com</p></div>'
  '<div class="groupe"><h3>Recherche de fuite</h3><p>recherche-fuite-la-rochelle.com<br>recherche-fuite-poitiers.com</p></div>'
  '<div class="groupe"><h3>Électricité</h3><p>la-rochelle-electricien.com</p></div>'
  '<p class="note">Vous décrivez votre besoin, DIG16 vous rappelle et cherche un professionnel disponible. Ces sites ne sont pas des entreprises de travaux.</p>'),
 ("sombre", '<div class="kicker">4 · Vous êtes artisan ?</div><h1>Recevez des<br><em>demandes de clients.</em></h1>'
  + LP([("<b>3 demandes offertes</b>, pour essayer", None),
        ("Puis <b>20 € par demande</b> qualifiée", "Numéro vérifié, bon métier, dans votre secteur."),
        ("<b>Un seul professionnel</b> par ville", None),
        ("Sans abonnement, <b>sans engagement</b>", None)])
  + '<p class="note">Page « Vous êtes … ? » sur chaque site, ou <span class="dom">dig16.fr</span></p>'),
]

# ---------- P2 : 13 décembre — offre aux artisans ----------
V["p2"] = [
 ("sombre", LOGO + '<div class="kicker">Artisans · 16 · 17 · 86 · 87</div><h1>Des clients<br>vous cherchent.<br><em>On vous les envoie ?</em></h1>'
  '<p class="sous">Couvreurs, plombiers, électriciens, recherche de fuite : DIG16 cherche un professionnel par ville.</p>'),
 ("sombre", '<div class="kicker">Comment ça marche</div><h1 class="moyen">Simple,<br><em>en 3 étapes.</em></h1>'
  + L([("Un particulier décrit son besoin sur l'un de nos sites.", None),
       ("DIG16 le rappelle.", "Numéro vérifié, besoin précisé, accord pour être recontacté."),
       ("Vous recevez son nom et son numéro.", "Vous le rappelez, vous faites votre devis. Le client est à vous.")])),
 ("sombre", '<div class="kicker">L\'offre</div><h1 class="moyen">Une seule offre,<br><em>sans piège.</em></h1>'
  '<div class="cartes">'
  '<div class="carte"><div class="gros">3</div><div class="txt">demandes offertes, pour essayer</div></div>'
  '<div class="carte"><div class="gros">20 €</div><div class="txt">par demande qualifiée, ensuite</div></div>'
  '<div class="carte"><div class="gros">1</div><div class="txt">seul professionnel par ville</div></div>'
  '<div class="carte"><div class="gros">0 %</div><div class="txt">de commission sur vos travaux</div></div>'
  '</div><p class="sous" style="font-size:31px">Sans abonnement, sans engagement. Les sites viennent d\'ouvrir : vous jugez sur pièces, avec les demandes offertes.</p>'),
 ("sombre", '<div class="kicker">Les places libres</div><h1 class="moyen">Aujourd\'hui,<br><em>tout est libre.</em></h1>'
  '<div class="groupe"><h3>Couvreur</h3><p>Charente</p></div>'
  '<div class="groupe"><h3>Plombier</h3><p>Angoulême · La Rochelle · Poitiers · Limoges</p></div>'
  '<div class="groupe"><h3>Recherche de fuite</h3><p>La Rochelle · Poitiers</p></div>'
  '<div class="groupe"><h3>Électricien</h3><p>La Rochelle</p></div>'
  '<p class="note">Premier arrivé, premier servi. Appelez le <span class="dom">06 87 91 02 14</span> ou écrivez via <span class="dom">dig16.fr</span></p>'),
]

# ---------- P3 : 16 décembre — gel et fuites ----------
V["p3"] = [
 ("clair", LOGO + '<div class="kicker">Grand froid</div><h1>Canalisations :<br><em>4 gestes</em><br>avant le gel.</h1>'
  '<p class="sous">Un tuyau qui gèle peut éclater. Et la fuite se voit souvent au dégel. Voici comment l\'éviter.</p>'),
 ("clair", '<div class="kicker">Les bons gestes</div><h1 class="moyen">Avant que<br><em>ça gèle.</em></h1>'
  + L([("Isolez le compteur et les tuyaux exposés", "Garage, cave, vide sanitaire : avec un isolant adapté, pas avec un chiffon humide."),
       ("Pièce inoccupée : gardez le chauffage en hors-gel", None),
       ("Robinet extérieur : coupez et videz", "Fermez la vanne à l'intérieur, puis ouvrez le robinet dehors pour le vider."),
       ("Absent plusieurs jours ?", "Coupez l'eau au robinet d'arrêt avant de partir.")])),
 ("clair", '<div class="kicker">Une fuite cachée ?</div><h1 class="moyen">Le test<br><em>du compteur.</em></h1>'
  + L([("Le soir, notez le chiffre du compteur.", None),
       ("N'utilisez pas d'eau de la nuit.", None),
       ("Le matin, relisez-le. S'il a bougé, une fuite est possible.", None)])
  + '<p class="note">Autour de La Rochelle et de Poitiers :<br><span class="dom">recherche-fuite-la-rochelle.com</span><br><span class="dom">recherche-fuite-poitiers.com</span><br>Mise en relation gratuite éditée par DIG16. Ces sites ne sont pas des entreprises de recherche de fuite.</p>'),
]

# ---------- P4 : 19 décembre — chauffe-eau ----------
V["p4"] = [
 ("clair", LOGO + '<div class="kicker">Pendant les fêtes</div><h1>Plus d\'eau chaude ?<br><em>3 vérifications</em><br>sans danger.</h1>'
  '<p class="sous">Pour un chauffe-eau électrique (ballon). Avant d\'appeler un pro, regardez ceci.</p>'),
 ("clair", '<div class="kicker">À vérifier</div><h1 class="moyen">Souvent,<br><em>c\'est tout simple.</em></h1>'
  + L([("Au tableau électrique : le disjoncteur du chauffe-eau est-il levé ?", None),
       ("Le contacteur heures creuses", "Sur « Auto », le ballon chauffe la nuit. Pour tester, passez sur « I » (marche forcée), puis remettez sur « Auto »."),
       ("Quelques gouttes sous le ballon pendant la chauffe ?", "C'est normal (groupe de sécurité). Un filet d'eau continu : appelez un plombier.")])),
 ("clair", '<div class="kicker">À ne pas faire</div><h1 class="moyen">La sécurité<br><em>d\'abord.</em></h1>'
  '<div class="alerte">N\'ouvrez <b>jamais</b> le capot du chauffe-eau : il y a du 230&nbsp;volts.</div>'
  '<div class="alerte">Odeur de gaz ? Sortez, n\'allumez rien, et appelez <b>Urgence Sécurité Gaz : 0 800 47 33 33</b> (gratuit, 24 h/24).</div>'
  '<p class="note">Besoin d\'un pro :<br><span class="dom">angouleme-plombier.com</span> · <span class="dom">poitiers-plombier.com</span><br><span class="dom">la-rochelle-plombier.com</span> · <span class="dom">limoges-plombier.com</span><br><span class="dom">la-rochelle-electricien.com</span><br>Mise en relation gratuite éditée par DIG16, pas une entreprise de travaux.</p>'),
]

# ---------- P5 : 20 décembre — vacances ----------
V["p5"] = [
 ("clair", LOGO + '<div class="kicker">Vacances de Noël</div><h1>Bonnes vacances !<br><em>Reprise le lundi<br>4 janvier.</em></h1>'
  '<p class="sous">Mêmes dates pour toutes les zones. Et pour la suite de l\'année, tout est prêt.</p>'),
 ("clair", '<div class="kicker">Vacances d\'hiver 2027</div><h1 class="moyen">Et après ?<br><em>Notez les dates.</em></h1>'
  + LP([("<b>Zone A</b> : du samedi 13 février au lundi 1er mars", "Dont la Charente, la Charente-Maritime, la Vienne et la Haute-Vienne."),
        ("<b>Zone B</b> : du samedi 20 février au lundi 8 mars", None),
        ("<b>Zone C</b> : du samedi 6 au lundi 22 février", None)])
  + '<p class="note">Toutes les vacances, les ponts et les jours fériés 2026-2028 : <span class="dom">feriado.app</span><br>Gratuit, sans inscription. À ajouter à votre agenda en un clic. Site édité par DIG16.</p>'),
]

for cle, slides in V.items():
    for i, (classe, corps) in enumerate(slides, 1):
        with open(os.path.join(OUT, f"{cle}-{i}.html"), "w") as f:
            for a, b in ((" :", " :"), (" ?", " ?"), (" !", " !"), ("« ", "« "), (" »", " »")):
                corps = corps.replace(a, b)
            f.write(page(classe, corps, i, len(slides)))
print(json.dumps({k: len(v) for k, v in V.items()}))
