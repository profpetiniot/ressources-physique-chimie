# © 2026 Claude PETINIOT – Tous droits réservés
# Personnages modelés en 3D dans le style des films d'animation (enfants explorateurs, gardien, sorcier, perroquet)
import math, colorsys
from lib import *
from mathutils.bvhtree import BVHTree
import numpy as np

def rad(d): return math.radians(d)

def teinte(h, lum=1.0, sat=1.0):
    h = h.lstrip('#'); r, g, b = (int(h[i:i+2], 16)/255 for i in (0, 2, 4))
    a, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(a, max(0, min(1, l*lum)), max(0, min(1, s*sat)))
    return '#%02x%02x%02x' % (round(r*255), round(g*255), round(b*255))

# peau, joues, lèvres
SKINS = {'clair': ('#EFB38C', '#E4705E', '#C25E55'), 'dore': ('#D59A6C', '#C7694F', '#A8524A'),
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

def cheveu(nom, couleur, rough=0.36):
    """matière de cheveux : lisse et soyeuse, à peine nuancée dans le sens de la mèche"""
    if nom in MATS: return MATS[nom]
    m = mat(nom, couleur, rough=rough, spec=0.4)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector']); mp.inputs['Scale'].default_value = (16, 1.0, 1)
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.0; no.inputs['Detail'].default_value = 2
    nt.links.new(mp.outputs['Vector'], no.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.34; ramp.color_ramp.elements[0].color = srgb(teinte(couleur, 0.86))
    ramp.color_ramp.elements[1].position = 0.70; ramp.color_ramp.elements[1].color = srgb(teinte(couleur, 1.14))
    nt.links.new(no.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.14; bp.inputs['Distance'].default_value = 0.006
    nt.links.new(no.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def meche(pts, larg, m, plat=0.55, seg=20, haut=None, name='meche', base=0.72, stries=0.06):
    """mèche de cheveux : section ovale, légèrement cannelée, qui s'affine jusqu'à la pointe"""
    path = chemin(pts, 10); n = len(path); verts, faces = [], []
    haut = haut or V(0, 0, 0)
    prev = None
    for i, p in enumerate(path):
        t = i/(n-1)
        d = (path[min(i+1, n-1)] - path[max(i-1, 0)]).normalized()
        nrm = (p - haut); nrm = (nrm - d*nrm.dot(d))
        nrm = nrm.normalized() if nrm.length > 1e-5 else d.orthogonal().normalized()
        if prev is not None and nrm.dot(prev) < 0: nrm = -nrm
        prev = nrm; cote = d.cross(nrm).normalized()
        w = larg*max(0.05, (base + 1.45*t)*(1 - t**2.0))
        for j in range(seg):
            a = 2*math.pi*j/seg
            r = 1 + stries*math.cos(a*5) if seg >= 16 else 1
            verts.append(p + cote*math.cos(a)*w*r + nrm*math.sin(a)*w*plat*r)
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
C = V(0, 0, 1.345)                       # centre de la tête
RX, RY, RZ = 0.195, 0.180, 0.200
EX, EZ = 0.076, -0.006                   # position des yeux
def smooth01(d, w=0.0022): return np.clip(d/w + 0.5, 0, 1)

def crane_np(ux, uy, uz):
    """crâne (coordonnées relatives au centre) : front large, joues rondes, petit menton"""
    bas = np.clip(-uz, 0, 1); k = bas**1.9
    x = ux*RX*(1 - 0.25*k)
    z = uz*RZ*(1 - 0.08*bas)
    y = uy*RY*np.where(uy > 0, 1 - 0.34*k, 1 - 0.03*k)
    y = y - 0.012*np.exp(-((ux**2 + (uz + 0.80)**2)/0.25**2))*np.clip(-uy/0.35, 0, 1)
    return x, y, z

def point_tete(u):
    x, y, z = crane_np(np.float64(u.x), np.float64(u.y), np.float64(u.z))
    return C + V(float(x), float(y), float(z))

# contour des yeux : t va de -1 à 1, d'un coin à l'autre
OEIL_A = 0.043
def oeil_haut(t, sx): return EZ + 0.035*np.clip(1 - np.abs(t)**2.2, 0, 1)**0.72 + 0.0035*sx*t
def oeil_bas(t, sx):  return EZ - 0.029*np.clip(1 - np.abs(t)**2.2, 0, 1)**0.80 + 0.0035*sx*t

def bouche_fermee(X): return -0.096 + 0.021*(X/0.052)**2

def mix_np(c, couleur, f):
    f = np.clip(f, 0, 1)[:, None]
    return c*(1 - f) + np.array(couleur[:3])*f

def mesh_couleurs(nom, co, faces, col, m):
    me = bpy.data.meshes.new(nom); me.from_pydata(co.tolist(), [], faces); me.update()
    me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    ca = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT')
    rgba = np.ones((len(co), 4)); rgba[:, :3] = col
    ca.data.foreach_set('color', rgba.astype(np.float32).ravel())
    me.materials.append(m)
    return link(bpy.data.objects.new(nom, me))

def grille(n, k, boucle=False):
    f = []
    for j in range(n-1):
        for i in range(k if boucle else k-1):
            a = j*k + i; b = j*k + (i+1) % k
            f.append((a, b, b+k, a+k))
    return f

def tete_lisse(sk, forme, ct, cj, cl):
    nt, nph = 300, 360
    t = np.linspace(-math.pi, math.pi, nph, endpoint=False)
    E, Ph = np.meshgrid(np.linspace(-math.pi/2, math.pi/2, nt), t - 0.45*np.sin(t), indexing='ij')
    ux = (np.cos(E)*np.sin(Ph)).ravel(); uy = (-np.cos(E)*np.cos(Ph)).ravel(); uz = np.sin(E).ravel()
    x, y, z = crane_np(ux, uy, uz)
    f = np.clip(-uy/0.35, 0, 1); f = f*f*(3 - 2*f)          # pondération « face avant »
    X, Z = x.copy(), z.copy()
    g = lambda a, b, p=2.0: np.exp(-(np.hypot(a, b))**p)
    for sx in (-1, 1):
        joue = g((X - sx*0.108)/0.056, (Z + 0.063)/0.050)
        y = y - f*0.013*joue; x = x + sx*f*0.008*joue
        y = y + f*0.015*g((X - sx*EX)/0.055, (Z - EZ)/0.050, 2.6)          # orbites
        y = y - f*0.013*g((X - sx*0.0195)/0.0125, (Z + 0.057)/0.0112, 2.6)  # ailes du nez
    y = y - f*0.040*g(X/0.0235, (Z + 0.050)/0.0205, 2.8)                     # bout du nez, rond
    y = y - f*0.010*g(X/0.0135, (Z + 0.020)/0.030)                           # arête douce
    y = y + f*0.0035*g(X/0.022, (Z + 0.070)/0.006)
    if forme == 'sourire':
        zb = bouche_fermee(X)
        w = np.clip(1 - (X/0.057)**4, 0, 1)
        y = y + f*0.0048*w*np.exp(-((Z - zb)/0.0030)**2)
        y = y - f*0.0026*w*np.exp(-((Z - zb - 0.0068)/0.0045)**2)
        y = y - f*0.0046*np.clip(1 - (X/0.045)**2, 0, 1)*np.exp(-((Z - zb + 0.0105)/0.0068)**2)
        for sx in (-1, 1):
            y = y + f*0.0042*g((X - sx*0.056)/0.0062, (Z - bouche_fermee(0.055) - 0.002)/0.0075)
    else:
        W = 0.051; s = X/W
        zt = -0.083 + 0.012*s**2
        zo = zt - 0.046*np.clip(1 - s**2, 0, 1)**0.8
        dans = smooth01(zt - Z)*smooth01(Z - zo)*smooth01((1 - np.abs(s))*W)
        dents = dans*smooth01(Z - (zt - 0.012), 0.0014)
        langue = dans*np.clip((1 - np.hypot(X/0.031, (Z + 0.129)/0.015))*7, 0, 1)
        y = y + f*(0.026*dans - 0.019*dents - 0.012*langue)
        w = np.clip(1 - s**4, 0, 1)
        lh = w*np.exp(-((Z - zt - 0.0028)/0.0038)**2)*(1 - dans)
        lb = w*np.exp(-((Z - zo + 0.0058)/0.0052)**2)*(1 - dans)
        y = y - f*(0.0028*lh + 0.0042*lb)
    co = np.stack([x + C.x, y + C.y, z + C.z], 1)

    # ── couleurs ──
    col = np.tile(np.array(ct[:3]), (len(co), 1))
    sombre = np.array(ct[:3])*np.array((0.55, 0.36, 0.33))
    X, Y, Z = x, y, z
    for sx in (-1, 1):
        col = mix_np(col, cj, 0.66*np.exp(-(((X - sx*0.112)/0.050)**2 + ((Y + 0.135)/0.07)**2 + ((Z + 0.058)/0.040)**2)))
        u_ = (X - sx*EX)/(OEIL_A*1.08)
        dedans = np.clip(1 - u_**2, 0, 1)
        col = mix_np(col, sombre, f*0.34*dedans*np.exp(-((Z - oeil_haut(u_, sx) - 0.0155)/0.0030)**2))   # pli de paupière
        col = mix_np(col, cj, f*0.20*np.exp(-(np.hypot((X - sx*EX)/0.055, (Z - EZ)/0.047))**2.6))
    col = mix_np(col, cj, f*0.75*g(X/0.027, (Z + 0.050)/0.023))
    for sx in (-1, 1):
        col = mix_np(col, sombre, f*0.55*g((X - sx*0.0145)/0.0060, (Z + 0.0655)/0.0042))                 # narines
    if forme == 'sourire':
        zb = bouche_fermee(X)
        w = np.clip(1 - (X/0.052)**2, 0, 1)**0.55
        col = mix_np(col, cl, f*0.88*w*np.exp(-((Z - zb + 0.0092)/0.0064)**2))
        col = mix_np(col, cl, f*0.66*w*np.exp(-((Z - zb - 0.0048)/0.0040)**2))
        w2 = np.clip(1 - (X/0.056)**6, 0, 1)
        col = mix_np(col, np.array(cl[:3])*0.28, f*0.92*w2*np.exp(-((Z - zb)/0.0024)**2))
        for sx in (-1, 1):
            col = mix_np(col, sombre, f*0.5*g((X - sx*0.0565)/0.0038, (Z - bouche_fermee(0.055) - 0.002)/0.0058))
    else:
        col = mix_np(col, cl, f*0.9*np.clip(lh + lb, 0, 1))
        col = mix_np(col, srgb('#3d070d'), f*dans)
        col = mix_np(col, srgb('#c8556a'), f*langue)
        col = mix_np(col, srgb('#f7f3ea'), f*dents)
    o = mesh_couleurs('tete', co, grille(nt, nph, True), col, sk)
    return o

def oreille(sx, sk, ct, cj):
    nt, nph = 80, 96
    E, Ph = np.meshgrid(np.linspace(-math.pi/2, math.pi/2, nt), np.linspace(-math.pi, math.pi, nph, endpoint=False), indexing='ij')
    ux = (np.cos(E)*np.sin(Ph)).ravel(); uy = (-np.cos(E)*np.cos(Ph)).ravel(); uz = np.sin(E).ravel()
    hors = np.clip(sx*ux, 0, 1)
    creux = np.exp(-((uy + 0.08)/0.52)**2 - ((uz + 0.05)/0.56)**2)*np.clip(hors*2.5, 0, 1)
    ens = 1 + 0.14*uz
    x = sx*(RX - 0.004) + ux*0.021 - sx*0.017*creux
    y = 0.020 + uy*0.030*ens + uz*0.006
    z = -0.020 + uz*0.043
    co = np.stack([x + C.x, y + C.y, z + C.z], 1)
    col = mix_np(np.tile(np.array(ct[:3]), (len(co), 1)), cj, 0.35 + 0.5*creux)
    return mesh_couleurs('oreille', co, grille(nt, nph, True), col, sk)

def yeux_(bvh, nom, couleur, regard, sk, ct, cj, sourcil):
    """yeux peints sur une surface lisse, paupières, cils et sourcils ; renvoie (ouverts, fermés)"""
    om = mat('oeil_mat', '#ffffff', rough=0.12, spec=0.35)
    nt_ = om.node_tree; b = nt_.nodes['Principled BSDF']
    if not nt_.nodes.get('col_oeil'):
        at = nt_.nodes.new('ShaderNodeAttribute'); at.name = 'col_oeil'; at.attribute_name = 'col'
        nt_.links.new(at.outputs['Color'], b.inputs['Base Color'])
        nt_.links.new(at.outputs['Color'], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = 0.10
    cil = mat('cil', '#2a1710', rough=0.45)
    glint = mat('reflet', '#ffffff', emit='#ffffff', emit_s=2.4)
    iris = np.array(srgb(teinte(couleur, 1.0, 1.1))[:3]); clair = np.array(srgb(teinte(couleur, 1.9, 1.05))[:3])
    fonce = np.array(srgb(teinte(couleur, 0.38))[:3])
    lid_c = np.array(ct[:3])*0.93 + np.array(cj[:3])*0.07
    ouverts, fermes = [], []

    def devant(x, z, avance): 
        p = surf(bvh, float(x), float(z)); return V(p.x, p.y - avance, p.z)

    for sx in (-1, 1):
        cx = sx*EX
        nu, nv = 110, 80
        tt = np.linspace(-1, 1, nu)
        vv = np.linspace(0, 1, nv)
        T_, Vv = np.meshgrid(tt, vv, indexing='xy')
        zb_, zh_ = oeil_bas(T_, sx), oeil_haut(T_, sx)
        Xg = (cx + OEIL_A*T_).ravel(); Zg = (zb_ + (zh_ - zb_)*Vv).ravel(); Th = T_.ravel(); Zh = zh_.ravel(); vr = Vv.ravel()
        bombe = 0.0105*np.clip(1 - Th**2, 0, 1)**0.5*np.clip(np.sin(math.pi*np.clip(vr, 0.02, 0.98)), 0, 1)**0.6
        co = np.array([devant(a, c_, 0.0012 + d) for a, c_, d in zip(Xg, Zg, bombe)])
        ix = cx + 0.007*regard[0] - sx*0.0025; iz = EZ - 0.0005 + 0.006*regard[1]
        d = np.hypot(Xg - ix, Zg - iz)
        col = np.tile(np.array(srgb('#f4efec')[:3]), (len(co), 1))
        col = mix_np(col, srgb('#d8b7ae'), 0.55*np.abs(Th)**3)
        R_i = 0.0262
        disc = smooth01(R_i - d, 0.0012)
        bas_iris = np.clip((iz - Zg)/R_i*0.9 + 0.25, 0, 1)*np.clip(1 - (d/R_i)**4, 0, 1)
        ang = np.arctan2(Zg - iz, Xg - ix)
        ci = iris[None, :]*(1 + 0.12*np.sin(ang*27) + 0.08*np.sin(ang*11 + 1))[:, None]
        ci = ci*(1 - bas_iris[:, None]) + clair[None, :]*bas_iris[:, None]
        anneau = smooth01(d - R_i*0.80, 0.004)[:, None]
        ci = ci*(1 - anneau) + fonce[None, :]*anneau
        col = col*(1 - disc[:, None]) + ci*disc[:, None]
        col = mix_np(col, (0.004, 0.002, 0.0015), smooth01(0.0140 - d, 0.0014))
        ombre = 0.62*np.exp(-((Zh - Zg)/0.0085)**2)
        col = col*(1 - ombre[:, None]*np.array((0.72, 0.85, 0.88)))
        with collect() as O:
            mesh_couleurs('oeil', co, grille(nv, nu), col, om)
            gp = devant(ix + 0.0095, iz + 0.0105, 0.0125); sphere(gp, 0.0066, glint, scale=(1, 0.35, 1), seg=16)
            gp = devant(ix - 0.0095, iz - 0.0100, 0.0120); sphere(gp, 0.0030, glint, scale=(1, 0.35, 1), seg=12)
            # ligne des cils, pleine et effilée
            ts = np.linspace(-1, 1, 33)
            pts = [devant(cx + OEIL_A*a*1.015, oeil_haut(a, sx) + 0.0006, 0.0042) for a in ts]
            ray = [0.0012 + 0.0040*max(0, 1 - abs(a)**2.4)**0.5 + 0.0012*max(0, sx*a) for a in ts]
            tube(pts, ray, cil, seg=12, smoothpath=False)
            coin = pts[-1] if sx > 0 else pts[0]
            tube([coin, coin + V(sx*0.0065, 0.001, 0.0028)], [0.0020, 0.0004], cil, seg=8, smoothpath=False)
            # paupières : un bourrelet de peau très doux
            for bord_, dz, rmax, av in ((oeil_haut, 0.0082, 0.0046, 0.0006), (oeil_bas, -0.0024, 0.0030, 0.0004)):
                pts = [devant(cx + OEIL_A*a*1.06, bord_(a*0.97, sx) + dz*(1 - 0.6*abs(a)**3), av) for a in ts]
                o = tube(pts, [0.0006 + rmax*max(0, 1 - abs(a)**2)**0.6 for a in ts], sk, seg=14, smoothpath=False)
                colorer(o, lambda co_: (float(lid_c[0]), float(lid_c[1]), float(lid_c[2]), 1.0))
        with collect() as K:
            # paupière fermée : voile de peau et cils en croissant
            Xg = (cx + OEIL_A*1.16*T_).ravel()
            zb2 = oeil_bas(T_, sx) - 0.0075*(1 - np.abs(T_)**4); zh2 = oeil_haut(T_, sx) + 0.0135*(1 - np.abs(T_)**4)
            Zg = (zb2 + (zh2 - zb2)*Vv).ravel()
            bombe = 0.0125*np.clip(1 - Th**2, 0, 1)**0.8*np.clip(np.sin(math.pi*vr), 0, 1)**0.8
            co = np.array([devant(a, c_, 0.0016 + d_) for a, c_, d_ in zip(Xg, Zg, bombe)])
            col = mix_np(np.tile(lid_c, (len(co), 1)), cj, 0.12*np.sin(math.pi*vr)*(1 - Th**2))
            mesh_couleurs('paupiere_close', co, grille(nv, nu), col, sk)
            ts = np.linspace(-1, 1, 33)
            pts = [devant(cx + OEIL_A*a*0.98, EZ - 0.004 - 0.013*(1 - a*a) + 0.0035*sx*a, 0.0045 + 0.0125*max(0, 1 - a*a)**0.8) for a in ts]
            tube(pts, [0.0010 + 0.0036*max(0, 1 - a*a)**0.6 for a in ts], cil, seg=12, smoothpath=False)
        ouverts += O; fermes += K
        # sourcil : une forme pleine et souple
        arc = []
        for dx, dz in ((-0.041, 0.057), (-0.020, 0.0715), (0.012, 0.0765), (0.046, 0.0645)):
            p = devant(cx + sx*dx, EZ + dz, 0.0045); arc.append(p)
        meche(arc, 0.0100, sourcil, plat=0.42, seg=16, haut=C, base=0.55, stries=0.04)
    return ouverts, fermes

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

def vers_direction(p):
    d = p - C; return V(d.x/RX, d.y/RY, d.z/RZ).normalized()

def normale(u): return V(u.x/RX, u.y/RY, u.z/RZ).normalized()

def pose_sur_crane(u, h): return point_tete(u) + normale(u)*h

def vers(a, b, t, h):
    """point du trajet entre les directions a et b, à la hauteur h du crâne"""
    u = a.lerp(b, t).normalized()
    return pose_sur_crane(u, h)

def calotte_cheveux(m, h=0.011):
    """sous-couche des cheveux, au bord net qui se fond dans la peau"""
    na, ne = 180, 50
    co = []; uvs = []
    for j in range(ne):
        for i in range(na):
            a = 2*math.pi*i/na
            lo, hi = -1.3, 1.5
            for _ in range(22):
                mid = (lo+hi)/2
                u = V(math.cos(mid)*math.sin(a), -math.cos(mid)*math.cos(a), math.sin(mid))
                if u.z >= naissance(u): hi = mid
                else: lo = mid
            t = j/(ne-1); e = hi + (math.pi/2 - hi)*t
            u = V(math.cos(e)*math.sin(a), -math.cos(e)*math.cos(a), math.sin(e))
            co.append(pose_sur_crane(u, -0.002 + (h + 0.002)*min(1, t*5)**0.5))
            uvs.append((i/na*9, t))
    faces = []
    for j in range(ne-1):
        for i in range(na):
            q = j*na+i; r = j*na+(i+1)%na
            faces.append((q, r, r+na, q+na))
    o = mesh('sous_couche', co, faces, m)
    uv = o.data.uv_layers.new(name='UVMap')
    for poly in o.data.polygons:
        for li in poly.loop_indices:
            vi = o.data.loops[li].vertex_index
            u_, v_ = uvs[vi]
            if (vi % na) == 0 and any(o.data.loops[k].vertex_index % na == na-1 for k in poly.loop_indices): u_ = 9.0
            uv.data[li].uv = (u_, v_)
    return o

def chevelure(coupe, cheveux, chapeau, rr, elast):
    """de grandes mèches souples posées sur une sous-couche lisse"""
    tons = [cheveu('chev%d_%s' % (i, cheveux), teinte(cheveux, l)) for i, l in enumerate((0.92, 1.0, 1.08))]
    ton = lambda: tons[rr.choices((0, 1, 2), (3, 5, 2))[0]]
    centre = C.copy()
    calotte_cheveux(tons[1] if coupe != 'afro' else tons[0])
    if coupe == 'chauve': return
    haut = lambda u: u.z >= naissance(u) - 0.02
    if coupe == 'afro':       # boucles rondes et souples
        for u in dirs(600, haut):
            n_ = normale(u); t = n_.orthogonal().normalized(); w = n_.cross(t)
            ph = rr.uniform(0, 6.3); r_ = rr.uniform(0.012, 0.017); p = pose_sur_crane(u, 0.009)
            pts = [p + (t*math.cos(ph+k*1.3) + w*math.sin(ph+k*1.3))*r_*(1-0.1*k) + n_*(0.0075*k) for k in range(5)]
            meche(pts, 0.0100, ton(), plat=0.95, seg=10, haut=centre)
        return
    def lisiere(n, larg, flux_):
        """petites mèches qui partent de la lisière du front et la cachent"""
        for i in range(n):
            a = -1.15 + 2.3*i/(n-1) + rr.uniform(-.03, .03)
            lo, hi = -0.5, 1.45
            for _ in range(20):
                mid = (lo+hi)/2
                u = V(math.cos(mid)*math.sin(a), -math.cos(mid)*math.cos(a), math.sin(mid))
                if u.z >= naissance(u): hi = mid
                else: lo = mid
            u = V(math.cos(hi)*math.sin(a), -math.cos(hi)*math.cos(a), math.sin(hi))
            n_ = normale(u); fl = flux_(u); t = (fl - n_*fl.dot(n_)).normalized()
            p0 = pose_sur_crane(u, -0.003); lg = rr.uniform(0.125, 0.145)
            q = [pose_sur_crane(vers_direction(p0 + t*lg*k), h) for k, h in ((0.34, 0.018), (0.68, 0.024), (1.0, 0.012))]
            meche([p0] + q, larg*rr.uniform(0.95, 1.1), ton(), plat=0.24, haut=centre, base=0.12, stries=0.09)
    if coupe == 'court':      # grande mèche relevée en vagues sur le dessus, côtés souples
        for u in dirs(230, haut):                       # côtés et nuque
            if u.z > 0.62 or (u.z > 0.45 and u.y < 0): continue
            n_ = normale(u)
            flux = V(u.x*0.1, 0.65, -0.65 + rr.uniform(-.1,.1))
            t = (flux - n_*flux.dot(n_)).normalized()
            p0 = pose_sur_crane(u, 0.005); lg = rr.uniform(0.08, 0.10)
            meche([p0, p0 + t*lg*0.5 + n_*0.012, p0 + t*lg + n_*0.007], rr.uniform(0.017, 0.022), ton(), plat=0.34, haut=centre)
        for u in dirs(150, lambda u: (u.z > 0.62 or (u.z > 0.45 and u.y < 0)) and u.z >= naissance(u)):
            n_ = normale(u)
            devant = max(0, -u.y)
            flux = V(-0.75 - 0.2*u.x + rr.uniform(-.12,.12), -0.25 - 0.25*devant + 0.6*max(0, u.y), 0.45 + 0.35*devant)
            t = (flux - n_*flux.dot(n_)).normalized()
            lg = 0.085 + 0.05*devant + rr.uniform(-.012,.02)
            p0 = pose_sur_crane(u, 0.002)
            p1 = p0 + t*lg*0.42 + n_*(0.036 + 0.02*devant)
            p2 = p0 + t*lg*0.85 + n_*(0.052 + 0.035*devant)
            p3 = p0 + t*lg*1.18 + n_*(0.038 + 0.028*devant) + V(-0.01, 0.026, 0.006)
            meche([p0, p1, p2, p3], rr.uniform(0.019, 0.028), ton(), plat=0.48, haut=centre, base=0.6)
        lisiere(7, 0.033, lambda u: V(-0.8 - 0.2*u.x, -0.05, 0.55))
        return
    if coupe in ('couettes', 'queue'):
        liens = [V(sx*0.86, 0.45, -0.05).normalized() for sx in (-1, 1)] if coupe == 'couettes' else [V(0.0, 0.85, 0.52).normalized()]
        for u in dirs(230, haut):
            but = liens[0] if (len(liens) == 1 or u.x < 0) else liens[1]
            if (u - but).length < 0.14: continue
            pts = [vers(u, but, t, 0.006 + 0.016*math.sin(math.pi*min(1, t*1.25))) for t in (0, 0.3, 0.62, 0.96)]
            meche(pts, rr.uniform(0.017, 0.023), ton(), plat=0.30, haut=centre)
        # frange balayée sur le côté : quelques larges vagues
        for i in range(9):
            q = i/8
            u0 = V(-0.42 + 0.06*q + rr.uniform(-.03,.03), -0.42 - 0.34*q, 0.90 - 0.12*q).normalized()
            fin = V(0.86 - 0.1*q, -0.42 - 0.2*q, 0.20 + 0.30*(1-q)).normalized()
            pts = [pose_sur_crane(u0, 0.006), vers(u0, fin, 0.33, 0.040), vers(u0, fin, 0.68, 0.036), vers(u0, fin, 1.0, 0.012)]
            meche(pts, rr.uniform(0.022, 0.028), ton(), plat=0.36, haut=centre, base=0.5)
        for i in range(4):     # de l'autre côté de la raie
            u0 = V(-0.48, -0.42 + 0.2*i, 0.80 - 0.03*i).normalized()
            fin = V(-0.95, -0.25 + 0.2*i, 0.02).normalized()
            meche([pose_sur_crane(u0, 0.006), vers(u0, fin, 0.45, 0.032), vers(u0, fin, 1.0, 0.016)], 0.024, ton(), plat=0.36, haut=centre, base=0.55)
        lisiere(7, 0.028, lambda u: V(0.8 if u.x > -0.35 else -0.8, 0.1, 0.18))
        if coupe == 'couettes':
            for k, sx in enumerate((-1, 1)):
                a = pose_sur_crane(liens[k], 0.028)
                torus(a + V(sx*0.012, 0.004, -0.008), 0.028, 0.014, elast, rot=(0, math.pi/2 - sx*0.5, 0), seg=48)
                for i in range(16):
                    j = V(rr.uniform(-1,1), rr.uniform(-1,1), 0)
                    p1 = a + V(sx*(0.080 + 0.022*j.x), 0.02 + 0.03*j.y, -0.002 + rr.uniform(-.015,.02))
                    p2 = a + V(sx*(0.096 + 0.03*j.x), 0.01 + 0.04*j.y, -0.11 + rr.uniform(-.03,.02))
                    p3 = a + V(sx*(0.056 + 0.03*j.x), -0.01 + 0.04*j.y, -0.195 + rr.uniform(-.03,.03))
                    p4 = a + V(sx*(0.082 + 0.035*j.x), -0.03 + 0.04*j.y, -0.232 + rr.uniform(-.04,.03))
                    meche([a, p1, p2, p3, p4], rr.uniform(0.021, 0.029), ton(), plat=0.55, haut=a + V(0, 0, -0.1), base=0.45)
        else:
            a = pose_sur_crane(liens[0], 0.03)
            torus(a, 0.034, 0.016, elast, rot=(math.pi/2 - 0.5, 0, 0), seg=48)
            for i in range(20):
                j = V(rr.uniform(-1,1), rr.uniform(-1,1), 0)
                p1 = a + V(0.04*j.x, 0.09 + 0.03*j.y, 0.03 + rr.uniform(-.02,.02))
                p2 = a + V(0.055*j.x + 0.035, 0.125 + 0.035*j.y, -0.08 + rr.uniform(-.03,.02))
                p3 = a + V(0.05*j.x + 0.09, 0.08 + 0.03*j.y, -0.20 + rr.uniform(-.03,.03))
                meche([a, p1, p2, p3], rr.uniform(0.022, 0.030), ton(), plat=0.55, haut=a + V(0, 0, -0.1), base=0.45)
        return
    if coupe == 'long':       # cheveux aux épaules (adultes)
        for u in dirs(200, haut):
            cote = 1 if u.x >= 0 else -1
            bas = V(cote*(0.55 + abs(u.x)*0.45), max(0.05, u.y), -0.15).normalized()
            p0 = pose_sur_crane(u, 0.006)
            p1 = vers(u, bas, 0.55, 0.03); p2 = vers(u, bas, 1.0, 0.032)
            p3 = p2 + V(cote*0.016, 0.01, -rr.uniform(0.08, 0.16))
            meche([p0, p1, p2, p3], rr.uniform(0.020, 0.027), ton(), plat=0.36, haut=centre)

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
        cou = tube([(0,0.006,1.07), (0,0.004,1.14), (0,0.002,1.20)], [0.052, 0.049, 0.056], sk, seg=24); peau_uni(cou)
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
            tete_o = tete_lisse(sk, bouche, ct, cj, cl)
            me = tete_o.data
            bvh = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
            for sx in (-1, 1): oreille(sx, sk, ct, cj)
            clair_ = cheveux.lower() in ('#f4f4f4', '#e8e8e8')
            sourcil = cheveu('sourcil_'+nom, '#d9d6d2' if clair_ else teinte(cheveux, 0.68), rough=0.55)
            ouverts, fermes = yeux_(bvh, nom, yeux, regard, sk, ct, cj, sourcil)
            if lunettes:
                lm = mat('monture', '#2b3342', rough=0.25, metal=0.5)
                yg = surf(bvh, EX, EZ).y - 0.028
                for sx in (-1, 1):
                    torus((sx*EX, yg, C.z+EZ-0.003), 0.063, 0.0048, lm, rot=(math.pi/2, 0, 0), seg=64)
                    tube([(sx*(EX+0.063), yg+0.004, C.z+0.008), (sx*0.19, -0.10, C.z+0.012), (sx*0.212, 0.01, C.z+0.0), (sx*0.205, 0.04, C.z-0.02)], 0.0042, lm, seg=8)
                tube([(-0.014, yg, C.z+0.008), (0, yg-0.006, C.z+0.016), (0.014, yg, C.z+0.008)], 0.0042, lm, seg=8)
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
                for i in range(80):
                    a = rr.uniform(-1, 1); x = 0.140*a
                    z0 = -0.066 - 0.075*(1 - abs(a)**1.6) - rr.uniform(0, 0.035)
                    if abs(x) < 0.056 and z0 > -0.138: z0 = -0.138 - rr.uniform(0, 0.02)
                    p0 = sur(bvh, x, max(z0, -0.165), 0.002)
                    lg = 0.085 + 0.16*(1 - abs(a))**0.8 + rr.uniform(-.02, .02)
                    on = rr.uniform(-.018, .018)
                    p1 = p0 + V(x*0.12 + on, -0.038, -lg*0.36); p2 = p0 + V(-x*0.12 - on*0.6, -0.042, -lg*0.7); p3 = p0 + V(-x*0.34 + on*0.4, -0.022, -lg)
                    meche([p0, p1, p2, p3], rr.uniform(0.018, 0.026), tons[rr.randrange(3)], plat=0.5, haut=V(0, 0.1, p0.z), base=0.55)
                for sx in (-1, 1):
                    for j in range(5):
                        p0 = sur(bvh, sx*rr.uniform(0.004, 0.012), -0.074 - 0.0016*j, 0.006)
                        p1 = sur(bvh, sx*0.050, -0.080 - 0.004*j, 0.018)
                        p2 = sur(bvh, sx*0.096, -0.106 - 0.006*j, 0.012)
                        meche([p0, p1, p2], rr.uniform(0.011, 0.014), tons[2], plat=0.6, haut=V(0, 0.1, p0.z), base=0.55)
            if chapeau in ('explo', 'sorcier', 'feuilles'):
                chapeau_(chapeau, chapeau_col)
        head = group(list(T), name='tete_grp')
        # inclinaison de la tête autour du cou
        pivot = V(0, 0, 1.14)
        bpy.context.view_layer.update()
        for o in list(T):
            if o.parent is head: o.matrix_parent_inverse = Matrix.Translation(-pivot)
        head.location = pivot; head.rotation_euler = tete
        head.scale = (1.16,)*3 if not adulte else (1.05,)*3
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
