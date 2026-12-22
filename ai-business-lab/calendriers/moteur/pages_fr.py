"""Pages en français (France)."""
import datetime
from html import escape
from . import calcul as C, feries as F, vacances as V, textes as TX, rendu as R
from .sources import S

L = "fr"
A = F.ANNEES
J = datetime.timedelta(days=1)


def dl(d, annee=True):
    return TX.date_longue(d, L, annee=annee)


def alt_annee(annee, type_):
    """Pages équivalentes dans les autres langues (même contenu, autre langue/pays de référence)."""
    if type_ == "calendrier":
        return {"de": "/de/kalender-%d" % annee, "es": "/es/calendario-%d" % annee}
    if type_ == "paques":
        return {"de": "/de/ostern-%d" % annee, "es": "/es/semana-santa-%d" % annee}
    return None


def autres_annees(modele, annee, annees=A):
    return '<p class="petit">%s : %s</p>\n' % (TX.UI[L]["annees"], " · ".join(
        ('<a href="%s">%d</a>' % (modele % a, a)) if a != annee else "<strong>%d</strong>" % a for a in annees))


def liste_compte(region="metropole"):
    return [(f["date"], f["nom"]) for a in A for f in F.feries_fr(a, region)]


def ics_feries(site, annee, region):
    nom_r = F.REGIONS_FR[region]["nom"]
    chemin = "/ics/jours-feries-%d-%s.ics" % (annee, "france" if region == "metropole" else region)
    evts = [dict(date=f["date"], titre=f["nom"], description="Jour férié %s (%s). Source : %s" % (
        F.REGIONS_FR[region]["dans"], S[f["src"]]["titre"], S[f["src"]]["url"])) for f in F.feries_fr(annee, region)]
    site.ics(chemin, "Jours fériés %d – %s" % (annee, nom_r), evts, L)
    return chemin


# ============================================================================================ jours fériés

def page_feries(site, annee):
    fe = F.feries_fr(annee)
    semaine = [f for f in fe if f["date"].weekday() < 5]
    we = [f for f in fe if f["date"].weekday() >= 5]
    po = C.ponts(fe)
    ics = ics_feries(site, annee, "metropole")
    p = C.paques(annee)
    chemin = "/jours-feries-%d" % annee
    corps = R.bloc_compte(liste_compte(), L)
    corps += "<h2>Les 11 jours fériés de %d</h2>\n" % annee
    corps += R.tableau_feries(fe, L, colonne_note=True)
    corps += R.bloc_boutons(L, ics=ics, imprimer=True)
    corps += "<h2>%d en bref</h2>\n" % annee
    corps += "<p>En %d, <strong>%d jours fériés tombent en semaine</strong>, du lundi au vendredi" % (annee, len(semaine))
    if we:
        corps += ", et %d un samedi ou un dimanche : %s." % (len(we), ", ".join("%s (%s)" % (escape(f["nom"]), dl(f["date"], False)) for f in we))
    else:
        corps += " : aucun ne tombe un samedi ou un dimanche."
    corps += "</p>\n<p>Pâques tombe le %s : le lundi de Pâques est donc le %s, l'Ascension le %s et le lundi de Pentecôte le %s. " % (
        dl(p, False), dl(p + J, False), dl(p + 39 * J, False), dl(p + 50 * J, False))
    corps += "Les autres jours fériés ont une date fixe.</p>\n"
    if po:
        corps += "<p><strong>%d pont%s possible%s</strong> : %s. <a href=\"/ponts-%d\">Voir les ponts %d</a>.</p>\n" % (
            len(po), "s" if len(po) > 1 else "", "s" if len(po) > 1 else "",
            ", ".join("%s (%s)" % (dl(x["pont"], False), escape(x["ferie"]["nom"])) for x in po), annee, annee)
    else:
        corps += '<p>Aucun jour férié ne tombe un mardi ou un jeudi : pas de pont en %d. <a href="/ponts-%d">Le détail</a>.</p>\n' % (annee, annee)
    # Alsace-Moselle et outre-mer
    m = C.fetes_mobiles(annee)
    corps += "<h2>Alsace-Moselle et outre-mer</h2>\n"
    corps += "<p>Dans le Bas-Rhin, le Haut-Rhin et la Moselle, deux jours s'ajoutent : le <strong>Vendredi saint</strong> (%s), férié dans les communes ayant un temple protestant ou une église mixte, et la <strong>Saint-Étienne</strong> (%s).</p>\n" % (
        dl(m["vendredi_saint"], False), dl(datetime.date(annee, 12, 26), False))
    corps += "<p>Dans cinq départements d'outre-mer, la commémoration de l'abolition de l'esclavage est un jour férié :</p>\n"
    corps += '<div class="defile"><table><thead><tr><th scope="col">Territoire</th><th scope="col">Date</th><th scope="col">Jour</th></tr></thead><tbody>\n'
    for cle in ("mayotte", "martinique", "guadeloupe", "guyane", "la-reunion"):
        d = datetime.date(annee, *F.REGIONS_FR[cle]["esclavage"])
        corps += '<tr data-date="%s" data-src="fr-ct-l3422-2"><td><a href="/jours-feries-%d-%s">%s</a></td><td class="d">%s</td><td>%s</td></tr>\n' % (
            d.isoformat(), annee, cle, F.REGIONS_FR[cle]["nom"], TX.jour_mois(d, L), TX.jour_semaine(d, L))
    corps += "</tbody></table></div>\n"
    corps += R.puces([("/jours-feries-%d-%s" % (annee, c), "Jours fériés %d %s" % (annee, F.REGIONS_FR[c]["court"])) for c in F.REGIONS_FR if c != "metropole"])
    corps += "<h2>Férié ne veut pas dire chômé</h2>\n"
    corps += "<p>L'article L3133-1 du Code du travail fixe la liste des 11 fêtes légales. Il ne dit pas, à lui seul, si vous travaillez ce jour-là : cela dépend de votre contrat, de la convention collective et de l'organisation de votre employeur. Le lundi de Pentecôte, par exemple, sert souvent de journée de solidarité. En cas de doute, renseignez-vous auprès de votre employeur ou de vos représentants du personnel.</p>\n"
    corps += R.bloc_sources(["fr-ct-l3133-1", "fr-ct-l3134-13", "fr-ct-l3422-2", "algo-paques"], L,
                            '<p class="petit">Les dates de Pâques, de l\'Ascension et de la Pentecôte sont calculées avec l\'algorithme de Meeus/Jones/Butcher, contrôlé sur des années connues.</p>')
    corps += autres_annees("/jours-feries-%d", annee)
    faq = [
        ("Combien y a-t-il de jours fériés en %d ?" % annee,
         "La France métropolitaine compte 11 jours fériés en %d, dont %d en semaine. L'Alsace-Moselle en compte 13 et les cinq départements d'outre-mer 12, avec la commémoration de l'abolition de l'esclavage." % (annee, len(semaine))),
        ("Quelle est la date du lundi de Pâques %d ?" % annee,
         "Le lundi de Pâques %d tombe le %s, puisque Pâques est le %s." % (annee, dl(p + J), dl(p))),
        ("Quand tombe l'Ascension en %d ?" % annee,
         "L'Ascension tombe le %s, 39 jours après Pâques. C'est toujours un jeudi." % dl(p + 39 * J)),
        ("Le lundi de Pentecôte est-il férié ?",
         "Oui, il figure dans la liste de l'article L3133-1 du Code du travail. Mais il est souvent choisi comme journée de solidarité : votre employeur peut alors vous demander de travailler ce jour-là. En %d, il tombe le %s." % (annee, dl(p + 50 * J))),
        ("Un jour férié qui tombe un dimanche est-il reporté ?",
         "L'article L3133-1 du Code du travail dresse la liste des fêtes légales sans prévoir de jour de remplacement. Certaines conventions collectives ou accords d'entreprise prévoient des règles particulières : renseignez-vous auprès de votre employeur."),
    ]
    site.page(L, chemin, "Jours fériés %d en France : les 11 dates et jours de la semaine" % annee,
              "Liste des 11 jours fériés %d en France, avec le jour de la semaine, les ponts, l'Alsace-Moselle et l'outre-mer. Fichier .ics pour votre agenda." % annee,
              "Jours fériés %d en France" % annee, corps,
              chapo="Les 11 jours fériés de %d en métropole, leur jour de la semaine, et les jours propres à l'Alsace-Moselle et à l'outre-mer." % annee,
              sur="Calendrier officiel", fil=[("Jours fériés %d" % annee, chemin)], faq=faq, nav_actif="/jours-feries-{a}",
              dataset=dict(name="Jours fériés %d en France" % annee, url=R.url(chemin),
                           description="Liste des jours fériés légaux en France pour l'année %d (métropole, Alsace-Moselle, départements d'outre-mer), établie à partir du Code du travail." % annee,
                           isBasedOn=[S["fr-ct-l3133-1"]["url"], S["fr-ct-l3134-13"]["url"], S["fr-ct-l3422-2"]["url"]],
                           temporalCoverage=str(annee), spatialCoverage="France",
                           distribution=[{"@type": "DataDownload", "encodingFormat": "text/calendar", "contentUrl": R.url(ics)}]))


def page_feries_region(site, annee, region):
    r = F.REGIONS_FR[region]
    fe = F.feries_fr(annee, region)
    ics = ics_feries(site, annee, region)
    chemin = "/jours-feries-%d-%s" % (annee, region)
    nb = len(fe)
    corps = R.bloc_compte(liste_compte(region), L)
    corps += "<h2>Les %d jours fériés de %d %s</h2>\n" % (nb, annee, r["dans"])
    corps += R.tableau_feries(fe, L, colonne_note=True)
    corps += R.bloc_boutons(L, ics=ics, imprimer=True)
    if region == "alsace-moselle":
        m = C.fetes_mobiles(annee)
        corps += "<h2>Ce qui change par rapport au reste de la France</h2>\n"
        corps += "<p>Le droit local d'Alsace-Moselle (article L3134-13 du Code du travail) ajoute deux jours aux 11 fêtes légales nationales :</p>\n<ul>"
        corps += "<li><strong>le Vendredi saint</strong>, %s, férié <em>dans les communes ayant un temple protestant ou une église mixte</em> ;</li>" % dl(m["vendredi_saint"])
        corps += "<li><strong>le second jour de Noël</strong>, la Saint-Étienne, %s.</li></ul>\n" % dl(datetime.date(annee, 12, 26))
        corps += "<p>Ces règles s'appliquent dans le Bas-Rhin, le Haut-Rhin et la Moselle.</p>\n"
        src = ["fr-ct-l3133-1", "fr-ct-l3134-13", "algo-paques"]
        faq = [("Le Vendredi saint est-il férié partout en Alsace-Moselle ?",
                "Le texte (article L3134-13 du Code du travail) le rend férié dans les communes ayant un temple protestant ou une église mixte. En %d, il tombe le %s." % (annee, dl(m["vendredi_saint"]))),
               ("Le 26 décembre est-il férié en Alsace-Moselle ?",
                "Oui. Le premier et le second jour de Noël sont fériés en Moselle, dans le Bas-Rhin et le Haut-Rhin. En %d, le 26 décembre est un %s." % (annee, TX.jour_semaine(datetime.date(annee, 12, 26), L))),
               ("Combien de jours fériés en Alsace-Moselle en %d ?" % annee, "%d : les 11 jours fériés nationaux, le Vendredi saint et la Saint-Étienne." % nb)]
    else:
        ab = next(f for f in fe if f["cle"] == "abolition")
        corps += "<h2>Commémoration de l'abolition de l'esclavage</h2>\n"
        corps += "<p>%s, le jour férié propre au territoire est le <strong>%s</strong>, date de la commémoration de l'abolition de l'esclavage fixée par l'article L3422-2 du Code du travail. En %d, c'est un %s.</p>\n" % (
            (r["dans"][:1].upper() + r["dans"][1:]), TX.jour_mois(ab["date"], L), annee, TX.jour_semaine(ab["date"], L))
        corps += "<p>Les autres jours fériés sont les mêmes qu'en métropole. Le calendrier scolaire %s est fixé par le recteur et diffère de celui des zones A, B et C.</p>\n" % r["dans"]
        src = ["fr-ct-l3133-1", "fr-ct-l3422-2", "algo-paques"]
        faq = [("Quel est le jour férié de l'abolition de l'esclavage %s ?" % r["dans"],
                "Le %s. En %d, il tombe un %s." % (TX.jour_mois(ab["date"], L), annee, TX.jour_semaine(ab["date"], L))),
               ("Combien de jours fériés %s en %d ?" % (r["dans"], annee), "%d : les 11 jours fériés nationaux et la commémoration de l'abolition de l'esclavage." % nb)]
    po = C.ponts(fe)
    if po:
        corps += "<h2>Ponts</h2>\n<ul>" + "".join("<li>%s (%s, %s) : en posant le %s, %d jours de repos d'affilée.</li>" % (
            escape(x["ferie"]["nom"]), TX.jour_semaine(x["ferie"]["date"], L), TX.jour_mois(x["ferie"]["date"], L), dl(x["pont"], False), x["jours"]) for x in po) + "</ul>\n"
    corps += R.bloc_sources(src, L)
    corps += autres_annees("/jours-feries-%%d-%s" % region, annee)
    corps += R.puces([("/jours-feries-%d" % annee, "France métropolitaine")] + [("/jours-feries-%d-%s" % (annee, c), F.REGIONS_FR[c]["court"]) for c in F.REGIONS_FR if c != "metropole"], chemin)
    site.page(L, chemin, "Jours fériés %d %s : les %d dates" % (annee, r["court"], nb),
              "Les %d jours fériés %d %s avec le jour de la semaine, les ponts et un fichier .ics à ajouter à votre agenda." % (nb, annee, r["dans"]),
              "Jours fériés %d %s" % (annee, r["dans"]), corps,
              chapo="Tous les jours fériés de %d %s, avec leur jour de la semaine." % (annee, r["dans"]),
              sur=r["nom"], fil=[("Jours fériés %d" % annee, "/jours-feries-%d" % annee), (r["nom"], chemin)], faq=faq, nav_actif="/jours-feries-{a}")


# ============================================================================================ ponts

def page_ponts(site, annee):
    fe = F.feries_fr(annee)
    po = C.ponts(fe)
    longs = [f for f in fe if f["date"].weekday() in (0, 4)]
    chemin = "/ponts-%d" % annee
    corps = "<p>Un <strong>pont</strong>, c'est le jour ouvré coincé entre un jour férié et le week-end. Quand un jour férié tombe un <strong>mardi</strong>, le pont est le lundi ; quand il tombe un <strong>jeudi</strong>, c'est le vendredi. En posant ce seul jour, vous obtenez quatre jours de repos d'affilée.</p>\n"
    corps += "<h2>Les ponts de %d</h2>\n" % annee
    if po:
        corps += '<div class="defile"><table><thead><tr><th scope="col">Jour férié</th><th scope="col">Jour à poser</th><th scope="col">Repos</th></tr></thead><tbody>\n'
        for x in po:
            f = x["ferie"]
            corps += '<tr data-date="%s" data-src="%s"><td>%s<br><span class="petit">%s</span></td><td class="d"><strong>%s</strong></td><td>%s<br><span class="petit">%s</span></td></tr>\n' % (
                f["date"].isoformat(), f["src"], escape(f["nom"]), dl(f["date"]), dl(x["pont"], False), TX.nombre_jours(x["jours"], L), C_periode(x))
        corps += "</tbody></table></div>\n"
    else:
        corps += "<p>Aucun jour férié ne tombe un mardi ou un jeudi en %d : il n'y a pas de pont cette année.</p>\n" % annee
    corps += "<h2>Les week-ends de trois jours</h2>\n"
    if longs:
        corps += "<p>Sans poser de congé, ces jours fériés allongent le week-end :</p>\n<ul>" + "".join(
            "<li>%s : %s</li>" % (escape(f["nom"]), dl(f["date"])) for f in longs) + "</ul>\n"
    else:
        corps += "<p>Aucun jour férié ne tombe un lundi ou un vendredi en %d.</p>\n" % annee
    we = [f for f in fe if f["date"].weekday() >= 5]
    if we:
        corps += "<p>À l'inverse, %s tombe%s un week-end en %d.</p>\n" % (
            ", ".join("%s (%s)" % (escape(f["nom"]), TX.jour_semaine(f["date"], L)) for f in we), "nt" if len(we) > 1 else "", annee)
    # Ponts scolaires (pont de l'Ascension fixé par l'arrêté)
    for sco, pa in V.PONTS_ASCENSION.items():
        if pa["jours"][0].year == annee:
            corps += '<h2>Pont de l\'Ascension à l\'école</h2>\n<p>Pour les élèves, le calendrier scolaire officiel prévoit le pont de l\'Ascension : %s <a href="/vacances-scolaires-%d">Toutes les vacances scolaires %d</a>.</p>\n' % (
                escape(pa["texte"]), annee, annee)
    corps += "<h2>Bon à savoir</h2>\n"
    corps += "<p>Le pont n'est pas un jour férié : c'est un jour de travail normal, que vous pouvez poser en congé si votre employeur l'accepte, ou que l'entreprise peut décider de chômer. Les règles exactes (congés imposés, récupération) relèvent de votre employeur et de votre convention collective.</p>\n"
    corps += "<p>Alsace-Moselle : avec le Vendredi saint et la Saint-Étienne, les dates diffèrent un peu. <a href=\"/jours-feries-%d-alsace-moselle\">Jours fériés %d en Alsace-Moselle</a>.</p>\n" % (annee, annee)
    corps += R.bloc_sources(["fr-ct-l3133-1", "algo-paques"] + ([V.PONTS_ASCENSION[s]["src"] for s in V.PONTS_ASCENSION if V.PONTS_ASCENSION[s]["jours"][0].year == annee]), L)
    corps += autres_annees("/ponts-%d", annee)
    faq = [("Combien de ponts en %d ?" % annee, ("%d : %s." % (len(po), ", ".join("le %s pour %s" % (dl(x["pont"], False), escape(x["ferie"]["nom"])) for x in po))) if po else "Aucun : aucun jour férié ne tombe un mardi ou un jeudi."),
           ("Qu'est-ce qu'un pont ?", "C'est le jour ouvré situé entre un jour férié et le week-end : le lundi si le férié tombe un mardi, le vendredi s'il tombe un jeudi. En le posant, on obtient quatre jours de repos."),
           ("Le pont est-il payé ou obligatoire ?", "Non. Le pont n'est pas un jour férié. Votre employeur peut décider de fermer l'entreprise ce jour-là, ou vous pouvez poser un jour de congé : renseignez-vous auprès de lui.")]
    n = len(po)
    site.page(L, chemin, "Ponts %d : les jours à poser pour profiter des jours fériés" % annee,
              "Les ponts de %d en France : jours fériés tombant un mardi ou un jeudi, jour à poser et nombre de jours de repos. Week-ends prolongés." % annee,
              "Ponts %d" % annee, corps, chapo="%s de %d en France, avec le jour à poser et les week-ends de trois jours." % (
                  "Le pont" if n == 1 else "Les %d ponts" % n if n else "Ponts et week-ends prolongés", annee),
              sur="Jours fériés", fil=[("Ponts %d" % annee, chemin)], faq=faq, nav_actif="/ponts-{a}")


def C_periode(x):
    return "du %s au %s" % (TX.date_longue(x["du"], L, annee=False), TX.date_longue(x["au"], L, annee=False))


# ============================================================================================ vacances scolaires

def page_vacances(site, annee):
    periodes = V.vacances_fr_annee(annee)
    publiees = V.annees_scolaires_publiees()
    chemin = "/vacances-scolaires-%d" % annee
    corps = ""
    zone_courte = {"Zone A": "Zone A", "Zone B": "Zone B", "Zone C": "Zone C", "Corse": "Corse"}
    corps += '<p class="note info">Le départ en vacances a lieu après la classe, le jour de « fin des cours » ; la reprise se fait le matin du jour indiqué. Quand les vacances commencent un samedi, les élèves qui n\'ont pas cours ce jour-là partent le vendredi après la classe.</p>\n'
    for sco, cle, nom, zones in periodes:
        an = list(zones.values())[0]["debut"].year
        h2 = {"toussaint": "Vacances de la Toussaint %d" % an, "noel": "Vacances de Noël %s" % sco, "hiver": "Vacances d'hiver %d" % an,
              "printemps": "Vacances de printemps %d" % an, "ete": "Vacances d'été %d" % an}[cle]
        corps += "<h2>%s</h2>\n" % h2
        identiques = len({(e["debut"], e["reprise"]) for z, e in zones.items() if z != "Corse"}) == 1
        corps += '<div class="zone">'
        for z in V.ZONES:
            if z not in zones:
                continue
            e = zones[z]
            rep = ("Reprise : %s" % dl(e["reprise"])) if e["reprise"] else "Reprise : date de la rentrée %d pas encore fixée" % e["debut"].year
            if cle == "ete" and e["reprise"]:
                rep = "Rentrée des élèves : %s" % dl(e["reprise"])
            corps += '<div data-src="fr-vacances-data" data-debut="%s"><h4>%s</h4><p>Fin des cours : <strong>%s</strong><br>%s</p></div>' % (
                e["debut"].isoformat(), zone_courte[z], dl(e["debut"]), rep)
        corps += "</div>\n"
        if identiques and cle in ("toussaint", "noel", "ete"):
            corps += '<p class="petit">Mêmes dates pour les trois zones.</p>\n'
        if "Corse" not in zones:
            corps += '<p class="petit">Corse : calendrier %s pas encore publié dans le jeu de données officiel.</p>\n' % sco
    # Pont de l'Ascension
    for sco, pa in V.PONTS_ASCENSION.items():
        if pa["jours"][0].year == annee:
            corps += "<h2>Pont de l'Ascension %d</h2>\n<p>%s (calendrier officiel, toutes zones de métropole).</p>\n" % (annee, escape(pa["texte"]))
    # Ce qui n'est pas encore publié
    manque = []
    if "%d-%d" % (annee, annee + 1) not in publiees:
        manque.append("les vacances de la Toussaint et de Noël %d (année scolaire %d-%d)" % (annee, annee, annee + 1))
    if manque:
        corps += '<p class="note">Pas encore publié par le ministère : %s. Nous les ajouterons dès la parution de l\'arrêté. Aucune date n\'est estimée ici.</p>\n' % ", ".join(manque)
    corps += "<h2>Quelle est ma zone ?</h2>\n<ul>" + "".join("<li><strong>%s</strong> : académies de %s.</li>" % (z, V.ACADEMIES[z]) for z in ("Zone A", "Zone B", "Zone C")) + "</ul>\n"
    corps += "<p>L'outre-mer (Guadeloupe, Martinique, Guyane, La Réunion, Mayotte…) a son propre calendrier, fixé localement : consultez le site du ministère ou de votre rectorat.</p>\n"
    srcs = ["fr-vacances-data", "fr-vacances-ministere"] + [pa["src"] for pa in V.PONTS_ASCENSION.values() if pa["jours"][0].year == annee]
    if annee >= 2027:
        srcs.append("fr-arrete-2027-2028")
    corps += R.bloc_sources(srcs, L, '<p class="petit">Années scolaires publiées dans le jeu de données au moment de la mise à jour : %s.</p>' % ", ".join(publiees))
    corps += '<p>Par année scolaire : %s.</p>\n' % " · ".join('<a href="/vacances-scolaires-%s">%s</a>' % (s, s) for s in publiees if int(s[:4]) >= min(A))
    corps += autres_annees("/vacances-scolaires-%d", annee)
    # FAQ à partir des données
    faq = []
    for sco, cle, nom, zones in periodes:
        if cle == "ete" and zones.get("Zone A") and zones["Zone A"]["debut"].year == annee:
            faq.append(("Quand commencent les grandes vacances %d ?" % annee,
                        "Les vacances d'été commencent après la classe le %s pour les trois zones." % dl(zones["Zone A"]["debut"])))
        if cle == "hiver" and zones["Zone A"]["debut"].year == annee:
            faq.append(("Quelle zone part en premier en février %d ?" % annee,
                        "Ordre de départ en vacances d'hiver %d : %s." % (annee, ", ".join("%s le %s" % (z, dl(zones[z]["debut"], False)) for z in sorted(("Zone A", "Zone B", "Zone C"), key=lambda z: zones[z]["debut"])))))
    faq.append(("Les dates peuvent-elles changer ?", "Elles sont fixées par arrêté du ministre de l'Éducation nationale. Une modification reste possible mais rare ; cette page reprend le jeu de données officiel et indique sa date de consultation."))
    titre = "Vacances scolaires %d : dates officielles zones A, B et C" % annee
    site.page(L, chemin, titre,
              "Dates officielles des vacances scolaires %d pour les zones A, B, C et la Corse : fin des cours et reprise, d'après le ministère de l'Éducation nationale." % annee,
              "Vacances scolaires %d" % annee, corps,
              chapo="Les dates officielles des vacances scolaires qui tombent en %d, zone par zone, avec la fin des cours et la reprise." % annee,
              sur="Zones A, B, C", fil=[("Vacances scolaires %d" % annee, chemin)], faq=faq, nav_actif="/vacances-scolaires-{a}")


def ics_vacances(site, sco, zone):
    """08/12 : fichier .ics d'une zone pour une année scolaire (périodes entières : du premier jour de vacances à la veille de la reprise)."""
    v = V.vacances_fr()[sco]
    evts = []
    for cle, nom in V.PERIODES_FR:
        e = v.get(zone, {}).get(cle)
        if not e or not e["reprise"]:
            continue
        evts.append(dict(date=e["debut"], fin=e["reprise"], titre="%s (%s)" % (nom, zone),
                         description="Calendrier scolaire officiel %s, %s. Source : %s" % (sco, zone, S["fr-vacances-data"]["url"])))
    if not evts:
        return None
    chemin = "/ics/vacances-scolaires-%s-%s.ics" % (sco, zone.lower().replace(" ", "-"))
    site.ics(chemin, "Vacances scolaires %s – %s" % (sco, zone), evts, L)
    return chemin


def page_vacances_scolaire(site, sco):
    """08/12 : une page par ANNÉE SCOLAIRE (requête la plus suggérée : « vacances scolaires 2026-2027 »)."""
    v = V.vacances_fr()[sco]
    a1, a2 = (int(x) for x in sco.split("-"))
    chemin = "/vacances-scolaires-%s" % sco
    corps = '<p class="note info">Le départ en vacances a lieu après la classe, le jour de « fin des cours » ; la reprise se fait le matin du jour indiqué.</p>\n'
    liens_ics = [(z, ics_vacances(site, sco, z)) for z in V.ZONES]
    liens_ics = [(z, c) for z, c in liens_ics if c]
    if liens_ics:
        corps += '<p>Ajouter les vacances de sa zone à son agenda (Google Agenda, Apple Calendrier, Outlook) : %s.</p>\n' % " · ".join(
            '<a href="%s" download>%s</a>' % (c, z) for z, c in liens_ics)
    for cle, nom in V.PERIODES_FR:
        zones = {z: v[z][cle] for z in V.ZONES if z in v and cle in v[z]}
        if not zones:
            continue
        corps += "<h2>%s %s</h2>\n<div class=\"zone\">" % (nom, sco if cle == "noel" else list(zones.values())[0]["debut"].year)
        for z in V.ZONES:
            if z not in zones:
                continue
            e = zones[z]
            rep = ("Reprise : %s" % dl(e["reprise"])) if e["reprise"] else "Reprise : date de la rentrée pas encore fixée"
            if cle == "ete" and e["reprise"]:
                rep = "Rentrée des élèves : %s" % dl(e["reprise"])
            corps += '<div><h4>%s</h4><p>Fin des cours : <strong>%s</strong><br>%s</p></div>' % (z, dl(e["debut"]), rep)
        corps += "</div>\n"
    if "Corse" not in v:
        corps += '<p class="petit">Corse : calendrier %s pas encore publié dans le jeu de données officiel.</p>\n' % sco
    corps += "<h2>Quelle est ma zone ?</h2>\n<ul>" + "".join("<li><strong>%s</strong> : académies de %s.</li>" % (z, V.ACADEMIES[z]) for z in ("Zone A", "Zone B", "Zone C")) + "</ul>\n"
    corps += '<p>Par année civile : <a href="/vacances-scolaires-%d">vacances scolaires %d</a> · <a href="/vacances-scolaires-%d">vacances scolaires %d</a>.</p>\n' % (a1, a1, a2, a2)
    corps += R.bloc_sources(["fr-vacances-data", "fr-vacances-ministere"], L, "")
    titre = "Vacances scolaires %s : dates officielles zones A, B, C" % sco
    site.page(L, chemin, titre,
              "Calendrier scolaire %s : dates officielles des vacances par zone (A, B, C, Corse), fin des cours et reprise, avec fichier agenda à ajouter." % sco,
              "Vacances scolaires %s" % sco.replace("-", "\u2011"), corps,
              chapo="Toutes les vacances de l'année scolaire %s, zone par zone, d'après le calendrier officiel du ministère de l'Éducation nationale." % sco,
              sur="Année scolaire", fil=[("Vacances scolaires %s" % sco, chemin)], nav_actif="/vacances-scolaires-{a}")


# ============================================================================================ calendrier annuel

def page_calendrier(site, annee):
    fe = F.feries_fr(annee)
    po = C.ponts(fe)
    marques = {f["date"]: ("f", f["nom"]) for f in fe}
    for x in po:
        marques.setdefault(x["pont"], ("p", "Pont possible (%s)" % x["ferie"]["nom"]))
    chemin = "/calendrier-%d" % annee
    nbs = C.nb_semaines_iso(annee)
    corps = R.bloc_boutons(L, ics=ics_feries(site, annee, "metropole"), imprimer=True)
    # 09/12/2026 : vacances scolaires par zone sur le calendrier (choix par boutons, sans script ; jeu de données officiel).
    codes = {"Zone A": "A", "Zone B": "B", "Zone C": "C", "Corse": "K"}
    vac, ete_inconnu = {}, set()
    for sco, cle, nomp, zones in V.vacances_fr_annee(annee):
        for z, e in zones.items():
            if not e["reprise"]:
                ete_inconnu.add(z)
                continue
            d = e["debut"] + datetime.timedelta(days=1)
            while d < e["reprise"]:
                if d.year == annee:
                    vac.setdefault(d, set()).add(codes[z])
                d += datetime.timedelta(days=1)
    vac = {d: " ".join(sorted(z)) for d, z in vac.items()}
    zones_dispo = [z for z in V.ZONES if any(codes[z] in v.split() for v in vac.values())]
    corps += '<div class="cal-zone">\n'
    if zones_dispo:
        corps += '<fieldset class="vac-choix"><legend>Afficher les vacances scolaires de :</legend>'
        corps += '<label><input type="radio" name="vz" id="vz-0" checked> Aucune</label>'
        corps += "".join('<label><input type="radio" name="vz" id="vz-%s"> %s</label>' % (codes[z], z) for z in zones_dispo)
        corps += '</fieldset>\n'
    corps += '<div class="legende"><span><i class="f"></i>Jour férié</span><span><i class="p"></i>Pont possible</span>%s<span>S. = numéro de semaine ISO</span></div>\n' % (('<span class="leg-vac"><i class="v"></i>Vacances scolaires, ' + "".join('<b class="lz lz-%s">%s</b>' % (codes[z], z.replace("Zone", "zone")) for z in zones_dispo) + '</span>') if zones_dispo else "")
    corps += R.calendrier_annuel(annee, L, marques, "calendrier", vac=vac)
    corps += '</div>\n'
    if zones_dispo:
        corps += '<p class="petit ne-pas-imprimer">Vacances : du lendemain de la fin des cours à la veille de la reprise, d\'après le calendrier scolaire officiel du ministère de l\'Éducation nationale. Zone A : %s ; zone B : %s ; zone C : %s.%s</p>\n' % (
            V.ACADEMIES["Zone A"], V.ACADEMIES["Zone B"], V.ACADEMIES["Zone C"],
            (" Vacances d'été %d : la date de rentrée n'est pas encore publiée, elles ne sont pas coloriées." % annee) if ete_inconnu else "")
    corps += "<h2>Repères %d</h2>\n<ul>" % annee
    corps += "<li>%d commence un %s et finit un %s.</li>" % (annee, TX.jour_semaine(datetime.date(annee, 1, 1), L), TX.jour_semaine(datetime.date(annee, 12, 31), L))
    corps += "<li>L'année compte %d jours%s.</li>" % (366 if calendar_bissextile(annee) else 365, " (année bissextile : 29 février)" if calendar_bissextile(annee) else "")
    corps += "<li>Elle compte <strong>%d semaines ISO</strong> : la semaine 1 commence le %s.</li>" % (nbs, dl(C.lundi_semaine(annee, 1)))
    corps += "<li>Pâques : %s.</li>" % dl(C.paques(annee))
    corps += "</ul>\n"
    corps += "<h2>Jours fériés %d</h2>\n" % annee + R.tableau_feries(fe, L)
    corps += '<p><a href="/jours-feries-%d">Jours fériés %d en détail</a> · <a href="/vacances-scolaires-%d">Vacances scolaires %d</a> · <a href="/numero-de-semaine">Numéros de semaine</a></p>\n' % (annee, annee, annee, annee)
    corps += R.bloc_sources(["fr-ct-l3133-1", "algo-paques", "iso-8601"] + (["fr-vacances-data"] if zones_dispo else []), L)
    corps += autres_annees("/calendrier-%d", annee)
    faq = [("Comment imprimer le calendrier %d ?" % annee, "Utilisez le bouton « Imprimer » ou la commande d'impression de votre navigateur : la page se met automatiquement en A4 paysage, avec les 12 mois sur une feuille."),
           ("Combien de semaines compte %d ?" % annee, "%d semaines selon la norme ISO 8601, utilisée en France. La semaine 1 est celle qui contient le premier jeudi de janvier." % nbs)]
    if zones_dispo:
        faq.append(("Comment voir les vacances scolaires de ma zone sur le calendrier %d ?" % annee, "Choisissez votre zone (A, B, C ou Corse) au-dessus du calendrier : les jours de vacances se colorent, et l'impression les garde. Les dates viennent du calendrier scolaire officiel du ministère de l'Éducation nationale."))
    site.page(L, chemin, ("Calendrier %d à imprimer avec vacances scolaires et fériés" % annee) if zones_dispo else ("Calendrier %d à imprimer avec jours fériés et semaines" % annee),
              ("Calendrier %d gratuit à imprimer (A4 paysage) : 12 mois, vacances scolaires des zones A, B, C et Corse au choix, numéros de semaine, jours fériés et ponts." % annee) if zones_dispo else ("Calendrier %d gratuit à imprimer (A4 paysage) : 12 mois, numéros de semaine, jours fériés et ponts en France." % annee),
              "Calendrier %d" % annee, corps, chapo="Les 12 mois de %d avec les numéros de semaine, les jours fériés et les ponts. Prêt à imprimer sur une page A4." % annee,
              sur="À imprimer", fil=[("Calendrier %d" % annee, chemin)], faq=faq, alternates=alt_annee(annee, "calendrier"), nav_actif="/calendrier-{a}")


def calendar_bissextile(a):
    return a % 4 == 0 and (a % 100 != 0 or a % 400 == 0)


def dernier_dimanche(annee, mois):
    d = datetime.date(annee + (mois == 12), mois % 12 + 1, 1) - J
    while d.weekday() != 6:
        d -= J
    return d


# ============================================================================================ numéro de semaine

def table_semaines(annee, lang, courante=None):
    h = '<div class="defile"><table class="semaines"><thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>\n' % (
        {"fr": "Semaine", "de": "KW", "es": "Semana"}[lang], {"fr": "Du lundi", "de": "Montag", "es": "Del lunes"}[lang], {"fr": "Au dimanche", "de": "Sonntag", "es": "Al domingo"}[lang])
    for s, lu, di in C.semaines(annee):
        h += '<tr data-sem="%d-%d"><td><strong>%d</strong></td><td class="d">%s</td><td class="d">%s</td></tr>\n' % (
            annee, s, s, TX.date_courte(lu, lang), TX.date_courte(di, lang))
    return h + "</tbody></table></div>\n"


def page_semaine(site):
    auj = R.Contexte.aujourdhui
    a, s = C.semaine_iso(auj)
    lu = C.lundi_semaine(a, s)
    chemin = "/numero-de-semaine"
    corps = '<p>Nous sommes le <span data-jour-long>%s</span>.</p>\n' % dl(auj)
    corps += '<p class="grande"><span class="cache">Semaine </span><span data-semaine-iso>%d</span></p>\n' % s
    corps += '<p>Semaine <strong data-semaine-iso>%d</strong> de <span data-semaine-annee>%d</span>, du lundi <span data-semaine-du>%s</span> au dimanche <span data-semaine-au>%s</span>.</p>\n' % (
        s, a, TX.date_longue(lu, L, jour=False), TX.date_longue(lu + 6 * J, L, jour=False))
    corps += "<h2>Comment sont numérotées les semaines ?</h2>\n"
    corps += "<p>En France, comme dans toute l'Europe, on suit la norme <strong>ISO 8601</strong> : une semaine va du lundi au dimanche, et la <strong>semaine 1</strong> est celle qui contient le premier jeudi de janvier (c'est aussi celle qui contient le 4 janvier). Les premiers jours de janvier peuvent donc appartenir à la dernière semaine de l'année précédente, et les derniers jours de décembre à la semaine 1 de l'année suivante.</p>\n"
    corps += "<p>Une année compte 52 ou 53 semaines. Elle en compte 53 quand elle commence un jeudi, ou un mercredi si elle est bissextile. <strong>2026 a 53 semaines</strong> : elle commence un jeudi. 2027 et 2028 en ont 52. La prochaine année à 53 semaines après 2026 est %d.</p>\n" % next(x for x in range(2027, 2100) if C.nb_semaines_iso(x) == 53)
    corps += '<p class="note info">Aux États-Unis, la semaine commence le dimanche et la semaine 1 est celle du 1er janvier : un agenda américain peut afficher un numéro différent.</p>\n'
    for an in A:
        corps += "<h2>Semaines %d (%d semaines)</h2>\n" % (an, C.nb_semaines_iso(an))
        corps += "<details%s><summary>Afficher les %d semaines de %d</summary>\n%s</details>\n" % (" open" if an == a else "", C.nb_semaines_iso(an), an, table_semaines(an, L))
    corps += R.bloc_sources(["iso-8601"], L)
    faq = [("Combien de semaines y a-t-il en 2026 ?", "2026 compte 53 semaines ISO : elle commence un jeudi. La semaine 53 va du lundi 28 décembre 2026 au dimanche 3 janvier 2027."),
           ("Quel est le numéro de la semaine du 1er janvier 2027 ?", "Le vendredi 1er janvier 2027 appartient à la semaine 53 de 2026. La semaine 1 de 2027 commence le lundi 4 janvier 2027."),
           ("Pourquoi mon agenda affiche-t-il un autre numéro ?", "Certains logiciels utilisent la convention américaine (semaine commençant le dimanche, semaine 1 contenant le 1er janvier). Réglez-les sur « ISO 8601 » ou « premier jeudi de l'année » pour obtenir la numérotation européenne.")]
    assert C.lundi_semaine(2026, 53) == datetime.date(2026, 12, 28) and C.semaine_iso(datetime.date(2027, 1, 1)) == (2026, 53)
    site.page(L, chemin, "Numéro de semaine : quelle semaine sommes-nous ? (ISO 8601)",
              "Le numéro de la semaine en cours selon la norme ISO 8601, et la liste des semaines 2026, 2027 et 2028 avec les dates du lundi et du dimanche.",
              "Quelle semaine sommes-nous ?", corps, chapo="Le numéro de la semaine en cours, calculé selon la norme européenne ISO 8601, et toutes les semaines de 2026 à 2028.",
              sur="Numéro de semaine", fil=[("Numéro de semaine", chemin)], faq=faq,
              alternates={"de": "/de/kalenderwoche", "es": "/es/numero-de-semana"}, nav_actif="/numero-de-semaine")


# ============================================================================================ Pâques

def page_paques(site, annee):
    m = C.fetes_mobiles(annee)
    chemin = "/paques-%d" % annee
    p = m["paques"]
    corps = '<p class="grande" style="font-size:clamp(40px,11vw,64px)">%s</p>\n' % TX.date_longue(p, L, annee=False).capitalize()
    corps += "<p>En %d, <strong>Pâques tombe le %s</strong> et le lundi de Pâques, jour férié, le %s.</p>\n" % (annee, dl(p), dl(m["lundi_paques"]))
    corps += R.bloc_compte([(m["lundi_paques"], "Lundi de Pâques %d" % annee)] + [(C.fetes_mobiles(a)["lundi_paques"], "Lundi de Pâques %d" % a) for a in A if a > annee], L, "Lundi de Pâques")
    corps += "<h2>Les fêtes qui dépendent de Pâques en %d</h2>\n" % annee
    lignes = [("Mardi gras", "mardi_gras", "47 jours avant Pâques", False), ("Mercredi des Cendres", "cendres", "début du Carême", False),
              ("Rameaux", "rameaux", "dimanche avant Pâques", False), ("Jeudi saint", "jeudi_saint", "", False),
              ("Vendredi saint", "vendredi_saint", "férié en Alsace-Moselle (communes avec temple protestant ou église mixte)", False),
              ("Pâques", "paques", "", False), ("Lundi de Pâques", "lundi_paques", "jour férié", True), ("Ascension", "ascension", "jeudi, 39 jours après Pâques, jour férié", True),
              ("Pentecôte", "pentecote", "49 jours après Pâques", False), ("Lundi de Pentecôte", "lundi_pentecote", "jour férié", True)]
    corps += '<div class="defile"><table><thead><tr><th scope="col">Fête</th><th scope="col">Date</th><th scope="col">Remarque</th></tr></thead><tbody>\n'
    for nom, cle, rem, ferie in lignes:
        corps += '<tr data-date="%s" data-src="algo-paques"><td>%s</td><td class="d">%s</td><td class="petit">%s</td></tr>\n' % (
            m[cle].isoformat(), ("<strong>%s</strong>" % nom) if ferie else nom, dl(m[cle]), rem)
    corps += "</tbody></table></div>\n"
    corps += "<h2>Comment se calcule la date de Pâques ?</h2>\n"
    corps += "<p>Pâques est le premier dimanche qui suit la première pleine lune de printemps, la date de l'équinoxe étant fixée au 21 mars par convention. Il s'agit d'une lune « ecclésiastique », calculée par des tables, et non de la pleine lune astronomique. Pâques tombe donc toujours entre le <strong>22 mars</strong> et le <strong>25 avril</strong>.</p>\n"
    corps += "<p>Les dates de cette page sont calculées avec l'algorithme de Meeus/Jones/Butcher pour le calendrier grégorien, contrôlé sur plus de vingt années dont la date est connue. Les Églises orthodoxes, qui suivent le calendrier julien, fêtent souvent Pâques à une autre date.</p>\n"
    corps += "<h2>Pâques de 2020 à 2040</h2>\n" + table_paques(L, annee)
    corps += '<p><a href="/vacances-scolaires-%d">Vacances de printemps %d</a> · <a href="/jours-feries-%d">Jours fériés %d</a></p>\n' % (annee, annee, annee, annee)
    corps += R.bloc_sources(["algo-paques", "fr-ct-l3133-1"], L)
    corps += autres_annees("/paques-%d", annee)
    faq = [("Quelle est la date de Pâques %d ?" % annee, "Pâques %d tombe le %s." % (annee, dl(p))),
           ("Le lundi de Pâques %d est-il férié ?" % annee, "Oui, le lundi de Pâques (%s) est l'un des 11 jours fériés du Code du travail." % dl(m["lundi_paques"])),
           ("Quand est l'Ascension %d ?" % annee, "Le %s, 39 jours après Pâques." % dl(m["ascension"])),
           ("Quelle est la date de la Pentecôte %d ?" % annee, "La Pentecôte est le %s ; le lundi de Pentecôte, le %s." % (dl(m["pentecote"]), dl(m["lundi_pentecote"])))]
    site.page(L, chemin, "Pâques %d : le %s, lundi de Pâques, Ascension, Pentecôte" % (annee, TX.jour_mois(p, L)),
              "Pâques %d tombe le %s. Dates du Vendredi saint, du lundi de Pâques, de l'Ascension et de la Pentecôte %d." % (annee, TX.date_longue(p, L, annee=False), annee),
              "Pâques %d" % annee, corps, chapo="La date de Pâques %d et de toutes les fêtes qui en dépendent, du Mardi gras au lundi de Pentecôte." % annee,
              sur="Fêtes mobiles", fil=[("Pâques %d" % annee, chemin)], faq=faq, alternates=alt_annee(annee, "paques"), nav_actif="/paques-{a}")


def table_paques(lang, annee_cour):
    tete = {"fr": ("Année", "Pâques"), "de": ("Jahr", "Ostersonntag"), "es": ("Año", "Domingo de Resurrección")}[lang]
    h = '<div class="defile"><table><thead><tr><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>\n' % tete
    for a in range(2020, 2041):
        p = C.paques(a)
        h += '<tr%s><td>%s</td><td class="d">%s</td></tr>\n' % (' class="courante"' if a == annee_cour else "", ("<strong>%d</strong>" % a) if a == annee_cour else a, TX.date_longue(p, lang))
    return h + "</tbody></table></div>\n"


# ============================================================================================ accueil, légal

def page_accueil(site):
    a = R.annee_nav()
    corps = R.bloc_compte(liste_compte(), L)
    corps += R.bloc_acces_annees(L, {an: [("/jours-feries-%d" % an, "Jours fériés %d" % an), ("/ponts-%d" % an, "Ponts %d" % an),
                                          ("/vacances-scolaires-%d" % an, "Vacances scolaires %d" % an), ("/calendrier-%d" % an, "Calendrier %d à imprimer" % an)]
                                     for an in A})
    auj = R.Contexte.aujourdhui
    futurs = [(f, an) for an in A for f in F.feries_fr(an) if f["date"] >= auj][:5]
    corps += "<h2>Les prochains jours fériés en France</h2>\n<ul>" + "".join("<li><strong>%s</strong> : %s</li>" % (escape(f["nom"]), dl(f["date"])) for f, _ in futurs) + "</ul>\n"
    corps += "<h2>Choisissez votre pays ou votre région</h2>\n"
    corps += "<h3>France</h3>\n" + R.puces([("/jours-feries-%d" % a, "Métropole")] + [("/jours-feries-%d-%s" % (a, c), F.REGIONS_FR[c]["court"]) for c in F.REGIONS_FR if c != "metropole"])
    corps += '<h3 lang="de">Deutschland</h3>\n' + R.puces([("/de/feiertage-%d" % a, "Alle Länder")] + [("/de/feiertage-%d-%s" % (a, F.LAENDER[k][0]), F.LAENDER[k][1]) for k in F.LAENDER]).replace("<ul ", '<ul lang="de" ')
    corps += '<h3 lang="es">España</h3>\n' + R.puces([("/es/festivos-%d" % a, "Toda España")] + [("/es/festivos-%d-%s" % (a, c[0]), c[1]) for c in F.CCAA]).replace("<ul ", '<ul lang="es" ')
    corps += "<h2>Tous les calendriers</h2>\n"
    liens = []
    for an in A:
        liens += [("/jours-feries-%d" % an, "Jours fériés %d" % an, "Les 11 dates, Alsace-Moselle et outre-mer.")]
    for an in A:
        liens += [("/ponts-%d" % an, "Ponts %d" % an, "Les jours à poser pour des week-ends prolongés.")]
    for an in A:
        liens += [("/vacances-scolaires-%d" % an, "Vacances scolaires %d" % an, "Zones A, B, C et Corse, dates officielles.")]
    for an in A:
        liens += [("/calendrier-%d" % an, "Calendrier %d" % an, "À imprimer, avec numéros de semaine.")]
    for an in A:
        liens += [("/paques-%d" % an, "Pâques %d" % an, "Pâques, Ascension, Pentecôte.")]
    liens.append(("/numero-de-semaine", "Numéro de semaine", "La semaine en cours et la liste des semaines."))
    corps += R.cartes(liens)
    corps += "<h2>D'où viennent les dates ?</h2>\n<p>Chaque date vient d'un texte officiel cité sur la page : Code du travail pour les jours fériés, jeu de données du ministère de l'Éducation nationale pour les vacances scolaires, lois des Länder et Kultusministerkonferenz pour l'Allemagne, Boletín Oficial del Estado pour l'Espagne. Les fêtes mobiles sont calculées par algorithme. Quand une date n'est pas encore publiée officiellement, nous l'indiquons au lieu de la deviner.</p>\n"
    faq = [("Le site est-il gratuit ?", "Oui. Il n'y a ni inscription, ni publicité, ni cookie ; seule une mesure d'audience sans cookie de l'hébergeur peut être active."),
           ("Comment ajouter les jours fériés à mon agenda ?", "Sur chaque page de jours fériés, le bouton « Ajouter à mon agenda » télécharge un fichier .ics que Google Agenda, Apple Calendrier ou Outlook savent importer.")]
    site.page(L, "/", "Jours fériés, ponts et vacances scolaires 2026, 2027 et 2028",
              "Jours fériés, ponts, vacances scolaires, calendrier à imprimer et numéro de semaine pour la France, avec les dates officielles de 2026 à 2028.",
              "Jours fériés, ponts et vacances", corps,
              chapo="Les dates officielles de 2026 à 2028 pour la France, l'Allemagne et l'Espagne, avec leurs sources.",
              sur="Calendriers " + " · ".join(str(x) for x in R.annees_mises_en_avant()), faq=faq, alternates={"de": "/de", "es": "/es"})


LEGAL = """<section>
<h2>1. Éditeur du site</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, entrepreneur individuel (EI)<br>13 rue Boitant, 16700 Ruffec, France<br>SIREN : 131 256 091, RCS Angoulême<br>TVA : non applicable, art. 293 B du CGI (franchise en base)<br>Téléphone : +33 6 87 91 02 14<br>Email : <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Directeur de la publication : Maximilien BOIREAU</p>
<h2>2. Hébergeur</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, États-Unis<br>Site : <a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Vos données</h2>
<p>Ce site n'a ni compte utilisateur, ni formulaire, ni publicité. Il ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Le compte à rebours et le numéro de semaine sont calculés dans votre navigateur, avec l'horloge de votre appareil ; rien n'est envoyé.</p>
<p>L'hébergeur Cloudflare peut activer une mesure d'audience sans cookie (Cloudflare Web Analytics) : si elle l'est, elle compte les visites et les temps de chargement des pages ; selon Cloudflare, elle ne suit pas les personnes d'un site à l'autre ni ne les identifie par empreinte.</p>
<p>Comme tout hébergeur, Cloudflare enregistre des données techniques de connexion (adresse IP, date, page demandée) pour faire fonctionner et protéger le service.</p>
<p>Base légale : l'intérêt légitime (article 6, 1., f du RGPD) à assurer la sécurité et le bon fonctionnement du site. Le responsable est DIG16 ; Cloudflare agit comme sous-traitant. DIG16 n'exploite pas ces données pour identifier les visiteurs ni pour de la publicité. Cloudflare, société américaine, indique s'appuyer pour ses transferts sur sa certification au Data Privacy Framework UE-États-Unis et, à défaut, sur les clauses contractuelles types ; la durée de conservation de ses journaux techniques est fixée par Cloudflare selon sa <a href="https://www.cloudflare.com/privacypolicy/" rel="nofollow noopener">politique de confidentialité</a>. Vous disposez des droits d'accès, de rectification, d'effacement, de limitation, de portabilité et d'opposition (articles 15 à 21 du RGPD).</p>
<p>Pour toute question ou pour exercer vos droits, écrivez à <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. Vous pouvez aussi saisir la CNIL (<a href="https://www.cnil.fr" rel="nofollow">www.cnil.fr</a>).</p>
<h2>4. Exactitude des informations</h2>
<p>Les dates publiées viennent des textes officiels cités sur chaque page (Code du travail, arrêtés et jeu de données du ministère de l'Éducation nationale, lois des Länder allemands, Kultusministerkonferenz, Boletín Oficial del Estado) ; les fêtes mobiles sont calculées par algorithme. Malgré le soin apporté, une erreur ou un changement de réglementation reste possible : seuls les textes officiels font foi. Les informations sur les ponts et le travail les jours fériés sont générales et ne constituent pas un conseil juridique ; renseignez-vous auprès de votre employeur, de votre convention collective ou de votre établissement scolaire.</p>
<p>Signaler une erreur : <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>.</p>
<h2>5. Propriété intellectuelle</h2>
<p>Les textes, la mise en page et le code de ce site appartiennent à DIG16. Les dates elles-mêmes, issues de textes officiels, sont librement réutilisables ; les fichiers .ics peuvent être importés et partagés.</p>
</section>"""


def page_legal(site):
    site.page(L, "/mentions-legales", "Mentions légales et confidentialité",
              "Mentions légales, hébergeur, sources des dates et protection des données du site de calendriers et jours fériés édité par DIG16.",
              "Mentions légales et confidentialité", LEGAL, chapo="Dernière mise à jour : %s." % TX.date_longue(R.Contexte.aujourdhui, L, jour=False),
              fil=[("Mentions légales", "/mentions-legales")], index=False, alternates={"de": "/de/impressum", "es": "/es/aviso-legal"})


def construire(site):
    page_accueil(site)
    for a in A:
        page_feries(site, a)
        for r in F.REGIONS_FR:
            if r != "metropole":
                page_feries_region(site, a, r)
        page_ponts(site, a)
        page_vacances(site, a)
        page_calendrier(site, a)
        page_paques(site, a)
    for sco in V.annees_scolaires_publiees():
        if int(sco[:4]) >= min(A):
            page_vacances_scolaire(site, sco)
    page_semaine(site)
    page_legal(site)
