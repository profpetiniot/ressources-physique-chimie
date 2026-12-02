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

/* ---------- 2. Construction des cartes à partir de ressources.js ---------- */
const TYPES = {
  cours:      { etiquette: 'COURS',      icone: 'PDF', classe: 'pdf-icon' },
  revisions:  { etiquette: 'RÉVISIONS',  icone: 'PDF', classe: 'pdf-icon' },
  video:      { etiquette: 'VIDÉO',      icone: '▶',   classe: 'video-icon' },
  quiz:       { etiquette: 'QUIZ',       icone: '?',   classe: 'quiz-icon' },
  simulation: { etiquette: 'SIMULATION', icone: '⌁',   classe: 'sim-icon' },
  animation:  { etiquette: 'ANIMATION',  icone: '✳',   classe: 'animation-icon' }
};

const LIENS = {
  pdf:        'Ouvrir le cours PDF',
  carte:      'Carte mentale',
  activite:   'Activité interactive',
  quiz:       'Quiz de révision',
  exercices:  'Exercices résolus',
  video:      'Voir la vidéo',
  simulation: 'Lancer la simulation',
  animation:  'Voir l’animation'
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
      const a = el('a', 'card-link', (lien.texte || LIENS[cle]) + ' ↗');
      a.href = lien.url;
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
  '4e': ['Électricité', 'Chimie', 'Mécanique', 'Signaux']
};

/* Niveau de la page : <body data-niveau="6e"> sur classe-6e.html, etc. (absent sur l'accueil) */
const NIVEAU = document.body.dataset.niveau || null;
const ressourcesOk = typeof RESSOURCES !== 'undefined';
if (!ressourcesOk) console.error('ressources.js est introuvable ou contient une erreur de syntaxe.');

/* Nombre de chapitres d'un niveau, écrit en toutes lettres */
function compte(niveau) {
  const n = ressourcesOk ? RESSOURCES.filter(r => r.niveau === niveau).length : 0;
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

/* Accueil : liste automatique de toutes les simulations (encadré « Simulations interactives ») */
const simList = document.getElementById('simList');
if (simList && ressourcesOk) {
  const ordre = ['6e', '4e', '3e'];
  const sims = [];
  RESSOURCES.forEach(r => {
    const v = r.liens && r.liens.simulation;
    if (!v) return;
    /* une adresse seule : on affiche le titre du chapitre ; une liste : le texte de chaque bouton */
    const liste = Array.isArray(v) ? v.map(l => ({ nom: (l.texte || r.titre).replace(/^Simulation\s*:\s*/i, ''), url: l.url }))
                                   : [{ nom: r.titre, url: v }];
    liste.forEach(l => sims.push({ niveau: r.niveau, code: r.code, nom: l.nom, url: l.url }));
  });
  sims.sort((a, b) => ordre.indexOf(a.niveau) - ordre.indexOf(b.niveau));
  sims.forEach(sm => {
    const li = el('li', 'sim-item');
    li.dataset.level = sm.niveau;
    li.appendChild(el('span', 'sim-level', sm.niveau));
    const a = el('a', '', (sm.code ? sm.code + ' · ' : '') + sm.nom.charAt(0).toUpperCase() + sm.nom.slice(1) + ' ↗');
    a.href = sm.url; a.target = '_blank'; a.rel = 'noopener';
    li.appendChild(a);
    simList.appendChild(li);
  });
  if (!sims.length) simList.appendChild(el('li', '', 'Bientôt disponible.'));
}

/* ---------- 4. Mini-quiz de démonstration (section « Une question pour commencer ») ---------- */
document.querySelectorAll('.quiz-options button').forEach(btn => btn.addEventListener('click', () => {
  const feedback = document.getElementById('quizFeedback');
  document.querySelectorAll('.quiz-options button').forEach(b => {
    b.classList.remove('correct', 'wrong');
    b.disabled = true;
  });
  if (btn.dataset.answer === 'true') {
    btn.classList.add('correct');
    feedback.textContent = 'Bonne réponse : une balance mesure la masse. Le dynamomètre mesure une force et le thermomètre une température.';
  } else {
    btn.classList.add('wrong');
    document.querySelector('[data-answer="true"]').classList.add('correct');
    feedback.textContent = 'Pas tout à fait. La bonne réponse est une balance : elle mesure la masse.';
  }
}));

/* ---------- 5. Année du pied de page ---------- */
const annee = document.getElementById('year');
if (annee) annee.textContent = new Date().getFullYear();
