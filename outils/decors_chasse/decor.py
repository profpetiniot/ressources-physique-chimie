# © 2026 Claude PETINIOT – Tous droits réservés
# Éléments de décor : mer, sable, végétation, épave, caisses, coffre, pièces…
from lib import *

def bois(nom='bois', c1='#7a4a22', c2='#4e2c12'):
    return mat(nom, c1, color2=c2, rough=0.62, nscale=5, stretch=(1.2, 9, 9), bump=0.5, bscale=14)
def fer(): return mat('fer', '#3c3f47', rough=0.45, metal=0.85, color2='#5a4a3e', nscale=9, bump=0.3)
def or_(): return mat('or', '#ffc234', rough=0.24, metal=1.0, color2='#f0a81a', nscale=14)

def mer(y0, y1, z=0.0, proche='#2fc4bd', loin='#0b5b8e', x=60, vague=0.09, seed=1):
    m = mat('mer%d' % seed, proche, rough=0.06, spec=0.6)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Position'], sx.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = y0; mr.inputs['From Max'].default_value = y0 + (y1-y0)*0.45
    nt.links.new(sx.outputs['Y'], mr.inputs['Value'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    nt.links.new(mr.outputs['Result'], mx.inputs['Factor'])
    mx.inputs['A'].default_value = srgb(proche); mx.inputs['B'].default_value = srgb(loin)
    nt.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 3
    nt.links.new(geo.outputs['Position'], n.inputs['Vector'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; bp.inputs['Distance'].default_value = 0.12
    nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    def fz(px, py):
        return z + vague*nz(px, py*1.6, 1.3, seed) + vague*0.6*math.sin(py*2.3 + nz(px, py, 3, seed+1)*4)
    return grid(-x, x, y0, y1, 420, 300, fz, m, name='mer')

def ecume(pts_y, x0, x1, z, larg=0.18, seed=3):
    m = mat('ecume', '#ffffff', rough=0.75, emit='#dff6f4', emit_s=0.12, bump=0.8, bscale=25)
    n = 300; verts, faces = [], []
    for i in range(n+1):
        x = x0 + (x1-x0)*i/n
        y = pts_y(x); w = larg*(0.35 + abs(nz(x, 0, 0.5, seed))*1.6)
        verts += [(x, y - w/2, z - 0.012), (x, y, z + 0.022), (x, y + w/2, z - 0.012)]
    for i in range(n):
        a = i*3
        faces += [(a, a+3, a+4, a+1), (a+1, a+4, a+5, a+2)]
    return mesh('ecume', verts, faces, m)

def sable(x0, x1, y0, y1, fz, c1='#eccb8d', c2='#d5a862', nx=300, ny=200, nom='sable'):
    m = mat(nom, c1, color2=c2, rough=0.92, nscale=1.3, bump=0.55, bscale=38, spec=0.2)
    return grid(x0, x1, y0, y1, nx, ny, fz, m, name=nom)

def cailloux(n, x0, x1, y0, y1, fz, r=(0.015, 0.06), color='#b79a78', seed=5):
    m = mat('galet_'+color, color, rough=0.7, color2='#8d7358', nscale=8)
    rr = random.Random(seed)
    for i in range(n):
        x, y = rr.uniform(x0, x1), rr.uniform(y0, y1)
        ra = rr.uniform(*r)
        sphere((x, y, fz(x, y)+ra*0.3), ra, m, scale=(1, 1.2, 0.55), rot=(0,0,rr.uniform(0,3)), seg=10)

def coquillage(loc, s=0.1, rot=0, color='#ffd9c4'):
    m = mat('coq_'+color, color, rough=0.35)
    for i in range(9):
        a = -1.2 + 2.4*i/8
        tube([(loc[0], loc[1], loc[2]+0.01), (loc[0]+math.sin(a+rot)*s*0.6, loc[1]+math.cos(a+rot)*s*0.6, loc[2]+s*0.22),
              (loc[0]+math.sin(a+rot)*s, loc[1]+math.cos(a+rot)*s, loc[2]+0.012)], [s*0.04, s*0.13, s*0.08], m, seg=8)

def etoile(loc, s=0.14, rot=0, color='#ff7a3d'):
    m = mat('etoile_mer', color, rough=0.6, bump=0.9, bscale=60)
    parts = [sphere((loc[0], loc[1], loc[2]+s*0.1), s*0.28, m, scale=(1,1,0.55))]
    for i in range(5):
        a = rot + i*2*math.pi/5
        parts.append(tube([(loc[0], loc[1], loc[2]+s*0.1), (loc[0]+math.cos(a)*s*0.55, loc[1]+math.sin(a)*s*0.55, loc[2]+s*0.08),
                           (loc[0]+math.cos(a)*s, loc[1]+math.sin(a)*s, loc[2]+s*0.05)], [s*0.2, s*0.13, s*0.035], m, seg=10))
    fuse(parts, m, voxel=max(0.006, s*0.05), smooth=2)

def feuille(base, direction, long, larg, m, courbe=0.35, pli=0.25, dents=0, roll=0.0, n=22):
    """grande feuille : surface courbée avec nervure centrale"""
    base = V(*base); d = V(*direction).normalized()
    side = d.cross(V(0,0,1))
    if side.length < 0.1: side = d.cross(V(0,1,0))
    side.normalize()
    side = Matrix.Rotation(roll, 3, d) @ side
    up = side.cross(d).normalized()
    if up.z < 0: up = -up
    verts, faces = [], []
    cols = 7
    for i in range(n+1):
        t = i/n
        w = larg * math.sin(math.pi*min(t*0.94+0.03, 1))**0.75 * (1 - 0.25*t)
        if dents and i % 3 == 0 and 0.1 < t < 0.92: w *= 1 - dents
        c = base + d*(long*t) - V(0,0,1)*(courbe*long*t*t)
        for k in range(cols):
            u = (k/(cols-1))*2 - 1
            verts.append(c + side*(u*w/2) + up*(pli*w/2*abs(u)) - up*(0.012 if k == cols//2 else 0))
    for i in range(n):
        for k in range(cols-1):
            a = i*cols+k
            faces.append((a, a+1, a+cols+1, a+cols))
    o = mesh('feuille', verts, faces, m)
    tube([base + d*(long*t) - V(0,0,1)*(courbe*long*t*t) + up*0.004 for t in (0, 0.3, 0.6, 0.9)], [larg*0.035, larg*0.025, larg*0.016, larg*0.004],
         mat('nervure', '#86b84a', rough=0.6), seg=6)
    return o

def vert(i=0):
    C = [('#1f7a3a', '#3fa64a'), ('#2f8f3c', '#7cc443'), ('#176b45', '#2f9a58'), ('#4c9a2f', '#a6d24a')][i % 4]
    return mat('vert%d' % (i % 4), C[0], color2=C[1], rough=0.45, nscale=3, spec=0.4, sss=0.05)

def palme(base, az, elev, long, i=0, seed=0):
    base = V(*base); rr = random.Random(seed)
    d = V(math.cos(az)*math.cos(elev), math.sin(az)*math.cos(elev), math.sin(elev))
    pts = [base + d*(long*t) - V(0,0,1)*(long*0.62*t*t) for t in [k/12 for k in range(13)]]
    tube(pts, [0.03*(1-k/13)+0.006 for k in range(13)], mat('rachis', '#8fa83a', rough=0.6), seg=6, smoothpath=False)
    verts, faces = [], []
    side = d.cross(V(0,0,1)).normalized()
    N = 46
    for k in range(3, N):
        t = k/N
        p = base + d*(long*t) - V(0,0,1)*(long*0.62*t*t)
        tg = (d - V(0,0,1)*(1.24*t)).normalized()
        L = long*0.30*math.sin(math.pi*min(t*0.9+0.08, 1))**0.7 * rr.uniform(0.85, 1.1)
        for s in (-1, 1):
            q = p + (side*s*0.8 + tg*0.55 - V(0,0,1)*0.45).normalized()*L
            mid = p.lerp(q, 0.45) + V(0,0,0.03)
            w = tg*long*0.018
            a = len(verts)
            verts += [p - w*0.5, mid - w, q, mid + w, p + w*0.5]
            faces.append((a, a+1, a+2, a+3, a+4))
    mesh('palme', verts, faces, vert(i), smooth=False)

def palmier(x, y, z, h=3.2, pente=0.6, seed=1, nb=11):
    rr = random.Random(seed)
    top = V(x+pente, y, z+h)
    pts = [V(x, y, z-0.1), V(x+pente*0.1, y, z+h*0.35), V(x+pente*0.45, y, z+h*0.7), top]
    P, rad = [], []
    for i in range(25):
        t = i/24
        a = V(*pts[0]).lerp(pts[1], t); b = V(*pts[1]).lerp(pts[2], t); c = V(*pts[2]).lerp(pts[3], t)
        P.append(a.lerp(b, t).lerp(b.lerp(c, t), t))
        rad.append((0.17 - 0.08*t) * (1.12 if i % 2 else 0.93))
    tube(P, rad, mat('tronc', '#9a6a3a', color2='#6d4523', rough=0.85, nscale=7, bump=0.8, bscale=18), seg=14, smoothpath=False)
    for i in range(nb):
        az = i*2*math.pi/nb + rr.uniform(-.2,.2)
        palme(top, az, rr.uniform(0.1, 0.75), h*0.55*rr.uniform(0.85,1.1), i=i, seed=seed*31+i)
    for i in range(4):
        a = i*1.7
        sphere(top + V(math.cos(a)*0.13, math.sin(a)*0.13, -0.12), 0.11, mat('coco', '#6b4423', rough=0.7, bump=0.6, bscale=30))

def buisson(x, y, z, r=0.5, n=26, seed=2, i=0):
    rr = random.Random(seed)
    for k in range(n):
        a = rr.uniform(0, 6.28); e = rr.uniform(0.15, 1.25)
        d = (math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e))
        feuille((x+d[0]*r*0.2, y+d[1]*r*0.2, z), d, r*rr.uniform(0.8,1.3), r*rr.uniform(0.35,0.55), vert(i + k % 2), courbe=0.45, n=12)

def fleur(loc, s=0.08, color='#ff5d8f'):
    m = mat('fleur_'+color, color, rough=0.45, sss=0.15)
    c = V(*loc)
    for i in range(5):
        a = i*2*math.pi/5
        sphere(c + V(math.cos(a)*s*0.7, math.sin(a)*s*0.7, 0), s*0.55, m, scale=(1,0.7,0.25), rot=(0.15,0,a), seg=12)
    sphere(c + V(0,0,s*0.2), s*0.33, mat('pistil', '#ffd23a', rough=0.5))

def caisse(loc, s=0.7, rot=0, ouverte=False, haut=None):
    with collect() as L:
        w = bois('caisse', '#a86c34', '#7d4a1f'); w2 = bois('caisse2', '#8a5426', '#5f3614'); fe = fer()
        h = haut or s*0.75
        for side in range(4):
            a = side*math.pi/2
            for k in range(4):
                zz = h*(k+0.5)/4
                box((math.sin(a)*s/2, -math.cos(a)*s/2, zz), (s, 0.05, h/4-0.012), w, rot=(0,0,a), bevel=0.008)
            box((math.sin(a)*(s/2+0.02), -math.cos(a)*(s/2+0.02), h/2), (s*1.14, 0.035, 0.07), w2, rot=(0, math.atan2(h, s)*(1 if side%2 else -1), a), bevel=0.008)
        for sx in (-1,1):
            for sy in (-1,1):
                box((sx*s/2, sy*s/2, h/2), (0.09, 0.09, h+0.03), w2, bevel=0.015)
                for zz in (0.07, h-0.06):
                    sphere((sx*(s/2), sy*(s/2+0.048), zz), 0.018, fe, seg=10)
        box((0,0,0.03), (s-0.02, s-0.02, 0.05), w2)
        if not ouverte:
            for k in range(5):
                box((-s/2 + s*(k+0.5)/5, 0, h+0.02), (s/5-0.012, s+0.02, 0.05), w, bevel=0.008)
    return group(list(L), loc, (0,0,rot))

def tonneau(loc, s=1.0, rot=(0,0,0)):
    with collect() as L:
        w = bois('tonneau', '#9a5c2a', '#6a3a16')
        n = 18
        for i in range(n):
            a = 2*math.pi*i/n
            pts = [(math.cos(a)*r, math.sin(a)*r, z) for r, z in ((0.23,0.0),(0.29,0.2),(0.30,0.33),(0.29,0.46),(0.23,0.66))]
            tube(pts, 0.048, w, seg=6)
        cyl((0,0,0.33), 0.25, 0.25, 0.62, w)
        for z, r in ((0.08,0.288),(0.22,0.332),(0.45,0.332),(0.59,0.288)):
            torus((0,0,z), r, 0.02, fer())
    return group(list(L), loc, rot, (s,)*3)

def piece(loc, r=0.07, rot=(0,0,0)):
    o = cyl(loc, r, r, r*0.22, or_(), rot=rot, bevel=r*0.06, seg=24, name='piece')
    return o

def tas_pieces(c, rx, ry, h, n, seed=4, r=0.065):
    rr = random.Random(seed)
    for i in range(n):
        u, v = rr.gauss(0, 0.45), rr.gauss(0, 0.45)
        d = math.hypot(u, v)
        if d > 1.25: continue
        z = c[2] + max(0, h*(1-d*d)) + rr.uniform(0, r*0.5)
        piece((c[0]+u*rx, c[1]+v*ry, z), r*rr.uniform(0.85,1.1), rot=(rr.gauss(0,0.35), rr.gauss(0,0.35), rr.uniform(0,3)))

def gemme(loc, r, color, rot=(0,0,0)):
    m = mat('gemme_'+color, color, rough=0.05, trans=0.7, ior=1.7, emit=color, emit_s=0.35)
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
    for v in bm.verts: v.co.z *= 1.35
    return place(obj_from_bm('gemme', bm, m, smooth=False), loc, rot)

def coffre(loc, s=1.0, rot=0, ouvert=False, serrure_cases=0):
    with collect() as L:
        w = bois('coffre', '#8a4a1f', '#5a2c10'); fe = mat('ferrure', '#d9a43a', rough=0.33, metal=1, color2='#a5761f', nscale=8, bump=0.2)
        W, D, H = 1.0, 0.62, 0.44
        for k in range(3):
            zz = H*(k+0.5)/3
            box((0, -D/2, zz), (W, 0.06, H/3-0.008), w, bevel=0.01)
            box((0, D/2, zz), (W, 0.06, H/3-0.008), w, bevel=0.01)
            for sx in (-1,1): box((sx*W/2, 0, zz), (0.06, D, H/3-0.008), w, bevel=0.01)
        box((0,0,0.03), (W, D, 0.06), w)
        for sx in (-0.36, 0.36, -0.52, 0.52):
            box((sx, -D/2-0.035, H/2), (0.07, 0.02, H+0.02), fe, bevel=0.006)
            for zz in (0.05, H/2, H-0.05):
                sphere((sx, -D/2-0.05, zz), 0.016, fe, seg=10)
        box((0, -D/2-0.035, 0.02), (W+0.08, 0.025, 0.06), fe, bevel=0.006)
        box((0, -D/2-0.035, H-0.02), (W+0.08, 0.025, 0.06), fe, bevel=0.006)
        with collect() as Lid:
            n = 9
            for i in range(n):
                a = math.pi*(i+0.5)/n
                box((0, -math.cos(a)*D/2, math.sin(a)*D/2), (W, math.pi*D/2/n - 0.006, 0.06), w, rot=(math.pi/2 - a, 0, 0), bevel=0.01)
            for sx in (-0.52, -0.36, 0.36, 0.52):
                tube([(sx, -math.cos(math.pi*i/16)*(D/2+0.04), math.sin(math.pi*i/16)*(D/2+0.04)) for i in range(17)], 0.028, fe, seg=8, smoothpath=False)
            for sx in (-W/2, W/2):
                verts = [(sx, -math.cos(math.pi*i/16)*D/2, math.sin(math.pi*i/16)*D/2) for i in range(17)]
                mesh('flanc', verts, [tuple(range(17))], w, smooth=False)
        lid = group(list(Lid), (0, 0, H), name='couvercle')
        if ouvert:
            # le couvercle pivote autour de la charnière arrière
            for o in Lid:
                if o.parent is lid: o.matrix_parent_inverse = Matrix.Translation((0, -D/2, 0))
            lid.location = (0, D/2, H); lid.rotation_euler = (-math.radians(105), 0, 0)
        else:
            box((0, -D/2-0.06, H-0.03), (0.17, 0.04, 0.19), fe, bevel=0.015)
            sphere((0, -D/2-0.088, H-0.005), 0.028, mat('trou', '#1a1005', rough=0.6), scale=(1,0.4,1))
            box((0, -D/2-0.085, H-0.05), (0.022, 0.01, 0.06), mat('trou', '#1a1005'), bevel=0)
    return group(list(L), loc, (0,0,rot), (s,)*3, name='coffre')

def navire(loc, rot=(0,0,0), s=1.0, voiles=True, epave=False, pavillon=True):
    with collect() as L:
        w = bois('coque', '#7c431d', '#4c270f'); w2 = bois('pont', '#b07a42', '#82542a'); trim = bois('lisse', '#c8913f', '#96652a')
        voile = mat('voile', '#f2e6c8', rough=0.85, sss=0.0, color2='#d9c69c', nscale=2.5, bump=0.4, bscale=45)
        rouge = mat('voile_rouge', '#d8482f', rough=0.8, bump=0.4, bscale=45)
        def larg(t):  return 0.95*math.sin(math.pi*(0.12 + 0.86*t))**0.7 * (1 - 0.15*t)
        def pont_z(t): return 0.95 + 0.55*(2*t-0.95)**2
        n = 40
        virures = 9
        for k in range(virures):
            for side in (-1, 1):
                pts = []
                for i in range(n+1):
                    t = i/n
                    if epave and side < 0 and 3 <= k <= 6 and 0.38 < t < 0.62 + 0.03*k: continue
                    f = k/(virures-1)
                    yw = side*larg(t)*(0.25 + 0.75*math.sin(f*math.pi/2)**0.8)
                    zz = 0.05 + (pont_z(t)-0.05)*f**1.15
                    pts.append((-2.2 + 4.6*t, yw, zz))
                if len(pts) > 2:
                    tube(pts, 0.085 if k < virures-1 else 0.06, w if k % 4 != 3 else trim, seg=8, smoothpath=False)
        for k in range(14):
            t = (k+0.5)/14
            box((-2.2+4.6*t, 0, pont_z(t)-0.18), (4.6/14-0.02, 2*larg(t)*0.95, 0.05), w2, bevel=0.01)
        for t in [i/12 for i in range(13)]:
            for side in (-1,1):
                p = (-2.2+4.6*t, side*larg(t), pont_z(t))
                cyl((p[0], p[1], p[2]+0.14), 0.03, 0.025, 0.3, trim)
        for side in (-1,1):
            tube([(-2.2+4.6*i/n, side*larg(i/n), pont_z(i/n)+0.29) for i in range(n+1)], 0.035, trim, seg=8, smoothpath=False)
        # proue et poupe
        tube([(2.35, 0, 0.6), (2.75, 0, 1.45), (3.4, 0, 1.95)], [0.14, 0.09, 0.045], w, seg=12)
        box((-2.22, 0, 0.9), (0.14, 2*larg(0)*1.02, 1.25), w, bevel=0.04)
        for k in (-1, 0, 1):
            box((-2.3, k*0.33, 1.12), (0.03, 0.2, 0.24), mat('fenetre', '#ffd97a', emit='#ffc14d', emit_s=1.6 if not epave else 0.0), bevel=0.02)
        for x in (-1.6, -0.9, -0.2, 0.5, 1.2):
            torus((x, -larg((x+2.2)/4.6)-0.04, 0.72), 0.11, 0.03, fer(), rot=(math.pi/2, 0, 0))
            sphere((x, -larg((x+2.2)/4.6)+0.02, 0.72), 0.09, mat('sabord', '#160c05', rough=0.7), scale=(1,0.4,1))
        mats_ = [(-0.9, 3.5), (0.7, 4.1)]
        for im, (x, h) in enumerate(mats_):
            casse = epave and im == 1
            hh = h*0.45 if casse else h
            cyl((x, 0, 0.6+hh/2), 0.095, 0.07, hh, w2)
            if casse:
                tube([(x, 0, 0.6+hh), (x+0.9, -0.5, 1.5), (x+2.1, -1.0, 0.7)], [0.075, 0.065, 0.05], w2)
                continue
            for j, (zv, lw, hv) in enumerate(((2.05, 1.05, 1.0), (3.15, 0.8, 0.75))):
                if j == 1 and h < 3.8: zv, lw, hv = 2.95, 0.7, 0.62
                cyl((x, 0, zv+hv/2), 0.035, 0.035, 2*lw+0.25, w2, rot=(math.pi/2,0,0))
                if not voiles: continue
                nx, ny = 24, 18; verts, faces = [], []
                for b in range(ny+1):
                    v = b/ny
                    for a in range(nx+1):
                        u = a/nx*2 - 1
                        bulge = 0.42*(1-u*u)*math.sin(math.pi*(v*0.9+0.05))
                        yy = u*lw*(1 - 0.06*(1-v))
                        zz = zv + hv/2 - v*hv + 0.09*u*u*v
                        verts.append((x + 0.06 + bulge, yy, zz))
                for b in range(ny):
                    for a in range(nx):
                        if epave and (noise.noise(Vector((a*0.13+im*3, b*0.13+j, 2.0))) > 0.28 or (b == ny-1 and a % 5 < 2)): continue
                        q = b*(nx+1)+a
                        faces.append((q, q+1, q+nx+2, q+nx+1))
                mesh('voile', verts, faces, rouge if (im == 1 and j == 1) else voile)
        if pavillon and not epave:
            x, h = mats_[1]
            mesh('pav', [(x, 0, 0.6+h), (x-0.75, 0.04, 0.6+h-0.12), (x-0.7, -0.03, 0.6+h-0.45), (x, 0, 0.6+h-0.38)], [(0,1,2,3)],
                 mat('pavillon', '#1a1a22', rough=0.8), smooth=False)
            sphere((x-0.35, -0.012, 0.6+h-0.24), 0.085, mat('os', '#f3efe2', rough=0.6), scale=(1,0.25,1))
        cordes = mat('corde', '#8a6b42', rough=0.9)
        for x, h in mats_:
            for side in (-1,1):
                tube([(x, 0, 0.6+h*(0.35 if epave else 0.9)), (x-0.5, side*0.8, 1.2)], 0.012, cordes, seg=5)
    return group(list(L), loc, rot, (s,)*3, name='navire')

def corde(pts, r=0.022, color='#b08a52'):
    return tube(pts, r, mat('corde_'+color, color, rough=0.9, bump=0.8, bscale=90), seg=8)

def texte(t, loc, size, m, rot=(math.pi/2, 0, 0), extrude=0.02, font=None):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = t; cu.size = size; cu.extrude = extrude; cu.bevel_depth = size*0.02
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    cu.materials.append(m)
    o = link(bpy.data.objects.new('txt', cu)); o.location = loc; o.rotation_euler = rot
    return o

def lanterne(loc, e=35, s=1.0):
    with collect() as L:
        fe = fer()
        cyl((0,0,0.02), 0.09, 0.09, 0.04, fe); cyl((0,0,0.27), 0.11, 0.03, 0.08, fe)
        for i in range(4):
            a = i*math.pi/2 + 0.78
            cyl((math.cos(a)*0.075, math.sin(a)*0.075, 0.13), 0.008, 0.008, 0.22, fe)
        sphere((0,0,0.12), 0.05, mat('flamme_lanterne', '#ffb347', emit='#ff9b2d', emit_s=14), scale=(1,1,1.6))
        torus((0,0,0.34), 0.04, 0.008, fe, rot=(math.pi/2,0,0))
        point((0,0,0.13), e, '#ffa445', 0.06)
    return group(list(L), loc, (0,0,0), (s,)*3)
