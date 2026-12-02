"""Sources officielles lues pour construire les données. Chaque date affichée renvoie à l'une de ces clés.

`consulte` : date à laquelle la source a été lue (affichée sur les pages).
"""
import datetime

CONSULTE = datetime.date(2026, 12, 2)

S = {
    # --- France -----------------------------------------------------------------------------------
    "fr-ct-l3133-1": dict(url="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006902611",
                          titre="Code du travail, article L3133-1 (fêtes légales), Légifrance"),
    "fr-ct-l3134-13": dict(url="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006902635",
                           titre="Code du travail, article L3134-13 (Moselle, Bas-Rhin, Haut-Rhin), Légifrance"),
    "fr-ct-l3422-2": dict(url="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000035902463",
                          titre="Code du travail, article L3422-2 (abolition de l'esclavage, outre-mer), Légifrance"),
    "fr-vacances-data": dict(url="https://data.education.gouv.fr/explore/dataset/fr-en-calendrier-scolaire/",
                             titre="Calendrier scolaire, jeu de données officiel du ministère de l'Éducation nationale (data.education.gouv.fr)"),
    "fr-vacances-ministere": dict(url="https://www.education.gouv.fr/calendrier-scolaire-100148",
                                  titre="Calendrier scolaire, ministère de l'Éducation nationale"),
    "fr-arrete-2025-2026": dict(url="https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000046704476",
                                titre="Arrêté du 7 décembre 2022 fixant le calendrier scolaire 2023-2024, 2024-2025 et 2025-2026, Légifrance"),
    "fr-arrete-2027-2028": dict(url="https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054457294",
                                titre="Arrêté du 21 juillet 2026 fixant le calendrier scolaire de l'année 2027-2028 (JORF du 23 juillet 2026), Légifrance"),
    # --- Allemagne -------------------------------------------------------------------------------
    "de-bmi": dict(url="https://www.bmi.bund.de/DE/themen/verfassung/staatliche-symbole/nationale-feiertage/nationale-feiertage-node.html",
                   titre="Bundesministerium des Innern: Nationale Feiertage (3. Oktober nach dem Einigungsvertrag, alle anderen Feiertage regeln die Länder)"),
    "de-alle": dict(url="https://www.bmi.bund.de/DE/themen/verfassung/staatliche-symbole/nationale-feiertage/nationale-feiertage-node.html",
                    titre="Feiertagsgesetze aller 16 Länder (Einzelnachweise unten) und Einigungsvertrag für den 3. Oktober"),
    "de-bw": dict(url="https://www.landesrecht-bw.de/bsbw/document/jlr-NNLBW00008DAENN00000000002",
                  titre="Baden-Württemberg: Feiertagsgesetz, § 1 (Landesrecht BW)"),
    "de-by": dict(url="https://www.gesetze-bayern.de/Content/Document/BayFTG-1",
                  titre="Bayern: Feiertagsgesetz, Art. 1 (Bayern.Recht)"),
    "de-be": dict(url="https://www.berlin.de/sen/inneres/buerger-und-staat/verfassungs-und-verwaltungsrecht/artikel.1435639.php",
                  titre="Berlin: Senatsverwaltung für Inneres, Sonn- und Feiertagsrecht (§ 1 Feiertagsgesetz)"),
    "de-bb": dict(url="https://bravors.brandenburg.de/gesetze/ftg_2015",
                  titre="Brandenburg: Feiertagsgesetz, § 2 (BRAVORS)"),
    "de-hb": dict(url="https://www.transparenz.bremen.de/metainformationen/gesetz-ueber-die-sonn-gedenk-und-feiertage-vom-12-november-1954-145882?asl=bremen203_tpgesetz.c.55340.de&template=20_gp_ifg_meta_detail_d",
                  titre="Bremen: Gesetz über die Sonn-, Gedenk- und Feiertage, § 2 (Transparenzportal Bremen)"),
    "de-hh": dict(url="https://www.landesrecht-hamburg.de/bsha/document/jlr-NNLHH00006CB9NN00000000002",
                  titre="Hamburg: Feiertagsgesetz, § 1 (Landesrecht Hamburg)"),
    "de-he": dict(url="https://www.rv.hessenrecht.hessen.de/bshe/document/jlr-NNLHE000051B5NN00000000002",
                  titre="Hessen: Hessisches Feiertagsgesetz, § 1 (Hessenrecht)"),
    "de-mv": dict(url="https://www.landesrecht-mv.de/bsmv/document/jlr-NNLMV00007A2FNN00000000003",
                  titre="Mecklenburg-Vorpommern: Feiertagsgesetz, § 2 (Landesrecht M-V)"),
    "de-ni": dict(url="https://www.mi.niedersachsen.de/startseite/themen/allgemeine_angelegenheiten_des_inneren/feiertagsrecht/feiertagsgesetz-61491.html",
                  titre="Niedersachsen: Niedersächsisches Gesetz über die Feiertage, § 2 (Innenministerium)"),
    "de-nw": dict(url="https://recht.nrw.de/lmi/owa/br_bes_detail?sg=0&menu=1&bes_id=3367&anw_nr=2&aufgehoben=N&det_id=144445",
                  titre="Nordrhein-Westfalen: Feiertagsgesetz NW, § 2 (recht.nrw.de)"),
    "de-rp": dict(url="https://www.landesrecht.rlp.de/bsrp/document/jlr-NNLRP00006125NN00000000004",
                  titre="Rheinland-Pfalz: Landesgesetz über den Schutz der Sonn- und Feiertage, § 2 (Landesrecht RLP)"),
    "de-sl": dict(url="https://recht.saarland.de/bssl/document/jlr-NNLSL0000A2D6NN00000000007",
                  titre="Saarland: Feiertagsgesetz, § 2 (Landesrecht Saarland)"),
    "de-sn": dict(url="https://www.revosax.sachsen.de/vorschrift/3997-Saechsisches-Sonn-und-Feiertagsgesetz",
                  titre="Sachsen: Gesetz über Sonn- und Feiertage im Freistaat Sachsen, § 1 (REVOSax)"),
    "de-st": dict(url="https://www.landesrecht.sachsen-anhalt.de/bsst/document/jlr-NNLST0000411CNN00000000003",
                  titre="Sachsen-Anhalt: Gesetz über die Sonn- und Feiertage, § 2 (Landesrecht Sachsen-Anhalt)"),
    "de-sh": dict(url="https://www.gesetze-rechtsprechung.sh.juris.de/bssh/document/jlr-NNLSH00003261NN00000000005",
                  titre="Schleswig-Holstein: Gesetz über Sonn- und Feiertage, § 2 (Landesrecht SH)"),
    "de-th": dict(url="https://landesrecht.thueringen.de/bsth/document/jlr-NNLTH00003E03NN00000000006",
                  titre="Thüringen: Feier- und Gedenktagsgesetz, § 2 (Landesrecht Thüringen)"),
    "de-kmk": dict(url="https://www.kmk.org/service/ferien.html",
                   titre="Kultusministerkonferenz: Ferienkalender (Ferien im Schuljahr 2025/2026 bis 2028/2029, Stand 09.10.2025)"),
    # --- Espagne ---------------------------------------------------------------------------------
    "es-boe-2026": dict(url="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-21667",
                        titre="BOE-A-2025-21667: Resolución de 17 de octubre de 2025, de la Dirección General de Trabajo, fiestas laborales para el año 2026 (BOE de 28 de octubre de 2025)"),
    "es-boe-2027": dict(url="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254",
                        titre="BOE-A-2026-21254: Resolución de 8 de octubre de 2026, de la Dirección General de Trabajo, fiestas laborales para el año 2027 (BOE de 13 de octubre de 2026)"),
    "es-rd-2001-1983": dict(url="https://www.boe.es/buscar/act.php?id=BOE-A-1983-20906",
                            titre="Real Decreto 2001/1983, artículo 45 (fiestas laborales de ámbito nacional), BOE"),
    # --- Calculs ---------------------------------------------------------------------------------
    "algo-paques": dict(url="https://fr.wikipedia.org/wiki/Calcul_de_la_date_de_P%C3%A2ques",
                        titre="Algorithme de Meeus/Jones/Butcher (calendrier grégorien)"),
    "iso-8601": dict(url="https://www.iso.org/iso-8601-date-and-time-format.html",
                     titre="ISO 8601 : semaines du lundi au dimanche, semaine 1 = celle du premier jeudi"),
}

for _k, _v in S.items():
    _v["cle"] = _k
    _v.setdefault("consulte", CONSULTE)
