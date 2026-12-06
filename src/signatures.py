"""Regex signatures that place a JEE Main question in a chapter.

`SIG[subject][chapter]` is a list of (weight, pattern).  A question scores the
sum of the weights of the patterns that fire; the top-scoring chapter wins, and
a question whose best score is below `FLOOR` is left unclassified rather than
guessed at.

Weights mean: 3 = names the topic almost unambiguously; 2 = strong; 1 = only
counts when several agree.  The rule that keeps this honest is that **a term
shared between chapters may never be weight 3** -- "frequency" belongs to
Oscillations, Waves, AC, EM Waves and Modern Physics alike, and "dy/dx" to four
calculus chapters.
"""

FLOOR = 2        # below this the question is left unclassified

P = {
 'Units, Dimensions, Errors and Experimental Skills': [
   (3, r'dimensional formula|dimensions? of\b|dimensionally|percentage error|least count|vernier|screw gauge|significant figures?|travelling microscope|\bsonometer\b|resonance tube'),
   (2, r'relative error|absolute error|error in the measurement|combination of errors|\bparallax\b')],
 'Kinematics': [
   (3, r'\bprojectile\b|relative velocity|displacement[ -]time graph|velocity[ -]time graph|angle of projection|maximum height.*horizontal range'),
   (2, r'average velocity|average speed|uniformly accelerat|thrown vertically|freely fall|\btrajector|\bretardation\b'),
   (1, r'\bvelocity\b|\bacceleration\b|\bdisplacement\b')],
 'Laws of Motion': [
   (3, r'coefficient of (static |kinetic |limiting )?friction|free body diagram|banking of (the )?road|pseudo force|\bimpending motion\b'),
   (2, r'\bfriction\b|inclined plane|tension in the (string|cord)|normal reaction|conical pendulum|\bpulley\b|\brough surface\b')],
 'Work, Energy and Power': [
   (3, r'work[ -]energy theorem|conservative force|\bpower delivered\b|work done by the force'),
   (2, r'potential energy.*spring|spring constant.*energy|\bhorse ?power\b|\bwatt\b.*\bpower\b'),
   (1, r'kinetic energy|\bwork done\b')],
 'Centre of Mass and Collisions': [
   (3, r'coefficient of restitution|cent(re|er) of mass|perfectly (in)?elastic collision|\bhead[ -]on collision\b'),
   (2, r'\bcollision\b|conservation of (linear )?momentum|\breduced mass\b|\brecoil\b')],
 'Rotational Motion': [
   (3, r'moment of inertia|radius of gyration|angular momentum|torque about|rolling without slipping|parallel axes? theorem|perpendicular axes? theorem'),
   (2, r'angular acceleration|rigid body|rolls? down|\bflywheel\b|about its (own )?axis|\bangular velocity\b')],
 'Gravitation': [
   (3, r'escape velocity|orbital velocity|gravitational potential|\bKepler\b|geostationary|universal gravitation|gravitational field'),
   (2, r'\bsatellite\b|acceleration due to gravity at (a )?(depth|height)|\bgravitational constant\b')],
 'Mechanical Properties of Solids': [
   (3, r"Young'?s modulus|bulk modulus|modulus of rigidity|Poisson'?s ratio|stress[ -]strain|breaking stress|elastic potential energy"),
   (2, r'\belongation\b|\bstrain energy\b|\bwire\b.*\bstretched\b|\bHooke')],
 'Mechanical Properties of Fluids': [
   (3, r'surface tension|Bernoulli|\bviscosity\b|terminal velocity|capillary|Reynolds|Stokes|excess pressure|\bstreamline\b'),
   (2, r'buoyan|Archimedes|Pascal'"'"'s law|hydraulic|\bfloats?\b.*liquid|\bventuri\b|rate of flow')],
 'Thermal Properties and Calorimetry': [
   (3, r'coefficient of (linear|areal|volume) expansion|latent heat|specific heat capacity|Newton'"'"'s law of cooling|\bStefan\b|\bWien\b|thermal conductivity|black ?body'),
   (2, r'calorimet|\bemissivity\b|heat (transfer|current)|thermal expansion|\bbimetallic\b')],
 'Kinetic Theory of Gases': [
   (3, r'r\.?m\.?s\.? (speed|velocity)|mean free path|degrees of freedom|equipartition|most probable speed|Maxwell.{0,15}distribution'),
   (2, r'kinetic theory|\bmonatomic\b|\bdiatomic\b|Cp ?/ ?Cv|molar specific heat|\bγ\b.*\bgas\b')],
 'Thermodynamics': [
   (3, r'\bCarnot\b|adiabatic|isothermal|efficiency of.{0,20}engine|coefficient of performance|first law of thermodynamics|isobaric|isochoric|\bheat engine\b'),
   (2, r'\bentropy\b|P ?- ?V diagram|cyclic process|internal energy of.{0,15}gas|\bΔU\b')],
 'Oscillations': [
   (3, r'simple harmonic|\bS\.? ?H\.? ?M\b|time period.{0,25}pendulum|spring.{0,15}oscillat|damped oscillat|\bseconds pendulum\b'),
   (2, r'amplitude.{0,20}phase|angular frequency.{0,20}oscillat|restoring force|\bmean position\b')],
 'Waves and Sound': [
   (3, r'\bDoppler\b|\bbeats?\b.{0,20}frequenc|standing wave|stationary wave|organ pipe|fundamental frequency|\bovertone\b|\bharmonic\b.{0,20}string|speed of sound|\btuning fork\b'),
   (2, r'progressive wave|intensity level|\bdecibel\b|\bsonometer\b|\bnode\b.*\bantinode\b')],
 'Electrostatics': [
   (3, r"Gauss'?s? law|electric flux|electric dipole|Coulomb'?s law|equipotential|electric field due to|electrostatic potential"),
   (2, r'linear charge density|surface charge density|electrostatic potential energy|\bpoint charge\b|\bcharge q\b')],
 'Capacitance': [
   (3, r'capacit(or|ance)|dielectric (constant|slab)|parallel plate|energy stored.{0,20}capacitor|\bfarad\b'),
   (2, r'\bµF\b|\bpF\b|\bμF\b|\bcondenser\b')],
 'Current Electricity': [
   (3, r'drift velocity|Wheatstone|met(re|er) bridge|potentiometer|Kirchhoff|internal resistance|\bresistivity\b|colour code|specific resistance'),
   (2, r'\bammeter\b|\bvoltmeter\b|galvanometer.{0,20}shunt|Ohm'"'"'s law|\bemf\b.{0,15}cell|\bresistors?\b|\bcells?\b.{0,20}series')],
 'Moving Charges and Magnetism': [
   (3, r'Biot[ -]?Savart|Amp(e|è)re'"'"'s circuital|\bcyclotron\b|current carrying (wire|conductor|loop)|parallel wires|velocity selector|\bsolenoid\b|\btoroid\b'),
   (2, r'magnetic (dipole )?moment.{0,20}loop|torque.{0,20}coil.{0,20}magnetic|moving coil galvanometer|\bLorentz\b|magnetic field at the cent(re|er)')],
 'Magnetism and Matter': [
   (3, r'paramagnetic|diamagnetic|ferromagnetic|magnetic susceptibility|hysteresis|\bCurie\b|angle of dip|magnetic meridian'),
   (2, r'magnetising field|\bretentivity\b|\bcoercivity\b|bar magnet|earth'"'"'s magnetic field')],
 'Electromagnetic Induction': [
   (3, r"Faraday'?s law|\bLenz\b|self[ -]induct|mutual induct|motional emf|eddy current|\bhenry\b|flux linkage"),
   (2, r'induced (emf|current)|growth of current|\bL ?/ ?R\b|\binductor\b')],
 'Alternating Current': [
   (3, r'\bL ?-? ?C ?-? ?R\b|\bimpedance\b|\breactance\b|power factor|resonant frequency|\bwattless\b|\br\.?m\.?s\.? (value|current|voltage)|\btransformer\b'),
   (2, r'alternating (current|voltage)|\ba\.?c\.? source\b|quality factor|\bphasor\b|\bchoke\b')],
 'Electromagnetic Waves': [
   (3, r'displacement current|electromagnetic wave|\bPoynting\b|radiation pressure|electromagnetic spectrum'),
   (2, r'\bmicrowave|\binfra[ -]?red\b|\bultra ?violet\b|\bX[ -]rays?\b.{0,20}wavelength|intensity of the wave')],
 'Ray Optics': [
   (3, r'refractive index|total internal reflection|critical angle|\bprism\b|lens ?maker|focal length|magnifying power|\btelescope\b|\bmicroscope\b|mirror formula|angle of deviation'),
   (2, r'\bconvex\b|\bconcave\b|objective.{0,20}eyepiece|\bdispersion\b|image (is )?formed|\bmagnification\b')],
 'Wave Optics': [
   (3, r"Young'?s double slit|\bY\.? ?D\.? ?S\.? ?E\b|fringe width|\bdiffraction\b|polaris|\bBrewster\b|\bMalus\b|\bHuygens\b|coherent source|interference pattern"),
   (2, r'path difference.{0,20}wavelength|\bslits?\b.{0,20}wavelength|\bmaxima\b.*\bminima\b|\bwavefront\b')],
 'Dual Nature of Matter and Radiation': [
   (3, r'photo ?electric|work function|stopping potential|de[ -]Broglie|threshold (frequency|wavelength)'),
   (2, r'\bphotons?\b|Einstein.{0,20}photoelectric|\bquanta\b|\bphoto ?cell\b')],
 'Atoms': [
   (3, r'\bBohr\b|\bRydberg\b|\bBalmer\b|\bLyman\b|\bPaschen\b|\bRutherford\b|impact parameter|hydrogen (like )?atom|spectral (line|series)'),
   (2, r'principal quantum number|radius of the.{0,15}orbit|ground state.{0,20}excited state')],
 'Nuclei': [
   (3, r'binding energy|mass defect|radio ?activ|half[ -]life|nuclear (fission|fusion|reactor)|decay constant|alpha (particle|decay)|beta[ - ]?(decay|particle)|\bQ[ -]value\b|\bmean life\b'),
   (2, r'\bnucleus\b.{0,25}mass number|\bisotope\b|\bcurie\b|\bbecquerel\b|\bamu\b|\bnucleons?\b')],
 'Semiconductor Electronics': [
   (3, r'\bp[ -]?n junction|forward bias|reverse bias|\bzener\b|\btransistor\b|logic gate|\bNAND\b|\bNOR\b|rectifier|\bdoping\b|depletion (region|layer)|truth table|\bLED\b'),
   (2, r'\bsemiconductor\b|\bdiodes?\b|intrinsic.{0,20}extrinsic|\bn[ -]type\b|\bp[ -]type\b|band gap|\bamplifier\b|\bvalence band\b')],
}

C = {
 'Some Basic Concepts of Chemistry': [
   (3, r'limiting reagent|empirical formula|percentage yield|stoichiometr|mole concept|\bmolecular formula\b.{0,25}empirical'),
   (2, r'molar mass|mass percent|Avogadro'"'"'s number|equivalent (weight|mass)|\bppm\b')],
 'Atomic Structure': [
   (3, r'quantum numbers?|\bHeisenberg\b|\bSchr(o|ö)dinger\b|radial (node|probability)|\bAufbau\b|\bHund\b|Pauli.{0,20}exclusion|angular node|orbital angular momentum'),
   (2, r'electronic configuration|\bsub ?shell\b|de[ -]Broglie.{0,15}electron|Bohr.{0,15}(radius|energy|orbit)')],
 'Chemical Bonding and Molecular Structure': [
   (3, r'hybrid(i[sz]ation|ised)|\bVSEPR\b|bond order|molecular orbital|resonance structure|\blone pair\b|bond angle|\bLewis\b|back ?bonding|\bFajans\b'),
   (2, r'\bcovalent\b|ionic character|lattice enthalpy|hydrogen bond|dipole moment|\bsigma\b.{0,15}\bpi\b|\bparamagnetic\b.{0,20}molecul')],
 'States of Matter': [
   (3, r'van der Waals.{0,20}(gas|constant)|compressibility factor|critical (temperature|pressure|volume)|\bBoyle\b|Charles'"'"'s law|Graham'"'"'s law|ideal gas equation'),
   (2, r'partial pressure|Dalton'"'"'s law|kinetic (gas|molecular) theory|\breal gas\b')],
 'Chemical Thermodynamics': [
   (3, r'enthalpy of (formation|combustion|neutrali|solution|atomi|hydration)|Hess'"'"'s law|Gibbs (free )?energy|bond dissociation enthalpy|spontaneit|\bΔG\b|\bΔS\b'),
   (2, r'\bΔH\b|\bentropy\b|internal energy|first law|state function|work done.{0,20}expansion|\bcalorimeter\b')],
 'Equilibrium': [
   (3, r'equilibrium constant|\bKc\b|\bKp\b|Le Chatelier|\bpH\b|\bpKa\b|\bpKb\b|\bbuffer\b|solubility product|\bKsp\b|common ion|degree of (dissociation|hydrolysis)|\bHenderson\b'),
   (2, r'weak (acid|base)|conjugate (acid|base)|ionisation constant|\bamphoteric\b|\bhydrolysis\b')],
 'Redox Reactions': [
   (3, r'oxidation number|oxidi[sz]ing agent|reducing agent|\bdisproportionation\b|\bn[ -]factor\b|balance.{0,20}redox'),
   (2, r'oxidation state|\bredox\b|\bhalf[ -]reaction\b')],
 'Solutions': [
   (3, r'colligative|osmotic pressure|van'"'"'t Hoff factor|elevation.{0,20}boiling point|depression.{0,20}freezing point|\bRaoult\b|relative lowering|azeotrop|\bmolality\b'),
   (2, r'mole fraction.{0,20}vapour|ideal solution|Henry'"'"'s law|\bcryoscopic\b|\bebullioscopic\b')],
 'Electrochemistry': [
   (3, r'\bNernst\b|standard (electrode|reduction) potential|\bE°?\s*cell\b|electrolysis|Faraday'"'"'s (first|second)? ?law|molar conductivity|\bKohlrausch\b|galvanic|salt bridge|cell constant|\bEMF of the cell\b'),
   (2, r'conductivity.{0,20}solution|\banode\b.{0,20}\bcathode\b|\belectrolyte\b|\bcorrosion\b|\bfuel cell\b')],
 'Chemical Kinetics': [
   (3, r'rate constant|order of (the )?reaction|\bArrhenius\b|activation energy|\bmolecularity\b|rate law|pseudo[ -]first|half[ -]life.{0,20}(first|zero)[ -]order|integrated rate'),
   (2, r'rate of (the )?reaction|\bcatalyst\b.{0,20}rate|temperature coefficient|\brate determining\b')],
 'Solid State and Surface Chemistry': [
   (3, r'unit cell|\bf\.?c\.?c\.?\b|\bb\.?c\.?c\.?\b|packing (fraction|efficiency)|\bSchottky\b|\bFrenkel\b|\badsorption\b|\bFreundlich\b|\bmicelle\b|\bcolloid\b|\bTyndall\b|\bemulsion\b|crystal lattice'),
   (2, r'physisorption|chemisorption|\bcoagulation\b|\bhardy[ -]schulze\b|density of.{0,15}unit cell|\blyophilic\b|\blyophobic\b')],
 'Classification of Elements and Periodicity': [
   (3, r'ionisation enthalpy|ionization enthalpy|electron gain enthalpy|electronegativity|periodic (table|trend|property)|diagonal relationship|lanthanoid contraction'),
   (2, r'atomic radius|metallic character|\bgroup\b.{0,20}\bperiod\b.{0,20}element')],
 'Hydrogen and s-Block Elements': [
   (3, r'hydrogen peroxide|heavy water|\bhydrides?\b|alkali metals?|alkaline earth|plaster of paris|washing soda|quick ?lime|\bgypsum\b|\bSolvay\b|hard water|\bdead burnt\b'),
   (2, r'\bNaOH\b.{0,20}\bNa2CO3\b|\bLi\b.{0,10}\bNa\b.{0,10}\bK\b|\bCaO\b|\bMg\b.{0,15}\bCa\b')],
 'p-Block Elements': [
   (3, r'\bborax\b|\bdiborane\b|inert pair|\bsilicones?\b|\bsilicates?\b|\bozone\b|\boleum\b|contact process|\bOstwald\b|inter ?halogen|noble gas|\bXeF\b|\bphosphine\b|allotrop'),
   (2, r'\bgroup 1[3-8]\b|\bboron\b|\bhalogens?\b|\bH2SO4\b.{0,20}manufactur|\bammonia\b.{0,20}manufactur')],
 'd- and f-Block Elements': [
   (3, r'transition (element|metal)|\blanthanoids?\b|\bactinoids?\b|\bKMnO4\b|\bK2Cr2O7\b|misch metal|interstitial compound|variable oxidation state'),
   (2, r'magnetic moment.{0,25}unpaired|\bd[ -]block\b|\bf[ -]block\b|coloured ions?|\bcatalytic\b.{0,20}transition')],
 'Coordination Compounds': [
   (3, r'\bligands?\b|coordination (number|compound|sphere|entity)|crystal field|\bCFSE\b|\bchelat|\bWerner\b|linkage isomer|ionisation isomer|spectrochemical|\bE\.?A\.?N\.?\b|facial.{0,15}meridional'),
   (2, r'\bcomplex\b.{0,20}\bion\b|high spin|low spin|\bK4\[?Fe\(CN\)|\bΔ0\b|\bt2g\b')],
 'Isolation of Metals and Environmental Chemistry': [
   (3, r'froth flotation|\bcalcination\b|\broasting\b|\bEllingham\b|zone refining|\bMond process\b|van Arkel|cyanide process|\bB\.?O\.?D\.?\b|photochemical smog|greenhouse (gas|effect)|ozone depletion|acid rain'),
   (2, r'\bores?\b.{0,20}metallurg|\bslag\b|\bflux\b.{0,15}\bore\b|\bpollut|\bsmelting\b')],
 'Basic Principles of Organic Chemistry': [
   (3, r'IUPAC name|hyperconjugation|inductive effect|mesomeric|resonance effect|carbocation|stereo ?isomer|enantiomer|diastereomer|\bchiral\b|\bR\b/\bS\b configuration|\bE\b/\bZ\b|homolytic|\bLassaigne\b|\bKjeldahl\b|\bDuma\b|\bCarius\b|degree of unsaturation'),
   (2, r'\bnucleophile\b|\belectrophile\b|optical activity|\btautomer|\bisomers?\b|\bfree radical\b.{0,20}stabilit')],
 'Hydrocarbons': [
   (3, r'\balkanes?\b|\balkenes?\b|\balkynes?\b|\bMarkovnikov\b|peroxide effect|\bozonolysis\b|\bWurtz\b|Friedel[ -]?Crafts|\baromaticity\b|\bH(u|ü)ckel\b|hydroboration|\bBaeyer\b|\bcracking\b'),
   (2, r'\bbenzene\b|\btoluene\b|\bcyclohexane\b|electrophilic substitution|\bnitration\b|\bsulphonation\b')],
 'Haloalkanes and Haloarenes': [
   (3, r'\bS\.?N\.?1\b|\bS\.?N\.?2\b|haloalkane|haloarene|alkyl halide|aryl halide|\bFinkelstein\b|\bSwarts\b|\bSandmeyer\b|\bGrignard\b|chlorobenzene|\bDDT\b|\bfreon\b|racemi[sz]'),
   (2, r'nucleophilic substitution|dehydrohal|\bSaytzeff\b|\bC[ -]X bond\b|\bvinyl halide\b')],
 'Alcohols, Phenols and Ethers': [
   (3, r'\bphenols?\b|\bethers?\b|\bLucas\b|Victor Meyer|\bWilliamson\b|Kolbe'"'"'s reaction|Reimer[ -]?Tiemann|\bcumene\b|picric acid|\bphenoxide\b'),
   (2, r'\balcohols?\b|dehydration of.{0,20}alcohol|\bethanol\b|\bmethanol\b|\bglycol\b|\b-OH group\b')],
 'Aldehydes, Ketones and Carboxylic Acids': [
   (3, r'\baldehydes?\b|\bketones?\b|carboxylic acid|\bTollens\b|\bFehling\b|\bCannizzaro\b|\baldol\b|\bClemmensen\b|Wolff[ -]?Kishner|\bH\.?V\.?Z\.?\b|Hell[ -]?Volhard|\biodoform\b|\bRosenmund\b|\bStephen\b|\b(É|E)tard\b|Gatter?mann'),
   (2, r'\bcarbonyl\b|\bester(ification)?\b|acetic acid|benzoic acid|\bacyl\b|\bacetophenone\b|\bbenzaldehyde\b')],
 'Organic Compounds containing Nitrogen': [
   (3, r'\bamines?\b|\bdiazonium\b|\bHinsberg\b|\bcarbylamine\b|\bGabriel\b|Hofmann (bromamide|degradation)|\baniline\b|nitro ?benzene|azo dye|coupling reaction'),
   (2, r'\bnitriles?\b|\bamides?\b|basicity of.{0,20}amine|\bisocyanide\b')],
 'Biomolecules, Polymers and Everyday Chemistry': [
   (3, r'\bglucose\b|\bfructose\b|\bsucrose\b|amino acids?|\bpeptide\b|\bproteins?\b|\bD\.?N\.?A\.?\b|\bR\.?N\.?A\.?\b|\bnucleotide\b|\bvitamins?\b|\benzymes?\b|\bpolymers?\b|\bnylon\b|\bbakelite\b|\bteflon\b|vulcani|\bantibiotic\b|\banalgesic\b|\bantacid\b|\bdetergents?\b|\bzwitterion\b|\banomer\b|mutarotation'),
   (2, r'\bstarch\b|\bcellulose\b|\bmonomers?\b|\bcopolymer\b|\bcarbohydrates?\b|\bhormone\b')],
 'Practical and Analytical Chemistry': [
   (3, r'qualitative analysis|group reagent|brown ring|chromatograph|\bRf value\b|flame test|borax bead|prussian blue|\bNessler\b|confirmatory test'),
   (2, r'\bprecipitate\b.{0,20}\bH2S\b|\bppt\b.{0,15}\bgroup\b')],
}

M = {
 'Sets, Relations and Functions': [
   (3, r'\b(reflexive|symmetric|transitive)\b|equivalence relation|\bonto\b|one[ -]one|injectiv|surjectiv|bijectiv|composite function|\bf ?o ?g\b|\bg ?o ?f\b|inverse function|\bn\(A ?(∪|∩)'),
   (2, r'domain.{0,20}function|\brange\b.{0,20}function|power set|\bsubsets?\b|\bcardinal')],
 'Complex Numbers and Quadratic Equations': [
   (3, r'complex number|\bArgand\b|cube roots? of unity|quadratic equation|\bdiscriminant\b|roots? of the equation|\bconjugate\b.{0,15}\bz\b|purely imaginary'),
   (2, r'\|z\||\bamplitude of z\b|\bα\b.{0,15}\bβ\b.{0,15}roots|real and distinct roots|\biota\b')],
 'Matrices and Determinants': [
   (3, r'\bmatri(x|ces)\b|\bdeterminant\b|\badjoint\b|singular matrix|symmetric matrix|skew[ -]symmetric|\btrace\b of|\bcofactor\b|orthogonal matrix|\bidempotent\b|\bnilpotent\b|\bA\^?T\b'),
   (2, r'system of.{0,25}equations.{0,20}(consistent|solution)|inverse of.{0,15}matrix|\border 3\b')],
 'Permutations and Combinations': [
   (3, r'\bpermutations?\b|\bcombinations?\b|number of ways|arrangements? of|\bnCr\b|\bnPr\b|\bderangement\b|distinct letters|\bfactorial\b'),
   (2, r'\bselected\b.{0,25}\bballs?\b|\bchosen\b.{0,20}\bpersons\b|\bseated\b.{0,20}\bround\b')],
 'Binomial Theorem': [
   (3, r'\bbinomial\b(?! *distribution)|term independent of x|middle term.{0,20}expansion|general term.{0,20}expansion|coefficient of x.{0,25}expansion'),
   (2, r'\(1 ?\+ ?x\)|\bexpansion of\b')],
 'Sequences and Series': [
   (3, r'arithmetic progression|geometric progression|\bA\.? ?P\.?\b|\bG\.? ?P\.?\b|\bH\.? ?P\.?\b|harmonic mean|arithmetic mean|geometric mean|common difference|common ratio|telescop|\bnth term\b'),
   (2, r'sum of.{0,20}\bn terms\b|infinite series|\bΣ\b|\bsum of the series\b')],
 'Limits, Continuity and Differentiability': [
   (3, r'\blim\b|\bx ?(→|->) ?\b|continuous at|differentiable at|L.{0,3}Hospital|\bLeibnitz\b|\bRolle\b|mean value theorem|\bL\.?H\.?L\b|\bR\.?H\.?L\b'),
   (2, r'\bcontinuity\b|derivative of|\bdifferentiab')],
 'Application of Derivatives': [
   (3, r'increasing.{0,25}decreasing|maxim(um|a).{0,25}minim(um|a)|local maxim|\btangent\b.{0,20}\bnormal\b|rate of change|critical point|\bmonotonic'),
   (2, r'slope of the tangent|point of inflect|\bapproximate\b.{0,20}\bderivativ|greatest value')],
 'Indefinite Integration': [
   (3, r'indefinite integral|\bantiderivative\b|integration by parts|partial fraction'),
   (2, r'\b∫\b.{0,40}\bdx\b.{0,25}\bC\b|\bf\(x\) ?=\b.{0,30}\b∫\b')],
 'Definite Integration and Areas': [
   (3, r'definite integral|area (bounded|enclosed)|area of the region|properties of definite'),
   (2, r'\b∫\b.{0,60}\bdx\b|greatest integer.{0,20}integra|\barea\b.{0,20}\bcurves?\b')],
 'Differential Equations': [
   (3, r'differential equation|order and degree|integrating factor|variable separable|homogeneous.{0,20}equation'),
   (2, r'general solution|particular solution|\bdy ?/ ?dx\b.{0,40}\by\b')],
 'Straight Lines': [
   (3, r'straight line|\bcollinear\b|concurrent lines|angle bisector|\bcentroid\b|\borthocentre\b|\bcircumcentre\b|\bincentre\b|family of lines|\bslope of the line\b'),
   (2, r'equation of the line|perpendicular distance.{0,20}line|\bfoot of the perpendicular\b')],
 'Circles': [
   (3, r'\bcircles?\b.{0,40}(radius|cent(re|er)|chord|tangent)|director circle|radical axis|orthogonall?y|common chord|family of circles'),
   (2, r'x ?(\^?2|²) ?\+ ?y ?(\^?2|²)|\btouch(es)? the circle\b')],
 'Conic Sections': [
   (3, r'\bparabola\b|\bellipse\b|\bhyperbola\b|\beccentricity\b|latus rectum|\bdirectrix\b|\basymptote\b|conjugate hyperbola|auxiliary circle'),
   (2, r'\bfoci\b|\bfocus\b.{0,25}\bvertex\b|\bconic\b')],
 'Three Dimensional Geometry': [
   (3, r'direction (cosines?|ratios?)|skew lines|shortest distance between.{0,20}lines|\bplane\b.{0,30}\bnormal\b|image of the point.{0,20}plane|\bcoplanar\b'),
   (2, r'\bplane\b.{0,20}\bline\b.{0,20}\bangle\b|equation of the plane')],
 'Vector Algebra': [
   (3, r'scalar triple product|vector triple product|\bunit vector\b|projection of.{0,20}vector|collinear vectors|\bdot product\b|\bcross product\b|\b(î|i\^)\b.{0,20}\b(ĵ|j\^)\b'),
   (2, r'position vector|\bvectors?\b.{0,20}(perpendicular|parallel)|\ba ?× ?b\b|\ba ?\. ?b\b')],
 'Statistics': [
   (3, r'\bmean\b.{0,25}\bvariance\b|standard deviation|mean deviation|\bmedian\b|coefficient of variation|\bmode\b.{0,20}frequenc'),
   (2, r'\bobservations?\b.{0,25}\bmean\b|\bfrequency distribution\b')],
 'Probability': [
   (3, r'\bprobabilit|\bBayes\b|conditional probability|independent events|binomial distribution|mutually exclusive|random variable|\bdie is (thrown|rolled)\b|drawn at random|\bP\(A'),
   (2, r'\bat random\b|\bodds\b.{0,20}favour|\bBernoulli\b')],
 'Trigonometry and Inverse Trigonometry': [
   (3, r'sin ?(\^|-)?-?1|cos ?(\^|-)?-?1|tan ?(\^|-)?-?1|inverse trigonometric|trigonometric equation|height and distance|angle of elevation|solution of triangle|\bcosine rule\b|\bsine rule\b'),
   (2, r'general solution.{0,25}(sin|cos|tan)|period of.{0,15}(sin|cos|tan)|\btrigonometric identit')],
 'Mathematical Reasoning': [
   (3, r'\btautolog|\bcontradiction\b.{0,20}statement|\bnegation\b|\bcontrapositive\b|truth table|compound statement|\bconverse\b.{0,20}\bimplication\b'),
   (2, r'\bp ?∧ ?q\b|\bp ?∨ ?q\b|\bp ?→ ?q\b|\bstatements?\b.{0,15}\btrue\b.{0,15}\bfalse\b')],
}

EXTRA_P = {
 'Units, Dimensions, Errors and Experimental Skills': [
   (2, '\\bmeter scale\\b|main scale.{0,25}vernier|pitch of the screw|round off|order of magnitude'),
 ],
 'Kinematics': [
   (3, 'projected (at|with).{0,40}angle|time of flight|angle of projection|\\briver\\b.{0,60}\\bboat\\b|\\bboat\\b.{0,60}\\b(river|stream|current)\\b'),
   (2, 'maximum height.{0,40}(range|projectile)|stops? after (travelling|covering)|\\bdecelerat|starts from rest.{0,40}accelerat'),
 ],
 'Laws of Motion': [
   (2, '\\bpull?ey\\b|\\bpully\\b|\\bT1 ?/ ?T2\\b|suspended from.{0,30}(pulley|pully|ceiling)|\\bcoefficient of friction\\b|\\blift\\b.{0,30}accelerat'),
 ],
 'Work, Energy and Power': [
   (2, 'work done in (moving|displacing|raising)|energy (stored|dissipated).{0,20}spring|\\befficiency\\b.{0,25}\\bmachine\\b'),
 ],
 'Centre of Mass and Collisions': [
   (2, '\\brecoil\\b|\\bexplodes?\\b.{0,30}fragments?|\\bbullet\\b.{0,40}\\bblock\\b|sticks? to'),
 ],
 'Rotational Motion': [
   (2, '\\btorque\\b|\\bangular\\b.{0,25}\\bmomentum\\b|\\bdisc\\b.{0,40}\\baxis\\b|\\bpulley\\b.{0,30}moment of inertia|\\bsphere\\b.{0,30}rolls?'),
 ],
 'Gravitation': [
   (2, '\\bgravitational\\b|\\borbit(al)?\\b.{0,30}\\bearth\\b|\\bmass of the earth\\b|\\bplanet\\b'),
 ],
 'Mechanical Properties of Solids': [
   (2, '\\bwires?\\b.{0,40}(stretch|extension|load)|force constant of the wire|\\bYoung\\b'),
 ],
 'Mechanical Properties of Fluids': [
   (2, '\\bdensity of the liquid\\b|\\bimmersed\\b|\\bsubmerged\\b|\\bpressure at (a )?depth\\b|\\bdrops?\\b.{0,30}\\bradius\\b.{0,30}\\bsurface\\b'),
 ],
 'Thermal Properties and Calorimetry': [
   (2, '\\bice\\b.{0,40}\\bwater\\b.{0,30}\\bheat\\b|rise in temperature|\\bsteam\\b.{0,30}\\bheat\\b|rod.{0,30}conduct'),
 ],
 'Kinetic Theory of Gases': [
   (2, 'molecular specific heat|\\bCv\\b.{0,25}\\bCp\\b|average kinetic energy.{0,25}molecul|\\bmoles? of\\b.{0,30}\\bgas\\b.{0,40}temperature'),
 ],
 'Thermodynamics': [
   (2, '\\bcombustion\\b.{0,40}heat|heat (supplied|absorbed|rejected)|work done by the gas|\\bΔQ\\b'),
 ],
 'Oscillations': [
   (3, 'small oscillations|oscillates? about|\\bpendulum\\b'),
   (2, 'time period of.{0,30}(motion|oscillat)|displacement.{0,20}y ?= ?A ?sin|\\bω\\b.{0,20}\\bamplitude\\b'),
 ],
 'Waves and Sound': [
   (3, r'transverse wave|longitudinal wave|velocity of the wave|linear (mass )?density.{0,40}string'),
   (2, '\\bstrings?\\b.{0,40}\\btension\\b|\\bfrequency\\b.{0,30}\\bwavelength\\b.{0,30}\\bspeed\\b|\\bsource\\b.{0,30}\\bobserver\\b'),
 ],
 'Electrostatics': [
   (3, 'point charges?|\\bcharges?\\b.{0,40}\\b(repulsive|attractive) force\\b|electric field intensity'),
   (2, '\\bμC\\b|\\bµC\\b|\\bnC\\b|\\bcharge\\b.{0,40}\\bdistance\\b.{0,30}\\bforce\\b|\\bpotential at (the )?point\\b'),
 ],
 'Capacitance': [
   (2, '\\bplates?\\b.{0,40}\\bseparat|\\bcharged to\\b.{0,25}\\bvolt|\\bcapacit'),
 ],
 'Current Electricity': [
   (2, '\\bcircuit\\b.{0,40}\\bresistance\\b|\\bcurrent (through|in) the\\b|\\bbattery\\b.{0,40}\\bresistance\\b|\\bΩ\\b'),
 ],
 'Moving Charges and Magnetism': [
   (3, '\\bsolenoid\\b|magnetic field at (the )?cent(re|er)|charged particle.{0,40}magnetic field'),
   (2, '\\bcircular (loop|coil)\\b.{0,40}\\bcurrent\\b|\\bturns\\b.{0,30}\\bcoil\\b.{0,30}\\bcurrent\\b'),
 ],
 'Magnetism and Matter': [
   (2, '\\bmagnet\\b|\\bmagnetisation\\b|\\bmagnetization\\b|\\bpole strength\\b'),
 ],
 'Electromagnetic Induction': [
   (3, 'e\\.?m\\.?f\\.? induced|induced e\\.?m\\.?f|\\binductance\\b|\\bflux\\b.{0,40}(changes?|varies)|rate of change of (magnetic )?flux'),
   (2, '\\bswitch is (opened|closed)\\b|\\bcoil\\b.{0,40}\\bemf\\b|\\bloop\\b.{0,50}magnetic field.{0,30}(vary|varies|changing)'),
 ],
 'Alternating Current': [
   (2, '\\bA\\.?C\\.? (circuit|supply|voltage|current)\\b|\\bV ?= ?V0 ?sin\\b|\\bpeak value\\b'),
 ],
 'Electromagnetic Waves': [
   (2, '\\bE0\\b.{0,30}\\bB0\\b|speed of light.{0,30}medium|\\bwave is propagating\\b'),
 ],
 'Ray Optics': [
   (2, '\\blens\\b|\\bmirror\\b|\\bobject\\b.{0,30}\\bimage\\b.{0,30}\\bdistance\\b|\\brefract'),
 ],
 'Wave Optics': [
   (2, '\\bfringes?\\b|\\bslits?\\b|\\bmonochromatic light\\b|\\binterference\\b'),
 ],
 'Dual Nature of Matter and Radiation': [
   (2, '\\bwavelength\\b.{0,40}\\belectron\\b|\\bkinetic energy\\b.{0,30}\\bemitted\\b|\\bincident (light|radiation)\\b'),
 ],
 'Atoms': [
   (2, '\\benergy level\\b|\\bn ?= ?[1-9]\\b.{0,30}\\bn ?= ?[1-9]\\b|\\bexcited state\\b|\\btransition\\b.{0,30}\\bphoton\\b'),
 ],
 'Nuclei': [
   (2, '\\bMeV\\b|\\bactivity\\b.{0,30}\\bsample\\b|\\bdisintegrat|\\bnuclear\\b'),
 ],
 'Semiconductor Electronics': [
   (2, '\\bbiased\\b|\\boutput\\b.{0,30}\\binput\\b.{0,30}\\bgate\\b|\\bcurrent gain\\b|\\bβ\\b.{0,25}transistor'),
 ],
 'Communication Systems': [
   (3, 'transmitting antenna|receiving antenna|line of sight|\\bmodulation index\\b|amplitude modulat|\\bcarrier wave\\b|\\bsky wave\\b|\\bground wave\\b|\\bbandwidth\\b.{0,30}signal'),
 ],
}

EXTRA_C = {
 'Some Basic Concepts of Chemistry': [
   (3, '\\bS\\.?T\\.?P\\.?\\b.{0,40}(litre|liter|volume|L\\b)|number of moles?|\\bmolarity\\b'),
   (2, '\\bgrams?\\b.{0,40}\\bmoles?\\b|\\bweight of\\b.{0,30}\\brequired\\b|\\bpercentage\\b.{0,25}\\bby mass\\b'),
 ],
 'Atomic Structure': [
   (2, '\\borbitals?\\b|\\bwave function\\b|\\bnodes?\\b|\\bspin\\b.{0,25}\\belectron\\b'),
 ],
 'Chemical Bonding and Molecular Structure': [
   (2, '\\bbond (length|strength|energy)\\b|\\bshape of\\b.{0,25}molecul|\\bpolar\\b.{0,25}\\bmolecul|\\bsp3?\\b.{0,20}hybrid'),
 ],
 'States of Matter': [
   (3, '\\bmm ?Hg\\b|\\bpressure\\b.{0,40}\\bvolume\\b.{0,40}(decreas|increas)|\\bgas\\b.{0,25}\\bconstant temperature\\b'),
 ],
 'Chemical Thermodynamics': [
   (3, 'heat of (combustion|reaction|formation)|\\bcombustion\\b.{0,40}(heat|enthalp|temperature)'),
   (2, '\\bkJ ?mol\\b|\\bkJ/mol\\b|\\bexothermic\\b|\\bendothermic\\b'),
 ],
 'Equilibrium': [
   (2, '\\bequilibrium\\b|\\bacidic\\b.{0,25}\\bbasic\\b.{0,25}solution|\\bdissociat'),
 ],
 'Redox Reactions': [
   (2, '\\breduced\\b.{0,30}\\boxidised\\b|\\boxidation\\b.{0,25}\\breduction\\b'),
 ],
 'Solutions': [
   (2, '\\bsolute\\b|\\bsolvent\\b|\\bvapour pressure\\b'),
 ],
 'Electrochemistry': [
   (2, '\\bcell\\b.{0,30}\\bpotential\\b|\\bΛm\\b|\\bohm.{0,10}cm\\b|\\bcoulombs?\\b.{0,30}\\bpassed\\b'),
 ],
 'Chemical Kinetics': [
   (2, '\\bhalf[ -]life\\b|\\bk ?= ?\\b.{0,25}\\bs.?1\\b|\\bconcentration\\b.{0,35}\\btime\\b'),
 ],
 'Solid State and Surface Chemistry': [
   (2, '\\bcrystal\\b|\\bedge length\\b|\\blattice\\b|\\bcatalys(t|is)\\b.{0,30}surface'),
 ],
 'Classification of Elements and Periodicity': [
   (2, '\\bcorrect order of\\b.{0,40}(size|radius|energy|electronegativity)|\\bincreasing order\\b.{0,35}(ionisation|radius|electronegativity)'),
 ],
 'Hydrogen and s-Block Elements': [
   (3, '\\bdihydrogen\\b|\\bwater gas\\b|\\bsyn ?gas\\b|\\bH2O2\\b'),
   (2, '\\bNa2CO3\\b|\\bNaHCO3\\b|\\bCaCO3\\b|\\bCaSO4\\b|\\bMgSO4\\b'),
 ],
 'p-Block Elements': [
   (3, 'fuming sulphuric|\\bH2S2O7\\b|\\bSO3\\b.{0,30}\\bH2SO4\\b'),
   (2, '\\bBF3\\b|\\bAlCl3\\b|\\bSiO2\\b|\\bPCl5\\b|\\bSF6\\b|\\bClO\\b|\\bHClO\\b|\\bNH3\\b.{0,25}\\bN2\\b|\\bXe\\b'),
 ],
 'd- and f-Block Elements': [
   (2, '\\bMn\\b.{0,20}\\bFe\\b|\\bCr\\b.{0,25}\\bO7\\b|\\bZn\\b.{0,20}\\bCu\\b|\\bunpaired electrons?\\b'),
 ],
 'Coordination Compounds': [
   (3, '\\bdouble salt\\b|ferro ?cyanide|ferri ?cyanide|\\bt2g\\b|\\beg\\b.{0,20}\\bt2g\\b|\\bcoordination\\b'),
   (2, '\\[.{2,18}\\]\\s*(\\d[+-]|[+-])|\\bCN\\b.{0,20}\\bligand\\b|\\bNH3\\b.{0,25}\\bCo\\b'),
 ],
 'Isolation of Metals and Environmental Chemistry': [
   (3, '\\bsphalerite\\b|\\bcalamine\\b|\\bgalena\\b|\\bsiderite\\b|\\bmalachite\\b|\\bcassiterite\\b|\\bbauxite\\b|\\bhaematite\\b|\\bmagnetite\\b|\\bcryolite\\b|\\bmineral\\b'),
 ],
 'Basic Principles of Organic Chemistry': [
   (3, '\\b2, ?4[ -]?DNP\\b|2, ?4[ -]dinitrophenylhydrazine|isomeric (compounds?|structures?)|number of.{0,25}\\bisomers?\\b'),
   (2, '\\bmolecular formula\\b.{0,25}C\\d|\\bstructures?\\b.{0,30}\\bcompound\\b'),
 ],
 'Hydrocarbons': [
   (2, '\\bC\\d+H\\d+\\b(?!O)|\\bdouble bond\\b|\\btriple bond\\b|\\bdegree of unsaturation\\b'),
 ],
 'Haloalkanes and Haloarenes': [
   (2, '\\bR ?- ?X\\b|\\balkyl\\b.{0,20}\\bhalide\\b|\\bCH3Cl\\b|\\bCH3Br\\b|\\bC6H5Cl\\b'),
 ],
 'Alcohols, Phenols and Ethers': [
   (2, '\\bC2H5OH\\b|\\bCH3OH\\b|\\bOH\\b.{0,25}\\bbenzene\\b|\\bhydroxyl\\b'),
 ],
 'Aldehydes, Ketones and Carboxylic Acids': [
   (3, '\\bCHO\\b|\\bCOOH\\b|\\bC ?= ?O\\b|\\bdiketone\\b'),
   (2, '\\bCH3COOH\\b|\\bCH3CHO\\b|\\bacid chloride\\b|\\banhydride\\b'),
 ],
 'Organic Compounds containing Nitrogen': [
   (2, '\\bNH2\\b|\\bNO2\\b.{0,30}\\bbenzene\\b|\\bC6H5NH2\\b|\\bnitrogen\\b.{0,25}\\borganic\\b'),
 ],
 'Biomolecules, Polymers and Everyday Chemistry': [
   (3, '\\bC5H10O5\\b|\\bC6H12O6\\b|\\bpentose\\b|\\bhexose\\b|\\bglycosidic\\b|\\bdisaccharide\\b|\\bpolysaccharide\\b'),
   (2, '\\btetraacetate\\b|\\bsugars?\\b|\\bdrugs?\\b.{0,30}\\baction\\b'),
 ],
 'Practical and Analytical Chemistry': [
   (2, '\\bdetect(ion|ed)\\b.{0,30}\\bradical\\b|\\breagent\\b.{0,25}\\btest\\b'),
 ],
}

EXTRA_M = {
 'Sets, Relations and Functions': [
   (3, 'f\\(x ?\\+ ?y\\) ?=|\\bf ?: ?R ?(→|->)|\\bf\\(f\\(x\\)\\)'),
   (2, '\\bfunction\\b.{0,40}\\bdefined\\b|\\bf\\(x\\) ?=\\b.{0,40}\\b(domain|range|onto|into)\\b'),
 ],
 'Complex Numbers and Quadratic Equations': [
   (3, '\\b\\d?i ?\\b.{0,20}\\bz\\b|\\bz ?= ?\\b.{0,25}\\bi\\b|\\bRe\\(z\\)|\\bIm\\(z\\)'),
   (2, '\\broots?\\b.{0,35}\\bequation\\b|\\bα\\b.{0,20}\\bβ\\b|\\bx2\\b.{0,20}\\bx\\b.{0,20}\\b= ?0\\b|\\b3i\\b'),
 ],
 'Matrices and Determinants': [
   (2, '\\bA2\\b.{0,20}\\bA\\b.{0,20}\\bI\\b|\\b2 ?× ?2\\b|\\b3 ?× ?3\\b|\\bdet\\b'),
 ],
 'Permutations and Combinations': [
   (2, '\\bnumber of (integers|triples|pairs|functions|words|numbers)\\b|\\bdigits\\b.{0,35}\\bnumber\\b'),
 ],
 'Binomial Theorem': [
   (2, '\\bC0\\b.{0,20}\\bC1\\b|\\bnCr\\b|\\bterms? in the expansion\\b'),
 ],
 'Sequences and Series': [
   (3, '\\bT ?n\\b ?=|\\bsum of the series\\b|\\bΣ\\b|\\bremainder\\b.{0,40}\\bdividing\\b'),
   (2, '\\bterms? of an? \\b|\\b\\.\\.\\. ?\\+\\b|\\bseries\\b'),
 ],
 'Limits, Continuity and Differentiability': [
   (2, '\\bf. ?\\(x\\)\\b|\\bf ?\\x27\\x27?\\(x\\)\\b|\\blimit\\b'),
 ],
 'Application of Derivatives': [
   (3, 'maxim(um|a).{0,70}minim(um|a)|\\bmaxima\\b|\\bminima\\b'),
   (2, '\\bincreasing\\b|\\bdecreasing\\b|\\bgreatest\\b.{0,25}\\bleast\\b'),
 ],
 'Indefinite Integration': [
   (3, '\\bf\\(x\\) ?= ?\\b.{0,10}(∫|\\bdx\\b)|∫.{0,120}\\bdx\\b.{0,40}\\bC\\b'),
   (2, '\\bintegral\\b.{0,30}\\bdx\\b'),
 ],
 'Definite Integration and Areas': [
   (3, 'value of the integral|\\barea\\b.{0,40}\\bregion\\b|\\barea\\b.{0,40}\\bcurve'),
   (2, '∫.{0,150}\\bdx\\b'),
 ],
 'Differential Equations': [
   (2, '\\by\\(0\\)\\b|\\by\\(1\\)\\b.{0,25}\\bequal\\b|\\bdy\\b.{0,15}\\bdx\\b'),
 ],
 'Straight Lines': [
   (2, '\\bline\\b.{0,40}\\bpasses through\\b|\\bvertices\\b.{0,30}\\btriangle\\b|\\bpoint of intersection\\b.{0,25}\\blines\\b'),
 ],
 'Circles': [
   (2, '\\bcircle\\b'),
   (2, '\\bradius\\b.{0,30}\\bcent(re|er)\\b'),
 ],
 'Conic Sections': [
   (2, '\\by2 ?= ?\\d*x\\b|\\bx2/a2\\b|\\bchord\\b.{0,30}\\b(parabola|ellipse|hyperbola)\\b'),
 ],
 'Three Dimensional Geometry': [
   (3, 'angle between the planes?|equidistant from the points|\\bimage of the point\\b.{0,60}\\bplane\\b'),
   (2, '\\bx ?[-+] ?\\d\\b ?/ ?\\b|\\bplane\\b.{0,30}\\bpasses through\\b|\\b3 ?- ?dimensional\\b'),
 ],
 'Vector Algebra': [
   (3, '(?:[ijk] ?ˆ|ˆ ?[ijk]|[îĵk̂]).{0,60}(?:[ijk] ?ˆ|ˆ ?[ijk]|[îĵk̂])'),
   (2, '\\bperpendicular to\\b.{0,30}\\bvector\\b|\\bparallel to\\b.{0,30}\\bvector\\b'),
 ],
 'Statistics': [
   (2, '\\bvariance\\b|\\bdeviation\\b|\\bmean of\\b.{0,30}\\bobservations\\b'),
 ],
 'Probability': [
   (2, '\\bevents?\\b.{0,30}\\bprobab|\\bballs?\\b.{0,30}\\bdrawn\\b|\\bcoins?\\b.{0,25}\\btossed\\b'),
 ],
 'Trigonometry and Inverse Trigonometry': [
   (2, '\\bsin\\b.{0,30}\\bcos\\b|\\btan\\b.{0,25}\\bθ\\b|\\bcot\\b|\\bcosec\\b|\\bsec\\b.{0,20}\\bθ\\b'),
 ],
 'Mathematical Reasoning': [
   (2, '\\bstatement\\b.{0,30}\\bstatement\\b'),
 ],
}

import re as _re
def _merge(base, extra):
    out = {c: list(v) for c, v in base.items()}
    for c, v in extra.items():
        out.setdefault(c, []).extend(v)
    return out

P = _merge(P, EXTRA_P)
C = _merge(C, EXTRA_C)
M = _merge(M, EXTRA_M)

# Added after reading a sample of labelled questions by hand and finding them in
# the wrong chapter.  Each entry fixes a specific misclassification that was
# seen, not a hypothetical one.
LATE = {
 'Physics': {
   'Waves and Sound': [
     (3, r'y ?= ?A ?sin.{0,40}kx|successive (crest|trough)|\bcrests?\b.{0,30}\btroughs?\b')]},
 'Chemistry': {
   'Solutions': [
     (3, r'freezing point.{0,40}(lowered|depress)|molal (depression|elevation) constant|vapour pressure.{0,40}(lowered|decreased|decrease)')],
   'Chemical Thermodynamics': [
     (3, r'(total )?enthalpy change|heat absorbed.{0,30}(process|reaction)')],
   'Coordination Compounds': [
     (3, r'\[[^\]]{0,20}\((?:CO|NH3|H2O|CN|en)\)')]},
 'Mathematics': {
   'Permutations and Combinations': [
     (3, r'formed using the digits|number of (natural |six|five|four|three )?(digit )?numbers')],
   'Statistics': [
     (3, r'standard deviation|\bvariance\b.{0,40}\bmean\b|\bmean\b.{0,40}\bvariance\b')],
   'Probability': [
     (3, r'binomial distribution|\bP\(X ?= ?\d|fair (die|coin|tetrahedral)|\brolls? of a\b')],
   'Straight Lines': [
     (3, r'angle bisector|\bhalf[- ]lines?\b|line segment.{0,30}meets')]},
}

for _subj, _d in LATE.items():
    _t = {'Physics': P, 'Chemistry': C, 'Mathematics': M}[_subj]
    for _ch, _pats in _d.items():
        _t.setdefault(_ch, []).extend(_pats)


# Chapters the first measurement under-counted against the known shape of the
# paper -- their signatures were simply too narrow.
WIDEN = {
 'Physics': {
   'Work, Energy and Power': [
     (2, r'work done (by|against|on|in)|\bkinetic energy\b.{0,40}\b(velocity|speed|mass)\b|energy (of|stored in) (a |the )?spring')],
   'Moving Charges and Magnetism': [
     (2, r'current carrying|\bmagnetic field\b.{0,40}\bcurrent\b|\bwire\b.{0,30}\bmagnetic\b')],
   'Waves and Sound': [
     (2, r'\bwave\b.{0,40}\b(frequency|wavelength|amplitude)\b|\bsound\b')]},
 'Chemistry': {
   'Solutions': [
     (2, r'\bsolution\b.{0,40}\b(dissolved|dissolving)\b|\bnon[- ]?volatile\b|\bdilute solution\b')],
   'Haloalkanes and Haloarenes': [
     (2, r'\balkyl halides?\b|\bchloro\b.{0,25}\bbenzene\b|\bbromo\b.{0,20}\bbutane\b|\bC[- ]?Cl\b|\bC[- ]?Br\b')],
   'd- and f-Block Elements': [
     (2, r'\btransition\b|\bMnO4\b|\bCr2O7\b|\bFe2\+\b|\bCu2\+\b')]},
 'Mathematics': {
   'Straight Lines': [
     (3, r'\bstraight lines?\b|equation of the line|\bslope\b.{0,30}\bline\b'),
     (2, r'\bline\b.{0,40}\b(intercept|bisector)\b|mirror image.{0,30}\bline\b|\bperpendicular from the point\b')],
   'Three Dimensional Geometry': [
     (3, r'\bplane\b.{0,40}\bperpendicular\b|\bfoot of the perpendicular\b.{0,40}\bplane\b|\blines?\b.{0,30}\bintersect\b.{0,40}\bplane\b'),
     (2, r'\bplanes?\b|\bdirection\b.{0,25}\b(cosine|ratio)s?\b')],
   'Indefinite Integration': [
     (3, r'\+ ?c\b.{0,30}\bconstant of integration\b|constant of integration|\bantiderivative\b'),
     (2, r'\bindefinite\b|integration by (parts|substitution)')],
   'Application of Derivatives': [
     (2, r'\btangent\b|\bnormal to the curve\b|\bincreasing function\b|\bdecreasing function\b')]},
}

for _subj, _d in WIDEN.items():
    _t = {'Physics': P, 'Chemistry': C, 'Mathematics': M}[_subj]
    for _ch, _pats in _d.items():
        _t.setdefault(_ch, []).extend(_pats)


SIG = {s: {c: [(w, _re.compile(p, _re.I)) for w, p in v] for c, v in d.items()}
       for s, d in (('Physics', P), ('Chemistry', C), ('Mathematics', M))}

MARGIN = 1       # the winner must beat the runner-up by at least this much

def classify(subject, text):
    """-> (chapter, score), or (None, score) when there is no clear winner.

    A tie is left unclassified rather than broken by dictionary order.  Ties are
    common -- a question can mention vectors and a standard deviation in the
    same breath -- and silently taking the first chapter was putting statistics
    questions in Vector Algebra.
    """
    scored = sorted(((sum(w for w, r in pats if r.search(text)), ch)
                     for ch, pats in SIG[subject].items()), reverse=True)
    top, ch = scored[0]
    runner = scored[1][0] if len(scored) > 1 else 0
    if top < FLOOR or top - runner < MARGIN:
        return None, top
    return ch, top
