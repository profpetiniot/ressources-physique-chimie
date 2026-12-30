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
   - type        : "cours", "revisions", "video", "quiz", "simulation", "animation" ou "escape"
                   ("escape" = escape game : il n'est pas compté dans le nombre de chapitres)
   - code        : le code du chapitre ("A1", "B2"...) ou "" s'il n'y en a pas
   - partie      : (facultatif) la grande partie du programme où ranger la carte.
                   En 6e : "Chimie", "Mécanique" ou "Électricité".
                   En 4e : "Électricité", "Chimie", "Mécanique" ou "Signaux".
                   En 3e : "Énergie", "Climat et effet de serre", "Électricité", "Chimie" ou "Mécanique".
   - nouvelleLigne : (facultatif) true pour que la carte commence une nouvelle ligne, tout à gauche
                   (utile pour le premier chapitre d'une nouvelle série : C1 sous B1, puis C2, C3 à sa droite)
   - titre       : le titre affiché sur la carte
   - description : une ou deux phrases
   - motsCles    : mots que la barre de recherche doit reconnaître (séparés par des espaces)
   - liens       : les boutons de la carte. Clés possibles :
                   pdf, carte, activite, quiz, exercices, video, simulation,
                   classification, animation, escape
                   Le texte du bouton est créé automatiquement.
                   Pour mettre PLUSIEURS boutons du même type (ex. deux
                   simulations), remplace l'adresse par une liste :
                     simulation: [
                       { texte: "Simulation : titre 1", url: "interactif/....html" },
                       { texte: "Simulation : titre 2", url: "interactif/....html" }
                     ]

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
    partie: "Chimie",
    titre: "Les matériaux et leurs utilisations",
    description: "Chapitre A1 — propriétés de la matière : objets et matériaux, familles de matériaux, impact sur l'environnement et décomposition.",
    motsCles: "cours matériaux utilisations matière objet familles matériaux environnement décomposition",
    liens: {
      pdf: "pdf/A1-materiaux-et-leurs-utilisations-6e.pdf",
      carte: "interactif/A1-carte-mentale-materiaux-6e.html",
      activite: "interactif/A1-activite-tri-materiaux-6e.html",
      quiz: "interactif/A1-quiz-materiaux-6e.html",
      exercices: "interactif/A1-exercices-materiaux-6e.html"
    }
  },

  {
    niveau: "6e",
    type: "cours",
    code: "A2",
    partie: "Chimie",
    titre: "Comment trier les matériaux ?",
    description: "Chapitre A2 : reconnaître et classer les matériaux grâce à leurs propriétés : magnétisme, conductivité électrique et élasticité.",
    motsCles: "cours trier matériaux propriétés aimant magnétisme conducteur isolant électrique élasticité élastique",
    liens: {
      pdf: "pdf/A2-comment-trier-les-materiaux-6e.pdf",
      carte: "interactif/A2-carte-mentale-trier-materiaux-6e.html",
      activite: "interactif/A2-activite-proprietes-materiaux-6e.html",
      quiz: "interactif/A2-quiz-trier-materiaux-6e.html",
      exercices: "interactif/A2-exercices-trier-materiaux-6e.html"
    }
  },

  {
    niveau: "6e",
    type: "cours",
    code: "A3",
    partie: "Chimie",
    titre: "États physiques et changement d’état",
    description: "Chapitre A3 : les trois états de la matière, les changements d’état et l’évolution de la température lors d’un changement d’état d’un corps pur.",
    motsCles: "cours états physiques changement d'état solide liquide gaz fusion vaporisation solidification palier température corps pur mélange simulation solidification congélateur eau salée eau sucrée éthanol acide acétique",
    liens: {
      pdf: "pdf/A3-etats-physiques-et-changement-d-etat-6e.pdf",
      carte: "interactif/A3-carte-mentale-etats-physiques-6e.html",
      activite: "interactif/A3-activite-changements-etat-6e.html",
      quiz: "interactif/A3-quiz-etats-physiques-6e.html",
      exercices: "interactif/A3-exercices-etats-physiques-6e.html",
      simulation: "interactif/A3-simulation-solidification-6e.html"
    }
  },

  {
    niveau: "6e",
    type: "cours",
    code: "B1",
    partie: "Chimie",
    titre: "Masse et volume",
    description: "Chapitre B1 : la masse et le volume, leurs unités, comment les mesurer (balance et tare, éprouvette graduée) et la masse volumique.",
    motsCles: "cours masse volume balance tare éprouvette graduée ménisque litre millilitre cm3 gramme kilogramme masse volumique proportionnalité simulation",
    liens: {
      pdf: "pdf/B1-masse-et-volume-6e.pdf",
      carte: "interactif/B1-carte-mentale-masse-et-volume-6e.html",
      activite: "interactif/B1-activite-masse-et-volume-6e.html",
      quiz: "interactif/B1-quiz-masse-et-volume-6e.html",
      exercices: "interactif/B1-exercices-masse-et-volume-6e.html",
      simulation: "interactif/B1-simulation-mesures-masse-volume-6e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E1",
    partie: "Électricité",
    titre: "Rappels d'électricité",
    description: "Chapitre E1 : Rappels d'électricité de la classe de 5ème.",
    motsCles: "cours dipôle générateur récepteur circuit série dérivation court-circuit",
    liens: {
      pdf: "pdf/E1-rappels-electricite-4e.pdf",
      carte: "interactif/E1-carte-mentale-rappels-electricite-4e.html",
      activite: "interactif/E1-activite-rappels-electricite-4e.html",
      quiz: "interactif/E1-quiz-rappels-electricite-4e.html",
      exercices: "interactif/E1-exercices-rappels-electricite-4e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E2",
    partie: "Électricité",
    titre: "L'intensité du courant",
    description: "Chapitre E2 : L'intensité du courant.",
    motsCles: "cours intensité ampère ampèremetre",
    liens: {
      pdf: "pdf/E2-intensite-du-courant-4e.pdf",
      carte: "interactif/E2-carte-mentale-intensite-du-courant-4e.html",
      activite: "interactif/E2-activite-intensite-du-courant-4e.html",
      quiz: "interactif/E2-quiz-intensite-du-courant-4e.html",
      exercices: "interactif/E2-exercices-intensite-du-courant-4e.html",
      animation: [
        { texte: "Animation : brancher un ampèremètre", url: "interactif/E2-animation-ampermetre-serie-4e.html" }
      ]
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E3",
    partie: "Électricité",
    titre: "La tension électrique",
    description: "Chapitre E3 : La tension électrique des dipôles.",
    motsCles: "cours tension volt voltmètre adaptation",
    liens: {
      pdf: "pdf/E3-tension-electrique-4e.pdf",
      carte: "interactif/E3-carte-mentale-tension-electrique-4e.html",
      activite: "interactif/E3-activite-tension-electrique-4e.html",
      quiz: "interactif/E3-quiz-tension-electrique-4e.html",
      exercices: "interactif/E3-exercices-tension-electrique-4e.html",
      animation: [
        { texte: "Animation : brancher un voltmètre", url: "interactif/E3-animation-voltmetre-derivation-4e.html" }
      ]
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "E4",
    partie: "Électricité",
    titre: "La résistance",
    description: "Chapitre E4 : La résistance électrique.",
    motsCles: "cours résistance résistor loi d'ohm ohmmètre caractéristique simulation code des couleurs anneaux tolérance",
    liens: {
      pdf: "pdf/E4-la-resistance-4e.pdf",
      carte: "interactif/E4-carte-mentale-la-resistance-4e.html",
      activite: [
        { texte: "Activité interactive", url: "interactif/E4-activite-la-resistance-4e.html" },
        { texte: "Activité interactive : le code des couleurs", url: "interactif/E4-activite-code-des-couleurs-4e.html" }
      ],
      quiz: "interactif/E4-quiz-la-resistance-4e.html",
      exercices: "interactif/E4-exercices-la-resistance-4e.html",
      simulation: "interactif/E4-simulation-loi-d-ohm-4e.html"
    }
  },

  {
    niveau: "4e",
    type: "cours",
    code: "C1",
    partie: "Chimie",
    titre: "Les molécules",
    description: "Chapitre C1 : la matière est constituée de molécules. Leur organisation dans les trois états, corps purs et mélanges, conservation de la masse.",
    motsCles: "cours molécule molécules matière discontinue nanomètre nm micromètre conversion solide liquide gaz compact ordonné désordonné dispersé corps pur mélange dissolution conservation masse animation",
    liens: {
      pdf: "pdf/C1-les-molecules-4e.pdf",
      carte: "interactif/C1-carte-mentale-molecules-4e.html",
      activite: "interactif/C1-activite-molecules-4e.html",
      quiz: "interactif/C1-quiz-molecules-4e.html",
      exercices: "interactif/C1-exercices-molecules-4e.html",
      animation: [
        { texte: "Animation : les molécules dans les trois états", url: "interactif/C1-animation-etats-molecules-4e.html" },
        { texte: "Animation : corps pur, mélange et dissolution", url: "interactif/C1-animation-dissolution-4e.html" }
      ]
    }
  },
  {
    niveau: "4e",
    type: "cours",
    code: "C2",
    partie: "Chimie",
    titre: "L'air, un mélange de molécules",
    description: "Chapitre C2 : l'atmosphère, la composition précise et simplifiée de l'air, la masse des gaz, la pression d'un gaz et sa mesure.",
    motsCles: "cours air atmosphère troposphère ozone UV diazote dioxygène argon dioxyde de carbone mélange composition pourcentage masse litre gaz dense butane pression pascal hectopascal bar millibar conversion manomètre baromètre compression détente cloche à vide molécules animation",
    liens: {
      pdf: "pdf/C2-l-air-un-melange-de-molecules-4e.pdf",
      carte: "interactif/C2-carte-mentale-l-air-4e.html",
      activite: [
        { texte: "Activité interactive : la composition de l'air", url: "interactif/C2-activite-composition-de-l-air-4e.html" },
        { texte: "Activité interactive : la pression d'un gaz", url: "interactif/C2-activite-pression-des-gaz-4e.html" }
      ],
      quiz: "interactif/C2-quiz-l-air-4e.html",
      exercices: "interactif/C2-exercices-l-air-4e.html",
      animation: [
        { texte: "Animation : la composition de l'air", url: "interactif/C2-animation-composition-de-l-air-4e.html" },
        { texte: "Animation : la pression d'un gaz", url: "interactif/C2-animation-pression-des-gaz-4e.html" }
      ]
    }
  },
  {
    niveau: "3e",
    type: "cours",
    code: "En1",
    partie: "Énergie",
    titre: "Notion d'énergie et généralités",
    description: "Chapitre En1 : définition et unité de l'énergie, formes et sources d'énergie, énergies renouvelables ou non, conservation de l'énergie et rendement.",
    motsCles: "cours énergie joule kWh formes sources renouvelable non-renouvelable fossile conservation convertisseur chaîne énergétique rendement",
    liens: {
      pdf: "pdf/En1-notion-d-energie-3e.pdf",
      carte: "interactif/En1-carte-mentale-notion-d-energie-3e.html",
      activite: "interactif/En1-activite-notion-d-energie-3e.html",
      quiz: "interactif/En1-quiz-notion-d-energie-3e.html",
      exercices: "interactif/En1-exercices-notion-d-energie-3e.html"
    }
  },

  {
    niveau: "3e",
    type: "cours",
    code: "E1",
    partie: "Électricité",
    titre: "Comment produit-on l'électricité ?",
    description: "Chapitre E1 : l'alternateur et l'induction, les chaînes énergétiques des centrales, la production d'électricité en France et les avantages et inconvénients de chaque centrale.",
    motsCles: "cours électricité production alternateur aimant bobine induction centrale nucléaire thermique hydroélectrique éolienne photovoltaïque chaîne énergétique",
    liens: {
      pdf: "pdf/E1-production-electricite-3e.pdf",
      carte: "interactif/E1-carte-mentale-production-electricite-3e.html",
      activite: "interactif/E1-activite-production-electricite-3e.html",
      quiz: "interactif/E1-quiz-production-electricite-3e.html",
      exercices: "interactif/E1-exercices-production-electricite-3e.html"
    }
  },

  {
    niveau: "3e",
    type: "cours",
    code: "E2",
    partie: "Électricité",
    titre: "Les tensions alternatives",
    description: "Chapitre E2 : tension continue ou alternative, GBF, tension maximale et efficace, période, fréquence et tension du secteur.",
    motsCles: "cours tension alternative continue GBF sinusoïdale période fréquence hertz efficace maximale secteur 230 V 50 Hz oscilloscope simulation DEL graphique",
    liens: {
      pdf: "pdf/E2-tensions-alternatives-3e.pdf",
      carte: "interactif/E2-carte-mentale-tensions-alternatives-3e.html",
      activite: "interactif/E2-activite-tensions-alternatives-3e.html",
      quiz: "interactif/E2-quiz-tensions-alternatives-3e.html",
      exercices: "interactif/E2-exercices-tensions-alternatives-3e.html",
      simulation: "interactif/E2-simulation-tension-alternative-3e.html"
    }
  },

  {
    niveau: "3e",
    type: "cours",
    code: "E3",
    partie: "Électricité",
    titre: "Énergie et puissance électriques",
    description: "Chapitre E3 : énergie électrique consommée E = P × t, joule et kilowattheure, puissance nominale, compteur électrique et relation P = U × I.",
    motsCles: "cours énergie puissance électrique joule kilowattheure kWh watt kW MW GW puissance nominale plaque signalétique compteur électrique P = U × I E = P × t intensité tension conversion aspirateur simulation",
    liens: {
      pdf: "pdf/E3-energie-et-puissance-electriques-3e.pdf",
      carte: "interactif/E3-carte-mentale-energie-et-puissance-electriques-3e.html",
      activite: "interactif/E3-activite-energie-et-puissance-electriques-3e.html",
      quiz: "interactif/E3-quiz-energie-et-puissance-electriques-3e.html",
      exercices: "interactif/E3-exercices-energie-et-puissance-electriques-3e.html",
      simulation: "interactif/E3-simulation-deux-aspirateurs-3e.html"
    }
  },

  {
    niveau: "3e",
    type: "cours",
    code: "C1",
    partie: "Climat et effet de serre",
    titre: "Le dioxyde de carbone (CO2)",
    description: "Chapitre C1 : qui produit le CO2, le cycle du carbone, l'empreinte carbone et comment la réduire.",
    motsCles: "cours dioxyde de carbone CO2 respiration combustion cycle du carbone empreinte carbone gaz à effet de serre climat développement durable simulation transport repas chauffage habitudes",
    liens: {
      pdf: "pdf/C1-dioxyde-de-carbone-3e.pdf",
      carte: "interactif/C1-carte-mentale-dioxyde-de-carbone-3e.html",
      activite: "interactif/C1-activite-dioxyde-de-carbone-3e.html",
      quiz: "interactif/C1-quiz-dioxyde-de-carbone-3e.html",
      exercices: "interactif/C1-exercices-dioxyde-de-carbone-3e.html",
      simulation: [
        { texte: "Simulation : le cycle du carbone", url: "interactif/C1-simulation-cycle-du-carbone-3e.html" },
        { texte: "Simulation : mon empreinte carbone", url: "interactif/C1-simulation-empreinte-carbone-3e.html" }
      ]
    }
  },

  {
    niveau: "3e",
    type: "cours",
    code: "C2",
    partie: "Climat et effet de serre",
    titre: "Effet de serre et climat",
    description: "Chapitre C2 : le mécanisme de l'effet de serre, les gaz à effet de serre et l'accentuation de l'effet de serre par l'activité humaine.",
    motsCles: "cours effet de serre climat réchauffement climatique gaz à effet de serre GES infrarouge vapeur d'eau CO2 méthane ppm",
    liens: {
      pdf: "pdf/C2-effet-de-serre-et-climat-3e.pdf",
      carte: "interactif/C2-carte-mentale-effet-de-serre-et-climat-3e.html",
      activite: "interactif/C2-activite-effet-de-serre-et-climat-3e.html",
      quiz: "interactif/C2-quiz-effet-de-serre-et-climat-3e.html",
      exercices: "interactif/C2-exercices-effet-de-serre-et-climat-3e.html",
      animation: [
        { texte: "Animation : l’effet de serre", url: "interactif/C2-animation-effet-de-serre-3e.html" }
      ]
    }
  },

  {
    niveau: "6e",
    type: "escape",
    code: "",
    partie: "Chimie",
    titre: "Escape Game de fin de séquence",
    description: "La chasse au trésor des sciences : escape game en équipes de 2 à 4 joueurs (45 minutes), 5 énigmes pour réviser les chapitres A1, A2, A3 et B1 en mettant ses connaissances en commun.",
    motsCles: "escape game jeu d'évasion chasse au trésor énigmes équipe révisions fin de séquence matériaux états de la matière masse volume",
    liens: {
      escape: [
        { texte: "Lancer la chasse au trésor des sciences", url: "chasse-au-tresor/" }
      ]
    }
  },

  {
    niveau: "6e",
    type: "cours",
    code: "C1",
    partie: "Chimie",
    nouvelleLigne: true,
    titre: "Les mélanges",
    description: "Chapitre C1 : mélanges homogènes et hétérogènes, et trois méthodes pour séparer leurs constituants : la décantation, la filtration et la distillation.",
    motsCles: "cours mélange mélanges homogène hétérogène aqueux corps pur miscible non miscible décantation ampoule à décanter filtration filtre filtrat distillation distillat réfrigérant erlenmeyer volatil eau salée eau boueuse simulation animation",
    liens: {
      pdf: "pdf/C1-les-melanges-6e.pdf",
      carte: "interactif/C1-carte-mentale-les-melanges-6e.html",
      activite: "interactif/C1-activite-les-melanges-6e.html",
      quiz: "interactif/C1-quiz-les-melanges-6e.html",
      exercices: "interactif/C1-exercices-les-melanges-6e.html",
      simulation: [
        { texte: "Simulation : la filtration", url: "interactif/C1-simulation-filtration-6e.html" },
        { texte: "Simulation : la distillation", url: "interactif/C1-simulation-distillation-6e.html" }
      ],
      animation: [
        { texte: "Animation : homogène ou hétérogène ?", url: "interactif/C1-animation-homogene-heterogene-6e.html" },
        { texte: "Animation : la décantation", url: "interactif/C1-animation-decantation-6e.html" }
      ]
    }
  },

  {
    niveau: "4e",
    type: "escape",
    code: "",
    partie: "Électricité",
    titre: "Escape Game de fin de séquence",
    description: "Blackout sur Lumen City : escape game en équipes de 2 à 4 joueurs (45 minutes), rallumer une ville plongée dans le noir en résolvant 5 énigmes sur les chapitres E1 à E4.",
    motsCles: "escape game jeu d'évasion blackout Lumen City énigmes équipe révisions fin de séquence électricité circuit intensité tension résistance loi d'Ohm",
    liens: {
      escape: [
        { texte: "Lancer Blackout sur Lumen City", url: "blackout-lumen-city/" }
      ]
    }
  },

  {
    niveau: "3e",
    type: "cours",
    code: "M1",
    partie: "Chimie",
    titre: "La structure de l'atome",
    description: "Chapitre M1 : les modèles de l'atome, le noyau et les électrons, la neutralité, le numéro atomique Z, le nombre de masse A et la classification périodique.",
    motsCles: "cours atome structure modèle Thomson Rutherford Bohr Schrödinger noyau électron proton neutron nucléon numéro atomique nombre de masse élément chimique classification périodique tableau Mendeleïev lacunaire neutre",
    liens: {
      pdf: "pdf/M1-structure-de-l-atome-3e.pdf",
      carte: "interactif/M1-carte-mentale-structure-atome-3e.html",
      activite: "interactif/M1-activite-structure-atome-3e.html",
      quiz: "interactif/M1-quiz-structure-atome-3e.html",
      exercices: "interactif/M1-exercices-structure-atome-3e.html",
      simulation: [
        { texte: "Simulation : l'organisation de l'atome", url: "interactif/M1-simulation-organisation-atome-3e.html" },
        { texte: "Simulation : protons, neutrons, électrons", url: "interactif/M1-simulation-particules-classification-3e.html" }
      ],
      classification: "interactif/M1-classification-periodique-3e.html"
    }
  },

  {
    niveau: "3e",
    type: "escape",
    code: "",
    partie: "Électricité",
    titre: "Escape Game de fin de séquence",
    description: "Mission Néovia 2050 : escape game en équipes de 2 à 4 joueurs (45 minutes), convertir une vallée à l'objectif zéro carbone en résolvant 5 énigmes sur les chapitres En1, C1, C2, E1 et E3.",
    motsCles: "escape game jeu d'évasion Mission Néovia 2050 zéro carbone climat énigmes équipe révisions fin de séquence énergie conservation rendement centrale alternateur combustion dioxyde de carbone effet de serre puissance électrique kWh",
    liens: {
      escape: [
        { texte: "Lancer Mission Néovia 2050", url: "mission-neovia/" }
      ]
    }
  },

  {
    niveau: "4e",
    type: "simulation",
    code: "",
    partie: "Signaux",
    titre: "Une onde sonore dans l'air",
    description: "Simulation : un haut-parleur fait vibrer l'air d'un tube. On observe les molécules de l'air, les zones de compression et de dilatation qui se propagent, et le signal reçu par un micro sur un oscilloscope. Fréquence et amplitude réglables.",
    motsCles: "son onde sonore propagation air molécules diazote dioxygène compression dilatation fréquence période amplitude hertz oscilloscope micro haut-parleur signal vide vitesse du son",
    liens: {
      simulation: "interactif/signaux-simulation-onde-sonore-4e.html"
    }
  }

];
