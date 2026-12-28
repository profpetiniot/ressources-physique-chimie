#!/usr/bin/env python3
"""
CHIFFREMENT DES PAGES RÉSERVÉES
================================
Les cours PDF (pdf/*.pdf), les pages réservées (dossiers interactif/, methodes/, chasse-au-tresor/,
blackout-lumen-city/, mission-neovia/) et les énoncés des escape games (js/enigmes.js) sont stockés
CHIFFRÉS dans le dépôt public : sans le mot de passe, leur contenu est illisible, même en lisant le code source,
en coupant JavaScript ou en parcourant le dépôt GitHub.

Chiffrement : AES-256-GCM ; clé dérivée du mot de passe par PBKDF2-SHA256 (600 000 itérations,
sel aléatoire). Le navigateur fait le même calcul (acces.js) quand on saisit le mot de passe.

LE MOT DE PASSE N'EST JAMAIS ÉCRIT DANS LE DÉPÔT. Le script le demande au clavier, ou le lit
dans la variable d'environnement MOT_DE_PASSE_SITE.

Utilisation (depuis la racine du dépôt) :
    python3 outils/chiffrement.py etat              liste les fichiers réservés en clair / chiffrés
    python3 outils/chiffrement.py ouvrir FICHIER…   déchiffre ces fichiers sur place pour les modifier
    python3 outils/chiffrement.py chiffrer          chiffre tous les fichiers réservés encore en clair
    python3 outils/chiffrement.py init              nouveau mot de passe (première fois) : écrit le sel
                                                    et le témoin dans acces.js
    python3 outils/chiffrement.py changer           change le mot de passe : déchiffre tout avec
                                                    l'ancien, puis rechiffre tout avec le nouveau

Avant chaque commit : « etat » doit indiquer 0 fichier en clair.

PDF chiffré : le fichier garde son nom (pdf/X.pdf) mais contient REPERE_PDF + IV (12 octets) + données
chiffrées. Le site l'ouvre avec lire.html?f=X.pdf, qui le déchiffre dans le navigateur.
Ajouter ou remplacer un cours : déposer le PDF en clair, lancer outils/copyright.py puis
outils/alleger_pdf.py sur ce PDF, et enfin « chiffrer ».
"""
import base64, getpass, glob, html, json, os, re, secrets, sys
from hashlib import pbkdf2_hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from copyright import MENTION   # outils/copyright.py : année selon la date du jour

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSSIERS = ("interactif", "methodes", "chasse-au-tresor", "blackout-lumen-city", "mission-neovia")
ENIGMES = ("chasse-au-tresor/js/enigmes.js", "blackout-lumen-city/js/enigmes.js", "mission-neovia/js/enigmes.js")
ACCES = os.path.join(RACINE, "acces.js")
ITER = 600000
TEMOIN_TEXTE = "acces-ok"
REPERE_HTML = 'id="page-chiffree"'
REPERE_JS = "// CONTENU-CHIFFRE"
REPERE_PDF = b"PC-CHIFFRE-1\n"   # début d'un PDF chiffré

b64 = lambda b: base64.b64encode(b).decode()
unb64 = lambda s: base64.b64decode(s)

# ---------------------------------------------------------------- réglages dans acces.js
def lire_reglages():
    s = open(ACCES, encoding="utf-8").read()
    m = re.search(r"var CHIFFREMENT = (\{.*?\});", s, re.S)
    if not m:
        sys.exit("acces.js ne contient pas de bloc CHIFFREMENT : lancer d'abord « init ».")
    r = json.loads(m.group(1))
    if not r.get("sel"):
        sys.exit("Aucun mot de passe défini : lancer d'abord « init ».")
    return r

def ecrire_reglages(r):
    s = open(ACCES, encoding="utf-8").read()
    bloc = "var CHIFFREMENT = " + json.dumps(r, ensure_ascii=False) + ";"
    s, n = re.subn(r"var CHIFFREMENT = \{.*?\};", lambda _: bloc, s, count=1, flags=re.S)
    if n != 1:
        sys.exit("Bloc CHIFFREMENT introuvable dans acces.js.")
    open(ACCES, "w", encoding="utf-8").write(s)

def demander_mot_de_passe(invite="Mot de passe du site : ", confirmer=False):
    mdp = os.environ.get("MOT_DE_PASSE_SITE")
    if mdp is None:
        mdp = getpass.getpass(invite)
        if confirmer and getpass.getpass("Confirmation : ") != mdp:
            sys.exit("Les deux saisies sont différentes.")
    mdp = mdp.strip()
    if confirmer and len(mdp) < 16:
        sys.exit("Mot de passe trop court : utiliser au moins 16 caractères (par exemple 4 ou 5 mots).")
    return mdp

def deriver(mdp, sel, iterations=ITER):
    return pbkdf2_hmac("sha256", mdp.encode("utf-8"), sel, iterations, dklen=32)

def chiffrer_octets(cle, donnees):
    iv = secrets.token_bytes(12)
    return iv, AESGCM(cle).encrypt(iv, donnees, None)

def dechiffrer_octets(cle, iv, donnees):
    return AESGCM(cle).decrypt(iv, donnees, None)

def cle_verifiee(mdp, r):
    cle = deriver(mdp, unb64(r["sel"]), r["iterations"])
    try:
        if dechiffrer_octets(cle, unb64(r["temoin"]["iv"]), unb64(r["temoin"]["donnees"])).decode() != TEMOIN_TEXTE:
            raise ValueError
    except Exception:
        sys.exit("Mot de passe incorrect.")
    return cle

# ---------------------------------------------------------------- fichiers réservés
def fichiers_reserves():
    l = []
    for d in DOSSIERS:
        l += sorted(glob.glob(os.path.join(RACINE, d, "*.html")))
    l += [os.path.join(RACINE, e) for e in ENIGMES if os.path.exists(os.path.join(RACINE, e))]
    l += sorted(glob.glob(os.path.join(RACINE, "pdf", "*.pdf")))
    return l

def est_chiffre(chemin):
    if chemin.endswith(".pdf"):
        return open(chemin, "rb").read(len(REPERE_PDF)) == REPERE_PDF
    s = open(chemin, encoding="utf-8").read()
    return (REPERE_JS in s) if chemin.endswith(".js") else (REPERE_HTML in s)

def titre_de(source):
    m = re.search(r"<title>(.*?)</title>", source, re.S | re.I)
    return html.unescape(m.group(1).strip()) if m else "Ressource réservée"

def mention_de(source):
    """Mention déjà portée par le document (il garde son année quand on le rechiffre), sinon celle du jour."""
    m = re.search(r"© \d{4} Claude PETINIOT – Tous droits réservés", source)
    return m.group(0) if m else MENTION

def page_chiffree(cle, source, chemin):
    iv, donnees = chiffrer_octets(cle, source.encode("utf-8"))
    prof = os.path.relpath(RACINE, os.path.dirname(chemin)).replace(os.sep, "/")
    titre = html.escape(titre_de(source))
    mention = mention_de(source)
    return (
        '<!DOCTYPE html>\n<html lang="fr"><head><meta charset="utf-8">\n'
        f'<script src="{prof}/acces.js" data-chiffre></script>\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        '<meta name="author" content="Claude PETINIOT">\n'
        f'<meta name="copyright" content="{mention}">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>{titre}</title>\n'
        f'<link rel="icon" href="{prof}/favicon.ico?v=5" sizes="any">\n'
        '<link rel="apple-touch-icon" sizes="180x180" href="https://profpetiniot.github.io/ressources-physique-chimie/images/icons/apple-touch-icon.png?v=5">\n'
        '</head>\n<body>\n'
        '<!-- Ressource réservée : son contenu est chiffré (AES-256-GCM). Le mot de passe permet de la déchiffrer. -->\n'
        f'<script type="text/plain" {REPERE_HTML} data-iv="{b64(iv)}">{b64(donnees)}</script>\n'
        f'<noscript><p style="font-family:system-ui,sans-serif;padding:24px">Ressource réservée : activez JavaScript et saisissez le mot de passe pour l\'ouvrir.</p></noscript>\n'
        f'<footer style="text-align:center;font:12px system-ui,sans-serif;color:#7a8b99;padding:12px">{mention}</footer>\n'
        '</body></html>\n'
    )

def module_chiffre(cle, source, chemin):
    noms = re.findall(r"^export const (\w+)", source, re.M)
    if not noms:
        sys.exit("Aucun « export const » dans " + chemin)
    iv, donnees = chiffrer_octets(cle, source.encode("utf-8"))
    prof = os.path.relpath(RACINE, os.path.dirname(chemin)).replace(os.sep, "/")
    return (
        f"/* {mention_de(source)} */\n{REPERE_JS} : énoncés de l'escape game, chiffrés (AES-256-GCM). Voir outils/chiffrement.py.\n"
        f'import {{ dechiffrerModule }} from "{prof}/acces-module.js";\n'
        f'const m = await dechiffrerModule("{b64(iv)}", "{b64(donnees)}", import.meta.url);\n'
        f"export const {{ {', '.join(noms)} }} = m;\n"
    )

def dechiffrer_fichier(cle, chemin):
    if chemin.endswith(".pdf"):
        brut = open(chemin, "rb").read()[len(REPERE_PDF):]
        try:
            clair = dechiffrer_octets(cle, brut[:12], brut[12:])
        except Exception:
            sys.exit("Impossible de déchiffrer " + chemin + " avec ce mot de passe.")
        open(chemin, "wb").write(clair)
        return
    s = open(chemin, encoding="utf-8").read()
    if chemin.endswith(".js"):
        m = re.search(r'dechiffrerModule\("([^"]+)", "([^"]+)"', s)
    else:
        m = re.search(r'id="page-chiffree" data-iv="([^"]+)">([^<]+)</script>', s)
    if not m:
        sys.exit("Format chiffré non reconnu : " + chemin)
    try:
        clair = dechiffrer_octets(cle, unb64(m.group(1)), unb64(m.group(2))).decode("utf-8")
    except Exception:
        sys.exit("Impossible de déchiffrer " + chemin + " avec ce mot de passe.")
    open(chemin, "w", encoding="utf-8").write(clair)

def chiffrer_fichier(cle, chemin):
    if chemin.endswith(".pdf"):
        clair = open(chemin, "rb").read()
        if not clair.startswith(b"%PDF"):
            sys.exit("Ce fichier n'est pas un PDF : " + chemin)
        iv, donnees = chiffrer_octets(cle, clair)
        open(chemin, "wb").write(REPERE_PDF + iv + donnees)
        return
    s = open(chemin, encoding="utf-8").read()
    sortie = module_chiffre(cle, s, chemin) if chemin.endswith(".js") else page_chiffree(cle, s, chemin)
    open(chemin, "w", encoding="utf-8").write(sortie)

def rel(c):
    return os.path.relpath(c, RACINE)

# ---------------------------------------------------------------- commandes
def cmd_etat():
    clairs = [c for c in fichiers_reserves() if not est_chiffre(c)]
    total = len(fichiers_reserves())
    print(f"{total - len(clairs)} fichier(s) réservé(s) chiffré(s), {len(clairs)} en clair.")
    for c in clairs:
        print("  EN CLAIR :", rel(c))
    return 1 if clairs else 0

def cmd_chiffrer():
    r = lire_reglages()
    cle = cle_verifiee(demander_mot_de_passe(), r)
    n = 0
    for c in fichiers_reserves():
        if not est_chiffre(c):
            chiffrer_fichier(cle, c); n += 1
    print(f"{n} fichier(s) chiffré(s).")

def cmd_ouvrir(chemins):
    r = lire_reglages()
    cle = cle_verifiee(demander_mot_de_passe(), r)
    for c in chemins:
        c = os.path.abspath(c)
        if est_chiffre(c):
            dechiffrer_fichier(cle, c); print("Déchiffré :", rel(c))
        else:
            print("Déjà en clair :", rel(c))
    print("Penser à relancer « chiffrer » avant de publier.")

def nouveaux_reglages(mdp):
    sel = secrets.token_bytes(16)
    cle = deriver(mdp, sel)
    iv, donnees = chiffrer_octets(cle, TEMOIN_TEXTE.encode())
    return cle, {"sel": b64(sel), "iterations": ITER, "temoin": {"iv": b64(iv), "donnees": b64(donnees)}}

def cmd_init():
    s = open(ACCES, encoding="utf-8").read()
    m = re.search(r"var CHIFFREMENT = (\{.*?\});", s, re.S)
    if m and json.loads(m.group(1)).get("sel"):
        sys.exit("Un mot de passe existe déjà : utiliser « changer ».")
    _, r = nouveaux_reglages(demander_mot_de_passe("Nouveau mot de passe : ", confirmer=True))
    ecrire_reglages(r)
    print("Mot de passe enregistré (sel et témoin écrits dans acces.js). Lancer maintenant « chiffrer ».")

def cmd_changer():
    r = lire_reglages()
    ancienne = cle_verifiee(demander_mot_de_passe("Ancien mot de passe : "), r)
    if "MOT_DE_PASSE_SITE_NOUVEAU" in os.environ:
        nouveau = os.environ["MOT_DE_PASSE_SITE_NOUVEAU"].strip()
    else:
        nouveau = getpass.getpass("Nouveau mot de passe : ").strip()
        if getpass.getpass("Confirmation : ").strip() != nouveau:
            sys.exit("Les deux saisies sont différentes.")
    if len(nouveau) < 16:
        sys.exit("Mot de passe trop court : utiliser au moins 16 caractères.")
    chiffres = [c for c in fichiers_reserves() if est_chiffre(c)]
    for c in chiffres:
        dechiffrer_fichier(ancienne, c)
    cle, r2 = nouveaux_reglages(nouveau)
    ecrire_reglages(r2)
    for c in fichiers_reserves():
        if not est_chiffre(c):
            chiffrer_fichier(cle, c)
    print(f"Mot de passe changé ; {len(fichiers_reserves())} fichier(s) rechiffré(s).")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("etat", "chiffrer", "ouvrir", "init", "changer"):
        print(__doc__); sys.exit(0)
    if a[0] == "etat": sys.exit(cmd_etat())
    if a[0] == "chiffrer": cmd_chiffrer()
    if a[0] == "ouvrir": cmd_ouvrir(a[1:])
    if a[0] == "init": cmd_init()
    if a[0] == "changer": cmd_changer()
