# © 2026 Claude PETINIOT – Tous droits réservés
# Petite voiture électrique imaginaire (aucune marque) : carrosserie lissée par sections, détails dessinés par projection.
import math
import numpy as np
from scipy.interpolate import PchipInterpolator as Pch
from PIL import Image, ImageDraw, ImageFont
from base import *

LG, LA = 3.96, 1.80; ZC = .56; RX, FX = -1.27, 1.29; RR = .345
K = 700      # pixels par mètre des dessins projetés
BELT = Pch([-2, -1.75, -1.2, 0, .9, 1.15, 2], [.98, 1.0, 1.0, .965, .945, .945, .945])
TOP = Pch([-1.99, -1.92, -1.74, -1.50, -1.0, -.35, .25, .62, 1.02, 1.35, 1.72, 1.99], [.80, .98, 1.22, 1.435, 1.505, 1.525, 1.475, 1.30, 1.005, .945, .86, .72])

def corps(m):
    nx, nv = 260, 90; q = np.linspace(-1, 1, nx); x = LG/2*np.sin(q*math.pi/2)*.9995
    V_ = np.array([0, .10, .16, .30, .45, .60, .66, .84, .90, 1.0]); v = np.linspace(0, 1, nv); G = []
    for a in x:
        p = 7.5 if a > 0 else 9; e = (1 - (abs(a)/(LG/2))**p)**(1/p); zt = float(TOP(a)); cab = np.clip((zt - 1.0)/.42, 0, 1); zb = .19 + .10*np.clip((abs(a) - 1.45)/.5, 0, 1)**2
        w = LA/2*(1 - .035*(a/2)**2 - (.05*np.clip(-a - .9, 0, 1) + .055*np.clip(a - 1.0, 0, 1))); be = min(float(BELT(a)), zt - .035); wr = w*(.90 - .245*cab)
        # hanches au-dessus des roues
        h = .028*(math.exp(-((a - RX)/.42)**2) + math.exp(-((a - FX)/.42)**2))
        y = [0, w*.86, w*.95, w*.985 + h*.4, w*.992 + h, w*.975 + h*.7, w*.95 + h*.2, wr + .02*cab, wr - .06, 0]; z = [zb, zb, zb + .05, .40, .62, be - .03, be + .012, zt - .055 - .02*cab, zt - .015, zt + .012]
        sy, sz = Pch(V_, y)(v), Pch(V_, z)(v); G.append(np.c_[np.full(nv, a), sy*e, ZC + (sz - ZC)*(.30 + .70*e)])
    P = np.array(G); mir = P[:, 1:-1][:, ::-1]*[1, -1, 1]; R = np.concatenate([P, mir], 1); n = R.shape[1]; vs = R.reshape(-1, 3); i = np.arange(nx-1)[:, None]*n; j = np.arange(n)[None]; j2 = (j+1) % n
    fs = [tuple(f) for f in np.stack([i+j, i+n+j, i+n+j2, i+j2], -1).reshape(-1, 4)] + [tuple(range(n)), tuple(range((nx-1)*n, nx*n))[::-1]]
    o = maille('carrosserie', vs, fs, [m, uni('passage', '#050505', .9)], True)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    for xx in (RX, FX):
        c = cyl(xx, -1.2, RR + .02, .405, 2.4, uni('passage', '#050505', .9), n=96, axe='Y'); bpy.context.view_layer.update()
        c.rotation_euler = (-math.pi/2, 0, 0)
        for s in (0,):
            md = o.modifiers.new('a', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = c; md.solver = 'EXACT'
            if hasattr(md, 'material_mode'): md.material_mode = 'TRANSFER'
        c.hide_render = True; c.hide_viewport = False; c['outil'] = 1
    return o

def dessins(plaque='NV-2050'):
    """R = verre et noir brillant, V = creux (joints), B = lumière ; un dessin de côté, un de face, un d'arrière"""
    ss = 2; px = lambda a, b, W, H: ((a + W/2)*K*ss/2, (H - b)*K*ss/2); W, H = 4.2, 1.6; f = K*ss/2
    def neuf(w): return [Image.new('L', (int(w*f), int(H*f)), 0) for _ in range(3)]
    cote = neuf(W); D = [ImageDraw.Draw(c) for c in cote]; P = lambda pts: [px(a, b, W, H) for a, b in pts]; e = int(.007*f)
    xs = np.linspace(-1.78, 1.12, 90); haut = [(a, 1.6) for a in xs[::-1]]; D[0].polygon(P([(a, float(BELT(a)) + .010) for a in xs] + haut), fill=255)
    D[0].polygon(P([(-1.0, .19), (.98, .19), (.93, .285), (-.93, .285)]), fill=255)     # bas de caisse noir
    for a in np.linspace(0, 1, 1): pass
    def arc(cx, r, w, k=0, v=255): x, y = px(cx, RR + .02, W, H); D[k].ellipse([x-r*f, y-r*f, x+r*f, y+r*f], outline=v, width=int(w*f))
    for c in (RX, FX): arc(c, .455, .055)
    for a, b in (((.80, .96), (.86, .30)), ((-.20, .97), (-.24, .30))): D[1].line(P([a, ((a[0]+b[0])/2 + .03, .62), b]), fill=255, width=e)
    D[1].line(P([(-1.02, .99), (-.99, .82), (-.82, .62), (-.72, .30)]), fill=255, width=e); D[1].line(P([(.86, .30), (-.72, .30)]), fill=255, width=e); D[1].line(P([(1.12, .945), (1.50, .90), (1.86, .80)]), fill=200, width=e)
    for a in (.02, -.86): D[1].rounded_rectangle([*px(a - .20, .845, W, H), *px(a, .815, W, H)], int(.014*f), outline=255, width=max(2, e//2))
    # trappe de recharge
    x, y = px(1.10, .76, W, H); r = .068*f; D[1].ellipse([x-r, y-r, x+r, y+r], outline=255, width=e//2+1)
    D[0].line(P([(-.22, .99), (-.27, 1.5)]), fill=255, width=e); D[1].line(P([(-.22, .985), (-.27, 1.5)]), fill=160, width=e*2); D[1].line(P([(-1.02, .99), (-1.18, 1.42)]), fill=160, width=e*2)
    face = neuf(2.0); D = [ImageDraw.Draw(c) for c in face]; P2 = lambda pts: [px(a, b, 2.0, H) for a, b in pts]; R = lambda k, a, b, c, d, r, v=255, **kw: D[k].rounded_rectangle([*px(a, d, 2.0, H), *px(c, b, 2.0, H)], int(r*f), **({'fill': v} | kw))
    D[0].polygon(P2([(-.74, .985), (.74, .985), (.70, 1.6), (-.70, 1.6)]), fill=255)
    R(0, -.70, .615, .70, .765, .072); R(0, -.60, .27, .60, .40, .05)
    for s in (-1, 1):
        for q in (0,): R(2, s*.545 - .105, .640, s*.545 + .105, .740, .048, None, outline=255, width=int(.017*f)); R(2, s*.545 - .055, .675, s*.545 + .055, .705, .012, 200)
    R(2, -.40, .688, .40, .694, .002, 120)
    D[1].line(P2([(-.80, .80), (-.55, .795), (.55, .795), (.80, .80)]), fill=255, width=e); D[1].line(P2([(-.72, .985), (-.58, .80)]), fill=200, width=e); D[1].line(P2([(.72, .985), (.58, .80)]), fill=200, width=e)
    for z in np.arange(.29, .39, .022): D[1].line(P2([(-.56, z), (.56, z)]), fill=200, width=e)
    ar = neuf(2.0); D = [ImageDraw.Draw(c) for c in ar]; D[0].polygon(P2([(-.68, 1.02), (.68, 1.02), (.66, 1.6), (-.66, 1.6)]), fill=255); R(0, -.78, .80, .78, .90, .04); R(2, -.74, .835, .74, .862, .012); R(0, -.62, .25, .62, .42, .05)
    def im(L, nom):
        a = np.stack([np.asarray(c.resize((c.width, c.height)), np.float32)/255 for c in L] + [np.ones((L[0].height, L[0].width), np.float32)], -1)[::-1]
        i = bpy.data.images.new(nom, a.shape[1], a.shape[0]); i.colorspace_settings.name = 'Non-Color'; i.pixels.foreach_set(a.astype(np.float32).ravel()); i.update(); i.pack(); return i
    return im(cote, 'cote'), im(face, 'face'), im(ar, 'arriere')

def m_caisse(nom, couleur, allumee):
    def f(t):
        c, fa, ar = dessins(); p = t.sep(t.co()); n = t.sep(t.n('ShaderNodeTexCoord').outputs['Normal'])
        def tex(im, u, W): g = t.n('ShaderNodeTexImage', image=im, extension='CLIP', interpolation='Cubic'); t.rel(t.comb(t.ma('ADD', t.ma('DIVIDE', u, W), .5), t.ma('DIVIDE', p[2], 1.6), 0), g.inputs[0]); return g.outputs[0]
        ay = t.ma('MULTIPLY', t.ma('ABSOLUTE', n[1]), 1.0); av = t.ma('GREATER_THAN', t.ma('MULTIPLY', n[0], 1.12), ay); arr = t.ma('GREATER_THAN', t.ma('MULTIPLY', n[0], -1.12), ay)
        toit = t.ma('GREATER_THAN', p[2], 1.30); hor = t.ma('GREATER_THAN', n[2], .93)
        q = t.mix(arr, t.mix(av, tex(c, p[0], 4.2), tex(fa, p[1], 2.0)), tex(ar, p[1], 2.0)); s = t.n('ShaderNodeSeparateColor'); t.rel(q, s.inputs[0]); V_, J, L = s.outputs[0], s.outputs[1], s.outputs[2]
        V_ = t.ma('MAXIMUM', t.ma('MULTIPLY', V_, t.ma('SUBTRACT', 1, t.ma('MULTIPLY', hor, t.ma('LESS_THAN', p[2], 1.2)))), toit)
        J = t.ma('MULTIPLY', J, t.ma('SUBTRACT', 1, t.ma('GREATER_THAN', n[2], .97)))
        ec = t.voro(900, quoi='Color'); lw = t.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35
        pt = t.mix(lw.outputs[1], couleur, t.tsv(lin(couleur), .49, 1.05, .45)); col = t.mix(V_, pt, '#06080a'); col = t.mix(t.ma('MULTIPLY', J, .9), col, '#020202')
        nr = t.relief(t.ma('MULTIPLY', J, -1), .8, .004)
        avant = t.ma('GREATER_THAN', p[0], 0); cl = t.mix(avant, '#ff1a10', '#fff1dc'); em = t.ma('MULTIPLY', L, 12.0 if allumee else .05)
        return t.fin(t.pbr(col, t.mix(V_, (.32,)*3 + (1,), (.03,)*3 + (1,)), t.ma('MULTIPLY', t.ma('SUBTRACT', 1, V_), .35), nr, Coat_Weight=1.0, Coat_Roughness=.02, Emission_Color=cl, Emission_Strength=em), lum=t.ma('MULTIPLY', L, 1.0 if allumee else 0.0))
    return mat(nom, f)

def roue(x, s):
    pn, gr, no = uni('pneu', '#141414', .75, grain=.4), uni('jante', '#b4b8ba', .22, .95), uni('jante noire', '#101214', .3, .4); y = s*.80; O = []
    pr = [(.225, -.10), (.300, -.108), (.332, -.100), (.345, -.075), (.345, .075), (.332, .100), (.300, .108), (.225, .10)]; O.append(tour(pr, pn, 96))
    O.append(tour([(.232, .100), (.226, .103), (.214, .080), (.205, .040), (.02, .030)], no, 96)); O.append(tour([(.234, .098), (.231, .112), (.219, .113), (.215, .095)], gr, 96))
    for k in range(5):
        a = 2*math.pi*k/5
        for d in (-.17, .17):
            c0, c1 = a, a + d; w0, w1 = .024, .016; p = [(.045*math.cos(c0) - w0*math.sin(c0), .045*math.sin(c0) + w0*math.cos(c0)), (.045*math.cos(c0) + w0*math.sin(c0), .045*math.sin(c0) - w0*math.cos(c0)), (.220*math.cos(c1) + w1*math.sin(c1), .220*math.sin(c1) - w1*math.cos(c1)), (.220*math.cos(c1) - w1*math.sin(c1), .220*math.sin(c1) + w1*math.cos(c1))]
            o = extruder(p, .018, gr, bev=.004); o.location.z = .082; O.append(o)
    O.append(cyl(0, 0, .07, .050, .035, gr, bev=.006)); O.append(cyl(0, 0, -.02, .15, .02, uni('disque', '#77797a', .35, .9)))
    e = lien(bpy.data.objects.new('roue', None)); 
    for o in O: o.parent = e
    e.location = (x, y, RR); e.rotation_euler = (-s*math.pi/2, .35, 0) if s > 0 else (math.pi/2, .35, 0); return e

def voiture(nom, couleur, etat, allumee):
    avant = set(bpy.data.objects); o = corps(m_caisse('caisse' + nom, couleur, allumee))
    for x in (RX, FX):
        for s in (-1, 1): roue(x, s)
    noir = uni('noir brillant', '#08090a', .08); 
    for s in (-1, 1):       # rétroviseurs
        q = sphere(.70, s*.965, 1.02, .085, noir, 32, (.8, 1.05, .62)); tube([(.72, s*.86, .965), (.70, s*.94, 1.0)], .016, noir)
    boite(1.955, 0, .47, .012, .46, .10, uni('plaque', '#e9e7df', .4), .003); tx = texte('NV-2050', 1.964, 0, .52, .085, uni('noir plaque', '#101010', .5), rz=math.pi/2)
    ob = [q for q in set(bpy.data.objects) - avant if q.parent is None]; return ob, (1.10, .905, .76)
def matrice(x, y, z, ang): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(-ang), 4, 'Z')
def poser(obs, x, y, z, ang):
    M = matrice(x, y, z, ang); bpy.context.view_layer.update()
    for o in obs: o.matrix_world = M @ o.matrix_world
