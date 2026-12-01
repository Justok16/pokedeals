#!/usr/bin/env python3
"""Fabrique rimes_dict.js (dictionnaire de rimes compact) à partir de Lexique 3.83.

    python3 fr_rimes/make_dict.py            # régénère fr_rimes/rimes_dict.js
    python3 fr_rimes/make_dict.py --echantillon 300   # écrit aussi un échantillon aléatoire à relire

Sources (téléchargées dans fr_rimes/sources/ si elles n'y sont pas, jamais publiées telles quelles) :
  - Lexique 3.83 (New, Pallier, Brysbaert, Ferrand), licence CC BY-SA 4.0 : prononciation, catégorie, fréquence.
  - une liste de formes françaises (dépôt GitHub words/an-array-of-french-words, licence MIT) : sert seulement
    de filtre pour écarter les mots étrangers, noms propres et coquilles ; aucune de ses données n'est recopiée.

Le fichier produit contient cinq chaînes parallèles (une entrée = une prononciation d'un mot, dans l'ordre alphabétique) :
  o : écritures, séparées par « ; », chacune précédée du nombre de lettres reprises au début du mot précédent (base 36)
  q : fins phonétiques, séparées par « ; » : jusqu'à deux sons avant la dernière voyelle, cette voyelle et ce qui la suit
  n : nombre de syllabes prononcées (un chiffre par entrée)
  c : catégories (1 nom, 2 verbe, 4 adjectif, 8 autre) + 16 si la rime est féminine (un caractère en base 32 par entrée)
  f : tranche de fréquence, 0 = très courant (un caractère en base 36 par entrée ; tranche = partie entière de 2 × log2(rang + 1))
"""
import csv, collections, gzip, hashlib, json, math, os, random, re, sys, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "sources")
LEXIQUE_URL = "http://www.lexique.org/databases/Lexique383/Lexique383.tsv"
LEXIQUE_SHA = "637ba37a767a66679c48371d673ece50cbf541b49a4e40e598963d4f3fbce52b"
REF_URL = "https://raw.githubusercontent.com/words/an-array-of-french-words/master/index.json"

# Alphabet phonétique du fichier : celui de Lexique, avec trois signes remplacés pour rester en ASCII.
#   voyelles : a i y(u) u(ou) o O e(é) E(è) 3(e de « le ») 2(eu de feu) 9(eu de peur) 5(in) 1(un) 4(an) 6(on)
VOYELLES = "aiyuoOeE329514" + "6"
TRAD = str.maketrans({"§": "6", "°": "3", "@": "4"})

# ---------------------------------------------------------------- listes de nettoyage
COURTS_OK = set("a à y ô ah ai an as au ce ci de du dû eh en es et eu fa il je la le lu là ma me mi mû ne ni nu né oh on or os ou où pu ré sa se si su ta te tu un us va vu ça çà dé do aï hé ha ho fi".split())

# Mots grossiers ou injurieux : lemmes écartés (toutes leurs formes) et motifs sur l'écriture.
VULG_LEMMES = set("""con conne connard connasse connerie conneau connement déconner déconnage déconneur
enculer enculé enculée enculeur enculade enculage merde merder merdeux merdeuse merdique merdier merdouille
emmerder emmerdeur emmerdeuse emmerde emmerdement emmerdant démerder démerdard chier chiant chiasse chieur chieuse
chiotte chiottes chiure chierie chiée pute putain putasse putasser putasserie putassier salope salaud salop
salopard saloperie saloper salopiot bite biter couille couillon couillonner couillonnade couillu niquer nique
branler branleur branleuse branlette branlée foutre refoutre contrefoutre foutu foutaise foutoir foutrement
foutral foutriquet bordel bordélique pisse pisser pisseur pisseuse pisseux pissat pissotière pissou pissoir
cul cucul baise baiseur baiseuse baisodrome baisouiller bandant bandaison garce catin pouffiasse poufiasse
pétasse grognasse pouffe enfoiré trouduc partouze partouzer partouzard sodomiser sodomie sodomite fellation
nichon nibard foufoune chagatte clito burnes burne roubignoles roupettes zob biroute chibre braquemart fion
dégueuler dégueulis dégueulasse dégueu pédé pédale pédoque gouine tantouze tantouse tarlouze tafiole fiotte lopette
nègre négresse négro négrillon bougnoule bicot crouille youpin youpine youtre chinetoque bamboula moricaud
métèque boche chleuh rital amerloque espingouin polack polaque niakoué bridé""".split())
VULG_MOTIFS = re.compile(r"^(encul|emmerd|démerd|merd|connar|connass|conneri|déconn|couill|niqu(e|é|er|ée|és|ées|ent|es|ez)$|putain|putass|"
                         r"put(e|es)$|salop|salaud|pouff?iass|pétass|bougnoul|youpin|négro|nègre|négress|chinetoq|tantou[sz]|tarlou[sz]|"
                         r"partouz|sodom|foutr|foutu|foutai|foutoir|pédé|chiott|branleu|branlett)")
# Mots étrangers, noms propres ou abréviations qui passent le filtre de la liste de référence.
HORS = set("""der messer group feldwebel führer reichstag strasse jenny penny paddy jack mark marks yeah of the you
mlle mme com hippo drifter thomas jacques bonnie isabelle sylvie claude sophie xavier renaud tom élie élia
ok svp km cm mm ml kg dc pc tv cd wc bd pa ph gy by to da re qu ya yu aa fy gi go li lé ob ra ri ru té ut mn dm
ka co bi bu bé hi in na pi ta us""".split()) - COURTS_OK - {"pi", "bu", "us", "in"}
# Mots absents de la liste de référence mais français et courants (relus un par un).
AJOUTS = set("""gaîté retrouvailles nounours doudou apéro labo info infos resto expo manif récré accro parano hétéro
méga hyper maxi déco mémo perso intello baseball jackpot cappuccino mozzarella tofu kebab karaoké piercing casting
drone drones plateforme texto clonage antivirus surfeur surfeurs rappeur sociopathe pentagramme homophobe
maltraitance joignable injoignable enfermement viennoiserie quiz yéti fragrance embrun patin patins chaman glamour
séropositif séropositive séropositifs mafieux normalité contreplaqué émotionnellement absurdement réinsertion
écolière écolières bretonne bretonnes opposants arrivants charentaises nourritures dires savoirs avoirs couchers
soupers levers repentirs reculs ferments lins banals navals saufs aucuns aucunes bonhommes gisants gisante
brisants bruissante bruissants bruissantes chatoyante chatoyantes chatoyants chuchotante dégoulinante
dégoulinantes dégoulinants craquante craquantes craquants déroutante grondante tournoyante tournoyants
finissante obsédantes obsédants ricanante ricanantes tonnante berlinois berlinoise viennois viennoise viennoises
toulousain toulousains niçois niçoise nantais strasbourgeois luxembourgeois californien californienne colombiens
colombienne athénien athénienne athéniens moscovite moscovites bosniaque bosniaques camerounais gabonais
portoricain portoricaine portoricains martiniquais martiniquaise algérois narbonnais navarrais lapon
bolchevique bolcheviques pharaonique parabolique quantique gravitationnel gravitationnelle intergalactique
dermatologique cruciforme indétectable inatteignable téléportation hyperespace crématorium liposuccion
tomographie méthadone phéromones sensuellement biologiquement spasmodiquement chirurgicalement affectivement
enfantinement malignement muettement épaissement fugacement monotonement pâlement cheeseburger burger burgers
pancake pancakes cookie cookies tacos taco blinis chili cheddar tagliatelles bolognaise merlot nirvâna mandala
kippa shabbat chapka bandana minijupe minijupes doudoune doudounes tong tongs caméscope vidéoclub sitcom jacuzzi
frisbee roller rollers backgammon pitbull maracas mariachi bouzouki striptease sniper snipers paparazzi
talibans conquistadors antiterroriste machiste franquisme entourloupe entourloupes rebelote abracadabra youpi
miam beurk berk ouah hourrah badaboum vroum damoiselle fastoche balèze balèzes impec gratos cuistot cuistots
clébard clébards rouste marrade chouïa bestiau toxico toxicos alcoolo alcoolos collabo collabos catho cathos
aristo aristos écolo écolos gynéco kiné prépa compo impro synthé exam exams instit sécu appart apparts restau
restaus restos fac facs indic indics croco crocos rhino hebdo psycho mytho mégalo paranos untel unetelle revoilà
revoici encor dudit avent bohême ténèbre aujourd'hui quelqu'un chef-d'oeuvre chefs-d'oeuvre hors-d'oeuvre
main-d'oeuvre trompe-l'oeil presqu'île là-dedans centre-ville grand-rue micro-ondes sans-pareil demi-siècle
redécouvrir réécrire télécharger cibler zapper zoomer réguler léviter finaliser revisiter recadrer recontacter
cliquer redessiner grésiller rembobiner menotter rebrancher interagir reconfigurer positiver séquencer
défenestrer chorégraphier rediriger réentendre revérifier nominer biper briefer surligner occire cosigner
autodétruire rapper taguer reboucler sinuer sourdre bringuebaler réinterroger redormir reparcourir réembarquer
remuscler retransformer""".split())

FORME = re.compile(r"^[a-zàâäçéèêëîïôöùûüÿœæ]+(-[a-zàâäçéèêëîïôöùûüÿœæ]+)*$")


def telecharge(url, nom, sha=None):
    os.makedirs(SRC, exist_ok=True)
    chemin = os.path.join(SRC, nom)
    if not os.path.exists(chemin):
        print("téléchargement de", url)
        urllib.request.urlretrieve(url, chemin)
    if sha:
        h = hashlib.sha256(open(chemin, "rb").read()).hexdigest()
        if h != sha:
            sys.exit("empreinte inattendue pour %s : %s" % (nom, h))
    return chemin


def queue(phon):
    """Fin phonétique gardée : deux sons avant la dernière voyelle, cette voyelle et la suite."""
    k = max(i for i, c in enumerate(phon) if c in VOYELLES)
    if phon[k] == "3":                       # un e de soutien n'est la voyelle de rime que s'il est seul (le, que)
        pleines = [i for i, c in enumerate(phon) if c in VOYELLES and c != "3"]
        if pleines:
            k = pleines[-1]
    return phon[max(0, k - 2):]


def rime_feminine(ortho, phon, verbe):
    """Rime féminine : le mot finit par un e muet (-e, -es, -ent des verbes)."""
    fin_voy = phon[-1] in VOYELLES
    if ortho.endswith("ent") and verbe and not phon.endswith("4") and len(ortho) > 4:
        if ortho.endswith(("aient", "oient")) and fin_voy:
            return ortho not in ("soient",) and not ortho.endswith("aient")   # voient, croient : féminines ; -aient, soient : masculines
        return True
    for fin in ("es", "e", "ë", "ës"):
        if ortho.endswith(fin):
            base = ortho[:-len(fin)]
            if not base:
                return False
            if not fin_voy:
                return True                                   # arbre, roses, table
            if phon[-1] == "3":
                return False                                  # le, que, lorsque
            return base[-1] in "aeiouyéèêëîïôûüàâù"           # vie, joue, aimée ; mais les, des, forte (é prononcé)
    return False


# Corrections apportées aux transcriptions de Lexique (toutes listées dans LICENCE-DONNEES.txt).
CORRECTIONS = {("violent", "NOM"): "vjol4"}
# Prononciations ajoutées : Lexique n'en donne qu'une pour ces mots.
PRON_AJOUTEES = [("tous", "tu", "ADJ", 900.0), ("os", "o", "NOM", 20.0)]
CONS = "[^" + VOYELLES + "]"


def corrige(o, p, cg):
    if (o, cg) in CORRECTIONS:
        return CORRECTIONS[(o, cg)]
    if p.endswith("3") and any(c in VOYELLES and c != "3" for c in p):
        p = p[:-1]                                              # e final noté par erreur (blanche, probable)
    p = re.sub("2(R" + CONS + "*)$", r"9\1", p)                # peur : eu ouvert devant r
    p = re.sub("e(" + CONS + "+)$", r"E\1", p)                 # payent, couvre-chef : è en syllabe fermée
    p = re.sub("o(R" + CONS + "*)$", r"O\1", p)                # ignore, dinosaure : o ouvert devant r
    p = re.sub("Oz$", "oz", p)                                  # -ose : o fermé
    if p.endswith("e") and re.search("(ais|ait|aie|aies)$", o):
        p = p[:-1] + "E"                                        # quais, gais, ait, palmeraie : è comme les autres mots en -ai-
    return p


def construit(echantillon=0):
    lex = telecharge(LEXIQUE_URL, "Lexique383.tsv", LEXIQUE_SHA)
    ref = set(json.load(open(telecharge(REF_URL, "x_index.json"), encoding="utf-8")))
    rows = list(csv.DictReader(open(lex, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    dans_ref = lambda w: w in ref or w.replace("oe", "œ") in ref

    formes_lemme = collections.defaultdict(list)
    freq_ortho = collections.defaultdict(float)
    for r in rows:
        formes_lemme[(r["lemme"], r["cgram"][:3])].append(r["ortho"])
        freq_ortho[r["ortho"]] += float(r["freqfilms2"]) + float(r["freqlivres"])

    def verbe_connu(r):
        fs = formes_lemme.get((r["lemme"], "VER"), [])
        return len(fs) >= 2 and (dans_ref(r["lemme"]) or any(dans_ref(x) for x in fs))

    rejets = collections.Counter()
    gardes = []
    for r in rows:
        o, p, cg, lem = r["ortho"], r["phon"], r["cgram"], r["lemme"]
        if o in AJOUTS or (lem in AJOUTS and cg[:3] in ("VER", "AUX")):
            pass
        elif not FORME.match(o):
            rejets["écriture (espace, apostrophe, point)"] += 1; continue
        elif len(o) <= 2 and o not in COURTS_OK:
            rejets["lettres, sigles et abréviations"] += 1; continue
        elif o in HORS or lem in HORS:
            rejets["étrangers, noms propres (liste)"] += 1; continue
        elif not dans_ref(o):
            if "-" in o:
                rejets["composés absents de la référence"] += 1; continue
            if not (cg[:3] in ("VER", "AUX") and verbe_connu(r)):
                rejets["absents de la référence"] += 1; continue
        elif len(o) == 3 and freq_ortho[o] < 0.5:
            rejets["mots de 3 lettres très rares"] += 1; continue
        if lem in VULG_LEMMES or o in VULG_LEMMES or VULG_MOTIFS.search(o) or VULG_MOTIFS.search(lem):
            rejets["grossiers ou injurieux"] += 1; continue
        if not p or "x" in p or not any(c in "aiyuoOeE°2951@§" for c in p):
            rejets["prononciation étrangère ou vide"] += 1; continue
        gardes.append(r)

    for o, p, cg, f in PRON_AJOUTEES:
        gardes.append({"ortho": o, "phon": p, "cgram": cg, "freqfilms2": f, "freqlivres": f})
    # une entrée par (écriture, fin phonétique, genre de rime)
    entrees = {}
    for r in gardes:
        o = r["ortho"]
        p = r["phon"].translate(TRAD)
        cg = r["cgram"]
        p = corrige(o, p, cg)
        verbe = cg in ("VER", "AUX")
        if verbe and o.endswith("ai") and p.endswith("E"):
            p = p[:-1] + "e"                                    # passé simple et futur en -ai : é fermé (usage soutenu et rime classique)
        cat = 1 if cg == "NOM" else 2 if verbe else 4 if cg == "ADJ" else 8
        fem = rime_feminine(o, p, verbe)
        f = (float(r["freqfilms2"]) + float(r["freqlivres"])) / 2
        cle = (o, queue(p), fem)
        e = entrees.setdefault(cle, dict(o=o, q=cle[1], fem=fem, cat=0, f=0.0, syl=collections.Counter(), phon=collections.Counter()))
        e["cat"] |= cat; e["f"] += f
        e["syl"][sum(c in VOYELLES for c in p)] += f + 1e-6
        e["phon"][p] += f + 1e-6
    liste = list(entrees.values())
    # rang de fréquence puis tranche : une tranche par demi-octave de rang
    liste.sort(key=lambda e: (-e["f"], e["o"]))
    for rang, e in enumerate(liste):
        e["rang"] = rang
        e["tr"] = min(35, int(2 * math.log2(rang + 1)))
        e["n"] = min(9, e["syl"].most_common(1)[0][0])
    return liste, rejets, len(rows)


B36 = "0123456789abcdefghijklmnopqrstuvwxyz"


def code(liste):
    liste = sorted(liste, key=lambda e: (e["o"], e["rang"]))
    o_, prec = [], ""
    for e in liste:
        o = e["o"]
        k = 0
        while k < min(len(o), len(prec), 35) and o[k] == prec[k]:
            k += 1
        o_.append(B36[k] + o[k:])
        prec = o
    return {"o": ";".join(o_), "q": ";".join(e["q"] for e in liste), "n": "".join(str(e["n"]) for e in liste),
            "c": "".join(B36[e["cat"] | (16 if e["fem"] else 0)] for e in liste), "f": "".join(B36[e["tr"]] for e in liste)}


def main():
    n_ech = int(sys.argv[sys.argv.index("--echantillon") + 1]) if "--echantillon" in sys.argv else 0
    liste, rejets, n_lignes = construit()
    donnees = code(liste)
    mots = len({e["o"] for e in liste})
    meta = {"version": 1, "source": "Lexique 3.83", "licence": "CC BY-SA 4.0", "mots": mots, "entrees": len(liste)}
    js = ("/* Dictionnaire de rimes : données dérivées de Lexique 3.83 (Boris New, Christophe Pallier, Marc Brysbaert, Ludovic Ferrand),\n"
          "   http://www.lexique.org. Licence Creative Commons Attribution - Partage dans les mêmes conditions 4.0 International\n"
          "   (CC BY-SA 4.0), https://creativecommons.org/licenses/by-sa/4.0/deed.fr. Modifications : voir LICENCE-DONNEES.txt.\n"
          "   Ce fichier est lui-même diffusé sous CC BY-SA 4.0. Produit par make_dict.py : ne pas modifier à la main. */\n"
          "(function(r){var d=" + json.dumps(dict(meta, **donnees), ensure_ascii=False, separators=(",", ":")) +
          ";if(typeof module!==\"undefined\"&&module.exports)module.exports=d;else{r.RimesDict=d;if(r.Rimes&&r.Rimes.recevoir)r.Rimes.recevoir(d);}})"
          "(typeof window!==\"undefined\"?window:this);\n")
    sortie = os.path.join(ICI, "rimes_dict.js")
    open(sortie, "w", encoding="utf-8").write(js)
    brut = len(js.encode("utf-8"))
    gz = len(gzip.compress(js.encode("utf-8"), 9))
    print("lignes Lexique :", n_lignes, "| mots gardés :", mots, "| entrées (mot × prononciation) :", len(liste))
    print("homographes à plusieurs fins phonétiques :", sum(1 for c in collections.Counter(e["o"] for e in liste).values() if c > 1))
    print("rejets :", dict(rejets))
    print("taille : %d octets bruts, %d octets en gzip -9" % (brut, gz))
    json.dump({"mots": mots, "entrees": len(liste), "brut": brut, "gzip": gz, "rejets": dict(rejets), "lignes_lexique": n_lignes},
              open(os.path.join(ICI, "rimes_dict.stats.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if n_ech:
        rnd = random.Random(20261201)
        ech = rnd.sample(liste, n_ech)
        with open(os.path.join(ICI, "echantillon.tsv"), "w", encoding="utf-8") as f:
            f.write("mot\tprononciation(s) Lexique\tfin gardée\tsyllabes\trime\tcatégories\ttranche\n")
            for e in sorted(ech, key=lambda e: e["o"]):
                cats = "".join(l for b, l in ((1, "N"), (2, "V"), (4, "A"), (8, "x")) if e["cat"] & b)
                f.write("\t".join([e["o"], ",".join(e["phon"]), e["q"], str(e["n"]), "F" if e["fem"] else "M", cats, str(e["tr"])]) + "\n")
        print("échantillon écrit :", n_ech)


if __name__ == "__main__":
    main()
