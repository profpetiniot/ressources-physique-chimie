/* © 2026 Claude PETINIOT – Tous droits réservés
   Mise en scène de « Mission Néovia 2050 » : images 3D calculées avec Blender pour le site (outils/decors_neovia/),
   animées par js/moteur.js. Aucune image de tiers. Animations réduites si l'appareil le demande. */
import { ENIGMES } from "./enigmes.js";
import { Decor, precharger, calme } from "./moteur.js?v=1";
export { precharger, calme };

/* Couleurs des équipes, attribuées dans l'ordre de création (voir common.js). */
export const PALETTE = ["#7fd1a0", "#6fb4ff", "#ffb35c", "#c79bff", "#ff8a7a", "#5fd6d9", "#f2dc6a", "#ff9ecb", "#b4c4d2", "#c3e86b"];

/* image de chaque site (noms donnés dans enigmes.js) → décor animé */
const DECOR = { "maison": "maison", "cheminee": "cheminee", "voiture-electrique": "garage", "terre-assechee": "climat", "buanderie": "buanderie" };
export const decorDuSite = (n) => DECOR[ENIGMES[n - 1].image];
export const DESCRIPTION = {
  accueil: ["La vallée de Néovia dans la brume : une grande ville au bord d'un lac, au pied de montagnes enneigées", "La vallée de Néovia convertie : prairies vertes, air pur, ville au bord du lac et éoliennes sur les crêtes"],
  maison: ["Maison de bois et de verre au milieu d'un jardin desséché, volets baissés", "Maison de bois et de verre au milieu d'un jardin vert, volets relevés, grands arbres et bassin d'eau de pluie"],
  cheminee: ["Centrale thermique au bord d'un lac, haute cheminée rouge et blanche qui rejette un panache de fumée", "Centrale au bord du lac dont la cheminée ne fume plus : ciel dégagé, arbres plantés sur le quai et éoliennes"],
  garage: ["Garage ouvert au soleil levant, voitures à l'arrêt et borne de recharge éteinte au voyant rouge", "Garage au soleil levant, voitures en charge sur des bornes au voyant vert"],
  climat: ["Station météo plantée dans la vase craquelée d'un lac asséché, ville au loin dans la brume", "Station météo au bord d'un lac de nouveau rempli, roseaux verts et ville au loin"],
  buanderie: ["Buanderie d'une maison avec deux machines à hublot anciennes, vue sur une forêt rousse", "Buanderie avec deux machines à hublot neuves, vue sur une forêt verte et des éoliennes"],
};
export function creerDecor(options) {
  const hote = document.querySelector("#decor"); const d = new Decor(hote, options);
  d.decrire = (nom, converti) => { hote.setAttribute("role", "img"); hote.setAttribute("aria-label", DESCRIPTION[nom][converti ? 1 : 0]); };
  window.__decor = d; return d;
}

/* Titre animé : les mots montent un par un (le texte complet reste lisible par les lecteurs d'écran). */
export function titreAnime(el, texte) {
  el.setAttribute("aria-label", texte); el.classList.remove("titre-anime"); void el.offsetWidth;
  el.replaceChildren(...texte.split(" ").flatMap((m, i) => { const s = document.createElement("span"), b = document.createElement("b"); s.className = "mot"; s.setAttribute("aria-hidden", "true"); b.textContent = m; b.style.setProperty("--i", i); s.append(b); return i ? [document.createTextNode(" "), s] : [s]; }));
  el.classList.add("titre-anime");
}
/* Passage d'une page à l'autre : la brume dorée se referme avant de partir. */
export function partir(adresse, remplacer = false) {
  const aller = () => remplacer ? location.replace(adresse) : (location.href = adresse);
  if (calme()) return aller(); document.body.classList.add("sortie"); setTimeout(aller, 850);
}

/* Le nom de l'équipe gagnante s'écrit en grains de lumière, montés de la vallée. */
export function ecrireNom(toile, nom) {
  const texte = String(nom).toUpperCase().slice(0, 24), L = toile.clientWidth, H = toile.clientHeight, r = Math.min(2, devicePixelRatio || 1); if (!L || !H) return;
  toile.width = L * r; toile.height = H * r; const x = toile.getContext("2d"); x.scale(r, r);
  const c = document.createElement("canvas"), y = c.getContext("2d", { willReadFrequently: true }); c.width = L; c.height = H;
  let lignes = [texte], t = Math.min(150, H * .30); const police = (k) => `700 ${k}px Sora, Inter, sans-serif`, large = () => { y.font = police(t); return Math.max(...lignes.map(l => y.measureText(l).width)); };
  if (L < 760 && texte.includes(" ") && texte.length > 9) { const m = texte.split(" "); let i = 1, best = 1, e = 1e9; for (; i < m.length; i++) { const q = Math.abs(m.slice(0, i).join(" ").length - m.slice(i).join(" ").length); if (q < e) { e = q; best = i; } } lignes = [m.slice(0, best).join(" "), m.slice(best).join(" ")]; }
  while (large() > L * .90 && t > 18) t -= 2;
  const cy = (i) => H * .5 + (i - (lignes.length - 1) / 2) * t * 1.14; y.textAlign = "center"; y.textBaseline = "middle"; y.fillStyle = "#fff"; lignes.forEach((l, i) => y.fillText(l, L / 2, cy(i)));
  const dessinerTexte = (a) => { x.globalAlpha = a; x.globalCompositeOperation = "source-over"; x.font = police(t); x.textAlign = "center"; x.textBaseline = "middle"; x.shadowColor = "rgba(255,214,140,.75)"; x.shadowBlur = t * .28; x.fillStyle = "#fffaf0"; lignes.forEach((l, i) => x.fillText(l, L / 2, cy(i))); x.shadowBlur = 0; x.globalAlpha = 1; };
  if (calme()) return dessinerTexte(1);
  const d = y.getImageData(0, 0, L, H).data; let pas = 3, pts; do { pts = []; for (let j = 0; j < H; j += pas) for (let i = 0; i < L; i += pas) if (d[(j * L + i) * 4 + 3] > 130) pts.push([i, j]); pas++; } while (pts.length > 2600);
  const g = pts.map(([a, b]) => ({ a, b, x0: L * (.05 + Math.random() * .9), y0: H * (1.0 + Math.random() * .25), d: Math.random() * 1500 + a / L * 900, s: .7 + Math.random() * 1.3, p: Math.random() * 6.3, c: Math.random() < .45 ? "255,205,120" : Math.random() < .6 ? "190,255,190" : "255,246,224" }));
  const t0 = performance.now(), duree = 2600;
  (function pas_(m) {
    const e = m - t0; x.clearRect(0, 0, L, H); const net = Math.min(1, Math.max(0, (e - 3700) / 1300)); if (net > 0) dessinerTexte(net); x.globalCompositeOperation = "lighter";
    for (const q of g) {
      const k = Math.min(1, Math.max(0, (e - q.d) / duree)), z = 1 - Math.pow(1 - k, 4); if (k <= 0) continue; const o = (1 - z) * 90, sc = .55 + .45 * Math.sin(e / 420 + q.p);
      const px = q.x0 + (q.a - q.x0) * z + Math.sin(e / 700 + q.p) * o * .6, py = q.y0 + (q.b - q.y0) * z + Math.cos(e / 600 + q.p) * o * .4 - net * 0;
      x.fillStyle = `rgba(${q.c},${(.85 * Math.min(1, k * 4) * (1 - net * .94) * sc).toFixed(3)})`; const w = q.s * (1.9 - .7 * z); x.beginPath(); x.arc(px, py, w, 0, 6.3); x.fill();
    }
    requestAnimationFrame(pas_);
  })(t0);
}
