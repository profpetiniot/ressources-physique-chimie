/* © 2026 Claude PETINIOT – Tous droits réservés
   Illustrations originales en SVG (décors des 5 zones, enfants, coffre, bateaux). Animées par css/style.css. */

const PEAUX = ["#F5C9A3", "#C98C5E", "#8C5A3C", "#F1D3B5"];
const CHEVEUX = ["#3A2315", "#1B1B1F", "#B9531A", "#E4BE57"];
const HAUTS = ["#F2603F", "#19A7A8", "#FFC233", "#7B5CD6"];

/* Un enfant d'environ 11 ans. i = 0..3 (carnation, coiffure, tee-shirt différents). */
export function enfant(i, x, y, { echelle = 1, classe = "", bras = "bas", delai = 0 } = {}) {
  const peau = PEAUX[i % 4], cheveux = CHEVEUX[i % 4], haut = HAUTS[i % 4];
  const coiffures = [
    `<path d="M-15 -7 Q-16 -26 0 -26 Q16 -26 15 -7 Q8 -15 0 -14 Q-8 -15 -15 -7Z" fill="${cheveux}"/>`,
    `<path d="M-16 -4 Q-18 -27 0 -27 Q18 -27 16 -4 L16 10 Q12 6 12 -6 Q0 -12 -12 -6 Q-12 6 -16 10Z" fill="${cheveux}"/>`,
    `<g fill="${cheveux}"><circle cx="-11" cy="-19" r="8"/><circle cx="0" cy="-23" r="9"/><circle cx="11" cy="-19" r="8"/><circle cx="-15" cy="-10" r="5"/><circle cx="15" cy="-10" r="5"/></g>`,
    `<path d="M-15 -7 Q-15 -26 0 -26 Q15 -26 15 -7 Q6 -17 -15 -7Z" fill="${cheveux}"/><circle cx="0" cy="-29" r="6" fill="${cheveux}"/>`,
  ][i % 4];
  const brasGauche = bras === "haut" ? `<path d="M-13 18 Q-26 4 -24 -8" class="bras" stroke="${peau}"/>` : `<path d="M-13 18 Q-20 30 -17 42" class="bras" stroke="${peau}"/>`;
  const brasDroit = bras === "haut" ? `<path d="M13 18 Q26 4 24 -8" class="bras" stroke="${peau}"/>` : `<path d="M13 18 Q20 30 17 42" class="bras" stroke="${peau}"/>`;
  return `<g transform="translate(${x} ${y}) scale(${echelle})"><g class="${classe}" style="animation-delay:${delai}s">
    <path d="M-8 52 L-8 78 M8 52 L8 78" stroke="#243B55" stroke-width="9" stroke-linecap="round"/>
    <path d="M-12 78 h10 M2 78 h10" stroke="#3B2A1E" stroke-width="7" stroke-linecap="round"/>
    ${brasGauche}${brasDroit}
    <rect x="-15" y="14" width="30" height="42" rx="12" fill="${haut}"/>
    <circle cx="0" cy="-6" r="15" fill="${peau}"/>${coiffures}
    <circle cx="-5.5" cy="-5" r="1.9" fill="#1E1B18"/><circle cx="5.5" cy="-5" r="1.9" fill="#1E1B18"/>
    <path d="M-5 2 Q0 7 5 2" fill="none" stroke="#1E1B18" stroke-width="1.8" stroke-linecap="round"/>
  </g></g>`;
}

/* Enfant détaillé pour la scène de victoire (pieds en 0,0). i = 0..3. */
const VICT = [
  { peau: "#F5C9A3", ombre: "#E3A97F", cheveux: "#4A2A16", reflet: "#7A4A2A", haut: "#F2603F", hautO: "#C9452B", bas: "#3E6DB5", basO: "#2F5592", court: true, yeux: "ouverts" },
  { peau: "#C98C5E", ombre: "#A86F45", cheveux: "#1B1B1F", reflet: "#45454F", haut: "#19A7A8", hautO: "#12807F", bas: "#2B2D42", basO: "#1C1D2C", court: false, yeux: "rieurs" },
  { peau: "#8C5A3C", ombre: "#6E432A", cheveux: "#B9531A", reflet: "#DB7A3A", haut: "#FFC233", hautO: "#E09E12", bas: "#2E8B57", basO: "#226A42", court: true, yeux: "ouverts" },
  { peau: "#F1D3B5", ombre: "#DDB38E", cheveux: "#E4BE57", reflet: "#F6DC8C", haut: "#7B5CD6", hautO: "#5E43AE", bas: "#4F7FC4", basO: "#3B64A2", court: false, yeux: "rieurs" },
];
function enfantVictoire(i, x, y, { echelle = 1, delai = 0 } = {}) {
  const c = VICT[i % 4];
  const oeil = (ox) => c.yeux === "ouverts"
    ? `<ellipse cx="${ox}" cy="-109" rx="3.1" ry="3.6" fill="#fff"/><circle cx="${ox + .4}" cy="-108.6" r="2.2" fill="#2B1A12"/><circle cx="${ox + 1.1}" cy="-109.6" r=".8" fill="#fff"/>`
    : `<path d="M${ox - 3.2} -108 Q${ox} -112 ${ox + 3.2} -108" fill="none" stroke="#2B1A12" stroke-width="1.8" stroke-linecap="round"/>`;
  /* cheveux : partie derrière la tête, puis partie devant */
  const derriere = [
    ``,
    `<path d="M-17 -112 Q-19 -128 0 -129 Q19 -128 17 -112 L19 -82 Q14 -78 10 -84 L10 -100 L-10 -100 L-10 -84 Q-14 -78 -19 -82Z" fill="${c.cheveux}"/>`,
    `<g fill="${c.cheveux}">${[[-15,-118,8],[-6,-126,9],[6,-126,9],[15,-118,8],[-18,-106,6.5],[18,-106,6.5],[0,-129,7]].map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}"/>`).join("")}</g>`,
    `<path d="M12 -118 Q30 -116 26 -96 Q24 -86 30 -80 Q18 -82 18 -96 Q18 -108 10 -112Z" fill="${c.cheveux}"/><path d="M14 -114 Q24 -110 22 -98" fill="none" stroke="${c.reflet}" stroke-width="1.5" stroke-linecap="round"/>`,
  ][i % 4];
  const devant = [
    `<path d="M-15.5 -106 Q-17 -127 0 -127.5 Q17 -127 15.5 -105 Q13 -114 6 -117 Q-1 -112 -9 -116 Q-13 -112 -15.5 -106Z" fill="${c.cheveux}"/><path d="M-8 -123 Q0 -126 8 -122" fill="none" stroke="${c.reflet}" stroke-width="1.6" stroke-linecap="round"/>`,
    `<path d="M-16 -106 Q-17 -127 0 -127.5 Q17 -127 16 -106 Q10 -118 -2 -117 Q-10 -116 -16 -106Z" fill="${c.cheveux}"/><path d="M-9 -123 Q-2 -126 6 -124" fill="none" stroke="${c.reflet}" stroke-width="1.6" stroke-linecap="round"/>`,
    `<g fill="${c.cheveux}"><circle cx="-10" cy="-121" r="5.5"/><circle cx="-2" cy="-123.5" r="5.5"/><circle cx="7" cy="-122.5" r="5.5"/><circle cx="13.5" cy="-117" r="4.5"/><circle cx="-14.5" cy="-115" r="4.5"/></g><g fill="${c.reflet}" opacity=".6"><circle cx="-4" cy="-126" r="1.8"/><circle cx="6" cy="-125.5" r="1.6"/></g>`,
    `<path d="M-15.5 -105 Q-16 -127 0 -127.5 Q16 -127 15.5 -106 Q8 -116 -4 -115 Q-12 -114 -15.5 -105Z" fill="${c.cheveux}"/><path d="M-8 -123 Q0 -126 8 -123" fill="none" stroke="${c.reflet}" stroke-width="1.6" stroke-linecap="round"/><circle cx="12" cy="-116" r="3" fill="#F2603F"/>`,
  ][i % 4];
  /* jambes : short (genoux visibles) ou pantalon */
  const jambes = c.court
    ? `<path d="M-6 -36 L-9 -9 M6 -36 L9 -9" stroke="${c.peau}" stroke-width="7.5" stroke-linecap="round"/>
       <path d="M-14 -56 H14 L15 -33 Q8 -31 2 -33 L0 -44 L-2 -33 Q-8 -31 -15 -33Z" fill="${c.bas}"/><path d="M0 -50 L0 -44" stroke="${c.basO}" stroke-width="1.5"/>`
    : `<path d="M-14 -56 H14 L13 -9 Q9 -7 5 -9 L1 -42 L-1 -42 L-5 -9 Q-9 -7 -13 -9Z" fill="${c.bas}"/><path d="M4 -40 L7 -12" stroke="${c.basO}" stroke-width="2.5" stroke-linecap="round"/>`;
  const chaussure = (sx) => `<g transform="translate(${sx * 9} 0) scale(${sx * .8} .8)" style="transform-box:view-box"><path d="M-6 -12 H3 Q11 -11 12 -4 L12 -1 H-7 Q-8 -7 -6 -12Z" fill="#E9EEF2" stroke="#5B6B78" stroke-width="1.4"/><path d="M-7 -1.5 H12" stroke="#E2362B" stroke-width="3"/><path d="M0 -10 L3 -8 M1 -12 L4 -10" stroke="#5B6B78" stroke-width="1.2"/></g>`;
  const bras = (sx) => `<g class="agite ${sx < 0 ? "g" : "d"}" style="animation-delay:${delai + (sx < 0 ? 0 : .2)}s"><g transform="scale(${sx} 1)" style="transform-box:view-box">
      <path d="M13 -84 Q27 -92 30 -103 Q33 -113 31 -121" fill="none" stroke="${c.peau}" stroke-width="7" stroke-linecap="round"/>
      <path d="M13 -84 Q27 -92 30 -103 Q33 -113 31 -121" fill="none" stroke="${c.ombre}" stroke-width="2" stroke-linecap="round" opacity=".5" transform="translate(1.6 0)" style="transform-box:view-box"/>
      <path d="M11 -86 Q18 -90 23 -94" fill="none" stroke="${c.haut}" stroke-width="10" stroke-linecap="round"/>
      <g transform="translate(31 -124) rotate(8)" style="transform-box:view-box"><ellipse rx="4.6" ry="5.4" fill="${c.peau}"/><path d="M-3.5 -2 Q-7 -1 -6 3" fill="none" stroke="${c.peau}" stroke-width="3" stroke-linecap="round"/><path d="M-2 -4.5 V-1 M0.3 -5 V-1 M2.6 -4.5 V-1" stroke="${c.ombre}" stroke-width=".9" stroke-linecap="round"/></g>
    </g></g>`;
  return `<g transform="translate(${x} ${y}) scale(${echelle})" style="transform-box:view-box">
    <ellipse class="ombre-saut" cx="0" cy="0" rx="20" ry="4.5" fill="#7A4A10" opacity=".25" style="animation-delay:${delai}s"/>
    <g class="saute2" style="animation-delay:${delai}s">
      ${jambes}${chaussure(-1)}${chaussure(1)}
      <path d="M-14 -86 Q0 -91 14 -86 Q17 -70 15 -52 Q0 -48 -15 -52 Q-17 -70 -14 -86Z" fill="${c.haut}"/>
      <path d="M6 -88 Q16 -84 15 -52 Q10 -50 6 -50 Q11 -70 6 -88Z" fill="${c.hautO}" opacity=".7"/>
      <path d="M-14 -55 Q0 -51 15 -55" fill="none" stroke="${c.hautO}" stroke-width="2"/>
      ${i % 2 ? `<path d="M-6 -80 l1.6 3.4 3.7 .5 -2.7 2.6 .7 3.7 -3.3 -1.8 -3.3 1.8 .7 -3.7 -2.7 -2.6 3.7 -.5Z" fill="#fff" opacity=".85" transform="translate(6 4)" style="transform-box:view-box"/>` : `<path d="M-15.5 -76 Q0 -72 15.8 -76 M-16 -66 Q0 -62 16 -66" fill="none" stroke="#fff" stroke-width="3.2" opacity=".85"/>`}
      ${bras(-1)}${bras(1)}
      <rect x="-4" y="-96" width="8" height="10" rx="3" fill="${c.ombre}"/>
      <path d="M-6 -88 Q0 -84 6 -88" fill="none" stroke="${c.hautO}" stroke-width="2.4" stroke-linecap="round"/>
      ${derriere}
      <ellipse cx="-15.5" cy="-106" rx="3" ry="4" fill="${c.ombre}"/><ellipse cx="15.5" cy="-106" rx="3" ry="4" fill="${c.ombre}"/>
      <ellipse cx="0" cy="-108" rx="15.5" ry="16.5" fill="${c.peau}"/>
      <path d="M-15 -101 Q0 -88 15 -101 Q12 -92 0 -91.5 Q-12 -92 -15 -101Z" fill="${c.ombre}" opacity=".35"/>
      ${devant}
      <path d="M-9.5 -115 Q-6 -117.5 -2.5 -115.5 M2.5 -115.5 Q6 -117.5 9.5 -115" fill="none" stroke="${c.cheveux}" stroke-width="1.5" stroke-linecap="round"/>
      ${oeil(-6)}${oeil(6)}
      <path d="M-0.8 -105 Q0.6 -102.6 -1.2 -101.8" fill="none" stroke="${c.ombre}" stroke-width="1.3" stroke-linecap="round"/>
      <ellipse cx="-10" cy="-101.5" rx="3.2" ry="2" fill="#F07C7C" opacity=".45"/><ellipse cx="10" cy="-101.5" rx="3.2" ry="2" fill="#F07C7C" opacity=".45"/>
      <path d="M-5.5 -99.5 Q0 -98.5 5.5 -99.5 Q5 -93 0 -92.5 Q-5 -93 -5.5 -99.5Z" fill="#7A2230"/>
      <path d="M-4.6 -99.2 Q0 -98.4 4.6 -99.2 L4.2 -97.6 Q0 -97 -4.2 -97.6Z" fill="#fff"/>
      <path d="M-3 -93.6 Q0 -96.4 3 -93.6 Q0 -92.6 -3 -93.6Z" fill="#F08A96"/>
    </g></g>`;
}

/* Voilier d'une équipe : la couleur de la voile dépend du nom. */
const VOILES = ["#F2603F", "#FFC233", "#7B5CD6", "#2E8B57", "#E0489A", "#1F7ACF", "#F28C28", "#19A7A8"];
export function couleurEquipe(nom) { let h = 0; for (const c of nom) h = (h * 31 + c.charCodeAt(0)) >>> 0; return VOILES[h % VOILES.length]; }
export function bateau(couleur, taille = 34) {
  return `<svg class="bateau" width="${taille}" height="${taille}" viewBox="0 0 40 40" aria-hidden="true">
    <path d="M20 4 V26" stroke="#5B3A1E" stroke-width="2"/>
    <path d="M21 5 L35 23 H21Z" fill="${couleur}"/><path d="M19 9 L8 23 H19Z" fill="#fff" opacity=".92"/>
    <path d="M5 26 H35 L30 34 H10Z" fill="#7A3E1D"/><path d="M5 26 H35" stroke="#A9672F" stroke-width="2"/></svg>`;
}

/* Éléments communs */
const palmier = (x, y, e = 1, cl = "sway") => `<g transform="translate(${x} ${y}) scale(${e})"><g class="${cl}">
  <path d="M0 0 Q-8 -50 4 -100" stroke="#8A5A2B" stroke-width="10" fill="none" stroke-linecap="round"/>
  <g transform="translate(4 -100)" fill="#2E8B57"><path d="M0 0 Q-30 -22 -58 -4 Q-30 -8 0 6Z"/><path d="M0 0 Q30 -26 60 -8 Q30 -10 0 6Z"/>
  <path d="M0 0 Q-18 -38 -42 -42 Q-18 -26 0 4Z"/><path d="M0 0 Q20 -40 46 -40 Q20 -24 0 4Z"/><path d="M0 0 Q-8 -46 4 -62 Q10 -40 0 4Z"/></g>
  <circle cx="2" cy="-96" r="5" fill="#6B3E1B"/><circle cx="9" cy="-93" r="5" fill="#6B3E1B"/></g></g>`;
const caisse = (x, y, e = 1, rot = 0) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${e})"><rect x="-22" y="-22" width="44" height="44" rx="4" fill="#B9763A" stroke="#6F4217" stroke-width="3"/>
  <path d="M-22 -22 L22 22 M22 -22 L-22 22" stroke="#6F4217" stroke-width="3"/><rect x="-22" y="-6" width="44" height="12" fill="#C98643" opacity=".55"/></g>`;
const nuage = (x, y, e = 1, cl = "derive") => `<g transform="translate(${x} ${y}) scale(${e})"><g class="${cl}" fill="#fff" opacity=".92"><ellipse cx="0" cy="0" rx="36" ry="13"/><ellipse cx="-18" cy="-9" rx="18" ry="12"/><ellipse cx="12" cy="-12" rx="20" ry="14"/></g></g>`;
const vagues = (y, couleur, cl = "houle") => `<g class="${cl}"><path d="M-80 ${y} q40 -16 80 0${" t80 0".repeat(14)} V420 H-80Z" fill="${couleur}"/></g>`;

const cadre = (contenu, defs = "", etiquette = "") =>
  `<svg viewBox="0 0 800 320" role="img" aria-label="${etiquette}" preserveAspectRatio="xMidYMid slice"><defs>${defs}</defs>${contenu}</svg>`;

/* ───── Les 5 zones ───── */
export const SCENES = {
  1: () => cadre(`
    <rect width="800" height="320" fill="url(#e1ciel)"/><circle cx="650" cy="70" r="34" fill="#FFD25A"/><circle cx="650" cy="70" r="50" fill="#FFF3B0" opacity=".3" class="pulse"/>
    ${nuage(140, 60)}${nuage(430, 40, .8, "derive lent")}
    <rect y="150" width="800" height="60" fill="#27B3BD"/>${vagues(172, "#1E9FAB")}
    <g transform="translate(560 150)"><path d="M-110 20 L-80 70 Q0 90 90 70 L120 14 Q10 30 -110 20Z" fill="#7A3E1D" stroke="#4F2810" stroke-width="3"/>
      <path d="M-40 20 V-70 M-40 -60 L-6 -34 L-40 -30" stroke="#4F2810" stroke-width="5" fill="#EFE3C4"/><path d="M30 20 L40 -20" stroke="#4F2810" stroke-width="5"/>
      <path d="M-60 40 H80 M-52 56 H70" stroke="#4F2810" stroke-width="3"/></g>
    <path d="M-10 250 Q200 190 420 232 Q620 266 810 220 V320 H-10Z" fill="#F0CE86"/><path d="M-10 280 Q220 240 440 270 Q640 296 810 262 V320 H-10Z" fill="#E6BD6C"/>
    ${caisse(120, 262, 1.1, -6)}${caisse(185, 272, .9, 8)}${caisse(250, 262, 1, -3)}
    ${palmier(40, 270, 1)}
    <g transform="translate(420 288)"><g class="crabe"><ellipse cx="0" cy="0" rx="14" ry="9" fill="#E24B34"/><circle cx="-6" cy="-9" r="3" fill="#fff"/><circle cx="6" cy="-9" r="3" fill="#fff"/><path d="M-14 -2 l-10 -8 M14 -2 l10 -8" stroke="#E24B34" stroke-width="4" stroke-linecap="round"/></g></g>`,
    `<linearGradient id="e1ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FDCF2"/><stop offset="1" stop-color="#D9F6F1"/></linearGradient>`, "La plage et l'épave du navire"),

  2: () => cadre(`
    <rect width="800" height="320" fill="url(#e2fond)"/>
    <g fill="#1F6B43" opacity=".65"><circle cx="90" cy="60" r="70"/><circle cx="200" cy="30" r="60"/><circle cx="640" cy="50" r="75"/><circle cx="760" cy="90" r="60"/></g>
    <g stroke="#5B3A1E" stroke-width="22" stroke-linecap="round"><path d="M110 330 V50"/><path d="M690 330 V40"/></g>
    <g fill="none" stroke="#2E8B57" stroke-width="6" stroke-linecap="round"><path class="liane" d="M150 0 Q170 80 140 150"/><path class="liane l2" d="M320 0 Q300 70 330 130"/><path class="liane" d="M520 0 Q545 90 510 170"/><path class="liane l2" d="M610 0 Q590 60 620 120"/></g>
    <path d="M110 190 Q400 235 690 180" stroke="#7A4A22" stroke-width="7" fill="none"/><path d="M110 218 Q400 264 690 208" stroke="#7A4A22" stroke-width="7" fill="none"/>
    <g fill="#B77A3C" stroke="#6F4217" stroke-width="2"><rect x="150" y="214" width="34" height="11" rx="2" transform="rotate(4 150 214)"/><rect x="200" y="221" width="34" height="11" rx="2" transform="rotate(5 200 221)"/>
      <rect x="250" y="226" width="34" height="11" rx="2" transform="rotate(2 250 226)"/><rect x="305" y="229" width="34" height="11" rx="2" transform="rotate(-2 305 229)"/><rect x="460" y="228" width="34" height="11" rx="2" transform="rotate(-4 460 228)"/>
      <rect x="515" y="222" width="34" height="11" rx="2" transform="rotate(-5 515 222)"/><rect x="570" y="215" width="34" height="11" rx="2" transform="rotate(-6 570 215)"/></g>
    <path d="M-10 296 Q200 262 400 290 Q600 316 810 276 V320 H-10Z" fill="#245F3A"/>
    <g transform="translate(655 112)"><g class="perroquet"><ellipse cx="0" cy="0" rx="14" ry="20" fill="#E2362B"/><circle cx="2" cy="-22" r="11" fill="#E2362B"/><path d="M10 -24 q10 2 8 10 q-6 -2 -8 -4Z" fill="#FFC233"/><circle cx="4" cy="-25" r="2.4" fill="#fff"/><circle cx="4.5" cy="-25" r="1.1" fill="#111"/>
      <path d="M-4 16 L-14 40 L2 28Z" fill="#1F7ACF"/><path d="M-12 -2 Q-26 8 -16 22Z" fill="#FFC233"/></g></g>
    <g class="lucioles" fill="#FFF3A0"><circle cx="260" cy="120" r="3"/><circle cx="410" cy="90" r="2.5"/><circle cx="560" cy="130" r="3"/></g>`,
    `<linearGradient id="e2fond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FC98B"/><stop offset="1" stop-color="#2E8B57"/></linearGradient>`, "La forêt et le pont de lianes"),

  3: () => cadre(`
    <rect width="800" height="320" fill="url(#e3ciel)"/>
    <g class="fumee" fill="#5C4650" opacity=".7"><circle cx="400" cy="70" r="22"/><circle cx="420" cy="38" r="28"/><circle cx="388" cy="6" r="30"/></g>
    <path d="M150 320 L330 90 H470 L650 320Z" fill="#5A3A3A"/><path d="M330 90 H470 L452 112 L420 100 L396 118 L366 102 L348 112Z" fill="#FF7A2F"/>
    <path class="lave" d="M400 112 Q392 170 372 214 Q420 200 430 250 Q448 190 430 130Z" fill="#FF9B3D"/>
    <path d="M-10 300 Q180 250 360 290 Q560 322 810 270 V320 H-10Z" fill="#3A2530"/>
    ${[0, 1, 2].map(i => `<g transform="translate(${250 + i * 150} 262)"><path d="M-34 0 Q-38 -36 -24 -42 H24 Q38 -36 34 0Z" fill="#2E2A33" stroke="#17141B" stroke-width="3"/>
      <rect x="-30" y="-48" width="60" height="9" rx="4" fill="#4A4553"/><g class="flamme" style="animation-delay:${i * .25}s"><path d="M-18 6 Q-10 -18 0 6 Q8 -22 18 6Z" fill="#FFB02E"/><path d="M-9 6 Q-3 -8 0 6 Q4 -10 9 6Z" fill="#FF5A2A"/></g>
      <text x="0" y="-18" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="24" fill="#FFD25A">${i + 1}</text></g>`).join("")}
    <g class="braises" fill="#FFB02E"><circle cx="300" cy="60" r="3"/><circle cx="520" cy="80" r="3"/><circle cx="470" cy="30" r="2.5"/></g>`,
    `<linearGradient id="e3ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B2B5E"/><stop offset=".6" stop-color="#C2495B"/><stop offset="1" stop-color="#FF9B3D"/></linearGradient>`, "Le volcan et ses trois creusets"),

  4: () => cadre(`
    <rect width="800" height="320" fill="url(#e4fond)"/>
    <g fill="#5C6FB8"><path d="M0 0 H800 V30 Q760 50 740 24 L722 90 L704 28 Q650 60 620 26 L596 110 L574 30 Q520 52 490 24 L466 80 L444 26 Q380 56 340 24 L318 96 L296 30 Q230 56 200 24 L180 84 L160 28 Q100 52 70 22 L50 70 L30 26 Q10 34 0 30Z"/></g>
    <g class="cristal" fill="#9FF3FF"><path d="M90 250 L112 190 L134 250Z"/><path d="M130 258 L146 220 L162 258Z"/><path d="M660 252 L684 180 L708 252Z"/><path d="M702 258 L716 226 L730 258Z"/></g>
    <path d="M-10 296 Q200 262 420 292 Q620 316 810 280 V320 H-10Z" fill="#2B3566"/>
    <rect x="220" y="236" width="360" height="22" rx="6" fill="#6B6FA0"/><rect x="250" y="258" width="26" height="42" fill="#565A8A"/><rect x="524" y="258" width="26" height="42" fill="#565A8A"/>
    <g transform="translate(320 236) scale(1.4)"><path d="M-22 0 L-12 -40 H12 L22 0Z" fill="#6FB8FF" opacity=".9" stroke="#2B6DC4" stroke-width="3"/><rect x="-9" y="-52" width="18" height="12" fill="#E8F3FF" stroke="#2B6DC4" stroke-width="3"/><path d="M-18 -10 H18" stroke="#fff" stroke-width="3" opacity=".7"/>
      <text x="0" y="-14" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="12" fill="#0F2A43">bleu</text></g>
    <g transform="translate(480 236) scale(1.4)"><path d="M-22 0 L-12 -40 H12 L22 0Z" fill="#FF7B7B" opacity=".9" stroke="#C42B2B" stroke-width="3"/><rect x="-9" y="-52" width="18" height="12" fill="#FFECEC" stroke="#C42B2B" stroke-width="3"/><path d="M-18 -10 H18" stroke="#fff" stroke-width="3" opacity=".7"/>
      <text x="0" y="-14" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="11" fill="#0F2A43">rouge</text></g>
    <g class="flocons" fill="#fff"><circle cx="200" cy="120" r="3"/><circle cx="400" cy="150" r="2.5"/><circle cx="560" cy="110" r="3"/><circle cx="330" cy="90" r="2"/></g>`,
    `<linearGradient id="e4fond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D2552"/><stop offset="1" stop-color="#3E4D9A"/></linearGradient>`, "La grotte et ses deux flacons"),

  5: () => cadre(`
    <rect width="800" height="320" fill="url(#e5ciel)"/><circle cx="130" cy="64" r="32" fill="#FFD25A"/>
    ${nuage(520, 50, .9)}
    <rect y="130" width="800" height="70" fill="#27B3BD"/>${vagues(150, "#1E9FAB")}
    <path d="M-10 230 Q200 180 420 214 Q620 246 810 206 V320 H-10Z" fill="#F0CE86"/><path d="M-10 276 Q220 240 440 262 Q640 286 810 252 V320 H-10Z" fill="#E6BD6C"/>
    ${palmier(700, 250, 1.1)}${palmier(60, 262, .9, "sway lent")}
    <g transform="translate(400 238)"><ellipse cx="0" cy="34" rx="96" ry="12" fill="#000" opacity=".15"/>
      <rect x="-80" y="-20" width="160" height="56" rx="8" fill="#9A5A25" stroke="#5B3412" stroke-width="4"/>
      <path d="M-80 -20 Q0 -68 80 -20Z" fill="#B36B2C" stroke="#5B3412" stroke-width="4"/>
      <path d="M-40 -20 V36 M40 -20 V36" stroke="#5B3412" stroke-width="5"/><path d="M-80 4 H80" stroke="#C99A3B" stroke-width="5"/>
      <rect x="-13" y="-8" width="26" height="30" rx="4" fill="#FFC233" stroke="#8A5A10" stroke-width="3"/><circle cx="0" cy="3" r="4" fill="#8A5A10"/><rect x="-3" y="4" width="6" height="12" rx="2" fill="#8A5A10"/>
      <g class="eclat" fill="#FFF3A0"><path d="M-100 -30 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4Z"/><path d="M96 -40 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3Z"/></g></g>`,
    `<linearGradient id="e5ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ED3F2"/><stop offset="1" stop-color="#E7F8F3"/></linearGradient>`, "La crique et le coffre du trésor"),
};

/* Salle d'attente : le navire attend le départ. */
export const SCENE_ATTENTE = () => cadre(`
  <rect width="800" height="320" fill="url(#atciel)"/><circle cx="660" cy="76" r="34" fill="#FFD25A"/>${nuage(150, 70)}${nuage(420, 48, .8, "derive lent")}
  <rect y="170" width="800" height="150" fill="#27B3BD"/>${vagues(186, "#1E9FAB")}
  <g transform="translate(330 150)"><g class="bob"><path d="M0 -10 V-110" stroke="#4F2810" stroke-width="7"/><path d="M4 -104 L86 -28 H4Z" fill="#F2603F"/><path d="M-4 -92 L-70 -28 H-4Z" fill="#FFF7E0"/>
    <path d="M-100 -14 H110 L84 52 H-72Z" fill="#7A3E1D" stroke="#4F2810" stroke-width="4"/><path d="M-100 -14 H110" stroke="#A9672F" stroke-width="5"/>
    ${[0, 1, 2, 3].map(i => `<circle cx="${-48 + i * 44}" cy="14" r="8" fill="#FFE9A8" stroke="#4F2810" stroke-width="3"/>`).join("")}</g></g>
  ${vagues(232, "#188B97", "houle lent")}`,
  `<linearGradient id="atciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FDCF2"/><stop offset="1" stop-color="#D9F6F1"/></linearGradient>`, "Le navire attend le départ");

/* Victoire : 4 enfants découvrent un trésor de pièces d'or dans un vieux coffre en bois. */
const piece = (x, y, e = 1, cl = "", d = 0) => `<g transform="translate(${x} ${y}) scale(${e})"><g class="${cl}" style="animation-delay:${d}s"><circle r="11" fill="#FFC72C" stroke="#B8860B" stroke-width="2.5"/><circle r="6.5" fill="none" stroke="#E0A413" stroke-width="2"/><path d="M-3 -2 L3 -2 M0 -5 V5" stroke="#E0A413" stroke-width="2"/></g></g>`;
export const SCENE_VICTOIRE = () => {
  const rayons = Array.from({ length: 14 }, (_, i) => `<path d="M0 0 L-26 -520 L26 -520Z" transform="rotate(${i * (360 / 14)})"/>`).join("");
  const volantes = Array.from({ length: 16 }, (_, i) => piece(400 + (i - 8) * 6, 300, 1, `jaillit j${i % 8}`, (i % 8) * 0.18)).join("");
  const tas = [[330, 296], [352, 290], [376, 294], [400, 288], [424, 294], [448, 290], [470, 296], [364, 280], [392, 276], [420, 280], [446, 278], [378, 268], [408, 266]]
    .map(([x, y], i) => piece(x, y, 1, "brille", i * .12)).join("");
  return `<svg viewBox="0 0 800 440" role="img" aria-label="Quatre enfants découvrent un coffre en bois rempli de pièces d'or" preserveAspectRatio="xMidYMid slice"><defs>
    <radialGradient id="vfond" cx=".5" cy=".62" r=".75"><stop offset="0" stop-color="#FFF1A8"/><stop offset=".45" stop-color="#FFC233"/><stop offset="1" stop-color="#F2603F"/></radialGradient></defs>
    <rect width="800" height="440" fill="url(#vfond)"/>
    <g transform="translate(400 330)" class="tourne" fill="#FFF7C2" opacity=".35">${rayons}</g>
    <path d="M-10 370 Q200 330 420 360 Q620 388 810 350 V440 H-10Z" fill="#F0CE86"/><path d="M-10 410 Q240 380 440 400 Q640 420 810 392 V440 H-10Z" fill="#E6BD6C"/>
    ${palmier(70, 380, 1, "sway lent")}${palmier(735, 384, .9)}
    <g transform="translate(400 372)"><ellipse cx="0" cy="22" rx="130" ry="14" fill="#000" opacity=".15"/>
      <rect x="-104" y="-44" width="208" height="70" rx="10" fill="#9A5A25" stroke="#5B3412" stroke-width="5"/>
      <path d="M-52 -44 V26 M52 -44 V26" stroke="#5B3412" stroke-width="6"/><path d="M-104 -12 H104" stroke="#C99A3B" stroke-width="6"/></g>
    <g class="couvercle"><g transform="translate(400 328)"><path d="M-104 0 L-104 -62 Q0 -120 104 -62 L104 0Z" fill="#B36B2C" stroke="#5B3412" stroke-width="5" transform="translate(0 -4) rotate(-6) translate(0 -28)"/></g></g>
    <g transform="translate(0 -6)">${tas}</g>${volantes}
    ${enfantVictoire(0, 180, 394, { echelle: 1.45, delai: 0 })}${enfantVictoire(1, 282, 400, { echelle: 1.4, delai: .25 })}
    ${enfantVictoire(2, 518, 400, { echelle: 1.4, delai: .12 })}${enfantVictoire(3, 620, 394, { echelle: 1.45, delai: .37 })}
    <g class="eclat" fill="#fff"><path d="M300 190 l5 13 13 5 -13 5 -5 13 -5 -13 -13 -5 13 -5Z"/><path d="M500 170 l4 11 11 4 -11 4 -4 11 -4 -11 -11 -4 11 -4Z"/><path d="M400 120 l6 15 15 6 -15 6 -6 15 -6 -15 -15 -6 15 -6Z"/></g></svg>`;
};

/* Fin pour les équipes qui ne gagnent pas : fête et confettis. */
export const SCENE_FIN = () => {
  const cols = ["#F2603F", "#FFC233", "#19A7A8", "#7B5CD6", "#2E8B57", "#E0489A"];
  const confettis = Array.from({ length: 36 }, (_, i) => `<rect class="confetti" x="${(i * 53) % 800}" y="-20" width="9" height="14" rx="2" fill="${cols[i % 6]}" style="animation-delay:${(i % 12) * .35}s;animation-duration:${3.2 + (i % 5) * .5}s"/>`).join("");
  return `<svg viewBox="0 0 800 400" role="img" aria-label="Quatre enfants fêtent la fin de la chasse au trésor" preserveAspectRatio="xMidYMid slice"><defs>
    <linearGradient id="ffond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ED3F2"/><stop offset="1" stop-color="#E7F8F3"/></linearGradient></defs>
    <rect width="800" height="400" fill="url(#ffond)"/><circle cx="130" cy="70" r="34" fill="#FFD25A"/>${nuage(560, 60)}
    <rect y="200" width="800" height="70" fill="#27B3BD"/>${vagues(220, "#1E9FAB")}
    <path d="M-10 300 Q200 258 420 288 Q620 316 810 280 V400 H-10Z" fill="#F0CE86"/><path d="M-10 350 Q240 316 440 336 Q640 354 810 326 V400 H-10Z" fill="#E6BD6C"/>
    ${palmier(80, 330, 1.1)}${palmier(725, 336, 1, "sway lent")}
    ${enfant(0, 250, 238, { echelle: 1.5, classe: "saute", bras: "haut", delai: 0 })}${enfant(1, 340, 244, { echelle: 1.5, classe: "saute", bras: "haut", delai: .2 })}
    ${enfant(2, 460, 244, { echelle: 1.5, classe: "saute", bras: "haut", delai: .1 })}${enfant(3, 550, 238, { echelle: 1.5, classe: "saute", bras: "haut", delai: .3 })}
    <g transform="translate(670 170)"><g class="perroquet"><ellipse cx="0" cy="0" rx="16" ry="22" fill="#E2362B"/><circle cx="2" cy="-24" r="12" fill="#E2362B"/><path d="M11 -26 q11 2 9 11 q-7 -2 -9 -5Z" fill="#FFC233"/><circle cx="5" cy="-28" r="2.6" fill="#fff"/><circle cx="5.6" cy="-28" r="1.2" fill="#111"/>
      <path d="M-4 18 L-16 46 L2 32Z" fill="#1F7ACF"/><path d="M-14 -2 Q-30 10 -18 26Z" fill="#FFC233"/></g></g>
    ${confettis}</svg>`;
};

/* Carte de départ : petit navire + île, pour l'accueil. */
export const SCENE_ACCUEIL = () => cadre(`
  <rect width="800" height="320" fill="url(#acciel)"/><circle cx="90" cy="70" r="36" fill="#FFD25A"/><circle cx="90" cy="70" r="54" fill="#FFF3B0" opacity=".3" class="pulse"/>
  ${nuage(300, 60)}${nuage(560, 40, .8, "derive lent")}
  <rect y="190" width="800" height="130" fill="#27B3BD"/>${vagues(206, "#1E9FAB")}
  <g transform="translate(560 200)"><path d="M-140 30 Q-120 -30 -60 -34 Q-20 -70 30 -40 Q90 -52 130 30Z" fill="#F0CE86"/><path d="M-60 -34 Q-20 -70 30 -40" fill="#2E8B57" stroke="none"/>
    ${palmier(10, 10, .8)}<g transform="translate(-70 -4)"><path d="M0 0 V-34" stroke="#4F2810" stroke-width="4"/><path d="M2 -34 L26 -26 L2 -18Z" fill="#F2603F"/></g>
    <text x="52" y="22" font-family="Fredoka, sans-serif" font-weight="700" font-size="30" fill="#E24B34">X</text></g>
  <g transform="translate(190 200)"><g class="bob"><path d="M0 -10 V-92" stroke="#4F2810" stroke-width="6"/><path d="M4 -88 L68 -26 H4Z" fill="#F2603F"/><path d="M-4 -78 L-54 -26 H-4Z" fill="#FFF7E0"/>
    <path d="M-80 -12 H90 L68 42 H-58Z" fill="#7A3E1D" stroke="#4F2810" stroke-width="4"/></g></g>${vagues(250, "#188B97", "houle lent")}`,
  `<linearGradient id="acciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FDCF2"/><stop offset="1" stop-color="#D9F6F1"/></linearGradient>`, "Un navire et une île au trésor");
