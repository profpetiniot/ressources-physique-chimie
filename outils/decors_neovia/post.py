# © 2026 Claude PETINIOT – Tous droits réservés
# Développement « photo » : brume, halos, courbe de film (AgX), étalonnage commun à toutes les scènes, grain.
import numpy as np, math
from PIL import Image, ImageFilter
from scipy import ndimage as nd

A = np.array([[0.842479062253094, 0.0784335999999992, 0.0792237451477643], [0.0423282422610123, 0.878468636469772, 0.0791661274605434], [0.0423756549057051, 0.0784336, 0.879142973793104]])
AI = np.linalg.inv(A)
def agx(lin, contraste=1.0, sat=1.0, chaud=(1, 1, 1)):
    """courbe de film AgX (approximation polynomiale publique), rendu proche d'une pellicule"""
    v = np.maximum(lin, 1e-10) @ A.T
    v = np.clip((np.log2(np.maximum(v, 1e-10)) + 12.47393)/(4.026069 + 12.47393), 0, 1)
    x2 = v*v; x4 = x2*x2
    v = 15.5*x4*x2 - 40.14*x4*v + 31.96*x4 - 6.868*x2*v + 0.4298*x2 + 0.1191*v - 0.00232
    lum = (v*[0.2126, 0.7152, 0.0722]).sum(-1, keepdims=True)
    v = np.clip(v, 0, None)**contraste*np.array(chaud)
    lum = (v*[0.2126, 0.7152, 0.0722]).sum(-1, keepdims=True)
    v = lum + (v - lum)*sat
    v = v @ AI.T
    return np.clip(v, 0, 1)       # déjà en valeurs d'affichage (gamma 2,2 incluse)

def flou(a, s):
    f = max(1, int(s//3))
    if f == 1: return np.stack([nd.gaussian_filter(a[..., c], s) for c in range(a.shape[2])], -1)
    h, w = a.shape[:2]; H, W = h//f*f, w//f*f
    p = np.pad(a, ((0, (-h) % f), (0, (-w) % f), (0, 0)), 'edge')
    b = p.reshape(p.shape[0]//f, f, p.shape[1]//f, f, -1).mean((1, 3))
    b = np.stack([nd.gaussian_filter(b[..., c], s/f, mode='nearest') for c in range(b.shape[2])], -1)
    o = np.stack([nd.zoom(b[..., c], f, order=1, grid_mode=True, mode='nearest') for c in range(b.shape[2])], -1)
    return o[:h, :w]

def bloom(lin, force=0.06, k=1.0):
    """diffusion dans l'objectif : les hautes lumières débordent doucement"""
    v = np.minimum(lin, 40.0)
    return lin*(1-force) + force*(flou(v, 6*k)*0.45 + flou(v, 28*k)*0.33 + flou(v, 110*k)*0.22)

def finir(v, grain=0.010, vignette=0.20, graine=1):
    h, w = v.shape[:2]
    y = np.linspace(-1, 1, h)[:, None]; x = np.linspace(-1, 1, w)[None, :]
    v = v*(1 - vignette*np.clip(x*x*0.7 + y*y*0.6 - 0.25, 0, 1.2))[..., None]
    r = np.random.default_rng(graine)
    g = nd.gaussian_filter(r.normal(0, 1, (h, w)), 0.7)*1.6
    lum = v.mean(-1)
    v = v + (g*grain*(1 - 0.6*lum))[..., None]
    return np.clip(v, 0, 1)

def aberration(v, k=0.0006):
    """très légère aberration chromatique vers les bords, comme un vrai objectif"""
    h, w = v.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    out = v.copy()
    for c, s in ((0, 1 + k), (2, 1 - k)):
        out[..., c] = nd.map_coordinates(v[..., c], [(yy - h/2)/s + h/2, (xx - w/2)/s + w/2], order=1, mode='nearest')
    return out

def image(v): return Image.fromarray((np.clip(v, 0, 1)*255 + .5).astype(np.uint8))
