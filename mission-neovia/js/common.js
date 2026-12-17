/* © 2026 Claude PETINIOT – Tous droits réservés
   Fonctions communes : carte de la vallée en direct, chronomètre, messages d'erreur. */
import { PALETTE } from "./scenes.js";
const calme = () => typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
import { ENIGMES } from "./enigmes.js";

export const esc = (t) => String(t).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

export function mmss(ms) {
  const s = Math.max(0, Math.round(ms / 1000));
  return `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
}

/* Équipes triées par avancement puis par ordre d'arrivée à leur étape. */
export function classer(teams) {
  return Object.entries(teams || {}).map(([id, t]) => ({ id, ...t }))
    .sort((a, b) => (b.stage - a.stage) || ((a.stamps?.[a.stage] || a.createdAt || 0) - (b.stamps?.[b.stage] || b.createdAt || 0)));
}

/* Position des 5 sites sur la carte de la vallée (viewBox 900 × 520). */
const SITES = [[130, 330], [300, 215], [470, 345], [640, 210], [790, 320]];

/* La carte de la vallée : la vallée verdit jusqu'au site le plus avancé ; chaque équipe a sa couleur et sa ligne de progression.
   Elle n'affiche jamais les codes ni les réponses. */
export function rendreCarte(conteneur, teams, monId, gagnantId) {
  const liste = classer(teams);
  /* couleur de chaque équipe : par ordre de création, identique sur tous les écrans */
  const ordre = Object.entries(teams || {}).sort((a, b) => (a[1].createdAt || 0) - (b[1].createdAt || 0) || (a[0] < b[0] ? -1 : 1));
  const couleurs = Object.fromEntries(ordre.map(([id], i) => [id, PALETTE[i % PALETTE.length]]));
  const couleurEquipe = (t) => couleurs[t.id];
  const meilleur = liste.reduce((m, t) => Math.max(m, t.stage || 0), 0);
  /* frontière entre la vallée verte et la vallée desséchée (en x) */
  const front = meilleur <= 0 ? 0 : meilleur >= 5 ? 900 : (SITES[meilleur - 1][0] + SITES[meilleur][0]) / 2;
  const f = (front / 900).toFixed(3), f2 = front <= 0 ? "0.000" : Math.min(1, +f + .03).toFixed(3);
  let s = `<svg class="carte-svg" viewBox="0 0 900 520" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif" role="img" aria-label="Carte de la vallée de Néovia : ${meilleur} site(s) débloqué(s) sur 5">
   <defs><linearGradient id="cciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe3f7"/><stop offset="1" stop-color="#eef7fb"/></linearGradient>
   <linearGradient id="csol" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${front <= 0 ? "#d4bf8e" : "#3cbf72"}"/><stop offset="${f}" stop-color="${front <= 0 ? "#d4bf8e" : "#79cf7c"}"/><stop offset="${f2}" stop-color="#d4bf8e"/><stop offset="1" stop-color="#c2a676"/></linearGradient>
   <linearGradient id="csol2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${front <= 0 ? "#c8ad7b" : "#2fa862"}"/><stop offset="${f}" stop-color="${front <= 0 ? "#c8ad7b" : "#5fbd6c"}"/><stop offset="${f2}" stop-color="#c8ad7b"/><stop offset="1" stop-color="#b39462"/></linearGradient></defs>
   <rect width="900" height="520" fill="url(#cciel)"/>
   <path d="M0 175 L110 95 L210 150 L320 70 L440 140 L560 80 L670 150 L790 60 L900 120 V520 H0Z" fill="#9fb8c4" opacity=".5"/>
   <path d="M0 255 C150 205 300 270 450 235 C620 195 760 260 900 225 V520 H0Z" fill="url(#csol)"/>
   <path d="M0 400 C190 360 330 420 500 385 C660 350 780 405 900 375 V520 H0Z" fill="url(#csol2)"/>
   <path d="M-10 470 C160 430 300 480 470 452 C640 425 780 470 910 448" fill="none" stroke="#4aa9e0" stroke-width="9" opacity=".75"/>`;
  /* arbres dans la partie verte, craquelures dans la partie sèche */
  [[40, 270], [75, 285], [210, 262], [245, 275], [370, 250], [410, 262], [540, 240], [575, 252], [700, 236], [735, 248], [850, 232]].forEach(([x, y]) => {
    s += x < front ? `<path d="M${x} ${y} l9 -26 l9 26z" fill="#2c8a52"/><rect x="${x + 7.5}" y="${y}" width="3" height="6" fill="#6b4f2a"/>`
                   : `<path d="M${x} ${y + 2} l6 -5 l5 4 l7 -6" fill="none" stroke="#8a6d45" stroke-width="2"/>`;
  });
  /* éoliennes dans la partie verte */
  [[215, 175], [560, 168]].forEach(([x, y]) => {
    if (x < front) s += `<g transform="translate(${x} ${y})"><rect x="-2" y="0" width="4" height="46" fill="#fff" stroke="#9fb8c4"/><g><path d="M0 0 L-3 -24 L3 -24Z M0 0 L21 12 L18 17Z M0 0 L-21 12 L-18 17Z" fill="#fff" stroke="#12324a" stroke-width="1.2"/>${calme() ? "" : '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5s" repeatCount="indefinite"/>'}</g></g>`;
  });
  s += `<path d="${SITES.map(([x, y], i) => (i ? "L" : "M") + x + " " + y).join(" ")}" fill="none" stroke="#12324a" stroke-width="3" stroke-dasharray="8 8" opacity=".45"/>`;
  ENIGMES.forEach((e, i) => {
    const [x, y] = SITES[i], on = meilleur > i;
    s += `<g transform="translate(${x} ${y})"><circle r="30" fill="${on ? "#1f9d5c" : "#ffffff"}" stroke="#12324a" stroke-width="3"/>
     <text y="9" text-anchor="middle" font-size="25" font-weight="800" fill="${on ? "#fff" : "#12324a"}">${e.n}</text>
     <rect x="-92" y="40" width="184" height="44" rx="12" fill="#fff" opacity=".93"/>
     <text y="60" text-anchor="middle" font-size="15" font-weight="700" fill="#12324a">${esc(e.zone)}</text>
     <text y="77" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1.5" fill="${on ? "#1f9d5c" : "#a0743a"}">${on ? "CONVERTI" : "À CONVERTIR"}</text></g>`;
  });
  /* jetons : chaque équipe se tient près du site sur lequel elle travaille */
  const parSite = {};
  liste.forEach(t => { const k = Math.min(t.stage || 0, 4); (parSite[k] ||= []).push(t); });
  Object.entries(parSite).forEach(([k, eqs]) => {
    const [x, y] = SITES[k];
    eqs.slice(0, 12).forEach((t, j) => {
      const c = couleurEquipe(t), ang = -2.6 + j * .45, rx = x + Math.cos(ang) * 46, ry = y + Math.sin(ang) * 46;
      s += `<circle cx="${rx.toFixed(0)}" cy="${ry.toFixed(0)}" r="${t.id === monId ? 10 : 8}" fill="${c}" stroke="${t.id === monId ? "#12324a" : "#fff"}" stroke-width="2.5"><title>${esc(t.name)}</title></circle>`;
    });
  });
  s += `<text x="24" y="38" font-size="20" font-weight="800" fill="#12324a">Vallée de Néovia · ${meilleur} site${meilleur > 1 ? "s" : ""} converti${meilleur > 1 ? "s" : ""} sur 5</text></svg>`;
  const lignes = liste.length ? liste.map(t => {
    const c = couleurEquipe(t), k = t.stage || 0;
    return `<li class="eq${t.id === monId ? " moi" : ""}"><span class="pt" style="background:${c}"></span>
      <div><b>${esc(t.name)}${t.id === gagnantId ? " 🏆" : ""}${t.id === monId ? ` <small class="vous">vous</small>` : ""}</b>
      <small>${k >= 5 ? "vallée convertie !" : `site ${k + 1} en cours`}</small>
      <div class="prog">${[1, 2, 3, 4, 5].map(i => `<span${i <= k ? ` style="background:${c}"` : ""}></span>`).join("")}</div></div><span class="nb">${k}/5</span></li>`;
  }).join("") : `<li class="vide">Aucune équipe pour le moment.</li>`;
  conteneur.innerHTML = `<div class="carte-grille"><div class="carte-plan">${s}</div><ol class="brigades" aria-label="Avancement des équipes">${lignes}</ol></div>`;
}

export function messageErreur(err) {
  const m = String(err && err.message || err);
  if (m.includes("config-firebase-vide")) return "Le jeu n'est pas encore relié au service temps réel : le fichier js/config.js est incomplet.";
  if (m.includes("PERMISSION_DENIED") || m.includes("permission_denied")) return "Accès refusé par la base de données : vérifie les règles de sécurité (voir le guide d'installation).";
  if (m.includes("code-inconnu")) return "Ce code d'équipe n'existe pas. Vérifie les 4 lettres.";
  if (m.includes("operation-not-allowed") || m.includes("admin-restricted")) return "La connexion anonyme n'est pas activée dans Firebase (voir le guide d'installation).";
  if (m.includes("wrong-password") || m.includes("invalid-credential") || m.includes("mauvais-mot-de-passe")) return "Adresse ou mot de passe incorrect.";
  if (m.includes("network") || m.includes("Failed to fetch")) return "Pas de connexion au service. Vérifie le réseau de la salle.";
  return "Une erreur est survenue : " + m;
}

/* Nom d'équipe : 2 à 24 caractères. */
export function nomValide(nom) {
  const n = nom.replace(/\s+/g, " ").trim();
  return n.length >= 2 && n.length <= 24 ? n : null;
}
