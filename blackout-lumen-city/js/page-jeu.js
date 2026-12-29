/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js?v=2";
import { ENIGMES, SEL } from "./enigmes.js";
import { SCENES, SCENE_ATTENTE, sceneRallumage } from "./scenes.js?v=3";
import { tailleEquipe, cartesDe } from "./repartition.js?v=1";
import { sha256 } from "./sha256.js";
import { rendreCarte, mmss, messageErreur, esc } from "./common.js";

const $ = (s) => document.querySelector(s);
const id = identite.lire();
if (!id || !id.lettre) { location.replace("index.html"); throw new Error("pas-d-identite"); }

const erreur = (m) => { const e = $("#erreur"); e.textContent = m || ""; e.classList.toggle("cache", !m); };
let B;
try { B = await connecter(); } catch (e) { erreur(messageErreur(e)); throw e; }
if (B.mode === "demo") $("#bandeau-demo").classList.remove("cache");

$("#h-equipe").textContent = id.nom; $("#h-lettre").textContent = id.lettre; $("#h-code").textContent = id.code;
$("#scene-attente").innerHTML = SCENE_ATTENTE();

/* Les 5 voyants de portes dans la barre du haut. */
function majPortes(stage) {
  $("#portes").innerHTML = ENIGMES.map(e => `<span class="porte${e.n <= stage ? " ok" : e.n === stage + 1 ? " ici" : ""}" title="Porte ${e.n} : ${esc(e.zone)}">${e.n}</span>`).join("");
}

/* Les cartes du joueur (une ou deux selon le nombre de joueurs). */
const taille = tailleEquipe(id.teamId);
function rendreCartes(n) {
  const cartes = cartesDe(n, id.lettre, taille).map(l => ENIGMES[n - 1].cartes[l]), deux = cartes.length > 1;
  const reste = deux ? "les deux autres" : "les trois autres", qui = taille === 2 ? "L'autre élève de la brigade a" : "Les autres élèves de la brigade ont";
  $("#documents").classList.toggle("deux", deux); $("#documents").scrollTop = 0;
  $("#documents").innerHTML = cartes.map((c, i) => `<article class="panneau carte-joueur" aria-labelledby="doc-${i}">
    <header><div class="sceau">${esc(id.lettre)}</div><div>${deux ? `<p class="numero">Carte ${i + 1} sur 2</p>` : ""}<h3 id="doc-${i}">${c.titre}</h3>
      ${i ? "" : `<p class="consigne">${deux ? "Vous avez deux cartes." : "Cette carte est la vôtre."} ${qui} ${reste}.</p>`}</div></header>
    <div class="contenu">${c.html}</div></article>`).join("");
}

let teams = null, game = null, gagnant = null, affichee = 0, verrouJusqu = 0, erreurs = 0, vusIndices = {}, tempsEcoule = false, envoi = false, finale = false;

B.subscribeTeams((t) => { teams = t || {}; rendre(); });
B.subscribeGame((g) => { game = g || { state: "waiting" }; rendre(); });
B.subscribeWinner((w) => { gagnant = w || null; rendre(); });

function voile(html, ms) {
  $("#voile-boite").innerHTML = html; $("#voile").classList.remove("cache");
  return new Promise(r => setTimeout(() => { if (ms) $("#voile").classList.add("cache"); r(); }, ms || 0));
}

async function rendre() {
  if (teams === null || game === null) return;
  const equipe = teams[id.teamId];
  if (!equipe) {
    $("#attente").classList.add("cache"); $("#partie").classList.add("cache");
    return voile(`<h2>Cette brigade n'existe plus</h2><p>La partie a été réinitialisée par ton professeur.</p><a class="btn" href="index.html?nouvelle=1">Revenir à l'accueil</a>`);
  }
  $("#carte-bloc").classList.remove("cache");
  rendreCarte($("#carte-ville"), teams, id.teamId, gagnant);
  majPortes(equipe.stage);

  if (finale) return;
  if (equipe.stage >= 5 && affichee === 5) {   // dernière porte : le cœur du réseau se rallume avant le résultat
    finale = true;
    await voile(`<div class="rallume">${sceneRallumage(5)}</div><h2>Secteur 5 rallumé !</h2><p>${esc(ENIGMES[4].zone)} : toute la ville a retrouvé l'énergie !</p>`, 3200);
    return location.replace("resultat.html");
  }
  if (game.state === "ended" || equipe.stage >= 5) return location.replace("resultat.html");
  if (game.state !== "running") { $("#attente").classList.remove("cache"); $("#partie").classList.add("cache"); return; }
  $("#attente").classList.add("cache"); $("#partie").classList.remove("cache");

  const n = equipe.stage + 1;
  if (n !== affichee) {
    const ancienne = affichee; affichee = n;
    if (ancienne !== 0) await voile(`<div class="rallume">${sceneRallumage(n - 1)}</div><h2>Secteur ${n - 1} rallumé !</h2><p>${esc(ENIGMES[n - 2].zone)} : l'énergie circule à nouveau. Direction : <b>${esc(ENIGMES[n - 1].zone)}</b>.</p>`, 2600);
    afficherEnigme(n);
  }
  majIndices(equipe, n);
}

function afficherEnigme(n) {
  affichee = n; erreurs = 0; verrouJusqu = 0;
  const e = ENIGMES[n - 1];
  $("#scene-zone").innerHTML = SCENES[n]();
  $("#zone-info").textContent = `Porte ${n} sur 5 · ${e.zone} · ${e.chapitres}`;
  $("#zone-titre").textContent = e.titre;
  $("#histoire").textContent = e.histoire;
  $("#question").textContent = e.question;
  rendreCartes(n);
  $("#message").textContent = ""; $("#message").className = "message";
  const zone = $("#chiffres"); zone.innerHTML = "";
  for (let i = 0; i < e.chiffres; i++) {
    const inp = document.createElement("input");
    inp.inputMode = "numeric"; inp.maxLength = 1; inp.autocomplete = "off"; inp.setAttribute("aria-label", `Chiffre ${i + 1} sur ${e.chiffres}`);
    zone.appendChild(inp);
  }
  zone.firstChild.focus({ preventScroll: true });
  window.scrollTo(0, 0);   // nouvelle porte : on commence par voir l'image
  $("#liste-indices").innerHTML = ""; $("#btn-indice").classList.remove("cache");
  delete vusIndices[n];
}

/* Saisie du code : un chiffre par case, déplacement automatique, collage possible. */
$("#chiffres").addEventListener("input", (ev) => {
  const cases = [...$("#chiffres").children], i = cases.indexOf(ev.target);
  ev.target.value = ev.target.value.replace(/\D/g, "").slice(-1);
  if (ev.target.value && cases[i + 1]) cases[i + 1].focus();
});
$("#chiffres").addEventListener("keydown", (ev) => {
  const cases = [...$("#chiffres").children], i = cases.indexOf(ev.target);
  if (ev.key === "Backspace" && !ev.target.value && cases[i - 1]) { cases[i - 1].focus(); cases[i - 1].value = ""; }
  if (ev.key === "ArrowLeft" && cases[i - 1]) cases[i - 1].focus();
  if (ev.key === "ArrowRight" && cases[i + 1]) cases[i + 1].focus();
});
$("#chiffres").addEventListener("paste", (ev) => {
  const t = (ev.clipboardData.getData("text") || "").replace(/\D/g, ""); if (!t) return; ev.preventDefault();
  [...$("#chiffres").children].forEach((c, i) => { c.value = t[i] || ""; });
});

function message(texte, type = "") { const m = $("#message"); m.textContent = texte; m.className = "message " + type; }

$("#form-code").addEventListener("submit", async (ev) => {
  ev.preventDefault();
  if (tempsEcoule || Date.now() < verrouJusqu) return;
  const n = affichee, e = ENIGMES[n - 1];
  const code = [...$("#chiffres").children].map(c => c.value).join("");
  if (code.length !== e.chiffres) return message(`Il faut écrire ${e.chiffres} chiffres.`, "ko");
  if (sha256(`${SEL}${n}-${code}`) === e.hash) {
    message("C'est le bon code !", "ok"); envoi = true;
    try { await B.completeStage(id.teamId, n); } catch (err) { envoi = false; return message(messageErreur(err), "ko"); }
    envoi = false;
  } else {
    erreurs++;
    const z = $("#chiffres"); z.classList.remove("secoue"); void z.offsetWidth; z.classList.add("secoue");
    if (erreurs >= 3) { verrouJusqu = Date.now() + 30000 * (erreurs - 2); message("Ce n'est pas le bon code. Relisez bien tous les documents avant de réessayer.", "ko"); majBouton(); }
    else message(`Ce n'est pas le bon code. Il reste ${3 - erreurs} essai${3 - erreurs > 1 ? "s" : ""} avant une pause.`, "ko");
  }
});

/* Indices partagés par l'équipe : chaque indice impose une minute de réflexion. */
function majIndices(equipe, n) {
  const nb = (equipe.hints && equipe.hints[n]) || 0, e = ENIGMES[n - 1];
  if (vusIndices[n] === undefined) vusIndices[n] = nb;
  else if (nb > vusIndices[n]) { verrouJusqu = Math.max(verrouJusqu, Date.now() + 60000); vusIndices[n] = nb; majBouton(); }
  $("#liste-indices").innerHTML = e.indices.slice(0, nb).map((t, i) => `<div class="indice"><b>Indice ${i + 1} :</b> ${esc(t)}</div>`).join("");
  const bouton = $("#btn-indice");
  bouton.classList.toggle("cache", nb >= 2); bouton.textContent = `Demander l'indice ${nb + 1} (1 minute de réflexion)`;
}
$("#btn-indice").addEventListener("click", async () => {
  const equipe = teams[id.teamId], n = affichee, nb = (equipe.hints && equipe.hints[n]) || 0;
  if (nb < 2) { try { await B.openHint(id.teamId, n, nb + 1); } catch (err) { message(messageErreur(err), "ko"); } }
});

/* Bouton « Ouvrir la porte » : bloqué pendant une pause (3 erreurs ou indice). */
function majBouton() {
  const bouton = $("#valider"), reste = verrouJusqu - Date.now();
  if (affichee && !tempsEcoule) {
    bouton.disabled = envoi || reste > 0;
    bouton.textContent = reste > 0 ? `Pause : ${Math.ceil(reste / 1000)} s` : "Ouvrir la porte";
  }
}

/* Chronomètre et pauses (toutes les demi-secondes) */
setInterval(() => {
  majBouton();
  const chrono = $("#chrono");
  if (game && game.state === "running" && game.startedAt) {
    chrono.classList.remove("cache");
    const restant = game.startedAt + (game.durationMin || 45) * 60000 - B.serverNow();
    chrono.textContent = mmss(restant); chrono.classList.toggle("urgent", restant < 60000);
    $("#batterie").style.setProperty("--niveau", Math.max(0, Math.min(1, restant / ((game.durationMin || 45) * 60000))));
    if (restant <= 0 && !tempsEcoule && teams && teams[id.teamId] && teams[id.teamId].stage < 5) {
      tempsEcoule = true;
      voile(`<h2>Les batteries de secours sont vides !</h2><p>Le temps est écoulé. Bravo pour votre travail d'équipe.</p><a class="btn" href="resultat.html">Voir le résultat</a>`);
    }
  } else chrono.classList.add("cache");
}, 500);
