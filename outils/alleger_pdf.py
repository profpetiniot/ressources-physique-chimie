#!/usr/bin/env python3
"""
Allège les cours PDF pour un affichage plus rapide (téléphones, 4G) sans toucher au texte :
les photos sont réduites à une résolution d'affichage d'environ 170 ppp et réenregistrées en JPEG ;
une image n'est remplacée que si la nouvelle version est nettement plus légère (au moins 25 % de gain).
Le texte, les liens et la mention de copyright ne sont pas modifiés.

Utilisation (depuis la racine du dépôt) :
    python3 outils/alleger_pdf.py pdf/FICHIER.pdf [autres fichiers…]
    python3 outils/alleger_pdf.py pdf/*.pdf
"""
import io, re, subprocess, sys
from pypdf import PdfReader, PdfWriter
from PIL import Image

PPP_MAX = 170        # résolution d'affichage visée
QUALITE = 80         # qualité JPEG
GAIN_MIN = 0.25      # gain minimal pour remplacer une image

def resolutions(chemin):
    """ppp d'affichage de chaque image, d'après pdfimages (numéro d'objet -> ppp le plus grand)."""
    sortie = subprocess.run(["pdfimages", "-list", chemin], capture_output=True, text=True).stdout.splitlines()[2:]
    ppp = {}
    for l in sortie:
        c = l.split()
        if len(c) < 14 or c[2] not in ("image",):
            continue
        obj, x, y = int(c[10]), float(c[12]), float(c[13])
        ppp[obj] = max(ppp.get(obj, 0), x, y)
    return ppp

def alleger(chemin):
    avant = open(chemin, "rb").read()
    if not avant.startswith(b"%PDF-"):
        print(f"{chemin} : PDF chiffré, à ouvrir d'abord (python3 outils/chiffrement.py ouvrir {chemin})")
        return
    ppp = resolutions(chemin)
    w = PdfWriter(clone_from=PdfReader(io.BytesIO(avant)))
    vus, remplacees = set(), 0
    for page in w.pages:
        for img in page.images:
            ref = img.indirect_reference
            if ref is None or ref.idnum in vus:
                continue
            vus.add(ref.idnum)
            obj = ref.get_object()
            if "/SMask" in obj or "/Mask" in obj:
                continue          # image avec transparence : laissée telle quelle (sinon fond noir)
            taille = len(getattr(obj, "_data", b"") or b"")   # taille actuelle (données compressées)
            pil = img.image
            if pil.mode not in ("RGB", "L"):
                if pil.mode in ("P", "RGBA", "LA", "CMYK"):
                    pil = pil.convert("RGB")
                else:
                    continue
            r = ppp.get(ref.idnum, 0)
            if r > PPP_MAX:
                f = PPP_MAX / r
                pil = pil.resize((max(1, round(pil.width * f)), max(1, round(pil.height * f))), Image.LANCZOS)
            essai = io.BytesIO(); pil.save(essai, "JPEG", quality=QUALITE, optimize=True)
            if taille and len(essai.getvalue()) > (1 - GAIN_MIN) * taille:
                continue
            img.replace(pil, quality=QUALITE)
            remplacees += 1
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    for page in w.pages:
        page.compress_content_streams()
    sortie = io.BytesIO(); w.write(sortie); apres = sortie.getvalue()
    if len(apres) < len(avant) * 0.95:
        open(chemin, "wb").write(apres)
        print(f"{chemin} : {len(avant)//1024} Ko -> {len(apres)//1024} Ko ({remplacees} image(s) allégée(s))")
    else:
        print(f"{chemin} : déjà léger ({len(avant)//1024} Ko), inchangé")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(0)
    for c in sys.argv[1:]:
        alleger(c)
