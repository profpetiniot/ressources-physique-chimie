/* © 2026 Claude PETINIOT – Tous droits réservés
   Mode DÉMO : tout est stocké dans le navigateur (localStorage). Les onglets d'un même navigateur
   se synchronisent entre eux. Aucun service externe, aucune donnée ne quitte l'ordinateur. */
const CLE = "bl26_demo_db";
const canal = ("BroadcastChannel" in window) ? new BroadcastChannel("bl26_demo") : null;
const ecouteurs = new Set();
let uid = null, admin = false;
const adminEcouteurs = new Set();

const vide = () => ({ game: { state: "waiting", durationMin: 45 }, teams: {}, joinCodes: {}, members: {}, winner: null });
const lire = () => { try { return JSON.parse(localStorage.getItem(CLE)) || vide(); } catch { return vide(); } };
const ecrire = (db) => { localStorage.setItem(CLE, JSON.stringify(db)); canal && canal.postMessage("maj"); prevenir(); };
const prevenir = () => ecouteurs.forEach(f => f());
if (canal) canal.onmessage = prevenir;
window.addEventListener("storage", (e) => { if (e.key === CLE) prevenir(); });

const abonner = (extraire, cb) => {
  const f = () => cb(extraire(lire()));
  ecouteurs.add(f); f();
  return () => ecouteurs.delete(f);
};
const alea = (n, alphabet) => Array.from({ length: n }, () => alphabet[Math.floor(Math.random() * alphabet.length)]).join("");

export async function init() {
  uid = sessionStorage.getItem("bl26_demo_uid");
  if (!uid) { uid = "demo-" + alea(10, "abcdefghijklmnopqrstuvwxyz0123456789"); sessionStorage.setItem("bl26_demo_uid", uid); }
  return { uid };
}
export const serverNow = () => Date.now();

/* taille : nombre de joueurs (2, 3 ou 4), inscrit dans l'identifiant de l'équipe (voir repartition.js) */
export async function createTeam(name, taille = 4) {
  const db = lire();
  const teamId = `T${taille}_` + alea(8, "abcdefghijklmnopqrstuvwxyz0123456789");
  let code; do { code = alea(4, "ABCDEFGHJKLMNPQRSTUVWXYZ"); } while (db.joinCodes[code]);
  db.joinCodes[code] = teamId; db.members[uid] = teamId;
  db.teams[teamId] = { name, stage: 0, createdAt: Date.now() };
  ecrire(db);
  return { teamId, code };
}
export async function joinTeam(code) {
  const db = lire();
  const teamId = db.joinCodes[String(code).trim().toUpperCase()];
  if (!teamId || !db.teams[teamId]) throw new Error("code-inconnu");
  db.members[uid] = teamId; ecrire(db);
  return teamId;
}
export const subscribeTeams = (cb) => abonner(db => db.teams, cb);
export const subscribeGame = (cb) => abonner(db => db.game, cb);
export const subscribeWinner = (cb) => abonner(db => db.winner, cb);

export async function completeStage(teamId, stage) {
  const db = lire(); const t = db.teams[teamId]; if (!t) return;
  if (t.stage === stage - 1) { t.stage = stage; (t.stamps ||= {})[stage] = Date.now(); ecrire(db); }
}
export async function openHint(teamId, stage, nth) {
  const db = lire(); const t = db.teams[teamId]; if (!t) return;
  const h = (t.hints ||= {}); h[stage] = Math.max(h[stage] || 0, nth); ecrire(db);
}
export async function claimWinner(teamId) {
  const db = lire();
  if (!db.winner) { db.winner = teamId; ecrire(db); }
  return db.winner === teamId;
}

/* Espace enseignant (en démo : mot de passe « demo », adresse libre) */
export async function adminLogin(email, mdp) {
  if (mdp !== "demo") throw new Error("mauvais-mot-de-passe");
  admin = true; adminEcouteurs.forEach(f => f(true));
}
export async function adminLogout() { admin = false; adminEcouteurs.forEach(f => f(false)); }
export function onAdmin(cb) { adminEcouteurs.add(cb); cb(admin); return () => adminEcouteurs.delete(cb); }
export async function setGame(partiel) {
  const db = lire(); const p = { ...partiel };
  for (const k in p) if (p[k] === "NOW") p[k] = Date.now();
  db.game = { ...db.game, ...p }; ecrire(db);
}
export async function resetAll() { const g = lire().game; ecrire({ ...vide(), game: { ...g, state: "waiting", startedAt: null } }); }
export async function removeTeam(id) { const db = lire(); delete db.teams[id]; ecrire(db); }
export async function renameTeam(id, name) { const db = lire(); if (db.teams[id]) { db.teams[id].name = name; ecrire(db); } }
