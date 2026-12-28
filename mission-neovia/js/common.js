/* © 2026 Claude PETINIOT – Tous droits réservés
   Fonctions communes : carte de la vallée en direct, chronomètre, messages d'erreur. */
import { PALETTE } from "./scenes.js?v=2";
import { ENIGMES } from "./enigmes.js";
import { VERSION } from "./decors.js?v=1";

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

/* Position des 5 sites sur la vue aérienne de la vallée (en % de l'image). */
const SITES = [[15, 74], [31, 56], [54, 86], [83, 68], [51, 41]];
const CHEMIN = "M15 74 C 17 62, 23 57, 31 56 S 38 84, 54 86 S 78 82, 83 68 S 66 46, 51 41";

/* Le plan de la vallée : une vue aérienne qui verdit autour des sites convertis par l'équipe la plus avancée.
   Chaque équipe a sa couleur et se déplace d'un site à l'autre. Le plan n'affiche jamais les codes ni les réponses. */
export function rendreCarte(conteneur, teams, monId, gagnantId) {
  const liste = classer(teams);
  /* couleur de chaque équipe : par ordre de création, identique sur tous les écrans */
  const ordre = Object.entries(teams || {}).sort((a, b) => (a[1].createdAt || 0) - (b[1].createdAt || 0) || (a[0] < b[0] ? -1 : 1));
  const couleurs = Object.fromEntries(ordre.map(([id], i) => [id, PALETTE[i % PALETTE.length]]));
  const meilleur = Math.min(5, liste.reduce((m, t) => Math.max(m, t.stage || 0), 0));
  let plan = conteneur.querySelector(".plan");
  if (!plan) {      // construit une seule fois : les changements suivants sont animés
    conteneur.innerHTML = `<div class="carte-grille"><div class="plan" role="img"><img src="img/neovia/carte-avant.webp?v=${VERSION}" alt="" decoding="async"><img class="verte" src="img/neovia/carte-apres.webp?v=${VERSION}" alt="" decoding="async">
      <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="trace" d="${CHEMIN}"/></svg><div class="plan-titre"></div>
      ${ENIGMES.map((e, i) => `<div class="repere" data-n="${e.n}" style="left:${SITES[i][0]}%;top:${SITES[i][1]}%"><i>${e.n}</i><span>${esc(e.zone)}<small></small></span></div>`).join("")}<div class="jetons"></div></div>
      <ol class="equipes" aria-label="Avancement des équipes"></ol></div>`;
    plan = conteneur.querySelector(".plan"); void plan.offsetWidth;
  }
  plan.setAttribute("aria-label", `Plan de la vallée de Néovia : ${meilleur} site(s) converti(s) sur 5`);
  plan.dataset.fait = meilleur; for (let i = 1; i <= 5; i++) plan.style.setProperty(`--r${i}`, meilleur >= 5 ? "90%" : i <= meilleur ? "23%" : "0%");
  plan.querySelector(".plan-titre").innerHTML = `Vallée de Néovia <b>${meilleur}<small>/5</small></b> site${meilleur > 1 ? "s" : ""} converti${meilleur > 1 ? "s" : ""}`;
  plan.querySelectorAll(".repere").forEach(r => { const ok = r.dataset.n <= meilleur; r.classList.toggle("ok", ok); r.querySelector("small").textContent = ok ? "converti" : "à convertir"; });
  /* jetons : chaque équipe se tient près du site sur lequel elle travaille */
  const jetons = plan.querySelector(".jetons"), place = {}, vus = new Set();
  liste.forEach(t => {
    const k = Math.min(t.stage || 0, 4), j = place[k] = (place[k] ?? -1) + 1; if (j >= 12) return; vus.add(t.id);
    let e = [...jetons.children].find(x => x.dataset.id === t.id); if (!e) { e = document.createElement("i"); e.dataset.id = t.id; jetons.append(e); }
    const an = -2.7 + j * .46; e.title = t.name; e.className = t.id === monId ? "moi" : ""; e.style.cssText = `--c:${couleurs[t.id]};left:${SITES[k][0]}%;top:${SITES[k][1]}%;--dx:${(Math.cos(an) * 1).toFixed(2)};--dy:${(Math.sin(an) * 1).toFixed(2)}`;
  });
  [...jetons.children].forEach(x => { if (!vus.has(x.dataset.id)) x.remove(); });
  conteneur.querySelector(".equipes").innerHTML = liste.length ? liste.map(t => {
    const k = t.stage || 0;
    return `<li class="${t.id === monId ? "moi" : ""}" style="--c:${couleurs[t.id]}"><span class="pt"></span><div><b>${esc(t.name)}${t.id === gagnantId ? " 🏆" : ""}${t.id === monId ? ` <small class="vous">vous</small>` : ""}</b>
      <small>${k >= 5 ? "vallée convertie !" : `site ${k + 1} en cours`}</small><div class="prog">${[1, 2, 3, 4, 5].map(i => `<span${i <= k ? ' class="ok"' : ""}></span>`).join("")}</div></div><span class="nb">${k}<small>/5</small></span></li>`;
  }).join("") : `<li class="vide">Aucune équipe pour le moment.</li>`;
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
