/* © 2026 Claude PETINIOT – Tous droits réservés
   Fonctions communes : classement « La régate », chronomètre, messages d'erreur. */
import { bateau, couleurEquipe, imageZone } from "./scenes.js?v=5";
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

/* La régate : une colonne par zone, les voiliers des équipes avancent de colonne en colonne. */
export function rendreRegate(conteneur, teams, monId, gagnantId) {
  const liste = classer(teams);
  const noms = [...ENIGMES.map(e => e.zone), "Le trésor !"];
  let html = `<div class="piste" role="list">`;
  for (let p = 0; p <= 5; p++) {
    const ici = liste.filter(t => t.stage === p).sort((a, b) => (a.stamps?.[p] || a.createdAt || 0) - (b.stamps?.[p] || b.createdAt || 0));
    html += `<div class="station${p === (teams?.[monId]?.stage ?? -1) ? " actuelle" : ""}" role="listitem"><div class="vignette" style="background-image:url('${imageZone(p)}')"></div><h3>${esc(noms[p])}</h3><div class="voile-liste">` +
      (ici.length ? ici.map(t => `<div class="equipe-bateau${t.id === monId ? " moi" : ""}">${bateau(couleurEquipe(t.name || ""), 30)}<span>${esc(t.name)}${t.id === gagnantId ? " 🏆" : ""}</span></div>`).join("") : `<span class="vide">personne</span>`) +
      `</div></div>`;
  }
  conteneur.innerHTML = html + `</div>`;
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

/* Nom d'équipe : 2 à 24 caractères, sans balise. */
export function nomValide(nom) {
  const n = nom.replace(/\s+/g, " ").trim();
  return n.length >= 2 && n.length <= 24 ? n : null;
}
