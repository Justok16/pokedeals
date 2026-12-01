"""Textes des cinq outils (pourcentage, nombre au hasard, dés, mot de passe, roue) : français."""

TX = dict(
    pc=" %",
    outils_titre="Outils pratiques",
    outils_intro="Cinq petits outils gratuits, sans inscription. Le calcul et le tirage se font sur votre appareil.",
    pied="Outils gratuits pour calculer, tirer au sort et générer. Le calcul se fait sur votre appareil, rien n'est envoyé. Site créé par <a href=\"https://dig16.fr/\">DIG16</a>, sites internet pour artisans et commerçants.",
    ui=dict(
        commun=dict(copier="Copier", copie="Copié.", echec="Copie impossible : sélectionnez le texte et copiez-le.", resultat="Résultat"),
        pct=dict(
            op="Calcul",
            ops=dict(partDe="X % de Y", quel="X est quel pourcentage de Y ?", evolution="Évolution de A à B",
                     appliquer="Augmenter ou diminuer Y de X %", retrouver="Retrouver la valeur de départ", inverse="Annuler une hausse ou une baisse"),
            sens_label="Sens de la variation", sens=dict(plus="Hausse", moins="Baisse"),
            champs=dict(partDe=["Pourcentage (X)", "Valeur (Y)"], quel=["Valeur (X)", "Total (Y)"], evolution=["Valeur de départ (A)", "Valeur d'arrivée (B)"],
                        appliquer=["Pourcentage (X)", "Valeur de départ (Y)"], retrouver=["Pourcentage de la variation (X)", "Valeur après la variation (B)"],
                        inverse=["Pourcentage de la variation (X)", ""]),
            phrases=dict(
                partDe="{a}{p} de {b} = {r}",
                quel="{a} représente {r}{p} de {b}.",
                evolution=dict(haut="De {a} à {b} : hausse de {r}{p}.", bas="De {a} à {b} : baisse de {r}{p}.", egal="{a} et {b} sont égaux : l'évolution est nulle."),
                appliquer=dict(plus="{b} augmenté de {a}{p} = {r}", moins="{b} diminué de {a}{p} = {r}"),
                retrouver=dict(plus="Après une hausse de {a}{p}, on arrive à {b} : la valeur de départ était {r}.",
                               moins="Après une baisse de {a}{p}, on arrive à {b} : la valeur de départ était {r}."),
                inverse=dict(plus="Pour annuler une hausse de {a}{p}, il faut une baisse de {r}{p}.", moins="Pour annuler une baisse de {a}{p}, il faut une hausse de {r}{p}."),
            ),
            vide="Saisissez les nombres pour voir le résultat.",
            err_nombre="Saisissez des nombres valides, par exemple 12,5 ou 1 234.",
            err_zero_a="Calcul impossible : on ne peut pas mesurer une évolution à partir de 0.",
            err_zero_b="Calcul impossible : le total ne peut pas être 0.",
            err_impossible="Calcul impossible : une baisse de 100 % (ou une variation qui ramène à 0) ne peut pas être inversée.",
        ),
        nombre=dict(
            min="Minimum", max="Maximum", quantite="Combien de nombres", decimales="Décimales", unique="Sans doublon", tri="Trier du plus petit au plus grand",
            tirer="Tirer", copier="Copier les nombres", attente="Choisissez les bornes, puis appuyez sur « Tirer ».", somme="Somme : {s}",
            err=dict(nombres="Saisissez un minimum et un maximum valides, par exemple 1 et 100.", quantite="Choisissez entre 1 et 1 000 nombres.",
                     decimales="Choisissez de 0 à 6 décimales.", intervalle="Aucun nombre ne tient dans cet intervalle avec ce nombre de décimales.",
                     trop_grand="Intervalle trop grand : il doit contenir au plus 4 294 967 296 valeurs possibles.",
                     pas_assez="Sans doublon, on ne peut tirer que {n} nombre(s) entre ces bornes : réduisez la quantité ou élargissez l'intervalle."),
        ),
        des=dict(
            nombre="Nombre de dés", faces="Faces par dé", autre="Autre…", faces_n="{f} faces", faces_perso="Nombre de faces (2 à 1 000)", lancer="Lancer",
            total="Total : {t}", plage="{n}d{f} : total possible de {min} à {max}.", attente="Choisissez les dés, puis appuyez sur « Lancer ».",
            err=dict(nombre="Choisissez entre 1 et 100 dés.", faces="Choisissez entre 2 et 1 000 faces."),
        ),
        mdp=dict(
            longueur="Longueur", familles="Caractères à utiliser", min="Minuscules (a-z)", maj="Majuscules (A-Z)", chi="Chiffres (0-9)", sym="Symboles (! @ # …)",
            amb="Éviter les caractères ambigus (I, l, 1, O, 0, o)", generer="Générer un autre mot de passe", copier="Copier le mot de passe", champ="Mot de passe généré",
            entropie="Entropie : {b} bits", jeu="{k} caractères possibles", niveaux=["Robustesse indicative : faible", "Robustesse indicative : moyenne", "Robustesse indicative : bonne", "Robustesse indicative : très bonne"],
            statut="Mot de passe de {n} caractères généré.",
            err=dict(familles="Cochez au moins un type de caractères.", longueur="Choisissez une longueur de {min} à 128 caractères.", tirage="Le tirage a échoué, réessayez."),
        ),
        roue=dict(
            liste="Vos choix, un par ligne", exemple=["Pizza", "Sushi", "Burger", "Salade", "Couscous", "Crêpes"], tourner="Tourner la roue",
            retirer="Retirer le gagnant de la liste avant le tour suivant", gagnant="Gagnant : {nom}", tourne="La roue tourne…",
            nombre="{n} choix", trop="Seules les 100 premières lignes sont utilisées.", roue_label="Roue de {n} parts : {liste}",
            err=dict(min="Écrivez au moins deux choix, un par ligne."),
        ),
    ),
    pages=dict(
        pct=dict(
            chemin="/calculateur-de-pourcentage", nav="Pourcentage",
            titre="Calculateur de pourcentage en ligne : calcul, évolution, hausse, baisse",
            desc="Calculez un pourcentage en un clin d'œil : X % de Y, évolution entre deux valeurs, hausse, baisse et retour à la valeur de départ. Gratuit, sans inscription.",
            h1="Calculateur de pourcentage",
            chapo="Choisissez le calcul, saisissez les nombres : le résultat s'affiche tout de suite, avec la phrase qui l'explique.",
            carte="Pourcentage d'un nombre, évolution, hausse et baisse.",
            sections=[dict(h2="Les six calculs et leurs formules", html="""<table>
<tr><th>Calcul</th><th>Formule</th><th>Exemple</th></tr>
<tr><td>X % de Y</td><td>Y × X ÷ 100</td><td><em class="ex">20 % de 150 = 30</em></td></tr>
<tr><td>X est quel % de Y</td><td>X ÷ Y × 100</td><td><em class="ex">30 est 20 % de 150</em></td></tr>
<tr><td>Évolution de A à B</td><td>(B − A) ÷ A × 100</td><td><em class="ex">de 80 à 100 : +25 %</em></td></tr>
<tr><td>Augmenter ou diminuer Y de X %</td><td>Y × (1 ± X ÷ 100)</td><td><em class="ex">100 + 20 % = 120</em></td></tr>
<tr><td>Retrouver la valeur de départ</td><td>B ÷ (1 ± X ÷ 100)</td><td><em class="ex">120 après +20 % : 100</em></td></tr>
<tr><td>Annuler une hausse ou une baisse</td><td>(1 ÷ (1 ± X ÷ 100) − 1) × 100</td><td><em class="ex">+25 % → −20 %</em></td></tr>
</table>
<p>Les nombres s'écrivent avec une virgule ou un point (12,5 ou 12.5), avec ou sans espace pour les milliers (1 234,5). Les résultats sont arrondis à quatre décimales au plus.</p>"""),
                      dict(h2="Pourquoi +25 % puis −25 % ne ramène pas au départ", html="""<p>Un pourcentage s'applique toujours à la valeur du moment. 100 augmenté de 25 % donne 125. Pour revenir à 100, il faut retirer 25 sur 125, soit 20 % et non 25 %. Le sixième calcul fait cette opération pour vous.</p>
<p>C'est aussi ce qui explique une remise ou une taxe retrouvée « à l'envers » : un prix de 120 après une hausse de 20 % valait 100 avant, pas 96.</p>""")],
            note="Le calcul se fait dans votre navigateur : les nombres que vous saisissez ne sont pas envoyés. Les taux (TVA, remise, intérêts) sont à saisir par vos soins : vérifiez toujours celui qui s'applique à votre cas.",
            faq=[("Comment calculer 20 % de 150 ?", "Multipliez 150 par 20 puis divisez par 100 : 150 × 20 ÷ 100 = 30. Dans le calculateur, choisissez « X % de Y », saisissez 20 et 150."),
                 ("Comment calculer le pourcentage de hausse ou de baisse entre deux prix ?", "Choisissez « Évolution de A à B » : la formule est (B − A) ÷ A × 100. De 80 à 100, la hausse est de 25 %. De 100 à 80, la baisse est de 20 %."),
                 ("Comment retrouver un prix hors taxe à partir d'un prix toutes taxes comprises ?", "Choisissez « Retrouver la valeur de départ », le sens « Hausse », le taux de la taxe et le prix toutes taxes comprises. Avec une taxe de 20 %, un prix de 120 correspond à 100 avant taxe. Le taux à utiliser dépend de votre cas."),
                 ("Que se passe-t-il si la valeur de départ est 0 ?", "Une évolution à partir de 0 n'a pas de pourcentage, car on ne peut pas diviser par 0 : le calculateur le signale au lieu d'afficher un résultat faux. Même chose pour « quel pourcentage de 0 ».")],
        ),
        nombre=dict(
            chemin="/nombre-au-hasard", nav="Nombre au hasard",
            titre="Nombre au hasard : générateur de nombres aléatoires en ligne",
            desc="Tirez un ou plusieurs nombres au hasard entre deux bornes, avec ou sans doublon, avec décimales, triés si vous le voulez. Gratuit, tirage sans biais.",
            h1="Nombre au hasard",
            chapo="Indiquez un minimum, un maximum et le nombre de tirages. Le générateur peut tirer sans doublon, avec des décimales, et trier le résultat.",
            carte="Un ou plusieurs nombres entre deux bornes, sans doublon si vous voulez.",
            sections=[dict(h2="Un tirage équitable", html="""<p>Le hasard vient de <em class="ex">crypto.getRandomValues</em>, le générateur aléatoire du navigateur, et non de <em class="ex">Math.random</em>. Pour que chaque nombre ait exactement la même chance, le tirage écarte les valeurs qui fausseraient la répartition (tirage par rejet) : il n'y a pas de léger avantage pour les petits nombres, comme avec un simple reste de division.</p>
<p>Aucun tirage n'est mémorisé ni envoyé : chaque clic sur « Tirer » est indépendant des précédents.</p>"""),
                      dict(h2="Les options", html="""<ul>
<li><strong>Sans doublon</strong> : chaque nombre sort au plus une fois, comme des boules tirées d'un sac. On ne peut alors pas demander plus de nombres qu'il n'y en a dans l'intervalle.</li>
<li><strong>Décimales</strong> : de 0 à 6. Entre 0 et 1 avec deux décimales, il y a 101 valeurs possibles (0,00 à 1,00), toutes avec la même chance.</li>
<li><strong>Trier</strong> : classe les nombres du plus petit au plus grand.</li>
</ul>
<p>Limites : de 1 à 1 000 nombres par tirage, et un intervalle d'au plus 4 294 967 296 valeurs.</p>""")],
            note="Ce n'est pas un tirage officiel. Pour un jeu-concours ou une loterie soumis à une réglementation, suivez les règles qui s'appliquent : cet outil ne s'y substitue pas.",
            faq=[("Ces nombres sont-ils vraiment aléatoires ?", "Ils viennent du générateur cryptographique du navigateur (crypto.getRandomValues), pensé pour ne pas être prévisible. Aucun historique n'est conservé et rien n'est envoyé."),
                 ("Comment tirer six numéros différents entre 1 et 49 ?", "Mettez 1 en minimum, 49 en maximum, 6 en quantité, cochez « Sans doublon » et « Trier ». C'est un tirage pour s'amuser : il ne change rien à vos chances à un jeu d'argent."),
                 ("Peut-on tirer des nombres décimaux ?", "Oui, jusqu'à 6 décimales. Chaque valeur possible a la même chance : entre 0 et 1 avec deux décimales, par exemple, il y en a 101."),
                 ("Pourquoi l'outil refuse-t-il de tirer sans doublon ?", "Sans doublon, on ne peut pas demander plus de nombres qu'il n'y en a dans l'intervalle : 10 nombres différents entre 1 et 6 est impossible. Élargissez l'intervalle ou baissez la quantité.")],
        ),
        des=dict(
            chemin="/lancer-de-des", nav="Lancer de dés",
            titre="Lancer de dés en ligne : de 1 à 100 dés, de 2 à 1 000 faces",
            desc="Lancez un ou plusieurs dés en ligne : d4, d6, d8, d10, d12, d20, d100 ou le nombre de faces de votre choix. Total affiché, tirage équitable, gratuit.",
            h1="Lancer de dés",
            chapo="Choisissez le nombre de dés et de faces, puis lancez. Chaque face a exactement la même chance de sortir.",
            carte="Jusqu'à 100 dés, de 2 à 1 000 faces, avec le total.",
            sections=[dict(h2="La notation des dés", html="""<p>On écrit <em class="ex">2d6</em> pour deux dés à six faces et <em class="ex">d20</em> pour un dé à vingt faces. Cette notation vient des jeux de rôle et se retrouve dans beaucoup de jeux de plateau.</p>
<p>Avec deux dés à six faces, le total va de 2 à 12. Le 7 est le plus fréquent : 6 combinaisons sur 36, soit une chance sur 6. Le 2 et le 12 ne sortent que dans une combinaison sur 36 chacun.</p>"""),
                      dict(h2="Des dés équitables", html="""<p>Chaque dé est tiré avec le générateur aléatoire du navigateur (<em class="ex">crypto.getRandomValues</em>), par une méthode qui évite tout biais : toutes les faces ont la même probabilité. Les lancers sont indépendants : sortir un 6 n'augmente ni ne diminue la chance d'en sortir un au lancer suivant.</p>""")],
            note="Les dés sont prévus pour les jeux de société, les jeux de rôle et les petits choix du quotidien. Ils ne constituent pas un dispositif de jeu d'argent certifié.",
            faq=[("Les dés sont-ils truqués ?", "Non. Chaque face est tirée avec le générateur cryptographique du navigateur, sans biais : toutes ont la même probabilité. Rien n'est mémorisé ni envoyé."),
                 ("Comment lancer 2d6 ?", "Mettez 2 dés et choisissez 6 faces. Le total s'affiche avec le détail de chaque dé."),
                 ("Peut-on lancer un dé à 20 ou à 100 faces ?", "Oui : d4, d6, d8, d10, d12, d20 et d100 sont proposés, et « Autre » permet de choisir de 2 à 1 000 faces. Vous pouvez lancer jusqu'à 100 dés à la fois."),
                 ("Pourquoi obtient-on parfois plusieurs fois de suite le même chiffre ?", "Parce que le hasard n'a pas de mémoire : chaque lancer est indépendant. Avec un dé à six faces, deux lancers identiques d'affilée arrivent une fois sur six.")],
        ),
        mdp=dict(
            chemin="/generateur-de-mot-de-passe", nav="Mot de passe",
            titre="Générateur de mot de passe aléatoire : jusqu'à 128 caractères",
            desc="Créez un mot de passe aléatoire de 4 à 128 caractères, avec son entropie calculée. Il est généré dans votre navigateur : jamais envoyé, jamais enregistré.",
            h1="Générateur de mot de passe",
            chapo="Réglez la longueur et les types de caractères. Le mot de passe est créé dans votre navigateur : il n'est ni envoyé ni enregistré.",
            carte="Un mot de passe aléatoire, créé dans votre navigateur.",
            sections=[dict(h2="Comment il est fabriqué", html="""<p>Chaque caractère est tiré au hasard avec <em class="ex">crypto.getRandomValues</em>, le générateur du navigateur prévu pour la sécurité, par une méthode qui donne à tous les caractères la même chance. Si vous cochez plusieurs types, le générateur recommence jusqu'à ce que chacun soit présent : tous les mots de passe valables sont alors équiprobables.</p>
<p>Le mot de passe n'est ni envoyé, ni enregistré, ni mis dans un cookie. Il disparaît quand vous quittez ou rechargez la page : copiez-le avant.</p>"""),
                      dict(h2="Que veut dire l'entropie ?", html="""<p>L'entropie mesure l'imprévisibilité en bits. Un tirage parmi 2<sup>n</sup> possibilités équiprobables vaut n bits : chaque bit de plus double le nombre de possibilités. Pour un mot de passe de L caractères tirés parmi N, on a à peu près L × log<sub>2</sub>(N) bits. La valeur affichée tient compte de l'obligation d'avoir tous les types cochés.</p>
<p>Elle n'a de sens que pour un mot de passe tiré au hasard, comme ici : pas pour un mot de passe que l'on invente. La mention « faible » à « très bonne » est un repère indicatif choisi par ce site (moins de 40 bits, de 40 à 60, de 60 à 80, 80 et plus), pas une garantie.</p>"""),
                      dict(h2="Quelques bonnes habitudes", html="""<ul>
<li>Un mot de passe différent pour chaque compte, retenu par un gestionnaire de mots de passe.</li>
<li>La longueur compte plus que la présence de symboles : chaque caractère ajouté augmente l'entropie.</li>
<li>La double authentification, quand elle existe, protège aussi si un mot de passe fuit.</li>
</ul>""")],
            note="Cet outil ne protège ni d'un appareil infecté, ni d'un site qui stocke mal les mots de passe : il fournit seulement un mot de passe difficile à deviner.",
            faq=[("Mon mot de passe est-il envoyé ou enregistré ?", "Non. Il est créé dans votre navigateur et n'est transmis à aucun serveur. Il n'est pas enregistré non plus : fermez ou rechargez la page et il disparaît."),
                 ("Quelle longueur choisir ?", "Plus c'est long, plus l'entropie est élevée : avec les quatre types de caractères, 16 caractères donnent environ 102 bits. Si un site impose une longueur maximale ou refuse certains symboles, réglez la longueur et décochez le type concerné."),
                 ("À quoi sert l'option « éviter les caractères ambigus » ?", "Elle retire I, l, 1, O, 0, o et quelques signes proches, faciles à confondre quand on recopie un mot de passe à la main. Le jeu de caractères est plus petit, donc l'entropie un peu plus basse : ajoutez un ou deux caractères."),
                 ("Le hasard employé est-il adapté aux mots de passe ?", "Oui : le générateur cryptographique du navigateur (crypto.getRandomValues) est fait pour cet usage, contrairement à Math.random qui n'est pas conçu pour la sécurité.")],
        ),
        roue=dict(
            chemin="/roue-de-la-chance", nav="Roue de la chance",
            titre="Roue de la chance : tirage au sort dans une liste, en ligne",
            desc="Écrivez vos noms ou vos choix, un par ligne, et faites tourner la roue : un gagnant est tiré au sort, de façon équitable. Gratuit, sans inscription.",
            h1="Roue de la chance",
            chapo="Écrivez un nom ou un choix par ligne, puis faites tourner la roue. Le gagnant est celui qui s'arrête sous le repère, en haut.",
            carte="Tirage au sort dans une liste de 2 à 100 noms ou choix.",
            sections=[dict(h2="Comment la roue choisit", html="""<p>Le gagnant est tiré en premier, avec le générateur aléatoire du navigateur (<em class="ex">crypto.getRandomValues</em>), de façon équitable : chaque ligne a la même chance, quelle que soit la longueur de son texte. L'animation est ensuite calculée pour que la roue s'arrête exactement sur ce gagnant, et le nom annoncé est celui du tirage.</p>"""),
                      dict(h2="Utiliser la roue", html="""<ul>
<li>De 2 à 100 lignes, une par choix. Les lignes vides sont ignorées.</li>
<li>Une ligne écrite deux fois compte deux fois : elle a deux fois plus de chances.</li>
<li>« Retirer le gagnant de la liste » permet de tirer plusieurs gagnants sans doublon : au tour suivant, le gagnant précédent est enlevé.</li>
<li>Si votre appareil demande de réduire les animations, la roue donne le résultat sans tourner.</li>
</ul>""")],
            note="La roue sert à choisir un restaurant, désigner une équipe ou départager des amis. Elle ne remplace pas un tirage au sort encadré (huissier, notaire) et ne convient pas aux loteries ni aux jeux-concours soumis à une réglementation.",
            faq=[("La roue est-elle truquée ?", "Non. Le résultat est déterminé par un tirage équitable avant que la roue ne tourne ; elle ne fait que le montrer. Il n'y a ni mémoire des tirages précédents, ni réglage caché."),
                 ("Combien de choix la roue accepte-t-elle ?", "De 2 à 100, un par ligne. Les lignes vides sont ignorées, et au-delà de 100 seules les 100 premières lignes comptent."),
                 ("Comment tirer plusieurs gagnants sans que le même sorte deux fois ?", "Cochez « Retirer le gagnant de la liste ». Au tour suivant, le gagnant précédent est enlevé de la liste et la roue est redessinée avec les autres."),
                 ("Puis-je l'utiliser pour un jeu-concours ?", "Entre amis, en classe ou pour décider, oui. Un jeu-concours public ou une loterie obéit à des règles légales qu'un outil en ligne ne remplace pas : renseignez-vous sur celles qui s'appliquent.")],
        ),
    ),
)
