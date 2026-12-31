#!/usr/bin/env python3
"""Bloque l'envoi au Drive d'un PDF, d'une image ou d'une archive sans `disableConversionToGoogleType: true`.

Sans cette option, le connecteur transforme le fichier en document texte vide (constaté le 29/12 puis le 31/12/2026).
Un texte (text/*) ou un document sans contenu passe toujours. En cas de doute sur l'entrée, le contrôle laisse passer.
"""
import json
import sys

try:
    e = json.load(sys.stdin).get("tool_input") or {}
except ValueError:
    sys.exit(0)
genre = str(e.get("contentMimeType") or e.get("mimeType") or "")
a_convertir = genre.startswith("text/") or genre.startswith("application/vnd.google-apps")
if (e.get("base64Content") or e.get("content")) and genre and not a_convertir and e.get("disableConversionToGoogleType") is not True:
    print(f"Envoi bloqué : « {genre} » deviendrait un document texte vide. Ajouter disableConversionToGoogleType: true, "
          "puis vérifier mimeType et fileSize dans la réponse (leçon du 29/12).", file=sys.stderr)
    sys.exit(2)
