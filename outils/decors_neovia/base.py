# © 2026 Claude PETINIOT – Tous droits réservés
# Outils communs : matières, formes, caméra, lumière et calcul des images de « Mission Néovia 2050 » (Blender, moteur Cycles).
import bpy, bmesh, math, os, random, time
import numpy as np
from mathutils import Vector as V, Matrix, Euler
import ciel, post

ICI = os.path.dirname(os.path.abspath(__file__)); SORTIE = os.path.join(ICI, 'sortie')
os.makedirs(SORTIE, exist_ok=True)
MATS = {}

def lin(h):
    h = h.lstrip('#'); f = lambda c: c/12.92 if c <= 0.04045 else ((c + .055)/1.055)**2.4
    return tuple(f(int(h[i:i+2], 16)/255) for i in (0, 2, 4)) + (1.0,)

def vider():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear()

# ───────────── matières ─────────────
class NT:
    """petit constructeur de matières : chaque méthode renvoie une sortie de nœud"""
    def __init__(s, nom):
        s.m = bpy.data.materials.new(nom); s.m.use_nodes = True; s.t = s.m.node_tree
        for n in list(s.t.nodes): s.t.nodes.remove(n)
        s.out = s.n('ShaderNodeOutputMaterial'); s._tc = None
    def n(s, typ, **kw):
        n = s.t.nodes.new(typ)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def rel(s, a, b):
        if hasattr(a, 'links'): s.t.links.new(a, b)
        elif a is not None:
            try: b.default_value = a
            except Exception: b.default_value = tuple(a)[:3] if hasattr(a, '__len__') else (a,)*3
    def co(s, quoi='Object'):
        if s._tc is None: s._tc = s.n('ShaderNodeTexCoord')
        return s._tc.outputs[quoi]
    def geo(s, quoi): return s.n('ShaderNodeNewGeometry').outputs[quoi]
    def alea(s): return s.n('ShaderNodeObjectInfo').outputs['Random']
    def attr(s, nom, quoi='Fac'): return s.n('ShaderNodeAttribute', attribute_name=nom).outputs[quoi]
    def ech(s, v, e=(1, 1, 1), r=(0, 0, 0), p=(0, 0, 0)):
        n = s.n('ShaderNodeMapping'); s.rel(v, n.inputs['Vector']); n.inputs['Scale'].default_value = e; n.inputs['Rotation'].default_value = r; n.inputs['Location'].default_value = p
        return n.outputs[0]
    def bruit(s, e=5, d=4, r=.5, v=None, dist=0, quoi=0):
        n = s.n('ShaderNodeTexNoise'); s.rel(v if v is not None else s.co(), n.inputs['Vector'])
        n.inputs['Scale'].default_value = e; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; n.inputs['Distortion'].default_value = dist
        return n.outputs[quoi]
    def voro(s, e=5, v=None, trait='F1', quoi='Distance', al=1):
        n = s.n('ShaderNodeTexVoronoi', feature=trait); s.rel(v if v is not None else s.co(), n.inputs['Vector']); n.inputs['Scale'].default_value = e; n.inputs['Randomness'].default_value = al
        return n.outputs[quoi]
    def onde(s, e=5, dist=0, v=None, dir='X', d=2, ds=1.0):
        n = s.n('ShaderNodeTexWave', bands_direction=dir); s.rel(v if v is not None else s.co(), n.inputs['Vector']); n.inputs['Scale'].default_value = e; n.inputs['Distortion'].default_value = dist; n.inputs['Detail'].default_value = d; n.inputs['Detail Scale'].default_value = ds
        return n.outputs[1]
    def ma(s, op, a, b=None, c=None, clamp=False):
        n = s.n('ShaderNodeMath', operation=op, use_clamp=clamp)
        for i, x in enumerate((a, b, c)):
            if x is not None: s.rel(x, n.inputs[i])
        return n.outputs[0]
    def rampe(s, f, stops, interp='LINEAR'):
        n = s.n('ShaderNodeValToRGB'); s.rel(f, n.inputs[0]); cr = n.color_ramp; cr.interpolation = interp
        while len(cr.elements) > 1: cr.elements.remove(cr.elements[-1])
        for i, (p, c) in enumerate(stops):
            e = cr.elements[0] if i == 0 else cr.elements.new(p)
            e.position = p; e.color = lin(c) if isinstance(c, str) else (c, c, c, 1)
        return n.outputs[0]
    def plage(s, f, a, b, c=0.0, d=1.0, lisse=False):
        n = s.n('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP' if lisse else 'LINEAR'); s.rel(f, n.inputs[0])
        for i, x in enumerate((a, b, c, d)): n.inputs[i+1].default_value = x
        return n.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        n = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mode); s.rel(f, n.inputs[0])
        s.rel(lin(a) if isinstance(a, str) else a, n.inputs[6]); s.rel(lin(b) if isinstance(b, str) else b, n.inputs[7])
        return n.outputs[2]
    def sep(s, v):
        n = s.n('ShaderNodeSeparateXYZ'); s.rel(v, n.inputs[0]); return n.outputs
    def comb(s, x, y, z):
        n = s.n('ShaderNodeCombineXYZ')
        for i, a in enumerate((x, y, z)): s.rel(a, n.inputs[i])
        return n.outputs[0]
    def tsv(s, c, h=.5, sa=1, v=1):
        n = s.n('ShaderNodeHueSaturation'); s.rel(c, n.inputs['Color']); s.rel(h, n.inputs['Hue']); s.rel(sa, n.inputs['Saturation']); s.rel(v, n.inputs['Value']); return n.outputs[0]
    def relief(s, h, force=.3, dist=.02, normale=None):
        n = s.n('ShaderNodeBump'); n.inputs['Strength'].default_value = force; n.inputs['Distance'].default_value = dist; s.rel(h, n.inputs['Height'])
        if normale is not None: s.rel(normale, n.inputs['Normal'])
        return n.outputs[0]
    def pbr(s, c, rough=.5, metal=0., normale=None, spec=.5, **kw):
        b = s.n('ShaderNodeBsdfPrincipled'); s.rel(lin(c) if isinstance(c, str) else c, b.inputs['Base Color'])
        s.rel(rough, b.inputs['Roughness']); s.rel(metal, b.inputs['Metallic']); s.rel(spec, b.inputs['Specular IOR Level'])
        if normale is not None: s.rel(normale, b.inputs['Normal'])
        for k, v in kw.items():
            s.rel(lin(v) if isinstance(v, str) else v, b.inputs[k.replace('_', ' ')])
        return b.outputs[0]
    def fin(s, sh, disp=None, lum=None, veg=None, eau=None):
        s.t.links.new(sh, s.out.inputs['Surface'])
        for nom, v in (('lum', lum), ('veg', veg), ('eau', eau)):
            if v is not None:
                a = s.n('ShaderNodeOutputAOV'); a.aov_name = nom; s.rel(v, a.inputs['Value'])
        return s.m

def mat(nom, f):
    """matière mise en cache"""
    if nom not in MATS: MATS[nom] = f(NT(nom))
    return MATS[nom]

def uni(nom, c, rough=.5, metal=0., grain=0.0, **kw):
    def f(t):
        r = rough; n = None
        if grain:
            g = t.bruit(180, 3); n = t.relief(g, grain, .002); r = t.plage(t.bruit(9, 5), .3, .7, rough*.8, min(1, rough*1.25))
        return t.fin(t.pbr(c, r, metal, n, **kw))
    return mat(nom, f)

def lampe(nom, c, force, lum=1.0):
    def f(t):
        e = t.n('ShaderNodeEmission'); e.inputs[0].default_value = lin(c); e.inputs[1].default_value = force
        return t.fin(e.outputs[0], lum=lum)
    return mat(nom, f)

def verre(nom='verre', teinte='#dfe9ec', rough=0.0, reflet=1.6):
    """vitrage mince : laisse passer la lumière et reflète le ciel"""
    def f(t):
        fr = t.n('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.5
        a = t.n('ShaderNodeBsdfTransparent'); a.inputs[0].default_value = lin(teinte)
        g = t.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = rough
        m = t.n('ShaderNodeMixShader'); t.rel(t.ma('MULTIPLY', fr.outputs[0], reflet, clamp=True), m.inputs[0]); t.t.links.new(a.outputs[0], m.inputs[1]); t.t.links.new(g.outputs[0], m.inputs[2])
        return t.fin(m.outputs[0])
    return mat(nom, f)

# ───────────── formes ─────────────
def lien(o, col=None):
    (col or bpy.context.scene.collection).objects.link(o); return o
def collection(nom, visible=False):
    c = bpy.data.collections.new(nom)
    if visible: bpy.context.scene.collection.children.link(c)
    return c
def maille(nom, vs, fs, m=None, lisse=False, col=None, idx=None):
    me = bpy.data.meshes.new(nom)
    vs = np.asarray(vs, np.float32)
    if isinstance(fs, np.ndarray):
        k = fs.shape[1]; n = len(fs)
        me.vertices.add(len(vs)); me.vertices.foreach_set('co', vs.ravel())
        me.loops.add(n*k); me.loops.foreach_set('vertex_index', fs.ravel().astype(np.int32))
        me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n*k, k, dtype=np.int32))
    else: me.from_pydata([tuple(map(float, v)) for v in vs], [], fs)
    for x in (m if isinstance(m, (list, tuple)) else [m] if m else []): me.materials.append(x)
    if idx is not None: me.polygons.foreach_set('material_index', np.asarray(idx, np.int32))
    if lisse: me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    me.update(calc_edges=True); me.validate()
    return lien(bpy.data.objects.new(nom, me), col)
def biseau(o, w=.01, seg=3, ang=35):
    md = o.modifiers.new('b', 'BEVEL'); md.width = w; md.segments = seg; md.limit_method = 'ANGLE'; md.angle_limit = math.radians(ang); md.harden_normals = False
    o.data.polygons.foreach_set('use_smooth', np.ones(len(o.data.polygons), bool)); 
    return o
def boite(x, y, z, sx, sy, sz, m, bev=.004, rz=0., nom='boite', col=None, seg=2):
    """parallélépipède : (x, y) centre, z = bas"""
    a, b = sx/2, sy/2
    vs = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a, -b, sz), (a, -b, sz), (a, b, sz), (-a, b, sz)]
    fs = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = maille(nom, vs, fs, m, col=col); o.location = (x, y, z); o.rotation_euler.z = rz
    if bev: biseau(o, min(bev, .45*min(sx, sy, sz)), seg)
    return o
def cyl(x, y, z, r, h, m, r2=None, n=48, axe='Z', bev=0, nom='cyl', col=None):
    r2 = r if r2 is None else r2
    a = np.arange(n)*2*math.pi/n
    vs = np.vstack([np.c_[np.cos(a)*r, np.sin(a)*r, np.zeros(n)], np.c_[np.cos(a)*r2, np.sin(a)*r2, np.full(n, h)]])
    fs = [(i, (i+1) % n, (i+1) % n + n, i + n) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2*n))]
    o = maille(nom, vs, fs, m, col=col); o.location = (x, y, z)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    if axe == 'X': o.rotation_euler = (0, math.pi/2, 0)
    if axe == 'Y': o.rotation_euler = (-math.pi/2, 0, 0)
    if bev: biseau(o, bev, 3)
    return o
def tour(prof, m, n=64, nom='tour', x=0, y=0, z=0, col=None, ferme=False):
    """surface de révolution d'un profil [(rayon, hauteur)…]"""
    k = len(prof); a = np.arange(n)*2*math.pi/n
    vs = np.vstack([np.c_[np.cos(a)*r, np.sin(a)*r, np.full(n, h)] for r, h in prof])
    fs = np.array([(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k-1) for i in range(n)])
    o = maille(nom, vs, fs, m, True, col); o.location = (x, y, z); return o
def tube(pts, r, m, nom='tube', col=None, res=4, lisse=False, rayons=None):
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True; cu.resolution_u = 12
    if lisse:
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
        for i, p in enumerate(pts):
            b = sp.bezier_points[i]; b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
            if rayons: b.radius = rayons[i]
    else:
        sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1)
        for i, p in enumerate(pts):
            sp.points[i].co = (*p, 1)
            if rayons: sp.points[i].radius = rayons[i]
    cu.materials.append(m); return lien(bpy.data.objects.new(nom, cu), col)
def sphere(x, y, z, r, m, seg=48, ech=(1, 1, 1), nom='sph', col=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r); me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.materials.append(m)
    o = lien(bpy.data.objects.new(nom, me), col); o.location = (x, y, z); o.scale = ech; return o
def extruder(contour, h, m, nom='ext', bev=.0, plan='XY', col=None, trous=()):
    """extrude un contour plan (trous possibles) ; plan 'XZ' : contour dressé, épaisseur selon y"""
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = h/2; cu.bevel_depth = bev; cu.bevel_resolution = 3
    for c in (contour, *trous):
        sp = cu.splines.new('POLY'); sp.points.add(len(c)-1); sp.use_cyclic_u = True
        for i, p in enumerate(c): sp.points[i].co = (p[0], p[1], 0, 1)
    cu.materials.append(m); o = lien(bpy.data.objects.new(nom, cu), col)
    if plan == 'XZ': o.rotation_euler = (math.pi/2, 0, 0)
    return o
def rect_rond(w, h, r, n=8, cx=0, cy=0):
    p = []
    for q, (a, b) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for i in range(n+1):
            t = math.pi/2*(q + i/n); p.append((cx + a*(w/2-r) + r*math.cos(t), cy + b*(h/2-r) + r*math.sin(t)))
    return p
def rond(r, n=64, cx=0, cy=0): return [(cx + r*math.cos(2*math.pi*i/n), cy + r*math.sin(2*math.pi*i/n)) for i in range(n)]
def texte(t, x, y, z, taille, m, police='inter-600', rx=math.pi/2, rz=0., aligne='CENTER', ep=.002, col=None):
    ttf = os.path.join(SORTIE, police + '.ttf')
    if not os.path.exists(ttf):
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(ICI, '..', '..', 'mission-neovia', 'css', 'fonts', police + '.woff2')); f.flavor = None; f.save(ttf)
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = t; cu.font = bpy.data.fonts.load(ttf, check_existing=True); cu.size = taille; cu.extrude = ep; cu.align_x = aligne; cu.align_y = 'CENTER'; cu.materials.append(m)
    o = lien(bpy.data.objects.new('txt', cu), col); o.location = (x, y, z); o.rotation_euler = (rx, 0, rz); return o

# ───────────── semis d'objets (herbe, feuilles, arbres) ─────────────
def semis(nom, pts, rot, ech, collec, choix=None, col=None):
    """place des copies des objets d'une collection sur des points (Geometry Nodes : très économe en mémoire)"""
    n = len(pts); me = bpy.data.meshes.new(nom); me.vertices.add(n); me.vertices.foreach_set('co', np.asarray(pts, np.float32).ravel())
    a = me.attributes.new('rot', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.asarray(rot, np.float32).ravel())
    e = np.asarray(ech, np.float32); e = np.repeat(e[:, None], 3, 1) if e.ndim == 1 else e
    a = me.attributes.new('ech', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', e.ravel())
    k = len(collec.objects)
    a = me.attributes.new('ch', 'INT', 'POINT'); a.data.foreach_set('value', np.asarray(choix if choix is not None else np.random.default_rng(1).integers(0, k, n), np.int32))
    o = lien(bpy.data.objects.new(nom, me), col)
    g = bpy.data.node_groups.new('semis_' + nom, 'GeometryNodeTree')
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N = g.nodes; L = g.links; gi = N.new('NodeGroupInput'); go = N.new('NodeGroupOutput'); ip = N.new('GeometryNodeInstanceOnPoints'); ci = N.new('GeometryNodeCollectionInfo')
    ci.inputs['Collection'].default_value = collec; ci.inputs['Separate Children'].default_value = True; ci.inputs['Reset Children'].default_value = True
    ip.inputs['Pick Instance'].default_value = True
    def at(nomA, typ):
        q = N.new('GeometryNodeInputNamedAttribute'); q.data_type = typ; q.inputs['Name'].default_value = nomA
        return [s for s in q.outputs if s.enabled and s.name == 'Attribute'][0]
    e2r = N.new('FunctionNodeEulerToRotation'); L.new(at('rot', 'FLOAT_VECTOR'), e2r.inputs[0])
    L.new(gi.outputs[0], ip.inputs['Points']); L.new(ci.outputs[0], ip.inputs['Instance']); L.new(e2r.outputs[0], ip.inputs['Rotation']); L.new(at('ech', 'FLOAT_VECTOR'), ip.inputs['Scale']); L.new(at('ch', 'INT'), ip.inputs['Instance Index'])
    L.new(ip.outputs[0], go.inputs[0]); md = o.modifiers.new('semis', 'NODES'); md.node_group = g
    return o

# ───────────── caméra, lumière, calcul ─────────────
class Vue:
    def __init__(s, pos, tangage=0., lacet=0., focale=30., decal=(0, 0), f=None, nettete=None):
        s.pos, s.t, s.l, s.f, s.decal = pos, tangage, lacet, focale, decal
        c = bpy.data.cameras.new('cam'); o = lien(bpy.data.objects.new('cam', c)); bpy.context.scene.camera = o
        o.location = pos; o.rotation_euler = (math.radians(90 + tangage), 0, math.radians(-lacet))
        c.lens = focale; c.sensor_width = 36; c.shift_x, c.shift_y = decal; c.clip_start = .02; c.clip_end = 60000
        if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = nettete
        s.o = o
    def proj(s, p, w=1.0, asp=16/9):
        """point 3D -> (x, y) dans l'image, de 0 à 1"""
        from bpy_extras.object_utils import world_to_camera_view as wc
        bpy.context.view_layer.update()
        q = wc(bpy.context.scene, s.o, V(p)); return (round(q.x, 4), round(1 - q.y, 4), round(q.z, 2))

def panorama(etat, az, w=1536):
    f = os.path.join(SORTIE, f'pano-{etat}-{az:g}-{ciel.SOLEIL_EL:g}.npy')
    if not os.path.exists(f): np.save(f, ciel.panorama(etat, az, w))
    return np.load(f)

def soleil_lampe(etat, az, force=1.0, angle=.9):
    s = ciel.soleil(az); e = ciel.ETATS[etat]
    hr, hm = ciel.prof_soleil(0., 0., ciel.RT + 60., *s)
    B = np.array([5.8e-6, 13.5e-6, 33.1e-6]) + np.array([0.65e-6, 1.88e-6, 0.085e-6])
    c = 22*np.exp(-B*hr*.8 - e['bm']*.62*hm)*force
    d = bpy.data.lights.new('soleil', 'SUN'); d.energy = float(c.max()); d.color = tuple(c/c.max()); d.angle = math.radians(angle)
    o = lien(bpy.data.objects.new('soleil', d)); o.rotation_euler = V((-s[0], -s[1], -s[2])).to_track_quat('-Z', 'Y').to_euler()
    return c
def ciel_monde(etat, az, force=1.0):
    p = panorama(etat, az); h, w = p.shape[:2]; p = np.minimum(p, 30.0)
    im = bpy.data.images.new('pano', w, h, float_buffer=True); im.colorspace_settings.name = 'Linear Rec.709' if 'Linear Rec.709' in [x.name for x in im.bl_rna.properties] else im.colorspace_settings.name
    im.pixels.foreach_set(np.concatenate([p[::-1], np.ones((h, w, 1), np.float32)], -1).astype(np.float32).ravel()); im.update(); im.pack()
    wd = bpy.data.worlds.new('ciel'); bpy.context.scene.world = wd; wd.use_nodes = True; t = wd.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = im; b = t.nodes.new('ShaderNodeBackground'); b.inputs[1].default_value = force; o = t.nodes.new('ShaderNodeOutputWorld')
    t.links.new(e.outputs[0], b.inputs[0]); t.links.new(b.outputs[0], o.inputs[0])
    wd.cycles.sampling_method = 'MANUAL'; wd.cycles.sample_map_resolution = 1024
def aire(x, y, z, sx, sy, c, force, rot=(0, 0, 0), nom='aire', visible=False):
    d = bpy.data.lights.new(nom, 'AREA'); d.shape = 'RECTANGLE'; d.size = sx; d.size_y = sy; d.color = lin(c)[:3]; d.energy = force
    o = lien(bpy.data.objects.new(nom, d)); o.location = (x, y, z); o.rotation_euler = [math.radians(a) for a in rot]; o.visible_camera = visible; return o

PORTEE = 30000.0
def _exr(f):
    import OpenEXR
    q = {}
    for part in OpenEXR.File(f).parts:
        for k, v in part.channels.items():
            q[next(z for z in ('Combined', 'Mist', 'lum', 'veg', 'eau', '?') if z in part.name() + '.' + k or z == '?')] = v.pixels
    os.remove(f); return q
def calculer(nom, w=1920, h=1080, ech=96, seuil=.02, bords=None, rebonds=6, transp=12):
    """calcule la scène ; renvoie un dictionnaire de tableaux : img (linéaire), a (opacité), d (distance), lum, veg"""
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles
    c.samples = ech; c.use_adaptive_sampling = True; c.adaptive_threshold = seuil; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.denoising_quality = 'HIGH'
    c.max_bounces = rebonds; c.diffuse_bounces = 3; c.glossy_bounces = 4; c.transmission_bounces = 6; c.transparent_max_bounces = transp
    c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 8.0; c.sample_clamp_direct = 0; c.blur_glossy = .5
    r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.film_transparent = True; r.use_persistent_data = False
    r.use_border = bool(bords)
    if bords: r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = bords[0], bords[1], 1 - bords[3], 1 - bords[2]; r.use_crop_to_border = True
    vl = bpy.context.view_layer; vl.use_pass_mist = True
    for n in ('lum', 'veg', 'eau'):
        if n not in [a.name for a in vl.aovs]: a = vl.aovs.add(); a.name = n; a.type = 'VALUE'
    if not sc.world: sc.world = bpy.data.worlds.new('w')
    m = sc.world.mist_settings; m.start = 0; m.depth = PORTEE; m.falloff = 'LINEAR'
    r.image_settings.media_type = 'MULTI_LAYER_IMAGE'; r.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; r.image_settings.color_depth = '32'
    f = os.path.join(SORTIE, nom + '.exr'); r.filepath = f; t = time.time(); x = lambda q, n: q[n][..., 0] if q[n].ndim == 3 else q[n]
    bpy.ops.render.render(write_still=True); q = _exr(f)
    rgba = q['Combined']; out = dict(img=np.nan_to_num(rgba[..., :3]), a=rgba[..., 3], d=x(q, 'Mist')*PORTEE, lum=x(q, 'lum'), veg=x(q, 'veg'), eau=x(q, 'eau')); out['ad'] = out['a']
    # second calcul rapide sans les vitres : leurs reflets fausseraient la distance de ce qui est derrière
    vit = [o for o in bpy.data.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('verre')]
    if vit:
        for o in vit: o.hide_render = True
        c.samples = 24; c.use_denoising = False; c.max_bounces = 0; bpy.ops.render.render(write_still=True); q = _exr(f); out['d'] = x(q, 'Mist')*PORTEE; out['ad'] = q['Combined'][..., 3]
        for o in vit: o.hide_render = False
    print(f'{nom} : {time.time()-t:.0f} s', flush=True); return out

def brume(q, vue, etat, az, force=1.0, sol=0., nuages=True, graine=3, hc=260.0, k=None):
    """compose le ciel et l'épaisseur d'air (plus dense près du sol) derrière et devant la scène"""
    h, w = q['a'].shape
    d = ciel.dirs_camera(w, h, vue.f, vue.t, vue.l, decal=vue.decal)
    c, an = ciel.ciel_dirs(d, etat, az, nuages=nuages, graine=graine)
    q['nuages'] = an
    # lumière de l'air à l'horizon, dans la direction de chaque pixel
    dh = d.copy(); dh[..., 2] = .035; dh /= np.linalg.norm(dh, axis=-1, keepdims=True)
    p = max(1, w//240); air = ciel.ciel_dirs(dh[:1, ::p], etat, az, nuages=False)[0][0]
    air = np.stack([np.interp(np.arange(w), np.arange(0, w, p), air[:, i]) for i in range(3)], -1)[None]
    k = (dict(avant=1/5200., apres=1/15000.)[etat] if k is None else k)*force
    dist = np.where(q['ad'] > .004, (q['d'] - PORTEE*(1 - q['ad']))/np.maximum(q['ad'], .004), 0)      # distance des surfaces visibles, sans la part de ciel
    dz = d[..., 2]; z0 = vue.pos[2] - sol
    H = hc; u = dz*dist/H
    ep = np.exp(-max(z0, 0)/H)*dist*np.where(np.abs(u) < 1e-4, 1.0, (1 - np.exp(-np.clip(u, -30, 30)))/np.where(np.abs(u) < 1e-4, 1, u))
    T = np.exp(-k*np.clip(ep, 0, 1e6))[..., None]
    im = q['img']*T + air*(1 - T)*np.minimum(q['a'], q['ad'])[..., None]*.92
    q['T'] = T[..., 0]
    return im + c*(1 - q['a'][..., None])

def developper(im, expo, contraste=1.12, sat=1.12, chaud=(1.0, 1.0, 1.0), halo=.07, grain=.007, vig=.18, k=None):
    k = im.shape[1]/1920 if k is None else k
    v = post.agx(post.bloom(im*expo, halo, k), contraste, sat, chaud)
    # verts de pellicule : plus doux, tirés vers l'olive
    g = np.clip(v[..., 1] - np.maximum(v[..., 0], v[..., 2]), 0, 1); v[..., 0] += g*.62; v[..., 2] += g*.30; v[..., 1] -= g*.10
    return post.finir(post.aberration(v), grain, vig)
