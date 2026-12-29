# Charte graphique DIG16 (08/10/2026)

Demande de l'utilisateur : « ça fait cheap… je veux que ça fasse premium, haute qualité » (couleurs et polices).
S'applique au site dig16.fr (toutes les pages) et à la vidéo de présentation. Les démos clients gardent leur propre identité.

## Couleurs (un seul accent)

| Rôle | Valeur |
|---|---|
| Fond principal (encre chaude) | `#0f0e0c` |
| Surfaces sombres | `#181613` (cartes : dégradé `#1b1915` → `#151310`) |
| Texte sur fond sombre (ivoire) | `#efe9df` ; texte secondaire `#a8a093` |
| Sections claires (ivoire) | `#f3eee5` ; cartes `#fbf8f2` ; texte `#1a1814` ; secondaire `#655e54` |
| **Accent laiton** (boutons, chiffres, filets) | `#c8a46e` ; survol `#d9bb8a` ; texte posé dessus `#14110d` |
| Accent sur fond clair (texte, icônes) | `#7a5a2c` (contraste suffisant sur ivoire) |

Interdits : dégradés orange-violet, bleu nuit, deuxième couleur d'accent.

## Typographies (Google Fonts, gratuites)

- Titres : **Instrument Serif** (poids 400, italique pour l'emphase), interlettrage serré.
- Texte : **Geist** (300 à 600).
- Petites étiquettes : **Geist Mono**, capitales, interlettrage large.

## Détails

- Logo : monogramme « D » en Instrument Serif, laiton, dans un carré filet laiton ; « DIG16 » en Geist 600 espacé.
- Boutons en pilule ; principal laiton sur texte encre ; secondaire filet ivoire translucide.
- Grain très léger sur toute la page (bruit SVG, opacité 5 %).
- Icône d'onglet : monogramme laiton sur encre.

## Documents imprimés, édition 2 (29/12/2026, « interface ultra premium de niveau international »)

- **Une seule source de style** : `supports/charte/dig16.css` (jamais recopiée dans un document) et le motif
  `supports/charte/empreinte.svg` (l'empreinte de pouce gravée, coupée par le bord de page). Polices du site, hébergées ici.
- Parti pris : une seule chose spectaculaire (l'empreinte sur le bandeau noir plein bord), tout le reste calme : filets fins,
  prix en Instrument Serif, titres dans la marge, numéros de page. Pas de cadre arrondi, de pastille, de capitales espacées.
- **Une seule commande** : `python3 outils/marque/regenerer_supports.py` refait les 13 PDF en quelques secondes et les
  contrôle (sources plus récentes que le PDF, nombre de pages, prix comparés à dig16.fr, mentions périmées). Le mode
  `--verifier` tourne chaque jour dans `outils/controle_global.py`.
- Plaquette à remettre : `outils/plaquette.py` (4 pages) ; elle s'arrête si un prix ou une garantie ne se lit plus sur le site.
- Version avec les vraies coordonnées : `DIG16_IDENTITE=… DIG16_SORTIE=… python3 outils/plaquette.py` (fichier privé).
- Modèles de signature en ligne : refaits le 29/12 dans la même charte (`outils/modeles_docuseal.py --public`, fiche `72` § 6).
- **Carnet de visite pour téléphone** : `outils/carnet_visite.py` (données privées hors du dépôt) : un écran par étape, barre de
  navigation en bas, boutons Itinéraire et Appeler.
- **Visuels des réseaux** : `outils/marque/visuels_edition2.py <fichier.json>` (1080 × 1350) ; il relit les chiffres dans la page
  source et s'arrête s'ils n'y sont plus. Remplace les anciens fonds dégradés avec étiquettes en capitales.
- **Image de signature des mails** : `outils/marque/signature_email.py --image` (privée ; à utiliser après l'accord de l'utilisateur).
- À part : le flyer A5 validé (`outils/marque/flyer.py`).
