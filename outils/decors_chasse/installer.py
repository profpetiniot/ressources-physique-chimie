# © 2026 Claude PETINIOT – Tous droits réservés
# Copie les images calculées dans le jeu et écrit js/decors.js à partir des manifestes
import json, shutil, glob, os
S = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(S, '..', '..', 'chasse-au-tresor')
os.makedirs(R + '/img', exist_ok=True)
noms = ['plage','jungle','volcan','grotte','crique','accueil','attente','victoire','fin','porte']
decors = {}
for n in noms:
    d = json.load(open(f'{S}/img/{n}.json'))
    for k in ('w','h'): d.pop(k, None)
    d.setdefault('persos', []); d.setdefault('fx', [])
    for f in d['fx']:
        f['x'], f['y'] = round(f['x'], 4), round(f['y'], 4)
    decors[n] = d
    for src in [d['fond'], d.get('avant')] + [p['src'] for p in d['persos']] + [p['cligne']['src'] for p in d['persos'] if p.get('cligne')]:
        if src: shutil.copy(f'{S}/img/{src}', f'{R}/img/{src}')
for k in range(8): shutil.copy(f'{S}/img/bateau{k}.webp', f'{R}/img/bateau{k}.webp')
open(R + '/js/decors.js', 'w').write('/* © 2026 Claude PETINIOT – Tous droits réservés\n   Liste des calques de chaque décor (images calculées dans Blender pour ce jeu). */\nexport const DECORS = '
    + json.dumps(decors, ensure_ascii=False, separators=(',', ':')) + ';\n')
total = sum(os.path.getsize(f) for f in glob.glob(R + '/img/*'))
print('images', len(glob.glob(R + '/img/*')), 'poids', round(total/1e6, 2), 'Mo')
for n, d in decors.items():
    l = [d['fond'], d.get('avant')] + [p['src'] for p in d['persos']] + [p['cligne']['src'] for p in d['persos'] if p.get('cligne')]
    print(n, len(d['persos']), 'persos,', round(sum(os.path.getsize(f'{R}/img/{f}') for f in l if f)/1e3), 'ko')
