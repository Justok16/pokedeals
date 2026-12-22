"""Libellés communs et formatage des dates en français, allemand et espagnol."""

MOIS = {
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
    "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
}
JOURS = {
    "fr": ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"],
    "de": ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"],
    "es": ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"],
}
JOURS_COURTS = {"fr": ["L", "M", "M", "J", "V", "S", "D"], "de": ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"],
                "es": ["L", "M", "X", "J", "V", "S", "D"]}
SEM_COURT = {"fr": "S.", "de": "KW", "es": "Sem."}


def jour_mois(d, lang):
    if lang == "fr":
        return "%s %s" % ("1er" if d.day == 1 else d.day, MOIS["fr"][d.month - 1])
    if lang == "de":
        return "%d. %s" % (d.day, MOIS["de"][d.month - 1])
    return "%d de %s" % (d.day, MOIS["es"][d.month - 1])


def date_longue(d, lang, annee=True, jour=True):
    """jeudi 14 mai 2026 · Donnerstag, 14. Mai 2026 · jueves, 14 de mayo de 2026"""
    jm = jour_mois(d, lang)
    if annee:
        jm += (" %d" % d.year) if lang != "es" else (" de %d" % d.year)
    if not jour:
        return jm
    sep = " " if lang == "fr" else ", "
    return JOURS[lang][d.weekday()] + sep + jm


def date_courte(d, lang):
    """14/05/2026 · 14.05.2026 · 14/05/2026"""
    return d.strftime("%d.%m.%Y" if lang == "de" else "%d/%m/%Y")


def jour_semaine(d, lang):
    return JOURS[lang][d.weekday()]


def periode(d1, d2, lang):
    """Du 14 au 17 mai 2026 (forme compacte)."""
    if d1 == d2:
        return date_longue(d1, lang)
    if lang == "fr":
        return "du %s au %s" % (date_longue(d1, lang, annee=d1.year != d2.year), date_longue(d2, lang))
    if lang == "de":
        return "%s bis %s" % (date_longue(d1, lang, annee=d1.year != d2.year), date_longue(d2, lang))
    return "del %s al %s" % (date_longue(d1, lang, annee=d1.year != d2.year), date_longue(d2, lang))


def nombre_jours(n, lang):
    if lang == "fr":
        return "%d jour%s" % (n, "s" if n > 1 else "")
    if lang == "de":
        return "%d Tag%s" % (n, "e" if n != 1 else "")
    return "%d día%s" % (n, "s" if n != 1 else "")


UI = {
    "fr": dict(
        site="Calendriers et jours fériés", accueil="Accueil", sources="Sources officielles",
        consulte="consultée le", maj="Mise à jour", agenda="Ajouter à mon agenda (.ics)",
        imprimer="Imprimer", faq="Questions fréquentes", date="Date", jour="Jour", nom="Jour férié",
        prochain="Prochain jour férié", dans="dans", aujourdhui="C'est aujourd'hui", demain="C'est demain",
        semaine="Semaine", legal="Mentions légales et confidentialité", legal_url="/mentions-legales",
        menu_aria="Rubriques", lang_aria="Langue", fil_aria="Fil d'Ariane", annees="Autres années",
        pied="Site d'information gratuit, sans publicité, sans cookie (mesure d'audience de l'hébergeur sans cookie). Les dates viennent des textes officiels cités sur chaque page ; vérifiez auprès de votre employeur, de votre convention collective ou de votre établissement scolaire.",
        edite="Site édité par", ics_aide="Le fichier .ics s'ouvre avec Google Agenda, Apple Calendrier, Outlook ou Thunderbird : chaque jour férié y devient un événement d'une journée.",
        a_confirmer="à confirmer au Journal officiel", partiel="seulement une partie des communes",
        weekend="week-end"),
    "de": dict(
        site="Feiertage und Kalender", accueil="Start", sources="Amtliche Quellen",
        consulte="abgerufen am", maj="Stand", agenda="In meinen Kalender (.ics)",
        imprimer="Drucken", faq="Häufige Fragen", date="Datum", jour="Wochentag", nom="Feiertag",
        prochain="Nächster Feiertag", dans="in", aujourdhui="Heute ist", demain="Morgen ist",
        semaine="KW", legal="Impressum und Datenschutz", legal_url="/de/impressum",
        menu_aria="Rubriken", lang_aria="Sprache", fil_aria="Brotkrumen", annees="Andere Jahre",
        pied="Kostenlose Informationsseite ohne Werbung, ohne Cookies (cookiefreie Reichweitenmessung des Hosters). Die Daten stammen aus den auf jeder Seite genannten amtlichen Quellen; maßgeblich sind Gesetz, Arbeitsvertrag, Tarifvertrag und die Schule.",
        edite="Anbieter:", ics_aide="Die .ics-Datei lässt sich in Google Kalender, Apple Kalender, Outlook oder Thunderbird importieren: Jeder Feiertag wird ein ganztägiger Termin.",
        a_confirmer="noch amtlich zu bestätigen", partiel="nur in einem Teil der Gemeinden",
        weekend="Wochenende"),
    "es": dict(
        site="Festivos y calendario", accueil="Inicio", sources="Fuentes oficiales",
        consulte="consultada el", maj="Actualizado", agenda="Añadir a mi calendario (.ics)",
        imprimer="Imprimir", faq="Preguntas frecuentes", date="Fecha", jour="Día", nom="Festivo",
        prochain="Próximo festivo", dans="dentro de", aujourdhui="Hoy es", demain="Mañana es",
        semaine="Semana", legal="Aviso legal y privacidad", legal_url="/es/aviso-legal",
        menu_aria="Secciones", lang_aria="Idioma", fil_aria="Ruta de navegación", annees="Otros años",
        pied="Web informativa gratuita, sin publicidad, sin cookies (medición de audiencia del alojamiento sin cookies). Las fechas proceden de las fuentes oficiales citadas en cada página; consulte también su convenio colectivo y su ayuntamiento para las fiestas locales.",
        edite="Editor:", ics_aide="El archivo .ics se abre con Google Calendar, Calendario de Apple, Outlook o Thunderbird: cada festivo se convierte en un evento de día completo.",
        a_confirmer="a confirmar en el BOE", partiel="solo en parte del territorio",
        weekend="fin de semana"),
}
