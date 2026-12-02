/* =====================================================================
   ACCES.JS — accès réservé par code
   ---------------------------------------------------------------------
   Seuls les cours PDF sont en accès libre. Toutes les autres ressources
   (méthodes, activités, quiz, exercices, animations, simulations…)
   demandent le code d'accès.

   Le code n'est PAS écrit en clair : seule son empreinte SHA-256 est
   enregistrée ci-dessous. Pour changer de code, calculer l'empreinte du
   nouveau code (par exemple : python3 -c "import hashlib;print(hashlib.sha256(b'NOUVEAU').hexdigest())")
   et la coller dans EMPREINTE.

   ATTENTION : sur un hébergement statique (GitHub Pages), ce verrou est
   une barrière dissuasive, pas une protection forte.

   Utilisation :
   - pages principales : <script src="acces.js"></script>
   - pages réservées  : <script src="../acces.js" data-protege></script>
     (dans le <head> : la page est masquée tant que le code n'est pas saisi)
   ===================================================================== */
(function () {
  'use strict';
  var EMPREINTE = 'f757709ea42f2f0823bb63b83613f116c77b4215b565786ec8b19c2a662e6c93';
  var CLE = 'pc-acces';
  var MENTION = '© 2026 Claude PETINIOT – Tous droits réservés';

  function lire() { try { return localStorage.getItem(CLE); } catch (e) { return null; } }
  function ecrire(v) { try { if (v) localStorage.setItem(CLE, v); else localStorage.removeItem(CLE); } catch (e) {} }
  function estDeverrouille() { return lire() === EMPREINTE; }

  function hex(buf) { return Array.prototype.map.call(new Uint8Array(buf), function (b) { return ('0' + b.toString(16)).slice(-2); }).join(''); }
  function empreinte(texte) {
    if (window.crypto && crypto.subtle && window.TextEncoder) {
      return crypto.subtle.digest('SHA-256', new TextEncoder().encode(texte)).then(hex);
    }
    return Promise.reject(new Error('Navigateur trop ancien'));
  }
  /* vérifie le code ; résout true si c'est le bon (et déverrouille) */
  function verifier(code) {
    return empreinte(String(code).trim()).then(function (h) {
      if (h === EMPREINTE) { ecrire(h); return true; }
      return false;
    });
  }
  function verrouiller() { ecrire(null); }

  /* formulaire de code réutilisable (menu de la barre de navigation et écran de verrouillage) */
  function formulaire(surSucces) {
    var f = document.createElement('form');
    f.className = 'acces-form';
    f.setAttribute('autocomplete', 'off');
    f.innerHTML =
      '<label class="acces-label" for="accesCode">Code d’accès</label>' +
      '<div class="acces-ligne"><input id="accesCode" class="acces-input" type="password" inputmode="numeric" maxlength="12" required aria-describedby="accesMsg">' +
      '<button class="acces-ok" type="submit">Valider</button></div>' +
      '<p class="acces-msg" id="accesMsg" role="alert"></p>';
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var champ = f.querySelector('input'), msg = f.querySelector('.acces-msg');
      verifier(champ.value).then(function (ok) {
        if (ok) { msg.textContent = 'Accès déverrouillé.'; msg.className = 'acces-msg ok'; surSucces(); }
        else { msg.textContent = 'Code incorrect.'; msg.className = 'acces-msg ko'; champ.value = ''; champ.focus(); }
      }).catch(function () { msg.textContent = 'Votre navigateur ne permet pas de vérifier le code.'; msg.className = 'acces-msg ko'; });
    });
    return f;
  }

  var CSS =
    '.acces-form{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;font:15px/1.4 system-ui,"Segoe UI",Roboto,sans-serif;color:#26435a}' +
    '.acces-label{font-weight:700}' +
    '.acces-ligne{display:flex;gap:8px;min-width:0}' +
    '.acces-input{flex:1 1 auto;width:100%;min-width:0;box-sizing:border-box;font:inherit;font-size:18px;letter-spacing:.3em;padding:8px 10px;border:2px solid #cfe3e4;border-radius:8px;background:#fff;color:#26435a}' +
    '.acces-input:focus{outline:3px solid #1d727c;outline-offset:1px}' +
    '.acces-ok{flex:none;font:inherit;font-weight:700;background:#c9ebe7;border:2px solid #1d727c;color:#26435a;border-radius:8px;padding:8px 14px;cursor:pointer}' +
    '.acces-msg{margin:0;min-height:1.3em;font-size:13px;font-weight:600}.acces-msg.ok{color:#1d6b3d}.acces-msg.ko{color:#a8301f}' +
    /* écran de verrouillage des pages réservées */
    'html.acces-verrou body>*:not(.acces-ecran){display:none!important}' +
    '.acces-ecran{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px;background:linear-gradient(160deg,#e6f6f4,#ebe4fa);box-sizing:border-box}' +
    '.acces-carte{background:#fff;border:1px solid #d9e8ea;border-radius:14px;box-shadow:0 15px 40px #193a4c1a;padding:26px;max-width:380px;width:100%;box-sizing:border-box;font-family:system-ui,"Segoe UI",Roboto,sans-serif;color:#26435a}' +
    '.acces-carte h1{font-size:1.3rem;margin:0 0 8px}.acces-carte p{margin:0 0 14px;color:#53697c;font-size:.95rem}' +
    '.acces-carte .acces-liens{margin:16px 0 0;font-size:.9rem}.acces-carte .acces-liens a{color:#1d727c}' +
    '.acces-carte .acces-copy{margin:18px 0 0;font-size:.75rem;color:#7a8b99;text-align:center}';
  function injecterCSS() {
    if (document.getElementById('acces-css')) return;
    var st = document.createElement('style'); st.id = 'acces-css'; st.textContent = CSS;
    (document.head || document.documentElement).appendChild(st);
  }

  /* ---------- pages réservées : écran de code tant que l'accès n'est pas déverrouillé ---------- */
  var script = document.currentScript;
  var protege = script && script.hasAttribute('data-protege');
  injecterCSS();
  if (protege && !estDeverrouille()) {
    document.documentElement.classList.add('acces-verrou');
    var montrer = function () {
      var ecran = document.createElement('div'); ecran.className = 'acces-ecran';
      var carte = document.createElement('div'); carte.className = 'acces-carte';
      carte.innerHTML = '<h1>🔒 Accès réservé</h1><p>Cette ressource est réservée. Saisis le code d’accès pour l’ouvrir. Les cours PDF restent en accès libre.</p>';
      carte.appendChild(formulaire(function () { document.documentElement.classList.remove('acces-verrou'); ecran.remove(); }));
      var racine = script.getAttribute('src').replace(/acces\.js.*$/, '');
      carte.insertAdjacentHTML('beforeend', '<p class="acces-liens"><a href="' + racine + 'index.html">← Retour à l’accueil du site</a></p><p class="acces-copy">' + MENTION + '</p>');
      ecran.appendChild(carte);
      document.body.insertBefore(ecran, document.body.firstChild);
      var champ = ecran.querySelector('input'); if (champ) champ.focus();
    };
    if (document.body) montrer(); else document.addEventListener('DOMContentLoaded', montrer);
  }

  window.Acces = { estDeverrouille: estDeverrouille, verifier: verifier, verrouiller: verrouiller, formulaire: formulaire };
})();
