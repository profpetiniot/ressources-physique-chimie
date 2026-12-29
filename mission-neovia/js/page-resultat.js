/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js?v=2";
import { creerDecor, ecrireNom, titreAnime } from "./scenes.js?v=2";
import { rendreCarte, messageErreur, esc } from "./common.js?v=2";

const $ = (s) => document.querySelector(s);
const id = identite.lire();
if (!id) location.replace("index.html");
let B;
try { B = await connecter(); } catch (e) { $("#bandeau").innerHTML = `<p class="alerte erreur">${messageErreur(e)}</p>`; throw e; }
if (B.mode === "demo") $("#bandeau-demo").classList.remove("cache");
$("#h-equipe").textContent = id.nom;

const D = creerDecor({ calage: .5 });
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
  const bandeau = $("#bandeau"), scene = $("#scene"), part = Math.min(5, equipe.stage) / 5;
  /* la vallée se convertit sous les yeux de l'équipe, à la mesure de ce qu'elle a débloqué */
  D.decrire("accueil", part >= 1);
  D.poser("accueil", 0).then(() => part > 0 && D.convertir(4200, part)).catch(() => {});
  if (etat === "victoire") {
    const nom = equipe.name || id.nom;
    scene.className = "nom-lumiere"; scene.innerHTML = `<p class="bravo">BRAVO VOUS AVEZ GAGNÉ !!!</p><canvas role="img" aria-label="${esc(nom)}"></canvas>`;
    Promise.all([document.fonts.load("700 80px Sora"), document.fonts.ready]).finally(() => setTimeout(() => ecrireNom(scene.querySelector("canvas"), nom), 1200));
    bandeau.className = "bandeau or";
    bandeau.innerHTML = `<h1>Objectif zéro carbone atteint !</h1><p>L'équipe « ${esc(nom)} » a converti la première les 5 sites de la vallée de Néovia. La vallée écrit votre nom en lettres de lumière !</p><div class="co2-zero" role="img" aria-label="Émissions de CO₂ de la vallée : 0 %">CO₂ de la vallée <i></i> <b>0 %</b></div>`;
  } else {
    scene.className = ""; scene.innerHTML = "";
    bandeau.className = "bandeau entree";
    bandeau.innerHTML = etat === "termine"
      ? `<h1>Bravo, vous avez converti toute la vallée !</h1><p>Vous avez débloqué les 5 sites. Une autre équipe a terminé un peu avant vous : votre réflexion et votre coopération ont été remarquables.</p>`
      : `<h1>Bravo pour votre travail d'équipe !</h1><p>${equipe.stage > 0 ? `Vous avez converti ${equipe.stage} site${equipe.stage > 1 ? "s" : ""} sur 5 de la vallée de Néovia.` : "Vous n'avez pas eu le temps de débloquer un site."} Ce que vous avez cherché ensemble vous servira pour la prochaine fois.</p>`;
    titreAnime(bandeau.querySelector("h1"), bandeau.querySelector("h1").textContent);
  }
}
