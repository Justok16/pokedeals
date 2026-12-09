# Standards internationaux : le niveau visé pour DIG16 et ses sites (créé le 09/12/2026)

Demande de l'utilisateur du 09/12 : « un niveau international dans les compétences ». Cette fiche liste les normes
reconnues hors de France que DIG16 applique (ou doit appliquer) à dig16.fr et à chaque site client, avec l'état réel
mesuré. Elle complète `effets-prestige.md` (design), `67` (référencement) et `44-controle-qualite.md`.
Étiquettes : [Vérifié] = mesuré ou lu à la source à la date indiquée ; [À mesurer] ; [Reco].

| Domaine | Norme de référence | État de dig16.fr | Écart et action |
|---|---|---|---|
| Accessibilité | WCAG (W3C) 2.1/2.2 niveau AA ; en Europe EN 301 549 ; en France RGAA 4.2.1 (normes citées par la DGCCRF, page lue le 09/12/2026) | [Vérifié le 09/12] axe-core 4.14.1 (WCAG 2.0, 2.1, 2.2, A et AA) sur les 9 pages du plan de site, téléphone et PC : 17 contrôles sur 18 sans erreur ; 1 erreur corrigée le jour même (bouton « Défiler » : nom accessible sans le mot visible), **18/18 sans erreur en ligne après correction** ; feriado.app, syllabeo.com, matcalcs.com : accueils sans erreur ; 8 sites de demandes : 1 erreur (lien de marque), correction prête sur 118 pages, en attente du « oui branche sites » | Outil `outils/axe_controle.js` à passer avant chaque mise en ligne ; reste la revue manuelle de ce qu'aucun outil ne voit (ordre de lecture, clavier, sens des textes alternatifs) |
| Obligation européenne | Directive « Accessibilité » (UE) 2019/882, applicable depuis le 28/06/2025 : services de commerce électronique notamment ; **dispense des entreprises de moins de 10 salariés ET de moins de 2 M€ de chiffre d'affaires** (DGCCRF, lu le 09/12/2026) | DIG16 et presque tous ses clients artisans sont sous les seuils [Vérifié pour DIG16 ; à vérifier client par client] | Argument de vente honnête : « sites construits pour respecter les règles européennes d'accessibilité, même quand la loi ne vous l'impose pas encore » ; jamais « conforme RGAA » sans audit complet |
| Sécurité | Recommandations OWASP / Mozilla (en-têtes HTTP) | [Vérifié le 09/12] `outils/audit_securite.py` : 100/100 (HTTPS forcé, HSTS 1 an, CSP, anti-clickjacking, nosniff, Referrer-Policy, Permissions-Policy, aucun script tiers) | Deux améliorations possibles : CSP sans `'unsafe-inline'` (scripts et styles à externaliser ou à empreinte), HSTS « preload » (engagement durable : à décider) |
| Performance | Core Web Vitals de Google (LCP, INP, CLS) | [À mesurer] PageSpeed Insights refusé le 09/12 (quota anonyme partagé épuisé) ; trafic trop faible pour les données réelles de Chrome | Mesure relancée par le point du matin ; seuils « bons » de Google à relire sur web.dev avant de les écrire publiquement |
| Référencement | Google Search Essentials ; schema.org ; fichiers robots.txt et sitemap | [Vérifié le 08/12] voir `67` et l'audit `76` § 5 | Rien de neuf ; pas de pages par commune |
| Données personnelles | RGPD (UE) | [Vérifié] aucun cookie publicitaire, registre `connaissances/registre-rgpd.md` à jour (08-09/12) | Exemption CNIL de la mesure d'audience Metricool à relire sur cnil.fr |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN, France) ; bonnes pratiques W3C « Web Sustainability Guidelines » (projet) | [À vérifier] sites statiques légers, polices hébergées sur le site, pas de vidéo lourde par défaut | Version et statut des deux référentiels à lire à la source avant d'en parler aux clients |

## Comment s'en servir
- Avant chaque mise en ligne (dig16.fr ou site client) : `outils/test_pages.py` ou `outils/controle_site.js`, `outils/audit_securite.py`, puis la ligne « Accessibilité » quand axe-core sera installé.
- Dans les échanges avec les clients : ne citer une norme que si le contrôle correspondant a été fait sur leur site, avec la date.
- Revue de cette fiche au garde-fou du 20 de chaque mois (versions des normes, seuils).
