/* © 2026 Claude PETINIOT – Tous droits réservés
   QUIZ DE L'ACCUEIL (section id="quiz" de index.html)
   - l'élève choisit son niveau (6e, 4e, 3e) ;
   - les questions de tous les chapitres du niveau arrivent dans le désordre,
     sans répétition tant que la série n'est pas terminée ;
   - une mauvaise réponse affiche une phrase de remédiation, puis la bonne réponse expliquée.
   Les questions sont dans quiz-accueil-questions.js. Rien n'est enregistré (ni cookie, ni stockage). */
(function () {
  var zone = document.getElementById('quizZone');
  if (!zone || typeof QUIZ_ACCUEIL === 'undefined') return;

  var NIVEAUX = { '6e': '6ème', '4e': '4ème', '3e': '3ème' };

  /* Titre des chapitres, lu dans ressources.js (cartes de cours) */
  var titres = {};
  if (typeof RESSOURCES !== 'undefined') {
    RESSOURCES.forEach(function (r) {
      if (r.code && r.type === 'cours') titres[r.niveau + '|' + r.code] = r.titre;
    });
  }

  function melanger(t) {
    for (var i = t.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var x = t[i]; t[i] = t[j]; t[j] = x;
    }
    return t;
  }

  /* Mélange en évitant, si possible, deux questions du même chapitre à la suite */
  function paquet(niveau) {
    var t = melanger(QUIZ_ACCUEIL.filter(function (q) { return q.niv === niveau; }));
    for (var i = 1; i < t.length; i++) {
      if (t[i].code !== t[i - 1].code) continue;
      for (var k = i + 1; k < t.length; k++) {
        if (t[k].code !== t[i - 1].code) {
          var x = t[i]; t[i] = t[k]; t[k] = x; break;
        }
      }
    }
    return t;
  }

  function el(tag, classe, texte) {
    var e = document.createElement(tag);
    if (classe) e.className = classe;
    if (texte != null) e.textContent = texte;
    return e;
  }

  var etat = null; // { niveau, questions, index, score, repondues }

  /* ---------- Écran 1 : choix du niveau ---------- */
  function ecranNiveau() {
    etat = null;
    zone.innerHTML = '';
    zone.removeAttribute('data-niveau');
    zone.appendChild(el('p', 'quiz-counter', 'ÉTAPE 1 · CHOISIS TON NIVEAU'));
    zone.appendChild(el('h3', 'quiz-question', 'En quelle classe es-tu ?'));
    var choix = el('div', 'quiz-niveaux');
    Object.keys(NIVEAUX).forEach(function (n) {
      var nb = QUIZ_ACCUEIL.filter(function (q) { return q.niv === n; }).length;
      var chap = {};
      QUIZ_ACCUEIL.forEach(function (q) { if (q.niv === n) chap[q.code] = 1; });
      var b = el('button', 'quiz-niveau');
      b.type = 'button';
      b.dataset.niveau = n;
      b.appendChild(el('strong', null, NIVEAUX[n]));
      b.appendChild(el('span', null, nb + ' questions · ' + Object.keys(chap).length + ' chapitres'));
      b.addEventListener('click', function () { demarrer(n); });
      choix.appendChild(b);
    });
    zone.appendChild(choix);
  }

  function demarrer(niveau) {
    etat = { niveau: niveau, questions: paquet(niveau), index: 0, score: 0, repondues: 0 };
    zone.dataset.niveau = niveau;
    ecranQuestion();
  }

  /* ---------- Écran 2 : une question ---------- */
  function ecranQuestion() {
    var q = etat.questions[etat.index];
    var total = etat.questions.length;
    zone.innerHTML = '';

    var haut = el('div', 'quiz-haut');
    var titre = titres[etat.niveau + '|' + q.code];
    haut.appendChild(el('p', 'quiz-counter',
      'QUESTION ' + (etat.index + 1) + ' / ' + total + ' · ' + NIVEAUX[etat.niveau].toUpperCase() + ' — ' +
      q.code + (titre ? ' · ' + titre.toUpperCase() : '')));
    haut.appendChild(el('p', 'quiz-score', 'Score : ' + etat.score + ' / ' + etat.repondues));
    zone.appendChild(haut);

    var barre = el('div', 'quiz-barre');
    var rempli = el('span');
    rempli.style.width = Math.round(100 * etat.index / total) + '%';
    barre.appendChild(rempli);
    zone.appendChild(barre);

    var h = el('h3', 'quiz-question', q.q);
    h.id = 'quizQuestion';
    h.tabIndex = -1;
    zone.appendChild(h);

    var reponses = melanger([{ t: q.bonne[0], e: q.bonne[1], ok: true }].concat(
      q.fausses.map(function (f) { return { t: f[0], e: f[1], ok: false }; })));

    var options = el('div', 'quiz-options');
    options.setAttribute('role', 'group');
    options.setAttribute('aria-labelledby', 'quizQuestion');
    var lettres = 'ABCD';
    reponses.forEach(function (r, i) {
      var b = el('button');
      b.type = 'button';
      b.appendChild(el('span', 'quiz-lettre', lettres[i]));
      b.appendChild(document.createTextNode(r.t));
      b.addEventListener('click', function () { corriger(r, b, reponses, options); });
      options.appendChild(b);
    });
    zone.appendChild(options);

    var retour = el('div', 'quiz-retour');
    retour.id = 'quizFeedback';
    retour.setAttribute('aria-live', 'polite');
    zone.appendChild(retour);

    var actions = el('div', 'quiz-actions');
    var changer = el('button', 'quiz-lien', 'Changer de niveau');
    changer.type = 'button';
    changer.addEventListener('click', ecranNiveau);
    actions.appendChild(changer);
    zone.appendChild(actions);
  }

  function corriger(r, bouton, reponses, options) {
    var boutons = options.querySelectorAll('button');
    var bonne = reponses.filter(function (x) { return x.ok; })[0];
    boutons.forEach(function (b, i) {
      b.disabled = true;
      if (reponses[i].ok) b.classList.add('correct');
    });
    etat.repondues++;
    var retour = document.getElementById('quizFeedback');
    retour.innerHTML = '';
    if (r.ok) {
      etat.score++;
      retour.className = 'quiz-retour quiz-retour-ok';
      retour.appendChild(el('strong', null, '✓ Bonne réponse ! '));
      retour.appendChild(document.createTextNode(r.e));
    } else {
      bouton.classList.add('wrong');
      retour.className = 'quiz-retour quiz-retour-faux';
      var p1 = el('p');
      p1.appendChild(el('strong', null, '✗ Ce n\'est pas la bonne réponse. '));
      p1.appendChild(document.createTextNode(r.e));
      var p2 = el('p');
      p2.appendChild(el('strong', null, 'La bonne réponse : '));
      p2.appendChild(document.createTextNode(bonne.t + '. ' + bonne.e));
      retour.appendChild(p1);
      retour.appendChild(p2);
    }
    zone.querySelector('.quiz-score').textContent = 'Score : ' + etat.score + ' / ' + etat.repondues;

    var actions = zone.querySelector('.quiz-actions');
    var derniere = etat.index + 1 >= etat.questions.length;
    var suivant = el('button', 'quiz-suivant', derniere ? 'Voir mon résultat →' : 'Question suivante →');
    suivant.type = 'button';
    suivant.addEventListener('click', function () {
      etat.index++;
      if (etat.index >= etat.questions.length) ecranFin();
      else { ecranQuestion(); document.getElementById('quizQuestion').focus({ preventScroll: true }); }
    });
    actions.insertBefore(suivant, actions.firstChild);
    suivant.focus({ preventScroll: true });
  }

  /* ---------- Écran 3 : fin de la série ---------- */
  function ecranFin() {
    var n = etat.questions.length;
    var pc = Math.round(100 * etat.score / n);
    zone.innerHTML = '';
    zone.appendChild(el('p', 'quiz-counter', 'SÉRIE TERMINÉE · ' + NIVEAUX[etat.niveau].toUpperCase()));
    var h = el('h3', 'quiz-question', 'Tu as répondu à toutes les questions de ' + NIVEAUX[etat.niveau] + ' !');
    h.id = 'quizQuestion';
    h.tabIndex = -1;
    zone.appendChild(h);
    zone.appendChild(el('p', 'quiz-bilan', etat.score + ' / ' + n + ' (' + pc + ' %)'));
    zone.appendChild(el('p', 'quiz-conseil', pc >= 80
      ? 'Excellent travail : tes connaissances sont solides.'
      : pc >= 50
        ? 'C\'est un bon début. Relis les cours et les cartes mentales des chapitres où tu as hésité, puis recommence.'
        : 'Pas de panique : relis les cours des chapitres de l\'année, puis recommence. Les questions reviendront dans un autre ordre.'));
    var actions = el('div', 'quiz-actions');
    var encore = el('button', 'quiz-suivant', 'Recommencer (nouvel ordre)');
    encore.type = 'button';
    var niveau = etat.niveau;
    encore.addEventListener('click', function () { demarrer(niveau); });
    var changer = el('button', 'quiz-lien', 'Changer de niveau');
    changer.type = 'button';
    changer.addEventListener('click', ecranNiveau);
    actions.appendChild(encore);
    actions.appendChild(changer);
    zone.appendChild(actions);
    h.focus({ preventScroll: true });
  }

  ecranNiveau();
})();
