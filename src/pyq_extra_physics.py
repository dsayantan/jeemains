# -*- coding: utf-8 -*-
"""Extra verified past-paper Physics questions, for the PYQ mock papers.

Same shape and the same discipline as `pyq_physics.py` -- verbatim stem, the
paper's own options, the answer it printed, and `cite` phrases that must occur
in that question's text in `corpus/classified.json`.  They live in their own
module because the revision decks do not use them: `verify_site.py` reads only
`pyq_physics.py`, so adding to the paper bank cannot disturb the decks.

Each carries its chapter, so the papers can be built to the measured
blueprint.
"""
from pyq_extra import E

P = 'Physics'

_ALL = [
 E(P, 'Atoms', '2024-04-06', 2, 51,
   "In Franck-Hertz experiment, the first dip in the current-voltage graph for "
   "hydrogen is observed at 10.2 V. The wavelength of light emitted by hydrogen "
   "atom when excited to the first excitation level is ______ nm. "
   "(Given hc = 1245 eV nm, e = 1.6 &times; 10&#8315;&sup1;&#8313; C).",
   [],
   "The dip is at the first excitation energy, so a photon of exactly 10.2 eV is "
   "emitted on the way back down. &lambda; = hc/E = 1245/10.2 = 122.06 nm.",
   122, "(122)",
   ["Franck-Hertz", "first excitation level"],
   why="hc = 1245 eV&middot;nm is given so that no conversion to joules is "
       "needed. Converting anyway is three chances to lose a power of ten."),
 E(P, 'Mechanical Properties of Fluids', '2025-01-29', 1, 21,
   "In a hydraulic lift, the two sides have areas A&#8321; = 25 cm&sup2; and "
   "A&#8322; = 100 cm&sup2;. If a force of 100 N is applied normally on the area "
   "A&#8321;, then the force on the area A&#8322; is _______ N.",
   [],
   "Pascal's law: the pressure is the same throughout, so F&#8321;/A&#8321; = "
   "F&#8322;/A&#8322;. Then F&#8322; = 100 &times; (100/25) = 400 N.",
   400, "(400)",
   ["hydraulic lift", "applied normally"],
   why="The force is multiplied by the <i>area</i> ratio, not the linear one. "
       "Work is not multiplied: the large piston moves four times less far."),
 E(P, 'Nuclei', '2023-02-01', 2, 24,
   "Nucleus A having Z = 17 and equal number of protons and neutrons has 1.2 MeV "
   "binding energy per nucleon. Another nucleus B of Z = 12 has total 26 nucleons "
   "and 1.8 MeV binding energy per nucleons. The difference of binding energy of "
   "B and A will be ____ MeV.",
   [],
   "A has 17 protons and 17 neutrons, so its mass number is 34 and its total "
   "binding energy 1.2 &times; 34 = 40.8 MeV. B has 26 nucleons, giving "
   "1.8 &times; 26 = 46.8 MeV. The difference is 6 MeV.",
   6, "(6)",
   ["equal number of protons and neutrons", "binding energy per nucleon"],
   why="Binding energy per nucleon has to be multiplied by the mass number "
       "before the two can be compared. A's mass number is 34, not 17."),
 E(P, 'Rotational Motion', '2023-02-01', 1, 28,
   "A solid cylinder is released from rest from the top of an inclined plane of "
   "inclination 30&deg; and length 60 cm. If the cylinder rolls without slipping, "
   "its speed upon reaching the bottom of the inclined plane is __________ "
   "ms&#8315;&sup1;. (Given g = 10 ms&#8315;&sup2;)",
   [],
   "v = &radic;(2gh/(1 + k&sup2;/R&sup2;)) with k&sup2;/R&sup2; = &frac12; for a "
   "solid cylinder. The height is h = 0.60 sin30&deg; = 0.30 m, so "
   "v = &radic;(2 &times; 10 &times; 0.30 / 1.5) = &radic;4 = 2 ms&#8315;&sup1;.",
   2, "(2)",
   ["solid cylinder is released from rest", "rolls without slipping"],
   why="The 60 cm is measured <i>along the slope</i>; the height is that times "
       "sin30&deg;. Using 60 cm as the height gives &radic;8."),
 E(P, 'Gravitation', '2025-01-24', 2, 21,
   "If the acceleration due to gravity on the surface of earth is 'g', then "
   "acceleration due to gravity on a planet whose diameter is 1/3 of that of "
   "earth and same mass as that of earth is g&prime; = ng where n is __________.",
   [],
   "g = GM/R&sup2;. The mass is unchanged and the radius is a third, so g goes "
   "up by 3&sup2; = 9.",
   9, "(9)",
   ["acceleration due to gravity on the surface of earth"],
   why="Diameter a third means radius a third, and the radius is squared. The "
       "mass being unchanged is what stops the usual density argument."),
 E(P, 'Work, Energy and Power', '2023-04-10', 2, 60,
   "If the maximum load carried by an elevator is 1400 kg (600 kg &ndash; "
   "Passengers + 800 kg &ndash; elevator), which is moving up with a uniform "
   "speed of 3 m s&#8315;&sup1; and the frictional force acting on it is 2000 N, "
   "then the maximum power used by the motor is __________ kW "
   "(g = 10 m/s&sup2;).",
   [],
   "Uniform speed means zero acceleration, so the motor must balance the weight "
   "and the friction: F = 1400(10) + 2000 = 16000 N. Power = Fv = "
   "16000 &times; 3 = 48000 W = 48 kW.",
   48, "(48)",
   ["maximum load carried by an elevator", "frictional force"],
   why="&lsquo;Uniform speed&rsquo; is the key phrase &mdash; it removes the "
       "ma term entirely. Friction opposes the motion and so adds to the load, "
       "it does not subtract."),
 E(P, 'Ray Optics', '2022-06-24', 2, 2007,
   "A ray of light is incident at an angle of incidence 60&deg; on the glass "
   "slab of refractive index &radic;3. After refraction, the light ray emerges "
   "out from other parallel faces and lateral shift between incident ray and "
   "emergent ray is 4&radic;3 cm. The thickness of the glass slab is ______ cm.",
   [],
   "Snell's law: sin60&deg; = &radic;3 sin r gives sin r = &frac12;, so "
   "r = 30&deg;. The shift is d = t sin(i &minus; r)/cos r, so "
   "t = d cos r/sin(i &minus; r) = "
   "4&radic;3 &times; (&radic;3/2)/(&frac12;) = 12 cm.",
   12, "(12)", ["angle of incidence 60", "lateral shift"],
   why="The paper gives the shift and asks for the thickness, which is the "
       "formula run backwards. Note the shift depends on cos r as well as on "
       "sin(i &minus; r)."),
 E(P, 'Kinetic Theory of Gases', '2024-02-01', 1, 6,
   "2 moles of monoatomic gas and 6 moles of diatomic gas are mixed. Molar "
   "specific heat, for constant volume, of mixture shall be (R is universal gas "
   "constant)",
   ["1.75R", "2.25R", "2.75R", "2.50R"],
   "For a mixture C<sub>V</sub> = (n&#8321;C<sub>V1</sub> + "
   "n&#8322;C<sub>V2</sub>)/(n&#8321; + n&#8322;) = "
   "(2 &times; 3R/2 + 6 &times; 5R/2)/8 = (3R + 15R)/8 = 2.25R.",
   2, "(2)", ["moles of monoatomic gas", "universal gas"],
   why="Weight each gas by its number of <i>moles</i>, not its mass. Monatomic "
       "is 3R/2 and diatomic 5R/2 at constant volume; the constant-pressure "
       "values are each R larger."),
 E(P, 'Units, Dimensions, Errors and Experimental Skills', '2024-01-27', 1, 26,
   "Spherometer can't be used for measurement of:",
   ["Radius of curvature of convex mirror",
    "Radius of curvature of concave mirror",
    "Thickness of capacitor plates", "Specific rotation of liquid"],
   "A spherometer measures the sagitta of a curved surface and small "
   "thicknesses, so the first three are all within its reach. Specific rotation "
   "is an optical property of a solution and is measured with a polarimeter.",
   4, "(4)", ["Spherometer", "Specific rotation"],
   why="Match the instrument to the <i>quantity</i>. Three options are lengths "
       "and one is not."),
 E(P, 'Atoms', '2025-01-29', 1, 10,
   "If radius of first Bohr's orbit of H-atom is a&#8320;. Then find the radius "
   "of 2nd Bohr's orbit of H-atom.",
   ["8a&#8320;", "4a&#8320;", "2a&#8320;", "6a&#8320;"],
   "r &prop; n&sup2;/Z, and for hydrogen Z = 1. So the second orbit has radius "
   "4a&#8320;.",
   2, "(2)", ["radius of first Bohr", "2nd Bohr"],
   why="n&sup2;, not n. The orbits spread out as 1, 4, 9, 16 &mdash; which is "
       "why the outer ones are so far apart."),
 E(P, 'Atoms', '2025-04-02', 2, 36,
   "Assuming the validity of Bohr's atomic model for hydrogen like ions, the "
   "radius of Li&#8314;&#8314; ion in its ground state is given by "
   "a&#8320;/X. The value of X is (where a&#8320; is the first Bohr's radius.)",
   ["2", "1/3", "3", "9"],
   "r = a&#8320;n&sup2;/Z. The ground state has n = 1 and Li&sup2;&#8314; has "
   "Z = 3, so r = a&#8320;/3 and X = 3.",
   3, "(3)", ["Bohr", "ground state"],
   why="A higher nuclear charge pulls the orbit <i>in</i>, so the radius is "
       "divided by Z, not multiplied."),
]

ALL = _ALL
