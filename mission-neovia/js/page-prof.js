/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter } from "./backend.js?v=2";
import { ENIGMES } from "./enigmes.js";
import { tailleEquipe } from "./repartition.js?v=1";
import { classer, mmss, messageErreur, esc, rendreCarte } from "./common.js?v=2";

const $ = (s) => document.querySelector(s);
const erreur = (m) => { const e = $("#erreur"); e.textContent = m || ""; e.classList.toggle("cache", !m); };
let B;
try { B = await connecter({ admin: true }); } catch (e) { erreur(messageErreur(e)); throw e; }
if (B.mode === "demo") $("#bandeau-demo").classList.remove("cache");

let teams = {}, game = { state: "waiting" }, winner = null, abonne = false;

B.onAdmin((ok) => {
  $("#connexion").classList.toggle("cache", ok); $("#tableau").classList.toggle("cache", !ok);
  if (ok && !abonne) {
    abonne = true;
    B.subscribeTeams(t => { teams = t || {}; dessiner(); }, e => erreur(messageErreur(e)));
    B.subscribeGame(g => { game = g || { state: "waiting" }; dessiner(); });
    B.subscribeWinner(w => { winner = w || null; dessiner(); });
  }
});

$("#form-connexion").addEventListener("submit", async (ev) => {
  ev.preventDefault(); erreur("");
  try {
    await B.adminLogin($("#email").value.trim(), $("#mdp").value);
    setTimeout(() => { if (!$("#connexion").classList.contains("cache")) erreur("Connexion réussie, mais ce compte n'est pas reconnu comme enseignant : vérifie l'étape « admins » du guide d'installation."); }, 3000);
  } catch (e) { erreur(messageErreur(e)); }
});
$("#b-deconnexion").addEventListener("click", () => B.adminLogout());
$("#b-demarrer").addEventListener("click", () => B.setGame({ state: "running", startedAt: "NOW", durationMin: Math.max(5, Number($("#duree").value) || 45) }).catch(e => erreur(messageErreur(e))));
$("#b-terminer").addEventListener("click", () => B.setGame({ state: "ended" }).catch(e => erreur(messageErreur(e))));
$("#b-reset").addEventListener("click", () => { if (confirm("Effacer toutes les équipes et remettre le jeu à zéro ?")) B.resetAll().catch(e => erreur(messageErreur(e))); });

$("#lignes").addEventListener("click", (ev) => {
  const b = ev.target.closest("button[data-a]"); if (!b) return;
  const idEq = b.dataset.id;
  if (b.dataset.a === "supprimer" && confirm("Supprimer cette équipe ?")) B.removeTeam(idEq);
  if (b.dataset.a === "renommer") { const n = prompt("Nouveau nom de l'équipe :", teams[idEq] && teams[idEq].name); if (n && n.trim().length >= 2) B.renameTeam(idEq, n.trim().slice(0, 24)); }
});

function dessiner() {
  const etat = $("#etat"), libelles = { waiting: "en attente", running: "en cours", ended: "terminée" };
  etat.textContent = libelles[game.state] || "en attente"; etat.className = "etat " + (game.state === "running" ? "en-cours" : game.state === "ended" ? "termine" : "");
  rendreCarte($("#carte-ville"), teams, null, winner);
  const liste = classer(teams);
  $("#aucune").classList.toggle("cache", liste.length > 0);
  $("#lignes").innerHTML = liste.map(t => {
    const cases = ENIGMES.map((_, i) => {
      const n = i + 1, fin = t.stamps && t.stamps[n];
      if (fin) { const debut = (t.stamps && t.stamps[n - 1]) || game.startedAt || t.createdAt || fin; return `<td class="ok">${mmss(fin - debut)}</td>`; }
      return `<td class="non">${t.stage === i && game.state === "running" ? "en cours" : "–"}</td>`;
    }).join("");
    const ind = ENIGMES.map((_, i) => (t.hints && t.hints[i + 1]) || 0);
    return `<tr class="${t.id === winner ? "gagnante" : ""}"><td><b>${esc(t.name)}</b>${t.id === winner ? " 🏆" : ""}<br><small>${tailleEquipe(t.id)} joueurs</small></td>${cases}<td>${ind.reduce((a, b) => a + b, 0)} (${ind.join("/")})</td>
      <td><button class="btn discret" data-a="renommer" data-id="${t.id}">Renommer</button> <button class="btn discret" data-a="supprimer" data-id="${t.id}">Supprimer</button></td></tr>`;
  }).join("");
}
setInterval(() => {
  const c = $("#chrono");
  if (game.state === "running" && game.startedAt) { c.classList.remove("cache"); c.textContent = mmss(game.startedAt + (game.durationMin || 45) * 60000 - B.serverNow()); }
  else c.classList.add("cache");
}, 500);
