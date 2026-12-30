#!/usr/bin/env python3
"""Teste l'envoi du formulaire de contact AVEC la politique de sécurité (CSP) réelle du site (09/10/2026).

Usage : python3 outils/test_formulaire.py [dossier_du_site]
Ouvre index.html servi comme sur Cloudflare (en-tête CSP lu dans _headers), remplit le formulaire et l'envoie ;
la réponse de la fonction /api/contact est simulée (rien n'est enregistré). Code 0 si le message de réussite s'affiche, 1 sinon.
Pourquoi : un essai sur fichier local ignore _headers ; le 09/10, la CSP « connect-src 'self' » aurait bloqué
l'envoi vers formsubmit.co le jour de l'ouverture. Depuis le 05/11/2026, le formulaire écrit dans /api/contact
(functions/api/contact.js, base Cloudflare D1) : le test vérifie aussi qu'aucun envoi ne part vers un autre site.
"""

import os
import re
import sys

from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.normpath(os.path.join(ICI, "..", "site-dig"))
CHROME = "/opt/pw-browsers/chromium"


def main():
    csp = re.search(r"Content-Security-Policy: (.*)", open(os.path.join(SITE, "_headers"), encoding="utf-8").read()).group(1)
    html = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    if "disabled aria-disabled" in html:
        print("Formulaire encore fermé (site pas ouvert) : rien à tester.")
        return 0
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=CHROME)
        pg = nav.new_page(viewport={"width": 390, "height": 844})
        refus = []
        pg.on("console", lambda m: refus.append(m.text) if "Content Security Policy" in m.text else None)
        pg.route("https://dig16.fr/", lambda r: r.fulfill(status=200, body=html, headers={
            "content-type": "text/html; charset=utf-8", "content-security-policy": csp}))
        envois = []
        pg.on("request", lambda r: envois.append(r.url) if r.method == "POST" else None)
        pg.route("https://dig16.fr/api/contact", lambda r: r.fulfill(status=200, body='{"success":"true"}', headers={
            "content-type": "application/json"}))
        pg.goto("https://dig16.fr/", wait_until="domcontentloaded")
        for nom, valeur in [("nom", "TEST DIG16"), ("entreprise", "Test"), ("commune", "Test"), ("contact", "0600000000")]:
            pg.fill(f"#form [name={nom}]", valeur)
        # au pouce, on descend jusqu'à voir le bouton : il est alors en bas de l'écran
        pg.evaluate("()=>{const b=document.querySelector('#form button[type=submit]');b.scrollIntoView({block:'end',behavior:'instant'});b.click()}")
        pg.wait_for_timeout(2000)
        # 30/12/2026 : la confirmation doit être VUE. Le texte « Merci » existait, mais 9 px au-dessus du bas de l'écran du téléphone.
        cible = "#recu-titre" if pg.locator("#recu-titre").count() else "#msg"
        msg = pg.locator(cible).text_content() or ""
        vu = pg.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return r.height>0&&r.top>=0&&r.bottom<=innerHeight}", cible)
        nav.close()
    ailleurs = [u for u in envois if not u.startswith("https://dig16.fr/api/contact")]
    ok = msg.startswith(("Merci", "Votre demande est bien arrivée")) and vu and not ailleurs
    print("Formulaire :", "OK" if ok else "ALERTE", "|", msg, "| visible à l'écran :", vu, "|", refus[0][:120] if refus else "aucun refus CSP",
          "| envoi ailleurs : " + ", ".join(ailleurs) if ailleurs else "")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
