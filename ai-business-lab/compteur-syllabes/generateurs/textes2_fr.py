"""Textes des cinq calculateurs (IMC, TVA, jours entre deux dates, âge, heures et minutes) : français."""

TX = dict(
    ui=dict(
        imc=dict(
            unite_label="Unités", unites=dict(metrique="Kilogrammes et centimètres", imperial="Livres et pouces"),
            poids=dict(metrique="Poids (kg)", imperial="Poids (lb)"), taille=dict(metrique="Taille (cm)", imperial="Taille (pouces)"), u=dict(metrique="kg", imperial="lb"),
            cat_label="Catégorie (OMS, adultes)", valeur_label="IMC",
            cat=["Maigreur sévère", "Maigreur modérée", "Maigreur légère", "Corpulence normale", "Surpoids", "Obésité de classe I", "Obésité de classe II", "Obésité de classe III"],
            plage="Pour cette taille, une corpulence normale (IMC de 18,5 à 24,9) correspond à un poids de {a} à {b} {u}.",
            avert="Résultat indicatif, pour un adulte. Il ne remplace pas l'avis d'un professionnel de santé.",
            vide="Saisissez votre poids et votre taille.",
            err=dict(nombres="Saisissez des nombres valides, par exemple 70 et 175.", poids="Le poids doit être compris entre 20 et 400 kg (44 et 880 lb).", taille="La taille doit être comprise entre 100 et 250 cm (39 et 98 pouces)."),
        ),
        tva=dict(
            sens_label="Sens du calcul", sens=dict(ht="Prix hors taxe vers prix TTC", ttc="Prix TTC vers prix hors taxe"), montant=dict(ht="Montant hors taxe (HT)", ttc="Montant TTC"),
            taux="Taux de TVA", taux_libre="Taux (%)", autre="Autre taux", l_ht="Hors taxe (HT)", l_tva="TVA", l_ttc="Toutes taxes comprises (TTC)",
            vide="Saisissez le montant et le taux.",
            err=dict(nombres="Saisissez des nombres valides, par exemple 100 et 20.", taux="Le taux doit être compris entre 0 et 100 %.", montant="Le montant doit être positif et raisonnable."),
        ),
        jours=dict(
            d1="Date de début", d2="Date de fin", inclure="Compter aussi le jour de fin", l_sem="En semaines", l_mois="En mois (approximatif)", l_ymd="En années, mois et jours", l_ouvres="Jours ouvrés",
            approx="environ {n} mois", ouvres_note="du lundi au vendredi, jours fériés non déduits", inverse="Les dates ont été remises dans l'ordre.",
            un=dict(an=["an", "ans"], mois=["mois", "mois"], sem=["semaine", "semaines"], jour=["jour", "jours"], ouvre=["jour ouvré", "jours ouvrés"]),
            vide="Choisissez les deux dates.", err=dict(dates="Une des deux dates n'est pas valable."),
        ),
        age=dict(
            naissance="Date de naissance", ref="Date de référence (aujourd'hui par défaut)", l_age="Âge", l_jours="Jours écoulés depuis la naissance", l_anniv="Prochain anniversaire",
            anniv="{date}, dans {n} : {age} ans", aujourdhui="Anniversaire aujourd'hui : {age} ans !",
            un=dict(an=["an", "ans"], mois=["mois", "mois"], jour=["jour", "jours"]),
            vide="Choisissez la date de naissance.", err=dict(dates="Une des deux dates n'est pas valable.", futur="La date de naissance est postérieure à la date de référence."),
        ),
        heures=dict(
            mode_label="Conversion", modes=dict(hm2dec="Heures et minutes vers heures décimales", dec2hm="Heures décimales vers heures et minutes", somme="Additionner des durées"),
            h="Heures", m="Minutes", dec="Heures décimales", durees="Durées, une par ligne", durees_ph="1h45\n2:30\n45min",
            p_hm2dec="{h} h {m} min = {d} h", p_dec2hm="{d} h = {h} h {m} min (arrondi à la minute)", p_somme="{n} durée(s) additionnées : {d} h en heures décimales.",
            vide="Saisissez une durée.",
            err=dict(nombres="Saisissez des nombres valides, positifs.", minutes="Les minutes doivent être comprises entre 0 et 59.", ligne="Ligne {n} illisible : « {t} ». Écrivez par exemple 1h45, 1:45 ou 45min.", vide="Saisissez au moins une durée."),
        ),
    ),
    pages=dict(
        imc=dict(
            chemin="/calcul-imc", nav="IMC",
            titre="Calcul de l'IMC : indice de masse corporelle et catégories de l'OMS",
            desc="Calculez votre IMC à partir de votre poids et de votre taille et situez-le dans les catégories de l'OMS pour adultes. Résultat indicatif, gratuit, rien n'est envoyé.",
            h1="Calcul de l'IMC",
            chapo="Saisissez votre poids et votre taille. L'indice de masse corporelle s'affiche avec sa catégorie, à titre indicatif et pour un adulte.",
            carte="Indice de masse corporelle et catégorie de l'OMS, pour adultes.",
            sections=[dict(h2="La formule et les catégories", html="""<p>L'IMC est le poids en kilogrammes divisé par le carré de la taille en mètres : 70 kg pour 1,75 m donnent 70 ÷ 3,0625 = 22,9. Le calculateur arrondit l'IMC à une décimale avant de choisir la catégorie.</p>
<table>
<tr><th>IMC</th><th>Catégorie de l'OMS (adultes)</th></tr>
<tr><td class="n">moins de 16</td><td>Maigreur sévère</td></tr>
<tr><td class="n">16 à 16,9</td><td>Maigreur modérée</td></tr>
<tr><td class="n">17 à 18,4</td><td>Maigreur légère</td></tr>
<tr><td class="n">18,5 à 24,9</td><td>Corpulence normale</td></tr>
<tr><td class="n">25 à 29,9</td><td>Surpoids</td></tr>
<tr><td class="n">30 à 34,9</td><td>Obésité de classe I</td></tr>
<tr><td class="n">35 à 39,9</td><td>Obésité de classe II</td></tr>
<tr><td class="n">40 et plus</td><td>Obésité de classe III</td></tr>
</table>"""),
                      dict(h2="Ce que l'IMC ne dit pas", html="""<p>L'IMC ne distingue pas la masse musculaire de la masse grasse et ne dit rien de la répartition de la graisse. Il n'est pas adapté aux enfants et aux adolescents, dont la corpulence s'évalue avec des courbes spécifiques, ni pendant une grossesse. C'est un repère de population, pas un diagnostic.</p>""")],
            note="Ce résultat est indicatif et ne remplace pas l'avis d'un médecin ou d'un autre professionnel de santé. Cet outil ne donne aucun conseil médical et s'adresse aux adultes.",
            faq=[("Comment calcule-t-on l'IMC ?", "On divise le poids en kilogrammes par la taille en mètres, élevée au carré. Pour 70 kg et 1,75 m : 70 ÷ (1,75 × 1,75) = 22,9."),
                 ("Quelle est la plage d'IMC dite normale selon l'OMS ?", "De 18,5 à 24,9 pour un adulte. En dessous de 18,5, on parle de maigreur ; à partir de 25, de surpoids ; à partir de 30, d'obésité."),
                 ("L'IMC convient-il aux enfants, aux sportifs ou aux femmes enceintes ?", "Non, ce calcul est prévu pour des adultes. Il ne sépare pas muscle et graisse, et il n'est pas adapté à l'enfance ni à la grossesse. Pour toute question de santé, demandez conseil à un professionnel."),
                 ("Mon poids et ma taille sont-ils enregistrés ?", "Non. Le calcul se fait dans votre navigateur, rien n'est envoyé ni conservé.")],
        ),
        tva=dict(
            chemin="/calcul-tva", nav="TVA",
            titre="Calcul de TVA en ligne : prix HT en TTC et prix TTC en HT",
            desc="Passez d'un prix hors taxe à un prix TTC et inversement : montant de TVA, taux de 20, 10, 5,5 ou 2,1 % ou taux libre. Gratuit, calcul dans votre navigateur.",
            h1="Calcul de TVA",
            chapo="Choisissez le sens du calcul, saisissez le montant et le taux : le prix hors taxe, la TVA et le prix TTC s'affichent.",
            carte="Du prix HT au prix TTC, et inversement, avec le montant de TVA.",
            sections=[dict(h2="Les formules", html="""<table>
<tr><th>Calcul</th><th>Formule</th><th>Exemple à 20 %</th></tr>
<tr><td>HT vers TTC</td><td>HT × (1 + taux ÷ 100)</td><td><em class="ex">100 → 120</em></td></tr>
<tr><td>TTC vers HT</td><td>TTC ÷ (1 + taux ÷ 100)</td><td><em class="ex">120 → 100</em></td></tr>
<tr><td>Montant de TVA</td><td>TTC − HT</td><td><em class="ex">20</em></td></tr>
</table>
<p>Pour retrouver le prix hors taxe, on divise par 1,2 et non on retire 20 % : 120 − 20 % donne 96, alors que le prix hors taxe était 100.</p>"""),
                      dict(h2="Les taux proposés", html="""<p>Le calculateur propose les taux usuels en France métropolitaine : 20 % (taux normal), 10 % (taux intermédiaire), 5,5 % (taux réduit) et 2,1 % (taux particulier). Le taux dépend de la nature du bien ou du service : vérifiez celui qui s'applique à votre cas. « Autre taux » permet de saisir n'importe quel taux de 0 à 100 %.</p>
<p>Les calculs sont faits en centimes : le montant de TVA est la différence entre le prix TTC et le prix hors taxe arrondis au centime.</p>""")],
            note="Outil de calcul, pas un conseil fiscal ou comptable. Sur une facture, vérifiez les règles d'arrondi et de taux qui s'appliquent à votre situation.",
            faq=[("Comment passer d'un prix HT à un prix TTC ?", "Multipliez le prix hors taxe par 1 plus le taux : à 20 %, par 1,2. Un article à 100 € HT coûte 120 € TTC, dont 20 € de TVA."),
                 ("Comment retrouver le prix HT à partir du TTC ?", "Divisez le prix TTC par 1 plus le taux : à 20 %, par 1,2. 120 € TTC correspondent à 100 € HT. Retirer 20 % de 120 donnerait 96, ce qui est faux."),
                 ("Quels sont les taux de TVA proposés ?", "20 %, 10 %, 5,5 % et 2,1 %, les taux usuels en France métropolitaine. Le taux applicable dépend du produit ou du service ; en cas de doute, renseignez-vous auprès de l'administration ou de votre comptable."),
                 ("Puis-je utiliser un autre taux ?", "Oui. Choisissez « Autre taux » et saisissez un taux entre 0 et 100 %. C'est à vous d'indiquer le taux qui s'applique : l'outil n'en connaît pas d'autres.")],
        ),
        jours=dict(
            chemin="/jours-entre-deux-dates", nav="Jours entre deux dates",
            titre="Jours entre deux dates : durée en semaines, mois et jours ouvrés",
            desc="Calculez le nombre de jours entre deux dates, en semaines, en mois approximatifs et en jours ouvrés (week-ends exclus, fériés non déduits). Gratuit, sans envoi.",
            h1="Jours entre deux dates",
            chapo="Choisissez une date de début et une date de fin : la durée s'affiche en jours, en semaines, en mois et en jours ouvrés.",
            carte="Durée entre deux dates en jours, semaines, mois et jours ouvrés.",
            sections=[dict(h2="Comment les jours sont comptés", html="""<p>Par défaut, le jour de début est compté et le jour de fin ne l'est pas : du 1er au 2 janvier, il y a 1 jour. Cochez « Compter aussi le jour de fin » pour obtenir 2. Les années bissextiles sont prises en compte : du 1er janvier au 1er mars 2024, il y a 60 jours.</p>
<table>
<tr><th>Résultat</th><th>Définition</th></tr>
<tr><td>Semaines</td><td>Les jours divisés par 7, avec les jours restants.</td></tr>
<tr><td>Mois (approximatif)</td><td>Les jours divisés par 30,4375, la durée moyenne d'un mois.</td></tr>
<tr><td>Années, mois et jours</td><td>Des mois entiers du calendrier, puis les jours restants (le 31 janvier plus un mois donne la fin février).</td></tr>
<tr><td>Jours ouvrés</td><td>Les jours du lundi au vendredi.</td></tr>
</table>"""),
                      dict(h2="Jours ouvrés et jours fériés", html="""<p>Les jours ouvrés sont comptés du lundi au vendredi. Les jours fériés ne sont pas déduits : ils changent d'un pays et d'une région à l'autre, et parfois d'une année à l'autre. Retirez-les vous-même du résultat si besoin.</p>""")],
            note="Le calcul suit le calendrier grégorien. Il n'utilise ni fuseau horaire ni heure d'été : seules les dates comptent.",
            faq=[("Comment calculer le nombre de jours entre deux dates ?", "Choisissez la date de début et la date de fin : le nombre de jours s'affiche aussitôt. Le calcul tient compte des années bissextiles."),
                 ("Le jour de début et le jour de fin sont-ils comptés ?", "Par défaut, le jour de début compte et le jour de fin non. Cochez « Compter aussi le jour de fin » pour compter les deux."),
                 ("Les jours fériés sont-ils déduits des jours ouvrés ?", "Non. Seuls les week-ends sont exclus, car les jours fériés varient selon le pays et la région. Retirez-les vous-même du résultat."),
                 ("Que se passe-t-il si la date de fin est avant la date de début ?", "Le calculateur remet les dates dans l'ordre et le signale : la durée est la même dans les deux sens.")],
        ),
        age=dict(
            chemin="/calcul-age", nav="Calcul de l'âge",
            titre="Calcul de l'âge : années, mois, jours et prochain anniversaire",
            desc="Entrez une date de naissance : l'âge exact en années, mois et jours, les jours vécus et le prochain anniversaire. Gratuit, la date reste dans votre navigateur.",
            h1="Calcul de l'âge",
            chapo="Saisissez la date de naissance. L'âge s'affiche en années, mois et jours, avec le prochain anniversaire.",
            carte="Âge exact en années, mois et jours, et prochain anniversaire.",
            sections=[dict(h2="Comment l'âge est calculé", html="""<p>On ajoute à la date de naissance des années et des mois entiers tant qu'on ne dépasse pas la date de référence, puis on compte les jours restants. Né le 15 mai 1990, on a au 14 mai 2026 : 35 ans, 11 mois et 29 jours, et l'anniversaire tombe le lendemain.</p>
<p>La date de référence est celle d'aujourd'hui, mais vous pouvez la changer pour connaître un âge à une date passée ou future, par exemple au 1er septembre.</p>"""),
                      dict(h2="Né un 29 février", html="""<p>Pendant les années non bissextiles, l'anniversaire d'une personne née un 29 février est placé le 1er mars. C'est un choix de ce site : l'usage et les règles juridiques varient selon les pays et les situations.</p>""")],
            note="L'âge calculé est un repère pratique. Pour une démarche officielle, les règles de calcul de l'âge peuvent différer : référez-vous aux textes qui vous concernent.",
            faq=[("Comment calculer son âge exact ?", "Saisissez la date de naissance : l'âge s'affiche en années, mois et jours, avec le nombre de jours écoulés depuis la naissance."),
                 ("Comment connaître l'âge à une date précise ?", "Changez la date de référence. Elle vaut la date du jour par défaut ; mettez par exemple le 1er septembre pour connaître l'âge à la rentrée."),
                 ("Quand tombe l'anniversaire d'une personne née un 29 février ?", "Ce site le place le 29 février les années bissextiles et le 1er mars les autres années. D'autres usages existent."),
                 ("Ma date de naissance est-elle enregistrée ?", "Non. Le calcul se fait dans votre navigateur et la date n'est ni envoyée ni conservée.")],
        ),
        heures=dict(
            chemin="/convertisseur-heures-minutes", nav="Heures et minutes",
            titre="Convertisseur heures minutes en décimal : 1 h 45 = 1,75 h",
            desc="Convertissez des heures et minutes en heures décimales et inversement, et additionnez des durées : 1 h 45 = 1,75 h. Gratuit, utile pour suivre un temps de travail.",
            h1="Convertisseur heures et minutes",
            chapo="Passez des heures et minutes aux heures décimales, et inversement, ou additionnez une liste de durées.",
            carte="Heures et minutes en décimal, et addition de durées.",
            sections=[dict(h2="Les formules", html="""<p>Heures décimales = heures + minutes ÷ 60. Dans l'autre sens, la partie décimale multipliée par 60 donne les minutes.</p>
<table>
<tr><th>Heures et minutes</th><th>Heures décimales</th></tr>
<tr><td>6 min</td><td class="n">0,1 h</td></tr>
<tr><td>15 min</td><td class="n">0,25 h</td></tr>
<tr><td>30 min</td><td class="n">0,5 h</td></tr>
<tr><td>45 min</td><td class="n">0,75 h</td></tr>
<tr><td>1 h 45</td><td class="n">1,75 h</td></tr>
<tr><td>7 h 30</td><td class="n">7,5 h</td></tr>
</table>
<p>Attention : 1,30 h n'est pas 1 h 30. C'est 1 h 18, car 0,30 × 60 = 18 minutes.</p>"""),
                      dict(h2="Additionner des durées", html="""<p>Écrivez une durée par ligne : <em class="ex">1h45</em>, <em class="ex">1:45</em>, <em class="ex">45min</em> ou <em class="ex">1:45:30</em>. Un nombre seul est refusé, car on ne sait pas s'il s'agit d'heures ou de minutes. Les totaux de plus de 24 heures sont affichés en heures.</p>""")],
            note="Les conversions en heures et minutes sont arrondies à la minute la plus proche. Pour la paie ou la facturation, appliquez les règles d'arrondi qui vous concernent.",
            faq=[("Comment convertir 1 h 45 en heures décimales ?", "Divisez les minutes par 60 et ajoutez-les aux heures : 45 ÷ 60 = 0,75, donc 1 h 45 = 1,75 h."),
                 ("Comment convertir 1,25 heure en heures et minutes ?", "Multipliez la partie décimale par 60 : 0,25 × 60 = 15. 1,25 h = 1 h 15."),
                 ("Comment additionner des heures, par exemple 7 h 30 et 8 h 15 ?", "Choisissez « Additionner des durées » et écrivez une durée par ligne : 7h30 et 8h15 donnent 15 h 45, soit 15,75 h."),
                 ("Peut-on dépasser 24 heures ?", "Oui. Un total de 25 h 10 s'affiche tel quel, en heures. Le convertisseur ne ramène pas les durées à des jours.")],
        ),
    ),
)
