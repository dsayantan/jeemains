# -*- coding: utf-8 -*-
"""Past-paper questions quoted on the Physics deck.

Each entry carries the **question as the paper set it**, with its full option
list where it had one, the answer that paper printed, and the paper it came
from.  `cite` holds phrases that must occur in that question's own text in the
corpus and `off` the official answer; verify_site.py looks both up in
corpus/classified.json, and also checks that every option quoted really appears
there -- so a paraphrased, trimmed or invented question fails the build.

A question with a blank to fill (the numerical-value type) has no options, and
`opts` is then empty.

`after` is the index of the concept in the chapter's list the question sits
under, or **None** when the question belongs to a formula card instead -- named
there by its `date/shift/qno` id in that card's `pyq` list.
"""


def Q(ch, after, date, shift, qno, q, opts, work, ans, off, cite, why=None):
    return dict(ch=ch, after=after, date=date, shift=shift, qno=qno, q=q,
                opts=list(opts), work=work, ans=ans, off=off, cite=cite, why=why,
                src=f"JEE Main {date}, Shift {shift}")


_ALL = [
 Q('Ray Optics', 5, '2023-01-29', 2, 1014,
   "A scientist is observing a bacteria through a compound microscope. For better "
   "analysis and to improve its resolving power he should. (Select the best option)",
   ["Increase the wave length of the light",
    "Increase the refractive index of the medium between the object and objective lens",
    "Decrease the focal length of the eye piece",
    "Decrease the diameter of the objective lens"],
   "Resolving power of a microscope is 2n sin&theta;/&lambda;, so it improves when "
   "n goes up or &lambda; comes down. The eyepiece only magnifies what the "
   "objective has already resolved, and a narrower objective collects less light "
   "and resolves less.",
   "(2) &mdash; which is exactly what oil-immersion objectives do.", "(2)",
   ["resolving power", "compound microscope", "refractive index of the medium"],
   why="Note the trap in option 3: magnification and resolution are different "
       "things, and no eyepiece can recover detail the objective never gathered."),

 Q('Semiconductor Electronics', 0, '2023-01-31', 1, 8,
   "The effect of increase in temperature on the number of electrons in conduction "
   "band (n&#8337;) and resistance of a semiconductor will be as:",
   ["Both n&#8337; and resistance decrease",
    "Both n&#8337; and resistance increase",
    "n&#8337; increases, resistance decreases",
    "n&#8337; decreases, resistance increases"],
   "Heat promotes electrons across the gap, so n&#8337; rises and so does the "
   "number of holes left behind. More carriers mean a larger conductivity and "
   "therefore a smaller resistance.",
   "(3)", "(3)",
   ["conduction band", "resistance of a semiconductor"],
   why="This is the opposite of a metal, where heating scatters the carriers and "
       "the resistance rises. It is the standard one-mark discriminator."),
 Q('Semiconductor Electronics', 1, '2023-02-01', 2, 12,
   "Choose the correct statement about Zener diode:",
   ["It works as a voltage regulator in reverse bias and behaves like simple pn "
    "junction diode in forward bias.",
    "It works as a voltage regulator in both forward and reverse bias.",
    "It works a voltage regulator only in forward bias.",
    "It works as a voltage regulator in forward bias and behaves like simple pn "
    "junction diode in reverse bias."],
   "A Zener is heavily doped, so its junction is thin and the field across it "
   "large. That gives a sharp, non-destructive breakdown at a defined reverse "
   "voltage, which is what holds the output steady.",
   "(1)", "(1)",
   ["Zener diode", "voltage regulator in reverse bias"]),

 Q('Thermodynamics', 1, '2025-04-02', 1, 37,
   "In an adiabatic process, which of the following statements is true?",
   ["The molar heat capacity is infinite",
    "Work done by the gas equals the increase in internal energy",
    "The molar heat capacity is zero",
    "The internal energy of the gas decreases as the temperature increases"],
   "Adiabatic means &Delta;Q = 0. Molar heat capacity is &Delta;Q/n&Delta;T, so "
   "with no heat exchanged at all it is zero. The first law then gives "
   "&Delta;U = &minus;W, so work done <i>by</i> the gas equals the <i>fall</i> in "
   "internal energy, which rules out option 2.",
   "(3)", "(3)",
   ["adiabatic process", "molar heat capacity is zero"],
   why="Option 1 is the isothermal case: there &Delta;T = 0 with heat flowing, so "
       "C is infinite. The two are often swapped."),

 Q('Dual Nature of Matter and Radiation', 1, '2023-04-13', 2, 42,
   "Given below are two statements. "
   "<b>Statement I:</b> Out of microwaves, infrared rays and ultraviolet rays, "
   "ultraviolet rays are the most effective for the emission of electrons from a "
   "metallic surface. "
   "<b>Statement II:</b> Above the threshold frequency, the maximum kinetic energy "
   "of photoelectrons is inversely proportional to the frequency of the incident "
   "light. "
   "In the light of above statements, choose the correct answer from the options "
   "given below:",
   ["Statement I is false but statement II is true",
    "Both Statement I and Statement II are true",
    "Statement I is true but statement II is false",
    "Both Statement I and Statement II are false"],
   "Statement I is right &mdash; ultraviolet has the highest frequency and so the "
   "most energetic photons. Statement II inverts the relation: "
   "K<sub>max</sub> = h&nu; &minus; &phi;&#8320; rises <i>linearly</i> with "
   "frequency.",
   "(3)", "(3)",
   ["ultraviolet rays are the most effective", "threshold frequency"]),

 Q('Current Electricity', 0, '2023-01-31', 1, 13,
   "The drift velocity of electrons for a conductor connected in an electrical "
   "circuit is V<sub>d</sub>. The conductor is now replaced by another conductor with "
   "same material and same length but double the area of cross section. The "
   "applied voltage remains same. The new drift velocity of electrons will be",
   ["V<sub>d</sub>", "V<sub>d</sub>/2", "V<sub>d</sub>/4", "2V<sub>d</sub>"],
   "v<sub>d</sub> = eE&tau;/m = eV&tau;/(mL). Neither the area nor the current appears: "
   "with V and L unchanged the field in the wire is unchanged, so the drift "
   "velocity is too.",
   "(1)", "(1)",
   ["drift velocity", "double the area of cross section"],
   why="The <i>current</i> doubles, because I = nAev&#8340; and A has doubled "
       "&mdash; but the drift speed itself does not."),

 Q('Wave Optics', 0, '2025-04-08', 2, 43,
   "In a Young's double slit experiment, the source is white light. One of the "
   "slits is covered by red filter and another by a green filter. In this case",
   ["There shall be an interference pattern for red distinct from that for green.",
    "There shall be no interference fringes.",
    "There shall be alternate interference fringes of red and green.",
    "There shall be an interference pattern, where each fringe's pattern center is "
    "green and outer edges is red."],
   "The two slits now emit different colours, so their waves never keep a constant "
   "phase relation and cannot interfere. Coherence is not just about the slits "
   "being close together &mdash; the light has to be the same light.",
   "(2)", "(2)",
   ["red filter", "green filter", "no interference fringes"],
   why="This is the cleanest test of whether you understand coherence rather than "
       "just the formula for fringe width."),

 Q('Laws of Motion', 1, '2023-01-31', 2, 18,
   "A body of mass 10 kg is moving with an initial speed of 20 m/s. The body stops "
   "after 5 s due to friction between body and the floor. The value of the "
   "coefficient of friction is: (Take acceleration due to gravity "
   "g = 10 ms&#8315;&sup2;)",
   ["0.2", "0.3", "0.5", "0.4"],
   "Retardation a = &Delta;v/&Delta;t = 20/5 = 4 m/s&sup2;. The only horizontal "
   "force is friction, so &mu;mg = ma and &mu; = a/g = 4/10.",
   "(4)", "(4)",
   ["coefficient of friction", "initial speed of 20"],
   why="The mass cancels, so the 10 kg is there only to see whether you notice it "
       "is not needed."),

 Q('Gravitation', 1, '2023-04-06', 1, 32,
   "Given below are two statements: one is labelled as Assertion A and the other is "
   "labelled as Reason R. "
   "<b>Assertion A:</b> Earth has atmosphere whereas moon doesn't have any "
   "atmosphere. "
   "<b>Reason R:</b> The escape velocity on moon is very small as compared to that "
   "on earth. "
   "In the light of the above statements, choose the correct answer from the "
   "options given below:",
   ["Both A and R are correct and R is the correct explanation of A",
    "A is false but R is true",
    "Both A and R are correct but R is NOT the correct explanation of A",
    "A is true but R is false"],
   "v&#7497; = &radic;(2gR). The Moon is both smaller and less massive, so its "
   "escape velocity is about 2.4 km/s against Earth's 11.2. Gas molecules at lunar "
   "temperatures routinely exceed that and are lost.",
   "(1)", "(1)",
   ["Earth has atmosphere", "escape velocity on moon"]),

 Q('Nuclei', 1, '2023-04-08', 1, 52,
   "A nucleus with mass number 242 and binding energy per nucleon as 7.6 MeV breaks "
   "into two fragment each with mass number 121. If each fragment nucleus has "
   "binding energy per nucleon as 8.1 MeV, the total gain in binding energy is "
   "__________ MeV.",
   [],
   "Final binding energy = 2 &times; 121 &times; 8.1 = 1960.2 MeV; initial = "
   "242 &times; 7.6 = 1839.2 MeV. The difference is the energy released.",
   "121", "121",
   ["binding energy per nucleon", "mass number 242"],
   why="This is the binding-energy curve as arithmetic: moving up the curve "
       "towards iron releases exactly this difference."),

 Q('Electromagnetic Induction', 0, '2023-04-06', 1, 49,
   "The induced emf can be produced in a coil by "
   "<b>A.</b> moving the coil with uniform speed inside uniform magnetic field "
   "<b>B.</b> moving the coil with non uniform speed inside uniform magnetic field "
   "<b>C.</b> rotating the coil inside the uniform magnetic field "
   "<b>D.</b> changing the area of the coil inside the uniform magnetic field. "
   "Choose the correct answer from the options given below:",
   ["B and D only", "C and D only", "B and C only", "A and C only"],
   "Only a change of flux induces an emf. Inside a <i>uniform</i> field, moving the "
   "coil &mdash; at any speed &mdash; changes nothing, because the flux "
   "BA cos&theta; is the same everywhere. Rotating it changes &theta;; changing the "
   "area changes A.",
   "(2)", "(2)",
   ["induced emf can be produced", "rotating the coil"],
   why="A and B are the trap: speed is irrelevant if the flux does not change."),

 Q('Moving Charges and Magnetism', 1, '2023-01-31', 2, 9,
   "The number of turns of the coil of a moving coil galvanometer is increased in "
   "order to increase current sensitivity by 50%. The percentage change in voltage "
   "sensitivity of the galvanometer will be:",
   ["100%", "50%", "75%", "0%"],
   "Current sensitivity is NAB/k, so it is proportional to N. But the coil's "
   "resistance is also proportional to N, and voltage sensitivity is current "
   "sensitivity divided by resistance &mdash; so the N cancels.",
   "(4)", "(4)",
   ["current sensitivity", "voltage sensitivity", "galvanometer"],
   why="A favourite, because the intuitive answer 50% is wrong for a reason worth "
       "understanding: more turns means more wire."),

 Q('Kinematics', 1, '2023-01-31', 2, 30,
   "Two bodies are projected from ground with same speeds 40 ms&#8315;&sup1; at two "
   "different angles with respect to horizontal. The bodies were found to have same "
   "range. If one of the body was projected at an angle of 60&deg;, with horizontal "
   "then sum of the maximum heights, attained by the two projectiles, is _______ m. "
   "(Given g = 10 ms&#8315;&sup2;)",
   [],
   "Equal ranges mean the angles are &theta; and 90&deg; &minus; &theta;, so the "
   "other is 30&deg;. Then H = u&sup2;sin&sup2;&theta;/2g gives "
   "80 &times; (3/4) = 60 m and 80 &times; (1/4) = 20 m &mdash; and their sum is "
   "u&sup2;/2g, independent of the angle.",
   "80", "(80)",
   ["same range", "maximum heights", "projected"],
   why="H&#8321; + H&#8322; = u&sup2;/2g for any complementary pair &mdash; worth "
       "remembering, since it turns the whole question into one division."),

 Q('Atoms', 1, '2024-04-09', 2, 34,
   "A hydrogen atom in ground state is given an energy of 10.2 eV. How many "
   "spectral lines will be emitted due to transition of electrons?",
   ["6", "3", "10", "1"],
   "10.2 eV is exactly the n = 1 &rarr; n = 2 gap (13.6 &minus; 3.4). The atom "
   "reaches the first excited state and nothing higher, so there is only one way "
   "back down.",
   "(4)", "(4)",
   ["hydrogen atom in ground state", "spectral lines"],
   why="The n(n&minus;1)/2 formula gives 1 for n = 2. Using it with the wrong n is "
       "the usual slip &mdash; check which level the energy actually reaches."),

 Q('Mechanical Properties of Solids', 0, '2026-04-05', 1, 31,
   "The Young's modulus of a wire of radius r and length L is Y. If the radius r "
   "and length L of the wire are doubled then the value of Y",
   ["increases by two times", "reduces by half", "remains unchanged",
    "becomes one fourth"],
   "Y is a property of the <i>material</i>. The wire's stiffness "
   "F/&Delta;l = YA/L certainly changes with the dimensions, but Y itself does not.",
   "(3)", "(3)",
   ["length L of the wire are doubled", "remains unchanged"],
   why="The question is testing whether you can separate a material constant from "
       "the behaviour of a particular specimen."),

 Q('Kinetic Theory of Gases', 0, '2023-02-01', 1, 19,
   "The average kinetic energy of a molecule of the gas is",
   ["proportional to absolute temperature", "proportional to volume",
    "proportional to pressure", "dependent on the nature of the gas"],
   "Equipartition gives (3/2)kT per molecule for translation. There is no molar "
   "mass in it, no volume and no pressure &mdash; temperature alone.",
   "(1)", "(1)",
   ["average kinetic energy of a molecule"],
   why="This is why hydrogen and oxygen at the same temperature have the same mean "
       "energy but very different speeds."),

 Q('Waves and Sound', 2, '2023-04-08', 1, 32,
   "The engine of a train moving with speed 10 ms&#8315;&sup1; towards a platform "
   "sounds a whistle at frequency 400 Hz. The frequency heard by a passenger inside "
   "the train is: (neglect air speed. Speed of sound in air = 330 ms&#8315;&sup1;)",
   ["400 Hz", "388 Hz", "200 Hz", "412 Hz"],
   "The passenger and the whistle are at rest relative to one another, so there is "
   "no Doppler shift between them at all. The 10 m/s applies to an observer on the "
   "platform, not to this one.",
   "(1)", "(1)",
   ["whistle at frequency 400", "passenger inside the train"],
   why="Read who is listening. The numbers are all there to be used by anyone who "
       "reaches for the formula before reading the question."),

 Q('Alternating Current', 1, '2025-01-22', 2, 7,
   "In a series LCR circuit the maximum amplitude of current is I&#8320; when the "
   "resistance is R. What is the maximum amplitude of current if the resistor is "
   "replaced by a resistor of resistance R/2?",
   ["I&#8320;", "2I&#8320;", "I&#8320;/2", "2I&#8320;/3"],
   "The maximum occurs at resonance, where X<sub>L</sub> = X<sub>C</sub> and the "
   "impedance is just R. So I&#8320; = &epsilon;&#8320;/R, and halving R doubles "
   "the current.",
   "(2)", "(2)",
   ["series LCR", "maximum amplitude of current"],
   why="At resonance the reactances have cancelled, so the answer does not depend "
       "on L or C at all."),

 Q('Centre of Mass and Collisions', 1, '2023-01-31', 2, 24,
   "A ball is dropped from a height of 20 m. If the coefficient of restitution for "
   "the collision between ball and floor is 0.5, after hitting the floor, the ball "
   "rebounds to a height of _________ m.",
   [],
   "Speed just before impact is &radic;(2gh); just after, e times that. Height goes "
   "as v&sup2;, so h&prime; = e&sup2;h = 0.25 &times; 20.",
   "5", "(5)",
   ["coefficient of restitution", "dropped from a height of 20"],
   why="Each bounce multiplies the height by e&sup2;, which is why the total "
       "distance travelled is a geometric series."),

 Q('Magnetism and Matter', 1, '2022-06-24', 2, 1008,
   "The soft-iron is a suitable material for making an electromagnet. This is "
   "because soft-iron has",
   ["Low coercivity and high retentivity", "Low coercivity and low permeability",
    "High permeability and low retentivity", "High permeability and high retentivity"],
   "An electromagnet must magnetise strongly when the current is on &mdash; high "
   "permeability &mdash; and let go the moment it is switched off &mdash; low "
   "retentivity, with a thin hysteresis loop so little energy is wasted per cycle.",
   "(C)", "(C)",
   ["soft-iron", "electromagnet", "retentivity"],
   why="A permanent magnet wants the opposite: high retentivity and high "
       "coercivity, which is steel."),

 Q('Work, Energy and Power', 0, '2025-04-07', 2, 41,
   "Which one of the following forces cannot be expressed in terms of potential "
   "energy?",
   ["Coulomb's force", "Gravitational force", "Frictional force", "Restoring force"],
   "A potential energy exists only for a conservative force &mdash; one whose work "
   "round any closed path is zero. Friction always opposes the motion, so going "
   "there and back dissipates energy both ways.",
   "(3)", "(3)",
   ["cannot be expressed in terms of potential energy"],
   why="This is the definition of conservative, asked the other way round."),

 Q('Electromagnetic Waves', 0, '2025-01-29', 1, 6,
   "<b>Statement 1:</b> Electromagnetic wave have both energy and momentum. "
   "<b>Statement 2:</b> Rest mass of photon is zero.",
   ["Statement-1 is correct, statement-2 is correct",
    "Statement-1 is correct, statement-2 is incorrect",
    "Statement-1 is incorrect, statement-2 is correct",
    "Statement-1 is incorrect, statement-2 is incorrect"],
   "Both. Radiation exerts a pressure, so it must carry momentum p = E/c; and a "
   "particle travelling at c must have zero rest mass, or relativity would give it "
   "infinite energy.",
   "(1)", "(1)",
   ["Electromagnetic wave have both energy and momentum", "Rest mass of photon"],
   why="The two are consistent precisely because p = E/c holds for a massless "
       "particle."),
 # ---- the heavy chapters, cited more than once ------------------------------

 Q('Ray Optics', 2, '2023-01-25', 2, 3,
   "The light rays from an object have been reflected towards an observer from a "
   "standard flat mirror, the image observed by the observer are: "
   "<b>A.</b> Real <b>B.</b> Erect <b>C.</b> Smaller in size then object "
   "<b>D.</b> Laterally inverted. "
   "Choose the most appropriate answer from the options given below:",
   ["B and D only", "B and C only", "A and D only", "A, C and D only"],
   "A plane mirror gives a virtual, erect image the same size as the object and "
   "laterally inverted. So B and D are the true ones; A fails because the image "
   "is virtual and C because the magnification is exactly 1.",
   "(1)", "(1)",
   ["standard flat mirror", "Laterally inverted"],
   why="Four properties, and the paper picks the two that hold. Learn all four "
       "together &mdash; virtual, erect, same size, laterally inverted."),
 Q('Ray Optics', 4, '2026-01-22', 1, 40,
   "Consider an equilateral prism (refractive index &radic;2). A ray of light is "
   "incident on its one surface at a certain angle i. If the emergent ray is found "
   "to graze along the other surface then the angle of refraction at the incident "
   "surface is close to ____.",
   ["15&deg;", "20&deg;", "40&deg;", "30&deg;"],
   "Grazing emergence means the ray leaves at 90&deg;, so it strikes the second "
   "face at exactly the critical angle: sin C = 1/&radic;2 gives C = 45&deg;. In a "
   "prism r&#8321; + r&#8322; = A, so r&#8321; = 60&deg; &minus; 45&deg;.",
   "(1) 15&deg;", "(1)",
   ["equilateral prism", "emergent ray", "graze along the other surface"],
   why="The paper prints the index as &radic;2, which text extraction flattens to "
       "a bare 2. Grazing emergence always means <i>r</i>&#8322; = C &mdash; that "
       "is the whole content of the question."),
 Q('Ray Optics', 3, '2023-01-31', 2, 3,
   "A microscope is focused on an object at the bottom of a bucket. If liquid with "
   "refractive index 5/3 is poured inside the bucket, then microscope have to be "
   "raised by 30 cm to focus the object again. The height of the liquid in the "
   "bucket is:",
   ["75 cm", "50 cm", "18 cm", "12 cm"],
   "The liquid raises the apparent position of the bottom by "
   "h(1 &minus; 1/n). Setting that equal to 30 cm with n = 5/3 gives "
   "0.4h = 30.",
   "(1) 75 cm", "(1)",
   ["microscope is focused on an object at the bottom", "raised by 30"],
   why="The index itself did not survive text extraction; 5/3 is what the printed "
       "answer of 75 cm requires, and it is the value the paper uses throughout. "
       "The shift is the <i>difference</i> of real and apparent depth, not the "
       "apparent depth."),

 Q('Capacitance', 1, '2023-01-31', 2, 28,
   "Two parallel plate capacitors C&#8321; and C&#8322; each having capacitance of "
   "10 &micro;F are individually charged by a 100 V D.C. source. Capacitor "
   "C&#8321; is kept connected to the source and a dielectric slab is inserted "
   "between it plates. Capacitor C&#8322; is disconnected from the source and then "
   "a dielectric slab is inserted in it. Afterwards the capacitor C&#8321; is also "
   "disconnected from the source and the two capacitors are finally connected in "
   "parallel combination. The common potential of the combination will be "
   "________ V. (Assuming Dielectric constant = 10)",
   [],
   "C&#8321; stays on the source, so its <i>voltage</i> is held at 100 V while its "
   "capacitance becomes 100 &micro;F &mdash; charge 10000 &micro;C. C&#8322; is "
   "isolated, so its <i>charge</i> is held at 1000 &micro;C while its capacitance "
   "also becomes 100 &micro;F. In parallel the total charge 11000 &micro;C sits on "
   "200 &micro;F.",
   "55", "(55)",
   ["kept connected to the source and a dielectric slab",
    "common potential of the combination"],
   why="This is the whole chapter in one question: battery connected fixes V, "
       "battery disconnected fixes Q, and everything else follows."),
 Q('Capacitance', 0, '2022-07-27', 2, 1006,
   "A parallel plate capacitor with width 4 cm, length 8 cm and separation between "
   "the plates of 4 mm is connected to a battery of 20 V. A dielectric slab of "
   "dielectric constant 5 having length 1 cm, width 4 cm and thickness 4 mm is "
   "inserted between the plates of parallel plate capacitor. The electrostatic "
   "energy of this system will be ________ &epsilon;&#8320; J. (Where "
   "&epsilon;&#8320; is the permittivity of free space)",
   [],
   "The slab fills the full gap over 1 cm of the 8 cm length, so the two regions "
   "are capacitors in <i>parallel</i>. Air part: "
   "&epsilon;&#8320;(4&times;7&times;10&#8315;&#8308;)/(4&times;10&#8315;&sup3;) = "
   "0.7&epsilon;&#8320;. Slab part: "
   "5&epsilon;&#8320;(4&times;1&times;10&#8315;&#8308;)/(4&times;10&#8315;&sup3;) "
   "= 0.5&epsilon;&#8320;. So C = 1.2&epsilon;&#8320; and "
   "U = &frac12;CV&sup2; = &frac12;(1.2&epsilon;&#8320;)(400).",
   "240", "(240)",
   ["parallel plate capacitor with width 4", "dielectric slab of"],
   why="A slab that spans the whole gap but only part of the area splits the "
       "capacitor in parallel; a slab that spans the whole area but only part of "
       "the gap splits it in series. Deciding which is the entire question."),
 Q('Capacitance', 3, '2025-01-23', 1, 8,
   "The key shown in the circuit is closed at t = 0. Choose the incorrect option "
   "regarding the conditions at t = 0.",
   ["Current in the circuit is zero",
    "Voltage across the capacitor is minimum",
    "Current in the circuit is maximum",
    "Voltage across resistance is maximum"],
   "An uncharged capacitor has no voltage across it, so at the first instant it "
   "behaves as a plain wire. The whole emf then appears across the resistor and "
   "the current is at its largest, &epsilon;/R. Option 1 is therefore the false "
   "statement the question is asking for.",
   "(1)", "(1)",
   ["key shown in the circuit is closed", "incorrect option"],
   why="The paper prints a series RC circuit with a key. Remember the two ends: a "
       "capacitor starts as a short and finishes as an open circuit; an inductor "
       "does the opposite."),
 Q('Capacitance', 0, '2025-04-02', 2, 26,
   "Given below are two statements: one is labelled as Assertion (A) and the other "
   "is labelled as Reason (R). "
   "<b>Assertion (A):</b> Net dipole moment of a polar linear isotropic dielectric "
   "substance is not zero even in the absence of an external electric field. "
   "<b>Reason (R):</b> In absence of an external electric field, the different "
   "permanent dipoles of a polar dielectric substance are oriented in random "
   "directions. "
   "In the light of the above statements, choose the most appropriate answer from "
   "the options given below:",
   ["(A) is correct but (R) is not correct",
    "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
    "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
    "(A) is not correct but (R) is correct"],
   "The reason is right and it destroys the assertion. Each molecule of a polar "
   "dielectric has a permanent dipole moment, but with no field to line them up "
   "the directions are random and the vector sum over the sample is zero.",
   "(4)", "(4)",
   ["polar linear isotropic dielectric", "oriented in random directions"],
   why="A field does not create the dipoles in a polar dielectric &mdash; it only "
       "aligns them. In a non-polar one it creates them."),

 Q('Rotational Motion', 2, '2025-01-22', 2, 10,
   "A force F&#8407; = (&icirc; + 2&jcirc; &minus; 3k&#770;) N acts on point whose "
   "position vector is given as r&#8407; = (2&icirc; &minus; 3&jcirc; + 7k&#770;) "
   "m. Find torque about origin.",
   ["(+5&icirc; &minus; 12&jcirc; + 7k&#770;) N.m",
    "(&minus;5&icirc; &minus; 12&jcirc; + 8k&#770;) N.m",
    "(&minus;5&icirc; + 13&jcirc; + 7k&#770;) N.m",
    "(&minus;5&icirc; + 13&jcirc; &minus; 7k&#770;) N.m"],
   "&tau;&#8407; = r&#8407; &times; F&#8407;. Expanding the determinant: "
   "&icirc;((&minus;3)(&minus;3) &minus; (7)(2)) "
   "&minus; &jcirc;((2)(&minus;3) &minus; (7)(1)) "
   "+ k&#770;((2)(2) &minus; (&minus;3)(1)) = "
   "&minus;5&icirc; + 13&jcirc; + 7k&#770;.",
   "(3)", "(3)",
   ["acts on point whose", "torque about origin"],
   why="Write the 3&times;3 determinant with r&#8407; in the middle row and "
       "F&#8407; at the bottom &mdash; getting them the wrong way round flips "
       "every sign, which is what option 1 is for."),
 Q('Rotational Motion', 2, '2025-04-04', 2, 29,
   "Given below are two statements: "
   "<b>Statement (I):</b> The dimensions of Planck's constant and angular momentum "
   "are same. "
   "<b>Statement (II):</b> In Bohr's model electron revolve around the nucleus "
   "only in those orbits for which angular momentum is integral multiple of "
   "Planck's constant. "
   "In the light of the above statements, choose the most appropriate answer from "
   "the options given below:",
   ["Both Statement I and Statement II are correct",
    "Statement I is incorrect but Statement II is correct",
    "Statement I is correct but Statement II is incorrect",
    "Both Statement I and Statement II are incorrect"],
   "E = h&nu; gives [h] = ML&sup2;T&#8315;&sup1;, and L = mvr has the same "
   "dimensions &mdash; so statement I holds. Statement II drops a factor: Bohr's "
   "condition is L = nh/2&pi;, an integral multiple of h/2&pi;, not of h.",
   "(3)", "(3)",
   ["dimensions of planck", "integral multiple of planck"],
   why="The h/2&pi; is not a detail. It is why &#8463; exists as a symbol at all, "
       "and it is the single most-tested slip in this pair of chapters."),
 # ---- second harvest: replacing authored examples with the papers' own -------

 Q('Alternating Current', 0, '2025-04-03', 2, 40,
   "An electric bulb rated as 100 W-220 V is connected to an ac source of rms "
   "voltage 220 V. The peak value of current through the bulb is:",
   ["0.64 A", "0.45 A", "2.2 A", "0.32 A"],
   "A rating is always in rms terms, so I<sub>rms</sub> = P/V = 100/220 = "
   "0.4545 A. The peak is &radic;2 times that.",
   "(1) 0.64 A", "(1)",
   ["100 W-220 V", "peak value of current"],
   why="The whole question is the &radic;2. Ratings, meter readings and power "
       "are rms; the peak is what the waveform actually reaches."),
 Q('Alternating Current', 0, '2025-04-04', 1, 31,
   "An alternating current is represented by the equation, "
   "i = 100&radic;2 sin(100&pi;t) ampere. The RMS value of current and the "
   "frequency of the given alternating current are",
   ["100&radic;2 A, 100 Hz", "100/&radic;2 A, 100 Hz", "100 A, 50 Hz",
    "50&radic;2 A, 50 Hz"],
   "Read off i&#8320; = 100&radic;2 and &omega; = 100&pi;. Then "
   "I<sub>rms</sub> = i&#8320;/&radic;2 = 100 A and "
   "f = &omega;/2&pi; = 100&pi;/2&pi; = 50 Hz.",
   "(3) 100 A, 50 Hz", "(3)",
   ["alternating current is represented by the equation", "RMS value of current"],
   why="Two independent slips are on offer: forgetting the &radic;2, and reading "
       "&omega; as f. Options 1 and 2 catch one each."),
 Q('Alternating Current', 1, '2024-01-29', 1, 7,
   "A capacitor having capacitance of 100 &micro;F is charged with a potential "
   "difference of 12 V is connected to an inductor of inductance 10 mH. Find the "
   "maximum current through the inductor.",
   ["2 A", "16 A", "2.4 A", "1.2 A"],
   "The LC loop swaps energy: &frac12;CV&sup2; becomes &frac12;LI&sup2; at the "
   "instant the capacitor is empty. So "
   "I = V&radic;(C/L) = 12&radic;(100&times;10&#8315;&#8310;/10&times;10&#8315;&sup3;) "
   "= 12 &times; 0.1.",
   "(4) 1.2 A", "(4)",
   ["capacitance of 100", "current through the inductor"],
   why="No resistance, so no energy is lost &mdash; that is what lets you equate "
       "the two energies instead of solving the differential equation."),

 Q('Atoms', 0, '2022-06-24', 2, 1020,
   "In Bohr's atomic model of hydrogen, let K, P and E are the kinetic energy, "
   "potential energy and total energy of the electron respectively. Choose the "
   "correct option when the electron undergoes transitions to a higher level:",
   ["All K, P and E increase", "K decreases, P and E increase",
    "P decreases, K and E increase", "K increases, P and E decrease"],
   "In any 1/r&sup2; bound orbit K = &minus;E and P = 2E, with "
   "E = &minus;13.6Z&sup2;/n&sup2; eV. Going up in n makes E less negative, so E "
   "and P both rise; K = &minus;E therefore falls.",
   "(2)", "(B)",
   ["Bohr", "kinetic energy, potential energy and total energy"],
   why="The virial theorem in one line: K = &minus;E, P = 2E. The electron slows "
       "down as it moves out, which is the opposite of the usual intuition."),
 Q('Atoms', 0, '2024-01-27', 1, 8,
   "If the electron revolving in the third Bohr's orbit of hydrogen species has "
   "radius R, then what will be its radius in fourth orbit in terms of R.",
   ["25R/9", "16R/9", "36R/9", "9R/16"],
   "The Bohr radius goes as r = a&#8320;n&sup2;/Z, and Z is the same for both "
   "orbits of the same species, so r &prop; n&sup2;. Therefore "
   "r&#8324;/r&#8323; = 4&sup2;/3&sup2; = 16/9, and the fourth orbit has "
   "radius 16R/9.",
   "(2) 16R/9", "(B)",
   ["third Bohr", "radius in fourth orbit"],
   why="Given in terms of R rather than a&#8320;, so only the <i>ratio</i> "
       "matters &mdash; there is nothing to substitute."),
 Q('Atoms', 0, '2025-01-22', 1, 7,
   "Radius of electron in ground state for hydrogen is a&#8320;, then radius of "
   "electron in He&#8314; ion in 3rd excited state is a. Then a&#8320;/a is",
   ["1/2", "1/4", "1/16", "1/8"],
   "r = a&#8320;n&sup2;/Z. The third excited state is n = 4 and He&#8314; has "
   "Z = 2, so a = a&#8320;(16)/2 = 8a&#8320; and a&#8320;/a = 1/8.",
   "(4) 1/8", "(4)",
   ["ground state for hydrogen", "excited state"],
   why="Third <i>excited</i> state is n = 4, not n = 3. That off-by-one is the "
       "single commonest error in this chapter."),
 Q('Atoms', 1, '2025-01-24', 1, 4,
   "An electron jumps from principle quantum state A to C by releasing photon of "
   "wavelength 2000 &Aring; and from state B to C by releasing of photon of "
   "wavelength 6000 &Aring;, then find the wavelength of photon for transition "
   "from A to B.",
   ["3000 &Aring;", "4000 &Aring;", "8000 &Aring;", "2000 &Aring;"],
   "Energies add, wavelengths do not: E<sub>AC</sub> = E<sub>AB</sub> + "
   "E<sub>BC</sub>, so 1/&lambda;<sub>AB</sub> = 1/2000 &minus; 1/6000 = "
   "2/6000, giving &lambda;<sub>AB</sub> = 3000 &Aring;.",
   "(1) 3000 &Aring;", "(1)",
   ["releasing photon of wavelength 2000", "transition from A to B"],
   why="Work in 1/&lambda; throughout. Subtracting the wavelengths gives 4000 "
       "&Aring; &mdash; which is exactly option 2."),
 Q('Atoms', 0, '2023-01-31', 2, 26,
   "If the binding energy of ground state electron in a hydrogen atom is 13.6 eV, "
   "then, the energy required to remove the electron from the second excited state "
   "of Li&sup2;&#8314; will be: x &times; 10&#8315;&sup1; eV. The value of x is "
   "_______.",
   [],
   "E<sub>n</sub> = &minus;13.6 Z&sup2;/n&sup2; eV. The second excited state is "
   "n = 3 and Li&sup2;&#8314; has Z = 3, so the binding energy is "
   "13.6 &times; 9/9 = 13.6 eV = 136 &times; 10&#8315;&sup1; eV.",
   "136", "(136)",
   ["binding energy of ground state electron", "second excited state"],
   why="The Z&sup2; and the n&sup2; cancel exactly here, which is the point of "
       "choosing Li&sup2;&#8314; at n = 3."),

 Q('Capacitance', 1, '2023-01-25', 2, 21,
   "A capacitor has capacitance 5&micro;F when it's parallel plates are separated "
   "by air medium of thickness d. A slab of material of dielectric constant 1.5 "
   "having area equal to that of plates but thickness d/2 is inserted between the "
   "plates. Capacitance of the capacitor in the presence of slab will be _____ "
   "&micro;F.",
   [],
   "A slab spanning the whole area but half the gap splits the capacitor into two "
   "in <i>series</i>: an air half of 2C&#8320; = 10 &micro;F and a slab half of "
   "1.5 &times; 2C&#8320; = 15 &micro;F. In series, "
   "(10 &times; 15)/(10 + 15) = 6 &micro;F.",
   "6", "(6)",
   ["capacitance 5", "dielectric constant 1.5"],
   why="Compare with the partial-area slab, which is a parallel combination. "
       "Which way the slab is cut decides which rule applies."),
 Q('Capacitance', 0, '2022-06-24', 2, 1015,
   "If the charge on a capacitor is increased by 2 C, the energy stored in it "
   "increases by 44%. The original charge on the capacitor is (in C)",
   ["10", "20", "30", "40"],
   "At fixed C the energy goes as q&sup2;, so "
   "(q + 2)&sup2;/q&sup2; = 1.44, giving (q + 2)/q = 1.2 and q = 10 C.",
   "(1) 10", "(A)",
   ["charge on a capacitor is increased by 2", "44%"],
   why="44% is 1.2&sup2; &minus; 1 &mdash; recognising it saves solving a "
       "quadratic."),

 Q('Centre of Mass and Collisions', 1, '2023-01-30', 1, 4,
   "As per the given figure, a small ball P slides down the quadrant of a circle "
   "and hits the other ball Q of equal mass which is initially at rest. Neglecting "
   "the effect of friction and assume the collision to be elastic, the velocity of "
   "ball Q after collision will be: (g = 10 m/s&sup2;)",
   ["0", "0.25 m/s", "2 m/s", "4 m/s"],
   "P reaches the bottom with v = &radic;(2gh) = &radic;(2 &times; 10 &times; 0.2) "
   "= 2 m/s &mdash; the paper's figure gives the quadrant a radius of 0.2 m. In a "
   "head-on elastic collision between equal masses the velocities are simply "
   "exchanged, so Q leaves with 2 m/s and P stops.",
   "(3) 2 m/s", "(3)",
   ["slides down the quadrant of a circle", "collision to be elastic"],
   why="Equal masses, elastic, head-on: swap the velocities. No algebra is needed "
       "once you recognise the case."),
 Q('Centre of Mass and Collisions', 1, '2023-01-30', 1, 1018,
   "A ball of mass 200 g rests on a vertical post of height 20 m. A bullet of mass "
   "10 g, travelling in horizontal direction, hits the centre of the ball. After "
   "collision both travels independently. The ball hits the ground at a distance "
   "30 m and the bullet at a distance of 120 m from the foot of the post. The "
   "value of initial velocity of the bullet will be (if g = 10 m/s&sup2;):",
   ["120 m/s", "60 m/s", "400 m/s", "360 m/s"],
   "Both leave the top horizontally and fall 20 m, so both are in flight for "
   "t = &radic;(2h/g) = 2 s. Their speeds after the collision are 30/2 = 15 m/s "
   "and 120/2 = 60 m/s. Momentum: "
   "0.01u = 0.2(15) + 0.01(60), so 0.01u = 3.6.",
   "(4) 360 m/s", "(4)",
   ["rests on a vertical post", "initial velocity of the bullet"],
   why="The projectile part is only there to convert two ranges into two "
       "velocities; the physics is one line of momentum conservation."),

 Q('Communication Systems', 0, '2023-01-29', 2, 1011,
   "The modulation index for an A.M. wave having maximum and minimum peak to peak "
   "voltages of 14 mV and 6 mV respectively is:",
   ["1.4", "0.4", "0.2", "0.6"],
   "&mu; = (V<sub>max</sub> &minus; V<sub>min</sub>)/(V<sub>max</sub> + "
   "V<sub>min</sub>) = (14 &minus; 6)/(14 + 6) = 8/20.",
   "(2) 0.4", "(2)",
   ["modulation index", "14 mV and 6 mV"],
   why="Peak-to-peak on both, so the factor of two cancels in the ratio and the "
       "numbers can be used as printed."),
 Q('Communication Systems', 0, '2023-01-30', 2, 16,
   "Match List I with List II: "
   "<b>A.</b> Attenuation &mdash; <b>B.</b> Transducer &mdash; "
   "<b>C.</b> Demodulation &mdash; <b>D.</b> Repeater; against "
   "<b>I.</b> Combination of a receiver and transmitter. "
   "<b>II.</b> Process of retrieval of information from the carrier wave at "
   "received. <b>III.</b> Converts one form of energy into another. "
   "<b>IV.</b> Loss of strength of a signal while propagating through a medium. "
   "Choose the correct answer from the options given below:",
   ["A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I",
    "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"],
   "Attenuation is the loss of strength (IV); a transducer converts one form of "
   "energy to another (III); demodulation recovers the information from the "
   "carrier (II); a repeater receives, amplifies and retransmits (I).",
   "(4)", "(4)",
   ["Attenuation", "Repeater"],
   why="Two of the four are settled by the words themselves. Fix those, and the "
       "option list usually collapses to one."),

 Q('Current Electricity', 2, '2023-01-29', 2, 1013,
   "With the help of potentiometer, we can determine the value of emf of a given "
   "cell. The sensitivity of the potentiometer is "
   "<b>A.</b> directly proportional to the length of the potentiometer wire "
   "<b>B.</b> directly proportional to the potential gradient of the wire "
   "<b>C.</b> inversely proportional to the potential gradient of the wire "
   "<b>D.</b> inversely proportional to the length of the potentiometer wire. "
   "Choose the correct option for the above statements:",
   ["B and D only", "A and C only", "A only", "C only"],
   "Sensitivity means being able to resolve a small emf, which needs a long "
   "balancing length for a given emf &mdash; that is, a <i>small</i> potential "
   "gradient. A longer wire at the same driving voltage has a smaller gradient, "
   "so both A and C say the same thing.",
   "(2)", "(2)",
   ["potentiometer", "sensitivity"],
   why="A and C are not two facts but one fact stated twice, which is why the "
       "answer pairs them. Gradient k = V/L, so the two are inverse."),
 Q('Current Electricity', 1, '2023-01-24', 1, 25,
   "A hollow cylindrical conductor has length of 3.14 m, while its inner and outer "
   "diameters are 4 mm and 8 mm respectively. The resistance of the conductor is "
   "n &times; 10&#8315;&sup3; &Omega;. If the resistivity of the material is "
   "2.4 &times; 10&#8315;&#8312; &Omega;m. The value of n is ______.",
   [],
   "Current runs along the tube, so the cross-section is the annulus: "
   "A = &pi;(r&#8322;&sup2; &minus; r&#8321;&sup2;) = "
   "&pi;(16 &minus; 4) &times; 10&#8315;&#8310; m&sup2;. Then "
   "R = &rho;L/A = (2.4 &times; 10&#8315;&#8312; &times; 3.14)/"
   "(12&pi; &times; 10&#8315;&#8310;) = 2 &times; 10&#8315;&sup3; &Omega;.",
   "2", "(2)",
   ["hollow cylindrical conductor", "inner and outer diameters"],
   why="The area is the difference of two circles, not the area of the outer one. "
       "And the diameters are given, not the radii."),

 Q('Dual Nature of Matter and Radiation', 1, '2023-01-24', 1, 3,
   "From the photoelectric effect experiment, following observations are made. "
   "Identify which of these are correct "
   "<b>A.</b> The stopping potential depends only on the work function of the "
   "metal. <b>B.</b> The saturation current increases as the intensity of incident "
   "light increases. <b>C.</b> The maximum kinetic energy of a photo electron "
   "depends on the intensity of the incident light. <b>D.</b> Photoelectric effect "
   "can be explained using wave theory of light. "
   "Choose the correct answer from the options given below:",
   ["B, C only", "A, C, D only", "B only", "A, B, D only"],
   "Only B survives. Stopping potential depends on frequency <i>and</i> work "
   "function, so A is incomplete; K<sub>max</sub> depends on frequency, not "
   "intensity, so C is wrong; and the instantaneous emission and the threshold "
   "frequency are exactly what wave theory cannot explain, so D is wrong.",
   "(3)", "(3)",
   ["photoelectric effect experiment", "saturation current"],
   why="Intensity sets <i>how many</i> electrons come out, frequency sets "
       "<i>how fast</i>. Every statement here is one of those two confused with "
       "the other."),
 Q('Dual Nature of Matter and Radiation', 1, '2025-01-22', 1, 1016,
   "Light of wavelength 550 nm is incident an surfaces of cerium and lithium. Work "
   "function are respectively 1.9 eV and 2.5 eV. Then electron will be ejected from",
   ["Cerium only", "Lithium only", "From both of them", "None of them"],
   "The photon carries 1240/550 = 2.25 eV. That clears cerium's 1.9 eV barrier but "
   "not lithium's 2.5 eV, and no amount of extra intensity changes that.",
   "(1) Cerium only", "(1)",
   ["550 nm", "cerium and lithium"],
   why="Keep 1240 eV&middot;nm in your head; it turns every wavelength into an "
       "energy in one division."),
 Q('Dual Nature of Matter and Radiation', 1, '2024-01-30', 1, 10,
   "Maximum wavelength of light source such that photoelectron can be ejected from "
   "material of work function 3 eV is",
   ["2133.3 &Aring;", "3133.3 &Aring;", "4133.3 &Aring;", "313.3 &Aring;"],
   "The threshold is where the photon energy exactly equals the work function: "
   "&lambda;&#8320; = 12400/3 &Aring; = 4133.3 &Aring;.",
   "(3) 4133.3 &Aring;", "(3)",
   ["Maximum wavelength", "work function 3"],
   why="Maximum wavelength, minimum frequency &mdash; the threshold. In &Aring;ngstr&ouml;m "
       "the constant is 12400 eV&middot;&Aring;."),
 Q('Dual Nature of Matter and Radiation', 1, '2023-01-29', 1, 18,
   "The threshold wavelength for photoelectric emission from a material is "
   "5500&Aring;. Photoelectrons will be emitted, when this material is illuminated "
   "with monochromatic radiation from a "
   "<b>A.</b> 75 W infra-red lamp <b>B.</b> 10 W infra-red lamp "
   "<b>C.</b> 75 W ultra-violet lamp <b>D.</b> 10 W ultra-violet lamp. "
   "Choose the correct answer from the options given below:",
   ["B and C only", "A and D only", "C only", "C and D only"],
   "Emission is decided by wavelength alone. Ultraviolet is shorter than 5500 "
   "&Aring; and infra-red is longer, so both ultraviolet lamps work and neither "
   "infra-red one does &mdash; whatever their wattage.",
   "(4)", "(4)",
   ["threshold wavelength", "infra-red lamp"],
   why="The wattages are there purely to tempt you. A brighter lamp below "
       "threshold ejects nothing at all."),
 Q('Dual Nature of Matter and Radiation', 2, '2023-02-01', 1, 12,
   "A proton moving with one tenth of velocity of light has a certain de Broglie "
   "wavelength of &lambda;. An alpha particle having certain kinetic energy has "
   "the same de-Broglie wavelength &lambda;. The ratio of kinetic energy of proton "
   "and that of alpha particle is:",
   ["2 : 1", "4 : 1", "1 : 2", "1 : 4"],
   "Equal &lambda; means equal momentum, and K = p&sup2;/2m. So at the same p the "
   "kinetic energies go inversely as the masses: "
   "K<sub>p</sub>/K<sub>&alpha;</sub> = m<sub>&alpha;</sub>/m<sub>p</sub> = 4.",
   "(2) 4 : 1", "(2)",
   ["de Broglie wavelength", "alpha particle"],
   why="The 'one tenth of the velocity of light' never enters. It is there to "
       "make you compute a number you do not need."),
 Q('Dual Nature of Matter and Radiation', 1, '2022-06-24', 2, 1018,
   "The light of two different frequencies whose photons have energies 3.8 eV and "
   "1.4 eV respectively, illuminate a metallic surface whose work function is "
   "0.6 eV successively. The ratio of maximum speeds of emitted electrons for the "
   "two frequencies respectively will be",
   ["1 : 1", "2 : 1", "4 : 1", "1 : 4"],
   "K<sub>max</sub> = h&nu; &minus; &phi;&#8320; gives 3.2 eV and 0.8 eV. Speed "
   "goes as &radic;K, so the ratio is &radic;(3.2/0.8) = 2.",
   "(2) 2 : 1", "(B)",
   ["3.8 eV and 1.4 eV", "maximum speeds"],
   why="Subtract the work function <i>first</i>, then take the square root. "
       "&radic;(3.8/1.4) is option 1's trap."),

 Q('Electromagnetic Induction', 2, '2025-01-23', 1, 11,
   "Self-inductance depends on:",
   ["Only on geometry", "Only on medium property",
    "Geometry and medium property", "Value of current through inductor"],
   "L = &mu;<sub>r</sub>&mu;&#8320;n&sup2;V for a solenoid &mdash; turns per "
   "length and volume are geometry, &mu;<sub>r</sub> is the core. The current "
   "does not appear: L is the constant of proportionality between flux and "
   "current, not a function of it.",
   "(3)", "(3)",
   ["Self-inductance depends"],
   why="Exactly parallel to capacitance, which depends on plate geometry and the "
       "dielectric but not on the charge."),
 Q('Electromagnetic Induction', 0, '2023-02-01', 2, 4,
   "A coil is placed in magnetic field such that plane of coil is perpendicular to "
   "the direction of magnetic field. The magnetic flux through a coil can be "
   "changed: <b>A.</b> By changing the magnitude of the magnetic field within the "
   "coil. <b>B.</b> By changing the area of coil within the magnetic field. "
   "<b>C.</b> By changing the angle between the direction of magnetic field and "
   "the plane of the coil. <b>D.</b> By reversing the magnetic field direction "
   "abruptly without changing its magnitude. "
   "Choose the most appropriate answer from the options given below:",
   ["A and B only", "A, B and C only", "A, B and D only", "A and C only"],
   "&Phi; = BA cos&theta; has exactly three things in it, and A, B and C change "
   "one each. D reverses the sign of &Phi; and so does change it &mdash; the "
   "paper's own solution notes this, and asks for the <i>most appropriate</i> "
   "option rather than the complete one.",
   "(2)", "(2)",
   ["coil is perpendicular", "changing the area of coil"],
   why="Worth knowing that the printed solution concedes ABCD would also be "
       "defensible. When a paper says 'most appropriate', it is warning you that "
       "one option is a better fit rather than the only true one."),
 Q('Electromagnetic Induction', 0, '2023-01-25', 2, 15,
   "A wire of length 1 m moving with velocity 8 m/s at right angles to a magnetic "
   "field of 2T. The magnitude of induced emf, between the ends of wire will be "
   "_______:",
   ["20 V", "8 V", "12 V", "16 V"],
   "Motional emf is B&#8467;v when B, &#8467; and v are mutually perpendicular: "
   "2 &times; 1 &times; 8.",
   "(4) 16 V", "(4)",
   ["moving with velocity 8", "induced emf"],
   why="B&#8467;v is the &lsquo;flux swept per second&rsquo; form of Faraday's "
       "law &mdash; the rod sweeps out area &#8467;v each second."),

 Q('Electromagnetic Waves', 0, '2023-01-29', 1, 7,
   "Which of the following are true? "
   "<b>A.</b> Speed of light in vacuum is dependent on the direction of "
   "propagation. <b>B.</b> Speed of light in a medium in independent of the "
   "wavelength of light. <b>C.</b> The speed of light is independent of the motion "
   "of the source. <b>D.</b> The speed of light in a medium is independent of "
   "intensity. Choose the correct answer from the option given below:",
   ["A and C only", "B and D only", "B and C only", "C and D only"],
   "C is the second postulate of relativity and D follows from linearity. A is "
   "false because vacuum is isotropic, and B is false because dispersion is "
   "precisely the dependence of speed on wavelength &mdash; without it a prism "
   "would give no spectrum.",
   "(4)", "(4)",
   ["Speed of light in vacuum is dependent", "motion of the source"],
   why="Statement B is the one people accept too readily. If it were true there "
       "would be no rainbows."),
 Q('Electromagnetic Waves', 1, '2025-04-07', 1, 30,
   "If &epsilon;&#8320; denotes the permittivity of free space and &phi;<sub>E</sub> "
   "is the flux of the electric field through the area bounded by the closed "
   "surface, then dimension of &epsilon;&#8320;(d&phi;<sub>E</sub>/dt) is that of",
   ["Electric field", "Electric potential", "Electric charge", "Electric current"],
   "This is Maxwell's displacement current itself: "
   "i<sub>d</sub> = &epsilon;&#8320; d&phi;<sub>E</sub>/dt. Dimensionally "
   "&epsilon;&#8320;&phi;<sub>E</sub> is a charge, so its time derivative is a "
   "current.",
   "(4) Electric current", "(4)",
   ["permittivity of free space", "flux of the electric field"],
   why="The term exists so that Amp&egrave;re's law still works in the gap of a "
       "charging capacitor, where no conduction current flows."),

 Q('Electrostatics', 0, '2025-01-28', 1, 2,
   "A uniform wire of linear charge density &lambda; is placed along y-axis. The "
   "locus of equipotential surface is",
   ["x&sup2; + y&sup2; + z&sup2; = constant", "x&sup2; + z&sup2; = constant",
    "xyz = constant", "xy + yz + zx = constant"],
   "The field of an infinite line charge points radially away from the line and "
   "depends only on the perpendicular distance. So the equipotentials are "
   "coaxial cylinders about the y-axis, and x&sup2; + z&sup2; is exactly that "
   "distance squared.",
   "(2)", "(2)",
   ["linear charge density", "equipotential surface"],
   why="Match the symmetry of the surface to the symmetry of the source: a point "
       "gives spheres, a line gives cylinders, a plane gives planes."),
 Q('Electrostatics', 0, '2025-04-04', 2, 32,
   "A metallic ring is uniformly charged as shown in figure. AC and BD are two "
   "mutually perpendicular diameters. Electric field due to arc AB at 'O' is 'E' "
   "in magnitude. What would be the magnitude of electric field at 'O' due to arc "
   "ABC?",
   ["2E", "&radic;2 E", "E/2", "Zero"],
   "By symmetry the arc AB and the arc BC each give a field of magnitude E at the "
   "centre, and because AC and BD are perpendicular diameters those two fields "
   "are at right angles to one another. The resultant is "
   "&radic;(E&sup2; + E&sup2;).",
   "(2) &radic;2 E", "(2)",
   ["metallic ring is uniformly charged", "mutually perpendicular diameters"],
   why="Quarter-arcs add as vectors, not as numbers. The whole ring gives zero "
       "for the same reason &mdash; four such vectors cancel in pairs."),
 Q('Electrostatics', 2, '2023-02-01', 1, 26,
   "Two equal positive point charges are separated by a distance 2a. The distance "
   "of a point from the centre of the line joining two charges on the equatorial "
   "line (perpendicular bisector) at which force experienced by a test charge "
   "q&#8320; becomes maximum is a/&radic;x. The value of x is __________.",
   [],
   "The two forces add along the bisector to "
   "F = 2kqq&#8320;x/(x&sup2; + a&sup2;)<sup>3/2</sup>. Setting dF/dx = 0 gives "
   "(x&sup2; + a&sup2;) = 3x&sup2;, so x = a/&radic;2.",
   "2", "(2)",
   ["Two equal positive point charges", "becomes maximum"],
   why="At the centre the two forces cancel and far away both die off, so there "
       "must be a maximum in between &mdash; that argument tells you the "
       "derivative is worth taking before you take it."),

 Q('Wave Optics', 0, '2024-04-05', 1, 31,
   "Light emerges out of a convex lens when a source of light kept at its focus. "
   "The shape of wavefront of the light is:",
   ["Both spherical and cylindrical", "Cylindrical", "Spherical", "Plane"],
   "A point source makes spherical wavefronts. A lens with the source at its focus "
   "sends out a parallel beam, and the wavefronts of a parallel beam are planes "
   "perpendicular to the rays.",
   "(4) Plane", "(4)",
   ["convex lens", "shape of wavefront"],
   why="Wavefronts are always perpendicular to the rays. Parallel rays therefore "
       "force plane wavefronts, which is how a collimator works."),

 Q('Units, Dimensions, Errors and Experimental Skills', 0, '2025-01-22', 2, 3,
   "The dimensional formula of capacitance is",
   ["[M&#8315;&sup1;L&sup2;T&sup2;A&#8315;&sup3;]",
    "[M&#8315;&sup1;L&#8315;&sup2;T&#8308;A&sup3;]",
    "[M&#8315;&sup1;L&#8315;&sup2;T&#8308;A&sup2;]",
    "[M&#8315;&sup1;L&#8315;&sup2;T&sup2;A&sup2;]"],
   "Use U = Q&sup2;/2C, so C = Q&sup2;/2U. Charge is [AT] and energy is "
   "[ML&sup2;T&#8315;&sup2;], giving "
   "[A&sup2;T&sup2;]/[ML&sup2;T&#8315;&sup2;] = "
   "[M&#8315;&sup1;L&#8315;&sup2;T&#8308;A&sup2;].",
   "(3)", "(3)",
   ["dimensional formula of capacitance"],
   why="Pick the defining relation with the fewest constants in it. Going through "
       "C = &epsilon;&#8320;A/d means finding &epsilon;&#8320;'s dimensions "
       "first, which is more work, not less."),
 # ---- closing the chapters that had no question at all -----------------------

 Q('Oscillations', 2, '2026-01-23', 1, 31,
   "A simple pendulum of string length 30 cm performs 20 oscillations in 10 s. The "
   "length of the string required for the pendulum to perform 40 oscillations in "
   "the same time duration is _____ cm. [Assume that the mass of the pendulum "
   "remains same.]",
   ["120", "0.75", "7.5", "15"],
   "Doubling the number of oscillations in the same time halves the period, and "
   "T &prop; &radic;L. So L must fall by a factor of four: 30/4.",
   "(3) 7.5", "(3)",
   ["simple pendulum of string length 30", "40 oscillations"],
   why="The mass is mentioned only to confirm it is irrelevant &mdash; a "
       "pendulum's period does not contain it."),
 Q('Oscillations', 2, '2022-07-29', 1, 9,
   "The time period of oscillation of a simple pendulum of length L suspended from "
   "the roof of a vehicle, which moves without friction down an inclined plane of "
   "inclination &alpha;, is given by:",
   ["2&pi;&radic;(L/(g cos&alpha;))", "2&pi;&radic;(L/(g sin&alpha;))",
    "2&pi;&radic;(L/g)", "2&pi;&radic;(L/(g tan&alpha;))"],
   "In the vehicle's frame the pendulum feels gravity plus a pseudo-force from the "
   "acceleration g sin&alpha; down the slope. Those two combine to an effective "
   "gravity of g cos&alpha;, perpendicular to the incline.",
   "(1)", "(A)",
   ["suspended from the roof of a", "inclined plane"],
   why="'Without friction' is the key phrase: it fixes the acceleration at "
       "g sin&alpha;, which is what makes the effective gravity exactly "
       "g cos&alpha;."),

 Q('Mechanical Properties of Fluids', 2, '2025-01-23', 1, 7,
   "<b>Statement-I:</b> Hot water is less viscous than of cold water. "
   "<b>Statement-II:</b> Surface tension of soap bubble is more than that of a "
   "drop of water.",
   ["Statement-I is true and statement-II true",
    "Statement-I is true and statement-II false",
    "Statement-I is false and statement-II true",
    "Statement-I is false and statement-II false"],
   "Heating a liquid weakens the intermolecular attraction that resists shear, so "
   "viscosity falls &mdash; statement I is true. Soap is a surfactant: adding it "
   "<i>lowers</i> surface tension, which is exactly why a soap film can stretch "
   "into a bubble at all.",
   "(2)", "(2)",
   ["Hot water is less viscous", "soap bubble"],
   why="Viscosity of a <i>gas</i> goes the other way and rises with temperature, "
       "because there the mechanism is molecular transport, not attraction."),
 Q('Mechanical Properties of Fluids', 2, '2026-01-23', 2, 45,
   "A small metallic sphere of diameter 2 mm and density 10.5 g/cm&sup3; is "
   "dropped in glycerine having viscosity 10 Poise and density 1.5 g/cm&sup3; "
   "respectively. The terminal velocity attained by the sphere is ________ cm/s. "
   "(&pi; = 22/7 and g = 10 m/s&sup2;)",
   ["2.0", "1.0", "3.0", "1.5"],
   "At terminal velocity weight = buoyancy + viscous drag, which gives "
   "v = 2r&sup2;(&rho; &minus; &sigma;)g/9&eta;. In CGS: r = 0.1 cm, "
   "&rho; &minus; &sigma; = 9 g/cm&sup3;, g = 1000 cm/s&sup2;, &eta; = 10 poise, "
   "so v = 2(0.01)(9)(1000)/90.",
   "(1) 2.0", "(1)",
   ["small metallic sphere of diameter 2", "terminal velocity"],
   why="Everything is given in CGS, so work in CGS &mdash; the poise is already a "
       "CGS unit, and converting to SI halfway through is where the factors of "
       "ten go wrong."),

 Q('Thermal Properties and Calorimetry', 0, '2023-01-31', 2, 23,
   "A water heater of power 2000 W is used to heat water. The specific heat "
   "capacity of water is 4200 J kg&#8315;&sup1; K&#8315;&sup1;. The efficiency of "
   "heater is 70%. Time required to heat 2 kg of water from 10&deg;C to 60&deg;C "
   "is _________ s.",
   [],
   "Heat needed = mc&Delta;T = 2 &times; 4200 &times; 50 = 420000 J. Only 70% of "
   "the 2000 W reaches the water, i.e. 1400 W, so t = 420000/1400.",
   "300", "(300)",
   ["water heater of power 2000", "efficiency of heater"],
   why="Apply the efficiency to the power, not to the heat. Doing it the other "
       "way gives 147 s."),
 Q('Thermal Properties and Calorimetry', 0, '2022-06-24', 2, 1014,
   "A 100 g of iron nail is hit by a 1.5 kg hammer striking at a velocity of "
   "60 ms&#8315;&sup1;. What will be the rise in the temperature of the nail if "
   "one fourth of energy of the hammer goes into heating the nail? [Specific heat "
   "capacity of iron = 0.42 Jg&#8315;&sup1; &deg;C&#8315;&sup1;]",
   ["675&deg;C", "1600&deg;C", "16.07&deg;C", "6.75&deg;C"],
   "Kinetic energy = &frac12;(1.5)(60)&sup2; = 2700 J, of which a quarter is "
   "675 J. Then &Delta;T = 675/(100 &times; 0.42) = 16.07&deg;C.",
   "(3) 16.07&deg;C", "(C)",
   ["iron nail is hit by a 1.5", "rise in the temperature"],
   why="The specific heat is per <b>gram</b>, and the nail's mass is given in "
       "grams &mdash; option 4 is what you get by using kilograms with that same "
       "number."),
]

ALL = _ALL                      # the flat bank, referenced by formula cards
for _e in ALL:
    _e['id'] = f"{_e['date']}/{_e['shift']}/{_e['qno']}"

PYQ = {}                        # grouped by chapter, for the concept slides
for _e in _ALL:
    PYQ.setdefault(_e['ch'], []).append(_e)
