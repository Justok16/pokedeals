"""Seiten auf Deutsch (Deutschland)."""
import datetime
from html import escape
from . import calcul as C, feries as F, vacances as V, textes as TX, rendu as R
from .sources import S
from .pages_fr import table_semaines, table_paques, calendar_bissextile

L = "de"
A = F.ANNEES
J = datetime.timedelta(days=1)
KURZ = {"bw": "BW", "by": "BY", "be": "BE", "bb": "BB", "hb": "HB", "hh": "HH", "he": "HE", "mv": "MV", "ni": "NI", "nw": "NW",
        "rp": "RP", "sl": "SL", "sn": "SN", "st": "ST", "sh": "SH", "th": "TH"}


def dl(d, jahr=True):
    return TX.date_longue(d, L, annee=jahr)


def im(k):
    return F.IM.get(k, "in " + F.LAENDER[k][1])


def andere_jahre(muster, jahr, jahre=A):
    return '<p class="petit">%s: %s</p>\n' % (TX.UI[L]["annees"], " · ".join(
        ('<a href="%s">%d</a>' % (muster % a, a)) if a != jahr else "<strong>%d</strong>" % a for a in jahre))


def liste_compte(land=None):
    """Feiertage für den Countdown: ohne nur teilweise geltende Tage und ohne Oster-/Pfingstsonntag (immer Sonntag)."""
    return [(f["date"], f["nom"]) for a in A for f in F.feries_de(a, land) if not f["partiel"] and f["cle"] not in ("ostersonntag", "pfingstsonntag")]


def ics_feiertage(site, jahr, land=None):
    name = "bundesweit" if land is None else F.LAENDER[land][0]
    chemin = "/ics/feiertage-%d-%s.ics" % (jahr, name)
    evts = []
    for f in F.feries_de(jahr, land):
        t = f["nom"] + (" (nur teilweise)" if f["partiel"] else "")
        evts.append(dict(date=f["date"], titre=t, description="Gesetzlicher Feiertag %s. %sQuelle: %s" % (
            "in allen Ländern" if land is None else im(land), (f["note"] + " ") if f["note"] else "", S[f["src"]]["url"])))
    site.ics(chemin, "Feiertage %d – %s" % (jahr, "Deutschland (bundesweit)" if land is None else F.LAENDER[land][1]), evts, L)
    return chemin


# ============================================================================================ Feiertage

def seite_feiertage(site, jahr):
    bund = F.feries_de(jahr)
    tab = F.tableau_de(jahr)
    chemin = "/de/feiertage-%d" % jahr
    ics = ics_feiertage(site, jahr)
    wt = [f for f in bund if f["date"].weekday() < 5]
    corps = R.bloc_compte(liste_compte(), L, "Nächster bundesweiter Feiertag")
    corps += "<h2>Bundesweite Feiertage %d</h2>\n<p>Diese %d Feiertage gelten in allen 16 Ländern. Nur der Tag der Deutschen Einheit ist bundesrechtlich festgelegt (Einigungsvertrag), alle anderen Feiertage bestimmen die Länder in ihren Feiertagsgesetzen.</p>\n" % (jahr, len(bund))
    corps += R.tableau_feries(bund, L)
    corps += R.bloc_boutons(L, ics=ics, imprimer=True)
    corps += "<h2>Alle Feiertage %d nach Bundesland</h2>\n" % jahr
    corps += '<div class="defile"><table><thead><tr><th scope="col">Feiertag</th><th scope="col">Datum</th><th scope="col">Wo?</th></tr></thead><tbody>\n'
    for cle, nom, d, etat, note in tab:
        oui = [k for k in F.ALLE if etat[k] == "oui"]
        teil = [k for k in F.ALLE if etat[k] == "teil"]
        if len(oui) == 16:
            wo = "<strong>bundesweit</strong>"
        else:
            wo = ", ".join('<a href="/de/feiertage-%d-%s"><abbr title="%s">%s</abbr></a>' % (jahr, F.LAENDER[k][0], F.LAENDER[k][1], KURZ[k]) for k in oui)
            if teil:
                wo += ("; " if oui else "") + "teilweise: " + ", ".join('<abbr title="%s">%s</abbr>' % (F.LAENDER[k][1], KURZ[k]) for k in teil)
        corps += '<tr data-date="%s" data-src="%s"><td>%s%s</td><td class="d">%s<br><span class="petit %s">%s</span></td><td>%s</td></tr>\n' % (
            d.isoformat(), "de-alle", escape(nom), ('<br><span class="petit">%s</span>' % escape(note)) if note else "",
            TX.date_courte(d, L), "we" if d.weekday() >= 5 else "", TX.jour_semaine(d, L), wo)
    corps += "</tbody></table></div>\n"
    corps += "<h2>Feiertage %d nach Bundesland</h2>\n" % jahr
    zahl = {k: len([f for f in F.feries_de(jahr, k) if not f["partiel"] and f["cle"] not in ("ostersonntag", "pfingstsonntag")]) for k in F.ALLE}
    corps += "<p>Die Zahl der landesweiten Feiertage reicht von %d bis %d (ohne Feiertage, die nur in einem Teil der Gemeinden gelten, und ohne die in Brandenburg gesetzlich genannten Oster- und Pfingstsonntage).</p>\n" % (min(zahl.values()), max(zahl.values()))
    corps += R.puces([("/de/feiertage-%d-%s" % (jahr, F.LAENDER[k][0]), "%s (%d)" % (F.LAENDER[k][1], zahl[k])) for k in F.ALLE])
    corps += "<h2>%d im Überblick</h2>\n<p>Von den %d bundesweiten Feiertagen fallen %d auf einen Werktag (Montag bis Freitag)." % (jahr, len(bund), len(wt))
    we = [f for f in bund if f["date"].weekday() >= 5]
    if we:
        corps += " Auf ein Wochenende fallen: %s." % ", ".join("%s (%s)" % (escape(f["nom"]), TX.jour_semaine(f["date"], L)) for f in we)
    corps += ' Ein gesetzlicher Feiertag, der auf einen Sonntag fällt, wird nicht nachgeholt. <a href="/de/brueckentage-%d">Brückentage %d</a>.</p>\n' % (jahr, jahr)
    corps += R.bloc_sources(["de-bmi"] + ["de-" + k for k in F.ALLE] + ["algo-paques"], L)
    corps += andere_jahre("/de/feiertage-%d", jahr)
    p = C.paques(jahr)
    faq = [("Wie viele bundesweite Feiertage gibt es %d?" % jahr, "%d Feiertage gelten in allen Ländern, davon fallen %d auf einen Werktag." % (len(bund), len(wt))),
           ("Wann ist Ostern %d?" % jahr, "Ostersonntag ist am %s, Karfreitag am %s und Ostermontag am %s." % (dl(p), dl(p - 2 * J), dl(p + J))),
           ("Welches Bundesland hat die meisten Feiertage?", "Landesweit die meisten haben %s mit je %d Feiertagen. In Bayern kommen Mariä Himmelfahrt in überwiegend katholischen Gemeinden und das Friedensfest in Augsburg hinzu." % (
               " und ".join(F.LAENDER[k][1] for k in F.ALLE if zahl[k] == max(zahl.values())), max(zahl.values()))),
           ("Werden Feiertage am Wochenende nachgeholt?", "Nein. Die Feiertagsgesetze der Länder sehen keinen Ersatztag vor, wenn ein gesetzlicher Feiertag auf einen Samstag oder Sonntag fällt.")]
    site.page(L, chemin, "Feiertage %d in Deutschland: alle Termine nach Bundesland" % jahr,
              "Gesetzliche Feiertage %d in Deutschland: bundesweite Termine und Feiertage aller 16 Bundesländer mit Wochentag. Kalenderdatei (.ics) zum Import." % jahr,
              "Feiertage %d in Deutschland" % jahr, corps, chapo="Die bundesweiten Feiertage %d und alle Feiertage der 16 Länder, mit Wochentag und Quelle." % jahr,
              sur="Gesetzliche Feiertage", fil=[("Feiertage %d" % jahr, chemin)], faq=faq, nav_actif="/de/feiertage-{a}",
              dataset=dict(name="Gesetzliche Feiertage %d in Deutschland" % jahr, url=R.url(chemin),
                           description="Gesetzliche Feiertage %d in allen 16 deutschen Ländern, ermittelt aus den Feiertagsgesetzen der Länder und dem Einigungsvertrag." % jahr,
                           isBasedOn=[S["de-" + k]["url"] for k in F.ALLE], temporalCoverage=str(jahr), spatialCoverage="Deutschland",
                           distribution=[{"@type": "DataDownload", "encodingFormat": "text/calendar", "contentUrl": R.url(ics)}]))


def seite_feiertage_land(site, jahr, k):
    slug, name = F.LAENDER[k]
    fe = F.feries_de(jahr, k)
    voll = [f for f in fe if not f["partiel"] and f["cle"] not in ("ostersonntag", "pfingstsonntag")]
    chemin = "/de/feiertage-%d-%s" % (jahr, slug)
    ics = ics_feiertage(site, jahr, k)
    extra = [f for f in fe if f["cle"] not in {g["cle"] for g in F.feries_de(jahr)}]
    corps = R.bloc_compte(liste_compte(k), L)
    corps += "<h2>Gesetzliche Feiertage %d %s</h2>\n" % (jahr, im(k))
    corps += R.tableau_feries(fe, L, colonne_note=True)
    corps += R.bloc_boutons(L, ics=ics, imprimer=True)
    corps += "<h2>Was gilt nur %s?</h2>\n" % im(k)
    if extra:
        corps += "<p>Zu den 9 bundesweiten Feiertagen kommen %s hinzu:</p>\n<ul>" % im(k) + "".join(
            "<li><strong>%s</strong> (%s)%s</li>" % (escape(f["nom"]), dl(f["date"]), (": " + escape(f["note"])) if f["note"] else "") for f in extra) + "</ul>\n"
    else:
        corps += "<p>%s gelten %d gesetzliche Feiertage: genau die 9 bundesweiten Feiertage, ohne zusätzliche Landesfeiertage.</p>\n" % (im(k).capitalize(), len(fe))
    corps += "<p>Damit hat %s %d landesweite Feiertage im Jahr %d, von denen %d auf einen Werktag fallen.</p>\n" % (
        name, len(voll), jahr, len([f for f in voll if f["date"].weekday() < 5]))
    br = C.ponts([f for f in fe if not f["partiel"]])
    corps += "<h2>Brückentage %d %s</h2>\n" % (jahr, im(k))
    if br:
        corps += "<ul>" + "".join("<li>%s am %s: Urlaubstag am <strong>%s</strong> ergibt %d freie Tage am Stück.</li>" % (
            escape(x["ferie"]["nom"]), dl(x["ferie"]["date"], False), dl(x["pont"], False), x["jours"]) for x in br) + "</ul>\n"
    else:
        corps += "<p>Kein landesweiter Feiertag fällt %d auf einen Dienstag oder Donnerstag.</p>\n" % jahr
    if jahr in V.ferien_jahre_vollstaendig():
        corps += '<p><a href="/de/ferien-%d-%s">Schulferien %d %s</a></p>\n' % (jahr, slug, jahr, im(k))
    corps += R.bloc_sources(["de-" + k, "de-bmi", "algo-paques"], L)
    corps += andere_jahre("/de/feiertage-%%d-%s" % slug, jahr)
    corps += R.puces([("/de/feiertage-%d-%s" % (jahr, F.LAENDER[x][0]), F.LAENDER[x][1]) for x in F.ALLE], chemin)
    teil = [f["nom"] for f in fe if f["partiel"]]
    faq = [("Wie viele Feiertage hat %s %d?" % (name, jahr), "%d landesweite gesetzliche Feiertage%s." % (len(voll), (" (dazu, nur in einem Teil der Gemeinden: " + ", ".join(teil) + ")") if teil else ""))]
    for f in extra[:3]:
        faq.append(("Ist %s %d %s ein Feiertag?" % (f["nom"], jahr, im(k)), ("Ja, %s ist %s gesetzlicher Feiertag%s. %d fällt er auf %s." % (
            f["nom"], im(k), " – aber nur in einem Teil der Gemeinden" if f["partiel"] else "", jahr, dl(f["date"])))))
    if not any(f["cle"] == "reformationstag" for f in fe):
        faq.append(("Ist der Reformationstag %s ein Feiertag?" % im(k), "Nein, der 31. Oktober ist %s kein gesetzlicher Feiertag." % im(k)))
    site.page(L, chemin, "Feiertage %d %s: alle Termine mit Wochentag" % (jahr, name),
              "Alle gesetzlichen Feiertage %d %s mit Datum und Wochentag, Brückentage und Kalenderdatei (.ics) zum Import." % (jahr, im(k)),
              "Feiertage %d %s" % (jahr, im(k)), corps, chapo="Alle gesetzlichen Feiertage %d %s, mit Wochentag, Brückentagen und Rechtsgrundlage." % (jahr, im(k)),
              sur=name, fil=[("Feiertage %d" % jahr, "/de/feiertage-%d" % jahr), (name, chemin)], faq=faq, nav_actif="/de/feiertage-{a}")


# ============================================================================================ Brückentage

def seite_brueckentage(site, jahr):
    chemin = "/de/brueckentage-%d" % jahr
    tab = F.tableau_de(jahr)
    corps = "<p>Ein <strong>Brückentag</strong> liegt zwischen einem Feiertag und dem Wochenende: Fällt ein Feiertag auf einen <strong>Dienstag</strong>, ist der Montag der Brückentag; fällt er auf einen <strong>Donnerstag</strong>, der Freitag. Mit einem Urlaubstag gibt es dann vier freie Tage am Stück.</p>\n"
    corps += "<h2>Brückentage %d</h2>\n" % jahr
    zeilen = []
    for cle, nom, d, etat, note in tab:
        if d.weekday() not in (1, 3):
            continue
        oui = [k for k in F.ALLE if etat[k] == "oui"]
        if not oui:
            continue
        x = C.ponts([dict(date=d, nom=nom)])[0]
        zeilen.append((cle, nom, d, oui, x))
    if zeilen:
        corps += '<div class="defile"><table><thead><tr><th scope="col">Feiertag</th><th scope="col">Brückentag</th><th scope="col">Wo?</th></tr></thead><tbody>\n'
        for cle, nom, d, oui, x in zeilen:
            wo = "bundesweit" if len(oui) == 16 else ", ".join('<abbr title="%s">%s</abbr>' % (F.LAENDER[k][1], KURZ[k]) for k in oui)
            corps += '<tr data-date="%s" data-src="de-alle"><td>%s<br><span class="petit">%s</span></td><td class="d"><strong>%s</strong><br><span class="petit">%s frei</span></td><td>%s</td></tr>\n' % (
                d.isoformat(), escape(nom), dl(d), dl(x["pont"], False), TX.nombre_jours(x["jours"], L), wo)
        corps += "</tbody></table></div>\n"
    else:
        corps += "<p>%d fällt kein Feiertag auf einen Dienstag oder Donnerstag.</p>\n" % jahr
    lang = [(nom, d, [k for k in F.ALLE if etat[k] == "oui"]) for cle, nom, d, etat, note in tab if d.weekday() in (0, 4) and any(etat[k] == "oui" for k in F.ALLE)]
    corps += "<h2>Lange Wochenenden ohne Urlaubstag</h2>\n"
    if lang:
        corps += "<ul>" + "".join("<li>%s, %s%s</li>" % (escape(n), dl(d), "" if len(o) == 16 else " (" + ", ".join(KURZ[k] for k in o) + ")") for n, d, o in lang) + "</ul>\n"
    else:
        corps += "<p>%d fällt kein Feiertag auf einen Montag oder Freitag.</p>\n" % jahr
    corps += "<h2>Brückentage nach Bundesland</h2>\n" + R.puces([("/de/feiertage-%d-%s" % (jahr, F.LAENDER[k][0]), F.LAENDER[k][1]) for k in F.ALLE])
    corps += "<p>Ob ein Brückentag frei ist, entscheidet der Arbeitgeber oder ein Tarifvertrag; ein Anspruch besteht nicht. Schulen haben eigene, oft bewegliche Ferientage: siehe <a href=\"/de/ferien-%d\">Schulferien %d</a>.</p>\n" % (jahr, jahr)
    corps += R.bloc_sources(["de-alle", "algo-paques"], L)
    corps += andere_jahre("/de/brueckentage-%d", jahr)
    faq = [("Was ist ein Brückentag?", "Ein Arbeitstag zwischen einem Feiertag und dem Wochenende: der Montag bei einem Feiertag am Dienstag, der Freitag bei einem Feiertag am Donnerstag."),
           ("Wie viele bundesweite Brückentage gibt es %d?" % jahr, "%d: %s." % (len([z for z in zeilen if len(z[3]) == 16]), ", ".join("%s (%s)" % (dl(z[4]["pont"], False), z[1]) for z in zeilen if len(z[3]) == 16) or "keine"))]
    site.page(L, chemin, "Brückentage %d: Urlaub clever planen, alle Bundesländer" % jahr,
              "Brückentage %d in Deutschland: Feiertage am Dienstag oder Donnerstag, der passende Urlaubstag und lange Wochenenden, nach Bundesland." % jahr,
              "Brückentage %d" % jahr, corps, chapo="Welche Feiertage %d auf einen Dienstag oder Donnerstag fallen und welcher Urlaubstag sich lohnt." % jahr,
              sur="Feiertage", fil=[("Brückentage %d" % jahr, chemin)], faq=faq, nav_actif="/de/brueckentage-{a}")


# ============================================================================================ Ferien

def zelle(e):
    """30.03.–11.04. ; über den Jahreswechsel mit Jahr am Ende: 23.12.–09.01.2027"""
    ende = TX.date_courte(e["fin"], L) if e["fin"].year != e["debut"].year else TX.date_courte(e["fin"], L)[:6]
    t = TX.date_courte(e["debut"], L)[:6] + ("–" + ende if e["fin"] != e["debut"] else "")
    return t + ("*" if e["unterrichtsfrei"] else "")


def seite_ferien(site, jahr):
    chemin = "/de/ferien-%d" % jahr
    corps = '<p class="note info">Angegeben ist jeweils der erste und der letzte Ferientag. Mit * markierte Tage sind laut Kultusministerkonferenz schul- und unterrichtsfreie Tage (in der amtlichen Tabelle kursiv).</p>\n'
    for kat, titel in V.KATEGORIEN.items():
        corps += "<h2>%s %d</h2>\n" % (titel, jahr)
        corps += '<div class="defile"><table><thead><tr><th scope="col">Land</th><th scope="col">Termine</th></tr></thead><tbody>\n'
        for k in F.ALLE:
            ein = [e for e in V.ferien_de(jahr, F.LAENDER[k][1]) if e["kat"] == kat and (e["debut"].year == jahr or e["fin"].year == jahr)]
            # Weihnachten: nur die Ferien, die im Dezember dieses Jahres beginnen (die vom Vorjahr stehen auf der Vorjahresseite)
            if kat == "Weihnachten":
                ein = [e for e in ein if e["debut"].year == jahr]
            txt = ", ".join(zelle(e) for e in ein) or "–"
            corps += '<tr data-src="de-kmk"><td><a href="/de/ferien-%d-%s">%s</a></td><td class="d">%s</td></tr>\n' % (jahr, F.LAENDER[k][0], F.LAENDER[k][1], txt)
        corps += "</tbody></table></div>\n"
    corps += "<h2>Ferien nach Bundesland</h2>\n" + R.puces([("/de/ferien-%d-%s" % (jahr, F.LAENDER[k][0]), F.LAENDER[k][1]) for k in F.ALLE])
    corps += "<p>Die Sommerferien vereinbart die Kultusministerkonferenz langfristig; alle anderen Ferien legen die Länder selbst fest und melden sie der KMK, die sie veröffentlicht. Bei Fragen zu einzelnen Schulen ist die Schulverwaltung des Landes zuständig. Auf Sylt, Föhr, Amrum, Helgoland und den Halligen gelten für Sommer- und Herbstferien Sonderregelungen.</p>\n"
    corps += R.bloc_sources(["de-kmk"], L, '<p class="petit">Stand der KMK-Tabellen: %s.</p>' % ", ".join(V.stand_kmk()))
    corps += andere_jahre("/de/ferien-%d", jahr, V.ferien_jahre_vollstaendig())
    faq = [("Wer legt die Schulferien fest?", "Die Länder. Nur die Sommerferien werden von der Kultusministerkonferenz langfristig abgestimmt, damit nicht alle Länder gleichzeitig Ferien haben."),
           ("Was bedeutet das Sternchen?", "Es markiert Tage, die die Kultusministerkonferenz als schul- und unterrichtsfreie Tage kennzeichnet (zum Beispiel einzelne bewegliche Ferientage oder Brückentage).")]
    site.page(L, chemin, "Schulferien %d: alle Termine der 16 Bundesländer" % jahr,
              "Schulferien %d in allen Bundesländern: Winter-, Oster-, Pfingst-, Sommer-, Herbst- und Weihnachtsferien nach dem Ferienkalender der KMK." % jahr,
              "Schulferien %d" % jahr, corps, chapo="Alle Ferientermine %d der 16 Länder, nach dem amtlichen Ferienkalender der Kultusministerkonferenz." % jahr,
              sur="Ferienkalender", fil=[("Ferien %d" % jahr, chemin)], faq=faq, nav_actif="/de/ferien-{a}")


def seite_ferien_land(site, jahr, k):
    slug, name = F.LAENDER[k]
    chemin = "/de/ferien-%d-%s" % (jahr, slug)
    fer = V.ferien_de(jahr, name)
    corps = '<div class="defile"><table><thead><tr><th scope="col">Ferien</th><th scope="col">Von – bis</th><th scope="col">Tage</th></tr></thead><tbody>\n'
    for e in fer:
        n = (e["fin"] - e["debut"]).days + 1
        corps += '<tr data-date="%s" data-src="de-kmk"><td>%s%s<br><span class="petit">Schuljahr %s</span></td><td class="d">%s<br>%s</td><td>%d</td></tr>\n' % (
            e["debut"].isoformat(), V.KATEGORIEN[e["kat"]], ' <span class="etiq">unterrichtsfrei</span>' if e["unterrichtsfrei"] else "", e["schuljahr"],
            dl(e["debut"]), ("bis " + dl(e["fin"])) if e["fin"] != e["debut"] else "", n)
    corps += "</tbody></table></div>\n"
    corps += '<p class="petit">Erster und letzter Ferientag laut KMK. „Unterrichtsfrei“: in der amtlichen Tabelle kursiv gesetzte schul- und unterrichtsfreie Tage. Die Zahl der Tage zählt Kalendertage einschließlich Wochenenden.</p>\n'
    so = [e for e in fer if e["kat"] == "Sommer" and e["debut"].year == jahr]
    if so:
        s = so[0]
        corps += "<h2>Sommerferien %d %s</h2>\n<p>Die Sommerferien dauern vom %s bis %s, also %d Kalendertage.</p>\n" % (jahr, im(k), dl(s["debut"], False), dl(s["fin"]), (s["fin"] - s["debut"]).days + 1)
    corps += '<p><a href="/de/feiertage-%d-%s">Feiertage %d %s</a> · <a href="/de/ferien-%d">Ferien aller Länder</a></p>\n' % (jahr, slug, jahr, im(k), jahr)
    corps += R.bloc_sources(["de-kmk"], L)
    corps += andere_jahre("/de/ferien-%%d-%s" % slug, jahr, V.ferien_jahre_vollstaendig())
    corps += R.puces([("/de/ferien-%d-%s" % (jahr, F.LAENDER[x][0]), F.LAENDER[x][1]) for x in F.ALLE], chemin)
    faq = []
    if so:
        faq.append(("Wann sind Sommerferien %d %s?" % (jahr, im(k)), "Vom %s bis %s." % (dl(so[0]["debut"]), dl(so[0]["fin"]))))
    os_ = [e for e in fer if e["kat"] == "Ostern/Frühjahr" and e["debut"].year == jahr and not e["unterrichtsfrei"]]
    if os_:
        faq.append(("Wann sind Osterferien %d %s?" % (jahr, im(k)), "; ".join("Vom %s bis %s" % (dl(e["debut"], False), dl(e["fin"])) for e in os_) + "."))
    faq.append(("Woher stammen die Termine?", "Aus dem amtlichen Ferienkalender der Kultusministerkonferenz (KMK), in den die Länder ihre Ferientermine melden."))
    site.page(L, chemin, "Ferien %d %s: alle Schulferien mit Terminen" % (jahr, name),
              "Schulferien %d %s: Winter-, Oster-, Pfingst-, Sommer-, Herbst- und Weihnachtsferien mit erstem und letztem Ferientag, laut KMK." % (jahr, im(k)),
              "Schulferien %d %s" % (jahr, im(k)), corps, chapo="Alle Schulferien %d %s mit erstem und letztem Ferientag, nach dem amtlichen Ferienkalender." % (jahr, im(k)),
              sur=name, fil=[("Ferien %d" % jahr, "/de/ferien-%d" % jahr), (name, chemin)], faq=faq, nav_actif="/de/ferien-{a}")


# ============================================================================================ Kalender, KW, Ostern

def seite_kalender(site, jahr):
    bund = F.feries_de(jahr)
    marques = {f["date"]: ("f", f["nom"] + " (bundesweit)") for f in bund}
    for cle, nom, d, etat, note in F.tableau_de(jahr):
        if d not in marques and any(etat.values()):
            marques[d] = ("p", nom + " (" + ", ".join(KURZ[k] for k in F.ALLE if etat[k]) + ")")
    chemin = "/de/kalender-%d" % jahr
    corps = R.bloc_boutons(L, ics=ics_feiertage(site, jahr), imprimer=True)
    corps += '<div class="legende"><span><i class="f"></i>bundesweiter Feiertag</span><span><i class="p"></i>Feiertag in einzelnen Ländern</span><span>KW = Kalenderwoche</span></div>\n'
    corps += R.calendrier_annuel(jahr, L, marques, "kalender")
    corps += "<h2>%d auf einen Blick</h2>\n<ul>" % jahr
    corps += "<li>%d beginnt an einem %s und endet an einem %s.</li>" % (jahr, TX.jour_semaine(datetime.date(jahr, 1, 1), L), TX.jour_semaine(datetime.date(jahr, 12, 31), L))
    corps += "<li>%d Tage%s, <strong>%d Kalenderwochen</strong> (KW 1 beginnt am %s).</li>" % (366 if calendar_bissextile(jahr) else 365, " (Schaltjahr)" if calendar_bissextile(jahr) else "", C.nb_semaines_iso(jahr), dl(C.lundi_semaine(jahr, 1)))
    corps += "<li>Ostersonntag: %s.</li></ul>\n" % dl(C.paques(jahr))
    corps += "<h2>Bundesweite Feiertage %d</h2>\n" % jahr + R.tableau_feries(bund, L)
    corps += '<p><a href="/de/feiertage-%d">Alle Feiertage %d nach Bundesland</a> · <a href="/de/ferien-%d">Schulferien %d</a> · <a href="/de/kalenderwoche">Kalenderwochen</a></p>\n' % (jahr, jahr, jahr, jahr)
    corps += R.bloc_sources(["de-alle", "algo-paques", "iso-8601"], L)
    corps += andere_jahre("/de/kalender-%d", jahr)
    faq = [("Wie drucke ich den Kalender %d aus?" % jahr, "Mit der Schaltfläche „Drucken“ oder der Druckfunktion des Browsers: Die Seite passt sich automatisch an A4 quer an, alle 12 Monate auf einem Blatt."),
           ("Wie viele Kalenderwochen hat %d?" % jahr, "%d Kalenderwochen nach DIN EN ISO 8601." % C.nb_semaines_iso(jahr))]
    site.page(L, chemin, "Kalender %d zum Ausdrucken mit Feiertagen und KW" % jahr,
              "Kalender %d kostenlos zum Ausdrucken (A4 quer): 12 Monate mit Kalenderwochen, bundesweiten und regionalen Feiertagen." % jahr,
              "Kalender %d" % jahr, corps, chapo="Alle 12 Monate %d mit Kalenderwochen und Feiertagen, druckfertig auf einer A4-Seite." % jahr,
              sur="Zum Ausdrucken", fil=[("Kalender %d" % jahr, chemin)], faq=faq,
              alternates={"fr": "/calendrier-%d" % jahr, "es": "/es/calendario-%d" % jahr}, nav_actif="/de/kalender-{a}")


def seite_kw(site):
    auj = R.Contexte.aujourdhui
    a, s = C.semaine_iso(auj)
    lu = C.lundi_semaine(a, s)
    chemin = "/de/kalenderwoche"
    corps = '<p>Heute ist <span data-jour-long>%s</span>.</p>\n' % dl(auj)
    corps += '<p class="grande"><span class="cache">KW </span><span data-semaine-iso>%d</span></p>\n' % s
    corps += '<p>Kalenderwoche <strong data-semaine-iso>%d</strong> des Jahres <span data-semaine-annee>%d</span>: von Montag, <span data-semaine-du>%s</span>, bis Sonntag, <span data-semaine-au>%s</span>.</p>\n' % (
        s, a, TX.date_longue(lu, L, jour=False), TX.date_longue(lu + 6 * J, L, jour=False))
    corps += "<h2>So werden Kalenderwochen gezählt</h2>\n"
    corps += "<p>In Deutschland gilt die Norm <strong>DIN EN ISO 8601</strong>: Eine Woche beginnt am Montag, und die <strong>KW 1</strong> ist die Woche mit dem ersten Donnerstag des Jahres (also die Woche, in der der 4. Januar liegt). Die ersten Januartage können deshalb noch zur letzten KW des Vorjahres gehören.</p>\n"
    corps += "<p>Ein Jahr hat 52 oder 53 Kalenderwochen. 53 sind es, wenn das Jahr an einem Donnerstag beginnt oder als Schaltjahr an einem Mittwoch. <strong>2026 hat 53 Kalenderwochen</strong>, 2027 und 2028 haben 52. Das nächste Jahr mit KW 53 nach 2026 ist %d.</p>\n" % next(x for x in range(2027, 2100) if C.nb_semaines_iso(x) == 53)
    for an in A:
        corps += "<h2>Kalenderwochen %d (%d KW)</h2>\n" % (an, C.nb_semaines_iso(an))
        corps += "<details%s><summary>Alle %d Kalenderwochen %d anzeigen</summary>\n%s</details>\n" % (" open" if an == a else "", C.nb_semaines_iso(an), an, table_semaines(an, L))
    corps += R.bloc_sources(["iso-8601"], L)
    faq = [("Welche KW ist heute?", "Die aktuelle Kalenderwoche steht oben auf dieser Seite und wird mit der Uhr Ihres Geräts berechnet."),
           ("Hat 2026 eine KW 53?", "Ja. 2026 beginnt an einem Donnerstag und hat deshalb 53 Kalenderwochen. Die KW 53 dauert von Montag, 28. Dezember 2026, bis Sonntag, 3. Januar 2027."),
           ("Wann beginnt die KW 1 2027?", "Am Montag, 4. Januar 2027. Der 1. Januar 2027 gehört noch zur KW 53 des Jahres 2026.")]
    site.page(L, chemin, "Kalenderwoche heute: welche KW haben wir? (ISO 8601)",
              "Die aktuelle Kalenderwoche nach DIN EN ISO 8601 und alle KW 2026, 2027 und 2028 mit Datum von Montag bis Sonntag.",
              "Welche Kalenderwoche ist heute?", corps, chapo="Die aktuelle KW nach DIN EN ISO 8601 und alle Kalenderwochen von 2026 bis 2028.",
              sur="Kalenderwoche", fil=[("Kalenderwoche", chemin)], faq=faq,
              alternates={"fr": "/numero-de-semaine", "es": "/es/numero-de-semana"}, nav_actif="/de/kalenderwoche")


def seite_ostern(site, jahr):
    m = C.fetes_mobiles(jahr)
    p = m["paques"]
    chemin = "/de/ostern-%d" % jahr
    corps = '<p class="grande" style="font-size:clamp(40px,11vw,64px)">%s</p>\n' % TX.date_longue(p, L, annee=False)
    corps += "<p><strong>Ostersonntag %d ist am %s.</strong> Karfreitag (%s) und Ostermontag (%s) sind in allen Bundesländern gesetzliche Feiertage.</p>\n" % (jahr, dl(p), dl(m["vendredi_saint"], False), dl(m["lundi_paques"], False))
    corps += R.bloc_compte([(m["vendredi_saint"], "Karfreitag %d" % jahr), (m["lundi_paques"], "Ostermontag %d" % jahr)] + [x for a in A if a > jahr for x in ((C.fetes_mobiles(a)["vendredi_saint"], "Karfreitag %d" % a), (C.fetes_mobiles(a)["lundi_paques"], "Ostermontag %d" % a))], L, "Ostern")
    corps += "<h2>Bewegliche Feiertage und Festtage %d</h2>\n" % jahr
    zeilen = [("Weiberfastnacht", p - 52 * J, ""), ("Rosenmontag", p - 48 * J, "kein gesetzlicher Feiertag"), ("Aschermittwoch", m["cendres"], "Beginn der Fastenzeit"),
              ("Palmsonntag", m["rameaux"], ""), ("Gründonnerstag", m["jeudi_saint"], ""), ("Karfreitag", m["vendredi_saint"], "gesetzlicher Feiertag, bundesweit"),
              ("Ostersonntag", p, "in Brandenburg gesetzlich genannt"), ("Ostermontag", m["lundi_paques"], "gesetzlicher Feiertag, bundesweit"),
              ("Christi Himmelfahrt", m["ascension"], "gesetzlicher Feiertag, bundesweit"), ("Pfingstsonntag", m["pentecote"], "in Brandenburg gesetzlich genannt"),
              ("Pfingstmontag", m["lundi_pentecote"], "gesetzlicher Feiertag, bundesweit"), ("Fronleichnam", m["fete_dieu"], "Feiertag in BW, BY, HE, NW, RP, SL; teilweise in SN und TH")]
    corps += '<div class="defile"><table><thead><tr><th scope="col">Tag</th><th scope="col">Datum</th><th scope="col">Hinweis</th></tr></thead><tbody>\n'
    for n, d, h in zeilen:
        corps += '<tr data-date="%s" data-src="algo-paques"><td>%s</td><td class="d">%s</td><td class="petit">%s</td></tr>\n' % (d.isoformat(), n, dl(d), h)
    corps += "</tbody></table></div>\n"
    if jahr in V.ferien_jahre_vollstaendig():
        corps += "<h2>Osterferien %d nach Bundesland</h2>\n" % jahr
        corps += '<div class="defile"><table><thead><tr><th scope="col">Land</th><th scope="col">Oster-/Frühjahrsferien</th></tr></thead><tbody>\n'
        for k in F.ALLE:
            ein = [e for e in V.ferien_de(jahr, F.LAENDER[k][1]) if e["kat"] == "Ostern/Frühjahr" and e["debut"].year == jahr]
            corps += '<tr data-src="de-kmk"><td><a href="/de/ferien-%d-%s">%s</a></td><td class="d">%s</td></tr>\n' % (jahr, F.LAENDER[k][0], F.LAENDER[k][1], ", ".join(zelle(e) for e in ein) or "–")
        corps += '</tbody></table></div>\n<p class="petit">* schul- und unterrichtsfreier Tag laut KMK.</p>\n'
    corps += "<h2>Wie wird das Osterdatum berechnet?</h2>\n<p>Ostern ist der erste Sonntag nach dem ersten Frühlingsvollmond; als Frühlingsanfang gilt dabei fest der 21. März, und der Vollmond wird nach kirchlichen Tabellen bestimmt, nicht astronomisch. Ostersonntag liegt deshalb immer zwischen dem <strong>22. März</strong> und dem <strong>25. April</strong>. Die Daten auf dieser Seite berechnet der Algorithmus von Meeus/Jones/Butcher für den gregorianischen Kalender. Orthodoxe Kirchen feiern Ostern nach dem julianischen Kalender oft an einem anderen Tag.</p>\n"
    corps += "<h2>Ostersonntag 2020 bis 2040</h2>\n" + table_paques(L, jahr)
    corps += R.bloc_sources(["algo-paques", "de-kmk", "de-alle"], L)
    corps += andere_jahre("/de/ostern-%d", jahr)
    faq = [("Wann ist Ostern %d?" % jahr, "Ostersonntag ist am %s, Ostermontag am %s." % (dl(p), dl(m["lundi_paques"]))),
           ("Wann ist Karfreitag %d?" % jahr, "Am %s. Karfreitag ist in allen Bundesländern ein gesetzlicher Feiertag." % dl(m["vendredi_saint"])),
           ("Wann ist Pfingsten %d?" % jahr, "Pfingstsonntag ist am %s, Pfingstmontag am %s." % (dl(m["pentecote"]), dl(m["lundi_pentecote"]))),
           ("Ist Gründonnerstag ein Feiertag?", "Nein, Gründonnerstag ist kein gesetzlicher Feiertag. In Baden-Württemberg ist er ein kirchlicher Feiertag und schulfrei.")]
    site.page(L, chemin, "Ostern %d am %s: Karfreitag, Ostermontag, Osterferien" % (jahr, TX.jour_mois(p, L)),
              "Ostern %d fällt auf den %s. Karfreitag, Ostermontag, Pfingsten, Fronleichnam und die Osterferien %d aller Bundesländer." % (jahr, TX.jour_mois(p, L), jahr),
              "Ostern %d" % jahr, corps, chapo="Das Osterdatum %d, alle davon abhängigen Feiertage und die Osterferien in den 16 Ländern." % jahr,
              sur="Bewegliche Feiertage", fil=[("Ostern %d" % jahr, chemin)], faq=faq,
              alternates={"fr": "/paques-%d" % jahr, "es": "/es/semana-santa-%d" % jahr}, nav_actif="/de/ostern-{a}")


# ============================================================================================ Start, Impressum

def seite_start(site):
    a = R.annee_nav()
    corps = R.bloc_compte(liste_compte(), L, "Nächster bundesweiter Feiertag")
    ferien_ok = V.ferien_jahre_vollstaendig()
    corps += R.bloc_acces_annees(L, {an: [("/de/feiertage-%d" % an, "Feiertage %d" % an), ("/de/brueckentage-%d" % an, "Brückentage %d" % an)]
                                     + ([("/de/ferien-%d" % an, "Schulferien %d" % an)] if an in ferien_ok else [])
                                     + [("/de/kalender-%d" % an, "Kalender %d zum Ausdrucken" % an)] for an in A})
    auj = R.Contexte.aujourdhui
    futurs = [f for an in A for f in F.feries_de(an) if f["date"] >= auj][:5]
    corps += "<h2>Die nächsten bundesweiten Feiertage</h2>\n<ul>" + "".join("<li><strong>%s</strong>: %s</li>" % (escape(f["nom"]), dl(f["date"])) for f in futurs) + "</ul>\n"
    corps += "<h2>Bundesland wählen</h2>\n" + R.puces([("/de/feiertage-%d" % a, "Alle Länder")] + [("/de/feiertage-%d-%s" % (a, F.LAENDER[k][0]), F.LAENDER[k][1]) for k in F.ALLE])
    corps += '<h3>Andere Länder</h3>\n<ul class="puces"><li><a href="/" lang="fr">France</a></li><li><a href="/es" lang="es">España</a></li></ul>\n'
    corps += "<h2>Alle Kalender</h2>\n"
    liens = [("/de/feiertage-%d" % an, "Feiertage %d" % an, "Bundesweit und nach Bundesland.") for an in A]
    liens += [("/de/brueckentage-%d" % an, "Brückentage %d" % an, "Urlaubstage geschickt legen.") for an in A]
    liens += [("/de/ferien-%d" % an, "Schulferien %d" % an, "Alle 16 Länder, laut KMK.") for an in V.ferien_jahre_vollstaendig()]
    liens += [("/de/kalender-%d" % an, "Kalender %d" % an, "Zum Ausdrucken, mit KW.") for an in A]
    liens += [("/de/ostern-%d" % an, "Ostern %d" % an, "Ostern, Pfingsten, Osterferien.") for an in A]
    liens.append(("/de/kalenderwoche", "Kalenderwoche", "Die aktuelle KW und alle Wochen."))
    corps += R.cartes(liens)
    corps += "<h2>Woher stammen die Daten?</h2>\n<p>Die Feiertage stammen aus den Feiertagsgesetzen der 16 Länder und dem Einigungsvertrag, die Schulferien aus dem Ferienkalender der Kultusministerkonferenz. Bewegliche Feiertage werden berechnet. Jede Seite nennt ihre Quellen mit Abrufdatum.</p>\n"
    faq = [("Ist die Seite kostenlos?", "Ja. Keine Anmeldung, keine Werbung, keine Cookies, nur eine cookiefreie Reichweitenmessung des Hosters."),
           ("Wie übernehme ich die Feiertage in meinen Kalender?", "Auf jeder Feiertagsseite lädt die Schaltfläche „In meinen Kalender“ eine .ics-Datei herunter, die Google Kalender, Apple Kalender und Outlook importieren können.")]
    site.page(L, "/de", "Feiertage, Brückentage und Schulferien 2026, 2027 und 2028",
              "Gesetzliche Feiertage aller Bundesländer, Brückentage, Schulferien, Kalender zum Ausdrucken und Kalenderwoche: amtliche Termine 2026 bis 2028.",
              "Feiertage, Ferien und Kalender", corps, chapo="Amtliche Termine für Deutschland von 2026 bis 2028, mit Quellenangabe.",
              sur="Kalender " + " · ".join(str(x) for x in R.annees_mises_en_avant()), faq=faq, alternates={"fr": "/", "es": "/es"})


IMPRESSUM = """<section>
<h2>1. Anbieter</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, Einzelunternehmer (Frankreich)<br>13 rue Boitant, 16700 Ruffec, Frankreich<br>SIREN: 131 256 091, RCS Angoulême<br>Umsatzsteuer: Kleinunternehmerregelung nach französischem Recht (Art. 293 B CGI), keine USt-IdNr.<br>Telefon: +33 6 87 91 02 14<br>E-Mail: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Verantwortlich für den Inhalt: Maximilien BOIREAU</p>
<h2>2. Hosting</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, USA<br><a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Ihre Daten</h2>
<p>Diese Website hat keine Benutzerkonten, keine Formulare und keine Werbung. Sie setzt keine Cookies, nutzt kein Werkzeug zur Reichweitenmessung und greift nicht auf Informationen in Ihrem Endgerät zu, die nicht für die Anzeige nötig sind. Countdown und Kalenderwoche werden in Ihrem Browser mit der Uhr Ihres Geräts berechnet; dabei wird nichts übertragen.</p>
<p>Der Hosting-Anbieter Cloudflare kann eine cookiefreie Reichweitenmessung (Cloudflare Web Analytics) aktivieren: Ist sie aktiv, zählt sie Besuche und Ladezeiten der Seiten; laut Cloudflare verfolgt sie Personen nicht über Websites hinweg und identifiziert sie nicht per Fingerprinting.</p>
<p><strong>Server-Protokolle.</strong> Beim Aufruf der Seiten verarbeitet der Hosting-Anbieter Cloudflare technische Verbindungsdaten (IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browserangaben), um die Website auszuliefern und vor Missbrauch zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einem sicheren und stabilen Betrieb der Website). Verantwortlicher ist DIG16 (Angaben oben); Cloudflare handelt als Auftragsverarbeiter. DIG16 wertet diese Daten nicht aus, um Besucher zu identifizieren, und nutzt sie nicht zu Werbezwecken. Wie lange Cloudflare seine technischen Protokolle aufbewahrt, bestimmt Cloudflare nach seiner eigenen <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Datenschutzerklärung</a>.</p>
<p><strong>Übermittlung in die USA.</strong> Cloudflare, Inc. hat seinen Sitz in den USA. Nach den Angaben von Cloudflare stützt sich die Übermittlung auf die Zertifizierung unter dem EU-U.S. Data Privacy Framework und, falls diese entfällt, auf die EU-Standardvertragsklauseln.</p>
<p><strong>Ihre Rechte.</strong> Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21). Schreiben Sie dazu an <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. DIG16 speichert selbst keine Verbindungsdaten der Besucher; Auskünfte zu den Protokollen kann nur Cloudflare erteilen.</p>
<p><strong>Beschwerderecht.</strong> Sie können sich bei einer Datenschutz-Aufsichtsbehörde beschweren, insbesondere bei der französischen CNIL (<a href="https://www.cnil.fr/" rel="noopener">cnil.fr</a>), da DIG16 in Frankreich niedergelassen ist, oder bei der Aufsichtsbehörde Ihres Wohnorts.</p>
<h2>4. Richtigkeit der Angaben</h2>
<p>Die Termine stammen aus den auf jeder Seite genannten amtlichen Quellen (Feiertagsgesetze der Länder, Einigungsvertrag, Ferienkalender der Kultusministerkonferenz); bewegliche Feiertage werden berechnet. Trotz sorgfältiger Prüfung sind Fehler oder spätere Änderungen möglich; verbindlich sind allein die amtlichen Veröffentlichungen. Hinweise zu Brückentagen und Arbeit an Feiertagen sind allgemein und keine Rechtsberatung. Fehler melden: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>.</p>
<h2>5. Urheberrecht</h2>
<p>Gestaltung, Texte und Programmcode dieser Website sind urheberrechtlich geschützt (DIG16). Die Termine selbst stammen aus amtlichen Werken und dürfen frei verwendet werden; die .ics-Dateien dürfen importiert und weitergegeben werden.</p>
</section>"""


def seite_impressum(site):
    site.page(L, "/de/impressum", "Impressum und Datenschutz",
              "Impressum und Datenschutzhinweise: Anbieter DIG16, Hosting bei Cloudflare, Quellen der Termine und Umgang mit Ihren Daten.",
              "Impressum und Datenschutz", IMPRESSUM, chapo="Stand: %s." % TX.date_longue(R.Contexte.aujourdhui, L, jour=False),
              fil=[("Impressum", "/de/impressum")], index=False, alternates={"fr": "/mentions-legales", "es": "/es/aviso-legal"})


def construire(site):
    seite_start(site)
    for a in A:
        seite_feiertage(site, a)
        for k in F.ALLE:
            seite_feiertage_land(site, a, k)
        seite_brueckentage(site, a)
        seite_kalender(site, a)
        seite_ostern(site, a)
    for a in V.ferien_jahre_vollstaendig():
        seite_ferien(site, a)
        for k in F.ALLE:
            seite_ferien_land(site, a, k)
    seite_kw(site)
    seite_impressum(site)
