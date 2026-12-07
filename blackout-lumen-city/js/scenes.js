/* © 2026 Claude PETINIOT – Tous droits réservés
   Illustrations originales en SVG (aucune image extérieure) : Lumen City de nuit, secteur par secteur,
   puis la ville verte au lever du jour pour la victoire. Animations coupées si « moins d'animations » est demandé. */

const W = 1200, H = 700;
let compteur = 0;
const calme = () => typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
const rotation = (duree) => calme() ? "" : `<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="${duree}s" repeatCount="indefinite"/>`;
const graine = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;

/* Couleur stable d'une équipe, tirée de son nom. */
export const PALETTE = ["#3cf0ff", "#ff3df2", "#ffb13c", "#5dffb0", "#8a5cff", "#ff6b6b", "#ffe14d", "#4da3ff", "#c6ff4d", "#ff9de6"];
export function couleurEquipe(nom) {
  let h = 0; for (const c of String(nom)) h = (h * 31 + c.codePointAt(0)) >>> 0;
  return PALETTE[h % PALETTE.length];
}

function defsNuit(p) {
  return `<defs>
  <linearGradient id="${p}ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1f5c"/><stop offset=".55" stop-color="#0d1a44"/><stop offset="1" stop-color="#060d22"/></linearGradient>
  <radialGradient id="${p}lune" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfe8ff" stop-opacity=".9"/><stop offset=".25" stop-color="#8ab8ff" stop-opacity=".25"/><stop offset="1" stop-color="#8ab8ff" stop-opacity="0"/></radialGradient>
  <linearGradient id="${p}tour" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1d2f63"/><stop offset=".6" stop-color="#101d45"/><stop offset="1" stop-color="#0a1330"/></linearGradient>
  <linearGradient id="${p}eau" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1a40"/><stop offset="1" stop-color="#030816"/></linearGradient>
  <linearGradient id="${p}fc" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#3cf0ff" stop-opacity=".55"/><stop offset="1" stop-color="#3cf0ff" stop-opacity="0"/></linearGradient>
  <linearGradient id="${p}fm" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff3df2" stop-opacity=".45"/><stop offset="1" stop-color="#ff3df2" stop-opacity="0"/></linearGradient>
  <linearGradient id="${p}pan" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a4c9a"/><stop offset="1" stop-color="#0d1f4d"/></linearGradient>
  <radialGradient id="${p}halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#5dffb0" stop-opacity=".42"/><stop offset="1" stop-color="#5dffb0" stop-opacity="0"/></radialGradient>
  <radialGradient id="${p}halom" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3df2" stop-opacity=".35"/><stop offset="1" stop-color="#ff3df2" stop-opacity="0"/></radialGradient>
  <filter id="${p}lueur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="${p}flou"><feGaussianBlur stdDeviation="2.2"/></filter>
  </defs>`;
}

/* Tours végétalisées (plan moyen). lum : 0 éteinte, 1 rallumée. */
function tour(p, r, x, h, w, lum, base = 520) {
  const y = base - h;
  let s = `<path d="M${x} ${base + 20} V${y + 30} Q${x} ${y} ${x + w / 2} ${y} Q${x + w} ${y} ${x + w} ${y + 30} V${base + 20}Z" fill="url(#${p}tour)" stroke="rgba(60,240,255,.12)"/>`;
  for (let k = y + 40; k < base; k += 46) {
    s += `<path d="M${x - 8} ${k} Q${x + w / 2} ${k + 14} ${x + w + 8} ${k}" stroke="${lum ? "#5dffb0" : "#3a5a8a"}" stroke-width="2" fill="none" opacity="${lum ? .8 : .35}"/>`;
    for (let q = x + 4; q < x + w - 6; q += 14) s += `<circle cx="${(q + r() * 6).toFixed(1)}" cy="${k - 4}" r="${(4 + r() * 4).toFixed(1)}" fill="${lum ? "#1f7a5a" : "#16334a"}"/>`;
  }
  for (let k = y + 52; k < base - 10; k += 23) for (let q = x + 12; q < x + w - 12; q += 16) {
    const on = lum ? r() > .25 : r() > .94;
    s += `<rect x="${q}" y="${k}" width="8" height="11" rx="1.5" fill="${on ? (lum ? "#ffe7a8" : "#6fd8ff") : "#0b1736"}" opacity="${on ? .9 : .7}"/>`;
  }
  return s;
}

/* Éléments de premier plan propres à chaque secteur. on = secteur rallumé. */
const DECOR = {
  1: (p, on) => { // centrale solaire : champ de panneaux et poste de commande
    let s = `<g transform="translate(70 560)">`;
    for (let i = 0; i < 7; i++) for (let j = 0; j < 2; j++) {
      const x = i * 62 + j * 24, y = j * 38;
      s += `<path d="M${x} ${y + 26} L${x + 18} ${y} H${x + 66} L${x + 48} ${y + 26}Z" fill="url(#${p}pan)" stroke="${on ? "#3cf0ff" : "#2b4a86"}" stroke-width="1.2"/>` +
        `<path d="M${x + 9} ${y + 13} H${x + 57} M${x + 34} ${y} L${x + 24} ${y + 26}" stroke="${on ? "#3cf0ff" : "#2b4a86"}" stroke-width=".8" opacity=".7"/>` +
        `<rect x="${x + 28}" y="${y + 26}" width="4" height="12" fill="#0e1a3e"/>`;
    }
    s += `<rect x="470" y="-30" width="120" height="90" rx="10" fill="#14224d" stroke="${on ? "#5dffb0" : "#ff3df2"}" stroke-opacity=".6"/>` +
      `<rect x="486" y="-14" width="88" height="22" rx="4" fill="${on ? "#5dffb0" : "#0a1330"}" opacity="${on ? .8 : 1}" ${on ? "" : 'class="clign"'}/>` +
      `<text x="530" y="40" fill="${on ? "#5dffb0" : "#ff3df2"}" font-family="JetBrains Mono, monospace" font-size="13" text-anchor="middle">${on ? "EN LIGNE" : "HORS LIGNE"}</text></g>`;
    return s;
  },
  2: (p, on) => { // viaduc courbe et rame de tramway
    let s = `<path d="M-20 640 Q600 560 1220 640" stroke="#1a2c5e" stroke-width="26" fill="none"/>` +
      `<path d="M-20 628 Q600 548 1220 628" stroke="${on ? "#3cf0ff" : "#ff3df2"}" stroke-width="2" fill="none" opacity="${on ? .9 : .35}" ${on ? "" : 'class="clign"'}/>`;
    for (let x = 60; x < 1200; x += 150) { const y = 640 - 80 * Math.sin(Math.PI * (x + 20) / 1240); s += `<rect x="${x}" y="${y.toFixed(0)}" width="14" height="${(H - y).toFixed(0)}" fill="#0e1a3e"/>`; }
    s += `<g transform="translate(470 560)"><g ${on ? 'class="roule"' : ""}><rect width="300" height="46" rx="20" fill="#14224d" stroke="${on ? "#3cf0ff" : "#ff3df2"}" stroke-opacity=".6"/>`;
    for (let q = 24; q < 280; q += 34) s += `<rect x="${q}" y="12" width="24" height="16" rx="4" fill="${on ? "#ffe7a8" : "#0a1330"}" opacity="${on ? .85 : 1}"/>`;
    return s + `<rect x="8" y="34" width="284" height="3" fill="${on ? "#3cf0ff" : "#ff3df2"}" opacity=".6"/></g></g>`;
  },
  3: (p, on) => { // data center : bâtiment bas, baies de serveurs, ventilateurs sur le toit
    let s = `<g transform="translate(330 520)"><rect width="540" height="130" rx="8" fill="#101c44" stroke="rgba(60,240,255,.25)"/>`;
    for (let i = 0; i < 12; i++) {
      s += `<rect x="${18 + i * 43}" y="22" width="32" height="86" rx="3" fill="#0a1330" stroke="#22356b"/>`;
      for (let j = 0; j < 7; j++) s += `<rect x="${23 + i * 43}" y="${30 + j * 11}" width="${on ? 22 : 6}" height="3" rx="1" fill="${on ? (j % 3 ? "#3cf0ff" : "#5dffb0") : "#ff3df2"}" opacity="${on ? .85 : (j % 3 ? .15 : .7)}" ${!on && j % 3 === 0 ? 'class="clign"' : ""}/>`;
    }
    [90, 270, 450].forEach(x => {
      s += `<g transform="translate(${x} -18)"><circle r="26" fill="#14224d" stroke="${on ? "#3cf0ff" : "#3a5a8a"}" stroke-width="2"/>` +
        `<g>${on ? rotation(2.5) : ""}<path d="M0 -20 Q8 -6 0 0 Q-8 -6 0 -20Z M17 10 Q2 8 0 0 Q8 -3 17 10Z M-17 10 Q-8 -3 0 0 Q-2 8 -17 10Z" fill="${on ? "#3cf0ff" : "#3a5a8a"}"/></g></g>`;
    });
    s += `<text x="270" y="124" fill="${on ? "#5dffb0" : "#ff3df2"}" font-family="JetBrains Mono, monospace" font-size="12" text-anchor="middle">${on ? "REFROIDISSEMENT OK · 21 °C" : "ALERTE TEMPÉRATURE"}</text></g>`;
    return s;
  },
  4: (p, on) => { // atelier : hangar ouvert et drones
    let s = `<g transform="translate(250 500)"><path d="M0 150 V60 Q350 -40 700 60 V150Z" fill="#101c44" stroke="rgba(138,92,255,.4)"/>` +
      `<path d="M120 150 V90 Q350 30 580 90 V150Z" fill="${on ? "#163a5a" : "#070f24"}"/>`;
    for (let i = 0; i < 5; i++) {
      const x = 170 + i * 90, y = on ? 30 - (i % 2) * 40 : 128;
      s += `<g transform="translate(${x} ${y})"><g ${on ? `class="plane" style="animation-delay:${i * .4}s"` : ""}><ellipse rx="22" ry="6" fill="#0e1a3e" stroke="${on ? "#3cf0ff" : "#3a5a8a"}"/>` +
        `<line x1="-32" y1="-6" x2="32" y2="-6" stroke="${on ? "#3cf0ff" : "#3a5a8a"}" stroke-width="2"/><circle cy="3" r="2.6" fill="${on ? "#5dffb0" : "#ff3df2"}"/></g></g>`;
    }
    return s + `</g>`;
  },
  5: (p, on) => { // cœur du réseau : grande tour et anneaux d'énergie
    let s = `<g transform="translate(600 0)"><ellipse cx="0" cy="250" rx="${on ? 220 : 120}" ry="${on ? 260 : 150}" fill="url(#${p}${on ? "halo" : "halom"})"/>` +
      `<path d="M-46 640 L-30 170 L0 90 L30 170 L46 640Z" fill="#14224d" stroke="${on ? "#5dffb0" : "#ff3df2"}" stroke-opacity=".7"/>` +
      `<path d="M0 90 V20" stroke="${on ? "#5dffb0" : "#ff3df2"}" stroke-width="3" filter="url(#${p}lueur)"/>`;
    [180, 260, 340].forEach((y, i) => { s += `<ellipse cx="0" cy="${y}" rx="${86 - i * 6}" ry="16" fill="none" stroke="${on ? "#5dffb0" : "#8a5cff"}" stroke-width="2.5" opacity="${on ? .95 : .4}" ${on ? 'class="pulse"' : 'class="clign"'} filter="url(#${p}lueur)"/>`; });
    for (let y = 200; y < 620; y += 26) s += `<rect x="-14" y="${y}" width="28" height="10" rx="2" fill="${on ? "#ffe7a8" : "#0b1736"}" opacity="${on ? .9 : .8}"/>`;
    return s + `</g>`;
  },
};

/* Ville de nuit. porte : secteur mis en avant ; allumes : nombre de secteurs déjà rallumés. */
export function ville({ porte = 1, allumes = 0, decor = true, decorAllume = false } = {}) {
  const p = "v" + (++compteur) + "-", r = graine(7 + porte);
  let s = `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Lumen City dans le noir, ${allumes} secteur(s) rallumé(s) sur 5">${defsNuit(p)}
  <rect width="${W}" height="${H}" fill="url(#${p}ciel)"/>`;
  for (let i = 0; i < 140; i++) s += `<circle cx="${(r() * W).toFixed(0)}" cy="${(r() * 330).toFixed(0)}" r="${(r() * 1.3 + .2).toFixed(1)}" fill="#fff" opacity="${(r() * .6 + .15).toFixed(2)}"/>`;
  s += `<circle cx="980" cy="110" r="150" fill="url(#${p}lune)"/><circle cx="980" cy="110" r="26" fill="#e6f2ff" opacity=".85"/>`;
  s += `<g opacity=".55" filter="url(#${p}flou)">`;
  for (let x = -20; x < W; x += 34 + r() * 30) { const h = 90 + r() * 170; s += `<rect x="${x.toFixed(0)}" y="${(470 - h).toFixed(0)}" width="${(26 + r() * 30).toFixed(0)}" height="${(h + 40).toFixed(0)}" fill="#18275a"/>`; }
  s += `</g><rect y="400" width="${W}" height="90" fill="#24307a" opacity=".18"/>`;
  [[170, "fc"], [430, "fm"], [710, "fc"], [1030, "fm"]].forEach(([x, f], i) => { if (i < allumes + 1) s += `<rect x="${x - 3}" y="0" width="6" height="470" fill="url(#${p}${f})" opacity=".7" class="clign"/>`; });
  const tours = [[40, 200, 90], [150, 300, 70], [240, 240, 110], [370, 360, 80], [470, 270, 120], [610, 330, 90], [720, 230, 100], [840, 380, 85], [950, 260, 110], [1080, 310, 90]];
  tours.forEach(([x, h, w], i) => { s += tour(p, r, x, h, w, i < allumes * 2); });
  if (allumes > 0) s += `<ellipse cx="${allumes * 120}" cy="420" rx="${180 + allumes * 90}" ry="200" fill="url(#${p}halo)"/>`;
  const lignes = [["#3cf0ff", "M0 585 H160 L200 545 H420 L450 575 H700"], ["#ff3df2", "M700 575 H860 L900 535 H1200"], ["#8a5cff", "M300 545 V470 H520 V430"], ["#3cf0ff", "M820 535 V450 H1000"]];
  lignes.forEach(([c, d], i) => {
    const vive = i < allumes;
    s += `<path d="${d}" stroke="${vive ? "#5dffb0" : c}" stroke-width="7" fill="none" opacity=".22" filter="url(#${p}flou)"/><path d="${d}" stroke="${vive ? "#5dffb0" : c}" stroke-width="2.2" fill="none" opacity="${vive ? 1 : .4}"/>`;
    if (vive || i === allumes) s += `<path d="${d}" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="18 102" class="flux" filter="url(#${p}lueur)"/>`;
  });
  s += `<rect y="${H - 70}" width="${W}" height="70" fill="url(#${p}eau)"/>`;
  for (let i = 0; i < 40; i++) s += `<rect x="${(r() * W).toFixed(0)}" y="${(H - 60 + r() * 55).toFixed(0)}" width="${(20 + r() * 60).toFixed(0)}" height="1.5" fill="${r() > .5 ? "#3cf0ff" : "#8a5cff"}" opacity="${(r() * .4).toFixed(2)}"/>`;
  if (decor && DECOR[porte]) s += DECOR[porte](p, decorAllume);
  s += `<g transform="translate(880 300)" filter="url(#${p}lueur)"><g class="plane"><ellipse rx="26" ry="7" fill="#0e1a3e" stroke="#3cf0ff"/><line x1="-40" y1="-6" x2="40" y2="-6" stroke="#3cf0ff"/><circle cy="3" r="3" fill="#ff3df2" class="clign"/><path d="M-6 8 L-60 120 H60 L6 8Z" fill="#3cf0ff" opacity=".08"/></g></g>`;
  s += `<text x="40" y="56" fill="#3cf0ff" font-family="JetBrains Mono, monospace" font-size="16" opacity=".85">${decor ? `SECTEUR ${porte} · PUISSANCE ${decorAllume ? 100 : 0} %` : `RÉSEAU · ${allumes}/5 SECTEURS`}</text>`;
  return s + `</svg>`;
}

/* Scènes des 5 portes : le secteur à rallumer est au premier plan, les secteurs précédents sont rallumés. */
export const SCENES = { 1: () => ville({ porte: 1, allumes: 0 }), 2: () => ville({ porte: 2, allumes: 1 }), 3: () => ville({ porte: 3, allumes: 2 }), 4: () => ville({ porte: 4, allumes: 3 }), 5: () => ville({ porte: 5, allumes: 4 }) };

/* Courte animation « secteur rallumé » affichée quand une porte s'ouvre. */
export function sceneRallumage(n) { return ville({ porte: n, allumes: n, decorAllume: true }); }

export const SCENE_ATTENTE = () => ville({ porte: 0, allumes: 0, decor: false });
export const SCENE_ACCUEIL = () => ville({ porte: 0, allumes: 0, decor: false });

/* Victoire : la ville verte au lever du jour, éoliennes, passerelles, rivière, et un spectacle de drones. */
function villeVerte(p, r, drones) {
  let s = `<defs>
   <linearGradient id="${p}aube" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f7fd8"/><stop offset=".45" stop-color="#9cc8f2"/><stop offset=".72" stop-color="#ffd7a8"/><stop offset="1" stop-color="#ffb28a"/></linearGradient>
   <radialGradient id="${p}soleil" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d6"/><stop offset=".3" stop-color="#ffd27a" stop-opacity=".8"/><stop offset="1" stop-color="#ffb26b" stop-opacity="0"/></radialGradient>
   <linearGradient id="${p}verre" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9f4ff"/><stop offset=".55" stop-color="#b9d6ef"/><stop offset="1" stop-color="#86aecf"/></linearGradient>
   <linearGradient id="${p}riv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fc3e8"/><stop offset="1" stop-color="#3b88c4"/></linearGradient>
   <linearGradient id="${p}herbe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7bd389"/><stop offset="1" stop-color="#2f8f5b"/></linearGradient>
   <filter id="${p}lueur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
   <filter id="${p}flou"><feGaussianBlur stdDeviation="3"/></filter></defs>
   <rect width="${W}" height="${H}" fill="url(#${p}aube)"/>
   <circle cx="860" cy="430" r="260" fill="url(#${p}soleil)" class="leve"/><circle cx="860" cy="430" r="48" fill="#fff3cf" class="leve"/>`;
  s += `<g opacity=".5" filter="url(#${p}flou)">`;
  for (let x = -20; x < W; x += 40 + r() * 30) { const h = 80 + r() * 150; s += `<rect x="${x.toFixed(0)}" y="${(470 - h).toFixed(0)}" width="${(28 + r() * 26).toFixed(0)}" height="${(h + 30).toFixed(0)}" rx="10" fill="#9fbad6"/>`; }
  s += `</g>`;
  [[90, 330], [1110, 300], [980, 360]].forEach(([x, y], i) => {
    s += `<g transform="translate(${x} ${y})"><path d="M-3 0 L-6 ${470 - y} H6 L3 0Z" fill="#eef4fa"/><g>${rotation(7 + i * 1.5)}<path d="M0 0 L-4 -70 L0 -76 L4 -70Z M0 0 L62 33 L64 39 L58 40Z M0 0 L-58 40 L-64 39 L-62 33Z" fill="#fafcff"/></g><circle r="5" fill="#dfe8f2"/></g>`;
  });
  const tours = [[40, 260, 100], [170, 360, 90], [300, 300, 120], [450, 420, 100], [580, 330, 130], [740, 390, 100], [870, 280, 120], [1020, 350, 110]];
  tours.forEach(([x, h, w]) => {
    const y = 560 - h;
    s += `<path d="M${x} 580 V${y + 34} Q${x} ${y} ${x + w / 2} ${y} Q${x + w} ${y} ${x + w} ${y + 34} V580Z" fill="url(#${p}verre)" stroke="#7fa3c4" stroke-width="1"/>`;
    for (let k = y + 34; k < 560; k += 40) {
      s += `<path d="M${x - 10} ${k} Q${x + w / 2} ${k + 16} ${x + w + 10} ${k}" stroke="#f4f8fb" stroke-width="5" fill="none"/>`;
      for (let q = x - 4; q < x + w + 4; q += 11) s += `<circle cx="${(q + r() * 5).toFixed(1)}" cy="${(k - 5 - r() * 4).toFixed(1)}" r="${(5 + r() * 5).toFixed(1)}" fill="${["#3f9f5f", "#58b86c", "#2f7f4f", "#7ccf7a"][Math.floor(r() * 4)]}"/>`;
    }
  });
  s += `<path d="M120 520 Q420 440 760 520" stroke="#f4f8fb" stroke-width="9" fill="none"/><path d="M380 470 Q700 400 1060 480" stroke="#f4f8fb" stroke-width="7" fill="none"/>`;
  s += `<path d="M0 580 H${W} V${H} H0Z" fill="url(#${p}herbe)"/><path d="M0 640 C250 600 420 690 650 640 S1000 600 1200 640 V${H} H0Z" fill="url(#${p}riv)"/>`;
  for (let i = 0; i < 30; i++) s += `<rect x="${(r() * W).toFixed(0)}" y="${(645 + r() * 50).toFixed(0)}" width="${(20 + r() * 50).toFixed(0)}" height="2" fill="#fff" opacity="${(.2 + r() * .4).toFixed(2)}"/>`;
  for (let i = 0; i < 26; i++) { const x = r() * W, y = 590 + r() * 40; s += `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${(8 + r() * 10).toFixed(0)}" fill="${r() > .5 ? "#2f8f4f" : "#46a85e"}"/>`; }
  s += `<path d="M0 600 C300 570 500 610 700 595 S1000 570 1200 600" stroke="#3cf0ff" stroke-width="3" fill="none" opacity=".8"/>` +
    `<g class="roule"><rect x="380" y="582" width="180" height="22" rx="11" fill="#f4f8fb" stroke="#3cf0ff"/><rect x="392" y="587" width="156" height="7" rx="3" fill="#1d3b66"/></g>`;
  if (drones) s += `<g id="${p}drones" class="essaim"></g>`;
  return s;
}

export function SCENE_VICTOIRE() {
  const p = "w" + (++compteur) + "-";
  return `<svg class="svg-victoire" data-p="${p}" viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Lumen City rallumée au lever du jour, des drones lumineux écrivent le nom de l'équipe">${villeVerte(p, graine(11), true)}</svg>`;
}
export function SCENE_FIN() {
  const p = "f" + (++compteur) + "-";
  return `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Lumen City au lever du jour">${villeVerte(p, graine(5), false)}</svg>`;
}

/* Spectacle de drones : des points lumineux partent du sol et viennent dessiner le nom de l'équipe. */
export function lancerDrones(svg, nom) {
  if (!svg) return;
  const essaim = svg.querySelector(".essaim"); if (!essaim) return;
  const texte = String(nom).toUpperCase().slice(0, 24);
  const c = document.createElement("canvas"), L = 1000, Hc = 150;
  c.width = L; c.height = Hc;
  const x = c.getContext("2d");
  let taille = 120; x.font = `800 ${taille}px Inter, sans-serif`;
  while (x.measureText(texte).width > L - 40 && taille > 30) { taille -= 4; x.font = `800 ${taille}px Inter, sans-serif`; }
  x.fillStyle = "#000"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(texte, L / 2, Hc / 2);
  const d = x.getImageData(0, 0, L, Hc).data, pts = [], pas = Math.max(6, Math.round(taille / 11));
  for (let yy = 0; yy < Hc; yy += pas) for (let xx = 0; xx < L; xx += pas) if (d[(yy * L + xx) * 4 + 3] > 128) pts.push([xx + 100, yy + 70]);
  const max = 420; while (pts.length > max) pts.splice(Math.floor(Math.random() * pts.length), 1);
  const reduit = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const couleurs = ["#3cf0ff", "#ff3df2", "#ffe14d", "#ffffff"];
  essaim.innerHTML = pts.map(([px, py], i) => {
    const sx = 100 + Math.random() * 1000, sy = 600 + Math.random() * 60;
    const delai = (Math.random() * 1.6).toFixed(2);
    return `<circle r="${(pas * .32).toFixed(1)}" fill="${couleurs[i % 4]}" style="--px:${px}px;--py:${py}px;--sx:${(sx - px).toFixed(0)}px;--sy:${(sy - py).toFixed(0)}px;${reduit ? "" : `animation:envol 3.2s ${delai}s cubic-bezier(.2,.7,.2,1) both`}"/>`;
  }).join("");
}
