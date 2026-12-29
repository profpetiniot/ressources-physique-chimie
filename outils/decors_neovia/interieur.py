# © 2026 Claude PETINIOT – Tous droits réservés
# La buanderie de la maison pilote : grande baie sur la vallée, lave-linge et sèche-linge à hublot, étagères, linge et plantes.
import math, random
import numpy as np
from base import *
import nature, ville, matieres as mt, sites
from nature import alt

def zellige(nom, c1, c2, joint, l=.065, h=.20):
    """carreaux émaillés posés debout : chaque carreau a sa teinte et une légère bosse"""
    def f(t):
        p = t.sep(t.co()); u, w = t.ma('DIVIDE', t.ma('ADD', p[0], p[1]), l), t.ma('DIVIDE', p[2], h); iu = t.ma('FLOOR', u); w = t.ma('ADD', w, t.ma('MULTIPLY', t.ma('MODULO', iu, 2), .5)); iw = t.ma('FLOOR', w); fu, fw = t.ma('FRACT', u), t.ma('FRACT', w)
        b = t.ma('MULTIPLY', t.plage(t.ma('MINIMUM', fu, t.ma('SUBTRACT', 1, fu)), .015, .06, 0, 1, True), t.plage(t.ma('MINIMUM', fw, t.ma('SUBTRACT', 1, fw)), .006, .02, 0, 1, True)); wn = t.n('ShaderNodeTexWhiteNoise', noise_dimensions='2D'); t.rel(t.comb(iu, iw, 0), wn.inputs[0]); n = t.bruit(16, 3, .5)
        c = t.mix(b, joint, t.mix(t.ma('ADD', t.ma('MULTIPLY', wn.outputs[0], .75), t.ma('MULTIPLY', n, .3)), c1, c2)); inc = t.ma('MULTIPLY', t.ma('SUBTRACT', fu, .5), t.ma('SUBTRACT', wn.outputs[0], .5))
        return t.fin(t.pbr(c, t.mix(b, (.8,)*3 + (1,), (.10,)*3 + (1,)), 0, t.relief(t.ma('ADD', t.ma('ADD', b, t.ma('MULTIPLY', n, .35)), t.ma('MULTIPLY', inc, .8)), .5, .006), spec=.55))
    return mat(nom, f)
def tissu(nom, c, plis=1.0):
    def f(t):
        g = t.onde(260, 0, dir='X', d=0); h = t.onde(260, 0, dir='Z', d=0); b = t.bruit(7, 4); d = t.pbr(t.mix(b, t.tsv(lin(c), v=.88), t.tsv(lin(c), v=1.08)), .95, 0, t.relief(t.ma('ADD', g, h), .25, .001), spec=.15); tr = t.n('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = lin(c); m = t.n('ShaderNodeMixShader'); m.inputs[0].default_value = .28; t.t.links.new(d, m.inputs[1]); t.t.links.new(tr.outputs[0], m.inputs[2]); return t.fin(m.outputs[0])
    return mat(nom, f)
def serviettes(x, y, z, cs, l=.40, p=.28, r=None):
    for i, c in enumerate(cs):
        o = boite(x + r.uniform(-.008, .008), y, z, l*r.uniform(.96, 1.02), p, .052, tissu('serv' + c, c), .024, r.uniform(-.03, .03), seg=5); z += .053
def pendu(x, y, z, w, h, m, col=None, graine=0, ondul=.03, manche=False):
    """linge suspendu à une tringle"""
    r = np.random.default_rng(graine); n, k = 60, 70; u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k)); ph = r.uniform(0, 6, 3); X = u*w/2*(1 + .06*v); D = ondul*v**.6*(np.sin(u*5.2 + ph[0] + v*1.2) + .5*np.sin(u*11 + ph[1] - v)); Z = -h*v + .010*np.sin(u*6 + ph[2])*v
    P = np.concatenate([np.stack([X, D + .012 + .02*v, Z], -1).reshape(-1, 3), np.stack([X, D - .012 - .02*v, Z*.96], -1).reshape(-1, 3)]); a = (np.arange(k-1)[:, None]*n + np.arange(n-1)[None]).ravel(); f = np.c_[a, a+1, a+n+1, a+n]
    o = maille('linge', P, np.vstack([f, f + n*k]), m, True, col); o.location = (x, y, z); return o

def machine(x, y, z, ouverte, c, etat, tambour, chaud, afficheur, vieux=False):
    """appareil à hublot de 60 cm ; la face avant est en y"""
    W, H, P = .598, .85, .60; ch = uni('chrome', '#c9cccd', .10, 1.0); jo = uni('joint', '#26282a', .7); noir = uni('hublot noir', '#08090a', .06)
    caisse = uni('caisse' + c, c, .30 if not vieux else .42, .0 if vieux else .55, grain=.05); yh = y - P/2; cx, cz = x, z + .40; Rh = .205
    boite(x, y + .012, z + .02, W, P - .024, H - .02, caisse, .012, seg=4); boite(x, y + .03, z, W*.94, P*.9, .02, jo, 0)
    fa = extruder(rect_rond(W - .004, H - .024, .022, cx=0, cy=(z + .02 + H/2 - .012) - cz), .022, caisse, bev=.002, plan='XZ', trous=[rond(Rh, 96)]); fa.location = (x, yh + .008, cz)
    boite(x, yh - .006, z + H - .115, W - .03, .006, .092, noir, .003)                       # bandeau de commande
    cyl(x - .02, yh - .009, z + H - .069, .027, .020, ch, axe='Y', bev=.004).location.y = yh - .028
    e = lampe('aff' + str(afficheur), '#ff9a4a' if etat == 'avant' else '#a9ffd6', afficheur, 1.0 if afficheur > .1 else 0.); texte({True: '40°', False: 'ECO'}[etat == 'avant'], x + .13, yh - .0125, z + H - .069, .030, e, ep=.0003); boite(x + .21, yh - .0125, z + H - .073, .050, .0008, .004, e, 0)
    # tambour : fond perforé, pales, linge
    tb = tour([(Rh - .012, 0), (Rh + .035, .03), (Rh + .040, .05), (Rh + .040, .34), (.04, .345), (.001, .345)], tambour_mat(), 128); tb.rotation_euler = (-math.pi/2, 0, 0); tb.location = (cx, yh + .02, cz)
    tour([(Rh + .004, -.004), (Rh - .004, .004), (Rh - .014, .012), (Rh - .016, .05), (Rh + .03, .055)], jo, 96, x=cx, y=yh, z=cz).rotation_euler = (-math.pi/2, 0, 0)
    a0 = 0. if tambour is None else tambour*2*math.pi/3; rot = lien(bpy.data.objects.new('rot', None)); rot.location = (cx, yh + .19, cz); rot.rotation_euler.y = a0
    for k in range(3):
        a = k*2*math.pi/3; o = extruder([(-.035, 0), (.035, 0), (.016, .055), (-.016, .055)], .27, uni('pale', '#b9bdc0', .25, .9), bev=.006); o.parent = rot; o.rotation_euler = (math.pi/2, 0, 0)
        M = Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((0, 0, -(Rh + .038))) @ Matrix.Rotation(math.pi/2, 4, 'X'); o.matrix_basis = M
    cs = ['#e9e3d6', '#c9763e', '#2f5d63', '#e3c46b', '#f4f0e8', '#7d9a86', '#b5523c']; r = random.Random(int(x*100) % 97 + 3)
    for i in range(7):       # le linge roule au fond : montée le long du tambour puis chute
        u = (i/7 + (0 if tambour is None else tambour/1.0)) % 1.0; th = -1.35 + 2.2*u if u < .72 else .234 - (u - .72)/.28*1.584; rr = .155 if u < .72 else .155 - .10*math.sin((u - .72)/.28*math.pi)
        px, pz = math.sin(th)*rr*1.0, -math.cos(th)*rr; o = nature.pierre(40 + i, tissu('l' + cs[i], cs[i]), None, .096, .85); o.location = (cx + px, yh + .10 + .032*(i % 5), cz + pz); o.rotation_euler = (i*1.3 + u*6.28, u*6.28*1 + i, i*2.1); o.scale = (1.15, .9, .95)
    # porte : anneau et verre bombé
    pt = tour([(Rh - .035, -.020), (Rh - .022, -.030), (Rh + .012, -.030), (Rh + .026, -.020), (Rh + .028, 0), (Rh + .010, .002)], ch if not vieux else uni('porte blanche', '#d9d7d0', .35), 128, x=cx, y=yh, z=cz); pt.rotation_euler = (-math.pi/2, 0, 0)
    vt = tour([(Rh - .033, -.018), (Rh - .045, .000), (Rh - .07, .035), (Rh - .11, .055), (.001, .066)], verre('verre hublot', '#e6eef0'), 96, x=cx, y=yh, z=cz); vt.rotation_euler = (-math.pi/2, 0, 0)
    boite(cx + Rh + .004, yh - .042, cz - .05, .016, .018, .10, noir, .006)
    d = bpy.data.lights.new('tambour', 'POINT'); d.energy = 2.2 if etat == 'avant' else 3.4; d.color = lin('#ffd9ae' if etat == 'avant' else '#eaf6ff')[:3]; d.shadow_soft_size = .02; o = lien(bpy.data.objects.new('tambour', d)); o.location = (cx + .06, yh + .075, cz + .165)
    return (cx, yh - .02, cz), Rh
def tambour_mat():
    def f(t):
        p = t.sep(t.co()); an = t.ma('MULTIPLY', t.ma('ARCTAN2', p[1], p[0]), 11.0); r = t.ma('MULTIPLY', p[2], 46.0); fd = t.ma('LESS_THAN', p[2], .336); rr = t.ma('SQRT', t.ma('ADD', t.ma('MULTIPLY', p[0], p[0]), t.ma('MULTIPLY', p[1], p[1]))); w = t.mix(fd, t.comb(an, t.ma('MULTIPLY', rr, 46.), 0), t.comb(an, r, 0))
        v = t.n('ShaderNodeTexVoronoi', distance='EUCLIDEAN'); t.rel(w, v.inputs['Vector']); v.inputs['Scale'].default_value = 1.; v.inputs['Randomness'].default_value = 0; h = t.plage(v.outputs['Distance'], .16, .22); return t.fin(t.pbr(t.mix(h, '#0a0b0c', '#b4b8bb'), .24, 1.0, t.relief(h, .5, .003)))
    return mat('tambour', f)

def plante(x, y, z, g, h=.55, c=('#2f4d20', '#6f9040'), feuilles=26, pot='#c7bba6', lf=.17, etal=.8):
    """plante d'intérieur : tiges arquées et larges feuilles"""
    r = np.random.default_rng(g); cyl(x, y, z, .070, .13, uni('pot' + pot, pot, .6, grain=.25), r2=.088, bev=.006); cyl(x, y, z + .115, .08, .008, uni('terreau', '#2a1f16', 1)); m = nature.m_feuille('plante' + c[0], *c, .35); VS, FS, nv = [], [], 0
    for i in range(feuilles):
        a = r.uniform(0, 6.28); e = r.uniform(.15, 1)*etal*h*.75; H = h*r.uniform(.45, 1.05); d = np.array([math.cos(a), math.sin(a), 0]); q = [np.array([x, y, z + .11]) + d*e*u**1.6 + np.array([0, 0, H*(1.35*u - .42*u*u)]) for u in np.linspace(0, 1, 8)]; tube(q, .0022, uni('tige pl', '#4c6a2c', .6), res=2)
        t_ = q[-1] - q[-2]; t_ /= np.linalg.norm(t_); D = t_*.35 + d*.8 + [0, 0, -.15]; D /= np.linalg.norm(D); U = np.cross(D, [0, 0, 1]); U /= np.linalg.norm(U); N_ = np.cross(U, D); L = lf*r.uniform(.7, 1.2); g_ = []
        for s in np.linspace(0, 1, 9):
            w = L*.30*math.sin(math.pi*s**.75)**.9; b = q[-1] + D*L*s + N_*(-.35*L*s*s)
            for k in (-1, -.5, 0, .5, 1): g_.append(b + U*w*k + N_*abs(k)*w*.35)
        VS.append(np.array(g_)); FS.append(np.array([(j*5 + k, j*5 + k + 1, (j+1)*5 + k + 1, (j+1)*5 + k) for j in range(8) for k in range(4)]) + nv); nv += 45
    o = maille('plante', np.vstack(VS), np.vstack(FS), m, True); nature.teinter(o, np.repeat(r.uniform(0, 1, feuilles), 45))

def buanderie(etat, tambour=None):
    ap = etat == 'apres'; O = (1500, 300, 0); O = (O[0], O[1], float(alt(np.array([1500.]), np.array([300.]))[0]) + 13); TOURNE = 47
    v = Vue((0, 0, 1.38), -5, TOURNE - 25, 23, decal=(0, -.08), f=5.6, nettete=3.1)
    if tambour is None: sites.fond(etat, v, O, arbres=26000, rmin=60)
    else: ciel_monde(etat, sites.AZ); soleil_lampe(etat, sites.AZ)
    if 'foret' in bpy.data.objects: bpy.data.objects['foret'].visible_shadow = False
    d0 = set(bpy.data.objects); r = random.Random(4)
    # repère de la pièce : x vers la droite, y vers le fond ; fenêtre dans le mur de gauche
    XG, XD, YF, HT = -1.95, 2.3, 3.25, 2.62; plat = uni('platre', '#d8d0c2', .92, grain=.12); mur = uni('mur peint', '#a7ad9f' if ap else '#b3a88f', .9, grain=.12)
    vert = zellige('zellige', '#2c5148', '#5c8a78', '#c9c2b2')
    ch, chf = mt.lattes('chêne clair', 'Y', .16, '#a57c4e', '#cfa673', .38, '#4a3018', .12, 4.0), uni('façade chêne', '#a88458', .5, grain=.05)
    boite((XG+XD)/2, 1.2, -.1, XD-XG, 4.6, .1, mt.lattes('sol', 'X', .16, '#9b7a55', '#c4a075', .30, '#3a2614', .12, 1.4), 0); boite((XG+XD)/2, 1.2, HT, XD-XG, 4.6, .1, plat, 0)
    boite((XG+XD)/2, YF + .06, 0, XD-XG, .12, HT, vert, 0); boite(XD + .06, 1.2, 0, .12, 4.6, HT, mur, 0); boite(.2, -1.1, 0, 4.5, .12, HT, mur, 0)
    # mur de gauche percé de la grande baie
    w0, w1, a0, a1 = .55, 2.88, .93, 2.36
    boite(XG - .12, (w0 - 1.1)/2, 0, .24, w0 + 1.1, HT, mur, 0); boite(XG - .12, (w1 + YF)/2 + .06, 0, .24, YF - w1 + .12, HT, mur, 0); boite(XG - .12, (w0+w1)/2, 0, .24, w1-w0, a0, mur, 0); boite(XG - .12, (w0+w1)/2, a1, .24, w1-w0, HT - a1, mur, 0)
    al = uni('metal noir', '#15171a', .38, .7, .1)
    for y in (w0 + .025, (w0+w1)/2, w1 - .025): boite(XG - .16, y, a0, .06, .05, a1-a0, al, .004)
    for z in (a0, a1 - .05): boite(XG - .16, (w0+w1)/2, z, .06, w1-w0, .05, al, .004)
    boite(XG - .16, (w0+w1)/2, a0, .012, w1-w0, a1-a0, verre('verre baie', '#eef4f4', 0, .35), 0); boite(XG + .02, (w0+w1)/2, a0 - .035, .34, w1-w0 + .12, .035, ch, .006)
    # meuble : plan de travail en chêne, machines encastrées, façades
    yF = YF - .31; zp = .90; boite(.20, yF - .01, zp, 4.26, .66, .045, ch, .006); boite(.20, YF - .28, 0, 4.24, .5, .08, uni('plinthe', '#2a2724', .6), 0)
    c = '#6d7274' if ap else '#cfcac0'; p1, R1 = machine(-.92, yF, .035, 0, '#565b5e' if ap else '#cfcac0', etat, tambour, not ap, 5, not ap); p2, R2 = machine(-.27, yF, .035, 0, '#565b5e' if ap else '#c4beb0', etat, None if tambour is None else (tambour + .4) % 1, not ap, 5, not ap)
    for x in (-1.245, -.595, .055): boite(x, yF + .02, .03, .022, .60, .87, chf, .002)
    boite(-1.605, yF + .02, .08, .69, .58, .815, chf, .003); boite(-1.605, yF - .275, .09, .672, .018, .795, chf, .004); cyl(-1.33, yF - .305, .74, .005, .10, al)
    for i, x in enumerate((.45, 1.22, 1.96)):
        for z, h in ((.09, .38), (.48, .405)): boite(x, yF - .275, z, .755 if i < 2 else .66, .018, h, chf, .004); boite(x, yF - .292, z + h - .055, .16, .014, .010, al, .003)
    boite(1.2, yF + .02, .08, 2.26, .56, .81, chf, 0)
    # évier et robinet
    boite(1.35, yF - .02, zp + .045, .56, .42, .13, uni('grès', '#e7e3da', .22), .03, seg=5); boite(1.35, yF - .02, zp + .15, .50, .36, .03, uni('grès int', '#d8d3c8', .3), .02)
    lt = uni('laiton', '#b58a4a', .22, 1); cyl(1.35, YF - .10, zp + .045, .016, .34, lt, bev=.004); tube([(1.35, YF - .10, zp + .37), (1.35, YF - .13, zp + .44), (1.35, YF - .22, zp + .455), (1.35, YF - .29, zp + .42), (1.35, YF - .30, zp + .36)], .010, lt, lisse=True); cyl(1.45, YF - .10, zp + .045, .012, .06, lt)
    # étagères et objets
    for z, x0, x1 in ((1.50, -1.25, .85), (1.92, -1.25, .85)):
        boite((x0+x1)/2, YF - .13, z, x1-x0, .26, .032, ch, .004); [boite(x, YF - .13, z - .012, .02, .24, .012, lt, .002) for x in (x0 + .2, x1 - .2)]
    serviettes(-.95, YF - .14, 1.533, ['#e8e0d0', '#c9d2c4', '#e8e0d0', '#8fa394'] if ap else ['#cfc6b4', '#bdb29b', '#cfc6b4'], r=r); serviettes(-.45, YF - .14, 1.533, ['#d99a6a', '#efe6d6', '#e8d9bd'] if ap else ['#b7a68a', '#cfc6b4'], r=r)
    verres = verre('verre bocal', '#eef4f2')
    for x, h, q in ((.02, .19, '#f1ece2'), (.17, .15, '#d8c39a'), (.31, .21, '#f6f3ec')): cyl(x, YF - .13, 1.534, .055, h, verres, bev=.008); cyl(x, YF - .13, 1.538, .049, h*.72, uni('poudre' + q, q, .95)); cyl(x, YF - .13, 1.534 + h, .057, .022, uni('liège', '#b38a5a', .9), bev=.004)
    def panier(x, y, z, l, p, h): boite(x, y, z, l, p, h, osier(), .03, seg=4); boite(x, y, z + h - .012, l*.88, p*.84, .03, tissu('toile pan', '#e9e1d0'), .02)
    panier(-.90, YF - .14, 1.953, .46, .23, .22); panier(-.36, YF - .14, 1.953, .46, .23, .22)
    if ap:
        plante(.62, YF - .13, 1.533, 3, .34, lf=.11, feuilles=22, pot='#d9d2c4'); plante(.30, YF - .13, 1.953, 9, .28, ('#40622b', '#8fae55'), 24, '#7a8b7c', .10, 1.5); plante(-1.72, YF - .20, zp + .045, 5, .62, feuilles=26, pot='#cbbfa9', lf=.20); plante(XG + .02, .95, a0, 8, .36, ('#48682a', '#93ad55'), 20, '#b9684a', .12)
    else: plante(-1.72, YF - .20, zp + .045, 5, .42, ('#6d5a2a', '#a38a4a'), 9, '#a79c86', .13)
    for x, h, q in ((-1.32, .24, '#e8e4da'), (-1.20, .19, '#5f7f73')): cyl(x, YF - .17, zp + .046, .040, h, uni('flacon' + q, q, .3), bev=.012); cyl(x, YF - .17, zp + .046 + h, .012, .035, al, bev=.003)
    if ap:
        serviettes(.35, YF - .30, zp + .046, ['#efe6d6', '#8fa394', '#efe6d6', '#d99a6a'], .42, .30, r)
    # linge à sécher sur une tringle, à droite : l'air suffit
    tube([(.95, YF - .32, 2.10), (2.3, YF - .32, 2.10)], .011, lt); [tube([(x, YF - .32, 2.10), (x, YF - .32, HT)], .006, lt) for x in (1.05,)]
    L = [(1.16, .34, .62, '#efe8da'), (1.47, .26, .50, '#7f9a8b'), (1.78, .32, .70, '#e2d2b0'), (2.08, .26, .55, '#c98a5c')] if ap else [(1.35, .34, .60, '#cfc5b0')]
    for i, (x, w, h, q) in enumerate(L): pendu(x, YF - .32, 2.098, w, h, tissu('linge' + q, q), graine=i)
    # panier au sol, tapis
    o = cyl(.62, 2.30, 0, .20, .42, osier(), r2=.235, bev=.01); [setattr(nature.pierre(70 + i, tissu('serv' + q, q), None, .13, .6), 'location', (.62 + a, 2.30 + b, .42)) for i, (q, a, b) in enumerate((('#efe6d6', -.06, .02), ('#8fa394', .08, -.05), ('#d99a6a', .0, .09)))]
    boite(-.55, 2.15, 0, 1.5, .75, .012, tissu('tapis', '#bcae93' if ap else '#9c8f78'), .004)
    # lumières : le jour entre par la baie
    aire(XG - .30, (w0+w1)/2, 1.75, 1.9, 1.35, '#ffe6cb' if ap else '#d9bf93', 130 if ap else 26, (0, -90, 0))
    if ap: aire(-.2, YF - .15, 1.49, 1.9, .02, '#ffd9a8', 5.5); boite(-.2, YF - .06, 1.488, 2.0, .012, .010, lampe('reglette', '#ffd9a8', 16), 0); aire(.6, .6, 2.58, 2.6, 2, '#ffe9cf', 10)
    else:
        boite(.1, 1.6, 2.57, 1.24, .09, .05, uni('platre', '#d8d0c2', .92), .01); cyl(-.5, 1.6, 2.555, .013, 1.2, lampe('neon', '#ffe6a8', 22), axe='X'); aire(.1, 1.6, 2.53, 1.2, .08, '#ffe09a', 26)
    CX, CY = .95, -.55     # la caméra se tient à droite de la pièce
    sites.pivoter(set(bpy.data.objects) - d0, TOURNE, (0, 0)); D = Matrix.Rotation(math.radians(-TOURNE), 4, 'Z') @ V((-CX, -CY, 0)); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - d0:
        if o.parent is None: o.location = V(o.location) + D
    M = lambda p: tuple(Matrix.Rotation(math.radians(-TOURNE), 4, 'Z') @ V(p) + D)
    bord = M((p1[0] + R1, p1[1], p1[2])); bord2 = M((p1[0], p1[1], p1[2] + R1))
    return v, dict(expo=1.5 if ap else 1.0, sol=-O[2], foyer=(.40, .60), rebonds=8, ech=64, points=dict(hublot1=M(p1), hublot2=M(p2), bord1=bord, haut1=bord2, neon=M((.1, 1.6, 2.55))))
def osier():
    def f(t):
        p = t.sep(t.co()); u = t.ma('ADD', p[0], p[1]); a = t.ma('SINE', t.ma('MULTIPLY', u, 330)); b = t.ma('SINE', t.ma('MULTIPLY', p[2], 420)); h = t.ma('MULTIPLY', a, b); return t.fin(t.pbr(t.mix(t.plage(h, -.6, .8), '#8a6a42', '#dcbb8a'), .7, 0, t.relief(h, .9, .005)))
    return mat('osier', f)
