# © 2026 Claude PETINIOT – Tous droits réservés
# Bibliothèque de modélisation et de rendu pour les scènes de la chasse au trésor (Blender/bpy)
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, noise
from bpy_extras.object_utils import world_to_camera_view

R = random.Random(7)
def V(*a): return Vector(a)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    R.seed(7)

# ───────────── matières ─────────────
MATS = {}
def srgb(h):
    h = h.lstrip('#')
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (lin(int(h[0:2], 16)), lin(int(h[2:4], 16)), lin(int(h[4:6], 16)), 1)

def mat(name, color='#888888', rough=0.55, metal=0.0, spec=0.5, sss=0.0, emit=None, emit_s=0.0,
        color2=None, nscale=6.0, bump=0.0, bscale=30.0, trans=0.0, ior=1.45, coat=0.0, sheen=0.0, alpha=1.0, stretch=None):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name)
    if not m.node_tree: m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    i = b.inputs
    i['Base Color'].default_value = srgb(color)
    i['Roughness'].default_value = rough
    i['Metallic'].default_value = metal
    i['Specular IOR Level'].default_value = spec
    i['IOR'].default_value = ior
    if sss:
        i['Subsurface Weight'].default_value = sss
        i['Subsurface Scale'].default_value = 0.035
        i['Subsurface Radius'].default_value = (1.0, 0.45, 0.25)
    if trans: i['Transmission Weight'].default_value = trans
    if coat: i['Coat Weight'].default_value = coat
    if sheen: i['Sheen Weight'].default_value = sheen
    if alpha < 1: i['Alpha'].default_value = alpha
    if emit:
        i['Emission Color'].default_value = srgb(emit)
        i['Emission Strength'].default_value = emit_s
    if color2 or bump:
        tc = nt.nodes.new('ShaderNodeTexCoord')
        mp = nt.nodes.new('ShaderNodeMapping')
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
        if stretch: mp.inputs['Scale'].default_value = stretch
    if color2:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = nscale; n.inputs['Detail'].default_value = 6
        nt.links.new(mp.outputs['Vector'], n.inputs['Vector'])
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].position = 0.38; ramp.color_ramp.elements[0].color = srgb(color)
        ramp.color_ramp.elements[1].position = 0.66; ramp.color_ramp.elements[1].color = srgb(color2)
        nt.links.new(n.outputs['Fac'], ramp.inputs['Fac'])
        nt.links.new(ramp.outputs['Color'], i['Base Color'])
    if bump:
        n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = bscale; n2.inputs['Detail'].default_value = 4
        nt.links.new(mp.outputs['Vector'], n2.inputs['Vector'])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.06
        nt.links.new(n2.outputs['Fac'], bp.inputs['Height'])
        nt.links.new(bp.outputs['Normal'], i['Normal'])
    MATS[name] = m
    return m

# ───────────── objets ─────────────
CUR = []   # liste courante : chaque objet créé y est ajouté
def link(o):
    bpy.context.scene.collection.objects.link(o); CUR.append(o); return o

def obj_from_bm(name, bm, m=None, smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if m: me.materials.append(m)
    return link(bpy.data.objects.new(name, me))

def mesh(name, verts, faces, m=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if m: me.materials.append(m)
    return link(bpy.data.objects.new(name, me))

def place(o, loc=(0,0,0), rot=(0,0,0), scale=(1,1,1)):
    o.location = loc; o.rotation_euler = rot; o.scale = scale; return o

def sphere(loc, r, m, scale=(1,1,1), rot=(0,0,0), seg=40, name='sph'):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(12, seg//2), radius=r)
    return place(obj_from_bm(name, bm, m), loc, rot, scale)

def box(loc, size, m, rot=(0,0,0), bevel=0.02, name='box', smooth=False):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = place(obj_from_bm(name, bm, m, smooth=smooth), loc, rot)
    if bevel:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 3; md.limit_method = 'ANGLE'
    return o

def cyl(loc, r1, r2, h, m, rot=(0,0,0), seg=40, bevel=0.0, name='cyl', caps=True, scale=(1,1,1)):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=h)
    o = place(obj_from_bm(name, bm, m, smooth=True), loc, rot, scale)
    if bevel:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 3; md.limit_method = 'ANGLE'
    else:
        md = o.modifiers.new('es', 'EDGE_SPLIT'); md.split_angle = math.radians(40)
    return o

def lathe(profil, m, loc=(0,0,0), seg=40, name='tour', solid=0.0):
    """surface de révolution : profil = [(rayon, z), …]"""
    n = len(profil); verts, faces = [], []
    for j in range(seg):
        a = 2*math.pi*j/seg
        verts += [(r*math.cos(a), r*math.sin(a), z) for r, z in profil]
    for j in range(seg):
        k = (j+1)%seg
        for i in range(n-1):
            faces.append((j*n+i, k*n+i, k*n+i+1, j*n+i+1))
    o = place(mesh(name, verts, faces, m), loc)
    if solid:
        md = o.modifiers.new('so', 'SOLIDIFY'); md.thickness = solid; md.offset = -1
    return o

def torus(loc, R1, r, m, rot=(0,0,0), seg=48, scale=(1,1,1)):
    verts, faces = [], []
    n2 = 12
    for i in range(seg):
        a = 2*math.pi*i/seg
        for j in range(n2):
            b = 2*math.pi*j/n2
            verts.append(((R1 + r*math.cos(b))*math.cos(a), (R1 + r*math.cos(b))*math.sin(a), r*math.sin(b)))
    for i in range(seg):
        for j in range(n2):
            a = i*n2+j; b = ((i+1)%seg)*n2+j; c = ((i+1)%seg)*n2+(j+1)%n2; d = i*n2+(j+1)%n2
            faces.append((a,b,c,d))
    return place(mesh('tor', verts, faces, m), loc, rot, scale)

def tube(pts, radii, m, seg=10, name='tube', smoothpath=True, cap=True):
    """tube le long d'une courbe passant par les points (Catmull-Rom), rayon variable"""
    P = [Vector(p) for p in pts]
    if isinstance(radii, (int, float)): radii = [radii]*len(P)
    path, rad = [], []
    if smoothpath and len(P) > 2:
        ext = [P[0]*2-P[1]] + P + [P[-1]*2-P[-2]]
        for i in range(len(P)-1):
            p0,p1,p2,p3 = ext[i], ext[i+1], ext[i+2], ext[i+3]
            for k in range(10):
                t = k/10
                path.append(0.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t))
                rad.append(radii[i]*(1-t)+radii[i+1]*t)
        path.append(P[-1]); rad.append(radii[-1])
    else:
        path, rad = P, list(radii)
    verts, faces = [], []
    n = len(path)
    prev = None
    for i in range(n):
        d = (path[min(i+1,n-1)] - path[max(i-1,0)]).normalized()
        if prev is None:
            u = d.orthogonal().normalized()
        else:
            u = (prev - d*prev.dot(d)).normalized()
        prev = u; w = d.cross(u)
        for j in range(seg):
            a = 2*math.pi*j/seg
            verts.append(path[i] + (u*math.cos(a)+w*math.sin(a))*rad[i])
    for i in range(n-1):
        for j in range(seg):
            faces.append((i*seg+j, i*seg+(j+1)%seg, (i+1)*seg+(j+1)%seg, (i+1)*seg+j))
    if cap:
        faces.append(tuple(range(seg))[::-1]); faces.append(tuple((n-1)*seg+j for j in range(seg)))
    return mesh(name, verts, faces, m)

def fuse(objs, m, voxel=0.012, smooth=4, name='fuse'):
    """réunit des primitives en une seule forme « sculptée » (remaillage voxel)"""
    bm = bmesh.new()
    dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        o.modifiers.clear()
        me = o.data.copy()
        M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
        me.transform(M)
        if M.determinant() < 0: me.flip_normals()
        bm.from_mesh(me); bpy.data.meshes.remove(me)
        if o in CUR: CUR.remove(o)
        bpy.data.objects.remove(o)
    o = obj_from_bm(name, bm, m)
    md = o.modifiers.new('rm', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = voxel; md.use_smooth_shade = True
    if smooth:
        s = o.modifiers.new('sm', 'SMOOTH'); s.iterations = smooth; s.factor = 0.6
    return o

def displace(o, strength, size, seed=0, subdiv=0, axis=None):
    """déforme les sommets avec un bruit (rochers, sable, terrain)"""
    me = o.data
    bm = bmesh.new(); bm.from_mesh(me)
    if subdiv: bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=subdiv, use_grid_fill=True)
    bm.normal_update()
    off = Vector((seed*13.7, seed*3.1, seed*7.9))
    for v in bm.verts:
        n = noise.fractal(v.co/size + off, 0.9, 2.0, 4)
        v.co += (Vector(axis) if axis else v.normal) * n * strength
    bm.to_mesh(me); bm.free(); me.update()
    return o

def rock(loc, r, m, scale=(1,1,1), seed=1, rot=None, rough=0.35, flat=False):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=r)
    off = Vector((seed*9.1, seed*4.3, seed*1.7))
    for v in bm.verts:
        d = v.co.normalized()
        n = noise.fractal(d*1.6 + off, 1.0, 2.0, 5)
        c = noise.cell(d*2.3 + off) * 0.10
        v.co = d * r * (1 + rough*n + c*rough)
    o = obj_from_bm('rock', bm, m, smooth=not flat)
    return place(o, loc, rot if rot else (R.uniform(-.3,.3), R.uniform(-.3,.3), R.uniform(0,6.28)), scale)

def grid(x0, x1, y0, y1, nx, ny, fz, m, name='grid'):
    verts, faces = [], []
    for j in range(ny+1):
        y = y0 + (y1-y0)*j/ny
        for i in range(nx+1):
            x = x0 + (x1-x0)*i/nx
            verts.append((x, y, fz(x, y)))
    for j in range(ny):
        for i in range(nx):
            a = j*(nx+1)+i
            faces.append((a, a+1, a+nx+2, a+nx+1))
    return mesh(name, verts, faces, m)

def nz(x, y, s=1.0, seed=0):
    return noise.fractal(Vector((x/s + seed*3.3, y/s - seed*1.1, seed*0.7)), 1.0, 2.0, 4)

def group(objs, loc=(0,0,0), rot=(0,0,0), scale=(1,1,1), name='grp'):
    e = bpy.data.objects.new(name, None); link(e)
    for o in objs:
        if o.parent is None and o is not e: o.parent = e
    return place(e, loc, rot, scale if hasattr(scale, '__len__') else (scale,)*3)

class collect:
    """with collect() as L: … → L contient les objets créés"""
    def __enter__(self):
        self.start = len(CUR); self.L = []; return self.L
    def __exit__(self, *a):
        self.L.extend(o for o in CUR[self.start:])

# ───────────── lumière, ciel, caméra ─────────────
def sun(energy, color, elev, azim, angle=3.0):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.color = srgb(color)[:3]; l.angle = math.radians(angle)
    o = link(bpy.data.objects.new('sun', l))
    e, a = math.radians(elev), math.radians(azim)   # azim 0 = lumière venant de la caméra (-Y), 90 = de la droite
    d = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return o

def area(loc, target, energy, color, size=2.0):
    l = bpy.data.lights.new('area', 'AREA'); l.energy = energy; l.color = srgb(color)[:3]; l.size = size
    o = link(bpy.data.objects.new('area', l)); o.location = loc
    o.rotation_euler = (Vector(loc)-Vector(target)).to_track_quat('Z', 'Y').to_euler()
    o.visible_camera = False
    return o

def point(loc, energy, color, r=0.05):
    l = bpy.data.lights.new('pt', 'POINT'); l.energy = energy; l.color = srgb(color)[:3]; l.shadow_soft_size = r
    o = link(bpy.data.objects.new('pt', l)); o.location = loc
    return o

def sky(top, horizon, ground, strength=1.0, clouds=None, cloud_amount=0.5, stars=False):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w
    if not w.node_tree: w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes['Background']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sx.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -0.1; mr.inputs['From Max'].default_value = 0.5
    nt.links.new(sx.outputs['Z'], mr.inputs['Value'])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = srgb(ground)
    cr.elements[1].position = 0.19; cr.elements[1].color = srgb(horizon)
    e = cr.elements.new(1.0); e.color = srgb(top)
    nt.links.new(mr.outputs['Result'], ramp.inputs['Fac'])
    col = ramp.outputs['Color']
    if clouds:
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.0, 3.2)
        nt.links.new(tc.outputs['Generated'], mp.inputs['Vector'])
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.6; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = 0.62
        nt.links.new(mp.outputs['Vector'], n.inputs['Vector'])
        r2 = nt.nodes.new('ShaderNodeValToRGB')
        r2.color_ramp.elements[0].position = 0.62 - 0.14*cloud_amount; r2.color_ramp.elements[1].position = 0.74
        nt.links.new(n.outputs['Fac'], r2.inputs['Fac'])
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
        nt.links.new(r2.outputs['Color'], mx.inputs['Factor'])
        nt.links.new(col, mx.inputs['A']); mx.inputs['B'].default_value = srgb(clouds)
        col = mx.outputs['Result']
    if stars:
        vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 90
        nt.links.new(tc.outputs['Generated'], vo.inputs['Vector'])
        r3 = nt.nodes.new('ShaderNodeValToRGB')
        r3.color_ramp.elements[0].position = 0.0; r3.color_ramp.elements[0].color = (1,1,1,1)
        r3.color_ramp.elements[1].position = 0.07; r3.color_ramp.elements[1].color = (0,0,0,1)
        nt.links.new(vo.outputs['Distance'], r3.inputs['Fac'])
        ad = nt.nodes.new('ShaderNodeMix'); ad.data_type = 'RGBA'; ad.blend_type = 'ADD'; ad.inputs['Factor'].default_value = 1.0
        nt.links.new(col, ad.inputs['A']); nt.links.new(r3.outputs['Color'], ad.inputs['B'])
        col = ad.outputs['Result']
    nt.links.new(col, bg.inputs['Color'])
    bg.inputs['Strength'].default_value = strength
    return w

def camera(loc, target, lens=40, fstop=None, focus=None):
    c = bpy.data.cameras.new('cam'); c.lens = lens; c.sensor_width = 36
    o = link(bpy.data.objects.new('cam', c)); o.location = loc
    o.rotation_euler = (Vector(loc)-Vector(target)).to_track_quat('Z', 'Y').to_euler()
    if fstop:
        c.dof.use_dof = True; c.dof.aperture_fstop = fstop
        c.dof.focus_distance = (Vector(focus if focus else target)-Vector(loc)).length
    bpy.context.scene.camera = o
    bpy.context.view_layer.update()
    return o

def screen(p):
    """position d'un point 3D dans l'image (0..1, origine en haut à gauche)"""
    s = bpy.context.scene
    c = world_to_camera_view(s, s.camera, Vector(p))
    return (round(c.x, 4), round(1-c.y, 4))

def render_setup(w, h, samples, look='AgX - Medium High Contrast', exposure=0.0, transform='AgX'):
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    c = s.cycles
    c.device = 'CPU'; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.02
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 12
    c.sample_clamp_indirect = 6; c.caustics_reflective = False; c.caustics_refractive = False
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100
    s.render.use_persistent_data = False
    s.view_settings.view_transform = transform
    try: s.view_settings.look = look
    except Exception: s.view_settings.look = 'None'
    s.view_settings.exposure = exposure
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'

def render(path, transparent=False, border=None):
    s = bpy.context.scene
    s.render.film_transparent = transparent
    if border:
        x0, y0, x1, y1 = border          # repère image, origine en haut à gauche
        s.render.use_border = True; s.render.use_crop_to_border = True
        s.render.border_min_x = x0; s.render.border_max_x = x1
        s.render.border_min_y = 1-y1; s.render.border_max_y = 1-y0
    else:
        s.render.use_border = False
    s.render.filepath = path
    bpy.ops.render.render(write_still=True)

def all_children(o):
    L = [o]
    for c in o.children: L += all_children(c)
    return L

def bbox_screen(objs, pad=0.015):
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    xs, ys = [], []
    for o in objs:
        if o.type != 'MESH': continue
        ev = o.evaluated_get(dg)
        for c in ev.bound_box:
            x, y = screen(ev.matrix_world @ Vector(c))
            xs.append(x); ys.append(y)
    return (max(0, min(xs)-pad), max(0, min(ys)-pad), min(1, max(xs)+pad), min(1, max(ys)+pad))
