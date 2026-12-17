/* © 2026 Claude PETINIOT – Tous droits réservés
   Petits gabarits HTML pour les cartes des énigmes : tableaux de données, fiches, plaques signalétiques, étiquettes. */

/* Tableau de données. entetes : liste de titres ; lignes : liste de listes. Les colonnes « v » (valeurs) sont alignées à droite. */
export function tableau(entetes, lignes, valeurs = []) {
  const cls = (j) => (valeurs.includes(j) ? ' class="v"' : "");
  return `<table class="tab"><thead><tr>${entetes.map((t, j) => `<th${cls(j)}>${t}</th>`).join("")}</tr></thead>
    <tbody>${lignes.map(l => `<tr>${l.map((c, j) => `<td${cls(j)}>${c}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
}

/* Fiche technique d'une centrale (site 2). */
export const fiche = (nom, texte) => `<div class="fiche"><b>Centrale ${nom}</b><p>${texte}</p></div>`;

/* Plaque signalétique d'un appareil (site 5). */
export const plaque = (appareil, lignes) =>
  `<div class="plaque"><span class="plaque-nom">${appareil}</span>${lignes.map(l => `<span class="plaque-l">${l}</span>`).join("")}</div>`;

/* Étiquette numérotée de la station climat (site 4). */
export const etiquette = (num, texte) => `<div class="etiquette"><span class="etiq-num">${num}</span><span>${texte}</span></div>`;

/* Affichage d'un relevé chiffré, façon écran de mesure. */
export const afficheur = (nom, valeur, unite, detail = "") =>
  `<div class="lcd"><span class="lcd-nom">${nom}</span><span class="lcd-val">${valeur}</span><span class="lcd-unite">${unite}</span>${detail ? `<span class="lcd-detail">${detail}</span>` : ""}</div>`;
