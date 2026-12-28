# © 2026 Claude PETINIOT – Tous droits réservés
# Matières et petits éléments réutilisés d'un site à l'autre.
import math, random
import numpy as np
from base import *
from scipy import ndimage as nd
from scipy.spatial import cKDTree

def lattes(nom, axe, pas, c1, c2, rough=.55, joint='#120c07', prof=.6, longueur=2.6):
    """lames de bois : teinte propre à chaque lame, fil du bois, joints creux. axe = direction de la largeur des lames"""
    def f(t):
        p = t.sep(t.co()); n = t.sep(t.n('ShaderNodeTexCoord').outputs['Normal'])
        larg = {'X': p[0], 'Y': p[1], 'Z': p[2], 'XY': t.ma('ADD', p[0], p[1])}[axe]; lon = {'X': p[1], 'Y': p[0], 'Z': p[0], 'XY': p[2]}[axe]
        q = t.ma('DIVIDE', larg, pas); k = t.ma('FLOOR', q); fr = t.ma('FRACT', q)
        wn = t.n('ShaderNodeTexWhiteNoise', noise_dimensions='2D'); l2 = t.ma('FLOOR', t.ma('DIVIDE', t.ma('ADD', lon, t.ma('MULTIPLY', k, 1.37)), longueur)); t.rel(t.comb(k, l2, 0), wn.inputs[0])
        g = t.comb(t.ma('MULTIPLY', larg, 1.0), t.ma('MULTIPLY', lon, .07), t.ma('MULTIPLY', k, 3.1)); gr = t.bruit(38, 7, .62, g, .6); gr2 = t.bruit(7, 3, .5, g, 1.5)
        c = t.mix(t.ma('ADD', t.ma('MULTIPLY', wn.outputs[0], .55), t.ma('MULTIPLY', gr, .45)), c1, c2); c = t.mix(t.plage(gr2, .45, .75, 0, .35), c, joint)
        bord = t.ma('MINIMUM', fr, t.ma('SUBTRACT', 1, fr)); j = t.plage(bord, .0, .045); bt = t.ma('FRACT', t.ma('DIVIDE', t.ma('ADD', lon, t.ma('MULTIPLY', k, 1.37)), longueur)); j = t.ma('MULTIPLY', j, t.plage(t.ma('MINIMUM', bt, t.ma('SUBTRACT', 1, bt)), 0, .0012))
        c = t.mix(j, joint, c)
        return t.fin(t.pbr(c, t.plage(gr, .3, .7, rough*.85, rough*1.2), 0, t.relief(t.ma('ADD', j, t.ma('MULTIPLY', gr, .12)), prof, .012), spec=.4))
    return mat(nom, f)
def bardage(nom='bardage', axe='XY'): return lattes(nom, 'XY' if axe == 'XY' else axe, .115, '#6e4526', '#b07c48', .55)
def terrasse(): return lattes('terrasse', 'Y', .14, '#5d4531', '#8f7355', .5, longueur=3.2)
def parquet(): return lattes('parquet', 'Y', .13, '#8a6238', '#bd935f', .28, '#3a2413', .15, 1.6)
def lames():
    def f(t):
        z = t.sep(t.co())[2]; w = t.ma('FRACT', t.ma('DIVIDE', z, .055)); return t.fin(t.pbr('#8d8f8f', .45, .5, t.relief(t.ma('SINE', t.ma('MULTIPLY', w, 3.14)), 1, .012)))
    return mat('lames', f)

def beton(nom='beton', c='#8f8b84', sale=False):
    def f(t):
        p = t.geo('Position') if not sale else t.co(); b = t.bruit(.8 if not sale else .06, 8, .62, p); fin_ = t.bruit(45, 5, .6, p); po = t.voro(38, p); pores = t.plage(po, .0, .16)
        col = t.mix(b, t.tsv(lin(c), v=.72), t.tsv(lin(c), v=1.18)); col = t.mix(t.ma('MULTIPLY', t.ma('SUBTRACT', 1, pores), .5), col, '#3a3733')
        if sale:
            z = t.sep(p); tr = t.bruit(.35, 6, .7, t.ech(p, (1, 1, .04))); col = t.mix(t.plage(tr, .45, .75, 0, .75), col, '#2e2a25')
        return t.fin(t.pbr(col, t.plage(b, .3, .7, .55, .85), 0, t.relief(t.ma('ADD', t.ma('MULTIPLY', pores, .6), t.ma('MULTIPLY', fin_, .5)), .35, .004), spec=.4))
    return mat(nom, f)
def ardoise():
    def f(t):
        p = t.co(); n = t.n('ShaderNodeTexBrick'); q = t.sep(p); t.rel(t.comb(t.ma('ADD', q[0], q[1]), q[2], 0), n.inputs['Vector']); n.inputs['Scale'].default_value = 1; n.inputs['Brick Width'].default_value = .62; n.inputs['Row Height'].default_value = .105; n.inputs['Mortar Size'].default_value = .004; n.inputs['Mortar Smooth'].default_value = .3
        n.inputs['Color1'].default_value = lin('#3a3d40'); n.inputs['Color2'].default_value = lin('#62625f'); n.inputs['Mortar'].default_value = lin('#121314'); b = t.bruit(14, 7, .65, t.ech(p, (1, 1, 2.5)))
        c = t.mix(.55, n.outputs[0], t.mix(b, '#26282b', '#7d7a74')); return t.fin(t.pbr(c, t.plage(b, .3, .7, .45, .8), 0, t.relief(t.ma('ADD', t.ma('MULTIPLY', n.outputs[1], -1.2), b), .8, .02)))
    return mat('ardoise', f)
def asphalte():
    """sol mouillé : l'eau brille dans les creux"""
    def f(t):
        p = t.geo('Position'); g = t.voro(110, p); b = t.bruit(.42, 5, .55, p); fl = t.plage(b, .47, .56, 1, 0, True)
        c = t.mix(t.plage(g, 0, .6), '#33342f', '#6a6861'); c = t.mix(fl, c, '#0b0c0c'); n = t.relief(t.ma('MULTIPLY', g, t.ma('SUBTRACT', 1, fl)), .7, .006)
        return t.fin(t.pbr(c, t.mix(fl, (.72,)*3 + (1,), (.03,)*3 + (1,)), 0, n, spec=.5))
    return mat('asphalte', f)
def dalles():
    def f(t):
        p = t.geo('Position'); n = t.n('ShaderNodeTexBrick'); t.rel(p, n.inputs['Vector']); n.offset = 0; n.inputs['Scale'].default_value = 1; n.inputs['Brick Width'].default_value = 1.2; n.inputs['Row Height'].default_value = 1.2; n.inputs['Mortar Size'].default_value = .006; n.inputs['Color1'].default_value = lin('#7d7972'); n.inputs['Color2'].default_value = lin('#8f8b83'); n.inputs['Mortar'].default_value = lin('#1c1b19')
        b = t.bruit(2.2, 7, .62, p); fl = t.plage(t.bruit(.6, 4, .5, p), .46, .58, 1, 0, True); c = t.mix(.5, n.outputs[0], t.mix(b, '#4f4c47', '#a19c92')); c = t.mix(t.ma('MULTIPLY', fl, .55), c, '#26241f')
        return t.fin(t.pbr(c, t.mix(fl, (.5,)*3 + (1,), (.09,)*3 + (1,)), 0, t.relief(t.ma('ADD', t.ma('MULTIPLY', n.outputs[1], -1), t.ma('MULTIPLY', t.bruit(60, 4, .6, p), .12)), .4, .006)))
    return mat('dalles', f)
def sol_herbe(etat, nom='pelouse'):
    ap = etat == 'apres'
    def f(t):
        p = t.geo('Position'); a, b = t.bruit(.25, 5, .6, p), t.bruit(9, 6, .65, p); c = t.mix(b, '#2c3f14', '#5f7430') if ap else t.mix(b, '#5b4826', '#a0875a'); c = t.mix(t.plage(a, .4, .65, 0, .7), c, '#4b5f22' if ap else '#8a7446')
        return t.fin(t.pbr(c, .95, 0, t.relief(b, .8, .05), spec=.15))
    return mat(nom + etat, f)
def roche():
    def f(t):
        b, g = t.bruit(6, 8, .65), t.bruit(60, 4, .6); return t.fin(t.pbr(t.mix(b, '#4a453d', '#a2988a'), .85, 0, t.relief(t.ma('ADD', b, t.ma('MULTIPLY', g, .4)), .6, .02), spec=.3))
    return mat('roche', f)
def eau_calme(nom, trouble=False, vaste=False):
    def f(t):
        p = t.geo('Position'); n = t.relief(t.ma('ADD', t.bruit(2.2 if not vaste else .9, 3, .5, t.ech(p, (1, 1.8, 1))), t.ma('MULTIPLY', t.bruit(9, 2, .5, p), .25)), .05 if not vaste else .06, .06 if not vaste else .22)
        if trouble: return t.fin(t.pbr('#4a4028', .12, 0, n, IOR=1.33), eau=1.0)
        return t.fin(t.pbr('#0d1a19', .02, 0, n, IOR=1.33), eau=1.0)
    return mat('eau calme ' + nom, f)
def rideau():
    def f(t):
        d = t.pbr('#e9e0d0', .95); tr = t.n('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = lin('#f3e8d6'); m = t.n('ShaderNodeMixShader'); m.inputs[0].default_value = .5; t.t.links.new(d, m.inputs[1]); t.t.links.new(tr.outputs[0], m.inputs[2]); return t.fin(m.outputs[0])
    return mat('rideau', f)
def voilage(xa, xb, y, z0, z1, m, plis=9, amp=.05, axe='X'):
    n = 160; u = np.linspace(0, 1, n); x = xa + (xb - xa)*u; d = y + amp*np.sin(u*plis*2*math.pi) + amp*.3*np.sin(u*plis*5.1 + 1); vs = np.vstack([np.c_[x, d, np.full(n, z0)], np.c_[x, y + (d - y)*.7, np.full(n, z1)]])
    if axe == 'Y': vs = vs[:, [1, 0, 2]]
    a = np.arange(n-1); return maille('voile', vs, np.c_[a, a+1, a+1+n, a+n], m, True)
def m_pv():
    def f(t):
        p = t.sep(t.co()); a = t.ma('FRACT', t.ma('DIVIDE', p[0], .16)); b = t.ma('FRACT', t.ma('DIVIDE', p[1], .16)); g = t.ma('MULTIPLY', t.plage(t.ma('MINIMUM', a, t.ma('SUBTRACT', 1, a)), .01, .03), t.plage(t.ma('MINIMUM', b, t.ma('SUBTRACT', 1, b)), .01, .03)); fi = t.ma('FRACT', t.ma('DIVIDE', p[0], .04)); g = t.ma('MULTIPLY', g, t.plage(t.ma('ABSOLUTE', t.ma('SUBTRACT', fi, .5)), .0, .03, .7, 1))
        return t.fin(t.pbr(t.mix(g, '#aab4bb', '#0c1730'), .08, 0, spec=.6))
    return mat('pv', f)
def panneau(x, y, z, l, p, incl, col=None):
    """panneau photovoltaïque incliné vers l'avant"""
    o = boite(0, 0, 0, l, p, .035, [m_pv(), uni('cadre pv', '#9da3a6', .3, .9)], 0, nom='pv', col=col); me = o.data
    for q in me.polygons: q.material_index = 0 if q.normal.z > .5 else 1
    o.location = (x, y, z); o.rotation_euler.x = math.radians(incl)
    k = maille('cadre', *cadre(l, p, .03, .045), uni('cadre pv', '#9da3a6', .3, .9), col=None); k.parent = o
    if col is not None:   # version fusionnée pour les semis
        bpy.data.objects.remove(k); me.transform(o.matrix_basis); o.matrix_basis = Matrix.Identity(4)
    return o
def cadre(l, p, e, h):
    a, b = l/2, p/2; V_ = [(-a, -b), (a, -b), (a, b), (-a, b)]; I = [(-a+e, -b+e), (a-e, -b+e), (a-e, b-e), (-a+e, b-e)]
    vs = [(*q, h) for q in V_] + [(*q, h) for q in I] + [(*q, 0) for q in V_]; fs = [(i, (i+1) % 4, (i+1) % 4 + 4, i+4) for i in range(4)] + [(i+8, (i+1) % 4 + 8, (i+1) % 4, i) for i in range(4)]; return vs, fs

# ── usine
def bac_acier(nom, c):
    def f(t):
        p = t.sep(t.co()); u = t.ma('ADD', p[0], p[1]); o = t.ma('SINE', t.ma('MULTIPLY', u, 4.2)); b = t.bruit(.05, 7, .65); tr = t.bruit(.28, 7, .72, t.ech(t.co(), (1, 1, .05))); jz = t.ma('FRACT', t.ma('DIVIDE', p[2], 9)); j = t.plage(t.ma('MINIMUM', jz, t.ma('SUBTRACT', 1, jz)), 0, .02)
        wn = t.n('ShaderNodeTexWhiteNoise', noise_dimensions='2D'); t.rel(t.comb(t.ma('FLOOR', t.ma('DIVIDE', u, 6)), t.ma('FLOOR', t.ma('DIVIDE', p[2], 9)), 0), wn.inputs[0])
        col = t.mix(t.ma('ADD', t.ma('MULTIPLY', b, .6), t.ma('MULTIPLY', wn.outputs[0], .4)), t.tsv(lin(c), v=.6), t.tsv(lin(c), v=1.15)); col = t.mix(t.plage(tr, .48, .74, 0, .8), col, '#4a2c1a'); col = t.mix(j, '#26211c', col)
        return t.fin(t.pbr(col, .55, .35, t.relief(o, .7, .15)))
    return mat(nom, f)
def vitres_usine():
    def f(t):
        p = t.sep(t.co()); wn = t.n('ShaderNodeTexWhiteNoise', noise_dimensions='3D'); t.rel(t.comb(t.ma('FLOOR', t.ma('DIVIDE', p[0], 1.8)), t.ma('FLOOR', t.ma('DIVIDE', p[2], 1.3)), t.alea()), wn.inputs[0]); a = t.ma('LESS_THAN', wn.outputs[0], .30); fr = t.ma('FRACT', t.ma('DIVIDE', p[0], 1.8)); g = t.plage(t.ma('MINIMUM', fr, t.ma('SUBTRACT', 1, fr)), .03, .06); s = t.ma('MULTIPLY', a, g)
        return t.fin(t.pbr(t.mix(g, '#2a2927', '#2f3a3c'), .15, 0, Emission_Color='#ffb765', Emission_Strength=t.ma('MULTIPLY', s, 7)), lum=s)
    return mat('vitres usine', f)
def rayures(H, propre):
    def f(t):
        z = t.sep(t.co())[2]; k = t.ma('FLOOR', t.ma('DIVIDE', t.ma('SUBTRACT', H, z), 13.5)); im = t.ma('LESS_THAN', t.ma('MODULO', k, 2), .5); peint = t.ma('GREATER_THAN', z, H - 13.5*7); b = t.bruit(.35, 8, .7, t.ech(t.co(), (1, 1, .06))); f_ = t.bruit(.9, 6, .6)
        c = t.mix(im, '#cfcac0', '#a32c1c'); c = t.mix(peint, '#8f8a80', c); c = t.mix(t.plage(b, .45, .78, 0, .55 if not propre else .3), c, '#3a2f27'); suie = t.plage(z, H - 16, H, 0, .8 if not propre else .4); c = t.mix(suie, c, '#1c1917')
        return t.fin(t.pbr(c, .8, 0, t.relief(f_, .3, .1)))
    return mat('rayures', f)
def pylone(x, y, z, h, m):
    L = lambda u: 5.2*(1 - u)**1.3 + .9; cs = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; nv = 9; q = lambda i, u: (x + cs[i % 4][0]*L(u), y + cs[i % 4][1]*L(u), z + u*h)
    for i in range(4):
        tube([q(i, u) for u in np.linspace(0, 1, 8)], .20, m, res=1)
        for k in range(nv): a, b = k/nv, (k+1)/nv; tube([q(i, a), q(i+1, b)], .10, m, res=1); tube([q(i+1, a), q(i, b)], .10, m, res=1)
    for zz, l in ((34, 10), (42, 8)):
        for s in (-1, 1): tube([(x, y, z + zz + 2), (x + s*l, y, z + zz), (x, y, z + zz)], .14, m, res=1)

# ── sol craquelé de la station climat
def craquelures(x0, x1, y0, y1, vert, pas0=.011):
    """plaques de vase séchée aux bords relevés ; en version « après », le sol devient une berge en pente douce"""
    # maille plus fine près de la caméra
    ny, nx = 1500, 1500; v = np.linspace(0, 1, ny); ys = y0 + (y1 - y0)*(v**1.9); 
    ys = np.linspace(y0, y1, 2200); xs = np.linspace(x0, x1, 1700); X, Y = np.meshgrid(xs, ys); r = np.random.default_rng(9)
    def cellules(d, graine):
        rr = np.random.default_rng(graine); nx_, ny_ = int((x1-x0+2)/d), int((y1-y0+2)/d); gx, gy = np.meshgrid(np.arange(nx_), np.arange(ny_)); P = np.c_[(x0 - 1 + (gx + rr.uniform(.05, .95, gx.shape))*d).ravel(), (y0 - 1 + (gy + rr.uniform(.05, .95, gx.shape))*d).ravel()]
        wx = X + .10*d*np.sin(Y*7/d*.35) + .05*d*np.sin(X*23/d*.3 + 2); wy = Y + .10*d*np.sin(X*8/d*.35 + 1)
        D, I = cKDTree(P).query(np.c_[wx.ravel(), wy.ravel()], k=2, workers=-1); a, b = P[I[:, 0]], P[I[:, 1]]; e = ((np.c_[wx.ravel(), wy.ravel()] - (a + b)/2)*(a - b)).sum(1)/np.linalg.norm(a - b, axis=1)
        return e.reshape(X.shape), I[:, 0].reshape(X.shape), P
    e1, i1, P1 = cellules(.62, 1); e2, i2, P2 = cellules(.21, 2); rr = np.random.default_rng(3); s = lambda t: np.clip(t, 0, 1)**2*(3 - 2*np.clip(t, 0, 1))
    g = nd.gaussian_filter(rr.normal(0, 1, X.shape), 9)*9; f = nd.gaussian_filter(rr.normal(0, 1, X.shape), 1.6)*1.6; G = nd.gaussian_filter(rr.normal(0, 1, X.shape), 90)*90
    tx, ty, tz = rr.normal(0, .035, (3, len(P1))); incl = (X - P1[i1, 0])*tx[i1] + (Y - P1[i1, 1])*ty[i1] + tz[i1]*.35
    larg = .017*(1 + .6*np.sin(X*3.1)*np.sin(Y*2.7)); H = s((e1 - larg)/.030)*.075 - .075 + .020*np.exp(-np.clip(e1 - larg, 0, 9)/.05)*(e1 > larg) + incl*(e1 > larg)
    fort = s((nd.gaussian_filter(rr.normal(0, 1, X.shape), 60)*60 + .4)*1.2); H += (s((e2 - .004)/.012) - 1)*.022*fort*(e1 > .03) + g*.0025 + f*.0011 + G*.010
    if vert:
        pente = .16 - .030*(Y - 5) + .10*np.sin(X*.55 + .6) - .05*np.abs(X - .5)**.7*0 + G*.03; H = pente + (H + .03)*.35; H = np.where((X + 1.8)**2/9 + (Y - 6.9)**2/3.5 < 1, np.maximum(H, .02 + g*.002), H)
    return H.astype(np.float32), X, Y
def vase(etat, loin=False):
    ap = etat == 'apres'
    def f(t):
        p = t.geo('Position'); b, c_ = t.bruit(1.1, 7, .62, p), t.bruit(26, 6, .65, p)
        c = t.mix(b, '#8d7552', '#cdb48a') if not ap else t.mix(b, '#4a3d26', '#7a6640'); c = t.mix(t.plage(c_, .35, .7, .0, .35), c, '#5f4c33')
        if not loin and not ap: c = t.mix(t.plage(t.sep(p)[2], -.075, -.035), '#2b2015', c)
        if loin: e = t.voro(.9, p, 'DISTANCE_TO_EDGE'); e2 = t.voro(.22, p, 'DISTANCE_TO_EDGE'); cr = t.ma('MULTIPLY', t.plage(e, .015, .05), t.plage(e2, .01, .03)); c = t.mix(cr, '#4a3a26', c); h = t.ma('ADD', cr, t.ma('MULTIPLY', c_, .2)); return t.fin(t.pbr(c, .95, 0, t.relief(h, 1, .07), spec=.2))
        return t.fin(t.pbr(c, .92 if not ap else .7, 0, t.relief(c_, .5, .008), spec=.25))
    return mat('vase' + etat + str(loin), f)
def fleurs(col):
    """fleurs des champs : tige et corolle"""
    import nature
    tige = nature.m_feuille('tige', '#48631f', '#6f8a35', .3)
    for g, (c1, c2, coe) in enumerate((('#f3eee0', '#ffffff', '#e8b93a'), ('#e9b62f', '#f6d766', '#a86a14'), ('#8a7fd0', '#b9aeea', '#e9d36a'))):
        r = np.random.default_rng(g); h = .26; VS, FS, nv, ix = [], [], 0, []; m = nature.m_feuille('petale%d' % g, c1, c2, .5)
        q = np.linspace(0, 1, 6); a = .03; ti = [np.c_[[-.0018, .0018, 0], [0, 0, .002], [0, 0, 0]] + [a*u*u, 0, h*u] for u in q]; VS.append(np.vstack(ti)); F = [(j*3 + i, j*3 + (i+1) % 3, (j+1)*3 + (i+1) % 3) for j in range(5) for i in range(3)] + [(j*3 + i, (j+1)*3 + (i+1) % 3, (j+1)*3 + i) for j in range(5) for i in range(3)]; FS.append(np.array(F)); ix += [0]*len(F); nv = 18
        n = 11; an = np.arange(n)*2*math.pi/n; D = np.c_[np.cos(an), np.sin(an), np.full(n, .28)]; v, f = nature.cartes(np.tile([a, 0, h], (n, 1)), D, np.c_[-np.sin(an), np.cos(an), 0*an], .021, .009, .1); VS.append(v); FS.append(f + nv); ix += [1]*len(f); nv += len(v)
        o = maille('fleur', np.vstack(VS), np.vstack(FS), [tige, m, uni('coeur%d' % g, coe, .8)], col=col, idx=ix); nature.teinter(o, r.uniform(0, 1, len(o.data.vertices)))
        s = sphere(0, 0, 0, .0058, uni('coeur%d' % g, coe, .8), 12, nom='tmp'); s.location = (a, 0, h + .002)
        bpy.context.view_layer.update(); me = s.data; me.transform(s.matrix_world); s.matrix_world = Matrix.Identity(4)
        bm = bmesh.new(); bm.from_mesh(o.data); n0 = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
        for i in range(n0, len(bm.faces)): bm.faces[i].material_index = 2
        bm.to_mesh(o.data); bm.free(); bpy.data.objects.remove(s)
