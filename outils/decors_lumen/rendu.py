# © 2026 Claude PETINIOT – Tous droits réservés
# Calcule une image du jeu. Usage : python rendu.py [--essai] nom ...   (accueil, p1-off, p1-on, … p5-on, rame-on, …)
import sys, os, json, time, math, random
import bpy
from ville import *
import ville, reperes, post
from PIL import Image

ICI = os.path.join(SRC, 'sortie')   # images calculées (non versionnées)
for d in ('tmp', 'img'): os.makedirs(os.path.join(ICI, d), exist_ok=True)
L, H = 2000, 1167

def regler(allumes, repere):
    """alimente les secteurs choisis et l'installation"""
    for sec, noeuds in SECTEURS.items():
        v = 1.0 if (repere if sec == 'P' else sec in allumes) else 0.0
        for n in noeuds: n.outputs[0].default_value = v

def ambiance(allumes, fond):
    k = len(allumes)/5
    a, b = srgb('#222a6c'), srgb('#3b3796')
    for n in BROUILLARD: n.outputs[0].default_value = tuple(a[i]*(1-k) + b[i]*k for i in range(4))
    fond.inputs['Strength'].default_value = 2.1 - 0.95*k

def eclairage(allumes):
    k = len(allumes)/5
    soleil('lune', '#8fa8ff', 2.4 - 1.7*k, (52, 0, 38))
    soleil('contre', '#8a5cff', 2.0 - 1.0*k, (112, 0, -150))
    soleil('face', '#5f80ee', 0.75 - 0.4*k, (72, 0, -12))
    for sec, x, y, col in ((1, -20, 50, '#27d8ff'), (2, 20, 50, '#ff4fc0'), (3, -24, 110, '#8a6dff'), (4, 24, 110, '#ffb45a'), (5, 0, 170, '#7fe8ff')):
        if sec in allumes: zone(x, y, 14, col, 2600 if sec < 5 else 9000, 10 if sec < 5 else 20)

def moteur(essai, transparent=True):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    c = sc.cycles
    c.samples = 24 if essai else 80; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.03 if essai else 0.012
    c.use_denoising = True
    c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 2
    c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4.0
    sc.render.resolution_x, sc.render.resolution_y = L, H
    sc.render.resolution_percentage = 50 if essai else 100
    sc.render.film_transparent = transparent
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'
    sc.render.threads_mode = 'AUTO'

def rendre(chemin):
    bpy.context.scene.render.filepath = chemin
    bpy.ops.render.render(write_still=True)

def etat(nom):
    if nom == 'accueil': return set(), 0, False
    n, e = int(nom[1]), nom.endswith('on')
    return set(range(1, n + (1 if e else 0))), n, e

def sprite(nom, essai):
    """élément mobile, seul sur fond transparent : rame-on, pales-off, drone-on, volant1, volant2, ronde"""
    import numpy as np
    base, _, e = nom.partition('-')
    sur = e != 'off'
    vide(); camera()
    if base == 'rame': reperes.rame()
    elif base == 'pales': reperes.pales()
    elif base == 'drone': reperes.drone()
    elif base in ('volant1', 'volant2', 'ronde'):
        col, sens = {'volant1': ('#d8315b', 1), 'volant2': ('#2b6fe0', -1), 'ronde': ('#3a4478', 1)}[base]
        reperes.volant(col, sens)
    allumes = {1, 2, 3, 4, 5} if sur else set()
    fond = monde(); moteur(essai)
    soleil('lune', '#8fa8ff', 1.8, (52, 0, 38)); soleil('contre', '#8a5cff', 2.0, (112, 0, -150)); soleil('face', '#7f9cff', 1.0, (72, 0, -12))
    zone(0, 27, 8, '#27e6ff' if sur else '#4a5cc8', 500 if sur else 250, 8, (80, 0, 0))
    zone(0, 34, 0, '#ff4fc0' if sur else '#2a2f7a', 300 if sur else 80, 12, (180, 0, 0))
    regler(allumes, sur)
    for n in BROUILLARD: n.outputs[0].default_value = srgb('#2a2f70')
    fond.inputs['Strength'].default_value = 1.4
    brut = os.path.join(ICI, 'tmp', nom + '.png'); rendre(brut)
    a = np.asarray(Image.open(brut).convert('RGBA'), np.float32)/255
    al = a[:, :, 3:4]; pre = a[:, :, :3]*al
    hl = post.halos(pre, 0.9)
    lueur = hl.max(axis=2, keepdims=True)
    alpha = 1 - (1 - al)*(1 - np.clip(lueur*1.1, 0, 1))
    coul = 1 - (1 - pre)*(1 - hl*0.85)
    coul = np.clip(coul/np.maximum(alpha, 1e-3), 0, 1)
    out = Image.fromarray((np.concatenate([coul, alpha], 2)*255).astype(np.uint8), 'RGBA')
    boite_ = Image.fromarray((np.where(alpha[:, :, 0] > 0.02, 255, 0)).astype(np.uint8)).getbbox()
    cr = out.crop(boite_)
    cr.save(os.path.join(ICI, 'img', nom + '.webp'), 'WEBP', quality=90, method=6)
    k = 1200/out.width
    pos = [round(boite_[0]*k, 2), round(boite_[1]*k, 2), round((boite_[2]-boite_[0])*k, 2), round((boite_[3]-boite_[1])*k, 2)]
    json.dump({'box': pos}, open(os.path.join(ICI, 'img', nom + '.json'), 'w'))

def releves(nom, rgba, img):
    """repères pour l'animation : points de ciel libre, feux de sommet réellement visibles"""
    import numpy as np
    a = np.asarray(rgba)[:, :, 3]; h, w = a.shape; k = w/1200
    r = random.Random(3); ciel = []
    while len(ciel) < 70:
        x, y = r.uniform(10, 1190), r.uniform(8, 330)
        px, py = int(x*k), int(y*k)
        if a[max(0, py-4):py+5, max(0, px-4):px+5].max() == 0: ciel.append((round(x), round(y)))
    rgb = np.asarray(img.convert('RGB'), np.int16)
    vis = []
    for x, y in ville.BALISES:
        px, py = int(x*k), int(y*k)
        if 3 < px < w-3 and 3 < py < h-3:
            z = rgb[py-2:py+3, px-2:px+3].reshape(-1, 3).mean(0)
            if z[0] > 120 and z[0] > z[2]*1.05: vis.append((x, y))
    return ciel, vis

def scene(nom, essai):
    allumes, n, sur = etat(nom)
    construire()
    infos = reperes.REPERES[n]() if n else {}
    fond = monde(); eclairage(allumes); moteur(essai)
    regler(allumes, sur); ambiance(allumes, fond)
    brut = os.path.join(ICI, 'tmp', nom + '.png')
    rendre(brut)
    rgba = Image.open(brut).convert('RGBA')
    img = post.composer(rgba, len(allumes)/5)
    ciel_libre, feux = releves(nom, rgba, img)
    if essai: img.save(os.path.join(ICI, 'tmp', nom + '-essai.jpg'), quality=92)
    else:
        img.save(os.path.join(ICI, 'img', nom + '.webp'), 'WEBP', quality=84, method=6)
    json.dump({'infos': infos, 'balises': feux, 'ciel': ciel_libre, 'enseignes': ville.ENSEIGNES}, open(os.path.join(ICI, 'img', nom + '.json'), 'w'))

if __name__ == '__main__':
    essai = '--essai' in sys.argv
    for nom in [a for a in sys.argv[1:] if not a.startswith('-')]:
        t = time.time()
        (scene if nom == 'accueil' or nom.startswith('p') and nom[1].isdigit() else sprite)(nom, essai)
        print('fini', nom, round(time.time() - t, 1), flush=True)
