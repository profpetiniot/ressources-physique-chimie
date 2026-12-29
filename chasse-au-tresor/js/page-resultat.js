/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js?v=2";
import { SCENE_VICTOIRE, SCENE_FIN, imageZone } from "./scenes.js?v=5";
import { rendreRegate, messageErreur, esc } from "./common.js?v=5";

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
  $("#regate-bloc").classList.remove("cache");
  rendreRegate($("#regate"), teams, id.teamId, winner);
  if (!equipe) return;
  if (equipe.stage >= 5 && !winner && !delaiEcoule) {
    if (!claimed) { claimed = true; B.claimWinner(id.teamId).catch(() => {}); setTimeout(() => { delaiEcoule = true; rendre(); }, 5000); }
    return; // on attend de savoir qui a ouvert le coffre en premier
  }
  const etat = winner === id.teamId ? "victoire" : (equipe.stage >= 5 ? "termine" : "partiel");
  if (etat === affiche) return; affiche = etat;
  const bandeau = $("#bandeau");
  document.body.style.setProperty("--decor", `url("${imageZone(etat === "victoire" ? 5 : 0)}")`);
  if (etat === "victoire") {
    $("#scene").innerHTML = SCENE_VICTOIRE();
    bandeau.className = "bandeau or";
    bandeau.innerHTML = `<h1>BRAVO VOUS AVEZ GAGNÉ&nbsp;!!!</h1><div class="nom-gagnant">${esc(equipe.name || id.nom)}</div><p>Vous avez trouvé le trésor ! L'équipe « ${esc(id.nom)} » arrive la première au coffre. Bravo, les chasseurs de trésor !</p>`;
  } else {
    $("#scene").innerHTML = SCENE_FIN();
    bandeau.className = "bandeau";
    bandeau.innerHTML = etat === "termine"
      ? `<h1>Bravo, vous avez terminé le travail !</h1><p>Vous avez ouvert les 5 portes. Une autre équipe a ouvert le coffre un peu avant vous : votre réflexion et votre coopération ont été remarquables.</p>`
      : `<h1>Bravo pour votre travail d'équipe !</h1><p>${equipe.stage > 0 ? `Vous avez ouvert ${equipe.stage} porte${equipe.stage > 1 ? "s" : ""} sur 5.` : "Vous n'avez pas eu le temps d'ouvrir une porte."} Ce que vous avez cherché ensemble vous servira pour la prochaine fois.</p>`;
  }
}
