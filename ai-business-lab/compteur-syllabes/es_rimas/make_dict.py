#!/usr/bin/env python3
"""Genera es_rimas/rimas_dict.js (lista de palabras del diccionario de rimas) a partir de dos fuentes libres.

    python3 es_rimas/make_dict.py                # descarga las fuentes (versiones fijadas) en una carpeta temporal
    python3 es_rimas/make_dict.py --cache DIR    # reutiliza / guarda las descargas en DIR
    python3 es_rimas/make_dict.py --lista x.txt  # escribe además la lista en claro (palabra y frecuencia)

Fuentes
  1. FrequencyWords (Hermit Dave), content/2018/es/es_full.txt: frecuencias de palabras de los subtítulos
     de OpenSubtitles 2018. Contenido bajo licencia CC BY-SA 4.0.
  2. Diccionario ortográfico Hunspell es_ES del proyecto RLA-ES (copia de LibreOffice/dictionaries),
     triple licencia GPL 3+ / LGPL 3+ / MPL 1.1+. Solo sirve de filtro: una palabra de la lista de
     frecuencias se conserva únicamente si el corrector la da por buena.

Qué hace
  1. Despliega el diccionario Hunspell (raíces + afijos) en el conjunto de formas válidas en minúsculas.
  2. Conserva las palabras de la lista de frecuencias que son formas válidas y aparecen al menos MINIMO veces.
  3. Limpia: abreviaturas y palabras de 1 a 3 letras fuera de una lista cerrada, palabras inglesas y nombres
     propios que el corrector acepta por coincidir con una voz rara, formas sin tilde que casi siempre son
     una errata («musica», «suenos»), palabras malsonantes o insultantes.
  4. Escribe las palabras de la más frecuente a la menos frecuente: el orden es el rango de frecuencia.
     La clave de rima no se guarda: la calcula rimas.js en el navegador.

Después de regenerar: node es_rimas/make_paginas.js && node es_rimas/test.js
"""
import sys, os, re, gzip, json, hashlib, tempfile, collections, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
FW_COMMIT = "525f9b560de45753a5ea01069454e72e9aa541c6"
LO_COMMIT = "79195b017e6d70151337856c59e7d13d311d6630"
FUENTES = {
    "es_full.txt": "https://raw.githubusercontent.com/hermitdave/FrequencyWords/%s/content/2018/es/es_full.txt" % FW_COMMIT,
    "en_50k.txt": "https://raw.githubusercontent.com/hermitdave/FrequencyWords/%s/content/2018/en/en_50k.txt" % FW_COMMIT,
    "es_ES.aff": "https://raw.githubusercontent.com/LibreOffice/dictionaries/%s/es/es_ES.aff" % LO_COMMIT,
    "es_ES.dic": "https://raw.githubusercontent.com/LibreOffice/dictionaries/%s/es/es_ES.dic" % LO_COMMIT,
}
MINIMO = 25            # apariciones mínimas en el corpus
VECES_TILDE = 8        # «musica» se retira si «música» es al menos 8 veces más frecuente

# ---------------------------------------------------------------- listas escritas a mano (revisadas una a una)
CORTAS = set("""
de no la el es en lo un me se te mi sí si su yo tu al le ya ha él sé tú he va oh mí ti ir ni eh ve ah os vi da di ay
té oí fe dé ja jo do dí re id uy fa pi mu uf ea so as ex je ji
que por qué una los con eso las del más muy así hay nos ser fue vez era soy son voy ese tan sus dos esa has sin ver ahí
día uno mis sea vas tal han les tus hoy oye mal aún mío ven veo van iba ves año tío fin mas fui dar ido amo par iré dio
luz paz rey mía voz mil haz pie vio dan mes sol ley don sal acá das ten oro aun tía doy bar mar oír san lee sur ojo río
vea irá ama usa vos gay red pan uso leo pon gas cae ira den lío oso pez leí feo ron usó sed vía ríe web fea oyó ala fan
use lea ave ola cal usé pop ajá caí can ida kit pis ego bus set rio une gol eco ajo amé fax rol tos ame zoo vil pum zar
bah rap oía tac gen eje ano col tic uña uní pos uva aro dad fío rió faz zen yen dúo gel huí ata bol ole oís ale ice ría
pin olé huy pío mea ató yin ora aya asa ton aja cid res reí pus bey zas olí ate din mió fía boa roe reo oda bis lis tez
psi ved até ato ene neo pía lía uve hoz loa ají zum coz ore izo fíe ion ión caz paf sic tul iza eme efe oró lid ose asó
asé osó osé ohm ova píe loe aje izó líe lié lió fié meó meo mee oca ras lar ara vid oré ele ayo osa sor nao ere yak púa
rea vis ase aso aré tau tea rae gin pro sos tés ése ésa che top
""".split())

# Palabras inglesas (o de otra lengua) que el corrector acepta porque coinciden con una voz o una forma verbal rara.
# De las palabras que también están en la lista inglesa y son muy poco frecuentes en español frente al inglés,
# solo se conservan estas:
MUY_RARAS_OK = set("""
can role excuse done figure curse reverse exhales pile mine fine tense sincere tape eternal excuses inhales mines pause
relate tune dances motive decline copies force don come torture archives notes dance cause relax votes persuade explore
precise paste mute abuse compete complete resumes late tale dad ice ate tea unto loan fatigue tapes concrete extreme
suicide fracture discipline novel grapes fallen diagnosis dope rape
introduce preserve admire use plus set impulse quite inspires case clone reserves capture once ignore cave sets chance
vote imagine determine causes trace improvise captures archive portable adores implore comes compare suture resides
solace inaudible pulses mutual recite senior prognosis film dial prime lid dude caves ruin cope centre liar times grape
vague sauce tunes eleven dome cinema tuna
pulse note films amino audible cardinal invite conspire dimes cure serene vivid show mole admires chances temple lime
converge reactive pace active reserve produces barren suicides axis usual ratio test chat relieve primal versa combine
profane bonus series electrocute urge sane pin lame cases formula rife bus prescribe limos formulas cape disperse tender
ton censure presume quid ore derive degrade moles recuse incite dispense memento ulterior lord adore clerical tires
versus prejudicial limo prepare seduce instrumental examine lace supervise buses inflame shows rice oxide chutes mane
guise coz
""".split())
# Entre las «bastante raras» (algo más frecuentes) se quitan estas:
RARAS_FUERA = set("""
ere bode fie copyright coy ambo juniors titan octave anise cornea estate rosé olive gray eta bum etc volt guinea taro
cricket sombre peal holdings vertebra capacitor salome fon sora billa malle jingles latvia pta miz gis mayes roo
chaperones hao prof atta vite boyo adrenal chives dey palle rene ludie joules rel voila ringle bao danes hove mase mor
fil medicare lite cap
""".split())
# Nombres propios, topónimos, marcas y extranjerismos no adaptados que pasan el filtro del corrector.
NOMBRES = set("""
james henry jane charles lisa rose tina rita carla paula teresa franklin claudia miranda helena dallas lena jorge
catalina gilbert cristina carolina dante patricia tate lucia santiago luisa celia tito bree liza orlando delia paulo
alonso rodrigo pepe esteban maura valentina mari marcia cate pascal mariana guido angelina dina trina carey leila
bernardo ares maris valentino manuela rafa camilo bren bel isa mariano salomé martina juliana alejo sabina inga milena
sacha aron alana josefina carmel arlen hortense mauro leda gaye salma georgiana macarena reine tilda basilio lela alisa
yago tanja amina lora isabela pepa lita petar serafina francisca agustina delfina malina hao candi liana uta carola
melina rolando salome alexia coreen coleen romina samia rayan nidia laureen mariona crista tova sira doria anca sula
randa meara maría juan pedro diego luis francisco marcos enrique víctor martín simón ramón adán agustín guzmán jerónimo
jeremías quintín jordán paúl román germán luís salomón lázaro mateo benito manolo susana bruno romeo barbara ali pat jo
val gray hope milán margo olive pol dela ros dix vita mead nona peri mor rene elle ami adama helios dimas fara doro aran
máx dacia reda paule candis atalanta áfrica libia valencia samaria pavía vitoria parís york pete bruce grant rob green
troy grey garcía napoleón grand cross newton montana home maxwell vito giles vargas capone moya cesare rosen ringo watts
dino raines weber rafe linden borden kelvin true sancho arlo sato gorman brice oren fusco longo lazar mullen midas
salman cates frey muir jase cato cilla hume tita dumas curran doran jaco baptista roche tilden delos casimir hertz duma
merlín marte kan lay car far lose divine signe ria mir gal sig av ches
champa prez gamboa haute chartreuse honore mus hosanna sudan lada barden hallo taran tituba cuzco creed soba anatolia
sita sanada nis fra sabre sen breen magnifique miso rodrigues hin asad tabor ciara branca chale mello mur bes varga loc
fido evo treme roan malaya balan cale circe cho hui tris monde gomer tao len veer muto lambo ruan emo rev tel mol mirza
dima mino gro murad stas seo anata nantes der eren dir ter lito abc ben chas hanzo opa mee oto fer
nubia rajan sama micha amis malvo ferrara nin borneo midas tosa barbados alzheimer anastasia greco rocha alise amina sil
zambia fema oran cha nasa caledonia hafiz honduras peta macha rio montana asa nomine napa marce lucifer caracas gua
aster asperger aspen molotov margene california burgos lene drago noma sto nicaragua namibia ros ble sao demarco qui
doren sansa juma honoré candi tulio mamo babi soc gaetano tes indochina siro rus sta tuco halen ramones colombo porto
luisa mima salinas marches cabrera garza
arman wifi kan rache migo mingo duran sosa ecuador monterrey armenia siena oreo lego popo sudo hab nen pisa brasil gales
nazca cortés lucho
holanda irlanda escocia ésto japón júpiter geom aprox chist kanes arawak apartheid quier fuer muer
dpto rvdo hnos gral sras pdte argel jaén rioja trad guida delo boche puna bruna puar teya tura zura mura fura nanto figo
mego cerra podo cundo viente yente ruano vasa festa teto quera tuera miera floro roro chama jama zaya dalla mejo dennos
cucho tosas mena trena vedo ledo rola gola balo chalo poto choto bine trine trisa foja huta ludo pella pajo maje layo
payo gayo vallo bina pina asín plin penol mogol tato bato salle bey paya baya ralla berengario profa
""".split())
# Formas sin tilde que son palabras corrientes por sí mismas: no se penalizan.
SIN_TILDE_OK = set("""papa mama seria serias sabia sabias mas iras venia cayo ingles publico publica critico critica
numero titulo habito deposito ejercito genero limite calculo practico practica animo dialogo termino""".split())

# Malsonantes e insultos graves (palabras enteras o principios de palabra).
VULGAR = re.compile("|".join([
    r"^put[aoe](?!tiv)", r"^puti", r"^coñ(o|os|azo|azos)$", r"^jod", r"mierd", r"^cag", r"cabr[oó]n", r"poll(a|as)$",
    r"^verg(a|as|ón|ones)$", r"^foll(?!aje|et|ón$|ones$)", r"^ching", r"pendej", r"^maric", r"^mam(ón|ona|ones|onas|ada|adas)$",
    r"^paje(ro|ros|ar|a|o|an|as|ando|arse|ándose)$", r"^pajiller", r"cojon", r"cojón", r"^cul(o|os|ito|itos|ón|ona|onas|ones|ero|eros|ote)$",
    r"^cul[ei]a", r"^encul", r"lameculos", r"^teton", r"^carajo", r"^cipote", r"^chocho", r"^picha", r"^ramera", r"^furcia",
    r"^buscona", r"^golfas?$", r"^zurull", r"^negrat", r"^sudaca", r"^boller", r"^subnormal", r"^mongólic", r"^mongoloide",
    r"^chup.*(mela|tela|sela|melas|telas|selas)$", r"malparid", r"hijoput", r"hideput", r"^huev[oó]n", r"^güev[oó]n",
    r"^huevadas?$", r"^bolud", r"^pelotud", r"tocapelotas", r"^sarasa", r"^bujarr", r"^jilipoll", r"gilipoll",
    r"^mamarrach", r"^guarrill", r"^pedorr",
]))

# Principio de palabra posible en español (fuera «dpto», «rvdo», «hnos»…)
INICIO = re.compile(r"^(?:[bcdfgkpt][lr]|ch|ll|ps|gn|pn|mn|pt|ts|[bcdfghjklmnñpqrstvwxyz])?h?[aeiouáéíóúüy]")
LETRAS = re.compile(r"^[a-záéíóúüñ]+$")
TILDE = dict(zip("aeiou", "áéíóú"))


def traer(nombre, cache):
    ruta = os.path.join(cache, nombre)
    if not os.path.exists(ruta):
        print("descarga", FUENTES[nombre])
        with urllib.request.urlopen(FUENTES[nombre], timeout=180) as r:
            datos = r.read()
        open(ruta, "wb").write(datos)
    return ruta


def formas_validas(aff, dic):
    """Despliega raíces y afijos de Hunspell. Solo raíces en minúsculas: fuera nombres propios y siglas."""
    sfx, pfx = collections.defaultdict(list), collections.defaultdict(list)
    for linea in open(aff, encoding="utf-8"):
        p = linea.split()
        if len(p) >= 5 and p[0] in ("SFX", "PFX"):
            quita = "" if p[2] == "0" else p[2]
            pon = "" if p[3] == "0" else p[3]
            cond = None if p[4] == "." else re.compile(p[4] + "$" if p[0] == "SFX" else "^" + p[4])
            (sfx if p[0] == "SFX" else pfx)[p[1]].append((quita, pon, cond))
    formas = set()
    for linea in open(dic, encoding="utf-8").read().split("\n")[1:]:
        linea = linea.strip()
        if not linea:
            continue
        w, _, banderas = linea.partition("/")
        if w != w.lower():
            continue
        base = [w]
        for b in banderas:
            for quita, pon, cond in sfx.get(b, ()):
                if (not quita or w.endswith(quita)) and (cond is None or cond.search(w)):
                    base.append(w[:len(w) - len(quita)] + pon)
        formas.update(base)
        for b in banderas:
            for quita, pon, cond in pfx.get(b, ()):
                for f in base:
                    if (not quita or f.startswith(quita)) and (cond is None or cond.search(f)):
                        formas.add(pon + f[len(quita):])
    return formas


def construir(cache):
    validas = formas_validas(traer("es_ES.aff", cache), traer("es_ES.dic", cache))
    ingles = {}
    for linea in open(traer("en_50k.txt", cache), encoding="utf-8"):
        w, _, c = linea.rstrip("\n").rpartition(" ")
        ingles[w] = int(c)
    frec = {}
    for linea in open(traer("es_full.txt", cache), encoding="utf-8"):
        w, _, c = linea.rstrip("\n").rpartition(" ")
        if LETRAS.match(w) and w in validas:
            frec[w] = int(c)
    cuenta = collections.Counter()
    salida = []
    for w, c in frec.items():
        if c < MINIMO:
            continue
        if len(w) <= 3 and w not in CORTAS:
            cuenta["cortas y abreviaturas"] += 1; continue
        if w in NOMBRES:
            cuenta["nombres propios y extranjerismos"] += 1; continue
        if w in ingles and len(w) > 2:
            r = c / ingles[w]
            if (r < 0.12 and w not in MUY_RARAS_OK) or (r < 0.3 and w in RARAS_FUERA):
                cuenta["palabras inglesas"] += 1; continue
        if not INICIO.match(w):
            cuenta["cortas y abreviaturas"] += 1; continue
        if VULGAR.search(w):
            cuenta["malsonantes"] += 1; continue
        if "n" in w and "ñ" not in w:
            enie = max(frec.get(w[:i] + "ñ" + w[i + 1:], 0) for i, ch in enumerate(w) if ch == "n")
            if enie >= VECES_TILDE * c:
                cuenta["sin tilde (erratas)"] += 1; continue
        if not re.search("[áéíóú]", w) and w not in SIN_TILDE_OK:
            # también «suenos» frente a «sueños»: teclados sin ñ
            mejor = max((frec.get(w[:i] + TILDE[ch] + w[i + 1:], 0) for i, ch in enumerate(w) if ch in TILDE), default=0)
            if mejor >= VECES_TILDE * c:
                cuenta["sin tilde (erratas)"] += 1; continue
        salida.append((w, c))
    salida.sort(key=lambda x: (-x[1], x[0]))
    return salida, cuenta, len(validas)


def main():
    args = sys.argv[1:]
    cache = args[args.index("--cache") + 1] if "--cache" in args else tempfile.mkdtemp(prefix="rimas_fuentes_")
    os.makedirs(cache, exist_ok=True)
    lista, cuenta, nvalidas = construir(cache)
    palabras = [w for w, _ in lista]
    assert all(" " not in w for w in palabras)
    datos = {"v": 1, "n": len(palabras),
             "fuente": "FrequencyWords %s (OpenSubtitles 2018, CC BY-SA 4.0) filtrado con Hunspell es_ES RLA-ES %s" % (FW_COMMIT[:12], LO_COMMIT[:12]),
             "p": " ".join(palabras)}
    js = ("/* Lista de palabras del diccionario de rimas. Frecuencias: FrequencyWords, de Hermit Dave (OpenSubtitles 2018),\n"
          "   licencia CC BY-SA 4.0. Filtro ortográfico: diccionario Hunspell es_ES del proyecto RLA-ES (GPL 3+/LGPL 3+/MPL 1.1+).\n"
          "   Esta lista se distribuye bajo CC BY-SA 4.0: ver LICENCIA-DATOS.txt. Generado por make_dict.py: no editar. */\n"
          "(function(r){var d=" + json.dumps(datos, ensure_ascii=False, separators=(",", ":"))
          + ";r.RIMAS_DATOS=d;if(typeof module!==\"undefined\"&&module.exports)module.exports=d;})"
          "(typeof window!==\"undefined\"?window:this);\n")
    destino = os.path.join(AQUI, "rimas_dict.js")
    open(destino, "w", encoding="utf-8").write(js)
    bruto = js.encode("utf-8")
    print("formas válidas del corrector:", nvalidas)
    for k, v in sorted(cuenta.items()):
        print("  retiradas, %s: %d" % (k, v))
    print("palabras: %d" % len(palabras))
    print("rimas_dict.js: %d bytes, gzip -9: %d bytes" % (len(bruto), len(gzip.compress(bruto, 9, mtime=0))))
    print("sha256:", hashlib.sha256(bruto).hexdigest())
    if "--lista" in args:
        open(args[args.index("--lista") + 1], "w", encoding="utf-8").write("".join("%s %d\n" % x for x in lista))


if __name__ == "__main__":
    main()
