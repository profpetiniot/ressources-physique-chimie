/* © 2026 Claude PETINIOT – Tous droits réservés
   Contenu des 5 énigmes. Les codes ne sont JAMAIS écrits en clair : seul leur SHA-256 est stocké (champ « hash »).
   Chaque énigme a 4 cartes (A, B, C, D) : un élève = une carte. */

export const SEL = "ct26-e";           // « sel » utilisé pour calculer les empreintes
export const DUREE_PARTIE_MIN = 45;     // durée de la séance de jeu (hors installation et consignes)

const tableau = (entetes, lignes) =>
  `<table class="tab"><thead><tr>${entetes.map(e => `<th>${e}</th>`).join("")}</tr></thead><tbody>` +
  lignes.map(l => `<tr>${l.map(c => `<td>${c}</td>`).join("")}</tr>`).join("") + `</tbody></table>`;

export const ENIGMES = [
  /* ───────── 1 ───────── */
  {
    n: 1, zone: "La plage de l'épave", chapitres: "A1",
    chiffres: 4, hash: "4e702c1c3da1716b8aaf57b83d1fd69ad1d54d245334f2fca1352381b8ffe4b5",
    histoire: "La tempête a jeté trois caisses du navire sur la plage. Le coffre à 4 casiers qui garde l'entrée de la forêt ne s'ouvre qu'avec le bon code. Chacun de vous a un document différent : mettez-les en commun !",
    question: "Quel est le code à 4 chiffres ?",
    cartes: {
      A: { titre: "Caisse du cuisinier", html:
        `<ul class="liste">
          <li><b>Une casserole</b> : le corps est en inox, la poignée est en bois.</li>
          <li><b>Un bol</b> en porcelaine.</li>
          <li><b>Une gourde</b> en aluminium, avec un bouchon en polyéthylène.</li>
          <li><b>Un torchon</b> en coton.</li></ul>` },
      B: { titre: "Caisse du capitaine", html:
        `<ul class="liste">
          <li><b>Une longue-vue</b> : le tube est en cuivre, la lentille en verre, l'étui en cuir.</li>
          <li><b>Un carnet</b> : les pages sont en papier, la couverture en carton.</li>
          <li><b>Une lanterne</b> : le cadre est en zinc, la vitre en verre, la mèche en coton.</li>
          <li><b>Un pichet</b> en terre cuite.</li></ul>` },
      C: { titre: "Caisse du matelot", html:
        `<ul class="liste">
          <li><b>Un seau</b> en PVC, avec une anse en acier.</li>
          <li><b>Une hache</b> : la lame est en acier, le manche en bois.</li>
          <li><b>Un pull</b> en laine.</li>
          <li><b>Un gobelet</b> en polystyrène.</li></ul>` },
      D: { titre: "Journal de bord : la règle du coffre", html:
        `<p>Le coffre a 4 casiers. On y range des <b>matériaux</b> (pas des objets), selon leur origine :</p>
         ${tableau(["Casier", "Matière issue…"], [
           ["1", "du pétrole"], ["2", "d'un végétal ou d'un animal"],
           ["3", "d'un minerai"], ["4", "de la roche, de la terre, de l'argile ou du sable"]])}
         <p>Chaque matériau n'est rangé <b>qu'une seule fois</b>, même s'il se trouve dans plusieurs objets.</p>
         <p><b>Code</b> = le nombre de matériaux dans le casier 1, puis dans le casier 2, puis 3, puis 4.</p>` },
    },
    indices: [
      "Un objet n'est pas un matériau : on ne range dans les casiers que ce dont les objets sont faits.",
      "Le bois de la casserole et le bois de la hache comptent pour un seul matériau. Fais de même pour le coton, le verre et l'acier.",
    ],
  },

  /* ───────── 2 ───────── */
  {
    n: 2, zone: "La forêt aux lianes", chapitres: "A2",
    chiffres: 4, hash: "e56d3a4a342fde086962b75649d4e0a675a513ab63997ea1321fc406c93c993f",
    histoire: "Pour traverser la forêt, il faut réparer le pont de lianes. Le gardien de la forêt veut savoir si vous savez reconnaître les matériaux grâce à leurs propriétés.",
    question: "Quel est le code à 4 chiffres ?",
    cartes: {
      A: { titre: "Test de l'aimant et liane n° 1", html:
        `<p>On approche un aimant des 6 échantillons du gardien : <b>seul le clou</b> est attiré. Les autres ne sont pas attirés.</p>
         <p><b>Liane n° 1</b> : longueur à vide = 10,5 cm.</p>
         ${tableau(["Masse suspendue (g)", "Longueur en extension (cm)"], [["100", "12,5"], ["200", "16,5"], ["300", "21,3"]])}` },
      B: { titre: "Test de la lampe et liane n° 2", html:
        `<p>Dans le montage avec une lampe, la lampe brille avec les échantillons <b>n° 1, 2, 4 et 5</b>. Elle ne brille pas avec les n° 3 et 6.</p>
         <p><b>Liane n° 2</b> : longueur à vide = 6,6 cm.</p>
         ${tableau(["Masse suspendue (g)", "Longueur en extension (cm)"], [["100", "9,3"], ["200", "14,5"], ["300", "21,1"]])}` },
      C: { titre: "Le plateau du gardien", html:
        `<p>Les 6 échantillons posés sur le plateau :</p>
         ${tableau(["N°", "Échantillon"], [["1", "un clou en acier"], ["2", "un fil de cuivre"], ["3", "un morceau de verre"],
           ["4", "de l'eau de mer"], ["5", "une pièce d'aluminium"], ["6", "un morceau de bois"]])}` },
      D: { titre: "Consignes du gardien", html:
        `<p>L'<b>allongement</b> d'une liane = longueur en extension − longueur à vide.</p>
         <p><b>Code</b> en trois parties, écrites les unes après les autres :</p>
         <ol class="liste"><li>le <b>numéro</b> de l'échantillon attiré par l'aimant (1 chiffre) ;</li>
         <li>le <b>nombre d'échantillons conducteurs</b> (1 chiffre) ;</li>
         <li>la <b>différence entre les allongements</b> des deux lianes pour une masse de 300 g, en cm, multipliée par 10 (2 chiffres). Exemple : une différence de 2,5 cm s'écrit 25.</li></ol>` },
    },
    indices: [
      "Compare des allongements, pas des longueurs : calcule d'abord l'allongement de chaque liane pour 300 g.",
      "Relis la remarque de ton cours sur l'eau : un conducteur n'est pas forcément un métal.",
    ],
  },

  /* ───────── 3 ───────── */
  {
    n: 3, zone: "Le volcan et ses creusets", chapitres: "A3",
    chiffres: 5, hash: "65fb13178470945989c084381b440c40f47ac6bdadcfffc586a6525550a9f2eb",
    histoire: "Le volcan chauffe trois creusets. Un seul dosage de chaleur ouvre la porte de la grotte : il faut savoir dans quel état se trouve chaque corps pur.",
    question: "Quel est le code à 5 chiffres ?",
    cartes: {
      A: { titre: "Tableau du grimoire", html:
        `<p>Températures de changement d'état de quelques corps purs :</p>
         ${tableau(["Corps pur", "Fusion / solidification", "Vaporisation / liquéfaction"], [
           ["Eau", "0 °C", "100 °C"], ["Alcool", "−114 °C", "78 °C"], ["Fer", "1538 °C", "2861 °C"]])}` },
      B: { titre: "Qui se cache dans les creusets ?", html:
        `<ul class="liste">
          <li><b>Creuset 1</b> : un corps pur qui se solidifie à −114 °C.</li>
          <li><b>Creuset 2</b> : un corps pur qui entre en fusion à 1538 °C.</li>
          <li><b>Creuset 3</b> : un corps pur qui bout à 100 °C.</li></ul>` },
      C: { titre: "Les thermomètres", html:
        `<p>Température actuelle de chaque creuset :</p>
         ${tableau(["Creuset", "Température"], [["1", "−120 °C"], ["2", "1700 °C"], ["3", "130 °C"]])}
         <p><b>Clé des états :</b> solide = 1 ; liquide = 2 ; gaz = 3.</p>` },
      D: { titre: "L'ampoule scellée", html:
        `<p>Le creuset 3 est une <b>ampoule en verre scellée</b> (fermée : rien ne peut s'échapper). Elle contient 36 g d'eau liquide à 20 °C. On la chauffe jusqu'à 130 °C : toute l'eau devient gaz.</p>
         <p><b>Code</b> = l'état du creuset 1, puis du creuset 2, puis du creuset 3 (3 chiffres), puis la <b>masse de gaz</b> dans l'ampoule, en grammes (2 chiffres).</p>` },
    },
    indices: [
      "Cherche d'abord quel corps pur se trouve dans chaque creuset, grâce à sa température de changement d'état.",
      "Quand un corps change d'état, sa masse ne change pas. Un gaz enfermé dans une ampoule scellée a bien une masse.",
    ],
  },

  /* ───────── 4 ───────── */
  {
    n: 4, zone: "La grotte aux deux flacons", chapitres: "A3",
    chiffres: 5, hash: "75c0c1b22b733d0a34a7cda0a37c3a51860c2cbc73e8b2ee05d4a476974ba483",
    histoire: "Dans la grotte glaciale, deux flacons refroidissent. Leurs étiquettes sont effacées. Un seul des deux flacons garde le secret de la porte : à vous de le trouver.",
    question: "Quel est le code à 5 chiffres ?",
    cartes: {
      A: { titre: "Flacon BLEU : début du relevé", html:
        `<p>Température relevée toutes les 30 secondes :</p>
         ${tableau(["Temps (s)", "Température (°C)"], [["0", "20"], ["30", "14"], ["60", "9"], ["90", "4"], ["120", "0"]])}` },
      B: { titre: "Flacon BLEU : suite du relevé", html:
        `<p>Température relevée toutes les 30 secondes :</p>
         ${tableau(["Temps (s)", "Température (°C)"], [["150", "0"], ["180", "0"], ["210", "0"], ["240", "0"], ["270", "−3"], ["300", "−7"], ["330", "−10"]])}` },
      C: { titre: "Flacon ROUGE : le relevé", html:
        `<p>Température relevée toutes les 30 secondes :</p>
         ${tableau(["Temps (s)", "Température (°C)"], [["0", "20"], ["30", "14"], ["60", "9"], ["90", "3"], ["120", "−1"], ["150", "−4"],
           ["180", "−6"], ["210", "−8"], ["240", "−9"], ["270", "−10"]])}` },
      D: { titre: "Le mot du sorcier", html:
        `<p>Un flacon contient 40 g d'<b>eau pure</b>. L'autre contient 40 g d'eau dans laquelle on a <b>dissous 10 g de sel</b>.</p>
         <p>La <b>durée du palier</b> = instant du dernier relevé du palier − instant du premier relevé du palier.</p>
         <p><b>Code</b> : la durée du palier du flacon qui en a un, en secondes (3 chiffres), puis la masse du contenu du flacon qui n'a pas de palier, en grammes (2 chiffres).</p>` },
    },
    indices: [
      "Regarde sur quel flacon la température s'arrête de baisser pendant un moment. Pour le voir en entier, rassemblez les deux parties du relevé bleu.",
      "Quand le sel se dissout dans l'eau, il n'a pas disparu : il est toujours dans le flacon.",
    ],
  },

  /* ───────── 5 ───────── */
  {
    n: 5, zone: "La crique du trésor", chapitres: "B1",
    chiffres: 4, hash: "36040ed5248fe18b288e8a19ef676aee6b8408abb0c47db7f44a217949603cf0",
    histoire: "Le coffre est devant vous ! Mais le capitaine y a mêlé des pièces fausses. Seules les vraies pièces d'or ouvrent le cadenas final.",
    question: "Quel est le code final à 4 chiffres ?",
    cartes: {
      A: { titre: "La balance", html:
        `<p>Masse de chaque pièce :</p>
         ${tableau(["Pièce", "Masse"], [["1", "0,0386 kg"], ["2", "1560 cg"], ["3", "57,9 g"], ["4", "14 200 mg"], ["5", "96 500 mg"], ["6", "21,0 g"]])}` },
      B: { titre: "L'éprouvette", html:
        `<p>Chaque pièce est plongée dans une éprouvette contenant de l'eau :</p>
         ${tableau(["Pièce", "Volume d'eau avant (mL)", "Volume d'eau après (mL)"], [["1", "50", "52"], ["2", "60", "62"], ["3", "40", "43"],
           ["4", "70", "72"], ["5", "30", "35"], ["6", "80", "82"]])}` },
      C: { titre: "Le carnet de l'orfèvre", html:
        `<p>Masse volumique, notée ρ = m ÷ V :</p>
         ${tableau(["Matériau", "ρ (g/cm³)"], [["Or", "19,3"], ["Argent", "10,5"], ["Cuivre", "8,9"], ["Zinc", "7,1"], ["Fer", "7,8"], ["Aluminium", "2,7"]])}
         <p>Pour un solide : V = V₂ − V₁, et 1 mL = 1 cm³.</p>` },
      D: { titre: "Le cadenas", html:
        `<p>Une seule pièce est <b>attirée par l'aimant</b>.</p>
         <p><b>Code</b> = les numéros des <b>pièces en or</b>, dans l'ordre croissant (3 chiffres), puis le numéro de la pièce attirée par l'aimant (1 chiffre).</p>` },
    },
    indices: [
      "Convertis d'abord toutes les masses en grammes, puis calcule le volume de chaque pièce.",
      "Une pièce dont la masse volumique est de 7,8 g/cm³ ne peut pas être en or. Quel matériau a cette masse volumique ?",
    ],
  },
];

export const LETTRES = ["A", "B", "C", "D"];
