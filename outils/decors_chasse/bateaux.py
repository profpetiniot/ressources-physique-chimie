# © 2026 Claude PETINIOT – Tous droits réservés
# Les voiliers de la régate (un par couleur de voile)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from decor import bois
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__))
VOILES = ["#F2603F", "#FFC233", "#7B5CD6", "#2E8B57", "#E0489A", "#1F7ACF", "#F28C28", "#19A7A8"]
for k, col in enumerate(VOILES):
    reset(); CUR.clear()
    camera((1.2, -7, 1.9), (0, 0, 0.95), lens=100)
    sky('#5aa0e8', '#dff1ff', '#a0b8c0', 1.0)
    sun(3.2, '#fff0d0', 40, -40, 6)
    w = bois('coque_b', '#8a4c20', '#5a2e12'); tr = bois('lisse_b', '#d29a48', '#a06c2c')
    # coque
    n = 24
    for j in range(6):
        f = j/5
        for side in (-1, 1):
            tube([(-0.95 + 1.9*i/n, side*0.4*math.sin(math.pi*(0.1+0.88*i/n))**0.7*(0.3+0.7*math.sin(f*math.pi/2)), 0.05 + (0.38 + 0.2*(2*i/n-0.95)**2)*f) for i in range(n+1)],
                 0.055, tr if j == 5 else w, seg=8, smoothpath=False)
    box((0,0,0.32), (1.6, 0.55, 0.06), w, bevel=0.02)
    cyl((0,0,1.15), 0.035, 0.028, 1.7, tr)
    voile = mat('v%d' % k, col, rough=0.6, sheen=0.3, emit=col, emit_s=0.12)
    blanc = mat('vblanc', '#fff6e4', rough=0.7)
    def voilure(x0, z0, x1, z1, m, ventre):
        N = 16; verts, faces = [], []
        for b in range(N+1):
            v = b/N
            for a in range(N+1):
                u = a/N*(1-v)
                x = x0 + (x1-x0)*u
                z = z0 + (z1-z0)*v
                verts.append((x, -ventre*math.sin(math.pi*min(1, a/N))*math.sin(math.pi*(v*0.85+0.05)), z))
        for b in range(N):
            for a in range(N):
                q = b*(N+1)+a
                faces.append((q, q+1, q+N+2, q+N+1))
        mesh('voile', verts, faces, m)
    voilure(0.05, 0.55, 0.95, 1.95, voile, 0.3)
    voilure(-0.05, 0.65, -0.82, 1.7, blanc, 0.24)
    mesh('fanion', [(0,0,2.0), (0.34,0,1.92), (0,0,1.84)], [(0,1,2)], voile, smooth=False)
    render_setup(256, 256, 48, exposure=0.1)
    render(ROOT + f'/tmp/bateau{k}.png', transparent=True)
    im = Image.open(ROOT + f'/tmp/bateau{k}.png').convert('RGBA')
    im = im.crop(im.getchannel('A').getbbox()); c = max(im.size)
    carre = Image.new('RGBA', (c, c), (0,0,0,0)); carre.paste(im, ((c-im.width)//2, c-im.height))
    carre.resize((128, 128), Image.LANCZOS).save(ROOT + f'/img/bateau{k}.webp', quality=90, method=6)
    print('bateau', k)
