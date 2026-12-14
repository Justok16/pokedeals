"""Páginas en español (España)."""
import datetime
from html import escape
from . import calcul as C, feries as F, textes as TX, rendu as R
from .sources import S
from .pages_fr import table_semaines, table_paques, calendar_bissextile

L = "es"
A = F.ANNEES
CON_BOE = sorted(F.FICHIERS_BOE)          # años con resolución publicada en el BOE (2026, 2027)
J = datetime.timedelta(days=1)
NOMBRE = {c[0]: c[1] for c in F.CCAA}
EN = {c[0]: c[2] for c in F.CCAA}
TIPO = {"nacional": "nacional", "nacional-no-sustituida": "nacional", "autonomica": "autonómica"}


def dl(d, anio=True):
    return TX.date_longue(d, L, annee=anio)


def otros_anios(modelo, anio, anios=A):
    return '<p class="petit">%s: %s</p>\n' % (TX.UI[L]["annees"], " · ".join(
        ('<a href="%s">%d</a>' % (modelo % a, a)) if a != anio else "<strong>%d</strong>" % a for a in anios))


def lista_cuenta(ccaa=None):
    return [(f["date"], f["nom"]) for a in A for f in F.feries_es(a, ccaa)]


def src_anio(anio):
    return F.FICHIERS_BOE[anio][1] if anio in F.FICHIERS_BOE else "es-rd-2001-1983"


def ics_festivos(site, anio, ccaa=None):
    nombre = "espana" if ccaa is None else ccaa
    chemin = "/ics/festivos-%d-%s.ics" % (anio, nombre)
    evts = [dict(date=f["date"], titre=f["nom"], description="Festivo %s%s. Fuente: %s" % (
        "en toda España" if ccaa is None else EN[ccaa], " (a confirmar en el BOE)" if f["confirmer"] else "", S[f["src"]]["url"])) for f in F.feries_es(anio, ccaa)]
    site.ics(chemin, "Festivos %d – %s" % (anio, "España (comunes)" if ccaa is None else NOMBRE[ccaa]), evts, L)
    return chemin


def donde(codes):
    if len(codes) == len(F.CCAA):
        return "<strong>toda España</strong>"
    if len(codes) >= 12:
        faltan = [c for c, _, _ in F.CCAA if c not in codes]
        return "todas salvo " + ", ".join(NOMBRE[c] for c in faltan)
    return ", ".join(NOMBRE[c] for c, _, _ in F.CCAA if c in codes)


# ============================================================================================ festivos

def pagina_festivos(site, anio):
    chemin = "/es/festivos-%d" % anio
    comunes = F.feries_es(anio)
    ics = ics_festivos(site, anio)
    corps = R.bloc_compte(lista_cuenta(), L, "Próximo festivo común a toda España")
    if anio not in F.FICHIERS_BOE:
        corps += '<p class="note">El calendario laboral de %d todavía no se ha publicado en el BOE: la Dirección General de Trabajo lo publica normalmente en octubre del año anterior. Abajo figuran solo las fiestas nacionales que el Real Decreto 2001/1983 fija y que las comunidades autónomas no pueden sustituir; las fechas son seguras por norma o por cálculo, pero el calendario completo está <strong>pendiente de confirmación en el BOE</strong>. No publicamos fiestas autonómicas de %d antes de su publicación oficial.</p>\n' % (anio, anio)
        corps += "<h2>Fiestas nacionales %d (a confirmar)</h2>\n" % anio + R.tableau_feries(comunes, L)
        corps += R.bloc_boutons(L, ics=ics, imprimer=True)
        corps += "<p>Además, cada comunidad autónoma completa su calendario (Epifanía, Jueves Santo, San José o Santiago, días propios) y cada municipio fija hasta dos fiestas locales. Mientras tanto, puede consultar los calendarios ya publicados: %s.</p>\n" % " · ".join('<a href="/es/festivos-%d">%d</a>' % (a, a) for a in CON_BOE)
        corps += R.bloc_sources(["es-rd-2001-1983", "algo-paques"] + [F.FICHIERS_BOE[a][1] for a in CON_BOE], L)
        faq = [("¿Está publicado el calendario laboral de %d?" % anio, "Todavía no. La resolución de la Dirección General de Trabajo con las fiestas de %d se publica en el BOE, normalmente en octubre de %d." % (anio, anio - 1)),
               ("¿Qué festivos de %d son seguros?" % anio, "Las fiestas nacionales no sustituibles: Año Nuevo, Viernes Santo (%s), 1 de mayo, 15 de agosto, 12 de octubre, 1 de noviembre, 6 y 8 de diciembre y 25 de diciembre. Aun así, conviene confirmarlas con el BOE." % dl(C.fetes_mobiles(anio)["vendredi_saint"]))]
        site.page(L, chemin, "Festivos %d en España: fiestas nacionales previstas" % anio,
                  "Fiestas nacionales de %d en España fijadas por la norma, a la espera del calendario laboral oficial del BOE. Sin fechas inventadas." % anio,
                  "Festivos %d en España" % anio, corps, chapo="Las fiestas nacionales de %d que ya fija la norma. El calendario completo, con las fiestas autonómicas, se publicará en el BOE." % anio,
                  sur="Pendiente del BOE", fil=[("Festivos %d" % anio, chemin)], faq=faq, nav_actif="/es/festivos-{a}")
        return
    b = F.lire_boe(anio)
    corps += "<h2>Festivos comunes a toda España en %d</h2>\n<p>Estas %d fiestas se celebran en las 17 comunidades autónomas y en Ceuta y Melilla.</p>\n" % (anio, len(comunes))
    corps += R.tableau_feries(comunes, L)
    corps += R.bloc_boutons(L, ics=ics, imprimer=True)
    corps += "<h2>Todas las fiestas laborales de %d</h2>\n" % anio
    corps += '<div class="defile"><table><thead><tr><th scope="col">Fiesta</th><th scope="col">Fecha</th><th scope="col">Dónde</th></tr></thead><tbody>\n'
    for d, nom, codes in b["lignes"]:
        corps += '<tr data-date="%s" data-src="%s"><td>%s</td><td class="d">%s<br><span class="petit">%s</span></td><td>%s</td></tr>\n' % (
            d.isoformat(), b["src"], escape(nom), TX.date_courte(d, L), TX.jour_semaine(d, L), donde(codes))
    corps += "</tbody></table></div>\n"
    corps += "<h2>Festivos %d por comunidad autónoma</h2>\n" % anio
    corps += R.puces([("/es/festivos-%d-%s" % (anio, c), n) for c, n, _ in F.CCAA])
    corps += "<p>A estas fiestas se suman hasta <strong>dos fiestas locales</strong> por municipio, que se publican en el boletín oficial de cada comunidad autónoma o provincia. El total no puede superar 14 días al año.</p>\n"
    for n in b["notas"]:
        corps += '<p class="petit">Nota del BOE: %s</p>\n' % escape(n)
    corps += R.bloc_sources([b["src"], "es-rd-2001-1983"], L)
    corps += otros_anios("/es/festivos-%d", anio)
    p = C.paques(anio)
    faq = [("¿Cuántos festivos hay en %d?" % anio, "Cada trabajador tiene como máximo 14 fiestas laborales al año: las nacionales y autonómicas publicadas en el BOE (12 en la mayoría de comunidades) y dos fiestas locales. En %d hay %d festivos comunes a toda España." % (anio, len(comunes))),
           ("¿Cuándo es Semana Santa %d?" % anio, "El Jueves Santo es el %s y el Viernes Santo el %s; el Domingo de Resurrección cae el %s." % (dl(p - 3 * J), dl(p - 2 * J), dl(p))),
           ("¿Qué pasa si un festivo cae en domingo?", "Las comunidades autónomas pueden trasladarlo al lunes siguiente o sustituirlo por otra fiesta propia. Por eso el calendario cambia de una comunidad a otra: consulte la página de la suya."),
           ("¿Dónde se publican las fiestas locales?", "En el boletín oficial de la comunidad autónoma o de la provincia. No figuran en esta página.")]
    site.page(L, chemin, "Festivos %d en España: calendario laboral por comunidades" % anio,
              "Calendario laboral %d: festivos nacionales y de las 17 comunidades autónomas, Ceuta y Melilla, según el BOE. Archivo .ics para su agenda." % anio,
              "Festivos %d en España" % anio, corps, chapo="Las fiestas laborales de %d publicadas en el BOE: comunes a toda España y propias de cada comunidad autónoma." % anio,
              sur="Calendario laboral", fil=[("Festivos %d" % anio, chemin)], faq=faq, nav_actif="/es/festivos-{a}",
              dataset=dict(name="Fiestas laborales %d en España" % anio, url=R.url(chemin),
                           description="Fiestas laborales de %d de ámbito nacional, autonómico y de Ceuta y Melilla, tomadas de la resolución de la Dirección General de Trabajo publicada en el BOE." % anio,
                           isBasedOn=[S[b["src"]]["url"]], temporalCoverage=str(anio), spatialCoverage="España",
                           distribution=[{"@type": "DataDownload", "encodingFormat": "text/calendar", "contentUrl": R.url(ics)}]))


def pagina_festivos_ccaa(site, anio, c):
    nombre, en = NOMBRE[c], EN[c]
    fe = F.feries_es(anio, c)
    b = F.lire_boe(anio)
    chemin = "/es/festivos-%d-%s" % (anio, c)
    ics = ics_festivos(site, anio, c)
    for f in fe:
        f["note"] = "Fiesta " + TIPO[f["note"]]
    corps = R.bloc_compte(lista_cuenta(c), L)
    corps += "<h2>Los %d festivos de %d %s</h2>\n" % (len(fe), anio, en)
    corps += R.tableau_feries(fe, L, colonne_note=True)
    corps += R.bloc_boutons(L, ics=ics, imprimer=True)
    propias = [f for f in fe if f["note"] == "Fiesta autonómica"]
    corps += "<h2>Fiestas propias %s</h2>\n" % en
    if propias:
        corps += "<ul>" + "".join("<li><strong>%s</strong>: %s</li>" % (escape(f["nom"]), dl(f["date"])) for f in propias) + "</ul>\n"
    else:
        corps += "<p>En %d no hay fiestas de comunidad autónoma propiamente dichas %s: el calendario se compone de fiestas nacionales.</p>\n" % (anio, en)
    for n in F.notas_es(anio, c):
        corps += '<p class="note info">Nota del BOE: %s</p>\n' % escape(n)
    corps += "<p>A estos días se añaden <strong>dos fiestas locales</strong> que fija cada ayuntamiento y que se publican en el boletín oficial de la comunidad o de la provincia. Consúltelas en su ayuntamiento.</p>\n"
    br = C.ponts(fe)
    corps += "<h2>Puentes %d %s</h2>\n" % (anio, en)
    if br:
        corps += "<ul>" + "".join("<li>%s (%s): pidiendo el <strong>%s</strong>, %d días seguidos de descanso.</li>" % (
            escape(x["ferie"]["nom"]), dl(x["ferie"]["date"], False), dl(x["pont"], False), x["jours"]) for x in br) + "</ul>\n"
    else:
        corps += "<p>Ningún festivo cae en martes o jueves.</p>\n"
    corps += R.bloc_sources([b["src"], "es-rd-2001-1983"], L)
    corps += otros_anios("/es/festivos-%%d-%s" % c, anio, CON_BOE)
    corps += R.puces([("/es/festivos-%d-%s" % (anio, x), NOMBRE[x]) for x, _, _ in F.CCAA], chemin)
    faq = [("¿Cuántos festivos hay %s en %d?" % (en, anio), "%d fiestas laborales publicadas en el BOE, más dos fiestas locales que fija cada municipio." % len(fe))]
    js = [f for f in fe if f["cle"] == "jueves-santo"]
    faq.append(("¿Es festivo el Jueves Santo %s?" % en, ("Sí, en %d el Jueves Santo (%s) es festivo %s." % (anio, dl(js[0]["date"], False), en)) if js else
                "No, en %d el Jueves Santo no es festivo %s según el BOE." % (anio, en)))
    lp = [f for f in fe if f["cle"] == "lunes-de-pascua"]
    faq.append(("¿Es festivo el Lunes de Pascua %s?" % en, ("Sí, en %d el Lunes de Pascua (%s) es festivo %s." % (anio, dl(lp[0]["date"], False), en)) if lp else
                "No, en %d el Lunes de Pascua no figura entre los festivos %s." % (anio, en)))
    site.page(L, chemin, "Festivos %d %s: calendario laboral oficial" % (anio, nombre),
              "Los %d festivos de %d %s según el BOE, con día de la semana, puentes y archivo .ics. Más las dos fiestas locales de su municipio." % (len(fe), anio, en),
              "Festivos %d %s" % (anio, en), corps, chapo="Calendario laboral %d %s: fiestas nacionales y autonómicas publicadas en el BOE." % (anio, en),
              sur=nombre, fil=[("Festivos %d" % anio, "/es/festivos-%d" % anio), (nombre, chemin)], faq=faq, nav_actif="/es/festivos-{a}")


# ============================================================================================ puentes

def pagina_puentes(site, anio):
    chemin = "/es/puentes-%d" % anio
    b = F.lire_boe(anio)
    corps = "<p>Un <strong>puente</strong> es el día laborable que queda entre un festivo y el fin de semana: el lunes si el festivo cae en martes, el viernes si cae en jueves. Pidiendo ese día libre se encadenan cuatro días de descanso.</p>\n"
    corps += "<h2>Puentes de %d</h2>\n" % anio
    filas = [(d, nom, codes, C.ponts([dict(date=d, nom=nom)])[0]) for d, nom, codes in b["lignes"] if d.weekday() in (1, 3)]
    if filas:
        corps += '<div class="defile"><table><thead><tr><th scope="col">Festivo</th><th scope="col">Día puente</th><th scope="col">Dónde</th></tr></thead><tbody>\n'
        for d, nom, codes, x in filas:
            corps += '<tr data-date="%s" data-src="%s"><td>%s<br><span class="petit">%s</span></td><td class="d"><strong>%s</strong><br><span class="petit">%s</span></td><td>%s</td></tr>\n' % (
                d.isoformat(), b["src"], escape(nom), dl(d), dl(x["pont"], False), TX.nombre_jours(x["jours"], L), donde(codes))
        corps += "</tbody></table></div>\n"
    else:
        corps += "<p>Ningún festivo cae en martes o jueves en %d.</p>\n" % anio
    largos = [(d, nom, codes) for d, nom, codes in b["lignes"] if d.weekday() in (0, 4)]
    corps += "<h2>Fines de semana largos sin pedir días</h2>\n"
    corps += ("<ul>" + "".join("<li>%s, %s: %s</li>" % (escape(nom), dl(d), donde(codes)) for d, nom, codes in largos) + "</ul>\n") if largos else "<p>Ninguno en %d.</p>\n" % anio
    corps += "<p>Las fiestas locales de cada municipio pueden crear otros puentes. El puente no es un festivo: es un día laborable que puede pedirse como vacaciones o que la empresa puede conceder; depende del convenio y de la empresa.</p>\n"
    corps += R.puces([("/es/festivos-%d-%s" % (anio, c), n) for c, n, _ in F.CCAA])
    corps += R.bloc_sources([b["src"]], L)
    corps += otros_anios("/es/puentes-%d", anio, CON_BOE)
    nac = [f for f in filas if len(f[2]) == len(F.CCAA)]
    faq = [("¿Qué es un puente?", "El día laborable entre un festivo y el fin de semana: el lunes si el festivo es martes, el viernes si es jueves."),
           ("¿Cuántos puentes nacionales hay en %d?" % anio, ("%d: %s." % (len(nac), ", ".join("%s (%s)" % (dl(x[3]["pont"], False), x[1]) for x in nac))) if nac else "Ninguno común a toda España; varios dependen de la comunidad autónoma.")]
    site.page(L, chemin, "Puentes %d en España: festivos y días a pedir por comunidad" % anio,
              "Puentes de %d en España: festivos que caen en martes o jueves, día que conviene pedir y comunidades donde se aplica, según el BOE." % anio,
              "Puentes %d" % anio, corps, chapo="Los festivos de %d que caen en martes o jueves, el día puente y dónde se aplica." % anio,
              sur="Calendario laboral", fil=[("Puentes %d" % anio, chemin)], faq=faq, nav_actif="/es/puentes-{a}")


# ============================================================================================ calendario, semana, Semana Santa

def pagina_calendario(site, anio):
    chemin = "/es/calendario-%d" % anio
    comunes = F.feries_es(anio)
    marques = {f["date"]: ("c" if f["confirmer"] else "f", f["nom"] + (" (a confirmar)" if f["confirmer"] else "")) for f in comunes}
    if anio in F.FICHIERS_BOE:
        for d, nom, codes in F.lire_boe(anio)["lignes"]:
            if d not in marques:
                marques[d] = ("p", "%s (%s)" % (nom, donde(codes).replace("<strong>", "").replace("</strong>", "")))
    corps = R.bloc_boutons(L, ics=ics_festivos(site, anio), imprimer=True)
    leyenda = '<span><i class="f"></i>Festivo en toda España</span><span><i class="p"></i>Festivo en algunas comunidades</span>' if anio in F.FICHIERS_BOE else '<span><i class="p"></i>Fiesta nacional prevista, a confirmar en el BOE</span>'
    corps += '<div class="legende">%s<span>Sem = semana ISO</span></div>\n' % leyenda
    corps += R.calendrier_annuel(anio, L, marques, "calendario")
    corps += "<h2>%d en resumen</h2>\n<ul>" % anio
    corps += "<li>%d empieza en %s y termina en %s.</li>" % (anio, TX.jour_semaine(datetime.date(anio, 1, 1), L), TX.jour_semaine(datetime.date(anio, 12, 31), L))
    corps += "<li>%d días%s y <strong>%d semanas</strong> ISO; la semana 1 empieza el %s.</li>" % (366 if calendar_bissextile(anio) else 365, " (año bisiesto)" if calendar_bissextile(anio) else "", C.nb_semaines_iso(anio), dl(C.lundi_semaine(anio, 1)))
    corps += "<li>Domingo de Resurrección: %s.</li></ul>\n" % dl(C.paques(anio))
    corps += "<h2>Festivos comunes %d</h2>\n" % anio + R.tableau_feries(comunes, L)
    if anio not in F.FICHIERS_BOE:
        corps += '<p class="note">Calendario laboral de %d pendiente de publicación en el BOE: solo se marcan las fiestas nacionales no sustituibles, a confirmar.</p>\n' % anio
    corps += R.bloc_sources([src_anio(anio), "algo-paques", "iso-8601"], L)
    corps += otros_anios("/es/calendario-%d", anio)
    faq = [("¿Cómo imprimo el calendario %d?" % anio, "Con el botón «Imprimir» o la función de impresión del navegador: la página se ajusta a un A4 apaisado con los 12 meses."),
           ("¿Cuántas semanas tiene %d?" % anio, "%d semanas según la norma ISO 8601, la que se usa en España." % C.nb_semaines_iso(anio))]
    site.page(L, chemin, "Calendario %d para imprimir con festivos y semanas" % anio,
              "Calendario %d gratis para imprimir (A4 apaisado): 12 meses con número de semana y festivos nacionales y autonómicos de España." % anio,
              "Calendario %d" % anio, corps, chapo="Los 12 meses de %d con números de semana y festivos, listo para imprimir en una hoja A4." % anio,
              sur="Para imprimir", fil=[("Calendario %d" % anio, chemin)], faq=faq,
              alternates={"fr": "/calendrier-%d" % anio, "de": "/de/kalender-%d" % anio}, nav_actif="/es/calendario-{a}")


def pagina_semana(site):
    auj = R.Contexte.aujourdhui
    a, s = C.semaine_iso(auj)
    lu = C.lundi_semaine(a, s)
    chemin = "/es/numero-de-semana"
    corps = '<p>Hoy es <span data-jour-long>%s</span>.</p>\n' % dl(auj)
    corps += '<p class="grande"><span class="cache">Semana </span><span data-semaine-iso>%d</span></p>\n' % s
    corps += '<p>Semana <strong data-semaine-iso>%d</strong> de <span data-semaine-annee>%d</span>: del lunes <span data-semaine-du>%s</span> al domingo <span data-semaine-au>%s</span>.</p>\n' % (
        s, a, TX.date_longue(lu, L, jour=False), TX.date_longue(lu + 6 * J, L, jour=False))
    corps += "<h2>Cómo se numeran las semanas</h2>\n"
    corps += "<p>En España se usa la norma <strong>ISO 8601</strong>: la semana empieza el lunes y la <strong>semana 1</strong> es la que contiene el primer jueves del año (la del 4 de enero). Por eso los primeros días de enero pueden pertenecer a la última semana del año anterior.</p>\n"
    corps += "<p>Un año tiene 52 o 53 semanas: 53 si empieza en jueves, o en miércoles si es bisiesto. <strong>2026 tiene 53 semanas</strong>; 2027 y 2028 tienen 52. El siguiente año con 53 semanas después de 2026 es %d.</p>\n" % next(x for x in range(2027, 2100) if C.nb_semaines_iso(x) == 53)
    for an in A:
        corps += "<h2>Semanas de %d (%d semanas)</h2>\n" % (an, C.nb_semaines_iso(an))
        corps += "<details%s><summary>Ver las %d semanas de %d</summary>\n%s</details>\n" % (" open" if an == a else "", C.nb_semaines_iso(an), an, table_semaines(an, L))
    corps += R.bloc_sources(["iso-8601"], L)
    faq = [("¿En qué semana estamos?", "El número de la semana actual aparece arriba; se calcula con el reloj de su dispositivo."),
           ("¿Cuántas semanas tiene 2026?", "53 semanas: 2026 empieza en jueves. La semana 53 va del lunes 28 de diciembre de 2026 al domingo 3 de enero de 2027."),
           ("¿Cuándo empieza la semana 1 de 2027?", "El lunes 4 de enero de 2027. El 1 de enero de 2027 pertenece todavía a la semana 53 de 2026.")]
    site.page(L, chemin, "Número de semana: ¿en qué semana estamos? (ISO 8601)",
              "El número de la semana actual según la norma ISO 8601 y la lista de semanas de 2026, 2027 y 2028 con las fechas de lunes y domingo.",
              "¿En qué semana estamos?", corps, chapo="El número de la semana actual según la norma ISO 8601 y todas las semanas de 2026 a 2028.",
              sur="Número de semana", fil=[("Número de semana", chemin)], faq=faq,
              alternates={"fr": "/numero-de-semaine", "de": "/de/kalenderwoche"}, nav_actif="/es/numero-de-semana")


def pagina_semana_santa(site, anio):
    m = C.fetes_mobiles(anio)
    p = m["paques"]
    chemin = "/es/semana-santa-%d" % anio
    corps = '<p class="grande" style="font-size:clamp(34px,9vw,56px)">%s – %s</p>\n' % (TX.jour_mois(m["rameaux"], L), TX.jour_mois(p, L))
    corps += "<p><strong>La Semana Santa de %d va del Domingo de Ramos, %s, al Domingo de Resurrección, %s.</strong> El Viernes Santo (%s) es festivo en toda España.</p>\n" % (anio, TX.jour_mois(m["rameaux"], L), TX.date_longue(p, L, jour=False), TX.jour_mois(m["vendredi_saint"], L))
    corps += R.bloc_compte([(m["vendredi_saint"], "Viernes Santo %d" % anio)] + [(C.fetes_mobiles(a)["vendredi_saint"], "Viernes Santo %d" % a) for a in A if a > anio], L, "Viernes Santo")
    filas = [("Miércoles de Ceniza", m["cendres"]), ("Domingo de Ramos", m["rameaux"]), ("Jueves Santo", m["jeudi_saint"]), ("Viernes Santo", m["vendredi_saint"]),
             ("Domingo de Resurrección", p), ("Lunes de Pascua", m["lundi_paques"]), ("Pentecostés", m["pentecote"]), ("Corpus Christi", m["fete_dieu"])]
    donde_es = {}
    if anio in F.FICHIERS_BOE:
        b = F.lire_boe(anio)
        for d, nom, codes in b["lignes"]:
            donde_es[d] = donde(codes)
    corps += "<h2>Fechas de Semana Santa y fiestas móviles %d</h2>\n" % anio
    corps += '<div class="defile"><table><thead><tr><th scope="col">Día</th><th scope="col">Fecha</th><th scope="col">¿Festivo?</th></tr></thead><tbody>\n'
    for n, d in filas:
        if anio in F.FICHIERS_BOE:
            fest = ("Sí: " + donde_es[d]) if d in donde_es else "No"
        else:
            fest = ("Sí, en toda España <span class=\"etiq conf\">%s</span>" % TX.UI[L]["a_confirmer"]) if n == "Viernes Santo" else "Pendiente del BOE"
        corps += '<tr data-date="%s" data-src="%s"><td>%s</td><td class="d">%s</td><td>%s</td></tr>\n' % (d.isoformat(), src_anio(anio) if d in donde_es else "algo-paques", n, dl(d), fest)
    corps += "</tbody></table></div>\n"
    if anio not in F.FICHIERS_BOE:
        corps += '<p class="note">El BOE todavía no ha publicado las fiestas de %d: las fechas de Semana Santa son seguras (cálculo), pero qué días serán festivos en cada comunidad (Jueves Santo, Lunes de Pascua) está pendiente de confirmación.</p>\n' % anio
    corps += "<h2>¿Cómo se calcula la fecha de Semana Santa?</h2>\n<p>El Domingo de Resurrección es el primer domingo después de la primera luna llena de primavera; el equinoccio se fija por convención el 21 de marzo y la luna se calcula con tablas eclesiásticas, no astronómicas. Por eso cae siempre entre el <strong>22 de marzo</strong> y el <strong>25 de abril</strong>. Las fechas de esta página se calculan con el algoritmo de Meeus/Jones/Butcher para el calendario gregoriano.</p>\n"
    corps += "<h2>Domingo de Resurrección de 2020 a 2040</h2>\n" + table_paques(L, anio)
    corps += R.bloc_sources(["algo-paques", src_anio(anio)], L)
    corps += otros_anios("/es/semana-santa-%d", anio)
    faq = [("¿Cuándo es Semana Santa %d?" % anio, "Del Domingo de Ramos, %s, al Domingo de Resurrección, %s." % (dl(m["rameaux"]), dl(p))),
           ("¿Cuándo es el Jueves Santo %d?" % anio, "El %s. %s" % (dl(m["jeudi_saint"]), ("Es festivo en " + donde_es[m["jeudi_saint"]].replace("<strong>", "").replace("</strong>", "") + ".") if m["jeudi_saint"] in donde_es else
                                                                ("No es festivo en ninguna comunidad según el BOE." if anio in F.FICHIERS_BOE else "Los festivos de cada comunidad están pendientes del BOE."))),
           ("¿Es festivo el Lunes de Pascua %d?" % anio, ("Sí, en " + donde_es[m["lundi_paques"]].replace("<strong>", "").replace("</strong>", "") + ".") if m["lundi_paques"] in donde_es else
            ("No figura como festivo en el BOE." if anio in F.FICHIERS_BOE else "Pendiente de la publicación del BOE."))]
    site.page(L, chemin, "Semana Santa %d: del %s al %s, fechas y festivos" % (anio, TX.jour_mois(m["rameaux"], L), TX.jour_mois(p, L)),
              "Semana Santa %d: del %s al %s. Jueves Santo, Viernes Santo, Lunes de Pascua y en qué comunidades son festivos." % (anio, TX.jour_mois(m["rameaux"], L), TX.jour_mois(p, L)),
              "Semana Santa %d" % anio, corps, chapo="Las fechas de la Semana Santa %d y los días festivos en cada comunidad autónoma." % anio,
              sur="Fiestas móviles", fil=[("Semana Santa %d" % anio, chemin)], faq=faq,
              alternates={"fr": "/paques-%d" % anio, "de": "/de/ostern-%d" % anio}, nav_actif="/es/semana-santa-{a}")


# ============================================================================================ inicio, aviso legal

def pagina_inicio(site):
    a = R.annee_nav()
    corps = R.bloc_compte(lista_cuenta(), L, "Próximo festivo común a toda España")
    corps += R.bloc_acces_annees(L, {an: [("/es/festivos-%d" % an, "Festivos %d" % an)] + ([("/es/puentes-%d" % an, "Puentes %d" % an)] if an in CON_BOE else [])
                                     + [("/es/calendario-%d" % an, "Calendario %d para imprimir" % an), ("/es/semana-santa-%d" % an, "Semana Santa %d" % an)] for an in A})
    auj = R.Contexte.aujourdhui
    prox = [f for an in A for f in F.feries_es(an) if f["date"] >= auj][:5]
    corps += "<h2>Próximos festivos en toda España</h2>\n<ul>" + "".join("<li><strong>%s</strong>: %s%s</li>" % (escape(f["nom"]), dl(f["date"]), R.etiquettes(dict(f, date=f["date"]), L) if f["confirmer"] else "") for f in prox) + "</ul>\n"
    aa = a if a in F.FICHIERS_BOE else CON_BOE[-1]
    corps += "<h2>Elija su comunidad autónoma</h2>\n" + R.puces([("/es/festivos-%d" % aa, "Toda España")] + [("/es/festivos-%d-%s" % (aa, c), n) for c, n, _ in F.CCAA])
    corps += '<h3>Otros países</h3>\n<ul class="puces"><li><a href="/" lang="fr">France</a></li><li><a href="/de" lang="de">Deutschland</a></li></ul>\n'
    corps += "<h2>Todos los calendarios</h2>\n"
    liens = [("/es/festivos-%d" % an, "Festivos %d" % an, "Nacionales y por comunidad." if an in F.FICHIERS_BOE else "Fiestas nacionales previstas, pendiente del BOE.") for an in A]
    liens += [("/es/puentes-%d" % an, "Puentes %d" % an, "Días que conviene pedir.") for an in CON_BOE]
    liens += [("/es/calendario-%d" % an, "Calendario %d" % an, "Para imprimir, con semanas.") for an in A]
    liens += [("/es/semana-santa-%d" % an, "Semana Santa %d" % an, "Fechas y festivos.") for an in A]
    liens.append(("/es/numero-de-semana", "Número de semana", "La semana actual y todas las semanas."))
    corps += R.cartes(liens)
    corps += "<h2>¿De dónde salen las fechas?</h2>\n<p>Los festivos proceden de la resolución anual de la Dirección General de Trabajo publicada en el Boletín Oficial del Estado (BOE), que recoge las fiestas nacionales y las de cada comunidad autónoma. Las fiestas móviles se calculan. Si un calendario todavía no se ha publicado, lo indicamos en lugar de adivinarlo. No incluimos las vacaciones escolares: cada comunidad autónoma publica su propio calendario escolar y no existe una fuente oficial única que podamos citar.</p>\n"
    faq = [("¿Es gratis?", "Sí. Sin registro, sin publicidad, sin cookies; solo una medición de audiencia sin cookies del alojamiento."),
           ("¿Están las vacaciones escolares?", "No. Cada comunidad autónoma fija su calendario escolar; no hay una publicación oficial común. Consulte la consejería de educación de su comunidad.")]
    site.page(L, "/es", "Festivos, puentes y calendario laboral 2026, 2027 y 2028",
              "Festivos nacionales y autonómicos de España, puentes, calendario para imprimir, Semana Santa y número de semana, con fechas oficiales del BOE.",
              "Festivos, puentes y calendario", corps, chapo="Fechas oficiales de España de 2026 a 2028, con su fuente en el BOE.",
              sur="Calendario " + " · ".join(str(x) for x in R.annees_mises_en_avant()), faq=faq, alternates={"fr": "/", "de": "/de"})


AVISO = """<section>
<h2>1. Editor del sitio</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, empresario individual (Francia)<br>13 rue Boitant, 16700 Ruffec, Francia<br>SIREN: 131 256 091, RCS Angoulême<br>Teléfono: +33 6 87 91 02 14<br>Correo: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Director de la publicación: Maximilien BOIREAU</p>
<h2>2. Alojamiento</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, Estados Unidos<br><a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Sus datos</h2>
<p>Este sitio no tiene cuentas de usuario, formularios ni publicidad. No instala ninguna cookie ni utiliza herramientas de medición de audiencia. La cuenta atrás y el número de semana se calculan en su navegador con el reloj de su dispositivo; no se envía nada.</p>
<p>El proveedor de alojamiento, Cloudflare, puede activar una medición de audiencia sin cookies (Cloudflare Web Analytics): si está activa, cuenta las visitas y los tiempos de carga de las páginas; según Cloudflare, no sigue a las personas de un sitio a otro ni las identifica mediante huella digital.</p>
<p>Como cualquier proveedor de alojamiento, Cloudflare registra datos técnicos de conexión (dirección IP, fecha, página solicitada) para hacer funcionar y proteger el servicio.</p>
<p>Base jurídica: el interés legítimo (artículo 6.1.f del RGPD) en garantizar la seguridad y el buen funcionamiento del sitio. El responsable es DIG16; Cloudflare actúa como encargado del tratamiento. DIG16 no usa estos datos para identificar a los visitantes ni para publicidad. Cloudflare, empresa estadounidense, indica que se apoya en su certificación del Marco de Privacidad de Datos UE-EE. UU. y, en su defecto, en las cláusulas contractuales tipo; la duración de conservación de sus registros técnicos la fija Cloudflare según su <a href="https://www.cloudflare.com/privacypolicy/" rel="nofollow noopener">política de privacidad</a>. Tiene derecho de acceso, rectificación, supresión, limitación, portabilidad y oposición (artículos 15 a 21 del RGPD).</p>
<p>Para cualquier pregunta o para ejercer sus derechos, escriba a <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. También puede presentar una reclamación ante la CNIL francesa (<a href="https://www.cnil.fr" rel="nofollow">cnil.fr</a>), autoridad del lugar de establecimiento de DIG16, o ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="nofollow">aepd.es</a>).</p>
<h2>4. Exactitud de la información</h2>
<p>Las fechas proceden de las fuentes oficiales citadas en cada página (resoluciones de la Dirección General de Trabajo publicadas en el BOE, Real Decreto 2001/1983); las fiestas móviles se calculan. Pese al cuidado puesto, puede haber errores o cambios posteriores: solo los textos oficiales tienen valor legal. La información sobre puentes y trabajo en festivos es general y no constituye asesoramiento jurídico; consulte su convenio colectivo o a su empresa. Para señalar un error: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>.</p>
<h2>5. Propiedad intelectual</h2>
<p>Los textos, el diseño y el código de este sitio pertenecen a DIG16. Las fechas, procedentes de textos oficiales, pueden reutilizarse libremente; los archivos .ics pueden importarse y compartirse.</p>
</section>"""


def pagina_aviso(site):
    site.page(L, "/es/aviso-legal", "Aviso legal y privacidad",
              "Aviso legal, alojamiento, fuentes de las fechas y protección de datos del sitio de festivos y calendarios editado por DIG16.",
              "Aviso legal y privacidad", AVISO, chapo="Actualizado: %s." % TX.date_longue(R.Contexte.aujourdhui, L, jour=False),
              fil=[("Aviso legal", "/es/aviso-legal")], index=False, alternates={"fr": "/mentions-legales", "de": "/de/impressum"})


def construire(site):
    R.Contexte.plafonds["/es/puentes-{a}"] = CON_BOE[-1]
    # Sélecteur d'année : les pages par comunidad et les puentes n'existent que pour les années publiées au BOE.
    R.Contexte.plafonds_regex[:] = [(r"^/es/festivos-20\d\d-", CON_BOE[-1]), (r"^/es/puentes-", CON_BOE[-1])]
    pagina_inicio(site)
    for a in A:
        pagina_festivos(site, a)
        pagina_calendario(site, a)
        pagina_semana_santa(site, a)
    for a in CON_BOE:
        for c, _, _ in F.CCAA:
            pagina_festivos_ccaa(site, a, c)
        pagina_puentes(site, a)
    pagina_semana(site)
    pagina_aviso(site)
