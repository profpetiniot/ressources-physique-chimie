/* © 2026 Claude PETINIOT – Tous droits réservés
   RÉGLAGES DU JEU « Mission Néovia 2050 ». C'est le seul fichier à modifier pour brancher le jeu sur le service temps réel.

   MODE "demo"     : le jeu fonctionne sans service externe, mais UNIQUEMENT dans un seul navigateur
                     (utile pour tester seul(e) : plusieurs onglets = plusieurs élèves).
   MODE "firebase" : le jeu fonctionne en temps réel entre tous les appareils de la classe.
                     Il utilise le MÊME projet Firebase que « La chasse au trésor des sciences » ;
                     ses données sont rangées à part, sous la clé « neovia » (à part de la chasse au trésor et de Blackout). */
export const CONFIG = {
  MODE: "firebase",

  firebase: {
    apiKey: "AIzaSyDUPHxZKpoZ4ou2hrnKR8Z58ZfWpwzHK4Y",
    authDomain: "chasse-tresor-6e.firebaseapp.com",
    databaseURL: "https://chasse-tresor-6e-default-rtdb.europe-west1.firebasedatabase.app",
    projectId: "chasse-tresor-6e",
    appId: "1:318780484855:web:029d4842f182128ec537f2",
  },
};
