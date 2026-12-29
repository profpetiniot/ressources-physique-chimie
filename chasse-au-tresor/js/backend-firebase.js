/* © 2026 Claude PETINIOT – Tous droits réservés
   Mode FIREBASE : synchronisation en temps réel entre tous les appareils.
   Données stockées : nom d'équipe, avancement, horodatages. AUCUN nom ni prénom d'élève. */
import { CONFIG } from "./config.js";
import * as F from "./lib/firebase-bundle.js";

let db, auth, uid = null, decalage = 0, estAdmin = false;
const adminEcouteurs = new Set();
const alea = (n, alphabet) => Array.from({ length: n }, () => alphabet[Math.floor(Math.random() * alphabet.length)]).join("");
const ADMIN_MSG = (b) => adminEcouteurs.forEach(f => f(b));

export async function init({ admin = false } = {}) {
  if (!CONFIG.firebase.apiKey || !CONFIG.firebase.databaseURL) throw new Error("config-firebase-vide");
  const app = F.initializeApp(CONFIG.firebase);
  db = F.getDatabase(app); auth = F.getAuth(app);
  F.onValue(F.ref(db, ".info/serverTimeOffset"), s => { decalage = s.val() || 0; });
  const premier = await new Promise(res => { const off = F.onAuthStateChanged(auth, u => { off(); res(u); }); });
  if (!premier && !admin) await F.signInAnonymously(auth);
  F.onAuthStateChanged(auth, async (u) => {
    uid = u ? u.uid : null;
    if (!u || u.isAnonymous) { estAdmin = false; return ADMIN_MSG(false); }
    try { estAdmin = (await F.get(F.ref(db, "admins/" + u.uid))).val() === true; } catch { estAdmin = false; }
    ADMIN_MSG(estAdmin);
  });
  uid = auth.currentUser ? auth.currentUser.uid : null;
  return { uid };
}
export const serverNow = () => Date.now() + decalage;

/* taille : nombre de joueurs (2, 3 ou 4), inscrit dans l'identifiant de l'équipe (voir repartition.js) */
export async function createTeam(name, taille = 4) {
  const teamId = `T${taille}_` + alea(8, "abcdefghijklmnopqrstuvwxyz0123456789");
  let code = null;
  for (let essai = 0; essai < 12 && !code; essai++) {
    const c = alea(4, "ABCDEFGHJKLMNPQRSTUVWXYZ");
    try { await F.set(F.ref(db, "joinCodes/" + c), teamId); code = c; } catch { /* code déjà pris : on en tire un autre */ }
  }
  if (!code) throw new Error("code-impossible");
  await F.set(F.ref(db, "members/" + uid), teamId);
  await F.set(F.ref(db, "teams/" + teamId), { name, stage: 0, createdAt: F.serverTimestamp() });
  return { teamId, code };
}
export async function joinTeam(code) {
  const s = await F.get(F.ref(db, "joinCodes/" + String(code).trim().toUpperCase()));
  if (!s.exists()) throw new Error("code-inconnu");
  await F.set(F.ref(db, "members/" + uid), s.val());
  return s.val();
}
const abonner = (chemin, cb, ko) => F.onValue(F.ref(db, chemin), s => cb(s.val()), e => { if (ko) ko(e); else console.error("Abonnement refusé :", chemin, e); });
export const subscribeTeams = (cb, ko) => abonner("teams", cb, ko);
export const subscribeGame = (cb, ko) => abonner("game", cb, ko);
export const subscribeWinner = (cb, ko) => abonner("winner", cb, ko);

export async function completeStage(teamId, stage) {
  await F.update(F.ref(db), {
    [`teams/${teamId}/stage`]: stage,
    [`teams/${teamId}/stamps/${stage}`]: F.serverTimestamp(),
  });
}
export async function openHint(teamId, stage, nth) { await F.set(F.ref(db, `teams/${teamId}/hints/${stage}`), nth); }
export async function claimWinner(teamId) {
  const r = await F.runTransaction(F.ref(db, "winner"), cur => (cur === null ? teamId : undefined));
  return r.committed ? true : r.snapshot.val() === teamId;
}

export async function adminLogin(email, mdp) { await F.signInWithEmailAndPassword(auth, email, mdp); }
export async function adminLogout() { await F.signOut(auth); }
export function onAdmin(cb) { adminEcouteurs.add(cb); cb(estAdmin); return () => adminEcouteurs.delete(cb); }
export async function setGame(partiel) {
  const maj = {}; for (const [k, v] of Object.entries(partiel)) maj["game/" + k] = v === "NOW" ? F.serverTimestamp() : v;
  await F.update(F.ref(db), maj);
}
export async function resetAll() {
  await F.update(F.ref(db), { teams: null, members: null, joinCodes: null, winner: null, "game/state": "waiting", "game/startedAt": null });
}
export async function removeTeam(id) { await F.remove(F.ref(db, "teams/" + id)); }
export async function renameTeam(id, name) { await F.set(F.ref(db, `teams/${id}/name`), name); }
