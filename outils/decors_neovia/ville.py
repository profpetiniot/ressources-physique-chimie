# © 2026 Claude PETINIOT – Tous droits réservés
# La ville de Néovia au bord du lac, les forêts des collines et les éoliennes des crêtes (sans leurs pales : elles tournent dans le jeu).
import math, random
import numpy as np
from base import *
import nature

CENTRE = (60, 2950)

def m_facade(nom, verre, mur, ep=3.6, tr=2.4, part=.62, lum=.018, metal=.25):
    def f(t):
        p = t.sep(t.co()); u = t.ma('ADD', p[0], p[1]); n = t.sep(t.geo('Normal'))[2]
        iz = t.ma('FLOOR', t.ma('DIVIDE', p[2], ep)); iu = t.ma('FLOOR', t.ma('DIVIDE', u, tr))
        fz = t.ma('FRACT', t.ma('DIVIDE', p[2], ep)); fu = t.ma('FRACT', t.ma('DIVIDE', u, tr))
        w = t.ma('MULTIPLY', t.ma('LESS_THAN', fz, part), t.ma('LESS_THAN', fu, .9)); w = t.ma('MULTIPLY', w, t.ma('LESS_THAN', t.ma('ABSOLUTE', n), .5))
        wn = t.n('ShaderNodeTexWhiteNoise', noise_dimensions='3D'); t.rel(t.comb(iu, iz, t.ma('MULTIPLY', t.alea(), 91)), wn.inputs[0]); r = wn.outputs[0]
        c = t.mix(w, t.mix(t.ma('MULTIPLY', t.alea(), .6), mur, '#8d8a84'), verre)
        toit = t.ma('GREATER_THAN', n, .5); c = t.mix(toit, c, '#4a4f48')
        al = t.ma('MULTIPLY', w, t.ma('LESS_THAN', r, lum))
        return t.fin(t.pbr(c, t.plage(w, 0, 1, .75, .12), t.ma('MULTIPLY', w, metal), Emission_Color='#ffc27a', Emission_Strength=t.ma('MULTIPLY', al, 9.0)), lum=al)
    return mat(nom, f)

def ville(etat, n=430, graine=4):
    r = random.Random(graine); ap = etat == 'apres'
    ms = [m_facade('f1', '#31424a', '#c9c4ba'), m_facade('f2', '#223038', '#59605f', 3.8, 1.6, .8, .022, .5), m_facade('f3', '#3c4a4c', '#a8937a', 3.4, 3.0, .5), m_facade('f4', '#1d2a33', '#e4e2dc', 4.0, 5.0, .7, .018, .4)]
    vert = uni('toitvert', '#4f7230', .95); cx, cy = CENTRE; pris = []
    def libre(x, y, q):
        return all((x-a)**2 + (y-b)**2 > (q+c)**2*.42 for a, b, c in pris)
    k = 0
    while k < n:
        a, d = r.uniform(0, 2*math.pi), abs(r.gauss(0, 1))*520; x, y = cx + math.cos(a)*d*1.5, cy + math.sin(a)*d*.8
        s = r.uniform(20, 40)
        if y < 2330 or not libre(x, y, s): 
            if r.random() < .03: k += 1
            continue
        k += 1; pris.append((x, y, s)); z = float(nature.alt(x, y)[0]) - 3
        h = max(9, math.exp(-(d/430)**2)*r.uniform(45, 205) + r.uniform(8, 26)); w, p = s*r.uniform(.7, 1.1), s*r.uniform(.7, 1.1); rz = r.choice([0, .08, -.12, .5]); m = r.choice(ms); f = r.random()
        if h > 70 and f < .30:      # tour galbée
            nn = 40; pr = []
            for q in range(13): u = q/12; pr.append((w*.5*(1 - .42*u*u + .10*math.sin(u*3.1)), h*u))
            o = tour([(max(.1, a_), b_) for a_, b_ in pr] + [(.1, h)], m, nn, x=x, y=y, z=z); o.scale.y = r.uniform(.6, 1)
        elif h > 60 and f < .62:    # tours à retraits
            for q, (hh, e) in enumerate(((.6, 1), (.85, .78), (1, .56))): boite(x, y, z, w*e, p*e, h*hh, m, 0, rz)
        else: boite(x, y, z, w, p, h, m, 0, rz)
        if ap and r.random() < .5: boite(x, y, z + h, w*.9, p*.9, .8, vert, 0, rz)
        if r.random() < .3: boite(x + 3, y, z + h, w*.3, p*.3, 5, ms[1], 0, rz)
    # la tour emblème de Néovia : deux lames torsadées
    H = 330; x0, y0 = cx + 40, cy - 150; z0 = float(nature.alt(x0, y0)[0]) - 4
    for s in (-1, 1):
        vs, fs = [], []; nz = 70; ctr = [(-15, -3), (0, -8), (15, -3), (15, 3), (0, 8), (-15, 3)]
        for j in range(nz + 1):
            u = j/nz; a = s*.12 + u*1.35; e = 1 - .62*u**1.6; hh = H*(1 if s > 0 else .86)*u
            for px, py in ctr:
                px, py = px*e, (py + s*9.5)*e; vs.append((px*math.cos(a) - py*math.sin(a), px*math.sin(a) + py*math.cos(a), hh))
        c = len(ctr)
        for j in range(nz): fs += [(j*c+i, j*c+(i+1) % c, (j+1)*c+(i+1) % c, (j+1)*c+i) for i in range(c)]
        fs.append(tuple(range(nz*c, nz*c + c))); o = maille('embleme', vs, fs, m_facade('fe', '#2a3f4a', '#d8dad6', 4.0, 900., .82, .02, .7)); o.location = (x0, y0, z0)
    # maisons des faubourgs
    mh = [uni('mh1', '#b9ab98', .9), uni('mh2', '#8c7a68', .9), uni('mh3', '#d6d0c4', .9)]
    for i in range(420):
        x, y = cx + r.gauss(0, 900), cy + r.gauss(0, 420)
        if y < 2320: continue
        z = float(nature.alt(x, y)[0])
        if z > 90: continue
        boite(x, y, z - 2, r.uniform(9, 20), r.uniform(8, 14), r.uniform(6, 13), r.choice(mh), 0, r.uniform(0, 3))

def foret(etat, cam, n=60000, rmax=4200, rmin=70, graine=2, cone=None):
    """conifères et feuillus sur les pentes et les rives, visibles depuis la caméra"""
    c = collection('arbres'); 
    for g in range(4): nature.conifere(g, 17, c, etat, dens=.45)
    for g in range(3): nature.feuillu(g, 12, c, ('#27401a', '#5d7a2c') if etat == 'apres' else ('#4a3f20', '#8a6f34'), feuilles=5000, taille=.34)
    r = np.random.default_rng(graine); m = n*5; a = r.uniform(-.75, .75, m) + math.radians(cam.l); d = rmin + (rmax - rmin)*r.uniform(0, 1, m)**.75
    x, y = cam.pos[0] + np.sin(a)*d, cam.pos[1] + np.cos(a)*d; z = nature.alt(x, y); p = nature.alt(x + 14, y) - z; q = nature.alt(x, y + 14) - z; pente = np.hypot(p, q)/14
    f = nature._fb(1, 1, 1, 0, 0, 1, False); b = np.array([ciel.fbm(u/330, v/330, .7, 4) for u, v in zip(x, y)])
    ok = (pente < .9) & (z < 780) & (z > -2) & (b + np.clip(z/420, 0, .30) > (.50 if etat == 'apres' else .55)) & ~((np.abs(x - CENTRE[0]) < 780) & (np.abs(y - CENTRE[1]) < 560))
    i = np.flatnonzero(ok)[:n]; k = len(i); coni = r.uniform(0, 1, k) < .45 + np.clip(z[i]/260, 0, .5)
    nature.semis('foret', np.c_[x[i], y[i], z[i] - .4], np.c_[np.zeros((k, 2)), r.uniform(0, 6.28, k)], r.uniform(.6, 1.25, k), c, np.where(coni, r.integers(0, 4, k), r.integers(4, 7, k)))
    return k

EOL = []
def eolienne(x, y, z, H=105., m=None):
    m = m or uni('eol', '#e9ebea', .35)
    tour([(2.1, 0), (1.9, H*.3), (1.3, H)], m, 32, x=x, y=y, z=z); boite(x, y + 1.5, z + H - 1.2, 3.4, 9, 3.6, m, .9); s = sphere(x, y - 4.2, z + H + .5, 1.7, m, 24, (1, 1.5, 1))
    EOL.append((x, y - 4.6, z + H + .5)); return s
def cretes(liste):
    for x, y, H in liste: eolienne(x, y, float(nature.alt(x, y)[0]) - 3, H)
