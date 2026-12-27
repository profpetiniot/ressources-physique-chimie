/* © 2026 Claude PETINIOT – Tous droits réservés
   Lumen City de nuit : images 3D originales (img/nuit/, calculées par outils/decors_lumen/) animées en SVG,
   puis la ville verte au lever du jour pour la victoire. Animations coupées si « moins d'animations » est demandé. */
import { REPERES } from "./decors.js?v=1";

const W = 1200, H = 700, IMG = "img/nuit/", V = "?v=1";
let compteur = 0;
const calme = () => typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
const graine = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;
const n1 = (v) => Math.round(v * 10) / 10;
/* Projection de la caméra des rendus : point (x, distance, hauteur) en mètres → point de l'image. */
const proj = (x, d, z) => [600 + 800 * x / d, 462 - 800 * (z - 7) / d];

/* Couleur stable d'une équipe, tirée de son nom. */
export const PALETTE = ["#3cf0ff", "#ff3df2", "#ffb13c", "#5dffb0", "#8a5cff", "#ff6b6b", "#ffe14d", "#4da3ff", "#c6ff4d", "#ff9de6"];
export function couleurEquipe(nom) {
  let h = 0; for (const c of String(nom)) h = (h * 31 + c.codePointAt(0)) >>> 0;
  return PALETTE[h % PALETTE.length];
}

const image = (nom, x = 0, y = 0, w = W, h = H, extra = "") => `<image href="${IMG}${nom}.webp${V}" x="${n1(x)}" y="${n1(y)}" width="${n1(w)}" height="${n1(h)}" preserveAspectRatio="none" ${extra}/>`;
const style = (o) => `style="${Object.entries(o).map(([k, v]) => `${k}:${v}`).join(";")}"`;

function defs(p) {
  const radial = (id, c, o = 1) => `<radialGradient id="${p}${id}"><stop offset="0" stop-color="${c}" stop-opacity="${o}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`;
  const lineaire = (id, x2, y2, stops) => `<linearGradient id="${p}${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join("")}</linearGradient>`;
  return `<defs>${radial("cyan", "#4ff3ff")}${radial("mag", "#ff4fd8")}${radial("rouge", "#ff4356")}${radial("blanc", "#ffffff")}${radial("fumee", "#b9c2e8", .55)}
  ${lineaire("faisceau", 0, 1, [[0, "#7fdcff", 0], [1, "#7fdcff", .30]])}${lineaire("cone", 0, 1, [[0, "#6ff6ff", .45], [1, "#6ff6ff", 0]])}
  ${lineaire("trainee", 1, 0, [[0, "#ffffff", 0], [1, "#aef6ff", .9]])}${lineaire("reflet", 1, 0, [[0, "#ffffff", 0], [.5, "#ffffff", .75], [1, "#ffffff", 0]])}</defs>`;
}

/* ───── éléments communs : ciel, feux, projecteurs, véhicules, enseignes, particules ───── */
function ciel(p, d, r, allumes) {
  let s = d.ciel.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="${n1(1 + r() * 1.3)}" fill="#fff" class="vl-etoile" ${style({ "animation-delay": `-${n1(r() * 5)}s`, "animation-duration": `${n1(2 + r() * 3.5)}s` })}/>`).join("");
  s += `<g class="vl-filante"><path d="M0 0 L90 0" stroke="url(#${p}trainee)" stroke-width="2.4" stroke-linecap="round"/></g>`;
  if (allumes > 0) [[235, 1], [985, -1]].forEach(([x, sens], i) => {
    if (i < allumes) s += `<g transform="translate(${x} 480)" class="vl-fusion"><g class="vl-projecteur" ${style({ "animation-delay": `-${i * 3.7}s`, "--a": `${sens * -4}deg`, "--b": `${sens * 24}deg` })}><path d="M-5 0 L-48 -500 H48 L5 0Z" fill="url(#${p}faisceau)"/></g></g>`;
  });
  return s;
}
const feux = (p, d, r) => d.balises.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="9" fill="url(#${p}rouge)" class="vl-balise" ${style({ "animation-delay": `-${n1(r() * 2.4)}s` })}/>`).join("");

/* un véhicule volant qui traverse le ciel (sens +1 : vers la droite) */
function volant(p, nom, y, echelle, duree, sens, retard) {
  const [, , w0, h0] = REPERES.objets[nom], w = w0 * echelle, h = h0 * echelle;
  const trainee = `<rect x="${n1(sens > 0 ? -w * 1.35 : w * .35)}" y="${n1(-h * .06)}" width="${n1(w)}" height="${n1(2.6 * echelle + .6)}" rx="2" fill="url(#${p}trainee)" ${sens > 0 ? "" : `transform="rotate(180 ${n1(w * .85)} ${n1(-h * .06 + (2.6 * echelle + .6) / 2)})"`} opacity=".7"/>`;
  return `<g transform="translate(0 ${y})"><g class="vl-vol" ${style({ "--a": `${sens > 0 ? -180 : 1380}px`, "--b": `${sens > 0 ? 1380 : -180}px`, "animation-duration": `${duree}s`, "animation-delay": `-${retard}s` })}><g class="vl-flotte">${trainee}${image(nom, -w / 2, -h / 2, w, h)}</g></g></g>`;
}
function trafic(p, allumes) {
  let s = "";
  if (allumes === 0) return volant(p, "ronde-off", 215, .62, 30, 1, 9);
  s += volant(p, "volant1-on", 128, .66, 15, 1, 4);
  if (allumes >= 2) s += volant(p, "volant2-on", 262, .46, 21, -1, 8);
  if (allumes >= 4) s += volant(p, "volant1-on", 318, .30, 27, 1, 19);
  return s;
}
/* enseignes : un secteur coupé tente de redémarrer ; en ville alimentée, un néon grésille de temps en temps */
function enseignes(d, porte, sur) {
  return d.enseignes.map(([x, y, w, h, c, sec], i) => {
    if (!sur && sec === porte) return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="5" fill="${c}" class="vl-gresille vl-fusion" ${style({ "animation-delay": `-${(i * 1.7) % 4}s` })}/>`;
    if (sur && i % 7 === 3) return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="5" fill="#0a0d24" class="vl-panne" ${style({ "animation-delay": `-${i % 5}s` })}/>`;
    return "";
  }).join("");
}
function particules(p, r, n) {
  let s = "";
  for (let i = 0; i < n; i++) s += `<circle cx="${Math.round(r() * W)}" cy="${Math.round(430 + r() * 250)}" r="${n1(3 + r() * 5)}" fill="url(#${p}${i % 2 ? "cyan" : "mag"})" class="vl-monte" ${style({ "animation-delay": `-${n1(r() * 9)}s`, "animation-duration": `${n1(7 + r() * 6)}s` })}/>`;
  return `<g class="vl-fusion">${s}</g>`;
}
/* cartouche d'information, lisible sur l'image */
function cartouche(x, y, texte, couleur, centre = false, classe = "") {
  const w = texte.length * 12.1 + 32, x0 = centre ? x - w / 2 : x;
  return `<g class="${classe}"><rect x="${n1(x0)}" y="${y - 23}" width="${n1(w)}" height="37" rx="11" fill="#060a22" fill-opacity=".82" stroke="${couleur}" stroke-opacity=".85" stroke-width="1.5"/><text x="${n1(x0 + w / 2)}" y="${y + 2}" text-anchor="middle" fill="${couleur}" font-family="JetBrains Mono, monospace" font-weight="700" font-size="20">${texte}</text></g>`;
}

/* ───── les cinq installations du premier plan ───── */
const INSTALLATIONS = {
  1(p, d, r, on) { // centrale solaire : reflets sur les panneaux, courant dans les câbles, onduleur
    const { panneaux, ecran: [ex, ey], cables } = d.infos, pts = (a) => a.map(([x, y]) => `${n1(x)},${n1(y)}`).join(" ");
    let s = "";
    if (on) {
      s += `<clipPath id="${p}pv">${panneaux.map(a => `<polygon points="${pts(a)}"/>`).join("")}</clipPath><g clip-path="url(#${p}pv)" class="vl-fusion"><g class="vl-reflet"><path d="M180 500 h90 l-70 140 h-90Z" fill="url(#${p}reflet)"/></g></g>`;
      s += `<polyline points="${pts(cables)}" fill="none" stroke="#eaffff" stroke-width="4" stroke-linecap="round" stroke-dasharray="16 58" class="vl-courant"/>`;
      for (let i = 0; i < 22; i++) s += `<circle cx="${Math.round(260 + r() * 390)}" cy="${Math.round(520 + r() * 90)}" r="${n1(2 + r() * 3)}" fill="url(#${p}cyan)" class="vl-monte vl-fusion" ${style({ "animation-delay": `-${n1(r() * 4)}s`, "animation-duration": `${n1(2.5 + r() * 2)}s` })}/>`;
    }
    s += on ? `<text x="${n1(ex)}" y="${n1(ey + 5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="14" fill="#03261a">EN LIGNE</text>`
      : `<text x="${n1(ex)}" y="${n1(ey + 5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="12.5" fill="#ff6b7d" class="vl-alerte">HORS LIGNE</text>`;
    return s;
  },
  2(p, d, r, on) { // viaduc : la rame circule quand le courant revient
    const [x, y, w, h] = REPERES.objets[on ? "rame-on" : "rame-off"];
    if (on) return `<g class="vl-tram">${image("rame-on", x, y, w, h)}</g>`;
    return image("rame-off", x, y, w, h) + `<circle cx="${n1(x + w / 2)}" cy="${n1(y + 6)}" r="30" fill="url(#${p}rouge)" class="vl-alerte"/>` +
      cartouche(600, n1(y - 10), "RAME À L'ARRÊT", "#ff6b7d", true, "vl-alerte");
  },
  3(p, d, r, on) { // data center : ventilateurs, voyants, température
    const nom = on ? "pales-on" : "pales-off", [bx, by, w, h] = REPERES.objets[nom];
    const [, hub] = proj(0, 35.35, 9.25);
    let s = d.infos.ventilos.map(([cx, cy], i) => `<g transform="translate(${n1(cx)} ${n1(cy)})"><g class="${on ? "vl-helice" : ""}" ${on ? style({ "animation-delay": `-${i * .13}s` }) : ""}>${image(nom, bx - 600, by - hub, w, h)}</g></g>`).join("");
    if (on) {
      for (let i = 0; i < 34; i++) s += `<rect x="${Math.round(396 + r() * 400)}" y="${Math.round(505 + r() * 92)}" width="9" height="3" rx="1" fill="#f2ffff" class="vl-etoile" ${style({ "animation-delay": `-${n1(r() * 2)}s`, "animation-duration": `${n1(.5 + r() * 1.3)}s` })}/>`;
      d.infos.ventilos.forEach(([cx, cy], i) => { for (let k = 0; k < 3; k++) s += `<path d="M${n1(cx - 22 + k * 22)} ${n1(cy - 48)} q10 -16 0 -32 q-10 -16 0 -32" fill="none" stroke="#aef8ff" stroke-width="2.4" stroke-linecap="round" class="vl-air" ${style({ "animation-delay": `-${(i + k * .7) * .4}s` })}/>`; });
    } else {
      d.infos.ventilos.forEach(([cx, cy], i) => { for (let k = 0; k < 4; k++) s += `<circle cx="${n1(cx + (r() - .5) * 30)}" cy="${n1(cy - 30)}" r="${n1(22 + r() * 16)}" fill="url(#${p}fumee)" class="vl-fumee" ${style({ "animation-delay": `-${n1(k * 1.1 + i * .5)}s` })}/>`; });
      s += `<circle cx="392" cy="478" r="46" fill="url(#${p}rouge)" class="vl-alerte vl-fusion"/><circle cx="808" cy="478" r="46" fill="url(#${p}rouge)" class="vl-alerte vl-fusion"/>`;
    }
    return s + cartouche(600, 646, on ? "REFROIDISSEMENT OK · 21 °C" : "ALERTE TEMPÉRATURE", on ? "#5dffb0" : "#ff6b7d", true, on ? "" : "vl-alerte");
  },
  4(p, d, r, on) { // atelier : les drones décollent quand le courant revient
    const nom = on ? "drone-on" : "drone-off", [bx, by, w, h] = REPERES.objets[nom];
    const [, yc] = proj(0, 35, 2.3);
    const vols = [[345, 322], [505, 270], [705, 292], [858, 338]];
    return d.infos.places.map(([x, y], i) => {
      const img = image(nom, bx - 600, by - yc, w, h);
      if (!on) return `<g transform="translate(${n1(x)} ${n1(y + 25)}) scale(.78)">${img}</g>`;
      const [vx, vy] = vols[i];
      return `<g transform="translate(${vx} ${vy})"><g class="vl-envol" ${style({ "--dx": `${n1(x - vx)}px`, "--dy": `${n1(y + 25 - vy)}px`, "animation-delay": `${n1(.25 + i * .28)}s` })}><g class="vl-flotte" ${style({ "animation-delay": `-${i * .6}s` })}><path d="M-12 14 L-52 150 H52 L12 14Z" fill="url(#${p}cone)" class="vl-fusion"/>${img}</g></g></g>`;
    }).join("");
  },
  5(p, d, r, on) { // cœur du réseau : réacteur, faisceau vers la grande flèche
    const [cx, cy] = d.infos.noyau, [sx, sy] = d.infos.sommet;
    if (!on) return `<circle cx="${n1(cx)}" cy="${n1(cy)}" r="85" fill="url(#${p}rouge)" class="vl-coeur vl-fusion"/>` + cartouche(600, 646, "CŒUR DU RÉSEAU HORS TENSION", "#ff6b7d", true, "vl-alerte");
    let s = `<g class="vl-fusion"><circle cx="${n1(cx)}" cy="${n1(cy)}" r="135" fill="url(#${p}cyan)" class="vl-pulse" opacity=".75"/>` +
      `<path d="M${n1(cx)} ${n1(cy - 46)} L${n1(sx)} ${n1(sy)}" stroke="#8ff8ff" stroke-width="12" opacity=".35" class="vl-pulse"/>` +
      `<path d="M${n1(cx)} ${n1(cy - 46)} L${n1(sx)} ${n1(sy)}" stroke="#ffffff" stroke-width="3.5" stroke-dasharray="26 34" class="vl-courant" stroke-linecap="round"/></g>`;
    for (let i = 0; i < 3; i++) s += `<ellipse cx="${n1(sx)}" cy="${n1(sy + 6)}" rx="90" ry="26" fill="none" stroke="#bffcff" stroke-width="2.5" class="vl-onde" ${style({ "transform-origin": `${n1(sx)}px ${n1(sy + 6)}px`, "animation-delay": `-${i}s` })}/>`;
    [[26, "#ff7ae0"], [-26, "#7ff6ff"]].forEach(([a, c], i) => {
      const chemin = `M${n1(cx - 118)} ${n1(cy)} a118 34 0 1 0 236 0 a118 34 0 1 0 -236 0`;
      s += `<g transform="rotate(${a} ${n1(cx)} ${n1(cy)})"><path d="${chemin}" fill="none" stroke="${c}" stroke-width="2" opacity=".75"/><circle r="7" fill="url(#${p}blanc)" ${calme() ? `cx="${n1(cx - 118)}" cy="${n1(cy)}"` : ""}>${calme() ? "" : `<animateMotion dur="${1.9 + i * .5}s" repeatCount="indefinite" path="${chemin}"/>`}</circle></g>`;
    });
    return s + cartouche(600, 646, "CŒUR DU RÉSEAU EN LIGNE", "#5dffb0", true);
  },
};
const CENTRES = { 1: [470, 590], 2: [600, 520], 3: [600, 520], 4: [600, 510], 5: [600, 490] };

/* Toutes les couches d'un état (image de fond + animations). */
function couches(p, nom, porte, allumes, sur) {
  const d = REPERES.etats[nom], r = graine(31 + porte * 7 + (sur ? 1 : 0));
  let s = image(nom) + ciel(p, d, r, allumes) + feux(p, d, r) + enseignes(d, porte, sur) + trafic(p, allumes);
  if (porte) s += INSTALLATIONS[porte](p, d, r, sur);
  return s + particules(p, r, 4 + allumes * 4);
}
const cadre = (contenu, label, hauteur = H, calage = "xMidYMax") => `<svg viewBox="0 0 ${W} ${hauteur}" preserveAspectRatio="${calage} slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${label}" class="vl-scene">${contenu}</svg>`;
const precharger = (...noms) => { if (typeof Image === "function") noms.forEach(n => { new Image().src = `${IMG}${n}.webp${V}`; }); };

/* Scènes des 5 portes : le secteur à rallumer est au premier plan, les secteurs précédents sont rallumés. */
function scenePorte(n) {
  const p = "v" + (++compteur) + "-";
  precharger(`p${n}-on`, ...(n < 5 ? [`p${n + 1}-off`] : []));
  return cadre(defs(p) + couches(p, `p${n}-off`, n, n - 1, false) + cartouche(24, 672, `SECTEUR ${n} · PUISSANCE 0 %`, "#3cf0ff"),
    `Lumen City : secteur ${n} dans le noir, ${n - 1} secteur(s) rallumé(s) sur 5`);
}
export const SCENES = { 1: () => scenePorte(1), 2: () => scenePorte(2), 3: () => scenePorte(3), 4: () => scenePorte(4), 5: () => scenePorte(5) };

/* « Secteur rallumé » : la lumière revient en cercle depuis l'installation. */
export function sceneRallumage(n) {
  const a = "v" + (++compteur) + "-", b = "v" + (++compteur) + "-", [x, y] = CENTRES[n];
  const fin = couches(b, `p${n}-on`, n, n, true);
  const label = `Lumen City : le secteur ${n} se rallume`;
  const chip = cartouche(24, 672, `SECTEUR ${n} · PUISSANCE 100 %`, "#5dffb0");
  if (calme()) return cadre(defs(b) + fin + chip, label);
  const anim = (att, de, vers) => `<animate attributeName="${att}" from="${de}" to="${vers}" begin="0.35s" dur="1.5s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".45 0 .35 1"/>`;
  return cadre(defs(a) + defs(b) + couches(a, `p${n}-off`, n, n - 1, false) +
    `<clipPath id="${b}onde"><circle cx="${x}" cy="${y}" r="0">${anim("r", 0, 1100)}</circle></clipPath><g clip-path="url(#${b}onde)">${fin}</g>` +
    `<circle cx="${x}" cy="${y}" r="0" fill="none" stroke="#dffcff" stroke-width="9">${anim("r", 0, 1100)}${anim("stroke-opacity", 1, 0)}</circle>` + chip, label);
}

function sceneVille(hud) {
  const p = "v" + (++compteur) + "-";
  precharger("p1-off");
  return cadre(defs(p) + couches(p, "accueil", 0, 0, false) + (hud ? cartouche(24, 142, "RÉSEAU · 0/5 SECTEURS", "#3cf0ff") : ""), "Lumen City plongée dans le noir : aucun secteur n'est rallumé", 640, "xMidYMid");   // bannière large : on garde le ciel et les tours
}
export const SCENE_ATTENTE = () => sceneVille(true);
export const SCENE_ACCUEIL = () => sceneVille(false);

/* Victoire et fin de partie : la ville verte de jour (image img/lumen-city-jour.jpg, fournie par l'enseignant). */
const WJ = 1200, HJ = 673;   // proportions de l'image (740 × 415)
const villeJour = (label, extra = "") => `<svg viewBox="0 0 ${WJ} ${HJ}" preserveAspectRatio="xMidYMin slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${label}">
  <image href="img/lumen-city-jour.jpg" x="0" y="0" width="${WJ}" height="${HJ}" preserveAspectRatio="xMidYMid slice"/>${extra}</svg>`;

export const SCENE_VICTOIRE = () => villeJour("Lumen City rallumée, en plein jour : des drones lumineux écrivent le nom de la brigade gagnante",
  `<defs><filter id="nomlueur" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
   <g class="essaim"></g><g class="nom-equipe"></g>`);
export const SCENE_FIN = () => villeJour("Lumen City rallumée, en plein jour");

/* Spectacle de drones : des points lumineux partent du sol et dessinent le nom de la brigade,
   puis le nom s'affiche en toutes lettres, bien centré, sur un bandeau lisible. */
export function lancerDrones(svg, nom) {
  if (!svg) return;
  const essaim = svg.querySelector(".essaim"), cadre = svg.querySelector(".nom-equipe");
  if (!essaim || !cadre) return;
  const texte = String(nom).toUpperCase().slice(0, 24);
  const reduit = calme();
  // taille du texte : la plus grande possible dans 980 unités de large
  const c = document.createElement("canvas"), x = c.getContext("2d");
  let taille = 62;
  const police = (t) => `800 ${t}px Inter, sans-serif`;
  x.font = police(taille);
  while (x.measureText(texte).width > 900 && taille > 26) { taille -= 2; x.font = police(taille); }
  const largeur = Math.ceil(x.measureText(texte).width), cy = 168;
  // points des drones : grille régulière sur les lettres (aucun trou aléatoire)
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
  essaim.innerHTML = pts.map(([px, py]) => {
    const sx = 100 + Math.random() * 1000, sy = HJ - 20 - Math.random() * 60, delai = (Math.random() * 1.4).toFixed(2);
    return `<circle r="${(pas * .36).toFixed(1)}" fill="#bff8ff" style="--px:${px}px;--py:${py}px;--sx:${(sx - px).toFixed(0)}px;--sy:${(sy - py).toFixed(0)}px;${reduit ? "" : `animation:envol 2.8s ${delai}s cubic-bezier(.2,.7,.2,1) both`}"/>`;
  }).join("");
  // le nom en toutes lettres, centré, sur un bandeau sombre : il apparaît quand les drones sont en place
  /* bandeau : « BRAVO VOUS AVEZ GAGNÉ !!! » puis, juste en dessous, le nom de la brigade */
  const TITRE = "BRAVO VOUS AVEZ GAGNÉ !!!", tT = 46;
  x.font = police(tT); const lt = Math.ceil(x.measureText(TITRE).width);
  const lb = Math.max(largeur, lt) + 100, haut = 30, bas = cy + Math.round(taille * .75) + 22;
  cadre.innerHTML = `<rect x="${(WJ - lb) / 2}" y="${haut}" width="${lb}" height="${bas - haut}" rx="30" fill="#071230" fill-opacity=".8" stroke="#3cf0ff" stroke-opacity=".8" stroke-width="2"/>
    <text x="${WJ / 2}" y="${haut + 52}" text-anchor="middle" dominant-baseline="central" font-family="Inter, sans-serif" font-weight="800" font-size="${tT}" letter-spacing="1" fill="#3cf0ff">${TITRE}</text>
    <text x="${WJ / 2}" y="${cy}" text-anchor="middle" dominant-baseline="central" font-family="Inter, sans-serif" font-weight="800" font-size="${taille}" letter-spacing="1" fill="#ffffff" filter="url(#nomlueur)">${texte.replace(/[&<>"']/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]))}</text>`;
  cadre.style.opacity = reduit ? "1" : "0";
  if (!reduit) setTimeout(() => { cadre.style.transition = "opacity 1.2s"; cadre.style.opacity = "1"; essaim.style.transition = "opacity 1.5s"; essaim.style.opacity = ".35"; }, 4300);
}
