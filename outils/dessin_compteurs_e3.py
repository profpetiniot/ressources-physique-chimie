#!/usr/bin/env python3
# © 2026 Claude PETINIOT – Tous droits réservés
# Trois compteurs électriques (cours E3, 3e) : analogique à disque, numérique, communicant (type Linky).
# Usage (depuis la racine) : python3 outils/dessin_compteurs_e3.py images/E3-compteurs-3e.svg
import sys

W, H = 1500, 720
POL = "Liberation Sans, Arial, Helvetica, sans-serif"
MONO = "DejaVu Sans Mono, Liberation Mono, monospace"

def t(x, y, s, taille, poids=400, coul="#1f2d3a", ancre="middle", police=POL):
    return f'<text x="{x}" y="{y}" text-anchor="{ancre}" font-family="{police}" font-size="{taille}" font-weight="{poids}" fill="{coul}">{s}</text>'

DEFS = """
<linearGradient id="noir" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1b1e21"/><stop offset=".45" stop-color="#3a3f45"/><stop offset="1" stop-color="#16181b"/></linearGradient>
<linearGradient id="vitre" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".55"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".08"/><stop offset="1" stop-color="#ffffff" stop-opacity=".3"/></linearGradient>
<linearGradient id="creme" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#dcd8cc"/><stop offset=".4" stop-color="#f6f4ee"/><stop offset="1" stop-color="#d3cfc2"/></linearGradient>
<linearGradient id="bleu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1d4f8f"/><stop offset=".45" stop-color="#3a78c4"/><stop offset="1" stop-color="#17457e"/></linearGradient>
<linearGradient id="vert" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#97b028"/><stop offset=".4" stop-color="#c9dc4a"/><stop offset="1" stop-color="#8ea524"/></linearGradient>
<linearGradient id="vertFonce" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6f8a17"/><stop offset=".45" stop-color="#9bb52c"/><stop offset="1" stop-color="#66801a"/></linearGradient>
<linearGradient id="lcd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8e6cc"/><stop offset="1" stop-color="#b5c9a6"/></linearGradient>
<linearGradient id="lcdLinky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfd9c4"/><stop offset="1" stop-color="#a9b89c"/></linearGradient>
<linearGradient id="disque" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a929b"/><stop offset=".5" stop-color="#eef1f4"/><stop offset="1" stop-color="#8a929b"/></linearGradient>
<linearGradient id="vis" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2f4f6"/><stop offset="1" stop-color="#8a929b"/></linearGradient>
<filter id="ombre" x="-15%" y="-10%" width="130%" height="125%"><feDropShadow dx="4" dy="8" stdDeviation="8" flood-color="#2b3a4a" flood-opacity=".28"/></filter>
"""

def vis(x, y, r=7):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#vis)" stroke="#6f7780"/><path d="M{x-r*0.6},{y} L{x+r*0.6},{y}" stroke="#5d6670" stroke-width="1.6"/>'

def cables(cx, y, couleurs):
    n = len(couleurs); out = []
    for i, c in enumerate(couleurs):
        x = cx - (n - 1) * 22 / 2 + i * 22
        out.append(f'<path d="M{x},{y} L{x},{y+70}" stroke="{c}" stroke-width="11" stroke-linecap="round"/>'
                   f'<path d="M{x-2.5},{y} L{x-2.5},{y+70}" stroke="#fff" stroke-width="2" opacity=".25"/>')
    return "".join(out)

def analogique(cx):
    x0, x1 = cx - 140, cx + 140
    roues = "".join(
        f'<rect x="{cx-87+i*30}" y="150" width="26" height="40" rx="3" fill="{"#b3261e" if i == 5 else "#151719"}"/>'
        + t(cx - 74 + i * 30, 180, d, 26, 700, "#ffffff", police=MONO)
        for i, d in enumerate("045831"))
    return (cables(cx, 545, ["#3a2a1c", "#2a63b0", "#3a2a1c", "#2a63b0"]) +
            f'<g filter="url(#ombre)"><rect x="{x0}" y="70" width="280" height="490" rx="20" fill="url(#noir)"/>'
            f'<rect x="{x0+18}" y="92" width="244" height="300" rx="12" fill="#f3efe4"/>'
            + roues + t(cx + 93, 214, "kWh", 16, 700, "#151719", "end") +
            f'<path d="M{cx-92},198 L{cx+92},198" stroke="#9a937f" stroke-width="1.5"/>'
            + t(cx, 240, "230 V · 50 Hz · 10-30 A", 15, 400, "#3a3a32")
            + t(cx, 262, "Compteur monophasé", 14, 400, "#6a6658") +
            # fente du disque
            f'<rect x="{cx-90}" y="285" width="180" height="46" rx="6" fill="#26292d"/>'
            f'<ellipse cx="{cx}" cy="314" rx="82" ry="9" fill="url(#disque)"/>'
            f'<rect x="{cx-18}" y="305" width="14" height="10" fill="#d1271c"/>'
            + t(cx, 358, "↻  le disque tourne", 14, 400, "#6a6658") +
            f'<rect x="{x0+18}" y="92" width="244" height="300" rx="12" fill="url(#vitre)" stroke="#9aa3ad" stroke-width="2"/>'
            f'<path d="M{x0+40},110 L{x0+70},110 L{x0+40},200 Z" fill="#fff" opacity=".35"/>'
            f'<rect x="{x0+18}" y="410" width="244" height="132" rx="10" fill="#22262a" stroke="#0e1012" stroke-width="2"/>'
            + vis(cx - 90, 430) + vis(cx + 90, 430) + vis(cx, 520) +
            f'<path d="M{cx-60},470 L{cx+60},470" stroke="#3a3f45" stroke-width="3"/></g>')

def numerique(cx):
    x0 = cx - 135
    return (cables(cx, 545, ["#3a2a1c", "#2a63b0", "#3a2a1c", "#2a63b0"]) +
            f'<g filter="url(#ombre)"><rect x="{x0}" y="70" width="270" height="490" rx="18" fill="url(#creme)" stroke="#b8b3a4" stroke-width="2"/>'
            f'<rect x="{cx-105}" y="115" width="210" height="88" rx="8" fill="#3d4146"/>'
            f'<rect x="{cx-95}" y="125" width="190" height="68" rx="5" fill="url(#lcd)"/>'
            + t(cx - 14, 172, "045831", 34, 700, "#1d2b1a", police=MONO) + t(cx + 74, 170, "kWh", 14, 700, "#1d2b1a")
            + t(cx - 80, 140, "BASE", 10, 700, "#1d2b1a", "start") +
            f'<circle cx="{cx}" cy="250" r="22" fill="url(#bleu)" stroke="#123f66" stroke-width="2"/>'
            + t(cx, 257, "▼", 16, 700, "#ffffff") + t(cx, 290, "défilement", 13, 400, "#5a574d") +
            f'<circle cx="{cx+85}" cy="250" r="6" fill="#e0261b"/>' + t(cx + 85, 275, "voyant", 11, 400, "#5a574d") +
            f'<rect x="{cx-95}" y="310" width="190" height="52" rx="4" fill="#ebe8df" stroke="#c9c4b6"/>'
            + t(cx, 332, "Compteur électronique", 13, 700, "#3a3a32") + t(cx, 352, "230 V · 50 Hz", 12, 400, "#5a574d") +
            f'<rect x="{x0}" y="390" width="270" height="170" rx="18" fill="url(#bleu)" stroke="#123f66" stroke-width="2"/>'
            f'<rect x="{x0}" y="390" width="270" height="20" fill="#1d4f8f"/>'
            + vis(cx - 95, 430) + vis(cx + 95, 430) + vis(cx, 520) + '</g>')

def linky(cx):
    x0 = cx - 135
    fentes = "".join(f'<rect x="{cx-70+i*28}" y="470" width="16" height="44" rx="5" fill="#5f7815" opacity=".55"/>' for i in range(6))
    return (cables(cx, 545, ["#3a2a1c", "#2a63b0"]) +
            f'<g filter="url(#ombre)"><rect x="{x0}" y="70" width="270" height="490" rx="26" fill="url(#vert)" stroke="#7d951f" stroke-width="2"/>'
            f'<rect x="{x0+12}" y="80" width="246" height="12" rx="6" fill="#fff" opacity=".25"/>'
            f'<rect x="{cx-92}" y="118" width="184" height="74" rx="10" fill="#4a5a32"/>'
            f'<rect x="{cx-82}" y="127" width="164" height="56" rx="6" fill="url(#lcdLinky)"/>'
            + t(cx, 151, "INDEX TOTAL", 11, 700, "#2b3524") + t(cx - 6, 176, "045831", 24, 700, "#1f2a18", police=MONO)
            + t(cx + 66, 175, "kWh", 10, 700, "#1f2a18") +
            f'<rect x="{cx-58}" y="214" width="40" height="40" rx="9" fill="#8ea524" stroke="#66801a" stroke-width="2"/>'
            f'<rect x="{cx+18}" y="214" width="40" height="40" rx="9" fill="#8ea524" stroke="#66801a" stroke-width="2"/>'
            + t(cx - 38, 243, "−", 26, 700, "#2b3524") + t(cx + 38, 243, "+", 26, 700, "#2b3524") +
            f'<circle cx="{cx+92}" cy="234" r="5" fill="#ffffff" stroke="#66801a"/>'
            f'<rect x="{cx-100}" y="290" width="200" height="60" rx="8" fill="#b7cc3c" opacity=".7"/>'
            + t(cx, 315, "Compteur communicant", 13, 700, "#3a4a14") + t(cx, 336, "230 V · 50 Hz", 12, 400, "#3a4a14") +
            f'<path d="M{x0+16},380 Q{cx},368 {x0+254},380 L{x0+254},540 Q{x0+254},556 {x0+238},556 L{x0+32},556 Q{x0+16},556 {x0+16},540 Z" fill="url(#vertFonce)" stroke="#5f7815" stroke-width="2"/>'
            + fentes + vis(cx, 410, 6) + '</g>')

def legende(cx, ligne1, ligne2):
    return t(cx, 655, ligne1, 24, 700, "#1f2d3a") + t(cx, 685, ligne2, 19, 400, "#4a5a6b")

def generer():
    corps = [f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
             analogique(250), numerique(750), linky(1250),
             legende(250, "Compteur analogique", "électromécanique, à disque"),
             legende(750, "Compteur numérique", "électronique"),
             legende(1250, "Compteur communicant", "type Linky")]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            'aria-label="Trois compteurs électriques : analogique à disque, numérique électronique, communicant de type Linky">\n'
            '<metadata>© 2026 Claude PETINIOT – Tous droits réservés</metadata>\n'
            f'<defs>{DEFS}</defs>\n' + "\n".join(corps) + '\n</svg>\n')

if __name__ == "__main__":
    open(sys.argv[1], "w", encoding="utf-8").write(generer())
    print("ok")
