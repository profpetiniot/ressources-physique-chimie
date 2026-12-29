/* © 2026 Claude PETINIOT – Tous droits réservés */
import { connecter, identite } from "./backend.js?v=2";
import { ENIGMES, SEL } from "./enigmes.js";
import { creerDecor, decorDuSite, precharger, titreAnime, partir, calme } from "./scenes.js?v=2";
import { tailleEquipe, cartesDe } from "./repartition.js?v=1";
import { sha256 } from "./sha256.js";
import { rendreCarte, mmss, messageErreur, esc } from "./common.js?v=2";

const $ = (s) => document.querySelector(s);
const id = identite.lire();
if (!id || !id.lettre) { location.replace("index.html"); throw new Error("pas-d-identite"); }

const erreur = (m) => { const e = $("#erreur"); e.textContent = m || ""; e.classList.toggle("cache", !m); };
let B;
try { B = await connecter(); } catch (e) { erreur(messageErreur(e)); throw e; }
if (B.mode === "demo") $("#bandeau-demo").classList.remove("cache");

$("#h-equipe").textContent = id.nom; $("#h-lettre").textContent = id.lettre; $("#h-code").textContent = id.code;
const D = creerDecor({ calage: .36 });

/* Les 5 sites dans la barre du haut, et la jauge de CO₂ qui baisse à chaque site converti. */
function majSites(stage) {
  const taux = 100 - 20 * Math.min(5, stage);
  $("#sites").innerHTML = ENIGMES.map(e => `<span class="site${e.n <= stage ? " ok" : e.n === stage + 1 ? " ici" : ""}" title="Site ${e.n} : ${esc(e.zone)}">${e.n}</span>`).join("");
  $("#co2").style.setProperty("--niveau", taux / 100); $("#co2-valeur").textContent = `${taux} %`;
  $("#co2").setAttribute("aria-label", `Émissions de CO₂ de la vallée : ${taux} %`);
}

/* Les cartes du joueur (une ou deux selon le nombre de joueurs). */
const taille = tailleEquipe(id.teamId);
function rendreCartes(n) {
  const cartes = cartesDe(n, id.lettre, taille).map(l => ENIGMES[n - 1].cartes[l]), deux = cartes.length > 1;
  const reste = deux ? "les deux autres" : "les trois autres", qui = taille === 2 ? "L'autre élève de l'équipe a" : "Les autres élèves de l'équipe ont";
  $("#documents").classList.toggle("deux", deux); $("#documents").scrollTop = 0;
  $("#documents").innerHTML = cartes.map((c, i) => `<article class="carte-joueur" aria-labelledby="doc-${i}">
    <header><div class="sceau">${esc(id.lettre)}</div><div>${deux ? `<p class="numero">Carte ${i + 1} sur 2</p>` : ""}<h3 id="doc-${i}">${c.titre}</h3>
      ${i ? "" : `<p class="consigne">${deux ? "Vous avez deux cartes." : "Cette carte est la vôtre."} ${qui} ${reste}.</p>`}</div></header>
    <div class="contenu">${c.html}</div></article>`).join("");
  requestAnimationFrame(majSuite);
}
/* Deux cartes trop hautes pour l'écran : un bouton signale qu'il y a une suite. */
const majSuite = () => { const d = $("#documents"); $("#suite").classList.toggle("cache", d.scrollHeight - d.clientHeight - d.scrollTop < 24); };
$("#documents").addEventListener("scroll", majSuite, { passive: true }); new ResizeObserver(majSuite).observe($("#documents"));
$("#suite").addEventListener("click", () => $("#documents").scrollTo({ top: $("#documents").scrollHeight, behavior: calme() ? "auto" : "smooth" }));

let teams = null, game = null, gagnant = null, affichee = 0, verrouJusqu = 0, erreurs = 0, vusIndices = {}, tempsEcoule = false, envoi = false, enSequence = false, parti = false;


function voile(html, ms) {
  $("#voile-boite").innerHTML = html; $("#voile").classList.remove("cache");
  return new Promise(r => setTimeout(() => { if (ms) $("#voile").classList.add("cache"); r(); }, ms || 0));
}

/* ───── mise en scène ───── */
let sauter = null;
$("#cv-passer").addEventListener("click", () => { D.vite = true; if (sauter) sauter(); });
/* attente que le bouton « Passer » peut écourter */
const pause = (ms) => D.vite ? Promise.resolve() : new Promise(ok => { const t = setTimeout(ok, ms); sauter = () => { clearTimeout(t); ok(); }; });
function panneauCine(sur, titre, texte, fait = false) {
  const c = $("#conversion"); c.classList.toggle("fait", fait); $("#cv-sur").textContent = sur; titreAnime($("#cv-titre"), titre); $("#cv-texte").innerHTML = texte; c.classList.add("visible");
}
function compter(el, de, a, ms) {
  if (calme()) { el.textContent = `${a} %`; return; }
  const t0 = performance.now(); (function pas() { const k = D.vite ? 1 : Math.min(1, (performance.now() - t0) / ms); el.textContent = `${Math.round(de + (a - de) * k * k * (3 - 2 * k))} %`; if (k < 1) requestAnimationFrame(pas); })();
}

/* Le site n vient d'être débloqué : l'image se transforme, le CO₂ baisse, puis la caméra file vers le site suivant. */
async function sequenceConversion(n) {
  const e = ENIGMES[n - 1], suivant = ENIGMES[n];
  document.activeElement && document.activeElement.blur(); scrollTo({ top: 0, behavior: calme() ? "auto" : "smooth" });
  D.vite = false; document.body.classList.add("cine"); $("#cv-passer").classList.remove("cache");
  await pause(750);
  const conv = D.convertir(3400); D.decrire(decorDuSite(n), true);
  await pause(1500);
  panneauCine(`Site ${n} · ${e.zone}`, suivant ? "Site converti" : "Vallée convertie", `Émissions de CO₂ de la vallée : <b id="cv-co2">${120 - 20 * n} %</b>`, true); compter($("#cv-co2"), 120 - 20 * n, 100 - 20 * n, 1700); majSites(n);
  await conv; await pause(1900);
  if (suivant) {
    $("#conversion").classList.remove("visible"); await pause(350);
    const v = D.voyager(decorDuSite(n + 1), 0, () => { D.decrire(decorDuSite(n + 1), false); panneauCine(`Site ${n + 1} sur 5`, suivant.zone, "Prochaine étape du plan climat"); });
    await v; await pause(900);
    $("#conversion").classList.remove("visible"); await pause(350);
  }
  $("#cv-passer").classList.add("cache"); D.vite = false;
}
/* Première arrivée sur un site (début de partie ou page rechargée). */
async function arriver(n, premiere) {
  if (premiere) await D.poser(decorDuSite(n), 0); else await D.voyager(decorDuSite(n), 0);
  D.decrire(decorDuSite(n), false);
}
function montrerPartie(n) {
  $("#attente").classList.add("cache"); $("#partie").classList.remove("cache"); $("#partie").classList.add("approche");
  afficherEnigme(n); void $("#partie").offsetWidth; document.body.classList.remove("cine");
  requestAnimationFrame(() => { $("#partie").classList.remove("approche"); titreAnime($("#zone-titre"), ENIGMES[n - 1].titre); if (matchMedia("(hover: hover)").matches) $("#chiffres").firstChild.focus({ preventScroll: true }); });
  if (n < 5) precharger(decorDuSite(n + 1));
}
const versResultat = () => { if (!parti) { parti = true; partir("resultat.html", true); } };

async function rendre() {
  if (teams === null || game === null || parti) return;
  const equipe = teams[id.teamId];
  if (!equipe) {
    $("#attente").classList.add("cache"); $("#partie").classList.add("cache");
    return voile(`<h2>Cette équipe n'existe plus</h2><p>La partie a été réinitialisée par ton professeur.</p><a class="btn" href="index.html?nouvelle=1">Revenir à l'accueil</a>`);
  }
  $("#carte-bloc").classList.remove("cache");
  rendreCarte($("#carte-ville"), teams, id.teamId, gagnant);
  if (enSequence) return;                                   // la suite est reprise à la fin de la séquence
  majSites(Math.min(equipe.stage, affichee ? affichee - 1 : equipe.stage));

  if (equipe.stage >= 5 && affichee === 5 && !tempsEcoule) {  // dernier site : on voit sa conversion avant le résultat
    enSequence = true; affichee = 6; try { await sequenceConversion(5); } catch (e) { console.warn(e); } return versResultat();
  }
  if (game.state === "ended" || equipe.stage >= 5) return versResultat();
  if (game.state !== "running") {
    $("#attente").classList.remove("cache"); $("#partie").classList.add("cache");
    if (!D.nom) { D.poser("accueil", 0).catch(() => {}); D.decrire("accueil", false); precharger(decorDuSite(equipe.stage + 1)); }
    return;
  }
  const n = equipe.stage + 1;
  if (n !== affichee) {
    const ancienne = affichee; enSequence = true; affichee = n;
    try {
      if (ancienne !== 0 && n > ancienne) await sequenceConversion(n - 1);
      else { document.body.classList.toggle("cine", !!D.nom); await arriver(n, !D.nom); }
    } catch (e) { console.warn(e); document.body.classList.remove("cine"); $("#conversion").classList.remove("visible"); }   // une image manquante ne doit jamais bloquer le jeu
    montrerPartie(n); enSequence = false;
    return rendre();
  }
  majIndices(equipe, n);
}

function afficherEnigme(n) {
  erreurs = 0; verrouJusqu = 0;
  const e = ENIGMES[n - 1];
  $("#zone-info").textContent = `Site ${n} sur 5 · ${e.zone} · ${e.chapitres}`;
  $("#zone-titre").textContent = e.titre;
  $("#histoire").textContent = e.histoire;
  $("#question").textContent = e.question;
  rendreCartes(n);
  $("#message").textContent = ""; $("#message").className = "message";
  const zone = $("#chiffres"); zone.innerHTML = ""; zone.classList.remove("juste");
  for (let i = 0; i < e.chiffres; i++) {
    const inp = document.createElement("input");
    inp.inputMode = "numeric"; inp.maxLength = 1; inp.autocomplete = "off"; inp.setAttribute("aria-label", `Chiffre ${i + 1} sur ${e.chiffres}`);
    zone.appendChild(inp);
  }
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
  if (tempsEcoule || enSequence || envoi || Date.now() < verrouJusqu) return;
  const n = affichee, e = ENIGMES[n - 1];
  const code = [...$("#chiffres").children].map(c => c.value).join("");
  if (code.length !== e.chiffres) return message(`Il faut écrire ${e.chiffres} chiffres.`, "ko");
  if (sha256(`${SEL}${n}-${code}`) === e.hash) {
    message("C'est le bon code !", "ok"); $("#chiffres").classList.add("juste"); envoi = true;
    try { await B.completeStage(id.teamId, n); } catch (err) { envoi = false; $("#chiffres").classList.remove("juste"); return message(messageErreur(err), "ko"); }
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

/* Bouton « Débloquer le site » : bloqué pendant une pause (3 erreurs ou indice). */
function majBouton() {
  const bouton = $("#valider"), reste = verrouJusqu - Date.now();
  if (affichee && !tempsEcoule) {
    bouton.disabled = envoi || reste > 0;
    bouton.textContent = reste > 0 ? `Pause : ${Math.ceil(reste / 1000)} s` : "Débloquer le site";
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
    if (restant <= 0 && !tempsEcoule && teams && teams[id.teamId] && teams[id.teamId].stage < 5 && !enSequence) {
      tempsEcoule = true;
      voile(`<h2>Le sommet pour le climat est terminé !</h2><p>Le temps est écoulé. Bravo pour votre travail d'équipe.</p><a class="btn" href="resultat.html">Voir le résultat</a>`);
    }
  } else chrono.classList.add("cache");
}, 500);

/* Abonnements en dernier : tout ce qui précède doit être prêt quand les premières données arrivent. */
B.subscribeTeams((t) => { teams = t || {}; rendre(); });
B.subscribeGame((g) => { game = g || { state: "waiting" }; rendre(); });
B.subscribeWinner((w) => { gagnant = w || null; rendre(); });
