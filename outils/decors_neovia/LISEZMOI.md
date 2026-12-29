# La vallée de Néovia (escape game « Mission Néovia 2050 », 3e)

© 2026 Claude PETINIOT – Tous droits réservés

Les images de `mission-neovia/img/neovia/` sont calculées avec Blender (module Python `bpy`, moteur Cycles) à partir de
ces scripts : relief, arbres, ville, maison, centrale, voitures, station climat et buanderie sont modélisés par le code,
le ciel et la fumée sont calculés (diffusion de la lumière dans l'air). Aucune image ni aucun modèle de tiers, aucune marque.

Toutes les scènes sont dans la même vallée, au même lever de Soleil (`AZ` dans `sites.py`, `SOLEIL_EL` dans `ciel.py`),
et développées avec la même « pellicule » (`developper` dans `base.py`) : c'est ce qui donne la même ambiance partout.
Chaque lieu existe en deux versions : `avant` (à convertir) et `apres` (converti).

Pour recalculer (Python avec `bpy`, `numpy`, `scipy`, `numba`, `OpenEXR`, `pillow`, `fonttools`, `brotli` ; plusieurs heures sur 4 cœurs) :

    python3 rendu.py --essai garage-apres     # aperçu en une minute environ dans sortie/
    python3 rendu.py accueil-avant accueil-apres carte-avant carte-apres maison-avant maison-apres …
    python3 rendu.py --dev garage-apres       # refaire seulement le développement (exposition, couleurs)
    python3 anime.py pales ; python3 anime.py panache
    python3 anime.py anemometre avant ; python3 anime.py anemometre apres
    python3 anime.py tambours avant ; python3 anime.py tambours apres
    python3 installer.py                      # images WebP du jeu et js/decors.js

- `ciel.py` : ciel, nuages, Soleil ; `nature.py` : relief, lac, arbres, herbes ; `ville.py` : ville, forêt, éoliennes.
- `sites.py` : les sites et leur caméra ; `voiture.py`, `interieur.py`, `matieres.py` : objets et matières ; `panache.py` : fumée.
- `post.py` : courbe de film, halos, grain. `installer.py` écrit aussi, pour chaque image, un fichier `…-m.webp` :
  six vignettes grises (proximité, végétation, lumières, ciel, eau, intérieur) qui servent à animer l'image.
- L'animation (WebGL, sans bibliothèque) est dans `mission-neovia/js/moteur.js`, la mise en scène dans `js/scenes.js` et `js/page-jeu.js`.
  Après un changement d'image, augmenter `VERSION` dans `installer.py`, le relancer, puis augmenter les `?v=` qui chargent `decors.js`.
