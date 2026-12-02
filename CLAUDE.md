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

## Organisation

- `ressources.js` : la liste des cartes (seul fichier à modifier pour ajouter un chapitre). Champ `partie` pour la 4e.
- `classe-6e.html`, `classe-4e.html`, `classe-3e.html` : pages de niveau (cartes générées par `script.js`).
- `pdf/` : les cours ; `interactif/` : cartes mentales, activités, quiz, exercices, animations, simulations.
- Nommage : `RÉFÉRENCE-type-sujet-classe.html` (voir `README.md`).
- Icônes : en cas de changement d'icône, augmenter le numéro `?v=` dans toutes les pages (Safari garde les icônes en cache).
