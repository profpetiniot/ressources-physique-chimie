/* © 2026 Claude PETINIOT – Tous droits réservés
   Dessine la classification périodique (données : elements.js, styles : classification.css).
   tableauPeriodique(conteneur, surClic) : une case = un bouton ; Z en haut à gauche, A en haut à droite. */
const FAMILLES = {
  nm: "Non-métaux", al: "Métaux alcalins", at: "Métaux alcalino-terreux", tr: "Métaux de transition",
  mp: "Métaux pauvres", ha: "Halogènes", gr: "Gaz rares", la: "Lanthanides", ac: "Actinides"
};
const ETATS = { s: "solide", l: "liquide", g: "gazeux", i: "inconnu (atomes produits en trop petit nombre)" };
const ELEM = ELEMENTS.map(e => ({ z: e[0], s: e[1], nom: e[2], a: e[3], fam: e[4], etat: e[5], artif: !!e[6] }));

/* place d'un élément : [ligne, colonne] ; lignes 8 et 9 = lanthanides et actinides */
function placeElement(z) {
  if (z === 1) return [1, 1];
  if (z === 2) return [1, 18];
  if (z <= 10) return [2, z <= 4 ? z - 2 : z + 8];
  if (z <= 18) return [3, z <= 12 ? z - 10 : z];
  if (z <= 36) return [4, z - 18];
  if (z <= 54) return [5, z - 36];
  if (z <= 57) return [6, z - 54];
  if (z <= 71) return [8, z - 58 + 4];
  if (z <= 86) return [6, z - 68];
  if (z <= 89) return [7, z - 86];
  if (z <= 103) return [9, z - 90 + 4];
  return [7, z - 100];
}

function tableauPeriodique(conteneur, surClic) {
  const g = document.createElement("div");
  g.className = "cp-grille";
  const lab = (txt, l, c, cls) => {
    const d = document.createElement("div");
    d.className = "cp-lab " + cls;
    d.textContent = txt;
    d.setAttribute("aria-hidden", "true");
    d.style.gridRow = l;
    d.style.gridColumn = c;
    g.appendChild(d);
  };
  for (let c = 1; c <= 18; c++) lab(c, 1, c + 1, "cp-col");
  for (let l = 1; l <= 7; l++) lab(l, l + 1, 1, "cp-lig");
  const cases = {};
  ELEM.forEach(e => {
    const [l, c] = placeElement(e.z);
    const b = document.createElement("button");
    b.type = "button";
    b.className = "cp-case f-" + e.fam + " e-" + e.etat + (e.artif ? " artif" : "");
    b.style.gridRow = l <= 7 ? l + 1 : l + 2;
    b.style.gridColumn = c + 1;
    b.innerHTML = '<span class="cp-z">' + e.z + '</span><span class="cp-a">' + e.a + '</span>' +
      '<span class="cp-s">' + e.s + '</span><span class="cp-n">' + e.nom + '</span>';
    b.setAttribute("aria-label", e.nom + ", symbole " + e.s + ", numéro atomique " + e.z + ", nombre de masse " + e.a);
    b.addEventListener("click", () => surClic(e, b));
    g.appendChild(b);
    cases[e.z] = b;
  });
  lab("", 9, "1 / -1", "cp-espace");
  lab("Lanthanides (ligne 6) →", 10, "2 / 5", "cp-renvoi");
  lab("Actinides (ligne 7) →", 11, "2 / 5", "cp-renvoi");
  conteneur.innerHTML = "";
  conteneur.appendChild(g);
  return cases;
}
