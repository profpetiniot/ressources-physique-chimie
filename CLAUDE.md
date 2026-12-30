# Consignes pour travailler sur ce site

Site pédagogique de physique-chimie (collège), publié avec GitHub Pages.

## Copyright — OBLIGATOIRE pour tout nouveau document

Tous les documents du site portent la mention :

    © 2026 Claude PETINIOT – Tous droits réservés      (documents marqués jusqu'au 31 décembre 2026)
    © 2027 Claude PETINIOT – Tous droits réservés      (tout copyright ajouté à partir du 1er janvier 2027)

Les documents déjà marqués 2026 gardent leur date. `outils/copyright.py` choisit l'année d'après la date du jour
(`mention_du`) et `outils/chiffrement.py` conserve l'année du document qu'il rechiffre. Pour une mention écrite à la main
(script de dessin, JS, page HTML), vérifier la date du jour. Un PDF fourni avec sa propre mention n'est pas retouché : vérifier son année.

- **PDF** : la mention figure en bas à droite de **chaque page**.
- **Pages HTML** : mention visible en pied de page + balises `<meta name="author">` et `<meta name="copyright">`.
- **Images SVG** : mention dans une balise `<metadata>`.

Après avoir ajouté ou remplacé un PDF, une page HTML ou une image SVG, lancer depuis la racine :

    python3 outils/copyright.py

Le script ne modifie pas un document déjà marqué : on peut le relancer sans risque.
Avant d'ajouter un PDF, vérifier que le bas à droite des pages est libre (la mention est placée à 9 pt du bord).
Ensuite, alléger le PDF (photos réduites à ~170 ppp, texte intact) : `python3 outils/alleger_pdf.py pdf/FICHIER.pdf`, puis le chiffrer (voir ci-dessous).

## Accès réservé — tout est CHIFFRÉ ou verrouillé (OBLIGATOIRE)

Seul le quiz « Teste tes connaissances » de l'accueil (section `id="quiz"`) est en accès libre, avec l'accueil lui-même et les mentions légales.
Les cours PDF (`pdf/*.pdf`), toutes les pages de `interactif/`, `methodes/`, `chasse-au-tresor/`,
`blackout-lumen-city/` et `mission-neovia/`, ainsi que les énoncés des escape games (`*/js/enigmes.js`),
sont stockés **chiffrés** (AES-256-GCM, clé dérivée du mot de passe par PBKDF2-SHA256, 600 000 itérations)
avec `outils/chiffrement.py`. Le navigateur les déchiffre avec le mot de passe (`acces.js`, `acces-module.js`).
Ces pages portent aussi `<meta name="robots" content="noindex, nofollow">`.
Les pages de niveau (`classe-*.html`) et « Pour aller plus loin » (`escape-games.html`, `simulations.html`, `animations.html`)
chargent `acces.js` dans le `<head>` avec `data-protege` : écran du mot de passe tant que l'accès est fermé (leur contenu vient de `ressources.js`, qui reste lisible : titres et descriptions des chapitres seulement).

- **Ne jamais écrire le mot de passe dans le dépôt** (ni dans un fichier, ni dans un commit, ni dans un message de commit).
  Le script le demande au clavier ou le lit dans la variable d'environnement `MOT_DE_PASSE_SITE` : le demander à l'enseignant.
- **Ne jamais publier une page réservée ni un cours PDF en clair.** Avant chaque commit : `python3 outils/chiffrement.py etat` doit indiquer 0 fichier en clair.
- **Cours PDF** : un PDF chiffré garde son nom (`pdf/X.pdf`) mais n'est plus un PDF lisible. Le site l'ouvre avec `lire.html?f=X.pdf`
  (les cartes de `ressources.js` gardent `pdf: "pdf/X.pdf"` : `script.js` fait le lien vers `lire.html`).
  `lire.html` dessine les pages avec **PDF.js** (`vendor/pdfjs/`, Mozilla, licence Apache 2.0, hébergé dans le dépôt : ne jamais le charger depuis un CDN), et non avec la visionneuse PDF du navigateur, qui refuse souvent d'afficher le cours (téléphones, tablettes, Chrome réglé pour télécharger les PDF).
  Ajouter ou remplacer un cours : déposer le PDF en clair, `python3 outils/copyright.py`, `python3 outils/alleger_pdf.py pdf/X.pdf`,
  puis `python3 outils/chiffrement.py chiffrer`. Modifier un cours existant : `python3 outils/chiffrement.py ouvrir pdf/X.pdf` d'abord.
- Modifier une page réservée : `python3 outils/chiffrement.py ouvrir FICHIER` (déchiffre sur place), modifier,
  lancer `python3 outils/acces.py` et `python3 outils/copyright.py`, puis `python3 outils/chiffrement.py chiffrer`.
- Nouvelle page réservée : la créer en clair, lancer `outils/acces.py`, `outils/copyright.py`, puis `outils/chiffrement.py chiffrer`.
- Changer le mot de passe : `python3 outils/chiffrement.py changer` (rechiffre tout, PDF compris).

## Organisation

- `ressources.js` : la liste des cartes (seul fichier à modifier pour ajouter un chapitre). Champ `partie` pour la 6e, la 4e et la 3e (liste des parties : constante `PARTIES` dans `script.js`). Champ `nouvelleLigne: true` : la carte commence une nouvelle ligne, à gauche. La carte C1 (6e, « Les mélanges ») l'utilise pour être sous B1 et non à droite de l'escape game (demande de l'enseignant) : placer les futurs C2 et C3 de 6e juste après elle, sans ce champ.
- `classe-6e.html`, `classe-4e.html`, `classe-3e.html` : pages de niveau (cartes générées par `script.js`).
- Accueil, section « Méthodes » (`id="methodes"`, fond bleu foncé, à la place de l'ancienne section « Pour aller plus loin ») : 4 cartes écrites à la main dans `index.html` — Outils mathématiques (M1, M6, M7), Unités (M2), Graphique (M3, M4, M6), Raisonnement scientifique (M5). Une nouvelle méthode s'ajoute dans la bonne carte et dans le menu « Méthodes » des 8 pages.
- Bandeau des 8 pages : menus déroulants « Escape games », « Simulations interactives » et « Animations » (`<ul class="classes-menu" data-rubrique="…">`), remplis par `script.js` à partir de `ressources.js` (liens `escape`, `simulation`, `animation`), classés par niveau. Rien à modifier à la main. Nom du site : **« Le labo CP·PC »** (CP = Claude Pétiniot, PC = physique-chimie) : titre `<p class="site-titre">` au centre du bandeau des 8 pages (avec en dessous « Claude Pétiniot – Physique-Chimie », chaque mot de la couleur de sa lettre dans CP·PC : Claude = 1er C #117c8f, Pétiniot = 1er P #1f75b7, Physique = 2e P #3a66d6, Chimie = 2e C #5a54d6), titres des onglets (`<title>`, en gardant « physique-chimie » pour Google), pied de page, en-tête de `lire.html`, `site.webmanifest` et données `ld+json` d'`index.html`. Dès 1000 px de large, le bandeau a deux étages : en haut le bloc « ⚛ Physique-Chimie / Espace pédagogique / Année scolaire » (à ne pas déplacer) et le titre au centre ; en bas les boutons (Accueil, Les classes, Méthodes, Escape games, Simulations interactives, Animations, Accès réservé), centrés. En dessous de 1000 px, le titre se place entre le bloc et le bouton ☰, qui contient les menus. Taille du titre : 45 px (sous-titre 19,5 px) dès 1000 px de large, 27 px sur tablette, 18,5 px sur téléphone (16 px sous 400 px). Le bandeau n'est pas fixe : il défile avec la page.
  Les pages `escape-games.html`, `simulations.html`, `animations.html` existent encore (colonnes par niveau générées par `script.js`) mais ne sont plus liées depuis l'accueil.
- Quiz de l'accueil (section `id="quiz"`, accès libre) : questions dans `quiz-accueil-questions.js` (bonne réponse toujours en premier, chaque mauvaise réponse avec sa phrase de remédiation), moteur dans `quiz-accueil.js`. Après l'ajout d'un chapitre, y ajouter ses questions et augmenter le `?v=` dans `index.html`. Ne rien y mettre qui relève d'une page réservée.
- Cartes mentales (`interactif/*-carte-mentale-*.html`) : format commun, thème au centre et 3 à 6 cartes autour (`<div class="carte-radiale nN" id="carte">`, cartes `branch p1`…`pN`), flèches courbes et version A4 paysage dessinées par `interactif/carte-radiale.js`, styles dans `interactif/carte-radiale.css`. Chaque page contient son PDF A4 en base64 (`PDF_CARTE`, dans la page chiffrée : jamais de PDF de carte en clair dans le dépôt). Si le texte d'une carte change, régénérer ce PDF (impression A4 de la page) ; le bouton « Imprimer » suit automatiquement.
- Classification périodique (chapitre M1, 3e) : `interactif/M1-classification-periodique-3e.html` et la simulation « protons, neutrons, électrons » partagent `interactif/elements.js` (données des 118 éléments, fichier en clair) et `interactif/classification.js` / `.css`. Elle a été redessinée d'après l'affiche « Tableau périodique des éléments » de science.gouv.fr fournie par l'enseignant (mêmes familles et couleurs pastel, sans logos ni photo), avec les noms actuels. A est volontairement un nombre entier (élèves de 3e : pas d'isotopes) ; ne pas le remplacer par les masses atomiques. Dans `ressources.js`, son bouton est la clé `classification`.
- Simulation M1 « protons, neutrons, électrons » (titre de la page : « La classification périodique des éléments ») : étude limitée à Z < 36 (demande de l'enseignant). Quand les 5 réponses sont justes, l'atome s'affiche en 3D (canvas, sans bibliothèque, code dans la page) : noyau qui tourne au hasard, électrons sur leur orbite, légende avec le nombre de particules. Couleurs communes avec la simulation « organisation de l'atome » : protons `#c0392b`, neutrons `#8d99a6`, électrons `#1f9d55`. La fonction `orbites` donne la répartition réelle des électrons (irrégulière pour Cr et Cu) : ne pas la remplacer par 2, 8, 8, 18.
- Chapitre C1 (6e, « Les mélanges ») : deux simulations (filtration, distillation) et deux animations (homogène ou hétérogène, décantation), chacune dans une seule page, dessins SVG créés pour le site. Filtration : le classement des cinq filtres est celui de l'expérience en classe du cours (papier-filtre, essuie-tout, coton, tissu, filtre à café), à ne pas « corriger » ; durées et tailles illustratives. Distillation : numéros 1 à 8 identiques au schéma du cours (page 4), eau froide qui entre par le bas ; eau + alcool : modèle simplifié demandé par l'enseignant (chauffage réglé à 78 °C, seul l'alcool se vaporise, distillat = alcool pur), avec sur la page un encadré « Modèle et réalité » (95,6 % d'alcool au mieux en réalité) à conserver ; chauffe-ballon électrique (jamais de flamme) pour l'alcool. Le montage est aussi dans l'activité (fonction `montage`, copiée dans les deux pages : modifier les deux).
- Cours M1 (3e) : PDF non passé par `outils/alleger_pdf.py`, pour garder nette la frise historique de la page 1 (une seule image au texte petit). Molécule d'eau (page 5) : `images/M1-molecule-eau-3e.svg`, dessinée pour le site ; elle remplace, dans le PDF seulement, une image de banque d'images avec filigrane iStock : si l'enseignant fournit une nouvelle version du cours, vérifier que cette image n'y est pas revenue. Corrigés aussi dans le PDF seulement : l'accolade « nucléons » (page 2, cachée par le cadre de texte) et « de la molécules » (page 6, deux fois).
- `pdf/` : les cours ; `interactif/` : cartes mentales, activités, quiz, exercices, animations, simulations.
- Nommage : `RÉFÉRENCE-type-sujet-classe.html` (voir `README.md`).
- `mentions-legales.html` : mentions légales et confidentialité (éditeur, hébergeur, données, escape games). La mettre à jour si une page se met à utiliser un service externe ou à enregistrer de nouvelles données ; lien en pied de page des pages principales et de l'accueil des escape games.
- Illustrations du cours B1 (6e) : créées avec Claude par l'enseignant (aucune image de tiers). Image des objets du quotidien du cours A1 (6e, page 1) : `images/A1-objets-du-quotidien-6e.svg`, dessinée pour le site (52 objets : 13 plastiques, 14 organiques dont un meuble en bois, 13 métalliques, 12 céramiques ou minéraux), générée par `outils/dessin_objets_a1.py` (graine 11). Planche « Les formes prises par l'eau » et bandeaux eau solide / eau liquide du cours A3 (6e) : assemblés à partir de photos libres de droits fournies par l'enseignant. Dessin aimant-bobine-voltmètre du E1 (3e) : `images/E1-aimant-bobine-voltmetre-3e.svg`, créé pour le site. Tableau des dipôles du E1 (4e) : `images/E1-dipoles-4e.svg`, dessiné pour le site (générateurs, récepteurs, interrupteurs, avec nom et symbole), généré par `outils/dessin_dipoles_e1.py`. Dessins des montages série et dérivation et schéma en dérivation du E1 (4e, page 3) : réalisés par l'enseignant. Photo de la caméra infrarouge (image thermique d'une personne) du C2 (3e, page 2) : libre de droits (information donnée par l'enseignant). Illustration « Une cloche fait monter la température » du C2 (3e) : `images/C2-experience-cloche-3e.svg`, dessinée pour le site (thermomètres numériques), générée par `outils/dessin_cloche_c2.py`. Trois compteurs électriques (analogique à disque, numérique, communicant type Linky) du E3 (3e) : `images/E3-compteurs-3e.svg`, dessinés pour le site, générés par `outils/dessin_compteurs_e3.py`. Photo de la plaque signalétique Moulinex du E3 (3e, page 1) : prise par l'enseignant. Dessins des deux aspirateurs de la simulation E3 (3e) (`images/E3-aspirateur-bleu-3e.webp`, `images/E3-aspirateur-rouge-3e.webp`) : créés avec Claude. Dessin des trois récipients du A3 (6e, page 2) : généré avec Claude par l'enseignant. Photo de l'expérience de filtration du C1 (6e, page 3) : prise par l'enseignant ; les marques lisibles (boîte de filtres à café, sachet de coton) sont floutées dans le PDF du site seulement : si l'enseignant fournit une nouvelle version du cours, les flouter de nouveau. Courbes de tensions du E2 (3e, page 2) : créées par l'enseignant. Icône « main stop » du E2 (4e, 9 fois) : image de la galerie de LibreOffice, conservée telle quelle. Bande « pile 1,5 V, générateur 6V-12V, sèche-cheveux 230V, ampoule 12V » du E3 (4e, page 1) : quatre images de synthèse (rendus 3D Blender, sans marque) créées pour le site, à la place des anciennes photos d'origine inconnue.
- Logo du collège : `images/logo-college-joliot-curie.webp` (créé au collège, libre de droits, fourni par l'enseignant), seulement dans « À propos de l'auteur » d'`index.html` (retiré du bandeau pour laisser la place aux menus). **À chaque rentrée**, mettre à jour « Année scolaire 2026-2027 » sous « Espace pédagogique » dans le bandeau des 8 pages (`<small class="brand-annee">`).
- Mesure d'audience : **GoatCounter** (sans cookie, données agrégées), lancé par `acces.js` sur toutes les pages (y compris les pages chiffrées, sans les déchiffrer) ; code du site dans la constante `GOATCOUNTER` d'`acces.js` (vide = aucun comptage), script de comptage hébergé dans le dépôt (`goatcounter.js`, licence ISC : ne jamais le charger depuis gc.zgo.at). Statistiques sur https://CODE.goatcounter.com. Pour ne pas compter ses propres visites : ouvrir une page avec `#toggle-goatcounter` à la fin de l'adresse. Décrit dans `mentions-legales.html` (rubrique « Données personnelles ») : à garder à jour. Après une modification d'`acces.js`, augmenter son `?v=` dans les 9 pages en clair qui le chargent.
- Polices : hébergées dans `fonts/` (fichiers woff2 + `fonts/polices.css`, licence SIL OFL). Ne jamais charger de police depuis Google Fonts ou un autre site externe (l'adresse IP des visiteurs partirait chez un tiers). Pour une nouvelle police : ajouter ses fichiers woff2 et sa licence dans `fonts/`, et ses `@font-face` dans `fonts/polices.css`.
- Cache : après une modification de `ressources.js`, `script.js` ou `style.css`, augmenter le numéro `?v=` correspondant dans `index.html` et les pages `classe-*.html`.
- Icônes : en cas de changement d'icône, augmenter le numéro `?v=` dans toutes les pages (Safari garde les icônes en cache).

## Escape games

Les escape games apparaissent automatiquement dans le menu « Escape games » du bandeau (et dans `escape-games.html`) à partir des cartes de type `escape` intitulées « Escape Game de fin de séquence » (`ressources.js`) : partie Chimie en 6e, partie Électricité en 4e et en 3e. Les cartes `escape` ne comptent pas comme des chapitres. Ne jamais déposer un corrigé enseignant dans le dépôt (public).

- **« La chasse au trésor des sciences » (6e)** : dossier `chasse-au-tresor/`. Seul `chasse-au-tresor/js/config.js` se règle (mode `demo` ou `firebase`).
  Décors et personnages (`chasse-au-tresor/img/*.webp`, en clair) : images 3D calculées avec Blender pour le site, sans image ni modèle de tiers, générées par `outils/decors_chasse/` (voir son `LISEZMOI.md`). `js/decors.js` est écrit par `installer.py` ; l'animation est dans `js/scenes.js`. Après un changement d'image, de CSS ou de JS du jeu, augmenter les `?v=`.
  Lumen City de nuit (`blackout-lumen-city/img/nuit/*.webp`, en clair) : ville 3D calculée avec Blender pour le site, sans image ni modèle de tiers, générée par `outils/decors_lumen/` (voir son `LISEZMOI.md`). `js/decors.js` est écrit par `installer.py` ; l'animation est dans `js/scenes.js`.
- **« Blackout sur Lumen City » (4e, électricité E1 à E4)** : dossier `blackout-lumen-city/`. Seul `blackout-lumen-city/js/config.js` se règle.
  Il utilise le même projet Firebase que la chasse au trésor, avec ses données sous la clé `blackout/`.
  Image `blackout-lumen-city/img/lumen-city-jour.jpg` : créée avec Claude (précision de l'enseignant).
- **« Mission Néovia 2050 : objectif zéro carbone » (3e, chapitres En1, C1, C2, E1, E3 — pas E2, volontairement)** : dossier `mission-neovia/`. Seul `mission-neovia/js/config.js` se règle.
  Même projet Firebase, données sous la clé `neovia/`.
  Décors (`mission-neovia/img/neovia/*.webp`, en clair) : images 3D calculées avec Blender pour le site, sans image ni modèle de tiers, générées par `outils/decors_neovia/` (voir son `LISEZMOI.md`) : une même vallée, au même lever de Soleil, en deux versions (avant / après conversion). `js/decors.js` est écrit par `installer.py` ; l'animation est dans `js/moteur.js` (WebGL, repli en simples fondus sans carte graphique : ajouter `#webgl` à l'adresse pour le forcer) et la mise en scène dans `js/scenes.js` et `js/page-jeu.js`. Après un changement, augmenter les `?v=` (le même numéro partout pour un même module, sinon il serait chargé deux fois).
- **Équipes de 2, 3 ou 4 joueurs** (les trois jeux) : nombre demandé à la création de l'équipe, inscrit au début de son identifiant (`T3_…`, une équipe sans ce préfixe compte 4 joueurs), pour ne pas toucher aux règles Firebase, qui refusent tout champ nouveau dans une équipe. `js/repartition.js` de chaque jeu dit qui reçoit quels documents (A, B, C, D d'`enigmes.js`, jamais modifiés), porte par porte : chaque ligne doit contenir A, B, C et D une seule fois ; à 2, séparer les documents à comparer ; à 3, le joueur qui en a deux change d'une porte à l'autre.
- Règles Firebase : `mission-neovia/database.rules.json` est le fichier **fusionné** (règles de la chasse au trésor et du blackout à l'identique + celles de Néovia). C'est lui qu'il faut publier dans Firebase ; ne plus republier `chasse-au-tresor/database.rules.json` ni `blackout-lumen-city/database.rules.json`, qui effaceraient les règles des autres jeux.
- Les jeux d'évasion ne figurent pas dans `sitemap.xml` (pages réservées).

## Référencement

- `index.html` porte la balise `google-site-verification` (Google Search Console) : ne pas la supprimer.
- `sitemap.xml` ne liste que les pages publiques : l'accueil et les mentions légales. Ne pas y ajouter les cours ni les pages de niveau (réservés).
