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

Seuls les cours PDF sont en accès libre. Toutes les pages de `interactif/`, `methodes/` et `chasse-au-tresor/`
(méthodes, activités, quiz, exercices, animations, simulations, cartes mentales) sont
verrouillées par un code (géré par `acces.js`, qui ne contient que l'empreinte SHA-256 du code).

Après avoir ajouté une page dans `interactif/`, `methodes/` ou `chasse-au-tresor/`, lancer :

    python3 outils/acces.py

Pour changer le code : calculer l'empreinte du nouveau code
(`python3 -c "import hashlib;print(hashlib.sha256(b'NOUVEAU').hexdigest())"`) et la mettre
dans `EMPREINTE` au début de `acces.js`. Ne jamais écrire le code en clair dans le dépôt.

## Organisation

- `ressources.js` : la liste des cartes (seul fichier à modifier pour ajouter un chapitre). Champ `partie` pour la 6e, la 4e et la 3e (liste des parties : constante `PARTIES` dans `script.js`).
- `classe-6e.html`, `classe-4e.html`, `classe-3e.html` : pages de niveau (cartes générées par `script.js`).
- `pdf/` : les cours ; `interactif/` : cartes mentales, activités, quiz, exercices, animations, simulations.
- Nommage : `RÉFÉRENCE-type-sujet-classe.html` (voir `README.md`).
- Cache : après une modification de `ressources.js`, `script.js` ou `style.css`, augmenter le numéro `?v=` correspondant dans `index.html` et les pages `classe-*.html`.
- Icônes : en cas de changement d'icône, augmenter le numéro `?v=` dans toutes les pages (Safari garde les icônes en cache).

## Escape game « La chasse au trésor » (6e)

- Dossier `chasse-au-tresor/`, lien dans l'encadré « Escape game » de l'accueil (`index.html`, section `id="explorer"`).
- Seul `chasse-au-tresor/js/config.js` se règle (mode `demo` ou `firebase`). Ne jamais déposer le corrigé enseignant dans le dépôt (public).

## Référencement

- `index.html` porte la balise `google-site-verification` (Google Search Console) : ne pas la supprimer.
- `sitemap.xml` liste les pages en accès libre (accueil, pages de niveau, cours PDF). Après l'ajout d'un cours PDF ou d'une page de niveau, y ajouter son adresse.
