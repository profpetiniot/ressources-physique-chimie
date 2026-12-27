# © 2026 Claude PETINIOT – Tous droits réservés
# Rendu d'une scène en calques : fond, personnages (yeux ouverts / fermés), premier plan
import sys, os, json, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from PIL import Image, ImageFilter, ImageEnhance, ImageChops, ImageDraw
import numpy as np
import scenes3d

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = SRC
OUT, TMP = ROOT + '/img', ROOT + '/tmp'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)

def meshes():
    return [o for o in bpy.context.scene.objects if o.type in ('MESH', 'FONT', 'CURVE')]

def montrer(objs):
    ok = set(o.name for o in objs)
    for o in meshes():
        o.visible_camera = o.name in ok

def etalonne(im, sat=1.08, con=1.04):
    a = im.getchannel('A') if im.mode == 'RGBA' else None
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(sat)).enhance(con)
    if a: rgb.putalpha(a)
    return rgb

def halo(im, seuil=205, force=0.55):
    """éblouissement doux autour des zones très claires"""
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    lum = a.max(axis=2)
    masque = np.clip((lum - seuil) / (255 - seuil), 0, 1)[..., None]
    br = Image.fromarray((a*masque).astype(np.uint8))
    w = im.width
    g1 = br.filter(ImageFilter.GaussianBlur(w/160)); g2 = br.filter(ImageFilter.GaussianBlur(w/45))
    g = (np.asarray(g1).astype(np.float32)*0.6 + np.asarray(g2).astype(np.float32)*0.8) * force
    res = 255 - (255 - a)*(255 - np.clip(g, 0, 255))/255
    return Image.fromarray(res.astype(np.uint8))

def vignette(im, force=0.28):
    w, h = im.size
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((x/w-0.5)*1.9)**2 + ((y/h-0.52)*1.6)**2)
    k = 1 - force*np.clip((d-0.55)/0.75, 0, 1)**1.4
    a = np.asarray(im.convert('RGB')).astype(np.float32) * k[..., None]
    return Image.fromarray(a.astype(np.uint8))

def rayons(im, rays):
    """faisceaux de lumière (jungle, grotte) : (x haut, x bas, largeur, opacité, couleur)"""
    w, h = im.size
    lay = Image.new('RGB', (w, h), (0,0,0))
    for x0, x1, lw, op, col in rays:
        c = Image.new('L', (w, h), 0); d = ImageDraw.Draw(c)
        d.polygon([((x0-lw/2)*w, -20), ((x0+lw/2)*w, -20), ((x1+lw*1.4)*w, h*0.95), ((x1-lw*1.4)*w, h*0.95)], fill=int(255*op))
        c = c.filter(ImageFilter.GaussianBlur(w/110))
        g = np.linspace(1.0, 0.15, h)[:, None]
        c = Image.fromarray((np.asarray(c)*g).astype(np.uint8))
        lay = ImageChops.screen(lay, Image.composite(Image.new('RGB', (w,h), col), Image.new('RGB', (w,h), (0,0,0)), c))
    return ImageChops.screen(im.convert('RGB'), lay)

def rogne(path, border, W, H):
    """recadre sur la partie opaque ; renvoie (image, boîte en fractions de la scène)"""
    im = Image.open(path).convert('RGBA')
    x0, y0 = round(border[0]*W), H - round((1-border[1])*H)
    bb = im.getchannel('A').point(lambda v: 255 if v > 6 else 0).getbbox()
    if not bb: return None, None
    im = im.crop(bb)
    bx, by = x0 + bb[0], y0 + bb[1]
    return im, [round(bx/W, 5), round(by/H, 5), round(im.width/W, 5), round(im.height/H, 5)]

def produire(nom, essai=False, seuls_persos=False):
    t0 = time.time()
    reset(); CUR.clear()
    cfg = scenes3d.SCENES[nom]()
    W, H = cfg.get('taille', (1920, 960))
    ech = 64
    if essai: W, H, ech = W//2, H//2, 24
    render_setup(W, H, ech, exposure=cfg.get('expo', 0.0), look=cfg.get('look', 'AgX - Medium High Contrast'))
    post = lambda im: etalonne(im, cfg.get('sat', 1.1), cfg.get('con', 1.03))
    def fond_post(im):
        im = halo(im, cfg.get('seuil', 210), cfg.get('halo', 0.5))
        if cfg.get('rayons'): im = rayons(im, cfg['rayons'])
        return vignette(post(im), cfg.get('vignette', 0.26))
    persos = cfg.get('persos', [])
    fg = cfg.get('fg', [])
    if essai:
        render(TMP + f'/{nom}-essai.png')
        fond_post(Image.open(TMP + f'/{nom}-essai.png')).save(TMP + f'/{nom}-essai.jpg', quality=90)
        print('essai', nom, round(time.time()-t0, 1)); return
    tous_persos = [o for p in persos for o in p['objs']]
    exclus = set(o.name for o in tous_persos) | set(o.name for o in fg)
    man = {'w': W, 'h': H, 'persos': []}
    # 1) fond : sans les personnages ni le premier plan (leurs ombres restent)
    if not seuls_persos:
        montrer([o for o in meshes() if o.name not in exclus])
        render(TMP + f'/{nom}-fond.png')
        fond_post(Image.open(TMP + f'/{nom}-fond.png')).convert('RGB').save(OUT + f'/{nom}-fond.webp', quality=84, method=6)
    man['fond'] = f'{nom}-fond.webp'
    # 2) personnages
    for i, p in enumerate(persos):
        montrer(p['objs'])
        b = bbox_screen(p['objs'], 0.02)
        render(TMP + f'/{nom}-p{i}.png', transparent=True, border=b)
        im, box = rogne(TMP + f'/{nom}-p{i}.png', b, W, H)
        if im is None: continue
        post(im).save(OUT + f'/{nom}-p{i}.webp', quality=88, method=6)
        e = {'src': f'{nom}-p{i}.webp', 'box': box, 'type': p.get('type', 'enfant')}
        if p.get('fermes'):
            for o in p['fermes']: o.hide_render = False
            for o in p['ouverts']: o.hide_render = True
            yb = bbox_screen(p['fermes'], 0.006)
            render(TMP + f'/{nom}-p{i}b.png', transparent=True, border=yb)
            im2, box2 = rogne(TMP + f'/{nom}-p{i}b.png', yb, W, H)
            for o in p['fermes']: o.hide_render = True
            for o in p['ouverts']: o.hide_render = False
            if im2 is not None:
                post(im2).save(OUT + f'/{nom}-p{i}b.webp', quality=90, method=6)
                e['cligne'] = {'src': f'{nom}-p{i}b.webp', 'box': box2}
        man['persos'].append(e)
    # 3) premier plan
    if fg and seuls_persos: man['avant'] = f'{nom}-fg.webp'
    elif fg:
        montrer(fg)
        b = (0, 0, 1, 1)
        render(TMP + f'/{nom}-fg.png', transparent=True)
        im = Image.open(TMP + f'/{nom}-fg.png').convert('RGBA')
        post(im).save(OUT + f'/{nom}-fg.webp', quality=82, method=6)
        man['avant'] = f'{nom}-fg.webp'
    montrer(meshes())
    man['fx'] = []
    for f in cfg.get('fx', []):
        g = dict(f)
        x, y = screen(g.pop('p'))
        g['x'], g['y'] = x, y
        man['fx'].append(g)
    json.dump(man, open(OUT + f'/{nom}.json', 'w'))
    print('fini', nom, round(time.time()-t0, 1), flush=True)

if __name__ == '__main__':
    essai = '--essai' in sys.argv
    for n in sys.argv[1:]:
        if not n.startswith('--'): produire(n, essai, '--persos' in sys.argv)
