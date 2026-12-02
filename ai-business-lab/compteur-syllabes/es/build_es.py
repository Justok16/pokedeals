"""Páginas en español del sitio (separador y contador de sílabas). Llamado por build.py."""
import os, json
from html.parser import HTMLParser
import langues

class _Texto(HTMLParser):
    def __init__(self):
        super().__init__(); self.trozos = []
    def handle_data(self, d):
        self.trozos.append(d)

def texto_solo(t):
    p = _Texto(); p.feed(t); p.close()
    return "".join(p.trozos)

AQUI = os.path.dirname(os.path.abspath(__file__))
NAV = langues.NAVS["es"]
TARJETAS = {
 "/es": ("Separar en sílabas", "Divide cualquier palabra y muestra su sílaba tónica."),
 "/es/contador-de-silabas": ("Contador de sílabas", "Cuenta las sílabas de un texto, línea por línea."),
 "/es/silabas-metricas": ("Sílabas métricas", "Mide tus versos con sinalefas y acento final."),
 "/es/diccionario-de-rimas": ("Diccionario de rimas", "Palabras que riman, en consonante y en asonante."),
 langues.CARTE_COMPTEUR["es"][0]: langues.CARTE_COMPTEUR["es"][1:],
 langues.CARTE_ANAGRAMME["es"][0]: langues.CARTE_ANAGRAMME["es"][1:],
}

CSS_ES = """
.pal{white-space:nowrap}
.pal strong{color:var(--accent);font-weight:700}
.sep{font-style:normal;color:var(--doux);margin:0 1px}
.lig{font-style:normal;color:var(--accent);margin:0 -3px;font-size:20px}
.tipo{display:block;width:100%;font:13px/1.4 system-ui,sans-serif;color:var(--doux);margin-top:2px}
textarea.corto{min-height:96px}
"""

def herramienta(etiqueta, marcador, corto, vacio):
    return f"""<section class="outil" aria-label="Herramienta">
  <label class="champ" for="texto">{etiqueta}</label>
  <textarea id="texto" class="{'corto' if corto else ''}" spellcheck="false" autocomplete="off" placeholder="{marcador}"></textarea>
  <div class="total" aria-live="polite">
    <span class="grand" id="total">0</span><span id="rotulo">sílabas</span>
    <span class="menus" id="menus"></span>
  </div>
  <ol class="lignes" id="lineas"></ol>
  <p class="vide" id="vacio">{vacio}</p>
  <div class="boutons">
    <button type="button" id="ejemplo">Probar un ejemplo</button>
    <button type="button" id="borrar">Borrar</button>
  </div>
</section>"""

REGLAS = """<section>
<h2>Cómo se separa una palabra en sílabas</h2>
<p>Cada sílaba tiene al menos una vocal. Para dividir bien una palabra hay que mirar dos cosas: qué vocales van juntas y con qué vocal se va cada consonante.</p>
<h3>Las vocales: diptongo, triptongo e hiato</h3>
<table>
<thead><tr><th>Caso</th><th>Regla</th><th>Ejemplos</th></tr></thead>
<tbody>
<tr><td>Diptongo</td><td>Una vocal abierta (a, e, o) con una cerrada átona (i, u), o dos cerradas distintas, van en la misma sílaba.</td><td><em class="ex">ai-re, tie-rra, ciu-dad</em></td></tr>
<tr><td>Triptongo</td><td>Cerrada + abierta + cerrada van en la misma sílaba.</td><td><em class="ex">U-ru-guay, lim-piáis</em></td></tr>
<tr><td>Hiato</td><td>Dos vocales abiertas se separan. También se separa una cerrada con tilde de una abierta.</td><td><em class="ex">po-e-ta, dí-a, ba-úl</em></td></tr>
</tbody>
</table>
<p>La <em class="ex">h</em> entre dos vocales no cambia nada: <em class="ex">ahu-mar</em> y <em class="ex">prohi-bir</em> tienen diptongo, <em class="ex">bú-ho</em> tiene hiato.</p>
<h3>Las consonantes</h3>
<table>
<thead><tr><th>Entre dos vocales hay…</th><th>Regla</th><th>Ejemplos</th></tr></thead>
<tbody>
<tr><td>Una consonante</td><td>Se va con la vocal siguiente. Los dígrafos <em class="ex">ch</em>, <em class="ex">ll</em> y <em class="ex">rr</em> cuentan como una.</td><td><em class="ex">ca-sa, pe-rro, ca-lle</em></td></tr>
<tr><td>Dos consonantes</td><td>Se separan, salvo los grupos con <em class="ex">l</em> o <em class="ex">r</em> (pr, br, tr, dr, cr, gr, fr, pl, bl, cl, gl, fl), que van juntos.</td><td><em class="ex">can-tar, ha-blar, som-bra</em></td></tr>
<tr><td>Tres consonantes</td><td>Si las dos últimas forman grupo, la primera se queda atrás. Si no, las dos primeras se quedan atrás.</td><td><em class="ex">hom-bre, ins-tan-te</em></td></tr>
<tr><td>Cuatro consonantes</td><td>Dos y dos.</td><td><em class="ex">ins-truc-ción, abs-trac-to</em></td></tr>
</tbody>
</table>
<h3>Aguda, llana o esdrújula</h3>
<p>La herramienta marca en color la sílaba tónica. Si es la última, la palabra es <strong>aguda</strong> (<em class="ex">co-ra-<strong>zón</strong></em>). Si es la penúltima, es <strong>llana</strong> o grave (<em class="ex"><strong>ca</strong>-sa</em>). Si es la antepenúltima, es <strong>esdrújula</strong> (<em class="ex"><strong>pá</strong>-ja-ro</em>).</p>
</section>
"""

PAGINAS = [
 dict(ruta="/es", archivo="es/index.html", modo="separar",
  titulo="Separar en sílabas: separador de sílabas online y gratis",
  desc="Separa cualquier palabra en sílabas al instante. Muestra el número de sílabas, la sílaba tónica y si la palabra es aguda, llana o esdrújula. Gratis y sin registro.",
  h1="Separar en sílabas",
  entrada="Escribe una palabra o una frase. Verás cada palabra dividida en sílabas, con su sílaba tónica y su tipo.",
  herramienta=herramienta("Palabra o frase", "Escribe aquí…", True, "Aquí aparecerá cada palabra dividida. La sílaba tónica sale en color."),
  cuerpo=REGLAS,
  faq=[
   ("¿Cómo se separa en sílabas una palabra con diptongo?", "Las dos vocales del diptongo se quedan en la misma sílaba: <em class=\"ex\">cie-lo</em>, <em class=\"ex\">cau-sa</em>, <em class=\"ex\">cui-da-do</em>."),
   ("¿Cuándo hay hiato?", "Cuando dos vocales seguidas van en sílabas distintas: dos vocales abiertas (<em class=\"ex\">ca-er</em>, <em class=\"ex\">te-a-tro</em>) o una cerrada con tilde junto a una abierta (<em class=\"ex\">rí-o</em>, <em class=\"ex\">pa-ís</em>)."),
   ("¿La hache separa las vocales?", "No. La <em class=\"ex\">h</em> es muda y no impide el diptongo ni crea hiato: <em class=\"ex\">ahi-ja-do</em>, <em class=\"ex\">prohi-bir</em>, <em class=\"ex\">bú-ho</em>."),
   ("¿Cómo se separa una palabra con x o con rr?", "La <em class=\"ex\">x</em> entre vocales se va con la segunda: <em class=\"ex\">e-xa-men</em>. La <em class=\"ex\">rr</em>, la <em class=\"ex\">ll</em> y la <em class=\"ex\">ch</em> nunca se parten: <em class=\"ex\">pe-rro</em>, <em class=\"ex\">ca-lle</em>, <em class=\"ex\">co-che</em>."),
   ("¿Es fiable el separador?", "Aplica las reglas de la ortografía académica y se ha comprobado con más de doscientas palabras y versos conocidos. Con prefijos como <em class=\"ex\">sub-</em> o <em class=\"ex\">des-</em> la norma admite dos divisiones (<em class=\"ex\">su-bra-yar</em> o <em class=\"ex\">sub-ra-yar</em>): la herramienta da la división fonética."),
   ("¿Se guarda lo que escribo?", "No. Todo el cálculo se hace en tu navegador. Tu texto no se envía a ningún sitio."),
  ]),
 dict(ruta="/es/contador-de-silabas", archivo="es/contador-de-silabas.html", modo="contar",
  titulo="Contador de sílabas online: cuenta las sílabas de un texto",
  desc="Pega un texto, una canción o un poema: el contador de sílabas muestra el total y el número de sílabas de cada línea, con cada palabra dividida. Gratis.",
  h1="Contador de sílabas",
  entrada="Pega una palabra, una frase o un texto completo. El total aparece al momento, con el detalle línea por línea.",
  herramienta=herramienta("Tu texto", "Escribe o pega tu texto aquí…", False, "Aquí aparecerá el detalle línea por línea, con cada palabra dividida en sílabas."),
  cuerpo="""<section>
<h2>Para qué sirve contar sílabas</h2>
<p><strong>Canciones y rap.</strong> Dos líneas que van sobre la misma música necesitan un número parecido de sílabas. El contador te deja compararlas de un vistazo.</p>
<p><strong>Tareas de clase.</strong> Sirve para comprobar una separación silábica o para clasificar palabras en monosílabas, bisílabas, trisílabas y polisílabas.</p>
<p><strong>Poemas.</strong> Para medir un verso según las reglas de la métrica (con sinalefas y acento final), usa la página de <a href="/es/silabas-metricas">sílabas métricas</a>.</p>
<table>
<thead><tr><th>Sílabas</th><th>Nombre</th><th>Ejemplo</th></tr></thead>
<tbody>
<tr><td class="n">1</td><td>Monosílaba</td><td><em class="ex">sol</em></td></tr>
<tr><td class="n">2</td><td>Bisílaba</td><td><em class="ex">ca-sa</em></td></tr>
<tr><td class="n">3</td><td>Trisílaba</td><td><em class="ex">pá-ja-ro</em></td></tr>
<tr><td class="n">4 o más</td><td>Polisílaba</td><td><em class="ex">ma-ri-po-sa</em></td></tr>
</tbody>
</table>
</section>
""" + REGLAS,
  faq=[
   ("¿Cómo cuenta las sílabas el contador?", "Divide cada palabra según las reglas del español (diptongos, hiatos y grupos de consonantes) y suma las sílabas de cada línea."),
   ("¿Cuenta sílabas gramaticales o métricas?", "Esta página cuenta sílabas gramaticales, palabra por palabra. Para las sílabas métricas de un verso, usa la página de sílabas métricas."),
   ("¿Los números se cuentan?", "No. Las cifras se ignoran: escribe los números con letras si quieres que cuenten."),
   ("¿Se guarda lo que escribo?", "No. Todo el cálculo se hace en tu navegador. Tu texto no se envía a ningún sitio."),
  ]),
 dict(ruta="/es/silabas-metricas", archivo="es/silabas-metricas.html", modo="metrica",
  titulo="Sílabas métricas: medir versos con sinalefa y acento final",
  desc="Mide los versos de un poema: la herramienta aplica la sinalefa y la ley del acento final, y nombra cada verso (octosílabo, endecasílabo…). Gratis.",
  h1="Sílabas métricas de un verso",
  entrada="Escribe un verso por línea. Verás las sílabas métricas de cada verso, con sus sinalefas y el ajuste del acento final.",
  herramienta=herramienta("Tu poema (un verso por línea)", "Escribe o pega tus versos aquí…", False, "Aquí aparecerá la medida de cada verso. El signo ‿ marca las sinalefas."),
  cuerpo="""<section>
<h2>Cómo se miden los versos en español</h2>
<p>Las sílabas métricas de un verso no siempre coinciden con las sílabas gramaticales. Se cuentan en tres pasos.</p>
<p class="note">¿Solo quieres saber cuántas sílabas tiene una palabra o un texto, sin reglas de métrica? Usa el <a href="/es/contador-de-silabas">contador de sílabas</a>.</p>
<h3>1. Contar las sílabas gramaticales</h3>
<p>Se divide cada palabra en sílabas y se suman.</p>
<h3>2. Restar las sinalefas</h3>
<p>Cuando una palabra termina en vocal y la siguiente empieza por vocal (o por <em class="ex">h</em> muda), las dos sílabas se pronuncian juntas y cuentan como una. Es la <strong>sinalefa</strong>.</p>
<blockquote>Me gustas cuando callas por<strong>que es</strong>tás co<strong>mo au</strong>sente<cite>Pablo Neruda. Dos sinalefas: el verso mide 14 sílabas.</cite></blockquote>
<h3>3. Aplicar la ley del acento final</h3>
<table>
<thead><tr><th>El verso termina en palabra…</th><th>Se cuenta</th><th>Ejemplo</th></tr></thead>
<tbody>
<tr><td>Aguda</td><td class="n">una sílaba más</td><td><em class="ex">que van a dar en la mar</em> : 7 + 1 = 8</td></tr>
<tr><td>Llana</td><td class="n">sin cambio</td><td><em class="ex">Nuestras vidas son los ríos</em> : 8</td></tr>
<tr><td>Esdrújula</td><td class="n">una sílaba menos</td><td><em class="ex">verde y fresco como el césped húmedo</em> : 12 − 1 = 11</td></tr>
</tbody>
</table>
<h3>Los versos más usados</h3>
<table>
<thead><tr><th>Sílabas</th><th>Nombre</th><th>Dónde aparece</th></tr></thead>
<tbody>
<tr><td class="n">7</td><td>Heptasílabo</td><td>Liras y silvas, junto al endecasílabo</td></tr>
<tr><td class="n">8</td><td>Octosílabo</td><td>Romances, coplas y décimas</td></tr>
<tr><td class="n">11</td><td>Endecasílabo</td><td>Sonetos y tercetos</td></tr>
<tr><td class="n">14</td><td>Alejandrino</td><td>Dos mitades de 7 sílabas</td></tr>
</tbody>
</table>
<p class="note">La herramienta aplica siempre la sinalefa. No detecta las licencias que el poeta decide en cada caso: la <strong>sinéresis</strong>, la <strong>diéresis</strong> y el <strong>hiato métrico</strong>. Si un verso te sale con una sílaba de más o de menos, revisa esos casos en el detalle.</p>
</section>
""",
  faq=[
   ("¿Qué diferencia hay entre sílabas gramaticales y sílabas métricas?", "Las gramaticales se cuentan palabra por palabra. Las métricas se cuentan en el verso entero: se restan las sinalefas y se suma o se resta una sílaba según la última palabra."),
   ("¿Qué es una sinalefa?", "Es la unión, en una sola sílaba métrica, de la vocal final de una palabra con la vocal inicial de la siguiente: <em class=\"ex\">la‿au-ro-ra</em>."),
   ("¿Cuántas sílabas tiene un endecasílabo?", "Once sílabas métricas. Es el verso del soneto."),
   ("¿Cuántas sílabas tiene un alejandrino?", "Catorce sílabas métricas, repartidas en dos mitades de siete, llamadas hemistiquios."),
   ("¿Por qué se suma una sílaba si el verso termina en aguda?", "Porque en español el ritmo del verso se apoya en la última sílaba acentuada, y tras ella se cuenta siempre una sílaba más. Con final agudo esa sílaba se añade; con final esdrújulo sobra una y se resta."),
   ("¿Se guarda lo que escribo?", "No. Todo el cálculo se hace en tu navegador. Tu texto no se envía a ningún sitio."),
  ]),
]

LEGAL = """<section>
<h2>1. Editor del sitio</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, empresario individual (Francia)<br>13 rue Boitant, 16700 Ruffec, Francia<br>SIREN: 131 256 091, RCS Angoulême<br>Teléfono: +33 6 87 91 02 14<br>Correo: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Director de la publicación: Maximilien BOIREAU</p>
<h2>2. Alojamiento</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, Estados Unidos<br><a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Tus datos</h2>
<p>El texto que escribes en las herramientas se procesa únicamente en tu navegador. No se envía, no se guarda y nadie lo lee.</p>
<p>Este sitio no tiene cuentas de usuario, formularios, publicidad. Una medición de audiencia sin cookies (Cloudflare Web Analytics) cuenta las visitas y los tiempos de carga de las páginas; según Cloudflare, no sigue a las personas de un sitio a otro ni las identifica mediante huella digital. No instala ninguna cookie.</p>
<p>Como cualquier proveedor de alojamiento, Cloudflare registra datos técnicos de conexión (dirección IP, fecha, página solicitada) para hacer funcionar y proteger el servicio.</p>
<p>Base jurídica: el interés legítimo (artículo 6.1.f del RGPD) en garantizar la seguridad y el buen funcionamiento del sitio. El responsable es DIG16; Cloudflare actúa como encargado del tratamiento. DIG16 no usa estos datos para identificar a los visitantes ni para publicidad. Cloudflare, empresa estadounidense, indica que se apoya en su certificación del Marco de Privacidad de Datos UE-EE. UU. y, en su defecto, en las cláusulas contractuales tipo; la duración de conservación de sus registros técnicos la fija Cloudflare según su <a href="https://www.cloudflare.com/privacypolicy/" rel="nofollow noopener">política de privacidad</a>. Tiene derecho de acceso, rectificación, supresión, limitación, portabilidad y oposición (artículos 15 a 21 del RGPD).</p>
<p>Para cualquier pregunta o para ejercer tus derechos (acceso, rectificación, supresión), escribe a <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>.</p>
<h2>4. Límites de la herramienta</h2>
<p>Las divisiones y los recuentos se calculan automáticamente a partir de las reglas del español. Son orientativos y pueden contener errores en algunas palabras.</p>
</section>"""

def construire(BASE, css, favicon):
    motor = open(os.path.join(AQUI, "silabas.js"), encoding="utf-8").read()
    interfaz = open(os.path.join(AQUI, "interface_es.js"), encoding="utf-8").read()
    os.makedirs("site/es", exist_ok=True)

    def pagina(p, cuerpo, ld, modo="", indexar=True):
        canon = BASE + p["ruta"]
        nav = langues.menu("es", p["ruta"])
        return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["titulo"]}</title>
<meta name="description" content="{p["desc"]}">
{'' if indexar else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, p["ruta"])}
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{p["titulo"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
<style>{css}{CSS_ES}</style>
</head>
<body data-modo="{modo}">
<div class="page">
{langues.selecteur("es", p["ruta"])}
<header>
  <p class="sur">Herramienta gratuita · sin registro</p>
  <h1>{p["h1"]}</h1>
  <p class="chapo">{p["entrada"]}</p>
</header>
{nav}
<main>
{cuerpo}
</main>
<footer>
  <p>Herramientas gratuitas para separar y contar sílabas en español. El cálculo se hace en tu dispositivo. Sitio creado por <a href="https://dig16.fr/">DIG16</a>.</p>
  <p><a href="/es">Separar en sílabas</a> · <a href="/es/contador-de-silabas">Contador de sílabas</a> · <a href="/es/silabas-metricas">Sílabas métricas</a> · <a href="/es/diccionario-de-rimas">Diccionario de rimas</a> · {langues.PIED_COMPTEURS["es"]}<a href="/es/aviso-legal">Aviso legal y privacidad</a> · <a href="/" hreflang="fr" lang="fr">Français</a> · <a href="/it" hreflang="it" lang="it">Italiano</a> · <a href="/en" hreflang="en" lang="en">English</a></p>
</footer>
</div>
{ld}
</body>
</html>
"""
    urls = []
    for p in PAGINAS:
        preguntas = "<section>\n<h2>Preguntas frecuentes</h2>\n" + "".join(
            f"<details><summary>{q}</summary><p>{r}</p></details>\n" for q, r in p["faq"]) + "</section>\n"
        otras = '<section>\n<h2>Otras herramientas</h2>\n<div class="cartes">' + "".join(
            f'<a href="{c}"><strong>{t}</strong><span>{d}</span></a>' for c, (t, d) in TARJETAS.items() if c != p["ruta"]) + "</div>\n</section>\n"
        grafo = [{"@type": "WebApplication", "name": p["h1"], "url": BASE + p["ruta"], "inLanguage": "es",
                  "applicationCategory": "UtilitiesApplication", "operatingSystem": "Todos",
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": p["desc"]},
                 {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": texto_solo(q),
                  "acceptedAnswer": {"@type": "Answer", "text": texto_solo(r)}} for q, r in p["faq"]]}]
        ld = ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False)
              + "</script>\n<script>\n" + motor + "\n</script>\n<script>" + interfaz + "</script>")
        open("site/" + p["archivo"], "w", encoding="utf-8").write(pagina(p, p["herramienta"] + "\n" + p["cuerpo"] + preguntas + otras, ld, p["modo"]))
        urls.append(BASE + p["ruta"])
    pl = dict(ruta="/es/aviso-legal", titulo="Aviso legal y privacidad – Separar en sílabas",
              desc="Aviso legal, alojamiento y protección de datos del sitio.", h1="Aviso legal y privacidad",
              entrada="Última actualización: 30 de noviembre de 2026.")
    open("site/es/aviso-legal.html", "w", encoding="utf-8").write(pagina(pl, LEGAL, "", indexar=False))
    return urls
