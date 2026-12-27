# © 2026 Claude PETINIOT – Tous droits réservés
# Lumen City de nuit : la ville entière modélisée en 3D par le code (immeubles, enseignes, rue mouillée, végétation).
import bpy, bmesh, math, random, os
from mathutils import Vector as V, Matrix

SRC = os.path.dirname(os.path.abspath(__file__))
CAMZ = 7.0

def proj(x, d, z):
    """point 3D -> coordonnées de l'image en unités 1200 x 700"""
    return (600 + 800*x/d, 462 - 800*(z - CAMZ)/d)

def srgb(h, a=1.0):
    h = h.lstrip('#')
    def lin(c): return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
    return tuple(lin(int(h[i:i+2], 16)/255) for i in (0, 2, 4)) + (a,)

# ───────────── réglages d'état (quels secteurs sont alimentés) ─────────────
SECTEURS = {}      # secteur -> nœuds « Value » (1 = alimenté, 0 = coupé)
BROUILLARD = []    # nœuds couleur du brouillard
MATS = {}

def interrupteur(nt, sec):
    v = nt.nodes.new('ShaderNodeValue'); v.outputs[0].default_value = 1.0
    SECTEURS.setdefault(sec, []).append(v); return v.outputs[0]

def M_(nt, op, a, b=None):
    n = nt.nodes.new('ShaderNodeMath'); n.operation = op
    for i, x in enumerate((a, b)):
        if x is None: continue
        if isinstance(x, (int, float)): n.inputs[i].default_value = x
        else: nt.links.new(x, n.inputs[i])
    return n.outputs[0]

def fini(m, shader, brume=True):
    """ajoute la brume de distance et branche la sortie"""
    nt = m.node_tree
    out = nt.nodes.get('Material Output') or nt.nodes.new('ShaderNodeOutputMaterial')
    if brume:
        cam = nt.nodes.new('ShaderNodeCameraData')
        f = nt.nodes.new('ShaderNodeMapRange'); f.inputs['From Min'].default_value = 45; f.inputs['From Max'].default_value = 330
        f.inputs['To Min'].default_value = 0; f.inputs['To Max'].default_value = 0.88
        nt.links.new(cam.outputs['View Distance'], f.inputs['Value'])
        rgb = nt.nodes.new('ShaderNodeRGB'); rgb.outputs[0].default_value = srgb('#1a2050'); BROUILLARD.append(rgb)
        em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(rgb.outputs[0], em.inputs['Color'])
        mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(f.outputs['Result'], mx.inputs['Fac']); nt.links.new(shader, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
        shader = mx.outputs[0]
    nt.links.new(shader, out.inputs['Surface'])

def nouveau(nom):
    m = bpy.data.materials.new(nom)
    if not m.node_tree: m.use_nodes = True
    for n in list(m.node_tree.nodes):
        if n.type != 'OUTPUT_MATERIAL': m.node_tree.nodes.remove(n)
    return m

def pbr(nom, couleur, rough=0.4, metal=0.0, spec=0.5):
    if nom in MATS: return MATS[nom]
    m = nouveau(nom); nt = m.node_tree
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = srgb(couleur); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Specular IOR Level'].default_value = spec
    fini(m, b.outputs[0]); MATS[nom] = m; return m

def neon(couleur, sec, force=6.0, veille=0.045):
    """tube lumineux : pleine puissance si le secteur est alimenté, à peine visible sinon"""
    nom = 'neon_%s_%s_%g_%g' % (couleur, sec, force, veille)
    if nom in MATS: return MATS[nom]
    m = nouveau(nom); nt = m.node_tree
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = srgb(couleur)
    force *= 0.62
    if sec is None: em.inputs['Strength'].default_value = force
    else:
        s = interrupteur(nt, sec)
        st = M_(nt, 'ADD', M_(nt, 'MULTIPLY', s, force - veille*force), veille*force)
        nt.links.new(st, em.inputs['Strength'])
    base = nt.nodes.new('ShaderNodeBsdfPrincipled'); base.inputs['Base Color'].default_value = srgb('#0b0f24'); base.inputs['Roughness'].default_value = 0.25
    add = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(base.outputs[0], add.inputs[0]); nt.links.new(em.outputs[0], add.inputs[1])
    fini(m, add.outputs[0]); MATS[nom] = m; return m

def facade(nom, sec, verre='#141c44', couleurs=('#ffd9a0', '#8fe9ff', '#ff8ad8'), cw=1.6, ch=2.2, allume=0.40,
           forme=(0.16, 0.84, 0.24, 0.80), force=1.1, rond=0.0):
    """façade vitrée : la grille de fenêtres est calculée par le matériau (une valeur aléatoire par fenêtre)"""
    if nom in MATS: return MATS[nom]
    m = nouveau(nom); nt = m.node_tree
    tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sx.inputs[0])
    if rond:   # tours cylindriques : abscisse = angle × rayon
        u = M_(nt, 'MULTIPLY', M_(nt, 'ARCTAN2', sx.outputs['Y'], sx.outputs['X']), rond)
    else:
        u = M_(nt, 'ADD', sx.outputs['X'], sx.outputs['Y'])
    u = M_(nt, 'ADD', M_(nt, 'DIVIDE', u, cw), 137.37); v = M_(nt, 'ADD', M_(nt, 'DIVIDE', sx.outputs['Z'], ch), 211.21)
    iu = M_(nt, 'FLOOR', u); iv = M_(nt, 'FLOOR', v); fu = M_(nt, 'SUBTRACT', u, iu); fv = M_(nt, 'SUBTRACT', v, iv)
    x0, x1, z0, z1 = forme
    masque = M_(nt, 'MULTIPLY', M_(nt, 'MULTIPLY', M_(nt, 'GREATER_THAN', fu, x0), M_(nt, 'LESS_THAN', fu, x1)),
                M_(nt, 'MULTIPLY', M_(nt, 'GREATER_THAN', fv, z0), M_(nt, 'LESS_THAN', fv, z1)))
    oi = nt.nodes.new('ShaderNodeObjectInfo')
    cb = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(iu, cb.inputs['X']); nt.links.new(iv, cb.inputs['Y']); nt.links.new(M_(nt, 'MULTIPLY', oi.outputs['Random'], 97.0), cb.inputs['Z'])
    wn = nt.nodes.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '3D'; nt.links.new(cb.outputs[0], wn.inputs['Vector'])
    r1 = wn.outputs['Value']
    sc = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(wn.outputs['Color'], sc.inputs[0])
    r2, r3 = sc.outputs['Green'], sc.outputs['Blue']
    # couleur : surtout la première, quelques-unes des deux autres
    def mix_col(a, b, f):
        n = nt.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'
        nt.links.new(f, n.inputs['Factor'])
        if isinstance(a, tuple): n.inputs['A'].default_value = a
        else: nt.links.new(a, n.inputs['A'])
        n.inputs['B'].default_value = b
        return n.outputs['Result']
    col = mix_col(srgb(couleurs[0]), srgb(couleurs[1]), M_(nt, 'GREATER_THAN', r2, 0.62))
    col = mix_col(col, srgb(couleurs[2]), M_(nt, 'GREATER_THAN', r2, 0.88))
    s = interrupteur(nt, sec)
    plein = M_(nt, 'MULTIPLY', M_(nt, 'MULTIPLY', M_(nt, 'LESS_THAN', r1, allume), s), M_(nt, 'ADD', M_(nt, 'MULTIPLY', M_(nt, 'POWER', r3, 2.0), force*1.3), force*0.12))
    secours = M_(nt, 'MULTIPLY', M_(nt, 'MULTIPLY', M_(nt, 'LESS_THAN', r1, 0.045), M_(nt, 'SUBTRACT', 1.0, s)), 0.75)
    inten = M_(nt, 'MULTIPLY', masque, M_(nt, 'ADD', plein, secours))
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = srgb(verre); b.inputs['Metallic'].default_value = 0.55
    rg = M_(nt, 'ADD', M_(nt, 'MULTIPLY', masque, -0.22), 0.34); nt.links.new(rg, b.inputs['Roughness'])
    nt.links.new(col, b.inputs['Emission Color']); nt.links.new(inten, b.inputs['Emission Strength'])
    fini(m, b.outputs[0]); MATS[nom] = m; return m

# ───────────── formes ─────────────
def lien(o):
    bpy.context.scene.collection.objects.link(o); return o

def maille(nom, verts, faces, m, lisse=False):
    me = bpy.data.meshes.new(nom); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    if lisse:
        for p in me.polygons: p.use_smooth = True
    me.materials.append(m)
    return lien(bpy.data.objects.new(nom, me))

def boite(x, y, z, sx, sy, sz, m, bev=0.0, rot=0.0, nom='b'):
    h = (sx/2, sy/2, sz/2)
    vs = [V((i*h[0], j*h[1], k*h[2])) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    fs = [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)]
    o = maille(nom, vs, fs, m); o.location = (x, y, z); o.rotation_euler.z = rot
    if bev:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bev; md.segments = 3
        for p in o.data.polygons: p.use_smooth = True
    return o

def prisme(x, y, z, profil, hauteur, m, haut=1.0, lisse=False, nom='p'):
    """extrude un contour (liste de x,y) ; haut = facteur d'échelle du sommet"""
    n = len(profil)
    vs = [V((a, b, -hauteur/2)) for a, b in profil] + [V((a*haut, b*haut, hauteur/2)) for a, b in profil]
    fs = [(i, (i+1) % n, (i+1) % n + n, i+n) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2*n))]
    o = maille(nom, vs, fs, m, lisse); o.location = (x, y, z + hauteur/2)
    return o

def rond(r, n=40, ex=1.0, ey=1.0):
    return [(math.cos(2*math.pi*i/n)*r*ex, math.sin(2*math.pi*i/n)*r*ey) for i in range(n)]

def cyl(x, y, z, r, h, m, haut=1.0, n=40, ex=1.0, ey=1.0, nom='c'):
    o = prisme(x, y, z, rond(r, n, ex, ey), h, m, haut, nom=nom)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o

def tube(pts, r, m, nom='t', res=6):
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1)
    for i, p in enumerate(pts): sp.points[i].co = (p[0], p[1], p[2], 1)
    cu.materials.append(m)
    return lien(bpy.data.objects.new(nom, cu))

def anneau(x, y, z, R, r, m, ex=1.0, ey=1.0, n=72):
    pts = [(x + math.cos(2*math.pi*i/n)*R*ex, y + math.sin(2*math.pi*i/n)*R*ey, z) for i in range(n+1)]
    return tube(pts, r, m)

def sphere(x, y, z, r, m, ex=1.0, ey=1.0, ez=1.0, seg=32):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r)
    me = bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(m)
    o = lien(bpy.data.objects.new('s', me)); o.location = (x, y, z); o.scale = (ex, ey, ez); return o

POLICES = {}
def police_ttf(nom):
    """Blender lit des .ttf : on les tire des polices .woff2 du jeu (une seule fois)"""
    ttf = os.path.join(SRC, 'sortie', nom + '.ttf')
    if not os.path.exists(ttf):
        from fontTools.ttLib import TTFont
        os.makedirs(os.path.dirname(ttf), exist_ok=True)
        f = TTFont(os.path.join(SRC, '..', '..', 'blackout-lumen-city', 'css', 'fonts', nom + '.woff2')); f.flavor = None; f.save(ttf)
    return ttf

def texte(t, x, y, z, taille, m, police='inter-800', aligne='CENTER', rot=0.0, esp=1.0):
    if police not in POLICES: POLICES[police] = bpy.data.fonts.load(police_ttf(police))
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = t; cu.font = POLICES[police]; cu.size = taille
    cu.align_x = aligne; cu.align_y = 'CENTER'; cu.extrude = 0.02; cu.space_character = esp; cu.materials.append(m)
    o = lien(bpy.data.objects.new('txt', cu)); o.location = (x, y, z); o.rotation_euler = (math.pi/2, 0, rot); return o

# ───────────── éléments de ville ─────────────
CYAN, MAG, VIO, BLEU, VERT, AMBRE, ROUGE, BLANC = '#27e6ff', '#ff2fb4', '#8a4dff', '#2f6bff', '#2dffa8', '#ffb428', '#ff3b4e', '#dff4ff'
BALISES = []     # positions (image) des feux rouges de sommet, animés dans le jeu
ENSEIGNES = []   # rectangles (image) des enseignes, pour le scintillement

def balise(x, y, z):
    sphere(x, y, z, 0.35, neon(ROUGE, None, 9.0), seg=12)
    sx, sy = proj(x, y, z); BALISES.append((round(sx, 1), round(sy, 1)))

def enseigne(x, y, z, lignes, couleur, sec, taille=1.6, vertical=False, cadre=True, fond='#0a0d24', rot=0.0):
    """panneau lumineux avec son texte"""
    if vertical: lignes = list(lignes[0])
    h = taille*1.25*len(lignes) + taille*0.6
    w = max(len(l) for l in lignes)*taille*0.74 + taille*1.0
    boite(x, y + 0.2, z, w, 0.3, h, pbr('fond_'+fond, fond, 0.3, 0.3), bev=0.08, rot=rot)
    for i, l in enumerate(lignes):
        texte(l, x, y - 0.02, z + (len(lignes)-1)*taille*0.62 - i*taille*1.25, taille, neon(couleur, sec, 5.5), rot=rot)
    if cadre:
        a, b = w/2 - 0.12, h/2 - 0.12
        c, s = math.cos(rot), math.sin(rot)
        pts = [(x + px*c, y - 0.05 + px*s, z + pz) for px, pz in ((-a, -b), (a, -b), (a, b), (-a, b), (-a, -b))]
        tube(pts, max(0.05, taille*0.055), neon(couleur, sec, 6.0))
    p0 = proj(x - w/2, y, z + h/2); p1 = proj(x + w/2, y, z - h/2)
    ENSEIGNES.append((round(p0[0]), round(p0[1]), round(p1[0]-p0[0]), round(p1[1]-p0[1]), couleur, sec))

def ecran(x, y, z, w, h, c1, c2, sec, motif='ondes'):
    """grand écran publicitaire abstrait"""
    boite(x, y + 0.25, z, w + 0.5, 0.4, h + 0.5, pbr('cadre_ecran', '#1a2147', 0.25, 0.8), bev=0.12)
    boite(x, y, z, w, 0.1, h, neon(c2, sec, 0.55, 0.03))
    y -= 0.12
    if motif == 'ondes':
        for k in range(4):
            pts = [(x - w/2 + 0.3 + i*(w - 0.6)/40, y, z - h*0.28 + k*h*0.17 + math.sin(i*0.42 + k*1.3)*h*0.07) for i in range(41)]
            tube(pts, 0.09, neon(c1, sec, 5.0))
    elif motif == 'atome':
        for a in (0, 60, 120):
            t = math.radians(a)
            pts = []
            for i in range(61):
                u = 2*math.pi*i/60; px, pz = math.cos(u)*h*0.40, math.sin(u)*h*0.14
                pts.append((x + px*math.cos(t) - pz*math.sin(t), y, z + px*math.sin(t) + pz*math.cos(t)))
            tube(pts, 0.08, neon(c1, sec, 5.0))
        sphere(x, y, z, h*0.07, neon(BLANC, sec, 6.0), seg=16)
    else:  # barres
        for i in range(9):
            hh = h*(0.18 + 0.55*abs(math.sin(i*1.7)))
            boite(x - w*0.40 + i*w*0.10, y, z - h*0.40 + hh/2, w*0.055, 0.1, hh, neon(c1 if i % 3 else BLANC, sec, 4.0))

def couronne(x, y, z, r, couleur, sec, n=2, ecart=0.9, ex=1.0, ey=1.0):
    for k in range(n):
        anneau(x, y, z + k*ecart, r*(1 - 0.08*k), 0.16, neon(couleur, sec, 6.0), ex, ey)

def tour_boite(x, y, w, dp, h, sec, teinte=0, accent=CYAN, accent2=MAG, etages=True, sommet='pointe', seed=0):
    r = random.Random(seed)
    verre, coul = [('#18224e', ('#ffd9a0', '#8fe9ff', '#ff8ad8')), ('#12204a', ('#9fe8ff', '#5aa8ff', '#e2c6ff')), ('#221a52', ('#ffc57a', '#ff7ac8', '#8fe9ff'))][teinte]
    style = seed % 3
    kw = [{}, {'cw': 3.4, 'ch': 2.3, 'forme': (0.03, 0.97, 0.36, 0.66), 'allume': 0.45}, {'cw': 1.15, 'ch': 6.5, 'forme': (0.30, 0.66, 0.04, 0.95), 'allume': 0.34}][style]
    mf = facade('f_%d_%d_%d' % (sec, teinte, style), sec, verre, coul, **kw)
    base_h = h*0.66 if sommet == 'gradins' else h
    boite(x, y, base_h/2, w, dp, base_h, mf, bev=0.25)
    if sommet == 'gradins':
        boite(x, y, base_h + h*0.11, w*0.74, dp*0.74, h*0.22, mf, bev=0.2)
        boite(x, y, base_h + h*0.28, w*0.48, dp*0.48, h*0.12, mf, bev=0.15)
        for zz, k in ((base_h, 1.0), (base_h + h*0.22, 0.74), (h, 0.48)):
            a, b = w*k/2 + 0.1, dp*k/2 + 0.1
            tube([(x-a, y-b, zz), (x+a, y-b, zz), (x+a, y+b, zz), (x-a, y+b, zz), (x-a, y-b, zz)], 0.14, neon(accent, sec, 6.0))
        tube([(x, y, h), (x, y, h + h*0.12)], 0.18, pbr('mat_antenne', '#39447a', 0.3, 0.9)); balise(x, y, h + h*0.12)
    # arêtes lumineuses
    for sx in (-1, 1):
        tube([(x + sx*(w/2 + 0.02), y - dp/2 - 0.02, 1.0), (x + sx*(w/2 + 0.02), y - dp/2 - 0.02, base_h - 0.4)], 0.11, neon(accent if sx < 0 else accent2, sec, 5.0))
    if etages:
        zz = r.uniform(6, 9)
        while zz < base_h - 3:
            boite(x, y, zz, w + 0.5, dp + 0.5, 0.28, pbr('dalle', '#27305c', 0.3, 0.7), bev=0.05)
            if r.random() < 0.5:
                boite(x, y - dp/2 - 0.28, zz, w + 0.5, 0.06, 0.12, neon(accent if r.random() < 0.6 else accent2, sec, 5.0))
            zz += r.uniform(7, 11)
    if sommet == 'pointe':
        a, b = w/2, dp/2
        prisme(x, y, h, [(-a, -b), (a, -b), (a, b), (-a, b)], h*0.10, pbr('toit', '#1c2450', 0.2, 0.8), haut=0.25)
        tube([(x, y, h*1.1), (x, y, h*1.22)], 0.16, pbr('mat_antenne', '#39447a', 0.3, 0.9)); balise(x, y, h*1.22)
        for sx in (-1, 1):
            tube([(x + sx*a, y - b, h), (x + sx*a*0.25, y - b*0.25, h*1.10)], 0.12, neon(accent, sec, 6.0))
    elif sommet == 'biseau':
        a, b = w/2, dp/2
        vs = [(x-a, y-b, h), (x+a, y-b, h), (x+a, y+b, h), (x-a, y+b, h), (x-a, y-b, h + w*0.9), (x-a, y+b, h + w*0.9)]
        maille('biseau', vs, [(0,1,4), (1,2,5,4), (2,3,5), (3,0,4,5)], mf)
        tube([(x+a, y-b, h), (x-a, y-b, h + w*0.9), (x-a, y-b, h - 2)], 0.17, neon(accent2, sec, 6.0))
        balise(x-a, y, h + w*0.9 + 0.5)
    elif sommet == 'plat':
        boite(x, y, h + 0.6, w*0.9, dp*0.9, 1.2, pbr('toit', '#1c2450', 0.2, 0.8), bev=0.2)
        for k in range(5):    # jardin suspendu
            sphere(x - w*0.35 + k*w*0.17, y - dp*0.3, h + 1.6, r.uniform(0.7, 1.1), pbr('feuillage', '#1f6b4c', 0.8), ez=0.8, seg=12)
        boite(x, y - dp/2, h + 0.1, w + 0.2, 0.15, 0.25, neon(VERT, sec, 5.0))

def tour_ronde(x, y, r0, h, sec, accent=CYAN, accent2=VIO, sommet='globe', ex=1.0, ey=1.0, bandes=True, seed=0):
    rr = random.Random(seed)
    mf = facade('fr_%d_%g' % (sec, r0), sec, '#121a46', ('#a8ecff', '#ffd59a', '#d8a8ff'), cw=1.35, ch=2.0, allume=0.6, rond=r0)
    cyl(x, y, 0, r0, h, mf, ex=ex, ey=ey)
    if bandes:
        zz = 8.0
        while zz < h - 2:
            anneau(x, y, zz, r0 + 0.12, 0.13, neon(accent if rr.random() < 0.65 else accent2, sec, 5.0), ex, ey); zz += rr.uniform(5.5, 9.0)
    cyl(x, y, h, r0*0.82, 1.6, pbr('toit', '#1c2450', 0.2, 0.8), ex=ex, ey=ey)
    couronne(x, y, h + 0.1, r0*1.08, accent, sec, 2, 1.0, ex, ey)
    if sommet == 'globe':
        cyl(x, y, h + 1.6, r0*0.22, r0*0.5, pbr('toit', '#1c2450', 0.2, 0.8))
        sphere(x, y, h + 1.6 + r0*1.0, r0*0.62, neon(accent2, sec, 2.2, 0.04))
        for k in (0.0, 0.55, -0.55):
            anneau(x, y, h + 1.6 + r0*1.0 + k*r0*0.6, r0*0.66*math.cos(k), 0.07, neon(BLANC, sec, 4.0))
    elif sommet == 'dome':
        sphere(x, y, h + 1.4, r0*0.78, pbr('dome', '#2a3a86', 0.08, 0.9), ex=ex, ey=ey, ez=0.7)
        anneau(x, y, h + 3.0, r0*0.66, 0.11, neon(accent2, sec, 6.0), ex, ey)
        tube([(x, y, h + 3), (x, y, h + 9)], 0.14, pbr('mat_antenne', '#39447a', 0.3, 0.9)); balise(x, y, h + 9)

def tour_vrillee(x, y, w, h, sec, accent=MAG, seed=0):
    """tour torsadée : des tranches qui pivotent peu à peu"""
    mf = facade('fv_%d' % sec, sec, '#151a48', ('#ffc9ec', '#9fe8ff', '#ffd59a'), cw=1.4, ch=2.1, allume=0.6)
    n = int(h/2.6)
    coins = [[], [], [], []]
    for i in range(n):
        a = i*math.radians(75)/n
        k = 1 - 0.25*(i/n)**2
        boite(x, y, 1.25 + i*2.6, w*k, w*k, 2.45, mf, bev=0.18, rot=a)
        for j, (px, py) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            px, py = px*w*k*0.51, py*w*k*0.51
            coins[j].append((x + px*math.cos(a) - py*math.sin(a), y + px*math.sin(a) + py*math.cos(a), 1.25 + i*2.6))
    for j, c in enumerate(coins):
        tube(c, 0.14, neon(accent if j % 2 == 0 else CYAN, sec, 5.5))
    couronne(x, y, n*2.6 + 0.6, w*0.5, accent, sec, 3, 1.1)
    balise(x, y, n*2.6 + 4.5)

def tour_voile(x, y, w, h, sec, sens=1, accent=CYAN, accent2=AMBRE):
    """tour en forme de voile : un flanc courbe"""
    mf = facade('fs_%d' % sec, sec, '#0f1c46', ('#9fe8ff', '#ffffff', '#ffb8e6'), cw=1.5, ch=1.9, allume=0.5)
    n = 24; prof = []
    bord = [(-w/2, 0.0)]
    for i in range(n+1):
        t = i/n
        bord.append((w/2*(1 - 1.15*t**2.6), h*t))
    vs, fs = [], []
    cont = [(sens*-w/2, 0)] + [(sens*px, pz) for px, pz in bord[1:]] + [(sens*-w/2, h*1.02)]
    m_ = len(cont)
    for dy in (-w*0.22, w*0.22):
        vs += [(x + px, y + dy, pz) for px, pz in cont]
    fs = [(i, (i+1) % m_, (i+1) % m_ + m_, i + m_) for i in range(m_)] + [tuple(range(m_)), tuple(range(m_, 2*m_))[::-1]]
    maille('voile', vs, fs, mf)
    tube([(x + sens*px, y - w*0.22 - 0.05, pz) for px, pz in bord[1:]], 0.2, neon(accent, sec, 6.0))
    tube([(x - sens*w/2, y - w*0.22 - 0.05, 0.5), (x - sens*w/2, y - w*0.22 - 0.05, h*1.02)], 0.16, neon(accent2, sec, 5.0))
    balise(x - sens*w/2, y, h*1.02 + 0.8)

def arbre(x, y, z, s=1.0, sec=None, seed=0):
    r = random.Random(seed)
    tube([(x, y, z), (x + 0.1*s, y, z + 1.4*s), (x - 0.05*s, y, z + 2.2*s)], 0.14*s, pbr('tronc', '#3a2a4a', 0.8))
    fe = pbr('feuillage', '#1f6b4c', 0.8)
    for i in range(26):
        a, b = r.uniform(0, 6.28), r.uniform(-0.4, 1)
        px, py, pz = math.cos(a)*r.uniform(0.2, 1.0), math.sin(a)*r.uniform(0.2, 1.0), b
        sphere(x + px*s, y + py*s, z + (2.6 + pz)*s, r.uniform(0.42, 0.66)*s, fe, seg=10)
        if i % 3 == 0:
            sphere(x + px*s*1.35, y + py*s*1.35 - 0.3*s, z + (2.6 + pz*1.25)*s, 0.07*s, neon(VERT if i % 2 else AMBRE, sec, 8.0, 0.05), seg=8)

def lampadaire(x, y, sec, couleur=CYAN, h=6.0):
    tube([(x, y, 0), (x, y, h), (x + (0.9 if x < 0 else -0.9), y, h + 0.5)], 0.11, pbr('mat_lamp', '#2b3566', 0.35, 0.9))
    sphere(x + (0.95 if x < 0 else -0.95), y, h + 0.45, 0.30, neon(couleur, sec, 9.0), ez=0.6, seg=16)

def voiture(x, y, z, couleur, sec, cap=0.0, s=1.0):
    """petit véhicule à sustentation"""
    c, si = math.cos(cap), math.sin(cap)
    def P(a, b, h): return (x + (a*c - b*si)*s, y + (a*si + b*c)*s, z + h*s)
    car = pbr('carrosserie_' + couleur, couleur, 0.15, 0.7)
    o = boite(*P(0, 0, 0.55), 1.9*s, 4.0*s, 0.62*s, car, bev=0.3*s, rot=cap)
    boite(*P(0, -0.2, 1.05), 1.55*s, 2.0*s, 0.55*s, pbr('vitre', '#0a1030', 0.03, 0.9), bev=0.26*s, rot=cap)
    for a in (-0.62, 0.62):
        sphere(*P(a, -2.0, 0.55), 0.13*s, neon(ROUGE, sec, 8.0, 0.06), seg=10)
        sphere(*P(a, 2.0, 0.55), 0.13*s, neon(BLANC, sec, 8.0, 0.04), seg=10)
    boite(*P(0, 0, 0.18), 1.5*s, 3.4*s, 0.06*s, neon(CYAN, sec, 5.0, 0.04), rot=cap)

# ───────────── la ville ─────────────
def sol():
    """esplanade et avenue mouillées : flaques brillantes et grandes dalles"""
    m = nouveau('sol'); nt = m.node_tree
    tc = nt.nodes.new('ShaderNodeTexCoord')
    n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 0.11; n1.inputs['Detail'].default_value = 5
    nt.links.new(tc.outputs['Object'], n1.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeMapRange'); rp.inputs['From Min'].default_value = 0.44; rp.inputs['From Max'].default_value = 0.60
    rp.inputs['To Min'].default_value = 0.035; rp.inputs['To Max'].default_value = 0.34
    nt.links.new(n1.outputs['Fac'], rp.inputs['Value'])
    sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sx.inputs[0])
    def joint(a, pas):
        u = M_(nt, 'ADD', M_(nt, 'DIVIDE', a, pas), 100.5)
        return M_(nt, 'LESS_THAN', M_(nt, 'FRACT', u), 0.022)
    j = M_(nt, 'MAXIMUM', joint(sx.outputs['X'], 3.0), joint(sx.outputs['Y'], 3.0))
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = srgb('#10163a'); b.inputs['Metallic'].default_value = 0.35
    b.inputs['Specular IOR Level'].default_value = 0.8
    nt.links.new(M_(nt, 'ADD', rp.outputs['Result'], M_(nt, 'MULTIPLY', j, 0.45)), b.inputs['Roughness'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; bp.inputs['Distance'].default_value = 0.1
    nt.links.new(M_(nt, 'MULTIPLY', j, -1.0), bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    fini(m, b.outputs[0])
    maille('sol', [(-600, -20, 0), (600, -20, 0), (600, 700, 0), (-600, 700, 0)], [(0,1,2,3)], m)

def avenue():
    pr = pbr('bordure', '#232c60', 0.3, 0.6)
    for sx, col, sec in ((-1, CYAN, 1), (1, MAG, 2)):
        boite(sx*9.3, 122, 0.15, 0.5, 160, 0.3, pr)
        for y0, y1, s in ((42, 108, sec), (108, 205, sec + 2)):
            tube([(sx*9.02, y0, 0.22), (sx*9.02, y1, 0.22)], 0.09, neon(col, s, 6.0, 0.05))
    for k in range(22):
        y = 46 + k*7.5
        boite(0, y, 0.03, 0.28, 3.4, 0.04, neon(BLANC, 5, 1.6, 0.10))
    for k in range(9):
        y = 50 + k*17
        s = 1 if y < 108 else 3
        lampadaire(-11.0, y, s, CYAN); lampadaire(11.0, y, s + 1, MAG)
    voiture(-4.5, 62, 0.35, '#c3273f', 1); voiture(4.6, 80, 0.35, '#1d3fa8', 2)
    voiture(-4.4, 118, 0.35, '#2a2f55', 3); voiture(4.5, 140, 0.35, '#a8265f', 4)

def quartier_gauche_proche():
    """secteur 1 : le Pôle Énergie et ses écrans"""
    mf = facade('f_pole', 1, '#161d4a', ('#ffd9a0', '#8fe9ff', '#ff8ad8'), cw=1.5, ch=1.9, allume=0.6)
    boite(-27, 47, 6, 17, 9, 12, mf, bev=1.4)
    boite(-28, 48, 14, 13, 8, 4, mf, bev=1.0)
    for z, k in ((0.6, 1), (4.2, 1), (12.2, 1), (16.2, 0.76)):
        a = 8.7*k
        tube([(-27 - a, 42.4, z), (-27 + a - 1.2, 42.4, z), (-27 + a, 43.6, z), (-27 + a, 50, z)], 0.14, neon(CYAN if z != 4.2 else MAG, 1, 6.0))
    ecran(-22.5, 42.0, 8.3, 7.2, 5.4, CYAN, '#2338c8', 1, 'atome')
    enseigne(-28.4, 41.8, 8.6, ['VOLTA'], MAG, 1, 1.25)
    enseigne(-24.8, 42.0, 2.4, ['RECHARGE'], CYAN, 1, 0.95)
    enseigne(-26.5, 43.6, 19.0, ['LUMEN'], BLANC, 1, 2.0, cadre=False)
    for x in (-29.6, -23.4):
        tube([(x, 44.0, 15.8), (x, 43.9, 17.6)], 0.16, pbr('mat_antenne', '#39447a', 0.3, 0.9))
    for x in (-33, -20.5):
        tube([(x, 41.9, 0), (x, 41.9, 4.0)], 0.10, neon(VIO, 1, 6.0))
    enseigne(-17.3, 41.5, 6.6, ['OHM'], AMBRE, 1, 1.0, vertical=True)

def quartier_droit_proche():
    """secteur 2 : la Tour Ampère et le pavillon des transports"""
    r0 = 5.6
    mf = facade('f_ampere', 2, '#111844', ('#ffc7a0', '#9fe8ff', '#ff7ac8'), cw=1.25, ch=1.9, allume=0.5, rond=r0)
    cyl(27, 55, 0, r0, 70, mf, haut=0.92)
    for k, (a, col) in enumerate(((-118, ROUGE), (-96, CYAN), (-74, MAG), (-52, ROUGE))):
        t = math.radians(a)
        tube([(27 + math.cos(t)*(r0 + 0.25), 55 + math.sin(t)*(r0 + 0.25), 9 + k*1.5), (27 + math.cos(t)*(r0*0.93 + 0.25), 55 + math.sin(t)*(r0*0.93 + 0.25), 68)], 0.20, neon(col, 2, 6.0))
    for z in (10.0, 24.0, 38.0, 52.0):
        cyl(27, 55, z, r0 + 0.7, 0.6, pbr('dalle', '#27305c', 0.3, 0.7))
        anneau(27, 55, z + 0.3, r0 + 0.72, 0.12, neon(CYAN, 2, 5.0))
    boite(27, 45.5, 3.2, 17, 8, 6.4, pbr('pavillon', '#151b42', 0.2, 0.7), bev=1.6)
    for x in range(21, 35, 2):
        boite(x, 41.4, 2.2, 1.6, 0.1, 3.0, neon('#ffd9a0' if x % 4 else '#8fe9ff', 2, 1.8, 0.03))
    boite(27, 42.6, 5.0, 18.4, 4, 0.45, pbr('auvent', '#232c60', 0.2, 0.8), bev=0.15)
    tube([(17.8, 40.6, 5.0), (36.2, 40.6, 5.0)], 0.14, neon(MAG, 2, 7.0))
    enseigne(23.6, 41.0, 7.2, ['AMPÈRE'], CYAN, 2, 1.25)
    ecran(31.6, 45, 14.0, 5.0, 8.0, MAG, '#3a1b8a', 2, 'barres')
    enseigne(19.6, 47.0, 17.0, ['TRAM'], AMBRE, 2, 1.15, vertical=True)

def quartiers_moyens():
    # secteur 1 (gauche) et 2 (droite), rangée médiane
    tour_boite(-20, 68, 9, 9, 27, 1, 0, CYAN, MAG, sommet='gradins', seed=3)
    tour_ronde(-35, 82, 6.0, 41, 1, CYAN, VIO, 'globe', seed=5)
    tour_vrillee(-19, 96, 9.5, 42, 1, MAG, seed=2)
    enseigne(-19.5, 63.2, 17.5, ['JOULE'], CYAN, 1, 1.35, vertical=True)
    ecran(-35, 75.6, 20, 8, 5.5, AMBRE, '#1c2f9a', 1, 'ondes')
    tour_voile(20, 70, 10, 33, 2, -1, CYAN, AMBRE)
    tour_boite(38, 80, 11, 10, 39, 2, 2, MAG, CYAN, sommet='biseau', seed=8)
    tour_ronde(19, 97, 5.2, 34, 2, MAG, CYAN, 'dome', seed=9)
    enseigne(15.2, 89.0, 19, ['WATT'], MAG, 2, 1.8)
    ecran(38, 74.6, 24, 7, 9, CYAN, '#4a1c9a', 2, 'atome')

def eclair(x, y, z, s, couleur, sec):
    pts = [(0.15, 1.0), (-0.42, -0.02), (0.02, -0.02), (-0.18, -1.0), (0.45, 0.18), (0.0, 0.18), (0.15, 1.0)]
    tube([(x + a*s, y, z + b*s) for a, b in pts], s*0.09, neon(couleur, sec, 7.0))

def hologramme(x, y, z, r, couleur, sec):
    for k in (-0.6, -0.2, 0.2, 0.6):
        anneau(x, y, z + k*r, r*math.sqrt(1 - k*k), 0.05, neon(couleur, sec, 5.0, 0.08))
    for a in range(0, 180, 45):
        t = math.radians(a)
        tube([(x + math.cos(2*math.pi*i/48)*r*math.cos(t), y + math.cos(2*math.pi*i/48)*r*math.sin(t), z + math.sin(2*math.pi*i/48)*r) for i in range(49)], 0.05, neon(couleur, sec, 5.0, 0.08))
    anneau(x, y, z, r*1.45, 0.09, neon(BLANC, sec, 4.0, 0.06))

def signaletique():
    enseigne(-19, 89.0, 24, ['PILE'], VERT, 1, 1.9)
    eclair(-35, 75.4, 29, 2.6, AMBRE, 1)
    enseigne(22.5, 66.5, 10.5, ['LED'], VERT, 2, 1.7)
    eclair(37.5, 74.6, 33, 2.4, CYAN, 2)
    hologramme(16.8, 60, 20.5, 2.1, CYAN, 2)
    ecran(-46, 121.3, 30, 11, 8, MAG, '#3a1670', 3, 'atome')
    enseigne(-17, 145.0, 30, ['Ω'], AMBRE, 3, 6.5)
    enseigne(-39, 158.0, 18, ['LUX'], CYAN, 3, 3.2)
    enseigne(23, 111.0, 26, ['12 V'], CYAN, 4, 2.6)
    enseigne(13.5, 140.0, 34, ['ÉNERGIE'], MAG, 4, 2.2, vertical=True)
    ecran(37, 164.0, 26, 11, 9, AMBRE, '#5a2a7a', 4, 'barres')
    enseigne(44, 119.0, 14, ['AMPLI'], BLANC, 4, 2.4)
    enseigne(-33, 61.0, 26, ['λ'], MAG, 1, 3.4)

def quartiers_lointains():
    tour_boite(-24, 122, 11, 10, 50, 3, 1, CYAN, VIO, sommet='pointe', seed=11)
    tour_ronde(-46, 130, 8.0, 54, 3, VIO, CYAN, 'dome', seed=12)
    tour_boite(-17, 150, 9, 9, 47, 3, 0, MAG, CYAN, sommet='plat', seed=13)
    tour_voile(-38, 165, 17, 68, 3, 1, MAG, CYAN)
    tour_boite(-66, 112, 14, 12, 50, 3, 2, VERT, CYAN, sommet='gradins', seed=14)
    tour_boite(-20, 186, 12, 11, 60, 3, 1, CYAN, AMBRE, sommet='biseau', seed=15)
    enseigne(-24, 116.6, 40, ['FLUX'], CYAN, 3, 2.6, vertical=True)
    tour_ronde(23, 118, 6.5, 47, 4, CYAN, MAG, 'globe', seed=21)
    tour_vrillee(45, 128, 13, 56, 4, AMBRE, seed=22)
    tour_boite(18, 152, 10, 10, 58, 4, 0, CYAN, MAG, sommet='pointe', seed=23)
    tour_boite(37, 170, 13, 11, 58, 4, 2, VIO, CYAN, sommet='plat', seed=24)
    tour_boite(67, 110, 14, 12, 56, 4, 1, MAG, CYAN, sommet='gradins', seed=25)
    tour_ronde(21, 190, 7.0, 62, 4, MAG, VIO, 'dome', seed=26)
    enseigne(30, 110, 31, ['NOVA'], AMBRE, 4, 2.4)
    # silhouettes à l'horizon (secteur 5)
    r = random.Random(77)
    for i in range(110):
        x = r.uniform(-330, 330); y = r.uniform(235, 380)
        if abs(x) < 16: continue
        w = r.uniform(8, 17); h = r.uniform(16, 58) + max(0, 60 - abs(x))*0.28
        mf = facade('f_loin_%d' % (i % 3), 5, '#101844', [('#8fe9ff', '#ffd9a0', '#ff8ad8'), ('#c9a8ff', '#8fe9ff', '#ffffff'), ('#ffb0dc', '#9fe8ff', '#ffd9a0')][i % 3], cw=2.6, ch=3.2, allume=0.45, force=2.0)
        if i % 4 == 0: cyl(x, y, 0, w/2, h, mf, n=14)
        else: boite(x, y, h/2, w, w, h, mf)
        if i % 5 == 0:
            tube([(x, y - w/2 - 0.2, 4), (x, y - w/2 - 0.2, h)], 0.35, neon([CYAN, MAG, VIO][i % 3], 5, 5.0))
    # autres tours hors de l'axe, pour fermer les bords
    for i, (x, y, w, h, s) in enumerate(((-55, 62, 12, 34, 1), (-74, 82, 13, 44, 1), (55, 66, 12, 30, 2), (68, 88, 14, 48, 2),
                                          (-95, 140, 18, 60, 3), (-72, 170, 15, 75, 3), (96, 138, 17, 64, 4), (70, 175, 15, 80, 4))):
        tour_boite(x, y, w, w*0.8, h, s, i % 3, [CYAN, MAG, VIO][i % 3], [MAG, CYAN][i % 2], sommet=['plat', 'pointe', 'biseau'][i % 3], seed=40+i)

FLECHE = (0, 228)

def fleche_centrale():
    """le Cœur du réseau, au bout de l'avenue (secteur 5)"""
    x, y = FLECHE
    mf = facade('f_coeur', 5, '#141e52', ('#b8f4ff', '#ffffff', '#c9a8ff'), cw=1.8, ch=2.6, allume=0.75, rond=9.0, force=2.6)
    cyl(x, y, 0, 9.0, 88, mf, haut=0.55, n=8)
    for a in (-135, -90, -45):
        t = math.radians(a)
        tube([(x + math.cos(t)*9.2, y + math.sin(t)*9.2, 2), (x + math.cos(t)*5.1, y + math.sin(t)*5.1, 88)], 0.45, neon(CYAN if a == -90 else VIO, 5, 6.0))
    cyl(x, y, 88, 4.6, 22, mf, haut=0.3, n=8)
    tube([(x, y, 110), (x, y, 134)], 0.55, neon(BLANC, 5, 6.0))
    for z, R in ((58, 17), (78, 13.5), (98, 9)):
        anneau(x, y, z, R, 0.55, neon(MAG if z == 78 else CYAN, 5, 6.0))
    sphere(x, y, 136, 2.0, neon(BLANC, 5, 9.0), seg=16)

def mobilier():
    """premier plan : sculpture-globe, jardinières, garde-corps"""
    acier = pbr('acier', '#38447c', 0.22, 0.95)
    cyl(-21.5, 33.5, 0, 2.2, 0.7, acier)
    anneau(-21.5, 33.5, 0.72, 2.25, 0.08, neon(CYAN, 1, 7.0, 0.08))
    sphere(-21.5, 33.5, 3.3, 2.1, pbr('globe', '#122060', 0.04, 0.85), seg=48)
    for a in (0, 1, 2):
        t = math.radians(a*60)
        pts = [(-21.5 + math.cos(2*math.pi*i/48)*2.14*math.cos(t), 33.5 + math.cos(2*math.pi*i/48)*2.14*math.sin(t), 3.3 + math.sin(2*math.pi*i/48)*2.14) for i in range(49)]
        tube(pts, 0.035, neon(CYAN, 1, 7.0, 0.06))
    anneau(-21.5, 33.5, 3.3, 2.75, 0.07, neon(MAG, 1, 7.0, 0.05))
    for x, y, s in ((20.5, 30.5, 1.15), (-30, 36, 0.9), (13.0, 44, 0.8), (-13.5, 46, 0.85)):
        cyl(x, y, 0, 1.5*s, 1.0*s, acier, haut=1.15)
        anneau(x, y, 1.0*s, 1.72*s, 0.07, neon(VERT, 1 if x < 0 else 2, 6.0, 0.08))
        arbre(x, y, 0.8*s, s, 1 if x < 0 else 2, seed=int(x*7 + y))
    for x0, x1, y, s in ((-26, -15.5, 29.0, 1), (15.0, 26, 27.5, 2)):
        for z in (0.75, 1.25):
            tube([(x0, y, z), (x1, y, z)], 0.07, acier)
        for i in range(int((x1 - x0)/1.1) + 1):
            tube([(x0 + i*1.1, y, 0), (x0 + i*1.1, y, 1.25)], 0.06, acier)
        tube([(x0, y, 1.31), (x1, y, 1.31)], 0.045, neon(MAG if s == 2 else CYAN, s, 5.0, 0.06))
    lampadaire(-17.5, 36, 1, CYAN, 7.0); lampadaire(16.8, 35, 2, MAG, 7.0)

# ───────────── lumière et caméra ─────────────
def monde():
    w = bpy.data.worlds.new('ciel'); bpy.context.scene.world = w
    if not w.node_tree: w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sx.inputs[0])
    rp = nt.nodes.new('ShaderNodeValToRGB'); cr = rp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = srgb('#3b2f86')
    cr.elements[1].position = 0.22; cr.elements[1].color = srgb('#1b2464')
    e = cr.elements.new(0.75); e.color = srgb('#070b24')
    nt.links.new(sx.outputs['Z'], rp.inputs['Fac'])
    bg = nt.nodes.new('ShaderNodeBackground'); nt.links.new(rp.outputs['Color'], bg.inputs['Color'])
    out = nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0], out.inputs['Surface'])
    return bg

def soleil(nom, couleur, force, rot, angle=4):
    l = bpy.data.lights.new(nom, 'SUN'); l.color = srgb(couleur)[:3]; l.energy = force; l.angle = math.radians(angle)
    o = lien(bpy.data.objects.new(nom, l)); o.rotation_euler = [math.radians(a) for a in rot]; return o

def zone(x, y, z, couleur, watts, taille=6, rot=(0, 0, 0)):
    l = bpy.data.lights.new('z', 'AREA'); l.color = srgb(couleur)[:3]; l.energy = watts; l.size = taille
    o = lien(bpy.data.objects.new('z', l)); o.location = (x, y, z); o.rotation_euler = [math.radians(a) for a in rot]
    o.visible_camera = False; return o

def camera():
    cam = bpy.data.cameras.new('cam'); cam.lens = 24; cam.sensor_width = 36; cam.sensor_fit = 'HORIZONTAL'
    cam.shift_y = 0.16*700/1200; cam.clip_end = 2000
    o = lien(bpy.data.objects.new('cam', cam)); o.location = (0, 0, CAMZ); o.rotation_euler = (math.pi/2, 0, 0)
    bpy.context.scene.camera = o

def vide():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear(); SECTEURS.clear(); BROUILLARD.clear(); BALISES.clear(); ENSEIGNES.clear(); POLICES.clear()

def construire():
    vide()
    camera()
    sol(); avenue()
    quartier_gauche_proche(); quartier_droit_proche(); quartiers_moyens(); quartiers_lointains()
    fleche_centrale(); mobilier(); signaletique()
