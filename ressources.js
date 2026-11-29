/* =====================================================================
   RESSOURCES.JS — la liste de toutes les ressources du site
   =====================================================================
   C'est LE SEUL fichier à modifier pour ajouter une ressource.
   Chaque ressource est un bloc entre accolades { ... } suivi d'une virgule.

   POUR AJOUTER UN CHAPITRE :
   1. Copie un bloc complet (de "{" jusqu'à "},") ci-dessous.
   2. Colle-le juste avant le "];" de la fin du fichier.
   3. Change les textes entre guillemets. Supprime les lignes de liens
      que tu n'as pas (pas de quiz ? supprime la ligne "quiz").

   LES CHAMPS :
   - niveau      : "6e", "4e" ou "3e" (exactement, avec les guillemets)
   - type        : "cours", "revisions", "video", "quiz", "simulation" ou "animation"
   - code        : le code du chapitre ("A1", "B2"...) ou "" s'il n'y en a pas
   - titre       : le titre affiché sur la carte
   - description : une ou deux phrases
   - motsCles    : mots que la barre de recherche doit reconnaître (séparés par des espaces)
   - liens       : les boutons de la carte. Clés possibles :
                   pdf, carte, activite, quiz, video, simulation, animation
                   Le texte du bouton est créé automatiquement.

   RÈGLES À RESPECTER (sinon le site n'affiche plus aucune ressource) :
   - Tous les textes sont entre guillemets droits " ".
   - Pas de guillemet " à l'intérieur d'un texte (l'apostrophe ' est autorisée).
   - Une virgule à la fin de chaque ligne et de chaque bloc }, sauf après
     la dernière ligne d'un bloc (elle est tolérée, ne t'en préoccupe pas).
   - Les chemins des fichiers sont exacts : majuscules, tirets et
     extension (.pdf, .html) comme dans les dossiers du dépôt.
   ===================================================================== */

const RESSOURCES = [

  {
    niveau: "6e",
    type: "cours",
    code: "A1",
    titre: "Les matériaux et leurs utilisations",
    description: "Chapitre A1 — propriétés de la matière : objets et matériaux, familles de matériaux, impact sur l'environnement et décomposition.",
    motsCles: "cours matériaux utilisations matière objet familles matériaux environnement décomposition",
    liens: {
      pdf: "pdf/A1-materiaux-et-leurs-utilisations-6e.pdf",
      carte: "interactif/carte-mentale-a1-materiaux-6e.html",
      activite: "interactif/activite-a1-tri-materiaux-6e.html",
      quiz: "interactif/quiz-a1-materiaux-6e.html"
    }
  },

  {
    niveau: "6e",
    type: "cours",
    code: "A2",
    titre: "Comment trier les matériaux ?",
    description: "Chapitre A2 : reconnaître et classer les matériaux grâce à leurs propriétés : magnétisme, conductivité électrique et élasticité.",
    motsCles: "cours trier matériaux propriétés aimant magnétisme conducteur isolant électrique élasticité élastique",
    liens: {
      pdf: "pdf/A2-comment-trier-les-materiaux-6e.pdf",
      carte: "interactif/carte-mentale-a2-trier-materiaux-6e.html",
      activite: "interactif/activite-a2-proprietes-materiaux-6e.html",
      quiz: "interactif/quiz-a2-trier-materiaux-6e.html"
    }
  },

  {
    niveau: "6e",
    type: "cours",
    code: "A3",
    titre: "États physiques et changement d’état",
    description: "Chapitre A3 : les trois états de la matière, les changements d’état et l’évolution de la température lors d’un changement d’état d’un corps pur.",
    motsCles: "cours états physiques changement d'état solide liquide gaz fusion vaporisation solidification palier température corps pur mélange",
    liens: {
      pdf: "pdf/A3-etats-physiques-et-changement-d-etat-6e.pdf",
      carte: "interactif/carte-mentale-a3-etats-physiques-6e.html",
      activite: "interactif/activite-a3-changements-etat-6e.html",
      quiz: "interactif/quiz-a3-etats-physiques-6e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E1",
    titre: "Rappels d'électricité",
    description: "Chapitre E1 : Rappels d'électricité de la classe de 5ème.",
    motsCles: "cours dipôle générateur récepteur circuit série dérivation court-circuit",
    liens: {
      pdf: "pdf/E1-rappels-electricite-4e.pdf",
      // Retire les // devant une ligne quand le fichier correspondant est déposé dans le dépôt :
      // carte: "interactif/carte-mentale-e1-rappels-electricite-4e.html",
      // activite: "interactif/activite-e1-rappels-electricite-4e.html",
      // quiz: "interactif/quiz-e1-rappels-electricite-4e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E2",
    titre: "L'intensité du courant",
    description: "Chapitre E2 : L'intensité du courant.",
    motsCles: "cours intensité ampère ampèremetre",
    liens: {
      pdf: "pdf/E2-intensite-du-courant-4e.pdf",
      // Retire les // devant une ligne quand le fichier correspondant est déposé dans le dépôt :
      // carte: "interactif/carte-mentale-e2-intensite-du-courant-4e.html",
      // activite: "interactif/activite-e2-intensite-du-courant-4e.html",
      // quiz: "interactif/quiz-e2-intensite-du-courant-4e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E3",
    titre: "La tension électrique",
    description: "Chapitre E3 : La tension électrique des dipôles.",
    motsCles: "cours tension volt voltmètre adaptation",
    liens: {
      pdf: "pdf/E3-tension-electrique-4e.pdf",
      // Retire les // devant une ligne quand le fichier correspondant est déposé dans le dépôt :
      // carte: "interactif/carte-mentale-e3-tension-electrique-4e.html",
      // activite: "interactif/activite-e3-tension-electrique-4e.html",
      // quiz: "interactif/quiz-e3-tension-electrique-4e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E4",
    titre: "La résistance",
    description: "Chapitre E4 : La résistance électrique.",
    motsCles: "cours résistance résistor loi d'ohm ohmmètre",
    liens: {
      pdf: "pdf/E4-la-resistance-4e.pdf",
      // Retire les // devant une ligne quand le fichier correspondant est déposé dans le dépôt :
      // carte: "interactif/carte-mentale-e4-la-resistance-4e.html",
      // activite: "interactif/activite-e4-la-resistance-4e.html",
      // quiz: "interactif/quiz-e4-la-resistance-4e.html"
    }
  }

];
