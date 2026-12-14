#!/usr/bin/env python3
"""Builds the site into site/:  python3 build.py https://www.example.com ["Site Name"]
Stops with an error if a title is over 70 characters, a description over 160, or one is used twice."""
import sys, os, re, json, shutil, hashlib, datetime
from html import escape
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from textes import TOOLS, FAMILIES, SRC

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://www.example.com").rstrip("/")
NAME = sys.argv[2] if len(sys.argv) > 2 else "Material Calculators"
OUT = os.path.join(HERE, "site")
TODAY = datetime.date.today()


def read(name):
    return open(os.path.join(HERE, name), encoding="utf-8").read()


CSS = read("style.css")
APP = "\n".join(read(n) for n in ("calc.js", "tools.js", "ui.js"))
APP_V = hashlib.sha256(APP.encode()).hexdigest()[:10]
slug = lambda tid: "/" + tid + "-calculator"

ICONS = {
    "concrete": '<path d="M3 20h18M5 20V10l7-5 7 5v10M9 20v-6h6v6"/>',
    "measure": '<path d="M3 17l14-14 4 4L7 21H3v-4zM7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "yard": '<path d="M12 21V11M12 11c0-4 3-7 8-7 0 5-3 8-8 7zM12 13c0-3-2-6-7-6 0 4 2 7 7 6M4 21h16"/>',
    "outdoor": '<path d="M2 12l10-8 10 8M5 10v10h14V10M10 20v-5h4v5"/>',
    "interior": '<path d="M4 4h12v5H4zM16 6h3v6h-8v3M10 15h2v6h-2z"/>',
    "all": '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>',
}


# One icon per calculator (24×24, stroke), shown on cards and next to each page title.
TOOL_ICONS = {
    "concrete": '<path d="M6 4h12l2 16H4zM8.5 9h7M9 13h6"/>',
    "concrete-block": '<path d="M3 6h18v12H3zM7 9.5h4v5H7zM13 9.5h4v5h-4z"/>',
    "brick": '<path d="M3 5h18v14H3zM3 9.7h18M3 14.3h18M9 5v4.7M15 9.7v4.6M9 14.3V19"/>',
    "square-footage": '<path d="M4 20V4h5v11h11v5zM4 8h2M4 12h2M12 18v2M16 18v2"/>',
    "cubic-yard": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
    "gravel": '<path d="M4 17.5a3.5 2.5 0 1 0 7 0a3.5 2.5 0 1 0-7 0M13 16.5a4 3 0 1 0 8 0a4 3 0 1 0-8 0M8 9.5a3.5 2.5 0 1 0 7 0a3.5 2.5 0 1 0-7 0"/>',
    "mulch": '<path d="M5 19c0-8 6-14 15-14 0 9-6 15-14 15zM5 19l8-8"/>',
    "topsoil": '<path d="M3 20h18M12 20v-7M12 13c-3 0-5-2-5-5 3 0 5 2 5 5zM12 13c0-3 2-5 5-5 0 3-2 5-5 5z"/>',
    "paver": '<path d="M3 4h8v7H3zM13 4h8v7h-8zM3 13h5v7H3zM10 13h11v7H10z"/>',
    "roofing": '<path d="M2 13l10-9 10 9M5.5 10v10h13V10M6 15l6-5 6 5"/>',
    "fence": '<path d="M5 21V6l2-3 2 3v15M15 21V6l2-3 2 3v15M3 10h18M3 16h18"/>',
    "deck": '<path d="M3 6h18M3 10h18M3 14h18M3 18h18M6 18v3M18 18v3"/>',
    "paint": '<path d="M4 4h13v5H4zM17 6.5h3v6h-8v2.5M11 15h2v6h-2z"/>',
    "drywall": '<path d="M5 3h14v18H5zM8.5 6.5h.01M15.5 6.5h.01M8.5 12h.01M15.5 12h.01M8.5 17.5h.01M15.5 17.5h.01"/>',
    "tile": '<path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/>',
    "insulation": '<path d="M3 11l9-7 9 7M6 9.5V20h12V9.5M9 14c1-1 2 1 3 0s2 1 3 0M9 17c1-1 2 1 3 0s2 1 3 0"/>',
}
CHECK = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'


def fam_key(tid):
    return next(k for k, _, ids in FAMILIES if tid in ids)


def ticon(tid, size=22):
    return ('<span class="ic f-%s"><svg aria-hidden="true" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg></span>' % (fam_key(tid), size, size, TOOL_ICONS[tid]))


def card(tid):
    return ('<a class="card" href="%s">%s<span class="ct"><strong>%s calculator</strong><span>%s</span></span>'
            '<svg class="go" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M9 6l6 6-6 6"/></svg></a>'
            % (slug(tid), ticon(tid), escape(TOOLS[tid]["menu"]), escape(TOOLS[tid]["card"])))


def icon(key, size=20):
    return ('<svg aria-hidden="true" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (size, size, ICONS[key]))


LOGO = ('<svg aria-hidden="true" width="30" height="30" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#c2410c"/>'
        '<path d="M7 22h18M9 22V12l7-5 7 5v10" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/>'
        '<path d="M13 22v-5h6v5" fill="none" stroke="#fff" stroke-width="2.4"/></svg>')
FAVICON = ('<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 32\'%3E%3Crect width=\'32\' height=\'32\' rx=\'8\' fill=\'%23c2410c\'/%3E'
           '%3Cpath d=\'M7 22h18M9 22V12l7-5 7 5v10M13 22v-5h6v5\' fill=\'none\' stroke=\'white\' stroke-width=\'2.4\' stroke-linejoin=\'round\'/%3E%3C/svg%3E">')

DISCLAIMER = ("<strong>An estimate, not a guarantee.</strong> These numbers help you plan and shop. Products, site conditions and installation methods vary, "
              "so confirm quantities with your supplier or a contractor before you order. This calculator gives no structural or safety advice: "
              "loads, reinforcement, footings, slab thickness and framing are set by your local building code and, where needed, a licensed professional.")


def all_tools():
    return [t for _, _, ids in FAMILIES for t in ids]


def menu(current):
    fams = FAMILIES
    fam_of = next((f for f in fams if current in f[2]), None)
    panel = "".join('<div><p>%s</p><ul>%s</ul></div>' % (escape(title), "".join(
        '<li><a href="%s"%s>%s</a></li>' % (slug(t), ' aria-current="page"' if t == current else "", escape(TOOLS[t]["menu"])) for t in ids))
        for _, title, ids in fams)
    chev = '<svg class="chev" aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M6 9l6 6 6-6"/></svg>'
    chips = ""
    if fam_of:
        chips = '<p class="chips">%s</p>' % "".join('<a href="%s"%s>%s</a>' % (slug(t), ' aria-current="page"' if t == current else "", escape(TOOLS[t]["menu"])) for t in fam_of[2])
    return ('<nav class="menu" aria-label="All calculators"><details><summary>%s<span>All tools</span><span class="nb">%d</span>%s</summary>'
            '<div class="panel">%s</div></details>%s</nav>' % (icon("all", 18), len(all_tools()), chev, panel, chips))


def footer():
    links = "".join('<li><a href="%s">%s</a></li>' % (slug(t), escape(TOOLS[t]["menu"]) + " calculator") for t in all_tools())
    return f"""<footer>
<ul class="flinks">{links}</ul>
<p>Free calculators for home and DIY projects. Results are estimates: check them with your supplier. Everything is calculated in your browser.</p>
<p><a href="/">{escape(NAME)}</a> · <a href="/legal">Legal notice and privacy</a> · Published by <a href="https://dig16.fr/" rel="noopener">DIG16</a></p>
</footer>"""


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts = []

    def handle_data(self, d):
        self.parts.append(d)


def text_only(h):
    p = _Text(); p.feed(h); p.close()
    return "".join(p.parts)


def layout(path, title, desc, h1, chapo, body, ld, crumbs=True, index=True, current=None, hero_extra="", hero_class=""):
    canon = BASE + path
    crumb = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> %s</nav>' % escape(h1)) if crumbs else ""
    head = ('<div class="hrow">%s<h1>%s</h1></div>' % (ticon(current, 26), escape(h1))) if current else "<h1>%s</h1>" % escape(h1)
    lds = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False).replace("</", "<\\/") for x in ld)
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{'' if index else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="{escape(NAME)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Home material calculators: concrete, roofing, gravel, paint, tile and more">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5f3ee" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121417" media="(prefers-color-scheme: dark)">
{FAVICON}
<style>{CSS}</style>
{lds}</head>
<body>
<div class="page">
<div class="top"><a class="brand" href="/">{LOGO}<span>{escape(NAME)}</span></a></div>
<header class="hero{hero_class}">
{crumb}
{head}
<p class="chapo">{chapo}</p>
{hero_extra}</header>
{menu(current)}
<main>
{body}
</main>
{footer()}
</div>
</body>
</html>
"""


def tool_block(tid):
    return f"""<section class="calc" id="calc" data-tool="{tid}" aria-label="Calculator">
<div class="units" role="group" aria-label="Units"><button type="button" data-units="us" aria-pressed="true">US units</button><button type="button" data-units="metric" aria-pressed="false">Metric</button></div>
<form class="fields" id="fields" onsubmit="return false"><noscript><p>This calculator needs JavaScript. The formulas and a worked example are explained below.</p></noscript></form>
<div class="result" id="result" aria-live="polite"></div>
<p class="disclaimer">Estimate only: check quantities with your supplier before you buy.</p>
</section>
<script src="/app.js?v={APP_V}" defer></script>"""


def buy_block(tid):
    return f"""<section class="buy" aria-labelledby="buy-h">
<h2 id="buy-h">What to buy</h2>
<p>Your result above, turned into the products you'll find at a home center or supplier, rounded up to whole bags, boxes or pieces. It updates as you change the numbers.</p>
<!-- Shop links: none for now. To add a link for a line later, fill the SHOP map at the top of ui.js
     (keys come from buy("...") in tools.js) and add a disclosure sentence here. -->
<ul class="buylist" id="buy"><li><span class="q tick" aria-hidden="true">✓</span><span class="t"><strong>Turn on JavaScript to see the shopping list for your numbers.</strong></span></li></ul>
<p class="small">Neutral list: no brand is recommended and no link is paid. Pack sizes and yields vary between products, so check the label before you buy.</p>
</section>
"""


def sources_table(rows):
    out = ['<section>\n<h2>Assumptions and sources</h2>\n<p>Every number the calculator assumes is listed here, with where it comes from. '
           'Where a value varies from product to product, you can change it in the calculator.</p>\n<div class="tablewrap"><table class="src">'
           '<thead><tr><th>Assumption</th><th>Value used</th><th>Source and notes</th></tr></thead><tbody>']
    for name, value, key, note in rows:
        src = '<a href="%s" rel="noopener">%s</a>' % (escape(SRC[key][1]), escape(SRC[key][0])) if key else "No published source"
        out.append("<tr><td>%s</td><td>%s</td><td>%s%s</td></tr>" % (escape(name), escape(value), src, (". " + escape(note)) if note else ""))
    out.append("</tbody></table></div>\n</section>\n")
    return "".join(out)


def faq_html(items):
    return '<section class="faq">\n<h2>Frequently asked questions</h2>\n' + "".join(
        "<details><summary>%s</summary><p>%s</p></details>\n" % (escape(q), a) for q, a in items) + "</section>\n"


def related(tid):
    fam = next(f for f in FAMILIES if tid in f[2])
    others = [t for t in fam[2] if t != tid]
    extra = [t for t in ("concrete", "square-footage", "roofing", "gravel", "paint", "tile") if t != tid and t not in others]
    pick = (others + extra)[:6]
    return ('<section>\n<h2>Related calculators</h2>\n<div class="cards">' + "".join(card(t) for t in pick) + "</div>\n</section>\n")


def warn_box():
    return '<aside class="warn"><h2>Before you buy</h2><p>%s</p></aside>\n' % DISCLAIMER


errors = []


def check_meta(path, title, desc, seen_t, seen_d):
    if len(title) > 70: errors.append("title over 70 characters (%d) on %s: %s" % (len(title), path, title))
    if len(desc) > 160: errors.append("description over 160 characters (%d) on %s" % (len(desc), path))
    if len(desc) < 70: errors.append("description too short on %s" % path)
    if title in seen_t: errors.append("duplicate title: " + title)
    if desc in seen_d: errors.append("duplicate description on " + path)
    seen_t.add(title); seen_d.add(desc)


LEGAL = f"""<section>
<h2>1. Publisher</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, sole proprietorship (entrepreneur individuel)<br>13 rue Boitant, 16700 Ruffec, France<br>SIREN: 131 256 091, RCS Angoulême<br>Phone: +33 6 87 91 02 14<br>Email: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Publication director: Maximilien BOIREAU</p>
<h2>2. Hosting</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, USA<br><a href="https://www.cloudflare.com" rel="nofollow noopener">cloudflare.com</a></p>
<h2>3. Your data</h2>
<p>The numbers you enter in the calculators are processed in your browser only. They are not sent, not stored on our side, and nobody reads them. The only thing the site may remember, on your own device, is whether you chose US or metric units.</p>
<p>This site has no user accounts, no forms, no advertising and no cookies. A cookie-free audience measurement (Cloudflare Web Analytics) counts visits and page load times; according to Cloudflare, it does not track people across sites or identify them by fingerprinting. It sets no cookies.</p>
<p>Like any hosting provider, Cloudflare records technical connection data (IP address, date, page requested) to run and protect the service.</p>
<p>Legal basis: legitimate interest (Article 6(1)(f) GDPR) in keeping the site secure and working and in knowing how much it is used. The controller is DIG16; Cloudflare acts as processor. DIG16 does not use this data to identify visitors or for advertising. Cloudflare, a US company, states that it relies on its EU-U.S. Data Privacy Framework certification for transfers and, failing that, on standard contractual clauses; how long it keeps its technical logs is set by Cloudflare under its <a href="https://www.cloudflare.com/privacypolicy/" rel="nofollow noopener">privacy policy</a>. You have the rights of access, rectification, erasure, restriction, portability and objection (Articles 15 to 21 GDPR).</p>
<p>For any question, or to exercise your rights, write to <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. You can also lodge a complaint with the French data protection authority, the CNIL (<a href="https://www.cnil.fr" rel="nofollow noopener">www.cnil.fr</a>), or with the authority of the country where you live.</p>
<h2>4. Limits of the calculators</h2>
<p>The calculators give estimates for planning and shopping. They rely on the assumptions and sources listed on each page, which vary between products and sites. Always confirm quantities with your supplier, and follow the product's instructions. Nothing on this site is structural, engineering or safety advice: loads, reinforcement, footings, framing and code requirements must be checked with your local building department and, where needed, a licensed professional. DIG16 is not liable for decisions made from these estimates.</p>
<h2>5. Brands and sources</h2>
<p>Product and brand names (for example QUIKRETE, GAF, Trex, ENERGY STAR, Floor &amp; Decor, Sherwin-Williams) are mentioned only to cite the public documents our assumptions come from. This site is independent and is not affiliated with, sponsored or endorsed by any of these companies or agencies.</p>
<h2>6. Intellectual property</h2>
<p>The text and code of this site belong to DIG16.</p>
</section>"""


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    seen_t, seen_d, urls = set(), set(), []
    org = {"@type": "Organization", "name": "DIG16", "url": "https://dig16.fr/"}
    # tool pages
    for tid in all_tools():
        t = TOOLS[tid]
        path = slug(tid)
        check_meta(path, t["title"], t["desc"], seen_t, seen_d)
        body = tool_block(tid) + "\n" + buy_block(tid) + t["body"] + sources_table(t["assumptions"]) + warn_box() + faq_html(t["faq"]) + related(tid)
        ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": t["h1"], "url": BASE + path, "description": t["desc"],
               "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "en-US", "isAccessibleForFree": True,
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": org},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                  {"@type": "ListItem", "position": 2, "name": t["h1"], "item": BASE + path}]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": text_only(q), "acceptedAnswer": {"@type": "Answer", "text": text_only(a)}} for q, a in t["faq"]]}]
        html = layout(path, t["title"], t["desc"], t["h1"], escape(t["chapo"]), body, ld, current=tid)
        open(os.path.join(OUT, tid + "-calculator.html"), "w", encoding="utf-8").write(html)
        urls.append(BASE + path)
    # home
    fams = "".join('<section class="fam" id="%s"><h2><span class="ic f-%s">%s</span>%s</h2><div class="cards">%s</div></section>\n' % (
        key, key, icon(key, 22), escape(title), "".join(card(t) for t in ids)) for key, title, ids in FAMILIES)
    home_faq = [
        ("Are these calculators free?", "Yes. There's no sign-up and no advertising, and everything is calculated in your browser."),
        ("Where do the numbers come from?", "Each calculator lists its assumptions, such as the yield of a bag of concrete or the weight of a cubic yard of gravel, with a link to the manufacturer data sheet or official guide it comes from. When a value varies between products, you can change it."),
        ("Can I use metric units?", "Yes. Every calculator has a US units / Metric switch. The math is the same, and results are shown in both systems."),
        ("Can I rely on the results to build?", "Use them to plan and shop, then confirm with your supplier. The calculators don't give structural or safety advice: footings, reinforcement, framing and code questions belong to your building department or a licensed professional."),
    ]
    home_body = (fams + '<section>\n<h2>How these calculators work</h2>\n<p>Each tool does the math a contractor would do on the back of an envelope: area, volume, pieces per square foot, then a sensible extra for waste. '
                 'Every page shows the formula, a worked example and the source of each assumption, and you can open "Show the math" to see how your own result was calculated.</p>\n'
                 '<p>Quantities are what you buy, not what things cost. If you want a cost, type in the unit price you were quoted and the calculator multiplies it out.</p>\n</section>\n'
                 + warn_box() + faq_html(home_faq))
    title = "Free Material Calculators: Concrete, Mulch, Paint, Gravel & More"
    desc = "Free home and DIY calculators: bags of concrete, yards of mulch or gravel, gallons of paint, tiles, shingles, pavers and more, with the math shown."
    check_meta("/", title, desc, seen_t, seen_d)
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": BASE + "/", "inLanguage": "en-US", "publisher": org},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in home_faq]}]
    popular = ("concrete", "mulch", "paint", "gravel", "roofing", "square-footage")
    tick = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % CHECK
    hero_extra = ('<p class="quick"><span>Popular:</span>' + "".join('<a href="%s">%s</a>' % (slug(t), escape(TOOLS[t]["menu"])) for t in popular) + '</p>\n'
                  '<ul class="trust">' + "".join("<li>%s%s</li>" % (tick, x) for x in (
                      "Free, no sign-up", "Formula and sources on every page", "US units or metric", "No ads, no cookies")) + "</ul>\n")
    ld.append({"@context": "https://schema.org", "@type": "ItemList", "name": "Home material calculators", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "name": TOOLS[t]["h1"], "url": BASE + slug(t)} for k, t in enumerate(all_tools())]})
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(layout(
        "/", title, desc, "Home Material Calculators",
        "How much concrete, gravel, mulch, paint or tile do you need? Pick a calculator, enter your measurements, and get the quantity to buy, with the math shown.",
        home_body, ld, crumbs=False, hero_extra=hero_extra, hero_class=" home"))
    urls.insert(0, BASE + "/")
    # legal page
    lt, ld_ = f"Legal Notice and Privacy | {NAME}", "Legal notice, hosting, privacy and data protection for this free home material calculator site, published by DIG16 (France)."
    if len(lt) > 70: lt = "Legal Notice and Privacy"
    check_meta("/legal", lt, ld_, seen_t, seen_d)
    open(os.path.join(OUT, "legal.html"), "w", encoding="utf-8").write(layout(
        "/legal", lt, ld_, "Legal Notice and Privacy", "Last updated: " + TODAY.strftime("%B %-d, %Y") + ".", LEGAL, [], index=False))
    # 404
    nf = layout("/404", "Page not found", "This page does not exist or has moved. Find all the free home material calculators on the home page of the site.",
                "Page not found", "This page doesn't exist or has moved.",
                '<section><p><a href="/">See all the calculators</a></p></section>', [], crumbs=False, index=False)
    nf = nf.replace('<link rel="canonical" href="%s/404">\n' % BASE, "")
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(nf)
    # assets
    open(os.path.join(OUT, "app.js"), "w", encoding="utf-8").write(APP)
    shutil.copyfile(os.path.join(HERE, "assets", "og.jpg"), os.path.join(OUT, "og.jpg"))
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /cdn-cgi/\n\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY.isoformat()}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "_headers"), "w").write(
        "/*\n  X-Content-Type-Options: nosniff\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n"
        "  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"
        "\nhttps://:project.pages.dev/*\n  X-Robots-Tag: noindex\n"
        "\n/app.js\n  Cache-Control: public, max-age=31536000, immutable\n"
        "\n/og.jpg\n  Cache-Control: public, max-age=604800\n")
    # checks on the output
    files = [f for f in os.listdir(OUT) if f.endswith(".html")]
    pages = {"/" if f == "index.html" else "/" + f[:-5] for f in files}
    for f in files:
        h = open(os.path.join(OUT, f), encoding="utf-8").read()
        if h.count("<h1") != 1: errors.append("not exactly one h1 in " + f)
        for href in re.findall(r'href="(/[^"#?]*)', h):
            if href not in pages and not href.startswith("/app.js"):
                errors.append("broken link %s in %s" % (href, f))
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            json.loads(m)
    if errors:
        print("BUILD FAILED:\n  " + "\n  ".join(errors))
        sys.exit(1)
    print("site built for %s (%s): %d pages, %d in the sitemap" % (BASE, NAME, len(files), len(urls)))


if __name__ == "__main__":
    build()
    # Clé IndexNow (OpenSEO) : le fichier doit rester à la racine du site après chaque construction.
    import os as _os
    open(_os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site'), "711a1db3714843e3b50cb6418f38c801.txt"), "w").write("711a1db3714843e3b50cb6418f38c801")
