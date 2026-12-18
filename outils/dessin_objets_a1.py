#!/usr/bin/env python3
# © 2026 Claude PETINIOT – Tous droits réservés
# Usage (depuis la racine) : python3 outils/dessin_objets_a1.py images/A1-objets-du-quotidien-6e.svg 11
# (le second argument est la graine du tirage : elle fixe la disposition des objets)
# Génère l'illustration « objets du quotidien » du chapitre A1 (6e) :
# 52 objets, 13 par famille de matériaux (plastiques, organiques, métalliques, céramiques/minérales),
# chacun fait majoritairement d'un matériau d'une seule famille, disposés pêle-mêle.
import random, math, sys

W, H = 1000, 1112
uid = [0]
def nid(p):
    uid[0] += 1
    return f"{p}{uid[0]}"

HL = lambda d, o=.35: f'<path d="{d}" fill="#fff" opacity="{o}"/>'

DEFS = """
<filter id="ombre" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="2" dy="4" stdDeviation="3" flood-color="#33414d" flood-opacity=".22"/></filter>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7f8892"/><stop offset=".3" stop-color="#f3f5f7"/><stop offset=".55" stop-color="#a9b1ba"/><stop offset=".8" stop-color="#e4e8ec"/><stop offset="1" stop-color="#78818b"/></linearGradient>
<linearGradient id="metalV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f5f7"/><stop offset=".45" stop-color="#a9b1ba"/><stop offset=".7" stop-color="#e4e8ec"/><stop offset="1" stop-color="#78818b"/></linearGradient>
<linearGradient id="acier" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9aa3ad"/><stop offset=".45" stop-color="#5d6670"/><stop offset="1" stop-color="#3c434a"/></linearGradient>
<linearGradient id="laiton" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a6a1f"/><stop offset=".35" stop-color="#f1d27a"/><stop offset=".65" stop-color="#b8902e"/><stop offset="1" stop-color="#7a5c18"/></linearGradient>
<linearGradient id="or" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0a8"/><stop offset=".5" stop-color="#d9a92e"/><stop offset="1" stop-color="#9c7414"/></linearGradient>
<linearGradient id="cuivre" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a4420"/><stop offset=".4" stop-color="#f0a56e"/><stop offset="1" stop-color="#9a4e24"/></linearGradient>
<linearGradient id="verre" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfe2ee" stop-opacity=".9"/><stop offset=".5" stop-color="#eef9fc" stop-opacity=".55"/><stop offset="1" stop-color="#a9d4e4" stop-opacity=".9"/></linearGradient>
<linearGradient id="verreVert" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1f5a2c"/><stop offset=".35" stop-color="#5fb36c"/><stop offset=".6" stop-color="#2f7a3d"/><stop offset="1" stop-color="#174722"/></linearGradient>
<linearGradient id="terre" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9c4325"/><stop offset=".4" stop-color="#e08a5a"/><stop offset="1" stop-color="#8f3c20"/></linearGradient>
<radialGradient id="porcelaine" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#eef2f5"/><stop offset="1" stop-color="#cfd8df"/></radialGradient>
<linearGradient id="porcelaineH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d3dbe2"/><stop offset=".4" stop-color="#ffffff"/><stop offset="1" stop-color="#c7d0d8"/></linearGradient>
<linearGradient id="bois" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e0aa6a"/><stop offset=".5" stop-color="#c58745"/><stop offset="1" stop-color="#9c6230"/></linearGradient>
<linearGradient id="cuir" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a6234"/><stop offset="1" stop-color="#5b3317"/></linearGradient>
<linearGradient id="carton" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9a868"/><stop offset="1" stop-color="#b98447"/></linearGradient>
<linearGradient id="papier" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e6e2d6"/><stop offset=".45" stop-color="#ffffff"/><stop offset="1" stop-color="#dcd7c9"/></linearGradient>
"""

# ------------------------------------------------------------------ PLASTIQUES
def bouteille_eau():
    return ('<path d="M-14,-30 Q-14,-36 -8,-40 L-8,-46 L8,-46 L8,-40 Q14,-36 14,-30 L16,-24 L14,-18 L16,-12 L16,38 Q16,46 8,46 L-8,46 Q-16,46 -16,38 L-16,-12 L-14,-18 L-16,-24 Z" fill="#cfeaf7" fill-opacity=".85" stroke="#6fb0d0" stroke-width="1.6"/>'
            '<rect x="-16" y="2" width="32" height="18" fill="#3f9fe0"/><rect x="-16" y="8" width="32" height="3" fill="#fff" opacity=".6"/>'
            '<path d="M-16,28 L16,28 M-16,35 L16,35" stroke="#8cc4de" stroke-width="1.4"/>'
            '<rect x="-9" y="-53" width="18" height="9" rx="2" fill="#1f6fd1"/><path d="M-7,-52 L-7,-45 M-3,-52 L-3,-45 M1,-52 L1,-45 M5,-52 L5,-45" stroke="#1557a8" stroke-width="1"/>'
            '<rect x="-12" y="-22" width="5" height="62" rx="2.5" fill="#fff" opacity=".7"/>')

def seau():
    return ('<path d="M-33,-24 Q0,-64 33,-24" stroke="#d9650a" stroke-width="4" fill="none"/>'
            '<path d="M-34,-22 L34,-22 L26,38 Q25,43 19,43 L-19,43 Q-25,43 -26,38 Z" fill="#ff8a1f"/>'
            '<rect x="-38" y="-29" width="76" height="9" rx="4" fill="#ec7410"/>'
            + HL("M-25,-16 L-19,36 L-12,36 L-17,-16 Z") + '<circle cx="-33" cy="-24" r="3.5" fill="#c55a08"/><circle cx="33" cy="-24" r="3.5" fill="#c55a08"/>')

def chaise_jardin():
    return ('<path d="M-30,-50 Q0,-58 30,-50 L27,-4 L-27,-4 Z" fill="#2f9e5b"/>'
            '<rect x="-18" y="-42" width="7" height="31" rx="3.5" fill="#1f7442"/><rect x="-3.5" y="-44" width="7" height="33" rx="3.5" fill="#1f7442"/><rect x="11" y="-42" width="7" height="31" rx="3.5" fill="#1f7442"/>'
            '<rect x="-44" y="-22" width="16" height="7" rx="3.5" fill="#27884d"/><rect x="28" y="-22" width="16" height="7" rx="3.5" fill="#27884d"/>'
            '<path d="M-41,-16 L-38,10 M41,-16 L38,10" stroke="#27884d" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M-36,-6 L36,-6 L40,8 L-40,8 Z" fill="#3cbb70"/>'
            '<path d="M-36,8 L-41,50 L-32,50 L-27,8 Z M36,8 L41,50 L32,50 L27,8 Z" fill="#27884d"/>' + HL("M-26,-48 Q-10,-53 4,-53 L4,-46 Q-10,-46 -25,-43 Z", .3))

def cintre():
    return ('<path d="M0,-22 L0,-32 Q0,-44 10,-44 Q19,-44 19,-35" stroke="#c22a6e" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
            '<path d="M0,-22 L-46,12 Q-49,17 -42,17 L42,17 Q49,17 46,12 Z" fill="none" stroke="#e84a8f" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-40,12 L40,12" stroke="#f58ab8" stroke-width="2"/>')

def brosse_dents():
    return ('<g transform="rotate(-32)"><path d="M-48,0 Q-48,-5 -43,-5 L18,-7 L46,-7 Q50,-7 50,-3 L50,3 Q50,7 46,7 L18,7 L-43,5 Q-48,5 -48,0 Z" fill="#2a7de1"/>'
            '<rect x="-36" y="-4" width="30" height="8" rx="4" fill="#34c3c9"/>'
            '<rect x="22" y="-22" width="24" height="15" rx="2" fill="#f6fbff" stroke="#9fd6e8"/>'
            '<path d="M26,-22 L26,-7 M30,-22 L30,-7 M34,-22 L34,-7 M38,-22 L38,-7 M42,-22 L42,-7" stroke="#7fc6de" stroke-width="1.2"/>'
            '<rect x="-44" y="-3" width="58" height="2" rx="1" fill="#fff" opacity=".5"/></g>')

def arrosoir():
    return ('<path d="M18,2 L46,-28 L52,-23 L22,14 Z" fill="#3f9442"/><ellipse cx="50" cy="-27" rx="5" ry="8" transform="rotate(40 50 -27)" fill="#2f7a33"/>'
            '<path d="M-26,-8 Q-50,-8 -48,14 Q-46,32 -28,32" stroke="#3f9442" stroke-width="7" fill="none"/>'
            '<path d="M-26,-12 L18,-12 L23,42 L-31,42 Z" fill="#4cae4f"/><path d="M-20,-12 Q-2,-44 14,-12" stroke="#3f9442" stroke-width="6" fill="none"/>'
            + HL("M-19,-6 L-14,-6 L-16,36 L-22,36 Z"))

def bassine():
    return ('<path d="M-46,-14 L-35,30 Q-34,37 -26,37 L26,37 Q34,37 35,30 L46,-14 Z" fill="#c92f2f"/>'
            '<ellipse cx="0" cy="-14" rx="47" ry="12" fill="#e23b3b"/><ellipse cx="0" cy="-13" rx="40" ry="8" fill="#9e2222"/>'
            + HL("M-36,-2 L-28,30 L-22,30 L-29,-2 Z", .25))

def boite_alimentaire():
    return ('<rect x="-40" y="-12" width="80" height="46" rx="9" fill="#eaf6fa" fill-opacity=".85" stroke="#9fc7d6" stroke-width="1.6"/>'
            '<rect x="-34" y="-4" width="20" height="30" rx="4" fill="#fff" opacity=".6"/>'
            '<rect x="-45" y="-26" width="90" height="16" rx="7" fill="#2b8fd6"/><rect x="-49" y="-22" width="8" height="8" rx="2" fill="#2380c2"/><rect x="41" y="-22" width="8" height="8" rx="2" fill="#2380c2"/>'
            '<rect x="-38" y="-23" width="76" height="3" rx="1.5" fill="#fff" opacity=".4"/>')

def canard():
    return ('<ellipse cx="6" cy="18" rx="38" ry="24" fill="#ffd21f"/><path d="M30,6 Q48,0 44,-12 Q38,4 26,4 Z" fill="#ffd21f"/>'
            '<circle cx="-14" cy="-16" r="19" fill="#ffd21f"/><path d="M-32,-14 L-49,-9 L-32,-4 Z" fill="#ff8a1f"/>'
            '<circle cx="-18" cy="-21" r="3.5" fill="#222"/><circle cx="-17" cy="-22" r="1.2" fill="#fff"/>'
            '<path d="M2,12 Q18,4 28,16 Q16,26 2,20 Z" fill="#f0bd0a"/>' + HL("M-22,-30 Q-14,-36 -6,-32 Q-14,-30 -20,-26 Z", .5))

def equerre():
    return ('<path d="M-44,40 L-44,-46 L44,40 Z" fill="#bfe3f5" fill-opacity=".65" stroke="#4f9cc4" stroke-width="2" stroke-linejoin="round"/>'
            '<path d="M-31,28 L-31,-12 L9,28 Z" fill="#fff" fill-opacity=".85" stroke="#4f9cc4" stroke-width="1.5"/>'
            + "".join(f'<path d="M{-40+i*6},40 L{-40+i*6},{34 if i%2 else 30}" stroke="#2b6f94" stroke-width="1"/>' for i in range(14))
            + "".join(f'<path d="M-44,{30-i*6} L{-38 if i%2 else -34},{30-i*6}" stroke="#2b6f94" stroke-width="1"/>' for i in range(12)))

def peigne():
    return ('<g transform="rotate(18)"><rect x="-47" y="-14" width="94" height="13" rx="5" fill="#2c2c34"/>'
            + "".join(f'<rect x="{-45+i*5}" y="-2" width="3" height="{24 if i<9 else 18}" rx="1.2" fill="#2c2c34"/>' for i in range(18))
            + '<rect x="-44" y="-12" width="88" height="2.5" rx="1" fill="#fff" opacity=".25"/></g>')

def jerrican():
    return ('<rect x="-30" y="-36" width="60" height="80" rx="9" fill="#f4f6f8" stroke="#c3ccd4" stroke-width="1.8"/>'
            '<rect x="-14" y="-30" width="22" height="11" rx="5.5" fill="#d3dae0"/><rect x="15" y="-47" width="13" height="12" rx="2" fill="#1f6fd1"/>'
            '<path d="M-22,-4 L22,-4 M-22,6 L22,6 M-22,16 L22,16" stroke="#dde3e8" stroke-width="2"/>'
            '<rect x="-25" y="-14" width="6" height="52" rx="3" fill="#fff"/><rect x="18" y="-14" width="6" height="52" rx="3" fill="#dde3e8"/>')

def ballon_plage():
    c = ["#e63b3b", "#ffffff", "#2a7de1", "#ffd21f", "#ffffff", "#3cbb70"]
    out = []
    for i in range(6):
        a1, a2 = math.radians(i*60-90), math.radians(i*60-30)
        out.append(f'<path d="M0,0 L{40*math.cos(a1):.1f},{40*math.sin(a1):.1f} A40,40 0 0 1 {40*math.cos(a2):.1f},{40*math.sin(a2):.1f} Z" fill="{c[i]}"/>')
    return "".join(out) + '<circle r="40" fill="none" stroke="#c9d1d8" stroke-width="1.5"/><circle r="7" fill="#f4f6f8" stroke="#c9d1d8"/>' + HL("M-26,-22 Q-16,-34 -2,-36 Q-14,-28 -20,-16 Z", .55)

# ------------------------------------------------------------------ ORGANIQUES
def livre():
    return ('<path d="M28,-40 L37,-35 L37,45 L28,42 Z" fill="#f3ecd8"/><path d="M30,-34 L35,-31 M30,-20 L35,-17 M30,-6 L35,-3 M30,8 L35,11 M30,22 L35,25 M30,36 L35,39" stroke="#d6cdb3" stroke-width="1"/>'
            '<path d="M-33,-44 L28,-40 L28,42 L-33,44 Z" fill="#b53a3a"/><path d="M-33,-44 L-24,-43.5 L-24,43.5 L-33,44 Z" fill="#8e2b2b"/>'
            '<rect x="-14" y="-28" width="34" height="6" rx="2" fill="#e8c46a"/><rect x="-10" y="-16" width="26" height="3" rx="1.5" fill="#e8c46a" opacity=".8"/>')

def carton():
    return ('<path d="M-38,-6 L2,8 L2,46 L-38,32 Z" fill="#c58f53"/><path d="M2,8 L42,-6 L42,32 L2,46 Z" fill="#a97640"/>'
            '<path d="M-38,-6 L2,-20 L42,-6 L2,8 Z" fill="#dcab6b"/><path d="M-20,-12 L22,2 L27,0 L-15,-14 Z" fill="#e9cf98"/>'
            '<path d="M-38,-6 L-46,-24 L-6,-38 L2,-20 Z" fill="#e3b678"/><path d="M42,-6 L50,-24 L10,-38 L2,-20 Z" fill="#cf9d5e"/>'
            '<path d="M-30,6 L-12,12 M-30,12 L-18,16" stroke="#8d5f2d" stroke-width="1.2"/>')

def chaussette():
    cid = nid("cl")
    d = "M-14,-46 L14,-46 L14,12 Q14,22 26,28 L40,36 Q49,43 42,48 L16,48 Q-4,48 -11,37 L-14,28 Z"
    return (f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="#d0453a"/>'
            f'<g clip-path="url(#{cid})"><rect x="-20" y="-30" width="80" height="8" fill="#f2c14e"/><rect x="-20" y="-10" width="80" height="8" fill="#2c6fb5"/><rect x="-20" y="10" width="80" height="8" fill="#f2c14e"/><rect x="-20" y="30" width="80" height="8" fill="#2c6fb5"/>'
            '<path d="M14,48 Q26,30 48,40 L48,52 L14,52 Z" fill="#8f2a22"/></g>'
            '<rect x="-15" y="-48" width="30" height="10" rx="2" fill="#e05a4e"/><path d="M-10,-48 L-10,-38 M-5,-48 L-5,-38 M0,-48 L0,-38 M5,-48 L5,-38 M10,-48 L10,-38" stroke="#b63a30" stroke-width="1.2"/>')

def bonnet():
    return ('<path d="M-38,18 Q-41,-36 0,-38 Q41,-36 38,18 Z" fill="#8a7a68"/>'
            + "".join(f'<path d="M{x},16 Q{x*0.7},-14 {x*0.25},-34" stroke="#6e604f" stroke-width="1.6" fill="none"/>' for x in (-30, -20, -10, 0, 10, 20, 30))
            + '<rect x="-41" y="12" width="82" height="24" rx="7" fill="#776857"/>'
            + "".join(f'<path d="M{-37+i*6},14 L{-37+i*6},34" stroke="#5f5244" stroke-width="2"/>' for i in range(13))
            + '<circle cx="0" cy="-42" r="13" fill="#5a4a3c"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#76665a"/>' for x, y in ((-5,-46),(4,-48),(6,-40),(-3,-38),(-8,-41),(1,-43))))

def ceinture():
    pts = []
    t = 0.0
    while t <= 4.3*math.pi:
        r = 4 + 2.3*t
        pts.append((r*math.cos(t), r*math.sin(t)))
        t += 0.12
    x0, y0 = pts[-1]
    pts.append((x0+30, y0+2)); pts.append((x0+42, y0+2))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    bx, by = pts[-1]
    return (f'<g transform="translate(-6,-4)"><path d="{d}" stroke="#5b3317" stroke-width="11" fill="none" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="#8b5a2b" stroke-width="8" fill="none" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="#c9945e" stroke-width=".9" stroke-dasharray="3 3" fill="none"/>'
            f'<rect x="{bx-2:.1f}" y="{by-9:.1f}" width="13" height="18" rx="3" fill="none" stroke="url(#laiton)" stroke-width="3.5"/>'
            f'<path d="M{bx+4:.1f},{by} L{bx+11:.1f},{by}" stroke="#b8902e" stroke-width="2"/></g>')

def chaussure():
    return ('<path d="M-47,16 Q-49,2 -31,-2 L-2,-8 Q6,-28 24,-30 L40,-30 Q47,-30 47,-22 L47,16 Z" fill="url(#cuir)"/>'
            '<path d="M-49,16 L49,16 L49,25 L-44,25 Q-51,23 -49,16 Z" fill="#3b2412"/>'
            '<path d="M-2,-8 Q6,-28 24,-30 L24,-18 Q10,-14 4,0 Z" fill="#6b3f1c"/>'
            '<path d="M6,-16 L16,-20 M5,-10 L15,-14 M4,-4 L14,-8" stroke="#e9dcc6" stroke-width="2" stroke-linecap="round"/>'
            '<path d="M-40,12 L44,12" stroke="#c9945e" stroke-width="1" stroke-dasharray="3 3"/>' + HL("M-38,0 Q-24,-6 -10,-8 Q-20,-2 -34,4 Z", .3))

def panier():
    cid = nid("cl")
    d = "M-41,-6 L41,-6 L33,40 L-33,40 Z"
    return ('<path d="M-30,-8 Q0,-62 30,-8" stroke="#a9773a" stroke-width="7" fill="none"/><path d="M-30,-8 Q0,-62 30,-8" stroke="#d7a868" stroke-width="2" stroke-dasharray="4 3" fill="none"/>'
            f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="#c8954f"/>'
            f'<g clip-path="url(#{cid})">' + "".join(f'<path d="M-50,{y} L50,{y}" stroke="#9a6a2e" stroke-width="2.4"/>' for y in range(-1, 42, 7))
            + "".join(f'<path d="M{x},-8 L{x*0.8},42" stroke="#e0b070" stroke-width="2"/>' for x in range(-36, 40, 9)) + '</g>'
            '<rect x="-44" y="-11" width="88" height="8" rx="4" fill="#b07f3e"/>')

def cuillere_bois():
    return ('<g transform="rotate(-38)"><rect x="-50" y="-4" width="64" height="8" rx="4" fill="url(#bois)"/>'
            '<ellipse cx="30" cy="0" rx="20" ry="13" fill="url(#bois)"/><ellipse cx="31" cy="0" rx="15" ry="9" fill="#b97a3c" opacity=".6"/>'
            '<path d="M-44,-1 L8,-1" stroke="#8a5226" stroke-width=".8" opacity=".6"/></g>')

def crayon():
    return ('<g transform="rotate(28)"><path d="M-46,-7 L30,-7 L30,7 L-46,7 Z" fill="#d9a66a"/>'
            '<path d="M-46,-2.5 L30,-2.5 M-46,2.5 L30,2.5" stroke="#b9803f" stroke-width="1"/>'
            '<path d="M30,-7 L46,0 L30,7 Z" fill="#ecca95"/><path d="M41,-2.2 L47,0 L41,2.2 Z" fill="#333"/>'
            '<path d="M-46,-7 L-46,7" stroke="#a06a30" stroke-width="2"/></g>')

def tshirt():
    return ('<path d="M-16,-40 Q0,-30 16,-40 L42,-27 L33,-8 L24,-12 L24,42 L-24,42 L-24,-12 L-33,-8 L-42,-27 Z" fill="#3a78c2"/>'
            '<path d="M-16,-40 Q0,-30 16,-40 Q0,-24 -16,-40 Z" fill="#2a5f9e"/>'
            '<path d="M-24,-12 L-24,40 M24,-12 L24,40" stroke="#2f68ab" stroke-width="1.5"/><path d="M-22,36 L22,36" stroke="#6b9fdc" stroke-width="1" stroke-dasharray="3 2"/>'
            + HL("M-20,-20 L-12,-20 L-12,34 L-20,34 Z", .18))

def journal():
    return ('<rect x="-32" y="-40" width="72" height="88" fill="#e4e1d8" transform="rotate(5)"/>'
            '<rect x="-38" y="-46" width="72" height="88" fill="#f4f2ec" stroke="#cfcabd"/>'
            '<rect x="-32" y="-40" width="60" height="11" fill="#3a3a3a"/><rect x="-32" y="-26" width="60" height="2" fill="#777"/>'
            '<rect x="-32" y="-20" width="28" height="20" fill="#b9c2ca"/>'
            + "".join(f'<rect x="0" y="{-20+i*5}" width="28" height="2" fill="#9a9a9a"/>' for i in range(5))
            + "".join(f'<rect x="{x}" y="{6+i*5}" width="18" height="2" fill="#9a9a9a"/>' for x in (-32, -11, 10) for i in range(6)))

def papier_toilette():
    return ('<path d="M-30,-26 L-30,30 A30,10 0 0 0 30,30 L30,-26 Z" fill="url(#papier)"/>'
            '<ellipse cx="0" cy="-26" rx="30" ry="10" fill="#fbfaf6" stroke="#ddd8ca"/><ellipse cx="0" cy="-26" rx="10" ry="3.6" fill="#c9a06a"/><ellipse cx="0" cy="-25.4" rx="7" ry="2.2" fill="#8a6a40"/>'
            '<path d="M30,-6 L36,-4 L36,46 L28,44 L28,30 A30,10 0 0 0 30,28 Z" fill="#f5f3ec" stroke="#ddd8ca"/><path d="M29,14 L36,16" stroke="#d6d0bf" stroke-dasharray="2 2"/>')

def planche():
    return ('<path d="M-40,-30 Q-40,-38 -32,-38 L26,-38 Q32,-38 34,-32 L48,-12 Q52,-6 48,0 L34,24 Q32,30 26,30 L-32,30 Q-40,30 -40,22 Z" fill="url(#bois)"/>'
            '<circle cx="40" cy="-6" r="4.5" fill="#fff"/>'
            + "".join(f'<path d="M-36,{y} Q-4,{y-4} 28,{y+2}" stroke="#8a5226" stroke-width="1" opacity=".45" fill="none"/>' for y in (-28, -18, -8, 2, 12, 22)))

def meuble():
    tiroirs = "".join(
        f'<rect x="-34" y="{-30+i*20}" width="68" height="16" rx="2" fill="url(#bois)" stroke="#7a4a20" stroke-width="1.2"/>'
        f'<rect x="-6" y="{-24+i*20}" width="12" height="4" rx="2" fill="#5b3317"/>'
        f'<path d="M-30,{-24+i*20} Q-6,{-27+i*20} 30,{-23+i*20}" stroke="#8a5226" stroke-width=".8" opacity=".5" fill="none"/>' for i in range(3))
    return ('<path d="M-42,-40 L42,-40 L46,-34 L-46,-34 Z" fill="#a9682f"/>'
            '<rect x="-40" y="-34" width="80" height="64" rx="2" fill="#9c5f2a"/>' + tiroirs +
            '<path d="M-36,30 L-38,46 L-30,46 L-28,30 Z M36,30 L38,46 L30,46 L28,30 Z" fill="#7a4a20"/>'
            '<rect x="-40" y="28" width="80" height="4" fill="#7a4a20"/>')

# ------------------------------------------------------------------ MÉTALLIQUES
def canette():
    return ('<path d="M-20,-36 L20,-36 L22,-30 L22,34 L18,40 L-18,40 L-22,34 L-22,-30 Z" fill="url(#metal)"/>'
            '<rect x="-22" y="-14" width="44" height="32" fill="#c8102e" opacity=".88"/><path d="M-22,-4 Q0,6 22,-4 L22,2 Q0,12 -22,2 Z" fill="#fff" opacity=".85"/>'
            '<ellipse cx="0" cy="-36" rx="20" ry="4" fill="#c7cdd3" stroke="#8d969f"/><rect x="-4" y="-39" width="9" height="4" rx="2" fill="#9aa3ad"/>'
            '<rect x="-15" y="-30" width="5" height="64" rx="2.5" fill="#fff" opacity=".45"/>')

def conserve():
    return ('<path d="M-28,-30 L28,-30 L28,32 A28,7 0 0 1 -28,32 Z" fill="url(#metal)"/>'
            + "".join(f'<path d="M-28,{y} A28,7 0 0 0 28,{y}" stroke="#8a939c" stroke-width="1.4" fill="none"/>' for y in (-18, -8, 2, 12, 22))
            + '<ellipse cx="0" cy="-30" rx="28" ry="7" fill="#dfe3e7" stroke="#8a939c" stroke-width="1.4"/><ellipse cx="0" cy="-30" rx="21" ry="4.6" fill="none" stroke="#b5bcc3"/>')

def fourchette():
    return ('<g transform="rotate(22)"><path d="M-4,48 Q-6,14 -3,-4 L3,-4 Q6,14 4,48 Q0,51 -4,48 Z" fill="url(#metal)"/>'
            '<path d="M-11,-6 Q-12,-16 -11,-22 L-11,-48 L-7.5,-48 L-7.5,-22 L-3.5,-22 L-3.5,-48 L0,-48 L0,-22 L3.5,-22 L3.5,-48 L7,-48 L7,-22 L7.5,-22 L7.5,-48 L11,-48 L11,-22 Q12,-16 11,-6 Q0,2 -11,-6 Z" fill="url(#metal)" stroke="#8a939c" stroke-width=".6"/></g>')

def cuillere_metal():
    return ('<g transform="rotate(-24)"><ellipse cx="0" cy="-30" rx="12" ry="18" fill="url(#metal)" stroke="#8a939c" stroke-width=".8"/>'
            '<ellipse cx="-2" cy="-32" rx="6" ry="10" fill="#fff" opacity=".45"/>'
            '<path d="M-2.5,-12 L2.5,-12 Q5,20 6,44 Q0,50 -6,44 Q-5,20 -2.5,-12 Z" fill="url(#metal)" stroke="#8a939c" stroke-width=".6"/></g>')

def cle():
    return ('<g transform="rotate(-30)"><circle cx="-32" cy="0" r="14" fill="none" stroke="url(#laiton)" stroke-width="7"/>'
            '<rect x="-20" y="-4" width="64" height="8" rx="3" fill="url(#laiton)"/>'
            '<path d="M30,4 L30,18 L36,18 L36,12 L40,12 L40,18 L44,18 L44,4 Z" fill="url(#laiton)"/>'
            '<rect x="-14" y="-6" width="5" height="12" rx="1.5" fill="#b8902e"/></g>')

def cadenas():
    return ('<path d="M-17,-6 L-17,-24 Q-17,-44 0,-44 Q17,-44 17,-24 L17,-6" stroke="url(#metal)" stroke-width="8" fill="none"/>'
            '<rect x="-27" y="-8" width="54" height="48" rx="7" fill="url(#laiton)"/>'
            '<circle cx="0" cy="12" r="6" fill="#4a3810"/><path d="M-2.5,14 L-4,26 L4,26 L2.5,14 Z" fill="#4a3810"/>'
            '<rect x="-22" y="-4" width="5" height="40" rx="2.5" fill="#fff" opacity=".35"/>')

def fer_cheval():
    return ('<path d="M-26,40 L-30,0 Q-32,-38 0,-40 Q32,-38 30,0 L26,40" stroke="url(#acier)" stroke-width="15" fill="none" stroke-linecap="square"/>'
            + "".join(f'<rect x="{x-2}" y="{y-3}" width="4" height="6" rx="1" fill="#2a2f34"/>' for x, y in ((-29,26),(-31,6),(-27,-16),(-14,-31),(29,26),(31,6),(27,-16),(14,-31)))
            + '<path d="M-30,0 Q-32,-34 -4,-38" stroke="#fff" stroke-width="2" opacity=".35" fill="none"/>')

def ecrou():
    pts = " ".join(f"{38*math.cos(math.radians(a)):.1f},{38*math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))
    return (f'<polygon points="{pts}" fill="url(#acier)" stroke="#2f353b" stroke-width="1.5"/>'
            '<circle r="27" fill="none" stroke="#7b848d" stroke-width="2"/><circle r="17" fill="#2a2f34"/>'
            '<circle r="17" fill="none" stroke="#5d6670" stroke-width="2" stroke-dasharray="3 3"/>' + HL("M-34,-8 L-19,-33 L-12,-31 L-27,-6 Z", .25))

def vis():
    return ('<g transform="rotate(35)"><ellipse cx="0" cy="-38" rx="17" ry="7" fill="url(#metal)" stroke="#7b848d"/><rect x="-17" y="-38" width="34" height="6" fill="url(#metal)"/>'
            '<path d="M-10,-40 L10,-36" stroke="#4d555c" stroke-width="3"/>'
            '<path d="M-6,-32 L6,-32 L6,34 L0,46 L-6,34 Z" fill="url(#metal)"/>'
            + "".join(f'<path d="M-7,{y} L7,{y-5}" stroke="#6f7881" stroke-width="1.6"/>' for y in range(-26, 36, 6)) + '</g>')

def cle_plate():
    m = nid("mk")
    return (f'<mask id="{m}"><rect x="-60" y="-30" width="120" height="60" fill="#fff"/>'
            '<rect x="-60" y="-5.5" width="14" height="11" fill="#000"/><rect x="47" y="-6.5" width="14" height="13" fill="#000"/>'
            '<polygon points="-40,-5 -34,-8 -28,-5 -28,5 -34,8 -40,5" fill="#000"/><polygon points="34,-6 41,-9 48,-6 48,6 41,9 34,6" fill="#000"/></mask>'
            f'<g transform="rotate(-28)"><g mask="url(#{m})"><rect x="-30" y="-5" width="60" height="10" rx="4" fill="url(#metal)"/>'
            '<circle cx="-36" cy="0" r="13" fill="url(#metal)" stroke="#8a939c"/><circle cx="40" cy="0" r="15" fill="url(#metal)" stroke="#8a939c"/></g>'
            '<rect x="-22" y="-1.5" width="44" height="3" rx="1.5" fill="#fff" opacity=".55"/></g>')

def ressort():
    out = ['<path d="M-17,-40 Q-30,-48 -24,-54" stroke="#8a939c" stroke-width="3.5" fill="none" stroke-linecap="round"/>']
    for i in range(9):
        y = -36 + i*9
        out.append(f'<ellipse cx="0" cy="{y}" rx="19" ry="5.5" transform="rotate(-9 0 {y})" fill="none" stroke="#6f7881" stroke-width="4.2"/>')
        out.append(f'<path d="M-18,{y+2} Q0,{y+9} 18,{y-2}" transform="rotate(-9 0 {y})" stroke="#eef1f4" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    out.append('<path d="M17,40 Q30,48 24,54" stroke="#8a939c" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    return "".join(out)

def pieces():
    return ('<circle cx="14" cy="10" r="27" fill="url(#metal)" stroke="#7b848d" stroke-width="1.5"/><circle cx="14" cy="10" r="21" fill="none" stroke="#9aa3ad" stroke-width="1.5"/>'
            '<circle cx="-10" cy="-8" r="30" fill="url(#or)" stroke="#8a6614" stroke-width="1.5"/><circle cx="-10" cy="-8" r="23" fill="none" stroke="#b8902e" stroke-width="1.6"/>'
            '<text x="-10" y="3" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-weight="700" font-size="28" fill="#a87d1a">2</text>'
            + "".join(f'<circle cx="{-10+26*math.cos(math.radians(a)):.1f}" cy="{-8+26*math.sin(math.radians(a)):.1f}" r="1.3" fill="#a87d1a"/>' for a in range(0, 360, 30)))

def casserole():
    return ('<rect x="20" y="-12" width="32" height="8" rx="4" fill="url(#metalV)" transform="rotate(-8 20 -8)"/>'
            '<path d="M-36,-14 L24,-14 L24,26 Q24,34 16,34 L-28,34 Q-36,34 -36,26 Z" fill="url(#metal)"/>'
            '<ellipse cx="-6" cy="-14" rx="30" ry="6" fill="#d7dce1" stroke="#8a939c"/><ellipse cx="-6" cy="-14" rx="25" ry="4" fill="#9aa3ad"/>')

# ------------------------------------------------------------------ CÉRAMIQUES / MINÉRALES
def verre_pied():
    return ('<path d="M-20,-46 L20,-46 Q22,-14 2,-4 L2,30 L19,38 Q20,42 0,42 Q-20,42 -19,38 L-2,30 L-2,-4 Q-22,-14 -20,-46 Z" fill="url(#verre)" stroke="#7fb3c9" stroke-width="1.5"/>'
            '<path d="M-14,-40 Q-15,-18 -6,-10" stroke="#fff" stroke-width="3" fill="none" opacity=".9"/>')

def verre_eau():
    return ('<path d="M-24,-40 L24,-40 L19,40 Q18,44 13,44 L-13,44 Q-18,44 -19,40 Z" fill="url(#verre)" stroke="#7fb3c9" stroke-width="1.5"/>'
            '<path d="M-21.5,-6 L21.5,-6 L19,40 Q18,44 13,44 L-13,44 Q-18,44 -19,40 Z" fill="#8ccbe6" opacity=".55"/>'
            '<ellipse cx="0" cy="-6" rx="21.5" ry="3" fill="#b8e1f2"/><rect x="-16" y="-34" width="5" height="70" rx="2.5" fill="#fff" opacity=".75"/>')

def bouteille_verre():
    return ('<path d="M-6,-50 L6,-50 L6,-24 Q16,-16 16,-4 L16,42 Q16,48 10,48 L-10,48 Q-16,48 -16,42 L-16,-4 Q-16,-16 -6,-24 Z" fill="url(#verreVert)"/>'
            '<rect x="-7" y="-54" width="14" height="6" rx="2" fill="#2f7a3d"/><rect x="-11" y="-6" width="5" height="48" rx="2.5" fill="#fff" opacity=".35"/>')

def pot_fleurs():
    return ('<path d="M-30,-14 L30,-14 L22,40 Q21,44 16,44 L-16,44 Q-21,44 -22,40 Z" fill="url(#terre)"/>'
            '<rect x="-36" y="-28" width="72" height="16" rx="3" fill="#c8653a"/><path d="M-36,-14 L36,-14" stroke="#8f3c20" stroke-width="2"/>'
            + HL("M-22,-8 L-15,-8 L-12,38 L-17,38 Z", .2))

def tasse():
    return ('<ellipse cx="0" cy="34" rx="44" ry="10" fill="url(#porcelaine)" stroke="#b9c4cd"/><ellipse cx="0" cy="32" rx="26" ry="5" fill="#dfe6ec"/>'
            '<path d="M24,-14 Q44,-14 42,4 Q40,20 20,18" stroke="#e8edf1" stroke-width="7" fill="none"/><path d="M24,-14 Q44,-14 42,4 Q40,20 20,18" stroke="#b9c4cd" stroke-width="1" fill="none"/>'
            '<path d="M-28,-24 L28,-24 L24,20 Q22,30 12,30 L-12,30 Q-22,30 -24,20 Z" fill="url(#porcelaineH)" stroke="#b9c4cd"/>'
            '<ellipse cx="0" cy="-24" rx="28" ry="6" fill="#f4f7f9" stroke="#b9c4cd"/><ellipse cx="0" cy="-23" rx="23" ry="4" fill="#6b3e1f"/>'
            '<path d="M-27,-14 Q0,-8 27,-14" stroke="#2f5fa8" stroke-width="2.5" fill="none"/>')

def assiette():
    return ('<circle r="44" fill="url(#porcelaine)" stroke="#b9c4cd" stroke-width="1.5"/><circle r="40" fill="none" stroke="#2f5fa8" stroke-width="2.5"/>'
            '<circle r="27" fill="#f6f8fa" stroke="#d3dbe2" stroke-width="2"/>'
            + "".join(f'<circle cx="{34*math.cos(math.radians(a)):.1f}" cy="{34*math.sin(math.radians(a)):.1f}" r="2.2" fill="#2f5fa8"/>' for a in range(0, 360, 24)))

def brique():
    holes = "".join(f'<rect x="{-38+c*13}" y="{-2+r*12}" width="9" height="8" rx="1" fill="#7a2f17"/>' for r in range(3) for c in range(6))
    return ('<path d="M-42,-8 L38,-8 L38,38 L-42,38 Z" fill="#c8653a"/><path d="M38,-8 L50,-20 L50,26 L38,38 Z" fill="#9c4325"/>'
            '<path d="M-42,-8 L-30,-20 L50,-20 L38,-8 Z" fill="#dd8456"/>' + holes)

def theiere():
    return ('<path d="M24,-2 Q44,-8 48,-26 L52,-24 Q50,4 28,14 Z" fill="url(#porcelaineH)" stroke="#b9c4cd"/>'
            '<path d="M-26,-14 Q-48,-14 -46,6 Q-44,24 -26,22" stroke="#e8edf1" stroke-width="7" fill="none"/><path d="M-26,-14 Q-48,-14 -46,6 Q-44,24 -26,22" stroke="#b9c4cd" stroke-width="1" fill="none"/>'
            '<ellipse cx="0" cy="8" rx="32" ry="30" fill="url(#porcelaine)" stroke="#b9c4cd"/>'
            '<path d="M-30,0 Q0,12 30,0" stroke="#2f5fa8" stroke-width="3" fill="none"/><path d="M-26,22 Q0,32 26,22" stroke="#2f5fa8" stroke-width="1.5" fill="none"/>'
            '<ellipse cx="0" cy="-20" rx="18" ry="5" fill="#f4f7f9" stroke="#b9c4cd"/><path d="M-14,-21 Q0,-34 14,-21 Z" fill="url(#porcelaine)" stroke="#b9c4cd"/>'
            '<circle cx="0" cy="-32" r="4.5" fill="#f4f7f9" stroke="#b9c4cd"/><rect x="-14" y="36" width="28" height="4" rx="2" fill="#dfe6ec"/>')

def carreau():
    return ('<rect x="-40" y="-40" width="80" height="80" rx="3" fill="#f7f9fb" stroke="#b9c4cd" stroke-width="1.5"/>'
            '<path d="M0,-34 L34,0 L0,34 L-34,0 Z" fill="none" stroke="#2f5fa8" stroke-width="3"/><circle r="11" fill="#2f5fa8"/><circle r="5" fill="#f7f9fb"/>'
            + "".join(f'<path d="M{x},{y} q6,6 0,12 q-6,-6 0,-12" fill="#3f7fc8" transform="rotate({a} {x} {y+6})"/>' for x, y, a in ((-34,-40,0),(34,-40,0),(-34,28,0),(34,28,0)))
            + HL("M-36,-36 L-6,-36 L-36,-6 Z", .45))

def amphore():
    return ('<path d="M-10,-46 L10,-46 L10,-34 Q30,-20 26,8 Q22,34 6,46 L-6,46 Q-22,34 -26,8 Q-30,-20 -10,-34 Z" fill="url(#terre)"/>'
            '<path d="M-10,-34 Q-30,-38 -26,-16" stroke="#b5532d" stroke-width="5" fill="none"/><path d="M10,-34 Q30,-38 26,-16" stroke="#b5532d" stroke-width="5" fill="none"/>'
            '<rect x="-13" y="-50" width="26" height="6" rx="2" fill="#c8653a"/>'
            '<path d="M-25,-2 Q0,6 25,-2 L24,6 Q0,14 -24,6 Z" fill="#3a2a20" opacity=".75"/><path d="M-26,14 Q0,22 26,14" stroke="#3a2a20" stroke-width="2" fill="none" opacity=".7"/>')

def bol():
    return ('<path d="M-44,-10 Q-42,36 0,38 Q42,36 44,-10 Z" fill="url(#porcelaineH)" stroke="#b9c4cd"/>'
            '<ellipse cx="0" cy="-10" rx="44" ry="11" fill="#f6f8fa" stroke="#b9c4cd"/><ellipse cx="0" cy="-9" rx="38" ry="7.5" fill="#e3e9ee"/>'
            '<path d="M-40,8 Q0,22 40,8" stroke="#2f5fa8" stroke-width="3" fill="none"/><path d="M-36,16 Q0,30 36,16" stroke="#2f5fa8" stroke-width="1.2" fill="none"/>'
            '<rect x="-12" y="36" width="24" height="6" rx="2" fill="#dfe6ec" stroke="#b9c4cd"/>')

def bocal():
    return ('<path d="M-28,-26 Q-32,-20 -32,-10 L-32,38 Q-32,46 -24,46 L24,46 Q32,46 32,38 L32,-10 Q32,-20 28,-26 Z" fill="url(#verre)" stroke="#7fb3c9" stroke-width="1.5"/>'
            '<rect x="-24" y="-36" width="48" height="11" rx="4" fill="url(#verre)" stroke="#7fb3c9" stroke-width="1.5"/>'
            '<ellipse cx="0" cy="-38" rx="16" ry="4" fill="#d8eef6" stroke="#7fb3c9"/><rect x="-25" y="-14" width="6" height="54" rx="3" fill="#fff" opacity=".75"/>')

def carafe():
    return ('<path d="M-8,-46 L8,-46 L10,-26 Q30,-8 28,22 Q26,46 0,46 Q-26,46 -28,22 Q-30,-8 -10,-26 Z" fill="url(#verre)" stroke="#7fb3c9" stroke-width="1.5"/>'
            '<path d="M-27,10 Q0,16 27,10 Q26,46 0,46 Q-26,46 -27,10 Z" fill="#8ccbe6" opacity=".5"/>'
            '<path d="M-10,-48 Q0,-52 12,-48 L8,-44 L-8,-44 Z" fill="#d8eef6" stroke="#7fb3c9"/><path d="M-18,-6 Q-24,12 -18,32" stroke="#fff" stroke-width="3.5" fill="none" opacity=".85"/>')

FAMILLES = {
    "plastique": [bouteille_eau, seau, chaise_jardin, cintre, brosse_dents, arrosoir, bassine, boite_alimentaire, canard, equerre, peigne, jerrican, ballon_plage],
    "organique": [livre, carton, chaussette, bonnet, ceinture, chaussure, panier, cuillere_bois, crayon, tshirt, journal, papier_toilette, planche],
    "metal": [canette, conserve, fourchette, cuillere_metal, cle, cadenas, fer_cheval, ecrou, vis, cle_plate, ressort, pieces, casserole],
    "ceramique": [verre_pied, verre_eau, bouteille_verre, pot_fleurs, tasse, assiette, brique, theiere, carreau, amphore, bol, bocal, carafe],
}

# Retouches demandées (appliquées après le tirage : la place des autres objets ne bouge pas)
REMPLACEMENTS = {"carreau": ("organique", meuble)}           # le carreau de faïence devient un meuble en bois
REGLAGES = {"chaussure": (-8, 0, 0.92), "boite_alimentaire": (16, 4, 0.92), "carreau": (-8, 0, 1)}   # (décalage x, décalage y, facteur d'échelle)

def generer(graine=7):
    rnd = random.Random(graine)
    objets = [(fam, f) for fam, l in FAMILLES.items() for f in l]
    rnd.shuffle(objets)
    rangs = [7, 6, 7, 6, 7, 6, 7, 6]
    # positions
    pos = []
    for r, n in enumerate(rangs):
        for c in range(n):
            pos.append((r, c, n))
    # éviter deux objets de la même famille côte à côte (même rang) ou l'un au-dessus de l'autre
    def voisins(i):
        r, c, n = pos[i]
        v = []
        if c > 0: v.append(i - 1)
        # rang du dessus
        start_prev = sum(rangs[:r-1]) if r > 0 else None
        if r > 0:
            m = rangs[r-1]
            xs = (c + 0.5) / n
            for k in range(m):
                if abs((k + 0.5) / m - xs) < 0.6 / min(n, m): v.append(start_prev + k)
        return v
    for _ in range(4000):
        mauvais = [i for i in range(len(objets)) if any(objets[j][0] == objets[i][0] for j in voisins(i))]
        if not mauvais: break
        i = rnd.choice(mauvais); j = rnd.randrange(len(objets))
        objets[i], objets[j] = objets[j], objets[i]
    corps = []
    hrang = H / len(rangs)
    for i, (fam, f) in enumerate(objets):
        r, c, n = pos[i]
        lc = (W - 110) / n
        x = 55 + lc * (c + 0.5) + rnd.uniform(-16, 16)
        y = 58 + (H - 116) / len(rangs) * (r + 0.5) + rnd.uniform(-10, 10)
        s = rnd.uniform(1.22, 1.38)
        a = rnd.uniform(-20, 20)
        dx, dy, k = REGLAGES.get(f.__name__, (0, 0, 1))
        x += dx; y += dy; s *= k
        if f.__name__ in REMPLACEMENTS:
            fam, f = REMPLACEMENTS[f.__name__]
        corps.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.1f}) scale({s:.2f})" filter="url(#ombre)"><!-- {fam} : {f.__name__} -->{f()}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            'aria-label="Une cinquantaine d\'objets du quotidien en désordre, faits de matières plastiques, de matériaux organiques, de métaux et de céramiques ou matériaux minéraux">\n'
            '<metadata>© 2026 Claude PETINIOT – Tous droits réservés</metadata>\n'
            f'<defs>{DEFS}</defs>\n<rect width="{W}" height="{H}" fill="#ffffff"/>\n' + "\n".join(corps) + '\n</svg>\n'), objets

if __name__ == "__main__":
    svg, objets = generer(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
    open(sys.argv[1], "w", encoding="utf-8").write(svg)
    from collections import Counter
    print(len(objets), Counter(REMPLACEMENTS.get(o.__name__, (f,))[0] for f, o in objets))
