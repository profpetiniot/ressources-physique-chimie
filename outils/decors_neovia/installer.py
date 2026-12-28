# © 2026 Claude PETINIOT – Tous droits réservés
# Prépare les fichiers du jeu à partir de sortie/ : images WebP, cartes de relief et de matières, éléments animés, et js/decors.js.
#   python3 installer.py            (ou seulement certains sites : python3 installer.py climat garage)
import json, math, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import ciel, post, rendu, sites
from base import developper, SORTIE

ICI = os.path.dirname(os.path.abspath(__file__)); JEU = os.path.join(ICI, '..', '..', 'mission-neovia'); IMG = os.path.join(JEU, 'img', 'neovia'); os.makedirs(IMG, exist_ok=True)
VERSION = 1
SITES = ['accueil', 'maison', 'cheminee', 'garage', 'climat', 'buanderie']
PRES = dict(accueil=260., maison=5., cheminee=26., garage=4., climat=3., buanderie=2.6)      # distance (m) des objets « proches » de chaque vue
EXPO = json.load(open(os.path.join(ICI, 'expositions.json'))) if os.path.exists(os.path.join(ICI, 'expositions.json')) else {}
existe = lambda n: os.path.exists(rendu.nom_fichier(n, False, '.npz'))
u8 = lambda a: (np.clip(a, 0, 1)*255 + .5).astype(np.uint8)
def webp(im, nom, q=80, **k): im.save(os.path.join(IMG, nom + '.webp'), quality=q, method=6, **k); print(nom, im.size, os.path.getsize(os.path.join(IMG, nom + '.webp'))//1024, 'Ko')

def soleil(v):
    s = np.array(ciel.soleil(sites.AZ)); a, t = math.radians(v['l']), math.radians(v['t']); av = np.array([math.sin(a)*math.cos(t), math.cos(a)*math.cos(t), math.sin(t)]); dr = np.array([math.cos(a), -math.sin(a), 0]); ht = np.cross(dr, av)
    p = s @ av; return [round(.5 + v['f']/36*(s @ dr)/p - v['decal'][0], 4), round(.5 - 16/9*(v['f']/36*(s @ ht)/p - v['decal'][1]), 4)]

def image(nom):
    im, q, r = rendu.composer(nom, False); v = developper(im, EXPO.get(nom, r['expo']), **r.get('dev', {})); I = post.image(v); webp(I, nom, 88, use_sharp_yuv=True); return v, q, r

def matieres(nom, q, r):
    """6 vignettes en gris : proximité, végétation, lumières / ciel, eau, intérieur"""
    base_ = nom.rsplit('-', 1)[0]; W, H = 640, 360; red = lambda a: np.asarray(Image.fromarray(np.clip(a, 0, 1).astype(np.float32)).resize((W, H), Image.BOX))
    a = np.clip(q['ad'], 0, 1); d = np.where(a > .02, (q['d'] - 30000*(1 - a))/np.maximum(a, .02), 1e6); d = np.where(d <= 0, 1e6, d); k = PRES[base_]; p = k/(k + d)
    p = nd.gaussian_filter(nd.grey_dilation(nd.median_filter(p, 5), 9), 3); ciel_ = nd.grey_erosion(1 - a, 5) if base_ != 'buanderie' else (1 - a)
    dedans = (d < 40).astype(float) if base_ == 'buanderie' else np.zeros_like(a)
    lum = np.clip(q['lum'], 0, 1); veg = nd.gaussian_filter(np.clip(q['veg'], 0, 1), 2)
    T = Image.new('L', (W*3, H*2))
    for i, c in enumerate((p, veg, lum, ciel_, np.clip(q.get('eau', 0*a), 0, 1), dedans)): T.paste(Image.fromarray(u8(red(c))), (i % 3*W, i//3*H))
    webp(T.convert('RGB'), nom + '-m', 82)

def atlas(npy, nom, col, q):
    T = np.load(os.path.join(SORTIE, npy)); n, h, w, c = T.shape; lig = math.ceil(n/col); A = np.zeros((h*lig, w*col, c), np.float32)
    if c == 3:                       # bords fondus dans l'image fixe
        fx, fy = (np.clip(np.minimum(np.arange(m), np.arange(m)[::-1])/8, 0, 1) for m in (w, h)); T = np.concatenate([T, np.broadcast_to((fx[None]*fy[:, None])[None, ..., None], (n, h, w, 1))], -1); c = 4; A = np.zeros((h*lig, w*col, 4), np.float32)
    for i in range(n): A[i//col*h:(i//col+1)*h, i % col*w:(i % col+1)*w] = T[i]
    webp(Image.fromarray(u8(A), 'RGBA' if c == 4 else 'RGB'), nom, q); return n, lig

def principal():
    f = os.path.join(JEU, 'js', 'decors.js'); D = {}; choix = sys.argv[1:] or SITES + ['carte']
    if sys.argv[1:]: t = open(f).read(); D = json.loads(t[t.index('DECORS = ') + 9:].rstrip().rstrip(';'))
    for s in SITES:
        if s not in choix: continue
        if not (existe(s + '-avant') and existe(s + '-apres')): print('manque', s); continue
        d = dict(air=[]); V = {}
        for e in ('avant', 'apres'):
            v, q, r = image(f'{s}-{e}'); matieres(f'{s}-{e}', q, r); V[e] = v
            loin = (q['ad'] > .9) & (q['d'] > np.percentile(q['d'][q['ad'] > .9], 85)); d['air'].append([round(float(x), 3) for x in np.median(v[loin], 0)])
            if e == 'apres': d.update(foyer=r['foyer'], soleil=soleil(r['vue']) if s != 'buanderie' else [-9, -9]); R = r
        if s not in ('buanderie', 'maison'):
            # rotor de chaque éolienne : centre, rayon (55 m), voile d'air et sa couleur
            E = []; w = V['apres'].shape[1]; h = V['apres'].shape[0]
            for x, y, dist in R['eol']:
                if not (.0 < x < 1 and .0 < y < 1) or dist < 0: continue
                rr = 50*R['vue']['f']/36/dist; i, j = int(y*h), int(x*w)
                if q['d'][max(0, i+6):i+14, max(0, j-2):j+3].min() < dist*.8 and s != 'cheminee': continue            # cachée par un premier plan
                T = math.exp(-dist/9000); c = V['apres'][max(0, i-30):i+30, max(0, j-30):j+30].mean((0, 1)); E.append([round(x, 4), round(y, 4), round(rr, 4), round(1 - T*.85, 2), *[round(float(z), 2) for z in c]])
            if E: d['eol'] = E
        if s == 'cheminee' and os.path.exists(os.path.join(SORTIE, 'anim-panache.npy')):
            p = np.load(os.path.join(SORTIE, 'anim-panache.npy')); webp(Image.fromarray(u8(p), 'RGBA'), 'cheminee-panache', 80); fl = np.load(os.path.join(SORTIE, 'anim-flux.npy')); webp(Image.fromarray(np.concatenate([u8(fl*.5 + .5), np.zeros((*fl.shape[:2], 1), np.uint8)], -1)), 'cheminee-flux', 100, lossless=True)
            d['plume'] = [round(x, 4) for x in json.load(open(os.path.join(SORTIE, 'anim-panache.json')))['zone']]
            # image fixe avec la fumée, pour les ordinateurs sans carte graphique
            from PIL import Image as I_; v = V['avant'].copy(); h, w = v.shape[:2]; z = d['plume']; P = np.asarray(I_.fromarray(u8(p), 'RGBA').resize((round((z[2]-z[0])*w), round((z[3]-z[1])*h)), I_.LANCZOS)).astype(np.float32)/255
            ox, oy = round(z[0]*w), round(z[1]*h); P = P[max(0, -oy):, max(0, -ox):]; ox, oy = max(0, ox), max(0, oy); a = P[..., 3:]*np.clip(np.arange(P.shape[1])/40, 0, 1)[None, :, None]; v[oy:oy+P.shape[0], ox:ox+P.shape[1]] = v[oy:oy+P.shape[0], ox:ox+P.shape[1]]*(1 - a) + P[..., :3]*a; webp(post.image(v), 'cheminee-avant-fixe', 88, use_sharp_yuv=True)
        k = dict(buanderie=(5, 12, 80, .72), climat=(4, 14, 82, .6)).get(s)
        if k and all(os.path.exists(os.path.join(SORTIE, f'anim-{s}-{e}.npy')) for e in ('avant', 'apres')):
            for e in ('avant', 'apres'): n, lig = atlas(f'anim-{s}-{e}.npy', f'{s}-{e}-anim', k[0], k[2])
            d['anim'] = dict(zone=json.load(open(os.path.join(SORTIE, f'anim-{s}-apres.json')))['zone'], n=n, col=k[0], lig=lig, ips=k[1], pres=round(k[3], 2))
        D[s] = d
    p = os.path.join(SORTIE, 'anim-pales.npy'); os.path.exists(p) and webp(Image.fromarray(u8(np.load(p)), 'RGBA'), 'pales', 90)
    for e in ('avant', 'apres'):
        if 'carte' in choix and existe('carte-' + e): image('carte-' + e)
    json_ = json.dumps(D, ensure_ascii=False, indent=1)
    open(f, 'w').write('/* © 2026 Claude PETINIOT – Tous droits réservés\n   Fichier écrit par outils/decors_neovia/installer.py : ne pas le modifier à la main.\n   Position des éléments animés dans chaque image (de 0 à 1, depuis le coin en haut à gauche). */\nexport const VERSION = %d;\nexport const DECORS = %s;\n' % (VERSION, json_))
if __name__ == '__main__': principal()
