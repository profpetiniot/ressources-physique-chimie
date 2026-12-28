#!/usr/bin/env python3
"""
Ajoute le copyright sur les documents du site. Le script peut être relancé autant
de fois que nécessaire : un document qui porte déjà la mention n'est pas modifié.

  - PDF du dossier pdf/ : mention en bas à droite de CHAQUE page ;
  - pages HTML : mention visible en pied de page + balises <meta> author / copyright ;
  - images SVG du dossier images/ : mention intégrée au fichier (<metadata>), invisible à l'écran.

Utilisation (depuis la racine du dépôt) :
    python3 outils/copyright.py            # traite tous les PDF et toutes les pages
    python3 outils/copyright.py pdf/X.pdf  # traite seulement les fichiers indiqués

Dépendances : pypdf et reportlab (pip install pypdf reportlab).
"""
import io, os, re, subprocess, sys
from datetime import date


def mention_du(jour):
    """Mention à poser sur un document marqué ce jour-là : 2027 à partir du 1er janvier 2027
    (consigne de l'enseignant). Les documents déjà marqués 2026 gardent leur date."""
    annee = 2027 if jour >= date(2027, 1, 1) else 2026
    return f"© {annee} Claude PETINIOT – Tous droits réservés"


MENTION = mention_du(date.today())         # repris par outils/chiffrement.py
AUTEUR = "Claude PETINIOT"
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPERE_PDF = "/CopyrightPetiniot"          # marqueur dans les métadonnées du PDF


# ----------------------------------------------------------------- PDF
def a_la_mention(page):
    """Vrai si la page contient déjà la mention sous forme de texte."""
    try:
        t = " ".join((page.extract_text() or "").split())
    except Exception:
        return False
    return "PETINIOT" in t and "Tous droits réservés" in t


def tamponner_pdf(chemin):
    """Ajoute la mention en bas à droite des pages qui ne la portent pas déjà.
    Une page qui a déjà la mention (écrite dans le cours lui-même) n'est pas retouchée."""
    if open(chemin, "rb").read(5) != b"%PDF-":
        return 0   # PDF chiffré (outils/chiffrement.py) : la mention a été posée avant le chiffrement
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    lecteur = PdfReader(chemin)
    manquantes = [i for i, page in enumerate(lecteur.pages) if not a_la_mention(page)]
    if not manquantes:
        return False
    ecrivain = PdfWriter()
    for i, page in enumerate(lecteur.pages):
        if i in manquantes:
            l, h = float(page.mediabox.width), float(page.mediabox.height)
            tampon = io.BytesIO()
            c = canvas.Canvas(tampon, pagesize=(l, h))
            c.setFont("Helvetica", 7.5)
            c.setFillColorRGB(0.35, 0.40, 0.45)
            # en bas à droite, à 9 pt du bord : zone vérifiée libre sur tous les cours
            c.drawRightString(l - 36, 9, MENTION)
            c.save()
            tampon.seek(0)
            page.merge_page(PdfReader(tampon).pages[0])
        ecrivain.add_page(page)
    meta = dict(lecteur.metadata or {})
    meta.update({"/Author": AUTEUR, "/Copyright": MENTION, REPERE_PDF: "oui"})
    ecrivain.add_metadata(meta)
    with open(chemin, "wb") as f:
        ecrivain.write(f)
    return True


# ----------------------------------------------------------------- HTML
PIED_STYLE = ("text-align:center;font-size:.8rem;color:#53697c;"
              "padding:14px 16px 26px;margin:0")

def marquer_html(chemin):
    s = open(chemin, encoding="utf-8").read()
    if AUTEUR in s:
        return False
    # 1) balises meta, juste après la balise charset
    metas = (f'\n<meta name="author" content="{AUTEUR}">'
             f'\n<meta name="copyright" content="{MENTION}">')
    s = re.sub(r'(<meta charset="utf-8">)', r"\1" + metas, s, count=1, flags=re.I)
    # 2) mention visible
    if '<span id="year"></span> · Site pédagogique indépendant' in s:
        # pages principales (accueil, pages de niveau)
        s = s.replace('© <span id="year"></span> · Site pédagogique indépendant',
                      f'{MENTION} · Site pédagogique indépendant')
    elif re.search(r'<footer class="site-foot">', s):
        # pages de contenu avec pied de page : on ajoute une ligne
        s = re.sub(r'(<footer class="site-foot">)(.*?)(</footer>)',
                   lambda m: m.group(1) + m.group(2) + "<br>" + MENTION + m.group(3),
                   s, count=1, flags=re.S)
    else:
        # pages sans pied de page (animations, simulations…) : on en crée un
        pied = f'<footer class="copyright" style="{PIED_STYLE}">{MENTION}</footer>\n'
        i = s.rfind("</body>")
        s = s[:i] + pied + s[i:]
    open(chemin, "w", encoding="utf-8").write(s)
    return True


# ----------------------------------------------------------------- SVG
def marquer_svg(chemin):
    s = open(chemin, encoding="utf-8").read()
    if AUTEUR in s:
        return False
    s = re.sub(r"(<svg\b[^>]*>)", r"\1\n<metadata>" + MENTION + "</metadata>", s, count=1)
    open(chemin, "w", encoding="utf-8").write(s)
    return True


def fichiers_suivis(motif):
    sortie = subprocess.run(["git", "ls-files", motif], cwd=RACINE,
                            capture_output=True, text=True).stdout.split()
    return [os.path.join(RACINE, f) for f in sortie]


if __name__ == "__main__":
    cibles = [os.path.abspath(a) for a in sys.argv[1:]] or \
             fichiers_suivis("pdf/*.pdf") + fichiers_suivis("*.html") + fichiers_suivis("images/*.svg")
    nb_pdf = nb_html = nb_svg = 0
    for f in cibles:
        if f.endswith(".pdf"):
            nb_pdf += tamponner_pdf(f)
        elif f.endswith(".html"):
            nb_html += marquer_html(f)
        elif f.endswith(".svg"):
            nb_svg += marquer_svg(f)
    print(f"Copyright ajouté : {nb_pdf} PDF, {nb_html} pages HTML, {nb_svg} images SVG "
          f"(les documents déjà marqués ont été laissés tels quels).")
