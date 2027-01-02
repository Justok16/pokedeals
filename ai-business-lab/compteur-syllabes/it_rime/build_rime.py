"""Pagine del rimario italiano: /it/rimario e le pagine statiche /it/rime-con/<parola>.

    import build_rime
    urls = build_rime.construire(BASE, css, favicon)      # da build.py, come per build_it

Scrive site/it/rimario.html, site/it/rime-con/*.html, copia rime_dict.js e LICENZA-DATI.txt in site/it/
e restituisce gli indirizzi da mettere nella sitemap.
I dati vengono da make_rime.py (rime_dict.js per lo strumento, rime_pagine.json per le pagine statiche).
"""
import os, json, shutil
from urllib.parse import quote
from html import escape
from html.parser import HTMLParser
try:
    import langues
except ImportError:                                        # usato da solo, fuori da build.py
    langues = None

QUI = os.path.dirname(os.path.abspath(__file__))
NAV = langues.NAVS["it"] if langues else [("/it", "Dividere"), ("/it/contatore-di-sillabe", "Contare"), ("/it/rimario", "Rimare")]
ACCENTI = {"à": "a", "è": "e", "é": "e", "ì": "i", "ò": "o", "ó": "o", "ù": "u"}
MINIMO_RIME = 15


class _Testo(HTMLParser):
    def __init__(self):
        super().__init__(); self.pezzi = []
    def handle_data(self, d):
        self.pezzi.append(d)


def solo_testo(t):
    p = _Testo(); p.feed(t); p.close()
    return "".join(p.pezzi)


def sigla(parola):
    """Parte dell'indirizzo: «felicità» → «felicita»."""
    return "".join(ACCENTI.get(c, c) for c in parola)


def migliaia(n):
    return "{:,}".format(n).replace(",", " ")


CSS_RIME = """
.sep{font-style:normal;color:var(--doux);margin:0 1px}
.nb{white-space:nowrap}
.cerca{display:flex;gap:8px;align-items:stretch}
.cerca input{flex:1;min-width:0;border:1.5px solid var(--trait);border-radius:12px;padding:12px 14px;background:var(--fond);color:var(--encre);font:21px/1.3 Georgia,"Times New Roman",serif}
.cerca input:focus{outline:3px solid color-mix(in srgb,var(--accent) 45%,transparent);outline-offset:1px}
.cerca button{background:var(--accent2);border-color:var(--accent2);color:var(--fond);border-radius:12px;padding:0 18px;white-space:nowrap}
.cerca button:hover{background:var(--accent);border-color:var(--accent);color:var(--fond)}
.scheda{margin-top:16px;padding-top:14px;border-top:1px dashed var(--trait)}
.scheda[hidden]{display:none}
.scheda p{margin:0 0 6px}
.div{font-family:Georgia,serif;font-size:30px;line-height:1.25;overflow-wrap:anywhere}
.sil{font:inherit;border:0;border-radius:8px;padding:1px 5px;background:transparent;color:var(--encre);border-bottom:2px dotted var(--trait);cursor:pointer}
.sil:hover{color:var(--accent);border-color:var(--accent)}
.sil.ton,span.ton{background:var(--accent2);color:var(--fond);border-bottom-color:transparent;font-weight:700;border-radius:8px;padding:1px 5px}
.dati{font-weight:600;font-size:16px}
.aiuto{color:var(--doux);font-size:14px}
.avviso{background:var(--kofond);border-radius:10px;padding:10px 12px;font-size:15px;margin:10px 0 0}
.avviso button{margin-left:6px}
.omografi{font-size:15px;color:var(--doux)}
.lett{font-family:Georgia,serif;font-size:16px;letter-spacing:.02em;padding:4px 12px;margin:2px 0}
.lett.attiva{background:var(--accent2);border-color:var(--accent2);color:var(--fond)}
.carica{display:flex;align-items:center;gap:10px;color:var(--doux);font-size:15px;margin:16px 0 0}
.giro{width:18px;height:18px;border-radius:50%;border:3px solid var(--trait);border-top-color:var(--accent);animation:giro .8s linear infinite;flex:none}
@keyframes giro{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.giro{animation:none}}
.risultati h3,.pagina-rime h3{display:flex;align-items:baseline;gap:10px;font-family:Georgia,serif;font-size:22px;margin:26px 0 2px}
.risultati h4,.pagina-rime h4{display:flex;align-items:baseline;gap:8px;font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--doux);margin:16px 0 6px}
.quante{font:700 12px system-ui,sans-serif;letter-spacing:0;background:var(--puce);color:var(--encre);border-radius:999px;padding:2px 8px}
ul.rime{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
ul.rime li{margin:0}
ul.rime a,ul.rime span{display:block;font-family:Georgia,serif;font-size:17px;line-height:1.25;text-decoration:none;color:var(--encre);background:var(--fond);border:1px solid var(--trait);border-radius:8px;padding:5px 9px;overflow-wrap:anywhere}
ul.rime a:hover{border-color:var(--accent);color:var(--accent)}
.outil ul.rime a{background:var(--fond)}
.pagina-rime ul.rime a,.pagina-rime ul.rime span{background:var(--carte)}
.pagina-rime ul.rime a{border-color:color-mix(in srgb,var(--accent2) 35%,var(--trait))}
button.altre{margin-top:10px}
.conto{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.invito{display:inline-block;background:var(--accent2);color:var(--fond);text-decoration:none;font-weight:700;border-radius:999px;padding:10px 18px;margin:6px 0}
.invito:hover{background:var(--accent)}
.briciole{font-size:14px;color:var(--doux);margin:0 0 10px}
.briciole a{color:var(--doux)}
blockquote.versi{white-space:normal}
blockquote.versi b{color:var(--accent);font-weight:700}
.indice{columns:3 150px;column-gap:18px;list-style:none;padding:0;margin:8px 0 0;font-size:16px}
.indice li{margin:0 0 5px;break-inside:avoid}
@media (max-width:520px){.div{font-size:26px}.cerca button{padding:0 14px}}
"""

STRUMENTO = """<section class="outil" id="strumento" aria-label="Rimario">
  <form id="modulo" role="search" action="/it/rimario" method="get">
    <label class="champ" for="parola">Parola o terminazione</label>
    <div class="cerca">
      <input id="parola" name="q" type="search" inputmode="text" maxlength="60" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" enterkeyhint="search" placeholder="amore, città, -ore…">
      <button type="submit">Cerca</button>
    </div>
  </form>
  <div class="scheda" id="scheda" hidden></div>
  <div class="risultati" id="risultati" aria-live="off"></div>
  <p class="conto" id="conto" role="status" aria-live="polite"></p>
  <p class="vide" id="vuoto">Scrivi una parola: appariranno le rime perfette, divise per numero di sillabe, e poi le assonanze. Per cercare una terminazione, comincia con un trattino: <em class="ex">-ore</em>, <em class="ex">-abile</em>.</p>
  <div class="boutons">
    <button type="button" id="esempio">Prova un esempio</button>
    <button type="button" id="cancella">Cancella</button>
  </div>
  <noscript><p class="avviso">Il rimario ha bisogno di JavaScript. Le pagine «rime con…» elencate più in basso funzionano anche senza.</p></noscript>
</section>"""


def corpo_rimario(n_parole, pagine):
    indice = "".join(f'<li><a href="/it/rime-con/{sigla(p["parola"])}">{escape(p["parola"])}</a></li>' for p in sorted(pagine, key=lambda x: sigla(x["parola"])))
    return f"""<section>
<h2>Che cos'è una rima</h2>
<p>Due parole fanno rima quando hanno gli stessi suoni dalla vocale tonica, cioè quella su cui cade l'accento, fino alla fine: <em class="ex">am<b>ore</b></em> e <em class="ex">dol<b>ore</b></em>, <em class="ex">v<b>ita</b></em> e <em class="ex">smarr<b>ita</b></em>. Quello che viene prima dell'accento non conta: <em class="ex">cu<b>ore</b></em> rima con <em class="ex">am<b>ore</b></em>, anche se una parola ha due sillabe e l'altra tre.</p>
<p>Per questo non basta guardare le ultime lettere. <em class="ex">Tavolo</em> e <em class="ex">solo</em> finiscono tutte e due in <em class="ex">-olo</em>, ma non rimano: in <em class="ex">t<b>à</b>volo</em> l'accento cade sulla <em class="ex">a</em>, e la rima è <em class="ex">-avolo</em>, come in <em class="ex">diavolo</em> e <em class="ex">cavolo</em>. In <em class="ex">s<b>o</b>lo</em> cade sulla <em class="ex">o</em>, e la rima è <em class="ex">-olo</em>, come in <em class="ex">volo</em> e <em class="ex">usignolo</em>. L'italiano scrive l'accento soltanto quando cade sull'ultima sillaba (<em class="ex">città</em>, <em class="ex">perché</em>). Negli altri casi bisogna conoscerlo. Il rimario lo conosce per {migliaia(n_parole)} parole.</p>

<h3>Rima perfetta, assonanza e consonanza</h3>
<table>
<thead><tr><th>Nome</th><th>Che cosa coincide dalla vocale tonica in poi</th><th>Esempi</th></tr></thead>
<tbody>
<tr><td>Rima perfetta</td><td>Tutti i suoni, vocali e consonanti.</td><td><em class="ex">amore – dolore</em>, <em class="ex">tanto – pianto</em></td></tr>
<tr><td>Assonanza</td><td>Le vocali. Le consonanti cambiano.</td><td><em class="ex">amore – sole</em>, <em class="ex">frasca – rimasta</em></td></tr>
<tr><td>Consonanza</td><td>Le consonanti. Le vocali cambiano, a cominciare da quella tonica.</td><td><em class="ex">canto – vento</em>, <em class="ex">stella – colla</em></td></tr>
</tbody>
</table>
<p>Assonanza e consonanza si chiamano anche rime imperfette. Pascoli chiude <em>Lavandare</em> con una rima perfetta intrecciata a un'assonanza:</p>
<blockquote class="versi">Il vento soffia e nevica la fr<b>asca</b>,<br>e tu non torni ancora al tuo pa<b>ese</b>!<br>quando partisti, come son rim<b>asta</b>!<br>come l'aratro in mezzo alla magg<b>ese</b>.<cite>Giovanni Pascoli, Lavandare (Myricae)</cite></blockquote>
<p><em class="ex">Paese</em> e <em class="ex">maggese</em> rimano. <em class="ex">Frasca</em> e <em class="ex">rimasta</em> hanno le stesse vocali, <em class="ex">a-a</em>, ma consonanti diverse: è un'assonanza.</p>

<h3>Rima piana, tronca e sdrucciola</h3>
<p>Il nome della rima dipende dalla posizione dell'accento nelle parole che rimano.</p>
<p><strong>Rima piana.</strong> L'accento cade sulla penultima sillaba. È il caso più frequente, perché la maggior parte delle parole italiane è piana. Sono piane le rime che aprono la <em>Divina Commedia</em>:</p>
<blockquote class="versi">Nel mezzo del cammin di nostra v<b>ita</b><br>mi ritrovai per una selva osc<b>ura</b>,<br>ché la diritta via era smarr<b>ita</b>.<cite>Dante Alighieri, Inferno, I, 1-3</cite></blockquote>
<p><em class="ex">Oscura</em> resta in sospeso e torna nella terzina seguente, con <em class="ex">dura</em> e <em class="ex">paura</em>: è la terza rima, o rima incatenata, con schema ABA BCB CDC.</p>
<p><strong>Rima tronca.</strong> L'accento cade sull'ultima sillaba: <em class="ex">città – libertà</em>, <em class="ex">partì – così</em>. Manzoni chiude con una parola tronca ogni strofa del <em>Cinque maggio</em>, e le strofe rimano a coppie: la prima finisce con <em class="ex">la terra al nunzio sta</em>, la seconda con <em class="ex">a calpestar verrà</em>.</p>
<p><strong>Rima sdrucciola.</strong> L'accento cade sulla terzultima sillaba. La rima comprende allora tre sillabe, ed è più difficile da trovare:</p>
<blockquote class="versi">Ora cen porta l'un de' duri m<b>argini</b>;<br>e 'l fummo del ruscel di sopra aduggia,<br>sì che dal foco salva l'acqua e li <b>argini</b>.<cite>Dante Alighieri, Inferno, XV, 1-3</cite></blockquote>

<h3>Le rime dei classici</h3>
<p>Il sonetto che apre il <em>Canzoniere</em> ha le quartine a rima incrociata, ABBA:</p>
<blockquote class="versi">Voi ch'ascoltate in rime sparse il su<b>ono</b><br>di quei sospiri ond'io nudriva 'l c<b>ore</b><br>in sul mio primo giovenile err<b>ore</b><br>quand'era in parte altr'uom da quel ch'i' s<b>ono</b>,<cite>Francesco Petrarca, Canzoniere, I, 1-4</cite></blockquote>
<p><em class="ex">Suono</em> rima con <em class="ex">sono</em>: la rima parte dalla vocale tonica, che in <em class="ex">suono</em> è la <em class="ex">o</em>. La <em class="ex">u</em> che la precede non ne fa parte.</p>
<p>Nel <em>X Agosto</em> di Pascoli la rima è alternata, ABAB:</p>
<blockquote class="versi">San Lorenzo, io lo so perché t<b>anto</b><br>di stelle per l'aria tranqu<b>illa</b><br>arde e cade, perché sì gran pi<b>anto</b><br>nel concavo cielo sfav<b>illa</b>.<cite>Giovanni Pascoli, X Agosto (Myricae)</cite></blockquote>
<p>Leopardi, nei <em>Canti</em>, usa spesso la rima senza uno schema fisso. In <em>A Silvia</em> le rime tornano dove il poeta le vuole: nella prima strofa <em class="ex">fuggitivi</em> rima con <em class="ex">salivi</em>, mentre altri versi restano senza rima. <em>L'infinito</em>, invece, è in endecasillabi sciolti: non ha rime.</p>
</section>

<section>
<h2>Come si cerca una rima</h2>
<p><strong>1. Scrivi la parola.</strong> Il rimario la divide in sillabe, mostra la sillaba tonica e dice se la parola è tronca, piana o sdrucciola. Sotto trovi la terminazione di rima, per esempio <em class="ex">-ore</em> per <em class="ex">amore</em>.</p>
<p><strong>2. Leggi le rime perfette.</strong> Sono divise per numero di sillabe, così scegli subito una parola della lunghezza che ti serve per il verso. In ogni gruppo le parole più comuni vengono prima. Il pulsante «Mostra altre» apre il resto dell'elenco.</p>
<p><strong>3. Se le rime sono poche, guarda le assonanze.</strong> Vanno bene per una canzone o per un testo rap, dove la rima perfetta non è obbligatoria.</p>
<p><strong>4. Tocca una parola dell'elenco</strong> per cercare le sue rime: ti serve quando vuoi cambiare la parola in fine di verso.</p>
<p><strong>Parole che si leggono in due modi.</strong> <em class="ex">Ancora</em> è un avverbio (<em class="ex">ancóra</em>, rima con <em class="ex">ora</em>) e un nome (<em class="ex">àncora</em>, che con <em class="ex">ora</em> non rima). Quando una parola ha più letture, il rimario te le propone e tu scegli.</p>
<p><strong>Terminazioni.</strong> Se scrivi <em class="ex">-ore</em>, <em class="ex">-abile</em> o <em class="ex">-zione</em>, con il trattino davanti, ottieni le parole che finiscono così.</p>
<p class="note">Se scrivi una parola che il rimario non conosce (un nome proprio, una parola nuova o molto rara), l'accento viene supposto: sull'ultima sillaba se la parola finisce con una vocale accentata, altrimenti sulla penultima. Il rimario te lo segnala. Se la parola è sdrucciola, tocca la sillaba giusta e le rime si aggiornano.</p>
</section>

<section>
<h2>Rime con le parole più cercate</h2>
<p>Per le parole più usate nelle poesie, nelle canzoni e nei biglietti di auguri c'è una pagina già pronta, con le rime scritte per esteso.</p>
<ul class="indice">{indice}</ul>
</section>

<section>
<h2>Da dove vengono le parole</h2>
<p>Il rimario contiene {migliaia(n_parole)} forme italiane: nomi, aggettivi, avverbi e verbi coniugati. La posizione dell'accento viene dal <a href="https://en.wiktionary.org/" rel="nofollow">Wiktionary</a>, attraverso l'estratto pubblicato da <a href="https://kaikki.org/dictionary/Italian/" rel="nofollow">kaikki.org</a>. L'ordine delle parole, dalle più comuni alle più rare, viene dalle liste di frequenza <a href="https://github.com/hermitdave/FrequencyWords" rel="nofollow">FrequencyWords</a> di Hermit Dave, ricavate dai sottotitoli di OpenSubtitles. I dati sono distribuiti con licenza CC BY-SA 4.0: <a href="/it/LICENZA-DATI.txt">fonti, attribuzioni e modifiche</a>.</p>
<p>Sono stati esclusi i nomi propri, le parole straniere non adattate, le sigle, le forme molto rare e le parole volgari. Su un campione di 300 parole prese a caso e rilette una per una non abbiamo trovato accenti sbagliati. Con decine di migliaia di parole qualche errore resta di sicuro: se una rima non ti convince, leggila ad alta voce.</p>
</section>
"""


FAQ = [
 ("Che cos'è una rima perfetta?", "È l'identità di tutti i suoni di due parole dalla vocale tonica in poi: <em class=\"ex\">amore</em> e <em class=\"ex\">dolore</em>, <em class=\"ex\">città</em> e <em class=\"ex\">libertà</em>. Ciò che precede la vocale tonica può essere diverso."),
 ("Perché «tavolo» non fa rima con «solo»?", "Perché l'accento cade in punti diversi. <em class=\"ex\">Tavolo</em> è una parola sdrucciola (<em class=\"ex\">tà-vo-lo</em>) e rima con <em class=\"ex\">diavolo</em> e <em class=\"ex\">cavolo</em>. <em class=\"ex\">Solo</em> è piana (<em class=\"ex\">só-lo</em>) e rima con <em class=\"ex\">volo</em>. Avere le stesse lettere alla fine non basta."),
 ("Il rimario distingue la e e la o aperte da quelle chiuse?", "No. <em class=\"ex\">Cuòre</em>, con la <em class=\"ex\">o</em> aperta, è dato in rima con <em class=\"ex\">amóre</em>, che ha la <em class=\"ex\">o</em> chiusa. La tradizione poetica italiana ha sempre ammesso queste rime: Petrarca fa rimare <em class=\"ex\">suono</em> con <em class=\"ex\">sono</em>. Allo stesso modo il rimario non distingue la <em class=\"ex\">s</em> e la <em class=\"ex\">z</em> sorde da quelle sonore, che la scrittura non separa."),
 ("Che differenza c'è tra rima e assonanza?", "Nella rima coincidono vocali e consonanti dalla vocale tonica in poi (<em class=\"ex\">amore – cuore</em>). Nell'assonanza coincidono solo le vocali (<em class=\"ex\">amore – sole</em>). Il rimario mostra prima le rime perfette e poi le assonanze."),
 ("Che cosa sono le parole tronche, piane e sdrucciole?", "Sono tronche le parole con l'accento sull'ultima sillaba (<em class=\"ex\">città</em>), piane quelle con l'accento sulla penultima (<em class=\"ex\">amore</em>), sdrucciole quelle con l'accento sulla terzultima (<em class=\"ex\">tavolo</em>). Una parola rima solo con parole dello stesso tipo."),
 ("Che cosa succede se scrivo una parola che il rimario non conosce?", "L'accento viene supposto sulla penultima sillaba, oppure sull'ultima se la parola finisce con una vocale accentata. Un avviso te lo dice. Puoi spostare l'accento toccando un'altra sillaba, per esempio se la parola è sdrucciola."),
 ("Le parole che scrivo vengono salvate?", "No. La ricerca avviene nel tuo browser, con un elenco di parole scaricato una sola volta. Quello che scrivi non viene inviato da nessuna parte."),
]

TIPI = {"monosillabo": "monosillabo", "tronca": "parola tronca", "piana": "parola piana", "sdrucciola": "parola sdrucciola",
        "bisdrucciola": "parola bisdrucciola"}
DOVE = {"monosillabo": "ha una sola sillaba", "tronca": "ha l'accento sull'ultima sillaba", "piana": "ha l'accento sulla penultima sillaba",
        "sdrucciola": "ha l'accento sulla terzultima sillaba", "bisdrucciola": "ha l'accento sulla quartultima sillaba"}


def elenco_it(parole):
    """«a, b e c»"""
    parole = list(parole)
    if len(parole) < 2:
        return "".join(parole)
    return ", ".join(parole[:-1]) + " e " + parole[-1]


def construire(BASE, css, favicon):
    dati = json.load(open(os.path.join(QUI, "rime_pagine.json"), encoding="utf-8"))
    pagine = [p for p in dati["pagine"] if p["totale"] >= MINIMO_RIME]
    con_pagina = {p["parola"]: "/it/rime-con/" + sigla(p["parola"]) for p in pagine}
    n_parole = dati["parole"]
    motore = open(os.path.join(QUI, "..", "it", "sillabe.js"), encoding="utf-8").read()
    rimario = open(os.path.join(QUI, "rimario.js"), encoding="utf-8").read()
    interfaccia = open(os.path.join(QUI, "interface_rime.js"), encoding="utf-8").read()
    os.makedirs("site/it/rime-con", exist_ok=True)
    shutil.copyfile(os.path.join(QUI, "rime_dict.js"), "site/it/rime_dict.js")
    shutil.copyfile(os.path.join(QUI, "LICENZA-DATI.txt"), "site/it/LICENZA-DATI.txt")
    # l'indirizzo cambia quando cambiano i dati: il browser non tiene mai una copia vecchia
    url_dati = "/it/rime_dict.js?v=" + dati["impronta"]

    if langues:
        langues.RIMES["it"] = dict(con_pagina)

    def pagina(percorso, titolo, desc, h1, intro, corpo, ld, attributi="", sopra="", per_parola=False):
        # per_parola: pagina «rime con X». Lo stile del sito arriva da /commun.css (in cache) e il menu è quello leggero.
        canon = BASE + percorso
        stile = langues.style_mot(CSS_RIME) if per_parola and langues else "<style>%s%s</style>" % (css, CSS_RIME)
        og_desc = "" if per_parola else '<meta property="og:description" content="%s">' % escape(desc)
        nav = langues.menu_leger("it", percorso) if per_parola and langues else langues.menu("it", percorso) if langues else '<nav class="outils" aria-label="Strumenti">' + "".join(
            f'<a href="{c}"' + (' aria-current="page"' if c == percorso else "") + f">{n}</a>" for c, n in NAV) + "</nav>"
        alt = langues.hreflang(BASE, percorso) if langues else ""
        return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titolo)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canon}">
{alt}
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="Syllabeo">
<meta property="og:title" content="{escape(titolo)}">
{og_desc}
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
{stile}
</head>
<body{attributi}>
<div class="page">
{langues.selecteur("it", percorso) if langues else ""}
<header>
  {sopra}<p class="sur">Strumento gratuito · senza registrazione</p>
  <h1>{h1}</h1>
  <p class="chapo">{intro}</p>
</header>
{nav}
<main>
{corpo}
</main>
<footer>
  <p>Strumenti gratuiti per dividere e contare le sillabe in italiano. Il calcolo avviene sul tuo dispositivo. Sito creato da <a href="https://dig16.fr/">DIG16</a>.</p>
  <p><a href="/it">Divisione in sillabe</a> · <a href="/it/contatore-di-sillabe">Contatore di sillabe</a> · <a href="/it/rimario">Rimario</a> · {langues.PIED_COMPTEURS["it"] if langues else ""}<a href="/it/note-legali">Note legali e privacy</a> · <a href="/" hreflang="fr" lang="fr">Français</a> · <a href="/es" hreflang="es" lang="es">Español</a> · <a href="/en" hreflang="en" lang="en">English</a></p>
  <p>Parole e accenti del rimario: <a href="https://en.wiktionary.org/" rel="nofollow">Wiktionary</a> (via kaikki.org) e <a href="https://github.com/hermitdave/FrequencyWords" rel="nofollow">FrequencyWords</a>, licenza CC BY-SA 4.0. <a href="/it/LICENZA-DATI.txt">Dettagli</a>.</p>
</footer>
</div>
{ld}
</body>
</html>
"""

    def ld(grafo):
        return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False).replace("</", "<\\/") + "</script>"

    urls = []
    # ---------- /it/rimario
    titolo = "Rimario italiano online: trova le rime di ogni parola"
    desc = ("Rimario italiano gratuito: scrivi una parola e trova rime perfette e assonanze, per numero di sillabe. "
            f"{migliaia(n_parole)} parole con l'accento giusto. Senza registrazione.")
    domande = "<section>\n<h2>Domande frequenti</h2>\n" + "".join(
        f"<details><summary>{q}</summary><p>{r}</p></details>\n" for q, r in FAQ) + "</section>\n"
    altre = ('<section>\n<h2>Altri strumenti</h2>\n<div class="cartes">'
             '<a href="/it"><strong>Divisione in sillabe</strong><span>Divide ogni parola e dice quante sillabe ha.</span></a>'
             '<a href="/it/contatore-di-sillabe"><strong>Contatore di sillabe</strong><span>Conta le sillabe di un testo, riga per riga.</span></a>'
             "</div>\n</section>\n")
    grafo = [{"@type": "WebApplication", "name": "Rimario italiano", "url": BASE + "/it/rimario", "inLanguage": "it",
              "applicationCategory": "UtilitiesApplication", "operatingSystem": "Tutti",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": desc},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": solo_testo(q),
              "acceptedAnswer": {"@type": "Answer", "text": solo_testo(r)}} for q, r in FAQ]}]
    script = ld(grafo) + "\n<script>\n" + motore + "\n</script>\n<script>\n" + rimario + "\n</script>\n<script>" + interfaccia + "</script>"
    html = pagina("/it/rimario", titolo, desc, "Rimario italiano",
                  "Scrivi una parola: trovi le rime perfette, divise per numero di sillabe, e le assonanze. Il rimario conosce l'accento di "
                  + migliaia(n_parole) + " parole.",
                  STRUMENTO + "\n" + corpo_rimario(n_parole, pagine) + domande + altre, script,
                  f' data-rime="{url_dati}" data-parole="{migliaia(n_parole)}"')
    open("site/it/rimario.html", "w", encoding="utf-8").write(html)
    urls.append(BASE + "/it/rimario")

    # ---------- /it/rime-con/<parola>
    def voce(w):
        if w in con_pagina:
            return f'<li><a href="{con_pagina[w]}">{escape(w)}</a></li>'
        return f"<li><span>{escape(w)}</span></li>"

    ordinate = sorted(pagine, key=lambda x: sigla(x["parola"]))
    def pagina_parola(i, p, tetto=None):
        """tetto: massimo di parole mostrate per gruppo (pagine troppo pesanti; il resto è nel rimario)."""
        w = p["parola"]
        percorso = con_pagina[w]
        esempi = []
        for g in p["gruppi"]:                                   # due esempi per gruppo, dai più corti
            esempi += g["parole"][:2]
        esempi = esempi[:5]
        nel_rimario = "/it/rimario?q=" + quote(w)
        tot = p["totale"]
        marcate = "-".join(("<span class=\"ton\">%s</span>" % escape(s)) if j == p["tonica"] else escape(s) for j, s in enumerate(p["sillabe"]))
        titolo = f"Rime con {w}: {migliaia(tot)} parole che fanno rima in -{p['chiave']}"
        desc = (f"Le rime con «{w}»: {elenco_it(esempi)}… {migliaia(tot)} rime perfette in -{p['chiave']} e le assonanze. "
                f"{w.capitalize()} è una {TIPI[p['tipo']]}: {'-'.join(p['sillabe'])}.")
        for quanti in (4, 3, 2):                       # descrizione di 160 caratteri al massimo
            if len(desc) <= 160:
                break
            desc = (f"Le rime con «{w}»: {elenco_it(esempi[:quanti])}… {migliaia(tot)} rime perfette in -{p['chiave']} e le assonanze. "
                    f"{w.capitalize()} è una {TIPI[p['tipo']]}.")
        blocchi = [f"""<section class="outil pagina-info" aria-label="La parola">
  <div class="scheda" style="margin-top:0;padding-top:0;border-top:0">
    <p class="div">{marcate}</p>
    <p class="dati">{len(p["sillabe"])} {"sillaba" if len(p["sillabe"]) == 1 else "sillabe"} · {TIPI[p["tipo"]]} · rima in -{escape(p["chiave"])}</p>
    <p class="aiuto"><em class="ex">{escape(w.capitalize())}</em> {DOVE[p["tipo"]]}. Fa rima con le parole che finiscono in <em class="ex nb">-{escape(p["chiave"])}</em> a partire dalla vocale tonica.</p>
  </div>
  <p style="margin:12px 0 0"><a class="invito" href="{nel_rimario}">Apri «{escape(w)}» nel rimario</a></p>
{langues.lien_syllabes("it", w) if langues else ""}</section>
<section class="pagina-rime">
<h2>Rime perfette con «{escape(w)}»</h2>
<p>{migliaia(tot)} {"parola fa" if tot == 1 else "parole fanno"} rima con <em class="ex">{escape(w)}</em>. Sono divise per numero di sillabe; in ogni gruppo le più comuni vengono prima.</p>"""]
        for g in p["gruppi"]:
            n = g["n"]
            mostrate = g["parole"][:tetto]
            blocchi.append(f'<h4>{n} {"sillaba" if n == 1 else "sillabe"}<span class="quante">{migliaia(g["totale"])}</span></h4>\n<ul class="rime">'
                           + "".join(voce(x) for x in mostrate) + "</ul>")
            if g["totale"] > len(mostrate):
                blocchi.append(f'<p class="aiuto">Sono le {len(mostrate)} più comuni su {migliaia(g["totale"])}. '
                               f'<a href="{nel_rimario}">Vedi tutte le rime di {n} sillabe nel rimario</a>.</p>')
        blocchi.append("</section>")
        if p["assonanze"]:
            blocchi.append(f"""<section class="pagina-rime">
<h2>Assonanze con «{escape(w)}»</h2>
<p>Queste parole hanno le stesse vocali di <em class="ex">{escape(w)}</em> dalla sillaba tonica in poi, ma consonanti diverse. Non sono rime perfette: vanno bene dove basta un'eco, come in molte canzoni.</p>
<ul class="rime">{"".join(voce(x) for x in p["assonanze"])}</ul>
{f'<p class="aiuto">Sono le {len(p["assonanze"])} più comuni su {migliaia(p["totaleAssonanze"])}. <a href="{nel_rimario}">Vedi le altre nel rimario</a>.</p>' if p["totaleAssonanze"] > len(p["assonanze"]) else ""}
</section>""")
        vicine = [ordinate[(i + d) % len(ordinate)] for d in (1, 2, 3, 4, 5, 6, -1, -2, -3, -4)]
        stesse = [q for q in ordinate if q["chiave"] == p["chiave"] and q["parola"] != w]
        visti, altre_p = set(), []
        for q in stesse + vicine:
            if q["parola"] not in visti and q["parola"] != w:
                visti.add(q["parola"]); altre_p.append(q)
        blocchi.append('<section>\n<h2>Altre rime</h2>\n<ul class="indice">' + "".join(
            f'<li><a href="{con_pagina[q["parola"]]}">Rime con {escape(q["parola"])}</a></li>' for q in altre_p[:12])
            + '</ul>\n<p style="margin-top:14px">Cerchi un\'altra parola? <a href="/it/rimario">Apri il rimario italiano</a>: conosce l\'accento di '
            + migliaia(n_parole) + " parole.</p>\n</section>")
        briciole = [{"@type": "ListItem", "position": 1, "name": "Strumenti in italiano", "item": BASE + "/it"},
                    {"@type": "ListItem", "position": 2, "name": "Rimario", "item": BASE + "/it/rimario"},
                    {"@type": "ListItem", "position": 3, "name": "Rime con " + w, "item": BASE + percorso}]
        sopra = f'<p class="briciole"><a href="/it/rimario">Rimario</a> › Rime con {escape(w)}</p>\n  '
        return percorso, pagina(percorso, titolo, desc, f"Rime con «{escape(w)}»",
                      f"{migliaia(tot)} rime perfette in <em class=\"ex nb\">-{escape(p['chiave'])}</em>, divise per numero di sillabe, e le assonanze più comuni.",
                      "\n".join(blocchi), ld([{"@type": "BreadcrumbList", "itemListElement": briciole}]), sopra=sopra, per_parola=True)

    for i, p in enumerate(ordinate):
        percorso, html = pagina_parola(i, p)
        for tetto in (45, 35, 25, 16):                 # pagina troppo pesante: elenchi più corti
            if len(html.encode("utf-8")) <= 24000:
                break
            percorso, html = pagina_parola(i, p, tetto)
        open("site" + percorso + ".html", "w", encoding="utf-8").write(html)
        urls.append(BASE + percorso)
    return urls
