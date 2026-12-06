# -*- coding: utf-8 -*-
"""JEE Main 2027 prediction bank -- Physics, 150 questions (120 MCQ + 30 numerical).

Each chapter's questions sit together, most-recurrent type first (the k-th
question of a chapter takes the k-th tier of pred_quota.json).  Every question
is a fresh problem of a type that recurs in the 2022-26 papers; the evidence
(keyword recurrence by year over corpus/classified.json) is summarised in the
build report.  Options are authored through MC(), which places the correct
option at a position taken from a fixed rotation so the key is spread evenly.
"""
import math
from paper_lib import Q, N, pick

P = 'Physics'
_ROT = [2, 4, 1, 3, 3, 1, 4, 2, 4, 2, 3, 1, 1, 3, 2, 4]
_n = [0]


def lead(item, text):
    item['lead'] = text
    return item


def MC(ch, q, right, wrong, sol, trap, calc=None):
    """right = (label, value) or label; wrong = list of the same.
    calc() returns the answer's value by an independent route; the key is
    whichever option carries that value."""
    pos = _ROT[_n[0] % len(_ROT)]
    _n[0] += 1
    items = list(wrong)
    items.insert(pos - 1, right)
    labels = [i[0] if isinstance(i, tuple) else i for i in items]
    vals = [i[1] if isinstance(i, tuple) else None for i in items]
    chk = None
    if calc is not None:
        chk = (lambda c=calc, v=vals: pick(c(), v, tol=0.003))
    return Q(P, ch, q, labels, pos, sol, trap=trap, chk=chk)


def NU(ch, q, ans, sol, trap, calc, tol=0):
    return N(P, ch, q, ans, sol, trap=trap, tol=tol, chk=calc)


g = 10.0
ITEMS = []

# ============================================================ Ray Optics ===
R = 'Ray Optics'
ITEMS += [
 MC(R, "A plano-convex lens of refractive index 1.5 and radius of curvature 20 cm of its curved face has its plane face silvered. "
       "A point object is placed on the axis 30 cm in front of the curved face. The image is formed at a distance, in front of the lens, of",
    ("60 cm, real", 60), [("30 cm, virtual", 30), ("120 cm, virtual", 120), ("12 cm, real", 12)],
    "Focal length of the lens f = R/(n &minus; 1) = 40 cm. The light crosses the lens, is reflected at the plane face and crosses the lens again, "
    "so the system acts as a concave mirror of focal length F = f/2 = R/2(n &minus; 1) = 20 cm. "
    "Mirror formula with u = &minus;30, F = &minus;20: 1/v = &minus;1/20 + 1/30 = &minus;1/60, so v = &minus;60 cm: a real image 60 cm in front.",
    "The silvered plane face has no power of its own but the lens is traversed twice, so its power doubles. Using f = 40 cm directly as a mirror gives 120 cm.",
    lambda: (lambda v1: 1/(1/40.0 + 1/v1))(1/(1/40.0 - 1/30.0))),
 MC(R, "A ray of light passes through an equilateral prism (A = 60&deg;) of refractive index &radic;2 at the position of minimum deviation. "
       "The angle of minimum deviation is",
    ("30&deg;", 30), [("25&deg;", 25), ("45&deg;", 45), ("15&deg;", 15)],
    "At minimum deviation r = A/2 = 30&deg;, so sin i = n sin r = &radic;2 &times; 1/2, i = 45&deg;. "
    "Then &delta;<sub>min</sub> = 2i &minus; A = 90&deg; &minus; 60&deg; = 30&deg;.",
    "The thin-prism formula &delta; = (n &minus; 1)A gives 24.8&deg; (about 25&deg;) but is valid only for small A; for a 60&deg; prism use Snell's law at both faces.",
    lambda: round(2*math.degrees(math.asin(math.sqrt(2)*math.sin(math.radians(30)))) - 60)),
 MC(R, "An optical fibre has a core of refractive index 1.50 and a cladding of refractive index 1.40. The maximum angle of incidence, "
       "measured in air at the flat end face, for which light is guided by total internal reflection is closest to",
    ("33&deg;", 33), [("69&deg;", 69), ("21&deg;", 21), ("45&deg;", 45)],
    "Total reflection at the core&ndash;cladding wall needs the angle there to exceed C = sin<sup>&minus;1</sup>(1.40/1.50). "
    "At the end face, refraction gives sin &theta;<sub>max</sub> = n<sub>1</sub> cos C = &radic;(n<sub>1</sub><sup>2</sup> &minus; n<sub>2</sub><sup>2</sup>) = &radic;(2.25 &minus; 1.96) = 0.5385, so &theta;<sub>max</sub> &asymp; 33&deg;.",
    "69&deg; is the critical angle at the wall, not the acceptance angle at the end face.",
    lambda: round(math.degrees(math.asin(math.sqrt(1.5**2 - 1.4**2))))),
 MC(R, "A thin convex lens of glass (&mu; = 1.5) has focal length 20 cm in air. It is completely immersed in water (&mu; = 4/3). Its focal length in water is",
    ("80 cm", 80), [("60 cm", 60), ("40 cm", 40), ("26.7 cm", 26.7)],
    "1/f = (&mu;<sub>g</sub>/&mu;<sub>w</sub> &minus; 1)(1/R<sub>1</sub> &minus; 1/R<sub>2</sub>). Ratio f<sub>w</sub>/f<sub>a</sub> = (&mu;<sub>g</sub> &minus; 1)/(&mu;<sub>g</sub>/&mu;<sub>w</sub> &minus; 1) = 0.5/(9/8 &minus; 1) = 0.5/0.125 = 4, so f<sub>w</sub> = 80 cm.",
    "Dividing by &mu;<sub>w</sub> instead of using the relative index &mu;<sub>g</sub>/&mu;<sub>w</sub> gives 26.7 or 60 cm.",
    lambda: 20 * 0.5 / (1.5/(4/3) - 1)),
 MC(R, "A vessel contains a 12 cm layer of water (&mu; = 4/3) over which lies a 9 cm layer of oil (&mu; = 3/2). Looking vertically down, the bottom of the vessel appears to be at a depth of",
    ("15 cm", 15), [("21 cm", 21), ("18 cm", 18), ("12.5 cm", 12.5)],
    "Apparent depth is the sum of real depth / refractive index for each layer: 12/(4/3) + 9/(3/2) = 9 + 6 = 15 cm below the top surface of the oil.",
    "Adding the real thicknesses (21 cm) ignores refraction; dividing the total by one index is wrong because each layer has its own.",
    lambda: sum(t/m for t, m in [(12, 4/3), (9, 1.5)])),
 MC(R, "The final image of an astronomical telescope in normal adjustment is at infinity and the distance between the lenses is 105 cm; its magnifying power is 20. "
       "If the eyepiece is moved so that the final image forms at the least distance of distinct vision (25 cm), the magnifying power becomes",
    ("24", 24), [("20", 20), ("19", 19), ("30", 30)],
    "f<sub>o</sub> + f<sub>e</sub> = 105 and f<sub>o</sub>/f<sub>e</sub> = 20, so f<sub>e</sub> = 5 cm and f<sub>o</sub> = 100 cm. "
    "For a final image at D, M = (f<sub>o</sub>/f<sub>e</sub>)(1 + f<sub>e</sub>/D) = 20(1 + 5/25) = 24.",
    "Near-point focusing raises the magnification above the normal-adjustment value; subtracting f<sub>e</sub>/D gives 16.",
    lambda: (lambda fe: (105 - fe) * (1/fe + 1/25.0))(105/21.0)),
 MC(R, "A parallel beam of light falls on a solid glass sphere of refractive index 1.5 and radius 10 cm. The beam is focused at a point outside the sphere "
       "at a distance from the rear surface (on the far side) of",
    ("5 cm", 5), [("10 cm", 10), ("15 cm", 15), ("30 cm", 30)],
    "First surface: 1.5/v &minus; 1/&infin; = (1.5 &minus; 1)/10, so v = 30 cm from the front surface, which is 10 cm beyond the rear surface (diameter 20). "
    "For the rear surface this is a virtual object in glass: 1/v &minus; 1.5/10 = (1 &minus; 1.5)/(&minus;10), so 1/v = 0.15 + 0.05 = 0.2 and v = 5 cm.",
    "30 cm is the image after the first surface only; it is a virtual object for the second.",
    lambda: 1/((1.5/(1.5*10/0.5 - 20)) + (1 - 1.5)/(-10.0))),
 MC(R, "A thin lens made of glass (&mu; = 1.5) has surfaces of radii +15 cm and &minus;30 cm (both measured from the lens in the usual convention, so that it is biconvex). "
       "When it is immersed in a liquid of refractive index 1.6 its focal length is",
    ("&minus;160 cm", -160), [("+160 cm", 160), ("+20 cm", 20), ("&minus;20 cm", -20)],
    "1/f = (&mu;<sub>g</sub>/&mu;<sub>l</sub> &minus; 1)(1/15 + 1/30) = (0.9375 &minus; 1)(0.1) = &minus;0.00625 cm<sup>&minus;1</sup>, so f = &minus;160 cm: the biconvex lens turns diverging.",
    "A lens optically rarer than its surroundings behaves in the opposite sense: a convex lens of lower index diverges. In air f would be +20 cm.",
    lambda: 1/((1.5/1.6 - 1)*(1/15.0 + 1/30.0))),
 MC(R, "A ray falls normally on one face of a prism of refractive index 1.6. The largest prism angle (the angle between the two faces) for which the ray still emerges from the second face is closest to",
    ("39&deg;", 39), [("51&deg;", 51), ("60&deg;", 60), ("30&deg;", 30)],
    "At normal incidence the ray is undeviated at the first face and meets the second face at angle of incidence A. It emerges only if A &lt; C, with sin C = 1/1.6 = 0.625, "
    "so C = 38.7&deg; &asymp; 39&deg;.",
    "51&deg; is 90&deg; &minus; C. The ray at the second face makes an angle with the normal equal to A, not to 90&deg; &minus; A.",
    lambda: round(math.degrees(math.asin(1/1.6)))),
 MC(R, "A point object moves towards a concave mirror of focal length 20 cm along its axis at 2 cm s<sup>&minus;1</sup>. "
       "When the object is 30 cm from the mirror, the speed of its image is",
    ("8 cm s<sup>&minus;1</sup>", 8), [("4 cm s<sup>&minus;1</sup>", 4), ("2 cm s<sup>&minus;1</sup>", 2), ("16 cm s<sup>&minus;1</sup>", 16)],
    "1/v + 1/u = 1/f gives v = &minus;60 cm. Differentiating, dv/dt = &minus;(v/u)<sup>2</sup> du/dt, so the image speed is (60/30)<sup>2</sup> &times; 2 = 8 cm s<sup>&minus;1</sup>, "
    "and the image moves away from the mirror.",
    "The image speed is the object speed times the square of the (longitudinal) magnification, not the magnification itself.",
    lambda: (lambda v: abs(v(-29.999) - v(-30.001)) / 0.002 * 2)(lambda u: 1/(1/-20.0 - 1/u))),
 MC(R, "A reading lens of focal length 5 cm is used to see a printed line with the eye close to the lens, the image being formed at the least distance of distinct vision, 25 cm. "
       "The distance of the print from the lens is closest to",
    ("4.2 cm", 4.17), [("6.3 cm", 6.25), ("5.0 cm", 5.0), ("3.8 cm", 3.75)],
    "Image is virtual at 25 cm on the object side: v = &minus;25 cm, f = +5 cm. From 1/v &minus; 1/u = 1/f, 1/u = &minus;1/25 &minus; 1/5 = &minus;6/25, so u = &minus;4.17 cm.",
    "Putting the object at f (5 cm) sends the image to infinity, which is the relaxed-eye case, not the 25 cm case.",
    lambda: 1/(1/25.0 + 1/5.0)),
 MC(R, "A crown glass lens of focal length 20 cm (dispersive power 0.015) is combined in contact with a flint glass lens (dispersive power 0.030) to form an achromatic doublet. "
       "The focal length of the combination is",
    ("40 cm", 40), [("20 cm", 20), ("13.3 cm", 13.33), ("&minus;40 cm", -40)],
    "Achromatism: &omega;<sub>1</sub>/f<sub>1</sub> + &omega;<sub>2</sub>/f<sub>2</sub> = 0, so f<sub>2</sub> = &minus;(0.030/0.015) &times; 20 = &minus;40 cm. "
    "1/F = 1/20 &minus; 1/40 = 1/40, so F = +40 cm (converging).",
    "&minus;40 cm is the flint lens alone; the doublet is still converging because the crown lens is the stronger.",
    lambda: 1/(1/20.0 + 1/(-(0.030/0.015)*20.0))),
 MC(R, "A ray of light incident on the first face of a thin prism of angle 4&deg; and refractive index 1.5 is deviated. A second thin prism of refractive index 1.6 is placed in contact in an inverted position "
       "to give no net deviation (the dispersion being ignored). Its angle is closest to",
    ("3.3&deg;", 3.33), [("4.0&deg;", 4.0), ("4.8&deg;", 4.8), ("2.5&deg;", 2.5)],
    "Deviations are (n &minus; 1)A, and they must cancel: 0.5 &times; 4 = 0.6 &times; A<sub>2</sub>, so A<sub>2</sub> = 3.33&deg;.",
    "Equal angles would not cancel because the two prisms have different (n &minus; 1).",
    lambda: 0.5*4/0.6),
 NU(R, "A convex lens of focal length 20 cm has a plane mirror placed 20 cm behind it. A point object is on the axis 30 cm in front of the lens. "
       "After the light has passed through the lens, been reflected and passed back through the lens, the final image is formed at a distance (in cm, nearest integer) from the lens of",
    10, "First pass: 1/v = 1/20 &minus; 1/30 gives v = 60 cm behind the lens, 40 cm beyond the mirror. After reflection the rays head for the mirror image of that point, which lies "
        "40 cm from the mirror on the lens side, i.e. 20 cm beyond the lens in the direction of travel: a virtual object, u = +20 cm, for the return pass. "
        "Then 1/v = 1/20 + 1/20, so v = 10 cm in front of the lens.",
    "The mirror folds the path: the converging rays reflected before reaching their focus act as a virtual object for the second pass.",
    lambda: (lambda v1: 1/(1/20.0 + 1/(v1 - 40.0)))(1/(1/20.0 - 1/30.0)), tol=0.5),
 NU(R, "Two thin prisms, one of angle 6&deg; and refractive index 1.5 and the other of refractive index 1.6, are combined with their bases opposite so that a ray suffers no deviation. "
       "The angle of the second prism in degrees (integer) is",
    5, "No deviation: (1.5 &minus; 1)6&deg; = (1.6 &minus; 1)A<sub>2</sub>, so A<sub>2</sub> = 3/0.6 = 5&deg;.",
    "Each prism deviates by (n &minus; 1)A; match the deviations, not the angles.",
    lambda: round(6*(1.5-1)/(1.6-1)), tol=0.01),
 NU(R, "A small bulb lies at the bottom of a swimming pool of depth 2.0 m filled with water of refractive index 4/3. Light from it can leave the surface only through a circle. "
       "Its radius, in cm, to the nearest integer, is",
    227, "Only rays with incidence below the critical angle escape: sin C = 3/4, so tan C = 3/&radic;7. Radius r = h tan C = 200 &times; 3/&radic;7 = 226.8 cm &asymp; 227 cm.",
    "Using sin C in place of tan C (r = h sin C = 150 cm) is the common slip; the radius at the surface is h tan C.",
    lambda: 200/math.sqrt((4/3)**2 - 1), tol=1),
]

# ============================================================ Capacitance ===
C = 'Capacitance'
EPS = 8.854e-12
ITEMS += [
 MC(C, "A 2 &mu;F capacitor charged to 100 V and a 3 &mu;F capacitor charged to 50 V are joined with plates of like polarity connected together. "
       "The energy dissipated in the connection is",
    ("1.5 mJ", 1.5), [("0.75 mJ", 0.75), ("3.0 mJ", 3.0), ("2.0 mJ", 2.0)],
    "Total charge 200 + 150 = 350 &mu;C on 5 &mu;F, so V = 70 V. Loss = &frac12;[C<sub>1</sub>C<sub>2</sub>/(C<sub>1</sub> + C<sub>2</sub>)](V<sub>1</sub> &minus; V<sub>2</sub>)<sup>2</sup> = &frac12;(1.2 &mu;F)(50)<sup>2</sup> = 1.5 mJ.",
    "The loss depends on the voltage <i>difference</i>; with opposite polarity it would depend on the sum and be much larger.",
    lambda: (0.5*2e-6*100**2 + 0.5*3e-6*50**2 - 0.5*5e-6*70**2)*1e3),
 MC(C, "A parallel plate air capacitor has capacitance C<sub>0</sub>. A dielectric slab of constant K = 4 and thickness equal to half the plate separation is introduced between the plates, parallel to them, "
       "leaving an air gap. The new capacitance is",
    ("1.6 C<sub>0</sub>", 1.6), [("2.5 C<sub>0</sub>", 2.5), ("2.0 C<sub>0</sub>", 2.0), ("0.625 C<sub>0</sub>", 0.625)],
    "C = &epsilon;<sub>0</sub>A/(d &minus; t + t/K) = &epsilon;<sub>0</sub>A/(d/2 + d/8) = C<sub>0</sub>/(5/8) = 1.6 C<sub>0</sub>.",
    "Only the slab's thickness is reduced by K; the air gap keeps its full value. Averaging the two capacitances (2.5) or inverting the result (0.625) are the usual slips.",
    lambda: 1/(1/(2.0) + 1/(8.0))),
 MC(C, "A capacitor of capacitance 8 &mu;F is connected to a 50 V battery and the battery stays connected. The plate separation is slowly doubled. "
       "The work done by the external agent is",
    ("5 mJ", 5), [("&minus;5 mJ", -5), ("10 mJ", 10), ("15 mJ", 15)],
    "With V fixed, F = &frac12;&epsilon;<sub>0</sub>AV<sup>2</sup>/x<sup>2</sup>. W = &int;F dx from d to 2d = &frac12;&epsilon;<sub>0</sub>AV<sup>2</sup>(1/d &minus; 1/2d) = &frac14;CV<sup>2</sup> = 5 mJ. "
    "(Energy stored falls by 5 mJ; the battery takes back 10 mJ; the agent supplies the difference 5 mJ.)",
    "The stored energy falls, but the agent still does positive work: the battery absorbs charge and energy at the same time.",
    lambda: sum((0.5*EPS*1.0*50**2/(1e-3*(1 + k/1000.0))**2)*1e-3/1000.0*0 + 0 for k in range(1)) + (lambda d, A: sum(0.5*EPS*A*50**2/(d + i*d/20000.0)**2 * d/20000.0 for i in range(20000)))(1e-3, 8e-6*1e-3/EPS)*1e3),
 MC(C, "A 6 &mu;F capacitor is connected in series with a parallel combination of 3 &mu;F and 6 &mu;F capacitors, and the whole is connected across 90 V. The charge on the 3 &mu;F capacitor is",
    ("108 &mu;C", 108), [("324 &mu;C", 324), ("216 &mu;C", 216), ("54 &mu;C", 54)],
    "Parallel pair = 9 &mu;F. In series with 6 &mu;F, the voltage divides inversely to capacitance: V across the pair = 90 &times; 6/(6 + 9) = 36 V. Charge on the 3 &mu;F = 3 &times; 36 = 108 &mu;C.",
    "324 &mu;C is the total charge of the series string, which splits between the two parallel capacitors.",
    lambda: 3*90*6/(6+9)),
 MC(C, "A parallel plate capacitor of capacitance 10 &mu;F is charged to 20 V and disconnected. A dielectric slab of constant 3 is inserted so as to fill exactly half the area of the plates (side by side with the air). "
       "The energy stored becomes",
    ("1.0 mJ", 1.0), [("2.0 mJ", 2.0), ("4.0 mJ", 4.0), ("0.5 mJ", 0.5)],
    "Charge stays Q = 200 &mu;C. New capacitance = C<sub>0</sub>(1 + K)/2 = 20 &mu;F, so V = 10 V and U = &frac12;QV = 1.0 mJ (down from 2.0 mJ).",
    "If the battery had stayed on, the energy would rise to 4 mJ. Here it falls, because the same charge sits on a larger capacitance.",
    lambda: 200e-6**2/(2*(10e-6*(1+3)/2))*1e3),
 NU(C, "A capacitor of 600 pF is charged by a 200 V supply and then disconnected. It is connected to an uncharged 600 pF capacitor. The electrostatic energy lost in the process, in &mu;J, is",
    6, "Initial U = &frac12; &times; 600 pF &times; (200)<sup>2</sup> = 12 &mu;J. The charge shares equally, V' = 100 V, U' = &frac12; &times; 1200 pF &times; 100<sup>2</sup> = 6 &mu;J. Loss = 6 &mu;J (half).",
    "Half of the energy is always lost in sharing between equal capacitors, whatever the values.",
    lambda: (0.5*600e-12*200**2 - 0.5*1200e-12*(600e-12*200/1200e-12)**2)*1e6, tol=0.01),
 MC(C, "A parallel plate capacitor has plate separation 6 mm and capacitance 30 pF. It is connected to a 90 V battery. A metal slab of thickness 2 mm is slid between the plates without touching them. "
       "The additional charge that flows from the battery is",
    ("1.35 nC", 1.35), [("2.70 nC", 2.70), ("4.05 nC", 4.05), ("0.45 nC", 0.45)],
    "A conductor effectively reduces the gap to d &minus; t = 4 mm, so C' = 30 &times; 6/4 = 45 pF. &Delta;Q = (45 &minus; 30) pF &times; 90 V = 1350 pC = 1.35 nC.",
    "Using d + t or the full charge 45 pF &times; 90 V = 4.05 nC (instead of the change) are the common errors.",
    lambda: (lambda A: (EPS*A/4e-3 - EPS*A/6e-3)*90*1e9)(30e-12*6e-3/EPS)),
 MC(C, "Two parallel plates of area 1.0 &times; 10<sup>&minus;2</sup> m<sup>2</sup> are 1 mm apart in air and are held at a potential difference of 100 V. The force of attraction between them is closest to "
       "(&epsilon;<sub>0</sub> = 8.85 &times; 10<sup>&minus;12</sup> F m<sup>&minus;1</sup>)",
    ("4.4 &times; 10<sup>&minus;4</sup> N", 4.43), [("8.9 &times; 10<sup>&minus;4</sup> N", 8.85), ("4.4 &times; 10<sup>&minus;6</sup> N", 0.0443), ("2.2 &times; 10<sup>&minus;4</sup> N", 2.2)],
    "F = &frac12;&epsilon;<sub>0</sub>E<sup>2</sup>A with E = V/d = 10<sup>5</sup> V m<sup>&minus;1</sup>: F = 0.5 &times; 8.85&times;10<sup>&minus;12</sup> &times; 10<sup>10</sup> &times; 10<sup>&minus;2</sup> = 4.4 &times; 10<sup>&minus;4</sup> N.",
    "The field acting on one plate is that of the <i>other</i> plate alone, E/2, so there is a factor &frac12; and not &epsilon;<sub>0</sub>E<sup>2</sup>A/1.",
    lambda: (lambda U: (U(1e-3 - 1e-6) - U(1e-3 + 1e-6))/2e-6)(lambda d: 0.5*EPS*1e-2*100**2/d)*1e4),
 MC(C, "A parallel plate capacitor of plate area 100 cm<sup>2</sup> has between its plates two dielectric layers: a 1 mm layer of K = 2 and a 2 mm layer of K = 4, each covering the whole plate. Its capacitance is closest to",
    ("88.5 pF", 88.5), [("177 pF", 177), ("44.3 pF", 44.3), ("29.5 pF", 29.5)],
    "Layers in series: C = &epsilon;<sub>0</sub>A/(d<sub>1</sub>/K<sub>1</sub> + d<sub>2</sub>/K<sub>2</sub>) = 8.85&times;10<sup>&minus;12</sup> &times; 10<sup>&minus;2</sup>/(0.5 + 0.5) mm = 88.5 pF.",
    "Using the total thickness 3 mm gives the air value 29.5 pF; the dielectric thicknesses are divided by their own K.",
    lambda: 1/(1/(2*EPS*1e-2/1e-3) + 1/(4*EPS*1e-2/2e-3))*1e12),
 NU(C, "Two capacitors of 6 &mu;F and 3 &mu;F are charged to 30 V and 20 V respectively and are then connected with the positive plate of one joined to the negative plate of the other. "
       "The heat produced, in &mu;J, is",
    2500, "Charges 180 &mu;C and 60 &mu;C of opposite sign leave 120 &mu;C on 9 &mu;F, so V = 13.3 V. Heat = (initial) 2700 + 600 &minus; (final) &frac12; &times; 9 &times; 13.33<sup>2</sup> = 3300 &minus; 800 = 2500 &mu;J.",
    "With opposite connection the charges subtract, so the loss formula uses (V<sub>1</sub> + V<sub>2</sub>) = 50 V and not 10 V.",
    lambda: 0.5*(6*3/9.0)*(30+20)**2, tol=1),
 MC(C, "Four capacitors are arranged as a bridge between terminals A and B: 2 &mu;F and 4 &mu;F in series along the upper arm, 3 &mu;F and 6 &mu;F in series along the lower arm, "
       "and a 5 &mu;F capacitor joins the junction of the upper pair to the junction of the lower pair. The equivalent capacitance between A and B is",
    ("3.33 &mu;F", 3.33), [("8.33 &mu;F", 8.33), ("2.00 &mu;F", 2.0), ("5.00 &mu;F", 5.0)],
    "The bridge is balanced: potential drops across 2 and 4 &mu;F are in ratio 4 : 2 and across 3 and 6 &mu;F are 6 : 3, i.e. the same, so the two junctions are at equal potential and the 5 &mu;F carries no charge. "
    "Remaining: (2&times;4/6) + (3&times;6/9) = 1.33 + 2.00 = 3.33 &mu;F.",
    "A balanced bridge element can be removed; adding its 5 &mu;F (giving 8.33) is the trap.",
    lambda: (lambda V1, V2: 2*(1-V1/90.0)*0 + (2*4/6.0 + 3*6/9.0) if abs(V1-V2) < 1e-9 else -1)(90*4/6.0, 90*6/9.0)),
 MC(C, "Two isolated conducting spheres of radii 4 cm and 8 cm carry a total charge and are joined by a thin wire. The ratio of the surface charge density of the smaller to that of the larger sphere is",
    ("2", 2.0), [("1/2", 0.5), ("4", 4.0), ("1", 1.0)],
    "Equal potentials: q<sub>1</sub>/r<sub>1</sub> = q<sub>2</sub>/r<sub>2</sub>, so q &prop; r. &sigma; = q/4&pi;r<sup>2</sup> &prop; 1/r, hence &sigma;<sub>1</sub>/&sigma;<sub>2</sub> = r<sub>2</sub>/r<sub>1</sub> = 2.",
    "Equal charges or equal densities are wrong: it is the potential that equalises, and the smaller sphere ends with the larger density.",
    lambda: (lambda q1, q2: (q1/0.04**2)/(q2/0.08**2))(0.04, 0.08)),
 NU(C, "In an infinite ladder network, each section has one 10 &mu;F capacitor in the series arm and one 10 &mu;F capacitor across the line (shunt); in each section the shunt capacitor is the one connected directly to the input terminals of that section. The equivalent capacitance between the input terminals, "
       "in &mu;F to the nearest integer, is",
    16, "Let X be the equivalent capacitance. The shunt capacitor C is in parallel with [C in series with X]: X = C + CX/(C + X), giving X<sup>2</sup> &minus; CX &minus; C<sup>2</sup> = 0 and X = C(1 + &radic;5)/2 = 16.18 &mu;F &asymp; 16.",
    "Capacitors add in parallel, so the ladder's value is above C, not below it as for resistors in series-parallel ladders.",
    lambda: (lambda f: [f.__setitem__(0, 10 + 10*f[0]/(10 + f[0])) for _ in range(200)] and f[0])([1.0]), tol=0.5),
]

# ======================================================= Rotational Motion ===
RM = 'Rotational Motion'
ITEMS += [
 MC(RM, "A solid sphere rolls without slipping from rest down an incline of 30&deg; through a length of 7 m along the incline. Its speed at the bottom is (g = 10 m s<sup>&minus;2</sup>)",
    ("7.07 m s<sup>&minus;1</sup>", 7.07), [("8.37 m s<sup>&minus;1</sup>", 8.37), ("5.9 m s<sup>&minus;1</sup>", 5.9), ("10 m s<sup>&minus;1</sup>", 10.0)],
    "a = g sin&theta;/(1 + k<sup>2</sup>/R<sup>2</sup>) = 5/(7/5) = 25/7 m s<sup>&minus;2</sup>. v<sup>2</sup> = 2aL = 2 &times; 25/7 &times; 7 = 50, so v = 7.07 m s<sup>&minus;1</sup>.",
    "A frictionless slide would give &radic;(2 g L sin&theta;) = 8.37 m s<sup>&minus;1</sup>; part of the energy goes into rotation (2/7 of it for a sphere).",
    lambda: math.sqrt(2*10*(7*0.5)/(1 + 0.4))),
 MC(RM, "A uniform disc and a uniform ring of the same mass and radius roll without slipping down the same incline from the same height. The ratio of the time taken by the disc to that taken by the ring is",
    ("&radic;3/2", 0.866), [("2/&radic;3", 1.1547), ("&radic;(2/3)", 0.8165), ("3/4", 0.75)],
    "a &prop; 1/(1 + k<sup>2</sup>/R<sup>2</sup>): a<sub>disc</sub> &prop; 1/1.5 = 2/3, a<sub>ring</sub> &prop; 1/2. From L = &frac12;at<sup>2</sup>, t &prop; 1/&radic;a, so t<sub>disc</sub>/t<sub>ring</sub> = &radic;(a<sub>ring</sub>/a<sub>disc</sub>) = &radic;(3/4) = &radic;3/2.",
    "The disc is faster, so its time is the smaller: the ratio is below 1. Taking the ratio of accelerations (3/4) forgets the square root.",
    lambda: math.sqrt((1/2.0)/(1/1.5))),
 MC(RM, "A uniform circular disc of radius R and mass M has a circular hole of radius R/2 cut out, the centre of the hole lying at R/2 from the centre of the disc. "
       "The moment of inertia of the remaining part about the axis through the centre of the original disc, perpendicular to its plane, is (M = mass of the disc before cutting)",
    ("13MR<sup>2</sup>/32", 13/32), [("15MR<sup>2</sup>/32", 15/32), ("3MR<sup>2</sup>/8", 3/8), ("MR<sup>2</sup>/4", 0.25)],
    "Full disc: &frac12;MR<sup>2</sup>. Removed mass m = M/4 (area ratio). Its MI about the disc's axis = &frac12;m(R/2)<sup>2</sup> + m(R/2)<sup>2</sup> = (3/2)(M/4)(R<sup>2</sup>/4) = 3MR<sup>2</sup>/32. "
    "Remainder = 16/32 &minus; 3/32 = 13MR<sup>2</sup>/32.",
    "15/32 forgets the parallel-axis term; the hole's own centre is not on the axis.",
    lambda: (lambda M, R: 0.5*M*R*R - (0.5*(M/4)*(R/2)**2 + (M/4)*(R/2)**2))(1.0, 1.0)),
 MC(RM, "A horizontal platform in the form of a uniform disc of mass 180 kg and radius 2 m rotates freely at 2 rad s<sup>&minus;1</sup> about a vertical axis through its centre. A man of mass 60 kg stands at its rim. "
       "When he walks to the centre, the angular velocity becomes",
    ("3.33 rad s<sup>&minus;1</sup>", 3.33), [("2.5 rad s<sup>&minus;1</sup>", 2.5), ("1.2 rad s<sup>&minus;1</sup>", 1.2), ("4.0 rad s<sup>&minus;1</sup>", 4.0)],
    "I<sub>platform</sub> = &frac12; &times; 180 &times; 4 = 360 kg m<sup>2</sup>; man at rim adds 60 &times; 4 = 240, total 600. At the centre he adds ~0. L conserved: &omega; = 600 &times; 2/360 = 3.33 rad s<sup>&minus;1</sup>.",
    "Angular momentum, not energy, is conserved; the man does work walking inwards so kinetic energy rises.",
    lambda: ((0.5*180*2**2 + 60*2**2)*2)/(0.5*180*2**2)),
 MC(RM, "A uniform rod of length 1.5 m and mass M is hinged at one end and released from the horizontal position. When it is vertical, the speed of its free end is (g = 10 m s<sup>&minus;2</sup>)",
    ("6.71 m s<sup>&minus;1</sup>", 6.708), [("5.48 m s<sup>&minus;1</sup>", 5.477), ("4.47 m s<sup>&minus;1</sup>", 4.472), ("3.87 m s<sup>&minus;1</sup>", 3.873)],
    "Energy: Mg(L/2) = &frac12;(ML<sup>2</sup>/3)&omega;<sup>2</sup>, so &omega; = &radic;(3g/L) = &radic;20 = 4.47 rad s<sup>&minus;1</sup>. Free-end speed v = &omega;L = 4.47 &times; 1.5 = 6.71 m s<sup>&minus;1</sup>.",
    "4.47 is the angular speed in rad s<sup>&minus;1</sup>; &radic;(2gL) = 5.48 treats the end as a freely falling particle, but only the centre falls by L/2.",
    lambda: math.sqrt(3*10*1.5)),
 MC(RM, "Two blocks of 2 kg and 4 kg are joined by a light string passing over a pulley that is a uniform disc of mass 4 kg and radius R; the string does not slip. The acceleration of the blocks is (g = 10 m s<sup>&minus;2</sup>)",
    ("2.5 m s<sup>&minus;2</sup>", 2.5), [("3.33 m s<sup>&minus;2</sup>", 3.333), ("2.0 m s<sup>&minus;2</sup>", 2.0), ("1.67 m s<sup>&minus;2</sup>", 1.667)],
    "Block equations: 4g &minus; T<sub>1</sub> = 4a, T<sub>2</sub> &minus; 2g = 2a. Pulley: (T<sub>1</sub> &minus; T<sub>2</sub>)R = &frac12;MR<sup>2</sup>(a/R), so T<sub>1</sub> &minus; T<sub>2</sub> = 2a. "
    "Adding: 2g = (4 + 2 + 2)a, a = 20/8 = 2.5 m s<sup>&minus;2</sup>.",
    "A massless pulley (3.33) would give equal tensions; here the tension difference supplies the pulley's angular acceleration.",
    lambda: (lambda m1, m2, M: __import__('numpy').linalg.solve([[m1, 0, 1], [m2, 1, 0], [0.5*M, 0, 0]] if False else [[m1, 1, 0], [m2, 0, -1], [0.5*M, -1, 1]], [m1*10, -m2*10, 0])[0])(4.0, 2.0, 4.0)),
 MC(RM, "A uniform rod of mass 2 kg and length 1 m hangs at rest from a pivot at its upper end. A bullet of mass 20 g moving horizontally at 300 m s<sup>&minus;1</sup> strikes the lower end and sticks. "
        "The angular speed of the system just after impact is closest to",
    ("8.7 rad s<sup>&minus;1</sup>", 8.74), [("9.0 rad s<sup>&minus;1</sup>", 9.0), ("6.0 rad s<sup>&minus;1</sup>", 6.0), ("12 rad s<sup>&minus;1</sup>", 12.0)],
    "Angular momentum about the pivot: m v l = 0.02 &times; 300 &times; 1 = 6 kg m<sup>2</sup> s<sup>&minus;1</sup>. I = Ml<sup>2</sup>/3 + ml<sup>2</sup> = 0.667 + 0.02 = 0.687 kg m<sup>2</sup>. &omega; = 6/0.687 = 8.7 rad s<sup>&minus;1</sup>.",
    "Linear momentum is not conserved (the pivot exerts an impulse); conserve angular momentum about the pivot. Omitting the bullet's own mr<sup>2</sup> gives 9.0.",
    lambda: 6/(2*1.0/3 + 0.02)),
 NU(RM, "A uniform disc of mass 4 kg and radius 0.25 m, free to rotate about its axis, has a light thread wound on its rim, which is pulled with a constant force of 5 N. "
        "Its angular velocity in rad s<sup>&minus;1</sup> after 2 s from rest is",
    20, "Torque = FR = 1.25 N m; I = &frac12;MR<sup>2</sup> = 0.125 kg m<sup>2</sup>; &alpha; = 10 rad s<sup>&minus;2</sup>; &omega; = &alpha;t = 20 rad s<sup>&minus;1</sup>.",
    "Use I of the disc (&frac12;MR<sup>2</sup>), not MR<sup>2</sup>, and torque about the axis, not about the rim point.",
    lambda: (5*0.25/(0.5*4*0.25**2))*2, tol=0.01),
 MC(RM, "A hoop of mass 3 kg and radius 0.5 m rolls without slipping on level ground with its centre moving at 4 m s<sup>&minus;1</sup>. Its angular momentum about the point of contact with the ground is",
    ("12 kg m<sup>2</sup> s<sup>&minus;1</sup>", 12), [("6 kg m<sup>2</sup> s<sup>&minus;1</sup>", 6), ("18 kg m<sup>2</sup> s<sup>&minus;1</sup>", 18), ("24 kg m<sup>2</sup> s<sup>&minus;1</sup>", 24)],
    "About the contact point the hoop is in pure rotation: I<sub>P</sub> = MR<sup>2</sup> + MR<sup>2</sup> = 2MR<sup>2</sup>, &omega; = v/R = 8 rad s<sup>&minus;1</sup>. L = 2 &times; 3 &times; 0.25 &times; 8 = 12. "
    "Equivalently L = MvR (orbital) + I&omega; (spin) = 6 + 6.",
    "6 is only the centre-of-mass term; the spin term MR<sup>2</sup>&omega; equals it for a hoop and must be added.",
    lambda: 3*4*0.5 + 3*0.5**2*(4/0.5)),
 NU(RM, "Disc A of moment of inertia 2 kg m<sup>2</sup> rotates at 30 rad s<sup>&minus;1</sup> and disc B of moment of inertia 3 kg m<sup>2</sup> rotates at 20 rad s<sup>&minus;1</sup> in the same sense on the same axis. "
        "They are brought together and lock by friction. The kinetic energy lost, in joules, is",
    60, "Common &omega; = (2&times;30 + 3&times;20)/5 = 24 rad s<sup>&minus;1</sup>. Initial KE = 900 + 600 = 1500 J; final = &frac12; &times; 5 &times; 576 = 1440 J. Loss = 60 J.",
    "Angular momentum is conserved but kinetic energy is not in a perfectly inelastic locking.",
    lambda: 0.5*(2*3/5.0)*(30-20)**2, tol=0.01),
]

# ================================================ Semiconductor Electronics ===
S = 'Semiconductor Electronics'
ITEMS += [
 MC(S, "A germanium diode (forward drop 0.3 V) and a silicon diode (forward drop 0.7 V) are connected in parallel, both forward biased, and the pair is connected in series with a 200 &Omega; resistor to a 5 V battery. "
       "The current in the resistor is",
    ("23.5 mA", 23.5), [("21.5 mA", 21.5), ("22.5 mA", 22.5), ("25.0 mA", 25.0)],
    "The germanium diode turns on first and clamps the voltage across the parallel pair at 0.3 V, so the silicon diode (needing 0.7 V) never conducts. I = (5 &minus; 0.3)/200 = 23.5 mA.",
    "Using 0.7 V (silicon) gives 21.5 mA; the diode with the lower threshold dominates when two are in parallel.",
    lambda: (5 - min(0.3, 0.7))/200*1e3),
 MC(S, "A Zener diode of breakdown voltage 6 V is used as a voltage regulator across a 300 &Omega; load, fed from a 12 V supply through a series resistance of 100 &Omega;. The current through the Zener diode is",
    ("40 mA", 40), [("60 mA", 60), ("20 mA", 20), ("30 mA", 30)],
    "Current through the series resistor = (12 &minus; 6)/100 = 60 mA. Load current = 6/300 = 20 mA. Zener current = 60 &minus; 20 = 40 mA.",
    "The series-resistor current (60 mA) is the sum of the load and Zener currents, not the Zener current alone.",
    lambda: (12 - 6)/100*1e3 - 6/300*1e3),
 MC(S, "The output Y of the following arrangement is Y = [ NAND ( NOR(A, B), B ) ], that is, A and B feed a NOR gate, whose output and B feed a NAND gate. Y is",
    ("1 for every input", None), ["A + B", "A &middot; B", "B"],
    "NOR(A,B) = (A + B)&prime;. NAND of this with B gives [(A + B)&prime;B]&prime;. If B = 1 then (A + B)&prime; = 0; if B = 0 the product has B = 0. So (A + B)&prime;B = 0 always and Y = 1 for all inputs.",
    "Check each of the four rows: the AND inside is never 1, so the NAND output is constant.", None),
 MC(S, "An LED is made from a semiconductor of band gap 2.2 eV. The wavelength of the light it emits is closest to (hc = 1240 eV nm)",
    ("564 nm", 564), [("282 nm", 282), ("1128 nm", 1128), ("350 nm", 350)],
    "The photon energy is about the band gap: &lambda; = hc/E<sub>g</sub> = 1240/2.2 = 564 nm (green).",
    "&lambda; is inversely proportional to the gap; multiplying by 2.2 or halving give the other options.",
    lambda: 1240/2.2),
 MC(S, "A common-emitter amplifier has current gain &beta; = 60, an input resistance of 1 k&Omega; and a collector load of 5 k&Omega;. Its power gain is",
    ("18000", 18000), [("300", 300), ("3600", 3600), ("60", 60)],
    "Voltage gain A<sub>v</sub> = &beta;R<sub>L</sub>/R<sub>in</sub> = 60 &times; 5 = 300. Power gain = current gain &times; voltage gain = 60 &times; 300 = 18000 (= &beta;<sup>2</sup>R<sub>L</sub>/R<sub>in</sub>).",
    "300 is the voltage gain and 3600 is &beta;<sup>2</sup> without the resistance ratio.",
    lambda: 60**2*5/1.0),
 NU(S, "In a transistor the emitter current is 5.1 mA and the current gain of the common-base arrangement is &alpha; = 0.98. The base current in &mu;A is",
    102, "I<sub>C</sub> = &alpha;I<sub>E</sub> = 4.998 mA, so I<sub>B</sub> = I<sub>E</sub> &minus; I<sub>C</sub> = (1 &minus; 0.98) &times; 5.1 mA = 0.102 mA = 102 &mu;A. (Check: &beta; = 49, I<sub>B</sub> = I<sub>E</sub>/(1 + &beta;) = 5.1/50.)",
    "I<sub>E</sub> = I<sub>B</sub> + I<sub>C</sub>: the base current is the small difference, not &alpha; times anything.",
    lambda: 5.1e3/(1 + 0.98/(1 - 0.98)), tol=0.5),
 MC(S, "A silicon sample has intrinsic carrier concentration 1.5 &times; 10<sup>16</sup> m<sup>&minus;3</sup>. It is doped with donor atoms at 5 &times; 10<sup>22</sup> m<sup>&minus;3</sup>. The hole concentration is closest to",
    ("4.5 &times; 10<sup>9</sup> m<sup>&minus;3</sup>", 4.5e9), [("5 &times; 10<sup>22</sup> m<sup>&minus;3</sup>", 5e22), ("3 &times; 10<sup>6</sup> m<sup>&minus;3</sup>", 3e6), ("2.25 &times; 10<sup>32</sup> m<sup>&minus;3</sup>", 2.25e32)],
    "Electrons n<sub>e</sub> &asymp; N<sub>d</sub> = 5 &times; 10<sup>22</sup>. Mass action: n<sub>e</sub>n<sub>h</sub> = n<sub>i</sub><sup>2</sup>, so n<sub>h</sub> = (1.5 &times; 10<sup>16</sup>)<sup>2</sup>/5 &times; 10<sup>22</sup> = 4.5 &times; 10<sup>9</sup> m<sup>&minus;3</sup>.",
    "2.25 &times; 10<sup>32</sup> is n<sub>i</sub><sup>2</sup> itself, the product, not a concentration.",
    lambda: (1.5e16)**2/5e22),
 NU(S, "A Zener diode of breakdown voltage 10 V regulates a 500 &Omega; load from a 24 V supply through a 350 &Omega; series resistor. The current through the Zener diode, in mA, is",
    20, "Total current = (24 &minus; 10)/350 = 40 mA. Load current = 10/500 = 20 mA. Zener current = 20 mA.",
    "Subtract the load current from the series current.", lambda: (24 - 10)/350*1e3 - 10/500*1e3, tol=0.01),
]

# ============================================================ Thermodynamics ===
T = 'Thermodynamics'
ITEMS += [
 MC(T, "A monatomic ideal gas at 300 K is compressed adiabatically and reversibly to one-eighth of its volume. The final temperature is",
    ("1200 K", 1200), [("2400 K", 2400), ("600 K", 600), ("900 K", 900)],
    "TV<sup>&gamma;&minus;1</sup> = constant with &gamma; = 5/3: T<sub>2</sub> = 300 &times; 8<sup>2/3</sup> = 300 &times; 4 = 1200 K.",
    "2400 K comes from using &gamma; &minus; 1 = 1 (T &prop; 1/V, the isothermal-pressure habit).",
    lambda: 300*(8**(5/3 - 1))),
 MC(T, "A Carnot engine works between a source at 500 K and a sink at 300 K. If the sink temperature is lowered by 50 K, keeping the source fixed, its efficiency changes from 40% to",
    ("50%", 50), [("45%", 45), ("60%", 60), ("44%", 44)],
    "Initially &eta; = 1 &minus; 300/500 = 0.40. After the change the sink is at 250 K, so &eta; = 1 &minus; T<sub>2</sub>/T<sub>1</sub> = 1 &minus; 250/500 = 0.50, i.e. 50%.",
    "Temperatures must be absolute; subtracting 50 K from the sink changes the ratio by 10 percentage points, not 5.",
    lambda: (1 - 250/500)*100),
 MC(T, "A gas is taken round a cycle: A to B at constant pressure 3 &times; 10<sup>5</sup> Pa from 2 L to 6 L, B to C at constant volume with the pressure falling to 1 &times; 10<sup>5</sup> Pa, "
       "and C back to A along a straight line on the p&ndash;V diagram. The net work done by the gas per cycle is",
    ("400 J", 400), [("800 J", 800), ("200 J", 200), ("&minus;400 J", -400)],
    "The cycle is clockwise on the p&ndash;V diagram (expansion at the higher pressure), so work done by the gas is positive and equals the area of the triangle: &frac12; &times; (4 &times; 10<sup>&minus;3</sup> m<sup>3</sup>) &times; (2 &times; 10<sup>5</sup> Pa) = 400 J.",
    "The sign follows the sense of traversal: anticlockwise would give &minus;400 J. The area is a triangle, so the factor &frac12; matters.",
    lambda: 3e5*4e-3 + 0 + (1e5 + 3e5)/2*(-4e-3)),
 MC(T, "A mixture of 2 moles of a monatomic ideal gas and 1 mole of a rigid diatomic ideal gas has a ratio of specific heats equal to",
    ("17/11", 17/11), [("3/2", 1.5), ("7/5", 1.4), ("5/3", 5/3)],
    "C<sub>v</sub> = (2 &times; 3R/2 + 1 &times; 5R/2)/3 = 11R/6. C<sub>p</sub> = C<sub>v</sub> + R = 17R/6. &gamma; = 17/11 = 1.545.",
    "&gamma; of a mixture is the ratio of the mixture's C<sub>p</sub> and C<sub>v</sub>, not an average of the individual &gamma;'s.",
    lambda: (lambda cv: (cv + 1)/cv)((2*1.5 + 2.5)/3)),
 MC(T, "A diatomic gas is heated at constant pressure and absorbs 700 J of heat. The work done by the gas is",
    ("200 J", 200), [("700 J", 700), ("280 J", 280), ("500 J", 500)],
    "For constant pressure Q = nC<sub>p</sub>&Delta;T with C<sub>p</sub> = 7R/2, and W = nR&Delta;T. So W/Q = R/C<sub>p</sub> = 2/7 and W = 200 J (the internal energy rises by 500 J).",
    "500 J is &Delta;U. Using &Delta;U = Q &minus; W with W = 0 (as if at constant volume) gives the other wrong values.",
    lambda: 700 - 700*(2.5/3.5)),
 NU(T, "One mole of a monatomic ideal gas expands adiabatically and its temperature falls from 400 K to 300 K. The work done by the gas in joules, taking R = 8.3 J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>, is",
    1245, "No heat is exchanged, so W = &minus;&Delta;U = nC<sub>v</sub>(T<sub>1</sub> &minus; T<sub>2</sub>) = 1 &times; (3/2)(8.3)(100) = 1245 J.",
    "The gas does the work at the expense of its internal energy: W is positive when T falls.",
    lambda: (8.3*(400 - 300))/(5/3 - 1), tol=1),
 MC(T, "An ideal refrigerator keeps its cold space at 270 K in a room at 300 K. The heat removed from the cold space for each 600 J of work done on it is",
    ("5400 J", 5400), [("600 J", 600), ("540 J", 540), ("6000 J", 6000)],
    "Coefficient of performance = T<sub>2</sub>/(T<sub>1</sub> &minus; T<sub>2</sub>) = 270/30 = 9. Heat removed = 9 &times; 600 = 5400 J.",
    "Use absolute temperatures and the cold-side T<sub>2</sub> in the numerator; T<sub>1</sub>/(T<sub>1</sub> &minus; T<sub>2</sub>) = 10 would be heat rejected per unit work.",
    lambda: 600*(270/(300 - 270))),
]

# ============================================================ Electrostatics ===
ES = 'Electrostatics'
K = 9e9
ITEMS += [
 MC(ES, "A point charge q is placed at one corner of a cube. The electric flux through a face of the cube that does not touch the charge is",
    ("q/(24&epsilon;<sub>0</sub>)", 1/24), [("q/(8&epsilon;<sub>0</sub>)", 1/8), ("q/(6&epsilon;<sub>0</sub>)", 1/6), ("q/(48&epsilon;<sub>0</sub>)", 1/48)],
    "Eight such cubes around the corner enclose the charge, so one cube receives q/8&epsilon;<sub>0</sub>. The three faces meeting at the corner get zero flux (field lies in their planes); the other three share the flux equally: (q/8&epsilon;<sub>0</sub>)/3 = q/24&epsilon;<sub>0</sub>.",
    "q/6&epsilon;<sub>0</sub> is the flux through a face when q is at the centre, and q/8&epsilon;<sub>0</sub> is the whole cube.",
    lambda: (1/8)/3),
 MC(ES, "Three point charges +2 &mu;C, +2 &mu;C and &minus;2 &mu;C are placed at the vertices of an equilateral triangle of side 0.3 m. The electrostatic potential energy of the system is (k = 9 &times; 10<sup>9</sup> N m<sup>2</sup> C<sup>&minus;2</sup>)",
    ("&minus;0.12 J", -0.12), [("+0.12 J", 0.12), ("&minus;0.36 J", -0.36), ("+0.36 J", 0.36)],
    "U = kq<sup>2</sup>/a &times; (+1 &minus; 1 &minus; 1) = &minus;kq<sup>2</sup>/a = &minus;9 &times; 10<sup>9</sup> &times; 4 &times; 10<sup>&minus;12</sup>/0.3 = &minus;0.12 J.",
    "Count all three pairs: one like pair (+) and two unlike pairs (&minus;).",
    lambda: K*(2e-6*2e-6 - 2e-6*2e-6 - 2e-6*2e-6)/0.3),
 NU(ES, "Two point charges of +9 &mu;C and +1 &mu;C are 8 cm apart. The point on the line joining them where the net electric field is zero is at a distance, in cm, from the 9 &mu;C charge of",
    6, "Between the like charges the fields oppose: k(9)/x<sup>2</sup> = k(1)/(8 &minus; x)<sup>2</sup>, so 3/x = 1/(8 &minus; x), giving x = 6 cm.",
    "The null point lies nearer the smaller charge, and between the charges since they have the same sign.",
    lambda: (lambda xs: min(xs, key=lambda x: abs(9/x**2 - 1/(8 - x)**2)))([i/1000 for i in range(1, 8000)]), tol=0.05),
 MC(ES, "A solid non-conducting sphere of radius R has volume charge density &rho; = Ar (A constant, r the distance from the centre). The ratio of the electric field at r = R/2 to that at r = R is",
    ("1/4", 0.25), [("1/2", 0.5), ("1/8", 0.125), ("1/16", 0.0625)],
    "Charge within r: &int;<sub>0</sub><sup>r</sup> Ar'(4&pi;r'<sup>2</sup>)dr' = &pi;Ar<sup>4</sup>. Gauss: E = &pi;Ar<sup>4</sup>/(4&pi;&epsilon;<sub>0</sub>r<sup>2</sup>) = Ar<sup>2</sup>/4&epsilon;<sub>0</sub> &prop; r<sup>2</sup>. So E(R/2)/E(R) = 1/4.",
    "For a uniform sphere E &prop; r (ratio 1/2); here the charge grows as r<sup>4</sup>, so E &prop; r<sup>2</sup>.",
    lambda: ((math.pi*1*0.5**4)/(0.5**2))/((math.pi*1*1)/1)),
 MC(ES, "An electric dipole of moment 4 &times; 10<sup>&minus;9</sup> C m lies along a uniform field of 5 &times; 10<sup>4</sup> N C<sup>&minus;1</sup>. The work required to turn it through 60&deg; is",
    ("0.1 mJ", 0.1), [("0.2 mJ", 0.2), ("0.17 mJ", 0.173), ("0.05 mJ", 0.05)],
    "W = pE(cos&theta;<sub>1</sub> &minus; cos&theta;<sub>2</sub>) = pE(1 &minus; cos 60&deg;) = (2 &times; 10<sup>&minus;4</sup> J)(1/2) = 0.1 mJ.",
    "pE sin 60&deg; (0.17 mJ) is the torque magnitude, not the work; the work is the change in &minus;pE cos&theta;.",
    lambda: 4e-9*5e4*(math.cos(0) - math.cos(math.radians(60)))*1e3),
 MC(ES, "An electron enters a uniform electric field of 100 V m<sup>&minus;1</sup> directed perpendicular to its initial velocity of 2 &times; 10<sup>6</sup> m s<sup>&minus;1</sup>. After travelling 10 cm along its initial direction, "
        "its sideways deflection is closest to (e/m = 1.76 &times; 10<sup>11</sup> C kg<sup>&minus;1</sup>)",
    ("2.2 cm", 2.2), [("4.4 cm", 4.4), ("1.1 cm", 1.1), ("0.22 cm", 0.22)],
    "Time t = 0.1/(2 &times; 10<sup>6</sup>) = 5 &times; 10<sup>&minus;8</sup> s. a = eE/m = 1.76 &times; 10<sup>13</sup> m s<sup>&minus;2</sup>. y = &frac12;at<sup>2</sup> = 0.5 &times; 1.76 &times; 10<sup>13</sup> &times; 25 &times; 10<sup>&minus;16</sup> = 2.2 &times; 10<sup>&minus;2</sup> m.",
    "Forgetting the &frac12; doubles the answer; the motion is projectile-like with constant a, not uniform.",
    lambda: 0.5*(1.76e11*100)*(0.1/2e6)**2*100),
 MC(ES, "A thin ring of radius 3 cm carries a uniform charge of 2 &mu;C. The work done by an external agent in bringing a 1 &mu;C test charge from a point on the axis 4 cm from the centre to the centre of the ring is closest to",
    ("0.24 J", 0.24), [("0.36 J", 0.36), ("0.60 J", 0.60), ("0.16 J", 0.16)],
    "V(x) = kQ/&radic;(R<sup>2</sup> + x<sup>2</sup>): at x = 4 cm, V = 9&times;10<sup>9</sup> &times; 2&times;10<sup>&minus;6</sup>/0.05 = 3.6 &times; 10<sup>5</sup> V; at the centre V = kQ/R = 6 &times; 10<sup>5</sup> V. "
    "W = q(V<sub>c</sub> &minus; V<sub>x</sub>) = 10<sup>&minus;6</sup> &times; 2.4 &times; 10<sup>5</sup> = 0.24 J (the centre is at higher potential).",
    "The field at the centre is zero but the potential is not: it is the maximum of V along the axis.",
    lambda: 1e-6*(K*2e-6/0.03 - K*2e-6/math.hypot(0.03, 0.04))),
]

# ====================================== Dual Nature of Matter and Radiation ===
D = 'Dual Nature of Matter and Radiation'
HC = 1240.0
ITEMS += [
 MC(D, "Light of wavelength 400 nm falling on a metal surface gives photoelectrons with a stopping potential of 0.6 V. The threshold wavelength of the metal is closest to (hc = 1240 eV nm)",
    ("496 nm", 496), [("400 nm", 400), ("620 nm", 620), ("300 nm", 300)],
    "Photon energy = 1240/400 = 3.1 eV. Work function &phi; = 3.1 &minus; 0.6 = 2.5 eV. Threshold &lambda;<sub>0</sub> = 1240/2.5 = 496 nm.",
    "Stopping potential in volts equals the maximum kinetic energy in eV; the threshold is set by &phi;, not by the incident wavelength.",
    lambda: HC/(HC/400 - 0.6)),
 MC(D, "A proton and an alpha particle are accelerated from rest through the same potential difference. The ratio of their de Broglie wavelengths, &lambda;<sub>p</sub> : &lambda;<sub>&alpha;</sub>, is",
    ("2&radic;2 : 1", 2*math.sqrt(2)), [("&radic;2 : 1", math.sqrt(2)), ("4 : 1", 4.0), ("2 : 1", 2.0)],
    "&lambda; = h/&radic;(2mqV) &prop; 1/&radic;(mq). m<sub>&alpha;</sub>q<sub>&alpha;</sub> = (4m)(2e) = 8 m<sub>p</sub>q<sub>p</sub>, so &lambda;<sub>p</sub>/&lambda;<sub>&alpha;</sub> = &radic;8 = 2&radic;2.",
    "Equal potential difference (not equal energy or momentum) means K = qV, and the charge enters as well as the mass.",
    lambda: math.sqrt((4*2)/(1*1))),
 MC(D, "A laser delivers 6 W of monochromatic light of wavelength 600 nm, normally onto a perfectly absorbing surface. The force it exerts is",
    ("2 &times; 10<sup>&minus;8</sup> N", 2), [("4 &times; 10<sup>&minus;8</sup> N", 4), ("1 &times; 10<sup>&minus;8</sup> N", 1), ("6 &times; 10<sup>&minus;8</sup> N", 6)],
    "Photon momentum p = E/c, so the rate of momentum delivered is P/c = 6/(3 &times; 10<sup>8</sup>) = 2 &times; 10<sup>&minus;8</sup> N. The wavelength is irrelevant to the force.",
    "A perfectly reflecting surface would double it to 4 &times; 10<sup>&minus;8</sup> N because the momentum change is 2p.",
    lambda: 6/3e8*1e8),
 MC(D, "The work function of a metal is 2.0 eV. Photons of energy 3.5 eV release electrons of maximum kinetic energy 1.5 eV. If the frequency of the light is doubled, the maximum kinetic energy of the electrons becomes",
    ("5.0 eV", 5.0), [("3.0 eV", 3.0), ("1.5 eV", 1.5), ("7.0 eV", 7.0)],
    "Doubling the frequency doubles the photon energy to 7.0 eV. K<sub>max</sub> = 7.0 &minus; 2.0 = 5.0 eV.",
    "It is the photon energy, not the kinetic energy, that doubles; K<sub>max</sub> = h&nu; &minus; &phi; is not proportional to &nu;.",
    lambda: 2*3.5 - (3.5 - 1.5)),
 MC(D, "According to Bohr's quantisation, the de Broglie wavelength of the electron in the third orbit of a hydrogen atom (radius of first orbit 0.529 &Aring;) is",
    ("9.98 &Aring;", 9.98), [("3.32 &Aring;", 3.32), ("29.9 &Aring;", 29.9), ("4.99 &Aring;", 4.99)],
    "r<sub>3</sub> = 9 &times; 0.529 = 4.76 &Aring;. The orbit holds a whole number of wavelengths: 2&pi;r = n&lambda;, so &lambda; = 2&pi;(4.76)/3 = 9.98 &Aring; (= 3 &times; 3.32 &Aring;, three times the ground-state value).",
    "Orbit radius grows as n<sup>2</sup> but &lambda; only as n, because the speed falls as 1/n.",
    lambda: 2*math.pi*0.529*3**2/3),
 NU(D, "Light of wavelength 248 nm falls on a metal of work function 3.0 eV. The de Broglie wavelength of the fastest photoelectron, in &Aring; to the nearest integer, is "
       "(hc = 1240 eV nm, h = 6.63 &times; 10<sup>&minus;34</sup> J s, m<sub>e</sub> = 9.11 &times; 10<sup>&minus;31</sup> kg, 1 eV = 1.6 &times; 10<sup>&minus;19</sup> J)",
    9, "Photon energy = 1240/248 = 5.0 eV, K<sub>max</sub> = 2.0 eV = 3.2 &times; 10<sup>&minus;19</sup> J. &lambda; = h/&radic;(2mK) = 6.63&times;10<sup>&minus;34</sup>/&radic;(2 &times; 9.11&times;10<sup>&minus;31</sup> &times; 3.2&times;10<sup>&minus;19</sup>) = 8.7 &times; 10<sup>&minus;10</sup> m &asymp; 9 &Aring;.",
    "Convert eV to joules before using h in SI. Quick check: &lambda;(&Aring;) = 12.27/&radic;K(eV) = 8.7.",
    lambda: 12.27/math.sqrt(1240/248 - 3.0), tol=0.5),
]

# ================================================================ Wave Optics ===
W = 'Wave Optics'
ITEMS += [
 MC(W, "In a Young's double-slit experiment a thin transparent film of refractive index 1.5 is placed over one slit and the central bright fringe moves to the position of the 5th bright fringe. "
       "If &lambda; = 600 nm, the thickness of the film is",
    ("6 &mu;m", 6.0), [("3 &mu;m", 3.0), ("12 &mu;m", 12.0), ("4 &mu;m", 4.0)],
    "Extra optical path (n &minus; 1)t must equal five wavelengths: 0.5 t = 5 &times; 0.6 &mu;m, so t = 6 &mu;m.",
    "The film adds (n &minus; 1)t, not nt, to the optical path; using nt would give 2 &mu;m.",
    lambda: 5*0.6/(1.5 - 1)),
 MC(W, "Two coherent sources with slit widths in the ratio 4 : 1 produce interference. The ratio of the maximum to minimum intensity in the pattern is",
    ("9", 9), [("25", 25), ("3", 3), ("1.67", 1.667)],
    "Intensity &prop; slit width, so I<sub>1</sub>/I<sub>2</sub> = 4 and the amplitude ratio is 2 : 1. I<sub>max</sub>/I<sub>min</sub> = (2 + 1)<sup>2</sup>/(2 &minus; 1)<sup>2</sup> = 9.",
    "25 arises if the width ratio is wrongly used as the amplitude ratio; amplitude is the square root of intensity.",
    lambda: ((4**0.5 + 1)/(4**0.5 - 1))**2),
 MC(W, "A single slit of width 0.2 mm is illuminated by light of wavelength 500 nm and the pattern is viewed on a screen 2 m away. The width of the central maximum is",
    ("10 mm", 10), [("5 mm", 5), ("20 mm", 20), ("2.5 mm", 2.5)],
    "Central maximum extends between the first minima at y = &lambda;D/a each side: width = 2&lambda;D/a = 2 &times; 500 &times; 10<sup>&minus;9</sup> &times; 2/0.2 &times; 10<sup>&minus;3</sup> = 10 mm.",
    "5 mm is the half-width; the central maximum is twice as wide as any secondary maximum.",
    lambda: 2*500e-9*2/0.2e-3*1e3),
 MC(W, "Unpolarised light of intensity I<sub>0</sub> passes through three polarisers in succession whose pass directions are at 0&deg;, 30&deg; and 60&deg; to a fixed direction. The emerging intensity is",
    ("9I<sub>0</sub>/32", 9/32), [("I<sub>0</sub>/8", 1/8), ("3I<sub>0</sub>/16", 3/16), ("3I<sub>0</sub>/8", 3/8)],
    "After the first polariser I<sub>0</sub>/2. Each next one multiplies by cos<sup>2</sup>(30&deg;) = 3/4 (the relative angle), so I = (I<sub>0</sub>/2)(3/4)(3/4) = 9I<sub>0</sub>/32.",
    "Malus's law uses the angle between successive pass directions (30&deg;), not the angle to the first (60&deg; for the last).",
    lambda: 0.5*math.cos(math.radians(30))**2*math.cos(math.radians(30))**2),
 MC(W, "Unpolarised light is incident on a transparent material at the polarising angle and the refracted ray makes an angle of 30&deg; with the normal. The refractive index of the material is",
    ("1.73", 1.732), [("1.50", 1.5), ("1.41", 1.414), ("2.00", 2.0)],
    "At the Brewster angle the reflected and refracted rays are perpendicular, so i + r = 90&deg;, i = 60&deg;. n = tan i = tan 60&deg; = &radic;3 = 1.73.",
    "Use i + r = 90&deg; to get i = 60&deg;; the refracted angle alone is not the polarising angle. (Check: Snell gives sin 60&deg;/sin 30&deg; = 1.73 as well.)",
    lambda: math.tan(math.radians(90 - 30))),
 NU(W, "In a Young's double-slit experiment the fringe width is 1 mm. The distance, in micrometres, between the 5th bright fringe and the 3rd dark fringe on the same side of the central maximum is",
    2500, "Position of the m-th bright fringe = m&beta; = 5 mm. The n-th dark fringe is at (n &minus; 1/2)&beta;: for n = 3, 2.5 mm. Separation = 2.5 mm = 2500 &mu;m.",
    "The third dark fringe is at 2.5&beta; (not 3&beta;); dark fringes sit midway between bright ones.",
    lambda: (5 - (3 - 0.5))*1e-3*1e6, tol=1),
]

# ========================================================= Current Electricity ===
CE = 'Current Electricity'
ITEMS += [
 MC(CE, "In a meter bridge a 15 &Omega; resistance is in the left gap and an unknown resistance X in the right gap. The null point is found 40 cm from the left end. The value of X is",
    ("22.5 &Omega;", 22.5), [("10 &Omega;", 10.0), ("15 &Omega;", 15.0), ("25 &Omega;", 25.0)],
    "Balance: R/X = l/(100 &minus; l) = 40/60, so X = 15 &times; 60/40 = 22.5 &Omega;.",
    "The left-hand resistance is in the ratio with the left length; swapping gives 10 &Omega;.",
    lambda: 15*(100 - 40)/40),
 MC(CE, "A potentiometer wire of length 5 m and resistance 10 &Omega; is connected in series with a 5 &Omega; resistor and a 3 V battery of negligible internal resistance. "
       "A cell is balanced at 2.5 m from the end of the wire. The emf of the cell is",
    ("1.0 V", 1.0), [("1.2 V", 1.2), ("0.8 V", 0.8), ("2.0 V", 2.0)],
    "Current = 3/(10 + 5) = 0.2 A; potential drop on the wire = 0.2 &times; 10 = 2 V over 5 m, i.e. 0.4 V m<sup>&minus;1</sup>. Emf = 0.4 &times; 2.5 = 1.0 V.",
    "The wire gets only 2 V of the 3 V: the 5 &Omega; series resistor takes 1 V. Using 3 V/5 m = 0.6 V m<sup>&minus;1</sup> gives 1.5 V.",
    lambda: (3/(10 + 5))*10/5*2.5),
 MC(CE, "Two cells, of emf 4 V and 2 V and internal resistance 1 &Omega; each, are connected in parallel (like poles together) across an external resistance of 2.5 &Omega;. The current in the external resistance is",
    ("1.0 A", 1.0), [("0.33 A", 0.33), ("2.0 A", 2.0), ("1.5 A", 1.5)],
    "Millman / equivalent cell: V = (4/1 + 2/1)/(1/1 + 1/1 + 1/2.5) = 6/2.4 = 2.5 V across the load. I = 2.5/2.5 = 1.0 A.",
    "If the cells were connected with opposite poles together the equivalent emf would fall to 1 V and the current to 0.33 A.",
    lambda: ((4 + 2)/2/(0.5 + 2.5))),
 MC(CE, "A copper wire of cross-section 1 mm<sup>2</sup> carries a current of 2 A (free-electron density 8.5 &times; 10<sup>28</sup> m<sup>&minus;3</sup>). The same wire is drawn out uniformly to twice its length "
        "and carries the same current. The drift speed is now closest to",
    ("2.9 &times; 10<sup>&minus;4</sup> m s<sup>&minus;1</sup>", 2.94), [("1.5 &times; 10<sup>&minus;4</sup> m s<sup>&minus;1</sup>", 1.47), ("0.74 &times; 10<sup>&minus;4</sup> m s<sup>&minus;1</sup>", 0.735), ("5.9 &times; 10<sup>&minus;4</sup> m s<sup>&minus;1</sup>", 5.88)],
    "v<sub>d</sub> = I/(nAe). Volume is constant, so doubling the length halves the area to 0.5 mm<sup>2</sup>. v<sub>d</sub> = 2/(8.5&times;10<sup>28</sup> &times; 0.5&times;10<sup>&minus;6</sup> &times; 1.6&times;10<sup>&minus;19</sup>) = 2.9 &times; 10<sup>&minus;4</sup> m s<sup>&minus;1</sup>.",
    "Stretching doubles the length but halves the area; the speed depends on the area, not the length.",
    lambda: 2/(8.5e28*0.5e-6*1.6e-19)*1e4),
 NU(CE, "Three identical cells, each of emf 6 V and internal resistance 3 &Omega;, are connected in parallel. A variable resistor R is connected across the combination and adjusted for maximum power. "
        "The maximum power in R, in watts, is",
    9, "Parallel combination: E = 6 V, r = 3/3 = 1 &Omega;. Power in R is greatest when R = r = 1 &Omega;: P<sub>max</sub> = E<sup>2</sup>/4r = 36/4 = 9 W.",
    "Cells in parallel keep the emf but divide the internal resistance; maximum power is transferred when R equals the equivalent internal resistance.",
    lambda: max((6/(R + 1))**2*R for R in [i/1000 for i in range(1, 20000)]), tol=0.01),
]

# ================================================================ Oscillations ===
OS = 'Oscillations'
ITEMS += [
 MC(OS, "A block of mass 0.6 kg is attached to two springs of force constants 200 N m<sup>&minus;1</sup> and 300 N m<sup>&minus;1</sup> joined end to end (in series). The time period of oscillation is closest to",
    ("0.44 s", 0.444), [("0.22 s", 0.218), ("0.31 s", 0.314), ("0.63 s", 0.628)],
    "Springs in series: k = k<sub>1</sub>k<sub>2</sub>/(k<sub>1</sub> + k<sub>2</sub>) = 200 &times; 300/500 = 120 N m<sup>&minus;1</sup>. T = 2&pi;&radic;(m/k) = 2&pi;&radic;(0.6/120) = 0.444 s.",
    "Parallel springs would add (k = 500) and give 0.22 s; in series they are softer, so the period is longer.",
    lambda: 2*math.pi*math.sqrt(0.6/(1/(1/200 + 1/300)))),
 MC(OS, "A particle executes simple harmonic motion with amplitude 10 cm. At what displacement from the mean position is its kinetic energy three times its potential energy?",
    ("5 cm", 5), [("7.07 cm", 7.07), ("8.66 cm", 8.66), ("2.5 cm", 2.5)],
    "K = &frac12;k(A<sup>2</sup> &minus; x<sup>2</sup>), U = &frac12;kx<sup>2</sup>. K = 3U gives A<sup>2</sup> &minus; x<sup>2</sup> = 3x<sup>2</sup>, so x = A/2 = 5 cm.",
    "x = A/&radic;2 is where K = U; 8.66 cm is where U = 3K.",
    lambda: math.sqrt(10**2/(1 + 3))),
 MC(OS, "A simple pendulum has a time period of 2.0 s on the ground. It is suspended in a lift that accelerates upward at g/3. Its period is",
    ("1.73 s", 1.732), [("2.31 s", 2.309), ("1.50 s", 1.5), ("2.00 s", 2.0)],
    "Effective gravity g' = g + g/3 = 4g/3. T = 2&pi;&radic;(l/g') = 2.0/&radic;(4/3) = 1.73 s.",
    "Upward acceleration increases the effective g and shortens the period; free fall would make the period infinite.",
    lambda: 2*math.sqrt(1/((10 + 10/3)/10))),
 NU(OS, "A particle in SHM has speed 0.4 m s<sup>&minus;1</sup> when it is 3 cm from the mean position; its amplitude is 5 cm. Its maximum acceleration, in m s<sup>&minus;2</sup>, is",
    5, "v = &omega;&radic;(A<sup>2</sup> &minus; x<sup>2</sup>) = &omega; &times; 4 cm = 0.4 so &omega; = 10 rad s<sup>&minus;1</sup>. a<sub>max</sub> = &omega;<sup>2</sup>A = 100 &times; 0.05 = 5 m s<sup>&minus;2</sup>.",
    "Convert the centimetres to metres; a<sub>max</sub> is at the extreme, where the speed is zero.",
    lambda: (0.4/math.sqrt(0.05**2 - 0.03**2))**2*0.05, tol=0.01),
 MC(OS, "Two simple harmonic motions along the same line, x<sub>1</sub> = 3 sin&omega;t and x<sub>2</sub> = 4 sin(&omega;t + 60&deg;) (in cm), superpose. The amplitude of the resultant motion is",
    ("6.08 cm", 6.083), [("7.00 cm", 7.0), ("5.00 cm", 5.0), ("3.61 cm", 3.606)],
    "A = &radic;(A<sub>1</sub><sup>2</sup> + A<sub>2</sub><sup>2</sup> + 2A<sub>1</sub>A<sub>2</sub> cos&phi;) = &radic;(9 + 16 + 24 &times; 0.5) = &radic;37 = 6.08 cm.",
    "5 cm is for a phase difference of 90&deg;; 7 cm only for 0&deg;.",
    lambda: abs(3 + 4*complex(math.cos(math.radians(60)), math.sin(math.radians(60))))),
]

# ================================== Units, Dimensions, Errors and Experimental Skills ===
UD = 'Units, Dimensions, Errors and Experimental Skills'
ITEMS += [
 MC(UD, "The density of a solid cylinder is computed from its mass m, radius r and length h as &rho; = m/(&pi;r<sup>2</sup>h). The percentage errors in m, r and h are 1.5%, 1% and 2%. The maximum percentage error in &rho; is",
    ("5.5%", 5.5), [("4.5%", 4.5), ("3.5%", 3.5), ("6.5%", 6.5)],
    "For a product or quotient the relative errors add, each multiplied by its power: &Delta;&rho;/&rho; = &Delta;m/m + 2&Delta;r/r + &Delta;h/h = 1.5 + 2 + 2 = 5.5%.",
    "The radius is squared, so its error counts twice; errors never subtract in the maximum-error estimate.",
    lambda: 1.5 + 2*1 + 2),
 MC(UD, "The quantity &epsilon;<sub>0</sub> L (&Delta;V/&Delta;t), where &epsilon;<sub>0</sub> is the permittivity of free space, L a length, &Delta;V a potential difference and &Delta;t a time interval, has the dimensions of",
    ("electric current", None), ["electric charge", "electric potential", "electrical resistance"],
    "&epsilon;<sub>0</sub>L has dimensions of capacitance (C = &epsilon;<sub>0</sub>A/d &rarr; &epsilon;<sub>0</sub>L), and C&Delta;V is a charge. Charge per time is current.",
    "&epsilon;<sub>0</sub> times a length is a capacitance; capacitance times voltage is charge, and dividing by time gives current.", None),
 MC(UD, "A vernier callipers has 20 divisions on the vernier equal to 19 main scale divisions of 1 mm each, and it has a positive zero error of 2 vernier divisions. "
        "A reading shows a main scale reading of 24 mm with the 7th vernier division in coincidence. The corrected length is",
    ("24.25 mm", 24.25), [("24.45 mm", 24.45), ("24.35 mm", 24.35), ("24.15 mm", 24.15)],
    "Least count = 1 mm &minus; 19/20 mm = 0.05 mm. Reading = 24 + 7 &times; 0.05 = 24.35 mm. Zero error = +2 &times; 0.05 = +0.10 mm. Corrected = 24.35 &minus; 0.10 = 24.25 mm.",
    "A positive zero error is subtracted; adding it gives 24.45 mm.",
    lambda: 24 + 7*(1 - 19/20) - 2*(1 - 19/20)),
 MC(UD, "A screw gauge of pitch 0.5 mm has 50 divisions on its circular scale. With the jaws closed the 47th division of the circular scale is in line with the reference line (a negative zero error of 3 divisions). "
        "A wire gives a main scale reading of 2.5 mm and a circular scale reading of 32 divisions. Its diameter is",
    ("2.85 mm", 2.85), [("2.79 mm", 2.79), ("2.82 mm", 2.82), ("2.88 mm", 2.88)],
    "Least count = 0.5/50 = 0.01 mm. Observed = 2.5 + 32 &times; 0.01 = 2.82 mm. Zero error = &minus;3 &times; 0.01 = &minus;0.03 mm. Corrected = 2.82 &minus; (&minus;0.03) = 2.85 mm.",
    "A negative zero error is added back (subtracting a negative); subtracting 0.03 gives 2.79 mm.",
    lambda: 2.5 + 0.01*(32 + 3)),
 NU(UD, "A physical quantity is given by P = x<sup>2</sup>y<sup>1/2</sup>/z<sup>3</sup>. If the percentage errors in x, y and z are 1%, 4% and 2% respectively, the maximum percentage error in P is",
    10, "&Delta;P/P = 2(1%) + &frac12;(4%) + 3(2%) = 2 + 2 + 6 = 10%.",
    "Powers multiply the percentage errors, and the exponent's sign is ignored (denominator errors add).",
    lambda: sum(abs(p)*e for p, e in [(2, 1), (0.5, 4), (-3, 2)]), tol=0.01),
]

# ================================================================ Laws of Motion ===
LM = 'Laws of Motion'
ITEMS += [
 MC(LM, "A block of mass 2 kg rests on a block of mass 4 kg which lies on a smooth horizontal table. The coefficient of friction between the blocks is 0.3. "
       "The largest horizontal force that can be applied to the lower block without the upper one slipping is (g = 10 m s<sup>&minus;2</sup>)",
    ("18 N", 18), [("6 N", 6), ("12 N", 12), ("30 N", 30)],
    "The upper block can be accelerated only by friction: a<sub>max</sub> = &mu;g = 3 m s<sup>&minus;2</sup>. The pair moves together: F = (2 + 4)(3) = 18 N.",
    "6 N is the limiting friction itself; the force is needed for both blocks.",
    lambda: (2 + 4)*0.3*10),
 MC(LM, "A block slides down a rough incline of angle 37&deg; (take sin 37&deg; = 0.6, cos 37&deg; = 0.8) with coefficient of kinetic friction 0.5. Starting from rest, it covers 4 m along the incline in (g = 10 m s<sup>&minus;2</sup>)",
    ("2 s", 2.0), [("1.4 s", 1.41), ("2.8 s", 2.83), ("1 s", 1.0)],
    "a = g(sin&theta; &minus; &mu; cos&theta;) = 10(0.6 &minus; 0.4) = 2 m s<sup>&minus;2</sup>. s = &frac12;at<sup>2</sup> gives t = &radic;(2 &times; 4/2) = 2 s.",
    "Without friction a = 6 and t = 1.15 s; friction removes &mu;g cos&theta; = 4 m s<sup>&minus;2</sup>.",
    lambda: math.sqrt(2*4/(10*(0.6 - 0.5*0.8)))),
 MC(LM, "A car moves on a circular road of radius 90 m banked at an angle &theta; with tan&theta; = 1/4. The coefficient of friction is 0.5. The maximum safe speed is closest to (g = 10 m s<sup>&minus;2</sup>)",
    ("27.8 m s<sup>&minus;1</sup>", 27.8), [("15 m s<sup>&minus;1</sup>", 15.0), ("30 m s<sup>&minus;1</sup>", 30.0), ("21.2 m s<sup>&minus;1</sup>", 21.2)],
    "v<sub>max</sub><sup>2</sup> = rg(&mu; + tan&theta;)/(1 &minus; &mu; tan&theta;) = 900(0.75)/(0.875) = 771, so v = 27.8 m s<sup>&minus;1</sup>. "
    "(15 m s<sup>&minus;1</sup> is the speed with no friction, &radic;(rg tan&theta;).)",
    "The denominator (1 &minus; &mu; tan&theta;) is easily dropped, giving 30 m s<sup>&minus;1</sup>.",
    lambda: math.sqrt(90*10*(0.5 + 0.25)/(1 - 0.5*0.25))),
 MC(LM, "A person of mass 50 kg stands on a weighing machine in a lift that is moving upward and slowing down at 2 m s<sup>&minus;2</sup>. The machine reads (g = 10 m s<sup>&minus;2</sup>)",
    ("40 kg", 40), [("60 kg", 60), ("50 kg", 50), ("30 kg", 30)],
    "Slowing while moving up means acceleration downward, a = 2. N = m(g &minus; a) = 50 &times; 8 = 400 N, which reads as 40 kg.",
    "'Moving up' does not decide the sign: the direction of acceleration does.",
    lambda: 50*(10 - 2)/10),
 NU(LM, "A block of mass 10 kg lies on a rough horizontal floor with &mu;<sub>s</sub> = 0.5. It is pushed by a force F directed 37&deg; below the horizontal (cos 37&deg; = 0.8, sin 37&deg; = 0.6). "
        "The minimum value of F, in newtons, that just starts it moving is (g = 10 m s<sup>&minus;2</sup>)",
    100, "N = mg + F sin37&deg; and F cos37&deg; = &mu;N: 0.8F = 0.5(100 + 0.6F), so 0.5F = 50 and F = 100 N.",
    "A downward push increases the normal reaction; ignoring that gives F = 62.5 N.",
    lambda: 0.5*10*10/(0.8 - 0.5*0.6), tol=0.01),
]

# ===================================================== Mechanical Properties of Fluids ===
MF = 'Mechanical Properties of Fluids'
ITEMS += [
 MC(MF, "A steel ball of radius 1 mm and density 8000 kg m<sup>&minus;3</sup> falls steadily in glycerine (density 1260 kg m<sup>&minus;3</sup>, viscosity 0.8 Pa s). Its terminal speed is closest to (g = 10 m s<sup>&minus;2</sup>)",
    ("1.87 cm s<sup>&minus;1</sup>", 1.87), [("3.7 cm s<sup>&minus;1</sup>", 3.74), ("0.94 cm s<sup>&minus;1</sup>", 0.94), ("18.7 cm s<sup>&minus;1</sup>", 18.7)],
    "At terminal speed weight &minus; buoyancy = 6&pi;&eta;rv: v = 2r<sup>2</sup>(&rho; &minus; &sigma;)g/9&eta; = 2 &times; 10<sup>&minus;6</sup> &times; 6740 &times; 10/(9 &times; 0.8) = 1.87 &times; 10<sup>&minus;2</sup> m s<sup>&minus;1</sup>.",
    "Use (&rho; &minus; &sigma;), not &rho;, and the radius not the diameter; the speed goes as r<sup>2</sup>.",
    lambda: ((4/3)*math.pi*1e-9*(8000 - 1260)*10/(6*math.pi*0.8*1e-3))*100),
 MC(MF, "Eight identical water drops, each of radius 1 mm, coalesce into one large drop. The surface tension of water is 0.07 N m<sup>&minus;1</sup>. The energy released is closest to",
    ("3.5 &mu;J", 3.52), [("7.0 &mu;J", 7.04), ("1.8 &mu;J", 1.76), ("14 &mu;J", 14.1)],
    "Volume conservation: R = 2r. Area decreases from 8 &times; 4&pi;r<sup>2</sup> to 4&pi;(2r)<sup>2</sup>: &Delta;A = 32&pi;r<sup>2</sup> &minus; 16&pi;r<sup>2</sup> = 16&pi;r<sup>2</sup> = 5.03 &times; 10<sup>&minus;5</sup> m<sup>2</sup>. Energy = T&Delta;A = 3.5 &times; 10<sup>&minus;6</sup> J.",
    "Energy is released because the surface area falls; the large drop's radius is 2r, not 8r.",
    lambda: 0.07*(8*4*math.pi*(1e-3)**2 - 4*math.pi*(8**(1/3)*1e-3)**2)*1e6),
 MC(MF, "A tall open tank of height 5 m is full of water. A small hole is made in its side 1.25 m below the free surface. The horizontal distance from the tank at which the jet strikes the ground is (g = 10 m s<sup>&minus;2</sup>)",
    ("4.33 m", 4.33), [("5.00 m", 5.0), ("3.50 m", 3.5), ("2.50 m", 2.5)],
    "Efflux speed v = &radic;(2gh) = &radic;(25) = 5 m s<sup>&minus;1</sup>. The hole is 5 &minus; 1.25 = 3.75 m above the ground: t = &radic;(2 &times; 3.75/10) = 0.866 s. Range = vt = 4.33 m. (Range = 2&radic;(h(H &minus; h)).)",
    "Depth below the surface fixes the speed, height above ground fixes the fall time: they are different lengths.",
    lambda: 2*math.sqrt(1.25*(5 - 1.25))),
 MC(MF, "A glass capillary of radius 0.5 mm is dipped vertically in water (surface tension 0.072 N m<sup>&minus;1</sup>, angle of contact zero). The tube is then tilted to 60&deg; from the vertical. "
        "The length of water column in the tube is closest to (&rho; = 1000 kg m<sup>&minus;3</sup>, g = 10 m s<sup>&minus;2</sup>)",
    ("5.76 cm", 5.76), [("2.88 cm", 2.88), ("3.33 cm", 3.33), ("1.44 cm", 1.44)],
    "Vertical rise h = 2T/(r&rho;g) = 2 &times; 0.072/(5 &times; 10<sup>&minus;4</sup> &times; 10<sup>4</sup>) = 2.88 cm. In a tilted tube the vertical height is unchanged, so the length along it is h/cos60&deg; = 5.76 cm.",
    "The vertical height of the column stays fixed; only the length along the tube grows.",
    lambda: 2*0.072/(0.5e-3*1000*10)/math.cos(math.radians(60))*100),
 NU(MF, "A wooden block of volume 200 cm<sup>3</sup> and density 600 kg m<sup>&minus;3</sup> floats in water. The mass of the lead piece that must be placed on top so that the block is just fully submerged is, in grams (g = 10 m s<sup>&minus;2</sup>), ",
    80, "Fully submerged, buoyancy = &rho;<sub>w</sub>Vg = 2 N. Block weight = 0.6 &times; 10<sup>3</sup> &times; 2 &times; 10<sup>&minus;4</sup> &times; 10 = 1.2 N. Extra weight needed = 0.8 N, i.e. a mass of 80 g.",
    "The lead rests on the block (not submerged), so it adds only its weight, not its own buoyancy.",
    lambda: (1000 - 600)*200e-6*1000, tol=0.01),
]

# =============================================================== Gravitation ===
GR = 'Gravitation'
ITEMS += [
 MC(GR, "A satellite of mass 500 kg moves in a circular orbit of radius 2R about the Earth (R = 6400 km, g = 10 m s<sup>&minus;2</sup> at the surface). It is shifted to an orbit of radius 3R. The increase in its total energy is closest to",
    ("2.67 &times; 10<sup>9</sup> J", 2.667), [("5.33 &times; 10<sup>9</sup> J", 5.333), ("1.07 &times; 10<sup>9</sup> J", 1.067), ("1.60 &times; 10<sup>9</sup> J", 1.6)],
    "Total energy E = &minus;GMm/2r, GM = gR<sup>2</sup>. &Delta;E = (GMm/2)(1/2R &minus; 1/3R) = GMm/12R = mgR/12 = 500 &times; 10 &times; 6.4 &times; 10<sup>6</sup>/12 = 2.67 &times; 10<sup>9</sup> J.",
    "The potential energy rises by twice as much (5.33 &times; 10<sup>9</sup> J) but the kinetic energy falls; the total change is half of the PE change.",
    lambda: 500*(6.4e6)**2*10/2*(1/(2*6.4e6) - 1/(3*6.4e6))/1e9),
 MC(GR, "At what depth below the Earth's surface is the acceleration due to gravity equal to its value at a height R/2 above the surface? (R = 6400 km)",
    ("3556 km", 3556), [("3200 km", 3200), ("2844 km", 2844), ("4267 km", 4267)],
    "At height R/2: g' = g(R/(R + R/2))<sup>2</sup> = 4g/9. At depth d: g' = g(1 &minus; d/R). So 1 &minus; d/R = 4/9 and d = 5R/9 = 3556 km.",
    "Inside the Earth g falls linearly with depth, outside as the inverse square: they are different laws.",
    lambda: (1 - 4/9)*6400),
 MC(GR, "A planet has mass 8 times and radius 2 times that of the Earth. Taking the Earth's escape velocity as 11.2 km s<sup>&minus;1</sup>, the escape velocity from this planet is",
    ("22.4 km s<sup>&minus;1</sup>", 22.4), [("11.2 km s<sup>&minus;1</sup>", 11.2), ("44.8 km s<sup>&minus;1</sup>", 44.8), ("31.7 km s<sup>&minus;1</sup>", 31.7)],
    "v<sub>e</sub> = &radic;(2GM/R) &prop; &radic;(M/R) = &radic;(8/2) = 2, so v<sub>e</sub> = 22.4 km s<sup>&minus;1</sup>.",
    "Mass and radius enter under a square root: 8/2 = 4 gives a factor 2, not 4.",
    lambda: 11.2*math.sqrt(8/2)),
 MC(GR, "A comet moves in an elliptical orbit about the Sun with perihelion distance 0.6 AU and aphelion distance 34.4 AU. Its time period is closest to",
    ("73 years", 73.2), [("17.5 years", 17.5), ("35 years", 35.0), ("150 years", 150.0)],
    "Semi-major axis a = (0.6 + 34.4)/2 = 17.5 AU. Kepler's third law with the Earth as reference: T<sup>2</sup> = a<sup>3</sup> (years, AU), T = 17.5<sup>1.5</sup> = 73 years.",
    "Use the semi-major axis (half the sum), not the aphelion distance or the mean of T's; 17.5 is a distance, not a time.",
    lambda: ((0.6 + 34.4)/2)**1.5),
 NU(GR, "A satellite revolves in a circular orbit at a height equal to the Earth's radius R = 6.4 &times; 10<sup>6</sup> m. Taking g = 10 m s<sup>&minus;2</sup> at the surface, its time period in minutes, to the nearest integer, is",
    237, "Orbit radius 2R. GM = gR<sup>2</sup>. T = 2&pi;&radic;((2R)<sup>3</sup>/GM) = 2&pi;&radic;(8R/g) = 2&pi;&radic;(8 &times; 6.4 &times; 10<sup>6</sup>/10) = 2&pi;(2263) = 1.42 &times; 10<sup>4</sup> s = 237 min.",
    "The radius in Kepler's law is measured from the Earth's centre: 2R, not R.",
    lambda: 2*math.pi*math.sqrt((2*6.4e6)**3/(10*(6.4e6)**2))/60, tol=1),
]

# ======================================================= Electromagnetic Induction ===
EM = 'Electromagnetic Induction'
ITEMS += [
 MC(EM, "A metal rod of length 50 cm rotates about one end in a plane perpendicular to a uniform magnetic field of 0.4 T, making 300 revolutions per minute. The emf induced between its ends is closest to",
    ("1.57 V", 1.571), [("3.14 V", 3.142), ("0.79 V", 0.785), ("15.7 V", 15.71)],
    "&omega; = 2&pi; &times; 300/60 = 31.4 rad s<sup>&minus;1</sup>. &epsilon; = &frac12;B&omega;L<sup>2</sup> = 0.5 &times; 0.4 &times; 31.4 &times; 0.25 = 1.57 V.",
    "The speed varies along the rod from 0 to &omega;L, giving the average &frac12;&omega;L; using &omega;L gives twice the correct emf.",
    lambda: 0.4*math.pi*(300/60)*0.5**2),
 MC(EM, "A coil of 100 turns and area 20 cm<sup>2</sup> and total resistance 10 &Omega; lies with its plane perpendicular to a uniform field of 0.5 T. It is turned through 180&deg;. The charge that flows through the coil is",
    ("0.02 C", 0.02), [("0.01 C", 0.01), ("0.04 C", 0.04), ("0.2 C", 0.2)],
    "Flux changes from +NBA to &minus;NBA, so &Delta;&Phi; = 2NBA = 2 &times; 100 &times; 0.5 &times; 2 &times; 10<sup>&minus;3</sup> = 0.2 Wb. q = &Delta;&Phi;/R = 0.2/10 = 0.02 C.",
    "A half-turn reverses the flux, so the change is twice the initial flux, not equal to it; the charge does not depend on how fast it is turned.",
    lambda: 100*0.5*20e-4*(1 - (-1))/10),
 MC(EM, "A coil of inductance 2 H and resistance 10 &Omega; is connected across a 20 V battery of negligible internal resistance at t = 0. The current at t = 0.2 s is closest to",
    ("1.26 A", 1.264), [("2.00 A", 2.0), ("0.74 A", 0.736), ("1.73 A", 1.729)],
    "I = (E/R)(1 &minus; e<sup>&minus;Rt/L</sup>) with &tau; = L/R = 0.2 s: I = 2(1 &minus; e<sup>&minus;1</sup>) = 2 &times; 0.632 = 1.26 A.",
    "At t = &tau; the current has reached 63% of its final value, not 37%; 0.74 A is the decay value.",
    lambda: 20/10*(1 - math.exp(-10*0.2/2))),
 MC(EM, "A conducting rod of length 0.5 m slides at a constant speed of 4 m s<sup>&minus;1</sup> on two parallel rails connected by a 2 &Omega; resistor, in a uniform field of 0.2 T perpendicular to the plane. The external force needed to keep it moving uniformly is",
    ("0.02 N", 0.02), [("0.2 N", 0.2), ("0.04 N", 0.04), ("0.002 N", 0.002)],
    "&epsilon; = Blv = 0.2 &times; 0.5 &times; 4 = 0.4 V; I = 0.2 A; magnetic force = BIl = 0.2 &times; 0.2 &times; 0.5 = 0.02 N. (F = B<sup>2</sup>l<sup>2</sup>v/R.) The external force balances it; power = Fv = 0.08 W = I<sup>2</sup>R.",
    "The force depends on B<sup>2</sup> and l<sup>2</sup>; using B l v/R without the second B l gives the current instead.",
    lambda: (0.2*0.5)**2*4/2),
 NU(EM, "A circular coil of 5 turns and area 0.02 m<sup>2</sup> and resistance 4 &Omega; is placed with its plane perpendicular to a magnetic field that increases uniformly from 0.1 T to 0.5 T in 0.1 s. "
        "The current in the coil, in mA, is",
    100, "&epsilon; = N&Delta;&Phi;/&Delta;t = 5 &times; 0.02 &times; 0.4/0.1 = 0.4 V. I = &epsilon;/R = 0.4/4 = 0.1 A = 100 mA.",
    "Include the number of turns, and express the answer in milliamperes.",
    lambda: 5*0.02*(0.5 - 0.1)/0.1/4*1000, tol=0.01),
]

# ===================================================================== Nuclei ===
NC = 'Nuclei'
ITEMS += [
 MC(NC, "Radioactive samples A and B contain equal numbers of nuclei at t = 0; their half-lives are 2 h and 4 h respectively. After 8 h the ratio of the activity of A to that of B is",
    ("1/2", 0.5), [("1/4", 0.25), ("2", 2.0), ("1/8", 0.125)],
    "After 8 h: N<sub>A</sub> = N<sub>0</sub>/2<sup>4</sup>, N<sub>B</sub> = N<sub>0</sub>/2<sup>2</sup>, so N<sub>A</sub>/N<sub>B</sub> = 1/4. Activity = &lambda;N and &lambda;<sub>A</sub> = 2&lambda;<sub>B</sub>, so A<sub>A</sub>/A<sub>B</sub> = 2 &times; 1/4 = 1/2.",
    "The ratio of numbers (1/4) is not the ratio of activities; the shorter-lived sample has the larger decay constant.",
    lambda: (math.log(2)/2*math.exp(-math.log(2)/2*8))/(math.log(2)/4*math.exp(-math.log(2)/4*8))),
 MC(NC, "Using the masses m(<sup>2</sup>H) = 2.0141 u, m(<sup>3</sup>H) = 3.0160 u, m(<sup>4</sup>He) = 4.0026 u and m(n) = 1.0087 u, the energy released in the fusion <sup>2</sup>H + <sup>3</sup>H &rarr; <sup>4</sup>He + n is closest to (1 u = 931.5 MeV c<sup>&minus;2</sup>)",
    ("17.5 MeV", 17.5), [("8.8 MeV", 8.8), ("35 MeV", 35.0), ("3.5 MeV", 3.5)],
    "Mass lost = (2.0141 + 3.0160) &minus; (4.0026 + 1.0087) = 5.0301 &minus; 5.0113 = 0.0188 u. Q = 0.0188 &times; 931.5 = 17.5 MeV.",
    "Include the neutron's mass among the products; nuclear masses here are given as atomic-mass-unit values so the electrons cancel.",
    lambda: ((2.0141 + 3.0160) - (4.0026 + 1.0087))*931.5),
 MC(NC, "The radius of the <sup>27</sup>Al nucleus is 3.6 fm. Using R = R<sub>0</sub>A<sup>1/3</sup>, the radius of the <sup>125</sup>Te nucleus is",
    ("6.0 fm", 6.0), [("16.7 fm", 16.7), ("8.3 fm", 8.3), ("4.8 fm", 4.8)],
    "R &prop; A<sup>1/3</sup>: R<sub>Te</sub> = 3.6 &times; (125/27)<sup>1/3</sup> = 3.6 &times; 5/3 = 6.0 fm.",
    "The radius scales as the cube root; a ratio of A (4.63) overshoots enormously.",
    lambda: 3.6*(125/27)**(1/3)),
 NU(NC, "The activity of a radioactive sample decreases by 87.5% in 45 minutes. Its half-life, in minutes, is",
    15, "Remaining fraction 12.5% = 1/8 = (1/2)<sup>3</sup>, so three half-lives = 45 min and T<sub>1/2</sub> = 15 min.",
    "'Decreases by 87.5%' leaves 12.5%, which is 1/8, not 7/8.",
    lambda: 45*math.log(2)/math.log(1/(1 - 0.875)), tol=0.01),
]

# ================================================== Moving Charges and Magnetism ===
MG = 'Moving Charges and Magnetism'
ITEMS += [
 MC(MG, "A proton moves with speed 2 &times; 10<sup>6</sup> m s<sup>&minus;1</sup> at 60&deg; to a uniform magnetic field of 0.1 T. The pitch of its helical path is closest to (m<sub>p</sub> = 1.67 &times; 10<sup>&minus;27</sup> kg, e = 1.6 &times; 10<sup>&minus;19</sup> C)",
    ("0.66 m", 0.656), [("1.31 m", 1.313), ("0.18 m", 0.181), ("1.13 m", 1.135)],
    "The parallel component v cos60&deg; = 10<sup>6</sup> m s<sup>&minus;1</sup> advances the particle; the period is T = 2&pi;m/eB = 6.56 &times; 10<sup>&minus;7</sup> s. Pitch = v<sub>&#8741;</sub>T = 0.656 m.",
    "Pitch uses the component along B (cos); the radius uses the perpendicular component (sin): 0.18 m is the radius.",
    lambda: 2*math.pi*1.67e-27*2e6*math.cos(math.radians(60))/(1.6e-19*0.1)),
 MC(MG, "A wire carrying 5 A is bent into a semicircular arc of radius 10 cm, and long straight leads are attached to its two ends along lines that pass through the centre of the arc. "
        "The magnetic field at the centre of the arc is closest to",
    ("15.7 &mu;T", 15.71), [("7.85 &mu;T", 7.854), ("31.4 &mu;T", 31.42), ("62.8 &mu;T", 62.83)],
    "A straight lead pointing at the centre has dl parallel to r, so dl &times; r = 0 and it contributes no field. The semicircle is half of a full loop: B = &mu;<sub>0</sub>I/4R = 4&pi; &times; 10<sup>&minus;7</sup> &times; 5/(4 &times; 0.1) = 1.57 &times; 10<sup>&minus;5</sup> T.",
    "A full loop gives &mu;<sub>0</sub>I/2R = 31.4 &mu;T; half of it is 15.7 &mu;T. Leads that point at the centre add nothing.",
    lambda: 4e-7*math.pi*5/(4*0.1)*1e6),
 MC(MG, "A galvanometer of resistance 50 &Omega; gives full-scale deflection for 2 mA. To convert it into an ammeter reading up to 0.5 A, the shunt resistance connected across it must be closest to",
    ("0.20 &Omega;", 0.2008), [("0.10 &Omega;", 0.1), ("2.0 &Omega;", 2.0), ("25 &Omega;", 25.0)],
    "The shunt must carry I &minus; I<sub>g</sub> = 498 mA at the same potential difference I<sub>g</sub>G = 0.1 V: S = 0.1/0.498 = 0.2008 &Omega; &asymp; 0.20 &Omega;.",
    "The shunt carries the excess current, not the full current: S = I<sub>g</sub>G/(I &minus; I<sub>g</sub>).",
    lambda: 0.002*50/(0.5 - 0.002)),
 NU(MG, "Two long straight parallel wires 10 cm apart carry currents of 5 A and 8 A in the same direction. The force per unit length between them, in micronewtons per metre, is (&mu;<sub>0</sub> = 4&pi; &times; 10<sup>&minus;7</sup> T m A<sup>&minus;1</sup>)",
    80, "f = &mu;<sub>0</sub>I<sub>1</sub>I<sub>2</sub>/2&pi;d = 2 &times; 10<sup>&minus;7</sup> &times; 40/0.1 = 8 &times; 10<sup>&minus;5</sup> N m<sup>&minus;1</sup> = 80 &mu;N m<sup>&minus;1</sup> (attractive, as the currents are parallel).",
    "Convert the distance to metres and the result to micronewtons.",
    lambda: 4e-7*math.pi*5*8/(2*math.pi*0.1)*1e6, tol=0.1),
]

# =================================================================== Kinematics ===
KN = 'Kinematics'
ITEMS += [
 MC(KN, "A projectile has a horizontal range of 80 m and is launched at 53&deg; to the horizontal (tan 53&deg; = 4/3). Its maximum height is closest to",
    ("26.7 m", 26.67), [("40 m", 40.0), ("60 m", 60.0), ("20 m", 20.0)],
    "H = u<sup>2</sup>sin<sup>2</sup>&theta;/2g and R = 2u<sup>2</sup>sin&theta;cos&theta;/g, so H/R = tan&theta;/4. H = 80 &times; (4/3)/4 = 26.7 m.",
    "H/R = (tan&theta;)/4: for 45&deg; the height is a quarter of the range; here the steeper angle gives more.",
    lambda: (lambda th: (lambda u2: u2*math.sin(th)**2/20)(80*10/math.sin(2*th)))(math.atan(4/3))),
 MC(KN, "A boat can move at 5 m s<sup>&minus;1</sup> in still water. It crosses a river 200 m wide flowing at 3 m s<sup>&minus;1</sup>, steering so as to reach the point directly opposite its starting point. The time taken is",
    ("50 s", 50), [("40 s", 40), ("66.7 s", 66.67), ("100 s", 100)],
    "To go straight across the boat must cancel the drift: 5 sin&theta; = 3. The cross-stream speed is &radic;(25 &minus; 9) = 4 m s<sup>&minus;1</sup>, so t = 200/4 = 50 s.",
    "40 s is the minimum crossing time (heading straight across), but then the boat drifts 120 m downstream.",
    lambda: 200/math.sqrt(5**2 - 3**2)),
 MC(KN, "A particle starting from rest with uniform acceleration covers 25 m in the 3rd second of its motion. The distance it covers in the 6th second is",
    ("55 m", 55), [("50 m", 50), ("60 m", 60), ("45 m", 45)],
    "From rest, s<sub>n</sub> = a(2n &minus; 1)/2. For n = 3: 2.5a = 25, so a = 10 m s<sup>&minus;2</sup>. For n = 6: 5.5 &times; 10 = 55 m.",
    "Distances in successive seconds from rest go as 1 : 3 : 5 : 7 : 9 : 11, so the sixth is 11/5 of the third.",
    lambda: 10*(6 - 0.5)),
 NU(KN, "Rain falls vertically at 6 m s<sup>&minus;1</sup>. A man runs along level ground at 8 m s<sup>&minus;1</sup>. The angle (in degrees, nearest integer) that his umbrella must make with the vertical is",
    53, "In the man's frame the rain has velocity components 6 down and 8 backwards. tan&theta; = 8/6 = 4/3, so &theta; = 53&deg; to the vertical, tilted forward.",
    "The angle is measured from the vertical; tan&theta; is (man's speed)/(rain speed).",
    lambda: math.degrees(math.atan(8/6)), tol=0.5),
]

# ====================================================================== Atoms ===
AT = 'Atoms'
ITEMS += [
 MC(AT, "In the hydrogen spectrum, the ratio of the longest wavelength in the Lyman series to the shortest wavelength in the Balmer series is",
    ("1/3", 1/3), [("3", 3.0), ("5.4", 5.4), ("1/5.4", 1/5.4)],
    "Longest Lyman (n = 2 &rarr; 1): 1/&lambda; = R(1 &minus; 1/4) = 3R/4, &lambda; = 4/3R. Shortest Balmer (&infin; &rarr; 2): 1/&lambda; = R/4, &lambda; = 4/R. Ratio = (4/3)/4 = 1/3.",
    "'Longest' means smallest energy gap (adjacent levels), 'shortest' means the series limit.",
    lambda: (1/(1 - 1/4))/(1/(1/4))),
 MC(AT, "The energy needed to remove the electron from a Li<sup>2+</sup> ion that is in its first excited state (n = 2) is closest to (ground-state energy of hydrogen = &minus;13.6 eV)",
    ("30.6 eV", 30.6), [("122.4 eV", 122.4), ("13.6 eV", 13.6), ("68.0 eV", 68.0)],
    "E<sub>n</sub> = &minus;13.6Z<sup>2</sup>/n<sup>2</sup> eV = &minus;13.6 &times; 9/4 = &minus;30.6 eV. Ionisation energy from n = 2 is 30.6 eV.",
    "122.4 eV is the ground-state ionisation energy of Li<sup>2+</sup> (Z<sup>2</sup> &times; 13.6).",
    lambda: 13.6*3**2/2**2),
 MC(AT, "Hydrogen atoms in the ground state absorb photons of energy 12.75 eV. The number of different spectral lines the gas can then emit is",
    ("6", 6), [("3", 3), ("10", 10), ("4", 4)],
    "13.6(1 &minus; 1/n<sup>2</sup>) = 12.75 gives n = 4. From n = 4 the number of possible transitions is n(n &minus; 1)/2 = 6.",
    "Count transitions between every pair of levels (including 4 &rarr; 2, 3 &rarr; 1 and so on), not only those ending at the ground state.",
    lambda: (lambda n: n*(n - 1)//2)(round(1/math.sqrt(1 - 12.75/13.6)))),
 NU(AT, "The electron in the n = 2 orbit of a hydrogen atom revolves with a speed of 1.095 &times; 10<sup>6</sup> m s<sup>&minus;1</sup> in an orbit of radius 2.116 &times; 10<sup>&minus;10</sup> m. The equivalent current, in &mu;A to the nearest integer, is (e = 1.6 &times; 10<sup>&minus;19</sup> C)",
    132, "Frequency f = v/2&pi;r = 1.095&times;10<sup>6</sup>/(2&pi; &times; 2.116&times;10<sup>&minus;10</sup>) = 8.24 &times; 10<sup>14</sup> Hz. I = ef = 1.6 &times; 10<sup>&minus;19</sup> &times; 8.24 &times; 10<sup>14</sup> = 1.32 &times; 10<sup>&minus;4</sup> A = 132 &mu;A.",
    "The current is charge per revolution times revolutions per second; the circumference is 2&pi;r, not &pi;r.",
    lambda: 1.6e-19*(6.58e15/2**3)*1e6, tol=2),
]

# ========================================================= Mechanical Properties of Solids ===
SO = 'Mechanical Properties of Solids'
ITEMS += [
 MC(SO, "A steel wire of length 2 m and diameter 1 mm supports a load of 10 kg (Y = 2 &times; 10<sup>11</sup> N m<sup>&minus;2</sup>, g = 10 m s<sup>&minus;2</sup>). The elongation is closest to",
    ("1.27 mm", 1.273), [("0.64 mm", 0.637), ("2.55 mm", 2.546), ("5.1 mm", 5.093)],
    "&Delta;L = FL/AY = 100 &times; 2/(&pi;(0.5 &times; 10<sup>&minus;3</sup>)<sup>2</sup> &times; 2 &times; 10<sup>11</sup>) = 200/(1.571 &times; 10<sup>5</sup>) = 1.27 &times; 10<sup>&minus;3</sup> m.",
    "The area uses the radius (0.5 mm); using the diameter in place of the radius shrinks the elongation to a quarter.",
    lambda: 100*2/(math.pi*(0.5e-3)**2*2e11)*1e3),
 MC(SO, "A steel rod is clamped rigidly at both ends and heated through 50 &deg;C. The thermal stress developed is closest to (&alpha; = 1.2 &times; 10<sup>&minus;5</sup> &deg;C<sup>&minus;1</sup>, Y = 2 &times; 10<sup>11</sup> N m<sup>&minus;2</sup>)",
    ("120 MPa", 120), [("60 MPa", 60), ("240 MPa", 240), ("12 MPa", 12)],
    "Clamping prevents expansion, so the strain is &alpha;&Delta;T = 6 &times; 10<sup>&minus;4</sup>. Stress = Y &times; strain = 2 &times; 10<sup>11</sup> &times; 6 &times; 10<sup>&minus;4</sup> = 1.2 &times; 10<sup>8</sup> Pa.",
    "The stress is independent of the rod's length and cross-section.",
    lambda: 2e11*1.2e-5*50/1e6),
 MC(SO, "A wire of length 1 m and area of cross-section 1 mm<sup>2</sup> (Y = 2 &times; 10<sup>11</sup> N m<sup>&minus;2</sup>) is stretched by 1 mm. The elastic energy stored is",
    ("0.1 J", 0.1), [("0.2 J", 0.2), ("0.05 J", 0.05), ("1.0 J", 1.0)],
    "Force = YA&Delta;L/L = 2 &times; 10<sup>11</sup> &times; 10<sup>&minus;6</sup> &times; 10<sup>&minus;3</sup> = 200 N. Energy = &frac12;F&Delta;L = &frac12; &times; 200 &times; 10<sup>&minus;3</sup> = 0.1 J.",
    "The energy is &frac12;F&Delta;L, not F&Delta;L, because the force grows from zero.",
    lambda: 0.5*2e11*1e-6*(1e-3)**2/1.0),
 NU(SO, "A steel sphere sinks to a depth of 4 km in the ocean (density 1000 kg m<sup>&minus;3</sup>, g = 10 m s<sup>&minus;2</sup>). The bulk modulus of steel is taken as 2 &times; 10<sup>9</sup> Pa in this problem. "
        "The percentage decrease in its volume (ignore atmospheric pressure) is",
    2, "Pressure = &rho;gh = 1000 &times; 10 &times; 4000 = 4 &times; 10<sup>7</sup> Pa. &Delta;V/V = P/B = 4 &times; 10<sup>7</sup>/2 &times; 10<sup>9</sup> = 0.02 = 2%.",
    "Convert kilometres to metres; the answer is requested as a percentage.",
    lambda: 1000*10*4000/2e9*100, tol=0.01),
]

# ============================================================ Electromagnetic Waves ===
EW = 'Electromagnetic Waves'
ITEMS += [
 MC(EW, "A 100 W point source radiates uniformly in all directions. The amplitude of the electric field of the wave at a distance of 2 m is closest to (&epsilon;<sub>0</sub> = 8.85 &times; 10<sup>&minus;12</sup> F m<sup>&minus;1</sup>, c = 3 &times; 10<sup>8</sup> m s<sup>&minus;1</sup>)",
    ("38.7 V m<sup>&minus;1</sup>", 38.7), [("27.4 V m<sup>&minus;1</sup>", 27.4), ("54.7 V m<sup>&minus;1</sup>", 54.7), ("12.2 V m<sup>&minus;1</sup>", 12.2)],
    "I = P/4&pi;r<sup>2</sup> = 100/(4&pi; &times; 4) = 1.99 W m<sup>&minus;2</sup>. I = &frac12;&epsilon;<sub>0</sub>cE<sub>0</sub><sup>2</sup>, so E<sub>0</sub> = &radic;(2I/&epsilon;<sub>0</sub>c) = &radic;(3.98/2.655 &times; 10<sup>&minus;3</sup>) = 38.7 V m<sup>&minus;1</sup>.",
    "The &frac12; comes from averaging sin<sup>2</sup>: 27.4 V m<sup>&minus;1</sup> is the rms value E<sub>0</sub>/&radic;2.",
    lambda: math.sqrt(2*(100/(4*math.pi*2**2))/(8.85e-12*3e8))),
 MC(EW, "An electromagnetic wave of frequency 5 &times; 10<sup>14</sup> Hz travels in a medium of relative permittivity 4 and relative permeability 1. Its wavelength in the medium is",
    ("300 nm", 300), [("600 nm", 600), ("150 nm", 150), ("1200 nm", 1200)],
    "Speed v = c/&radic;(&mu;<sub>r</sub>&epsilon;<sub>r</sub>) = c/2 = 1.5 &times; 10<sup>8</sup> m s<sup>&minus;1</sup>. &lambda; = v/f = 1.5 &times; 10<sup>8</sup>/5 &times; 10<sup>14</sup> = 300 nm. (In vacuum 600 nm.)",
    "The frequency is unchanged on entering a medium; the speed and wavelength are divided by the refractive index.",
    lambda: 3e8/math.sqrt(4*1)/5e14*1e9),
 MC(EW, "Sunlight of intensity 600 W m<sup>&minus;2</sup> falls normally on a perfectly reflecting plate of area 2 m<sup>2</sup>. The force exerted on the plate is (c = 3 &times; 10<sup>8</sup> m s<sup>&minus;1</sup>)",
    ("8 &mu;N", 8), [("4 &mu;N", 4), ("16 &mu;N", 16), ("2 &mu;N", 2)],
    "Radiation pressure on a perfect reflector = 2I/c = 1200/(3 &times; 10<sup>8</sup>) = 4 &times; 10<sup>&minus;6</sup> N m<sup>&minus;2</sup>. Force = 4 &times; 10<sup>&minus;6</sup> &times; 2 = 8 &mu;N.",
    "A perfect absorber gives I/c (4 &mu;N here); reflection doubles the momentum change.",
    lambda: 2*600*2/3e8*1e6),
 NU(EW, "The electric field between the plates of a capacitor of plate area 5 &times; 10<sup>&minus;3</sup> m<sup>2</sup> changes at the uniform rate 10<sup>12</sup> V m<sup>&minus;1</sup> s<sup>&minus;1</sup>. "
        "The displacement current, in mA to the nearest integer, is (&epsilon;<sub>0</sub> = 8.85 &times; 10<sup>&minus;12</sup> F m<sup>&minus;1</sup>)",
    44, "I<sub>d</sub> = &epsilon;<sub>0</sub> d&Phi;<sub>E</sub>/dt = &epsilon;<sub>0</sub>A dE/dt = 8.85 &times; 10<sup>&minus;12</sup> &times; 5 &times; 10<sup>&minus;3</sup> &times; 10<sup>12</sup> = 4.4 &times; 10<sup>&minus;2</sup> A = 44 mA.",
    "I<sub>d</sub> uses the rate of change of electric flux; a steady field gives none.",
    lambda: 8.85e-12*5e-3*1e12*1000, tol=1),
]

# ========================================================== Work, Energy and Power ===
WE = 'Work, Energy and Power'
ITEMS += [
 MC(WE, "A block of mass 2 kg is pulled 5 m up a rough incline of angle 37&deg; by a force of 30 N parallel to the incline. The coefficient of friction is 0.25 (sin 37&deg; = 0.6, cos 37&deg; = 0.8, g = 10 m s<sup>&minus;2</sup>). Starting from rest, its kinetic energy after 5 m is",
    ("70 J", 70), [("150 J", 150), ("100 J", 100), ("50 J", 50)],
    "Opposing forces: mg sin&theta; = 12 N and friction &mu;mg cos&theta; = 0.25 &times; 16 = 4 N. Net force up = 30 &minus; 12 &minus; 4 = 14 N. Work&ndash;energy: K = 14 &times; 5 = 70 J.",
    "The work of the 30 N force (150 J) is not the kinetic energy: gravity and friction take away 80 J.",
    lambda: (30 - 2*10*0.6 - 0.25*2*10*0.8)*5),
 MC(WE, "A particle moves along the x-axis under a force F = (4x<sup>2</sup> &minus; 3x + 2) N, x in metres. The work done by the force in moving it from x = 1 m to x = 3 m is closest to",
    ("26.7 J", 26.67), [("22.0 J", 22.0), ("30.7 J", 30.67), ("18.0 J", 18.0)],
    "W = &int;<sub>1</sub><sup>3</sup>(4x<sup>2</sup> &minus; 3x + 2)dx = [4x<sup>3</sup>/3 &minus; 3x<sup>2</sup>/2 + 2x]<sub>1</sub><sup>3</sup> = (36 &minus; 13.5 + 6) &minus; (4/3 &minus; 1.5 + 2) = 28.5 &minus; 1.83 = 26.7 J.",
    "Subtract the value at the lower limit; evaluating only at x = 3 gives 28.5 J.",
    lambda: sum((4*x*x - 3*x + 2)*0.0001 for x in [1 + 0.0001*(i + 0.5) for i in range(20000)])),
 MC(WE, "A pump lifts 600 kg of water per minute from a well 20 m deep and delivers it with a speed of 5 m s<sup>&minus;1</sup>. The power of the pump (100% efficient) is (g = 10 m s<sup>&minus;2</sup>)",
    ("2125 W", 2125), [("2000 W", 2000), ("2400 W", 2400), ("1500 W", 1500)],
    "Per second: m = 10 kg. Potential energy gain = 10 &times; 10 &times; 20 = 2000 J; kinetic energy = &frac12; &times; 10 &times; 25 = 125 J. Power = 2125 W.",
    "Both the lift (mgh) and the kinetic energy given to the water count.",
    lambda: (600*10*20 + 0.5*600*5**2)/60),
 NU(WE, "A particle of mass 1 kg is moving in a vertical circle of radius 1 m on a light string, with a speed of 8 m s<sup>&minus;1</sup> at the lowest point. The tension in the string at the highest point, in newtons, is (g = 10 m s<sup>&minus;2</sup>)",
    14, "Energy: v<sub>top</sub><sup>2</sup> = v<sub>bottom</sub><sup>2</sup> &minus; 4gR = 64 &minus; 40 = 24. At the top T + mg = mv<sup>2</sup>/R: T = 24 &minus; 10 = 14 N.",
    "At the top both tension and weight point toward the centre, so T = mv<sup>2</sup>/R &minus; mg.",
    lambda: (lambda v2: v2/1.0 - 10)(8**2 - 2*10*2*1.0), tol=0.01),
]

# =========================================================== Kinetic Theory of Gases ===
KT = 'Kinetic Theory of Gases'
ITEMS += [
 MC(KT, "The r.m.s. speed of hydrogen molecules at 300 K equals the r.m.s. speed of oxygen molecules at a temperature of (molar masses 2 and 32)",
    ("4800 K", 4800), [("600 K", 600), ("1200 K", 1200), ("19200 K", 19200)],
    "v<sub>rms</sub> = &radic;(3RT/M). Equal speeds mean T/M equal: T<sub>O</sub> = 300 &times; 32/2 = 4800 K.",
    "The heavier molecule needs the higher temperature: T &prop; M, so multiply by 16, not 4.",
    lambda: 300*32/2),
 MC(KT, "A vessel contains 1 mole of a monatomic and 2 moles of a rigid diatomic ideal gas at 300 K. The total internal energy is closest to (R = 8.31 J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>)",
    ("16.2 kJ", 16.2), [("18.7 kJ", 18.7), ("11.2 kJ", 11.2), ("24.9 kJ", 24.9)],
    "U = (3/2)RT per mole of monatomic gas and (5/2)RT per mole of rigid diatomic: U = (1.5 + 2 &times; 2.5)RT = 6.5 &times; 8.31 &times; 300 = 16.2 kJ.",
    "Count the degrees of freedom of each species: 3 for monatomic, 5 for rigid diatomic (no vibration at 300 K).",
    lambda: (1*3/2 + 2*5/2)*8.31*300/1000),
 NU(KT, "The mean free path of gas molecules of diameter 3.5 &times; 10<sup>&minus;10</sup> m at 300 K and 1.0 &times; 10<sup>5</sup> Pa, in nanometres to the nearest integer, is (k<sub>B</sub> = 1.38 &times; 10<sup>&minus;23</sup> J K<sup>&minus;1</sup>)",
    76, "&lambda; = k<sub>B</sub>T/(&radic;2 &pi;d<sup>2</sup>p) = (1.38&times;10<sup>&minus;23</sup> &times; 300)/(1.414 &times; 3.142 &times; 1.225&times;10<sup>&minus;19</sup> &times; 10<sup>5</sup>) = 7.6 &times; 10<sup>&minus;8</sup> m = 76 nm.",
    "The factor &radic;2 accounts for the motion of the other molecules; d is the diameter (not the radius).",
    lambda: 1.38e-23*300/(math.sqrt(2)*math.pi*(3.5e-10)**2*1e5)*1e9, tol=1),
]

# ================================================================ Waves and Sound ===
WA = 'Waves and Sound'
ITEMS += [
 MC(WA, "A source emitting 500 Hz moves towards a stationary observer at 30 m s<sup>&minus;1</sup>, while the observer moves away from the source at 10 m s<sup>&minus;1</sup> (along the same line). "
       "The speed of sound is 330 m s<sup>&minus;1</sup>. The frequency heard is closest to",
    ("533 Hz", 533.3), [("550 Hz", 550.0), ("517 Hz", 516.7), ("567 Hz", 566.7)],
    "f' = f(v &minus; v<sub>o</sub>)/(v &minus; v<sub>s</sub>) with the observer receding (numerator reduced) and the source approaching (denominator reduced): f' = 500 &times; 320/300 = 533 Hz.",
    "Source and observer motions enter separately; 550 Hz ignores the observer's motion and 567 Hz has the observer approaching.",
    lambda: 500*(330 - 10)/(330 - 30)),
 MC(WA, "A tuning fork A of frequency 256 Hz gives 4 beats per second with another fork B. When B is loaded with a little wax, the beat frequency falls to 2 per second. The frequency of B was",
    ("260 Hz", 260), [("252 Hz", 252), ("258 Hz", 258), ("264 Hz", 264)],
    "B was 256 &plusmn; 4 = 260 or 252 Hz. Loading lowers the frequency of B. If B were 252 Hz it would drop further from 256 and the beats would increase; if 260 Hz it moves toward 256 and the beats fall. So B = 260 Hz.",
    "Loading a fork lowers its frequency; filing raises it. The direction of the beat change settles the sign.",
    lambda: [f for f in (252, 260) if abs(256 - (f - 1)) < abs(256 - f)][0]),
 NU(WA, "A point source produces a sound intensity level of 80 dB at a distance of 2 m. Two such identical sources placed at the same point are heard at 20 m. The intensity level in dB (nearest integer) is "
        "(reference intensity 10<sup>&minus;12</sup> W m<sup>&minus;2</sup>)",
    63, "Intensity falls as 1/r<sup>2</sup>: at 20 m each source gives 1/100 of the intensity at 2 m, i.e. 80 &minus; 20 = 60 dB (10<sup>&minus;6</sup> W m<sup>&minus;2</sup>). Two sources double the intensity: +10 log 2 = +3 dB, giving 63 dB.",
    "Intensities add, decibels do not: doubling the intensity adds 3 dB, not doubles the level.",
    lambda: 10*math.log10(2*1e-12*10**(80/10)/100/1e-12), tol=0.5),
]

# ========================================================== Alternating Current ===
AC = 'Alternating Current'
ITEMS += [
 MC(AC, "A series LCR circuit with R = 30 &Omega;, L = 0.2 H and C = 62.5 &mu;F is connected to a 200 V (r.m.s.) source of angular frequency 400 rad s<sup>&minus;1</sup>. The average power dissipated is",
    ("480 W", 480), [("800 W", 800), ("640 W", 640), ("1200 W", 1200)],
    "X<sub>L</sub> = &omega;L = 80 &Omega;, X<sub>C</sub> = 1/&omega;C = 40 &Omega;, Z = &radic;(30<sup>2</sup> + 40<sup>2</sup>) = 50 &Omega;. I<sub>rms</sub> = 4 A. P = I<sup>2</sup>R = 16 &times; 30 = 480 W (= VI cos&phi; with cos&phi; = 0.6).",
    "800 W is V I = 200 &times; 4 (apparent power); only the resistor dissipates power, so multiply by the power factor 0.6.",
    lambda: (200/math.hypot(30, 400*0.2 - 1/(400*62.5e-6)))**2*30),
 MC(AC, "The current in a circuit is i = 4 + 3 sin&omega;t (in amperes). Its r.m.s. value is",
    ("4.53 A", 4.53), [("5.00 A", 5.0), ("7.00 A", 7.0), ("4.00 A", 4.0)],
    "i<sub>rms</sub><sup>2</sup> = mean of (4 + 3 sin&omega;t)<sup>2</sup> = 16 + 0 + 9/2 = 20.5, so i<sub>rms</sub> = 4.53 A.",
    "The d.c. part and the a.c. part add as squares: &radic;(4<sup>2</sup> + (3/&radic;2)<sup>2</sup>), not 4 + 3/&radic;2.",
    lambda: math.sqrt(sum((4 + 3*math.sin(2*math.pi*k/100000))**2 for k in range(100000))/100000)),
 MC(AC, "A step-down transformer converts 2200 V to 220 V and supplies a load current of 20 A. Its efficiency is 90%. The current drawn from the primary is closest to",
    ("2.22 A", 2.222), [("2.00 A", 2.0), ("2.47 A", 2.469), ("0.20 A", 0.2)],
    "P<sub>out</sub> = 220 &times; 20 = 4400 W. P<sub>in</sub> = 4400/0.9 = 4889 W. I<sub>p</sub> = 4889/2200 = 2.22 A.",
    "Efficiency raises the input power; the ideal-transformer value is 2.00 A.",
    lambda: 220*20/0.9/2200),
]

# ================================================== Centre of Mass and Collisions ===
CM = 'Centre of Mass and Collisions'
ITEMS += [
 MC(CM, "A particle of mass 2 kg moving at 6 m s<sup>&minus;1</sup> collides head-on and elastically with a stationary particle of mass 4 kg. The fraction of its initial kinetic energy transferred to the 4 kg particle is",
    ("8/9", 8/9), [("1/2", 0.5), ("2/3", 2/3), ("1/9", 1/9)],
    "For an elastic head-on collision v<sub>2</sub> = 2m<sub>1</sub>u/(m<sub>1</sub> + m<sub>2</sub>) = 2 &times; 2 &times; 6/6 = 4 m s<sup>&minus;1</sup>. K<sub>2</sub> = &frac12; &times; 4 &times; 16 = 32 J out of &frac12; &times; 2 &times; 36 = 36 J, a fraction 8/9 (= 4m<sub>1</sub>m<sub>2</sub>/(m<sub>1</sub> + m<sub>2</sub>)<sup>2</sup>).",
    "The 2 kg particle rebounds at 2 m s<sup>&minus;1</sup> and keeps 1/9 of its energy.",
    lambda: (lambda v2: 0.5*4*v2**2/(0.5*2*6**2))(2*2*6/(2 + 4))),
 MC(CM, "A boy of mass 60 kg stands at one end of a boat of mass 120 kg and length 3 m floating at rest on still water. He walks to the other end. The boat's displacement relative to the water is",
    ("1.0 m opposite to his walk", 1.0), [("0.5 m opposite to his walk", 0.5), ("2.0 m opposite to his walk", 2.0), ("1.0 m in the direction of his walk", -1.0)],
    "No external horizontal force, so the centre of mass stays fixed: 60x = 120y with x + y = 3 (x = boy's displacement, y = boat's displacement opposite). y = 60 &times; 3/(60 + 120) = 1 m.",
    "The 3 m is the boy's displacement relative to the boat, not relative to the water.",
    lambda: 60*3/(60 + 120)),
]

# ================================================ Thermal Properties and Calorimetry ===
TH = 'Thermal Properties and Calorimetry'
ITEMS += [
 MC(TH, "100 g of ice at &minus;10 &deg;C is added to 200 g of water at 40 &deg;C in an insulated container (c<sub>ice</sub> = 0.5, c<sub>water</sub> = 1 cal g<sup>&minus;1</sup> &deg;C<sup>&minus;1</sup>, L<sub>f</sub> = 80 cal g<sup>&minus;1</sup>). "
       "At equilibrium the mass of ice that remains is",
    ("6.25 g", 6.25), [("0 g", 0.0), ("12.5 g", 12.5), ("100 g", 100.0)],
    "Heat to warm all the ice to 0 &deg;C: 100 &times; 0.5 &times; 10 = 500 cal. Heat released by water cooling to 0 &deg;C: 200 &times; 40 = 8000 cal. Left for melting: 7500 cal, which melts 7500/80 = 93.75 g. Ice remaining = 6.25 g at 0 &deg;C.",
    "Do not assume all the ice melts: compare the heat available with the heat needed (8500 cal) first.",
    lambda: 100 - (200*40 - 100*0.5*10)/80),
 MC(TH, "Two rods of equal area of cross-section and equal length are joined end to end. The thermal conductivity of the first is twice that of the second. The free end of the first is held at 100 &deg;C and "
       "that of the second at 0 &deg;C. In the steady state the temperature of the junction is closest to",
    ("66.7 &deg;C", 66.7), [("50 &deg;C", 50.0), ("33.3 &deg;C", 33.3), ("75 &deg;C", 75.0)],
    "The same heat current flows: k<sub>1</sub>A(100 &minus; T)/L = k<sub>2</sub>A(T &minus; 0)/L, so 2(100 &minus; T) = T and T = 200/3 = 66.7 &deg;C.",
    "The better conductor sustains the smaller temperature drop, so the junction is closer to the first rod's end.",
    lambda: (2*100 + 1*0)/(2 + 1)),
]

# ============================================================ Magnetism and Matter ===
MM = 'Magnetism and Matter'
ITEMS += [
 MC(MM, "At a place the horizontal component of the Earth's magnetic field is 0.3 G and the angle of dip is 60&deg;. The total magnetic field of the Earth there is",
    ("0.6 G", 0.6), [("0.52 G", 0.52), ("0.35 G", 0.35), ("0.3 G", 0.3)],
    "B<sub>H</sub> = B cos&delta;, so B = B<sub>H</sub>/cos60&deg; = 0.3/0.5 = 0.6 G. (The vertical component is B sin&delta; = 0.52 G.)",
    "B<sub>V</sub> = B<sub>H</sub> tan&delta; is the vertical component, not the total.",
    lambda: 0.3/math.cos(math.radians(60))),
]
