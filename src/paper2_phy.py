# -*- coding: utf-8 -*-
"""Mock Paper 2 -- Physics.  Heavier on the calculation."""
import math
from paper_lib import Q, N, pick

P = 'Physics'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(P, 'Ray Optics',
   "A glass slab of thickness 6 cm and refractive index 1.5 is placed in the "
   "path of light. The lateral shift suffered by a ray incident normally is",
   ["4 cm", "2 cm", "zero", "6 cm"], 3,
   "A ray entering along the normal has i = 0, so r = 0 and the ray is not bent "
   "at all. There is no lateral shift. (The apparent <i>depth</i> does change, "
   "by t(1 &minus; 1/n) = 2 cm, but that is not what is asked.)",
   trap="The 2 cm of normal shift is on offer as option 2. Lateral shift is "
        "sideways displacement and needs a non-zero angle of incidence."),
 Q(P, 'Capacitance',
   "A parallel plate capacitor of capacitance C is charged to a potential V and "
   "then isolated. The separation between the plates is then doubled. The work "
   "done in separating the plates is",
   ["CV&sup2;/2", "CV&sup2;", "CV&sup2;/4", "2CV&sup2;"], 1,
   "Isolated, so Q = CV is fixed. Doubling d halves the capacitance to C/2. "
   "Energy goes from Q&sup2;/2C to Q&sup2;/(2 &times; C/2) = Q&sup2;/C, so it "
   "<i>doubles</i>. The increase, which is the work done against the "
   "attraction between the plates, is Q&sup2;/2C = CV&sup2;/2.",
   trap="With Q fixed use U = Q&sup2;/2C, not &frac12;CV&sup2; &mdash; V is the "
        "quantity that changed.",
   chk=lambda: pick(1*1**2/1 - 1*1**2/2, [0.5, 1, 0.25, 2])),
 Q(P, 'Capacitance',
   "Two capacitors of 4 &micro;F and 6 &micro;F are connected in parallel across "
   "a 100 V supply. The total energy stored is",
   ["0.05 J", "0.5 J", "5 J", "0.005 J"], 1,
   "In parallel C = 10 &micro;F. U = &frac12;CV&sup2; = "
   "&frac12;(10 &times; 10&#8315;&#8310;)(10&#8308;) = 0.05 J.",
   trap="&micro;F is 10&#8315;&#8310;, and the voltage is squared. Dropping one "
        "power of ten anywhere moves the answer by a whole option.",
   chk=lambda: pick(0.5*10e-6*100**2, [0.05, 0.5, 5, 0.005])),
 Q(P, 'Rotational Motion',
   "A uniform rod of mass M and length L is free to rotate about a horizontal "
   "axis through one end. It is released from the horizontal position. Its "
   "angular acceleration at that instant is",
   ["g/L", "3g/2L", "2g/3L", "g/2L"], 2,
   "The weight acts at the centre, so the torque is MgL/2. The moment of "
   "inertia about the end is ML&sup2;/3. Then "
   "&alpha; = &tau;/I = (MgL/2)/(ML&sup2;/3) = 3g/2L.",
   trap="ML&sup2;/3 is about the <b>end</b>; ML&sup2;/12 is about the centre. "
        "Using the wrong one makes &alpha; four times too large.",
   chk=lambda: pick((1*9.8*1/2)/(1*1**2/3)/9.8, [1, 1.5, 2/3.0, 0.5])),
 Q(P, 'Rotational Motion',
   "A solid cylinder rolls without slipping down an incline of angle 30&deg;. "
   "Its acceleration is (g = 10 m s&#8315;&sup2;)",
   ["10/3 m s&#8315;&sup2;", "5 m s&#8315;&sup2;", "10/7 m s&#8315;&sup2;",
    "2.5 m s&#8315;&sup2;"], 1,
   "a = g sin&theta;/(1 + k&sup2;/R&sup2;) with k&sup2;/R&sup2; = &frac12; for "
   "a solid cylinder: a = 10(0.5)/(1.5) = 10/3 m s&#8315;&sup2;.",
   trap="1 + &frac12; = 3/2 in the denominator, so the answer is two-thirds of "
        "g sin&theta;. Dividing by &frac12; instead gives 10.",
   chk=lambda: pick(10*0.5/(1+0.5), [10/3.0, 5, 10/7.0, 2.5])),
 Q(P, 'Electrostatics',
   "A charge of 4 &micro;C is placed at the centre of a cube of side 10 cm. The "
   "electric flux through one face is",
   ["4 &times; 10&#8315;&#8310;/6&epsilon;&#8320;",
    "4 &times; 10&#8315;&#8310;/&epsilon;&#8320;",
    "4 &times; 10&#8315;&#8310;/8&epsilon;&#8320;",
    "zero"], 1,
   "Gauss's law gives a total flux q/&epsilon;&#8320; through the closed cube. "
   "By symmetry the six faces share it equally, so each gets "
   "q/6&epsilon;&#8320;.",
   trap="The side length never enters. Flux through a closed surface depends "
        "only on the charge inside, not on the size or shape of the box."),
 Q(P, 'Current Electricity',
   "Twelve identical wires each of resistance 6 &Omega; are joined to form a "
   "cube. The resistance between two diagonally opposite corners of the cube is",
   ["5 &Omega;", "6 &Omega;", "12 &Omega;", "3 &Omega;"], 1,
   "By symmetry the body diagonal gives 5R/6 = 5(6)/6 = 5 &Omega;. The current "
   "splits three ways, then six ways, then three ways again: "
   "R/3 + R/6 + R/3 = 5R/6.",
   trap="The three standard cube answers are 5R/6 across the body diagonal, "
        "3R/4 across a face diagonal and 7R/12 across an edge. They are worth "
        "memorising; deriving one in an exam costs several minutes.",
   chk=lambda: pick(5*6/6.0, [5, 6, 12, 3])),
 Q(P, 'Moving Charges and Magnetism',
   "A proton and an alpha particle, accelerated through the same potential "
   "difference, enter a uniform magnetic field perpendicular to their velocity. "
   "The ratio of the radii of their circular paths r<sub>p</sub> : "
   "r<sub>&alpha;</sub> is",
   ["1 : 1", "1 : &radic;2", "&radic;2 : 1", "1 : 2"], 2,
   "r = mv/qB = &radic;(2mV/q)/B, so r &prop; &radic;(m/q). For the alpha "
   "particle m is 4 times and q is 2 times, so &radic;(m/q) is "
   "&radic;2 times the proton's. The ratio is 1 : &radic;2.",
   trap="Both the mass and the charge change. Taking only the mass gives "
        "1 : 2.",
   chk=lambda: pick(math.sqrt(1/1.0)/math.sqrt(4/2.0),
                    [1, 1/math.sqrt(2), math.sqrt(2), 0.5])),
 Q(P, 'Electromagnetic Induction',
   "A rod of length 1 m rotates about one end in a horizontal plane at 10 rad "
   "s&#8315;&sup1; in a vertical magnetic field of 0.5 T. The emf between the "
   "ends of the rod is",
   ["2.5 V", "5 V", "10 V", "0.5 V"], 1,
   "&epsilon; = &frac12;B&omega;L&sup2; = &frac12;(0.5)(10)(1)&sup2; = 2.5 V.",
   trap="The factor of a half is because different parts of the rod move at "
        "different speeds; the mean speed is &omega;L/2. Using B&omega;L&sup2; "
        "gives twice the answer.",
   chk=lambda: pick(0.5*0.5*10*1**2, [2.5, 5, 10, 0.5])),
 Q(P, 'Alternating Current',
   "In a series LCR circuit R = 30 &Omega;, X<sub>L</sub> = 80 &Omega; and "
   "X<sub>C</sub> = 40 &Omega;. The power factor is",
   ["0.6", "0.8", "0.5", "1.0"], 1,
   "Z = &radic;(R&sup2; + (X<sub>L</sub> &minus; X<sub>C</sub>)&sup2;) = "
   "&radic;(900 + 1600) = 50 &Omega;. The power factor is cos&phi; = R/Z = "
   "30/50 = 0.6.",
   trap="Subtract the reactances before squaring. Squaring each and adding all "
        "three gives the wrong Z.",
   chk=lambda: pick(30/math.hypot(30, 80-40), [0.6, 0.8, 0.5, 1.0])),
 Q(P, 'Electromagnetic Waves',
   "The amplitude of the magnetic field in a plane electromagnetic wave is "
   "2 &times; 10&#8315;&#8311; T. The amplitude of its electric field is",
   ["60 V m&#8315;&sup1;", "6 V m&#8315;&sup1;", "600 V m&#8315;&sup1;",
    "0.6 V m&#8315;&sup1;"], 1,
   "E&#8320; = cB&#8320; = (3 &times; 10&#8312;)(2 &times; 10&#8315;&#8311;) = "
   "60 V m&#8315;&sup1;.",
   trap="The two fields of an electromagnetic wave are in phase and related by "
        "the speed of light, not by &micro;&#8320; or &epsilon;&#8320; "
        "separately.",
   chk=lambda: pick(3e8*2e-7, [60, 6, 600, 0.6])),
 Q(P, 'Wave Optics',
   "In a Young's double slit experiment the slits are 0.5 mm apart and the "
   "screen is 1 m away. With light of wavelength 500 nm, the distance between "
   "the third bright fringe and the central maximum is",
   ["1 mm", "2 mm", "3 mm", "0.5 mm"], 3,
   "&beta; = &lambda;D/d = (500 &times; 10&#8315;&#8313;)(1)/(0.5 &times; "
   "10&#8315;&sup3;) = 10&#8315;&sup3; m = 1 mm. The third bright fringe is at "
   "3&beta; = 3 mm.",
   trap="&beta; is the spacing between <i>consecutive</i> fringes. The nth "
        "fringe is at n&beta; from the centre.",
   chk=lambda: pick(3*500e-9*1/0.5e-3*1000, [1, 2, 3, 0.5])),
 Q(P, 'Dual Nature of Matter and Radiation',
   "An electron is accelerated from rest through 100 V. Its de Broglie "
   "wavelength is nearest to",
   ["1.2 &Aring;", "12 &Aring;", "0.12 &Aring;", "120 &Aring;"], 1,
   "&lambda; = 12.27/&radic;V &Aring; for an electron accelerated through V "
   "volts. With V = 100, &lambda; = 12.27/10 = 1.227 &Aring;.",
   trap="12.27/&radic;V is worth memorising; deriving it from "
        "h/&radic;(2meV) costs a minute and three chances to slip a power of "
        "ten.",
   chk=lambda: pick(12.27/math.sqrt(100), [1.2, 12, 0.12, 120], tol=0.05)),
 Q(P, 'Atoms',
   "The wavelength of the first line of the Balmer series of hydrogen is "
   "6563 &Aring;. The wavelength of the first line of the Lyman series is "
   "nearest to",
   ["1215 &Aring;", "2430 &Aring;", "4860 &Aring;", "912 &Aring;"], 1,
   "1/&lambda; = R(1/n&#8321;&sup2; &minus; 1/n&#8322;&sup2;). Balmer's first "
   "line is 3&rarr;2, giving 5R/36; Lyman's first is 2&rarr;1, giving 3R/4. "
   "The ratio of wavelengths is (5/36)/(3/4) = 5/27, so "
   "&lambda; = 6563 &times; 5/27 &asymp; 1215 &Aring;.",
   trap="Form the ratio rather than computing R. The constant cancels and the "
        "arithmetic becomes two fractions.",
   chk=lambda: pick(6563*(5/36.0)/(3/4.0), [1215, 2430, 4860, 912], tol=0.01)),
 Q(P, 'Nuclei',
   "The binding energy per nucleon of &sup2;H is 1.1 MeV and of &#8308;He is "
   "7.0 MeV. The energy released when two deuterons fuse to form a helium "
   "nucleus is",
   ["23.6 MeV", "11.8 MeV", "5.9 MeV", "28.0 MeV"], 1,
   "Initial binding energy = 2 &times; 2 &times; 1.1 = 4.4 MeV; final = "
   "4 &times; 7.0 = 28.0 MeV. The energy released is the gain in binding "
   "energy, 28.0 &minus; 4.4 = 23.6 MeV.",
   trap="Binding energy per <i>nucleon</i> must be multiplied by the mass "
        "number before it can be compared. Subtracting 7.0 &minus; 1.1 "
        "directly gives 5.9, which is option 3.",
   chk=lambda: pick(4*7.0 - 2*2*1.1, [23.6, 11.8, 5.9, 28.0])),
 Q(P, 'Semiconductor Electronics',
   "In a full-wave rectifier fed from a 50 Hz supply, the ripple frequency of "
   "the output is",
   ["50 Hz", "100 Hz", "25 Hz", "zero"], 2,
   "A full-wave rectifier inverts the negative half-cycles instead of "
   "discarding them, so the output peaks twice per input cycle: 100 Hz.",
   trap="A <i>half</i>-wave rectifier gives 50 Hz, because it throws the "
        "negative half away. Read which rectifier is meant."),
 Q(P, 'Thermodynamics',
   "An ideal monatomic gas is compressed adiabatically to one eighth of its "
   "volume. Its temperature becomes",
   ["4 times", "8 times", "2 times", "unchanged"], 1,
   "For an adiabatic change TV^(&gamma;&minus;1) is constant, and "
   "&gamma; = 5/3 for a monatomic gas, so &gamma; &minus; 1 = 2/3. "
   "T&#8322;/T&#8321; = (V&#8321;/V&#8322;)^(2/3) = 8^(2/3) = 4.",
   trap="&gamma; &minus; 1, not &gamma;. Using 5/3 gives 8^(5/3) = 32, which is "
        "not even offered &mdash; a sign you have the wrong exponent.",
   chk=lambda: pick(8**(2/3.0), [4, 8, 2, 1])),
 Q(P, 'Kinetic Theory of Gases',
   "The ratio of the root-mean-square speeds of hydrogen and oxygen molecules "
   "at the same temperature is",
   ["4 : 1", "1 : 4", "16 : 1", "1 : 16"], 1,
   "v<sub>rms</sub> = &radic;(3RT/M), so at a common temperature "
   "v &prop; 1/&radic;M. With M = 2 and 32, the ratio is "
   "&radic;(32/2) = &radic;16 = 4.",
   trap="The lighter gas is the <i>faster</i> one, so hydrogen comes first in "
        "the ratio. The square root halves the exponent: a sixteenfold mass "
        "ratio gives a fourfold speed ratio.",
   chk=lambda: pick(math.sqrt(32/2.0), [4, 0.25, 16, 1/16.0])),
 Q(P, 'Oscillations',
   "Two springs of force constants k and 2k are joined in series and a mass m "
   "hangs from the combination. The period of oscillation is",
   ["2&pi;&radic;(3m/2k)", "2&pi;&radic;(2m/3k)", "2&pi;&radic;(m/3k)",
    "2&pi;&radic;(3m/k)"], 1,
   "In series 1/k<sub>eff</sub> = 1/k + 1/2k = 3/2k, so "
   "k<sub>eff</sub> = 2k/3. Then "
   "T = 2&pi;&radic;(m/k<sub>eff</sub>) = 2&pi;&radic;(3m/2k).",
   trap="Springs in series add like capacitors in series, not like resistors. "
        "Adding the constants directly gives 3k and the wrong answer.",
   chk=lambda: pick(3*1/(2*1.0), [3/2.0, 2/3.0, 1/3.0, 3])),
 Q(P, 'Waves and Sound',
   "A string of length 1 m fixed at both ends vibrates in its third harmonic. "
   "The number of nodes, counting the two ends, is",
   ["3", "4", "5", "6"], 2,
   "The nth harmonic of a string fixed at both ends has n antinodes and "
   "n + 1 nodes. For n = 3 that is 4 nodes, at 0, 1/3, 2/3 and 1 m.",
   trap="Counting only the interior nodes gives 2. The question says to count "
        "the fixed ends, which are always nodes."),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(P, 'Work, Energy and Power',
   "A pump raises 600 kg of water per minute through a height of 10 m and "
   "delivers it with a speed of 10 m s&#8315;&sup1;. The power of the pump is "
   "______ kW. (g = 10 m s&#8315;&sup2;)",
   1.5, "Per second the pump lifts 10 kg. Potential energy given per second = "
        "10 &times; 10 &times; 10 = 1000 W; kinetic energy per second = "
        "&frac12;(10)(100) = 500 W. Total 1500 W = 1.5 kW.",
   tol=0.01,
   trap="The water leaves with kinetic energy as well as height, and both must "
        "be paid for. Dropping the kinetic term gives 1.0 kW.",
   chk=lambda: (600/60.0*10*10 + 0.5*(600/60.0)*10**2)/1000),
 N(P, 'Laws of Motion',
   "A block of mass 5 kg is pulled along a rough horizontal floor by a force of "
   "30 N acting at 60&deg; above the horizontal. If the coefficient of kinetic "
   "friction is 0.2, the acceleration of the block is ______ m s&#8315;&sup2;. "
   "(g = 10 m s&#8315;&sup2;)",
   2, "Horizontal component 30 cos60&deg; = 15 N; vertical component "
      "30 sin60&deg; = 25.98 N, which <i>reduces</i> the normal force to "
      "50 &minus; 25.98 = 24.02 N. Friction = 0.2 &times; 24.02 = 4.80 N. "
      "a = (15 &minus; 4.80)/5 = 2.04, which rounds to 2.",
   tol=0.1,
   trap="The pull has a vertical component, so N is not mg. Using "
        "&micro;mg = 10 N gives a = 1 m s&#8315;&sup2;.",
   chk=lambda: (30*math.cos(math.radians(60))
                - 0.2*(5*10 - 30*math.sin(math.radians(60))))/5),
 N(P, 'Centre of Mass and Collisions',
   "A body of mass 2 kg moving at 6 m s&#8315;&sup1; collides head-on with a "
   "stationary body of mass 4 kg and they stick together. The kinetic energy "
   "lost in the collision is ______ J.",
   24, "Momentum: 2(6) = 6v, so v = 2 m s&#8315;&sup1;. Initial kinetic energy "
       "= &frac12;(2)(36) = 36 J; final = &frac12;(6)(4) = 12 J. The loss is "
       "24 J.",
   trap="Momentum is conserved and kinetic energy is not &mdash; that is what "
        "makes the collision perfectly inelastic. Using energy conservation to "
        "find v gives a different and wrong speed.",
   chk=lambda: 0.5*2*6**2 - 0.5*6*(2*6/6.0)**2),
 N(P, 'Gravitation',
   "The escape velocity from the surface of the Earth is 11.2 km s&#8315;&sup1;. "
   "The escape velocity from a planet of the same density but twice the radius "
   "is ______ km s&#8315;&sup1;.",
   22.4, "v<sub>e</sub> = &radic;(2GM/R), and at fixed density "
         "M &prop; R&sup3;, so v<sub>e</sub> &prop; R. Doubling the radius "
         "doubles the escape velocity.",
   tol=0.05,
   trap="At fixed <i>mass</i> the escape velocity would fall as "
        "1/&radic;R. The question fixes the density instead, which reverses "
        "the dependence.",
   chk=lambda: 11.2*2),
 N(P, 'Units, Dimensions, Errors and Experimental Skills',
   "In a screw gauge the pitch is 1 mm and there are 100 divisions on the "
   "circular scale. If the main scale reads 2 mm and the 45th division of the "
   "circular scale coincides with the reference line, the reading is ______ mm.",
   2.45, "Least count = pitch/divisions = 1/100 = 0.01 mm. Reading = "
         "2 + 45 &times; 0.01 = 2.45 mm.",
   tol=0.005,
   trap="The least count is the pitch divided by the number of divisions, not "
        "multiplied. And no zero error is given here, so none is to be "
        "subtracted.",
   chk=lambda: 2 + 45*(1/100.0)),
]
