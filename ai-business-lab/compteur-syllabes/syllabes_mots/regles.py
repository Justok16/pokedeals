"""Phrase d'explication propre à chaque mot, pour les pages « syllabes d'un mot ».

Rien n'est découpé ici : chaque fonction lit la fiche renvoyée par le moteur (syllabes_mots/moteurs.js) et décrit ce que
le moteur a fait, avec les lettres du mot. Une règle n'est citée que si le découpage du moteur la montre vraiment
(conditions vérifiées sur la fiche) ; sinon la phrase reste descriptive. Chaque fonction renvoie une liste de phrases HTML,
de la plus intéressante à la plus banale ; la page en garde deux.
"""
import re
from html import escape as E


def _coupe(sil, i):
    """« al-le » : les deux syllabes autour de la frontière i."""
    return "<em class=\"ex\">%s-%s</em>" % (E(sil[i]), E(sil[i + 1]))


def _ordre(regles, priorite):
    vus, out = set(), []
    for nom in priorite:
        for n, phrase in regles:
            if n == nom and n not in vus:
                vus.add(n); out.append(phrase)
    return out


# ---------------------------------------------------------------- italien
V_IT = "aeiouàèéìíòóùú"
FORTI_IT = "aeoàèéòó"
PRIO_IT = ["iato", "trittongo", "dittongo", "diacritica", "qu", "digramma", "doppie", "s", "diviso", "lmnr", "muta", "semplice", "mono"]


def italien(f):
    sil, w, k = f["sil"], f["mot"], f.get("k", -1)
    r, pos = [], 0
    for i in range(len(sil) - 1):
        x, y = sil[i], sil[i + 1]
        a, b = x[-1], y[0]
        fin = pos + len(x)                       # indice de b dans le mot
        c = _coupe(sil, i)
        if a in V_IT and b in V_IT:
            if a in FORTI_IT and b in FORTI_IT:
                r.append(("iato", f"«{E(a)}» e «{E(b)}» sono due vocali forti (a, e, o): non formano mai un dittongo e vanno in sillabe diverse ({c}). È uno iato."))
            elif k in (fin - 1, fin) and w[k] in "iuìù":
                r.append(("iato", f"La «{E(w[k])}» porta l'accento della parola: non forma dittongo con la vocale vicina e le due vocali si separano ({c}). È uno iato."))
            elif b == "i" and len(y) > 1 and y[1] in V_IT:
                r.append(("iato", f"La «i» si trova tra due vocali: si lega alla vocale che segue e apre una nuova sillaba ({c})."))
            else:
                r.append(("iato", f"In questa parola «{E(a)}» e «{E(b)}» si pronunciano separate, in due sillabe ({c}): è uno iato."))
        elif a not in V_IT and b not in V_IT:
            attacco = re.match("[^%s]+" % V_IT, y).group(0)
            if a == b:
                r.append(("doppie", f"Le consonanti doppie si dividono, una per sillaba: «{E(a + b)}» dà {c}."))
            elif a == "c" and b == "q":
                r.append(("doppie", f"Il gruppo «cq» si divide come una doppia: {c}."))
            elif a in "lmnr":
                r.append(("lmnr", f"Le consonanti l, m, n, r seguite da un'altra consonante chiudono la sillaba: qui la «{E(a)}» resta con la vocale che la precede ({c})."))
            else:
                r.append(("diviso", f"Il gruppo «{E(a + attacco)}» non può stare all'inizio di una parola italiana: le sue consonanti si dividono tra le due sillabe ({c})."))
        elif a in V_IT:
            attacco = re.match("[^%s]+" % V_IT, y).group(0)
            dopo = y[len(attacco):len(attacco) + 1]
            if attacco in ("gn", "ch", "gh") or (attacco == "gl" and dopo in ("i", "ì")) or (attacco == "sc" and dopo in ("e", "i", "è", "é", "ì")):
                r.append(("digramma", f"Il gruppo «{E(attacco)}» rappresenta un solo suono e non si divide mai: passa intero alla sillaba seguente ({c})."))
            elif attacco[0] == "s" and len(attacco) > 1:
                r.append(("s", f"La «s» seguita da consonante non si stacca dal suo gruppo: «{E(attacco)}» va tutto con la sillaba che segue ({c})."))
            elif len(attacco) == 2 and attacco[1] in "lr" and attacco[0] in "bcdfgptv":
                r.append(("muta", f"Il gruppo «{E(attacco)}» (consonante + {attacco[1]}) resta unito e passa alla sillaba seguente: {c}."))
            elif len(attacco) == 1:
                r.append(("semplice", f"Una consonante sola tra due vocali va con la vocale che segue: la «{E(attacco)}» apre la sillaba «{E(y)}» ({c})."))
        pos = fin
    for s in sil:
        t = s
        m = re.search("qu(?=[%s])" % V_IT, t)
        if m:
            r.append(("qu", f"Dopo la «q» la «u» non fa sillaba da sola: «qu» resta unito alla vocale che segue («{E(s)}»)."))
            t = t.replace("qu", "q", 1)
        m = re.search("(sc|gl|c|g)i(?=[aeouàèéòóù])", t)
        if m:
            r.append(("diacritica", f"In «{E(s)}» la «i» è solo un segno grafico: serve a scrivere il suono di «{E(m.group(1))}» e non conta come vocale a sé."))
            t = t[:m.end() - 1] + t[m.end():]
        for g in re.findall("[%s]{2,}" % V_IT, t):
            if len(g) >= 3:
                r.append(("trittongo", f"«{E(g)}» è un trittongo: tre vocali pronunciate in una sola emissione di voce, quindi in una sola sillaba («{E(s)}»)."))
            elif any(c in "iuìù" for c in g):
                r.append(("dittongo", f"«{E(g)}» è un dittongo: una vocale debole (i, u) accanto a un'altra vocale si pronuncia in una sola emissione di voce, quindi le due restano nella stessa sillaba («{E(s)}»)."))
    if len(sil) == 1 and not r:
        r.append(("mono", f"«{E(w)}» si pronuncia con una sola emissione di voce: è un monosillabo e non si può dividere."))
    return _ordre(r, PRIO_IT)


# ---------------------------------------------------------------- espagnol
V_ES = "aeiouáéíóúü"
ABIERTAS = "aeoáéó"
GRUPOS_ES = ("pr", "br", "tr", "dr", "cr", "gr", "fr", "kr", "pl", "bl", "cl", "gl", "fl", "kl", "tl")
PRIO_ES = ["hiato", "triptongo", "diptongo", "muda", "digrafo", "grupo", "tres", "cierra", "dos", "simple", "mono"]


def _voc_es(s, final):
    """Lettres de la syllabe qui valent voyelle : sans la u muette de que/gue, avec la y finale de mot (hoy, rey)."""
    t = re.sub("([qg])u(?=[eiéí])", r"\1", s)
    if final and len(t) > 1 and t[-1] == "y" and t[-2] in V_ES:
        t = t[:-1] + "i"
    return t


def espagnol(f):
    sil, w = f["sil"], f["mot"]
    r = []
    for i in range(len(sil) - 1):
        x, y = sil[i], sil[i + 1]
        a = x[-1]
        c = _coupe(sil, i)
        h = y[0] == "h" and len(y) > 1 and y[1] in V_ES
        b = y[1] if h else y[0]
        if a in V_ES and b in V_ES and (h or y[0] in V_ES):
            suite = " La h intercalada no cambia nada." if h else ""
            if a in "íú" or b in "íú":
                v = a if a in "íú" else b
                r.append(("hiato", f"La «{E(v)}» lleva tilde y es tónica: rompe el diptongo, así que «{E(a)}» y «{E(b)}» van en sílabas distintas ({c}). Es un hiato.{suite}"))
            elif a in ABIERTAS and b in ABIERTAS:
                r.append(("hiato", f"«{E(a)}» y «{E(b)}» son dos vocales abiertas (a, e, o): nunca forman diptongo y se separan ({c}). Es un hiato.{suite}"))
            elif a == b:
                r.append(("hiato", f"Dos vocales iguales seguidas se pronuncian en sílabas distintas ({c}): es un hiato.{suite}"))
            else:
                r.append(("hiato", f"«{E(a)}» y «{E(b)}» se pronuncian aquí en sílabas distintas ({c}): es un hiato.{suite}"))
            continue
        coda = re.search("[^%s]*$" % V_ES, x).group(0)
        if x[-1] == "y" and len(x) > 1:
            coda = ""
        m = re.match("[^%s]+" % V_ES, y)
        ataque = m.group(0) if m else ""
        if not ataque:
            continue
        if not coda:
            if ataque in ("ch", "ll", "rr"):
                r.append(("digrafo", f"«{E(ataque)}» es un dígrafo (dos letras, un solo sonido): no se separa nunca y pasa entero a la sílaba siguiente ({c})."))
            elif ataque in GRUPOS_ES:
                r.append(("grupo", f"El grupo «{E(ataque)}» (consonante + {ataque[1]}) no se separa: pasa entero a la sílaba siguiente ({c})."))
            elif len(ataque) == 1:
                r.append(("simple", f"Una consonante entre dos vocales va siempre con la segunda vocal: la «{E(ataque)}» abre la sílaba «{E(y)}» ({c})."))
        elif ataque in GRUPOS_ES:
            r.append(("cierra", f"«{E(coda)}» cierra la sílaba y el grupo «{E(ataque)}», que no se separa, abre la siguiente ({c})."))
        elif ataque in ("ch", "ll", "rr") and len(coda) == 1:
            r.append(("cierra", f"«{E(coda)}» cierra la sílaba y el dígrafo «{E(ataque)}», que no se separa, abre la siguiente ({c})."))
        elif len(coda) == 2 and len(ataque) == 1:
            r.append(("tres", f"Con tres consonantes seguidas, las dos primeras («{E(coda)}») se quedan en la sílaba anterior y la última abre la siguiente ({c})."))
        elif len(coda) == 1 and len(ataque) == 1:
            r.append(("dos", f"Dos consonantes entre vocales se reparten: «{E(coda)}» cierra una sílaba y «{E(ataque)}» abre la siguiente ({c})."))
    for j, s in enumerate(sil):
        m = re.search("([qg])u([eiéí])", s)
        if m:
            r.append(("muda", f"En «{E(m.group(0))}» la «u» no suena: no cuenta como vocal de la sílaba «{E(s)}»."))
        t = _voc_es(s, j == len(sil) - 1)
        if re.search("[%s]h[%s]" % (V_ES, V_ES), t):
            g = re.search("[%s]+h[%s]+" % (V_ES, V_ES), t).group(0)
            r.append(("diptongo", f"En «{E(g)}» la h intercalada no impide el diptongo: las vocales quedan en la misma sílaba («{E(s)}»)."))
            continue
        for g in re.findall("[%s]{2,}" % V_ES, t):
            g0 = g[:-1] + "y" if (j == len(sil) - 1 and s.endswith("y") and g.endswith("i") and t.endswith(g)) else g
            if len(g) >= 3:
                r.append(("triptongo", f"«{E(g0)}» es un triptongo: tres vocales que se pronuncian en un solo golpe de voz, en una sola sílaba («{E(s)}»)."))
            elif g0 != g:
                r.append(("diptongo", f"«{E(g0)}» es un diptongo: la «y» final suena como una i átona y se une a la vocal anterior en la misma sílaba («{E(s)}»)."))
            elif g[0] in "iuü" and g[1] in "iuü":
                r.append(("diptongo", f"«{E(g)}» es un diptongo: dos vocales cerradas distintas (i, u) se pronuncian en la misma sílaba («{E(s)}»)."))
            elif any(ch in "iuü" for ch in g):
                r.append(("diptongo", f"«{E(g)}» es un diptongo: una vocal cerrada átona (i, u) junto a otra vocal se pronuncia en un solo golpe de voz, así que las dos quedan en la misma sílaba («{E(s)}»)."))
    if len(sil) == 1 and not r:
        r.append(("mono", f"«{E(w)}» se pronuncia en un solo golpe de voz: es una palabra monosílaba y no se puede separar."))
    return _ordre(r, PRIO_ES)


def tilde_es(f):
    """Phrase sur l'accent écrit, seulement quand la règle générale s'applique sans discussion."""
    w, tipo = f["mot"], f["tipo"]
    tilde = bool(re.search("[áéíóú]", w))
    vns = w[-1] in "aeiouáéíóúns"
    if tipo == "aguda":
        if tilde and vns:
            return f"Lleva tilde porque es aguda y termina en {'vocal' if w[-1] in 'aeiouáéíóú' else '«' + w[-1] + '»'}."
        if not tilde and not vns:
            return "No lleva tilde porque es aguda y no termina en vocal, en n ni en s."
    elif tipo == "llana":
        if tilde and not vns:
            return "Lleva tilde porque es llana y no termina en vocal, en n ni en s."
        if not tilde and vns:
            return f"No lleva tilde porque es llana y termina en {'vocal' if w[-1] in 'aeiou' else '«' + w[-1] + '»'}."
    elif tipo in ("esdrújula", "sobresdrújula") and tilde:
        return "Lleva tilde, como todas las palabras %ss." % tipo
    elif tipo == "monosílaba" and not tilde:
        return "Como regla general, los monosílabos se escriben sin tilde."
    return ""


# ---------------------------------------------------------------- allemand
V_DE = "aeiouyäöüAEIOUYÄÖÜ"
UNITES_DE = ("sch", "ch", "ck", "ph", "th", "qu")
PRIO_DE = ["anfang", "ende", "silbe", "ck", "ch", "doppel", "mehrere", "vokale", "gruppe", "einzel", "diphthong"]
DIPH_DE = {"ei": "aɪ̯", "ai": "aɪ̯", "au": "aʊ̯", "eu": "ɔʏ̯", "äu": "ɔʏ̯"}


def allemand(f):
    w, sil, pos = f["mot"], f["sil"], f["pos"]
    teile = f["trenn"].split("-")
    r = []
    grenzen, p = [], 0
    for s in sil[:-1]:
        p += len(s); grenzen.append(p)
    sprech = "·".join(sil)
    for g in grenzen:
        if g in pos:
            continue
        if g == 1:
            r.append(("anfang", f"Gesprochen hat das Wort {len(sil)} Silben (<em class=\"ex\">{E(sprech)}</em>), aber ein einzelner Vokalbuchstabe am Wortanfang wird nicht abgetrennt: „{E(w[0])}“ bleibt am Zeilenende beim Rest des Wortes."))
        elif g == len(w) - 1:
            r.append(("ende", f"Gesprochen hat das Wort {len(sil)} Silben (<em class=\"ex\">{E(sprech)}</em>), aber ein einzelner Vokalbuchstabe am Wortende wird nicht abgetrennt: „{E(w[-1])}“ bleibt beim Rest des Wortes."))
        else:
            r.append(("silbe", f"Zwischen „{E(w[:g][-3:])}“ und „{E(w[g:][:3])}“ liegt beim Sprechen eine Silbengrenze (<em class=\"ex\">{E(sprech)}</em>), am Zeilenende wird dort aber nicht getrennt."))
    q = 0
    for i, p in enumerate(pos):
        x, y = teile[i], teile[i + 1]
        c = "<em class=\"ex\">%s-%s</em>" % (E(x), E(y))
        a, b = w[p - 1], w[p]
        if p not in grenzen:
            r.append(("silbe", f"An der Stelle {c} darf man am Zeilenende trennen, obwohl beim Sprechen dort keine eigene Silbe beginnt (gesprochen: <em class=\"ex\">{E(sprech)}</em>)."))
            continue
        coda = re.search("[^%s]*$" % V_DE, w[:p]).group(0)
        m = re.match("[^%s]+" % V_DE, w[p:])
        anlaut = m.group(0).lower() if m else ""
        einheit = anlaut in UNITES_DE or len(anlaut) == 1
        if anlaut.startswith("ck"):
            r.append(("ck", f"„ck“ wird nicht getrennt: Es kommt geschlossen auf die neue Zeile ({c})."))
        elif a.lower() == b.lower() and a not in V_DE:
            r.append(("doppel", f"Doppelte Konsonanten werden getrennt, einer bleibt, einer kommt auf die neue Zeile: „{E(a + b)}“ ergibt {c}."))
        elif anlaut in ("ch", "sch") and not coda:
            r.append(("ch", f"„{E(anlaut)}“ steht für einen einzigen Laut und bleibt zusammen: Es kommt geschlossen auf die neue Zeile ({c})."))
        elif coda and einheit:
            r.append(("mehrere", f"Stehen mehrere Konsonanten zwischen zwei Vokalen, kommt nur der letzte auf die neue Zeile: „{E(coda + anlaut)}“ wird zu {c}."))
        elif not coda and einheit and a in V_DE:
            r.append(("einzel", f"Ein einzelner Konsonant zwischen zwei Vokalen kommt auf die neue Zeile: „{E(anlaut)}“ eröffnet die Silbe „{E(y)}“ ({c})."))
        elif a in V_DE and b in V_DE:
            r.append(("vokale", f"Die Vokale „{E(a)}“ und „{E(b)}“ gehören zu zwei verschiedenen Silben: Dazwischen kann man trennen ({c})."))
        elif not anlaut and a not in V_DE and b in V_DE:
            r.append(("gruppe", f"Hier bleibt „{E(a)}“ bei der vorderen Silbe, und die neue Silbe beginnt mit dem Vokal „{E(b)}“: {c}."))
        elif anlaut:
            r.append(("gruppe", f"Die Konsonantengruppe „{E(anlaut)}“ bleibt hier zusammen und eröffnet die neue Silbe: {c}."))
    reim = f.get("rime", "")
    for s in sil:
        for g, ipa in DIPH_DE.items():
            if g in s.lower() and ipa in reim and sum(w.lower().count(x) for x in DIPH_DE if DIPH_DE[x] == ipa) == 1:
                r.append(("diphthong", f"„{E(g)}“ ist ein Doppellaut (Diphthong): Beide Buchstaben gehören zu derselben Silbe „{E(s)}“ und werden nicht getrennt."))
    return _ordre(r, PRIO_DE)


# ---------------------------------------------------------------- français
V_FR = "aeiouyàâäéèêëîïôöùûüÿœæ"
DIGR_FR = ("eau", "eaux", "au", "aux", "ou", "où", "oû", "oi", "oî", "ai", "aî", "ei", "eu", "eû", "œu", "oeu")


def _pl_fr(n):
    return "%d syllabe%s" % (n, "s" if n > 1 else "")


def francais(f):
    w, n = f["mot"], f["n"]
    r = []
    q = f"« {E(w)} »"
    if f["bloque"] and f["cons"] == n + 1 and f["voy"] == n + 1 and f["fin"] == n:
        fin = "-ent" if w.endswith("ent") else "-es"
        quoi = "la terminaison verbale « -ent »" if fin == "-ent" else "le « e » final suivi de « s »"
        r.append(f"Dans {q}, {quoi} ne se prononce pas à l'oral : {_pl_fr(n)}. En poésie classique, cette finale compte pour une syllabe à l'intérieur du vers, même devant une voyelle, car sa consonne empêche l'élision ({_pl_fr(f['cons'])}) ; en fin de vers, elle ne compte pas.")
    elif f["caduc"] and f["ecrit"] == n + 1 and f["cons"] == n + 1 and f["voy"] == n and f["fin"] == n:
        r.append(f"{q} se termine par un e muet. À l'oral, on ne le prononce pas : {_pl_fr(n)}. Dans le découpage écrit appris à l'école, ce e forme une syllabe de plus : {_pl_fr(f['ecrit'])}.")
        r.append(f"En poésie classique, le e muet de {q} compte devant une consonne ({_pl_fr(f['cons'])}), s'élide devant une voyelle ou un h muet ({_pl_fr(f['voy'])}) et ne compte jamais à la fin du vers.")
    elif not f["caduc"] and f["ecrit"] == n and f["cons"] == n and f["voy"] == n:
        if w.endswith("e") and len(w) > 2 and w[-2] in V_FR:
            r.append(f"Dans {q}, le « e » final suit une voyelle : il ne forme jamais de syllabe à lui seul. Le mot compte {_pl_fr(n)} à l'oral, à l'écrit comme en poésie.")
        else:
            r.append(f"{q} ne se termine pas par un e muet : il compte {_pl_fr(n)} à l'oral, dans le découpage écrit comme en poésie.")
    if f["die"] > n:
        base = re.sub("gu(?=[eiéèêy])", "g", w.replace("qu", "q"))
        paires = re.findall("(?:ou|u)(?!i)[aeoyàâäéèêëîïôöûüœ]|[iy][aoyàâäîïôöuùûüœ]", base)
        quoi = f"les voyelles « {E(paires[0])} »" if len(paires) == 1 and f["die"] == n + 1 else "des voyelles qui se suivent"
        r.append(f"Dans {q}, {quoi} se prononcent d'une seule émission de voix dans la langue courante. En poésie classique, on peut les prononcer séparément (c'est une diérèse), ce qui donne {_pl_fr(f['die'])}{' sans le e muet final' if f['caduc'] else ''}.")
    # groupes de lettres-voyelles : cité seulement si le compte du moteur confirme « un groupe = une syllabe »
    coeur = w
    if f["bloque"]:
        coeur = w[:-3] if w.endswith("ent") else w[:-2]
    elif f["caduc"]:
        coeur = w[:-1]
    c2 = re.sub("gu(?=[eiéèêy])", "g", coeur.replace("qu", "q"))
    c2 = re.sub("ge(?=[aoâôu])", "g", c2)
    groupes = re.findall("[%s]+" % V_FR, c2)
    if len(groupes) == n:
        dig = [g for g in groupes if g in DIGR_FR]
        if dig:
            g = dig[0]
            r.append(f"Les {'trois' if len(g) == 3 else 'deux' if len(g) == 2 else str(len(g))} lettres « {E(g)} » se lisent ensemble : elles ne forment qu'une seule syllabe.")
    if not r:
        r.append(f"{q} compte {_pl_fr(n)} à l'oral, {_pl_fr(f['ecrit'])} dans le découpage écrit et, en poésie classique, {_pl_fr(f['cons'])} devant une consonne.")
    return r


# ---------------------------------------------------------------- anglais
def groupes_en(w):
    """Groups of vowel letters. « y » counts as a consonant at the start of the word or between two vowel letters."""
    t = list(w.replace("qu", "q"))
    for i, c in enumerate(t):
        if c == "y" and i + 1 < len(t) and t[i + 1] in "aeiou" and (i == 0 or t[i - 1] in "aeiou"):
            t[i] = "#"
    return re.findall("[aeiouy]+", "".join(t))


def _pl_en(n):
    return "%d syllable%s" % (n, "" if n == 1 else "s")


def anglais(f):
    w, n, opts = f["mot"], f["n"], f.get("opts")
    G = groupes_en(w)
    g = len(G)
    r = []
    q = f"“{E(w)}”"
    liste = ", ".join("“%s”" % E(x) for x in G)
    if opts and len(opts) > 1:
        return [f"The pronouncing dictionary lists more than one way to say {q}: {' or '.join(str(o) for o in opts)} syllables, depending on the speaker and on how carefully the word is pronounced.",
                f"In its spelling, {q} has {g} group{'s' if g != 1 else ''} of vowel letters ({liste}); the most common pronunciation has {n} vowel sound{'s' if n > 1 else ''}."]
    fin_e = bool(re.search("[^aeiouy]e$", w)) and not re.search("[^aeiouy]le$", w)
    garde = bool(re.search("[^aeiouy](e|es|ed)$", w))
    if fin_e and n == g - 1:
        m = re.search("[aeiouy]+[^aeiouy]+e$", w)
        fin = m.group(0) if m else w[-2:]
        r.append(f"The final “e” of {q} is silent: in the ending “-{E(fin)}”, it is written but not pronounced, so it does not add a syllable.")
    elif w.endswith("ed") and len(w) > 3 and n == g - 1 and w[-3] not in "tdaeiouy":
        r.append(f"The ending “-ed” is pronounced here as a single consonant sound, with no vowel: it does not add a syllable to {q}.")
    elif w.endswith("ed") and len(w) > 4 and n == g and w[-3] in "td":
        r.append(f"After “{w[-3]}”, the ending “-ed” is pronounced as a syllable of its own: that is the last syllable of {q}.")
    elif re.search("[^aeiouy]le$", w) and n == g and len(w) > 3:
        r.append(f"The ending “-{E(w[-3:])}” forms a syllable of its own, even though its “e” is silent.")
    elif re.search("(s|x|z|ch|sh|c|g)es$", w) and n == g and len(w) > 4:
        r.append(f"After a hissing sound (s, z, x, ch, sh, soft c or g), the ending “-es” is pronounced as an extra syllable.")
    elif w.endswith("es") and n == g - 1 and not re.search("(s|x|z|ch|sh|c|g|[aeiouy])es$", w):
        r.append(f"The “e” of the ending “-es” is silent in {q}: the ending adds a consonant sound, not a syllable.")
    if n == g and not garde and not w.endswith(("sm", "thm")):
        if g == 1:
            r.append(f"{q} has a single vowel sound, written “{E(G[0])}”: one vowel sound, one syllable.")
        else:
            r.append(f"{q} has {n} vowel sounds, one for each group of vowel letters in its spelling ({liste}): {_pl_en(n)}.")
        equipe = [x for x in G if len(x) > 1]
        if equipe:
            r.append(f"The letters “{E(equipe[0])}” work as a team here: together they stand for a single vowel sound.")
    elif n > g and not w.endswith(("sm", "thm")):
        longs = [x for x in G if len(x) > 1]
        if n == g + 1 and len(longs) == 1:
            r.append(f"In {q}, the letters “{E(longs[0])}” are not a single sound: they are pronounced as two separate vowel sounds, which gives {_pl_en(n)}.")
        else:
            r.append(f"{q} is pronounced with more vowel sounds ({n}) than it has groups of vowel letters ({g}): some neighbouring vowels are said separately.")
    elif n < g and not r:
        r.append(f"Not every written vowel is pronounced: {q} is spelled with {g} groups of vowel letters ({liste}) but said with {n} vowel sound{'s' if n > 1 else ''}.")
    if f.get("regles") and f["regles"] != n and f["regles"] not in (opts or []):
        r.append(f"This is an irregular spelling: reading rules alone would suggest {_pl_en(f['regles'])}, but the pronouncing dictionary gives {n}.")
    if not r:
        r.append(f"{q} is spelled with {g} group{'s' if g != 1 else ''} of vowel letters ({liste}) and pronounced with {n} vowel sound{'s' if n > 1 else ''}: {_pl_en(n)}.")
    return r


REGLES = {"it": italien, "es": espagnol, "de": allemand, "fr": francais, "en": anglais}
