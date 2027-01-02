#!/usr/bin/env python3
"""Vérifie qu'un fichier de langue (mots/langue_<code>.py) a la même forme que la référence française.

    python3 mots/verif_langue.py de        # ou pt

Contrôles : mêmes clés que le français partout, mêmes {mots entre accolades} dans chaque texte,
adresses imposées, HTML des contenus équilibré, aucune phrase française restée telle quelle.
Affiche les erreurs ; code de sortie 1 s'il y en a.
"""
import importlib, os, re, sys
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
for p in (RACINE, ICI, os.path.join(RACINE, "compteur")):
    sys.path.insert(0, p)
import textes
import build_compte

CODE = sys.argv[1]
CHEMINS = {
    "de": dict(anagramme="/de/anagramm", lettres="/de/woerter-aus-buchstaben", motif="/de/5-buchstaben-woerter", prefixe="/de/anagramme-von/",
               mots="/de/wortzaehler", car="/de/zeichenzaehler", accueil="/de", legal="/de/impressum"),
    "pt": dict(anagramme="/pt/anagrama", lettres="/pt/palavras-com-estas-letras", motif="/pt/palavras-de-5-letras", prefixe="/pt/anagramas-de/",
               mots="/pt/contador-de-palavras", car="/pt/contador-de-caracteres", accueil="/pt", legal="/pt/aviso-legal"),
}[CODE]
erreurs = []
JETON = re.compile(r"\{[a-zA-Z_]+\}")


def err(chemin, msg):
    erreurs.append("%s : %s" % (chemin, msg))


class Equilibre(HTMLParser):
    VIDES = {"br", "img", "hr", "input", "meta", "link"}

    def __init__(self):
        super().__init__()
        self.pile, self.err = [], None

    def handle_starttag(self, t, a):
        if t not in self.VIDES:
            self.pile.append(t)

    def handle_endtag(self, t):
        if t in self.VIDES:
            return
        if not self.pile or self.pile[-1] != t:
            self.err = "balise </%s> inattendue (pile %s)" % (t, self.pile[-3:])
        else:
            self.pile.pop()


def html_ok(chemin, s):
    p = Equilibre()
    p.feed(s)
    p.close()
    if p.err or p.pile:
        err(chemin, "HTML mal équilibré : %s %s" % (p.err or "", p.pile))


def comparer(ref, val, chemin, souple=()):
    """Même forme que la référence, récursivement."""
    if isinstance(ref, dict):
        if not isinstance(val, dict):
            return err(chemin, "devrait être un dict")
        for k in ref:
            if k not in val:
                err(chemin + "." + k, "clé absente")
            else:
                comparer(ref[k], val[k], chemin + "." + k, souple)
        for k in val:
            if k not in ref and chemin not in souple:
                err(chemin + "." + k, "clé en trop")
    elif isinstance(ref, (list, tuple)):
        if not isinstance(val, (list, tuple)):
            return err(chemin, "devrait être une liste")
        if chemin.endswith(".faq"):
            if len(val) != len(ref):
                err(chemin, "il faut %d questions, il y en a %d" % (len(ref), len(val)))
        elif len(val) != len(ref) and not chemin.endswith(("mot", "carac", "anagramme", "phrase", "marqueur")):
            err(chemin, "longueur %d au lieu de %d" % (len(val), len(ref)))
        for i, (a, b) in enumerate(zip(ref, val)):
            comparer(a, b, "%s[%d]" % (chemin, i), souple)
    elif isinstance(ref, str):
        if not isinstance(val, str) or not val.strip():
            return err(chemin, "texte absent ou vide")
        if set(JETON.findall(ref)) != set(JETON.findall(val)):
            err(chemin, "jetons {…} différents : %s au lieu de %s" % (sorted(set(JETON.findall(val))), sorted(set(JETON.findall(ref)))))
        if ref == val and len(ref) > 25 and "http" not in ref and not ref.startswith("<") and " " in ref:
            err(chemin, "phrase restée identique au français : %r" % ref[:60])
        if "<" in val:
            html_ok(chemin, val)


try:
    mod = importlib.import_module("langue_" + CODE)
except Exception as e:
    print("Impossible de charger langue_%s.py : %s" % (CODE, e))
    sys.exit(1)
LG = mod.LANGUE
for cle in ["code", "nom", "etiquette", "faq_titre", "autres_titre", "home_nom", "borne", "liens_titre", "liens_intro", "aide_joker", "mots", "compteur",
            "nav", "pied_compteurs", "carte_compteur", "carte_anagramme", "accueil", "legal", "licence"]:
    if cle not in LG:
        err(cle, "clé absente de LANGUE")
if erreurs:
    print("\n".join(erreurs)); sys.exit(1)

ref_mots = textes.L["fr"]
ref_cpt = build_compte.L["fr"]
comparer(ref_mots, LG["mots"], "mots")
comparer(ref_cpt, LG["compteur"], "compteur")
for k in ("pages",):
    pass

# Adresses imposées
M, C = LG["mots"], LG["compteur"]
for k, ch in (("anagramme", CHEMINS["anagramme"]), ("lettres", CHEMINS["lettres"]), ("motif", CHEMINS["motif"])):
    if M["pages"][k]["chemin"] != ch:
        err("mots.pages.%s.chemin" % k, "doit être %s, pas %s" % (ch, M["pages"][k]["chemin"]))
if M["prog"]["prefixe"] != CHEMINS["prefixe"]:
    err("mots.prog.prefixe", "doit être %s" % CHEMINS["prefixe"])
if M["prog"]["tool"] != CHEMINS["anagramme"]:
    err("mots.prog.tool", "doit être %s" % CHEMINS["anagramme"])
if C["mots"] != CHEMINS["mots"] or C["car"] != CHEMINS["car"]:
    err("compteur.mots/car", "doivent être %s et %s" % (CHEMINS["mots"], CHEMINS["car"]))
if LG["accueil"]["chemin"] != CHEMINS["accueil"]:
    err("accueil.chemin", "doit être %s" % CHEMINS["accueil"])
if LG["legal"]["chemin"] != CHEMINS["legal"]:
    err("legal.chemin", "doit être %s" % CHEMINS["legal"])
if M["lang"] != CODE or LG["code"] != CODE:
    err("code", "doit être %s" % CODE)
if LG["nav"][0][0] != CHEMINS["anagramme"]:
    err("nav", "le premier lien doit être %s" % CHEMINS["anagramme"])
for cle in ("accueil", "legal"):
    for k in ("chemin", "titre", "desc", "h1", "chapo", "contenu"):
        if not LG[cle].get(k):
            err("%s.%s" % (cle, k), "absent")
    html_ok(cle + ".contenu", LG[cle]["contenu"])
for k in ("titre", "desc", "h1", "chapo"):
    if len(LG["accueil"].get(k, "")) < 8:
        err("accueil." + k, "trop court")
# Longueurs de titres et descriptions (affichage dans Google)
for nom, p in list(M["pages"].items()) + [("compteur." + k, v) for k, v in C["pages"].items()]:
    if len(p["titre"]) > 78:
        err("%s.titre" % nom, "titre trop long (%d signes, 78 au plus)" % len(p["titre"]))
    if len(p["desc"]) > 165:
        err("%s.desc" % nom, "description trop longue (%d signes, 165 au plus)" % len(p["desc"]))
for nom in ("titre", "desc"):
    if len(M["prog"][nom].format(MOT="MOTMOTMO", mot="motmotmo", n=4, k=7, LETTRES="A, B, C, D, E, F, G", liste="aaa, bbb, ccc, ddd")) > (78 if nom == "titre" else 175):
        err("mots.prog." + nom, "trop long une fois rempli")
# Pas de lien interne vers une page qui n'existe pas dans le plan
liens_ok = set(CHEMINS.values()) | {CHEMINS["prefixe"].rstrip("/")} | {"/", "/es", "/it", "/en", "/mentions-legales"}
tout = " ".join(str(v) for v in (LG["pied_compteurs"], M["liens"], M["attrib"], LG["accueil"]["contenu"], LG["legal"]["contenu"]))
for l in set(re.findall(r'href="(/[^"#?]*)"', tout)):
    if l not in liens_ok and not l.startswith(("/mots/", "/" + CODE + "/")) and l not in ("/",):
        err("liens", "lien interne inattendu : %s" % l)
print("OK : %s a la forme attendue." % CODE if not erreurs else "\n".join(erreurs))
sys.exit(1 if erreurs else 0)
