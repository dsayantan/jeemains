# -*- coding: utf-8 -*-
"""Mock Paper 1 -- Physics.  20 Section A + 5 Section B."""
import math
from paper_lib import Q, N, pick

P = 'Physics'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(P, 'Ray Optics',
   "An object is placed 15 cm in front of a concave mirror of focal length 10 cm. "
   "The image formed is",
   ["virtual, erect and 2 times the object",
    "real, inverted and 2 times the object",
    "real, inverted and 3 times the object",
    "virtual, erect and 3 times the object"], 2,
   "Use 1/v + 1/u = 1/f with the sign convention u = &minus;15 cm, "
   "f = &minus;10 cm. Then 1/v = 1/(&minus;10) &minus; 1/(&minus;15) = "
   "&minus;1/30, so v = &minus;30 cm &mdash; 30 cm in front of the mirror, so "
   "the image is real. Magnification m = &minus;v/u = &minus;(&minus;30)/"
   "(&minus;15) = &minus;2: inverted and twice the size.",
   trap="The object is between f and 2f, which for a concave mirror always gives "
        "a real, inverted, magnified image beyond 2f. Knowing the five standard "
        "positions saves the algebra.",
   chk=lambda: pick(1/(1/-10.0 - 1/-15.0), [30, -30, -20, 20]) and 2),
 Q(P, 'Ray Optics',
   "A ray of light travelling in a medium of refractive index 3/2 strikes the "
   "boundary with air. The largest angle of incidence for which the ray still "
   "emerges into the air is nearest to",
   ["30&deg;", "42&deg;", "48&deg;", "60&deg;"], 2,
   "The ray emerges only up to the critical angle, where sin C = 1/n = 2/3. "
   "So C = sin&#8315;&sup1;(0.667) &asymp; 41.8&deg;.",
   trap="Beyond C there is no refracted ray at all &mdash; the light is totally "
        "internally reflected. Writing sin C = n rather than 1/n gives a value "
        "greater than 1 and should stop you immediately.",
   chk=lambda: pick(round(math.degrees(math.asin(2/3.0))), [30, 42, 48, 60])),
 Q(P, 'Kinematics',
   "A ball is thrown vertically upward with a speed of 20 m s&#8315;&sup1; from "
   "the top of a tower 25 m high. The time it takes to reach the ground is "
   "(g = 10 m s&#8315;&sup2;)",
   ["1 s", "4 s", "5 s", "6 s"], 3,
   "Take upward as positive and the ground as the target: "
   "&minus;25 = 20t &minus; 5t&sup2;, so 5t&sup2; &minus; 20t &minus; 25 = 0, "
   "or t&sup2; &minus; 4t &minus; 5 = 0. That factorises as "
   "(t &minus; 5)(t + 1) = 0, and only t = 5 s is physical.",
   trap="One equation covers the whole flight, up and down together &mdash; "
        "there is no need to split it at the top. Taking the displacement as "
        "+25 instead of &minus;25 gives no real root.",
   chk=lambda: pick(max((20 + math.sqrt(400 + 4*5*25))/10,
                        (20 - math.sqrt(400 + 4*5*25))/10), [1, 4, 5, 6])),
 Q(P, 'Capacitance',
   "A parallel plate capacitor is charged by a battery and the battery is then "
   "disconnected. A dielectric slab of constant K is now inserted so as to fill "
   "the space completely. Which of the following decreases?",
   ["The capacitance", "The charge on the plates",
    "The potential difference across the plates",
    "The electric field just outside the plates"], 3,
   "With the battery gone the charge Q is trapped. The capacitance rises to "
   "KC&#8320;, so V = Q/C falls to V&#8320;/K and the field inside falls to "
   "E&#8320;/K with it. Capacitance rises and charge is unchanged.",
   trap="The whole chapter turns on which quantity is held fixed. Battery "
        "connected fixes V; battery disconnected fixes Q."),
 Q(P, 'Capacitance',
   "Three capacitors of 2 &micro;F, 3 &micro;F and 6 &micro;F are connected in "
   "series across a 20 V supply. The charge on the 3 &micro;F capacitor is",
   ["10 &micro;C", "20 &micro;C", "30 &micro;C", "60 &micro;C"], 2,
   "In series 1/C = 1/2 + 1/3 + 1/6 = 1, so C = 1 &micro;F. The charge is "
   "common to all three: Q = CV = 1 &times; 20 = 20 &micro;C.",
   trap="Series means the same <i>charge</i>, not the same voltage. Computing "
        "3 &times; 20 = 60 &micro;C treats the 3 &micro;F as if the whole 20 V "
        "were across it.",
   chk=lambda: pick(20/(1/2.0 + 1/3.0 + 1/6.0), [10, 20, 30, 60])),
 Q(P, 'Rotational Motion',
   "A solid sphere and a hollow sphere of the same mass and radius are released "
   "from rest at the top of the same incline and roll down without slipping. "
   "Which reaches the bottom first, and why?",
   ["The hollow sphere, because it has the larger moment of inertia",
    "The solid sphere, because a smaller fraction of its energy goes into "
    "rotation",
    "They arrive together, because the mass and radius are the same",
    "The solid sphere, because it experiences more friction"], 2,
   "For rolling without slipping a = g sin&theta;/(1 + k&sup2;/R&sup2;). The "
   "solid sphere has k&sup2;/R&sup2; = 2/5 and the hollow one 2/3, so the solid "
   "sphere has the larger acceleration. Physically, less of its kinetic energy "
   "is tied up in rotation, so more is left for translation.",
   trap="Mass and radius cancel out entirely. What decides the race is the "
        "<i>shape</i>, through k&sup2;/R&sup2;."),
 Q(P, 'Rotational Motion',
   "A disc of moment of inertia 2 kg m&sup2; is rotating at 10 rad s&#8315;&sup1;. "
   "A second disc of moment of inertia 3 kg m&sup2;, initially at rest, is "
   "dropped coaxially onto it. The common angular speed is",
   ["4 rad s&#8315;&sup1;", "5 rad s&#8315;&sup1;", "6 rad s&#8315;&sup1;",
    "10 rad s&#8315;&sup1;"], 1,
   "No external torque acts about the axis, so angular momentum is conserved: "
   "I&#8321;&omega;&#8321; = (I&#8321; + I&#8322;)&omega;. "
   "&omega; = 2(10)/5 = 4 rad s&#8315;&sup1;.",
   trap="Kinetic energy is <i>not</i> conserved here &mdash; the two discs slip "
        "against each other until they match. Using &frac12;I&omega;&sup2; gives "
        "the wrong answer.",
   chk=lambda: pick(2*10/(2.0+3.0), [4, 5, 6, 10])),
 Q(P, 'Semiconductor Electronics',
   "In a common-emitter npn transistor amplifier the collector current is 5.0 mA "
   "and the base current is 50 &micro;A. The current gain &beta; is",
   ["50", "100", "250", "0.01"], 2,
   "&beta; = I<sub>C</sub>/I<sub>B</sub> = 5.0 &times; 10&#8315;&sup3; / "
   "(50 &times; 10&#8315;&#8310;) = 100.",
   trap="&beta; is collector over <i>base</i>; &alpha; is collector over "
        "emitter and is just under 1. Mixing them up is the usual slip.",
   chk=lambda: pick(5.0e-3/50e-6, [50, 100, 250, 0.01])),
 Q(P, 'Thermodynamics',
   "One mole of an ideal monatomic gas is taken through an isothermal expansion "
   "at temperature T during which it does work W. The heat absorbed by the gas is",
   ["0", "W", "3W/2", "5W/2"], 2,
   "Isothermal means &Delta;T = 0, and for an ideal gas the internal energy "
   "depends only on T, so &Delta;U = 0. The first law &Delta;Q = &Delta;U + W "
   "then gives &Delta;Q = W.",
   trap="&Delta;U = 0 because the <i>temperature</i> is constant, not because "
        "no heat flows. Confusing isothermal with adiabatic gives option 1."),
 Q(P, 'Electrostatics',
   "Three charges +q, +q and &minus;q are placed at the vertices of an "
   "equilateral triangle of side a. The magnitude of the force on the "
   "&minus;q charge is",
   ["kq&sup2;/a&sup2;", "&radic;2 kq&sup2;/a&sup2;", "&radic;3 kq&sup2;/a&sup2;",
    "2kq&sup2;/a&sup2;"], 3,
   "Each +q attracts the &minus;q with F = kq&sup2;/a&sup2;, and the two forces "
   "are at 60&deg; to each other. The resultant is "
   "2F cos 30&deg; = &radic;3 kq&sup2;/a&sup2;.",
   trap="Add them as vectors at the angle of the triangle, not as numbers. The "
        "angle between the two forces is 60&deg;, so the half-angle is 30&deg;.",
   chk=lambda: pick(2*math.cos(math.radians(30)), [1, 2**0.5, 3**0.5, 2])),
 Q(P, 'Wave Optics',
   "In a Young's double slit experiment the whole apparatus is immersed in water "
   "of refractive index 4/3. The fringe width",
   ["increases by a factor 4/3", "decreases by a factor 4/3",
    "is unchanged", "decreases by a factor 16/9"], 2,
   "&beta; = &lambda;D/d, and in a medium the wavelength becomes &lambda;/n. So "
   "the fringe width shrinks by the same factor n = 4/3.",
   trap="The frequency does not change on entering a medium; the wavelength "
        "does. Fringe width follows the wavelength."),
 Q(P, 'Dual Nature of Matter and Radiation',
   "The stopping potential in a photoelectric experiment is plotted against the "
   "frequency of the incident light. The slope of the straight line gives",
   ["the work function of the metal", "Planck's constant divided by the "
    "electronic charge", "the threshold frequency",
    "Planck's constant multiplied by the electronic charge"], 2,
   "eV&#8320; = h&nu; &minus; &phi;&#8320; rearranges to "
   "V&#8320; = (h/e)&nu; &minus; &phi;&#8320;/e. So the slope is h/e and the "
   "intercept on the V&#8320; axis is &minus;&phi;&#8320;/e.",
   trap="The slope is the <b>same for every metal</b> &mdash; it contains only "
        "universal constants. Only the intercept moves."),
 Q(P, 'Units, Dimensions, Errors and Experimental Skills',
   "The percentage errors in the measurement of mass and speed of a body are 2% "
   "and 3% respectively. The maximum percentage error in the kinetic energy is",
   ["5%", "8%", "11%", "6%"], 2,
   "K = &frac12;mv&sup2;, so &Delta;K/K = &Delta;m/m + 2&Delta;v/v = "
   "2% + 2(3%) = 8%.",
   trap="A power multiplies the error by that power. Adding 2% and 3% without "
        "doubling the speed term gives option 1.",
   chk=lambda: pick(2 + 2*3, [5, 8, 11, 6])),
 Q(P, 'Gravitation',
   "A satellite is moved from a circular orbit of radius r to one of radius 2r "
   "about the Earth. Its total energy",
   ["halves", "doubles", "increases (becomes less negative)",
    "is unchanged"], 3,
   "For a circular orbit E = &minus;GMm/2r. Doubling r makes E = "
   "&minus;GMm/4r, which is <i>half as negative</i> &mdash; so the total energy "
   "has increased, which is why work must be done to raise the orbit.",
   trap="&lsquo;Halves&rsquo; is true of the magnitude and false of the value. "
        "With a negative quantity, say which you mean."),
 Q(P, 'Mechanical Properties of Fluids',
   "Water flows through a horizontal pipe whose cross-section narrows to one "
   "quarter of its original area. If the speed in the wide part is v, the "
   "pressure drop between the wide and the narrow part is",
   ["(3/2)&rho;v&sup2;", "(15/2)&rho;v&sup2;", "(1/2)&rho;v&sup2;",
    "8&rho;v&sup2;"], 2,
   "Continuity gives the narrow speed as 4v. Bernoulli along a horizontal pipe: "
   "&Delta;p = &frac12;&rho;(16v&sup2; &minus; v&sup2;) = "
   "(15/2)&rho;v&sup2;.",
   trap="Quarter the <i>area</i> means four times the speed, and the speed is "
        "squared in Bernoulli &mdash; so the pressure term goes up sixteenfold, "
        "not fourfold.",
   chk=lambda: pick(0.5*(16-1), [1.5, 7.5, 0.5, 8])),
 Q(P, 'Electromagnetic Induction',
   "A coil of 100 turns and area 0.02 m&sup2; is held with its plane "
   "perpendicular to a magnetic field which falls uniformly from 0.5 T to zero in "
   "0.1 s. The average induced emf is",
   ["0.1 V", "1 V", "10 V", "0.01 V"], 3,
   "&epsilon; = N A |dB/dt| = 100 &times; 0.02 &times; (0.5/0.1) = "
   "2 &times; 5 = 10 V.",
   trap="The plane is perpendicular to B, so the normal is <i>along</i> B and "
        "cos&theta; = 1. If the question said the plane was parallel to B the "
        "flux would be zero throughout and the emf zero.",
   chk=lambda: pick(100*0.02*(0.5/0.1), [0.1, 1, 10, 0.01])),
 Q(P, 'Current Electricity',
   "A wire of resistance R is stretched uniformly until its length is doubled. "
   "Its new resistance is",
   ["2R", "R/2", "4R", "R/4"], 3,
   "Stretching conserves the volume, so doubling the length halves the area. "
   "R = &rho;L/A, and the length doubles while the area halves: the resistance "
   "goes up by four.",
   trap="R &prop; L&sup2; when the volume is fixed. Treating the area as "
        "unchanged gives 2R.",
   chk=lambda: pick(2.0**2, [2, 0.5, 4, 0.25])),
 Q(P, 'Work, Energy and Power',
   "A body of mass 2 kg moving at 10 m s&#8315;&sup1; is brought to rest by a "
   "constant force in 5 m. The magnitude of the force is",
   ["10 N", "20 N", "40 N", "100 N"], 2,
   "Work&ndash;energy theorem: &minus;Fs = 0 &minus; &frac12;mv&sup2;, so "
   "F = mv&sup2;/2s = 2(100)/(2 &times; 5) = 20 N.",
   trap="Going via the acceleration works too but takes two steps. The "
        "work&ndash;energy theorem gets there in one because the time is never "
        "asked for.",
   chk=lambda: pick(2*10.0**2/(2*5), [10, 20, 40, 100])),
 Q(P, 'Laws of Motion',
   "A block of mass m rests on a rough horizontal surface with coefficient of "
   "static friction &micro;. A horizontal force equal to half the limiting "
   "friction is applied. The friction acting on the block is",
   ["&micro;mg", "&micro;mg/2", "zero", "2&micro;mg"], 2,
   "Static friction is <i>self-adjusting</i>: it takes whatever value is needed "
   "to keep the block in equilibrium, up to its limit &micro;mg. The applied "
   "force is &micro;mg/2, so the friction is &micro;mg/2 as well.",
   trap="&micro;mg is the <b>maximum</b> static friction, not its actual value. "
        "It only equals &micro;mg at the point of slipping."),
 Q(P, 'Oscillations',
   "The displacement of a particle in SHM is x = 5 sin(4&pi;t + &pi;/6) cm. Its "
   "maximum acceleration is",
   ["20&pi; cm s&#8315;&sup2;", "80&pi;&sup2; cm s&#8315;&sup2;",
    "16&pi;&sup2; cm s&#8315;&sup2;", "5&pi;&sup2; cm s&#8315;&sup2;"], 2,
   "a<sub>max</sub> = &omega;&sup2;A with &omega; = 4&pi; and A = 5 cm: "
   "16&pi;&sup2; &times; 5 = 80&pi;&sup2; cm s&#8315;&sup2;.",
   trap="The phase constant &pi;/6 never enters a maximum &mdash; it only says "
        "where the particle starts.",
   chk=lambda: pick((4*math.pi)**2*5/math.pi**2, [0, 80, 16, 5])),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(P, 'Ray Optics',
   "An equiconvex lens of refractive index 1.5 has both surfaces of radius of "
   "curvature 20 cm. Its focal length, in cm, is ______.",
   20, "Lens maker's formula: 1/f = (n &minus; 1)(1/R&#8321; &minus; "
       "1/R&#8322;) with R&#8321; = +20 cm and R&#8322; = &minus;20 cm. "
       "1/f = 0.5 &times; (1/20 + 1/20) = 0.5 &times; (1/10) = 1/20.",
   trap="For an equiconvex lens the two radii are equal in size and "
        "<b>opposite in sign</b>. Taking both as +20 gives 1/f = 0 and an "
        "infinite focal length.",
   chk=lambda: 1 / ((1.5 - 1) * (1/20.0 - 1/(-20.0)))),
 N(P, 'Capacitance',
   "A 10 &micro;F capacitor charged to 100 V is connected across an uncharged "
   "10 &micro;F capacitor. The energy lost in the process is ______ mJ.",
   25, "Charge is conserved: 1000 &micro;C on 20 &micro;F gives a common "
       "potential of 50 V. Initial energy &frac12;(10&micro;)(100)&sup2; = "
       "50 mJ; final &frac12;(20&micro;)(50)&sup2; = 25 mJ. The difference is "
       "lost as heat in the connecting wires.",
   trap="Exactly half the energy is lost whenever two <i>equal</i> capacitors "
        "share like this, however small the resistance of the wires. The loss "
        "does not depend on that resistance at all.",
   chk=lambda: (0.5*10e-6*100**2 - 0.5*20e-6*50**2) * 1000),
 N(P, 'Moving Charges and Magnetism',
   "A circular coil of 50 turns and radius 10 cm carries a current of 2 A. The "
   "magnetic field at its centre is ______ &times; 10&#8315;&#8308; T. "
   "(Take &micro;&#8320; = 4&pi; &times; 10&#8315;&#8311; T m A&#8315;&sup1; and "
   "&pi; = 3.14)",
   6.28, "B = &micro;&#8320;NI/2R = "
         "(4&pi; &times; 10&#8315;&#8311; &times; 50 &times; 2)/(2 &times; 0.1) "
         "= (1.2566 &times; 10&#8315;&#8308;)/0.2 = 6.28 &times; "
         "10&#8315;&#8308; T.",
   tol=0.02,
   trap="The field of a <i>coil</i> at its centre carries the factor N and a 2R "
        "in the denominator; the field of a long straight wire is "
        "&micro;&#8320;I/2&pi;r. Reaching for the wrong one of the two is the "
        "commonest error in this chapter. And the radius is 0.1 m, not 10.",
   chk=lambda: (4*math.pi*1e-7 * 50 * 2) / (2 * 0.1) / 1e-4),
 N(P, 'Nuclei',
   "The half-life of a radioactive sample is 20 minutes. The time in which "
   "87.5% of it decays is ______ minutes.",
   60, "87.5% gone leaves 12.5%, which is one eighth &mdash; three successive "
       "halvings. So the time is 3 &times; 20 minutes.",
   trap="Work with what is <i>left</i>, not with what has gone. 12.5% is a "
        "power of a half, so no logarithm is needed.",
   chk=lambda: 20 * math.log(1/0.125, 2)),
 N(P, 'Mechanical Properties of Solids',
   "A steel wire of length 2 m and cross-sectional area 1 mm&sup2; is stretched "
   "by 1 mm when a load is applied. If Young's modulus of steel is "
   "2 &times; 10&sup1;&sup1; N m&#8315;&sup2;, the load is ______ N.",
   100, "Y = (F/A)/(&Delta;l/l), so F = YA&Delta;l/l = "
        "(2 &times; 10&sup1;&sup1;)(10&#8315;&#8310;)(10&#8315;&sup3;)/2 = "
        "100 N.",
   trap="1 mm&sup2; is 10&#8315;&#8310; m&sup2;, not 10&#8315;&sup3;. Squared "
        "units are where this one is lost.",
   chk=lambda: 2e11 * 1e-6 * 1e-3 / 2.0),
]
