/* © 2026 Claude PETINIOT – Tous droits réservés
   Les décors 3D du jeu (images calculées pour le site) et leurs animations.
   Chaque scène est faite de calques : le décor, les personnages (qui respirent et clignent des yeux),
   les effets (étincelles, braises, neige…) puis le premier plan, qui bouge avec la souris (relief). */
import { DECORS } from "./decors.js?v=5";

const IMG = new URL("../img/", import.meta.url).href;
const VER = "?v=5";          // à augmenter quand une image change (sinon le navigateur garde l'ancienne)
const calme = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
const pc = (v) => (v * 100).toFixed(3) + "%";

/* ───────── construction d'une scène ───────── */
function perso(p, i) {
  const [x, y, w, h] = p.box;
  let cligne = "";
  if (p.cligne) {
    const [a, b, c, d] = p.cligne.box;
    cligne = `<img class="s3d-clin" src="${IMG}${p.cligne.src}${VER}" alt="" style="left:${pc((a - x) / w)};top:${pc((b - y) / h)};width:${pc(c / w)};height:${pc(d / h)}">`;
  }
  return `<div class="s3d-perso ${p.type}" style="left:${pc(x)};top:${pc(y)};width:${pc(w)};height:${pc(h)};--retard:-${(i * 1.37 % 3).toFixed(2)}s">
    <div class="s3d-corps"><img src="${IMG}${p.src}${VER}" alt="">${cligne}</div></div>`;
}

function scene(nom, texte) {
  const d = DECORS[nom];
  return `<div class="s3d" data-scene="${nom}" role="img" aria-label="${texte}">
    <div class="s3d-monde">
      <img class="s3d-fond" src="${IMG}${d.fond}${VER}" alt="">
      ${d.persos.map(perso).join("")}
      <canvas class="s3d-fx" aria-hidden="true"></canvas>
      ${d.avant ? `<img class="s3d-avant" src="${IMG}${d.avant}${VER}" alt="">` : ""}
    </div>
    <div class="s3d-lumiere" aria-hidden="true"></div>
  </div>`;
}

export const SCENE_ACCUEIL = () => scene("accueil", "Quatre jeunes explorateurs et leur perroquet sur la plage, devant l'île aux sciences et le navire.");
export const SCENE_ATTENTE = () => scene("attente", "Les quatre explorateurs attendent sur le ponton, devant le navire.");
export const SCENE_VICTOIRE = () => scene("victoire", "Le coffre est ouvert et déborde d'or : les explorateurs sautent de joie.");
export const SCENE_FIN = () => scene("fin", "Les explorateurs réunis autour d'un feu de camp, la nuit.");
export const SCENES = {
  1: () => scene("plage", "La plage de l'épave : un navire échoué et des caisses sur le sable."),
  2: () => scene("jungle", "La forêt aux lianes : le gardien montre un pont de lianes à réparer."),
  3: () => scene("volcan", "Le volcan et ses trois creusets fermés, numérotés, avec leurs thermomètres."),
  4: () => scene("grotte", "La grotte de glace : un sorcier et deux flacons, un bleu et un rouge."),
  5: () => scene("crique", "La crique du trésor : un coffre fermé, une balance, une éprouvette et un aimant."),
};
export const imageZone = (n) => IMG + DECORS[["plage", "jungle", "volcan", "grotte", "crique", "victoire"][n]].fond + VER;
export const imagePorte = () => IMG + DECORS.porte.fond + VER;

/* ───────── les voiliers de la régate ───────── */
const VOILES = ["#F2603F", "#FFC233", "#7B5CD6", "#2E8B57", "#E0489A", "#1F7ACF", "#F28C28", "#19A7A8"];
export function couleurEquipe(nom) { let h = 0; for (const c of nom) h = (h * 31 + c.charCodeAt(0)) >>> 0; return VOILES[h % VOILES.length]; }
export function bateau(couleur, taille = 34) {
  const k = Math.max(0, VOILES.indexOf(couleur));
  return `<img class="bateau" src="${IMG}bateau${k}.webp" width="${Math.round(taille * 1.5)}" height="${Math.round(taille * 1.5)}" alt="">`;
}

/* ───────── effets (canvas) ───────── */
const alea = (a, b) => a + Math.random() * (b - a);

function halo(g, x, y, r, couleur, a) {
  const d = g.createRadialGradient(x, y, 0, x, y, r);
  d.addColorStop(0, couleur); d.addColorStop(1, "rgba(0,0,0,0)");
  g.globalAlpha = a; g.fillStyle = d; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.globalAlpha = 1;
}
function etincelle(g, x, y, r, couleur, a) {
  if (a <= 0.02) return;
  halo(g, x, y, r * 2.2, couleur, a * 0.55);
  g.globalAlpha = a; g.fillStyle = "#fff"; g.beginPath();
  g.moveTo(x, y - r * 1.8); g.quadraticCurveTo(x, y, x + r * 1.8, y); g.quadraticCurveTo(x, y, x, y + r * 1.8);
  g.quadraticCurveTo(x, y, x - r * 1.8, y); g.quadraticCurveTo(x, y, x, y - r * 1.8); g.fill(); g.globalAlpha = 1;
}
const fois = (n, f) => Array.from({ length: n }, (_, i) => f(i));
const boucle = (t, o) => ((t * o.v + o.d) % 1 + 1) % 1;

/* chaque effet renvoie une fonction de dessin (g, t, L, H) ; « u » = L / 1000 */
const EFFETS = {
  lueur(e) {
    return (g, t, L, H, u) => {
      const f = 0.8 + 0.12 * Math.sin(t * 7 + e.x * 20) + 0.08 * Math.sin(t * 13.7);
      g.globalCompositeOperation = "lighter"; halo(g, e.x * L, e.y * H, e.r * L * (0.92 + 0.12 * f), e.c, 0.42 * f); g.globalCompositeOperation = "source-over";
    };
  },
  scintille(e) {
    const P = fois(e.n, () => ({ x: e.x + alea(-e.rx, e.rx), y: e.y + Math.pow(Math.random(), 1.5) * e.ry * 2, p: alea(0, 7), v: alea(1.2, 3) }));
    return (g, t, L, H, u) => P.forEach(o => etincelle(g, o.x * L, o.y * H, 1.7 * u, "#cfffff", Math.pow(Math.max(0, Math.sin(t * o.v + o.p)), 6)));
  },
  eclats(e) {
    const P = fois(e.n, () => ({ a: alea(0, 7), r: Math.sqrt(Math.random()), p: alea(0, 7), v: alea(1, 2.6) }));
    return (g, t, L, H, u) => P.forEach(o => etincelle(g, (e.x + Math.cos(o.a) * o.r * e.rx) * L, (e.y + Math.sin(o.a) * o.r * e.ry) * H, 3 * u, e.c, Math.pow(Math.max(0, Math.sin(t * o.v + o.p)), 8)));
  },
  mouettes(e) {
    const P = fois(e.n, (i) => ({ d: i / e.n + alea(0, .15), v: alea(.018, .032), y: e.y + alea(-.07, .07), p: alea(0, 7), s: alea(.7, 1.1) }));
    return (g, t, L, H, u) => P.forEach(o => {
      const x = (boucle(t, o) * 1.3 - 0.15) * L, y = (o.y + 0.02 * Math.sin(t * .8 + o.p)) * H, s = 9 * u * o.s, b = Math.sin(t * 6 + o.p) * s * .55;
      g.strokeStyle = "#fdfdff"; g.lineWidth = 2.2 * u * o.s; g.lineCap = "round"; g.beginPath();
      g.moveTo(x - s, y - b); g.quadraticCurveTo(x - s * .4, y - s * .45, x, y); g.quadraticCurveTo(x + s * .4, y - s * .45, x + s, y - b); g.stroke();
    });
  },
  lucioles(e) {
    const P = fois(e.n, () => ({ x: e.x + alea(-e.rx, e.rx), y: e.y + alea(-e.ry, e.ry), p: alea(0, 7), v: alea(.2, .6) }));
    return (g, t, L, H, u) => { g.globalCompositeOperation = "lighter"; P.forEach(o => {
      const x = (o.x + 0.02 * Math.sin(t * o.v + o.p)) * L, y = (o.y + 0.035 * Math.cos(t * o.v * 1.4 + o.p)) * H, a = .35 + .65 * Math.max(0, Math.sin(t * 2 * o.v + o.p * 3));
      halo(g, x, y, 9 * u, "#e8ff7a", a * .8); g.globalAlpha = a; g.fillStyle = "#fffbd0"; g.beginPath(); g.arc(x, y, 1.7 * u, 0, 7); g.fill(); g.globalAlpha = 1;
    }); g.globalCompositeOperation = "source-over"; };
  },
  feuilles(e) {
    const P = fois(e.n, () => ({ x: Math.random(), d: Math.random(), v: alea(.045, .08), p: alea(0, 7), s: alea(.7, 1.3), c: ["#8ccf4a", "#4aa84a", "#c9d84a"][Math.random() * 3 | 0] }));
    return (g, t, L, H, u) => P.forEach(o => {
      const k = boucle(t, o), x = (o.x + 0.05 * Math.sin(t * .9 + o.p)) * L, y = (k * 1.15 - .08) * H, s = 8 * u * o.s;
      g.save(); g.translate(x, y); g.rotate(Math.sin(t * 1.7 + o.p) * 1.2); g.scale(1, .35 + .65 * Math.abs(Math.sin(t * 1.3 + o.p)));
      g.fillStyle = o.c; g.beginPath(); g.moveTo(-s, 0); g.quadraticCurveTo(0, -s * .8, s, 0); g.quadraticCurveTo(0, s * .8, -s, 0); g.fill(); g.restore();
    });
  },
  braises(e) {
    const rx = e.rx || .03;
    const P = fois(e.n, () => ({ x: alea(-1, 1), d: Math.random(), v: alea(.12, .32), p: alea(0, 7), s: alea(1, 2.6) }));
    return (g, t, L, H, u) => { g.globalCompositeOperation = "lighter"; P.forEach(o => {
      const k = boucle(t, o), x = (e.x + o.x * rx + 0.018 * Math.sin(t * 2 + o.p) * k) * L, y = (e.y - k * (rx > .2 ? .75 : .45)) * H + (rx > .2 ? .28 * H : 0);
      halo(g, x, y, o.s * 3.5 * u, e.c, (1 - k) * .7); g.globalAlpha = 1 - k; g.fillStyle = "#ffe6a0"; g.beginPath(); g.arc(x, y, o.s * .7 * u, 0, 7); g.fill(); g.globalAlpha = 1;
    }); g.globalCompositeOperation = "source-over"; };
  },
  fumee(e) {
    const P = fois(e.n, (i) => ({ d: i / e.n, v: .055, p: alea(0, 7) }));
    return (g, t, L, H, u) => P.forEach(o => {
      const k = boucle(t, o);
      halo(g, (e.x + k * k * .16 + .012 * Math.sin(t + o.p)) * L, (e.y - k * .3) * H, (22 + 60 * k) * u, "#a9809a", .5 * Math.sin(Math.PI * k));
    });
  },
  neige() {
    const P = fois(80, () => ({ x: Math.random(), d: Math.random(), v: alea(.035, .1), p: alea(0, 7), s: alea(.8, 2.8) }));
    return (g, t, L, H, u) => P.forEach(o => {
      const k = boucle(t, o);
      g.globalAlpha = .35 + o.s / 4.5; g.fillStyle = "#eef9ff"; g.beginPath();
      g.arc((o.x + 0.02 * Math.sin(t + o.p)) * L, k * 1.06 * H - .03 * H, o.s * u, 0, 7); g.fill(); g.globalAlpha = 1;
    });
  },
  brume(e) {
    const P = fois(e.n, (i) => ({ d: i / e.n, v: alea(.012, .024), y: alea(.86, 1.0), r: alea(110, 190) }));
    return (g, t, L, H, u) => P.forEach(o => {
      g.save(); g.translate((boucle(t, o) * 1.5 - .25) * L, o.y * H); g.scale(1, .32); halo(g, 0, 0, o.r * u, "#bfe6ff", .2); g.restore();
    });
  },
  confettis(e) {
    const C = ["#ff4d5e", "#ffd23a", "#2ad1c9", "#7b5cff", "#4ade6a", "#ff8a2a", "#ffffff"];
    const P = fois(e.n, () => ({ x: Math.random(), d: Math.random(), v: alea(.07, .17), p: alea(0, 7), c: C[Math.random() * C.length | 0], s: alea(.7, 1.3) }));
    return (g, t, L, H, u) => P.forEach(o => {
      const k = boucle(t, o);
      g.save(); g.translate((o.x + .03 * Math.sin(t * 1.5 + o.p)) * L, (k * 1.12 - .06) * H); g.rotate(t * 3 + o.p); g.scale(1, Math.sin(t * 5 + o.p));
      g.fillStyle = o.c; g.fillRect(-5 * u * o.s, -3 * u * o.s, 10 * u * o.s, 6 * u * o.s); g.restore();
    });
  },
  pieces(e) {
    const P = fois(e.n, () => ({ d: Math.random(), v: alea(.32, .55), vx: alea(-.3, .3), vy: alea(.35, .7), p: alea(0, 7), s: alea(.8, 1.25) }));
    return (g, t, L, H, u) => P.forEach(o => {
      const k = boucle(t, o), x = (e.x + o.vx * k) * L, y = (e.y - o.vy * 2 * k + 2.1 * o.vy * k * k + .02) * H, r = 8 * u * o.s, l = Math.abs(Math.cos(t * 7 + o.p)) + .12;
      g.globalAlpha = Math.min(1, (1 - k) * 4); g.save(); g.translate(x, y); g.scale(l, 1);
      g.fillStyle = "#c88a12"; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill();
      g.fillStyle = "#ffd445"; g.beginPath(); g.arc(-r * .08, -r * .08, r * .8, 0, 7); g.fill();
      g.strokeStyle = "#fff1a8"; g.lineWidth = r * .18; g.beginPath(); g.arc(0, 0, r * .48, 0, 7); g.stroke(); g.restore(); g.globalAlpha = 1;
    });
  },
  feux(e) {
    const C = ["#ff5a7a", "#ffd23a", "#4ae0ff", "#9dff6a", "#c58bff"];
    const F = fois(e.n, (i) => ({ d: i / e.n, v: .36, x: .12 + .76 * ((i * .37) % 1), y: .08 + .18 * ((i * .61) % 1), c: C[i % C.length] }));
    return (g, t, L, H, u) => { g.globalCompositeOperation = "lighter"; F.forEach(o => {
      const k = boucle(t, o); if (k > .6) return; const q = k / .6, R = 85 * u * (1 - Math.pow(1 - q, 3));
      for (let i = 0; i < 26; i++) {
        const a = i / 26 * 6.283 + o.x * 9, r = R * (i % 2 ? .62 : 1), x = o.x * L + Math.cos(a) * r, y = o.y * H + Math.sin(a) * r + 40 * u * q * q;
        g.globalAlpha = 1 - q; g.strokeStyle = o.c; g.lineWidth = 2.4 * u; g.lineCap = "round"; g.beginPath();
        g.moveTo(x - Math.cos(a) * r * .3, y - Math.sin(a) * r * .3 - 8 * u * q); g.lineTo(x, y); g.stroke(); g.globalAlpha = 1;
        halo(g, x, y, 6 * u * (1 - q * .5), o.c, 1 - q);
      }
    }); g.globalCompositeOperation = "source-over"; };
  },
  etoiles(e) {
    const P = fois(e.n, () => ({ x: Math.random(), y: Math.random() * .4, p: alea(0, 7), v: alea(.6, 2) }));
    return (g, t, L, H, u) => P.forEach(o => etincelle(g, o.x * L, o.y * H, 1.4 * u, "#cfd8ff", Math.pow(Math.max(0, Math.sin(t * o.v + o.p)), 4) * .8));
  },
};

/* ───────── mise en mouvement ───────── */
const actives = new Set();
let pointeur = { x: 0, y: 0 }, lisse = { x: 0, y: 0 };
addEventListener("pointermove", (e) => { pointeur = { x: e.clientX / innerWidth - .5, y: e.clientY / innerHeight - .5 }; }, { passive: true });

function clignements(el) {
  el.querySelectorAll(".s3d-perso").forEach(p => {
    if (!p.querySelector(".s3d-clin")) return;
    const encore = () => setTimeout(() => {
      if (!el.isConnected) return;
      p.classList.add("clos");
      setTimeout(() => { p.classList.remove("clos"); encore(); }, 150);
    }, alea(1800, 6000));
    encore();
  });
}

function preparer(el) {
  el.dataset.pret = "1";
  const d = DECORS[el.dataset.scene], canvas = el.querySelector(".s3d-fx"), g = canvas.getContext("2d");
  const dessins = d.fx.map(f => EFFETS[f.t] && EFFETS[f.t](f)).filter(Boolean);
  const s = { el, canvas, g, dessins, avant: el.querySelector(".s3d-avant"), visible: true, fixe: false };
  const fond = el.querySelector(".s3d-fond");
  const pret = () => el.classList.add("charge");
  if (fond.complete) pret(); else { fond.addEventListener("load", pret); fond.addEventListener("error", pret); }
  new IntersectionObserver((es) => { s.visible = es[0].isIntersecting; }).observe(el);
  if (!calme) clignements(el);
  actives.add(s);
}

let dernier = 0;
function tourne(ms) {
  requestAnimationFrame(tourne);
  if (document.hidden || ms - dernier < 30) return;   // environ 30 images par seconde : suffisant et léger
  dernier = ms;
  const t = ms / 1000;
  lisse.x += (pointeur.x - lisse.x) * .08; lisse.y += (pointeur.y - lisse.y) * .08;
  for (const s of actives) {
    if (!s.el.isConnected) { actives.delete(s); continue; }
    if (!s.visible || s.fixe) continue;
    const L = s.el.clientWidth, H = s.el.clientHeight; if (!L) continue;
    const r = Math.min(devicePixelRatio || 1, 1.5), w = Math.round(L * r), h = Math.round(H * r);
    if (s.canvas.width !== w || s.canvas.height !== h) { s.canvas.width = w; s.canvas.height = h; }
    s.g.clearRect(0, 0, w, h);
    s.dessins.forEach(f => f(s.g, t, w, h, w / 1000));
    if (calme) { s.fixe = true; continue; }
    s.el.style.setProperty("--px", (lisse.x + .12 * Math.sin(t * .23)).toFixed(4));
    s.el.style.setProperty("--py", (lisse.y + .1 * Math.cos(t * .19)).toFixed(4));
  }
}
requestAnimationFrame(tourne);

const chercher = () => document.querySelectorAll(".s3d:not([data-pret])").forEach(preparer);
new MutationObserver(chercher).observe(document.documentElement, { childList: true, subtree: true });
chercher();
