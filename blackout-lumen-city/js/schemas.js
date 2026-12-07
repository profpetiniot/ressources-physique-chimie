/* © 2026 Claude PETINIOT – Tous droits réservés
   Schémas électriques normalisés (SVG), résistors à anneaux et afficheurs d'appareils de mesure.
   Règles du cours E1 : générateur en haut au milieu, fils horizontaux et verticaux, aucun symbole dans un coin. */

const ENCRE = "#13203f";
const sub = (t) => String(t).replace(/(\D)(\d+)$/, (_, a, d) => a + [...d].map(c => "₀₁₂₃₄₅₆₇₈₉"[c]).join(""));
const txt = (x, y, t, o = {}) =>
  `<text x="${x}" y="${y}" fill="${o.c || ENCRE}" stroke="none" text-anchor="${o.a || "middle"}" font-size="${o.s || 15}" font-weight="${o.w || 700}">${t}</text>`;
const efface = (x, y, l) => `<line x1="${x - l}" y1="${y}" x2="${x + l}" y2="${y}" stroke="#fff" stroke-width="8"/>`;

/* Symboles posés sur un fil horizontal, centrés en (x, y). */
const SYMB = {
  _: () => "",
  G: (x, y, n) => efface(x, y, 11) + `<path d="M${x - 7} ${y - 16}V${y + 16}"/><path d="M${x + 7} ${y - 9}V${y + 9}" stroke-width="5"/>` +
    txt(x, y - 24, n || "G") + txt(x - 15, y - 10, "+", { s: 13, a: "end" }),
  L: (x, y, n) => efface(x, y, 17) + `<circle cx="${x}" cy="${y}" r="14" fill="#fff"/><path d="M${x - 10} ${y - 10}L${x + 10} ${y + 10}M${x + 10} ${y - 10}L${x - 10} ${y + 10}"/>` + txt(x, y - 22, sub(n)),
  M: (x, y, n) => efface(x, y, 17) + `<circle cx="${x}" cy="${y}" r="14" fill="#fff"/>` + txt(x, y + 5, "M", { s: 14, w: 800 }) + (n ? txt(x, y - 22, sub(n)) : ""),
  A: (x, y, n) => efface(x, y, 17) + `<circle cx="${x}" cy="${y}" r="14" fill="#fff"/>` + txt(x, y + 5, "A", { s: 14, w: 800 }) + (n ? txt(x, y - 22, sub(n)) : ""),
  V: (x, y, n) => efface(x, y, 17) + `<circle cx="${x}" cy="${y}" r="14" fill="#fff"/>` + txt(x, y + 5, "V", { s: 14, w: 800 }) + (n ? txt(x, y + 34, sub(n)) : ""),
  R: (x, y, n) => efface(x, y, 21) + `<rect x="${x - 20}" y="${y - 8}" width="40" height="16" fill="#fff"/>` + txt(x, y - 16, sub(n || "R")),
  D: (x, y, n) => efface(x, y, 13) + `<path d="M${x - 9} ${y - 11}V${y + 11}L${x + 9} ${y}Z" fill="${ENCRE}"/><path d="M${x + 9} ${y - 11}V${y + 11}"/>` +
    `<path d="M${x + 1} ${y - 14}l8 -9M${x + 7} ${y - 12}l8 -9" stroke-width="1.8"/>` + txt(x - 4, y - 26, n || "DEL"),
  K: (x, y, n) => efface(x, y, 20) + `<circle cx="${x - 18}" cy="${y}" r="3" fill="${ENCRE}"/><circle cx="${x + 18}" cy="${y}" r="3" fill="${ENCRE}"/><path d="M${x - 18} ${y}L${x + 14} ${y - 15}"/>` + txt(x, y - 22, sub(n || "K")),
};

/* Circuit en dérivation : un fil du haut (branche du générateur) et des branches horizontales.
   haut : liste de symboles [type, nom] ; branches : liste de listes de symboles. Le générateur doit être au milieu du fil du haut. */
export function circuit({ haut, branches, largeur = 560, ecart = 92, notes = [] }) {
  const g = 52, d = largeur - 52, y0 = 46, ys = branches.map((_, i) => y0 + 80 + i * ecart);
  const yb = ys[ys.length - 1], h = yb + 40;
  let s = `<svg class="schema-svg" viewBox="0 0 ${largeur} ${h + (notes.length ? 34 : 0)}" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif" fill="none" stroke="${ENCRE}" stroke-width="2.4" role="img" aria-label="Schéma du circuit">`;
  s += `<path d="M${g} ${y0}H${d}V${yb}M${g} ${y0}V${yb}"/>`;
  const poser = (liste, y) => liste.forEach(([t, n], i) => { s += SYMB[t](g + (d - g) * (i + 1) / (liste.length + 1), y, n); });
  ys.forEach((y, i) => { s += `<path d="M${g} ${y}H${d}"/>`; poser(branches[i], y); });
  poser(haut, y0);
  ys.slice(0, -1).forEach(y => { s += `<circle cx="${g}" cy="${y}" r="4.5" fill="${ENCRE}"/><circle cx="${d}" cy="${y}" r="4.5" fill="${ENCRE}"/>`; });
  notes.forEach((n, i) => { s += txt(largeur / 2, h + 22 + i * 18, n, { s: 13, w: 600, c: "#44506e" }); });
  return s + `</svg>`;
}

/* Couleurs du code des couleurs (mêmes teintes que l'activité interactive E4 du site). */
export const COULEURS = {
  noir: { h: "#111111", d: 0, m: 1, t: null }, marron: { h: "#7a4a1d", d: 1, m: 10, t: 1 }, rouge: { h: "#d62828", d: 2, m: 100, t: 2 },
  orange: { h: "#f77f00", d: 3, m: 1e3, t: null }, jaune: { h: "#ffd60a", d: 4, m: 1e4, t: null }, vert: { h: "#2b9348", d: 5, m: 1e5, t: 0.5 },
  bleu: { h: "#1d4ed8", d: 6, m: 1e6, t: 0.25 }, violet: { h: "#7b2cbf", d: 7, m: 1e7, t: 0.1 }, gris: { h: "#8d939b", d: 8, m: 1e8, t: 0.05 },
  blanc: { h: "#ffffff", d: 9, m: 1e9, t: null }, or: { h: "#c9a227", d: null, m: 0.1, t: 5 }, argent: { h: "#b8bec6", d: null, m: 0.01, t: 10 },
};
const nf = (x, d = 4) => x.toLocaleString("fr-FR", { maximumFractionDigits: d });
const mtxt = (m) => "× " + (m >= 1e9 ? nf(m / 1e9) + " GΩ" : m >= 1e6 ? nf(m / 1e6) + " MΩ" : m >= 1e3 ? nf(m / 1e3) + " kΩ" : nf(m, 2) + " Ω");

let nRes = 0;
/* Résistor dessiné avec ses 4 anneaux, et les couleurs écrites en dessous (lisible aussi par les élèves daltoniens). */
export function resistor(anneaux, numero) {
  const id = "rb" + (++nRes);
  const xs = [58, 80, 102, 140];
  return `<figure class="resistor"><svg viewBox="0 0 200 54" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Résistor ${numero || ""} : ${anneaux.join(", ")}">
    <defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e2b8"/><stop offset=".55" stop-color="#e3c48b"/><stop offset="1" stop-color="#b8945a"/></linearGradient></defs>
    <line x1="0" y1="27" x2="200" y2="27" stroke="#9aa1aa" stroke-width="4"/>
    <rect x="38" y="9" width="124" height="36" rx="15" fill="url(#${id})" stroke="#8a6a3a" stroke-width="1.2"/>
    ${anneaux.map((c, i) => `<rect x="${xs[i] - 6}" y="9.6" width="12" height="34.8" fill="${COULEURS[c].h}" stroke="rgba(0,0,0,.25)" stroke-width=".8"/>`).join("")}
  </svg><figcaption>${numero ? `<b>n° ${numero}</b> · ` : ""}${anneaux.join(" – ")}</figcaption></figure>`;
}

/* Tableau complet du code des couleurs (identique à celui de l'activité interactive E4). */
export function tableauCouleurs() {
  return `<table class="tab couleurs"><thead><tr><th>Couleur</th><th>1er et 2e chiffre</th><th>Multiplicateur</th><th>Tolérance</th></tr></thead><tbody>` +
    Object.entries(COULEURS).map(([n, c]) => `<tr><td><span class="pastille" style="background:${c.h}"></span>${n}</td><td>${c.d === null ? "–" : c.d}</td><td>${mtxt(c.m)}</td><td>${c.t === null ? "–" : "± " + nf(c.t) + " %"}</td></tr>`).join("") +
    `</tbody></table>`;
}

/* Afficheur d'un appareil de mesure. */
export const afficheur = (nom, valeur, unite, detail = "") =>
  `<div class="lcd"><span class="lcd-nom">${nom}</span><span class="lcd-val">${valeur}</span><span class="lcd-unite">${unite}</span>${detail ? `<span class="lcd-detail">${detail}</span>` : ""}</div>`;

/* Lampe dont l'étiquette est en partie effacée (porte 5). */
export const lampeEffacee = () => `<svg class="culot" viewBox="0 0 240 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Culot de lampe : 4,5 V, intensité effacée">
  <defs><radialGradient id="verre" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd9ea"/></radialGradient>
  <linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d939b"/><stop offset=".5" stop-color="#e9ecef"/><stop offset="1" stop-color="#868e96"/></linearGradient></defs>
  <circle cx="70" cy="62" r="46" fill="url(#verre)" stroke="#8aa0c8" stroke-width="2"/>
  <path d="M58 70 Q70 40 82 70" fill="none" stroke="#c9a227" stroke-width="2.5"/>
  <rect x="50" y="102" width="40" height="34" rx="4" fill="url(#metal)"/>
  <path d="M50 110H90M50 118H90M50 126H90" stroke="#6b7280" stroke-width="1.5"/>
  <rect x="112" y="46" width="118" height="44" rx="8" fill="#f6f3ea" stroke="#b8945a"/>
  <text x="124" y="75" font-family="JetBrains Mono, monospace" font-size="17" font-weight="700" fill="#13203f">4,5 V ;</text>
  <g opacity=".85"><path d="M190 58 l6 8 l-4 6 l7 9 M200 56 l-3 10 l6 5 l-5 12 M208 60 l5 7 l-6 8 l5 8" stroke="#b9ad93" stroke-width="3" fill="none"/>
  <rect x="186" y="58" width="36" height="24" fill="#d9cfb8" opacity=".75"/></g>
  <text x="200" y="108" font-family="Inter, sans-serif" font-size="12" fill="#8a6a3a" text-anchor="middle">(effacé)</text>
</svg>`;
