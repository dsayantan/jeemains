# -*- coding: utf-8 -*-
"""Mock Paper 3 -- Physics.  The widest spread of chapters."""
import math
from paper_lib import Q, N, pick

P = 'Physics'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(P, 'Ray Optics',
   "<b>Statement I:</b> A convex lens of glass behaves as a diverging lens when "
   "immersed in a liquid of higher refractive index. "
   "<b>Statement II:</b> The focal length of a lens depends on the refractive "
   "index of the surrounding medium. Choose the correct answer.",
   ["Both statements are correct and II explains I",
    "Both statements are correct but II does not explain I",
    "Statement I is correct, II is incorrect",
    "Both statements are incorrect"], 1,
   "The lens maker's formula contains (n<sub>lens</sub>/n<sub>medium</sub> "
   "&minus; 1). When the medium is optically denser that bracket turns "
   "negative, so f changes sign and a converging lens becomes diverging. "
   "Statement II is exactly the reason.",
   trap="A mirror is unaffected by the surrounding medium, because reflection "
        "does not involve n. Only refracting elements change."),
 Q(P, 'Ray Optics',
   "A fish at a depth of 4 m in water (n = 4/3) looks upward. The radius of the "
   "circular patch of the surface through which it can see the world outside is",
   ["12/&radic;7 m", "4/&radic;7 m", "3 m", "4 m"], 1,
   "Light from outside reaches the fish only within the critical angle: "
   "sin C = 1/n = 3/4, so cos C = &radic;7/4 and tan C = 3/&radic;7. The patch "
   "has radius r = h tan C = 4 &times; 3/&radic;7 = 12/&radic;7 m, which is "
   "about 4.54 m.",
   trap="Outside that cone the surface acts as a mirror and the fish sees a "
        "reflection of the bottom. The cone is called Snell's window, and its "
        "radius is h/&radic;(n&sup2; &minus; 1) &mdash; the same thing written "
        "another way.",
   chk=lambda: pick(4*(3/4.0)/math.sqrt(1 - (3/4.0)**2),
                    [12/math.sqrt(7), 4/math.sqrt(7), 3, 4])),
 Q(P, 'Capacitance',
   "Which of the following statements about a parallel plate capacitor is "
   "<b>incorrect</b>?",
   ["Its capacitance is independent of the charge on it",
    "Inserting a dielectric always increases its capacitance",
    "Its capacitance depends on the potential difference across it",
    "Its capacitance is proportional to the plate area"], 3,
   "Capacitance is a geometric property: C = &epsilon;&#8320;&epsilon;<sub>r</sub>A/d. "
   "It does not depend on Q or V &mdash; those are what adjust so that "
   "Q = CV holds.",
   trap="Exactly parallel to self-inductance, which depends on the coil's "
        "geometry and core but not on the current through it."),
 Q(P, 'Electrostatics',
   "Two point charges +q and &minus;q are separated by 2a. The electric "
   "potential at the midpoint of the line joining them is",
   ["kq/a&sup2;", "2kq/a", "zero", "kq/a"], 3,
   "Potential is a scalar and adds with sign: +kq/a from one charge and "
   "&minus;kq/a from the other give zero. The <i>field</i> there is not zero "
   "&mdash; it is 2kq/a&sup2;, pointing from + to &minus;.",
   trap="This is the clean separation of the chapter: potential adds as "
        "numbers, field adds as vectors. Here they give opposite verdicts."),
 Q(P, 'Current Electricity',
   "In a metre bridge the null point is found at 40 cm from one end when the "
   "known resistance is 6 &Omega;. The unknown resistance is",
   ["4 &Omega;", "9 &Omega;", "6 &Omega;", "3 &Omega;"], 2,
   "At balance R/S = l/(100 &minus; l). With the 6 &Omega; in the left gap and "
   "the null at 40 cm, 6/S = 40/60, so S = 9 &Omega;.",
   trap="Which gap holds the known resistance decides whether the ratio is "
        "l/(100&minus;l) or its reciprocal. Getting it backwards gives "
        "4 &Omega;.",
   chk=lambda: pick(6*60/40.0, [4, 9, 6, 3])),
 Q(P, 'Moving Charges and Magnetism',
   "A current-carrying loop is placed in a uniform magnetic field. The net "
   "force and net torque on it are respectively",
   ["zero and zero", "zero and non-zero in general",
    "non-zero and zero", "non-zero and non-zero"], 2,
   "In a uniform field the forces on opposite sides are equal and opposite, so "
   "the net force vanishes. But they act along different lines, so they form a "
   "couple: &tau; = NIAB sin&theta;, which is zero only when the normal is "
   "along B.",
   trap="A non-uniform field is the one that gives a net force &mdash; which is "
        "why a magnet attracts iron filings but a uniform field does not."),
 Q(P, 'Electromagnetic Induction',
   "Lenz's law is a consequence of the conservation of",
   ["charge", "momentum", "energy", "magnetic flux"], 3,
   "If the induced current helped the change instead of opposing it, the "
   "change would grow without limit and energy would appear from nothing. The "
   "minus sign in Faraday's law is energy conservation written down.",
   trap="The law is about the <i>direction</i> of the induced current; "
        "Faraday's law gives its size."),
 Q(P, 'Alternating Current',
   "In a purely inductive AC circuit, the current",
   ["leads the voltage by &pi;/2", "lags the voltage by &pi;/2",
    "is in phase with the voltage", "leads the voltage by &pi;"], 2,
   "An inductor opposes the change in current, so the current cannot keep up: "
   "it lags the voltage by a quarter cycle. A capacitor does the opposite.",
   trap="&lsquo;CIVIL&rsquo; is the mnemonic: in a <b>C</b>apacitor "
        "<b>I</b> comes before <b>V</b>; <b>V</b> comes before <b>I</b> in an "
        "<b>L</b>."),
 Q(P, 'Electromagnetic Waves',
   "Arrange in order of increasing wavelength: X-rays, microwaves, ultraviolet, "
   "infrared.",
   ["X-rays &lt; ultraviolet &lt; infrared &lt; microwaves",
    "microwaves &lt; infrared &lt; ultraviolet &lt; X-rays",
    "ultraviolet &lt; X-rays &lt; infrared &lt; microwaves",
    "X-rays &lt; infrared &lt; ultraviolet &lt; microwaves"], 1,
   "Wavelength rises as energy falls: gamma, X-ray, ultraviolet, visible, "
   "infrared, microwave, radio.",
   trap="Ultraviolet sits just above visible in energy and infrared just below, "
        "so they bracket the visible band. Remember the whole order once and "
        "both directions follow."),
 Q(P, 'Wave Optics',
   "Light of wavelength &lambda; falls on a single slit of width a. The angular "
   "width of the central maximum is",
   ["&lambda;/a", "2&lambda;/a", "&lambda;/2a", "a/&lambda;"], 2,
   "The first minimum is at sin&theta; = &lambda;/a on each side, so the "
   "central maximum spans 2&lambda;/a in angle.",
   trap="Central, so it is twice the half-width. And note the contrast with "
        "interference, where a <i>maximum</i> sits at n&lambda;/d &mdash; here "
        "&lambda;/a is a <i>minimum</i>."),
 Q(P, 'Dual Nature of Matter and Radiation',
   "Which of the following is <b>not</b> explained by the wave theory of light?",
   ["interference", "diffraction", "polarisation", "the photoelectric effect"], 4,
   "Wave theory handles interference, diffraction and polarisation. It cannot "
   "explain the threshold frequency, the instantaneous emission, or why the "
   "maximum kinetic energy depends on frequency but not intensity.",
   trap="Polarisation is the one that rules out a <i>longitudinal</i> wave "
        "model, but it is still a wave phenomenon."),
 Q(P, 'Atoms',
   "In Rutherford's scattering experiment, the fact that a few alpha particles "
   "were deflected through more than 90&deg; showed that",
   ["the atom is mostly empty space",
    "the positive charge is concentrated in a tiny nucleus",
    "electrons revolve around the nucleus",
    "the atom is electrically neutral"], 2,
   "The large-angle deflections needed a concentrated, massive, positive "
   "scatterer. It was the fact that <i>most</i> particles went straight "
   "through that showed the atom is mostly empty.",
   trap="Two observations, two conclusions, and they are routinely swapped. "
        "The question asks about the rare large deflections."),
 Q(P, 'Nuclei',
   "The nuclear radius of an isotope of mass number 27 is 3.6 fm. The radius of "
   "a nucleus of mass number 125 is",
   ["6.0 fm", "5.0 fm", "4.8 fm", "7.2 fm"], 1,
   "R = R&#8320;A&#8313;&#7510;&#179;, so R &prop; A&#8313;&#7510;&#179;. "
   "(125/27)&#8313;&#7510;&#179; = 5/3, and 3.6 &times; 5/3 = 6.0 fm.",
   trap="Both 27 and 125 are perfect cubes, which is why the paper chose them. "
        "Spotting that removes the need for a calculator.",
   chk=lambda: pick(3.6*(125/27.0)**(1/3.0), [6.0, 5.0, 4.8, 7.2], tol=0.01)),
 Q(P, 'Semiconductor Electronics',
   "In an intrinsic semiconductor at room temperature, the number of electrons "
   "in the conduction band",
   ["is greater than the number of holes in the valence band",
    "is less than the number of holes in the valence band",
    "equals the number of holes in the valence band",
    "is zero"], 3,
   "In an intrinsic semiconductor every electron promoted to the conduction "
   "band leaves exactly one hole behind, so n = p = n<sub>i</sub>.",
   trap="Doping is what breaks the equality: n-type has n &gt; p and p-type "
        "has p &gt; n, but np = n<sub>i</sub>&sup2; still holds in both."),
 Q(P, 'Thermodynamics',
   "The efficiency of a Carnot engine working between 500 K and 300 K is",
   ["20%", "40%", "60%", "80%"], 2,
   "A Carnot engine's efficiency depends only on the two reservoir "
   "temperatures: &eta; = 1 &minus; T<sub>C</sub>/T<sub>H</sub> = "
   "1 &minus; 300/500 = 1 &minus; 0.6 = 0.4, which is 40%. No real engine "
   "working between the same two temperatures can beat this.",
   trap="Temperatures must be absolute, and the <i>cold</i> one goes on top. "
        "Using 1 &minus; 500/300 gives a negative efficiency.",
   chk=lambda: pick(100*(1 - 300/500.0), [20, 40, 60, 80])),
 Q(P, 'Kinetic Theory of Gases',
   "The degrees of freedom of a diatomic gas molecule at room temperature, "
   "ignoring vibration, are",
   ["3", "5", "6", "7"], 2,
   "Three translational plus two rotational &mdash; rotation about the bond "
   "axis has negligible moment of inertia. That gives "
   "&gamma; = 1 + 2/5 = 1.4.",
   trap="The vibrational pair only becomes available at high temperature, "
        "which is why &gamma; for a diatomic gas drifts from 1.4 towards 1.29 "
        "when it is heated hard."),
 Q(P, 'Oscillations',
   "A simple pendulum is taken to a height equal to the radius of the Earth. "
   "Its period becomes",
   ["twice", "half", "four times", "unchanged"], 1,
   "g at height h is g(R/(R+h))&sup2;, which at h = R is g/4. Since "
   "T &prop; 1/&radic;g, the period doubles.",
   trap="g falls by four, and the square root halves that to a factor of two. "
        "Applying the factor of four directly to T gives option 3.",
   chk=lambda: pick(math.sqrt(4.0), [2, 0.5, 4, 1])),
 Q(P, 'Gravitation',
   "The ratio of the time periods of two satellites of the Earth whose orbital "
   "radii are in the ratio 1 : 4 is",
   ["1 : 2", "1 : 4", "1 : 8", "1 : 16"], 3,
   "Kepler's third law gives T&sup2; &prop; r&sup3;, so T &prop; "
   "r&#179;&#8338;&#178;. With r in the ratio 1 : 4, T is in the ratio "
   "1 : 4&#179;&#8338;&#178; = 1 : 8.",
   trap="4&#179;&#8338;&#178; is 8, not 6. Take the cube first and the square "
        "root second, or the other way round &mdash; but do both.",
   chk=lambda: pick(4**1.5, [2, 4, 8, 16])),
 Q(P, 'Mechanical Properties of Fluids',
   "A body floats in water with one third of its volume above the surface. Its "
   "density is",
   ["333 kg m&#8315;&sup3;", "667 kg m&#8315;&sup3;",
    "1000 kg m&#8315;&sup3;", "1500 kg m&#8315;&sup3;"], 2,
   "Floating means the weight equals the buoyancy: "
   "&rho;<sub>body</sub>V g = &rho;<sub>water</sub>(2V/3)g, so "
   "&rho;<sub>body</sub> = 2/3 &times; 1000 = 667 kg m&#8315;&sup3;.",
   trap="The submerged fraction is two thirds, not one third. The fraction "
        "<i>above</i> the surface is what the question gives.",
   chk=lambda: pick(round(2/3.0*1000), [333, 667, 1000, 1500])),
 Q(P, 'Work, Energy and Power',
   "Which of the following is <b>not</b> a conservative force?",
   ["gravitational force", "electrostatic force", "spring force",
    "air resistance"], 4,
   "A conservative force does zero net work round any closed path, so a "
   "potential energy can be defined for it. Air resistance always opposes the "
   "motion, so it takes energy on the way out and again on the way back.",
   trap="The spring force is conservative despite being a contact force &mdash; "
        "&frac12;kx&sup2; is its potential energy."),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(P, 'Rotational Motion',
   "Three point masses of 1 kg each are placed at the vertices of an "
   "equilateral triangle of side 1 m. The moment of inertia of the system about "
   "an axis through one vertex and perpendicular to the plane of the triangle "
   "is ______ kg m&sup2;.",
   2, "The mass at the axis contributes nothing; the other two are each 1 m "
      "away. I = 1(1)&sup2; + 1(1)&sup2; = 2 kg m&sup2;.",
   trap="Only the perpendicular distance from the <i>axis</i> counts, and the "
       "mass sitting on the axis has zero. The axis is through a vertex, not "
       "the centroid.",
   chk=lambda: 1*1**2 + 1*1**2),
 N(P, 'Thermal Properties and Calorimetry',
   "How much heat, in kJ, is needed to convert 100 g of ice at 0&deg;C "
   "completely into water at 0&deg;C? (Latent heat of fusion of ice = "
   "334 J g&#8315;&sup1;)",
   33.4, "Q = mL = 100 &times; 334 = 33400 J = 33.4 kJ. No temperature change "
         "takes place, so there is no mc&Delta;T term.",
   tol=0.1,
   trap="A phase change happens at constant temperature, so the specific heat "
        "never enters. Adding an mc&Delta;T term with &Delta;T = 0 is "
        "harmless; looking for a &Delta;T that is not there is not.",
   chk=lambda: 100*334/1000.0),
 N(P, 'Laws of Motion',
   "Two blocks of 3 kg and 2 kg are in contact on a frictionless horizontal "
   "surface. A horizontal force of 10 N is applied to the 3 kg block. The "
   "contact force between the blocks is ______ N.",
   4, "The pair accelerates together: a = 10/5 = 2 m s&#8315;&sup2;. The only "
      "force on the 2 kg block is the contact force, so N = 2 &times; 2 = 4 N.",
   trap="Apply Newton's second law to the block that is <i>not</i> pushed &mdash; "
       "it has only one horizontal force on it, so the arithmetic is one line.",
   chk=lambda: 2*(10/(3+2.0))),
 N(P, 'Mechanical Properties of Solids',
   "A wire of length L and area A is stretched by a force F, producing an "
   "extension of 2 mm. A second wire of the same material but twice the length "
   "and twice the cross-sectional area is stretched by the same force. Its "
   "extension is ______ mm.",
   2, "&Delta;l = FL/AY. Doubling L doubles the extension and doubling A "
      "halves it, so the two changes cancel exactly.",
   trap="Both dimensions changed, and in opposite directions. Changing only "
       "one of them gives 4 mm or 1 mm.",
   chk=lambda: 2 * (2.0/2.0)),
 N(P, 'Units, Dimensions, Errors and Experimental Skills',
   "If force F, length L and time T are taken as the fundamental quantities, "
   "the dimensional formula of mass is "
   "[F&#7506; L&#7495; T&#7580;]. The value of a + b + c is ______.",
   2, "F = MLT&#8315;&sup2;, so M = F L&#8315;&sup1; T&sup2;. Reading off the "
      "exponents, a = 1, b = &minus;1 and c = 2, so "
      "a + b + c = 1 &minus; 1 + 2 = 2.",
   trap="Invert the defining relation for the quantity asked about before "
        "reading any exponent off it. And the exponents are added <i>with "
        "their signs</i> &mdash; taking magnitudes gives 4.",
   chk=lambda: 1 + (-1) + 2),
]
