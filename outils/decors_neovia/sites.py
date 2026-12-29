# © 2026 Claude PETINIOT – Tous droits réservés
# Les vues de la vallée et les cinq sites du jeu. Chaque fonction construit la scène et renvoie la caméra et ses réglages d'image.
import math, random
import numpy as np
from base import *
import nature, ville, matieres as mt
from nature import alt

AZ = -24        # direction du Soleil levant par rapport à l'axe de la vallée : identique partout
CRETES = [(-1500, 2700, 120), (-1950, 3300, 120), (-1240, 3500, 120), (1700, 2900, 120), (2050, 3500, 120), (1480, 3800, 120), (2500, 2700, 120), (-2300, 2500, 120)]

def fond(etat, vue, o=(0, 0, 0), arbres=50000, rmin=70, cite=True, foret=True):
    """la vallée vue depuis le point o : tout le paysage est décalé pour que le site soit construit autour de (0, 0, 0)"""
    avant = set(bpy.data.objects); ville.EOL.clear()
    nature.vallee(etat); cite and ville.ville(etat)
    if arbres:
        class C: pos = (vue.pos[0] + o[0], vue.pos[1] + o[1], vue.pos[2] + o[2]); l = vue.l
        ville.foret(etat, C, arbres, rmin=rmin)
    if etat == 'apres': ville.cretes(CRETES)
    for ob in set(bpy.data.objects) - avant:
        if ob.name in bpy.context.scene.collection.objects: ob.location = V(ob.location) - V(o)
    ville.EOL[:] = [tuple(np.array(p) - o) for p in ville.EOL]
    ciel_monde(etat, AZ); soleil_lampe(etat, AZ)

def terrain(f, x0, x1, y0, y1, pas, m, nom='sol'):
    xs, ys = np.arange(x0, x1, pas), np.arange(y0, y1, pas); X, Y = np.meshgrid(xs, ys); Z = f(X, Y); W = len(xs)
    a = (np.arange(len(ys)-1)[:, None]*W + np.arange(W-1)[None]).ravel()
    return maille(nom, np.c_[X.ravel(), Y.ravel(), Z.ravel()], np.c_[a, a+1, a+W+1, a+W], m, True)

def herbe(f, vue, n, dmin, dmax, ouv=.62, sauf=lambda x, y: np.zeros(len(x), bool), c=('#3f5a1c', '#8a9a3e'), H=.10, nom='herbe', graine=5, ech=(.7, 1.3), large=.0035, dens=lambda d: 1.):
    """pelouse : touffes semées dans le champ de la caméra, plus serrées au premier plan"""
    col = collection(nom); nature.touffes(col, c, 6, H, 30, nom, large, etal=H*.45)
    r = np.random.default_rng(graine); a = r.uniform(-ouv, ouv, n) + math.radians(vue.l); d = dmin + (dmax - dmin)*r.uniform(0, 1, n)**.62
    x, y = vue.pos[0] + np.sin(a)*d, vue.pos[1] + np.cos(a)*d; ok = ~sauf(x, y); x, y, d = x[ok], y[ok], d[ok]; k = len(x)
    nature.semis(nom, np.c_[x, y, f(x, y) - .004], np.c_[r.normal(0, .10, (k, 2)), r.uniform(0, 6.28, k)], r.uniform(*ech, k)*(1 + np.clip(d/40, 0, 1.2)), col)

def planter(liste, col, f=lambda x, y: 0*x, nom='plants', graine=3):
    """liste de (x, y, échelle, numéro dans la collection)"""
    a = np.array(liste, float); r = np.random.default_rng(graine)
    nature.semis(nom, np.c_[a[:, 0], a[:, 1], f(a[:, 0], a[:, 1]) - .05], np.c_[r.normal(0, .02, (len(a), 2)), r.uniform(0, 6.28, len(a))], a[:, 2], col, a[:, 3].astype(int))

def pivoter(objs, angle, centre=(0, 0)):
    M = Matrix.Translation((centre[0], centre[1], 0)) @ Matrix.Rotation(math.radians(-angle), 4, 'Z') @ Matrix.Translation((-centre[0], -centre[1], 0))
    bpy.context.view_layer.update()
    for o in objs:
        if o.parent is None: o.matrix_world = M @ o.matrix_world

# ───────────── accueil et victoire : la vallée entière ─────────────
def accueil(etat):
    v = Vue((-420, 260, 215), -3.4, 1.5, 35)
    fond(etat, v, arbres=80000, rmin=120)
    return v, dict(expo=.42 if etat == 'avant' else .66, foyer=(.68, .52))

def carte(etat):
    """vue aérienne pour le plan de la vallée"""
    v = Vue((-60, -620, 640), -13.5, 1.5, 27)
    fond(etat, v, arbres=110000, rmin=200)
    return v, dict(expo=.46 if etat == 'avant' else .70, foyer=(.5, .5), brume=.7)

# ───────────── 1 · la maison du futur ─────────────
def maison(etat):
    ap = etat == 'apres'; O = (-1350, 250, 0); O = (O[0], O[1], float(alt(np.array([-1350.]), np.array([290.]))[0]) + 9)
    v = Vue((7.6, -1.6, 1.6), 5.6, -13, 25, f=8, nettete=19)
    fond(etat, v, O, arbres=50000, rmin=90)
    def sol(x, y):
        b = .10*np.sin(x*.31 + 1)*np.cos(y*.27) + .04*np.sin(x*1.3)*np.sin(y*1.1 + 2); d = np.maximum(np.hypot(x/46, (y - 14)/34) - 1, 0)
        plat = np.clip((np.maximum(np.abs(x + 2.5) - 11, np.abs(y - 14) - 9))/5, 0, 1)
        return b*plat - 1.0*((np.abs(x - 1.2) < 4.4) & (np.abs(y - 8.1) < 1.9)) - np.minimum(d*46*.55, 60) + .10*plat*np.clip((y - 2)/20, 0, 1)
    pelouse = mt.sol_herbe(etat); terrain(sol, -75, 75, -6, 75, .25, pelouse)
    bas = lambda x, y: (np.abs(x + 2.6) < 7.7) & (y > 10.4) & (y < 24) | (np.abs(x - 1.2) < 4.65) & (np.abs(y - 8.1) < 2.15) | (np.abs(x - 7.7 + .16*(y - 8)) < .62) & (y > 1.5) & (y < 13)
    herbe(sol, v, 90000, 1.0, 17, sauf=bas, c=('#3d521f', '#8b9a45') if ap else ('#75642f', '#b9a262'), H=.085)
    herbe(sol, v, 40000, 15, 48, sauf=bas, c=('#3d521f', '#8b9a45') if ap else ('#75642f', '#b9a262'), H=.15, nom='herbe2', graine=8)
    bois, sombre, beton, ard, alu = mt.bardage(), uni('metal noir', '#15171a', .38, .7, .1), mt.beton(), mt.ardoise(), uni('alu', '#2a2d30', .35, .9)
    vit = verre()
    # ── volume bas
    zf = .32
    boite(-2.6, 19.2, 0, 13.4, 8.6, zf, beton, .01)
    boite(-9.0, 19.2, zf, .5, 8.4, 2.9, ard, .01); boite(3.6, 19.4, zf, .5, 8.0, 2.9, ard, .01); boite(-2.6, 23.2, zf, 13, .3, 2.9, uni('blanc chaud', '#d9cdb8', .8))
    boite(2.35, 15.2, zf, 2.4, .35, 2.9, ard, .01)
    boite(-2.75, 18.75, 3.22, 14.6, 10.2, .34, sombre, .015)
    boite(-2.75, 18.75, 3.17, 14.2, 9.8, .05, mt.bardage('plafond bois', 'X'), 0)
    for x in np.linspace(-8.7, 1.1, 6): boite(x, 15.2, zf, .07, .10, 2.86, alu, .004)
    boite(-3.8, 15.2, zf, 9.9, .10, .06, alu, .004); boite(-3.8, 15.2, 3.1, 9.9, .10, .08, alu, .004)
    boite(-3.8, 15.2, zf + .05, 9.8, .02, 2.8, vit, 0)
    # ── étage en porte-à-faux, bardage de bois
    x0, x1, y0, y1, z0, z1 = -4.6, 6.3, 14.2, 21, 3.62, 6.55; ym = (y0+y1)/2; xm = (x0+x1)/2
    boite(xm, ym, z0 - .06, x1-x0, y1-y0, .12, sombre, .01); boite(xm, ym, z1, x1-x0+.3, y1-y0+.3, .26, sombre, .012)
    boite(x0+.12, ym, z0, .24, y1-y0, z1-z0, bois, .006); boite(x1-.12, ym, z0, .24, y1-y0, z1-z0, bois, .006); boite(xm, y1-.1, z0, x1-x0, .2, z1-z0, bois)
    b1, b2, b3, b4 = -3.6, -.3, 2.2, 5.3
    for a, b in ((x0, b1), (b2, b3), (b4, x1)): boite((a+b)/2, y0+.12, z0, b-a, .24, z1-z0, bois, .006)
    boite(xm, y0+.12, z0, x1-x0-.02, .22, .38, bois, .004); boite(xm, y0+.12, z1-.42, x1-x0-.02, .22, .42, bois, .004)
    for a, b in ((b1, b2), (b3, b4)):
        boite((a+b)/2, y0+.02, z0+.36, b-a+.12, .30, .05, alu, .004); boite((a+b)/2, y0+.02, z1-.45, b-a+.12, .30, .05, alu, .004)
        for x in (a-.03, b+.03): boite(x, y0+.02, z0+.38, .06, .30, z1-z0-.8, alu, .004)
        boite((a+b)/2, y0+.12, z0+.40, .05, .06, z1-z0-.84, alu, .003); boite((a+b)/2, y0+.14, z0+.40, b-a, .015, z1-z0-.84, vit, 0)
        # volet roulant : baissé avant, relevé après
        h = .16 if ap else 1.32
        boite((a+b)/2, y0+.03, z1-.46-h, b-a-.02, .04, h, mt.lames(), 0)
    boite(xm, y1-1.2, z0+.1, x1-x0-.6, .1, z1-z0-.2, uni('mur chambre', '#cbb898', .9))
    boite(-1.9, y1-1.4, z0+1.2, 1.5, .05, 1.0, uni('tableau', '#5e7d74', .7)); boite(3.7, 18.2, z0+.1, 2.0, .5, 1.6, uni('armoire', '#8d6b4a', .5))
    # ── terrasse, escalier, bassin
    boite(-2.6, 12.75, 0, 13.6, 4.4, .30, sombre, .01); boite(-2.6, 12.75, .27, 13.8, 4.6, .055, mt.terrasse(), .004)
    boite(-2.6, 10.3, 0, 13.8, .5, .16, beton, .01)
    eau = -.10 if ap else -.42
    for cx, cy, sx, sy in ((1.2, 6.15, 9.2, .32), (1.2, 10.05, 9.2, .32), (-3.24, 8.1, .32, 4.2), (5.64, 8.1, .32, 4.2)): boite(cx, cy, -.6, sx, sy, .66, beton, .012)
    boite(1.2, 8.1, -.9, 9, 4, .2, uni('fond bassin', '#27312f' if ap else '#6b5f4a', .9)); boite(1.2, 8.1, eau-.02, 8.7, 3.7, .02, mt.eau_calme('b' + etat, trouble=not ap), 0)
    for i in range(9): boite(7.7 - .16*(i*1.15 + 2.2 - 8) , 2.2 + i*1.15, -.03, 1.05, .82, .09, beton, .012, rz=.04*math.sin(i*2.3))
    # salon de jardin
    toile, fer = uni('toile', '#c9bfae', .95, grain=.3), sombre
    for x, r in ((-7.3, .25), (-5.7, -.35)):
        for o in (boite(0, 0, .30, .74, .74, .16, toile, .05), boite(0, .32, .42, .74, .14, .48, toile, .05), boite(-.36, 0, .0, .04, .7, .55, fer, .01), boite(.36, 0, .0, .04, .7, .55, fer, .01)):
            p = V(o.location); p.rotate(Euler((0, 0, r))); o.location = (x + p.x, 13.4 + p.y, .325 + p.z); o.rotation_euler.z = r
    cyl(-6.5, 12.7, .325, .34, .03, uni('chêne', '#a87d4f', .4), bev=.01); cyl(-6.5, 12.7, .34, .03, .40, fer); cyl(-6.5, 12.7, .74, .36, .03, uni('chêne', '#a87d4f', .4), bev=.01)
    pot = uni('pot', '#3d3a36', .7, grain=.3); cg = collection('graminees'); nature.touffes(cg, ('#5c7a30', '#a9b25c') if ap else ('#8a7440', '#c2a866'), 3, .75, 150, 'gram', .005, .10, .8)
    pl = []
    for x, y in ((-8.6, 11.3), (3.4, 11.3), (4.6, 12.9)): boite(x, y, .32, .62, .62, .55, pot, .02); pl += [(x + a, y + b, 1.0) for a in (-.14, .14) for b in (-.14, .14)]
    a = np.array(pl); nature.semis('gram', np.c_[a[:, :2], np.full(len(a), .84)], np.zeros((len(a), 3)), a[:, 2], cg)
    # ── intérieur du séjour
    boite(-3.6, 19.2, zf, 10.6, 7.8, .02, mt.parquet(), 0)
    boite(-5.6, 22.9, zf, 5.2, .32, 2.5, uni('noyer', '#6a4629', .45), .01)
    r = random.Random(3)
    for k in range(5):
        boite(-5.6, 22.72, .75 + k*.46, 5.0, .30, .03, uni('chêne', '#a87d4f', .4)); x = -8.0
        while x < -3.3:
            w = r.uniform(.03, .07); h = r.uniform(.2, .34)
            if r.random() < .72: boite(x, 22.62, .78 + k*.46, w, .2, h, uni('livre%d' % r.randint(0, 5), r.choice(['#8c4a34', '#2f4f57', '#c9b48c', '#40523a', '#d9d2c3', '#5b3b4a']), .8), .003)
            x += w + (.004 if r.random() < .85 else r.uniform(.1, .5))
    tissu = uni('canapé', '#7d8a80', .95, grain=.4)
    boite(-5.4, 18.9, zf+.12, 2.7, 1.0, .32, tissu, .09, seg=4); boite(-5.4, 19.3, zf+.35, 2.7, .28, .52, tissu, .10, seg=4)
    for x in (-6.7, -4.1): boite(x, 18.9, zf+.12, .26, 1.0, .52, tissu, .08, seg=4)
    for x, c in ((-6.1, '#c98a3f'), (-4.8, '#e2d7c4')): o = boite(x, 19.0, zf+.46, .45, .16, .42, uni('coussin' + c, c, .95), .06, seg=4); o.rotation_euler.x = -.25
    boite(-5.4, 17.5, zf+.28, 1.3, .65, .05, uni('noyer', '#6a4629', .45), .01); boite(-5.4, 17.5, zf, .9, .4, .28, sombre, .01); boite(-5.4, 18.2, zf+.01, 3.6, 2.6, .015, uni('tapis', '#cfc2ab', 1, grain=.6), 0)
    boite(-.8, 20.6, zf, 2.6, .9, .92, uni('ilot', '#25302c', .5), .01); boite(-.8, 20.6, zf+.92, 2.8, 1.05, .04, uni('marbre', '#e6e1d8', .15), .005)
    boite(-.8, 22.9, zf, 3.6, .6, 2.5, uni('cuisine', '#b9a88c', .5), .008)
    for x in (-1.7, -.8, .1): cyl(x, 19.7, zf+.62, .18, .05, uni('noyer', '#6a4629', .45), bev=.01); cyl(x, 19.7, zf, .02, .62, fer)
    lamp = lampe('lampe', '#ffb867' , 34 if ap else .02, 1.0 if ap else 0.0); laiton = uni('laiton', '#b58a4a', .25, 1)
    susp = []
    for x, y, z in ((-1.7, 20.6, 2.15), (-.8, 20.6, 2.15), (.1, 20.6, 2.15), (-5.4, 18.0, 2.3)):
        s_ = .13 if y > 20 else .26; sphere(x, y, z, s_, lamp, 32); tube([(x, y, z + s_), (x, y, 3.15)], .006, fer); susp.append((x, y, z)); cyl(x, y, z + s_*.8, .05, .06, laiton)
    cyl(-7.9, 18.6, zf, .15, .03, laiton); tube([(-7.9, 18.6, zf), (-7.9, 18.6, 1.75), (-7.6, 18.5, 1.95)], .012, laiton); tour([(.17, 0), (.24, -.26)], lampe('abat', '#ffc078', 14 if ap else .02, 1.0 if ap else 0.), x=-7.6, y=18.5, z=2.0)
    rid = mt.rideau(); 
    for xa, xb in ((-8.7, -8.0), (.55, 1.15)): mt.voilage(xa, xb, 15.6, zf, 3.1, rid)
    if ap:
        aire(-3.8, 19, 3.1, 8.5, 5.5, '#ffbd78', 330); aire(-1.95, 17, 6.3, 2.8, 3, '#ffc487', 95); aire(3.75, 17, 6.3, 2.6, 3, '#ffc487', 85)
        boite(-2.75, 13.75, 3.20, 13.8, .05, .02, lampe('ruban', '#ffcf9a', 16), 0)
        for x in (-7.5, -4, -.5, 3): boite(x, 10.48, .10, .5, .02, .02, lampe('ruban', '#ffcf9a', 16), 0)
        for i, (x, y) in enumerate(((9.25, 3.6), (8.75, 6.6), (8.2, 9.6))): cyl(x, y, 0, .035, .50, sombre); cyl(x, y, .50, .045, .07, lampe('borne', '#ffc98c', 40)); aire(x, y, .62, .1, .1, '#ffc98c', 3.2, (0, 0, 0))
        for i in range(6):
            for j in range(2): mt.panneau(-3.6 + i*1.72, 15.6 + j*2.3, 6.95 + .0, 1.66, 1.05, 24)
    # ── arbres
    ca = collection('grands')
    for g in range(4): nature.conifere(20 + g, [21, 17, 24, 14][g], ca, etat, pin=g in (0, 2), dens=1.15)
    vert = ('#35521a', '#86a03a') if ap else ('#57481f', '#a3803a')
    for g in range(2): nature.feuillu(50 + g, [10.5, 7.5][g], ca, vert, feuilles=60000, taille=.15)
    r = np.random.default_rng(7); L = [(-13.5, 21, 1.0, 0), (-16.5, 26, 1.05, 2), (-11.5, 29, .95, 1), (-8, 31, 1.0, 2), (-3.5, 33, .9, 0), (1.5, 30, .95, 1), (-19, 19, 1.0, 1), (-22, 30, 1, 2), (5.5, 34, .8, 3), (-13.0, 15.0, .72, 5), (9.8, 22.5, .92, 4), (13.5, 27, 1.0, 5), (16, 20, .85, 4), (11.5, 17.2, .55, 5)]
    L += [(x, y, r.uniform(.8, 1.15), r.integers(0, 4)) for x, y in zip(r.uniform(-48, -5, 60), r.uniform(33, 62, 60))]
    planter(L, ca, sol)
    cb = collection('buissons'); [nature.feuillu(70 + g, 1.7, cb, vert, feuilles=9000, taille=.07) for g in range(2)]
    planter([(x, y, r.uniform(.6, 1.1), r.integers(0, 2)) for x, y in ((-9.9, 13), (-10.5, 14.6), (-11.4, 12.4), (4.7, 14.0), (5.4, 15.2), (6.4, 15.8), (7.6, 17), (-12.2, 17), (8.6, 14.2), (9.6, 12.8))], cb, sol, 'buis')
    return v, dict(expo=.85 if not ap else 1.25, sol=-O[2], foyer=(.36, .56), points=dict(lampe1=susp[1], lampe2=susp[3], abat=(-7.6, 18.5, 1.9), bassin=(1.2, 8, 0), volet1=(-1.95, 14.2, 5), volet2=(3.75, 14.2, 5)))

# ───────────── 2 · la centrale ─────────────
def centrale(etat):
    ap = etat == 'apres'; O = (60, 1010, -8.6)
    v = Vue((0, 0, 2.7), 7.2, 1, 28)
    fond(etat, v, O, arbres=55000, rmin=260)
    # le socle et le quai, sur la rive opposée
    Y = 430; beton, tole, rouille, gris = mt.beton('beton sale', '#6d675d', True), mt.bac_acier('tôle', '#7b8482'), mt.bac_acier('rouille', '#6b4a35'), mt.bac_acier('gris', '#a7a498')
    fer = uni('ferraille', '#3b3a38', .6, .6); X = -70
    boite(X, Y + 60, -6, 520, 190, 10, beton, .3)
    # cheminée rayée
    cx, cy = X + 12, Y + 62; H = 158; R = lambda z: 7.6 - 3.0*(z/H)**.8
    tour([(R(z), z) for z in np.linspace(0, H, 60)] + [(R(H) - .7, H), (R(H) - .9, H - 6)], mt.rayures(H, ap), 72, x=cx, y=cy, z=4)
    for z in (52, 88, 121, 149):
        r = R(z); tour([(r, z), (r + 1.9, z), (r + 1.9, z + .25), (r, z + .25)], fer, 48, x=cx, y=cy, z=4)
        for q in (.7, 1.3): tube([(cx + math.cos(a)*(r + 1.8), cy + math.sin(a)*(r + 1.8), 4 + z + q) for a in np.linspace(0, 6.284, 49)], .05, fer)
        for a in np.linspace(0, 6.28, 20): tube([(cx + math.cos(a)*(r + 1.8), cy + math.sin(a)*(r + 1.8), 4 + z), (cx + math.cos(a)*(r + 1.8), cy + math.sin(a)*(r + 1.8), 5.3 + z)], .04, fer)
    tube([(cx + 2, cy - R(0) - .5, 4), (cx + 1.3, cy - R(H) - .5, 4 + H)], .28, fer)
    # chaufferie, salle des machines, filtres
    def bat(x, y, l, p, h, m, bandes=True, acrotere=True):
        boite(x, y, 4, l, p, h, m, .2)
        if acrotere: boite(x, y, 4 + h, l + 1, p + 1, 1.2, fer, .1)
        if bandes:
            for zz in np.arange(10, h - 3, 11): boite(x, y - p/2 - .12, 4 + zz, l*.86, .3, 2.6, mt.vitres_usine(), 0)
    bat(X + 78, Y + 60, 62, 46, 74, tole); bat(X + 78, Y + 52, 30, 30, 86, rouille, False); bat(X + 150, Y + 48, 84, 38, 30, gris); bat(X + 44, Y + 34, 20, 26, 38, rouille, False)
    for i in range(3): boite(X + 126 + i*24, Y + 48, 35, 10, 24, 4.5, fer, .3)
    # conduit vers la cheminée, tuyaux, passerelles
    tube([(X + 50, Y + 62, 40), (X + 34, Y + 62, 40), (cx + 4, cy, 34)], 3.6, tole, res=8); r = random.Random(5)
    for i in range(16):
        x = X + 48 + r.uniform(0, 64); z = r.uniform(8, 66); rr = r.uniform(.35, .9); l = r.uniform(10, 34); y = Y + 36 - r.uniform(.8, 2.6)
        tube([(x, y, z), (min(x + l, X + 108), y, z), (min(x + l, X + 108), y, max(5, z - r.uniform(10, 40)))], rr, r.choice([tole, rouille, gris, fer]))
    for z in (24, 45, 63): boite(X + 78, Y + 36, z, 62, 3, .3, fer, 0); [tube([(X + 47, Y + 34.6, z + q), (X + 109, Y + 34.6, z + q)], .06, fer) for q in (.7, 1.3)]; [tube([(x, Y + 34.6, z), (x, Y + 34.6, z + 1.3)], .05, fer) for x in np.arange(X + 47, X + 110, 3)]
    # silos, réservoirs, convoyeur
    for i in range(4):
        x = X - 40 - i*21; h = 44 - (i % 2)*0; cyl(x, Y + 58, 4, 9, h, gris, n=48); cyl(x, Y + 58, 4 + h, 9, 4, fer, r2=2.2); [tube([(x + math.cos(a)*9.1, Y + 58 + math.sin(a)*9.1, 4 + z) for a in np.linspace(0, 6.284, 40)], .14, fer) for z in range(6, h, 7)]
    for i in range(3): cyl(X + 212 + (i % 2)*8, Y + 30 + i*26, 4, 11, 13, uni('cuve', '#b9b6aa', .5, .2, .2)); cyl(X + 212 + (i % 2)*8, Y + 30 + i*26, 17, 11, 2, fer, r2=3)
    a, b = np.array([X - 150, Y + 30, 6.]), np.array([X + 62, Y + 50, 80.]); m = 26
    tube([a, b], 2.0, tole, res=1)
    for q in range(1, m, 5): p = a + (b - a)*q/m; [tube([(p[0] + s, p[1], 4), (p[0], p[1], p[2])], .35, fer) for s in (-3.5, 3.5)]
    # pylônes et lignes électriques
    PY = [(X + 260, Y + 70, 46), (X + 390, Y + 230, 46), (X + 560, Y + 460, 46)]
    for x, y, h in PY: mt.pylone(x, y, 3, h, fer)
    for s, z in ((-9, 34), (9, 34), (-7, 42), (7, 42)):
        P = [(X + 185, Y + 48, 40)] + [(x + s, y, 3 + z) for x, y, h in PY]
        for p, q in zip(P, P[1:]): tube([(p[0] + (q[0]-p[0])*u, p[1] + (q[1]-p[1])*u, p[2] + (q[2]-p[2])*u - 9*4*u*(1-u)*.5) for u in np.linspace(0, 1, 14)], .13, fer)
    sod = lampe('sodium', '#ffb35c' if not ap else '#ffe2b8', 900 if not ap else 700)
    for i in range(46): x = X + r.uniform(-140, 215); sphere(x, Y + 27 - r.uniform(0, 5), r.choice([8, 8, 9, 26, 47, 65]) if X + 48 < x < X + 108 else 8 + r.uniform(0, 2), .32, sod, 8)
    beacons = [(cx, cy - R(H) - .6, 4 + H + 1), (cx, cy - R(88) - 2, 4 + 90)]
    for p in beacons: sphere(*p, .7, lampe('balise', '#ff2a1a', 500 if not ap else 60), 12)
    # rive du premier plan : roseaux, galets
    sol = lambda x, y: -.2 + 1.8*np.clip((7.5 - y)/6, -1.5, 1) + .25*np.sin(x*.7)*np.sin(y*.9 + 1)
    terrain(sol, -30, 30, -4, 22, .25, mt.sol_herbe(etat, 'rive'))
    cr = collection('roseaux'); nature.touffes(cr, ('#4c5f24', '#a3a552') if ap else ('#80683a', '#c0a164'), 5, 1.5, 60, 'roseau', .008, .16, .45)
    rr = np.random.default_rng(3); n = 1500; x, y = rr.uniform(-16, 17, n), rr.uniform(5.5, 13, n); d = np.array([ciel.fbm(a*.35, b*.35, .3, 3) for a, b in zip(x, y)]); ok = d > (.47 + .16*(np.abs(x + 1.5) < 4.5)); x, y = x[ok], y[ok]
    nature.semis('roseaux', np.c_[x, y, sol(x, y) - .1], np.c_[rr.normal(0, .08, (len(x), 2)), rr.uniform(0, 6, len(x))], rr.uniform(.6, 1.35, len(x)), cr)
    pts = dict(cheminee=(cx, cy, 4 + H), balise1=beacons[0], balise2=beacons[1], chaufferie=(X + 78, Y + 36, 40))
    if ap:
        # éoliennes au bord du lac, arbres sur le site
        for x, y, h in ((X + 245, Y + 160, 128), (X - 175, Y + 250, 128), (X + 420, Y + 420, 128)): ville.eolienne(x, y, -2, h)
        cp2 = collection('pv2'); mt.panneau(0, 0, 0, 5, 3, 16, col=cp2); P = [(X + 112 + i*5.6, Y + 34 + j*5.4, 36.4) for i in range(14) for j in range(6)]
        nature.semis('toiture', np.array(P), np.zeros((len(P), 3)), np.ones(len(P)), cp2, np.zeros(len(P)))
        ca = collection('arbresc'); [nature.feuillu(90 + g, 13, ca, ('#35521a', '#7f9a38'), feuilles=9000, taille=.42) for g in range(3)]
        planter([(X + rr.uniform(-240, 260), Y - 30 + rr.uniform(0, 12), rr.uniform(.6, 1.25), rr.integers(0, 3)) for _ in range(95)], ca, lambda x, y: 0*x + 4.0, 'rangee')
    return v, dict(expo=.55 if not ap else .85, sol=-O[2], foyer=(.36, .50), points=pts, hc=300.)

# ───────────── 3 · le garage électrique ─────────────
def garage(etat):
    ap = etat == 'apres'; O = (980, -300, 0); O = (O[0], O[1], float(alt(np.array([980.]), np.array([-250.]))[0]) + 14)
    v = Vue((1.2, 0, 1.28), 3.2, -8, 28, decal=(0, -.075), f=5.6, nettete=7.6)
    fond(etat, v, O, arbres=50000, rmin=80)
    sol = lambda x, y: -np.minimum(np.maximum(np.hypot(x/40, (y - 6)/20) - 1, 0)*30, 60) - .02
    terrain(sol, -70, 70, -8, 60, .8, mt.sol_herbe(etat)); boite(-1, 7, -.3, 34, 22, .30, mt.asphalte(), 0)
    boite(-2.2, 9.6, -.02, 11.6, 6.6, .045, mt.dalles(), .004)
    noir, bois, alu = uni('metal noir', '#15171a', .38, .7, .1), mt.bardage('plafond bois', 'X'), uni('alu', '#c9ccce', .3, .9)
    # auvent : dalle fine, sous-face en bois, poteaux
    boite(-2.4, 9.7, 3.28, 13.2, 8.0, .26, noir, .02); boite(-2.4, 9.7, 3.22, 12.8, 7.6, .06, bois, 0)
    for x in (-8.2, -4.1, 0.0, 3.6):
        boite(x, 12.9, 0, .14, .14, 3.24, noir, .01)
    for x in (-8.2, 3.6): boite(x, 6.4, 0, .14, .14, 3.24, noir, .01)
    # mur de lames à gauche, jardinière
    for i in range(34): boite(-8.35, 6.6 + i*.19, .1, .16, .05, 3.1, mt.bardage(), .003)
    for i in range(16): boite(-8.0 + i*.19, 13.1, .1, .05, .16, 3.1, mt.bardage(), .003)
    boite(-1.2, 13.25, 0, 7.2, .7, .5, mt.beton(), .015)
    cg = collection('graminees'); nature.touffes(cg, ('#5c7a30', '#a9b25c') if ap else ('#8a7440', '#c2a866'), 3, .7, 150, 'gram', .005, .10, .8); r = np.random.default_rng(2)
    P = np.c_[r.uniform(-4.6, 2.2, 80), r.uniform(13.0, 13.5, 80), np.full(80, .48)]; nature.semis('gram', P, np.c_[np.zeros((80, 2)), r.uniform(0, 6, 80)], r.uniform(.6, 1.1, 80), cg)
    led = lampe('ledg', '#ffe3bd', 26 if ap else .03, 1.0 if ap else 0.)
    for x in (-6.4, -2.4, 1.6): boite(x, 9.6, 3.195, .06, 6.6, .03, led, 0)
    if ap: [aire(x, 9.4, 3.1, .3, 6.4, '#ffe0b8', 62) for x in (-6.4, -2.4, 1.6)]
    # bornes de recharge
    def borne(x, y, rz=0, actif=True):
        c = '#38ffa0' if ap else '#ff5a3c'; obs = [boite(0, 0, 0, .46, .24, .06, noir, .01), boite(0, 0, .06, .38, .17, 1.52, uni('borne', '#e8e9e7', .25), .05, seg=5), boite(0, -.09, .98, .30, .012, .46, uni('ecran noir', '#05070a', .08), .02),
               extruder(rond(.085, 48), .006, lampe('anneau' + etat, c, 7 if ap else 2.2), plan='XZ', trous=[rond(.068, 48)])]
        obs[-1].location = (0, -.099, 1.26); obs.append(boite(0, -.10, 1.05, .16, .004, .012, lampe('anneau' + etat, c, 7 if ap else 2.2), 0)); obs.append(cyl(0.12, -.10, .72, .045, .05, noir, axe='Y'))
        for o in obs:
            p = V(o.location); p.rotate(Euler((0, 0, rz))); o.location = p + V((x, y, .03)); o.rotation_euler.rotate(Euler((0, 0, rz)))
        return (x + .099*math.sin(rz), y - .099*math.cos(rz), 1.29)
    pb = borne(.95, 9.1, -.10); pb2 = borne(-4.35, 10.9, 0)
    import voiture
    ob, prise = voiture.voiture('a', '#c8501a', etat, allumee=ap); voiture.poser(ob, -1.55, 8.3, .025, 112)
    M = voiture.matrice(-1.55, 8.3, .025, 112); p = M @ V(prise)
    if ap: tube([(1.03, 8.96, .75), (.98, 8.6, .55), (.75, 8.2, .16), (.45, 7.6, .06), (p.x + .28, p.y - .25, .28), (p.x + .08, p.y - .13, p.z - .06), tuple(p)], .014, uni('cable', '#101214', .5), lisse=True)
    ob2, _ = voiture.voiture('b', '#d9dcd8', etat, allumee=False); voiture.poser(ob2, -5.6, 9.4, .025, 112)
    # arbres de part et d'autre
    ca = collection('grands'); vert = ('#35521a', '#86a03a') if ap else ('#57481f', '#a3803a')
    for g in range(2): nature.conifere(30 + g, [15, 12][g], ca, etat, dens=1.1)
    for g in range(2): nature.feuillu(60 + g, [9, 7][g], ca, vert, feuilles=50000, taille=.14)
    planter([(-13, 14, 1, 0), (-16, 19, 1.1, 1), (-12, 21, .9, 2), (-19, 15, 1.1, 0), (7.6, 17, .85, 2), (10.5, 14, .8, 3), (12, 21, 1, 0), (8.6, 25, .9, 1), (-9.5, 24, .8, 3)], ca, sol)
    herbe(sol, v, 26000, 14, 40, c=('#3d521f', '#8b9a45') if ap else ('#75642f', '#b9a262'), H=.2, nom='herbe2', sauf=lambda x, y: (np.abs(x + 1) < 17) & (y < 18))
    return v, dict(expo=.62 if not ap else .72, sol=-O[2], foyer=(.42, .60), points=dict(borne=pb, borne2=pb2, prise=tuple(p), voiture=(-1.55, 8.3, .8)))

# ───────────── 4 · la station climat ─────────────
def climat(etat):
    ap = etat == 'apres'; O = (-60, 1090, -10.5)
    v = Vue((.5, 0, 1.35), 4.6, 1, 26, f=9, nettete=6)
    fond(etat, v, O, arbres=50000, rmin=520)
    for o in list(bpy.data.objects):          # le lac s'est retiré : la vase craquelée affleure partout
        if o.name.startswith('boite') and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('eau-'): o.location.z = (-13.6 if not ap else -10.62) + .0 - O[2] - .0
        if o.name.startswith('vallee') : o.location.z -= 3.4
    H, X, Y = mt.craquelures(-11, 12, 1.2, 30, ap)
    m = mt.vase(etat); W = X.shape[1]; a = (np.arange(X.shape[0]-1)[:, None]*W + np.arange(W-1)[None]).ravel()
    maille('vase', np.c_[X.ravel(), Y.ravel(), H.ravel()], np.c_[a, a+1, a+W+1, a+W], m, True)
    loin = terrain(lambda x, y: 0*x - .10, -900, 900, 17, 1300, 12, mt.vase(etat, True), 'loin')
    if ap: loin.location.z = -.35; boite(0, 700, -.16, 2400, 1500, .02, mt.eau_calme('climat', vaste=True), 0)
    # la station : mât, capteurs, abri à persiennes, panneau solaire, coffret
    acier, blanc, noir = uni('acier', '#b9bdbd', .28, .9, .1), uni('laque', '#eceae4', .4, grain=.15), uni('metal noir', '#15171a', .38, .7, .1); X0_, Y0_ = -1.35, 6.4
    for a in (90, 210, 330): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); tube([(X0_ + c*.85, Y0_ + s*.85, -.05), (X0_ + c*.05, Y0_ + s*.05, 1.25)], .022, acier); cyl(X0_ + c*.85, Y0_ + s*.85, -.03, .09, .03, acier)
    cyl(X0_, Y0_, 0, .038, 3.25, acier); cyl(X0_, Y0_, 3.25, .010, .30, acier); boite(X0_, Y0_, 3.0, 1.5, .035, .035, acier, .004)
    ha = (X0_ - .70, Y0_, 3.5); cyl(ha[0], ha[1], 3.03, .012, .40, noir); cyl(ha[0], ha[1], 3.41, .035, .10, noir)      # l'anémomètre tourne dans le jeu (coupelles à part)
    gx = X0_ + .70; cyl(gx, Y0_, 3.03, .012, .42, noir); tube([(gx - .30, Y0_ - .10, 3.48), (gx + .32, Y0_ + .10, 3.48)], .010, noir); o = boite(gx + .30, Y0_ + .095, 3.40, .20, .008, .17, noir, .002); o.rotation_euler.z = .32; cyl(gx - .36, Y0_ - .12, 3.48, .022, .06, noir, r2=.002, axe='X')
    for k in range(9): tour([(.045, 0), (.115, -.012), (.118, -.020), (.05, -.006)], blanc, 40, x=X0_ + .30, y=Y0_ - .10, z=2.55 + k*.035)
    cyl(X0_ + .30, Y0_ - .10, 2.86, .10, .02, blanc, r2=.05); tube([(X0_, Y0_, 2.6), (X0_ + .30, Y0_ - .10, 2.6)], .012, acier)
    pv = mt.panneau(X0_ - .02, Y0_ - .42, 1.98, 1.05, .66, 38); tube([(X0_, Y0_, 2.05), (X0_, Y0_ - .35, 1.95)], .018, acier)
    boite(X0_ + .02, Y0_ - .14, 1.02, .46, .20, .60, blanc, .02); boite(X0_ + .02, Y0_ - .245, 1.26, .30, .012, .22, uni('ecran noir', '#05070a', .08), .008)
    ec = '#5dffb0' if ap else '#ffb347'
    for k in range(5): h = [.03, .05, .045, .08, .11][k if not ap else 4 - k]; boite(X0_ - .08 + k*.05, Y0_ - .253, 1.28, .028, .002, h*1.4, lampe('graphe' + etat, ec, 5), 0)
    # abri météo sur pieds
    ax, ay = -3.35, 7.7
    for dx in (-.3, .3):
        for dy in (-.24, .24): boite(ax + dx, ay + dy, 0, .06, .06, 1.35, blanc, .005)
    boite(ax, ay, 1.30, .84, .70, .05, blanc, .006); o = boite(ax, ay, 2.02, .98, .84, .05, blanc, .008); boite(ax, ay, 2.10, .9, .76, .03, blanc, .006)
    for k in range(13):
        for dy in (-.31, .31): q = boite(ax, ay + dy, 1.37 + k*.05, .70, .07, .010, blanc, .002); q.rotation_euler.x = .65*(1 if dy < 0 else -1)
        for dx in (-.36, .36): q = boite(ax + dx, ay, 1.37 + k*.05, .07, .56, .010, blanc, .002); q.rotation_euler.y = -.65*(1 if dx < 0 else -1)
    for dx in (-.37, .37):
        for dy in (-.31, .31): boite(ax + dx, ay + dy, 1.33, .06, .06, .70, blanc, .004)
    # pluviomètre
    cyl(.35, 6.9, 0, .03, .95, acier); tour([(.10, 0), (.11, .34), (.118, .345), (.112, .355), (.02, .25)], uni('zinc', '#9aa0a1', .35, .9, .2), 48, x=.35, y=6.9, z=.93)
    r = np.random.default_rng(4); f = lambda x, y: nd_interp(H, X, Y, x, y)
    cp = collection('pierres'); [nature.pierre(g, mt.roche(), cp, .16) for g in range(4)]
    n = 60; x, y = r.uniform(-7, 7, n), r.uniform(2.2, 22, n); nature.semis('pierres', np.c_[x, y, f(x, y) + .02], r.uniform(0, 6, (n, 3))*[.1, .1, 1], r.uniform(.25, 1.2, n), cp)
    if ap:
        vert = ('#3d5a1c', '#8ba23f'); cr = collection('roseaux'); nature.touffes(cr, vert, 5, .55, 60, 'roseau', .005, .10, .55); cf = collection('fleurs'); mt.fleurs(cf)
        n = 9000; x, y = r.uniform(-10, 11, n), 1.4 + r.uniform(0, 1, n)**.8*26; z = f(x, y); ok = z > -.03; x, y, z = x[ok], y[ok], z[ok]; k = len(x)
        nature.semis('prairie', np.c_[x, y, z - .02], np.c_[r.normal(0, .08, (k, 2)), r.uniform(0, 6, k)], r.uniform(.25, .75, k)*(1 + .5*(r.uniform(0, 1, k) > .93)), cr)
        herbe(f, v, 60000, 1.2, 16, c=vert, H=.09, sauf=lambda x, y: f(x, y) < -.05)
        k = 420; x, y = r.uniform(-7, 8, k), r.uniform(2.0, 17, k); z = f(x, y); ok = z > 0; nature.semis('fleurs', np.c_[x[ok], y[ok], z[ok]], np.c_[r.normal(0, .12, (ok.sum(), 2)), r.uniform(0, 6, ok.sum())], r.uniform(.7, 1.25, ok.sum()), cf)
    return v, dict(expo=.42 if not ap else .66, sol=-O[2], foyer=(.36, .52), points=dict(anemo=ha, ecran=(X0_ + .02, Y0_ - .25, 1.37), mat=(X0_, Y0_, 2.4)))
def nd_interp(H, X, Y, x, y):
    from scipy import ndimage as nd
    return nd.map_coordinates(H, [(np.asarray(y, float) - Y[0, 0])/(Y[1, 0] - Y[0, 0]), (np.asarray(x, float) - X[0, 0])/(X[0, 1] - X[0, 0])], order=1, mode='nearest')

# ───────────── 5 · la buanderie ─────────────
def buanderie(etat, tambour=None):
    import interieur
    return interieur.buanderie(etat, tambour)

SITES = dict(accueil=accueil, carte=carte, maison=maison, cheminee=centrale, garage=garage, climat=climat, buanderie=buanderie)
SITES.update({'voiture-electrique': garage, 'terre-assechee': climat})
