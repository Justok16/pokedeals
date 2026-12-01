"""English pages of the site (syllable counter and haiku checker). Called by build.py:

    import build_en
    urls += build_en.construire(BASE, css, favicon)

Writes site/en/index.html, site/en/haiku-checker.html, site/en/legal.html, and copies dict.js
(the pronunciation dictionary, loaded by the pages after they are displayed) and its licence into site/en/.
"""
import os, json, shutil, hashlib
from html.parser import HTMLParser
import langues


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts = []
    def handle_data(self, d):
        self.parts.append(d)


def text_only(t):
    p = _Text(); p.feed(t); p.close()
    return "".join(p.parts)


HERE = os.path.dirname(os.path.abspath(__file__))
NAV = langues.NAVS["en"]
CARDS = {
 "/en": ("Syllable Counter", "Count the syllables of a word, a line or a whole text."),
 "/en/haiku-checker": ("Haiku Checker", "Check your three lines: 5, 7 and 5 syllables."),
 langues.CARTE_COMPTEUR["en"][0]: langues.CARTE_COMPTEUR["en"][1:],
 langues.CARTE_ANAGRAMME["en"][0]: langues.CARTE_ANAGRAMME["en"][1:],
}

CSS_EN = """
.mots{min-width:0}
.mots .w{white-space:normal;overflow-wrap:anywhere;text-align:left}
.mots .est{text-decoration:underline dotted var(--doux);text-decoration-thickness:1.5px;text-underline-offset:5px}
.mots button.two{font:inherit;color:inherit;background:none;border:0;border-bottom:1.5px dashed var(--accent);border-radius:0;padding:0;cursor:pointer}
.mots button.two:hover{color:var(--accent)}
.mots sup span{font-weight:400;color:var(--doux)}
.hint{display:block;width:100%;font:13px/1.4 system-ui,sans-serif;color:var(--doux);margin-top:2px}
.legende{color:var(--doux);font-size:14px;margin:12px 0 0}
.legende[hidden],.verdict[hidden]{display:none}
textarea.court{min-height:132px}
.tableau{overflow-x:auto}
"""


def tool(label, placeholder, short, empty, verdict):
    return f"""<section class="outil" aria-label="Tool">
  <label class="champ" for="text">{label}</label>
  <textarea id="text" class="{'court' if short else ''}" spellcheck="false" autocomplete="off" placeholder="{placeholder}"></textarea>
  <div class="total" aria-live="polite">
    <span class="grand" id="total">0</span><span id="label">syllables</span>
    <span class="menus" id="meta"></span>
  </div>
  {'<p class="verdict" id="verdict" role="status" hidden></p>' if verdict else ''}
  <ol class="lignes" id="lines"></ol>
  <p class="vide" id="empty">{empty}</p>
  <p class="legende" id="legend" hidden></p>
  <div class="boutons">
    <button type="button" id="example">Try an example</button>
    <button type="button" id="clear">Clear</button>
  </div>
</section>"""


TWO_COUNTS = """<section>
<h2>Why some words have two counts</h2>
<p>Some English words are said in two ways, and both are correct. The counter shows the two numbers next to these words, for example <em class="ex">fire</em> <strong>1/2</strong>. It uses the first one by default: tap the word to switch, and the totals follow.</p>
<div class="tableau"><table>
<thead><tr><th>Word</th><th>Shorter</th><th>Longer</th></tr></thead>
<tbody>
<tr><td><em class="ex">fire, hour, tired</em></td><td>1: <em class="ex">fire</em></td><td>2: <em class="ex">fi-er</em></td></tr>
<tr><td><em class="ex">every</em></td><td>2: <em class="ex">ev-ry</em></td><td>3: <em class="ex">ev-er-y</em></td></tr>
<tr><td><em class="ex">family</em></td><td>2: <em class="ex">fam-ly</em></td><td>3: <em class="ex">fam-i-ly</em></td></tr>
<tr><td><em class="ex">different</em></td><td>2: <em class="ex">dif-frent</em></td><td>3: <em class="ex">dif-fer-ent</em></td></tr>
<tr><td><em class="ex">chocolate</em></td><td>2: <em class="ex">choc-late</em></td><td>3: <em class="ex">choc-o-late</em></td></tr>
<tr><td><em class="ex">interesting</em></td><td>3: <em class="ex">in-tres-ting</em></td><td>4: <em class="ex">in-ter-est-ing</em></td></tr>
<tr><td><em class="ex">poem</em></td><td>1: <em class="ex">pome</em></td><td>2: <em class="ex">po-em</em></td></tr>
</tbody>
</table></div>
<p>Two things explain most of these pairs. In everyday speech, a weak vowel in the middle of a word is often dropped (<em class="ex">ev-ry</em>, <em class="ex">cam-ra</em>, <em class="ex">fav-rite</em>). And a long vowel followed by <em class="ex">r</em> or <em class="ex">l</em> can be stretched into two beats (<em class="ex">fi-er</em>, <em class="ex">ow-er</em>). Poets and songwriters use whichever version fits the line.</p>
</section>
"""

PAGES = [
 dict(path="/en", file="en/index.html", mode="count",
  title="Syllable Counter: How Many Syllables in Any Word or Text",
  desc="Type or paste a word, a sentence or a poem. The syllable counter shows the total and the count for each line and each word, using a pronunciation dictionary of more than 125,000 words. Free.",
  h1="Syllable Counter",
  intro="Type a word or paste a text. The number of syllables appears as you type, with the detail for each line and each word.",
  tool=tool("Your word or text", "Type or paste here…", False, "The count for each line and each word will appear here.", False),
  body="""<section>
<h2>How syllables are counted in English</h2>
<p>A syllable is one beat of a word, built around one vowel sound. What counts is the sound, not the spelling: <em class="ex">boat</em> has two vowel letters but one vowel sound, so it has one syllable. <em class="ex">Rhythm</em> has no <em class="ex">a, e, i, o</em> or <em class="ex">u</em> at all, and two syllables.</p>
<p>English spelling is not a reliable guide to pronunciation. So this counter first looks up each word in a pronunciation dictionary. It only falls back on spelling rules for words the dictionary does not know, and it tells you when it does.</p>
<h3>Counting by hand: the patterns to know</h3>
<div class="tableau"><table>
<thead><tr><th>Pattern</th><th>Rule</th><th>Examples</th></tr></thead>
<tbody>
<tr><td>One vowel sound</td><td>Each vowel sound is one syllable, however many letters spell it.</td><td><em class="ex">cat</em> (1), <em class="ex">wa-ter</em> (2), <em class="ex">through</em> (1)</td></tr>
<tr><td>Silent final <em class="ex">e</em></td><td>It is not pronounced, so it adds nothing.</td><td><em class="ex">make</em> (1), <em class="ex">time</em> (1), <em class="ex">or-ange</em> (2)</td></tr>
<tr><td>Consonant + <em class="ex">le</em></td><td>At the end of a word, it is a syllable of its own.</td><td><em class="ex">ta-ble</em> (2), <em class="ex">lit-tle</em> (2), <em class="ex">sim-ple</em> (2)</td></tr>
<tr><td>Ending <em class="ex">-ed</em></td><td>A syllable only after <em class="ex">t</em> or <em class="ex">d</em>.</td><td><em class="ex">want-ed</em> (2), <em class="ex">need-ed</em> (2), but <em class="ex">walked</em> (1), <em class="ex">played</em> (1)</td></tr>
<tr><td>Ending <em class="ex">-es</em></td><td>A syllable only after a hissing sound: <em class="ex">s, x, z, ch, sh</em>, soft <em class="ex">c</em> or <em class="ex">g</em>.</td><td><em class="ex">box-es</em> (2), <em class="ex">wish-es</em> (2), <em class="ex">pag-es</em> (2), but <em class="ex">makes</em> (1)</td></tr>
<tr><td>Two vowels, one sound</td><td>Vowel pairs and diphthongs glide together in one syllable.</td><td><em class="ex">rain</em>, <em class="ex">boat</em>, <em class="ex">cloud</em>, <em class="ex">coin</em> (1 each)</td></tr>
<tr><td>Two vowels, two sounds</td><td>Some pairs are said separately, above all <em class="ex">ia, io, eo</em> and <em class="ex">ua</em>.</td><td><em class="ex">li-on</em> (2), <em class="ex">qui-et</em> (2), <em class="ex">ra-di-o</em> (3), <em class="ex">vid-e-o</em> (3)</td></tr>
<tr><td>The letter <em class="ex">y</em></td><td>It is a vowel whenever it sounds like one.</td><td><em class="ex">cry</em> (1), <em class="ex">hap-py</em> (2), <em class="ex">rhythm</em> (2)</td></tr>
<tr><td>Prefixes <em class="ex">re-</em> and <em class="ex">pre-</em></td><td>Before a vowel, the prefix keeps its own syllable.</td><td><em class="ex">re-act</em> (2), <em class="ex">re-en-ter</em> (3), <em class="ex">pre-ex-ist</em> (3)</td></tr>
<tr><td>Endings <em class="ex">-sm</em> and <em class="ex">-thm</em></td><td>The final <em class="ex">m</em> makes a beat without a written vowel.</td><td><em class="ex">prism</em> (2), <em class="ex">algorithm</em> (4)</td></tr>
</tbody>
</table></div>
<p class="note">To check a word by ear, say it slowly with a hand under your chin. Your jaw drops once for each vowel sound, so once for each syllable.</p>
</section>
""" + TWO_COUNTS + """<section>
<h2>Where the counts come from</h2>
<p><strong>The dictionary.</strong> Counts come from the CMU Pronouncing Dictionary, an open dictionary of North American English pronunciation published by Carnegie Mellon University. The version used here covers 125,938 words, names and contractions. Each vowel sound in a word's pronunciation counts as one syllable.</p>
<p><strong>The estimates.</strong> Invented words, rare names and misspellings are not in the dictionary. Their count is estimated from the spelling with the rules above, and the word gets a dotted underline. Measured against the whole dictionary, these rules alone give the same count for about 94 words out of 100. An estimate is usually right, but it deserves a second look.</p>
<p><strong>Numbers.</strong> Numbers written in digits are read out in full: <em class="ex">21</em> is <em class="ex">twenty-one</em>, 3 syllables. <em class="ex">1999</em> is read as a plain number, <em class="ex">one thousand nine hundred ninety-nine</em>. If you mean <em class="ex">nineteen ninety-nine</em>, write it in words.</p>
<p><strong>Apostrophes and hyphens.</strong> Contractions are counted as they are said: <em class="ex">don't</em> has 1 syllable, <em class="ex">didn't</em> has 2, <em class="ex">o'clock</em> has 2. A hyphenated word is the sum of its parts: <em class="ex">well-known</em> has 2.</p>
</section>
<section>
<h2>What people use a syllable counter for</h2>
<p><strong>Poems.</strong> Haiku, sonnets and limericks all depend on the number of syllables in each line. For haiku, the <a href="/en/haiku-checker">haiku checker</a> tests the 5-7-5 pattern line by line.</p>
<p><strong>Songs.</strong> Two lines sung to the same melody need about the same number of syllables. The line-by-line detail lets you compare them at a glance.</p>
<p><strong>Reading and spelling lessons.</strong> Splitting words into beats is one of the first steps in learning to read, and a quick way to check homework.</p>
</section>
""",
  faq=[
   ("How do you count the syllables in a word?", "Count the vowel sounds you hear, not the vowel letters you see. <em class=\"ex\">Boat</em> has one vowel sound and one syllable. <em class=\"ex\">Banana</em> has three vowel sounds and three syllables. A silent <em class=\"ex\">e</em> at the end of a word does not count."),
   ("How many syllables are in “fire” and “hour”?", "Dictionaries give one syllable for each. Many speakers stretch them into two beats, <em class=\"ex\">fi-er</em> and <em class=\"ex\">ow-er</em>, and poets have long used both. The counter gives 1 by default and lets you switch to 2."),
   ("How many syllables are in “every”, “family” and “chocolate”?", "Two or three. The middle vowel is often dropped in everyday speech: <em class=\"ex\">ev-ry</em>, <em class=\"ex\">fam-ly</em>, <em class=\"ex\">choc-late</em>. Said carefully, they have three: <em class=\"ex\">ev-er-y</em>, <em class=\"ex\">fam-i-ly</em>, <em class=\"ex\">choc-o-late</em>."),
   ("Does a silent e count as a syllable?", "No. <em class=\"ex\">Make</em>, <em class=\"ex\">time</em> and <em class=\"ex\">hope</em> have one syllable. The exception is a consonant followed by <em class=\"ex\">le</em> at the end of a word, as in <em class=\"ex\">ta-ble</em>, where the ending is a syllable of its own."),
   ("How are numbers, symbols and abbreviations counted?", "Numbers in digits are read as words: <em class=\"ex\">100</em> is <em class=\"ex\">one hundred</em>, 3 syllables. The sign &amp; counts as <em class=\"ex\">and</em>, and % as <em class=\"ex\">percent</em>. Initials such as <em class=\"ex\">TV</em> or <em class=\"ex\">DVD</em> are read letter by letter."),
   ("How accurate is the syllable counter?", "Words found in the dictionary get the count of their recorded pronunciation. Words that are not found are estimated and marked with a dotted underline, so you know which ones to check. The dictionary describes American pronunciation: a few words have a different count in other accents."),
   ("Is the text I type stored?", "No. The counting is done in your browser. Your text is not sent anywhere."),
  ]),
 dict(path="/en/haiku-checker", file="en/haiku-checker.html", mode="haiku",
  title="Haiku Checker: Count the Syllables of Your Haiku (5-7-5)",
  desc="Write your three lines. The haiku checker counts the syllables of each line and turns it green at 5, 7 and 5. Words with two pronunciations can be switched with a tap. Free, no sign-up.",
  h1="Haiku Checker",
  intro="Write one line of your haiku per row. Each line turns green when it reaches its count: 5, 7, then 5 syllables.",
  tool=tool("Your haiku (three lines)", "First line, 5 syllables\nSecond line, 7 syllables\nThird line, 5 syllables", True, "The syllable count of each line will appear here.", True),
  body="""<section>
<h2>The rules of haiku in English</h2>
<p>In English, a traditional haiku is a poem of three unrhymed lines with 17 syllables in all.</p>
<div class="tableau"><table>
<thead><tr><th>Line</th><th>Syllables</th><th>Example</th></tr></thead>
<tbody>
<tr><td>First</td><td class="n">5</td><td><em class="ex">Morn-ing on the lake</em></td></tr>
<tr><td>Second</td><td class="n">7</td><td><em class="ex">a her-on lifts from the reeds</em></td></tr>
<tr><td>Third</td><td class="n">5</td><td><em class="ex">rip-ples reach the shore</em></td></tr>
</tbody>
</table></div>
<p>The count is only the frame. Three habits come from the Japanese tradition:</p>
<p><strong>One moment, in the present.</strong> A haiku shows something seen, heard or felt, in plain words and usually in the present tense. It does not explain it.</p>
<p><strong>A hint of the season.</strong> Classical haiku contain a season word, the <em class="ex">kigo</em>: snow, cherry blossom, cicadas, falling leaves.</p>
<p><strong>A cut.</strong> The poem sets two images side by side, with a pause between them. In Japanese a cutting word, the <em class="ex">kireji</em>, marks this pause. In English it is often a line break, a dash or a colon.</p>
<h3>Does a haiku have to be 5-7-5?</h3>
<p>The 5-7-5 pattern comes from Japanese, where a haiku has 17 sound units called <em class="ex">on</em>. These units are shorter than English syllables: 17 syllables of English say more than 17 <em class="ex">on</em> of Japanese. For that reason many poets who write haiku in English use fewer than 17 syllables and do not count strictly.</p>
<p>The 5-7-5 form is still the one taught at school and the one most readers expect. If you are writing for a class or a contest, check what is asked.</p>
<h3>When a line is one syllable off</h3>
<p><strong>Swap a word.</strong> A synonym often has a different length: <em class="ex">little</em> (2) and <em class="ex">small</em> (1), <em class="ex">start</em> (1) and <em class="ex">begin</em> (2).</p>
<p><strong>Add or drop a small word.</strong> Articles and conjunctions such as <em class="ex">the</em>, <em class="ex">a</em> or <em class="ex">and</em> are one syllable each. Haiku often leave them out.</p>
<p><strong>Use a contraction.</strong> <em class="ex">It is</em> has 2 syllables, <em class="ex">it's</em> has 1.</p>
<p><strong>Check the words with two counts.</strong> <em class="ex">Fire</em>, <em class="ex">hour</em>, <em class="ex">every</em> or <em class="ex">family</em> can be said with one syllable more or less. The checker shows both numbers next to the word and tells you when switching one makes the line fit.</p>
<h3>Haiku and senryu</h3>
<p>A senryu has the same three-line shape as a haiku. It is about people rather than nature, often with humor, and it needs no season word.</p>
</section>
""" + TWO_COUNTS + """<section>
<h2>How the checker counts</h2>
<p>Each word is looked up in a pronunciation dictionary of more than 125,000 English words, and every vowel sound counts as one syllable. A word the dictionary does not know, such as an invented name, is estimated from its spelling and marked with a dotted underline. Numbers in digits are read out: <em class="ex">3</em> is <em class="ex">three</em>. The <a href="/en">syllable counter</a> page explains the rules in detail.</p>
</section>
""",
  faq=[
   ("How many syllables are in a haiku?", "A traditional haiku in English has 17 syllables in three lines: 5 in the first, 7 in the second and 5 in the third."),
   ("Does a haiku have to follow 5-7-5?", "It is the form taught at school and the one most readers expect. Many poets who write haiku in English use fewer syllables, because Japanese sound units are shorter than English syllables."),
   ("Does a haiku have to rhyme?", "No. Haiku do not rhyme, and they usually have no title."),
   ("What should a haiku be about?", "Traditionally, a moment in nature tied to a season, shown through two images set side by side. A poem of the same shape about people and their habits is called a senryu."),
   ("What if I disagree with the count of a word?", "Read the line aloud. If the word shows two numbers, tap it to use the other pronunciation. If it has a dotted underline, it is not in the dictionary and its count is an estimate. For a poem, your own reading has the last word."),
   ("Is my haiku stored?", "No. The counting is done in your browser. Your text is not sent anywhere."),
  ]),
]

LEGAL = """<section>
<h2>1. Publisher</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, sole proprietor (France)<br>13 rue Boitant, 16700 Ruffec, France<br>SIREN: 131 256 091, RCS Angoulême<br>Phone: +33 6 87 91 02 14<br>Email: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Publication director: Maximilien BOIREAU</p>
<h2>2. Hosting</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, USA<br><a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Your data</h2>
<p>The text you type into the tools is processed in your browser only. It is not sent, not stored, and nobody reads it.</p>
<p>This site has no user accounts, no forms, no advertising and no audience measurement. It sets no cookies.</p>
<p>Like any hosting provider, Cloudflare records technical connection data (IP address, date, page requested) to run and protect the service.</p>
<p>Legal basis: legitimate interest (Article 6(1)(f) GDPR) in keeping the site secure and working. The controller is DIG16; Cloudflare acts as processor. DIG16 does not use this data to identify visitors or for advertising. Cloudflare, a US company, states that it relies on its EU-U.S. Data Privacy Framework certification for transfers and, failing that, on standard contractual clauses; how long it keeps its technical logs is set by Cloudflare under its <a href="https://www.cloudflare.com/privacypolicy/" rel="nofollow noopener">privacy policy</a>. You have the rights of access, rectification, erasure, restriction, portability and objection (Articles 15 to 21 GDPR).</p>
<p>For any question, or to exercise your rights (access, correction, deletion), write to <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>.</p>
<h2>4. Limits of the tools</h2>
<p>Syllable counts are computed automatically from a pronunciation dictionary and from spelling rules. They are given as a guide and may be wrong for some words.</p>
<h2>5. Dictionary data</h2>
<p>The syllable counts are derived from the CMU Pronouncing Dictionary (CMUdict), Copyright © 1993-2015 Carnegie Mellon University. All rights reserved. It is used and redistributed under its BSD-style licence: <a href="/en/LICENCE-CMUDICT.txt">read the licence and the list of changes</a>. Carnegie Mellon University does not endorse this site.</p>
</section>"""


def construire(BASE, css, favicon):
    engine = open(os.path.join(HERE, "syllables.js"), encoding="utf-8").read()
    interface = open(os.path.join(HERE, "interface_en.js"), encoding="utf-8").read()
    os.makedirs("site/en", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "dict.js"), "site/en/dict.js")
    shutil.copyfile(os.path.join(HERE, "LICENCE-CMUDICT.txt"), "site/en/LICENCE-CMUDICT.txt")
    # the address changes whenever the dictionary changes, so browsers never keep an outdated copy
    version = hashlib.sha256(open(os.path.join(HERE, "dict.js"), "rb").read()).hexdigest()[:10]
    dict_url = "/en/dict.js?v=" + version

    def page(p, body, ld, mode="", index=True):
        canon = BASE + p["path"]
        nav = '<nav class="outils" aria-label="Tools">' + "".join(
            f'<a href="{c}"' + (' aria-current="page"' if c == p["path"] else "") + f">{n}</a>" for c, n in NAV) + "</nav>"
        return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
{'' if index else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, p["path"])}
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
<style>{css}{CSS_EN}</style>
</head>
<body data-mode="{mode}" data-dict="{dict_url}">
<div class="page">
{langues.selecteur("en", p["path"])}
<header>
  <p class="sur">Free tool · no sign-up</p>
  <h1>{p["h1"]}</h1>
  <p class="chapo">{p["intro"]}</p>
</header>
{nav}
<main>
{body}
</main>
<footer>
  <p>Free tools to count syllables in English. The counting is done on your device. Site made by <a href="https://dig16.fr/">DIG16</a>.</p>
  <p><a href="/en">Syllable Counter</a> · <a href="/en/haiku-checker">Haiku Checker</a> · {langues.PIED_COMPTEURS["en"]}<a href="/en/legal">Legal notice and privacy</a> · <a href="/" hreflang="fr" lang="fr">Français</a> · <a href="/es" hreflang="es" lang="es">Español</a> · <a href="/it" hreflang="it" lang="it">Italiano</a></p>
</footer>
</div>
{ld}
</body>
</html>
"""
    urls = []
    for p in PAGES:
        questions = "<section>\n<h2>Frequently asked questions</h2>\n" + "".join(
            f"<details><summary>{q}</summary><p>{r}</p></details>\n" for q, r in p["faq"]) + "</section>\n"
        others = '<section>\n<h2>Other tool</h2>\n<div class="cartes">' + "".join(
            f'<a href="{c}"><strong>{t}</strong><span>{d}</span></a>' for c, (t, d) in CARDS.items() if c != p["path"]) + "</div>\n</section>\n"
        graph = [{"@type": "WebApplication", "name": p["h1"], "url": BASE + p["path"], "inLanguage": "en",
                  "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": p["desc"]},
                 {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": text_only(q),
                  "acceptedAnswer": {"@type": "Answer", "text": text_only(r)}} for q, r in p["faq"]]}]
        ld = ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
              + "</script>\n<script>\n" + engine + "\n</script>\n<script>" + interface + "</script>")
        with open("site/" + p["file"], "w", encoding="utf-8") as f:
            f.write(page(p, p["tool"] + "\n" + p["body"] + questions + others, ld, p["mode"]))
        urls.append(BASE + p["path"])
    pl = dict(path="/en/legal", title="Legal notice and privacy – Syllable Counter",
              desc="Legal notice, hosting and data protection for the Syllable Counter site.", h1="Legal notice and privacy",
              intro="Last updated: November 30, 2026.")
    with open("site/en/legal.html", "w", encoding="utf-8") as f:
        f.write(page(pl, LEGAL, "", index=False))
    return urls
