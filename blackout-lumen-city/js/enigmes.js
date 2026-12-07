/* © 2026 Claude PETINIOT – Tous droits réservés
   Contenu des 5 énigmes de « Blackout sur Lumen City » (4e, électricité, chapitres E1 à E4).
   Les codes ne sont JAMAIS écrits en clair : seule leur empreinte SHA-256 salée est stockée (champ « hash »).
   Chaque énigme a 4 cartes (A, B, C, D) : un élève = une carte. Les 4 cartes sont indispensables. */
import { circuit, resistor, tableauCouleurs, afficheur, lampeEffacee } from "./schemas.js";

export const SEL = "bl26-e";            // « sel » des empreintes (différent de celui de la chasse au trésor)
export const DUREE_PARTIE_MIN = 45;     // durée de la séance de jeu (hors installation et consignes)

export const ENIGMES = [
  /* ───────── 1 · E1 ───────── */
  {
    n: 1, zone: "Centrale solaire", court: "Centrale", chapitres: "E1",
    chiffres: 4, hash: "88138b808044bcccdd2afb311b283f175fbbafe9822a1e8f202386d10b80af12",
    titre: "Le tableau d'éclairage est à moitié éteint",
    histoire: "La centrale solaire alimente le poste de commande, mais son tableau d'éclairage est à moitié éteint. Avant de relancer la centrale, il faut faire l'état exact de l'installation.",
    question: "Faites le bilan de l'installation du poste de commande. Quel est le code à 4 chiffres ?",
    cartes: {
      A: { titre: "Le schéma de l'installation", html:
        `<div class="schema">${circuit({ haut: [["G"]], ecart: 84, branches: [
            [["L", "L1"], ["L", "L2"]],
            [["L", "L3"], ["M", "M1"], ["K", "K1"]],
            [["L", "L4"], ["L", "L5"], ["L", "L6"]],
            [["L", "L7"], ["K", "K2"]]],
            notes: ["Les interrupteurs sont dessinés sans leur état réel."] })}</div>
         <p>Quatre branches sont reliées au générateur G de la centrale.</p>` },
      B: { titre: "Le pupitre de commande", html:
        `<ul class="liste">
          <li>L'interrupteur <b>K1</b> est <b>fermé</b>.</li>
          <li>L'interrupteur <b>K2</b> est <b>ouvert</b>.</li>
          <li>Le moteur <b>M1</b> a été contrôlé : il fonctionne parfaitement.</li></ul>` },
      C: { titre: "Rapport du drone d'inspection", html:
        `<p>« Une seule lampe est grillée dans toute l'installation.</p>
         <p>Elle se trouve dans la branche qui contient <b>3 récepteurs</b>.</p>
         <p>Son numéro n'est <b>ni le plus petit, ni le plus grand</b> de sa branche. »</p>` },
      D: { titre: "La règle du code", html:
        `<p>Le code a 4 chiffres, dans cet ordre :</p>
         <ol class="liste">
          <li>le nombre de <b>lampes allumées</b> ;</li>
          <li>le nombre total de <b>récepteurs</b> du circuit ;</li>
          <li>le nombre de <b>récepteurs à l'arrêt</b> ;</li>
          <li>le <b>numéro</b> de la lampe grillée.</li></ol>` },
    },
    indices: [
      "Un interrupteur ou un générateur est-il un récepteur ?",
      "Dans une branche où les récepteurs sont en série, que devient le reste de la branche si une lampe grille ? Et les autres branches ?",
    ],
  },

  /* ───────── 2 · E2 ───────── */
  {
    n: 2, zone: "Ligne de tramway", court: "Tramway", chapitres: "E2",
    chiffres: 5, hash: "197b0e67fb5f57812700d09b0758c27939d2ffc14426200aca27d17b3934ad65",
    titre: "Les rames sont bloquées sur le viaduc",
    histoire: "Les rames du tramway sont bloquées sur le viaduc. Le circuit de traction a été relevé juste avant la panne, mais les fiches du technicien sont en désordre.",
    question: "Retrouvez l'intensité du courant qui traverse le moteur du tram. Quel est le code à 5 chiffres ?",
    cartes: {
      A: { titre: "Le schéma du circuit de traction", html:
        `<div class="schema">${circuit({ haut: [["K", "K"], ["G"], ["A", "A0"]], branches: [
            [["L", "L1"], ["A", "A1"], ["L", "L2"]],
            [["D"], ["R", "R"], ["A", "A2"]],
            [["M", "moteur du tram"]]] })}</div>
         <p>Les relevés des ampèremètres sont sur les cartes de vos coéquipiers.</p>` },
      B: { titre: "Fiche du technicien : ampèremètre A₀", html:
        `<p>Deux relevés de l'ampèremètre A₀ :</p>
         ${afficheur("A₀", "0,000", "A", "relevé n° 1 : interrupteur K ouvert")}
         ${afficheur("A₀", "0,412", "A", "relevé n° 2 : interrupteur K fermé")}` },
      C: { titre: "Photo de l'écran de l'ampèremètre A₁", html:
        `<p>Relevé pris avec l'interrupteur K fermé :</p>
         ${afficheur("A₁", "0,128", "A", "branché entre les bornes 10A et COM, K fermé")}` },
      D: { titre: "Ampèremètre A₂ et règle du code", html:
        `${afficheur("A₂", "47", "mA", "branché entre les bornes mA et COM, K fermé")}
         <p class="regle"><b>Code</b> = l'intensité du courant dans le <b>moteur du tram</b>, en mA, suivie de l'intensité du courant dans la <b>DEL</b>, en mA.</p>` },
    },
    indices: [
      "Parmi les deux relevés de A₀, lequel correspond au circuit en fonctionnement ?",
      "Le courant de la branche principale se partage entre les branches dérivées. Mettez d'abord toutes les valeurs en mA.",
    ],
  },

  /* ───────── 3 · E3 ───────── */
  {
    n: 3, zone: "Data center", court: "Data center", chapitres: "E3",
    chiffres: 4, hash: "48540c444f78aedd13e06a4fe963ecb0edccdb957ce43f1924e3ef2eabb64ba1",
    titre: "Les serveurs surchauffent",
    histoire: "Les serveurs de la ville surchauffent : le ventilateur de refroidissement ne démarre pas. Pour régler la nouvelle carte de commande, il faut connaître la tension aux bornes de son moteur.",
    question: "Trouvez la tension aux bornes du moteur M du ventilateur. Quel est le code à 4 chiffres ?",
    cartes: {
      A: { titre: "Le schéma du refroidissement", html:
        `<div class="schema">${circuit({ haut: [["G"]], ecart: 100, branches: [
            [["K", "K1"], ["L", "L1"], ["R", "R1"], ["M", "M"]],
            [["D"], ["R", "R2"]]],
            notes: ["L1 : lampe témoin · M : moteur du ventilateur · DEL et R2 : voyant de veille"] })}</div>` },
      B: { titre: "Mesures avec K1 ouvert", html:
        `${afficheur("V", "11,84", "V", "voltmètre aux bornes de K1 (ouvert)")}
         ${afficheur("V", "0,00", "V", "voltmètre aux bornes de L1 (K1 ouvert)")}` },
      C: { titre: "Mesures avec K1 fermé", html:
        `<p>La lampe témoin L1 porte l'indication <b>« 4,2 V ; 180 mA »</b>. Avec K1 fermé, elle <b>brille normalement</b>.</p>
         ${afficheur("V", "3 470", "mV", "voltmètre aux bornes de R1 (K1 fermé)")}` },
      D: { titre: "Voyant de veille et règle du code", html:
        `${afficheur("V", "2,1", "V", "voltmètre aux bornes de la DEL du voyant de veille")}
         <p class="regle"><b>Code</b> = la tension aux bornes du moteur M du ventilateur, <b>en mV</b>.</p>` },
    },
    indices: [
      "Quand un interrupteur est ouvert, quelle tension retrouve-t-on à ses bornes ?",
      "Une lampe qui brille normalement a quelle tension ? Appliquez ensuite la loi d'additivité des tensions à la boucle du ventilateur, en V.",
    ],
  },

  /* ───────── 4 · E4 ───────── */
  {
    n: 4, zone: "Atelier des drones", court: "Drones", chapitres: "E4",
    chiffres: 5, hash: "4fba70718c54dec3037e8e27ce02c840e24d484781230a289f8eaa7901eb905c",
    titre: "La flotte de drones est clouée au sol",
    histoire: "Les drones de surveillance sont cloués au sol. Chacun a besoin d'un résistor de 3,3 kΩ, mais le stock de l'atelier a été mélangé : un seul résistor est utilisable.",
    question: "Trouvez le seul résistor accepté pour réparer les drones. Quel est le code à 5 chiffres ?",
    cartes: {
      A: { titre: "Le bon de commande", html:
        `<p>Il faut un résistor de <b>3,3 kΩ</b>. Il n'est accepté que si sa valeur réelle se trouve <b>dans la fourchette</b> donnée par ses anneaux.</p>
         <div class="resistors">${[["orange", "orange", "rouge", "or"], ["orange", "orange", "rouge", "argent"], ["orange", "orange", "orange", "or"],
           ["orange", "orange", "rouge", "marron"], ["orange", "blanc", "rouge", "or"]].map((a, i) => resistor(a, i + 1)).join("")}</div>` },
      B: { titre: "Mesures à l'ohmmètre (1)", html:
        `<p>Résistors mesurés <b>isolés</b> :</p>
         ${afficheur("n° 1", "3,52", "kΩ")}${afficheur("n° 2", "3 520", "Ω")}${afficheur("n° 3", "33,4", "kΩ")}` },
      C: { titre: "Le code des couleurs", html: tableauCouleurs() },
      D: { titre: "Mesures à l'ohmmètre (2) et règle du code", html:
        `${afficheur("n° 4", "3,31", "kΩ", "mesuré sans le sortir de la carte électronique du drone")}
         ${afficheur("n° 4", "3,25", "kΩ", "mesuré une fois isolé")}
         ${afficheur("n° 5", "3,87", "kΩ", "mesuré isolé")}
         <p class="regle"><b>Code</b> = le numéro du résistor accepté, suivi de la <b>valeur maximale</b> admise pour ce résistor, <b>en Ω</b>.</p>` },
    },
    indices: [
      "Dans quelles conditions une mesure à l'ohmmètre est-elle valable ?",
      "Calculez la fourchette de chaque résistor de 3,3 kΩ avec SA propre tolérance, en ohms.",
    ],
  },

  /* ───────── 5 · synthèse E2 + E3 + E4 ───────── */
  {
    n: 5, zone: "Cœur du réseau", court: "Cœur", chapitres: "E2 · E3 · E4",
    chiffres: 4, hash: "20850262d3646ebebf31107425cfbfcbd72724b0e079fdc16fe4c5be242fea5c",
    titre: "Dernière étape : le cœur du réseau",
    histoire: "Il reste à rallumer le cœur du réseau. La lampe témoin a perdu son résistor de protection, qui a brûlé. Les relevés faits hier soir, quand tout fonctionnait normalement, permettent de retrouver le bon résistor dans le catalogue.",
    question: "Retrouvez le résistor de protection de la lampe témoin. Quel est le code à 4 chiffres ?",
    cartes: {
      A: { titre: "Le schéma du cœur du réseau", html:
        `<div class="schema">${circuit({ haut: [["A", "A0"], ["G"], ["_"]], branches: [
            [["L", "L"], ["R", "R ?"]],
            [["M", "ventilateur"], ["A", 'A<tspan baseline-shift="sub" font-size="11">M</tspan>']]] })}</div>
         ${afficheur("V", "12,0", "V", "voltmètre aux bornes du moteur du ventilateur (hier soir)")}` },
      B: { titre: "La lampe témoin", html:
        `${lampeEffacee()}
         <p>L'intensité est effacée sur le culot. Hier soir, la lampe <b>brillait normalement</b>.</p>
         <p>Pour lire le catalogue de résistors, voici le code des couleurs :</p>
         ${tableauCouleurs()}` },
      C: { titre: "Les ampèremètres (relevés d'hier soir)", html:
        `${afficheur("A₀", "0,47", "A", "branche principale")}${afficheur("A<sub>M</sub>", "220", "mA", "branche du ventilateur")}` },
      D: { titre: "Le catalogue et la règle du code", html:
        `<div class="resistors">${[["orange", "noir", "marron", "or"], ["marron", "bleu", "noir", "or"], ["orange", "bleu", "noir", "or"],
           ["orange", "noir", "noir", "or"], ["rouge", "rouge", "noir", "or"]].map((a, i) => resistor(a, i + 1)).join("")}</div>
         <p class="regle"><b>Code</b> = l'intensité du courant dans le moteur du ventilateur, <b>en mA</b>, suivie du <b>numéro</b> du bon résistor.</p>` },
    },
    indices: [
      "Quelle intensité traverse vraiment la lampe ? A₀ mesure le courant de la branche principale, qui se partage entre les deux branches.",
      "Tension du résistor = tension du générateur − tension de la lampe. Puis R = U_R ÷ I, avec I en ampères.",
    ],
  },
];

export const LETTRES = ["A", "B", "C", "D"];
