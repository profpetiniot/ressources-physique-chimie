#!/usr/bin/env python3
# © 2026 Claude PETINIOT – Tous droits réservés
# Illustration « Une cloche fait monter la température » (cours C2, 3e), avec thermomètres numériques.
# Usage (depuis la racine) : python3 outils/dessin_cloche_c2.py images/C2-experience-cloche-3e.svg
import sys

W, H = 1600, 1010
POL = "Liberation Sans, Arial, Helvetica, sans-serif"
# valeurs affichées (cours C2 : départ 23,0 °C ; +3,1 °C sous la cloche ; +1,5 °C à l'air libre)
T_CLOCHE, T_AIR = "26,1", "24,5"

def t(x, y, s, taille, poids=400, coul="#1f2d3a", ancre="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{ancre}" font-family="{POL}" font-size="{taille}" font-weight="{poids}" fill="{coul}">{s}</text>'

DEFS = """
<linearGradient id="fond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0f4f9"/><stop offset="1" stop-color="#e1e8f0"/></linearGradient>
<linearGradient id="abat" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6f7c89"/><stop offset=".35" stop-color="#dfe5eb"/><stop offset=".6" stop-color="#9aa6b2"/><stop offset="1" stop-color="#5d6976"/></linearGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe08a" stop-opacity=".75"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd76a" stop-opacity=".55"/><stop offset="1" stop-color="#ffe7a3" stop-opacity=".18"/></linearGradient>
<linearGradient id="coneIn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2b8" stop-opacity=".7"/><stop offset="1" stop-color="#fff2b8" stop-opacity=".15"/></linearGradient>
<linearGradient id="table" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f9fb"/><stop offset="1" stop-color="#dde4ea"/></linearGradient>
<linearGradient id="chant" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e7f90"/><stop offset="1" stop-color="#4b5866"/></linearGradient>
<linearGradient id="disque" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f46"/><stop offset="1" stop-color="#121519"/></linearGradient>
<linearGradient id="verre" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfdcef" stop-opacity=".55"/><stop offset=".5" stop-color="#e8f4fb" stop-opacity=".25"/><stop offset="1" stop-color="#b3d4ea" stop-opacity=".55"/></linearGradient>
<linearGradient id="boitier" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1f6fae"/><stop offset=".45" stop-color="#3b8fd0"/><stop offset="1" stop-color="#18598e"/></linearGradient>
<linearGradient id="ecran" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9e7cf"/><stop offset="1" stop-color="#b9cfac"/></linearGradient>
<linearGradient id="sonde" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d868f"/><stop offset=".45" stop-color="#f1f4f6"/><stop offset="1" stop-color="#6f7881"/></linearGradient>
<linearGradient id="bandeau" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1c5684"/><stop offset="1" stop-color="#2e88c4"/></linearGradient>
<filter id="ombre" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#2b3a4a" flood-opacity=".22"/></filter>
<marker id="pointe" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#f0a21e"/></marker>
"""

def lampe(cx):
    return (f'<path d="M{cx},0 L{cx},96" stroke="#5d6976" stroke-width="5"/>'
            f'<ellipse cx="{cx}" cy="180" rx="92" ry="34" fill="url(#halo)"/>'
            f'<path d="M{cx-63},170 Q{cx-63},94 {cx},92 Q{cx+63},94 {cx+63},170 Z" fill="url(#abat)" stroke="#4d5966" stroke-width="2"/>'
            f'<path d="M{cx-42},148 Q{cx-40},108 {cx-8},100" stroke="#fff" stroke-width="5" fill="none" opacity=".75"/>'
            f'<ellipse cx="{cx}" cy="170" rx="63" ry="11" fill="#4d5966"/>'
            f'<ellipse cx="{cx}" cy="177" rx="34" ry="12" fill="#ffd03a"/><ellipse cx="{cx}" cy="175" rx="22" ry="6" fill="#fff4b0"/>')

def faisceau(cx, gauche, droite, bas):
    return (f'<polygon points="{cx-38},178 {cx+38},178 {droite},{bas} {gauche},{bas+70}" fill="url(#cone)"/>'
            f'<polygon points="{cx-22},178 {cx+22},178 {cx+130},{bas+60} {cx-130},{bas+60}" fill="url(#coneIn)"/>')

def rayons(cx):
    return ("".join(f'<path d="M{cx+dx},235 L{cx+fx},652" stroke="#f0a21e" stroke-width="3" stroke-dasharray="7 7" fill="none" marker-end="url(#pointe)"/>'
                      for dx, fx in ((-52, -212), (-18, -72), (18, 68), (52, 208))))

def support(cx):
    return (f'<ellipse cx="{cx+18}" cy="718" rx="192" ry="38" fill="#9aa6b2" opacity=".45"/>'
            f'<ellipse cx="{cx}" cy="712" rx="190" ry="38" fill="#0e1114"/>'
            f'<ellipse cx="{cx}" cy="700" rx="190" ry="38" fill="url(#disque)"/>')

def thermometre(cx, valeur):
    # boîtier à écran + sonde métallique, la pointe au-dessus du support noir
    return (f'<g filter="url(#ombre)">'
            f'<rect x="{cx-5}" y="520" width="10" height="150" rx="4" fill="url(#sonde)"/>'
            f'<path d="M{cx-5},664 L{cx+5},664 L{cx},680 Z" fill="#5d6670"/>'
            f'<rect x="{cx-11}" y="512" width="22" height="16" rx="4" fill="#123f66"/>'
            f'<rect x="{cx-50}" y="410" width="100" height="108" rx="16" fill="url(#boitier)" stroke="#123f66" stroke-width="2"/>'
            f'<rect x="{cx-40}" y="422" width="80" height="44" rx="6" fill="url(#ecran)" stroke="#2c4a2a" stroke-width="1.5"/>'
            + t(cx - 9, 455, valeur, 26, 700, "#1d2b1a")
            + t(cx + 28, 455, "°C", 13, 700, "#1d2b1a")
            + f'<circle cx="{cx-18}" cy="492" r="8" fill="#e6edf3"/><circle cx="{cx+18}" cy="492" r="8" fill="#e6edf3"/>'
            + t(cx - 18, 496, "ON", 8, 700, "#123f66") + t(cx + 18, 496, "°C", 8, 700, "#123f66")
            + f'<rect x="{cx-44}" y="414" width="8" height="98" rx="4" fill="#fff" opacity=".18"/></g>')

def cloche(cx):
    return (f'<path d="M{cx-150},703 L{cx-148},560 Q{cx-140},372 {cx},352 Q{cx+140},372 {cx+148},560 L{cx+150},703" fill="url(#verre)" stroke="#7896ad" stroke-width="3"/>'
            f'<ellipse cx="{cx}" cy="704" rx="150" ry="22" fill="#b3d4ea" fill-opacity=".25" stroke="#7896ad" stroke-width="2.5"/>'
            f'<path d="M{cx-118},640 Q{cx-122},460 {cx-50},388" stroke="#fff" stroke-width="7" fill="none" opacity=".75" stroke-linecap="round"/>'
            f'<path d="M{cx+80},470 Q{cx+122},540 {cx+124},610" stroke="#fff" stroke-width="4" fill="none" opacity=".55" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="338" r="13" fill="#c6e1f2" stroke="#7896ad" stroke-width="2"/>')

def legende(x1, y1, x2, y2, texte, tx, ty, ancre="start"):
    return (f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#2c3a48" stroke-width="2"/><circle cx="{x2}" cy="{y2}" r="4.5" fill="#2c3a48"/>'
            + t(tx, ty, texte, 25, 400, "#1f2d3a", ancre))

def generer():
    G, D = 430, 1170
    corps = [
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="26" fill="url(#fond)"/>',
        t(800, 52, "Une cloche fait monter la température", 33, 700, "#1f3a5f"),
        t(800, 89, "Deux montages identiques, éclairés de la même façon", 21, 400, "#4a5a6b"),
        faisceau(G, 100, 720, 620), faisceau(D, 880, 1500, 620),
        lampe(G), lampe(D),
        '<polygon points="215,620 1385,620 1530,770 70,770" fill="url(#table)" stroke="#9aa7b3" stroke-width="2"/>',
        f'<rect x="70" y="770" width="1460" height="42" fill="url(#chant)"/>',
        t(G, 800, "Sous la cloche", 25, 700, "#ffffff"), t(D, 800, "À l'air libre", 25, 700, "#ffffff"),
        rayons(G), rayons(D),
        support(G), support(D),
        thermometre(G, T_CLOCHE), thermometre(D, T_AIR),
        cloche(G),
        legende(250, 140, 368, 140, "Lampe", 240, 148, "end"),
        legende(262, 560, 285, 560, "Cloche en verre", 252, 568, "end"),
        legende(600, 700, 690, 700, "Support noir", 700, 708),
        legende(1288, 452, 1222, 452, "Thermomètre", 1298, 448),
        t(1298, 478, "numérique", 25, 400, "#1f2d3a", "start"),
        '<rect x="190" y="850" width="1220" height="70" rx="35" fill="url(#bandeau)" filter="url(#ombre)"/>',
        '<circle cx="250" cy="885" r="22" fill="#ffffff"/><path d="M238,885 L260,885 M251,875 L261,885 L251,895" stroke="#1c5684" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        t(830, 896, "Il fait plus chaud sous la cloche qu'à l'air libre.", 30, 700, "#ffffff"),
        t(800, 975, "© 2026 Claude PETINIOT – Tous droits réservés", 19, 400, "#5a6a7b"),
    ]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            'aria-label="Expérience : deux supports noirs éclairés par une lampe, l\'un sous une cloche en verre ; '
            f'le thermomètre numérique affiche {T_CLOCHE} °C sous la cloche et {T_AIR} °C à l\'air libre">\n'
            '<metadata>© 2026 Claude PETINIOT – Tous droits réservés</metadata>\n'
            f'<defs>{DEFS}</defs>\n' + "\n".join(corps) + '\n</svg>\n')

if __name__ == "__main__":
    open(sys.argv[1], "w", encoding="utf-8").write(generer())
    print("ok")
