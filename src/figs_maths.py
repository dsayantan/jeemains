# -*- coding: utf-8 -*-
"""Figures for the Mathematics revision booklet.  Each builder returns a Fig."""
import math
from fig_lib import Fig, INK, MUTED, ACCENT, FILL, WARM

S = 1.25


def _f(w, h, cap=None):
    return Fig(w, h, scale=S, caption=cap)


def conics():
    """Drawn parametrically.

    `Fig.fn` plots (x, f(x)); a sideways parabola and the two branches of a
    hyperbola are not functions of x, so passing them to `fn` drew a wavy line
    and a bare pair of asymptotes.  Both are built from explicit point lists.
    """
    f = _f(200, 100, "The three conics by eccentricity: e = 1 parabola, e < 1 "
                     "ellipse, e > 1 hyperbola. Each is the locus of points whose "
                     "distance from the focus is e times the distance from the "
                     "directrix.")
    # parabola y² = 4ax, opening right
    px0, py0, a = 30, 52, 3.2
    f.curve([(px0 + a * t * t, py0 + 2 * a * t) for t in [i / 4 for i in range(-13, 14)]],
            ACCENT, 1.15)
    f.line(px0 - 12, py0, px0 + 46, py0, MUTED, 0.5)
    f.dot(px0 + a, py0, 2.0, INK)
    f.text(px0 + a + 3, py0 - 7, "S", size=6.2)
    f.dash(px0 - a, 24, px0 - a, 82)
    f.text(px0 - a, 86, "directrix", size=5.9, anchor="middle", color=MUTED)
    f.text(px0 + 16, 14, "parabola  e = 1", size=6.3, anchor="middle")
    # ellipse
    cx, A, B = 112, 30, 19
    f.curve([(cx + A * math.cos(math.radians(t)), py0 + B * math.sin(math.radians(t)))
             for t in range(0, 365, 5)], ACCENT, 1.15)
    f.line(cx - A - 6, py0, cx + A + 6, py0, MUTED, 0.5)
    f.line(cx, py0 - B - 6, cx, py0 + B + 6, MUTED, 0.5)
    ae = math.sqrt(A * A - B * B)
    for s_, lab, anc in ((-1, "S′", "end"), (1, "S", "start")):
        f.dot(cx + s_ * ae, py0, 2.0, INK)
        f.text(cx + s_ * ae + s_ * 3, py0 - 8, lab, size=6.2, anchor=anc)
    f.text(cx, 14, "ellipse  e < 1", size=6.3, anchor="middle")
    f.text(cx, 80, "SP + S′P = 2a", size=5.9, anchor="middle", color=MUTED)
    # hyperbola
    hx, a2, b2 = 170, 9, 17
    for s_ in (-1, 1):
        f.curve([(hx + s_ * a2 * math.cosh(u), py0 + b2 * math.sinh(u))
                 for u in [i / 8 for i in range(-11, 12)]], ACCENT, 1.15)
    f.line(hx - 24, py0, hx + 24, py0, MUTED, 0.5)
    for s_ in (-1, 1):
        f.dash(hx - 22, py0 - s_ * 22 * b2 / a2 * 0.55,
               hx + 22, py0 + s_ * 22 * b2 / a2 * 0.55)
    f.text(hx, 14, "hyperbola  e > 1", size=6.3, anchor="middle")
    f.text(hx, 84, "asymptotes", size=5.9, anchor="middle", color=MUTED)
    return f

def area_under_curve():
    f = _f(166, 88, "The definite integral as an area. Below the axis the integral "
                    "is negative, so an area question must be split at each "
                    "crossing and the pieces taken in modulus.")
    f.axes(24, 46, 128, 38, "x", "y")
    g = lambda x: 46 + 26 * math.sin((x - 34) / 13)
    f.fn(g, 30, 144, 80, ACCENT, 1.15)
    for i in range(0, 22):
        x = 34 + i * 1.9
        f.line(x, 46, x, g(x), MUTED, 0.4)
    for i in range(0, 20):
        x = 75 + i * 1.9
        f.line(x, 46, x, g(x), MUTED, 0.4)
    f.text(52, 78, "counts +", size=6.2, anchor="middle", color=MUTED)
    f.text(96, 16, "counts −", size=6.2, anchor="middle", color=MUTED)
    f.text(34, 50, "a", size=6.3, anchor="middle", color=MUTED)
    f.text(113, 50, "b", size=6.3, anchor="middle", color=MUTED)
    return f


def maxima_minima():
    f = _f(166, 88, "Turning points. f′ = 0 at both, but f″ separates them: "
                    "positive at a minimum, negative at a maximum. Where f″ is "
                    "zero as well, the test says nothing and the sign of f′ "
                    "either side must be checked.")
    f.axes(24, 22, 128, 58, "x", "y")
    g = lambda x: 50 + 0.00042 * (x - 48) * (x - 86) * (x - 126) * 1.0
    f.fn(g, 30, 142, 90, ACCENT, 1.15)
    for xx, lab in ((62, "local max"), (110, "local min")):
        f.dot(xx, g(xx), 2.0, INK)
        f.dash(xx, 22, xx, g(xx))
        f.text(xx, g(xx) + (7 if lab.endswith("max") else -11), lab, size=6.0,
               anchor="middle", color=MUTED)
        f.line(xx - 11, g(xx), xx + 11, g(xx), INK, 0.8)
    return f


def triple_product():
    f = _f(168, 96, "The scalar triple product is the volume of the box the three "
                    "vectors span, so [a b c] = 0 says exactly that they are "
                    "coplanar — the box has collapsed.")
    o = (46, 26)
    a = (66, 4)
    b = (30, 18)
    c = (6, 46)
    P = lambda *v: (o[0] + sum(x[0] for x in v), o[1] + sum(x[1] for x in v))
    for u, col, lab in ((a, ACCENT, "a"), (b, INK, "b"), (c, MUTED, "c")):
        f.arrow(o[0], o[1], o[0] + u[0], o[1] + u[1], col, 1.1, 3.0)
        f.text(o[0] + u[0] * 1.14, o[1] + u[1] * 1.14, lab, size=7.0, color=col)
    for u, v in ((a, b), (a, c), (b, c)):
        f.line(*P(u), *P(u, v), MUTED, 0.5)
        f.line(*P(v), *P(u, v), MUTED, 0.5)
    for u in (a, b, c):
        others = [x for x in (a, b, c) if x is not u]
        f.line(*P(*others), *P(a, b, c), MUTED, 0.5)
    f.text(84, 84, "volume = |[a b c]|", size=6.6, anchor="middle", color=MUTED)
    return f


def line_plane_3d():
    f = _f(172, 92, "A line and a plane. The angle is measured from the plane, so "
                    "it is the complement of the angle with the normal — which is "
                    "why the formula uses sine and not cosine.")
    f.poly([(24, 28), (120, 20), (156, 46), (60, 54)], MUTED, FILL, 0.9)
    p = (92, 38)
    f.dot(*p, 2.2, INK)
    f.arrow(p[0], p[1], p[0] + 2, p[1] + 38, INK, 1.0, 3.0)
    f.text(p[0] + 5, p[1] + 40, "n", size=6.8)
    f.arrow(p[0] - 40, p[1] - 14, p[0] + 34, p[1] + 26, ACCENT, 1.1, 3.0)
    f.text(p[0] + 38, p[1] + 22, "b", size=6.8, color=ACCENT)
    f.dash(p[0] - 40, p[1] - 6, p[0] + 42, p[1] + 1)
    f.angle(p[0], p[1], 20, 6, 28, "θ", color=MUTED)
    f.text(30, 58, "plane", size=6.3, color=MUTED)
    f.text(86, 10, "sin θ = |b·n| / (|b| |n|)", size=6.3, anchor="middle", color=MUTED)
    return f


def unit_circle():
    f = _f(160, 96, "The signs quadrant by quadrant, and the principal ranges the "
                    "inverse functions are restricted to.")
    cx, cy, r = 54, 50, 34
    f.circle(cx, cy, r, MUTED, None, 0.8)
    f.line(cx - r - 8, cy, cx + r + 8, cy, MUTED, 0.6)
    f.line(cx, cy - r - 8, cx, cy + r + 8, MUTED, 0.6)
    for lab, a in (("all +", 45), ("sin +", 135), ("tan +", 225), ("cos +", 315)):
        f.text(cx + 20 * math.cos(math.radians(a)), cy + 20 * math.sin(math.radians(a)) - 2,
               lab, size=6.2, anchor="middle", color=INK)
    f.text(cx, 8, "A · S · T · C", size=6.4, anchor="middle", color=MUTED)
    rows = [("sin⁻¹ x", "[−π/2, π/2]"), ("cos⁻¹ x", "[0, π]"),
            ("tan⁻¹ x", "(−π/2, π/2)"), ("cot⁻¹ x", "(0, π)")]
    for i, (a, b) in enumerate(rows):
        y = 76 - i * 13
        f.text(104, y, a, size=6.5, color=ACCENT)
        f.text(128, y, b, size=6.5, color=INK)
    return f


def corner_point():
    f = _f(162, 84, "y = |x| is continuous at the origin but not differentiable "
                    "there: the left slope is −1 and the right slope +1, so the "
                    "two one-sided derivatives disagree.")
    f.axes(24, 24, 124, 52, "x", "y")
    f.line(84, 24, 40, 62, ACCENT, 1.2)
    f.line(84, 24, 128, 62, ACCENT, 1.2)
    f.dot(84, 24, 2.2, INK)
    f.text(50, 56, "slope −1", size=6.2, color=MUTED)
    f.text(104, 56, "slope +1", size=6.2, color=MUTED)
    f.text(84, 16, "corner at x = 0", size=6.2, anchor="middle", color=MUTED)
    return f


def venn_probability():
    f = _f(160, 84, "P(A ∪ B) = P(A) + P(B) − P(A ∩ B): the overlap is counted "
                    "twice by the first two terms, so it is taken off once.")
    f.circle(62, 46, 26, ACCENT, None, 1.0)
    f.circle(92, 46, 26, INK, None, 1.0)
    f.text(44, 44, "A", size=7.4, anchor="middle", color=ACCENT)
    f.text(110, 44, "B", size=7.4, anchor="middle")
    f.text(77, 44, "A∩B", size=6.2, anchor="middle", color=MUTED)
    f.rect(20, 14, 124, 60, MUTED, None, 0.6)
    f.text(26, 68, "S", size=6.4, color=MUTED)
    return f


def circle_tangent():
    """The half-angle at P is asin(r/d), not acos -- with acos the tangents miss
    the circle entirely."""
    f = _f(176, 96, "From an external point the two tangents are equal in length, "
                    "√S₁; the line joining their points of contact is the chord "
                    "of contact, T = 0. Each tangent is perpendicular to the "
                    "radius at its point of contact.")
    cx, cy, r = 56, 48, 26
    f.circle(cx, cy, r, INK, None, 1.1)
    f.dot(cx, cy, 2.0)
    f.text(cx - 4, cy - 8, "C", size=6.4, anchor="end", color=MUTED)
    P = (146, 48)
    f.dot(*P, 2.3, ACCENT)
    f.text(P[0] + 4, P[1] - 2, "P", size=6.8, color=ACCENT)
    d = math.hypot(P[0] - cx, P[1] - cy)
    L = math.sqrt(d * d - r * r)
    half = math.asin(r / d)
    base = math.atan2(cy - P[1], cx - P[0])
    T = []
    for sgn in (-1, 1):
        a = base + sgn * half
        t = (P[0] + L * math.cos(a), P[1] + L * math.sin(a))
        T.append(t)
        f.line(P[0], P[1], t[0], t[1], ACCENT, 1.05)
        f.line(cx, cy, t[0], t[1], MUTED, 0.55)
        f.dot(*t, 2.0, INK)
    f.text((P[0] + T[1][0]) / 2 + 1, (P[1] + T[1][1]) / 2 + 4, "√S₁", size=6.3,
           color=ACCENT)
    f.line(T[0][0], T[0][1], T[1][0], T[1][1], INK, 0.95, [3, 2])
    f.text(T[0][0] + 2, T[0][1] + 6, "chord of contact", size=6.0, color=MUTED)
    return f

def straight_line_forms():
    f = _f(162, 86, "The distance from a point to a line is measured along the "
                    "perpendicular, which is what the formula "
                    "|ax₁+by₁+c|/√(a²+b²) computes.")
    f.axes(22, 20, 126, 58, "x", "y")
    g = lambda x: 26 + 0.46 * (x - 26)
    f.fn(g, 26, 140, 20, INK, 1.15)
    f.text(132, g(132) + 4, "ax + by + c = 0", size=6.2, anchor="end", color=INK)
    P = (62, 66)
    f.dot(*P, 2.2, ACCENT)
    f.text(P[0] - 3, P[1] + 2, "P(x₁, y₁)", size=6.3, anchor="end", color=ACCENT)
    # foot of the perpendicular
    a, b = 0.46, -1.0
    c = 26 - 0.46 * 26
    t = (a * P[0] + b * P[1] + c) / (a * a + b * b)
    F = (P[0] - a * t, P[1] - b * t)
    f.line(P[0], P[1], F[0], F[1], ACCENT, 1.0, [3, 2])
    f.dot(*F, 1.9, INK)
    f.text((P[0] + F[0]) / 2 + 3, (P[1] + F[1]) / 2, "d", size=6.4, color=ACCENT)
    return f


FIGS = {
 'conics': conics, 'area_under_curve': area_under_curve,
 'maxima_minima': maxima_minima, 'triple_product': triple_product,
 'line_plane_3d': line_plane_3d, 'unit_circle': unit_circle,
 'corner_point': corner_point, 'venn_probability': venn_probability,
 'circle_tangent': circle_tangent, 'straight_line_forms': straight_line_forms,
}
