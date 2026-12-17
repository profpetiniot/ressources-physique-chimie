/* © 2026 Claude PETINIOT – Tous droits réservés
   Déchiffre un module JavaScript chiffré par outils/chiffrement.py (énoncés des escape games),
   avec la clé gardée dans le navigateur après la saisie du mot de passe (voir acces.js). */
const unb64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));

/* base : adresse du module chiffré (import.meta.url), pour garder valables ses imports relatifs (« ./schemas.js ») */
export async function dechiffrerModule(iv, donnees, base) {
  const brute = localStorage.getItem("pc-cle");
  if (!brute) throw new Error("Ressource réservée : mot de passe nécessaire.");
  const cle = await crypto.subtle.importKey("raw", unb64(brute), "AES-GCM", false, ["decrypt"]);
  const clair = await crypto.subtle.decrypt({ name: "AES-GCM", iv: unb64(iv) }, cle, unb64(donnees));
  let source = new TextDecoder().decode(clair);
  if (base) source = source.replace(/(\bfrom\s*|\bimport\s*\(\s*|\bimport\s+)(["'])(\.{1,2}\/[^"']+)\2/g, (t, a, q, chemin) => a + q + new URL(chemin, base).href + q);
  const url = URL.createObjectURL(new Blob([source], { type: "text/javascript" }));
  try { return await import(url); } finally { URL.revokeObjectURL(url); }
}
