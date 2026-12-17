/* © 2026 Claude PETINIOT – Tous droits réservés
   Illustrations de « Mission Néovia 2050 » : photographies libres de droits fournies par l'enseignant (dossier img/,
   plaque d'immatriculation et logos floutés), carte de la vallée et animations originales en SVG.
   Animations coupées si l'appareil demande « moins d'animations ». */
import { ENIGMES } from "./enigmes.js";

const calme = () => typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
const esc = (t) => String(t).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

/* Couleurs des équipes, attribuées dans l'ordre de création (voir common.js). */
export const PALETTE = ["#1f9d5c", "#2f7fd6", "#e08a1e", "#9b4fd0", "#d64545", "#0f9fa8", "#c2a100", "#e0569b", "#5a6b7d", "#7cb82f"];

/* Cadrage de chaque photo (certaines sont verticales) : point de l'image à garder au centre. */
const CADRAGE = { "maison": "50% 60%", "cheminee": "75% 52%", "voiture-electrique": "50% 74%", "terre-assechee": "50% 55%", "buanderie": "50% 50%", "ville-verte": "50% 55%" };
const DESCRIPTION = {
  "maison": "Maison moderne en bois et brique, au bord d'une forêt de pins",
  "cheminee": "Haute cheminée industrielle rouge et blanche qui rejette un panache de fumée",
  "voiture-electrique": "Petite voiture électrique orange vue de l'arrière, inscription « 100% electric »",
  "terre-assechee": "Sol desséché et craquelé, ville au loin sous un ciel nuageux",
  "buanderie": "Buanderie avec un lave-linge et un sèche-linge à hublot",
  "ville-verte": "Ville dans la brume vue à travers une végétation très verte",
};
export const photo = (nom, classe = "photo") =>
  `<img class="${classe}" src="img/${nom}.webp" alt="${DESCRIPTION[nom]}" style="object-position:${CADRAGE[nom]}" decoding="async">`;

/* Scène de chaque site. */
export const SCENES = Object.fromEntries(ENIGMES.map(e => [e.n, () => photo(e.image)]));

/* Site débloqué : la photo passe au vert et une feuille apparaît. */
export function sceneRallumage(n) {
  const e = ENIGMES[n - 1];
  return `<div class="converti">${photo(e.image)}<div class="converti-voile"></div>
    <svg class="converti-badge" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="54" fill="#1f9d5c"/>
    <path d="M34 82c0-28 20-44 52-46-2 30-20 48-46 48" fill="#fff"/><path d="M36 84c12-14 24-24 38-32" stroke="#1f9d5c" stroke-width="5" fill="none" stroke-linecap="round"/></svg></div>`;
}

export const SCENE_ATTENTE = () => photo("terre-assechee");
export const SCENE_ACCUEIL = () => photo("terre-assechee");

/* Victoire et fin de partie : la ville verte. */
const WJ = 1200, HJ = 700;
const villeVerte = (label, extra = "") => `<svg viewBox="0 0 ${WJ} ${HJ}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${label}">
  <image href="img/ville-verte.webp" x="0" y="0" width="${WJ}" height="${HJ}" preserveAspectRatio="xMidYMid slice"/>${extra}</svg>`;

export const SCENE_VICTOIRE = () => villeVerte("La vallée de Néovia convertie : une ville verte. Des feuilles lumineuses écrivent le nom de l'équipe gagnante.",
  `<defs><filter id="nomlueur" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
   <g class="essaim"></g><g class="nom-equipe"></g>`);
export const SCENE_FIN = () => villeVerte("La vallée de Néovia convertie : une ville verte");

/* Des feuilles lumineuses s'envolent de la forêt et dessinent le nom de l'équipe,
   puis le nom s'affiche en toutes lettres, bien centré, sur un bandeau sombre et lisible. */
export function lancerFeuilles(svg, nom) {
  if (!svg) return;
  const essaim = svg.querySelector(".essaim"), cadre = svg.querySelector(".nom-equipe");
  if (!essaim || !cadre) return;
  const texte = String(nom).toUpperCase().slice(0, 24);
  const reduit = calme();
  const c = document.createElement("canvas"), x = c.getContext("2d");
  let taille = 66;
  const police = (t) => `800 ${t}px Inter, sans-serif`;
  x.font = police(taille);
  while (x.measureText(texte).width > 940 && taille > 26) { taille -= 2; x.font = police(taille); }
  const largeur = Math.ceil(x.measureText(texte).width), cy = 168;
  const L = largeur + 20, Hc = Math.round(taille * 1.3);
  c.width = L; c.height = Hc; x.font = police(taille);
  x.fillStyle = "#000"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(texte, L / 2, Hc / 2);
  const d = x.getImageData(0, 0, L, Hc).data;
  let pas = Math.max(4, Math.round(taille / 16)), pts;
  do {
    pts = [];
    for (let yy = 0; yy < Hc; yy += pas) for (let xx = 0; xx < L; xx += pas) if (d[(yy * L + xx) * 4 + 3] > 140) pts.push([WJ / 2 - L / 2 + xx, cy - Hc / 2 + yy]);
    pas++;
  } while (pts.length > 900);
  pas--;
  const teintes = ["#b8ffcf", "#8ff0b0", "#e2ffd0"];
  essaim.innerHTML = pts.map(([px, py], i) => {
    const sx = 60 + Math.random() * 1080, sy = HJ - 30 - Math.random() * 120, delai = (Math.random() * 1.4).toFixed(2);
    return `<circle r="${(pas * .38).toFixed(1)}" fill="${teintes[i % 3]}" style="--px:${px}px;--py:${py}px;--sx:${(sx - px).toFixed(0)}px;--sy:${(sy - py).toFixed(0)}px;${reduit ? "" : `animation:envol 2.8s ${delai}s cubic-bezier(.2,.7,.2,1) both`}"/>`;
  }).join("");
  /* bandeau : « BRAVO VOUS AVEZ GAGNÉ !!! » puis, juste en dessous, le nom de l'équipe */
  const TITRE = "BRAVO VOUS AVEZ GAGNÉ !!!", tT = 46;
  x.font = police(tT); const lt = Math.ceil(x.measureText(TITRE).width);
  const lb = Math.max(largeur, lt) + 100, haut = 30, bas = cy + Math.round(taille * .75) + 22;
  cadre.innerHTML = `<rect x="${(WJ - lb) / 2}" y="${haut}" width="${lb}" height="${bas - haut}" rx="30" fill="#06261a" fill-opacity=".82" stroke="#8ff0b0" stroke-opacity=".9" stroke-width="2.5"/>
    <text x="${WJ / 2}" y="${haut + 52}" text-anchor="middle" dominant-baseline="central" font-family="Inter, sans-serif" font-weight="800" font-size="${tT}" letter-spacing="1" fill="#8ff0b0">${TITRE}</text>
    <text x="${WJ / 2}" y="${cy}" text-anchor="middle" dominant-baseline="central" font-family="Inter, sans-serif" font-weight="800" font-size="${taille}" letter-spacing="1" fill="#ffffff" filter="url(#nomlueur)">${esc(texte)}</text>`;
  cadre.style.opacity = reduit ? "1" : "0";
  if (!reduit) setTimeout(() => { cadre.style.transition = "opacity 1.2s"; cadre.style.opacity = "1"; essaim.style.transition = "opacity 1.5s"; essaim.style.opacity = ".3"; }, 4300);
}
