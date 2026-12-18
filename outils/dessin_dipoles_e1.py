#!/usr/bin/env python3
# © 2026 Claude PETINIOT – Tous droits réservés
# Dessine le tableau des dipôles du collège (cours E1, 4e) : dessin, nom, symbole normalisé.
# Usage (depuis la racine) : python3 outils/dessin_dipoles_e1.py images/E1-dipoles-4e.svg
import sys

W = 1200
POL = "Liberation Sans, Arial, Helvetica, sans-serif"

DEFS = """
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f6f8"/><stop offset=".45" stop-color="#a9b1ba"/><stop offset=".7" stop-color="#e4e8ec"/><stop offset="1" stop-color="#7d858e"/></linearGradient>
<linearGradient id="metalH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d858e"/><stop offset=".35" stop-color="#f4f6f8"/><stop offset=".6" stop-color="#a9b1ba"/><stop offset="1" stop-color="#6f7780"/></linearGradient>
<linearGradient id="cuivre" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2b27a"/><stop offset=".5" stop-color="#c46a2e"/><stop offset="1" stop-color="#8a4420"/></linearGradient>
<linearGradient id="noir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4f55"/><stop offset=".45" stop-color="#1e2226"/><stop offset="1" stop-color="#0d0f11"/></linearGradient>
<linearGradient id="noirH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0d0f11"/><stop offset=".4" stop-color="#4a4f55"/><stop offset="1" stop-color="#15181b"/></linearGradient>
<linearGradient id="verre" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d7eef7" stop-opacity=".9"/><stop offset=".45" stop-color="#ffffff" stop-opacity=".6"/><stop offset="1" stop-color="#bcdeec" stop-opacity=".9"/></linearGradient>
<radialGradient id="del" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ff9a8a"/><stop offset=".6" stop-color="#e5261b"/><stop offset="1" stop-color="#a3140c"/></radialGradient>
<linearGradient id="beige" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6dfa9"/><stop offset=".5" stop-color="#e2bf74"/><stop offset="1" stop-color="#b8924a"/></linearGradient>
<linearGradient id="rouge" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f05a4a"/><stop offset=".5" stop-color="#c8281c"/><stop offset="1" stop-color="#8e1a12"/></linearGradient>
<linearGradient id="bleu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f8fd8"/><stop offset=".5" stop-color="#2a63b0"/><stop offset="1" stop-color="#1a4280"/></linearGradient>
<filter id="ombre" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="1.5" dy="3" stdDeviation="2.5" flood-color="#2b3640" flood-opacity=".25"/></filter>
"""

def txt(x, y, t, taille=15, poids=700, couleur="#1a1a1a", ancre="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{ancre}" font-family="{POL}" font-size="{taille}" font-weight="{poids}" fill="{couleur}">{t}</text>'

# ------------------------------------------------------------------ dessins (centrés en 0,0)
def generateur():
    return ('<path d="M52,30 C80,30 70,62 96,62" stroke="#1e2226" stroke-width="5" fill="none"/>'
            '<rect x="-62" y="-44" width="116" height="84" rx="8" fill="url(#noir)"/>'
            '<rect x="-62" y="-44" width="116" height="14" rx="7" fill="#5a6068"/>'
            '<rect x="-50" y="-22" width="58" height="22" rx="3" fill="#cfd6dc"/>'
            + txt(-21, -6, "6 V – 12 V", 11, 700, "#1e2226") +
            '<circle cx="32" cy="-10" r="12" fill="url(#metalH)" stroke="#2a2f34"/><path d="M32,-10 L32,-20" stroke="#2a2f34" stroke-width="3"/>'
            + txt(32, -26, "6 · 12", 8, 700, "#e6eaee") +
            '<circle cx="-34" cy="22" r="8" fill="#d92b20" stroke="#7a130c" stroke-width="2"/><circle cx="-34" cy="22" r="3" fill="#5a0c07"/>'
            '<circle cx="-8" cy="22" r="8" fill="#22272c" stroke="#000" stroke-width="2"/><circle cx="-8" cy="22" r="3" fill="#000"/>'
            + txt(-34, 8, "+", 12, 700, "#fff") + txt(-8, 8, "–", 12, 700, "#fff") +
            '<circle cx="34" cy="22" r="4" fill="#3ddc6a"/>')

def pile_15():
    return ('<g transform="rotate(-90)">'
            '<rect x="-46" y="-17" width="88" height="34" rx="4" fill="url(#noir)"/>'
            '<rect x="10" y="-17" width="32" height="34" fill="url(#cuivre)"/>'
            '<rect x="42" y="-7" width="7" height="14" rx="2" fill="url(#metal)"/>'
            '<rect x="-50" y="-15" width="5" height="30" rx="2" fill="url(#metal)"/>'
            '</g>' + txt(0, 10, "1,5 V", 13, 700, "#f2f2f2") + '<path d="M-14,-30 L14,-30" stroke="#fff" stroke-width="0"/>'
            + txt(0, -30, "+", 12, 700, "#5a2a10"))

def pile_3():
    return ('<ellipse cx="0" cy="14" rx="44" ry="14" fill="#8a929b"/>'
            '<rect x="-44" y="-4" width="88" height="18" fill="url(#metalH)"/>'
            '<ellipse cx="0" cy="-4" rx="44" ry="14" fill="url(#metal)" stroke="#8a929b"/>'
            '<ellipse cx="0" cy="-4" rx="34" ry="10" fill="none" stroke="#c3c9cf"/>'
            + txt(0, 0, "3 V", 13, 700, "#3a4047") + txt(0, -16, "+", 11, 700, "#3a4047"))

def pile_45():
    return ('<rect x="-40" y="-36" width="80" height="78" rx="4" fill="url(#rouge)"/>'
            '<rect x="-40" y="-6" width="80" height="22" fill="#f1c232"/>'
            + txt(0, 11, "4,5 V", 15, 700, "#7a1a10") +
            '<rect x="-30" y="-46" width="14" height="12" fill="url(#metalH)"/><rect x="14" y="-60" width="10" height="26" fill="url(#metalH)"/>'
            + txt(-23, -49, "+", 12) + txt(19, -63, "–", 12) +
            '<rect x="-36" y="-32" width="6" height="70" rx="3" fill="#fff" opacity=".25"/>')

def pile_9():
    return ('<rect x="-28" y="-36" width="56" height="80" rx="4" fill="url(#bleu)"/>'
            '<rect x="-28" y="-6" width="56" height="20" fill="#e8edf2"/>' + txt(0, 9, "9 V", 15, 700, "#1a4280") +
            '<rect x="-26" y="-42" width="52" height="8" rx="2" fill="url(#metal)"/>'
            '<circle cx="-11" cy="-48" r="7" fill="url(#metal)" stroke="#6f7780"/><circle cx="-11" cy="-48" r="3" fill="#8a929b"/>'
            '<polygon points="7,-55 15,-55 19,-48 15,-41 7,-41 3,-48" fill="url(#metal)" stroke="#6f7780"/>'
            + txt(-11, -58, "+", 11) + txt(11, -58, "–", 11) +
            '<rect x="-24" y="-30" width="5" height="70" rx="2.5" fill="#fff" opacity=".25"/>')

def lampe():
    return ('<path d="M-12,18 L12,18 L12,48 Q12,54 0,54 Q-12,54 -12,48 Z" fill="url(#metalH)"/>'
            + "".join(f'<path d="M-12,{y} L12,{y+4}" stroke="#7d858e" stroke-width="2"/>' for y in (22, 30, 38, 46)) +
            '<circle cx="0" cy="56" r="4" fill="#3a4047"/>'
            '<path d="M-12,18 Q-14,8 -22,-2 Q-36,-20 -24,-40 Q-12,-56 0,-56 Q12,-56 24,-40 Q36,-20 22,-2 Q14,8 12,18 Z" fill="url(#verre)" stroke="#9cc6d6" stroke-width="1.5"/>'
            '<path d="M-5,16 L-6,-14 M5,16 L6,-14" stroke="#8a929b" stroke-width="1.6"/>'
            '<path d="M-6,-14 Q-4,-22 -2,-14 Q0,-22 2,-14 Q4,-22 6,-14" stroke="#e07a1f" stroke-width="2" fill="none"/>'
            '<path d="M-20,-34 Q-16,-46 -6,-50" stroke="#fff" stroke-width="3" fill="none" opacity=".9"/>')

def moteur():
    return ('<rect x="40" y="-3" width="34" height="6" rx="2" fill="url(#metal)"/>'
            '<rect x="30" y="-14" width="12" height="28" rx="3" fill="#2a2f34"/>'
            '<path d="M-44,-30 L32,-30 Q40,-30 40,-22 L40,22 Q40,30 32,30 L-44,30 Z" fill="url(#metal)" stroke="#7d858e"/>'
            '<path d="M-44,-30 L-44,30" stroke="#7d858e" stroke-width="2"/>'
            '<rect x="-60" y="-24" width="18" height="48" rx="4" fill="#f2f2ee" stroke="#b9bfb4"/>'
            '<rect x="-74" y="-16" width="16" height="5" fill="url(#cuivre)"/><rect x="-74" y="11" width="16" height="5" fill="url(#cuivre)"/>'
            '<circle cx="-30" cy="-14" r="3" fill="#7d858e"/><circle cx="-30" cy="14" r="3" fill="#7d858e"/>'
            '<rect x="-38" y="-24" width="60" height="6" rx="3" fill="#fff" opacity=".6"/>')

def resistor():
    return ('<path d="M-90,0 L-38,0 M38,0 L90,0" stroke="#9aa3ad" stroke-width="4" stroke-linecap="round"/><path d="M-90,-1 L-38,-1 M38,-1 L90,-1" stroke="#e4e8ec" stroke-width="1.2"/>'
            '<path d="M-38,-14 Q-38,-20 -30,-20 Q-22,-20 -18,-16 L18,-16 Q22,-20 30,-20 Q38,-20 38,-14 L38,14 Q38,20 30,20 Q22,20 18,16 L-18,16 Q-22,20 -30,20 Q-38,20 -38,14 Z" fill="url(#beige)"/>'
            '<rect x="-27" y="-19" width="7" height="38" fill="#7a4a24"/><rect x="-12" y="-16" width="6" height="32" fill="#d72a1e"/>'
            '<rect x="2" y="-16" width="6" height="32" fill="#ef7d1a"/><rect x="22" y="-19" width="6" height="38" fill="#d4a017"/>'
            '<rect x="-34" y="-12" width="68" height="4" rx="2" fill="#fff" opacity=".45"/>')

def del_():
    return ('<path d="M-7,10 L-7,58 M7,10 L7,48" stroke="#9aa3ad" stroke-width="3.5" stroke-linecap="round"/>'
            '<rect x="-15" y="2" width="30" height="8" rx="2" fill="#c8241a"/>'
            '<path d="M-13,4 L-13,-22 Q-13,-38 0,-38 Q13,-38 13,-22 L13,4 Z" fill="url(#del)"/>'
            '<path d="M-7,-24 Q-6,-32 0,-33" stroke="#fff" stroke-width="2.5" fill="none" opacity=".8"/>'
            + txt(-20, 62, "+", 12) + txt(20, 52, "–", 12))

def diode():
    return ('<g transform="rotate(-30)"><path d="M-72,0 L-30,0 M30,0 L72,0" stroke="#9aa3ad" stroke-width="4" stroke-linecap="round"/><path d="M-72,-1 L-30,-1 M30,-1 L72,-1" stroke="#e4e8ec" stroke-width="1.2"/>'
            '<rect x="-30" y="-14" width="60" height="28" rx="6" fill="url(#noir)"/>'
            '<rect x="14" y="-14" width="8" height="28" fill="#d9dde1"/>'
            '<rect x="-26" y="-10" width="36" height="4" rx="2" fill="#fff" opacity=".25"/></g>')

def interrupteur(ouvert):
    levier = ('<path d="M-22,-2 L22,-2" stroke="url(#metalH)" stroke-width="7" stroke-linecap="round"/><rect x="18" y="-9" width="26" height="12" rx="5" fill="#1e2226"/>'
              if not ouvert else
              '<path d="M-22,-2 L10,-36" stroke="url(#metalH)" stroke-width="7" stroke-linecap="round"/><rect x="2" y="-52" width="12" height="24" rx="5" fill="#1e2226" transform="rotate(43 8 -40)"/>')
    return ('<path d="M-70,14 L60,14 L72,34 L-58,34 Z" fill="#a9b1ba"/><rect x="-70" y="14" width="130" height="10" fill="#d8dde2"/>'
            '<circle cx="-40" cy="26" r="6" fill="#d92b20"/><circle cx="40" cy="26" r="6" fill="#22272c"/>'
            '<rect x="-30" y="-8" width="14" height="22" rx="2" fill="url(#metalH)"/><rect x="18" y="-8" width="14" height="22" rx="2" fill="url(#metalH)"/>'
            + levier)

# ------------------------------------------------------------------ symboles (centrés en 0,0, fils de -70 à 70)
F = 'stroke="#1a1a1a" stroke-width="2.4" fill="none"'
def s_generateur():
    return f'<path d="M-70,0 L-18,0 M18,0 L70,0" {F}/><circle r="18" {F}/>' + txt(0, 6, "G", 17, 400) + txt(-28, -10, "+", 18, 400) + txt(28, -10, "–", 18, 400)
def s_pile():
    return (f'<path d="M-70,0 L-6,0 M6,0 L70,0" {F}/><path d="M-6,-20 L-6,20" stroke="#1a1a1a" stroke-width="2.4"/>'
            '<path d="M6,-10 L6,10" stroke="#1a1a1a" stroke-width="6"/>' + txt(-18, -8, "+", 18, 400) + txt(18, -8, "–", 18, 400))
def s_lampe():
    return f'<path d="M-70,0 L-18,0 M18,0 L70,0" {F}/><circle r="18" {F}/><path d="M-12.7,-12.7 L12.7,12.7 M-12.7,12.7 L12.7,-12.7" {F}/>'
def s_moteur():
    return f'<path d="M-70,0 L-18,0 M18,0 L70,0" {F}/><circle r="18" {F}/>' + txt(0, 6, "M", 17, 400)
def s_resistor():
    return f'<path d="M-70,0 L-26,0 M26,0 L70,0" {F}/><rect x="-26" y="-10" width="52" height="20" {F}/>'
def s_diode():
    return f'<path d="M-70,0 L-14,0 M14,0 L70,0" {F}/><path d="M-14,-14 L-14,14 L14,0 Z" {F}/><path d="M14,-14 L14,14" {F}/>'
def s_del():
    fl = 'stroke="#1a1a1a" stroke-width="2" fill="none"'
    return (s_diode() + f'<path d="M-4,-17 L6,-29 M6,-17 L16,-29" {fl}/>'
            '<path d="M6,-29 L0,-28 M6,-29 L5,-23 M16,-29 L10,-28 M16,-29 L15,-23" stroke="#1a1a1a" stroke-width="2"/>')
def s_inter(ouvert):
    if ouvert:
        return f'<path d="M-70,6 L-24,6 M24,6 L70,6 M-24,6 L18,-18" {F}/><circle cx="-24" cy="6" r="3" fill="#1a1a1a"/><circle cx="24" cy="6" r="3" fill="#1a1a1a"/>' + txt(-8, -12, "K", 15, 400)
    return f'<path d="M-70,6 L-24,6 M24,6 L70,6 M-24,6 L24,2" {F}/><circle cx="-24" cy="6" r="3" fill="#1a1a1a"/><circle cx="24" cy="6" r="3" fill="#1a1a1a"/>' + txt(0, -14, "K", 15, 400)

# ------------------------------------------------------------------ tableau
GENERATEURS = [("Générateur 6 V – 12 V", generateur, s_generateur), ("Pile 1,5 V", pile_15, s_pile),
               ("Pile 3 V", pile_3, s_pile), ("Pile 4,5 V", pile_45, s_pile), ("Pile 9 V", pile_9, s_pile)]
RECEPTEURS = [("Lampe", lampe, s_lampe), ("Moteur", moteur, s_moteur), ("Résistor", resistor, s_resistor),
              ("DEL", del_, s_del), ("Diode", diode, s_diode)]
AUTRES = [("Interrupteur fermé", lambda: interrupteur(False), lambda: s_inter(False)),
          ("Interrupteur ouvert", lambda: interrupteur(True), lambda: s_inter(True))]

M = 10; CW = (W - 2 * M) / 5
BANDE, IMG, NOM, SYM = 34, 150, 34, 70
HT = BANDE + IMG + NOM + SYM
TRAIT = 'stroke="#1a1a1a" stroke-width="2"'

def tableau(y0, titre, couleur, liste):
    n = len(liste); larg = n * CW
    o = [f'<rect x="{M}" y="{y0}" width="{larg}" height="{BANDE}" fill="{couleur}"/>',
         txt(M + larg / 2, y0 + 23, titre, 17, 700, "#ffffff")]
    for i, (nom, dessin, symbole) in enumerate(liste):
        x = M + i * CW; cx = x + CW / 2
        o.append(f'<g transform="translate({cx:.1f},{y0 + BANDE + IMG / 2 + 4})" filter="url(#ombre)">{dessin()}</g>')
        o.append(f'<rect x="{x + 1:.1f}" y="{y0 + BANDE + IMG}" width="{CW - 2:.1f}" height="{NOM}" fill="#f1f4f7"/>')
        o.append(txt(cx, y0 + BANDE + IMG + 23, nom, 16))
        o.append(f'<g transform="translate({cx:.1f},{y0 + BANDE + IMG + NOM + SYM / 2 + 2})">{symbole()}</g>')
        if i: o.append(f'<path d="M{x:.1f},{y0 + BANDE} L{x:.1f},{y0 + HT}" {TRAIT}/>')
    for yy in (y0 + BANDE + IMG, y0 + BANDE + IMG + NOM):
        o.append(f'<path d="M{M},{yy} L{M + larg:.1f},{yy}" stroke="#1a1a1a" stroke-width="1.4"/>')
    o.append(f'<rect x="{M}" y="{y0}" width="{larg:.1f}" height="{HT}" fill="none" {TRAIT}/>')
    return "".join(o)

def generer():
    G = 26
    y1 = M; y2 = y1 + HT + G; y3 = y2 + HT + G
    H = y3 + HT + M
    corps = (tableau(y1, "LES GÉNÉRATEURS", "#c8281c", GENERATEURS)
             + tableau(y2, "LES RÉCEPTEURS", "#2a63b0", RECEPTEURS)
             + tableau(y3, "AUTRES DIPÔLES", "#4a555f", AUTRES))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            'aria-label="Tableau des dipôles du collège : générateurs, récepteurs et interrupteurs, avec leur nom et leur symbole">\n'
            '<metadata>© 2026 Claude PETINIOT – Tous droits réservés</metadata>\n'
            f'<defs>{DEFS}</defs>\n<rect width="{W}" height="{H}" fill="#ffffff"/>\n{corps}\n</svg>\n')

if __name__ == "__main__":
    open(sys.argv[1], "w", encoding="utf-8").write(generer())
    print("ok")
