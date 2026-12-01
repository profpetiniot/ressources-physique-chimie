/* =====================================================================
   SCRIPT.JS — le comportement du site
   Tu n'as normalement JAMAIS besoin de modifier ce fichier :
   pour ajouter une ressource, modifie seulement ressources.js.
   ===================================================================== */

/* ---------- 1. Menu mobile ---------- */
const menuToggle = document.getElementById('menuToggle');
const mainNav = document.getElementById('mainNav');
menuToggle.addEventListener('click', () => {
  const open = mainNav.classList.toggle('open');
  menuToggle.setAttribute('aria-expanded', String(open));
});
mainNav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
  mainNav.classList.remove('open');
  menuToggle.setAttribute('aria-expanded', 'false');
}));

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

const grid = document.getElementById('resourceGrid');
if (typeof RESSOURCES === 'undefined') {
  /* ressources.js n'a pas été chargé ou contient une erreur */
  grid.appendChild(el('p', 'empty-state', 'Les ressources ne peuvent pas être affichées pour le moment.'));
  console.error('ressources.js est introuvable ou contient une erreur de syntaxe.');
} else {
  RESSOURCES.forEach(r => grid.appendChild(creerCarte(r)));
}

/* ---------- 3. Filtre par niveau et recherche ---------- */
let currentFilter = 'tous';
const cards = [...document.querySelectorAll('.resource-card')];
const searchInput = document.getElementById('searchInput');
const emptyState = document.getElementById('emptyState');

function updateResources() {
  const q = searchInput.value.trim().toLocaleLowerCase('fr');
  let visible = 0;
  cards.forEach(card => {
    const levelOk = currentFilter === 'tous' || card.dataset.level === currentFilter;
    const text = (card.dataset.search + ' ' + card.innerText).toLocaleLowerCase('fr');
    const searchOk = !q || text.includes(q);
    const show = levelOk && searchOk;
    card.hidden = !show;
    if (show) visible++;
  });
  if (visible === 0) {
    const niveauVide = !q && currentFilter !== 'tous';
    emptyState.textContent = niveauVide
      ? 'Les ressources de ' + currentFilter + ' arrivent bientôt.'
      : 'Aucune ressource ne correspond à cette recherche.';
  }
  emptyState.hidden = visible !== 0;
}

document.querySelectorAll('.filter').forEach(btn => btn.addEventListener('click', () => {
  document.querySelectorAll('.filter').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  currentFilter = btn.dataset.filter;
  updateResources();
}));
searchInput.addEventListener('input', updateResources);

/* Clic sur une carte de niveau (6e, 4e, 3e) */
document.querySelectorAll('.class-card').forEach(card => card.addEventListener('click', () => {
  document.querySelectorAll('.filter').forEach(b => b.classList.toggle('active', b.dataset.filter === card.dataset.level));
  currentFilter = card.dataset.level;
  document.getElementById('resourceTitle').textContent = 'Ressources de ' + card.dataset.level + '.';
  updateResources();
}));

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
document.getElementById('year').textContent = new Date().getFullYear();
