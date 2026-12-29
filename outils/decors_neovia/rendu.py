# © 2026 Claude PETINIOT – Tous droits réservés
# Calcule les images du jeu. Usage :
#   python3 rendu.py [--essai] NOM-avant NOM-apres …      calcul 3D puis développement
#   python3 rendu.py [--essai] --dev NOM-avant …          développement seul (le calcul 3D est relu dans sortie/)
import sys, os, json, time, types
from base import *
import sites, ville

def nom_fichier(nom, essai, ext): return os.path.join(SORTIE, nom + ('-essai' if essai else '') + ext)

def scene(nom, essai):
    base_, etat = nom.rsplit('-', 1); t = time.time(); vider(); vue, r = sites.SITES[base_](etat); print('construit', round(time.time()-t), 's', flush=True)
    w, h = (960, 540) if essai else (1920, 1080)
    infos = dict(r, vue=dict(pos=vue.pos, t=vue.t, l=vue.l, f=vue.f, decal=vue.decal), eol=[vue.proj(p) for p in ville.EOL], points={k: vue.proj(p) for k, p in r.get('points', {}).items()})
    json.dump(infos, open(nom_fichier(nom, essai, '.json'), 'w'), default=float)
    q = calculer(nom, w, h, 28 if essai else r.get('ech', 46), .05 if essai else .028, rebonds=r.get('rebonds', 6))
    np.savez(nom_fichier(nom, essai, '.npz'), **{k: v.astype(np.float16 if k != 'd' else np.float32) for k, v in q.items()})

def composer(nom, essai):
    etat = nom.rsplit('-', 1)[1]; r = json.load(open(nom_fichier(nom, essai, '.json'))); q = {k: v.astype(np.float32) for k, v in np.load(nom_fichier(nom, essai, '.npz')).items()}
    q.setdefault('ad', q['a']); im = brume(q, types.SimpleNamespace(**r['vue']), etat, sites.AZ, r.get('brume', 1), r.get('sol', 0), hc=r.get('hc', 260.))
    return im, q, r

def developpe(nom, essai):
    im, q, r = composer(nom, essai); v = developper(im, r['expo'], **r.get('dev', {}))
    post.image(v).save(nom_fichier(nom, essai, '.jpg'), quality=95); print('fini', nom, 'médiane', round(float(np.median(im.mean(-1))), 3), flush=True)

if __name__ == '__main__':
    essai = '--essai' in sys.argv
    for n in sys.argv[1:]:
        if n.startswith('--'): continue
        if '--dev' not in sys.argv: scene(n, essai)
        developpe(n, essai)
