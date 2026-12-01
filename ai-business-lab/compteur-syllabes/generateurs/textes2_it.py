"""Testi dei cinque calcolatori (IMC, IVA, giorni tra due date, età, ore e minuti): italiano."""

TX = dict(
    ui=dict(
        imc=dict(
            unite_label="Unità", unites=dict(metrique="Chilogrammi e centimetri", imperial="Libbre e pollici"),
            poids=dict(metrique="Peso (kg)", imperial="Peso (lb)"), taille=dict(metrique="Altezza (cm)", imperial="Altezza (pollici)"), u=dict(metrique="kg", imperial="lb"),
            cat_label="Categoria (OMS, adulti)", valeur_label="IMC",
            cat=["Magrezza grave", "Magrezza moderata", "Magrezza lieve", "Normopeso", "Sovrappeso", "Obesità di classe I", "Obesità di classe II", "Obesità di classe III"],
            plage="Per questa altezza, un normopeso (IMC da 18,5 a 24,9) corrisponde a un peso da {a} a {b} {u}.",
            avert="Risultato indicativo, per un adulto. Non sostituisce il parere di un professionista della salute.",
            vide="Inserisci il tuo peso e la tua altezza.",
            err=dict(nombres="Inserisci numeri validi, per esempio 70 e 175.", poids="Il peso deve essere compreso tra 20 e 400 kg (44 e 880 lb).", taille="L'altezza deve essere compresa tra 100 e 250 cm (39 e 98 pollici)."),
        ),
        tva=dict(
            sens_label="Verso del calcolo", sens=dict(ht="Prezzo senza IVA a prezzo con IVA", ttc="Prezzo con IVA a prezzo senza IVA"), montant=dict(ht="Importo senza IVA (imponibile)", ttc="Importo con IVA"),
            taux="Aliquota IVA", taux_libre="Aliquota (%)", autre="Altra aliquota", l_ht="Senza IVA (imponibile)", l_tva="IVA", l_ttc="Con IVA",
            vide="Inserisci l'importo e l'aliquota.",
            err=dict(nombres="Inserisci numeri validi, per esempio 100 e 10.", taux="L'aliquota deve essere compresa tra 0 e 100%.", montant="L'importo deve essere positivo e ragionevole."),
        ),
        jours=dict(
            d1="Data di inizio", d2="Data di fine", inclure="Conta anche il giorno finale", l_sem="In settimane", l_mois="In mesi (approssimativo)", l_ymd="In anni, mesi e giorni", l_ouvres="Giorni lavorativi",
            approx="circa {n} mesi", ouvres_note="dal lunedì al venerdì, festività non escluse", inverse="Le date sono state rimesse in ordine.",
            un=dict(an=["anno", "anni"], mois=["mese", "mesi"], sem=["settimana", "settimane"], jour=["giorno", "giorni"], ouvre=["giorno lavorativo", "giorni lavorativi"]),
            vide="Scegli le due date.", err=dict(dates="Una delle due date non è valida."),
        ),
        age=dict(
            naissance="Data di nascita", ref="Data di riferimento (oggi per impostazione)", l_age="Età", l_jours="Giorni dalla nascita", l_anniv="Prossimo compleanno",
            anniv="{date}, tra {n}: {age} anni", aujourdhui="Compleanno oggi: {age} anni!",
            un=dict(an=["anno", "anni"], mois=["mese", "mesi"], jour=["giorno", "giorni"]),
            vide="Scegli la data di nascita.", err=dict(dates="Una delle due date non è valida.", futur="La data di nascita è successiva alla data di riferimento."),
        ),
        heures=dict(
            mode_label="Conversione", modes=dict(hm2dec="Ore e minuti in ore decimali", dec2hm="Ore decimali in ore e minuti", somme="Sommare durate"),
            h="Ore", m="Minuti", dec="Ore decimali", durees="Durate, una per riga", durees_ph="1h45\n2:30\n45min",
            p_hm2dec="{h} h {m} min = {d} h", p_dec2hm="{d} h = {h} h {m} min (arrotondato al minuto)", p_somme="{n} durata/e sommate: {d} h in ore decimali.",
            vide="Inserisci una durata.",
            err=dict(nombres="Inserisci numeri validi e positivi.", minutes="I minuti devono essere compresi tra 0 e 59.", ligne="La riga {n} non è leggibile: «{t}». Scrivi per esempio 1h45, 1:45 o 45min.", vide="Inserisci almeno una durata."),
        ),
    ),
    pages=dict(
        imc=dict(
            chemin="/it/calcolo-imc", nav="IMC",
            titre="Calcolo dell'IMC: indice di massa corporea e categorie dell'OMS",
            desc="Calcola il tuo IMC da peso e altezza e scopri in quale categoria OMS per adulti rientra. Risultato indicativo, gratis, non viene inviato nulla.",
            h1="Calcolo dell'IMC",
            chapo="Inserisci peso e altezza. L'indice di massa corporea compare con la sua categoria, a titolo indicativo e solo per adulti.",
            carte="Indice di massa corporea e categoria OMS, per adulti.",
            sections=[dict(h2="La formula e le categorie", html="""<p>L'IMC è il peso in chilogrammi diviso per il quadrato dell'altezza in metri: 70 kg per 1,75 m fanno 70 ÷ 3,0625 = 22,9. Il calcolatore arrotonda l'IMC a un decimale prima di scegliere la categoria.</p>
<table>
<tr><th>IMC</th><th>Categoria OMS (adulti)</th></tr>
<tr><td class="n">meno di 16</td><td>Magrezza grave</td></tr>
<tr><td class="n">da 16 a 16,9</td><td>Magrezza moderata</td></tr>
<tr><td class="n">da 17 a 18,4</td><td>Magrezza lieve</td></tr>
<tr><td class="n">da 18,5 a 24,9</td><td>Normopeso</td></tr>
<tr><td class="n">da 25 a 29,9</td><td>Sovrappeso</td></tr>
<tr><td class="n">da 30 a 34,9</td><td>Obesità di classe I</td></tr>
<tr><td class="n">da 35 a 39,9</td><td>Obesità di classe II</td></tr>
<tr><td class="n">40 e oltre</td><td>Obesità di classe III</td></tr>
</table>"""),
                      dict(h2="Che cosa l'IMC non dice", html="""<p>L'IMC non distingue la massa muscolare da quella grassa e non dice dove si accumula il grasso. Non è adatto a bambini e adolescenti, la cui crescita si valuta con curve specifiche, né in gravidanza. È un riferimento per le popolazioni, non una diagnosi.</p>""")],
            note="Questo risultato è indicativo e non sostituisce il parere di un medico o di un altro professionista della salute. Lo strumento non dà consigli medici ed è pensato per gli adulti.",
            faq=[("Come si calcola l'IMC?", "Si divide il peso in chilogrammi per l'altezza in metri elevata al quadrato. Per 70 kg e 1,75 m: 70 ÷ (1,75 × 1,75) = 22,9."),
                 ("Quale intervallo di IMC l'OMS considera normale?", "Da 18,5 a 24,9 per un adulto. Sotto 18,5 si parla di magrezza, da 25 di sovrappeso e da 30 di obesità."),
                 ("L'IMC va bene per bambini, sportivi o donne in gravidanza?", "No, il calcolo è pensato per gli adulti. Non separa muscoli e grasso e non è adatto all'infanzia né alla gravidanza. Per qualsiasi dubbio sulla salute, chiedi a un professionista."),
                 ("Peso e altezza vengono memorizzati?", "No. Il calcolo avviene nel tuo browser; non viene inviato né conservato nulla.")],
        ),
        tva=dict(
            chemin="/it/calcolo-iva", nav="IVA",
            titre="Calcolo dell'IVA online: aggiungere o scorporare l'IVA da un prezzo",
            desc="Passa da un prezzo senza IVA a uno con IVA e viceversa: importo dell'IVA, con l'aliquota che scegli. Gratis, calcolato nel tuo browser, non viene inviato nulla.",
            h1="Calcolo dell'IVA",
            chapo="Scegli il verso del calcolo e inserisci importo e aliquota: compaiono il prezzo senza IVA, l'IVA e il prezzo con IVA.",
            carte="Dal prezzo senza IVA al prezzo con IVA, e viceversa.",
            sections=[dict(h2="Le formule", html="""<table>
<tr><th>Calcolo</th><th>Formula</th><th>Esempio al 10%</th></tr>
<tr><td>Da imponibile a totale</td><td>imponibile × (1 + aliquota ÷ 100)</td><td><em class="ex">100 → 110</em></td></tr>
<tr><td>Da totale a imponibile</td><td>totale ÷ (1 + aliquota ÷ 100)</td><td><em class="ex">110 → 100</em></td></tr>
<tr><td>Importo dell'IVA</td><td>totale − imponibile</td><td><em class="ex">10</em></td></tr>
</table>
<p>Per ritrovare il prezzo senza IVA si divide per 1,1; non si toglie il 10%: 110 − 10% fa 99, mentre il prezzo senza IVA era 100.</p>"""),
                      dict(h2="L'aliquota e l'arrotondamento", html="""<p>L'aliquota la inserisci tu, da 0 a 100%. Quella applicabile dipende dal paese e dal tipo di bene o servizio: lo strumento non la conosce, quindi verificala prima di fidarti del risultato.</p>
<p>I calcoli sono fatti in centesimi: l'IVA è la differenza tra il prezzo con IVA e quello senza, entrambi arrotondati al centesimo.</p>""")],
            note="Strumento di calcolo, non consulenza fiscale o contabile. In una fattura, verifica le regole di aliquota e di arrotondamento che valgono nel tuo caso.",
            faq=[("Come aggiungo l'IVA a un prezzo?", "Moltiplica il prezzo senza IVA per 1 più l'aliquota. Al 10%, per 1,1: un articolo da 100 senza IVA costa 110, di cui 10 di IVA."),
                 ("Come scorporo l'IVA da un prezzo che la include?", "Dividi il prezzo con IVA per 1 più l'aliquota. Al 10%, per 1,1: 110 con IVA sono 100 senza IVA. Togliere il 10% a 110 darebbe 99, che è sbagliato."),
                 ("Quale aliquota IVA devo usare?", "Quella che si applica al tuo bene o servizio nel tuo paese. Lo strumento non propone aliquote: la inserisci tu. In caso di dubbio, chiedi all'amministrazione fiscale o a un commercialista."),
                 ("Gli importi sono arrotondati?", "Sì, al centesimo. Il calcolo avviene in centesimi e l'IVA è la differenza tra i due prezzi arrotondati, quindi imponibile più IVA è sempre uguale al totale.")],
        ),
        jours=dict(
            chemin="/it/giorni-tra-due-date", nav="Giorni tra due date",
            titre="Giorni tra due date: durata in settimane, mesi e giorni lavorativi",
            desc="Conta i giorni tra due date, in settimane, mesi approssimativi e giorni lavorativi (weekend esclusi, festività non detratte). Gratis, non viene inviato nulla.",
            h1="Giorni tra due date",
            chapo="Scegli una data di inizio e una di fine: la durata compare in giorni, settimane, mesi e giorni lavorativi.",
            carte="Durata tra due date in giorni, settimane, mesi e giorni lavorativi.",
            sections=[dict(h2="Come si contano i giorni", html="""<p>Per impostazione il giorno di inizio è contato e quello di fine no: dal 1° al 2 gennaio c'è 1 giorno. Seleziona «Conta anche il giorno finale» per ottenere 2. Gli anni bisestili sono considerati: dal 1° gennaio al 1° marzo 2024 ci sono 60 giorni.</p>
<table>
<tr><th>Risultato</th><th>Definizione</th></tr>
<tr><td>Settimane</td><td>I giorni divisi per 7, con i giorni che avanzano.</td></tr>
<tr><td>Mesi (approssimativo)</td><td>I giorni divisi per 30,4375, la durata media di un mese.</td></tr>
<tr><td>Anni, mesi e giorni</td><td>Mesi interi del calendario, poi i giorni rimanenti (il 31 gennaio più un mese dà la fine di febbraio).</td></tr>
<tr><td>Giorni lavorativi</td><td>I giorni dal lunedì al venerdì.</td></tr>
</table>"""),
                      dict(h2="Giorni lavorativi e festività", html="""<p>I giorni lavorativi sono contati dal lunedì al venerdì. Le festività non vengono detratte: cambiano da un paese e da una regione all'altra, e talvolta da un anno all'altro. Toglile tu dal risultato, se serve.</p>""")],
            note="Il calcolo segue il calendario gregoriano. Non usa fuso orario né ora legale: contano solo le date.",
            faq=[("Come calcolo i giorni tra due date?", "Scegli la data di inizio e quella di fine e il numero di giorni compare subito. Gli anni bisestili sono considerati."),
                 ("Il giorno di inizio e quello di fine vengono contati?", "Per impostazione conta il giorno di inizio e non quello di fine. Seleziona «Conta anche il giorno finale» per contarli entrambi."),
                 ("Le festività vengono detratte dai giorni lavorativi?", "No. Sono esclusi solo i weekend, perché le festività variano secondo il paese e la regione. Toglile tu dal risultato."),
                 ("Che cosa succede se la data di fine precede quella di inizio?", "Il calcolatore rimette le date in ordine e lo segnala: la durata è la stessa nei due sensi.")],
        ),
        age=dict(
            chemin="/it/calcolo-eta", nav="Età",
            titre="Calcolo dell'età: anni, mesi, giorni e prossimo compleanno",
            desc="Inserisci una data di nascita: l'età esatta in anni, mesi e giorni, i giorni vissuti e il prossimo compleanno. Gratis, la data resta nel tuo browser.",
            h1="Calcolo dell'età",
            chapo="Inserisci la data di nascita. L'età compare in anni, mesi e giorni, con il prossimo compleanno.",
            carte="Età esatta in anni, mesi e giorni, e prossimo compleanno.",
            sections=[dict(h2="Come si calcola l'età", html="""<p>Si aggiungono alla data di nascita anni e mesi interi finché non si supera la data di riferimento, poi si contano i giorni rimanenti. Nati il 15 maggio 1990, il 14 maggio 2026 si hanno 35 anni, 11 mesi e 29 giorni, e il compleanno è il giorno dopo.</p>
<p>La data di riferimento è quella di oggi, ma puoi cambiarla per conoscere un'età in una data passata o futura, per esempio il 1° settembre.</p>"""),
                      dict(h2="Nati il 29 febbraio", html="""<p>Negli anni non bisestili, il compleanno di chi è nato il 29 febbraio viene collocato il 1° marzo. È una scelta di questo sito: l'uso e le regole giuridiche variano secondo il paese e la situazione.</p>""")],
            note="L'età calcolata è un riferimento pratico. Per una pratica ufficiale, le regole di calcolo dell'età possono essere diverse: consulta i testi che ti riguardano.",
            faq=[("Come calcolo la mia età esatta?", "Inserisci la data di nascita: l'età compare in anni, mesi e giorni, con i giorni trascorsi dalla nascita."),
                 ("Come conosco l'età in una data precisa?", "Cambia la data di riferimento. Per impostazione è quella di oggi; metti per esempio il 1° settembre per sapere l'età all'inizio della scuola."),
                 ("Quando cade il compleanno di chi è nato il 29 febbraio?", "Questo sito lo colloca il 29 febbraio negli anni bisestili e il 1° marzo negli altri anni. Esistono altri usi."),
                 ("La mia data di nascita viene memorizzata?", "No. Il calcolo avviene nel tuo browser e la data non viene inviata né conservata.")],
        ),
        heures=dict(
            chemin="/it/convertitore-ore-minuti", nav="Ore e minuti",
            titre="Convertitore da ore e minuti a decimali: 1 h 45 = 1,75 h",
            desc="Converti ore e minuti in ore decimali e viceversa, e somma le durate: 1 h 45 = 1,75 h. Gratis, utile per tenere traccia del tempo di lavoro.",
            h1="Convertitore di ore e minuti",
            chapo="Passa da ore e minuti a ore decimali, e viceversa, oppure somma un elenco di durate.",
            carte="Ore e minuti in decimali, e somma di durate.",
            sections=[dict(h2="Le formule", html="""<p>Ore decimali = ore + minuti ÷ 60. Nel senso opposto, la parte decimale moltiplicata per 60 dà i minuti.</p>
<table>
<tr><th>Ore e minuti</th><th>Ore decimali</th></tr>
<tr><td>6 min</td><td class="n">0,1 h</td></tr>
<tr><td>15 min</td><td class="n">0,25 h</td></tr>
<tr><td>30 min</td><td class="n">0,5 h</td></tr>
<tr><td>45 min</td><td class="n">0,75 h</td></tr>
<tr><td>1 h 45</td><td class="n">1,75 h</td></tr>
<tr><td>7 h 30</td><td class="n">7,5 h</td></tr>
</table>
<p>Attenzione: 1,30 h non è 1 h 30. È 1 h 18, perché 0,30 × 60 = 18 minuti.</p>"""),
                      dict(h2="Sommare durate", html="""<p>Scrivi una durata per riga: <em class="ex">1h45</em>, <em class="ex">1:45</em>, <em class="ex">45min</em> o <em class="ex">1:45:30</em>. Un numero da solo viene rifiutato, perché non si sa se siano ore o minuti. I totali oltre le 24 ore sono mostrati in ore.</p>""")],
            note="Le conversioni in ore e minuti sono arrotondate al minuto più vicino. Per buste paga o fatturazione, applica le regole di arrotondamento che ti riguardano.",
            faq=[("Come converto 1 h 45 in ore decimali?", "Dividi i minuti per 60 e aggiungili alle ore: 45 ÷ 60 = 0,75, quindi 1 h 45 = 1,75 h."),
                 ("Come converto 1,25 ore in ore e minuti?", "Moltiplica la parte decimale per 60: 0,25 × 60 = 15. 1,25 h = 1 h 15."),
                 ("Come sommo delle ore, per esempio 7 h 30 e 8 h 15?", "Scegli «Sommare durate» e scrivi una durata per riga: 7h30 e 8h15 fanno 15 h 45, cioè 15,75 h."),
                 ("Il totale può superare le 24 ore?", "Sì. Un totale di 25 h 10 viene mostrato così com'è, in ore. Il convertitore non trasforma le durate in giorni.")],
        ),
    ),
)
