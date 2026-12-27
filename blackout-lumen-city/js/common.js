/* © 2026 Claude PETINIOT – Tous droits réservés
   Fonctions communes : carte de la ville en direct, chronomètre, messages d'erreur. */
import { PALETTE } from "./scenes.js?v=3";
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

/* Position des 5 secteurs sur la carte (viewBox 900 × 560). */
const SECTEURS = [[160, 150], [390, 250], [660, 140], [720, 390], [440, 420]];
const LIENS = [[0, 1], [1, 2], [2, 3], [3, 4], [1, 4]];
const hexa = (r) => `M0 ${-r} L${r * .87} ${-r / 2} L${r * .87} ${r / 2} L0 ${r} L${-r * .87} ${r / 2} L${-r * .87} ${-r / 2}Z`;

/* La carte de la ville : un secteur s'allume dès qu'une équipe l'a rallumé ; chaque équipe a sa couleur et sa ligne de progression.
   Elle n'affiche jamais les codes ni les réponses. */
export function rendreCarte(conteneur, teams, monId, gagnantId) {
  const liste = classer(teams);
  /* couleur de chaque brigade : par ordre de création, identique sur tous les écrans */
  const ordre = Object.entries(teams || {}).sort((a, b) => (a[1].createdAt || 0) - (b[1].createdAt || 0) || (a[0] < b[0] ? -1 : 1));
  const couleurs = Object.fromEntries(ordre.map(([id], i) => [id, PALETTE[i % PALETTE.length]]));
  const couleurEquipe = (t) => couleurs[t.id];
  const meilleur = liste.reduce((m, t) => Math.max(m, t.stage || 0), 0);
  let s = `<svg class="carte-svg" viewBox="0 0 900 560" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif" role="img" aria-label="Carte de Lumen City : ${meilleur} secteur(s) rallumé(s) sur 5">
   <defs><filter id="cgl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
   <radialGradient id="cfond" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#14205a"/><stop offset="1" stop-color="#050b1c"/></radialGradient>
   <pattern id="cgrille" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#3cf0ff" stroke-opacity=".07"/></pattern></defs>
   <rect width="900" height="560" fill="url(#cfond)"/><rect width="900" height="560" fill="url(#cgrille)"/>
   <path d="M0 470 C200 420 300 540 520 490 S800 430 900 470 V510 C780 495 640 545 520 545 S220 480 0 515Z" fill="#0b2a55" opacity=".8"/>`;
  LIENS.forEach(([a, b]) => {
    const [ax, ay] = SECTEURS[a], [bx, by] = SECTEURS[b], mx = (ax + bx) / 2, on = meilleur > Math.max(a, b), d = `M${ax} ${ay} L${mx} ${ay} L${mx} ${by} L${bx} ${by}`;
    s += `<path d="${d}" fill="none" stroke="${on ? "#5dffb0" : "#8a5cff"}" stroke-width="${on ? 3 : 1.6}" opacity="${on ? 1 : .45}" ${on ? "" : 'stroke-dasharray="6 6"'}/>`;
    if (on) s += `<path d="${d}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="14 106" class="flux" filter="url(#cgl)"/>`;
  });
  ENIGMES.forEach((e, i) => {
    const [x, y] = SECTEURS[i], on = meilleur > i, col = on ? "#5dffb0" : (i === 4 ? "#ff3df2" : "#8a5cff");
    s += `<g transform="translate(${x} ${y})">${on ? `<circle r="70" fill="#5dffb0" opacity=".12"/>` : ""}
     <path d="${hexa(46)}" fill="${on ? "#0e3b37" : "#0d1738"}" stroke="${col}" stroke-width="2.5" ${on ? 'filter="url(#cgl)"' : ""}/>
     <text y="9" text-anchor="middle" font-size="26" font-weight="800" fill="${on ? "#5dffb0" : "#6f82b3"}">${e.n}</text>
     <text y="70" text-anchor="middle" font-size="16" font-weight="700" fill="${on ? "#e8fff4" : "#9fb0d6"}">${esc(e.zone)}</text>
     <text y="88" text-anchor="middle" font-size="11" letter-spacing="2" fill="${on ? "#5dffb0" : "#5a6c99"}">${on ? "RALLUMÉ" : "HORS TENSION"}</text></g>`;
  });
  // jetons : chaque équipe se tient près du secteur qu'elle est en train de rallumer
  const parSecteur = {};
  liste.forEach(t => { const k = Math.min(t.stage || 0, 4); (parSecteur[k] ||= []).push(t); });
  Object.entries(parSecteur).forEach(([k, eqs]) => {
    const [x, y] = SECTEURS[k];
    eqs.slice(0, 12).forEach((t, j) => {
      const c = couleurEquipe(t), ang = -2.4 + j * .42, rx = x + Math.cos(ang) * 64, ry = y + Math.sin(ang) * 64;
      s += `<circle cx="${rx.toFixed(0)}" cy="${ry.toFixed(0)}" r="${t.id === monId ? 10 : 8}" fill="${c}" stroke="${t.id === monId ? "#fff" : "#050b1c"}" stroke-width="2.5" filter="url(#cgl)"><title>${esc(t.name)}</title></circle>`;
    });
  });
  s += `<text x="28" y="40" font-size="14" letter-spacing="3" fill="#3cf0ff" font-family="JetBrains Mono, monospace">RÉSEAU DE LUMEN CITY · ${meilleur} SECTEUR${meilleur > 1 ? "S" : ""} SUR 5</text></svg>`;
  const lignes = liste.length ? liste.map(t => {
    const c = couleurEquipe(t), k = t.stage || 0;
    return `<li class="eq${t.id === monId ? " moi" : ""}"><span class="pt" style="background:${c};box-shadow:0 0 10px ${c}"></span>
      <div><b>${esc(t.name)}${t.id === gagnantId ? " 🏆" : ""}${t.id === monId ? ` <small class="vous">vous</small>` : ""}</b>
      <small>${k >= 5 ? "ville rallumée !" : `porte ${k + 1} en cours`}</small>
      <div class="prog">${[1, 2, 3, 4, 5].map(i => `<span${i <= k ? ` style="background:${c}"` : ""}></span>`).join("")}</div></div><span class="nb">${k}/5</span></li>`;
  }).join("") : `<li class="vide">Aucune brigade pour le moment.</li>`;
  conteneur.innerHTML = `<div class="carte-grille"><div class="carte-plan">${s}</div><ol class="brigades" aria-label="Avancement des brigades">${lignes}</ol></div>`;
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
