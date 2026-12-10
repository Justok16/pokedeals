#!/usr/bin/env python3
"""Fabrique mots/listes/pt.txt : la liste de mots du portugais du Brésil des outils de mots (anagramme, mots avec ces lettres, mots à trous).

    python3 mots/make_liste_pt.py            # télécharge les sources (versions figées) dans mots/sources/pt/ puis écrit mots/listes/pt.txt

Une seule ligne : les mots séparés par une espace, du plus courant au plus rare (la position est le rang), 2 à 15 lettres,
lettres seules (a-z et à á â ã ç é ê í ó ô õ ú), sans doublon, tous en minuscules.

Sources (versions figées)
  1. FrequencyWords (Hermit Dave), content/2018/pt_br/pt_br_full.txt : fréquences des mots des sous-titres OpenSubtitles 2018.
     Commit 525f9b560de45753a5ea01069454e72e9aa541c6. Contenu sous licence CC BY-SA 4.0 (le dépôt, lui, porte une licence MIT).
     content/2018/en/en_50k.txt (même commit) sert seulement à repérer les mots anglais mêlés aux sous-titres.
  2. Dictionnaire orthographique Hunspell pt_BR (projet VERO, Raimundo Santos Moura, version 3.2, orthographe de l'Accord de 1990),
     copie de LibreOffice/dictionaries, commit 79195b017e6d70151337856c59e7d13d311d6630, dossier pt_BR.
     Licence : LGPL v3 et Mozilla Public License (double licence, voir README_pt_BR.txt). Il ne sert que de filtre : une forme de la
     liste de fréquences n'est gardée que si le correcteur la donne pour bonne.

  3. Wiktionnaire anglais (section « Portuguese »), extrait publié par kaikki.org (kaikki.org-dictionary-Portuguese.jsonl, fichier mis à
     jour le 30 octobre 2026, 610 Mo, lu au vol et réduit à la liste des mots en minuscules). Licence CC BY-SA 4.0 (et GFDL).
     Il ne sert que de second avis : un mot rare absent du Wiktionnaire est écarté s'il est suspect (voir WIKT_*).

Ce que fait le script
  1. Il déploie le dictionnaire Hunspell (racines + affixes) en l'ensemble des formes valides en minuscules (les racines à majuscule,
     donc les noms propres et les sigles, sont ignorées ; les racines marquées « interdites » ou « sans suggestion » aussi).
  2. Il garde les mots de la liste de fréquences qui sont des formes valides et apparaissent au moins MINIMO fois.
  3. Il nettoie : mots de 2 et 3 lettres hors d'une liste fermée (abréviations, sigles, onomatopées), mots anglais mêlés aux
     sous-titres, noms propres et mots étrangers que le correcteur accepte par coïncidence, mots grossiers ou injurieux (liste fermée).
  4. Il écrit les mots du plus fréquent au plus rare.
"""
import collections, gzip, hashlib, os, re, sys, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "sources", "pt")
FW = "525f9b560de45753a5ea01069454e72e9aa541c6"
LO = "79195b017e6d70151337856c59e7d13d311d6630"
FICHIERS = {
    "pt_br_full.txt": "https://raw.githubusercontent.com/hermitdave/FrequencyWords/%s/content/2018/pt_br/pt_br_full.txt" % FW,
    "en_50k.txt": "https://raw.githubusercontent.com/hermitdave/FrequencyWords/%s/content/2018/en/en_50k.txt" % FW,
    "pt_BR.aff": "https://raw.githubusercontent.com/LibreOffice/dictionaries/%s/pt_BR/pt_BR.aff" % LO,
    "pt_BR.dic": "https://raw.githubusercontent.com/LibreOffice/dictionaries/%s/pt_BR/pt_BR.dic" % LO,
    "README_pt_BR.txt": "https://raw.githubusercontent.com/LibreOffice/dictionaries/%s/pt_BR/README_pt_BR.txt" % LO,
}
MINIMO = 14           # apparitions minimales dans le corpus
RATIO_EN = 0.12       # un mot au moins 8 fois plus fréquent en anglais qu'en portugais est écarté (sauf liste ci-dessous)
WIKT_SEUIL = 100      # une racine du correcteur absente du Wiktionnaire n'est gardée que si elle apparaît au moins autant de fois
MIN, MAX = 2, 15
LETTRES = re.compile(r"[a-zàáâãçéêíóôõú]+")

# ------------------------------------------------------------------ listes écrites à la main
# Mots de 2 et 3 lettres gardés (liste fermée : le reste, ce sont des abréviations, des sigles, des onomatopées ou des noms).
COURTS = set("""
de eu um em no na as ao ou já há lá ir só ei oh ah ai ar às aí tu si vi ia pé vá vê dê lê né tá ué ui hã ih
que não com por ele ela sim tem meu seu foi vai sua vou ser sei nós era nos são sou bom ter até quê ver pra tão sem dia pai
mãe vez nem boa faz fez dar lhe oi vão olá diz viu fui vem fiz nas mal amo têm deu ano for aos ali num vir fim mão tal uns
irá mil paz sob luz vim rei alô ama rua pro tio dor voz daí sai tom dez sol lei céu mês dei ler bar mar mau teu pés tia chá
sul rio tua ora dou uau lua usa cão má som ido cor fé pôr par uso use avó vêm der lar avô cai dão dói rir saí pão soa via
gás mel ato és pau fã voo hei hum cem leu dom cia más põe sal eis pó pôs fio fãs sós ovo iam ás aço zoe ira nua pop caí mia
ala ri opa pus are vós clã ame ego cal ida val voa ave ria dai pia pá gol asa aja toa eca nó crê chi rum ava ola fax bum véu
irã sã lã baú riu elo dó eco voe ada cru lia ate boi web uva nus doe oba ova hem zen vil giz gel pós pio ufa rã pás oca
noz apê rãs ímã ore ono ela rei sê aro axe xis anã ajo aba til nôs sé mor lis fá tum pê pró
""".split())

# Mots que le correcteur accepte mais qui sont surtout de l'anglais dans les sous-titres. Les formes de verbes portugais qui
# s'écrivent comme un mot anglais (move, cause, come, figure…) restent dans la liste : voir GARDES.
GARDES = set("""
come comes prove move cause assume vote force prime balance note cave trace cure range complete extreme reserve interfere role
abuse realize declare rode remove compete torture tape presume formula date capture relate recite delete curve pause explore
admire memorize tore embrace file suicide revive determine preserve motive urge lime mango figure incentive plane tales
disperse candidate vague notes reverse pulse serene consume converge suture minimize confine persuade refuse mature dispute
catalogue socialize redefine revolve compute inflame repulse profane maximize decline patronize persevere monopolize
materialize conspire curia refine tribute evade degrade vaporize ignores imagine imagines prepare prepares assumes conjure
compile refute modernize derive dissuade dilate erode continues proves votes passes comes replica labor referendum
mate base cara raro rara sede sedes lobo lobos mina minas sala salas rata ratas mala malas pena penas cena cenas fila filas
vila vilas lado lados cola colas rede redes data datas nota livro tela telas lote lotes lava mesa mesas fim luto
""".split())

# Noms propres, lieux, marques et mots étrangers que le correcteur accepte en minuscules (ou à cause d'une racine rare).
ETRANGERS = set("""
mourinho iago macarena corti tuco milordes rue per tim gus jan fox von min mca pat eva hou ugo mm km kg cm ml ms mg sr etc
vs ppm dpi rpm atm ftp csi spa vip sta boo soo doo moo loo too out are rue ice one
luisiana leninha flamínia pissa acada rebe ameças carcamano cacá clostridium simplex cracolândia helena
frança china índia japão peru israel brasil austrália cuba suíça irlanda polônia suécia argentina vaticano antônio noruega
turquia áustria chile síria jamaica bélgica salomão panamá filipinas marrocos camarões ucrânia bermudas malta indonésia
sudão sérvia guiné malásia líbia macau jordânia lúcia croácia ruanda angola mali nepal armênia barbados édipo laos macedônia
gana emílio ítaca ícaro senegal lituânia moçambique libéria namíbia letônia togo maldivas eslováquia zâmbia tonga judeia
moldávia gabão caledônia guiana madagáscar botsuana mauritânia micronésia barbuda eritreia gâmbia lesoto maurícia comores
pangeia medeia tareia mangueirinha
simão beirute moisés enoque maximiliano irã mateus cheyne celso sibéria nilo borgonha cornélio martinica fagundes caetano nicolau
santoro páris aquiles ontário manchúria napoleão caxemira lourenço saturno jerônimo jeremias satã trípoli satanás cáucaso caifás aragão
málaga andrômeda eugênia saladino valéria tristão abraão ávila anacleto fígaro príamo azazel bretanha estevão lívia bartolomeu ramadã agripa
átila mascarenhas mustafá agustina florença marchal lázaro felícia madona nazareno holanda
gale amaral capuleto cardi rock bali carbone chinoca marfa palestina perro gospel paris moscou lisboa ásia áfrica pequim sofia gomes lopes
""".split())

# Formes sans accent qui sont des mots ordinaires à côté de la forme accentuée (esta/está, faca/façá…) : on les garde.
SANS_ACCENT_OK = set("esta faca bebe ira duvida secretaria publica pratica critica fabrica copia analise".split())
ACCENTS = {"a": "áâã", "e": "éê", "i": "í", "o": "óôõ", "u": "ú", "c": "ç"}
FOIS_ACCENT = 8       # « numero » est écarté si « número » est au moins 8 fois plus fréquent : même mot sans accent, en double dans l'outil

# Prénoms, noms de lieux et de marques que le correcteur accepte en minuscules. Liste obtenue ainsi : mots de la liste qui apparaissent
# aussi dans les sous-titres anglais (en_50k) avec au moins 12 pour cent de leur fréquence portugaise, absents de la liste de Scrabble ENABLE
# et des listes française, espagnole et italienne du site ; relue à la main, les mots ordinaires (não, você, vila, rocha, hino…) en sont retirés.
NOMS = set("""
jesus paul adam charles pete amanda sara lucas francisco nina abram miami liam zoe alicia online rita miguel dana paula dane
curtis trevor joão teresa isabel xena jonas kung paulo irene ricardo jorge boris atlanta agnes gabe stevens carolina amelia
roberto cristina baltimore santiago anita fedor julieta cassandra otis beatles clive mara ada silas choi nico delia vernon
alabama tito greta adele vargas olga rafa rodrigo angus liza maura lina barcelona petra maia valeria cairo leila luís dino
havana margo joana enrique rena raquel lili columbo iolaus ramona catalina portuguese irina angelina catarina viagra
valentina magda alonso cullen helene omaha vicente camila juanita clarissa adelaide jimbo elvira santana jana bernardo manu
palermo patel rambo selina didi valentino cesare sancho madagascar filipe georgina paulina manolo enrico adama mija renata
rosita almeida hari tobin madalena renato hermes beto susana zulu fifi juliana aram lala nando mogo acapulco braxton ono
caracas sabina zola dede mune alana juana spam marcela dalai punjabi inga baltar mortis dumbo hortense molina napa ferrara
ariadne lorena souza molotov sinai esme milena hermione midas brasília sacha alva pluto anais leni pereira nara carmelo goro
gere acosta matias opie fusco bronte tano tum astra nola bunga isabela lyme calista irena alia valera desai anja siena calum
safa luciana josefina rina cato mauro nandu londo selim tetris inge carlota leandro login laredo simba sousa taipei habeas
siro landis manchu melina zeno sebastião vitro babi alisa boeing sumatra indochina nuno padma hefner janos lora marconi rafi
trager offline geri hines madi lorca tiana sosa parma tico sona adela vigo caterina mahdi tilda rodrigues dorcas danes nita
chiba coates magoo alvarado chiu jada escalante fela juma lorazepam marcelino lipo mangal peta fahrenheit bonham trojan abou
jobe jaco dembe elam doppler miramar hopi micha sunita lalo naru mendes maari endo malina rache leto propofol lambo tanja
alcide carola gaeta gael jonjo aino amina ania tama jango dimas garuda moni anata evos tula champa amadeus antares celina
elina rosina amane cindi luminol suna suru teflon gila rino serafina lovelace papua rumi odum charo nagar piti ilaria raus
zina varga lito toru harpo selene landru lele sanada teleprompter nagi loire manju jacobo erectus alhambra bana malu brita
purim polina csis jule viviana chau mortem rupa gondo maradona sama adel jono chui adidas inés lada tatsu malvo malvina ufos
jano gugu sada lela petar migo nair tonia tropicana jeju laertes pedrosa gunga haris potus ramada burgos gamboa hutu punjabis
sava ciara lucho macha baber sado charu goli messalina nagai anto giza stas tani guna marja tibi saro silene noda brandeis
vonda pascoe baloo eval gona masato adem piri jesu nandi situ berber verena ambu razia outa toei achim banta sune floris
selam grenada
""".split())

# Orthographe d'avant 1990 ou du Portugal que le dictionnaire accepte encore (facto, contacto, objectivo, óptimo…) : le Brésil écrit
# fato, contato, objetivo… Ces formes sont écartées. Les formes qui sont aussi correctes au Brésil (aspecto, perspectiva, secção, óptica…) restent.
ANCIEN = re.compile(r"^(?:factos?|factores?|contact(?:o|os|a|ar|e|em|ou|ei|ado|ada|ados|adas|aram|amos|ando|arem|arei|asse|arão)|"
                    r"objecti(?:vo|va|vos|vas|vamente)|objecç(?:ão|ões)|excep(?:to|ção|ções|cional|cionais)|exceptuando|insect(?:o|os|icida|icidas|ívoro|ívoros)|"
                    r"tectos?|elé?ctr|electr|colect(?:iv|or)|desinfect|baptiz|baptism|optimis|amnistia|dialecto|árctic|antárctic|céptic|cepticismo|"
                    r"carácter|arquitecto|rectas?$|recto$|táctic|táctil|tacto$|jacto$|olfacto|artefacto|ejectar|indemniz|lacticínios|octávia|sectores?$|"
                    r"infracç|fracç|registo|registos|afect|efect|directo|directa|correct[oa]|exact[oa]|projecto|projectos|actor|actriz|acção|acções|activ)")

# Mots grossiers ou injurieux écartés : liste fermée de formes exactes. Les mots ordinaires qui leur ressemblent
# (pau, pinto, pica, bicha, vadio, porrada, cagaço, putrefato, computador, disputa…) sont gardés.
BLOQUES = set("""
puta putas puto putos putinha putinhas putaria putarias putada putão putaço putanheiro putona
caralho caralhos caralhada caralhão caralhudo
porra porras porrinha
merda merdas merdinha merdinhas merdão merdoso merdosa merdosos merdosas
foda fodas foder fodo fodes fode fodem fodemos fodeu foderam fodi fodendo fodido fodida fodidos fodidas fodão fodona fodinha
buceta bucetas boceta bocetas bucetão xoxota xoxotas xota xereca xerecas piroca pirocas pirocão
cu cus cuzão cuzões cuzona cuzinho cagão cagona cagões cagalhão cagalhões cagar cago cagas caga cagam cagamos cagou cagaram
cagado cagada cagadas cagados cagando cagadinha cagadão cagaria cague cagador cagadores caganeira cagarem cagará cagasse cagava cagavam
tesão bundão punheteira punhetinha trepa trepada trepadas trepadinha mijona
bosta bostas bostinha bostão
viado viados viada viadinho viadinhos viadão bichona bichonas traveco travecos sapatão sapatões
vagabunda vagabundas vadia vadias arrombado arrombada arrombados arrombadas
punheta punhetas punheteiro punheteiros boquete boquetes siririca siriricas
crioulo crioula crioulos crioulas retardado retardada retardados retardadas
""".split())

# ------------------------------------------------------------------


def telecharger():
    os.makedirs(SRC, exist_ok=True)
    for nom, url in FICHIERS.items():
        p = os.path.join(SRC, nom)
        if not os.path.exists(p):
            print("téléchargement", url)
            req = urllib.request.Request(url, headers={"User-Agent": "listes-de-mots"})
            open(p, "wb").write(urllib.request.urlopen(req, timeout=180).read())


RACINES = set()       # racines du dictionnaire (en minuscules), remplies par formes_valides()
KAIKKI = "https://kaikki.org/dictionary/Portuguese/kaikki.org-dictionary-Portuguese.jsonl"


def wiktionnaire():
    """Wiktionnaire portugais (kaikki.org). Lu au vol (610 Mo), réduit à deux petits fichiers dans sources/pt/ :
    les mots en minuscules, et les noms propres (entrées « name » à majuscule), ramenés en minuscules."""
    c_mots = os.path.join(SRC, "kaikki_pt_formes.txt")
    c_noms = os.path.join(SRC, "kaikki_pt_noms.txt")
    if not (os.path.exists(c_mots) and os.path.exists(c_noms)):
        import json
        print("lecture de", KAIKKI)
        mots, noms = set(), set()
        req = urllib.request.Request(KAIKKI, headers={"User-Agent": "listes-de-mots"})
        with urllib.request.urlopen(req, timeout=900) as r:
            for brut in r:
                try:
                    e = json.loads(brut)
                except ValueError:
                    continue
                w = e.get("word", "")
                if LETTRES.fullmatch(w):
                    mots.add(w)
                elif w[:1].isupper() and e.get("pos") == "name" and LETTRES.fullmatch(w.lower()):
                    noms.add(w.lower())
        open(c_mots, "w", encoding="utf-8").write("".join(w + "\n" for w in sorted(mots)))
        open(c_noms, "w", encoding="utf-8").write("".join(w + "\n" for w in sorted(noms)))
    lire = lambda c: set(ligne.split()[0] for ligne in open(c, encoding="utf-8") if ligne.strip())
    return lire(c_mots), lire(c_noms)


def formes_valides():
    """Déploie racines et affixes de Hunspell (FLAG UTF-8). Racines en minuscules seulement."""
    sfx, pfx = collections.defaultdict(list), collections.defaultdict(list)
    for ligne in open(os.path.join(SRC, "pt_BR.aff"), encoding="utf-8-sig"):
        p = ligne.split()
        if len(p) >= 5 and p[0] in ("SFX", "PFX"):
            if "/Ý" in p[3]:
                continue                      # forme « sans suggestion » (noms d'États abrégés…)
            quita = "" if p[2] == "0" else p[2]
            pose = "" if p[3] == "0" else p[3].split("/")[0]
            cond = None if p[4] == "." else re.compile(p[4] + "$" if p[0] == "SFX" else "^" + p[4])
            (sfx if p[0] == "SFX" else pfx)[p[1]].append((quita, pose, cond))
    formes, interdites = set(), set()
    RACINES.clear()
    for ligne in open(os.path.join(SRC, "pt_BR.dic"), encoding="utf-8-sig").read().split("\n")[1:]:
        ligne = ligne.strip()
        if not ligne:
            continue
        w, _, drapeaux = ligne.partition("/")
        if w != w.lower():
            continue
        if "ý" in drapeaux:
            interdites.add(w)
            continue
        if "Ý" in drapeaux:
            continue
        RACINES.add(w)
        base = [w]
        for b in drapeaux:
            for quita, pose, cond in sfx.get(b, ()):
                if (not quita or w.endswith(quita)) and (cond is None or cond.search(w)):
                    base.append(w[:len(w) - len(quita)] + pose)
        formes.update(base)
        for b in drapeaux:
            for quita, pose, cond in pfx.get(b, ()):
                for f in base:
                    if (not quita or f.startswith(quita)) and (cond is None or cond.search(f)):
                        formes.add(pose + f[len(quita):])
    return formes - interdites


def lire_freq(nom):
    r = {}
    for ligne in open(os.path.join(SRC, nom), encoding="utf-8"):
        w, _, c = ligne.rstrip("\n").rpartition(" ")
        if w not in r:
            r[w] = int(c)
    return r


def construire():
    valides = formes_valides()
    wikt, noms_wikt = wiktionnaire()
    en = lire_freq("en_50k.txt")
    pt = lire_freq("pt_br_full.txt")
    retires = collections.Counter()
    sortie = []
    for w, c in pt.items():
        if not LETTRES.fullmatch(w) or w not in valides or not MIN <= len(w) <= MAX:
            continue
        if c < MINIMO:
            continue
        if len(w) <= 3 and w not in COURTS:
            retires["abréviations, sigles et mots de 2-3 lettres hors liste"] += 1
            continue
        if w in ETRANGERS or w in NOMS:
            retires["noms propres et mots étrangers (liste fermée)"] += 1
            continue
        if re.search(r"(.)\1\1", w):
            retires["lettre répétée trois fois"] += 1
            continue
        if w in en and len(w) > 3 and c / en[w] < RATIO_EN and w not in GARDES:
            retires["mots anglais"] += 1
            continue
        if w not in SANS_ACCENT_OK and not re.search("[àáâãçéêíóôõú]", w):
            meilleur = max((pt.get(w[:i] + v + w[i + 1:], 0) for i, ch in enumerate(w) for v in ACCENTS.get(ch, "")), default=0)
            if meilleur >= FOIS_ACCENT * c:
                retires["formes sans accent doublonnant un mot accentué (numero, chegara…)"] += 1
                continue
        if w in noms_wikt and w not in wikt:
            retires["noms propres du Wiktionnaire (marcelina, valéria…)"] += 1
            continue
        if w not in wikt and w in en:
            retires["absents du Wiktionnaire et présents dans les sous-titres anglais (noms, marques)"] += 1
            continue
        if w not in wikt and len(w) <= 5:
            retires["mots courts (2 à 5 lettres) absents du Wiktionnaire"] += 1
            continue
        if w not in wikt and w in RACINES and c < WIKT_SEUIL:
            retires["racines rares absentes du Wiktionnaire (noms propres, mots douteux)"] += 1
            continue
        if ANCIEN.match(w):
            retires["orthographe ancienne ou du Portugal (facto, contacto…)"] += 1
            continue
        if w in BLOQUES:
            retires["grossiers ou injurieux"] += 1
            continue
        sortie.append((w, c))
    sortie.sort(key=lambda x: (-x[1], x[0]))
    return [w for w, _ in sortie], retires, len(valides)


def main():
    telecharger()
    mots, retires, nvalides = construire()
    assert len(set(mots)) == len(mots) and all(" " not in w for w in mots)
    texte = " ".join(mots) + "\n"
    open(os.path.join(ICI, "listes", "pt.txt"), "w", encoding="utf-8").write(texte)
    brut = texte.encode("utf-8")
    print("formes valides du correcteur :", nvalides)
    for k, v in sorted(retires.items()):
        print("  retirés, %s : %d" % (k, v))
    print("mots :", len(mots))
    print("20 premiers :", " ".join(mots[:20]))
    print("20 derniers :", " ".join(mots[-20:]))
    print("pt.txt : %d octets, gzip -9 : %d octets" % (len(brut), len(gzip.compress(brut, 9, mtime=0))))
    print("sha256 :", hashlib.sha256(brut).hexdigest())


if __name__ == "__main__":
    main()
