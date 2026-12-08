#!/usr/bin/env python3
"""
Ajoute le verrou « accès réservé » (acces.js) sur les pages réservées :
toutes les pages HTML des dossiers interactif/, methodes/, chasse-au-tresor/, blackout-lumen-city/ et mission-neovia/.
Les cours PDF restent en accès libre. Le script peut être relancé sans risque :
une page déjà protégée n'est pas modifiée.

Utilisation (depuis la racine du dépôt) :
    python3 outils/acces.py
"""
import glob, os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BALISE = '<script src="../acces.js" data-protege></script>'

n = 0
for dossier in ("interactif", "methodes", "chasse-au-tresor", "blackout-lumen-city", "mission-neovia"):
    for chemin in sorted(glob.glob(os.path.join(RACINE, dossier, "*.html"))):
        s = open(chemin, encoding="utf-8").read()
        if "acces.js" in s:
            continue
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
        open(chemin, "w", encoding="utf-8").write(s)
        n += 1
print(f"Verrou ajouté sur {n} page(s) réservée(s).")
