# -*- coding: utf-8 -*-
"""Figures for the Chemistry revision booklet.  Each builder returns a Fig."""
import math
from fig_lib import Fig, INK, MUTED, ACCENT, FILL, WARM

S = 1.25


def _f(w, h, cap=None):
    return Fig(w, h, scale=S, caption=cap)


def _hex(f, cx, cy, r, ring=True, color=INK):
    pts = [(cx + r * math.cos(math.radians(90 + 60 * k)),
            cy + r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    f.poly(pts, color, None, 1.0)
    if ring:
        f.circle(cx, cy, r * 0.55, color, None, 0.8)
    return pts


def vsepr_shapes():
    f = _f(190, 84, "Shape follows the steric number, and a lone pair takes more "
                    "room than a bond pair — which is why the angle closes from "
                    "109.5° in CH₄ to 107° in NH₃ and 104.5° in H₂O.")
    for i, (lab, ang, lone) in enumerate((("CH₄  109.5°", 109.5, 0),
                                          ("NH₃  107°", 107, 1),
                                          ("H₂O  104.5°", 104.5, 2))):
        cx, cy = 34 + i * 62, 44
        f.dot(cx, cy, 3.0, INK)
        half = math.radians(ang / 2)
        for sgn in (-1, 1):
            a = -math.pi / 2 + sgn * half
            f.line(cx, cy, cx + 20 * math.cos(a), cy + 20 * math.sin(a), INK, 1.0)
            f.dot(cx + 20 * math.cos(a), cy + 20 * math.sin(a), 2.2, MUTED)
        for k in range(lone):
            a = math.pi / 2 + (k - (lone - 1) / 2) * 0.85
            f.ellipse(cx + 12 * math.cos(a), cy + 12 * math.sin(a), 4.2, 2.6,
                      ACCENT, WARM, 0.7)
        f.angle(cx, cy, 11, math.degrees(-math.pi/2 - half),
                math.degrees(-math.pi/2 + half), "", color=MUTED)
        f.text(cx, 14, lab, size=6.4, anchor="middle")
        if lone:
            f.text(cx, 70, f"{lone} lone pair" + ("s" if lone > 1 else ""),
                   size=6.0, anchor="middle", color=ACCENT)
    return f


def cft_splitting():
    f = _f(180, 92, "Crystal field splitting. A strong-field ligand makes Δ₀ big "
                    "enough to beat the pairing energy, so the electrons pair up "
                    "and the complex is low spin; a weak field leaves it high spin.")
    for i, (lab, gap, fill_) in enumerate((("weak field — high spin", 14, "high"),
                                           ("strong field — low spin", 34, "low"))):
        cx = 46 + i * 92
        mid = 48
        f.line(cx - 26, mid, cx + 26, mid, MUTED, 0.5, [2, 2])
        for k in range(3):                             # t2g
            x = cx - 24 + k * 15
            f.line(x, mid - gap / 2, x + 11, mid - gap / 2, INK, 1.1)
        for k in range(2):                             # eg
            x = cx - 16 + k * 20
            f.line(x, mid + gap / 2, x + 11, mid + gap / 2, INK, 1.1)
        f.dim(cx + 30, mid - gap / 2, cx + 30, mid + gap / 2, "Δ₀", 0)
        f.text(cx - 30, mid - gap / 2 - 1, "t₂g", size=6.1, anchor="end", color=MUTED)
        f.text(cx - 30, mid + gap / 2 - 1, "e_g", size=6.1, anchor="end", color=MUTED)
        # a d⁵ example
        arrows = ([1, 1, 1, 1, 1] if fill_ == "high" else [2, 2, 1, 0, 0])
        low_x = [cx - 24 + k * 15 + 5.5 for k in range(3)]
        hi_x = [cx - 16 + k * 20 + 5.5 for k in range(2)]
        for j, x in enumerate(low_x):
            n = arrows[j]
            for q in range(n):
                f.arrow(x - 2 + q * 4, mid - gap / 2 - 4, x - 2 + q * 4,
                        mid - gap / 2 + 4, ACCENT, 0.7, 1.9)
        for j, x in enumerate(hi_x):
            n = arrows[3 + j]
            for q in range(n):
                f.arrow(x - 2 + q * 4, mid + gap / 2 - 4, x - 2 + q * 4,
                        mid + gap / 2 + 4, ACCENT, 0.7, 1.9)
        f.text(cx, 14, lab, size=6.3, anchor="middle")
        f.text(cx, 80, "d⁵", size=6.4, anchor="middle", color=MUTED)
    return f


def unit_cells():
    f = _f(182, 92, "The three cubic cells. Counting corners as ⅛, faces as ½ and "
                    "a body centre as 1 gives Z = 1, 2 and 4, and packing "
                    "efficiencies of 52%, 68% and 74%.")
    def cube(x0, y0, a, d, extra):
        pts = [(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)]
        back = [(px + d, py + d) for px, py in pts]
        for p, q in zip(back, back[1:] + back[:1]):
            f.line(*p, *q, MUTED, 0.55)
        for p, q in zip(pts, back):
            f.line(*p, *q, MUTED, 0.55)
        for p, q in zip(pts, pts[1:] + pts[:1]):
            f.line(*p, *q, INK, 0.9)
        for p in pts + back:
            f.dot(*p, 2.0, INK)
        if extra == "bcc":
            f.dot(x0 + a / 2 + d / 2, y0 + a / 2 + d / 2, 2.6, ACCENT)
        if extra == "fcc":
            for p, q in ((pts[0], back[2]), (pts[1], back[3])):
                pass
            for cxy in ((x0 + a/2, y0 + a/2), (x0 + a/2 + d, y0 + a/2 + d),
                        (x0 + a/2 + d/2, y0 + d/2), (x0 + a/2 + d/2, y0 + a + d/2),
                        (x0 + d/2, y0 + a/2 + d/2), (x0 + a + d/2, y0 + a/2 + d/2)):
                f.dot(*cxy, 2.4, ACCENT)
    for i, (lab, kind, z) in enumerate((("simple cubic", "sc", "Z = 1"),
                                        ("body-centred", "bcc", "Z = 2"),
                                        ("face-centred", "fcc", "Z = 4"))):
        x0 = 18 + i * 60
        cube(x0, 34, 32, 12, kind)
        f.text(x0 + 22, 20, lab, size=6.4, anchor="middle")
        f.text(x0 + 22, 12, z, size=6.2, anchor="middle", color=ACCENT)
    return f


def galvanic_cell():
    f = _f(184, 96, "A Daniell cell. Oxidation at the anode (Zn), reduction at "
                    "the cathode (Cu); electrons run through the wire and the "
                    "salt bridge carries ions to keep both halves neutral.")
    f.rect(24, 20, 54, 38, INK, FILL, 0.9)
    f.rect(108, 20, 54, 38, INK, FILL, 0.9)
    f.rect(44, 34, 8, 46, INK, WARM, 0.9)
    f.rect(130, 34, 8, 46, INK, WARM, 0.9)
    f.text(48, 84, "Zn", size=6.8, anchor="middle")
    f.text(134, 84, "Cu", size=6.8, anchor="middle")
    f.text(48, 26, "ZnSO₄", size=6.2, anchor="middle", color=MUTED)
    f.text(134, 26, "CuSO₄", size=6.2, anchor="middle", color=MUTED)
    f.line(48, 80, 48, 90, INK, 0.9); f.line(134, 80, 134, 90, INK, 0.9)
    f.line(48, 90, 78, 90, INK, 0.9); f.line(104, 90, 134, 90, INK, 0.9)
    f.circle(91, 90, 8, INK, None, 0.9)
    f.text(91, 87.6, "V", size=6.4, anchor="middle")
    f.arrow(60, 94, 78, 94, ACCENT, 0.8, 2.6)
    f.text(64, 97, "e⁻", size=6.2, color=ACCENT)
    # salt bridge
    f.curve([(78, 56), (78, 66), (108, 66), (108, 56)], MUTED, 1.4)
    f.text(93, 70, "salt bridge", size=6.2, anchor="middle", color=MUTED)
    f.text(48, 12, "anode (−), oxidation", size=6.0, anchor="middle", color=MUTED)
    f.text(134, 12, "cathode (+), reduction", size=6.0, anchor="middle", color=MUTED)
    return f


def activation_energy():
    f = _f(180, 94, "The energy profile. Eₐ is the hill the reactants must climb; "
                    "a catalyst offers a lower path and so speeds both directions "
                    "equally, leaving ΔH and K untouched.")
    f.axes(24, 20, 126, 62, "reaction coordinate", "energy")
    top, r0, p0 = 70.0, 38.0, 30.0
    peak = 88.0
    def prof(x, height):
        if x < 46:
            return r0
        if x > 116:
            return p0
        u = (x - 46) / 70.0
        return r0 + (height - r0) * math.sin(math.pi * u) ** 2 + (p0 - r0) * u
    f.fn(lambda x: prof(x, top), 28, 140, 80, ACCENT, 1.15)
    f.fn(lambda x: prof(x, 56), 28, 140, 80, INK, 1.0, dash=[2.4, 2.2])
    f.dash(28, r0, 140, r0)
    f.dash(28, p0, 140, p0)
    f.dim(54, r0, 54, top, "Eₐ", 1)
    f.dim(146, p0, 146, r0, "ΔH", 1)
    f.text(112, 46, "with a catalyst", size=6.1, color=INK)
    f.text(28, r0 + 5, "reactants", size=6.1, color=MUTED)
    f.text(140, p0 - 7, "products", size=6.1, anchor="end", color=MUTED)
    return f


def order_plots():
    f = _f(184, 84, "How the order is read off a graph: zero order is linear in "
                    "[A], first order in ln[A], second order in 1/[A]. Whichever "
                    "line is straight gives the order.")
    for i, (lab, fn_, yl) in enumerate((("zero order", lambda t: 58 - 0.34 * t, "[A]"),
                                        ("first order", lambda t: 58 - 0.34 * t, "ln[A]"),
                                        ("second order", lambda t: 24 + 0.34 * t, "1/[A]"))):
        x0 = 16 + i * 60
        f.axes(x0, 20, 44, 46, "t", yl)
        f.line(x0 + 4, fn_(4), x0 + 40, fn_(40), ACCENT, 1.1)
        f.text(x0 + 22, 12, lab, size=6.3, anchor="middle")
    return f


def vapour_pressure():
    f = _f(172, 88, "Raoult's law for an ideal solution: each component's partial "
                    "pressure is proportional to its mole fraction, and the total "
                    "is the straight line joining the two pure values.")
    f.axes(26, 22, 122, 56, "mole fraction of B  →", "vapour pressure")
    xA, xB = 30.0, 140.0
    pA0, pB0 = 66.0, 40.0
    f.line(xA, pA0, xB, 22, MUTED, 0.9, )
    f.line(xA, 22, xB, pB0, MUTED, 0.9)
    f.line(xA, pA0, xB, pB0, ACCENT, 1.2)
    f.text(xA - 2, pA0 + 3, "p°_A", size=6.2, anchor="end", color=MUTED)
    f.text(xB + 2, pB0, "p°_B", size=6.2, color=MUTED)
    f.text(96, 58, "total", size=6.2, color=ACCENT)
    f.text(62, 30, "p_A", size=6.0, color=MUTED)
    f.text(112, 30, "p_B", size=6.0, color=MUTED)
    return f


def sn1_sn2():
    f = _f(200, 100, "The two substitution routes. SN2 goes through one crowded "
                    "transition state and inverts the centre; SN1 goes through a "
                    "flat carbocation the nucleophile can attack from either "
                    "face, so it racemises.")
    # SN2
    f.text(44, 88, "S\u0274 2 — one step, inversion", size=6.4, anchor="middle")
    f.dot(46, 56, 3.0, INK)
    f.arrow(16, 56, 38, 56, ACCENT, 0.9, 2.6); f.text(12, 54, "Nu⁻", size=6.2, anchor="end", color=ACCENT)
    f.arrow(54, 56, 78, 56, MUTED, 0.9, 2.6); f.text(82, 54, "X⁻", size=6.2, color=MUTED)
    for a in (150, 210, 270):
        f.line(46, 56, 46 + 15 * math.cos(math.radians(a)), 56 + 15 * math.sin(math.radians(a)), INK, 0.8)
    f.text(46, 32, "umbrella turns inside out", size=6.0, anchor="middle", color=MUTED)
    # SN1
    f.text(140, 88, "S\u0274 1 — two steps, racemisation", size=6.4, anchor="middle")
    f.dot(146, 56, 3.0, INK)
    f.text(146, 74, "planar C⁺", size=6.2, anchor="middle", color=ACCENT)
    for a in (0, 120, 240):
        f.line(146, 56, 146 + 15 * math.cos(math.radians(a)), 56 + 15 * math.sin(math.radians(a)), INK, 0.8)
    f.arrow(118, 38, 138, 50, ACCENT, 0.85, 2.4)
    f.arrow(176, 38, 155, 50, ACCENT, 0.85, 2.4)
    f.text(110, 32, "Nu⁻", size=6.2, anchor="end", color=ACCENT)
    f.text(180, 32, "Nu⁻", size=6.2, color=ACCENT)
    f.text(146, 20, "attack from either face → 50:50", size=6.0, anchor="middle", color=MUTED)
    return f


def benzene_directing():
    f = _f(180, 92, "Directing effects. A group that pushes electrons in (−OH, "
                    "−NH₂, −R) activates the ring and sends the next substituent "
                    "to ortho and para; a group that pulls them out (−NO₂, −COOH) "
                    "deactivates and directs meta.")
    for i, (grp, kind, marks) in enumerate((("—OH", "activating, o/p", (1, 5, 3)),
                                            ("—NO₂", "deactivating, m", (2, 4)))):
        cx, cy = 50 + i * 88, 50
        pts = _hex(f, cx, cy, 19)
        f.text(cx, cy + 30, grp, size=7.0, anchor="middle",
               color=ACCENT if i == 0 else MUTED)
        f.line(cx, cy + 19, cx, cy + 26, INK, 0.9)
        for m in marks:
            px, py = pts[m]
            f.circle(px, py, 4.4, ACCENT if i == 0 else MUTED, None, 0.9)
        f.text(cx, 16, kind, size=6.2, anchor="middle",
               color=ACCENT if i == 0 else MUTED)
    return f


def adsorption_isotherm():
    f = _f(160, 84, "The Freundlich isotherm. x/m rises with pressure but flattens "
                    "as the surface fills, so a log–log plot is a straight line of "
                    "slope 1/n.")
    f.axes(26, 22, 118, 54, "pressure", "x/m")
    f.fn(lambda x: 22 + 40 * (1 - math.exp(-(x - 28) / 34)), 28, 140, 60, ACCENT, 1.15)
    f.dash(28, 60, 140, 60)
    f.text(112, 64, "surface saturating", size=6.0, color=MUTED)
    f.text(46, 34, "x/m = k p^(1/n)", size=6.3, color=ACCENT)
    return f


FIGS = {
 'vsepr_shapes': vsepr_shapes, 'cft_splitting': cft_splitting,
 'unit_cells': unit_cells, 'galvanic_cell': galvanic_cell,
 'activation_energy': activation_energy, 'order_plots': order_plots,
 'vapour_pressure': vapour_pressure, 'sn1_sn2': sn1_sn2,
 'benzene_directing': benzene_directing, 'adsorption_isotherm': adsorption_isotherm,
}
