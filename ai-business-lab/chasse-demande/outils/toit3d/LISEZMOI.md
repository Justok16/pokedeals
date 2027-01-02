# Maison et toit en 3D (moteur maison de DIG16)

Créé le 02/01/2027 pour la visite du toit de couvreurs-charente.com. Aucun logiciel ni image extérieure : `rendu.cpp` est un petit
traceur de chemins écrit ici (ciel, soleil, matières calculées : tuile, pierre, zinc, mousse, bois, ardoise, acier, fibrociment).

- `maison.py <état> <sortie.bin>` : la maison charentaise (0 toit ancien, 1 sans tuiles de dessus, 2 sans tuiles, 3 sans voliges, 4 toit refait).
- `echant.py <matière> <sortie.bin>` : échantillons de couverture. `frise.py` : bord de toit répétable, pour un pied de page.
- `convertir.py <nom>` : léger débruitage, fond ramené à la couleur de la page, AVIF + WebP (`-m` = téléphone).
  Variables : `TOIT3D_RENDUS` (dossier des .ppm), `TOIT3D_IMAGES` (dossier de sortie).
- `bash tout.sh <dossier de travail>` : tout recalculer (environ 30 min, 4 cœurs). Pour un essai, baisser la taille et le nombre de passes.

Le principe à réutiliser pour un autre métier : **un seul point de vue**. Les gros plans sont des cadres (u0 v0 u1 v1) de la même image,
calculés en plus haute définition : ils se superposent au pixel près, la page peut donc « zoomer » sans vidéo et sans 3D en direct.
Le fond de la scène a exactement la couleur de fond de la page (#DDE8EA après compression ; #DDE8EC dans le calcul).

Règle : ces images sont toujours présentées comme imaginaires, jamais comme un chantier réel ni comme celui d'un client.
