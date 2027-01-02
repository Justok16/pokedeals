"""Pagine in italiano del sito (divisione in sillabe e contatore). Chiamato da build.py."""
import os, json
from html.parser import HTMLParser
import langues

class _Testo(HTMLParser):
    def __init__(self):
        super().__init__(); self.pezzi = []
    def handle_data(self, d):
        self.pezzi.append(d)

def solo_testo(t):
    p = _Testo(); p.feed(t); p.close()
    return "".join(p.pezzi)

QUI = os.path.dirname(os.path.abspath(__file__))
NAV = langues.NAVS["it"]
SCHEDE = {
 "/it": ("Divisione in sillabe", "Divide ogni parola e dice quante sillabe ha."),
 "/it/contatore-di-sillabe": ("Contatore di sillabe", "Conta le sillabe di un testo, riga per riga."),
 "/it/rimario": ("Rimario", "Trova le parole che fanno rima, con l'accento giusto."),
 langues.CARTE_COMPTEUR["it"][0]: langues.CARTE_COMPTEUR["it"][1:],
 langues.CARTE_ANAGRAMME["it"][0]: langues.CARTE_ANAGRAMME["it"][1:],
}
CSS_IT = """
.pal{white-space:nowrap}
.sep{font-style:normal;color:var(--doux);margin:0 1px}
.tipo{display:block;width:100%;font:13px/1.4 system-ui,sans-serif;color:var(--doux);margin-top:2px}
textarea.corto{min-height:96px}
"""

def strumento(etichetta, segnaposto, corto, vuoto):
    return f"""<section class="outil" aria-label="Strumento">
  <label class="champ" for="testo">{etichetta}</label>
  <textarea id="testo" class="{'corto' if corto else ''}" spellcheck="false" autocomplete="off" placeholder="{segnaposto}"></textarea>
  <div class="total" aria-live="polite">
    <span class="grand" id="totale">0</span><span id="etichetta">sillabe</span>
    <span class="menus" id="altro"></span>
  </div>
  <ol class="lignes" id="righe"></ol>
  <p class="vide" id="vuoto">{vuoto}</p>
  <div class="boutons">
    <button type="button" id="esempio">Prova un esempio</button>
    <button type="button" id="cancella">Cancella</button>
  </div>
</section>"""

REGOLE = """<section>
<h2>Come si divide una parola in sillabe</h2>
<p>Ogni sillaba contiene almeno una vocale. Per dividere bene una parola bisogna guardare due cose: quali vocali restano insieme e a quale vocale si unisce ogni consonante.</p>
<h3>Le consonanti</h3>
<table>
<thead><tr><th>Caso</th><th>Regola</th><th>Esempi</th></tr></thead>
<tbody>
<tr><td>Una consonante tra due vocali</td><td>Va con la vocale che segue.</td><td><em class="ex">ca-sa, ma-ti-ta</em></td></tr>
<tr><td>Consonanti doppie</td><td>Si dividono, una per sillaba. Vale anche per <em class="ex">cq</em>.</td><td><em class="ex">gat-to, pal-la, ac-qua</em></td></tr>
<tr><td>Gruppi con <em class="ex">l, m, n, r</em> all'inizio</td><td>La prima consonante resta con la sillaba precedente.</td><td><em class="ex">al-to, cam-po, por-ta</em></td></tr>
<tr><td><em class="ex">S</em> seguita da consonante</td><td>La <em class="ex">s</em> non si stacca mai dalla consonante che segue.</td><td><em class="ex">pa-sta, mo-stro, fi-ne-stra</em></td></tr>
<tr><td>Consonante + <em class="ex">l</em> o <em class="ex">r</em></td><td>Il gruppo resta unito e va con la vocale che segue.</td><td><em class="ex">li-bro, pa-dre, a-tle-ta</em></td></tr>
<tr><td>Digrammi e trigrammi</td><td><em class="ex">ch, gh, gn, gl, sc</em> non si dividono mai.</td><td><em class="ex">ba-gno, fi-glio, pe-sce</em></td></tr>
<tr><td>Altri gruppi</td><td>Si dividono dopo la prima consonante.</td><td><em class="ex">tec-ni-ca, rit-mo, cap-su-la</em></td></tr>
</tbody>
</table>
<h3>Le vocali: dittongo, trittongo e iato</h3>
<table>
<thead><tr><th>Caso</th><th>Regola</th><th>Esempi</th></tr></thead>
<tbody>
<tr><td>Dittongo</td><td>Una <em class="ex">i</em> o una <em class="ex">u</em> non accentata accanto a un'altra vocale resta nella stessa sillaba.</td><td><em class="ex">pie-de, fio-re, cau-sa</em></td></tr>
<tr><td>Trittongo</td><td>Tre vocali in una sola sillaba.</td><td><em class="ex">miei, tuoi, a-iuo-la</em></td></tr>
<tr><td>Iato</td><td>Due vocali tra <em class="ex">a, e, o</em> si dividono. Si dividono anche una <em class="ex">i</em> o una <em class="ex">u</em> accentata e la vocale vicina.</td><td><em class="ex">pa-e-se, po-e-ta, vi-a, pa-u-ra</em></td></tr>
</tbody>
</table>
<p class="note">Nei gruppi <em class="ex">cia, gia, scia, glia</em> la <em class="ex">i</em> di solito serve solo per il suono della consonante: <em class="ex">ca-mi-cia</em>, <em class="ex">spiag-gia</em>, <em class="ex">fa-mi-glia</em>. Quando invece la <em class="ex">i</em> porta l'accento, c'è iato: <em class="ex">far-ma-ci-a</em>, <em class="ex">bu-gi-a</em>.</p>
</section>
"""

PAGINE = [
 dict(percorso="/it", file="it/index.html", modo="dividere",
  titolo="Divisione in sillabe online: dividi le parole gratis",
  desc="Dividi in sillabe qualsiasi parola italiana all'istante. Lo strumento mostra la divisione, il numero di sillabe e le regole usate. Gratis e senza registrazione.",
  h1="Divisione in sillabe",
  intro="Scrivi una parola o una frase. Vedrai ogni parola divisa in sillabe, con il numero di sillabe.",
  strumento=strumento("Parola o frase", "Scrivi qui…", True, "Qui apparirà ogni parola divisa in sillabe."),
  corpo=REGOLE,
  faq=[
   ("Come si dividono in sillabe le doppie?", "Le consonanti doppie si separano sempre: una resta con la sillaba che precede, l'altra va con quella che segue. Per esempio <em class=\"ex\">gat-to</em>, <em class=\"ex\">mam-ma</em>, <em class=\"ex\">az-zur-ro</em>."),
   ("Come si divide una parola con la s seguita da consonante?", "La <em class=\"ex\">s</em> resta unita alla consonante che la segue e va a capo con lei: <em class=\"ex\">pa-sta</em>, <em class=\"ex\">ri-spo-sta</em>, <em class=\"ex\">a-stra-le</em>."),
   ("Come si divide «acqua» in sillabe?", "<em class=\"ex\">Ac-qua</em>. Il gruppo <em class=\"ex\">cq</em> si comporta come una doppia e si divide."),
   ("Che differenza c'è tra dittongo e iato?", "Nel dittongo due vocali stanno nella stessa sillaba (<em class=\"ex\">fio-re</em>). Nello iato stanno in due sillabe diverse (<em class=\"ex\">po-e-ta</em>, <em class=\"ex\">vi-a</em>)."),
   ("Lo strumento è affidabile?", "Applica le regole della grammatica italiana ed è stato controllato su più di trecento parole. Il punto delicato sono le parole in cui una <em class=\"ex\">i</em> o una <em class=\"ex\">u</em> porta l'accento senza che la grafia lo mostri (<em class=\"ex\">far-ma-ci-a</em>, <em class=\"ex\">pa-u-ra</em>): lo strumento conosce le più comuni, ma su parole rare può sbagliare. Per i prefissi come <em class=\"ex\">trans-</em> o <em class=\"ex\">dis-</em> segue la divisione fonetica."),
   ("Il testo che scrivo viene salvato?", "No. Tutto il calcolo avviene nel tuo browser. Il testo non viene inviato da nessuna parte."),
  ]),
 dict(percorso="/it/contatore-di-sillabe", file="it/contatore-di-sillabe.html", modo="contare",
  titolo="Contatore di sillabe online: conta le sillabe di un testo",
  desc="Incolla un testo, una canzone o una poesia: il contatore di sillabe mostra il totale e il numero di sillabe di ogni riga, con ogni parola divisa. Gratis.",
  h1="Contatore di sillabe",
  intro="Incolla una parola, una frase o un testo intero. Il totale appare subito, con il dettaglio riga per riga.",
  strumento=strumento("Il tuo testo", "Scrivi o incolla il tuo testo qui…", False, "Qui apparirà il dettaglio riga per riga, con ogni parola divisa in sillabe."),
  corpo="""<section>
<h2>A cosa serve contare le sillabe</h2>
<p><strong>Canzoni e rap.</strong> Due righe cantate sulla stessa musica hanno bisogno di un numero simile di sillabe. Il contatore permette di confrontarle a colpo d'occhio.</p>
<p><strong>Compiti di scuola.</strong> Serve per controllare una divisione in sillabe o per classificare le parole.</p>
<table>
<thead><tr><th>Sillabe</th><th>Nome</th><th>Esempio</th></tr></thead>
<tbody>
<tr><td class="n">1</td><td>Monosillabo</td><td><em class="ex">re</em></td></tr>
<tr><td class="n">2</td><td>Bisillabo</td><td><em class="ex">ca-sa</em></td></tr>
<tr><td class="n">3</td><td>Trisillabo</td><td><em class="ex">ta-vo-lo</em></td></tr>
<tr><td class="n">4</td><td>Quadrisillabo</td><td><em class="ex">te-le-fo-no</em></td></tr>
<tr><td class="n">5 o più</td><td>Polisillabo</td><td><em class="ex">au-to-mo-bi-le</em></td></tr>
</tbody>
</table>
<p class="note">Questo strumento conta le sillabe grammaticali, parola per parola. Le sillabe metriche di un verso si contano in modo diverso: due vocali vicine tra una parola e l'altra si fondono (sinalefe) e l'ultima parola può aggiungere o togliere una sillaba. Per questo un endecasillabo può avere più di undici sillabe grammaticali.</p>
</section>
""" + REGOLE,
  faq=[
   ("Come conta le sillabe lo strumento?", "Divide ogni parola secondo le regole dell'italiano (doppie, gruppi di consonanti, dittonghi e iati) e somma le sillabe di ogni riga."),
   ("Conta le sillabe grammaticali o quelle metriche?", "Le sillabe grammaticali. In un verso, le sillabe metriche possono essere di meno per effetto della sinalefe."),
   ("Come vengono contate le parole con l'apostrofo?", "La parte prima dell'apostrofo si unisce alla parola che segue: <em class=\"ex\">l'amico</em> conta tre sillabe (<em class=\"ex\">l'a-mi-co</em>)."),
   ("I numeri vengono contati?", "No. Le cifre vengono ignorate: scrivi i numeri in lettere se vuoi che siano contati."),
   ("Il testo che scrivo viene salvato?", "No. Tutto il calcolo avviene nel tuo browser. Il testo non viene inviato da nessuna parte."),
  ]),
]

LEGALE = """<section>
<h2>1. Editore del sito</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, imprenditore individuale (Francia)<br>13 rue Boitant, 16700 Ruffec, Francia<br>SIREN: 131 256 091, RCS Angoulême<br>Telefono: +33 6 87 91 02 14<br>Email: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Direttore della pubblicazione: Maximilien BOIREAU</p>
<h2>2. Hosting</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, Stati Uniti<br><a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. I tuoi dati</h2>
<p>Il testo che scrivi negli strumenti viene elaborato soltanto nel tuo browser. Non viene inviato, non viene salvato e nessuno lo legge.</p>
<p>Questo sito non ha account, moduli, pubblicità. Una misurazione del pubblico senza cookie (Cloudflare Web Analytics) conta le visite e i tempi di caricamento delle pagine; secondo Cloudflare, non segue le persone da un sito all'altro né le identifica tramite impronta digitale. Non installa alcun cookie.</p>
<p>Come ogni fornitore di hosting, Cloudflare registra dati tecnici di connessione (indirizzo IP, data, pagina richiesta) per far funzionare e proteggere il servizio.</p>
<p>Base giuridica: il legittimo interesse (articolo 6, paragrafo 1, lettera f, del GDPR) a garantire la sicurezza e il buon funzionamento del sito. Il titolare è DIG16; Cloudflare agisce come responsabile del trattamento. DIG16 non usa questi dati per identificare i visitatori né per la pubblicità. Cloudflare, società statunitense, indica di basarsi, per i trasferimenti, sulla certificazione al Data Privacy Framework UE-USA e, in mancanza, sulle clausole contrattuali tipo; la durata di conservazione dei suoi registri tecnici è stabilita da Cloudflare secondo la sua <a href="https://www.cloudflare.com/privacypolicy/" rel="nofollow noopener">informativa sulla privacy</a>. Hai diritto di accesso, rettifica, cancellazione, limitazione, portabilità e opposizione (articoli da 15 a 21 del GDPR).</p>
<p>Per qualsiasi domanda o per esercitare i tuoi diritti (accesso, rettifica, cancellazione), scrivi a <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>.</p>
<h2>4. Limiti dello strumento</h2>
<p>Le divisioni e i conteggi sono calcolati automaticamente a partire dalle regole dell'italiano. Sono indicativi e possono contenere errori su alcune parole.</p>
</section>"""

def construire(BASE, css, favicon):
    motore = open(os.path.join(QUI, "sillabe.js"), encoding="utf-8").read()
    interfaccia = open(os.path.join(QUI, "interface_it.js"), encoding="utf-8").read()
    os.makedirs("site/it", exist_ok=True)

    def pagina(p, corpo, ld, modo="", indicizzare=True):
        canon = BASE + p["percorso"]
        nav = langues.menu("it", p["percorso"])
        return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["titolo"]}</title>
<meta name="description" content="{p["desc"]}">
{'' if indicizzare else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, p["percorso"])}
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="{p["titolo"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
<style>{css}{CSS_IT}</style>
</head>
<body data-modo="{modo}">
<div class="page">
{langues.selecteur("it", p["percorso"])}
<header>
  <p class="sur">Strumento gratuito · senza registrazione</p>
  <h1>{p["h1"]}</h1>
  <p class="chapo">{p["intro"]}</p>
</header>
{nav}
<main>
{corpo}
</main>
<footer>
  <p>Strumenti gratuiti per dividere e contare le sillabe in italiano. Il calcolo avviene sul tuo dispositivo. Sito creato da <a href="https://dig16.fr/">DIG16</a>.</p>
  <p><a href="/it">Divisione in sillabe</a> · <a href="/it/contatore-di-sillabe">Contatore di sillabe</a> · <a href="/it/rimario">Rimario</a> · {langues.PIED_COMPTEURS["it"]}<a href="/it/note-legali">Note legali e privacy</a> · <a href="/" hreflang="fr" lang="fr">Français</a> · <a href="/es" hreflang="es" lang="es">Español</a> · <a href="/en" hreflang="en" lang="en">English</a></p>
</footer>
</div>
{ld}
</body>
</html>
"""
    urls = []
    for p in PAGINE:
        domande = "<section>\n<h2>Domande frequenti</h2>\n" + "".join(
            f"<details><summary>{q}</summary><p>{r}</p></details>\n" for q, r in p["faq"]) + "</section>\n"
        altre = '<section>\n<h2>Altri strumenti</h2>\n<div class="cartes">' + "".join(
            f'<a href="{c}"><strong>{t}</strong><span>{d}</span></a>' for c, (t, d) in SCHEDE.items() if c != p["percorso"]) + "</div>\n</section>\n"
        grafo = [{"@type": "WebApplication", "name": p["h1"], "url": BASE + p["percorso"], "inLanguage": "it",
                  "applicationCategory": "UtilitiesApplication", "operatingSystem": "Tutti",
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": p["desc"]},
                 {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": solo_testo(q),
                  "acceptedAnswer": {"@type": "Answer", "text": solo_testo(r)}} for q, r in p["faq"]]}]
        ld = ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False)
              + "</script>\n<script>\n" + motore + "\n</script>\n<script>" + interfaccia + "</script>")
        open("site/" + p["file"], "w", encoding="utf-8").write(pagina(p, p["strumento"] + "\n" + p["corpo"] + domande + altre, ld, p["modo"]))
        urls.append(BASE + p["percorso"])
    pl = dict(percorso="/it/note-legali", titolo="Note legali e privacy – Divisione in sillabe",
              desc="Note legali, hosting e protezione dei dati del sito.", h1="Note legali e privacy",
              intro="Ultimo aggiornamento: 30 novembre 2026.")
    open("site/it/note-legali.html", "w", encoding="utf-8").write(pagina(pl, LEGALE, "", indicizzare=False))
    return urls
