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
      carte: "interactif/A1-carte-mentale-materiaux-6e.html",
      activite: "interactif/A1-activite-tri-materiaux-6e.html",
      quiz: "interactif/A1-quiz-materiaux-6e.html"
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
      carte: "interactif/A2-carte-mentale-trier-materiaux-6e.html",
      activite: "interactif/A2-activite-proprietes-materiaux-6e.html",
      quiz: "interactif/A2-quiz-trier-materiaux-6e.html"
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
      carte: "interactif/A3-carte-mentale-etats-physiques-6e.html",
      activite: "interactif/A3-activite-changements-etat-6e.html",
      quiz: "interactif/A3-quiz-etats-physiques-6e.html"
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
      carte: "interactif/E1-carte-mentale-rappels-electricite-4e.html",
      activite: "interactif/E1-activite-rappels-electricite-4e.html",
      quiz: "interactif/E1-quiz-rappels-electricite-4e.html"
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
      carte: "interactif/E2-carte-mentale-intensite-du-courant-4e.html",
      activite: "interactif/E2-activite-intensite-du-courant-4e.html",
      quiz: "interactif/E2-quiz-intensite-du-courant-4e.html",
      animation: "interactif/E2-animation-ampermetre-serie-4e.html"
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
      carte: "interactif/E3-carte-mentale-tension-electrique-4e.html",
      activite: "interactif/E3-activite-tension-electrique-4e.html",
      quiz: "interactif/E3-quiz-tension-electrique-4e.html",
      animation: "interactif/E3-animation-voltmetre-derivation-4e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E4",
    titre: "La résistance",
    description: "Chapitre E4 : La résistance électrique.",
    motsCles: "cours résistance résistor loi d'ohm ohmmètre caractéristique simulation",
    liens: {
      pdf: "pdf/E4-la-resistance-4e.pdf",
      carte: "interactif/E4-carte-mentale-la-resistance-4e.html",
      activite: "interactif/E4-activite-la-resistance-4e.html",
      quiz: "interactif/E4-quiz-la-resistance-4e.html",
      simulation: "interactif/E4-simulation-loi-d-ohm-4e.html"
    }
  }

];
