/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js";
import { SCENE_VICTOIRE, SCENE_FIN, lancerFeuilles } from "./scenes.js";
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
    return; // on attend de savoir quelle équipe a converti la vallée en premier
  }
  const etat = winner === id.teamId ? "victoire" : (equipe.stage >= 5 ? "termine" : "partiel");
  if (etat === affiche) return; affiche = etat;
  const bandeau = $("#bandeau");
  if (etat === "victoire") {
    const nom = equipe.name || id.nom;
    $("#scene").innerHTML = SCENE_VICTOIRE();
    document.fonts.ready.then(() => lancerFeuilles($("#scene svg"), nom));
    bandeau.className = "bandeau or";
    bandeau.innerHTML = `<h1>Objectif zéro carbone atteint !</h1><p>L'équipe « ${esc(nom)} » a converti la première les 5 sites de la vallée de Néovia. La forêt écrit votre nom en lettres de lumière !</p><div class="co2-zero" role="img" aria-label="Émissions de CO₂ de la vallée : 0 %">CO₂ de la vallée <i></i> 0 %</div>`;
  } else {
    $("#scene").innerHTML = SCENE_FIN();
    bandeau.className = "bandeau";
    bandeau.innerHTML = etat === "termine"
      ? `<h1>Bravo, vous avez converti toute la vallée !</h1><p>Vous avez débloqué les 5 sites. Une autre équipe a terminé un peu avant vous : votre réflexion et votre coopération ont été remarquables.</p>`
      : `<h1>Bravo pour votre travail d'équipe !</h1><p>${equipe.stage > 0 ? `Vous avez converti ${equipe.stage} site${equipe.stage > 1 ? "s" : ""} sur 5 de la vallée de Néovia.` : "Vous n'avez pas eu le temps de débloquer un site."} Ce que vous avez cherché ensemble vous servira pour la prochaine fois.</p>`;
  }
}
