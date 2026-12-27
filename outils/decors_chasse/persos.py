# © 2026 Claude PETINIOT – Tous droits réservés
# Personnages modelés en 3D dans le style des films d'animation (enfants explorateurs, gardien, sorcier, perroquet)
import math, colorsys
from lib import *
from mathutils.bvhtree import BVHTree

def rad(d): return math.radians(d)

def teinte(h, lum=1.0, sat=1.0):
    h = h.lstrip('#'); r, g, b = (int(h[i:i+2], 16)/255 for i in (0, 2, 4))
    a, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(a, max(0, min(1, l*lum)), max(0, min(1, s*sat)))
    return '#%02x%02x%02x' % (round(r*255), round(g*255), round(b*255))

# peau, joues, lèvres
SKINS = {'clair': ('#EFBB98', '#E5826F', '#C4645A'), 'dore': ('#D59A6C', '#C7694F', '#A8524A'),
         'brun': ('#A86B45', '#9E4A38', '#8A3D38'), 'fonce': ('#7A4A30', '#7C3226', '#743134')}

def peau_mat(nom='peau_v'):
    """peau douce : la couleur vient des sommets (joues, nez, lèvres), avec un peu de translucidité"""
    if nom in MATS: return MATS[nom]
    m = mat(nom, '#e8b090', rough=0.52, spec=0.3)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'
    nt.links.new(at.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value = 0.45
    b.inputs['Subsurface Scale'].default_value = 0.022
    b.inputs['Subsurface Radius'].default_value = (1.0, 0.5, 0.3)
    return m

def colorer(o, f):
    me = o.data
    ca = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(me.vertices): ca.data[i].color = f(v.co)

def figer(o):
    """applique les modificateurs (remaillage, lissage)"""
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    for p in me.polygons: p.use_smooth = True
    o.modifiers.clear(); o.data = me
    return o

def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(a[i]*(1-t) + b[i]*t for i in range(3)) + (1,)

def gauss(d, r): return math.exp(-(d/r)**2)

# ───────────── maillages utiles ─────────────
def loft(sections, m, arc=(0, 360), seg=48, solid=0.0, name='loft', fermer=False):
    """enveloppe à sections elliptiques : (z, rayon x, rayon y [, décalage y]) ; l'angle 0 est devant"""
    a0, a1 = arc; plein = (a1 - a0) >= 360
    n = seg if plein else seg + 1
    verts, faces = [], []
    for sec in sections:
        z, rx, ry = sec[:3]; cy = sec[3] if len(sec) > 3 else 0
        for j in range(n):
            t = rad(a0 + (a1-a0)*j/seg)
            verts.append((rx*math.sin(t), cy - ry*math.cos(t), z))
    for i in range(len(sections)-1):
        for j in range(seg):
            k = (j+1) % n if plein else j+1
            faces.append((i*n+j, i*n+k, (i+1)*n+k, (i+1)*n+j))
    if fermer:
        faces.append(tuple(range(n))[::-1]); faces.append(tuple((len(sections)-1)*n+j for j in range(n)))
    o = mesh(name, verts, faces, m)
    if solid:
        md = o.modifiers.new('so', 'SOLIDIFY'); md.thickness = solid; md.offset = 1
    return o

def chemin(P, n=10):
    P = [Vector(p) for p in P]
    if len(P) < 3: return [P[0].lerp(P[-1], i/(n*2)) for i in range(n*2+1)]
    ext = [P[0]*2-P[1]] + P + [P[-1]*2-P[-2]]
    out = []
    for i in range(len(P)-1):
        p0, p1, p2, p3 = ext[i:i+4]
        for k in range(n):
            t = k/n
            out.append(0.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t))
    out.append(P[-1])
    return out

def sangle(pts, largeur, m, epais=0.012, centre=(0, 0), name='sangle'):
    """bande plate posée sur le buste (bretelles, bandoulière, bandeau)"""
    path = chemin(pts); verts, faces = [], []
    for i, p in enumerate(path):
        d = (path[min(i+1, len(path)-1)] - path[max(i-1, 0)]).normalized()
        nrm = V(p.x - centre[0], p.y - centre[1], 0).normalized()
        cote = d.cross(nrm).normalized(); nrm = cote.cross(d).normalized()
        for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1)):
            verts.append(p + cote*(a*largeur/2) + nrm*(b*epais if nrm.dot(V(p.x-centre[0], p.y-centre[1], 0)) >= 0 else -b*epais))
    for i in range(len(path)-1):
        for j in range(4):
            faces.append((i*4+j, i*4+(j+1)%4, (i+1)*4+(j+1)%4, (i+1)*4+j))
    faces += [(0, 3, 2, 1), tuple((len(path)-1)*4+j for j in range(4))]
    o = mesh(name, verts, faces, m, smooth=False)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = 0.004; md.segments = 2
    return o

def cheveu(nom, couleur, rough=0.4):
    """matière de cheveux : fines fibres dans le sens de la mèche (coordonnées UV)"""
    if nom in MATS: return MATS[nom]
    m = mat(nom, couleur, rough=rough, spec=0.38)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector']); mp.inputs['Scale'].default_value = (34, 1.2, 1)
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.0; no.inputs['Detail'].default_value = 3
    nt.links.new(mp.outputs['Vector'], no.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.36; ramp.color_ramp.elements[0].color = srgb(teinte(couleur, 0.78))
    ramp.color_ramp.elements[1].position = 0.68; ramp.color_ramp.elements[1].color = srgb(teinte(couleur, 1.2))
    nt.links.new(no.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.inputs['Distance'].default_value = 0.008
    nt.links.new(no.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def meche(pts, larg, m, plat=0.55, seg=8, haut=None, name='meche'):
    """mèche de cheveux : section ovale qui s'affine jusqu'à la pointe"""
    path = chemin(pts, 7); n = len(path); verts, faces = [], []
    haut = haut or V(0, 0, 0)
    prev = None
    for i, p in enumerate(path):
        t = i/(n-1)
        d = (path[min(i+1, n-1)] - path[max(i-1, 0)]).normalized()
        nrm = (p - haut); nrm = (nrm - d*nrm.dot(d))
        nrm = nrm.normalized() if nrm.length > 1e-5 else d.orthogonal().normalized()
        if prev is not None and nrm.dot(prev) < 0: nrm = -nrm
        prev = nrm; cote = d.cross(nrm).normalized()
        w = larg*max(0.04, (0.72 + 1.1*t)*(1 - t**2.2)) if t > 0 else larg*0.72
        for j in range(seg):
            a = 2*math.pi*j/seg
            verts.append(p + cote*math.cos(a)*w + nrm*math.sin(a)*w*plat)
    for i in range(n-1):
        for j in range(seg):
            faces.append((i*seg+j, i*seg+(j+1)%seg, (i+1)*seg+(j+1)%seg, (i+1)*seg+j))
    faces.append(tuple(range(seg))[::-1]); faces.append(tuple((n-1)*seg+j for j in range(seg)))
    o = mesh(name, verts, faces, m)
    uv = o.data.uv_layers.new(name='UVMap')
    dec = (larg*9137) % 1.0
    for poly in o.data.polygons:
        js = [o.data.loops[li].vertex_index % seg for li in poly.loop_indices]
        for li, j in zip(poly.loop_indices, js):
            vi = o.data.loops[li].vertex_index
            u = j/seg
            if j == 0 and max(js) == seg-1 and len(js) == 4: u = 1.0
            uv.data[li].uv = (u + dec, (vi // seg)/(n-1))
    return o

def calotte(c, R_, el0, el1, m, az=(-100, 100), name='paupiere', n=28, k=12):
    """portion de coquille sphérique (paupières) ; el0(az), el1(az) en degrés ; az 0 = devant"""
    verts, faces = [], []
    for i in range(n+1):
        a = az[0] + (az[1]-az[0])*i/n
        lo, hi = el0(a), el1(a)
        for j in range(k+1):
            e = rad(lo + (hi-lo)*j/k)
            verts.append(c + V(math.sin(rad(a))*math.cos(e), -math.cos(rad(a))*math.cos(e), math.sin(e))*R_)
    for i in range(n):
        for j in range(k):
            a = i*(k+1)+j; b = (i+1)*(k+1)+j
            faces.append((a, b, b+1, a+1))
    return mesh(name, verts, faces, m)

def disque(c, R_, d, ang, m, name='iris', n=40, k=5):
    """pastille ronde posée sur le globe de l'œil, dans la direction d"""
    d = d.normalized(); u = d.orthogonal().normalized(); w = d.cross(u)
    verts = [c + d*R_]; faces = []
    for j in range(1, k+1):
        t = rad(ang)*j/k
        for i in range(n):
            a = 2*math.pi*i/n
            verts.append(c + (d*math.cos(t) + (u*math.cos(a) + w*math.sin(a))*math.sin(t))*R_)
    for i in range(n):
        faces.append((0, 1+i, 1+(i+1)%n))
    for j in range(k-1):
        for i in range(n):
            a = 1+j*n+i; b = 1+j*n+(i+1)%n
            faces.append((a, a+n, b+n, b))
    return mesh(name, verts, faces, m)

# ───────────── la tête ─────────────
C = V(0, 0, 1.352)                       # centre de la tête
RX, RY, RZ = 0.186, 0.178, 0.205
EX, EZ = 0.071, -0.004                   # position des yeux
def point_tete(u):
    """surface du crâne dans la direction u (vecteur unité) : mâchoire affinée, joues rondes"""
    x, y, z = u.x*RX, u.y*RY, u.z*RZ
    if u.z < 0:
        k = (-u.z)**1.7
        x *= 1 - 0.30*k
        if u.y > 0: y *= 1 - 0.34*k
        else: y *= 1 - 0.04*k
    return C + V(x, y, z)

def sculpter_tete(sk, adulte=False):
    vs, fs = [], []
    seg, ring = 72, 54
    for j in range(ring+1):
        e = -math.pi/2 + math.pi*j/ring
        for i in range(seg):
            a = 2*math.pi*i/seg
            u = V(math.cos(e)*math.sin(a), -math.cos(e)*math.cos(a), math.sin(e))
            p = point_tete(u)
            for sx in (-1, 1):
                if u.y < 0:
                    jo = gauss((V(u.x, u.z, 0) - V(sx*0.55, -0.34, 0)).length, 0.3)
                    p += V(sx*0.006*jo, -0.008*jo, 0)
                    orb = gauss((V(p.x, p.z - C.z, 0) - V(sx*EX, EZ, 0)).length, 0.045)
                    p.y += 0.020*orb
            vs.append(p)
    for j in range(ring):
        for i in range(seg):
            faces = (j*seg+i, j*seg+(i+1)%seg, (j+1)*seg+(i+1)%seg, (j+1)*seg+i)
            fs.append(faces)
    base = mesh('crane', vs, fs, sk)
    parts = [base]
    ys = RY*0.985
    nez = sphere((0, -ys-0.006, C.z-0.048), 0.026, sk, scale=(1.12, 0.95, 0.88))
    pont = tube([(0, -ys+0.012, C.z+0.002), (0, -ys-0.002, C.z-0.025), (0, -ys-0.006, C.z-0.046)], [0.008, 0.012, 0.017], sk, seg=12)
    ailes = [sphere((sx*0.019, -ys+0.001, C.z-0.053), 0.014, sk) for sx in (-1, 1)]
    menton = sphere((0, -0.098, C.z-0.165), 0.036, sk, scale=(1.25, 0.85, 0.8))
    parts += [nez, pont, menton] + ailes
    for sx in (-1, 1):
        o = sphere((sx*(RX+0.008), 0.018, C.z-0.022), 0.043, sk, scale=(0.42, 0.72, 1.08))
        creux = torus((sx*(RX+0.022), 0.012, C.z-0.02), 0.022, 0.009, sk, rot=(0, math.pi/2, 0), scale=(1.25, 0.9, 1))
        parts += [o, creux]
    tete = fuse(parts, sk, voxel=0.0055, smooth=5, name='tete')
    return figer(tete)

def surf(bvh, x, z):
    """point de la face avant en (x, z relatif au centre de la tête)"""
    hit = bvh.ray_cast(V(x, -1.0, C.z+z), V(0, 1, 0))[0]
    if hit is None: return V(x, -0.12, C.z+z)
    return hit

def sur(bvh, x, z, dy=0.0):
    p = surf(bvh, x, z); return V(p.x, p.y - dy, p.z)

def naissance(u):
    """hauteur (direction u.z) au-dessus de laquelle pousse la chevelure"""
    if u.y < 0: return 0.20 + 0.40*(-u.y)**1.6 + (0.12 if abs(u.x) < 0.3 else 0)*0.2
    return 0.20 - 0.80*(u.y)**0.8

def dirs(n, garder):
    out = []
    for i in range(n):
        z = 1 - 2*(i+0.5)/n; r = math.sqrt(1-z*z); a = i*2.39996
        u = V(r*math.cos(a), r*math.sin(a), z)
        if garder(u): out.append(u)
    return out

def normale(u): return V(u.x/RX, u.y/RY, u.z/RZ).normalized()

def pose_sur_crane(u, h): return point_tete(u) + normale(u)*h

def vers(a, b, t, h):
    """point du trajet entre les directions a et b, à la hauteur h du crâne"""
    u = a.lerp(b, t).normalized()
    return pose_sur_crane(u, h)

def chevelure(coupe, cheveux, chapeau, rr, elast):
    """des mèches, par nuances, posées sur une sous-couche"""
    tons = [cheveu('chev%d_%s' % (i, cheveux), teinte(cheveux, l)) for i, l in enumerate((0.88, 1.0, 1.1))]
    ton = lambda: tons[rr.choices((0, 1, 2), (3, 5, 2))[0]]
    centre = C.copy()
    # sous-couche : le crâne est couvert
    vs, fs = [], []; seg, ring = 64, 48; idx = {}
    for j in range(ring+1):
        e = -math.pi/2 + math.pi*j/ring
        for i in range(seg):
            a = 2*math.pi*i/seg
            u = V(math.cos(e)*math.sin(a), -math.cos(e)*math.cos(a), math.sin(e))
            vs.append(pose_sur_crane(u, 0.009))
    for j in range(ring):
        for i in range(seg):
            q = (j*seg+i, j*seg+(i+1)%seg, (j+1)*seg+(i+1)%seg, (j+1)*seg+i)
            m_ = sum((vs[k] for k in q), V(0,0,0))/4 - C
            u = V(m_.x/RX, m_.y/RY, m_.z/RZ).normalized()
            if u.z >= naissance(u): fs.append(q)
    mesh('sous_couche', vs, fs, tons[1] if coupe != 'afro' else tons[0])
    if coupe == 'chauve': return
    haut = lambda u: u.z >= naissance(u) - 0.02
    if coupe == 'afro':       # boucles courtes et serrées
        for u in dirs(900, haut):
            n_ = normale(u); t = n_.orthogonal().normalized(); w = n_.cross(t)
            ph = rr.uniform(0, 6.3); r_ = rr.uniform(0.009, 0.014); p = pose_sur_crane(u, 0.008)
            pts = [p + (t*math.cos(ph+k*1.35) + w*math.sin(ph+k*1.35))*r_ + n_*(0.0062*k) for k in range(5)]
            meche(pts, 0.0085, ton(), plat=0.9, seg=6, haut=centre)
        return
    if coupe == 'court':      # mèches relevées en épis sur le dessus, côtés plus courts
        for u in dirs(480, haut):
            n_ = normale(u)
            if u.z > 0.6 or (u.z > 0.42 and u.y < 0):
                continue
            flux = V(u.x*0.15, 0.45, -0.8 + rr.uniform(-.08,.08))
            t = (flux - n_*flux.dot(n_)).normalized()
            p0 = pose_sur_crane(u, 0.006); lg = rr.uniform(0.055, 0.075)
            meche([p0, p0 + t*lg*0.5 + n_*0.014, p0 + t*lg + n_*0.012], rr.uniform(0.013, 0.018), ton(), plat=0.45, haut=centre)
        for u in dirs(900, lambda u: u.z > 0.6 or (u.z > 0.42 and u.y < 0)):
            if rr.random() < 0.3: continue
            n_ = normale(u)
            devant = max(0, -u.y)
            flux = V(-0.55 - 0.25*u.x + rr.uniform(-.1,.1), -0.5 - 0.3*devant, 0.55 + 0.3*devant)
            t = (flux - n_*flux.dot(n_)).normalized()
            lg = 0.085 + 0.055*devant + rr.uniform(-.012,.018)
            p0 = pose_sur_crane(u, 0.004)
            p1 = p0 + t*lg*0.45 + n_*(0.036 + 0.018*devant)
            p2 = p0 + t*lg*0.85 + n_*(0.055 + 0.03*devant)
            p3 = p0 + t*lg*1.15 + n_*(0.05 + 0.03*devant) + V(-0.012, 0.012, 0.01)
            meche([p0, p1, p2, p3], rr.uniform(0.013, 0.021), ton(), plat=0.5, haut=centre)
        return
    if coupe in ('couettes', 'queue'):
        liens = [V(sx*0.86, 0.45, -0.05).normalized() for sx in (-1, 1)] if coupe == 'couettes' else [V(0.0, 0.85, 0.52).normalized()]
        for u in dirs(640, haut):
            but = liens[0] if (len(liens) == 1 or u.x < 0) else liens[1]
            if (u - but).length < 0.12: continue
            pts = [vers(u, but, t, 0.010 + 0.016*math.sin(math.pi*min(1, t*1.4))) for t in (0, 0.3, 0.62, 0.95)]
            meche(pts, rr.uniform(0.010, 0.016), ton(), plat=0.45, haut=centre)
        # frange balayée sur le côté
        for i in range(56):
            u0 = V(rr.uniform(-.55,.25), -rr.uniform(.45,.7), rr.uniform(.72,.9)).normalized()
            fin = V(0.75 + rr.uniform(-.1,.15), -0.55, rr.uniform(.15,.45)).normalized()
            pts = [pose_sur_crane(u0, 0.012), vers(u0, fin, 0.35, 0.04), vers(u0, fin, 0.7, 0.034), vers(u0, fin, 1.0, 0.014)]
            meche(pts, rr.uniform(0.009, 0.015), ton(), plat=0.4, haut=centre)
        if coupe == 'couettes':
            for k, sx in enumerate((-1, 1)):
                a = pose_sur_crane(liens[k], 0.025)
                torus(a + V(sx*0.012, 0.004, -0.008), 0.027, 0.013, elast, rot=(0, math.pi/2 - sx*0.5, 0))
                for i in range(72):
                    j = V(rr.uniform(-1,1), rr.uniform(-1,1), 0)
                    p1 = a + V(sx*(0.075 + 0.025*j.x), 0.02 + 0.035*j.y, -0.005 + rr.uniform(-.015,.02))
                    p2 = a + V(sx*(0.095 + 0.04*j.x), 0.01 + 0.05*j.y, -0.12 + rr.uniform(-.03,.02))
                    p3 = a + V(sx*(0.062 + 0.045*j.x), -0.015 + 0.05*j.y, -0.225 + rr.uniform(-.05,.04))
                    meche([a, p1, p2, p3], rr.uniform(0.010, 0.017), ton(), plat=0.6, haut=a + V(0, 0, -0.1))
        else:
            a = pose_sur_crane(liens[0], 0.03)
            torus(a, 0.033, 0.015, elast, rot=(math.pi/2 - 0.5, 0, 0))
            for i in range(95):
                j = V(rr.uniform(-1,1), rr.uniform(-1,1), 0)
                p1 = a + V(0.04*j.x, 0.09 + 0.03*j.y, 0.03 + rr.uniform(-.02,.02))
                p2 = a + V(0.06*j.x + 0.03, 0.13 + 0.04*j.y, -0.09 + rr.uniform(-.03,.02))
                p3 = a + V(0.07*j.x + 0.07, 0.08 + 0.04*j.y, -0.24 + rr.uniform(-.05,.05))
                meche([a, p1, p2, p3], rr.uniform(0.011, 0.018), ton(), plat=0.6, haut=a + V(0, 0, -0.1))
        return
    if coupe == 'long':       # cheveux aux épaules (adultes)
        for u in dirs(560, haut):
            cote = 1 if u.x >= 0 else -1
            bas = V(cote*(0.55 + abs(u.x)*0.45), max(0.05, u.y), -0.15).normalized()
            p0 = pose_sur_crane(u, 0.008)
            p1 = vers(u, bas, 0.55, 0.03); p2 = vers(u, bas, 1.0, 0.032)
            p3 = p2 + V(cote*0.012, 0.01, -rr.uniform(0.07, 0.16))
            meche([p0, p1, p2, p3], rr.uniform(0.012, 0.020), ton(), plat=0.45, haut=centre)

def yeux_(bvh, nom, couleur, regard, peau_o, sourcil):
    """globes, iris, paupières, cils et sourcils ; renvoie (ouverts, fermés)"""
    blanc = mat('sclere', '#f6f2ee', rough=0.16)
    bord = mat('limbe_'+nom, teinte(couleur, 0.45), rough=0.06)
    iris = mat('iris_'+nom, teinte(couleur, 1.05, 1.15), rough=0.05, color2=teinte(couleur, 1.55, 1.1), nscale=38)
    pup = mat('pupille', '#0a0605', rough=0.04)
    cil = mat('cil', '#24140f', rough=0.4)
    glint = mat('reflet', '#ffffff', emit='#ffffff', emit_s=2.2)
    ouverts, fermes = [], []
    Re = 0.047
    haut = lambda a: 39 - 40*min(1, (abs(a)/74)**2.2)
    bas_ = lambda a: -43 + 42*min(1, (abs(a)/74)**2.2)
    for sx in (-1, 1):
        face = surf(bvh, sx*EX, EZ)
        c = V(sx*EX, face.y + Re - 0.012, C.z + EZ)
        sphere(c, Re, blanc, seg=48)
        d = V(regard[0]*0.28, -1, regard[1]*0.22 - 0.03).normalized()
        with collect() as O:
            disque(c, Re*1.006, d, 33, bord)
            disque(c, Re*1.012, d, 29.5, iris)
            disque(c, Re*1.018, d, 15.5, pup)
            sphere(c + d*(Re*1.02) + V(0.010, -0.001, 0.011), 0.0065, glint, seg=12)
            sphere(c + d*(Re*1.02) + V(-0.009, -0.001, -0.008), 0.003, glint, seg=10)
            ph = calotte(c, Re*1.10, haut, lambda a: 92, peau_o, name='paup_h')
            pb = calotte(c, Re*1.085, lambda a: -92, bas_, peau_o, name='paup_b')
            L = []
            for i in range(19):
                a = -72 + 8*i
                e = rad(haut(a)); R_ = Re*1.115
                L.append(c + V(math.sin(rad(a))*math.cos(e), -math.cos(rad(a))*math.cos(e), math.sin(e))*R_)
            tube(L, [0.0016 + 0.0028*math.sin(math.pi*i/18) + (0.0012 if (i < 5) == (sx < 0) and abs(i-9) > 4 else 0) for i in range(19)], cil, seg=8, smoothpath=False)
        with collect() as K:
            calotte(c, Re*1.125, lambda a: -16, lambda a: 80, peau_o, name='clos_h')
            calotte(c, Re*1.12, lambda a: -80, lambda a: -16, peau_o, name='clos_b')
            L = []
            for i in range(17):
                a = -68 + 8.5*i; e = rad(-16 - 9*(1 - (a/68)**2))
                L.append(c + V(math.sin(rad(a))*math.cos(e), -math.cos(rad(a))*math.cos(e), math.sin(e))*Re*1.15)
            tube(L, [0.0015 + 0.003*math.sin(math.pi*i/16) for i in range(17)], cil, seg=8, smoothpath=False)
        ouverts += O; fermes += K
        # sourcil : arc doux, plus épais près du nez
        pts = []
        for x, z in ((-0.040, 0.064), (-0.014, 0.0755), (0.016, 0.0775), (0.043, 0.068)):
            p = surf(bvh, sx*(EX + x), z)
            pts.append(V(p.x, min(p.y, c.y - Re*0.9) - 0.006, p.z))
        tube(pts, [0.0075, 0.0085, 0.0062, 0.002], sourcil, seg=10)
    return ouverts, fermes

def bouche_(bvh, forme, levre):
    lm = mat('levre_%s' % levre, levre, rough=0.38)
    sombre = mat('bouche_int', '#3c0a10', rough=0.6)
    dents = mat('dents', '#f6f1e6', rough=0.22)
    Z = -0.101
    if forme == 'sourire':
        pts = [sur(bvh, x, Z + 0.021*(x/0.052)**2 + (0.003 if x > 0.02 else 0), 0.0012) for x in (-0.052,-0.038,-0.02,0,0.02,0.038,0.052)]
        tube(pts, [0.0012, 0.0028, 0.0038, 0.004, 0.0038, 0.0028, 0.0012], mat('trait_bouche', teinte(levre, 0.55), rough=0.5), seg=10)
        for sx in (-1, 1):
            tube([sur(bvh, sx*0.051, Z+0.029, 0.001), sur(bvh, sx*0.056, Z+0.021, 0.001), sur(bvh, sx*0.054, Z+0.012, 0.0005)], [0.0006, 0.0022, 0.0006], mat('trait_bouche', teinte(levre, 0.55)), seg=8)
        return
    n = 20; W = 0.053
    haut = [-0.086 + 0.010*((2*i/n-1)**2) for i in range(n+1)]
    bas = [-0.086 + 0.010*((2*i/n-1)**2) - 0.047*max(0, 1-(2*i/n-1)**2)**0.75 for i in range(n+1)]
    X = [-W + 2*W*i/n for i in range(n+1)]
    k = 6; vs, fs = [], []
    for j in range(k+1):
        for i in range(n+1):
            vs.append(sur(bvh, X[i], haut[i] + (bas[i]-haut[i])*j/k, 0.0022))
    for j in range(k):
        for i in range(n):
            a = j*(n+1)+i
            fs.append((a, a+n+1, a+n+2, a+1))
    mesh('bouche', vs, fs, sombre)
    tube([sur(bvh, X[i], haut[i]-0.008, 0.0042) for i in range(2, n-1)], [0.0035] + [0.0072]*(n-5) + [0.0035], dents, seg=10)
    tube([sur(bvh, x, -0.1225 + 3.0*x*x, 0.0036) for x in (-0.022, -0.008, 0.008, 0.022)], [0.004, 0.0085, 0.0085, 0.004], mat('langue', '#c65a66', rough=0.4), seg=10)
    tube([sur(bvh, X[i], haut[i], 0.003) for i in range(n+1)], [0.0012] + [0.0036]*(n-1) + [0.0012], lm, seg=10)
    tube([sur(bvh, X[i], bas[i], 0.003) for i in range(n+1)], [0.0012] + [0.0030 + 0.0025*math.sin(math.pi*i/n) for i in range(1, n)] + [0.0012], lm, seg=10)

def chapeau_(chapeau, col, k=0.71):
    """les couvre-chefs (modelés à grande échelle puis ajustés à la tête)"""
    Co = V(0, 0, 1.27)
    hm = mat('chap_'+chapeau, col, rough=0.75, bump=0.35, bscale=60, sheen=0.3)
    gold = mat('or_chap', '#f0bd3c', rough=0.28, metal=1)
    cuir = mat('ruban_cuir', '#6e3618', rough=0.5, bump=0.3, bscale=40)
    with collect() as H:
        if chapeau == 'explo':
            lathe([(0.262, 0.0), (0.33, -0.004), (0.385, 0.012), (0.40, 0.03)], hm, loc=Co+V(0,0,0.155), seg=64, solid=0.018)
            lathe([(0.268, 0.0), (0.262, 0.07), (0.235, 0.14), (0.16, 0.19), (0.06, 0.2), (0.001, 0.19)], hm, loc=Co+V(0,0,0.16), seg=64, solid=0.014)
            torus(Co+V(0,0,0.19), 0.268, 0.026, cuir)
            box(Co+V(0.0,-0.288,0.19), (0.07,0.022,0.05), gold, bevel=0.01)
        elif chapeau == 'sorcier':
            cyl(Co+V(0,0.02,0.17), 0.43, 0.43, 0.025, hm, rot=(-0.1,0,0), bevel=0.01, seg=56)
            tube([Co+V(0,0.02,0.18), Co+V(0,0.03,0.42), Co+V(0.02,0.08,0.62), Co+V(0.14,0.13,0.76), Co+V(0.29,0.13,0.73)],
                 [0.27,0.19,0.11,0.055,0.012], hm, seg=36)
            torus(Co+V(0,0.02,0.2), 0.272, 0.028, gold, rot=(-0.1,0,0))
            et = mat('etoile', '#ffe37a', emit='#ffd34d', emit_s=2.5)
            for (x, z, s) in ((0.02,0.36,0.035),(-0.09,0.28,0.022),(0.11,0.27,0.018),(0.0,0.5,0.016)):
                sphere(Co+V(x,-0.228 + (z-0.28)*0.42,z), s, et, scale=(1,0.4,1))
        elif chapeau == 'feuilles':
            lm = mat('feuille_chap', '#3f8f3a', rough=0.55, color2='#77b83e', nscale=14)
            for i in range(19):
                a = 2*math.pi*i/19
                b = Co + V(math.cos(a)*0.268, math.sin(a)*0.258+0.01, 0.135 + 0.02*math.sin(a*3))
                t = b + V(math.cos(a)*0.08, math.sin(a)*0.08, 0.13 + 0.03*math.sin(i*2.3))
                w = V(-math.sin(a), math.cos(a), 0)*0.055; mid = (b+t)*0.5 + V(math.cos(a)*0.02, math.sin(a)*0.02, 0)
                mesh('f', [b, mid+w, t, mid-w], [(0,1,2,3)], lm)
            torus(Co+V(0,0.01,0.14), 0.272, 0.022, mat('liane_chap', '#6b4a22', rough=0.7))
            sphere(Co+V(0.05,-0.272,0.15), 0.03, mat('baie', '#e23b4e', rough=0.2))
    bpy.context.view_layer.update()
    dz = {'explo': 0.040, 'sorcier': 0.028, 'feuilles': 0.012}.get(chapeau, 0.02)
    T = Matrix.Translation(C + V(0, 0.012, dz)) @ Matrix.Rotation(rad(-13 if chapeau == 'explo' else 0), 4, 'X') @ Matrix.Scale(k, 4) @ Matrix.Translation(-Co)
    for o in list(H):
        o.matrix_world = T @ o.matrix_world
    bpy.context.view_layer.update()

# ───────────── le corps ─────────────
def main_(poignet, direction, sx, sk):
    """une main avec ses doigts légèrement repliés"""
    d = direction.normalized()
    travers = d.cross(V(0, -1, 0.15)).normalized()
    paume_n = d.cross(travers).normalized()
    if paume_n.y > 0: paume_n = -paume_n
    pa = poignet + d*0.032
    parts = [tube([poignet - d*0.015, poignet + d*0.02, pa + d*0.015], [0.022, 0.026, 0.027], sk, seg=14)]
    for i in range(4):
        o = (i - 1.5)*0.0155
        a = pa + d*0.012 + travers*o
        lg = (0.040, 0.047, 0.046, 0.036)[i]
        b = a + d*(lg*0.55) + travers*o*0.22 + paume_n*0.004
        c = b + d*(lg*0.42) - paume_n*0.015
        parts.append(tube([a, b, c], [0.0108, 0.0098, 0.0082], sk, seg=10))
    cote = -travers if travers.x*sx > 0 else travers
    t0 = poignet + d*0.022 + cote*0.022
    parts.append(tube([t0, t0 + d*0.028 + cote*0.016 - paume_n*0.006, t0 + d*0.052 + cote*0.016 - paume_n*0.016], [0.0135, 0.0115, 0.0095], sk, seg=10))
    o = fuse(parts, sk, voxel=0.0042, smooth=2, name='main')
    return figer(o)

def sneaker(a, m, sk_semelle, lacet):
    """basket montante : semelle, tige, bout renforcé, lacets"""
    x, y = a.x, a.y; z = a.z - 0.10
    sole = [sphere((x, y-0.052, z+0.022), 0.066, sk_semelle, scale=(1.0, 1.15, 0.38)),
            sphere((x, y+0.014, z+0.022), 0.060, sk_semelle, scale=(1.0, 1.0, 0.42)),
            box((x, y-0.02, z+0.022), (0.112, 0.085, 0.034), sk_semelle, bevel=0)]
    fuse(sole, sk_semelle, voxel=0.0055, smooth=3)
    tige = [sphere((x, y-0.058, z+0.052), 0.054, m, scale=(1.04, 1.18, 0.66)),
            sphere((x, y-0.012, z+0.062), 0.055, m, scale=(1.0, 1.1, 0.85)),
            tube([(x, y+0.012, z+0.04), (x, y+0.008, z+0.095), (x, y+0.004, z+0.138)], [0.055, 0.047, 0.042], m, seg=16)]
    fuse(tige, m, voxel=0.0055, smooth=4)
    torus((x, y+0.004, z+0.138), 0.038, 0.0095, sk_semelle)
    torus((x, y-0.088, z+0.043), 0.040, 0.007, sk_semelle, scale=(1.05, 0.9, 1), rot=(rad(-14), 0, 0))
    for i in range(3):
        yy = y - 0.078 + i*0.026; zz = z + 0.084 + i*0.0125
        for s in (-1, 1):
            tube([(x - s*0.027, yy - 0.004, zz - 0.006), (x, yy + 0.006, zz + 0.006), (x + s*0.027, yy + 0.016, zz - 0.004)], 0.0042, lacet, seg=6)

def perso(nom, loc=(0,0,0), rot=0, scale=1.0, peau='clair', cheveux='#5a3418', coupe='court', haut='#F2603F', bas='#2d4a6b',
          chaussures='#8a5a30', chapeau=None, chapeau_col='#c92f2f', bras=None, jambes=None, bouche='sourire', yeux='#5b3a1e',
          regard=(0,0), tete=(0,0,0), sac=None, lunettes=False, barbe=None, robe=None, clos=False,
          dessous='#f1ebdd', bandeau=None, besace=None, graine=None):
    rr = random.Random(graine if graine is not None else sum(map(ord, nom))*13)
    adulte = bool(robe)
    with collect() as objs:
        teint, joue, levre = SKINS[peau]
        sk = peau_mat()
        ct, cj, cl = srgb(teint), srgb(joue), srgb(levre)
        haut_m = mat('haut_'+nom, haut, rough=0.85, sheen=0.35, bump=0.22, bscale=140)
        liserai = mat('lis_'+nom, teinte(haut, 0.72), rough=0.8, sheen=0.3, bump=0.2, bscale=140)
        dessous_m = mat('dessous_'+dessous, dessous, rough=0.9, sheen=0.3, bump=0.14, bscale=160)
        jean = mat('bas_'+nom, bas, rough=0.88, color2=teinte(bas, 1.22), nscale=26, bump=0.3, bscale=130)
        revers = mat('revers_'+nom, teinte(bas, 1.45, 0.75), rough=0.9, bump=0.3, bscale=130)
        chaus = mat('chaus_'+nom, chaussures, rough=0.6, bump=0.22, bscale=70)
        semelle = mat('semelle', '#e6d8bc', rough=0.6)
        chaussette = mat('chaussette', '#efe6d6', rough=0.9, bump=0.2, bscale=120)
        cuir = mat('cuir_perso', '#5a3518', rough=0.5, bump=0.3, bscale=45)
        or_ = mat('or_boucle', '#e3b04a', rough=0.3, metal=1)
        peau_uni = lambda o: (colorer(o, lambda co: ct), o)[1]

        bras = bras or bras_()
        mains = []
        # ── jambes ──
        jambes = jambes or [[(-0.072,0,0.70),(-0.092,-0.004,0.41),(-0.108,0.004,0.115)], [(0.072,0,0.70),(0.092,-0.004,0.41),(0.108,0.004,0.115)]]
        if not robe:
            for J in jambes:
                h, g_, a = (V(*p) for p in J)
                mollet = g_.lerp(a, 0.34) + V(0, 0.008, 0)
                jb = fuse([tube([h, h.lerp(g_, 0.6), g_, mollet, g_.lerp(a, 0.7), a], [0.056, 0.046, 0.039, 0.047, 0.031, 0.029], sk, seg=20),
                           sphere(g_ + V(0, -0.012, 0), 0.031, sk)], sk, voxel=0.006, smooth=4)
                figer(jb); colorer(jb, lambda co, g0=g_: mix(ct, cj, 0.35*gauss((co - g0 - V(0,-0.04,0)).length, 0.035)))
                cyl((a.x, a.y, a.z+0.022), 0.034, 0.036, 0.055, chaussette)
                torus((a.x, a.y, a.z+0.05), 0.033, 0.0075, chaussette)
                sneaker(a, chaus, semelle, semelle)
                e = h.lerp(g_, 0.80)
                tube([h + V(0,0,-0.02), h.lerp(e, 0.5), e], [0.064, 0.068, 0.064], jean, seg=28, cap=False)
                d = (e - h).normalized()
                t = torus((0,0,0), 0.061, 0.018, revers)
                t.location = e; t.rotation_euler = (-d).to_track_quat('Z', 'Y').to_euler()
            loft([(0.628,0.095,0.08), (0.665,0.138,0.104), (0.72,0.138,0.103), (0.765,0.127,0.097)], jean, fermer=True)
            loft([(0.748,0.132,0.102), (0.785,0.131,0.101)], cuir, solid=0.006)
            box((0, -0.109, 0.766), (0.048, 0.012, 0.036), or_, bevel=0.005)
            for sx in (-1, 1):   # poches
                tube([(sx*0.045,-0.101,0.738),(sx*0.075,-0.093,0.70),(sx*0.112,-0.062,0.69)], 0.0028, revers, seg=6)
            # tee-shirt et chemise ouverte
            buste = [(0.752,0.124,0.094), (0.82,0.118,0.090), (0.90,0.132,0.095), (0.975,0.147,0.098), (1.03,0.146,0.093), (1.068,0.112,0.076), (1.092,0.064,0.058), (1.11,0.050,0.050)]
            loft(buste, dessous_m)
            torus((0,0,1.104), 0.052, 0.008, dessous_m)
            ch = [(z, rx+0.011, ry+0.011) for z, rx, ry in buste[:-1]]
            ch[0] = (0.735, 0.130, 0.103)
            loft(ch, haut_m, arc=(30, 330), solid=0.007)
            for s in (-1, 1):
                bord_ = []
                for z, rx, ry in ch:
                    t = rad(30*s); bord_.append(((rx+0.004)*math.sin(t), -(ry+0.008)*math.cos(t), z))
                tube(bord_, 0.0065, liserai, seg=8)
                # col rabattu
                mesh('col', [(s*0.022,-0.064,1.098), (s*0.085,-0.062,1.088), (s*0.104,-0.116,1.035), (s*0.052,-0.120,1.052)],
                     [(0,1,2,3)], liserai, smooth=False).modifiers.new('so', 'SOLIDIFY').thickness = 0.009
            for i in range(4):
                z = 0.80 + i*0.062
                sphere((-0.071 - i*0.0048, -0.093 - min(i, 2)*0.005, z), 0.0085, semelle, scale=(1,0.5,1), seg=12)
        else:
            robe_s = [(0.045,0.225,0.19), (0.09,0.215,0.182), (0.40,0.165,0.14), (0.72,0.125,0.102), (0.80,0.118,0.095), (0.95,0.148,0.103), (1.03,0.150,0.096), (1.072,0.115,0.08), (1.10,0.058,0.055)]
            loft(robe_s, haut_m)
            gal = mat('galon', '#e8b23a', rough=0.3, metal=0.9)
            torus((0,0,0.075), 0.218, 0.017, gal, scale=(1,0.84,1))
            loft([(0.745,0.133,0.11), (0.79,0.131,0.108)], gal, solid=0.008)
            tube([(0,-0.112,0.76), (0.02,-0.135,0.62), (0.035,-0.15,0.50)], 0.012, gal, seg=8)
            sphere((0.038,-0.152,0.485), 0.022, gal)
            torus((0,0,1.092), 0.062, 0.014, gal)
            for sx in (-1, 1):
                sphere((sx*0.1, -0.13, 0.045), 0.06, chaus, scale=(0.9,1.4,0.6))
        # ── bras ──
        for k, (s, e, h) in enumerate(bras):
            s, e, h = V(*s), V(*e), V(*h)
            sx = -1 if k == 0 else 1
            d = (h - e).normalized(); poignet = h - d*0.045
            if robe:
                tube([s, s.lerp(e, 0.55), e, e.lerp(poignet, 0.55), e.lerp(poignet, 0.92)], [0.062, 0.050, 0.046, 0.052, 0.064], haut_m, seg=24, cap=False)
                t = torus((0,0,0), 0.058, 0.011, mat('galon', '#e8b23a'))
                t.location = e.lerp(poignet, 0.92); t.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
                sphere(s, 0.063, haut_m)
                av = tube([e.lerp(poignet, 0.7), poignet + d*0.01], [0.027, 0.023], sk, seg=16); peau_uni(av)
            else:
                m1 = s.lerp(e, 0.62)
                sp = sphere(s, 0.050, haut_m)
                fuse([sp, tube([s, s.lerp(e, 0.35), m1], [0.050, 0.044, 0.041], haut_m, seg=24)], haut_m, voxel=0.006, smooth=3)
                t = torus((0,0,0), 0.037, 0.0105, liserai)
                t.location = m1; t.rotation_euler = (e - s).to_track_quat('Z', 'Y').to_euler()
                av = fuse([tube([s.lerp(e, 0.5), e, e.lerp(poignet, 0.3), e.lerp(poignet, 0.75), poignet + d*0.012], [0.032, 0.0285, 0.032, 0.024, 0.0215], sk, seg=20),
                           sphere(e, 0.029, sk)], sk, voxel=0.0055, smooth=4)
                figer(av); colorer(av, lambda co: ct)
            mn = main_(poignet, d, sx, sk)
            colorer(mn, lambda co, p=poignet, d_=d: mix(ct, cj, 0.45*max(0, min(1, ((co - p).dot(d_) - 0.05)/0.05))))
            mains.append(h.copy())
        # ── cou ──
        cou = tube([(0,0.006,1.07), (0,0.004,1.14), (0,0.002,1.20)], [0.049, 0.046, 0.052], sk, seg=24); peau_uni(cou)
        # ── sac à dos et besace ──
        if sac:
            sm = mat('sac_'+nom, sac, rough=0.8, bump=0.45, bscale=80, color2=teinte(sac, 0.86), nscale=30)
            sm2 = mat('sac2_'+nom, teinte(sac, 0.72), rough=0.8, bump=0.45, bscale=80)
            box((0, 0.165, 0.90), (0.245, 0.135, 0.30), sm, bevel=0.06, smooth=True)
            box((0, 0.245, 0.845), (0.175, 0.05, 0.14), sm2, bevel=0.022, smooth=True)
            box((0, 0.175, 1.035), (0.25, 0.14, 0.06), sm2, bevel=0.028, smooth=True)
            cuir_s = mat('bretelle_'+nom, teinte(sac, 0.62), rough=0.6, bump=0.35, bscale=60)
            for sx in (-1, 1):
                sangle([(sx*0.078,0.10,1.05), (sx*0.092,0.035,1.108), (sx*0.098,-0.062,1.092), (sx*0.104,-0.104,1.02), (sx*0.104,-0.108,0.93), (sx*0.112,-0.098,0.855), (sx*0.136,-0.02,0.83), (sx*0.11,0.11,0.82)], 0.034, cuir_s)
                box((sx*0.104,-0.122,0.93), (0.042,0.012,0.028), or_, bevel=0.004)
        if besace:
            bm_ = mat('besace_'+nom, besace, rough=0.6, bump=0.45, bscale=50)
            sangle([(0.13,0.06,1.045), (0.085,-0.09,1.045), (0.0,-0.122,0.93), (-0.09,-0.118,0.83), (-0.16,-0.07,0.75), (-0.17,-0.02,0.71)], 0.03, cuir)
            box((-0.178, -0.035, 0.665), (0.07, 0.125, 0.11), bm_, bevel=0.028, smooth=True)
            box((-0.190, -0.04, 0.703), (0.07, 0.132, 0.045), cuir, bevel=0.018, smooth=True)
            sphere((-0.229, -0.04, 0.688), 0.009, or_, seg=10)
        # ── tête ──
        with collect() as T:
            tete_o = sculpter_tete(sk, adulte)
            def teint_(co):
                c = ct
                for sx in (-1, 1):
                    c = mix(c, cj, 0.55*gauss((co - V(sx*0.098, -0.14, C.z-0.052)).length, 0.042))
                    c = mix(c, cj, 0.45*gauss((co - V(sx*0.205, 0.01, C.z-0.022)).length, 0.028))
                c = mix(c, cj, 0.5*gauss((co - V(0, -0.21, C.z-0.047)).length, 0.022))
                if co.y < -0.1:
                    u = co.x/0.047
                    if abs(u) < 1:
                        w = 1 - u*u
                        if bouche == 'sourire':
                            zb = C.z - 0.101 + 0.021*(co.x/0.052)**2
                            c = mix(c, cl, 0.85*w**0.6*gauss(co.z - (zb - 0.0085), 0.0065))
                            c = mix(c, cl, 0.55*w**0.6*gauss(co.z - (zb + 0.0055), 0.0038))
                return c
            colorer(tete_o, teint_)
            bvh = BVHTree.FromPolygons([v.co.copy() for v in tete_o.data.vertices], [tuple(p.vertices) for p in tete_o.data.polygons])
            peau_o = mat('paupiere_'+peau, teinte(teint, 0.97), rough=0.52, sss=0.3)
            clair_ = cheveux.lower() in ('#f4f4f4', '#e8e8e8')
            sourcil = mat('sourcil_'+nom, '#d9d6d2' if clair_ else teinte(cheveux, 0.72), rough=0.6, bump=0.4, bscale=80)
            ouverts, fermes = yeux_(bvh, nom, yeux, regard, peau_o, sourcil)
            if not barbe or True: bouche_(bvh, bouche, levre)
            if lunettes:
                lm = mat('monture', '#2b3342', rough=0.25, metal=0.5)
                yg = surf(bvh, EX, EZ).y - 0.043
                for sx in (-1, 1):
                    torus((sx*EX, yg, C.z+EZ-0.003), 0.056, 0.0048, lm, rot=(math.pi/2, 0, 0), seg=64)
                    tube([(sx*(EX+0.056), yg+0.004, C.z+0.008), (sx*0.19, -0.10, C.z+0.012), (sx*0.212, 0.01, C.z+0.0), (sx*0.205, 0.04, C.z-0.02)], 0.0042, lm, seg=8)
                tube([(-0.017, yg, C.z+0.008), (0, yg-0.006, C.z+0.018), (0.017, yg, C.z+0.008)], 0.0042, lm, seg=8)
            elast = mat('elast_'+nom, teinte(haut, 1.05, 1.2), rough=0.5)
            if coupe: chevelure(coupe, cheveux, chapeau, rr, elast)
            if bandeau:
                bm_ = mat('bandeau_'+nom, bandeau, rough=0.75, bump=0.3, bscale=90)
                def bd(a, h=0.029):
                    u = V(math.cos(a), math.sin(a), 0)
                    y = math.sin(a)
                    z = 0.64 - 0.42*max(0, y)
                    u = V(math.cos(a)*math.sqrt(1-z*z), math.sin(a)*math.sqrt(1-z*z), z)
                    return pose_sur_crane(u, h)
                sangle([bd(2*math.pi*i/36 + math.pi/2) for i in range(37)], 0.03, bm_, epais=0.007, centre=(0, 0))
            if barbe:
                tons = [cheveu('barbe%d_%s' % (i, barbe), teinte(barbe, l), rough=0.5) for i, l in enumerate((0.9, 0.96, 1.0))]
                for i in range(300):
                    a = rr.uniform(-1, 1); x = 0.150*a
                    z0 = -0.060 - 0.085*(1 - abs(a)**1.6) - rr.uniform(0, 0.045)
                    if abs(x) < 0.052 and z0 > -0.135: z0 = -0.135 - rr.uniform(0, 0.02)
                    p0 = sur(bvh, x, max(z0, -0.165), 0.004)
                    lg = 0.075 + 0.17*(1 - abs(a))**0.8 + rr.uniform(-.02, .02)
                    p1 = p0 + V(x*0.12, -0.035, -lg*0.4); p2 = p0 + V(-x*0.3, -0.03 - rr.uniform(0, .015), -lg)
                    meche([p0, p1, p2], rr.uniform(0.009, 0.015), tons[rr.randrange(3)], plat=0.5, haut=V(0, 0.1, p0.z))
                for sx in (-1, 1):
                    for j in range(16):
                        p0 = sur(bvh, sx*rr.uniform(0.004, 0.02), -0.070 - rr.uniform(0, 0.006), 0.006)
                        p1 = sur(bvh, sx*0.055, -0.078 - rr.uniform(0, 0.012), 0.016)
                        p2 = sur(bvh, sx*0.095, -0.115 - rr.uniform(0, 0.03), 0.01)
                        meche([p0, p1, p2], rr.uniform(0.006, 0.010), tons[2], plat=0.7, haut=V(0, 0.1, p0.z))
            if chapeau in ('explo', 'sorcier', 'feuilles'):
                chapeau_(chapeau, chapeau_col)
        head = group(list(T), name='tete_grp')
        # inclinaison de la tête autour du cou
        pivot = V(0, 0, 1.14)
        bpy.context.view_layer.update()
        for o in list(T):
            if o.parent is head: o.matrix_parent_inverse = Matrix.Translation(-pivot)
        head.location = pivot; head.rotation_euler = tete
        head.scale = (1.09,)*3 if not adulte else (1.02,)*3
    g = group(list(objs), loc, (0,0,rot), (scale,)*3, name=nom)
    bpy.context.view_layer.update()
    for o in fermes: o.hide_render = not clos
    for o in ouverts: o.hide_render = clos
    info = {'g': g, 'objs': list(objs) + [g], 'head': list(T), 'ouverts': ouverts, 'fermes': fermes, 'mains': [g.matrix_world @ p for p in mains]}
    return info

# les quatre explorateurs (un par lettre)
EXPLO = {
    'A': dict(nom='A', peau='clair', cheveux='#b8521c', coupe='couettes', haut='#d9482f', bas='#3a5878', yeux='#4d7a2c', sac='#8a6a48', tete=(0, 0.05, 0)),
    'B': dict(nom='B', peau='fonce', cheveux='#1c100b', coupe='afro', haut='#14898e', bas='#6d5433', chapeau='explo', chapeau_col='#c99a58', yeux='#5a3216', sac='#4f6b3e', tete=(0, -0.03, 0)),
    'C': dict(nom='C', peau='dore', cheveux='#2a1609', coupe='queue', haut='#e8a51c', bas='#34495f', yeux='#5c3514', sac='#a8452f', tete=(0, -0.05, 0)),
    'D': dict(nom='D', peau='clair', cheveux='#d99a36', coupe='court', haut='#6a4fbf', bas='#495236', yeux='#2f6fa8', lunettes=True, sac='#7a5638', besace='#8c5a2e', tete=(0, 0.04, 0)),
}

def explorateur(l, **kw):
    d = dict(EXPLO[l]); d.update(kw); d['scale'] = d.get('scale', 1.0)*1.08; return perso(**d)

def bras_(g=None, d=None):
    """bras : 'bas', 'haut' (joie), 'salut', 'montre' (tend le bras), 'tient' (devant soi), 'hanche', 'front'"""
    def un(sx, p):
        s = (sx*0.138, 0.004, 1.035)
        P = {'bas': [(0.200,0.012,0.875), (0.232,-0.030,0.690)],
             'haut': [(0.300,-0.020,1.150), (0.335,-0.060,1.375)],
             'salut': [(0.300,-0.030,0.985), (0.345,-0.085,1.205)],
             'montre': [(0.255,-0.085,0.935), (0.395,-0.195,0.995)],
             'cote': [(0.275,-0.010,0.945), (0.450,-0.050,0.990)],
             'tient': [(0.215,-0.045,0.865), (0.085,-0.200,0.890)],
             'hanche': [(0.285,0.040,0.885), (0.150,-0.040,0.765)],
             'front': [(0.300,-0.070,1.060), (0.215,-0.160,1.395)]}[p]
        return [s] + [(sx*x, y, z) for x, y, z in P]
    return [un(-1, g or 'bas'), un(1, d or 'bas')]

def perroquet(loc, rot=0, scale=1.0, clos=False):
    ouverts, fermes = [], []
    with collect() as objs:
        red = mat('perro_rouge', '#e2332c', rough=0.5, bump=0.3, bscale=50)
        yel = mat('perro_jaune', '#ffc61f', rough=0.5, bump=0.3, bscale=50)
        blu = mat('perro_bleu', '#1a6fd1', rough=0.5, bump=0.3, bscale=50)
        beak = mat('bec', '#33241c', rough=0.25)
        horn = mat('bec2', '#f3e3c3', rough=0.3)
        fuse([sphere((0,0,0.22), 0.13, red, scale=(1,0.95,1.35)), sphere((0,-0.01,0.42), 0.115, red)], red, voxel=0.009, smooth=4)
        sphere((0,-0.075,0.19), 0.085, yel, scale=(1,0.7,1.45))
        for sx in (-1,1):
            tube([(sx*0.10,0.0,0.31), (sx*0.16,0.03,0.19), (sx*0.11,0.08,0.02)], [0.055,0.07,0.008], blu, seg=14)
            sphere((sx*0.12,0.02,0.26), 0.052, yel, scale=(0.55,0.8,1.3))
            sphere((sx*0.055,-0.098,0.45), 0.038, mat('oeil_blanc', '#ffffff', rough=0.1), scale=(1,0.5,1))
            with collect() as O:
                sphere((sx*0.055,-0.117,0.45), 0.019, mat('pupille', '#0b0604', rough=0.05), scale=(1,0.5,1))
                sphere((sx*0.055+0.008,-0.128,0.46), 0.006, mat('reflet', '#ffffff', emit='#ffffff', emit_s=2.5))
            with collect() as K:
                sphere((sx*0.055,-0.101,0.45), 0.043, red, scale=(1,0.58,1.04))
                tube([(sx*0.055-0.03,-0.128,0.45), (sx*0.055,-0.13,0.438), (sx*0.055+0.03,-0.128,0.45)], 0.005, beak, seg=6)
            ouverts += O; fermes += K
            tube([(sx*0.05,0.0,0.07), (sx*0.055,-0.05,0.0)], [0.022,0.016], beak)
        tube([(0,-0.09,0.43), (0,-0.17,0.425), (0,-0.19,0.37), (0,-0.165,0.34)], [0.052,0.042,0.022,0.004], horn, seg=16)
        tube([(0,-0.09,0.38), (0,-0.14,0.355)], [0.03,0.008], beak)
        for k,(c,dx) in enumerate(((blu,-0.035),(red,0.0),(yel,0.035))):
            tube([(dx*0.5,0.09,0.13), (dx,0.17,-0.04), (dx*2,0.22,-0.22 - 0.03*(k==1))], [0.035,0.028,0.006], c, seg=10)
        for i in range(3):
            tube([(0,-0.02+i*0.035,0.52), (0,0.0+i*0.055,0.58), (0,0.05+i*0.07,0.60)], [0.018,0.014,0.003], yel if i%2 else red)
    g = group(list(objs), loc, (0,0,rot), (scale,)*3, name='perroquet')
    bpy.context.view_layer.update()
    for o in fermes: o.hide_render = not clos
    return {'g': g, 'objs': list(objs)+[g], 'head': list(objs), 'ouverts': ouverts, 'fermes': fermes, 'mains': []}
