/* © 2026 Claude PETINIOT – Tous droits réservés
   Point d'entrée unique : choisit « demo » ou « firebase » selon js/config.js. */
import { CONFIG } from "./config.js";

export async function connecter(options = {}) {
  const module = CONFIG.MODE === "firebase"
    ? await import("./backend-firebase.js?v=2")
    : await import("./backend-demo.js?v=2");
  const infos = await module.init(options);
  return { ...module, ...infos, mode: CONFIG.MODE };
}

/* Identité de l'appareil (équipe + lettre). sessionStorage : une identité par onglet. */
const CLE = "nv26_identite";
export const identite = {
  lire() { try { return JSON.parse(sessionStorage.getItem(CLE)) || null; } catch { return null; } },
  ecrire(v) { sessionStorage.setItem(CLE, JSON.stringify(v)); },
  effacer() { sessionStorage.removeItem(CLE); },
};
