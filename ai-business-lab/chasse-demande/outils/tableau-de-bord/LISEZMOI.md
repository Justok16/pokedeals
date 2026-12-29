# Tableau de bord DIG16 (page privée « Statistiques DIG16 »)

`page.html` est la copie de la page enregistrée dans l'artifact (document `files/index.html`, champ `text`). Refaite le 29/12/2026 :
une phrase qui dit la semaine, les 3 objectifs à 90 jours, 4 mesures sur les semaines passées, le relevé, le tableau complet.

- Les chiffres viennent du jeu `semaines` (une ligne par semaine), mis à jour par le rappel du lundi. Depuis le 29/12, chaque ligne
  porte aussi `clients`, `mails_envoyes`, `mails_programmes`, `reponses_interessees` (cumul depuis le 11/12, voir `objectifs-90-jours.md`).
- Le champ `note` s'affiche tel quel : l'écrire en français simple, sans code.
- Ne montrer que ce qui est mesuré : un réseau arrêté ou non transmis n'a pas de case vide.
- Changer une cible ou une date : la constante `CIBLES` et le titre de la section « Objectifs ».
