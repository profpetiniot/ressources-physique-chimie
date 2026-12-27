# © 2026 Claude PETINIOT – Tous droits réservés
import math
# Personnages (enfants explorateurs, gardien, sorcier, perroquet) : modelés en 3D, style film d'animation
from lib import *

def skin_mat(name, color, blush):
    if name in MATS: return MATS[name]
    m = mat(name, color, rough=0.5, spec=0.35, sss=0.35)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    ds = []
    for sx in (-1, 1):
        d = nt.nodes.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'
        nt.links.new(tc.outputs['Object'], d.inputs[0]); d.inputs[1].default_value = (sx*0.165, -0.19, -0.075)
        ds.append(d)
    mn = nt.nodes.new('ShaderNodeMath'); mn.operation = 'MINIMUM'
    nt.links.new(ds[0].outputs['Value'], mn.inputs[0]); nt.links.new(ds[1].outputs['Value'], mn.inputs[1])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.02; mr.inputs['From Max'].default_value = 0.105
    mr.inputs['To Min'].default_value = 0.75; mr.inputs['To Max'].default_value = 0.0
    nt.links.new(mn.outputs[0], mr.inputs['Value'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    nt.links.new(mr.outputs['Result'], mx.inputs['Factor'])
    mx.inputs['A'].default_value = srgb(color); mx.inputs['B'].default_value = srgb(blush)
    nt.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    return m

SKINS = {'clair': ('#F6C6A4', '#EE8578'), 'dore': ('#E0A477', '#D4695A'), 'brun': ('#A86C45', '#B04A3C'), 'fonce': ('#6E4128', '#8E3B30')}

def head_surface(x, z, R0=0.27):
    """profondeur (y) de la surface du visage en (x, z) relatifs au centre de la tête"""
    t = 1 - (x/R0)**2 - (z/(R0*0.98))**2
    return -R0*0.94*math.sqrt(max(t, 0.02))

def perso(nom, loc=(0,0,0), rot=0, scale=1.0, peau='clair', cheveux='#5a3418', coupe='court', haut='#F2603F', bas='#2d4a6b',
          chaussures='#6b3b1e', chapeau=None, chapeau_col='#c92f2f', bras=None, jambes=None, bouche='sourire', yeux='#5b3a1e',
          regard=(0,0), tete=(0,0,0), sac=None, lunettes=False, barbe=None, robe=None, clos=False):
    with collect() as objs:
        sk_c, blush = SKINS[peau]
        sk = skin_mat('peau_'+nom, sk_c, blush)
        skb = mat('peau2_'+peau, sk_c, rough=0.5, spec=0.35, sss=0.3)
        shirt = mat('haut_'+nom, haut, rough=0.8, sheen=0.3, bump=0.12, bscale=90)
        pant = mat('bas_'+nom, bas, rough=0.85, bump=0.18, bscale=70)
        shoe = mat('shoe_'+nom, chaussures, rough=0.45, bump=0.15, bscale=40)
        hairm = mat('hair_'+nom, cheveux, rough=0.42, spec=0.4, bump=0.55, bscale=38, stretch=(3,3,0.6))
        white = mat('oeil_blanc', '#ffffff', rough=0.12)
        iris = mat('iris_'+nom, yeux, rough=0.08)
        pup = mat('pupille', '#0b0604', rough=0.05)
        glint = mat('reflet', '#ffffff', emit='#ffffff', emit_s=2.5)
        lip = mat('levres', '#8d2f2b', rough=0.35)
        dark = mat('bouche_int', '#4a0f12', rough=0.5)
        teeth = mat('dents', '#fdfaf2', rough=0.25)
        brow = mat('sourcil_'+nom, cheveux if cheveux.lower() not in ('#f4f4f4', '#e8e8e8') else '#d8d8d8', rough=0.6)

        # jambes et chaussures
        jambes = jambes or [[(-0.11,0,0.58),(-0.12,0.0,0.33),(-0.125,0.0,0.10)], [(0.11,0,0.58),(0.12,0.0,0.33),(0.125,0.0,0.10)]]
        if not robe:
            for J in jambes:
                tube(J, [0.095,0.078,0.066], pant, seg=16)
                a = V(*J[-1])
                s1 = sphere((a.x, a.y-0.05, a.z-0.035), 0.085, shoe, scale=(1,1.55,0.78))
                s2 = sphere((a.x, a.y+0.005, a.z+0.01), 0.08, shoe)
                fuse([s1,s2], shoe, voxel=0.01, smooth=2)
                torus((a.x, a.y, a.z+0.07), 0.066, 0.02, shoe)
            h = sphere((0,0,0.60), 0.19, pant, scale=(1,0.8,0.62))
            fuse([h] + [tube([J[0], V(*J[0]).lerp(V(*J[1]), 0.4)], [0.1,0.085], pant, seg=14) for J in jambes], pant, voxel=0.012)
            t1 = sphere((0,0,0.84), 0.215, shirt, scale=(1.02,0.78,0.92))
            t2 = sphere((0,0,0.71), 0.19, shirt, scale=(0.98,0.82,0.95))
            t3 = tube([(-0.17,0,0.91),(0,0,0.945),(0.17,0,0.91)], 0.075, shirt, seg=16)
            fuse([t1,t2,t3], shirt, voxel=0.012, smooth=5)
            torus((0,0,0.645), 0.178, 0.028, mat('ceinture', '#4a2a12', rough=0.4), scale=(1,0.8,1))
            box((0,-0.168,0.645), (0.07,0.02,0.055), mat('boucle', '#e8b23a', rough=0.25, metal=1), bevel=0.008)
            torus((0,0,1.0), 0.085, 0.022, shirt)
        else:
            cyl((0,0,0.52), 0.33, 0.17, 0.86, shirt, bevel=0.03)
            sphere((0,0,0.9), 0.2, shirt, scale=(1.1,0.85,0.8))
            torus((0,0,0.68), 0.247, 0.03, mat('cordon', '#e8b23a', rough=0.3, metal=0.8))
            torus((0,0,0.11), 0.322, 0.03, mat('cordon', '#e8b23a'))
            for sx in (-1,1):
                sphere((sx*0.14,-0.2,0.07), 0.085, shoe, scale=(1,1.6,0.75))
        cyl((0,0,1.01), 0.07, 0.065, 0.12, skb)

        # bras
        bras = bras or [[(-0.22,0,0.92),(-0.33,-0.01,0.74),(-0.34,-0.05,0.56)], [(0.22,0,0.92),(0.33,-0.01,0.74),(0.34,-0.05,0.56)]]
        mains = []
        for k, (s, e, h) in enumerate(bras):
            s, e, h = V(*s), V(*e), V(*h)
            if robe:
                tube([s, e, e.lerp(h, 0.85)], [0.085, 0.085, 0.1], shirt, seg=16)
                tube([e.lerp(h,0.8), h], [0.04, 0.036], skb)
            else:
                fuse([sphere(s, 0.088, shirt), tube([s, s.lerp(e,0.55), s.lerp(e,0.85)], [0.08, 0.068, 0.062], shirt, seg=16),
                      tube([V(s.x*0.45, 0, 0.9), s], [0.09, 0.084], shirt, seg=16)], shirt, voxel=0.01, smooth=4)
                tube([s.lerp(e,0.8), e, e.lerp(h,0.5), h], [0.05, 0.048, 0.043, 0.035], skb, seg=14)
            d = (h-e).normalized()
            palm = sphere(h + d*0.035, 0.058, skb, scale=(0.95,0.8,1.05))
            side = -1 if k == 0 else 1
            thumb = tube([h + d*0.02, h + d*0.05 + V(-side*0.055, -0.025, 0.012)], [0.028, 0.019], skb)
            fing = [tube([h + d*0.05 + V((i-1)*0.027, -0.012, 0), h + d*0.115 + V((i-1)*0.031, -0.026, 0)], [0.022, 0.017], skb) for i in range(3)]
            fuse([palm, thumb] + fing, skb, voxel=0.007, smooth=2)
            mains.append(h + d*0.06)

        # sac à dos
        if sac:
            sm = mat('sac_'+nom, sac, rough=0.75, bump=0.4, bscale=60)
            box((0,0.21,0.8), (0.32,0.17,0.36), sm, bevel=0.07, smooth=True)
            box((0,0.31,0.73), (0.22,0.06,0.17), sm, bevel=0.025, smooth=True)
            for sx in (-1,1):
                tube([(sx*0.13,0.14,0.97),(sx*0.15,-0.11,0.98),(sx*0.15,-0.19,0.86),(sx*0.165,-0.15,0.70)], 0.022, sm)

        # tête
        ouverts, fermes = [], []
        with collect() as T:
            C = V(0, 0, 1.27)
            sphere(C, 0.27, sk, scale=(1, 0.94, 0.98), seg=64, name='tete')
            def F(x, z, off=0.0):
                return V(x, head_surface(x, z) - off, C.z + z)
            for sx in (-1, 1):
                ex = sx*0.095
                sphere(F(ex, 0.0, -0.012), 0.062, white, scale=(1, 0.55, 1.18))
                with collect() as O:
                    ix, iz = ex + regard[0]*0.018, regard[1]*0.018 - 0.004
                    y = head_surface(ex, 0) - 0.02
                    sphere((ix, y, C.z+iz), 0.040, iris, scale=(1, 0.42, 1.08))
                    sphere((ix, y-0.011, C.z+iz), 0.024, pup, scale=(1, 0.42, 1.08))
                    sphere((ix+0.015, y-0.025, C.z+iz+0.018), 0.0105, glint)
                    sphere((ix-0.012, y-0.022, C.z+iz-0.014), 0.0045, glint)
                    arc = [math.radians(28 + 124*k/8) for k in range(9)]   # cil supérieur : un arc bien rond
                    tube([F(ex + 0.061*math.cos(t), 0.071*math.sin(t), 0.028) for t in arc],
                         [0.0018 + 0.0025*math.sin(math.pi*k/8) for k in range(9)], pup, seg=8)
                with collect() as K:
                    sphere(F(ex, 0.0, -0.004), 0.071, skb, scale=(1, 0.66, 1.2))
                    tube([F(ex-0.054, -0.004, 0.046), F(ex, -0.03, 0.052), F(ex+0.054, -0.004, 0.046)], 0.0085, pup, seg=8)
                ouverts += O; fermes += K
                tube([F(ex+sx*0.05, 0.128, 0.006), F(ex+sx*0.004, 0.158, 0.012), F(ex-sx*0.042, 0.150, 0.008)], [0.006,0.01,0.006], brow, seg=8)
                e = sphere((sx*0.265, 0.01, C.z-0.01), 0.058, skb, scale=(0.55, 0.8, 1.05))
                sphere((sx*0.287, -0.014, C.z-0.012), 0.026, skin_mat('peau_'+nom, sk_c, blush), scale=(0.4,0.8,1.1))
            sphere(F(0, -0.052, 0.004), 0.033, skb, scale=(1.05, 0.85, 0.85))
            if bouche == 'sourire':
                tube([F(-0.075,-0.112,0.002), F(-0.035,-0.14,0.006), F(0,-0.148,0.006), F(0.035,-0.14,0.006), F(0.075,-0.112,0.002)],
                     [0.004,0.009,0.01,0.009,0.004], lip, seg=8)
            else:
                verts, faces = [], []
                n = 16
                top = [F(-0.078 + 0.156*i/n, -0.108 - 0.008*math.sin(math.pi*i/n), 0.005) for i in range(n+1)]
                bot = [F(-0.078 + 0.156*i/n, -0.108 - 0.082*math.sin(math.pi*i/n)**0.8, 0.005) for i in range(n+1)]
                verts = top + bot
                faces = [(i, i+1, n+2+i, n+1+i) for i in range(n)]
                mesh('bouche', verts, faces, dark)
                tube([F(-0.062,-0.118,0.008), F(0,-0.128,0.01), F(0.062,-0.118,0.008)], [0.006,0.012,0.006], teeth, seg=8)
                sphere(F(0, -0.172, -0.001), 0.028, mat('langue', '#d9606a', rough=0.4), scale=(1.3,0.35,0.6))
                tube(top, 0.006, lip, seg=8); tube(bot, 0.007, lip, seg=8)
            if lunettes:
                lm = mat('lunettes', '#27313f', rough=0.25, metal=0.6)
                for sx in (-1,1):
                    torus(F(sx*0.095, 0.0, 0.052), 0.082, 0.008, lm, rot=(math.pi/2, 0, 0))
                tube([F(-0.015,0.02,0.055), F(0,0.032,0.05), F(0.015,0.02,0.055)], 0.007, lm)
            # cheveux
            if coupe:
                hat = chapeau is not None
                locks = []
                N = 260
                for i in range(N):
                    z = 1 - 2*(i+0.5)/N; r = math.sqrt(1-z*z); a = i*2.39996
                    d = V(r*math.cos(a), r*math.sin(a), z)
                    low = {'court': -0.15, 'long': -0.55, 'queue': -0.3, 'couettes': -0.3, 'afro': -0.15, 'chauve': -0.2}[coupe]
                    if d.z < low: continue
                    if d.y < -0.30 and d.z < 0.66: continue          # le visage reste dégagé
                    if d.y < -0.05 and d.z < 0.18: continue
                    if coupe == 'chauve' and d.z > 0.45: continue
                    rr = 0.066 if coupe != 'afro' else 0.11
                    dist = 0.262 if coupe != 'afro' else 0.30
                    if hat and d.z > 0.72: dist = 0.24
                    locks.append(sphere(C + d*dist + V(0, 0.012, 0.008), rr*R.uniform(0.85,1.1), hairm, seg=12))
                if coupe in ('long',):
                    for sx in (-1,1):
                        locks.append(tube([C+V(sx*0.23,0.03,0.05), C+V(sx*0.27,0.02,-0.18), C+V(sx*0.24,0.0,-0.38)], [0.1,0.09,0.045], hairm, seg=12))
                    locks.append(tube([C+V(0,0.17,0.08), C+V(0,0.21,-0.2), C+V(0,0.17,-0.4)], [0.17,0.15,0.07], hairm, seg=16))
                if coupe != 'chauve' and not hat:
                    for i, x in enumerate((-0.15,-0.07,0.01,0.09,0.16)):
                        locks.append(tube([C+V(x*0.5,-0.13,0.265), C+V(x,-0.235,0.205), C+V(x+0.055,-0.25,0.15)], [0.062,0.042,0.01], hairm, seg=10))
                if locks: fuse(locks, hairm, voxel=0.011, smooth=3)
                if coupe == 'queue':
                    tube([C+V(0,0.24,0.1), C+V(0,0.40,0.06), C+V(0.04,0.42,-0.16), C+V(0.1,0.34,-0.32)], [0.07,0.11,0.085,0.015], hairm, seg=16)
                    torus(C+V(0,0.27,0.095), 0.07, 0.022, mat('elast_'+nom, haut), rot=(math.pi/2,0,0))
                if coupe == 'couettes':
                    for sx in (-1,1):
                        tube([C+V(sx*0.24,0.06,0.09), C+V(sx*0.37,0.05,0.04), C+V(sx*0.40,0.02,-0.16), C+V(sx*0.34,-0.01,-0.3)], [0.055,0.095,0.075,0.012], hairm, seg=16)
                        torus(C+V(sx*0.275,0.055,0.08), 0.058, 0.022, mat('elast_'+nom, haut), rot=(0,math.pi/2,0))
            if barbe:
                bm_ = mat('barbe_'+nom, barbe, rough=0.55, bump=0.6, bscale=45, stretch=(3,3,0.7))
                locks = [tube([C+V(x,-0.20+abs(x)*0.4,-0.13), C+V(x*0.8,-0.27+abs(x)*0.3,-0.29), C+V(x*0.35,-0.23,-0.45 - 0.08*(1-abs(x)*4))],
                              [0.07,0.075,0.02], bm_, seg=12) for x in (-0.18,-0.12,-0.06,0,0.06,0.12,0.18)]
                locks += [tube([C+V(sx*0.02,-0.27,-0.075), C+V(sx*0.09,-0.27,-0.10), C+V(sx*0.16,-0.21,-0.075)], [0.035,0.032,0.008], bm_) for sx in (-1,1)]
                fuse(locks, bm_, voxel=0.01, smooth=3)
            hm = mat('chap_'+nom, chapeau_col, rough=0.7, bump=0.3, bscale=60, sheen=0.3)
            gold = mat('or_chap', '#f0bd3c', rough=0.28, metal=1)
            if chapeau == 'bandana':
                bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=0.292)
                for v in list(bm.verts):
                    lim = 0.105 + (-v.co.y)*0.14
                    if v.co.z < lim: bm.verts.remove(v)
                o = obj_from_bm('bandana', bm, hm); place(o, C+V(0,0.008,0), scale=(1,0.97,1.0))
                so = o.modifiers.new('so', 'SOLIDIFY'); so.thickness = 0.014
                dot = mat('pois', '#ffffff', rough=0.7)
                for i in range(60):
                    z = 1 - 2*(i+0.5)/60; r = math.sqrt(1-z*z); a = i*2.39996
                    d = V(r*math.cos(a), r*math.sin(a), z)
                    if d.z*0.292 < 0.14 + (-d.y*0.292)*0.14: continue
                    p = C + V(0,0.008,0) + V(d.x*0.306, d.y*0.306*0.97, d.z*0.306)
                    sphere(p, 0.016, dot, scale=(1,1,0.35), rot=d.to_track_quat('Z','Y').to_euler(), seg=10)
                knot = C+V(0.25,0.10,0.13)
                sphere(knot, 0.05, hm)
                for dz, dy in ((-0.16, 0.08), (-0.07, 0.17)):
                    tube([knot, knot+V(0.07,dy*0.5,dz*0.4), knot+V(0.07,dy,dz)], [0.035,0.03,0.008], hm)
            elif chapeau == 'explo':
                cyl(C+V(0,0.0,0.175), 0.40, 0.40, 0.028, hm, rot=(-0.12,0,0), bevel=0.012, seg=56)
                sphere(C+V(0,0.015,0.19), 0.255, hm, scale=(1,1,0.78))
                torus(C+V(0,0.012,0.215), 0.248, 0.027, mat('ruban_'+nom, '#7a3e1d', rough=0.5), rot=(-0.12,0,0))
                sphere(C+V(0.19,-0.17,0.215), 0.028, gold)
            elif chapeau == 'tricorne':
                sphere(C+V(0,0.02,0.2), 0.235, hm, scale=(1,1,0.75))
                n = 72; verts, faces = [], []
                for i in range(n):
                    a = 2*math.pi*i/n
                    lift = max(0, math.cos(3*(a - math.pi/2)))**0.6 if math.cos(3*(a - math.pi/2)) > 0 else 0
                    r_o = 0.45 - 0.11*lift
                    verts.append(C + V(math.cos(a)*0.235, math.sin(a)*0.235+0.02, 0.17))
                    verts.append(C + V(math.cos(a)*r_o, math.sin(a)*r_o+0.02, 0.17 + 0.17*(1-lift)**1.5*0.9 + 0.0))
                for i in range(n):
                    j = (i+1)%n
                    faces.append((2*i, 2*i+1, 2*j+1, 2*j))
                o = mesh('bord', verts, faces, hm)
                so = o.modifiers.new('so', 'SOLIDIFY'); so.thickness = 0.022
                tube([verts[2*i+1] for i in range(n)] + [verts[1]], 0.014, gold, smoothpath=False)
                sphere(C+V(0,-0.235,0.265), 0.045, mat('plaque', '#f4f1e6', rough=0.4), scale=(1,0.3,1))
            elif chapeau == 'sorcier':
                cyl(C+V(0,0.02,0.17), 0.43, 0.43, 0.025, hm, rot=(-0.1,0,0), bevel=0.01, seg=56)
                tube([C+V(0,0.02,0.18), C+V(0,0.03,0.42), C+V(0.02,0.08,0.62), C+V(0.14,0.13,0.76), C+V(0.29,0.13,0.73)],
                     [0.26,0.18,0.11,0.055,0.012], hm, seg=28)
                torus(C+V(0,0.02,0.2), 0.262, 0.028, gold, rot=(-0.1,0,0))
                for (x,z,s) in ((0.02,0.36,0.035),(-0.09,0.28,0.022),(0.11,0.27,0.018),(0.0,0.5,0.016)):
                    sphere(C+V(x,-0.215+ (z-0.28)*0.42,z), s, mat('etoile', '#ffe37a', emit='#ffd34d', emit_s=2.5), scale=(1,0.4,1))
            elif chapeau == 'feuilles':
                lm = mat('feuille_chap', '#3f8f3a', rough=0.55, color2='#77b83e', nscale=14)
                for i in range(17):
                    a = 2*math.pi*i/17
                    b = C + V(math.cos(a)*0.24, math.sin(a)*0.23+0.01, 0.16 + 0.03*math.sin(a*3))
                    t = b + V(math.cos(a)*0.09, math.sin(a)*0.09, 0.12 + R.uniform(-.03,.05))
                    w = V(-math.sin(a), math.cos(a), 0)*0.055
                    mid = (b+t)*0.5
                    mesh('f', [b, mid+w, t, mid-w], [(0,1,2,3)], lm)
                torus(C+V(0,0.01,0.165), 0.262, 0.022, mat('liane_chap', '#6b4a22', rough=0.7))
                sphere(C+V(0.05,-0.255,0.175), 0.03, mat('baie', '#e23b4e', rough=0.2))
        head = group(list(T), name='tete_grp')
        # inclinaison de la tête autour du cou
        pivot = V(0,0,1.02)
        for o in list(T):
            if o.parent is head: o.matrix_parent_inverse = Matrix.Translation(-pivot)
        head.location = pivot; head.rotation_euler = tete
    g = group(list(objs), loc, (0,0,rot), (scale,)*3, name=nom)
    bpy.context.view_layer.update()
    for o in fermes: o.hide_render = not clos
    for o in ouverts: o.hide_render = clos
    info = {'g': g, 'objs': list(objs) + [g], 'head': list(T), 'ouverts': ouverts, 'fermes': fermes, 'mains': [g.matrix_world @ p for p in mains]}
    return info

# les quatre explorateurs (un par lettre)
EXPLO = {
    'A': dict(nom='A', peau='clair', cheveux='#b4541c', coupe='couettes', haut='#ee5535', bas='#2f4f73', chapeau='bandana', chapeau_col='#d63a2a', yeux='#3f6b2f', sac='#c98a3a'),
    'B': dict(nom='B', peau='fonce', cheveux='#1b0f0a', coupe='court', haut='#14a3a6', bas='#6b4a2b', chapeau='explo', chapeau_col='#d9a860', yeux='#3a2010', sac='#2f7d52'),
    'C': dict(nom='C', peau='dore', cheveux='#241308', coupe='queue', haut='#f7b521', bas='#31475e', yeux='#4a2a12', sac='#b5452f'),
    'D': dict(nom='D', peau='clair', cheveux='#e2a63e', coupe='court', haut='#7457cf', bas='#394b3a', yeux='#2f6fb0', lunettes=True, sac='#d9653b'),
}

def explorateur(l, **kw):
    d = dict(EXPLO[l]); d.update(kw); return perso(**d)

def bras_(g=None, d=None):
    """bras : 'bas', 'haut' (joie), 'salut', 'montre' (tend le bras), 'tient' (devant soi), 'hanche', 'front'"""
    def un(sx, p):
        s = (sx*0.215, 0, 0.92)
        P = {'bas': [(sx*0.33,-0.01,0.73), (sx*0.34,-0.06,0.56)],
             'haut': [(sx*0.42,-0.03,1.05), (sx*0.47,-0.07,1.36)],
             'salut': [(sx*0.44,-0.04,0.93), (sx*0.46,-0.10,1.24)],
             'montre': [(sx*0.38,-0.14,0.90), (sx*0.56,-0.30,0.98)],
             'cote': [(sx*0.40,-0.02,0.88), (sx*0.62,-0.06,0.96)],
             'tient': [(sx*0.31,-0.11,0.74), (sx*0.14,-0.29,0.80)],
             'hanche': [(sx*0.43,0.03,0.76), (sx*0.22,-0.08,0.66)],
             'front': [(sx*0.42,-0.15,0.99), (sx*0.19,-0.25,1.37)]}[p]
        return [s] + P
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
