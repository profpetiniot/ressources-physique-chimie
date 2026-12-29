# © 2026 Claude PETINIOT – Tous droits réservés
# Éléments animés du jeu, dessinés avec la même lumière et le même développement que les images fixes :
#   python3 anime.py tambours avant|apres     les hublots des deux lave-linge (images successives d'une boucle)
#   python3 anime.py anemometre avant|apres   les trois coupelles de l'anémomètre (fond transparent)
#   python3 anime.py panache                  la fumée de la centrale et la direction de son mouvement
#   python3 anime.py pales                    le rotor des éoliennes (fond transparent)
import sys, math, json
from base import *
import sites, interieur, rendu, post, panache as pn
from sites import AZ
W, H = 1920, 1080

def tambours(etat, n=20):
    nom = 'buanderie-' + etat; im, q, r = rendu.composer(nom, False); f = open(os.path.join(SORTIE, f'anim-{nom}.json'), 'w')
    (x1, y1, _), (x2, y2, _) = r['points']['hublot1'], r['points']['hublot2']; z = [x1 - .036, min(y1, y2) - .072, x2 + .044, max(y1, y2) + .076]
    z = [round(z[0]*W)/W, round(z[1]*H)/H, round(z[2]*W)/W, round(z[3]*H)/H]; json.dump(dict(zone=z, n=n), f); h, w = im.shape[:2]
    a, b, c, d = [round(v) for v in (z[0]*w, z[1]*h, z[2]*w, z[3]*h)]; T = []
    for i in range(n):
        vider(); vue, _ = sites.SITES['buanderie'](etat, tambour=i/n)
        s = calculer(f'tb{i}', w, h, 40, .03, bords=(z[0], z[2], z[1], z[3]), rebonds=6); j = im.copy(); hh, ww = min(d-b, s['img'].shape[0]), min(c-a, s['img'].shape[1]); j[b:b+hh, a:a+ww] = s['img'][:hh, :ww]
        g = 60; y0, x0 = max(0, b-g), max(0, a-g)                # développement d'un morceau : même exposition, sans vignettage ni grain, ajoutés d'après l'image fixe
        T.append(developper(j[y0:d+g, x0:c+g], r['expo'], vig=0, grain=0, k=w/1920, **r.get('dev', {}))[b-y0:d-y0, a-x0:c-x0]); print(i, flush=True)
    np.save(os.path.join(SORTIE, f'anim-{nom}.npy'), np.array(T, np.float32))

def anemometre(etat, n=12):
    nom = 'climat-' + etat; r = json.load(open(rendu.nom_fichier('climat-' + etat, False, '.json'))); x, y, _ = r['points']['anemo']; d = .062; z = [x - d, y - d*16/9*.62, x + d, y + d*16/9*.62]
    z = [round(z[0]*W)/W, round(z[1]*H)/H, round(z[2]*W)/W, round(z[3]*H)/H]; T = []; json.dump(dict(zone=z, n=n), open(os.path.join(SORTIE, f'anim-{nom}.json'), 'w'))
    for i in range(n):
        vider(); v = r['vue']; vue = Vue(tuple(v['pos']), v['t'], v['l'], v['f'], f=9, nettete=6); ciel_monde(etat, AZ); soleil_lampe(etat, AZ)
        noir, blanc = uni('metal noir', '#15171a', .38, .7, .1), uni('coupelle', '#d8552f', .35, 0, .2); c = V((.5 - 1.85 - .70, 6.4, 3.5))
        cyl(c.x, c.y, c.z - .03, .026, .06, noir)
        for k in range(3):
            a = 2*math.pi*(k + i/n)/3; u = V((math.cos(a), math.sin(a), 0)); w_ = V((-math.sin(a), math.cos(a), 0)); tube([tuple(c), tuple(c + u*.20)], .0065, noir)
            o = tour([(.052*math.sin(t), -.052*math.cos(t)) for t in np.linspace(0.001, math.pi/2, 14)] + [(.048*math.sin(t), -.048*math.cos(t)) for t in np.linspace(math.pi/2, 0.001, 14)], blanc, 40); o.location = c + u*.23; o.rotation_euler = w_.to_track_quat('Z', 'Y').to_euler()
        s = calculer(f'an{i}', W, H, 64, .02, bords=(z[0], z[2], z[1], z[3]), rebonds=4); al = np.clip(s['a'], 0, 1)[..., None]; fond = np.array([.5, .5, .5])/r['expo']
        T.append(np.concatenate([developper(s['img'] + fond*0, r['expo'], vig=0, grain=0, halo=0, k=1), al], -1))
    np.save(os.path.join(SORTIE, f'anim-{nom}.npy'), np.array(T, np.float32))

def fumee():
    r = json.load(open(rendu.nom_fichier('cheminee-avant', False, '.json'))); v = r['vue']; x, y, d = r['points']['cheminee']; m = v['f']/36/d       # largeur d'image par mètre
    x0, x1, z0, z1 = -330, 34, -14, 172; w, h = 1024, 520; p = pn.panache(w, h, x0, x1, z0, z1); fl = pn.flux(256, 130, x0, x1, z0, z1)
    from scipy import ndimage as nd
    a = np.clip(p[..., 3:], 0, 1); c = p[..., :3]/np.maximum(a, .02); s = ciel.dirs_camera(64, 36, v['f'], v['t'], v['l']); air = ciel.ciel_dirs(s[18:20, 8:20], 'avant', AZ, nuages=False)[0].mean((0, 1))
    # fumées grises : contraste des volutes accentué, bords éclairés par le Soleil, un peu d'air entre l'appareil et la fumée
    l = c.mean(-1, keepdims=True); l = nd.gaussian_filter(l, (1, 1, 0)); g = .11*np.clip(l/.88, .5, 1.75)**4.2; t = np.clip((l - .8)/.6, 0, 1); c = g*(np.array([.93, 1.0, 1.12])*(1 - t) + np.array([1.30, 1.0, .66])*t); c = c*.95 + air*.05
    e = developper(c, .85, vig=0, grain=0, halo=0, k=1, contraste=1.15, sat=.95); gris = e.mean(-1, keepdims=True); e = e + (gris*np.array([1.01, 1.0, .965]) - e)*.8*(1 - t); np.save(os.path.join(SORTIE, "anim-panache.npy"), np.concatenate([e, a], -1).astype(np.float32)); np.save(os.path.join(SORTIE, 'anim-flux.npy'), fl)
    json.dump(dict(zone=[x + x0*m, y - z1*m*16/9, x + x1*m, y - z0*m*16/9]), open(os.path.join(SORTIE, 'anim-panache.json'), 'w'))

def pales(n=512):
    """rotor à trois pales vu de face, adouci, blanc cassé"""
    k = 4; N = n*k; y, x = np.mgrid[0:N, 0:N]; x = (x + .5)/N*2 - 1; y = 1 - (y + .5)/N*2; a = np.zeros((N, N)); l = np.zeros((N, N))
    for i in range(3):
        t = math.pi/2 + i*2*math.pi/3; u = x*math.cos(t) + y*math.sin(t); v = -x*math.sin(t) + y*math.cos(t)
        lg = np.interp(u, [0, .05, .16, .30, .97, 1], [.012, .013, .034, .031, .007, 0]); ax = np.interp(u, [0, .16, 1], [0, .010, 0])
        q = (np.abs(v - ax) < lg) & (u > 0) & (u < .985); a[q] = 1; l[q] = (.80 + .20*np.clip((v - ax)/np.maximum(lg, 1e-6), -1, 1)*(1 if i else .4))[q]
    q = np.hypot(x, y) < .030; a[q] = 1; l[q] = .84
    a = a.reshape(n, k, n, k).mean((1, 3)); l = l.reshape(n, k, n, k).mean((1, 3))/np.maximum(a, 1e-6); np.save(os.path.join(SORTIE, 'anim-pales.npy'), np.stack([l*1.0, l*.97, l*.92, a], -1).astype(np.float32))

if __name__ == '__main__':
    dict(tambours=tambours, anemometre=anemometre, panache=fumee, pales=pales)[sys.argv[1]](*sys.argv[2:])
