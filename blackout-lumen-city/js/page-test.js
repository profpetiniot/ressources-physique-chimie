/* © 2026 Claude PETINIOT – Tous droits réservés
   Test pas à pas de l'installation. Chaque ligne passe au vert (réussi) ou au rouge (à corriger). */
import { CONFIG } from "./config.js";
import { connecter } from "./backend.js?v=2";
import { messageErreur } from "./common.js";

const liste = document.getElementById("resultats");
const ligne = (texte, etat, detail = "") => { const li = document.createElement("li"); li.className = etat; li.textContent = (etat === "ok" ? "✔ " : "✘ ") + texte + (detail ? " : " + detail : ""); liste.appendChild(li); return etat === "ok"; };
const attendre = (ms) => new Promise(r => setTimeout(r, ms));

document.getElementById("lancer").addEventListener("click", async () => {
  liste.innerHTML = "";
  ligne(`Mode choisi dans config.js : ${CONFIG.MODE}`, CONFIG.MODE === "firebase" ? "ok" : "ko", CONFIG.MODE === "firebase" ? "" : "le mode « demo » ne relie pas les ordinateurs entre eux. Passe MODE à \"firebase\".");
  if (CONFIG.MODE !== "firebase") return;
  const manque = ["apiKey", "authDomain", "databaseURL", "projectId", "appId"].filter(k => !CONFIG.firebase[k]);
  if (!ligne("Les 5 réglages Firebase sont remplis", manque.length ? "ko" : "ok", manque.length ? "il manque : " + manque.join(", ") : "")) return;
  let B;
  try { B = await connecter(); ligne("Connexion anonyme au service", "ok"); } catch (e) { return ligne("Connexion anonyme au service", "ko", messageErreur(e)); }
  let equipe;
  try { equipe = await B.createTeam("Test connexion"); ligne("Création d'une brigade de test", "ok", "code " + equipe.code); } catch (e) { return ligne("Création d'une brigade de test", "ko", messageErreur(e)); }
  let vu = false;
  const off = B.subscribeTeams((t) => { if (t && t[equipe.teamId]) vu = true; }, (e) => ligne("Lecture du classement", "ko", messageErreur(e)));
  await attendre(2500); off && off();
  if (!ligne("Lecture du classement en direct", vu ? "ok" : "ko", vu ? "" : "la brigade de test n'apparaît pas")) return;
  try { await B.completeStage(equipe.teamId, 1); ligne("Validation d'une porte (avec heure du serveur)", "ok"); } catch (e) { return ligne("Validation d'une porte", "ko", messageErreur(e)); }
  try { await B.openHint(equipe.teamId, 2, 1); ligne("Enregistrement d'un indice", "ok"); } catch (e) { ligne("Enregistrement d'un indice", "ko", messageErreur(e)); }
  let jeu = "inconnu";
  B.subscribeGame((g) => { jeu = "lu"; }, (e) => { jeu = "refusé"; });
  await attendre(1500);
  ligne("Lecture de l'état de la partie", jeu === "lu" ? "ok" : "ko", jeu === "lu" ? "" : "accès refusé : vérifie les règles de sécurité");
  ligne("Test terminé", "ok", "pense à cliquer sur « Tout réinitialiser » dans l'espace enseignant pour effacer la brigade de test.");
});
