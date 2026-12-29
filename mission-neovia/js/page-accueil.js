/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js?v=2";
import { creerDecor, titreAnime, precharger, decorDuSite, partir } from "./scenes.js?v=2";
import { tailleEquipe, lettresEquipe } from "./repartition.js?v=1";
import { nomValide, messageErreur } from "./common.js?v=2";

const $ = (s) => document.querySelector(s);
const D = creerDecor({ calage: .5 }); D.decrire("accueil", false);
D.poser("accueil", 0).then(() => precharger(decorDuSite(1)), () => {});
titreAnime($("#titre"), $("#titre").textContent);
const erreur = (m) => { const e = $("#erreur"); e.textContent = m || ""; e.classList.toggle("cache", !m); };

if (new URLSearchParams(location.search).has("nouvelle")) identite.effacer();

let B, equipe = null, lettre = null;
try {
  B = await connecter();
  if (B.mode === "demo") $("#bandeau-demo").classList.remove("cache");
  const deja = identite.lire();
  if (deja && deja.lettre) location.replace("jeu.html");
} catch (e) { erreur(messageErreur(e)); }

/* Lettres proposées et consignes selon le nombre de joueurs. */
function montrerLettres(nom, code) {
  const taille = tailleEquipe(equipe.teamId), l = lettresEquipe(taille);
  document.querySelectorAll("#lettres button").forEach(b => b.classList.toggle("cache", !l.includes(b.dataset.l)));
  $("#nb-joueurs").textContent = taille; $("#liste-lettres").textContent = `${l.slice(0, -1).join(", ")} ou ${l[taille - 1]}`;
  $("#regle-cartes").textContent = { 2: "À chaque site, chacun de vous a deux cartes.", 3: "À chaque site, un élève a deux cartes, les autres en ont une.", 4: "Chaque élève a une carte différente." }[taille];
  $("#nom-final").textContent = nom; $("#code-affiche").textContent = code;
  $("#choix").classList.add("cache"); $("#lettre").classList.remove("cache"); $(".chapo").classList.add("cache"); erreur(""); scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
}

$("#form-creer").addEventListener("submit", async (ev) => {
  ev.preventDefault(); erreur("");
  const nom = nomValide($("#nom-equipe").value);
  if (!nom) return erreur("Le nom de l'équipe doit avoir entre 2 et 24 caractères.");
  const taille = Number(new FormData(ev.target).get("taille"));
  if (!taille) return erreur("Indiquez le nombre de joueurs de l'équipe : 2, 3 ou 4.");
  try {
    const { teamId, code } = await B.createTeam(nom, taille);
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
  identite.ecrire({ ...equipe, lettre }); partir("jeu.html");
});
