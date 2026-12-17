#!/usr/bin/env python3
"""
Ajoute le verrou « accès réservé » (acces.js) et la balise « noindex » (les moteurs de recherche
n'indexent pas la page) sur les pages réservées : toutes les pages HTML des dossiers
interactif/, methodes/, chasse-au-tresor/, blackout-lumen-city/ et mission-neovia/.
Les cours PDF restent en accès libre. Le script peut être relancé sans risque :
une page déjà protégée n'est pas modifiée.

Utilisation (depuis la racine du dépôt) :
    python3 outils/acces.py
"""
import glob, os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BALISE = '<script src="../acces.js" data-protege></script>'
NOINDEX = '<meta name="robots" content="noindex, nofollow">'

n = m = 0
for dossier in ("interactif", "methodes", "chasse-au-tresor", "blackout-lumen-city", "mission-neovia"):
    for chemin in sorted(glob.glob(os.path.join(RACINE, dossier, "*.html"))):
        s = open(chemin, encoding="utf-8").read()
        avant = s
        if "acces.js" not in s:
            i = s.find("</head>")
            if i < 0:
                print("Pas de </head> :", chemin)
                continue
            # le plus tôt possible dans <head> : juste après la balise charset si elle existe
            j = s.lower().find('<meta charset="utf-8">')
            if j >= 0:
                j += len('<meta charset="utf-8">')
                s = s[:j] + "\n" + BALISE + s[j:]
            else:
                s = s[:i] + BALISE + "\n" + s[i:]
            n += 1
        if 'name="robots"' not in s:
            i = s.find("</head>")
            s = s[:i] + NOINDEX + "\n" + s[i:]
            m += 1
        if s != avant:
            open(chemin, "w", encoding="utf-8").write(s)
print(f"Verrou ajouté sur {n} page(s) réservée(s) ; balise noindex ajoutée sur {m} page(s).")
