"""Testi dei cinque strumenti (percentuale, numero casuale, dadi, password, ruota): italiano."""

TX = dict(
    pc="%",
    outils_titre="Strumenti pratici",
    outils_intro="Cinque piccoli strumenti gratuiti, senza registrazione. Il calcolo e l'estrazione avvengono sul tuo dispositivo.",
    pied="Strumenti gratuiti per calcolare, estrarre e generare. Tutto avviene sul tuo dispositivo e non viene inviato nulla. Sito creato da <a href=\"https://dig16.fr/\">DIG16</a>.",
    ui=dict(
        commun=dict(copier="Copia", copie="Copiato.", echec="Copia non riuscita: seleziona il testo e copialo.", resultat="Risultato"),
        pct=dict(
            op="Calcolo",
            ops=dict(partDe="X% di Y", quel="X è quanto per cento di Y?", evolution="Variazione da A a B",
                     appliquer="Aumentare o diminuire Y di X%", retrouver="Ritrovare il valore di partenza", inverse="Annullare un aumento o una diminuzione"),
            sens_label="Verso della variazione", sens=dict(plus="Aumento", moins="Diminuzione"),
            champs=dict(partDe=["Percentuale (X)", "Valore (Y)"], quel=["Valore (X)", "Totale (Y)"], evolution=["Valore di partenza (A)", "Valore di arrivo (B)"],
                        appliquer=["Percentuale (X)", "Valore di partenza (Y)"], retrouver=["Percentuale della variazione (X)", "Valore dopo la variazione (B)"],
                        inverse=["Percentuale della variazione (X)", ""]),
            phrases=dict(
                partDe="{a}{p} di {b} = {r}",
                quel="{a} su {b}: {r}{p}.",
                evolution=dict(haut="Da {a} a {b}: aumento di {r}{p}.", bas="Da {a} a {b}: diminuzione di {r}{p}.", egal="{a} e {b} sono uguali: nessuna variazione."),
                appliquer=dict(plus="{b} + {a}{p} = {r}", moins="{b} − {a}{p} = {r}"),
                retrouver=dict(plus="Dopo un aumento di {a}{p} si arriva a {b}: il valore di partenza era {r}.",
                               moins="Dopo una diminuzione di {a}{p} si arriva a {b}: il valore di partenza era {r}."),
                inverse=dict(plus="Per annullare un aumento di {a}{p} serve una diminuzione di {r}{p}.", moins="Per annullare una diminuzione di {a}{p} serve un aumento di {r}{p}."),
            ),
            vide="Inserisci i numeri per vedere il risultato.",
            err_nombre="Inserisci numeri validi, per esempio 12,5 o 1.234.",
            err_zero_a="Calcolo impossibile: non si può misurare una variazione a partire da 0.",
            err_zero_b="Calcolo impossibile: il totale non può essere 0.",
            err_impossible="Calcolo impossibile: una diminuzione del 100% (o una variazione che porta il valore a 0) non si può annullare.",
        ),
        nombre=dict(
            min="Minimo", max="Massimo", quantite="Quanti numeri", decimales="Decimali", unique="Senza ripetizioni", tri="Ordina dal più piccolo al più grande",
            tirer="Estrai", copier="Copia i numeri", attente="Scegli i limiti, poi premi «Estrai».", somme="Somma: {s}",
            err=dict(nombres="Inserisci un minimo e un massimo validi, per esempio 1 e 100.", quantite="Scegli da 1 a 1.000 numeri.",
                     decimales="Scegli da 0 a 6 decimali.", intervalle="Nessun numero rientra in questo intervallo con questo numero di decimali.",
                     trop_grand="Intervallo troppo grande: può contenere al massimo 4.294.967.296 valori possibili.",
                     pas_assez="Senza ripetizioni si possono estrarre solo {n} numero/i tra questi limiti: riduci la quantità o allarga l'intervallo."),
        ),
        des=dict(
            nombre="Numero di dadi", faces="Facce per dado", autre="Altro…", faces_n="{f} facce", faces_perso="Numero di facce (da 2 a 1.000)", lancer="Lancia",
            total="Totale: {t}", plage="{n}d{f}: totale possibile da {min} a {max}.", attente="Scegli i dadi, poi premi «Lancia».",
            err=dict(nombre="Scegli da 1 a 100 dadi.", faces="Scegli da 2 a 1.000 facce."),
        ),
        mdp=dict(
            longueur="Lunghezza", familles="Caratteri da usare", min="Minuscole (a-z)", maj="Maiuscole (A-Z)", chi="Cifre (0-9)", sym="Simboli (! @ # …)",
            amb="Evita i caratteri ambigui (I, l, 1, O, 0, o)", generer="Genera un'altra password", copier="Copia la password", champ="Password generata",
            entropie="Entropia: {b} bit", jeu="{k} caratteri possibili", niveaux=["Robustezza indicativa: bassa", "Robustezza indicativa: media", "Robustezza indicativa: buona", "Robustezza indicativa: molto buona"],
            statut="Password di {n} caratteri generata.",
            err=dict(familles="Seleziona almeno un tipo di caratteri.", longueur="Scegli una lunghezza da {min} a 128 caratteri.", tirage="L'estrazione non è riuscita, riprova."),
        ),
        roue=dict(
            liste="Le tue scelte, una per riga", exemple=["Pizza", "Sushi", "Hamburger", "Insalata", "Lasagne", "Gelato"], tourner="Gira la ruota",
            retirer="Togli il vincitore dalla lista prima del giro successivo", gagnant="Vincitore: {nom}", tourne="La ruota sta girando…",
            nombre="{n} scelte", trop="Vengono usate solo le prime 100 righe.", roue_label="Ruota di {n} spicchi: {liste}",
            err=dict(min="Scrivi almeno due scelte, una per riga."),
        ),
    ),
    pages=dict(
        pct=dict(
            chemin="/it/calcolatore-percentuali", nav="Percentuale",
            titre="Calcolatore di percentuali online: percentuale di, variazione, aumento",
            desc="Calcola una percentuale in un attimo: X% di Y, variazione tra due valori, aumento, diminuzione e valore di partenza. Gratis, senza registrazione.",
            h1="Calcolatore di percentuali",
            chapo="Scegli il calcolo e inserisci i numeri. Il risultato compare subito, con la frase che lo spiega.",
            carte="Percentuale di un numero, variazione, aumento e diminuzione.",
            sections=[dict(h2="I sei calcoli e le loro formule", html="""<table>
<tr><th>Calcolo</th><th>Formula</th><th>Esempio</th></tr>
<tr><td>X% di Y</td><td>Y × X ÷ 100</td><td><em class="ex">20% di 150 = 30</em></td></tr>
<tr><td>X è quanto per cento di Y</td><td>X ÷ Y × 100</td><td><em class="ex">30 è il 20% di 150</em></td></tr>
<tr><td>Variazione da A a B</td><td>(B − A) ÷ A × 100</td><td><em class="ex">da 80 a 100: +25%</em></td></tr>
<tr><td>Aumentare o diminuire Y del X%</td><td>Y × (1 ± X ÷ 100)</td><td><em class="ex">100 + 20% = 120</em></td></tr>
<tr><td>Ritrovare il valore di partenza</td><td>B ÷ (1 ± X ÷ 100)</td><td><em class="ex">120 dopo +20%: 100</em></td></tr>
<tr><td>Annullare un aumento o una diminuzione</td><td>(1 ÷ (1 ± X ÷ 100) − 1) × 100</td><td><em class="ex">+25% → −20%</em></td></tr>
</table>
<p>I numeri si possono scrivere con la virgola o con il punto (12,5 o 12.5), con o senza separatore delle migliaia (1.234,5). I risultati sono arrotondati al massimo a quattro decimali.</p>"""),
                      dict(h2="Perché +25% e poi −25% non riporta al punto di partenza", html="""<p>Una percentuale si applica sempre al valore che si ha in quel momento. 100 aumentato del 25% fa 125. Per tornare a 100 bisogna togliere 25 da 125, cioè il 20% e non il 25%. Il sesto calcolo lo fa al posto tuo.</p>
<p>Lo stesso ragionamento serve per ritrovare un prezzo prima di un rincaro o di un'imposta: un prezzo di 120 dopo un aumento del 20% valeva 100 prima, non 96.</p>""")],
            note="Il calcolo avviene nel tuo browser: i numeri che scrivi non vengono inviati. Le aliquote (imposte, sconti, interessi) le inserisci tu: controlla sempre quella che vale nel tuo caso.",
            faq=[("Come si calcola il 20% di 150?", "Moltiplica 150 per 20 e dividi per 100: 150 × 20 ÷ 100 = 30. Nel calcolatore scegli «X% di Y» e inserisci 20 e 150."),
                 ("Come si calcola la percentuale di aumento o di diminuzione tra due prezzi?", "Scegli «Variazione da A a B»: la formula è (B − A) ÷ A × 100. Da 80 a 100 l'aumento è del 25%. Da 100 a 80 la diminuzione è del 20%."),
                 ("Come si ricava il prezzo senza imposta da un prezzo imposta inclusa?", "Scegli «Ritrovare il valore di partenza», il verso «Aumento», l'aliquota e il prezzo con l'imposta. Con un'imposta del 20%, un prezzo di 120 corrisponde a 100 prima dell'imposta. L'aliquota da usare dipende dal tuo caso."),
                 ("Che cosa succede se il valore di partenza è 0?", "Una variazione a partire da 0 non ha una percentuale, perché non si può dividere per 0: il calcolatore lo segnala invece di mostrare un risultato sbagliato. Lo stesso vale per «quanto per cento di 0».")],
        ),
        nombre=dict(
            chemin="/it/numero-casuale", nav="Numero casuale",
            titre="Numero casuale: generatore di numeri a caso online",
            desc="Estrai uno o più numeri a caso tra due limiti, con o senza ripetizioni, con decimali e ordinati se vuoi. Gratis, con un'estrazione senza distorsioni.",
            h1="Numero casuale",
            chapo="Indica un minimo, un massimo e quanti numeri vuoi. Può estrarre senza ripetizioni, con i decimali, e ordinare il risultato.",
            carte="Uno o più numeri tra due limiti, senza ripetizioni se vuoi.",
            sections=[dict(h2="Un'estrazione equa", html="""<p>La casualità viene da <em class="ex">crypto.getRandomValues</em>, il generatore casuale del browser, e non da <em class="ex">Math.random</em>. Perché ogni numero abbia esattamente la stessa probabilità, l'estrazione scarta i valori che falserebbero la distribuzione (campionamento per rifiuto): i numeri piccoli non hanno il lieve vantaggio che darebbe un semplice resto di divisione.</p>
<p>Nessuna estrazione viene memorizzata o inviata: ogni clic su «Estrai» è indipendente dai precedenti.</p>"""),
                      dict(h2="Le opzioni", html="""<ul>
<li><strong>Senza ripetizioni</strong>: ogni numero esce al massimo una volta, come palline estratte da un sacchetto. Non si possono quindi chiedere più numeri di quelli che l'intervallo contiene.</li>
<li><strong>Decimali</strong>: da 0 a 6. Tra 0 e 1 con due decimali ci sono 101 valori possibili (da 0,00 a 1,00), tutti con la stessa probabilità.</li>
<li><strong>Ordina</strong>: mette i numeri in ordine crescente.</li>
</ul>
<p>Limiti: da 1 a 1.000 numeri per estrazione e un intervallo di al massimo 4.294.967.296 valori.</p>""")],
            note="Non è un'estrazione ufficiale. Per un concorso o una lotteria soggetti a regole, segui le norme che si applicano: questo strumento non le sostituisce.",
            faq=[("Questi numeri sono davvero casuali?", "Vengono dal generatore crittografico del browser (crypto.getRandomValues), pensato per non essere prevedibile. Non viene conservato alcuno storico e non viene inviato nulla."),
                 ("Come estraggo sei numeri diversi tra 1 e 49?", "Imposta 1 come minimo, 49 come massimo, 6 come quantità, poi seleziona «Senza ripetizioni» e «Ordina». È un'estrazione per gioco: non cambia le tue probabilità in un gioco d'azzardo."),
                 ("Si possono estrarre numeri decimali?", "Sì, fino a 6 decimali. Ogni valore possibile ha la stessa probabilità: tra 0 e 1 con due decimali, per esempio, ce ne sono 101."),
                 ("Perché lo strumento rifiuta di estrarre senza ripetizioni?", "Senza ripetizioni non si possono chiedere più numeri di quelli presenti nell'intervallo: 10 numeri diversi tra 1 e 6 è impossibile. Allarga l'intervallo o riduci la quantità.")],
        ),
        des=dict(
            chemin="/it/lancio-dei-dadi", nav="Lancio dei dadi",
            titre="Lancio dei dadi online: da 1 a 100 dadi, da 2 a 1.000 facce",
            desc="Lancia uno o più dadi online: d4, d6, d8, d10, d12, d20, d100 o il numero di facce che vuoi. Mostra il totale e ogni faccia ha la stessa probabilità. Gratis.",
            h1="Lancio dei dadi",
            chapo="Scegli quanti dadi e quante facce, poi lancia. Ogni faccia ha esattamente la stessa probabilità di uscire.",
            carte="Fino a 100 dadi, da 2 a 1.000 facce, con il totale.",
            sections=[dict(h2="La notazione dei dadi", html="""<p>Si scrive <em class="ex">2d6</em> per due dadi a sei facce e <em class="ex">d20</em> per un dado a venti facce. La notazione viene dai giochi di ruolo e si trova in molti giochi da tavolo.</p>
<p>Con due dadi a sei facce il totale va da 2 a 12. Il 7 è il più frequente: 6 combinazioni su 36, cioè una probabilità su 6. Il 2 e il 12 escono solo in una combinazione su 36 ciascuno.</p>"""),
                      dict(h2="Dadi equi", html="""<p>Ogni dado viene estratto con il generatore casuale del browser (<em class="ex">crypto.getRandomValues</em>), con un metodo che evita qualsiasi distorsione: tutte le facce hanno la stessa probabilità. I lanci sono indipendenti: ottenere un 6 non aumenta né diminuisce la probabilità di ottenerne un altro al lancio successivo.</p>""")],
            note="I dadi sono pensati per i giochi da tavolo, i giochi di ruolo e le piccole scelte quotidiane. Non sono un dispositivo di gioco d'azzardo certificato.",
            faq=[("I dadi sono truccati?", "No. Ogni faccia viene estratta con il generatore crittografico del browser, senza distorsioni: tutte hanno la stessa probabilità. Non viene memorizzato né inviato nulla."),
                 ("Come si lancia 2d6?", "Imposta 2 dadi e scegli 6 facce. Il totale compare insieme al risultato di ogni dado."),
                 ("Posso lanciare un dado a 20 o a 100 facce?", "Sì: ci sono d4, d6, d8, d10, d12, d20 e d100, e «Altro» permette di scegliere da 2 a 1.000 facce. Puoi lanciare fino a 100 dadi alla volta."),
                 ("Perché a volte esce lo stesso numero più volte di fila?", "Perché il caso non ha memoria: ogni lancio è indipendente. Con un dado a sei facce, due risultati uguali di seguito capitano una volta su sei.")],
        ),
        mdp=dict(
            chemin="/it/generatore-di-password", nav="Password",
            titre="Generatore di password casuali: fino a 128 caratteri",
            desc="Crea una password casuale da 4 a 128 caratteri, con l'entropia calcolata. Viene generata nel tuo browser: mai inviata, mai salvata. Gratis.",
            h1="Generatore di password",
            chapo="Imposta la lunghezza e i tipi di caratteri. La password viene creata nel tuo browser: non viene inviata né salvata.",
            carte="Una password casuale, creata nel tuo browser.",
            sections=[dict(h2="Come viene fabbricata", html="""<p>Ogni carattere è estratto a caso con <em class="ex">crypto.getRandomValues</em>, il generatore del browser pensato per la sicurezza, con un metodo che dà a tutti i caratteri la stessa probabilità. Se selezioni più tipi, il generatore ricomincia finché non sono tutti presenti, così tutte le password valide sono equiprobabili.</p>
<p>La password non viene inviata, non viene salvata e non finisce in un cookie. Sparisce quando esci dalla pagina o la ricarichi: copiala prima.</p>"""),
                      dict(h2="Che cosa significa entropia?", html="""<p>L'entropia misura l'imprevedibilità in bit. Un'estrazione tra 2<sup>n</sup> possibilità equiprobabili vale n bit: ogni bit in più raddoppia il numero di possibilità. Per una password di L caratteri estratti tra N, sono circa L × log<sub>2</sub>(N) bit. Il valore mostrato tiene conto dell'obbligo di avere tutti i tipi selezionati.</p>
<p>Ha senso solo per una password estratta a caso, come queste, non per una che inventi tu. L'etichetta da «bassa» a «molto buona» è un riferimento indicativo scelto da questo sito (meno di 40 bit, da 40 a 60, da 60 a 80, 80 e oltre), non una garanzia.</p>"""),
                      dict(h2="Qualche buona abitudine", html="""<ul>
<li>Una password diversa per ogni account, ricordata da un gestore di password.</li>
<li>La lunghezza conta più dei simboli: ogni carattere in più aumenta l'entropia.</li>
<li>La verifica in due passaggi, quando c'è, protegge anche se una password viene diffusa.</li>
</ul>""")],
            note="Questo strumento non protegge da un dispositivo infetto né da un sito che conserva male le password: fornisce solo una password difficile da indovinare.",
            faq=[("La mia password viene inviata o salvata?", "No. Viene creata nel tuo browser e non viene trasmessa a nessun server. Non viene nemmeno salvata: se chiudi o ricarichi la pagina, sparisce."),
                 ("Che lunghezza scegliere?", "Più è lunga, più l'entropia è alta: con tutti e quattro i tipi di caratteri, 16 caratteri danno circa 102 bit. Se un sito impone una lunghezza massima o rifiuta certi simboli, regola la lunghezza e deseleziona il tipo interessato."),
                 ("A che cosa serve l'opzione «evita i caratteri ambigui»?", "Toglie I, l, 1, O, 0, o e qualche segno simile, facili da confondere quando si ricopia una password a mano. L'insieme di caratteri è più piccolo e l'entropia scende un poco: aggiungi uno o due caratteri."),
                 ("La casualità usata è adatta alle password?", "Sì: il generatore crittografico del browser (crypto.getRandomValues) è fatto per questo uso, a differenza di Math.random, che non è progettato per la sicurezza.")],
        ),
        roue=dict(
            chemin="/it/ruota-della-fortuna", nav="Ruota della fortuna",
            titre="Ruota della fortuna: estrazione a sorte da una lista, online",
            desc="Scrivi i tuoi nomi o le tue scelte, uno per riga, e gira la ruota: un vincitore viene estratto a sorte in modo equo. Gratis, senza registrazione.",
            h1="Ruota della fortuna",
            chapo="Scrivi un nome o una scelta per riga, poi gira la ruota. Il vincitore è lo spicchio che si ferma sotto l'indicatore in alto.",
            carte="Estrazione a sorte da una lista di 2-100 nomi o scelte.",
            sections=[dict(h2="Come sceglie la ruota", html="""<p>Il vincitore viene estratto per primo, con il generatore casuale del browser (<em class="ex">crypto.getRandomValues</em>), in modo equo: ogni riga ha la stessa probabilità, qualunque sia la lunghezza del suo testo. L'animazione viene poi calcolata perché la ruota si fermi esattamente su quel vincitore, e il nome annunciato è quello dell'estrazione.</p>"""),
                      dict(h2="Usare la ruota", html="""<ul>
<li>Da 2 a 100 righe, una per scelta. Le righe vuote vengono ignorate.</li>
<li>Una riga scritta due volte conta due volte: ha il doppio delle probabilità.</li>
<li>«Togli il vincitore dalla lista» permette di estrarre più vincitori senza ripetizioni: al giro successivo il vincitore precedente viene tolto.</li>
<li>Se il tuo dispositivo chiede di ridurre le animazioni, la ruota mostra il risultato senza girare.</li>
</ul>""")],
            note="La ruota serve a scegliere un ristorante, formare le squadre o decidere tra amici. Non sostituisce un'estrazione supervisionata e non è adatta a lotterie o concorsi a premi soggetti a regole.",
            faq=[("La ruota è truccata?", "No. Il risultato è deciso da un'estrazione equa prima che la ruota giri; la ruota si limita a mostrarlo. Non c'è memoria delle estrazioni precedenti né alcuna impostazione nascosta."),
                 ("Quante scelte accetta la ruota?", "Da 2 a 100, una per riga. Le righe vuote vengono ignorate e oltre 100 contano solo le prime 100 righe."),
                 ("Come estraggo più vincitori senza che esca due volte lo stesso?", "Seleziona «Togli il vincitore dalla lista». Al giro successivo il vincitore precedente viene tolto dalla lista e la ruota viene ridisegnata con le altre scelte."),
                 ("Posso usarla per un concorso a premi?", "Tra amici, a scuola o per decidere qualcosa, sì. Un concorso pubblico o una lotteria seguono norme di legge che uno strumento online non sostituisce: informati su quelle che si applicano.")],
        ),
    ),
)
