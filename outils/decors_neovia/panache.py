# © 2026 Claude PETINIOT – Tous droits réservés
# Panache de la cheminée : volume de vapeur et de fumées calculé rayon par rayon, éclairé par le même Soleil que les scènes.
import math, numpy as np
from numba import njit, prange
import ciel
from ciel import fbm, worley, hg

T_ = np.linspace(0, 1, 400)**1.6
AX, AZ_, AR = -400*T_**1.22, 112*(1 - np.exp(-3.6*T_)) - 1.0, 4.3 + 58*T_**.80      # axe du panache (m) et rayon : il monte, puis le vent le couche
AS = np.concatenate([[0], np.cumsum(np.hypot(np.diff(AX), np.diff(AZ_)))])
@njit(cache=True, fastmath=True)
def dens(x, y, z, d, R, s):
    """d : distance à l'axe dans le plan de l'image ; R : rayon du panache ; s : chemin parcouru depuis la bouche"""
    r = math.sqrt(d*d + y*y)/R
    if r > 1.5: return 0.
    # volutes : leur taille suit l'élargissement du panache
    q = 1/(4.6 + .15*s); u = math.log(4.6 + .15*s)/.15 + .25*d*q; m = d*q; n = y*q
    w = 1 - worley(u*.75, m*.75, n*.75); w2 = 1 - worley(u*1.9, m*1.9 + 5, n*1.9); w3 = 1 - worley(u*4.6, m*4.6 + 5, n*4.6); f = fbm(u*1.1 + 9, m*1.1, n*1.1, 5)
    v = 1.10 - r*1.12 + (w - .5)*1.15 + (w2 - .5)*.60 + (w3 - .5)*.30 + (f - .5)*.7
    if v < .36: return 0.
    return min(1., (v - .36)*3.2)*(.25 + 34./(s + 34.))
@njit(cache=True, parallel=True, fastmath=True)
def _rend(W, H, x0, x1, z0, z1, prof, s, c, amb, AX, AZ_, AR, AS):
    o = np.zeros((H, W, 4), np.float32)
    for j in prange(H):
        for i in range(W):
            x = x0 + (x1-x0)*(i+.5)/W; z = z1 - (z1-z0)*(j+.5)/H; m = 0; bd = 1e9
            for k in range(len(AX)):
                g_ = (x-AX[k])**2 + (z-AZ_[k])**2
                if g_ < bd: bd = g_; m = k
            D = math.sqrt(bd); R = AR[m]; S = AS[m]
            if D > 1.5*R or (m == 0 and z < AZ_[0]): continue
            kk = min(max(m, 1), len(AX)-2); tx, tz = AX[kk+1]-AX[kk-1], AZ_[kk+1]-AZ_[kk-1]
            if (x-AX[m])*tz - (z-AZ_[m])*tx < 0: D = -D
            S += ((x-AX[m])*tx + (z-AZ_[m])*tz)/(math.hypot(tx, tz)+1e-9)
            prof = 1.5*R; n = 84; dt = 2*prof/n; T = 1.; L0 = L1 = L2 = 0.; mu = s[1]; ph = .68*hg(mu, .6) + .32*hg(mu, -.1)
            for k in range(n):
                y = -prof + dt*(k + ciel.h3(i, j, 3)); d = dens(x, y, z, D, R, S)
                if d <= 0: continue
                od = 0.; l = 2.2
                for q in range(6): l *= 1.55; od += dens(x + s[0]*l, y + s[1]*l, z + s[2]*l + .15*l, D + .1*l, R, S)*l*.6
                od *= .34; e = 0.; a, b, g = 1., 1., 1.
                for q in range(4): e += a*math.exp(-od*b)*(ph*g + (1-g)*.05); a *= .58; b *= .30; g *= .5
                f = 1 - math.exp(-d*.075*dt); am = .040 + .02*min(1., max(0., z/90)); L0 += T*f*(c[0]*e + amb[0]*am); L1 += T*f*(c[1]*e + amb[1]*am); L2 += T*f*(c[2]*e + amb[2]*am); T *= 1 - f
                if T < .02: break
            o[j, i, 0] = L0; o[j, i, 1] = L1; o[j, i, 2] = L2; o[j, i, 3] = 1 - T
    return o
def panache(W, H, x0, x1, z0, z1, etat='avant', az=-24):
    s = ciel.soleil(az); e = ciel.ETATS[etat]; hr, hm = ciel.prof_soleil(0., 0., ciel.RT + 150., *s); B = np.array([6.45e-6, 15.4e-6, 33.2e-6]); c = 22*np.exp(-B*hr*.8 - e['bm']*.62*hm)
    amb = ciel.ciel_dirs(np.array([[[.3, -.5, .8], [-.5, .3, .8], [.5, .5, .7]]]), etat, az, nuages=False)[0].mean((0, 1))*math.pi
    return _rend(W, H, x0, x1, z0, z1, 75., s, c*1.0, amb.astype(np.float64), AX, AZ_, AR, AS)
def flux(W, H, x0, x1, z0, z1):
    """direction du mouvement en chaque point (vecteur unitaire, y vers le bas) et vitesse"""
    o = np.zeros((H, W, 2), np.float32)
    for j in range(H):
        for i in range(W):
            x = x0 + (x1-x0)*(i+.5)/W; z = z1 - (z1-z0)*(j+.5)/H; k = min(len(AX)-2, int(np.argmin((AX-x)**2 + (AZ_-z)**2))); dx, dz = AX[k+1]-AX[k], AZ_[k+1]-AZ_[k]; n = math.hypot(dx, dz); o[j, i] = dx/n, -dz/n
    return o
