"""Diccionario de rimas en español: página de la herramienta y páginas «rimas con X».

Uso, desde build.py (después de las páginas españolas):
    sys.path.insert(0, "es_rimas")
    import build_rimas
    urls += build_rimas.construire(BASE, css, favicon)

Escribe site/es/diccionario-de-rimas.html, site/es/rimas-con/<palabra>.html, y copia rimas_dict.js
(lista de palabras, cargada por la página después de mostrarse) y LICENCIA-DATOS.txt en site/es/.
Los datos de las páginas «rimas con» vienen de paginas.json (node es_rimas/make_paginas.js).
"""
import os, sys, json, shutil, hashlib, html, urllib.parse

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "es"))
sys.path.insert(0, os.path.join(AQUI, ".."))
import langues
from build_es import CSS_ES, TARJETAS, texto_solo

RUTA = "/es/diccionario-de-rimas"
NAV = langues.NAVS["es"]

CSS_RIMAS = """
.buscador input{display:block;width:100%;border:1.5px solid var(--trait);border-radius:12px;padding:12px 14px;background:var(--fond);color:var(--encre);font:22px/1.4 Georgia,"Times New Roman",serif}
.buscador input:focus{outline:3px solid color-mix(in srgb,var(--accent) 45%,transparent);outline-offset:1px}
.ficha{margin-top:16px;padding-top:14px;border-top:1px dashed var(--trait)}
.ficha[hidden],.pestanas[hidden],.vide[hidden]{display:none}
.ficha .palabra{font:700 36px/1.15 Georgia,"Times New Roman",serif;margin:0 0 8px;color:var(--accent2);overflow-wrap:anywhere}
.ficha .palabra strong{color:var(--accent)}
.datos{display:flex;flex-wrap:wrap;gap:6px;margin:0}
.datos span{background:var(--puce);border-radius:999px;padding:3px 11px;font-size:14px;font-weight:600}
.estado{margin:12px 0 0;font-size:15px;color:var(--doux)}
.estado:empty{display:none}
.estado.fallo{color:var(--accent);font-weight:600}
.estado.espera::before{content:"";display:inline-block;width:12px;height:12px;border:2px solid var(--trait);border-top-color:var(--accent);border-radius:50%;margin-right:8px;vertical-align:-1px;animation:gira .8s linear infinite}
@keyframes gira{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.estado.espera::before{animation:none}}
.pestanas{display:flex;gap:8px;margin:16px 0 0}
.pestanas button{flex:1;border-radius:12px;padding:10px 8px;font-size:16px}
.pestanas button[aria-selected=true]{background:var(--accent2);border-color:var(--accent2);color:var(--fond)}
.pestanas small,.grupo h3 small{font-weight:400;opacity:.8;letter-spacing:0}
.leyenda{font-size:15px;color:var(--doux);margin:14px 0 0}
.grupo h3{font-size:14px;text-transform:uppercase;letter-spacing:.06em;color:var(--doux);margin:18px 0 8px;display:flex;align-items:baseline;gap:8px}
ul.rimas{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
ul.rimas li.t,ul.rimas button{font:400 17px/1.3 Georgia,"Times New Roman",serif;background:var(--puce);border:1px solid transparent;border-radius:999px;padding:4px 11px;color:var(--encre);overflow-wrap:anywhere;text-align:left}
ul.rimas button:hover{border-color:var(--accent);color:var(--accent)}
button.mas{margin-top:10px}
.resto{font-size:15px;color:var(--doux);margin:8px 0 0}
.miga{font-size:14px;color:var(--doux);margin:0 0 14px}
.miga a{color:var(--doux)}
a.boton{display:inline-block;background:var(--accent2);color:var(--fond);border-radius:999px;padding:10px 18px;font-weight:700;text-decoration:none;margin:4px 8px 4px 0}
a.boton.claro{background:transparent;color:var(--encre);border:1.5px solid var(--trait)}
ul.enlaces{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
ul.enlaces a{display:block;text-decoration:none;color:var(--encre);border:1.5px solid var(--trait);border-radius:999px;padding:5px 13px;font-size:16px}
ul.enlaces a:hover{border-color:var(--accent);color:var(--accent)}
blockquote strong{color:var(--accent)}
.tabla{overflow-x:auto}
"""

HERRAMIENTA = """<section class="outil" aria-label="Herramienta">
  <form class="buscador" id="buscador" role="search" action="#">
    <label class="champ" for="palabra">Palabra o terminación</label>
    <input id="palabra" name="q" type="text" inputmode="text" enterkeyhint="search" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" maxlength="60" placeholder="corazón, luna, -ente…">
  </form>
  <label class="case"><input type="checkbox" id="seseo"><span>Rimar con seseo: <em class="ex">z</em> y <em class="ex">c</em> suenan como <em class="ex">s</em> (<em class="ex">casa</em> rima con <em class="ex">caza</em>).</span></label>
  <div class="ficha" id="ficha" aria-live="polite" hidden></div>
  <p class="estado" id="estado" role="status"></p>
  <div class="pestanas" id="pestanas" role="group" aria-label="Tipo de rima" hidden>
    <button type="button" id="tab-consonantes" aria-selected="true">Consonantes</button>
    <button type="button" id="tab-asonantes" aria-selected="false">Asonantes</button>
  </div>
  <div id="resultados"></div>
  <p class="vide" id="vacio">Escribe una palabra y verás sus rimas consonantes y asonantes, ordenadas por número de sílabas. Las palabras más corrientes salen primero.</p>
  <div class="boutons">
    <button type="button" id="ejemplo">Probar un ejemplo</button>
    <button type="button" id="borrar">Borrar</button>
  </div>
  <noscript><p class="note">La herramienta necesita JavaScript. Sin él, puedes consultar las páginas de rimas preparadas, más abajo.</p></noscript>
</section>"""


def num(n):
    """Número a la española: sin separador hasta 9999, espacio fino a partir de 10 000."""
    s = str(n)
    if n < 10000:
        return s
    trozos = []
    while s:
        trozos.insert(0, s[-3:]); s = s[:-3]
    return " ".join(trozos)


def cuerpo_principal(total, paginas):
    indice = "".join('<li><a href="/es/rimas-con/%s">%s</a></li>' % (p["slug"], html.escape(p["palabra"])) for p in sorted(paginas, key=lambda p: p["slug"]))
    return f"""<section>
<h2>Qué es la rima</h2>
<p>Dos versos riman cuando sus finales suenan igual <strong>a partir de la última vocal acentuada</strong>. Esa vocal es la vocal tónica de la última palabra del verso: en <em class="ex">corazón</em> es la <em class="ex">ó</em>; en <em class="ex">cielo</em>, la <em class="ex">e</em>; en <em class="ex">pájaro</em>, la primera <em class="ex">a</em>. Lo que va antes no cuenta.</p>
<h3>Rima consonante</h3>
<p>Coinciden todos los sonidos, vocales y consonantes, desde la vocal tónica. <em class="ex">Cielo</em> rima en consonante con <em class="ex">hielo</em>, <em class="ex">pañuelo</em> y <em class="ex">consuelo</em>: las cuatro terminan en <em class="ex">-elo</em>.</p>
<blockquote>Cerrar podrá mis ojos la postr<strong>era</strong><br>sombra que me llevare el blanco d<strong>ía</strong>,<br>y podrá desatar esta alma m<strong>ía</strong><br>hora a su afán ansioso lisonj<strong>era</strong>;<cite>Francisco de Quevedo, «Amor constante más allá de la muerte». El primer verso rima con el cuarto (-era) y el segundo con el tercero (-ía).</cite></blockquote>
<h3>Rima asonante</h3>
<p>Coinciden solo las vocales desde la vocal tónica; las consonantes pueden cambiar. <em class="ex">Casa</em> rima en asonante con <em class="ex">cama</em>, <em class="ex">rama</em> y <em class="ex">alba</em>: todas tienen las vocales <em class="ex">a-a</em>. Es la rima de los romances, donde riman los versos pares y los impares quedan sueltos.</p>
<blockquote>—¡Abenámar, Abenámar,<br>moro de la morer<strong>í</strong><strong>a</strong>,<br>el día que tú naciste<br>grandes señales hab<strong>í</strong><strong>a</strong>!<br>Estaba la mar en calma,<br>la luna estaba crec<strong>i</strong>d<strong>a</strong>;<br>moro que en tal signo nace<br>no debe decir ment<strong>i</strong>r<strong>a</strong>.<cite>Romance de Abenámar, anónimo. Los versos pares riman en asonante í-a.</cite></blockquote>
<p>La rima asonante tiene cuatro reglas propias, que la herramienta aplica:</p>
<div class="tabla"><table>
<thead><tr><th>Caso</th><th>Qué cuenta</th><th>Ejemplo</th></tr></thead>
<tbody>
<tr><td>Palabra aguda</td><td>Solo la vocal tónica.</td><td><em class="ex">canción</em> (o) rima con <em class="ex">amor</em></td></tr>
<tr><td>Diptongo</td><td>Solo la vocal abierta; la <em class="ex">i</em> o la <em class="ex">u</em> que la acompaña no cuenta.</td><td><em class="ex">reina</em> (e-a) rima con <em class="ex">pena</em></td></tr>
<tr><td>Palabra esdrújula</td><td>La vocal tónica y la de la última sílaba; la sílaba de en medio no cuenta.</td><td><em class="ex">pájaro</em> (a-o) rima con <em class="ex">santo</em></td></tr>
<tr><td><em class="ex">i</em>, <em class="ex">u</em> en la última sílaba átona</td><td>La <em class="ex">i</em> vale por <em class="ex">e</em> y la <em class="ex">u</em> por <em class="ex">o</em>.</td><td><em class="ex">cáliz</em> (a-e) rima con <em class="ex">madre</em></td></tr>
</tbody>
</table></div>
</section>
<section>
<h2>Cómo buscar una rima</h2>
<p><strong>1. Escribe la palabra con la que termina tu verso.</strong> Puedes pegar el verso entero: se toma la última palabra. Pon las tildes, porque cambian la rima: <em class="ex">canto</em> termina en <em class="ex">-anto</em> y <em class="ex">cantó</em> en <em class="ex">-ó</em>.</p>
<p><strong>2. Elige consonantes o asonantes.</strong> Las asonantes no repiten las consonantes: son las palabras que solo comparten las vocales.</p>
<p><strong>3. Mira el número de sílabas.</strong> Las rimas están agrupadas por sílabas para que encuentres una palabra que quepa en tu verso. Para medir el verso completo, usa la página de <a href="/es/silabas-metricas">sílabas métricas</a>.</p>
<p><strong>4. Busca por terminación si lo prefieres.</strong> Escribe <em class="ex">-ura</em> o <em class="ex">-ente</em> y verás todas las palabras con ese final.</p>
<p><strong>5. Toca cualquier resultado</strong> para ver, a su vez, sus rimas.</p>
<h3>La rima es sonido, no letras</h3>
<p>La herramienta compara la pronunciación, no la ortografía. Por eso da por buenas estas rimas:</p>
<div class="tabla"><table>
<thead><tr><th>Letras</th><th>Regla</th><th>Riman</th></tr></thead>
<tbody>
<tr><td><em class="ex">b</em> y <em class="ex">v</em></td><td>Suenan igual.</td><td><em class="ex">tubo</em> y <em class="ex">tuvo</em>; <em class="ex">escriba</em> y <em class="ex">viva</em></td></tr>
<tr><td><em class="ex">ll</em> y <em class="ex">y</em></td><td>Suenan igual para la gran mayoría de los hablantes (yeísmo).</td><td><em class="ex">calle</em> y <em class="ex">raye</em>; <em class="ex">pollo</em> y <em class="ex">apoyo</em></td></tr>
<tr><td><em class="ex">h</em></td><td>Es muda.</td><td><em class="ex">búho</em> y <em class="ex">dúo</em>; <em class="ex">ahora</em> y <em class="ex">aurora</em></td></tr>
<tr><td><em class="ex">g</em> y <em class="ex">j</em> ante <em class="ex">e</em>, <em class="ex">i</em></td><td>Suenan igual.</td><td><em class="ex">ruge</em> y <em class="ex">empuje</em></td></tr>
<tr><td><em class="ex">gu</em> y <em class="ex">gü</em></td><td>En <em class="ex">gue</em>, <em class="ex">gui</em> la <em class="ex">u</em> no suena; con diéresis, sí.</td><td><em class="ex">sigue</em> y <em class="ex">persigue</em>, pero no <em class="ex">averigüe</em></td></tr>
<tr><td><em class="ex">z</em>, <em class="ex">c</em> y <em class="ex">s</em></td><td>Distintas en la pronunciación del centro y norte de España; iguales con seseo. Tú eliges.</td><td><em class="ex">casa</em> y <em class="ex">caza</em>, solo con seseo</td></tr>
</tbody>
</table></div>
<p>Los adverbios en <em class="ex">-mente</em> riman siempre por su final: <em class="ex">rápidamente</em> rima con <em class="ex">gente</em>, aunque lleve tilde en la primera sílaba.</p>
</section>
<section>
<h2>Rimas difíciles</h2>
<p>Algunas palabras muy corrientes no tienen ninguna rima consonante en nuestra lista: <em class="ex">árbol</em>, <em class="ex">lápiz</em>, <em class="ex">cárcel</em>, <em class="ex">fútbol</em>, <em class="ex">mármol</em>, <em class="ex">azúcar</em>, <em class="ex">pájaro</em>, <em class="ex">lámpara</em>, <em class="ex">sábado</em>, <em class="ex">príncipe</em> o <em class="ex">nunca</em>. Otras tienen una sola: <em class="ex">césped</em> y <em class="ex">huésped</em> riman entre sí y con nada más.</p>
<p>Cuando te pase, tienes tres salidas:</p>
<p><strong>Usar la rima asonante.</strong> <em class="ex">Árbol</em> (a-o) rima en asonante con <em class="ex">santo</em>, <em class="ex">largo</em> o <em class="ex">pájaro</em>. Es una rima tan legítima como la consonante, y la más usada en la poesía popular.</p>
<p><strong>Cambiar el orden del verso.</strong> Lleva la palabra difícil al interior y termina con otra: <em class="ex">bajo el árbol me esperabas</em> rima con mucha más facilidad que <em class="ex">me esperabas bajo el árbol</em>.</p>
<p><strong>Cambiar de palabra.</strong> <em class="ex">Prisión</em> en lugar de <em class="ex">cárcel</em> abre toda la serie en <em class="ex">-ón</em>.</p>
</section>
<section>
<h2>Rimas con las palabras más buscadas</h2>
<p>Estas páginas reúnen, ya preparadas, las rimas de palabras frecuentes en poemas y canciones:</p>
<ul class="enlaces">{indice}</ul>
</section>
"""


def faq_principal(total):
    return [
        ("¿Qué diferencia hay entre rima consonante y rima asonante?", "En la rima consonante coinciden todos los sonidos desde la vocal tónica: <em class=\"ex\">amor</em> y <em class=\"ex\">dolor</em>. En la asonante coinciden solo las vocales: <em class=\"ex\">amor</em> y <em class=\"ex\">canción</em>."),
        ("¿Cómo se sabe dónde empieza la rima?", "En la vocal tónica de la última palabra del verso. Si la palabra es aguda, la rima es su final (<em class=\"ex\">-ón</em> en <em class=\"ex\">corazón</em>); si es llana, empieza en la penúltima sílaba (<em class=\"ex\">-elo</em> en <em class=\"ex\">cielo</em>); si es esdrújula, en la antepenúltima (<em class=\"ex\">-ágico</em> en <em class=\"ex\">mágico</em>)."),
        ("¿Riman dos palabras que se escriben con b y con v, o con ll y con y?", "Sí. La rima depende del sonido y no de la letra: <em class=\"ex\">tubo</em> rima con <em class=\"ex\">tuvo</em> y <em class=\"ex\">calle</em> con <em class=\"ex\">raye</em>. Tampoco cuenta la <em class=\"ex\">h</em>, que es muda."),
        ("¿Riman «casa» y «caza»?", "Depende de la pronunciación. Con seseo, que es la pronunciación de América, Canarias y gran parte de Andalucía, la <em class=\"ex\">z</em> suena como <em class=\"ex\">s</em> y las terminaciones <em class=\"ex\">-asa</em> y <em class=\"ex\">-aza</em> riman en consonante. Donde se distinguen los dos sonidos, solo riman en asonante. La herramienta distingue <em class=\"ex\">s</em> y <em class=\"ex\">z</em> mientras no marques la casilla «Rimar con seseo»."),
        ("¿Por qué «pájaro» rima en asonante con «santo»?", "Porque en la rima asonante de una palabra esdrújula solo cuentan la vocal tónica y la vocal de la última sílaba. En <em class=\"ex\">pájaro</em> son <em class=\"ex\">a-o</em>, las mismas que en <em class=\"ex\">santo</em>."),
        ("¿Qué pasa si mi palabra no está en la lista?", "La rima se calcula igual. En español el acento se deduce de la ortografía, así que la herramienta encuentra la terminación de cualquier palabra, aunque sea un nombre propio o una palabra inventada, y te avisa de que no figura en la lista."),
        ("¿De dónde salen las palabras y en qué orden aparecen?", f"La lista tiene {num(total)} palabras y formas conjugadas. Procede de las listas de frecuencia FrequencyWords, de Hermit Dave, elaboradas con subtítulos de OpenSubtitles y publicadas bajo licencia CC BY-SA 4.0, filtradas con el diccionario ortográfico libre del proyecto RLA-ES. Dentro de cada grupo de sílabas, las palabras más frecuentes en esos subtítulos salen primero. <a href=\"/es/LICENCIA-DATOS.txt\">Licencia y créditos de los datos</a>."),
    ]


TIPOS = {
    "aguda": "es una palabra aguda: el acento cae en la última sílaba y la rima es solo su final",
    "llana": "es una palabra llana: el acento cae en la penúltima sílaba y la rima abarca las dos últimas",
    "esdrújula": "es una palabra esdrújula: el acento cae en la antepenúltima sílaba y la rima consonante abarca las tres últimas",
    "monosílaba": "tiene una sola sílaba: la rima empieza en su vocal",
}


def lista(grupos, limite_grupos=None, tope=None):
    """tope: máximo de palabras mostradas por grupo (páginas demasiado pesadas; el resto está en el diccionario)."""
    trozos = []
    for g in grupos[:limite_grupos]:
        titulo = "1 sílaba" if g["n"] == 1 else "%d sílabas" % g["n"]
        palabras = g["palabras"][:tope]
        trozos.append('<section class="grupo"><h3>%s <small>%s</small></h3>\n<ul class="rimas">%s</ul>' % (
            titulo, num(g["total"]), "".join('<li class="t">%s</li>' % html.escape(w) for w in palabras)))
        if g["total"] > len(palabras):
            trozos.append('<p class="resto">y %s más de %s en el diccionario.</p>' % (num(g["total"] - len(palabras)), titulo.replace("1 sílaba", "una sílaba")))
        trozos.append("</section>\n")
    return "".join(trozos)


def construire(BASE, css, favicon):
    def leer(nombre):
        return open(os.path.join(AQUI, nombre), encoding="utf-8").read()
    motor = open(os.path.join(AQUI, "..", "es", "silabas.js"), encoding="utf-8").read()
    rimas, interfaz = leer("rimas.js"), leer("interface_rimas.js")
    datos = json.loads(leer("paginas.json"))
    paginas, total = datos["paginas"], datos["total"]
    for w in ("árbol", "lápiz", "cárcel", "fútbol", "mármol", "azúcar", "pájaro", "lámpara", "sábado", "príncipe", "nunca"):
        assert datos["dificiles"][w]["consonantes"] == 0, "el texto dice que «%s» no tiene rima consonante" % w
    assert datos["dificiles"]["césped"]["consonantes"] == 1 and datos["dificiles"]["huésped"]["consonantes"] == 1
    assert all(p["totalConsonantes"] >= 15 for p in paginas) and len({p["slug"] for p in paginas}) == len(paginas)

    os.makedirs("site/es/rimas-con", exist_ok=True)
    shutil.copyfile(os.path.join(AQUI, "rimas_dict.js"), "site/es/rimas_dict.js")
    shutil.copyfile(os.path.join(AQUI, "LICENCIA-DATOS.txt"), "site/es/LICENCIA-DATOS.txt")
    # la dirección cambia cuando cambia la lista: el navegador nunca conserva una copia vieja
    version = hashlib.sha256(open(os.path.join(AQUI, "rimas_dict.js"), "rb").read()).hexdigest()[:10]
    dict_url = "/es/rimas_dict.js?v=" + version

    langues.RIMES["es"] = {p["palabra"]: "/es/rimas-con/" + p["slug"] for p in paginas}

    def pagina(p, cuerpo, final, atributos="", por_palabra=False):
        # por_palabra: página «rimas con X». El estilo del sitio viene de /commun.css (en caché) y el menú es el ligero.
        canon = BASE + p["ruta"]
        nav = langues.menu_leger("es", p["ruta"]) if por_palabra else langues.menu("es", p["ruta"])
        estilo = langues.style_mot(CSS_ES + CSS_RIMAS) if por_palabra else "<style>%s%s%s</style>" % (css, CSS_ES, CSS_RIMAS)
        titulo, desc = html.escape(p["titulo"], quote=True), html.escape(p["desc"], quote=True)
        return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, p["ruta"])}
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Syllabeo">
<meta property="og:title" content="{titulo}">
{"" if por_palabra else '<meta property="og:description" content="%s">' % desc}
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
{estilo}
</head>
<body{atributos}>
<div class="page">
{langues.selecteur("es", p["ruta"])}
<header>
  <p class="sur">{p["sur"]}</p>
  <h1>{p["h1"]}</h1>
  <p class="chapo">{p["entrada"]}</p>
</header>
{nav}
<main>
{cuerpo}
</main>
<footer>
  <p>Herramientas gratuitas para separar y contar sílabas y buscar rimas en español. El cálculo se hace en tu dispositivo. Sitio creado por <a href="https://dig16.fr/">DIG16</a>.</p>
  <p>Lista de palabras: FrequencyWords, de Hermit Dave (subtítulos de OpenSubtitles), licencia CC BY-SA 4.0. <a href="/es/LICENCIA-DATOS.txt">Licencia y créditos</a>.</p>
  <p><a href="/es">Separar en sílabas</a> · <a href="/es/contador-de-silabas">Contador de sílabas</a> · <a href="/es/silabas-metricas">Sílabas métricas</a> · <a href="{RUTA}">Diccionario de rimas</a> · {langues.PIED_COMPTEURS["es"]}<a href="/es/aviso-legal">Aviso legal y privacidad</a> · <a href="/" hreflang="fr" lang="fr">Français</a> · <a href="/it" hreflang="it" lang="it">Italiano</a> · <a href="/en" hreflang="en" lang="en">English</a></p>
</footer>
</div>
{final}
</body>
</html>
"""

    def ld(grafo):
        # «</» no puede aparecer dentro de un <script>
        return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False).replace("</", "<\\/") + "</script>"

    otras = '<section>\n<h2>Otras herramientas</h2>\n<div class="cartes">' + "".join(
        f'<a href="{c}"><strong>{t}</strong><span>{d}</span></a>' for c, (t, d) in TARJETAS.items()) + "</div>\n</section>\n"
    urls = []

    # ---- la herramienta
    faq = faq_principal(total)
    p = dict(ruta=RUTA, sur="Herramienta gratuita · sin registro", h1="Diccionario de rimas",
             titulo="Diccionario de rimas: rimas consonantes y asonantes en español",
             desc="Escribe una palabra y encuentra sus rimas consonantes y asonantes, ordenadas por número de sílabas y de la más corriente a la más rara. Gratis y sin registro.",
             entrada="Escribe una palabra o una terminación. Verás sus rimas consonantes y asonantes, agrupadas por número de sílabas, con las más corrientes primero.")
    preguntas = "<section>\n<h2>Preguntas frecuentes</h2>\n" + "".join(
        f"<details><summary>{q}</summary><p>{r}</p></details>\n" for q, r in faq) + "</section>\n"
    grafo = [{"@type": "WebApplication", "name": "Diccionario de rimas", "url": BASE + RUTA, "inLanguage": "es",
              "applicationCategory": "UtilitiesApplication", "operatingSystem": "Todos",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": p["desc"]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": texto_solo(q),
              "acceptedAnswer": {"@type": "Answer", "text": texto_solo(r)}} for q, r in faq]}]
    final = ld(grafo) + "\n<script>\n" + motor + "\n</script>\n<script>\n" + rimas + "\n</script>\n<script>" + interfaz + "</script>"
    open("site/es/diccionario-de-rimas.html", "w", encoding="utf-8").write(
        pagina(p, HERRAMIENTA + "\n" + cuerpo_principal(total, paginas) + preguntas + otras, final, f' data-dict="{dict_url}"'))
    urls.append(BASE + RUTA)

    # ---- las páginas «rimas con X»
    for i, d in enumerate(paginas):
        w, slug = d["palabra"], d["slug"]
        we = html.escape(w)
        ruta = "/es/rimas-con/" + slug
        primeras = [x for g in d["consonantes"] for x in g["palabras"][:3]][:6]
        division = '<i class="sep">·</i>'.join(("<strong>%s</strong>" if k == d["tonica"] else "<span>%s</span>") % html.escape(s) for k, s in enumerate(d["silabas"]))
        nsil = len(d["silabas"])
        ficha = (f'<section class="outil" aria-label="La palabra">\n<div class="ficha" style="margin-top:0;padding-top:0;border-top:0">'
                 f'<p class="palabra">{division}</p>\n<p class="datos"><span>{d["tipo"]}</span><span>{"1 sílaba" if nsil == 1 else "%d sílabas" % nsil}</span>'
                 f'<span>terminación -{html.escape(d["terminacion"])}</span><span>asonancia {d["asonante"]}</span></p></div>\n'
                 f'<p style="margin:16px 0 0"><a class="boton" href="{RUTA}?q={urllib.parse.quote(w)}">Ver todas las rimas de «{we}»</a>'
                 f'<a class="boton claro" href="{RUTA}">Buscar otra palabra</a></p>\n'
                 + langues.lien_syllabes("es", w) + '</section>\n')
        vecinas = [paginas[(i + k) % len(paginas)] for k in range(1, 13)]

        def hacer_cuerpo(tope=None):
            return (f'<p class="miga"><a href="/es">Sílabas</a> › <a href="{RUTA}">Diccionario de rimas</a> › Rimas con {we}</p>\n' + ficha
                      + f'<section>\n<h2>Rimas consonantes con «{we}»</h2>\n'
                      f'<p>Riman en consonante con <em class="ex">{we}</em> las palabras que terminan en <em class="ex">-{html.escape(d["terminacion"])}</em>: '
                      f'coinciden todos los sonidos desde la vocal tónica. Hay {num(d["totalConsonantes"])} en nuestra lista. Dentro de cada grupo, las más corrientes van primero.</p>\n'
                      + lista(d["consonantes"], None, tope) + "</section>\n"
                      + f'<section>\n<h2>Rimas asonantes con «{we}»</h2>\n'
                      f'<p>En la rima asonante coinciden solo las vocales desde la vocal tónica: <em class="ex">{d["asonante"]}</em>. '
                      f'Además de las consonantes, otras {num(d["totalAsonantes"])} palabras de la lista riman así con <em class="ex">{we}</em>. Estas son las más corrientes.</p>\n'
                      + lista(d["asonantes"], 5, tope and max(8, tope // 2)) + "</section>\n"
                      + f'<section>\n<h2>Cómo rima «{we}»</h2>\n'
                      f'<p><em class="ex">{we.capitalize()}</em> {TIPOS.get(d["tipo"], "")}. Se divide así: <em class="ex">{"-".join(html.escape(s) for s in d["silabas"])}</em>. '
                      f'Su rima consonante es <em class="ex">-{html.escape(d["terminacion"])}</em> y su rima asonante, <em class="ex">{d["asonante"]}</em>. '
                      f'La rima se decide por el sonido: la <em class="ex">b</em> y la <em class="ex">v</em> valen lo mismo, la <em class="ex">h</em> no cuenta y la <em class="ex">ll</em> rima con la <em class="ex">y</em>. '
                      f'En el <a href="{RUTA}">diccionario de rimas</a> puedes ver la lista completa, buscar cualquier otra palabra y elegir si quieres rimar con seseo.</p>\n</section>\n'
                      + '<section>\n<h2>Otras rimas</h2>\n<ul class="enlaces">' + "".join(
                          '<li><a href="/es/rimas-con/%s">Rimas con %s</a></li>' % (v["slug"], html.escape(v["palabra"])) for v in vecinas) + "</ul>\n</section>\n")
        pp = dict(ruta=ruta, sur="Diccionario de rimas", h1=f"Rimas con «{we}»",
                  titulo=f"Rimas con {w}: palabras que riman con «{w}»",
                  desc=f"Palabras que riman con {w}: {', '.join(primeras)}… {num(d['totalConsonantes'])} rimas consonantes en -{d['terminacion']} y asonantes en {d['asonante']}.",
                  entrada=f"{num(d['totalConsonantes'])} palabras riman en consonante con <em class=\"ex\">{we}</em> (terminación <em class=\"ex\">-{html.escape(d['terminacion'])}</em>) y otras {num(d['totalAsonantes'])} en asonante. Aquí están las más corrientes, por número de sílabas.")
        migas = ld([{"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Separar en sílabas", "item": BASE + "/es"},
            {"@type": "ListItem", "position": 2, "name": "Diccionario de rimas", "item": BASE + RUTA},
            {"@type": "ListItem", "position": 3, "name": "Rimas con " + w, "item": BASE + ruta}]}])
        texto = pagina(pp, hacer_cuerpo(), migas, por_palabra=True)
        for tope in (45, 35, 25, 16):                  # página demasiado pesada: listas más cortas
            if len(texto.encode("utf-8")) <= 24000:
                break
            texto = pagina(pp, hacer_cuerpo(tope), migas, por_palabra=True)
        open("site/es/rimas-con/%s.html" % slug, "w", encoding="utf-8").write(texto)
        urls.append(BASE + ruta)
    return urls
