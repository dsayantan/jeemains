# -*- coding: utf-8 -*-
"""Physics explanations for the revision booklet.

Each chapter is a list of concept blocks.  A block explains the idea in prose --
no derivations -- optionally carries a figure, and closes with one short worked
example that shows the idea being used.
"""


def C(title, text, fig=None, ex=None):
    return dict(title=title, text=text, fig=fig, ex=ex)


CH = {}

CH['Ray Optics'] = [
 C("The sign convention, and why it matters",
   "Everything is measured from the pole of the mirror or the optical centre of "
   "the lens, and distances measured in the direction the light travels are "
   "positive. A real object therefore sits at negative u. Get this wrong and "
   "every subsequent formula returns a plausible but wrong number, which is why "
   "the convention is worth fixing in your head before any of the formulae.",
   ex=("An object is 30 cm in front of a concave mirror of focal length 20 cm. "
       "Where is the image?",
       "Using 1/v + 1/u = 1/f with magnitudes and the real-is-positive habit: "
       "1/v = 1/20 − 1/30 = 1/60.",
       "60 cm in front of the mirror — real, inverted and magnified.")),
 C("Image formation by a convex lens",
   "Two rays fix the image. One arrives parallel to the axis and leaves through "
   "the far focus; one goes straight through the optical centre undeviated. "
   "Where they cross is the image. As the object comes in from infinity towards "
   "F the image moves out from F towards infinity, growing all the while; inside "
   "F it flips to virtual, erect and magnified, which is the magnifying-glass case.",
   fig='convex_lens',
   ex=("A 2 cm object stands 15 cm from a converging lens of focal length 10 cm. "
       "Find the image.",
       "With a real object 1/v = 1/f − 1/|u| = 1/10 − 1/15 = 1/30, so v = 30 cm; "
       "m = v/u = 30/15 = 2.",
       "30 cm beyond the lens, real, inverted, 4 cm tall.")),
 C("Mirrors",
   "A concave mirror behaves much like a convex lens and a convex mirror like a "
   "concave lens, with f = R/2. The useful shortcut is that a convex mirror and a "
   "concave lens can only ever give a virtual, erect, diminished image — so in a "
   "multiple-choice question those options settle themselves.",
   fig='concave_mirror',
   ex=("Why does a car's wing mirror carry the warning that objects are closer "
       "than they appear?",
       "It is convex, so the image is always diminished, and a smaller image "
       "reads to the eye as a more distant one.",
       "Because a convex mirror always diminishes.")),
 C("Refraction and total internal reflection",
   "Light bends towards the normal on entering a denser medium. Going the other "
   "way it bends away, and past the critical angle it cannot get out at all — it "
   "is reflected entirely. This needs both conditions: denser to rarer, and an "
   "angle greater than C. It is what makes optical fibres, diamonds and mirages "
   "work.",
   fig='tir',
   ex=("What is the critical angle for glass of refractive index 1.5 in air?",
       "sin C = 1/1.5 = 0.667.",
       "C ≈ 41.8°.")),
 C("The prism",
   "A prism deviates light twice, once at each face, and the total deviation "
   "δ = i + e − A. As the angle of incidence is increased the deviation first "
   "falls, reaches a minimum when the ray passes symmetrically (i = e), then "
   "rises again. Because n depends on wavelength, violet deviates most and the "
   "beam spreads into a spectrum.",
   fig='prism_deviation',
   ex=("A prism of angle 60° gives minimum deviation 30°. Find n.",
       "n = sin((A + δₘ)/2)/sin(A/2) = sin45°/sin30° = 0.7071/0.5.",
       "n = 1.414.")),
 C("Optical instruments",
   "Every instrument here is two lenses and one idea: magnification is the ratio "
   "of the angle the image subtends to the angle the object would subtend "
   "unaided. For a telescope that gives f₀/fₑ, so you want a long objective and a "
   "short eyepiece; for a microscope both should be short. Reading which "
   "adjustment is meant — image at infinity or at the near point D — decides "
   "whether the extra (1 + D/f) factor appears.",
   ex=("A telescope has f₀ = 100 cm and fₑ = 5 cm. Find its magnifying power and "
       "tube length in normal adjustment.",
       "M = f₀/fₑ = 20; L = f₀ + fₑ = 105 cm.",
       "M = 20, tube length 105 cm.")),
]

CH['Capacitance'] = [
 C("What a capacitor stores",
   "A capacitor holds equal and opposite charges on two conductors, and C = Q/V "
   "is fixed by geometry alone — for parallel plates, ε₀A/d. The energy ½CV² is "
   "stored in the field between the plates, not on them, which is why the energy "
   "density ½ε₀E² is the more fundamental statement.",
   ex=("A 10 μF capacitor is charged to 100 V. How much energy does it hold?",
       "U = ½CV² = ½ × 10×10⁻⁶ × 100².",
       "0.05 J.")),
 C("Battery connected or disconnected — the whole chapter turns on this",
   "If the battery stays connected, V is held fixed and the charge adjusts. If it "
   "is removed, Q is trapped and the voltage adjusts. Insert a dielectric with "
   "the battery on and C, Q and U all rise; insert it with the battery off and C "
   "rises while V, E and U all fall by the factor K. Almost every question in "
   "this chapter is one of these two cases in disguise.",
   fig='capacitor_dielectric',
   ex=("A charged, isolated capacitor has a dielectric of K = 4 slid in. What "
       "happens to the stored energy?",
       "Q is fixed, so U = Q²/2C and C has gone up four times.",
       "The energy falls to a quarter — the slab is pulled in, doing work.")),
 C("Series and parallel, the other way round",
   "Capacitors combine opposite to resistors: parallel adds, series adds "
   "reciprocals. The consequence worth remembering is that in series the "
   "<i>smallest</i> capacitor takes the <i>largest</i> share of the voltage, which is the "
   "reverse of the intuition carried over from resistors.",
   ex=("2 μF and 3 μF in series across 100 V. Find the voltage across the 2 μF.",
       "C = 1.2 μF, so Q = 120 μC; V = Q/C = 120/2.",
       "60 V across the 2 μF — the smaller one gets more.")),
 C("Charging through a resistor",
   "Charge grows as q = CV(1 − e^(−t/RC)). The product RC is the time constant: "
   "after one RC the capacitor is 63% charged, after 5RC essentially full. In a "
   "steady d.c. circuit no current flows in a capacitor branch at all, so for "
   "'long after the switch is closed' questions you can simply delete that "
   "branch and read off the voltage across whatever it bridges.",
   ex=("R = 1 MΩ and C = 2 μF. How long to reach 63% of full charge?",
       "That is one time constant, τ = RC = 10⁶ × 2×10⁻⁶.",
       "2 s.")),
 C("Energy lost on sharing",
   "Join two charged capacitors and charge flows until they share a common "
   "voltage. Energy is always lost, however slowly you do it, and the loss "
   "C₁C₂(V₁ − V₂)²/2(C₁ + C₂) goes into the connecting wires as heat and "
   "radiation. A question asking 'is energy conserved' here is asking whether you "
   "know that it is not.",
   ex=("Two identical capacitors, one charged to V and one empty, are joined. "
       "What fraction of the energy survives?",
       "Common voltage V/2; initial ½CV², final 2 × ½C(V/2)² = ¼CV².",
       "Half of it — the other half is dissipated.")),
]

CH['Rotational Motion'] = [
 C("Moment of inertia is mass times distance squared",
   "Rotational inertia depends not just on how much mass there is but on how far "
   "out it sits: I = Σmr². That single fact explains why a hollow cylinder is "
   "harder to spin than a solid one of the same mass, and why a skater speeds up "
   "when she pulls her arms in. The standard values are worth memorising rather "
   "than deriving.",
   ex=("Two discs of the same mass, radii R and 2R, spin about their axes. "
       "Compare their moments of inertia.",
       "I = ½MR², so the ratio is R² : (2R)².",
       "1 : 4.")),
 C("The parallel and perpendicular axes theorems",
   "The parallel axis theorem, I = I_cm + Md², says the moment of inertia is "
   "least about an axis through the centre of mass and grows as you move away. "
   "The perpendicular axis theorem, I_z = I_x + I_y, applies only to a flat "
   "lamina. Together they generate most of the moments of inertia you need "
   "without any integration.",
   ex=("Find the moment of inertia of a disc of mass M, radius R, about a "
       "tangent in its plane.",
       "About a diameter it is ¼MR²; shift by R: I = ¼MR² + MR².",
       "5MR²/4.")),
 C("Torque, angular momentum and their conservation",
   "Torque is to rotation what force is to translation: τ = Iα, and τ = dL/dt. "
   "When the net external torque is zero, angular momentum is conserved — but "
   "kinetic energy need not be, because internal forces can do work. The skater "
   "pulling her arms in conserves L and <i>gains</i> K, the extra energy coming from "
   "her muscles.",
   ex=("A disc spinning at ω has a second identical disc dropped on it. Find the "
       "common angular speed.",
       "L is conserved: Iω = 2Iω′.",
       "ω′ = ω/2, and half the kinetic energy is lost to friction.")),
 C("Rolling without slipping",
   "Rolling is translation plus rotation locked together by v = ωR. The kinetic "
   "energy splits between the two in the ratio fixed by k²/R², and that single "
   "shape factor decides the race down an incline: a = g sinθ/(1 + k²/R²). A "
   "solid sphere (2/5) beats a disc (1/2) beats a ring (1) — and mass and radius "
   "do not enter at all.",
   fig='rolling_incline',
   ex=("A ring and a solid sphere roll from rest down the same incline. Which "
       "arrives first?",
       "a ∝ 1/(1 + k²/R²): sphere 1/1.4, ring 1/2.",
       "The sphere, and by a clear margin.")),
 C("Friction in rolling does no work",
   "In pure rolling the point of contact is instantaneously at rest, so the "
   "friction there is static and does no work — energy is conserved. It also "
   "means the friction is generally not μN; that is only its maximum. Solve for "
   "it from the equations rather than assuming it.",
   ex=("What is the least coefficient of friction for a solid sphere to roll "
       "down a 30° incline without slipping?",
       "μ ≥ tanθ/(1 + R²/k²) = tan30°/(1 + 5/2).",
       "μ ≥ 0.165.")),
]

CH['Semiconductor Electronics'] = [
 C("Doping, and the two kinds of semiconductor",
   "A pure semiconductor has equal numbers of electrons and holes. Adding a "
   "pentavalent atom (P, As, Sb) donates a spare electron and gives n-type; a "
   "trivalent one (B, Al, Ga, In) leaves a hole and gives p-type. Both remain "
   "electrically neutral — doping changes which carrier is plentiful, not the "
   "total charge. And nₑn_h = nᵢ² always holds.",
   ex=("In a sample nₑ = 10¹⁹ m⁻³ and nᵢ = 10¹⁶ m⁻³. Find n_h and the type.",
       "n_h = nᵢ²/nₑ = 10³² / 10¹⁹.",
       "n_h = 10¹³ m⁻³; electrons dominate, so it is n-type.")),
 C("The junction and its two biases",
   "Where p meets n, carriers diffuse across and leave behind fixed ions — a "
   "depletion layer with a built-in field opposing further diffusion. Forward "
   "bias (p to +) shrinks the layer and current flows freely; reverse bias widens "
   "it and only a tiny minority-carrier current survives. That asymmetry is the "
   "whole of rectification.",
   fig='pn_junction',
   ex=("Why is a photodiode used in reverse bias?",
       "The reverse current is carried by minority carriers, which are few, so "
       "light-generated pairs make a large <i>fractional</i> change.",
       "Because the fractional change in current is far bigger there.")),
 C("Rectifiers",
   "A half-wave rectifier passes one half of each cycle, so the ripple comes at "
   "the input frequency. A full-wave rectifier inverts the other half rather than "
   "discarding it, so the ripple comes at twice the input frequency. That factor "
   "of two is the single most-asked fact about rectifiers.",
   ex=("A full-wave rectifier runs from 50 Hz mains. What is the ripple "
       "frequency?",
       "Both halves are used, so there are two pulses per cycle.",
       "100 Hz.")),
 C("Transistors and gates",
   "For amplification the emitter junction is forward biased and the collector "
   "junction reverse biased. β = I_c/I_b is the current gain, typically in the "
   "hundreds, and a common-emitter amplifier inverts the signal by π. On the "
   "digital side, NAND and NOR are universal — any logic function can be built "
   "from either alone.",
   ex=("A transistor has β = 100 and I_b = 20 μA. Find I_c and Iₑ.",
       "I_c = βI_b = 2 mA; Iₑ = I_c + I_b.",
       "I_c = 2 mA, Iₑ = 2.02 mA.")),
]

CH['Thermodynamics'] = [
 C("The first law is bookkeeping",
   "ΔQ = ΔU + ΔW says heat put in either raises the internal energy or comes out "
   "as work. For an ideal gas ΔU = nC_VΔT in <i>every</i> process, not just at "
   "constant volume — because U depends only on temperature. That one licence "
   "solves most numerical questions in the chapter.",
   ex=("2 moles of a monatomic gas are heated from 300 K to 400 K at constant "
       "pressure. Find ΔU.",
       "ΔU = nC_VΔT = 2 × (3/2)(8.314) × 100, regardless of the constant "
       "pressure.",
       "≈ 2494 J.")),
 C("The four processes, and their shapes",
   "Isothermal keeps T fixed so ΔU = 0 and Q = W; adiabatic exchanges no heat so "
   "W = −ΔU; isobaric and isochoric fix p and V. On a p–V diagram the adiabatic "
   "is the steeper of the two curves through a point, by the factor γ, and work "
   "is the area under the path.",
   ex=("A gas expands adiabatically to eight times its volume, γ = 5/3. Find the "
       "temperature ratio.",
       "TV^(γ−1) is constant: T₂/T₁ = (1/8)^(2/3).",
       "T₂ = T₁/4.")),
 C("Cyclic processes and engines",
   "Round a closed cycle ΔU = 0, so the heat taken in equals the net work — the "
   "area enclosed on the p–V diagram, positive if the loop runs clockwise. "
   "Efficiency is always W/Q_in, and no engine between two reservoirs can beat "
   "the Carnot value 1 − T₂/T₁.",
   fig='carnot_pv',
   ex=("A Carnot engine works between 500 K and 300 K. What is its efficiency?",
       "η = 1 − T₂/T₁ = 1 − 300/500.",
       "40%.")),
 C("Refrigerators run the cycle backwards",
   "A refrigerator takes heat from the cold space and dumps more into the room, "
   "paid for by work. Its coefficient of performance β = Q₂/W = T₂/(T₁ − T₂) can "
   "be much greater than one, which is not a violation of anything — it is not an "
   "efficiency.",
   ex=("A refrigerator keeps 270 K in a 300 K room. Find its maximum COP.",
       "β = T₂/(T₁ − T₂) = 270/30.",
       "9.")),
]

CH['Dual Nature of Matter and Radiation'] = [
 C("Light arrives in packets",
   "The photoelectric effect cannot be explained by waves: emission is "
   "instantaneous, it stops below a threshold frequency however bright the light, "
   "and the electrons' maximum energy depends on frequency but not on intensity. "
   "Einstein's hν = φ₀ + K_max accounts for all three at once.",
   ex=("Light of 400 nm falls on a metal of work function 2.0 eV. Find K_max.",
       "E = 1240/400 = 3.1 eV; K_max = 3.1 − 2.0.",
       "1.1 eV.")),
 C("Intensity versus frequency",
   "Turning the light up sends more photons, so more electrons come out — the "
   "photocurrent rises — but each photon still carries hν, so K_max and the "
   "stopping potential do not move. Raising the frequency does the opposite. "
   "Keeping these two straight answers most of the graph questions.",
   fig='photoelectric_graph',
   ex=("The stopping potential for a metal is 1.5 V. What is the maximum kinetic "
       "energy of the emitted electrons?",
       "eV₀ = K_max, and in electronvolts the numbers are the same.",
       "1.5 eV.")),
 C("Matter waves",
   "Every particle has a wavelength λ = h/p. It is measurable for electrons and "
   "invisible for anything you can see, because h is so small. For a particle of "
   "given kinetic energy λ = h/√(2mK), so the heavier particle has the shorter "
   "wavelength — a fact that decides many comparison questions in one line.",
   ex=("Find the de Broglie wavelength of an electron accelerated through 100 V.",
       "λ = 12.27/√V Å = 12.27/10.",
       "1.227 Å.")),
]

CH['Electrostatics'] = [
 C("Field and potential are different questions",
   "E is a vector and adds vectorially; V is a scalar and adds arithmetically. "
   "They are independent: inside a charged shell E = 0 but V is not, and on the "
   "equatorial plane of a dipole V = 0 but E is not. Questions exploit this "
   "constantly, so read which one is being asked.",
   ex=("Two equal and opposite charges sit 2a apart. What is the potential "
       "midway between them?",
       "V = kq/a + k(−q)/a.",
       "Zero — though the field there is certainly not.")),
 C("Gauss's law, and when it helps",
   "The flux out of any closed surface depends only on the charge inside it. That "
   "is always true, but it only <i>computes</i> anything when symmetry makes E "
   "constant over the surface — spherical, cylindrical or planar. Charges outside "
   "contribute no net flux, although they do change E at every point.",
   fig='gauss_sphere',
   ex=("A charge q sits at the centre of a cube. What is the flux through one "
       "face?",
       "Total flux q/ε₀ shared equally among six faces.",
       "q/6ε₀.")),
 C("The dipole",
   "Two equal and opposite charges a short distance apart behave as a single "
   "object with moment p = q(2a), pointing from − to +. Its field falls as 1/r³, "
   "faster than a point charge, and on the axis it is twice the equatorial value. "
   "In a uniform field it feels a torque p × E but no net force.",
   fig='dipole_field',
   ex=("A dipole of moment 2×10⁻⁶ C·m sits at 30° to a field of 10⁵ N/C. Find "
       "the torque.",
       "τ = pE sinθ = 2×10⁻⁶ × 10⁵ × 0.5.",
       "0.1 N·m.")),
 C("Conductors in a field",
   "Inside a conductor in equilibrium the field is zero, the whole body is one "
   "equipotential, and all excess charge lives on the surface, where the field is "
   "σ/ε₀ and perpendicular to the surface. This is why a car is a safe place in a "
   "thunderstorm.",
   ex=("A solid metal sphere carries charge Q. What is the field at a point "
       "inside it?",
       "Electrostatic equilibrium forces E = 0 throughout the metal.",
       "Zero, wherever inside you look.")),
]

CH['Current Electricity'] = [
 C("Current, drift and why lamps light instantly",
   "Electrons drift at perhaps a tenth of a millimetre per second, yet a lamp "
   "lights the moment you flick the switch. The resolution is that the electric "
   "field is established along the wire at nearly the speed of light, and every "
   "electron everywhere starts moving at once.",
   ex=("A copper wire of area 10⁻⁶ m² carries 1 A with n = 8.5×10²⁸ m⁻³. Find "
       "the drift speed.",
       "v_d = I/(nAe) = 1/(8.5×10²⁸ × 10⁻⁶ × 1.6×10⁻¹⁹).",
       "≈ 7.4×10⁻⁵ m/s.")),
 C("Resistance, resistivity and stretching",
   "R = ρL/A is geometry; ρ is the material. Stretching a wire conserves its "
   "volume, so doubling the length quarters the area and R goes up four times — "
   "R ∝ L². This appears in some form in most years.",
   ex=("A wire is stretched to twice its length. What happens to its resistance?",
       "Volume fixed, so A halves twice over: R ∝ L².",
       "It becomes four times as large.")),
 C("emf versus terminal voltage",
   "A cell's emf is what it would deliver with no current flowing; the terminal "
   "voltage ε − Ir is what you actually measure while it works. This is why a "
   "potentiometer, which draws no current at balance, measures the true emf and a "
   "voltmeter cannot.",
   ex=("A cell of emf 2 V and internal resistance 0.5 Ω drives 2 A. Find the "
       "terminal voltage.",
       "V = ε − Ir = 2 − 2(0.5).",
       "1 V.")),
 C("The Wheatstone bridge and the metre bridge",
   "At balance no current crosses the galvanometer, so P/Q = R/S — and the result "
   "does not involve the galvanometer's resistance or the cell's. That "
   "independence is exactly why null methods are accurate. The metre bridge is "
   "the same idea with a uniform wire, giving R/S = l/(100 − l).",
   fig='wheatstone',
   ex=("A metre bridge balances at 40 cm with a 3 Ω known resistance in the "
       "right gap. Find the unknown in the left gap.",
       "R/S = l/(100 − l) → R/3 = 40/60.",
       "2 Ω.")),
]

CH['Wave Optics'] = [
 C("Interference needs coherence",
   "Two sources interfere only if their phase difference stays constant. Two "
   "independent lamps never do, which is why Young used one slit to feed two. "
   "Bright fringes appear where the path difference is a whole number of "
   "wavelengths, dark ones at odd half-wavelengths.",
   fig='ydse',
   ex=("Light of 600 nm, slits 0.3 mm apart, screen 1 m away. Find the fringe "
       "width.",
       "β = λD/d = 600×10⁻⁹ × 1 / 0.3×10⁻³.",
       "2 mm.")),
 C("Interference and diffraction look different",
   "Interference fringes are evenly spaced and equally bright. Diffraction "
   "fringes are not: the central maximum is twice as wide as the others and far "
   "brighter, and the intensity falls away quickly. If a question shows you a "
   "graph, the width of the central band tells you which phenomenon it is.",
   ex=("A single slit of width 0.2 mm is lit by 500 nm light, screen 1 m away. "
       "Find the width of the central maximum.",
       "First minima at a sinθ = λ, so the half-width is λD/a; the full width is "
       "2λD/a = 2 × 500×10⁻⁹ / 0.2×10⁻³.",
       "5 mm.")),
 C("Polarisation",
   "Only transverse waves can be polarised, which is how we know light is "
   "transverse and sound is not. Unpolarised light loses exactly half its "
   "intensity through the first polaroid whatever its orientation; from the "
   "second onwards Malus's law I = I₀cos²θ takes over.",
   ex=("Unpolarised light of intensity I₀ passes two polaroids at 60°. What "
       "emerges?",
       "First halves it: I₀/2. Then Malus: (I₀/2)cos²60° = (I₀/2)(1/4).",
       "I₀/8.")),
]

CH['Oscillations'] = [
 C("What makes a motion simple harmonic",
   "Not that it repeats, but that the restoring force is proportional to the "
   "displacement and points back at the mean position: a = −ω²x. Test any "
   "candidate motion against that relation; if it holds, everything else — the "
   "period, the energy, the phase — follows.",
   fig='shm_circle',
   ex=("A particle moves as x = 5 sin(4t). Find its period and maximum "
       "acceleration.",
       "ω = 4, T = 2π/ω; a_max = ω²A = 16 × 5.",
       "T = π/2 s, a_max = 80 m/s².")),
 C("Energy in SHM",
   "Kinetic energy is greatest at the centre and zero at the extremes; potential "
   "energy is the mirror image; the total ½kA² never changes. Both vary at "
   "<i>twice</i> the frequency of the displacement, because they depend on x².",
   ex=("At what displacement is the kinetic energy of an oscillator equal to its "
       "potential energy?",
       "½k(A² − x²) = ½kx² gives x² = A²/2.",
       "x = A/√2.")),
 C("Springs and pendulums",
   "For a spring T = 2π√(m/k); for a pendulum T = 2π√(L/g), independent of the "
   "bob's mass and valid only for small swings. Springs in parallel stiffen (k "
   "adds) and shorten the period; cutting a spring into n pieces makes each piece "
   "n times stiffer, not n times softer.",
   ex=("A pendulum has period 2 s on the ground. What is its period in a lift "
       "accelerating upward at g?",
       "Effective gravity becomes 2g, and T ∝ 1/√g.",
       "2/√2 ≈ 1.41 s.")),
]

CH['Units, Dimensions, Errors and Experimental Skills'] = [
 C("Dimensional analysis, and what it cannot do",
   "Checking dimensions catches wrong formulae quickly and can reconstruct a "
   "relation up to a dimensionless constant. It cannot find that constant, cannot "
   "handle a sum of terms, and cannot tell work from torque — both are ML²T⁻².",
   ex=("Show that ½mv² and mgh have the same dimensions.",
       "[½mv²] = M(LT⁻¹)² = ML²T⁻²; [mgh] = M(LT⁻²)(L) = ML²T⁻².",
       "Both ML²T⁻², as any energy must be.")),
 C("How errors combine",
   "Absolute errors add for sums and differences; <i>relative</i> errors add for "
   "products and quotients, weighted by the power. So the quantity raised to the "
   "highest power dominates the accuracy and deserves the most careful "
   "measurement. Note that errors always add, whatever the sign in the formula.",
   ex=("In ρ = m/V, m is measured to 2% and V to 3%. Find the error in ρ.",
       "Relative errors add: 2% + 3%.",
       "5%.")),
 C("Reading a vernier and a screw gauge",
   "Least count is the smallest interval the instrument can resolve: for a "
   "vernier, one main-scale division divided by the number of vernier divisions; "
   "for a screw gauge, the pitch divided by the number of circular divisions. "
   "Then reading = main scale + LC × coinciding division, and the zero error is "
   "subtracted with its own sign.",
   ex=("A screw gauge has pitch 1 mm and 100 divisions. What is its least count?",
       "LC = pitch / divisions = 1/100.",
       "0.01 mm.")),
]

CH['Laws of Motion'] = [
 C("Free body diagrams first",
   "Draw the object alone and mark only the real forces on it — weight, normal, "
   "tension, friction, applied. 'Centripetal force' is not an extra arrow; it is "
   "the name for whatever resultant happens to point at the centre. Most errors "
   "in this chapter are forces invented or forgotten at this stage.",
   fig='incline_fbd',
   ex=("A 5 kg block sits on a 30° incline. Find the component of weight along "
       "the slope.",
       "mg sinθ = 5 × 10 × 0.5.",
       "25 N.")),
 C("Friction adjusts itself",
   "Static friction is not μN; it is whatever it needs to be to prevent sliding, "
   "up to a maximum of μ_sN. Once sliding begins it drops to the constant μ_kN. "
   "The angle at which a block just begins to slide gives tanθ = μ_s directly.",
   ex=("A 10 N horizontal push is applied to a 5 kg block with μ_s = 0.4. Does "
       "it move?",
       "Maximum static friction = 0.4 × 50 = 20 N, which exceeds 10 N.",
       "No — and the friction acting is 10 N, not 20 N.")),
 C("Circular motion and banking",
   "Something must supply mv²/r. On a banked road the horizontal component of the "
   "normal reaction does it, giving tanθ = v²/rg for the no-friction design "
   "speed. In a vertical circle gravity helps at the top, so the minimum speed "
   "there is √(gr), where the string tension has just fallen to zero.",
   ex=("What is the maximum speed on a 100 m radius curve banked at 30°, "
       "friction ignored?",
       "v = √(rg tanθ) = √(100 × 10 × 0.577).",
       "≈ 24 m/s.")),
]

CH['Mechanical Properties of Fluids'] = [
 C("Pressure depends only on depth",
   "The pressure at a point in a liquid is p₀ + hρg and has nothing to do with "
   "the shape or the total volume of the vessel — the hydrostatic paradox. Pascal's "
   "principle then says a pressure applied anywhere is transmitted undiminished, "
   "which is what a hydraulic lift exploits.",
   ex=("A hydraulic press has pistons of area 1 cm² and 100 cm². What force on "
       "the small one lifts 1000 N?",
       "F₁/A₁ = F₂/A₂, so F₁ = 1000 × 1/100.",
       "10 N.")),
 C("Bernoulli: fast means low pressure",
   "Along a streamline p + ½ρv² + ρgh stays constant, so where a tube narrows the "
   "flow speeds up and the pressure drops. This explains the venturi meter, the "
   "lift on an aerofoil and why a shower curtain is drawn inwards. It assumes "
   "steady, incompressible, non-viscous flow.",
   ex=("Water escapes from a hole 5 m below the surface of a tank. Find the "
       "speed.",
       "Torricelli: v = √(2gh) = √(2 × 10 × 5).",
       "10 m/s.")),
 C("Surface tension and viscosity",
   "Surface tension makes a liquid behave as though it had a stretched skin: the "
   "excess pressure inside a drop is 2S/R, and inside a soap bubble 4S/R because "
   "it has two surfaces. Viscosity resists flow, and a small sphere falling "
   "through a fluid reaches a terminal velocity proportional to r² — which is why "
   "big raindrops fall faster.",
   ex=("Two drops of radius r merge into one. Is energy released or absorbed?",
       "New radius 2^(1/3)r, so the total surface area falls.",
       "Released — merging always reduces the surface energy.")),
]

CH['Gravitation'] = [
 C("g above and below the surface",
   "Going up, g falls as 1/r². Going down, it falls <i>linearly</i> and reaches zero "
   "at the centre, because only the mass inside your radius pulls on you. The two "
   "behaviours are not symmetric, and questions like to test exactly that.",
   ex=("At what height is g one quarter of its surface value?",
       "g ∝ 1/r², so r must double: r = 2R means h = R.",
       "At a height equal to the Earth's radius.")),
 C("Orbits and escape",
   "Orbital speed √(GM/r) falls as the orbit widens while the period grows — so "
   "the 'faster' satellite is the lower one. Escape velocity √(2GM/R) is √2 times "
   "the surface orbital speed, and is independent of the escaping body's mass and "
   "of the direction it is fired.",
   ex=("Escape velocity from Earth is 11.2 km/s. What is it from a planet of "
       "the same density and twice the radius?",
       "v_e = R√(8πGρ/3), so at the same density v_e ∝ R.",
       "22.4 km/s.")),
 C("Energy of a satellite",
   "A bound satellite has E = −GMm/2r, which is negative and equal to −K. The "
   "counter-intuitive consequence is that firing the engines forward moves the "
   "satellite to a higher orbit where it travels <i>more slowly</i>.",
   ex=("How much energy is needed to move a satellite of mass m from radius r "
       "to 2r?",
       "E = −GMm/2r, so ΔE = −GMm/4r − (−GMm/2r).",
       "GMm/4r.")),
]

CH['Nuclei'] = [
 C("Mass defect and binding energy",
   "A nucleus weighs less than its parts; the missing mass, times c², is the "
   "energy that would be needed to pull it apart. 1 u corresponds to 931.5 MeV, "
   "which converts most of these problems into one multiplication.",
   ex=("A nucleus has a mass defect of 0.05 u. Find its binding energy.",
       "B = 0.05 × 931.5.",
       "≈ 46.6 MeV.")),
 C("Why both fusion and fission release energy",
   "Binding energy per nucleon rises steeply for light nuclei, peaks near iron, "
   "then falls slowly. Moving <i>towards</i> the peak from either side releases "
   "energy — so light nuclei fuse and heavy ones split, and iron does neither.",
   fig='be_curve',
   ex=("Why is iron the end point of fusion in a star?",
       "B/A is maximum near A ≈ 56, so fusing beyond it would absorb energy.",
       "Because iron already sits at the top of the binding energy curve.")),
 C("Radioactive decay is statistical",
   "Each nucleus has a fixed probability of decaying per second, so the number "
   "left falls exponentially. The half-life is a property of the nuclide alone — "
   "no temperature, pressure or chemical treatment changes it. Activity, which is "
   "what a counter reads, falls with the same half-life.",
   ex=("A sample has a half-life of 10 days. What fraction remains after 40 days?",
       "Four half-lives: (1/2)⁴.",
       "1/16.")),
]

CH['Electromagnetic Induction'] = [
 C("Flux change, not flux, makes an emf",
   "An emf appears only while the flux is changing — by the field, by the area, "
   "or by the orientation. A loop moving entirely inside a uniform field has no "
   "flux change and no emf, however fast it goes.",
   ex=("A 100-turn coil of area 0.01 m² sits in a field falling from 0.5 T to "
       "zero in 0.1 s. Find the emf.",
       "ε = N ΔΦ/Δt = 100 × (0.5 × 0.01)/0.1.",
       "5 V.")),
 C("Lenz's law is energy conservation",
   "The induced current always opposes the change that produced it. Push a magnet "
   "towards a loop and the loop's near face becomes a north pole, pushing back — "
   "so you do work, and that work is what appears as electrical energy. If it "
   "went the other way you would have a perpetual motion machine.",
   fig='lenz_loop',
   ex=("A magnet is dropped down a copper pipe. Why does it fall slowly?",
       "The changing flux induces eddy currents whose field opposes the motion.",
       "Lenz's law — the induced currents brake it.")),
 C("Self inductance and the time constant",
   "A coil opposes changes in its own current, with back-emf L dI/dt. So at the "
   "instant of switching on the current is zero but rising fastest; at the steady "
   "state it is maximum and no longer changing. The approach takes a time of "
   "order L/R.",
   ex=("A 2 H coil carries 3 A. How much energy is stored in its field?",
       "U = ½LI² = ½ × 2 × 9.",
       "9 J.")),
]

CH['Moving Charges and Magnetism'] = [
 C("A magnetic force never does work",
   "F = qv × B is always perpendicular to the velocity, so it changes direction "
   "but never speed. A charge entering perpendicular to a uniform field therefore "
   "moves in a circle of radius mv/qB, and its period 2πm/qB does not depend on "
   "how fast it is going — the fact a cyclotron is built on.",
   ex=("A proton of momentum p enters a field B perpendicularly. What happens to "
       "the radius if p doubles?",
       "r = p/qB is directly proportional to momentum.",
       "It doubles.")),
 C("Fields from currents",
   "A long straight wire gives μ₀I/2πr; a loop gives μ₀I/2R at its centre; a long "
   "solenoid gives a uniform μ₀nI inside and almost nothing outside. Ampère's law "
   "gets these quickly wherever the symmetry allows it.",
   fig='solenoid_field',
   ex=("A solenoid 50 cm long has 500 turns and carries 2 A. Find B inside.",
       "n = 500/0.5 = 1000 per metre; B = μ₀nI = 4π×10⁻⁷ × 1000 × 2.",
       "≈ 2.5×10⁻³ T.")),
 C("Forces between currents",
   "Two parallel wires carrying currents the same way attract; opposite ways, "
   "repel. This is the opposite of what charges do, and it is the definition of "
   "the ampere.",
   ex=("Two wires 1 m apart each carry 1 A in the same direction. Find the force "
       "per metre.",
       "F/l = μ₀I₁I₂/2πd = 2×10⁻⁷ × 1 × 1 / 1.",
       "2×10⁻⁷ N/m, attractive.")),
]

CH['Kinematics'] = [
 C("Graphs carry the information",
   "The slope of a displacement–time graph is velocity; the slope of a "
   "velocity–time graph is acceleration; the area under it is displacement. Many "
   "questions are far quicker read off a sketch than solved with the equations.",
   ex=("A body decelerates uniformly from 20 m/s to rest in 5 s. How far does it "
       "travel?",
       "Area of the triangle under the v–t graph: ½ × 5 × 20.",
       "50 m.")),
 C("Projectiles are two independent motions",
   "Horizontally there is no acceleration; vertically there is −g. They share only "
   "the time. At the top of the flight the vertical component is zero but the "
   "speed is not — it is u cosθ. Two angles θ and 90° − θ give the same range.",
   ex=("A ball is thrown at 20 m/s at 30°. Find its range (g = 10).",
       "R = u²sin2θ/g = 400 × sin60° / 10.",
       "≈ 34.6 m.")),
 C("Relative velocity",
   "Work in the frame that makes the problem simple. For a boat crossing a river, "
   "the shortest <i>path</i> needs the boat aimed upstream so the drift cancels; the "
   "shortest <i>time</i> needs it aimed straight across. These are different answers "
   "to different questions.",
   ex=("A river flows at 3 m/s and a boat rows at 5 m/s. At what angle to the "
       "bank must it head to land straight opposite?",
       "sinθ = 3/5 upstream from the perpendicular.",
       "37° upstream of straight across.")),
]

CH['Atoms'] = [
 C("Bohr's picture, and where it applies",
   "Angular momentum comes in multiples of h/2π, which quantises the radii and "
   "the energies: rₙ ∝ n²/Z and Eₙ = −13.6Z²/n² eV. It works only for "
   "one-electron species — H, He⁺, Li²⁺ — and fails for everything else.",
   ex=("Find the energy of the n = 2 level of He⁺.",
       "E = −13.6 Z²/n² = −13.6 × 4/4.",
       "−13.6 eV.")),
 C("Spectral series",
   "Electrons falling to n = 1 give the Lyman series in the ultraviolet, to n = 2 "
   "the Balmer series in the visible, to n = 3 the Paschen series in the "
   "infrared. A sample excited to level n can emit n(n − 1)/2 different lines.",
   ex=("How many spectral lines can hydrogen atoms excited to n = 4 emit?",
       "n(n − 1)/2 = 4 × 3 / 2.",
       "6.")),
]

CH['Mechanical Properties of Solids'] = [
 C("Stress, strain and Young's modulus",
   "Stress is force per area, strain is fractional deformation, and within the "
   "elastic limit their ratio is a constant of the material. A larger Y means a "
   "stiffer, <i>more</i> elastic material in the physics sense — steel is more elastic "
   "than rubber, whatever everyday usage suggests.",
   ex=("A 2 m wire of area 10⁻⁶ m² stretches 1 mm under 100 N. Find Y.",
       "Y = FL/AΔl = 100 × 2 / (10⁻⁶ × 10⁻³).",
       "2×10¹¹ N/m².")),
 C("Energy stored in a stretched wire",
   "The work done is ½FΔl, not FΔl, because the force builds up from zero as the "
   "wire stretches. Per unit volume that is ½ × stress × strain.",
   ex=("A wire stretches 2 mm under a final load of 50 N. Find the stored energy.",
       "U = ½FΔl = ½ × 50 × 2×10⁻³.",
       "0.05 J.")),
]

CH['Electromagnetic Waves'] = [
 C("What an electromagnetic wave is",
   "Oscillating electric and magnetic fields, perpendicular to each other and to "
   "the direction of travel, in phase, with E₀ = cB₀. They need no medium, carry "
   "both energy and momentum, and are undeflected by electric or magnetic fields "
   "because they are uncharged.",
   ex=("An electromagnetic wave has E₀ = 6 V/m. Find B₀.",
       "B₀ = E₀/c = 6 / 3×10⁸.",
       "2×10⁻⁸ T.")),
 C("The spectrum, and displacement current",
   "In order of rising frequency: radio, microwave, infrared, visible "
   "(400–700 nm), ultraviolet, X-ray, gamma. Maxwell's displacement current "
   "ε₀ dΦ_E/dt is what completes Ampère's law inside a charging capacitor, where "
   "no charge actually crosses the gap — and it is what makes the wave possible.",
   ex=("Arrange X-rays, microwaves and visible light by increasing wavelength.",
       "Wavelength falls as frequency rises.",
       "X-rays &lt; visible &lt; microwaves.")),
]

CH['Work, Energy and Power'] = [
 C("Work needs a component along the displacement",
   "W = Fd cosθ, so a force perpendicular to the motion does no work at all — "
   "which is why centripetal force, the magnetic force and the normal reaction on "
   "a level floor never appear in an energy equation.",
   ex=("A 10 N force is applied at 60° to the displacement of 5 m. Find the work.",
       "W = Fd cosθ = 10 × 5 × 0.5.",
       "25 J.")),
 C("The work–energy theorem is the shortcut",
   "The net work done on a body equals its change in kinetic energy, whatever the "
   "forces are and however complicated the path. It is usually the fastest route "
   "past an unknown or varying acceleration.",
   ex=("A 2 kg block slides 5 m along a rough floor (μ = 0.2) and stops. Find "
       "its initial speed.",
       "½mv² = μmgd → v² = 2 × 0.2 × 10 × 5.",
       "v ≈ 4.47 m/s.")),
]

CH['Kinetic Theory of Gases'] = [
 C("Temperature is average kinetic energy",
   "The average translational kinetic energy per molecule is (3/2)kT, the same "
   "for every gas at the same temperature whatever its molar mass. Since "
   "v_rms = √(3RT/M), the lighter gas moves faster — which is Graham's law.",
   ex=("At the same temperature, compare v_rms for helium (M = 4) and oxygen "
       "(M = 32).",
       "v ∝ 1/√M, so the ratio is √(32/4).",
       "Helium is √8 ≈ 2.83 times faster.")),
 C("Degrees of freedom fix the heat capacities",
   "Each degree of freedom carries ½kT. Monatomic gases have 3, rigid diatomics "
   "5, polyatomics 6, so C_V = (f/2)R and γ = 1 + 2/f: 5/3, 7/5 and 4/3. The more "
   "complicated the molecule, the closer γ comes to 1.",
   ex=("Find γ for a rigid diatomic gas.",
       "f = 5, so γ = 1 + 2/5.",
       "1.4.")),
]

CH['Waves and Sound'] = [
 C("Speed belongs to the medium, frequency to the source",
   "When a wave crosses into a new medium its speed and wavelength change but its "
   "frequency does not. On a string v = √(T/μ); in a gas v = √(γRT/M), which is "
   "independent of pressure but rises with temperature.",
   ex=("A string of linear density 0.01 kg/m is under 40 N tension. Find the "
       "wave speed.",
       "v = √(T/μ) = √(40/0.01).",
       "63.2 m/s.")),
 C("Pipes, strings and harmonics",
   "A string fixed at both ends and a pipe open at both ends give all harmonics; "
   "a pipe closed at one end gives only the odd ones, and its fundamental is half "
   "that of an open pipe of the same length. Beats between two close frequencies "
   "come at the difference frequency.",
   ex=("Two tuning forks of 256 Hz and 260 Hz sound together. How many beats per "
       "second?",
       "f_beat = |f₁ − f₂|.",
       "4.")),
 C("The Doppler effect",
   "Approach raises the observed frequency and recession lowers it. For sound the "
   "motion of source and observer matter <i>separately</i>, because the medium defines "
   "a rest frame; for light only the relative velocity counts. There is no shift "
   "at all when the motion is perpendicular to the line of sight.",
   ex=("A source of 500 Hz approaches a stationary observer at 30 m/s "
       "(v = 330 m/s). Find the observed frequency.",
       "f′ = f v/(v − v_s) = 500 × 330/300.",
       "550 Hz.")),
]

CH['Alternating Current'] = [
 C("Phase, and what each element does",
   "In a resistor current and voltage are in step. An inductor makes the current "
   "lag by a quarter cycle, a capacitor makes it lead by a quarter cycle. Because "
   "of those phase shifts a pure L or C consumes no average power at all — the "
   "wattless current.",
   ex=("A 50 Hz supply drives a 0.1 H inductor. Find its reactance.",
       "X_L = ωL = 2π(50)(0.1).",
       "≈ 31.4 Ω.")),
 C("Series LCR and resonance",
   "The two reactances oppose each other, so the impedance is √(R² + (X_L − X_C)²). "
   "When they are equal the circuit is purely resistive: impedance minimum, "
   "current maximum, power factor 1. That is resonance, at ω₀ = 1/√(LC).",
   fig='lcr_series',
   ex=("Find the resonant frequency for L = 2 H and C = 8 μF.",
       "f₀ = 1/(2π√(LC)) = 1/(2π√(16×10⁻⁶)).",
       "≈ 39.8 Hz.")),
 C("Transformers",
   "A transformer trades voltage against current at constant power, using mutual "
   "induction — so it works on a.c. only. Stepping the voltage up for "
   "transmission cuts I²R losses in the cables, which is why the grid runs at "
   "hundreds of kilovolts.",
   ex=("A transformer steps 220 V to 22 V. If the primary carries 1 A, what does "
       "the secondary carry (ideally)?",
       "V_pI_p = V_sI_s → I_s = 220 × 1 / 22.",
       "10 A.")),
]

CH['Centre of Mass and Collisions'] = [
 C("The centre of mass carries on regardless",
   "Internal forces cannot move it. When a shell explodes in flight, the fragments "
   "fly everywhere but their centre of mass continues along the original "
   "parabola, because gravity is the only external force.",
   ex=("Two masses 2 kg and 3 kg are at x = 0 and x = 5 m. Where is the centre of "
       "mass?",
       "x = (2×0 + 3×5)/5.",
       "x = 3 m.")),
 C("Elastic and inelastic collisions",
   "Momentum is conserved in every collision; kinetic energy only in an elastic "
   "one. The coefficient of restitution e runs from 1 (elastic) to 0 (they stick). "
   "For equal masses colliding elastically with one at rest, the two simply swap "
   "velocities.",
   ex=("A 1 kg ball at 4 m/s hits an identical stationary ball elastically. Find "
       "the final velocities.",
       "Equal masses exchange velocities in a head-on elastic collision.",
       "The first stops; the second moves off at 4 m/s.")),
]

CH['Thermal Properties and Calorimetry'] = [
 C("Heat, temperature and latent heat",
   "Supplying heat usually raises the temperature by Q = mcΔT, but during melting "
   "or boiling the temperature holds still while the latent heat goes into "
   "breaking bonds. On a heating curve that shows as a flat step.",
   ex=("How much heat melts 100 g of ice at 0 °C? (L_f = 334 J/g)",
       "Q = mL = 100 × 334.",
       "33.4 kJ.")),
 C("Conduction, radiation and cooling",
   "In a steady state the <i>rate</i> of heat flow is the same through every section "
   "of a compound rod, though the temperature drops differ. A body radiates as "
   "T⁴ (Stefan) with its peak wavelength inversely proportional to T (Wien), and "
   "for small excess temperatures cools exponentially towards its surroundings.",
   ex=("A body's absolute temperature doubles. By what factor does its radiated "
       "power rise?",
       "P ∝ T⁴, so 2⁴.",
       "16 times.")),
]

CH['Magnetism and Matter'] = [
 C("Three kinds of magnetic material",
   "Diamagnetics have no permanent moments and are weakly repelled; paramagnetics "
   "have moments that partly align and are weakly attracted, obeying Curie's law "
   "χ ∝ 1/T; ferromagnetics have domains and are strongly attracted, until the "
   "Curie temperature turns them paramagnetic.",
   ex=("A material has susceptibility −1.2×10⁻⁵. What kind is it?",
       "Negative and very small.",
       "Diamagnetic.")),
 C("Hysteresis and choosing a core",
   "Taking a ferromagnetic round a full cycle traces a loop whose area is the "
   "energy lost per cycle. Soft iron has a thin loop and is used for transformer "
   "cores and electromagnets; steel has a fat one and makes permanent magnets.",
   ex=("Why is soft iron, not steel, used for a transformer core?",
       "Its hysteresis loop is narrow, so less energy is wasted each cycle.",
       "To minimise hysteresis loss.")),
]

CH['Communication Systems'] = [
 C("Why signals are modulated",
   "An efficient antenna must be about a quarter of a wavelength long, and the "
   "power radiated falls off as 1/λ². Audio frequencies would need antennas "
   "kilometres high, so the message is impressed on a high-frequency carrier "
   "instead. This chapter left the syllabus after 2022 and appears here only "
   "because the 2022 papers still set it.",
   ex=("A transmitting antenna is 180 m tall. What is its line-of-sight range? "
       "(R = 6400 km)",
       "d = √(2Rh) = √(2 × 6.4×10⁶ × 180).",
       "≈ 48 km.")),
]
