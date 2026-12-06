# -*- coding: utf-8 -*-
"""Figures for the Physics revision booklet.  Each builder returns a Fig."""
import math
from reportlab.lib import colors
from fig_lib import Fig, INK, MUTED, ACCENT, FILL, WARM


def colors_white():
    return colors.white

S = 1.25          # user units -> points


def _f(w, h, cap=None):
    return Fig(w, h, scale=S, caption=cap)


# ---------------------------------------------------------------- ray optics
def convex_lens():
    f = _f(190, 86, "A convex lens with the object beyond 2F: the image is real, "
                    "inverted and between F and 2F on the far side.")
    cx, ax = 95, 44
    f.line(8, ax, 182, ax, MUTED, 0.6)                      # principal axis
    f.ellipse(cx, ax, 4.5, 26, INK, None, 1.0)              # lens
    for x, t in ((cx - 46, "F"), (cx - 92, "2F"), (cx + 46, "F"), (cx + 92, "2F")):
        f.dot(x, ax, 1.5, MUTED)
        f.text(x, ax - 8, t, size=6.2, anchor="middle", color=MUTED)
    ox, oh = cx - 74, 20
    f.arrow(ox, ax, ox, ax + oh, ACCENT, 1.0, 3.0)
    f.text(ox, ax + oh + 4, "object", size=6.3, anchor="middle", color=ACCENT)
    # two standard rays
    f.mid_arrow(ox, ax + oh, cx, ax + oh, INK, 0.75, 0.6)
    f.mid_arrow(cx, ax + oh, cx + 62, ax - 17, INK, 0.75, 0.6)
    f.mid_arrow(ox, ax + oh, cx, ax, INK, 0.75, 0.6)
    f.mid_arrow(cx, ax, cx + 62, ax - 17, INK, 0.75, 0.6)
    f.arrow(cx + 62, ax, cx + 62, ax - 17, ACCENT, 1.0, 3.0)
    f.text(cx + 66, ax - 17, "image", size=6.3, color=ACCENT)
    f.dash(cx, ax - 26, cx, ax + 26)
    return f




def tir():
    f = _f(150, 80, "Total internal reflection. Past the critical angle C the "
                    "refracted ray is gone and all the light reflects.")
    f.line(12, 46, 140, 46, INK, 1.0)
    f.rect(12, 16, 128, 30, None, FILL, 0)
    f.line(12, 46, 140, 46, INK, 1.0)
    f.text(16, 38, "denser (n₁)", size=6.2, color=MUTED)
    f.text(16, 52, "rarer (n₂)", size=6.2, color=MUTED)
    f.dash(60, 14, 60, 74)
    f.mid_arrow(34, 20, 60, 46, ACCENT, 0.9, 0.62)
    f.mid_arrow(60, 46, 84, 66, ACCENT, 0.9, 0.62)
    f.angle(60, 46, 15, 225, 270, "i", color=MUTED)
    f.dash(104, 14, 104, 74)
    f.mid_arrow(84, 22, 104, 46, INK, 0.9, 0.62)
    f.mid_arrow(104, 46, 126, 24, INK, 0.9, 0.62)
    f.text(120, 52, "i > C", size=6.2, color=INK)
    f.angle(104, 46, 13, 225, 315, "", color=MUTED)
    return f


# ------------------------------------------------------------- electrostatics
def gauss_sphere():
    f = _f(150, 84, "A Gaussian sphere round a point charge. E is the same "
                    "everywhere on it and points along dA, so ∮E·dA = E(4πr²).")
    cx, cy = 62, 42
    f.circle(cx, cy, 30, MUTED, None, 0.7)
    f.dot(cx, cy, 2.4, ACCENT)
    f.text(cx - 5, cy + 3, "+q", size=6.4, anchor="end", color=ACCENT)
    for a in range(0, 360, 45):
        r = math.radians(a)
        f.arrow(cx + 30 * math.cos(r), cy + 30 * math.sin(r),
                cx + 42 * math.cos(r), cy + 42 * math.sin(r), INK, 0.7, 2.6)
    f.dash(cx, cy, cx + 30 * math.cos(math.radians(30)), cy + 30 * math.sin(math.radians(30)))
    f.text(cx + 16, cy + 12, "r", size=6.3, color=MUTED)
    f.text(118, 16, "Gaussian surface", size=6.2, color=MUTED, anchor="middle")
    return f



def capacitor_dielectric():
    f = _f(162, 84, "A dielectric slab between the plates. The induced surface "
                    "charge opposes the applied field, so inside the slab E "
                    "falls to E₀/K — which is why the capacitance rises to KC₀.")
    f.rect(30, 20, 100, 4, INK, INK, 0.6)
    f.rect(30, 58, 100, 4, INK, INK, 0.6)
    f.text(24, 58, "+", size=9, anchor="end", color=ACCENT)
    f.text(24, 18, "−", size=9, anchor="end", color=MUTED)
    f.rect(48, 24, 64, 34, MUTED, FILL, 0.7)
    f.text(80, 66, "dielectric, constant K", size=6.2, anchor="middle", color=MUTED)
    for x in (36, 42):                       # full-length field outside the slab
        f.arrow(x, 57, x, 25, ACCENT, 0.75, 2.4)
    for x in (120, 126):
        f.arrow(x, 57, x, 25, ACCENT, 0.75, 2.4)
    for x in (62, 80, 98):                   # shorter arrows: the field is reduced
        f.arrow(x, 49, x, 33, ACCENT, 0.75, 2.4)
    f.text(80, 38, "E₀/K", size=6.4, anchor="middle", color=ACCENT)
    f.dim(138, 24, 138, 58, "d", 0)
    return f

# ------------------------------------------------------------ current / magnetism
def wheatstone():
    f = _f(158, 94, "The Wheatstone bridge. At balance no current passes through "
                    "the galvanometer, and P/Q = R/S whatever G or the cell "
                    "happen to be.")
    a, b, c, d = (22, 47), (79, 84), (136, 47), (79, 10)
    f.line(*a, *b, INK, 0.95); f.text(44, 70, "P", size=6.8)
    f.line(*b, *c, INK, 0.95); f.text(110, 70, "Q", size=6.8)
    f.line(*a, *d, INK, 0.95); f.text(44, 22, "R", size=6.8)
    f.line(*d, *c, INK, 0.95); f.text(110, 22, "S", size=6.8)
    for p in (a, b, c, d):
        f.dot(*p, 2.1)
    f.line(b[0], b[1], d[0], d[1], INK, 0.95)
    f.circle(79, 47, 7.5, INK, colors_white(), 0.95)
    f.text(79, 44.6, "G", size=6.8, anchor="middle")
    f.text(a[0] - 4, a[1] - 1, "A", size=6.5, anchor="end", color=MUTED)
    f.text(c[0] + 4, c[1] - 1, "C", size=6.5, color=MUTED)
    f.text(b[0], b[1] + 5, "B", size=6.5, anchor="middle", color=MUTED)
    f.text(d[0], d[1] - 9, "D", size=6.5, anchor="middle", color=MUTED)
    return f

def lenz_loop():
    f = _f(158, 88, "A magnet approaching a loop. The flux through the loop is "
                    "rising, so the induced current runs the way that makes the "
                    "near face a north pole — it opposes the change and pushes "
                    "back.")
    f.ellipse(110, 44, 13, 27, INK, None, 1.0)
    f.arrow(101, 70, 119, 70, ACCENT, 0.85, 2.6)
    f.text(110, 78, "induced current", size=6.2, anchor="middle", color=ACCENT)
    f.rect(20, 34, 42, 20, INK, WARM, 0.9)
    f.text(31, 41, "N", size=7.4, anchor="middle")
    f.text(51, 41, "S", size=7.4, anchor="middle")
    f.arrow(65, 44, 90, 44, MUTED, 0.95, 3.0)
    f.text(77, 48, "v", size=6.8, anchor="middle", color=MUTED)
    f.text(110, 8, "conducting loop", size=6.2, anchor="middle", color=MUTED)
    return f

def lcr_series():
    f = _f(160, 74, "The series LCR circuit. At resonance X_L = X_C, the "
                    "impedance is just R and the current is largest.")
    y = 50
    f.line(20, y, 40, y, INK, 0.9)
    f.rect(40, y - 5, 22, 10, INK, None, 0.9); f.text(51, y + 8, "R", size=6.6, anchor="middle")
    f.line(62, y, 74, y, INK, 0.9)
    for i in range(4):
        f.arc(78 + i * 8, y, 4, 0, 180, INK, 0.9)
    f.text(94, y + 8, "L", size=6.6, anchor="middle")
    f.line(110, y, 120, y, INK, 0.9)
    f.line(120, y - 7, 120, y + 7, INK, 1.0)
    f.line(126, y - 7, 126, y + 7, INK, 1.0)
    f.text(123, y + 10, "C", size=6.6, anchor="middle")
    f.line(126, y, 146, y, INK, 0.9)
    f.line(146, y, 146, 22, INK, 0.9); f.line(20, y, 20, 22, INK, 0.9)
    f.circle(83, 22, 7, INK, None, 0.9)
    f.line(20, 22, 76, 22, INK, 0.9); f.line(90, 22, 146, 22, INK, 0.9)
    f.text(83, 20, "~", size=8, anchor="middle")
    return f


# ----------------------------------------------------------------- mechanics

def shm_circle():
    f = _f(170, 88, "SHM is the shadow of uniform circular motion: x = A cos ωt, "
                    "so a = −ω²x and the acceleration always points back at the "
                    "mean position.")
    cx, cy, r = 48, 48, 28
    f.circle(cx, cy, r, MUTED, None, 0.7)
    a = math.radians(40)
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    f.dot(px, py, 2.3, ACCENT)
    f.line(cx, cy, px, py, MUTED, 0.6)
    f.angle(cx, cy, 12, 0, 40, "ωt", color=MUTED)
    f.line(12, cy, 88, cy, MUTED, 0.6)
    f.dash(px, py, px, cy)
    f.dot(px, cy, 2.3, INK)
    f.text(px + 3, cy - 9, "x", size=6.6)
    f.text(cx, 14, "the shadow does SHM", size=6.1, anchor="middle", color=MUTED)
    f.arrow(100, cy, 162, cy, MUTED, 0.7, 2.6)
    f.fn(lambda t: cy + 24 * math.cos((t - 100) / 9.5), 100, 160, 60, ACCENT, 1.0)
    f.text(130, cy + 30, "x = A cos ωt", size=6.3, anchor="middle", color=ACCENT)
    f.text(164, cy - 3, "t", size=6.3, color=MUTED)
    return f

# ------------------------------------------------------------- waves / modern
def ydse():
    f = _f(170, 86, "Young's experiment. The path difference to a point y on the "
                    "screen is yd/D, so bright fringes sit where that equals a "
                    "whole number of wavelengths and β = λD/d.")
    f.line(30, 12, 30, 76, INK, 1.0)
    f.dot(30, 52, 2.0, ACCENT); f.dot(30, 36, 2.0, ACCENT)
    f.text(24, 52, "S₁", size=6.2, anchor="end", color=ACCENT)
    f.text(24, 34, "S₂", size=6.2, anchor="end", color=ACCENT)
    f.dim(36, 36, 36, 52, "d", 0)
    f.line(148, 8, 148, 80, INK, 1.0)
    f.text(152, 72, "screen", size=6.2, color=MUTED)
    f.line(30, 52, 148, 60, MUTED, 0.6)
    f.line(30, 36, 148, 60, MUTED, 0.6)
    f.dot(148, 60, 2.0, INK); f.text(152, 58, "P", size=6.4)
    f.dash(30, 44, 148, 44)
    f.dim(30, 20, 148, 20, "D", 0)
    f.text(152, 42, "O", size=6.2, color=MUTED)
    return f



def concave_mirror():
    """Ray construction computed from the mirror formula, not placed by hand."""
    f = _f(198, 92, "A concave mirror with the object beyond C. The ray parallel "
                    "to the axis reflects through F, and the ray aimed at C "
                    "returns along itself; they cross at the image, which is "
                    "real, inverted and between F and C.")
    ax, px, R = 50, 176, 84
    fo = R / 2
    C, F = px - R, px - fo
    f.curve([(C + R * math.cos(math.radians(t)), ax + R * math.sin(math.radians(t)))
             for t in range(-26, 27)], INK, 1.2)
    f.line(14, ax, px, ax, MUTED, 0.6)
    for x, t in ((C, "C"), (F, "F")):
        f.dot(x, ax, 1.6, MUTED)
        f.text(x, ax - 10, t, size=6.4, anchor="middle", color=MUTED)
    f.text(px + 6, ax - 10, "P", size=6.4, anchor="middle", color=MUTED)
    u, ho = 122.0, 17.0
    ox = px - u
    v = 1 / (1 / fo - 1 / u)                 # real-positive convention: v from P
    ix = px - v
    hi = -ho * v / u                         # negative: the image is inverted
    f.arrow(ox, ax, ox, ax + ho, ACCENT, 1.0, 3.0)
    f.text(ox, ax + ho + 4, "object", size=6.4, anchor="middle", color=ACCENT)
    hit = C + math.sqrt(max(R * R - ho * ho, 1.0))          # || ray meets the mirror
    f.mid_arrow(ox, ax + ho, hit, ax + ho, INK, 0.8, 0.6)
    f.mid_arrow(hit, ax + ho, ix, ax + hi, INK, 0.8, 0.72)
    f.line(ix, ax + hi, F, ax, INK, 0.55)
    # the ray aimed at C strikes the mirror along a radius and comes straight back
    dx, dy = C - ox, -ho
    ln = math.hypot(dx, dy)
    hx, hy = C + R * dx / ln, ax + ho + R * dy / ln
    f.mid_arrow(ox, ax + ho, hx, hy, INK, 0.8, 0.55)
    f.line(hx, hy, ix, ax + hi, INK, 0.8)
    f.arrow(ix, ax, ix, ax + hi, ACCENT, 1.0, 3.0)
    f.text(ix - 4, ax + hi - 9, "image", size=6.4, anchor="end", color=ACCENT)
    return f

def prism_deviation():
    """Every angle is computed from Snell's law in one global frame.

    Working in global bearings rather than per-face normals: the inward normal
    of the left face is at -(90 - A/2), the outward normal of the right face at
    +(90 - A/2), and a refraction turns the ray by (angle - normal) on the same
    side.  The earlier version mixed the two normals' signs and sent the ray
    back out of the face it came in by.
    """
    f = _f(184, 100, "Deviation by a prism, drawn to scale for A = 60° and "
                     "n = 1.5 with i = 50°: then r₁ = 30.7°, r₂ = 29.3°, "
                     "e = 47.2° and δ = 37.2°. Note r₁ + r₂ = A.")
    A, n, i1d = 60.0, 1.5, 50.0
    i1 = math.radians(i1d)
    r1 = math.asin(math.sin(i1) / n)
    r2 = math.radians(A) - r1
    e = math.asin(n * math.sin(r2))
    nl = -(90 - A / 2)                       # inward normal of the left face, degrees
    nr = +(90 - A / 2)                       # outward normal of the right face
    a_in = nl + i1d                          # incident bearing
    a_mid = nl + math.degrees(r1)            # inside the glass
    a_out = nr - math.degrees(e)             # emergent bearing
    side = 88
    L = (44, 18)
    R = (L[0] + side, 18)
    T = (L[0] + side / 2, 18 + side * math.sin(math.radians(A)))
    f.poly([L, R, T], INK, FILL, 1.0)
    f.text(T[0], T[1] + 5, f"A = {A:.0f}°", size=6.5, anchor="middle")
    P = (L[0] + 0.70 * (T[0] - L[0]), L[1] + 0.70 * (T[1] - L[1]))     # entry
    # travel inside until the right face, found by intersecting the segment T-R
    def seg_hit(p, ang, q1, q2):
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        ex, ey = q2[0] - q1[0], q2[1] - q1[1]
        den = dx * ey - dy * ex
        t = ((q1[0] - p[0]) * ey - (q1[1] - p[1]) * ex) / den
        return (p[0] + t * dx, p[1] + t * dy)
    Q = seg_hit(P, a_mid, T, R)
    back = lambda p, ang, d: (p[0] - d * math.cos(math.radians(ang)),
                              p[1] - d * math.sin(math.radians(ang)))
    fwd = lambda p, ang, d: (p[0] + d * math.cos(math.radians(ang)),
                             p[1] + d * math.sin(math.radians(ang)))
    S0 = back(P, a_in, 40)
    f.mid_arrow(S0[0], S0[1], P[0], P[1], ACCENT, 1.0, 0.62)
    f.line(P[0], P[1], Q[0], Q[1], ACCENT, 1.0)
    E1 = fwd(Q, a_out, 42)
    f.mid_arrow(Q[0], Q[1], E1[0], E1[1], ACCENT, 1.0, 0.6)
    # the two normals, dashed
    f.dash(*back(P, nl, 20), *fwd(P, nl, 26))
    f.dash(*back(Q, nr, 24), *fwd(Q, nr, 20))
    # the undeviated direction, to show delta
    f.dash(Q[0], Q[1], *fwd(Q, a_in, 44))
    f.angle(P[0], P[1], 15, nl + 180, a_in + 180, "i", color=MUTED)
    f.angle(P[0], P[1], 13, nl, a_mid, "r₁", color=MUTED)
    f.angle(Q[0], Q[1], 13, nr + 180, a_mid + 180, "r₂", color=MUTED)
    f.angle(Q[0], Q[1], 17, nr, a_out, "e", color=MUTED)
    f.angle(Q[0], Q[1], 34, a_in, a_out, "δ", color=MUTED)
    return f

def carnot_pv():
    """A closed cycle whose four corners are all inside the axes."""
    f = _f(166, 92, "The Carnot cycle: isothermal expansion A→B at T₁, adiabatic "
                    "expansion B→C, isothermal compression C→D at T₂, adiabatic "
                    "compression D→A. The enclosed area is the work per cycle.")
    f.axes(24, 20, 128, 62, "V", "p")
    g, y0 = 1.5, 20.0
    # the volumes are chosen, and the cold isotherm derived from them, so the
    # four corners always make a visible loop
    VA, VB, VC = 32.0, 48.0, 104.0
    VD = VA * VC / VB
    kh = 1500.0
    kc = kh * (VB / VC) ** (g - 1)
    hot = lambda v: y0 + kh / v
    cold = lambda v: y0 + kc / v
    ad = lambda v, v0, fn0: y0 + (fn0(v0) - y0) * (v0 / v) ** g
    f.fn(lambda v: hot(v), VA, VB, 30, ACCENT, 1.15)
    f.fn(lambda v: ad(v, VB, hot), VB, VC, 30, INK, 1.15)
    f.fn(lambda v: cold(v), VD, VC, 30, ACCENT, 1.15)
    f.fn(lambda v: ad(v, VA, hot), VA, VD, 30, INK, 1.15)
    for v, fn_, lab, dx, dy in ((VA, hot, "A", -7, 2), (VB, hot, "B", 2, 3),
                                (VC, cold, "C", 3, 1), (VD, cold, "D", -8, -7)):
        f.dot(v, fn_(v), 1.9)
        f.text(v + dx, fn_(v) + dy, lab, size=6.8)
    f.text(VA + 4, hot(VA) + 7, "T₁ isotherm", size=6.1, color=ACCENT)
    f.text(VD + 4, cold(VD) - 10, "T₂ isotherm", size=6.1, color=ACCENT)
    f.text(VB + 24, hot(VB) - 2, "adiabatic", size=6.1, color=INK)
    return f

def rolling_incline():
    f = _f(164, 88, "Rolling without slipping. The energy splits between "
                    "translation and rotation, so a = g sinθ/(1 + k²/R²) — the "
                    "shape alone decides which body wins.")
    th = math.radians(24)
    x0, y0, L = 16, 16, 132
    x1, y1 = x0 + L, y0 + L * math.tan(th)
    f.poly([(x0, y0), (x1, y0), (x1, y1)], INK, FILL, 1.0)
    f.hatch(x0, y0 - 6, L, 6)
    R, t = 12.5, 0.74
    tx, ty = x0 + t * L, y0 + t * L * math.tan(th)
    nx, ny = -math.sin(th), math.cos(th)
    cx, cy = tx + R * nx, ty + R * ny
    f.circle(cx, cy, R, INK, None, 1.1)
    f.dot(cx, cy, 1.6)
    f.arc(cx, cy, 7, 200, 340, ACCENT, 0.8)
    f.arrow(cx + 6.6, cy - 2.4, cx + 6.9, cy + 1.6, ACCENT, 0.8, 2.2)
    f.text(cx + 12, cy + 9, "ω", size=6.5, color=ACCENT)
    # acceleration points DOWN the slope
    dxs, dys = -math.cos(th), -math.sin(th)
    f.arrow(cx + 16 * dxs, cy + 16 * dys, cx + 36 * dxs, cy + 36 * dys,
            MUTED, 0.95, 2.8)
    f.text(cx + 39 * dxs, cy + 38 * dys, "a", size=6.6, anchor="end", color=MUTED)
    f.angle(x1, y0, 28, 180, 180 - math.degrees(th), "θ", color=MUTED)
    return f

def pn_junction():
    f = _f(172, 86, "The p–n junction. Diffusion leaves immobile negative "
                    "acceptor ions on the p side and positive donor ions on the "
                    "n side, so the depletion layer carries a field from n to p "
                    "that opposes any further diffusion.")
    f.rect(26, 36, 54, 26, INK, WARM, 0.9)
    f.rect(80, 36, 18, 26, MUTED, None, 0.9)
    f.rect(98, 36, 54, 26, INK, FILL, 0.9)
    f.text(53, 45, "p", size=8.6, anchor="middle")
    f.text(125, 45, "n", size=8.6, anchor="middle")
    for y in (42, 51):
        f.text(85, y, "−", size=7.6, anchor="middle", color=MUTED)
        f.text(93, y, "+", size=7.6, anchor="middle", color=MUTED)
    f.text(89, 68, "depletion layer", size=6.3, anchor="middle", color=MUTED)
    f.arrow(96, 28, 82, 28, ACCENT, 0.9, 2.6)
    f.text(100, 26, "built-in E", size=6.3, color=ACCENT)
    f.text(26, 16, "holes diffuse right", size=6.0, color=MUTED)
    f.text(152, 16, "electrons diffuse left", size=6.0, anchor="end", color=MUTED)
    return f

def photoelectric_graph():
    """Both lines have exactly the slope h/e, which is the point of the graph."""
    f = _f(158, 84, "Stopping potential against frequency. Both metals give the "
                    "same slope h/e; only the threshold ν₀, and so the work "
                    "function, differs.")
    f.axes(22, 20, 124, 56, "ν", "V₀")
    m = 0.52
    for x0, col, lab, ly in ((44, ACCENT, "metal A", 0), (74, INK, "metal B", 0)):
        x1 = 138
        f.line(x0, 20, x1, 20 + m * (x1 - x0), col, 1.05)
        f.dot(x0, 20, 1.8, col)
        f.text(x1 + 2, 20 + m * (x1 - x0), lab, size=6.2, color=col)
    f.text(44, 13, "ν₀(A)", size=6.0, anchor="middle", color=ACCENT)
    f.text(76, 13, "ν₀(B)", size=6.0, anchor="middle")
    f.text(52, 60, "slope = h/e", size=6.3, color=MUTED)
    f.arrow(66, 58, 82, 48, MUTED, 0.6, 2.2)
    return f


def be_curve():
    f = _f(162, 86, "Binding energy per nucleon. The peak near A ≈ 56 is why "
                    "fusing light nuclei and splitting heavy ones both release "
                    "energy.")
    f.axes(28, 22, 122, 54, "mass number A", "B/A")
    pts = [(28 + i, 22 + 44 * (1 - math.exp(-i / 12)) - 0.115 * max(0, i - 38))
           for i in range(0, 116, 2)]
    f.curve(pts, ACCENT, 1.15)
    f.dash(66, 22, 66, 66)
    f.text(66, 15, "≈ 56 (Fe)", size=6.1, anchor="middle", color=MUTED)
    f.arrow(44, 34, 56, 48, MUTED, 0.7, 2.4)
    f.text(44, 29, "fusion", size=6.2, anchor="middle", color=MUTED)
    f.arrow(126, 42, 108, 52, MUTED, 0.7, 2.4)
    f.text(128, 38, "fission", size=6.2, color=MUTED)
    return f

def solenoid_field():
    f = _f(166, 82, "Inside a long solenoid the field is uniform, along the axis "
                    "and equal to μ₀nI; outside it is very nearly zero.")
    for x in range(34, 135, 10):
        f.ellipse(x, 44, 3.2, 18, INK, None, 0.8)
    f.line(34, 62, 134, 62, INK, 0.8)
    f.line(34, 26, 134, 26, INK, 0.8)
    for x in (48, 74, 100, 126):
        f.arrow(x - 9, 44, x + 9, 44, ACCENT, 0.85, 2.8)
    f.text(84, 70, "B = μ₀ n I", size=6.8, anchor="middle", color=ACCENT)
    f.text(84, 14, "n turns per metre", size=6.2, anchor="middle", color=MUTED)
    f.arrow(16, 44, 31, 44, MUTED, 0.75, 2.6)
    f.text(12, 42, "I", size=6.5, anchor="end", color=MUTED)
    return f


def incline_fbd():
    f = _f(168, 92, "A block on a rough incline. Resolve the weight along and "
                    "across the slope: mg sinθ drives it down, mg cosθ presses it "
                    "on, and static friction can supply at most μ mg cosθ.")
    th = math.radians(28)
    x0, y0, L = 16, 16, 132
    x1, y1 = x0 + L, y0 + L * math.tan(th)
    f.poly([(x0, y0), (x1, y0), (x1, y1)], INK, FILL, 1.0)
    f.hatch(x0, y0 - 6, L, 6)
    t = 0.60
    tx, ty = x0 + t * L, y0 + t * L * math.tan(th)
    ux, uy = math.cos(th), math.sin(th)          # up the slope
    nx, ny = -math.sin(th), math.cos(th)         # away from the slope
    w, hgt = 22, 13
    f.poly([(tx - w/2*ux, ty - w/2*uy), (tx + w/2*ux, ty + w/2*uy),
            (tx + w/2*ux + hgt*nx, ty + w/2*uy + hgt*ny),
            (tx - w/2*ux + hgt*nx, ty - w/2*uy + hgt*ny)], INK, WARM, 0.9)
    cx, cy = tx + hgt/2*nx, ty + hgt/2*ny
    f.arrow(cx, cy, cx, cy - 30, ACCENT, 1.0, 3.0)
    f.text(cx + 3, cy - 33, "mg", size=6.5, color=ACCENT)
    f.arrow(cx, cy, cx - 24*ux, cy - 24*uy, MUTED, 0.85, 2.6)
    f.text(cx - 26*ux - 3, cy - 24*uy - 5, "mg sinθ", size=6.1, anchor="end", color=MUTED)
    f.arrow(cx, cy, cx + 22*nx, cy + 22*ny, MUTED, 0.85, 2.6)
    f.text(cx + 24*nx - 2, cy + 24*ny + 2, "N", size=6.5, anchor="end", color=MUTED)
    f.arrow(cx, cy, cx + 26*ux, cy + 26*uy, INK, 0.85, 2.6)
    f.text(cx + 29*ux, cy + 26*uy, "f", size=6.5)
    f.angle(x1, y0, 28, 180, 180 - math.degrees(th), "θ", color=MUTED)
    return f


def dipole_field():
    f = _f(170, 92, "A short dipole. On the axis the two fields add along p; on "
                    "the equator they partly cancel and the resultant is "
                    "antiparallel to p — and half the size at the same distance.")
    cy = 44
    xm, xp = 52, 78
    f.dot(xm, cy, 2.6, MUTED); f.text(xm, cy - 11, "−q", size=6.3, anchor="middle", color=MUTED)
    f.dot(xp, cy, 2.6, ACCENT); f.text(xp, cy - 11, "+q", size=6.3, anchor="middle", color=ACCENT)
    f.line(xm, cy, xp, cy, MUTED, 0.6)
    f.dim(xm, cy - 19, xp, cy - 19, "2a", -3)
    f.arrow(xm, cy + 9, xp, cy + 9, INK, 0.85, 2.8)
    f.text((xm + xp) / 2, cy + 12, "p", size=6.6, anchor="middle")
    f.dash(xp, cy, 160, cy)
    f.dot(136, cy, 1.9, INK)
    f.text(136, cy - 8, "axial point", size=6.1, anchor="middle", color=MUTED)
    f.arrow(136, cy, 156, cy, ACCENT, 0.85, 2.8)
    f.text(148, cy + 4, "E", size=6.3, color=ACCENT)
    f.dash((xm + xp) / 2, cy, (xm + xp) / 2, 84)
    f.dot((xm + xp) / 2, 78, 1.9, INK)
    f.text((xm + xp) / 2 + 5, 80, "equatorial point", size=6.1, color=MUTED)
    f.arrow((xm + xp) / 2, 78, (xm + xp) / 2 - 20, 78, ACCENT, 0.85, 2.8)
    f.text((xm + xp) / 2 - 24, 80, "E", size=6.3, anchor="end", color=ACCENT)
    return f


FIGS = {
 'convex_lens': convex_lens, 'concave_mirror': concave_mirror,
 'prism_deviation': prism_deviation, 'tir': tir,
 'gauss_sphere': gauss_sphere, 'dipole_field': dipole_field,
 'capacitor_dielectric': capacitor_dielectric,
 'wheatstone': wheatstone, 'solenoid_field': solenoid_field,
 'lenz_loop': lenz_loop, 'lcr_series': lcr_series,
 'incline_fbd': incline_fbd, 'rolling_incline': rolling_incline,
 'shm_circle': shm_circle, 'ydse': ydse,
 'photoelectric_graph': photoelectric_graph, 'be_curve': be_curve,
 'pn_junction': pn_junction, 'carnot_pv': carnot_pv,
}
