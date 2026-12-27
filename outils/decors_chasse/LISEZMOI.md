# Décors 3D de « La chasse au trésor des sciences » (6e)

© 2026 Claude PETINIOT – Tous droits réservés

Les images du jeu (`chasse-au-tresor/img/`) sont calculées avec Blender (module Python `bpy`, moteur Cycles),
à partir de ces scripts : tous les objets et personnages sont modélisés par le code, sans image ni modèle de tiers.

Pour recalculer (Python avec `bpy`, `pillow`, `numpy` ; quelques minutes par scène sur processeur) :

    python3 rendu.py --essai plage      # aperçu rapide dans tmp/
    python3 rendu.py plage              # calques définitifs dans img/
    python3 rendu.py --persos plage     # seulement les personnages (le décor n'est pas recalculé)
    python3 bateaux.py                  # les 8 voiliers de la régate (après un premier rendu)
    python3 installer.py                # copie dans le jeu et écrit js/decors.js (toutes les scènes doivent être calculées)

Scènes : porte, plage, jungle, volcan, grotte, crique, accueil, attente, victoire, fin.
L'animation (respiration, clignements, particules, relief à la souris) est dans `chasse-au-tresor/js/scenes.js`.
