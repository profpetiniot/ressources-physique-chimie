/* =====================================================================
   ACCES.JS — accès réservé par mot de passe, avec pages chiffrées
   ---------------------------------------------------------------------
   Seul le quiz « Teste tes connaissances » de l'accueil est en accès
   libre. Toutes les ressources (cours PDF, méthodes, activités, quiz,
   exercices, animations, simulations, escape games) sont stockées
   CHIFFRÉES (AES-256-GCM) dans le dépôt : sans le mot de passe, leur
   contenu est illisible. Les pages de niveau et « Pour aller plus loin »
   affichent l'écran du mot de passe (data-protege).

   Le mot de passe n'est écrit nulle part. Le bloc CHIFFREMENT ci-dessous
   ne contient que le sel et un « témoin » chiffré qui permet de vérifier
   le mot de passe. La clé est dérivée du mot de passe par PBKDF2-SHA256
   (600 000 itérations), puis gardée dans le navigateur (stockage local,
   clé « pc-cle ») pour ne pas redemander le mot de passe à chaque page.

   Pour chiffrer, déchiffrer ou changer le mot de passe : outils/chiffrement.py

   Utilisation :
   - pages principales : <script src="acces.js"></script>
   - pages chiffrées  : <script src="../acces.js" data-chiffre></script> (écrit par outils/chiffrement.py)
   - pages en clair   : <script src="../acces.js" data-protege></script> (page déchiffrée ou en cours de modification)
   - cours PDF        : lire.html?f=X.pdf déchiffre pdf/X.pdf (Acces.dechiffrerPdf)
   ===================================================================== */
(function () {
  'use strict';
  var CHIFFREMENT = {"sel": "Bw8LgtW0QtTlSO2BXBt/oA==", "iterations": 600000, "temoin": {"iv": "eBw/oIHzm+pmaDTc", "donnees": "QBcBkvxZrK4eVFMW0NOJ3gy2KZX9Q80K"}};
  var CLE = 'pc-cle';
  var MENTION = '© 2026 Claude PETINIOT – Tous droits réservés';

  function lire() { try { return localStorage.getItem(CLE); } catch (e) { return null; } }
  function ecrire(v) { try { if (v) localStorage.setItem(CLE, v); else localStorage.removeItem(CLE); localStorage.removeItem('pc-acces'); } catch (e) {} }
  function estDeverrouille() { return !!lire(); }

  var b64 = function (u8) { var s = ''; for (var i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000)); return btoa(s); };
  var unb64 = function (s) { var b = atob(s), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; };
  function cryptoOk() { return !!(window.crypto && crypto.subtle && window.TextEncoder && window.TextDecoder); }

  function importerCle(brute) { return crypto.subtle.importKey('raw', brute, 'AES-GCM', false, ['decrypt']); }
  function cleStockee() { var v = lire(); return v ? importerCle(unb64(v)) : Promise.reject(new Error('pas de clé')); }
  function dechiffrer(cle, iv, donnees) {
    return crypto.subtle.decrypt({ name: 'AES-GCM', iv: unb64(iv) }, cle, unb64(donnees))
      .then(function (b) { return new TextDecoder().decode(b); });
  }
  /* déchiffre un texte avec la clé gardée dans le navigateur */
  function dechiffrerTexte(iv, donnees) { return cleStockee().then(function (c) { return dechiffrer(c, iv, donnees); }); }

  /* déchiffre un PDF chiffré par outils/chiffrement.py : « PC-CHIFFRE-1\n » + IV (12 octets) + données */
  var REPERE_PDF = 'PC-CHIFFRE-1\n';
  function dechiffrerPdf(tampon) {
    var u = new Uint8Array(tampon), n = REPERE_PDF.length;
    for (var i = 0; i < n; i++) if (u[i] !== REPERE_PDF.charCodeAt(i)) return Promise.reject(new Error('format'));
    return cleStockee().then(function (c) {
      return crypto.subtle.decrypt({ name: 'AES-GCM', iv: u.subarray(n, n + 12) }, c, u.subarray(n + 12));
    });
  }

  /* vérifie le mot de passe ; résout true si c'est le bon (et garde la clé) */
  function verifier(mdp) {
    if (!cryptoOk()) return Promise.reject(new Error('Navigateur trop ancien'));
    var C = CHIFFREMENT;
    return crypto.subtle.importKey('raw', new TextEncoder().encode(String(mdp).trim()), 'PBKDF2', false, ['deriveBits'])
      .then(function (base) { return crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: unb64(C.sel), iterations: C.iterations }, base, 256); })
      .then(function (bits) {
        var brute = new Uint8Array(bits);
        return importerCle(brute)
          .then(function (cle) { return dechiffrer(cle, C.temoin.iv, C.temoin.donnees); })
          .then(function (t) { if (t === 'acces-ok') { ecrire(b64(brute)); try { window.dispatchEvent(new Event('acces-ouvert')); } catch (e) {} return true; } return false; }, function () { return false; });
      });
  }
  function verrouiller() { ecrire(null); }

  /* formulaire de mot de passe réutilisable (menu de la barre de navigation et écran de verrouillage) */
  function formulaire(surSucces) {
    var f = document.createElement('form');
    f.className = 'acces-form';
    f.setAttribute('autocomplete', 'off');
    f.innerHTML =
      '<label class="acces-label" for="accesCode">Mot de passe</label>' +
      '<div class="acces-ligne"><input id="accesCode" class="acces-input" type="password" maxlength="120" autocomplete="off" autocapitalize="off" spellcheck="false" required aria-describedby="accesMsg">' +
      '<button class="acces-ok" type="submit">Valider</button></div>' +
      '<p class="acces-msg" id="accesMsg" role="alert"></p>';
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var champ = f.querySelector('input'), msg = f.querySelector('.acces-msg'), btn = f.querySelector('button');
      msg.textContent = 'Vérification…'; msg.className = 'acces-msg'; btn.disabled = true;
      verifier(champ.value).then(function (ok) {
        btn.disabled = false;
        if (ok) { msg.textContent = 'Accès déverrouillé.'; msg.className = 'acces-msg ok'; surSucces(); }
        else { msg.textContent = 'Mot de passe incorrect.'; msg.className = 'acces-msg ko'; champ.value = ''; champ.focus(); }
      }).catch(function () { btn.disabled = false; msg.textContent = 'Votre navigateur ne permet pas de vérifier le mot de passe.'; msg.className = 'acces-msg ko'; });
    });
    return f;
  }

  var CSS =
    '.acces-form{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;font:15px/1.4 system-ui,"Segoe UI",Roboto,sans-serif;color:#26435a}' +
    '.acces-label{font-weight:700}' +
    '.acces-ligne{display:flex;gap:8px;min-width:0}' +
    '.acces-input{flex:1 1 auto;width:100%;min-width:0;box-sizing:border-box;font:inherit;font-size:16px;padding:8px 10px;border:2px solid #cfe3e4;border-radius:8px;background:#fff;color:#26435a}' +
    '.acces-input:focus{outline:3px solid #1d727c;outline-offset:1px}' +
    '.acces-ok{flex:none;font:inherit;font-weight:700;background:#c9ebe7;border:2px solid #1d727c;color:#26435a;border-radius:8px;padding:8px 14px;cursor:pointer}' +
    '.acces-ok:disabled{opacity:.6;cursor:wait}' +
    '.acces-msg{margin:0;min-height:1.3em;font-size:13px;font-weight:600}.acces-msg.ok{color:#1d6b3d}.acces-msg.ko{color:#a8301f}' +
    /* écran de verrouillage des pages réservées */
    'html.acces-verrou body>*:not(.acces-ecran){display:none!important}' +
    '.acces-ecran{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px;background:linear-gradient(160deg,#e6f6f4,#ebe4fa);box-sizing:border-box}' +
    '.acces-carte{background:#fff;border:1px solid #d9e8ea;border-radius:14px;box-shadow:0 15px 40px #193a4c1a;padding:26px;max-width:400px;width:100%;box-sizing:border-box;font-family:system-ui,"Segoe UI",Roboto,sans-serif;color:#26435a}' +
    '.acces-carte h1{font-size:1.3rem;margin:0 0 8px}.acces-carte p{margin:0 0 14px;color:#53697c;font-size:.95rem}' +
    '.acces-carte .acces-liens{margin:16px 0 0;font-size:.9rem}.acces-carte .acces-liens a{color:#1d727c}' +
    '.acces-carte .acces-copy{margin:18px 0 0;font-size:.75rem;color:#7a8b99;text-align:center}';
  function injecterCSS() {
    if (document.getElementById('acces-css')) return;
    var st = document.createElement('style'); st.id = 'acces-css'; st.textContent = CSS;
    (document.head || document.documentElement).appendChild(st);
  }

  /* ---------- pages réservées ---------- */
  var script = document.currentScript;
  var chiffree = script && script.hasAttribute('data-chiffre');
  var protege = script && script.hasAttribute('data-protege');
  var racine = script ? script.getAttribute('src').replace(/acces\.js.*$/, '') : '';
  injecterCSS();

  /* ---------- mesure d'audience : GoatCounter (sans cookie, données agrégées) ----------
     GOATCOUNTER = code du site choisi à l'inscription sur goatcounter.com
     (statistiques sur https://CODE.goatcounter.com). Vide : rien n'est compté.
     Le script de comptage est hébergé sur le site (goatcounter.js, licence ISC).
     Pour ne pas compter ses propres visites : ouvrir une page du site en ajoutant
     #toggle-goatcounter à la fin de l'adresse (une fois par navigateur). */
  var GOATCOUNTER = 'labocppc';
  function compterVisite() {
    if (!GOATCOUNTER || document.querySelector('script[data-goatcounter]')) return;
    var s = document.createElement('script');
    s.async = true;
    s.src = racine + 'goatcounter.js';
    s.setAttribute('data-goatcounter', 'https://' + GOATCOUNTER + '.goatcounter.com/count');
    (document.head || document.documentElement).appendChild(s);
  }

  function ecranVerrou(surSucces) {
    document.documentElement.classList.add('acces-verrou');
    var montrer = function () {
      var ecran = document.createElement('div'); ecran.className = 'acces-ecran';
      var carte = document.createElement('div'); carte.className = 'acces-carte';
      carte.innerHTML = '<h1>🔒 Accès réservé</h1><p>Cette ressource est réservée. Saisis le mot de passe pour l’ouvrir. Seul le quiz « Teste tes connaissances » de la page d’accueil est en accès libre.</p>';
      carte.appendChild(formulaire(function () { surSucces(ecran); }));
      carte.insertAdjacentHTML('beforeend', '<p class="acces-liens"><a href="' + racine + 'index.html">← Retour à l’accueil du site</a></p><p class="acces-copy">' + MENTION + '</p>');
      ecran.appendChild(carte);
      document.body.insertBefore(ecran, document.body.firstChild);
      var champ = ecran.querySelector('input'); if (champ) champ.focus();
    };
    if (document.body) montrer(); else document.addEventListener('DOMContentLoaded', montrer);
  }

  /* page chiffrée : on remplace le document par la page déchiffrée */
  function ouvrirPageChiffree() {
    var bloc = document.getElementById('page-chiffree');
    if (!bloc) return Promise.reject(new Error('contenu absent'));
    return dechiffrerTexte(bloc.getAttribute('data-iv'), bloc.textContent.trim()).then(function (source) {
      document.open(); document.write(source); document.close();
    });
  }
  if (chiffree) {
    var essayer = function () {
      ouvrirPageChiffree().catch(function () {
        verrouiller();   /* clé absente ou périmée (mot de passe changé) */
        compterVisite();   /* visite d'une page réservée sans le mot de passe */
        ecranVerrou(function () { ouvrirPageChiffree(); });
      });
    };
    /* attendre la fin du chargement avant de réécrire le document : sinon le navigateur abandonne
       parfois les scripts externes de la page déchiffrée (quiz, classification… restaient vides) */
    if (document.readyState === 'complete') essayer();
    else window.addEventListener('load', function () { setTimeout(essayer, 0); });
  } else {
    compterVisite();   /* page en clair ou page réservée déchiffrée (comptée une seule fois) */
  }
  if (!chiffree && protege && !estDeverrouille()) {
    ecranVerrou(function (ecran) { document.documentElement.classList.remove('acces-verrou'); ecran.remove(); });
  }

  window.Acces = { estDeverrouille: estDeverrouille, verifier: verifier, verrouiller: verrouiller, formulaire: formulaire, dechiffrerTexte: dechiffrerTexte, dechiffrerPdf: dechiffrerPdf, ecranVerrou: ecranVerrou };
})();
