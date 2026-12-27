# © 2026 Claude PETINIOT – Tous droits réservés
# Copie les images calculées dans le jeu et écrit blackout-lumen-city/js/decors.js (positions des éléments animés).
# Usage (depuis la racine du dépôt) : python outils/decors_lumen/installer.py .
import sys, os, json, shutil

ICI = os.path.dirname(os.path.abspath(__file__))
ICI = os.path.join(ICI, 'sortie')
JEU = os.path.join(sys.argv[1], 'blackout-lumen-city')
DEST = os.path.join(JEU, 'img', 'nuit')
ETATS = ['accueil'] + ['p%d-%s' % (n, e) for n in range(1, 6) for e in ('off', 'on')]
OBJETS = ['rame-on', 'rame-off', 'pales-on', 'pales-off', 'drone-on', 'drone-off', 'volant1-on', 'volant2-on', 'ronde-off']

def r(v):
    if isinstance(v, float): return round(v, 1)
    if isinstance(v, list): return [r(x) for x in v]
    if isinstance(v, dict): return {k: r(x) for k, x in v.items()}
    return v

os.makedirs(DEST, exist_ok=True)
donnees = {'etats': {}, 'objets': {}}
for nom in ETATS:
    shutil.copy(os.path.join(ICI, 'img', nom + '.webp'), DEST)
    d = json.load(open(os.path.join(ICI, 'img', nom + '.json')))
    # pas d'étoile scintillante sur la lune ; pas de clignotement d'enseigne devant l'installation du premier plan
    d['ciel'] = [p for p in d['ciel'] if (p[0]-510)**2 + (p[1]-162)**2 > 55**2]
    d['enseignes'] = [e for e in d['enseignes'] if (e[0] + e[2] < 330 or e[0] > 880 or e[1] + e[3] < 340) and e[2] > 0 and 0 < e[0] + e[2] and e[0] < 1200]
    donnees['etats'][nom] = r(d)
for nom in OBJETS:
    shutil.copy(os.path.join(ICI, 'img', nom + '.webp'), DEST)
    donnees['objets'][nom] = json.load(open(os.path.join(ICI, 'img', nom + '.json')))['box']
with open(os.path.join(JEU, 'js', 'decors.js'), 'w', encoding='utf-8') as f:
    f.write("/* © 2026 Claude PETINIOT – Tous droits réservés\n   Fichier écrit par outils/decors_lumen/installer.py : positions des éléments animés dans les images de nuit. */\n")
    f.write("export const REPERES = " + json.dumps(donnees, ensure_ascii=False, separators=(',', ':')) + ";\n")
print('installé :', len(ETATS) + len(OBJETS), 'images')
