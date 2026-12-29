#!/usr/bin/env python3
"""Contrôle de la page de RÉSULTATS du test du pouce (29/12/2026), sans réseau : réponses du serveur simulées.

Leçon du 29/12 : la page n'était testée que vide ; en vrai, « Vos priorités » oubliait les croix rouges et pouvait
écrire « Bravo » à côté d'une croix rouge. Vérifie pour chaque cas : croix rouges en tête des priorités (3 au plus),
« Bravo » seulement sans croix rouge, espaces insécables, aucun débordement à 320 px.
Usage : python3 outils/test_pouce.py   (code de sortie 1 si un problème est trouvé)
"""
import functools, http.server, json, os, sys, threading
from playwright.sync_api import sync_playwright

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site-dig')
BON = {'joignable': True, 'adapte_telephone': True, 'numero_cliquable': True, 'duree_secondes': 0.4, 'https': True,
       'mentions_legales': True, 'immatriculation': 'valide', 'description': True, 'titre_principal': True,
       'html': '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Menuiserie</title><meta name="description" content="Menuiserie à Ruffec."></head><body><h1>Menuiserie</h1><a href="/mentions-legales">Mentions légales</a></body></html>'}
CAS = {'site-bon.fr': BON,
       'deux-rouges16.fr': {**BON, 'numero_cliquable': False, 'mentions_legales': False},
       'tout-rouge.fr': {**BON, 'adapte_telephone': False, 'numero_cliquable': False, 'duree_secondes': 4.2, 'https': False,
                         'mentions_legales': False, 'immatriculation': 'invalide'},
       'site-ferme.fr': {'joignable': False, 'statut': 500}}
LIRE = """()=>({rouges:[...document.querySelectorAll('#lignes .ko b')].map(e=>e.textContent),
 prio:[...document.querySelectorAll('.prio li b')].map(e=>e.textContent), texte:document.querySelector('#resultats').textContent,
 deborde:document.documentElement.scrollWidth-innerWidth})"""


class Muet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    serveur = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Muet, directory=SITE))
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    fautes = 0
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        for nom, rep in CAS.items():
            page = nav.new_page(viewport={'width': 320, 'height': 740})
            souci = []
            page.on('pageerror', lambda e: souci.append('erreur JavaScript : ' + str(e)[:80]))
            corps = json.dumps({'adresse': f'https://{nom}/', **rep})
            page.route('**/api/test-pouce*', lambda r: r.fulfill(body=corps, content_type='application/json'))
            page.goto(f'http://127.0.0.1:{serveur.server_port}/test-du-pouce/')
            page.fill('#url', nom)
            page.click('#go')
            page.wait_for_selector('#detail .note a' if rep['joignable'] else '#lignes .ko', timeout=15000)
            v = page.evaluate(LIRE)
            if rep['joignable'] and v['prio'][:len(v['rouges'][:3])] != v['rouges'][:3]:
                souci.append(f"croix rouges absentes des priorités : {v['rouges']} / {v['prio']}")
            if 'Bravo' in v['texte'] and v['rouges']:
                souci.append('« Bravo » affiché avec une croix rouge')
            if '« ' in v['texte'] or ' »' in v['texte']:
                souci.append('guillemet sans espace insécable')
            if v['deborde'] > 0:
                souci.append(f"débordement de {v['deborde']} px à 320 px")
            print('ALERTE' if souci else 'OK    ', 'test du pouce,', nom, ' ; '.join(souci))
            fautes += bool(souci)
            page.close()
        nav.close()
    serveur.shutdown()
    return 1 if fautes else 0


if __name__ == '__main__':
    sys.exit(main())
