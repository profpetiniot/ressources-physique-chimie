# Ressources de physique-chimie

Site pédagogique : https://profpetiniot.github.io/ressources-physique-chimie/

## Copyright

Tous les documents portent la mention « © 2026 Claude PETINIOT – Tous droits réservés » (« © 2027 … » pour ceux ajoutés à partir du 1er janvier 2027) : en bas de chaque page des PDF, en pied de page des pages web, et dans les images SVG. Après avoir ajouté un document, lancer `python3 outils/copyright.py` depuis la racine du dépôt (le script ignore les documents déjà marqués).

## Accès réservé

Seul le quiz « Teste tes connaissances » de la page d'accueil est en accès libre. Tout le reste demande le mot de passe (bouton « Accès réservé » en haut à droite) : pages de niveau, pages « Pour aller plus loin », cours PDF, cartes mentales, activités, quiz, exercices, animations, simulations, méthodes et escape games.

Les cours PDF et les pages réservées sont stockés **chiffrés** (AES-256-GCM) avec `outils/chiffrement.py` : sans le mot de passe, leur contenu est illisible, même en parcourant le dépôt. Un cours s'ouvre avec `lire.html?f=NOM.pdf`, qui le déchiffre dans le navigateur ; les cartes des pages de niveau font ce lien automatiquement. Le mot de passe n'est écrit nulle part dans le dépôt. Voir `CLAUDE.md` pour la marche à suivre.

## Ajouter une ressource

1. Déposer les fichiers dans le dépôt : PDF dans `pdf/`, pages interactives dans `interactif/`, puis les chiffrer (`python3 outils/chiffrement.py chiffrer`, voir `CLAUDE.md`).
2. Ouvrir `ressources.js`, copier un bloc `{ ... },` existant, le coller avant le `];` final et modifier les textes.
3. Enregistrer (« Commit changes »), attendre 1 à 2 minutes, recharger le site avec Ctrl + F5.

Seul `ressources.js` est à modifier au quotidien. `index.html`, les pages de niveau et `script.js` n'ont pas à être touchés.

## Pages de niveau

Les cartes de ressources s'affichent sur `classe-6e.html`, `classe-4e.html` et `classe-3e.html`, selon le champ `niveau` de chaque ressource dans `ressources.js`. La page d'accueil propose les trois niveaux et indique automatiquement le nombre de chapitres de chacun. L'encadré « Simulations interactives » de l'accueil liste automatiquement toutes les ressources qui ont un lien `simulation`.

## Convention de nommage

Tous les fichiers d'un chapitre commencent par la référence du chapitre (A1, A2, E1…) et se terminent par la classe (-6e, -4e, -3e) :

- `pdf/E2-intensite-du-courant-4e.pdf` : le cours
- `interactif/E2-carte-mentale-intensite-du-courant-4e.html` : la carte mentale
- `interactif/E2-activite-intensite-du-courant-4e.html` : l'activité
- `interactif/E2-quiz-intensite-du-courant-4e.html` : le quiz
- `interactif/E2-animation-ampermetre-serie-4e.html` : l'animation

Format : `RÉFÉRENCE-type-sujet-classe.html`, avec type = `carte-mentale`, `activite`, `quiz`, `exercices`, `animation`, `simulation` ou `classification`. Les fichiers `quiz-engine.js` et `style-interactif.css` sont communs à toutes les pages et gardent leur nom.

## Grandes parties (6e, 4e et 3e)

La page de 6e est découpée en trois parties : Chimie, Mécanique et Électricité. La page de 4e est découpée en quatre parties : Électricité, Chimie, Mécanique et Signaux. Chaque carte de 4e indique sa partie avec le champ `partie` dans `ressources.js` (par exemple `partie: "Chimie",`). Une partie sans carte affiche « Bientôt disponible ». La liste et l'ordre des parties se règlent au début de `script.js` (constante `PARTIES`), ce qui permet aussi de découper un autre niveau plus tard.

La page de 3e est découpée en cinq parties : Énergie, Climat et effet de serre, Électricité, Chimie et Mécanique.

Dans une partie, les cartes se suivent de gauche à droite dans l'ordre de `ressources.js`. Pour qu'une carte commence une nouvelle ligne (premier chapitre d'une nouvelle série, comme C1 en 6e, placé sous B1), lui ajouter le champ `nouvelleLigne: true,`.

## Fiches méthodes

Les fiches de la section « Méthodes » de l'accueil sont dans `methodes/` (`methode-01-…html` à `methode-07-…html`). Elles utilisent `interactif/style-interactif.css` et `methodes/methodes.css`. Les liens sont écrits directement dans `index.html` (section `id="methodes"`).

## Escape games

Deux jeux d'évasion en équipe, liés depuis le menu « Escape games » du bandeau et depuis une carte « Escape Game de fin de séquence » (partie Chimie en 6e, partie Électricité en 4e ; cartes de type `"escape"` dans `ressources.js`, non comptées comme chapitres) :

- `chasse-au-tresor/` : « La chasse au trésor des sciences » (6e) ;
- `blackout-lumen-city/` : « Blackout sur Lumen City » (4e, électricité, chapitres E1 à E4).
- `mission-neovia/` : « Mission Néovia 2050 : objectif zéro carbone » (3e, chapitres En1, C1, C2, E1 et E3).

Chaque jeu se règle dans son seul fichier `js/config.js` (mode `demo` ou `firebase`). Les trois jeux partagent le même projet Firebase ; le blackout range ses données sous la clé `blackout/`, Néovia sous la clé `neovia/`. Le fichier de règles à publier dans Firebase est `mission-neovia/database.rules.json` (règles des trois jeux fusionnées). Les corrigés enseignants ne sont jamais déposés dans le dépôt.
