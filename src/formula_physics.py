# -*- coding: utf-8 -*-
"""Physics formula cards.  One formula, explained, with a figure and an example."""
from card_lib import F

CH = {}

CH['Ray Optics'] = [
 F("Mirror formula", "1/v + 1/u = 1/f,   f = R/2",
   "The one relation between object distance, image distance and focal length for "
   "any spherical mirror. Measure everything from the pole, and keep one "
   "convention throughout &mdash; f is positive for a concave mirror and negative "
   "for a convex one. The second half, f = R/2, says the focus sits halfway to "
   "the centre of curvature.",
   fig='concave_mirror',
   ex=("An object is 30 cm from a concave mirror of focal length 20 cm. Where is "
       "the image?",
       "1/v = 1/f &minus; 1/u with magnitudes: 1/20 &minus; 1/30 = 1/60.",
       "60 cm in front &mdash; real, inverted and magnified.")),
 F("Magnification, mirror", "m = &minus;v/u = h&prime;/h",
   "How much bigger the image is, and which way up. The minus sign carries the "
   "orientation: m &lt; 0 means inverted, which for a mirror is also the case "
   "where the image is real. |m| &gt; 1 is magnified.",
   ex=("A concave mirror gives an image 60 cm in front of it of an object 30 cm "
       "away. Find m.",
       "m = &minus;v/u = &minus;60/30.",
       "&minus;2 &mdash; twice the size and inverted.")),
 F("Snell's law", "n&#8321; sin i = n&#8322; sin r",
   "The refraction law at any plane boundary. Light entering a denser medium "
   "bends <i>towards</i> the normal. Because n depends on wavelength, violet "
   "bends most &mdash; which is where dispersion comes from.",
   ex=("Light passes from air into glass of n = 1.5 at 30&deg;. Find the angle of "
       "refraction.",
       "sin r = sin30&deg;/1.5 = 0.333.",
       "r &asymp; 19.5&deg;.")),
 F("Apparent depth", "n = real depth / apparent depth;  shift = t(1 &minus; 1/n)",
   "Why a pool looks shallower than it is. The shift is how much the object "
   "appears to rise, and it depends only on the thickness of the medium and its "
   "index &mdash; not on where you stand, provided you look nearly straight down.",
   ex=("A coin lies under 8 cm of water (n = 4/3). How deep does it appear?",
       "apparent = real/n = 8 &divide; (4/3).",
       "6 cm &mdash; it has risen 2 cm.")),
 F("Critical angle", "sin C = n&#8322;/n&#8321;   (denser &rarr; rarer)",
   "The angle of incidence at which the refracted ray would just graze the "
   "surface. Beyond it nothing gets out at all. It exists only going from denser "
   "to rarer, and a larger n means a smaller C.",
   fig='tir',
   ex=("Find the critical angle for glass of n = 1.5 in air.",
       "sin C = 1/1.5 = 0.667.",
       "C &asymp; 41.8&deg;.")),
 F("Refraction at one spherical surface",
   "n&#8322;/v &minus; n&#8321;/u = (n&#8322; &minus; n&#8321;)/R",
   "The building block the lens formula is made from &mdash; apply it once at "
   "each face of a lens and add. R is positive when the centre of curvature is on "
   "the outgoing side.",
   ex=("An object sits 30 cm from a convex glass surface (n = 1.5, R = 10 cm) in "
       "air. Where is the image?",
       "1.5/v &minus; 1/(&minus;30) = 0.5/10 &rArr; 1.5/v = 0.05 &minus; 0.0333.",
       "v = 90 cm inside the glass.")),
 F("Lens maker's formula",
   "1/f = (n &minus; 1)(1/R&#8321; &minus; 1/R&#8322;)",
   "What the focal length depends on: the glass and the two curvatures, nothing "
   "else. In a medium it becomes (n_lens/n_medium &minus; 1), so a convex lens "
   "put in a denser liquid <i>diverges</i>, and one whose index matches the "
   "medium disappears altogether.",
   ex=("An equiconvex lens has R = 20 cm and n = 1.5. Find f.",
       "1/f = 0.5(1/20 &minus; 1/(&minus;20)) = 0.5 &times; 0.1.",
       "f = 20 cm.")),
 F("Thin lens formula", "1/v &minus; 1/u = 1/f;   m = v/u",
   "The lens counterpart of the mirror formula &mdash; note the minus sign, which "
   "the mirror version does not have. Magnification here is v/u with no minus, "
   "and a negative m again means inverted.",
   fig='convex_lens', pyq=[],
   ex=("A 2 cm object is 15 cm from a converging lens of f = 10 cm. Find the "
       "image.",
       "1/v = 1/10 &minus; 1/15 = 1/30, so v = 30 cm; m = 30/15 = 2.",
       "30 cm beyond, real, inverted, 4 cm tall.")),
 F("Power of a lens", "P = 1/f (metres), in dioptre",
   "The reciprocal focal length, so a strong lens has a short f. Powers of lenses "
   "in contact simply add, which is why opticians work in dioptres rather than "
   "centimetres.",
   ex=("A lens of focal length &minus;25 cm. Find its power.",
       "P = 1/(&minus;0.25).",
       "&minus;4 D &mdash; a diverging lens.")),
 F("Lenses in contact", "1/F = 1/f&#8321; + 1/f&#8322; + &hellip;  (P = P&#8321; + P&#8322;)",
   "Two thin lenses touching behave as one whose power is the sum. Separated by a "
   "distance d it becomes P = P&#8321; + P&#8322; &minus; d P&#8321;P&#8322;, "
   "which is how a telescope's tube length enters.",
   ex=("A +10 D lens is placed in contact with a &minus;4 D lens. Find the "
       "combined focal length.",
       "P = 10 &minus; 4 = 6 D, so F = 1/6 m.",
       "F &asymp; 16.7 cm.")),
 F("Silvered lens", "1/F = 2/f_lens + 1/f_mirror",
   "Silver one face of a lens and light passes the lens, reflects, and passes the "
   "lens again &mdash; hence the factor 2. The whole thing then behaves as a "
   "mirror of focal length F.",
   ex=("A lens of f = 20 cm is silvered on a face whose mirror focal length is "
       "15 cm. Find F.",
       "1/F = 2/20 + 1/15 = 0.1 + 0.0667.",
       "F &asymp; 6 cm, behaving as a concave mirror.")),
 F("Prism deviation", "&delta; = i + e &minus; A,   r&#8321; + r&#8322; = A",
   "The ray bends at both faces and the two deviations add. As i is increased "
   "&delta; falls, reaches a minimum, then rises &mdash; so every deviation "
   "except the minimum is produced by two different angles of incidence.",
   fig='prism_deviation',
   ex=("A ray enters a 60&deg; prism at i = 50&deg; and leaves at e = 47&deg;. "
       "Find &delta;.",
       "&delta; = 50 + 47 &minus; 60.",
       "37&deg;.")),
 F("Prism at minimum deviation",
   "n = sin((A + &delta;&#8342;)/2) / sin(A/2)",
   "At minimum deviation the ray passes symmetrically, i = e and "
   "r&#8321; = r&#8322; = A/2. This is the standard way to measure a refractive "
   "index, and the formula only applies at that symmetric setting.",
   ex=("A 60&deg; prism gives minimum deviation 30&deg;. Find n.",
       "n = sin45&deg;/sin30&deg; = 0.7071/0.5.",
       "n = 1.414.")),
 F("Thin prism", "&delta; = (n &minus; 1)A",
   "For a small angle the deviation no longer depends on how the ray entered, "
   "which is what makes thin prisms useful in combination &mdash; the deviations "
   "simply add.",
   ex=("A thin prism of A = 5&deg; and n = 1.6. Find &delta;.",
       "&delta; = 0.6 &times; 5.",
       "3&deg;.")),
 F("Dispersive power", "&omega; = (n_V &minus; n_R)/(n_y &minus; 1)",
   "How much a glass spreads colours relative to how much it deviates them. It is "
   "a property of the material alone, independent of the prism angle, which is "
   "why crown and flint glass can be combined to cancel one effect and keep the "
   "other.",
   ex=("n_V = 1.53, n_R = 1.51, n_y = 1.52. Find &omega;.",
       "&omega; = 0.02/0.52.",
       "&asymp; 0.038.")),
 F("Dispersion without deviation",
   "(n&#8321; &minus; 1)A&#8321; = &minus;(n&#8322; &minus; 1)A&#8322;",
   "Two prisms arranged so the net bending is zero but the colours still separate "
   "&mdash; a direct-vision spectroscope. Setting the sum of the mean deviations "
   "to zero is the whole condition.",
   ex=("A crown prism (n = 1.52) of 6&deg; is to be combined with flint "
       "(n = 1.65) for no deviation. Find the flint angle.",
       "0.52 &times; 6 = 0.65 &times; A&#8322;.",
       "A&#8322; = 4.8&deg;.")),
 F("Deviation without dispersion",
   "&omega;&#8321;&delta;&#8321; + &omega;&#8322;&delta;&#8322; = 0",
   "The opposite arrangement &mdash; an achromatic combination that bends the "
   "light but keeps the colours together. It is why a camera lens is built from "
   "two different glasses cemented together.",
   ex=("Why must the two prisms be of different glass?",
       "With &omega;&#8321; = &omega;&#8322; the condition forces "
       "&delta;&#8321; = &minus;&delta;&#8322;, so the net deviation is zero too.",
       "Different dispersive powers are essential.")),
 F("Simple microscope", "M = 1 + D/f (image at D);  M = D/f (at &infin;)",
   "A single converging lens used inside its focus. D is the least distance of "
   "distinct vision, 25 cm. Which of the two forms applies depends entirely on "
   "where the question puts the image.",
   ex=("A magnifying glass has f = 5 cm. Find M with the image at the near point.",
       "M = 1 + 25/5.",
       "6.")),
 F("Compound microscope",
   "M = (v&#8320;/u&#8320;)(1 + D/f&#8337;);  L &asymp; v&#8320; + f&#8337;",
   "Two stages: the objective makes a real magnified image, the eyepiece "
   "magnifies that. Both focal lengths should be short, and the objective does "
   "the resolving &mdash; no eyepiece can recover detail it never gathered.",
   pyq=['2023-01-29/2/1014'],
   ex=("v&#8320; = 15 cm, u&#8320; = 1 cm, f&#8337; = 5 cm. Find M.",
       "M = 15 &times; (1 + 25/5) = 15 &times; 6.",
       "90.")),
 F("Astronomical telescope",
   "M = f&#8320;/f&#8337;;   L = f&#8320; + f&#8337;",
   "For a distant object you want a long objective and a short eyepiece &mdash; "
   "the opposite of a microscope. In normal adjustment the final image is at "
   "infinity and the tube length is just the sum of the focal lengths.",
   ex=("f&#8320; = 100 cm, f&#8337; = 5 cm. Find M and L.",
       "M = 100/5; L = 100 + 5.",
       "M = 20, L = 105 cm.")),
 F("Telescope, image at D",
   "M = (f&#8320;/f&#8337;)(1 + f&#8337;/D)",
   "The near-point adjustment, which gives slightly more magnification than "
   "normal adjustment at the cost of a shorter tube and a less relaxed eye.",
   ex=("f&#8320; = 60 cm, f&#8337; = 5 cm, D = 25 cm. Find M.",
       "M = 12 &times; (1 + 5/25) = 12 &times; 1.2.",
       "14.4.")),
 F("Displacement method",
   "f = (d&sup2; &minus; x&sup2;)/4d;   size: O = &radic;(I&#8321;I&#8322;)",
   "Fix the object and screen a distance d apart and there are two lens positions "
   "that focus, separated by x. It measures f without needing to locate the "
   "optical centre. The two magnifications multiply to 1, so the object size is "
   "the <i>geometric</i> mean of the two images.",
   ex=("d = 100 cm and the two positions are 40 cm apart. Find f.",
       "f = (10000 &minus; 1600)/400.",
       "21 cm.")),
]

CH['Capacitance'] = [
 F("Definition of capacitance", "C = Q/V",
   "How much charge a conductor pair holds per volt across it. C is fixed by "
   "geometry and the dielectric alone &mdash; it does not depend on Q or V, which "
   "is why doubling the voltage simply doubles the charge.",
   ex=("A capacitor holds 20 &micro;C at 10 V. Find C.",
       "C = Q/V = 20&times;10&#8315;&#8310;/10.",
       "2 &micro;F.")),
 F("Parallel plate capacitor", "C = &epsilon;&#8320;A/d  (K&epsilon;&#8320;A/d with a dielectric)",
   "Bigger plates and a smaller gap give more capacitance. Filling the gap with a "
   "dielectric multiplies it by K, because the induced surface charge cancels part "
   "of the field.",
   fig='capacitor_dielectric',
   ex=("Plates of 100 cm&sup2; are 1 mm apart in air. Find C.",
       "C = 8.85&times;10&#8315;&sup1;&sup2; &times; 0.01 / 10&#8315;&sup3;.",
       "&asymp; 88.5 pF.")),
 F("Dielectric slab partly filling the gap",
   "C = &epsilon;&#8320;A / (d &minus; t + t/K)",
   "A slab of thickness t behaves as though it shortened the gap. Setting "
   "K &rarr; &infin; gives the conducting-slab case C = &epsilon;&#8320;A/(d &minus; t), "
   "and notice that where the slab sits makes no difference.",
   ex=("d = 5 mm, a 3 mm slab of K = 3 is inserted. By what factor does C rise?",
       "New denominator 5 &minus; 3 + 1 = 3 mm against 5 mm.",
       "C rises by 5/3.")),
 F("Series and parallel",
   "series 1/C = &Sigma;1/C&#8341;, Q common;  parallel C = &Sigma;C&#8341;, V common",
   "The opposite of resistors. The consequence that gets examined: in series the "
   "<i>smallest</i> capacitor takes the largest share of the voltage, because they "
   "all carry the same charge.",
   ex=("2 &micro;F and 3 &micro;F in series across 100 V. Find the voltage across "
       "the 2 &micro;F.",
       "C = 1.2 &micro;F, Q = 120 &micro;C, V = 120/2.",
       "60 V.")),
 F("Energy stored", "U = &frac12;CV&sup2; = &frac12;QV = Q&sup2;/2C",
   "Which of the three forms to use depends on what is held fixed. With the "
   "battery connected V is fixed, so use &frac12;CV&sup2;; with it disconnected Q "
   "is fixed, so use Q&sup2;/2C &mdash; and then raising C <i>lowers</i> the energy.",
   ex=("An isolated charged capacitor has a K = 4 slab inserted. What happens to U?",
       "Q fixed and C quadrupled, so U = Q&sup2;/2C falls four times.",
       "It drops to a quarter &mdash; the slab is pulled in.")),
 F("Energy density", "u = &frac12;&epsilon;&#8320;E&sup2;  (&frac12;K&epsilon;&#8320;E&sup2; in a dielectric)",
   "The energy lives in the field between the plates, not on them. This is the "
   "more fundamental statement, and it is what carries over to electromagnetic "
   "waves.",
   ex=("Find the energy density where E = 10&#8309; V/m in air.",
       "u = &frac12; &times; 8.85&times;10&#8315;&sup1;&sup2; &times; 10&#8185;&#8304;.",
       "4.4 J/m&sup3;.")),
 F("Charge redistribution",
   "V = (C&#8321;V&#8321; + C&#8322;V&#8322;)/(C&#8321; + C&#8322;)",
   "Join two charged capacitors and charge flows until the voltages match. The "
   "common voltage is the charge-weighted average &mdash; total charge divided by "
   "total capacitance.",
   ex=("2 &micro;F at 100 V is joined to 3 &micro;F at 50 V. Find the common "
       "voltage.",
       "(200 + 150)/5.",
       "70 V.")),
 F("Energy lost on sharing",
   "&Delta;U = C&#8321;C&#8322;(V&#8321; &minus; V&#8322;)&sup2; / 2(C&#8321; + C&#8322;)",
   "Always positive, and it does not matter how slowly you make the connection. "
   "The energy goes into the resistance of the wires and into radiation; a "
   "question asking whether energy is conserved here is asking whether you know "
   "it is not.",
   ex=("Two identical capacitors, one charged to V and one empty, are joined. What "
       "fraction survives?",
       "Common voltage V/2; final energy &frac14;CV&sup2; against &frac12;CV&sup2;.",
       "Half is lost.")),
 F("Charging and discharging",
   "q = CV(1 &minus; e&#8315;&#7511;&#7523;&#7523;&#7580;);  &tau; = RC",
   "The time constant RC is the time to reach 63% of the final charge, and after "
   "about 5RC it is effectively full. In a steady d.c. circuit no current flows in "
   "a capacitor branch at all, so it can simply be deleted.",
   ex=("R = 1 M&Omega;, C = 2 &micro;F. Find the time to reach 63% charge.",
       "&tau; = RC = 10&#8310; &times; 2&times;10&#8315;&#8310;.",
       "2 s.")),
 F("Force between the plates", "F = Q&sup2;/(2&epsilon;&#8320;A) = &frac12;&epsilon;&#8320;E&sup2;A",
   "The plates attract. Note the factor of a half: a plate sits in the field of "
   "the <i>other</i> plate only, which is half the total field between them.",
   ex=("Why is the force not QE with E the field between the plates?",
       "A plate cannot exert a force on itself; it feels only the other plate's "
       "field, E/2.",
       "F = QE/2, which is Q&sup2;/2&epsilon;&#8320;A.")),
]

CH['Rotational Motion'] = [
 F("Moment of inertia", "I = &Sigma;m&#8341;r&#8341;&sup2; = &int;r&sup2; dm;  I = Mk&sup2;",
   "Rotational inertia depends on how far the mass sits from the axis, not just "
   "how much there is. k is the radius of gyration &mdash; the distance at which "
   "a point mass M would have the same I.",
   ex=("Two discs of equal mass have radii R and 2R. Compare their I about the "
       "axis.",
       "I = &frac12;MR&sup2;, so the ratio is R&sup2; : 4R&sup2;.",
       "1 : 4.")),
 F("Standard moments of inertia",
   "ring MR&sup2; &middot; disc &frac12;MR&sup2; &middot; solid sphere (2/5)MR&sup2; "
   "&middot; shell (2/3)MR&sup2; &middot; rod ML&sup2;/12 about the centre",
   "Worth memorising rather than deriving. The pattern is that the more mass sits "
   "near the rim, the larger the coefficient &mdash; a ring is the extreme.",
   ex=("A rod of mass M, length L, about one end?",
       "Parallel axis: ML&sup2;/12 + M(L/2)&sup2;.",
       "ML&sup2;/3.")),
 F("Parallel axes theorem", "I = I_cm + Md&sup2;",
   "The moment of inertia is least about an axis through the centre of mass, and "
   "grows quadratically as you move away. d is measured from the centre of mass, "
   "not from the previous axis.",
   ex=("Find I of a disc about a tangent in its plane.",
       "About a diameter &frac14;MR&sup2;; shift by R.",
       "5MR&sup2;/4.")),
 F("Perpendicular axes theorem", "I_z = I_x + I_y",
   "Applies only to a flat lamina, with z perpendicular to it. It is how the "
   "moment about a diameter follows from the moment about the central axis.",
   ex=("A disc has I = &frac12;MR&sup2; about its central axis. Find I about a "
       "diameter.",
       "I_x = I_y by symmetry, and I_x + I_y = &frac12;MR&sup2;.",
       "&frac14;MR&sup2;.")),
 F("Torque and angular momentum",
   "&tau; = r &times; F = I&alpha;;  L = I&omega;;  &tau; = dL/dt",
   "The rotational versions of force and momentum. &tau; = I&alpha; holds about a "
   "fixed axis or about the centre of mass &mdash; taking moments about some other "
   "accelerating point needs an extra term.",
   ex=("A torque of 10 N&middot;m acts on a body of I = 2 kg&middot;m&sup2;. Find "
       "&alpha;.",
       "&alpha; = &tau;/I.",
       "5 rad/s&sup2;.")),
 F("Conservation of angular momentum", "I&#8321;&omega;&#8321; = I&#8322;&omega;&#8322;",
   "Holds whenever the net external torque is zero. Kinetic energy need not be "
   "conserved with it: a skater pulling her arms in conserves L and <i>gains</i> "
   "kinetic energy, the extra coming from her muscles.",
   ex=("A disc spinning at &omega; has an identical disc dropped on it. Find the "
       "common speed.",
       "I&omega; = 2I&omega;&prime;.",
       "&omega;/2, and half the kinetic energy is lost.")),
 F("Rotational kinetic energy",
   "K = &frac12;I&omega;&sup2;;  rolling K = &frac12;mv&sup2;(1 + k&sup2;/R&sup2;)",
   "In rolling the energy splits between translation and rotation in the ratio "
   "fixed by k&sup2;/R&sup2;. That single shape factor decides every rolling race.",
   ex=("What fraction of a rolling disc's energy is rotational?",
       "k&sup2;/R&sup2; = &frac12;, so K_rot/K_total = &frac12;/(1+&frac12;).",
       "One third.")),
 F("Rolling without slipping",
   "v = &omega;R;  a = g sin&theta;/(1 + k&sup2;/R&sup2;)",
   "The contact point is instantaneously at rest, so the friction there is static "
   "and does no work. Mass and radius drop out of the acceleration entirely "
   "&mdash; only the shape matters.",
   fig='rolling_incline',
   ex=("A ring and a solid sphere roll down the same incline. Which wins?",
       "a &prop; 1/(1 + k&sup2;/R&sup2;): sphere 1/1.4, ring 1/2.",
       "The sphere.")),
 F("Minimum friction to roll",
   "&mu; &ge; tan&theta; / (1 + R&sup2;/k&sup2;)",
   "Below this the body slips as well as rolls. Note that the required &mu; is "
   "smallest for the shape with the largest k&sup2;/R&sup2; &mdash; a ring is the "
   "easiest to roll without slipping.",
   ex=("Least &mu; for a solid sphere on a 30&deg; incline?",
       "tan30&deg;/(1 + 5/2) = 0.577/3.5.",
       "0.165.")),
 F("Centre of mass", "R_cm = &Sigma;m&#8341;r&#8341; / &Sigma;m&#8341;",
   "Internal forces cannot move it. An exploding shell's fragments fly apart but "
   "their centre of mass carries on along the original parabola.",
   ex=("Masses 2 kg and 3 kg sit at x = 0 and x = 5 m. Where is the centre of mass?",
       "(2&times;0 + 3&times;5)/5.",
       "x = 3 m.")),
]

CH['Semiconductor Electronics'] = [
 F("Mass action law", "n&#8337;n&#8341; = n&#8341;&sup2;",
   "Doping raises one carrier and suppresses the other so that the product stays "
   "fixed at the intrinsic value squared. The material stays electrically neutral "
   "throughout.",
   pyq=['2023-01-31/1/8'],
   ex=("n&#8337; = 10&sup1;&#8313; m&#8315;&sup3; and n&#8341; = 10&sup1;&#8310;. "
       "Find n&#8341; for holes and the type.",
       "n_h = n&#8341;&sup2;/n&#8337; = 10&sup3;&sup2;/10&sup1;&#8313;.",
       "10&sup1;&sup3; m&#8315;&sup3;; n-type.")),
 F("Conductivity", "&sigma; = e(n&#8337;&mu;&#8337; + n&#8341;&mu;&#8341;)",
   "Both carriers conduct, each with its own mobility. Raising the temperature "
   "creates far more carriers than it costs in mobility, so a semiconductor's "
   "resistance <i>falls</i> on heating &mdash; the opposite of a metal.",
   ex=("Why does a thermistor's resistance drop as it warms?",
       "n&#8337; and n&#8341; rise roughly exponentially with T.",
       "The carrier concentration dominates over the mobility loss.")),
 F("Transistor currents and gains",
   "I&#8337; = I&#8342; + I&#8343;;  &alpha; = I&#8343;/I&#8337;;  &beta; = I&#8343;/I&#8342;;  "
   "&beta; = &alpha;/(1 &minus; &alpha;)",
   "&alpha; is always just under 1 and &beta; is in the hundreds. &beta; is "
   "defined as collector over <i>base</i> current at constant V_CE &mdash; "
   "confusing it with &alpha; is the standard slip.",
   ex=("&beta; = 100 and I&#8342; = 20 &micro;A. Find I&#8343; and I&#8337;.",
       "I_c = 2 mA; I_e = 2 + 0.02.",
       "I_c = 2 mA, I_e = 2.02 mA.")),
 F("Amplifier gains",
   "A_V = &beta; R_out/R_in;  A_P = &beta; A_V",
   "The voltage gain is the current gain scaled by the load-to-input resistance "
   "ratio; the power gain multiplies the two. A common-emitter amplifier also "
   "inverts the phase by &pi;.",
   ex=("&beta; = 50, R_out = 5 k&Omega;, R_in = 1 k&Omega;. Find A_V and A_P.",
       "A_V = 50 &times; 5 = 250; A_P = 50 &times; 250.",
       "A_V = 250, A_P = 12500.")),
 F("Rectifier output frequency",
   "half-wave: f_out = f_in;  full-wave: f_out = 2 f_in",
   "A full-wave rectifier inverts the unwanted half instead of discarding it, so "
   "there are two pulses per input cycle. This factor of two is the most-asked "
   "fact about rectifiers.",
   ex=("A full-wave rectifier runs from 50 Hz mains. Find the ripple frequency.",
       "Two pulses per cycle.",
       "100 Hz.")),
 F("Energy gap and wavelength",
   "&lambda;_max = hc/E_g &asymp; 1240/E_g(eV) nm",
   "The longest wavelength a semiconductor can absorb, and the wavelength an LED "
   "of that gap emits. A photodiode only responds to photons above the gap.",
   pyq=['2023-02-01/2/12'],
   ex=("An LED emits at 620 nm. Find its band gap.",
       "E_g = 1240/620.",
       "2 eV.")),
]

CH['Thermodynamics'] = [
 F("First law", "&Delta;Q = &Delta;U + &Delta;W;  &Delta;W = &int;p dV",
   "Heat put in either raises the internal energy or comes out as work. Heat into "
   "the system is positive and work done by the system is positive.",
   ex=("A gas absorbs 200 J and does 80 J of work. Find &Delta;U.",
       "&Delta;U = &Delta;Q &minus; &Delta;W = 200 &minus; 80.",
       "120 J.")),
 F("Internal energy of an ideal gas", "&Delta;U = nC_V&Delta;T  (in every process)",
   "U depends only on temperature, so this holds whatever the path &mdash; not "
   "just at constant volume. That licence solves most numericals in the chapter in "
   "one line.",
   ex=("2 mol of a monatomic gas go from 300 K to 400 K at constant pressure. Find "
       "&Delta;U.",
       "&Delta;U = 2 &times; (3/2)R &times; 100.",
       "&asymp; 2494 J.")),
 F("Mayer's relation and &gamma;", "C_p &minus; C_V = R;  &gamma; = C_p/C_V",
   "At constant pressure the gas must also do expansion work, which is where the "
   "extra R comes from. &gamma; is 5/3 monatomic, 7/5 rigid diatomic, 4/3 "
   "polyatomic.",
   ex=("For a rigid diatomic gas, find C_p.",
       "C_V = (5/2)R, so C_p = (7/2)R.",
       "C_p = 3.5R.")),
 F("Isothermal work", "W = nRT ln(V&#8322;/V&#8321;) = 2.303 nRT log(V&#8322;/V&#8321;)",
   "At constant temperature &Delta;U = 0, so all the heat absorbed comes out as "
   "work. The isotherm is the shallower of the two curves through a point on a "
   "p&ndash;V diagram.",
   ex=("1 mol at 300 K expands isothermally to twice its volume. Find W.",
       "W = 8.314 &times; 300 &times; ln2.",
       "&asymp; 1729 J.")),
 F("Adiabatic relations",
   "pV&#7511; = const;  TV&#7511;&#8315;&sup1; = const;  W = nR(T&#8321;&minus;T&#8322;)/(&gamma;&minus;1)",
   "No heat is exchanged, so the gas does work entirely at the expense of its own "
   "internal energy and cools as it expands. The adiabatic is steeper than the "
   "isotherm by the factor &gamma;.",
   pyq=['2025-04-02/1/37'],
   ex=("A gas with &gamma; = 5/3 expands adiabatically to 8 times its volume. Find "
       "T&#8322;/T&#8321;.",
       "TV&#7511;&#8315;&sup1; constant: (1/8)&sup2;&#8315;&#8323;.",
       "T&#8322; = T&#8321;/4.")),
 F("Carnot efficiency", "&eta; = 1 &minus; T&#8322;/T&#8321;  (kelvin)",
   "The ceiling for any engine between two reservoirs. Both temperatures must be "
   "absolute &mdash; converting &deg;C to K is the single commonest lost mark in "
   "the chapter.",
   fig='carnot_pv',
   ex=("An engine works between 500 K and 300 K. Find its maximum efficiency.",
       "&eta; = 1 &minus; 300/500.",
       "40%.")),
 F("Refrigerator and heat pump",
   "&beta; = Q&#8322;/W = T&#8322;/(T&#8321;&minus;T&#8322;);  COP_pump = &beta; + 1",
   "Run the cycle backwards. &beta; can be far greater than 1, which is not a "
   "violation of anything &mdash; it is a ratio of heat moved to work paid, not an "
   "efficiency.",
   ex=("A fridge keeps 270 K in a 300 K room. Find its maximum &beta;.",
       "&beta; = 270/30.",
       "9.")),
 F("Work in a cycle", "W = area enclosed on the p&ndash;V diagram",
   "Round a closed cycle &Delta;U = 0, so Q = W. The area is positive for a "
   "clockwise loop (an engine) and negative anticlockwise (a refrigerator).",
   ex=("A cycle encloses 200 J on a p&ndash;V diagram, run clockwise. Find the net "
       "heat absorbed.",
       "&Delta;U = 0 round a cycle, so Q = W.",
       "200 J.")),
]

CH['Dual Nature of Matter and Radiation'] = [
 F("Photon energy", "E = h&nu; = hc/&lambda;;  hc = 1240 eV&middot;nm",
   "Light arrives in packets of fixed energy. The 1240 eV&middot;nm form keeps "
   "everything in electronvolts and nanometres, which is how the questions are "
   "always set.",
   ex=("Find the energy of a 400 nm photon.",
       "E = 1240/400.",
       "3.1 eV.")),
 F("Einstein's photoelectric equation",
   "h&nu; = &phi;&#8320; + K_max;  eV&#8320; = K_max",
   "One photon gives all its energy to one electron; the work function is the toll "
   "paid to escape, and what is left is kinetic energy. Emission is instantaneous "
   "and stops below the threshold however bright the light.",
   pyq=['2023-04-13/2/42'],
   ex=("Light of 400 nm falls on a metal of work function 2.0 eV. Find K_max.",
       "3.1 &minus; 2.0.",
       "1.1 eV.")),
 F("Threshold", "&phi;&#8320; = h&nu;&#8320; = hc/&lambda;&#8320;",
   "Below the threshold frequency no electrons come out at all, whatever the "
   "intensity. Raising the intensity raises the photocurrent but never K_max.",
   fig='photoelectric_graph',
   ex=("A metal has &phi;&#8320; = 2.48 eV. Find its threshold wavelength.",
       "&lambda;&#8320; = 1240/2.48.",
       "500 nm.")),
 F("de Broglie wavelength",
   "&lambda; = h/p = h/&radic;(2mK);  &lambda; = 12.27/&radic;V &Aring; for an electron",
   "Every particle has one, but it is measurable only for light particles. For the "
   "same kinetic energy the heavier particle has the shorter wavelength.",
   ex=("Find &lambda; for an electron accelerated through 100 V.",
       "12.27/&radic;100.",
       "1.227 &Aring;.")),
 F("Photon momentum and radiation pressure",
   "p = h/&lambda; = E/c;  pressure = I/c absorbed, 2I/c reflected",
   "A photon has momentum despite zero rest mass. Reflection doubles the pressure "
   "because the momentum change doubles.",
   ex=("Light of intensity 30 W/m&sup2; falls on a perfect mirror. Find the "
       "pressure.",
       "2I/c = 60/3&times;10&#8312;.",
       "2&times;10&#8315;&#8311; Pa.")),
]

CH['Electrostatics'] = [
 F("Coulomb's law", "F = (1/4&pi;&epsilon;&#8320;) q&#8321;q&#8322;/r&sup2;;  1/4&pi;&epsilon;&#8320; = 9&times;10&#8313;",
   "The inverse-square force between point charges, and the starting point for "
   "everything else. In a medium of dielectric constant K the force falls by K.",
   ex=("Two charges of 1 &micro;C sit 3 cm apart in air. Find the force.",
       "F = 9&times;10&#8313; &times; 10&#8315;&#8310; &times; 10&#8315;&#8310; / (0.03)&sup2;.",
       "10 N, repulsive.")),
 F("Electric field", "E = F/q&#8320;;  point charge E = kq/r&sup2;",
   "Force per unit positive test charge. Fields add as vectors, which is what "
   "makes three-charge problems geometric rather than arithmetic.",
   ex=("Find E at 30 cm from a 2 &micro;C charge.",
       "E = 9&times;10&#8313; &times; 2&times;10&#8315;&#8310;/0.09.",
       "2&times;10&#8309; N/C.")),
 F("Gauss's law", "&oint;E&middot;dA = q_enclosed/&epsilon;&#8320;",
   "Always true, but only useful where symmetry makes E constant over the surface. "
   "Charges outside contribute no net flux although they do change E at each point.",
   fig='gauss_sphere',
   ex=("A charge q sits at the centre of a cube. Find the flux through one face.",
       "Total q/&epsilon;&#8320; shared over six faces.",
       "q/6&epsilon;&#8320;.")),
 F("Fields from standard distributions",
   "line &lambda;/2&pi;&epsilon;&#8320;r &middot; sheet &sigma;/2&epsilon;&#8320; "
   "&middot; conductor surface &sigma;/&epsilon;&#8320; &middot; shell kq/r&sup2; "
   "outside, 0 inside",
   "All four follow from Gauss's law with the right surface. Note the factor of "
   "two between a thin sheet and a conductor's surface &mdash; the conductor has "
   "field on one side only.",
   ex=("Find E just outside a conductor carrying &sigma; = 8.85&times;10&#8315;&#8310; C/m&sup2;.",
       "E = &sigma;/&epsilon;&#8320;.",
       "10&#8310; N/C.")),
 F("Electric dipole",
   "p = q(2a);  axial E = 2kp/r&sup3;;  equatorial E = kp/r&sup3;",
   "Two equal and opposite charges a short distance apart, with p pointing from "
   "&minus; to +. The field falls as 1/r&sup3;, faster than a point charge, and "
   "the axial value is twice the equatorial one.",
   fig='dipole_field',
   ex=("A dipole of p = 4&times;10&#8315;&#8313; C&middot;m. Find E on its axis at "
       "10 cm.",
       "2kp/r&sup3; = 2&times;9&times;10&#8313;&times;4&times;10&#8315;&#8313;/10&#8315;&sup3;.",
       "7.2&times;10&#8308; N/C.")),
 F("Dipole in a field", "&tau; = p &times; E;  U = &minus;p&middot;E",
   "A uniform field gives a torque but no net force, so the dipole turns but does "
   "not drift. U is least when p lines up with E, which is the stable position.",
   ex=("p = 2&times;10&#8315;&#8310; C&middot;m at 30&deg; to a 10&#8309; N/C field. "
       "Find the torque.",
       "&tau; = pE sin&theta;.",
       "0.1 N&middot;m.")),
 F("Potential and its relation to the field",
   "V = kq/r;  E = &minus;dV/dr;  W = q(V_A &minus; V_B)",
   "V is a scalar and adds arithmetically, which makes it far easier to work with "
   "than E. E can be zero where V is not, and V zero where E is not.",
   ex=("Two charges +q and &minus;q sit 2a apart. Find V at the midpoint.",
       "kq/a + k(&minus;q)/a.",
       "Zero &mdash; though E there is not.")),
 F("Potential energy of a pair", "U = kq&#8321;q&#8322;/r",
   "Positive for like charges, negative for unlike. For several charges add the "
   "energy over every distinct pair, which is n(n&minus;1)/2 terms.",
   ex=("How many pair terms for four charges?",
       "4&times;3/2.",
       "Six.")),
]

CH['Current Electricity'] = [
 F("Current and drift velocity", "I = nAev_d;  v_d = eE&tau;/m = eV&tau;/mL",
   "Drift is of order 0.1 mm/s, yet a lamp lights at once because the field is set "
   "up along the wire at nearly the speed of light. Note v_d does not depend on "
   "the area &mdash; the current does.",
   pyq=['2023-01-31/1/13'],
   ex=("A copper wire of 10&#8315;&#8310; m&sup2; carries 1 A with "
       "n = 8.5&times;10&sup2;&#8312; m&#8315;&sup3;. Find v_d.",
       "v_d = I/(nAe).",
       "&asymp; 7.4&times;10&#8315;&#8309; m/s.")),
 F("Resistance and resistivity",
   "R = &rho;L/A;  &rho; = m/(ne&sup2;&tau;);  R_t = R&#8320;(1 + &alpha;&Delta;T)",
   "R is geometry, &rho; is the material. Stretching a wire conserves its volume, "
   "so R &prop; L&sup2; &mdash; doubling the length makes R four times as large.",
   ex=("A wire is stretched to twice its length. What happens to R?",
       "Volume fixed, so A halves: R &prop; L&sup2;.",
       "It becomes four times as large.")),
 F("emf and terminal voltage", "V = &epsilon; &minus; Ir",
   "The emf is what the cell would deliver with no current flowing; the terminal "
   "voltage is what you measure while it works. This is why a potentiometer, which "
   "draws no current at balance, measures the true emf and a voltmeter cannot.",
   ex=("A cell of emf 2 V and r = 0.5 &Omega; drives 2 A. Find V.",
       "V = 2 &minus; 2(0.5).",
       "1 V.")),
 F("Kirchhoff's rules", "&Sigma;I = 0 at a junction;  &Sigma;IR = &Sigma;&epsilon; round a loop",
   "Charge conservation and energy conservation. Fix a sign convention for the "
   "loop direction before you start and keep it &mdash; most errors here are "
   "bookkeeping, not physics.",
   ex=("Three currents meet at a junction: 2 A and 3 A in. Find the third.",
       "&Sigma;I = 0.",
       "5 A out.")),
 F("Wheatstone bridge and metre bridge",
   "P/Q = R/S;  metre bridge R/S = l/(100 &minus; l)",
   "At balance no current crosses the galvanometer, so the result is independent "
   "of the galvanometer and of the cell. That independence is what makes a null "
   "method accurate.",
   fig='wheatstone',
   ex=("A metre bridge balances at 40 cm with 3 &Omega; in the right gap. Find the "
       "unknown.",
       "R/3 = 40/60.",
       "2 &Omega;.")),
 F("Potentiometer", "k = V/L;  &epsilon; = kl;  r = R(l&#8321; &minus; l&#8322;)/l&#8322;",
   "The potential gradient along the wire is the whole idea: balancing length is "
   "directly proportional to the emf being measured. Comparing two cells needs "
   "only the ratio of lengths.",
   ex=("Two cells balance at 60 cm and 40 cm. Find the ratio of their emfs.",
       "&epsilon;&#8321;/&epsilon;&#8322; = l&#8321;/l&#8322;.",
       "3 : 2.")),
 F("Converting a galvanometer",
   "ammeter shunt S = I&#8341;G/(I &minus; I&#8341;);  voltmeter R = V/I&#8341; &minus; G",
   "An ammeter needs a small parallel shunt so most of the current bypasses the "
   "coil; a voltmeter needs a large series resistance so almost none flows. Ideal "
   "versions have zero and infinite resistance respectively.",
   ex=("G = 100 &Omega;, I&#8341; = 1 mA, to read 1 A. Find the shunt.",
       "S = 0.001&times;100/0.999.",
       "&asymp; 0.1 &Omega;.")),
 F("Power and maximum transfer",
   "H = I&sup2;Rt;  P_max when R = r, P = &epsilon;&sup2;/4r",
   "Maximum <i>power</i> in the load is at R = r, but maximum <i>efficiency</i> is "
   "at R &rarr; &infin;. The two questions have different answers and are often "
   "confused.",
   ex=("A cell of emf 6 V and r = 1 &Omega; delivers maximum power. Find it.",
       "P = &epsilon;&sup2;/4r = 36/4.",
       "9 W, at R = 1 &Omega;.")),
]

CH['Wave Optics'] = [
 F("Path difference and phase", "&Delta;&phi; = (2&pi;/&lambda;)&Delta;x",
   "The bridge between geometry and interference. A path difference of one whole "
   "wavelength is a phase difference of 2&pi;, which is why whole-number path "
   "differences give brightness.",
   ex=("Find the phase difference for a path difference of &lambda;/4.",
       "(2&pi;/&lambda;)(&lambda;/4).",
       "&pi;/2.")),
 F("Condition for bright and dark",
   "&Delta;x = n&lambda; bright;  &Delta;x = (2n&minus;1)&lambda;/2 dark",
   "Waves arriving in step reinforce, out of step cancel. This is the whole of "
   "two-slit interference; everything else is geometry to find &Delta;x.",
   pyq=['2025-04-08/2/43'],
   ex=("Two coherent sources differ in path by 1.5&lambda; at a point. Bright or "
       "dark?",
       "1.5&lambda; is an odd multiple of &lambda;/2.",
       "Dark.")),
 F("Fringe positions and width",
   "y&#8345; = n&lambda;D/d;  &beta; = &lambda;D/d",
   "Fringes are evenly spaced, and the spacing grows with wavelength and screen "
   "distance and shrinks as the slits move apart. In white light the central "
   "fringe is white with violet nearest it, since &beta; &prop; &lambda;.",
   fig='ydse',
   ex=("&lambda; = 600 nm, d = 0.3 mm, D = 1 m. Find &beta;.",
       "&beta; = 600&times;10&#8315;&#8313; &times; 1/0.3&times;10&#8315;&sup3;.",
       "2 mm.")),
 F("Resultant intensity",
   "I = I&#8321; + I&#8322; + 2&radic;(I&#8321;I&#8322;)cos&phi;;  "
   "I_max/I_min = (a&#8321;+a&#8322;)&sup2;/(a&#8321;&minus;a&#8322;)&sup2;",
   "Intensities do not simply add &mdash; amplitudes do, and I &prop; a&sup2;. "
   "With equal sources the maximum is 4I&#8320;, not 2I&#8320;, and the minimum "
   "is zero.",
   ex=("Two sources have amplitudes in the ratio 3 : 1. Find I_max/I_min.",
       "(3+1)&sup2;/(3&minus;1)&sup2;.",
       "4 : 1.")),
 F("Slab in one path and immersion",
   "shift = (n &minus; 1)tD/d;  immersed &beta;&prime; = &beta;/n",
   "A slab shifts the whole pattern but leaves the fringe width alone; immersing "
   "the apparatus shortens the wavelength and so narrows the fringes. Knowing "
   "which changes what settles a whole class of questions.",
   ex=("A YDSE apparatus with &beta; = 2 mm is immersed in water (n = 4/3). Find "
       "the new fringe width.",
       "&beta;&prime; = &beta;/n.",
       "1.5 mm.")),
 F("Single-slit diffraction",
   "a sin&theta; = n&lambda; (minima);  central width 2&lambda;D/a",
   "Note the reversal: in the double slit n&lambda; gives maxima, here it gives "
   "minima. The central maximum is twice as wide as the others and far brighter, "
   "which is how you tell diffraction from interference on a graph.",
   ex=("A 0.2 mm slit with 500 nm light, screen 1 m away. Find the width of the "
       "central maximum.",
       "2&lambda;D/a = 2&times;500&times;10&#8315;&#8313;/0.2&times;10&#8315;&sup3;.",
       "5 mm.")),
 F("Resolving power",
   "telescope &theta;_min = 1.22&lambda;/D;  microscope d_min = &lambda;/(2n sin&theta;)",
   "The smallest detail an instrument can separate. A bigger aperture or a shorter "
   "wavelength helps; for a microscope a higher index between object and objective "
   "helps too, which is what oil immersion is for.",
   pyq=['2023-01-29/2/1014'],
   ex=("Why does a bigger telescope see finer detail?",
       "&theta;_min = 1.22&lambda;/D falls as D rises.",
       "Resolution improves in proportion to the aperture.")),
 F("Malus's law and Brewster's law",
   "I = I&#8320;cos&sup2;&theta;;  tan i_p = n",
   "Unpolarised light loses exactly half through the first polaroid whatever its "
   "orientation; Malus applies from the second onwards. At the Brewster angle the "
   "reflected ray is fully polarised and is perpendicular to the refracted ray.",
   ex=("Unpolarised light of intensity I&#8320; passes two polaroids at 60&deg;. "
       "What emerges?",
       "I&#8320;/2 then cos&sup2;60&deg; = 1/4.",
       "I&#8320;/8.")),
]

CH['Oscillations'] = [
 F("Defining relation of SHM", "a = &minus;&omega;&sup2;x;  x = A sin(&omega;t + &phi;)",
   "Not that the motion repeats, but that the acceleration is proportional to the "
   "displacement and points back at the mean position. Test any candidate motion "
   "against this and everything else follows.",
   fig='shm_circle',
   ex=("A particle moves as x = 5 sin4t. Find T and a_max.",
       "&omega; = 4, T = 2&pi;/&omega;; a_max = &omega;&sup2;A = 16&times;5.",
       "T = &pi;/2 s, a_max = 80 m/s&sup2;.")),
 F("Velocity in SHM", "v = &omega;&radic;(A&sup2; &minus; x&sup2;);  v_max = &omega;A",
   "Fastest at the centre, zero at the extremes. The v&ndash;x relation is an "
   "ellipse, which is a quick way to spot SHM from a phase-plane graph.",
   ex=("An oscillator of A = 5 cm and &omega; = 2 rad/s. Find v at x = 3 cm.",
       "v = 2&radic;(25&minus;9) = 2&times;4.",
       "8 cm/s.")),
 F("Energy in SHM",
   "U = &frac12;kx&sup2;;  K = &frac12;k(A&sup2;&minus;x&sup2;);  E = &frac12;kA&sup2;",
   "The total is constant; kinetic and potential exchange twice per cycle, so both "
   "vary at twice the frequency of the displacement.",
   ex=("Where is the kinetic energy equal to the potential energy?",
       "&frac12;k(A&sup2;&minus;x&sup2;) = &frac12;kx&sup2;.",
       "x = A/&radic;2.")),
 F("Spring and pendulum periods",
   "T = 2&pi;&radic;(m/k);  T = 2&pi;&radic;(L/g);  physical T = 2&pi;&radic;(I/mgd)",
   "All three are 2&pi;&radic;(inertia/stiffness). The pendulum's period does not "
   "depend on the bob's mass and holds only for small swings.",
   ex=("A pendulum has T = 2 s. Find T in a lift accelerating up at g.",
       "Effective gravity 2g and T &prop; 1/&radic;g.",
       "&asymp; 1.41 s.")),
 F("Combining springs",
   "parallel k = &Sigma;k&#8341;;  series 1/k = &Sigma;1/k&#8341;;  cut into n parts: each nk",
   "Parallel is stiffer and shortens the period. Cutting a spring makes each piece "
   "<i>stiffer</i>, not softer &mdash; a short spring resists more for the same "
   "extension.",
   ex=("A spring of constant k is cut into three equal parts. Find the constant of "
       "each.",
       "Stiffness &prop; 1/length.",
       "3k.")),
 F("Damped and forced oscillation",
   "x = A e&#8315;&#7495;&#7511;&#8315;&sup2;&#7504; sin(&omega;&prime;t + &phi;);  "
   "resonance at &omega; = &omega;&#8320;",
   "Damping shrinks the amplitude exponentially and slightly lowers the frequency. "
   "Driving at the natural frequency gives resonance, where only the damping limits "
   "the amplitude.",
   ex=("Why does a soldier's column break step on a bridge?",
       "A marching frequency near the bridge's natural frequency would drive "
       "resonance.",
       "To avoid resonant build-up of amplitude.")),
]

CH['Units, Dimensions, Errors and Experimental Skills'] = [
 F("Errors in sums and products",
   "&Delta;z = &Delta;a + &Delta;b;  &Delta;z/z = p&Delta;a/a + q&Delta;b/b for a&#7510;b&#7561;",
   "Absolute errors add for sums and differences; relative errors add, weighted by "
   "the power, for products and quotients. Errors always add, whatever the sign in "
   "the formula.",
   ex=("In &rho; = m/V, m is measured to 2% and V to 3%. Find the error in &rho;.",
       "Relative errors add.",
       "5%.")),
 F("Least count",
   "vernier LC = 1 MSD &minus; 1 VSD;  screw gauge LC = pitch/divisions",
   "The smallest interval the instrument can resolve. Reading = main scale + "
   "LC &times; coinciding division, and the zero error is subtracted with its own "
   "sign.",
   ex=("A screw gauge has pitch 1 mm and 100 circular divisions. Find the LC.",
       "1/100.",
       "0.01 mm.")),
 F("Dimensional formulae",
   "[F] = MLT&#8315;&sup2; &middot; [E] = ML&sup2;T&#8315;&sup2; &middot; "
   "[h] = ML&sup2;T&#8315;&sup1; &middot; [&epsilon;&#8320;] = M&#8315;&sup1;L&#8315;&sup3;T&#8308;A&sup2;",
   "Checking dimensions catches a wrong formula fast and can reconstruct a relation "
   "up to a dimensionless constant. It cannot find that constant, handle a sum of "
   "terms, or tell work from torque.",
   ex=("Check whether v = &radic;(T/&mu;) is dimensionally sound.",
       "[T/&mu;] = MLT&#8315;&sup2;/ML&#8315;&sup1; = L&sup2;T&#8315;&sup2;.",
       "Its square root is LT&#8315;&sup1;, a speed &mdash; sound.")),
 F("Significant figures",
   "multiply/divide: fewest significant figures;  add/subtract: fewest decimals",
   "The answer cannot be more precise than the least precise datum. Rounding only "
   "at the end, not at each step, avoids accumulating error.",
   ex=("2.5 &times; 3.42 = ?",
       "2.5 has two significant figures.",
       "8.6, not 8.55.")),
]

CH['Laws of Motion'] = [
 F("Newton's second law", "F = dp/dt = ma;  J = &int;F dt = &Delta;p",
   "Force is the rate of change of momentum. The impulse form is the one to reach "
   "for whenever the force acts briefly or is unknown in detail, as in a collision.",
   ex=("A 0.2 kg ball hits a wall at 10 m/s and rebounds at 8 m/s. Find the "
       "impulse.",
       "&Delta;p = 0.2(8 &minus; (&minus;10)).",
       "3.6 N&middot;s.")),
 F("Friction", "f_s &le; &mu;_sN;  f_k = &mu;_kN;  tan&theta; = &mu;_s at the angle of repose",
   "Static friction is self-adjusting and equals whatever is needed up to its "
   "maximum. Once sliding starts it drops to the constant kinetic value.",
   pyq=['2023-01-31/2/18'],
   ex=("A 10 N push acts on a 5 kg block with &mu;_s = 0.4. Does it move?",
       "Maximum static friction 0.4&times;50 = 20 N.",
       "No &mdash; and the friction acting is 10 N, not 20 N.")),
 F("Block on an incline",
   "along: mg sin&theta; &minus; f;  across: N = mg cos&theta;",
   "Resolve along and across the slope, not horizontally and vertically. The "
   "normal reaction is mg cos&theta;, not mg &mdash; forgetting that is the "
   "commonest error in the chapter.",
   fig='incline_fbd',
   ex=("A 5 kg block on a 30&deg; incline. Find the component of weight along the "
       "slope.",
       "mg sin30&deg; = 5&times;10&times;0.5.",
       "25 N.")),
 F("Connected bodies over a pulley",
   "a = (m&#8321;&minus;m&#8322;)g/(m&#8321;+m&#8322;);  T = 2m&#8321;m&#8322;g/(m&#8321;+m&#8322;)",
   "The tension is the same throughout a light string over a frictionless pulley. "
   "Note T lies between the two weights, never outside them.",
   ex=("Masses 3 kg and 2 kg over a pulley. Find a. (g = 10)",
       "a = (3&minus;2)(10)/5.",
       "2 m/s&sup2;.")),
 F("Circular motion and banking",
   "F = mv&sup2;/r;  tan&theta; = v&sup2;/rg (no friction)",
   "Something real must supply mv&sup2;/r &mdash; friction, tension, the horizontal "
   "component of the normal reaction. 'Centripetal force' is the name of the "
   "resultant, not an extra arrow on the diagram.",
   ex=("Find the design speed for a 100 m curve banked at 30&deg;.",
       "v = &radic;(rg tan&theta;) = &radic;(100&times;10&times;0.577).",
       "&asymp; 24 m/s.")),
 F("Vertical circle",
   "top v_min = &radic;(gr);  bottom v_min = &radic;(5gr)",
   "At the top gravity supplies part of the centripetal force, so the string can go "
   "slack; the minimum speed is where the tension has just fallen to zero, not "
   "where v = 0.",
   ex=("What is the least speed at the top of a vertical circle of radius 0.4 m?",
       "&radic;(gr) = &radic;(10&times;0.4).",
       "2 m/s.")),
]

CH['Mechanical Properties of Fluids'] = [
 F("Pressure with depth and Pascal's principle",
   "p = p&#8320; + h&rho;g;  F&#8321;/A&#8321; = F&#8322;/A&#8322;",
   "Pressure depends only on depth, not on the shape or volume of the vessel "
   "&mdash; the hydrostatic paradox. A pressure applied anywhere is transmitted "
   "undiminished, which is what a hydraulic lift exploits.",
   ex=("A hydraulic press has pistons of 1 cm&sup2; and 100 cm&sup2;. What force "
       "lifts 1000 N?",
       "F&#8321; = 1000 &times; 1/100.",
       "10 N.")),
 F("Archimedes and floating",
   "upthrust = V_sub &rho;_liquid g;  V_sub/V = &rho;_body/&rho;_liquid",
   "The upthrust uses the volume <i>submerged</i> and the density of the "
   "<i>liquid</i>; mixing the two densities is the standard error. A body floats "
   "with the fraction of itself submerged equal to the density ratio.",
   ex=("Ice of &rho; = 0.9 floats in water. What fraction is submerged?",
       "V_sub/V = 0.9/1.0.",
       "90%.")),
 F("Continuity and Bernoulli",
   "A&#8321;v&#8321; = A&#8322;v&#8322;;  p + &frac12;&rho;v&sup2; + &rho;gh = const",
   "Where the tube narrows the flow speeds up and the pressure drops. Bernoulli "
   "assumes steady, incompressible, non-viscous, streamline flow &mdash; state "
   "that if asked.",
   ex=("Water escapes from a hole 5 m below the surface. Find the speed.",
       "Torricelli: v = &radic;(2gh) = &radic;100.",
       "10 m/s.")),
 F("Viscosity and terminal velocity",
   "F = 6&pi;&eta;rv;  v_t = 2r&sup2;(&rho; &minus; &sigma;)g/9&eta;",
   "Terminal velocity goes as r&sup2;, so big raindrops fall faster. If the body "
   "is less dense than the fluid the sign flips and it rises.",
   ex=("Two drops of radii r and 2r fall through air. Compare their terminal "
       "speeds.",
       "v_t &prop; r&sup2;.",
       "1 : 4.")),
 F("Surface tension and excess pressure",
   "W = S&Delta;A;  drop 2S/R;  soap bubble 4S/R;  capillary h = 2S cos&theta;/r&rho;g",
   "A soap bubble has two surfaces, hence 4S/R; a drop or a cavity has one. "
   "Surface tension falls as temperature rises and vanishes at the critical point.",
   ex=("Two drops of radius r coalesce. Is energy released or absorbed?",
       "New radius 2&#8305;&#8315;&sup3;r, so the total area falls.",
       "Released &mdash; merging always reduces surface energy.")),
 F("Reynolds number and Poiseuille flow",
   "Re = &rho;vD/&eta;;  Q = &pi;pr&#8308;/8&eta;L",
   "Below about 1000 the flow is laminar, above 2000 turbulent. The fourth power "
   "of the radius in Poiseuille's law is why a small narrowing of an artery "
   "matters so much.",
   ex=("A tube's radius is halved at constant pressure. What happens to the flow "
       "rate?",
       "Q &prop; r&#8308;.",
       "It falls to one sixteenth.")),
]

CH['Gravitation'] = [
 F("Newton's law of gravitation", "F = Gm&#8321;m&#8322;/r&sup2;;  g = GM/R&sup2;",
   "The inverse-square attraction between any two masses. On a planet's surface it "
   "gives g in terms of the planet's mass and radius, which is how surface gravity "
   "is compared between worlds.",
   ex=("A planet has twice Earth's mass and twice its radius. Compare g.",
       "g &prop; M/R&sup2; = 2/4.",
       "Half of Earth's.")),
 F("Variation of g",
   "height g(1 &minus; 2h/R);  depth g(1 &minus; d/R);  rotation g &minus; &omega;&sup2;R cos&sup2;&lambda;",
   "Going up, g falls as 1/r&sup2;; going down it falls <i>linearly</i> and "
   "reaches zero at the centre. The two are not symmetric, and questions test "
   "exactly that.",
   ex=("At what height is g one quarter of its surface value?",
       "g &prop; 1/r&sup2;, so r must double.",
       "h = R.")),
 F("Orbital and escape velocity",
   "v&#8320; = &radic;(GM/r);  v&#7497; = &radic;(2GM/R) = &radic;2 &middot; v&#8320;",
   "Escape velocity is independent of the escaping body's mass and of the "
   "direction of projection &mdash; it depends only on the planet. For Earth it is "
   "11.2 km/s.",
   pyq=['2023-04-06/1/32'],
   ex=("Escape velocity from Earth is 11.2 km/s. Find it for a planet of the same "
       "density and twice the radius.",
       "v&#7497; = R&radic;(8&pi;G&rho;/3), so at fixed density v&#7497; &prop; R.",
       "22.4 km/s.")),
 F("Kepler's third law", "T = 2&pi;&radic;(r&sup3;/GM);  T&sup2; &prop; r&sup3;",
   "The further out, the slower. A satellite told to go 'faster' must move to a "
   "<i>lower</i> orbit, which is the counter-intuitive part.",
   ex=("A satellite at radius r has period T. Find the period at 4r.",
       "T &prop; r&sup3;&#8315;&sup2;, so 4&sup3;&#8315;&sup2; = 8.",
       "8T.")),
 F("Energy of a satellite",
   "K = GMm/2r;  U = &minus;GMm/r;  E = &minus;GMm/2r",
   "The total energy is negative and equals &minus;K. The magnitude is the binding "
   "energy &mdash; what you must supply to send the satellite to infinity.",
   ex=("How much energy moves a satellite from r to 2r?",
       "&Delta;E = &minus;GMm/4r &minus; (&minus;GMm/2r).",
       "GMm/4r.")),
 F("Gravitational potential", "V = &minus;GM/r;  U = &minus;GMm/r",
   "Inside a uniform shell the field is zero but the potential is not &mdash; it "
   "is constant at &minus;GM/R. That distinction is a favourite one-mark question.",
   ex=("What is the gravitational field inside a hollow spherical shell?",
       "The contributions from all parts of the shell cancel.",
       "Zero, though V = &minus;GM/R throughout.")),
]

CH['Nuclei'] = [
 F("Nuclear size and density", "R = R&#8320;A&#8305;&#8315;&sup3;, R&#8320; = 1.2 fm",
   "Volume goes as A, so every nucleus has the same density, about "
   "2.3&times;10&sup1;&#8311; kg/m&sup3;. That uniformity is evidence that the "
   "nuclear force saturates.",
   ex=("Compare the radii of nuclei with A = 27 and A = 64.",
       "R &prop; A&#8305;&#8315;&sup3;: 3 and 4.",
       "3 : 4.")),
 F("Mass defect and binding energy",
   "&Delta;m = [Zm&#8346; + (A&minus;Z)m&#8345;] &minus; M;  B = &Delta;m c&sup2;;  "
   "1 u = 931.5 MeV",
   "The nucleus weighs less than its parts, and the missing mass is the glue. The "
   "931.5 conversion turns most of these problems into one multiplication.",
   pyq=['2023-04-08/1/52'],
   ex=("A nucleus has a mass defect of 0.05 u. Find its binding energy.",
       "0.05 &times; 931.5.",
       "&asymp; 46.6 MeV.")),
 F("Binding energy per nucleon", "B/A, maximum &asymp; 8.8 MeV near A = 56",
   "Moving <i>towards</i> the peak from either side releases energy, which is why "
   "light nuclei fuse and heavy ones fission and iron does neither.",
   fig='be_curve',
   ex=("Why is iron the end point of fusion in a star?",
       "B/A is maximum near A &asymp; 56.",
       "Fusing beyond it would absorb energy.")),
 F("Radioactive decay law",
   "N = N&#8320;e&#8315;&#7811;&#7511;;  A = &lambda;N;  after n half-lives N&#8320;/2&#8319;",
   "Each nucleus has a fixed probability of decaying per second, so the number "
   "falls exponentially. Activity, which is what a counter reads, falls with the "
   "same half-life.",
   ex=("A sample has a half-life of 10 days. What fraction remains after 40 days?",
       "Four half-lives: (&frac12;)&#8308;.",
       "1/16.")),
 F("Half-life and mean life",
   "T&frac12; = ln2/&lambda; = 0.693/&lambda;;  &tau; = 1/&lambda; = T&frac12;/0.693",
   "The mean life is longer than the half-life by about 1.44. Neither can be "
   "changed by temperature, pressure or chemical state &mdash; they are properties "
   "of the nuclide.",
   ex=("A nuclide has &lambda; = 0.0231 per day. Find its half-life.",
       "0.693/0.0231.",
       "30 days.")),
 F("Decay schemes and Q-value",
   "&alpha;: Z&minus;2, A&minus;4;  &beta;&#8315;: Z+1, A same;  "
   "Q = (m_reactants &minus; m_products)c&sup2;",
   "&gamma; emission changes neither Z nor A. In &beta;&#8315; decay a neutron "
   "becomes a proton inside the nucleus &mdash; the electron is not an orbital one.",
   ex=("&sup2;&sup3;&#8312;U emits an &alpha;. What is the daughter?",
       "Z drops by 2, A by 4.",
       "&sup2;&sup3;&#8308;Th.")),
]

CH['Electromagnetic Induction'] = [
 F("Magnetic flux", "&Phi; = &int;B&middot;dA = BA cos&theta;",
   "The amount of field threading a loop. Only its <i>change</i> produces an emf, "
   "so a coil moving about inside a uniform field has none however fast it goes.",
   ex=("A 0.01 m&sup2; coil lies at 60&deg; to a 0.5 T field. Find the flux.",
       "&Phi; = BA cos60&deg;.",
       "2.5&times;10&#8315;&sup3; Wb.")),
 F("Faraday's law and Lenz's law", "&epsilon; = &minus;N d&Phi;/dt",
   "The induced emf opposes the change that produced it &mdash; that is the minus "
   "sign, and it is energy conservation. Push a magnet at a loop and the loop "
   "pushes back, so you do work.",
   fig='lenz_loop', pyq=['2023-04-06/1/49'],
   ex=("A 100-turn coil of 0.01 m&sup2; sits in a field falling from 0.5 T to zero "
       "in 0.1 s. Find the emf.",
       "&epsilon; = N&Delta;&Phi;/&Delta;t = 100(0.005)/0.1.",
       "5 V.")),
 F("Motional emf", "&epsilon; = Bvl;  rotating rod &epsilon; = &frac12;B&omega;l&sup2;",
   "A conductor sweeping through a field cuts flux lines. The rotating-rod case "
   "carries the factor of a half because the speed varies along the rod.",
   ex=("A 1 m rod moves at 2 m/s perpendicular to a 0.5 T field. Find the emf.",
       "&epsilon; = Bvl.",
       "1 V.")),
 F("Induced charge", "q = &Delta;&Phi;/R",
   "Independent of how fast the change happens. Speed affects the current, not the "
   "charge &mdash; which is the basis of the ballistic galvanometer.",
   ex=("A coil of 10 &Omega; sees its flux change by 2 Wb. Find the charge that "
       "flows.",
       "q = &Delta;&Phi;/R.",
       "0.2 C.")),
 F("Self and mutual inductance",
   "&epsilon; = &minus;L dI/dt;  L = &mu;&#8320;n&sup2;Al;  M = k&radic;(L&#8321;L&#8322;)",
   "Inductance depends only on geometry and the core, never on the current. At the "
   "instant of switching on I is zero but dI/dt is greatest; at the steady state "
   "the reverse.",
   ex=("A 2 H coil's current changes at 3 A/s. Find the back emf.",
       "&epsilon; = L dI/dt.",
       "6 V.")),
 F("Energy in an inductor", "U = &frac12;LI&sup2;;  u = B&sup2;/2&mu;&#8320;",
   "The magnetic mirror of &frac12;CV&sup2;. The energy density form is what "
   "carries over to electromagnetic waves, where it is shared equally with the "
   "electric field.",
   ex=("A 2 H coil carries 3 A. Find the stored energy.",
       "&frac12;LI&sup2; = &frac12;(2)(9).",
       "9 J.")),
 F("Growth and decay in an LR circuit",
   "I = I&#8320;(1 &minus; e&#8315;&#7523;&#7511;&#8315;&#7517;);  &tau; = L/R",
   "The inductor resists the change, so the current approaches its final value "
   "exponentially. &tau; = L/R has units of seconds &mdash; mixing henries and "
   "millihenries here is a routine arithmetic loss.",
   ex=("L = 2 H and R = 100 &Omega;. Find the time constant.",
       "&tau; = L/R.",
       "20 ms.")),
]

CH['Moving Charges and Magnetism'] = [
 F("Lorentz force", "F = q(E + v &times; B);  |F| = qvB sin&theta;",
   "The magnetic part is always perpendicular to v, so it changes direction but "
   "never speed &mdash; a magnetic force does no work. With v parallel to B there "
   "is no force at all.",
   ex=("An electron moves parallel to a magnetic field. What force does it feel?",
       "sin&theta; = 0.",
       "None.")),
 F("Circular motion in a field",
   "r = mv/qB = &radic;(2mK)/qB;  T = 2&pi;m/qB",
   "The period does not depend on the speed or the radius, which is exactly why a "
   "cyclotron works. The radius grows with momentum, so in a cloud chamber the "
   "faster particle curves less.",
   ex=("A proton's momentum doubles in the same field. What happens to r?",
       "r = p/qB.",
       "It doubles.")),
 F("Biot&ndash;Savart and standard fields",
   "straight wire &mu;&#8320;I/2&pi;r &middot; loop centre &mu;&#8320;I/2R &middot; "
   "solenoid &mu;&#8320;nI &middot; on the axis &mu;&#8320;IR&sup2;/2(R&sup2;+x&sup2;)&sup3;&#8315;&sup2;",
   "All follow from Biot&ndash;Savart, or faster from Ampère's law where the "
   "symmetry allows. In a solenoid n is turns per <i>metre</i>, not the total.",
   fig='solenoid_field',
   ex=("A 50 cm solenoid has 500 turns and carries 2 A. Find B inside.",
       "n = 1000 /m; B = &mu;&#8320;nI.",
       "&asymp; 2.5&times;10&#8315;&sup3; T.")),
 F("Ampère's circuital law", "&oint;B&middot;dl = &mu;&#8320;I_enclosed",
   "The magnetic analogue of Gauss's law, and useful only where symmetry makes B "
   "constant along the loop &mdash; a long wire, a solenoid, a toroid.",
   ex=("Find B at 10 cm from a long wire carrying 5 A.",
       "B = &mu;&#8320;I/2&pi;r = 2&times;10&#8315;&#8311;&times;5/0.1.",
       "10&#8315;&#8309; T.")),
 F("Force on a conductor and between wires",
   "F = BIL sin&theta;;  F/l = &mu;&#8320;I&#8321;I&#8322;/2&pi;d",
   "Parallel currents attract and antiparallel repel &mdash; the opposite of "
   "charges. This force is the definition of the ampere.",
   ex=("Two wires 1 m apart each carry 1 A the same way. Find the force per metre.",
       "F/l = 2&times;10&#8315;&#8311;&times;1&times;1/1.",
       "2&times;10&#8315;&#8311; N/m, attractive.")),
 F("Magnetic moment of a coil", "m = NIA;  &tau; = m &times; B;  U = &minus;m&middot;B",
   "A current loop behaves as a small magnet. The torque is greatest when the "
   "plane of the coil contains B, and zero when the normal lines up with it.",
   ex=("A 50-turn coil of 10 cm&sup2; carries 2 A. Find its magnetic moment.",
       "m = NIA = 50&times;2&times;10&#8315;&sup3;.",
       "0.1 A&middot;m&sup2;.")),
 F("Moving coil galvanometer",
   "NIAB = k&theta;;  current sensitivity NAB/k;  voltage sensitivity NAB/kR",
   "Adding turns raises the current sensitivity but also the coil's resistance, so "
   "the voltage sensitivity does not improve. That is the standard trap.",
   pyq=['2023-01-31/2/9'],
   ex=("The turns are increased to raise current sensitivity by 50%. What happens "
       "to voltage sensitivity?",
       "Both NAB and R go as N, and they cancel.",
       "No change.")),
 F("Cyclotron", "&nu; = qB/2&pi;m;  K_max = q&sup2;B&sup2;R&sup2;/2m",
   "The frequency is independent of speed and radius, which is what lets a fixed "
   "oscillator keep accelerating the particle &mdash; until relativistic mass "
   "growth breaks it. It cannot usefully accelerate neutrons or electrons.",
   ex=("Why can a cyclotron not accelerate a neutron?",
       "The force qvB needs a charge.",
       "A neutron is uncharged, so the field does not act on it.")),
]

CH['Kinematics'] = [
 F("Equations for uniform acceleration",
   "v = u + at;  s = ut + &frac12;at&sup2;;  v&sup2; = u&sup2; + 2as",
   "Valid only while a is constant and only along one straight line. If the motion "
   "reverses, split it into segments or the distance comes out wrong.",
   ex=("A body decelerates from 20 m/s to rest in 5 s. How far does it travel?",
       "s = (u+v)t/2 = (20)(5)/2.",
       "50 m.")),
 F("Distance in the nth second", "s&#8345; = u + (a/2)(2n &minus; 1)",
   "Not a distance per second but the distance covered <i>during</i> the nth "
   "second. It is the difference of two displacements, which is why the 2n&minus;1 "
   "appears.",
   ex=("A body starts from rest with a = 2 m/s&sup2;. How far does it go in the "
       "3rd second?",
       "s = 0 + (2/2)(5).",
       "5 m.")),
 F("Projectile motion",
   "T = 2u sin&theta;/g;  H = u&sup2;sin&sup2;&theta;/2g;  R = u&sup2;sin2&theta;/g",
   "Horizontal and vertical motions are independent and share only the time. The "
   "range is greatest at 45&deg;, and &theta; and 90&deg;&minus;&theta; give the "
   "same range with different times of flight.",
   pyq=['2023-01-31/2/30'],
   ex=("A ball is thrown at 20 m/s at 30&deg;. Find the range. (g = 10)",
       "R = 400 sin60&deg;/10.",
       "&asymp; 34.6 m.")),
 F("Trajectory equation", "y = x tan&theta; &minus; gx&sup2;/(2u&sup2;cos&sup2;&theta;)",
   "The path is a parabola. The relation R = 4H cot&theta; follows from it and is "
   "often the fastest route when height and range are both mentioned.",
   ex=("A projectile has R = 4H. Find the angle of projection.",
       "R = 4H cot&theta;, so cot&theta; = 1.",
       "45&deg;.")),
 F("Relative velocity", "v_AB = v_A &minus; v_B",
   "Work in whichever frame makes the problem simple. For a river crossing, the "
   "shortest <i>path</i> needs the boat aimed upstream; the shortest <i>time</i> "
   "needs it aimed straight across.",
   ex=("A river flows at 3 m/s, a boat rows at 5 m/s. At what angle to head "
       "straight across?",
       "sin&theta; = 3/5 upstream.",
       "37&deg; upstream of the perpendicular.")),
]

CH['Atoms'] = [
 F("Bohr quantisation and radius",
   "mvr = nh/2&pi;;  r&#8345; = 0.529 n&sup2;/Z &Aring;",
   "Angular momentum comes in whole multiples of h/2&pi;, which is what quantises "
   "everything else. The model works only for one-electron species: H, He&#8314;, "
   "Li&sup2;&#8314;.",
   ex=("Find the radius of the n = 2 orbit of He&#8314;.",
       "r = 0.529 &times; 4/2.",
       "1.058 &Aring;.")),
 F("Energy levels", "E&#8345; = &minus;13.6 Z&sup2;/n&sup2; eV",
   "Negative because the electron is bound. Note Z is squared here but divides in "
   "the radius formula &mdash; the two go opposite ways.",
   ex=("Find the energy of the n = 2 level of He&#8314;.",
       "&minus;13.6 &times; 4/4.",
       "&minus;13.6 eV.")),
 F("Transitions and the Rydberg formula",
   "&Delta;E = 13.6Z&sup2;(1/n&#8321;&sup2; &minus; 1/n&#8322;&sup2;);  "
   "1/&lambda; = RZ&sup2;(1/n&#8321;&sup2; &minus; 1/n&#8322;&sup2;)",
   "Lyman to n = 1 in the ultraviolet, Balmer to n = 2 in the visible, Paschen to "
   "n = 3 in the infrared.",
   ex=("Find the energy of the photon for n = 3 &rarr; 2 in hydrogen.",
       "13.6(1/4 &minus; 1/9) = 13.6 &times; 5/36.",
       "1.89 eV.")),
 F("Number of spectral lines", "n(n &minus; 1)/2 from level n",
   "That is for a sample of many atoms; a single atom emits at most n&minus;1 "
   "photons on one cascade. Check which level the given energy actually reaches.",
   pyq=['2024-04-09/2/34'],
   ex=("How many lines can hydrogen excited to n = 4 emit?",
       "4&times;3/2.",
       "6.")),
]

CH['Mechanical Properties of Solids'] = [
 F("Stress, strain and Young's modulus",
   "&sigma; = F/A;  &epsilon; = &Delta;l/l;  Y = FL/A&Delta;l",
   "Y is a property of the material alone; the extension depends on the geometry "
   "too. A larger Y means a <i>more</i> elastic material in the physics sense.",
   pyq=['2026-04-05/1/31'],
   ex=("A 2 m wire of 10&#8315;&#8310; m&sup2; stretches 1 mm under 100 N. Find Y.",
       "Y = FL/A&Delta;l = 100&times;2/(10&#8315;&#8310;&times;10&#8315;&sup3;).",
       "2&times;10&sup1;&sup1; N/m&sup2;.")),
 F("Bulk modulus and rigidity",
   "B = &minus;p/(&Delta;V/V);  &eta; = shear stress/shear strain;  &nu; = Poisson's ratio",
   "Solids have all three moduli; liquids and gases have only a bulk modulus, "
   "because they cannot resist a shear. Poisson's ratio lies between &minus;1 and "
   "0.5.",
   ex=("A cube under extra pressure 7&times;10&#8310; Pa has B = 1.4&times;10&#8311;. "
       "Find the fractional volume change.",
       "&Delta;V/V = p/B.",
       "0.5.")),
 F("Elastic energy", "U = &frac12;F&Delta;l;  u = &frac12;&sigma;&epsilon; = &sigma;&sup2;/2Y",
   "The half is because the force builds from zero as the wire stretches. Per unit "
   "volume the energy density form is the more useful one.",
   ex=("A wire stretches 2 mm under a final load of 50 N. Find the stored energy.",
       "&frac12;&times;50&times;2&times;10&#8315;&sup3;.",
       "0.05 J.")),
 F("Thermal stress", "&sigma; = Y&alpha;&Delta;T",
   "A rod held rigidly and then heated cannot expand, so it develops a stress "
   "instead. Note it does not depend on the rod's length or area at all.",
   ex=("A steel rod (Y = 2&times;10&sup1;&sup1;, &alpha; = 1.2&times;10&#8315;&#8309;) "
       "is heated 50&deg;C while clamped. Find the stress.",
       "&sigma; = 2&times;10&sup1;&sup1; &times; 1.2&times;10&#8315;&#8309; &times; 50.",
       "1.2&times;10&#8312; Pa.")),
]

CH['Electromagnetic Waves'] = [
 F("Speed and field ratio",
   "c = 1/&radic;(&mu;&#8320;&epsilon;&#8320;);  E&#8320;/B&#8320; = c",
   "The speed follows from two electrostatic constants, which is what told Maxwell "
   "light was electromagnetic. E and B oscillate in phase and perpendicular to "
   "each other and to the direction of travel.",
   pyq=['2025-01-29/1/6'],
   ex=("An electromagnetic wave has E&#8320; = 6 V/m. Find B&#8320;.",
       "B&#8320; = E&#8320;/c.",
       "2&times;10&#8315;&#8312; T.")),
 F("Intensity and energy density",
   "I = &frac12;&epsilon;&#8320;E&#8320;&sup2;c;  u = &frac12;&epsilon;&#8320;E&sup2; + B&sup2;/2&mu;&#8320;",
   "The energy is shared <i>equally</i> between the electric and magnetic fields, "
   "so asking for the magnetic share gives half the total.",
   ex=("What fraction of an electromagnetic wave's energy is magnetic?",
       "The two contributions are equal.",
       "Half.")),
 F("Displacement current", "I_d = &epsilon;&#8320; d&Phi;_E/dt",
   "Maxwell's addition to Ampère's law. It is what keeps the law consistent inside "
   "a charging capacitor, where no charge crosses the gap, and it is what makes "
   "the wave possible at all.",
   ex=("What is the displacement current between the plates of a charging "
       "capacitor carrying 2 A in the wires?",
       "It must equal the conduction current for continuity.",
       "2 A.")),
 F("The spectrum",
   "radio &lt; microwave &lt; infrared &lt; visible (400&ndash;700 nm) &lt; "
   "ultraviolet &lt; X-ray &lt; gamma",
   "In order of rising frequency and falling wavelength. Frequency is fixed by the "
   "source; wavelength and speed change with the medium.",
   ex=("Arrange X-rays, microwaves and visible light by increasing wavelength.",
       "Wavelength falls as frequency rises.",
       "X-rays &lt; visible &lt; microwaves.")),
]

CH['Work, Energy and Power'] = [
 F("Work done by a force", "W = F&middot;d = Fd cos&theta;;  W = &int;F dx",
   "Only the component along the displacement counts, so a perpendicular force "
   "does no work &mdash; centripetal force, the magnetic force, and the normal "
   "reaction on a level floor all do none.",
   pyq=['2025-04-07/2/41'],
   ex=("A 10 N force acts at 60&deg; to a 5 m displacement. Find the work.",
       "W = 10&times;5&times;cos60&deg;.",
       "25 J.")),
 F("Work&ndash;energy theorem", "W_net = &Delta;K",
   "Holds for every force, conservative or not, and for any path. It is usually "
   "the shortest route past an unknown or varying acceleration.",
   ex=("A 2 kg block slides 5 m on a rough floor (&mu; = 0.2) and stops. Find its "
       "initial speed.",
       "&frac12;mv&sup2; = &mu;mgd &rArr; v&sup2; = 2(0.2)(10)(5).",
       "&asymp; 4.47 m/s.")),
 F("Potential energy and conservative forces",
   "F = &minus;dU/dx;  spring U = &frac12;kx&sup2;;  gravity U = mgh",
   "A potential energy exists only for a conservative force. Stable equilibrium is "
   "a minimum of U, unstable a maximum.",
   ex=("U(x) = 3x&sup2;. Find the force at x = 2.",
       "F = &minus;dU/dx = &minus;6x.",
       "&minus;12 N, towards the origin.")),
 F("Power", "P = dW/dt = F&middot;v",
   "At constant speed the driving force equals the resistance, so the engine power "
   "is simply resistance times speed. Average power is total work over total time.",
   ex=("A car moves at 20 m/s against 500 N of resistance. Find the engine power.",
       "P = Fv.",
       "10 kW.")),
]

CH['Kinetic Theory of Gases'] = [
 F("Ideal gas equation", "pV = nRT = NkT;  k = R/N_A = 1.38&times;10&#8315;&sup2;&sup3;",
   "Ties the three state variables together. The Boltzmann form is the per-molecule "
   "version and is what appears in the kinetic theory results.",
   ex=("2 mol of gas at 300 K occupy 0.05 m&sup3;. Find the pressure.",
       "p = nRT/V = 2(8.314)(300)/0.05.",
       "&asymp; 10&#8309; Pa.")),
 F("Pressure from kinetic theory", "p = (1/3)&rho;v&sup2;_rms",
   "Pressure is the accumulated impact of molecules on the walls. The factor of a "
   "third comes from sharing the motion equally among three directions.",
   ex=("A gas of density 1.2 kg/m&sup3; has v_rms = 500 m/s. Find p.",
       "p = (1/3)(1.2)(250000).",
       "10&#8309; Pa.")),
 F("Molecular speeds",
   "v_rms = &radic;(3RT/M) &gt; v_avg = &radic;(8RT/&pi;M) &gt; v_mp = &radic;(2RT/M)",
   "All go as &radic;(T/M), so at a given temperature the lighter gas moves faster "
   "&mdash; which is Graham's law. Use M in kg/mol with R, or m in kg with k.",
   ex=("Compare v_rms for helium (M = 4) and oxygen (M = 32) at the same T.",
       "v &prop; 1/&radic;M: &radic;(32/4).",
       "Helium is &radic;8 &asymp; 2.83 times faster.")),
 F("Equipartition and heat capacities",
   "&frac12;kT per degree of freedom;  C_V = (f/2)R;  &gamma; = 1 + 2/f",
   "Monatomic f = 3, rigid diatomic 5, polyatomic 6, giving &gamma; = 5/3, 7/5 and "
   "4/3. The more complicated the molecule, the closer &gamma; comes to 1.",
   pyq=['2023-02-01/1/19'],
   ex=("Find &gamma; for a rigid diatomic gas.",
       "f = 5, &gamma; = 1 + 2/5.",
       "1.4.")),
 F("Mean free path", "&lambda; = 1/(&radic;2 &pi;d&sup2;n)",
   "The average distance between collisions. It falls as the gas is compressed "
   "(n rises) and as the molecules get bigger.",
   ex=("What happens to the mean free path if the pressure is doubled at constant "
       "temperature?",
       "n doubles and &lambda; &prop; 1/n.",
       "It halves.")),
 F("Mixture of gases", "C_V = (n&#8321;C_V&#8321; + n&#8322;C_V&#8322;)/(n&#8321;+n&#8322;)",
   "Add the heat capacities weighted by moles. &gamma; of the mixture must then be "
   "worked out from the mixed C_p and C_V &mdash; it is not the average of the two "
   "&gamma; values.",
   ex=("1 mol of a monatomic and 1 mol of a diatomic gas are mixed. Find C_V.",
       "((3/2)R + (5/2)R)/2.",
       "2R.")),
]

CH['Waves and Sound'] = [
 F("Wave equation and speed",
   "y = A sin(&omega;t &minus; kx);  v = f&lambda; = &omega;/k",
   "k = 2&pi;/&lambda; is the wave number. Crossing into a new medium changes v "
   "and &lambda; but never f, which is fixed by the source.",
   ex=("A wave has &omega; = 300 rad/s and k = 1 rad/m. Find its speed.",
       "v = &omega;/k.",
       "300 m/s.")),
 F("Speed in different media",
   "string &radic;(T/&mu;);  solid &radic;(Y/&rho;);  gas &radic;(&gamma;RT/M)",
   "In a gas the speed is independent of pressure, because p and &rho; change "
   "together, but rises as &radic;T &mdash; about 0.61 m/s per &deg;C in air.",
   ex=("A string of &mu; = 0.01 kg/m is under 40 N. Find the wave speed.",
       "v = &radic;(T/&mu;) = &radic;4000.",
       "63.2 m/s.")),
 F("Strings and pipes",
   "string f&#8345; = (n/2L)&radic;(T/&mu;);  open pipe nv/2L;  closed pipe (2n&minus;1)v/4L",
   "A closed pipe gives only odd harmonics and its fundamental is half that of an "
   "open pipe of the same length. That halving is the most-asked fact here.",
   ex=("An open pipe has a fundamental of 200 Hz. What is it when one end is "
       "closed?",
       "Closed fundamental is half.",
       "100 Hz.")),
 F("Beats", "f_beat = |f&#8321; &minus; f&#8322;|",
   "Two close frequencies produce a slow rise and fall in loudness. Only "
   "differences up to about 10 Hz are audible as beats.",
   ex=("Forks of 256 Hz and 260 Hz sound together. How many beats per second?",
       "|256 &minus; 260|.",
       "4.")),
 F("Doppler effect", "f&prime; = f(v &plusmn; v&#8338;)/(v &#8723; v&#8347;)",
   "Upper signs for motion towards. In sound the motions of source and observer "
   "matter separately, because the medium defines a rest frame; for light only the "
   "relative velocity counts.",
   pyq=['2023-04-08/1/32'],
   ex=("A 500 Hz source approaches a stationary observer at 30 m/s (v = 330). Find "
       "f&prime;.",
       "f&prime; = 500 &times; 330/300.",
       "550 Hz.")),
 F("Intensity and sound level",
   "I &prop; A&sup2;f&sup2;;  I &prop; 1/r&sup2;;  &beta; = 10 log(I/I&#8320;) dB",
   "The decibel scale is logarithmic, so doubling the intensity adds 3 dB, not "
   "double the decibels.",
   ex=("By how much does the sound level rise if the intensity is multiplied by "
       "100?",
       "10 log100.",
       "20 dB.")),
]

CH['Alternating Current'] = [
 F("rms and mean values",
   "I_rms = I&#8320;/&radic;2 = 0.707I&#8320;;  mean over a half cycle 2I&#8320;/&pi;",
   "An a.c. meter reads rms, which is the d.c. value that would dissipate the same "
   "power. The peak is &radic;2 times what the meter shows.",
   ex=("Mains is quoted as 220 V. Find the peak voltage.",
       "V&#8320; = &radic;2 &times; 220.",
       "&asymp; 311 V.")),
 F("Reactance", "X_L = &omega;L;  X_C = 1/&omega;C",
   "An inductor resists changes in current, so its opposition rises with frequency; "
   "a capacitor is the reverse. At d.c. an inductor is a short and a capacitor an "
   "open circuit.",
   ex=("A 0.1 H inductor on 50 Hz. Find X_L.",
       "X_L = 2&pi;(50)(0.1).",
       "&asymp; 31.4 &Omega;.")),
 F("Impedance and phase",
   "Z = &radic;(R&sup2; + (X_L &minus; X_C)&sup2;);  tan&phi; = (X_L &minus; X_C)/R",
   "The two reactances oppose each other. Voltages across R, L and C add as "
   "phasors, not arithmetically, which is why V_L can exceed the supply voltage.",
   fig='lcr_series',
   ex=("R = 30 &Omega;, X_L = 60 &Omega;, X_C = 20 &Omega;. Find Z.",
       "Z = &radic;(900 + 1600).",
       "50 &Omega;.")),
 F("Resonance", "&omega;&#8320; = 1/&radic;(LC);  Z = R, minimum;  Q = &omega;&#8320;L/R",
   "At resonance the reactances cancel, the circuit is purely resistive and the "
   "current is largest. The answer then does not depend on L or C at all.",
   pyq=['2025-01-22/2/7'],
   ex=("Find the resonant frequency for L = 2 H and C = 8 &micro;F.",
       "f&#8320; = 1/(2&pi;&radic;(16&times;10&#8315;&#8310;)).",
       "&asymp; 39.8 Hz.")),
 F("Power in a.c.", "P = V_rms I_rms cos&phi;;  cos&phi; = R/Z",
   "A pure inductor or capacitor consumes no average power &mdash; the wattless "
   "current. Using V_rms I_rms alone over-states the power in any reactive circuit.",
   ex=("V_rms = 200 V, I_rms = 5 A, cos&phi; = 0.6. Find the power.",
       "P = 200&times;5&times;0.6.",
       "600 W.")),
 F("Transformer", "V&#8347;/V&#8346; = N&#8347;/N&#8346; = I&#8346;/I&#8347;",
   "Trades voltage against current at constant power, by mutual induction &mdash; "
   "so it works on a.c. only. Stepping up for transmission cuts the I&sup2;R loss "
   "in the cables.",
   ex=("A transformer steps 220 V to 22 V. The primary carries 1 A. Find the "
       "secondary current.",
       "V&#8346;I&#8346; = V&#8347;I&#8347;.",
       "10 A.")),
]

CH['Centre of Mass and Collisions'] = [
 F("Centre of mass", "R_cm = &Sigma;m&#8341;r&#8341;/&Sigma;m&#8341;;  M a_cm = F_ext",
   "Internal forces cannot move it. An exploding shell's fragments scatter but "
   "their centre of mass keeps to the original parabola.",
   ex=("Masses 2 kg and 3 kg lie at x = 0 and 5 m. Where is the centre of mass?",
       "(0 + 15)/5.",
       "x = 3 m.")),
 F("Conservation of momentum", "&Sigma;p before = &Sigma;p after",
   "Holds in every collision, elastic or not, provided no external force acts "
   "during it. It is the one equation you can always write down.",
   ex=("A 2 kg trolley at 3 m/s strikes a stationary 4 kg trolley and they stick. "
       "Find the common speed.",
       "6 = 6v.",
       "1 m/s.")),
 F("Coefficient of restitution",
   "e = relative speed after / relative speed before;  h&#8345; = e&sup2;&#8319;h&#8320;",
   "e = 1 elastic, 0 perfectly inelastic. Each bounce multiplies the height by "
   "e&sup2;, which makes the total distance a geometric series.",
   pyq=['2023-01-31/2/24'],
   ex=("A ball dropped from 20 m has e = 0.5. To what height does it rebound?",
       "h&prime; = e&sup2;h = 0.25&times;20.",
       "5 m.")),
 F("Elastic collision in one dimension",
   "equal masses exchange velocities;  "
   "v&#8321; = ((m&#8321;&minus;m&#8322;)u&#8321; + 2m&#8322;u&#8322;)/(m&#8321;+m&#8322;)",
   "Both momentum and kinetic energy are conserved. The equal-mass case is worth "
   "remembering as a one-line answer.",
   ex=("A 1 kg ball at 4 m/s hits an identical stationary ball elastically. Find "
       "the final velocities.",
       "Equal masses exchange velocities.",
       "First stops, second moves off at 4 m/s.")),
 F("Energy lost in a perfectly inelastic collision",
   "&Delta;K = &frac12; (m&#8321;m&#8322;/(m&#8321;+m&#8322;))(u&#8321;&minus;u&#8322;)&sup2;",
   "The maximum possible loss, and it is never 100% unless the total momentum is "
   "zero &mdash; momentum conservation forbids the pair coming to rest otherwise.",
   ex=("Two equal masses at u and &minus;u collide and stick. What fraction of the "
       "energy is lost?",
       "Total momentum zero, so they stop.",
       "All of it.")),
]

CH['Thermal Properties and Calorimetry'] = [
 F("Thermal expansion", "&Delta;l = l&alpha;&Delta;T;  &beta; = 2&alpha;;  &gamma; = 3&alpha;",
   "The area and volume coefficients follow from the linear one for an isotropic "
   "solid. A bimetallic strip bends towards the metal of <i>smaller</i> &alpha; on "
   "heating.",
   ex=("A 1 m steel rod (&alpha; = 1.2&times;10&#8315;&#8309;) is heated 100&deg;C. "
       "Find the expansion.",
       "&Delta;l = 1&times;1.2&times;10&#8315;&#8309;&times;100.",
       "1.2 mm.")),
 F("Calorimetry", "Q = mc&Delta;T;  Q = mL at a change of state",
   "Heat lost equals heat gained. During melting or boiling the temperature holds "
   "still while latent heat is absorbed, which shows as a flat step on a heating "
   "curve.",
   ex=("How much heat melts 100 g of ice at 0&deg;C? (L_f = 334 J/g)",
       "Q = mL.",
       "33.4 kJ.")),
 F("Conduction", "dQ/dt = kA&Delta;T/L;  thermal resistance L/kA",
   "In a steady state the <i>rate</i> of flow is the same through every section of "
   "a compound rod, though the temperature drops differ. Resistances add in series "
   "just as electrical ones do.",
   ex=("Two identical rods of conductivities k and 2k are joined end to end. Where "
       "is the bigger temperature drop?",
       "Same flow rate, and &Delta;T &prop; resistance &prop; 1/k.",
       "Across the poorer conductor.")),
 F("Radiation", "E = &sigma;T&#8308;;  net P = e&sigma;A(T&#8308; &minus; T&#8320;&#8308;);  &lambda;_m T = b",
   "Stefan's law is a fourth power, so doubling the absolute temperature multiplies "
   "the radiated power by sixteen. Wien's law says a hotter body peaks at a shorter "
   "wavelength.",
   ex=("A body's absolute temperature doubles. By what factor does its radiated "
       "power rise?",
       "P &prop; T&#8308;.",
       "16.")),
 F("Newton's law of cooling", "dT/dt = &minus;k(T &minus; T&#8320;)",
   "Valid for a small excess temperature. The approach to the surroundings is "
   "exponential, so the body never quite reaches T&#8320;.",
   ex=("A body cools from 60 to 50&deg;C in 5 min in a 20&deg;C room. Will the next "
       "10&deg;C take more or less time?",
       "The excess temperature is smaller, so the rate is lower.",
       "Longer than 5 min.")),
]

CH['Magnetism and Matter'] = [
 F("Bar magnet fields", "axial &mu;&#8320;2M/4&pi;r&sup3;;  equatorial &mu;&#8320;M/4&pi;r&sup3;",
   "The magnetic mirror of the electric dipole, with the same factor of two "
   "between axial and equatorial. There are no magnetic monopoles, so field lines "
   "form closed loops and &oint;B&middot;dA = 0 always.",
   ex=("The axial field of a bar magnet at distance r is B. Find the equatorial "
       "field at the same distance.",
       "Equatorial is half the axial.",
       "B/2.")),
 F("Magnetic materials",
   "B = &mu;&#8320;(H + I);  &mu;_r = 1 + &chi;;  Curie &chi; &prop; 1/T",
   "Diamagnetic &chi; small and negative, paramagnetic small and positive, "
   "ferromagnetic large and positive. Above the Curie temperature a ferromagnet "
   "becomes paramagnetic.",
   ex=("A material has &chi; = &minus;1.2&times;10&#8315;&#8309;. What kind is it?",
       "Negative and very small.",
       "Diamagnetic.")),
 F("Hysteresis",
   "loop area = energy lost per cycle per unit volume",
   "Soft iron has a narrow loop and low retentivity, so it makes transformer cores "
   "and electromagnets; steel has a wide loop and high coercivity, so it makes "
   "permanent magnets.",
   pyq=['2022-06-24/2/1008'],
   ex=("Why is soft iron used for a transformer core?",
       "Its narrow loop wastes little energy each cycle.",
       "To minimise hysteresis loss.")),
 F("Earth's magnetic field",
   "B_H = B cos&delta;;  B_V = B sin&delta;;  tan&delta; = B_V/B_H",
   "The angle of dip &delta; is 0&deg; at the magnetic equator and 90&deg; at the "
   "poles. A magnet suspended freely settles along the local field direction.",
   ex=("At a place B_H = B_V. Find the angle of dip.",
       "tan&delta; = 1.",
       "45&deg;.")),
]

CH['Communication Systems'] = [
 F("Line-of-sight range", "d = &radic;(2Rh_T) + &radic;(2Rh_R),  R = 6400 km",
   "Space-wave propagation is limited by the curvature of the Earth, which is why "
   "television transmitters are put on tall towers. This chapter left the syllabus "
   "after 2022 and is here only because the 2022 papers still set it.",
   ex=("A transmitting antenna is 180 m tall. Find its line-of-sight range.",
       "d = &radic;(2&times;6.4&times;10&#8310;&times;180).",
       "&asymp; 48 km.")),
 F("Modulation index and bandwidth",
   "&mu; = A_m/A_c = (A_max &minus; A_min)/(A_max + A_min);  bandwidth = 2f_m",
   "&mu; must not exceed 1 or the envelope distorts. An amplitude-modulated signal "
   "occupies twice the highest modulating frequency.",
   ex=("A 3 kHz signal amplitude-modulates a carrier. Find the bandwidth.",
       "2f_m.",
       "6 kHz.")),
]
