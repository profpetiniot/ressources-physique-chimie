/* © 2026 Claude PETINIOT – Tous droits réservés
   RÉGLAGES DU JEU. C'est le seul fichier à modifier pour brancher le jeu sur le service temps réel.

   MODE "demo"     : le jeu fonctionne sans service externe, mais UNIQUEMENT dans un seul navigateur
                     (utile pour tester seul(e), plusieurs onglets = plusieurs élèves).
   MODE "firebase" : le jeu fonctionne en temps réel entre tous les ordinateurs de la classe.
                     Il faut alors remplir le bloc « firebase » ci-dessous (voir le guide d'installation). */
export const CONFIG = {
  MODE: "demo",

  firebase: {
    apiKey: "",
    authDomain: "",
    databaseURL: "",
    projectId: "",
    appId: "",
  },
};
