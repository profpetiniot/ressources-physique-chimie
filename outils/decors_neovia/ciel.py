# © 2026 Claude PETINIOT – Tous droits réservés
# Ciel de la vallée de Néovia : atmosphère (diffusion de Rayleigh et de Mie) et nuages volumiques, calculés rayon par rayon.
# Aucune photo : tout est obtenu par le calcul. « brume » = 0 (air pur) à 1 (air pollué).
import math, numpy as np
from numba import njit, prange

RT, RA = 6360e3, 6420e3
SOLEIL_EL = 5.5      # hauteur du Soleil (degrés) : la même dans toutes les scènes

@njit(cache=True, fastmath=True)
def h3(i, j, k):
    n = (i*374761393 + j*668265263 + k*2147483647*3 + 1013904223) & 0xffffffff
    n = ((n ^ (n >> 13))*1274126177) & 0xffffffff
    n = ((n ^ (n >> 16))*2246822519) & 0xffffffff
    return ((n ^ (n >> 13)) & 0xffffff)/16777215.0

@njit(cache=True, fastmath=True)
def bruit(x, y, z):
    i, j, k = math.floor(x), math.floor(y), math.floor(z)
    u, v, w = x - i, y - j, z - k
    u = u*u*u*(u*(u*6 - 15) + 10); v = v*v*v*(v*(v*6 - 15) + 10); w = w*w*w*(w*(w*6 - 15) + 10)
    i, j, k = int(i), int(j), int(k)
    a = h3(i, j, k)*(1-u) + h3(i+1, j, k)*u; b = h3(i, j+1, k)*(1-u) + h3(i+1, j+1, k)*u
    c = h3(i, j, k+1)*(1-u) + h3(i+1, j, k+1)*u; d = h3(i, j+1, k+1)*(1-u) + h3(i+1, j+1, k+1)*u
    return (a*(1-v) + b*v)*(1-w) + (c*(1-v) + d*v)*w

@njit(cache=True, fastmath=True)
def fbm(x, y, z, n):
    s, a, t = 0.0, 0.5, 0.0
    for q in range(n):
        s += a*bruit(x, y, z); t += a
        x, y, z = 1.62*x - 1.18*y + 7.3, 1.18*x + 1.62*y + 3.1, z*2.02 + 5.7
        a *= 0.5
    return s/t

@njit(cache=True, fastmath=True)
def worley(x, y, z):
    i, j, k = int(math.floor(x)), int(math.floor(y)), int(math.floor(z))
    m = 9.0
    for a in range(-1, 2):
        for b in range(-1, 2):
            for c in range(-1, 2):
                p, q, r = i+a, j+b, k+c
                dx = p + h3(p, q, r) - x; dy = q + h3(p+91, q, r) - y; dz = r + h3(p, q+57, r) - z
                d = dx*dx + dy*dy + dz*dz
                if d < m: m = d
    return math.sqrt(m)

BR = np.array([5.8e-6, 13.5e-6, 33.1e-6]); BO = np.array([0.65e-6, 1.88e-6, 0.085e-6])

@njit(cache=True, fastmath=True)
def prof_soleil(x, y, z, sx, sy, sz):
    """épaisseurs optiques (Rayleigh, aérosols) vers le Soleil"""
    b = x*sx + y*sy + z*sz; c = x*x + y*y + z*z - RA*RA
    t = -b + math.sqrt(max(0.0, b*b - c)); n = 8; dt = t/n; hr = hm = 0.0
    for i in range(n):
        q = (i + 0.5)*dt; px, py, pz = x + sx*q, y + sy*q, z + sz*q
        h = max(0.0, math.sqrt(px*px + py*py + pz*pz) - RT)
        hr += math.exp(-h/8000.0)*dt; hm += math.exp(-h/1200.0)*dt
    return hr, hm

@njit(cache=True, fastmath=True)
def atmosphere(dx, dy, dz, sx, sy, sz, bm, BRr, BRg, BRb, out):
    dz = max(dz, 0.0015)
    oz = RT + 300.0
    b = oz*dz; c = oz*oz - RA*RA
    tm = -b + math.sqrt(b*b - c)
    n = 28; mu = dx*sx + dy*sy + dz*sz
    pr = 3/(16*math.pi)*(1 + mu*mu); g = 0.78
    pm = 3/(8*math.pi)*((1-g*g)*(1+mu*mu))/((2+g*g)*(1+g*g-2*g*mu)**1.5)
    or_, om = 0.0, 0.0
    B = (BRr, BRg, BRb); O = (0.65e-6, 1.88e-6, 0.085e-6)
    for q in range(3): out[q] = 0.0
    t0 = 0.0
    for i in range(n):
        t1 = tm*((i+1)/n)**2.2; dt = t1 - t0; t = (t0 + t1)/2; t0 = t1
        x, y, z = dx*t, dy*t, oz + dz*t
        h = max(0.0, math.sqrt(x*x + y*y + z*z) - RT)
        er = math.exp(-h/8000.0)*dt; em = math.exp(-h/1200.0)*dt
        or_ += er; om += em
        sr, sm = prof_soleil(x, y, z, sx, sy, sz)
        for q in range(3):
            tau = B[q]*(or_ + sr) + bm*1.1*(om + sm) + O[q]*(or_ + sr)
            a = math.exp(-tau)
            # diffusion multiple approchée : lumière du ciel renvoyée par l'air lui-même
            ms = 0.055*math.exp(-0.35*tau)
            out[q] += (B[q]*er*(pr*a + ms) + bm*em*(pm*a + ms))*22.0

@njit(cache=True, fastmath=True)
def densite(x, y, z, bas, haut, couv, ech):
    """nuage : grandes masses (fbm) creusées de volutes (worley)"""
    h = (z - bas)/(haut - bas)
    if h <= 0 or h >= 1: return 0.0
    prof = min(1.0, h*5.0)*min(1.0, (1-h)*1.6)
    g = fbm(x/ech, y/ech, z/ech*1.3, 5)
    lg = fbm(x/(ech*5.5) + 11.3, y/(ech*5.5) + 4.2, 0.5, 3)
    s = g*0.62 + lg*0.38
    d = (s - (1 - couv)*0.72 - 0.10)*prof*6.0 - (1-prof)*0.35
    if d <= 0: return 0.0
    w = 1 - worley(x/(ech*.23), y/(ech*.23), z/(ech*.23))
    w2 = 1 - worley(x/(ech*.09) + 3, y/(ech*.09), z/(ech*.09))
    d -= (1 - (w*0.65 + w2*0.35))*0.55*(1 - min(1.0, d))
    return max(0.0, min(1.0, d))

@njit(cache=True, fastmath=True)
def hg(mu, g): return (1-g*g)/(4*math.pi*(1+g*g-2*g*mu)**1.5)

@njit(cache=True, parallel=True, fastmath=True)
def _ciel(dirs, s, bm, couv, ech, bas, haut, sig, nuages, graine):
    H, W = dirs.shape[:2]; img = np.zeros((H, W, 3), np.float32); alp = np.zeros((H, W), np.float32)
    # couleur du Soleil et du ciel au niveau des nuages
    hr, hm = prof_soleil(0.0, 0.0, RT + bas, s[0], s[1], s[2])
    solc = np.empty(3)
    B = (5.8e-6, 13.5e-6, 33.1e-6); O = (0.65e-6, 1.88e-6, 0.085e-6)
    for q in range(3): solc[q] = 22.0*math.exp(-(B[q] + O[q])*hr*0.62 - bm*0.55*hm)
    amb = np.zeros(3); zen = np.zeros(3)
    atmosphere(0.0, 0.05, 0.99, s[0], s[1], s[2], bm, B[0], B[1], B[2], zen)
    atmosphere(-s[0]*.9, -s[1]*.9, 0.35, s[0], s[1], s[2], bm, B[0], B[1], B[2], amb)
    for q in range(3): amb[q] = (zen[q] + amb[q])*0.5*math.pi*0.9
    for j in prange(H):
        c = np.zeros(3)
        for i in range(W):
            dx, dy, dz = dirs[j, i, 0], dirs[j, i, 1], dirs[j, i, 2]
            atmosphere(dx, dy, dz, s[0], s[1], s[2], bm, B[0], B[1], B[2], c)
            mu = dx*s[0] + dy*s[1] + dz*s[2]
            for q in range(3): img[j, i, q] = c[q]
            if not nuages or dz < 0.012: continue
            # couche courbée par la rotondité de la Terre
            t0 = -RT*dz + math.sqrt((RT*dz)**2 + 2*RT*bas + bas*bas)
            t1 = -RT*dz + math.sqrt((RT*dz)**2 + 2*RT*haut + haut*haut)
            n = 46; dt = (t1 - t0)/n; dt = min(dt, 190.0)
            T = 1.0; L0 = L1 = L2 = 0.0; tmoy = 0.0; wt = 0.0
            t = t0 + dt*h3(i, j, graine)
            ph = 0.72*hg(mu, 0.72) + 0.28*hg(mu, -0.12)
            k = 0
            while t < t1 and k < 130 and T > 0.02:
                k += 1
                x, y = dx*t, dy*t; z = dz*t + (x*x + y*y)/(2*RT)
                d = densite(x + graine*977.0, y + graine*311.0, z, bas, haut, couv, ech)
                if d > 0:
                    # lumière du Soleil à travers le nuage
                    od = 0.0; ls = 60.0
                    for q in range(5):
                        ls *= 1.55
                        od += densite(x + s[0]*ls + graine*977.0, y + s[1]*ls + graine*311.0, z + s[2]*ls + ls*0.10, bas, haut, couv, ech)*ls*0.62
                    od *= sig
                    e = 0.0; a_, b_, c_ = 1.0, 1.0, 1.0
                    for q in range(4):     # diffusions successives dans le nuage
                        e += a_*math.exp(-od*b_)*(ph*c_ + (1-c_)*0.08)
                        a_ *= 0.55; b_ *= 0.28; c_ *= 0.5
                    hh = (z - bas)/(haut - bas)
                    f = 1 - math.exp(-d*sig*dt)
                    am = (0.30 + 0.70*hh)*0.085
                    L0 += T*f*(solc[0]*e + amb[0]*am); L1 += T*f*(solc[1]*e + amb[1]*am); L2 += T*f*(solc[2]*e + amb[2]*am)
                    tmoy += t*T*f; wt += T*f
                    T *= 1 - f
                t += dt if d > 0 else dt*1.6
            if wt > 0:
                dist = tmoy/wt
                a = 1 - T
                pa = math.exp(-dist*(0.000022 + bm*0.55))   # le nuage se fond dans l'air avec la distance
                img[j, i, 0] = c[0]*(1 - a*pa) + L0*pa; img[j, i, 1] = c[1]*(1 - a*pa) + L1*pa; img[j, i, 2] = c[2]*(1 - a*pa) + L2*pa
                alp[j, i] = a*pa
    return img, alp

def soleil(az, el=SOLEIL_EL):
    a, e = math.radians(az), math.radians(el)
    return np.array([math.sin(a)*math.cos(e), math.cos(a)*math.cos(e), math.sin(e)])

ETATS = {   # aérosols, couverture nuageuse
    'avant': dict(bm=70e-6, couv=0.56),
    'apres': dict(bm=15e-6, couv=0.43),
}

def ciel_dirs(dirs, etat, az, nuages=True, graine=3):
    e = ETATS[etat]
    img, a = _ciel(np.ascontiguousarray(dirs, np.float64), soleil(az), e['bm'], e['couv'], 1500.0, 1700.0, 2750.0, 0.0085, nuages, graine)
    return img, a

def dirs_camera(w, h, focale, tangage, lacet=0.0, capteur=36.0, decal=(0, 0)):
    """directions des pixels d'une caméra (x à droite, y devant, z en haut) ; mêmes conventions que Blender"""
    x = ((np.arange(w) + .5)/w - .5 + decal[0])*capteur/focale
    y = -((np.arange(h) + .5) - h/2)/w*capteur/focale + decal[1]*capteur/focale
    X, Y = np.meshgrid(x, y); d = np.stack([X, np.ones_like(X), Y], -1)
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    t, l = math.radians(tangage), math.radians(lacet)
    Rx = np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]])
    Rz = np.array([[math.cos(l), math.sin(l), 0], [-math.sin(l), math.cos(l), 0], [0, 0, 1]])   # lacet > 0 : vers la droite
    return d @ (Rz @ Rx).T

def panorama(etat, az, w=2048, graine=3):
    """tout le ciel (projection équirectangulaire de Blender) pour l'éclairage et les reflets"""
    h = w//2
    ph = (np.arange(w) + .5)/w*2*math.pi - math.pi; th = math.pi/2 - (np.arange(h) + .5)/h*math.pi
    P, T = np.meshgrid(ph, th)
    # Blender : le centre de l'image regarde vers +X ; l'abscisse croît vers la droite quand on tourne vers -Y
    d = np.stack([np.cos(T)*np.cos(P), -np.cos(T)*np.sin(P), np.sin(T)], -1)
    haut = d[:h//2 + 2]
    im, _ = ciel_dirs(haut, etat, az, graine=graine)
    sol = np.array([0.10, 0.095, 0.075], np.float32)*im[h//2-6:h//2].mean((0, 1))
    out = np.empty((h, w, 3), np.float32); out[:] = sol; out[:h//2] = im[:h//2]
    return out
