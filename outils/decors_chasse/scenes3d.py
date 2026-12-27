# © 2026 Claude PETINIOT – Tous droits réservés
# Les scènes du jeu
import math, random
from lib import *
from persos import perso, explorateur, bras_, perroquet
from decor import *

def cam_std(f=None, z=1.9, tz=1.45, lens=35, dist=7.5, focus=(0,0,0.9)):
    return camera((0, -dist, z), (0, 0, tz), lens=lens, fstop=f, focus=focus)

# ─────────────── porte 1 : la plage de l'épave ───────────────
def plage():
    cam_std(f=1.1)
    sky('#2f7fd6', '#bfe6f7', '#8fbfc0', 0.9, clouds='#ffffff', cloud_amount=0.45)
    sun(3.6, '#ffe6bd', 36, 48, 3)
    area((-4, -3, 2.5), (0, 0, 0.8), 45, '#9fd0ff', 3)
    def fz(x, y):
        z = 0.06*nz(x, y, 1.6, 2) + 0.012*math.sin(y*9 + nz(x,y,0.8,4)*5)
        if y > 1.8: z -= (y-1.8)*0.11
        return z
    sable(-16, 16, -6, 6, fz)
    mer(1.6, 70, z=-0.06, x=60)
    ecume(lambda x: 2.35 + 0.25*math.sin(x*0.9) + 0.2*nz(x,0,1.2,5), -12, 12, -0.04, larg=0.22)
    cailloux(150, -5, 5, -3.5, 1.6, fz)
    for (x,y,s,r) in ((-2.9,-1.9,0.13,0.4), (1.5,-2.2,0.1,2.0), (3.1,-0.9,0.09,1.1)):
        coquillage((x,y,fz(x,y)), s, r)
    etoile((-1.1,-2.25,fz(-1.1,-2.25)), 0.17, 0.3); etoile((2.55,-1.75,fz(2.55,-1.75)), 0.12, 1.4, '#ffb02e')
    # épave
    navire((2.25, 6.2, -0.35), rot=(0.14, -0.13, 0.42), s=0.92, epave=True)
    for i,(x,y,r) in enumerate(((0.4,4.6,0.34), (4.6,5.2,0.55), (-4.8,7.0,0.9), (-3.6,6.4,0.45))):
        rock((x,y,-0.05), r, mat('roche_mer', '#7d7470', color2='#4f4a4a', rough=0.75, nscale=3, bump=0.7, bscale=9), scale=(1,1,0.8), seed=i+3)
    rock((-16, 55, 0), 7, mat('ile', '#3f7f52', color2='#7fae66', rough=0.9, nscale=0.4), scale=(1.6,1,0.5), seed=9)
    # les trois caisses
    caisse((-0.5, 0.45, fz(-0.5,0.45)-0.03), 0.66, rot=0.22, ouverte=True)
    caisse((0.55, 0.95, fz(0.55,0.95)-0.03), 0.62, rot=-0.4, ouverte=True)
    caisse((1.5, 0.2, fz(1.5,0.2)-0.06), 0.56, rot=0.55)
    tonneau((2.5, 1.5, -0.12), 0.95, rot=(1.45, 0.1, 0.7))
    inox = mat('inox', '#cfd6dd', rough=0.22, metal=1)
    porc = mat('porcelaine', '#f7f4ee', rough=0.12, coat=0.6)
    lathe([(0.001,0.0),(0.15,0.0),(0.17,0.02),(0.17,0.17),(0.182,0.19)], inox, loc=(-0.62,0.42,0.47), solid=0.012)
    tube([(-0.78,0.40,0.62), (-1.0,0.30,0.70)], 0.022, bois('manche'))
    lathe([(0.001,0.0),(0.06,0.0),(0.13,0.07),(0.15,0.12)], porc, loc=(-0.3,0.38,0.47), solid=0.012)
    cui = mat('cuivre', '#d07b45', rough=0.28, metal=1, color2='#a9572c', nscale=7)
    tube([(0.33,0.9,0.42), (0.62,0.82,0.66)], [0.055,0.05], cui); tube([(0.6,0.826,0.645), (0.82,0.765,0.82)], [0.042,0.036], cui)
    torus((0.82,0.765,0.82), 0.038, 0.009, or_(), rot=(0.2,0.95,0))
    sphere((0.62,1.02,0.5), 0.1, mat('laine', '#e6533f', rough=0.95, bump=1.0, bscale=70))
    lanterne((0.95, -0.25, fz(0.95,-0.25)), e=8, s=1.05)
    # végétation
    palmier(-4.2, 1.3, -0.05, h=3.0, pente=0.75, seed=4)
    palmier(4.45, 2.3, -0.15, h=3.3, pente=-0.75, seed=11)
    with collect() as fg:
        buisson(-3.25, -2.3, 0.1, r=0.7, n=22, seed=8)
        buisson(3.35, -2.15, 0.08, r=0.72, n=22, seed=12, i=1)
        for k,(x,y,z) in enumerate(((-2.85,-2.65,0.55), (-2.62,-2.8,0.38), (2.92,-2.55,0.52))):
            fleur((x,y,z), 0.075, ['#ff5d8f','#ffd23a','#ff7a3d'][k])
    a = explorateur('A', loc=(-2.3,-0.55,fz(-2.3,-0.55)), rot=0.34, scale=1.08, bras=bras_('hanche','montre'), bouche='ouvert', regard=(0.5,0))
    b = explorateur('B', loc=(-1.45,0.25,fz(-1.45,0.25)), rot=0.12, scale=1.06, bras=bras_('bas','front'), bouche='sourire', regard=(0.3,0))
    p = perroquet((1.52,0.16,0.45), rot=-0.45, scale=1.0); p['type'] = 'oiseau'
    return {'persos': [b, a, p], 'fg': list(fg), 'seuil': 214,
            'fx': [{'t':'scintille', 'p':(0.0, 9.0, -0.05), 'rx':0.5, 'ry':0.07, 'n':46},
                   {'t':'mouettes', 'p':(-1.2, 8.0, 3.0), 'n':3},
                   {'t':'lueur', 'p':(0.95,-0.25,0.14), 'r':0.07, 'c':'#ffb04a'}]}

SCENES = {'plage': plage}

# ─────────────── porte 2 : la forêt aux lianes ───────────────
def jungle():
    cam_std(f=0.9)
    sky('#7fc4b0', '#d9f2c4', '#3c5a34', 0.75)
    sun(3.4, '#fff0c2', 52, 35, 2.5)
    area((-4, -3, 2.2), (0, 0, 0.8), 40, '#8fe0d0', 3)
    area((0.5, 6.5, 3.5), (0, 3, 0.5), 150, '#f4ffc9', 2.5)
    def fz(x, y):
        z = 0.07*nz(x, y, 1.1, 3)
        if y > 2.0:                                  # le ravin
            z -= min(1.6, (y-2.0)*2.2)
        if y > 7.2: z += min(1.75, (y-7.2)*1.6)      # la rive d'en face
        return z
    herbe = mat('sol_foret', '#6f5a2e', color2='#41682a', rough=0.95, nscale=1.6, bump=0.9, bscale=24)
    grid(-16, 16, -6, 16, 300, 260, fz, herbe, name='sol')
    mer(1.8, 8.0, z=-1.15, proche='#2aa58f', loin='#1c7a78', x=14, vague=0.05, seed=7)
    bm_ = mat('roche_ravin', '#6f6b52', color2='#454a32', rough=0.85, nscale=3, bump=0.8, bscale=10)
    for i in range(26):
        x = -9 + i*0.72
        if abs(x) < 0.85: continue
        rock((x, 2.55, -0.75), 0.55, bm_, scale=(1,0.8,1.3), seed=i+20)
        rock((x+0.3, 7.0, -0.5), 0.65, bm_, scale=(1,0.8,1.4), seed=i+60)
    # pont de lianes
    planche = bois('planche', '#9b6a35', '#6b431e')
    corde_c = '#8c9a3a'
    def pz(t): return 0.05 - 0.34*math.sin(math.pi*t)
    y0, y1 = 1.85, 7.6
    for i in range(19):
        t = (i+0.5)/19
        if i in (9, 10): continue        # deux planches manquent : le pont est à réparer
        box((0.015*math.sin(i*5), y0+(y1-y0)*t, pz(t)), (1.2, 0.24, 0.07), planche, rot=(0, 0.03*math.sin(i*3), 0.05*math.sin(i*7)), bevel=0.015)
    for sx in (-1,1):
        corde([(sx*0.62, y0+(y1-y0)*i/10, pz(i/10)-0.02) for i in range(11)], 0.035, corde_c)
        corde([(sx*0.66, y0+(y1-y0)*i/10, pz(i/10)+0.75) for i in range(11)], 0.035, corde_c)
        for i in range(11):
            y = y0+(y1-y0)*i/10
            corde([(sx*0.62, y, pz(i/10)), (sx*0.66, y, pz(i/10)+0.75)], 0.016, corde_c)
        for y in (y0-0.08, y1+0.1):
            cyl((sx*0.7, y, 0.45), 0.09, 0.07, 1.1, planche, bevel=0.02)
    corde([(-0.05, y0+(y1-y0)*0.47, pz(0.47)), (-0.2, 4.7, -0.9)], 0.022, corde_c)
    # arbres
    ecorce = mat('ecorce', '#6e4a2a', color2='#3f2a18', rough=0.9, nscale=4, bump=1.0, bscale=14, stretch=(3,3,0.7))
    def arbre(x, y, r, lean, seed, h=6.0):
        rr = random.Random(seed)
        tube([(x, y, -0.3), (x+lean*0.3, y, h*0.35), (x+lean*0.6, y+0.1, h*0.7), (x+lean, y, h)], [r*1.35, r, r*0.85, r*0.7], ecorce, seg=20)
        for k in range(5):
            a = k*1.35 + seed
            tube([(x+math.cos(a)*r*0.6, y+math.sin(a)*r*0.6, 0.35), (x+math.cos(a)*r*1.7, y+math.sin(a)*r*1.7, 0.05), (x+math.cos(a)*r*2.6, y+math.sin(a)*r*2.6, -0.08)],
                 [r*0.45, r*0.3, r*0.08], ecorce, seg=10)
        pts = [(x + lean*t + math.cos(t*14+seed)*(r*1.02), y - r*0.3 + math.sin(t*14+seed)*(r*1.02), 0.2 + t*3.0) for t in [i/40 for i in range(41)]]
        tube(pts, 0.03, mat('liane', '#5f7d2a', rough=0.8), seg=8)
        for i in range(2, 40, 3):
            a = rr.uniform(0, 6.28)
            feuille(pts[i], (math.cos(a), -0.6, rr.uniform(-.2,.5)), 0.24, 0.16, vert(1+i%3), courbe=0.5, n=10)
    arbre(-3.75, 1.4, 0.36, 0.25, 1); arbre(3.95, 1.0, 0.4, -0.3, 2)
    arbre(-5.2, 8.0, 0.5, 0.4, 3, 8); arbre(5.4, 9.0, 0.55, -0.5, 4, 8); arbre(-2.3, 11.0, 0.3, 0.2, 5, 8); arbre(2.8, 12.0, 0.35, -0.2, 6, 8)
    # lianes qui pendent
    rr = random.Random(9)
    for x, y, zl in ((-2.6, 2.6, 2.0), (-1.45, 4.2, 2.3), (1.6, 3.6, 2.1), (2.7, 2.2, 1.7), (0.9, 6.0, 2.6), (-0.8, 8.5, 2.9), (3.6, 5.0, 2.0)):
        pts = [(x + 0.12*math.sin(k*0.9+x), y, 5.2 - (5.2-zl)*k/8) for k in range(9)]
        tube(pts, 0.022, mat('liane', '#5f7d2a'), seg=7)
        for k in range(1, 9):
            for _ in range(2):
                feuille(pts[k], (rr.uniform(-1,1), rr.uniform(-1,0.2), rr.uniform(-.3,.4)), rr.uniform(0.16,0.26), 0.13, vert(1+k%3), courbe=0.6, n=10)
    # végétation dense
    for i in range(46):
        x = rr.uniform(-9, 9); y = rr.uniform(8.3, 13.5)
        buisson(x, y, fz(x,y)-0.1, r=rr.uniform(0.8, 1.6), n=16, seed=i+100, i=i)
    for i,(x,y,r) in enumerate(((-4.6,0.6,0.9), (4.7,0.3,0.95), (-3.0,1.7,0.55), (3.1,1.75,0.6), (-5.5,3.0,1.3), (5.6,3.2,1.3), (-1.9,7.9,0.8), (1.9,8.0,0.85))):
        buisson(x, y, fz(x,y)-0.05, r=r, n=20, seed=i+200, i=i)
    for i in range(70):
        x, y = rr.uniform(-4.5, 4.5), rr.uniform(-3, 1.8)
        for k in range(5):
            a = rr.uniform(0, 6.28)
            feuille((x,y,fz(x,y)), (math.cos(a)*0.5, math.sin(a)*0.5, 1), rr.uniform(0.07,0.17), 0.035, vert(3 if i%2 else 1), courbe=0.7, n=8)
    for k,(x,y) in enumerate(((-3.0,0.4), (-2.75,1.0), (2.95,0.9), (3.3,0.1), (-0.9,1.5))):
        fleur((x,y,fz(x,y)+0.22), 0.09, ['#ff5d8f','#ffd23a','#ff7a3d','#d25bff'][k%4])
    # lointains : trois rideaux de feuillage de plus en plus clairs (profondeur) et voûte des arbres
    for prof,(yy, col, em, n) in enumerate(((17.0, '#4f9a63', 0.10, 150), (22.0, '#86c08a', 0.28, 130), (28.0, '#b9dcae', 0.5, 120))):
        m = mat('lointain%d' % prof, col, rough=0.9, emit=col, emit_s=em)
        for i in range(n):
            x = rr.uniform(-17, 17); z = rr.uniform(-0.5, 2.2 + 3.5*abs(x)/17 + prof*0.8)
            for k in range(4):
                a = rr.uniform(0, 6.28)
                feuille((x, yy + rr.uniform(-1,1), z), (math.cos(a), -0.2, math.sin(a)*0.8+0.2), rr.uniform(1.0, 2.0), rr.uniform(0.6, 1.1), m, courbe=0.3, n=8)
    for i in range(170):
        x = rr.uniform(-8, 8); y = rr.uniform(3.0, 9.0); z = rr.uniform(3.5, 4.9) + 0.16*(y-3) - 0.05*x*x*0.4
        a = rr.uniform(0, 6.28)
        feuille((x, y, z), (math.cos(a), math.sin(a)*0.5, -rr.uniform(0.3,1)), rr.uniform(0.4, 0.8), rr.uniform(0.25, 0.45), vert(i%3), courbe=0.4, n=10)
    with collect() as fg:
        g = mat('feuille_pp', '#0f5a32', color2='#2a8a46', rough=0.42, nscale=2.5)
        for base, d, L, W in (((-4.3,-1.6,3.0), (1,0.1,-0.25), 1.7, 0.8), ((-4.4,-1.9,2.7), (1,-0.1,-0.8), 1.4, 0.65), ((4.4,-1.7,3.05), (-1,0.1,-0.3), 1.8, 0.85),
                              ((4.5,-2.0,2.6), (-1,0,-0.9), 1.3, 0.6), ((-4.0,-2.4,0.0), (1,0.1,0.55), 1.5, 0.7), ((4.05,-2.4,-0.05), (-1,0,0.6), 1.55, 0.72),
                              ((-3.9,-2.6,-0.1), (0.45,0,1), 1.2, 0.55), ((3.85,-2.55,-0.1), (-0.4,0,1), 1.25, 0.6)):
            feuille(base, d, L, W, g, courbe=0.35, dents=0.35)
    gard = perso('gardien', loc=(1.95,0.15,fz(1.95,0.15)), rot=-0.3, scale=1.3, peau='brun', cheveux='#e8e8e8', coupe='long', barbe='#efeadf',
                 haut='#3f7a3a', robe=True, chapeau='feuilles', yeux='#4a2a12', bras=bras_('montre','cote'), bouche='sourire', regard=(-0.5,0))
    gard['type'] = 'adulte'
    with collect() as baton:
        hx, hy, hz = gard['mains'][1]
        tube([(hx-0.05, hy-0.03, fz(hx,hy)), (hx+0.03, hy, hz*0.6), (hx, hy, hz+0.55)], [0.035, 0.035, 0.045], bois('baton', '#8a5a2c', '#5a3514'), seg=12)
        torus((hx, hy, hz+0.66), 0.1, 0.03, bois('baton'), rot=(math.pi/2,0,0))
        gemme((hx, hy, hz+0.66), 0.065, '#4dffb0')
    gard['objs'] += list(baton)
    c = explorateur('C', loc=(-2.15,-0.45,fz(-2.15,-0.45)), rot=0.4, scale=1.08, bras=bras_('tient','tient'), bouche='ouvert', regard=(0.5,0))
    d = explorateur('D', loc=(-1.2,0.35,fz(-1.2,0.35)), rot=0.15, scale=1.06, bras=bras_('hanche','montre'), bouche='sourire', regard=(0.4,0.1))
    return {'persos': [d, gard, c], 'fg': list(fg), 'halo': 0.6, 'seuil': 190, 'samples': 72,
            'rayons': [(0.34, 0.20, 0.035, 0.22, (255,250,190)), (0.55, 0.47, 0.06, 0.20, (255,248,200)), (0.72, 0.64, 0.03, 0.18, (240,255,200))],
            'fx': [{'t':'lucioles', 'p':(0, 3, 1.2), 'rx':0.48, 'ry':0.3, 'n':34},
                   {'t':'feuilles', 'p':(0, 0, 3.0), 'n':12},
                   {'t':'lueur', 'p':(float(gard['mains'][1][0]), float(gard['mains'][1][1]), float(gard['mains'][1][2])+0.66), 'r':0.06, 'c':'#4dffb0'}]}
SCENES['jungle'] = jungle

# ─────────────── porte 3 : le volcan et ses creusets ───────────────
def volcan():
    cam_std(f=1.1, tz=1.55)
    sky('#26174f', '#ff7a45', '#3a2030', 0.8, clouds='#7a3b6e', cloud_amount=0.55)
    sun(2.2, '#ffb37a', 22, -55, 4)
    area((3.5, -3.5, 3.0), (0, 0, 0.7), 70, '#a58cff', 3)
    area((-4, -4, 1.5), (0, 0, 0.8), 70, '#ffd2b0', 3)
    area((0.5, -4.5, 3.5), (0, 0, 0.6), 60, '#ffe4d0', 3)
    # sol de basalte fissuré de lave
    sol = mat('basalte', '#3a2f36', color2='#241c22', rough=0.8, nscale=2, bump=1.0, bscale=14)
    nt = sol.node_tree; b = nt.nodes['Principled BSDF']
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 0.8
    nt.links.new(geo.outputs['Position'], vo.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.004; mr.inputs['From Max'].default_value = 0.035
    mr.inputs['To Min'].default_value = 4.0; mr.inputs['To Max'].default_value = 0.0
    nt.links.new(vo.outputs['Distance'], mr.inputs['Value'])
    sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Position'], sx.inputs[0])
    loin = nt.nodes.new('ShaderNodeMapRange'); loin.inputs['From Min'].default_value = 0.6; loin.inputs['From Max'].default_value = 3.0
    nt.links.new(sx.outputs['Y'], loin.inputs['Value'])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'
    nt.links.new(mr.outputs['Result'], mu.inputs[0]); nt.links.new(loin.outputs['Result'], mu.inputs[1])
    b.inputs['Emission Color'].default_value = srgb('#ff5a12')
    nt.links.new(mu.outputs[0], b.inputs['Emission Strength'])
    def fz(x, y):
        return 0.07*nz(x, y, 1.3, 6) + (0.12*abs(nz(x,y,2.5,8)) if y > 3 else 0)
    grid(-22, 22, -6, 24, 300, 260, fz, sol, name='sol')
    # le volcan
    roche = mat('volcan', '#4a2f37', color2='#2b1b24', rough=0.95, nscale=0.6, bump=1.0, bscale=3)
    VX, VY, H, Rb, Rt = 0.9, 19.0, 5.4, 9.5, 1.35
    def rv(t): return Rb + (Rt-Rb)*t**0.62
    prof = [(rv(i/30), H*(i/30)) for i in range(31)]
    o = lathe(prof, roche, loc=(VX, VY, -0.1), seg=160)
    displace(o, 0.45, 1.3, seed=3)
    lave = mat('lave', '#ff7a18', rough=0.4, emit='#ff4a05', emit_s=2.6, color2='#ffb01a', nscale=4)
    sphere((VX, VY, H-0.28), Rt*0.98, lave, scale=(1,1,0.3))
    rr = random.Random(4)
    for a0, L, wob in ((-1.9, 0.85, 0.12), (-1.45, 0.55, -0.1), (-1.2, 1.0, 0.16), (-2.35, 0.45, 0.1)):
        pts, rad = [], []
        for k in range(11):
            t = 1 - L*k/10
            a = a0 + wob*math.sin(k*1.1) + rr.uniform(-.03,.03)
            r = rv(t) + 0.10
            pts.append((VX + math.cos(a)*r, VY + math.sin(a)*r, H*t-0.05))
            rad.append(0.17*(1 - 0.55*k/10) if k else 0.12)
        tube(pts, rad, lave, seg=10)
    fumee = mat('fumee', '#8a6a86', rough=1.0, emit='#6a3f66', emit_s=0.35)
    feu = mat('fumee_b', '#d9855f', rough=1.0, emit='#ff6a2a', emit_s=0.6)
    for k,(dx,dz,r,m_) in enumerate(((0,0.45,0.85,feu), (0.5,1.15,0.95,fumee), (1.4,1.6,1.15,fumee), (2.6,1.95,1.3,fumee))):
        parts = [sphere((VX+dx+rr.uniform(-.6,.6)*r, VY+rr.uniform(-.4,.4), H+dz+rr.uniform(-.4,.4)*r), r*rr.uniform(.45,.75), m_) for _ in range(9)]
        fuse(parts, m_, voxel=0.12, smooth=3)
    rm = mat('roche_noire', '#3a2b34', color2='#21171d', rough=0.85, nscale=3, bump=1.0, bscale=10)
    for i,(x,y,r) in enumerate(((-4.3,1.2,0.75), (4.4,0.9,0.8), (-3.6,3.4,1.0), (4.0,3.8,1.1), (-6.0,6.0,1.6), (6.2,6.5,1.8), (-2.2,7.5,0.6), (2.8,8.0,0.7), (-4.0,-1.4,0.35), (4.1,-1.6,0.4))):
        rock((x,y,r*0.3), r, rm, scale=(1,1,1.1), seed=i+30, rough=0.55, flat=True)
    # les trois creusets numérotés sur leurs piédestaux
    pierre = mat('pierre_clair', '#8d7b78', color2='#5f4f55', rough=0.8, nscale=4, bump=0.8, bscale=16)
    creuset = mat('creuset', '#56504f', rough=0.5, metal=0.6, color2='#3b3230', nscale=6, bump=0.4)
    chiffre = mat('chiffre', '#ffd23a', rough=0.3, metal=0.8, emit='#ffae1f', emit_s=0.8)
    fxs = []
    for i,(x,y,col,em) in enumerate(((-0.95,0.25,'#6fd8ff',2.2), (0.35,0.55,'#ff7a1a',4.0), (1.65,0.25,'#d9d2ff',1.2))):
        cyl((x,y,0.2), 0.42, 0.36, 0.4, pierre, bevel=0.04, seg=9)
        cyl((x,y,0.43), 0.45, 0.45, 0.09, pierre, bevel=0.025, seg=9)
        lathe([(0.02,0.0),(0.2,0.01),(0.29,0.1),(0.31,0.24),(0.27,0.38),(0.3,0.43)], creuset, loc=(x,y,0.48), solid=0.035)
        torus((x,y,0.91), 0.3, 0.026, creuset)
        for sx_ in (-1,1): torus((x+sx_*0.34,y,0.78), 0.065, 0.02, creuset, rot=(math.pi/2,0,0))
        # couvercle légèrement soulevé : on voit la lueur, jamais l'état du contenu
        lm = mat('lueur%d'%i, col, rough=0.3, emit=col, emit_s=em)
        torus((x,y,0.925), 0.262, 0.012, lm)
        lathe([(0.315,0.95),(0.28,1.0),(0.17,1.06),(0.02,1.08)], creuset, loc=(x,y,0.0), solid=0.02)
        torus((x,y,0.955), 0.308, 0.018, creuset)
        sphere((x,y,1.11), 0.05, creuset)
        point((x,y-0.38,0.95), 4 if i==1 else 2.5, col, 0.15)
        texte(str(i+1), (x, y-0.43, 0.2), 0.3, chiffre, extrude=0.025)
        fxs.append({'t':'eclats', 'p':(x, y, 0.98), 'rx':0.035, 'ry':0.035, 'n':6, 'c':col})
        fxs.append({'t':'lueur', 'p':(x, y-0.3, 0.93), 'r':0.055, 'c':col})
    # thermomètres posés contre les creusets
    verre = mat('verre_thermo', '#eaf6ff', rough=0.05, trans=0.95, ior=1.45)
    rouge = mat('alcool_rouge', '#e8232a', rough=0.2, emit='#e8232a', emit_s=0.5)
    for k,(x,y,lean,hh) in enumerate(((-1.22,0.1,-0.22,0.45), (0.66,0.36,0.24,0.62), (1.95,0.1,0.22,0.52))):
        p0 = V(x, y, 0.86); p1 = p0 + V(lean, -0.02, hh)
        tube([p0, p1], 0.028, verre, seg=12)
        tube([p0, p0.lerp(p1, (0.18, 0.92, 0.5)[k])], 0.011, rouge, seg=8)
        sphere(p0, 0.045, rouge)
    # grimoire ouvert
    cuir = mat('cuir', '#7a2f2a', rough=0.55, bump=0.5, bscale=30)
    page = mat('page', '#f4e3b8', rough=0.8, color2='#e4c88a', nscale=4)
    cyl((-1.72,-0.8,0.16), 0.34, 0.3, 0.32, pierre, bevel=0.04, seg=7)
    with collect() as G:
        for sx_ in (-1,1):
            box((sx_*0.19, 0, 0.0), (0.38, 0.5, 0.05), cuir, rot=(0, -sx_*0.14, 0), bevel=0.012)
            box((sx_*0.175, 0, 0.045), (0.33, 0.45, 0.05), page, rot=(0, -sx_*0.14, 0), bevel=0.012)
            for l in range(7):
                box((sx_*0.175, 0.15-l*0.05, 0.078), (0.24, 0.012, 0.004), mat('encre', '#5a3a2a', rough=0.7), rot=(0, -sx_*0.14, 0), bevel=0)
    group(list(G), (-1.72,-0.8,0.36), (0.35, 0, 0.25))
    a = explorateur('A', loc=(-2.85,0.15,fz(-2.85,0.15)), rot=0.45, scale=1.08, bras=bras_('hanche','montre'), bouche='ouvert', regard=(0.6,0))
    b = explorateur('B', loc=(2.95,-0.1,fz(2.95,-0.1)), rot=-0.45, scale=1.08, bras=bras_('front','bas'), bouche='sourire', regard=(-0.6,0))
    return {'persos': [a, b], 'expo': 0.4, 'halo': 0.7, 'seuil': 190, 'sat': 1.12,
            'fx': fxs + [{'t':'braises', 'p':(0.0, 4.0, 0.0), 'rx':0.5, 'n':55, 'c':'#ff8a2a'},
                         {'t':'fumee', 'p':(VX+0.3, VY, H+0.4), 'n':9},
                         {'t':'lueur', 'p':(VX, VY-1.0, H), 'r':0.13, 'c':'#ff6a1a'}]}
SCENES['volcan'] = volcan

# ─────────────── porte 4 : la grotte aux deux flacons ───────────────
def flacon(x, y, z, couleur, nom):
    verre = mat('verre_flacon', '#f2fbff', rough=0.02, trans=1.0, ior=1.12)
    liq = mat('liq_'+nom, couleur, rough=0.08, emit=couleur, emit_s=0.9)
    lathe([(0.02,0.0),(0.25,0.0),(0.29,0.04),(0.27,0.1),(0.11,0.44),(0.095,0.6),(0.125,0.63),(0.12,0.66),(0.09,0.66)], verre, loc=(x,y,z), solid=0.012)
    lathe([(0.001,0.02),(0.23,0.02),(0.265,0.05),(0.248,0.10),(0.165,0.30),(0.001,0.30)], liq, loc=(x,y,z))
    cyl((x,y,z+0.69), 0.085, 0.1, 0.11, mat('liege', '#b98a55', rough=0.9, bump=1.0, bscale=50), bevel=0.012)
    torus((x,y,z+0.56), 0.102, 0.016, mat('ruban_fl_'+nom, couleur, rough=0.4))
    point((x, y-0.05, z+0.2), 5, couleur, 0.1)

def grotte():
    cam_std(f=1.1, tz=1.55)
    sky('#0b1440', '#3f6fc0', '#102040', 0.7, stars=True)
    sun(1.1, '#9cc4ff', 45, -40, 3)
    area((-3.5, -3.5, 2.6), (0, 0, 0.7), 80, '#bfe4ff', 3)
    area((4.0, -2.5, 1.5), (0.5, 0, 0.8), 55, '#ffb877', 2)
    area((0, 6.5, 2.5), (0, 2, 0.6), 200, '#6fc8ff', 3)
    def fz(x, y): return 0.05*nz(x, y, 1.4, 12) + (0.05*abs(nz(x,y,0.7,14)) if y > 2 else 0)
    glace_sol = mat('sol_glace', '#8fb6d8', color2='#d9eefb', rough=0.14, nscale=0.9, bump=0.25, bscale=7, spec=0.7)
    grid(-14, 14, -6, 12, 260, 220, fz, glace_sol, name='sol')
    paroi = mat('paroi', '#2c4a78', color2='#4f7fb0', rough=0.5, nscale=1.0, bump=1.0, bscale=5)
    rr = random.Random(21)
    # parois autour d'une ouverture sur la nuit
    for i in range(70):
        a = rr.uniform(0, math.pi)
        d = rr.uniform(1.0, 2.6)
        x = math.cos(a)*(3.6+d) + rr.uniform(-.3,.3); z = math.sin(a)*(2.6+d*0.9) - 0.2
        rock((x, rr.uniform(6.5, 9.0), z), rr.uniform(0.8, 1.45), paroi, seed=i+80, rough=0.6, flat=True)
    for i,(x,y,r) in enumerate(((-5.0,1.5,1.4), (5.1,1.3,1.5), (-4.9,4.0,1.6), (5.0,3.8,1.6), (-5.4,-0.6,1.0), (5.5,-0.7,1.0), (-4.4,2.8,0.8), (4.3,2.6,0.8))):
        rock((x,y,r*0.55), r, paroi, scale=(1,1,1.5), seed=i+140, rough=0.6, flat=True)
    glacon = mat('glacon', '#bfe6ff', rough=0.12, trans=0.75, ior=1.31, emit='#4fb4ff', emit_s=0.12, bump=0.5, bscale=9)
    def stala(x, y, z, L, r, bas=True):
        d = -1 if bas else 1
        parts = [cyl((x,y,z+d*L/2), r if not bas else 0.008, 0.008 if not bas else r, L, glacon, seg=9)]
    for i in range(46):
        x = rr.uniform(-6, 6); y = rr.uniform(1.0, 7.0)
        zt = 3.6 + (y-1.0)*0.12 - 0.02*x*x + rr.uniform(-.15,.25)
        L = rr.uniform(0.35, 1.2)
        stala(x, y, zt, L, L*0.14, True)
    for i,(x,y,L) in enumerate(((-3.6,0.8,1.0), (-3.2,1.4,0.6), (3.7,0.9,1.15), (3.1,1.6,0.7), (-2.4,4.5,1.2), (2.5,4.8,1.4), (-0.9,6.0,0.8), (1.1,6.4,0.9))):
        stala(x, y, 0, L, L*0.18, False)
    for i,(x,y,col,n) in enumerate(((-3.9,2.2,'#39d6ff',7), (4.0,2.0,'#c07bff',7), (-2.0,6.2,'#4dffc0',5), (2.4,6.0,'#39d6ff',5))):
        for k in range(n):
            gemme((x+rr.uniform(-.35,.35), y+rr.uniform(-.25,.25), rr.uniform(0.05,0.3)), rr.uniform(0.08,0.2), col, rot=(rr.uniform(-.6,.6), rr.uniform(-.6,.6), rr.uniform(0,3)))
        point((x, y-0.3, 0.6), 22, col, 0.2)
    # deux flacons sur leurs blocs de glace
    bloc = mat('bloc_glace', '#a9d6f5', rough=0.08, trans=0.55, ior=1.31, emit='#3f9fe0', emit_s=0.08)
    for x, col, nom in ((-0.62, '#1478ff', 'bleu'), (0.68, '#ff2a3c', 'rouge')):
        box((x, 0.25, 0.28), (0.66, 0.62, 0.56), bloc, rot=(0,0,0.08*(1 if x<0 else -1)), bevel=0.07, smooth=True)
        cyl((x, 0.25, 0.575), 0.34, 0.34, 0.04, mat('neige', '#f4faff', rough=0.8, bump=0.6, bscale=30, sss=0.1), bevel=0.015)
        flacon(x, 0.25, 0.595, col, nom)
    lanterne((-1.75, -0.75, 0.0), e=16, s=1.25)
    sorc = perso('sorcier', loc=(2.15,0.1,fz(2.15,0.1)), rot=-0.35, scale=1.28, peau='clair', cheveux='#e8e8e8', coupe='long', haut='#3b2f8f', robe=True,
                 chapeau='sorcier', chapeau_col='#2e2a7a', barbe='#f4f4f4', yeux='#2f6fb0', bras=bras_('montre','cote'), bouche='sourire', regard=(-0.5,0))
    sorc['type'] = 'adulte'
    with collect() as baton:
        hx, hy, hz = sorc['mains'][1]
        tube([(hx-0.04, hy-0.03, 0.02), (hx+0.03, hy, hz*0.6), (hx, hy, hz+0.5)], [0.035, 0.033, 0.045], bois('baton_s', '#5a3a6a', '#35204a'), seg=12)
        gemme((hx, hy, hz+0.66), 0.11, '#57c8ff')
        point((hx-0.1, hy-0.3, hz+0.66), 14, '#57c8ff', 0.1)
    sorc['objs'] += list(baton)
    d = explorateur('D', loc=(-2.65,0.0,fz(-2.65,0.0)), rot=0.42, scale=1.08, bras=bras_('tient','tient'), bouche='ouvert', regard=(0.55,0))
    a = explorateur('A', loc=(-1.75,0.75,fz(-1.75,0.75)), rot=0.25, scale=1.05, bras=bras_('bas','montre'), bouche='sourire', regard=(0.4,0))
    g = sorc['mains'][1]
    return {'persos': [a, sorc, d], 'halo': 0.8, 'seuil': 180, 'sat': 1.1,
            'fx': [{'t':'neige', 'p':(0,0,0), 'n':80},
                   {'t':'brume', 'p':(0, 1.0, 0.0), 'n':7},
                   {'t':'lueur', 'p':(-0.62,0.2,0.82), 'r':0.085, 'c':'#2f8cff'},
                   {'t':'lueur', 'p':(0.68,0.2,0.82), 'r':0.085, 'c':'#ff4455'},
                   {'t':'lueur', 'p':(-1.75,-0.75,0.15), 'r':0.09, 'c':'#ffa445'},
                   {'t':'lueur', 'p':(float(g[0]), float(g[1]), float(g[2])+0.66), 'r':0.08, 'c':'#57c8ff'},
                   {'t':'eclats', 'p':(0, 3, 1.0), 'rx':0.48, 'ry':0.4, 'n':26, 'c':'#bfefff'}]}
SCENES['grotte'] = grotte

# ─────────────── porte 5 : la crique du trésor ───────────────
def falaise(rr, cote, seed):
    roche = mat('falaise', '#a8714a', color2='#70452f', rough=0.9, nscale=1.0, bump=1.0, bscale=4)
    herbe = mat('herbe_f', '#4f8f35', color2='#8abf48', rough=0.9, nscale=3, bump=0.8, bscale=20)
    for i,(x,y,r,h) in enumerate(((6.4,4.0,2.0,1.5), (5.8,7.5,2.0,1.8), (7.6,11.0,2.8,1.6), (5.0,1.6,0.9,1.2))):
        rock((cote*x, y, r*h*0.45), r, roche, scale=(1,1,h), seed=seed+i, rough=0.55, flat=True)
        rock((cote*x, y, r*h*1.25), r*0.75, herbe, scale=(1.1,1.1,0.35), seed=seed+i+7, rough=0.35)

def balance(x, y, z, s=1.0):
    with collect() as L:
        lai = mat('laiton', '#e0ad45', rough=0.3, metal=1)
        cyl((0,0,0.03), 0.2, 0.18, 0.06, lai, bevel=0.012)
        cyl((0,0,0.3), 0.028, 0.022, 0.52, lai)
        sphere((0,0,0.59), 0.045, lai)
        tube([(-0.36,0,0.56), (0,0,0.57), (0.36,0,0.56)], 0.018, lai, seg=8, smoothpath=False)
        for sx in (-1,1):
            for a in (0.5, 2.6, 4.7):
                tube([(sx*0.36,0,0.56), (sx*0.36+math.cos(a)*0.14, math.sin(a)*0.14, 0.27)], 0.005, lai, seg=5)
            lathe([(0.001,0.245),(0.1,0.25),(0.165,0.29)], lai, loc=(sx*0.36,0,0), solid=0.01)
        piece((-0.36,0,0.285), 0.06); piece((-0.34,0.02,0.31), 0.06, rot=(0.2,0.1,0)); piece((0.36,0,0.285), 0.06)
    return group(list(L), (x,y,z), (0,0,0.1), (s,)*3)

def eprouvette(x, y, z, s=1.0):
    with collect() as L:
        verre = mat('verre_eprouv', '#eef9ff', rough=0.02, trans=1.0, ior=1.1)
        eau = mat('eau_eprouv', '#37b6ff', rough=0.05, emit='#1a8fe0', emit_s=0.45)
        cyl((0,0,0.02), 0.13, 0.11, 0.045, mat('socle_ep', '#2f6fb0', rough=0.3), bevel=0.012, seg=8)
        lathe([(0.001,0.045),(0.078,0.05),(0.078,0.66),(0.092,0.69)], verre, solid=0.009)
        cyl((0,0,0.21), 0.064, 0.064, 0.31, eau)
        for i in range(12):
            box((0, -0.08, 0.11 + i*0.045), (0.035 if i%5 else 0.06, 0.004, 0.006), mat('grad', '#1a2a3a'), bevel=0)
        piece((0,0,0.11), 0.05, rot=(1.2,0.2,0))
    return group(list(L), (x,y,z), (0,0,0), (s,)*3)

def aimant(loc, s=1.0, rot=(0,0,0)):
    with collect() as L:
        r = mat('aimant_rouge', '#e3302b', rough=0.3, coat=0.4)
        fe = mat('pole', '#d5dbe2', rough=0.25, metal=1)
        tube([(math.cos(a)*0.15, 0, math.sin(a)*0.15) for a in [math.pi*i/20 for i in range(21)]], 0.058, r, seg=14, smoothpath=False)
        for sx in (-1,1):
            tube([(sx*0.15,0,0.0), (sx*0.15,0,-0.11)], 0.058, r, seg=14)
            tube([(sx*0.15,0,-0.11), (sx*0.15,0,-0.2)], 0.059, fe, seg=14)
    return group(list(L), loc, rot, (s,)*3)

def crique():
    cam_std(f=1.1)
    sky('#3a6fd0', '#ffd59a', '#c58a5a', 0.95, clouds='#ffc0a0', cloud_amount=0.5)
    sun(3.8, '#ffce85', 24, 52, 3)
    area((-4, -3.5, 2.0), (0, 0, 0.8), 55, '#a9c8ff', 3)
    rr = random.Random(31)
    def fz(x, y):
        z = 0.055*nz(x, y, 1.5, 22) + 0.01*math.sin(y*8 + nz(x,y,0.8,23)*5)
        if y > 2.2: z -= (y-2.2)*0.11
        return z
    sable(-16, 16, -6, 7, fz, '#f0c987', '#d29a55')
    mer(2.0, 70, z=-0.06, x=60, proche='#35c9b8', loin='#14639a', seed=9)
    ecume(lambda x: 2.75 + 0.25*math.sin(x*1.1+1) + 0.2*nz(x,0,1.2,25), -10, 10, -0.04)
    falaise(rr, -1, 50); falaise(rr, 1, 70)
    rock((1.8, 38, 0), 4.5, mat('ile_loin', '#7a5a62', rough=0.9, color2='#5a4a62', nscale=0.4), scale=(1.5,1,0.55), seed=19, flat=True)
    cailloux(120, -5, 5, -3.5, 2.0, fz, color='#c9a47a')
    etoile((-2.9,-1.9,fz(-2.9,-1.9)), 0.15, 0.6); coquillage((2.7,-2.1,fz(2.7,-2.1)), 0.13, 1.0)
    # le coffre et l'or
    coffre((0.0, 0.45, fz(0,0.45)-0.02), 1.3)
    tas_pieces((-0.9, 0.05, fz(-0.9,0.05)), 0.3, 0.2, 0.1, 46, seed=8)
    tas_pieces((0.95, 0.0, fz(0.95,0.0)), 0.3, 0.2, 0.09, 40, seed=12)
    for i,(x,y) in enumerate(((-0.35,-0.75), (0.1,-0.95), (0.55,-0.7), (-0.75,-1.15), (0.9,-1.2), (0.25,-1.45))):
        piece((x, y, fz(x,y)+0.03), 0.095, rot=(0.25*math.sin(i*2), 0.2*math.cos(i), i))
    cyl((-1.65,-0.35,0.14), 0.27, 0.3, 0.3, bois('billot', '#8a5a2c', '#5a3514'), bevel=0.02)
    balance(-1.65, -0.35, 0.29, 1.0)
    cyl((1.7,-0.45,0.11), 0.24, 0.27, 0.24, bois('billot'), bevel=0.02)
    eprouvette(1.7, -0.45, 0.23, 1.15)
    aimant((1.15,-1.3,fz(1.15,-1.3)+0.07), 1.1, rot=(-1.3,0,0.5))
    palmier(-4.3, 2.4, -0.1, h=3.2, pente=0.8, seed=14)
    palmier(4.5, 2.2, -0.1, h=3.1, pente=-0.85, seed=17)
    with collect() as fg:
        buisson(-3.4, -2.35, 0.05, r=0.68, n=20, seed=40)
        buisson(3.45, -2.3, 0.05, r=0.7, n=20, seed=41, i=1)
        for k,(x,y,z) in enumerate(((-3.0,-2.7,0.52), (3.0,-2.65,0.5), (2.75,-2.8,0.32))):
            fleur((x,y,z), 0.075, ['#ff5d8f','#ffd23a','#ff7a3d'][k])
    b = explorateur('B', loc=(-2.7,0.15,fz(-2.7,0.15)), rot=0.4, scale=1.08, bras=bras_('hanche','montre'), bouche='ouvert', regard=(0.6,0))
    c = explorateur('C', loc=(2.75,0.1,fz(2.75,0.1)), rot=-0.4, scale=1.08, bras=bras_('montre','bas'), bouche='sourire', regard=(-0.6,0))
    d = explorateur('D', loc=(1.45,1.35,fz(1.45,1.35)), rot=-0.2, scale=1.08, bras=bras_('salut','tient'), bouche='ouvert', regard=(-0.3,0))
    p = perroquet((-0.3,0.45,fz(0,0.45)+1.05), rot=0.25, scale=0.95); p['type'] = 'oiseau'
    return {'persos': [d, b, c, p], 'fg': list(fg), 'halo': 0.6, 'seuil': 205, 'sat': 1.12,
            'fx': [{'t':'scintille', 'p':(0.0, 10.0, -0.05), 'rx':0.45, 'ry':0.06, 'n':40},
                   {'t':'eclats', 'p':(-0.9,0.0,0.15), 'rx':0.055, 'ry':0.04, 'n':8, 'c':'#fff2b0'},
                   {'t':'eclats', 'p':(0.95,0.0,0.15), 'rx':0.055, 'ry':0.04, 'n':8, 'c':'#fff2b0'},
                   {'t':'eclats', 'p':(0.0,0.1,0.5), 'rx':0.09, 'ry':0.1, 'n':9, 'c':'#fff2b0'},
                   {'t':'mouettes', 'p':(1.0, 9.0, 3.2), 'n':2}]}
SCENES['crique'] = crique

# ─────────────── accueil : l'île aux sciences ───────────────
def ile(x, y, s=1.0):
    vert_i = mat('ile_vert', '#2f8a46', color2='#86bf4e', rough=0.9, nscale=0.45, bump=1.0, bscale=3)
    sab = mat('ile_sable', '#efd096', rough=0.9)
    roc = mat('ile_roc', '#7d5a52', color2='#4f3a42', rough=0.95, nscale=0.5, bump=1.0, bscale=3)
    sphere((x, y, -0.35), 7.0*s, sab, scale=(1.25, 0.8, 0.09))
    for i,(dx,dy,r,h) in enumerate(((-3.4,0,2.3,0.55), (-0.8,0.6,3.0,0.7), (2.6,0.2,2.6,0.55), (4.8,-0.5,1.5,0.5), (-5.2,-0.3,1.4,0.45))):
        rock((x+dx*s, y+dy*s, 0.2), r*s, vert_i, scale=(1,0.85,h), seed=i+200, rough=0.45)
    lathe([(3.0*s,0.0),(1.9*s,1.6*s),(1.1*s,3.1*s),(0.55*s,3.9*s)], roc, loc=(x+0.4*s, y+1.8*s, 0), seg=40)
    sphere((x+0.4*s, y+1.8*s, 3.82*s), 0.55*s, mat('lave_ile', '#ff7a18', emit='#ff5a0a', emit_s=4), scale=(1,1,0.35))
    for k,(dx,dz,r) in enumerate(((0.3,4.4,0.45), (0.8,5.0,0.6), (1.6,5.45,0.75))):
        sphere((x+dx*s, y+1.8*s, dz*s), r*s, mat('fumee_ile', '#e6dbe2', rough=1, emit='#d9c6d2', emit_s=0.25))
    rr = random.Random(77)
    for i in range(16):
        px = x + rr.uniform(-6.6, 6.6)*s; py = y - rr.uniform(3.2, 5.2)*s*(1 - abs(px-x)/(11*s))
        palmier(px, py, -0.1, h=rr.uniform(1.0, 1.9)*s, pente=rr.uniform(-.5,.5)*s, seed=i+300, nb=8)

def accueil():
    camera((0, -7.5, 2.15), (0, 0, 1.72), lens=33, fstop=1.6, focus=(0.8,0,0.9))
    sky('#2a74d8', '#ffdfae', '#8fbfc0', 0.95, clouds='#fff4e6', cloud_amount=0.55)
    sun(3.8, '#ffdfa8', 28, 50, 3)
    area((-4, -3.5, 2.2), (0, 0, 0.8), 55, '#a9d2ff', 3)
    def fz(x, y):
        z = 0.06*nz(x, y, 1.5, 32) + 0.01*math.sin(y*8 + nz(x,y,0.8,33)*5)
        if y > 1.3: z -= (y-1.3)*0.13
        return z
    sable(-16, 16, -6, 5, fz)
    mer(1.2, 80, z=-0.07, x=70, proche='#2fc9bd', loin='#0d5f96', seed=11)
    ecume(lambda x: 1.85 + 0.25*math.sin(x*1.2+2) + 0.2*nz(x,0,1.2,35), -10, 10, -0.05)
    ile(-8.5, 36, 1.15)
    navire((3.4, 9.5, -0.3), rot=(0.0, 0.0, -0.5), s=1.0)
    cailloux(140, -5, 5, -3.5, 1.2, fz)
    etoile((-3.0,-1.9,fz(-3.0,-1.9)), 0.17, 0.5); coquillage((-1.2,-2.1,fz(-1.2,-2.1)), 0.13, 0.6); coquillage((3.3,-1.6,fz(3.3,-1.6)), 0.1, 2.2)
    # croix au trésor dans le sable
    for a_ in (0.75, -0.75):
        box((-0.95, -0.5, fz(-0.95,-0.5)+0.015), (0.62, 0.11, 0.03), mat('croix', '#d63a2a', rough=0.7), rot=(0,0,a_), bevel=0.012)
    coffre((-2.35, 0.55, fz(-2.35,0.55)-0.06), 0.72, rot=0.45, ouvert=True)
    tas_pieces((-2.35, 0.55, fz(-2.35,0.55)+0.22), 0.26, 0.16, 0.12, 60, seed=44, r=0.052)
    palmier(-4.4, 1.0, -0.05, h=3.3, pente=0.55, seed=24)
    palmier(4.6, 0.8, -0.05, h=3.5, pente=-0.6, seed=29)
    with collect() as fg:
        buisson(-3.6, -2.35, 0.0, r=0.75, n=22, seed=50)
        buisson(3.75, -2.25, 0.0, r=0.8, n=22, seed=51, i=1)
        for k,(x,y,z) in enumerate(((-3.15,-2.7,0.5), (3.25,-2.6,0.5), (3.0,-2.75,0.3))):
            fleur((x,y,z), 0.08, ['#ff5d8f','#ffd23a','#ff7a3d'][k])
    a = explorateur('A', loc=(0.25,-0.35,fz(0.25,-0.35)), rot=0.15, scale=1.14, bras=bras_('hanche','salut'), bouche='ouvert')
    b = explorateur('B', loc=(1.15,0.15,fz(1.15,0.15)), rot=0.0, scale=1.16, bras=bras_('tient','tient'), bouche='sourire', regard=(-0.3,-0.4))
    c = explorateur('C', loc=(2.05,-0.4,fz(2.05,-0.4)), rot=-0.15, scale=1.12, bras=bras_('tient','front'), bouche='sourire', regard=(-0.3,0))
    d = explorateur('D', loc=(2.95,0.1,fz(2.95,0.1)), rot=-0.3, scale=1.12, bras=bras_('haut','hanche'), bouche='ouvert', regard=(-0.3,0))
    # la carte au trésor, dans les mains de B
    with collect() as carte:
        parch = mat('parchemin_c', '#f1d9a0', color2='#dcb774', rough=0.85, nscale=5, bump=0.3)
        box((0,0,0), (0.52, 0.012, 0.36), parch, bevel=0.004)
        for sx_ in (-1,1): cyl((sx_*0.27,0,0), 0.028, 0.028, 0.4, parch, bevel=0.006)
        rouge = mat('encre_r', '#c8321f', rough=0.6)
        for a_ in (0.75,-0.75): box((0.12,-0.01,-0.06), (0.1,0.004,0.022), rouge, rot=(0,a_,0), bevel=0)
        for k in range(8): sphere((-0.18+k*0.038, -0.009, 0.07 - 0.015*k - 0.03*math.sin(k)), 0.011, mat('encre_n', '#5a3a1a'), scale=(1,0.3,1), seg=8)
    m0, m1 = b['mains']
    cm = (m0+m1)/2
    g = group(list(carte), (cm.x, cm.y-0.06, cm.z+0.05), (-0.25, 0, 0.0))
    b['objs'] += list(carte) + [g]
    p = perroquet((-0.8, -0.25, 1.38), rot=0.4, scale=0.82); p['type'] = 'oiseau_vol'
    return {'persos': [b, d, a, c, p], 'fg': list(fg), 'halo': 0.55, 'seuil': 212, 'sat': 1.13,
            'fx': [{'t':'scintille', 'p':(-1.0, 12.0, -0.06), 'rx':0.45, 'ry':0.06, 'n':50},
                   {'t':'mouettes', 'p':(-2.0, 14.0, 6.0), 'n':4},
                   {'t':'eclats', 'p':(-2.35,0.55,0.5), 'rx':0.05, 'ry':0.07, 'n':10, 'c':'#fff2b0'}]}
SCENES['accueil'] = accueil

# ─────────────── attente : le navire prêt à partir ───────────────
def attente():
    camera((0, -7.5, 2.3), (0, 0, 1.75), lens=34, fstop=1.6, focus=(0,0,0.9))
    sky('#4b5fc0', '#ffc489', '#7f9fb8', 0.95, clouds='#ffd9c8', cloud_amount=0.55)
    sun(3.4, '#ffc98a', 16, 55, 4)
    area((-4, -3.5, 2.5), (0, 0, 0.8), 65, '#b9ccff', 3)
    mer(-7, 80, z=-0.55, x=70, proche='#1f8f9e', loin='#1d4f86', seed=13, vague=0.11)
    ile(9.0, 48, 1.2)
    planche = bois('planche_q', '#9b6a3a', '#6b4320'); pieu = bois('pieu', '#6e4522', '#452a14')
    rr = random.Random(61)
    for i in range(26):
        y = -3.4 + i*0.2
        box((rr.uniform(-.03,.03), y, -0.04 + rr.uniform(-.008,.008)), (8.6, 0.185, 0.08), planche, rot=(0,0,rr.uniform(-.008,.008)), bevel=0.012)
    for x in (-4.3, -2.6, -0.9, 0.9, 2.6, 4.3):
        for y in (-3.3, 1.75):
            cyl((x, y, -0.35), 0.11, 0.11, 0.95 if y > 0 else 0.6, pieu, bevel=0.02)
    for x0, x1 in ((-4.3,-2.6), (-2.6,-0.9), (2.6,4.3)):
        corde([(x0,1.75,0.09), ((x0+x1)/2,1.75,-0.09), (x1,1.75,0.09)], 0.025)
    navire((0.7, 5.6, -0.65), rot=(0, 0, 0.12), s=1.12)
    tonneau((-3.3, 0.9, 0.0), 0.95); tonneau((-3.75, 0.4, 0.0), 0.8)
    caisse((3.35, 0.9, 0.0), 0.65, rot=0.4); caisse((3.8, 0.2, 0.0), 0.5, rot=-0.2); caisse((3.45, 0.85, 0.53), 0.42, rot=0.1)
    lanterne((-2.5, 0.9, 0.0), e=18, s=1.3)
    torus((2.4, 0.3, 0.06), 0.24, 0.05, mat('rouleau', '#b08a52', rough=0.9, bump=0.8, bscale=80))
    torus((2.4, 0.3, 0.13), 0.19, 0.05, mat('rouleau', '#b08a52'))
    a = explorateur('A', loc=(-2.05,-0.4,0), rot=0.3, scale=1.12, bras=bras_('hanche','montre'), bouche='ouvert', regard=(0.4,0.2))
    b = explorateur('B', loc=(-0.85,0.15,0), rot=0.1, scale=1.1, bras=bras_('bas','front'), bouche='sourire')
    c = explorateur('C', loc=(0.6,-0.25,0), rot=-0.1, scale=1.1, bras=bras_('tient','tient'), bouche='sourire')
    d = explorateur('D', loc=(1.85,-0.45,0), rot=-0.3, scale=1.12, bras=bras_('salut','bas'), bouche='ouvert', regard=(-0.3,0))
    p = perroquet((-3.3, 0.9, 0.64), rot=0.35, scale=1.0); p['type'] = 'oiseau'
    return {'persos': [b, c, a, d, p], 'halo': 0.65, 'seuil': 200, 'sat': 1.12,
            'fx': [{'t':'scintille', 'p':(0, 11.0, -0.55), 'rx':0.48, 'ry':0.09, 'n':54},
                   {'t':'mouettes', 'p':(-3.0, 9.0, 4.0), 'n':4},
                   {'t':'lueur', 'p':(-2.5,0.9,0.17), 'r':0.08, 'c':'#ffa445'}]}
SCENES['attente'] = attente

# ─────────────── victoire : le trésor ───────────────
def victoire():
    camera((0, -7.5, 2.25), (0, 0, 1.55), lens=34, fstop=1.6, focus=(0,0,0.9))
    sky('#3b2a86', '#ffb35c', '#a5684a', 0.9, clouds='#ff9fa8', cloud_amount=0.55)
    sun(2.8, '#ffc178', 22, 45, 3)
    area((-4, -3.5, 2.5), (0, 0, 0.8), 70, '#c4b0ff', 3)
    area((0, -3.0, 3.6), (0, 0, 0.8), 45, '#fff0d0', 2)
    rr = random.Random(91)
    def fz(x, y):
        z = 0.055*nz(x, y, 1.5, 42)
        if y > 2.4: z -= (y-2.4)*0.11
        return z
    sable(-16, 16, -6, 7, fz, '#f0c480', '#cf934e')
    mer(2.0, 70, z=-0.06, x=60, proche='#2fb0ad', loin='#2a4f8f', seed=15)
    falaise(rr, -1, 90); falaise(rr, 1, 110)
    cz = fz(0,0.5)-0.02
    coffre((0.0, 0.55, cz), 1.55, ouvert=True)
    tas_pieces((0.0, 0.55, cz+0.52), 0.48, 0.26, 0.4, 420, seed=5, r=0.062)
    tas_pieces((0.0, -0.3, cz+0.02), 0.95, 0.42, 0.28, 300, seed=6, r=0.064)
    tas_pieces((-1.45, -0.2, fz(-1.45,-.2)), 0.35, 0.25, 0.12, 60, seed=7)
    tas_pieces((1.5, -0.15, fz(1.5,-.15)), 0.35, 0.25, 0.12, 60, seed=9)
    for i,(x,y,z,col) in enumerate(((-0.45,0.3,1.3,'#ff2d55'), (0.35,0.25,1.34,'#22c8ff'), (0.05,0.45,1.48,'#37e06a'), (-0.7,-0.3,0.3,'#b86bff'), (0.75,-0.4,0.28,'#ff2d55'), (0.2,-0.55,0.25,'#22c8ff'))):
        gemme((x,y,cz+z), 0.11, col, rot=(0.3*i, 0.2, i))
    point((0, 0.35, cz+1.55), 45, '#ffcf55', 0.25)
    for i in range(34):
        x, z = rr.gauss(0, 0.9), 1.5 + abs(rr.gauss(0, 0.6))
        piece((x, rr.uniform(0.0, 0.9), z), 0.062, rot=(rr.uniform(0,3), rr.uniform(0,3), rr.uniform(0,3)))
    palmier(-4.4, 2.0, -0.1, h=3.4, pente=0.7, seed=64); palmier(4.5, 1.9, -0.1, h=3.3, pente=-0.75, seed=67)
    a = explorateur('A', loc=(-2.45,-0.25,fz(-2.45,-.25)+0.18), rot=0.25, scale=1.12, bras=bras_('haut','haut'), bouche='ouvert',
                    jambes=[[(-0.072,0,0.70),(-0.17,-0.03,0.47),(-0.27,0.07,0.27)], [(0.072,0,0.70),(0.125,-0.12,0.48),(0.12,0.05,0.23)]])
    b = explorateur('B', loc=(-1.45,0.75,fz(-1.45,.75)+0.1), rot=0.15, scale=1.1, bras=bras_('salut','haut'), bouche='ouvert')
    c = explorateur('C', loc=(1.45,0.75,fz(1.45,.75)+0.1), rot=-0.15, scale=1.1, bras=bras_('haut','salut'), bouche='ouvert')
    d = explorateur('D', loc=(2.45,-0.25,fz(2.45,-.25)+0.18), rot=-0.25, scale=1.12, bras=bras_('haut','haut'), bouche='ouvert',
                    jambes=[[(-0.072,0,0.70),(-0.125,-0.12,0.48),(-0.12,0.05,0.23)], [(0.072,0,0.70),(0.17,-0.03,0.47),(0.27,0.07,0.27)]])
    for q in (a,b,c,d): q['type'] = 'saute'
    p = perroquet((0.55, 0.0, 2.25), rot=-0.3, scale=0.85); p['type'] = 'oiseau_vol'
    return {'persos': [b, c, a, d, p], 'halo': 0.9, 'seuil': 182, 'sat': 1.14,
            'rayons': [(0.5, 0.5, 0.07, 0.16, (255,215,110)), (0.33, 0.47, 0.035, 0.13, (255,215,110)), (0.67, 0.53, 0.035, 0.13, (255,215,110))],
            'fx': [{'t':'confettis', 'p':(0,0,0), 'n':140},
                   {'t':'pieces', 'p':(0.0,0.4,1.2), 'n':26},
                   {'t':'feux', 'p':(0,8.0,4.0), 'n':4},
                   {'t':'eclats', 'p':(0.0,0.0,0.7), 'rx':0.14, 'ry':0.14, 'n':34, 'c':'#fff6c0'},
                   {'t':'lueur', 'p':(0.0,0.3,1.35), 'r':0.16, 'c':'#ffd34d'}]}
SCENES['victoire'] = victoire

# ─────────────── fin de partie : le feu de camp ───────────────
def fin():
    camera((0, -7.5, 2.3), (0, 0, 1.6), lens=34, fstop=1.6, focus=(0,0,0.9))
    sky('#0e1446', '#7a4a86', '#2a2440', 0.75, stars=True)
    sun(0.9, '#9fb4ff', 40, -50, 2)
    area((-4, -3.5, 2.5), (0, 0, 0.8), 40, '#8aa0ff', 3)
    rr = random.Random(95)
    def fz(x, y):
        z = 0.055*nz(x, y, 1.5, 52)
        if y > 2.2: z -= (y-2.2)*0.11
        return z
    sable(-16, 16, -6, 7, fz, '#c9a06a', '#a57d4c')
    mer(2.0, 80, z=-0.06, x=70, proche='#1f5f86', loin='#141f52', seed=17)
    ile(-13.0, 44, 1.0)
    navire((4.6, 13.0, -0.35), rot=(0,0,-0.35), s=1.0)
    sphere((7.5, 60, 14.0), 1.7, mat('lune', '#f4f1ff', emit='#e8e4ff', emit_s=2.2))
    # feu de camp
    pierre = mat('pierre_feu', '#6f6a70', color2='#45404a', rough=0.85, nscale=5, bump=0.9)
    for i in range(9):
        a_ = i*2*math.pi/9
        rock((math.cos(a_)*0.5, -0.1+math.sin(a_)*0.5, 0.06), 0.13, pierre, seed=i+400, flat=True)
    for i in range(5):
        a_ = i*2*math.pi/5 + 0.3
        tube([(math.cos(a_)*0.4, -0.1+math.sin(a_)*0.4, 0.04), (math.cos(a_)*-0.06, -0.1+math.sin(a_)*-0.06, 0.34)], 0.055, bois('buche'), seg=10)
    for i,(dx,dy,h,col,s_) in enumerate(((0,0,0.78,'#ff5a0a',0.2), (-0.14,0.02,0.55,'#ff8a0a',0.14), (0.15,-0.02,0.58,'#ff8a0a',0.13), (0.02,-0.08,0.48,'#ffd21a',0.12))):
        m = mat('feu%d'%i, col, emit=col, emit_s=1.5 + 1.6*(i==3), rough=1)
        tube([(dx, -0.1+dy, 0.08), (dx*1.1, -0.1+dy, 0.08+h*0.35), (dx*0.4, -0.1+dy, 0.08+h*0.7), (dx*0.9+0.04, -0.1+dy, 0.08+h)], [s_*0.55, s_, s_*0.45, 0.004], m, seg=14)
    point((0, -0.55, 0.75), 85, '#ff8a2a', 0.2)
    tronc = bois('banc', '#7a5230', '#4a2e18')
    cyl((-1.75, 0.32, 0.16), 0.17, 0.17, 1.5, tronc, rot=(0, math.pi/2, 0.35), bevel=0.03)
    cyl((1.75, 0.32, 0.16), 0.17, 0.17, 1.5, tronc, rot=(0, math.pi/2, -0.35), bevel=0.03)
    palmier(-4.2, 1.6, -0.1, h=3.2, pente=0.7, seed=74); palmier(4.5, 1.5, -0.1, h=3.4, pente=-0.8, seed=77)
    a = explorateur('A', loc=(-2.0,-0.3,fz(-2,-.3)), rot=0.55, scale=1.1, bras=bras_('tient','tient'), bouche='sourire', regard=(0.5,-0.2))
    b = explorateur('B', loc=(-1.1,1.05,fz(-1.1,1.05)), rot=0.25, scale=1.1, bras=bras_('bas','salut'), bouche='ouvert')
    c = explorateur('C', loc=(1.15,1.05,fz(1.15,1.05)), rot=-0.25, scale=1.1, bras=bras_('hanche','montre'), bouche='sourire', regard=(-0.4,0))
    d = explorateur('D', loc=(2.05,-0.3,fz(2.05,-.3)), rot=-0.55, scale=1.1, bras=bras_('tient','bas'), bouche='sourire', regard=(-0.5,-0.2))
    tonneau((-3.02, 0.1, fz(-3.02,0.1)), 0.8)
    p = perroquet((-3.02, 0.1, fz(-3.02,0.1)+0.55), rot=0.4, scale=0.95); p['type'] = 'oiseau'
    return {'persos': [b, c, a, d, p], 'halo': 0.9, 'seuil': 180, 'sat': 1.1,
            'fx': [{'t':'braises', 'p':(0.0,-0.1,0.7), 'rx':0.045, 'n':34, 'c':'#ffa02a'},
                   {'t':'lueur', 'p':(0.0,-0.1,0.45), 'r':0.17, 'c':'#ff8a2a'},
                   {'t':'etoiles', 'p':(0,0,0), 'n':60},
                   {'t':'lucioles', 'p':(0,1,1.0), 'rx':0.45, 'ry':0.2, 'n':16}]}
SCENES['fin'] = fin

# ─────────────── la porte qui s'ouvre (transition) ───────────────
def porte():
    camera((0, -10, 0), (0, 0, 0), lens=100)          # champ : 3,6 x 1,8
    sky('#40302a', '#806050', '#302018', 0.7)
    sun(2.6, '#ffd9a0', 30, -35, 8)
    area((1.8, -2.0, 0.8), (0, 0, 0), 45, '#ffc070', 1.5)
    area((-2.0, -2.0, -0.6), (0, 0, 0), 18, '#a0c0ff', 1.5)
    fe = mat('ferrure_p', '#3a3a42', rough=0.42, metal=0.9, color2='#54463a', nscale=6, bump=0.5, bscale=20)
    ors = mat('or_porte', '#e8b23a', rough=0.3, metal=1, color2='#b88a22', nscale=10, bump=0.3)
    rr = random.Random(3)
    for i in range(14):
        x = -1.82 + 3.64*(i+0.5)/14
        w = bois('porte%d' % (i%3), ['#8a5426','#7c4a20','#965c2a'][i%3], ['#5a3414','#4e2c10','#633a18'][i%3])
        box((x, 0, 0), (3.64/14-0.012, 0.12, 2.0), w, bevel=0.018)
    for z in (-0.66, 0.66):
        box((0, -0.075, z), (3.7, 0.035, 0.17), fe, bevel=0.012)
        for i in range(28):
            sphere((-1.76+i*0.13, -0.1, z), 0.028, ors, scale=(1,0.6,1), seg=12)
    for x in (-1.77, 1.77, -0.035, 0.035):
        box((x, -0.085, 0), (0.055, 0.04, 2.0), fe, bevel=0.01)
    # rose des vents
    torus((0, -0.11, 0), 0.46, 0.045, ors, rot=(math.pi/2,0,0))
    cyl((0, -0.085, 0), 0.43, 0.43, 0.03, fe, rot=(math.pi/2,0,0), bevel=0.008)
    for i in range(8):
        a_ = i*math.pi/4
        L, lw = (0.40, 0.075) if i % 2 == 0 else (0.27, 0.052)
        d_ = V(math.sin(a_), 0, math.cos(a_)); s_ = V(math.cos(a_), 0, -math.sin(a_))
        c0 = V(0,-0.12,0); tip = c0 + d_*L
        apex = c0 + d_*(L*0.28) + V(0,-0.05,0)
        mesh('pointe', [c0, c0 + d_*(L*0.22) - s_*lw, tip, c0 + d_*(L*0.22) + s_*lw, apex],
             [(0,1,4), (1,2,4), (2,3,4), (3,0,4)], ors, smooth=False)
    gemme((0, -0.19, 0), 0.085, '#22c8ff', rot=(math.pi/2,0,0))
    for x in (-0.68, 0.68):
        sphere((x, -0.09, -0.02), 0.085, ors, scale=(1,0.5,1))
        torus((x, -0.14, -0.14), 0.135, 0.028, ors, rot=(math.pi/2,0,0))
    return {'persos': [], 'taille': (1600, 800), 'halo': 0.45, 'seuil': 215, 'vignette': 0.3}
SCENES['porte'] = porte
