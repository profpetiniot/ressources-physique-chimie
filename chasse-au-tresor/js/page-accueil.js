/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js";
import { SCENE_ACCUEIL, imageZone } from "./scenes.js?v=3";
import { nomValide, messageErreur } from "./common.js?v=3";

const $ = (s) => document.querySelector(s);
$("#scene-accueil").innerHTML = SCENE_ACCUEIL();
document.body.style.setProperty("--decor", `url("${imageZone(0)}")`);
const erreur = (m) => { const e = $("#erreur"); e.textContent = m || ""; e.classList.toggle("cache", !m); };

if (new URLSearchParams(location.search).has("nouvelle")) identite.effacer();

let B, equipe = null, lettre = null;
try {
  B = await connecter();
  if (B.mode === "demo") $("#bandeau-demo").classList.remove("cache");
  const deja = identite.lire();
  if (deja && deja.lettre) location.replace("jeu.html");
} catch (e) { erreur(messageErreur(e)); }

function montrerLettres(nom, code) {
  $("#nom-final").textContent = nom; $("#code-affiche").textContent = code;
  $("#choix").classList.add("cache"); $("#lettre").classList.remove("cache"); erreur("");
}

$("#form-creer").addEventListener("submit", async (ev) => {
  ev.preventDefault(); erreur("");
  const nom = nomValide($("#nom-equipe").value);
  if (!nom) return erreur("Le nom de l'équipe doit avoir entre 2 et 24 caractères.");
  try {
    const { teamId, code } = await B.createTeam(nom);
    equipe = { teamId, nom, code }; montrerLettres(nom, code);
  } catch (e) { erreur(messageErreur(e)); }
});

$("#form-rejoindre").addEventListener("submit", async (ev) => {
  ev.preventDefault(); erreur("");
  const code = $("#code-equipe").value.trim().toUpperCase();
  try {
    const teamId = await B.joinTeam(code);
    const nom = await new Promise((res) => {
      let fini = false, off = null;
      off = B.subscribeTeams((t) => { if (fini) return; fini = true; res((t && t[teamId] && t[teamId].name) || "?"); setTimeout(() => off && off(), 0); });
    });
    equipe = { teamId, nom, code }; montrerLettres(nom, code);
  } catch (e) { erreur(messageErreur(e)); }
});

$("#lettres").addEventListener("click", (ev) => {
  const b = ev.target.closest("button[data-l]"); if (!b) return;
  lettre = b.dataset.l;
  document.querySelectorAll("#lettres button").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
  $("#embarquer").disabled = false;
});
$("#embarquer").addEventListener("click", () => {
  identite.ecrire({ ...equipe, lettre }); location.href = "jeu.html";
});
