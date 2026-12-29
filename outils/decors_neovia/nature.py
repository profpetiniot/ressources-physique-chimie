# © 2026 Claude PETINIOT – Tous droits réservés
# La nature de la vallée : relief érodé, arbres, herbes, pierres, eau. Tout est construit par le calcul.
import math, random, os
import numpy as np
from numba import njit
from scipy import ndimage as nd
from base import *

PAS, N = 14.0, 1300      # maille du relief : 1300 × 1300 points tous les 14 m (18 km de côté)
X0, Y0 = -PAS*N/2, -3000.0

@njit(cache=True, fastmath=True)
def _fb(H, W, e, ox, oy, n, crete):
    o = np.zeros((H, W), np.float32)
    for j in range(H):
        for i in range(W):
            x, y, a, s, p = i*e + ox, j*e + oy, .5, 0., 1.
            for q in range(n):
                b = ciel.bruit(x, y, q*3.7)
                if crete: b = 1 - abs(2*b - 1); b = b*b*p; p = min(1., b*1.6)
                s += a*b; a *= .5; x, y = 1.62*x - 1.18*y + 3.1, 1.18*x + 1.62*y + 7.7
            o[j, i] = s
    return o

@njit(cache=True, fastmath=True)
def _erosion(h, gouttes, graine):
    """érosion par des gouttes d'eau : creuse ravins et vallons"""
    np.random.seed(graine); H, W = h.shape
    for g in range(gouttes):
        x, y = np.random.random()*(W-3) + 1, np.random.random()*(H-3) + 1; dx = dy = 0.; v = 1.; eau = 1.; sed = 0.
        for k in range(48):
            i, j = int(x), int(y); u, w = x - i, y - j
            a, b, c, d = h[j, i], h[j, i+1], h[j+1, i], h[j+1, i+1]
            gx = (b-a)*(1-w) + (d-c)*w; gy = (c-a)*(1-u) + (d-b)*u; z = a*(1-u)*(1-w) + b*u*(1-w) + c*(1-u)*w + d*u*w
            dx = dx*.12 - gx*.88; dy = dy*.12 - gy*.88; l = math.sqrt(dx*dx + dy*dy)
            if l < 1e-6: break
            dx /= l; dy /= l; x += dx; y += dy
            if x < 1 or y < 1 or x >= W-2 or y >= H-2: break
            i2, j2 = int(x), int(y); u2, w2 = x - i2, y - j2
            z2 = h[j2, i2]*(1-u2)*(1-w2) + h[j2, i2+1]*u2*(1-w2) + h[j2+1, i2]*(1-u2)*w2 + h[j2+1, i2+1]*u2*w2
            dz = z2 - z; cap = max(-dz, .15)*v*eau*3.2
            if sed > cap or dz > 0:
                dep = min(dz, sed) if dz > 0 else (sed - cap)*.3
                sed -= dep; q = 1.
            else: dep = -min((cap - sed)*.3, -dz); sed -= dep
            h[j, i] += dep*(1-u)*(1-w); h[j, i+1] += dep*u*(1-w); h[j+1, i] += dep*(1-u)*w; h[j+1, i+1] += dep*u*w
            v = math.sqrt(max(.01, v*v - dz*.12)); eau *= .985
    return h

def relief():
    """hauteurs (m) de la vallée : fond plat, lac, collines boisées, montagnes au loin"""
    f = os.path.join(SORTIE, 'relief.npy')
    if os.path.exists(f): return np.load(f)
    M = _fb(N, N, 1/230, 3.3, 1.7, 8, True); C = _fb(N, N, 1/95, 9.1, 4.4, 7, False); g = _fb(N, N, 1/26, 1.1, 8.4, 5, False)
    yy, xx = np.mgrid[0:N, 0:N]; X = X0 + xx*PAS; Y = Y0 + yy*PAS
    axe = 260*np.sin(Y/2600.) ; larg = 1050 + 420*np.clip((Y - 1500)/2500, 0, 1)
    d = np.clip((np.abs(X - axe) - larg)/2600, 0, 3)                       # éloignement du fond de vallée
    loin = np.clip((Y - 6200)/4200, 0, 1.6)
    m = np.maximum(d, loin*1.05)
    s = lambda t: t*t*(3 - 2*t)
    h = s(np.clip(m, 0, 1))*(210 + 260*C) + np.clip(m - .35, 0, 2)**1.15*1500*M + s(np.clip(m*2, 0, 1))*(C - .5)*160 + (g - .5)*10
    h = _erosion(h.astype(np.float64), 420000, 5)
    h = nd.gaussian_filter(h, .7)
    # le lac, au pied de la ville
    ond = (C - .5)*1.5 + (nd.zoom(g[::10, ::10], 10, order=1)[:N, :N] - .5)*.25
    lac = np.clip(1 - (((X - 100)/900)**2 + ((Y - 1500)/760)**2) + ond, 0, 1)
    h = h*(1 - s(np.clip(lac*2.2, 0, 1))) - 14*s(np.clip(lac*2.0, 0, 1))
    np.save(f, h.astype(np.float32)); return h.astype(np.float32)
_R = None
def alt(x, y):
    global _R
    if _R is None: _R = relief()
    return nd.map_coordinates(_R, [(np.atleast_1d(y) - Y0)/PAS, (np.atleast_1d(x) - X0)/PAS], order=1, mode='nearest')

def m_relief(etat):
    vert = etat == 'apres'
    def f(t):
        p = t.co('Object'); z = t.sep(p)[2]; nz = t.sep(t.geo('Normal'))[2]
        n1 = t.bruit(.0045, 6, .6, p); n2 = t.bruit(.05, 4, .6, p); n3 = t.bruit(.0012, 3, .5, p)
        foret = t.mix(n2, '#0d1a10', '#23381c') if vert else t.mix(n2, '#1b1a10', '#3a3220')
        pre = t.mix(n2, '#4a6a26', '#7b8c3c') if vert else t.mix(n2, '#8a7346', '#a88f5e')
        parc = t.voro(.0065, p, quoi='Color'); parc = t.sep(parc)[0]                   # parcelles cultivées
        pre = t.mix(t.ma('MULTIPLY', parc, .55), pre, '#a0934a' if vert else '#b59e70')
        roche = t.mix(t.bruit(.02, 8, .65, p), '#3c3a38', '#807a72')
        fq = t.plage(t.ma('ADD', n1, t.ma('MULTIPLY', t.plage(z, 10, 120), .28)), .50, .60)
        c = t.mix(fq, pre, foret)
        c = t.mix(t.plage(t.ma('ADD', nz, t.ma('MULTIPLY', n2, .12)), .80, .70), c, roche)
        c = t.mix(t.plage(t.ma('ADD', z, t.ma('MULTIPLY', n1, 500)), 900, 1100), c, roche)
        c = t.mix(t.ma('MULTIPLY', t.plage(t.ma('ADD', z, t.ma('MULTIPLY', n1, 500)), 1230, 1330), t.plage(nz, .55, .75)), c, '#e8ecf2')
        dur = t.ma('MAXIMUM', t.ma('MULTIPLY', t.plage(fq, .80, 1.0), .45), t.ma('MAXIMUM', t.plage(t.ma('ADD', nz, t.ma('MULTIPLY', n2, .12)), .84, .72), t.plage(z, 350, 600)))
        haie = t.plage(t.voro(.0065, p, 'DISTANCE_TO_EDGE'), .028, .014); haie = t.ma('MULTIPLY', haie, t.ma('MULTIPLY', t.plage(n2, .50, .58), t.plage(z, 90, 40)))      # haies entre les parcelles
        c = t.mix(haie, c, foret)
        nr = t.relief(t.ma('MULTIPLY', t.ma('ADD', t.voro(.09, p), t.ma('MULTIPLY', n2, .5)), t.ma('ADD', t.ma('MULTIPLY', dur, .94), t.ma('ADD', .06, t.ma('MULTIPLY', haie, .25)))), 1.0, 7.0)
        return t.fin(t.pbr(c, .95, 0, nr, spec=.1))
    return mat('relief-' + etat, f)

def m_eau(etat):
    def f(t):
        p = t.co('Object')
        n = t.relief(t.ma('ADD', t.bruit(.35, 4, .55, t.ech(p, (1, 3, 1))), t.ma('MULTIPLY', t.bruit(.05, 3, .5, p), 1.4)), .10, .6)
        return t.fin(t.pbr('#0a1a1c' if etat == 'apres' else '#2a2416', .06, 0, n, spec=.5, IOR=1.33), eau=1.0)
    return mat('eau-' + etat, f)

def vallee(etat, niveau=0., mi=0, mx=N, pas=1):
    h = relief()[mi:mx:pas, ::pas]; H, W = h.shape
    yy, xx = np.mgrid[0:H, 0:W]
    vs = np.c_[(X0 + xx*PAS*pas).ravel(), (Y0 + (yy*pas + mi)*PAS).ravel(), h.ravel()]
    a = (np.arange(H-1)[:, None]*W + np.arange(W-1)[None]).ravel(); fs = np.c_[a, a+1, a+W+1, a+W]
    o = maille('vallee', vs, fs, m_relief(etat), True); o.visible_shadow = False      # le Soleil passe juste au-dessus des crêtes
    eau = boite(100, 1500, -9.0 - (.0 if etat == 'apres' else 3.0), 2400, 2200, .5, m_eau(etat), 0)
    return o

# ───────────── arbres ─────────────
def m_ecorce(pin=True):
    def f(t):
        v = t.ech(t.co(), (1, 1, .22)); n = t.voro(14 if pin else 24, v, 'DISTANCE_TO_EDGE'); b = t.bruit(9, 6, .6, v)
        c = t.mix(t.plage(n, 0, .12), '#1d140e', t.mix(b, '#6b432c', '#9a6b48') if pin else t.mix(b, '#3f372e', '#6f6456'))
        return t.fin(t.pbr(c, .9, 0, t.relief(t.ma('ADD', t.plage(n, 0, .15), b), .9, .03), spec=.2))
    return mat('ecorce' + str(pin), f)
def m_feuille(nom, c1, c2, trans=.45, veg=1.0):
    def f(t):
        r = t.alea(); g = t.attr('teinte'); c = t.mix(t.ma('FRACT', t.ma('ADD', g, t.ma('MULTIPLY', r, .35))), c1, c2)
        d = t.pbr(c, .5, 0, spec=.35); tr = t.n('ShaderNodeBsdfTranslucent'); t.rel(t.tsv(c, .485, 1.15, 1.7), tr.inputs[0])
        m = t.n('ShaderNodeMixShader'); m.inputs[0].default_value = trans; t.t.links.new(d, m.inputs[1]); t.t.links.new(tr.outputs[0], m.inputs[2])
        return t.fin(m.outputs[0], veg=veg)
    return mat(nom, f)

def cartes(P, D, U, L, W, plie=.25):
    """feuilles ou aiguilles : P origine, D direction, U côté, L longueur, W largeur (losanges de 4 points)"""
    n = len(P); D = D/np.linalg.norm(D, axis=1, keepdims=True); U = U - (U*D).sum(1, keepdims=True)*D; U /= np.linalg.norm(U, axis=1, keepdims=True) + 1e-9
    Z = np.cross(D, U); L = np.broadcast_to(L, (n,))[:, None]; W = np.broadcast_to(W, (n,))[:, None]
    a = P; b = P + D*L*.45 + U*W/2 + Z*W*plie; c = P + D*L; d = P + D*L*.45 - U*W/2 + Z*W*plie
    vs = np.stack([a, b, c, d], 1).reshape(-1, 3); i = np.arange(n)[:, None]*4
    return vs, np.vstack([i + [0, 1, 2], i + [0, 2, 3]])
def teinter(o, val):
    a = o.data.attributes.new('teinte', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.asarray(val, np.float32))

def rameau_pin(g, mf, me, L=1.6, dens=1.0, larg=.0032, col=None):
    """rameau de conifère : axe, brindilles et aiguilles"""
    r = np.random.default_rng(g); P, D, U = [], [], []; axes = [([0, 0, 0], [L, 0, .10*L])]
    k = int(15*dens)
    for i in range(k):
        u = .12 + .86*i/k; s = 1 if i % 2 else -1; l = L*(.42*(1-u) + .10)*r.uniform(.8, 1.2); p = np.array([u*L, 0, .10*L*u*u]); q = p + np.array([l*.72, s*l*.72, l*r.uniform(-.12, .18)]); axes.append((p, q))
    for a, b in axes:
        a, b = np.array(a, float), np.array(b, float); d = b - a; l = np.linalg.norm(d); d /= l; m = int(l*330*dens)
        u = np.sort(r.uniform(.04, 1, m)); an = r.uniform(0, 2*math.pi, m); e1 = np.cross(d, [0, 0, 1]); e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1)
        w = np.cos(an)[:, None]*e1 + np.sin(an)[:, None]*e2
        P.append(a + d*l*u[:, None]); D.append(d*.75 + w*.8 + r.normal(0, .1, (m, 3))); U.append(np.cross(D[-1], w) + 1e-4)
    P, D, U = map(np.vstack, (P, D, U)); vs, fs = cartes(P, D, U, r.uniform(.05, .085, len(P)), larg*2.4)
    o = maille('rameau', vs, fs, mf, col=col); teinter(o, np.repeat(r.uniform(0, 1, len(P)), 4)); return o

def conifere(g, H=17., col=None, etat='apres', pin=False, dens=1.0, base=.12):
    """épicéa ou pin : tronc et couronnes de branches (un seul objet par arbre)"""
    r = np.random.default_rng(g); mf = m_feuille('aig-' + etat + str(pin), *(('#16301a', '#3a5a2a') if etat == 'apres' else ('#2b2f1a', '#5e5530')), trans=.25)
    VS, FS, TE = [], [], []; nv = 0
    zs = np.arange(H*(.52 if pin else base), H*.985, .34 if not pin else .42)
    for z in zs:
        u = (z - zs[0])/(H - zs[0]); R = H*(.19 if not pin else .20)*((1-u)**.8*(.35 + .65*min(1, u*6 + .55)) if not pin else math.sin(math.pi*min(1, u*.82 + .18))**.8)*r.uniform(.8, 1.12) + .12
        nb = max(4, int((7 if not pin else 5)*dens))
        for i in range(nb):
            a = r.uniform(0, 2*math.pi); L = R*r.uniform(.75, 1.1); pente = r.uniform(-.30, -.05) if not pin else r.uniform(.0, .45)
            pente += .5*u
            # chaque branche : une nappe d'aiguilles le long d'un axe et de ses brindilles
            m = int(90*dens*(.4 + L)); uu = r.uniform(.12, 1, m)**.8; cote = r.choice([-1, 1], m)*r.uniform(0, 1, m)*(1 - uu*.75)*L*.36
            px = uu*L; py = cote; pz = pente*px + .10*L*uu*uu - np.abs(cote)*.18 + r.normal(0, .035, m)
            ca, sa = math.cos(a), math.sin(a); P = np.c_[px*ca - py*sa, px*sa + py*ca, z + pz]
            dx, dy = np.ones(m)*.8, np.sign(cote)*.7; D = np.c_[dx*ca - dy*sa, dx*sa + dy*ca, r.normal(.05, .35, m)]
            v, f = cartes(P, D, r.normal(0, 1, (m, 3)), r.uniform(.16, .34, m)*(1 if not pin else 1.15), r.uniform(.035, .075, m)); VS.append(v); FS.append(f + nv); nv += len(v); TE.append(np.repeat(r.uniform(0, .7, m) + .3*uu, 4))
    nf = sum(map(len, FS))
    # tronc
    n = 10; t = np.linspace(0, 1, 14); a = np.arange(n)*2*math.pi/n; R0 = H*.0125 + .05
    pts = [np.c_[np.cos(a), np.sin(a), np.zeros(n)]*(R0*((1-q)**.85 + .02)*(1.35 if q == 0 else 1)) + [math.sin(q*3 + g)*.10*pin, math.cos(q*2 + g)*.10*pin, q*H] for q in t]
    vt = np.vstack(pts); q = np.array([(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(13) for i in range(n)])
    ft = np.vstack([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]); VS.append(vt); FS.append(ft + nv); TE.append(np.zeros(len(vt)))
    F = np.vstack(FS); o = maille('conifere', np.vstack(VS), F, [mf, m_ecorce(True)], col=col, idx=np.r_[np.zeros(nf), np.ones(len(ft))]); teinter(o, np.concatenate(TE)); return o

def feuillu(g, H=11., col=None, c=('#2c4a17', '#6f8a2e'), nom='feu', feuilles=26000, nu=False, taille=.13):
    """arbre feuillu : charpente qui se divise, puis feuilles au bout des rameaux"""
    r = np.random.default_rng(g); seg = []; bouts = []
    def pousse(p, d, L, R, k):
        q = p.copy(); dd = d.copy(); n = 4
        for i in range(n):
            dd = dd + r.normal(0, .10 + .03*k, 3) + [0, 0, .05]; dd /= np.linalg.norm(dd); s = q + dd*L/n; seg.append((q, s, R*(1 - .30*i/n), R*(1 - .30*(i+1)/n))); q = s
            if k >= 3: bouts.append((q.copy(), dd.copy()))
        if k == 5: return
        nb = 3 if k < 2 else int(r.integers(2, 4))
        for i in range(nb):
            a = 2*math.pi*(i + r.uniform(-.2, .2))/nb + k; e1 = np.cross(dd, [0.3, .2, 1.]); e1 /= np.linalg.norm(e1); e2 = np.cross(dd, e1); o = r.uniform(.45, .85)
            pousse(q, dd*math.cos(o) + (e1*math.cos(a) + e2*math.sin(a))*math.sin(o), L*r.uniform(.66, .82), R*.62, k+1)
    pousse(np.zeros(3), np.array([0, 0, 1.]), H*.27, H*.017, 0)
    VS, FS, nv = [], [], 0; n = 6; a = np.arange(n)*2*math.pi/n
    for p, q, r1, r2 in seg:
        d = q - p; e1 = np.cross(d, [.31, .17, .9]); e1 /= np.linalg.norm(e1); e2 = np.cross(d/np.linalg.norm(d), e1); w = np.cos(a)[:, None]*e1 + np.sin(a)[:, None]*e2
        VS += [p + w*r1, q + w*r2]; i = np.arange(n); j = (i+1) % n; FS += [np.c_[i, j, j+n] + nv, np.c_[i, j+n, i+n] + nv]; nv += 2*n
    nb = sum(map(len, FS)); TE = [np.zeros(nv)]
    if not nu:
        B = np.array([b[0] for b in bouts]); Dd = np.array([b[1] for b in bouts]); k = r.integers(0, len(B), feuilles)
        P = B[k] + r.normal(0, .19*H/11, (feuilles, 3)); D = Dd[k]*.4 + r.normal(0, .8, (feuilles, 3)) + [0, 0, -.25]
        v, f = cartes(P, D, r.normal(0, 1, (feuilles, 3)), r.uniform(.7, 1.2, feuilles)*taille, r.uniform(.7, 1.1, feuilles)*taille*.62); VS.append(v); FS.append(f + nv); TE.append(np.repeat(r.uniform(0, 1, feuilles), 4))
    F = np.vstack(FS); o = maille(nom, np.vstack(VS), F, [m_ecorce(False), m_feuille('fe-' + c[0], *c)], col=col, idx=np.r_[np.zeros(nb), np.ones(len(F)-nb)]); teinter(o, np.concatenate(TE)); return o

def touffes(col, c=('#3f5a1c', '#8a9a3e'), n=6, H=.12, brins=34, nom='herbe', larg=.0035, etal=.05, courbe=.6):
    """touffes d'herbe : brins courbés en 3 segments"""
    m = m_feuille(nom + c[0], *c, trans=.5)
    for g in range(n):
        r = np.random.default_rng(100 + g); VS, FS, TE, nv = [], [], [], 0
        for i in range(brins):
            p = np.r_[r.normal(0, etal, 2), 0]; a = r.uniform(0, 2*math.pi); h = H*r.uniform(.5, 1.25); cb = r.uniform(.1, 1)*courbe; d = np.array([math.cos(a), math.sin(a), 0]); u = np.array([-d[1], d[0], 0])
            q = []
            for s in (0, .4, .75, 1): b = p + d*cb*h*s*s + np.array([0, 0, h*s*(1 - .25*cb*s)]); w = larg*(1 - s**2*.96)*r.uniform(.8, 1.2); q += [b - u*w, b + u*w]
            VS.append(np.array(q)); FS.append(np.array([[0, 1, 3], [0, 3, 2], [2, 3, 5], [2, 5, 4], [4, 5, 7], [4, 7, 6]]) + nv); nv += 8; TE.append(np.full(8, r.uniform()))
        o = maille(nom, np.vstack(VS), np.vstack(FS), m, col=col); teinter(o, np.concatenate(TE))

def pierre(g, m, col=None, r0=1.0, aplat=.6):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=r0); r = random.Random(g); of = V((r.uniform(0, 99), r.uniform(0, 99), r.uniform(0, 99)))
    from mathutils import noise
    for v in bm.verts:
        p = v.co.normalized(); k = 1 + .38*noise.fractal(p*1.3 + of, 1., 2., 3) + .06*noise.fractal(p*6 + of, 1., 2., 3); v.co = p*r0*k; v.co.z *= aplat
    me = bpy.data.meshes.new('pierre'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.materials.append(m)
    return lien(bpy.data.objects.new('pierre', me), col)
