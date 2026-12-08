/* © 2026 Claude PETINIOT – Tous droits réservés
   Contenu des 5 énigmes de « Mission Néovia 2050 : objectif zéro carbone » (3e : chapitres En1, C1, C2, E1 et E3).
   Les codes ne sont JAMAIS écrits en clair : seule leur empreinte SHA-256 salée est stockée (champ « hash »).
   Chaque énigme a 4 cartes (A, B, C, D) : un élève = une carte. Les 4 cartes sont indispensables.
   Les valeurs numériques sont des données fictives de la vallée de Néovia. */
import { tableau, fiche, plaque, etiquette } from "./schemas.js";

export const SEL = "nv26-e";            // « sel » des empreintes (différent de ceux des deux autres jeux)
export const DUREE_PARTIE_MIN = 45;     // durée de la séance de jeu (hors installation et consignes)

export const ENIGMES = [
  /* ───────── 1 · En1 ───────── */
  {
    n: 1, zone: "Maison du futur", court: "Maison", chapitres: "En1",
    image: "maison", legende: "La maison pilote de Néovia, à l'orée de la forêt",
    chiffres: 5, hash: "9deae97e6f07179511a0c2529030221290eba956b0c503a2d124945cdaacd0d0",
    titre: "Le gestionnaire d'énergie de la maison",
    histoire: "La maison pilote de Néovia teste quatre appareils. Son gestionnaire d'énergie ne garde que les appareils efficaces et veut savoir combien d'énergie les autres gaspillent.",
    question: "Trouvez l'énergie totale « perdue » par les appareils écartés, en joules. Quel est le code à 5 chiffres ?",
    cartes: {
      A: { titre: "Relevé du compteur de chaque appareil", html:
        `<p>Énergie électrique reçue pendant le test :</p>
         ${tableau(["Appareil", "Énergie reçue"], [["Lampe DEL du salon", "40 kJ"], ["Moteur du volet roulant", "15 kJ"], ["Ventilateur de la chambre", "25 kJ"], ["Pompe de l'eau de pluie", "30 kJ"]], [1])}
         <p class="note">Chaque appareil ne reçoit que de l'énergie électrique.</p>` },
      B: { titre: "Capteurs du salon et de la chambre", html:
        `${tableau(["Appareil", "Mesure du capteur"], [["Lampe DEL", "énergie rayonnante émise (lumière) : <b>13,6 kJ</b>"], ["Ventilateur", "énergie thermique dégagée (il chauffe un peu) : <b>8,75 kJ</b>"]])}` },
      C: { titre: "Capteurs du garage et du jardin", html:
        `${tableau(["Appareil", "Mesure du capteur"], [["Moteur du volet roulant", "énergie mécanique fournie (mouvement du volet) : <b>11,25 kJ</b>"], ["Pompe de l'eau de pluie", "énergie thermique dégagée : <b>6 kJ</b>"]])}` },
      D: { titre: "La règle du gestionnaire d'énergie", html:
        `<ul class="liste"><li>Chaque appareil convertit l'énergie électrique reçue en <b>une seule</b> énergie utile et <b>une seule</b> énergie « perdue ».</li>
          <li>Le gestionnaire <b>garde</b> les appareils dont le rendement atteint <b>au moins 70 %</b>. Les autres sont écartés.</li></ul>
         <p class="regle"><b>Code</b> = l'énergie totale « perdue » par les appareils écartés, <b>en joules</b>.</p>` },
    },
    indices: [
      "Faites vos calculs en kJ, puis convertissez le résultat en joules : 1 kJ = 1 000 J.",
      "Énergie reçue = énergie utile + énergie « perdue ». Le rendement est l'énergie utile divisée par l'énergie reçue.",
    ],
  },

  /* ───────── 2 · E1 (+ En1, C1, E3) ───────── */
  {
    n: 2, zone: "Centrale de la vallée", court: "Centrale", chapitres: "E1 · En1 · C1",
    image: "cheminee", legende: "La cheminée de la vieille centrale thermique de la vallée",
    chiffres: 4, hash: "0c5ae9994ea298162cbc4ac3978bfd8a714dac20cca640df900eab76bab1d82f",
    titre: "Quelles centrales garder ?",
    histoire: "La vallée est alimentée par six centrales. Le plan zéro carbone n'en garde que certaines, et le réseau doit savoir quelle puissance restera disponible.",
    question: "Trouvez la puissance totale des centrales gardées. Quel est le code à 4 chiffres ?",
    cartes: {
      A: { titre: "Fiches techniques (1/2)", html:
        `${fiche("Aulne", "Une chaudière y brûle du gaz naturel. La vapeur fait tourner une turbine reliée à un alternateur. Elle produit même sans vent ni soleil.")}
         ${fiche("Bruyère", "Elle ne produit rien la nuit et sa production dépend de la météo. Elle est silencieuse.")}
         ${fiche("Cèdre", "L'eau retenue par un barrage fait tourner une turbine reliée à un alternateur. Sa construction a obligé des habitants à déménager.")}` },
      B: { titre: "Fiches techniques (2/2)", html:
        `${fiche("Daphné", "Elle ne rejette que de la vapeur d'eau, mais elle produit des déchets radioactifs dangereux.")}
         ${fiche("Érable", "Une chaudière y brûle des déchets verts et du bois de la forêt voisine (biomasse). La vapeur fait tourner une turbine reliée à un alternateur.")}
         ${fiche("Frêne", "Son alternateur est entraîné par de grandes pales. Sa production est intermittente et ses pales ne sont pas recyclables.")}` },
      C: { titre: "Puissance de chaque centrale", html:
        `${tableau(["Centrale", "Puissance"], [["Aulne", "800 MW"], ["Bruyère", "140 MW"], ["Cèdre", "1,25 GW"], ["Daphné", "2,6 GW"], ["Érable", "75 000 kW"], ["Frêne", "94 000 kW"]], [1])}` },
      D: { titre: "La décision du conseil", html:
        `<p>On garde <b>uniquement</b> les centrales qui utilisent une source d'énergie <b>renouvelable</b> et dont le fonctionnement <b>ne rejette pas de CO₂</b>.</p>
         <p class="regle"><b>Code</b> = la puissance totale des centrales gardées, <b>en MW</b>.</p>` },
    },
    indices: [
      "Deux centrales sont des pièges : l'une est renouvelable mais rejette du CO₂, l'autre ne rejette pas de CO₂ mais n'est pas renouvelable.",
      "Exprimez toutes les puissances en MW : 1 GW = 1 000 MW et 1 MW = 1 000 kW.",
    ],
  },

  /* ───────── 3 · C1 (+ E3) ───────── */
  {
    n: 3, zone: "Garage électrique", court: "Garage", chapitres: "C1 · E3",
    image: "voiture-electrique", legende: "Une voiture électrique du garage de la vallée",
    chiffres: 5, hash: "f48b0d52ce71e0188a783d53fb84dc67151a85dd4d8274102dfee248a944dfd1",
    titre: "Électrique ou essence ?",
    histoire: "La vallée renouvelle ses véhicules. Le conseil compare l'empreinte carbone, sur 10 ans, d'une voiture électrique (modèle « Volta ») et d'une voiture à essence (modèle « Carbura »). Les valeurs sont des données fictives de la vallée de Néovia.",
    question: "Trouvez l'empreinte carbone du véhicule choisi. Quel est le code à 5 chiffres ?",
    cartes: {
      A: { titre: "À l'usine (en kg équivalent CO₂)", html:
        `${tableau(["Étape", "Volta (électrique)", "Carbura (essence)"], [["Exploitation des ressources (métaux, batterie…)", "2 400 kg", "1 500 kg"], ["Fabrication", "6 800 kg", "4 700 kg"]], [1, 2])}` },
      B: { titre: "Logistique (en kg équivalent CO₂)", html:
        `${tableau(["Étape", "Volta", "Carbura"], [["Transport jusqu'à la vallée", "350 kg", "300 kg"], ["Fin de vie (démontage et recyclage)", "450 kg", "350 kg"]], [1, 2])}
         <p class="pub">Publicité : « La Volta ne rejette aucun CO₂ quand elle roule ! »</p>` },
      C: { titre: "Utilisation (chaque année)", html:
        `<ul class="liste"><li><b>Carbura</b> : la combustion de l'essence rejette <b>1 650 kg</b> équivalent CO₂ par an.</li>
          <li><b>Volta</b> : elle consomme <b>1 800 kWh</b> d'électricité par an pour ses recharges.</li>
          <li>Dans la vallée, produire <b>1 kWh</b> d'électricité rejette <b>0,06 kg</b> équivalent CO₂.</li></ul>` },
      D: { titre: "La règle du conseil", html:
        `<ul class="liste"><li>L'empreinte carbone se calcule sur <b>tout le cycle de vie</b> du véhicule, pour <b>10 ans</b> d'utilisation.</li>
          <li>Le conseil choisit le véhicule qui a la plus petite empreinte carbone.</li></ul>
         <p class="regle"><b>Code</b> = l'empreinte carbone du véhicule choisi, <b>en kg</b> équivalent CO₂.</p>` },
    },
    indices: [
      "Une empreinte carbone compte les cinq étapes du cycle de vie : exploitation des ressources, fabrication, transport, utilisation et fin de vie.",
      "Même si elle ne rejette rien en roulant, la Volta consomme de l'électricité, et sa production rejette du CO₂. Calculez cette part sur 10 ans.",
    ],
  },

  /* ───────── 4 · C2 ───────── */
  {
    n: 4, zone: "Station climat", court: "Climat", chapitres: "C2",
    image: "terre-assechee", legende: "Les sols desséchés de la vallée, aux portes de la ville",
    chiffres: 5, hash: "dd171119acaa14f93b1581e4aaf28c1262a22681a27542561c121889721c5407",
    titre: "Le calculateur de la station climat",
    histoire: "Le calculateur de la station climat explique l'effet de serre aux habitants. Un capteur défectueux a mélangé ses étiquettes et en a ajouté de fausses.",
    question: "Remettez le mécanisme de l'effet de serre en ordre. Quel est le code à 5 chiffres ?",
    cartes: {
      A: { titre: "Étiquettes (1/3)", html:
        `${etiquette(3, "La lumière réchauffe la surface de la Terre.")}
         ${etiquette(4, "Le dioxygène (O₂) de l'air capte l'essentiel du rayonnement infrarouge.")}
         ${etiquette(7, "Les gaz à effet de serre renvoient cette énergie vers la surface de la Terre sous forme de chaleur.")}` },
      B: { titre: "Étiquettes (2/3)", html:
        `${etiquette(6, "La lumière du Soleil traverse l'atmosphère.")}
         ${etiquette(2, "Sans gaz à effet de serre, la température moyenne sur Terre serait de +15 °C.")}
         ${etiquette(1, "Les gaz à effet de serre, surtout la vapeur d'eau et le dioxyde de carbone, captent cette énergie.")}` },
      C: { titre: "Étiquettes (3/3)", html:
        `${etiquette(8, "La surface de la Terre émet à son tour un rayonnement infrarouge vers l'atmosphère.")}
         ${etiquette(9, "Le rayonnement infrarouge traverse toute l'atmosphère sans jamais être retenu.")}
         ${etiquette(5, "L'effet de serre n'existe que depuis 1850, à cause des usines.")}` },
      D: { titre: "Mode d'emploi du calculateur", html:
        `<ul class="liste"><li>Certaines étiquettes sont <b>fausses</b> : écartez-les.</li>
          <li>Rangez les étiquettes <b>vraies</b> dans l'ordre du mécanisme de l'effet de serre, depuis l'arrivée de la lumière du Soleil.</li></ul>
         <p class="regle"><b>Code</b> = les numéros des étiquettes vraies, dans cet ordre, écrits à la suite.</p>` },
    },
    indices: [
      "Quatre étiquettes sont fausses. Vérifiez-les avec le cours : quels sont les gaz à effet de serre ? Quelle serait la température sans effet de serre ? L'effet de serre est-il naturel ?",
      "Suivez le trajet de l'énergie : Soleil, atmosphère, sol, rayonnement infrarouge, gaz à effet de serre, puis retour vers le sol.",
    ],
  },

  /* ───────── 5 · synthèse E3 + En1 ───────── */
  {
    n: 5, zone: "Quartier des économies", court: "Économies", chapitres: "E3 · En1",
    image: "buanderie", legende: "La buanderie de la maison pilote",
    chiffres: 4, hash: "b416eb1c373ae2e1ad5b831e43d7ea12bc14bc553dee73d610cc3e2eac4ec846",
    titre: "Dernière étape : le plan d'économies",
    histoire: "Dernière étape avant le sommet pour le climat : la buanderie de la maison pilote doit montrer combien d'énergie la vallée peut économiser en changeant ses habitudes et ses appareils.",
    question: "Calculez l'énergie électrique économisée en 10 ans. Quel est le code à 4 chiffres ?",
    cartes: {
      A: { titre: "Les plaques signalétiques", html:
        `${plaque("Lave-linge", ["P = 2,6 kW"])}
         ${plaque("Ancien sèche-linge", ["U = 230 V", "I = 9 A", "Rendement : 40 %"])}` },
      B: { titre: "L'utilisation actuelle, chaque semaine", html:
        `<ul class="liste"><li>Lave-linge : <b>4 cycles</b> de <b>1 h 30 min</b>.</li><li>Sèche-linge : <b>3 cycles</b> de <b>2 h</b>.</li></ul>
         <p class="note">On considère que chaque appareil fonctionne à sa puissance nominale pendant tout le cycle.</p>` },
      C: { titre: "Le plan d'économies", html:
        `<ul class="liste"><li><b>Lave-linge</b> : programme éco. Toujours 4 cycles par semaine et la même puissance, mais chaque cycle dure <b>1 h 15 min</b>.</li>
          <li><b>Sèche-linge</b> : remplacé par un modèle neuf de <b>rendement 60 %</b>. Il fournit <b>exactement la même énergie utile</b> que l'ancien pour sécher le linge, avec la même utilisation.</li></ul>` },
      D: { titre: "La demande du conseil", html:
        `<ul class="liste"><li>Calculez l'<b>énergie électrique économisée en 10 ans</b> grâce au plan.</li><li>On compte <b>52 semaines par an</b>.</li></ul>
         <p class="regle"><b>Code</b> = cette énergie <b>en kWh</b>, arrondie à l'unité.</p>` },
    },
    indices: [
      "Calculez la puissance du sèche-linge avec P = U × I, puis l'énergie consommée chaque semaine par chaque appareil, avant et après le plan.",
      "Le nouveau sèche-linge fournit la même énergie utile : énergie utile = rendement × énergie reçue. Calculez l'énergie utile de l'ancien, puis l'énergie reçue par le nouveau.",
    ],
  },
];

export const LETTRES = ["A", "B", "C", "D"];
