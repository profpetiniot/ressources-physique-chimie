# © 2026 Claude PETINIOT – Tous droits réservés
# Les cinq installations à rallumer, au premier plan de la porte correspondante (secteur « P » = installation alimentée)
from ville import *

def solaire():
    """porte 1 : la centrale solaire et son onduleur"""
    acier = pbr('acier', '#38447c', 0.22, 0.95)
    boite(0, 33.5, 0.12, 25, 9.5, 0.24, pbr('dalle_sol', '#1a2150', 0.3, 0.6), bev=0.1)
    cellule = facade('cellules', 'P', '#0d2b7a', ('#1e7bd0', '#27e6ff', '#1e7bd0'), cw=0.55, ch=0.55, allume=0.35, forme=(0.08, 0.92, 0.08, 0.92), force=0.35)
    pan = []
    W, Hp, inc = 3.5, 3.6, math.radians(-52)
    for rang, (y, x0, zc) in enumerate(((31.0, -11.6, 1.95), (36.0, -10.6, 3.1))):
        for i in range(4):
            x = x0 + i*3.85
            o = boite(x, y, zc, W, 0.14, Hp, cellule, bev=0.03); o.rotation_euler.x = inc
            co, si = math.cos(inc), math.sin(inc)
            coins = [(x + a*(W/2 + 0.02), y - b*Hp/2*si - 0.09, zc + b*Hp/2*co + 0.04) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            tube(coins + [coins[0]], 0.06, neon(CYAN, 'P', 6.0, 0.08))
            for k in (-1, 1):
                tube([(x + k*0.9, y + 0.1, 0.2), (x + k*0.9, y + 0.3, zc - 0.1)], 0.11, acier)
            pan.append([proj(*p) for p in coins])
    boite(7.6, 33.0, 2.0, 4.4, 2.6, 4.0, pbr('onduleur', '#1b2352', 0.18, 0.75), bev=0.5)
    boite(7.6, 31.66, 2.8, 3.4, 0.08, 1.5, neon(VERT, 'P', 1.3, 0.02))
    boite(7.6, 31.65, 1.2, 3.4, 0.08, 0.5, pbr('grille', '#0a0e28', 0.5, 0.4))
    for k in range(5): sphere(6.4 + k*0.6, 31.6, 1.2, 0.09, neon(VERT, 'P', 9.0, 0.1) if k < 4 else neon(ROUGE, None, 5.0), seg=8)
    anneau(7.6, 33.0, 4.1, 1.7, 0.07, neon(CYAN, 'P', 7.0, 0.06), 1.2, 0.7)
    for k in range(3):   # câbles d'énergie vers l'onduleur
        tube([(-11 + k*0.3, 29.6 + k*0.25, 0.3), (5, 29.6 + k*0.25, 0.3), (6.5, 31.6, 0.4)], 0.07, neon([CYAN, VERT, CYAN][k], 'P', 5.0, 0.05))
    zone(0, 29, 6, '#3fe0ff', 260, 8, (35, 0, 0))
    return {'panneaux': pan, 'ecran': proj(7.6, 31.6, 2.8), 'cables': [proj(-11, 29.6, 0.3), proj(5, 29.6, 0.3), proj(6.5, 31.6, 0.4)]}

def viaduc():
    """porte 2 : le viaduc du tramway (la rame est une image à part)"""
    beton = pbr('viaduc', '#232b62', 0.28, 0.6)
    boite(0, 34, 4.55, 90, 4.2, 0.9, beton, bev=0.25)
    for z, col in ((4.95, CYAN), (4.2, VIO)):
        tube([(-45, 31.85, z), (45, 31.85, z)], 0.09, neon(col, 'P', 6.0, 0.10))
    for x in (-27, -13.5, 13.5, 27):
        prisme(x, 34, 0, [(-0.7, -1.3), (0.7, -1.3), (0.7, 1.3), (-0.7, 1.3)], 4.1, beton, haut=1.35)
        tube([(x, 32.6, 0.2), (x, 32.3, 3.9)], 0.07, neon(CYAN, 'P', 5.0, 0.06))
    for x in range(-44, 45, 4):
        tube([(x, 32.1, 5.0), (x, 32.1, 5.75)], 0.045, beton)
    tube([(-45, 32.1, 5.75), (45, 32.1, 5.75)], 0.05, neon(MAG, 'P', 3.0, 0.08))
    zone(0, 28, 6, '#ff6ad0', 200, 8, (60, 0, 0))
    return {'voie_y': proj(0, 33.6, 5.0)[1]}

def rame():
    """la rame de tramway, vue de côté"""
    corps = pbr('rame', '#d8e2ff', 0.14, 0.75); sombre = pbr('vitre', '#0a1030', 0.03, 0.9)
    y, z = 33.6, 5.15
    for i, (x, l) in enumerate(((-7.1, 6.6), (0.0, 7.0), (7.1, 6.6))):
        boite(x, y, z + 1.45, l, 2.6, 2.9, corps, bev=1.05 if i != 1 else 0.45)
        boite(x, y - 1.33, z + 1.85, l - 1.5, 0.1, 1.15, sombre, bev=0.05)
        for k in range(int((l - 1.8)/1.15)):
            boite(x - (l - 1.8)/2 + 0.55 + k*1.15, y - 1.40, z + 1.85, 0.92, 0.04, 0.9, neon('#ffe3ae', 'P', 2.2, 0.0))
        boite(x, y - 1.36, z + 0.85, l - 0.9, 0.05, 0.16, neon(CYAN, 'P', 6.0, 0.10))
        boite(x, y - 1.36, z + 0.58, l - 0.9, 0.05, 0.07, neon(MAG, 'P', 6.0, 0.08))
    for x in (-3.55, 3.55): boite(x, y, z + 1.4, 0.5, 2.3, 2.4, sombre, bev=0.1)
    sphere(-10.2, y - 0.9, z + 0.9, 0.2, neon(BLANC, 'P', 9.0, 0.05), seg=10)
    sphere(10.2, y - 0.9, z + 0.9, 0.2, neon(ROUGE, 'P', 9.0, 0.10), seg=10)

VENTILOS = [(-5.6, 9.25), (0.0, 9.25), (5.6, 9.25)]

def datacenter():
    """porte 3 : le data center et ses ventilateurs (les pales sont une image à part)"""
    coque = pbr('dc', '#1c2456', 0.18, 0.75); noir = pbr('baie', '#070a1e', 0.35, 0.5)
    boite(0, 37.5, 3.4, 20, 6, 6.8, coque, bev=0.7)
    boite(0, 34.42, 3.1, 18, 0.1, 4.8, noir)
    r = random.Random(5)
    for i in range(14):
        x = -8.35 + i*1.285
        boite(x, 34.34, 3.1, 1.02, 0.08, 4.4, pbr('rack', '#141b44', 0.3, 0.7), bev=0.04)
        for k in range(9):
            z = 1.25 + k*0.47
            col = r.choice([VERT, VERT, CYAN, CYAN, BLANC])
            boite(x - 0.05, 34.27, z, r.uniform(0.4, 0.75), 0.03, 0.10, neon(col, 'P', 3.6, 0.0))
            if k % 3 == 0: sphere(x + 0.38, 34.27, z, 0.05, neon(ROUGE, None, 4.0), seg=6)
    for z, col in ((0.45, VIO), (5.75, CYAN), (6.75, CYAN)):
        tube([(-10, 34.35, z), (10, 34.35, z)], 0.08, neon(col, 'P', 6.0, 0.08))
    for x, z in VENTILOS:
        o = cyl(x, 36.0, 0, 2.15, 0.9, coque, n=48); o.location = (x, 36.0, z); o.rotation_euler.x = math.pi/2
        d = cyl(x, 35.5, 0, 1.85, 0.06, noir, n=48); d.location = (x, 35.52, z); d.rotation_euler.x = math.pi/2
        tube([(x + math.cos(t)*1.98, 35.45, z + math.sin(t)*1.98) for t in [2*math.pi*i/64 for i in range(65)]], 0.12, neon(CYAN, 'P', 6.0, 0.08))
        boite(x, 36.3, 7.2, 1.2, 1.0, 1.0, coque)
    zone(0, 30, 5, '#4fe8ff', 220, 9, (70, 0, 0))
    return {'ventilos': [(*proj(x, 35.4, z), 800*1.75/35.4) for x, z in VENTILOS], 'texte': proj(0, 34.3, 0.0)}

def pales():
    """un rotor, face à la caméra"""
    m = pbr('pale', '#8fa8e8', 0.2, 0.85)
    x, z = 0.0, 9.25
    for k in range(5):
        a0 = 2*math.pi*k/5
        pts = []
        for i in range(9):
            t = i/8; a = a0 + t*0.62; rr = 0.3 + 1.42*t
            w = 0.16 + 0.55*math.sin(math.pi*min(1, t*0.9))**0.7
            pts.append((x + math.cos(a)*rr, z + math.sin(a)*rr, x + math.cos(a + w/max(rr, 0.5))*rr, z + math.sin(a + w/max(rr, 0.5))*rr))
        vs = [(p[0], 35.4, p[1]) for p in pts] + [(p[2], 35.3, p[3]) for p in pts]
        n = len(pts)
        maille('pale', vs, [(i, i+1, i+1+n, i+n) for i in range(n-1)], m)
        tube([(p[2], 35.27, p[3]) for p in pts], 0.04, neon(CYAN, 'P', 6.0, 0.06))
    sphere(x, 35.3, z, 0.38, pbr('acier', '#38447c', 0.22, 0.95), ey=0.6)
    sphere(x, 35.0, z, 0.14, neon(CYAN, 'P', 8.0, 0.10), seg=12)

PLACES = [(-6.0, 2.3), (-2.0, 2.3), (2.0, 2.3), (6.0, 2.3)]

def atelier():
    """porte 4 : le hangar des drones (les drones sont une image à part)"""
    coque = pbr('dc', '#1c2456', 0.18, 0.75); fond = pbr('fond_hangar', '#090d28', 0.5, 0.3)
    def arche(rx, rz, y, n=32): return [(math.cos(math.pi*i/n)*rx, y, 2.6 + math.sin(math.pi*i/n)*rz) for i in range(n+1)]
    a, b = arche(11.6, 6.4, 34.2), arche(9.8, 5.0, 34.2)
    vs = [(11.6, 34.2, 0)] + a + [(-11.6, 34.2, 0), (-9.8, 34.2, 0)] + b[::-1] + [(9.8, 34.2, 0)]
    maille('facade_hangar', vs, [tuple(range(len(vs)))], coque)
    maille('fond', [(-10, 39, 0), (10, 39, 0), (10, 39, 8), (-10, 39, 8)], [(0,1,2,3)], fond)
    ar = arche(11.6, 6.4, 40.0)
    n = len(a); maille('toit', a + ar, [(i, i+1, i+1+n, i+n) for i in range(n-1)], coque, True)
    tube([(11.6, 34.15, 0)] + arche(11.6, 6.4, 34.15) + [(-11.6, 34.15, 0)], 0.14, neon(MAG, 'P', 6.0, 0.10))
    tube([(9.8, 34.1, 0)] + arche(9.8, 5.0, 34.1) + [(-9.8, 34.1, 0)], 0.12, neon(CYAN, 'P', 6.0, 0.10))
    for x in (-6, -2, 2, 6):
        cyl(x, 35.5, 0, 1.5, 0.35, pbr('acier', '#38447c', 0.22, 0.95))
        anneau(x, 35.5, 0.37, 1.3, 0.06, neon(VERT, 'P', 7.0, 0.08))
        boite(x, 38.85, 5.3, 2.4, 0.1, 0.18, neon(BLANC, 'P', 4.0, 0.02))
    enseigne(0, 34.0, 8.3, ['DRONES'], CYAN, 'P', 0.95)
    zone(0, 35, 6.0, '#8fe9ff', 260, 6, (0, 0, 0))
    return {'places': [proj(x, 35.5, z) for x, z in PLACES]}

def drone():
    """un drone vu de face : coque ronde, grand œil, deux rotors carénés inclinés vers nous"""
    corps = pbr('rame', '#d8e2ff', 0.14, 0.75); sombre = pbr('acier', '#38447c', 0.22, 0.95); noir = pbr('vitre', '#0a1030', 0.03, 0.9)
    x, y, z = 0.0, 35.0, 2.3
    sphere(x, y, z, 0.66, corps, ez=0.82)
    sphere(x, y - 0.52, z + 0.02, 0.36, noir, ey=0.45, seg=24)
    anneau_f = [(x + math.cos(t)*0.38, y - 0.66, z + 0.02 + math.sin(t)*0.38) for t in [2*math.pi*i/48 for i in range(49)]]
    tube(anneau_f, 0.045, neon(CYAN, 'P', 6.0, 0.10))
    sphere(x, y - 0.72, z + 0.02, 0.15, neon(CYAN, 'P', 8.0, 0.12), seg=16)
    sphere(x + 0.07, y - 0.86, z + 0.09, 0.045, neon(BLANC, 'P', 9.0, 0.4), seg=8)
    tube([(x, y, z + 0.5), (x, y, z + 0.82)], 0.035, sombre)
    sphere(x, y, z + 0.88, 0.085, neon(VERT, 'P', 9.0, 0.2), seg=10)
    for s in (-1, 1):
        tube([(x + s*0.55, y, z + 0.1), (x + s*0.95, y, z + 0.3)], 0.11, sombre)
        cx, cz = x + s*1.45, z + 0.38
        def ell(R, dz=0.0): return [(cx + math.cos(t)*R, y + math.sin(t)*R*0.8, cz + dz + math.sin(t)*R*0.46) for t in [2*math.pi*i/48 for i in range(49)]]
        tube(ell(0.66), 0.11, corps); tube(ell(0.67, 0.11), 0.03, neon(CYAN, 'P', 7.0, 0.10))
        for k in range(3):
            t = k*2*math.pi/3 + 0.4
            tube([(cx, y, cz), (cx + math.cos(t)*0.55, y + math.sin(t)*0.44, cz + math.sin(t)*0.25)], 0.045, noir)
        sphere(cx, y, cz, 0.13, sombre, seg=12)
        tube([(x + s*0.3, y, z - 0.42), (x + s*0.55, y, z - 0.78), (x + s*0.85, y, z - 0.78)], 0.05, sombre)

def volant(couleur, sens):
    """véhicule volant vu de côté (sens = +1 : il avance vers la droite), formes rondes"""
    car = pbr('carrosserie_' + couleur, couleur, 0.10, 0.55); noir = pbr('vitre', '#0a1030', 0.02, 0.9)
    acier = pbr('acier', '#38447c', 0.22, 0.95); clair = pbr('rame', '#d8e2ff', 0.14, 0.75)
    y, z = 34.0, 12.0
    def ovo(x, zz, a, b, c, m, dy=0.0, e=1.0):
        """ovoïde (super-ellipsoïde) de demi-axes a, b, c"""
        o = sphere(x*sens, y + dy, z + zz, 1.0, m, seg=48)
        for v in o.data.vertices:
            v.co.x = math.copysign(abs(v.co.x)**e, v.co.x); v.co.z = math.copysign(abs(v.co.z)**e, v.co.z)
        o.scale = (a, b, c); return o
    ovo(-0.25, 0.62, 1.45, 0.82, 0.92, noir)                      # verrière
    ovo(-0.25, 0.66, 1.52, 0.86, 0.12, clair)                     # ceinture de verrière
    ovo(0.0, 0.05, 3.0, 1.10, 0.68, car, e=0.82)                  # coque
    ovo(0.15, -0.30, 2.6, 1.14, 0.34, acier, e=0.8)               # bas de caisse
    tube([(sens*-2.55, y - 1.02, z + 0.04), (sens*-1.0, y - 1.16, z + 0.02), (sens*1.4, y - 1.15, z + 0.0), (sens*2.6, y - 0.9, z + 0.02)], 0.055, neon(BLANC, 'P', 5.0, 0.08))
    for a in (-1.55, 1.45):
        ovo(a, -0.52, 0.72, 0.6, 0.30, clair, dy=-0.75)
        tube([(sens*a - 0.46, y - 1.34, z - 0.62), (sens*a + 0.46, y - 1.34, z - 0.62)], 0.085, neon(CYAN, 'P', 7.0, 0.10))
    tube([(sens*-2.2, y - 0.2, z + 0.35), (sens*-2.75, y - 0.2, z + 1.05), (sens*-3.2, y - 0.2, z + 1.2)], 0.17, car)
    sphere(sens*-3.25, y - 0.3, z + 1.2, 0.13, neon(ROUGE, 'P', 9.0, 0.25), seg=12)
    sphere(sens*2.88, y - 0.62, z + 0.08, 0.17, neon(BLANC, 'P', 9.0, 0.10), seg=12, ez=0.7)
    sphere(sens*-2.86, y - 0.62, z + 0.05, 0.19, neon(ROUGE, 'P', 9.0, 0.25), seg=12, ez=0.7)

def coeur():
    """porte 5 : le réacteur central, relié à la grande flèche"""
    coque = pbr('dc', '#1c2456', 0.18, 0.75); acier = pbr('acier', '#38447c', 0.22, 0.95)
    y = 36.0
    for r, z, h in ((7.4, 0, 0.7), (5.6, 0.7, 0.8), (3.6, 1.5, 1.2)):
        cyl(0, y, z, r, h, coque, n=12)
        anneau(0, y, z + h, r*0.99, 0.09, neon(CYAN, 'P', 7.0, 0.08))
    for a in range(6):
        t = math.radians(a*60 + 30)
        px, py = math.cos(t)*4.6, y + math.sin(t)*4.6
        pts = [(px, py, 1.4), (px*1.04, py, 4.6), (px*0.82, y + (py - y)*0.82, 7.2), (px*0.5, y + (py - y)*0.5, 8.6)]
        tube(pts, 0.22, acier); tube([(p[0]*0.96, p[1] - 0.2, p[2]) for p in pts], 0.06, neon(MAG, 'P', 7.0, 0.10))
    sphere(0, y, 5.6, 2.15, neon('#7ff6ff', 'P', 1.5, 0.025), seg=48)
    anneau(0, y, 5.6, 2.45, 0.07, neon(BLANC, 'P', 7.0, 0.10))
    for k in (-1, 1):
        t = math.radians(k*32)
        tube([(math.cos(u)*3.0, y + math.sin(u)*3.0, 5.6 + math.cos(u)*3.0*math.sin(t)) for u in [2*math.pi*i/64 for i in range(65)]], 0.08, neon(VIO, 'P', 7.0, 0.14))
    cyl(0, y, 2.7, 1.3, 0.8, acier)
    for sx in (-1, 1):
        tube([(sx*3.0, y + 2, 0.3), (sx*7.5, 60, 0.3), (sx*5, 120, 0.3), (sx*3, 220, 0.3)], 0.14, neon(CYAN, 'P', 5.0, 0.04))
    zone(0, 30, 8, '#7ff6ff', 380, 6, (60, 0, 0))
    return {'noyau': (*proj(0, y, 5.6), 800*2.15/y), 'sommet': proj(0, 228, 136)}

REPERES = {1: solaire, 2: viaduc, 3: datacenter, 4: atelier, 5: coeur}
