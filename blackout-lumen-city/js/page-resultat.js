/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js?v=2";
import { SCENE_VICTOIRE, SCENE_FIN, lancerDrones } from "./scenes.js?v=3";
import { rendreCarte, messageErreur, esc } from "./common.js";

const $ = (s) => document.querySelector(s);
const id = identite.lire();
if (!id) location.replace("index.html");
let B;
try { B = await connecter(); } catch (e) { $("#bandeau").innerHTML = `<p class="alerte erreur">${messageErreur(e)}</p>`; throw e; }
if (B.mode === "demo") $("#bandeau-demo").classList.remove("cache");
$("#h-equipe").textContent = id.nom;

let teams = null, winner, claimed = false, delaiEcoule = false, affiche = "";
B.subscribeTeams(t => { teams = t || {}; rendre(); });
B.subscribeWinner(w => { winner = w || null; rendre(); });

async function rendre() {
  if (teams === null || winner === undefined) return;
  const equipe = teams[id.teamId];
  $("#carte-bloc").classList.remove("cache");
  rendreCarte($("#carte-ville"), teams, id.teamId, winner);
  if (!equipe) return;
  if (equipe.stage >= 5 && !winner && !delaiEcoule) {
    if (!claimed) { claimed = true; B.claimWinner(id.teamId).catch(() => {}); setTimeout(() => { delaiEcoule = true; rendre(); }, 5000); }
    return; // on attend de savoir quelle brigade a rallumé la ville en premier
  }
  const etat = winner === id.teamId ? "victoire" : (equipe.stage >= 5 ? "termine" : "partiel");
  if (etat === affiche) return; affiche = etat;
  const bandeau = $("#bandeau");
  if (etat === "victoire") {
    const nom = equipe.name || id.nom;
    $("#scene").innerHTML = SCENE_VICTOIRE();
    document.fonts.ready.then(() => lancerDrones($("#scene svg"), nom));
    bandeau.className = "bandeau or";
    bandeau.innerHTML = `<h1>Lumen City est sauvée !</h1><p>La brigade « ${esc(nom)} » a rallumé la ville la première. Les drones de la ville écrivent votre nom dans le ciel !</p>`;
  } else {
    $("#scene").innerHTML = SCENE_FIN();
    bandeau.className = "bandeau";
    bandeau.innerHTML = etat === "termine"
      ? `<h1>Bravo, vous avez rallumé toute la ville !</h1><p>Vous avez ouvert les 5 portes. Une autre brigade a terminé un peu avant vous : votre réflexion et votre coopération ont été remarquables.</p>`
      : `<h1>Bravo pour votre travail d'équipe !</h1><p>${equipe.stage > 0 ? `Vous avez ouvert ${equipe.stage} porte${equipe.stage > 1 ? "s" : ""} sur 5 et rallumé ${equipe.stage} secteur${equipe.stage > 1 ? "s" : ""} de Lumen City.` : "Vous n'avez pas eu le temps d'ouvrir une porte."} Ce que vous avez cherché ensemble vous servira pour la prochaine fois.</p>`;
  }
}
