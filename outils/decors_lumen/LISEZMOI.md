# Lumen City de nuit (escape game « Blackout sur Lumen City », 4e)

© 2026 Claude PETINIOT – Tous droits réservés

Les images de `blackout-lumen-city/img/nuit/` sont calculées avec Blender (module Python `bpy`, moteur Cycles)
à partir de ces scripts : la ville, les enseignes et les véhicules sont modélisés par le code, sans image ni modèle
de tiers. Les enseignes sont inventées (aucune marque).

Pour recalculer (Python avec `bpy`, `pillow`, `numpy`, `fonttools`, `brotli` ; environ une heure sur 4 cœurs) :

    python3 rendu.py --essai p1-off      # aperçu rapide dans sortie/tmp/
    python3 rendu.py accueil p1-off p1-on p2-off p2-on p3-off p3-on p4-off p4-on p5-off p5-on
    python3 rendu.py rame-on rame-off pales-on pales-off drone-on drone-off volant1-on volant2-on ronde-off
    python3 installer.py ../..           # copie dans le jeu et écrit js/decors.js

- `ville.py` : immeubles, rue, enseignes, lumière, caméra ; `reperes.py` : les 5 installations et les objets mobiles.
- `rendu.py` : choisit les secteurs alimentés ; `post.py` : ciel étoilé, lune, halos, étalonnage.
- L'animation est dans `blackout-lumen-city/js/scenes.js`, les styles `vl-*` dans `css/style.css`.
  Après un changement d'image, augmenter `V` dans `scenes.js` et les `?v=` qui chargent ce module.
