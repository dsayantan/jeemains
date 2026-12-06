# -*- coding: utf-8 -*-
"""Physics content for the JEE Main PYQ revision document.

One entry per chapter in chapters.PHYSICS.  Each carries:
  formulae -- (what it is, the formula) pairs, the things to have by heart
  must     -- concepts, definitions, values and trends to memorise
  traps    -- the specific mistake the papers keep testing for

Superscripts and subscripts are Unicode so the text stays searchable; reportlab
markup (<b>, <i>) is available but deliberately rare.
"""

CH = {}

CH['Ray Optics'] = dict(formulae=[
 ("Reflection at a spherical mirror", "1/v + 1/u = 1/f,   f = R/2"),
 ("Magnification, mirror", "m = −v/u = h′/h"),
 ("Refraction at a plane surface", "n₁ sin i = n₂ sin r   (Snell)"),
 ("Apparent depth", "n = real depth / apparent depth;  shift = t(1 − 1/n)"),
 ("Critical angle", "sin C = n₂/n₁   (denser → rarer)"),
 ("Refraction at a single spherical surface", "n₂/v − n₁/u = (n₂ − n₁)/R"),
 ("Lens maker's formula", "1/f = (n − 1)(1/R₁ − 1/R₂)"),
 ("Thin lens formula", "1/v − 1/u = 1/f;   m = v/u"),
 ("Power of a lens", "P = 1/f (metres), in dioptre;  P = P₁ + P₂ − d P₁P₂"),
 ("Lenses in contact", "1/F = 1/f₁ + 1/f₂ + …"),
 ("Silvered lens (equivalent mirror)", "1/F = 2/f_lens + 1/f_mirror"),
 ("Prism, deviation", "δ = i + e − A,   r₁ + r₂ = A"),
 ("Prism at minimum deviation", "n = sin((A + δₘ)/2) / sin(A/2);  i = e, r = A/2"),
 ("Thin prism", "δ = (n − 1)A"),
 ("Angular dispersion / dispersive power", "θ = (n_V − n_R)A;  ω = (n_V − n_R)/(n_y − 1)"),
 ("Dispersion without deviation", "(n₁ − 1)A₁ = −(n₂ − 1)A₂"),
 ("Deviation without dispersion", "ω₁δ₁ + ω₂δ₂ = 0"),
 ("Simple microscope", "M = 1 + D/f (image at D);  M = D/f (at ∞)"),
 ("Compound microscope", "M = (v₀/u₀)(1 + D/fₑ);  L ≈ v₀ + fₑ"),
 ("Astronomical telescope", "M = f₀/fₑ (normal adjustment),  L = f₀ + fₑ"),
 ("Telescope, image at D", "M = (f₀/fₑ)(1 + fₑ/D)"),
 ("Displacement method", "f = (d² − x²)/4d;  size: O = √(I₁I₂)"),
], must=[
 "Sign convention: distances measured from the pole/optical centre, along the "
 "incident light positive. A real object is at −u; a real image at +v for a lens.",
 "f is <b>positive</b> for a converging (convex) lens and a concave mirror, "
 "<b>negative</b> for a diverging (concave) lens and a convex mirror.",
 "A convex mirror and a concave lens always give a virtual, erect, diminished image "
 "&#8212; no exceptions, so those options can be struck out immediately.",
 "Total internal reflection needs denser → rarer <b>and</b> i &gt; C. "
 "Nothing is refracted out; 100% of the energy returns.",
 "Refractive index rises as wavelength falls: n_violet &gt; n_red, so violet bends "
 "most and has the smaller critical angle.",
 "A lens in a medium of index n_m: 1/f = (n_lens/n_m − 1)(1/R₁ − 1/R₂). "
 "If n_lens = n_m the lens disappears; if n_lens &lt; n_m a convex lens diverges.",
 "Cutting a lens perpendicular to the axis doubles f (halves P) for each half; "
 "cutting it along the axis leaves f unchanged.",
 "Power adds for lenses in contact, so work in dioptres when several are combined.",
], traps=[
 "The magnification sign carries the orientation. m &lt; 0 means inverted; asking for "
 "'magnitude' and answering with the sign loses the mark.",
 "In the displacement method the two positions give m₁m₂ = 1, so the object size is "
 "the <i>geometric</i> mean √(I₁I₂), not the arithmetic mean.",
 "For a silvered lens light passes the lens twice &#8212; hence 2/f_lens, not 1/f_lens.",
 "Minimum deviation requires the symmetric passage i = e. A question giving i ≠ e is "
 "not at minimum deviation and δₘ formulae do not apply.",
 "Apparent depth uses the index of the medium the light <i>leaves</i> over the one it "
 "enters; for a swimmer looking up the ratio inverts.",
])

CH['Capacitance'] = dict(formulae=[
 ("Definition", "C = Q/V;  1 F = 1 C V⁻¹"),
 ("Parallel plate", "C = ε₀A/d;  with dielectric C = Kε₀A/d"),
 ("Partly filled with a slab, thickness t", "C = ε₀A / (d − t + t/K)"),
 ("Slabs in series (stacked)", "1/C = (1/ε₀A)(d₁/K₁ + d₂/K₂ + …)"),
 ("Slabs side by side", "C = (ε₀/d)(K₁A₁ + K₂A₂ + …)"),
 ("Spherical capacitor", "C = 4πε₀ ab/(b − a);  isolated sphere C = 4πε₀R"),
 ("Cylindrical capacitor", "C = 2πε₀L / ln(b/a)"),
 ("Series", "1/C = 1/C₁ + 1/C₂ + … ;  Q common"),
 ("Parallel", "C = C₁ + C₂ + … ;  V common"),
 ("Energy stored", "U = ½CV² = ½QV = Q²/2C"),
 ("Energy density", "u = ½ε₀E²  (×K in a dielectric)"),
 ("Force between the plates", "F = Q²/(2ε₀A) = ½ε₀E²A"),
 ("Redistribution of charge", "V_common = (C₁V₁ + C₂V₂)/(C₁ + C₂)"),
 ("Loss on sharing", "ΔU = C₁C₂(V₁ − V₂)² / [2(C₁ + C₂)]"),
 ("Charging a capacitor through R", "q = CV(1 − e^(−t/RC)),  τ = RC"),
 ("Discharging", "q = q₀e^(−t/RC);  I = (q₀/RC)e^(−t/RC)"),
], must=[
 "Battery connected → <b>V is held fixed</b>; battery disconnected → <b>Q is held "
 "fixed</b>. Every dielectric-insertion question turns on which one it is.",
 "With the battery connected, inserting a dielectric raises C, Q and U (the battery "
 "does work). With it disconnected, C rises but E, V and U all fall by K.",
 "Energy supplied by a battery while charging a capacitor is QV; the capacitor keeps "
 "½QV. The other half is dissipated in the resistance, whatever its value.",
 "In a d.c. steady state no current flows through a capacitor branch &#8212; replace it "
 "by an open circuit and it will carry the voltage across whatever it bridges.",
 "The energy lost when two charged capacitors are joined is always positive and "
 "independent of how fast the transfer happens.",
 "A conducting slab of thickness t is the K → ∞ case: C = ε₀A/(d − t), independent of "
 "where the slab sits.",
], traps=[
 "'Charge on the capacitor' means the charge on <i>one</i> plate; the pair carries "
 "+Q and −Q, net zero.",
 "Energy density is ½ε₀E², not ½ε₀E²/K, once you are inside a dielectric &#8212; use "
 "u = ½Kε₀E² = ½DE.",
 "In a series combination the smallest capacitor holds the largest share of the "
 "voltage, which is the opposite of the intuition carried over from resistors.",
 "τ = RC is the time to reach 63% of the final charge, not the full charge.",
])

CH['Rotational Motion'] = dict(formulae=[
 ("Moment of inertia", "I = Σmᵢrᵢ² = ∫r² dm;  I = Mk², k = radius of gyration"),
 ("Parallel axes", "I = I_cm + Md²"),
 ("Perpendicular axes (lamina)", "I_z = I_x + I_y"),
 ("Ring", "about centre ⊥ plane MR²;  about diameter ½MR²"),
 ("Disc", "about centre ⊥ plane ½MR²;  about diameter ¼MR²"),
 ("Solid sphere / shell", "(2/5)MR²  /  (2/3)MR²"),
 ("Rod, length L", "about centre ML²/12;  about one end ML²/3"),
 ("Solid cylinder", "about its axis ½MR²"),
 ("Torque", "τ = r × F = Iα;  τ = dL/dt"),
 ("Angular momentum", "L = Iω = r × p"),
 ("Rotational KE", "K = ½Iω²;  rolling K = ½mv²(1 + k²/R²)"),
 ("Rolling condition", "v = ωR,  a = αR"),
 ("Rolling down an incline", "a = g sinθ / (1 + k²/R²)"),
 ("Minimum friction to roll", "μ ≥ tanθ / (1 + R²/k²)"),
 ("Angular impulse", "∫τ dt = ΔL"),
 ("Work and power", "W = τθ,  P = τω"),
 ("Centre of mass", "R_cm = Σmᵢrᵢ / Σmᵢ"),
], must=[
 "For rolling, k²/R² is ½ (disc/cylinder), 1 (ring/hollow cylinder), 2/5 (solid "
 "sphere), 2/3 (shell). The <b>smaller</b> it is, the faster the body rolls down.",
 "Rolling speed at the bottom of an incline is independent of mass and radius &#8212; "
 "it depends only on the shape through k²/R².",
 "Angular momentum is conserved when the net external torque is zero, even while "
 "kinetic energy is not (a skater pulling in her arms gains KE).",
 "In pure rolling, friction is static and does <b>no work</b>; energy is conserved.",
 "The moment of inertia is least about an axis through the centre of mass &#8212; that "
 "is what the parallel-axis theorem says.",
 "The perpendicular-axis theorem applies only to a plane lamina, with z ⊥ to it.",
], traps=[
 "τ = Iα only about a fixed axis or about the centre of mass. Taking moments about an "
 "accelerating point that is not the c.m. needs an extra term.",
 "In 'rolls without slipping', friction is unknown and generally not μN &#8212; μN is "
 "the <i>maximum</i> available. Solve for f, don't assume it.",
 "The parallel-axis distance d is measured from the centre of mass, not from the "
 "nearest edge or from the previous axis.",
])

CH['Semiconductor Electronics'] = dict(formulae=[
 ("Mass action law", "nₑn_h = nᵢ²"),
 ("Conductivity", "σ = e(nₑμₑ + n_hμ_h)"),
 ("Diode equation", "I = I₀(e^(eV/kT) − 1)"),
 ("Dynamic resistance", "r = ΔV/ΔI"),
 ("Half-wave rectifier", "output ripple frequency = input frequency"),
 ("Full-wave rectifier", "output ripple frequency = 2 × input frequency"),
 ("Transistor currents", "Iₑ = I_b + I_c"),
 ("Current gains", "α = I_c/Iₑ,  β = I_c/I_b,  β = α/(1 − α)"),
 ("Voltage gain (CE)", "A_V = β × (R_out/R_in)"),
 ("Power gain", "A_P = β × A_V = β² R_out/R_in"),
 ("Energy gap and wavelength", "λ_max = hc/E_g ≈ 1240/E_g(eV) nm"),
], must=[
 "Intrinsic: nₑ = n_h = nᵢ. n-type (pentavalent: P, As, Sb, Bi) has nₑ ≫ n_h; "
 "p-type (trivalent: B, Al, Ga, In) has n_h ≫ nₑ. Both are electrically neutral.",
 "Forward bias: p to +, depletion width and barrier fall, current is large and due to "
 "majority carriers. Reverse bias: width and barrier rise, a tiny minority-carrier "
 "saturation current flows.",
 "A Zener works in <b>reverse breakdown</b> and is used as a voltage regulator; it is "
 "heavily doped so the junction is thin and the field large.",
 "Logic: NAND and NOR are the universal gates. A + A′ = 1, A·A′ = 0, "
 "(A + B)′ = A′B′ and (AB)′ = A′ + B′ (De Morgan).",
 "For amplification a transistor is biased with the emitter junction <b>forward</b> "
 "and the collector junction <b>reverse</b>. The CE amplifier inverts the phase by π.",
 "Conductivity of a semiconductor rises with temperature (more carriers); that of a "
 "metal falls (more scattering).",
], traps=[
 "β is defined at constant V_CE and is I_c/I_b, not I_c/Iₑ &#8212; the latter is α, "
 "which is always slightly less than 1.",
 "A full-wave rectifier doubles the ripple frequency; half the questions on rectifiers "
 "turn on exactly this.",
 "A photodiode is operated in <b>reverse</b> bias, because the fractional change in the "
 "minority-carrier current is what makes it sensitive.",
])

CH['Thermodynamics'] = dict(formulae=[
 ("First law", "ΔQ = ΔU + ΔW;  ΔW = ∫p dV"),
 ("Internal energy of an ideal gas", "U = nC_V T,  ΔU = nC_V ΔT  (any process)"),
 ("Molar heat capacities", "C_p − C_V = R;  γ = C_p/C_V"),
 ("Isothermal work", "W = nRT ln(V₂/V₁) = 2.303 nRT log(V₂/V₁)"),
 ("Adiabatic relation", "pV^γ = const;  TV^(γ−1) = const;  p^(1−γ)T^γ = const"),
 ("Adiabatic work", "W = (p₁V₁ − p₂V₂)/(γ − 1) = nR(T₁ − T₂)/(γ − 1)"),
 ("Isobaric / isochoric", "W = pΔV = nRΔT  /  W = 0, ΔQ = ΔU"),
 ("Polytropic pV^n", "C = C_V + R/(1 − n)"),
 ("Carnot efficiency", "η = 1 − T₂/T₁  (kelvin)"),
 ("Refrigerator", "β = Q₂/W = T₂/(T₁ − T₂);  β = (1 − η)/η"),
 ("Heat pump", "COP = Q₁/W = T₁/(T₁ − T₂) = β + 1"),
 ("Efficiency of any engine", "η = W/Q₁ = 1 − Q₂/Q₁"),
 ("Entropy", "ΔS = ∫dQ_rev/T;  isothermal ΔS = Q/T"),
], must=[
 "Sign convention: heat <b>into</b> the system is +, work <b>done by</b> the system is +.",
 "ΔU depends only on the temperature change, so for any closed cycle ΔU = 0 and "
 "Q = W. On a p&#8211;V diagram, W is the area enclosed &#8212; positive clockwise.",
 "γ = 5/3 monatomic, 7/5 diatomic (rigid), 4/3 polyatomic / diatomic with vibration.",
 "An adiabatic curve is <b>steeper</b> than an isotherm through the same point, by the "
 "factor γ.",
 "In free expansion (into vacuum) W = 0 and Q = 0, so ΔU = 0 and the temperature of an "
 "ideal gas is unchanged &#8212; but it is irreversible and ΔS &gt; 0.",
 "No engine between two temperatures can beat the Carnot efficiency, and η = 1 would "
 "need a sink at 0 K.",
], traps=[
 "Carnot efficiency uses <b>absolute</b> temperature. Converting °C to K is the single "
 "most common lost mark in this chapter.",
 "During melting or boiling the temperature is constant but ΔU ≠ 0 &#8212; latent heat "
 "goes into potential energy, and a little work is done against the atmosphere.",
 "C_V for the <i>mixture</i> of two gases is (n₁C_V1 + n₂C_V2)/(n₁ + n₂); γ of the "
 "mixture is not the average of the two γ values.",
])

CH['Dual Nature of Matter and Radiation'] = dict(formulae=[
 ("Photon energy and momentum", "E = hν = hc/λ;  p = h/λ = E/c"),
 ("Convenient value", "hc = 1240 eV·nm"),
 ("Einstein's equation", "hν = φ₀ + K_max;  K_max = hν − hν₀"),
 ("Stopping potential", "eV₀ = K_max = h(ν − ν₀)"),
 ("Threshold", "φ₀ = hν₀ = hc/λ₀"),
 ("de Broglie wavelength", "λ = h/p = h/mv = h/√(2mK)"),
 ("For a charged particle accelerated through V", "λ = h/√(2qmV)"),
 ("Electron, numerically", "λ = 12.27/√V(volts)  Å"),
 ("Photon flux", "n = P/(hν) photons per second"),
 ("Radiation pressure", "P = I/c (absorbed),  2I/c (reflected)"),
], must=[
 "The photoelectric effect is <b>instantaneous</b>; there is no time lag, which is what "
 "the wave picture could not explain.",
 "Increasing the <i>intensity</i> raises the photocurrent (more photons) but leaves "
 "K_max and V₀ unchanged. Increasing the <i>frequency</i> raises K_max and V₀ but not "
 "the saturation current.",
 "A V₀ against ν graph is a straight line of slope h/e and intercept −φ₀/e; the slope "
 "is the same for every metal.",
 "de Broglie's λ applies to everything, but is measurable only for light particles "
 "&#8212; for a cricket ball it is ~10⁻³⁴ m.",
 "For the same kinetic energy, the heavier particle has the shorter wavelength: "
 "λ_electron &gt; λ_proton &gt; λ_α.",
], traps=[
 "The work function is usually given in eV and the wavelength in nm or Å. Use "
 "E(eV) = 1240/λ(nm) and stop converting to joules.",
 "λ = h/√(2mK) needs K in joules if h is in J·s. With K in eV, use the 12.27/√V form.",
 "A photon has momentum h/λ but <b>zero rest mass</b>; 'mass of a photon' means hν/c².",
])

CH['Electrostatics'] = dict(formulae=[
 ("Coulomb's law", "F = (1/4πε₀) q₁q₂/r²;  1/4πε₀ = 9×10⁹ N m² C⁻²"),
 ("In a medium", "F_medium = F_vacuum / K"),
 ("Electric field", "E = F/q₀;  point charge E = kq/r²"),
 ("Field of a dipole", "axial E = 2kp/r³;  equatorial E = kp/r³"),
 ("Dipole in a field", "τ = p × E;  U = −p·E;  W = pE(cosθ₁ − cosθ₂)"),
 ("Gauss's law", "∮E·dA = q_enclosed/ε₀"),
 ("Infinite line charge", "E = λ/(2πε₀r)"),
 ("Infinite sheet", "E = σ/(2ε₀);  conductor surface E = σ/ε₀"),
 ("Charged shell", "E = kq/r² outside, 0 inside;  V = kq/R inside"),
 ("Solid non-conducting sphere", "E_inside = kqr/R³"),
 ("Potential", "V = kq/r;  E = −dV/dr"),
 ("Potential energy of a pair", "U = kq₁q₂/r"),
 ("Work done", "W = q(V_A − V_B)"),
], must=[
 "Field lines start on + and end on −, never cross, and are perpendicular to a "
 "conductor's surface. Their density gives the field strength.",
 "Inside a conductor in equilibrium E = 0 and the whole body is an equipotential; all "
 "excess charge sits on the surface.",
 "Gauss's law is always true, but only <i>useful</i> where symmetry makes E constant "
 "over the surface &#8212; spherical, cylindrical or planar.",
 "The flux through a closed surface depends only on the charge <b>enclosed</b>. "
 "Charges outside contribute zero net flux, though they do change E at each point.",
 "The axial field of a dipole is twice the equatorial field at the same distance, and "
 "the two point in opposite senses relative to p.",
 "Electrostatic force is conservative, so the work done round any closed path is zero "
 "and W between two points is path-independent.",
], traps=[
 "E can be zero where V is not (inside a charged shell) and V can be zero where E is "
 "not (the equatorial plane of a dipole). They are independent questions.",
 "The 1/r³ dipole formulae are the <i>short</i>-dipole limit, valid for r ≫ a.",
 "Superposition is vectorial for E and scalar for V &#8212; adding fields as numbers "
 "is the classic error in three-charge problems.",
])

CH['Current Electricity'] = dict(formulae=[
 ("Current and drift", "I = nAev_d;  v_d = eEτ/m = eVτ/mL"),
 ("Ohm's law, resistance", "V = IR;  R = ρL/A"),
 ("Resistivity", "ρ = m/(ne²τ);  σ = 1/ρ"),
 ("Temperature dependence", "R_t = R₀(1 + αΔT)"),
 ("Series / parallel", "R = ΣRᵢ;  1/R = Σ1/Rᵢ"),
 ("emf and terminal voltage", "V = ε − Ir (discharging),  ε + Ir (charging)"),
 ("Cells in series / parallel", "ε_eq = Σε, r_eq = Σr;  parallel ε/r summed over 1/r"),
 ("Maximum power transfer", "P_max when R = r,  P = ε²/4r"),
 ("Joule heating", "H = I²Rt = V²t/R = VIt"),
 ("Kirchhoff", "Σ I = 0 at a junction;  Σ IR = Σ ε round a loop"),
 ("Wheatstone bridge, balanced", "P/Q = R/S  (no current through the galvanometer)"),
 ("Metre bridge", "R/S = l/(100 − l)"),
 ("Potentiometer, potential gradient", "k = V/L;  ε = kl"),
 ("Comparing two emfs", "ε₁/ε₂ = l₁/l₂"),
 ("Internal resistance by potentiometer", "r = R(l₁ − l₂)/l₂"),
 ("Ammeter shunt / voltmeter series", "S = I_gG/(I − I_g);  R = V/I_g − G"),
], must=[
 "Drift velocity is of order 10⁻⁴ m s⁻¹, yet a lamp lights instantly &#8212; the field "
 "is established through the wire at nearly the speed of light.",
 "Resistance depends on geometry and temperature; resistivity depends only on the "
 "material and temperature. Stretching a wire keeps the volume, so R ∝ L².",
 "A potentiometer draws <b>no current</b> from the cell at balance, so it measures the "
 "true emf &#8212; which a voltmeter cannot.",
 "A balanced Wheatstone bridge is unaffected by the galvanometer's resistance or by "
 "the cell's; that is what makes it a null method.",
 "An ideal ammeter has zero resistance and goes in series; an ideal voltmeter has "
 "infinite resistance and goes in parallel.",
 "For resistors in parallel, the equivalent is smaller than the smallest of them.",
], traps=[
 "A metre bridge question quoting the balance point from the <i>other</i> end needs "
 "l → 100 − l. Check which end the jockey distance is measured from.",
 "Terminal voltage equals the emf only when no current flows. 'Voltage of the cell' in "
 "a working circuit is ε − Ir.",
 "Maximum <i>power</i> in the external resistor is at R = r, but maximum <i>efficiency</i> "
 "is at R → ∞. The two questions have different answers.",
])

CH['Wave Optics'] = dict(formulae=[
 ("Path difference and phase", "Δφ = (2π/λ)Δx"),
 ("Constructive / destructive", "Δx = nλ  /  Δx = (2n − 1)λ/2"),
 ("Resultant intensity", "I = I₁ + I₂ + 2√(I₁I₂)cosφ"),
 ("Fringe positions (YDSE)", "y_n = nλD/d (bright),  (2n − 1)λD/2d (dark)"),
 ("Fringe width", "β = λD/d"),
 ("I_max / I_min", "(√I₁ + √I₂)² / (√I₁ − √I₂)² = (a₁ + a₂)²/(a₁ − a₂)²"),
 ("Slab of thickness t in one path", "shift = (n − 1)tD/d"),
 ("Immersed in a liquid", "β′ = β/n"),
 ("Single slit, minima", "a sinθ = nλ"),
 ("Central maximum width", "2λD/a  (twice the others)"),
 ("Resolving power, telescope", "θ_min = 1.22λ/D"),
 ("Resolving power, microscope", "d_min = λ/(2n sinθ)"),
 ("Malus's law", "I = I₀cos²θ"),
 ("Brewster's law", "tan i_p = n;  reflected and refracted rays are ⊥"),
], must=[
 "Interference needs two <b>coherent</b> sources &#8212; a constant phase difference. "
 "Two independent bulbs never interfere.",
 "Interference fringes are of equal width and equal intensity; diffraction fringes are "
 "not, and the central one is twice as wide and far brighter.",
 "Unpolarised light through one polaroid drops to <b>half</b> the intensity, whatever "
 "the orientation; Malus's law applies from the second polaroid onwards.",
 "White light in YDSE gives a white central fringe with coloured fringes either side, "
 "violet nearest the centre because β ∝ λ.",
 "Polarisation is possible only for transverse waves, which is why sound cannot be "
 "polarised.",
 "Huygens: every point on a wavefront is a source of secondary wavelets; the new "
 "wavefront is their common tangent.",
], traps=[
 "Inserting a slab shifts the whole pattern but leaves the fringe <i>width</i> "
 "unchanged. Immersing the apparatus changes the width.",
 "In the single-slit formula a sinθ = nλ gives the <b>minima</b>, the opposite of the "
 "double-slit condition &#8212; the commonest slip in the chapter.",
 "At the polarising angle the reflected light is completely polarised but the "
 "<i>refracted</i> light is only partially polarised.",
])

CH['Oscillations'] = dict(formulae=[
 ("SHM", "x = A sin(ωt + φ);  a = −ω²x"),
 ("Velocity", "v = ω√(A² − x²);  v_max = ωA,  a_max = ω²A"),
 ("Time period", "T = 2π/ω = 2π√(inertia/stiffness)"),
 ("Spring", "T = 2π√(m/k);  series 1/k = Σ1/kᵢ,  parallel k = Σkᵢ"),
 ("Simple pendulum", "T = 2π√(L/g)"),
 ("Physical pendulum", "T = 2π√(I/mgd)"),
 ("Torsional", "T = 2π√(I/C)"),
 ("Energy", "U = ½kx²,  K = ½k(A² − x²),  E = ½kA² = ½mω²A²"),
 ("Damped SHM", "x = A e^(−bt/2m) sin(ω′t + φ);  ω′ = √(ω₀² − b²/4m²)"),
 ("Forced, at resonance", "ω_drive = ω₀, amplitude limited only by damping"),
], must=[
 "SHM requires a restoring force proportional to displacement and directed towards the "
 "mean position: F = −kx. Test any proposed motion against a = −ω²x.",
 "KE is maximum at the mean position and zero at the extremes; PE is the reverse. "
 "Both vary with period T/2, at twice the frequency of the displacement.",
 "A pendulum's period is independent of the bob's mass, and only holds for small "
 "amplitudes (sinθ ≈ θ).",
 "In a lift accelerating up, g → g + a; falling freely, g → 0 and the pendulum stops.",
 "Springs in parallel are <i>stiffer</i> (k adds) so the period falls; in series the "
 "combination is softer.",
], traps=[
 "Cutting a spring of constant k into n equal parts gives each part constant nk, not "
 "k/n &#8212; stiffness goes up when length goes down.",
 "'Time to go from mean to half amplitude' is not T/4 divided by anything simple; use "
 "x = A sin ωt and solve.",
 "The total energy of SHM is constant &#8212; a question asking where energy is "
 "'maximum' means kinetic or potential, and you must read which.",
])

CH['Units, Dimensions, Errors and Experimental Skills'] = dict(formulae=[
 ("Sum or difference", "Δz = Δa + Δb  (absolute errors add)"),
 ("Product or quotient", "Δz/z = Δa/a + Δb/b"),
 ("Power z = aᵖbᵍ/cʳ", "Δz/z = p(Δa/a) + q(Δb/b) + r(Δc/c)"),
 ("Percentage error", "(Δa/a) × 100"),
 ("Vernier least count", "1 MSD − 1 VSD = MSD/n"),
 ("Screw gauge least count", "pitch / number of circular divisions"),
 ("Reading", "total = main scale + (LC × coinciding division) ± zero error"),
 ("Dimensional formulae", "[F] = MLT⁻², [E] = ML²T⁻², [P] = ML⁻¹T⁻², [q] = AT"),
 ("More", "[ε₀] = M⁻¹L⁻³T⁴A², [μ₀] = MLT⁻²A⁻², [h] = ML²T⁻¹, [R] = ML²T⁻³A⁻²"),
], must=[
 "A quantity raised to a power carries that power into the error, so the "
 "<b>highest-power</b> quantity dominates the accuracy &#8212; measure it best.",
 "Only dimensionally identical quantities can be added. An argument of sin, log or "
 "exp must be dimensionless.",
 "Dimensional analysis cannot find dimensionless constants, cannot handle sums of "
 "terms, and cannot distinguish work from torque (both ML²T⁻²).",
 "Significant figures: in multiplication and division the answer carries the fewest "
 "significant figures of the inputs; in addition, the fewest decimal places.",
 "Zero error is <b>subtracted</b> from the observed reading, with its own sign.",
], traps=[
 "Errors always <i>add</i>, whatever the sign in the formula. Δ(a − b) = Δa + Δb, "
 "which is why differences of nearly-equal numbers are so inaccurate.",
 "A relative-error formula gives a fraction. Multiplying by 100 once, not twice, is "
 "what the 'percentage' asks for.",
 "Least count is the smallest measurable interval, not the smallest main-scale division.",
])

CH['Laws of Motion'] = dict(formulae=[
 ("Newton's second law", "F = dp/dt = ma  (constant mass)"),
 ("Impulse", "J = ∫F dt = Δp"),
 ("Friction", "f_s ≤ μ_sN;  f_k = μ_kN,  μ_k &lt; μ_s"),
 ("Angle of repose", "tanθ = μ_s"),
 ("Block on an incline", "a = g(sinθ − μcosθ)  when sliding down"),
 ("Two blocks over a pulley", "a = (m₁ − m₂)g/(m₁ + m₂);  T = 2m₁m₂g/(m₁ + m₂)"),
 ("Circular motion", "F = mv²/r = mω²r"),
 ("Banking, no friction", "tanθ = v²/rg"),
 ("Banking with friction", "v_max = √(rg(μ + tanθ)/(1 − μtanθ))"),
 ("Conical pendulum", "T cosθ = mg,  T sinθ = mω²r"),
 ("Vertical circle, lowest / highest", "v_min top = √(gr);  v_min bottom = √(5gr)"),
], must=[
 "Draw the free body diagram and mark <i>only</i> real forces &#8212; weight, normal, "
 "tension, friction, applied. Centripetal force is not an extra force; it is the name "
 "for the resultant pointing to the centre.",
 "Static friction is self-adjusting and equals the applied force until it reaches μ_sN.",
 "Tension is the same throughout a light inextensible string over a frictionless "
 "pulley; a massive pulley breaks that.",
 "In a lift accelerating upward the apparent weight is m(g + a); in free fall it is zero.",
 "Newton's third law pair acts on <b>different bodies</b>, so the two never cancel.",
], traps=[
 "The normal reaction is not always mg. On an incline it is mg cosθ, in a lift "
 "m(g ± a), and with an applied force at an angle it changes again.",
 "Friction on the driving wheel of an accelerating car acts <i>forwards</i>.",
 "At the top of a vertical circle gravity supplies part of the centripetal force, so "
 "the minimum speed is √(gr), where the tension is zero &#8212; not where v = 0.",
])

CH['Mechanical Properties of Fluids'] = dict(formulae=[
 ("Pressure with depth", "p = p₀ + hρg"),
 ("Pascal / hydraulic press", "F₁/A₁ = F₂/A₂"),
 ("Archimedes", "upthrust = V_submerged ρ_liquid g"),
 ("Floating", "V_sub/V = ρ_body/ρ_liquid"),
 ("Equation of continuity", "A₁v₁ = A₂v₂"),
 ("Bernoulli", "p + ½ρv² + ρgh = constant"),
 ("Venturi / speed of efflux", "v = √(2gh)  (Torricelli)"),
 ("Viscous force", "F = −ηA dv/dx"),
 ("Stokes' law", "F = 6πηrv"),
 ("Terminal velocity", "v_t = 2r²(ρ − σ)g / 9η"),
 ("Reynolds number", "Re = ρvD/η;  &lt;1000 laminar, &gt;2000 turbulent"),
 ("Poiseuille", "Q = πpr⁴/8ηL"),
 ("Surface energy", "W = S × ΔA"),
 ("Excess pressure", "drop 2S/R;  bubble in air 4S/R;  cavity 2S/R"),
 ("Capillary rise", "h = 2S cosθ/(rρg)"),
], must=[
 "Pressure at a point depends only on depth, not on the shape or volume of the vessel "
 "&#8212; the hydrostatic paradox.",
 "Bernoulli assumes steady, incompressible, non-viscous, streamline flow. Where the "
 "tube narrows the speed rises and the pressure falls.",
 "Terminal velocity ∝ r², so the larger drop falls faster; if ρ &lt; σ the body rises.",
 "A soap bubble has two surfaces, hence 4S/R; a liquid drop or an air cavity has one.",
 "Surface tension falls as temperature rises and vanishes at the critical temperature.",
 "θ &lt; 90° gives a concave meniscus and a rise (water in glass); θ &gt; 90° gives a "
 "convex meniscus and a depression (mercury).",
], traps=[
 "When two drops of radius r coalesce into one, the radius goes as R = 2^(1/3)r and "
 "energy is <i>released</i>, because the area falls.",
 "Upthrust uses the volume <b>submerged</b> and the density of the <b>liquid</b>. "
 "Mixing the two densities is the standard error.",
 "In a capillary of insufficient length the liquid does not overflow &#8212; the radius "
 "of curvature adjusts so that h r stays constant.",
])

CH['Gravitation'] = dict(formulae=[
 ("Newton's law", "F = Gm₁m₂/r²;  G = 6.67×10⁻¹¹ N m² kg⁻²"),
 ("g at the surface", "g = GM/R²"),
 ("At height h", "g_h = g(1 − 2h/R) for h ≪ R;  g R²/(R + h)²"),
 ("At depth d", "g_d = g(1 − d/R)"),
 ("Due to rotation", "g′ = g − ω²R cos²λ"),
 ("Gravitational potential", "V = −GM/r;  U = −GMm/r"),
 ("Orbital velocity", "v₀ = √(GM/r) = R√(g/(R + h))"),
 ("Escape velocity", "v_e = √(2GM/R) = √(2gR) = 11.2 km s⁻¹ for Earth"),
 ("Relation", "v_e = √2 · v₀"),
 ("Time period", "T = 2π√(r³/GM)   (Kepler's third law, T² ∝ r³)"),
 ("Energy of a satellite", "K = GMm/2r,  U = −GMm/r,  E = −GMm/2r"),
 ("Binding energy", "|E| = GMm/2r"),
 ("Geostationary orbit", "T = 24 h, h ≈ 36 000 km, equatorial, west to east"),
], must=[
 "Kepler: (1) elliptical orbits with the Sun at a focus, (2) equal areas in equal "
 "times &#8212; which is angular momentum conservation, (3) T² ∝ a³.",
 "g is maximum at the poles and least at the equator, from both the rotation and the "
 "oblateness.",
 "Escape velocity is independent of the mass and of the direction of projection; "
 "it depends only on the planet.",
 "Total energy of a bound satellite is negative and equals −K; that is why speeding a "
 "satellite up moves it to a <i>larger, slower</i> orbit.",
 "Inside a uniform shell the field is zero everywhere but the potential is not &#8212; "
 "it is constant at −GM/R.",
], traps=[
 "g falls linearly with depth but as 1/r² with height &#8212; the two are not "
 "symmetric, and at the centre g = 0.",
 "Orbital speed decreases with radius while the period increases; a 'faster' satellite "
 "is the lower one.",
 "Weightlessness in orbit is free fall, not the absence of gravity; g there is still "
 "about 89% of its surface value.",
])

CH['Nuclei'] = dict(formulae=[
 ("Nuclear radius", "R = R₀A^(1/3),  R₀ = 1.2 fm"),
 ("Density", "ρ ≈ 2.3×10¹⁷ kg m⁻³, independent of A"),
 ("Mass defect", "Δm = [Zm_p + (A − Z)m_n] − M_nucleus"),
 ("Binding energy", "B = Δm c²;  1 u = 931.5 MeV/c²"),
 ("Binding energy per nucleon", "B/A, maximum ≈ 8.8 MeV at A ≈ 56 (Fe)"),
 ("Radioactive decay", "N = N₀e^(−λt);  A = λN"),
 ("Half-life and mean life", "T½ = ln2/λ = 0.693/λ;  τ = 1/λ = T½/0.693"),
 ("After n half-lives", "N = N₀/2ⁿ,  n = t/T½"),
 ("Activity units", "1 Bq = 1 decay s⁻¹;  1 Ci = 3.7×10¹⁰ Bq"),
 ("Alpha decay", "ᴬ_ZX → ᴬ⁻⁴_(Z−2)Y + ⁴₂He"),
 ("Beta-minus / beta-plus", "Z → Z + 1 (+ antineutrino) / Z → Z − 1 (+ neutrino)"),
 ("Q-value", "Q = (m_reactants − m_products)c²"),
], must=[
 "The B/A curve peaks near iron, so <b>fusion</b> of light nuclei and <b>fission</b> of "
 "heavy ones both release energy.",
 "Nuclear density is the same for every nucleus, because R ∝ A^(1/3) makes the volume "
 "proportional to A.",
 "The nuclear force is short range (~ a few fm), charge independent, and saturates &#8212; "
 "which is why B/A is roughly constant above A ≈ 30.",
 "Gamma emission changes neither Z nor A; it follows α or β emission from an excited "
 "daughter.",
 "Activity, not the number of nuclei, is what a counter reads, and both fall with the "
 "same half-life.",
], traps=[
 "Binding energy is the energy <i>released</i> in forming the nucleus, so a more stable "
 "nucleus has a <b>larger</b> B/A and a more negative total energy.",
 "In β⁻ decay a neutron becomes a proton inside the nucleus; the electron is not an "
 "orbital one, and A is unchanged.",
 "Half-life is a property of the nuclide and cannot be changed by temperature, "
 "pressure or chemical state.",
])

CH['Electromagnetic Induction'] = dict(formulae=[
 ("Magnetic flux", "Φ = ∫B·dA = BA cosθ"),
 ("Faraday's law", "ε = −dΦ/dt;  for N turns ε = −N dΦ/dt"),
 ("Motional emf", "ε = Bvl;  F = BIl,  P = B²l²v²/R"),
 ("Rotating rod", "ε = ½Bωl²"),
 ("Rotating coil", "ε = NBAω sin ωt,  ε₀ = NBAω"),
 ("Self inductance", "Φ = LI;  ε = −L dI/dt"),
 ("Solenoid", "L = μ₀n²Al = μ₀N²A/l"),
 ("Mutual inductance", "ε₂ = −M dI₁/dt;  M = k√(L₁L₂)"),
 ("Energy stored", "U = ½LI²;  density u = B²/2μ₀"),
 ("Growth in an LR circuit", "I = I₀(1 − e^(−Rt/L)),  τ = L/R"),
 ("Decay", "I = I₀e^(−Rt/L)"),
 ("Induced charge", "q = ΔΦ/R  (independent of how fast)"),
], must=[
 "Lenz's law is energy conservation: the induced current opposes the <i>change</i> "
 "that made it. That is the minus sign in Faraday's law.",
 "An emf appears whenever the flux changes &#8212; by B, by area, or by orientation. "
 "A coil rotating in a uniform field is the third case.",
 "The charge that flows depends only on the total flux change and the resistance, not "
 "on the time taken. Speed affects the current, not the charge.",
 "Eddy currents are used in induction furnaces, electromagnetic braking and speedometers; "
 "laminating the core suppresses them.",
 "Self inductance depends only on geometry and the core &#8212; not on the current.",
], traps=[
 "ε = −L dI/dt is the <i>back</i> emf. At the instant of switching on, I = 0 but "
 "dI/dt is maximum; at the steady state the reverse.",
 "A coil moving entirely <i>inside</i> a uniform field has no flux change and so no "
 "emf, however fast it moves.",
 "τ = L/R has units of seconds; mixing henries and milli-henries here is a routine "
 "arithmetic loss.",
])

CH['Moving Charges and Magnetism'] = dict(formulae=[
 ("Lorentz force", "F = q(E + v × B);  |F| = qvB sinθ"),
 ("Radius and period in a field", "r = mv/qB = √(2mK)/qB;  T = 2πm/qB"),
 ("Cyclotron frequency", "ν = qB/2πm;  K_max = q²B²R²/2m"),
 ("Force on a conductor", "F = I(L × B) = BIL sinθ"),
 ("Between two parallel wires", "F/l = μ₀I₁I₂/2πd  (attract if parallel)"),
 ("Biot&#8211;Savart", "dB = (μ₀/4π) I dl sinθ / r²"),
 ("Straight infinite wire", "B = μ₀I/2πr"),
 ("Finite wire", "B = (μ₀I/4πr)(sinθ₁ + sinθ₂)"),
 ("Circular loop, centre", "B = μ₀I/2R;  arc: μ₀Iθ/4πR"),
 ("On the axis of a loop", "B = μ₀IR²/2(R² + x²)^(3/2)"),
 ("Solenoid / toroid", "B = μ₀nI  /  B = μ₀NI/2πr"),
 ("Ampère's law", "∮B·dl = μ₀I_enclosed"),
 ("Magnetic moment", "m = NIA;  τ = m × B;  U = −m·B"),
 ("Moving coil galvanometer", "θ ∝ I;  NIAB = kθ"),
], must=[
 "A magnetic force never does work &#8212; it is always perpendicular to v, so speed "
 "and kinetic energy are unchanged.",
 "With v ⊥ B the path is a circle; with a component along B it is a helix; with v ∥ B "
 "there is no force at all.",
 "The radius r = mv/qB grows with momentum, so in a cloud chamber the faster particle "
 "curves less.",
 "A cyclotron's frequency is independent of speed and radius, which is why it works "
 "&#8212; until relativistic mass growth breaks it. It cannot accelerate neutrons or "
 "electrons usefully.",
 "Parallel currents attract, antiparallel repel &#8212; the opposite of charges.",
 "Ampère's law is the magnetic analogue of Gauss's law and is useful only for "
 "symmetric configurations.",
], traps=[
 "Inside a long solenoid B = μ₀nI where n is turns per <b>metre</b>, not the total "
 "number of turns.",
 "The field at the centre of a loop is μ₀I/2R, but on its axis at distance x it is the "
 "3/2-power formula &#8212; not μ₀I/2(R + x).",
 "A velocity selector passes v = E/B undeflected; the fields must be mutually "
 "perpendicular and both perpendicular to v.",
])

CH['Kinematics'] = dict(formulae=[
 ("Equations for uniform a", "v = u + at;  s = ut + ½at²;  v² = u² + 2as"),
 ("Distance in the nth second", "sₙ = u + (a/2)(2n − 1)"),
 ("Average velocity", "(u + v)/2 for uniform a;  total displacement / total time always"),
 ("Relative velocity", "v_AB = v_A − v_B"),
 ("Projectile, time of flight", "T = 2u sinθ/g"),
 ("Maximum height", "H = u²sin²θ/2g"),
 ("Range", "R = u²sin2θ/g;  maximum at θ = 45°, R_max = u²/g"),
 ("Relation", "R = 4H cotθ;  tanθ = 4H/R"),
 ("Trajectory", "y = x tanθ − gx²/(2u²cos²θ)"),
 ("River crossing, shortest path", "sinθ = v_river/v_boat, upstream"),
 ("Shortest time", "straight across, t = d/v_boat"),
], must=[
 "Distance ≥ |displacement|, and average speed ≥ |average velocity|. They are equal "
 "only for motion in a straight line without reversal.",
 "The area under a v&#8211;t graph is displacement; its slope is acceleration. The area "
 "under an a&#8211;t graph is the change in velocity.",
 "In projectile motion the horizontal and vertical motions are independent; a_x = 0 "
 "and a_y = −g throughout, including at the top.",
 "Two angles θ and (90° − θ) give the same range, with different times of flight.",
 "At the highest point the speed is u cosθ, not zero &#8212; only the vertical "
 "component vanishes.",
], traps=[
 "v² = u² + 2as is scalar in a straight line only. For motion that reverses, split it "
 "into segments or you will get the distance wrong.",
 "'Retardation of 2 m s⁻²' means a = −2 m s⁻², and the body <i>stops</i> at t = u/a "
 "&#8212; using the equations beyond that point gives nonsense.",
 "For the shortest <i>path</i> across a river the boat must head upstream; for the "
 "shortest <i>time</i> it heads straight across. The two are different answers.",
])

CH['Atoms'] = dict(formulae=[
 ("Bohr quantisation", "mvr = nh/2π"),
 ("Radius", "rₙ = 0.529 n²/Z Å"),
 ("Energy", "Eₙ = −13.6 Z²/n² eV"),
 ("Velocity", "vₙ = 2.18×10⁶ Z/n m s⁻¹ = c/137 · Z/n"),
 ("Transition", "ΔE = 13.6Z²(1/n₁² − 1/n₂²) eV"),
 ("Rydberg", "1/λ = RZ²(1/n₁² − 1/n₂²),  R = 1.097×10⁷ m⁻¹"),
 ("Series", "Lyman n₁=1 (UV), Balmer 2 (visible), Paschen 3, Brackett 4, Pfund 5"),
 ("Number of spectral lines", "n(n − 1)/2 from level n"),
 ("Rutherford, distance of closest approach", "r₀ = 2kZe²/K"),
 ("Impact parameter", "b = (kZe²/K)cot(θ/2)"),
], must=[
 "Bohr's model works only for hydrogen-like (one-electron) species: H, He⁺, Li²⁺, Be³⁺.",
 "Total energy E = −K = U/2. Binding energy of the ground state of hydrogen is 13.6 eV.",
 "As n rises, radius and total energy rise, while velocity, frequency and the "
 "magnitude of the energy fall.",
 "Rutherford's scattering showed the nucleus is tiny, massive and positive; most "
 "α-particles passed straight through.",
 "The Balmer series is the visible one; Lyman lies in the ultraviolet and Paschen "
 "onwards in the infrared.",
], traps=[
 "Eₙ ∝ Z²/n² but rₙ ∝ n²/Z &#8212; the Z goes the other way in the two formulae.",
 "'Excitation energy' is measured from the ground state; 'ionisation energy' is to "
 "n = ∞. Asking for one and answering the other is common.",
 "The number of lines emitted by a <i>sample</i> of many atoms excited to n is "
 "n(n − 1)/2; a single atom gives at most n − 1 on one cascade.",
])

CH['Mechanical Properties of Solids'] = dict(formulae=[
 ("Stress and strain", "σ = F/A;  ε = Δl/l"),
 ("Young's modulus", "Y = σ/ε = FL/AΔl"),
 ("Bulk modulus / compressibility", "B = −p/(ΔV/V);  k = 1/B"),
 ("Rigidity modulus", "η = shearing stress / shearing strain"),
 ("Poisson's ratio", "ν = −(Δr/r)/(Δl/l), between −1 and 0.5"),
 ("Elastic PE", "U = ½ × stress × strain × volume = ½ F Δl"),
 ("Energy density", "u = ½ σ ε = σ²/2Y"),
 ("Thermal stress", "σ = YαΔT  (rod held rigidly)"),
 ("Wire under its own weight", "Δl = ρgL²/2Y"),
], must=[
 "Y depends only on the material; the extension depends on the geometry as well. A "
 "thicker or shorter wire of the same material stretches less.",
 "Steel has a larger Y than rubber, so steel is <b>more</b> elastic in the physics "
 "sense, whatever everyday language suggests.",
 "Within the proportional limit Hooke's law holds. Beyond the elastic limit the body "
 "does not return to its original shape; beyond the yield point it flows.",
 "Only solids have all three moduli; liquids and gases have only a bulk modulus.",
], traps=[
 "In Y = FL/AΔl, A is the cross-sectional area, so doubling the <i>diameter</i> "
 "quarters the extension.",
 "Elastic energy is ½FΔl, not FΔl &#8212; the force builds from zero.",
 "Thermal stress is independent of the length and the area of the rod.",
])

CH['Electromagnetic Waves'] = dict(formulae=[
 ("Speed", "c = 1/√(μ₀ε₀) = 3×10⁸ m s⁻¹;  v = 1/√(με) in a medium"),
 ("Field amplitudes", "E₀/B₀ = c;  E = cB"),
 ("Intensity", "I = ½ε₀E₀²c = E₀B₀/2μ₀"),
 ("Energy density", "u = ½ε₀E² + B²/2μ₀, equally shared"),
 ("Radiation pressure", "p = I/c absorbed,  2I/c reflected"),
 ("Displacement current", "I_d = ε₀ dΦ_E/dt"),
 ("Ampère&#8211;Maxwell", "∮B·dl = μ₀(I_c + ε₀ dΦ_E/dt)"),
 ("Momentum carried", "p = U/c"),
], must=[
 "E, B and the direction of propagation form a right-handed set: Ê × B̂ = ĉ. E and B "
 "oscillate <b>in phase</b>.",
 "Spectrum in order of increasing frequency: radio, microwave, infrared, visible, "
 "ultraviolet, X-ray, gamma. Visible runs about 400&#8211;700 nm.",
 "Displacement current is what makes Ampère's law consistent inside a charging "
 "capacitor, where no conduction current flows.",
 "EM waves are transverse, need no medium, are uncharged and undeflected by electric "
 "or magnetic fields.",
 "Frequency is fixed by the source; wavelength and speed change with the medium.",
], traps=[
 "The energy is shared <i>equally</i> between the electric and magnetic fields, so "
 "asking for 'the magnetic energy density' gives half the total, not B²/μ₀.",
 "Radiation pressure doubles on reflection because the momentum change doubles.",
 "In a medium v = c/n, and it is the wavelength that shrinks &#8212; not the frequency.",
])

CH['Work, Energy and Power'] = dict(formulae=[
 ("Work", "W = F·d = Fd cosθ;  W = ∫F dx"),
 ("Work&#8211;energy theorem", "W_net = ΔK = ½mv² − ½mu²"),
 ("Spring", "W = ½kx²;  U = ½kx²"),
 ("Gravitational PE", "U = mgh (near Earth);  −GMm/r in general"),
 ("Power", "P = dW/dt = F·v;  P_avg = W/t"),
 ("Conservative force", "F = −dU/dx"),
 ("Mechanical energy", "E = K + U, constant if only conservative forces act"),
 ("Efficiency", "η = useful output / input"),
], must=[
 "Work is zero when the force is perpendicular to the displacement &#8212; which is "
 "why centripetal force, magnetic force and normal reaction on a level floor do none.",
 "The work&#8211;energy theorem holds for every force, conservative or not, and is "
 "often the shortest route past an unknown acceleration.",
 "Potential energy is defined only for conservative forces, and only differences "
 "matter; the zero is yours to choose.",
 "A stable equilibrium sits at a minimum of U, unstable at a maximum, neutral where "
 "U is flat.",
], traps=[
 "Friction dissipates energy but the work done by friction on a <i>system</i> is not "
 "always −f·d &#8212; in rolling, static friction does no work at all.",
 "'Power of an engine at constant speed' means the driving force times the speed, "
 "which at constant speed equals the resistive force times the speed.",
 "Work done <i>against</i> gravity is +mgh; work done <i>by</i> gravity on the way up "
 "is −mgh. Read which is asked.",
])

CH['Kinetic Theory of Gases'] = dict(formulae=[
 ("Ideal gas", "pV = nRT = NkT;  k = R/N_A = 1.38×10⁻²³ J K⁻¹"),
 ("Pressure", "p = (1/3)ρv²_rms = (1/3)(mN/V)v²_rms"),
 ("Speeds", "v_rms = √(3RT/M) &gt; v_avg = √(8RT/πM) &gt; v_mp = √(2RT/M)"),
 ("Ratio", "v_rms : v_avg : v_mp = 1.73 : 1.60 : 1.41"),
 ("Kinetic energy", "average per molecule = (3/2)kT;  per mole = (3/2)RT"),
 ("Equipartition", "½kT per degree of freedom per molecule"),
 ("Degrees of freedom", "monatomic 3, diatomic 5 (7 with vibration), polyatomic 6"),
 ("Molar heat capacities", "C_V = (f/2)R,  C_p = (f/2 + 1)R,  γ = 1 + 2/f"),
 ("Mean free path", "λ = 1/(√2 πd²n)"),
 ("Mixture", "C_V = (n₁C_V1 + n₂C_V2)/(n₁ + n₂)"),
], must=[
 "v_rms ∝ √(T/M): at a given temperature the lighter gas moves faster, which is "
 "Graham's law of diffusion.",
 "The average kinetic energy depends only on temperature &#8212; it is the same for "
 "every gas at the same T, whatever the molar mass.",
 "γ = 5/3, 7/5 and 4/3 for monatomic, rigid diatomic and polyatomic gases; γ always "
 "exceeds 1 and falls as the molecule gets more complex.",
 "Assumptions: point molecules, no intermolecular forces, perfectly elastic collisions, "
 "time of collision negligible. Real gases deviate at high p and low T.",
], traps=[
 "v_rms uses M in kg mol⁻¹ with R, or m in kg with k. Mixing grams and kilograms here "
 "shifts the answer by √1000.",
 "Doubling the absolute temperature multiplies v_rms by √2, not by 2.",
 "For a <i>mixture</i>, add the heat capacities weighted by moles; γ of the mixture "
 "must then be computed from the mixed C_p and C_V.",
])

CH['Waves and Sound'] = dict(formulae=[
 ("Wave equation", "y = A sin(ωt − kx);  v = fλ = ω/k"),
 ("On a string", "v = √(T/μ)"),
 ("In a solid / liquid / gas", "v = √(Y/ρ),  √(B/ρ),  √(γp/ρ) = √(γRT/M)"),
 ("Stretched string, fixed ends", "fₙ = n/(2L) √(T/μ),  n = 1, 2, 3 …"),
 ("Closed pipe", "f = (2n − 1)v/4L  &#8212; odd harmonics only"),
 ("Open pipe", "f = nv/2L  &#8212; all harmonics"),
 ("End correction", "0.6r (closed),  1.2r (open, both ends)"),
 ("Beats", "f_beat = |f₁ − f₂|"),
 ("Doppler", "f′ = f(v ± v_o)/(v ∓ v_s)"),
 ("Intensity", "I ∝ A²f²;  I ∝ 1/r² from a point source"),
 ("Sound level", "β = 10 log₁₀(I/I₀) dB,  I₀ = 10⁻¹² W m⁻²"),
], must=[
 "Speed depends on the <b>medium</b>, frequency on the <b>source</b>. Crossing into a "
 "new medium changes λ and v, never f.",
 "In the Doppler formula the upper signs are for motion <i>towards</i>: observer "
 "moving towards adds to the numerator, source moving towards subtracts in the "
 "denominator.",
 "The speed of sound in a gas is independent of pressure (p and ρ change together) but "
 "rises as √T &#8212; about 0.61 m s⁻¹ per °C in air.",
 "A closed pipe's fundamental is half that of an open pipe of the same length, and it "
 "produces only odd harmonics.",
 "Beats are audible only up to about 10 Hz difference.",
], traps=[
 "The Doppler effect in sound depends on the motion of source and observer "
 "<i>separately</i>; for light only the relative velocity matters.",
 "There is no Doppler shift when the source moves <b>perpendicular</b> to the line of "
 "sight, however fast.",
 "Sound level is a logarithm: doubling the intensity adds 3 dB, not double the decibels.",
])

CH['Alternating Current'] = dict(formulae=[
 ("Instantaneous and rms", "I = I₀sin ωt;  I_rms = I₀/√2 = 0.707 I₀"),
 ("Mean over a half cycle", "2I₀/π = 0.637 I₀"),
 ("Reactances", "X_L = ωL;  X_C = 1/ωC"),
 ("Impedance, series LCR", "Z = √(R² + (X_L − X_C)²)"),
 ("Phase angle", "tanφ = (X_L − X_C)/R"),
 ("Power", "P = V_rms I_rms cosφ;  cosφ = R/Z"),
 ("Resonance", "ω₀ = 1/√(LC),  f₀ = 1/(2π√(LC));  Z = R, minimum"),
 ("Quality factor", "Q = ω₀L/R = (1/R)√(L/C) = f₀/Δf"),
 ("Transformer", "V_s/V_p = N_s/N_p = I_p/I_s;  η = output/input"),
 ("LC oscillation", "f = 1/(2π√(LC)), energy shuttles between L and C"),
], must=[
 "In a pure resistor V and I are in phase; in a pure inductor I <i>lags</i> V by π/2; "
 "in a pure capacitor I <i>leads</i> V by π/2. Mnemonic: CIVIL.",
 "A pure L or C consumes <b>no average power</b> &#8212; the wattless current. Only R "
 "dissipates.",
 "At resonance X_L = X_C, Z is minimum and equal to R, the current is maximum and "
 "the circuit is purely resistive with cosφ = 1.",
 "A choke coil controls a.c. current without waste because its resistance is small "
 "and its reactance large.",
 "A transformer works on mutual induction and only with a.c.; it steps voltage up and "
 "current down, conserving power.",
], traps=[
 "Voltages across L, C and R do <b>not</b> add arithmetically &#8212; they add as "
 "phasors, so V_L can exceed the supply voltage.",
 "Power factor is cosφ = R/Z, and average power is V_rms I_rms cosφ. Using V_rms I_rms "
 "alone over-states the power in any reactive circuit.",
 "An a.c. ammeter reads rms; the peak is √2 times that.",
])

CH['Centre of Mass and Collisions'] = dict(formulae=[
 ("Centre of mass", "x_cm = Σmᵢxᵢ/Σmᵢ;  for a continuous body ∫x dm/∫dm"),
 ("Velocity and acceleration", "v_cm = Σmᵢvᵢ/M;  M a_cm = F_ext"),
 ("Momentum conservation", "Σp_before = Σp_after when F_ext = 0"),
 ("Coefficient of restitution", "e = (v₂ − v₁)/(u₁ − u₂) = relative speed after / before"),
 ("Elastic, one dimension", "v₁ = ((m₁−m₂)u₁ + 2m₂u₂)/(m₁+m₂)"),
 ("Equal masses, elastic", "the two simply exchange velocities"),
 ("Perfectly inelastic", "v = (m₁u₁ + m₂u₂)/(m₁ + m₂);  e = 0"),
 ("Energy lost, perfectly inelastic", "ΔK = ½ (m₁m₂/(m₁+m₂)) (u₁ − u₂)²"),
 ("Ball bouncing", "hₙ = e^(2n)h₀;  total distance = h(1 + e²)/(1 − e²)"),
], must=[
 "Momentum is conserved in every collision; kinetic energy only in an elastic one. "
 "e = 1 elastic, 0 perfectly inelastic, between for real ones.",
 "The centre of mass moves as if all the mass and all the external force acted there "
 "&#8212; an exploding shell's c.m. continues on the original parabola.",
 "Internal forces can never change the total momentum or move the centre of mass.",
 "In an elastic collision of equal masses, one at rest, the moving one stops dead and "
 "the other departs with its velocity.",
], traps=[
 "e is defined along the <b>line of impact</b>; for an oblique collision only that "
 "component is affected and the perpendicular one is unchanged.",
 "Maximum kinetic energy is lost when the bodies stick together, but the loss is "
 "never 100% unless the total momentum is zero.",
 "The c.m. of a system with a cavity is found by treating the removed part as "
 "negative mass.",
])

CH['Thermal Properties and Calorimetry'] = dict(formulae=[
 ("Expansion", "Δl = lαΔT;  ΔA = AβΔT;  ΔV = VγΔT,  β = 2α, γ = 3α"),
 ("Heat", "Q = mcΔT;  Q = mL at a change of state"),
 ("Water values", "c = 4186 J kg⁻¹K⁻¹;  L_f = 3.34×10⁵, L_v = 2.26×10⁶ J kg⁻¹"),
 ("Conduction", "dQ/dt = kA(T₁ − T₂)/L;  thermal resistance L/kA"),
 ("Rods in series / parallel", "add resistances / add conductances"),
 ("Stefan&#8211;Boltzmann", "E = σT⁴;  net P = eσA(T⁴ − T₀⁴),  σ = 5.67×10⁻⁸"),
 ("Wien's law", "λ_m T = b = 2.898×10⁻³ m K"),
 ("Newton's law of cooling", "dT/dt = −k(T − T₀);  valid for small excess"),
], must=[
 "Calorimetry: heat lost = heat gained, provided no heat escapes. Include the "
 "calorimeter's own water equivalent when it is given.",
 "During a change of state the temperature stays constant while latent heat is "
 "absorbed &#8212; a Q against T curve is flat there.",
 "A good absorber is a good emitter (Kirchhoff), so a black body has e = 1 for both.",
 "Water's anomalous expansion between 0 and 4 °C means ice forms on top, which is why "
 "ponds freeze from the surface down.",
 "The bimetallic strip bends towards the metal of <i>smaller</i> α on heating.",
], traps=[
 "β = 2α and γ = 3α hold for an isotropic solid only.",
 "In a compound rod at steady state the <b>rate of heat flow</b> is the same through "
 "each section, not the temperature drop.",
 "Newton's law of cooling gives an exponential approach to the surroundings, so the "
 "temperature never quite reaches T₀.",
])

CH['Magnetism and Matter'] = dict(formulae=[
 ("Bar magnet, axial / equatorial", "B = μ₀2M/4πr³  /  μ₀M/4πr³"),
 ("Torque and energy", "τ = M × B;  U = −M·B"),
 ("Oscillating magnet", "T = 2π√(I/MB)"),
 ("Magnetic intensity and induction", "B = μ₀(H + I);  μ_r = 1 + χ"),
 ("Susceptibility", "χ = I/H"),
 ("Curie's law", "χ ∝ 1/T  (paramagnetics)"),
 ("Earth's field", "B_H = B cosδ,  B_V = B sinδ,  tanδ = B_V/B_H"),
], must=[
 "Diamagnetic: χ small and negative, repelled, μ_r &lt; 1 (Bi, Cu, water). Paramagnetic: "
 "χ small and positive (Al, Na, O₂). Ferromagnetic: χ large and positive (Fe, Co, Ni).",
 "Above the Curie temperature a ferromagnetic becomes paramagnetic.",
 "Hysteresis loop area is the energy lost per cycle per unit volume. Soft iron has a "
 "narrow loop (transformer cores, electromagnets); steel a wide one (permanent magnets).",
 "Magnetic field lines form closed loops &#8212; there are no magnetic monopoles, so "
 "∮B·dA = 0 always.",
 "The angle of dip is 0° at the magnetic equator and 90° at the poles.",
], traps=[
 "Retentivity and coercivity are different things: the first is the B left at H = 0, "
 "the second the reverse H needed to remove it.",
 "A diamagnetic moves towards the <i>weaker</i> part of a non-uniform field; "
 "para- and ferromagnetics move towards the stronger part.",
])

CH['Communication Systems'] = dict(formulae=[
 ("Line-of-sight range", "d = √(2Rh_T) + √(2Rh_R),  R = 6400 km"),
 ("Area covered", "A = π(2Rh_T)"),
 ("Modulation index", "μ = A_m/A_c = (A_max − A_min)/(A_max + A_min)"),
 ("AM sidebands", "ω_c ± ω_m;  bandwidth = 2f_m"),
 ("Power in AM", "P_total = P_c(1 + μ²/2)"),
], must=[
 "Modulation is needed because the antenna length must be ~λ/4 and the power radiated "
 "goes as 1/λ² &#8212; audio frequencies would need kilometre antennas.",
 "Ground wave up to a few hundred kHz, sky wave (ionospheric reflection) 3&#8211;30 MHz, "
 "space wave above 40 MHz, which is why TV needs tall towers or satellites.",
 "μ must not exceed 1 or the envelope distorts.",
], traps=[
 "This chapter was removed from the JEE Main syllabus after 2022. It is here because "
 "the 2022 papers still set it; skip it if you are revising for the current pattern.",
])
