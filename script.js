/* =====================================================================
   SCRIPT.JS — le comportement du site
   Tu n'as normalement JAMAIS besoin de modifier ce fichier :
   pour ajouter une ressource, modifie seulement ressources.js.
   ===================================================================== */

/* ---------- 1. Menu mobile ---------- */
const menuToggle = document.getElementById('menuToggle');
const mainNav = document.getElementById('mainNav');
if (menuToggle && mainNav) {
  menuToggle.addEventListener('click', () => {
    const open = mainNav.classList.toggle('open');
    menuToggle.setAttribute('aria-expanded', String(open));
  });
  mainNav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    mainNav.classList.remove('open');
    menuToggle.setAttribute('aria-expanded', 'false');
  }));
}

/* ---------- 1 bis. Accès réservé (voir acces.js) ----------
   Seul le quiz « Teste tes connaissances » de l'accueil est libre. Tout le reste (pages de niveau,
   cours PDF, méthodes, activités, escape games, simulations, animations) demande le mot de passe. */
function accesOuvert() { return !window.Acces || window.Acces.estDeverrouille(); }
const accesBtn = document.getElementById('accesBtn');
const accesMenu = document.getElementById('accesMenu');
function majBoutonAcces() {
  if (accesBtn) accesBtn.textContent = accesOuvert() ? '🔓 Accès déverrouillé' : '🔒 Accès réservé';
}
function ouvrirMenuAcces() {
  if (!accesBtn || !accesMenu || !window.Acces) return;
  fermerMenusDeroulants();
  accesMenu.innerHTML = '';
  if (accesOuvert()) {
    accesMenu.appendChild(el('p', 'acces-titre', 'Accès déverrouillé ✓'));
    accesMenu.appendChild(el('p', 'acces-texte', 'Toutes les ressources sont ouvertes sur ce navigateur.'));
    const b = el('button', 'acces-ok', 'Reverrouiller');
    b.type = 'button';
    b.addEventListener('click', () => { window.Acces.verrouiller(); location.reload(); });
    accesMenu.appendChild(b);
  } else {
    accesMenu.appendChild(el('p', 'acces-titre', '🔒 Accès réservé'));
    accesMenu.appendChild(el('p', 'acces-texte', 'Toutes les ressources, cours compris, sont réservées. Saisis le mot de passe pour les ouvrir. Seul le quiz « Teste tes connaissances » est en accès libre.'));
    accesMenu.appendChild(window.Acces.formulaire(() => setTimeout(() => location.reload(), 500)));
  }
  accesMenu.hidden = false;
  accesBtn.setAttribute('aria-expanded', 'true');
  const champ = accesMenu.querySelector('input');
  if (champ) champ.focus();
}
function fermerMenuAcces() {
  if (!accesMenu) return;
  accesMenu.hidden = true;
  if (accesBtn) accesBtn.setAttribute('aria-expanded', 'false');
}
if (accesBtn) {
  majBoutonAcces();
  accesBtn.addEventListener('click', e => { e.stopPropagation(); accesMenu.hidden ? ouvrirMenuAcces() : fermerMenuAcces(); });
  accesMenu.addEventListener('click', e => e.stopPropagation());
  document.addEventListener('click', fermerMenuAcces);
  document.addEventListener('keydown', e => { if (e.key === 'Escape') fermerMenuAcces(); });
}
/* tout lien vers une ressource réservée ouvre le menu du mot de passe tant que l'accès est fermé */
const RESERVE = /(^|\/)((interactif|methodes|chasse-au-tresor|blackout-lumen-city|mission-neovia|pdf)\/|(classe-\de|escape-games|simulations|animations|lire)\.html)/;
document.addEventListener('click', e => {
  const a = e.target.closest && e.target.closest('a[href]');
  if (!a || accesOuvert() || !RESERVE.test(a.getAttribute('href'))) return;
  e.preventDefault();
  e.stopPropagation();
  fermerMenusDeroulants();
  if (mainNav) mainNav.classList.add('open');
  ouvrirMenuAcces();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}, true);

/* ---------- 1 ter (a). Escape games, simulations et animations (construits à partir de ressources.js) ---------- */
const RUBRIQUES = {
  escape:     { prefixe: /^Lancer\s+/i,                  un: 'escape game', plusieurs: 'escape games' },
  simulation: { prefixe: /^Simulation\s*:\s*/i,          un: 'simulation',  plusieurs: 'simulations' },
  animation:  { prefixe: /^Animation\s*:\s*/i,           un: 'animation',   plusieurs: 'animations' }
};
const NIVEAUX = [['6e', '6ème'], ['4e', '4ème'], ['3e', '3ème']];
function collecter(type) {
  if (typeof RESSOURCES === 'undefined' || !RUBRIQUES[type]) return [];
  const items = [];
  RESSOURCES.forEach(r => {
    const v = r.liens && r.liens[type];
    if (!v) return;
    /* une adresse seule : on affiche le titre du chapitre ; une liste : le texte de chaque bouton */
    const liste = Array.isArray(v) ? v.map(l => ({ nom: (l.texte || r.titre).replace(RUBRIQUES[type].prefixe, ''), url: l.url }))
                                   : [{ nom: r.titre, url: v }];
    liste.forEach(l => items.push({ niveau: r.niveau, code: r.code, chapitre: r.titre, nom: l.nom.charAt(0).toUpperCase() + l.nom.slice(1), url: l.url }));
  });
  return items;
}
function nombre(n, type) { return n + ' ' + (n > 1 ? RUBRIQUES[type].plusieurs : RUBRIQUES[type].un); }

/* menus déroulants « Escape games », « Simulations interactives », « Animations » du bandeau, classés par niveau */
document.querySelectorAll('.classes-menu[data-rubrique]').forEach(menu => {
  const items = collecter(menu.dataset.rubrique);
  if (!items.length) { menu.appendChild(el('li', 'rubrique-vide', 'Bientôt disponible')); return; }
  NIVEAUX.forEach(([niv, nom]) => {
    const du = items.filter(it => it.niveau === niv);
    if (!du.length) return;
    const t = el('li', 'rubrique-niveau');
    t.appendChild(el('span', 'classes-badge classes-badge-' + niv, niv));
    t.appendChild(document.createTextNode(nom));
    menu.appendChild(t);
    du.forEach(it => {
      const li = el('li');
      const a = el('a');
      a.href = it.url;
      if (it.code) a.appendChild(el('span', 'rubrique-code', it.code));
      a.appendChild(el('span', 'rubrique-nom', it.nom));
      li.appendChild(a);
      menu.appendChild(li);
    });
  });
});

/* ---------- 1 ter. Menus déroulants de la barre de navigation (« Les classes », « Méthodes ») ---------- */
const MENUS = [...document.querySelectorAll('.classes-nav')].map(nav => {
  const btn = nav.querySelector('.classes-btn');
  const menu = nav.querySelector('.classes-menu');
  return { nav, btn, menu };
}).filter(m => m.btn && m.menu);
function fermerMenusDeroulants(sauf) {
  MENUS.forEach(m => { if (m !== sauf) { m.menu.hidden = true; m.btn.setAttribute('aria-expanded', 'false'); } });
}
if (MENUS.length) {
  const survol = !!(window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches);
  MENUS.forEach(m => {
    const ouvrir = () => { fermerMenusDeroulants(m); fermerMenuAcces(); m.menu.hidden = false; m.btn.setAttribute('aria-expanded', 'true'); };
    const fermer = () => { m.menu.hidden = true; m.btn.setAttribute('aria-expanded', 'false'); };
    m.btn.addEventListener('click', e => {
      e.stopPropagation();
      /* à la souris (menu déjà ouvert par le survol), un clic le laisse ouvert ; au clavier ou au doigt, il bascule */
      if (survol && e.detail > 0) ouvrir();
      else m.menu.hidden ? ouvrir() : fermer();
    });
    m.nav.addEventListener('focusout', e => { if (!m.nav.contains(e.relatedTarget)) fermer(); });
    if (survol) {
      let minuterie;
      m.nav.addEventListener('mouseenter', () => { clearTimeout(minuterie); ouvrir(); });
      m.nav.addEventListener('mouseleave', () => { minuterie = setTimeout(fermer, 200); });
    }
    /* ressources réservées (méthodes) : petit cadenas tant que l'accès est fermé */
    if (!accesOuvert()) m.menu.querySelectorAll('a[href]').forEach(a => {
      if (RESERVE.test(a.getAttribute('href'))) { a.classList.add('menu-verrou'); a.title = 'Ressource réservée : mot de passe nécessaire'; }
    });
  });
  document.addEventListener('click', e => { if (!MENUS.some(m => m.nav.contains(e.target))) fermerMenusDeroulants(); });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    const ouvert = MENUS.find(m => !m.menu.hidden);
    if (ouvert) { fermerMenusDeroulants(); ouvert.btn.focus(); }
  });
}

/* ---------- 2. Construction des cartes à partir de ressources.js ---------- */
const TYPES = {
  cours:      { etiquette: 'COURS',      icone: 'PDF', classe: 'pdf-icon' },
  revisions:  { etiquette: 'RÉVISIONS',  icone: 'PDF', classe: 'pdf-icon' },
  video:      { etiquette: 'VIDÉO',      icone: '▶',   classe: 'video-icon' },
  quiz:       { etiquette: 'QUIZ',       icone: '?',   classe: 'quiz-icon' },
  simulation: { etiquette: 'SIMULATION', icone: '⌁',   classe: 'sim-icon' },
  animation:  { etiquette: 'ANIMATION',  icone: '✳',   classe: 'animation-icon' },
  escape:     { etiquette: 'ESCAPE GAME', icone: '⚑',  classe: 'escape-icon' }
};

const LIENS = {
  pdf:        'Ouvrir le cours PDF',
  carte:      'Carte mentale',
  activite:   'Activité interactive',
  quiz:       'Quiz de révision',
  exercices:  'Exercices résolus',
  video:      'Voir la vidéo',
  simulation: 'Lancer la simulation',
  animation:  'Voir l’animation',
  escape:     'Lancer l’escape game'
};

/* Petit outil : crée un élément HTML avec une classe et un texte */
function el(tag, classe, texte) {
  const e = document.createElement(tag);
  if (classe) e.className = classe;
  if (texte !== undefined) e.textContent = texte;
  return e;
}

function creerCarte(r) {
  const type = TYPES[r.type] || TYPES.cours;
  const carte = el('article', 'resource-card');
  carte.dataset.level = r.niveau;
  carte.dataset.search = r.motsCles || '';

  carte.appendChild(el('div', 'resource-icon ' + type.classe, type.icone));
  const meta = r.niveau + ' · ' + type.etiquette + (r.code ? ' ' + r.code : '');
  carte.appendChild(el('div', 'resource-meta', meta));
  carte.appendChild(el('h3', '', r.titre));
  carte.appendChild(el('p', '', r.description));

  Object.keys(LIENS).forEach(cle => {
    const valeur = r.liens && r.liens[cle];
    if (!valeur) return;
    /* une seule adresse (texte automatique) ou une liste de { texte, url } */
    const liste = Array.isArray(valeur) ? valeur : [{ texte: LIENS[cle], url: valeur }];
    liste.forEach(lien => {
      if (!lien || !lien.url) return;
      const verrou = !accesOuvert();
      const a = el('a', 'card-link' + (verrou ? ' lien-verrou' : ''), (verrou ? '🔒 ' : '') + (lien.texte || LIENS[cle]) + (verrou ? '' : ' ↗'));
      if (verrou) a.title = 'Ressource réservée : mot de passe nécessaire';
      /* cours PDF : stocké chiffré, il s'ouvre avec lire.html qui le déchiffre */
      const pdf = /^pdf\/([A-Za-z0-9][A-Za-z0-9._-]*\.pdf)$/.exec(lien.url);
      a.href = pdf ? 'lire.html?f=' + pdf[1] : lien.url;
      a.target = '_blank';
      a.rel = 'noopener';
      carte.appendChild(a);
    });
  });
  return carte;
}

/* Grandes parties affichées sur une page de niveau, dans cet ordre.
   Chaque ressource choisit sa partie avec le champ « partie » dans ressources.js.
   Un niveau absent de cette liste affiche ses cartes sans découpage. */
const PARTIES = {
  '6e': ['Chimie', 'Mécanique', 'Électricité'],
  '4e': ['Électricité', 'Chimie', 'Mécanique', 'Signaux'],
  '3e': ['Énergie', 'Climat et effet de serre', 'Électricité', 'Chimie', 'Mécanique']
};

/* Niveau de la page : <body data-niveau="6e"> sur classe-6e.html, etc. (absent sur l'accueil) */
const NIVEAU = document.body.dataset.niveau || null;
const ressourcesOk = typeof RESSOURCES !== 'undefined';
if (!ressourcesOk) console.error('ressources.js est introuvable ou contient une erreur de syntaxe.');

/* Nombre de chapitres d'un niveau, écrit en toutes lettres (les escape games ne sont pas des chapitres) */
function compte(niveau) {
  const n = ressourcesOk ? RESSOURCES.filter(r => r.niveau === niveau && r.type !== 'escape').length : 0;
  return n === 0 ? 'Bientôt disponible' : n + (n > 1 ? ' chapitres disponibles' : ' chapitre disponible');
}

const grid = document.getElementById('resourceGrid');
if (grid) {
  if (!ressourcesOk) {
    grid.appendChild(el('p', 'empty-state', 'Les ressources ne peuvent pas être affichées pour le moment.'));
  } else {
    const liste = RESSOURCES.filter(r => !NIVEAU || r.niveau === NIVEAU);
    const parties = (NIVEAU && PARTIES[NIVEAU]) ? PARTIES[NIVEAU].slice() : null;
    if (!parties) {
      liste.forEach(r => grid.appendChild(creerCarte(r)));
    } else {
      /* page découpée en grandes parties (ex. 4e : Électricité, Chimie, Mécanique, Signaux) */
      liste.forEach(r => { if (r.partie && !parties.includes(r.partie)) parties.push(r.partie); });
      grid.className = 'resource-parts';
      const sommaire = el('nav', 'parts-nav');
      sommaire.setAttribute('aria-label', 'Parties du programme');
      grid.parentNode.insertBefore(sommaire, grid);
      parties.forEach(nom => {
        const id = 'partie-' + nom.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-');
        const cartes = liste.filter(r => (r.partie || parties[0]) === nom);
        const lien = el('a', 'parts-pill', nom + ' (' + cartes.length + ')');
        lien.href = '#' + id;
        sommaire.appendChild(lien);
        const bloc = el('section', 'partie');
        bloc.id = id;
        const titre = el('h3', 'partie-titre', nom);
        bloc.appendChild(titre);
        if (cartes.length) {
          const g = el('div', 'resource-grid');
          cartes.forEach(r => g.appendChild(creerCarte(r)));
          bloc.appendChild(g);
        } else {
          bloc.appendChild(el('p', 'partie-vide', 'Bientôt disponible : les chapitres de cette partie arrivent.'));
          bloc.dataset.vide = '1';
        }
        grid.appendChild(bloc);
      });
    }
  }
}
const levelCount = document.getElementById('levelCount');
if (levelCount && NIVEAU) levelCount.textContent = compte(NIVEAU);

/* ---------- 3. Recherche (pages de niveau) ---------- */
const cards = [...document.querySelectorAll('.resource-card')];
const searchInput = document.getElementById('searchInput');
const emptyState = document.getElementById('emptyState');

function updateResources() {
  const q = searchInput.value.trim().toLocaleLowerCase('fr');
  let visible = 0;
  cards.forEach(card => {
    const text = (card.dataset.search + ' ' + card.innerText).toLocaleLowerCase('fr');
    const show = !q || text.includes(q);
    card.hidden = !show;
    if (show) visible++;
  });
  document.querySelectorAll('.partie').forEach(bloc => {
    const visibles = [...bloc.querySelectorAll('.resource-card')].some(c => !c.hidden);
    bloc.hidden = q ? !visibles : false;
  });
  if (emptyState) {
    emptyState.textContent = cards.length === 0
      ? 'Les ressources de ce niveau arrivent bientôt.'
      : 'Aucune ressource ne correspond à cette recherche.';
    emptyState.hidden = visible !== 0;
  }
}
if (searchInput) {
  searchInput.addEventListener('input', updateResources);
  updateResources();
}

/* Accueil : nombre de chapitres sur chaque carte « Choisis ta classe » */
document.querySelectorAll('.class-card').forEach(card => {
  const c = card.querySelector('.class-count');
  if (c) c.textContent = compte(card.dataset.level);
});

/* « Pour aller plus loin » : escape games, simulations et animations, construits à partir de ressources.js.
   - accueil : nombre de ressources sur chaque cadre (le cadre ouvre la page de la rubrique) ;
   - escape-games.html, simulations.html, animations.html : trois colonnes 6ème / 4ème / 3ème. */

document.querySelectorAll('.explore-more[data-compte]').forEach(s => {
  const n = collecter(s.dataset.compte).length;
  s.textContent = n ? 'Voir les ' + nombre(n, s.dataset.compte) + ' par niveau →' : 'Bientôt disponible';
});

const explorerType = document.body.dataset.explorer;
const explorerCols = document.getElementById('explorerCols');
if (explorerType && explorerCols) {
  const items = collecter(explorerType);
  const compteur = document.getElementById('explorerCount');
  if (compteur) compteur.textContent = items.length ? nombre(items.length, explorerType) + ' en tout' : 'Bientôt disponible';
  NIVEAUX.forEach(([niv, nom]) => {
    const col = el('section', 'explorer-col');
    col.dataset.level = niv;
    const h = el('h2', 'explorer-col-titre');
    h.appendChild(el('span', 'explorer-col-badge', niv));
    h.appendChild(document.createTextNode(nom));
    col.appendChild(h);
    const du = items.filter(it => it.niveau === niv);
    if (!du.length) {
      col.appendChild(el('p', 'explorer-vide', 'Bientôt disponible.'));
    } else {
      const ul = el('ul', 'explorer-liste');
      du.forEach(it => {
        const li = el('li');
        const a = el('a', 'explorer-item');
        a.href = it.url;                       /* s'ouvre dans la même page */
        if (it.code) a.appendChild(el('span', 'explorer-code', it.code));
        const txt = el('span', 'explorer-nom', it.nom);
        a.appendChild(txt);
        if (it.code && it.nom !== it.chapitre) a.appendChild(el('span', 'explorer-chapitre', it.chapitre));
        a.appendChild(el('span', 'explorer-fleche', '→'));
        li.appendChild(a);
        ul.appendChild(li);
      });
      col.appendChild(ul);
    }
    explorerCols.appendChild(col);
  });
}

/* Accueil : cadenas sur les liens fixes vers les ressources réservées */
if (!accesOuvert()) {
  document.querySelectorAll('a[href]').forEach(a => {
    if (RESERVE.test(a.getAttribute('href')) && !a.classList.contains('card-link')) {
      a.classList.add('lien-verrou');
      a.title = 'Ressource réservée : mot de passe nécessaire';
    }
  });
}

/* ---------- 4. Quiz de l'accueil : voir quiz-accueil.js ---------- */

/* ---------- 4 bis. En-tête compact au défilement ----------
   En haut de page : grand logo du collège. Dès qu'on descend, l'en-tête rétrécit
   (classe header-compact, styles dans style.css). Seuils différents pour éviter le clignotement. */
(function () {
  const entete = document.querySelector('.site-header');
  if (!entete) return;
  let compact = false, attente = false;
  function maj() {
    attente = false;
    const y = window.scrollY || document.documentElement.scrollTop;
    if (!compact && y > 60) { compact = true; entete.classList.add('header-compact'); }
    else if (compact && y < 20) { compact = false; entete.classList.remove('header-compact'); }
  }
  window.addEventListener('scroll', () => { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
  maj();
})();

/* ---------- 5. Année du pied de page ---------- */
const annee = document.getElementById('year');
if (annee) annee.textContent = new Date().getFullYear();
