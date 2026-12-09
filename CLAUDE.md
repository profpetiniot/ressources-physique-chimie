# Consignes pour travailler sur ce site

Site pédagogique de physique-chimie (collège), publié avec GitHub Pages.

## Copyright — OBLIGATOIRE pour tout nouveau document

Tous les documents du site portent la mention :

    © 2026 Claude PETINIOT – Tous droits réservés

- **PDF** : la mention figure en bas à droite de **chaque page**.
- **Pages HTML** : mention visible en pied de page + balises `<meta name="author">` et `<meta name="copyright">`.
- **Images SVG** : mention dans une balise `<metadata>`.

Après avoir ajouté ou remplacé un PDF, une page HTML ou une image SVG, lancer depuis la racine :

    python3 outils/copyright.py

Le script ne modifie pas un document déjà marqué : on peut le relancer sans risque.
Avant d'ajouter un PDF, vérifier que le bas à droite des pages est libre (la mention est placée à 9 pt du bord).

## Accès réservé — OBLIGATOIRE pour toute nouvelle page interactive

Seuls les cours PDF sont en accès libre. Toutes les pages de `interactif/`, `methodes/`, `chasse-au-tresor/`, `blackout-lumen-city/` et `mission-neovia/`
(méthodes, activités, quiz, exercices, animations, simulations, cartes mentales) sont
verrouillées par un code (géré par `acces.js`, qui ne contient que l'empreinte SHA-256 du code).

Après avoir ajouté une page dans `interactif/`, `methodes/`, `chasse-au-tresor/`, `blackout-lumen-city/` ou `mission-neovia/`, lancer :

    python3 outils/acces.py

Pour changer le code : calculer l'empreinte du nouveau code
(`python3 -c "import hashlib;print(hashlib.sha256(b'NOUVEAU').hexdigest())"`) et la mettre
dans `EMPREINTE` au début de `acces.js`. Ne jamais écrire le code en clair dans le dépôt.

## Organisation

- `ressources.js` : la liste des cartes (seul fichier à modifier pour ajouter un chapitre). Champ `partie` pour la 6e, la 4e et la 3e (liste des parties : constante `PARTIES` dans `script.js`).
- `classe-6e.html`, `classe-4e.html`, `classe-3e.html` : pages de niveau (cartes générées par `script.js`).
- `escape-games.html`, `simulations.html`, `animations.html` : pages « Pour aller plus loin » ouvertes depuis les trois cadres de l'accueil ; leurs colonnes 6ème / 4ème / 3ème sont générées par `script.js` à partir de `ressources.js` (liens `escape`, `simulation`, `animation`). Rien à modifier à la main.
- `pdf/` : les cours ; `interactif/` : cartes mentales, activités, quiz, exercices, animations, simulations.
- Nommage : `RÉFÉRENCE-type-sujet-classe.html` (voir `README.md`).
- Cache : après une modification de `ressources.js`, `script.js` ou `style.css`, augmenter le numéro `?v=` correspondant dans `index.html` et les pages `classe-*.html`.
- Icônes : en cas de changement d'icône, augmenter le numéro `?v=` dans toutes les pages (Safari garde les icônes en cache).

## Escape games

Les escape games apparaissent automatiquement dans la page `escape-games.html` (ouverte depuis le cadre « Escape game » de l'accueil, section `id="explorer"`) à partir des cartes de type `escape` intitulées « Escape Game de fin de séquence » (`ressources.js`) : partie Chimie en 6e, partie Électricité en 4e et en 3e. Les cartes `escape` ne comptent pas comme des chapitres. Ne jamais déposer un corrigé enseignant dans le dépôt (public).

- **« La chasse au trésor des sciences » (6e)** : dossier `chasse-au-tresor/`. Seul `chasse-au-tresor/js/config.js` se règle (mode `demo` ou `firebase`).
- **« Blackout sur Lumen City » (4e, électricité E1 à E4)** : dossier `blackout-lumen-city/`. Seul `blackout-lumen-city/js/config.js` se règle.
  Il utilise le même projet Firebase que la chasse au trésor, avec ses données sous la clé `blackout/`.
- **« Mission Néovia 2050 : objectif zéro carbone » (3e, chapitres En1, C1, C2, E1, E3 — pas E2, volontairement)** : dossier `mission-neovia/`. Seul `mission-neovia/js/config.js` se règle.
  Même projet Firebase, données sous la clé `neovia/`. Photos libres de droits fournies par l'enseignant dans `mission-neovia/img/`.
- Règles Firebase : `mission-neovia/database.rules.json` est le fichier **fusionné** (règles de la chasse au trésor et du blackout à l'identique + celles de Néovia). C'est lui qu'il faut publier dans Firebase ; ne plus republier `chasse-au-tresor/database.rules.json` ni `blackout-lumen-city/database.rules.json`, qui effaceraient les règles des autres jeux.
- Les jeux d'évasion ne figurent pas dans `sitemap.xml` (pages réservées).

## Référencement

- `index.html` porte la balise `google-site-verification` (Google Search Console) : ne pas la supprimer.
- `sitemap.xml` liste les pages en accès libre (accueil, pages de niveau, cours PDF). Après l'ajout d'un cours PDF ou d'une page de niveau, y ajouter son adresse.
