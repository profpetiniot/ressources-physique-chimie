# © 2026 Claude PETINIOT – Tous droits réservés
# Ciel étoilé, halos lumineux et étalonnage (appliqués après le rendu 3D)
import numpy as np
from PIL import Image, ImageFilter

def hexa(h): h = h.lstrip('#'); return np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)], np.float32)

def bruit(w, h, cellules, seed):
    r = np.random.default_rng(seed)
    a = Image.fromarray((r.random((cellules[1], cellules[0]))*255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(a, np.float32)/255

def ciel(w, h, k):
    """k = part de la ville alimentée (0 à 1) : le ciel se teinte de la lumière de la ville"""
    y = np.linspace(0, 1, h)[:, None]; x = np.linspace(0, 1, w)[None, :]
    def degrade(stops):
        ys = [s[0] for s in stops]
        return np.stack([np.interp(y[:, 0], ys, [hexa(s[1])[c] for s in stops]) for c in range(3)], 1)[:, None, :].repeat(w, 1)
    nuit = degrade([(0, '#050720'), (0.35, '#0b1038'), (0.62, '#1d2060'), (0.72, '#2a2668'), (1, '#0b0d2c')])
    ville = degrade([(0, '#070a2a'), (0.30, '#111a58'), (0.52, '#2b2f86'), (0.68, '#5a47a8'), (1, '#171a48')])
    img = (nuit*(1-k) + ville*k).astype(np.float32)
    asp = w/h
    def halo(cx, cy, rx, ry, col, force):
        d = ((x - cx)/rx)**2 + ((y - cy)/ry)**2
        a = (np.exp(-d)*force)[:, :, None]
        return 1 - (1 - img)*(1 - hexa(col)*a)
    img = halo(0.47, 0.50, 0.20, 0.26, '#ff3fae', 0.22 + 0.45*k)
    img = halo(0.62, 0.62, 0.30, 0.22, '#2fb8ff', 0.26 + 0.32*k)
    img = halo(0.22, 0.60, 0.22, 0.20, '#6a46ff', 0.12 + 0.34*k)
    # voiles de nuages colorés
    n = bruit(w, h, (7, 5), 3)*0.6 + bruit(w, h, (19, 13), 4)*0.3 + bruit(w, h, (53, 37), 5)*0.1
    voile = np.clip((n - 0.52)*3.2, 0, 1)*np.exp(-((y - 0.36)/0.24)**2)
    img = img + voile[:, :, None]*(hexa('#2a3a8c')*(1-k) + hexa('#8a4aa8')*k)*0.30
    # étoiles
    r = np.random.default_rng(11)
    calque = np.zeros((h, w), np.float32)
    for i in range(1500):
        sx, sy = r.integers(2, w-2), int((r.random()**1.5)*h*0.56) + 2
        b = r.random()**3*0.85 + 0.12
        calque[sy, sx] = b
        if i % 37 == 0:
            calque[sy-1:sy+2, sx] = b; calque[sy, sx-1:sx+2] = b
    etoiles = np.asarray(Image.fromarray((calque*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32)/255*1.5
    img = img + etoiles[:, :, None]*hexa('#dfe8ff')*(1 - 0.35*k)
    # la lune
    mx, my, mr = 0.425*w, 0.232*h, 0.0245*w
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.hypot(xx - mx, yy - my)
    disque = np.clip(mr - d + 0.5, 0, 1)
    crat = bruit(w, h, (90, 54), 8)
    lune = hexa('#e6eeff')*(1 - 0.14*np.clip((crat - 0.55)*5, 0, 1))[:, :, None]
    lune = lune*(1 - 0.25*np.clip(((xx - mx) + (yy - my))/mr*0.5 + 0.2, 0, 1))[:, :, None]
    img = img*(1 - disque[:, :, None]) + lune*disque[:, :, None]
    aura = (np.exp(-((d - mr)/(mr*2.4))**2)*(d > mr)*(0.34*(1-k) + 0.16*k))[:, :, None]
    img = 1 - (1 - img)*(1 - hexa('#9fbcff')*aura)
    return np.clip(img, 0, 1)

def flou(a, rayon):
    """flou gaussien rapide (sur image réduite)"""
    h, w = a.shape[:2]; f = max(1, int(rayon//4))
    im = Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))
    if f > 1: im = im.resize((w//f, h//f), Image.BOX)
    im = im.filter(ImageFilter.GaussianBlur(rayon/f))
    if f > 1: im = im.resize((w, h), Image.BICUBIC)
    return np.asarray(im, np.float32)/255

def halos(img, force=1.0, alpha=None):
    lum = img.max(axis=2)
    vif = img*np.clip((lum - 0.55)/0.40, 0, 1)[:, :, None]
    w = img.shape[1]/2000
    somme = flou(vif, 5*w)*0.55 + flou(vif, 18*w)*0.55 + flou(vif, 60*w)*0.55
    return np.clip(somme*force, 0, 1)

def etalonner(img):
    img = np.clip(img, 0, 1)
    img = img + 0.10*(img - img*img*(3 - 2*img))*(-1)        # contraste doux
    g = img.mean(axis=2, keepdims=True)
    img = g + (img - g)*1.10                                  # saturation
    h, w = img.shape[:2]
    y = np.linspace(-1, 1, h)[:, None]; x = np.linspace(-1, 1, w)[None, :]
    img = img*(1 - 0.22*np.clip((x*x*0.75 + y*y*0.55) - 0.35, 0, 1))[:, :, None]
    return np.clip(img, 0, 1)

def composer(rgba, k):
    a = np.asarray(rgba, np.float32)/255
    h, w = a.shape[:2]
    c = ciel(w, h, k)
    al = a[:, :, 3:4]
    img = a[:, :, :3]*al + c*(1 - al)
    hl = halos(a[:, :, :3]*al)
    img = 1 - (1 - img)*(1 - hl*0.85)
    return Image.fromarray((etalonner(img)*255).astype(np.uint8), 'RGB')
